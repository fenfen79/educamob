# -*- coding: utf-8 -*-
"""
Script gerador da lista de exercícios de Ciências - 8º Ano - Capítulo 08
Habilidade: EF08CI08
Objeto: Puberdade e sistema endócrino
Destino: content/fundamental-2/8-ano/ciencias/cap-08-puberdade-hormonios-sistema-nervoso/ebooks/ef08ci08-exercicios.md
"""

import os
import subprocess
import re
import random

questoes_basicas = [
    (
        "Como a fisiologia humana e a medicina definem a 'puberdade' no desenvolvimento ontogenético dos seres humanos?",
        [
            "O período biológico de transição entre a infância e a idade adulta, orquestrado pela ativação do sistema neuroendócrino, que culmina na maturidade reprodutiva fértil e no desenvolvimento somático pleno.",
            "Uma doença infecciosa temporária provocada por bactérias que atinge exclusivamente a pele dos adolescentes.",
            "A perda total da memória de eventos vividos durante os primeiros anos da infância.",
            "Um processo cirúrgico obrigatório de remoção de glândulas sebáceas do corpo humano.",
            "A fase da vida em que o esqueleto ósseo deixa de produzir glóbulos vermelhos no sangue."
        ],
        "A",
        "A puberdade é a transição biológica na qual o eixo neuroendócrino desperta, promovendo o desenvolvimento dos caracteres sexuais, a capacidade reprodutiva fértil e o estirão de crescimento."
    ),
    (
        "Qual eixo fisiológico central do corpo humano é responsável por disparar e coordenar toda a cascata hormonal da puberdade?",
        [
            "O Eixo Hipotálamo-Hipófise-Gônadas (Eixo HHG).",
            "O Eixo Pulmão-Fígado-Pâncreas.",
            "O Eixo Rim-Bexiga-Uretra.",
            "O Eixo Estômago-Intestino-Baço.",
            "O Eixo Coração-Artéria-Veia."
        ],
        "A",
        "O Eixo HHG integra o hipotálamo (que libera GnRH), a adenoipófise (que libera LH e FSH) e as gônadas (testículos e ovários), coordenando a síntese de esteroides sexuais e a gametogênese."
    ),
    (
        "Qual neuro-hormônio é secretado em pulsos pelo hipotálamo na base do encéfalo para ativar a hipófise anterior no início da puberdade?",
        [
            "O GnRH (Hormônio Liberador de Gonadotrofina).",
            "A Insulina pancreática.",
            "A Adrenalina da medula adrenal.",
            "O Ácido clorídrico estomacal.",
            "A Bilirrubina hepática."
        ],
        "A",
        "O GnRH (Gonadotropin-Releasing Hormone) é liberado em pulsos crescentes pelo hipotálamo, estimulando as células gonadotróficas da hipófise a sintetizarem e secretarem LH e FSH."
    ),
    (
        "Quais são as duas gonadotrofinas produzidas e lançadas na corrente sanguínea pela adenoipófise (hipófise anterior) sob estímulo do GnRH?",
        [
            "O Hormônio Luteinizante (LH) e o Hormônio Folículo-Estimulante (FSH).",
            "A Tiroxina (T4) e a Tri-iodotironina (T3).",
            "O Glucagon e a Somatostatina.",
            "A Melatonina e a Calcitonina.",
            "O Cortisol e a Aldosterona."
        ],
        "A",
        "As gonadotrofinas hipofisárias são o LH e o FSH; ambos atuam diretamente sobre as gônadas de ambos os sexos, promovendo a produção de hormônios sexuais e o amadurecimento dos gametas."
    ),
    (
        "Quais são os principais hormônios sexuais esteroides sintetizados pelos testículos e pelos ovários, respectivamente?",
        [
            "Testosterona pelos testículos; Estrogênios e Progesterona pelos ovários.",
            "Insulina pelos testículos; Adrenalina pelos ovários.",
            "Hormônio do crescimento pelos testículos; Cortisol pelos ovários.",
            "Glucagon pelos testículos; Tiroxina pelos ovários.",
            "Bile pelos testículos; Suco pancreático pelos ovários."
        ],
        "A",
        "Os testículos produzem androgênios (principalmente testosterona) e espermatozoides; os ovários produzem estrogênios (estradiol), progesterona e amadurecem os oócitos."
    ),
    (
        "Qual é a diferença biológica entre 'caracteres sexuais primários' e 'caracteres sexuais secundários'?",
        [
            "Caracteres primários são os órgãos genitais diretamente envolvidos na reprodução presentes desde o nascimento; caracteres secundários são as modificações anatômicas e fisiológicas externas que surgem na puberdade.",
            "Caracteres primários surgem após os 40 anos e caracteres secundários surgem na infância.",
            "Caracteres primários são exclusivos dos homens e caracteres secundários são exclusivos das mulheres.",
            "Caracteres primários são adquiridos em academias de ginástica e caracteres secundários são genéticos.",
            "Não há diferença biológica sendo expressões sinônimas para a cor dos olhos e do cabelo."
        ],
        "A",
        "Primários: genitália interna e externa já formada no nascimento. Secundários: voz grossa, pelos pubianos/axilares, mamas, estirão estatural e alargamento de quadris que se manifestam na puberdade."
    ),
    (
        "No corpo dos meninos durante a puberdade, qual conjunto de transformações somáticas é diretamente promovido pela elevação dos níveis circulantes de testosterona?",
        [
            "Aceleração do crescimento estatural (estirão), ganho de massa muscular esquelética, engrossamento da voz por espessamento das cordas vocais e surgimento de pelos faciais e corporais.",
            "Alargamento dos ossos da bacia e início da menstruação mensal.",
            "Diminuição da estatura corporal e perda total dos pelos do corpo.",
            "Clareamento da cor dos olhos e desaparecimento de glândulas sebáceas.",
            "Diminuição do tamanho dos órgãos genitais e paralisação do crescimento ósseo."
        ],
        "A",
        "A testosterona promove efeitos anabólicos (músculos e ossos), estimula a laringe (voz mais grave), pilosidade corporal androgênica e a maturação do trato reprodutor masculino."
    ),
    (
        "Como a fisiologia médica explica a ocorrência das chamadas 'poluções noturnas' nos rapazes durante a puberdade?",
        [
            "São ejaculações involuntárias espontâneas que ocorrem durante o sono, decorrentes da produção contínua e ativa de espermatozoides e fluidos seminais estimulada pela testosterona, sendo um evento biológico perfeitamente natural e saudável.",
            "Trata-se de uma inflamação grave dos rins provocada por consumo excessivo de açúcar.",
            "É uma hemorragia interna perigosa decorrente de rompimento de veias musculares da coxa.",
            "É um sintoma de desidratação severa que exige internação hospitalar de urgência.",
            "Ocorre devido ao acúmulo de poeira nas tubulações de ar dos pulmões durante a noite."
        ],
        "A",
        "Com o início da espermatogênese e da produção de líquidos pela próstata e vesículas seminais sob ação da testosterona, o excesso é eliminado involuntariamente em emissões noturnas reflexas."
    ),
    (
        "No corpo das meninas, quais caracteres sexuais secundários são induzidos predominantemente pela ação dos hormônios ovarianos (estrogênios)?",
        [
            "Desenvolvimento dos brotos mamários (telarca), alargamento da pelve óssea (bacia), redistribuição da gordura subcutânea nos quadris e coxas, e início dos ciclos menstruais.",
            "Engrossamento profundo da voz e crescimento denso de barba no rosto.",
            "Perda de massa óssea e redução definitiva do tamanho do útero.",
            "Paralisação das divisões celulares da pele e queda dos pelos da cabeça.",
            "Fechamento dos canais auditivos e redução da capacidade de visão."
        ],
        "A",
        "Os estrogênios atuam nos receptores mamários estimulando tecido glandular e adiposo, remodelam a bacia pélvica, promovem a distribuição ginecoide de gordura e estimulam o endométrio uterino."
    ),
    (
        "O que representa a 'menarca' na trajetória do desenvolvimento biológico feminino?",
        [
            "O primeiro sangramento menstrual da vida de uma mulher, marcando o início da capacidade cíclica do endométrio uterino de responder aos hormônios ovarianos.",
            "A última menstruação que ocorre no término da vida fértil em mulheres idosas.",
            "O momento exato em que a menina atinge dois metros de altura corporal.",
            "O rompimento de um vaso sanguíneo do estômago provocado pela ingestão de alimentos ácidos.",
            "A perda dos dentes de leite da infância e nascimento dos dentes molares."
        ],
        "A",
        "Menarca é o termo médico para a primeira menstruação. Ela costuma ocorrer entre os 10 e 14 anos, refletindo que o útero e os ovários iniciaram seus ciclos de maturação e resposta hormonal."
    ),
    (
        "Qual é a camada interna mucosa da parede do útero que se espessa a cada ciclo reprodutivo e que descama na menstruação caso não ocorra gravidez?",
        [
            "O Endométrio.",
            "O Miocárdio.",
            "O Pericárdio.",
            "A Pleura parietal.",
            "A Medula óssea."
        ],
        "A",
        "O endométrio é o tecido mucoso que reveste internamente a cavidade uterina; rico em glândulas e vasos sanguíneos, ele cresce para acolher um embrião e descama quando não há fecundação."
    ),
    (
        "Qual é a duração temporal média considerada padrão para fins didáticos de um ciclo menstrual saudável, e qual intervalo é clinicamente considerado normal pela ginecologia?",
        [
            "Duração média de 28 dias, sendo clinicamente normais variações entre 21 e 35 dias.",
            "Duração rígida de exatamente 10 dias em todas as mulheres do planeta.",
            "Duração média de 90 dias com variações entre 60 e 180 dias.",
            "Duração de 365 dias ocorrendo apenas uma vez por ano no verão.",
            "Duração de 24 horas reiniciando todos os dias ao amanhecer."
        ],
        "A",
        "Embora o valor de 28 dias seja a média de livro-texto, ciclos regulares de 21 a 35 dias são saudáveis. Em adolescentes, irregularidades temporárias nos primeiros anos são comuns pela maturação do eixo."
    ),
    (
        "Em qual evento hormonal e tecidual inicia-se formalmente o 'Dia 1' de um ciclo menstrual?",
        [
            "No primeiro dia em que se manifesta o fluxo do sangramento menstrual.",
            "No momento em que o oócito é expelido pelo folículo ovariano rompido.",
            "No dia em que o corpo lúteo atinge seu tamanho máximo no ovário.",
            "No momento em que a temperatura corporal basal atinge o valor mais baixo.",
            "Exatamente dez dias após o término de qualquer dor de cabeça da jovem."
        ],
        "A",
        "Convenciona-se na medicina que o primeiro dia do sangramento menstrual marca o Dia 1 do ciclo reprodutivo feminino, facilitando a contagem temporal das fases subsequentes."
    ),
    (
        "Durante a Fase Folicular (ou proliferativa) do ciclo menstrual, qual hormônio ovariano é produzido em níveis crescentes pelos folículos em crescimento para reconstruir a espessura do endométrio?",
        [
            "Os Estrogênios (estradiol).",
            "A Paratormônio.",
            "A Calcitonina.",
            "O Ácido lático.",
            "A Renina renal."
        ],
        "A",
        "Os folículos em desenvolvimento estimulados pelo FSH secretam estrogênios; estes induzem intensa mitose nas células endometriais, reconstruindo a mucosa uterina perdida na menstruação."
    ),
    (
        "Qual fenômeno endócrino súbito ocorrido por volta do 14º dia de um ciclo de 28 dias é o gatilho biológico responsável por disparar a 'Ovulação'?",
        [
            "O pico súbito e massivo de liberação do Hormônio Luteinizante (Pico de LH) pela hipófise anterior.",
            "A queda total da pressão arterial nos vasos sanguíneos das pernas.",
            "O aumento da secreção de suco gástrico pelas paredes do estômago.",
            "A paralisação da respiração pulmonar durante cinco minutos contínuos.",
            "A eliminação repentina de todo o cálcio presente nos ossos da coluna."
        ],
        "A",
        "O aumento progressivo de estrogênios na fase folicular atinge um limiar crítico que dispara um feedback positivo na hipófise, provocando a descarga do pico de LH, que induz a ruptura folicular e a ovulação."
    ),
    (
        "Após a expulsão do oócito na ovulação, o que se torna o folículo ovariano rompido que permaneceu dentro do ovário e qual hormônio ele passa a produzir predominantemente?",
        [
            "Transforma-se no Corpo Lúteo (ou corpo amarelo), que passa a secretar elevadas concentrações de Progesterona.",
            "Transforma-se em um cisto canceroso maligno que destrói o ovário.",
            "Transforma-se em uma artéria sanguínea que bombeia sangue para o coração.",
            "Desaparece instantaneamente sem deixar nenhuma célula residual no ovário.",
            "Transforma-se em um canal cartilaginoso que expele ar comprimido na pelve."
        ],
        "A",
        "Sob estímulo do LH, as células da granulosa e teca do folículo colapsado acumulam lipídios amarelos, virando o corpo lúteo, grande fábrica de progesterona para vascularizar o endométrio."
    ),
    (
        "Caso o óvulo liberado NÃO seja fecundado por um espermatozoide nas primeiras 24 horas após a ovulação, qual sequência de eventos encerra o ciclo menstrual?",
        [
            "O corpo lúteo regride e atrofia-se, os níveis de progesterona e estrogênio despencam no sangue, as arteríolas do endométrio contraem-se e a camada funcional descama, iniciando uma nova menstruação.",
            "O útero fecha permanentemente suas paredes e impede futuras ovulações na vida da mulher.",
            "Os ovários começam a produzir testosterona transformando a voz da mulher em tom grave.",
            "O óvulo não fecundado transforma-se em um osso duro que se fixa na parede da bexiga.",
            "A hipófise desliga definitivamente todas as suas células parando a produção de hormônios."
        ],
        "A",
        "Sem fecundação, não há sinal de hCG; o corpo lúteo degenera em corpus albicans, a progesterona cai bruscamente, o endométrio perde sustentação hormonal, necrosa e descama (menstruação)."
    ),
    (
        "Considerando que o oócito secundário permanece viável para ser fecundado por cerca de 24 horas após a ovulação e os espermatozoides sobrevivem de 3 a 5 dias no trato reprodutivo feminino, o 'Período Fértil' em um ciclo típico de 28 dias compreende:",
        [
            "Uma janela de tempo que se estende de cerca de 5 dias antes da ovulação até cerca de 1 a 2 dias depois dela (aproximadamente entre o 9º e o 16º dias do ciclo).",
            "Exclusivamente os primeiros dois minutos após a ovulação no 14º dia.",
            "Os cinco dias em que a mulher está ativamente menstruando.",
            "O período de sono profundo entre a meia-noite e as quatro horas da manhã.",
            "Apenas os meses de inverno em que a temperatura do ar é inferior a dez graus."
        ],
        "A",
        "A fertilidade decorre da sobrevida dos gametas: como espermatozoides sobrevivem até 5 dias nas tubas, relações desprotegidas antes da ovulação podem fecundar o óvulo assim que ele for liberado."
    ),
    (
        "Por que a crença popular de que a menstruação é 'sangue sujo' ou um meio de expelir 'impurezas e toxinas' do corpo é cientificamente falsa e desprovida de fundamento biológico?",
        [
            "Porque a menstruação é composta predominantemente de sangue arterial e venoso perfeitamente limpo misturado a muco e fragmentos de tecido endometrial saudável, preparado para nutrir um embrião e sem relação alguma com toxinas ou dejetos.",
            "Porque a menstruação não contém sangue sendo formada unicamente por água mineral pura.",
            "Porque as toxinas do corpo são eliminadas exclusivamente através do corte das unhas das mãos.",
            "Porque o sangue menstrual é rico em veneno de escorpião sintetizado pelo fígado.",
            "Porque a menstruação ocorre apenas quando a mulher ingere alimentos com agrotóxicos."
        ],
        "A",
        "O fluxo menstrual é a descamação fisiológica do endométrio vascularizado; o sangue que o irriga é o mesmo que circula no cérebro e coração, estéril e limpo, sem relação com 'impurezas'."
    ),
    (
        "Estudos recentes da neurociência demonstraram que durante a puberdade e adolescência o cérebro passa por uma intensa reorganização estrutural caracterizada por um amadurecimento 'descompassado' ou assimétrico entre duas regiões cerebrais. Quais são essas duas regiões e como isso se manifesta no comportamento?",
        [
            "O sistema límbico (amígdala, processamento de emoções viscerais e recompensa imediata) amadurece antes do córtex pré-frontal (região responsável pelo autocontrole, planejamento e ponderação de riscos), o que explica a maior propensão a oscilações emocionais e busca por novidades.",
            "O cerebelo amadurece antes dos olhos fazendo com que o adolescente perca a capacidade de caminhar em linha reta.",
            "O lobo occipital amadurece antes do coração provocando batimentos cardíacos irregulares em provas escolares.",
            "O córtex motor amadurece antes da pele fazendo com que os jovens sintam choque elétrico ao tocar em móveis.",
            "O tronco encefálico desliga todas as conexões nervosas forçando o jovem a dormir vinte horas por dia."
        ],
        "A",
        "O sistema límbico emocional é sensível à enxurrada de hormônios puberais e atinge pico precoce; o córtex pré-frontal (freio executivo) conclui sua maturação apenas por volta dos 25 anos, gerando o descompasso típico da adolescência."
    )
]

questoes_intermediarias = [
    (
        "Uma jovem de 16 anos possui ciclos menstruais regulares de 30 dias. Sabendo que em qualquer ciclo menstrual saudável a fase lútea (pós-ovulatória) é relativamente constante e dura cerca de 14 dias (a ovulação ocorre aproximadamente 14 dias ANTES do início do próximo ciclo menstrual), em qual dia de seu ciclo essa jovem provavelmente ovulará e qual será a sua janela de período fértil mais provável?",
        [
            "A ovulação ocorrerá por volta do 16º dia do ciclo (30 - 14 = 16), e seu período fértil mais provável situar-se-á entre o 11º e o 18º dias do ciclo.",
            "A ovulação ocorrerá no 14º dia e o período fértil será do 1º ao 5º dia.",
            "A ovulação ocorrerá no 30º dia e o período fértil será apenas no dia seguinte.",
            "A ovulação ocorrerá no 5º dia durante o fluxo menstrual.",
            "A jovem não ovulará porque ciclos de 30 dias são anormais e inférteis."
        ],
        "A",
        "A fase secretora pós-ovulatória é fixa em cerca de 14 dias pela vida média do corpo lúteo. Para um ciclo de 30 dias: dia da ovulação = 30 - 14 = 16º dia. Janela fértil (5 dias antes a 2 dias depois) = dias 11 a 18."
    ),
    (
        "No mecanismo neuroendócrino que dispara a puberdade, como o tecido adiposo (gordura corporal) sinaliza ao encéfalo que o organismo atingiu reserva energética e peso corporal mínimos adequados para sustentar a reprodução?",
        [
            "Através da secreção do hormônio leptina pelos adipócitos, que se liga a receptores hipotalâmicos estimulando a liberação do peptídeo kisspeptina, o qual ativa diretamente os neurônios secretores de GnRH.",
            "Pelo aumento do colesterol que entope os capilares cerebrais forçando a hipófise a sangrar.",
            "Através da liberação de suco gástrico que aquece a base do crânio durante a digestão.",
            "Pela queima espontânea de glicose que emite luz infravermelha detectada pela retina.",
            "Pela produção de bile que viaja pelas artérias até alcançar o bulbo espinhal."
        ],
        "A",
        "A leptina é o sensor periférico de suficiência energética; sem um limiar crítico de massa gorda e leptina, o hipotálamo permanece silenciado (como ocorre na desnutrição grave ou atletas com amenorreia)."
    ),
    (
        "Como funciona o mecanismo de 'Retroalimentação Negativa' (Feedback Negativo) desempenhado pela testosterona e pelos estrogênios sobre o Eixo Hipotálamo-Hipófise ao longo da vida adulta?",
        [
            "Quando as concentrações de testosterona ou estrogênio atingem níveis elevados no sangue, esses hormônios inibem o hipotálamo e a adenoipófise, reduzindo a secreção de GnRH, LH e FSH para evitar excessos hormonais no organismo.",
            "Níveis elevados de hormônios sexuais aceleram a produção de GnRH indefinidamente até a explosão celular.",
            "A testosterona bloqueia a circulação sanguínea no coração para que os hormônios fiquem retidos no fígado.",
            "Os estrogênios destroem as células da hipófise impedindo que a mulher produza qualquer outro hormônio.",
            "O feedback negativo significa que os hormônios sexuais geram pensamentos de tristeza no cérebro."
        ],
        "A",
        "O feedback negativo atua como um termostato homeostático: quanto mais hormônio sexual na circulação, menor a produção hipofisária de gonadotrofinas estimuladoras, mantendo as taxas fisiológicas em equilíbrio."
    ),
    (
        "O 'estirão puberal' (aceleração intensa da velocidade de crescimento estatural) decorre de uma notável cooperação hormonal sinérgica entre quais sistemas endócrinos?",
        [
            "A atuação conjunta do Hormônio do Crescimento (GH) e do fator IGF-1 com os esteroides sexuais (estrogênios e testosterona) e os hormônios da tireoide, estimulando a proliferação de condrócitos nas placas epifisárias dos ossos longos.",
            "A ação exclusiva da insulina pancreática que transforma carboidratos em cálcio metálico duro.",
            "A quebra mecânica de cartilagens provocada pelo aumento do peso dos sapatos.",
            "A atração eletrostática entre os ossos da perna e o solo da Terra durante a noite.",
            "A secreção de adrenalina pelas glândulas salivares durante jogos de futebol."
        ],
        "A",
        "O estirão é sinérgico: o GH hipofisário induz a síntese hepática de IGF-1; em conjunto com níveis moderados de esteroides sexuais e tiroxina, a divisão de cartilagem de crescimento atinge velocidade máxima."
    ),
    (
        "No interior dos testículos humanos, quais são as funções específicas desempenhadas pelo FSH e pelo LH nas células dos túbulos seminíferos e do tecido intersticial?",
        [
            "O FSH atua sobre as Células de Sertoli (nutrindo e estimulando a espermatogênese), enquanto o LH atua sobre as Células Intersticiais de Leydig (estimulando a síntese e secreção de testosterona).",
            "O FSH produz urina e o LH produz saliva na boca dos homens.",
            "O FSH destrói espermatozoides defeituosos e o LH impede o crescimento de barba.",
            "O LH atua na pele dos pés e o FSH atua exclusivamente nas cordas vocais.",
            "Ambos os hormônios realizam exatamente a mesma função de filtrar o sangue testicular."
        ],
        "A",
        "Divisão de trabalho testicular: LH -> Células de Leydig intersticiais -> síntese de testosterona. FSH -> Células de Sertoli dentro dos túbulos -> suporte trófico e coordenação da espermatogênese."
    ),
    (
        "Por que nos primeiros dois a três anos após a menarca é extremamente comum que as jovens adolescentes apresentem ciclos menstruais irregulares (oscilando de 21 a mais de 45 dias) e ciclos frequentemente anovulatórios?",
        [
            "Porque o Eixo Hipotálamo-Hipófise-Ovários ainda está em processo de maturação e calibração fina dos circuitos neuroendócrinos de retroalimentação, sendo a ausência de pico de LH e a irregularidade eventos fisiológicos normais dessa fase.",
            "Porque os ovários das adolescentes sofrem infecções bacterianas mensais incuráveis.",
            "Porque as jovens utilizam roupas apertadas que impedem a circulação de sangue nas pernas.",
            "Porque a menstruação irregular é provocada exclusivamente pela ingestão de alimentos gelados.",
            "Porque as adolescentes possuem apenas metade de um ovário funcional nos primeiros anos."
        ],
        "A",
        "A maturação do centro regulador hipofisário do feedback positivo do estrogênio leva até 36 meses pós-menarca; até lá, ciclos sem ovulação (anovulatórios) e com corpos lúteos imperfeitos geram flutuações temporárias normais."
    ),
    (
        "A 'poda sináptica' (Synaptic Pruning) que ocorre intensamente no encéfalo humano durante a puberdade é um mecanismo neurobiológico fundamental caracterizado por:",
        [
            "Eliminação seletiva de sinapses neuronais redundantes, ineficientes ou pouco estimuladas pelo ambiente, fortalecendo e consolidando as vias neurais mais utilizadas para tornar os circuitos cerebrais mais rápidos e eficientes.",
            "Corte cirúrgico de neurônios motores realizado por médicos neurologistas em hospitais.",
            "Perda total de 90% da massa cinzenta cerebral transformando o jovem em uma criança dependente.",
            "Destruição de axônios provocada pelo consumo excessivo de água potável.",
            "Substituição de neurônios cerebrais por células de cartilagem óssea rígida."
        ],
        "A",
        "Na infância há superprodução de conexões; na puberdade, sob modulação hormonal e estímulos ambientais, o cérebro poda conexões ociosas e mieliniza os circuitos principais, refinando a cognição adulta."
    ),
    (
        "Muitas jovens experimentam dores e cólicas na região do baixo-ventre antes ou durante os primeiros dias do fluxo menstrual, quadro conhecido clinicamente como 'Dismenorreia Primária'. Qual é a base bioquímica e fisiológica dessas contrações dolorosas?",
        [
            "A liberação local de prostaglandinas (especialmente PGF₂α) pelo endométrio em descamação, que provocam contrações rítmicas vigorosas da musculatura lisa do miométrio uterino e vasoconstrição temporária, gerando isquemia e dor transitória.",
            "A quebra física de ossos da bacia que sofrem microfraturas a cada ciclo menstrual.",
            "A picada de parasitas microscópicos que entram pelo colo do útero durante o banho.",
            "A fermentação de gases no intestino grosso provocada por bactérias carnívoras.",
            "O congelamento do sangue menstrual no interior das tubas uterinas."
        ],
        "A",
        "A queda de progesterona ativa lisossomos celulares que liberam fosfolipase A2, sintetizando prostaglandinas no endométrio; estas provocam contrações do miométrio para expulsar o tecido, comprimindo vasos e gerando dor."
    ),
    (
        "Durante a adolescência, muitos jovens relatam dificuldade biológica para conciliar o sono cedo à noite e extrema sonolência ao acordar cedo para ir à escola. Como a neurofisiologia da glândula pineal e do hormônio melatonina explica esse fenômeno?",
        [
            "Ocorre um 'Atraso de Fase Circadiano' natural na puberdade, no qual o pico noturno de secreção da melatonina pelo encéfalo passa a ser liberado cerca de 1 a 2 horas mais tarde do que na infância ou na idade adulta, deslocando o relógio biológico para horários mais tardios.",
            "A melatonina é completamente destruída pela testosterona fazendo com que adolescentes nunca sintam sono.",
            "A glândula pineal fecha suas portas durante a adolescência parando a produção hormonal por dez anos.",
            "O sono tardio decorre exclusivamente da ingestão de sal de cozinha nas refeições noturnas.",
            "O cérebro do adolescente não possui relógio biológico sendo desprovido de núcleo supraquiasmático."
        ],
        "A",
        "O cronotipo adolescente sofre atraso de fase circadiano endógeno: o cérebro começa a secretar melatonina mais tarde e mantém níveis matinais por mais tempo, tornando o despertar às 6h um esforço fisiológico real."
    ),
    (
        "Por que o surgimento da acne vulgar (cravos e espinhas no rosto, costas e peito) é tão frequente durante os anos da puberdade em ambos os sexos?",
        [
            "Porque os androgênios (testosterona nos meninos e androgênios adrenais/ovarianos nas meninas) estimulam o crescimento e a hiperatividade das glândulas sebáceas da pele, cujo excesso de sebo obstrui os folículos pilosos e favorece a proliferação da bactéria Cutibacterium acnes, gerando inflamação local.",
            "Porque a pele do adolescente absorve poluentes do ar transformando-os em grãos de chumbo.",
            "Porque a ingestão de água mineral engarrafa bactérias de poço artesiano nos poros do rosto.",
            "Porque os poros da pele fecham-se definitivamente impedindo a transpiração normal para o resto da vida.",
            "A acne é provocada unicamente pelo ato de pentear os cabelos com pentes de madeira."
        ],
        "A",
        "As glândulas sebáceas possuem abundantes receptores androgênicos; na puberdade, o salto hormonal aumenta a seborreia e a hiperqueratinização folicular, criando o ambiente anaeróbico ideal para a bactéria da acne inflamar."
    ),
    (
        "Qual modificação anatômica na laringe dos rapazes durante a puberdade é responsável pelo engrossamento característico da voz e pelo surgimento da proeminência laríngea (popularmente chamada de 'pomo de adão')?",
        [
            "O crescimento e alongamento da cartilagem tireóidea da laringe sob efeito da testosterona, tornando as cordas vocais mais longas, espessas e com menor frequência de vibração fundamental (som mais grave).",
            "A quebra das cartilagens da traqueia que desabam sobre os pulmões.",
            "O acúmulo de gordura e colesterol no interior das cordas vocais.",
            "O crescimento de ossos dentários na base da língua empurrando a garganta.",
            "A paralisia do nervo vago que impede a passagem de ar pela boca."
        ],
        "A",
        "A laringe aumenta de volume ântero-posteriormente nos meninos pela testosterona; com cordas vocais mais longas e massivas, a física ondulatória dita que a frequência de ressonância cai (voz muda de agudo para grave)."
    ),
    (
        "Como a secreção de estrogênios na puberdade feminina altera o ecossistema microbiológico da vagina para protegê-la contra infecções oportunistas?",
        [
            "Os estrogênios estimulam as células do epitélio vaginal a acumularem glicogênio, que serve de alimento para bactérias benéficas (os Bacilos de Döderlein / Lactobacillus), as quais produzem ácido lático e acidificam o pH vaginal (pH ~ 3,8 a 4,5), inibindo micro-organismos patogênicos.",
            "Os estrogênios secam totalmente a mucosa vaginal impedindo a presença de qualquer líquido biológico.",
            "Os estrogênios atraem fungos venenosos que eliminam todas as bactérias da região pélvica.",
            "A mucosa vaginal passa a secretar álcool etílico para desinfetar os tecidos internos.",
            "Os hormônios fecham a abertura vaginal por uma barreira sólida de cartilagem óssea."
        ],
        "A",
        "A maturação estrogênica enriquece o epitélio com glicogênio; a microbiota de Lactobacillus fermenta esse açúcar em ácido lático, mantendo o pH ácido protetor contra candidíase e vaginose bacteriana."
    ),
    (
        "Em situações de estresse crônico prolongado, desnutrição severa ou anorexia nervosa em adolescentes, qual alteração endócrina pode provocar a parada dos ciclos menstruais (Amenorreia Hipotalâmica Funcional)?",
        [
            "O aumento do cortisol e a queda crítica do hormônio leptina inibem os neurônios hipotalâmicos de GnRH, bloqueando a secreção de LH e FSH e paralisando a maturação folicular nos ovários como mecanismo adaptativo de poupança energética.",
            "O estresse faz com que o útero se desloque para o interior da caixa torácica.",
            "A desnutrição queima todas as células do ovário em menos de 24 horas de jejum.",
            "O excesso de cortisol transforma a progesterona em veneno gástrico.",
            "A hipófise passa a secretar leite materno contínuo destruindo o sangue menstrual."
        ],
        "A",
        "O corpo humano prioriza a sobrevivência imediata em privação calórica ou estresse severo: a via CRH-cortisol e a baixa leptina desligam o eixo reprodutivo (GnRH cai), suspendendo a fertilidade até que o ambiente melhore."
    ),
    (
        "A medicina utiliza internacionalmente a 'Escala de Tanner' (estágios de 1 a 5) durante o exame físico de crianças e adolescentes. Qual é o objetivo clínico dessa ferramenta de estadiamento?",
        [
            "Avaliar objetivamente a progressão cronológica do desenvolvimento dos caracteres sexuais secundários (mamas em meninas, genitália externa em meninos e pelos pubianos em ambos), acompanhando se a puberdade ocorre dentro dos parâmetros temporais saudáveis.",
            "Medir a inteligência matemática dos estudantes através de testes de raciocínio lógico.",
            "Classificar a cor da pele dos pacientes para aplicar tratamentos com protetor solar.",
            "Contar o número de cáries dentárias na boca dos adolescentes em postos de saúde.",
            "Avaliar a velocidade máxima que o adolescente consegue correr em uma pista de atletismo."
        ],
        "A",
        "Desenvolvida pelo pediatra James Tanner, a escala padroniza de 1 (pré-puberal infantil) a 5 (maturidade adulta plena) o desenvolvimento de genitália, mamas e pilosidade, identificando precocidade ou atraso puberal."
    ),
    (
        "A chamada Síndrome Pré-Menstrual (SPM ou TPM), que afeta muitas mulheres nos dias que antecedem a menstruação com sintomas como irritabilidade, cefaleia, mastalgia (dor nas mamas) e inchaço, está fisiologicamente ligada a:",
        [
            "Flutuações hormonais abruptas na fase lútea tardia (queda rápida de progesterona e estrogênio) associadas à alteração temporária na modulação de neurotransmissores cerebrais como a serotonina e à retenção hídrica induzida por esteroides.",
            "Uma intoxicação alimentar crônica provocada por bactérias do estômago.",
            "Um defeito genético incurável transmitido exclusivamente por mosquitos da dengue.",
            "A falta de ferro nos ossos das pernas durante o período noturno.",
            "A ingestão de salada de alface crua durante os dias frios de inverno."
        ],
        "A",
        "A SPM reflete a sensibilidade do sistema nervoso central à retirada abrupta da progesterona e estrogênios pelo corpo lúteo em regressão; a queda hormonal altera a recaptação de serotonina e GABA, modulando o humor."
    ),
    (
        "Em relação à anatomia do hímen feminino e ao uso de absorventes internos (tampões) por jovens adolescentes que já menstruam, qual é o esclarecimento médico correto baseado na anatomia humana?",
        [
            "O hímen é uma membrana mucosa elástica localizada na entrada da vagina que possui naturalmente uma ou mais aberturas para permitir a passagem do fluxo menstrual; absorventes internos de tamanho apropriado deslizam por essa abertura elástica sem danificar a estrutura nem alterar a condição de virgindade biológica da jovem.",
            "O hímen é uma parede de osso maciço totalmente fechada que só se rompe por cirurgia plástica.",
            "O uso de absorventes internos provoca esterilidade permanente nos ovários.",
            "Mulheres jovens são proibidas por leis biológicas de utilizar qualquer tipo de absorvente.",
            "O absorvente interno absorve todos os hormônios da hipófise paralisando a puberdade."
        ],
        "A",
        "O hímen não é uma vedação oclusiva (o sangue precisa sair); possui óstio central elástico. Absorventes internos pequenos entram pela abertura sem dor quando bem posicionados, sendo o conceito de virgindade ético e cultural."
    ),
    (
        "O que caracteriza a 'Puberdade Precoce' e por que ela requer investigação diagnóstica por médico pediatra e endocrinologista?",
        [
            "O aparecimento dos caracteres sexuais secundários antes dos 8 anos de idade em meninas ou antes dos 9 anos em meninos, o que pode provocar fechamento precoce das cartilagens de crescimento (gerando baixa estatura final no adulto) e repercussões psicossociais adversas.",
            "O crescimento de pelos na cabeça de bebês recém-nascidos no berçário.",
            "O ganho de peso corporal após a ingestão de doces em festas de aniversário.",
            "O aprendizado precoce da leitura e da escrita aos cinco anos de idade.",
            "O aparecimento de sardas no nariz após um dia de praia com sol."
        ],
        "A",
        "Puberdade precoce expõe os ossos precocemente aos esteroides sexuais; a criança sofre estirão cedo, mas as epífises ósseas calcificam-se rápido, interrompendo o crescimento e resultando em baixa estatura adulta definitiva."
    ),
    (
        "Qual conduta pedagógica e familiar é essencial para lidar com as intensas transformações corporais e emocionais vividas pelos adolescentes durante a puberdade?",
        [
            "Oferecer escuta acolhedora, diálogo franco baseado na ciência sem estigmas ou tabus, respeitando a individualidade do ritmo biológico de cada jovem e desmistificando mitos e preconceitos sobre o corpo.",
            "Punir fisicamente os jovens sempre que apresentarem espinhas no rosto ou alterações de voz.",
            "Proibir o diálogo sobre corpo humano e sexualidade nas escolas e em casa.",
            "Exigir que todos os adolescentes tomem hormônios sintéticos para acelerar a puberdade.",
            "Isolar os adolescentes em quartos fechados sem acesso a livros e conversas com amigos."
        ],
        "A",
        "A puberdade envolve transformações corporais profundas que geram ansiedade e vergonha se não forem explicadas; a educação científica emancipa o adolescente, fortalece a autoimagem e promove saúde mental."
    ),
    (
        "No Sistema Único de Saúde (SUS), o Ministério da Saúde disponibiliza a 'Caderneta de Saúde da Adolescente e do Adolescente'. Qual é a finalidade desse instrumento no cuidado à saúde integral do jovem?",
        [
            "Acompanhar curvas de crescimento estatural e ganho ponderal, estadiamento puberal de Tanner, orientar sobre saúde bucal, saúde mental, prevenção de infecções, alimentação saudável e registrar o calendário vacinal do adolescente.",
            "Cobrar impostos municipais sobre o número de refeições diárias realizadas pelo jovem.",
            "Registrar as notas escolares de matemática e química para aprovação no vestibular.",
            "Autorizar a prisão de jovens que praticarem esportes coletivos sem autorização.",
            "Impedir que adolescentes tenham acesso a atendimento médico gratuito em postos de saúde."
        ],
        "A",
        "A Caderneta do Adolescente do SUS é um documento de cidadania em saúde: monitora crescimento, puberdade, imunizações (HPV, meningocócica ACWY, hepatite B, tétano) e orienta sobre autocuidado e direitos."
    ),
    (
        "A vacina quadrivalente contra o HPV (Papilomavírus Humano), disponibilizada gratuitamente pelo SUS para meninas e meninos na faixa etária de 9 a 14 anos, é recomendada prioritariamente nessa fase da puberdade porque:",
        [
            "Garante máxima eficácia imunogênica antes do início da vida sexual (antes do contato potencial com o vírus), prevenindo eficazmente no futuro o surgimento de câncer de colo do útero, pênis, ânus, vulva e orofaringe, além de verrugas genitais.",
            "Acelera a velocidade do estirão estatural fazendo os jovens crescerem dez centímetros em uma semana.",
            "Elimina a necessidade de alimentação equilibrada durante toda a adolescência.",
            "Substitui a produção natural de hormônios pelas gônadas dos testículos e ovários.",
            "Protege os jovens contra quedas mecânicas de bicicleta e fraturas de braço."
        ],
        "A",
        "A vacinação no início da puberdade (9 a 14 anos) induz títulos altíssimos de anticorpos neutralizantes e protege os jovens antes da exposição ao vírus, sendo uma das maiores conquistas da oncologia preventiva pública."
    )
]

questoes_dificeis = [
    (
        "Durante a fase folicular tardia do ciclo menstrual (por volta dos dias 11 a 13 de um ciclo padrão de 28 dias), ocorre uma exceção fisiológica notável na endocrinologia humana: a transição do 'Feedback Negativo' usual para o 'Feedback Positivo' dos estrogênios. Enquanto concentrações moderadas de estradiol inibem a hipófise, concentrações plasmáticas elevadas e sustentadas de estradiol (superiores a 200 pg/mL mantidas por mais de 36 a 48 horas pelo folículo dominante de Graaf) disparam uma resposta hipofisária reversa explosiva. Assinale a alternativa que descreve a consequência endócrina direta desse feedback positivo e o evento ovariano subsequente:",
        [
            "A elevação sustentada do estradiol sensibiliza intensamente os receptores de GnRH na adenoipófise e estimula neurônios hipotalâmicos de kisspeptina, provocando uma liberação súbita, maciça e sincronizada de gonadotrofinas conhecida como o 'Pico de LH' (acompanhado por um pico menor de FSH); esse surto de LH induz a retomada da meiose do oócito, a secreção de enzimas proteolíticas foliculares e a ruptura da parede ovariana com a expulsão do oócito secundário (Ovulação) cerca de 24 a 36 horas após o pico.",
            "O feedback positivo paralisa a circulação sanguínea no ovário provocando a morte celular de todos os folículos.",
            "O estradiol elevado estimula a produção imediata de leite materno sem que ocorra gravidez.",
            "O feedback positivo faz com que a hipófise destrua os receptores de LH parando o ciclo reprodutivo por um ano.",
            "A consequência direta é o desprendimento violento de todo o miométrio uterino em hemorragia aguda."
        ],
        "A",
        "Bases moleculares do feedback positivo de estrogênio: Na fase folicular tardia, o folículo pré-ovulatório maduro secreta estradiol em quantidades maciças. Nos neurônios do núcleo anteroventral periventricular (AVPV) do hipotálamo, o estradiol estimula a transcrição de kisspeptina, que superativa os neurônios de GnRH.",
        "Mecanismo do surto pré-ovulatório de LH (LH Surge): Simultaneamente, o estradiol aumenta a densidade de receptores de GnRH nas células gonadotróficas da adenoipófise; a resposta é a descarga coordenada e concentrada de LH na circulação, culminando na lise enzimática da túnica albugínea ovariana e liberação do oócito na tuba uterina."
    ),
    (
        "Em caso de fecundação do oócito na ampola da tuba uterina, o blastocisto resultante viaja até a cavidade uterina e inicia a implantação na mucosa endometrial por volta do 6º ao 7º dia pós-fertilização (Nidação). Para impedir que o endométrio descame sob a forma de menstruação — o que expulsaria o embrião recém-implantado —, as células da camada externa embrionária (o Sinciciotrofoblasto) passam a secretar precocemente na corrente sanguínea materna um hormônio peptídico vital. Qual é esse hormônio e qual é o seu mecanismo de resgate do corpo lúteo ovariano?",
        [
            "O hormônio é a Gonadotrofina Coriônica Humana (hCG), cuja subunidade beta atua ligando-se aos receptores de LH nas células do corpo lúteo no ovário materno, 'resgatando-o' da atrofia programada e mantendo a secreção contínua de altas taxas de progesterona e estrogênio, o que sustenta o endométrio vascularizado e impede a menstruação.",
            "O hormônio é a Insulina embrionária que queima a camada mucosa do útero para abrir espaço para o feto.",
            "O embrião secreta adrenalina pura que paralisa os batimentos cardíacos dos ovários maternos.",
            "O hormônio é o glucagon placentário que dissolve as trompas uterinas para fixar o saco amniótico.",
            "O sinciciotrofoblasto secreta testosterona que transforma o útero em um órgão cartilaginoso rígido."
        ],
        "A",
        "Sinalização bioquímica da gravidez inicial: O corpo lúteo tem uma vida útil autolimitada de cerca de 14 dias se depender apenas do LH hipofisário materno (que cai pelo feedback negativo da progesterona).",
        "Ação mimética do hCG: O sinciciotrofoblasto do embrião produz hCG, uma molécula estruturalmente análoga ao LH com meia-vida plasmática muito mais longa. O hCG liga-se aos receptores LH/CG do corpo lúteo ovariano, transformando-o no 'Corpo Lúteo Gravídico', garantindo produção maciça de progesterona durante as primeiras 8 a 10 semanas de gestação até que a placenta assuma a esteroidogênese definitiva (a base do teste de gravidez)."
    ),
    (
        "No interior dos testículos humanos, a espermatogênese ocorre no epitélio germinativo dos túbulos seminíferos. Esse microambiente é hermeticamente isolado da corrente sanguínea e do sistema imunológico circulante por uma estrutura fisiológica de extrema relevância: a 'Barreira Hematotesticular' (Blood-Testis Barrier - BTB). Formada por complexas junções de oclusão (Tight Junctions) entre as membranas laterais de Células de Sertoli vizinhas, qual é a razão biológica indispensável para a existência dessa barreira?",
        [
            "Impedir que os linfócitos e anticorpos do sistema imunológico da própria pessoa entrem em contato com os espermatócitos e espermátides em diferenciação meiótica, pois essas células haploides expressam antígenos de superfície novos e exclusivos que seriam reconhecidos como 'estranhos' (não próprios), deflagrando um ataque autoimune destrutivo que causaria orquite autoimune e infertilidade.",
            "Impedir que a água doce do corpo entre nos testículos congelando as mitocôndrias dos espermatozoides.",
            "Evitar que os espermatozoides viajem pelas artérias até o cérebro onde causariam confusão mental.",
            "Bloquear a entrada de oxigênio nos túbulos porque espermatozoides sobrevivem apenas no vácuo espacial.",
            "A barreira serve exclusivamente para impedir que a urina passe pelos canais seminíferos."
        ],
        "A",
        "Tolerância imunológica e antígenos pós-puberais: O sistema imunológico desenvolve tolerância a antígenos próprios na vida intrauterina e primeiros meses de vida. No entanto, a meiose e a espermatogênese iniciam-se apenas na puberdade; espermatócitos haploides exibem novos antígenos de diferenciação celular nunca antes vistos pelos leucócitos.",
        "Função imuno-privilegiada da Barreira Hematotesticular: As junções oclusivas basolaterais entre células de Sertoli criam um compartimento adluminal imunologicamente privilegiado. Além de controlar minuciosamente a composição química do fluido tubular (rico em potássio, aminoácidos e ABP), a BTB veda a passagem de macrófagos e imunoglobulinas, prevenindo reações autoimunes esterilizantes contra os próprios gametas do indivíduo."
    ),
    (
        "A endocrinologia molecular classifica os hormônios em duas grandes classes químicas com mecanismos de transdução de sinal celular inteiramente distintos: hormônios esteroides lipossolúveis (como testosterona, estradiol e progesterona, derivados do colesterol) e hormônios peptídicos/glicoproteicos hidrossolúveis (como GnRH, LH e FSH). Assinale a alternativa que compara com precisão o mecanismo de ação molecular dessas duas classes sobre suas respectivas células-alvo:",
        [
            "Os hormônios esteroides atravessam livremente a bicamada fosfolipídica da membrana plasmática por difusão simples e ligam-se a receptores intracelulares (citosólicos ou nucleares), atuando no núcleo como fatores de transcrição que modulam diretamente a expressão de genes específicos; já os hormônios peptídicos não atravessam a membrana, ligando-se a receptores de superfície acoplados à proteína G e ativando cascatas de segundos mensageiros (como o AMP cíclico e cálcio intracelular).",
            "Os hormônios esteroides entram na célula através de canais de sódio e os hormônios peptídicos atravessam por osmose pura.",
            "Ambas as classes ligam-se exclusivamente a ribossomos mitocondriais sem interagir com DNA ou membranas.",
            "Os hormônios peptídicos entram no núcleo celular e os hormônios esteroides atuam apenas fora do corpo na transpiração.",
            "Os hormônios esteroides dissolvem as membranas celulares matando a célula-alvo após a entrega do sinal."
        ],
        "A",
        "Mecanismo de ação genômica dos esteroides sexuais: Por sua natureza lipídica apolar derivada do colesterol, testosterona e estrogênio difundem-se passivamente pela membrana plasmática celular. Ligam-se a receptores nucleares específicos (AR, ERα, ERβ, PR); o complexo hormônio-receptor dimeriza-se, liga-se a sequências regulatórias do DNA (Elementos de Resposta a Hormônios - HRE) e recruta coativadores, modulando a síntese de novo mRNA e proteínas estruturais (efeito mais lento e duradouro).",
        "Mecanismo de segundos mensageiros dos peptídeos (FSH/LH): Como glicoproteínas hidrofílicas de alta massa molecular, LH e FSH não penetram na célula. Acoplam-se a receptores de sete domínios transmembrana (GPCR) na superfície; a subunidade Gs ativa a enzima adenilil ciclase, convertendo ATP em AMPc; este ativa a Proteína Quinase A (PKA), que fosforila enzimas citoplasmáticas e fatores transcricionais CREB, gerando respostas metabólicas imediatas."
    ),
    (
        "A neurociência do desenvolvimento explica que a maior impulsividade, busca por sensações intensas, oscilações emocionais e vulnerabilidade à pressão de pares sociais na adolescência não decorrem de 'falhas de caráter', mas sim do modelo neurobiológico dos Sistemas Duplos (Dual Systems Model). Esse modelo postula um amadurecimento heterocrônico (descompasso temporal) entre duas redes cerebrais centrais:\n1. O Sistema Socioemocional / Recompensa (estruturas subcorticais do sistema límbico, como a amígdala e o estriado ventral/núcleo accumbens, ricas em receptores dopaminérgicos acentuadamente ativados pelos esteroides sexuais puberais);\n2. O Sistema de Controle Cognitivo / Executivo (córtex pré-frontal dorsolateral e ventromedial, responsável pelo planejamento estratégico, ponderação de custos-benefícios e inibição voluntária de impulsos).\nQual afirmativa reflete a dinâmica temporal e funcional desse modelo neurocientífico?",
        [
            "O sistema socioemocional e de recompensa hiperativa-se cedo sob a torrente hormonal da puberdade (gerando alta sensibilidade a novidades e validação social), enquanto o córtex pré-frontal executivo passa por uma lenta maturação estrutural (poda sináptica e mielinização) que só se completa por volta dos 22 a 25 anos de idade, criando uma 'janela temporal de vulnerabilidade' onde o acelerador emocional opera à frente do freio cognitivo.",
            "O córtex pré-frontal atinge maturidade máxima aos 10 anos de idade e o sistema límbico atrofia-se para sempre na puberdade.",
            "Ambos os sistemas cerebrais amadurecem de forma rigorosamente sincronizada em exatamente 24 horas no dia da menarca.",
            "O cérebro do adolescente perde todas as conexões dopaminérgicas tornando-se insensível a sensações de prazer.",
            "O modelo demonstra que adolescentes possuem capacidades de planejamento cognitivo idênticas às de adultos de 50 anos."
        ],
        "A",
        "Neurobiologia do desenvolvimento encefálico adolescente: A puberdade deflagra um remodelamento neuroquímico maciço; a densidade de receptores de dopamina e a reatividade da amígdala disparam na transição puberal, amplificando o valor subjetivo de recompensas imediatas e a sensibilidade à aprovação do grupo de pares.",
        "A assincronia do córtex pré-frontal (PFC): As áreas associativas pré-frontais são as últimas regiões do encéfalo humano a completar a mielinização axonal e a poda sináptica (processo que avança até a terceira década de vida). Essa defasagem funcional entre o sistema emocional hiper-reativo e os circuitos de freio inibitório pré-frontal explica por que adolescentes compreendem os riscos racionalmente, mas tomam decisões impulsivas em ambientes de excitação social."
    ),
    (
        "Na espécie humana, os testículos descem da cavidade abdominal para o saco escrotal (escroto) durante o desenvolvimento fetal tardio através dos canais inguinais. Essa localização anatômica externa e a existência de mecanismos termorreguladores especializados (como o músculo cremaster, o dartos e o Plexo Venoso Pampiniforme que realiza troca de calor em contracorrente com a artéria testicular) são adaptações evolutivas cruciais. Qual é a exigência biofísica e celular que fundamenta a localização escrotal e qual é a consequência da falha na descida testicular (Criptorquidia não tratada)?",
        [
            "A espermatogênese humana normal exige uma temperatura de 2 °C a 3 °C inferior à temperatura central do corpo humano (deve operar a cerca de 34 °C a 35 °C em vez de 37 °C), pois a temperatura abdominal central provoca apoptose de espermatogônias e desnaturação de enzimas meióticas; a criptorquidia mantida após a infância leva à degeneração do epitélio seminífero, azoospermia (esterilidade) e risco até 10 vezes maior de câncer testicular de células germinativas na idade adulta.",
            "A localização externa serve exclusivamente para impedir que os testículos ocupem o espaço dos rins.",
            "Testículos no interior do abdômen produzem dez vezes mais espermatozoides de velocidade supersônica.",
            "A temperatura corporal de 37 °C transforma os espermatozoides em óvulos femininos por mutação térmica.",
            "A criptorquidia é uma condição benéfica que confere imunidade contra qualquer tipo de infecção bacteriana."
        ],
        "A",
        "Termorregulação e homeostase da espermatogênese: O complexo vascular do plexo pampiniforme atua como um trocador de calor em contracorrente: o sangue arterial quente que desce da aorta a 37 °C transfere calor para as múltiplas veias pampiniformes que sobem com sangue resfriado a 34 °C, garantindo que o sangue arterial alcance o parênquima testicular na temperatura ótima de 34,5 °C.",
        "Patologia da criptorquidia: Se o testículo permanecer retido no abdômen ou canal inguinal sob 37 °C contínuos, as células de Leydig continuam produzindo testosterona (caracteres sexuais secundários normais), mas as células germinativas e espermatócitos entram em apoptose térmica massiva; se não corrigida cirurgicamente (orquidopexia) precocemente, a consequência é a fibrose tubular, infertilidade definitiva e malignização celular."
    ),
    (
        "Em ambos os sexos, a enzima 'Aromatase' (membro da superfamília do citocromo P450, codificada pelo gene CYP19A1) catalisa a conversão irreversível de androgênios em estrogênios (transforma a androstenediona em estrona e a testosterona em estradiol) no tecido adiposo periférico, nas gônadas, nos ossos e no encéfalo. Qual é o papel biológico surpreendente e indispensável desempenhado pelo ESTRADIOL (derivado da aromatização da testosterona) no organismo masculino durante a fase final do estirão puberal?",
        [
            "O estradiol é o hormônio biologicamente responsável por promover a fusão e o fechamento completo das placas epifisárias cartilaginosas dos ossos longos tanto em homens quanto em mulheres, cessando o crescimento estatural e definindo a altura adulta final; homens portadores de mutações congênitas com deficiência total de aromatase continuam crescendo linearmente sem parar na idade adulta, desenvolvendo estatura gigante desproporcional e osteoporose severa.",
            "O estradiol nos homens é responsável por transformar os ossos do crânio em placas flexíveis de borracha.",
            "O estradiol impede que o homem desenvolva massa muscular esquelética transformando músculos em água.",
            "A aromatase serve exclusivamente para destruir a testosterona acumulada nos pulmões durante o canto.",
            "O estradiol bloqueia a produção de glóbulos brancos tornando o homem alérgico ao ar atmosférico."
        ],
        "A",
        "Aromatização periférica e fechamento epifisário: Historicamente acreditava-se que a testosterona fechava os ossos nos homens e o estrogênio nas mulheres. A descoberta de homens com mutações inativadoras do gene da aromatase ou do receptor de estrogênio alfa (ERα) desfez esse dogma: esses pacientes atingiram mais de 2,05 m de altura e continuavam crescendo aos 30 anos com placas epifisárias abertas e ossos desmineralizados.",
        "Sinergia no estirão e parada do crescimento: Níveis baixos de estrogênio no início da puberdade estimulam o estirão estatural em ambos os sexos; no entanto, o aumento progressivo e cumulativo dos níveis locais de estradiol nos condrócitos ao final da puberdade induz a senescência da cartilagem de conjugação e a calcificação osteogênica terminal (fechamento epifisário), encerrando em definitivo o crescimento longitudinal dos membros."
    ),
    (
        "A administração clandestina e o abuso de Esteroides Anabolizantes Androgênicos (EAA sintéticos derivados da testosterona, como estanozolol, nandrolona e oxandrolona) por adolescentes ou adultos com finalidades puramente estéticas de hipertrofia muscular acelerada deflagram um severo colapso no funcionamento do Eixo Hipotálamo-Hipófise-Testicular endógeno. Assinale a afirmativa que explica a cascata fisiopatológica e as consequências reprodutivas diretas provocadas por essa prática:",
        [
            "As doses suprafisiológicas de androgênios exógenos exercem um feedback negativo maciço e sustentado sobre o hipotálamo e a hipófise, suprimindo quase a zero a secreção de GnRH, LH e FSH; privados de LH e FSH, os testículos entram em atrofia física (atrofia testicular), a síntese de testosterona endógena e a espermatogênese são totalmente paralisadas (azoospermia e infertilidade), e o excesso de esteroide pode ser aromatizado em estrogênios no tecido mamário, provocando ginecomastia (crescimento de mamas masculinas).",
            "Os anabolizantes aumentam a fertilidade masculina em quinhentos por cento gerando quádruplos em toda relação.",
            "Os esteroides sintéticos transformam os testículos em órgãos vitais imunes ao envelhecimento celular.",
            "O uso de anabolizantes reduz a massa muscular esquelética transformando o usuário em criança pré-puberal.",
            "Os anabolizantes não interferem nos hormônios hipofisários atuando exclusivamente nas unhas das mãos."
        ],
        "A",
        "Farmacodinâmica da supressão do eixo HHG: Níveis sanguíneos de androgênios sintéticos 10 a 50 vezes superiores aos fisiológicos saturam os receptores de androgênios no hipotálamo e hipófise; a liberação pulsátil de GnRH cessa e o LH/FSH cai para níveis indetectáveis.",
        "Efeitos hipogonadais secundários: Sem LH, as células de Leydig atrofiam-se e a concentração de testosterona intratesticular desaba; sem FSH e sem testosterona local nos túbulos, a espermatogênese colapsa gerando oligospermia severa ou azoospermia (ausência total de espermatozoides). Simultaneamente, frações de esteroides aromatizáveis são convertidas em estradiol pela aromatase do tecido adiposo peitoral, deflagrando proliferação ductal mamária dolorosa e irreversível (ginecomastia), além de disfunção hepática e risco cardiovascular agudo."
    ),
    (
        "A dinâmica molecular e vascular que desencadeia a descamação do endométrio na menstruação envolve um sofisticado controle parácrino mediado pela retirada hormonal de progesterona na fase lútea tardia. O desabamento dos níveis de progesterona desestabiliza as membranas dos lisossomos celulares e desinibe a síntese de enzimas degradadoras de tecidos e mediadores inflamatórios. Qual é a sequência de eventos vasculares e enzimáticos locais que culmina na eliminação do fluxo menstrual?",
        [
            "A queda da progesterona dispara a produção de prostaglandina PGF₂α e endotelina-1, que provocam vasoconstrição e espasmos intensos e prolongados nas arteríolas espirais da camada funcional do endométrio; a isquemia resultante causa necrose celular e ativa enzimas proteolíticas da família das Metaloproteinases de Matriz (MMP), que degradam o colágeno e a matriz extracelular; com o relaxamento vascular subsequente, o sangue extravasa das arteríolas rompidas desprendendo os fragmentos necróticos do endométrio através do colo uterino.",
            "A queda de progesterona faz com que o útero se contraia expulsando apenas água mineral alcalina sem sangue.",
            "As arteríolas espirais dilatam-se indefinidamente absorvendo todo o oxigênio da cavidade pélvica.",
            "O endométrio se transforma em cartilagem dura que é digerida por bactérias da flora intestinal.",
            "A menstruação é provocada pelo rompimento espontâneo de folículos ovarianos que explodem na cavidade uterina."
        ],
        "A",
        "Mecanismos moleculares da descamação endometrial: O estroma endometrial saudável é sustentado pela progesterona; sua retirada desreprime genes que codificam metaloproteinases de matriz (colagenases, estromelisinas e gelatinases - MMP-1, MMP-3 e MMP-9).",
        "Cascata isquêmica e hemostasia dinâmica: Prostaglandinas vasoconstritoras (PGF2α) colapsam as arteríolas espirais; o tecido funcional sofre hipóxia severa e necrose isquêmica. Quando as arteríolas sofrem vasodilatação reflexa, a pressão hidrostática rompe os capilares já enfraquecidos pelas MMPs; a hemorragia intersticial lava os fragmentos necróticos da camada funcional, poupando a camada basal (que retém células-tronco para reconstruir o endométrio no ciclo seguinte sob estímulo do estrogênio)."
    ),
    (
        "No contexto da bioética, da saúde pública e da legislação brasileira (em consonância com a Constituição Federal, o Estatuto da Criança e do Adolescente - ECA e as Resoluções do Conselho Federal de Medicina - CFM), qual é a diretriz normativa que rege o atendimento médico e multiprofissional de adolescentes que buscam orientação sobre saúde sexual e métodos contraceptivos nos serviços de saúde do SUS?",
        [
            "O adolescente tem direito assegurado à consulta individualizada e sigilosa sem a presença obrigatória de pais ou responsáveis, bem como à prescrição de métodos contraceptivos e testagem preventiva, desde que o profissional avalie que o jovem possui maturidade e discernimento bioético para compreender sua condição, resguardando-se a quebra de sigilo exclusivamente em situações de risco de vida ou vulnerabilidade grave (como abusos ou violência sexual).",
            "O médico é legalmente obrigado a denunciar o adolescente à polícia caso ele solicite preservativos em postos de saúde.",
            "O atendimento médico a menores de 18 anos é estritamente proibido no Brasil sem autorização judicial de um juiz federal.",
            "O profissional de saúde deve afixar o prontuário médico do adolescente no mural público da escola para conhecimento de todos.",
            "Adolescentes não possuem direito a nenhuma informação sobre contracepção antes de completarem 21 anos de idade."
        ],
        "A",
        "Diretrizes bioéticas do CFM e Ministério da Saúde para adolescentes: O Código de Ética Médica (Artigo 74) e o Parecer CFM nº 25/2013 garantem expressamente o sigilo médico ao adolescente que possui capacidade de avaliação de sua própria saúde sexual e reprodutiva.",
        "Autonomia e proteção integral: Exigir a presença compulsória dos pais afastaria os jovens do sistema de saúde, aumentando drasticamente as taxas de gravidez não planejada na adolescência e a contaminação por ISTs. O sigilo só pode ser quebrado em situações de extrema gravidade (risco iminente à vida, ideação suicida ou suspeita/confirmação de violência e exploração sexual de vulnerável), onde a proteção do jovem sobrepõe-se ao dever de sigilo."
    ),
    (
        "A esteroidogênese nas células de Leydig do interstício testicular depende da transdução de sinal acoplada ao hormônio luteinizante (LH). Quando o LH circulante se liga ao seu receptor transmembrana acoplado à proteína Gs, desencadeia uma cascata bioquímica que viabiliza o transporte intramitocondrial do colesterol e a síntese final de testosterona. Qual proteína carreadora e qual enzima mitocondrial inicial catalisam a etapa limitante da conversão do colesterol em pregnenolona?",
        [
            "A proteína reguladora aguda da esteroidogênese (StAR) transporta o colesterol da membrana mitocondrial externa para a interna, onde a enzima de clivagem da cadeia lateral do colesterol (CYP11A1 / P450scc) converte o colesterol em pregnenolona.",
            "A hemoglobina sanguínea transporta o colesterol para os ribossomos, onde a enzima amilase salivar cliva os lipídios em testosterona pura.",
            "A insulina pancreática quebra o colesterol em glicogênio livre no núcleo celular das células de Sertoli.",
            "A miosina muscular queima o colesterol diretamente no citoplasma através do ciclo de Krebs para produzir testosterona gasosa.",
            "A enzima pepsina gástrica transporta o colesterol para as vesículas sinápticas dos neurônios espinhais."
        ],
        "A",
        "Etapa limitante da esteroidogênese: A entrada de colesterol na mitocôndria é mediada pela proteína StAR (Steroidogenic Acute Regulatory protein), estimulada pela ativação da adenilato ciclase e da proteína quinase A (PKA) após a ligação do LH ao seu receptor.",
        "Atividade enzimática da CYP11A1 (P450scc): Na crista mitocondrial interna, a enzima citocromo P450 de clivagem da cadeia lateral remove seis carbonos do colesterol gerando pregnenolona de 21 carbonos, que segue a rota enzimática no retículo endoplasmático liso para gerar testosterona."
    ),
    (
        "No modelo bifolicular da esteroidogênese ovariana ('teoria de duas células, duas gonadotrofinas'), a síntese dos altos níveis de estradiol que precedem a ovulação requer a cooperação metabólica estreita e coordenada entre dois tipos celulares distintos do folículo maduro sob ação do LH e do FSH. Como se processa essa cooperação bioquímica?",
        [
            "As células da teca interna captam colesterol e, estimuladas pelo LH, sintetizam androgênios (androstenediona e testosterona); esses androgênios difundem-se para as células da granulosa vizinhas, onde o FSH estimula a enzima aromatase (CYP19A1) a convertê-los em estrona e estradiol.",
            "As células da teca produzem estrogênio puro que é destruído pelas células da granulosa para impedir a ovulação precoce.",
            "As células da granulosa sintetizam testosterona sob estímulo do LH e a teca excreta esse hormônio pela urina.",
            "Ambas as células produzem progesterona gasosa que é convertida em glicose pelo endométrio sem intervenção enzimática.",
            "O FSH atua apenas nas células da teca para quebrar glicose e o LH atua nas células da granulosa para captar vitamina D."
        ],
        "A",
        "Bioquímica da cooperação celular ovariana: As células da teca expressam receptores de LH e enzimas como 17α-hidroxilase, mas carecem de aromatase; por isso, convertem colesterol em androgênios (androstenediona e testosterona).",
        "Atividade da aromatase nas células da granulosa: As células da granulosa expressam receptores de FSH, que via PKA ativam fortemente o gene da aromatase (CYP19A1); como não sintetizam androgênios de novo, elas aromatizam os precursores recebidos da teca, gerando 17β-estradiol que sustenta o pico ovulatório."
    ),
    (
        "A regulação da prolactina (PRL) pelo hipotálamo difere da maioria dos hormônios adeno-hipofisários por estar sob controle predominantemente inibitório tônico exercido pela dopamina tuberoinfundibular. Situações clínicas ou farmacológicas que causam hiperprolactinemia crônica em adolescentes interferem diretamente na fertilidade e na maturação puberal. Qual é o mecanismo neuroendócrino pelo qual o excesso de prolactina compromete o eixo reprodutivo?",
        [
            "A prolactina elevada suprime a expressão do gene Kiss-1 e inibe os neurônios secretores de kisspeptina no hipotálamo, bloqueando a liberação pulsátil de GnRH; consequentemente, os níveis de LH e FSH caem, culminando em amenorreia em meninas e perda de libido ou hipogonadismo em meninos.",
            "A prolactina acelera a ovulação de 10 óvulos simultâneos por dia até o esgotamento total dos ovários em menos de um mês.",
            "A prolactina destrói a tireoide impedindo a produção de melanina na pele e causando cegueira noturna.",
            "A dopamina se une à prolactina na corrente sanguínea transformando-se em testosterona cristalina.",
            "O excesso de prolactina estimula a produção excessiva de adrenalina pelas supra-renais, provocando queima acelerada de gordura."
        ],
        "A",
        "Controle hipotalâmico da prolactina e eixo HHG: A prolactina exerce retroalimentação curta ativando os neurônios dopaminérgicos hipotalâmicos, mas quando patologicamente elevada atua diretamente nos receptores de PRL dos neurônios kisspeptinérgicos e GnRHérgicos.",
        "Inibição da pulsatilidade de GnRH: A diminuição dos pulsos de GnRH induzida pela hiperprolactinemia resulta em secreção inadequada de gonadotrofinas (LH e FSH), levando a anovulação, oligomenorreia/amenorreia secundária, galactorreia e hipoestrogenismo/hipotestosteronismo."
    ),
    (
        "O Hormônio Anti-Mülleriano (AMH) e a Inibina B são glicoproteínas da superfamília TGF-β produzidas pelas gônadas com funções marcadoras e regulatórias vitais. No sexo feminino em idade fértil, o AMH desempenha um papel quantitativo crucial na dinâmica folicular ovariana. Qual é a principal aplicação clínica do AMH e como ele atua no recrutamento folicular?",
        [
            "O AMH é secretado pelas células da granulosa de folículos pré-antrais e antrais pequenos, servindo como índice direto da reserva folicular ovariana; atua inibindo o recrutamento inicial de folículos primordiais e atenuando a sensibilidade folicular ao FSH, evitando a exaustão oocitária precoce.",
            "O AMH é sintetizado pelo útero durante a menstruação para dissolver os ossos da bacia e facilitar o parto futuro.",
            "O AMH é uma enzima hepática que mede a quantidade de gordura acumulada no cérebro durante a adolescência.",
            "O AMH tem como função única induzir o crescimento do endométrio após a menopausa na velhice.",
            "O AMH estimula todos os folículos ovarianos a amadurecerem simultaneamente a cada 15 dias."
        ],
        "A",
        "Origem e função do AMH na foliculogênese: Produzido pelas células da granulosa dos folículos em crescimento até cerca de 8 mm de diâmetro, o AMH atua como um freio parácrino, regulando a transição de folículos de repouso (primordiais) para a fase de crescimento ativo.",
        "Marcador de reserva funcional ovariana: Como os níveis séricos de AMH não sofrem grandes oscilações ao longo do ciclo menstrual, sua dosagem reflete com precisão o pool de folículos em crescimento, sendo padrão-ouro na avaliação da reserva ovariana e diagnóstico de SOP."
    ),
    (
        "A Síndrome de Kallmann é uma desordem genética caracterizada pela associação de hipogonadismo hipogonadotrófico congênito e anosmia ou hiposmia (ausência ou diminuição do olfato). Esse quadro patológico decorre de uma anomalia ontogenética durante o desenvolvimento embrionário inicial. Qual falha embriológica específica explica a manifestação simultânea das alterações olfatórias e reprodutivas nessa síndrome?",
        [
            "Uma falha na migração dos neurônios secretores de GnRH a partir da placóide olfatória embrionária ao longo dos axônios do nervo vomeronasal em direção ao hipotálamo rostral, impedindo a colonização normal do hipotálamo e o desenvolvimento dos bulbos olfatórios.",
            "Um defeito genético nos dentes de leite que perfuram os nervos da língua e destroem os receptores de paladar e a bexiga.",
            "A perda total das células de Sertoli nos rins durante a gestação por excesso de vitamina C materna.",
            "Uma degeneração espontânea da medula óssea causada por infecção bacteriana nos olhos do feto.",
            "O fechamento precoce das fontanelas do crânio que esmaga os ovários e a glândula tireoide."
        ],
        "A",
        "Embriogênese dos neurônios de GnRH: Diferente da maioria dos neurônios do sistema nervoso central, os neurônios secretores de GnRH têm origem extracraniana na placóide olfatória e migram durante a embriogênese cruzando a lâmina cribriforme até o hipotálamo.",
        "Bases moleculares da Síndrome de Kallmann: Mutações em genes como KAL1 (anosmina-1) e FGFR1 comprometem as vias de sinalização essenciais para essa migração celular e para o axônio olfatório, resultando em aplasia/hipoplasia dos bulbos olfatórios e ausência de GnRH funcional no hipotálamo."
    ),
    (
        "Durante a puberdade, ocorrem alterações fisiológicas profundas no ciclo sono-vigília dos adolescentes, mediadas pela regulação do ritmo circadiano e da secreção de melatonina pela glândula pineal. Essa cronobiologia particular impacta o rendimento escolar matutino e a dinâmica neuroendócrina. Qual é a alteração fisiológica típica do ritmo circadiano do adolescente e sua relação com a secreção puberal de gonadotrofinas?",
        [
            "Ocorre um atraso fisiológico de fase de cerca de duas horas no ciclo circadiano, com início mais tardio da secreção noturna de melatonina e aumento da resistência ao sono no início da noite, coincidindo com o aumento da liberação pulsátil noturna de GnRH e LH durante os estágios de sono profundo não-REM.",
            "O adolescente passa a secretar melatonina apenas ao meio-dia, provocando sonolência durante o almoço e vigília total durante a madrugada inteira.",
            "A glândula pineal atrofia completamente na puberdade, cessando definitivamente a secreção de melatonina até a terceira idade.",
            "Ocorre um avanço de fase em que os adolescentes sentem necessidade fisiológica de adormecer às 18 horas e acordar às 3 horas da manhã.",
            "A secreção de LH e FSH só ocorre quando o indivíduo está exposto diretamente à luz solar forte do meio-dia."
        ],
        "A",
        "Atraso fisiológico de fase do sono: Modificações hormonais e de maturação do núcleo supraquiasmático (relógio circadiano mestre) retardam a curva de secreção da melatonina, gerando preferência vespertina natural na adolescência.",
        "Acoplamento neuroendócrino com o sono profundo: No início e meio da puberdade, os pulsos de GnRH e gonadotrofinas (LH) exibem grande dependência do sono de ondas lentas (NREM N3); a privação crônica de sono prejudica a ritmicidade neuroendócrina e o rendimento neurocognitivo."
    ),
    (
        "A Síndrome dos Ovários Policísticos (SOP) frequentemente inicia suas manifestações clínicas durante a transição puberal, desafiando o diagnóstico diferencial com as variações fisiológicas normais da adolescência. O quadro patogênico da SOP envolve uma complexa intersecção metabólico-endócrina. Qual mecanismo fisiopatológico central associa a resistência insulínica ao hiperandrogenismo e à anovulação observados na SOP?",
        [
            "A hiperinsulinemia compensatória estimula diretamente as células da teca ovariana a aumentar a expressão da enzima CYP17A1 e a produção de androgênios, além de inibir a síntese hepática da globulina transportadora de hormônios sexuais (SHBG), elevando a fração de testosterona livre que perturba o feedback hipofisário e a seleção folicular.",
            "A insulina em excesso destrói as mitocôndrias ovarianas transformando todo o colesterol em líquido prostático.",
            "A ausência total de insulina impede as células de captar estrogênio, gerando diminuição de todos os hormônios androgênicos corporais.",
            "A insulina se liga aos ossos longos estimulando a queima acelerada de cálcio e a destruição dos folículos pela tireoide.",
            "O excesso de insulina estimula a hipófise a produzir exclusivamente prolactina, cessando o crescimento corporal."
        ],
        "A",
        "Fisiopatologia do hiperandrogenismo mediado por insulina: A insulina atua sinergicamente com o LH nos receptores de IGF-1 e nos receptores de insulina das células da teca, hiperativando as enzimas esteroidogênicas responsáveis pela síntese androgênica.",
        "Efeito na SHBG e anovulação: No fígado, a hiperinsulinemia suprime a transcrição gênica da SHBG, aumentando a fração biodisponível (livre) de testosterona; o ambiente hiperandrogênico intraovariano promove atresia prematura dos folículos e anovulação crônica."
    ),
    (
        "Os hormônios esteroides sexuais (como testosterona, estradiol e progesterona) atuam por mecanismos moleculares intracelulares que diferem fundamentalmente dos mecanismos mediados por segundos mensageiros dos hormônios peptídicos. Como se dá a sinalização molecular clássica (genômica) exercida pelos esteroides sexuais em suas células-alvo?",
        [
            "Sendo moléculas lipossolúveis, atravessam a bicamada lipídica da membrana plasmática por difusão simples e ligam-se a receptores nucleares ou citoplasmáticos específicos; o complexo hormônio-receptor dimeriza-se, transloca-se ao núcleo e atua como fator de transcrição ligando-se a Elementos de Resposta a Hormônios (HRE) no DNA, modulando a transcrição de genes-alvo.",
            "Fixam-se a poros proteicos externos e geram corrente elétrica que despolariza a membrana sem nunca entrar na célula.",
            "São digeridos nos lisossomos e transformados em ATP que é queimado nas mitocôndrias para gerar calor corporal.",
            "Ligam-se a canais de sódio na membrana celular, bombeando água para dentro do citoplasma até explodir a célula.",
            "Atuam exclusivamente fora das células, cristalizando a matriz extracelular para impedir a passagem de vírus."
        ],
        "A",
        "Mecanismo de ação genômica dos esteroides: Os receptores nucleares de esteroides (como AR, ERα, ERβ, PR) pertencem a uma superfamília de receptores associados a chaperonas (como HSP90); com a ligação do ligante, a chaperona se dissocia e o receptor homodimeriza.",
        "Modulação transcricional específica: O complexo dimerizado reconhece sequências específicas de DNA promotoras denominadas HRE (Hormone Response Elements) e recruta coativadores ou correspressores, alterando a taxa de síntese de RNAm e síntese proteica específica do tecido."
    ),
    (
        "A diferenciação clínica e etiológica entre Puberdade Precoce Central (PPC) e Puberdade Precoce Periférica (PPP) é determinante para a correlação diagnóstica e a conduta terapêutica no manejo pediátrico. Quais são as características biológicas e os níveis hormonais que distinguem a Puberdade Precoce Central da Puberdade Precoce Periférica?",
        [
            "A Puberdade Precoce Central é dependente de GnRH, decorrente da reativação prematura do eixo HHG com pulsatilidade de GnRH e elevação de LH e FSH compatíveis com estágio puberal; já a Puberdade Precoce Periférica independe de GnRH, sendo causada pela secreção autônoma de esteroides sexuais por tumores gonadais, adrenais ou cistos, apresentando níveis suprimidos de gonadotrofinas (LH e FSH basais indetectáveis).",
            "A Central ocorre apenas na velhice e a Periférica acomete exclusivamente recém-nascidos do sexo masculino.",
            "A Central não altera os hormônios no sangue e a Periférica é caracterizada pela ausência de qualquer sinal de caracteres sexuais secundários.",
            "Ambas apresentam níveis nulos de estrogênio e testosterona, sendo causadas exclusivamente por deficiência de ferro no sangue.",
            "Na Central os níveis de LH caem a zero enquanto na Periférica o GnRH sobe a níveis cem vezes superiores ao normal."
        ],
        "A",
        "Fisiopatologia da Puberdade Precoce Central (verdadeira): Ativação idiopática ou decorrente de lesões do SNC (hamartomas hipotalâmicos) dos neurônios secretores de GnRH, exibindo resposta puberal no teste de estímulo com análogo de GnRH.",
        "Fisiopatologia da Puberdade Precoce Periférica (pseudopuberdade precoce): Secreção ectópica ou autônoma de androgênios/estrogênios (hiperplasia adrenal congênita, tumores de Leydig/granulosa, Síndrome de McCune-Albright) que, por retroalimentação negativa potente, mantêm as gonadotrofinas hipofisárias totalmente suprimidas."
    ),
    (
        "Durante a adolescência, a remodelação neuroquímica no sistema nervoso central interage com as flutuações hormonais puberais, influenciando a regulação do humor, a busca por recompensas e a vulnerabilidade a transtornos afetivos. Qual neurotransmissor está diretamente implicado na hiper-reatividade do circuito de recompensa mesolímbico ventral diante de estímulos prazerosos ou sociais na puberdade?",
        [
            "A dopamina, cuja densidade de receptores e liberação fásica aumentam significativamente nas vias mesolímbicas (notadamente no núcleo accumbens), tornando os adolescentes biologicamente mais sensíveis a incentivos de recompensa imediata e aprovação de pares enquanto o controle inibitório pré-frontal ainda amadurece.",
            "A acetilcolina, que paralisa todas as sinapses motoras da medula espinhal durante momentos de estresse escolar.",
            "A adrenalina, que atua impedindo a passagem de oxigênio para os neurônios do córtex cerebral.",
            "O ácido lático, que é liberado nos ventrículos cerebrais causando sonolência após as refeições ricas em açúcar.",
            "A gastrina estomacal, que viaja pelos nervos ópticos para provocar alucinações visuais diárias nos jovens."
        ],
        "A",
        "Neurobiologia do sistema de recompensa na adolescência: O sistema dopaminérgico mesolímbico atinge um pico de sensibilidade durante a puberdade, gerando maior responsividade fásica à dopamina no núcleo accumbens em resposta a novidades e riscos.",
        "Assimetria maturacional com o córtex pré-frontal: Enquanto o sistema de recompensa e o sistema límbico estão hiper-reativos sob influxo dos esteroides gonadais, os circuitos fronto-estriatais regulatórios (envolvendo GABA e serotonina) ainda passam por mielinização e poda sináptica, explicando comportamentos de impulsividade e busca por validação social."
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

    caminho_final = "content/fundamental-2/8-ano/ciencias/cap-08-puberdade-hormonios-sistema-nervoso/ebooks/ef08ci08-exercicios.md"
    arquivo_temporario = "temp_draft.md"

    linhas = []
    linhas.append("---")
    linhas.append('série: "8º Ano"')
    linhas.append('disciplina: "Ciências"')
    linhas.append('unidade_temática: "Vida e evolução"')
    linhas.append('objeto_de_conhecimento: "Puberdade e sistema endócrino"')
    linhas.append("habilidades:")
    linhas.append('  - "EF08CI08"')
    linhas.append('ebook_fonte: "content/fundamental-2/8-ano/ciencias/cap-08-puberdade-hormonios-sistema-nervoso/ebooks/ef08ci08.md"')
    linhas.append("total_exercicios: 60")
    linhas.append('distribuicao: "20 básicos, 20 intermediários, 20 difíceis"')
    linhas.append('nivel_dificuldade: "Gradual (Básico ao Difícil)"')
    linhas.append('tempo_estimado_resolucao: "120 minutos"')
    linhas.append('status_de_revisao: "Homologado"')
    linhas.append("palavras_chave:")
    linhas.append('  - "puberdade"')
    linhas.append('  - "hormônios sexuais"')
    linhas.append('  - "hipotálamo e hipófise"')
    linhas.append('  - "testosterona"')
    linhas.append('  - "estrogênio e progesterona"')
    linhas.append('  - "ciclo menstrual"')
    linhas.append('  - "caracteres sexuais secundários"')
    linhas.append('fonte_bibliografica: "Base Nacional Comum Curricular (MEC, 2018); Caderneta de Saúde da Adolescente e do Adolescente (Ministério da Saúde, 2019); Tratado de Fisiologia Médica (Guyton & Hall, 2017); Princípios de Neurociências (Kandel et al., 2014); Fisiologia Humana (Silverthorn, 2017)."')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios: Puberdade, Hormônios e Sistema Nervoso (EF08CI08)\n")

    # Seção 1: Básicas
    linhas.append("## Nível Básico (Questões 01 a 20)\n")
    for i, (enunciado, alts, gab, resolucao) in enumerate(q_basicas, start=1):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF08CI08 | dificuldade: basico | objeto: Puberdade e sistema endócrino -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for letra, alt in zip(letras, alts):
            linhas.append(f"- ({letra}) {alt}")
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}). {resolucao}\n")

    # Seção 2: Intermediárias
    linhas.append("## Nível Intermediário (Questões 21 a 40)\n")
    for i, (enunciado, alts, gab, resolucao) in enumerate(q_intermediarias, start=21):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF08CI08 | dificuldade: intermediario | objeto: Puberdade e sistema endócrino -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for letra, alt in zip(letras, alts):
            linhas.append(f"- ({letra}) {alt}")
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}). {resolucao}\n")

    # Seção 3: Difíceis
    linhas.append("## Nível Difícil (Questões 41 a 60)\n")
    for i, (enunciado, alts, gab, etapa1, etapa2) in enumerate(q_dificeis, start=41):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF08CI08 | dificuldade: dificil | objeto: Puberdade e sistema endócrino -->")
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
    linhas.append("- BRASIL. Ministério da Saúde. Caderneta de Saúde da Adolescente e do Adolescente. Brasília: Ministério da Saúde, 2019.")
    linhas.append("- GUYTON, Arthur C.; HALL, John E. Tratado de Fisiologia Médica. 13. ed. Rio de Janeiro: Elsevier, 2017.")
    linhas.append("- KANDEL, Eric R. et al. Princípios de Neurociências. 5. ed. Porto Alegre: AMGH, 2014.")
    linhas.append("- SILVERTHORN, Dee Unglaub. Fisiologia Humana: Uma Abordagem Integrada. 7. ed. Porto Alegre: Artmed, 2017.\n")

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

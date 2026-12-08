# -*- coding: utf-8 -*-
"""
Gerador de Lista de Exercícios - Biologia Ensino Médio
Capítulo 40: Fisiologia Humana V: Sistemas Nervoso e Endócrino — Potencial de Ação, Sinapses, Arco Reflexo, Eixo Hipotálamo-Hipófise e Homeostase Hormonal
"""

import os
import sys
import subprocess

if sys.platform == "win32":
    sys.stdout.reconfigure(encoding='utf-8')

DESTINO = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\content\medio\volume-unico\biologia\cap-40-fisiologia-humana-nervoso-endocrino\ebooks\em-bio-c40-obj1-fisiologia-humana-nervoso-endocrino-exercicios.md"
TEMP_DRAFT = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\temp_draft_bio_em_c40.md"

QUESTOES = [
    # =========================================================================
    # NÍVEL BÁSICO (q01 a q20)
    # =========================================================================
    {
        "enunciado": "Qual é a diferença fundamental entre as vias de transmissão de sinais do sistema nervoso e do sistema endócrino no corpo humano?",
        "alts": {
            "a": "O sistema nervoso utiliza sinais eletroquímicos rápidos por axônios, enquanto o endócrino secreta hormônios de ação prolongada no sangue.",
            "b": "O sistema nervoso opera exclusivamente por hormônios proteicos transportados na linfa torácica.",
            "c": "O sistema endócrino atua por potenciais de ação que saltam entre os ossos do esqueleto.",
            "d": "O sistema nervoso comanda apenas a digestão de amido e o sistema endócrino apenas a visão.",
            "e": "O sistema endócrino transmite respostas mecânicas voluntárias em menos de um milissegundo."
        },
        "gab": "A",
        "res": "O sistema nervoso conduz impulsos eletroquímicos velozes em milissegundos via axônios e sinapses, enquanto o sistema endócrino atua via hormônios na circulação."
    },
    {
        "enunciado": "As três membranas conjuntivas protetoras que envolvem o encéfalo e a medula espinhal no sistema nervoso central são denominadas:",
        "alts": {
            "a": "Pleuras torácicas.",
            "b": "Meninges (dura-máter, aracnoide e pia-máter).",
            "c": "Bainhas de mielina basais.",
            "d": "Cápsulas de Bowman renais.",
            "e": "Sinóvias articulares."
        },
        "gab": "B",
        "res": "O SNC é envolvido pelas meninges: dura-máter (externa), aracnoide (média com circulação de líquor) e pia-máter (interna)."
    },
    {
        "enunciado": "Qual região do encéfalo é considerada o grande centro regulador do equilíbrio corporal, do tônus muscular e da coordenação motora fina?",
        "alts": {
            "a": "Hipotálamo.",
            "b": "Corpo caloso.",
            "c": "Cerebelo.",
            "d": "Bulbo raquidiano.",
            "e": "Lobo occipital."
        },
        "gab": "C",
        "res": "O cerebelo processa informações proprioceptivas e vestibulares para coordenar a precisão temporal, a harmonia e o equilíbrio dos movimentos motores."
    },
    {
        "enunciado": "Em qual estrutura do tronco encefálico situam-se os centros vitais que regulam a respiração espontânea, os batimentos cardíacos e a pressão arterial?",
        "alts": {
            "a": "Tálamo.",
            "b": "Glândula pineal.",
            "c": "Córtex motor primário.",
            "d": "Bulbo raquidiano.",
            "e": "Hipocampo anterior."
        },
        "gab": "D",
        "res": "O bulbo abriga os núcleos autônomos vitais respiratório, cardiovascular e de reflexos protetores (tosse, deglutição e vômito)."
    },
    {
        "enunciado": "Qual divisão do sistema nervoso autônomo é classicamente ativada em situações de emergência de 'luta ou fuga', promovendo taquicardia e midríase?",
        "alts": {
            "a": "Divisão somática voluntária.",
            "b": "Divisão entérica basal.",
            "c": "Divisão sensorial aferente.",
            "d": "Divisão parassimpática craniossacral.",
            "e": "Divisão simpática toracolombar."
        },
        "gab": "E",
        "res": "O sistema nervoso simpático comanda as respostas de estresse agudo e prontidão energética ('luta ou fuga'), mediadas por noradrenalina e adrenalina."
    },
    {
        "enunciado": "Em repouso, a face interna da membrana do neurônio apresenta potencial elétrico negativo (~ -70 mV) mantido principalmente por qual proteína carreadora?",
        "alts": {
            "a": "Canais de sódio voltagem-dependentes.",
            "b": "Bomba de Na+/K+-ATPase acoplada a canais de vazamento de potássio.",
            "c": "Receptores de acetilcolinesterase na fenda sináptica.",
            "d": "Canais de cálcio operados por segundo mensageiro cAMP.",
            "e": "Moléculas de aquaporina-2 da membrana plasmática."
        },
        "gab": "B",
        "res": "A bomba de Na+/K+-ATPase ejeta 3 Na+ para cada 2 K+ que entram, associada à saída contínua de K+ por canais de vazamento, gerando o potencial de repouso (~ -70 mV)."
    },
    {
        "enunciado": "Durante a fase de despolarização do potencial de ação neuronal, qual evento de transporte iônico através da membrana plasmática é responsável pela inversão da voltagem para +30 mV?",
        "alts": {
            "a": "Efluxo maciço de íons potássio para o líquido extracelular.",
            "b": "Bloqueio completo da síntese de ATP nas mitocôndrias celulares.",
            "c": "Abertura rápida de canais voltagem-dependentes e influxo maciço de íons sódio.",
            "d": "Entrada passiva de moléculas de glicose ligadas a proteínas de membrana.",
            "e": "Saída de íons cloreto através de receptores do neurotransmissor GABA."
        },
        "gab": "C",
        "res": "Ao atingir o limiar (~ -55 mV), abrem-se canais de sódio voltagem-dependentes; o rápido influxo de Na+ despolariza a membrana até +30 mV."
    },
    {
        "enunciado": "Qual evento biofísico promove a repolarização da membrana neuronal de volta aos valores negativos após o pico do potencial de ação?",
        "alts": {
            "a": "Entrada acelerada de íons cálcio mediada por vesículas de clatrina.",
            "b": "Síntese de fosfocreatina no terminal axonal pelos ribossomos livres.",
            "c": "Quebra de acetilcolina pela acetilcolinesterase na fenda sináptica.",
            "d": "Fechamento dos canais de sódio e abertura de canais de potássio com efluxo de K+.",
            "e": "Ativação permanente da bomba de prótons nos lisossomos do corpo celular."
        },
        "gab": "D",
        "res": "Na repolarização, os canais de sódio são inativados e os canais de potássio abrem-se, permitindo o efluxo de K+ e restaurando a eletronegatividade interna."
    },
    {
        "enunciado": "A bainha de mielina lipídica que envolve os axônios acelera a condução do impulso nervoso por meio de qual processo biomecânico?",
        "alts": {
            "a": "Aumento da temperatura do axônio até cinquenta graus Celsius.",
            "b": "Captação contínua de luz solar pelos dendritos do corpo celular.",
            "c": "Produção de acetilcolina ao longo de toda a extensão do axônio.",
            "d": "Conversão de glicose em íons sódio diretamente no axoplasma.",
            "e": "Condução saltatória do potencial de ação entre os nós de Ranvier desmielinizados."
        },
        "gab": "E",
        "res": "A mielina atua como isolante elétrico; as despolarizações ocorrem apenas nos nós de Ranvier, fazendo o impulso 'saltar' e atingir velocidades de até 120 m/s."
    },
    {
        "enunciado": "Na terminação axonal pré-sináptica, qual íon entra em massa na célula através de canais voltagem-dependentes para desencadear a exocitose de neurotransmissores?",
        "alts": {
            "a": "Íon cálcio (Ca2+).",
            "b": "Íon ferro (Fe2+).",
            "c": "Íon bicarbonato.",
            "d": "Íon amônio.",
            "e": "Íon magnésio."
        },
        "gab": "A",
        "res": "A chegada do potencial de ação abre canais de cálcio voltagem-dependentes; o influxo de Ca2+ induz a fusão das vesículas sinápticas com a membrana pré-sináptica."
    },
    {
        "enunciado": "Qual é o principal neurotransmissor inibitório do encéfalo humano, cuja ligação a receptores promove hiperpolarização neuronal por influxo de íons cloreto?",
        "alts": {
            "a": "Glutamato.",
            "b": "Adrenalina.",
            "c": "GABA (ácido gama-aminobutírico).",
            "d": "Dopamina.",
            "e": "Acetilcolina."
        },
        "gab": "C",
        "res": "O GABA abre canais de cloreto (Cl-) na membrana pós-sináptica, promovendo hiperpolarização inibitória e diminuindo a excitabilidade neuronal."
    },
    {
        "enunciado": "Em um arco reflexo medular simples (como o reflexo patelar), qual é a sequência de componentes do circuito neural percorrida pelo estímulo?",
        "alts": {
            "a": "Músculo efetor -> Córtex cerebral -> Lobo frontal -> Nervo óptico -> Pele.",
            "b": "Neurônio motor -> Bulbo -> Cerebelo -> Tálamo -> Neurônio sensitivo.",
            "c": "Receptor sensorial -> Encéfalo -> Nervo craniano -> Glândula tireoide.",
            "d": "Receptor sensorial -> Neurônio sensitivo (aferente) -> Medula espinhal -> Neurônio motor (eferente) -> Músculo efetor.",
            "e": "Neurônio motor -> Raiz dorsal -> Fuso muscular -> Trato óptico -> Hipotálamo."
        },
        "gab": "D",
        "res": "O arco reflexo monossináptico integra receptor, neurônio aferente (sensitivo), sinapse no corno anterior da medula, neurônio eferente (motor) e músculo efetor."
    },
    {
        "enunciado": "A neuro-hipófise (lobo posterior da hipófise) é uma extensão de tecido nervoso que NÃO sintetiza hormônios, atuando no armazenamento e liberação de:",
        "alts": {
            "a": "Insulina e glucagon.",
            "b": "Tiroxina e triiodotironina.",
            "c": "Prolactina e hormônio do crescimento (GH).",
            "d": "Cortisol e aldosterona.",
            "e": "Hormônio antidiurético (ADH) e ocitocina."
        },
        "gab": "E",
        "res": "O ADH e a ocitocina são produzidos nos núcleos do hipotálamo, transportados via axônios e armazenados na neuro-hipófise para liberação no sangue."
    },
    {
        "enunciado": "Qual hormônio da adeno-hipófise estimula a glândula tireoide a captar iodo e sintetizar os hormônios metabólicos tiroxina (T4) e triiodotironina (T3)?",
        "alts": {
            "a": "TSH (hormônio tireotrófico).",
            "b": "ACTH (adrenocorticotrófico).",
            "c": "FSH (folículo-estimulante).",
            "d": "LH (luteinizante).",
            "e": "Prolactina."
        },
        "gab": "A",
        "res": "O TSH hipofisário atua sobre os receptores foliculares da tireoide, estimulando a síntese e a secreção de T3 e T4 na circulação sanguínea."
    },
    {
        "enunciado": "Qual hormônio secretado pelas células beta das ilhotas pancreáticas é o único agente primariamente hipoglicemiante do corpo humano?",
        "alts": {
            "a": "Glucagon.",
            "b": "Insulina.",
            "c": "Cortisol.",
            "d": "Somatotropina.",
            "e": "Adrenalina."
        },
        "gab": "B",
        "res": "A insulina promove a translocação de transportadores GLUT-4 para a membrana de músculos e tecido adiposo, reduzindo os níveis de glicose no sangue."
    },
    {
        "enunciado": "Qual hormônio hiperglicemiante secretado pelas células alfa do pâncreas estimula a quebra de glicogênio no fígado (glicogenólise) durante o jejum?",
        "alts": {
            "a": "Melatonina.",
            "b": "Ocitocina.",
            "c": "Calcitonina.",
            "d": "Glucagon.",
            "e": "Gastrina."
        },
        "gab": "D",
        "res": "O glucagon atua nos hepatócitos estimulando a glicogenólise e a gliconeogênese, elevando a glicemia para manter o encéfalo nutrido durante o jejum."
    },
    {
        "enunciado": "Qual par de hormônios atua de forma antagônica na regulação fina da concentração de cálcio (calcemia) no sangue humano?",
        "alts": {
            "a": "Insulina e glucagon.",
            "b": "Aldosterona e renina.",
            "c": "Adrenalina e noradrenalina.",
            "d": "Prolactina e ocitocina.",
            "e": "Paratormônio (PTH) e calcitonina."
        },
        "gab": "E",
        "res": "O PTH (paratireoides) eleva o cálcio sanguíneo ativando osteoclastos e reabsorção renal, enquanto a calcitonina (tireoide) estimula a deposição de cálcio nos ossos."
    },
    {
        "enunciado": "Qual hormônio esteroide glicocorticoide produzido pelo córtex da glândula adrenal atua na resposta ao estresse crônico estimulando a gliconeogênese?",
        "alts": {
            "a": "Cortisol.",
            "b": "Ocitocina.",
            "c": "Insulina.",
            "d": "Secretina.",
            "e": "Tiroxina."
        },
        "gab": "A",
        "res": "O cortisol mobiliza aminoácidos e ácidos graxos para sustentar a gliconeogênese hepática e possui ação anti-inflamatória e imunossupressora."
    },
    {
        "enunciado": "A ocitocina desempenha papéis fisiológicos determinantes durante o parto e a amamentação ao estimular, respectivamente:",
        "alts": {
            "a": "A filtração glomerular renal e a produção hepática de bile.",
            "b": "As contrações do miométrio uterino e a ejeção de leite pelas glândulas mamárias.",
            "c": "A secreção gástrica de ácido e o relaxamento do esfíncter esofágico.",
            "d": "A proliferação de cartilagens ósseas e o crescimento longitudinal dos membros.",
            "e": "A absorção intestinal de ferro e a síntese de hemoglobina pelo baço."
        },
        "gab": "B",
        "res": "A ocitocina estimula as contrações rítmicas do útero no parto e a contração das células mioepiteliais mamárias para ejeção do leite na lactação."
    },
    {
        "enunciado": "Qual hormônio gonadotrófico da adeno-hipófise estimula as células intersticiais de Leydig nos testículos a produzirem testosterona?",
        "alts": {
            "a": "Prolactina.",
            "b": "Hormônio tireotrófico (TSH).",
            "c": "Hormônio luteinizante (LH).",
            "d": "Hormônio do crescimento (GH).",
            "e": "Hormônio adrenocorticotrófico (ACTH)."
        },
        "gab": "C",
        "res": "O LH hipofisário atua sobre as células de Leydig nos testículos, estimulando a síntese e a secreção de testosterona."
    },

    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (q21 a q40)
    # =========================================================================
    {
        "enunciado": "De acordo com a Lei do Tudo ou Nada, o que acontece com a amplitude (voltagem máxima) do potencial de ação quando um estímulo sensorial tem sua intensidade dobrada?",
        "alts": {
            "a": "A amplitude do potencial de ação dobra para atingir mais de cem milivolts.",
            "b": "A amplitude cai pela metade para evitar sobrecarga térmica na membrana.",
            "c": "O potencial de ação transforma-se em corrente contínua sem repolarização.",
            "d": "A velocidade de condução zera e os canais de sódio fecham permanentemente.",
            "e": "A amplitude permanece rigorosamente idêntica; o aumento de intensidade eleva a frequência de disparos por segundo."
        },
        "gab": "E",
        "res": "O potencial de ação é um evento digital estereotipado (+30 mV); estímulos mais fortes aumentam a frequência de disparos, nunca a sua amplitude."
    },
    {
        "enunciado": "Por qual razão biofísica o impulso nervoso propaga-se de maneira estritamente unidirecional ao longo do axônio neuronal?",
        "alts": {
            "a": "Porque a região que acabou de despolarizar entra em período refratário com canais de sódio inativados temporariamente.",
            "b": "Porque os dendritos absorvem todo o oxigênio impedindo a transmissão retrógrada.",
            "c": "Porque as células da glia fagocitam os neurotransmissores que tentam retroceder.",
            "d": "Porque a força da gravidade atrai os elétrons exclusivamente em direção à sinapse.",
            "e": "Porque a bainha de mielina possui válvulas semilunares que fecham por contrapressão."
        },
        "gab": "A",
        "res": "O período refratário absoluto (inativação dos canais de Na+) impede que a onda elétrica retroceda, garantindo o fluxo anterógrado do corpo para o axônio."
    },
    {
        "enunciado": "Em pacientes com Esclerose Múltipla, o sistema imunológico ataca e destrói autoimunemente a bainha de mielina no SNC. Qual é a consequência neurofisiológica direta dessa desmielinização?",
        "alts": {
            "a": "Aumento descontrolado da velocidade de condução nervosa com espasmos térmicos.",
            "b": "Vazamento de corrente iônica através da membrana desnuda, retardando ou bloqueando a condução saltatória do impulso.",
            "c": "Transformação dos oligodendrócitos em neurônios motores anômalos no córtex.",
            "d": "Síntese excessiva de acetilcolina nos nós de Ranvier com choque elétrico intracraniano.",
            "e": "Hipertrofia do cerebelo que duplica a precisão motora dos membros superiores."
        },
        "gab": "B",
        "res": "Sem o isolamento da mielina, as correntes vazam pelo axoplasma exposto sem atingir o limiar no nó seguinte, dissipando o sinal e gerando bloqueios motores e sensitivos."
    },
    {
        "enunciado": "Como atuam os hormônios esteroides lipossolúveis (como testosterona, estrogênio e cortisol) para exercerem seus efeitos celulares nas células-alvo?",
        "alts": {
            "a": "Ligam-se exclusivamente a canais de sódio da membrana plasmática provocando potenciais de ação.",
            "b": "Degradam o retículo endoplasmático rugoso para impedir a síntese de proteínas exógenas.",
            "c": "Atravessam a bicamada lipídica e ligam-se a receptores intracelulares que atuam como fatores de transcrição gênica.",
            "d": "Convertem o colesterol celular em glicose por fermentação láctica mitocondrial.",
            "e": "Destroem a membrana nuclear permitindo a entrada livre de qualquer proteína no DNA."
        },
        "gab": "C",
        "res": "Sendo lipofílicos, os esteroides cruzam a membrana e ativam receptores nucleares ou citosólicos, modulando a transcrição de genes e a síntese proteica a longo prazo."
    },
    {
        "enunciado": "No ciclo menstrual feminino, qual evento hormonal desencadeia de forma direta a ovulação (ruptura do folículo ovariano maduro de Graaf)?",
        "alts": {
            "a": "Queda abrupta de progesterona secretada pelo corpo albicans atrofiado.",
            "b": "Elevação súbita do hormônio tireotrófico (TSH) pelas células foliculares da tireoide.",
            "c": "Secreção torrencial de insulina pelas ilhotas pancreáticas durante a madrugada.",
            "d": "Pico pré-ovulatório maciço do hormônio luteinizante (LH) decorrente de feedback positivo do estradiol.",
            "e": "Bloqueio completo da produção de estrogênio pelos rins e adrenais."
        },
        "gab": "D",
        "res": "Altos níveis de estradiol no final da fase folicular exercem feedback positivo no hipotálamo e na hipófise, deflagrando o pico de LH que induz a ovulação em cerca de 24 a 36 horas."
    },
    {
        "enunciado": "Na Doença de Graves (hipertireoidismo autoimune), autoanticorpos anômalos ligam-se ao receptor de TSH nas células foliculares da tireoide. Qual conjunto de manifestações clínicas é característico dessa afecção?",
        "alts": {
            "a": "Taxa metabólica acelerada, perda involuntária de peso, intolerância ao calor, taquicardia e exoftalmia.",
            "b": "Sonolência crônica, diminuição do metabolismo basal, intolerância severa ao frio e bradicardia.",
            "c": "Crescimento descontrolado dos ossos longos acompanhado de nanismo proporcional simétrico.",
            "d": "Poliúria extrema associada à ausência total de glicose e proteínas no sedimento urinário.",
            "e": "Hipocalcemia aguda com espasmos musculares tetânicos asfixiantes nos membros inferiores."
        },
        "gab": "A",
        "res": "Os autoanticorpos estimulam cronicamente a tireoide a produzir T3 e T4 em excesso, acelerando o metabolismo basal, elevando a temperatura corporal e gerando taquicardia e exoftalmia."
    },
    {
        "enunciado": "O bócio endêmico simples (aumento visível da tireoide) decorre classicamente de qual carência nutricional na dieta e por qual mecanismo de feedback?",
        "alts": {
            "a": "Excesso de ferro na água mineral que paralisa a secreção de hormônios pelo fígado.",
            "b": "Falta de iodo que reduz T3 e T4, desinibindo a secreção contínua de TSH que hipertrofia a glândula.",
            "c": "Deficiência de vitamina C que impede a conversão de glicose em tiroxina nas adrenais.",
            "d": "Ausência de cálcio nos laticínios que destrói os folículos secretores de calcitonina.",
            "e": "Ingestão excessiva de cloreto de sódio refinado que bloqueia a filtração renal."
        },
        "gab": "B",
        "res": "Sem iodo, a tireoide não produz T3 e T4; sem a inibição por feedback negativo, a adeno-hipófise secreta altos níveis de TSH, promovendo hiperplasia compensatória da tireoide (bócio)."
    },
    {
        "enunciado": "A hiperfunção somatotrófica com hipersecreção crônica do hormônio do crescimento (GH) após o término da puberdade e fechamento das epífises ósseas origina:",
        "alts": {
            "a": "Gigantismo clássico com crescimento longitudinal exagerado de todos os ossos.",
            "b": "Nanismo hipofisário acompanhado de hipotireoidismo congênito severo.",
            "c": "Acromegalia, caracterizada por crescimento exagerado de ossos da face, mandíbula, mãos e pés.",
            "d": "Tetania hipocalcêmica com calcificação prematura das cartilagens articulares.",
            "e": "Diabetes insipidus central com perda descontrolada de água e sódio pelos rins."
        },
        "gab": "C",
        "res": "Com as epífises ósseas já fechadas no adulto, o excesso de GH não alonga os ossos, mas induz crescimento aposicional das extremidades e partes moles (acromegalia)."
    },
    {
        "enunciado": "No Diabetes Mellitus Tipo 1 (DM1), qual é a base imunopatológica primária que diferencia essa condição clínica do Diabetes Tipo 2?",
        "alts": {
            "a": "Excesso de secreção de insulina por hipertrofia benigna das células alfa pancreáticas.",
            "b": "Resistência periférica dos tecidos com preservação integral de todas as células beta.",
            "c": "Inativação da glicogênio fosforilase hepática por toxinas bacterianas exógenas.",
            "d": "Destruição autoimune mediada por linfócitos T das células beta, gerando deficiência absoluta de insulina.",
            "e": "Falta crônica de receptores de glucagon nos neurônios do córtex motor primário."
        },
        "gab": "D",
        "res": "O DM1 é uma afecção autoimune na qual linfócitos T destroem seletivamente as células beta, eliminando a capacidade pancreática de produzir insulina."
    },
    {
        "enunciado": "Como o exercício físico aeróbico regular atua beneficamente no manejo de pacientes com Diabetes Mellitus Tipo 2 que possuem resistência à insulina?",
        "alts": {
            "a": "Transformando os hepatócitos do fígado em células beta capazes de produzir somatotropina.",
            "b": "Bloqueando a ação da enzima acetilcolinesterase na fenda sináptica dos neurônios.",
            "c": "Destruindo os receptores de glucagon para impedir a quebra de gordura corporal.",
            "d": "Convertendo a glicose sanguínea em cálcio iônico que se deposita nos dentes molares.",
            "e": "Estimulando a translocação de vesículas com transportadores GLUT-4 por via independente da insulina."
        },
        "gab": "E",
        "res": "A contração muscular ativa quinases (como a AMPK) que promovem a fusão de GLUT-4 com a membrana muscular independentemente de insulina, captando glicose e aliviando a glicemia."
    },
    {
        "enunciado": "A pílula anticoncepcional combinada de uso diário (contendo derivados sintéticos de estrogênio e progesterona) atua na contracepção primariamente por qual mecanismo?",
        "alts": {
            "a": "Destruição química das caudas flagelares de todos os espermatozoides presentes na uretra.",
            "b": "Feedback negativo contínuo sobre o hipotálamo e hipófise, bloqueando os picos de FSH e LH e impedindo a ovulação.",
            "c": "Acidificação do lúmen vaginal até atingir valores corrosivos de pH menores que um.",
            "d": "Paralisação das contrações do músculo miométrio uterino durante toda a idade fértil.",
            "e": "Estimulação precoce do parto mediante liberação contínua de ocitocina hipotalâmica."
        },
        "gab": "B",
        "res": "A manutenção de níveis estáveis de progestagênio e estrogênio inibe a secreção hipofisária de FSH e LH por feedback negativo, impedindo a maturação folicular e a ovulação."
    },
    {
        "enunciado": "Qual é o mecanismo farmacológico da 'pílula do dia seguinte' (dose concentrada de levonorgestrel) quando tomada logo após relação sexual desprotegida?",
        "alts": {
            "a": "Provocar o descolamento mecânico de um embrião já completamente implantado no endométrio.",
            "b": "Neutralizar os anticorpos protetores da mucosa uterina por ação enzimática de proteases.",
            "c": "Inibir o pico pré-ovulatório do hormônio luteinizante (LH), atrasando ou bloqueando a ovulação.",
            "d": "Acelerar a fecundação para que o zigoto se divida prematuramente na cavidade pélvica.",
            "e": "Estimular as células foliculares da tireoide a produzirem excesso de calcitonina óssea."
        },
        "gab": "C",
        "res": "A alta dose de progestina administrada antes da ovulação suprime a onda de LH, postergando a liberação do ovócito até que os espermatozoides percam a viabilidade; não atua como abortivo."
    },
    {
        "enunciado": "Se durante uma tireoidectomia cirúrgica as quatro glândulas paratireoides forem inadvertidamente extirpadas, qual complicação aguda ocorre nas primeiras 24 horas?",
        "alts": {
            "a": "Aumento vertiginoso da calcemia provocando calcificação generalizada dos vasos coronários.",
            "b": "Queda da filtração renal com acúmulo de glicose e aminoácidos no líquido cefalorraquidiano.",
            "c": "Paralisia flácida dos músculos esqueléticos causada por acúmulo intracelular de magnésio.",
            "d": "Queda crítica do cálcio plasmático (hipocalcemia grave), desencadeando tetania muscular asfixiante.",
            "e": "Hipertensão arterial maligna provocada por excesso de secreção da enzima renina."
        },
        "gab": "D",
        "res": "A perda aguda de PTH anula a reabsorção renal e óssea de Ca2+; a hipocalcemia severa aumenta a excitabilidade neuromuscular, disparando contrações tetânicas espasmódicas letais."
    },
    {
        "enunciado": "Qual região do córtex cerebral humano é especializada no processamento e decodificação primária dos estímulos visuais provenientes da retina dos olhos?",
        "alts": {
            "a": "Lobo frontal anterior.",
            "b": "Giro pós-central do lobo parietal.",
            "c": "Área de Broca motora.",
            "d": "Bulbo raquidiano lateral.",
            "e": "Lobo occipital."
        },
        "gab": "E",
        "res": "O lobo occipital abriga o córtex visual primário e de associação, onde os potenciais conduzidos pelos nervos e tratos ópticos são integrados e percebidos como imagens."
    },
    {
        "enunciado": "A Área de Broca, localizada no lobo frontal do hemisfério cerebral esquerdo na maioria das pessoas, desempenha qual papel na função linguística humana?",
        "alts": {
            "a": "Planejamento e coordenação motora dos músculos da fala e articulação da linguagem verbal.",
            "b": "Recepção e compreensão semântica dos sons das palavras ouvidas na linguagem falada.",
            "c": "Reconhecimento das cores fundamentais do espectro luminoso visível.",
            "d": "Filtragem de resíduos nitrogenados transportados pelo líquido cefalorraquidiano.",
            "e": "Comando das respostas involuntárias viscerais do sistema simpático e parassimpático."
        },
        "gab": "A",
        "res": "A Área de Broca comanda os programas motores da fala; lesões nessa região causam afasia expressiva (o paciente compreende, mas tem extrema dificuldade para articular as palavras)."
    },
    {
        "enunciado": "Qual neurotransmissor atua nas junções neuromusculares esqueléticas para promover a contração dos músculos voluntários somáticos?",
        "alts": {
            "a": "Serotonina.",
            "b": "Dopamina.",
            "c": "Acetilcolina.",
            "d": "Glicina.",
            "e": "Glutamato."
        },
        "gab": "C",
        "res": "A acetilcolina é liberada pelos neurônios motores somáticos e liga-se a receptores nicotínicos na placa motora, disparando o potencial de ação muscular e a contração."
    },
    {
        "enunciado": "A degeneração progressiva dos neurônios dopaminérgicos da substância negra no mesencéfalo é a causa neuropatológica fundamental de qual doença?",
        "alts": {
            "a": "Esclerose lateral amiotrófica.",
            "b": "Doença de Alzheimer.",
            "c": "Meningite bacteriana aguda.",
            "d": "Doença de Parkinson.",
            "e": "Coreia de Huntington."
        },
        "gab": "D",
        "res": "A perda de dopamina na via nigroestriatal compromete a modulação dos movimentos voluntários, resultando nos sintomas cardinais do Parkinson: tremor em repouso, rigidez e bradicinesia."
    },
    {
        "enunciado": "Qual efeito fisiológico o sistema nervoso autônomo parassimpático exerce sobre o trato digestório durante os estados de repouso e saciedade?",
        "alts": {
            "a": "Paralisa completamente o peristaltismo e suspende a produção de suco gástrico.",
            "b": "Provoca vasoconstrição das artérias mesentéricas desviando o sangue para os pés.",
            "c": "Bloqueia a salivação e fecha irreversivelmente o esfíncter anal interno.",
            "d": "Converte a bile hepática em glicose pura para queimar gorduras nas vísceras.",
            "e": "Estimula o peristaltismo gastrointestinal, o relaxamento de esfíncteres e a secreção de enzimas digestivas."
        },
        "gab": "E",
        "res": "A divisão parassimpática (via nervo vago) promove 'repouso e digestão': amplia a motilidade peristáltica, secreta enzimas e saliva e relaxa esfíncteres para processamento alimentar."
    },
    {
        "enunciado": "No eixo de feedback hormonal, como as altas concentrações plasmáticas de cortisol atuam sobre o hipotálamo e a adeno-hipófise?",
        "alts": {
            "a": "Inibem a secreção de CRH hipotalâmico e de ACTH hipofisário por feedback negativo.",
            "b": "Estimulam a síntese de mais ACTH gerando liberação contínua e explosiva de cortisol.",
            "c": "Bloqueiam a absorção de glicose no encéfalo provocando coma hipoglicêmico.",
            "d": "Convertem o hormônio luteinizante em prolactina nos folículos ovarianos.",
            "e": "Estimulam a medula adrenal a secretar calcitonina diretamente nos vasos pulmonares."
        },
        "gab": "A",
        "res": "O cortisol circulante exerce retroalimentação negativa sobre os centros superiores (hipotálamo e hipófise), contendo a liberação de CRH e ACTH e estabilizando a homeostase."
    },
    {
        "enunciado": "Qual hormônio produzido pela glândula pineal em resposta à ausência de luz na retina regula os ritmos circadianos e o ciclo sono-vigília?",
        "alts": {
            "a": "Tiroxina.",
            "b": "Melatonina.",
            "c": "Adrenalina.",
            "d": "Prolactina.",
            "e": "Gastrina."
        },
        "gab": "B",
        "res": "A melatonina é sintetizada pela pineal no escuro sob comando do núcleo supraquiasmático hipotalâmico, sinalizando ao organismo a chegada da noite e induzindo o sono."
    },

    # =========================================================================
    # NÍVEL DIFÍCIL (q41 a q60) - Resoluções com Etapa 1 e Etapa 2
    # =========================================================================
    {
        "enunciado": "A toxina botulínica secretada pelo Clostridium botulinum bloqueia a transmissão neuromuscular provocando paralisia flácida e parada respiratória. Qual é o mecanismo molecular dessa intoxicação no terminal pré-sináptico?",
        "alts": {
            "a": "Destrói os receptores de glicose na membrana muscular impedindo a quebra de ATP.",
            "b": "Acelera a recaptação de serotonina nos corpos celulares dos neurônios do córtex cerebral.",
            "c": "Converte a acetilcolina em adrenalina provocando contrações tetânicas ininterruptas.",
            "d": "Cliva proteoliticamente as proteínas do complexo SNARE, impedindo a exocitose de vesículas com acetilcolina.",
            "e": "Bloqueia irreversivelmente os canais de potássio na medula espinhal despolarizando o diafragma."
        },
        "gab": "D",
        "res": "A toxina botulínica destrói a maquinaria de ancoragem e fusão vesicular na sinapse.\n- **Etapa 1:** A toxina atua como uma protease citoplasmática altamente seletiva, clivando as proteínas SNARE (como SNAP-25 e sinaptobrevina) essenciais para ancorar as vesículas sinápticas à membrana axonal pré-sináptica.\n- **Etapa 2:** Sem as proteínas SNARE funcionais, o influxo de Ca2+ não consegue induzir a exocitose da acetilcolina na fenda da junção neuromuscular; sem estímulo colinérgico, a fibra muscular estriada não contrai, originando paralisia flácida fatal dos músculos respiratórios."
    },
    {
        "enunciado": "O veneno da cobra cascavel sul-americana e de aranhas armadeiras pode interferir com canais iônicos da membrana neuronal. O anestésico local lidocaína, por sua vez, bloqueia reversivelmente canais de sódio voltagem-dependentes. Por que a lidocaína elimina a sensação dolorosa sem alterar o potencial de repouso basal?",
        "alts": {
            "a": "Porque destrói os neurônios sensitivos motores da raiz dorsal medular por lise osmótica.",
            "b": "Porque substitui a bomba de sódio-potássio por bombas de prótons que acidificam o axoplasma.",
            "c": "Porque impede o efluxo de potássio mantendo a voltagem da célula fixada em mais trinta milivolts.",
            "d": "Porque consome todo o cálcio da fenda sináptica paralisando as vesículas do retículo liso.",
            "e": "Porque impede o influxo de Na+ necessário para atingir o limiar e disparar o potencial de ação nos axônios nociceptivos."
        },
        "gab": "E",
        "res": "A inibição dos canais de Na+ voltagem-dependentes impede a deflagração e condução do sinal doloroso.\n- **Etapa 1:** A manutenção do potencial de repouso (-70 mV) depende da bomba de Na+/K+ e de canais de vazamento não voltagem-dependentes, os quais permanecem íntegros sob ação da lidocaína.\n- **Etapa 2:** Ao ocluir o poro interno dos canais de Na+ voltagem-dependentes, a lidocaína impede a rápida despolarização regenerativa nas fibras sensitivas periféricas (A-delta e C); os potenciais de ação dolorosos não são disparados nem chegam ao encéfalo, gerando analgesia local reversível."
    },
    {
        "enunciado": "Em um Teste de Tolerância Oral à Glicose (TTOG com 75g de glicose), um indivíduo apresenta glicemia de jejum de 155 mg/dL e, após 120 minutos, atinge 240 mg/dL. Qual é a interpretação fisiopatológica desse perfil laboratorial e qual defeito celular o explica?",
        "alts": {
            "a": "Diagnóstico de Diabetes Mellitus decorrente da incapacidade de translocar transportadores GLUT-4 para captar glicose.",
            "b": "Indivíduo metabolicamente hígido com resposta adaptativa normal ao excesso de lipídios da dieta alimentar.",
            "c": "Quadro de hipoglicemia reativa com consumo excessivo de glicose pelos neurônios do córtex motor.",
            "d": "Disfunção temporária das paratireoides que convertem carboidratos em cristais de fosfato nos rins.",
            "e": "Aumento reflexo de calcitonina que suprime a filtração de glicose nos capilares glomerulares."
        },
        "gab": "A",
        "res": "A persistência de hiperglicemia acima de 200 mg/dL confirma a falência da sinalização insulínica.\n- **Etapa 1:** Em indivíduos saudáveis, o pico precoce de insulina promove captação tecidual rápida, reduzindo a glicemia plasmática para menos de 140 mg/dL no intervalo de duas horas.\n- **Etapa 2:** Níveis de 120 minutos iguais ou superiores a 200 mg/dL confirmam Diabetes Mellitus, expressando ausência de secreção hormonal ou resistência periférica severa que impede a fusão dos transportadores GLUT-4 na membrana de miócitos e adipócitos."
    },
    {
        "enunciado": "Um paciente em crise tireotóxica aguda (tempestade tireoidiana) apresenta taquicardia extrema (> 150 bpm), hipertermia (40,5 °C) e sudorese profusa. Sob o ponto de vista da bioenergética celular, qual é o mecanismo molecular da produção excessiva de calor pelos hormônios T3 e T4?",
        "alts": {
            "a": "Inibição de todas as enzimas da glicólise anaeróbia nos eritrócitos maduros anucleados.",
            "b": "Estimulação generalizada do metabolismo oxidativo mitocondrial com aumento da atividade das bombas Na+/K+ e termogênese.",
            "c": "Paralisia das contrações musculares estriadas que retém calor mecânico no interior dos ossos.",
            "d": "Destruição dos capilares cutâneos que impede a dissipação de calor através da evaporação do suor.",
            "e": "Conversão direta de oxigênio gasoso em radiação ultravioleta no interior dos lisossomos hepáticos."
        },
        "gab": "B",
        "res": "Os hormônios tireoidianos aceleram a taxa metabólica basal e desacoplam parcialmente a oxidação celular.\n- **Etapa 1:** O T3 ativa a transcrição de genes que codificam enzimas oxidativas da respiração celular e proteínas desacopladoras (UCPs).\n- **Etapa 2:** O aumento concomitante na síntese e atividade de bombas de Na+/K+-ATPase consome grandes quantidades de ATP; como parte da energia dos substratos é dissipada na forma de calor metabólico em vez de ser estocada, instala-se hipertermia e sudorese profusa."
    },
    {
        "enunciado": "Durante uma situação de estresse emocional agudo e iminente perigo (ataque de um animal feroz), o organismo mobiliza a medula adrenal e o sistema simpático. Como a adrenalina liberada atua harmonicamente no coração, pulmões, vasos e fígado para viabilizar a fuga?",
        "alts": {
            "a": "Induz bradicardia, broncoconstrição, vasodilatação mesentérica e armazenamento de glicogênio no baço.",
            "b": "Provoca relaxamento do miocárdio, paralisia do diafragma e fechamento da arteríola aorta proximal.",
            "c": "Aumenta a frequência e força cardíaca, dilata bronquíolos, redireciona fluxo para músculos e dispara glicogenólise hepática.",
            "d": "Estimula a síntese de prolactina e ocitocina bloqueando as vias sensoriais táteis da pele torácica.",
            "e": "Inibe a filtração renal de sódio e induz sono profundo para recompor os estoques cerebrais de ATP."
        },
        "gab": "C",
        "res": "A resposta adrenérgica orquestra uma redistribuição hemodinâmica e metabólica de choque.\n- **Etapa 1:** A adrenalina liga-se a receptores beta-1 cardíacos elevando o débito cardíaco e a receptores beta-2 promovendo broncodilatação para maximizar a hematose alveolar de oxigênio.\n- **Etapa 2:** Nos vasos, promove vasoconstrição em órgãos viscerais (alfa-1) e dilatação nos músculos em atividade (beta-2), enquanto no fígado ativa a glicogenólise (beta-2), inundando o sangue com glicose rápida para o esforço motor."
    },
    {
        "enunciado": "A ingestão crônica de medicamentos glicocorticoides sintéticos em altas doses (como prednisona ou dexametasona) NÃO pode ser interrompida bruscamente, exigindo desmame gradual. Qual é a justificativa endócrina desse protocolo médico obrigatório?",
        "alts": {
            "a": "A droga transforma-se em insulina cristalina se o nível no sangue sofrer oscilações diárias.",
            "b": "O corticoide sintético destrói o cerebelo e a interrupção repentina provoca ataxia irreversível.",
            "c": "A parada rápida faz as paratireoides produzirem PTH em excesso dissolvendo os ossos pélvicos.",
            "d": "O medicamento bloqueia a absorção intestinal de ferro causando anemia hemolítica fulminante.",
            "e": "O excesso de corticoide causou atrofia do córtex adrenal por feedback negativo; a parada abrupta deflagra insuficiência adrenal aguda."
        },
        "gab": "E",
        "res": "O feedback negativo prolongado deprime o eixo hipotálamo-hipófise-adrenal.\n- **Etapa 1:** Doses elevadas de glicocorticoide exógeno mantêm a secreção de CRH e ACTH cronicamente suprimida por feedback negativo prolongado, levando à atrofia morfológica e desativação das células do córtex adrenal.\n- **Etapa 2:** Ao suspender o medicamento bruscamente, o córtex adrenal atrófico não consegue retomar de imediato a produção do cortisol fisiológico, desabando a pressão arterial e a glicemia em um choque adrenal agudo com risco de morte."
    },
    {
        "enunciado": "Em pacientes com traumatismo cranioencefálico grave, o desenvolvimento de herniação uncal comprime o mesencéfalo e o nervo oculomotor (III par craniano). Qual sinal neurológico pupilar ipsilateral clássico é observado ao exame com lanterna e qual mecanismo o explica?",
        "alts": {
            "a": "Midríase paralítica fixa unilateral decorrente do bloqueio das fibras parassimpáticas constritoras da pupila.",
            "b": "Miose bilateral extrema provocada por estimulação adrenérgica contínua do lobo frontal.",
            "c": "Cegueira temporária acompanhada de perda voluntária do controle dos músculos da mastigação.",
            "d": "Abertura involuntária dos ductos lacrimais com perda de líquido cefalorraquidiano pelos olhos.",
            "e": "Movimento involuntário e rítmico da mandíbula em razão da paralisia do cerebelo posterior."
        },
        "gab": "A",
        "res": "A compressão do nervo oculomotor bloqueia as vias eferentes parassimpáticas do esfíncter da pupila.\n- **Etapa 1:** As fibras nervosas parassimpáticas que transitam na periferia do nervo oculomotor inervam o músculo esfíncter da pupila (constritor pupilar responsivo à luz).\n- **Etapa 2:** A compressão mecânica pelo uncus interrompe a condução parassimpática; com o tônus simpático dilatador prevalecendo sem oposição, a pupila do lado afetado torna-se amplamente dilatada e não reage à luz (midríase unilateral fixa)."
    },
    {
        "enunciado": "A doença de Addison decorre da destruição autoimune primária do córtex das glândulas adrenais, comprometendo a produção de cortisol e aldosterona. Por que esses pacientes frequentemente apresentam hipotensão grave, hiponatremia, hipercalemia e hiperpigmentação da pele?",
        "alts": {
            "a": "Porque a falta de adrenalina paralisa a tireoide e o acúmulo de cálcio colore a derme superficial.",
            "b": "A falta de aldosterona perde sódio e retém potássio; sem cortisol, o ACTH elevado compartilha sequência com o hormônio melanotrófico.",
            "c": "Porque o pâncreas passa a secretar insulina em excesso destruindo as hemácias nos capilares cutâneos.",
            "d": "Porque a carência de glicose no sangue queima quimicamente os melanócitos da camada basal da pele.",
            "e": "Porque os rins deixam de filtrar água e produzem urina contendo melanina sólida concentrada."
        },
        "gab": "B",
        "res": "A deficiência adrenocortical combinada desequilibra a osmorregulação e estimula os melanócitos.\n- **Etapa 1:** A carência de aldosterona impede a reabsorção renal de Na+ e a secreção de K+, promovendo hiponatremia, perda volêmica com hipotensão severa e hipercalemia arritmogênica.\n- **Etapa 2:** A ausência de feedback negativo do cortisol faz a adeno-hipófise produzir níveis monumentais do precursor POMC e ACTH; como o peptídeo contém sequências que estimulam receptores de MSH nos melanócitos, ocorre hiperpigmentação difusa da pele e mucosas."
    },
    {
        "enunciado": "Em um paciente acometido por infarto cerebral isquêmico na artéria cerebral média esquerda, observa-se hemiplegia completa e paralisia dos membros do lado direito do corpo. Qual princípio neuroanatômico explica a manifestação contralateral do déficit motor?",
        "alts": {
            "a": "A ausência de bainha de mielina nos axônios que transitam pelo interior do corpo caloso.",
            "b": "O cruzamento das fibras nervosas do trato corticoespinhal (piramidal) na decussação das pirâmides no bulbo.",
            "c": "A drenagem da linfa cerebral que flui exclusivamente do lado esquerdo para o direito no crânio.",
            "d": "A inervação sensitiva somática originada exclusivamente nos receptores táteis da planta dos pés.",
            "e": "O fechamento mecânico das artérias coronárias esquerdas durante a fase sistólica do ciclo cardíaco."
        },
        "gab": "C",
        "res": "O trato piramidal motor sofre decussação no tronco encefálico antes de atingir a medula espinhal.\n- **Etapa 1:** Os corpos neuronais do córtex motor primário no giro pré-central esquerdo emitem longos axônios que descem pela substância branca cerebral e tronco encefálico.\n- **Etapa 2:** No limite inferior do bulbo raquidiano, cerca de 85% a 90% dessas fibras motoras cruzam a linha média (decussação das pirâmides) e descem pelo cordão lateral oposto da medula, de modo que o hemisfério esquerdo comanda a motricidade somática do dimídio direito."
    },
    {
        "enunciado": "Drogas agonistas de receptores GABA-A (como álcool e sedativos benzodiazepínicos) amplificam a ação do GABA no sistema nervoso central. Qual é o mecanismo biofísico que explica seus efeitos sedativos, ansiolíticos e depressores reflexos?",
        "alts": {
            "a": "Aumentam a liberação de acetilcolina na placa motora gerando exaustão muscular esquelética.",
            "b": "Bloqueiam a absorção de glicose pelos oligodendrócitos destruindo a mielina dos nervos ópticos.",
            "c": "Estimulam a síntese de tiroxina na tireoide acelerando o consumo de oxigênio no mesencéfalo.",
            "d": "Aumentam a condutância ao íon cloreto (Cl-), hiperpolarizando os neurônios e reduzindo sua probabilidade de disparar potenciais de ação.",
            "e": "Paralisam a bomba de sódio-potássio fixando o potencial de membrana no valor constante de zero milivolts."
        },
        "gab": "D",
        "res": "A potencialização das correntes de cloreto inibitórias aprofunda a eletronegatividade neuronal.\n- **Etapa 1:** A ligação desses agentes moduladores alostéricos ao canal iônico do receptor GABA-A aumenta a frequência ou o tempo de abertura do poro permeável ao cloreto (Cl-).\n- **Etapa 2:** Com maior influxo de cargas negativas para o interior do citoplasma, o potencial de repouso desce para valores mais negativos (-80 a -85 mV), afastando o neurônio do limiar de excitação (-55 mV) e deprimindo a excitabilidade dos circuitos cerebrais."
    },
    {
        "enunciado": "A hiperglicemia crônica mal controlada no Diabetes Mellitus lesa a microvasculatura e as fibras nervosas sensitivas e autonômicas (neuropatia diabética). Por que esse paciente pode desenvolver úlceras plantares graves e até infarto do miocárdio assintomático ('indolor')?",
        "alts": {
            "a": "Porque a perda de fibras nociceptivas sensoriais suprime a dor de advertência protetora contra lesões e isquemia.",
            "b": "Porque o excesso de glicose atua como potente anestésico local nos alvéolos pulmonares e na bexiga.",
            "c": "Porque os linfócitos T destroem a cartilagem dos joelhos impedindo a transmissão elétrica da medula.",
            "d": "Porque o pâncreas passa a secretar histamina diretamente no interior das artérias coronárias.",
            "e": "Porque a medula espinhal necrosa totalmente deixando o paciente sem tônus muscular nos membros."
        },
        "gab": "A",
        "res": "A degeneração de axônios sensoriais e autonômicos anula a alça aferente da percepção dolorosa.\n- **Etapa 1:** O estresse oxidativo e a glicação proteica em vasos e axônios promovem atrofia e perda de fibras mielínicas finas e amielínicas condutoras de dor e temperatura nos membros e vísceras.\n- **Etapa 2:** Sem nocicepção consciente, traumatismos repetitivos no pé não são sentidos e evoluem para úlceras infectadas graves (pé diabético), enquanto a isquemia coronariana grave transcorre sem a dor precordial clássica (infarto silencioso)."
    },
    {
        "enunciado": "A liberação do hormônio antidiurético (ADH) pelo eixo hipotálamo-neuro-hipófise responde tanto à osmolaridade plasmática quanto à volemia sanguínea. Em um quadro de choque hipovolêmico com pressão baixa, qual mecanismo garante que a conservação de água prevaleça mesmo se o sangue ficar hipotônico?",
        "alts": {
            "a": "Os barorreceptores arteriais disparam estímulos hipotalâmicos de alta intensidade que superam a inibição osmótica.",
            "b": "O hormônio glucagon converte-se em vasopressina dentro dos capilares fenestrados da tireoide.",
            "c": "Os podócitos da cápsula de Bowman passam a secretar ADH diretamente no espaço capsular.",
            "d": "A aldosterona bloqueia a absorção de água nos pulmões para proteger o mediastino torácico.",
            "e": "O cerebelo paralisa as contrações do músculo detrusor permitindo o refluxo de urina para o sangue."
        },
        "gab": "B",
        "res": "A preservação da pressão de perfusão em emergências sobrepõe-se à osmorregulação basal.\n- **Etapa 1:** Embora o controle osmótico seja mais sensível em repouso (variações de 1%), a sinalização hemodinâmica por barorreceptores carotídeos, aórticos e atriais é extremamente potente diante de hipovolemia severa (> 10%).\n- **Etapa 2:** Sob hipotensão crítica, a via barorreceptora simpática e hipotalâmica deflagra secreção torrencial de ADH em concentrações que promovem vasoconstrição arteriolar direta e retenção hídrica máxima, priorizando a pressão e a perfusão de órgãos nobres a despeito da hipotonicidade residual."
    },
    {
        "enunciado": "Em pacientes com prolactinoma (tumor hipofisário benigno secretor de prolactina), além da galactorreia (produção e secreção láctea fora do período puerperal), observa-se com frequência amenorreia e infertilidade na mulher e disfunção erétil no homem. Qual é a causa endócrina desse bloqueio reprodutivo?",
        "alts": {
            "a": "A prolactina destrói mecanicamente os testículos e os ovários no abdômen.",
            "b": "A hiperprolactinemia inibe a liberação hipotalâmica pulsátil de GnRH, suprimindo a secreção de FSH e LH.",
            "c": "A prolactina converte todo o colesterol corporal em glicose pura no lúmen intestinal.",
            "d": "O excesso de leite materno bloqueia os receptores de insulina no tecido muscular esquelético.",
            "e": "A prolactina estimula a quebra de hormônios tireoidianos pelas enzimas da saliva."
        },
        "gab": "B",
        "res": "Níveis elevados de prolactina exercem retroalimentação inibitória sobre o gerador de pulsos de GnRH.\n- **Etapa 1:** A prolactina em concentrações suprafisiológicas atua nos neurônios do hipotálamo suprimindo a secreção pulsátil do hormônio liberador de gonadotrofinas (GnRH).\n- **Etapa 2:** Sem estímulo de GnRH, a adeno-hipófise deixa de liberar os hormônios gonadotróficos FSH e LH; nos ovários cessa o desenvolvimento folicular (anovulação e amenorreia) e nos testículos cai a produção de testosterona e espermatogênese."
    },
    {
        "enunciado": "A transmissão sináptica química apresenta um pequeno atraso temporal próprio denominado retardo sináptico (~0,5 a 1,0 ms). Quais eventos celulares consecutivos ocorrem nesse intervalo que justificam esse tempo de latência física?",
        "alts": {
            "a": "A rotação mecânica do corpo celular do neurônio para alinhar o axônio com os capilares venosos.",
            "b": "A multiplicação por meiose das mitocôndrias presentes no interior do retículo rugoso.",
            "c": "Influxo de Ca2+, fusão e exocitose de vesículas, difusão do neurotransmissor na fenda e ligação a receptores pós-sinápticos.",
            "d": "A quebra de moléculas de hemoglobina livres para alimentar os canais de sódio voltagem-dependentes.",
            "e": "A passagem de linfa torácica através dos espaços interendoteliais da cápsula de Bowman."
        },
        "gab": "C",
        "res": "O retardo sináptico reflete a sequência química de etapas de transdução na fenda.\n- **Etapa 1:** O potencial de ação precisa despolarizar o botão pré-sináptico e abrir canais de cálcio voltagem-dependentes, cujo influxo aciona o maquinário de fusão vesicular dependente de SNARE.\n- **Etapa 2:** O neurotransmissor exocitado precisa difundir-se através dos 20 nanômetros da fenda sináptica e ligar-se a receptores ionotrópicos ou metabotrópicos pós-sinápticos para alterar a condutância iônica, consumindo cerca de 0,5 a 1 milissegundo por sinapse química."
    },
    {
        "enunciado": "Um paciente vítima de infarto cerebral isquêmico na Área de Wernicke (porção posterior do lobo temporal esquerdo) manifesta afasia sensitiva (fluente). Qual característica distingue esse padrão clínico da afasia motora de Broca?",
        "alts": {
            "a": "O paciente perde a audição completa e passa a respirar exclusivamente pela boca aberta.",
            "b": "O paciente fala com fluência melódica normal, mas com discurso sem sentido coerente e grave incapacidade de compreensão.",
            "c": "O paciente não consegue emitir nenhum som articulado, mas compreende perfeitamente tudo o que ouve.",
            "d": "O paciente perde o equilíbrio e apresenta marcha cambaleante ebriosa por lesão do cerebelo.",
            "e": "O paciente desenvolve tremores involuntários de repouso nos dedos semelhantes ao Parkinson."
        },
        "gab": "B",
        "res": "A Área de Wernicke é o centro de compreensão semântica e integração da linguagem falada.\n- **Etapa 1:** A lesão preserva a Área de Broca e o córtex motor da fala, de modo que a articulação verbal, o ritmo e a prosódia do indivíduo permanecem fluentes e desimpedidos.\n- **Etapa 2:** Contudo, como o centro de processamento semântico dos significados e do léxico auditivo foi destruído, as palavras produzidas são desconexas, repletas de neologismos incompreensíveis (salada de palavras), acompanhadas de incapacidade de compreender perguntas do examinador."
    },
    {
        "enunciado": "A doença de Cushing decorre de adenoma hipofisário secretor de ACTH ou de tumores corticoadrenais com hipersecreção autônoma de cortisol. Quais alterações metabólicas e anatômicas são típicas do excesso crônico de cortisol?",
        "alts": {
            "a": "Hipotensão profunda associada a emagrecimento caquético com hipoglicemia severa de jejum.",
            "b": "Acromegalia com alongamento das cartilagens e perda de pelos corporais em todo o corpo.",
            "c": "Perda aguda de cálcio ósseo com formação contínua de urina leitosa contendo mioglobina pura.",
            "d": "Hiperglicemia resistente, obesidade centrípeta (troncular), fácies em lua cheia, estrias purpúreas e fraqueza muscular.",
            "e": "Tetania muscular asfixiante desencadeada por extirpação das glândulas paratireoides."
        },
        "gab": "D",
        "res": "O excesso catabólico e gliconeogênico do cortisol remodela a distribuição de tecidos corporais.\n- **Etapa 1:** O cortisol crônico estimula a quebra de proteínas musculares (miopatia proximal) e o catabolismo de colágeno dérmico (pele fina e estrias violáceas atróficas), enquanto sustenta hiperglicemia por aumento da gliconeogênese hepática (diabetes secundário).\n- **Etapa 2:** O estímulo lipolítico periférico combinado à hiperinsulinemia secundária redireciona a gordura para depósitos viscerais profundos, resultando em acúmulo no tronco, abdômen, região dorsal ('giba') e face arredondada ('lua cheia')."
    },
    {
        "enunciado": "Em pacientes com feocromocitoma (tumor raro originado de células cromafins da medula adrenal), ocorrem crises paroxísticas de hipertensão severa (> 220 mmHg), palpitações, cefaleia e sudorese fria. Qual é a causa neuroendócrina dessas crises paroxísticas?",
        "alts": {
            "a": "Liberação súbita e intermitente de grandes quantidades de adrenalina e noradrenalina na corrente sanguínea.",
            "b": "Destruição do nó sinoatrial provocada por autoanticorpos monoclonais IgG recombinantes.",
            "c": "Secreção excessiva de insulina que zera a glicose no cérebro ativando o sono profundo.",
            "d": "Acúmulo maciço de acetilcolina nos capilares pulmonares que paralisa a hematose alveolar.",
            "e": "Inibição de todos os canais de cálcio do miocárdio ventricular pelas células de Purkinje."
        },
        "gab": "A",
        "res": "A desgranulação autônoma de catecolaminas da medula adrenal deflagra vasoconstrição e taquicardia extremas.\n- **Etapa 1:** As células neoplásicas da medula sintetizam e estocam adrenalina e noradrenalina, liberando tempestades dessas catecolaminas na circulação de forma espontânea ou sob esforço físico.\n- **Etapa 2:** A noradrenalina ativa receptores alfa-1 promovendo vasoconstrição arteriolar periférica explosiva (picos hipertensivos), enquanto a adrenalina estimula receptores beta-1 no coração (taquicardia severa e palpitações) e receptores sudoríparos (sudorese fria e palidez cutânea)."
    },
    {
        "enunciado": "Como o gás anestésico inalatório e o monóxido de nitrogênio (óxido nítrico - NO) atuam na sinalização intercelular e por que sua ação não requer receptores de membrana plasmática?",
        "alts": {
            "a": "Porque se fundem às mitocôndrias transformando-se em ATP diretamente no citoplasma.",
            "b": "Porque entram nas células por pinocitose em vesículas revestidas por cadeias leves de miosina.",
            "c": "Porque são substâncias gasosas apolares que se difundem livremente pela bicamada lipídica atuando em alvos intracelulares.",
            "d": "Porque são fagocitadas por neutrófilos e transportadas até a medula espinhal pela linfa.",
            "e": "Porque bloqueiam as artérias coronárias impedindo a chegada de glicose nas células musculares."
        },
        "gab": "C",
        "res": "Sinalizadores gasosos lipofílicos atravessam livremente as barreiras hidrofóbicas celulares.\n- **Etapa 1:** O óxido nítrico e gases apolares permeiam instantaneamente a bicamada fosfolipídica celular por difusão simples passiva, sem necessidade de transportadores ou canais protéicos.\n- **Etapa 2:** Uma vez no citoplasma da célula muscular lisa adjacente, o NO ativa diretamente a enzima guanilil ciclase solúvel, elevando o cGMP intracelular e provocando relaxamento vascular imediato (vasodilatação)."
    },
    {
        "enunciado": "Na Doença de Hirschsprung (megacólon congênito), recém-nascidos apresentam obstrução intestinal grave e dilatação do cólon proximal em decorrência de falha no desenvolvimento embriológico de qual componente do sistema nervoso?",
        "alts": {
            "a": "Do córtex motor voluntário do lobo frontal no hemisfério esquerdo.",
            "b": "Dos neurônios sensitivos do trato espinotalâmico na medula espinhal.",
            "c": "Dos gânglios simpáticos paravertebrais da cadeia torácica profunda.",
            "d": "Das células foliculares da tireoide que produzem calcitonina e tiroxina.",
            "e": "Dos plexos nervosos entéricos (mioentérico e submucoso) na parede da porção distal do intestino grosso."
        },
        "gab": "E",
        "res": "A migração incompleta das cristas neurais gera um segmento intestinal aganglionar espástico.\n- **Etapa 1:** Durante o desenvolvimento fetal, os precursores da crista neural migram no sentido craniocaudal para formar os plexos nervosos intramurais do sistema nervoso entérico (Auerbach e Meissner) no tubo digestivo.\n- **Etapa 2:** A interrupção prematura dessa migração deixa o reto e cólon distal sem inervação nervosa relaxadora própria; o segmento aganglionar permanece permanentemente contraído e estenosado, bloqueando a passagem das fezes e dilatando a montante o cólon normal (megacólon)."
    },
    {
        "enunciado": "Em pacientes com estenose mitral ou fibrilação atrial crônica, observa-se frequentemente dilatação progressiva do átrio esquerdo. De que maneira essa alteração mecânica pode comprimir o nervo laríngeo recorrente esquerdo (Síndrome de Ortner) e qual é o sintoma resultante?",
        "alts": {
            "a": "A compressão do nervo laríngeo paralisia a prega vocal esquerda, manifestando-se por rouquidão (disfonia).",
            "b": "Ocorre bloqueio da respiração pulmonar com perda de olfato nas fossas nasais superiores.",
            "c": "O paciente perde o paladar na ponta da língua e deixa de secretar saliva parotídea.",
            "d": "A compressão paralisia os músculos dos membros superiores impedindo a flexão dos dedos.",
            "e": "Ocorre dilatação das pupilas acompanhada de cegueira noturna transitória em ambos os olhos."
        },
        "gab": "A",
        "res": "A anatomia torácica relaciona intimamente o nervo laríngeo recorrente às estruturas cardíacas dilatadas.\n- **Etapa 1:** O nervo laríngeo recorrente esquerdo desce até o mediastino, contorna o arco aórtico próximo à artéria pulmonar esquerda e sobe de volta em direção à laringe para inervar a maioria dos músculos internos da laringe.\n- **Etapa 2:** A hipertrofia e dilatação expressiva do átrio esquerdo empurra a artéria pulmonar para cima e comprime o nervo de encontro à aorta; a lesão por esmagamento paralisia a prega vocal esquerda ipsilateral, manifestando-se clinicamente como rouquidão persistente (disfonia da Síndrome de Ortner)."
    }
]

def gerar_markdown():
    linhas = []
    linhas.append("---")
    linhas.append('série: "Ensino Médio"')
    linhas.append('disciplina: "Biologia"')
    linhas.append('objeto_de_conhecimento: "Fisiologia Humana V: Sistemas Nervoso e Endócrino — Potencial de Ação, Sinapses, Arco Reflexo, Eixo Hipotálamo-Hipófise e Homeostase Hormonal"')
    linhas.append('ebook_fonte: "em-bio-c40-obj1-fisiologia-humana-nervoso-endocrino.md"')
    linhas.append('habilidades: "EM13CNT202, EM13CNT301"')
    linhas.append('total_exercicios: 60')
    linhas.append('distribuicao:')
    linhas.append('  basico: 20')
    linhas.append('  intermediario: 20')
    linhas.append('  dificil: 20')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios: Fisiologia Humana V — Comunicação e Controle Integrado: Sistemas Nervoso e Endócrino\n")

    linhas.append("## Nível Básico (Questões 1-20)\n")
    for idx, q in enumerate(QUESTOES[:20], 1):
        tag_id = f"q{idx:02d}"
        linhas.append(f"<!-- id: {tag_id} | tipo: multipla-escolha | habilidade: EM13CNT202 | dificuldade: basico | objeto: fisiologia-humana-nervoso-endocrino -->")
        linhas.append(f"### Questão {idx}\n")
        linhas.append(f"{q['enunciado']}\n")
        for let in ['a', 'b', 'c', 'd', 'e']:
            linhas.append(f"{let}) {q['alts'][let]}")
        linhas.append(f"\n**Gabarito:** {q['gab']}")
        linhas.append(f"**Resolução:** {q['res']}\n")

    linhas.append("## Nível Intermediário (Questões 21-40)\n")
    for idx, q in enumerate(QUESTOES[20:40], 21):
        tag_id = f"q{idx:02d}"
        linhas.append(f"<!-- id: {tag_id} | tipo: multipla-escolha | habilidade: EM13CNT202 | dificuldade: intermediario | objeto: fisiologia-humana-nervoso-endocrino -->")
        linhas.append(f"### Questão {idx}\n")
        linhas.append(f"{q['enunciado']}\n")
        for let in ['a', 'b', 'c', 'd', 'e']:
            linhas.append(f"{let}) {q['alts'][let]}")
        linhas.append(f"\n**Gabarito:** {q['gab']}")
        linhas.append(f"**Resolução:** {q['res']}\n")

    linhas.append("## Nível Difícil (Questões 41-60)\n")
    for idx, q in enumerate(QUESTOES[40:60], 41):
        tag_id = f"q{idx:02d}"
        linhas.append(f"<!-- id: {tag_id} | tipo: multipla-escolha | habilidade: EM13CNT202 | dificuldade: dificil | objeto: fisiologia-humana-nervoso-endocrino -->")
        linhas.append(f"### Questão {idx}\n")
        linhas.append(f"{q['enunciado']}\n")
        for let in ['a', 'b', 'c', 'd', 'e']:
            linhas.append(f"{let}) {q['alts'][let]}")
        linhas.append(f"\n**Gabarito:** {q['gab']}")
        linhas.append(f"**Resolução Detalhada:**\n{q['res']}\n")

    linhas.append("## Referências\n")
    linhas.append("1. AIRES, Margarida de Mello. *Fisiologia*. 5. ed. Rio de Janeiro: Guanabara Koogan, 2018.")
    linhas.append("2. BERNE, Robert M.; LEVY, Matthew N.; KOEPPEN, Bruce M.; STANTON, Bruce A. *Fisiologia*. 6. ed. Rio de Janeiro: Elsevier, 2009.")
    linhas.append("3. BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.")
    linhas.append("4. GUYTON, Arthur C.; HALL, John E. *Tratado de Fisiologia Médica*. 13. ed. Rio de Janeiro: Elsevier, 2017.")
    linhas.append("5. SILVERTHORN, Dee Unglaub. *Fisiologia Humana: uma abordagem integrada*. 7. ed. Porto Alegre: Artmed, 2017.")

    conteudo = "\n".join(linhas)

    with open(TEMP_DRAFT, "w", encoding="utf-8") as f:
        f.write(conteudo)
    print(f"[OK] Rascunho temporário gerado em: {TEMP_DRAFT}")

def validar():
    print(f"[INFO] Executando validador_educamob.py...")
    validador = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\validador_educamob.py"
    cmd = [sys.executable, validador, TEMP_DRAFT, DESTINO]
    resultado = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print(resultado.stdout)
    if resultado.stderr:
        print("[STDERR]", resultado.stderr)
    if resultado.returncode == 0:
        print("[SUCESSO] Capítulo 40 homologado com Exit Code 0!")
    else:
        print(f"[FALHA] Validador retornou código {resultado.returncode}")
        sys.exit(resultado.returncode)

if __name__ == "__main__":
    gerar_markdown()
    validar()

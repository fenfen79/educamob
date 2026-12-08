# -*- coding: utf-8 -*-
"""
Gerador de Exercícios - Capítulo 17: Lipídios, Sabões e Detergentes
Química III - 3ª Série do Ensino Médio
60 Questões (20 Básicas, 20 Intermediárias, 20 Difíceis com Scaffolding)
"""

import os
import re
import subprocess
import sys
from collections import Counter
from difflib import SequenceMatcher

questoes = [
    # ==========================================
    # NÍVEL BÁSICO (q01 a q20)
    # ==========================================
    {
        "id": "q01",
        "dificuldade": "basico",
        "habilidade": "EM13CNT104",
        "enunciado": "Os lipídios constituem uma ampla e heterogênea classe de biomoléculas que se agrupam no organismo animal e vegetal com base em uma propriedade física comum, que consiste em:",
        "alternativas": [
            "A) apresentar baixíssima solubilidade em água e alta solubilidade em solventes orgânicos apolares como hexano e éter.",
            "B) serem eletrólitos fortes que conduzem corrente elétrica em solução aquosa diluída.",
            "C) apresentarem massa molar estritamente inferior a cinquenta gramas por mol.",
            "D) formarem cristais solúveis exclusivamente em ácidos minerais concentrados.",
            "E) sublimarem espontaneamente à temperatura ambiente de vinte e cinco graus Celsius."
        ],
        "gabarito": "A",
        "explicacao": "A definição operacional clássica dos lipídios baseia-se em sua solubilidade: são biomoléculas praticamente insolúveis em água (hidrofóbicas/lipofílicas), mas prontamente solúveis em solventes orgânicos de baixa polaridade (éter etílico, clorofórmio, benzeno, hexano)."
    },
    {
        "id": "q02",
        "dificuldade": "basico",
        "habilidade": "EM13CNT202",
        "enunciado": "Os triacilgliceróis (triglicerídeos), constituintes fundamentais dos óleos e gorduras, são ésteres triplos formados pela reação entre:",
        "alternativas": [
            "A) uma molécula de glicerol (propano-1,2,3-triol) e três moléculas de ácidos graxos de cadeia longa.",
            "B) três moléculas de etanol e um único ácido tricarboxílico aromático.",
            "C) uma molécula de glicose e três moléculas de aminoácidos sulfurados.",
            "D) duas moléculas de colesterol e uma cadeia linear de ácido fosfórico.",
            "E) três moléculas de metanol e um monoéster graxo insaturado."
        ],
        "gabarito": "A",
        "explicacao": "Os triglicerídeos são triésteres derivados do glicerol (triálcool propano-1,2,3-triol) esterificado em suas três hidroxilas por três moléculas de ácidos monocarboxílicos alifáticos de cadeia longa (ácidos graxos)."
    },
    {
        "id": "q03",
        "dificuldade": "basico",
        "habilidade": "EM13CNT202",
        "enunciado": "A principal diferença estrutural que determina o fato de os óleos vegetais serem líquidos e as gorduras animais serem sólidas à temperatura ambiente reside no:",
        "alternativas": [
            "A) maior grau de insaturações com configuração cis nas caudas carbônicas dos óleos, impedindo o empacotamento compacto.",
            "B) número ímpar de hidroxilas livres presentes na molécula das gorduras sólidas.",
            "C) fato de os óleos não possuírem átomos de oxigênio em sua constituição molecular.",
            "D) tamanho microscópico dos átomos de carbono nas gorduras saturadas animais.",
            "E) teor de água quimicamente aprisionada na forma de hidratos inorgânicos nos óleos."
        ],
        "gabarito": "A",
        "explicacao": "Ácidos graxos insaturados com duplas ligações *cis* apresentam dobras rígidas ('cotovelos') que dificultam a aproximação e o empacotamento das cadeias por forças de dispersão de London, reduzindo o ponto de fusão (óleos líquidos). Gorduras saturadas têm cadeias lineares que empacotam eficientemente (sólidos)."
    },
    {
        "id": "q04",
        "dificuldade": "basico",
        "habilidade": "EM13CNT207",
        "enunciado": "A hidrogenação catalítica industrial de óleos vegetais líquidos sobre catalisador de níquel é empregada na fabricação de margarinas com o propósito de:",
        "alternativas": [
            "A) adicionar hidrogênio às ligações duplas de carbono-carbono, aumentando o ponto de fusão e convertendo o óleo líquido em gordura semissólida.",
            "B) oxidar o glicerol liberando gás oxigênio puro para enriquecer o sabor.",
            "C) remover todos os átomos de carbono transformando o alimento em água pura.",
            "D) transformar os lipídios em carboidratos complexos semelhantes ao amido.",
            "E) evaporar os ácidos graxos voláteis para diminuir a densidade calórica."
        ],
        "gabarito": "A",
        "explicacao": "A hidrogenação catalítica adiciona $\text{H}_2$ através das ligações pi ($\text{C}=\text{C}$) dos ácidos graxos insaturados, tornando as cadeias saturadas (ou parcialmente hidrogenadas), o que eleva a temperatura de fusão do produto e estabiliza a margarina contra oxidação rançosa."
    },
    {
        "id": "q05",
        "dificuldade": "basico",
        "habilidade": "EM13CNT104",
        "enunciado": "As ceras biológicas (cerídeos), encontradas na superfície de folhas vegetais e na colmeia de abelhas, são ésteres simples derivados da condensação de:",
        "alternativas": [
            "A) um ácido graxo de cadeia longa com um monoálcool alifático também de cadeia longa.",
            "B) glicerol puro com três moléculas de ácido sulfúrico concentrado.",
            "C) sacarose com dois ácidos dicarboxílicos insaturados voláteis.",
            "D) fenol com cloreto de sódio em meio fortemente alcalino.",
            "E) uma pentose aromática com uma amina primária zwitteriônica."
        ],
        "gabarito": "A",
        "explicacao": "Os cerídeos são monoésteres resultantes da união de um ácido graxo superior (14 a 36 carbonos) com um monoálcool alifático superior (16 a 30 carbonos). Essa constituição puramente apolar confere excelente impermeabilidade à água."
    },
    {
        "id": "q06",
        "dificuldade": "basico",
        "habilidade": "EM13CNT202",
        "enunciado": "Os fosfolipídios (fosfoglicerídeos) são lipídios estruturais essenciais das membranas celulares. Sua principal peculiaridade química reside em seu caráter anfifílico, caracterizado por:",
        "alternativas": [
            "A) possuir uma 'cabeça' polar hidrofílica contendo fosfato e duas 'caudas' apolares hidrofóbicas hidrocarbônicas.",
            "B) ser totalmente insolúvel tanto em solventes polares quanto em solventes apolares.",
            "C) apresentar três grupos fosfato sem qualquer resíduo de carbono.",
            "D) dissolver metais nobres através de reações eletroquímicas espontâneas.",
            "E) perder todas as suas ligações químicas em meio aquoso neutro."
        ],
        "gabarito": "A",
        "explicacao": "Os fosfolipídios contêm uma porção polar hidrofílica (a cabeça contendo o grupo fosfato ligado a álcoois aminados como colina ou etanolamina) e uma porção apolar hidrofóbica (as duas caudas hidrocarbônicas de ácidos graxos esterificadas no glicerol), tornando a molécula anfifílica."
    },
    {
        "id": "q07",
        "dificuldade": "basico",
        "habilidade": "EM13CNT202",
        "enunciado": "Devido ao caráter anfifílico dos fosfolipídios, em meio aquoso eles se auto-organizam espontaneamente para constituir a base da membrana celular na forma de:",
        "alternativas": [
            "A) uma bicamada lipídica com as caudas hidrofóbicas voltadas para o interior e as cabeças polares expostas à água.",
            "B) uma folha rígida de cristal inorgânico impenetrável por qualquer molécula.",
            "C) uma solução homogênea límpida sem qualquer interface microscópica.",
            "D) filamentos de polietileno de alta densidade covalentemente cruzados.",
            "E) tubos cilíndricos de carbono puro que conduzem calor e eletricidade."
        ],
        "gabarito": "A",
        "explicacao": "Em meio aquoso, os fosfolipídios formam uma bicamada contínua: as caudas apolares apantanam-se no interior hidrofóbico afastadas da água, enquanto as cabeças fosfatadas polares voltam-se para as fases aquosas externa e citoplasmática."
    },
    {
        "id": "q08",
        "dificuldade": "basico",
        "habilidade": "EM13CNT104",
        "enunciado": "O colesterol é uma molécula lipídica fundamental da família dos esteroides. Seu núcleo estrutural característico é denominado ciclopentanoper-hidrofenantreno e é composto por:",
        "alternativas": [
            "A) quatro anéis de carbono fusionados entre si (três anéis de seis membros e um de cinco membros).",
            "B) uma cadeia perfeitamente linear contendo vinte e sete átomos de nitrogênio.",
            "C) um único anel benzênico ligado a uma cadeia de sacarose hidrossolúvel.",
            "D) cinco anéis aromáticos idênticos conjugados com ligações triplas.",
            "E) polímeros de isopreno desprovidos de centros estereogênicos quirais."
        ],
        "gabarito": "A",
        "explicacao": "Todos os esteroides possuem o núcleo tetracíclico do ciclopentanoper-hidrofenantreno, formado por três anéis de ciclo-hexano (denominados A, B e C) fundidos a um anel de ciclopentano (anel D)."
    },
    {
        "id": "q09",
        "dificuldade": "basico",
        "habilidade": "EM13CNT104",
        "enunciado": "Além de modular a fluidez das membranas plasmáticas animais, o colesterol atua no organismo humano como precursor bioquímico direto de:",
        "alternativas": [
            "A) hormônios esteroides (como cortisol, testosterona e estrogênio) e sais biliares.",
            "B) todas as moléculas de DNA e RNA do núcleo celular.",
            "C) enzimas proteicas digestivas como a pepsina e a tripsina.",
            "D) carboidratos de reserva energética como o amido e a celulose.",
            "E) hemoglobina e mioglobina transportadoras de gás oxigênio."
        ],
        "gabarito": "A",
        "explicacao": "O colesterol é a matéria-prima biológica precursora para a biossíntese dos hormônios esteroides corticais e sexuais (aldosterona, cortisol, testosterona, estradiol, progesterona), da vitamina D e dos ácidos/sais biliares hepáticos."
    },
    {
        "id": "q10",
        "dificuldade": "basico",
        "habilidade": "EM13CNT202",
        "enunciado": "A reação clássica de saponificação, utilizada há milênios para a fabricação artesanal e industrial de sabão, consiste na:",
        "alternativas": [
            "A) hidrólise alcalina de triacilgliceróis na presença de base forte (NaOH ou KOH), gerando sais de ácidos graxos e glicerol.",
            "B) oxidação violenta de hidrocarbonetos com gás cloro a quatrocentos graus Celsius.",
            "C) redução eletroquímica de sulfatos inorgânicos com carvão ativado a vácuo.",
            "D) esterificação direta de açúcares com ácido sulfúrico concentrado.",
            "E) condensação peptídica de aminoácidos sulfurados em pH fortemente ácido."
        ],
        "gabarito": "A",
        "explicacao": "A saponificação é a hidrólise de ésteres graxos (triglicerídeos) promovida por bases inorgânicas fortes ($\text{NaOH}$ ou $\text{KOH}$) a quente, produzindo os correspondentes sais alcalinos de ácidos graxos (sabões) e liberando o glicerol solúvel em água."
    },
    {
        "id": "q11",
        "dificuldade": "basico",
        "habilidade": "EM13CNT202",
        "enunciado": "A diferença física básica entre um sabão em barra duro comum e um sabão líquido reside na escolha da base utilizada na saponificação:",
        "alternativas": [
            "A) o hidróxido de sódio (NaOH) produz sabões sólidos duros, enquanto o hidróxido de potássio (KOH) produz sabões moles ou líquidos.",
            "B) o hidróxido de cálcio gera sabões solúveis transparentes e o de sódio gera sabões gasosos.",
            "C) o hidróxido de potássio oxida o glicerol a carvão tornando o sabão insolúvel.",
            "D) qualquer base produz substâncias idênticas em textura e viscosidade.",
            "E) o hidróxido de amônio precipita o sabão em forma de cristais metálicos."
        ],
        "gabarito": "A",
        "explicacao": "O cátion $\text{Na}^+$ favorece maior empacotamento cristalino dos sais de carboxilato graxo, resultando em sabões duros e sólidos; já o cátion $\text{K}^+$, de maior raio iônico e menor energia de rede cristalina, gera sabões mais solúveis, moles ou líquidos."
    },
    {
        "id": "q12",
        "dificuldade": "basico",
        "habilidade": "EM13CNT105",
        "enunciado": "As moléculas de sabão atuam na remoção de sujeira oleosa porque possuem estrutura anfifílica. Na água, essas moléculas organizam-se espontaneamente em agregados esféricos microscópicos denominados:",
        "alternativas": [
            "A) micelas, que aprisionam o óleo apolar no núcleo hidrofóbico e expõem os carboxilatos polares à água.",
            "B) nanotubos de carbono condutores de alta resistência à tração.",
            "C) cristais poliméricos insolúveis que arranham mecanicamente os tecidos.",
            "D) bolhas gasosas de metano que quebram as gotas de sujeira por explosão.",
            "E) macromoléculas de celulose que absorvem o óleo por capilaridade estática."
        ],
        "gabarito": "A",
        "explicacao": "Em água, as moléculas de sabão agregam-se formando micelas esféricas: as caudas apolares sequestram a gordura hidrofóbica para o seu interior, enquanto as extremidades iônicas carboxilato ficam na superfície da micela, interagindo favoravelmente com a água e mantendo a emulsão dispersa."
    },
    {
        "id": "q13",
        "dificuldade": "basico",
        "habilidade": "EM13CNT105",
        "enunciado": "A adição de sabão ou detergente à água pura diminui sensivelmente uma importante propriedade física do líquido, facilitando a penetração da solução nos tecidos. Essa propriedade é a:",
        "alternativas": [
            "A) tensão superficial da água.",
            "B) densidade absoluta do solvente.",
            "C) velocidade de propagação do som.",
            "D) massa molar das moléculas de água.",
            "E) constante de gravitação universal."
        ],
        "gabarito": "A",
        "explicacao": "Sabões e detergentes são tensoativos (surfactantes): acumulam-se na interface ar-água e rompem parte das ligações de hidrogênio superficiais, reduzindo drasticamente a tensão superficial da água e aumentando sua capacidade de molhar superfícies (umectância)."
    },
    {
        "id": "q14",
        "dificuldade": "basico",
        "habilidade": "EM13CNT105",
        "enunciado": "Um dos problemas históricos do uso exclusivo de sabões tradicionais de sais de ácidos graxos é sua ineficiência em águas duras. Uma água é dita dura quando contém elevadas concentrações de cátions divalentes de:",
        "alternativas": [
            "A) cálcio e magnésio, que precipitam com os íons carboxilato do sabão formando sais insolúveis.",
            "B) sódio e potássio, que dissolvem excessivamente a sujeira tornando-a invisível.",
            "C) ouro e platina, que catalisam a quebra imediata do tecido.",
            "D) hidrogênio puro em estado de plasma a alta pressão.",
            "E) cloro e bromo gasosos que oxidam a barra de sabão instantaneamente."
        ],
        "gabarito": "A",
        "explicacao": "Águas duras contêm cátions $\text{Ca}^{2+}$ e $\text{Mg}^{2+}$. Os ânions carboxilato do sabão reagem com esses íons formando precipitados insolúveis de carboxilato de cálcio/magnésio ('escória de sabão'), anulando a ação detergente até que todo o cálcio seja consumido."
    },
    {
        "id": "q15",
        "dificuldade": "basico",
        "habilidade": "EM13CNT105",
        "enunciado": "Quando uma solução de sabão tradicional é submetida a um meio moderadamente ácido (pH menor que 5), observa-se a perda imediata de sua capacidade de espumar e lavar. Isso ocorre porque:",
        "alternativas": [
            "A) os ânions carboxilato são protonados, convertendo-se em ácidos graxos livres neutros que precipitam por serem insolúveis em água.",
            "B) o ácido cliva as ligações carbono-carbono liberando monóxido de carbono e metano.",
            "C) o glicerol sofre combustão espontânea tornando a solução inflamável.",
            "D) os íons sódio transformam-se em sódio metálico violento.",
            "E) o sabão se funde em uma camada homogênea de sacarose cristalina."
        ],
        "gabarito": "A",
        "explicacao": "Em meio ácido, ocorre a reação $\text{R-COO}^- + \text{H}^+ \rightleftharpoons \text{R-COOH}_{(s)}$. O ácido graxo neutro resultante é insolúvel em água e carece de cabeça iônica polar para formar micelas estáveis, precipitando e inutilizando a ação detergente."
    },
    {
        "id": "q16",
        "dificuldade": "basico",
        "habilidade": "EM13CNT105",
        "enunciado": "Para superar as desvantagens dos sabões frente a águas duras e ácidas, a indústria química desenvolveu os detergentes sintéticos. O grupo polar aniônico característico presente na maioria dos detergentes em pó convencionais é o grupo:",
        "alternativas": [
            "A) sulfonato ($-\text{SO}_3^-$) ou sulfato ($-\text{OSO}_3^-$), cujos sais de cálcio e magnésio são solúveis em água.",
            "B) amônio quaternário catiônico bactericida.",
            "C) éter volátil de baixo ponto de ebulição.",
            "D) carboxilato de chumbo insolúvel.",
            "E) hidrocarboneto cíclico saturado apolar."
        ],
        "gabarito": "A",
        "explicacao": "Os detergentes sintéticos aniônicos (como o linear alquilbenzenossulfonato de sódio - LAS) possuem grupos sulfonato ($-\text{SO}_3^-$). Como o ácido sulfônico correspondente é um ácido forte ($\text{pK}_a < 0$), eles não protonam em pH moderadamente ácido e seus sais de cálcio e magnésio permanecem solúveis em água dura."
    },
    {
        "id": "q17",
        "dificuldade": "basico",
        "habilidade": "EM13CNT307",
        "enunciado": "Na década de 1960, rios e estações de tratamento enfrentaram graves crises ambientais de espuma decorrentes do uso de detergentes ramificados (não biodegradáveis). A legislação atual exige o uso de detergentes biodegradáveis, caracterizados por apresentarem:",
        "alternativas": [
            "A) cadeia carbônica hidrofóbica alifática linear e não ramificada, que permite a digestão por bactérias do meio ambiente via beta-oxidação.",
            "B) anéis aromáticos contendo cinco átomos de flúor bioacumuláveis.",
            "C) ausência total de átomos de hidrogênio na molécula surfactante.",
            "D) átomos de fósforo quelados com mercúrio metálico estabilizador.",
            "E) cadeias altamente hiper-ramificadas que impedem qualquer ação biológica."
        ],
        "gabarito": "A",
        "explicacao": "Bactérias presentes nos rios e solos possuem complexos enzimáticos adaptados à degradação oxidativa ($\beta$-oxidação) de cadeias hidrocarbônicas estritamente lineares. Detergentes com ramificações contendo carbonos quaternários impedem a aproximação enzimática, persistindo no meio ambiente."
    },
    {
        "id": "q18",
        "dificuldade": "basico",
        "habilidade": "EM13CNT307",
        "enunciado": "O acúmulo descontrolado de detergentes convencionais em corpos d'água pode intensificar o processo ecológico de eutrofização devido principalmente à presença de aditivos industriais formulados à base de:",
        "alternativas": [
            "A) tripolifosfatos empregados como sequestrantes de íons cálcio e tamponantes da lavagem.",
            "B) cloreto de sódio utilizado para aumentar o brilho das roupas brancas.",
            "C) corantes fluorescentes sintetizados à base de clorofila vegetal purificada.",
            "D) essências cítricas derivadas de cascas de laranja e limão.",
            "E) pequenas esferas de sílica purificada insolúveis em água doce."
        ],
        "gabarito": "A",
        "explicacao": "Detergentes industriais frequentemente utilizavam tripolifosfato de sódio ($\text{Na}_5\text{P}_3\text{O}_{10}$) como coadjuvante (*builder*) para quelar cálcio. Ao atingir rios e lagos, o fosfato atua como nutriente limitante fertilizante, desencadeando a proliferação excessiva de algas (eutrofização)."
    },
    {
        "id": "q19",
        "dificuldade": "basico",
        "habilidade": "EM13CNT104",
        "enunciado": "No sangue humano, o colesterol e os triglicerídeos não circulam livres no plasma aquoso por serem insolúveis. Eles são empacotados e transportados em partículas esféricas macromoleculares denominadas:",
        "alternativas": [
            "A) lipoproteínas plasmáticas (como quilomícrons, VLDL, LDL e HDL).",
            "B) hemácias polares transportadoras de gases respiratórios.",
            "C) cristais minerais de fosfato de cálcio ósseo.",
            "D) plaquetas desprovidas de membranas fosfolipídicas.",
            "E) imunoglobulinas sintetizadas exclusivamente pela tireoide."
        ],
        "gabarito": "A",
        "explicacao": "Os lipídios apolares (colesterol livre, ésteres de colesterila e triglicerídeos) são transportados na circulação na forma de complexos macromoleculares chamados lipoproteínas, formadas por um núcleo hidrofóbico envolto por uma monocamada de fosfolipídios, colesterol e apolipoproteínas."
    },
    {
        "id": "q20",
        "dificuldade": "basico",
        "habilidade": "EM13CNT104",
        "enunciado": "Na avaliação laboratorial do perfil lipídico, o chamado 'colesterol bom' (associado à fração HDL) diferencia-se clinicamente do 'colesterol ruim' (associado à fração LDL) porque:",
        "alternativas": [
            "A) o HDL realiza o transporte reverso recolhendo o excesso de colesterol dos tecidos e vasos até o fígado para excreção, enquanto o LDL entrega colesterol às células periféricas podendo se oxidar e acumular na parede arterial.",
            "B) o HDL é uma molécula inorgânica isenta de átomos de carbono e oxigênio.",
            "C) a molécula de colesterol presente no HDL possui fórmula química completamente diferente da do LDL.",
            "D) o LDL dissolve os ossos através de processos corrosivos enzimáticos.",
            "E) o HDL atua estimulando a síntese de triglicerídeos saturados nas artérias coronárias."
        ],
        "gabarito": "A",
        "explicacao": "A molécula de colesterol é rigorosamente a mesma em ambas; o que varia é o carreador. O LDL leva colesterol do fígado aos tecidos (quando em excesso e oxidado, deposita-se nas artérias formando placas de ateroma). O HDL recolhe o colesterol periférico e o devolve ao fígado (transporte reverso de colesterol)."
    },

    # ==========================================
    # NÍVEL INTERMEDIÁRIO (q21 a q40)
    # ==========================================
    {
        "id": "q21",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT202",
        "enunciado": "O índice de saponificação de um óleo ou gordura é definido tecnicamente como a massa em miligramas de hidróxido de potássio (KOH) necessária para saponificar completamente um grama da amostra lipídica. Esse parâmetro analítico guarda uma relação inversamente proporcional com:",
        "alternativas": [
            "A) a massa molar média dos triacilgliceróis constituintes da amostra analisada.",
            "B) o teor de oxigênio presente na atmosfera do laboratório de controle.",
            "C) a densidade de cargas elétricas positivas do cátion potássio.",
            "D) o número de ligações de hidrogênio intermoleculares da água destilada.",
            "E) a temperatura de congelamento do glicerol puro desidratado."
        ],
        "gabarito": "A",
        "explicacao": "Como $1\\text{ mol}$ de triglicerídeo consome estequiometricamente $3\\text{ mols}$ de $\text{KOH}$ ($168.300\\text{ mg}$), quanto menor a massa molar média das cadeias de ácidos graxos, maior será o número de moléculas de éster presentes em $1\\text{ g}$ de gordura e, portanto, maior será o índice de saponificação."
    },
    {
        "id": "q22",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT207",
        "enunciado": "O índice de iodo de uma gordura quantifica a massa em gramas de iodo ($I_2$) que reage por adição com 100 gramas de amostra lipídica. Um índice de iodo muito elevado revela que a amostra possui:",
        "alternativas": [
            "A) alto teor de ácidos graxos poli-insaturados contendo múltiplas ligações duplas carbono-carbono.",
            "B) predominância estrita de ácidos graxos saturados sem qualquer insaturação alifática.",
            "C) concentração nula de glicerol em sua estrutura molecular canônica.",
            "D) presença exclusiva de ceras biológicas insolúveis em solventes clorados.",
            "E) teor excessivo de sabões sódicos que precipitaram na fase orgânica."
        ],
        "gabarito": "A",
        "explicacao": "O iodo adiciona-se às ligações duplas ($\text{C}=\text{C}$) dos ácidos graxos. Assim, quanto maior o índice de iodo de um óleo, maior é a sua insaturação (por exemplo, óleo de linhaça tem índice de iodo $\\approx 180$, enquanto a manteiga ou o óleo de coco saturado têm índices inferiores a $40$)."
    },
    {
        "id": "q23",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT104",
        "enunciado": "Durante a fritura prolongada e reutilização repetitiva de óleos vegetais em altas temperaturas, ocorrem reações térmicas e oxidativas que geram hidroperóxidos lipídicos e ácidos graxos trans. Os ácidos graxos trans de origem industrial elevam o risco cardiovascular porque:",
        "alternativas": [
            "A) possuem geometria linear estendida análoga aos saturados, o que aumenta os níveis séricos de LDL-colesterol aterogênico e diminui os níveis de HDL-colesterol.",
            "B) convertem-se espontaneamente em cianeto de sódio ao entrarem em contato com a bile.",
            "C) impedem a dissolução de vitaminas hidrossolúveis como a vitamina C na urina.",
            "D) polimerizam nos capilares formando redes de nylon indegradáveis.",
            "E) clivam as ligações fosfodiéster do DNA dos leucócitos circulantes."
        ],
        "gabarito": "A",
        "explicacao": "A conformação *trans* confere à cadeia hidrocarbônica uma geometria linear retilínea semelhante à dos ácidos graxos saturados, permitindo empacotamento em retículos lipídicos anômalos. Na fisiologia humana, gorduras trans aumentam a fração LDL aterogênica, ativam processos inflamatórios endoteliais e reduzem a fração protetora HDL."
    },
    {
        "id": "q24",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT104",
        "enunciado": "Os ácidos graxos essenciais ômega-3 (como o ácido alfa-linolênico) e ômega-6 (como o ácido linoleico) são denominados 'essenciais' para mamíferos terrestres porque:",
        "alternativas": [
            "A) o organismo humano carece de enzimas dessaturases capazes de introduzir ligações duplas além do carbono 9 em direção ao carbono metílico terminal ômega.",
            "B) fornecem mais de cem quilocalorias por grama oxidada na mitocôndria hepática.",
            "C) apresentam sabor adocicado indispensável ao paladar gustativo lingual.",
            "D) são constituídos unicamente por ligações triplas estáveis frente a enzimas.",
            "E) substituem totalmente o colesterol nas membranas de todos os órgãos viscerais."
        ],
        "gabarito": "A",
        "explicacao": "Células humanas possuem dessaturases que inserem insaturações apenas entre o carbono 9 e a carboxila ($\Delta^9$). Elas não conseguem introduzir duplas ligações nos carbonos $\omega-3$ e $\omega-6$ (contando a partir da extremidade metílica terminal oposta à carboxila), demandando sua ingestão obrigatória na dieta alimentar."
    },
    {
        "id": "q25",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT202",
        "enunciado": "A rancificação oxidativa de gorduras e alimentos ricos em lipídios (odor e sabor desagradáveis de ranço) é desencadeada primariamente por um mecanismo químico que envolve:",
        "alternativas": [
            "A) ataque de radicais livres ao hidrogênio bis-alílico da cadeia insaturada, gerando hidroperóxidos instáveis que se clivam em aldeídos e ácidos voláteis de cadeia curta.",
            "B) hidrólise por bases inorgânicas fortes que transformam a gordura em cal virgem.",
            "C) redução forçada por hidrogênio metálico que satura as cadeias carbônicas a frio.",
            "D) precipitação seletiva de sais de ferro que conferem magnetismo permanente ao óleo.",
            "E) congelamento dos triacilgliceróis abaixo de zero grau Celsius sem oxigênio."
        ],
        "gabarito": "A",
        "explicacao": "A oxidação lipídica é um processo autocatalítico em cadeia por radicais livres. Os hidrogênios nas posições bis-alílicas (entre duas duplas ligações) possuem baixa energia de dissociação ($\text{C}-\text{H}$ fraca) e são facilmente abstraídos por oxigênio singleto ou radicais, formando peróxidos que se decompõem em compostos voláteis pungentes (hexanal, acroleína, ácido butírico)."
    },
    {
        "id": "q26",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT105",
        "enunciado": "A Concentração Micelar Crítica (CMC) é uma propriedade físico-química fundamental de soluções de tensoativos. Ao atingir a CMC em meio aquoso, observa-se que:",
        "alternativas": [
            "A) a tensão superficial da solução atinge um platô quase constante e as moléculas adicionais de surfactante passam a agregar-se espontaneamente na forma de micelas.",
            "B) todo o sabão precipita instantaneamente no fundo do recipiente como sal insolúvel.",
            "C) a água evapora subitamente devido a um calor latente de combustão exotérmico.",
            "D) o solvente perde a capacidade de conduzir calor e corrente elétrica para sempre.",
            "E) a viscosidade da solução cai a zero, assemelhando-se ao vácuo absoluto."
        ],
        "gabarito": "A",
        "explicacao": "Abaixo da CMC, as moléculas de surfactante adsorvem-se na interface ar-água e diminuem acentuadamente a tensão superficial. Uma vez saturada a superfície (ao atingir a CMC), a tensão superficial atinge seu valor mínimo estável e qualquer surfactante adicionado passa a se auto-associar em micelas no seio da solução aquosa."
    },
    {
        "id": "q27",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT105",
        "enunciado": "Os detergentes sintéticos são classificados de acordo com a carga de sua cabeça hidrofílica em aniônicos, catiônicos, não-iônicos e anfotéricos. Constitui um exemplo típico e aplicação comum de detergente catiônico:",
        "alternativas": [
            "A) sais de amônio quaternário (como o cloreto de cetiltrimetilamônio), empregados como amaciantes de roupas e antissépticos bactericidas.",
            "B) sabões sódicos de ácidos graxos utilizados em sabonetes neutros artesanais.",
            "C) álcoois graxos etoxilados polares utilizados em cosméticos biodegradáveis.",
            "D) alquilbenzenossulfonatos lineares presentes em detergentes em pó para lava-roupas.",
            "E) fosfatos inorgânicos de cálcio formulados como pós abrasivos de limpeza."
        ],
        "gabarito": "A",
        "explicacao": "Tensoativos catiônicos possuem uma cabeça com carga positiva, tipicamente um sal de amônio quaternário ($\text{R-N}^+(\text{CH}_3)_3\,\text{Cl}^-$). Eles adsorvem em superfícies carregadas negativamente (fibras de tecidos, cabelos e membranas celulares bacterianas), servindo como excelentes amaciantes têxteis, condicionadores e desinfetantes bactericidas."
    },
    {
        "id": "q28",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT105",
        "enunciado": "Os detergentes não-iônicos (como os álcoois graxos polietoxilados) não geram íons livres em solução aquosa. Sua excelente solubilidade em água e atividade tensoativa são garantidas por:",
        "alternativas": [
            "A) uma sucessão de unidades de óxido de etileno repetitivas capazes de formar múltiplas ligações de hidrogênio com a água.",
            "B) ligações covalentes com íons sódio metálico dissolvidos em solvente anidro.",
            "C) dissociação de grupos sulfônicos que liberam prótons em altíssima acidez.",
            "D) presença de partículas microscópicas de carvão ativado suspensas na emulsão.",
            "E) atração magnética gerada por elétrons desemparelhados de radicais livres estáveis."
        ],
        "gabarito": "A",
        "explicacao": "Detergentes não-iônicos contêm longas caudas hidrofóbicas acopladas a cadeias polietoxiladas ($-\text{O}-\text{CH}_2-\text{CH}_2-_n\text{OH}$). Os múltiplos átomos de oxigênio da cadeia de poliéter formam extensas redes de ligações de hidrogênio com as moléculas de água, conferindo solubilidade sem dependência de dissociação iônica."
    },
    {
        "id": "q29",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT207",
        "enunciado": "O biodiesel comercial é sintetizado a partir de óleos vegetais residuais ou gordura animal por meio de uma reação de transesterificação. Os reagentes e catalisadores químicos típicos empregados nesse processo industrial são:",
        "alternativas": [
            "A) triglicerídeos e um monoálcool de cadeia curta (metanol ou etanol) na presença de um catalisador básico como hidróxido de sódio ou potássio.",
            "B) ésteres e gás oxigênio puro sob pressão hidrostática de mil atmosferas sem solvente.",
            "C) sabões sólidos e ácido nítrico fumegante catalisados por permanganato de potássio.",
            "D) glicerol desidratado e gasolina fóssil catalisados por platina pura a frio.",
            "E) ácidos nucleicos purificados e álcool isopropílico em meio neutro."
        ],
        "gabarito": "A",
        "explicacao": "A transesterificação do biodiesel consiste na reação de substituição nucleofílica acílica entre os triésteres do óleo vegetal (triglicerídeos) e $3\\text{ equivalentes}$ de monoálcool leve ($\text{CH}_3\text{OH}$ ou $\text{CH}_3\text{CH}_2\text{OH}$) sob catálise básica ($\text{NaOH}/\text{KOH}$), gerando uma mistura de ésteres metílicos ou etílicos de ácidos graxos (biodiesel) e glicerol como subproduto."
    },
    {
        "id": "q30",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT104",
        "enunciado": "As prostaglandinas, tromboxanos e leucotrienos compreendem uma família de mediadores lipídicos locais potentes denominados eicosanoides. Sua síntese metabólica celular parte fundamentalmente do:",
        "alternativas": [
            "A) ácido araquidônico, um ácido graxo poli-insaturado de vinte átomos de carbono liberado das membranas.",
            "B) ácido fórmico, monocarboxílico de um único carbono sintetizado na urina.",
            "C) colesterol esterificado com sais biliares na luz vesicular duodenal.",
            "D) acetato de etila volátil gerado pela fermentação anaeróbica dos enterócitos.",
            "E) glicerol livre fosforilado pela via glicolítica em aerobiose estrita."
        ],
        "gabarito": "A",
        "explicacao": "Os eicosanoides (do grego *eikosi*, vinte) derivam do ácido araquidônico ($\text{C}_{20}\text{H}_{32}\text{O}_2$), um ácido graxo ômega-6 tetra-insaturado presente nos fosfolipídios de membrana. Sob estímulo inflamatório, a fosfolipase $\text{A}_2$ libera o ácido araquidônico, que é oxidado pelas enzimas ciclo-oxigenases (COX-1 e COX-2) a prostaglandinas."
    },
    {
        "id": "q31",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT104",
        "enunciado": "Anti-inflamatórios não esteroides (AINEs), tais como o ácido acetilsalicílico e o ibuprofeno, exercem sua potente ação analgésica e antipirética por meio da inibição enzimática das:",
        "alternativas": [
            "A) ciclo-oxigenases (COX-1 e COX-2), bloqueando a conversão do ácido araquidônico em prostaglandinas mediadoras da dor e inflamação.",
            "B) lipases pancreáticas, impedindo a absorção intestinal de colesterol da dieta.",
            "C) enzimas da cadeia respiratória mitocondrial produtoras de trifosfato de adenosina.",
            "D) DNA polimerases nucleares, interrompendo a mitose em todos os tecidos inflamados.",
            "E) amilases salivares, prevenindo a quebra de sacarose em frutose e glicose."
        ],
        "gabarito": "A",
        "explicacao": "Os AINEs atuam inibindo as enzimas ciclo-oxigenases (COX), que catalisam a ciclização e oxigenação do ácido araquidônico a prostaglandinas pró-inflamatórias ($\text{PGE}_2$) e tromboxano $\text{A}_2$. O bloqueio dessa cascata atenua a febre, a vasodilatação e a sensibilização de nociceptores de dor."
    },
    {
        "id": "q32",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT104",
        "enunciado": "Os esfingolipídios, como as esfingomielinas, são lipídios complexos que se diferenciam dos glicerofosfolipídios comuns por utilizarem como esqueleto estrutural principal a molécula de:",
        "alternativas": [
            "A) esfingosina, um aminoálcool de dezoito carbonos insaturado, em vez do triálcool glicerol.",
            "B) celobiose, dissacarídeo cristalino derivado da hidrólise parcial de madeira.",
            "C) fenantreno puro desprovido de qualquer substituinte contendo nitrogênio.",
            "D) ácido nítrico concentrado que oxida as membranas celulares mielinizadas.",
            "E) acetona aromática contendo quatro ramificações polipeptídicas solúveis."
        ],
        "gabarito": "A",
        "explicacao": "Nos esfingolipídios (abundantes no tecido nervoso e na bainha de mielina dos axônios), o glicerol é substituído pela esfingosina, um aminoálcool de cadeia longa ($\text{C}_{18}$). O ácido graxo liga-se ao grupo amino por ligação amídica (formando a ceramida), e a hidroxila terminal liga-se a fosfocolina ou a resíduos glicídicos."
    },
    {
        "id": "q33",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT207",
        "enunciado": "Ao comparar o processo de combustão de um ácido graxo saturado com a combustão de uma molécula de glicose de mesma massa, constata-se que o lipídio libera mais que o dobro de energia calórica. Essa discrepância energética fundamenta-se no fato de:",
        "alternativas": [
            "A) os carbonos dos ácidos graxos encontrarem-se em um estado de oxidação médio muito mais reduzido que os carbonos parcialmente oxigenados dos carboidratos.",
            "B) o ácido graxo conter átomos de fósforo que amplificam as chamas por fissão nuclear.",
            "C) a glicose possuir maior massa molar que qualquer triacilglicerol de reserva.",
            "D) a gordura absorver luz solar diretamente no tecido adiposo subcutâneo.",
            "E) os carboidratos gerarem monóxido de nitrogênio inflamável durante a respiração."
        ],
        "gabarito": "A",
        "explicacao": "Nos carboidratos ($-\text{CHOH}-$, com $\text{NOX} \approx 0$), o carbono já se encontra parcialmente oxidado por átomos de oxigênio. Nos ácidos graxos ($-\text{CH}_2-\text{CH}_2-$, com $\text{NOX} \approx -2$), os carbonos encontram-se quase totalmente reduzidos, transferindo muito mais elétrons para o $\text{O}_2$ até atingir o estado de oxidação máximo no $\text{CO}_2$ ($\text{NOX} = +4$)."
    },
    {
        "id": "q34",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT104",
        "enunciado": "As vitaminas lipossolúveis (A, D, E e K) compartilham a solubilidade apolar dos lipídios e derivam quimicamente da condensação de unidades repetitivas de:",
        "alternativas": [
            "A) isopreno (2-metilbuta-1,3-dieno), pertencendo à classe dos terpenos e isoprenoides.",
            "B) glicina unida por ligações peptídicas resistentes a proteases estomacais.",
            "C) ácido acético anidro polimerizado sob catálise ácida no retículo celular.",
            "D) fosfato inorgânico quelando íons ferro divalentes no citoplasma.",
            "E) nucleotídeos de uracila com ausência total de carbonos aromáticos."
        ],
        "gabarito": "A",
        "explicacao": "As vitaminas lipossolúveis (A, D, E e K) são estruturalmente sintetizadas pela via do mevalonato/isoprenoide, sendo formadas pela oligomerização e modificação de unidades monoméricas de isopreno ($\text{C}_5\text{H}_8$), o que confere a sua pronunciada apolaridade e retenção em tecidos lipídicos."
    },
    {
        "id": "q35",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT105",
        "enunciado": "A ação desinfetante e virucida de soluções de sabão comum e detergente frente a vírus envelopados (como o vírus da gripe influenza e o coronavírus SARS-CoV-2) baseia-se fundamentalmente na:",
        "alternativas": [
            "A) dissolução e desestruturação da bicamada lipídica do envelope viral pelas moléculas anfifílicas de surfactante, inativando e desintegrando a partícula viral.",
            "B) hidrogenação catalítica imediata do material genético viral tornando-o sólido.",
            "C) redução do oxigênio atmosférico a ozônio purificador gerado pela espuma.",
            "D) coagulação mecânica por aquecimento espontâneo da água a cem graus Celsius.",
            "E) produção de toxinas alcalinas que digerem o vidro das superfícies lavadas."
        ],
        "gabarito": "A",
        "explicacao": "Vírus envelopados possuem uma membrana externa constituída por uma bicamada lipídica derivada da célula hospedeira, onde se alojam as espículas proteicas de invasão. As caudas hidrofóbicas dos tensoativos inserem-se na membrana lipídica do vírus, solubilizando-a em micelas mistas e desestruturando irreversivelmente a partícula."
    },
    {
        "id": "q36",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT202",
        "enunciado": "A reação de hidrólise ácida de um triacilglicerol na presença de ácido clorídrico aquoso e calor difere da saponificação alcalina pelo fato de:",
        "alternativas": [
            "A) ser um processo em equilíbrio dinâmico reversível que gera ácidos graxos livres neutros e glicerol, ao passo que a saponificação alcalina é irreversível por desprotonação do ácido.",
            "B) queimar todo o glicerol em vapor de metano tóxico sem consumir água.",
            "C) produzir exclusivamente sabões sólidos insolúveis em solventes orgânicos.",
            "D) não requerer aquecimento por ser infinitamente exotérmica a frio.",
            "E) transformar o glicerol em um polímero de silicone inerte de alta rigidez."
        ],
        "gabarito": "A",
        "explicacao": "A hidrólise ácida é o reverso direto da esterificação de Fischer e atinge um equilíbrio reversível gerando ácidos graxos protonados e glicerol. Na hidrólise alcalina, a base consome imediatamente o ácido graxo recém-formado ($\text{R-COOH} + \text{OH}^- \to \text{R-COO}^- + \text{H}_2\text{O}$); a ressonância do carboxilato e sua carga negativa impedem o ataque reverso pelo glicerol, tornando a saponificação irreversível."
    },
    {
        "id": "q37",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT104",
        "enunciado": "O tecido adiposo marrom (ou castanho), presente em recém-nascidos e animais que hibernam, destaca-se por sua capacidade de gerar calor sem calafrios através da queima rápida de lipídios. O mecanismo biofísico-químico responsável por essa termogênese especializada envolve:",
        "alternativas": [
            "A) a proteína desacopladora termogenina (UCP-1), que dissipa o gradiente eletroquímico de prótons na membrana mitocondrial interna gerando calor em vez de ATP.",
            "B) a combustão direta e explosiva de gotas de óleo na luz do retículo endoplasmático.",
            "C) a síntese contínua de glicogênio hepático que cristaliza nas artérias coronárias.",
            "D) a quelação irreversível de íons potássio pela mielina do sistema nervoso central.",
            "E) o bloqueio absoluto de qualquer fluxo de elétrons nos citocromos celulares."
        ],
        "gabarito": "A",
        "explicacao": "As mitocôndrias do tecido adiposo marrom possuem termogenina ($\text{UCP-1}$), uma proteína transmembrana que atua como canal de prótons. Em vez de os prótons ($\text{H}^+$) impulsionarem a $\text{ATP}$ sintase para gerar $\text{ATP}$, eles reentram na matriz pela $\text{UCP-1}$, dissipando a energia livre de Gibbs da oxidação dos ácidos graxos puramente como energia térmica (calor)."
    },
    {
        "id": "q38",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT105",
        "enunciado": "O fenômeno da quebra de emulsões aquosas de gordura pelo cloreto de sódio (salting-out), amplamente utilizado na separação do sabão industrial durante o cozimento, fundamenta-se no princípio de que:",
        "alternativas": [
            "A) a adição massiva de íons Na+ e Cl- compete pelas moléculas de água de solvatação, diminuindo a hidratação das cabeças iônicas do sabão e forçando sua precipitação na superfície.",
            "B) o cloreto de sódio atua como um ácido mineral forte que degrada o carboxilato em cloro gasoso.",
            "C) os íons cloreto atacam a cadeia carbônica alifática promovendo sua quebra em hidrocarbonetos voláteis.",
            "D) a densidade da água diminui tanto que o sabão cai como precipitado no fundo do reator.",
            "E) ocorre uma reação de transesterificação que converte o sabão de volta em óleo mineral."
        ],
        "gabarito": "A",
        "explicacao": "O efeito *salting-out* decorre do aumento drástico da força iônica do meio aquoso pela adição de $\text{NaCl}$ concentrado. As moléculas de água são fortemente atraídas pelos pequenos e densos íons inorgânicos ($\text{Na}^+$ e $\text{Cl}^-$), reduzindo a disponibilidade de água livre para hidratar as cabeças de carboxilato do sabão, o que força a coalescência e a flotação da massa de sabão insolúvel."
    },
    {
        "id": "q39",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT104",
        "enunciado": "A fluidez da membrana plasmática eucariótica é dinamicamente regulada pelo teor de colesterol presente na bicamada. O papel biofísico de amortecedor bidirecional exercido pelo colesterol consiste em:",
        "alternativas": [
            "A) em temperaturas elevadas, limitar a movimentação caótica das cadeias fosfolipídicas reduzindo a fluidez excessiva; e em baixas temperaturas, impedir o empacotamento cristalino rígido das caudas, prevenindo o congelamento da membrana.",
            "B) agir como um catalisador permanente de oxidação que degrada as proteínas de transporte.",
            "C) transformar a bicamada em uma camada de vidro mineral rígido isenta de mobilidade.",
            "D) dissolver os poros de aquaporina impedindo a passagem de moléculas de água.",
            "E) forçar todas as caudas de ácidos graxos a adotarem a configuração trans artificial."
        ],
        "gabarito": "A",
        "explicacao": "O colesterol atua como um 'tampão de fluidez' bidirecional: seu núcleo rígido de quatro anéis esteroides intercala-se entre as caudas dos fosfolipídios, restringindo a mobilidade das cadeias em altas temperaturas (evita desagregação da membrana); em baixas temperaturas, impede que as caudas se empacotem perfeitamente em retículo cristalino sólido (evita gelificação)."
    },
    {
        "id": "q40",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT307",
        "enunciado": "O descarte indevido de óleo de cozinha usado na rede de esgoto doméstico gera severos danos à infraestrutura urbana e aos ecossistemas aquáticos. Entre os impactos físico-químicos diretos desse descarte incorreto, destaca-se:",
        "alternativas": [
            "A) a reação dos ácidos graxos com resíduos alcalinos e íons de cálcio das tubulações formando blocos sólidos insolúveis de gordura e sabão ('fatbergs') que obstruem canalizações, além de criar uma película superficial nos rios que impede a oxigenação da água.",
            "B) a síntese de urânio enriquecido no leito dos rios poluídos pela matéria orgânica.",
            "C) o resfriamento imediato de toda a bacia hidrográfica abaixo de vinte graus negativos.",
            "D) a dissolução completa das paredes de concreto dos edifícios por ação corrosiva.",
            "E) a transformação instantânea de todos os peixes em organismos terrestres sem guelras."
        ],
        "gabarito": "A",
        "explicacao": "O óleo de cozinha lançado na rede coagula e sofre saponificação parcial com sais de cálcio presentes no esgoto, formando gigantescos blocos insolúveis de gordura endurecida (*fatbergs*) que entopem as galerias. Ao atingir rios e lagos, por ser menos denso que a água, forma uma película oleosa contínua na interface ar-água que impede a troca gasosa, asfixiando a biota aquática."
    },

    # ==========================================
    # NÍVEL DIFÍCIL (q41 a q60) - COM SCAFFOLDING
    # ==========================================
    {
        "id": "q41",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT202",
        "enunciado": "A estequiometria rigorosa da saponificação de uma amostra de trioleína pura (trioleato de glicerila, $\text{C}_{57}\text{H}_{104}\text{O}_6$, massa molar aproximada de $885,4\\text{ g/mol}$) com hidróxido de sódio comercial em excesso determina a massa teórica de sabão (oleato de sódio, massa molar aproximada de $304,4\\text{ g/mol}$) obtida a partir de $88,54\\text{ g}$ do triglicerídeo. Considerando rendimento de 100%, a massa de sabão seco isolada será de:",
        "alternativas": [
            "A) 91,32 gramas.",
            "B) 30,44 gramas.",
            "C) 182,64 gramas.",
            "D) 265,62 gramas.",
            "E) 15,22 gramas."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Determinação da quantidade em mols de triglicerídeo: A amostra possui massa $m = 88,54\\text{ g}$. Com massa molar da trioleína de $885,4\\text{ g/mol}$, a quantidade em matéria é $n = 88,54 / 885,4 = 0,10\\text{ mol}$.\n- **Etapa 2:** Estequiometria e cálculo da massa de sabão: A reação de saponificação estabelece que $1\\text{ mol}$ de trioleína reage com $3\\text{ mols}$ de $\\text{NaOH}$ para produzir $1\\text{ mol}$ de glicerol e $3\\text{ mols}$ de oleato de sódio. Portanto, $0,10\\text{ mol}$ de trioleína produzirá $3 \\times 0,10 = 0,30\\text{ mol}$ de sabão. A massa de oleato de sódio obtida é $m = 0,30\\text{ mol} \\times 304,4\\text{ g/mol} = 91,32\\text{ g}$."
    },
    {
        "id": "q42",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT207",
        "enunciado": "Uma alíquota de 5,00 gramas de um óleo vegetal bruto foi submetida a teste iodométrico para determinação do índice de iodo. Na titulação do iodo excedente, constatou-se que o óleo consumiu exatamente 0,025 mol de iodo molecular ($\text{I}_2$, massa molar de $253,8\\text{ g/mol}$). Com base nesses dados analíticos precisos, o índice de iodo da amostra em teste é expresso pelo valor de:",
        "alternativas": [
            "A) 126,9 gramas de I2 por 100 gramas de óleo.",
            "B) 63,45 gramas de I2 por 100 gramas de óleo.",
            "C) 253,8 gramas de I2 por 100 gramas de óleo.",
            "D) 31,72 gramas de I2 por 100 gramas de óleo.",
            "E) 507,6 gramas de I2 por 100 gramas de óleo."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Cálculo da massa de iodo consumida pela alíquota: O consumo de $0,025\\text{ mol}$ de $\\text{I}_2$ corresponde a uma massa de $m = 0,025\\text{ mol} \\times 253,8\\text{ g/mol} = 6,345\\text{ g}$ de iodo consumido por $5,00\\text{ g}$ de óleo.\n- **Etapa 2:** Conversão para a base canônica do índice de iodo: Por definição, o índice de iodo é a massa em gramas de $\\text{I}_2$ consumida por $100\\text{ g}$ de óleo. Aplicando a proporção direta: $\\text{Índice de Iodo} = (6,345\\text{ g} / 5,00\\text{ g}) \\times 100\\text{ g} = 126,9\\text{ g de } \\text{I}_2 / 100\\text{ g de óleo}$."
    },
    {
        "id": "q43",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT202",
        "enunciado": "A determinação do índice de saponificação de uma amostra de gordura vegetal pura indicou o valor de 195 mg de KOH/g de gordura. Sabendo que a massa molar do KOH é de aproximadamente 56,1 g/mol e que cada molécula de triglicerídeo consome rigorosamente três moléculas de base, a massa molar média estimada para os triacilgliceróis dessa amostra é de:",
        "alternativas": [
            "A) 863,1 gramas por mol.",
            "B) 287,7 gramas por mol.",
            "C) 575,4 gramas por mol.",
            "D) 1.150,8 gramas por mol.",
            "E) 431,5 gramas por mol."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Relação molar entre KOH e triglicerídeo: Sendo $M_g$ a massa molar média do triglicerídeo em $\\text{g/mol}$, $1\\text{ mol}$ de gordura consome $3\\text{ mols}$ de $\\text{KOH}$, o que equivale a $3 \\times 56,1\\text{ g} = 168,3\\text{ g} = 168.300\\text{ mg}$ de $\\text{KOH}$.\n- **Etapa 2:** Cálculo da massa molar média da gordura: Pela definição do índice de saponificação ($IS$): $IS = 168.300 / M_g$. Substituindo $IS = 195$: $M_g = 168.300 / 195 \\approx 863,08\\text{ g/mol}$."
    },
    {
        "id": "q44",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT105",
        "enunciado": "A termodinâmica da micelização espontânea de surfactantes anfifílicos em meio aquoso diluído na temperatura ambiente é governada pelo Efeito Hidrofóbico. A análise da energia livre de Gibbs ($\Delta G^\circ = \Delta H^\circ - T\Delta S^\circ$) revela que o motor termodinâmico predominante que impulsiona a agregação micelar reside em:",
        "alternativas": [
            "A) uma variação de entropia positiva marcante ($\Delta S^\circ > 0$) decorrente da desestruturação das gaiolas altamente ordenadas de moléculas de água (clatratos de solvatação) que envolviam as caudas apolares individuais.",
            "B) uma variação de entalpia extremamente exotérmica decorrente da quebra de ligações covalentes.",
            "C) uma variação de entropia fortemente negativa que força a organização dos solutos no centro.",
            "D) uma atração iônica puramente endotérmica entre ânions de mesma carga repelente.",
            "E) uma absorção maciça de calor latente provocada pela expansão gasosa das micelas."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** A termodinâmica do soluto hidrofóbico em água: Quando monômeros de surfactante encontram-se isolados em água, as moléculas de solvente vizinhas às caudas hidrocarbônicas apolares organizam-se em redes rígidas semelhantes a gelo chamadas gaiolas de clatrato, resultando em uma penalidade entrópica muito desfavorável ($\Delta S_{\\text{água}} < 0$).\n- **Etapa 2:** O ganho entrópico na micelização: Ao se agregarem no interior da micela, as caudas apolares excluem a água de sua interface, colapsando as gaiolas de clatrato e liberando centenas de moléculas de água para o estado livre e caótico do solvente ($\Delta S_{\\text{água}} \gg 0$). Esse enorme ganho de entropia supera a perda de entropia conformacional do surfactante, tornando o processo altamente favorável ($\Delta G^\circ < 0$) à temperatura ambiente."
    },
    {
        "id": "q45",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT207",
        "enunciado": "Na transesterificação de triacilgliceróis com metanol catalisada por base para a produção de biodiesel, o mecanismo de catálise básica homogênea opera através do ataque do íon metóxido ($\text{CH}_3\text{O}^-$) à carbonila do éster. A razão mecanicista fundamental pela qual a presença de umidade (água residual) no óleo de partida prejudica drasticamente o rendimento da reação reside no fato de:",
        "alternativas": [
            "A) a água hidrolisar o catalisador básico convertendo o metóxido ativo em íons hidróxido que promovem a saponificação irreversível dos ácidos graxos, consumindo catalisador e gerando sabões emulsificantes que impedem a separação das fases.",
            "B) a água oxidar o metanol transformando-o instantaneamente em monóxido de carbono tóxico.",
            "C) a água quebrar todas as ligações simples de carbono-carbono das cadeias alifáticas.",
            "D) os prótons da água congelarem o glicerol impedindo a precipitação da fase pesada.",
            "E) ocorrer a polimerização violenta do biodiesel em plásticos rígidos insolúveis."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Desativação do catalisador metóxido: A água reage com o íon metóxido em equilíbrio ácido-base: $\text{CH}_3\text{O}^- + \text{H}_2\text{O} \rightleftharpoons \text{CH}_3\text{OH} + \text{OH}^-$, regenerando o metanol e gerando o íon hidróxido ($\text{OH}^-$).\n- **Etapa 2:** Saponificação competitiva e emulsificação: O íon hidróxido ataca a carbonila dos triglicerídeos e do biodiesel, promovendo hidrólise com formação de sais de ácidos graxos (sabões). O sabão formado atua como tensoativo emulsificante, impedindo a decantação e a separação bifásica entre a fase leve (biodiesel) e a fase pesada (glicerol), resultando em perdas catastróficas de rendimento e purificação."
    },
    {
        "id": "q46",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT104",
        "enunciado": "A biossíntese do colesterol no retículo endoplasmático hepático é finamente controlada por uma etapa limitante determinante da velocidade celular, catalisada pela enzima HMG-CoA redutase. O mecanismo de ação farmacológico das estatinas (como a atorvastatina e a sinvastatina) baseia-se em:",
        "alternativas": [
            "A) atuar como inibidores competitivos reversíveis do sítio ativo da HMG-CoA redutase devido à semelhança estrutural com o intermediário mevalonato, reduzindo a síntese endógena de colesterol e estimulando a superexpressão de receptores hepáticos de LDL.",
            "B) dissolver quimicamente as moléculas de colesterol na circulação por quelação iônica.",
            "C) oxidar os sais biliares impedindo qualquer digestão de gorduras na luz duodenal.",
            "D) ligar-se covalentemente ao DNA dos hepatócitos suprimindo a transcrição de RNA ribossômico.",
            "E) forçar o coração a converter todas as lipoproteínas em gás carbônico alveolar."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Inibição enzimática competitiva: As estatinas possuem um grupo funcional análogo ao ácido mevalônico (ou à sua lactona) que se acopla com altíssima afinidade ao sítio ativo da enzima 3-hidroxi-3-metilglutaril-CoA redutase ($\text{HMG-CoA}$ redutase), bloqueando a formação de mevalonato, o precursor imediato do esqualeno e colesterol.\n- **Etapa 2:** Up-regulation dos receptores de LDL: Com a redução drástica do colesterol intracelular no hepatócito, fatores de transcrição ($\text{SREBP-2}$) migram para o núcleo e induzem o aumento expressivo de receptores de $\text{LDL}$ na membrana celular, promovendo a captação maciça de $\text{LDL}$ da circulação sanguínea e derrubando os níveis séricos aterogênicos."
    },
    {
        "id": "q47",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT104",
        "enunciado": "A conversão do esqualeno (um triterpeno linear de trinta átomos de carbono) em lanosterol no retículo endoplasmático representa uma das reações em cascata mais espetaculares da química orgânica biológica. Essa transformação estereosseletiva envolve:",
        "alternativas": [
            "A) a epoxidação enantiosseletiva do esqualeno seguida por uma ciclização carbocatiônica concertada em cascata que fecha simultaneamente quatro anéis esteroides e realiza rearranjos concertados de hidretos e metilas.",
            "B) a hidrogenação radicalar homolítica promovida por fótons ultravioleta de baixa energia.",
            "C) a saponificação do trieno alifático por hidróxido de magnésio concentrado a quente.",
            "D) a clivagem do polímero em fragmentos de etileno gasoso expirados na respiração.",
            "E) a substituição nucleofílica de todas as duplas ligações por grupos carboxilato iônicos."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Oxigenação e abertura do epóxido: A esqualeno mono-oxigenase converte o esqualeno em óxido de (3S)-2,3-esqualeno. A protonação desse epóxido ativa o anel oxirano para sofrer ataque nucleofílico intramolecular pelas ligações pi do polieno.\n- **Etapa 2:** Ciclização em cascata e rearranjos estereoquímicos: A enzima oxidoesqualeno-lanosterol ciclase posiciona a molécula em conformação cadeira-barco-cadeira-barco. O fluxo concertado de elétrons fecha os quatro anéis esteroides (A, B, C e D) gerando um carbocátion intermediário protosterila, que sofre imediatamente duas migrações $1,2$ de hidreto e duas migrações $1,2$ de metila, seguidas da eliminação de próton para consolidar o lanosterol com sete centros quirais perfeitos."
    },
    {
        "id": "q48",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT104",
        "enunciado": "A fosfatidilserina é um aminofosfolipídio que em células normais saudáveis encontra-se estritamente restrito ao folheto interno da membrana plasmática voltado para o citosol. A perda dessa assimetria lipídica, com a exposição externa da fosfatidilserina na superfície celular, constitui um sinal biofísico universal que desencadeia:",
        "alternativas": [
            "A) o reconhecimento e fagocitose da célula em apoptose por macrófagos do sistema imune ('sinal coma-me').",
            "B) a imediata divisão meiótica de células somáticas adultas diferenciadas.",
            "C) a precipitação de fosfato de cálcio que transforma a membrana em esmalte dentário rígido.",
            "D) a absorção de nitrogênio gasoso atmosférico para fixação celular direta.",
            "E) a secreção maciça de sacarose pelos poros da membrana endotelial."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Manutenção ativa da assimetria de membrana: A enzima flipase dependente de $\text{ATP}$ bombeia ativamente a fosfatidilserina para o folheto interno da bicamada em condições fisiológicas basais.\n- **Etapa 2:** Apoptose e sinal fagocítico: Quando a célula entra em morte programada (apoptose), a enzima escramblase é ativada por influxo de $\text{Ca}^{2+}$ e embaralha os fosfolipídios em ambos os folhetos. A exposição da fosfatidilserina aniônica no folheto externo atua como ligante específico ('sinal coma-me') para receptores de macrófagos, viabilizando a fagocitose limpa do corpo apoptótico sem inflamação tecidual."
    },
    {
        "id": "q49",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT105",
        "enunciado": "Na formulação de tensoativos industriais, o parâmetro denominado Balanço Hidrófilo-Lipófilo (HLB de Griffin) classifica a afinidade relativa de surfactantes em uma escala empírica de 1 a 20. Surfactantes com valores muito baixos de HLB (entre 3 e 6) e surfactantes com valores elevados de HLB (entre 8 e 16) são empregados, respectivamente, para formular:",
        "alternativas": [
            "A) emulsões do tipo água em óleo (A/O, como cremes graxos e pomadas) e emulsões do tipo óleo em água (O/A, como loções umectantes e detergentes desengordurantes).",
            "B) soluções gasosas voláteis e sólidos cristalinos inorgânicos de quartzo puro.",
            "C) solventes orgânicos anidros e ácidos minerais fumegantes concentrados.",
            "D) combustíveis de alta octanagem e lubrificantes de grafite condutor.",
            "E) tampões salinos com pH fixado estritamente em zero ou quatorze."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Significado físico do valor de HLB: Valores baixos de HLB ($< 7$) caracterizam tensoativos predominantemente lipofílicos (com caudas hidrocarbônicas dominantes e fraca afinidade por água); valores altos de HLB ($> 7$) indicam surfactantes hidrofílicos.\n- **Etapa 2:** Regra de Bancroft e tipo de emulsão: A fase contínua da emulsão é aquela na qual o surfactante é preferencialmente solúvel. Assim, surfactantes com HLB de $3$ a $6$ estabilizam emulsões onde o óleo é a fase externa contínua (água-em-óleo, A/O); surfactantes com HLB de $8$ a $16$ dissolvem-se na água e estabilizam gotículas de óleo dispersas em água contínua (óleo-em-água, O/A)."
    },
    {
        "id": "q50",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT104",
        "enunciado": "A ozonólise redutiva controlada seguida de tratamento com pó de zinco em meio aquoso de um ácido graxo monoinsaturado isolado de sementes vegetais forneceu como únicos produtos de clivagem o ácido 9-oxononanoico e o nonanal. Esses resultados estruturais provam sem ambiguidade que o ácido graxo analisado era o:",
        "alternativas": [
            "A) ácido oleico (ácido cis-octadec-9-enoico), cuja dupla ligação carbono-carbono situa-se exatamente entre os carbonos 9 e 10.",
            "B) ácido esteárico totalmente saturado de dezoito átomos de carbono.",
            "C) ácido linoleico com duas insaturações conjugadas nos carbonos 9 e 12.",
            "D) ácido palmítico saturado de dezesseis carbonos e ponto de fusão elevado.",
            "E) ácido butírico volátil responsável pelo odor característico de manteiga rançosa."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Identificação dos fragmentos de clivagem da ozonólise redutiva: A ozonólise redutiva com $\text{Zn}/\text{H}_2\text{O}$ cliva as ligações duplas $\text{C}=\text{C}$ convertendo cada carbono insaturado em um grupo carbonila aldeídico ($-\text{CHO}$).\n- **Etapa 2:** Reconstrução da cadeia carbônica: O ácido 9-oxononanoico possui $9$ carbonos com um grupo carboxila em $\text{C}-1$ e um aldeído em $\text{C}-9$: $\text{HOOC}-(\text{CH}_2)_7-\text{CHO}$. O nonanal é um aldeído linear saturado de $9$ carbonos: $\text{OHC}-(\text{CH}_2)_7-\text{CH}_3$. Unindo os dois carbonos carbonílicos em uma dupla ligação, obtém-se $\text{HOOC}-(\text{CH}_2)_7-\text{CH}=\text{CH}-(\text{CH}_2)_7-\text{CH}_3$, que corresponde à molécula de $18$ carbonos com insaturação na posição 9: o ácido oleico."
    },
    {
        "id": "q51",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT207",
        "enunciado": "O craqueamento termocatalítico (pirólise) de triacilgliceróis de óleos vegetais na presença de catalisadores ácidos (como zeólitas HZSM-5) opera como uma rota alternativa promissora para a síntese de hidrocarbonetos semelhantes ao querosene de aviação e diesel verde (HVO). A rota primária de desoxigenação dos ésteres graxos nessa reação ocorre via:",
        "alternativas": [
            "A) descarboxilação (com liberação de dióxido de carbono) e descarbonilação (com liberação de monóxido de carbono e água), convertendo os ácidos graxos em parafinas e olefinas sem presença de oxigênio.",
            "B) condensação com sulfato de amônio gerando polímeros vulcanizados aromáticos.",
            "C) fotólise com clivagem homolítica de núcleos atômicos de carbono.",
            "D) fixação de nitrogênio atmosférico para formar cianetos orgânicos inflamáveis.",
            "E) conversão seletiva de toda a matéria graxa em sacarose cristalina aquosa."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Clivagem térmica inicial dos triésteres: No reator catalítico a alta temperatura ($400-500^\circ\text{C}$), as ligações éster sofrem eliminação térmica, liberando ácidos graxos livres e acroleína gasosa (proveniente do glicerol desidratado).\n- **Etapa 2:** Desoxigenação catalítica sobre os sítios ácidos da zeólita: Os ácidos graxos sofrem descarboxilação ($\text{R-COOH} \to \text{R-H} + \text{CO}_2$) e descarbonilação ($\text{R-COOH} \to \text{alceno} + \text{CO} + \text{H}_2\text{O}$), seguidas de craqueamento carbocatiônico e isomerização, gerando hidrocarbonetos alifáticos e aromáticos idênticos aos da fração fóssil de petróleo."
    },
    {
        "id": "q52",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT104",
        "enunciado": "A fosfatidilcolina (lecitina) contém em sua molécula um grupo colina esterificado ao fosfato. Em pH neutro fisiológico (7,4), a molécula comporta-se eletricamente como um zwitteríon neutro com separação interna de cargas. As espécies químicas carregadas responsáveis por esse comportamento zwitteriônico são:",
        "alternativas": [
            "A) o ânion fosfodiéster carregado negativamente e o cátion amônio quaternário da colina com carga positiva permanente.",
            "B) o íon sódio quelado no glicerol e um grupo carboxilato protonado.",
            "C) duas cargas positivas nos átomos de carbono vizinhos da dupla ligação.",
            "D) um radical livre desemparelhado na extremidade da cadeia insaturada.",
            "E) um ânion sulfeto ligado ionicamente a um cátion cálcio livre."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Carga da cabeça de colina: A colina possui um átomo de nitrogênio tetrassubstituído com três metilas ($-\text{N}^+(\text{CH}_3)_3$), formando um cátion de amônio quaternário com carga positiva permanente ($+1$), independente do pH do meio aquoso.\n- **Etapa 2:** Carga do grupo fosfodiéster: O fosfato forma um diéster unindo o glicerol à colina. Por ser derivado de um ácido forte ($\text{pK}_a \approx 1,5$), o oxigênio não esterificado encontra-se totalmente desprotonado em pH fisiológico ($\text{O}^-$, carga $-1$). O somatório das cargas é zero, conferindo à lecitina natureza dipolar zwitteriônica estéril em carga líquida."
    },
    {
        "id": "q53",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT105",
        "enunciado": "A dureza temporária da água é causada pela presença de bicarbonato de cálcio solúvel, $[\text{Ca}(\text{HCO}_3)_2]$, enquanto a dureza permanente decorre de sulfato ou cloreto de cálcio. Uma diferença prática crucial entre esses dois tipos de água dura reside no fato de que:",
        "alternativas": [
            "A) a dureza temporária pode ser eliminada simplesmente por fervura da água, que decompõe o bicarbonato precipitando carbonato de cálcio insolúvel, enquanto a dureza permanente exige precipitação química com carbonato de sódio ou resinas de troca iônica.",
            "B) a dureza permanente é eliminada por filtração simples em papel de filtro comum a frio.",
            "C) a água temporária não consome nenhuma quantidade de sabão tradicional.",
            "D) a água com dureza permanente evapora a temperaturas inferiores a dez graus Celsius.",
            "E) a dureza permanente não reage com sulfonatos de detergentes sintéticos."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Decomposição térmica da dureza temporária: A ebulição da água provoca a reação de termólise dos íons bicarbonato: $\\text{Ca}^{2+} + 2\\,\\text{HCO}_3^- \\to \\text{CaCO}_{3(s)} \\downarrow + \\text{CO}_{2(g)} \\uparrow + \\text{H}_2\\text{O}$. O $\\text{CaCO}_3$ precipita como crosta calcária e os cátions $\\text{Ca}^{2+}$ são removidos da fase líquida, abrandando a água.\n- **Etapa 2:** Comportamento da dureza permanente: No caso de $\\text{CaSO}_4$ e $\\text{CaCl}_2$, a fervura não altera a solubilidade dos ânions sulfato e cloreto. A remoção dos cátions $\\text{Ca}^{2+}$ e $\\text{Mg}^{2+}$ exige abrandamento químico com barrilha ($\\text{Na}_2\\text{CO}_3$) para precipitar $\\text{CaCO}_3$, ou passagem por resinas de troca catiônica (zeólitas) que trocam $\\text{Ca}^{2+}$ por $\\text{Na}^+$."
    },
    {
        "id": "q54",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT104",
        "enunciado": "A síntese laboratorial de sabão a partir da gordura do coco (rica em ácido láurico, $\text{C}_{12}\text{H}_{24}\text{O}_2$) gera sabões dotados de excelente solubilidade e grande capacidade de espumar mesmo em água fria e levemente salobra. Essa particularidade deve-se ao fato de:",
        "alternativas": [
            "A) a cadeia de doze átomos de carbono ser mais curta que as usuais de dezoito carbonos, o que eleva a solubilidade da molécula em água e reduz a concentração micelar crítica (CMC), facilitando a formação rápida de espuma.",
            "B) o ácido láurico conter átomos de enxofre em todas as suas ligações químicas.",
            "C) a gordura de coco não possuir nenhuma ligação éster em sua molécula.",
            "D) o laurato de sódio reagir com o oxigênio atmosférico liberando gás hélio puro.",
            "E) as moléculas formarem cristais metálicos indestrutíveis à temperatura corporal."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Relação comprimento da cadeia e solubilidade: Os sabões de ácido esteárico ($\text{C}_{18}$) possuem caudas muito longas e apolares, o que reduz sua solubilidade em água fria e exige temperaturas mais altas para dissolver. O ácido láurico ($\text{C}_{12}$) tem comprimento de cadeia ótimo: suficientemente longo para interagir com a gordura, mas suficientemente curto para manter boa hidratação aquosa.\n- **Etapa 2:** Efeito sobre a espuma e tolerância iônica: A maior mobilidade do laurato de sódio e seu equilíbrio de adsorção acelerado na interface ar-água viabilizam rápida estabilização mecânica de bolhas de ar (espuma densa) e maior tolerância à presença de íons salinos comuns em água fria ou do mar."
    },
    {
        "id": "q55",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT202",
        "enunciado": "A hidrólise enzimática de triacilgliceróis na luz intestinal de vertebrados é catalisada pela lipase pancreática associada à colipase. O mecanismo catalítico regiosseletivo dessa enzima atua preferencialmente:",
        "alternativas": [
            "A) clivando seletivamente as duas ligações éster dos carbonos primários externos 1 e 3 do glicerol, gerando como produtos finais absorvíveis dois ácidos graxos livres e um 2-monoacilglicerol.",
            "B) quebrando exclusivamente a ligação éster do carbono central 2 gerando 1,3-diacilglicerol.",
            "C) oxidando o glicerol a dióxido de carbono sem liberar ácidos graxos livres.",
            "D) transformando todos os lipídios em polímeros de amido hidrossolúveis.",
            "E) catalisando a fusão das cadeias graxas em anéis de benzeno insolúveis."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Reconhecimento interfacial e ancoragem: A lipase pancreática requer a presença de sais biliares que emulsificam as gotas de gordura e de colipase que ancora a lipase na interface óleo-água.\n- **Etapa 2:** Regiosseletividade catalítica $1,3$: O sítio ativo da lipase exibe estrita especificidade posicional, hidrolisando os ésteres primários das posições $\text{sn}-1$ e $\text{sn}-3$ do triacilglicerol. A ligação do carbono secundário $\text{sn}-2$ resiste à clivagem imediata. Os produtos finais que atravessam as micelas mistas biliares para serem captados pelos enterócitos são dois ácidos graxos livres e um $2$-monoacilglicerol."
    },
    {
        "id": "q56",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT104",
        "enunciado": "Lipossomos são vesículas esféricas artificiais constituídas por uma ou mais bicamadas concêntricas de fosfolipídios que encerram um compartimento aquoso interno. Sua utilização pioneira como veículos carreadores de fármacos (nanomedicina) deve-se à sua capacidade singular de:",
        "alternativas": [
            "A) transportar simultaneamente fármacos hidrofílicos aprisionados no núcleo aquoso interno e fármacos lipofílicos apolares solubilizados no interior hidrofóbico da bicamada lipídica, além de fundir-se com membranas celulares biológicas.",
            "B) degradar os tumores exclusivamente por explosão mecânica induzida por calor latente.",
            "C) substituir a circulação sistêmica de sangue pelo plasma dos lipossomos.",
            "D) emitir radiação gama esterilizante nos tecidos infectados.",
            "E) transformar os vírus patogênicos em carboidratos alimentares absorvíveis."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Estrutura compartimentalizada do lipossomo: A auto-associação de fosfolipídios em vesículas fechadas gera uma fase aquosa interna isolada da fase aquosa externa pela bicamada de hidrocarbonetos.\n- **Etapa 2:** Versatilidade carreadora farmacológica: Fármacos polares hidrossolúveis (como doxorrubicina hidrossolúvel) ficam confinados no compartimento aquoso central, protegidos da degradação plasmática. Fármacos hidrofóbicos (como paclitaxel) alojam-se nas caudas apolares da bicamada. Modificações na superfície com polietilenoglicol (lipossomos peguilados furtivos) impedem a fagocitose pelo sistema retículo-endotelial, aumentando a meia-vida circulatória."
    },
    {
        "id": "q57",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT105",
        "enunciado": "A medição da tensão superficial de uma série de soluções aquosas de laurilsulfato de sódio (SDS) em concentrações progressivas revelou uma queda linear acentuada da tensão de 72,8 mN/m para 38,0 mN/m, seguida por uma estabilização quase horizontal a partir de 8,2 mmol/L. Com base na equação de adsorção de Gibbs ($\Gamma = -\frac{1}{2,303RT}\frac{d\gamma}{d\log C}$), o valor de concentração de 8,2 mmol/L indica:",
        "alternativas": [
            "A) a Concentração Micelar Crítica (CMC) do SDS na água sob as condições de teste, ponto no qual a interface ar-água fica saturada por monômeros e inicia-se a formação de micelas.",
            "B) a concentração na qual todas as moléculas de água sofrem eletrólise espontânea.",
            "C) o ponto de saturação máxima onde o soluto precipita como cloreto de sódio puro.",
            "D) a conversão de todo o tensoativo em hidrocarbonetos gasosos voláteis.",
            "E) a temperatura de congelamento do laurilsulfato de sódio anidro."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Adsorção interfacial descrita por Gibbs: Enquanto a concentração do surfactante for menor que a CMC ($C < \text{CMC}$), cada incremento na concentração promove acúmulo de monômeros na interface ar-água, quebrando as ligações de hidrogênio da superfície da água e reduzindo a tensão superficial ($d\gamma/d\log C < 0$).\n- **Etapa 2:** Saturação e formação micelar (CMC): Ao atingir a concentração de $8,2\\text{ mmol/L}$, a superfície líquida atinge sua capacidade máxima de empacotamento interfacial ($\Gamma_{\\text{máx}}$). Monômeros adicionais não conseguem mais se alojar na superfície e passam a agregar-se em micelas no seio da solução, tornando a tensão superficial rigorosamente constante a partir desse limiar."
    },
    {
        "id": "q58",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT104",
        "enunciado": "No mecanismo molecular da contração e relaxamento das vias aéreas na asma brônquica, os leucotrienos cisteínicos ($\text{LTC}_4, \text{LTD}_4, \text{LTE}_4$) são mediadores lipídicos sintetizados pela via da 5-lipoxigenase a partir do ácido araquidônico. Os fármacos antiasmáticos como o montelucaste atuam clinicamente por meio:",
        "alternativas": [
            "A) do bloqueio seletivo e antagonismo competitivo dos receptores CysLT1 de leucotrienos na musculatura lisa brônquica, prevenindo a broncoconstrição severa e o edema das vias aéreas.",
            "B) da queima oxidativa de todo o ácido graxo corporal por calor latente mitocondrial.",
            "C) da estimulação maciça da secreção de muco viscoso pelos alvéolos pulmonares.",
            "D) da transformação dos leucotrienos em vitamina D insolúvel que calcifica os pulmões.",
            "E) da inibição irreversível da transcrição de todos os genes de hemoglobina."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** A via da 5-lipoxigenase e leucotrienos cisteínicos: A enzima 5-lipoxigenase oxigena o ácido araquidônico gerando o leucotrieno $\text{A}_4$ ($\text{LTA}_4$), que é conjugado à glutationa para formar os leucotrienos cisteínicos, mediadores com potência dezenas de vezes superior à histamina na indução de broncoconstrição e hipersecreção de muco.\n- **Etapa 2:** Mecanismo farmacológico do montelucaste: O montelucaste é um antagonista seletivo do receptor $\text{CysLT}_1$. Ele se acopla competitivamente a esse receptor acoplado à proteína G nos miócitos brônquicos, impedindo que os leucotrienos exerçam sua ação contrátil e inflamatória, promovendo broncodilatação clínica efetiva."
    },
    {
        "id": "q59",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT207",
        "enunciado": "O bio-óleo obtido pela pirólise rápida de biomassa residual vegetal contém alto teor de oxigênio (cerca de 40% em massa), o que confere acidez corrosiva, instabilidade térmica e baixo poder calorífico. O processo industrial de hidrotratamento catalítico (hidrodesoxigenação - HDO) utilizado para converter o bio-óleo em hidrocarbonetos combustíveis estáveis opera através da:",
        "alternativas": [
            "A) reação a alta pressão de hidrogênio (H2) e temperatura moderada sobre catalisadores sulfetados (como NiMo ou CoMo), removendo o oxigênio na forma de água e saturando ligações duplas.",
            "B) adição de sabão em pó para lavar as cinzas inorgânicas sem solvente.",
            "C) queima com excesso de oxigênio em fornos abertos ao ar livre.",
            "D) filtração mecânica em areia silicosa que adsorve os átomos de oxigênio livres.",
            "E) fermentação alcoólica anaeróbica de todos os ácidos graxos por leveduras."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Reações de hidrodesoxigenação (HDO): Sob atmosfera de $\text{H}_2$ ($50-150\\text{ bar}$) e temperaturas de $300-400^\circ\text{C}$, catalisadores bimetálicos de transição promovem a clivagem hidrogenolítica das ligações carbono-oxigênio ($\text{C}-\text{O}, \text{C}=\text{O}$).\n- **Etapa 2:** Eliminação de oxigênio e estabilização energética: O oxigênio é removido estequiometricamente na forma de água ($\text{H}_2\text{O}$), enquanto as olefinas e anéis aromáticos sofrem hidrogenação catalítica, convertendo a mistura oxigenada corrosiva em uma fração de hidrocarbonetos parafínicos e naftênicos neutros de alto poder calorífico comparável ao diesel fóssil."
    },
    {
        "id": "q60",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT307",
        "enunciado": "A biodegradação microbiana de alquilbenzenossulfonatos lineares (LAS) por bactérias heterotróficas em estações de tratamento de esgoto aeróbias envolve uma cascata enzimática sequencial. A primeira e indispensável etapa de ataque químico que viabiliza a quebra da cadeia alifática consiste na:",
        "alternativas": [
            "A) ômega-oxidação catalisada por mono-oxigenases citocromo P450, convertendo o carbono metílico terminal da cadeia alquílica em um grupo álcool e, em seguida, em ácido carboxílico, o qual entra na rota clássica da beta-oxidação.",
            "B) quebra imediata do anel benzênico por clivagem homolítica térmica sem oxigênio.",
            "C) eliminação do grupo sulfonato por ataque nucleofílico direto de gás flúor aquoso.",
            "D) conversão dos átomos de carbono em diamantes microscópicos insolúveis no lodo ativado.",
            "E) fusão de todas as moléculas de surfactante em placas condutoras de grafeno."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** A $\omega$-oxidação inicial do carbono terminal: Como o grupo sulfonato no anel benzênico é volumoso e polar, a bactéria inicia a degradação na extremidade oposta da cadeia alquílica. Enzimas mono-oxigenases dependentes de citocromo P450 oxidam o carbono $\omega$-metílico terminal ($-\text{CH}_3$) a álcool ($-\text{CH}_2\text{OH}$), aldeído ($-\text{CHO}$) e finalmente a ácido carboxílico ($-\text{COOH}$).\n- **Etapa 2:** $\beta$-oxidação sucessiva e dessulfonação aromática: O carboxilato gerado sofre ciclos sucessivos de $\beta$-oxidação no interior da célula bacteriana, encurtando a cadeia alquila de dois em dois carbonos na forma de acetil-CoA. Quando a cadeia remanescente atinge o nexo benzênico, dioxigenases promovem a dessulfonação e a clivagem oxidativa orto do anel aromático, mineralizando o poluente em $\text{CO}_2, \text{H}_2\text{O}$ e $\text{SO}_4^{2-}$."
    }
]

def validar_questoes(lista):
    print("Iniciando pré-validação pedagógica e sistêmica...")
    if len(lista) != 60:
        raise ValueError(f"Total de questões incorreto: {len(lista)} (exigido: 60)")

    n_basico = sum(1 for q in lista if q["dificuldade"] == "basico")
    n_inter = sum(1 for q in lista if q["dificuldade"] == "intermediario")
    n_dificil = sum(1 for q in lista if q["dificuldade"] == "dificil")

    if n_basico != 20 or n_inter != 20 or n_dificil != 20:
        raise ValueError(f"Distribuição incorreta: Básico={n_basico}, Inter={n_inter}, Difícil={n_dificil}")

    letras_validas = {"A", "B", "C", "D", "E"}
    for q in lista:
        if len(q["alternativas"]) != 5:
            raise ValueError(f"Questão {q['id']} não possui 5 alternativas.")
        if q["gabarito"] not in letras_validas:
            raise ValueError(f"Gabarito inválido na questão {q['id']}: {q['gabarito']}")
        if q["dificuldade"] == "dificil":
            if "- **Etapa 1:**" not in q["explicacao"] or "- **Etapa 2:**" not in q["explicacao"]:
                raise ValueError(f"Questão difícil {q['id']} sem scaffolding completo de 2 etapas.")

    enunciados = [q["enunciado"] for q in lista]
    max_sim = 0.0
    par_max = ("", "")
    for i in range(len(enunciados)):
        for j in range(i + 1, len(enunciados)):
            sim = SequenceMatcher(None, enunciados[i], enunciados[j]).ratio()
            if sim > max_sim:
                max_sim = sim
                par_max = (lista[i]["id"], lista[j]["id"])
    print(f"Similaridade máxima: {max_sim * 100:.2f}% entre {par_max[0]} e {par_max[1]}")
    if max_sim >= 0.60:
        raise ValueError(f"Similaridade excessiva entre {par_max[0]} e {par_max[1]}: {max_sim * 100:.2f}%")

    prefixos = [
        " ".join(re.findall(r"\w+", q["enunciado"].lower())[:3]) for q in lista
    ]
    contagem_pref = Counter(prefixos)
    mais_comum, count = contagem_pref.most_common(1)[0]
    print(f"Prefixo mais comum: '{mais_comum}' ({count} ocorrências)")
    if count > 6:
        raise ValueError(f"Prefixo '{mais_comum}' excede o limite máximo permitido de 6 ({count} ocorrências).")

    print("Pré-validação APROVADA com sucesso!")


def formatar_markdown(lista):
    md = []
    md.append("---")
    md.append('série: "3ª Série"')
    md.append('disciplina: "Química"')
    md.append('unidade_temática: "Bioquímica"')
    md.append('objeto_de_conhecimento: "Lipídios, Sabões, Detergentes e Tensoativos: Estrutura, Reações e Ação Limpadora"')
    md.append('ebook_fonte: "qui3-c17-obj1-gliceridios-ceridios-lipidios-complexos.md, qui3-c17-obj2-saponificacao-saboes-detergentes.md"')
    md.append("habilidades:")
    md.append('  - "EM13CNT104"')
    md.append('  - "EM13CNT105"')
    md.append('  - "EM13CNT202"')
    md.append('  - "EM13CNT207"')
    md.append('  - "EM13CNT307"')
    md.append("total_exercicios: 60")
    md.append('distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"')
    md.append('status_revisao: "pendente"')
    md.append("---")
    md.append("")
    md.append("# Exercícios: Lipídios, Sabões e Detergentes")
    md.append("")

    secoes = [
        ("Nível Básico", "basico"),
        ("Nível Intermediário", "intermediario"),
        ("Nível Difícil", "dificil"),
    ]

    idx_global = 1
    for titulo, nivel in secoes:
        md.append(f"## {titulo}")
        md.append("")
        sub_lista = [q for q in lista if q["dificuldade"] == nivel]
        for q in sub_lista:
            md.append(f"<!-- id: {q['id']} | tipo: multipla-escolha | habilidade: {q['habilidade']} | dificuldade: {q['dificuldade']} | objeto: lipidios-saboes-detergentes -->")
            md.append(f"### Questão {idx_global}")
            md.append(q["enunciado"])
            md.append("")
            for alt in q["alternativas"]:
                md.append(alt)
            md.append("")
            md.append(f"**Gabarito:** {q['gabarito']}")
            md.append("")
            md.append(f"**Explicação Detalhada:**")
            md.append(q["explicacao"])
            md.append("")
            idx_global += 1

    md.append("## Referências")
    md.append("")
    md.append("- ATKINS, Peter; JONES, Loretta. *Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente*. 7. ed. Porto Alegre: Bookman, 2018.")
    md.append("- BRUICE, Paula Yurkanis. *Química Orgânica*. 4. ed. São Paulo: Pearson Prentice Hall, 2006. v. 2.")
    md.append("- FELTRE, Ricardo. *Química: Química Orgânica*. 6. ed. São Paulo: Moderna, 2004. v. 3.")
    md.append("- NELSON, David L.; COX, Michael M. *Princípios de Bioquímica de Lehninger*. 7. ed. Porto Alegre: Artmed, 2019.")
    md.append("- SOLOMONS, T. W. Graham; FRYHLE, Craig B. *Química Orgânica*. 10. ed. Rio de Janeiro: LTC, 2012. v. 2.")
    md.append("")

    return "\n".join(md)


def main():
    validar_questoes(questoes)
    conteudo_md = formatar_markdown(questoes)

    caminho_draft = "temp_draft.md"
    caminho_final = "content/medio/3-serie/quimica/cap-17-lipidios-saboes-detergentes/ebooks/lipidios-saboes-detergentes-exercicios.md"

    with open(caminho_draft, "w", encoding="utf-8") as f:
        f.write(conteudo_md)
    print(f"Rascunho gravado em {caminho_draft}. Chamando validador_educamob.py...")

    cmd = [sys.executable, "validador_educamob.py", caminho_draft, caminho_final]
    print(f"Executando validador: {' '.join(cmd)}")
    res = subprocess.run(cmd, capture_output=True, text=True)

    print(res.stdout)
    if res.stderr:
        print("STDERR:", res.stderr)

    if res.returncode == 0:
        print(f"\nCapitulo 17 (3a Serie) homologado com sucesso em: {caminho_final}\n")
    else:
        print(f"\nFalha na validacao do Capitulo 17! Codigo de saida: {res.returncode}\n")
        sys.exit(res.returncode)


if __name__ == "__main__":
    main()

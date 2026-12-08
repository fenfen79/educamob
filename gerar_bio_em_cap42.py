# -*- coding: utf-8 -*-
"""
Gerador da Lista de Exercícios de Biologia - Ensino Médio
Capítulo 42: Genética II - Segunda Lei de Mendel e Variações da Dominância
60 Questões no Padrão-Ouro Educamob
"""

import sys
import os
import subprocess

questoes = [
    # -------------------------------------------------------------------------
    # NÍVEL BÁSICO (Questões 1 a 20)
    # -------------------------------------------------------------------------
    {
        "enunciado": "O que estabelece a Segunda Lei de Mendel (Lei da Segregação Independente)?",
        "alts": {
            "a": "Os fatores que determinam duas ou mais características independentes segregam-se de forma autônoma na formação dos gametas.",
            "b": "Todos os genes de um cromossomo fundem-se em uma única molécula proteica durante a fertilização do óvulo.",
            "c": "Os caracteres dominantes são transmitidos exclusivamente pelos gametas masculinos através do flagelo.",
            "d": "As características recessivas anulam permanentemente a expressão dos genes vizinhos na mesma célula.",
            "e": "Apenas características ligadas ao sexo podem ser transmitidas aos descendentes de segunda geração."
        },
        "gab": "A",
        "res": "A Segunda Lei de Mendel postula que alelos de genes diferentes localizados em pares distintos de cromossomos homólogos separam-se de maneira independente na formação dos gametas."
    },
    {
        "enunciado": "Para que a Segunda Lei de Mendel ocorra de acordo com as proporções clássicas, qual condição cromossômica física é indispensável?",
        "alts": {
            "a": "Os genes devem estar localizados no mesmo braço do mesmo cromossomo metafásico.",
            "b": "Os genes analisados devem estar localizados em pares diferentes de cromossomos homólogos.",
            "c": "As células devem ser haploides e incapazes de sofrer crossing-over na prófase I.",
            "d": "Ambos os caracteres devem ser controlados por RNA mensageiro mitocondrial exclusivo.",
            "e": "Os indivíduos devem pertencer obrigatoriamente a espécies vegetais poliploides perenes."
        },
        "gab": "B",
        "res": "A segregação independente exige que os loci gênicos estejam situados em cromossomos homólogos distintos (genes não ligados); se estiverem no mesmo cromossomo, ocorre ligação gênica."
    },
    {
        "enunciado": "No cruzamento diíbrido clássico de Mendel entre plantas puras de sementes amarelas-lisas (VVRR) e verdes-rugosas (vvrr), qual fenótipo foi observado na geração F1?",
        "alts": {
            "a": "50% de sementes verdes-rugosas e 50% de amarelas-lisas.",
            "b": "25% de cada uma das quatro combinações fenotípicas possíveis.",
            "c": "100% de plantas com sementes amarelas e lisas (duplo-heterozigotas VvRr).",
            "d": "100% de sementes verdes e lisas com aspecto intermediário.",
            "e": "Apenas sementes amarelas e rugosas devido à dominância alternada."
        },
        "gab": "C",
        "res": "O cruzamento VVRR x vvrr gera 100% de descendentes com genótipo VvRr, manifestando ambos os fenótipos dominantes: sementes amarelas e lisas."
    },
    {
        "enunciado": "Na geração F2 obtida pela autofecundação dos duplo-heterozigotos (VvRr x VvRr), qual é a clássica proporção fenotípica mendeliana resultante?",
        "alts": {
            "a": "1:1:1:1 entre todas as quatro classes fenotípicas da prole.",
            "b": "9 amarelas-lisas : 3 amarelas-rugosas : 3 verdes-lisas : 1 verde-rugosa (9:3:3:1).",
            "c": "3 amarelas-lisas para 1 verde-rugosa sem surgimento de recombinantes.",
            "d": "12 amarelas : 3 verdes : 1 rugosa por inibição epistática.",
            "e": "2 amarelas-lisas para 1 verde-rugosa por ação de alelos letais."
        },
        "gab": "B",
        "res": "A autofecundação de um duplo-heterozigoto em segregação independente gera 9/16 duplo-dominantes, 3/16 dominante/recessivo, 3/16 recessivo/dominante e 1/16 duplo-recessivo (9:3:3:1)."
    },
    {
        "enunciado": "Qual evento meiótico celular constitui a base citológica fundamental da segregação independente dos cromossomos?",
        "alts": {
            "a": "A formação do envelope nuclear durante a telófase mitótica das células meristemáticas.",
            "b": "A condensação dos filamentos de cromatina na prófase das divisões somáticas normais.",
            "c": "A destruição dos cinetócoros pelas enzimas lisossômicas no início da intérfase celular.",
            "d": "O alinhamento e a orientação ao acaso dos pares de cromossomos homólogos na Metáfase I da meiose.",
            "e": "A clivagem de fosfolipídios na membrana plasmática durante a citocinese desigual dos gametas."
        },
        "gab": "D",
        "res": "Na Metáfase I, a disposição dos pares de homólogos na placa equatorial ocorre ao acaso e de forma autônoma para cada par, gerando gametas com combinações aleatórias na Anáfase I."
    },
    {
        "enunciado": "Quantos tipos distintos de gametas geneticamente diferentes são produzidos por um indivíduo duplo-heterozigoto com o genótipo AaBb?",
        "alts": {
            "a": "2 tipos de gametas (apenas AB e ab).",
            "b": "4 tipos de gametas (AB, Ab, aB e ab na proporção de 25% cada).",
            "c": "8 tipos de gametas diferentes com combinações alternadas.",
            "d": "16 tipos de gametas correspondentes às casas do quadro de Punnett.",
            "e": "1 único tipo de gameta uniforme contendo todos os alelos juntos."
        },
        "gab": "B",
        "res": "Pela fórmula 2^n (onde n é o número de pares heterozigotos): 2^2 = 4 tipos de gametas (AB, Ab, aB, ab), produzidos em proporções iguais (1:1:1:1)."
    },
    {
        "enunciado": "O que caracteriza o fenômeno genético da 'dominância incompleta' (ou herança intermediária)?",
        "alts": {
            "a": "O indivíduo heterozigoto manifesta um fenótipo intermediário entre os fenótipos dos dois homozigotos.",
            "b": "Ambos os alelos expressam integralmente suas proteínas sem qualquer mistura visual no tecido.",
            "c": "O alelo recessivo é completamente silenciado e degradado pelas enzimas do citoplasma.",
            "d": "Ocorre morte prematura de todos os indivíduos heterozigotos antes do nascimento.",
            "e": "O gene só se expressa quando a planta é cultivada em solos ricos em nitrogênio inorgânico."
        },
        "gab": "A",
        "res": "Na dominância incompleta não há dominância estrita; o heterozigoto exibe uma gradação intermediária entre os fenótipos homozigotos puros (ex.: flor rosa)."
    },
    {
        "enunciado": "Ao cruzar plantas puras de flor-maravilha (Mirabilis jalapa) de flores vermelhas com plantas puras de flores brancas, obtém-se F1 100% com flores rosas. Qual proporção fenotípica surge em F2?",
        "alts": {
            "a": "3 plantas de flores vermelhas para 1 planta de flor branca.",
            "b": "1 vermelha : 2 rosas : 1 branca (proporção 1:2:1).",
            "c": "100% de plantas com flores vermelhas dominantes.",
            "d": "9 vermelhas : 3 rosas : 3 brancas : 1 amarela.",
            "e": "2 plantas com flores rosas para 1 planta de flor branca."
        },
        "gab": "B",
        "res": "Na dominância incompleta, a proporção fenotípica de F2 coincide com a genotípica: 1/4 vermelhas (C^V C^V), 2/4 rosas (C^V C^B) e 1/4 brancas (C^B C^B), resultando em 1:2:1."
    },
    {
        "enunciado": "Qual é a diferença conceitual fundamental entre dominância incompleta e codominância?",
        "alts": {
            "a": "Na dominância incompleta surge um fenótipo intermediário misturado; na codominância ambos os alelos expressam-se simultaneamente e integralmente.",
            "b": "A dominância incompleta só ocorre em vírus, enquanto a codominância é exclusiva de animais vertebrados.",
            "c": "Na codominância um dos alelos é inativado por metilação em todas as hemácias circulantes.",
            "d": "A dominância incompleta produz proporção 3:1 em F2, enquanto a codominância produz proporção 9:3:3:1.",
            "e": "Não existe diferença biológica, sendo termos idênticos para a herança recessiva simples."
        },
        "gab": "A",
        "res": "Na dominância incompleta há atenuação ou dosagem intermediária (flor rosa); na codominância ambos os alelos atuam com plenitude (como sangue MN ou pelos vermelhos e brancos no gado ruão)."
    },
    {
        "enunciado": "O gado da raça Shorthorn exibe pelagem ruão em animais heterozigotos (C^R C^W). O que se observa microscopicamente na pelagem desse animal que confirma a codominância?",
        "alts": {
            "a": "Todos os pelos adquirem tonalidade rosa clara e uniforme ao longo de todo o corpo.",
            "b": "Os folículos capilares produzem pigmentos amarelos derivados de mutações nos melanócitos.",
            "c": "Existem pelos puramente vermelhos crescendo imediatamente ao lado de pelos puramente brancos intactos.",
            "d": "O pelo sofre perda completa de queratina tornando-se transparente como escamas de peixe.",
            "e": "A pelagem muda de vermelha no verão para branca no inverno de acordo com a temperatura."
        },
        "gab": "C",
        "res": "O fenótipo ruão é formado pela coexistência lado a lado de pelos vermelhos e pelos brancos, comprovando que ambos os alelos estão expressando integralmente suas características."
    },
    {
        "enunciado": "No sistema sanguíneo humano MN, uma pessoa com genótipo L^M L^N apresenta quais antígenos na membrana de suas hemácias?",
        "alts": {
            "a": "Apenas o antígeno M, pois o alelo L^M é dominante completo sobre L^N.",
            "b": "Apenas o antígeno N, com inativação do alelo L^M por metilação epigenética.",
            "c": "Nenhum dos dois antígenos, comportando-se como doador universal do grupo O.",
            "d": "Um novo antígeno híbrido denominado glicoproteína O com perda de resíduos de serina.",
            "e": "Expressa simultaneamente e em quantidades iguais ambos os antígenos M e N (codominância)."
        },
        "gab": "E",
        "res": "O sistema MN é um exemplo clássico de codominância em humanos: heterozigotos L^M L^N expressam tanto a glicoforina com antígeno M quanto com antígeno N na membrana eritrocitária."
    },
    {
        "enunciado": "Em genética médica, o conceito de 'penetrância gênica' é definido como:",
        "alts": {
            "a": "A porcentagem de indivíduos com determinado genótipo que efetivamente manifesta o fenótipo correspondente.",
            "b": "A velocidade com que um vírus introduz seu filamento de RNA no citoplasma hospedeiro.",
            "c": "A quantidade de mutações pontuais acumuladas em um gene por milhão de divisões celulares.",
            "d": "A distância física medida em pares de bases entre dois éxons adjacentes no mesmo cromossomo.",
            "e": "O tempo necessário para que um alelo dominante atinja a frequência de 100% na população."
        },
        "gab": "A",
        "res": "Penetrância é um parâmetro populacional de 'tudo ou nada': refere-se à proporção de indivíduos portadores de um genótipo que de fato exteriorizam o fenótipo."
    },
    {
        "enunciado": "Quando dizemos que uma afecção genética possui 'penetrância incompleta', o que isso significa clinicamente?",
        "alts": {
            "a": "Todos os pacientes manifestam sintomas idênticos com a mesma intensidade e início precoce.",
            "b": "Alguns indivíduos carregam o genótipo causador, mas permanecem completamente assintomáticos e saudáveis.",
            "c": "A doença é transmitida apenas se ambos os pais apresentarem sintomas graves antes da gestação.",
            "d": "Os sintomas desaparecem espontaneamente no momento em que o indivíduo atinge a fase adulta.",
            "e": "O gene sofre exclusão total dos tecidos somáticos durante a diferenciação embrionária."
        },
        "gab": "B",
        "res": "Penetrância incompleta indica que nem todos os portadores do alelo patogênico desenvolvem a condição clínica, podendo ser fenotipicamente normais apesar do genótipo mutante."
    },
    {
        "enunciado": "O conceito de 'expressividade variável' descreve qual comportamento fenotípico em indivíduos com o mesmo genótipo?",
        "alts": {
            "a": "A variação na taxa de replicação do DNA polimerase entre os diferentes tecidos do organismo.",
            "b": "A oscilação no número de cromossomos homólogos presentes nas células da linhagem germinativa.",
            "c": "O grau, a gravidade ou a intensidade com que os sintomas da condição se manifestam em cada indivíduo afetado.",
            "d": "A mudança periódica de alelos dominantes para recessivos em resposta a estímulos luminosos.",
            "e": "A capacidade de uma enzima hidrolisar substratos diferentes em compartimentos citoplasmáticos opostos."
        },
        "gab": "C",
        "res": "A expressividade variável diz respeito à gradação ou severidade dos sintomas clínicos entre indivíduos que compartilham o mesmo genótipo patogênico."
    },
    {
        "enunciado": "O que define o fenômeno genético da 'pleiotropia'?",
        "alts": {
            "a": "Vários genes diferentes atuando cumulativamente para determinar uma única característica contínua.",
            "b": "A fusão de dois núcleos espermáticos com um único ovócito secundário no momento da fecundação.",
            "c": "A perda simultânea de múltiplos cromossomos sexuais durante a primeira clivagem do zigoto humano.",
            "d": "A situação em que uma única mutação ou par de alelos influencia múltiplos caracteres fenotípicos não relacionados.",
            "e": "A conversão de um alelo letal em alelo benéfico sob baixas concentrações de oxigênio tecidual."
        },
        "gab": "D",
        "res": "Pleiotropia ocorre quando um único gene tem múltiplos efeitos fenotípicos distintos e aparentemente desconectados em diferentes órgãos ou sistemas do corpo."
    },
    {
        "enunciado": "A anemia falciforme é um dos principais exemplos humanos de pleiotropia. Qual alteração molecular pontual primária desencadeia essa afecção?",
        "alts": {
            "a": "Deleção de três nucleotídeos que remove uma fenilalanina no canal de cloreto das mucosas respiratórias.",
            "b": "Substituição de ácido glutâmico por valina na posição 6 da cadeia beta da hemoglobina.",
            "c": "Duplicação do número de repetições de trincas CAG no primeiro éxon do gene da cauda longa neuronal.",
            "d": "Inserção de um elemento transposon móvel na região promotora do gene da insulina pancreática.",
            "e": "Inativação completa do cromossomo X por condensação densa de heterocromatina constitutiva."
        },
        "gab": "B",
        "res": "A mutação que origina a hemoglobina S (HbS) consiste na troca de um único aminoácido (ácido glutâmico por valina) na posição 6 da globina-beta."
    },
    {
        "enunciado": "Por qual razão as hemácias com hemoglobina S (HbS) deformam-se em foice sob baixa tensão de oxigênio nos tecidos?",
        "alts": {
            "a": "A valina hidrofóbica faz as moléculas desoxigenadas de HbS se agregarem em polímeros e fibras rígidas no citosol.",
            "b": "Ocorre entrada maciça de água por osmose rompendo as pontes dissulfeto do citoesqueleto eritrocitário.",
            "c": "A membrana das hemácias sofre descalcificação aguda e perde a totalidade de suas bombas iônicas de sódio.",
            "d": "As enzimas lisossômicas digerem a queratina nuclear transformando a célula em um anel rígido atípico.",
            "e": "A hemoglobina perde os átomos de ferro provocando repulsão magnética entre as cadeias alfa normais."
        },
        "gab": "A",
        "res": "A substituição do ácido glutâmico pela valina hidrofóbica faz com que a HbS desoxigenada polimerize em fibras rígidas que distorcem mecanicamente a hemácia em formato de foice."
    },
    {
        "enunciado": "Qual consequência clínica vascular decorre diretamente da forma rígida em foice assumida pelas hemácias na anemia falciforme?",
        "alts": {
            "a": "Aumento no diâmetro dos capilares arteriais prevenindo infartos teciduais em órgãos nobres.",
            "b": "Obstrução mecânica de microvasos capilares (vaso-oclusão), isquemia tecidual e crises intensas de dor.",
            "c": "Dilatação venosa excessiva com redução persistente da pressão arterial diastólica para níveis nulos.",
            "d": "Secreção anormal de ácido clorídrico no lúmen dos capilares pulmonares com edema alveolar.",
            "e": "Inibição da coagulação sanguínea com hemorragias espontâneas contínuas em articulações."
        },
        "gab": "B",
        "res": "Hemácias falciformes rígidas e pouco deformáveis ocluem pequenos vasos capilares sanguíneos, interrompendo a perfusão de oxigênio e causando crises dolorosas vaso-oclusivas e necrose."
    },
    {
        "enunciado": "Na Síndrome de Marfan (doença autossômica dominante no gene da fibrilina-1), a mutação afeta o tecido conjuntivo causando alterações esqueléticas, oculares e cardiovasculares. Esse quadro exemplifica qual mecanismo genético?",
        "alts": {
            "a": "Herança poligênica quantitativa com acúmulo de pigmento melânico.",
            "b": "Epistasia recessiva dupla com anulação de vias enzimáticas secundárias.",
            "c": "Pleiotropia, na qual um único gene anômalo atinge simultaneamente múltiplos sistemas orgânicos.",
            "d": "Codominância celular com ausência total de dominância entre os alelos envolvidos.",
            "e": "Inativação aleatória do cromossomo sexual masculino durante a meiose testicular."
        },
        "gab": "C",
        "res": "A Síndrome de Marfan afeta a fibrilina-1 (componente do tecido elástico presente no cristalino, aorta e ossos), de modo que um único gene causa múltiplos sintomas corporais (pleiotropia)."
    },
    {
        "enunciado": "Ao colher e classificar 556 sementes na geração F2 resultante da autofecundação de ervilhas híbridas amarelas-lisas, Gregor Mendel contabilizou 32 sementes verdes e rugosas. Qual fração matemática ideal da prole esse valor experimental representa de acordo com o modelo teórico da Segunda Lei?",
        "alts": {
            "a": "1/16 das sementes totais (correspondente à classe duplo-homozigota recessiva vvrr).",
            "b": "3/16 das sementes colhidas no mosteiro.",
            "c": "9/16 dos grãos gerados na colheita anual.",
            "d": "1/4 da prole cultivada no jardim experimental.",
            "e": "1/64 dos descendentes viáveis do cruzamento.",
        },
        "gab": "A",
        "res": "A classe duplo-recessiva verde e rugosa (vvrr) representa 1/16 do total na proporção clássica 9:3:3:1 de F2 (1/16 de 556 é aproximadamente 34,75 sementes)."
    },

    # -------------------------------------------------------------------------
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40)
    # -------------------------------------------------------------------------
    {
        "enunciado": "Um organismo possui o genótipo AaBbCCDdEE. Supondo que todos os genes estejam situados em cromossomos homólogos diferentes, quantos tipos distintos de gametas ele é capaz de formar?",
        "alts": {
            "a": "32 tipos de gametas.",
            "b": "8 tipos de gametas diferentes.",
            "c": "16 tipos de gametas.",
            "d": "4 tipos de gametas.",
            "e": "64 tipos de gametas."
        },
        "gab": "B",
        "res": "O número de gametas é dado por 2^n, onde n é o número de pares heterozigotos. No genótipo AaBbCCDdEE, os heterozigotos são Aa, Bb e Dd (n = 3). Logo: 2^3 = 8 gametas."
    },
    {
        "enunciado": "Qual proporção fenotípica é esperada no cruzamento-teste de um indivíduo duplo-heterozigoto (AaBb x aabb) em caso de segregação independente?",
        "alts": {
            "a": "9:3:3:1 entre as quatro classes de sementes descendentes.",
            "b": "1:1:1:1 (25% dominante/dominante, 25% dominante/recessivo, 25% recessivo/dominante e 25% duplo-recessivo).",
            "c": "3:1 a favor das formas parentais com exclusão dos tipos recombinantes.",
            "d": "1:2:1 reflexo da ausência de dominância no par de alelos B.",
            "e": "100% de descendentes fenotipicamente semelhantes ao genitor duplo-heterozigoto."
        },
        "gab": "B",
        "res": "O cruzamento-teste de um duplo-heterozigoto (AaBb x aabb) revela a proporção direta dos gametas formados pelo diíbrido: 1/4 AB, 1/4 Ab, 1/4 aB e 1/4 ab, gerando a proporção fenotípica 1:1:1:1."
    },
    {
        "enunciado": "Em um experimento de melhoramento genético com poli-hibridismo, pesquisadores acasalam genitores que possuem a constituição genética AaBbCc. Ao avaliar o conjunto dos zigotos formados na fecundação, qual é a chance matemática de surgir um embrião portador da combinação específica AABbcc?",
        "alts": {
            "a": "1/32 (~3,12%).",
            "b": "1/16 (6,25%).",
            "c": "1/64 (~1,56%).",
            "d": "3/64 (~4,69%).",
            "e": "9/64 (~14,06%)."
        },
        "gab": "A",
        "res": "Calculando par por par: P(AA) = 1/4; P(Bb) = 2/4 = 1/2; P(cc) = 1/4. Multiplicando as probabilidades independentes: 1/4 x 1/2 x 1/4 = 1/32."
    },
    {
        "enunciado": "No cruzamento entre tri-híbridos AaBbCc x AaBbCc com dominância completa em todos os três pares independentes, qual é a fração de descendentes que exibirá fenótipo triplo-dominante (A_B_C_)?",
        "alts": {
            "a": "27/64 (~42,2%).",
            "b": "9/64 (~14,1%).",
            "c": "3/64 (~4,7%).",
            "d": "1/64 (~1,6%).",
            "e": "37/64 (~57,8%)."
        },
        "gab": "A",
        "res": "Para cada par independente: P(A_) = 3/4; P(B_) = 3/4; P(C_) = 3/4. Multiplicando pela regra do E: 3/4 x 3/4 x 3/4 = 27/64."
    },
    {
        "enunciado": "Em porquinhos-da-índia (Cavia porcellus), pelo preto (P) domina sobre branco (p), e pelo áspero (A) domina sobre liso (a). Do cruzamento entre dois animais duplo-heterozigotos (PpAa x PpAa), qual fração da prole terá pelo branco e áspero?",
        "alts": {
            "a": "9/16.",
            "b": "1/16.",
            "c": "3/16.",
            "d": "3/4.",
            "e": "1/4."
        },
        "gab": "C",
        "res": "Fenótipo desejado: branco (pp) e áspero (A_). P(pp) = 1/4 e P(A_) = 3/4. Multiplicando as frações independentes: 1/4 x 3/4 = 3/16."
    },
    {
        "enunciado": "Frangos da raça Andaluza exibem dominância incompleta para a cor da plumagem: aves pretas puras (C^P C^P) cruzadas com brancas salpicadas (C^B C^B) geram descendentes com plumagem azul-acinzentada (C^P C^B). Se um criador cruzar duas aves azuis, qual proporção de filhotes pretos, azuis e brancos é esperada?",
        "alts": {
            "a": "3 pretos para 1 branco sem geração de filhotes com plumagem azul.",
            "b": "100% de filhotes azuis idênticos aos genitores da fazenda.",
            "c": "1 preto : 2 azuis : 1 branco (25% pretos, 50% azuis e 25% brancos).",
            "d": "2 pretos para 1 azul devido à morte prematura das aves brancas.",
            "e": "9 pretos : 3 azuis : 3 brancos : 1 salpicado."
        },
        "gab": "C",
        "res": "Na dominância incompleta, o cruzamento de heterozigotos (C^P C^B x C^P C^B) gera 1/4 C^P C^P (pretas), 2/4 C^P C^B (azuis) e 1/4 C^B C^B (brancas), resultando em 1:2:1."
    },
    {
        "enunciado": "Um homem com grupo sanguíneo MN casa-se com uma mulher também do grupo MN. Qual é a probabilidade de esse casal ter um filho do grupo M e, em uma segunda gestação, uma filha do grupo N?",
        "alts": {
            "a": "1/16.",
            "b": "1/32.",
            "c": "1/64.",
            "d": "1/8.",
            "e": "1/4."
        },
        "gab": "B",
        "res": "Cruzamento L^M L^N x L^M L^N: P(grupo M) = 1/4; P(grupo N) = 1/4. Chance de ser do sexo feminino na segunda gestação = 1/2. Para o segundo filho ser menina e grupo N: 1/4 x 1/2 = 1/8. Para ambos os eventos sucessivos: 1/4 x 1/8 = 1/32."
    },
    {
        "enunciado": "A mutação nos genes BRCA1 e BRCA2 confere uma penetrância de aproximadamente 70% a 80% para o desenvolvimento de câncer de mama ao longo da vida da mulher. O que acontece com os 20% a 30% das mulheres portadoras da mutação que não adoecem?",
        "alts": {
            "a": "Elas perdem a mutação somática graças à ação do hormônio estrógeno na juventude.",
            "b": "Elas possuem o alelo mutante no genótipo, mas fatores protetores e microambientais impediram a manifestação clínica (penetrância incompleta).",
            "c": "Elas transmitem a mutação exclusivamente em homozigose recessiva letal para os filhos.",
            "d": "O gene mutante migra para o cromossomo Y onde fica permanentemente silenciado.",
            "e": "Elas desenvolvem asas teciduais protetoras que encapsulam os ductos mamários normais."
        },
        "gab": "B",
        "res": "A penetrância incompleta indica que carregar o genótipo não garante a doença; fatores genéticos modificadores e ambientais podem fazer com que uma fração dos portadores não manifeste o fenótipo tumoral."
    },
    {
        "enunciado": "Na Neurofibromatose Tipo 1 (NF1), pacientes com a mesma mutação pontual podem exibir desde manchas 'café-com-leite' discretas na pele até múltiplos neurofibromas cutâneos severos e deformantes. Esse gradiente clínico ilustra com precisão qual conceito genético?",
        "alts": {
            "a": "Dominância incompleta com segregação cromossômica heteróloga.",
            "b": "Codominância de membrana entre antígenos de superfície endotelial.",
            "c": "Expressividade variável em indivíduos com a mesma constituição alélica.",
            "d": "Pleiotropia nula por perda de transcrição ribossômica periférica.",
            "e": "Epistasia dominante com alteração na proporção mendeliana de 9:7."
        },
        "gab": "C",
        "res": "Variações na intensidade, gravidade e diversidade de manifestações de uma condição clínica entre indivíduos que compartilham o mesmo genótipo configuram expressividade variável."
    },
    {
        "enunciado": "Em regiões da África Subsaariana e do litoral brasileiro onde a malária por Plasmodium falciparum é endêmica, observa-se alta frequência de indivíduos heterozigotos para a anemia falciforme (HbA/HbS). Qual mecanismo evolutivo sustenta esse polimorfismo balanceado?",
        "alts": {
            "a": "Deriva genética estocástica por isolamento reprodutivo de populações insulares.",
            "b": "Vantagem do heterozigoto (sobredominância), pois os indivíduos HbA/HbS possuem proteção natural contra as formas graves de malária.",
            "c": "Mutação direcionada pelo calor tropical que transforma alelos normais em mutantes.",
            "d": "Inibição competitiva da fecundação por espermatozoides que carregam o alelo selvagem HbA.",
            "e": "Aumento na taxa de sobrevivência de homozigotos recessivos HbS/HbS em florestas tropicais."
        },
        "gab": "B",
        "res": "O heterozigoto HbA/HbS (traço falciforme) possui hemácias que afoiçam precocemente quando invadidas pelo Plasmodium, sendo destruídas pelo baço antes do ciclo letal do parasita, conferindo vantagem adaptativa."
    },
    {
        "enunciado": "Qual é a probabilidade de um casal em que ambos são heterozigotos para o traço falciforme (HbA/HbS x HbA/HbS) ter uma criança do sexo masculino com anemia falciforme clássica (HbS/HbS)?",
        "alts": {
            "a": "1/4 (25%).",
            "b": "1/2 (50%).",
            "c": "1/8 (12,5%).",
            "d": "1/16 (6,25%).",
            "e": "3/8 (37,5%)."
        },
        "gab": "C",
        "res": "P(HbS/HbS) = 1/4; P(menino) = 1/2. Aplicando a regra do E: 1/4 x 1/2 = 1/8 (12,5%)."
    },
    {
        "enunciado": "Em ervilhas de jardim, os genes para cor da flor (Púrpuras P / Brancas p) e altura da planta (Altas D / Anãs d) situam-se em cromossomos homólogos diferentes. Se cruzarmos plantas PpDd com ppdd, qual é a porcentagem esperada de descendentes com flores púrpuras e porte anão?",
        "alts": {
            "a": "50%.",
            "b": "25%.",
            "c": "75%.",
            "d": "12,5%.",
            "e": "6,25%."
        },
        "gab": "B",
        "res": "Cruzamento-teste PpDd x ppdd. P(Pp) = 1/2; P(dd) = 1/2. P(flores púrpuras e porte anão = Ppdd) = 1/2 x 1/2 = 1/4 = 25%."
    },
    {
        "enunciado": "Quantos genótipos diferentes podem ser formados na descendência do cruzamento entre indivíduos com genótipos AaBb x AaBb, considerando segregação independente dos dois pares de alelos?",
        "alts": {
            "a": "4 genótipos diferentes.",
            "b": "16 genótipos diferentes.",
            "c": "9 genótipos diferentes.",
            "d": "6 genótipos diferentes.",
            "e": "8 genótipos diferentes."
        },
        "gab": "C",
        "res": "Cada par heterozigoto (Aa x Aa) gera 3 genótipos (AA, Aa, aa). Para dois pares independentes: 3 x 3 = 9 genótipos distintos (AABB, AABb, AAbb, AaBB, AaBb, Aabb, aaBB, aaBb, aabb)."
    },
    {
        "enunciado": "Em tomates, fruto vermelho (R) domina sobre amarelo (r), e haste lisa (H) domina sobre haste pilosa (h). Em um cruzamento RrHH x rrHh, qual é a proporção de plantas que produzirão frutos vermelhos com haste lisa?",
        "alts": {
            "a": "1/2 (50%).",
            "b": "1/4 (25%).",
            "c": "3/4 (75%).",
            "d": "1/8 (12,5%).",
            "e": "100% das plantas."
        },
        "gab": "A",
        "res": "Para a cor: Rr x rr -> 1/2 Rr (vermelhos) e 1/2 rr (amarelos). Para a haste: HH x Hh -> 1/2 HH e 1/2 Hh (100% haste lisa H_). P(vermelho e lisa) = 1/2 x 1 = 1/2 (50%)."
    },
    {
        "enunciado": "A glicoforina A presente nas hemácias humanas difere entre os alelos L^M e L^N por apenas dois aminoácidos nas posições 1 e 5 da cadeia polipeptídica. Como se dá a síntese dessas moléculas no heterozigoto L^M L^N?",
        "alts": {
            "a": "Ambos os alelos são transcritos e traduzidos pelos ribossomos com igual intensidade, inserindo 50% de glicoforinas padrão M e 50% padrão N na membrana plasmática.",
            "b": "Apenas o alelo materno é lido no núcleo, sendo o alelo paterno destruído antes de sair pelos poros nucleares.",
            "c": "O alelo L^M sintetiza uma protease que digere os produtos proteicos do alelo L^N no retículo endoplasmático.",
            "d": "Ocorre recombinação somática entre os dois alelos gerando uma cadeia polipeptídica com o dobro de aminoácidos.",
            "e": "O alelo L^N só é transcrito quando o indivíduo sofre anemia aguda com hipóxia renal severa."
        },
        "gab": "A",
        "res": "A codominância molecular decorre da transcrição e tradução simultâneas e autônomas dos dois alelos, resultando na presença equilibrada de ambas as proteínas na superfície celular."
    },
    {
        "enunciado": "Em um cruzamento entre duplo-heterozigotos AaBb x AaBb, quantos descendentes em 160 esperados exibirão pelo menos um caráter com fenótipo recessivo (isto é, não sendo duplo-dominantes)?",
        "alts": {
            "a": "90 indivíduos.",
            "b": "70 indivíduos.",
            "c": "10 indivíduos.",
            "d": "160 indivíduos.",
            "e": "30 indivíduos."
        },
        "gab": "B",
        "res": "A fração de duplo-dominantes (A_B_) é 9/16. Todos os outros indivíduos (3/16 A_bb + 3/16 aaB_ + 1/16 aabb = 7/16) possuem pelo menos um fenótipo recessivo. Aplicando em 160: (7/16) x 160 = 70 indivíduos."
    },
    {
        "enunciado": "Qual diagrama probabilístico baseado em teoria de grafos e ramificações é amplamente utilizado em genética para simplificar o cálculo fenotípico de poli-hibridismos complexos?",
        "alts": {
            "a": "Diagrama de Ishikawa de causa e efeito celular.",
            "b": "Diagrama de Gantt para cronogramas meióticos em estufa.",
            "c": "Diagrama em Árvore (Branching Method ou Análise de Ramos).",
            "d": "Pirâmide de biomassa de Elton para fluxo de nucleotídeos.",
            "e": "Matriz de transição de Markov para mutações mitocondriais."
        },
        "gab": "C",
        "res": "O método de ramificação ou diagrama em árvore permite calcular probabilidades em poli-hibridismos aplicando sucessivamente a regra da multiplicação de monohibridismos independentes."
    },
    {
        "enunciado": "Um geneticista analisa a progênie de 800 sementes resultante da autofecundação de ervilhas amarelas e lisas diíbridas (VvRr x VvRr). Quantas sementes com fenótipo verde e rugoso são estatisticamente esperadas?",
        "alts": {
            "a": "50 sementes.",
            "b": "150 sementes.",
            "c": "450 sementes.",
            "d": "200 sementes.",
            "e": "100 sementes."
        },
        "gab": "A",
        "res": "A classe duplo-recessiva (vvrr) corresponde a 1/16 da geração F2. Em um lote de 800 sementes: (1/16) x 800 = 50 sementes verdes e rugosas."
    },
    {
        "enunciado": "Se um indivíduo apresenta genótipo AabbCcDdEe, quantos tipos diferentes de gametas ele produzirá supondo segregação independente entre todos os loci?",
        "alts": {
            "a": "8 tipos de gametas.",
            "b": "16 tipos de gametas diferentes.",
            "c": "32 tipos de gametas.",
            "d": "4 tipos de gametas.",
            "e": "64 tipos de gametas."
        },
        "gab": "B",
        "res": "Contam-se apenas os pares heterozigotos: Aa (1), bb (0), Cc (1), Dd (1), Ee (1). Total de heterozigotos: n = 4. Aplicando a fórmula: 2^4 = 16 gametas."
    },
    {
        "enunciado": "Por que o fenômeno da ligação gênica (linkage) representa uma aparente exceção à Segunda Lei de Mendel?",
        "alts": {
            "a": "Porque genes situados no mesmo filamento cromossômico tendem a ser transmitidos em bloco para o mesmo gameta, não segregando de forma independente.",
            "b": "Porque os alelos ligados sofrem destruição térmica na passagem pelos tubos seminíferos masculinos.",
            "c": "Porque os cromossomos sexuais fundem-se com os autossomos impedindo a realização da meiose II.",
            "d": "Porque a ligação gênica transforma todos os alelos dominantes em letais recessivos embrionários.",
            "e": "Porque impede o emparelhamento dos centrômeros na placa metafásica das células vegetais."
        },
        "gab": "A",
        "res": "A Segunda Lei exige que os genes estejam em pares de cromossomos homólogos diferentes. Se estiverem no mesmo cromossomo, eles viajam juntos para os gametas (ligação gênica), violando a independência."
    },

    # -------------------------------------------------------------------------
    # NÍVEL DIFÍCIL (Questões 41 a 60 - Com Etapa 1 e Etapa 2 obrigatórias)
    # -------------------------------------------------------------------------
    {
        "enunciado": "Dois animais duplo-heterozigotos AaBb foram acasalados em um biotério. Sabendo que os pares de alelos apresentam segregação independente, qual é a probabilidade de nascer um filhote com constituição genética exatamente AaBB ou AABb?",
        "alts": {
            "a": "1/4 (25%).",
            "b": "1/8 (12,5%).",
            "c": "1/16 (6,25%).",
            "d": "3/16 (18,75%).",
            "e": "1/2 (50%)."
        },
        "gab": "A",
        "res": "O problema requer o cálculo da probabilidade de dois eventos genotípicos mutuamente exclusivos.\n- **Etapa 1:** Calculando a chance de cada genótipo pelo produto dos monohibridismos independentes: P(AaBB) = P(Aa) x P(BB) = (2/4) x (1/4) = 2/16 = 1/8. Da mesma forma, P(AABb) = P(AA) x P(Bb) = (1/4) x (2/4) = 2/16 = 1/8.\n- **Etapa 2:** Como um indivíduo não pode possuir os dois genótipos ao mesmo tempo, aplica-se a regra da adição (regra do OU): P(AaBB ou AABb) = 1/8 + 1/8 = 2/8 = 1/4 (25%)."
    },
    {
        "enunciado": "Em uma linhagem vegetal, o comprimento do caule e a coloração dos frutos são regulados por genes autossômicos independentes: caule alto (T) domina sobre anão (t), e fruto vermelho (R) domina sobre fruto amarelo (r). Um cruzamento entre plantas TtRr x ttRr gerou 320 descendentes. Quantas plantas com caule alto e frutos amarelos são esperadas nessa progênie?",
        "alts": {
            "a": "40 plantas.",
            "b": "80 plantas.",
            "c": "120 plantas.",
            "d": "160 plantas.",
            "e": "20 plantas."
        },
        "gab": "A",
        "res": "Calcula-se a probabilidade combinada dos fenótipos e aplica-se ao tamanho da amostra.\n- **Etapa 1:** Analisando os pares separadamente: para a altura, Tt x tt gera 1/2 plantas altas (Tt) e 1/2 anãs (tt); para a cor do fruto, Rr x Rr gera 3/4 vermelhos (R_) e 1/4 amarelos (rr). A probabilidade de obter planta alta com fruto amarelo (Tt e rr) é P = (1/2) x (1/4) = 1/8.\n- **Etapa 2:** Multiplicando a fração pela quantidade total de descendentes obtidos: (1/8) x 320 = 40 plantas com caule alto e frutos amarelos."
    },
    {
        "enunciado": "Um homem heterozigoto para o traço falciforme e pertencente ao grupo sanguíneo M (HbA/HbS e L^M L^M) casa-se com uma mulher também portadora do traço falciforme e do grupo N (HbA/HbS e L^N L^N). Qual é a probabilidade exata de esse casal ter uma filha com anemia falciforme clássica (HbS/HbS) e com grupo sanguíneo MN?",
        "alts": {
            "a": "1/8 (12,5%).",
            "b": "1/16 (6,25%).",
            "c": "1/4 (25%).",
            "d": "1/32 (~3,12%).",
            "e": "3/16 (18,75%)."
        },
        "gab": "A",
        "res": "A resolução exige associar herança monogênica autossômica, codominância e determinação sexual.\n- **Etapa 1:** Para o gene da hemoglobina: HbA/HbS x HbA/HbS tem P(HbS/HbS) = 1/4. Para o sistema MN: o cruzamento L^M L^M x L^N L^N gera obrigatoriamente 100% de filhos heterozigotos L^M L^N (grupo MN), com probabilidade igual a 1.\n- **Etapa 2:** A chance de a criança ser do sexo feminino é de 1/2. Como os eventos são independentes, multiplica-se: P = P(HbS/HbS) x P(grupo MN) x P(menina) = (1/4) x 1 x (1/2) = 1/8 (12,5%)."
    },
    {
        "enunciado": "Considere o cruzamento entre dois tri-híbridos AaBbCc x AaBbCc com segregação independente entre todos os loci. Qual é a probabilidade exata de surgir um descendente cujo fenótipo seja dominante para o gene A, recessivo para o gene B e dominante para o gene C (fenótipo A_ bb C_)?",
        "alts": {
            "a": "9/64 (~14,06%).",
            "b": "27/64 (~42,19%).",
            "c": "3/64 (~4,69%).",
            "d": "1/64 (~1,56%).",
            "e": "18/64 (~28,12%)."
        },
        "gab": "A",
        "res": "O método de multiplicação de probabilidades isoladas resolve o triibridismo de forma direta.\n- **Etapa 1:** Isolando cada cruzamento monoíbrido: no par A, Aa x Aa gera P(A_) = 3/4; no par B, Bb x Bb gera P(bb) = 1/4; no par C, Cc x Cc gera P(C_) = 3/4.\n- **Etapa 2:** Pela regra do E (eventos meióticos independentes), calcula-se o produto: P(A_ bb C_) = (3/4) x (1/4) x (3/4) = 9/64 (aproximadamente 14,06%)."
    },
    {
        "enunciado": "Em porquinhos-da-índia, pelo preto (P) é dominante sobre branco (p), e pelo áspero (A) é dominante sobre liso (a). Um criador cruzou um macho preto e áspero com uma fêmea preta e áspera. Na descendência de 48 filhotes nascidos, observou-se: 27 pretos ásperos, 9 pretos lisos, 9 brancos ásperos e 3 brancos lisos. Quais são os genótipos dos pais e qual proporção valida a Segunda Lei de Mendel?",
        "alts": {
            "a": "Ambos são duplo-heterozigotos (PpAa x PpAa), e a distribuição 27:9:9:3 adere perfeitamente à proporção diíbrida 9:3:3:1.",
            "b": "Os pais são PPAA x ppaa, e a proporção observada resulta de recombinação por crossing-over somático.",
            "c": "A mãe é Ppaa e o pai é ppAa, gerando uma proporção de retrocruzamento típica 1:1:1:1.",
            "d": "Ambos são homozigotos recessivos ppaa com reversão gênica espontânea provocada pela nutrição.",
            "e": "Os genótipos parentais são impossíveis de deduzir a partir de dados numéricos empíricos."
        },
        "gab": "A",
        "res": "A análise das proporções numéricas da ninhada identifica os genótipos parentais.\n- **Etapa 1:** Dividindo os valores obtidos (27, 9, 9, 3) pelo menor valor (3), obtém-se exatamente a relação: 27/3 = 9; 9/3 = 3; 9/3 = 3; 3/3 = 1, configurando a proporção clássica 9:3:3:1 de F2.\n- **Etapa 2:** A proporção 9:3:3:1 surge exclusivamente no cruzamento entre dois duplo-heterozigotos (PpAa x PpAa) cujos loci segregam de forma autônoma em cromossomos homólogos distintos."
    },
    {
        "enunciado": "Um casal procura aconselhamento genético. O homem é saudável, mas sua mãe tinha polidactilia (condição autossômica dominante com 80% de penetrância gênica) e seu pai era normal. A esposa do homem tem mãos normais e não tem histórico familiar. Qual é o risco de esse homem, caso tenha herdado o alelo dominante, manifestar clinicamente a polidactilia?",
        "alts": {
            "a": "40% (ou 0,4).",
            "b": "50% (ou 0,5).",
            "c": "80% (ou 0,8).",
            "d": "25% (ou 0,25).",
            "e": "10% (ou 0,1)."
        },
        "gab": "A",
        "res": "A probabilidade de herança alélica deve ser multiplicada pela taxa de penetrância gênica do alelo.\n- **Etapa 1:** A mãe do homem era afetada heterozigota (Pp) e o pai normal (pp). A chance de o homem ter recebido o alelo dominante P de sua mãe é de 1/2 (50%).\n- **Etapa 2:** Como o gene exibe penetrância incompleta de 80% (0,8), o risco real de ele manifestar o fenótipo clínico (dedos extras) é o produto da probabilidade genotípica pela penetrância: P = (1/2) x 0,8 = 0,4 (40%)."
    },
    {
        "enunciado": "Em uma determinada espécie de ave, a cor da plumagem exibe dominância incompleta: machos e fêmeas C^V C^V têm penas vermelhas, C^B C^B têm penas brancas e os heterozigotos C^V C^B têm penas rosas. Além disso, a crista espinhosa é determinada por alelo autossômico dominante E, enquanto a crista lisa é recessiva e. Cruzando-se duas aves rosas e heterozigotas para crista (C^V C^B Ee x C^V C^B Ee), qual é a probabilidade de obter uma ave com penas rosas e crista lisa?",
        "alts": {
            "a": "2/16 (ou 1/8 = 12,5%).",
            "b": "6/16 (ou 3/8 = 37,5%).",
            "c": "1/16 (6,25%).",
            "d": "3/16 (18,75%).",
            "e": "4/16 (ou 1/4 = 25%)."
        },
        "gab": "A",
        "res": "O problema combina dominância incompleta com dominância completa sob segregação independente.\n- **Etapa 1:** Para a cor das penas: C^V C^B x C^V C^B gera 1/4 vermelhas, 2/4 (ou 1/2) rosas e 1/4 brancas. Logo, P(penas rosas) = 2/4 = 1/2. Para a crista: Ee x Ee gera 3/4 crista espinhosa (E_) e 1/4 crista lisa (ee). Logo, P(crista lisa) = 1/4.\n- **Etapa 2:** Multiplicando as probabilidades dos dois caracteres independentes: P = (2/4) x (1/4) = 2/16 = 1/8 (12,5%)."
    },
    {
        "enunciado": "O diagrama em árvore (Branching Method) fundamenta-se na independência meiótica dos loci cromossômicos. No cruzamento entre dois indivíduos tri-híbridos AaBbCc x AaBbCc, quantas combinações fenotípicas diferentes surgem e qual é a soma de suas probabilidades relativas?",
        "alts": {
            "a": "8 classes fenotípicas distintas, cuja soma das frações atinge exatamente 64/64 (1,0 ou 100%).",
            "b": "16 classes fenotípicas distintas, totalizando 32/32 frações inteiras.",
            "c": "4 classes fenotípicas com proporções de 9:3:3:1.",
            "d": "27 classes fenotípicas com dominância cumulativa.",
            "e": "64 classes fenotípicas idênticas aos genótipos do quadro de fertilização."
        },
        "gab": "A",
        "res": "A expansão polinomial expressa o número de classes fenotípicas em segregação independente.\n- **Etapa 1:** Cada par monoíbrido com dominância completa gera 2 fenótipos (dominante ou recessivo). Para 3 pares independentes, o número de fenótipos combinados é 2^3 = 8 classes fenotípicas distintas (ABC, ABc, AbC, Abc, aBC, aBc, abC, abc).\n- **Etapa 2:** As proporções fenotípicas decompõem-se no binômio (3+1)^3 = 27/64 + 9/64 + 9/64 + 9/64 + 3/64 + 3/64 + 3/64 + 1/64 = 64/64, comprovando que a soma probabilística de todos os eventos é rigorosamente igual a 1 (100%)."
    },
    {
        "enunciado": "Dois indivíduos heterozigotos para o traço falciforme (HbA/HbS) decidem ter 3 filhos. Qual é a probabilidade exata de que tenham exatamente 2 filhos portadores assintomáticos do traço (HbA/HbS) e 1 filho saudável não portador (HbA/HbA), em qualquer ordem de nascimento?",
        "alts": {
            "a": "3/16 (18,75%).",
            "b": "6/64 (~9,38%).",
            "c": "12/64 (~18,75%).",
            "d": "27/64 (~42,19%).",
            "e": "1/8 (12,5%)."
        },
        "gab": "A",
        "res": "A resolução utiliza a distribuição binomial para eventos com probabilidades específicas.\n- **Etapa 1:** No cruzamento HbA/HbS x HbA/HbS: P(HbA/HbS) = 2/4 = 1/2; P(HbA/HbA) = 1/4. Para uma família de 3 filhos com 2 portadores (p = 1/2) e 1 normal (q = 1/4), o número de sequências de nascimento possíveis é C(3, 1) = 3! / (2! 1!) = 3 arranjos.\n- **Etapa 2:** Aplicando o termo binomial: 3 x (1/2)^2 x (1/4) = 3 x (1/4) x (1/4) = 3/16 (18,75%)."
    },
    {
        "enunciado": "Em um caso de paternidade duvidosa, a mãe pertence ao grupo sanguíneo M (L^M L^M) e a criança pertence ao grupo MN (L^M L^N). Três homens são apontados como supostos pais: Homem 1 (grupo M: L^M L^M), Homem 2 (grupo N: L^N L^N) e Homem 3 (grupo MN: L^M L^N). Com base na herança codominante do sistema MN, o que se pode concluir com certeza?",
        "alts": {
            "a": "O Homem 1 é categoricamente excluído da paternidade, enquanto os Homens 2 e 3 permanecem como possíveis pais biológicos.",
            "b": "Apenas o Homem 1 pode ser o pai verdadeiro, pois transmite o alelo L^M dominante.",
            "c": "O Homem 2 é excluído porque não pode gerar filhos com antígeno M nas hemácias.",
            "d": "Todos os três homens podem ser os genitores biológicos em proporções idênticas.",
            "e": "A criança herdou ambos os alelos exclusivamente da mãe por partenogênese induzida."
        },
        "gab": "A",
        "res": "A análise alélica identifica o alelo paterno obrigatório.\n- **Etapa 1:** A criança possui genótipo L^M L^N; como a mãe é L^M L^M, ela forneceu obrigatoriamente o alelo L^M. Portanto, a criança herdou necessariamente o alelo L^N de seu pai biológico.\n- **Etapa 2:** O pai verdadeiro deve obrigatoriamente carregar pelo menos um alelo L^N. O Homem 1 (L^M L^M) só possui alelos L^M e não pode ser o pai; os Homens 2 (L^N L^N) e 3 (L^M L^N) possuem o alelo L^N e continuam inclusos na investigação."
    },
    {
        "enunciado": "Considere o cruzamento entre dois tri-híbridos AaBbCc x AaBbCc. Qual é a probabilidade de surgir um indivíduo que seja homozigoto para os três pares de alelos (seja dominante ou recessivo em cada par: por exemplo, AABBCC, AAbbcc, aabbcc, etc.)?",
        "alts": {
            "a": "1/8 (12,5%).",
            "b": "1/64 (~1,56%).",
            "c": "1/16 (6,25%).",
            "d": "1/4 (25%).",
            "e": "1/32 (~3,12%)."
        },
        "gab": "A",
        "res": "Calcula-se a probabilidade de homozigose em cada lócus e aplica-se a multiplicação independente.\n- **Etapa 1:** Em cada cruzamento monoíbrido (ex.: Aa x Aa), a probabilidade de homozigose (seja AA ou aa) é P(AA ou aa) = 1/4 + 1/4 = 2/4 = 1/2. O mesmo ocorre independentemente para o par B (P = 1/2) e para o par C (P = 1/2).\n- **Etapa 2:** Para que o indivíduo seja homozigoto simultaneamente nos três loci gênicos, multiplicam-se as três probabilidades: P = (1/2) x (1/2) x (1/2) = 1/8 (12,5%)."
    },
    {
        "enunciado": "A anemia falciforme é um modelo de pleiotropia que também ilustra a vantagem do heterozigoto em ecologia médica. Como a seleção natural atua diferentemente sobre os três genótipos (HbA/HbA, HbA/HbS e HbS/HbS) em áreas com alto risco de transmissão de malária?",
        "alts": {
            "a": "Os homozigotos HbA/HbA sofrem alta mortalidade por malária grave e os homozigotos HbS/HbS sofrem alta mortalidade por anemia falciforme, enquanto os heterozigotos sobrevivem melhor a ambas as ameaças.",
            "b": "Todos os três genótipos adquirem proteção imunológica idêntica sem qualquer alteração na taxa de sobrevida.",
            "c": "Os indivíduos HbA/HbA transmitem a malária por contato físico direto eliminando os outros dois grupos.",
            "d": "A malária destrói unicamente os indivíduos portadores do alelo HbS tornando a população 100% HbA/HbA.",
            "e": "A seleção natural inativa o gene da hemoglobina S nos heterozigotos transformando-o em DNA lixo."
        },
        "gab": "A",
        "res": "A sobredominância equilibra a frequência de alelos letais em populações expostas a patógenos.\n- **Etapa 1:** O homozigoto selvagem HbA/HbA tem hemácias normais que permitem a multiplicação rápida do Plasmodium falciparum, levando frequentemente à morte por malária grave; o homozigoto recessivo HbS/HbS sofre com crises crônicas de vaso-oclusão e infartos da anemia falciforme.\n- **Etapa 2:** O heterozigoto HbA/HbS possui hemácias que afoiçam sob hipóxia e eliminam o parasita precocemente no baço sem causar anemia grave; com maior aptidão adaptativa e taxa de reprodução, ele mantém ambos os alelos estáveis na população."
    },
    {
        "enunciado": "Em ervilhas, os genes para forma da semente (R/r), cor da semente (V/v) e altura da planta (D/d) segregam de forma independente. Uma planta de genótipo RrVvDd foi autofecundada. Em 640 descendentes cultivados em estufa, quantas plantas com fenótipo rugoso, verde e anão (triplo-recessivo) são estatisticamente esperadas?",
        "alts": {
            "a": "10 plantas.",
            "b": "20 plantas.",
            "c": "40 plantas.",
            "d": "80 plantas.",
            "e": "5 plantas."
        },
        "gab": "A",
        "res": "A probabilidade do triplo-recessivo deriva do produto de cada probabilidade monoíbrida.\n- **Etapa 1:** A autofecundação RrVvDd x RrVvDd gera P(rr) = 1/4; P(vv) = 1/4; P(dd) = 1/4. Pela regra do E, a probabilidade do fenótipo triplo-recessivo (rr vv dd) é P = (1/4) x (1/4) x (1/4) = 1/64.\n- **Etapa 2:** Aplicando a fração de 1/64 sobre o total de 640 descendentes: (1/64) x 640 = 10 plantas rugosas, verdes e anãs."
    },
    {
        "enunciado": "Um geneticista estuda duas linhagens de camundongos que diferem em dois caracteres independentes: pelagem preta (B) vs marrom (b), e orelha ereta (E) vs orelha caída (e). Do cruzamento entre dois animais duplo-heterozigotos BbEe x BbEe nasceram 160 filhotes. Quantos filhotes com pelagem preta e orelha caída são esperados?",
        "alts": {
            "a": "30 filhotes.",
            "b": "90 filhotes.",
            "c": "10 filhotes.",
            "d": "60 filhotes.",
            "e": "40 filhotes."
        },
        "gab": "A",
        "res": "A proporção diíbrida calcula classes dominantes combinadas a recessivas.\n- **Etapa 1:** Pelo cruzamento BbEe x BbEe, o fenótipo pelagem preta e orelha caída corresponde à classe B_ ee, cuja frequência teórica no quadro diíbrido clássico é de 3/16 (ou seja, 3/4 dominante para cor x 1/4 recessivo para orelha).\n- **Etapa 2:** Multiplicando a fração de 3/16 pelo total de 160 filhotes nascidos na colônia: (3/16) x 160 = 30 filhotes pretos de orelha caída."
    },
    {
        "enunciado": "Na Síndrome de Marfan, uma mutação heterozigota no gene FBN1 pode manifestar-se por aracnodactilia (dedos longos e delgados), escoliose, luxação do cristalino e dilatação aneurismática da raiz da artéria aorta. Por que esse quadro é diagnosticado como pleiotropia e não como herança poligênica?",
        "alts": {
            "a": "Porque todos os múltiplos sintomas clínicos derivam da alteração primária de uma única proteína (fibrilina-1) expressa em diversos órgãos que contêm tecido conjuntivo elástico.",
            "b": "Porque a síndrome é causada pela soma aditiva de 50 genes anômalos em cromossomos diferentes.",
            "c": "Porque o gene da fibrilina-1 só é expresso em células musculares estriadas cardíacas.",
            "d": "Porque a síndrome resulta de uma infecção bacteriana congênita adquirida no canal de parto.",
            "e": "Porque os sintomas manifestam-se apenas após a senescência reprodutiva sem envolvimento do DNA."
        },
        "gab": "A",
        "res": "A pleiotropia se define por uma etiologia monogênica com repercussões sistêmicas amplas.\n- **Etapa 1:** Na herança poligênica, vários genes somam pequenos efeitos para construir um único fenótipo (como altura ou pigmentação da pele); na Síndrome de Marfan, ocorre exatamente o oposto: um único gene mutante afeta a síntese da fibrilina-1.\n- **Etapa 2:** Como a fibrilina-1 é um elemento estrutural das microfibrilas do tecido elástico presente na parede da aorta, nos ligamentos dos dedos e no ligamento suspensor da lente ocular, sua carência compromete mecanicamente múltiplos sistemas distantes (pleiotropia)."
    },
    {
        "enunciado": "Um homem heterozigoto para três pares de genes autossômicos independentes com dominância completa (AaBbCc) é cruzado com uma mulher triplo-homozigota recessiva (aabbcc). Em uma progênie de 400 descendentes, quantos indivíduos com o fenótipo dominante em exatamente dois caracteres (e recessivo no terceiro) são esperados?",
        "alts": {
            "a": "150 indivíduos.",
            "b": "50 indivíduos.",
            "c": "200 indivíduos.",
            "d": "100 indivíduos.",
            "e": "75 indivíduos."
        },
        "gab": "A",
        "res": "O cruzamento-teste triíbrido gera 8 classes fenotípicas equiprováveis.\n- **Etapa 1:** O cruzamento AaBbCc x aabbcc produz 8 tipos de genótipos na proporção de 1/8 cada: ABC, ABc, AbC, Abc, aBC, aBc, abC, abc. Os indivíduos que possuem fenótipo dominante em exatamente dois caracteres são as classes ABc, AbC e aBC (3 classes).\n- **Etapa 2:** Cada uma dessas classes tem probabilidade de 1/8. A probabilidade combinada é 1/8 + 1/8 + 1/8 = 3/8. Aplicando sobre a população de 400 descendentes: (3/8) x 400 = 150 indivíduos."
    },
    {
        "enunciado": "Ao cruzar duas linhagens puras de porquinhos-da-índia, uma com pelo preto e liso (PPaa) e outra com pelo branco e áspero (ppAA), obteve-se F1 100% preto e áspero (PpAa). Se os animais de F1 forem cruzados entre si, qual fração da geração F2 terá o mesmo genótipo dos animais de F1?",
        "alts": {
            "a": "4/16 (ou 1/4 = 25%).",
            "b": "9/16 (56,25%).",
            "c": "1/16 (6,25%).",
            "d": "2/16 (12,5%).",
            "e": "8/16 (50%)."
        },
        "gab": "A",
        "res": "A frequência de um genótipo específico no diibridismo é calculada pelo produto dos monohibridismos.\n- **Etapa 1:** O genótipo de F1 é duplo-heterozigoto (PpAa). No cruzamento PpAa x PpAa, para o par P, a probabilidade de nascer heterozigoto (Pp) é de 2/4 (1/2); para o par A, a probabilidade de nascer heterozigoto (Aa) também é de 2/4 (1/2).\n- **Etapa 2:** Pela regra da multiplicação de eventos independentes: P(PpAa) = P(Pp) x P(Aa) = (2/4) x (2/4) = 4/16 = 1/4 (25%)."
    },
    {
        "enunciado": "Dois genes autossômicos A e B segregam de forma independente. Uma fêmea de genótipo AaBb foi submetida a um cruzamento-teste com um macho aabb. Se esses dois genes estivessem em ligação gênica absoluta no mesmo cromossomo (sem permutação), em vez de estarem em cromossomos homólogos diferentes, como a proporção dos descendentes diferiria do esperado pela Segunda Lei de Mendel?",
        "alts": {
            "a": "Em vez de produzir 4 classes fenotípicas em proporções de 1:1:1:1 (25% cada), produziria apenas 2 classes fenotípicas parentais (50% cada), com ausência total de recombinantes.",
            "b": "Produziria a clássica proporção diíbrida de 9:3:3:1 em todas as ninhadas.",
            "c": "Todos os descendentes seriam duplo-recessivos aabb devido à perda meiótica do cromossomo maternal.",
            "d": "A descendência seria inviável morrendo durante a gastrulação por inativação dos centrômeros.",
            "e": "A proporção fenotípica seria de 3 dominantes para 1 recessivo em relação ao gene A unicamente."
        },
        "gab": "A",
        "res": "A ligação gênica altera drasticamente a proporção dos gametas formados.\n- **Etapa 1:** Pela Segunda Lei (genes em cromossomos diferentes), o diíbrido AaBb forma 4 gametas em proporções rigorosamente iguais (25% AB, 25% Ab, 25% aB, 25% ab), gerando 4 fenótipos na proporção 1:1:1:1 com o genitor recessivo.\n- **Etapa 2:** Com ligação gênica absoluta no mesmo cromossomo, os alelos viajam juntos sem segregação independente; o indivíduo forma apenas os dois tipos de gametas parentais (por exemplo, 50% AB e 50% ab), resultando em apenas 2 classes fenotípicas (50% e 50%) e provando a quebra da Segunda Lei."
    },
    {
        "enunciado": "A neurofibromatose tipo 1 (NF1) apresenta expressividade variável que depende de genes modificadores secundários e do microambiente tecidual. Qual distinção biológica separa expressividade variável de penetrância incompleta em um exame genético clínico?",
        "alts": {
            "a": "A penetrância é um conceito populacional binário (a pessoa manifesta ou não a condição clínica); a expressividade é um conceito individual qualitativo e quantitativo (grau ou gravidade dos sintomas entre os acometidos).",
            "b": "A penetrância ocorre apenas em homens e a expressividade é exclusiva de mulheres portadoras.",
            "c": "A penetrância depende de mutações mitocondriais e a expressividade decorre da alimentação com carboidratos.",
            "d": "A expressividade é fixa em 100% para todas as doenças genéticas conhecidas pela medicina.",
            "e": "Não há distinção clínica, sendo termos médicos perfeitamente equivalentes para albinismo."
        },
        "gab": "A",
        "res": "Os dois conceitos avaliam parâmetros distintos da manifestação gênica.\n- **Etapa 1:** Penetrância incompleta indica que parte dos portadores do alelo patológico é fenotipicamente normal (traço de tudo ou nada: percentual de indivíduos que expressam o fenótipo).\n- **Etapa 2:** Expressividade variável ocorre entre aqueles indivíduos que expressam a doença, descrevendo o espectro contínuo de intensidade, sintomas e severidade do quadro patológico (gradação de intensidade)."
    },
    {
        "enunciado": "Ao estudar o cruzamento diíbrido clássico de Mendel em Pisum sativum (VvRr x VvRr), um pesquisador colheu 1.600 sementes na geração F2. Quantas sementes com fenótipo recombinante (combinações fenotípicas não presentes nas linhagens parentais puras originais VVRR e vvrr) são esperadas?",
        "alts": {
            "a": "600 sementes recombinantes (300 amarelas-rugosas e 300 verdes-lisas).",
            "b": "900 sementes duplo-dominantes com aspecto amarelo e liso.",
            "c": "100 sementes duplo-recessivas verdes e rugosas viáveis.",
            "d": "800 sementes com caracteres híbridos de cor intermediária.",
            "e": "200 sementes com cotilédones desprovidos de pigmentação."
        },
        "gab": "A",
        "res": "A geração F2 gera tipos parentais e tipos recombinantes em proporções exatas.\n- **Etapa 1:** As linhagens parentais originais puras eram Amarela-Lisa (VVRR) e Verde-Rugosa (vvrr). Na geração F2, as classes fenotípicas recombinantes (novas combinações) são Amarela-Rugosa (V_ rr, fração 3/16) e Verde-Lisa (vv R_, fração 3/16). A soma das frações recombinantes é 3/16 + 3/16 = 6/16 (ou 3/8).\n- **Etapa 2:** Aplicando a fração de 6/16 sobre a amostragem de 1.600 sementes: (6/16) x 1.600 = 600 sementes recombinantes (300 amarelas-rugosas e 300 verdes-lisas)."
    }
]

target_gabs = [
    'A', 'B', 'C', 'D', 'E', 'B', 'A', 'C', 'E', 'D',
    'C', 'A', 'D', 'B', 'E', 'D', 'C', 'B', 'E', 'A',
    'B', 'E', 'A', 'D', 'C', 'E', 'B', 'D', 'A', 'C',
    'D', 'C', 'E', 'A', 'B', 'A', 'D', 'E', 'C', 'B',
    'C', 'B', 'A', 'E', 'D', 'B', 'D', 'C', 'A', 'E',
    'E', 'D', 'B', 'C', 'A', 'E', 'A', 'C', 'D', 'B'
]

def balancear_questoes():
    for idx, q in enumerate(questoes):
        desired = target_gabs[idx]
        current = q["gab"]
        if current != desired:
            c_low = current.lower()
            d_low = desired.lower()
            q["alts"][c_low], q["alts"][d_low] = q["alts"][d_low], q["alts"][c_low]
            q["gab"] = desired

def gerar_markdown():
    balancear_questoes()
    linhas = []
    linhas.append("---")
    linhas.append('série: "Ensino Médio"')
    linhas.append('disciplina: "Biologia"')
    linhas.append('objeto_de_conhecimento: "Genética II: Segunda Lei de Mendel (Segregação Independente), Cruzamento Diíbrido, Dominância Incompleta, Codominância, Penetrância e Pleiotropia"')
    linhas.append('ebook_fonte: "em-bio-c42-obj1-genetica-segunda-lei-interacoes-alelicas.md"')
    linhas.append('habilidades: "EM13CNT202, EM13CNT208"')
    linhas.append('total_exercicios: 60')
    linhas.append('distribuicao:')
    linhas.append('  basico: 20')
    linhas.append('  intermediario: 20')
    linhas.append('  dificil: 20')
    linhas.append("---")
    linhas.append("")
    linhas.append("# Lista de Exercícios: Genética II — Segunda Lei de Mendel e Variações da Dominância")
    linhas.append("")

    for idx, q in enumerate(questoes, 1):
        if idx == 1:
            linhas.append("## Nível Básico (Questões 1-20)")
            linhas.append("")
        elif idx == 21:
            linhas.append("## Nível Intermediário (Questões 21-40)")
            linhas.append("")
        elif idx == 41:
            linhas.append("## Nível Difícil (Questões 41-60)")
            linhas.append("")

        dif = "basico" if idx <= 20 else ("intermediario" if idx <= 40 else "dificil")
        hab = "EM13CNT202" if idx % 2 != 0 else "EM13CNT208"

        linhas.append(f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: {dif} | objeto: genetica-segunda-lei-interacoes-alelicas -->")
        linhas.append(f"### Questão {idx}")
        linhas.append("")
        linhas.append(q["enunciado"])
        linhas.append("")
        for letra in ["a", "b", "c", "d", "e"]:
            linhas.append(f"{letra}) {q['alts'][letra]}")
        linhas.append("")
        linhas.append(f"**Gabarito:** {q['gab']}")
        if idx <= 40:
            linhas.append(f"**Resolução:** {q['res']}")
        else:
            linhas.append("**Resolução Detalhada:**")
            linhas.append(q["res"])
        linhas.append("")

    linhas.append("## Referências")
    linhas.append("")
    linhas.append("1. ALLISON, Anthony C. Protection afforded by sickle-cell trait against subtertian malarial infection. *British Medical Journal*, v. 1, n. 4857, p. 290-294, 1954.")
    linhas.append("2. BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.")
    linhas.append("3. GRIFFITHS, Anthony J. F. et al. *Introdução à Genética*. 11. ed. Rio de Janeiro: Guanabara Koogan, 2016.")
    linhas.append("4. KLUG, William S. et al. *Conceitos de Genética*. 11. ed. Porto Alegre: Artmed, 2020.")
    linhas.append("5. NUSSBAUM, Robert L.; MCINNES, Roderick R.; WILLARD, Huntington F. *Thompson & Thompson: Genética Médica*. 8. ed. Rio de Janeiro: Elsevier, 2016.")
    linhas.append("6. PIERCE, Benjamin A. *Genética: um enfoque conceitual*. 5. ed. Rio de Janeiro: Guanabara Koogan, 2016.")

    return "\n".join(linhas)

if __name__ == "__main__":
    caminho_base = os.path.dirname(os.path.abspath(__file__))
    draft_path = os.path.join(caminho_base, "temp_draft_bio_em_c42.md")
    dest_path = os.path.join(
        caminho_base,
        "content", "medio", "volume-unico", "biologia",
        "cap-42-genetica-segunda-lei-interacoes-alelicas", "ebooks",
        "em-bio-c42-obj1-genetica-segunda-lei-interacoes-alelicas-exercicios.md"
    )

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
        print("[SUCESSO] Capítulo 42 homologado com Exit Code 0!")
    else:
        print(f"[FALHA] Validador retornou código {res.returncode}")
        sys.exit(res.returncode)

# -*- coding: utf-8 -*-
"""
Script de Geração e Homologação - Biologia Ensino Médio
Capítulo 49: Engenharia Genética - DNA Recombinante, PCR e Sequenciamento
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
        "enunciado": "As enzimas de restrição (endonucleases de restrição) atuam na manipulação genética com a função primordial de:",
        "correta": "Reconhecer sequências palindrômicas específicas de nucleotídeos e cortar a dupla-fita de DNA.",
        "distratores": [
            "Ligar covalentemente fragmentos de RNA mensageiro aos ribossomos citoplasmáticos.",
            "Desnaturar as pontes de hidrogênio em temperaturas superiores a noventa graus Celsius.",
            "Sintetizar nucleotídeos de adenina para constituir a cauda poli-A celular.",
            "Polimerizar cadeias proteicas a partir de aminoácidos ativados no citosol."
        ],
        "res": "As endonucleases de restrição funcionam como 'tesouras moleculares', identificando sequências nucleotídicas simétricas específicas (palíndromos) e quebrando ligações fosfodiéster."
    },
    {
        "enunciado": "Na tecnologia do DNA recombinante, a enzima utilizada para selar as descontinuidades e unir covalentemente o gene ao plasmídeo é a:",
        "correta": "DNA ligase, que estabelece ligações fosfodiéster entre as extremidades dos fragmentos.",
        "distratores": [
            "Taq polimerase, que sintetiza primers de RNA na fita descontínua.",
            "Topoisomerase, que remove as bases nitrogenadas incompatíveis.",
            "Transcriptase reversa, que degrada o DNA complementar residual.",
            "RNA polimerase III, que corta os telômeros do vetor de clonagem."
        ],
        "res": "A DNA ligase reconstitui a continuidade covalente da molécula, unindo o grupo 5'-fosfato ao 3'-OH adjacente por meio de ligações fosfodiéster."
    },
    {
        "enunciado": "Os plasmídeos bacterianos são amplamente empregados como vetores de clonagem porque apresentam como característica:",
        "correta": "Moléculas circulares de DNA extracromossômico capazes de replicação autônoma na bactéria.",
        "distratores": [
            "Fitas lineares de RNA mensageiro que codificam exclusivamente proteínas da cápsula.",
            "Fragmentos de proteínas virais que destroem a parede de peptidoglicano.",
            "Estruturas lipídicas que aceleram a meiose no interior de bactérias gram-positivas.",
            "Cromossomos nucleares gigantes contendo telômeros altamente repetitivos."
        ],
        "res": "Plasmídeos são pequenos DNAs circulares dispersos no citoplasma bacteriano que se duplicam independentemente do cromossomo principal graças à sua própria origem de replicação (ori)."
    },
    {
        "enunciado": "Qual é a propriedade fundamental de uma sequência palindrômica no DNA reconhecida por uma enzima de restrição?",
        "correta": "Apresenta a mesma ordem de bases em ambas as fitas quando lidas na direção 5' para 3'.",
        "distratores": [
            "Contém apenas pares de adenina e timina unidos por três pontes de hidrogênio.",
            "Apresenta ausência completa de pontes fosfodiéster em sua estrutura primária.",
            "É formada exclusivamente por nucleotídeos de uracila metilada no carbono dois.",
            "Muda espontaneamente de conformação dextrógira para levógira a cada ciclo mitótico."
        ],
        "res": "Uma sequência é dita palindrômica quando a leitura 5'->3' na fita superior é idêntica à leitura 5'->3' na fita complementar (por exemplo, 5'-GAATTC-3' e 3'-CTTAAG-5')."
    },
    {
        "enunciado": "A reação em cadeia da polimerase (PCR) tem como finalidade principal:",
        "correta": "Amplificar exponencialmente uma sequência específica de DNA in vitro a partir de quantidades mínimas.",
        "distratores": [
            "Traduzir moléculas de RNA mensageiro diretamente em proteínas no laboratório.",
            "Sequenciar todos os aminoácidos de uma cadeia polipeptídica desconhecida.",
            "Cristalizar ribossomos celulares para análise estrutural em microscopia óptica.",
            "Fundir células vegetais com plasmídeos animais sem utilizar tampão químico."
        ],
        "res": "A PCR permite produzir milhões de cópias de um fragmento de DNA específico a partir de ciclos sucessivos de variação térmica e polimerização enzimática."
    },
    {
        "enunciado": "Qual componente essencial da PCR confere estabilidade ao processo, permitindo que a enzima resista às altas temperaturas de desnaturação?",
        "correta": "Taq polimerase, uma enzima isolada da bactéria termófila Thermus aquaticus.",
        "distratores": [
            "DNA polimerase I humana purificada a partir de hemácias adultas.",
            "Spliceossomo bacteriano resistente a choques térmicos alcalinos.",
            "Peptidil-transferase fúngica ativada por íons de mercúrio bivalente.",
            "Helicase vegetal recombinante que dispensa o fornecimento de ATP."
        ],
        "res": "A Taq DNA polimerase suporta ciclos repetidos a 95°C sem se desbalancear termicamente, tornando desnecessária a reposição contínua de enzima a cada ciclo de PCR."
    },
    {
        "enunciado": "As três etapas fundamentais repetidas ciclicamente em um termociclador durante a PCR são:",
        "correta": "Desnaturação térmica, anelamento de primers e extensão pela polimerase.",
        "distratores": [
            "Transcrição gênica, processamento de íntrons e tradução ribossômica.",
            "Transcrição reversa, tradução citoplasmática e síntese de polipeptídeos.",
            "Metilação de citosinas, condensação da cromatina e clivagem por ligase.",
            "Eletroporação, centrifugação diferencial e liofilização proteica."
        ],
        "res": "Cada ciclo de PCR compreende: 1) desnaturação (~95°C) para separar as fitas; 2) anelamento (~55°C) para ligação dos iniciadores; 3) extensão (~72°C) para síntese do novo DNA."
    },
    {
        "enunciado": "Na técnica de eletroforese em gel de agarose, por qual motivo as moléculas de DNA migram em direção ao polo positivo (ânodo)?",
        "correta": "Porque o esqueleto fosfato confere carga elétrica líquida negativa ao DNA ao longo de toda a molécula.",
        "distratores": [
            "Porque as bases nitrogenadas purínicas possuem excesso de cargas elétricas positivas.",
            "Porque a agarose atrai magneticamente as pentoses desoxirriboses presentes na fita.",
            "Porque os primers de PCR convertem a molécula de DNA em um íon com carga neutra.",
            "Porque a presença de pontes de hidrogênio repele o polo positivo do aparelho de cuba."
        ],
        "res": "Os grupos fosfato ($PO_4^{3-}$) carregados negativamente distribuem-se uniformemente pela molécula de DNA, impulsionando sua migração em direção ao ânodo (polo positivo)."
    },
    {
        "enunciado": "Em uma corrida eletroforética em gel de agarose, qual fragmento de DNA se deslocará mais rapidamente e ficará mais próximo do polo positivo?",
        "correta": "O fragmento de menor peso molecular e menor tamanho em pares de bases.",
        "distratores": [
            "O fragmento de maior tamanho que possui maior quantidade de pontes dissulfeto.",
            "A molécula circular que não apresenta nenhuma sequência de nucleotídeos livres.",
            "O segmento contendo exclusivamente pares citosina-guanina hipermetilados.",
            "O fragmento que reteve todos os seus iniciadores de RNA não digeridos."
        ],
        "res": "A matriz porosa do gel de agarose funciona como uma peneira molecular: fragmentos menores enfrentam menor atrito estérico e viajam mais depressa que os maiores."
    },
    {
        "enunciado": "Para produzir uma proteína humana (como a insulina) em bactérias viáveis, os cientistas devem inserir no vetor de clonagem:",
        "correta": "Um segmento de cDNA (DNA complementar) obtido por transcrição reversa do RNAm maduro, livre de íntrons.",
        "distratores": [
            "O gene genômico humano contendo todos os seus íntrons e promotores nucleares.",
            "Apenas os íntrons humanos isolados para orientar o splicing bacteriano.",
            "Uma molécula de RNA transportador mutada com códons de parada terminais.",
            "Um cromossomo humano inteiro condensado em metáfase por centrifugação."
        ],
        "res": "Como as bactérias não realizam splicing por carecerem de spliceossomos, o gene inserido deve ser cDNA derivado do RNAm maduro, contendo apenas a sequência codificante contínua (éxons)."
    },
    {
        "enunciado": "A síntese laboratorial de moléculas de cDNA a partir de moldes de RNA mensageiro purificado é mediada pela enzima:",
        "correta": "Transcriptase reversa, uma DNA polimerase dependente de RNA.",
        "distratores": [
            "DNA ligase bacteriana ativada por altas concentrações de galactose.",
            "Amilase salivar modificada para hidrólise de ácidos nucleicos.",
            "Endonuclease EcoRI isolada de culturas virais patogênicas.",
            "Telomerase citoplasmática dependente de ribonucleosídeos trifosfatados."
        ],
        "res": "A transcriptase reversa (obtida de retrovírus) utiliza a informação de uma fita de RNA para sintetizar uma fita complementar de DNA, permitindo a construção de bibliotecas de cDNA."
    },
    {
        "enunciado": "No sistema de seleção azul-branco (blue-white screening), colônias bacterianas que incorporaram com sucesso o gene de interesse no vetor surgem como:",
        "correta": "Colônias brancas, devido à inativação insercional do gene lacZ que impede a clivagem do substrato X-gal.",
        "distratores": [
            "Colônias azuis brilhantes, pois a beta-galactosidase tem sua atividade multiplicada.",
            "Colônias invisíveis, pois as bactérias recombinantes perdem a parede de peptidoglicano.",
            "Colônias vermelhas, em razão da oxidação de pigmentos carotenoides de reserva.",
            "Colônias fluorescentes amarelas sob luz ultravioleta decorrente de GFP espontâneo."
        ],
        "res": "A clonagem no sítio múltiplo localiza-se no meio do gene lacZ. A inserção do DNA exógeno rompe a pauta de leitura do lacZ; a colônia não degrada X-gal e permanece branca."
    },
    {
        "enunciado": "O método de sequenciamento de DNA idealizado por Frederick Sanger baseia-se primordialmente no uso de:",
        "correta": "Didoxirribonucleotídeos (ddNTPs), que interrompem a síntese da cadeia por carecerem da hidroxila 3'-OH.",
        "distratores": [
            "Ribonucleotídeos de uracila metilada que aceleram a velocidade da forquilha.",
            "Anticorpos monoclonais fluorescentes que se ligam diretamente aos telômeros.",
            "Microscopia eletrônica de varredura que projeta a sombra de cada par de bases.",
            "Enzimas proteolíticas que quebram as ligações peptídicas entre as pentoses."
        ],
        "res": "Os ddNTPs possuem apenas um hidrogênio no carbono 3' (ausência de 3'-OH). Uma vez incorporados pela DNA polimerase, nenhuma nova ligação fosfodiéster pode ser formada, encerrando a fita."
    },
    {
        "enunciado": "Qual é a função do gene de resistência a antibiótico (como ampR para ampicilina) presente nos plasmídeos de clonagem?",
        "correta": "Servir como marcador de seleção, permitindo a sobrevivência apenas das bactérias que absorveram o plasmídeo.",
        "distratores": [
            "Impedir a degradação dos ribossomos bacterianos durante a etapa de aquecimento da PCR.",
            "Favorecer a transcrição de genes humanos pela indução térmica do tampão de corrida.",
            "Eliminar todas as pontes de hidrogênio entre as bases nitrogenadas do vetor circular.",
            "Facilitar a migração eletroforética das colônias recombinantes na cuba vertical."
        ],
        "res": "Ao cultivar as bactérias em meio com ampicilina, somente as células que receberam o vetor (portador de ampR) proliferam, eliminando as bactérias não transformadas."
    },
    {
        "enunciado": "A técnica de clonagem gênica molecular diferencia-se conceitualmente da clonagem de organismos inteiros (como a ovelha Dolly) porque:",
        "correta": "A clonagem gênica produz cópias de um fragmento isolado de DNA, enquanto a de organismos gera um indivíduo geneticamente idêntico.",
        "distratores": [
            "A clonagem gênica exige o transplante de núcleos para óvulos enucleados de fêmeas adultas.",
            "A clonagem de organismos não utiliza material genético celular, apenas citoplasma desvitalizado.",
            "A clonagem gênica só pode ser executada em organismos vegetais transgênicos de laboratório.",
            "A clonagem reprodutiva de animais dispensa a fecundação e a presença de cromossomos sexuais."
        ],
        "res": "A clonagem molecular é a replicação in vitro/in vivo de sequências específicas de DNA (genes); a clonagem reprodutiva envolve transferência nuclear para gerar um organismo completo."
    },
    {
        "enunciado": "As extremidades geradas por enzimas de restrição que deixam pequenas extensões de fita simples capazes de parear por complementaridade são chamadas:",
        "correta": "Extremidades coesivas (ou adesivas/sticky ends).",
        "distratores": [
            "Extremidades cegas (blunt ends) desfosforiladas.",
            "Extremidades teloméricas de replicação contínua.",
            "Extremidades promotoras de TATA box bacteriano.",
            "Extremidades ribossômicas de pareamento cruzado."
        ],
        "res": "O corte assimétrico no sítio palindrômico gera saliências de fita simples chamadas pontas coesivas ou 'pegajosas', que facilitam a hibridização estável antes da ação da ligase."
    },
    {
        "enunciado": "Um termociclador realiza a etapa de desnaturação na PCR a cerca de noventa e cinco graus Celsius com o objetivo físico de:",
        "correta": "Romper as ligações de hidrogênio entre as bases nitrogenadas, separando a dupla-hélice em duas fitas simples.",
        "distratores": [
            "Catalisar a união covalente fosfodiéster entre os desoxirribonucleotídeos livres.",
            "Ativar os fatores de iniciação ribossômica para permitir a tradução de novos peptídeos.",
            "Evaporar os solventes lipídicos que possam contaminar a cuba de eletroforese.",
            "Fundir os anéis aromáticos de purinas e pirimidinas em moléculas lineares de RNA."
        ],
        "res": "A alta temperatura desnatura a estrutura secundária da dupla-hélice, quebrando as interações fracas (pontes de H) sem clivar as ligações covalentes do esqueleto de açúcar-fosfato."
    },
    {
        "enunciado": "Na identificação de indivíduos por teste de DNA em investigações forenses e de paternidade, as regiões do genoma mais utilizadas são os:",
        "correta": "Microssatélites (STRs - Short Tandem Repeats), sequências curtas repetidas altamente polimórficas.",
        "distratores": [
            "Genes da hemoglobina fetal que apresentam código genético exclusivo em cada ser vivo.",
            "Íntrons da enzima RNA polimerase que possuem exatamente três pares de nucleotídeos.",
            "Éxons do complexo TATA box idênticos em todos os membros de uma mesma população.",
            "Promotores constitutivos da síntese de colágeno presentes nas células da epiderme."
        ],
        "res": "Os STRs variam amplamente em número de repetições entre os indivíduos da população humana, gerando um perfil de bandas único ('impressão digital genética') altamente discriminatório."
    },
    {
        "enunciado": "O método de transformação bacteriana que utiliza pulsos elétricos breves de alta voltagem para abrir poros transitórios na membrana celular é denominado:",
        "correta": "Eletroporação.",
        "distratores": [
            "Transdução viral lítica.",
            "Conjugação por pili sexual.",
            "Biobalística de tungstênio.",
            "Microinjeção pronuclear."
        ],
        "res": "A eletroporação cria microporos temporários na bicamada lipídica por meio de um campo elétrico, facilitando a penetração de plasmídeos recombinantes no citosol bacteriano."
    },
    {
        "enunciado": "Qual dos seguintes insumos NÃO é necessário adicionar em um tubo de reação de PCR convencional para amplificação de DNA?",
        "correta": "Ribonucleotídeos de uracila e enzima RNA primase celular.",
        "distratores": [
            "Pares de primers sintéticos específicos de fita simples de DNA.",
            "Enzima Taq DNA polimerase termoestável.",
            "Os quatro desoxirribonucleotídeos trifosfatados (dATP, dCTP, dGTP, dTTP).",
            "Tampão químico apropriado contendo íons de magnésio (Mg2+)."
        ],
        "res": "Na PCR, os iniciadores (primers) são oligonucleotídeos sintéticos de DNA, e a Taq polimerase sintetiza DNA; logo, uracila e primase não participam da reação."
    },

    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40) — 2 passos cognitivos
    # =========================================================================
    {
        "enunciado": "Um pesquisador deseja clonar um fragmento de DNA em um plasmídeo. Ele digere tanto o inserto quanto o vetor com a enzima EcoRI (que gera pontas coesivas) e incuba com DNA ligase. Por que essa estratégia garante a união precisa?",
        "correta": "Porque as extremidades coesivas geradas em ambas as moléculas são perfeitamente complementares e pareiam por pontes de hidrogênio antes da ligação covalente.",
        "distratores": [
            "Porque a enzima EcoRI sintetiza pontes de hidrogênio permanentes que dispensam o uso de ATP.",
            "Porque o plasmídeo perde sua resistência a antibióticos ao ser digerido por endonucleases.",
            "Porque o inserto assume uma conformação circular fechada que bloqueia a ação de exonucleases.",
            "Porque as duas moléculas se fundem por forças eletrostáticas nas regiões dos telômeros bacterianos."
        ],
        "res": "O corte com a mesma enzima deixa pontas simples idênticas e antiparalelas nas duas moléculas (5'-AATT-3'), que se unem por complementaridade de bases, permitindo que a ligase sele as fitas."
    },
    {
        "enunciado": "Quantas cópias de uma molécula de DNA alvo serão produzidas teoricamente a partir de uma única molécula dupla-fita inicial após 5 ciclos completos de PCR?",
        "correta": "32 cópias da sequência, seguindo a cinética de amplificação exponencial de 2 elevado a quinta potência.",
        "distratores": [
            "10 cópias da sequência, decorrentes da adição linear de duas moléculas por ciclo térmico.",
            "64 cópias da sequência, em virtude da duplicação concomitante de primers não utilizados.",
            "16 cópias da sequência, pois a primeira rodada não produz nenhuma fita completa.",
            "25 cópias da sequência, correspondentes ao produto do número de ciclos por cinco bases."
        ],
        "res": "O rendimento teórico da PCR é exponencial: $N_f = N_0 \times 2^n$. Para $N_0 = 1$ e $n = 5$ ciclos, temos $1 \times 2^5 = 32$ moléculas."
    },
    {
        "enunciado": "Em um teste de paternidade por eletroforese de STRs, uma criança apresenta uma banda de 18 repetições e outra de 24 repetições para um determinado loco. A mãe apresenta bandas 14 e 18. O que se espera encontrar no perfil do verdadeiro pai biológico para esse loco?",
        "correta": "Obrigatoriamente uma banda com o alelo de 24 repetições, que a criança necessariamente herdou por via paterna.",
        "distratores": [
            "Obrigatoriamente uma banda com 18 repetições idêntica ao alelo recebido da mãe.",
            "Apenas bandas com 14 repetições, confirmando a herança materna compartilhada.",
            "Ausência total de bandas nesse loco em decorrência de inativação cromossômica.",
            "Bandas de 14 e 18 repetições com intensidade luminosa duplicada sob luz UV."
        ],
        "res": "A criança recebeu o alelo 18 da mãe biológica (já que a mãe é 14/18). Consequentemente, o alelo 24 deve ter vindo compulsoriamente do pai genético."
    },
    {
        "enunciado": "Uma enzima de restrição reconhece a sequência hexanucleotídica 5'-GAATTC-3'. Em um genoma hipotético com proporções iguais das quatro bases (25% cada), qual é a frequência estatística esperada de encontro desse sítio de restrição ao acaso?",
        "correta": "Uma vez a cada 4.096 pares de bases (calculada por quatro elevado à sexta potência).",
        "distratores": [
            "Uma vez a cada 256 pares de bases (calculada por quatro elevado à quarta potência).",
            "Uma vez a cada 1.024 pares de bases (calculada por quatro elevado à quinta potência).",
            "Uma vez a cada 64 pares de bases (calculada por quatro elevado à terceira potência).",
            "Uma vez a cada 16.384 pares de bases (calculada por quatro elevado à sétima potência)."
        ],
        "res": "A probabilidade de qualquer base específica é 1/4. Para uma sequência de 6 bases específicas independentes: $(1/4)^6 = 1/4096$. Logo, espera-se 1 sítio a cada 4.096 pb."
    },
    {
        "enunciado": "Ao analisar um plasmídeo circular de 4.000 pares de bases digerido com uma enzima de restrição que possui exatamente dois sítios de clivagem, quantos fragmentos serão observados na eletroforese em gel de agarose?",
        "correta": "Dois fragmentos lineares de DNA, cuja soma dos tamanhos totaliza os 4.000 pares de bases do plasmídeo original.",
        "distratores": [
            "Três fragmentos distintos, pois cada corte divide uma extremidade em duas partes desiguais.",
            "Um único fragmento de 4.000 pares de bases que apenas perdeu seu superenrolamento nativo.",
            "Quatro fragmentos lineares decorrentes da separação das fitas simples complementares.",
            "Nenhum fragmento visível, pois moléculas circulares não conseguem penetrar na malha do gel."
        ],
        "res": "Em uma molécula de DNA circular fechada, 2 cortes produzem exatamente 2 fragmentos lineares (o número de fragmentos é igual ao número de sítios de corte)."
    },
    {
        "enunciado": "Se a mesma molécula de DNA do caso anterior fosse linear e apresentasse exatamente dois sítios de corte para essa mesma enzima, quantos fragmentos seriam gerados?",
        "correta": "Três fragmentos lineares de DNA (o número de fragmentos gerados em moléculas lineares é n + 1).",
        "distratores": [
            "Dois fragmentos lineares, pois o número de fragmentos independe da geometria do DNA.",
            "Quatro fragmentos de tamanhos idênticos com bandas sobrepostas na eletroforese.",
            "Um único fragmento correspondente ao maior intervalo entre os dois promotores.",
            "Cinco fragmentos resultantes da excisão obrigatória das sequências de primers."
        ],
        "res": "Em moléculas de DNA linear, $n$ cortes geram sempre $n + 1$ fragmentos. Dois cortes dividem a fita linear em 3 pedaços."
    },
    {
        "enunciado": "A principal limitação biológica da utilização de bibliotecas genômicas convencionais para a produção de proteínas humanas em bactérias recombinantes é:",
        "correta": "A presença de íntrons nos genes genômicos eucarióticos, que as bactérias são incapazes de remover por splicing.",
        "distratores": [
            "A degeneração do código genético bacteriano que impede o pareamento códon-anticódon.",
            "A ausência de ribossomos funcionais no citosol das linhagens de Escherichia coli.",
            "A incapacidade bacteriana de sintetizar ligações peptídicas entre aminoácidos polares.",
            "A toxicidade inerente das bases adenina e citosina para o metabolismo procariótico."
        ],
        "res": "Procariontes não realizam processamento de pré-RNAm (não possuem spliceossomos). Se um gene genômico com íntrons for inserido, os íntrons serão traduzidos, gerando proteínas aberrantes."
    },
    {
        "enunciado": "Na técnica de sequenciamento automatizado por eletroforese capilar (método de Sanger moderno), como os quatro tipos de nucleotídeos terminadores são diferenciados pelo detector a laser?",
        "correta": "Cada um dos quatro ddNTPs é marcado com um fluoróforo distinto que emite luz em um comprimento de onda característico.",
        "distratores": [
            "Pelo peso molecular dos isótopos radioativos de urânio incorporados em suas pontas 5'.",
            "Pelo campo magnético induzido pela presença de pontes dissulfeto nas purinas.",
            "Pela velocidade de absorção de luz ultravioleta nos sítios catalíticos do capilar.",
            "Pelo número de radicais sulfato adicionados covalentemente a cada anel de pentose."
        ],
        "res": "No método moderno com corantes de terminação (dye-terminators), cada ddNTP (ddATP, ddCTP, ddGTP, ddTTP) carrega um marcador fluorescente com cor de emissão única lida por fluorescência a laser."
    },
    {
        "enunciado": "A temperatura de anelamento em uma reação de PCR deve ser calibrada cuidadosamente para cada par de primers com base em:",
        "correta": "Sua temperatura de fusão (Tm), dependente do comprimento do iniciador e do percentual de bases G-C.",
        "distratores": [
            "O tamanho em pares de quilobases do genoma nuclear completo da espécie analisada.",
            "A concentração de oxigênio dissolvido no interior do termociclador durante a noite.",
            "O número de ribossomos ativos presentes no tampão antes do início da reação.",
            "A taxa de respiração celular observada no tecido de origem da amostra biológica."
        ],
        "res": "A Tm reflete a estabilidade do pareamento primer-molde (pares G-C possuem 3 pontes de H e aumentam a Tm). A temperatura de anelamento é ajustada cerca de 5°C abaixo da Tm dos iniciadores."
    },
    {
        "enunciado": "Em um gel de eletroforese de DNA, a adição de brometo de etídio ou de corantes fluorescentes intercalantes visa:",
        "correta": "Intercalar-se entre os pares de bases nitrogenadas e emitir fluorescência visível sob incidência de radiação UV.",
        "distratores": [
            "Fornecer carga elétrica positiva aos fragmentos para acelerar sua descida no gel.",
            "Desnaturar a dupla-hélice para transformar as bandas em fitas simples purificadas.",
            "Clivar covalentemente os fragmentos que possuem mais de dez mil pares de bases.",
            "Estimular a polimerização da agarose durante a aplicação da voltagem contínua."
        ],
        "res": "Agentes intercalantes inserem-se entre as bases empilhadas da dupla-fita e absorvem luz ultravioleta, reemitindo-a como fluorescência que torna as bandas de DNA visíveis."
    },
    {
        "enunciado": "A tecnologia do DNA recombinante viabilizou a síntese de vacinas de subunidade seguras, como a vacina contra a Hepatite B. Essa produção envolve:",
        "correta": "A clonagem e expressão do gene do antígeno de superfície viral (HBsAg) em leveduras ou bactérias, purificando apenas a proteína.",
        "distratores": [
            "A injeção do genoma viral completo e ativo diretamente na corrente sanguínea de pacientes.",
            "A irradiação do vírus com raios gama seguida de centrifugação com sais de mercúrio.",
            "O uso de enzimas de restrição para desativar todos os linfócitos T do receptor vacinal.",
            "A fusão forçada de células hepáticas humanas com plasmídeos oncogênicos vegetais."
        ],
        "res": "Insere-se o gene codificante do antígeno viral em vetores e expressa-se em leveduras (*Saccharomyces cerevisiae*); a proteína é purificada e aplicada, conferindo imunidade sem risco infeccioso."
    },
    {
        "enunciado": "A bactéria Agrobacterium tumefaciens é amplamente empregada na biotecnologia vegetal como vetor natural de transformação porque:",
        "correta": "Possui o plasmídeo Ti, cujo segmento T-DNA transfere-se naturalmente e se integra ao genoma da célula vegetal.",
        "distratores": [
            "Produz grandes quantidades de insulina que aceleram a fotossíntese nas folhas.",
            "Bloqueia a meiose em plantas com sementes, tornando-as resistentes a geadas intensas.",
            "Elimina a parede celulósica das raízes por clivagem de ligações peptídicas esterificadas.",
            "Inibe o crescimento de qualquer erva daninha ao liberar toxinas proteicas no solo."
        ],
        "res": "O plasmídeo indutor de tumor (Ti) de *A. tumefaciens* possui a região T-DNA, que é transferida para o núcleo da planta e incorporada ao cromossomo, permitindo a inserção de transgenes de interesse."
    },
    {
        "enunciado": "Durante uma PCR, o que ocorreria se a temperatura de anelamento fosse fixada em um valor excessivamente alto, muito acima da Tm dos primers?",
        "correta": "Os primers não conseguiriam hibridizar com a fita molde de DNA e nenhum produto de amplificação seria formado.",
        "distratores": [
            "Os primers se ligariam de forma inespecífica a múltiplas regiões não desejadas do genoma.",
            "A enzima Taq polimerase sofreria desnaturação irreversível durante a fase de síntese.",
            "Ocorreriam centenas de mutações por inserção de uracila na cadeia polipeptídica.",
            "A fita de DNA se degradaria em desoxirribonucleotídeos livres por ebulição do tampão."
        ],
        "res": "Temperaturas de anelamento acima da Tm desestabilizam as pontes de hidrogênio entre primer e molde, impedindo o pareamento e resultando em ausência total de amplificação."
    },
    {
        "enunciado": "Por outro lado, se a temperatura de anelamento for configurada muito abaixo da Tm ideal dos iniciadores, o resultado mais provável é:",
        "correta": "O surgimento de bandas inespecíficas no gel devido ao pareamento errôneo dos primers em regiões com complementaridade parcial.",
        "distratores": [
            "A inibição permanente da atividade exonucleásica dos tampões de eletroforese.",
            "A duplicação semiconservativa exclusiva dos fragmentos de Okazaki menores.",
            "A perda total de fluorescência do brometo de etídio na cuba de corrida.",
            "A conversão do termociclador em uma câmara de centrifugação diferencial."
        ],
        "res": "Temperaturas muito baixas reduzem a estringência da reação, permitindo que os primers se liguem a sequências com pareamento imperfeito e gerem produtos inespecíficos."
    },
    {
        "enunciado": "No contexto da genômica forense, o banco de dados CODIS (Combined DNA Index System) padronizou a análise de múltiplos locos de STRs para que:",
        "correta": "A probabilidade de dois indivíduos não aparentados compartilharem o mesmo perfil genético seja virtualmente nula.",
        "distratores": [
            "Seja possível identificar a cor exata dos olhos e a altura de qualquer pessoa com uma única gota de sangue.",
            "O perfil genético possa ser convertido em moléculas funcionais de RNA mensageiro retrotranscrito.",
            "A polícia consiga prever quais indivíduos cometerão delitos com base em marcadores comportamentais.",
            "O sequenciamento substitua a necessidade de coleta de provas materiais na cena de crimes."
        ],
        "res": "Ao combinar 13 ou mais locos de STRs independentes, a probabilidade conjunta de coincidência ao acaso cai para menos de uma em trilhões, garantindo altíssimo poder discriminatório."
    },
    {
        "enunciado": "Qual é a função do tampão de carga (loading buffer) adicionado às amostras de DNA antes de aplicá-las nos poços do gel de eletroforese?",
        "correta": "Aumentar a densidade da amostra com glicerol para afundá-la no poço e fornecer corantes de rastreamento visual da corrida.",
        "distratores": [
            "Cortar o DNA em pedaços menores para facilitar a passagem pelos poros do gel de agarose.",
            "Sintetizar pontes de hidrogênio extras para proteger o DNA contra o calor da corrente elétrica.",
            "Promover a transcrição instantânea dos fragmentos durante a aplicação do campo elétrico.",
            "Remover as bases púricas das moléculas para reduzir sua carga líquida negativa."
        ],
        "res": "O glicerol ou sacarose torna a amostra mais densa que o tampão de corrida aquoso, fazendo-a depositar no fundo do poço, enquanto corantes visíveis indicam a frente de migração."
    },
    {
        "enunciado": "Uma biblioteca genômica difere essencialmente de uma biblioteca de cDNA porque a biblioteca genômica contém:",
        "correta": "Todos os segmentos de DNA do organismo, incluindo regiões não codificantes, promotores, íntrons e sequências intergênicas.",
        "distratores": [
            "Apenas as sequências de RNA mensageiro expressas ativamente em um tecido diferenciado.",
            "Moléculas sintéticas de peptídeos purificadas a partir de retículos rugosos.",
            "Exclusivamente fragmentos lineares de plasmídeos bacterianos não recombinantes.",
            "Apenas os éxons funcionais clonados em vetores de expressão viral lítica."
        ],
        "res": "A biblioteca genômica é representativa da totalidade do DNA cromossômico (com íntrons e DNA intergênico); a biblioteca de cDNA reflete apenas o conjunto de RNAs expressos (o transcriptoma)."
    },
    {
        "enunciado": "A reação de sequenciamento de Sanger clássica necessita de uma proporção muito maior de dNTPs comuns em relação aos ddNTPs terminadores para que:",
        "correta": "A fita de DNA cresça por vários nucleotídeos antes de incorporar casualmente um ddNTP que interrompa a síntese.",
        "distratores": [
            "Os didoxinucleotídeos destruam o molde por hidrólise ácida das pentoses.",
            "A Taq polimerase consiga sintetizar novos primers de RNA a cada incorporação.",
            "Todas as moléculas de DNA terminem no primeiro nucleotídeo após o iniciador.",
            "Ocorre a precipitação química dos fragmentos antes da entrada no capilar."
        ],
        "res": "Se os ddNTPs estivessem em excesso, a reação pararia logo no início; com baixa proporção de ddNTPs, a terminação ocorre de forma aleatória em todas as posições possíveis, cobrindo o comprimento total."
    },
    {
        "enunciado": "Para purificar um plasmídeo recombinante de culturas bacterianas sem romper excessivamente o cromossomo bacteriano, o método de lise alcalina utiliza SDS e NaOH para:",
        "correta": "Desnaturar tanto o DNA cromossômico quanto o plasmídico e as proteínas, permitindo que os plasmídeos renaturem rapidamente na neutralização.",
        "distratores": [
            "Sintetizar pontes de hidrogênio artificiais entre as paredes celulares de peptidoglicano.",
            "Cristalizar os ribossomos em torno do plasmídeo para protegê-lo contra a gravidade.",
            "Transformar os plasmídeos em fitas simples lineares que flutuam no sobrenadante aquoso.",
            "Inibir a digestão por endonucleases pela remoção completa dos íons fosfato do núcleo."
        ],
        "res": "O álcali desnatura o DNA. Ao neutralizar com acetato de potássio, o pequeno plasmídeo circular se renatura facilmente, enquanto o enorme cromossomo bacteriano emaranha-se e precipita."
    },
    {
        "enunciado": "O Sequenciamento de Nova Geração (NGS) revolucionou a biologia moderna em comparação ao método tradicional de Sanger principalmente por:",
        "correta": "Permitir o sequenciamento massivo e paralelo de milhões de fragmentos de DNA simultaneamente com alto rendimento e custo reduzido por base.",
        "distratores": [
            "Eliminar completamente o uso de computadores e bioinformática na montagem de genomas.",
            "Utilizar microscópios de luz visível para ler manualmente cada base nitrogenada do cromossomo.",
            "Depender exclusivamente de enzimas de restrição bacterianas sem o uso de polimerases.",
            "Restringir a análise a organismos que possuem cromossomos circulares e ausência de íntrons."
        ],
        "res": "O NGS baseia-se no sequenciamento massivamente paralelo de alta performance (high-throughput), gerando gigabases de informação em poucas horas por reação."
    },

    # =========================================================================
    # NÍVEL DIFÍCIL (Questões 41 a 60) — 3 passos cognitivos / Scaffolding
    # =========================================================================
    {
        "enunciado": "Um biólogo molecular planeja clonar um gene humano em um plasmídeo de expressão para síntese da proteína em Escherichia coli. Ele dispõe do gene na versão genômica (com íntrons) e na versão de cDNA (sem íntrons). Qual versão ele deve obrigatoriamente utilizar e qual modificação regulatória deve estar presente no vetor?",
        "correta": "Deve utilizar o cDNA, e o vetor precisa conter um promotor e um sítio de início ribossômico bacterianos funcionais.",
        "distratores": [
            "Deve utilizar a versão genômica com íntrons, pois as bactérias realizam splicing mais eficientemente com promotores eucarióticos.",
            "Deve utilizar o cDNA, mas dispensar promotores no vetor, pois o ribossomo bacteriano transcreve o DNA diretamente.",
            "Deve utilizar a versão genômica, pois os íntrons humanos são essenciais para manter a estabilidade do plasmídeo bacteriano.",
            "Pode utilizar qualquer versão indiferentemente, desde que o plasmídeo contenha um gene de resistência à penicilina."
        ],
        "res": "- **Etapa 1:** Compreender a barreira de processamento pós-transcricional: bactérias não realizam splicing por não possuírem spliceossomos; portanto, o uso de cDNA (derivado do RNAm maduro já sem íntrons) é compulsório para evitar a produção de proteínas defeituosas.\n- **Etapa 2:** Reconhecer os requisitos de expressão procariótica: para que a RNA polimerase e os ribossomos bacterianos reconheçam o transcrito exógeno, o vetor deve conter promotor bacteriano e sequência de início de tradução adequada."
    },
    {
        "enunciado": "Deseja-se amplificar por PCR um fragmento de DNA de fita dupla cuja sequência da fita superior (5' para 3') é 5'-ATGCGATCGG...CTTGACCGTA-3'. Quais devem ser as sequências mínimas dos dois primers de DNA (senso e antisenso) para amplificar esse fragmento na orientação correta?",
        "correta": "Primer 1 (senso): 5'-ATGCGATCGG-3' e Primer 2 (antisenso): 5'-TACGGTCAAG-3'.",
        "distratores": [
            "Primer 1: 5'-ATGCGATCGG-3' e Primer 2: 5'-CTTGACCGTA-3' em orientação paralela idêntica.",
            "Primer 1: 5'-UACGCUAGCC-3' e Primer 2: 5'-GAACUGGCAU-3' formados exclusivamente por bases de RNA.",
            "Primer 1: 3'-ATGCGATCGG-5' e Primer 2: 3'-CTTGACCGTA-5' com terminação desoxirribose invertida.",
            "Primer 1: 5'-CCGATCGCAT-3' e Primer 2: 5'-ATGCCAGTTC-3' complementares à fita oposta da forquilha."
        ],
        "res": "- **Etapa 1:** Determinar o primer direto (foward/senso): ele se liga à fita inferior (3'->5') e deve possuir a mesma sequência e orientação 5'->3' do início da fita superior (5'-ATGCGATCGG-3').\n- **Etapa 2:** Determinar o primer reverso (antisenso): ele se liga à extremidade 3' da fita superior (3'-GAACTGGAAT-5'); sua sequência 5'->3' complementar reversa de 5'-CTTGACCGTA-3' é 5'-TACGGTCAAG-3'."
    },
    {
        "enunciado": "Um plasmídeo de clonagem possui sítio de restrição para BamHI dentro do gene tetR (resistência à tetraciclina) e sítio para EcoRI fora de qualquer marcador. O gene ampR (resistência à ampicilina) permanece intacto. Se um gene de interesse for inserido no sítio BamHI, qual será o fenótipo das bactérias recombinantes?",
        "correta": "Resistentes à ampicilina e sensíveis à tetraciclina, devido à inativação insercional do gene tetR.",
        "distratores": [
            "Sensíveis tanto à ampicilina quanto à tetraciclina, pois a recombinação desestabiliza a parede celular bacteriana.",
            "Resistentes à ampicilina e à tetraciclina simultaneamente, pois o inserto restaura a função dos dois marcadores.",
            "Resistentes exclusivamente à tetraciclina, ocorrendo a perda espontânea do marcador ampR do vetor.",
            "Imunes a qualquer classe de antibiótico conhecido decorrente da ativação de bombas de efluxo mutantes."
        ],
        "res": "- **Etapa 1:** Analisar a integridade dos marcadores de seleção: o gene ampR não sofreu corte enzimático nem inserção de DNA exógeno, mantendo a bactéria resistente à ampicilina ($Amp^R$).\n- **Etapa 2:** Avaliar a inativação insercional: a introdução do gene no sítio BamHI rompe a pauta de leitura do gene tetR, tornando a colônia incapaz de resistir à tetraciclina ($Tet^S$)."
    },
    {
        "enunciado": "Em um crime hediondo, a polícia recolhe uma amostra biológica mínima sob a unha da vítima. Após análise de três locos de STRs, o suspeito apresenta exatamente o mesmo perfil genético da amostra. Sabendo que as frequências populacionais dos três genótipos são 0,05; 0,10 e 0,02, qual é a probabilidade desse perfil coincidir ao acaso?",
        "correta": "0,0001 (ou 1 em 10.000 pessoas), calculada pela regra da multiplicação das probabilidades independentes.",
        "distratores": [
            "0,17 (ou 17 em 100 pessoas), calculada pela soma aritmética das frequências observadas.",
            "0,01 (ou 1 em 100 pessoas), correspondente à média geométrica das frequências dos locos.",
            "0,001 (ou 1 em 1.000 pessoas), obtida pela multiplicação dos dois maiores alelos populacionais.",
            "0,00001 (ou 1 em 100.000 pessoas), devido à correção estatística para desequilíbrio de ligação."
        ],
        "res": "- **Etapa 1:** Lembrar o princípio da independência genética: como os locos de STRs localizam-se em cromossomos diferentes (ou distantes), eles segregam de forma independente.\n- **Etapa 2:** Aplicar a regra do produto: $P = P_1 \times P_2 \times P_3 = 0,05 \times 0,10 \times 0,02 = 0,0001$ (uma chance em dez mil indivíduos)."
    },
    {
        "enunciado": "Um pesquisador digere um fragmento de DNA linear de 10 kb com duas enzimas de restrição (EcoRI e HindIII). A digestão com EcoRI gera bandas de 3 kb e 7 kb. A digestão com HindIII gera bandas de 4 kb e 6 kb. A digestão dupla gera bandas de 3 kb, 1 kb e 6 kb. Onde se localizam os sítios de corte?",
        "correta": "O sítio de EcoRI está a 3 kb de uma extremidade e o sítio de HindIII está a 4 kb dessa mesma extremidade, separados por 1 kb entre si.",
        "distratores": [
            "Os sítios de corte estão localizados em extremidades opostas a exatamente 6 kb de distância do centro.",
            "As duas enzimas cortam no mesmo ponto exato, gerando fragmentos assimétricos de pontas cegas.",
            "O sítio de EcoRI localiza-se a 7 kb da ponta e o de HindIII a 2 kb da extremidade oposta.",
            "O fragmento de 1 kb decorre da degradação inespecífica de sequências teloméricas terminais."
        ],
        "res": "- **Etapa 1:** Analisar os cortes isolados: EcoRI corta em 3 kb (gerando 3 e 7 kb). HindIII corta em 4 kb (gerando 4 e 6 kb).\n- **Etapa 2:** Analisar a digestão dupla: a presença dos fragmentos de 3 kb, 1 kb e 6 kb indica que o sítio de EcoRI corta a 3 kb da ponta e o de HindIII corta 1 kb adiante (em 4 kb), deixando o segmento restante de 6 kb ($3 + 1 + 6 = 10$ kb)."
    },
    {
        "enunciado": "Ao realizar uma reação de PCR, o pesquisador percebe que mesmo sem adicionar a amostra de DNA molde (controle negativo com água), uma banda forte de tamanho idêntico ao produto alvo aparece no gel. Esse fenômeno diagnostica:",
        "correta": "Contaminação dos reagentes ou das ponteiras de pipeta com DNA amplificado previamente no laboratório.",
        "distratores": [
            "Síntese espontânea de DNA de fita dupla catalisada exclusivamente pela Taq polimerase sem molde.",
            "Formação de dímeros de primers de alta massa molecular que mimetizam o produto alvo.",
            "Presença excessiva de íons de magnésio no tampão que precipitam a agarose nos poços.",
            "Atividade de transcrição reversa endógena provocada pelo calor excessivo do termociclador."
        ],
        "res": "- **Etapa 1:** Analisar a função do controle negativo (NTC - No Template Control): deve conter todos os reagentes da reação exceto o DNA molde; sua amplificação deve ser obrigatoriamente nula.\n- **Etapa 2:** Interpretar a banda no NTC: se há produto amplificado do tamanho exato do alvo, ocorreu contaminação cruzada (carryover contamination) por aerossóis de amplicons prévios nos reagentes ou no ambiente de pipetagem."
    },
    {
        "enunciado": "Durante uma eletroforese em gel de agarose, um estudante nota que as bandas de DNA estão borradas, assimétricas e com migração em formato de leque (smiling effect). Qual falha técnica é a causa mais provável desse problema?",
        "correta": "Aplicação de voltagem excessivamente alta, provocando superaquecimento irregular do gel de corrida.",
        "distratores": [
            "Exposição prolongada à luz ultravioleta antes de aplicar a corrente contínua na cuba.",
            "Uso de agarose com concentração muito baixa de ribose e ausência de primers sintéticos.",
            "Presença de fragmentos de cDNA com cauda poli-A intacta na mistura de reação.",
            "Substituição inadvertida da enzima Taq polimerase por DNA polimerase bacteriana."
        ],
        "res": "- **Etapa 1:** Compreender o efeito Joule: a passagem de corrente elétrica através do gel gera calor proporcional ao quadrado da corrente ($P = R \times I^2$).\n- **Etapa 2:** Se a voltagem for excessiva, o centro do gel esquenta mais que as bordas (ou todo o gel aquece de forma assimétrica), alterando a viscosidade local da agarose e deformando as bandas em 'sorriso' ou borrão."
    },
    {
        "enunciado": "A construção de uma biblioteca de cDNA de um tecido pancreático humano adulto permite aos pesquisadores identificar genes envolvidos na síntese de insulina. Por que essa biblioteca NÃO permite estudar os promotores originais desses genes?",
        "correta": "Porque o cDNA é sintetizado a partir de RNAm maduro, que não contém as regiões promotoras não transcritas do DNA genômico.",
        "distratores": [
            "Porque a enzima transcriptase reversa destrói especificamente as sequências ricas em timina e citosina.",
            "Porque os promotores são eliminados na etapa de purificação com esferas magnéticas de sílica.",
            "Porque as leveduras hospedeiras degradam qualquer promotor humano inserido no vetor plasmídico.",
            "Porque os promotores de eucariontes sofrem clivagem imediata pela DNA ligase no citoplasma."
        ],
        "res": "- **Etapa 1:** Lembrar o processo de transcrição: os promotores (como a TATA box) situam-se a montante do sítio de início da transcrição (+1) e não são copiados para a molécula de RNA.\n- **Etapa 2:** Conectar à origem do cDNA: como o cDNA é gerado a partir do RNAm maduro por transcriptase reversa, ele contém exclusivamente as sequências transcritas (éxons e UTRs), estando desprovido dos promotores genômicos originais."
    },
    {
        "enunciado": "Para evitar a recircularização do vetor de clonagem durante a ligação (o vetor fechar em si mesmo sem incorporar o inserto de interesse), qual tratamento enzimático prévio no plasmídeo linearizado é altamente eficaz?",
        "correta": "Tratamento com fosfatase alcalina para remover os grupos 5'-fosfato das extremidades do vetor.",
        "distratores": [
            "Incubação com exonucleases para eliminar todos os desoxirribonucleotídeos das extremidades 3'.",
            "Tratamento com Taq polimerase a altas temperaturas para desnaturar os marcadores de seleção.",
            "Adição de topoisomerase humana para formar pontes covalentes irreversíveis nos telômeros.",
            "Uso de RNA ligase fúngica para transformar as extremidades coesivas em fitas simples de RNA."
        ],
        "res": "- **Etapa 1:** Analisar o mecanismo da DNA ligase: ela necessita obrigatoriamente de um grupo 5'-fosfato e de um 3'-OH adjacentes para catalisar a ligação fosfodiéster.\n- **Etapa 2:** Ao remover os grupos 5'-fosfato do vetor com fosfatase alcalina, o plasmídeo não consegue se religar a si mesmo; contudo, como o inserto mantém seus 5'-fosfatos intactos, a ligação do inserto ao vetor ocorre com sucesso."
    },
    {
        "enunciado": "Em uma análise de sequenciamento de Sanger, a leitura da sequência complementar obtida a partir de um cromatograma é 5'-GCTAAG-3'. Qual era a sequência da fita molde original de DNA que serviu de matriz na reação?",
        "correta": "3'-CGATTC-5' (ou 5'-CTTAGC-3' na representação padrão antiparalela).",
        "distratores": [
            "5'-GCTAAG-3' em orientação paralela idêntica à fita recém-polimerizada.",
            "3'-GCTAAG-5' mantendo a sequência de purinas e pirimidinas da matriz.",
            "5'-CGAUUC-3' contendo nucleotídeos de uracila na cadeia desoxirribonucleica.",
            "3'-TAGCTA-5' decorrente do deslocamento meiótico da forquilha de replicação."
        ],
        "res": "- **Etapa 1:** Compreender a complementaridade de bases na síntese: a DNA polimerase incorpora bases complementares e antiparalelas à fita molde (G pareia com C, C com G, T com A, A com T).\n- **Etapa 2:** Se a fita sintetizada lida no sequenciamento é 5'-GCTAAG-3', a fita molde correspondente é 3'-CGATTC-5', cuja escrita convencional 5'->3' é 5'-CTTAGC-3'."
    },
    {
        "enunciado": "A técnica de clonagem por transferência nuclear de células somáticas (SCNT) foi utilizada para gerar a ovelha Dolly. Qual foi o procedimento biológico central que permitiu o desenvolvimento do embrião sem fecundação por espermatozoide?",
        "correta": "Transferência do núcleo diploide de uma célula somática diferenciada para um ovócito enucleado, seguido de reprogramação celular por fatores citoplasmáticos.",
        "distratores": [
            "Fusão de dois óvulos maduros haploides estimulada por choque osmótico com cloreto de cálcio.",
            "Injeção de fragmentos de cDNA de insulina no interior do núcleo de um zigoto recém-formado.",
            "Cultivo de espermatozoides em meio acelular contendo altas doses de enzimas de restrição.",
            "Uso de Taq polimerase para duplicar todos os cromossomos de uma hemácia anucleada adulta."
        ],
        "res": "- **Etapa 1:** Descrever o processo da SCNT: remove-se o núcleo haploide de um ovócito receptor (enucleação) e insere-se o núcleo diploide de uma célula somática mamária doadora.\n- **Etapa 2:** Fatores epigenéticos presentes no citoplasma do ovócito desmetilam e reprogramam o núcleo somático para o estado de totipotência embrionária, permitindo o desenvolvimento do clone idêntico ao doador do núcleo."
    },
    {
        "enunciado": "Um plasmídeo de expressão projetado para expressar o hormônio do crescimento humano (GH) em bactérias inclui um peptídeo sinal bacteriano fundido à extremidade N-terminal do cDNA. Qual é o papel biológico desse peptídeo sinal?",
        "correta": "Direcionar a proteína recém-sintetizada para o periplasma ou meio extracelular, facilitando sua purificação e correto enovelamento.",
        "distratores": [
            "Inibir a degradação do plasmídeo pelas endonucleases de restrição presentes no citoplasma.",
            "Fornecer resistência à ampicilina para garantir a sobrevivência das colônias recombinantes.",
            "Permitir que a bactéria realize splicing alternativo no pré-RNA mensageiro do hormônio.",
            "Estimular a transcrição reversa do DNA recombinante durante a fase de desnaturação térmica."
        ],
        "res": "- **Etapa 1:** Identificar o desafio da produção proteica heteróloga em bactérias: proteínas expressas em alta quantidade no citosol tendem a formar agregados insolúveis inativos (corpos de inclusão).\n- **Etapa 2:** O peptídeo sinal guia o polipeptídeo para o espaço periplasmático (onde o ambiente oxidante favorece a formação de pontes dissulfeto e o enovelamento correto) e simplifica o isolamento industrial."
    },
    {
        "enunciado": "Uma análise de PCR em tempo real (qPCR) utiliza sondas fluorescentes do tipo TaqMan. Qual mecanismo molecular fundamenta a geração de sinal fluorescente durante a fase de extensão?",
        "correta": "A atividade exonucleásica 5' para 3' da Taq polimerase cliva a sonda, afastando o fluoróforo repórter do quencher supressor.",
        "distratores": [
            "A incorporação de ddNTPs fluorescentes nas extremidades teloméricas de cada fita sintetizada.",
            "A ligação direta da agarose aos oligonucleotídeos de RNA mensageiro ativados pelo laser.",
            "O rompimento de pontes de hidrogênio pela ação catalítica de endonucleases de restrição.",
            "A desnaturação térmica reversa dos primers que emite calor transformado em luz visível."
        ],
        "res": "- **Etapa 1:** Compreender a estrutura da sonda TaqMan: possui um fluoróforo repórter na ponta 5' e um supressor de fluorescência (quencher) na ponta 3', que neutraliza o sinal por proximidade (efeito FRET).\n- **Etapa 2:** Durante a extensão, a Taq polimerase encontra a sonda hibridizada e, com sua atividade exonucleásica 5'->3', cliva a sonda, liberando o repórter no meio e emitindo fluorescência proporcional ao DNA amplificado."
    },
    {
        "enunciado": "Em um estudo genético populacional, dois indivíduos apresentam o mesmo número de repetições em dois locos de microssatélites, mas diferem em outros dez. A explicação genética mais adequada para esse achado é:",
        "correta": "Os locos de STRs segregam de forma independente e sofrem mutações por deslizamento da polimerase em taxas distintas.",
        "distratores": [
            "Os dois indivíduos pertencem a espécies biológicas completamente diferentes que não cruzam entre si.",
            "Um dos indivíduos perdeu dez cromossomos somáticos durante a divisão meiótica de seus gametas.",
            "As enzimas de restrição deixaram de cortar os dois primeiros locos por estarem hipermetilados.",
            "Ocorre a conversão espontânea de todas as bandas de eletroforese em moléculas de RNA mensageiro."
        ],
        "res": "- **Etapa 1:** Reconhecer a natureza dos locos de microssatélites: são marcadores polimórficos dispersos por múltiplos cromossomos independentes.\n- **Etapa 2:** A partilha fortuita de alelos em um ou dois locos é comum na população devido ao número limitado de variantes alélicas por loco, mas a probabilidade de compartilhamento cai exponencialmente à medida que mais locos são analisados conjuntamente."
    },
    {
        "enunciado": "Ao planejar a digestão de um vetor de clonagem com duas enzimas de restrição diferentes (clonagem direcional com dupla digestão), a principal vantagem estratégica obtida é:",
        "correta": "Impedir a recircularização do vetor vazio e forçar a inserção do gene de interesse em uma orientação única e definida.",
        "distratores": [
            "Duplicar o número de cópias do plasmídeo no interior de cada bactéria transformada.",
            "Permitir que as bactérias sintetizem a enzima Taq polimerase sem necessidade de calor.",
            "Eliminar a exigência do uso de DNA ligase durante a etapa de reconstituição das ligações.",
            "Garantir que todos os íntrons do gene humano sejam processados por enzimas bacterianas."
        ],
        "res": "- **Etapa 1:** Analisar as extremidades formadas pela dupla digestão com enzimas distintas: as duas pontas geradas são incompatíveis entre si (coesivas não complementares), impedindo o vetor de fechar sobre si mesmo.\n- **Etapa 2:** Como o inserto foi digerido com as mesmas duas enzimas, ele só consegue se encaixar em uma única direção (5'->3' orientada com o promotor), assegurando a expressão da proteína correta."
    },
    {
        "enunciado": "Uma linhagem bacteriana utilizada para clonagem apresenta mutação no gene recA. Qual é o benefício dessa mutação para a manutenção da estabilidade do DNA recombinante?",
        "correta": "Inibir a recombinação homóloga bacteriana, impedindo rearranjos e deleções indesejadas no plasmídeo clonado.",
        "distratores": [
            "Acelerar a velocidade de replicação dos cromossomos para atingir a confluência em minutos.",
            "Tornar as bactérias imunes à temperatura de desnaturação de noventa e cinco graus Celsius.",
            "Permitir a tradução de moléculas de RNA mensageiro policistrônico contendo íntrons humanos.",
            "Estimular a secreção espontânea de brometo de etídio no meio de cultura de ágar nutriente."
        ],
        "res": "- **Etapa 1:** Compreender a função normal da proteína RecA: é o mediador central da recombinação homóloga e do reparo de quebras de fita dupla em bactérias.\n- **Etapa 2:** Linhagens $recA^-$ são deficientes em recombinação homóloga; isso previne recombinações anômalas entre sequências repetidas do inserto e do vetor, mantendo a integridade estrutural do clone estável ao longo de gerações."
    },
    {
        "enunciado": "Deseja-se realizar o sequenciamento completo do genoma de uma nova espécie de fungo de solo. A estratégia moderna que combina o NGS de leituras curtas (como Illumina) com NGS de leituras longas (como PacBio ou Oxford Nanopore) visa:",
        "correta": "Unir a alta precisão das leituras curtas com a capacidade das leituras longas de resolver regiões genômicas repetitivas e lacunas estruturais.",
        "distratores": [
            "Substituir o DNA genômico original por moléculas de cDNA retrotranscritas no próprio solo.",
            "Permitir que as reações de sequenciamento ocorram sem a adição de polimerases e de dNTPs.",
            "Reduzir o tamanho do genoma do fungo para torná-lo idêntico ao de Escherichia coli.",
            "Eliminar a necessidade de análise por algoritmos de bioinformática e montagem computacional."
        ],
        "res": "- **Etapa 1:** Reconhecer os pontos fortes e limitações de cada tecnologia: leituras curtas (Illumina) oferecem altíssima acurácia por base (>99,9%), mas têm dificuldade em transpor regiões ricas em repetições e elementos transponíveis.\n- **Etapa 2:** As leituras longas cobrem dezenas de quilobases contínuas, servindo como andaimes (scaffolds) para resolver ambiguidades e fechar genomas contíguos de alta qualidade."
    },
    {
        "enunciado": "Em um protocolo de biobalística (canhão de genes) para transformação de tecidos vegetais, micropartículas de ouro ou tungstênio são revestidas com DNA recombinante e aceleradas contra as células. A principal vantagem desse método físico em relação ao vetor Agrobacterium é:",
        "correta": "Ser aplicável universalmente a diversas espécies vegetais (incluindo monocotiledôneas recalcitrantes) sem dependência de tropismo biológico.",
        "distratores": [
            "Garantir que o transgene seja inserido sempre no mesmo ponto exato do centrômero vegetal.",
            "Dispensar a necessidade de promotores ou de marcadores de seleção nas plantas regeneradas.",
            "Eliminar a possibilidade de mutações por inserção decorrentes da integração do DNA exógeno.",
            "Converter diretamente as folhas adultas em sementes férteis por indução de poliploidia."
        ],
        "res": "- **Etapa 1:** Avaliar as limitações do vetor *Agrobacterium*: embora eficiente em dicotiledôneas, muitas monocotiledôneas de interesse econômico (milho, arroz, cana) apresentavam resistência inicial à infecção por essa bactéria.\n- **Etapa 2:** A biobalística é um método puramente físico e direto de bombardeamento mecânico; as micropartículas penetram através da parede celulósica de qualquer tecido vegetal, conferindo ampla versatilidade à engenharia genética agrícola."
    },
    {
        "enunciado": "Durante a clonagem por recombinação homóloga com enzimas recombinases (sistema Gateway), fragmentos de DNA flanqueados por sítios attB são transferidos para vetores contendo sítios attP. A principal vantagem técnica desse sistema sobre o método clássico de corte e ligação é:",
        "correta": "Permitir a transferência rápida e direcional do gene entre múltiplos vetores de expressão sem utilizar enzimas de restrição nem DNA ligase.",
        "distratores": [
            "Eliminar a necessidade de primers para a realização de etapas subsequentes de PCR.",
            "Garantir a remoção automática de todos os íntrons do gene por ação do complexo RISC.",
            "Permitir que as bactérias transformadas sobrevivam a temperaturas superiores a cem graus.",
            "Promover a duplicação espontânea do número de cromossomos celulares a cada ciclo térmico."
        ],
        "res": "- **Etapa 1:** Descrever o sistema Gateway: baseado na recombinação sítio-específica do bacteriófago lambda mediada por recombinases (enzimas clonase BP e LR).\n- **Etapa 2:** O processo dispensa digestão com enzimas de restrição (evitando o risco de cortar o gene internamente) e ligação convencional, preservando a pauta de leitura e a orientação precisa do gene em diversos vetores de teste."
    },
    {
        "enunciado": "Um estudante prepara um gel de agarose a 0,7% e outro a 2,0% para analisar duas amostras: uma contendo fragmentos de DNA grandes (10 a 20 kb) e outra contendo pequenos amplicons de PCR (100 a 300 pb). Qual gel ele deve escolher para cada amostra para obter a melhor resolução eletroforética?",
        "correta": "O gel a 0,7% para os fragmentos grandes (poros maiores facilitam a migração) e o gel a 2,0% para os fragmentos pequenos (poros menores retêm e separam pequenas moléculas).",
        "distratores": [
            "O gel a 2,0% para os fragmentos grandes e o gel a 0,7% para os fragmentos pequenos, pois géis densos aceleram moléculas volumosas.",
            "O gel a 0,7% para ambas as amostras simultaneamente, pois a concentração de agarose não influencia a malha de peneiramento.",
            "O gel a 2,0% para ambas as amostras, pois concentrações elevadas desfazem as pontes de hidrogênio dos ácidos nucleicos.",
            "Nenhum dos géis serve, pois a eletroforese em gel de agarose é restrita exclusivamente a moléculas de RNA mensageiro puro."
        ],
        "res": "- **Etapa 1:** Compreender a relação entre a concentração de agarose e o tamanho dos poros da matriz: concentrações baixas (0,7%) criam poros grandes; concentrações elevadas (2,0%) geram uma malha densa de poros estreitos.\n- **Etapa 2:** Para fragmentos grandes (10 a 20 kb), poros amplos são indispensáveis para permitir a migração sem aprisionamento no topo; para fragmentos diminutos (100 a 300 pb), poros estreitos são necessários para impor resistência suficiente e resolver bandas próximas com nitidez."
    }
]

def gerar_markdown():
    letras = ["A", "B", "C", "D", "E"]
    linhas = []

    linhas.append("---")
    linhas.append('série: "Ensino Médio"')
    linhas.append('disciplina: "Biologia"')
    linhas.append('objeto_de_conhecimento: "Engenharia Genética: Tecnologia do DNA Recombinante, Enzimas de Restrição, Vetores Plasmídicos, PCR, Eletroforese e Sequenciamento de DNA"')
    linhas.append('ebook_fonte: "em-bio-c49-obj1-engenharia-genetica-dna-recombinante-biotecnologia.md"')
    linhas.append('habilidades: "EM13CNT202, EM13CNT301"')
    linhas.append("total_exercicios: 60")
    linhas.append("distribuicao:")
    linhas.append("  basico: 20")
    linhas.append("  intermediario: 20")
    linhas.append("  dificil: 20")
    linhas.append("---")
    linhas.append("")
    linhas.append("# Lista de Exercícios: Engenharia Genética - DNA Recombinante, PCR e Sequenciamento")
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

        objeto = "Engenharia Genética: Tecnologia do DNA Recombinante, PCR, Eletroforese e Sequenciamento"
        tag = f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: EM13CNT202 | dificuldade: {dif} | objeto: {objeto} -->"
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
    linhas.append("1. ALBERTS, Bruce et al. *Biologia Molecular da Célula*. 6. ed. Porto Alegre: Artmed, 2017.")
    linhas.append("2. AMABIS, José Mariano; MARTHO, Gilberto Rodrigues. *Biologia Moderna*. 1. ed. São Paulo: Moderna, 2016.")
    linhas.append("3. BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.")
    linhas.append("4. BROWN, Terence A. *Clonagem Gênica e Análise de DNA: Uma Introdução*. 7. ed. Porto Alegre: Artmed, 2018.")
    linhas.append("5. GRIFFITHS, Anthony J. F. et al. *Introdução à Genética*. 11. ed. Rio de Janeiro: Guanabara Koogan, 2016.")
    linhas.append("6. LOPES, Sônia; ROSSO, Sergio. *Bio: Volume Único*. 3. ed. São Paulo: Saraiva, 2016.")

    return "\n".join(linhas)

if __name__ == "__main__":
    caminho_base = os.path.dirname(os.path.abspath(__file__))
    draft_path = os.path.join(caminho_base, "temp_draft_bio_em_c49.md")
    dest_path = os.path.join(
        caminho_base,
        "content", "medio", "volume-unico", "biologia",
        "cap-49-engenharia-genetica-dna-recombinante-biotecnologia", "ebooks",
        "em-bio-c49-obj1-engenharia-genetica-dna-recombinante-biotecnologia-exercicios.md"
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
        print("[SUCESSO] Capítulo 49 HOMOLOGADO com Exit Code 0!")
    else:
        print(f"[FALHA] Validador retornou código {res.returncode}")
        sys.exit(res.returncode)

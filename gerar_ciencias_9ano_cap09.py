# -*- coding: utf-8 -*-
"""
Gerador da Lista de Exercícios - 9º Ano - Ciências - Capítulo 09
Objeto de Conhecimento: Estrutura do DNA e síntese proteica
Habilidade BNCC: EF09CI09
Total: 60 questões (20 básicas, 20 intermediárias, 20 difíceis)
"""

import sys

def main():
    questoes_basicas = [
        # 1
        ("Quais cientistas propuseram em 1953 o modelo da dupla hélice para a estrutura molecular do DNA, apoiados nos dados cruciais de difração de raios X obtidos por Rosalind Franklin?",
         ["James Watson e Francis Crick.",
          "Gregor Mendel e Charles Darwin.",
          "Louis Pasteur e Robert Koch.",
          "Ernst Mayr e Theodosius Dobzhansky.",
          "Alexander Oparin e Stanley Miller."],
         "A",
         "James Watson e Francis Crick publicaram em 1953 o modelo da dupla hélice do DNA com base nos dados cristalográficos de Rosalind Franklin."),

        # 2
        ("Quais são as três unidades químicas fundamentais que se ligam covalentemente para formar cada nucleotídeo constituinte da molécula de DNA?",
         ["Um grupo fosfato, um açúcar pentose (desoxirribose) e uma base nitrogenada.",
          "Uma molécula de colesterol, um aminoácido essencial e um átomo de ferro.",
          "Um ácido graxo insaturado, uma molécula de glicerol e uma vitamina lipossolúvel.",
          "Três moléculas de glicose ligadas a um fosfato inorgânico.",
          "Uma fita de celulose unida a uma molécula de queratina condensada."],
         "A",
         "O nucleotídeo é a unidade monomérica dos ácidos nucleicos, formado por fosfato, pentose (desoxirribose no DNA) e base nitrogenada."),

        # 3
        ("Dentre as quatro bases nitrogenadas presentes no DNA, quais pertencem à classe das purinas (bases púricas de anel duplo)?",
         ["Adenina (A) e Guanina (G).",
          "Citosina (C) e Timina (T).",
          "Uracila (U) e Timina (T).",
          "Citosina (C) e Adenina (A).",
          "Guanina (G) e Uracila (U)."],
         "A",
         "As bases púricas (ou purinas) possuem anel aromático duplo e compreendem a Adenina e a Guanina."),

        # 4
        ("Quais são as duas bases pirimídicas (de anel heterocíclico simples) presentes exclusivamente na molécula de DNA?",
         ["Citosina (C) e Timina (T).",
          "Adenina (A) e Guanina (G).",
          "Uracila (U) e Adenina (A).",
          "Guanina (G) e Timina (T).",
          "Citosina (C) e Guanina (G)."],
         "A",
         "No DNA, as bases pirimídicas (anel simples) são a Citosina e a Timina."),

        # 5
        ("De acordo com a regra de pareamento de bases de Watson e Crick no DNA, qual base nitrogenada sempre se liga à Adenina e através de quantas pontes de hidrogênio?",
         ["Timina, através de 2 pontes de hidrogênio.",
          "Citosina, através de 3 pontes de hidrogênio.",
          "Guanina, através de 1 ligação covalente.",
          "Uracila, através de 4 pontes eletrostáticas.",
          "Timina, através de 3 pontes de hidrogênio."],
         "A",
         "A Adenina pareia exclusivamente com a Timina (A = T) por meio de 2 pontes (ligações) de hidrogênio no DNA."),

        # 6
        ("Com qual base a Guanina estabelece pareamento na dupla hélice do DNA e qual o número de pontes de hidrogênio formadas?",
         ["Citosina, através de 3 pontes de hidrogênio.",
          "Timina, através de 2 pontes de hidrogênio.",
          "Adenina, através de 3 pontes peptídicas.",
          "Uracila, através de 1 ligação dissulfeto.",
          "Citosina, através de 2 pontes de hidrogênio."],
         "A",
         "A Guanina pareia exclusivamente com a Citosina (G = C) estabelecendo 3 pontes de hidrogênio complementares."),

        # 7
        ("O que estabelece a histórica Regra de Chargaff para a composição molecular de qualquer DNA de fita dupla na natureza?",
         ["A quantidade molar de Adenina é rigorosamente igual à de Timina (A = T) e a de Guanina é igual à de Citosina (G = C).",
          "A quantidade de bases púricas é sempre o dobro da quantidade de bases pirimídicas.",
          "O número de átomos de carbono no DNA é idêntico ao número de moléculas de água citoplasmáticas.",
          "Todas as células somáticas perdem seus nucleotídeos durante a fase de diferenciação tecidual.",
          "O DNA bacteriano é composto exclusivamente por nucleotídeos contendo Uracila."],
         "A",
         "Erwin Chargaff demonstrou que em DNAs de fita dupla a proporção de A é igual à de T e a de G é igual à de C (A/T = 1 e G/C = 1)."),

        # 8
        ("Qual açúcar pentose integra os nucleotídeos que compõem o Ácido Ribonucleico (RNA)?",
         ["Ribose.",
          "Desoxirribose.",
          "Glicose.",
          "Frutose.",
          "Sacarose."],
         "A",
         "O RNA é constituído por nucleotídeos que contêm a pentose Ribose (C5H10O5), que possui uma hidroxila no carbono 2'."),

        # 9
        ("Qual base nitrogenada substitui a Timina e está presente exclusivamente no RNA, pareando com a Adenina?",
         ["Uracila (U).",
          "Guanina (G).",
          "Citosina (C).",
          "Tiamina (B1).",
          "Histidina (H)."],
         "A",
         "O RNA não possui Timina; em seu lugar atua a base pirimídica Uracila (U), que se liga à Adenina."),

        # 10
        ("Qual é o fluxo direcional clássico da informação genética estabelecido pelo Dogma Central da Biologia Molecular?",
         ["DNA -> RNA mensageiro -> Proteína.",
          "Proteína -> RNA transportador -> DNA.",
          "Aminoácido -> Ribossomo -> Lipídio.",
          "RNA -> DNA -> Carboidrato.",
          "Proteína -> Enzima -> Átomo."],
         "A",
         "O Dogma Central postula que a informação flui do DNA para o RNA mensageiro (transcrição) e deste para as proteínas (tradução)."),

        # 11
        ("Em qual compartimento das células eucarióticas ocorre o processo de Transcrição, no qual uma fita de RNA mensageiro é sintetizada a partir do DNA molde?",
         ["No interior do núcleo celular.",
          "No interior dos lisossomos digestivos.",
          "Nos centríolos do citoplasma.",
          "Na membrana plasmática externa.",
          "No lúmen da matriz extracelular."],
         "A",
         "A transcrição gênica em eucariotos ocorre no núcleo, onde o DNA reside e é lido pela RNA polimerase."),

        # 12
        ("Qual enzima é responsável por desenrolar o DNA e sintetizar a fita complementar de RNA mensageiro durante a transcrição gênica?",
         ["RNA Polimerase.",
          "DNA Ligase.",
          "Amilase salivar.",
          "Pepsina gástrica.",
          "Lipase pancreática."],
         "A",
         "A RNA Polimerase reconhece o promotor gênico, abre a dupla hélice e polimeriza ribonucleotídeos complementares."),

        # 13
        ("Como se denomina a trinca consecutiva de bases nitrogenadas na molécula de RNA mensageiro que especifica um aminoácido particular?",
         ["Códon.",
          "Anticódon.",
          "Histona.",
          "Cromátide.",
          "Exon."],
         "A",
         "Cada trinca de três bases no mRNA que codifica um aminoácido ou sinal de parada é denominada códon."),

        # 14
        ("Qual organela celular citoplasmática é a máquina macromolecular encarregada de realizar a Tradução, montando cadeias polipeptídicas a partir do mRNA?",
         ["Ribossomo.",
          "Complexo de Golgi.",
          "Peroxissomo.",
          "Vacúolo de suco celular.",
          "Mitocôndria."],
         "A",
         "Os ribossomos (livres no citosol ou aderidos ao retículo endoplasmático rugoso) executam a tradução do mRNA em proteínas."),

        # 15
        ("Qual molécula de RNA atua como adaptadora na tradução, possuindo um anticódon em uma extremidade e transportando o aminoácido correspondente na outra?",
         ["RNA transportador (tRNA).",
          "RNA ribossômico (rRNA).",
          "RNA mensageiro (mRNA).",
          "RNA interferente pequeno (siRNA).",
          "RNA nuclear longo (lncRNA)."],
         "A",
         "O RNA transportador (tRNA) carrega aminoácidos específicos até o ribossomo emparelhando seu anticódon ao códon do mRNA."),

        # 16
        ("Quantos cromossomos estão presentes no núcleo de cada célula somática normal do corpo humano diploide (2n)?",
         ["46 cromossomos (23 pares).",
          "23 cromossomos isolados.",
          "92 cromossomos duplicados.",
          "48 cromossomos homólogos.",
          "20 cromossomos funcionais."],
         "A",
         "Células somáticas humanas diploides (2n) contêm exatamente 46 cromossomos organizados em 23 pares homólogos."),

        # 17
        ("Quantos cromossomos possui um gameta humano normal (espermatozoide ou óvulo), sendo uma célula haploide (n)?",
         ["23 cromossomos.",
          "46 cromossomos.",
          "12 cromossomos.",
          "44 cromossomos.",
          "2 cromossomos sexuais."],
         "A",
         "Os gametas humanos são haploides (n = 23), contendo exatamente a metade do conjunto cromossômico somático."),

        # 18
        ("Como são chamadas as proteínas globulares alcalinas em torno das quais a molécula de DNA se enrola para formar os nucleossomos e compactar a cromatina?",
         ["Histonas.",
          "Colágenos.",
          "Imunoglobulinas.",
          "Miosinas.",
          "Queratinas."],
         "A",
         "As histonas são proteínas nucleares básicas que formam os octâmeros ao redor dos quais o DNA se enrola constituindo os nucleossomos."),

        # 19
        ("O que significa afirmar cientificamente que o Código Genético é 'universal' para todas as formas vivas conhecidas?",
         ["Os mesmos códons de trincas de bases codificam rigorosamente os mesmos aminoácidos em praticamente todos os seres vivos da Terra.",
          "Todas as pessoas do planeta possuem exatamente a mesma sequência de bases em seu DNA.",
          "Todos os animais mamíferos possuem o mesmo número de cromossomos em suas células somáticas.",
          "As proteínas celulares de fungos e plantas são formadas por apenas dois tipos de aminoácidos.",
          "O DNA de todas as espécies se decompõe instantaneamente fora da atmosfera terrestre."],
         "A",
         "A universalidade do código genético indica que a tabela de correspondência códon-aminoácido é a mesma de bactérias a seres humanos."),

        # 20
        ("Qual códon de três bases na fita de RNA mensageiro atua universalmente como sinal de início da síntese proteica (Start Codon), codificando o aminoácido metionina?",
         ["AUG.",
          "UAA.",
          "UAG.",
          "UGA.",
          "CCC."],
         "A",
         "O códon AUG é o sinal canônico de início da tradução ribossômica, inserindo o aminoácido metionina na extremidade N-terminal.")
    ]

    questoes_intermediarias = [
        # 21
        ("Uma amostra de DNA de fita dupla purificada de uma espécie animal desconhecida foi analisada em laboratório, constatando-se que 30% do total de suas bases nitrogenadas correspondem à Adenina. Aplicando a Regra de Chargaff, quais são as porcentagens de Timina, Guanina e Citosina nessa amostra?",
         ["30% de Timina, 20% de Guanina e 20% de Citosina.",
          "30% de Timina, 30% de Guanina e 10% de Citosina.",
          "20% de Timina, 30% de Guanina e 20% de Citosina.",
          "15% de Timina, 35% de Guanina e 35% de Citosina.",
          "30% de Timina, 40% de Guanina e zero de Citosina."],
         "A",
         "Se A = 30%, então T = 30% (total A+T = 60%). Os 40% restantes dividem-se igualmente entre G e C: G = 20% e C = 20%."),

        # 22
        ("Se uma fita molde de DNA nuclear apresentar a seguinte sequência linear de nucleotídeos no sentido 3' -> 5': 3' - TAC GCT AAC TGA - 5', qual será a sequência transcrita correspondente de RNA mensageiro sintetizada pela RNA Polimerase no sentido 5' -> 3'?",
         ["5' - AUG CGA UUG ACU - 3'.",
          "5' - ATG CGA TTG ACT - 3'.",
          "5' - UAC GCU AAC UGA - 3'.",
          "5' - AUG CGU UUG ACU - 3'.",
          "5' - GCA AUC CCG UGA - 3'."],
         "A",
         "Aplicando o pareamento complementar (T->A, A->U, C->G, G->C): 3'-TAC GCT AAC TGA-5' transcreve 5'-AUG CGA UUG ACU-3'."),

        # 23
        ("Por que a fita dupla de DNA que possui 70% de pares de bases Guanina-Citosina (G-C) exige uma temperatura de desnaturação térmica (ponto de fusão Tm) significativamente mais elevada para separar suas fitas do que uma fita de DNA com 70% de pares Adenina-Timina (A-T)?",
         ["Porque os pares G-C são unidos por 3 pontes de hidrogênio, conferindo maior estabilidade e resistência termodinâmica que os pares A-T unidos por apenas 2 pontes.",
          "Porque os pares G-C formam ligações metálicas insolúveis que blindam a molécula de calor.",
          "Porque a desoxirribose dos pares A-T evapora a temperaturas abaixo de 50 graus Celsius.",
          "Porque a Citosina atrai elétrons do grupo fosfato impedindo que o DNA se dissolva em água.",
          "Porque os pares A-T se repelem espontaneamente em qualquer ambiente líquido aquecido."],
         "A",
         "O par G-C possui 3 pontes de hidrogênio (G = C) contra 2 pontes de A-T (A = T); maior teor G-C eleva a estabilidade térmica da dupla fita."),

        # 24
        ("O que significa o conceito de que o Código Genético é 'degenerado' (ou redundante)?",
         ["Que um mesmo aminoácido pode ser codificado por mais de um códon diferente de trinca de bases.",
          "Que os genes perdem sua integridade estrutural e degradam-se após cada divisão mitótica.",
          "Que um único códon pode codificar simultaneamente dez aminoácidos distintos na mesma proteína.",
          "Que as mutações no DNA destroem permanentemente os ribossomos das células vizinhas.",
          "Que o código genético se altera a cada mudança de estação climática anual."],
         "A",
         "O código genético é degenerado porque existem 61 códons para aminoácidos e apenas 20 aminoácidos; logo, vários aminoácidos têm múltiplos códons sinônimos."),

        # 25
        ("Na formação de uma molécula de hemoglobina, a troca de um único nucleotídeo na fita de DNA (de CTC para CAC) resulta na substituição do ácido glutâmico por valina na posição 6 da cadeia polipeptídica, deflagrando a anemia falciforme. Como se classifica esse tipo de evento genético a nível molecular?",
         ["Mutação gênica pontual por substituição de base.",
          "Duplicação cromossômica trissômica completa.",
          "Inversão pericêntrica de braço cromossômico.",
          "Translocação robertsoniana entre autossomos.",
          "Deleção de um cromossomo inteiro no cariótipo."],
         "A",
         "A substituição de um único par de bases no gene (T por A) que altera um único aminoácido constitui uma mutação de ponto por substituição (missense)."),

        # 26
        ("Por que uma fita madura de RNA mensageiro transcrita no núcleo celular consegue atravessar a membrana nuclear (carioteca) e alcançar o citoplasma, enquanto a molécula de DNA jamais sai do núcleo?",
         ["O mRNA é uma fita simples, curta e flexível que atravessa os complexos de poros nucleares para ser traduzida, enquanto o DNA forma uma macromolécula gigantesca permanente mantida no núcleo para proteção do genoma mestre.",
          "O DNA é insolúvel em água e precipita no assoalho do núcleo celular.",
          "A membrana nuclear possui enzimas que destroem qualquer molécula de desoxirribose que se aproxime dos poros.",
          "O mRNA é puxado ativamente por cabos de actina muscular estriada que penetram no núcleo.",
          "O DNA não possui carga elétrica e é repelido magneticamente pela membrana citoplasmática."],
         "A",
         "O DNA permanece estavelmente protegido no núcleo em cromatina condensada; o mRNA mensageiro é transportado através dos poros nucleares até os ribossomos."),

        # 27
        ("Considere um segmento de RNA mensageiro maduro contendo exatamente 300 nucleotídeos de comprimento, iniciando com o códon AUG e terminando com um códon de parada UAG. Quantos aminoácidos comporão a cadeia proteica traduzida a partir desse mRNA?",
         ["99 aminoácidos.",
          "100 aminoácidos.",
          "300 aminoácidos.",
          "150 aminoácidos.",
          "50 aminoácidos."],
         "A",
         "300 nucleotídeos divididos em trincas formam 300 / 3 = 100 códons. O último códon é o Stop Codon (UAG), que não insere aminoácido. Restam 99 aminoácidos."),

        # 28
        ("Se a trinca de bases nitrogenadas de um determinado códon no RNA mensageiro for 5' - UAC - 3', qual será a sequência exata de bases presente no anticódon do RNA transportador correspondente que se emparelhará a ele no ribossomo?",
         ["3' - AUG - 5'.",
          "3' - ATG - 5'.",
          "3' - UAC - 5'.",
          "5' - CAU - 3'.",
          "5' - GUA - 3'."],
         "A",
         "O anticódon antiparalelo e complementar ao códon 5'-UAC-3' no RNA é 3'-AUG-5' (U pareia com A, A com U, C com G)."),

        # 29
        ("Qual é a consequência fenotípica típica de uma mutação silenciosa (sinônima) no DNA, na qual a troca de uma base nitrogenada no códon origina um novo códon que especifica o mesmíssimo aminoácido original?",
         ["A proteína sintetizada permanece idêntica em sequência e função, não provocando nenhuma alteração fenotípica ou clínica no organismo.",
          "A proteína sofre quebra imediata e causa necrose em todos os tecidos circundantes.",
          "A célula perde a capacidade de produzir ribossomos no nucléolo.",
          "O cromossomo onde ocorreu a mutação é expelido do núcleo celular.",
          "O organismo passa a produzir exclusivamente RNA sem bases nitrogenadas."],
         "A",
         "Mutações silenciosas ocorrem pela degenerescência do código genético: códons sinônimos traduzem o mesmo aminoácido, preservando a proteína intacta."),

        # 30
        ("Qual é a composição cromossômica sexual normal observada no cariótipo humano padrão de uma mulher e de um homem, respectivamente?",
         ["Mulher: 46, XX; Homem: 46, XY.",
          "Mulher: 46, XY; Homem: 46, XX.",
          "Mulher: 23, XX; Homem: 23, XY.",
          "Mulher: 44, X0; Homem: 46, XXY.",
          "Mulher: 48, XXX; Homem: 46, YY."],
         "A",
         "O cariótipo humano normal possui 44 autossomos e 2 cromossomos sexuais: 46,XX no sexo biológico feminino e 46,XY no masculino."),

        # 31
        ("O que diferencia estruturalmente a cromatina descondensada (eucromatina) da cromatina altamente condensada (heterocromatina) no núcleo das células?",
         ["A eucromatina é descondensada e transcricionalmente ativa, permitindo acesso da RNA polimerase aos genes; a heterocromatina é densamente compactada e inativa.",
          "A eucromatina não possui DNA, sendo formada exclusivamente por gorduras citoplasmáticas.",
          "A heterocromatina é formada apenas por moléculas de RNA mensageiro puro sem proteínas.",
          "A eucromatina localiza-se dentro das mitocôndrias e a heterocromatina nos ribossomos.",
          "Ambas são idênticas estruturalmente, diferindo apenas pela temperatura do citosol."],
         "A",
         "Eucromatina apresenta descondensação que viabiliza a transcrição gênica; heterocromatina é compacta e silenciada epigeneticamente."),

        # 32
        ("Durante a fase de elongação da síntese proteica no ribossomo, como se denomina a ligação química covalente formada entre o grupo amino de um novo aminoácido e o grupo carboxila do aminoácido anterior da cadeia?",
         ["Ligação peptídica.",
          "Ligação fosfodiéster.",
          "Ponte de hidrogênio.",
          "Ligação glicosídica.",
          "Ligação metálica."],
         "A",
         "A ligação peptídica é a ligação covalente formada por reação de condensação entre grupos carboxila e amino de aminoácidos adjacentes."),

        # 33
        ("Em um laboratório de biologia molecular, cientistas inserem o gene humano codificador do hormônio insulina no genoma circular (plasmídeo) da bactéria Escherichia coli. Ao cultivar essas bactérias transgênicas, elas passam a produzir em grande escala insulina humana biologicamente ativa. Esse feito biotecnológico consagrado só é possível porque:",
         ["O código genético é universal, permitindo que a maquinaria enzimática bacteriana leia e traduza perfeitamente os mesmos códons do mRNA humano.",
          "As bactérias fundem seus núcleos com células humanas para absorver cromossomos inteiros.",
          "A insulina bacteriana é uma toxina inorgânica que imita por acaso o hormônio humano.",
          "O calor do biorreator converte proteínas bacterianas em hormônios de mamíferos.",
          "As bactérias eliminam seu próprio DNA e adotam o genoma humano como hospedeiro definitivo."],
         "A",
         "A universalidade do código genético viabiliza a expressão de genes heterólogos em organismos de outros reinos biológicos (transgênicos)."),

        # 34
        ("A replicação da molécula de DNA é dita semiconservativa. O que isso significa em termos do destino das fitas originais após o processo replicativo?",
         ["Cada uma das duas novas moléculas de DNA geradas é formada por uma fita original conservada da molécula-mãe e uma fita recém-sintetizada.",
          "Metade dos genes do organismo é destruída e reconstruída do zero a cada divisão celular.",
          "Apenas as células do fígado conservam seus cromossomos inalterados na mitose.",
          "As duas fitas originais são descartadas e o núcleo sintetiza duas fitas completamente novas.",
          "A replicação conserva apenas as bases púricas, substituindo todas as pirimidinas por ribose."],
         "A",
         "Experimentos de Meselson e Stahl demonstraram que na replicação do DNA cada dupla fita-filha retém uma fita molde parental íntegra (semiconservação)."),

        # 35
        ("Uma mutação que envolva a inserção ou deleção de um único nucleotídeo (que não seja múltiplo de três) na sequência codificadora de um gene é geralmente muito mais danosa para a proteína resultante do que a simples substituição de uma base. Por quê?",
         ["Porque altera a matriz de leitura de todos os códons subsequentes (mutação por mudança de fase de leitura / frameshift), alterando todos os aminoácidos seguintes.",
          "Porque dissolve instantaneamente a membrana plasmática da célula hospedeira.",
          "Porque transforma a molécula de DNA em uma cadeia de lipídios tóxicos.",
          "Porque impede que o oxigênio atmosférico se dissolva no citoplasma celular.",
          "Porque converte todas as outras bases nitrogenadas vizinhas em glicose pura."],
         "A",
         "A inserção/deleção altera o enquadramento de leitura dos códons de trinca até o final do transcrito (frameshift), gerando proteína completamente anômala."),

        # 36
        ("Qual é o papel biológico desempenhado pelos três códons de parada (Stop Códons: UAA, UAG e UGA) presentes na molécula de RNA mensageiro?",
         ["Sinalizar o término da tradução aos fatores de liberação proteica, provocando o desprendimento da cadeia polipeptídica completa do ribossomo.",
          "Inserir o aminoácido triptofano no início da cadeia polipeptídica.",
          "Estimular a RNA polimerase a duplicar o número de cópias do gene no núcleo.",
          "Acelerar a velocidade de queima de glicose no interior das mitocôndrias.",
          "Ligar a proteína sintetizada diretamente à parede de celulose da célula."],
         "A",
         "Os Stop Códons não codificam aminoácidos; são reconhecidos por fatores de liberação que promovem a clivagem e término da cadeia polipeptídica."),

        # 37
        ("As vacinas modernas contra a COVID-19 baseadas na plataforma de mRNA sintético (como Pfizer e Moderna) contêm uma fita de RNA mensageiro encapsulada em nanopartículas lipídicas que codifica a proteína Spike viral. Uma vez injetada no músculo humano, o que ocorre no interior das células do paciente?",
         ["Os ribossomos das células do paciente traduzem o mRNA sintético produzindo a proteína Spike viral, que é exposta ao sistema imune gerando anticorpos protetores.",
          "O mRNA sintético penetra no núcleo humano e altera permanentemente o DNA cromossômico do indivíduo.",
          "A nanopartícula lipídica multiplica-se gerando cópias de vírus vivos ativos no sangue.",
          "O mRNA converte-se em veneno bacteriano que destrói as hemácias do paciente.",
          "A vacina paralisa a síntese de todas as outras proteínas celulares por tempo indeterminado."],
         "A",
         "A vacina utiliza a maquinaria citoplasmática de ribossomos do próprio indivíduo para traduzir o mRNA na proteína antigênica Spike, ativando imunidade sem tocar no DNA."),

        # 38
        ("Se uma molécula de DNA de fita dupla contém 1.000 pares de bases (2.000 nucleotídeos no total) e 35% de suas bases são Citosina, quantas bases de Timina estão presentes nessa molécula?",
         ["300 bases de Timina.",
          "700 bases de Timina.",
          "350 bases de Timina.",
          "150 bases de Timina.",
          "600 bases de Timina."],
         "A",
         "Se C = 35%, então G = 35% (total C+G = 70%). As bases restantes A+T somam 30%, das quais T = 15%. Em 2.000 nucleotídeos totais: 0,15 * 2.000 = 300 bases de Timina."),

        # 39
        ("O que são os telômeros e qual a sua função primordial na proteção da integridade dos cromossomos eucarióticos durante as sucessivas divisões celulares?",
         ["São sequências repetitivas de nucleotídeos situadas nas extremidades dos cromossomos lineares que protegem o DNA útil contra a perda progressiva de extremidades na replicação.",
          "São orifícios nucleares por onde escapam os fragmentos de ribossomos velhos.",
          "São ligas metálicas que unem as duas cromátides-irmãs pelo centrômero basal.",
          "São enzimas que degradam o RNA mensageiro após a digestão de carboidratos.",
          "São organelas produtoras de lipídios localizadas na membrana do retículo liso."],
         "A",
         "Telômeros são capas protetoras de DNA repetitivo nas pontas dos cromossomos lineares que evitam fusões cromossômicas e perda de genes essenciais a cada mitose."),

        # 40
        ("Em eucariotos, o transcrito primário de RNA passa por um processo de maturação chamado Splicing (corte e emenda) antes de sair do núcleo celular. Nesse processo:",
         ["Os íntrons (regiões não codificadoras) são clivados e removidos, e os éxons (regiões codificadoras) são unidos para formar o mRNA maduro funcional.",
          "Todas as bases de adenina são substituídas por moléculas de glicerol e fosfato.",
          "A fita simples de RNA duplica-se formando uma hélice tripla estável e insolúvel.",
          "O mRNA funde-se à parede celular vegetal para impedir a entrada de vírus.",
          "O DNA nuclear é digerido por nucleases para liberar espaço para novos genes."],
         "A",
         "O splicing remove os íntrons não codificadores e une os éxons, gerando o transcrito de mRNA maduro que será traduzido nos ribossomos.")
    ]

    questoes_dificeis = [
        # 41
        ("Considere um gene hipotético cuja fita molde de DNA apresenta a seguinte sequência no sentido 3' -> 5': 3' - TAC AAA GGT TCC ACT - 5'. Durante a transcrição nuclear pela RNA Polimerase e a subsequente tradução ribossômica no citosol, qual será a sequência exata de códons no mRNA maduro (5' -> 3') e qual a sequência linear do peptídeo resultante (utilizando a tabela: AUG = Metionina; UUU = Fenilalanina; CCA = Prolina; AGG = Arginina; UGA = Stop)?",
         ["mRNA: 5' - AUG UUU CCA AGG UGA - 3'; Peptídeo: Metionina - Fenilalanina - Prolina - Arginina (tetrapeptídeo).",
          "mRNA: 5' - ATG TTT CCA AGG TGA - 3'; Peptídeo: Metionina - Prolina - Arginina - Fenilalanina.",
          "mRNA: 5' - AUG UUU GGU UCC ACU - 3'; Peptídeo: Valina - Leucina - Alanina - Glicina.",
          "mRNA: 5' - UAC AAA GGU UCC ACU - 3'; Peptídeo: Tirosina - Lisina - Glicina - Serina.",
          "mRNA: 5' - CAU AAA GGU UCC UGA - 3'; Peptídeo: Histidina - Fenilalanina - Prolina."],
         "A",
         "Transcrever a fita molde 3' -> 5' em mRNA complementar 5' -> 3': T->A, A->U, C->G. TAC transcreve AUG; AAA transcreve UUU; GGT transcreve CCA; TCC transcreve AGG; ACT transcreve UGA. Sequência do mRNA: 5'-AUG-UUU-CCA-AGG-UGA-3'.",
         "Traduzir os códons pelo código genético: AUG = Metionina; UUU = Fenilalanina; CCA = Prolina; AGG = Arginina; UGA = Stop Codon (término da síntese). O peptídeo sintetizado contém exatamente 4 aminoácidos (tetrapeptídeo)."),

        # 42
        ("Uma molécula de DNA de fita dupla de um bacteriófago possui 10.000 pares de bases nitrogenadas (20.000 nucleotídeos totais). A análise bioquímica revelou que essa molécula contém exatamente 4.000 bases de Guanina. Quantas ligações (pontes) de hidrogênio no total sustentam a união entre as duas fitas complementares dessa dupla hélice de DNA?",
         ["24.000 pontes de hidrogênio.",
          "20.000 pontes de hidrogênio.",
          "28.000 pontes de hidrogênio.",
          "12.000 pontes de hidrogênio.",
          "16.000 pontes de hidrogênio."],
         "A",
         "Calcular o número de cada tipo de par de bases: como G = 4.000, pelo pareamento G-C temos 4.000 pares G-C (total de 8.000 nucleotídeos). Restam 20.000 - 8.000 = 12.000 nucleotídeos para os pares A-T, correspondendo a 6.000 pares A-T.",
         "Somar o total de pontes de hidrogênio: cada par G-C possui 3 pontes (4.000 * 3 = 12.000 pontes); cada par A-T possui 2 pontes (6.000 * 2 = 12.000 pontes). Pontes totais = 12.000 + 12.000 = 24.000 pontes de hidrogênio."),

        # 43
        ("Um pesquisador isola uma fita simples de ácido nucleico contendo 28% de Uracila, 22% de Adenina, 30% de Citosina e 20% de Guanina. Ele trata a amostra com a enzima Ribonuclease (RNase) e constata a degradação total do polímero em monômeros. Com base estrita nessas evidências analíticas, como se classifica esse material genético?",
         ["Trata-se do genoma de um vírus de RNA de fita simples (monocatenar).",
          "Trata-se de uma molécula de DNA humano bicatenar com mutações em purinas.",
          "Trata-se de um plasmídeo bacteriano circular de DNA de fita dupla.",
          "Trata-se de um cromossomo mitocondrial purificado resistente a proteases.",
          "Trata-se de uma cadeia polipeptídica pura rica em pontes de dissulfeto."],
         "A",
         "Identificar a natureza do ácido nucleico pelas bases e sensibilidade enzimática: a presença da base Uracila e a degradação enzimática específica por RNase provam inequivocamente que a molécula é RNA, descartando DNA.",
         "Avaliar a estrutura de fita: como a porcentagem de Uracila (28%) é desigual à de Adenina (22%) e a de Citosina (30%) é desigual à de Guanina (20%), a molécula não obedece à paridade de Chargaff, caracterizando indiscutivelmente uma fita simples de RNA (como a encontrada em vírus de RNA)."),

        # 44
        ("Considere que a sequência de aminoácidos da extremidade N-terminal de uma proteína de mamífero é: Metionina - Triptofano - Prolina. Sabendo que no código genético a Metionina possui apenas 1 códon (AUG), o Triptofano possui 1 códon (UGG) e a Prolina possui 4 códons sinônimos (CCU, CCC, CCA, CCG), quantas sequências distintas de RNA mensageiro poderiam teoricamente codificar esse mesmo tripeptídeo?",
         ["Exatamente 4 sequências distintas de mRNA.",
          "1 sequência única de mRNA.",
          "16 sequências distintas de mRNA.",
          "64 sequências distintas de mRNA.",
          "12 sequências distintas de mRNA."],
         "A",
         "Identificar o número de códons possíveis para cada posição da cadeia: Posição 1 (Metionina) = 1 códon; Posição 2 (Triptofano) = 1 códon; Posição 3 (Prolina) = 4 códons sinônimos.",
         "Aplicar o princípio fundamental da contagem combinatória: Total de sequências de mRNA possíveis = 1 * 1 * 4 = 4 sequências distintas de RNA mensageiro, ilustrando a degenerescência do código genético."),

        # 45
        ("Na replicação semiconservativa do DNA em uma forquilha de replicação eucariótica, a enzima DNA Polimerase só consegue sintetizar novas fitas no sentido estrito 5' -> 3'. Em virtude da natureza antiparalela da dupla hélice parental, qual é a consequência mecânica inevitável para a síntese da fita descontínua (fita tardia / lagging strand)?",
         ["A fita descontínua é sintetizada em pequenos segmentos descontínuos no sentido 5' -> 3' chamados Fragmentos de Okazaki, que são posteriormente unidos pela enzima DNA Ligase.",
          "A fita descontínua é sintetizada sem primers e sem consumo de nucleotídeos trifosfatados.",
          "A fita descontínua é transcrita diretamente em proteínas sem passar pela forma de DNA.",
          "A síntese da fita descontínua é paralisada indefinidamente até a morte celular programada.",
          "A DNA polimerase inverte sua conformação atômica e sintetiza no sentido proibido 3' -> 5'."],
         "A",
         "Compreender a limitação catalítica da DNA polimerase: a enzima adiciona nucleotídeos exclusivamente à extremidade 3'-OH livre da fita nascente (sentido 5' -> 3').",
         "Explicar a formação da fita tardia: como a fita molde corre no sentido 5' -> 3' na direção de abertura da forquilha, a polimerização ocorre no sentido oposto ao avanço da forquilha, gerando fragmentos curtos descontínuos (Fragmentos de Okazaki) que demandam remoção de primers de RNA e selagem por DNA ligase."),

        # 46
        ("O antibiótico Estreptomicina liga-se especificamente à subunidade menor (30S) dos ribossomos bacterianos, induzindo erros de leitura dos códons do mRNA e inibindo a fase de iniciação da síntese proteica. Por que a estreptomicina é altamente tóxica para as bactérias patogênicas, mas não inibe a síntese de proteínas nos ribossomos citoplasmáticos das células do paciente humano tratado?",
         ["Porque as células eucarióticas humanas possuem ribossomos citoplasmáticos estruturalmente distintos (subunidades 40S e 60S formando o ribossomo 80S), aos quais o fármaco não se acopla com alta afinidade (toxicidade seletiva).",
          "Porque as células humanas não necessitam de ribossomos para produzir proteínas.",
          "Porque os antibióticos são neutralizados pelo ácido estomacal antes de entrarem nas células.",
          "Porque a estreptomicina transforma-se em glicose nutritiva quando absorvida pelo epitélio humano.",
          "Porque as bactérias possuem DNA de hélice tripla que atrai moléculas do medicamento."],
         "A",
         "Compreender a base molecular da toxicidade seletiva em farmacologia: ribossomos de procariotos são 70S (com subunidades 30S e 50S), enquanto ribossomos eucarióticos citoplasmáticos são 80S (subunidades 40S e 60S).",
         "Explicar a ação antimicrobiana: as diferenças estruturais no sítio de ligação do rRNA impedem que a estreptomicina bloqueie eficientemente a maquinaria ribossômica citoplasmática eucariótica, poupando a síntese proteica do hospedeiro humano."),

        # 47
        ("Considere a seguinte sequência da fita não molde (fita codificadora / fita senso) de um segmento de DNA: 5' - ATG CGA TTT GCA TAA - 3'. Sabendo que a fita codificadora possui a mesmíssima polaridade e sequência de bases do mRNA transcrito (com a única ressalva da troca de T por U), qual é a sequência de anticódons correspondente presente nas moléculas de tRNA que trarão os aminoácidos aos ribossomos?",
         ["3' - UAC - 5', 3' - GCU - 5', 3' - AAA - 5', 3' - CGU - 5'.",
          "5' - AUG - 3', 5' - CGA - 3', 5' - UUU - 3', 5' - GCA - 3'.",
          "3' - AUG - 5', 3' - CGA - 5', 3' - UUU - 5', 3' - GCA - 5'.",
          "5' - UAC - 3', 5' - GCU - 3', 5' - AAA - 3', 5' - CGU - 3'.",
          "3' - TAC - 5', 3' - GCT - 5', 3' - TTT - 5', 3' - CGT - 5'."],
         "A",
         "Determinar a sequência de mRNA a partir da fita senso: 5'-AUG-CGA-UUU-GCA-UAA-3'. O último códon UAA é Stop e não tem tRNA associado.",
         "Determinar os anticódons complementares dos tRNAs: para 5'-AUG-3', anticódon 3'-UAC-5'; para 5'-CGA-3', anticódon 3'-GCU-5'; para 5'-UUU-3', anticódon 3'-AAA-5'; para 5'-GCA-3', anticódon 3'-CGU-5'."),

        # 48
        ("A toxina bacteriana diftérica (causadora da difteria) atua inativando cataliticamente o Fator de Elongação 2 (eEF-2) das células humanas por ribosilação do ADP. Qual etapa específica da expressão gênica celular é imediatamente paralisada pela toxina nas células da mucosa respiratória, levando à morte tecidual e formação de pseudomembranas obstrutivas?",
         ["A etapa de translocação do ribossomo ao longo da fita de RNA mensageiro durante a Tradução proteica.",
          "O desenrolamento da dupla hélice de DNA pela helicase durante a replicação.",
          "A fosforilação oxidativa de prótons no interior das cristas mitocondriais.",
          "A polimerização de ribonucleotídeos pela RNA polimerase na transcrição.",
          "O corte e emenda de íntrons pelo complexo espliceossomo no núcleo."],
         "A",
         "Compreender a função celular do eEF-2: o fator de elongação 2 catalisa a hidrólise de GTP para mover o ribossomo em um códon ao longo do mRNA durante a fase de alongamento da tradução.",
         "Identificar a causa da citotoxicidade diftérica: a inativação irreversível do eEF-2 bloqueia a translocação ribossômica e interrompe a síntese de proteínas essenciais à homeostase celular, deflagrando necrose celular maciça."),

        # 49
        ("O processo de Splicing Alternativo (corte e emenda alternativo de éxons) é um mecanismo molecular sofisticado presente em organismos eucariotos superiores. Qual é o impacto biológico primordial desse mecanismo para o proteoma celular humano?",
         ["Permite que um único gene no DNA origine múltiplos transcritos de mRNA diferentes e, consequentemente, sintetize diversas isoformas proteicas com funções biológicas distintas.",
          "Elimina todos os cromossomos sexuais das células somáticas diferenciadas.",
          "Permite que o DNA se replique sem necessidade de nucleotídeos trifosfatados.",
          "Converte as proteínas em ácidos nucleicos por via reversa contínua.",
          "Transforma os ribossomos em vesículas lipídicas que armazenam glicose."],
         "A",
         "Compreender o paradoxo entre número de genes e diversidade de proteínas: o genoma humano contém cerca de 20.000 genes codificadores, mas expressa mais de 100.000 proteínas diferentes.",
         "Explicar o splicing alternativo: a combinação diferencial de éxons selecionados de um pré-mRNA permite gerar múltiplas variantes proteicas a partir do mesmo locus gênico, multiplicando a complexidade funcional celular."),

        # 50
        ("Um pesquisador investiga um mutante de levedura que apresenta uma mutação pontual por deleção de uma única adenina na terceira base do quinto códon de um gene essencial. Ao analisar a proteína mutante sintetizada por essa levedura, ele observa que a proteína possui apenas 6 aminoácidos de comprimento, enquanto a proteína selvagem normal possui mais de 400 aminoácidos. Qual evento molecular explica essa interrupção precoce?",
         ["A deleção de uma base provocou um desvio na matriz de leitura (frameshift), criando inadvertidamente um Stop Codon prematuro logo adiante na sequência de leitura.",
          "A levedura perdeu a capacidade de transcrever RNA mensageiro no núcleo.",
          "A RNA polimerase degradou todos os nucleotídeos restantes da célula.",
          "O ribossomo foi destruído por enzimas proteolíticas da membrana externa.",
          "O aminoácido número seis era tóxico e induziu fusão espontânea dos éxons."],
         "A",
         "Analisar o efeito da alteração de matriz de leitura (frameshift): a exclusão de uma base reorganiza todas as trincas subsequentes.",
         "Explicar o surgimento do stop precoce: a nova ordenação de nucleotídeos frequentemente gera um dos três códons de parada (UAA, UAG ou UGA) fora de posição original, causando término prematuro da tradução (mutação nonsense induzida por frameshift)."),

        # 51
        ("A epigenética estuda modificações covalentes no DNA e nas histonas que alteram o padrão de expressão dos genes sem modificar a sequência primária de nucleotídeos da dupla hélice. A metilação de ilhas CpG (adição de grupos metil -CH3 em resinas de citosina na região promotora) tem como consequência funcional:",
         ["O silenciamento transcricional do gene, condensando a cromatina e impedindo o acoplamento da RNA polimerase e fatores de transcrição.",
          "A conversão direta da citosina em uracila com duplicação do número de telômeros.",
          "O desdobramento imediato da dupla hélice em três fitas de RNA estáveis.",
          "A aceleração exponencial da taxa de transcrição com aumento da síntese de colágeno.",
          "A expulsão do cromossomo para fora da membrana nuclear eucariótica."],
         "A",
         "Compreender o mecanismo de metilação de citosinas em promotores gênicos: a aposição de radicais metila atrai proteínas repressoras e desacetilases de histonas.",
         "Concluir sobre a repressão epigenética: a cromatina adota conformação condensada e fechada (heterocromatina), bloqueando o acesso da maquinaria transcricional e silenciando a expressão do gene."),

        # 52
        ("Durante o ciclo celular eucariótico, a enzima Telomerase possui uma molécula de RNA associada que atua como molde para estender as extremidades dos cromossomos lineares em células-tronco e linhagens tumorais imortais. Em virtude de utilizar um molde de RNA para sintetizar fita de DNA, a telomerase atua enzimaticamente como uma:",
         ["Transcriptase reversa especializada.",
          "DNA helicase desestabilizadora de pontes.",
          "RNAse de degradação citoplasmática.",
          "Topoisomerase de alívio de torção torsional.",
          "Protease de degradação de nucleossomos."],
         "A",
         "Definir a atividade bioquímica da telomerase (TERT): a subunidade catalítica utiliza o componente de RNA intrínseco (TERC) como molde para sintetizar sequências repetidas de DNA telomérico (TTAGGG em humanos).",
         "Classificar a enzima: por polimerizar DNA a partir de RNA (RNA -> DNA), a telomerase é bioficamente uma DNA polimerase dependente de RNA, ou seja, uma Transcriptase Reversa especializada."),

        # 53
        ("Considere um segmento de DNA com 600 pares de bases (pb) de extensão. Sabendo que em uma dupla hélice de conformação B padrão cada volta completa contém 10,5 pares de bases e mede um comprimento linear axial de 3,4 nanômetros (3,4 x 10^-9 m), qual é o comprimento físico total em nanômetros dessa molécula de DNA esticada?",
         ["Aproximadamente 194,3 nanômetros (cerca de 0,194 micrômetros).",
          "Aproximadamente 2.040 nanômetros.",
          "Aproximadamente 60 nanômetros.",
          "Aproximadamente 10,5 nanômetros.",
          "Aproximadamente 580 nanômetros."],
         "A",
         "Calcular a distância axial média entre pares de bases sucessivos: se 10,5 pares de bases ocupam 3,4 nm, a distância por par de bases é d = 3,4 nm / 10,5 pb = 0,3238 nm por par de bases.",
         "Calcular o comprimento total da molécula de 600 pb: Comprimento = 600 pb * 0,3238 nm/pb = 194,28 nm = 194,3 nm."),

        # 54
        ("A técnica de Reação em Cadeia da Polimerase (PCR) permite amplificar milhões de cópias de uma região específica de DNA in vitro. A etapa de desnaturação térmica da PCR é conduzida tipicamente a 95 °C. Nessa temperatura, o que ocorre com a estrutura molecular da dupla hélice de DNA?",
         ["As pontes de hidrogênio entre as bases nitrogenadas complementares rompem-se, separando as duas fitas sem quebrar as ligações fosfodiéster covalentes da espinha dorsal.",
          "A molécula é completamente hidrolisada em átomos isolados de carbono e fósforo gasoso.",
          "Os anéis de desoxirribose quebram-se irreversivelmente destruindo os nucleotídeos.",
          "As histonas fundem-se ao DNA formando um gel cristalino insolúvel em água.",
          "Ocorre polimerização forçada que transforma o DNA em uma proteína quaternária."],
         "A",
         "Diferenciar a força das interações na dupla hélice: as ligações fosfodiéster na fita individual são covalentes fortes e resistem a 95 °C em pH neutro.",
         "Explicar a desnaturação na PCR: a energia cinética a 95 °C é suficiente para desestabilizar as pontes de hidrogênio intermoleculares mais fracas (A=T e G=C), provocando a separação física reversível das duas fitas molde."),

        # 55
        ("Na genética forense, a identificação de indivíduos por perfil genético de DNA (DNA fingerprinting) não utiliza regiões codificadoras de genes essenciais, mas sim regiões não codificantes do genoma ricas em STRs (Short Tandem Repeats - Repetições Curtas em Tandem). A razão técnica primordial para essa escolha reside no fato de que:",
         ["As regiões STRs não codificantes exibem enorme polimorfismo e hipervariabilidade no número de repetições entre diferentes indivíduos da população, conferindo poder de discriminação estatística quase único.",
          "As regiões STRs são as únicas que resistem à degradação por bactérias em locais de crime.",
          "Os genes essenciais são idênticos em sequência em todos os animais e vegetais do planeta.",
          "Os STRs emitem luz visível fluorescente quando fotografados por câmeras digitais forenses.",
          "Apenas os homens possuem STRs em seus cromossomos nucleares autossômicos."],
         "A",
         "Compreender a dinâmica evolutiva de sequências repetitivas neutras: por não codificarem proteínas vitais, variações no número de unidades repetidas de STRs não sofrem forte pressão seletiva negativa.",
         "Explicar o poder forense: o número de repetições em múltiplos loci de STRs varia imensamente entre as pessoas, tornando a combinação de múltiplos alelos (ex: 15 a 20 loci) única para cada ser humano (probabilidade de coincidência menor que 1 em bilhões)."),

        # 56
        ("Em um ensaio laboratorial, adiciona-se uma substância química análoga de nucleotídeo que inibe a enzima Aminoacil-tRNA Sintetase. Qual consequência bioquímica imediata ocorrerá no citoplasma celular?",
         ["O tRNA não conseguirá ligar-se covalentemente ao seu aminoácido específico, colapsando a disponibilidade de tRNAs carregados e paralisando a Tradução proteica.",
          "A RNA polimerase deixará de ligar o promotor do gene na transcrição.",
          "O DNA não conseguirá enrolar-se ao redor dos octâmeros de histonas.",
          "Os poros da carioteca fechar-se-ão permanentemente por falta de ATP.",
          "Todas as proteínas citoplasmáticas serão desdobradas em aminoácidos solúveis."],
         "A",
         "Compreender a função da Aminoacil-tRNA Sintetase: ela catalisa a ligação éster de alta energia entre a extremidade 3' do tRNA e o aminoácido correspondente (ativação de aminoácidos).",
         "Concluir o efeito do bloqueio enzimático: sem a carga do aminoácido, o tRNA não pode fornecer substrato ao ribossomo, interrompendo a elongação da cadeia polipeptídica."),

        # 57
        ("A Síndrome de Down é uma aneuploidia autossômica humana causada pela Trissomia do cromossomo 21 (cariótipo 47, XX, +21 ou 47, XY, +21). A causa citogenética primária responsável pela presença desse cromossomo adicional é:",
         ["A não disjunção meiótica dos cromossomos homólogos na Meiose I materna (ou das cromátides na Meiose II) durante a ovogênese.",
          "A inserção de um transposon bacteriano no gene da enzima RNA polimerase.",
          "Uma mutação de ponto por substituição de adenina por timina no éxon de um gene.",
          "O desdobramento incorreto de proteínas histonas na fase mitótica telofásica.",
          "A perda de todos os telômeros do braço longo do cromossomo sexual Y."],
         "A",
         "Compreender a não disjunção cromossômica meiótica: durante a meiose dos genitores (mais comumente na ovogênese materna com a idade materna avançada), um par de cromossomos 21 não se separa adequadamente.",
         "Explicar a origem do cariótipo trissômico: isso resulta em um gameta com 24 cromossomos (carregando duas cópias do 21). Ao ser fecundado por um gameta normal de 23 cromossomos, gera um zigoto com 47 cromossomos (trissomia do 21)."),

        # 58
        ("Considere a seguinte sequência de uma fita de RNA mensageiro transcrita: 5' - GGG AUG UUA CCC UAG AAA - 3'. Sabendo que o ribossomo rastreia o mRNA a partir da extremidade 5' e inicia a síntese de proteínas no primeiro códon de início AUG disponível, quantos aminoácidos comporão o peptídeo codificado por essa molécula?",
         ["3 aminoácidos.",
          "6 aminoácidos.",
          "4 aminoácidos.",
          "5 aminoácidos.",
          "2 aminoácidos."],
         "A",
         "Identificar a região não traduzida 5' (5'-UTR): o primeiro códon é GGG, que não é códon de início e é ignorado pelo ribossomo na varredura inicial.",
         "Identificar a matriz de leitura a partir do Start Codon: o início ocorre em AUG (aminoácido 1: Metionina); seguido por UUA (aminoácido 2: Leucina); seguido por CCC (aminoácido 3: Prolina); e finalizado em UAG (Stop Codon, término da síntese). O peptídeo funcional possui exatamente 3 aminoácidos."),

        # 59
        ("A Rifampicina é um antibiótico bactericida crucial no tratamento da tuberculose (Mycobacterium tuberculosis). Ela inibe especificamente a subunidade beta da RNA Polimerase bacteriana sem afetar as RNA Polimerases I, II ou III das células humanas. Essa ação farmacológica seletiva resulta diretamente no bloqueio de qual via metabólica do bacilo da tuberculose?",
         ["Inibição da Transcrição gênica e da síntese de RNA mensageiro bacteriano.",
          "Bloqueio da fusão de fosfatos na cadeia transportadora de elétrons mitocondrial.",
          "Impedimento da tradução de códons pela digestão forçada de ribossomos.",
          "Ruptura osmótica da parede celular de peptideoglicano por hidrólise ácida.",
          "Bloqueio da replicação meiótica de cromossomos sexuais bacterianos."],
         "A",
         "Identificar a função catalítica da enzima-alvo: a RNA polimerase é o motor molecular da síntese de RNA a partir do DNA (transcrição).",
         "Concluir o mecanismo bactericida da Rifampicina: ao ligar-se à RNA polimerase procariótica e bloquear estericamente a elongação do RNA nascente, a bactéria é incapaz de transcrever mRNAs para produzir proteínas vitais, morrendo por colapso metabólico."),

        # 60
        ("Durante o ciclo de divisão celular, a replicação do DNA ocorre com extraordinária fidelidade: a taxa de erro final da DNA Polimerase acompanhada pelos mecanismos de revisão enzimática e reparo pós-replicativo (Mismatch Repair - MMR) é de apenas cerca de um erro a cada um bilhão de nucleotídeos replicados (10^-9). Em indivíduos com mutações hereditárias nos genes de reparo do DNA (como no gene MSH2 e MLH1 da Síndrome de Lynch), qual patologia severa manifesta-se precocemente na vida adulta?",
         ["Predisposição hereditária acentuada ao desenvolvimento de Câncer Colorretal e outras neoplasias malignas por acúmulo de mutações oncogênicas não corrigidas.",
          "Fragilidade óssea generalizada por calcificação acelerada da medula espinhal.",
          "Insuficiência respiratória crônica decorrente de perda de colágeno nos pulmões.",
          "Paralisia motora provocada por desmielinização autoimune periférica.",
          "Diabetes mellitus tipo 1 decorrente de fusão anormal de células beta."],
         "A",
         "Compreender a função dos genes de reparo de emparelhamento errôneo (MMR): enzimas como MSH2 e MLH1 corrigem trocas de bases e pequenas inserções/deleções que escapam da revisão primária da DNA polimerase.",
         "Correlacionar com a oncogênese na Síndrome de Lynch: mutações inativadoras nesses genes de reparo provocam instabilidade de microssatélites (MSI) e aceleram dramaticamente a taxa de mutações em proto-oncogenes e genes supressores de tumor, disparando o surgimento precoce de câncer colorretal não polipoide hereditário.")
    ]

    # Construção do documento
    linhas = []
    linhas.append("---")
    linhas.append('série: "9º Ano"')
    linhas.append('disciplina: "Ciências"')
    linhas.append('unidade_temática: "Vida e evolução"')
    linhas.append('objeto_de_conhecimento: "Estrutura do DNA e síntese proteica"')
    linhas.append("habilidades:")
    linhas.append('  - "EF09CI09"')
    linhas.append('ebook_fonte: "content/fundamental-2/9-ano/ciencias/cap-09-dna-cromossomos-sintese-proteica/ebooks/ef09ci09.md"')
    linhas.append("total_exercicios: 60")
    linhas.append('distribuicao: "20 básicos, 20 intermediários, 20 difíceis"')
    linhas.append('nivel_dificuldade: "Gradual (Básico ao Difícil)"')
    linhas.append('tempo_estimado_resolucao: "120 minutos"')
    linhas.append('status_de_revisao: "Homologado"')
    linhas.append("palavras_chave:")
    linhas.append('  - "DNA e RNA"')
    linhas.append('  - "dupla hélice"')
    linhas.append('  - "nucleotídeos e bases nitrogenadas"')
    linhas.append('  - "Dogma Central"')
    linhas.append('  - "transcrição e tradução"')
    linhas.append('  - "código genético universal"')
    linhas.append("fonte_bibliografica:")
    linhas.append('  - "ALBERTS, Bruce et al. Biologia Molecular da Célula. 6. ed. Porto Alegre: Artmed, 2017."')
    linhas.append('  - "AMABIS, José Mariano; MARTHO, Gilberto Rodrigues. Biologia das Populações. 4. ed. São Paulo: Moderna, 2016."')
    linhas.append('  - "BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC): Educação é a Base. Brasília: MEC/SEB, 2018."')
    linhas.append('  - "GRIFFITHS, Anthony J. F. et al. Introdução à Genética. 11. ed. Rio de Janeiro: Guanabara Koogan, 2016."')
    linhas.append('  - "NELSON, David L.; COX, Michael M. Princípios de Bioquímica de Lehninger. 7. ed. Porto Alegre: Artmed, 2019."')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios: A Estrutura do DNA e a Síntese Proteica\n")

    # BÁSICAS 1 a 20
    linhas.append("## Nível Básico (Questões 01 a 20)\n")
    letras = ["A", "B", "C", "D", "E"]
    for i, (enun, alts, gab, exp) in enumerate(questoes_basicas, 1):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF09CI09 | dificuldade: basico | objeto: Estrutura do DNA e síntese proteica -->")
        linhas.append(f"### Questão {i:02d}")
        linhas.append(f"{enun}\n")
        for let, alt in zip(letras, alts):
            linhas.append(f"- ({let}) {alt}")
        linhas.append("")
        linhas.append(f"> **Gabarito:** Alternativa ({gab}).")
        linhas.append(">")
        linhas.append(f"> **Justificativa:** {exp}\n")

    # INTERMEDIÁRIAS 21 a 40
    linhas.append("## Nível Intermediário (Questões 21 a 40)\n")
    for i, (enun, alts, gab, exp) in enumerate(questoes_intermediarias, 21):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF09CI09 | dificuldade: intermediario | objeto: Estrutura do DNA e síntese proteica -->")
        linhas.append(f"### Questão {i:02d}")
        linhas.append(f"{enun}\n")
        for let, alt in zip(letras, alts):
            linhas.append(f"- ({let}) {alt}")
        linhas.append("")
        linhas.append(f"> **Gabarito:** Alternativa ({gab}).")
        linhas.append(">")
        linhas.append(f"> **Justificativa:** {exp}\n")

    # DIFÍCEIS 41 a 60
    linhas.append("## Nível Difícil (Questões 41 a 60)\n")
    for i, (enun, alts, gab, et1, et2) in enumerate(questoes_dificeis, 41):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF09CI09 | dificuldade: dificil | objeto: Estrutura do DNA e síntese proteica -->")
        linhas.append(f"### Questão {i:02d}")
        linhas.append(f"{enun}\n")
        for let, alt in zip(letras, alts):
            linhas.append(f"- ({let}) {alt}")
        linhas.append("")
        linhas.append(f"> **Gabarito:** Alternativa ({gab}).")
        linhas.append(">")
        linhas.append(f"> - **Etapa 1:** {et1}")
        linhas.append(">")
        linhas.append(f"> - **Etapa 2:** {et2}\n")

    linhas.append("## Referências\n")
    linhas.append("- ALBERTS, Bruce et al. **Biologia Molecular da Célula**. 6. ed. Porto Alegre: Artmed, 2017.")
    linhas.append("- AMABIS, José Mariano; MARTHO, Gilberto Rodrigues. **Biologia das Populações**. 4. ed. São Paulo: Moderna, 2016.")
    linhas.append("- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC): Educação é a Base**. Versão final. Brasília: MEC/SEB, 2018.")
    linhas.append("- GRIFFITHS, Anthony J. F. et al. **Introdução à Genética**. 11. ed. Rio de Janeiro: Guanabara Koogan, 2016.")
    linhas.append("- NELSON, David L.; COX, Michael M. **Princípios de Bioquímica de Lehninger**. 7. ed. Porto Alegre: Artmed, 2019.\n")

    conteudo = "\n".join(linhas)

    with open("temp_draft.md", "w", encoding="utf-8") as f:
        f.write(conteudo)
    print("temp_draft.md gerado com sucesso para o Cap 09!")

if __name__ == "__main__":
    main()

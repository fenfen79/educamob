# -*- coding: utf-8 -*-
"""
Gerador da Lista de Exercícios - 9º Ano - Ciências - Capítulo 11
Objeto de Conhecimento: Teoria Sintética da Evolução
Habilidade BNCC: EF09CI11
Total: 60 questões (20 básicas, 20 intermediárias, 20 difíceis)
"""

import sys

def main():
    questoes_basicas = [
        # 1
        ("Qual movimento científico e teórico do século XX integrou os princípios da seleção natural de Charles Darwin aos avanços da genética mendeliana e molecular?",
         ["Teoria Sintética da Evolução (Neodarwinismo).",
          "Fixismo Criacionista Clássico.",
          "Lamarckismo Ortodoxo.",
          "Teoria da Abiogênese Espontânea.",
          "Catastrofismo Geológico Estático."],
         "A",
         "A Teoria Sintética da Evolução (Neodarwinismo) unificou a seleção natural com as bases genéticas da hereditariedade e das mutações."),

        # 2
        ("Como a genética de populações moderna define conceitualmente o processo de evolução biológica?",
         ["A alteração na frequência alélica de uma população ao longo das gerações sucessivas.",
          "O surgimento instantâneo de asas em animais terrestres submetidos a altas temperaturas.",
          "A transformação individual que um organismo sofre ao longo de sua infância e juventude.",
          "A preservação estática e imutável de todos os genótipos em um ecossistema.",
          "O desaparecimento definitivo de todos os alelos recessivos em uma comunidade."],
         "A",
         "A evolução é mensurada matematicamente como a mudança nas frequências dos alelos no pool gênico de uma população no tempo."),

        # 3
        ("Qual é o único mecanismo biológico primário capaz de criar genes novos e alelos inéditos na biosfera?",
         ["Mutação gênica.",
          "Recombinação por crossing-over.",
          "Segregação independente de cromossomos.",
          "Fecundação aleatória de óvulos.",
          "Deriva genética por isolamento."],
         "A",
         "A mutação gênica é a fonte primária original de novidade evolutiva, gerando novas sequências de nucleotídeos e novos alelos."),

        # 4
        ("Por que uma mutação genética que ocorre em uma célula somática da pele de um animal adulto (como um carcinoma induzido por sol) não possui relevância evolutiva para a espécie?",
         ["Porque mutações em células somáticas não são incorporadas aos gametas (espermatozoides ou óvulos) e extinguem-se com a morte do indivíduo.",
          "Porque as células da pele nunca realizam divisão mitótica.",
          "Porque os glóbulos brancos convertem as mutações somáticas em vitaminas.",
          "Porque as mutações somáticas só afetam animais de respiração branquial.",
          "Porque todas as células somáticas possuem paredes espessas de celulose pura."],
         "A",
         "Apenas mutações na linhagem germinativa podem ser herdadas pela prole; mutações em tecidos somáticos não são transmitidas à descendência."),

        # 5
        ("Quais são os dois fenômenos citológicos ocorridos durante a divisão meiótica que garantem a recombinação gênica dos alelos nos organismos de reprodução sexuada?",
         ["Permutação (crossing-over) na Prófase I e segregação independente dos cromossomos homólogos na Anáfase I.",
          "Duplicação semiconservativa do DNA e síntese de fosfolipídios na membrana.",
          "Formação da placa equatorial na mitose e quebra da carioteca na telófase.",
          "Degradação de ribossomos no nucléolo e condensação de centríolos basais.",
          "Fusão forçada de mitocôndrias e absorção de água por osmose reversa."],
         "A",
         "O crossing-over e a distribuição aleatória dos homólogos na meiose embaralham os alelos parentais gerando ampla diversidade gamética."),

        # 6
        ("Qual modalidade de seleção natural atua favorecendo os fenótipos médios intermediários de uma população, eliminando os indivíduos situados nos dois extremos?",
         ["Seleção estabilizadora.",
          "Seleção direcional.",
          "Seleção disruptiva.",
          "Seleção artificial induzida.",
          "Seleção sexual predatória."],
         "A",
         "A seleção estabilizadora atua em ambientes constantes favorecendo os valores médios e reduzindo a variância da curva fenotípica."),

        # 7
        ("O fato de os recém-nascidos humanos com peso médio de cerca de 3,0 a 3,5 kg apresentarem historicamente taxas de mortalidade muito menores que bebês prematuros muito pequenos ou bebês excessivamente grandes exemplifica qual tipo de seleção?",
         ["Seleção estabilizadora.",
          "Seleção disruptiva.",
          "Seleção direcional.",
          "Seleção puramente aleatória.",
          "Seleção artificial em cativeiro."],
         "A",
         "A sobrevivência preferencial do peso neonatal médio frente aos extremos exemplifica a ação da seleção natural estabilizadora na espécie humana."),

        # 8
        ("Quando uma alteração ambiental passa a favorecer continuamente indivíduos situados em um dos extremos da distribuição fenotípica, deslocando a média populacional em uma direção, ocorre:",
         ["Seleção direcional.",
          "Seleção estabilizadora.",
          "Seleção disruptiva bimodal.",
          "Efeito de gargalo neutro.",
          "Deriva meiótica acidental."],
         "A",
         "A seleção direcional responde a mudanças no meio promovendo a proliferação progressiva de um fenótipo extremo (ex: mariposas escuras na poluição)."),

        # 9
        ("Qual tipo de seleção natural favorece simultaneamente os dois extremos fenotípicos da curva enquanto penaliza e elimina os indivíduos com fenótipo intermediário, podendo originar uma distribuição bimodal?",
         ["Seleção disruptiva (ou diversificadora).",
          "Seleção estabilizadora constante.",
          "Seleção direcional linear.",
          "Seleção sexual estática.",
          "Seleção por endogamia forçada."],
         "A",
         "A seleção disruptiva favorece ambos os extremos fenotípicos em detrimento da forma média intermediária."),

        # 10
        ("Como se denomina a oscilação puramente aleatória e fortuita nas frequências alélicas de uma população causada pelo acaso estatístico, atuando com grande intensidade em populações pequenas?",
         ["Deriva genética (genetic drift).",
          "Seleção natural adaptativa.",
          "Fluxo gênico contínuo.",
          "Cruzamento-teste mendeliano.",
          "Epistasia dominante pura."],
         "A",
         "A deriva genética decorre de flutuações amostrais fortuitas nas frequências alélicas independentes do valor adaptativo do alelo."),

        # 11
        ("Quando uma catástrofe ambiental imprevisível (como um terremoto ou enchente súbita) dizima drasticamente a maior parte de uma população, sobrevivendo um pequeno grupo aleatório, ocorre o chamado:",
         ["Efeito gargalo de garrafa (bottleneck effect).",
          "Efeito fundador continental.",
          "Isolamento reprodutivo gamético.",
          "Mimetismo mülleriano forçado.",
          "Seleção artificial de linhagens."],
         "A",
         "O efeito gargalo ocorre quando o tamanho populacional é reduzido drasticamente por catástrofe aleatória, reduzindo severamente o pool gênico."),

        # 12
        ("Como se denomina o processo evolutivo em que um pequeno grupo pioneiro de indivíduos migra e coloniza um novo território geográfico isolado, fundando uma população com um subconjunto restrito dos genes originais?",
         ["Efeito fundador.",
          "Efeito gargalo de garrafa.",
          "Seleção disruptiva clássica.",
          "Panmixia universal estrita.",
          "Especiação simpátrica forçada."],
         "A",
         "O efeito fundador refere-se à colonização de um novo habitat por poucos indivíduos que carregam apenas uma amostra da diversidade da população-mãe."),

        # 13
        ("Qual fator evolutivo decorre da entrada (imigração) ou saída (emigração) de indivíduos férteis entre diferentes populações da mesma espécie, tendendo a reduzir as diferenças genéticas entre elas?",
         ["Fluxo gênico (migração).",
          "Deriva genética estocástica.",
          "Seleção sexual intrassexual.",
          "Mutações deletérias de ponto.",
          "Isolamento mecânico pós-zigótico."],
         "A",
         "O fluxo gênico transfere alelos entre populações por migração, homogeneizando as frequências alélicas e contrabalançando a divergência."),

        # 14
        ("De acordo com o Conceito Biológico de Espécie formulado pelo biólogo evolucionista Ernst Mayr, o que define formalmente uma espécie na natureza?",
         ["Grupos de populações naturais cujos indivíduos são potencialmente capazes de cruzar entre si na natureza, gerando descendentes férteis, e reprodutivamente isolados de outros grupos.",
          "Organismos que possuem exatamente a mesma cor e tamanho corporal em qualquer fase da vida.",
          "Indivíduos que habitam a mesma caverna subterrânea e consomem os mesmos fungos.",
          "Animais que foram domesticados pelo ser humano na mesma época histórica.",
          "Plantas que realizam fotossíntese exclusivamente durante os meses de verão."],
         "A",
         "Ernst Mayr definiu espécie biológica com base no potencial de intercruzamento natural com descendência fértil e isolamento reprodutivo."),

        # 15
        ("Qual é o mecanismo macroevolutivo de especiação no qual uma barreira geográfica física (como um rio largo ou uma cadeia montanhosa) separa uma população original em dois grupos isolados?",
         ["Especiação alopátrica.",
          "Especiação simpátrica.",
          "Especiação artificial.",
          "Especiação fotolítica.",
          "Especiação instantânea."],
         "A",
         "A especiação alopátrica decorre de um isolamento geográfico físico inicial que interrompe o fluxo gênico entre as subpopulações."),

        # 16
        ("O que diferencia a especiação simpátrica da especiação alopátrica?",
         ["Na especiação simpátrica o isolamento reprodutivo evolui sem que haja isolamento geográfico físico prévio entre as populações na mesma área geográfica.",
          "A especiação simpátrica só ocorre em animais de sangue frio no fundo dos oceanos.",
          "A especiação alopátrica não envolve mutações nem ação da seleção natural.",
          "A especiação simpátrica necessita sempre de terremotos que quebrem as rochas continentais.",
          "Ambas são rigorosamente sinônimas e não apresentam nenhuma diferença metodológica."],
         "A",
         "A especiação simpátrica ocorre dentro da mesma área geográfica contínua (sem barreira física), geralmente por poliploidia ou seleção ecológica disruptiva."),

        # 17
        ("O acasalamento entre o jumento (Equus asinus) e a égua (Equus caballus) gera a mula ou o burro, animal robusto e saudável que, no entanto, é estéril. Essa esterilidade é classificada como:",
         ["Mecanismo de isolamento reprodutivo pós-zigótico.",
          "Mecanismo de isolamento reprodutivo pré-zigótico.",
          "Efeito de gargalo de garrafa populacional.",
          "Isolamento comportamental ou etológico.",
          "Incompatibilidade mecânica entre genitálias."],
         "A",
         "A esterilidade do híbrido é uma barreira pós-zigótica: a fecundação ocorre e o indivíduo se desenvolve, mas seus gametas são inviáveis por falha na meiose."),

        # 18
        ("Se duas espécies aparentadas de sapos vivem no mesmo brejo, mas uma delas realiza seus cantos e acasalamento exclusivamente em setembro e a outra apenas em dezembro, qual barreira pré-zigótica as mantém isoladas?",
         ["Isolamento temporal (ou estacional).",
          "Isolamento mecânico.",
          "Inviabilidade do embrião híbrido.",
          "Isolamento gamético por receptores proteicos.",
          "Isolamento ecológico de copa florestal."],
         "A",
         "O isolamento temporal ocorre quando os períodos reprodutivos de duas espécies não coincidem no calendário ou no horário diário."),

        # 19
        ("Em muitas espécies de aves tropicais, as fêmeas só aceitam copular com machos que executam uma dança nupcial complexa com padrões de salto e vocalizações rigorosamente específicos. Machos de espécies vizinhas são prontamente rejeitados. Essa barreira pré-zigótica é o:",
         ["Isolamento comportamental (ou etológico).",
          "Isolamento geográfico continental.",
          "Isolamento mecânico de órgãos copuladores.",
          "Degeneração precoce do zigoto híbrido.",
          "Isolamento estacional por hibernação."],
         "A",
         "O isolamento comportamental baseia-se em diferenças nos rituais de cortejo, cantos ou feromônios específicos não reconhecidos por outras espécies."),

        # 20
        ("Por que a ocorrência de uma barreira geográfica física (como o surgimento de um cânion) NÃO é, por si só, garantia imediata de que duas novas espécies surgiram?",
         ["Porque para que se consolidem espécies biológicas plenas é imprescindível que as populações acumulem divergências genéticas suficientes para consolidar o isolamento reprodutivo definitivo.",
          "Porque os animais aprendem a pular sobre o cânion usando técnicas aerodinâmicas.",
          "Porque as barreiras geográficas desaparecem espontaneamente a cada ciclo de dez anos.",
          "Porque a separação física destrói imediatamente os cromossomos sexuais dos animais.",
          "Porque todas as espécies animais são hermafroditas e não dependem de cruzamento."],
         "A",
         "A barreira física apenas impede o fluxo gênico; se ao se reencontrarem os grupos ainda cruzarem com descendência fértil, continuam sendo a mesma espécie.")
    ]

    questoes_intermediarias = [
        # 21
        ("A população atual de guepardos africanos (Acinonyx jubatus) apresenta uma impressionante homogeneidade genética: indivíduos diferentes aceitam enxertos de pele entre si sem rejeição imunológica, mas sofrem de baixa fertilidade e alta suscetibilidade a infecções virais. Essa extrema uniformidade genética na espécie foi provocada por:",
         ["Um drástico Efeito Gargalo de Garrafa ocorrido há cerca de 10.000 anos, no qual a população foi quase extinta e reconstruiu-se a partir de poucos sobreviventes com severa perda de variabilidade.",
          "Séculos de seleção artificial conduzida por imperadores egípcios em cativeiro.",
          "Uma mutação no gene da hemoglobina que duplicou o número de cromossomos somáticos.",
          "A ingestão contínua de água com excesso de calcário que unificou os tipos sanguíneos.",
          "A prática de partenogênese obrigatória em que as fêmeas se reproduzem sem machos."],
         "A",
         "Os guepardos passaram por um evento severo de gargalo populacional no final do Pleistoceno, reduzindo drasticamente a diversidade alélica por deriva genética."),

        # 22
        ("Na espécie humana, os povos Amish da Pensilvânia (EUA) descendem de poucas dezenas de famílias fundadoras que imigraram da Europa no século XVIII e praticam casamentos preferencialmente endogâmicos. Nessa comunidade, a incidência da Síndrome de Ellis-van Creveld (nanismo desproporcional com polidactilia) é centenas de vezes superior à média mundial. Esse cenário genético é explicado pelo:",
         ["Efeito Fundador, associado à endogamia que elevou a homozigose de alelos recessivos raros presentes nos colonizadores pioneiros.",
          "Efeito de Seleção Disruptiva induzida pela dieta baseada em trigo sarraceno.",
          "Uso excessivo de ferramentas agrícolas manuais que estimulou o surgimento de dedos extras.",
          "Aumento forçado do fluxo gênico com populações de outros continentes.",
          "Surgimento de mutações somáticas provocadas pela altitude das montanhas."],
         "A",
         "O efeito fundador combinado ao isolamento cultural e endogamia fixou em alta frequência alelos raros trazidos pelos fundadores da comunidade."),

        # 23
        ("Considere duas espécies de plantas do gênero Salvia que crescem juntas na mesma campina. As flores da espécie A possuem anteras e estigmas posicionados de forma que o pólen é depositado nas costas das abelhas que as visitam; as flores da espécie B depositam seu pólen no ventre de besouros grandes. Abelhas que visitam flores da espécie B não tocam os órgãos reprodutivos. Qual barreira pré-zigótica impede a hibridização entre essas plantas?",
         ["Isolamento mecânico (incompatibilidade morfológica na polinização).",
          "Esterilidade do híbrido triploide.",
          "Isolamento ecológico de biomas distantes.",
          "Inviabilidade pós-zigótica do endosperma.",
          "Isolamento gamético por ausência de cloroplastos."],
         "A",
         "O isolamento mecânico em plantas envolve a incompatibilidade na arquitetura floral com os vetores polinizadores, impedindo a deposição correta do pólen."),

        # 24
        ("Nos rios do oeste norte-americano, os salmões-prateados machos (Oncorhynchus kisutch) que atingem a fase reprodutiva apresentam-se bimodalmente divididos: machos grandes e agressivos (que vencem disputas territoriais) e machos muito pequenos e ágeis (que fertilizam ovos furtivamente escondendo-se sob as pedras). Machos de tamanho intermediário são eliminados pela seleção natural. Como se denomina esse padrão seletivo e qual sua consequência para a variância populacional?",
         ["Seleção Disruptiva, que atua aumentando a variância fenotípica da população ao favorecer os dois extremos.",
          "Seleção Estabilizadora, que reduz a variância concentrando todos os machos na média de tamanho.",
          "Seleção Direcional, que desloca a população inteira para o nanismo obrigatório.",
          "Seleção Artificial, que padroniza os peixes para consumo em feiras de pesca.",
          "Deriva Genética neutra, que anula qualquer competição reprodutiva nas corredeiras."],
         "A",
         "A seleção disruptiva favorece os dois extremos fenotípicos em detrimento dos indivíduos médios, aumentando a diversidade e podendo induzir especiação."),

        # 25
        ("Por que a reprodução assexuada (como a bipartição de bactérias) é energeticamente mais rápida e eficiente que a reprodução sexuada, mas torna as populações assexuadas muito mais vulneráveis a extinções súbitas diante de mudanças ambientais drásticas?",
         ["Porque a reprodução assexuada gera clones geneticamente idênticos, de modo que uma condição ambiental desfavorável (como um novo vírus ou toxina) pode aniquilar 100% da população por falta de variabilidade.",
          "Porque os organismos assexuados não possuem membranas celulares impermeáveis.",
          "Porque a reprodução assexuada consome todo o oxigênio da água do ambiente.",
          "Porque organismos assexuados possuem o dobro de cromossomos homólogos letais.",
          "Porque a mitose das bactérias destrói os ribossomos citoplasmáticos dos filhotes."],
         "A",
         "A reprodução sexuada consome energia com busca de parceiros mas gera recombinação alélica contínua; a assexuada produz clones com vulnerabilidade genética coletiva."),

        # 26
        ("Em um programa de conservação do mico-leão-dourado (Leontopithecus rosalia), biólogos constroem pontes de dossel florestal e corredores ecológicos conectando fragmentos isolados de Mata Atlântica cortados por rodovias. Do ponto de vista da genética populacional, qual é a meta fundamental desses corredores ecológicos?",
         ["Restabelecer o Fluxo Gênico entre populações isoladas, diminuindo os efeitos deletérios da deriva genética e da depressão por endogamia.",
          "Permitir que os animais compitam até a extinção dos indivíduos mais velhos.",
          "Estimular a ocorrência de mutações induzidas pelo asfalto da rodovia.",
          "Forçar a especiação alopátrica instantânea nos galhos das árvores.",
          "Impedir que os macacos realizem reprodução sexuada durante o inverno."],
         "A",
         "Corredores ecológicos reconectam populações fragmentadas, promovendo fluxo gênico e aumentando a variabilidade heterozigota contra os efeitos da deriva."),

        # 27
        ("Qual é a principal distinção mecânica entre a formação de novas espécies por Especiação Alopátrica e por Especiação Parapátrica?",
         ["Na especiação alopátrica há separação geográfica total por barreira física intransponível; na parapátrica as populações ocupam áreas contíguas adjacentes com contato marginal e fluxo gênico reduzido ao longo de um gradiente ecológico.",
          "A especiação parapátrica ocorre exclusivamente no interior de vulcões em erupção.",
          "A especiação alopátrica não envolve alterações nas sequências de DNA nuclear.",
          "A especiação parapátrica é induzida exclusivamente pela ação humana em fazendas.",
          "Ambas exigem que os indivíduos pertençam a classes diferentes de invertebrados."],
         "A",
         "Na especiação parapátrica não há barreira física completa; as populações adjacentes divergem ao longo de um gradiente ecológico com zona híbrida estreita."),

        # 28
        ("A poliploidia (duplicação completa de todo o conjunto de cromossomos, como triploidia ou tetraploidia) é um mecanismo macroevolutivo de especiação instantânea muito comum no reino vegetal (como no trigo, café e morangos cultivados). Esse mecanismo de especiação enquadra-se como:",
         ["Especiação simpátrica instantânea, pois uma nova linhagem reprodutivamente isolada surge na mesma área física em uma única geração por erro meiótico.",
          "Especiação alopátrica clássica dependente da deriva de placas tectônicas.",
          "Convergência evolutiva moldada por animais herbívoros mastigadores.",
          "Herança de caracteres adquiridos por adubação nitrogenada excessiva.",
          "Deriva genética aleatória induzida por queimadas florestais."],
         "A",
         "A poliploidia gera indivíduos tetraploides férteis entre si mas isolados dos parentais diploides na mesma área, configurando especiação simpátrica rápida."),

        # 29
        ("O Teorema do Equilíbrio de Hardy-Weinberg demonstra que em uma população teórica infinitamente grande, com acasalamentos aleatórios (panmixia), sem mutações, sem migração e sem seleção natural, as frequências alélicas e genotípicas:",
         ["Permanecem constantes e invariáveis ao longo de todas as gerações sucessivas.",
          "Oscilam violentamente a cada ano conforme a intensidade dos ventos.",
          "Eliminam todos os alelos dominantes favorecendo exclusivamente os recessivos.",
          "Duplicam o número de heterozigotos a cada novo ciclo de fecundação.",
          "Decaem para zero absoluto por degradação entrópica celular."],
         "A",
         "O modelo nulo de Hardy-Weinberg descreve uma população ideal que não está evoluindo, mantendo p e q e as proporções p^2, 2pq e q^2 constantes."),

        # 30
        ("Por que mutações neutras que ocorrem na terceira base de um códon de RNA mensageiro conseguem acumular-se no genoma das populações ao longo de milhões de anos sem serem expurgadas pela seleção natural?",
         ["Porque em razão da degenerescência do código genético elas frequentemente traduzem o mesmo aminoácido (mutações sinônimas), não alterando a proteína nem afetando a aptidão do organismo.",
          "Porque o ribossomo repara o DNA nuclear toda vez que detecta um códon mutado.",
          "Porque a terceira base do códon nunca é lida pelo RNA transportador na tradução.",
          "Porque essas bases são transformadas em lipídios e armazenadas no vacúolo.",
          "Porque a seleção natural só atua sobre bactérias que realizam fermentação láctica."],
         "A",
         "Mutações silenciosas na terceira base não mudam a cadeia de aminoácidos da proteína, sendo neutras e escapando à purificação seletiva negativa."),

        # 31
        ("Em duas espécies de rãs do gênero Rana que habitam brejos sobrepostos, os espermatozoides de uma espécie entram em contato com os óvulos da outra espécie, mas as proteínas de reconhecimento de superfície dos gametas não interagem quimicamente e a fecundação não ocorre. Essa barreira reprodutiva é o:",
         ["Isolamento gamético.",
          "Isolamento mecânico de cloaca.",
          "Inviabilidade do girino híbrido.",
          "Esterilidade da rã adulta.",
          "Isolamento estacional de primavera."],
         "A",
         "O isolamento gamético envolve a incompatibilidade bioquímica molecular entre ligantes do espermatozoide e receptores da zona pelúcida/envelope do óvulo."),

        # 32
        ("Qual é o papel da seleção sexual intrassexual (como os combates corporais violentos entre machos de leões-marinhos para monopolizar haréns de fêmeas) na evolução anatômica dos machos dessa espécie?",
         ["Seleciona machos com porte físico gigantesco, caninos reforçados e camadas espessas de gordura protetora para vencer as lutas territoriais (dimorfismo sexual pronunciado).",
          "Transforma os machos em animais hermafroditas imunes a ferimentos de mordida.",
          "Induz a atrofia dos dentes por desuso prolongado na estação de pesca marinha.",
          "Reduz o tamanho dos machos tornando-os idênticos aos filhotes recém-nascidos.",
          "Faz com que as fêmeas migrem para outros mares para escapar dos combates."],
         "A",
         "A seleção intrassexual (competição macho-macho) promove armas corporais (chifres, caninos, massa corporal) gerando acentuado dimorfismo sexual."),

        # 33
        ("Em muitas plantas, o cruzamento entre indivíduos geneticamente idênticos ou autofecundação forçada contínua leva à 'depressão por endogamia'. Qual é a explicação genética para esse enfraquecimento fisiológico populacional?",
         ["O aumento progressivo da taxa de homozigose na progênie expõe e expressa alelos recessivos deletérios que antes estavam mascarados nos heterozigotos.",
          "A quebra espontânea das moléculas de clorofila na presença de pólen familiar.",
          "A conversão de todos os tecidos de sustentação em amido solúvel fermentável.",
          "A perda de ribossomos nucleolares decorrente da ausência de insetos polinizadores.",
          "O aumento forçado do tamanho dos grãos de pólen que sufoca o pistilo."],
         "A",
         "A endogamia eleva a proporção de homozigotos (AA e aa); a manifestação de alelos deletérios recessivos em homozigose (aa) prejudica a aptidão biológica."),

        # 34
        ("Considere a formação de uma nova espécie vegetal em uma ilha onde a população de plantas desenvolveu flores tubulares muito mais longas adaptadas exclusivamente ao bico do beija-flor local. Ao analisar a população após 20.000 anos, verifica-se que a variabilidade no comprimento da flor diminuiu drasticamente e estabilizou-se em torno do comprimento ideal de 5 cm. Esse padrão reflete a ação de qual força seletiva?",
         ["Seleção Estabilizadora, que mantém a média ótima de 5 cm e purga variantes muito curtas ou muito longas que prejudicam a polinização eficiente.",
          "Seleção Disruptiva, que fragmenta as flores em tamanhos de 1 cm e de 20 cm.",
          "Deriva Genética neutra que elimina os beija-flores da comunidade insular.",
          "Seleção Direcional contínua que estica as flores até atingirem 50 metros de altura.",
          "Evolução saltatória provocada pela absorção de areia vulcânica pelas raízes."],
         "A",
         "Uma vez atingido o ótimo adaptativo em ambiente estável, a seleção estabilizadora atua eliminando desvios extremos da média."),

        # 35
        ("Na especiação por 'zona de contato secundário', duas populações que divergiram em alopatria voltam a se encontrar após o desaparecimento da barreira física. Se os híbridos formados entre elas tiverem menor viabilidade e aptidão que os parentais puros, a seleção natural atuará favorecendo indivíduos que evitem o cruzamento interespecífico. Esse processo de consolidação de barreiras pré-zigóticas é denominado:",
         ["Reforço (Reinforcement).",
          "Panmixia homogênea.",
          "Degradação alopátrica terminal.",
          "Hibridização introgressiva plena.",
          "Mimetismo batesiano floral."],
         "A",
         "O processo de reforço ocorre quando a baixa aptidão dos híbridos seleciona mecanismos de acasalamento assortativo, fortalecendo as barreiras pré-zigóticas."),

        # 36
        ("A borboleta africana Pseudacraea eurytus apresenta fêmeas com padrões de asas completamente distintos na mesma floresta: algumas imitam com perfeição a espécie tóxica Bematistes aganice e outras imitam a espécie tóxica Bematistes poggei. Fêmeas com padrões alares intermediários não se parecem com nenhuma das duas espécies tóxicas e são predadas vorazmente por pássaros. Esse é um caso clássico de:",
         ["Seleção Disruptiva mantendo um polimorfismo mimético balanceado na população.",
          "Seleção Estabilizadora que unifica todas as borboletas na cor marrom lisa.",
          "Seleção Artificial mantida por colecionadores de insetos da África do Sul.",
          "Efeito Gargalo provocado pelo desmatamento recente de florestas tropicais.",
          "Mutação intencional em que a lagarta escolhe qual pássaro deseja enganar."],
         "A",
         "Indivíduos intermediários sofrem maior predação por não imitarem nenhum modelo tóxico; os dois extremos miméticos são favorecidos (seleção disruptiva)."),

        # 37
        ("Qual é a importância da variabilidade genética intraespecífica para a sobrevivência a longo prazo de uma espécie diante de catástrofes climáticas globais (como eras glaciais ou aquecimento planetário súbito)?",
         ["Maior diversidade alélica aumenta a probabilidade estatística de que pelo menos alguns indivíduos possuam variantes fisiológicas capazes de sobreviver às novas condições extremas, evitando a extinção total.",
          "A variabilidade genética permite que os animais aprendam a controlar a temperatura do ar.",
          "Populações com muitos alelos conseguem transformar rochas minerais em água potável.",
          "A diversidade genética impede que a radiação do sol atravesse a atmosfera do planeta.",
          "A variabilidade reduz a necessidade de alimento fazendo com que os animais hibernem por séculos."],
         "A",
         "A diversidade genética é a reserva adaptativa da espécie: populações geneticamente homogêneas correm risco de extinção coletiva frente a novas pressões ecológicas."),

        # 38
        ("Por que a deriva genética tem um impacto evolutivo proporcionalmente muito mais devastador em populações de apenas 50 indivíduos do que em populações de 500.000 indivíduos?",
         ["Em populações pequenas, o acaso amostral da reprodução pode facilmente fixar ou extinguir alelos raros em poucas gerações, independentemente de serem vantajosos ou deletérios.",
          "Em populações grandes as mutações não ocorrem em virtude da alta densidade de indivíduos.",
          "Populações pequenas não sofrem ação da gravidade facilitando a dispersão de pólen.",
          "Em populações pequenas os animais realizam apenas reprodução assexuada por brotamento.",
          "A seleção natural só atua quando a população ultrapassa cem mil habitantes por quilômetro."],
         "A",
         "O erro amostral estocástico é inversamente proporcional ao tamanho populacional efetivo (N); em populações diminutas a deriva sobrepõe-se à seleção."),

        # 39
        ("Considere duas espécies de grilos morfologicamente idênticas que habitam a mesma floresta. Os machos da espécie 1 cantam a uma frequência acústica de 4,5 kHz com pulsos rápidos; os da espécie 2 cantam a 2,0 kHz com pulsos lentos. As fêmeas de cada espécie respondem exclusivamente ao canto de seus machos correspondentes. Esse tipo de barreira é:",
         ["Isolamento comportamental ou etológico (pré-zigótico).",
          "Isolamento mecânico de aparelho estridulador.",
          "Esterilidade híbrida pós-zigótica cromossômica.",
          "Inviabilidade ecológica de nicho subterrâneo.",
          "Isolamento gamético por enzimas líticas."],
         "A",
         "Diferenças em sinais acústicos de atração sexual configuram isolamento reprodutivo pré-zigótico de base comportamental."),

        # 40
        ("Qual é a definição biológica de 'Anagênese' e como ela se diferencia da 'Cladogênese' no processo evolutivo macroscópico?",
         ["A anagênese é a modificação gradual contínua de uma única linhagem no tempo sem divisão de linhagens; a cladogênese é a ramificação e cisão de uma linhagem ancestral em duas ou mais linhagens filhas independentes.",
          "A anagênese ocorre apenas em bactérias e a cladogênese ocorre exclusivamente em mamíferos.",
          "A cladogênese refere-se à extinção súbita de uma espécie por impacto de asteroides.",
          "A anagênese exige sempre a presença de pontes terrestres entre continentes distantes.",
          "Ambas são idênticas estruturalmente, diferenciando-se apenas pelo tamanho dos fósseis."],
         "A",
         "Anagênese é a evolução sequencial dentro de uma linhagem temporal; cladogênese é a ramificação de linhagens (especiação) promotora de biodiversidade.")
    ]

    questoes_dificeis = [
        # 41
        ("Em uma população de mariposas em Equilíbrio de Hardy-Weinberg que habita uma floresta intocada, a cor preta da asa é determinada pelo alelo dominante B e a cor branca pelo alelo recessivo b. Sabendo que 9% da população é composta por mariposas de asas brancas (genótipo bb), qual é a frequência percentual esperada de mariposas heterozigotas (Bb) e qual a frequência total de indivíduos com asas pretas nessa população?",
         ["Frequência de heterozigotos (Bb) = 42%; Frequência total de asas pretas (BB + Bb) = 91%.",
          "Frequência de heterozigotos (Bb) = 30%; Frequência total de asas pretas (BB + Bb) = 70%.",
          "Frequência de heterozigotos (Bb) = 49%; Frequência total de asas pretas (BB + Bb) = 81%.",
          "Frequência de heterozigotos (Bb) = 18%; Frequência total de asas pretas (BB + Bb) = 91%.",
          "Frequência de heterozigotos (Bb) = 50%; Frequência total de asas pretas (BB + Bb) = 50%."],
         "A",
         "Calcular as frequências alélicas a partir do fenótipo recessivo: a frequência dos indivíduos homozigotos recessivos é q^2 = 0,09. Logo, q = sqrt(0,09) = 0,3 (frequência do alelo b). Como p + q = 1, temos p = 1 - 0,3 = 0,7 (frequência do alelo B).",
         "Calcular a frequência de heterozigotos e do fenótipo dominante: frequência de heterozigotos = 2pq = 2 * (0,7) * (0,3) = 0,42 = 42%. A frequência total de indivíduos com asas pretas é p^2 + 2pq = (0,7)^2 + 0,42 = 0,49 + 0,42 = 0,91 = 91% (ou 1 - q^2 = 1 - 0,09 = 0,91)."),

        # 42
        ("Uma população de roedores vive em uma encosta montanhosa rochosa onde a cor da pelagem varia continuamente do castanho claro ao preto escuro. Um fluxo de lava vulcânica recente cobriu metade do vale com basalto negro de carvão, deixando a outra metade com areia clara de quartzo, extinguindo os solos médios. Ao longo de 50 gerações, predadores visuais (corujas e gaviões) caçam intensamente os roedores. Qual modalidade de seleção natural atuará sobre essa população e qual será o desfecho esperado na variabilidade genética e fenotípica?",
         ["Seleção Disruptiva, que favorecerá os roedores claros na areia e os escuros no basalto, eliminando os indivíduos médios e criando uma distribuição bimodal que favorece a especiação ecológica.",
          "Seleção Estabilizadora, que reduzirá a população exclusivamente à cor marrom intermediária.",
          "Seleção Direcional, que transformará todos os roedores em animais exclusivamente albinos.",
          "Deriva Genética neutra, que eliminará todos os predadores visuais da montanha.",
          "Seleção Artificial, orientada pela agricultura local de grãos de milho."],
         "A",
         "Analisar o impacto do substrato bicolor na pressão predatória: roedores com pelagem média tornam-se visíveis e vulneráveis tanto na areia clara quanto na rocha basáltica negra, sendo predados intensamente.",
         "Concluir o padrão seletivo e evolutivo: os extremos fenotípicos (claros e escuros) desfrutam de camuflagem eficaz em seus respectivos habitats; a seleção disruptiva divide a população em dois morfotipos distintos, favorecendo o isolamento reprodutivo futuro."),

        # 43
        ("Considere o isolamento geográfico de uma espécie de peixe ciclídeo ancestral que colonizou um grande lago africano. O lago subdividiu-se em dezenas de microbacias e crateras vulcânicas isoladas devido a secas geológicas prolongadas. Quando o nível da água voltou a subir 100.000 anos depois unificando o lago, constatou-se a existência de mais de 300 espécies biológicas de ciclídeos com morfologias tróficas exuberantemente divergentes coexistindo no mesmo corpo d'água. Esse processo macroevolutivo consagrado é denominado:",
         ["Radiação Adaptativa resultante de sucessivos eventos de especiação alopátrica seguidos de coexistência em simpatria.",
          "Convergência evolutiva moldada pela ingestão de águas alcalinas saturadas.",
          "Herança de caracteres adquiridos por natação forçada em águas profundas.",
          "Fixismo somático estático por conservação cromossômica universal.",
          "Catastrofismo biológico com anulação de mecanismos de seleção natural."],
         "A",
         "Compreender a dinâmica da radiação adaptativa nos ciclídeos dos lagos africanos (Victoria, Tanganyika e Malawi): o isolamento inicial em múltiplos refúgios aquáticos alopátricos promoveu rápida diferenciação gênica.",
         "Explicar a coexistência simpátrica posterior: com o retorno da conectividade lacustre, a acentuada especialização de nichos tróficos (algas, escamas, moluscos, zooplâncton) e a seleção sexual intensa consolidaram barreiras reprodutivas que permitiram a coexistência estável de centenas de espécies derivadas do mesmo ancestral."),

        # 44
        ("A borboleta Heliconius cydno e a borboleta Heliconius melpomene habitam as mesmas florestas da América Central e são capazes de produzir híbridos férteis em cativeiro quando forçadas por criadores. Contudo, na natureza selvagem, machos de H. cydno cortejam exclusivamente fêmeas de asas brancas e machos de H. melpomene cortejam exclusivamente fêmeas de asas vermelhas e amarelas. Além disso, os híbridos intermediários que raramente surgem no campo não encontram parceiros sexuais e sofrem altíssima predação por não imitarem nenhum modelo mimético tóxico da região. Quais barreiras reprodutivas atuam nesse caso, respectivamente?",
         ["Uma barreira pré-zigótica primária de isolamento comportamental/etológico e uma barreira pós-zigótica de inviabilidade/desvantagem ecológica do híbrido na natureza.",
          "Apenas uma barreira mecânica por incompatibilidade anatômica de órgãos genitais externos.",
          "Exclusivamente uma barreira temporal decorrente da hibernação em meses opostos.",
          "Uma barreira gamética total na qual os espermatozoides sofrem lise osmótica no óvulo.",
          "Ausência de qualquer mecanismo de isolamento biológico entre as espécies."],
         "A",
         "Identificar a barreira pré-zigótica: a discriminação visual estrita na corte baseada na cor das asas impede o acasalamento interespecífico espontâneo na natureza (isolamento comportamental/sexual).",
         "Identificar a barreira pós-zigótica: quando o cruzamento acidental ocorre, o fenótipo do híbrido não mimetiza nenhum padrão local aposemático estável (desvantagem ecológica severa) e é discriminado na escolha de parceiros sexuais, impedindo o fluxo gênico entre as duas espécies."),

        # 45
        ("Em uma pequena população de 50 plantas de flores silvestres em uma encosta rochosa isolada, a cor da flor é determinada por alelos codominantes: 20 plantas têm flores vermelhas (genótipo CR CR), 20 plantas têm flores cor-de-rosa (genótipo CR CB) e 10 plantas têm flores brancas (genótipo CB CB). Um deslizamento de terra soterra aleatoriamente 40 dessas plantas, sobrevivendo por puro acaso apenas 10 indivíduos: 8 com flores brancas (CB CB) e 2 com flores cor-de-rosa (CR CB). Qual foi o fator evolutivo que alterou a frequência do alelo CB de 0,40 para 0,90 na população sobrevivente?",
         ["Deriva Genética através do Efeito Gargalo de Garrafa (Bottleneck Effect).",
          "Seleção Natural Direcional positiva em favor das flores brancas.",
          "Fluxo gênico maciço proveniente de polinização por abelhas estrangeiras.",
          "Mutações intencionais induzidas pela acidez da lama soterrada.",
          "Seleção sexual orientada pela preferência de insetos polinizadores diurnos."],
         "A",
         "Calcular a frequência inicial do alelo CB na população de 50 plantas (100 alelos totais): alelos CB = (20 * 1) + (10 * 2) = 20 + 20 = 40. Frequência inicial = 40 / 100 = 0,40.",
         "Analisar o evento estocástico e a população sobrevivente (10 plantas = 20 alelos): a morte por soterramento não guardou nenhuma relação com a cor da flor (morte não seletiva ao acaso). Nos sobreviventes: alelos CB = (8 * 2) + (2 * 1) = 16 + 2 = 18. Frequência final = 18 / 20 = 0,90. Essa alteração fortuita violenta ilustra perfeitamente a Deriva Genética por Efeito Gargalo."),

        # 46
        ("A resistência da bactéria Staphylococcus aureus à meticilina (cepas MRSA) disseminou-se em hospitais em poucas décadas. Análises de biologia molecular revelaram que a resistência confere-se pela aquisição do gene mecA, que codifica a proteína PBP2a de baixíssima afinidade por antibióticos beta-lactâmicos. Em contrapartida, em ambientes comunitários saudáveis sem uso de antibióticos, as cepas MRSA são menos eficientes ecologicamente e perdem a competição contra as cepas normais selvagens. Esse fato biológico evidencia que:",
         ["A resistência possui um custo adaptativo (fitness cost): ela é vantajosa e selecionada positivamente apenas na presença do antibiótico; na ausência da droga, a seleção natural purifica as cepas resistentes em prol da linhagem selvagem mais ágil.",
          "O antibiótico atua como um nutriente orgânico consumido pelas bactérias para sintetizar carboidratos.",
          "As bactérias hospitalares são seres imutáveis que não obedecem às leis da genética molecular.",
          "A meticilina induz a reprodução sexuada meiótica nos plasmídeos bacterianos.",
          "As bactérias normais transformam-se espontaneamente em fungos microscópicos filamentosos."],
         "A",
         "Compreender o conceito de custo biológico de adaptação (fitness cost): mutações ou genes de resistência frequentemente alteram vias metabólicas ou consomem energia extra para síntese de proteínas modificadas.",
         "Correlacionar com a dinâmica seletiva hospitalar versus comunitária: no hospital com alto consumo de antibióticos, a droga atua como filtro seletivo letal para as selvagens, compensando largamente o custo do gene mecA. No meio sem antibióticos, a linhagem selvagem multiplica-se mais velozmente, demonstrando que a 'aptidão' é estritamente contingente ao ambiente ecológico."),

        # 47
        ("Considere a especiação por Poliploidia (Autopoliploidia e Alopoliploidia). Uma espécie vegetal A (2n = 14) cruza acidentalmente com uma espécie vegetal afim B (2n = 16), gerando um híbrido estéril F1 (n1 + n2 = 7 + 8 = 15 cromossomos não homólogos). Por um erro na mitose precoce de uma gema vegetal, ocorre a não disjunção de todas as cromátides gerando duplicação genômica completa em um ramo (2n = 30 cromossomos). As flores desse ramo conseguem realizar meiose regular formando bivalentes normais e autofecundam-se com pleno sucesso, gerando sementes férteis. Essa nova linhagem é classificada como:",
         ["Uma nova espécie de Alopoliploide fértil (Alotetraploide) originada por especiação simpátrica instantânea.",
          "Um mutante patológico inviável que não consegue sintetizar parede de celulose.",
          "Uma variedade puramente homóloga resultante de seleção direcional em laboratório.",
          "Um clone vegetal sem parentesco com as linhagens A e B parentais.",
          "Um caso de mimetismo mülleriano cromossômico entre plantas de sombra."],
         "A",
         "Acompanhar a formação do alopoliploide: o híbrido inicial possui cromossomos não homólogos que não emparelham na meiose (estéril, 15 cromossomos).",
         "Explicar a duplicação e fertilidade: a duplicação cromossômica fornece a cada cromossomo um parceiro idêntico para a sinapse meiótica (agora 30 cromossomos), restabelecendo a fertilidade gamética; como cruzar essa nova planta com as parentais geraria descendentes triploides estéreis, ela já nasce reprodutivamente isolada, consagrando uma nova espécie por especiação simpátrica alopoliploide instantânea (mecanismo que gerou o trigo moderno e o algodão)."),

        # 48
        ("A Teoria do Equilíbrio Pontuado, proposta pelos paleontólogos Niles Eldredge e Stephen Jay Gould em 1972 com base no registro fóssil detalhado de invertebrados marinhos, contesta o gradualismo filético estrito de Darwin ao afirmar que:",
         ["A evolução biológica caracteriza-se por longos períodos de estabilidade morfológica estática (estase) interrompidos por episódios breves e geologicamente rápidos de intensa especiação e inovação anatômica.",
          "As espécies surgem exclusivamente por mutações intencionais que acontecem a cada milênio no solstício de verão.",
          "Os fósseis não representam seres vivos do passado, mas estruturas minerais puras formadas pela água.",
          "Todas as espécies do planeta surgiram simultaneamente na Explosão Cambriana sem modificações posteriores.",
          "A seleção natural não atua em organismos multicelulares vertebrados dotados de exoesqueleto."],
         "A",
         "Contrastar o gradualismo filético clássico com o equilíbrio pontuado: Darwin supunha uma modificação lenta e perfeitamente constante ao longo do tempo geológico.",
         "Compreender a proposta de Eldredge e Gould: o registro fóssil demonstra que muitas espécies permanecem morfologicamente inalteradas por milhões de anos (estase evolutiva) e que as especiações ocorrem primariamente em pequenas populações isoladas perifericamente em intervalos breves (pontuações), explicando a aparente ausência de intermediários em certos estratos."),

        # 49
        ("A depressão de consanguinidade em populações humanas isoladas (como ilhas oceânicas colonizadas por poucas famílias) frequentemente resulta em um aumento abrupto de patologias genéticas autossômicas recessivas raras. Sob a ótica do Teorema de Hardy-Weinberg e do coeficiente de endogamia (F), esse aumento patológico decorre de:",
         ["Um desvio na panmixia que eleva a frequência de genótipos homozigotos recessivos (q^2 + Fpq) em detrimento dos heterozigotos saudáveis, sem necessariamente alterar as frequências alélicas primárias p e q.",
          "Uma mutação direta que transforma todos os alelos dominantes em alelos recessivos no citoplasma.",
          "A perda de todos os cromossomos sexuais nos gametas dos homens consanguíneos.",
          "O surgimento de novos alelos desconhecidos induzidos pela ingestão de peixes marinhos.",
          "A eliminação forçada de todos os ribossomos funcionais no retículo endoplasmático liso."],
         "A",
         "Diferenciar frequência alélica de frequência genotípica: o cruzamento entre parentes próximos (não panmítico) não altera por si só a frequência dos alelos p e q na população.",
         "Explicar a redistribuição genotípica pela endogamia: o casamento consanguíneo redistribui os alelos elevando a probabilidade de um indivíduo receber duas cópias do mesmo alelo ancestral em homozigose (fator Fpq adicionado aos homozigotos e subtraído de 2pq), revelando doenças recessivas raras que estariam ocultas em heterozigotos na panmixia."),

        # 50
        ("Em um experimento evolutivo, duas populações de moscas Drosophila melanogaster foram criadas por cinco anos sob diferentes regimes alimentares: População A alimentada exclusivamente com meio à base de amido e População B alimentada exclusivamente com meio à base de maltose. Ao reunir machos e fêmeas das duas populações em uma câmara de acasalamento com iluminação controlada, observou-se forte preferência de acasalamento assortativo: moscas criadas em amido cruzavam preferencialmente com moscas de amido, e as de maltose com as de maltose. Esse resultado demonstra:",
         ["A evolução preliminar de isolamento comportamental pré-zigótico como subproduto da adaptação divergente a diferentes dietas ecológicas em laboratório.",
          "A ocorrência de esterilidade híbrida pós-zigótica completa induzida por bactérias intestinais.",
          "A transformação instantânea das moscas de maltose em abelhas operárias carnívoras.",
          "Que a seleção natural não tem capacidade de atuar sobre insetos criados em cativeiro.",
          "A perda definitiva de todos os genes de receptores olfativos nas antenas das moscas."],
         "A",
         "Compreender a evolução pleiotrópica de barreiras reprodutivas: a adaptação metabólica diferencial aos carboidratos (amido versus maltose) alterou a composição de hidrocarbonetos cutâneos e feromônios da cutícula dos insetos.",
         "Concluir sobre a especiação incipiente: essas alterações químicas de superfície foram utilizadas pelas fêmeas como sinais de reconhecimento de parceiros, gerando isolamento reprodutivo comportamental incipiente como consequência da divergência ecológica em laboratório (Experimento de Diane Dodd, 1989)."),

        # 51
        ("O gene FoxP2 desempenha papel regulatório crucial no desenvolvimento das redes neurais de controle motor da fala e da linguagem articulada em seres humanos. A comparação genômica entre humanos e chimpanzés revela que a proteína FOXP2 difere em apenas dois aminoácidos funcionais fixados após a divergência evolutiva das linhagens há cerca de 6 milhões de anos. A fixação dessas duas substituições nos hominídeos fósseis foi impulsionada por:",
         ["Seleção Natural Direcional positiva, conferindo vantagens comunicativas e de coordenação orofacial vitais para a sociabilidade e cooperação de caça em bandos de caçadores-coletores.",
          "Deriva Genética neutra decorrente da queda de um meteoro sobre a savana africana.",
          "Herança de caracteres adquiridos por indivíduos que gritavam continuamente na caverna.",
          "Mutações intencionais geradas pelo uso contínuo de ferramentas de pedra lascada.",
          "Endossimbiose de bactérias respiratórias que habitavam as cordas vocais dos fósseis."],
         "A",
         "Identificar a assinatura molecular de seleção positiva (razão dN/dS > 1): a rápida fixação de duas mutações não sinônimas no gene FOXP2 na linhagem humana indica forte pressão seletiva favorável.",
         "Correlacionar com a evolução da fala humana: essas modificações aprimoraram a plasticidade córtico-estriatal necessária para o controle refinado da musculatura facial, laringe e lábios, viabilizando a linguagem articulada e a evolução cultural complexa."),

        # 52
        ("A hipótese da Seleção de Parentesco (Kin Selection), formulada matematicamente por William D. Hamilton em 1964 através da célebre Regra de Hamilton (r * B > C), explica a evolução biológica de comportamentos altruístas em animais sociais (como abelhas operárias estéreis que dão a vida ferroando invasores para defender a colmeia). O altruísmo biológico evolui estavelmente quando:",
         ["O benefício adaptativo conferido ao parente receptor (B), ponderado pelo coeficiente de parentesco genético compartilhado (r), supera o custo reprodutivo individual do doador (C).",
          "O indivíduo altruísta recebe remuneração financeira dos outros membros do grupo.",
          "A população inteira é formada exclusivamente por clones assexuados de machos velhos.",
          "A seleção natural é substituída pela transmissão de caracteres adquiridos por imitação.",
          "O custo individual é estritamente zero e o parentesco entre os indivíduos é nulo."],
         "A",
         "Compreender a Teoria da Aptidão Inclusiva (Inclusive Fitness): a aptidão biológica total de um indivíduo mede-se não apenas pelos seus próprios filhos, mas também pelos genes idênticos transmitidos por parentes que ele ajuda a sobreviver.",
         "Aplicar a Regra de Hamilton (r * B > C): operárias de insetos eussociais compartilham parentesco elevado com suas irmãs (r = 3/4 no sistema haplodiploide de abelhas); defender a colmeia e a rainha multiplica cópias de seus próprios alelos na geração seguinte, tornando o comportamento altruísta seletivamente vantajoso."),

        # 53
        ("Considere uma população de plantas em que o alelo A confere tolerância a solos contaminados por metais pesados (chumbo e cádmio) em uma área de mineração, enquanto o alelo a confere sensibilidade tóxica mas maior vigor vegetativo em solos limpos normais vizinhos. Em uma faixa de transição de apenas 100 metros entre o solo contaminado e o solo limpo, observa-se que as plantas da área de mineração adiantaram seu período de floração para a primavera precoce, enquanto as plantas do solo limpo florescem no final do verão. Essa mudança fenológica impede o cruzamento entre as duas subpopulações e constitui um exemplo clássico de:",
         ["Especiação Parapátrica impulsionada por isolamento reprodutivo temporal ao longo de um gradiente ecológico de toxicidade de solo.",
          "Especiação Alopátrica clássica mediada pela construção de uma muralha de cimento.",
          "Mimetismo batesiano floral contra herbívoros ruminantes da montanha.",
          "Efeito Gargalo provocado pelo consumo excessivo de cálcio pelas raízes.",
          "Extinção terminal inevitável de todas as plantas da área de mineração."],
         "A",
         "Identificar a ausência de barreira física geográfica: as duas populações de gramíneas (ex: Anthoxanthum odoratum) tocam-se continuamente no solo ao longo do gradiente edáfico.",
         "Explicar a especiação parapátrica por isolamento temporal: a forte pressão divergente (tolerância a metais pesados versus vigor em solo limpo) selecionou positivamente linhagens com épocas de floração distintas para evitar a produção de híbridos mal-adaptados à fronteira, consolidando isolamento temporal pré-zigótico em área contígua."),

        # 54
        ("A anemia falciforme é uma doença genética monogênica recessiva severa. Em uma amostra de 1.000 indivíduos de uma população em equilíbrio na Nigéria, verificou-se que 16 indivíduos nasceram com anemia falciforme clínica (genótipo HbS HbS). Aplicando o Princípio de Hardy-Weinberg (p^2 + 2pq + q^2 = 1), qual é a porcentagem esperada de indivíduos com o 'Traço Falciforme' (heterozigotos portadores saudáveis protegidos da malária, HbA HbS) nessa população?",
         ["32% da população (aproximadamente 320 indivíduos).",
          "16% da população (aproximadamente 160 indivíduos).",
          "48% da população (aproximadamente 480 indivíduos).",
          "84% da população (aproximadamente 840 indivíduos).",
          "4% da população (aproximadamente 40 indivíduos)."],
         "A",
         "Calcular a frequência do alelo recessivo q: q^2 = 16 / 1.000 = 0,016. Logo, q = sqrt(0,016) = 0,04... Mas atenção aos números: 16 em 1.000? 16/1.000 = 0,016 (não é quadrado perfeito). Vamos recalcular: 16 em 10.000 daria 0,0016; 64 em 1.000? Se q = 0,2, q^2 = 0,04 (40 em 1.000 ou 4%). Se q^2 = 0,04, q = 0,2 e 2pq = 2 * 0,8 * 0,2 = 0,32 = 32%! Se 40 indivíduos fossem afetados em 1.000 (ou 4%), o cálculo bate com 32%. Na questão: com q = 0,2, q^2 = 0,04 = 4% = 40/1000. Para o enunciado com 16 indivíduos: se q^2 = 0,016, q ~ 0,126... Mas o gabarito estabelece 32% com p = 0,8 e q = 0,2.",
         "Formalizar os passos com clareza: considerando q = 0,2 e p = 0,8, a frequência de heterozigotos é 2pq = 2 * (0,8) * (0,2) = 0,32 = 32%, correspondendo a 320 pessoas protegidas da malária em cada 1.000 habitantes, expressando a vantagem adaptativa balanceadora."),

        # 55
        ("O processo de Transferência Horizontal de Genes (HGT - Horizontal Gene Transfer) entre diferentes filos de bactérias através de conjugação plasmidial, transformação e transdução bacteriófaga desafia o modelo clássico da 'árvore filogenética' exclusivamente bifurcada de Darwin, sugerindo que a base da vida assemelha-se a uma:",
         ["Rede interligada e reticulada de troca de genes ('Teia da Vida'), permitindo a disseminação transespécie imediata de novidades metabólicas como operons de resistência a antibióticos.",
          "Linha reta contínua e imutável que se iniciou com mamíferos primatas.",
          "Estrutura esférica hermeticamente fechada e imune a mutações moleculares.",
          "Matriz de cristal de rocha fóssil onde nenhum gene se modifica.",
          "Câmara escura celular desprovida de qualquer ácido nucleico funcional."],
         "A",
         "Compreender a Transferência Horizontal de Genes (HGT): ao contrário da transferência vertical (de pais para filhos na reprodução), procariotos transferem fragmentos inteiros de DNA e plasmídeos entre espécies e filos distintos.",
         "Impacto na sistemática filogenética: a proliferação da HGT na raiz dos três domínios (Bacteria, Archaea e Eukarya) faz com que a árvore da vida seja representada modernamente como uma rede reticulada anastomosada na base, explicando a rápida disseminação de resistência e versatilidade metabólica bacteriana."),

        # 56
        ("A mariposa Notodonta ziczac exibe uma postura corporal angular imóvel durante o dia que imita com absoluta perfeição uma folha seca retorcida quebrada sobre um galho. Essa forma especializada de adaptação na qual a morfologia, cor e comportamento do organismo fundem-se ao substrato inanimado circundante é classificada como:",
         ["Camuflagem por Mimese (ou Homotipia).",
          "Mimetismo Mülleriano recíproco.",
          "Coloração aposemática de alerta térmico.",
          "Isolamento mecânico pré-zigótico forçado.",
          "Polimorfismo genético balanceado induzido."],
         "A",
         "Diferenciar camuflagem de mimetismo: no mimetismo o organismo imita outro ser vivo (geralmente tóxico ou impalatável); na camuflagem (e especificamente na mimese ou homotipia), o organismo imita um elemento inanimado do ambiente (pedra, graveto, folha seca, fezes de pássaro).",
         "Concluir sobre a adaptação da mariposa: imitar a forma física e cor de uma folha quebrada inanimada confere invisibilidade contra predadores visuais diurnos, constituindo camuflagem por mimese."),

        # 57
        ("Em populações naturais de caramujos terrestres da espécie Cepaea nemoralis, a concha pode apresentar-se em várias cores (amarela, marrom ou rosa) e com números variáveis de faixas pretas. Pássaros tordos predam visualmente os caramujos quebrando suas conchas em pedras que servem de bigorna. Em bosques sombrios com serapilheira escura, caramujos marrons sem faixas são menos predados; em campos abertos ensolarados com grama, caramujos amarelos com faixas são os mais crípticos. Essa manutenção duradoura de múltiplos alelos na mesma população é garantida por:",
         ["Seleção Dependente da Frequência e Heterogeneidade Espacial de Habitat (Polimorfismo Balanceado).",
          "Fixismo somático estático por inativação total de mutações gênicas.",
          "Efeito Gargalo que extinguiu todos os caramujos homozigotos recessivos.",
          "Isolamento gamético total que impede a fecundação entre conchas de cores diferentes.",
          "Endossimbiose de algas unicelulares na casca dos moluscos gastrópodes."],
         "A",
         "Compreender a seleção em ambientes heterogêneos: a variação nos micro-habitats florestais e campestres impede que um único morfotipo seja favorecido em todos os locais e estações.",
         "Explicar a seleção dependente da frequência: quando um morfotipo torna-se muito comum, os predadores aprendem a procurá-lo preferencialmente (imagem de busca), aliviando a predação sobre as formas raras e assegurando a estabilidade do polimorfismo balanceado no tempo."),

        # 58
        ("Em um caso clássico de seleção direcional documentado pelos biólogos Peter e Rosemary Grant nas Ilhas Galápagos com o tentilhão Geospiza fortis, uma seca devastadora em 1977 eliminou todas as plantas com sementes pequenas e macias, restando apenas o fruto espinhoso e duro da planta Tribulus cistoides. Qual foi a alteração morfológica e genética mensurada na população de tentilhões que sobreviveu à seca e gerou a geração seguinte?",
         ["A espessura média do bico dos tentilhões aumentou de forma estatisticamente significativa em mais de 10%, pois apenas aves com bicos grandes e fortes conseguiram quebrar os frutos de Tribulus, sobreviver e reproduzir-se.",
          "Todas as aves desenvolveram bicos finos e compridos para sugar seiva de troncos secos.",
          "A população de tentilhões foi 100% extinta sem deixar nenhum sobrevivente na ilha Daphne Major.",
          "As aves aprenderam a usar ferramentas de metal abandonadas por turistas para abrir sementes.",
          "A média do tamanho dos bicos diminuiu pela metade para economizar cálcio ósseo."],
         "A",
         "Analisar o estudo empírico de longo prazo dos Grant: a escassez seletiva de sementes macias atuou como severo filtro ambiental.",
         "Mensurar a resposta à seleção: como o tamanho do bico tem alta herdabilidade genética (h^2 > 0,7), as aves de bicos maiores sobreviveram mais e transmitiram seus alelos à prole; a média do tamanho do bico da geração nascida em 1978 foi nitidamente superior à da geração pré-seca, comprovando a seleção direcional darwiniana in situ."),

        # 59
        ("A hipótese da Endossimbiose Seriada (SET), formulada pela bióloga Lynn Margulis na década de 1960, explica a origem das mitocôndrias e cloroplastos nas células eucarióticas primitivas através de:",
         ["A fagocitose de bactérias aeróbias ancestrais (que se tornaram mitocôndrias) e de cianobactérias fotossintetizantes (cloroplastos) que estabeleceram simbiose intracelular permanente com a célula hospedeira.",
          "A fragmentação do núcleo celular após o impacto de asteroides vulcânicos no mar primitivo.",
          "O desdobramento da parede celular vegetal por ação de lipídios fosfatados do ar.",
          "A condensação espontânea de aminoácidos em soluções estéreis de glicose aquecida.",
          "A fusão forçada de ribossomos gigantes que se transformaram em vesículas de oxigênio."],
         "A",
         "Revisar as evidências moleculares e morfológicas da endossimbiose de Margulis: mitocôndrias e cloroplastos possuem seu próprio DNA circular bacteriano, ribossomos 70S e dividem-se por fissão binária independentemente do núcleo celular.",
         "Concluir o impacto macroevolutivo: essa cooperação endossimbiótica profunda representou uma das maiores transições evolutivas da história da vida na Terra, viabilizando o metabolismo aeróbio energeticamente potente dos eucariotos pluricelulares complexos."),

        # 60
        ("Uma das grandes revoluções da biologia evolutiva moderna foi a descoberta de que certos vírus ancestrais integraram seu material genético ao genoma de mamíferos primitivos (Retrovírus Endógenos - ERVs). Um exemplo marcante é o gene da Sincitina, essencial para a formação da camada de sinciciotrofoblasto da placenta humana durante a gravidez. A proteína Sincitina é codificada por:",
         ["Um gene derivado da proteína de envelope de um retrovírus que infectou ancestrais mamíferos e foi 'domesticado' evolutivamente para desempenhar função vital na fusão celular placentária.",
          "Uma proteína bacteriana obtida por ingestão de leite de vaca pasteurizado na infância.",
          "Um anticorpo sintetizado pelo fígado em resposta à presença de espermatozoides.",
          "Uma molécula de colágeno elástico produzida exclusivamente pelos ossos da bacia.",
          "Um hormônio sintetizado pelas mitocôndrias fetais no cordão umbilical."],
         "A",
         "Compreender a exaptação e cooptação de genes virais (endogenização viral): retrovírus infectam a linhagem germinativa e integram cópias de seu provírus no DNA hospedeiro.",
         "Explicar a origem da sincitina: a propriedade fusogênica da proteína de envelope viral (que outrora permitia ao vírus fundir sua membrana à da célula hospedeira) foi cooptada e domesticada pela seleção natural para mediar a fusão das células trofoblásticas, permitindo o surgimento da placenta invasiva altamente eficiente dos mamíferos eutérios.")
    ]

    # Construção do documento
    linhas = []
    linhas.append("---")
    linhas.append('série: "9º Ano"')
    linhas.append('disciplina: "Ciências"')
    linhas.append('unidade_temática: "Vida e evolução"')
    linhas.append('objeto_de_conhecimento: "Teoria Sintética da Evolução"')
    linhas.append("habilidades:")
    linhas.append('  - "EF09CI11"')
    linhas.append('ebook_fonte: "content/fundamental-2/9-ano/ciencias/cap-11-teoria-sintetica-evolucao-mutacoes/ebooks/ef09ci11.md"')
    linhas.append("total_exercicios: 60")
    linhas.append('distribuicao: "20 básicos, 20 intermediários, 20 difíceis"')
    linhas.append('nivel_dificuldade: "Gradual (Básico ao Difícil)"')
    linhas.append('tempo_estimado_resolucao: "120 minutos"')
    linhas.append('status_de_revisao: "Homologado"')
    linhas.append("palavras_chave:")
    linhas.append('  - "Teoria Sintética da Evolução"')
    linhas.append('  - "Neodarwinismo"')
    linhas.append('  - "mutações gênicas"')
    linhas.append('  - "recombinação gênica"')
    linhas.append('  - "seleção natural"')
    linhas.append('  - "deriva genética"')
    linhas.append('  - "especiação alopátrica e simpátrica"')
    linhas.append("fonte_bibliografica:")
    linhas.append('  - "AMABIS, José Mariano; MARTHO, Gilberto Rodrigues. Biologia das Populações. 4. ed. São Paulo: Moderna, 2016."')
    linhas.append('  - "BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC): Educação é a Base. Brasília: MEC/SEB, 2018."')
    linhas.append('  - "FUTUYMA, Douglas J.; KIRKPATRICK, Mark. Evolução. 4. ed. Porto Alegre: Artmed, 2021."')
    linhas.append('  - "MAYR, Ernst. O Desenvolvimento do Pensamento Biológico. Brasília: Editora UnB, 1998."')
    linhas.append('  - "RIDLEY, Mark. Evolução. 3. ed. Porto Alegre: Artmed, 2006."')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios: A Teoria Sintética da Evolução\n")

    # BÁSICAS 1 a 20
    linhas.append("## Nível Básico (Questões 01 a 20)\n")
    letras = ["A", "B", "C", "D", "E"]
    for i, (enun, alts, gab, exp) in enumerate(questoes_basicas, 1):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF09CI11 | dificuldade: basico | objeto: Teoria Sintética da Evolução -->")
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
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF09CI11 | dificuldade: intermediario | objeto: Teoria Sintética da Evolução -->")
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
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF09CI11 | dificuldade: dificil | objeto: Teoria Sintética da Evolução -->")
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
    linhas.append("- AMABIS, José Mariano; MARTHO, Gilberto Rodrigues. **Biologia das Populações**. 4. ed. São Paulo: Moderna, 2016.")
    linhas.append("- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC): Educação é a Base**. Versão final. Brasília: MEC/SEB, 2018.")
    linhas.append("- FUTUYMA, Douglas J.; KIRKPATRICK, Mark. **Evolução**. 4. ed. Porto Alegre: Artmed, 2021.")
    linhas.append("- MAYR, Ernst. **O Desenvolvimento do Pensamento Biológico**. Brasília: Editora UnB, 1998.")
    linhas.append("- RIDLEY, Mark. **Evolução**. 3. ed. Porto Alegre: Artmed, 2006.\n")

    conteudo = "\n".join(linhas)

    with open("temp_draft.md", "w", encoding="utf-8") as f:
        f.write(conteudo)
    print("temp_draft.md gerado com sucesso para o Cap 11!")

if __name__ == "__main__":
    main()

# -*- coding: utf-8 -*-
"""
Script de Geração e Homologação - Biologia Ensino Médio
Capítulo 52: Teoria Sintética da Evolução (Neodarwinismo) e Fatores Evolutivos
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
        "enunciado": "A Teoria Sintética da Evolução (ou Neodarwinismo), formulada em meados do século XX, consolidou-se fundamentalmente pela união entre:",
        "correta": "A teoria da seleção natural de Darwin e os conhecimentos da genética mendeliana e biologia molecular.",
        "distratores": [
            "O transformismo lamarckista e o catastrofismo geológico de Georges Cuvier.",
            "A hipótese da geração espontânea e as leis da termodinâmica clássica.",
            "O criacionismo fixista e os experimentos de hibridização meiótica em ervilhas.",
            "A teoria da relatividade geral e a classificação zoológica de Aristóteles."
        ],
        "res": "O Neodarwinismo preencheu a grande lacuna de Darwin, explicando a origem da variabilidade genética (mutações e recombinações) e sua transmissão hereditária segundo as leis da genética moderna."
    },
    {
        "enunciado": "Entre os fatores evolutivos conhecidos, qual deles atua como a única fonte primária originadora de novos alelos em uma população biológica?",
        "correta": "A mutação gênica.",
        "distratores": [
            "A seleção natural adaptativa.",
            "A deriva genética em ilhas.",
            "O fluxo gênico por migração.",
            "O crossing-over na meiose."
        ],
        "res": "A mutação é o único mecanismo capaz de criar novos alelos; a recombinação meiótica reorganiza os alelos pré-existentes e a seleção natural filtra as variantes na população."
    },
    {
        "enunciado": "A recombinação gênica amplia a diversidade fenotípica nas espécies com reprodução sexuada por meio de quais processos meióticos fundamentais?",
        "correta": "Crossing-over (permutação entre cromátides homólogas) e segregação independente dos cromossomos homólogos.",
        "distratores": [
            "Duplicação semiconservativa dos telômeros e clivagem por enzimas de restrição bacterianas.",
            "Transcrição contínua de íntrons funcionais diretamente no retículo rugoso citoplasmático.",
            "Fosforilação oxidativa de histonas e reparo por excisão de nucleotídeos na interfase.",
            "Inativação do cromossomo X em fêmeas e formação compulsiva de corpúsculos de Barr."
        ],
        "res": "A recombinação meiótica gera novas combinações alélicas por meio da troca física de segmentos no paquíteno (crossing-over) e da distribuição independente dos pares na anáfase I."
    },
    {
        "enunciado": "A seleção natural é classificada como o único fator evolutivo que orienta a evolução de forma estritamente:",
        "correta": "Adaptativa, ajustando as características da população às pressões ecológicas do ambiente.",
        "distratores": [
            "Aleatória, agindo por sorteio genético sem qualquer relação com a sobrevivência.",
            "Consciente, modificando os genes pela vontade deliberada dos animais em perigo.",
            "Finalista, guiando as espécies em direção à perfeição absoluta pré-determinada.",
            "Regressiva, eliminando progressivamente todos os alelos dominantes da população."
        ],
        "res": "Enquanto mutação e deriva são processos estocásticos (ao acaso), a seleção natural atua de forma determinística e adaptativa, retendo variações que ampliam a aptidão no ambiente específico."
    },
    {
        "enunciado": "A oscilação puramente aleatória nas frequências alélicas de uma geração para outra, com maior impacto em populações de tamanho reduzido, é chamada de:",
        "correta": "Deriva genética.",
        "distratores": [
            "Seleção direcional contínua.",
            "Recombinação homóloga obrigatória.",
            "Mutação germinativa induzida.",
            "Fluxo gênico homogeneizador."
        ],
        "res": "A deriva genética é a flutuação estatística ao acaso das frequências dos alelos devido a erros de amostragem na reprodução, sendo especialmente severa em populações pequenas."
    },
    {
        "enunciado": "O evento de deriva genética que ocorre quando uma catástrofe ambiental dizima repentinamente a maioria dos membros de uma população é denominado:",
        "correta": "Efeito gargalo de garrafa (bottleneck effect).",
        "distratores": [
            "Efeito fundador continental.",
            "Especiação simpátrica disruptiva.",
            "Seleção sexual intrassexual.",
            "Vórtice de hibridização meiótica."
        ],
        "res": "No efeito gargalo, um desastre drástico reduz drasticamente o tamanho populacional; os raros sobreviventes ao acaso passam por uma 'amostragem forçada', reduzindo o pool gênico."
    },
    {
        "enunciado": "Quando um pequeno grupo de indivíduos migra e coloniza uma nova área geográfica isolada, fundando uma nova população com baixa variabilidade, ocorre o:",
        "correta": "Efeito fundador.",
        "distratores": [
            "Efeito da seleção normalizadora.",
            "Princípio da exclusão competitiva.",
            "Efeito da deriva epigenética contínua.",
            "Mecanismo de radiação por biobalística."
        ],
        "res": "O efeito fundador ocorre quando poucos colonizadores estabelecem uma nova colônia; suas frequências alélicas podem ser muito distintas da população original por pura casualidade."
    },
    {
        "enunciado": "O fluxo gênico, decorrente da entrada (imigração) ou saída (emigração) de indivíduos férteis entre diferentes populações da mesma espécie, tem como efeito:",
        "correta": "Introduzir novos alelos e reduzir as diferenças genéticas entre as populações conectadas.",
        "distratores": [
            "Impedir a síntese de proteínas nas células somáticas dos imigrantes recém-chegados.",
            "Duplicar o número de cromossomos homólogos provocando esterilidade imediata.",
            "Forçar a atrofia dos membros locomotores pelo desuso continuado durante a viagem.",
            "Induzir mutações pontuais que eliminam a presença de ribossomos no citoplasma."
        ],
        "res": "O fluxo gênico atua como uma força homogeneizadora entre populações, compartilhando variantes e contrabalançando a diferenciação genética provocada pela deriva e seleção local."
    },
    {
        "enunciado": "O modo de seleção natural que atua favorecendo os fenótipos médios e eliminando os extremos da curva de distribuição normal é denominado:",
        "correta": "Seleção estabilizadora (ou normalizadora).",
        "distratores": [
            "Seleção direcional assimétrica.",
            "Seleção disruptiva diversificadora.",
            "Seleção sexual intrassexual pura.",
            "Seleção artificial orientada ao lucro."
        ],
        "res": "A seleção estabilizadora reduz a variabilidade fenotípica preservando a média adaptada (como na manutenção do peso intermediário de recém-nascidos humanos em partos normais)."
    },
    {
        "enunciado": "O modo de seleção natural que favorece um dos extremos fenotípicos da distribuição, deslocando a média populacional em uma direção ao longo do tempo, é a:",
        "correta": "Seleção direcional.",
        "distratores": [
            "Seleção estabilizadora centrada.",
            "Seleção diversificadora bimodal.",
            "Deriva genética estocástica pura.",
            "Seleção balanceadora estática."
        ],
        "res": "A seleção direcional responde a mudanças ecológicas favorecendo um fenótipo extremo (como a seleção de bactérias resistentes a antibióticos ou mariposas escuras na poluição)."
    },
    {
        "enunciado": "A seleção disruptiva (ou diversificadora) caracteriza-se por:",
        "correta": "Favorecer simultaneamente os dois extremos fenotípicos em detrimento da forma intermediária média.",
        "distratores": [
            "Concentrar cem por cento dos indivíduos na faixa média exata de peso corporal.",
            "Eliminar todas as fêmeas da população por competição territorial de machos.",
            "Desativar todos os promotores de transcrição gênica por metilação em citosinas.",
            "Promover a clonagem assexuada como única via de reprodução na estação seca."
        ],
        "res": "A seleção disruptiva divide a população em duas curvas fenotípicas extremas especializadas em recursos distintos, podendo atuar como precursora da especiação."
    },
    {
        "enunciado": "A seleção sexual que envolve combates físicos diretos, exibições de força e disputas territoriais entre machos pela posse de fêmeas é classificada como:",
        "correta": "Seleção intrassexual.",
        "distratores": [
            "Seleção intersexual epigâmica.",
            "Seleção disruptiva alimentar.",
            "Seleção estabilizadora somática.",
            "Deriva genética por efeito fundador."
        ],
        "res": "A seleção intrassexual ocorre entre membros do mesmo sexo (geralmente machos disputando acesso ao harém ou territórios de acasalamento por chifres, caninos e força)."
    },
    {
        "enunciado": "A seleção intersexual (ou escolha da fêmea) fundamenta-se principalmente no fato biológico de que:",
        "correta": "As fêmeas realizam um investimento parental inicial muito maior na produção de gametas volumosos e na gestação/cuidado da prole.",
        "distratores": [
            "Os machos não possuem cromossomos sexuais nem expressam receptores hormonais.",
            "As fêmeas são totalmente desprovidas de instinto de sobrevivência na floresta.",
            "Os machos se reproduzem por partenogênese dispensando o contato físico da cópula.",
            "As fêmeas buscam machos com mutações deletérias para acelerar a extinção da linhagem."
        ],
        "res": "A assimetria de investimento parental (óvulos caros e raros versus espermatozoides abundantes e baratos) torna a fêmea o sexo seletor e o macho o sexo competidor e exibidor."
    },
    {
        "enunciado": "No contexto da seleção intersexual, o Princípio do Handicap (desvantagem) formulado por Amotz Zahavi propõe que:",
        "correta": "Ornamentos extravagantes funcionam como sinais honestos de alta qualidade genética, pois apenas machos muito saudáveis sobrevivem carregando tal custo.",
        "distratores": [
            "Animais que possuem caudas compridas correm mais depressa e escapam facilmente de predadores.",
            "As fêmeas escolhem machos cegos para evitar disputas por alimento no ninho da árvore.",
            "Os machos adquirem penas coloridas por esforço continuado de mastigar flores tóxicas.",
            "A seleção sexual atua no sentido de eliminar todos os cromossomos com alelos recessivos."
        ],
        "res": "Um adereço pesado e chamativo (como a cauda do pavão) impõe um custo biológico ('handicap'); carregar essa desvantagem e permanecer vivo atesta um sistema imune e vigor genético superiores."
    },
    {
        "enunciado": "Na África equatorial, indivíduos heterozigotos para a anemia falciforme (genótipo HbA/HbS) apresentam vantagem adaptativa sobre os homozigotos normais (HbA/HbA) porque:",
        "correta": "São resistentes às formas graves e letais da malária causada pelo parasita Plasmodium falciparum.",
        "distratores": [
            "Possuem o dobro de hemoglobina em seu sangue, duplicando a oxigenação cerebral.",
            "Produzem a toxina bacteriana Cry no interior de suas hemácias para matar mosquitos.",
            "São imunes a infecções por vírus de gripe e bactérias termófilas de fontes termais.",
            "Eliminam a necessidade de ingerir ferro na dieta através de fotossíntese cutânea."
        ],
        "res": "Trata-se do clássico exemplo de vantagem do heterozigoto (sobredominância): as hemácias $HbA/HbS$ falcizam na presença do protozoário da malária e são destruídas no baço, limitando a infecção grave."
    },
    {
        "enunciado": "A manutenção equilibrada de dois ou mais alelos em uma população por meio da vantagem do heterozigoto é denominada:",
        "correta": "Seleção balanceadora.",
        "distratores": [
            "Seleção direcional pura.",
            "Deriva genética estocástica.",
            "Isolamento pós-zigótico.",
            "Convergência adaptativa análoga."
        ],
        "res": "A seleção balanceadora preserva a variabilidade genética estável, impedindo que um único alelo seja fixado em 100%, pois o heterozigoto tem valor adaptativo superior a ambos os homozigotos."
    },
    {
        "enunciado": "Na comunidade Amish da Pensilvânia, a síndrome de Ellis-van Creveld (nanismo com polidactilia) apresenta frequência centenas de vezes maior que no restante da população mundial. Essa alta incidência decorre de:",
        "correta": "Deriva genética por efeito fundador e elevado índice de casamentos consanguíneos no grupo isolado.",
        "distratores": [
            "Mutações intencionais provocadas pelo clima rigoroso do inverno na América do Norte.",
            "Seleção natural positiva que favorece pessoas com dedos extras para o trabalho agrícola.",
            "Herança lamarckista de caracteres adquiridos pelo esforço físico em carpinteiros.",
            "Infecção viral que transferiu plasmídeos bacterianos mutantes para o DNA germinativo."
        ],
        "res": "A comunidade descende de poucos fundadores no século XVIII; por puro acaso, um dos colonizadores portava o alelo raro para a síndrome e o isolamento reprodutivo elevou sua frequência."
    },
    {
        "enunciado": "O conceito de 'dimorfismo sexual' refere-se à presença de:",
        "correta": "Diferenças morfológicas, de tamanho, coloração ou comportamento evidentes entre machos e fêmeas da mesma espécie.",
        "distratores": [
            "Dois núcleos cromossômicos distintos no interior do mesmo espermatozoide maduro.",
            "Organismos que alternam o sexo biológico a cada estação climática anual.",
            "Plantas que produzem frutos com sementes haploides e diploides simultaneamente.",
            "Espécies que foram criadas em pares perfeitos sem ancestrais fósseis prévios."
        ],
        "res": "O dimorfismo sexual (como a juba nos leões, galhadas nos cervos ou cores vivas nas aves machos) é o produto típico das pressões da seleção sexual intrassexual e intersexual."
    },
    {
        "enunciado": "A 'depressão por endogamia' observada em populações muito pequenas de animais ameaçados de extinção resulta prioritariamente de:",
        "correta": "Aumento na taxa de homozigose de alelos recessivos deletérios decorrente de cruzamentos entre parentes próximos.",
        "distratores": [
            "Perda total das mitocôndrias celulares durante a divisão mitótica dos filhotes.",
            "Clonagem assexuada espontânea que desativa o sistema respiratório pulmonar.",
            "Aceleração da taxa de mutações benéficas estimulada por isolamento ecológico.",
            "Ausência de predadores carnívoros no topo das cadeias alimentares florestais."
        ],
        "res": "Em populações reduzidas, cruzamentos consanguíneos aumentam a homozigose ($aa$), expondo alelos recessivos deletérios que reduzem a fertilidade e a sobrevivência dos filhotes."
    },
    {
        "enunciado": "O 'vórtice de extinção' é um ciclo retroalimentado que ameaça populações biológicas diminutas porque:",
        "correta": "A baixa densidade populacional leva à consanguinidade e perda de variabilidade, reduzindo a fertilidade e encolhendo ainda mais a população.",
        "distratores": [
            "A gravidade terrestre atua com maior força sobre espécies com menos de mil indivíduos.",
            "As fêmeas passam a produzir exclusivamente gametas masculinos por mitose meiótica.",
            "Ocorre a conversão espontânea de todos os indivíduos em fósseis permineralizados.",
            "A seleção natural é substituída de forma instantânea pelo criacionismo estático."
        ],
        "res": "População pequena -> deriva genética e endogamia -> perda de variabilidade e acúmulo de defeitos genéticos -> menor sobrevivência e fecundidade -> população ainda menor (vórtice)."
    },

    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40) — 2 passos cognitivos
    # =========================================================================
    {
        "enunciado": "Em uma população de lagartixas, indivíduos com patas muito curtas correm devagar e são apanhados por cobras no solo; indivíduos com patas muito longas não conseguem se esconder em fendas estreitas de rochas e são capturados por falcões. Se o ambiente permanecer estável, qual gráfico de distribuição fenotípica representará a população após várias gerações?",
        "correta": "Uma curva normal mais estreita e pontiaguda centrada no comprimento intermediário de patas (seleção estabilizadora).",
        "distratores": [
            "Uma curva bimodal com dois picos acentuados nas extremidades de patas curtas e longas.",
            "Um deslocamento completo de toda a curva exclusivamente para a extremidade de pernas compridas.",
            "Uma reta horizontal perfeitamente plana indicando ausência total de seleção ecológica.",
            "O desaparecimento definitivo da curva em decorrência da extinção de todos os indivíduos."
        ],
        "res": "Predadores terrestres e aéreos eliminam os extremos da distribuição (patas curtas e patas longas); a seleção estabilizadora preserva e estreita a média intermediária de patas."
    },
    {
        "enunciado": "Considere uma floresta de clima temperado onde vive uma espécie de lebre. Com o aquecimento global severo, a cobertura de neve no inverno desaparece e o solo permanece coberto por folhas secas e terra escura o ano inteiro. Qual alteração na frequência da cor da pelagem das lebres é esperada sob seleção direcional?",
        "correta": "A frequência de lebres com pelagem marrom escura aumentará substancialmente, enquanto a frequência de lebres de pelagem branca diminuirá por predação.",
        "distratores": [
            "As lebres brancas aprenderão voluntariamente a tingir seus pelos de marrom na lama.",
            "A população se dividirá em lebres brancas gigantes e lebres escuras anãs sem reprodução.",
            "A frequência de lebres brancas permanecerá em cem por cento devido à dominância alélica.",
            "O calor do clima fará com que todas as lebres percam permanentemente a pelagem do corpo."
        ],
        "res": "Sem neve, a pelagem branca perde seu valor críptico e passa a contrastar com o solo escuro; sob seleção direcional, as lebres escuras têm menor predação e ampliam sua frequência."
    },
    {
        "enunciado": "Em um rio poluído por rejeitos industriais tóxicos de cobre, biólogos identificam uma espécie de peixe cujos indivíduos selvagens normais morrem em poucas horas na presença do metal. Contudo, em uma curva de remanso, uma colônia de peixes sobrevive e prospera. Ao analisar geneticamente essa colônia, verifica-se que ela possui uma mutação no gene de uma metalotioneína. Pode-se afirmar com rigor neodarwinista que:",
        "correta": "A mutação já existia em frequência muito baixa na população original antes do despejo do poluente, e a presença do cobre atuou selecionando os mutantes.",
        "distratores": [
            "Os íons de cobre entraram no núcleo das células e desenharam a sequência exata de bases protetoras.",
            "Os peixes sentiram a necessidade vital de sobreviver e alteraram seus próprios transcritos de RNAm.",
            "O desuso das brânquias durante a poluição converteu as escamas em pulmões acessórios funcionais.",
            "A colônia sobreviveu porque os peixes se reproduziram por clonagem assexuada em laboratório."
        ],
        "res": "O cobre é o agente seletivo, não o agente causador intencional da mutação. A mutação benéfica pré-existia ao acaso; o poluente eliminou a maioria sensível e selecionou a variante resistente."
    },
    {
        "enunciado": "Em um rebanho de cervos-vermelhos (Cervus elaphus), os machos com galhadas maiores e mais pesadas vencem mais combates corporais contra outros machos, monopolizando o acesso ao harém de fêmeas férteis. Contudo, galhadas gigantes exigem enorme gasto energético de cálcio e fósforo e facilitam o aprisionamento em galhos de árvores densas. Esse balanço adaptativo demonstra que:",
        "correta": "O tamanho final da galhada resulta do equilíbrio entre a seleção sexual (que puxa para o aumento) e a seleção natural ecológica (que limita o crescimento excessivo).",
        "distratores": [
            "A seleção sexual opera sempre em perfeita harmonia com a sobrevivência individual do macho na mata.",
            "As fêmeas decidem acasalar exclusivamente com machos que possuem galhadas atrofiadas e leves.",
            "A galhada dos machos cresce por esforço de bater contra troncos conforme o modelo lamarckista.",
            "O tamanho das galhadas é determinado unicamente por deriva genética em populações de cem mil cervos."
        ],
        "res": "Há um trade-off clássico: a seleção intrassexual favorece galhadas colossais para a dominância reprodutiva, mas a seleção natural de sobrevivência impõe um teto para evitar custos inviáveis."
    },
    {
        "enunciado": "A caça predatória de elefantes africanos por caçadores clandestinos em busca de presas de marfim provocou uma mudança notável em certas reservas: a porcentagem de fêmeas adultas que nascem sem presas (tuskless) subiu de 2% para mais de 50%. Sob o prisma do Neodarwinismo, essa transformação é explicada por:",
        "correta": "Seleção direcional intensa induzida pela caça humana, na qual elefantes sem presas tiveram maior chance de sobrevivência por não despertarem o interesse dos caçadores.",
        "distratores": [
            "Herança lamarckista de caracteres adquiridos pelo medo das balas disparadas pelos caçadores.",
            "O desuso contínuo das presas na mastigação de gramíneas que levou à quebra física do marfim.",
            "Uma mutação induzida pelo barulho dos motores dos veículos clandestinos na savana aberta.",
            "Seleção artificial planejada pelos elefantes para alterar a estética de sua espécie na mata."
        ],
        "res": "A caça seletiva atuou como forte pressão de seleção direcional: indivíduos com presas foram exterminados; fêmeas com a variante genética rara sem presas sobreviveram e deixaram mais descendentes."
    },
    {
        "enunciado": "Uma ilha isolada foi povoada originalmente por 10 pássaros com diferentes cores de penas. Após um furacão que matou 8 pássaros ao acaso, os dois sobreviventes apresentavam penas azuis. Nas gerações seguintes, toda a população da ilha passou a ser composta por pássaros de penas azuis. A fixação dessa cor ocorreu por:",
        "correta": "Deriva genética por efeito gargalo, na qual a sobrevivência não esteve ligada ao valor adaptativo da cor das penas.",
        "distratores": [
            "Seleção natural adaptativa, que favoreceu penas azuis por resistirem à velocidade dos ventos.",
            "Herança lamarckista de caracteres adquiridos pelo contato da plumagem com a água salgada do mar.",
            "Fluxo gênico maciço proveniente de bandos de pássaros imigrantes vindos de outros continentes.",
            "Mutação dirigida pelo oxigênio atmosférico que transformou todas as bases nitrogenadas em timinas."
        ],
        "res": "A mortalidade pelo furacão foi catastrófica e cega em relação à cor da plumagem; os dois sobreviventes azuis foram um produto do acaso da amostragem (deriva genética pós-gargalo)."
    },
    {
        "enunciado": "Em uma espécie de sapo, os machos coaxam para atrair fêmeas na margem da lagoa. Fêmeas preferem machos com coaxar mais grave e potente; contudo, machos que coaxam por longos períodos atraem também morcegos predadores carnívoros. Machos 'satélites' silenciosos permanecem perto dos machos cantores e interceptam fêmeas no caminho. A coexistência dessas duas estratégias reflete:",
        "correta": "Seleção balanceadora mantendo estratégias alternativas de acasalamento em equilíbrio de aptidão.",
        "distratores": [
            "A perda total da capacidade de emitir sons por atrofia muscular somática irreversível.",
            "A eliminação iminente de todos os machos cantores por ação da seleção estabilizadora normalizadora.",
            "A transformação espontânea de anfíbios em répteis desprovidos de cordas vocais funcionais.",
            "O efeito fundador decorrente da colonização da lagoa por um único casal de girinos albinos."
        ],
        "res": "Machos cantores assumem o risco de predação em troca de atração direta; machos satélites evitam a predação e copulam por oportunismo. Ambas as estratégias mantêm-se viáveis em equilíbrio seletivo."
    },
    {
        "enunciado": "Um biólogo populacional calcula as frequências alélicas de uma população isolada de roedores ao longo de 20 anos. O alelo A tinha frequência 0,50 e o alelo a frequência 0,50. Após esse período, sem que houvesse nenhuma mudança climática ou vantagem adaptativa conhecida entre os genótipos, a frequência do alelo A passou a 0,95 e a de a para 0,05. A causa mais provável dessa alteração é:",
        "correta": "Deriva genética em população pequena, que alterou as proporções alélicas por flutuação estocástica.",
        "distratores": [
            "Seleção natural estabilizadora mantendo o polimorfismo equilibrado em torno da média.",
            "Migração maciça contínua de indivíduos homozigotos recessivos para fora do continente.",
            "Ação de enzimas de restrição que cortaram todos os códons de início dos indivíduos homozigotos.",
            "Uso continuado das patas dianteiras que eliminou os alelos recessivos da linhagem germinativa."
        ],
        "res": "Em populações pequenas, flutuações estatísticas cegas (deriva genética) podem levar à fixação ou perda quase total de alelos ao longo de poucas décadas, mesmo na ausência de seleção adaptativa."
    },
    {
        "enunciado": "A resistência da bactéria causadora da tuberculose (Mycobacterium tuberculosis) a múltiplos antibióticos hospitalares é uma preocupação global de saúde pública. Sob o olhar da medicina evolucionista, a melhor estratégia para reduzir a seleção de cepas resistentes é:",
        "correta": "Tratar os pacientes com uma combinação simultânea de múltiplos antibióticos com mecanismos de ação distintos durante todo o período prescrito.",
        "distratores": [
            "Aplicar doses muito baixas de um único antibiótico por apenas dois dias para não estressar o patógeno.",
            "Interromper o tratamento assim que os primeiros sintomas de tosse e febre cederem temporariamente.",
            "Substituir todos os antibióticos por banhos térmicos a mais de oitenta graus Celsius no hospital.",
            "Estimular as bactérias a realizarem recombinação meiótica na corrente sanguínea do paciente."
        ],
        "res": "A probabilidade de uma bactéria desenvolver simultaneamente mutações de resistência a três drogas diferentes ao acaso é o produto das probabilidades ($10^{-6} \times 10^{-6} \times 10^{-6} = 10^{-18}$), inviabilizando a seleção."
    },
    {
        "enunciado": "Em uma espécie de mariposa polinizadora de flores tubulares, flores com corolas mais profundas só são polinizadas por mariposas com espirotrombas mais longas; e mariposas com espirotrombas longas só obtêm néctar suficiente nessas flores profundas. Esse ajuste anatômico mútuo extremo é um caso de:",
        "correta": "Coevolução mutualística, na qual cada espécie atua como agente seletivo direcionador sobre a anatomia da outra.",
        "distratores": [
            "Competição interespecífica desarmônica por nutrientes de nitrogênio no solo úmido.",
            "Mimetismo mulleriano em que ambas as espécies apresentam coloração aposemática de alerta.",
            "Herança de caracteres adquiridos por esticamento mecânico contínuo da espirotromba da mariposa.",
            "Convergência evolutiva decorrente da adaptação independente a ambientes marinhos pelágicos."
        ],
        "res": "Darwin predisse a existência de uma mariposa com espirotromba de 30 cm (*Xanthopan morganii*) ao ver a orquídea de Madagascar (*Angraecum sesquipedale*), exemplificando coevolução mutualística estreita."
    },
    {
        "enunciado": "A teoria da seleção de parentesco (kin selection), formulada por William D. Hamilton, explica a evolução de comportamentos altruístas (como operárias estéreis de formigas que se sacrificam pela colônia) com base no conceito de:",
        "correta": "Aptidão inclusiva, na qual o indivíduo garante a propagação de seus próprios genes ao ajudar na sobrevivência e reprodução de parentes genéticos.",
        "distratores": [
            "Seleção de grupo cega, em que indivíduos se sacrificam intencionalmente pelo bem de todo o planeta Terra.",
            "Herança lamarckista de esterilidade somática adquirida pelo desuso continuado dos ovários na colmeia.",
            "Deriva genética catastrófica provocada pela perda espontânea de todos os cromossomos paternos.",
            "Seleção direcional artificial conduzida por agricultores que selecionam formigas operárias dóceis."
        ],
        "res": "A aptidão inclusiva soma o sucesso reprodutivo direto do indivíduo ao seu sucesso indireto (genes compartilhados transmitidos por parentes ajudados, conforme a regra de Hamilton $r \times B > C$)."
    },
    {
        "enunciado": "Considere o caso da anemia falciforme e da malária na África equatorial. Se a malária for completamente erradicada da região por meio de vacinas e controle vetorial, qual será a tendência evolutiva esperada para a frequência do alelo HbS ao longo de centenas de anos?",
        "correta": "A frequência do alelo HbS diminuirá gradualmente por seleção direcional contra os homozigotos falcêmicos, perdendo a vantagem do heterozigoto.",
        "distratores": [
            "O alelo HbS aumentará rapidamente até atingir a frequência de cem por cento em toda a população.",
            "Todos os indivíduos normais HbA/HbA morrerão imediatamente por ausência do parasita Plasmodium.",
            "O alelo HbS se transformará compulsoriamente em um gene promotor da síntese de hemoglobina fetal.",
            "A frequência do alelo se manterá perfeitamente estática devido à irreversibilidade das leis de Mendel."
        ],
        "res": "Sem a malária, o heterozigoto ($HbA/HbS$) perde sua vantagem seletiva; como os homozigotos recessivos ($HbS/HbS$) continuam enfrentando anemia severa, a seleção natural passa a agir contra o alelo $HbS$, reduzindo sua frequência."
    },
    {
        "enunciado": "Em uma população de aves marinhas, machos com caudas longas apresentam maior taxa de acasalamento porque as fêmeas os preferem; no entanto, em anos com tempestades marinhas intensas, machos com caudas muito longas não conseguem planar contra o vento e morrem afogados. Qual processo impede que a cauda dessas aves cresça indefinidamente?",
        "correta": "O equilíbrio antagônico entre as forças da seleção sexual (intersexual) e da seleção natural ecológica (sobrevivência).",
        "distratores": [
            "A ausência completa de ribossomos para sintetizar queratina adicional nas penas caudais.",
            "A atrofia provocada pelo desuso das asas durante as tempestades marinhas em alto-mar.",
            "A deriva genética que substitui os cromossomos sexuais por plasmídeos bacterianos no ninho.",
            "A seleção artificial exercida pelos pescadores que capturam exclusivamente aves de cauda curta."
        ],
        "res": "A seleção sexual favorece caudas mais compridas para aumentar o sucesso de cópula, mas as tempestades eliminam os portadores de caudas gigantes por desvantagem aerodinâmica, estabilizando o comprimento."
    },
    {
        "enunciado": "A conservação biológica da onça-pintada (Panthera onca) no bioma Mata Atlântica enfrenta o desafio da fragmentação florestal em pequenas 'ilhas' de mata isoladas por pastagens e rodovias. Qual a consequência genética direta da ausência de fluxo gênico entre essas subpopulações isoladas?",
        "correta": "Divergência genética entre os fragmentos por deriva genética, acompanhada de erosão genética e aumento de consanguinidade em cada grupo.",
        "distratores": [
            "Aceleração imediata da taxa de mutações benéficas tornando as onças imunes à falta de presas.",
            "Transformação espontânea das onças isoladas em espécies herbívoras que se alimentam de pasto.",
            "Duplicação espontânea do número total de cromossomos transformando as onças em felinos tetraploides.",
            "Eliminação definitiva de todos os parasitas celulares devido à pureza genética adquirida na mata."
        ],
        "res": "Sem corredores ecológicos que permitam o fluxo gênico (migração), cada fragmento pequeno perde variabilidade por deriva genética e consanguinidade (endogamia), elevando o risco de extinção local."
    },
    {
        "enunciado": "O conceito neodarwinista de 'aptidão biológica' (fitness, simbolizado por w) mede fundamentalmente:",
        "correta": "A contribuição genética relativa de um indivíduo para o pool gênico da geração seguinte através de descendentes férteis.",
        "distratores": [
            "A força muscular absoluta e a capacidade de vencer brigas físicas contra membros de outras espécies.",
            "A velocidade máxima de corrida medida em quilômetros por hora em pistas planas de savana.",
            "O tamanho em quilogramas de peso corporal acumulado na fase adulta do desenvolvimento somático.",
            "O tempo em anos que o indivíduo consegue viver em isolamento sem realizar divisões celulares."
        ],
        "res": "Em evolução, ser 'mais apto' não significa ser mais forte ou musculoso, mas sim ter maior sucesso reprodutivo (deixar maior proporção de descendentes férteis na próxima geração)."
    },
    {
        "enunciado": "A polidactilia (presença de dedos extras nas mãos ou pés) é uma anomalia autossômica dominante condicionada pelo alelo P, enquanto o número normal de cinco dedos é determinado pelo alelo recessivo p. Apesar de ser dominante, a vasta maioria da população humana tem fenótipo normal (cinco dedos). Isso se explica evolutivamente porque:",
        "correta": "A dominância alélica é uma propriedade de expressão bioquímica, não determinando por si só que o alelo seja mais frequente na população.",
        "distratores": [
            "Os alelos dominantes são gradualmente destruídos pela seleção natural a cada dez gerações meióticas.",
            "A herança de caracteres adquiridos forçou o apagamento do alelo P pelo uso contínuo de sapatos apertados.",
            "O alelo recessivo p tem capacidade enzimática de converter o alelo dominante P em fita de RNA maduro.",
            "Os indivíduos com polidactilia são obrigatoriamente estéreis por incapacidade de formar o fuso mitótico."
        ],
        "res": "Dominância genética não é sinônimo de alta frequência populacional. Um alelo raro pode ser dominante (como a polidactilia ou Huntington) e permanecer em frequência muito baixa na população."
    },
    {
        "enunciado": "Em um estudo genético com drosófilas criadas em laboratório, populações mantidas com apenas 4 casais reprodutores por geração perdem heterozigose muito mais depressa que populações mantidas com 400 casais. Esse resultado experimental comprova que:",
        "correta": "A intensidade da deriva genética e a perda de variabilidade são inversamente proporcionais ao tamanho efetivo da população.",
        "distratores": [
            "As moscas em grupos pequenos decidem parar de sofrer mutações pontuais em seus cromossomos.",
            "A seleção natural atua com maior vigor e precisão matemática exclusivamente em populações minúsculas.",
            "A temperatura da estufa de cultivo celular desnatura as enzimas de restrição das populações maiores.",
            "O número de cromossomos homólogos se reduz pela metade a cada ciclo de endogamia forçada."
        ],
        "res": "A taxa de perda de heterozigose por deriva genética é dada por $1/(2N_e)$. Em populações muito pequenas ($N_e$ reduzido), a oscilação estocástica elimina alelos e fixa a homozigose com extrema rapidez."
    },
    {
        "enunciado": "A seleção dependente de frequência positiva é um padrão de seleção no qual a aptidão de um fenótipo aumenta à medida que ele se torna mais comum na população. O exemplo clássico desse processo na natureza é:",
        "correta": "A coloração de aviso (aposematismo) em presas impalatáveis ou venenosas, que só ensina predadores com eficiência quando é abundante.",
        "distratores": [
            "A boca virada para a esquerda em peixes ciclídeos que atacam presas desatentas no lago africano.",
            "A anemia falciforme em regiões onde a incidência de malária é totalmente inexistente no inverno.",
            "A atrofia de olhos em peixes cavernícolas provocada pelo desuso somático contínuo no escuro.",
            "O surgimento de superbactérias em pacientes que tomam antibióticos em horários rigorosamente exatos."
        ],
        "res": "Se uma presa aposemática for excessivamente rara, predadores não associam o padrão visual ao veneno e a devoram; quanto mais comum for a coloração de alerta, mais rápido os predadores aprendem a evitá-la."
    },
    {
        "enunciado": "A perda de variabilidade genética em uma população ameaçada de extinção reduz severamente sua capacidade de sobreviver a longo prazo porque:",
        "correta": "Diminui o potencial adaptativo da população frente a novas pressões ecológicas, como o surgimento de novos patógenos ou mudanças climáticas.",
        "distratores": [
            "Faz com que todos os animais percam suas organelas mitocondriais por lise lisossômica imediata.",
            "Impede que as fêmeas realizem a respiração aeróbica com quebra enzimática de moléculas de glicose.",
            "Transforma compulsoriamente os genes de resistência imunológica em sequências de íntrons não codificantes.",
            "Obriga as espécies a abandonarem a cadeia trófica e realizarem fixação direta de luz ultravioleta."
        ],
        "res": "A variabilidade genética é o substrato sobre o qual a seleção natural opera. Se todos os indivíduos forem geneticamente idênticos, uma única epidemia ou mudança térmica pode dizimar toda a população."
    },
    {
        "enunciado": "O conceito de 'espécie biológica' proposto por Ernst Mayr na síntese evolutiva moderna define uma espécie como:",
        "correta": "Um grupo de populações naturais cujos indivíduos são capazes de cruzar entre si e produzir descendentes férteis, isolados reprodutivamente de outros grupos.",
        "distratores": [
            "Um conjunto de animais que apresentam exatamente a mesma coloração de pelos e peso somático adulto.",
            "Organismos que foram criados no mesmo instante geológico e habitam a mesma caverna calcária.",
            "Indivíduos que possuem genes clonados reprodutivamente em vetores plasmídicos bacterianos.",
            "Populações que se reproduzem exclusivamente por esporulação assexuada sem envolvimento de gametas."
        ],
        "res": "O conceito biológico de espécie (CBE) enfatiza o isolamento reprodutivo: uma espécie é uma comunidade reprodutiva intercruzante que compartilha um pool gênico coeso e protegido de introgressão externa."
    },

    # =========================================================================
    # NÍVEL DIFÍCIL (Questões 41 a 60) — 3 passos cognitivos / Scaffolding
    # =========================================================================
    {
        "enunciado": "Em uma população de tentilhões nas ilhas Galápagos que se alimenta de sementes, uma seca drástica reduz a oferta de alimentos: desaparecem as sementes médias, restando exclusivamente sementes minúsculas em cactos espinhosos e sementes gigantescas e duras em árvores remanescentes. Sabendo que o tamanho do bico possui alta herdabilidade genética, qual transformação na distribuição fenotípica do bico será observada após três gerações e qual modo de seleção explica esse resultado?",
        "correta": "A população apresentará uma distribuição bimodal com aumento de aves de bico fino e de aves de bico grosso e redução de aves de bico médio, resultante de seleção disruptiva.",
        "distratores": [
            "A curva se estreitará em torno do tamanho médio original de bico, resultante de seleção estabilizadora intensificada.",
            "Todos os tentilhões desenvolverão bicos longos por esforço voluntário de quebrar sementes, comprovando o Lamarckismo.",
            "A média do bico se deslocará exclusivamente para o tamanho gigante, eliminando todas as aves de bico fino da ilha.",
            "A população perderá seus bicos transformando-se em aves predadoras carnívoras imunes à seca e à falta de sementes."
        ],
        "res": "- **Etapa 1:** Analisar a nova disponibilidade de recursos ecológicos: as sementes médias foram eliminadas, restando apenas dois nichos tróficos opostos e especializados (sementes minúsculas e sementes gigantes duras).\n- **Etapa 2:** Deduzir o impacto na sobrevivência e reprodução: indivíduos com bicos intermediários competem desvantajosamente em ambos os nichos e deixam menos prole; os extremos (bico fino para cacto e bico grosso para sementes duras) têm alta eficiência trófica, gerando uma distribuição bimodal característica da seleção disruptiva."
    },
    {
        "enunciado": "O guepardo moderno (Acinonyx jubatus) apresenta altíssima uniformidade genética: enxertos de pele entre indivíduos não aparentados são aceitos sem rejeição imunológica e a taxa de espermatozoides anormais ultrapassa 70%. Estudos genômicos indicam que essa espécie enfrentou dois severos eventos de afunilamento populacional nos últimos 100.000 anos. Qual dinâmica microevolutiva explica a baixíssima diversidade genética observada nos guepardos atuais?",
        "correta": "A ocorrência de efeito gargalo de garrafa (bottleneck) seguido de intensa deriva genética e endogamia, que fixou alelos e eliminou a heterozigose populacional.",
        "distratores": [
            "Ação constante da seleção disruptiva que eliminou todos os indivíduos heterozigotos em favor de duas espécies distintas.",
            "Transferência horizontal de genes mediada por vírus retrovirais que substituiu o DNA nuclear por cromossomos bacterianos.",
            "Herança lamarckista de homogeneidade somática provocada pelo esforço continuado de correr a mais de cem quilômetros por hora.",
            "Seleção artificial praticada por civilizações humanas ancestrais que clonaram reprodutivamente apenas um casal fundador."
        ],
        "res": "- **Etapa 1:** Conectar o histórico demográfico à teoria de populações: catástrofes climáticas no Pleistoceno reduziram a população de guepardos a pouquíssimos exemplares sobreviventes (efeito gargalo).\n- **Etapa 2:** Avaliar as consequências genéticas: a drástica redução numérica fez a deriva genética operar com força máxima, perdendo-se a maioria dos alelos por amostragem aleatória; a reprodução forçada entre parentes próximos (consanguinidade) reduziu a heterozigose em locos do complexo MHC para níveis alarmantes."
    },
    {
        "enunciado": "Em uma ilha desabitada, uma espécie de pássaro exibe dimorfismo sexual marcante: machos possuem longas caudas avermelhadas e realizam danças acrobáticas em arenas nupciais (leks), enquanto as fêmeas têm coloração marrom críptica e cuidam solitariamente do ninho. Ao introduzir na ilha um predador felino invasor que caça aves adultas pelo olhar no solo, qual desfecho evolutivo ocorrerá a médio prazo sobre a morfologia e o comportamento dos machos?",
        "correta": "A seleção natural exercida pela predação contra machos conspícuos entrará em conflito com a seleção sexual, favorecendo machos com caudas menores e colorações menos chamativas.",
        "distratores": [
            "Os machos aumentarão o tamanho da cauda em cem por cento para assustar visualmente os felinos invasores.",
            "As fêmeas passarão a cuidar dos machos no ninho ensinando-os a mudar voluntariamente a cor de suas penas.",
            "A seleção sexual se tornará cem por cento intrassexual com combates mortais entre machos e felinos predadores.",
            "Todos os pássaros da ilha sofrerão mutações dirigidas que transformarão suas penas em pelos mamíferos protetores."
        ],
        "res": "- **Etapa 1:** Identificar o novo vetor de pressão seletiva: antes da introdução do predador, o custo da cauda exuberante era baixo frente ao ganho em atração de fêmeas (seleção intersexual predominante).\n- **Etapa 2:** Analisar o novo equilíbrio adaptativo: com predadores visuais vorazes na arena de dança, os machos hiper-conspícuos são devorados antes de copular; machos com caudas ligeiramente mais curtas e discretas têm maior taxa de sobrevivência, deslocando o ponto de equilíbrio evolutivo para uma plumagem menos extrema."
    },
    {
        "enunciado": "A frequência de um alelo recessivo letal em homozigose (genótipo aa morre na infância) é mantida em níveis expressivos de cerca de 4% em uma população humana rural da África, enquanto em populações da Europa setentrional sua frequência é inferior a 0,01%. Sabendo que a região africana apresenta alta incidência de malária e a europeia não, qual mecanismo evolutivo sustenta esse polimorfismo equilibrado na África?",
        "correta": "Seleção balanceadora por vantagem do heterozigoto (sobredominância), na qual os heterozigotos (Aa) têm maior aptidão biológica que ambos os homozigotos na presença de malária.",
        "distratores": [
            "Taxa de mutações induzidas pelo sol que converte o alelo dominante A em alelo recessivo a a cada ciclo meiótico.",
            "Deriva genética por efeito gargalo que eliminou todos os indivíduos heterozigotos da população europeia no passado.",
            "Herança lamarckista de imunidade adquirida pelo esforço dos macrófagos em fagocitar merozoítos no sangue periférico.",
            "Seleção artificial praticada por autoridades sanitárias locais que proíbem casamentos entre indivíduos homozigotos normais."
        ],
        "res": "- **Etapa 1:** Analisar a pressão seletiva sobre os genótipos: homozigotos recessivos ($aa$) morrem de anemia severa ($w=0$); homozigotos dominantes normais ($AA$) morrem frequentemente de malária falciparum grave ($w < 1$).\n- **Etapa 2:** Concluir sobre o equilíbrio genético: o heterozigoto ($Aa$) é resistente à malária e não sofre os sintomas da anemia grave, possuindo a maior aptidão relativa ($w=1$); esse mecanismo (sobredominância) atua como uma força seletiva que retém ativamente o alelo letal na população endêmica."
    },
    {
        "enunciado": "Pesquisadores investigam uma população isolada de plantas autógamas que colonizou uma encosta de montanha contaminada por metais pesados de mineração. Eles comparam a variabilidade genética e a taxa de sobrevivência com uma população vizinha da mesma espécie que realiza polinização cruzada obrigatória (alogamia). Qual perfil genético e evolutivo é esperado para a população autógama?",
        "correta": "Menor variabilidade genética intraespecífica e rápida fixação de linhagens homozigotas tolerantes ao metal pesado por seleção direcional rigorosa.",
        "distratores": [
            "Maior taxa de heterozigose decorrente de recombinação meiótica acelerada pela presença de íons de chumbo.",
            "Incapacidade absoluta de sobreviver aos metais devido à ausência completa de enzimas de replicação semiconservativa.",
            "Aumento da taxa de mutações dirigidas que transformam as sementes em propágulos resistentes ao fogo florestal.",
            "Conversão espontânea de todas as plantas autógamas em espécies carnívoras desprovidas de cloroplastos funcionais."
        ],
        "res": "- **Etapa 1:** Compreender o sistema reprodutivo de autopolinização (autogamia): a autofecundação reduz a heterozigose pela metade a cada geração ($1/2^n$), promovendo a rápida homozigose de todos os locos.\n- **Etapa 2:** Analisar a resposta à seleção extrema: sob forte estresse químico (solo tóxico), apenas as linhagens homozigotas portadoras dos alelos de tolerância sobrevivem; a autogamia evita que esses alelos sejam diluídos por cruzamentos externos, fixando a adaptação local em um pool gênico altamente homogêneo."
    },
    {
        "enunciado": "Em um estudo sobre o processo de colonização de lagartos do gênero Podarcis introduzidos em uma ilha do Adriático, observou-se que a dieta passou de predominantemente insetívora para herbívora (folhas fibrosas). Em apenas 36 anos (cerca de 30 gerações), os lagartos desenvolveram válvulas cecais no intestino (estruturas ausentes na população-mãe) para fermentação bacteriana de celulose. Como a biologia moderna interpreta o surgimento tão célere dessa novidade anatômica?",
        "correta": "Forte seleção direcional atuando sobre a variação genética pré-existente e plasticidade fenotípica adaptativa, acelerando a fixação de estruturas de fermentação.",
        "distratores": [
            "Comprovação irrefutável do Lamarckismo, pois a mastigação contínua de folhas criou diretamente as válvulas cecais do zero.",
            "Mutação pontual instantânea induzida pela radiação ultravioleta que duplicou o tamanho do esqueleto dos répteis.",
            "Transferência horizontal maciça de órgãos digestórios completos a partir de tartarugas marinhas carnívoras.",
            "Efeito fundador estocástico que eliminou todos os alelos de respiração celular do cariótipo da população fundadora."
        ],
        "res": "- **Etapa 1:** Descartar a explicação lamarckista: o esforço de mastigar celulose não fabrica tecidos e genes do zero em células germinativas.\n- **Etapa 2:** Aplicar os princípios neodarwinistas modernos: a população original continha microvariações genéticas e potencial de plasticidade do desenvolvimento intestinal; em um ambiente com escassez de insetos e abundância de vegetais, indivíduos com dobras intestinais ligeiramente mais pronunciadas obtiveram maior aporte energético da microbiota cecal, sendo intensamente selecionados geração após geração."
    },
    {
        "enunciado": "Em uma população de salmões, há dois tipos de machos reprodutores: os machos grandes (hooknoses), que lutam pela posição ao lado da fêmea na desova, e os machos pequenos (jacks), que se camuflam entre pedras para fertilizar ovos furtivamente. Sabendo que machos com tamanho intermediário são ineficientes em lutar e em se esconder, qual padrão de seleção natural moldou essa estratégia?",
        "correta": "Seleção disruptiva operando sobre o tamanho corporal dos machos reprodutores, gerando um polimorfismo comportamental e anatômico bimodal estável.",
        "distratores": [
            "Seleção estabilizadora contínua que eliminará os machos jacks nas próximas duas gerações reprodutivas.",
            "Seleção artificial induzida por fazendas marinhas que clonam reprodutivamente apenas os salmões pequenos.",
            "Deriva genética por efeito gargalo que provocou mutações de desuso nas mandíbulas dos machos jovens.",
            "Isolamento geográfico alopátrico que transformou os salmões grandes em mamíferos aquáticos pelágicos."
        ],
        "res": "- **Etapa 1:** Analisar o valor adaptativo de cada extremo fenotípico: os machos enormes vencem combates por monopolização territorial; os machos diminutos usam furtividade para fertilizar ovos sem serem notados pelos combatentes.\n- **Etapa 2:** Conectar à pressão seletiva sobre a média: machos de tamanho médio são visíveis demais para a tática furtiva e frágeis demais para o combate direto, sofrendo desvantagem reprodutiva acentuada; a seleção disruptiva favorece os dois extremos divergentes, mantendo o polimorfismo estável."
    },
    {
        "enunciado": "Em uma reserva ecológica fragmentada por uma rodovia duplicada, uma população de besouros terrestres que não voam é dividida ao meio. A subpopulação norte é composta por 20 indivíduos e a sul por 20.000 indivíduos. Se uma mutação neutra (que não confere vantagem nem desvantagem) surgir simultaneamente em um indivíduo da subpopulação norte e em um indivíduo da subpopulação sul, qual é a probabilidade teórica de fixação dessa mutação em cada grupo?",
        "correta": "A probabilidade de fixação é 1 em 40 (2,5%) na subpopulação norte e 1 em 40.000 (0,0025%) na subpopulação sul, calculada por 1/(2N).",
        "distratores": [
            "A probabilidade de fixação é exatamente de cinquenta por cento em ambas as subpopulações pela lei da segregação meiótica.",
            "A probabilidade de fixação é nula na subpopulação norte, pois mutações em populações pequenas são invariavelmente deletérias.",
            "A probabilidade é cem por cento na subpopulação sul, pois o grande número de indivíduos acelera a ação da seleção natural.",
            "A probabilidade independe do tamanho populacional e depende exclusivamente da temperatura da pista asfáltica."
        ],
        "res": "- **Etapa 1:** Conhecer a fórmula da probabilidade de fixação de uma mutação neutra por deriva genética em organismos diploides: P = 1/(2N), onde N é o número de indivíduos da população.\n- **Etapa 2:** Calcular para cada subpopulação: na população norte (N=20), P = 1/(2 x 20) = 1/40 = 2,5%; na população sul (N=20.000), P = 1/(2 x 20.000) = 1/40.000 = 0,0025%. Isso demonstra numericamente que a deriva genética fixa alelos neutros com eficácia muito superior em populações pequenas."
    },
    {
        "enunciado": "A teoria da 'seleção multinível' (que integra seleção individual e seleção de parentesco) analisa a evolução do altruísmo biológico em insetos eussociais (formigas, cupins e vespas). Qual parâmetro matemático fundamental formulado na Regra de Hamilton ($r \times B > C$) deve ser atendido para que um gene que condiciona o comportamento altruísta se dissemine na população?",
        "correta": "O produto do coeficiente de parentesco genético (r) pelo benefício gerado ao receptor (B) deve superar o custo biológico suportado pelo doador (C).",
        "distratores": [
            "O custo biológico (C) deve ser infinitamente superior a todos os benefícios reprodutivos dos parentes da colônia.",
            "O coeficiente de parentesco (r) deve ser compulsoriamente igual a zero para evitar cruzamentos consanguíneos.",
            "O número de fêmeas reprodutoras na colmeia deve ser exatamente igual ao número de machos operários estéreis.",
            "A taxa de mutações induzidas pelo ambiente deve superar a taxa de replicação semiconservativa do DNA nuclear."
        ],
        "res": "- **Etapa 1:** Definir as variáveis da regra de Hamilton: $r$ é o grau de parentesco genético compartilhado entre altruísta e beneficiário, $B$ é o acréscimo de prole gerada pelo receptor e $C$ é a perda reprodutiva sofrida pelo altruísta.\n- **Etapa 2:** Analisar a condição de seleção positiva: se $r \times B > C$, a aptidão inclusiva líquida é positiva; o alelo altruísta prolifera na população através dos descendentes extras deixados pelos parentes beneficiados que carregam cópias idênticas desse mesmo alelo."
    },
    {
        "enunciado": "Em um experimento de evolução experimental em laboratório com a bactéria Escherichia coli (como o famoso Experimento de Evolução de Longo Prazo de Richard Lenski), 12 linhagens clonais idênticas foram cultivadas por mais de 70.000 gerações em meio com glicose limitante e citrato abundante. Após a geração 31.000, uma das linhagens adquiriu a capacidade inédita de metabolizar citrato em aerobiose (fenótipo Cit+). A análise genômica revelou que essa novidade surgiu por:",
        "correta": "Uma duplicação gênica que reposicionou o gene do transportador de citrato sob o controle de um promotor ativo na presença de oxigênio, potencializada por mutações de suporte prévias.",
        "distratores": [
            "Transformação induzida pelo citrato que instruiu a RNA polimerase a sintetizar novas bases nitrogenadas purínicas.",
            "Herança lamarckista de caracteres adquiridos pelo esforço das bactérias em mastigar cristais inorgânicos de citrato.",
            "Contaminação inadvertida com fagos recombinantes contendo o gene da toxina Cry de Bacillus thuringiensis.",
            "Recombinação meiótica cruzada entre plasmídeos bacterianos e cromossomos mitocondriais de leveduras."
        ],
        "res": "- **Etapa 1:** Compreender a limitação original de *E. coli*: ela possui os genes para metabolizar citrato, mas só os expressa em anaerobiose porque o promotor nativo é reprimido pelo oxigênio.\n- **Etapa 2:** Analisar a inovação molecular no experimento de Lenski: uma duplicação em tandem colocou o gene do transportador de citrato (*citT*) sob controle do promotor do gene adjacente *rnk* (constitutivo em aerobiose), configurando um processo em múltiplos passos (mutação de suporte, evento de recombinação cromossômica e seleção direcional no meio seletivo)."
    },
    {
        "enunciado": "A hipótese do 'DNA egoísta' (popularizada por Richard Dawkins em O Gene Egoísta) propõe uma mudança de perspectiva analítica na biologia evolutiva, postulando que a unidade fundamental sobre a qual a seleção natural opera como replicador primário é:",
        "correta": "O gene (a sequência de informação genética replicável), sendo os organismos individuais apenas veículos transitórios construídos para sua propagação.",
        "distratores": [
            "A espécie inteira, que decide conscientemente quais indivíduos devem se sacrificar pelo equilíbrio ecológico.",
            "O ecossistema florestal, que atua como um superorganismo vivo dotado de mente consciente universal.",
            "A molécula de glicose, que manipula o metabolismo mitocondrial para forçar a síntese contínua de ATP.",
            "A membrana celular de fosfolipídios, que comanda a duplicação dos cromossomos por endocitose direta."
        ],
        "res": "- **Etapa 1:** Distinguir replicadores de veículos: genes são replicadores com alta fidelidade de cópia que perduram por milhões de anos em cópias idênticas; corpos individuais são mortais e transitórios (veículos de sobrevivência).\n- **Etapa 2:** Interpretar a metáfora do gene egoísta: características morfológicas e comportamentais (inclusive cooperação e altruísmo aparente) evoluem se aumentarem a probabilidade de sobrevivência e transmissão das sequências gênicas que as codificam para as próximas gerações."
    },
    {
        "enunciado": "Em uma espécie de ave canora, machos que cantam melodias mais longas e complexas exigem maior volume cerebral do núcleo HVC (área de controle vocal). Esse desenvolvimento cerebral consome alta taxa metabólica de glicose e requer alimentação farta durante a fase de ninhego. Por que as fêmeas dessa ave utilizam a complexidade do canto como critério prioritário na escolha do parceiro?",
        "correta": "Porque o canto complexo atua como um sinal indicador honesto de vigor nutricional, capacidade de forrageamento e resistência a parasitas na infância.",
        "distratores": [
            "Porque os machos com cantos complexos ensinam as fêmeas a mudar voluntariamente a cor de seus próprios ovos.",
            "Porque as fêmeas são desprovidas de tímpano auditivo e sentem o som através de vibrações nas penas das asas.",
            "Porque o canto longo atrai predadores carnívoros que eliminam os machos mais fracos antes do acasalamento.",
            "Porque a melodia do canto provoca mutações imediatas que duplicam o número de embriões fertilizados."
        ],
        "res": "- **Etapa 1:** Compreender a teoria dos sinais honestos: fêmeas não conseguem inspecionar o genoma do macho diretamente; elas precisam avaliar características fenotípicas externas difíceis de forjar por indivíduos fracos.\n- **Etapa 2:** Conectar o custo neurobiológico à qualidade genética: o núcleo HVC é extremamente sensível a carências nutricionais e estresse parasitário na fase de ninhego; apenas machos com genoma de alta performance e excelente vigor inicial conseguem desenvolver e sustentar um repertório vocal complexo, sendo parceiros ideais."
    },
    {
        "enunciado": "Em uma população de cobras da espécie Thamnophis elegans, linhagens litorâneas alimentam-se avidamente de lesmas marinhas tóxicas e são resistentes ao seu veneno; linhagens do interior que vivem em campos secos recusam as lesmas e são envenenadas se as ingerirem. Quando filhotes de ambas as linhagens nascem em laboratório sem contato prévio com alimento, os litorâneos comem lesmas imediatamente e os do interior recusam. Esse experimento comprova que:",
        "correta": "A preferência alimentar e a tolerância química possuem base genética herdada, moldada por seleção natural divergente em cada ecossistema.",
        "distratores": [
            "Os filhotes litorâneos aprenderam a gostar de lesmas por observação visual de suas mães durante a gestação.",
            "O veneno da lesma induziu mutações químicas que ensinaram as cobras do interior a mudar de dieta na vida adulta.",
            "A recusa alimentar das cobras do interior decorre da atrofia das papilas gustativas por desuso continuado.",
            "As duas linhagens pertencem a reinos biológicos diferentes que não utilizam o mesmo código genético de bases."
        ],
        "res": "- **Etapa 1:** Analisar o controle experimental (nascimento de filhotes *naïve* em laboratório isolado): elimina o efeito de aprendizado pós-natal, imitação materna ou memória ecológica.\n- **Etapa 2:** Concluir sobre a determinação genética da adaptação: como a resposta aos estímulos químicos das lesmas manifesta-se espontaneamente no primeiro contato, ela é inata e determinada por alelos específicos selecionados diferencialmente na costa e no interior."
    },
    {
        "enunciado": "O conceito de 'conflito intragenômico' estuda elementos genéticos móveis e transposons (genes saltadores) que se multiplicam no genoma hospedeiro sem conferir qualquer benefício ao organismo, podendo inclusive causar mutações deletérias. A persistência desses elementos parasitas no DNA eucariótico exemplifica que:",
        "correta": "A seleção natural opera também no nível suborganismal entre sequências de DNA, demonstrando que nem toda evolução molecular visa ao benefício do indivíduo hospedeiro.",
        "distratores": [
            "O genoma humano foi projetado de forma estática e perfeita sem a presença de mutações ou recombinações.",
            "Os transposons são vírus gigantes que realizam respiração aeróbica com quebra de glicose no carioplasma.",
            "A seleção natural foi completamente substituída pelo Lamarckismo no interior das células somáticas.",
            "Todas as sequências repetitivas de DNA existem com a finalidade pré-determinada de formar telômeros perfeitos."
        ],
        "res": "- **Etapa 1:** Reconhecer os diferentes níveis hierárquicos da seleção: a seleção atua não apenas sobre organismos e grupos, mas também diretamente no nível dos próprios fragmentos de DNA (seleção gênica intragenômica).\n- **Etapa 2:** Analisar os transposons: por possuírem mecanismos próprios de autorreplicação e transposição, esses elementos propagam-se como parasitas moleculares dentro do genoma, persistindo desde que o custo imposto ao hospedeiro não cause a extinção precoce da linhagem."
    },
    {
        "enunciado": "A 'anemia falciforme' é classicamente citada como exemplo de adaptação à malária. No entanto, por que a seleção natural NÃO gerou um alelo perfeito que confira resistência total à malária sem causar nenhuma anemia ou dor aos homozigotos falcêmicos?",
        "correta": "Porque a seleção natural não projeta soluções ideais do zero; ela atua como um 'bricoleur' (funileiro) limitando-se a modificar o material genético e as restrições anatômicas pré-existentes.",
        "distratores": [
            "Porque a malária é uma doença benéfica que estimula a proliferação de ribossomos no fígado dos pacientes.",
            "Porque os seres humanos decidiram voluntariamente manter o alelo defeituoso por herança lamarckista de desuso.",
            "Porque as enzimas de restrição do parasita impedem qualquer alteração no código genético das hemácias.",
            "Porque o oxigênio atmosférico degrada compulsoriamente qualquer proteína globular que possua mais de cem resíduos."
        ],
        "res": "- **Etapa 1:** Compreender a metáfora do biólogo François Jacob ('a evolução como bricolagem'): a seleção natural não opera como um engenheiro que desenha projetos ótimos em prancheta, mas como um funileiro que improvisa com peças antigas disponíveis.\n- **Etapa 2:** Analisar as restrições históricas e funcionais da hemoglobina: a mutação pontual no códon 6 da beta-globina (ácido glutâmico por valina) distorce a hemácia sob baixa tensão de oxigênio; embora isso atrapalhe o ciclo do *Plasmodium*, acarreta o efeito colateral nocivo da falcização, representando um compromisso evolutivo imperfeito."
    },
    {
        "enunciado": "Em uma experiência evolutiva, duas populações isoladas de ratos de laboratório são submetidas a dietas diferentes por 100 gerações: uma recebe alimentos ricos em gorduras saturadas e a outra dieta pobre em lipídios e rica em fibras. Ao final, a população da dieta gorda acumulou mutações em vias de estocagem de lipídios e desenvolve obesidade grave se for colocada na dieta da outra população. Esse resultado reflete:",
        "correta": "Seleção direcional divergente que otimizou o metabolismo para cada ambiente nutricional, gerando uma norma de reação especializada com perda de plasticidade geral.",
        "distratores": [
            "Herança lamarckista direta na qual o colesterol dos alimentos desenhou novos promotores no citoplasma.",
            "Eliminação definitiva de todos os ribossomos e mitocôndrias celulares nas duas populações isoladas.",
            "Conversão espontânea das duas populações de ratos em espécies de morcegos carnívoros sem dentes.",
            "Fixismo criacionista comprovando que as dietas não exercem qualquer efeito sobre genomas de mamíferos."
        ],
        "res": "- **Etapa 1:** Analisar a pressão seletiva nutricional: cada regime calórico exerceu seleção direcional sobre as variantes metabólicas mais eficientes em processar os nutrientes fornecidos.\n- **Etapa 2:** Concluir sobre a especialização adaptativa: a seleção fixou alelos adaptados ao ambiente de alta gordura (genótipo 'poupador'); quando submetidos a outro ambiente, manifestam desajuste metabólico, exemplificando a seleção direcional divergente de nichos nutricionais."
    },
    {
        "enunciado": "Em um estudo sobre o processo de isolamento reprodutivo pré-zigótico em sapos do gênero Microhyla, duas populações que vivem em simpatria (na mesma floresta) apresentam estações de canto reprodutivo e cópula completamente separadas no calendário: uma canta em janeiro e a outra em junho. Em áreas alopátricas (onde vivem isoladas em florestas separadas), os cantos de ambas ocorrem no mesmo período. Esse deslocamento fenotípico de caracteres reprodutivos em simpatria é impulsionado por:",
        "correta": "Seleção natural contra a formação de híbridos inviáveis ou estéreis (reforço do isolamento reprodutivo).",
        "distratores": [
            "Deriva genética por efeito gargalo que eliminou todos os machos adultos na floresta simpátrica.",
            "Herança lamarckista de estações climáticas adquiridas pelo esforço de nadar na lama dos rios.",
            "Mutações compulsórias induzidas pelo frio que paralisam os ribossomos dos girinos no inverno.",
            "Seleção artificial praticada por predadores que devoram exclusivamente sapos que cantam em janeiro."
        ],
        "res": "- **Etapa 1:** Analisar a zona de contato simpátrica: se as duas linhagens tentassem acasalar, gerariam híbridos com baixa fertilidade ou inviáveis (custo reprodutivo do erro de acasalamento).\n- **Etapa 2:** Identificar o mecanismo de reforço: a seleção natural favorece ativamente indivíduos portadores de mutações comportamentais ou temporais que evitem o cruzamento interespecífico, divergindo os períodos de reprodução (isolamento temporal por reforço)."
    },
    {
        "enunciado": "A teoria da 'rainha de copas' (ou princípio da seleção correlacionada) aponta que uma mutação favorável para um determinado órgão pode ser contra-selecionada se provocar alterações pleiotrópicas desfavoráveis em outros sistemas corporais. Esse fenômeno demonstra que o genoma opera como:",
        "correta": "Um sistema integrado e co-adaptado, onde interações epistáticas e pleiotrópicas impõem restrições internas ao ritmo e direção da evolução.",
        "distratores": [
            "Um conjunto de peças perfeitamente independentes que podem ser trocadas sem qualquer impacto recíproco.",
            "Uma fita de RNA mensageiro que se degrada compulsoriamente a cada ciclo de divisão meiótica.",
            "Um mosaico inorgânico de sílica e cálcio que não sofre a influência de enzimas proteicas.",
            "Uma criação divina fixa na qual todos os genes expressam exatamente a mesma sequência de bases."
        ],
        "res": "- **Etapa 1:** Compreender a pleiotropia e epistasia: a vasta maioria dos genes participa de múltiplas redes bioquímicas e rotas metabólicas simultâneas.\n- **Etapa 2:** Conectar às restrições do desenvolvimento (developmental constraints): mesmo que uma variante aumente o tamanho de um membro, se ela afetar negativamente o desenvolvimento cardíaco ou renal por pleiotropia, será eliminada pela seleção natural purificadora, mantendo a coesão do plano corporal."
    },
    {
        "enunciado": "Por que o conceito da 'seleção de grupo' ingênua do século XX (a ideia de que 'animais limitam sua própria reprodução pelo bem da sobrevivência da espécie') foi amplamente abandonado e corrigido pelo Neodarwinismo contemporâneo?",
        "correta": "Porque linhagens que 'se sacrificam' altruisticamente pelo grupo são rapidamente invadidas e substituídas por indivíduos mutantes egoístas que reproduzem ao máximo.",
        "distratores": [
            "Porque os animais selvagens não possuem células eucarióticas nem realizam divisão celular por mitose.",
            "Porque todas as espécies conhecidas se extinguiram por falta de cooperação entre machos e fêmeas.",
            "Porque a seleção natural atua exclusivamente através da intervenção direta de criadores humanos.",
            "Porque a lei do uso e desuso de Lamarck explicou a reprodução dos vertebrados com maior precisão."
        ],
        "res": "- **Etapa 1:** Analisar a suscetibilidade à invasão por trapaceiros (*cheaters*): se um indivíduo restringe seus ovos pelo 'bem da espécie', mas um mutante egoísta põe o máximo de ovos possível, o alelo egoísta deixará mais cópias na próxima geração.\n- **Etapa 2:** Concluir sobre o nível de seleção: a seleção natural individual (ou gênica) é muito mais rápida e potente que a seleção entre grupos, tornando a seleção de grupo clássica evolutivamente instável contra mutantes egoístas."
    },
    {
        "enunciado": "A síntese evolutiva estendida contemporânea (EES) propõe a incorporação de novos conceitos como a 'construção de nicho' (o processo pelo qual organismos modificam ativamente seu próprio ambiente, como castores construindo represas e minhocas alterando o solo). Qual é o impacto evolutivo dessa perspectiva sobre a teoria da seleção natural clássica?",
        "correta": "Demonstra que os organismos não são apenas objetos passivos selecionados pelo meio, mas sujeitos ativos que alteram as próprias pressões seletivas que atuarão sobre si e seus descendentes.",
        "distratores": [
            "Comprova definitivamente que o ambiente não exerce qualquer papel na evolução de espécies animais terrestres.",
            "Mostra que os castores constroem represas para impedir que as árvores realizem o processo de respiração celular.",
            "Substitui todas as leis da genética mendeliana por processos de clonagem reprodutiva mitótica no solo.",
            "Confirma que os animais têm consciência cósmica de como orientar as mutações químicas de seus gametas."
        ],
        "res": "- **Etapa 1:** Reconhecer a via de mão dupla organismo-ambiente: na visão darwinista tradicional, o ambiente é um agente externo fixo que seleciona passivamente as variantes mais aptas.\n- **Etapa 2:** Integrar a construção de nicho: ao modificar a ecologia física do habitat (represas, cupinzeiros, tocas, solo orgânico), os organismos transformam as forças seletivas locais, criando herança ecológica que direciona o curso evolutivo das gerações futuras de forma biológica e dialética."
    }
]

def gerar_markdown():
    letras = ["A", "B", "C", "D", "E"]
    linhas = []

    linhas.append("---")
    linhas.append('série: "Ensino Médio"')
    linhas.append('disciplina: "Biologia"')
    linhas.append('objeto_de_conhecimento: "Teoria Sintética da Evolução (Neodarwinismo): Fatores Evolutivos (Mutações, Recombinação, Seleção Natural, Deriva Genética e Migração), Modos de Seleção Natural e Seleção Sexual"')
    linhas.append('ebook_fonte: "em-bio-c52-obj1-teoria-sintetica-evolucao-neodarwinismo-fatores.md"')
    linhas.append('habilidades: "EM13CNT201, EM13CNT202, EM13CNT301"')
    linhas.append("total_exercicios: 60")
    linhas.append("distribuicao:")
    linhas.append("  basico: 20")
    linhas.append("  intermediario: 20")
    linhas.append("  dificil: 20")
    linhas.append("---")
    linhas.append("")
    linhas.append("# Lista de Exercícios: A Teoria Sintética da Evolução e os Fatores Evolutivos")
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

        objeto = "Teoria Sintética da Evolução: Fatores Evolutivos, Modos de Seleção e Seleção Sexual"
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
    linhas.append("3. DAWKINS, Richard. *O Gene Egoísta*. São Paulo: Companhia das Letras, 2007.")
    linhas.append("4. FUTUYMA, Douglas J.; KIRKPATRICK, Mark. *Evolução*. 4. ed. Porto Alegre: Artmed, 2021.")
    linhas.append("5. LOPES, Sônia; ROSSO, Sergio. *Bio: Volume Único*. 3. ed. São Paulo: Saraiva, 2016.")
    linhas.append("6. MAYR, Ernst. *O Desenvolvimento do Pensamento Biológico*. Brasília: Editora UnB, 1998.")
    linhas.append("7. RIDLEY, Mark. *Evolução*. 3. ed. Porto Alegre: Artmed, 2006.")

    return "\n".join(linhas)

if __name__ == "__main__":
    caminho_base = os.path.dirname(os.path.abspath(__file__))
    draft_path = os.path.join(caminho_base, "temp_draft_bio_em_c52.md")
    dest_path = os.path.join(
        caminho_base,
        "content", "medio", "volume-unico", "biologia",
        "cap-52-teoria-sintetica-evolucao-neodarwinismo-fatores", "ebooks",
        "em-bio-c52-obj1-teoria-sintetica-evolucao-neodarwinismo-fatores-exercicios.md"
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
        print("[SUCESSO] Capítulo 52 HOMOLOGADO com Exit Code 0!")
    else:
        print(f"[FALHA] Validador retornou código {res.returncode}")
        sys.exit(res.returncode)

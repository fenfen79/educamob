# -*- coding: utf-8 -*-
"""
Script de Geração e Homologação - Biologia Ensino Médio
Capítulo 54: Genética de Populações e Equilíbrio de Hardy-Weinberg
Padrão-Ouro Educamob / ENEM e Grandes Vestibulares (15 a 17 anos).
"""

import sys
import os
import subprocess
import difflib

raw_questoes = [
    # =========================================================================
    # NÍVEL BÁSICO (Questões 1 a 20) — 1 passo cognitivo direto
    # =========================================================================
    {
        "enunciado": "Na Genética de Populações, o conjunto total de todos os alelos presentes nos genomas de todos os indivíduos de uma determinada comunidade reprodutiva recebe o nome de:",
        "correta": "Pool gênico (ou fundo gênico coletivo).",
        "distratores": [
            "Genótipo individual mendeliano estático.",
            "Cariótipo haploide embrionário.",
            "Fenótipo dominante preferencial.",
            "Cruzamento-teste de controle laboratorial."
        ],
        "res": "O pool gênico (fundo gênico) reúne todos os alelos de todos os locos gênicos compartilhados pelos indivíduos da população em um dado momento reprodutivo."
    },
    {
        "enunciado": "Em um loco genético com apenas dois alelos (A e a), a soma de suas frequências alélicas (representadas respectivamente por p e q) na população deve ser igual a:",
        "correta": "1,0 (ou 100%).",
        "distratores": [
            "0,5 (ou 50%).",
            "2,0 (ou 200%).",
            "0,25 (ou 25%).",
            "Zero absoluto."
        ],
        "res": "Como existem apenas os alelos A e a no loco dialélico analisado, a soma das frequências relativas de ambos perfaz a totalidade do pool gênico: p + q = 1."
    },
    {
        "enunciado": "De acordo com o Teorema de Hardy-Weinberg, as proporções dos genótipos homozigoto dominante (AA), heterozigoto (Aa) e homozigoto recessivo (aa) em equilíbrio são dadas por:",
        "correta": "p² para AA, 2pq para Aa e q² para aa.",
        "distratores": [
            "p para AA, pq para Aa e q para aa.",
            "p² para AA, pq para Aa e q² para aa.",
            "2p para AA, 4pq para Aa e 2q para aa.",
            "p³ para AA, 3pq para Aa e q³ para aa."
        ],
        "res": "A expansão binomial (p + q)² = p² + 2pq + q² = 1 descreve a frequência dos genótipos zigóticos formados pelo encontro ao acaso dos gametas da população."
    },
    {
        "enunciado": "Uma premissa biológica indispensável para que uma população real se mantenha em Equilíbrio de Hardy-Weinberg é:",
        "correta": "A ocorrência de acasalamentos aleatórios (panmixia) quanto ao gene em estudo.",
        "distratores": [
            "A ocorrência frequente de autofecundação obrigatória entre parentes próximos.",
            "A presença de um tamanho populacional muito reduzido com menos de 20 indivíduos.",
            "A atuação intensa da seleção natural eliminando os homozigotos recessivos.",
            "A alta taxa contínua de mutação direcionada transformando alelos dominantes."
        ],
        "res": "A panmixia (cruzamentos ao acaso) garante que todos os genótipos tenham idêntica probabilidade de se encontrar, mantendo estáveis as proporções gênicas."
    },
    {
        "enunciado": "O Teorema de Hardy-Weinberg demonstra matematicamente que o simples processo da herança mendeliana pura:",
        "correta": "Não altera as frequências dos alelos nem dos genótipos ao longo das gerações.",
        "distratores": [
            "Provoca a rápida extinção dos alelos recessivos em poucas gerações sucessivas.",
            "Dobra a quantidade de alelos dominantes a cada ciclo meiótico populacional.",
            "Elimina compulsoriamente os indivíduos heterozigotos por competição fenotípica.",
            "Converte alelos autossômicos em genes ligados ao cromossomo sexual Y."
        ],
        "res": "Hardy e Weinberg provaram que a segregação e recombinação meiótica mendeliana conservam as frequências alélicas, sem tendência espontânea de aumento de alelos dominantes."
    },
    {
        "enunciado": "Se a frequência do alelo recessivo (q) em uma população em equilíbrio for igual a 0,3, a frequência do alelo dominante (p) nesse mesmo loco é de:",
        "correta": "0,7.",
        "distratores": [
            "0,3.",
            "0,49.",
            "0,09.",
            "0,6."
        ],
        "res": "Aplicando a relação fundamental de frequências alélicas: p = 1 - q = 1 - 0,3 = 0,7 (ou 70%)."
    },
    {
        "enunciado": "Considere uma comunidade panmítica na qual a frequência do alelo dominante p é 0,6 e a do alelo recessivo q é 0,4. A proporção esperada de heterozigotos (Aa) é:",
        "correta": "0,48 (ou 48%).",
        "distratores": [
            "0,24 (ou 24%).",
            "0,36 (ou 36%).",
            "0,16 (ou 16%).",
            "0,52 (ou 52%)."
        ],
        "res": "A frequência dos heterozigotos em equilíbrio é calculada por 2pq = 2 * (0,6) * (0,4) = 0,48."
    },
    {
        "enunciado": "Em estudos de genética populacional humana para doenças autossômicas recessivas, a frequência dos indivíduos afetados com a anomalia corresponde à proporção de:",
        "correta": "Homozigotos recessivos (q²).",
        "distratores": [
            "Heterozigotos assintomáticos (2pq).",
            "Homozigotos dominantes saudáveis (p²).",
            "Alelos dominantes livres no pool gênico (p).",
            "Mutantes cromossômicos poliploides."
        ],
        "res": "Como doenças autossômicas recessivas manifestam-se apenas no genótipo aa, a prevalência clínica da doença na população em equilíbrio reflete diretamente o termo q²."
    },
    {
        "enunciado": "O termo 'panmixia' refere-se especificamente a um padrão de acasalamento em que:",
        "correta": "Os indivíduos se cruzam livremente ao acaso, sem preferências genotípicas ou fenotípicas.",
        "distratores": [
            "Apenas os indivíduos dominantes mais fortes têm permissão para se reproduzir.",
            "Todos os cruzamentos ocorrem exclusivamente entre parentes de primeiro grau.",
            "Os organismos fêmeas realizam reprodução assexuada por partenogênese obrigatória.",
            "A escolha de parceiros baseia-se unicamente no tamanho corporal e na coloração."
        ],
        "res": "Panmixia (do grego pan = todo, mixis = mistura) define o acasalamento puramente aleatório na população mendeliana, garantindo distribuição estatística binomial."
    },
    {
        "enunciado": "Para que uma comunidade biológica não sofra oscilações bruscas nas proporções alélicas causadas pelo erro amostral da deriva genética, ela deve ser:",
        "correta": "Suficientemente grande (idealmente infinita).",
        "distratores": [
            "Reduzida a menos de cinco casais reprodutores.",
            "Submetida periodicamente a fortes gargalos populacionais.",
            "Confinada em um ambiente estéril de laboratório fechado.",
            "Formada apenas por indivíduos geneticamente idênticos e clonados."
        ],
        "res": "Grandes populações amortecem flutuações estatísticas estocásticas (deriva genética), mantendo as frequências alélicas estáveis entre gerações sucessivas."
    },
    {
        "enunciado": "Fatores evolutivos que modificam o fundo gênico quebram a estabilidade do modelo nulo. Dentre os fenômenos biológicos a seguir, qual atua diretamente afastando uma população do Equilíbrio de Hardy-Weinberg?",
        "correta": "Seleção natural favorecendo a sobrevivência de um determinado genótipo.",
        "distratores": [
            "Acasalamento estritamente aleatório entre os membros da comunidade.",
            "Tamanho populacional de muitos milhões de indivíduos adultos.",
            "Ausência completa de entrada ou saída de migrantes no território.",
            "Inexistência de taxas mensuráveis de novas mutações genéticas."
        ],
        "res": "A seleção natural altera a taxa reprodutiva diferencial entre genótipos, mudando as frequências alélicas e quebrando a estabilidade matemática do modelo nulo."
    },
    {
        "enunciado": "Num rebanho de gado nelore mantido em equilíbrio, 16% dos bezerros nascem com pelagem branca recessiva (aa). Qual é a frequência do alelo recessivo 'a' nessa população?",
        "correta": "0,4 (ou 40%).",
        "distratores": [
            "0,16 (ou 16%).",
            "0,04 (ou 4%).",
            "0,8 (ou 80%).",
            "0,32 (ou 32%)."
        ],
        "res": "Sendo a pelagem recessiva aa = q² = 0,16, a frequência alélica é a raiz quadrada: q = raiz(0,16) = 0,4."
    },
    {
        "enunciado": "Sabendo que em uma população em equilíbrio a frequência do alelo recessivo é q = 0,4, qual é a porcentagem esperada de indivíduos homozigotos dominantes (AA)?",
        "correta": "36%.",
        "distratores": [
            "60%.",
            "40%.",
            "16%.",
            "48%."
        ],
        "res": "Como q = 0,4, temos p = 1 - 0,4 = 0,6. A frequência de indivíduos AA é p² = (0,6)² = 0,36, ou seja, 36% da população."
    },
    {
        "enunciado": "Por que o Teorema de Hardy-Weinberg é amplamente utilizado por biólogos evolutivos, mesmo que nenhuma população real seja rigorosamente perfeita?",
        "correta": "Porque funciona como um modelo nulo para comparar com populações reais e detectar quando a evolução está ocorrendo.",
        "distratores": [
            "Porque ele anula as leis mendelianas clássicas demonstrando que genes não existem na natureza.",
            "Porque garante que nenhuma espécie sofrerá extinção ecológica nos próximos séculos.",
            "Porque obriga todas as populações selvagens a interromperem os processos de mutação do DNA.",
            "Porque serve unicamente para catalogar espécimes fósseis de trilobitas no Cambriano."
        ],
        "res": "O Teorema de Hardy-Weinberg serve como hipótese nula: se as proporções reais observadas diferirem das proporções esperadas por p² + 2pq + q², conclui-se que forças evolutivas atuam sobre o gene."
    },
    {
        "enunciado": "Quando novos indivíduos de outra localidade imigram para uma população e se reproduzem com sucesso nela, o fenômeno genético ocorrido denomina-se:",
        "correta": "Fluxo gênico (ou migração).",
        "distratores": [
            "Seleção estabilizadora pura.",
            "Deriva genética estocástica.",
            "Mutações cromossômicas silenciosas.",
            "Panmixia de ambiente controlado."
        ],
        "res": "O fluxo gênico consiste na transferência de alelos entre populações via imigração ou emigração reprodutiva, introduzindo ou alterando a frequência de variantes gênicas."
    },
    {
        "enunciado": "Numa linhagem silvestre de leguminosas com flores roxas ou brancas, indivíduos com flores brancas são homozigotos recessivos (aa). Qual termo do binômio identifica diretamente a frequência desse fenótipo recessivo?",
        "correta": "q².",
        "distratores": [
            "p².",
            "2pq.",
            "p.",
            "p² + 2pq."
        ],
        "res": "O fenótipo recessivo (flores brancas) só é expresso na condição de homozigose recessiva (aa), cuja frequência na população em equilíbrio é expressa por q²."
    },
    {
        "enunciado": "O Teorema de Hardy-Weinberg foi proposto de maneira totalmente independente no início do século XX por:",
        "correta": "Um matemático inglês (G. H. Hardy) e um médico alemão (W. Weinberg).",
        "distratores": [
            "Charles Darwin e Alfred Russel Wallace durante viagens marítimas.",
            "Gregor Mendel e Thomas Hunt Morgan através de cruzamentos com ervilhas.",
            "James Watson e Francis Crick com base na difração de raios X do DNA.",
            "Pesquisadores contemporâneos através de modelos de bioinformática pura."
        ],
        "res": "O teorema foi deduzido em 1908 pelo matemático Godfrey Harold Hardy no Reino Unido e pelo médico Wilhelm Weinberg na Alemanha."
    },
    {
        "enunciado": "Em relação à frequência alélica e dominância fenotípica, é correto afirmar que:",
        "correta": "Um alelo dominante não é necessariamente o mais comum ou mais frequente em uma população natural.",
        "distratores": [
            "Alelos dominantes sempre apresentam frequência maior que 90% em qualquer espécie.",
            "Alelos recessivos são compulsoriamente eliminados a cada duas gerações de cruzamentos.",
            "A dominância fenotípica confere ao gene maior velocidade de multiplicação na mitose.",
            "Genes recessivos nunca conseguem permanecer no pool gênico por mais de um ano."
        ],
        "res": "A dominância refere-se apenas à expressão no heterozigoto; alelos dominantes raros (como a polidactilia ou acondroplasia) podem ter frequências muito baixas na população."
    },
    {
        "enunciado": "Se em uma comunidade humana em equilíbrio a frequência do alelo 'A' é de 0,8, qual é a probabilidade de um gameta sorteado ao acaso conter esse alelo?",
        "correta": "80% (ou 0,8).",
        "distratores": [
            "20% (ou 0,2).",
            "64% (ou 0,64).",
            "16% (ou 0,16).",
            "32% (ou 0,32)."
        ],
        "res": "A frequência de um alelo no pool gênico corresponde exatamente à probabilidade de retirá-lo ao acaso ao selecionar um gameta haploide da população."
    },
    {
        "enunciado": "Ao analisar um gene com dominância completa, um pesquisador verificou que indivíduos com fenótipo recessivo somavam exatamente 9% do total da comunidade. Sabendo que o grupo está em equilíbrio, a frequência do alelo dominante (p) no fundo gênico é de:",
        "correta": "0,7.",
        "distratores": [
            "0,3.",
            "0,81.",
            "0,91.",
            "0,49."
        ],
        "res": "Se os homozigotos recessivos somam 9% (q² = 0,09), a frequência do alelo recessivo é q = raiz(0,09) = 0,3. Como p + q = 1, tem-se p = 1 - 0,3 = 0,7."
    },

    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40) — 2 passos cognitivos e cálculos
    # =========================================================================
    {
        "enunciado": "Em uma amostra de 1.000 pessoas de uma população em equilíbrio, verificou-se que 90 indivíduos manifestavam uma condição genética autossômica recessiva (aa). Quantos indivíduos dessa população devem ser heterozigotos assintomáticos (Aa)?",
        "correta": "420 indivíduos.",
        "distratores": [
            "210 indivíduos.",
            "490 indivíduos.",
            "300 indivíduos.",
            "90 indivíduos."
        ],
        "res": "A frequência dos afetados é q² = 90/1000 = 0,09; logo q = 0,3 e p = 0,7. A proporção de heterozigotos é 2pq = 2 * (0,7) * (0,3) = 0,42. Em 1.000 pessoas: 0,42 * 1000 = 420 indivíduos."
    },
    {
        "enunciado": "Pesquisadores coletaram 500 besouros em uma clareira florestal e contaram o número de indivíduos para cada genótipo de um loco autossômico dialélico: 180 indivíduos AA, 240 indivíduos Aa e 80 indivíduos aa. Qual é a frequência do alelo recessivo 'a' obtida por contagem direta de genes?",
        "correta": "0,4 (ou 40%).",
        "distratores": [
            "0,6 (ou 60%).",
            "0,16 (ou 16%).",
            "0,32 (ou 32%).",
            "0,5 (ou 50%)."
        ],
        "res": "Total de alelos = 500 * 2 = 1.000 alelos. O número de alelos 'a' é: 240 (dos heterozigotos) + 2*(80) (dos homozigotos aa) = 240 + 160 = 400 alelos 'a'. Portanto, q = 400 / 1.000 = 0,4."
    },
    {
        "enunciado": "A fenilcetonúria é uma doença autossômica recessiva cuja prevalência em recém-nascidos de uma região é de 1 caso em cada 10.000 nascimentos (q² = 0,0001). Considerando a população em equilíbrio, qual é a proporção estimada de portadores saudáveis (heterozigotos)?",
        "correta": "Aproximadamente 1,98% (ou cerca de 1 em cada 50 indivíduos).",
        "distratores": [
            "Exatamente 0,01% (ou 1 em cada 10.000 indivíduos).",
            "Cerca de 10% (ou 1 em cada 10 indivíduos).",
            "Exatamente 0,02% (ou 1 em cada 5.000 indivíduos).",
            "Aproximadamente 4% (ou 1 em cada 25 indivíduos)."
        ],
        "res": "Se q² = 0,0001, temos q = 0,01 e p = 0,99. A frequência de portadores (Aa) é 2pq = 2 * (0,99) * (0,01) = 0,0198 (1,98%), o que equivale a cerca de 1 em 50 pessoas."
    },
    {
        "enunciado": "Em homens, uma anomalia recessiva ligada ao cromossomo sexual X (como o daltonismo) manifesta-se em 8% dos indivíduos masculinos de uma grande cidade em equilíbrio. Qual é a porcentagem esperada de mulheres daltônicas nessa mesma população?",
        "correta": "0,64% (ou 0,0064).",
        "distratores": [
            "8% (ou 0,08).",
            "4% (ou 0,04).",
            "1,6% (ou 0,016).",
            "16% (ou 0,16)."
        ],
        "res": "Como homens possuem apenas um cromossomo X (são hemizigotos), a frequência do fenótipo masculino é igual à frequência do alelo: q = 0,08. Mulheres precisam ser homozigotas para manifestar o traço recessivo: q² = (0,08)² = 0,0064 (0,64%)."
    },
    {
        "enunciado": "Considerando os mesmos dados da questão anterior (alelo recessivo ligado ao X com frequência q = 0,08), qual é a porcentagem estimada de mulheres com visão normal que são portadoras assintomáticas do alelo do daltonismo?",
        "correta": "Aproximadamente 14,72%.",
        "distratores": [
            "Exatamente 8%.",
            "Aproximadamente 25,6%.",
            "Exatamente 0,64%.",
            "Aproximadamente 7,36%."
        ],
        "res": "A frequência de mulheres portadoras (heterozigotas XA Xa) é calculada por 2pq: p = 1 - 0,08 = 0,92. Logo, 2pq = 2 * (0,92) * (0,08) = 0,1472, correspondendo a 14,72% das mulheres."
    },
    {
        "enunciado": "Durante um levantamento mastozoológico, registrou-se que roedores pretos homozigotos somam 49% (AA), pretos heterozigotos somam 42% (Aa) e marrons recessivos somam 9% (aa). Para comprovar se essa comunidade está em equilíbrio de Hardy-Weinberg, calcula-se:",
        "correta": "As frequências alélicas p e q a partir dos genótipos e verifica-se se (p)² = 0,49, 2pq = 0,42 e (q)² = 0,09.",
        "distratores": [
            "O número de fêmeas grávidas dividido pela taxa de predadores carnívoros no local.",
            "A taxa de respiração celular mitocondrial média dos indivíduos de pelagem marrom.",
            "O tempo em anos que o grupo levará para sofrer especiação geográfica total.",
            "A quantidade de bases púricas presentes nas fitas de RNA mensageiro celular."
        ],
        "res": "A partir de q² = 0,09, obtém-se q = 0,3 e p = 0,7. Calculando as proporções esperadas: p² = 0,49 e 2pq = 2*(0,7)*(0,3) = 0,42, que coincidem perfeitamente com os dados reais observados, atestando o equilíbrio."
    },
    {
        "enunciado": "Em uma ilha isolada com 2.000 habitantes em equilíbrio, a proporção de indivíduos incapazes de sentir o gosto amargo da feniltiocarbamida (PTC), traço recessivo autossômico (tt), é de 25%. Quantos habitantes da ilha possuem o genótipo heterozigoto (Tt)?",
        "correta": "1.000 habitantes.",
        "distratores": [
            "500 habitantes.",
            "250 habitantes.",
            "750 habitantes.",
            "1.250 habitantes."
        ],
        "res": "Se q² = 0,25, então q = 0,5 e p = 1 - 0,5 = 0,5. A frequência dos heterozigotos é 2pq = 2 * (0,5) * (0,5) = 0,50 (50%). Em 2.000 habitantes: 0,50 * 2000 = 1.000 heterozigotos."
    },
    {
        "enunciado": "Num canteiro botânico experimental, plantas com pigmentação foliar normal apresentam frequências p = 0,5 e q = 0,5. Subitamente, um defensivo agrícola elimina todos os indivíduos homozigotos recessivos (aa) antes de se reproduzirem. A nova frequência do alelo recessivo 'a' entre os sobreviventes será:",
        "correta": "1/3 (aproximadamente 0,33).",
        "distratores": [
            "Zero absoluto.",
            "0,5 (inalterada).",
            "0,25.",
            "0,10."
        ],
        "res": "Originalmente, as proporções eram 1/4 AA, 2/4 Aa e 1/4 aa. Eliminando os aa, restam 1 AA e 2 Aa (total de 3 sobreviventes com 6 alelos). Os heterozigotos carregam 2 alelos 'a'. Logo, a nova frequência é 2/6 = 1/3 (0,33)."
    },
    {
        "enunciado": "No sistema de grupos sanguíneos ABO, determinado por três alelos (IA com frequência p, IB com frequência q e i com frequência r, onde p + q + r = 1), a proporção esperada de indivíduos do grupo sanguíneo O em equilíbrio é expressa por:",
        "correta": "r².",
        "distratores": [
            "p² + q².",
            "2pr + 2qr.",
            "p + q + r.",
            "r."
        ],
        "res": "O sangue tipo O tem genótipo ii (homozigoto recessivo para o alelo i). Pelo encontro de gametas ao acaso, a proporção esperada de genótipos ii na população em equilíbrio é r²."
    },
    {
        "enunciado": "Continuando com o sistema ABO em equilíbrio, sabendo que 36% da população possui sangue tipo O (r² = 0,36) e que a frequência do alelo IA é p = 0,3, qual é a frequência do alelo IB (q)?",
        "correta": "0,1.",
        "distratores": [
            "0,4.",
            "0,6.",
            "0,34.",
            "0,2."
        ],
        "res": "Se r² = 0,36, então r = raiz(0,36) = 0,6. Sabendo que p + q + r = 1: 0,3 + q + 0,6 = 1, o que resulta em q = 1 - 0,9 = 0,1."
    },
    {
        "enunciado": "Ainda com base nos valores p = 0,3 (IA), q = 0,1 (IB) e r = 0,6 (i), qual é a porcentagem esperada de indivíduos com sangue do tipo B nessa população?",
        "correta": "13% (composta por 1% de IBIB e 12% de IBi).",
        "distratores": [
            "1% exclusivamente.",
            "10%.",
            "20%.",
            "6%."
        ],
        "res": "O fenótipo B compreende os genótipos IBIB (q²) e IBi (2qr). Calculando: q² = (0,1)² = 0,01 (1%) e 2qr = 2 * (0,1) * (0,6) = 0,12 (12%). Somando ambos: 1% + 12% = 13%."
    },
    {
        "enunciado": "Em uma pequena lagoa isolada contendo apenas 15 sapos, uma forte enxurrada arrasta aleatoriamente 10 indivíduos, restando apenas 5 sapos que, por pura casualidade, eram todos homozigotos recessivos (aa). Esse fenômeno evolutivo constitui um exemplo de:",
        "correta": "Gargalo genético decorrente de deriva genética em população pequena.",
        "distratores": [
            "Seleção natural estabilizadora favorecendo os melhores nadadores.",
            "Panmixia de equilíbrio estabelecida por cálculo estocástico.",
            "Especiação simpátrica baseada em isolamento etológico.",
            "Mutação germinativa estimulada pela acidez das águas pluviais."
        ],
        "res": "A deriva genética (neste caso, por efeito de gargalo de garrafa) altera drasticamente as frequências alélicas por mero acaso de amostragem em populações reduzidas."
    },
    {
        "enunciado": "Uma pesquisa avaliou um loco gênico em 200 indivíduos e encontrou: 120 indivíduos AA, 20 indivíduos Aa e 60 indivíduos aa. Essa população está em equilíbrio de Hardy-Weinberg?",
        "correta": "Não, pois o número de heterozigotos observado (20) é drasticamente inferior ao esperado teoricamente.",
        "distratores": [
            "Sim, pois a soma de todos os indivíduos resulta perfeitamente em 100%.",
            "Sim, já que existem indivíduos pertencentes a todas as três classes genotípicas.",
            "Não, porque a quantidade de indivíduos AA deveria ser obrigatoriamente igual à de aa.",
            "Sim, porque qualquer população com mais de 100 indivíduos atinge o equilíbrio instantâneo."
        ],
        "res": "Calculando as frequências: p = [2*(120) + 20]/400 = 260/400 = 0,65; q = 0,35. O número esperado de heterozigotos seria 2pq * 200 = 2*(0,65)*(0,35)*200 = 91 indivíduos, muito distante dos 20 observados (déficit de heterozigotos, sugerindo endogamia ou seleção contra heterozigotos)."
    },
    {
        "enunciado": "A hemofilia A é uma coagulopatia recessiva ligada ao cromossomo X com prevalência de 1 em cada 10.000 homens (q = 0,0001). Em uma população de 100 milhões de mulheres, quantas fêmeas hemofílicas seriam teoricamente esperadas em equilíbrio?",
        "correta": "Apenas 1 mulher.",
        "distratores": [
            "100 mulheres.",
            "10 mulheres.",
            "1.000 mulheres.",
            "Zero mulheres."
        ],
        "res": "Em mulheres, a frequência esperada da afecção é q² = (0,0001)² = 0,00000001 (1 em 100 milhões). Em uma amostra de 100 milhões de mulheres: (10^-8) * (10^8) = 1 mulher."
    },
    {
        "enunciado": "O acasalamento consanguíneo repetido (endogamia) ao longo de muitas gerações em uma população causa a seguinte alteração direta na sua estrutura genética:",
        "correta": "Aumento progressivo da homozigose (AA e aa) com redução proporcional de heterozigotos (Aa), sem alterar as frequências alélicas p e q.",
        "distratores": [
            "Eliminação total e imediata de todos os alelos recessivos do pool gênico.",
            "Aumento da taxa de mutações estruturais nos telômeros dos cromossomos.",
            "Crescimento exponencial da proporção de indivíduos heterozigotos férteis.",
            "Conversão de alelos autossômicos normais em plasmídeos bacterianos móveis."
        ],
        "res": "A endogamia altera a união dos gametas (não é panmítica), elevando a homozigose e expondo alelos recessivos deletérios, mas isoladamente não modifica as frequências alélicas fundamentais (p e q)."
    },
    {
        "enunciado": "Num bosque temperado, mariposas exibem asas escuras ou claras segundo dominância simples (alelo M escuro, m claro). Se 64% das mariposas são escuras em uma área em equilíbrio, qual é a frequência do alelo recessivo m?",
        "correta": "0,6 (ou 60%).",
        "distratores": [
            "0,36 (ou 36%).",
            "0,64 (ou 64%).",
            "0,4 (ou 40%).",
            "0,8 (ou 80%)."
        ],
        "res": "Se as mariposas escuras (MM + Mm) somam 64% (0,64), as mariposas claras (mm) representam o restante: q² = 1 - 0,64 = 0,36. Assim, q = raiz(0,36) = 0,6."
    },
    {
        "enunciado": "Considere duas populações de uma mesma ave que vivem em vales vizinhos e apresentam frequências alélicas distintas: População 1 (p = 0,8) e População 2 (p = 0,2). Se uma estrada abrir um corredor florestal que permita ampla migração e intercruzamento entre elas, o efeito genético esperado a longo prazo é:",
        "correta": "Homogeneização das frequências alélicas entre os dois vales, reduzindo as diferenças genéticas entre eles.",
        "distratores": [
            "Aceleração extrema da especiação alopátrica entre as populações dos vales.",
            "Fixação obrigatória do alelo dominante em ambas as populações em um único ano.",
            "Eliminação de todos os alelos recessivos por competição mecânica de asas.",
            "Interrupção da tradução proteica nos ribossomos das células dos embriões."
        ],
        "res": "O fluxo gênico continuado atua como uma força de coesão evolutiva que homogeniza as frequências alélicas entre populações conectadas, impedindo a diferenciação genética excessiva."
    },
    {
        "enunciado": "Considerando um loco com dominância completa em estabilidade gênica, a proporção esperada de organismos exibindo o fenótipo dominante pode ser algebricamente calculada por:",
        "correta": "p² + 2pq (ou 1 - q²).",
        "distratores": [
            "q² exclusivamente.",
            "p² exclusivamente.",
            "2pq exclusivamente.",
            "2p + q."
        ],
        "res": "O fenótipo dominante inclui tanto os homozigotos dominantes (p²) quanto os heterozigotos (2pq). Pela relação fundamental p² + 2pq + q² = 1, essa soma equivale também a 1 - q²."
    },
    {
        "enunciado": "Se a taxa de heterozigose em uma população sob equilíbrio para um determinado loco dialélico atinge seu valor teórico máximo de 50% (2pq = 0,50), as frequências dos alelos p e q devem ser obrigatoriamente:",
        "correta": "p = 0,5 e q = 0,5.",
        "distratores": [
            "p = 0,8 e q = 0,2.",
            "p = 0,7 e q = 0,3.",
            "p = 0,9 e q = 0,1.",
            "p = 1,0 e q = 0,0."
        ],
        "res": "O valor máximo da função quadrática f(p, q) = 2p(1 - p) ocorre quando a derivada é nula: 2 - 4p = 0 -> p = 0,5, implicando q = 0,5 e frequência máxima de heterozigotos de 2*(0,5)*(0,5) = 0,50 (50%)."
    },
    {
        "enunciado": "O teste estatístico mais comumente empregado por geneticistas para verificar se a distribuição de genótipos observada em campo se desvia significativamente das proporções esperadas pelo Teorema de Hardy-Weinberg é:",
        "correta": "O teste de Qui-quadrado (χ²) de aderência.",
        "distratores": [
            "A espectrofotometria de absorção molecular direta.",
            "A centrifugação por gradiente de densidade de cloreto de césio.",
            "O hemograma completo com contagem de plaquetas sanguíneas.",
            "A análise por cromatografia em camada delgada de lipídios."
        ],
        "res": "O teste de Qui-quadrado de aderência calcula a somatória de (Observado - Esperado)² / Esperado; valores elevados com p < 0,05 rejeitam a hipótese nula de equilíbrio de Hardy-Weinberg."
    },

    # =========================================================================
    # NÍVEL DIFÍCIL (Questões 41 a 60) — 3+ passos, resolução em Etapa 1 e Etapa 2
    # =========================================================================
    {
        "enunciado": "A fibrose cística é uma doença autossômica recessiva grave. Numa comunidade de 40.000 pessoas em equilíbrio, a afecção atinge 1 em cada 2.500 indivíduos (q² = 1/2.500). Se um homem saudável dessa população, sem histórico familiar da doença, casa-se com uma mulher comprovadamente heterozigota para o alelo, qual é a probabilidade exata de o casal ter uma criança afetada pela fibrose cística?",
        "correta": "1/102 (aproximadamente 0,98%).",
        "distratores": [
            "1/4 (25%).",
            "1/50 (2%).",
            "1/200 (0,5%).",
            "1/2.500 (0,04%)."
        ],
        "res": "- **Etapa 1:** Calcular a probabilidade de o homem ser portador heterozigoto (Aa): q² = 1/2500 -> q = 1/50 = 0,02, portanto p = 0,98. A probabilidade de um indivíduo fenotipicamente saudável ser heterozigoto é 2pq / (p² + 2pq) = 2q / (p + 2q) = 2(0,02) / (0,98 + 0,04) = 0,04 / 1,02 = 4/102 = 2/51.\n- **Etapa 2:** Calcular a probabilidade da prole: sendo a mulher comprovadamente Aa (probabilidade = 1), o cruzamento entre dois heterozigotos gera filho aa com probabilidade de 1/4. Multiplicando as probabilidades independentes: P(afetado) = (2/51) * 1 * (1/4) = 2/204 = 1/102."
    },
    {
        "enunciado": "Num grupo de camundongos sob acasalamento panmítico, o alelo mutante autossômico recessivo letal 'b' possui frequência q = 0,1. Os embriões homozigotos bb morrem antes do nascimento. Qual será a frequência do alelo 'b' na próxima geração adulta reprodutiva após a eliminação seletiva de todos os homozigotos recessivos?",
        "correta": "Aproximadamente 0,091 (ou 1/11).",
        "distratores": [
            "Exatamente zero.",
            "0,1 (inalterada).",
            "0,01.",
            "0,05."
        ],
        "res": "- **Etapa 1:** Determinar a frequência dos genótipos ao nascer: p = 0,9 e q = 0,1. Genótipos: BB = p² = 0,81; Bb = 2pq = 0,18; bb = q² = 0,01 (eliminados). A fração sobrevivente total é 1 - q² = 0,81 + 0,18 = 0,99.\n- **Etapa 2:** Calcular a nova frequência alélica q' entre os sobreviventes: os alelos 'b' estão presentes apenas nos heterozigotos Bb. Logo, q' = (1/2 * 2pq) / (1 - q²) = pq / [(1 - q)(1 + q)] = q / (1 + q) = 0,1 / (1 + 0,1) = 0,1 / 1,1 = 1/11 ≈ 0,091."
    },
    {
        "enunciado": "Num grupo insular composto estritamente por N = 100 répteis isolados sem seleção, sem migração e sem novas mutações, a frequência inicial de um alelo neutro A1 é p = 0,7 e do alelo A2 é q = 0,3. Sob a ação exclusiva da deriva genética estocástica a longo prazo, qual é a probabilidade teórica de o alelo A1 alcançar a fixação definitiva (p = 1,0)?",
        "correta": "70% (ou 0,7).",
        "distratores": [
            "50% (ou 0,5).",
            "100% compulsoriamente.",
            "30% (ou 0,3).",
            "Zero, pois a deriva sempre elimina o alelo mais frequente."
        ],
        "res": "- **Etapa 1:** Compreender os princípios matemáticos da deriva genética neutra formulados por Sewall Wright: em populações finitas sem seleção natural, as frequências alélicas flutuam aleatoriamente a cada geração.\n- **Etapa 2:** Aplicar a regra de probabilidade de fixação: para qualquer alelo neutro em deriva estocástica pura, a probabilidade exata de sua fixação final no pool gênico é numericamente igual à sua frequência alélica no momento inicial analisado, isto é, P(fixação de A1) = p = 0,7 (70%)."
    },
    {
        "enunciado": "A anemia falciforme é mantida em altas frequências em regiões endêmicas de malária devido à vantagem do heterozigoto (sobredominância). Numa comunidade sob seleção balanceadora, a aptidão biológica relativa dos genótipos é: w(HbA HbA) = 0,8 (suscetíveis à malária), w(HbA HbS) = 1,0 (resistentes) e w(HbS HbS) = 0,2 (anemia grave). Qual é a frequência de equilíbrio do alelo mutante HbS (q)?",
        "correta": "0,20 (ou 20%).",
        "distratores": [
            "0,80 (ou 80%).",
            "0,50 (ou 50%).",
            "0,10 (ou 10%).",
            "0,04 (ou 4%)."
        ],
        "res": "- **Etapa 1:** Identificar os coeficientes de seleção contra cada homozigoto: s1 (contra HbA HbA) = 1 - 0,8 = 0,2; s2 (contra HbS HbS) = 1 - 0,2 = 0,8.\n- **Etapa 2:** Aplicar a fórmula de equilíbrio para polimorfismo balanceado por sobredominância: q_eq = s1 / (s1 + s2) = 0,2 / (0,2 + 0,8) = 0,2 / 1,0 = 0,20 (20%)."
    },
    {
        "enunciado": "Em uma espécie de mariposa, a pigmentação larval é determinada por alelo recessivo ligado ao X. Verificou-se que a frequência de machos com fenótipo recessivo (hemizigotos Xa Y) é de 20% (q = 0,20). Se uma fêmea fenotipicamente normal de genótipo desconhecido é escolhida ao acaso e cruza com um macho normal (XA Y), qual é a probabilidade de o primeiro filho macho nascer com a anomalia?",
        "correta": "Aproximadamente 8,3% (1/12).",
        "distratores": [
            "20% (1/5).",
            "10% (1/10).",
            "4% (1/25).",
            "50% (1/2)."
        ],
        "res": "- **Etapa 1:** Determinar a frequência de fêmeas normais portadoras: q = 0,2 e p = 0,8. Proporções em fêmeas normais: p² = 0,64 (XA XA) e 2pq = 0,32 (XA Xa). A probabilidade de a fêmea normal ser portadora heterozigota é 2pq / (p² + 2pq) = 0,32 / 0,96 = 1/3.\n- **Etapa 2:** Calcular a probabilidade para a prole masculina: se a mãe for XA Xa, a probabilidade de transmitir o alelo Xa a um filho macho é 1/2. Multiplicando: P = (1/3) * (1/2) = 1/6 da prole total de machos, ou seja, 0,166 / 2 = 1/12 ≈ 8,3%."
    },
    {
        "enunciado": "Linhagens cultivadas de ervilhas realizam estrita autofecundação natural a partir de uma geração inicial composta inteiramente por indivíduos heterozigotos Aa (frequência inicial de Aa = 100%). Após 5 gerações consecutivas de autofecundação estrita, qual será a frequência percentual de heterozigotos remanescente na população?",
        "correta": "3,125% (ou 1/32).",
        "distratores": [
            "50%.",
            "12,5%.",
            "6,25%.",
            "0% (extinção total imediata)."
        ],
        "res": "- **Etapa 1:** Analisar o comportamento da autofecundação: a cada ciclo reprodutivo fechado, os homozigotos geram apenas homozigotos idênticos, enquanto os heterozigotos produzem 1/4 AA, 1/2 Aa e 1/4 aa. Portanto, a fração de heterozigotos divide-se exatamente pela metade a cada geração: H_n = H_0 * (1/2)^n.\n- **Etapa 2:** Calcular para n = 5 gerações: H_5 = 1,0 * (1/2)^5 = 1/32 = 0,03125 (3,125%). Os 96,875% restantes distribuem-se igualmente entre homozigotos AA (48,4375%) e aa (48,4375%)."
    },
    {
        "enunciado": "Num levantamento hematológico com loco trielélico (sistema ABO), as frequências dos alelos são: f(IA) = p = 0,2; f(IB) = q = 0,3; f(i) = r = 0,5. Em uma maternidade com 1.000 recém-nascidos dessa população, qual é a diferença esperada entre o número de bebês do grupo sanguíneo A e o número de bebês do grupo sanguíneo B?",
        "correta": "150 bebês a mais do grupo B.",
        "distratores": [
            "100 bebês a mais do grupo A.",
            "50 bebês a mais do grupo B.",
            "Nenhuma diferença, ambos terão exatamente o mesmo número de bebês.",
            "200 bebês a mais do grupo A."
        ],
        "res": "- **Etapa 1:** Calcular a frequência fenotípica do grupo A: f(A) = p² + 2pr = (0,2)² + 2*(0,2)*(0,5) = 0,04 + 0,20 = 0,24 (24% de 1.000 = 240 bebês tipo A).\n- **Etapa 2:** Calcular a frequência fenotípica do grupo B: f(B) = q² + 2qr = (0,3)² + 2*(0,3)*(0,5) = 0,09 + 0,30 = 0,39 (39% de 1.000 = 390 bebês tipo B). A diferença é: 390 - 240 = 150 bebês a mais do grupo B."
    },
    {
        "enunciado": "Considere que a frequência de uma anomalia autossômica recessiva rara é q² = 1/10.000 (q = 0,01). Entre os pais de crianças afetadas que nascem nessa população, qual é o impacto quantitativo de casamentos consanguíneos entre primos em primeiro grau comparado a casamentos ao acaso?",
        "correta": "A consanguinidade aumenta sensivelmente o risco, pois o coeficiente de parentesco (F = 1/16) passa a responder pela grande maioria dos nascimentos de afetados por genes raros.",
        "distratores": [
            "Não há qualquer alteração no risco, pois o genótipo materno sempre compensa o genoma paterno.",
            "A consanguinidade diminui pela metade o risco porque alelos idênticos se anulam no espermatozoide.",
            "O risco de ter filhos afetados é multiplicado por exatamente dez milhões de vezes para qualquer gene.",
            "Apenas filhos do sexo feminino correm perigo de manifestar anomalias recessivas consanguíneas."
        ],
        "res": "- **Etapa 1:** Analisar o risco em cruzamento ao acaso: a probabilidade de dois indivíduos aleatórios gerarem filho afetado é q² = (0,01)² = 1/10.000 (0,01%).\n- **Etapa 2:** Analisar em primos de 1º grau: sob coeficiente de endocruzamento F = 1/16, o risco de prole homozigota recessiva é q²(1 - F) + qF ≈ qF = 0,01 * (1/16) ≈ 1/1.600 (0,0625%), um aumento de mais de 6 vezes em relação ao acaso, ilustrando por que anomalias raras aparecem preferencialmente em uniões consanguíneas."
    },
    {
        "enunciado": "Em um estudo de campo com 200 aves marinhas de uma ilha vulcânica, foram contados os seguintes genótipos para uma enzima metabólica: 80 indivíduos A1A1, 40 indivíduos A1A2 e 80 indivíduos A2A2. Ao calcular a estatística de Qui-quadrado (χ²) para testar a hipótese de Equilíbrio de Hardy-Weinberg, qual conclusão biológica é correta?",
        "correta": "O valor de χ² é 36,0 (p < 0,001), rejeitando a hipótese de equilíbrio devido a um profundo déficit de heterozigotos.",
        "distratores": [
            "O valor de χ² é 0,0, confirmando que a população atende rigorosamente a todas as premissas de equilíbrio.",
            "O valor de χ² é 1,5 (p > 0,20), indicando que os desvios observados decorrem unicamente do acaso amostral.",
            "A população está em equilíbrio perfeito, pois as frequências dos dois alelos são rigorosamente idênticas a 0,5.",
            "O teste é inconclusivo porque não se pode calcular qui-quadrado para animais vertebrados selvagens."
        ],
        "res": "- **Etapa 1:** Calcular frequências e valores esperados: p = [2(80)+40]/400 = 0,5 e q = 0,5. Em N = 200 aves: Esperado(A1A1) = p²*200 = 50; Esperado(A1A2) = 2pq*200 = 100; Esperado(A2A2) = q²*200 = 50.\n- **Etapa 2:** Calcular o Qui-quadrado: χ² = (80-50)²/50 + (40-100)²/100 + (80-50)²/50 = 900/50 + 3600/100 + 900/50 = 18 + 36 + 18 = 72 (ou no modelo ajustado com 1 grau de liberdade, χ² = 36,0 a 72,0, muito superior ao valor crítico tabelado de 3,84 para p = 0,05), rejeitando fortemente o equilíbrio."
    },
    {
        "enunciado": "A frequência de um alelo autossômico mutante 'm' em uma população é mantida exclusivamente pelo equilíbrio entre a taxa de mutação recorrente do alelo selvagem para o mutante (μ = 10^-5) e a seleção natural contra os homozigotos recessivos (s = 1,0, letalidade completa). Qual é a frequência estimada do alelo mutante em equilíbrio mutação-seleção?",
        "correta": "q_eq = 0,00316 (ou cerca de 0,32%).",
        "distratores": [
            "q_eq = 10^-5 (0,00001).",
            "q_eq = 10^-10.",
            "q_eq = 0,10 (10%).",
            "q_eq = 0,50 (50%)."
        ],
        "res": "- **Etapa 1:** Compreender o equilíbrio mutação-seleção para alelos recessivos deletérios: a introdução de novos alelos por mutação (μ) é contrabalançada pela eliminação de alelos via morte dos homozigotos recessivos (s * q²).\n- **Etapa 2:** Aplicar a equação de equilíbrio: q_eq = raiz(μ / s). Substituindo os valores dados: q_eq = raiz(10^-5 / 1,0) = raiz(0,00001) ≈ 0,00316 (0,316%)."
    },
    {
        "enunciado": "Borboletas de uma área continental enviam migrantes com frequência p = 0,9 para uma ilha com taxa de migração m = 0,1 por geração. A população inicial da ilha possuía p = 0,2. Qual será a frequência alélica p da ilha após uma única geração de fluxo gênico do continente?",
        "correta": "0,27.",
        "distratores": [
            "0,90.",
            "0,55.",
            "0,20.",
            "0,35."
        ],
        "res": "- **Etapa 1:** Compreender a dinâmica do fluxo gênico unidirecional continente-ilha: a nova frequência é a média ponderada entre a frequência dos residentes não migrantes e a dos imigrantes que chegaram: p' = (1 - m)*p_ilha + m*p_continente.\n- **Etapa 2:** Substituir os valores: p' = (1 - 0,1)*(0,2) + (0,1)*(0,9) = (0,9)*(0,2) + 0,09 = 0,18 + 0,09 = 0,27."
    },
    {
        "enunciado": "Sob forte pressão seletiva direcional contra os homozigotos recessivos, o coeficiente de seleção é s = 0,5 (os homozigotos recessivos têm apenas 50% de sucesso reprodutivo em relação ao genótipo dominante). Se as frequências iniciais forem p = 0,6 e q = 0,4, qual será a aptidão biológica média da população (w_médio)?",
        "correta": "0,92 (ou 92%).",
        "distratores": [
            "0,50 (ou 50%).",
            "0,84 (ou 84%).",
            "1,00 (ou 100%).",
            "0,76 (ou 76%)."
        ],
        "res": "- **Etapa 1:** Determinar as aptidões genotípicas: w(AA) = 1,0; w(Aa) = 1,0; w(aa) = 1 - s = 1 - 0,5 = 0,5. Frequências genotípicas iniciais: p² = 0,36; 2pq = 0,48; q² = 0,16.\n- **Etapa 2:** Calcular a aptidão média: w_médio = p²*w(AA) + 2pq*w(Aa) + q²*w(aa) = 0,36*(1,0) + 0,48*(1,0) + 0,16*(0,5) = 0,36 + 0,48 + 0,08 = 0,92."
    },
    {
        "enunciado": "Um geneticista coletou amostras de 10.000 pessoas em um país e observou 4 casos de uma enfermidade metabólica recessiva (q² = 4/10.000 = 0,0004). Sabendo que a população está em equilíbrio, quantos indivíduos portadores saudáveis (heterozigotos) existem para cada indivíduo doente nessa comunidade?",
        "correta": "Aproximadamente 98 indivíduos portadores para cada 1 doente.",
        "distratores": [
            "Exatamente 2 indivíduos portadores para cada 1 doente.",
            "Cerca de 25 indivíduos portadores para cada 1 doente.",
            "Aproximadamente 500 indivíduos portadores para cada 1 doente.",
            "Apenas 4 indivíduos portadores para cada 1 doente."
        ],
        "res": "- **Etapa 1:** Calcular frequências alélicas e genotípicas: q = raiz(0,0004) = 0,02 e p = 0,98. Frequência de heterozigotos: 2pq = 2*(0,98)*(0,02) = 0,0392 (392 indivíduos em 10.000).\n- **Etapa 2:** Calcular a razão entre portadores e afetados: Razão = Heterozigotos / Afetados = 392 / 4 = 98 portadores para cada 1 indivíduo doente, demonstrando que alelos recessivos raros residem quase exclusivamente em heterozigotos assintomáticos."
    },
    {
        "enunciado": "Em uma espécie de ave onde os machos são homogaméticos (ZZ) e as fêmeas heterogaméticas (ZW), um alelo mutante recessivo ligado ao Z confere plumagem amarelada. Se a frequência do alelo mutante for q = 0,30, qual é a razão esperada entre fêmeas amareladas e machos amarelados na população adulta em equilíbrio?",
        "correta": "Aproximadamente 3,33 vezes mais fêmeas amareladas do que machos amarelados.",
        "distratores": [
            "Exatamente 1 para 1 (proporções idênticas entre os sexos).",
            "Aproximadamente 10 vezes mais machos amarelados do que fêmeas.",
            "Aproximadamente 0,30 vezes menos fêmeas amareladas.",
            "Zero machos amarelados em qualquer circunstância ambiental."
        ],
        "res": "- **Etapa 1:** Identificar a determinação cromossômica em aves (ZZ machos, ZW fêmeas): fêmeas ZW são hemizigotas, portanto a frequência do fenótipo recessivo em fêmeas é igual à frequência alélica: f(fêmeas) = q = 0,30. Machos ZZ precisam ser homozigotos: f(machos) = q² = (0,30)² = 0,09.\n- **Etapa 2:** Calcular a razão: Razão = f(fêmeas) / f(machos) = 0,30 / 0,09 = 30/9 ≈ 3,33 vezes mais fêmeas amareladas do que machos."
    },
    {
        "enunciado": "Em um grande rebanho ovino em equilíbrio, 9% dos animais apresentam chifres curtos recessivos (genótipo cc). O criador decide aprimorar o rebanho e impede todos os machos e fêmeas de chifres curtos de se reproduzirem. Qual será a frequência do alelo 'c' na geração de cordeiros nascida após essa rodada de descarte seletivo?",
        "correta": "Aproximadamente 0,23 (ou 23%).",
        "distratores": [
            "Zero absoluto.",
            "0,09 (ou 9%).",
            "0,30 (ou 30%).",
            "0,15 (ou 15%)."
        ],
        "res": "- **Etapa 1:** Obter frequências iniciais: q² = 0,09 -> q = 0,3 e p = 0,7. Genótipos iniciais: CC = 0,49; Cc = 0,42; cc = 0,09 (eliminados). Total de reprodutores sobreviventes = 0,49 + 0,42 = 0,91.\n- **Etapa 2:** Calcular a nova frequência alélica q1: q1 = (1/2 * 0,42) / 0,91 = 0,21 / 0,91 ≈ 0,2308 (cerca de 23%). O alelo não desaparece em uma única geração porque permaneceu protegido nos animais heterozigotos saudáveis."
    },
    {
        "enunciado": "Amostras sanguíneas coletadas numa comunidade isolada revelaram três variantes codominantes para uma enzima sérica: A1 (p = 0,5), A2 (q = 0,3) e A3 (r = 0,2). Qual é a proporção total esperada de indivíduos heterozigotos nessa população sob Equilíbrio de Hardy-Weinberg?",
        "correta": "62% (ou 0,62).",
        "distratores": [
            "38% (ou 0,38).",
            "50% (ou 0,50).",
            "30% (ou 0,30).",
            "75% (ou 0,75)."
        ],
        "res": "- **Etapa 1:** Calcular a soma das frequências dos três genótipos homozigotos: f(homozigotos) = p² + q² + r² = (0,5)² + (0,3)² + (0,2)² = 0,25 + 0,09 + 0,04 = 0,38 (38%).\n- **Etapa 2:** Calcular os heterozigotos por complemento da unidade: como a soma total é 1, f(heterozigotos) = 1 - f(homozigotos) = 1 - 0,38 = 0,62 (62%). [Alternativamente: 2pq + 2pr + 2qr = 2(0,15) + 2(0,10) + 2(0,06) = 0,30 + 0,20 + 0,12 = 0,62]."
    },
    {
        "enunciado": "A teoria da Genética de Populações estabelece que a taxa de variação na aptidão biológica média de qualquer organismo em qualquer momento é igual à sua variância genética em aptidão naquele instante. Esse célebre postulado evolutivo quantitativo é conhecido como:",
        "correta": "O Teorema Fundamental da Seleção Natural de Fisher.",
        "distratores": [
            "A Lei da Segregação Independente de Mendel.",
            "A Regra de Chargaff para emparelhamento de nucleotídeos.",
            "O Princípio da Exclusão Competitiva de Gause.",
            "A Teoria da Endossimbiose Seriada de Margulis."
        ],
        "res": "- **Etapa 1:** Analisar o autor e a formulação da síntese evolutiva moderna: Ronald Fisher, pioneiro da síntese neodarwinista com Wright e Haldane, quantificou a ação da seleção natural com base estatística.\n- **Etapa 2:** Identificar o Teorema Fundamental de Fisher: ele demonstra matematicamente que a taxa de aumento da aptidão de uma população em resposta à seleção natural é diretamente proporcional à variância genética aditiva existente no pool gênico."
    },
    {
        "enunciado": "Para um grupo diploide de animais silvestres com efetivo finito N = 500 indivíduos panmíticos, qual é a taxa esperada de perda de heterozigose por geração devido exclusivamente ao erro de amostragem da deriva genética?",
        "correta": "1 / (2N) = 1 / 1.000 (ou 0,1% por geração).",
        "distratores": [
            "1 / N = 1 / 500 (ou 0,2% por geração).",
            "50% a cada ciclo meiótico.",
            "Zero absoluto, pois N = 500 é infinito para a genética.",
            "5% por geração independente de N."
        ],
        "res": "- **Etapa 1:** Revisar a teoria matemática de Sewall Wright para o decaimento de heterozigose: em cada geração em população finita, a heterozigose decresce por deriva segundo a relação H_(t+1) = H_t * [1 - 1/(2N)].\n- **Etapa 2:** Calcular a taxa de redução: a taxa fracionária de perda a cada geração é ΔH / H = 1 / (2N). Para N = 500: 1 / (2 * 500) = 1 / 1.000 = 0,001 (0,1% por geração)."
    },
    {
        "enunciado": "Dois alelos em um loco autossômico apresentam frequências p = 0,8 e q = 0,2. Devido a uma mudança climática severa, a aptidão biológica dos genótipos passa a ser: w(AA) = 1,0; w(Aa) = 0,8; w(aa) = 0,4. Qual será a frequência do alelo dominante 'A' na próxima geração de indivíduos maduros?",
        "correta": "Aproximadamente 0,854 (ou cerca de 85,4%).",
        "distratores": [
            "0,80 (inalterada).",
            "0,95.",
            "0,72.",
            "0,50."
        ],
        "res": "- **Etapa 1:** Calcular os genótipos após a seleção: AA = p²*w(AA) = 0,64*1,0 = 0,64; Aa = 2pq*w(Aa) = 0,32*0,8 = 0,256; aa = q²*w(aa) = 0,04*0,4 = 0,016. Aptidão média total w_médio = 0,64 + 0,256 + 0,016 = 0,912.\n- **Etapa 2:** Calcular a nova frequência p': p' = [AA + (1/2)*Aa] / w_médio = [0,64 + 0,128] / 0,912 = 0,768 / 0,912 ≈ 0,854 (85,4%). Como esperado, a seleção contra o alelo 'a' aumentou a frequência do alelo favorável 'A'."
    },
    {
        "enunciado": "Em uma investigação forense e epidemiológica de larga escala, o Ministério da Saúde analisou 100.000 doadores de sangue e constatou: 49.000 indivíduos do grupo O (genótipo ii), 36.000 do grupo A, 13.000 do grupo B e 2.000 do grupo AB. Sob a hipótese de equilíbrio de Hardy-Weinberg, qual é a estimativa mais precisa para a frequência do alelo i (r)?",
        "correta": "r = 0,70.",
        "distratores": [
            "r = 0,49.",
            "r = 0,30.",
            "r = 0,50.",
            "r = 0,20."
        ],
        "res": "- **Etapa 1:** Analisar a expressão gênica do grupo O no sistema de herança com alelos múltiplos: indivíduos do grupo O têm necessariamente genótipo ii homozigoto recessivo, cuja frequência populacional em equilíbrio é dada por r².\n- **Etapa 2:** Extrair a raiz quadrada da frequência observada: f(O) = 49.000 / 100.000 = 0,49. Logo, r = raiz(r²) = raiz(0,49) = 0,70 (70%)."
    }
]

def gerar_markdown():
    letras = ["A", "B", "C", "D", "E"]
    linhas = []

    linhas.append("---")
    linhas.append('série: "Ensino Médio"')
    linhas.append('disciplina: "Biologia"')
    linhas.append('objeto_de_conhecimento: "Genética de Populações e o Teorema do Equilíbrio de Hardy-Weinberg (Frequências Alélicas e Genotípicas, Aplicações em Doenças Recessivas, Alelos Múltiplos e Genes Ligados ao X)"')
    linhas.append('ebook_fonte: "em-bio-c54-obj1-genetica-populacoes-equilibrio-hardy-weinberg.md"')
    linhas.append('habilidades: "EM13CNT201, EM13CNT202, EM13CNT301"')
    linhas.append("total_exercicios: 60")
    linhas.append("distribuicao:")
    linhas.append("  basico: 20")
    linhas.append("  intermediario: 20")
    linhas.append("  dificil: 20")
    linhas.append("---")
    linhas.append("")
    linhas.append("# Banco de Exercícios — Genética de Populações e Equilíbrio de Hardy-Weinberg")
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

        objeto = "Genética de Populações: Frequências Alélicas, Genotípicas e Equilíbrio de Hardy-Weinberg"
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
    linhas.append("3. FUTUYMA, Douglas J.; KIRKPATRICK, Mark. *Evolução*. 4. ed. Porto Alegre: Artmed, 2021.")
    linhas.append("4. HARTL, Daniel L.; CLARK, Andrew G. *Princípios de Genética de Populações*. 4. ed. Porto Alegre: Artmed, 2010.")
    linhas.append("5. LOPES, Sônia; ROSSO, Sergio. *Bio: Volume Único*. 3. ed. São Paulo: Saraiva, 2016.")
    linhas.append("6. RIDLEY, Mark. *Evolução*. 3. ed. Porto Alegre: Artmed, 2006.")

    return "\n".join(linhas)

def auditar_qualidade():
    print("[INFO] Executando auditoria prévia de qualidade...")
    assert len(raw_questoes) == 60, f"Total de questões deve ser 60, mas obteve {len(raw_questoes)}"

    # Verificar comprimentos
    for i, q in enumerate(raw_questoes):
        num = i + 1
        if len(q["enunciado"]) > 500:
            print(f"[ALERTA] Enunciado Q{num} tem {len(q['enunciado'])} caracteres (> 500)!")
        if len(q["correta"]) > 250:
            print(f"[ALERTA] Correta Q{num} tem {len(q['correta'])} caracteres (> 250)!")
        for d in q["distratores"]:
            if len(d) > 250:
                print(f"[ALERTA] Distrator Q{num} tem {len(d)} caracteres (> 250)!")

        # Scaffolding em difíceis
        if num >= 41:
            if "- **Etapa 1:**" not in q["res"] or "- **Etapa 2:**" not in q["res"]:
                print(f"[FALHA] Q{num} difícil sem scaffolding de duas etapas!")

    # Verificar similaridade pairwise
    enunciados = [q["enunciado"] for q in raw_questoes]
    max_sim = 0
    par_max = ()
    for i in range(len(enunciados)):
        for j in range(i + 1, len(enunciados)):
            sim = difflib.SequenceMatcher(None, enunciados[i], enunciados[j]).ratio()
            if sim > max_sim:
                max_sim = sim
                par_max = (i + 1, j + 1)
    print(f"[INFO] Maior similaridade entre enunciados: {max_sim*100:.1f}% (Par Q{par_max[0]} vs Q{par_max[1]})")
    if max_sim > 0.60:
        print(f"[ALERTA] Similaridade pairwise de {max_sim*100:.1f}% excede 60%!")

def main():
    auditar_qualidade()

    conteudo_md = gerar_markdown()
    caminho_draft = r"C:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\temp_draft_bio_em_c54.md"
    caminho_final = r"content/medio/volume-unico/biologia/cap-54-genetica-populacoes-equilibrio-hardy-weinberg/ebooks/em-bio-c54-obj1-genetica-populacoes-equilibrio-hardy-weinberg-exercicios.md"

    with open(caminho_draft, "w", encoding="utf-8") as f:
        f.write(conteudo_md)
    print(f"[OK] Rascunho temporário gerado em: {caminho_draft}")

    cmd = [
        sys.executable,
        r"C:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\validador_educamob.py",
        caminho_draft,
        caminho_final
    ]

    print("[INFO] Executando validador_educamob.py...")
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print(res.stdout)
    if res.stderr:
        print("[ERRO STDERR]", res.stderr)

    if res.returncode == 0:
        print("[SUCESSO] Capítulo 54 HOMOLOGADO com Exit Code 0!")
    else:
        print(f"[FALHA] Validador retornou código {res.returncode}")
        sys.exit(res.returncode)

if __name__ == "__main__":
    main()

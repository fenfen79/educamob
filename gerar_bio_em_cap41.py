# -*- coding: utf-8 -*-
"""
Gerador da Lista de Exercícios de Biologia - Ensino Médio
Capítulo 41: Genética I - Primeira Lei de Mendel e Hereditariedade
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
        "enunciado": "Na genética clássica e na biologia molecular moderna, como se define um gene?",
        "alts": {
            "a": "Unidade física e funcional da hereditariedade, constituída por um segmento de DNA que codifica uma proteína ou RNA funcional.",
            "b": "Uma molécula lipídica presente no citoplasma encarregada de estocar calor e isolar a célula de choques térmicos.",
            "c": "Um conjunto completo de cromossomos homólogos reunidos no núcleo de uma célula haploide vegetal.",
            "d": "Um carboidrato polimerizado na parede celular que determina a forma esférica ou bastonete da bactéria.",
            "e": "Uma proteína motora dos microtúbulos que traciona vesículas de secreção ao longo do axônio do neurônio."
        },
        "gab": "A",
        "res": "O gene é a unidade fundamental da hereditariedade, correspondendo fisicamente a um trecho de DNA contendo a informação para produzir polipeptídios funcionais ou moléculas de RNA."
    },
    {
        "enunciado": "Antes dos experimentos de Gregor Mendel, a hipótese da 'herança por mistura de fluidos' era predominante. O que postulava essa hipótese?",
        "alts": {
            "a": "Os genes permaneciam inalterados nos cromossomos e segregavam de maneira autônoma na meiose gamética.",
            "b": "Os traços hereditários dos pais misturavam-se de modo irreversível nos fluidos biológicos dos filhos, diluindo traços puros ancestrais.",
            "c": "Apenas o genitor materno transmitia material hereditário aos descendentes por meio do citoplasma ovular.",
            "d": "As características físicas eram determinadas exclusivamente pelos fatores ambientais e pelo esforço de uso e desuso.",
            "e": "Os caracteres eram transmitidos em partículas sólidas discretas chamadas gemas que se duplicavam no estômago."
        },
        "gab": "B",
        "res": "A herança por mistura supunha falsamente que o sangue ou fluidos dos pais se combinavam como tintas coloridas, diluindo para sempre os caracteres ancestrais puros."
    },
    {
        "enunciado": "Em citogenética, o que indica o termo 'lócus gênico' (plural loci)?",
        "alts": {
            "a": "A quantidade de pontes de hidrogênio formadas entre citosina e guanina na molécula de DNA circular.",
            "b": "O tipo de ribossomo responsável por realizar a tradução de um RNA mensageiro no citoplasma.",
            "c": "A posição física exata e invariável que um gene ocupa ao longo do filamento de um cromossomo.",
            "d": "A fase da divisão meiótica em que as cromátides-irmãs sofrem permuta gênica no núcleo celular.",
            "e": "O número total de vezes que uma célula somática pode se dividir antes de atingir a senescência replicativa."
        },
        "gab": "C",
        "res": "Lócus gênico é a localização física ou endereço fixo que determinado gene ocupa em um cromossomo específico."
    },
    {
        "enunciado": "O que caracteriza os cromossomos homólogos em uma célula diploide de um organismo eucarioto?",
        "alts": {
            "a": "São moléculas de DNA fita simples com tamanhos diferentes que nunca se emparelham durante a meiose.",
            "b": "São cromossomos de espécies distintas que se fundem acidentalmente durante a fertilização interespecífica.",
            "c": "São fragmentos de RNA duplicados no nucléolo durante a interfase que migram livremente pelo citoplasma.",
            "d": "São pares de cromossomos morfologicamente semelhantes, um de origem materna e outro paterna, que contêm os mesmos loci gênicos.",
            "e": "São estruturas circulares bacterianas independentes que carregam genes adicionais de resistência a antibióticos."
        },
        "gab": "D",
        "res": "Cromossomos homólogos formam pares semelhantes herdados um de cada genitor, apresentando os mesmos genes dispostos linearmente nas mesmas posições."
    },
    {
        "enunciado": "Como são definidos os 'alelos' em relação à estrutura genética de um organismo diploide?",
        "alts": {
            "a": "Segmentos de lipídios da membrana plasmática envolvidos na fusão vesicular e na exocitose proteica.",
            "b": "Enzimas nucleares que corrigem pareamentos incorretos durante a replicação semiconservativa do DNA celular.",
            "c": "Cadeias peptídicas dobradas que atuam como chaperonas na maturação terciária das imunoglobulinas.",
            "d": "Proteínas estruturais das fibras do fuso mitótico que se ligam aos cinetócoros no centrômero cromossômico.",
            "e": "Formas alternativas de um mesmo gene que ocupam o mesmo lócus gênico em cromossomos homólogos."
        },
        "gab": "E",
        "res": "Alelos são variações de sequência de nucleotídeos de um mesmo gene situadas no mesmo endereço físico em cromossomos homólogos."
    },
    {
        "enunciado": "Um organismo é classificado como homozigoto para determinado caráter quando:",
        "alts": {
            "a": "Apresenta um alelo mutante em um cromossomo sexual e nenhum correspondente no cromossomo homólogo.",
            "b": "Apresenta dois alelos idênticos no mesmo lócus gênico em seus cromossomos homólogos, como AA ou aa.",
            "c": "Apresenta alelos diferentes no mesmo lócus que produzem simultaneamente duas enzimas distintas no sangue.",
            "d": "Sofre perda total de um braço cromossômico por deleção terminal durante a gametogênese parental.",
            "e": "Exibe variações fenotípicas contínuas em resposta direta a flutuações graduais da temperatura do habitat."
        },
        "gab": "B",
        "res": "O homozigoto (linhagem pura) carrega alelos iguais no mesmo lócus em ambos os cromossomos homólogos (ex.: AA ou aa)."
    },
    {
        "enunciado": "O que define um indivíduo heterozigoto em relação a um par de alelos autossômicos?",
        "alts": {
            "a": "Carrega dois alelos diferentes no mesmo lócus gênico, produzindo dois tipos de gametas em proporções iguais.",
            "b": "Possui apenas um cromossomo do par de homólogos devido a um erro de disjunção na meiose paterna.",
            "c": "Apresenta duas cópias idênticas do mesmo alelo herdadas exclusivamente da linhagem materna.",
            "d": "Desenvolve apenas tecidos reprodutores funcionais masculinos impedindo a fecundação cruzada recíproca.",
            "e": "Inativa completamente um cromossomo autossômico em todas as células somáticas por condensação densa."
        },
        "gab": "A",
        "res": "O indivíduo heterozigoto (híbrido) apresenta alelos distintos para o mesmo gene (ex.: Aa), gerando 50% de gametas com um alelo e 50% com o outro."
    },
    {
        "enunciado": "Qual é a relação conceitual correta entre genótipo e fenótipo em biologia?",
        "alts": {
            "a": "O fenótipo corresponde à sequência de nucleotídeos do DNA, enquanto o genótipo são as proteínas totais do plasma.",
            "b": "O genótipo é a composição alélica no DNA, e o fenótipo é a manifestação observável resultante da interação com o ambiente.",
            "c": "O fenótipo nunca se altera ao longo da vida do indivíduo, enquanto o genótipo é modificado diariamente pelo clima.",
            "d": "O genótipo é determinado após o nascimento pela nutrição, enquanto o fenótipo é herdado intacto no zigoto.",
            "e": "Dois indivíduos com o mesmo fenótipo possuem obrigatoriamente sequências genotípicas rigorosamente idênticas no DNA."
        },
        "gab": "B",
        "res": "Genótipo é a bagagem genética herdada (alelos), ao passo que o fenótipo representa as características observadas resultantes da ação do genótipo influenciada pelo meio ambiente."
    },
    {
        "enunciado": "Em termos da genética mendeliana clássica, o que caracteriza um alelo dominante?",
        "alts": {
            "a": "Aquele que só consegue se manifestar quando presente em dose dupla em organismos haploides.",
            "b": "Aquele que sofre mutações espontâneas com frequência dez vezes maior que os outros genes do genoma.",
            "c": "Aquele que manifesta seu fenótipo tanto em homozigose quanto em heterozigose, encobrindo o alelo recessivo.",
            "d": "Aquele que sempre confere vantagem reprodutiva e taxa de fertilidade aumentada em qualquer população.",
            "e": "Aquele que é transmitido unicamente aos descendentes do sexo masculino por herança restrita ao cromossomo Y."
        },
        "gab": "C",
        "res": "O alelo dominante manifesta seu fenótipo tanto em indivíduos homozigotos (AA) quanto em heterozigotos (Aa), mascarando a expressão do alelo recessivo."
    },
    {
        "enunciado": "Por que a ervilha-de-cheiro (Pisum sativum) foi uma escolha metodológica vantajosa para os experimentos de Gregor Mendel?",
        "alts": {
            "a": "Por ser uma planta dioica que exigia enxertia mecânica para produzir sementes em ambientes secos.",
            "b": "Por possuir ciclo biológico de vários anos que garantia estabilidade cromossômica sem trocas genéticas.",
            "c": "Por formar sementes desprovidas de cotilédones facilitando a contagem de embriões sem microscópio.",
            "d": "Por ter fácil cultivo, ciclo reprodutivo curto, prole numerosa e flores fechadas com autofecundação natural.",
            "e": "Por se reproduzir exclusivamente por brotamento vegetativo impedindo a recombinação sexual meiótica."
        },
        "gab": "D",
        "res": "Pisum sativum reuniu atributos fundamentais: ciclo rápido, muitas sementes por vagem, cultivo em pequenos espaços e flores que favorecem a autofecundação natural."
    },
    {
        "enunciado": "Para realizar cruzamentos artificiais controlados entre linhagens distintas de ervilha, qual procedimento cirúrgico preparatório Mendel executava nas flores receptoras?",
        "alts": {
            "a": "A enucleação do ovário feminino antes da deposição do grão de pólen sobre as pétalas abertas.",
            "b": "A cauterização do tubo polínico com solução ácida concentrada para acelerar a fertilização das oosferas.",
            "c": "A emasculação, que consiste na retirada cuidadosa das anteras imaturas para impedir a autofecundação.",
            "d": "A dessecação do receptáculo floral para reduzir a umidade interna e induzir a poliembrionia espontânea.",
            "e": "A amputação das pétalas laterais para facilitar a atração de insetos polinizadores silvestres."
        },
        "gab": "C",
        "res": "Mendel abria a flor imatura da linhagem receptora e removia as anteras (emasculação) antes que soltassem pólen, evitando autofecundação e permitindo a polinização cruzada planejada."
    },
    {
        "enunciado": "Entre as características contrastantes de sementes estudadas por Mendel em ervilhas, qual alternativa indica corretamente a relação de dominância para a cor do cotilédone?",
        "alts": {
            "a": "A cor amarela é dominante sobre a cor verde.",
            "b": "A cor verde é dominante sobre a cor amarela.",
            "c": "Ambas exibem dominância incompleta gerando sementes azuis.",
            "d": "A cor verde manifesta-se apenas na presença de alta luminosidade solar.",
            "e": "A cor amarela só se expressa em sementes de formato rugoso."
        },
        "gab": "A",
        "res": "Nas sementes de Pisum sativum, o alelo para a cor amarela (V) é dominante sobre o alelo para a cor verde (v)."
    },
    {
        "enunciado": "Em relação à textura superficial da semente de ervilha, qual é o padrão mendeliano de dominância clássico?",
        "alts": {
            "a": "A forma rugosa é dominante e a forma lisa é recessiva.",
            "b": "A forma lisa é codominante com a forma rugosa gerando sementes onduladas.",
            "c": "A forma lisa é dominante sobre a forma rugosa recessiva.",
            "d": "A textura da semente depende do tipo de solo e independe do genótipo.",
            "e": "A forma rugosa é letal em homozigose e nunca é encontrada na natureza."
        },
        "gab": "C",
        "res": "O caráter semente lisa é determinado pelo alelo dominante (R), ao passo que a semente rugosa é condicionada pelo alelo recessivo (r) em homozigose."
    },
    {
        "enunciado": "No cruzamento monoíbrido clássico de Mendel entre plantas puras de sementes amarelas e verdes, qual proporção fenotípica foi obtida na geração F2 resultante da autofecundação de F1?",
        "alts": {
            "a": "1 amarela para 1 verde (50% amarelas e 50% verdes).",
            "b": "3 amarelas para 1 verde (75% amarelas e 25% verdes).",
            "c": "9 amarelas, 3 verdes, 3 manchadas e 1 albina.",
            "d": "100% de sementes verdes de textura rugosa.",
            "e": "2 amarelas para 1 verde devido à morte embrionária."
        },
        "gab": "B",
        "res": "A autofecundação da geração F1 híbrida (Aa x Aa) gera na geração F2 a proporção fenotípica típica do monoibridismo de 3 dominantes para 1 recessivo (3:1)."
    },
    {
        "enunciado": "Ao analisar os genótipos da geração F2 em um cruzamento monoíbrido mendeliano com dominância completa (Aa x Aa), qual é a proporção genotípica esperada?",
        "alts": {
            "a": "3 AA para 1 aa sem presença de heterozigotos viáveis.",
            "b": "100% de heterozigotos Aa idênticos à geração parental.",
            "c": "1 AA : 1 Aa : 1 aa em partes rigorosamente iguais.",
            "d": "1 AA : 2 Aa : 1 aa (25% AA, 50% Aa e 25% aa).",
            "e": "2 AA : 1 aa com ausência de indivíduos homozigotos recessivos."
        },
        "gab": "D",
        "res": "O cruzamento Aa x Aa gera 1/4 AA, 2/4 (ou 1/2) Aa e 1/4 aa, configurando a proporção genotípica 1:2:1."
    },
    {
        "enunciado": "O que estabelece textualmente o princípio da Primeira Lei de Mendel (Lei da Segregação dos Fatores)?",
        "alts": {
            "a": "Cada par de cromossomos homólogos é fragmentado em pedaços e reabsorvido pelo citoplasma materno.",
            "b": "Os genes localizados no mesmo cromossomo recombinam-se por mutação direcionada pelo calor.",
            "c": "As características são determinadas por fatores em pares que se segregam na formação dos gametas, indo apenas um para cada gameta.",
            "d": "A dominância de um alelo depende do número de espermatozoides que fecundam o mesmo óvulo.",
            "e": "Todos os pares de alelos de um organismo unem-se em um único lócus durante a metáfase celular."
        },
        "gab": "C",
        "res": "A Primeira Lei afirma que cada caráter é determinado por um par de fatores que se separam (segregam) durante a gametogênese, de modo que cada gameta recebe apenas um fator puro."
    },
    {
        "enunciado": "Qual evento citológico meiótico constitui a base física direta da Primeira Lei de Mendel?",
        "alts": {
            "a": "A condensação da cromatina e o desaparecimento do nucléolo na prófase da mitose somática.",
            "b": "A duplicação semiconservativa das moléculas de DNA na fase S da interfase celular.",
            "c": "A separação (disjunção) dos cromossomos homólogos na Anáfase I da meiose.",
            "d": "A clivagem do anel contrátil de actina e miosina durante a citocinese das células da raiz.",
            "e": "A fusão dos envelopes nucleares dos pronúcleos masculino e feminino no momento da cariogamia."
        },
        "gab": "C",
        "res": "A segregação dos alelos corresponde à separação física dos cromossomos homólogos durante a Anáfase I da primeira divisão meiótica."
    },
    {
        "enunciado": "Para qual finalidade biológica e agronômica realiza-se um 'cruzamento-teste' (testcross)?",
        "alts": {
            "a": "Medir a taxa de mutação espontânea causada pela adubação química em plantas jovens.",
            "b": "Descobrir se um organismo de fenótipo dominante possui genótipo homozigoto (AA) ou heterozigoto (Aa).",
            "c": "Induzir poliploidia celular por meio da aplicação de colchicina nas pontas de raízes.",
            "d": "Verificar se duas espécies distintas pertencem à mesma família botânica em estudos taxonômicos.",
            "e": "Comprovar a transmissão citoplasmática de organelas através do gameta masculino."
        },
        "gab": "B",
        "res": "O cruzamento-teste consiste em cruzar um indivíduo de fenótipo dominante com um homozigoto recessivo conhecido (aa) para determinar se o testado é AA ou Aa."
    },
    {
        "enunciado": "Na convenção gráfica internacional para elaboração de heredogramas (árvores genealógicas), como são representados os indivíduos masculinos e femininos, respectivamente?",
        "alts": {
            "a": "Círculos para homens e quadrados para mulheres.",
            "b": "Triângulos para homens e losangos para mulheres.",
            "c": "Estrelas para homens e cruzes para mulheres.",
            "d": "Retângulos preenchidos para mulheres e círculos pontilhados para homens.",
            "e": "Quadrados para homens e círculos para mulheres."
        },
        "gab": "E",
        "res": "Na simbologia padronizada de heredogramas, o quadrado representa o sexo masculino e o círculo representa o sexo feminino."
    },
    {
        "enunciado": "Em um heredograma, qual é o significado de um símbolo completamente preenchido e de uma linha horizontal dupla ligando dois indivíduos?",
        "alts": {
            "a": "Indivíduo portador do traço em estudo (afetado) e união consanguínea (parentes consanguíneos), respectivamente.",
            "b": "Indivíduo falecido no parto e gêmeos fraternos bivitelinos criados separadamente.",
            "c": "Indivíduo com genótipo homozigoto letal e fertilização in vitro realizada em laboratório.",
            "d": "Pessoa adotada na infância e divórcio formal sem descendência biológica comum.",
            "e": "Indivíduo fenotipicamente normal e casamento entre pessoas sem nenhum grau de parentesco."
        },
        "gab": "A",
        "res": "Símbolos hachurados ou preenchidos indicam manifestação do fenótipo/condição em estudo, e traço duplo horizontal indica relação de consanguinidade entre os parceiros."
    },

    # -------------------------------------------------------------------------
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40)
    # -------------------------------------------------------------------------
    {
        "enunciado": "Em genética probabilística, quando dois eventos biológicos são independentes, como se calcula a chance de que ambos ocorram simultaneamente (Regra do E)?",
        "alts": {
            "a": "Pela soma das probabilidades isoladas de cada um dos eventos individuais.",
            "b": "Pelo produto (multiplicação) das probabilidades isoladas de cada evento.",
            "c": "Pela divisão da probabilidade do primeiro evento pelo quadrado da segunda.",
            "d": "Pela média aritmética ponderada dos eventos dividida pelo número de alelos.",
            "e": "Pela subtração da probabilidade menor a partir da probabilidade maior."
        },
        "gab": "B",
        "res": "A regra da multiplicação (regra do E) estabelece que a probabilidade de ocorrência conjunta de eventos independentes é o produto das suas probabilidades individuais."
    },
    {
        "enunciado": "A Regra do 'OU' (regra da adição) é aplicada no cálculo genético em qual situação específica?",
        "alts": {
            "a": "Quando os eventos ocorrem em células distintas de tecidos embrionários diferentes.",
            "b": "Quando dois ou mais eventos são mutuamente exclusivos, isto é, a ocorrência de um impede a do outro.",
            "c": "Quando se calcula o risco de mutação gênica induzida por radiação ultravioleta no verão.",
            "d": "Quando os alelos se localizam em cromossomos sexuais de mamíferos heterogaméticos.",
            "e": "Quando os indivíduos estudados pertencem a linhagens puras mantidas por autofecundação."
        },
        "gab": "B",
        "res": "A regra do OU soma as probabilidades de eventos mutuamente exclusivos, nos quais a concretização de um exclui a possibilidade de ocorrência do outro."
    },
    {
        "enunciado": "Um casal heterozigoto para uma anomalia autossômica recessiva planeja ter filhos. Sabendo que o primeiro filho nasceu afetado, qual é a probabilidade de o segundo filho nascer com a mesma anomalia?",
        "alts": {
            "a": "1/4 (25%), pois cada evento gestacional é um evento meiótico estritamente independente.",
            "b": "Zero, porque a anomalia já ocorreu no primeiro filho compensando a proporção matemática.",
            "c": "3/4 (75%), uma vez que o alelo mutante torna-se mais frequente no aparelho reprodutor.",
            "d": "1/2 (50%), já que após o primeiro filho a probabilidade de nascer afetado duplica.",
            "e": "1/16 (6,25%), calculada pelo produto de dois nascimentos afetados sucessivos."
        },
        "gab": "A",
        "res": "A formação dos gametas e a fecundação em cada gravidez são eventos biológicos independentes; para cada gestação de pais heterozigotos (Aa x Aa), a chance de nascer aa permanece 1/4 (25%)."
    },
    {
        "enunciado": "Ao analisar um heredograma desconhecido, observa-se que um casal com o mesmo fenótipo (ambos com pigmentação normal) teve uma criança afetada por albinismo. O que se pode concluir com certeza?",
        "alts": {
            "a": "O alelo causador é dominante e a criança herdou duas cópias ativas apenas da mãe.",
            "b": "A característica em análise é ligada ao cromossomo Y e nunca atinge descendentes mulheres.",
            "c": "Ambos os pais são homozigotos recessivos e o alelo mutante foi ativado por fatores alimentares.",
            "d": "O albinismo é condicionado por alelo recessivo e ambos os pais são obrigatoriamente heterozigotos.",
            "e": "O traço decorre de uma alteração citoplasmática mitocondrial transmitida via espermatozoide."
        },
        "gab": "D",
        "res": "A 'Regra de Ouro' dos heredogramas determina que pais com o mesmo fenótipo que geram filho diferente revelam que o caráter do filho é recessivo e que ambos os pais são heterozigotos (Aa)."
    },
    {
        "enunciado": "Um casal de indivíduos fenotipicamente normais tem um filho albino (aa). Esse mesmo casal tem uma filha com pigmentação normal. Qual é a probabilidade exata de essa filha ser portadora heterozigota (Aa)?",
        "alts": {
            "a": "1/4 (25%).",
            "b": "1/2 (50%).",
            "c": "2/3 (~66,7%).",
            "d": "3/4 (75%).",
            "e": "100% de certeza."
        },
        "gab": "C",
        "res": "Sabendo que a filha é fenotipicamente normal, exclui-se a opção aa do espaço amostral de F2 (1 AA : 2 Aa : 1 aa). Sobram três possibilidades (1 AA e 2 Aa); logo, a chance de ser heterozigota é 2/3."
    },
    {
        "enunciado": "Qual é a proporção fenotípica esperada na descendência do cruzamento-teste de uma planta heterozigota de ervilha para a cor da semente (Aa) com uma planta recessiva (aa)?",
        "alts": {
            "a": "3 amarelas para 1 verde (75% amarelas : 25% verdes).",
            "b": "100% de plantas com sementes amarelas híbridas.",
            "c": "1 amarela para 2 intermediárias e 1 verde.",
            "d": "2 verdes para 1 amarela com letalidade no embrião.",
            "e": "1 amarela para 1 verde (50% amarelas : 50% verdes)."
        },
        "gab": "E",
        "res": "O cruzamento-teste de um heterozigoto (Aa x aa) gera 1/2 Aa (fenótipo dominante) e 1/2 aa (fenótipo recessivo), resultando na proporção 1:1."
    },
    {
        "enunciado": "Se um pesquisador realizar o cruzamento-teste de uma planta de semente amarela comprovadamente homozigota dominante (AA) com uma verde (aa), qual será o fenótipo da progênie?",
        "alts": {
            "a": "100% de descendentes com sementes amarelas.",
            "b": "50% de sementes amarelas e 50% de sementes verdes.",
            "c": "25% de sementes amarelas e 75% de sementes verdes.",
            "d": "100% de sementes de coloração verde pura.",
            "e": "3 sementes verdes para cada semente amarela gerada."
        },
        "gab": "A",
        "res": "O cruzamento AA x aa produz 100% de descendentes de genótipo Aa, todos exibindo o fenótipo dominante (sementes amarelas)."
    },
    {
        "enunciado": "Nos experimentos históricos de Lucien Cuénot com a pelagem de camundongos, o cruzamento entre indivíduos amarelos gerava invariavelmente a proporção de 2 amarelos para 1 cinza selvagem. A que se deve esse desvio da proporção mendeliana de 3:1?",
        "alts": {
            "a": "À ação de um alelo letal em homozigose dominante que causa a morte precoce dos embriões no útero.",
            "b": "À presença de dominância incompleta gerando animais de pelagem mesclada não identificados.",
            "c": "À mutação somática induzida pela alimentação à base de milho que inativa os melanócitos.",
            "d": "À segregação meiótica anormal provocada por perda de cromossomos homólogos nos machos.",
            "e": "À esterilidade completa das fêmeas heterozigotas que impede a gestação de fetos cinzas."
        },
        "gab": "A",
        "res": "O alelo para pelagem amarela em camundongos é letal em dose dupla homozigota (AY AY), provocando a morte dos embriões antes do nascimento e deixando a proporção 2 amarelos (AY a) : 1 cinza (aa)."
    },
    {
        "enunciado": "Em camundongos, o alelo AY condiciona pelagem amarela em heterozigose e morte embrionária em homozigose. Se um criador cruzar um camundongo amarelo (AY a) com um cinza (aa), qual proporção fenotípica de filhotes vivos é esperada?",
        "alts": {
            "a": "2 amarelos para 1 cinza na ninhada.",
            "b": "100% de filhotes amarelos viáveis.",
            "c": "3 amarelos para 1 cinza viável.",
            "d": "1 amarelo para 1 cinza (50% amarelos e 50% cinzas).",
            "e": "100% de filhotes cinzas selvagens."
        },
        "gab": "D",
        "res": "O cruzamento AY a x aa gera 1/2 AY a (amarelos viáveis) e 1/2 aa (cinzas viáveis). Como não há embriões AY AY nesse cruzamento, todos sobrevivem na proporção 1:1."
    },
    {
        "enunciado": "A acondroplasia é uma forma de nanismo desproporcional na espécie humana condicionada por alelo autossômico dominante letal em homozigose. Qual é a probabilidade de um casal em que ambos são acondroplásicos ter uma criança com estatura normal?",
        "alts": {
            "a": "1/4 entre todos os conceptos concebidos ou 1/3 entre os filhos nascidos vivos.",
            "b": "1/2 entre os nascidos vivos, pois a homozigose normal é eliminada.",
            "c": "3/4 dos conceptos, devido à dominância do alelo mutante.",
            "d": "Zero, porque pais anões só podem conceber descendentes anões.",
            "e": "2/3 dos nascidos vivos, já que a normalidade é letal."
        },
        "gab": "A",
        "res": "Sendo ambos heterozigotos (Dd x Dd), os genótipos são 1/4 DD (morte intrauterina), 2/4 Dd (anões viáveis) e 1/4 dd (estatura normal). Entre os vivos, a proporção de normais é de 1/3."
    },
    {
        "enunciado": "O albinismo oculocutâneo tipo 1 decorre da incapacidade de produzir melanina. Qual enzima celular tem sua atividade reduzida ou perdida nessa condição recessiva?",
        "alts": {
            "a": "RNA polimerase dependente de DNA.",
            "b": "DNA ligase dos fragmentos de Okazaki.",
            "c": "Fenilalanina hidroxilase hepática.",
            "d": "Tirosinase, envolvida na síntese de melanina a partir da tirosina.",
            "e": "Amilase salivar secretada pelas parótidas."
        },
        "gab": "D",
        "res": "No albinismo oculocutâneo tipo 1, a enzima tirosinase está inativa ou com função reduzida, impedindo a transformação de tirosina em melanina."
    },
    {
        "enunciado": "Qual é a probabilidade de um casal de visão e pigmentação normais, ambos heterozigotos para o albinismo (Aa), ter uma filha (do sexo feminino) albina?",
        "alts": {
            "a": "1/4 (25%).",
            "b": "1/2 (50%).",
            "c": "1/8 (12,5%).",
            "d": "1/16 (6,25%).",
            "e": "3/8 (37,5%)."
        },
        "gab": "C",
        "res": "A chance de ser albino (aa) é 1/4 e a chance de ser do sexo feminino é 1/2. Pela regra do E: 1/4 x 1/2 = 1/8 (12,5%)."
    },
    {
        "enunciado": "A fenilcetonúria (PKU) é uma doença metabólica autossômica recessiva causada por mutação no gene da fenilalanina hidroxilase (PAH). Qual é o mecanismo de dano no sistema nervoso em crianças não tratadas?",
        "alts": {
            "a": "Bloqueio na absorção de cálcio nos ossos longos causando fraturas espontâneas na infância.",
            "b": "Acúmulo de fenilalanina e de metabólitos neurotóxicos como o ácido fenilpirúvico, prejudicando a mielinização.",
            "c": "Degeneração dos motoneurônios da medula por carência absoluta de anticorpos IgG protetores.",
            "d": "Aumento descontrolado da produção de insulina pelas células beta do pâncreas gerando coma glicêmico.",
            "e": "Formação de agregados cristalinos de amilopectina nos capilares da retina causando cegueira súbita."
        },
        "gab": "B",
        "res": "Sem a enzima PAH, a fenilalanina ingerida acumula-se no sangue e é convertida em ácido fenilpirúvico e fenillactato, substâncias tóxicas que impedem o correto desenvolvimento cerebral."
    },
    {
        "enunciado": "A triagem neonatal por meio do 'Teste do Pezinho' identifica precocemente recém-nascidos com fenilcetonúria. Por que essa medida permite que o indivíduo tenha desenvolvimento neurocognitivo normal?",
        "alts": {
            "a": "Porque a intervenção ambiental precoce com dieta restrita em fenilalanina impede o acúmulo de toxinas cerebrais.",
            "b": "Porque o teste repara diretamente o gene mutante através de terapia gênica somática imediata.",
            "c": "Porque induz a síntese de cópias extras do cromossomo que contém o alelo selvagem no fígado.",
            "d": "Porque substitui as hemácias do recém-nascido eliminando os alelos recessivos circulantes.",
            "e": "Porque vacina o lactente contra os vírus neurotrópicos que degradam as bainhas de mielina."
        },
        "gab": "A",
        "res": "A dieta com baixo teor de fenilalanina e suplementação de tirosina reduz a concentração do aminoácido a níveis seguros, evitando lesões neuronais e ilustrando como o meio modula a expressão do fenótipo."
    },
    {
        "enunciado": "A polidactilia (presença de dedos extras nas mãos ou pés) é condicionada na maioria das famílias por um alelo autossômico dominante raro. Qual fato genético esclarece por que a polidactilia não é comum na população em geral?",
        "alts": {
            "a": "Alelos dominantes são sistematicamente destruídos pela seleção natural antes da puberdade.",
            "b": "Dominância é uma propriedade de expressão bioquímica no heterozigoto, e não sinônimo de frequência populacional elevada.",
            "c": "O alelo para polidactilia depende de acasalamentos consanguíneos para ser copiado na meiose.",
            "d": "Genes dominantes só conseguem se manifestar fisicamente em indivíduos do sexo masculino.",
            "e": "A polidactilia sofre conversão para recessividade quando as pessoas usam calçados fechados."
        },
        "gab": "B",
        "res": "A dominância de um alelo não implica que ele seja comum; a frequência de um alelo na população decorre da história demográfica, mutação e seleção, e não de sua relação de dominância."
    },
    {
        "enunciado": "Em nível molecular, o gene responsável pela forma da semente de ervilha (lisa vs rugosa) codifica qual proteína enzimática descrita por geneticistas em 1990?",
        "alts": {
            "a": "A enzima ramificadora de amido 1 (SBE1), que transforma açúcares solúveis em amilopectina ramificada.",
            "b": "A catalase peroxissômica que quebra o peróxido de hidrogênio gerado na fotorrespiração vegetal.",
            "c": "A rubisco cloroplastidial que fixa dióxido de carbono na fase escura da fotossíntese foliar.",
            "d": "A enzima transcriptase reversa responsável por duplicar retrovírus no citoplasma das células cotiledonares.",
            "e": "A quitinase parietal que degrada polímeros da parede celular durante o alongamento do caule."
        },
        "gab": "A",
        "res": "O alelo selvagem R codifica a enzima ramificadora de amido 1 (SBE1); mutações inativadoras nesse gene impedem a síntese normal de amilopectina, gerando sementes rugosas."
    },
    {
        "enunciado": "Qual consequência fisiológica direta resulta da deficiência da enzima ramificadora de amido 1 (SBE1) nas sementes rugosas de ervilha (rr)?",
        "alts": {
            "a": "Ausência completa de clorofila nos tecidos cotiledonares tornando a semente translúcida.",
            "b": "Acúmulo de sacarose livre que atrai água por osmose e, ao desidratar na maturação, provoca enrugamento da casca.",
            "c": "Morte das células do embrião impedindo a germinação em qualquer tipo de substrato úmido.",
            "d": "Hipertrofia das paredes celulares lignificadas que torna a casca excessivamente espessa e dura.",
            "e": "Secreção contínua de óleos aromáticos que atraem predadores herbívoros antes da colheita."
        },
        "gab": "B",
        "res": "Sem a polimerização em amilopectina, a semente acumula sacarose livre, retendo água osmoticamente; na fase de dessecação final, a perda abrupta dessa água faz a casca murchar e enrugar."
    },
    {
        "enunciado": "No início do século XX, três cientistas publicaram estudos independentes que confirmaram os resultados de Gregor Mendel de 1866, marcando a redescoberta da genética. Quais foram esses três botânicos?",
        "alts": {
            "a": "Charles Darwin, Alfred Russel Wallace e Thomas Henry Huxley.",
            "b": "James Watson, Francis Crick e Rosalind Franklin.",
            "c": "Hugo de Vries, Carl Correns e Erich von Tschermak.",
            "d": "Louis Pasteur, Robert Koch e Alexander Fleming.",
            "e": "Walter Sutton, Theodor Boveri e Thomas Hunt Morgan."
        },
        "gab": "C",
        "res": "Em 1900, Hugo de Vries (Holanda), Carl Correns (Alemanha) e Erich von Tschermak (Áustria) obtiveram de forma autônoma os mesmos dados e redescobriram os ensaios de Mendel."
    },
    {
        "enunciado": "Por qual motivo o botânico Carl von Nägeli desestimulou Mendel ao sugerir que ele aplicasse seus experimentos em plantas do gênero Hieracium?",
        "alts": {
            "a": "Hieracium é uma planta que se reproduz frequentemente por apomixia (reprodução assexuada sem fertilização meiótica).",
            "b": "Hieracium não produz flores nem grãos de pólen em nenhuma estação do ano.",
            "c": "A planta produz toxinas letais aos pesquisadores que tocarem suas folhas frescas.",
            "d": "O genoma de Hieracium é desprovido de DNA e funciona apenas com proteínas priônicas.",
            "e": "Suas sementes demoram cem anos para germinar no solo impedindo a obtenção de dados em F2."
        },
        "gab": "A",
        "res": "Hieracium apresenta apomixia (formação de sementes sem fecundação), o que gerava resultados caóticos e aparentemente não mendelianos, frustrando os esforços de confirmação de Mendel."
    },
    {
        "enunciado": "A Teoria Cromossômica da Hereditariedade formulada por Walter Sutton e Theodor Boveri em 1902 estabeleceu que:",
        "alts": {
            "a": "Os genes são compostos exclusivamente por proteínas histonas presentes na matriz mitocondrial.",
            "b": "Os fatores hereditários mendelianos estão fisicamente localizados nos cromossomos celulares e segregam com eles na meiose.",
            "c": "A hereditariedade decorre de partículas líquidas que se misturam no plasma durante a circulação capilar.",
            "d": "O código genético varia de acordo com a temperatura ambiental em que o organismo se desenvolve.",
            "e": "Os cromossomos somáticos duplicam-se por fragmentação aleatória sem envolvimento de fusos celulares."
        },
        "gab": "B",
        "res": "Sutton e Boveri unificaram a citologia e a genética clássica ao demonstrarem o paralelismo entre o comportamento dos genes de Mendel e a segregação dos cromossomos na meiose."
    },

    # -------------------------------------------------------------------------
    # NÍVEL DIFÍCIL (Questões 41 a 60 - Com Etapa 1 e Etapa 2 obrigatórias)
    # -------------------------------------------------------------------------
    {
        "enunciado": "Um homem de visão e pigmentação normais possui um irmão com albinismo clássico (aa). Ele se casa com uma mulher fenotipicamente normal cujo pai é albino comprovado. Qual é a probabilidade exata de esse casal ter uma criança do sexo masculino e albina?",
        "alts": {
            "a": "1/24 (~4,17%).",
            "b": "1/12 (~8,33%).",
            "c": "1/8 (12,5%).",
            "d": "1/6 (~16,7%).",
            "e": "1/48 (~2,08%)."
        },
        "gab": "B",
        "res": "O cálculo exige determinar a probabilidade dos genótipos parentais e aplicar a regra da multiplicação.\n- **Etapa 1:** A mulher é filha de pai albino (aa); sendo ela normal, é obrigatoriamente heterozigota com probabilidade igual a 1. O homem tem pais normais que geraram um filho albino, indicando pais Aa x Aa; sendo ele normal, sua chance de ser heterozigoto é de 2/3.\n- **Etapa 2:** Se ambos forem Aa, a probabilidade de gerarem um filho albino (aa) é 1/4, e a probabilidade de a criança ser do sexo masculino é 1/2. Multiplicando todas as frações independentes: (2/3) x 1 x (1/4) x (1/2) = 2/24 = 1/12."
    },
    {
        "enunciado": "Em um estudo genético de aconselhamento familiar, um casal normal já possui dois filhos com fibrose cística (condição autossômica recessiva). O casal deseja ter mais dois filhos. Qual é a probabilidade exata de que ambos os futuros filhos sejam saudáveis (normais)?",
        "alts": {
            "a": "9/16 (56,25%).",
            "b": "3/16 (18,75%).",
            "c": "1/16 (6,25%).",
            "d": "3/4 (75%).",
            "e": "1/4 (25%)."
        },
        "gab": "A",
        "res": "A probabilidade de nascer uma criança normal em cada gestação é independente dos nascimentos anteriores.\n- **Etapa 1:** Como o casal já teve filhos afetados, ambos são heterozigotos comprovados (Aa x Aa); em cada nova gestação, a chance de um filho nascer saudável (AA ou Aa) é de 3/4.\n- **Etapa 2:** Para dois filhos futuros consecutivos e normais, multiplica-se a chance de cada nascimento independente: (3/4) x (3/4) = 9/16 (56,25%)."
    },
    {
        "enunciado": "Dois camundongos amarelos (AY a) foram cruzados repetidas vezes ao longo de um ano, gerando uma descendência total de 120 filhotes nascidos vivos. Quantos filhotes amarelos e quantos filhotes cinzas selvagens são esperados nessa progênie viável?",
        "alts": {
            "a": "80 camundongos amarelos e 40 camundongos cinzas.",
            "b": "90 camundongos amarelos e 30 camundongos cinzas.",
            "c": "60 camundongos amarelos e 60 camundongos cinzas.",
            "d": "100 camundongos amarelos e 20 camundongos cinzas.",
            "e": "40 camundongos amarelos e 80 camundongos cinzas."
        },
        "gab": "A",
        "res": "A homozigose dominante é letal durante a gestação uterina.\n- **Etapa 1:** O cruzamento AY a x AY a gera teoricamente 1/4 AY AY (morte no útero), 2/4 AY a (amarelos viáveis) e 1/4 aa (cinzas viáveis). Entre os sobreviventes nascidos vivos, a proporção fenotípica esperada é de 2/3 amarelos para 1/3 cinzas.\n- **Etapa 2:** Aplicando a fração de sobrevivência ao total de 120 filhotes nascidos vivos: filhotes amarelos = (2/3) x 120 = 80; filhotes cinzas = (1/3) x 120 = 40."
    },
    {
        "enunciado": "Um geneticista dispõe de uma planta de ervilha alta de genótipo desconhecido (D_). Para identificar se ela é pura (DD) ou híbrida (Dd), ele executa um cruzamento-teste. Caso a planta seja heterozigota, qual resultado fenotípico em 80 sementes descendentes confirmará essa condição?",
        "alts": {
            "a": "Aproximadamente 40 plantas altas e 40 plantas anãs (proporção 1:1).",
            "b": "Aproximadamente 60 plantas altas e 20 plantas anãs (proporção 3:1).",
            "c": "100% de plantas altas uniformes (80 plantas altas).",
            "d": "Aproximadamente 70 plantas anãs e 10 plantas altas.",
            "e": "Todas as 80 plantas com fenótipo intermediário de tamanho médio."
        },
        "gab": "A",
        "res": "O cruzamento-teste revela o genótipo através da progênie com o homozigoto recessivo.\n- **Etapa 1:** No cruzamento Dd x dd, os gametas formados pela planta heterozigota são 50% D e 50% d, enquanto o genitor recessivo fornece apenas gametas d.\n- **Etapa 2:** O encontro dos gametas resulta em 1/2 Dd (plantas altas) e 1/2 dd (plantas anãs). Em 80 descendentes, espera-se uma proporção de 1:1, correspondendo a cerca de 40 plantas altas e 40 anãs."
    },
    {
        "enunciado": "Dois adultos portadores de acondroplasia (Dd) procuram aconselhamento pré-natal. A mulher confirma gravidez de feto único viável. Qual é a probabilidade de essa criança nascer com acondroplasia (nanismo desproporcional)?",
        "alts": {
            "a": "2/3 (~66,7%).",
            "b": "1/2 (50%).",
            "c": "3/4 (75%).",
            "d": "1/4 (25%).",
            "e": "100% de probabilidade."
        },
        "gab": "A",
        "res": "A acondroplasia humana apresenta letalidade embrionária e neonatal severa na homozigose DD.\n- **Etapa 1:** O cruzamento entre heterozigotos Dd x Dd produz na fecundação 1/4 DD, 2/4 Dd e 1/4 dd. O concepto homozigoto DD morre precocemente por displasia óssea torácica grave, sendo eliminado do conjunto de nascidos viáveis.\n- **Etapa 2:** O espaço amostral de conceptos viáveis restringe-se a 3 possibilidades: duas heterozigotas Dd (anões viáveis) e uma homozigota recessiva dd (estatura normal). Logo, a chance de a criança viável ser acondroplásica é de 2/3."
    },
    {
        "enunciado": "Em uma família com histórico de fenilcetonúria (doença autossômica recessiva), uma mulher normal cujo irmão tem PKU casa-se com um homem normal sem casos conhecidos na família (homozigoto selvagem AA). Qual é o risco de esse casal gerar uma criança afetada por fenilcetonúria?",
        "alts": {
            "a": "Zero (ou virtualmente nulo, desconsiderando novas mutações).",
            "b": "1/6 (~16,7%).",
            "c": "1/12 (~8,33%).",
            "d": "1/4 (25%).",
            "e": "2/3 (~66,7%)."
        },
        "gab": "A",
        "res": "Para manifestar doença autossômica recessiva, a criança precisa herdar um alelo mutante de cada genitor.\n- **Etapa 1:** A mulher tem pais normais que geraram um filho com PKU, logo seus pais são Aa x Aa; sendo ela normal, sua chance de carregar o alelo mutante (ser Aa) é de 2/3. O homem é comprovadamente homozigoto selvagem (AA) e transmite exclusivamente alelos funcionais A em seus gametas.\n- **Etapa 2:** Qualquer concepto desse casal receberá obrigatoriamente um alelo dominante funcional A do pai (genótipos possíveis: AA ou Aa). Portanto, a chance de gerar uma criança com o fenótipo afetado da fenilcetonúria (aa) é nula."
    },
    {
        "enunciado": "Em um heredograma, um homem afetado por uma anomalia autossômica dominante rara casa-se com uma mulher normal. Sabendo que o pai do homem era afetado e sua mãe era normal, qual é a chance de o primeiro filho desse casal herdar a anomalia?",
        "alts": {
            "a": "1/2 (50%).",
            "b": "3/4 (75%).",
            "c": "1/4 (25%).",
            "d": "100%.",
            "e": "Zero."
        },
        "gab": "A",
        "res": "A análise genealógica deduz a heterozigose do genitor afetado.\n- **Etapa 1:** Por ter mãe normal (aa), o homem afetado herdou obrigatoriamente um alelo recessivo a dela, tendo genótipo heterozigoto Aa. A sua esposa é fenotipicamente normal, possuindo genótipo aa.\n- **Etapa 2:** O cruzamento entre o homem heterozigoto e a mulher recessiva (Aa x aa) gera gametas A (50%) e a (50%) do pai contra a (100%) da mãe. O produto é 1/2 Aa (afetados) e 1/2 aa (normais), conferindo 50% de chance para cada nascimento."
    },
    {
        "enunciado": "Em ervilhas, o gene R codifica a enzima ramificadora de amido 1 (SBE1), e o alelo mutante r apresenta uma inserção de transposon que anula sua atividade catalítica. Qual cascata fisiológica e biofísica justifica a perda de esfericidade e o aspecto rugoso da semente rr na dessecação?",
        "alts": {
            "a": "A ausência de SBE1 impede a síntese de amilopectina, gerando acúmulo de sacarose e excesso de água por osmose; ao secar ao sol, o volume evapora e a casca colapsa.",
            "b": "A falta de SBE1 degrada a cutícula externa impedindo a entrada de oxigênio durante a germinação embrionária.",
            "c": "O acúmulo de sacarose destrói as mitocôndrias cotiledonares inibindo a fosforilação oxidativa celular.",
            "d": "A enzima mutante sintetiza celulose em excesso que quebra a parede celular das células cotiledonares.",
            "e": "Ocorre oxidação rápida de lipídios de reserva que endurece irregularmente o albúmen seminal."
        },
        "gab": "A",
        "res": "A causa do fenótipo rugoso decorre de um mecanismo osmótico enzimático.\n- **Etapa 1:** Em homozigose mutante (rr), a inativação da enzima SBE1 impede a conversão de glicose em amilopectina; como consequência, a semente acumula grandes concentrações de sacarose livre nos tecidos cotiledonares.\n- **Etapa 2:** A alta osmolaridade atrai água para o interior da semente jovem; na fase de maturação e perda de água, a evaporação desse volume hídrico excessivo provoca o colapso estrutural mecânico e o enrugamento da casca."
    },
    {
        "enunciado": "Um casal heterozigoto para uma condição autossômica recessiva (Aa x Aa) planeja ter uma família de 3 crianças. Qual é a probabilidade exata de terem exatamente 2 filhos saudáveis e 1 filho afetado, em qualquer ordem de nascimento?",
        "alts": {
            "a": "27/64 (~42,2%).",
            "b": "9/64 (~14,1%).",
            "c": "3/64 (~4,7%).",
            "d": "1/64 (~1,6%).",
            "e": "37/64 (~57,8%)."
        },
        "gab": "A",
        "res": "O problema requer o uso da distribuição binomial para eventos independentes com ordem não fixada.\n- **Etapa 1:** Para cada filho de pais Aa x Aa, a probabilidade de nascer saudável (p) é 3/4 e a de nascer afetado (q) é 1/4. O número de maneiras de organizar 2 saudáveis e 1 afetado em 3 nascimentos é dado pela combinação C(3, 1) = 3! / (2! 1!) = 3 arranjos.\n- **Etapa 2:** Aplicando o termo binomial 3 x p^2 x q: 3 x (3/4)^2 x (1/4) = 3 x (9/16) x (1/4) = 27/64 (aproximadamente 42,19%)."
    },
    {
        "enunciado": "Ao cruzar duas linhagens puras de Pisum sativum com vagens verdes (dominante, G) e vagens amarelas (recessivo, g), obteve-se F1 100% verde. A autofecundação de F1 gerou 600 plantas em F2. Quantas plantas com vagens verdes e genótipo heterozigoto (Gg) são esperadas em F2?",
        "alts": {
            "a": "300 plantas.",
            "b": "150 plantas.",
            "c": "450 plantas.",
            "d": "200 plantas.",
            "e": "100 plantas."
        },
        "gab": "A",
        "res": "A proporção genotípica mendeliana divide os indivíduos dominantes em homozigotos e heterozigotos.\n- **Etapa 1:** A geração F2 de um cruzamento monoíbrido (Gg x Gg) apresenta a proporção genotípica clássica 1 GG : 2 Gg : 1 gg, o que equivale a 1/4 GG (25%), 2/4 ou 1/2 Gg (50%) e 1/4 gg (25%).\n- **Etapa 2:** A fração correspondente às plantas heterozigotas (Gg) é 1/2 do total. Aplicando sobre a população de 600 indivíduos: (1/2) x 600 = 300 plantas verdes heterozigotas."
    },
    {
        "enunciado": "A hipótese da herança particulada mendeliana difere fundamentalmente do modelo de mistura de fluidos porque demonstra a integridade dos fatores. Qual observação de Mendel em F2 comprovou conclusivamente essa integridade molecular dos genes?",
        "alts": {
            "a": "O reaparecimento intacto e sem alteração do fenótipo recessivo na proporção de 1 para 3 na geração F2 após ter ficado oculto em F1.",
            "b": "A formação de flores de coloração intermediária permanente em todos os descendentes de F2.",
            "c": "A destruição dos grãos de pólen recessivos durante a polinização manual em estufas fechadas.",
            "d": "A perda irreversível da capacidade de autofecundação nas plantas híbridas da geração F1.",
            "e": "O aumento gradativo da estatura das plantas geração após geração até atingirem o dobro da altura parental."
        },
        "gab": "A",
        "res": "O ressurgimento puro do traço recessivo refutou a mistura definitiva dos fluidos.\n- **Etapa 1:** Se os fatores hereditários se misturassem irreversivelmente como tintas no sangue, a cor verde que desapareceu em F1 estaria diluída e nunca mais se manifestaria com sua pureza original.\n- **Etapa 2:** O fato de 25% das sementes de F2 apresentarem o fenótipo verde perfeitamente idêntico ao da linhagem parental pura comprovou que o fator recessivo permaneceu integro e imutável durante a convivência com o alelo dominante no heterozigoto."
    },
    {
        "enunciado": "Um homem com polidactilia (condição autossômica dominante) casou-se com uma mulher de cinco dedos. O casal teve quatro filhos: os três primeiros nasceram com polidactilia e o quarto nasceu com mãos normais. Qual é o genótipo do pai e a chance de um quinto filho nascer normal?",
        "alts": {
            "a": "O pai é heterozigoto (Pp) e a probabilidade de um quinto filho nascer com mãos normais é de 1/2 (50%).",
            "b": "O pai é homozigoto (PP) e a chance de um quinto filho nascer normal é nula.",
            "c": "O pai é recessivo (pp) e a chance de o próximo filho nascer com dedos extras é de 100%.",
            "d": "O pai é heterozigoto (Pp) e a probabilidade de nascer normal decai para 1/8.",
            "e": "O genótipo paterno é impossível de determinar com apenas quatro nascimentos."
        },
        "gab": "A",
        "res": "O nascimento de filho normal revela o genótipo paterno.\n- **Etapa 1:** Como a mãe é normal (pp) e o casal gerou um quarto filho normal (pp), esse filho herdou obrigatoriamente um alelo recessivo p do pai; como o pai tem polidactilia, seu genótipo é comprovadamente heterozigoto (Pp).\n- **Etapa 2:** Para o quinto filho, sendo o cruzamento Pp x pp, a probabilidade independe dos nascimentos passados: há 1/2 (50%) de chance de transmitir o alelo P (polidactilia) e 1/2 (50%) de transmitir o alelo p (mãos normais)."
    },
    {
        "enunciado": "Um casal não consanguíneo procura serviço de genética médica porque a mulher teve um tio materno com fenilcetonúria (aa). Os pais da mulher são normais, assim como todos os familiares do homem. Supondo que a frequência de heterozigotos na população geral seja 1 em 50, qual é a probabilidade estimada de nascer um filho com PKU?",
        "alts": {
            "a": "1/600.",
            "b": "1/200.",
            "c": "1/300.",
            "d": "1/1200.",
            "e": "1/50."
        },
        "gab": "A",
        "res": "O cálculo envolve determinar a probabilidade materna através de parentesco genealógico combinada à probabilidade populacional do parceiro.\n- **Etapa 1:** Os avós maternos da mulher geraram um filho com PKU (aa), sendo portanto Aa x Aa. A mãe da mulher é normal, tendo probabilidade de 2/3 de ser heterozigota (Aa); a mulher, por sua vez, tem 1/2 de chance de herdar o alelo recessivo da mãe, totalizando P(mulher ser Aa) = (2/3) x (1/2) = 1/3.\n- **Etapa 2:** A probabilidade de o homem ser heterozigoto é a taxa populacional de 1/50. Se ambos forem heterozigotos, a probabilidade de o filho nascer com PKU (aa) é 1/4. Multiplicando as probabilidades: (1/3) x (1/50) x (1/4) = 1/600."
    },
    {
        "enunciado": "O cruzamento entre plantas de ervilha de flores púrpuras heterozigotas (Bb x Bb) gerou 400 sementes. Entre as plantas descendentes que exibem flores púrpuras, qual é o número esperado de plantas que possuem o genótipo heterozigoto (Bb)?",
        "alts": {
            "a": "200 plantas.",
            "b": "100 plantas.",
            "c": "300 plantas.",
            "d": "266 plantas.",
            "e": "133 plantas."
        },
        "gab": "A",
        "res": "O cálculo requer distinguir o total de dominantes da fração de heterozigotos esperada no espaço amostral restrito.\n- **Etapa 1:** O cruzamento Bb x Bb gera 1/4 BB (100 plantas), 2/4 Bb (200 plantas) e 1/4 bb (100 plantas brancas). O número total de plantas com flores púrpuras (fenótipo dominante) é 300 plantas (100 BB + 200 Bb).\n- **Etapa 2:** Entre essas 300 plantas púrpuras, a proporção esperada de heterozigotos é 2/3 (200 plantas Bb) e de homozigotos é 1/3 (100 plantas BB). Portanto, o número esperado de plantas heterozigotas é 200."
    },
    {
        "enunciado": "Por que a consanguinidade (casamentos entre parentes próximos como primos em primeiro grau) eleva expressivamente a frequência de crianças nascidas com doenças autossômicas recessivas raras?",
        "alts": {
            "a": "Porque parentes consanguíneos compartilham uma fração substancial de seus alelos herdados de ancestrais comuns, aumentando o risco de encontro de dois alelos mutantes idênticos.",
            "b": "Porque o parentesco induz mutações químicas espontâneas nos cromossomos sexuais femininos.",
            "c": "Porque os alelos recessivos transformam-se quimicamente em dominantes quando expostos a anticorpos familiares.",
            "d": "Porque a consanguinidade inativa os telômeros celulares acelerando o envelhecimento dos gametas.",
            "e": "Porque impede o emparelhamento dos cromossomos homólogos durante a prófase I da meiose."
        },
        "gab": "A",
        "res": "A consanguinidade aumenta a homozigose geral do genoma da prole.\n- **Etapa 1:** Alelos recessivos prejudiciais são normalmente raros na população geral, tornando muito improvável que dois indivíduos não aparentados sejam ambos portadores heterozigotos do mesmo gene defeituoso.\n- **Etapa 2:** Indivíduos consanguíneos têm ancestrais recentes compartilhados; se um desses ancestrais carregava um alelo recessivo deletério oculto, a probabilidade de ambos os primos terem herdado esse mesmo alelo é alta, elevando o risco de conceberem filhos homozigotos recessivos afetados."
    },
    {
        "enunciado": "Caso ocorra falha na disjunção meiótica de um par de cromossomos homólogos durante a Anáfase I (não disjunção meiótica), como esse erro citogenético afeta a proporção dos gametas em comparação com a Primeira Lei de Mendel normal?",
        "alts": {
            "a": "Em vez de 50% de gametas com cada alelo (n), são formados 50% de gametas com um cromossomo a mais (n+1) e 50% de gametas sem esse cromossomo (n-1).",
            "b": "Todos os quatro gametas tornam-se diploides funcionais (2n) sem alteração na expressão gênica.",
            "c": "Ocorre duplicação do número de centrômeros em todas as cromátides gerando cromossomos circulares.",
            "d": "Apenas os espermatozoides sofrem o erro, ao passo que os óvulos corrigem a aneuploidia por mitose.",
            "e": "Os alelos fundem-se em um único lócus cromossômico restaurando a proporção de 3 para 1 nos gametas."
        },
        "gab": "A",
        "res": "A não disjunção meiótica viola o princípio de segregação equilibrada dos homólogos.\n- **Etapa 1:** Na anáfase I normal, cada membro do par de homólogos migra para um polo oposto da célula, resultando em gametas haploides (n) contendo exatamente um exemplar de cada alelo.\n- **Etapa 2:** Se o par homólogo não se separa e migra unido para um dos polos, duas células-filhas receberão duas cópias do cromossomo (originando gametas n+1) e as outras duas células-filhas ficarão desprovidas dele (originando gametas n-1), gerando aneuploidias na fecundação."
    },
    {
        "enunciado": "Um geneticista cruzou sucessivamente plantas de ervilha altas heterozigotas (Dd) com plantas anãs (dd) ao longo de cinco gerações (retrocruzamentos com o genitor recessivo). Em cada geração, selecionou sempre uma planta alta para o cruzamento seguinte. Qual foi a proporção de plantas altas e anãs em cada uma dessas gerações?",
        "alts": {
            "a": "Sempre 50% de plantas altas e 50% de plantas anãs em cada geração sucessiva.",
            "b": "A proporção de plantas anãs aumentou gradativamente até atingir 100% na quinta geração.",
            "c": "A proporção de plantas altas aumentou para 75% na terceira geração e 90% na quinta.",
            "d": "Todas as gerações produziram 100% de plantas altas devido à dominância cumulativa.",
            "e": "A proporção alterou-se para 2 altas : 1 anã devido ao surgimento de alelos letais."
        },
        "gab": "A",
        "res": "A seleção do heterozigoto reinicia o cruzamento-teste a cada geração.\n- **Etapa 1:** Ao selecionar sistematicamente uma planta com fenótipo dominante resultante do cruzamento com o recessivo, o genótipo da planta selecionada é invariavelmente heterozigoto (Dd), pois ela herdou o alelo d do genitor recessivo e o alelo D da planta alta.\n- **Etapa 2:** Cruzar Dd com dd constitui o mesmo cruzamento-teste em todas as gerações; a probabilidade meiótica independe das gerações anteriores, gerando constantemente 1/2 Dd (50% altas) e 1/2 dd (50% anãs)."
    },
    {
        "enunciado": "A fenocópia é um fenômeno em que um fator ambiental induz em um indivíduo um fenótipo idêntico ao produzido por determinado genótipo mutante. Como a ingestão controlada de fenilalanina na infância demonstra que a severidade da PKU depende da interação entre o genoma e o ambiente?",
        "alts": {
            "a": "O genótipo mutante homozigoto recessivo (aa) só manifesta o fenótipo patológico de déficit cognitivo grave na presença do substrato alimentar fenilalanina.",
            "b": "A restrição nutricional converte as sequências do DNA mutante em sequências selvagens por metilação.",
            "c": "O ambiente modifica a herança tornando a fenilcetonúria uma afecção ligada ao sexo feminino.",
            "d": "A fenilalanina alimentar atua como um prião infeccioso que destrói os neurônios motores medulares.",
            "e": "A enzima ausente é sintetizada espontaneamente pelas bactérias do estômago na ausência de fenilalanina."
        },
        "gab": "A",
        "res": "A expressão fenotípica é produto da interação gene-ambiente.\n- **Etapa 1:** A criança com PKU herda a ausência da enzima PAH (genótipo recessivo aa), o que a torna vulnerável ao acúmulo de ácido fenilpirúvico caso consuma alimentos ricos em fenilalanina.\n- **Etapa 2:** Ao restringir rigorosamente o aminoácido na dieta precocemente, impede-se a síntese de metabólitos tóxicos e a lesão cerebral; o indivíduo apresenta cognição normal apesar de carregar o genótipo mutante, comprovando que o fenótipo resulta de Genótipo + Ambiente."
    },
    {
        "enunciado": "Mendel estudou também a característica posição da flor em Pisum sativum: flor axial (ao longo do caule, dominante, A) versus flor terminal (na extremidade superior do ramo, recessivo, a). Em um lote de 200 plantas obtidas pela autofecundação de híbridos F1 (Aa), quantas plantas com flores de posição terminal são esperadas?",
        "alts": {
            "a": "50 plantas.",
            "b": "150 plantas.",
            "c": "100 plantas.",
            "d": "25 plantas.",
            "e": "75 plantas."
        },
        "gab": "A",
        "res": "A característica segue a segregação monoíbrida com dominância completa.\n- **Etapa 1:** A autofecundação de plantas heterozigotas Aa x Aa produz progênie com proporção fenotípica de 3 dominantes (flores axiais, A_) para 1 recessivo (flores terminais, aa), correspondendo a 1/4 (25%) de terminais.\n- **Etapa 2:** Aplicando a fração de 1/4 sobre o total de 200 plantas cultivadas: (1/4) x 200 = 50 plantas com flores terminais."
    },
    {
        "enunciado": "Qual reflexão metodológica fundamenta o fato de as proporções 3:1 de Mendel serem denominadas 'esperadas' ou 'estatísticas', e por que pequenas amostras familiares humanas frequentemente divergem dessa proporção exata?",
        "alts": {
            "a": "A segregação dos alelos e a fertilização são processos probabilísticos regidos pelo acaso; pequenas amostras sofrem flutuações amostrais casuais, enquanto grandes números convergem para a média teórica.",
            "b": "A meiose humana não segue as leis da física e os cromossomos unem-se aleatoriamente a cada parto.",
            "c": "A espécie humana não possui genes com relações de dominância ou recessividade em nenhum cromossomo.",
            "d": "O espermatozoide escolhe deliberadamente qual óvulo fecundar de acordo com a temperatura corpórea.",
            "e": "As ervilhas de Mendel possuíam quatro cromossomos sexuais que impediam erros de contagem estatística."
        },
        "gab": "A",
        "res": "A convergência para a proporção teórica depende da lei dos grandes números.\n- **Etapa 1:** A separação meiótica dos alelos e a fusão de gametas são eventos probabilísticos equivalentes a lançamentos de moedas; em uma família de quatro filhos, nascerem quatro normais ou quatro afetados é estatisticamente possível devido à baixa amostragem.\n- **Etapa 2:** Mendel obteve proporções extremamente próximas a 3:1 (como 6.022 amarelas para 2.001 verdes) porque analisou milhares de sementes, demonstrando que a robustez dos modelos genéticos requer amplos universos amostrais."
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
    linhas.append('objeto_de_conhecimento: "Genética I: As Bases da Hereditariedade, Experimentos de Gregor Mendel, Primeira Lei da Segregação, Probabilidade Genética e Heredogramas"')
    linhas.append('ebook_fonte: "em-bio-c41-obj1-genetica-mendel-primeira-lei.md"')
    linhas.append('habilidades: "EM13CNT202, EM13CNT208"')
    linhas.append('total_exercicios: 60')
    linhas.append('distribuicao:')
    linhas.append('  basico: 20')
    linhas.append('  intermediario: 20')
    linhas.append('  dificil: 20')
    linhas.append("---")
    linhas.append("")
    linhas.append("# Lista de Exercícios: Genética I — Bases da Hereditariedade e a Primeira Lei de Mendel")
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

        linhas.append(f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: {dif} | objeto: genetica-mendel-primeira-lei -->")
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
    linhas.append("1. BHATTACHARYYA, Madan K. et al. The wrinkled-seed character of Mendel's peas involves an insertion of a transposon-like element in the gene encoding starch-branching enzyme. *Cell*, v. 60, n. 1, p. 115-122, 1990.")
    linhas.append("2. BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.")
    linhas.append("3. GRIFFITHS, Anthony J. F. et al. *Introdução à Genética*. 11. ed. Rio de Janeiro: Guanabara Koogan, 2016.")
    linhas.append("4. KLUG, William S. et al. *Conceitos de Genética*. 11. ed. Porto Alegre: Artmed, 2020.")
    linhas.append("5. MENDEL, Gregor. Experiments in plant hybridization. *Verhandlungen des naturforschenden Vereines in Brünn*, v. 4, p. 3-47, 1866.")
    linhas.append("6. NUSSBAUM, Robert L.; MCINNES, Roderick R.; WILLARD, Huntington F. *Thompson & Thompson: Genética Médica*. 8. ed. Rio de Janeiro: Elsevier, 2016.")

    return "\n".join(linhas)

if __name__ == "__main__":
    caminho_base = os.path.dirname(os.path.abspath(__file__))
    draft_path = os.path.join(caminho_base, "temp_draft_bio_em_c41.md")
    dest_path = os.path.join(
        caminho_base,
        "content", "medio", "volume-unico", "biologia",
        "cap-41-genetica-mendel-primeira-lei", "ebooks",
        "em-bio-c41-obj1-genetica-mendel-primeira-lei-exercicios.md"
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
        print("[SUCESSO] Capítulo 41 homologado com Exit Code 0!")
    else:
        print(f"[FALHA] Validador retornou código {res.returncode}")
        sys.exit(res.returncode)

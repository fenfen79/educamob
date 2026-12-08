# -*- coding: utf-8 -*-
"""
Script de Recalibração Pedagógica - Biologia Ensino Médio
Capítulo 41: Genética I - As Bases da Hereditariedade e a Primeira Lei de Mendel
Adequação rigorosa à faixa etária de 15 a 17 anos (Padrão ENEM / Vestibulares).
Balanceamento perfeito: 12 A, 12 B, 12 C, 12 D, 12 E (ciclo A-B-C-D-E).
"""

import sys
import os
import subprocess

raw_questoes = [
    # =========================================================================
    # NÍVEL BÁSICO (Questões 1 a 20) — TEM QUE SER FÁCIL (1 passo cognitivo)
    # =========================================================================
    {
        "enunciado": "Qual planta foi escolhida por Gregor Mendel em seus célebres experimentos pioneiros sobre hereditariedade?",
        "correta": "Ervilha-de-cheiro (Pisum sativum), por ter cultivo fácil, ciclo de vida curto e flores autofecundáveis.",
        "distratores": [
            "Milho híbrido (Zea mays), por apresentar sementes de apenas uma única cor uniforme.",
            "Mosca-das-frutas (Drosophila melanogaster), por possuir asas transparentes e olhos azuis.",
            "Feijão-comum (Phaseolus vulgaris), por não conseguir realizar reprodução sexuada.",
            "Girassol (Helianthus annuus), por apresentar flores unissexuadas polinizadas por morcegos."
        ],
        "res": "Mendel escolheu a ervilha-de-cheiro (Pisum sativum) devido à facilidade de cultivo em canteiros, ciclo de vida curto, características contrastantes bem definidas e flores com pétalas fechadas que facilitam a autofecundação."
    },
    {
        "enunciado": "A Primeira Lei de Mendel, também denominada Lei da Segregação dos Fatores, estabelece que:",
        "correta": "Cada caráter é condicionado por um par de fatores que se separam na formação dos gametas.",
        "distratores": [
            "Os caracteres hereditários se misturam no sangue de modo irreversível como tintas coloridas.",
            "Todos os genes do organismo são transmitidos em bloco através de um único cromossomo celular.",
            "Os fatores dominantes destroem os alelos recessivos no interior dos óvulos fecundados.",
            "As características adquiridas em vida pelos pais são transmitidas integralmente aos filhos."
        ],
        "res": "A Primeira Lei afirma que cada característica biológica é determinada por um par de fatores (genes alelos) que se segregam (separam) na formação dos gametas, indo apenas um fator para cada gameta."
    },
    {
        "enunciado": "Em genética, como é denominado o conjunto total de genes herdados por um indivíduo de seus genitores?",
        "correta": "Genótipo.",
        "distratores": [
            "Fenótipo.",
            "Cariótipo.",
            "Centrômero.",
            "Ribossomo."
        ],
        "res": "Genótipo refere-se à composição genética e aos alelos que o organismo herda de seus pais (por exemplo, AA, Aa ou aa)."
    },
    {
        "enunciado": "As manifestações observáveis ou mensuráveis das características de um ser vivo (como a cor das flores) constituem o:",
        "correta": "Fenótipo, que resulta da interação entre o genótipo e a influência do meio ambiente.",
        "distratores": [
            "Genótipo puro, que nunca sofre alteração após a ocorrência da fecundação celular.",
            "Genoma mitocondrial, que determina exclusivamente a cor dos olhos nos animais.",
            "Lócus cromossômico, que abriga unicamente moléculas de RNA mensageiro maduro.",
            "Cariótipo esquelético, formado por sais de fósforo depositados nos ossos longos."
        ],
        "res": "O fenótipo é a expressão observável de um traço morfológico ou fisiológico, determinado pelo genótipo em constante interação com o meio ambiente ($Fenótipo = Genótipo + Ambiente$)."
    },
    {
        "enunciado": "Um organismo que possui dois alelos idênticos para determinado gene em seus cromossomos homólogos (como AA ou aa) é chamado de:",
        "correta": "Homozigoto (ou linhagem pura).",
        "distratores": [
            "Heterozigoto (ou híbrido).",
            "Hemizigoto diploide.",
            "Poliploide mutante.",
            "Gameta recessivo."
        ],
        "res": "Indivíduos homozigotos apresentam alelos iguais para determinado lócus gênico (AA: homozigoto dominante; aa: homozigoto recessivo)."
    },
    {
        "enunciado": "No estudo das linhagens híbridas mendelianas, como é classificado o genótipo que abriga alelos distintos (Aa) para o mesmo caráter biológico?",
        "correta": "Heterozigoto (ou híbrido).",
        "distratores": [
            "Homozigoto dominante puro.",
            "Homozigoto recessivo letal.",
            "Indivíduo haploide assexuado.",
            "Cariótipo aneuploide estéril."
        ],
        "res": "Indivíduos heterozigotos possuem dois alelos distintos em um determinado lócus (como Aa), sendo também conhecidos classicamente como híbridos."
    },
    {
        "enunciado": "Em genética clássica, um alelo é classificado como recessivo quando:",
        "correta": "Manifesta seu efeito fenotípico apenas quando presente em dose dupla (homozigose, aa).",
        "distratores": [
            "Expressa seu fenótipo mesmo quando presente em dose simples em indivíduos heterozigotos.",
            "Destrói o cromossomo homólogo vizinho durante a prófase da primeira divisão meiótica.",
            "É eliminado espontaneamente na urina dos indivíduos do sexo masculino em cada geração.",
            "Nunca consegue ser transmitido de pais para filhos em nenhuma espécie animal ou vegetal."
        ],
        "res": "O alelo recessivo é aquele que só expressa sua característica fenotípica quando não está na presença de um alelo dominante, isto é, em condição homozigota (aa)."
    },
    {
        "enunciado": "Ao cruzar linhagens puras de ervilhas de sementes amarelas (dominantes, VV) com ervilhas de sementes verdes (recessivas, vv), a geração F1 é composta por:",
        "correta": "100% de plantas com sementes amarelas e genótipo heterozigoto (Vv).",
        "distratores": [
            "50% de plantas de sementes amarelas e 50% de plantas de sementes verdes puras.",
            "75% de plantas de sementes verdes e 25% de plantas de sementes amarelas puras.",
            "100% de plantas com sementes verdes de genótipo homozigoto recessivo (vv).",
            "100% de plantas com sementes de cor rajada mesclando listras amarelas e verdes."
        ],
        "res": "No cruzamento $VV \times vv$, todos os descendentes herdam o alelo V do genitor dominante e o alelo v do genitor recessivo, formando uma geração F1 100% heterozigota (Vv) e fenotipicamente amarela."
    },
    {
        "enunciado": "Quando Mendel promoveu a autofecundação dos híbridos da geração F1 (Vv x Vv), qual proporção FENOTÍPICA obteve na geração F2?",
        "correta": "3 plantas de sementes amarelas para 1 planta de sementes verdes (3:1).",
        "distratores": [
            "1 planta de sementes amarelas para 1 planta de sementes verdes (1:1).",
            "1 amarela para 2 rajadas para 1 verde (1:2:1).",
            "9 amarelas para 3 rajadas para 3 claras para 1 verde (9:3:3:1).",
            "4 plantas amarelas sem nenhuma semente verde presente na prole (4:0)."
        ],
        "res": "A autofecundação de heterozigotos ($Vv \times Vv$) gera uma proporção fenotípica clássica de 3 dominantes (amarelas) para 1 recessiva (verde), isto é, 75% amarelas e 25% verdes."
    },
    {
        "enunciado": "No diagrama do quadro de Punnett para o cruzamento monoíbrido (Vv x Vv), qual é a relação numérica entre as classes de genótipos (homozigotos e heterozigotos) produzidas?",
        "correta": "1 VV : 2 Vv : 1 vv (25% homozigoto dominante, 50% heterozigoto e 25% homozigoto recessivo).",
        "distratores": [
            "3 VV : 1 vv sem a ocorrência de nenhum descendente heterozigoto na prole obtida.",
            "1 VV : 1 Vv : 1 vv : 1 vvv distribuídos em frações perfeitamente iguais de 25%.",
            "100% de indivíduos heterozigotos idênticos aos genitores da primeira geração F1.",
            "2 VV : 2 vv com ausência completa de indivíduos portadores do alelo recessivo."
        ],
        "res": "O quadro de Punnett do cruzamento $Vv \\times Vv$ resulta em 1/4 VV (25%), 2/4 ou 1/2 Vv (50%) e 1/4 vv (25%), correspondendo à proporção genotípica 1:2:1."
    },
    {
        "enunciado": "Qual é a base celular e citológica da Primeira Lei de Mendel observada durante as etapas da meiose?",
        "correta": "A separação física dos cromossomos homólogos durante a Anáfase I da divisão meiótica.",
        "distratores": [
            "A duplicação semiconservativa das fitas de DNA na fase S da interfase celular.",
            "A divisão longitudinal dos centrômeros e das cromátides-irmãs na Anáfase II.",
            "A formação das fibras do fuso mitótico a partir dos centríolos na prófase da mitose.",
            "A condensação progressiva da cromatina em heterocromatina inativa no telófase."
        ],
        "res": "A separação dos fatores de Mendel corresponde biologicamente à disjunção dos cromossomos homólogos na Anáfase I da meiose, segregando os alelos materno e paterno para células-filhas distintas."
    },
    {
        "enunciado": "Em humanos, o albinismo oculocutâneo clássico é determinado por um alelo autossômico recessivo (a). Qual é o genótipo obrigatório de uma pessoa albina?",
        "correta": "aa (homozigoto recessivo).",
        "distratores": [
            "AA (homozigoto dominante).",
            "Aa (heterozigoto portador).",
            "A_ (genótipo indeterminado).",
            "XY (cromossomos sexuais masculinos)."
        ],
        "res": "Por ser uma condição autossômica recessiva, a ausência de pigmentação da pele, cabelos e olhos exige que o indivíduo herde duas cópias do alelo recessivo, possuindo genótipo aa."
    },
    {
        "enunciado": "Para descobrir se uma cobaia preta (fenótipo dominante, B_) é homozigota (BB) ou heterozigota (Bb), realiza-se o cruzamento-teste, que consiste em cruzá-la com:",
        "correta": "Um indivíduo de fenótipo recessivo (homozigoto recessivo, bb).",
        "distratores": [
            "Outro indivíduo de fenótipo preto de genótipo sabidamente homozigoto dominante (BB).",
            "Uma cobaia cinza híbrida de linhagem desconhecida obtida de outro bioterio.",
            "Qualquer animal da mesma espécie independentemente de sua cor de pelagem.",
            "Um indivíduo de espécie diferente para forçar o surgimento de mutações pontuais."
        ],
        "res": "O cruzamento-teste (ou teste-cross) consiste em cruzar o indivíduo de genótipo duvidoso com o homozigoto recessivo (bb). A presença de descendentes brancos revela que o genitor testado é heterozigoto."
    },
    {
        "enunciado": "Em heredogramas (árvores genealógicas), qual é a convenção universal adotada para representar indivíduos do sexo masculino e feminino, respectivamente?",
        "correta": "Quadrado para homem e círculo para mulher.",
        "distratores": [
            "Círculo para homem e quadrado para mulher.",
            "Triângulo para homem e losango para mulher.",
            "Estrela para homem e cruz para mulher.",
            "Linha horizontal para homem e linha vertical para mulher."
        ],
        "res": "Na simbologia internacional de heredogramas genéticos, quadrados representam pessoas do sexo masculino e círculos representam pessoas do sexo feminino."
    },
    {
        "enunciado": "Em uma genealogia, como são representados graficamente os indivíduos que manifestam a anomalia ou característica genética em estudo?",
        "correta": "Por símbolos com preenchimento escuro (hachurados ou pintados).",
        "distratores": [
            "Por símbolos vazios sem qualquer preenchimento interno.",
            "Por linhas onduladas pontilhadas abaixo dos nomes.",
            "Por números romanos maiúsculos colocados entre parênteses.",
            "Por pontos de interrogação posicionados acima dos símbolos."
        ],
        "res": "Símbolos pintados ou preenchidos identificam os indivíduos afetados pela característica biológica analisada no heredograma."
    },
    {
        "enunciado": "Quando um casal de indivíduos fenotipicamente normais gera uma criança afetada por uma anomalia genética, o que se pode concluir com certeza?",
        "correta": "A anomalia é determinada por um alelo recessivo e ambos os pais são heterozigotos portadores (Aa).",
        "distratores": [
            "A anomalia é necessariamente dominante e herdada exclusivamente da mãe biológica.",
            "A criança não herdou genes dos pais, tendo sofrido mutações em todos os seus cromossomos.",
            "Apenas o pai biológico transmitiu material genético para a formação daquele descendente.",
            "A mãe é homozigota dominante e o pai é homozigoto recessivo para aquele mesmo lócus."
        ],
        "res": "A regra de ouro dos heredogramas estabelece: se pais com mesmo fenótipo geram um filho com fenótipo diferente, a característica do filho é obrigatoriamente recessiva e os pais são heterozigotos (Aa x Aa -> aa)."
    },
    {
        "enunciado": "Em humanos, se um homem e uma mulher são portadores sadios do alelo para albinismo (Aa x Aa), qual é a chance percentual de gerarem uma criança com ausência total de melanina (aa)?",
        "correta": "1/4 (ou 25%).",
        "distratores": [
            "1/2 (ou 50%).",
            "3/4 (ou 75%).",
            "1/8 (ou 12,5%).",
            "zero (ou 0%)."
        ],
        "res": "Do cruzamento entre dois heterozigotos ($Aa \\times Aa$), os genótipos possíveis são 1/4 AA, 1/2 Aa e 1/4 aa. Portanto, a chance de nascer uma criança albina (aa) é de 1/4 (25%)."
    },
    {
        "enunciado": "Em um heredograma, o casamento entre parentes biológicos próximos (como primos de primeiro grau) é representado graficamente por:",
        "correta": "Duas linhas horizontais paralelas unindo o casal consanguíneo.",
        "distratores": [
            "Uma linha vertical tracejada cruzando os genitores.",
            "Um círculo duplo ao redor de ambos os indivíduos.",
            "Uma seta diagonal apontando para os avós maternos.",
            "Um quadrado desenhado no interior do círculo feminino."
        ],
        "res": "A consanguinidade é representada em genealogias genéticas por um traço duplo horizontal ligando o homem e a mulher."
    },
    {
        "enunciado": "Um indivíduo heterozigoto (Aa) produz gametas contendo quais alelos e em quais proporções relativas segundo a segregação mendeliana?",
        "correta": "50% de gametas portadores do alelo A e 50% de gametas portadores do alelo a.",
        "distratores": [
            "100% de gametas contendo simultaneamente ambos os alelos unidos (Aa).",
            "75% de gametas contendo o alelo A e 25% de gametas contendo o alelo a.",
            "100% de gametas contendo unicamente o alelo recessivo por inativação celular.",
            "90% de gametas sem qualquer alelo devido à fragmentação cromossômica natural."
        ],
        "res": "A segregação dos cromossomos homólogos na meiose garante que os alelos se separem em proporções iguais: metade dos gametas recebe o alelo A (50%) e a outra metade recebe o alelo a (50%)."
    },
    {
        "enunciado": "A acondroplasia humana clássica é uma forma de nanismo causada por um alelo autossômico dominante (D). Indivíduos de estatura normal possuem genótipo:",
        "correta": "dd (homozigoto recessivo).",
        "distratores": [
            "DD (homozigoto dominante letal).",
            "Dd (heterozigoto acondroplásico).",
            "D_ (portador do alelo mutante).",
            "XYD (ligado ao cromossomo sexual)."
        ],
        "res": "Como a acondroplasia é condicionada por um alelo dominante (D), indivíduos com estatura comum não possuem o alelo mutante, sendo homozigotos recessivos (dd)."
    },

    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40) — DIFICULDADE MÉDIA (2 passos)
    # =========================================================================
    {
        "enunciado": "Em genética de probabilidade, quando dois eventos biológicos são independentes, a probabilidade de ambos ocorrerem em conjunto é calculada por:",
        "correta": "Multiplicação das probabilidades individuais de cada evento (Regra do 'E').",
        "distratores": [
            "Soma simples das probabilidades de cada evento isolado (Regra do 'OU').",
            "Subtração da probabilidade menor a partir da probabilidade maior obtida.",
            "Divisão da chance do evento recessivo pela chance do evento dominante.",
            "Média aritmética das probabilidades elevadas ao cubo no quadro de Punnett."
        ],
        "res": "A regra da multiplicação (Regra do 'E') estabelece que a probabilidade da ocorrência simultânea de dois ou mais eventos independentes é igual ao produto de suas probabilidades isoladas ($P(A \text{ e } B) = P(A) \times P(B)$)."
    },
    {
        "enunciado": "A Regra do 'OU' (regra da adição) é aplicada na análise genética para calcular a probabilidade quando os eventos considerados são:",
        "correta": "Mutuamente exclusivos, de modo que a ocorrência de um inviabiliza a ocorrência do outro.",
        "distratores": [
            "Obrigatoriamente simultâneos ocorrendo no interior do mesmo gameta haploide.",
            "Determinados exclusivamente por genes localizados no cromossomo sexual Y.",
            "Causados por anomalias cromossômicas numéricas como as trissomias celulares.",
            "Incapazes de sofrer separação meiótica durante a metáfase da segunda divisão."
        ],
        "res": "A regra da adição é utilizada quando dois eventos são mutuamente exclusivos (isto é, não podem acontecer ao mesmo tempo): $P(A \text{ ou } B) = P(A) + P(B)$."
    },
    {
        "enunciado": "Ao associar a segregação do albinismo (Aa x Aa) com a determinação sexual cromossômica, qual é a chance matemática de nascer uma menina fenotipicamente albina?",
        "correta": "1/8 (ou 12,5%), pois $P(\text{menina}) = 1/2$ e $P(\text{albina}) = 1/4$, resultando em $1/2 \times 1/4 = 1/8$.",
        "distratores": [
            "1/4 (ou 25%), pois o sexo da criança não interfere em nenhuma probabilidade genética.",
            "1/2 (ou 50%), pois a chance de ser do sexo feminino anula a segregação mendeliana.",
            "3/8 (ou 37,5%), somando a chance de ter alelo recessivo com o sexo do bebê.",
            "1/16 (ou 6,25%), elevando ao quadrado a probabilidade de homozigose recessiva."
        ],
        "res": "Os eventos são independentes: a probabilidade de o bebê ser do sexo feminino é 1/2 e a probabilidade de herdar albinismo (aa) de pais heterozigotos é 1/4. Pelo princípio multiplicativo: $1/2 \times 1/4 = 1/8$ (12,5%)."
    },
    {
        "enunciado": "Sabendo que a herança genética obedece a eventos probabilísticos independentes, se um casal portador já teve uma criança com fibrose cística recessiva, qual é a probabilidade para a próxima gestação?",
        "correta": "1/4 (ou 25%), pois cada fecundação é um evento independente sem influência dos nascimentos anteriores.",
        "distratores": [
            "Zero, pois o casal já atingiu a cota de 1 filho afetado para cada 4 descendentes previstos.",
            "1/2 (ou 50%), pois a presença do primeiro filho afetado altera o genótipo dos genitores.",
            "3/4 (ou 75%), pois os espermatozoides passam a carregar mais alelos mutantes.",
            "1/16 (ou 6,25%), multiplicando as probabilidades dos dois nascimentos sucessivos."
        ],
        "res": "Em genética, fecundações sucessivas são eventos independentes: cada gravidez é uma nova combinação meiótica independente com 1/4 de probabilidade para homozigose recessiva (aa)."
    },
    {
        "enunciado": "Um casal normal tem um filho com albinismo (aa). O casal tem agora uma filha com pigmentação de pele normal. A probabilidade de essa filha ser heterozigota (Aa) é:",
        "correta": "2/3 (ou aproximadamente 66,7%), pois o fenótipo normal exclui a possibilidade do genótipo aa.",
        "distratores": [
            "1/2 (ou 50%), considerando a proporção clássica de 2 heterozigotos em 4 possíveis.",
            "1/4 (ou 25%), correspondendo à fração de heterozigotos obtida no quadro de Punnett.",
            "3/4 (ou 75%), somando a totalidade de indivíduos que possuem ao menos um alelo A.",
            "100%, pois filhas de casais heterozigotos são sempre portadoras obrigatórias do traço."
        ],
        "res": "Trata-se de probabilidade condicional: como já sabemos que a menina é fenotipicamente normal, descartamos o genótipo aa do total de 4 possibilidades. Restam 3 possibilidades normais (1 AA e 2 Aa). Dentre essas, a chance de ser heterozigota é de 2/3."
    },
    {
        "enunciado": "Em ervilhas, caule alto é dominante (T) sobre caule anão (t). Uma planta alta cruzada com uma planta anã gerou 48 descendentes altos e 52 anões. O genótipo da planta alta era:",
        "correta": "Tt (heterozigoto), pois a proporção obtida foi de aproximadamente 1:1, característica do cruzamento-teste de híbridos.",
        "distratores": [
            "TT (homozigoto dominante), que gera proporções balanceadas em cruzamentos com plantas anãs.",
            "tt (homozigoto recessivo), que sofreu reversão fenotípica por influência da umidade do solo.",
            "TTt (trissômico triploide), incapaz de sofrer separação meiótica durante a fecundação.",
            "Indeterminado, sendo impossível deduzir genótipos sem realizar sequenciamento genômico."
        ],
        "res": "O cruzamento $Tt \times tt$ gera 50% Tt (altos) e 50% tt (anões), proporção 1:1 compatível com os 48 altos e 52 anões obtidos. Se a planta fosse TT, 100% da prole seria alta."
    },
    {
        "enunciado": "Em camundongos, o alelo mutante Y condiciona pelagem amarela e é dominante sobre o alelo selvagem y (pelagem cinza). No entanto, o genótipo YY é letal no desenvolvimento embrionário. Do cruzamento entre dois camundongos amarelos (Yy x Yy), qual proporção fenotípica é esperada entre os filhotes viáveis ao nascer?",
        "correta": "2 amarelos : 1 cinza (2/3 amarelos e 1/3 cinzas).",
        "distratores": [
            "3 amarelos : 1 cinza (3/4 amarelos e 1/4 cinzas).",
            "1 amarelo : 2 cinzas : 1 branco (1:2:1).",
            "1 amarelo : 1 cinza (50% amarelos e 50% cinzas).",
            "100% de camundongos amarelos sem nenhum cinza."
        ],
        "res": "O cruzamento $Yy \times Yy$ produz: 1/4 YY (morre no útero), 2/4 Yy (amarelos) e 1/4 yy (cinzas). Entre os animais viáveis que nascem, a proporção é de 2/3 amarelos (Yy) para 1/3 cinza (yy), isto é, 2:1."
    },
    {
        "enunciado": "Dois indivíduos com acondroplasia (nanismo por alelo dominante D, onde o genótipo DD é letal no embrião) casam-se e esperam um filho viável. Qual é a chance de a criança ter acondroplasia?",
        "correta": "2/3 (ou cerca de 66,7%), pois o genótipo DD não sobrevive e a prole viável é formada por 2 Dd : 1 dd.",
        "distratores": [
            "3/4 (ou 75%), aplicando a proporção mendeliana padrão sem considerar a letalidade do gene.",
            "1/2 (ou 50%), pois um dos alelos dominantes é eliminado pelo organismo materno.",
            "1/4 (ou 25%), correspondendo à fração de heterozigotos viáveis entre os recém-nascidos.",
            "100%, pois o alelo dominante sempre se manifesta em todos os filhos de pais afetados."
        ],
        "res": "O cruzamento $Dd \times Dd$ produz 1 DD (letal), 2 Dd (acondroplásicos) e 1 dd (estatura comum). Descartando o embrião inviável (DD), entre os nascidos vivos a chance de ter acondroplasia (Dd) é de 2 em 3 (2/3)."
    },
    {
        "enunciado": "A fenilcetonúria (PKU) é uma doença metabólica autossômica recessiva (aa). Pais heterozigotos normais (Aa x Aa) têm gêmeos dizigóticos (bivitelinos). A chance de ambos apresentarem PKU é:",
        "correta": "1/16 (ou 6,25%), pois cada gêmeo dizigótico resulta de fecundação independente com probabilidade 1/4.",
        "distratores": [
            "1/4 (ou 25%), pois gêmeos sempre compartilham o mesmo genótipo por terem nascido no mesmo parto.",
            "1/2 (ou 50%), somando a probabilidade de homozigose recessiva de cada um dos dois fetos.",
            "1/8 (ou 12,5%), multiplicando a chance do primeiro pela probabilidade do sexo masculino.",
            "Zero, pois doenças recessivas raras não podem se repetir no mesmo nascimento materno."
        ],
        "res": "Gêmeos dizigóticos (fraternos) derivam de dois óvulos distintos fecundados por dois espermatozoides distintos, sendo geneticamente eventos independentes. Assim: $P(\text{ambos PKU}) = 1/4 \times 1/4 = 1/16$."
    },
    {
        "enunciado": "Se o casal do caso anterior tivesse gêmeos monozigóticos (univitelinos), qual seria a probabilidade de ambos apresentarem PKU?",
        "correta": "1/4 (ou 25%), pois gêmeos univitelinos compartilham o mesmo patrimônio genético original.",
        "distratores": [
            "1/16 (ou 6,25%), calculando o produto de duas fecundações meióticas separadas no tempo.",
            "1/2 (ou 50%), pois a divisão do blastocisto duplica a chance de mutações gênicas recessivas.",
            "3/4 (ou 75%), somando as frações fenotípicas dos descendentes viáveis do cruzamento.",
            "100%, pois gêmeos monozigóticos desenvolvem obrigatoriamente anomalias congênitas."
        ],
        "res": "Gêmeos monozigóticos são formados a partir de um único zigoto que se clivou; logo, são geneticamente idênticos. A probabilidade de o zigoto ser afetado (aa) é de 1/4; se o primeiro for afetado, o segundo obrigatoriamente também será."
    },
    {
        "enunciado": "A hipótese da herança por mistura (blending inheritance), aceita antes de Mendel, previa que o cruzamento de plantas altas com anãs produziria plantas médias para sempre. Por que os resultados de Mendel refutaram esse modelo?",
        "correta": "Porque as plantas anãs puras reapareceram intactas na geração F2 na proporção de 1 para cada 3 altas.",
        "distratores": [
            "Porque todas as plantas da geração F1 nasceram com flores rajadas em formato intermediário.",
            "Porque os fatores hereditários foram completamente destruídos pelo calor durante o verão.",
            "Porque as sementes da geração parental se fundiram quimicamente no interior do estigma.",
            "Porque o solo do mosteiro continha compostos que impediam a mistura de fluidos nutritivos."
        ],
        "res": "A reemergência integral do fenótipo recessivo puro (anão) na geração F2, sem qualquer atenuação ou mistura na presença do alelo dominante em F1, comprovou a natureza particulada e estável dos genes."
    },
    {
        "enunciado": "Um homem com miopia (caráter autossômico recessivo, mm) casa-se com uma mulher de visão normal. Sabendo que o pai da mulher era míope (mm), a chance de o casal ter um filho com miopia é:",
        "correta": "1/2 (ou 50%), pois a mulher é obrigatoriamente heterozigota (Mm) por ter recebido um alelo m do pai.",
        "distratores": [
            "1/4 (ou 25%), aplicando a proporção fenotípica clássica entre dois indivíduos heterozigotos.",
            "3/4 (ou 75%), pois o homem já é míope e transfere o alelo recessivo para todos os espermatozoides.",
            "Zero, pois mães de visão normal sempre anulam os alelos recessivos trazidos pelo pai.",
            "100%, pois o pai é homozigoto e a mãe possui histórico familiar comprovado de miopia."
        ],
        "res": "A mulher tem visão normal mas seu pai era míope (mm); portanto, ela herdou obrigatoriamente o alelo m, sendo heterozigota (Mm). O marido é míope (mm). Do cruzamento $Mm \times mm$, espera-se 50% Mm (visão normal) e 50% mm (míopes)."
    },
    {
        "enunciado": "Em coelhos, a cor da pelagem preta é condicionada por um alelo dominante B e a branca pelo alelo recessivo b. Um criador cruzou um macho preto com várias fêmeas brancas (bb) e obteve 40 filhotes pretos e nenhum branco. O genótipo mais provável do macho é:",
        "correta": "BB (homozigoto dominante), pois a ausência de descendentes brancos em 40 filhotes indica que ele só produz gametas B.",
        "distratores": [
            "Bb (heterozigoto), pois em cruzamentos-teste é comum que apenas alelos dominantes sobrevivam.",
            "bb (homozigoto recessivo), que sofreu mutação corporal nos folículos pilosos da pele.",
            "Bb com dominância incompleta, que gerou indivíduos acinzentados classificados como pretos.",
            "Indeterminado, sendo estatisticamente impossível inferir pureza genética com menos de 1.000 filhotes."
        ],
        "res": "Se o macho fosse heterozigoto (Bb), a chance de cada filhote ser preto seria 1/2. A chance de ter 40 filhotes pretos consecutivos seria $(1/2)^{40}$, um evento probabilístico quase nulo. Logo, ele é praticamente com certeza BB."
    },
    {
        "enunciado": "Em uma maternidade, um bebê com albinismo nasceu de pais normais. O pai questiona a paternidade biológica alegando que ninguém em sua família é albino. O aconselhamento genético deve esclarecer que:",
        "correta": "O albinismo é recessivo e o alelo pode ser transmitido silenciosamente em heterozigose por várias gerações familiares.",
        "distratores": [
            "O albinismo só pode ser transmitido pela via materna através do DNA mitocondrial dos óvulos.",
            "A suspeita do pai é cientificamente correta, pois anomalias genéticas exigem pais afetados diretos.",
            "A mãe biológica necessariamente sofreu mutações induzidas por alimentação rica em carboidratos.",
            "O nascimento de criança albina comprova que o pai biológico possui sangue de tipo incompatível."
        ],
        "res": "Alelos autossômicos recessivos trafegam por gerações inteiras em indivíduos heterozigotos portadores (assintomáticos). O nascimento de um filho albino (aa) revela apenas que ambos os genitores são portadores do alelo (Aa)."
    },
    {
        "enunciado": "Por que o casamento consanguíneo entre parentes de primeiro grau eleva expressivamente o risco de nascimento de crianças com doenças genéticas recessivas raras?",
        "correta": "Porque parentes próximos têm maior probabilidade de compartilhar alelos recessivos raros herdados de ancestrais comuns.",
        "distratores": [
            "Porque o parentesco biológico induz a taxa de mutação do DNA a subir mais de dez mil vezes.",
            "Porque os cromossomos homólogos se fundem irreversivelmente impedindo o término da meiose celular.",
            "Porque os anticorpos maternos atacam os espermatozoides de homens com o mesmo sobrenome civil.",
            "Porque o cruzamento entre parentes elimina totalmente os alelos dominantes do patrimônio da espécie."
        ],
        "res": "Parentes biológicos compartilham frações substanciais de seu genoma herdadas de um ancestral comum. Isso eleva muito a chance de ambos serem heterozigotos para o mesmo alelo recessivo raro, propiciando a homozigose (aa) na prole."
    },
    {
        "enunciado": "Considere o cruzamento entre dois indivíduos heterozigotos para um gene com dominância completa (Aa x Aa). Qual é a probabilidade de um descendente escolhido ao acaso ser homozigoto (dominante OU recessivo)?",
        "correta": "1/2 (ou 50%), somando a probabilidade de ser AA (1/4) com a probabilidade de ser aa (1/4).",
        "distratores": [
            "1/4 (ou 25%), considerando exclusivamente a formação de descendentes homozigotos dominantes.",
            "3/4 (ou 75%), somando a probabilidade de todos os indivíduos com fenótipo dominante na prole.",
            "1/8 (ou 12,5%), multiplicando as chances de homozigose pelas frações meióticas dos gametas.",
            "100%, pois todo cruzamento mendeliano produz unicamente linhagens homozigotas estáveis."
        ],
        "res": "A probabilidade de ser AA é 1/4 e de ser aa é 1/4. Como são eventos mutuamente exclusivos, aplicamos a regra da adição: $P(AA \text{ ou } aa) = 1/4 + 1/4 = 2/4 = 1/2$ (50%)."
    },
    {
        "enunciado": "Em ervilhas de jardim, flores púrpuras (P) são dominantes sobre flores brancas (p). Em um canteiro escolar, o cruzamento Pp x Pp gerou 120 plantas. Quantas plantas com flores brancas são esperadas estatisticamente?",
        "correta": "30 plantas, correspondendo a 1/4 (25%) do total de 120 sementes germinadas.",
        "distratores": [
            "60 plantas, correspondendo a 50% de indivíduos homozigotos recessivos no lote floral.",
            "40 plantas, correspondendo à terça parte dos indivíduos fenotipicamente dominantes gerados.",
            "90 plantas, correspondendo aos 3/4 esperados de plantas portadoras de pigmentação púrpura.",
            "10 plantas, decorrente da baixa taxa de sobrevivência dos grãos de pólen recessivos."
        ],
        "res": "A proporção mendeliana esperada para o fenótipo recessivo (flores brancas, pp) em F2 é de 1/4 (25%). Calculando: $120 \times (1/4) = 30$ plantas com flores brancas."
    },
    {
        "enunciado": "A fenocópia ocorre quando uma condição ambiental produz um fenótipo idêntico ao gerado por determinado genótipo mutante. Um exemplo clássico é:",
        "correta": "O uso de talidomida na gravidez causando encurtamento de membros no feto, simulando a focomelia genética.",
        "distratores": [
            "O clareamento dos pelos de coelhos do Himalaia provocado pela ingestão contínua de água salgada.",
            "A mudança permanente de cor dos olhos humanos quando expostos a luzes ultravioleta de boates.",
            "A perda definitiva de dentes em idosos causada por escovação dental com cremes fluoretados.",
            "O surgimento de asas em lagartas após a metamorfose completa no interior do casulo de seda."
        ],
        "res": "A talidomida administrada no início da gestação induz malformações de membros idênticas às causadas por mutações genéticas raras de focomelia, configurando um exemplo emblemático de fenocópia ambiental."
    },
    {
        "enunciado": "O conceito biológico de norma de reação refere-se ao fato de que:",
        "correta": "Um mesmo genótipo pode produzir uma variedade de fenótipos em resposta a diferentes condições do ambiente.",
        "distratores": [
            "Os alelos recessivos são obrigatoriamente eliminados em climas frios por seleção natural direta.",
            "Todos os organismos de uma mesma população mantêm genótipos idênticos ao longo de séculos.",
            "As mutações no DNA ocorrem unicamente quando o indivíduo atinge a fase reprodutiva adulta.",
            "O fenótipo de um organismo nunca sofre qualquer influência de fatores externos como nutrição e luz."
        ],
        "res": "A norma de reação descreve a gama de fenótipos que um genótipo específico é capaz de expressar quando exposto a diferentes gradientes ambientais (ex.: altura e nutrição, pelagem e temperatura)."
    },
    {
        "enunciado": "Ao analisar um heredograma familiar, nota-se que uma anomalia surge em todas as gerações, homens e mulheres são igualmente afetados e todo indivíduo afetado possui ao menos um genitor afetado. Esse padrão indica:",
        "correta": "Herança autossômica dominante.",
        "distratores": [
            "Herança autossômica recessiva com salto de gerações.",
            "Herança recessiva estritamente ligada ao cromossomo sexual Y.",
            "Herança mitocondrial transmitida exclusivamente pelos pais.",
            "Anomalia cromossômica numérica incompatível com a sobrevivência."
        ],
        "res": "Características autossômicas dominantes manifestam-se em todas as gerações (sem salto geracional), acometem ambos os sexos em proporções similares e cada indivíduo afetado descende de ao menos um pai ou mãe afetado."
    },

    # =========================================================================
    # NÍVEL DIFÍCIL (Questões 41 a 60) — SCAFFOLDING ETAPA 1 E ETAPA 2
    # =========================================================================
    {
        "enunciado": "Um geneticista cruzou duas linhagens puras de camundongos: pretos (dominante, B) e brancos (recessivo, b), obtendo 100% de heterozigotos em F1. A autofecundação de F1 gerou 160 descendentes em F2. Quantos desses descendentes são esperados como heterozigotos (Bb)?",
        "correta": "80 camundongos, pois a proporção genotípica esperada de heterozigotos em F2 é de 2/4 (50%).",
        "distratores": [
            "40 camundongos, correspondendo à proporção de 1/4 esperada para homozigotos dominantes.",
            "120 camundongos, correspondendo à proporção fenotípica total de indivíduos de pelagem preta.",
            "16 camundongos, correspondendo à proporção de indivíduos resultantes de dupla mutação pontual.",
            "160 camundongos, pois todos os descendentes gerados em F2 herdam a heterozigose dos genitores."
        ],
        "res": "A análise da segregação em F2 resolve o problema em duas etapas lógicas.\n- **Etapa 1:** A autofecundação de heterozigotos ($Bb \times Bb$) gera a proporção genotípica mendeliana clássica de 1/4 BB : 2/4 Bb : 1/4 bb.\n- **Etapa 2:** Entre os 160 descendentes, a fração de indivíduos heterozigotos (Bb) é calculada por $160 \times (2/4) = 160 \times 0,50 = 80$ camundongos."
    },
    {
        "enunciado": "Em uma consulta de aconselhamento genético, um casal fenotipicamente normal relata que o homem tem uma irmã albina (aa) e a mulher tem um irmão albino (aa). Os pais de ambos são normais. Se esse casal tiver uma criança, qual é o risco de ela ser albina?",
        "correta": "1/9 (cerca de 11,1%), calculado multiplicando a chance de ambos os pais serem heterozigotos pela probabilidade de segregação recessiva.",
        "distratores": [
            "1/4 (25%), aplicando diretamente o resultado do cruzamento entre indivíduos heterozigotos.",
            "1/16 (6,25%), assumindo que os avós são portadores homozigotos recessivos para o albinismo.",
            "2/3 (66,7%), correspondendo à chance isolada de a mãe biológica carregar o alelo mutante.",
            "Zero, pois parentes colaterais afetados não transferem riscos genéticos para a próxima geração."
        ],
        "res": "O cálculo da probabilidade genética em aconselhamento requer duas etapas sucessivas.\n- **Etapa 1:** Como os pais do homem e da mulher são normais e tiveram filhos albinos, ambos os casais de avós são heterozigotos ($Aa$). O homem e a mulher são normais; logo, a probabilidade a posteriori de cada um ser portador heterozigoto ($Aa$) é de $2/3$.\n- **Etapa 2:** Se ambos forem de fato heterozigotos ($Aa \times Aa$), a chance de gerarem uma criança albina ($aa$) é de $1/4$. Multiplicando as probabilidades independentes: $P = (2/3) \times (2/3) \times (1/4) = 4/36 = 1/9$."
    },
    {
        "enunciado": "Um criador de cães deseja saber se um macho preto de valor comercial é homozigoto (BB) ou heterozigoto (Bb). Ele cruza esse macho com uma fêmea marrom recessiva (bb). Quantos filhotes pretos consecutivos ele deve obter para ter mais de 99% de certeza estatística de que o macho é BB?",
        "correta": "Pelo menos 7 filhotes pretos consecutivos sem nenhum marrom, pois $(1/2)^7 = 1/128 < 0,01$ (menos de 1% de chance de erro).",
        "distratores": [
            "Apenas 2 filhotes pretos, pois a primeira geração F1 sempre atinge nível de confiança superior a 99%.",
            "Exatamente 4 filhotes pretos, correspondendo às quatro casas do clássico quadro de Punnett.",
            "Pelo menos 20 filhotes pretos, exigência estatística mínima adotada em biologia populacional.",
            "Nenhum filhote preto, pois o cruzamento-teste só é conclusivo se nascerem filhotes marrons."
        ],
        "res": "A confiabilidade de um teste-cross sem nascimento de recessivos é calculada probabilisticamente.\n- **Etapa 1:** Se o macho fosse heterozigoto (Bb), a chance de nascer um filhote preto com fêmea bb seria de $1/2$ a cada nascimento. Para $n$ filhotes pretos seguidos, a chance de erro (o cão ser Bb e por puro acaso só gerar filhotes pretos) é de $(1/2)^n$.\n- **Etapa 2:** Para que a probabilidade de erro seja inferior a 1% ($0,01$), calculamos as potências: $(1/2)^6 = 1/64 \approx 0,0156$ (1,56%); $(1/2)^7 = 1/128 \approx 0,0078$ (0,78%). Portanto, são necessários no mínimo 7 filhotes pretos seguidos para alcançar mais de 99% de certeza estatística."
    },
    {
        "enunciado": "Em ervilhas, sementes lisas são dominantes (R) sobre rugosas (r). O alelo r deve-se à ausência funcional da enzima ramificadora de amido. Por que sementes rr tornam-se enrugadas ao secar?",
        "correta": "O acúmulo de açúcares solúveis retém excesso de água osmoticamente durante o amadurecimento; na dessecação, a perda hídrica intensa enruga a casca.",
        "distratores": [
            "A ausência de clorofila faz com que a casca da semente sofra oxidação mecânica pelo oxigênio do ar.",
            "As sementes rr realizam fermentação alcoólica no interior da vagem rompendo suas paredes externas.",
            "A enzima mutante consome todo o amido da reserva transformando-o em gorduras saturadas rígidas.",
            "Os ribossomos da semente param de produzir proteínas estruturais provocando a morte do embrião."
        ],
        "res": "A base bioquímica e fisiológica da característica de Mendel envolve regulação osmótica.\n- **Etapa 1:** Sem a enzima ramificadora de amido (SBE1), a glicose não se converte eficientemente em amido insolúvel e acumula-se sob a forma de sacarose livre, elevando a pressão osmótica interna e atraindo muita água enquanto a semente se desenvolve.\n- **Etapa 2:** Quando a semente madura atinge a fase final de dessecação natural, a evaporação desse grande volume de água retido faz o volume colapsar rapidamente, resultando na superfície enrugada característica (rr)."
    },
    {
        "enunciado": "Um casal planeja ter três filhos. Qual é a probabilidade de que nasçam exatamente 2 meninos e 1 menina, em qualquer ordem de nascimento?",
        "correta": "3/8 (ou 37,5%), considerando as 3 ordens possíveis (H-H-M, H-M-H, M-H-H), cada uma com probabilidade 1/8.",
        "distratores": [
            "1/8 (ou 12,5%), considerando unicamente a sequência de dois homens seguidos por uma mulher.",
            "1/2 (ou 50%), pois a chance de nascer menino ou menina é equivalente em cada gestação.",
            "2/3 (ou cerca de 66,7%), calculando a fração de filhos do sexo masculino sobre o total planejado.",
            "1/4 (ou 25%), aplicando a proporção genotípica homozigota clássica de eventos independentes."
        ],
        "res": "A análise combinatória de eventos independentes envolve duas etapas de cálculo.\n- **Etapa 1:** Para cada nascimento, a chance de menino (H) é 1/2 e de menina (M) é 1/2. Uma ordem específica (como H-H-M) tem probabilidade de $(1/2) \times (1/2) \times (1/2) = 1/8$.\n- **Etapa 2:** Há 3 ordens mutuamente exclusivas que atendem ao critério: (H, H, M), (H, M, H) e (M, H, H). Pela regra da adição: $1/8 + 1/8 + 1/8 = 3/8$ (37,5%)."
    },
    {
        "enunciado": "Em um canteiro com 400 plantas de ervilha resultantes da autofecundação de híbridos de flores púrpuras (Pp x Pp), quantas plantas com flores púrpuras são esperadas com genótipo heterozigoto?",
        "correta": "200 plantas, correspondendo a 50% (2/4) do total de descendentes germinados no canteiro.",
        "distratores": [
            "100 plantas, correspondendo à proporção de 25% (1/4) esperada para homozigotos dominantes (PP).",
            "300 plantas, correspondendo à totalidade de indivíduos fenotipicamente púrpuras (PP e Pp).",
            "40 plantas, decorrente da perda meiótica de alelos dominantes durante a polinização manual.",
            "266 plantas, correspondendo à fração de 2/3 calculada exclusivamente sobre as flores coloridas."
        ],
        "res": "A determinação do número absoluto de heterozigotos na população F2 é obtida em duas etapas.\n- **Etapa 1:** O cruzamento $Pp \times Pp$ gera as proporções genotípicas de 1/4 PP (25%), 2/4 Pp (50%) e 1/4 pp (25%).\n- **Etapa 2:** Aplicando a fração de 50% de heterozigotos sobre o total populacional de 400 plantas: $400 \times (2/4) = 400 \times 0,50 = 200$ plantas."
    },
    {
        "enunciado": "Em um heredograma, um homem com polidactilia (condição autossômica dominante) casou-se com uma mulher normal (sem polidactilia). O casal teve 4 filhos com polidactilia e 1 filho normal. Qual é a chance de um sexto filho nascer com polidactilia?",
        "correta": "1/2 (ou 50%), pois o nascimento do filho normal comprovou que o pai é heterozigoto (Pp).",
        "distratores": [
            "3/4 (ou 75%), somando as probabilidades dos filhos anteriores que manifestaram a anomalia.",
            "1/4 (ou 25%), correspondendo à proporção de indivíduos homozigotos dominantes na prole.",
            "100%, pois o pai já demonstrou ter transmitido o traço dominante para 4 dos 5 filhos.",
            "Zero, pois a cota estatística de filhos normais em famílias heterozigotas foi atingida."
        ],
        "res": "A dedução genotípica parental precede o cálculo probabilístico da nova gestação.\n- **Etapa 1:** A mulher é normal ($pp$). O pai tem polidactilia ($P\_$); o nascimento de um filho normal ($pp$) demonstra obrigatoriamente que o pai forneceu um alelo $p$, revelando seu genótipo heterozigoto ($Pp$).\n- **Etapa 2:** No cruzamento entre um heterozigoto e um homozigoto recessivo ($Pp \times pp$), a probabilidade de qualquer nova gestação resultar em criança com polidactilia ($Pp$) é de $1/2$ (50%)."
    },
    {
        "enunciado": "Em uma população de laboratório, cruzaram-se camundongos amarelos (Yy) entre si por várias gerações. Sabendo que o genótipo YY é letal embrionário, se uma ninhada viável tiver 90 filhotes, quantos filhotes amarelos e cinzas são esperados?",
        "correta": "60 amarelos e 30 cinzas, obedecendo à proporção modificada por alelo letal de 2 amarelos : 1 cinza.",
        "distratores": [
            "45 amarelos e 45 cinzas, obedecendo à proporção clássica de cruzamento-teste de 1:1.",
            "67 amarelos e 23 cinzas, obedecendo à proporção mendeliana fenotípica não letal de 3:1.",
            "90 amarelos e nenhum cinza, pois o alelo dominante elimina o recessivo nas ninhadas.",
            "30 amarelos e 60 cinzas, decorrente do efeito acumulado da mortalidade embrionária."
        ],
        "res": "A proporção de sobreviventes é ajustada pela eliminação precoce do genótipo letal.\n- **Etapa 1:** O cruzamento $Yy \times Yy$ produz 1/4 YY (inviável, morre na gestação), 2/4 Yy (amarelos viáveis) e 1/4 yy (cinzas viáveis). A proporção entre os filhotes viáveis passa a ser de 2/3 amarelos e 1/3 cinzas.\n- **Etapa 2:** Aplicando essas frações ao total de 90 filhotes viáveis nascidos: $90 \times (2/3) = 60$ filhotes amarelos e $90 \times (1/3) = 30$ filhotes cinzas."
    },
    {
        "enunciado": "Uma mulher normal, cujo pai era fenilcetonúrico (aa), casa-se com um homem normal sem histórico familiar de PKU na família (considerado AA). Qual é a probabilidade de o casal ter um filho afetado por PKU?",
        "correta": "Zero, pois embora a mulher seja portadora (Aa), o pai só transmitirá alelos dominantes normais (A).",
        "distratores": [
            "1/4 (25%), pois a mãe transfere o alelo mutante para metade de todos os seus óvulos viáveis.",
            "1/2 (50%), correspondendo à chance de a mãe transmitir o cromossomo herdado de seu pai.",
            "1/8 (12,5%), multiplicando a chance de heterozigose materna pela fecundação meiótica.",
            "100%, caso o descendente gerado pelo casal seja do sexo masculino com cariótipo XY."
        ],
        "res": "A determinação do risco genético da prole baseia-se na constituição dos dois genitores.\n- **Etapa 1:** A mulher é normal, mas como seu pai era afetado ($aa$), ela recebeu obrigatoriamente um alelo $a$, sendo heterozigota ($Aa$). O homem é homozigoto dominante ($AA$).\n- **Etapa 2:** Do cruzamento $Aa \times AA$, todos os filhos herdam um alelo normal $A$ do pai, produzindo apenas genótipos $AA$ ou $Aa$ (todos fenotipicamente normais); a chance de ter um filho com PKU ($aa$) é zero."
    },
    {
        "enunciado": "Em um estudo sobre segregação meiótica, observou-se que a proporção esperada de 3:1 de Mendel pode ser perturbada se ocorrer não disjunção cromossômica na Anáfase I. O que ocorre com os gametas se um par de homólogos não se separar?",
        "correta": "Dois gametas recebem ambos os alelos (n+1) e dois gametas não recebem nenhum alelo daquele gene (n-1).",
        "distratores": [
            "Todos os quatro gametas tornam-se diploides completos (2n) sem sofrer divisão meiótica.",
            "Três gametas tornam-se normais e apenas um gameta sofre perda de todo o seu material genético.",
            "Os quatro gametas perdem a capacidade de movimentação flagelar tornando-se estéreis de imediato.",
            "Metade dos gametas transforma-se em células musculares somáticas no interior dos testículos."
        ],
        "res": "A base física da Primeira Lei depende da disjunção meiótica regular dos cromossomos homólogos.\n- **Etapa 1:** Na Anáfase I normal, os cromossomos homólogos segregam-se para polos opostos, garantindo que cada célula secundária receba um alelo de cada par.\n- **Etapa 2:** Se ocorrer não disjunção meiótica de um par na Anáfase I, ambos os cromossomos migram juntos para o mesmo polo; a meiose II resultará em 50% dos gametas contendo uma cópia a mais ($n+1$, portando ambos os alelos) e 50% sem nenhuma cópia ($n-1$, aneuploidias)."
    },
    {
        "enunciado": "Um homem com visão normal e uma mulher com visão normal têm uma filha com miopia (autossômica recessiva, mm). O casal espera um segundo filho. Qual é a chance de ser um MENINO e com VISÃO NORMAL?",
        "correta": "3/8 (ou 37,5%), multiplicando a probabilidade de sexo masculino (1/2) pela probabilidade de visão normal (3/4).",
        "distratores": [
            "1/8 (ou 12,5%), calculando a probabilidade conjunta de nascimento de homem com miopia genética.",
            "3/4 (ou 75%), considerando unicamente a fração de descendentes que possuem visão normal.",
            "1/4 (ou 25%), aplicando a proporção de homozigose dominante esperada no cruzamento de híbridos.",
            "1/2 (ou 50%), pois o sexo da criança prevalece sobre a segregação dos genes autossômicos."
        ],
        "res": "O problema combina determinação genotípica com probabilidade de eventos independentes.\n- **Etapa 1:** Como o casal tem visão normal e gerou uma filha míope ($mm$), ambos são obrigatoriamente heterozigotos ($Mm \times Mm$). A chance de um descendente ter visão normal ($M\_$) é de $3/4$.\n- **Etapa 2:** A determinação do sexo biológico é um evento independente com probabilidade de $1/2$ para sexo masculino. Pela regra do E: $P = (1/2) \times (3/4) = 3/8$ (37,5%)."
    },
    {
        "enunciado": "A penetrância incompleta é um fenômeno genético em que nem todos os indivíduos portadores de um genótipo dominante expressam o fenótipo correspondente. Se um alelo dominante tem penetrância de 80%, qual é a probabilidade de um heterozigoto manifestar a condição?",
        "correta": "80% (ou 0,80), pois a penetrância mede a proporção de indivíduos com o genótipo que de fato exibem o fenótipo.",
        "distratores": [
            "20% (ou 0,20), que representa a fração de indivíduos que expressam o alelo mutante em homozigose.",
            "50% (ou 0,50), pois a segregação mendeliana sempre divide as frações fenotípicas ao meio.",
            "100%, pois alelos dominantes nunca sofrem interferência de outros fatores celulares na expressão.",
            "Zero, pois a falta de penetrância completa impede que o gene seja catalogado na espécie."
        ],
        "res": "A penetrância é um parâmetro estatístico da genética quantitativa e clínica.\n- **Etapa 1:** Penetrância é definida como a porcentagem de indivíduos que apresentam um determinado genótipo e que efetivamente expressam o fenótipo clínico associado.\n- **Etapa 2:** Portanto, se um indivíduo já possui o genótipo heterozigoto e a penetrância desse alelo é de 80%, a probabilidade de ele expressar a característica no fenótipo é diretamente de 80% (0,80)."
    },
    {
        "enunciado": "Um casal em que ambos são afetados por acondroplasia (Dd x Dd) já teve um filho de estatura normal (dd). A mulher está grávida novamente de feto único viável. Qual é a chance de essa nova criança nascer de estatura normal?",
        "correta": "1/3 (cerca de 33,3%), pois entre os fetos viáveis a proporção é de 2 acondroplásicos (Dd) para 1 normal (dd).",
        "distratores": [
            "1/4 (25%), calculando a probabilidade direta de homozigose recessiva no quadro de Punnett.",
            "1/2 (50%), pois cada gestação divide a probabilidade igualmente entre os genótipos viáveis.",
            "3/4 (75%), correspondendo à chance de os filhos herdarem ao menos um alelo mutante do pai.",
            "Zero, pois o casal já teve um filho normal e a cota biológica familiar foi preenchida."
        ],
        "res": "A letalidade embrionária do genótipo homozigoto dominante altera o espaço amostral.\n- **Etapa 1:** O cruzamento $Dd \times Dd$ gera 1 DD (letal, morre precocemente), 2 Dd (acondroplásicos) e 1 dd (estatura normal).\n- **Etapa 2:** O enunciado especifica que o feto em gestação é viável; logo, o genótipo DD é descartado. Entre as 3 possibilidades viáveis restantes (2 Dd e 1 dd), a chance de nascer com estatura normal (dd) é de 1 em 3 (1/3, ou ~33,3%)."
    },
    {
        "enunciado": "Em ervilhas, o caráter posição da flor pode ser axial (A, dominante) ou terminal (a, recessivo). Em uma lavoura de 600 plantas F2 obtidas pela autofecundação de plantas híbridas (Aa), quantas plantas com flores axiais são esperadas?",
        "correta": "450 plantas, correspondendo a 3/4 (75%) do total de descendentes obtidos na colheita.",
        "distratores": [
            "150 plantas, correspondendo a 1/4 (25%) esperado para plantas com flores em posição terminal.",
            "300 plantas, correspondendo à metade exata de plantas que possuem genótipo heterozigoto.",
            "600 plantas, pois todas as plantas resultantes de autofecundação manifestam o alelo dominante.",
            "200 plantas, decorrente da perda por dessecação de um terço das sementes plantadas no solo."
        ],
        "res": "O cálculo da frequência fenotípica dominante em grandes lotes segue o modelo mendeliano.\n- **Etapa 1:** A autofecundação de híbridos ($Aa \times Aa$) gera uma proporção fenotípica esperada de 3 plantas dominantes (flores axiais, AA ou Aa) para 1 recessiva (flores terminais, aa), ou seja, 3/4 e 1/4.\n- **Etapa 2:** Multiplicando a fração dominante pelo total de plantas cultivadas: $600 \times (3/4) = 450$ plantas com flores axiais."
    },
    {
        "enunciado": "Dois irmãos normais têm um irmão com albinismo (aa). Ambos os genitores são normais (Aa). Se um desses irmãos normais casar-se com uma mulher sabidamente albina (aa), qual é a chance de terem um filho albino?",
        "correta": "1/3 (ou cerca de 33,3%), calculada multiplicando a chance de o irmão ser Aa (2/3) pela chance de segregação recessiva (1/2).",
        "distratores": [
            "1/2 (ou 50%), aplicando a proporção do cruzamento-teste sem levar em conta o histórico do noivo.",
            "1/4 (ou 25%), aplicando diretamente o resultado do cruzamento entre dois indivíduos heterozigotos.",
            "2/3 (ou cerca de 66,7%), correspondendo à chance isolada de o homem carregar o alelo a.",
            "Zero, pois o homem é saudável e impede o desenvolvimento de albinismo nos filhos."
        ],
        "res": "O cálculo envolve probabilidade condicional associada a cruzamento-teste.\n- **Etapa 1:** Como o homem tem fenótipo normal e é filho de casal heterozigoto ($Aa \times Aa$), sua chance de ser portador heterozigoto ($Aa$) é de $2/3$ (já que o genótipo $aa$ está excluído).\n- **Etapa 2:** Se ele for heterozigoto, seu cruzamento com a mulher albina ($Aa \times aa$) tem probabilidade de $1/2$ de gerar filho albino ($aa$). Logo: $P = (2/3) \times (1/2) = 2/6 = 1/3$ (~33,3%)."
    },
    {
        "enunciado": "Em um experimento de biologia genética com moscas Drosophila melanogaster, um aluno cruzou machos de asas vestigiais (vgvg) com fêmeas puras de asas normais (VgVg). Ele então cruzou as fêmeas F1 com machos de asas vestigiais. Qual proporção fenotípica obteve na prole?",
        "correta": "1 mosca de asa normal para 1 mosca de asa vestigial (50% normais e 50% vestigiais).",
        "distratores": [
            "3 moscas de asa normal para 1 mosca de asa vestigial (75% normais e 25% vestigiais).",
            "100% de moscas com asas de comprimento intermediário entre normal e vestigial.",
            "100% de moscas com asas normais idênticas às fêmeas da geração parental pura.",
            "9 moscas normais para 3 vestigiais para 3 rajadas para 1 áptera sem asas."
        ],
        "res": "Trata-se de um clássico retrocruzamento (backcross) ou cruzamento-teste em duas fases.\n- **Etapa 1:** O cruzamento parental $VgVg \times vgvg$ produz uma geração F1 100% heterozigota com asas normais ($Vgvg$).\n- **Etapa 2:** Ao cruzar as fêmeas F1 com machos de asas vestigiais ($Vgvg \times vgvg$), realiza-se um cruzamento-teste, que resulta na proporção fenotípica clássica de 1:1 (50% asas normais $Vgvg$ e 50% asas vestigiais $vgvg$)."
    },
    {
        "enunciado": "Por que amostras familiares humanas pequenas (como casais com apenas 2 ou 3 filhos) frequentemente não exibem a proporção mendeliana exata de 3:1 esperada para cruzamentos Aa x Aa?",
        "correta": "Porque a segregação mendeliana é probabilística e cada fecundação é independente; proporções teóricas manifestam-se em grandes amostras estatísticas.",
        "distratores": [
            "Porque os genes humanos não sofrem separação meiótica durante a produção de gametas nos ovários.",
            "Porque os alelos recessivos tornam-se dominantes quando o casal tem poucos filhos na família.",
            "Porque a fecundação humana depende de hormônios que destroem os espermatozoides recessivos.",
            "Porque a espécie humana descende de linhagens poliploide que anulam a Primeira Lei de Mendel."
        ],
        "res": "A divergência em pequenas amostras decorre da lei dos grandes números na probabilidade.\n- **Etapa 1:** As proporções mendelianas (como 3:1 ou 1:1) são razões probabilísticas esperadas para cada evento isolado de fecundação, e não quotas rígidas obrigatórias por família.\n- **Etapa 2:** Em pequenas amostras, desvios por flutuação amostral ao acaso são frequentes; somente com grandes amostras estatísticas a frequência observada converge com precisão para a frequência teórica esperada."
    },
    {
        "enunciado": "Em camundongos, a coloração marrom é recessiva (b) e a preta é dominante (B). Um casal de camundongos heterozigotos (Bb x Bb) tem uma ninhada de 4 filhotes. Qual é a probabilidade de que TODOS os 4 filhotes nasçam com pelagem preta?",
        "correta": "81/256 (cerca de 31,6%), calculando a probabilidade de cada filhote ser preto (3/4) elevada à quarta potência.",
        "distratores": [
            "3/4 (ou 75%), correspondendo à chance individual de nascimento de filhote preto na ninhada.",
            "1/256 (cerca de 0,39%), multiplicando a probabilidade de homozigose recessiva sucessiva.",
            "1/16 (ou 6,25%), elevando ao quadrado a probabilidade de heterozigose dos filhotes.",
            "100%, pois o alelo dominante prevalece sobre todas as fecundações de uma mesma gestação."
        ],
        "res": "O problema requer o cálculo da ocorrência simultânea de 4 eventos independentes.\n- **Etapa 1:** Em cada nascimento originado do cruzamento $Bb \times Bb$, a probabilidade de o filhote exibir fenótipo dominante (preto, BB ou Bb) é de $3/4$.\n- **Etapa 2:** Como cada filhote resulta de uma fecundação independente, aplicamos a regra da multiplicação: $P = (3/4) \times (3/4) \times (3/4) \times (3/4) = (3/4)^4 = 81/256 \approx 31,64\%$."
    },
    {
        "enunciado": "Em coelhos domésticos, pelos pretos dominam sobre pelos albinos (c). Do cruzamento entre dois heterozigotos (Cc x Cc), qual é a chance de uma ninhada com exatamente 4 filhotes ser inteiramente composta por animais albinos recessivos?",
        "correta": "1/256 (cerca de 0,39%), multiplicando a probabilidade de cada filhote ser marrom (1/4) por si mesma quatro vezes.",
        "distratores": [
            "1/4 (ou 25%), correspondendo à chance isolada de um filhote nascer com pelagem marrom.",
            "4/256 (cerca de 1,56%), multiplicando o número de filhotes pela fração de recessivos obtida.",
            "81/256 (cerca de 31,6%), aplicando a probabilidade de expressão de alelos dominantes.",
            "Zero, pois a pelagem marrom é recessiva e não pode se manifestar em 4 filhotes seguidos."
        ],
        "res": "A determinação segue o princípio multiplicativo para eventos recessivos sucessivos.\n- **Etapa 1:** A probabilidade de nascer um filhote recessivo (marrom, bb) do cruzamento $Bb \times Bb$ é de $1/4$ em cada evento de nascimento.\n- **Etapa 2:** Para 4 filhotes marrons consecutivos: $P = (1/4) \times (1/4) \times (1/4) \times (1/4) = (1/4)^4 = 1/256 \approx 0,39\%$."
    },
    {
        "enunciado": "Mendel realizou experimentos cruzando linhagens puras de vagens infladas (dominante, I) e vagens comprimidas/estranguladas (recessivo, i). Na autofecundação de F1, obteve 1.180 plantas em F2. Quantas plantas com vagens comprimidas são esperadas?",
        "correta": "295 plantas, correspondendo a 1/4 (25%) do total de 1.180 descendentes gerados em F2.",
        "distratores": [
            "885 plantas, correspondendo aos 3/4 esperados de plantas que possuem vagens infladas.",
            "590 plantas, correspondendo à metade exata de indivíduos heterozigotos esperados na colheita.",
            "118 plantas, decorrente da perda meiótica de alelos durante a polinização das vagens.",
            "75 plantas, aplicando a proporção empírica observada em solos com deficiência de nitrogênio."
        ],
        "res": "O cálculo da frequência recessiva em F2 para características anatômicas da vagem segue a Primeira Lei.\n- **Etapa 1:** A autofecundação dos híbridos F1 ($Ii \times Ii$) produz uma proporção teórica de 3/4 de plantas de vagens infladas (II ou Ii) e 1/4 de plantas de vagens comprimidas (ii).\n- **Etapa 2:** Multiplicando a fração recessiva pelo tamanho da amostra: $1.180 \times (1/4) = 295$ plantas com vagens comprimidas."
    }
]

def gerar_markdown():
    letras = ["A", "B", "C", "D", "E"]
    linhas = []

    # Cabeçalho Frontmatter e Título
    linhas.append("---")
    linhas.append('série: "Ensino Médio"')
    linhas.append('disciplina: "Biologia"')
    linhas.append('objeto_de_conhecimento: "Genética I: As Bases da Hereditariedade, Experimentos de Gregor Mendel, Primeira Lei da Segregação, Probabilidade Genética e Heredogramas"')
    linhas.append('ebook_fonte: "em-bio-c41-obj1-genetica-mendel-primeira-lei.md"')
    linhas.append('habilidades: "EM13CNT202, EM13CNT208"')
    linhas.append("total_exercicios: 60")
    linhas.append("distribuicao:")
    linhas.append("  basico: 20")
    linhas.append("  intermediario: 20")
    linhas.append("  dificil: 20")
    linhas.append("---")
    linhas.append("")
    linhas.append("# Lista de Exercícios: Genética I — As Bases da Hereditariedade e a Primeira Lei de Mendel")
    linhas.append("")

    for i, q in enumerate(raw_questoes):
        idx = i + 1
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

        # Rotação estrita do gabarito: A, B, C, D, E em ciclo
        target_letra = letras[i % 5]
        target_idx = i % 5

        # Montar 5 alternativas
        alts_lista = [None] * 5
        alts_lista[target_idx] = q["correta"]

        dist_idx = 0
        for pos in range(5):
            if pos != target_idx:
                alts_lista[pos] = q["distratores"][dist_idx]
                dist_idx += 1

        linhas.append(f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: {dif} | objeto: genetica-mendel-primeira-lei -->")
        linhas.append(f"### Questão {idx}")
        linhas.append("")
        linhas.append(q["enunciado"])
        linhas.append("")
        for l_idx, l in enumerate(["a", "b", "c", "d", "e"]):
            linhas.append(f"{l}) {alts_lista[l_idx]}")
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
    linhas.append("3. GRIFFITHS, Anthony J. F. et al. *Introdução à Genética*. 11. ed. Rio de Janeiro: Guanabara Koogan, 2016.")
    linhas.append("4. LOPES, Sônia; ROSSO, Sergio. *Bio: Volume Único*. 3. ed. São Paulo: Saraiva, 2016.")
    linhas.append("5. NUSSBAUM, Robert L. et al. *Thompson & Thompson Genética Médica*. 8. ed. Rio de Janeiro: Elsevier, 2016.")
    linhas.append("6. PIERCE, Benjamin A. *Genética: Um Enfoque Conceitual*. 5. ed. Rio de Janeiro: Guanabara Koogan, 2016.")

    return "\n".join(linhas)

if __name__ == "__main__":
    caminho_base = os.path.dirname(os.path.abspath(__file__))
    draft_path = os.path.join(caminho_base, "temp_draft_bio_em_c41_recalib.md")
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
        print("[SUCESSO] Capítulo 41 RECALIBRADO e homologado com Exit Code 0!")
    else:
        print(f"[FALHA] Validador retornou código {res.returncode}")
        sys.exit(res.returncode)

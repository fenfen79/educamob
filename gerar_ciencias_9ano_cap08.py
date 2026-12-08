# -*- coding: utf-8 -*-
"""
Gerador da Lista de Exercícios - 9º Ano - Ciências - Capítulo 08
Objeto de Conhecimento: Hereditariedade e genética mendeliana
Habilidade BNCC: EF09CI08
Total: 60 questões (20 básicas, 20 intermediárias, 20 difíceis)
"""

import sys

def main():
    questoes_basicas = [
        # 1
        ("Qual cientista do século XIX, por meio de seus experimentos com o cultivo controlado de ervilhas-de-cheiro, estabeleceu as bases da hereditariedade e é considerado o Pai da Genética?",
         ["Gregor Johann Mendel.",
          "Charles Darwin.",
          "Louis Pasteur.",
          "Jean-Baptiste Lamarck.",
          "Alexander Fleming."],
         "A",
         "Gregor Mendel desvendou as leis fundamentais da transmissão genética através de cruzamentos com ervilhas no mosteiro de Brno."),

        # 2
        ("Qual espécie vegetal foi criteriosamente escolhida por Gregor Mendel como organismo-modelo em virtude de seu ciclo reprodutivo rápido, fácil cultivo e características morfológicas bem contrastantes?",
         ["Pisum sativum (ervilha-de-cheiro).",
          "Zea mays (milho amarelo).",
          "Solanum tuberosum (batata comum).",
          "Oryza sativa (arroz irrigado).",
          "Phaseolus vulgaris (feijão comum)."],
         "A",
         "Mendel utilizou a ervilha-de-cheiro (Pisum sativum), que apresenta flores de fácil polinização e traços contrastantes nítidos."),

        # 3
        ("No vocabulário da genética moderna, como se define um gene?",
         ["Um segmento funcional específico da molécula de DNA que contém as instruções codificadas para a síntese de uma proteína ou polipeptídeo.",
          "Uma organela citoplasmática responsável exclusivamente pela produção de ATP celular.",
          "Um tipo de anticorpo proteico que circula no plasma combatendo infecções virais.",
          "Uma camada lipídica que reveste externamente as células animais.",
          "Uma molécula de carboidrato que armazena energia no fígado sob a forma de glicogênio."],
         "A",
         "O gene é a unidade molecular da hereditariedade, correspondendo a uma sequência de DNA que codifica uma cadeia polipeptídica."),

        # 4
        ("Como se denomina a posição física exata e invariável que determinado gene ocupa ao longo da estrutura de um cromossomo?",
         ["Locus gênico.",
          "Centrossomo basal.",
          "Cariótipo nuclear.",
          "Ribossomo aderente.",
          "Telômero terminal."],
         "A",
         "Locus gênico (plural: loci) é o endereço ou posição fixa de um gene em um cromossomo."),

        # 5
        ("As diferentes formas alternativas ou variantes de sequência que um mesmo gene pode assumir no mesmo locus de cromossomos homólogos são chamadas de:",
         ["Alelos.",
          "Histonas.",
          "Cromátides.",
          "Plasmídeos.",
          "Enzimas."],
         "A",
         "Alelos são as versões variantes de um gene situadas no mesmo locus em cromossomos homólogos."),

        # 6
        ("Um organismo que possui dois alelos idênticos para um determinado gene em seus cromossomos homólogos (como AA ou aa) é classificado como:",
         ["Homozigoto (puro).",
          "Heterozigoto (híbrido).",
          "Hemizigoto terminal.",
          "Poliploide anômalo.",
          "Quimera celular."],
         "A",
         "Homozigoto é o indivíduo que apresenta alelos idênticos no mesmo par de cromossomos homólogos."),

        # 7
        ("Quando um indivíduo apresenta dois alelos diferentes para a mesma característica biológica (representado geneticamente por Aa), ele é classificado como:",
         ["Heterozigoto (híbrido).",
          "Homozigoto dominante.",
          "Homozigoto recessivo.",
          "Clone idêntico.",
          "Trissômico funcional."],
         "A",
         "Heterozigoto (ou híbrido) é o indivíduo portador de dois alelos distintos para um determinado locus gênico."),

        # 8
        ("Qual é o conceito genético correto de alelo dominante?",
         ["Aquele que expressa seu fenótipo tanto em homozigose (AA) quanto em heterozigose (Aa).",
          "Aquele que só consegue se manifestar quando o organismo se encontra em ambiente seco.",
          "Aquele que é obrigatoriamente o mais numeroso e abundante em qualquer população natural.",
          "Aquele que se recombina com lipídios para impedir a divisão celular mitótica.",
          "Aquele que desaparece definitivamente da descendência após a geração F1."],
         "A",
         "O alelo dominante manifesta sua característica fenotípica tanto em dose dupla (AA) quanto em dose simples (Aa)."),

        # 9
        ("Em que condição genética específica um alelo recessivo consegue manifestar visivelmente seu fenótipo no organismo?",
         ["Exclusivamente quando se encontra em dose dupla pura (homozigose recessiva: aa).",
          "Sempre que estiver associado a um alelo dominante de alta afinidade.",
          "Apenas em indivíduos do sexo masculino durante a puberdade.",
          "Somente quando a célula sofre mutação induzida por radiação infravermelha.",
          "Exclusivamente durante os períodos de reprodução assexuada de bactérias."],
         "A",
         "Alelos recessivos só se expressam fenotipicamente na ausência de alelos dominantes, ou seja, em homozigose (aa)."),

        # 10
        ("Qual é a definição de genótipo no contexto dos estudos biológicos?",
         ["A constituição genética real do indivíduo, correspondente ao conjunto de alelos presentes em seu DNA.",
          "O conjunto de cicatrizes e marcas físicas adquiridas ao longo da vida adulta.",
          "A dieta nutricional consumida pelo animal durante a fase de crescimento embrionário.",
          "O nível de oxigenação do sangue venoso medido em repouso absoluto.",
          "A velocidade com que os neurônios conduzem impulsos elétricos sinápticos."],
         "A",
         "O genótipo refere-se à composição alélica molecular presente no DNA do organismo para um ou mais genes."),

        # 11
        ("O conjunto das características observáveis de um organismo (morfológicas, fisiológicas e comportamentais), resultante da interação de seus genes com o meio ambiente, denomina-se:",
         ["Fenótipo.",
          "Genótipo.",
          "Cariótipo.",
          "Genoma.",
          "Híbrido."],
         "A",
         "O fenótipo expressa as características observáveis e mensuráveis, fruto da interação entre genótipo e ambiente."),

        # 12
        ("Qual é a fórmula conceitual simplificada que traduz a determinação do fenótipo na genética biológica?",
         ["Fenótipo = Genótipo + Meio Ambiente.",
          "Fenótipo = Genótipo dividido pela Massa Corporal.",
          "Fenótipo = Idade multiplicado pelo Número de Cromossomos.",
          "Fenótipo = Calor solar menos Umidade relativa do ar.",
          "Fenótipo = Apenas o Meio Ambiente, independente do DNA."],
         "A",
         "O fenótipo resulta da expressão dos genes (genótipo) modulada e influenciada pelos fatores ambientais."),

        # 13
        ("O enunciado 'Cada caráter biológico é determinado por um par de fatores que se separam na formação dos gametas sexuais, de modo que cada gameta recebe apenas um fator de cada par' corresponde a qual princípio da ciência?",
         ["Primeira Lei de Mendel (Lei da Segregação dos Fatores).",
          "Teoria da Seleção Natural de Darwin.",
          "Lei do Uso e Desuso de Lamarck.",
          "Princípio da Incerteza de Heisenberg.",
          "Lei da Conservação das Massas de Lavoisier."],
         "A",
         "A Primeira Lei de Mendel estabelece a segregação igualitária dos fatores alélicos durante a gametogênese meiótica."),

        # 14
        ("No experimento do monoibridismo de Mendel, ao cruzar ervilhas de linhagens puras amarelas (AA) com verdes (aa), qual foi o fenótipo observado em 100% dos descendentes da geração F1?",
         ["100% de sementes amarelas.",
          "100% de sementes verdes.",
          "50% de sementes amarelas e 50% de sementes verdes.",
          "100% de sementes manchadas e rajadas.",
          "75% de sementes verdes e 25% de amarelas."],
         "A",
         "Na geração F1, todos os descendentes herdaram o genótipo Aa e manifestaram o fenótipo dominante amarelo."),

        # 15
        ("Ao permitir a autofecundação dos indivíduos híbridos da geração F1 (Aa x Aa), qual foi a proporção fenotípica clássica obtida por Mendel na geração F2?",
         ["3 dominantes para 1 recessivo (3:1, ou 75% amarelas para 25% verdes).",
          "1 dominante para 1 recessivo (1:1, ou 50% amarelas para 50% verdes).",
          "1 dominante para 2 intermediários para 1 recessivo (1:2:1).",
          "100% de plantas com sementes recessivas verdes.",
          "9 dominantes para 3 intermediários para 3 mutantes para 1 nulo."],
         "A",
         "A proporção fenotípica mendeliana clássica da F2 no monoibridismo com dominância completa é de 3:1."),

        # 16
        ("Qual é a proporção genotípica esperada na descendência do cruzamento entre dois indivíduos heterozigotos (Aa x Aa)?",
         ["1 AA : 2 Aa : 1 aa (25% homozigoto dominante, 50% heterozigoto, 25% homozigoto recessivo).",
          "3 AA : 1 aa (75% homozigoto dominante e 25% homozigoto recessivo).",
          "100% de indivíduos heterozigotos Aa.",
          "1 AA : 1 aa (50% homozigoto dominante e 50% homozigoto recessivo).",
          "2 AA : 2 aa sem presença de indivíduos heterozigotos."],
         "A",
         "O cruzamento Aa x Aa produz 1/4 AA, 2/4 Aa e 1/4 aa, resultando na proporção genotípica 1:2:1."),

        # 17
        ("Qual recurso gráfico em forma de grade matricial bidimensional foi desenvolvido pelo geneticista Reginald Punnett para visualizar a combinação de gametas e calcular probabilidades genéticas?",
         ["Quadro de Punnett.",
          "Diagrama de Venn.",
          "Histograma de dispersão.",
          "Ábaco cromossômico.",
          "Curva de Gauss."],
         "A",
         "O Quadro de Punnett é a grade matricial clássica utilizada para combinar gametas e prever genótipos e fenótipos."),

        # 18
        ("Como se denomina o procedimento genético no qual um indivíduo com fenótipo dominante mas de genótipo desconhecido (A_) é cruzado com um indivíduo homozigoto recessivo (aa) para identificar seus alelos?",
         ["Cruzamento-teste (test-cross).",
          "Autofecundação espontânea.",
          "Transgênese seletiva.",
          "Clonagem terapêutica.",
          "Hibridização molecular in situ."],
         "A",
         "O cruzamento-teste consiste em cruzar o indivíduo de genótipo desconhecido com um homozigoto recessivo para revelar se é AA ou Aa."),

        # 19
        ("O albinismo oculocutâneo humano clássico é uma condição hereditária autossômica monogênica recessiva caracterizada pela incapacidade biológica de sintetizar qual pigmento cutâneo protetor?",
         ["Melanina.",
          "Hemoglobina.",
          "Clorofila.",
          "Queratina.",
          "Insulina."],
         "A",
         "O albinismo resulta da ausência ou defeito na produção de melanina pela enzima tirosinase."),

        # 20
        ("Por que a antiga hipótese da 'herança por mistura' (blending inheritance), que afirmava que os caracteres dos pais se fundiam no sangue dos filhos como tintas, foi refutada pelos experimentos de Mendel?",
         ["Porque Mendel provou que o fator recessivo permaneceu íntegro e puro na geração F1, reaparecendo inalterado na geração F2.",
          "Porque os genes são destruídos pelo calor do sangue e substituídos por água destilada.",
          "Porque todos os descendentes de cruzamentos vegetais são sempre estéreis.",
          "Porque a cor das flores é determinada exclusivamente pela fase da Lua no plantio.",
          "Porque a fecundação vegetal não envolve fusão de núcleos celulares."],
         "A",
         "O reaparecimento da semente verde em F2 provou que os fatores hereditários são entidades físicas particuladas e independentes que não se fundem.")
    ]

    questoes_intermediarias = [
        # 21
        ("Considere que em cobaias a pelagem preta é determinada por um alelo dominante B e a pelagem marrom é determinada pelo alelo recessivo b. Se cruzarmos uma cobaia fêmea heterozigota (Bb) com um macho de pelagem marrom (bb), quais serão as proporções fenotípicas esperadas nos filhotes?",
         ["50% de filhotes com pelagem preta e 50% de filhotes com pelagem marrom (proporção 1:1).",
          "100% de filhotes com pelagem preta brilhante.",
          "75% de filhotes com pelagem preta e 25% de filhotes com pelagem marrom.",
          "100% de filhotes com pelagem marrom clara.",
          "25% de pelagem preta, 50% malhados e 25% marrons."],
         "A",
         "Cruzando Bb x bb: gametas B e b do heterozigoto combinados com b do recessivo geram 1/2 Bb (pretos) e 1/2 bb (marrons), proporção 1:1."),

        # 22
        ("Um casal com pigmentação de pele normal planeja ter seu primeiro filho. O homem e a mulher sabem que ambos são heterozigotos portadores do alelo para albinismo (Aa), pois ambos têm pais albinos (aa). Qual é a probabilidade matemática exata de a criança nascer com albinismo?",
         ["1/4 (25%).",
          "1/2 (50%).",
          "3/4 (75%).",
          "Zero (0%), pois ambos os pais têm fenótipo normal.",
          "100%, pois o alelo do albinismo sobrepõe-se aos demais."],
         "A",
         "No cruzamento Aa x Aa, os genótipos possíveis são 1/4 AA, 1/2 Aa e 1/4 aa. A probabilidade de homozigose recessiva (aa, albino) é de 1/4 (25%)."),

        # 23
        ("Se o casal heterozigoto do problema anterior (Aa x Aa) já tiver tido um primeiro filho albino (aa), qual será a probabilidade de o segundo filho que está por nascer também ser albino?",
         ["Exatamente 1/4 (25%), pois cada evento de fecundação é estatisticamente independente dos nascimentos anteriores.",
          "Zero (0%), porque a proporção 3:1 garante que os três próximos filhos serão normais.",
          "1/2 (50%), pois a família já possui uma criança afetada compensando a proporção.",
          "100%, pois a herança genética torna-se fixa após a primeira manifestação.",
          "3/4 (75%), em virtude do aumento da expressividade alélica no útero materno."],
         "A",
         "A fecundação humana é evento probabilístico independente: a chance para cada nova gestação permanece 1/4 (25%) para albinismo."),

        # 24
        ("Um agrônomo realiza um cruzamento-teste com um tomateiro de frutos vermelhos de genótipo desconhecido (V_). Sabendo que a cor vermelha é dominante sobre a cor amarela (v), ao cruzar esse tomateiro com um pé homozigoto recessivo (vv), ele colhe 200 frutos e constata que TODOS os 200 são vermelhos. Qual é o genótipo mais provável do tomateiro testado?",
         ["Homozigoto dominante (VV).",
          "Heterozigoto híbrido (Vv).",
          "Homozigoto recessivo (vv).",
          "Mutante triploide sem alelos.",
          "Híbrido estéril de primeira geração."],
         "A",
         "Se o genótipo fosse Vv, esperar-se-ia cerca de 50% de frutos amarelos (vv). Como 100% da progênie foi vermelha (Vv), o genitor era VV."),

        # 25
        ("Por que a ideia popular de que 'o alelo dominante é sempre o mais frequente na população' é cientificamente incorreta à luz da genética de populações?",
         ["Porque a dominância refere-se apenas à relação funcional bioquímica entre alelos no heterozigoto, não guardando relação obrigatória com a frequência alélica no pool gênico.",
          "Porque os alelos recessivos são dotados de mobilidade física e devoram os dominantes no núcleo.",
          "Porque todos os alelos dominantes causam esterilidade imediata no primeiro ano de vida.",
          "Porque o meio ambiente sempre seleciona negativamente os alelos dominantes em animais.",
          "Porque a meiose celular só transmite alelos minúsculos recessivos aos óvulos."],
         "A",
         "Dominância é uma propriedade de expressão bioquímica do alelo (mascara o recessivo no heterozigoto), independente de sua frequência na população."),

        # 26
        ("A polidactilia (presença de dedos extras nas mãos ou pés) na espécie humana é condicionada por um alelo autossômico dominante raro (P), enquanto o fenótipo normal com cinco dedos é condicionado pelo alelo recessivo (p). Se um homem polidáctilo heterozigoto (Pp) casar-se com uma mulher normal (pp), qual a probabilidade de terem um filho com número normal de dedos?",
         ["50% (1/2).",
          "25% (1/4).",
          "75% (3/4).",
          "100%.",
          "Zero (0%)."],
         "A",
         "Cruzamento Pp x pp: gametas P (50%) e p (50%) do pai com p da mãe geram 50% Pp (polidáctilos) e 50% pp (normais)."),

        # 27
        ("Na espécie humana, a capacidade de enrolar a língua em forma de tubo é condicionada por um alelo dominante R, enquanto a incapacidade é devida ao alelo recessivo r. Um homem que não consegue enrolar a língua (rr) casa-se com uma mulher capaz de enrolar a língua cujo pai não conseguia enrolar a língua. Qual é o genótipo da mulher e a chance de terem uma criança não enroladora?",
         ["Genótipo da mulher: Rr; Chance de criança não enroladora: 50% (1/2).",
          "Genótipo da mulher: RR; Chance de criança não enroladora: 0%.",
          "Genótipo da mulher: rr; Chance de criança não enroladora: 100%.",
          "Genótipo da mulher: Rr; Chance de criança não enroladora: 25% (1/4).",
          "Genótipo da mulher: RR; Chance de criança não enroladora: 75% (3/4)."],
         "A",
         "A mulher é capaz (R_) mas herdou r de seu pai recessivo (rr), logo seu genótipo é Rr. Cruzando Rr x rr, a probabilidade de filho rr é de 1/2 (50%)."),

        # 28
        ("Qual evento citológico fundamental ocorrido durante a Meiose I na formação dos gametas explica mecanicamente a Primeira Lei de Mendel (Segregação dos Fatores)?",
         ["A separação física dos cromossomos homólogos durante a Anáfase I.",
          "A duplicação semiconservativa do DNA durante o período S da interfase.",
          "O rompimento das vesículas do Complexo de Golgi na citocinese final.",
          "A descondensação total dos cromossomos na telófase mitótica.",
          "A fusão forçada dos nucléolos na transição da prófase para a metáfase."],
         "A",
         "A segregação mendeliana dos alelos decorre da separação dos pares de cromossomos homólogos durante a Anáfase I da meiose."),

        # 29
        ("Considere a Primeira Lei de Mendel aplicada ao cruzamento entre duas plantas de ervilha heterozigotas para a textura da semente (Rr x Rr), onde sementes lisas (R) dominam sobre rugosas (r). Em uma colheita com exatamente 800 sementes na geração F2, qual é o número esperado de sementes lisas e rugosas, respectivamente?",
         ["600 sementes lisas e 200 sementes rugosas.",
          "400 sementes lisas e 400 sementes rugosas.",
          "800 sementes lisas e zero semente rugosa.",
          "200 sementes lisas e 600 sementes rugosas.",
          "700 sementes lisas e 100 sementes rugosas."],
         "A",
         "A proporção 3:1 de 800 sementes resulta em (3/4)*800 = 600 sementes lisas e (1/4)*800 = 200 sementes rugosas."),

        # 30
        ("Dois coelhos pretos de mesmo fenótipo cruzam entre si e geram uma ninhada com 6 filhotes pretos e 2 filhotes brancos. Sabendo que a cor branca é recessiva em relação à preta, quais são obrigatoriamente os genótipos dos coelhos genitores?",
         ["Ambos são heterozigotos (Bb e Bb).",
          "Ambos são homozigotos dominantes (BB e BB).",
          "Um é homozigoto dominante (BB) e o outro é heterozigoto (Bb).",
          "Ambos são homozigotos recessivos (bb e bb).",
          "A fêmea é heterozigota (Bb) e o macho é homozigoto dominante (BB)."],
         "A",
         "O nascimento de filhotes recessivos brancos (bb) exige que ambos os genitores possuam e transmitam o alelo b. Como eram pretos, ambos são Bb."),

        # 31
        ("Em um aconselhamento genético, um casal procura o médico pois ambos têm histórico familiar de fibrose cística, doença autossômica monogênica recessiva grave. O teste genético molecular revelou que ambos são portadores heterozigotos sadios (Ff). Qual é a probabilidade de esse casal gerar uma criança que seja fenotipicamente saudável (não portadora da doença)?",
         ["3/4 (75%).",
          "1/4 (25%).",
          "1/2 (50%).",
          "100%.",
          "Zero (0%)."],
         "A",
         "Indivíduos saudáveis podem ser FF (1/4) ou Ff (2/4). Somando, 1/4 + 2/4 = 3/4 (75%) dos filhos serão fenotipicamente normais."),

        # 32
        ("Qual é a probabilidade de um casal heterozigoto para o albinismo (Aa x Aa) ter um filho que seja heterozigoto portador sadio (Aa), exatamente com a mesma constituição genética dos pais?",
         ["2/4 = 1/2 (50%).",
          "1/4 (25%).",
          "3/4 (75%).",
          "100%.",
          "Zero (0%)."],
         "A",
         "No cruzamento Aa x Aa, os genótipos são 1/4 AA, 2/4 Aa e 1/4 aa. A probabilidade específica de gerar heterozigoto (Aa) é 2/4 = 1/2 (50%)."),

        # 33
        ("Em ovelhas, a lã branca é condicionada por um alelo dominante B e a lã preta pelo alelo recessivo b. Um criador deseja eliminar o alelo para lã preta de seu rebanho e precisa certificar-se de que seus carneiros reprodutores brancos não carregam o alelo b oculto. Qual procedimento prático ele deve adotar?",
         ["Realizar cruzamento-teste cruzando cada carneiro branco com ovelhas pretas (bb) e descartar reprodutores que gerarem qualquer cordeiro preto.",
          "Alimentar os carneiros com ração enriquecida com cálcio para clarear os pelos.",
          "Cruzar carneiros brancos apenas entre si sem registrar a descendência.",
          "Tosquiar os animais anualmente para remover os folículos recessivos.",
          "Manter os carneiros expostos ao sol do meio-dia para queimar os pigmentos."],
         "A",
         "O cruzamento-teste com fêmeas homozigotas recessivas (bb) revela a presença do alelo oculto b caso nasça algum cordeiro preto (bb)."),

        # 34
        ("A fenilcetonúria (PKU) é um erro inato do metabolismo autossômico recessivo que impede a degradação do aminoácido fenilalanina, detectado precocemente na triagem neonatal pelo Teste do Pezinho. Se um homem com fenilcetonúria (pp) tiver filhos com uma mulher homozigota normal (PP), como será a descendência desse casal?",
         ["100% dos filhos serão fenotipicamente normais, porém todos serão heterozigotos portadores (Pp).",
          "50% dos filhos nascerão com fenilcetonúria e 50% serão normais.",
          "100% dos filhos nascerão com fenilcetonúria grave.",
          "75% dos filhos serão saudáveis e 25% afetados.",
          "Todos os filhos do sexo masculino serão afetados e as filhas serão normais."],
         "A",
         "O cruzamento pp x PP produz 100% de descendentes Pp, os quais possuem fenótipo saudável por carregarem o alelo dominante P."),

        # 35
        ("Como se aplica a regra da multiplicação de probabilidades (Regra do 'E') na genética quando desejamos prever a ocorrência simultânea de dois eventos genéticos independentes?",
         ["Multiplicam-se as probabilidades individuais isoladas de cada evento (P(A e B) = P(A) * P(B)).",
          "Somam-se as probabilidades e subtrai-se a temperatura ambiente média.",
          "Divide-se a probabilidade do pai pela probabilidade da mãe.",
          "Subtrai-se a probabilidade menor da maior elevando o resultado ao quadrado.",
          "Multiplica-se a probabilidade pelo número total de cromossomos da espécie."],
         "A",
         "A probabilidade de eventos independentes ocorrerem simultaneamente é o produto de suas probabilidades individuais (Regra do E: P = P1 * P2)."),

        # 36
        ("Em uma consulta pré-concepcional, um casal clinicamente saudável descobre que ambos são portadores heterozigotos do alelo recessivo causador da fibrose cística (Ff). Ao planejarem sua primeira gravidez, qual é a probabilidade matemática exata de que venha a nascer uma menina E que essa criança herde a doença (genótipo ff)?",
         ["1/8 (12,5%), resultante de 1/2 (probabilidade de ser do sexo feminino) multiplicado por 1/4 (probabilidade de herdar o genótipo ff).",
          "1/4 (25%), pois a determinação cromossômica do sexo biológico independe de alelos autossômicos.",
          "1/2 (50%), em virtude da segregação dos cromossomos sexuais X e Y.",
          "3/8 (37,5%), aplicando a proporção fenotípica mendeliana dominante.",
          "1/16 (6,25%), pela combinação de quatro gametas meióticos simultâneos."],
         "A",
         "A probabilidade de nascer menina é de 1/2 e a de herdar a doença em homozigose recessiva (ff) é de 1/4. P(menina E recessiva) = 1/2 * 1/4 = 1/8 (12,5%)."),

        # 37
        ("Na espécie humana, o lobo da orelha solto é determinado por um alelo dominante L e o lobo da orelha preso (aderente) é determinado pelo alelo recessivo l. Um casal, ambos com lobo solto, tem um primeiro filho com lobo preso (ll). Qual é a probabilidade de o próximo filho desse casal ter o lobo da orelha solto?",
         ["3/4 (75%).",
          "1/4 (25%).",
          "1/2 (50%).",
          "100%.",
          "Zero (0%)."],
         "A",
         "Como geraram um filho ll, ambos os pais são heterozigotos (Ll). A probabilidade de um filho apresentar o fenótipo dominante (lobo solto) é de 3/4 (75%)."),

        # 38
        ("Por que gêmeos monozigóticos (idênticos), que compartilham exatamente o mesmo genótipo por terem se originado do mesmo zigoto, podem apresentar alturas, pesos e comportamentos ligeiramente diferentes na vida adulta?",
         ["Porque o fenótipo resulta da interação do genótipo com os fatores do meio ambiente (como nutrição, atividade física, estresse e estilo de vida).",
          "Porque um dos gêmeos perde metade de seus cromossomos durante o parto.",
          "Porque os genes mudam de lugar no cromossomo a cada dez anos.",
          "Porque a mitose altera as bases nitrogenadas do DNA a cada batimento cardíaco.",
          "Porque a circulação sanguínea converte alelos dominantes em alelos recessivos."],
         "A",
         "O fenótipo é a soma do genótipo com a influência ambiental; variações na dieta, hábitos e epigenética diferenciam gêmeos idênticos."),

        # 39
        ("Em cães labradores, a surdez congênita em determinada linhagem pode ser condicionada por um alelo autossômico recessivo d, enquanto a audição normal é condicionada pelo alelo dominante D. Se cruzarmos um cão heterozigoto ouvinte (Dd) com uma fêmea surda (dd), qual é a probabilidade de nascer um filhote surdo?",
         ["50% (1/2).",
          "25% (1/4).",
          "75% (3/4).",
          "100%.",
          "Zero (0%)."],
         "A",
         "Cruzando Dd x dd: gametas D (50%) e d (50%) com d resultam em 1/2 Dd (ouvintes) e 1/2 dd (surdos), correspondendo a 50%."),

        # 40
        ("Em um heredograma familiar, um homem afetado por uma condição recessiva é representado convencionalmente por qual símbolo gráfico padronizado?",
         ["Um quadrado totalmente preenchido (escuro).",
          "Um círculo em branco (vazio).",
          "Um triângulo com um ponto central.",
          "Um losango cortado por uma linha vertical.",
          "Duas barras paralelas horizontais."],
         "A",
         "Na convenção de heredogramas genéticos, quadrados representam indivíduos do sexo masculino e preenchimento escuro indica indivíduo afetado.")
    ]

    questoes_dificeis = [
        # 41
        ("Em uma espécie vegetal ornamental, a cor das flores é governada por um par de alelos com dominância completa: alelo R condiciona flores vermelhas e alelo r condiciona flores brancas. Um botânico realiza o cruzamento entre duas plantas heterozigotas (Rr x Rr). Dentre a descendência de plantas com flores vermelhas que germinaram, qual é a probabilidade condicional exata de que uma planta vermelha escolhida aleatoriamente seja heterozigota (Rr)?",
         ["2/3 (aproximadamente 66,7%).",
          "1/2 (50,0%).",
          "2/4 = 1/2 (50,0%).",
          "3/4 (75,0%).",
          "1/4 (25,0%)."],
         "A",
         "Identificar o espaço amostral restrito da probabilidade condicional: o enunciado restringe a escolha às plantas com flores vermelhas. Na prole total de Rr x Rr temos 1/4 RR, 2/4 Rr e 1/4 rr. O conjunto das plantas vermelhas é formado por 1 RR e 2 Rr (total de 3 partes).",
         "Calcular a fração de heterozigotos dentro do grupo com fenótipo dominante: como há 2 plantas Rr em um total de 3 plantas vermelhas, a probabilidade condicional P(Rr | vermelha) é de 2/3 (66,7%)."),

        # 42
        ("Um casal normal para a pigmentação da pele e sem histórico prévio de albinismo tem um primeiro filho albino (aa). Eles planejam ter mais dois filhos no futuro. Qual é a probabilidade matemática precisa de que ambos os próximos dois filhos nasçam com pigmentação normal de pele?",
         ["9/16 (56,25%).",
          "3/16 (18,75%).",
          "1/16 (6,25%).",
          "6/16 (37,5%).",
          "3/4 (75,0%)."],
         "A",
         "Deduzir os genótipos dos genitores e a probabilidade por gestação: como tiveram um filho albino (aa), ambos os pais são obrigatoriamente heterozigotos (Aa x Aa). A probabilidade de gerar um filho com pigmentação normal (A_) em qualquer gestação é de 3/4.",
         "Aplicar a regra da multiplicação para eventos independentes sucessivos: o nascimento do segundo filho e do terceiro filho são eventos independentes. P(normal E normal) = P(normal) * P(normal) = 3/4 * 3/4 = 9/16 = 56,25%."),

        # 43
        ("A miopia é uma anomalia refrativa visual que, em certos tipos monogênicos, comporta-se como herança autossômica recessiva (m), enquanto a visão normal é determinada pelo alelo dominante (M). Um homem míope casa-se com uma mulher de visão normal cujo pai era míope. O casal tem três filhos. Qual é a probabilidade de que exatamente dois desses três filhos sejam míopes e um seja normal?",
         ["3/8 (37,5%).",
          "1/8 (12,5%).",
          "1/4 (25,0%).",
          "1/2 (50,0%).",
          "3/16 (18,75%)."],
         "A",
         "Determinar os genótipos do casal e a probabilidade por nascimento: o homem é míope (mm). A mulher tem visão normal (M_) mas herdou m de seu pai míope, sendo heterozigota (Mm). Cruzando mm x Mm, a probabilidade para cada filho é de 1/2 míope (mm) e 1/2 normal (Mm).",
         "Calcular a probabilidade combinatória para a ordem de 2 míopes e 1 normal: o número de combinações de 3 filhos tomados 2 a 2 é C(3,2) = 3 (Míope-Míope-Normal, Míope-Normal-Míope, Normal-Míope-Míope). A probabilidade de cada sequência é (1/2)^2 * (1/2)^1 = 1/8. Multiplicando pelas 3 ordens possíveis: P = 3 * (1/8) = 3/8 = 37,5%."),

        # 44
        ("Considere a Primeira Lei de Mendel e o cruzamento-teste aplicado a linhagens puras de milho. Uma espiga com 1.200 grãos foi obtida a partir do cruzamento-teste entre uma planta de grãos amarelos heterozigota (Aa) e uma planta recessiva de grãos brancos (aa). De acordo com a teoria probabilística e a segregação cromossômica meiótica, qual é o número estatisticamente esperado de grãos amarelos e brancos e qual seria o desvio genético se todos os 1.200 grãos fossem amarelos?",
         ["Esperam-se 600 grãos amarelos e 600 grãos brancos (1:1); caso todos os 1.200 fossem amarelos, refutar-se-ia a heterozigose da planta testada, provando que ela era homozigota dominante (AA).",
          "Esperam-se 900 grãos amarelos e 300 grãos brancos (3:1); a totalidade amarela confirmaria que o milho não obedece à meiose.",
          "Esperam-se 1.200 grãos brancos por dominância materna; a cor amarela seria fruto de infecção bacteriana.",
          "Esperam-se 300 grãos amarelos e 900 grãos brancos; grãos amarelos decorreriam de mutação mitocondrial.",
          "Esperam-se 800 grãos amarelos e 400 grãos brancos por vigor híbrido diploide."],
         "A",
         "Calcular a frequência esperada no cruzamento-teste Aa x aa: a proporção teórica é de 1/2 Aa (amarelos) e 1/2 aa (brancos). Em 1.200 grãos: 0,5 * 1.200 = 600 grãos amarelos e 600 grãos brancos.",
         "Interpretar a hipótese nula de 1.200 grãos amarelos: o nascimento exclusivo de fenótipo dominante em amostra grande demonstra com certeza estatística absoluta que o genitor de teste era homozigoto puro AA (AA x aa -> 100% Aa), e não heterozigoto."),

        # 45
        ("A anemia falciforme é uma hemoglobinopatia autossômica monogênica recessiva grave condicionada pelo alelo beta-globina mutante HbS, enquanto o alelo normal é HbA. Indivíduos heterozigotos (HbA/HbS) possuem o chamado 'Traço Falciforme': são clinicamente saudáveis e assintomáticos em condições normais e exibem resistência natural à infecção grave pela malária (Plasmodium falciparum). Em uma região hiperendêmica para malária na África subsaariana, qual fenômeno evolutivo mantém o alelo deletério HbS em frequências elevadas na população?",
         ["Vantagem do Heterozigoto (Sobredominância), onde indivíduos heterozigotos HbA/HbS possuem maior aptidão biológica reprodutiva que ambos os homozigotos.",
          "Deriva genética aleatória decorrente de efeito fundador com perda de alelos normais.",
          "Herança ligada ao cromossomo Y que impede a transmissão do alelo para mulheres.",
          "Epistasia dominante pura que elimina a tradução de RNA mensageiro defeituoso.",
          "Mutações somáticas induzidas pelo veneno de mosquitos do gênero Anopheles."],
         "A",
         "Analisar o valor adaptativo dos três genótipos no ambiente com malária: homozigotos recessivos (HbS/HbS) sofrem de anemia falciforme severa e mortalidade precoce; homozigotos normais (HbA/HbA) são altamente suscetíveis à malária letal.",
         "Concluir sobre a seleção balanceadora: heterozigotos (HbA/HbS) não desenvolvem anemia falciforme grave e são protegidos contra a forma cerebral da malária, sobrevivendo e se reproduzindo mais. Essa superioridade adaptativa é a clássica Vantagem do Heterozigoto, mantendo o polimorfismo equilibrado na população."),

        # 46
        ("Um casal planeja ter quatro filhos. Sabendo que tanto o homem quanto a mulher são heterozigotos portadores de um alelo autossômico recessivo para albinismo (Aa x Aa), qual é a probabilidade exata de que esse casal venha a ter quatro filhos com pigmentação de pele rigorosamente normal?",
         ["81/256 (aproximadamente 31,64%).",
          "1/256 (aproximadamente 0,39%).",
          "27/64 (aproximadamente 42,19%).",
          "3/4 (75,0%).",
          "1/16 (6,25%)."],
         "A",
         "Identificar a probabilidade individual de cada gestação: para cada nascimento do casal Aa x Aa, a probabilidade de ter filho com pigmentação normal (AA ou Aa) é P(normal) = 3/4.",
         "Aplicar a regra do produto para quatro nascimentos independentes consecutivos: P(4 normais) = (3/4) * (3/4) * (3/4) * (3/4) = (3/4)^4 = 81 / 256 = 0,3164 (31,64%)."),

        # 47
        ("Em camundongos, a coloração amarela da pelagem é condicionada por um alelo dominante AY, enquanto a cor preta/selvagem é condicionada pelo alelo recessivo A. Contudo, o alelo AY é um gene letal embrionário recessivo: embriões homozigotos dominantes (AY AY) morrem ainda na fase uterina pré-implantação. Ao cruzar dois camundongos amarelos (AY A x AY A), qual será a proporção fenotípica observada entre os filhotes sobreviventes que nascerem vivos?",
         ["2 camundongos amarelos para 1 camundongo preto (proporção 2:1).",
          "3 camundongos amarelos para 1 camundongo preto (proporção 3:1).",
          "1 camundongo amarelo para 1 camundongo preto (proporção 1:1).",
          "100% de camundongos pretos sobreviventes.",
          "1 amarelo para 2 manchados para 1 preto."],
         "A",
         "Montar o cruzamento genotípico teórico: AY A x AY A produz 1/4 AY AY, 2/4 AY A e 1/4 A A.",
         "Eliminar a classe letal embrionária: os embriões homozigotos AY AY morrem no útero e não nascem. O espaço amostral dos nascidos vivos reduz-se a 3 partes: 2 partes de AY A (amarelos) e 1 parte de A A (pretos). Portanto, a proporção fenotípica dos filhotes vivos é de 2:1."),

        # 48
        ("Um geneticista estuda a herança da sensibilidade gustativa à substância química feniltiocarbamida (PTC) em humanos, condicionada por um alelo dominante T (indivíduos sensíveis/degustadores: T_), enquanto o alelo recessivo t condiciona insensibilidade gustativa (não degustadores: tt). Um casal, ambos degustadores do PTC, tem um filho não degustador. Se esse casal tiver mais duas filhas, qual é a probabilidade de que AMBAS as filhas sejam sensíveis ao PTC?",
         ["9/16 (56,25%).",
          "1/16 (6,25%).",
          "3/16 (18,75%).",
          "3/4 (75,0%).",
          "1/4 (25,0%)."],
         "A",
         "Deduzir os genótipos dos pais: como geraram um filho tt, ambos os degustadores são obrigatoriamente heterozigotos (Tt x Tt). A probabilidade de cada filho ser sensível (T_) é de 3/4.",
         "Calcular a probabilidade conjunta para as duas filhas: a condição já especificou o sexo ('duas filhas'), cabendo calcular a probabilidade de ambas manifestarem o fenótipo sensível. P(sensível E sensível) = 3/4 * 3/4 = 9/16 = 56,25%."),

        # 49
        ("A acondroplasia (forma mais comum de nanismo desproporcional humano) é causada por uma mutação com ganho de função no gene FGFR3, comportando-se como herança autossômica dominante (D). Indivíduos homozigotos dominantes (DD) sofrem de displasia esquelética grave e morrem precocemente no período neonatal (letalidade homozigótica). Indivíduos afetados sobreviventes são sempre heterozigotos (Dd), enquanto pessoas de estatura normal são homozigotas recessivas (dd). Se dois indivíduos acondroplásicos (Dd x Dd) se casarem, qual a probabilidade de gerarem uma criança viva com estatura normal?",
         ["1/3 (aproximadamente 33,3%).",
          "1/4 (25,0%).",
          "1/2 (50,0%).",
          "2/3 (66,7%).",
          "Zero (0%)."],
         "A",
         "Construir os genótipos da concepção: Dd x Dd origina 1/4 DD (letal neonatal), 2/4 Dd (acondroplásicos vivos) e 1/4 dd (estatura normal viva).",
         "Restringir a amostra aos descendentes viáveis pós-natais: desconsiderando a classe letal inviável DD, restam 3 possibilidades viáveis (2 Dd e 1 dd). A probabilidade de ter uma criança viva com estatura normal (dd) é de 1/3 (33,3%)."),

        # 50
        ("Em plantas de ervilha de jardim, o alelo B determina flores púrpuras e o alelo b determina flores brancas. Um agricultor colhe 1.600 sementes provenientes do cruzamento entre duas plantas heterozigotas (Bb x Bb) e planta todas elas. Ao florescerem, ele seleciona aleatoriamente apenas as plantas de flores púrpuras. Se ele cruzar uma dessas plantas púrpuras com uma planta recessiva de flores brancas (bb), qual é a probabilidade global de que esse cruzamento-teste gere descendência com flores brancas?",
         ["1/3 (aproximadamente 33,3%).",
          "1/2 (50,0%).",
          "1/4 (25,0%).",
          "2/3 (66,7%).",
          "Zero (0%)."],
         "A",
         "Determinar a composição da população de flores púrpuras: na progênie Bb x Bb, as plantas púrpuras são 1/3 BB e 2/3 Bb.",
         "Calcular a probabilidade do cruzamento-teste produzir flores brancas: para produzir flores brancas (bb) ao cruzar com bb, a planta púrpura deve ser obrigatoriamente heterozigota Bb (probabilidade 2/3). O cruzamento Bb x bb tem 1/2 de chance de gerar filho bb. Portanto: P = P(escolher Bb) * P(filho bb | Bb) = (2/3) * (1/2) = 2/6 = 1/3 (33,3%)."),

        # 51
        ("Considere um heredograma no qual uma mulher fenotipicamente normal (II-2), filha de pais normais mas cujo irmão biológico tem albinismo (aa), casa-se com um homem normal sem casos de albinismo na família (homozigoto AA confirmado por teste genético). Qual é a probabilidade de esse casal vir a ter uma criança albina?",
         ["Zero (0%), pois o pai homozigoto dominante (AA) transmitirá infalivelmente um alelo A para todos os seus filhos, garantindo fenótipo normal em 100% da prole.",
          "1/4 (25%), em razão de a mãe possuir histórico familiar da doença.",
          "1/8 (12,5%), resultante da multiplicação dos alelos dos avós maternos.",
          "1/6 (16,7%), considerando a probabilidade de a mãe ser heterozigota.",
          "50% (1/2), por se tratar de cruzamento entre portador e normal."],
         "A",
         "Avaliar a probabilidade genotípica da mãe II-2: como tem fenótipo normal e pais heterozigotos (Aa x Aa), ela tem 2/3 de chance de ser portadora heterozigota (Aa).",
         "Analisar o genótipo do pai e a expressão na prole: o pai é comprovadamente AA. Qualquer gameta materno (seja A ou a) será fecundado por um espermatozoide contendo o alelo A do pai. Os genótipos dos filhos serão AA ou Aa, ambos com pigmentação de pele 100% normal. Logo, a chance de filho albino (aa) é rigorosamente zero."),

        # 52
        ("A braquidactilia (encurtamento congênito dos dedos das mãos) é herdada como caráter autossômico dominante B. Um homem com braquidactilia, cuja mãe possuía mãos com dedos perfeitamente normais, casa-se com uma mulher normal (bb). O casal planeja ter três filhos. Qual é a probabilidade exata de que os três filhos nasçam todos com braquidactilia?",
         ["1/8 (12,5%).",
          "1/4 (25,0%).",
          "3/8 (37,5%).",
          "1/16 (6,25%).",
          "1/2 (50,0%)."],
         "A",
         "Determinar os genótipos do casal: o homem é afetado (B_) mas sua mãe era normal (bb), logo ele herdou b e é heterozigoto (Bb). A esposa é normal (bb). No cruzamento Bb x bb, a chance de cada filho ter braquidactilia (Bb) é de 1/2.",
         "Calcular a probabilidade dos três filhos afetados: P = (1/2) * (1/2) * (1/2) = (1/2)^3 = 1/8 = 12,5%."),

        # 53
        ("Em experimentos genéticos com a mosca-das-frutas (Drosophila melanogaster), o comprimento das asas pode ser normal/longo (alelo dominante V) ou vestigial/curto (alelo recessivo v). Um pesquisador cruza um macho heterozigoto de asas longas (Vv) com uma fêmea de asas vestigiais (vv) e obtém 400 moscas descendentes. Ele aplica o teste estatístico de Qui-Quadrado (chi^2 = somatório de (Observado - Esperado)^2 / Esperado) para avaliar a hipótese mendeliana. Se ele contou exatamente 210 moscas de asas longas e 190 moscas de asas vestigiais, qual é o valor calculado de Qui-Quadrado?",
         ["chi^2 = 1,00.",
          "chi^2 = 0,50.",
          "chi^2 = 2,00.",
          "chi^2 = 0,05.",
          "chi^2 = 4,00."],
         "A",
         "Calcular as frequências esperadas sob a hipótese de segregação 1:1: para 400 moscas, Esperado(longas) = 200 e Esperado(vestigiais) = 200.",
         "Calcular o Qui-Quadrado: chi^2 = [(210 - 200)^2 / 200] + [(190 - 200)^2 / 200] = [10^2 / 200] + [(-10)^2 / 200] = [100 / 200] + [100 / 200] = 0,50 + 0,50 = 1,00. Esse valor baixo confirma a aderência aos princípios mendelianos (p > 0,05)."),

        # 54
        ("A surdez hereditária não sindrômica pode ser causada por mutações autossômicas recessivas no gene da conexina 26 (DFNB1). Um casal de indivíduos com audição normal, primos em primeiro grau, procura aconselhamento genético. O avô comum desse casal era sabidamente heterozigoto portador da mutação para surdez (Dd). Qual é o risco genético preliminar de o primeiro filho desse casal consanguíneo nascer com surdez recessiva por herança do alelo do avô comum?",
         ["1/64 (aproximadamente 1,56%).",
          "1/16 (6,25%).",
          "1/32 (3,125%).",
          "1/4 (25,0%).",
          "1/128 (0,78%)."],
         "A",
         "Rastrear a probabilidade de transmissão do alelo d do avô para os pais: a chance de o avô transmitir o alelo d para o pai do marido é 1/2; a chance de o pai transmitir para o marido é 1/2 (P(marido Dd) = 1/2 * 1/2 = 1/4). Da mesma forma, pelo ramo materno, a chance de a esposa ser Dd é 1/2 * 1/2 = 1/4.",
         "Calcular a probabilidade de o filho herdar ambos os alelos d: se ambos forem heterozigotos, a chance de um filho nascer surdo (dd) é 1/4. Multiplicando todas as probabilidades: P = P(marido Dd) * P(esposa Dd) * P(filho dd) = (1/4) * (1/4) * (1/4) = 1/64 = 1,56%."),

        # 55
        ("Na espécie humana, o daltonismo é uma condição recessiva ligada ao cromossomo X (Xd), enquanto a visão cromática normal é condicionada pelo alelo dominante (XD). Um homem daltônico (Xd Y) casa-se com uma mulher com visão normal homozigota (XD XD). Qual será a probabilidade de esse casal gerar: (1) um filho homem daltônico e (2) uma filha mulher daltônica?",
         ["Filho homem daltônico = 0%; Filha mulher daltônica = 0% (todas as filhas serão heterozigotas portadoras sadias XD Xd).",
          "Filho homem daltônico = 50%; Filha mulher daltônica = 50%.",
          "Filho homem daltônico = 100%; Filha mulher daltônica = 0%.",
          "Filho homem daltônico = 25%; Filha mulher daltônica = 75%.",
          "Filho homem daltônico = 0%; Filha mulher daltônica = 100%."],
         "A",
         "Identificar a herança dos cromossomos sexuais dos genitores: o pai daltônico (Xd Y) doa seu cromossomo Y para todos os filhos homens e seu cromossomo Xd para todas as filhas mulheres. A mãe doa um cromossomo XD para todos os filhos de ambos os sexos.",
         "Concluir as probabilidades: os filhos homens receberão XD da mãe e Y do pai (XD Y), sendo 100% com visão normal (0% daltônicos). As filhas receberão XD da mãe e Xd do pai (XD Xd), sendo 100% heterozigotas com visão normal (0% daltônicas). Logo, a probabilidade de qualquer filho nascer daltônico nesse casal é zero."),

        # 56
        ("Em um caso médico-legal de investigação de paternidade, a mãe de uma criança pertence ao grupo sanguíneo O (genótipo ii) e a criança pertence ao grupo sanguíneo A (genótipo IA i). Dentre os três homens apontados como supostos pais biológicos, qual deles pode ser categoricamente EXCLUÍDO da paternidade sem qualquer dúvida biológica?",
         ["Um homem pertencente ao grupo sanguíneo O (genótipo ii).",
          "Um homem pertencente ao grupo sanguíneo AB (genótipo IA IB).",
          "Um homem pertencente ao grupo sanguíneo A (genótipo IA IA ou IA i).",
          "Um homem pertencente ao grupo sanguíneo heterozigoto IA i.",
          "Nenhum homem pode ser excluído pelo sistema ABO."],
         "A",
         "Determinar a contribuição alélica materna e paterna: a mãe é do grupo O (ii) e doou obrigatoriamente o alelo recessivo i para a criança. A criança possui genótipo IA i, de modo que o alelo IA foi obrigatoriamente herdado do pai biológico.",
         "Concluir sobre a exclusão de paternidade: o verdadeiro pai biológico deve possuir pelo menos um alelo IA em seu genótipo (pode ser do grupo A ou AB). Um homem do grupo O possui genótipo ii e não tem o alelo IA para transmitir, sendo formal e categoricamente excluído da paternidade."),

        # 57
        ("Um criador de cães cruza dois indivíduos de raça pura: um macho preto homozigoto (BB) com uma fêmea marrom homozigota (bb). Ele obtém uma ninhada F1 de 8 filhotes pretos heterozigotos (Bb). Em seguida, cruza dois desses irmãos da F1 entre si para produzir a geração F2. Se na F2 nascerem exatamente 4 filhotes, qual é a probabilidade estatística de que nasçam exatamente 3 filhotes pretos e 1 filhote marrom, obedecendo perfeitamente à clássica proporção mendeliana 3:1 em uma ninhada real?",
         ["108/256 (aproximadamente 42,19%).",
          "3/4 (75,0%).",
          "81/256 (aproximadamente 31,64%).",
          "27/64 (aproximadamente 42,19%).",
          "1/4 (25,0%)."],
         "A",
         "Definir a probabilidade por filhote no cruzamento Bb x Bb: probabilidade de filhote preto (B_) = p = 3/4; probabilidade de filhote marrom (bb) = q = 1/4.",
         "Aplicar a distribuição binomial para 3 pretos e 1 marrom em 4 nascimentos: P = C(4,3) * p^3 * q^1 = 4 * (3/4)^3 * (1/4)^1 = 4 * (27/64) * (1/4) = 4 * 27 / 256 = 108 / 256 = 0,421875 = 42,19%."),

        # 58
        ("Considere um gene autossômico com dominância incompleta em plantas da espécie boca-de-leão (Antirrhinum majus): homozigotos CV CV produzem flores vermelhas, homozigotos CB CB produzem flores brancas, e heterozigotos CV CB manifestam um fenótipo intermediário com flores cor-de-rosa. Se cruzarmos duas plantas de flores cor-de-rosa (CV CB x CV CB), quais serão as proporções genotípicas e fenotípicas observadas na progênie, respectivamente?",
         ["Proporção Genotípica = 1 CV CV : 2 CV CB : 1 CB CB; Proporção Fenotípica = 1 Vermelha : 2 Cor-de-rosa : 1 Branca (ambas idênticas 1:2:1).",
          "Proporção Genotípica = 3 : 1; Proporção Fenotípica = 3 Vermelhas : 1 Branca.",
          "Proporção Genotípica = 1 : 1; Proporção Fenotípica = 100% de flores cor-de-rosa.",
          "Proporção Genotípica = 1 : 2 : 1; Proporção Fenotípica = 3 Cor-de-rosa : 1 Branca.",
          "Proporção Genotípica = 100% CV CB; Proporção Fenotípica = 100% Vermelha."],
         "A",
         "Analisar o mecanismo de dominância incompleta: no heterozigoto não ocorre dominância estrita de um alelo sobre outro; a quantidade de pigmento produzida pelo único alelo CV gera fenótipo intermediário rosa.",
         "Concluir as proporções do cruzamento CV CB x CV CB: genótipos são 1/4 CV CV, 2/4 CV CB e 1/4 CB CB (1:2:1). Como cada genótipo expressa um fenótipo visualmente distinto, a proporção fenotípica espelha exatamente a proporção genotípica: 1 Vermelha (25%) : 2 Rosa (50%) : 1 Branca (25%)."),

        # 59
        ("A Doença de Huntington é uma patologia neurodegenerativa progressiva tardia transmitida como herança autossômica dominante (H). Ela manifesta seus primeiros sintomas neurológicos motores e cognitivos tipicamente entre os 35 e 50 anos de idade. Um jovem de 20 anos, assintomático, descobre que seu pai de 45 anos acaba de ser diagnosticado clinicamente com a Doença de Huntington (genótipo Hh). Sua mãe é comprovadamente homozigota normal (hh). Qual é a probabilidade biológica a priori de esse jovem ter herdado o alelo mutante causador da doença de seu pai?",
         ["50% (1/2).",
          "100%, pois a herança dominante afeta invariavelmente todos os filhos homens.",
          "25% (1/4), em virtude de sua idade jovem e ausência de sintomas.",
          "Zero (0%), pois sintomas não manifestados aos 20 anos indicam ausência do gene.",
          "75% (3/4), aplicando a proporção mendeliana geral de dominância."],
         "A",
         "Identificar o cruzamento genético: o pai afetado é heterozigoto Hh e a mãe é normal hh (Hh x hh).",
         "Calcular a probabilidade de transmissão mendeliana: o pai produz 50% de gametas com o alelo H e 50% com o alelo h. Como a mãe só fornece h, a probabilidade a priori de o filho herdar o alelo dominante H e desenvolver a doença na idade madura é rigorosamente de 1/2 (50%), ilustrando o impacto ético e psicológico do aconselhamento genético em doenças de manifestação tardia."),

        # 60
        ("Em um experimento de genética mendeliana clássica, um pesquisador analisa duas características contrastantes em ervilhas: a cor da vagem (alelo V dominante = verde; alelo v recessivo = amarela) e a forma da vagem (alelo I dominante = inflada; alelo i recessivo = comprimida/sulcada). Ao cruzar uma linhagem pura verde e inflada (VV II) com uma linhagem pura amarela e comprimida (vv ii), obtém 100% de plantas duplo-heterozigotas na geração F1 (Vv Ii). Na autofecundação da geração F1 (Vv Ii x Vv Ii), considerando que esses dois genes se segregam de forma totalmente independente (Segunda Lei de Mendel), qual é a proporção fenotípica clássica esperada na geração F2?",
         ["9 Verdes e Infladas : 3 Verdes e Comprimidas : 3 Amarelas e Infladas : 1 Amarela e Comprimida (proporção di-híbrida 9:3:3:1).",
          "3 Verdes e Infladas : 1 Amarela e Comprimida (proporção 3:1).",
          "1 Verde e Inflada : 2 Intermediárias : 1 Amarela e Comprimida (proporção 1:2:1).",
          "1 Verde e Inflada : 1 Verde e Comprimida : 1 Amarela e Inflada : 1 Amarela e Comprimida (proporção 1:1:1:1).",
          "12 Verdes e Infladas : 3 Amarelas e Infladas : 1 Amarela e Comprimida (proporção 12:3:1)."],
         "A",
         "Compreender a Segunda Lei de Mendel (Segregação Independente): os alelos de dois ou mais genes localizados em cromossomos homólogos diferentes segregam-se independentemente na formação dos gametas.",
         "Calcular o produto das proporções monoíbridas independentes: para cada gene temos a proporção (3/4 Dominante + 1/4 Recessivo). Multiplicando as duas proporções: (3/4 V_ + 1/4 vv) * (3/4 I_ + 1/4 ii) = 9/16 V_I_ (Verde Inflada) + 3/16 V_ii (Verde Comprimida) + 3/16 vvI_ (Amarela Inflada) + 1/16 vvii (Amarela Comprimida), consagrando a clássica proporção fenotípica 9:3:3:1 da di-hibridismo mendeliano.")
    ]

    # Construção do documento
    linhas = []
    linhas.append("---")
    linhas.append('série: "9º Ano"')
    linhas.append('disciplina: "Ciências"')
    linhas.append('unidade_temática: "Vida e evolução"')
    linhas.append('objeto_de_conhecimento: "Hereditariedade e genética mendeliana"')
    linhas.append("habilidades:")
    linhas.append('  - "EF09CI08"')
    linhas.append('ebook_fonte: "content/fundamental-2/9-ano/ciencias/cap-08-hereditariedade-genetica-mendeliana/ebooks/ef09ci08.md"')
    linhas.append("total_exercicios: 60")
    linhas.append('distribuicao: "20 básicos, 20 intermediários, 20 difíceis"')
    linhas.append('nivel_dificuldade: "Gradual (Básico ao Difícil)"')
    linhas.append('tempo_estimado_resolucao: "120 minutos"')
    linhas.append('status_de_revisao: "Homologado"')
    linhas.append("palavras_chave:")
    linhas.append('  - "hereditariedade"')
    linhas.append('  - "Gregor Mendel"')
    linhas.append('  - "Primeira Lei de Mendel"')
    linhas.append('  - "alelos dominantes e recessivos"')
    linhas.append('  - "genótipo e fenótipo"')
    linhas.append('  - "Quadro de Punnett"')
    linhas.append("fonte_bibliografica:")
    linhas.append('  - "AMABIS, José Mariano; MARTHO, Gilberto Rodrigues. Biologia das Populações. 4. ed. São Paulo: Moderna, 2016."')
    linhas.append('  - "BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC): Educação é a Base. Brasília: MEC/SEB, 2018."')
    linhas.append('  - "GRIFFITHS, Anthony J. F. et al. Introdução à Genética. 11. ed. Rio de Janeiro: Guanabara Koogan, 2016."')
    linhas.append('  - "PIERCE, Benjamin A. Genética: Um Enfoque Conceitual. 5. ed. Rio de Janeiro: Guanabara Koogan, 2016."')
    linhas.append('  - "SNUSTAD, D. Peter; SIMMONS, Michael J. Fundamentos de Genética. 7. ed. Rio de Janeiro: Guanabara Koogan, 2017."')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios: Hereditariedade e Genética Mendeliana\n")

    # BÁSICAS 1 a 20
    linhas.append("## Nível Básico (Questões 01 a 20)\n")
    letras = ["A", "B", "C", "D", "E"]
    for i, (enun, alts, gab, exp) in enumerate(questoes_basicas, 1):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF09CI08 | dificuldade: basico | objeto: Hereditariedade e genética mendeliana -->")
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
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF09CI08 | dificuldade: intermediario | objeto: Hereditariedade e genética mendeliana -->")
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
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF09CI08 | dificuldade: dificil | objeto: Hereditariedade e genética mendeliana -->")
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
    linhas.append("- GRIFFITHS, Anthony J. F. et al. **Introdução à Genética**. 11. ed. Rio de Janeiro: Guanabara Koogan, 2016.")
    linhas.append("- PIERCE, Benjamin A. **Genética: Um Enfoque Conceitual**. 5. ed. Rio de Janeiro: Guanabara Koogan, 2016.")
    linhas.append("- SNUSTAD, D. Peter; SIMMONS, Michael J. **Fundamentos de Genética**. 7. ed. Rio de Janeiro: Guanabara Koogan, 2017.\n")

    conteudo = "\n".join(linhas)

    with open("temp_draft.md", "w", encoding="utf-8") as f:
        f.write(conteudo)
    print("temp_draft.md gerado com sucesso para o Cap 08!")

if __name__ == "__main__":
    main()

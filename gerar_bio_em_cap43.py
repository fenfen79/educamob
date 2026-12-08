# -*- coding: utf-8 -*-
"""
Script de Geração e Homologação - Biologia Ensino Médio
Capítulo 43: Genética III - Alelos Múltiplos e Grupos Sanguíneos (ABO, Rh e Bombaim)
Padrão-Ouro Educamob / ENEM e Grandes Vestibulares (15 a 17 anos).
"""

import sys
import os
import subprocess

raw_questoes = [
    # =========================================================================
    # NÍVEL BÁSICO (Questões 1 a 20) — 1 passo cognitivo
    # =========================================================================
    {
        "enunciado": "A polialelia (ou alelos múltiplos) é um fenômeno genético caracterizado pela existência de:",
        "correta": "Três ou mais alelos diferentes para o mesmo gene na população, embora cada indivíduo diploide herde apenas dois.",
        "distratores": [
            "Centenas de genes atuando no mesmo cromossomo para formar um único tipo de glóbulo branco.",
            "Um par de alelos que perde a capacidade de sofrer segregação durante a primeira divisão meiótica.",
            "Apenas dois alelos na população inteira, os quais se fundem de forma irreversível na fertilização.",
            "Cromossomos sexuais extras em todos os indivíduos que herdam características recessivas."
        ],
        "res": "Na polialelia, existem três ou mais versões alélicas de um mesmo gene dispersas na população da espécie, mas cada indivíduo diploide recebe apenas dois alelos (um de origem materna e outro paterna)."
    },
    {
        "enunciado": "Na herança da cor da pelagem de coelhos, a ordem de dominância entre os quatro alelos é expressa por:",
        "correta": "Aguti ($C$) > Chinchila ($c^{ch}$) > Himalaia ($c^h$) > Albino ($c$).",
        "distratores": [
            "Albino ($c$) > Himalaia ($c^h$) > Chinchila ($c^{ch}$) > Aguti ($C$).",
            "Aguti ($C$) = Chinchila ($c^{ch}$) = Himalaia ($c^h$) = Albino ($c$) por codominância total.",
            "Himalaia ($c^h$) > Aguti ($C$) > Albino ($c$) > Chinchila ($c^{ch}$).",
            "Chinchila ($c^{ch}$) > Albino ($c$) > Aguti ($C$) > Himalaia ($c^h$)."
        ],
        "res": "A série alélica da pelagem em coelhos tem hierarquia clara de dominância: o alelo selvagem/aguti ($C$) domina todos; chinchila ($c^{ch}$) domina himalaia e albino; himalaia ($c^h$) domina albino ($c$)."
    },
    {
        "enunciado": "Qual é o genótipo obrigatório de um coelho albino (pelagem inteiramente branca e olhos avermelhados)?",
        "correta": "cc (homozigoto recessivo duplo para o alelo albino).",
        "distratores": [
            "CC (homozigoto dominante puro aguti).",
            "$c^{ch}c$ (heterozigoto portador de chinchila).",
            "$c^h c^h$ (homozigoto para o padrão himalaia).",
            "Cc (heterozigoto aguti com gene recessivo)."
        ],
        "res": "Como o alelo albino ($c$) é o último na hierarquia de dominância (recessivo em relação a todos os demais), o fenótipo albino só se manifesta em homozigose recessiva ($cc$)."
    },
    {
        "enunciado": "No sistema sanguíneo ABO humano, quantos alelos principais determinam a formação dos quatro grupos sanguíneos na população?",
        "correta": "Três alelos: $I^A$, $I^B$ e $i$.",
        "distratores": [
            "Dois alelos apenas: A e B com dominância completa.",
            "Quatro alelos independentes: A, B, AB e O.",
            "Seis alelos distribuídos em três cromossomos sexuais.",
            "Apenas um único alelo que sofre mutação a cada doação de sangue."
        ],
        "res": "O sistema ABO é condicionado por três alelos múltiplos: $I^A$, $I^B$ e $i$. Entre $I^A$ e $I^B$ há codominância, e ambos dominam completamente o alelo recessivo $i$."
    },
    {
        "enunciado": "Indivíduos pertencentes ao grupo sanguíneo AB apresentam em suas hemácias e em seu plasma, respectivamente:",
        "correta": "Aglutinogênios A e B nas hemácias, e nenhuma aglutinina (nem anti-A nem anti-B) no plasma.",
        "distratores": [
            "Nenhum aglutinogênio nas hemácias, e aglutininas anti-A e anti-B no plasma sanguíneo.",
            "Apenas aglutinogênio A nas hemácias e aglutinina anti-B dissolvida no plasma.",
            "Apenas aglutinogênio B nas hemácias e aglutinina anti-A dissolvida no plasma.",
            "Aglutinogênios A e B nas hemácias e ambas as aglutininas anti-A e anti-B no plasma."
        ],
        "res": "Pessoas do tipo AB expressam tanto o antígeno A quanto o B na membrana de seus glóbulos vermelhos; por isso, não produzem aglutininas anti-A nem anti-B em seu plasma."
    },
    {
        "enunciado": "Qual grupo sanguíneo do sistema ABO é considerado doador universal de hemácias em transfusões de emergência?",
        "correta": "Grupo O, pois suas hemácias não possuem aglutinogênios A nem B para serem atacados.",
        "distratores": [
            "Grupo AB, pois suas hemácias possuem todos os tipos de açúcares protetores de membrana.",
            "Grupo A, pois apresenta anticorpos capazes de neutralizar qualquer hemácia invasora.",
            "Grupo B, pois suas aglutininas estimulam a regeneração celular imediata do receptor.",
            "Qualquer grupo sanguíneo, pois o plasma receptor neutraliza antígenos em segundos."
        ],
        "res": "As hemácias do sangue tipo O não possuem os aglutinogênios A e B; portanto, não sofrem aglutinação pelos anticorpos anti-A ou anti-B do receptor, sendo o doador universal de concentrado de hemácias."
    },
    {
        "enunciado": "Ao analisar a capacidade de receber transfusões de hemácias de qualquer doador humano sem sofrer aglutinação intravascular, qual classificação sanguínea atua como receptora universal?",
        "correta": "Grupo AB, porque não possui aglutininas anti-A nem anti-B no plasma para aglutinar hemácias doadas.",
        "distratores": [
            "Grupo O, porque seu plasma dissolve rapidamente qualquer tipo de sangue recebido.",
            "Grupo A, porque só reage contra o sangue de animais de outras espécies biológicas.",
            "Grupo B, porque suas hemácias possuem receptores universais para íons de cálcio.",
            "Apenas indivíduos do sexo masculino com genótipo homozigoto dominante puro."
        ],
        "res": "Indivíduos do tipo AB não apresentam aglutininas livres em seu plasma circulante; por conseguinte, podem receber hemácias de doadores dos tipos A, B, AB ou O."
    },
    {
        "enunciado": "O sistema Rh é determinado geneticamente por um par de alelos com dominância completa. O fenótipo Rh positivo (Rh+) corresponde aos genótipos:",
        "correta": "$RR$ (homozigoto dominante) ou $Rr$ (heterozigoto).",
        "distratores": [
            "$rr$ (homozigoto recessivo) exclusivamente.",
            "$I^A I^B$ por herança codominante ligada ao X.",
            "$Rh^+ Rh^-$ sem expressar antígenos nas hemácias.",
            "$dd$ com ausência completa de proteína D."
        ],
        "res": "O alelo que determina a presença do antígeno D (Rh+) é dominante ($R$). Indivíduos Rh+ podem ser homozigotos dominantes ($RR$) ou heterozigotos ($Rr$), enquanto os Rh- são homozigotos recessivos ($rr$)."
    },
    {
        "enunciado": "Diferentemente do sistema ABO, indivíduos com sangue Rh negativo normalmente NÃO possuem anticorpos anti-Rh prontos no plasma. Eles só passam a produzi-los após:",
        "correta": "Sensibilização prévia, provocada pelo contato direto com sangue Rh positivo (transfusão ou parto).",
        "distratores": [
            "Consumo excessivo de alimentos ricos em proteínas animais e ferro durante a infância.",
            "Picada de insetos hematófagos infectados por vírus da família dos retrovírus.",
            "Exposição continuada à radiação solar ultravioleta nos membros inferiores.",
            "Prática regular de exercícios físicos aeróbicos de alta intensidade na juventude."
        ],
        "res": "Os anticorpos anti-Rh (anti-D) são imunes e não naturais: o indivíduo Rh negativo só os sintetiza após ser sensibilizado pelo contato prévio com hemácias Rh positivas portadoras do antígeno D."
    },
    {
        "enunciado": "A eritroblastose fetal (doença hemolítica do recém-nascido) pode ocorrer quando há incompatibilidade para o fator Rh na seguinte combinação familiar:",
        "correta": "Mãe Rh negativa, pai Rh positivo e feto Rh positivo.",
        "distratores": [
            "Mãe Rh positiva, pai Rh negativo e feto Rh negativo.",
            "Mãe Rh positiva, pai Rh positivo e feto Rh positivo.",
            "Mãe Rh negativa, pai Rh negativo e feto Rh negativo.",
            "Mãe e feto com exatamente o mesmo grupo sanguíneo e fator Rh."
        ],
        "res": "A eritroblastose fetal ocorre quando uma mãe Rh- gesta um concepto Rh+ (herdado de pai Rh+). Após sensibilização (geralmente no primeiro parto), anticorpos IgG maternos anti-Rh atravessam a placenta em gestação posterior de feto Rh+."
    },
    {
        "enunciado": "Qual procedimento profilático médico é aplicado rotineiramente na mãe Rh negativa logo após o primeiro parto de um bebê Rh positivo para evitar a eritroblastose em gestações futuras?",
        "correta": "Aplicação de injeção de imunoglobulina anti-Rh (soro com anticorpos anti-D) até 72 horas após o parto.",
        "distratores": [
            "Transfusão total de todo o volume de sangue da mãe substituindo-o por sangue tipo O negativo.",
            "Administração de vacina oral contendo hemácias Rh positivas atenuadas em solução salina.",
            "Cirurgia preventiva de retirada do baço e das paratireoides maternas no pós-parto imediato.",
            "Tratamento contínuo com antibióticos de largo espectro durante todo o período de amamentação."
        ],
        "res": "A injeção de anticorpos anti-Rh destroi rapidamente as hemácias fetais Rh+ que caíram na circulação materna durante o parto, antes que o sistema imunológico da mãe seja sensibilizado e crie células de memória."
    },
    {
        "enunciado": "No teste de tipagem sanguínea em lâmina, uma gota de sangue aglutinou na presença de soro anti-A e NÃO aglutinou na presença de soro anti-B. Esse sangue pertence ao grupo:",
        "correta": "Grupo A.",
        "distratores": [
            "Grupo B.",
            "Grupo AB.",
            "Grupo O.",
            "Grupo Rh negativo."
        ],
        "res": "A aglutinação com soro anti-A revela a presença do aglutinogênio A nas hemácias. A ausência de reação com o soro anti-B indica ausência de aglutinogênio B. Logo, o sangue é do tipo A."
    },
    {
        "enunciado": "Se o sangue de um paciente NÃO aglutina nem com o soro anti-A nem com o soro anti-B no exame laboratorial em lâmina, qual é a sua tipagem ABO?",
        "correta": "Grupo O.",
        "distratores": [
            "Grupo AB.",
            "Grupo A.",
            "Grupo B.",
            "Inconclusivo por falta de hemoglobina."
        ],
        "res": "A ausência de aglutinação com ambos os reagentes (anti-A e anti-B) comprova que as hemácias não apresentam nem o antígeno A nem o antígeno B, caracterizando o sangue do grupo O."
    },
    {
        "enunciado": "Uma amostra de sangue que sofre aglutinação simultânea com soro anti-A, soro anti-B e soro anti-Rh pertence ao tipo:",
        "correta": "AB positivo (AB+).",
        "distratores": [
            "O positivo (O+).",
            "AB negativo (AB-).",
            "O negativo (O-).",
            "A negativo (A-)."
        ],
        "res": "A aglutinação com anti-A e anti-B indica antígenos A e B (grupo AB). A aglutinação com soro anti-Rh confirma a presença do fator Rh (positivo). Portanto, o sangue é AB+."
    },
    {
        "enunciado": "Considere a união entre um indivíduo do grupo A heterozigoto ($I^A i$) e uma parceira do grupo B também heterozigota ($I^B i$). Quais fenótipos sanguíneos são teoricamente possíveis na descendência?",
        "correta": "Todos os quatro grupos sanguíneos possíveis: A, B, AB e O (com 25% de chance para cada um).",
        "distratores": [
            "Apenas grupos A e B em proporções perfeitamente iguais de 50%.",
            "Apenas o grupo AB com 100% de probabilidade por codominância direta.",
            "Apenas grupos AB e O sem a ocorrência de descendentes do tipo A ou B.",
            "Apenas o grupo O devido à sobreposição de alelos recessivos dos genitores."
        ],
        "res": "O cruzamento $I^A i \times I^B i$ produz quatro combinações genotípicas equiprováveis: $I^A I^B$ (grupo AB), $I^A i$ (grupo A), $I^B i$ (grupo B) e $ii$ (grupo O), cada um com 1/4 (25%) de probabilidade."
    },
    {
        "enunciado": "O Fenótipo Bombaim (ou falso O) é uma condição genética rara decorrente de:",
        "correta": "Epistasia recessiva no gene H ($hh$), que impede a síntese do antígeno H precursor dos grupos A e B.",
        "distratores": [
            "Mutação no cromossomo Y transmitida exclusivamente de pais para filhos homens.",
            "Falta congênita de ferro que impede a hemoglobina de se ligar ao oxigênio nos pulmões.",
            "Presença de três cromossomos 21 que bloqueia a produção de glóbulos vermelhos.",
            "Destruição autoimune de todas as proteínas da membrana das hemácias pelo baço."
        ],
        "res": "Indivíduos homozigotos recessivos $hh$ não produzem a substância precursora H; sem o antígeno H, as enzimas de $I^A$ ou $I^B$ não têm onde fixar os açúcares terminais, comportando-se nos testes como grupo O (falso O)."
    },
    {
        "enunciado": "Por que uma pessoa com o Fenótipo Bombaim ($hh$) não pode receber sangue de um doador comum do grupo O ($H\_ii$)?",
        "correta": "Porque o indivíduo Bombaim produz anticorpos anti-H e destrói as hemácias do doador O comum que contêm o antígeno H.",
        "distratores": [
            "Porque o sangue O comum contém aglutinogênios A e B altamente concentrados.",
            "Porque o organismo Bombaim converte o sangue tipo O em ácido clorídrico no plasma.",
            "Porque os dois sangues possuem fatores Rh com cargas elétricas opostas que se repelem.",
            "Porque o sangue O comum coagula instantaneamente os vasos cerebrais de qualquer pessoa."
        ],
        "res": "O sangue O comum expressa a substância H intacta em suas hemácias. Indivíduos Bombaim não possuem substância H e possuem anticorpos anti-H naturais no plasma, aglutinando as hemácias O comuns."
    },
    {
        "enunciado": "Qual dos seguintes cruzamentos entre coelhos pode produzir filhotes albinos ($cc$)?",
        "correta": "Chinchila heterozigoto para albino ($c^{ch}c$) cruzado com Himalaia heterozigoto para albino ($c^h c$).",
        "distratores": [
            "Aguti homozigoto puro ($CC$) cruzado com qualquer fêmea albina ($cc$).",
            "Dois coelhos chinchilas homozigotos puros ($c^{ch}c^{ch} \times c^{ch}c^{ch}$).",
            "Coelho aguti puro ($CC$) cruzado com coelho chinchila puro ($c^{ch}c^{ch}$).",
            "Himalaia puro ($c^h c^h$) cruzado com Aguti homozigoto ($CC$)."
        ],
        "res": "Para nascer um filhote albino ($cc$), ambos os genitores precisam fornecer um alelo $c$; logo, ambos devem ser heterozigotos portadores do alelo $c$ ($c^{ch}c \times c^h c \rightarrow 1/4$ cc)."
    },
    {
        "enunciado": "Em um banco de sangue, um paciente acidentado com tipo sanguíneo B negativo (B-) necessita de transfusão urgente. Quais tipos de concentrado de hemácias ele pode receber?",
        "correta": "B negativo (B-) e O negativo (O-).",
        "distratores": [
            "B positivo (B+) e B negativo (B-) apenas.",
            "AB negativo (AB-) e B negativo (B-).",
            "O positivo (O+) e O negativo (O-).",
            "Qualquer sangue do tipo negativo, inclusive A negativo."
        ],
        "res": "O paciente possui anticorpos anti-A e pode produzir anti-Rh se receber fator Rh. Logo, só pode receber sangue compatível no ABO (B ou O) e estritamente Rh negativo: B- e O-."
    },
    {
        "enunciado": "Quantos genótipos diferentes são possíveis na espécie humana para o sistema de grupos sanguíneos ABO (considerando apenas os alelos $I^A$, $I^B$ e $i$)?",
        "correta": "6 genótipos diferentes ($I^A I^A$, $I^A i$, $I^B I^B$, $I^B i$, $I^A I^B$ e $ii$).",
        "distratores": [
            "4 genótipos, correspondentes exatamente aos quatro fenótipos A, B, AB e O.",
            "3 genótipos, correspondentes à quantidade de alelos da série polialélica.",
            "8 genótipos, aplicando a fórmula mendeliana de segregação independente.",
            "16 genótipos, multiplicando os alelos maternos e paternos no diibridismo."
        ],
        "res": "Pela fórmula para alelos múltiplos $G = n(n+1)/2$, com $n=3$ alelos: $G = 3 \times 4 / 2 = 6$ genótipos: $I^A I^A$, $I^A i$ (grupo A); $I^B I^B$, $I^B i$ (grupo B); $I^A I^B$ (grupo AB); e $ii$ (grupo O)."
    },

    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40) — 2 passos cognitivos
    # =========================================================================
    {
        "enunciado": "Em uma consulta pré-nupcial, um homem do tipo A (cujo pai biológico tinha sangue O) planeja filhos com uma mulher do tipo B (filha de mãe com sangue O). Qual é o risco percentual de gerarem uma criança do grupo O?",
        "correta": "1/4 (ou 25%), pois ambos os genitores são heterozigotos portadores do alelo i ($I^A i \times I^B i$).",
        "distratores": [
            "1/2 (ou 50%), considerando a probabilidade de homozigose recessiva no cruzamento-teste.",
            "1/8 (ou 12,5%), multiplicando as chances de herança do sangue paterno e materno.",
            "3/4 (ou 75%), somando as probabilidades dos alelos normais presentes na família.",
            "Zero, pois indivíduos dos grupos A e B nunca conseguem gerar descendentes do tipo O."
        ],
        "res": "O homem é do grupo A mas seu pai era O ($ii$); logo, ele é $I^A i$. A mulher é do grupo B mas sua mãe era O ($ii$); logo, ela é $I^B i$. O cruzamento $I^A i \times I^B i$ produz 1/4 $ii$ (grupo O, 25%)."
    },
    {
        "enunciado": "Na mesma genealogia familiar ($I^A i \times I^B i$), se o casal tiver uma nova gestação, qual é a probabilidade combinada de que o concepto seja do sexo feminino E apresente sangue com antígenos A e B simultâneos (grupo AB)?",
        "correta": "1/8 (ou 12,5%), multiplicando a probabilidade de grupo AB (1/4) pela probabilidade de sexo feminino (1/2).",
        "distratores": [
            "1/4 (ou 25%), considerando unicamente a fração fenotípica mendeliana de sangue AB.",
            "1/2 (ou 50%), pois a codominância anula o efeito da segregação dos cromossomos sexuais.",
            "1/16 (ou 6,25%), elevando ao quadrado a probabilidade de heterozigose dos genitores.",
            "3/8 (ou 37,5%), somando as chances de nascimento de menina com a presença de alelos dominantes."
        ],
        "res": "A chance de a criança ser do grupo AB ($I^A I^B$) é de $1/4$. A probabilidade de ser do sexo feminino é de $1/2$. Pelo princípio multiplicativo: $1/4 \times 1/2 = 1/8$ (12,5%)."
    },
    {
        "enunciado": "Um casal em que o homem tem sangue tipo A e a mulher tipo B já tem dois filhos: um do grupo AB e outro do grupo O. O casal espera um terceiro filho. Qual é a probabilidade de ser do grupo A?",
        "correta": "1/4 (ou 25%), pois cada nascimento é um evento independente com probabilidade 1/4 para o genótipo $I^A i$.",
        "distratores": [
            "1/2 (ou 50%), pois a cota de filhos AB e O já foi atingida nos partos anteriores.",
            "3/4 (ou 75%), somando os genótipos dominantes observados na família.",
            "Zero, pois a família já possui filhos com sangue A representados pelo tipo AB.",
            "1/3 (cerca de 33,3%), dividindo os tipos restantes entre os genótipos possíveis."
        ],
        "res": "O nascimento do filho O ($ii$) já confirmou que ambos os genitores são heterozigotos ($I^A i \times I^B i$). Cada gestação é um evento independente; a chance de gerar uma criança do grupo A ($I^A i$) é de $1/4$ (25%)."
    },
    {
        "enunciado": "Um casal de coelhos formado por um macho aguti e uma fêmea chinchila teve filhotes aguti, chinchila e um filhote himalaia ($c^h c^h$). Quais são os genótipos dos pais?",
        "correta": "Macho aguti $C c^h$ e fêmea chinchila $c^{ch} c^h$.",
        "distratores": [
            "Macho aguti $CC$ e fêmea chinchila $c^{ch}c^{ch}$.",
            "Macho aguti $Cc$ e fêmea chinchila $c^{ch}c$.",
            "Macho aguti $C c^{ch}$ e fêmea chinchila $c^h c$.",
            "Macho aguti $c^h c^h$ e fêmea chinchila $CC$."
        ],
        "res": "Para que nasça um filhote himalaia puro ($c^h c^h$), ambos os pais devem doar um alelo $c^h$. Como o macho é aguti, seu genótipo é $C c^h$; como a fêmea é chinchila, seu genótipo é $c^{ch} c^h$."
    },
    {
        "enunciado": "Em um caso de paternidade na justiça, a mãe é do grupo A e a criança é do grupo O. Três homens são apontados como supostos pais: Homem 1 (grupo AB), Homem 2 (grupo B) e Homem 3 (grupo O). Quem pode ser EXCLUÍDO com certeza absoluta?",
        "correta": "Apenas o Homem 1, pois indivíduos do grupo AB ($I^A I^B$) não possuem o alelo i para doar à criança O ($ii$).",
        "distratores": [
            "Apenas o Homem 3, pois pais do grupo O só geram filhos do grupo O com mães do grupo O.",
            "Apenas o Homem 2, pois o sangue B aglutina o sangue materno impedindo a gestação.",
            "Os Homens 2 e 3 simultaneamente, pois a mãe do grupo A só pode ser fecundada por sangue A.",
            "Nenhum dos três homens pode ser excluído sem a realização de análise do sistema Rh."
        ],
        "res": "A criança é do grupo O ($ii$) e herdou um alelo $i$ da mãe ($I^A i$) e outro alelo $i$ do pai biológico. O Homem 1 tem genótipo $I^A I^B$ e só produz gametas $I^A$ ou $I^B$, sendo impossível doar o alelo $i$. Logo, é excluído."
    },
    {
        "enunciado": "Em outro litígio de paternidade, a mãe é do grupo B e a criança é do grupo AB. O suposto pai pertence ao grupo O. Esse homem pode ser o pai biológico da criança?",
        "correta": "Não, ele está excluído, pois a criança AB necessita de um alelo $I^A$ que um homem do grupo O ($ii$) não possui.",
        "distratores": [
            "Sim, pois o sangue tipo O é doador universal e pode originar qualquer tipo de alelo nos filhos.",
            "Sim, desde que a mãe biológica seja heterozigota portadora do alelo recessivo $i$.",
            "Não, porque homens do grupo O são estéreis para fecundação de mulheres do grupo B.",
            "Sim, desde que a criança pertença ao fator Rh positivo comprovado por sorologia."
        ],
        "res": "A criança tem sangue AB ($I^A I^B$); a mãe do grupo B forneceu o alelo $I^B$. O alelo $I^A$ teve que vir obrigatoriamente do pai biológico. Como o homem é O ($ii$), não possui o alelo $I^A$, sendo excluído da paternidade."
    },
    {
        "enunciado": "No sistema Rh, qual é a chance de nascer uma criança Rh negativa a partir da cruza entre um homem heterozigoto ($Rr$) e uma mulher que não possui a proteína Rh ($rr$)?",
        "correta": "1/2 (ou 50%), correspondendo à proporção mendeliana do cruzamento-teste $Rr \times rr$.",
        "distratores": [
            "1/4 (ou 25%), aplicando a proporção de homozigose recessiva entre dois heterozigotos.",
            "3/4 (ou 75%), somando as probabilidades de expressão do antígeno dominante D.",
            "Zero, pois o alelo dominante do pai anula a manifestação de alelos recessivos.",
            "100%, pois a mãe transfere o genótipo recessivo para todos os seus óvulos."
        ],
        "res": "O cruzamento é $Rr \times rr$. Os gametas masculinos são 50% R e 50% r; os femininos são 100% r. A prole será 50% Rr (Rh+) e 50% rr (Rh-), ou seja, probabilidade de 1/2 (50%)."
    },
    {
        "enunciado": "Se esse mesmo casal ($Rr \times rr$) planejar ter dois descendentes em partos sucessivos, qual é a probabilidade matemática de que ambos herdem o fenótipo Rh positivo?",
        "correta": "1/4 (ou 25%), calculada pelo produto de duas gestações independentes: $1/2 \times 1/2 = 1/4$.",
        "distratores": [
            "1/2 (ou 50%), pois a primeira gestação determina o padrão sanguíneo das seguintes.",
            "1/8 (ou 12,5%), dividindo a probabilidade pelo número de cromossomos parentais.",
            "3/4 (ou 75%), somando as chances de manifestação do alelo Rh dominante.",
            "Zero, pois o segundo filho obrigatoriamente desenvolve eritroblastose e morre."
        ],
        "res": "A chance de cada filho ser Rh positivo ($Rr$) é de $1/2$. Como os eventos são independentes, a probabilidade de ambos serem Rh positivos é $1/2 \times 1/2 = 1/4$ (25%)."
    },
    {
        "enunciado": "Uma mulher Rh negativa, que nunca recebeu transfusão sanguínea, dá à luz seu primeiro filho, que é Rh positivo. O recém-nascido NÃO desenvolve eritroblastose fetal porque:",
        "correta": "A mãe ainda não possuía anticorpos anti-Rh durante a gestação; a sensibilização ocorre no contato no parto.",
        "distratores": [
            "O feto neutraliza os anticorpos maternos através da placenta usando a enzima amilase.",
            "O primeiro filho sempre herda o sangue da mãe tornando-se Rh negativo temporariamente.",
            "A placenta é completamente impermeável a qualquer substância durante o primeiro parto.",
            "O pai biológico fornece anticorpos protetores no líquido amniótico da gravidez."
        ],
        "res": "Durante a primeira gravidez de feto Rh+, a mãe não possui anticorpos anti-Rh pré-formados. O contato com o sangue fetal ocorre predominantemente na ruptura de vasos no parto, sensibilizando a mãe para as gestações seguintes."
    },
    {
        "enunciado": "Avaliando simultaneamente os sistemas ABO e Rh em segregação independente, qual é a chance de um homem duplo-heterozigoto ($I^A i Rr$) e uma mulher duplo-heterozigota ($I^B i Rr$) gerarem um bebê doador universal O negativo ($ii rr$)?",
        "correta": "1/16 (cerca de 6,25%), multiplicando $P(\text{grupo O}) = 1/4$ por $P(\text{Rh-}) = 1/4$.",
        "distratores": [
            "1/4 (25%), aplicando a probabilidade direta de segregação de um único gene.",
            "3/16 (18,75%), correspondendo à proporção de indivíduos fenotipicamente recombinantes.",
            "9/16 (56,25%), calculando a probabilidade de descendentes duplo-dominantes na prole.",
            "1/8 (12,5%), somando as probabilidades de heterozigose para ambos os caracteres."
        ],
        "res": "Os dois sistemas segregam de forma independente. Para o ABO: $I^A i \times I^B i \rightarrow P(O) = 1/4$. Para o Rh: $Rr \times Rr \rightarrow P(Rh-) = 1/4$. Multiplicando: $1/4 \times 1/4 = 1/16$ (6,25%)."
    },
    {
        "enunciado": "Para essa mesma prole ($I^A i Rr \times I^B i Rr$), qual fração estatística esperada reunirá a presença de aglutinogênios A e B com o fator Rh positivo (tipo AB+)?",
        "correta": "3/16 (ou 18,75%), multiplicando $P(\text{grupo AB}) = 1/4$ por $P(\text{Rh+}) = 3/4$.",
        "distratores": [
            "9/16 (ou 56,25%), aplicando a proporção clássica de sementes amarelas e lisas em F2.",
            "1/16 (ou 6,25%), calculando a probabilidade de duplo-homozigotos recessivos.",
            "1/4 (ou 25%), somando as frações observadas no cruzamento de heterozigotos simples.",
            "1/2 (ou 50%), correspondendo à frequência esperada de indivíduos com sangue tipo AB."
        ],
        "res": "Para o grupo ABO: $P(AB) = 1/4$. Para o fator Rh: $P(Rh+) = 3/4$. Pela regra do produto: $1/4 \times 3/4 = 3/16$ (18,75%)."
    },
    {
        "enunciado": "Em coelhos, o cruzamento entre um indivíduo aguti heterozigoto ($C c^{ch}$) e outro chinchila heterozigoto ($c^{ch} c^h$) produzirá qual proporção fenotípica na prole?",
        "correta": "2 agutis : 2 chinchilas (50% agutis e 50% chinchilas).",
        "distratores": [
            "3 agutis : 1 chinchila (75% agutis e 25% chinchilas).",
            "1 aguti : 2 chinchilas : 1 himalaia (1:2:1).",
            "100% de coelhos agutis por dominância completa do alelo selvagem.",
            "1 aguti : 1 chinchila : 1 himalaia : 1 albino em proporções iguais."
        ],
        "res": "Os genótipos formados são: $C c^{ch}$ (aguti), $C c^h$ (aguti), $c^{ch}c^{ch}$ (chinchila) e $c^{ch}c^h$ (chinchila). Como o alelo C domina todos e $c^{ch}$ domina $c^h$, temos 50% agutis e 50% chinchilas (proporção 1:1 ou 2:2)."
    },
    {
        "enunciado": "Uma mulher do grupo sanguíneo O tem dois filhos: um do grupo A e outro do grupo B. Quais são os genótipos dos filhos e o genótipo obrigatório do pai?",
        "correta": "Filhos: $I^A i$ e $I^B i$; Pai: obrigatoriamente $I^A I^B$ (grupo AB).",
        "distratores": [
            "Filhos: $I^A I^A$ e $I^B I^B$; Pai: grupo O ($ii$) homozigoto.",
            "Filhos: $I^A i$ e $I^B i$; Pai: grupo A homozigoto ($I^A I^A$).",
            "Filhos: $ii$ e $I^A I^B$; Pai: grupo B heterozigoto ($I^B i$).",
            "Filhos: $I^A I^B$ e $ii$; Pai: qualquer grupo sanguíneo positivo."
        ],
        "res": "A mãe é O ($ii$) e só doou o alelo $i$ para ambos os filhos. O primeiro filho é A ($I^A i$) e recebeu $I^A$ do pai; o segundo é B ($I^B i$) e recebeu $I^B$ do pai. Logo, o pai biológico possui ambos os alelos, sendo do grupo AB ($I^A I^B$)."
    },
    {
        "enunciado": "Em um hospital, quatro pacientes precisam de transfusão de sangue: Paciente 1 (tipo A+), Paciente 2 (tipo B-), Paciente 3 (tipo AB+) e Paciente 4 (tipo O-). O hospital dispõe apenas de bolsas de sangue do tipo O negativo (O-). Quem pode receber essa bolsa com segurança?",
        "correta": "Todos os quatro pacientes podem receber sangue O negativo.",
        "distratores": [
            "Apenas o Paciente 4, pois receptores só podem receber sangue do mesmo tipo exato.",
            "Apenas os Pacientes 1 e 3, porque o fator Rh positivo impede reações imunológicas.",
            "Apenas os Pacientes 2 e 4, porque o sangue negativo não pode ser doado para receptores positivos.",
            "Nenhum paciente pode receber, pois sangue O- só pode ser utilizado em pesquisas de laboratório."
        ],
        "res": "O sangue O negativo (O-) não possui aglutinogênios A, B nem o fator Rh em suas hemácias. Portanto, suas hemácias não são aglutinadas pelos anticorpos de nenhum dos pacientes, sendo o doador universal seguro para todos."
    },
    {
        "enunciado": "Uma mulher do grupo O teve um bebê do grupo A. O pai biológico da criança pode pertencer a quais grupos sanguíneos do sistema ABO?",
        "correta": "Grupos A ou AB, pois ele precisa obrigatoriamente doar um alelo $I^A$.",
        "distratores": [
            "Apenas ao grupo A, sendo impossível que homens do grupo AB sejam pais de crianças do tipo A.",
            "Grupos B ou O, pois o alelo materno $i$ induz mutações pontuais no zigoto.",
            "Apenas ao grupo O, reproduzindo a mesma linhagem sanguínea materna.",
            "A qualquer um dos quatro grupos sanguíneos sem nenhuma restrição genética."
        ],
        "res": "A criança é do grupo A e recebeu um alelo $i$ da mãe O ($ii$). O alelo $I^A$ veio necessariamente do pai. Homens dos grupos A ($I^A I^A$ ou $I^A i$) e AB ($I^A I^B$) possuem o alelo $I^A$ e podem ser o pai."
    },
    {
        "enunciado": "Se um indivíduo com sangue do tipo A receber por engano uma transfusão com sangue do tipo B, qual reação imunológica imediata ocorrerá em seus vasos sanguíneos?",
        "correta": "As aglutininas anti-B do plasma do receptor atacam e aglutinam as hemácias doadas portadoras do antígeno B.",
        "distratores": [
            "As hemácias doadas atacam e destroem todas as células musculares do coração do receptor.",
            "O sangue do receptor transforma o sangue doado em líquido cefalorraquidiano sem causar danos.",
            "Ocorre uma proliferação acelerada de plaquetas impedindo a circulação de oxigênio nos rins.",
            "Nenhuma reação ocorre, pois os antígenos A e B se fundem pacificamente nas artérias."
        ],
        "res": "O receptor do tipo A possui anticorpos naturais anti-B em seu plasma. Ao receber hemácias do tipo B (com antígeno B), ocorre reação antígeno-anticorpo imediata, com aglutinação maciça e hemólise intravascular grave."
    },
    {
        "enunciado": "A eritroblastose fetal recebe esse nome porque, em resposta à destruição maciça de hemácias pelos anticorpos maternos, o organismo do feto passa a lançar no sangue:",
        "correta": "Eritroblastos, que são hemácias jovens e imaturas ainda nucleadas produzidas aceleradamente.",
        "distratores": [
            "Cristais de ácido úrico que entopem os ductos coletores dos rins fetais.",
            "Hormônios tireoidianos que aumentam a temperatura corporal do feto acima de 45 °C.",
            "Linfócitos T citotóxicos maduros que destroem a placenta antes do início do parto.",
            "Moléculas puras de ferritina que tingem a pele do bebê de coloração preta azulada."
        ],
        "res": "A hemólise severa gera anemia profunda no feto, estimulando a medula óssea e o fígado a produzir e liberar na circulação hemácias precursoras imaturas e nucleadas, denominadas eritroblastos."
    },
    {
        "enunciado": "Em coelhos, o alelo himalaia ($c^h$) exibe uma particularidade fenotípica: a enzima responsável pela síntese de pigmento preto é sensível à temperatura e só funciona em áreas corporais mais frias. Como resultado, o coelho apresenta:",
        "correta": "Corpo branco com extremidades mais frias (focinho, orelhas, patas e cauda) pigmentadas de preto.",
        "distratores": [
            "Corpo totalmente preto no verão e completamente transparente durante os meses de inverno.",
            "Listras verticais amarelas e vermelhas que mudam de posição conforme a intensidade da luz.",
            "Pelagem inteiramente cinza sem qualquer diferença de coloração entre o dorso e as patas.",
            "Ausência definitiva de pelos na cabeça e nas articulações dos membros anteriores."
        ],
        "res": "O fenótipo himalaia ilustra a interação entre genótipo e ambiente: a tirosinase mutante é inativada pelo calor corporal central (~37 °C, pelos brancos), mas ativa nas extremidades mais frias (~30 °C, pelos pretos)."
    },
    {
        "enunciado": "Qual é a probabilidade de um casal em que a mãe é Rh- ($rr$) e o pai é Rh+ heterozigoto ($Rr$) ter uma criança do sexo MASCULINO E com risco de desenvolver eritroblastose fetal caso a mãe seja sensibilizada?",
        "correta": "1/4 (ou 25%), pois a chance de o feto ser Rh+ é 1/2 e a de ser do sexo masculino é 1/2 ($1/2 \times 1/2 = 1/4$).",
        "distratores": [
            "1/2 (ou 50%), considerando a probabilidade de o feto herdar o alelo paterno R.",
            "1/8 (ou 12,5%), multiplicando as chances de herança recessiva da mãe biológica.",
            "3/4 (ou 75%), somando as chances de gestação com expressão do fator Rh dominante.",
            "Zero, pois fetos masculinos são imunes à ação de anticorpos maternos IgG."
        ],
        "res": "O risco de eritroblastose existe apenas se o feto for Rh+ ($Rr$), o que ocorre com probabilidade de $1/2$ no cruzamento $rr \times Rr$. A chance de ser menino é de $1/2$. Pelo princípio multiplicativo: $1/2 \times 1/2 = 1/4$ (25%)."
    },
    {
        "enunciado": "Um homem do grupo sanguíneo B afirma que não pode ser pai de uma criança do grupo O, alegando que o sangue B é dominante. O geneticista deve esclarecer que:",
        "correta": "Ele pode ser o pai biológico se o seu genótipo for heterozigoto ($I^B i$), podendo doar o alelo recessivo i.",
        "distratores": [
            "A alegação do homem está correta, pois indivíduos com sangue B só produzem filhos B ou AB.",
            "Homens do grupo B só geram filhos O se a mãe biológica pertencer ao grupo sanguíneo AB.",
            "O nascimento de filho O comprova que a criança sofreu uma mutação cromossômica numérica.",
            "O sangue B torna-se recessivo em relação ao sangue O sempre que o pai for Rh negativo."
        ],
        "res": "Pessoas com fenótipo B podem ser homozigotas ($I^B I^B$) ou heterozigotas ($I^B i$). Se for heterozigoto, o homem produz 50% de gametas com o alelo $i$, podendo perfeitamente ser o pai de uma criança do grupo O ($ii$)."
    },

    # =========================================================================
    # NÍVEL DIFÍCIL (Questões 41 a 60) — Scaffolding Etapa 1 e Etapa 2
    # =========================================================================
    {
        "enunciado": "Um casal procura aconselhamento genético. O homem tem sangue AB Rh- ($I^A I^B rr$) e a mulher tem sangue A Rh+ heterozigota para ambos os sistemas ($I^A i Rr$). Qual é a probabilidade de o casal gerar um filho com sangue do tipo A Rh+?",
        "correta": "1/4 (ou 25%), calculada multiplicando a chance de sangue tipo A (1/2) pela chance de fator Rh+ (1/2).",
        "distratores": [
            "1/8 (ou 12,5%), calculando a probabilidade de homozigose dominante em ambos os genes.",
            "3/8 (ou 37,5%), aplicando a proporção de indivíduos com ao menos um alelo materno dominante.",
            "1/16 (ou 6,25%), multiplicando as probabilidades de heterozigose para todos os alelos.",
            "9/16 (ou 56,25%), correspondendo à proporção mendeliana de indivíduos duplo-dominantes."
        ],
        "res": "A análise decompõe-se na segregação independente dos sistemas ABO e Rh.\n- **Etapa 1:** Para o sistema ABO, o cruzamento $I^A I^B \times I^A i$ gera os genótipos $1/4 I^A I^A$ (A), $1/4 I^A i$ (A), $1/4 I^A I^B$ (AB) e $1/4 I^B i$ (B). A probabilidade de sangue tipo A é de $1/4 + 1/4 = 1/2$.\n- **Etapa 2:** Para o sistema Rh, o cruzamento $rr \times Rr$ gera $1/2 Rr$ (Rh+) e $1/2 rr$ (Rh-). Multiplicando as probabilidades independentes: $P = (1/2) \times (1/2) = 1/4$ (25%)."
    },
    {
        "enunciado": "No aconselhamento genético do casal ($I^A I^B rr \times I^A i Rr$), qual é o cálculo probabilístico para o nascimento de um descendente que pertença estritamente ao grupo B e seja Rh negativo?",
        "correta": "1/8 (ou 12,5%), multiplicando a chance de sangue tipo B (1/4) pela chance de fator Rh- (1/2).",
        "distratores": [
            "1/4 (ou 25%), aplicando a proporção de indivíduos com fenótipos recessivos simples.",
            "1/16 (ou 6,25%), calculando a probabilidade de homozigose recessiva no sistema ABO.",
            "3/8 (ou 37,5%), somando as chances de heterozigose com a ausência do fator Rh.",
            "Zero, pois mulheres do grupo A não conseguem transmitir o alelo $I^B$ para a prole."
        ],
        "res": "A probabilidade é obtida pelo produto das frações dos dois sistemas.\n- **Etapa 1:** A chance de o descendente ter sangue tipo B ($I^B i$) no cruzamento $I^A I^B \times I^A i$ é de $1/4$.\n- **Etapa 2:** A chance de ser Rh negativo ($rr$) no cruzamento $rr \times Rr$ é de $1/2$. Pela regra do E: $P = (1/4) \times (1/2) = 1/8$ (12,5%)."
    },
    {
        "enunciado": "Uma mulher do grupo A dá à luz um bebê do grupo O com eritroblastose fetal grave ao nascer. O pai tem sangue do tipo B. Quais são os genótipos completos dos pais para os sistemas ABO e Rh?",
        "correta": "Mãe: $I^A i rr$; Pai: $I^B i Rr$.",
        "distratores": [
            "Mãe: $I^A I^A Rr$; Pai: $I^B I^B rr$.",
            "Mãe: $I^A i Rr$; Pai: $I^B i rr$.",
            "Mãe: $ii rr$; Pai: $I^A I^B Rr$.",
            "Mãe: $I^A i RR$; Pai: $I^B i RR$."
        ],
        "res": "A dedução genotípica decorre da condição clínica e fenotípica da família.\n- **Etapa 1:** A eritroblastose fetal exige que a mãe seja Rh- ($rr$) e a criança seja Rh+ ($Rr$), o que obriga o pai a possuir ao menos um alelo dominante $R$ (pai Rh+).\n- **Etapa 2:** A criança é do grupo O ($ii$) e precisa receber um alelo $i$ de cada genitor. Como a mãe é A e o pai é B, ambos são heterozigotos: mãe $I^A i rr$ e pai $I^B i Rr$."
    },
    {
        "enunciado": "Um indivíduo apresenta sangue com o Fenótipo Bombaim ($hh I^A I^B$). Em um exame convencional de tipagem ABO em lâmina com soros anti-A e anti-B, qual resultado ele exibirá?",
        "correta": "Não aglutinará com nenhum dos dois soros, sendo falsamente classificado como pertencente ao grupo O.",
        "distratores": [
            "Aglutinará intensamente com ambos os soros, sendo classificado como pertencente ao grupo AB.",
            "Aglutinará apenas com o soro anti-A, sendo incorretamente diagnosticado como grupo A puro.",
            "Aglutinará apenas com o soro anti-B, sendo diagnosticado com anemia falciforme associada.",
            "O sangue coagulará de forma espontânea antes mesmo da adição dos soros reagentes."
        ],
        "res": "O Fenótipo Bombaim decorre de epistasia recessiva que mascara os alelos ABO.\n- **Etapa 1:** O genótipo $hh$ impede a produção da enzima que sintetiza o antígeno H na superfície das hemácias. Sem a substância H, as enzimas de $I^A$ e $I^B$ não conseguem adicionar os açúcares terminais correspondentes.\n- **Etapa 2:** Assim, as hemácias não apresentam antígenos A nem B em sua membrana celular e não reagem com os soros anti-A e anti-B, exibindo comportamento idêntico ao do grupo O comum (falso O)."
    },
    {
        "enunciado": "Uma mulher com Fenótipo Bombaim ($hh I^A I^B$) casa-se com um homem do grupo O comum heterozigoto para o gene H ($Hh ii$). Qual é a probabilidade de o casal ter um filho com sangue fenotipicamente do grupo A?",
        "correta": "1/4 (ou 25%), correspondendo à probabilidade de a criança herdar o alelo H do pai (1/2) e o alelo $I^A$ da mãe (1/2).",
        "distratores": [
            "1/2 (ou 50%), considerando a probabilidade de expressão de alelos do sistema ABO materno.",
            "3/4 (ou 75%), somando as chances de expressão do gene H com a presença do alelo dominante.",
            "Zero, pois mulheres com fenótipo Bombaim só geram descendentes com sangue tipo falso O.",
            "1/8 (ou 12,5%), multiplicando as chances de heterozigose para todos os genes envolvidos."
        ],
        "res": "O problema combina interação gênica e probabilidade em duas etapas.\n- **Etapa 1:** Para expressar qualquer grupo sanguíneo no sistema ABO, a criança precisa ter ao menos um alelo $H$ ($H\_$). Do cruzamento $hh \times Hh$, a chance de ser $Hh$ é de $1/2$ (e $1/2$ de ser $hh$, falso O).\n- **Etapa 2:** Entre os alelos ABO ($I^A I^B \times ii$), a mãe fornece $I^A$ com chance de $1/2$ e $I^B$ com $1/2$. Para ser do grupo A, a criança precisa ser $Hh$ e receber $I^A$: $P = (1/2) \times (1/2) = 1/4$ (25%)."
    },
    {
        "enunciado": "Do mesmo cruzamento anterior (mulher $hh I^A I^B \times$ homem $Hh ii$), qual fração da prole apresentará o fenótipo do grupo B?",
        "correta": "1/4 (ou 25%), calculada pelo produto da probabilidade de herdar H ($1/2$) pela de herdar $I^B$ ($1/2$).",
        "distratores": [
            "1/2 (ou 50%), aplicando a proporção mendeliana esperada para segregação de híbridos.",
            "1/8 (ou 12,5%), calculando a probabilidade de homozigose nos dois pares de genes.",
            "3/8 (ou 37,5%), aplicando a proporção de indivíduos fenotipicamente recombinantes.",
            "Zero, pois o pai é homozigoto recessivo no ABO e impede a formação de sangue B."
        ],
        "res": "A determinação do grupo B requer a presença da substância precursora H e do alelo $I^B$.\n- **Etapa 1:** A probabilidade de o concepto herdar o alelo funcional $H$ do pai ($Hh \times hh$) é de $1/2$.\n- **Etapa 2:** A probabilidade de herdar o alelo $I^B$ da mãe ($I^A I^B \times ii$) é de $1/2$. Multiplicando: $P = (1/2) \times (1/2) = 1/4$ (25%)."
    },
    {
        "enunciado": "Qual proporção da prole desse mesmo casal (mulher $hh I^A I^B \times$ homem $Hh ii$) apresentará testes laboratoriais compatíveis com o grupo O (seja O verdadeiro ou falso O Bombaim)?",
        "correta": "1/2 (ou 50%), correspondendo a todos os indivíduos que herdam o genótipo epistasico $hh$ da mãe e do pai.",
        "distratores": [
            "1/4 (ou 25%), correspondendo à fração de indivíduos com genótipo homozigoto recessivo $ii$.",
            "3/4 (ou 75%), somando a frequência de indivíduos que herdam o alelo recessivo paterno.",
            "Zero, pois todos os descendentes herdam ao menos um alelo determinante de antígeno da mãe.",
            "1/16 (ou 6,25%), multiplicando as chances de recessividade em ambos os loci gênicos."
        ],
        "res": "A manifestação do fenótipo O pode decorrer de ausência de alelos A e B ou de epistasia Bombaim.\n- **Etapa 1:** Nenhum descendente terá genótipo $ii$, pois a mãe sempre envia $I^A$ ou $I^B$. Logo, não há grupo O verdadeiro.\n- **Etapa 2:** No entanto, metade da prole herda o genótipo $hh$ do cruzamento $hh \times Hh$ ($P = 1/2$). Esses indivíduos serão falso O Bombaim e não aglutinarão com anti-A nem anti-B, totalizando $1/2$ (50%) com fenótipo O."
    },
    {
        "enunciado": "Um casal tem dois filhos: o primeiro é do grupo A Rh+ e o segundo é do grupo B Rh-. Sabendo que os pais são normais e um deles tem sangue AB Rh+, quais são os fenótipos dos dois genitores?",
        "correta": "Um genitor é AB Rh+ ($I^A I^B Rr$) e o outro genitor é obrigatoriamente O Rh- ($ii rr$) ou O Rh+ ($ii Rr$).",
        "distratores": [
            "Um genitor é AB Rh- e o outro é AB Rh+ homozigoto puro para ambos os caracteres.",
            "Ambos os genitores pertencem ao grupo AB Rh+ com genótipos duplo-homozigotos.",
            "Um genitor é A Rh+ e o outro é B Rh- com genótipos homozigotos dominantes.",
            "Um genitor é O Rh- e o outro é O Rh+ sem presença de alelos determinantes de A ou B."
        ],
        "res": "A reconstrução genealógica é obtida pela segregação dos alelos dos filhos.\n- **Etapa 1:** O primeiro filho recebeu $I^A$ de um genitor e o segundo recebeu $I^B$. Como um dos genitores é AB ($I^A I^B$), ele doou $I^A$ para um filho e $I^B$ para o outro; logo, o outro genitor deve ter doado o alelo $i$ para ambos os filhos, sendo do grupo O ($ii$).\n- **Etapa 2:** O segundo filho é Rh- ($rr$); logo, ambos os genitores devem possuir o alelo $r$. O genitor AB Rh+ é necessariamente heterozigoto $Rr$, e o genitor do grupo O pode ser $rr$ ou $Rr$."
    },
    {
        "enunciado": "Em uma maternidade, quatro bebês foram acidentalmente trocados. Os casais apresentam as seguintes tipagens: Casal 1 (O e O), Casal 2 (AB e O), Casal 3 (A e B) e Casal 4 (B e B). O bebê em questão tem sangue tipo AB. A qual casal ele pertence com certeza?",
        "correta": "Ao Casal 3, pois é o único casal capaz de fornecer simultaneamente um alelo $I^A$ e um alelo $I^B$.",
        "distratores": [
            "Ao Casal 1, pois pais do grupo O podem sofrer mutação e gerar filhos do grupo AB.",
            "Ao Casal 2, pois o genitor AB transfere integralmente seu genótipo para o descendente.",
            "Ao Casal 4, pois o cruzamento entre indivíduos B pode gerar crianças de qualquer grupo.",
            "A nenhum dos casais, devendo o bebê ser encaminhado para investigação cromossômica."
        ],
        "res": "A exclusão de paternidade/maternidade para o bebê AB ($I^A I^B$) é conclusiva.\n- **Etapa 1:** O Casal 1 ($ii \times ii$) só gera filhos O. O Casal 2 ($I^A I^B \times ii$) só gera filhos A ou B. O Casal 4 ($B\_ \times B\_$) não possui o alelo $I^A$, não podendo gerar filhos AB.\n- **Etapa 2:** O Casal 3 (A e B) pode ser heterozigoto ($I^A i \times I^B i$) e produzir filhos AB com probabilidade de 1/4. Portanto, o bebê AB pertence obrigatoriamente ao Casal 3."
    },
    {
        "enunciado": "Se outro dos bebês trocados for do grupo O, sabendo que os pais do Casal 3 são homozigotos puros ($I^A I^A$ e $I^B I^B$), esse bebê do grupo O pode pertencer a quais casais?",
        "correta": "Aos Casais 1 ou 4 (desde que ambos os membros do Casal 4 sejam heterozigotos $I^B i$).",
        "distratores": [
            "Apenas ao Casal 2, pois genitores AB e O produzem descendentes do grupo O em metade dos partos.",
            "Apenas ao Casal 3, aplicando a segregação independente clássica da Primeira Lei de Mendel.",
            "Aos Casais 2 e 3 simultaneamente, pois o alelo recessivo é dominante em hospitais.",
            "A nenhum dos casais da maternidade por incompatibilidade sorológica de lâmina."
        ],
        "res": "A análise das linhagens viáveis para o bebê O ($ii$) resolve o enigma em duas etapas.\n- **Etapa 1:** O Casal 2 ($I^A I^B \times ii$) e o Casal 3 puro ($I^A I^A \times I^B I^B$) não podem gerar filhos O, pois o genitor AB do Casal 2 e ambos do Casal 3 sempre enviam alelos $I^A$ ou $I^B$.\n- **Etapa 2:** O Casal 1 ($ii \times ii$) só gera filhos O ($ii$). O Casal 4 ($I^B i \times I^B i$) pode gerar filhos O se ambos forem heterozigotos. Logo, o bebê pode pertencer aos Casais 1 ou 4."
    },
    {
        "enunciado": "Um homem heterozigoto para o sistema MN ($L^M L^N$) e do grupo O casa-se com uma mulher do grupo MN e do grupo AB. Qual é a probabilidade de nascer uma criança do grupo M e do tipo sanguíneo A?",
        "correta": "1/8 (ou 12,5%), calculada multiplicando $P(\text{grupo M}) = 1/4$ por $P(\text{tipo A}) = 1/2$.",
        "distratores": [
            "1/4 (ou 25%), aplicando a proporção de homozigose dominante em ambos os caracteres.",
            "1/16 (ou 6,25%), multiplicando as probabilidades de heterozigose para todos os alelos.",
            "3/8 (ou 37,5%), somando as chances de expressão dos antígenos maternos na membrana.",
            "1/2 (ou 50%), correspondendo à frequência esperada de indivíduos com antígenos M."
        ],
        "res": "Os sistemas MN e ABO segregam de forma totalmente autônoma em cromossomos diferentes.\n- **Etapa 1:** Para o sistema MN, o cruzamento $L^M L^N \times L^M L^N$ gera $1/4 L^M L^M$ (M), $1/2 L^M L^N$ (MN) e $1/4 L^N L^N$ (N). A probabilidade de sangue M é de $1/4$.\n- **Etapa 2:** Para o sistema ABO, o cruzamento $ii \times I^A I^B$ gera $1/2 I^A i$ (A) e $1/2 I^B i$ (B). Pela regra do E: $P = (1/4) \times (1/2) = 1/8$ (12,5%)."
    },
    {
        "enunciado": "Na descendência da união entre o homem do grupo O ($L^M L^N ii$) e a mulher do grupo AB ($L^M L^N I^A I^B$), qual é a chance de nascer um filho portador de ambos os antígenos MN combinado ao tipo sanguíneo B?",
        "correta": "1/4 (ou 25%), calculada pelo produto de $P(\text{grupo MN}) = 1/2$ por $P(\text{tipo B}) = 1/2$.",
        "distratores": [
            "1/8 (ou 12,5%), aplicando a proporção de indivíduos com fenótipos parentais puros.",
            "1/16 (ou 6,25%), calculando a probabilidade de duplo-heterozigotos em ambos os sistemas.",
            "3/8 (ou 37,5%), somando a frequência de antígenos N expressos no plasma sanguíneo.",
            "1/2 (ou 50%), correspondendo à probabilidade de expressão de caracteres codominantes."
        ],
        "res": "A determinação segue o produto das frações dos dois sistemas independentes.\n- **Etapa 1:** No sistema MN, a probabilidade de heterozigose ($L^M L^N$) é de $2/4 = 1/2$.\n- **Etapa 2:** No sistema ABO, a chance de sangue tipo B ($I^B i$) no cruzamento $ii \times I^A I^B$ é de $1/2$. Multiplicando: $1/2 \times 1/2 = 1/4$ (25%)."
    },
    {
        "enunciado": "Uma mulher Rh- dá à luz seu segundo filho Rh+, que apresenta icterícia acentuada, anemia e hepatoesplenomegalia. Qual é a causa fisiopatológica primária da icterícia (pele e olhos amarelados) nesse recém-nascido?",
        "correta": "Acúmulo no sangue de bilirrubina livre, pigmento tóxico resultante da degradação maciça da hemoglobina pelo baço.",
        "distratores": [
            "Superprodução de bile pelo estômago provocada pela ingestão precoce de leite materno.",
            "Excesso de iodo na tireoide do feto que oxida as proteínas da derme e do tecido conjuntivo.",
            "Deposição de cristais de cálcio que vazam dos ossos longos para o interior dos capilares.",
            "Falta congênita de glóbulos brancos que impede a filtragem de toxinas através dos rins."
        ],
        "res": "A icterícia neonatal na eritroblastose decorre da hemólise imune acelerada.\n- **Etapa 1:** Anticorpos maternos anti-Rh destroem milhões de hemácias fetais; o grupo heme da hemoglobina liberada é convertido em bilirrubina indireta pelo sistema fagocítico mononuclear.\n- **Etapa 2:** O fígado imaturo do recém-nascido não consegue conjugar e excretar esse volume massivo de bilirrubina, que se acumula no plasma e se deposita na pele e no cérebro (kernicterus)."
    },
    {
        "enunciado": "A eritroblastose fetal por incompatibilidade Rh é muito mais frequente e severa do que por incompatibilidade no sistema ABO. Por que a incompatibilidade ABO raramente causa anemia fetal grave?",
        "correta": "Porque os anticorpos naturais anti-A e anti-B são predominantemente da classe IgM (grandes, não cruzam a placenta), enquanto o anti-Rh é IgG (atravessa a placenta).",
        "distratores": [
            "Porque os antígenos A e B não existem nas hemácias dos fetos durante os meses de gravidez.",
            "Porque o sangue fetal não possui vasos capilares que permitam a circulação de glóbulos vermelhos.",
            "Porque a placenta destrói quimicamente todas as moléculas de anticorpos presentes no corpo materno.",
            "Porque o sistema ABO é determinado por alelos recessivos que se inativam dentro do útero."
        ],
        "res": "A barreira placentária seleciona imunoglobulinas por tamanho e receptores específicos.\n- **Etapa 1:** Os anticorpos naturais do sistema ABO (anti-A e anti-B) são pentâmeros da classe IgM de alto peso molecular, incapazes de atravessar a barreira placentária íntegra.\n- **Etapa 2:** Já os anticorpos anti-Rh induzidos por sensibilização são monômeros da classe IgG; eles atravessam a placenta por transporte mediado por receptores Fc, atacando as hemácias fetais."
    },
    {
        "enunciado": "Em uma família, a mãe tem sangue tipo O Rh- e o pai tem sangue tipo A Rh+. O primeiro filho nasceu O Rh- e o segundo filho nasceu A Rh+. Se o casal tiver um terceiro filho, qual é a chance de ele nascer com o fenótipo A Rh+?",
        "correta": "1/4 (ou 25%), calculada pelo produto de $P(\text{tipo A}) = 1/2$ por $P(\text{Rh+}) = 1/2$.",
        "distratores": [
            "1/2 (ou 50%), considerando a probabilidade de herança de genes paternos dominantes.",
            "1/8 (ou 12,5%), calculando a probabilidade de homozigose em gestações consecutivas.",
            "3/4 (ou 75%), somando as chances de nascimento de crianças com alelos normais.",
            "1/16 (ou 6,25%), multiplicando as frações observadas nos dois primeiros partos."
        ],
        "res": "A determinação dos genótipos parentais resolve o problema em duas etapas.\n- **Etapa 1:** A mãe é $ii rr$. O nascimento do primeiro filho O Rh- ($ii rr$) prova que o pai é heterozigoto em ambos os loci: $I^A i Rr$.\n- **Etapa 2:** Do cruzamento $I^A i Rr \times ii rr$: $P(A) = 1/2$ e $P(Rh+) = 1/2$. Multiplicando: $P = (1/2) \times (1/2) = 1/4$ (25%)."
    },
    {
        "enunciado": "Caso a mãe dessa família ($ii rr$) não tenha recebido a imunoglobulina anti-Rh após o nascimento do segundo filho (que foi Rh+), qual é o risco imunológico real para o terceiro filho se ele for Rh-?",
        "correta": "Nenhum risco de eritroblastose, pois o feto Rh- não possui o antígeno D e não é atacado pelos anticorpos anti-Rh da mãe.",
        "distratores": [
            "Risco de 100% de óbito intrauterino imediato, pois os anticorpos atacam qualquer feto.",
            "Risco de 50%, pois os anticorpos da mãe sofrem mutação e atacam os antígenos do sistema ABO.",
            "Risco de 25%, correspondente à probabilidade de o feto herdar o alelo recessivo da mãe.",
            "Risco de desenvolver albinismo congênito provocado pela inativação da enzima tirosinase."
        ],
        "res": "A fisiopatologia da doença depende da presença do antígeno alvo nas hemácias fetais.\n- **Etapa 1:** Mesmo que a mãe tenha sido sensibilizada pelo segundo parto e possua anticorpos IgG anti-Rh circulantes em seu plasma.\n- **Etapa 2:** Se o terceiro feto for Rh negativo ($rr$), suas hemácias não expressam a proteína Rh (antígeno D); sem antígeno alvo para os anticorpos se ligarem, o feto não sofre hemólise e nasce saudável."
    },
    {
        "enunciado": "Em coelhos, o cruzamento entre dois indivíduos aguti produziu descendentes agutis, chinchilas e um filhote albino ($cc$). Sabendo que um dos genitores é portador do alelo chinchila ($C c^{ch}$), qual é o genótipo obrigatório do outro coelho aguti?",
        "correta": "$Cc$ (heterozigoto aguti portador do alelo albino).",
        "distratores": [
            "$CC$ (homozigoto aguti puro).",
            "$C c^{ch}$ (aguti portador do alelo chinchila).",
            "$c^{ch}c$ (chinchila portador do alelo albino).",
            "$c^h c$ (himalaia portador do alelo albino)."
        ],
        "res": "A determinação baseia-se na presença de alelos específicos na prole.\n- **Etapa 1:** O nascimento do filhote albino ($cc$) exige que ambos os pais forneçam o alelo recessivo $c$.\n- **Etapa 2:** Como o segundo genitor é fenotipicamente aguti e precisa fornecer o alelo $c$, seu genótipo é obrigatoriamente $Cc$."
    },
    {
        "enunciado": "Qual proporção de filhotes chinchilas é esperada do cruzamento entre os dois coelhos agutis da questão anterior ($C c^{ch} \times Cc$)?",
        "correta": "1/4 (ou 25%), correspondendo à combinação entre o alelo $c^{ch}$ do primeiro genitor e o alelo $c$ do segundo.",
        "distratores": [
            "1/2 (ou 50%), correspondendo à metade de indivíduos com fenótipos recessivos.",
            "3/4 (ou 75%), aplicando a proporção mendeliana clássica de segregação de híbridos.",
            "Zero, pois o cruzamento entre dois agutis só consegue produzir filhotes agutis ou albinos.",
            "1/8 (ou 12,5%), multiplicando as probabilidades de herança dos alelos maternos."
        ],
        "res": "A análise das combinações alélicas resolve a proporção em duas etapas.\n- **Etapa 1:** Os cruzamentos entre $C c^{ch} \times Cc$ produzem: $1/4 CC$ (aguti), $1/4 Cc$ (aguti), $1/4 C c^{ch}$ (aguti) e $1/4 c^{ch}c$ (chinchila).\n- **Etapa 2:** Como o alelo chinchila ($c^{ch}$) é dominante sobre o alelo albino ($c$), os indivíduos $c^{ch}c$ exibem pelagem chinchila, correspondendo a $1/4$ (25%) da ninhada."
    },
    {
        "enunciado": "Um homem do grupo sanguíneo AB casa-se com uma mulher do grupo O. O primeiro filho do casal nasce com Fenótipo Bombaim ($hh$). O que se pode concluir com certeza sobre o genótipo dos pais em relação ao gene H?",
        "correta": "Ambos os pais são heterozigotos portadores do alelo recessivo do gene H ($Hh$).",
        "distratores": [
            "Ambos os pais são homozigotos recessivos para o gene H ($hh$).",
            "Apenas o pai biológico possui o alelo mutante h em seu genótipo.",
            "A mãe biológica é homozigota dominante pura ($HH$) para o gene H.",
            "A criança não é filha biológica do homem por incompatibilidade no sistema ABO."
        ],
        "res": "A herança autossômica recessiva do fenótipo Bombaim exige contribuição biparental.\n- **Etapa 1:** O filho tem fenótipo Bombaim e portanto possui genótipo $hh$, tendo recebido um alelo $h$ do pai e outro alelo $h$ da mãe.\n- **Etapa 2:** Como o pai é fenotipicamente AB (expressa antígenos A e B, logo é $H\_$) e a mãe é O (expressa substância H comum, logo é $H\_$), ambos possuem ao menos um alelo $H$. Portanto, ambos são heterozigotos obrigatórios: $Hh$."
    },
    {
        "enunciado": "Qual é a probabilidade de um segundo filho desse mesmo casal (homem $Hh I^A I^B \times$ mulher $Hh ii$) nascer com sangue fenotipicamente do tipo B comum (não Bombaim)?",
        "correta": "3/8 (ou 37,5%), calculada multiplicando a chance de expressar o gene H (3/4) pela chance de herdar o alelo $I^B$ (1/2).",
        "distratores": [
            "1/4 (ou 25%), considerando a proporção esperada de indivíduos homozigotos no ABO.",
            "1/2 (ou 50%), pois a mãe só transmite o alelo recessivo $i$ para todos os óvulos.",
            "1/8 (ou 12,5%), calculando a probabilidade de heterozigose para todos os genes envolvidos.",
            "Zero, pois casais portadores de alelos Bombaim nunca conseguem produzir sangue B comum."
        ],
        "res": "A determinação combina a probabilidade do gene epistático e do gene hipostático.\n- **Etapa 1:** Para ter sangue do grupo B comum, a criança precisa obrigatoriamente expressar a substância H, tendo genótipo $H\_$ ($P = 3/4$ do cruzamento $Hh \times Hh$).\n- **Etapa 2:** Para o sistema ABO, o cruzamento $I^A I^B \times ii$ gera $1/2$ de descendentes $I^B i$ (grupo B). Multiplicando as probabilidades: $P = (3/4) \times (1/2) = 3/8$ (37,5%)."
    }
]

def gerar_markdown():
    letras = ["A", "B", "C", "D", "E"]
    linhas = []

    linhas.append("---")
    linhas.append('série: "Ensino Médio"')
    linhas.append('disciplina: "Biologia"')
    linhas.append('objeto_de_conhecimento: "Genética III: Polialelia (Alelos Múltiplos), Imunogenética dos Grupos Sanguíneos ABO, Sistema Rh, Eritroblastose Fetal e Fenótipo Bombaim"')
    linhas.append('ebook_fonte: "em-bio-c43-obj1-alelos-multiplos-grupos-sanguineos.md"')
    linhas.append('habilidades: "EM13CNT202, EM13CNT301"')
    linhas.append("total_exercicios: 60")
    linhas.append("distribuicao:")
    linhas.append("  basico: 20")
    linhas.append("  intermediario: 20")
    linhas.append("  dificil: 20")
    linhas.append("---")
    linhas.append("")
    linhas.append("# Lista de Exercícios: Genética III — Alelos Múltiplos, Grupos Sanguíneos (ABO e Rh) e Imunogenética")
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
        hab = "EM13CNT202" if idx % 2 != 0 else "EM13CNT301"

        target_letra = letras[i % 5]
        target_idx = i % 5

        alts_lista = [None] * 5
        alts_lista[target_idx] = q["correta"]

        dist_idx = 0
        for pos in range(5):
            if pos != target_idx:
                alts_lista[pos] = q["distratores"][dist_idx]
                dist_idx += 1

        linhas.append(f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: {dif} | objeto: alelos-multiplos-grupos-sanguineos -->")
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
    draft_path = os.path.join(caminho_base, "temp_draft_bio_em_c43.md")
    dest_path = os.path.join(
        caminho_base,
        "content", "medio", "volume-unico", "biologia",
        "cap-43-alelos-multiplos-grupos-sanguineos", "ebooks",
        "em-bio-c43-obj1-alelos-multiplos-grupos-sanguineos-exercicios.md"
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
        print("[SUCESSO] Capítulo 43 HOMOLOGADO com Exit Code 0!")
    else:
        print(f"[FALHA] Validador retornou código {res.returncode}")
        sys.exit(res.returncode)

# -*- coding: utf-8 -*-
"""
Script de Geração e Homologação - Biologia Ensino Médio
Capítulo 44: Determinação Sexual e Herança Ligada aos Cromossomos Sexuais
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
        "enunciado": "No sistema cromossômico de determinação sexual XY típico da espécie humana e da maioria dos mamíferos:",
        "correta": "As fêmeas são homogaméticas (XX) e os machos são heterogaméticos (XY).",
        "distratores": [
            "Os machos são homogaméticos (XX) e as fêmeas são heterogaméticas (XY).",
            "Ambos os sexos possuem o mesmo par de cromossomos sexuais idênticos.",
            "O sexo biológico é determinado unicamente pela quantidade de ribossomos.",
            "As fêmeas produzem dois tipos diferentes de óvulos em proporções iguais."
        ],
        "res": "Nos mamíferos (sistema XY), as fêmeas possuem dois cromossomos X (homogaméticas, só produzem óvulos X), enquanto os machos possuem um X e um Y (heterogaméticos, produzem 50% espermatozoides X e 50% Y)."
    },
    {
        "enunciado": "Nas aves e em alguns répteis, o sistema de determinação sexual é do tipo ZW. Nesse sistema:",
        "correta": "O macho é homogamético (ZZ) e a fêmea é heterogamética (ZW).",
        "distratores": [
            "A fêmea é homogamética (ZZ) e o macho é heterogamético (ZW).",
            "O sexo é determinado pelo número de cromossomos autossômicos duplicados.",
            "Machos e fêmeas possuem cariótipos haploides durante toda a vida adulta.",
            "O cromossomo W está presente exclusivamente no interior dos espermatozoides."
        ],
        "res": "No sistema ZW, a fêmea é o sexo heterogamético (ZW, produzindo óvulos Z ou W que definem o sexo do embrião), enquanto os machos são homogaméticos (ZZ)."
    },
    {
        "enunciado": "Em insetos como gafanhotos e baratas, a determinação sexual segue o sistema X0. Nesse mecanismo:",
        "correta": "As fêmeas possuem dois cromossomos X (XX) e os machos possuem apenas um cromossomo X (X0).",
        "distratores": [
            "Os machos possuem dois cromossomos Y e as fêmeas não possuem cromossomos sexuais.",
            "As fêmeas apresentam um cromossomo a menos em seu cariótipo que os machos da espécie.",
            "Não existem cromossomos sexuais, dependendo o sexo unicamente da temperatura do ninho.",
            "Os machos produzem gametas diploides por mitose direta em todas as estações do ano."
        ],
        "res": "No sistema X0, não há cromossomo Y. As fêmeas têm dois cromossomos sexuais (XX) e os machos têm número ímpar de cromossomos, possuindo apenas um X (X0)."
    },
    {
        "enunciado": "Em abelhas melíferas (Apis mellifera), o sexo biológico é determinado por haplodiploidia. Isso significa que:",
        "correta": "Fêmeas (rainhas e operárias) são diploides (2n) geradas por fecundação, e machos (zangões) são haploides (n) por partenogênese.",
        "distratores": [
            "Machos são diploides fecundados e fêmeas são haploides sem fecundação celular.",
            "O sexo é definido pela quantidade de mel consumida pelas larvas recém-nascidas.",
            "Todos os indivíduos da colmeia são clones haploides idênticos da abelha rainha.",
            "A temperatura da colmeia inativa os cromossomos sexuais durante o período larval."
        ],
        "res": "Em himenópteros, óvulos fecundados originam fêmeas diploides (rainha ou operárias, dependendo da alimentação com geleia real); óvulos não fecundados desenvolvem-se por partenogênese em machos haploides (zangões)."
    },
    {
        "enunciado": "Em tartarugas marinhas e crocodilianos, a determinação sexual é dependente da temperatura de incubação dos ovos (TSD). Esse fenômeno exemplifica:",
        "correta": "A modulação do desenvolvimento gonadal por fatores térmicos ambientais que afetam enzimas esteroidogênicas.",
        "distratores": [
            "A mutação de todos os genes sexuais induzida pelo contato direto com a areia quente.",
            "A eliminação meiótica dos cromossomos Y em temperaturas superiores a trinta graus.",
            "A morte obrigatória de embriões fêmeas quando os ninhos são construídos na sombra.",
            "A ausência de material genético no interior dos núcleos das células embrionárias."
        ],
        "res": "Na TSD (Temperature-dependent Sex Determination), a temperatura da areia do ninho regula a expressão de enzimas como a aromatase (que converte andrógenos em estrógenos), direcionando a diferenciação em macho ou fêmea."
    },
    {
        "enunciado": "O corpúsculo de Barr (ou cromatina sexual), visível no núcleo interfásico de células somáticas femininas de mamíferos, corresponde a:",
        "correta": "Um dos dois cromossomos X que foi condensado e inativado precocemente na embriogênese.",
        "distratores": [
            "Um cromossomo sexual Y mutante que perdeu todos os seus genes funcionais.",
            "Uma mitocôndria degenerada que se fixou permanentemente à membrana nuclear.",
            "Um fragmento do retículo endoplasmático rugoso rico em ribossomos inativos.",
            "Um par de cromossomos homólogos autossômicos que sofreu deleção completa."
        ],
        "res": "Segundo a hipótese de Lyon (lyonização), para equilibrar a dose gênica com os machos (que têm apenas um X), as fêmeas inativam aleatoriamente um de seus cromossomos X, formando a cromatina sexual densa."
    },
    {
        "enunciado": "Gatas domésticas com pelagem tricolor (cálico: manchas laranjas, pretas e brancas) são quase que exclusivamente fêmeas porque:",
        "correta": "O gene para a cor preta ou laranja localiza-se no cromossomo X, ocorrendo inativação aleatória em heterozigose.",
        "distratores": [
            "Os machos que herdam pelos laranjas são sempre abortados espontaneamente no parto.",
            "A cor preta é codificada exclusivamente por genes mitocondriais de origem materna.",
            "As manchas brancas resultam de infecção viral que acomete apenas gatos machos.",
            "Apenas gatas fêmeas possuem glândulas sebáceas capazes de fixar pigmentos no pelo."
        ],
        "res": "O gene da cor laranja/preta está no cromossomo X. Uma fêmea heterozigota ($X^B X^b$) expressa o pelo laranja em clones celulares onde o X preto foi inativado, e pelo preto onde o X laranja foi inativado."
    },
    {
        "enunciado": "O daltonismo clássico (incapacidade de distinguir o vermelho do verde) é uma condição humana condicionada por:",
        "correta": "Um alelo recessivo localizado na porção não homóloga do cromossomo sexual X.",
        "distratores": [
            "Um alelo dominante situado no braço curto do cromossomo sexual masculino Y.",
            "Uma mutação autossômica dominante com penetrância incompleta nos dois sexos.",
            "Uma anomalia estrutural na retina provocada por carência crônica de vitamina C.",
            "Um gene mitocondrial transmitido exclusivamente através da linhagem paterna."
        ],
        "res": "O daltonismo é uma herança recessiva ligada ao cromossomo X. Homens daltônicos têm genótipo $X^d Y$, enquanto mulheres daltônicas necessitam de homozigose recessiva ($X^d X^d$)."
    },
    {
        "enunciado": "Por que o daltonismo e a hemofilia afetam com frequência muito superior os indivíduos do sexo masculino em relação às mulheres?",
        "correta": "Porque os homens são hemizigotos (possuem apenas um cromossomo X), manifestando o alelo recessivo em dose simples.",
        "distratores": [
            "Porque o cromossomo Y carrega alelos mutantes que ativam as anomalias no sangue.",
            "Porque os hormônios masculinos testosterona destroem os pigmentos da retina humana.",
            "Porque as mulheres possuem enzimas hepáticas capazes de consertar alelos recessivos.",
            "Porque homens nunca conseguem produzir anticorpos protetores contra mutações no DNA."
        ],
        "res": "Sendo hemizigotos ($XY$), basta aos homens herdar uma única cópia do alelo recessivo no cromossomo X para exibir a condição. As mulheres ($XX$) só a manifestam se herdarem duas cópias mutantes (uma do pai e outra da mãe)."
    },
    {
        "enunciado": "A hemofilia A é um distúrbio caracterizado por falha na coagulação do sangue decorrente da deficiência de qual proteína plasmática?",
        "correta": "Fator VIII de coagulação, codificado por um gene no cromossomo X.",
        "distratores": [
            "Insulina pancreática de depósito intracelular.",
            "Hemoglobina fetal carreadora de gás carbônico.",
            "Albumina sérica reguladora da pressão osmótica.",
            "Hormônio do crescimento somatotrófico hipofisário."
        ],
        "res": "A hemofilia A clássica resulta da ausência ou defeito no Fator VIII da cascata de coagulação, cujo gene está situado no cromossomo X ($X^h$ recessivo)."
    },
    {
        "enunciado": "Um homem daltônico ($X^d Y$) transmite o seu cromossomo sexual X com o alelo mutante para:",
        "correta": "100% de suas filhas mulheres e para nenhum de seus filhos homens.",
        "distratores": [
            "100% de seus filhos homens e para nenhuma de suas filhas mulheres.",
            "50% de seus filhos homens e 50% de suas filhas mulheres indistintamente.",
            "Apenas para os netos que herdarem o mesmo tipo sanguíneo do sistema ABO.",
            "Exclusivamente para irmãos do sexo masculino por via paterna colateral."
        ],
        "res": "O pai doa obrigatoriamente seu cromossomo Y para todos os filhos do sexo masculino (que recebem o X da mãe) e seu único cromossomo X para todas as filhas do sexo feminino."
    },
    {
        "enunciado": "Qual é o genótipo de uma mulher de visão normal, cujo pai era daltônico?",
        "correta": "$X^D X^d$ (heterozigota portadora obrigatória do alelo do daltonismo).",
        "distratores": [
            "$X^D X^D$ (homozigota dominante pura sem o alelo mutante).",
            "$X^d X^d$ (homozigota recessiva com visão prejudicada para cores).",
            "$X^d Y$ (hemizigota com herança holândrica paterna).",
            "$X0$ (monossômica sem cromatina sexual observável)."
        ],
        "res": "A mulher tem visão normal (possui o alelo $X^D$), mas como seu pai era daltônico ($X^d Y$), ela herdou obrigatoriamente o cromossomo $X^d$ dele, sendo heterozigota portadora ($X^D X^d$)."
    },
    {
        "enunciado": "A herança restrita ao sexo (ou herança holândrica) corresponde àquela determinada por genes situados em qual região cromossômica?",
        "correta": "Na porção não homóloga do cromossomo sexual Y, transmitida exclusivamente de pai para filhos homens.",
        "distratores": [
            "Na porção não homóloga do cromossomo X presente em homens e mulheres.",
            "Em qualquer um dos pares de cromossomos autossômicos do organismo humano.",
            "No genoma circular das mitocôndrias herdado através dos espermatozoides.",
            "Nos centrômeros dos cromossomos metacêntricos durante a metáfase celular."
        ],
        "res": "Genes holândricos estão localizados na região exclusiva do cromossomo Y (sem homologia no X); manifestam-se apenas em machos e passam diretamente de pai para 100% dos descendentes do sexo masculino."
    },
    {
        "enunciado": "O gene SRY (Sex-determining Region Y), presente no cromossomo Y humano, tem como papel biológico fundamental:",
        "correta": "Induzir a diferenciação das gônadas indiferenciadas do embrião em testículos.",
        "distratores": [
            "Bloquear o funcionamento do coração e dos pulmões durante as primeiras semanas.",
            "Inibir a produção de queratina nos folículos capilares de homens idosos.",
            "Estimular o crescimento de dentes caninos afiados em primatas carnívoros.",
            "Produzir anticorpos contra os antígenos de superfície do sistema ABO."
        ],
        "res": "O gene SRY codifica o fator determinante testicular (TDF), que ativa vias genéticas que transformam a gônada embrionária bipotencial em testículo; sua ausência permite o desenvolvimento de ovários."
    },
    {
        "enunciado": "A calvície hereditária precoce é um clássico exemplo humano de herança influenciada pelo sexo porque:",
        "correta": "É determinada por gene autossômico que atua como dominante nos homens e como recessivo nas mulheres.",
        "distratores": [
            "É condicionada por um gene holândrico que só existe nos homens carecas.",
            "É transmitida unicamente através do leite materno nos primeiros meses de vida.",
            "Decorre da inativação de ambos os cromossomos X em mulheres na menopausa.",
            "É causada pela perda de hemoglobina provocada por estresse no trabalho."
        ],
        "res": "O alelo da calvície ($C$) é autossômico. Nos homens, sob a influência da testosterona, o genótipo heterozigoto ($Cc$) expressa a calvície (dominante); nas mulheres, a calvície exige homozigose ($CC$, recessiva)."
    },
    {
        "enunciado": "Ao analisar microscopicamente leucócitos de um homem saudável de cariótipo 46, XY, a contagem esperada de cromatinas sexuais condensadas é de:",
        "correta": "Zero corpúsculos de Barr, pois ele possui apenas um cromossomo X funcional ativo.",
        "distratores": [
            "Um corpúsculo de Barr correspondente à condensação do cromossomo Y.",
            "Dois corpúsculos de Barr localizados nas extremidades do núcleo celular.",
            "Três corpúsculos de Barr formados por fragmentos de DNA mitocondrial.",
            "Quatro corpúsculos de Barr ativos na síntese contínua de testosterona."
        ],
        "res": "A regra de Lyon determina que o número de corpúsculos de Barr é igual ao número de cromossomos X menos 1 ($N = X - 1$). Em homens normais ($XY$), temos $1 - 1 = 0$ corpúsculos de Barr."
    },
    {
        "enunciado": "Na síndrome de Turner, em que a paciente apresenta constituição cromossômica 45, X0, a quantidade de cromossomos X inativados por núcleo equivale a:",
        "correta": "Zero corpúsculos de Barr, pois ela possui apenas um único cromossomo X em seu cariótipo.",
        "distratores": [
            "Um corpúsculo de Barr correspondente ao cromossomo que se duplicou.",
            "Dois corpúsculos de Barr condensados na carioteca da célula somática.",
            "Metade de um corpúsculo de Barr flutuando livremente no citoplasma.",
            "Três corpúsculos de Barr produzidos pela ausência de cromossomos Y."
        ],
        "res": "Aplicando a regra $N = X - 1$: como a mulher com Turner possui apenas um cromossomo X ($X0$), $1 - 1 = 0$; portanto, suas células somáticas não exibem corpúsculo de Barr."
    },
    {
        "enunciado": "Um homem com cariótipo 47, XXY (Síndrome de Klinefelter) apresentará em suas células somáticas interfásicas:",
        "correta": "Um corpúsculo de Barr, decorrente da inativação de um dos seus dois cromossomos X.",
        "distratores": [
            "Nenhum corpúsculo de Barr por pertencer ao sexo cromossômico masculino.",
            "Dois corpúsculos de Barr condensados junto à membrana mitocondrial.",
            "Três corpúsculos de Barr que bloqueiam a divisão celular da medula óssea.",
            "Cromatina sexual gigante formada pela união dos cromossomos X e Y."
        ],
        "res": "Indivíduos Klinefelter possuem dois cromossomos X e um Y ($XXY$). Pela regra $X - 1$: $2 - 1 = 1$ corpúsculo de Barr, comportando-se na lyonização como uma célula feminina comum."
    },
    {
        "enunciado": "Um homem com visão cromática normal ($X^D Y$) casa-se com uma mulher daltônica ($X^d X^d$). A respeito da capacidade visual de todos os filhos biológicos do sexo masculino gerados, constata-se que:",
        "correta": "100% dos filhos homens serão daltônicos ($X^d Y$).",
        "distratores": [
            "100% dos filhos homens terão visão normal protegidos pelo pai biológico.",
            "50% dos filhos homens serão daltônicos e 50% terão visão normal.",
            "75% dos filhos homens serão daltônicos e 25% serão daltônicos parciais.",
            "Nenhum filho homem sobreviverá devido ao efeito letal do alelo mutante."
        ],
        "res": "A mãe daltônica ($X^d X^d$) fornece obrigatoriamente o cromossomo $X^d$ para todos os seus filhos homens, e o pai fornece o cromossomo Y; logo, 100% dos filhos homens serão $X^d Y$ (daltônicos)."
    },
    {
        "enunciado": "Considerando a prole feminina concebida por uma mulher daltônica e um parceiro de visão normal, a condição fenotípica esperada para 100% dessas filhas é:",
        "correta": "100% das filhas mulheres terão visão normal, sendo heterozigotas portadoras ($X^D X^d$).",
        "distratores": [
            "100% das filhas mulheres serão daltônicas homozigotas idênticas à mãe.",
            "50% das filhas mulheres serão daltônicas e 50% terão visão perfeita.",
            "75% das filhas mulheres terão cegueira total para qualquer comprimento de onda.",
            "Todas as filhas mulheres perderão a visão cromática após a fase da menopausa."
        ],
        "res": "Todas as filhas herdam o cromossomo $X^D$ do pai de visão normal e um cromossomo $X^d$ da mãe. Sendo heterozigotas ($X^D X^d$), o alelo dominante assegura visão de cores normal em 100% das filhas."
    },

    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40) — 2 passos cognitivos
    # =========================================================================
    {
        "enunciado": "Um casal em que ambos têm visão normal tem um filho homem daltônico. Qual é a probabilidade de uma filha mulher desse mesmo casal ser daltônica?",
        "correta": "Zero, pois as filhas receberão obrigatoriamente o cromossomo $X^D$ do pai de visão normal.",
        "distratores": [
            "1/4 (ou 25%), aplicando a proporção mendeliana de homozigose recessiva.",
            "1/2 (ou 50%), pois a mãe transfere o alelo mutante para metade das filhas.",
            "1/8 (ou 12,5%), calculando a probabilidade conjunta de sexo e herança gênica.",
            "100%, pois o nascimento do irmão daltônico contamina os óvulos maternos."
        ],
        "res": "O pai tem visão normal e portanto é $X^D Y$. Ele doa obrigatoriamente o alelo dominante $X^D$ para todas as suas filhas mulheres; logo, nenhuma filha pode ser daltônica (chance zero de ser $X^d X^d$)."
    },
    {
        "enunciado": "Qual é a probabilidade de o casal do caso anterior (mulher portadora $X^D X^d \times$ homem normal $X^D Y$) ter uma SEGUNDA CRIANÇA que seja daltônica?",
        "correta": "1/4 (ou 25%), considerando todos os descendentes possíveis ($1/4 X^d Y$).",
        "distratores": [
            "1/2 (ou 50%), calculando a chance isolada sobre os filhos do sexo masculino.",
            "1/8 (ou 12,5%), multiplicando as chances de nascimentos recessivos consecutivos.",
            "3/4 (ou 75%), somando as probabilidades de descendentes com alelos dominantes.",
            "Zero, pois o casal já atingiu a proporção estatística com o primeiro filho."
        ],
        "res": "Os quatro genótipos possíveis na prole são: $1/4 X^D X^D$ (menina normal), $1/4 X^D X^d$ (menina portadora), $1/4 X^D Y$ (menino normal) e $1/4 X^d Y$ (menino daltônico). A chance geral de nascer uma criança daltônica é de 1/4 (25%)."
    },
    {
        "enunciado": "Se a mulher portadora de hemofilia ($X^H X^h$) engravidar de um homem normal ($X^H Y$) e o exame de ultrassom revelar que o bebê é do sexo MASCULINO, qual é a chance de ele ser hemofílico?",
        "correta": "1/2 (ou 50%), pois entre os filhos homens a mãe pode doar o alelo $X^H$ ou o alelo $X^h$ em chances iguais.",
        "distratores": [
            "1/4 (ou 25%), calculando a probabilidade de homozigose sobre o total da gestação.",
            "100%, pois filhos homens de mulheres portadoras herdam sempre a anomalia grave.",
            "Zero, pois o pai normal neutraliza os genes mutantes através do cromossomo Y.",
            "3/4 (ou 75%), somando a probabilidade de manifestação de caracteres congênitos."
        ],
        "res": "Trata-se de probabilidade condicional: já sabemos que o bebê é do sexo masculino ($XY$). O pai fornece o Y; a mãe fornece $X^H$ com chance de $1/2$ ou $X^h$ com $1/2$. Portanto, a chance de ele ser hemofílico ($X^h Y$) é de $1/2$ (50%)."
    },
    {
        "enunciado": "Uma mulher hemofílica ($X^h X^h$) casa-se com um homem normal ($X^H Y$). Se esse casal tiver 4 filhos homens, qual é a probabilidade de que TODOS os quatro sejam hemofílicos?",
        "correta": "100%, pois a mãe só produz óvulos contendo o alelo mutante $X^h$ que será recebido por todos os filhos homens.",
        "distratores": [
            "1/16 (cerca de 6,25%), multiplicando a chance de 1/2 sucessivamente quatro vezes.",
            "1/4 (ou 25%), aplicando a proporção mendeliana de eventos genéticos independentes.",
            "50%, pois metade dos espermatozoides do pai carrega fatores normais de sangue.",
            "Zero, pois a hemofilia é incompatível com o nascimento consecutivo de quatro irmãos."
        ],
        "res": "A mãe hemofílica ($X^h X^h$) transmite o cromossomo $X^h$ para 100% de seus filhos do sexo masculino. Todos os filhos homens serão invariavelmente hemofílicos ($X^h Y$), com probabilidade de 1 (100%)."
    },
    {
        "enunciado": "Em galinhas (sistema ZW), a plumagem barrada (carijó) é determinada por um alelo dominante $Z^B$, e a plumagem não barrada (preta) pelo alelo recessivo $Z^b$. Ao cruzar um galo preto ($Z^b Z^b$) com uma galinha carijó ($Z^B W$), qual é o fenótipo dos filhotes?",
        "correta": "100% dos machos serão carijós ($Z^B Z^b$) e 100% das fêmeas serão pretas ($Z^b W$).",
        "distratores": [
            "100% dos machos serão pretos e 100% das fêmeas serão carijós na linhagem.",
            "50% dos machos e 50% das fêmeas serão carijós sem distinção de gênero sexual.",
            "100% de machos e fêmeas com plumagem rajada intermediária com dominância incompleta.",
            "Apenas filhotes fêmeas nascerão, pois o cromossomo Z mutante é letal para os machos."
        ],
        "res": "O galo preto doa $Z^b$ para todos os descendentes. A galinha carijó doa $Z^B$ para os filhos machos (que se tornam $Z^B Z^b$, carijós) e o cromossomo $W$ para as filhas fêmeas (que se tornam $Z^b W$, pretas)."
    },
    {
        "enunciado": "A hipertricose auricular (presença de pelos grossos na borda da orelha humana) foi historicamente classificada como herança holândrica. Se essa condição for estritamente ligada ao cromossomo Y, o que se espera na genealogia de um homem afetado?",
        "correta": "Todos os seus filhos homens herdarão a condição e nenhuma de suas filhas mulheres a manifestará.",
        "distratores": [
            "Todas as suas filhas mulheres manifestarão a condição e nenhum filho homem a herdará.",
            "Metade de seus netos de ambos os sexos apresentará pelos auriculares na puberdade.",
            "A característica saltará uma geração manifestando-se apenas nos bisnetos maternos.",
            "Apenas descendentes com sangue tipo AB positivo manifestarão o desenvolvimento de pelos."
        ],
        "res": "Genes localizados na porção não homóloga do cromossomo Y são transmitidos exclusivamente de pai para filho homem, sem salto de gerações e sem nunca atingir indivíduos do sexo feminino."
    },
    {
        "enunciado": "Em humanos, a calvície precoce é determinada pelo alelo autossômico $C$, que é dominante em homens e recessivo em mulheres. Um homem não calvo casa-se com uma mulher calva. Qual fenótipo capilar é esperado para seus filhos?",
        "correta": "100% dos filhos homens serão calvos ($Cc$) e 100% das filhas mulheres serão não calvas ($Cc$).",
        "distratores": [
            "100% dos filhos homens e mulheres serão calvos devido à herança materna dominante.",
            "100% dos filhos homens serão normais e 100% das filhas mulheres serão calvas.",
            "50% dos filhos homens serão calvos e 50% das filhas mulheres serão calvas.",
            "Nenhum descendente será calvo porque o pai biológico transmite o alelo recessivo protetor."
        ],
        "res": "O homem não calvo é obrigatoriamente homozigoto recessivo ($cc$). A mulher calva precisa ser homozigota dominante ($CC$). Todos os filhos herdam o genótipo heterozigoto ($Cc$). Em homens, $Cc$ causa calvície; em mulheres, $Cc$ não causa calvície."
    },
    {
        "enunciado": "Dois indivíduos heterozigotos para o gene da calvície ($Cc \times Cc$), ambos com fenótipos compatíveis com seus sexos (homem calvo e mulher não calva), têm filhos. Qual é a chance de nascer um filho HOMEM que seja CALVO?",
        "correta": "3/8 (ou 37,5%), multiplicando a probabilidade de calvície em homens (3/4) pela chance de sexo masculino (1/2).",
        "distratores": [
            "1/4 (ou 25%), considerando a proporção de indivíduos homozigotos dominantes na prole.",
            "1/2 (ou 50%), pois metade dos espermatozoides do pai transmite o alelo da calvície.",
            "1/8 (ou 12,5%), multiplicando a chance de homozigose recessiva pela fração de sexo.",
            "3/4 (ou 75%), calculando a probabilidade direta sem levar em conta o gênero da criança."
        ],
        "res": "Do cruzamento $Cc \times Cc$, os genótipos são: 1/4 CC, 1/2 Cc e 1/4 cc. Em indivíduos do sexo masculino, tanto CC quanto Cc expressam a calvície (3/4). Como a probabilidade de nascer menino é $1/2$: $P = (3/4) \times (1/2) = 3/8$ (37,5%)."
    },
    {
        "enunciado": "Para o mesmo casal heterozigoto ($Cc \times Cc$), qual é a chance de nascer uma filha MULHER que seja CALVA?",
        "correta": "1/8 (ou 12,5%), multiplicando a chance de homozigose CC na mulher (1/4) pela probabilidade de sexo feminino (1/2).",
        "distratores": [
            "3/8 (ou 37,5%), aplicando a proporção de indivíduos que possuem ao menos um alelo C.",
            "1/4 (ou 25%), calculando a frequência de mulheres não afetadas por hormônios androgênicos.",
            "Zero, pois mulheres nunca desenvolvem calvície em nenhuma faixa etária ou genótipo.",
            "1/2 (ou 50%), pois a mãe heterozigota transmite o alelo da calvície em metade dos partos."
        ],
        "res": "Em mulheres, a calvície só se expressa no genótipo homozigoto $CC$, que tem probabilidade de $1/4$. A chance de nascer do sexo feminino é $1/2$. Pela regra do E: $1/4 \times 1/2 = 1/8$ (12,5%)."
    },
    {
        "enunciado": "Indivíduos com trissomia do cromossomo sexual feminino (cariótipo 47, XXX) apresentam em suas células interfásicas um total de estruturas de Barr igual a:",
        "correta": "Dois corpúsculos de Barr, pois dois dos três cromossomos X são inativados precocemente.",
        "distratores": [
            "Três corpúsculos de Barr correspondentes à quantidade total de cromossomos sexuais.",
            "Um corpúsculo de Barr idêntico ao observado em mulheres normais com cariótipo 46, XX.",
            "Nenhum corpúsculo de Barr por excesso de hormônios femininos no citoplasma nuclear.",
            "Quatro corpúsculos de Barr resultantes de permutações anômalas na mitose somática."
        ],
        "res": "Pela regra de compensação de dose ($N = X - 1$): uma mulher com cariótipo $XXX$ mantém apenas um cromossomo X ativo e inativa os outros dois, apresentando $3 - 1 = 2$ corpúsculos de Barr."
    },
    {
        "enunciado": "Um geneticista examina o esfregaço bucal de um indivíduo fenotipicamente masculino e observa a presença de UM corpúsculo de Barr em suas células. Qual é o cariótipo mais provável desse paciente?",
        "correta": "47, XXY (Síndrome de Klinefelter).",
        "distratores": [
            "46, XY (homem com cariótipo normal).",
            "47, XYY (Síndrome do Duplo Y).",
            "45, X0 (Síndrome de Turner masculina).",
            "48, XXXY com múltiplos atrasos mentais."
        ],
        "res": "Homens normais ($XY$) e homens com Duplo Y ($XYY$) têm apenas um X, apresentando zero corpúsculos de Barr. A presença de um corpúsculo de Barr em indivíduo com fenótipo masculino aponta para a existência de dois cromossomos X e um Y ($XXY$, Klinefelter: $2 - 1 = 1$ corpúsculo)."
    },
    {
        "enunciado": "O daltonismo e a hemofilia raramente aparecem em mulheres. Para que uma mulher seja hemofílica ($X^h X^h$), quais devem ser os fenótipos obrigatórios de seus pais?",
        "correta": "O pai deve ser obrigatoriamente hemofílico ($X^h Y$) e a mãe deve ser hemofílica ou portadora ($X^H X^h$).",
        "distratores": [
            "O pai deve ser normal ($X^H Y$) e a mãe deve ser hemofílica homozigota ($X^h X^h$).",
            "Ambos os pais devem ser obrigatoriamente normais sem qualquer alelo mutante na família.",
            "O pai pode ter qualquer fenótipo e a mãe deve ser hemofílica homozigota com sangue Rh negativo.",
            "Apenas o pai precisa ser hemofílico, sendo a constituição genética materna irrelevante."
        ],
        "res": "A mulher hemofílica precisa receber um cromossomo $X^h$ do pai e outro $X^h$ da mãe. O pai doa seu único X; logo, ele deve ser obrigatoriamente hemofílico ($X^h Y$). A mãe deve ter ao menos um $X^h$ (ser portadora $X^H X^h$ ou hemofílica $X^h X^h$)."
    },
    {
        "enunciado": "Em uma família, a mãe é daltônica e o pai tem visão normal. O casal tem três filhos homens e duas filhas mulheres. Quantos desses cinco filhos terão visão normal de cores?",
        "correta": "Duas crianças (exatamente as duas filhas mulheres, que herdam o alelo normal $X^D$ do pai).",
        "distratores": [
            "Três crianças (exatamente os três filhos homens que herdam a visão do pai).",
            "Todas as cinco crianças terão visão normal protegidas por dominância completa.",
            "Nenhuma criança terá visão normal, pois o daltonismo materno sempre prevalece.",
            "Quatro crianças, pois apenas o primeiro filho homem nasce com a anomalia visual."
        ],
        "res": "O cruzamento é $X^d X^d \times X^D Y$. As duas filhas mulheres recebem $X^D$ do pai e $X^d$ da mãe, sendo heterozigotas normais ($X^D X^d$). Os três filhos homens recebem $X^d$ da mãe e Y do pai, sendo daltônicos ($X^d Y$). Logo, apenas as duas filhas têm visão normal."
    },
    {
        "enunciado": "A raqueatismo hipofosfatêmico resistente à vitamina D é uma condição rara determinada por um alelo dominante ligado ao cromossomo X ($X^R$). Um homem afetado ($X^R Y$) casa-se com uma mulher normal ($X^r X^r$). Qual é o padrão de manifestação nos filhos?",
        "correta": "100% das filhas mulheres serão afetadas e nenhum dos filhos homens terá a anomalia.",
        "distratores": [
            "100% dos filhos homens serão afetados e nenhuma das filhas mulheres manifestará o traço.",
            "50% dos filhos homens e 50% das filhas mulheres serão afetados pelo alelo dominante.",
            "Nenhum filho será afetado porque a mãe transmite o alelo recessivo protetor em dose dupla.",
            "Todos os descendentes de ambos os sexos nascerão saudáveis por compensação celular."
        ],
        "res": "Como a herança é dominante ligada ao X, o pai afetado ($X^R Y$) transfere seu cromossomo $X^R$ para 100% de suas filhas mulheres (que manifestam a anomalia) e seu cromossomo Y para os filhos homens (que herdam o $X^r$ normal da mãe, sendo 100% normais)."
    },
    {
        "enunciado": "Em um heredograma familiar, observa-se que todos os homens afetados por uma anomalia geram filhas 100% afetadas e filhos homens 100% normais. Esse padrão é diagnóstico de:",
        "correta": "Herança dominante ligada ao cromossomo sexual X.",
        "distratores": [
            "Herança recessiva ligada ao cromossomo sexual X.",
            "Herança holândrica restrita ao cromossomo sexual Y.",
            "Herança autossômica recessiva com consanguinidade.",
            "Herança mitocondrial materna com penetrância incompleta."
        ],
        "res": "Na herança dominante ligada ao X, os pais afetados ($X^A Y$) transmitem o alelo doente para todas as suas filhas (que serão $X^A X^a$ e expressarão a doença) e nunca para os filhos homens (que recebem o cromossomo Y)."
    },
    {
        "enunciado": "Por que mulheres heterozigotas para o daltonismo ($X^D X^d$) podem ocasionalmente apresentar pequenos mosaicos retinianos com discreta deficiência na percepção de cores?",
        "correta": "Devido à inativação aleatória do cromossomo X (lyonização) nas células precursoras dos cones da retina.",
        "distratores": [
            "Porque o alelo mutante $X^d$ consome todas as moléculas de glicose do humor aquoso.",
            "Porque os cromossomos sexuais se fundem de forma anômala na presença de luz solar intensa.",
            "Porque a testosterona presente no sangue feminino destrói o nervo óptico esquerdo.",
            "Porque o gene do daltonismo sofre translocação recíproca para o cromossomo 21 na puberdade."
        ],
        "res": "A inativação do X é aleatória: em alguns cones da retina o cromossomo $X^D$ normal permanece ativo; em outros cones, o $X^D$ é inativado e o $X^d$ mutante fica ativo, criando um mosaico funcional celular."
    },
    {
        "enunciado": "Um casal procura aconselhamento genético porque o homem é daltônico ($X^d Y$) e a mulher tem visão normal, mas é filha de pai daltônico ($X^D X^d$). Qual é a chance de nascer uma criança DALTÔNICA, independentemente do sexo?",
        "correta": "1/2 (ou 50%), pois tanto metade das filhas ($X^d X^d$) quanto metade dos filhos homens ($X^d Y$) serão daltônicos.",
        "distratores": [
            "1/4 (ou 25%), aplicando a proporção de homozigose recessiva no cruzamento de híbridos.",
            "3/4 (ou 75%), somando a frequência de indivíduos que herdam alelos mutantes da família.",
            "100%, pois o pai é afetado e a mãe possui histórico familiar comprovado de daltonismo.",
            "Zero, pois mulheres portadoras sempre neutralizam os espermatozoides daltônicos no útero."
        ],
        "res": "O cruzamento é $X^D X^d \times X^d Y$. Os genótipos são: $1/4 X^D X^d$ (menina normal), $1/4 X^d X^d$ (menina daltônica), $1/4 X^D Y$ (menino normal) e $1/4 X^d Y$ (menino daltônico). Somando os daltônicos: $1/4 + 1/4 = 2/4 = 1/2$ (50%)."
    },
    {
        "enunciado": "Do mesmo casal anterior ($X^D X^d \times X^d Y$), se nascer uma MENINA, qual é a probabilidade de ela ser daltônica?",
        "correta": "1/2 (ou 50%), pois entre as filhas mulheres metade será $X^D X^d$ (normal) e metade será $X^d X^d$ (daltônica).",
        "distratores": [
            "1/4 (ou 25%), considerando o total de combinações alélicas do quadro de Punnett.",
            "100%, pois o pai biológico transmite o alelo recessivo para todas as filhas geradas.",
            "Zero, pois mulheres nunca manifestam daltonismo em nenhuma circunstância biológica.",
            "3/4 (ou 75%), aplicando a probabilidade de expressão de caracteres recessivos em mosaico."
        ],
        "res": "O espaço amostral restringe-se às filhas do sexo feminino: $X^D X^d$ (normal portadora) e $X^d X^d$ (daltônica). A chance de uma menina ser daltônica é de $1/2$ (50%)."
    },
    {
        "enunciado": "Uma mulher normal casa-se com um homem normal. O casal tem um filho homem com hemofilia. O que se pode deduzir com certeza a respeito dos avós dessa criança?",
        "correta": "A avó materna da criança é portadora do alelo da hemofilia OU o avô materno era hemofílico.",
        "distratores": [
            "O avô paterno da criança era obrigatoriamente hemofílico homozigoto.",
            "A avó paterna da criança transmitiu o gene mutante através do cromossomo Y.",
            "Ambos os avós paternos eram necessariamente portadores assintomáticos do traço.",
            "A mãe biológica sofreu uma mutação somática exclusiva induzida por fatores térmicos."
        ],
        "res": "O menino hemofílico ($X^h Y$) herdou o alelo $X^h$ de sua mãe ($X^H X^h$), pois o pai normal forneceu o Y. A mãe, por sua vez, deve ter herdado o alelo $X^h$ de seu pai (que seria $X^h Y$, hemofílico) ou de sua mãe (que seria portadora $X^H X^h$)."
    },
    {
        "enunciado": "Em répteis com determinação sexual por temperatura (como jacarés do pantanal), a incubação a temperaturas intermediárias (~32 °C) produz predominantemente machos, enquanto temperaturas extremas (< 30 °C ou > 34 °C) produzem fêmeas. O aquecimento global pode afetar essas populações:",
        "correta": "Desbalanceando drasticamente a razão sexual da prole, comprometendo a reprodução e viabilidade da espécie.",
        "distratores": [
            "Transformando todas as fêmeas adultas em machos partenogenéticos estéreis.",
            "Destruindo o DNA mitocondrial dos ovos antes do início da clivagem celular.",
            "Eliminando todos os cromossomos autossômicos por desnaturação térmica celular.",
            "Tornando as cascas dos ovos transparentes e impedindo a oxigenação embrionária."
        ],
        "res": "O aumento sustentado das temperaturas dos ninhos altera a proporção entre machos e fêmeas (skewed sex ratio), podendo gerar populações quase monosexuais incapazes de manter a taxa reprodutiva da espécie."
    },

    # =========================================================================
    # NÍVEL DIFÍCIL (Questões 41 a 60) — Scaffolding Etapa 1 e Etapa 2
    # =========================================================================
    {
        "enunciado": "Um casal procura serviço de aconselhamento genético. O homem tem visão normal e é albino (aa $X^D Y$). A mulher tem pigmentação normal, não é daltônica, mas seu pai era albino e daltônico. Qual é a probabilidade de o casal ter um filho HOMEM que seja ALBINO E DALTÔNICO?",
        "correta": "1/8 (ou 12,5%), calculada multiplicando $P(\text{albino}) = 1/2$ por $P(\text{menino daltônico}) = 1/4$.",
        "distratores": [
            "1/16 (ou 6,25%), calculando a probabilidade de homozigose em todos os pares de alelos.",
            "1/4 (ou 25%), considerando apenas a segregação do gene autossômico do albinismo.",
            "3/16 (ou 18,75%), aplicando a proporção de descendentes fenotipicamente recombinantes.",
            "Zero, pois genes autossômicos e ligados ao sexo se anulam mutuamente na fecundação."
        ],
        "res": "A análise combina um gene autossômico independente com um gene ligado ao cromossomo sexual.\n- **Etapa 1:** Para o albinismo autossômico, o homem é $aa$ e a mulher é heterozigota $Aa$ (filha de pai albino); a probabilidade de nascer um filho albino ($aa$) é de $1/2$.\n- **Etapa 2:** Para o daltonismo, o homem é $X^D Y$ e a mulher é portadora $X^D X^d$ (filha de pai daltônico). A chance de gerar um filho do sexo masculino daltônico ($X^d Y$) é de $1/4$. Pela regra do E: $P = (1/2) \times (1/4) = 1/8$ (12,5%)."
    },
    {
        "enunciado": "Considerando a união entre homem albino de visão normal ($aa X^D Y$) e mulher com pigmentação normal portadora de daltonismo ($Aa X^D X^d$), a chance de gerarem uma criança com pigmentação e visão normais é:",
        "correta": "3/8 (ou 37,5%), calculada multiplicando $P(\text{pigmentação normal}) = 1/2$ por $P(\text{visão normal}) = 3/4$.",
        "distratores": [
            "9/16 (ou 56,25%), correspondendo à proporção clássica mendeliana de duplo-dominantes.",
            "1/4 (ou 25%), aplicando a proporção de indivíduos com fenótipos parentais puros.",
            "1/8 (ou 12,5%), calculando a probabilidade de nascimentos com alelos recessivos.",
            "1/2 (ou 50%), somando as chances de expressão de alelos normais dos dois sistemas."
        ],
        "res": "A resolução analisa a expressão dominante em ambos os sistemas biológicos independentes.\n- **Etapa 1:** A chance de o concepto herdar pigmentação de pele normal ($Aa$) do cruzamento $aa \times Aa$ é de $1/2$.\n- **Etapa 2:** Do cruzamento $X^D Y \times X^D X^d$, a chance de visão normal (meninas $X^D X^D$ e $X^D X^d$, e meninos $X^D Y$) é de $3/4$. Multiplicando: $P = (1/2) \times (3/4) = 3/8$ (37,5%)."
    },
    {
        "enunciado": "Em gatos domésticos, a pelagem cálico (tricolor) depende da heterozigose para o gene da cor no cromossomo X ($X^B X^b$). Muito raramente, nasce um gato macho com pelagem cálico. Qual aberração cromossômica e condição clínica justificam esse macho tricolor?",
        "correta": "Cariótipo 39, XXY (equivalente felino da Síndrome de Klinefelter), sendo o animal estéril e com corpúsculo de Barr.",
        "distratores": [
            "Cariótipo 38, XY com mutação somática no gene SRY tornando o macho fértil e sem cromatina sexual.",
            "Monossomia do cromossomo X (37, X0) que amplifica a síntese de melanina por via mitocondrial.",
            "Trissomia autossômica do cromossomo 21 felino acompanhada de albinismo oculocutâneo.",
            "Duplicação do cromossomo sexual Y gerando um macho hiper-agressivo com duas caudas."
        ],
        "res": "A manifestação do fenótipo tricolor exige a presença de dois cromossomos X diferentes.\n- **Etapa 1:** Como o gene da cor do pelo está no cromossomo X, para exibir simultaneamente manchas pretas ($X^b$) e laranjas ($X^B$) com lyonização, o gato precisa ter dois cromossomos X ($X^B X^b$).\n- **Etapa 2:** Para ser fenotipicamente macho, é obrigatória a presença do cromossomo Y (com o gene SRY). Portanto, o gato macho cálico apresenta cariótipo XXY (Síndrome de Klinefelter), sendo invariavelmente estéril e portador de cromatina sexual."
    },
    {
        "enunciado": "Um homem com visão normal casa-se com uma mulher daltônica. O casal gera uma criança com Síndrome de Turner (45, X0) que é DALTÔNICA. Em qual dos genitores ocorreu a não disjunção meiótica causadora dessa aneuploidia?",
        "correta": "No pai biológico, pois o único cromossomo X da criança veio necessariamente da mãe daltônica.",
        "distratores": [
            "Na mãe biológica, que perdeu seu cromossomo normal durante a primeira divisão meiótica.",
            "Em ambos os genitores simultaneamente por falha de condensação das fibras do fuso mitótico.",
            "No pai biológico durante a espermatogênese que gerou um espermatozoide com dois cromossomos Y.",
            "A não disjunção ocorreu no útero materno após o término completo da clivagem embrionária."
        ],
        "res": "A elucidação citogenética baseia-se na origem do alelo mutante manifesto na prole.\n- **Etapa 1:** A criança é daltônica e tem cariótipo $X0$ ($X^d 0$); logo, seu único cromossomo X carrega o alelo mutante $X^d$ herdado da mãe daltônica ($X^d X^d$).\n- **Etapa 2:** O pai tem visão normal ($X^D Y$); se ele tivesse enviado seu cromossomo X ($X^D$), a menina teria visão normal. Como a criança não recebeu nenhum cromossomo sexual do pai, a não disjunção ocorreu na espermatogênese paterna, gerando um espermatozoide sem cromossomo sexual (nulo)."
    },
    {
        "enunciado": "Se a mesma mulher daltônica ($X^d X^d$) gerasse com o marido de visão normal ($X^D Y$) uma filha com Síndrome de Turner (45, X0) com VISÃO NORMAL, onde teria ocorrido a não disjunção cromossômica?",
        "correta": "Na mãe biológica, pois o único cromossomo X recebido pela menina ($X^D$) proveio do pai de visão normal.",
        "distratores": [
            "No pai biológico, que duplicou seu cromossomo sexual Y durante a segunda divisão meiótica.",
            "Na mãe biológica durante a ovulogênese que gerou um óvulo com dois corpúsculos de Barr.",
            "Em ambos os genitores por incompatibilidade sorológica de antígenos do sistema ABO.",
            "No feto durante a gastrulação por inativação seletiva da enzima DNA polimerase."
        ],
        "res": "A análise segue a lógica oposta ao caso anterior.\n- **Etapa 1:** A menina Turner tem visão normal ($X^D 0$). A mãe é daltônica ($X^d X^d$) e não possui o alelo $X^D$; logo, o cromossomo $X^D$ foi herdado obrigatoriamente do pai.\n- **Etapa 2:** Isso comprova que a mãe doou um óvulo sem cromossomo sexual (óvulo nulo) decorrente de não disjunção meiótica materna, enquanto o espermatozoide paterno forneceu normalmente o cromossomo $X^D$."
    },
    {
        "enunciado": "Um homem hemofílico e daltônico ($X^{h,d} Y$) casa-se com uma mulher homozigota normal para ambos os caracteres ($X^{H,D} X^{H,D}$). As filhas desse casal casam-se com homens normais. Supondo que não ocorra recombinação gênica entre os dois loci, qual é a chance de uma dessas filhas ter um filho homem com AMBAS as anomalias?",
        "correta": "1/4 (ou 25%), pois metade dos filhos homens receberá o cromossomo parental $X^{h,d}$ da mãe portadora.",
        "distratores": [
            "1/2 (ou 50%), calculando a probabilidade direta de herança do cromossomo materno.",
            "1/16 (ou 6,25%), multiplicando as chances de mutações em genes adjacentes.",
            "1/8 (ou 12,5%), considerando a segregação independente em pares cromossômicos distintos.",
            "Zero, pois a hemofilia impede o desenvolvimento de daltonismo no mesmo cromossomo."
        ],
        "res": "A herança simultânea de dois genes no mesmo cromossomo X resolve-se em duas etapas.\n- **Etapa 1:** A filha herda o cromossomo $X^{h,d}$ do pai e $X^{H,D}$ da mãe, sendo duplo-heterozigota em conformação acoplada ($X^{H,D} / X^{h,d}$). Ao casar com homem normal ($X^{H,D} Y$), a prole masculina recebe o cromossomo Y do pai.\n- **Etapa 2:** Sem crossing-over, a mãe produz 50% de óvulos $X^{H,D}$ e 50% $X^{h,d}$. A probabilidade de nascer um filho homem ($P=1/2$) que receba o cromossomo duplo-mutante ($P=1/2$) é $1/2 \times 1/2 = 1/4$ (25%)."
    },
    {
        "enunciado": "Uma mulher com coagulação normal, cujo pai era hemofílico, casa-se com um homem normal. O casal tem uma filha mulher com coagulação perfeitamente normal. Qual é a probabilidade de essa filha ser portadora heterozigota do alelo da hemofilia?",
        "correta": "1/2 (ou 50%), pois a mãe transfere o cromossomo com o alelo mutante para metade de suas filhas.",
        "distratores": [
            "1/4 (ou 25%), aplicando a proporção de homozigose recessiva no cruzamento de híbridos.",
            "100%, pois o avô materno era hemofílico e transfere o traço obrigatoriamente para as netas.",
            "Zero, pois o pai normal sempre elimina o risco de transmissão de anomalias ligadas ao X.",
            "3/4 (ou 75%), somando as frações observadas na genealogia de famílias hemofílicas."
        ],
        "res": "A dedução sobre descendentes femininas ocorre em duas etapas.\n- **Etapa 1:** A mãe é heterozigota obrigatória ($X^H X^h$) por ser filha de homem hemofílico ($X^h Y$). O marido é normal ($X^H Y$).\n- **Etapa 2:** As filhas mulheres recebem obrigatoriamente o alelo $X^H$ do pai. Da mãe, 50% recebem $X^H$ (tornando-se $X^H X^H$, normais não portadoras) e 50% recebem $X^h$ (tornando-se $X^H X^h$, portadoras normais). Logo, a chance de ser portadora é de $1/2$ (50%)."
    },
    {
        "enunciado": "Em um cruzamento entre um galo carijó heterozigoto ($Z^B Z^b$) e uma galinha carijó ($Z^B W$), qual é a proporção de filhotes PRETOS (não carijós) esperada na prole total?",
        "correta": "1/4 (ou 25%), correspondendo exclusivamente às fêmeas de genótipo $Z^b W$.",
        "distratores": [
            "1/2 (ou 50%), aplicando a proporção de homozigose recessiva entre indivíduos machos.",
            "3/4 (ou 75%), somando as chances de nascimento de aves com plumagem carijó dominante.",
            "1/8 (ou 12,5%), calculando a probabilidade de mutações meióticas no cromossomo W.",
            "Zero, pois ambos os genitores são carijós e impedem o nascimento de descendentes pretos."
        ],
        "res": "O cruzamento no sistema ZW divide a prole fenotípica por sexo em duas etapas.\n- **Etapa 1:** Os genótipos gerados do cruzamento $Z^B Z^b \times Z^B W$ são: $1/4 Z^B Z^B$ (macho carijó), $1/4 Z^B Z^b$ (macho carijó), $1/4 Z^B W$ (fêmea carijó) e $1/4 Z^b W$ (fêmea preta).\n- **Etapa 2:** Todos os machos recebem ao menos um alelo $Z^B$ e são carijós. O fenótipo preto só aparece nas fêmeas que herdam $Z^b$ do pai e W da mãe ($Z^b W$), correspondendo a $1/4$ (25%) da prole total."
    },
    {
        "enunciado": "Um homem calvo heterozigoto ($Cc$) com visão normal ($X^D Y$) casa-se com uma mulher não calva heterozigota ($Cc$) portadora de daltonismo ($X^D X^d$). Qual é a chance de terem um filho HOMEM que seja CALVO E DALTÔNICO?",
        "correta": "3/16 (ou 18,75%), calculada multiplicando $P(\text{calvo em homem}) = 3/4$ por $P(\text{menino daltônico}) = 1/4$.",
        "distratores": [
            "1/16 (ou 6,25%), correspondendo à probabilidade de homozigose recessiva em ambos os loci.",
            "1/8 (ou 12,5%), calculando a probabilidade de herança de genes autossômicos maternos.",
            "9/16 (ou 56,25%), aplicando a proporção mendeliana clássica de indivíduos duplo-dominantes.",
            "1/4 (ou 25%), somando as frequências fenotípicas observadas em famílias com calvície."
        ],
        "res": "A análise conjuga herança influenciada pelo sexo com herança ligada ao X.\n- **Etapa 1:** Para a calvície, do cruzamento $Cc \times Cc$, a probabilidade de um indivíduo do sexo masculino manifestar calvície (genótipos CC ou Cc) é de $3/4$.\n- **Etapa 2:** Para o daltonismo, do cruzamento $X^D Y \times X^D X^d$, a chance de nascer uma criança do sexo masculino e daltônica ($X^d Y$) é de $1/4$. Pela regra do E: $P = (3/4) \times (1/4) = 3/16$ (18,75%)."
    },
    {
        "enunciado": "Em relação ao casal duplo-heterozigoto ($Cc X^D Y$ e $Cc X^D X^d$), qual é a chance teórica exata de o nascimento resultar em uma menina que seja simultaneamente calva e daltônica?",
        "correta": "Zero, pois o pai com visão normal fornece o cromossomo $X^D$, impossibilitando que qualquer filha seja daltônica.",
        "distratores": [
            "1/16 (ou 6,25%), multiplicando as chances de homozigose feminina para ambos os caracteres.",
            "1/8 (ou 12,5%), calculando a probabilidade de herança de alelos dominantes paternos.",
            "3/16 (ou 18,75%), aplicando a proporção de recombinantes fenotípicos na descendência.",
            "1/32 (cerca de 3,12%), considerando a penetrância incompleta dos hormônios sexuais."
        ],
        "res": "A resolução baseia-se na impossibilidade de manifestação recessiva ligada ao X.\n- **Etapa 1:** A probabilidade de nascer uma mulher calva ($CC$) é de $1/4 \times 1/2 = 1/8$.\n- **Etapa 2:** No entanto, para ser daltônica a mulher precisaria de dois alelos recessivos ($X^d X^d$). Como o pai tem visão normal ($X^D Y$), ele doa $X^D$ para 100% de suas filhas mulheres; logo, nenhuma filha pode ser daltônica ($P = 0$). Assim, $P = (1/8) \times 0 = 0$."
    },
    {
        "enunciado": "Em uma investigação forense, um homem com hemofilia afirma que não pode ser o pai biológico de uma menina hemofílica cuja mãe tem coagulação normal. A perícia genética conclui que:",
        "correta": "O homem pode ser o pai biológico, desde que a mãe da menina seja portadora assintomática da hemofilia ($X^H X^h$).",
        "distratores": [
            "O homem está definitivamente excluído, pois pais hemofílicos nunca transmitem anomalias para filhas.",
            "A mãe biológica necessariamente cometeu falso testemunho por não manifestar hemofilia grave.",
            "A menina sofreu mutação no cromossomo Y herdado do suposto pai biológico investigado.",
            "O homem é obrigatoriamente inocente, pois meninas hemofílicas exigem mães obrigatoriamente hemofílicas."
        ],
        "res": "A formação de uma menina hemofílica ($X^h X^h$) exige duas fontes do alelo mutante.\n- **Etapa 1:** A menina hemofílica necessita herdar um cromossomo $X^h$ do pai e outro $X^h$ da mãe.\n- **Etapa 2:** Como o suposto pai é hemofílico ($X^h Y$), ele doa exatamente o cromossomo $X^h$ necessário. Se a mãe de coagulação normal for heterozigota portadora ($X^H X^h$), a menina receberá o segundo $X^h$ dela; portanto, o homem não pode ser excluído da paternidade."
    },
    {
        "enunciado": "Um geneticista descobre uma nova espécie de inseto em que as fêmeas têm 20 cromossomos e os machos têm 19 cromossomos nas células somáticas. Qual é o sistema de determinação sexual dessa espécie e o cariótipo dos gametas?",
        "correta": "Sistema X0; fêmeas produzem óvulos com 10 cromossomos (9A + X); machos produzem espermatozoides com 10 (9A + X) ou com 9 cromossomos (9A + 0).",
        "distratores": [
            "Sistema XY; machos produzem gametas com cromossomo Y degenerado de massa molecular nula.",
            "Sistema ZW; fêmeas são haploides com 10 cromossomos e machos são diploides com 19 cromossomos.",
            "Haplodiploidia pura; machos são gerados por fecundação e fêmeas por partenogênese induzida.",
            "Sistema térmico TSD; os cromossomos se fundem durante as noites frias de acasalamento."
        ],
        "res": "A dedução citogenética decorre da contagem de cromossomos homólogos.\n- **Etapa 1:** A diferença de exatamente um cromossomo a menos nos machos (19 vs 20) é diagnóstica do sistema X0 (fêmeas 2n = 18A + XX; machos 2n = 18A + X0).\n- **Etapa 2:** A meiose feminina gera 100% de óvulos com 9 autossomos e um X (10 cromossomos). A meiose masculina gera 50% de espermatozoides com 9A + X (10 cromossomos) e 50% com 9A + 0 (9 cromossomos)."
    },
    {
        "enunciado": "Em humanos, a Síndrome de Rett é uma condição neurológica dominante ligada ao cromossomo X ($X^R$) que é letal no período embrionário em homens hemizigotos ($X^R Y$). Se uma mulher com Síndrome de Rett ($X^R X^r$) engravidar de um homem normal ($X^r Y$), qual proporção dos conceptos VIÁVEIS ao nascer será afetada?",
        "correta": "1/3 (cerca de 33,3%), pois o concepto masculino afetado ($X^R Y$) é inviável e morre na gestação.",
        "distratores": [
            "1/2 (ou 50%), aplicando a probabilidade mendeliana padrão para alelos dominantes viáveis.",
            "1/4 (ou 25%), correspondendo à proporção de indivíduos com fenótipos homozigotos puros.",
            "Zero, pois mulheres com anomalias ligadas ao X só conseguem gerar filhas portadoras normais.",
            "3/4 (ou 75%), somando as classes que herdam o alelo dominante mutante da mãe."
        ],
        "res": "A letalidade embrionária restrita aos indivíduos masculinos altera o espaço amostral.\n- **Etapa 1:** O cruzamento $X^R X^r \times X^r Y$ produz: $1/4 X^R X^r$ (menina afetada), $1/4 X^r X^r$ (menina normal), $1/4 X^r Y$ (menino normal) e $1/4 X^R Y$ (menino afetado letal, aborto precoce).\n- **Etapa 2:** Descartando o concepto inviável, restam 3 possibilidades viáveis ao nascer. Dentre essas, apenas a menina $X^R X^r$ manifesta a síndrome; logo, a proporção na prole viável é de 1 em 3 (1/3 ou ~33,3%)."
    },
    {
        "enunciado": "Qual proporção de filhos do sexo MASCULINO viáveis ao nascer desse mesmo casal (mulher $X^R X^r \times$ homem $X^r Y$) apresentará a Síndrome de Rett?",
        "correta": "Zero, pois 100% dos filhos homens nascidos vivos serão normais ($X^r Y$), já que os portadores do alelo $X^R$ morrem no útero.",
        "distratores": [
            "1/2 (ou 50%), correspondendo à metade de homens concebidos na fertilização inicial.",
            "1/3 (cerca de 33,3%), dividindo os conceptos viáveis entre os genótipos masculinos.",
            "100%, pois o alelo dominante materno é letal apenas após a conclusão do parto.",
            "1/4 (ou 25%), calculando a probabilidade de homozigose dominante embrionária."
        ],
        "res": "A análise condicional sobre a prole masculina viva define o resultado em duas etapas.\n- **Etapa 1:** Entre os conceptos masculinos fertilizados, metade é $X^R Y$ (morre no útero) e metade é $X^r Y$ (normal viável).\n- **Etapa 2:** Como o feto $X^R Y$ sofre aborto espontâneo, todo e qualquer filho do sexo masculino que nasça vivo dessa mãe terá obrigatoriamente o genótipo $X^r Y$ (100% dos nascidos vivos serão saudáveis, probabilidade de doença zero)."
    },
    {
        "enunciado": "Em drosófilas, a cor dos olhos pode ser vermelha (dominante, $X^w+$) ou branca (recessiva, $X^w$). Thomas Hunt Morgan cruzou fêmeas de olhos brancos com machos de olhos vermelhos. Qual resultado fenotípico em F1 comprovou historicamente a ligação do gene ao cromossomo X?",
        "correta": "100% das fêmeas nasceram com olhos vermelhos e 100% dos machos nasceram com olhos brancos.",
        "distratores": [
            "100% dos machos e fêmeas nasceram com olhos vermelhos idênticos aos do pai biológico.",
            "100% dos machos nasceram com olhos vermelhos e 100% das fêmeas com olhos brancos.",
            "50% de machos e fêmeas com olhos rosados em herança intermediária sem dominância.",
            "Todos os descendentes machos morreram por ausência de hemoglobina funcional no olho."
        ],
        "res": "O cruzamento recíproco de Morgan elucidou a teoria cromossômica da herança em duas etapas.\n- **Etapa 1:** A fêmea de olhos brancos ($X^w X^w$) transfere o cromossomo $X^w$ para todos os seus filhos machos, que recebem o cromossomo Y do pai, nascendo 100% com olhos brancos ($X^w Y$).\n- **Etapa 2:** As filhas fêmeas recebem o alelo dominante $X^{w+}$ do pai de olhos vermelhos e $X^w$ da mãe, nascendo 100% com olhos vermelhos ($X^{w+} X^w$), confirmando que o gene está fisicamente no cromossomo X."
    },
    {
        "enunciado": "Se os indivíduos da geração F1 de Morgan forem cruzados entre si (fêmea vermelha $X^{w+} X^w \times$ macho branco $X^w Y$), qual proporção fenotípica é esperada na geração F2?",
        "correta": "1 fêmea vermelha : 1 fêmea branca : 1 macho vermelho : 1 macho branco (proporção 1:1:1:1).",
        "distratores": [
            "3 moscas vermelhas para 1 branca, sem qualquer diferença de coloração entre os sexos.",
            "100% de fêmeas vermelhas e 100% de machos brancos como na primeira geração F1.",
            "1 fêmea vermelha : 2 fêmeas rosas : 1 macho branco com herança codominante.",
            "Apenas moscas fêmeas com olhos brancos e machos cegos com olhos transparentes."
        ],
        "res": "A análise da geração F2 resulta da combinação dos gametas em duas etapas.\n- **Etapa 1:** A fêmea F1 produz gametas $X^{w+}$ e $X^w$ (50% cada). O macho F1 produz gametas $X^w$ e Y (50% cada).\n- **Etapa 2:** As combinações são: $1/4 X^{w+} X^w$ (fêmea vermelha), $1/4 X^w X^w$ (fêmea branca), $1/4 X^{w+} Y$ (macho vermelho) e $1/4 X^w Y$ (macho branco), produzindo a proporção de 1:1:1:1."
    },
    {
        "enunciado": "Um homem hemofílico tem um irmão gêmeo idêntico (monozigótico). Esse irmão casa-se com uma mulher homozigota normal sem casos de hemofilia na família ($X^H X^H$). Qual é a chance de nascer um filho homem hemofílico desse casamento?",
        "correta": "Zero, pois gêmeos monozigóticos têm genótipos idênticos ($X^h Y$) e o pai transmite o cromossomo Y para os filhos homens.",
        "distratores": [
            "1/2 (ou 50%), pois a hemofilia salta de um irmão para o outro durante a fecundação.",
            "1/4 (ou 25%), aplicando a probabilidade de homozigose recessiva no nascimento de gêmeos.",
            "100%, pois o pai é hemofílico e contamina todos os espermatozoides com fatores mutantes.",
            "1/8 (ou 12,5%), calculando a probabilidade de mutações meióticas em irmãos univitelinos."
        ],
        "res": "A determinação baseia-se na identidade genética e na segregação do cromossomo Y.\n- **Etapa 1:** Como são gêmeos monozigóticos, o irmão tem o mesmo genótipo do afetado: é hemofílico ($X^h Y$). A esposa é homozigota normal ($X^H X^H$).\n- **Etapa 2:** Os filhos do sexo masculino recebem o cromossomo Y do pai e um cromossomo normal $X^H$ da mãe; logo, 100% dos filhos homens serão normais ($X^H Y$), sendo a probabilidade de hemofilia igual a zero."
    },
    {
        "enunciado": "Em uma família com histórico de daltonismo, uma mulher normal tem mãe daltônica e casa-se com um homem de visão normal. O primeiro filho do casal é daltônico. Qual é a probabilidade de o casal ter um segundo filho do sexo MASCULINO E COM VISÃO NORMAL?",
        "correta": "1/4 (ou 25%), pois a mãe é heterozigota ($X^D X^d$) e doa o alelo normal $X^D$ em 50% das fecundações masculinas.",
        "distratores": [
            "1/2 (ou 50%), considerando a probabilidade isolada de visão normal entre homens.",
            "3/4 (ou 75%), somando as chances de nascimento de crianças com visão perfeita.",
            "1/8 (ou 12,5%), multiplicando as frações observadas nos dois primeiros partos.",
            "Zero, pois a mãe que tem mãe daltônica só consegue gerar filhos homens com daltonismo."
        ],
        "res": "A dedução genotípica da mãe e a probabilidade de novo nascimento ocorrem em duas etapas.\n- **Etapa 1:** A mulher é normal, mas como sua mãe era daltônica ($X^d X^d$), ela é heterozigota portadora obrigatória ($X^D X^d$). O marido tem visão normal ($X^D Y$).\n- **Etapa 2:** Para o próximo nascimento, a probabilidade de ser do sexo masculino é $1/2$ e a de o menino receber o cromossomo normal $X^D$ da mãe é $1/2$. Pela regra do E: $P = (1/2) \times (1/2) = 1/4$ (25%)."
    },
    {
        "enunciado": "A amelogênese imperfeita ligada ao cromossomo X é causada por um alelo mutante dominante que afeta a formação do esmalte dentário ($X^A$). Um homem com dentes anômalos ($X^A Y$) casa-se com uma mulher de dentes normais ($X^a X^a$). Qual é o risco de seus descendentes herdarem a anomalia?",
        "correta": "100% das filhas mulheres serão afetadas e 0% dos filhos homens serão afetados.",
        "distratores": [
            "100% dos filhos homens serão afetados e 0% das filhas mulheres serão afetadas.",
            "50% dos filhos de ambos os sexos serão afetados por segregação independente clássica.",
            "75% das filhas mulheres e 25% dos filhos homens sofrerão esmalte dentário defeituoso.",
            "Nenhum descendente será afetado, pois a mãe normal conserta o esmalte com flúor salivar."
        ],
        "res": "A transmissão de um caráter dominante ligado ao cromossomo X resolve-se em duas etapas.\n- **Etapa 1:** O homem doa seu único cromossomo $X^A$ portador da mutação para 100% de suas filhas mulheres. Como o alelo é dominante, todas as filhas mulheres manifestarão o esmalte imperfeito ($X^A X^a$).\n- **Etapa 2:** Para os filhos homens, o pai doa apenas o cromossomo Y; os meninos herdam o cromossomo normal $X^a$ da mãe e serão 100% normais ($X^a Y$)."
    },
    {
        "enunciado": "Qual é a razão biológica fundamental pela qual um homem daltônico ou hemofílico NUNCA transmite o gene da sua anomalia ligada ao cromossomo X para seus filhos do sexo masculino?",
        "correta": "Porque os machos humanos recebem obrigatoriamente o cromossomo Y do pai biológico para a determinação do sexo masculino.",
        "distratores": [
            "Porque os espermatozoides que contêm o cromossomo X são destruídos no testículo paterno.",
            "Porque os hormônios androgênicos masculinos reparam qualquer mutação no cromossomo sexual X.",
            "Porque o cromossomo X paterno sofre permutação com o cromossomo Y tornando-se inativo.",
            "Porque a mãe biológica elimina os espermatozoides portadores de alelos recessivos no útero."
        ],
        "res": "A determinação cromossômica sexual impede a transmissão do X paterno aos filhos homens.\n- **Etapa 1:** A fertilização que origina um concepto do sexo masculino requer a fusão de um espermatozoide portador do cromossomo Y paterno com um óvulo contendo o cromossomo X materno.\n- **Etapa 2:** Como o pai fornece exclusivamente o cromossomo Y para a formação de meninos, seus alelos localizados na porção não homóloga do cromossomo X trafegam unicamente para as filhas mulheres, nunca para os homens."
    }
]

def gerar_markdown():
    letras = ["A", "B", "C", "D", "E"]
    linhas = []

    linhas.append("---")
    linhas.append('série: "Ensino Médio"')
    linhas.append('disciplina: "Biologia"')
    linhas.append('objeto_de_conhecimento: "Determinação Sexual e Herança Ligada aos Cromossomos Sexuais (Sistemas XY, ZW, X0, Haplodiploidia, TSD, Lyonização, Daltonismo, Hemofilia e Herança Holândrica)"')
    linhas.append('ebook_fonte: "em-bio-c44-obj1-genetica-heranca-sexual-cromossomos.md"')
    linhas.append('habilidades: "EM13CNT202, EM13CNT208"')
    linhas.append("total_exercicios: 60")
    linhas.append("distribuicao:")
    linhas.append("  basico: 20")
    linhas.append("  intermediario: 20")
    linhas.append("  dificil: 20")
    linhas.append("---")
    linhas.append("")
    linhas.append("# Lista de Exercícios: Determinação Sexual e Herança Ligada aos Cromossomos Sexuais")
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

        target_letra = letras[i % 5]
        target_idx = i % 5

        alts_lista = [None] * 5
        alts_lista[target_idx] = q["correta"]

        dist_idx = 0
        for pos in range(5):
            if pos != target_idx:
                alts_lista[pos] = q["distratores"][dist_idx]
                dist_idx += 1

        linhas.append(f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: {dif} | objeto: genetica-heranca-sexual-cromossomos -->")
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
    draft_path = os.path.join(caminho_base, "temp_draft_bio_em_c44.md")
    dest_path = os.path.join(
        caminho_base,
        "content", "medio", "volume-unico", "biologia",
        "cap-44-genetica-heranca-sexual-cromossomos", "ebooks",
        "em-bio-c44-obj1-genetica-heranca-sexual-cromossomos-exercicios.md"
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
        print("[SUCESSO] Capítulo 44 HOMOLOGADO com Exit Code 0!")
    else:
        print(f"[FALHA] Validador retornou código {res.returncode}")
        sys.exit(res.returncode)

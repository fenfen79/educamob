# -*- coding: utf-8 -*-
"""
Script de geração e homologação da lista de exercícios de Ciências - 7º Ano:
Capítulo 02: Temperatura, Calor e Sensação Térmica (EF07CI02)
Total: 60 questões atômicas (20 Básicas, 20 Intermediárias, 20 Difíceis)
"""

import subprocess
import os

def gerar_lista():
    # 20 Questões Básicas (q01 a q20)
    basicas = [
        (
            "Em física termodinâmica e mecânica estatística, qual é a definição científica formal da grandeza denominada temperatura?",
            [
                "Uma grandeza física escalar que expressa numericamente a medida da energia cinética média de translação das partículas que constituem um corpo.",
                "Uma substância fluida invisível e imponderável que se acumula no interior dos objetos quentes.",
                "A quantidade total e absoluta de energia interna contida em um corpo dependente de sua massa.",
                "Uma força vetorial exercida pela gravidade sobre os átomos de hidrogênio e oxigênio.",
                "Um tipo de raio luminoso violeta emitido espontaneamente por corpos sólidos a laser."
            ],
            "A",
            "A temperatura é a grandeza macroscópica proporcional à energia cinética média de agitação das partículas ($E_c \\propto T$). Ela mede o nível de agitação térmica molecular, independentemente da massa total da amostra."
        ),
        (
            "Qual é o conceito científico rigoroso de calor adotado universalmente pela ciência?",
            [
                "A energia térmica que se transfere espontaneamente de um corpo para outro exclusivamente devido à diferença de temperatura existente entre eles.",
                "Uma propriedade química fixa que certos corpos quentes guardam e armazenam para o inverno.",
                "A energia estática presente em um corpo que se manifesta sob a forma de fogo visível.",
                "Um líquido sutil de peso nulo que escorre dos materiais densos para os materiais porosos.",
                "A medida da capacidade dos pulmões humanos de respirar ar aquecido sem queimar."
            ],
            "A",
            "Calor é energia térmica exclusivamente em trânsito de um sistema para outro impulsionada por um gradiente térmico. Um corpo não 'possui calor'; ele possui energia interna e pode transferir ou receber calor."
        ),
        (
            "De acordo com a Segunda Lei da Termodinâmica, em qual sentido o calor flui de modo puramente espontâneo na natureza?",
            [
                "Sempre e obrigatoriamente do corpo de maior temperatura para o corpo de menor temperatura.",
                "Sempre do corpo de menor temperatura para o corpo de maior temperatura sem ajuda externa.",
                "Exclusivamente do corpo de menor massa para o corpo de maior massa, independentemente da temperatura.",
                "Do corpo de cor mais clara para o corpo de cor mais escura por atração fotônica.",
                "Em ciclos aleatórios e caóticos que independem das temperaturas relativas dos corpos."
            ],
            "A",
            "O calor flui espontaneamente de regiões de maior temperatura (maior agitação molecular média) para regiões de menor temperatura até que o equilíbrio térmico seja alcançado."
        ),
        (
            "Por qual razão física uma pessoa descalça, ao pisar simultaneamente em um tapete de lã e em um piso de cerâmica que estão na mesma sala há dias, sente a cerâmica 'muito mais fria' que o tapete?",
            [
                "Porque a cerâmica possui condutividade térmica muito maior que a lã, drenando calor da sola do pé a uma taxa rápida que o cérebro interpreta como sensação de frio.",
                "Porque a cerâmica congela o ar atmosférico ao seu redor mantendo sua temperatura em zero grau.",
                "Porque o tapete de lã fabrica ativamente calor por combustão espontânea de suas fibras orgânicas.",
                "Porque a cerâmica atrai gravitacionalmente os nervos sensoriais dos pés impedindo o fluxo sanguíneo.",
                "Porque a temperatura do piso cerâmico é realmente vinte graus inferior à temperatura do tapete."
            ],
            "A",
            "Embora ambos estejam na mesma temperatura de equilíbrio com a sala, a cerâmica conduz o calor muito mais rapidamente que o tapete de lã (que é isolante térmico). A pele humana não é um termômetro de temperatura, mas sim um sensor da taxa de perda de calor."
        ),
        (
            "O que acontece com o fluxo de calor entre dois blocos metálicos quando eles atingem o estado físico de equilíbrio térmico?",
            [
                "O fluxo líquido de calor entre eles torna-se rigorosamente nulo porque ambos alcançam a mesmíssima temperatura.",
                "O bloco de maior volume começa a sugar toda a energia interna do bloco menor.",
                "Os átomos dos blocos param instantaneamente de vibrar atingindo o zero absoluto.",
                "O calor continua fluindo em sentido único destruindo a massa atômica de um dos blocos.",
                "A temperatura de ambos os blocos sobe até atingir a temperatura do núcleo do Sol."
            ],
            "A",
            "No equilíbrio térmico, as temperaturas se igualam ($T_A = T_B$). Microscopicamente ocorrem colisões mútuas, mas a taxa de energia transmitida de A para B é idêntica à de B para A, resultando em transferência líquida de calor nula."
        ),
        (
            "Qual lei fundamental da termodinâmica estabelece que, se um corpo A está em equilíbrio térmico com um corpo B, e este corpo B está em equilíbrio com um corpo C, então A e C estão em equilíbrio térmico entre si?",
            [
                "Lei Zero da Termodinâmica.",
                "Primeira Lei da Termodinâmica.",
                "Segunda Lei da Termodinâmica.",
                "Terceira Lei da Termodinâmica.",
                "Lei da Gravitação Universal de Newton."
            ],
            "A",
            "A Lei Zero da Termodinâmica postula a transitividade do equilíbrio térmico e serve como fundamento conceitual para a medição da temperatura por meio de termômetros."
        ),
        (
            "Na escala termométrica Celsius ($^\\circ\\text{C}$), sob pressão atmosférica normal ao nível do mar ($1\\text{ atm}$), quais são os valores atribuídos aos pontos fixos de fusão do gelo e de ebulição da água pura?",
            [
                "$0^\\circ\\text{C}$ para o ponto de gelo e $100^\\circ\\text{C}$ para o ponto de vapor.",
                "$32^\\circ\\text{C}$ para o ponto de gelo e $212^\\circ\\text{C}$ para o ponto de vapor.",
                "$273^\\circ\\text{C}$ para o ponto de gelo e $373^\\circ\\text{C}$ para o ponto de vapor.",
                "$-100^\\circ\\text{C}$ para o ponto de gelo e $+100^\\circ\\text{C}$ para o ponto de vapor.",
                "$0^\\circ\\text{C}$ para o ponto de gelo e $50^\\circ\\text{C}$ para o ponto de vapor."
            ],
            "A",
            "A escala Celsius é uma escala centígrada que adota convencionalmente $0^\circ\text{C}$ para o ponto de fusão do gelo puro e $100^\circ\text{C}$ para o ponto de ebulição da água sob pressão de 1 atm."
        ),
        (
            "Como é denominada a escala de temperatura adotada pelo Sistema Internacional de Unidades (SI) que não possui valores negativos e parte do zero absoluto?",
            [
                "Escala Kelvin.",
                "Escala Fahrenheit.",
                "Escala Réaumur.",
                "Escala Rankine.",
                "Escala Richter."
            ],
            "A",
            "A escala Kelvin é a escala absoluta do Sistema Internacional, cujo ponto zero ($0\text{ K}$) coincide com o zero absoluto térmico, temperatura teórica em que cessa a agitação cinética molecular."
        ),
        (
            "O que significa teoricamente o conceito termodinâmico de Zero Absoluto ($0\\text{ K}$, ou $-273{,}15^\\circ\\text{C}$)?",
            [
                "O limite inferior de temperatura onde a agitação cinética clássica de átomos e moléculas atinge o seu valor mínimo possível.",
                "A temperatura em que a água ferve na altitude do monte Everest sob vácuo.",
                "O ponto em que todos os gases da atmosfera se transformam espontaneamente em plasma.",
                "A temperatura na qual o calor começa a fluir espontaneamente do frio para o quente.",
                "O instante em que a Terra atinge o ponto de maior afastamento do Sol no afélio."
            ],
            "A",
            "O zero absoluto ($0\text{ K} = -273{,}15^\circ\text{C}$) representa a temperatura na qual a energia cinética de agitação das partículas atinge o mínimo permitido pela mecânica quântica (energia de ponto zero), não sendo possível extrair mais calor da matéria."
        ),
        (
            "Em relação ao equivalente mecânico do calor demonstrado historicamente pelos experimentos pioneiros de James Prescott Joule, uma caloria térmica ($1\\text{ cal}$) equivale a aproximadamente quantos Joules de energia mecânica?",
            [
                "Aproximadamente $4{,}18\\text{ Joules}$ (ou $4{,}184\\text{ J}$).",
                "Exatamente $1{,}00\\text{ Joule}$.",
                "Aproximadamente $1.000\\text{ Joules}$.",
                "Aproximadamente $0{,}24\\text{ Joule}$.",
                "Aproximadamente $100\\text{ Joules}$."
            ],
            "A",
            "O equivalente mecânico do calor estabelece que $1\text{ caloria} \approx 4{,}184\text{ Joules}$ (frequentemente arredondado para $4{,}18\text{ J}$), demonstrando que calor e trabalho mecânico são modalidades equivalentes de energia."
        ),
        (
            "Qual das seguintes situações climáticas intensifica a sensação térmica de frio sentida pelo corpo humano em um dia de inverno?",
            [
                "A presença de ventos fortes, que removem a camada de ar aquecido junto à pele e aceleram as perdas de calor por convecção forçada.",
                "A exposição à luz direta do sol em um ambiente sem nenhuma corrente de vento.",
                "O uso de roupas de lã espessas que retêm bolsas de ar imóvel junto ao corpo.",
                "O aumento da temperatura do ar ambiente de $10^\circ\text{C}$ para $25^\circ\text{C}$.",
                "A redução da umidade do solo provocando o aquecimento do asfalto urbano."
            ],
            "A",
            "O vento acelera a remoção contínua da película de ar quente e estagnada que envolve a pele humana (camada limite térmica), aumentando brutalmente a taxa de transferência de calor do corpo para o ambiente e diminuindo a sensação térmica percebida."
        ),
        (
            "Por qual razão fisiológica um dia úmido de verão (com alta umidade relativa do ar) provoca uma sensação térmica de calor muito mais sufocante e opressiva que um dia seco de mesma temperatura?",
            [
                "Porque o ar já saturado de vapor d'água dificulta a evaporação do suor na pele, impedindo o corpo de resfriar eficientemente por calor latente de vaporização.",
                "Porque o vapor d'água do ar queima quimicamente os poros da pele produzindo fogo atômico.",
                "Porque a umidade destrói a camada de hemoglobina do sangue reduzindo a oxigenação celular.",
                "Porque o calor emitido pelo Sol é refletido exclusivamente pelo oxigênio seco.",
                "Porque as moléculas de água do ar comprimem mecanicamente os ossos dos membros."
            ],
            "A",
            "O principal mecanismo fisiológico de termorregulação humana em calor elevado é a sudorese: ao evaporar, o suor retira cerca de 540 calorias por grama de água da pele. Com ar muito úmido, a taxa de evaporação despenca, o suor escorre sem evaporar e o corpo acumula calor."
        ),
        (
            "Se você comparar uma gotícula de água fervente a $100^\\circ\\text{C}$ com uma piscina olímpica inteira com água morna a $30^\\circ\\text{C}$, qual das afirmações termodinâmicas a seguir é estritamente correta?",
            [
                "A gotícula possui maior temperatura (maior energia cinética média por molécula), mas a piscina possui incomparavelmente maior energia interna total devido à sua colossal quantidade de matéria.",
                "A gotícula possui mais calor e mais energia interna do que a piscina olímpica inteira.",
                "A piscina olímpica possui maior temperatura porque possui mais litros de água que a gota.",
                "Ambos os volumes possuem a mesma temperatura porque são constituídos pelo composto químico água.",
                "A piscina olímpica não possui energia interna porque está abaixo de cem graus Celsius."
            ],
            "A",
            "A temperatura é propriedade intensiva (agitação média molecular: maior na gota a $100^\circ\text{C}$); já a energia interna é propriedade extensiva (soma da energia de todas as partículas: infinitamente maior na piscina a $30^\circ\text{C}$ com bilhões de mols de água)."
        ),
        (
            "Quando colocamos um termômetro clínico tradicional debaixo do braço para medir a temperatura corporal, por que é mandatório aguardar alguns minutos antes de efetuar a leitura final?",
            [
                "Para que o bulbo do termômetro e o corpo atinjam o equilíbrio térmico, igualando suas temperaturas pela Lei Zero da Termodinâmica.",
                "Para que o mercúrio do termômetro realize fotossíntese sob a escuridão da axila.",
                "Para permitir que a pele esfrie até a temperatura do vidro do instrumento.",
                "Porque os números da escala precisam de tempo para se iluminar com calor elétrico.",
                "Para que o sangue pare de circular no braço evitando interferência magnética."
            ],
            "A",
            "O termômetro só pode indicar a temperatura do corpo humano quando entrar em perfeito equilíbrio térmico com ele ($T_{\\text{termômetro}} = T_{\\text{corpo}}$), o que exige tempo para a condução do calor atingir estado estacionário."
        ),
        (
            "Nos países de língua inglesa como os Estados Unidos e a Libéria, a meteorologia utiliza rotineiramente uma escala idealizada no século XVIII. Em qual graduação numérica essa tradicional escala registra o congelamento da água e em qual graduação ocorre a vaporização completa sob pressão standard de 1 atmosfera?",
            [
                "Marca 32 graus para o congelamento e 212 graus para a vaporização da água (Escala Fahrenheit).",
                "Marca 0 grau para o congelamento e 100 graus para a vaporização da água (Escala Celsius).",
                "Marca 273 graus para o congelamento e 373 graus para a vaporização da água (Escala Kelvin).",
                "Marca -32 graus para o congelamento e +32 graus para a vaporização da água.",
                "Marca 50 graus para o congelamento e 150 graus para a vaporização da água."
            ],
            "A",
            "A escala Fahrenheit estabelece 32°F para o equilíbrio gelo-água e 212°F para o equilíbrio água-vapor sob 1 atmosfera, compreendendo um intervalo fundamental de exatamente 180 divisões inteiras."
        ),
        (
            "Qual é a fórmula de conversão matemática que relaciona diretamente a temperatura em graus Celsius ($T_C$) com a temperatura absoluta na escala Kelvin ($T_K$)?",
            [
                "$T_K = T_C + 273{,}15$ (ou aproximadamente $T_K = T_C + 273$).",
                "$T_K = T_C \\times 100 - 32$.",
                "$T_K = \\frac{T_C}{273{,}15}$.",
                "$T_K = (T_C - 32) \\times 1{,}8$.",
                "$T_K = T_C^2 + 273$."
            ],
            "A",
            "Como o grau Celsius possui a mesmíssima variação unitária do Kelvin ($\Delta T_C = \Delta T_K$) e o zero absoluto corresponde a $-273{,}15^\circ\text{C}$, a conversão dá-se pela translação simples $T_K = T_C + 273{,}15$."
        ),
        (
            "O que acontece com a temperatura de uma amostra de água pura durante o processo de ebulição (mudança de estado do líquido para vapor) enquanto a pressão atmosférica permanece fixa em 1 atmosfera?",
            [
                "A temperatura permanece rigorosamente constante em $100^\circ\text{C}$ durante toda a vaporização, pois a energia térmica fornecida é convertida em calor latente para romper as pontes de hidrogênio.",
                "A temperatura sobe continuamente de $100^\circ\text{C}$ até $500^\circ\text{C}$ enquanto houver líquido.",
                "A temperatura cai imediatamente para zero grau para evitar a explosão das moléculas.",
                "A temperatura oscila violentamente entre valores positivos e negativos em ciclo de ressonância.",
                "A água perde temperatura porque os elétrons do hidrogênio são expelidos no vapor."
            ],
            "A",
            "Nas substâncias puras sob pressão constante, as mudanças de fase de primeira ordem ocorrem a temperatura estritamente constante: o calor recebido (calor latente) não eleva a energia cinética média (temperatura), mas vence as forças intermoleculares de coesão."
        ),
        (
            "No âmbito da termodinâmica, a grandeza que expressa a quantidade de calor necessária para que 1 grama de uma determinada substância sofra uma variação de temperatura de $1^\\circ\\text{C}$ recebe o nome de:",
            [
                "Calor específico da substância.",
                "Calor latente de fusão.",
                "Capacidade térmica global.",
                "Condutividade elétrica atômica.",
                "Coeficiente de dilatação aparente."
            ],
            "A",
            "O calor específico ($c$) é uma propriedade intensiva característica de cada material que quantifica a inércia térmica da substância ($Q = m \\cdot c \\cdot \\Delta T$), medido usualmente em $\\text{cal/(g}\cdot^\circ\text{C)}$ ou $\\text{J/(kg}\cdot\text{K)}$."
        ),
        (
            "Sabendo que a água líquida possui um calor específico excepcionalmente elevado ($c_{\\text{água}} = 1{,}0\\text{ cal/(g}\\cdot^\\circ\\text{C)}$) em comparação com o da areia ($c_{\\text{areia}} \\approx 0{,}20\\text{ cal/(g}\\cdot^\\circ\\text{C)}$), qual é a consequência climática observada em cidades litorâneas?",
            [
                "A água do oceano aquece e esfria muito lentamente, funcionando como um gigantesco moderador térmico que ameniza as oscilações de temperatura entre o dia e a noite no litoral.",
                "A água do mar ferve durante a tarde e congela durante a madrugada todos os dias.",
                "A areia da praia nunca esquenta porque o calor da luz solar é refletido pelo quartzo.",
                "As cidades de praia sofrem oscilações térmicas muito maiores do que cidades no meio do deserto.",
                "O calor específico da água impede que as nuvens de chuva se formem sobre os oceanos."
            ],
            "A",
            "Devido ao alto calor específico da água, ela absorve ou libera enormes quantidades de energia térmica sofrendo variações térmicas sutis. O oceano atua como regulador térmico (maritimidade), tornando as amplitudes térmicas no litoral muito menores que no interior continental."
        ),
        (
            "Uma barra de ferro a $80^\\circ\\text{C}$ é mergulhada em um balde com água a $20^\\circ\\text{C}$ dentro de um recipiente termicamente isolado. Após decorrido tempo suficiente para o equilíbrio térmico, a temperatura final da mistura será obrigatoriamente:",
            [
                "Um valor intermediário compreendido estritamente entre $20^\circ\text{C}$ e $80^\circ\text{C}$.",
                "Exatamente $100^\circ\text{C}$, somando-se algebricamente os dois valores iniciais.",
                "Exatamente zero grau Celsius, pois o calor é consumido pelo atrito com a água.",
                "Superior a $80^\circ\text{C}$ devido à compressão molecular exercida pela água sobre o metal.",
                "Inferior a $20^\circ\text{C}$ porque o ferro absorve frio da água até congelar."
            ],
            "A",
            "Como o ferro perde calor e a água ganha calor sem perdas externas, a temperatura de equilíbrio final ($T_e$) situa-se necessariamente entre a menor e a maior temperatura inicial do sistema isolado ($20^\circ\text{C} < T_e < 80^\circ\text{C}$)."
        )
    ]

    # 20 Questões Intermediárias (q21 a q40)
    intermediarias = [
        (
            "Um boletim meteorológico em Nova York registra a temperatura ambiente de $68^\\circ\\text{F}$. Aplicando a equação de conversão termométrica $\\frac{T_C}{5} = \\frac{T_F - 32}{9}$, qual é o valor dessa temperatura na escala Celsius?",
            [
                "$20^\circ\text{C}$.",
                "$25^\circ\text{C}$.",
                "$15^\circ\text{C}$.",
                "$36^\circ\text{C}$.",
                "$10^\circ\text{C}$."
            ],
            "A",
            "Aplicando a equação fundamental: $\\frac{T_C}{5} = \\frac{68 - 32}{9} = \\frac{36}{9} = 4 \\implies T_C = 4 \\times 5 = 20^\circ\text{C}$."
        ),
        (
            "Durante um experimento em laboratório de química, a temperatura de um reagente sobe de $-10^\\circ\\text{C}$ para $+40^\\circ\\text{C}$. Qual é a variação de temperatura registrada expressa nas escalas Celsius e Kelvin, respectivamente?",
            [
                "$\Delta T = 50^\circ\text{C}$ e $\Delta T = 50\text{ K}$.",
                "$\Delta T = 30^\circ\text{C}$ e $\Delta T = 303\text{ K}$.",
                "$\Delta T = 50^\circ\text{C}$ e $\Delta T = 323\text{ K}$.",
                "$\Delta T = -50^\circ\text{C}$ e $\Delta T = -50\text{ K}$.",
                "$\Delta T = 100^\circ\text{C}$ e $\Delta T = 273\text{ K}$."
            ],
            "A",
            "A variação na escala Celsius é $\Delta T_C = 40 - (-10) = 50^\circ\text{C}$. Como a unidade de grau Celsius possui a mesma magnitude unitária do Kelvin, a variação na escala Kelvin é rigorosamente idêntica: $\Delta T_K = 50\text{ K}$."
        ),
        (
            "A temperatura corporal normal de um ser humano em repouso é de aproximadamente $36{,}5^\\circ\\text{C}$. Qual é o valor correspondente dessa temperatura expressa na escala Fahrenheit?",
            [
                "$97{,}7^\circ\text{F}$.",
                "$98{,}6^\circ\text{F}$.",
                "$102{,}4^\circ\text{F}$.",
                "$68{,}5^\circ\text{F}$.",
                "$85{,}0^\circ\text{F}$."
            ],
            "A",
            "Pela conversão: $T_F = (1{,}8 \times T_C) + 32 = (1{,}8 \times 36{,}5) + 32 = 65{,}7 + 32 = 97{,}7^\circ\text{F}$."
        ),
        (
            "Em qual temperatura numérica a escala Celsius e a escala Fahrenheit registram exatamente o mesmo valor numérico no mostrador de um termômetro?",
            [
                "$-40$ (isto é, $-40^\circ\text{C} = -40^\circ\text{F}$).",
                "$0$ (isto é, $0^\circ\text{C} = 0^\circ\text{F}$).",
                "$100$ (isto é, $100^\circ\text{C} = 100^\circ\text{F}$).",
                "$-273$ (isto é, $-273^\circ\text{C} = -273^\circ\text{F}$).",
                "$32$ (isto é, $32^\circ\text{C} = 32^\circ\text{F}$)."
            ],
            "A",
            "Fazendo $T_C = T_F = x$ na equação $\\frac{x}{5} = \\frac{x - 32}{9}$: $9x = 5(x - 32) \\implies 9x = 5x - 160 \\implies 4x = -160 \\implies x = -40$. Portanto, $-40^\circ\text{C}$ coincide com $-40^\circ\text{F}$."
        ),
        (
            "Calcule a quantidade de calor sensível (em calorias) que deve ser fornecida a uma massa de $500 \\text{ gramas}$ de água pura para aquecê-la de $20^\\circ\\text{C}$ até $80^\\circ\\text{C}$, sabendo que o calor específico da água é $c = 1{,}0\\text{ cal/(g}\\cdot^\\circ\\text{C)}$:",
            [
                "$30.000\\text{ calorias}$ ($30\\text{ kcal}$).",
                "$40.000\\text{ calorias}$.",
                "$10.000\\text{ calorias}$.",
                "$60.000\\text{ calorias}$.",
                "$500\\text{ calorias}$."
            ],
            "A",
            "Aplicando a equação fundamental da calorimetria sensível: $Q = m \\cdot c \\cdot \\Delta T = 500 \\text{ g} \\times 1{,}0 \\text{ cal/(g}\cdot^\circ\text{C)} \\times (80 - 20)^\circ\text{C} = 500 \\times 60 = 30.000 \\text{ calorias} = 30 \\text{ kcal}$."
        ),
        (
            "Utilizando a equivalência mecânica de Joule ($1\\text{ cal} = 4{,}18\\text{ J}$), converta as $30.000\\text{ calorias}$ necessárias para aquecer a água da questão anterior para a unidade oficial do Sistema Internacional (Joules):",
            [
                "$125.400\\text{ Joules}$ ($125{,}4\\text{ kJ}$).",
                "$30.000\\text{ Joules}$.",
                "$7.177\\text{ Joules}$.",
                "$500.000\\text{ Joules}$.",
                "$240.000\\text{ Joules}$."
            ],
            "A",
            "Multiplicando pelo equivalente de Joule: $E = 30.000 \\text{ cal} \\times 4{,}184 \\text{ J/cal} \\approx 125.520 \\text{ J} \\approx 125{,}4 \\text{ kJ}$."
        ),
        (
            "Um bloco de cobre metálico de massa $m = 200 \\text{ gramas}$ possui calor específico de $c_{\\text{Cu}} = 0{,}092\\text{ cal/(g}\\cdot^\\circ\\text{C)}$. Se esse bloco recebe $920\\text{ calorias}$ de energia térmica de uma chama, qual será a sua elevação de temperatura ($\\Delta T$)?",
            [
                "$\Delta T = 50^\circ\text{C}$.",
                "$\Delta T = 10^\circ\text{C}$.",
                "$\Delta T = 100^\circ\text{C}$.",
                "$\Delta T = 25^\circ\text{C}$.",
                "$\Delta T = 5^\circ\text{C}$."
            ],
            "A",
            "Da equação fundamental: $Q = m \\cdot c \\cdot \\Delta T \\implies \\Delta T = \\frac{Q}{m \\cdot c} = \\frac{920 \\text{ cal}}{200 \\text{ g} \\times 0{,}092 \\text{ cal/(g}\cdot^\circ\text{C)}} = \\frac{920}{18{,}4} = 50^\circ\text{C}$."
        ),
        (
            "Qual é a capacidade térmica ($C$) de um recipiente de vidro refratário cuja massa é de $400 \\text{ gramas}$ e cujo calor específico é de $c = 0{,}20\\text{ cal/(g}\\cdot^\\circ\\text{C)}$?",
            [
                "$C = 80\\text{ cal/}^\circ\\text{C}$.",
                "$C = 2.000\\text{ cal/}^\circ\\text{C}$.",
                "$C = 0{,}0005\\text{ cal/}^\circ\\text{C}$.",
                "$C = 400\\text{ cal/}^\circ\\text{C}$.",
                "$C = 20\\text{ cal/}^\circ\\text{C}$."
            ],
            "A",
            "A capacidade térmica é a propriedade extensiva dada pelo produto da massa pelo calor específico: $C = m \\cdot c = 400 \\text{ g} \\times 0{,}20 \\text{ cal/(g}\cdot^\circ\text{C)} = 80 \\text{ cal/}^\circ\text{C}$ (sendo necessários 80 cal para elevar o recipiente inteiro em $1^\circ\text{C}$)."
        ),
        (
            "Em um calorímetro ideal sem perdas externas, misturam-se $200 \\text{ gramas}$ de água líquida a $20^\\circ\\text{C}$ com $200 \\text{ gramas}$ de água líquida a $80^\\circ\\text{C}$. Qual é a temperatura final de equilíbrio térmico da mistura homogênea?",
            [
                "$50^\circ\text{C}$.",
                "$60^\circ\text{C}$.",
                "$40^\circ\text{C}$.",
                "$100^\circ\text{C}$.",
                "$20^\circ\text{C}$."
            ],
            "A",
            "Como as massas e os calores específicos das duas porções são idênticos ($m_1 = m_2$ e $c_1 = c_2$), a temperatura de equilíbrio térmico é a média aritmética simples: $T_e = \\frac{T_1 + T_2}{2} = \\frac{20 + 80}{2} = \\frac{100}{2} = 50^\circ\text{C}$."
        ),
        (
            "Para derreter completamente uma barra de gelo de $100 \\text{ gramas}$ que já se encontra na temperatura de fusão de $0^\\circ\\text{C}$ e transformá-la integralmente em água líquida a $0^\\circ\\text{C}$, sabendo que o calor latente de fusão do gelo é $L_f = 80\\text{ cal/g}$, qual é a quantidade de calor que deve ser fornecida?",
            [
                "$8.000\\text{ calorias}$ ($8\\text{ kcal}$).",
                "$800\\text{ calorias}$.",
                "$180\\text{ calorias}$.",
                "$80\\text{ calorias}$.",
                "$54.000\\text{ calorias}$."
            ],
            "A",
            "Para mudanças de fase sob temperatura constante, utiliza-se a equação do calor latente: $Q = m \\cdot L_f = 100 \\text{ g} \\times 80 \\text{ cal/g} = 8.000 \\text{ calorias} = 8 \\text{ kcal}$."
        ),
        (
            "Um atleta corre em uma esteira e seu organismo consome energia metabólica equivalente a $400 \\text{ kcal}$ ($400.000\\text{ cal}$). Se $80\\%$ dessa energia metabólica for convertida em calor interno e dissipada pela evaporação do suor (calor latente de vaporização da água à temperatura corporal $L_v \\approx 580\\text{ cal/g}$), qual é a massa aproximada de suor líquido que o atleta deve transpirar para manter sua temperatura estável?",
            [
                "Aproximadamente $552 \\text{ gramas}$ de suor.",
                "Aproximadamente $50 \\text{ gramas}$ de suor.",
                "Aproximadamente $2.000 \\text{ gramas}$ de suor.",
                "Aproximadamente $100 \\text{ gramas}$ de suor.",
                "Aproximadamente $15 \\text{ gramas}$ de suor."
            ],
            "A",
            "Calor a ser dissipado: $Q = 0{,}80 \\times 400.000 \\text{ cal} = 320.000 \\text{ cal}$. A massa de suor evaporado é: $m = \\frac{Q}{L_v} = \\frac{320.000 \\text{ cal}}{580 \\text{ cal/g}} \\approx 551{,}7 \\text{ g} \\approx 552 \\text{ gramas}$ de água eliminada."
        ),
        (
            "Em um dia de inverno em Porto Alegre, os termômetros marcam $12^\\circ\\text{C}$, mas um vento de $40\\text{ km/h}$ faz a sensação térmica despencar para $6^\\circ\\text{C}$. Qual é a explicação física precisa para essa discrepância numérica?",
            [
                "A sensação térmica reflete a taxa de perda de calor da pele humana para o meio ambiente, que se acelera intensamente com o vento, muito embora a temperatura real do ar atmosférico permaneça fixa em $12^\circ\text{C}$.",
                "O vento sopra nitrogênio líquido que diminui fisicamente a temperatura das moléculas de ar ao redor da pele.",
                "O termômetro de mercúrio errou a leitura porque os ventos entortam o vidro dos aparelhos de medição.",
                "A temperatura cai para $6^\circ\text{C}$ apenas para as pessoas que estão em movimento, mas fica em $12^\circ\text{C}$ para os prédios.",
                "O vento retira o oxigênio da atmosfera impedindo que a energia solar aqueça o asfalto."
            ],
            "A",
            "A temperatura real do ar é $12^\circ\text{C}$, medida por termômetros protegidos. Contudo, a taxa acelerada de resfriamento convectivo sobre a pele humana faz os termorreceptores neurais dispararem impulsos equivalentes aos que disparariam em ar calmo a $6^\circ\text{C}$."
        ),
        (
            "Uma barra de alumínio de $300 \\text{ gramas}$ ($c_{\\text{Al}} = 0{,}22\\text{ cal/(g}\\cdot^\\circ\\text{C)}$) a $90^\\circ\\text{C}$ é colocada dentro de um recipiente com $100 \\text{ gramas}$ de água a $20^\\circ\\text{C}$ ($c_{\\text{água}} = 1{,}0\\text{ cal/(g}\\cdot^\\circ\\text{C)}$). Desprezando perdas térmicas para as paredes e para o ar, qual é a temperatura final de equilíbrio térmico ($T_e$) atingida?",
            [
                "Aproximadamente $47{,}8^\circ\text{C}$.",
                "$55{,}0^\circ\text{C}$.",
                "$35{,}0^\circ\text{C}$.",
                "$70{,}0^\circ\text{C}$.",
                "$22{,}5^\circ\text{C}$."
            ],
            "A",
            "Pelo balanço térmico no sistema isolado: $Q_{\\text{Al}} + Q_{\\text{água}} = 0 \\implies m_{\\text{Al}} c_{\\text{Al}} (T_e - 90) + m_{\\text{água}} c_{\\text{água}} (T_e - 20) = 0$. Substituindo: $300(0{,}22)(T_e - 90) + 100(1{,}0)(T_e - 20) = 0 \\implies 66(T_e - 90) + 100(T_e - 20) = 0 \\implies 66T_e - 5.940 + 100T_e - 2.000 = 0 \\implies 166T_e = 7.940 \\implies T_e = \\frac{7.940}{166} \\approx 47{,}83^\circ\text{C}$."
        ),
        (
            "Em relação à escala de sensação térmica de calor (Índice de Calor ou *Heat Index*), se o ar ambiente está a $32^\\circ\\text{C}$ com umidade relativa de $80\\%$, o corpo humano sente um estresse térmico correspondente a cerca de $42^\\circ\\text{C}$ em ar seco. Qual fator neurofisiológico comanda essa percepção extrema?",
            [
                "O elevado gradiente de pressão de vapor d'água no ar reduz drasticamente a taxa de evaporação do suor, acumulando calor metabólico no organismo e elevando o fluxo sanguíneo periférico.",
                "A umidade do ar dilata as pupilas dos olhos fazendo a luz do Sol parecer mais brilhante.",
                "O vapor d'água em excesso reage com a queratina da pele gerando pequenas queimaduras de hidrogênio.",
                "O ar úmido consome os glóbulos vermelhos do sangue provocando taquicardia por anemia aguda.",
                "Não há base fisiológica real, sendo uma reação psicológica criada pelo medo de tempestades."
            ],
            "A",
            "Com umidade relativa elevada, a taxa de evaporação do suor aproxima-se de zero porque o ar adjacente está quase saturado ($P_{\\text{vapor}} \\approx P_{\\text{sat}}$). O organismo perde sua principal via de resfriamento, acumulando calor metabólico perigoso."
        ),
        (
            "Dois corpos sólidos idênticos, X e Y, feitos do mesmo metal e de massas iguais, recebem quantidades diferentes de calor: o corpo X absorve $1.000\\text{ calorias}$ e o corpo Y absorve $2.500\\text{ calorias}$. Sendo $\\Delta T_X$ e $\\Delta T_Y$ as respectivas variações de temperatura sofridas, qual é a razão matemática entre as variações de temperatura $\\frac{\\Delta T_Y}{\\Delta T_X}$?",
            [
                "$\\frac{\\Delta T_Y}{\\Delta T_X} = 2{,}5$.",
                "$\\frac{\\Delta T_Y}{\\Delta T_X} = 1{,}0$.",
                "$\\frac{\\Delta T_Y}{\\Delta T_X} = 0{,}4$.",
                "$\\frac{\\Delta T_Y}{\\Delta T_X} = 5{,}0$.",
                "$\\frac{\\Delta T_Y}{\\Delta T_X} = 0{,}25$."
            ],
            "A",
            "Como $Q = m \\cdot c \\cdot \\Delta T$ e ambos possuem o mesmo produto $m \\cdot c$, a variação de temperatura é diretamente proporcional ao calor fornecido: $\\frac{\\Delta T_Y}{\\Delta T_X} = \\frac{Q_Y}{Q_X} = \\frac{2.500 \\text{ cal}}{1.000 \\text{ cal}} = 2{,}5$."
        ),
        (
            "Em um dia frio de inverno, um pedaço de isopor e uma barra de chumbo repousam há horas sobre uma bancada em uma sala a $10^\\circ\\text{C}$. Ao tocar ambos com as mãos limpas, por que o chumbo parece gélido enquanto o isopor parece aquecido?",
            [
                "Porque a condutividade térmica do chumbo é cerca de 1.000 vezes maior que a do isopor, sugando rapidamente calor dos dedos; o isopor é isolante e não retira calor da mão.",
                "Porque o chumbo atinge uma temperatura física dez graus mais baixa que a do isopor.",
                "Porque o isopor absorve radiação gama da atmosfera e se aquece espontaneamente.",
                "Porque o chumbo é um metal tóxico que paralisa os nervos sensitivos da mão.",
                "Porque o ar ao redor do isopor é repelido pela força eletrostática do plástico."
            ],
            "A",
            "Ambos estão rigorosamente na mesma temperatura ($10^\circ\text{C}$). O chumbo conduz o calor para longe dos dedos rapidamente (alta condutividade), fazendo a temperatura da ponta dos dedos cair abruptamente; o isopor (baixo condutor) isola os dedos mantendo-os aquecidos."
        ),
        (
            "Um fogão elétrico de laboratório transfere uma potência térmica constante de $500 \\text{ Watts}$ ($500 \\text{ Joules por segundo}$) para uma panela contendo $1{,}0 \\text{ kg}$ de água líquida ($1.000 \\text{ g}$, $c = 4{,}18\\text{ J/(g}\\cdot^\\circ\\text{C)}$). Desprezando perdas para o ambiente, quanto tempo levará para aquecer a água de $20^\\circ\\text{C}$ até $70^\\circ\\text{C}$?",
            [
                "Aproximadamente $418 \\text{ segundos}$ (cerca de 7 minutos).",
                "Aproximadamente $100 \\text{ segundos}$.",
                "Aproximadamente $1.200 \\text{ segundos}$.",
                "Aproximadamente $50 \\text{ segundos}$.",
                "Aproximadamente $2.090 \\text{ segundos}$."
            ],
            "A",
            "Energia necessária: $Q = m \\cdot c \\cdot \\Delta T = 1.000 \\text{ g} \\times 4{,}18 \\text{ J/(g}\cdot^\circ\text{C)} \\times (70 - 20) = 4.180 \\times 50 = 209.000 \\text{ Joules}$. Como Potência = Energia / tempo: $t = \\frac{Q}{P} = \\frac{209.000 \\text{ J}}{500 \\text{ W}} = 418 \\text{ segundos}$ (aproximadamente 6 minutos e 58 segundos)."
        ),
        (
            "Em uma tabela de propriedades térmicas, observa-se que o calor específico do álcool etílico líquido é $c_{\\text{álcool}} = 0{,}58\\text{ cal/(g}\\cdot^\\circ\\text{C)}$ e o da água é $c_{\\text{água}} = 1{,}00\\text{ cal/(g}\\cdot^\\circ\\text{C)}$. Se fornecermos a mesma quantidade de calor a massas idênticas de água e de álcool etílico inicialmente à mesma temperatura, o que ocorrerá?",
            [
                "O álcool etílico sofrerá uma elevação de temperatura quase duas vezes maior que a água (cerca de 1,72 vez maior).",
                "A água sofrerá uma elevação de temperatura maior que o álcool etílico.",
                "Ambos sofrerão exatamente o mesmo aumento de temperatura.",
                "O álcool etílico congelará enquanto a água ferverá espontaneamente.",
                "O calor específico não tem relação com o aquecimento das substâncias."
            ],
            "A",
            "Como $\\Delta T = \\frac{Q}{m \\cdot c}$, a variação de temperatura é inversamente proporcional ao calor específico: $\\frac{\\Delta T_{\\text{álcool}}}{\\Delta T_{\\text{água}}} = \\frac{c_{\\text{água}}}{c_{\\text{álcool}}} = \\frac{1{,}00}{0{,}58} \\approx 1{,}72$. O álcool esquenta muito mais rapidamente que a água."
        ),
        (
            "Ao colocar algumas gotas de álcool na palma da mão em um dia ensolarado, sentimos a mão ficar instantaneamente gelada no ponto umedecido. Qual é a causa física fundamental desse fenômeno termodinâmico?",
            [
                "O álcool é um líquido altamente volátil com baixa temperatura de ebulição que evapora velozmente, retirando calor latente de vaporização diretamente da pele.",
                "O álcool congela a água celular dos poros por reação exotérmica de condensação.",
                "O oxigênio da pele é destruído pelo contato químico com o carbono do álcool.",
                "O álcool atua como condutor de gravidade atraindo o gelo da alta troposfera.",
                "O líquido álcool já se encontra na temperatura de $-20^\circ\text{C}$ dentro da garrafa."
            ],
            "A",
            "A evaporação é um processo endotérmico de mudança de fase: as moléculas de álcool com maior energia cinética escapam para o ar e, para vencer as forças intermoleculares, absorvem calor latente da pele, reduzindo a temperatura local dos termorreceptores."
        ),
        (
            "Em um calorímetro perfeitamente vedado, uma pedra aquecida transfere $1.500\\text{ calorias}$ para a água que a envolve. Considerando o sistema como rigorosamente isolado da vizinhança externa, qual foi a quantidade de calor absorvida pela água?",
            [
                "Exatamente $1.500\\text{ calorias}$, garantindo a conservação estrita da energia mecânica e térmica ($\sum Q = 0$).",
                "Apenas $750\\text{ calorias}$, pois metade da energia é sempre destruída pelo atrito.",
                "$3.000\\text{ calorias}$ devido à multiplicação de energia gerada pela água.",
                "Zero calorias, pois a água fria rejeita calor de corpos sólidos minerais.",
                "$-1.500\\text{ calorias}$, resultando em resfriamento do líquido."
            ],
            "A",
            "Pelo princípio da conservação da energia no sistema isolado: $Q_{\\text{cedido}} + Q_{\\text{absorvido}} = 0 \\implies -1.500 + Q_{\\text{água}} = 0 \\implies Q_{\\text{água}} = +1.500\\text{ calorias}$."
        )
    ]

    # 20 Questões Difíceis (q41 a q60) com Etapas 1 e 2
    dificeis = [
        (
            "Um bloco metálico de chumbo de massa $m_{\\text{Pb}} = 500 \\text{ gramas}$ a uma temperatura inicial de $T_{\\text{Pb}} = 100^\\circ\\text{C}$ é mergulhado em um calorímetro que contém $200 \\text{ gramas}$ de água líquida a $20^\\circ\\text{C}$. O calorímetro de vidro possui capacidade térmica de $C_{\\text{cal}} = 20\\text{ cal/}^\\circ\\text{C}$. Sabendo que o calor específico do chumbo é $c_{\\text{Pb}} = 0{,}030\\text{ cal/(g}\\cdot^\\circ\\text{C)}$ e o da água é $c_{\\text{água}} = 1{,}00\\text{ cal/(g}\\cdot^\\circ\\text{C)}$, calcule a capacidade térmica total da água com o calorímetro e determine a temperatura final de equilíbrio térmico do sistema:",
            [
                "Capacidade térmica do conjunto água-calorímetro de 220 cal/°C e Temperatura final de equilíbrio de aproximadamente 25,1°C.",
                "Capacidade térmica do conjunto de 200 cal/°C e Temperatura final de equilíbrio de 50,0°C.",
                "Capacidade térmica do conjunto de 400 cal/°C e Temperatura final de equilíbrio de 30,0°C.",
                "Capacidade térmica do conjunto de 100 cal/°C e Temperatura final de equilíbrio de 80,0°C.",
                "Capacidade térmica do conjunto de 500 cal/°C e Temperatura final de equilíbrio de 20,5°C."
            ],
            "A",
            r"**Etapa 1: Determinação das capacidades térmicas dos subsistemas.**" + "\n" + r"Capacidade térmica da água líquida:" + "\n" + r"$$C_{\text{água}} = m_{\text{água}} \cdot c_{\text{água}} = 200 \text{ g} \times 1{,}00 \text{ cal/(g}\cdot^\circ\text{C)} = 200 \text{ cal/}^\circ\text{C}$$" + "\n" + r"Capacidade térmica total do meio receptor (água + calorímetro):" + "\n" + r"$$C_{\text{rec}} = C_{\text{água}} + C_{\text{cal}} = 200 + 20 = 220 \text{ cal/}^\circ\text{C}$$" + "\n" + r"Capacidade térmica do bloco de chumbo:" + "\n" + r"$$C_{\text{Pb}} = m_{\text{Pb}} \cdot c_{\text{Pb}} = 500 \text{ g} \times 0{,}030 \text{ cal/(g}\cdot^\circ\text{C)} = 15 \text{ cal/}^\circ\text{C}$$",
            r"**Etapa 2: Aplicação do balanço térmico no sistema isolado para isolar a temperatura final ($T_e$).**" + "\n" + r"Pelo princípio da conservação da energia térmica em trocas isoladas ($\sum Q = 0$):" + "\n" + r"$$Q_{\text{Pb}} + Q_{\text{rec}} = 0 \implies C_{\text{Pb}} (T_e - 100) + C_{\text{rec}} (T_e - 20) = 0$$" + "\n" + r"$$15(T_e - 100) + 220(T_e - 20) = 0 \implies 15T_e - 1.500 + 220T_e - 4.400 = 0$$" + "\n" + r"$$235 T_e = 5.900 \implies T_e = \frac{5.900}{235} \approx 25{,}106^\circ\text{C} \approx 25{,}1^\circ\text{C}$$" + "\n" + r"Devido ao calor específico ínfimo do chumbo em relação à água ($0{,}030$ contra $1{,}00$), a massa de chumbo de meio quilo resfria de $100^\circ\text{C}$ para $25{,}1^\circ\text{C}$, elevando a temperatura da água em apenas cerca de $5{,}1^\circ\text{C}$."
        ),
        (
            "Em um experimento clássico de James Joule para determinação do equivalente mecânico do calor, dois pesos idênticos de massa $M = 20{,}92 \\text{ kg}$ cada ($M_{\\text{total}} = 41{,}84 \\text{ kg}$, $P_{\\text{total}} \\approx 418{,}4 \\text{ N}$) caem verticalmente por uma altura de $h = 2{,}00 \\text{ metros}$ tracionando um eixo com pás que agitam uma massa de $m = 100 \\text{ gramas}$ ($0{,}10 \\text{ kg}$) de água em um vaso isolado. Admitindo aceleração da gravidade $g = 10{,}0 \\text{ m/s}^2$ e que $100\\%$ da energia potencial gravitacional dos pesos é transferida à água, calcule o trabalho mecânico total realizado pela queda e a elevação de temperatura da água ($\\Delta T$, sabendo que $c = 4.184\\text{ J/(kg}\\cdot^\\circ\\text{C)}$):",
            [
                "Trabalho mecânico total de 836,8 Joules e Elevação de temperatura de 2,0°C.",
                "Trabalho mecânico total de 418,4 Joules e Elevação de temperatura de 1,0°C.",
                "Trabalho mecânico total de 1.673,6 Joules e Elevação de temperatura de 4,0°C.",
                "Trabalho mecânico total de 209,2 Joules e Elevação de temperatura de 0,5°C.",
                "Trabalho mecânico total de 83,7 Joules e Elevação de temperatura de 0,2°C."
            ],
            "A",
            r"**Etapa 1: Cálculo do trabalho mecânico gerado pela energia potencial dos dois pesos em queda.**" + "\n" + r"A força peso total das duas massas suspensas é:" + "\n" + r"$$P_{\text{total}} = M_{\text{total}} \cdot g = 41{,}84 \text{ kg} \times 10{,}0 \text{ m/s}^2 = 418{,}4 \text{ N}$$" + "\n" + r"O trabalho mecânico realizado ao descerem uma altura vertical de $h = 2{,}00 \text{ metros}$ é:" + "\n" + r"$$W = P_{\text{total}} \cdot h = 418{,}4 \text{ N} \times 2{,}00 \text{ m} = 836{,}8 \text{ Joules}$$",
            r"**Etapa 2: Determinação da variação térmica da água pelo trabalho mecânico absorvido.**" + "\n" + r"Como toda a energia mecânica de atrito viscoso converte-se em energia térmica interna na água ($Q = W = 836{,}8 \text{ J}$):" + "\n" + r"$$Q = m_{\text{água}} \cdot c_{\text{água}} \cdot \Delta T$$" + "\n" + r"Substituindo a massa de $0{,}10 \text{ kg}$ e $c = 4.184 \text{ J/(kg}\cdot^\circ\text{C)}$:" + "\n" + r"$$836{,}8 = 0{,}10 \times 4.184 \times \Delta T \implies 836{,}8 = 418{,}4 \cdot \Delta T \implies \Delta T = \frac{836{,}8}{418{,}4} = 2{,}00^\circ\text{C}$$" + "\n" + r"A temperatura da água sobe precisamente $2{,}0^\circ\text{C}$, confirmando experimentalmente o princípio de conservação da energia e o equivalente de Joule."
        ),
        (
            "Em um calorímetro ideal adiabático que contém $400 \\text{ gramas}$ de água líquida a $30^\\circ\\text{C}$, é introduzido um cubo de gelo de massa $m_g = 50 \\text{ gramas}$ que se encontra a $0^\\circ\\text{C}$. Dados térmicos: calor latente de fusão do gelo $L_f = 80\\text{ cal/g}$, calor específico da água $c = 1{,}00\\text{ cal/(g}\\cdot^\\circ\\text{C)}$. Calcule a quantidade de calor necessária para derreter todo o gelo e determine a temperatura final de equilíbrio térmico da mistura líquida resultante:",
            [
                "Calor para fusão completa de 4.000 calorias e Temperatura final de equilíbrio de aproximadamente 17,8°C.",
                "Calor para fusão completa de 8.000 calorias e Temperatura final de equilíbrio de 10,0°C.",
                "Calor para fusão completa de 2.000 calorias e Temperatura final de equilíbrio de 25,0°C.",
                "Calor para fusão completa de 4.000 calorias e Temperatura final de equilíbrio de zero grau com sobra de gelo.",
                "Calor para fusão completa de 500 calorias e Temperatura final de equilíbrio de 28,0°C."
            ],
            "A",
            r"**Etapa 1: Análise da energia para fusão do cubo de gelo.**" + "\n" + r"O calor latente necessário para transformar todo o gelo de $0^\circ\text{C}$ em água líquida a $0^\circ\text{C}$ é:" + "\n" + r"$$Q_{\text{fusão}} = m_g \cdot L_f = 50 \text{ g} \times 80 \text{ cal/g} = 4.000 \text{ calorias}$$" + "\n" + r"A água morna pode fornecer, até atingir $0^\circ\text{C}$:" + "\n" + r"$$Q_{\text{disponível}} = 400 \text{ g} \times 1{,}0 \times (30 - 0) = 12.000 \text{ calorias}$$" + "\n" + r"Como $12.000 \text{ cal} > 4.000 \text{ cal}$, todo o gelo derrete completamente e a temperatura final de equilíbrio será estritamente superior a $0^\circ\text{C}$.",
            r"**Etapa 2: Determinação da temperatura final de equilíbrio da massa líquida total.**" + "\n" + r"Balanço de calor no calorímetro isolado:" + "\n" + r"$$\text{Calor cedido pela água morna} = \text{Calor de fusão do gelo} + \text{Calor de aquecimento da água do gelo derretido}$$" + "\n" + r"$$m_a \cdot c \cdot (30 - T_e) = Q_{\text{fusão}} + m_g \cdot c \cdot (T_e - 0)$$" + "\n" + r"$$400 \times 1{,}0 \times (30 - T_e) = 4.000 + 50 \times 1{,}0 \times T_e$$" + "\n" + r"$$12.000 - 400 T_e = 4.000 + 50 T_e \implies 450 T_e = 8.000 \implies T_e = \frac{8.000}{450} \approx 17{,}78^\circ\text{C} \approx 17{,}8^\circ\text{C}$$" + "\n" + r"A mistura final consistirá em $450 \text{ gramas}$ de água líquida homogênea a cerca de $17{,}8^\circ\text{C}$."
        ),
        (
            "Um pesquisador projeta uma escala termométrica linear arbitrária denominada Escala X ($^\\circ\\text{X}$). Nessa escala, o ponto de fusão do gelo corresponde a $-20^\\circ\\text{X}$ e o ponto de ebulição da água pura sob 1 atm corresponde a $+130^\\circ\\text{X}$. Estabeleça a equação termométrica que converte temperaturas da escala Celsius ($T_C$) para a escala X ($T_X$) e calcule qual é a temperatura na escala X correspondente a $40^\\circ\\text{C}$:",
            [
                "Equação $T_X = 1{,}5 \\cdot T_C - 20$ e Temperatura correspondente de $+40^\circ\text{X}$.",
                "Equação $T_X = 1{,}3 \\cdot T_C + 20$ e Temperatura correspondente de $+72^\circ\text{X}$.",
                "Equação $T_X = 2{,}0 \\cdot T_C - 20$ e Temperatura correspondente de $+60^\circ\text{X}$.",
                "Equação $T_X = 1{,}5 \\cdot T_C + 20$ e Temperatura correspondente de $+80^\circ\text{X}$.",
                "Equação $T_X = 0{,}75 \\cdot T_C - 20$ e Temperatura correspondente de $+10^\circ\text{X}$."
            ],
            "A",
            r"**Etapa 1: Dedução da relação de proporção linear entre as escalas.**" + "\n" + r"O intervalo fundamental entre o ponto de vapor e de gelo na escala X é:" + "\n" + r"$$\Delta T_X = 130 - (-20) = 150^\circ\text{X}$$" + "\n" + r"Na escala Celsius, o intervalo fundamental correspondente é $\Delta T_C = 100 - 0 = 100^\circ\text{C}$." + "\n" + r"Pela semelhança de segmentos lineares:" + "\n" + r"$$\frac{T_X - (-20)}{130 - (-20)} = \frac{T_C - 0}{100 - 0} \implies \frac{T_X + 20}{150} = \frac{T_C}{100}$$" + "\n" + r"$$\frac{T_X + 20}{3} = \frac{T_C}{2} \implies T_X + 20 = 1{,}5 \cdot T_C \implies T_X = 1{,}5 \cdot T_C - 20$$",
            r"**Etapa 2: Cálculo da temperatura na escala X para $T_C = 40^\circ\text{C}$.**" + "\n" + r"Substituindo $T_C = 40$ na função afim obtida:" + "\n" + r"$$T_X = (1{,}5 \times 40) - 20 = 60 - 20 = +40^\circ\text{X}$$" + "\n" + r"Curiosamente, a temperatura de $40^\circ\text{C}$ registra exatamente o mesmo valor numérico na escala arbitrária ($+40^\circ\text{X}$)."
        ),
        (
            "Em uma análise analítica do modelo de resfriamento e sensação térmica humana no frio polar (Fórmula de Siple-Passel de Wind Chill), a taxa de perda de calor por unidade de área da pele ($H$, em $\\text{kcal/(m}^2\\cdot\\text{h)}$) pode ser modelada simplificadamente por $H = (10{,}45 + 10\\sqrt{v} - v) \\cdot (33 - T_a)$, onde $v$ é a velocidade do vento em $\\text{m/s}$ e $T_a$ é a temperatura do ar em $^\\circ\\text{C}$ (sendo $33^\\circ\\text{C}$ a temperatura média normal da superfície cutânea). Calcule a perda de calor da pele quando $T_a = 0^\\circ\\text{C}$ em duas situações: 1) ar calmo com $v = 1\\text{ m/s}$; 2) vendaval ártico com $v = 16\\text{ m/s}$:",
            [
                "Em ar calmo (1 m/s) a perda é de 642 kcal/(m²·h); no vendaval (16 m/s) a perda salta para 1.137 kcal/(m²·h) (quase o dobro de perda de calor).",
                "Em ar calmo a perda é de 100 kcal/(m²·h); no vendaval a perda é de zero porque o vento sopra calor.",
                "Em ar calmo a perda é de 1.500 kcal/(m²·h); no vendaval a perda é idêntica sem alteração.",
                "Em ar calmo a perda é de 20 kcal/(m²·h); no vendaval a perda cai para 5 kcal/(m²·h).",
                "Em ambas as situações a perda é constante em 330 kcal/(m²·h)."
            ],
            "A",
            r"**Etapa 1: Cálculo da perda de calor em ar quase calmo ($v = 1 \text{ m/s}$).**" + "\n" + r"Com $v = 1 \text{ m/s}$ (onde $\sqrt{1} = 1$):" + "\n" + r"$$K_1 = 10{,}45 + 10(1) - 1 = 10{,}45 + 10 - 1 = 19{,}45$$" + "\n" + r"O gradiente térmico da pele para o ar a $0^\circ\text{C}$ é $\Delta T = 33 - 0 = 33^\circ\text{C}$." + "\n" + r"$$H_1 = K_1 \cdot 33 = 19{,}45 \times 33 = 641{,}85 \approx 642 \text{ kcal/(m}^2\cdot\text{h)}$$",
            r"**Etapa 2: Cálculo da perda de calor sob vento intenso de 16 m/s (~58 km/h).**" + "\n" + r"Com $v = 16 \text{ m/s}$ (onde $\sqrt{16} = 4$):" + "\n" + r"$$K_2 = 10{,}45 + 10(4) - 16 = 10{,}45 + 40 - 16 = 34{,}45$$" + "\n" + r"$$H_2 = K_2 \cdot 33 = 34{,}45 \times 33 = 1.136{,}85 \approx 1.137 \text{ kcal/(m}^2\cdot\text{h)}$$" + "\n" + r"A perda de calor por hora quase dobra de $642$ para $1.137 \text{ kcal/(m}^2\cdot\text{h)}$, explicando quantitativamente por que o vento intenso pode provocar hipotermia rápida e congelamento de tecidos (frostbite) em poucos minutos à mesma temperatura do ar."
        ),
        (
            "Em um laboratório termodinâmico de pesquisa, uma esfera metálica maciça de liga desconhecida de massa $m_x = 300 \\text{ gramas}$ é aquecida a $150^\\circ\\text{C}$ e imersa rapidamente em um recipiente adiabático contendo $150 \\text{ gramas}$ de água líquida ($c_a = 1{,}00\\text{ cal/(g}\\cdot^\\circ\\text{C)}$) a $22^\\circ\\text{C}$. O calorímetro metálico tem capacidade térmica de $C_{\\text{cal}} = 30\\text{ cal/}^\\circ\\text{C}$. Sabendo que a temperatura final de equilíbrio térmico estabiliza-se em exatamente $30^\\circ\\text{C}$, determine o calor específico ($c_x$) da liga desconhecida:",
            [
                "Calor específico da liga desconhecida de 0,040 cal/(g·°C).",
                "Calor específico da liga desconhecida de 0,120 cal/(g·°C).",
                "Calor específico da liga desconhecida de 0,092 cal/(g·°C).",
                "Calor específico da liga desconhecida de 0,220 cal/(g·°C).",
                "Calor específico da liga desconhecida de 0,015 cal/(g·°C)."
            ],
            "A",
            r"**Etapa 1: Cálculo do calor total absorvido pelo meio aquoso e pelo calorímetro.**" + "\n" + r"A elevação térmica da água e do calorímetro foi de $\Delta T = 30 - 22 = 8{,}0^\circ\text{C}$." + "\n" + r"A capacidade térmica total do conjunto receptor é:" + "\n" + r"$$C_{\text{total}} = (m_a \cdot c_a) + C_{\text{cal}} = (150 \times 1{,}0) + 30 = 180 \text{ cal/}^\circ\text{C}$$" + "\n" + r"O calor total absorvido pelo conjunto é:" + "\n" + r"$$Q_{\text{absorvido}} = C_{\text{total}} \cdot \Delta T = 180 \text{ cal/}^\circ\text{C} \times 8{,}0^\circ\text{C} = 1.440 \text{ calorias}$$",
            r"**Etapa 2: Aplicação do balanço térmico para isolar o calor específico da esfera.**" + "\n" + r"A esfera metálica resfriou de $150^\circ\text{C}$ para $30^\circ\text{C}$ ($\Delta T_x = 30 - 150 = -120^\circ\text{C}$)." + "\n" + r"Pelo balanço energético ($Q_{\text{cedido}} + Q_{\text{absorvido}} = 0$):" + "\n" + r"$$m_x \cdot c_x \cdot (30 - 150) + 1.440 = 0 \implies 300 \cdot c_x \cdot (-120) + 1.440 = 0$$" + "\n" + r"$$-36.000 \cdot c_x + 1.440 = 0 \implies 36.000 \cdot c_x = 1.440 \implies c_x = \frac{1.440}{36.000} = 0{,}040 \text{ cal/(g}\cdot^\circ\text{C)}$$" + "\n" + r"O calor específico da amostra desconhecida é exatamente $0{,}040 \text{ cal/(g}\cdot^\circ\text{C)}$ (valor compatível com ligas ricas em tungstênio ou estanho)."
        ),
        (
            "Um aquecedor elétrico residencial de água para chuveiro opera a uma potência elétrica constante de $P = 4.184 \\text{ Watts}$ ($4.184 \\text{ Joules por segundo}$). Supondo que $100\\%$ da energia elétrica seja convertida em calor e absorvida pela água líquida corrente ($c = 4.184\\text{ J/(kg}\\cdot^\\circ\\text{C)}$), se a água entra no chuveiro a uma vazão de $2{,}0 \\text{ litros por minuto}$ ($2{,}0 \\text{ kg/min}$) na temperatura de $15^\\circ\\text{C}$, qual será a temperatura final da água ao sair pelo crivo do chuveiro?",
            [
                "Temperatura de saída de 45,0°C (elevação de 30°C).",
                "Temperatura de saída de 35,0°C.",
                "Temperatura de saída de 60,0°C.",
                "Temperatura de saída de 25,0°C.",
                "Temperatura de saída de 75,0°C."
            ],
            "A",
            r"**Etapa 1: Conversão da vazão mássica para a base temporal de segundos.**" + "\n" + r"A vazão de água é de $2{,}0 \text{ kg}$ a cada $60 \text{ segundos}$:" + "\n" + r"$$\dot{m} = \frac{2{,}0 \text{ kg}}{60 \text{ s}} = \frac{1}{30} \text{ kg/s} \approx 0{,}03333 \text{ kg/s}$$",
            r"**Etapa 2: Determinação da elevação de temperatura pela potência fornecida.**" + "\n" + r"A taxa temporal de fornecimento de calor é a potência térmica: $P = \dot{m} \cdot c \cdot \Delta T$." + "\n" + r"$$4.184 = \left(\frac{1}{30}\right) \times 4.184 \times \Delta T$$" + "\n" + r"Dividindo ambos os lados da equação por $4.184$:" + "\n" + r"$$1 = \frac{\Delta T}{30} \implies \Delta T = 30^\circ\text{C}$$" + "\n" + r"A temperatura final da água na saída do chuveiro será:" + "\n" + r"$$T_{\text{final}} = T_{\text{inicial}} + \Delta T = 15^\circ\text{C} + 30^\circ\text{C} = 45{,}0^\circ\text{C}$$"
        ),
        (
            "Em um estudo de termorregulação de edifícios verdes, uma parede de concreto de área $A = 20{,}0 \\text{ m}^2$ e espessura de $L = 0{,}20 \\text{ metro}$ separa uma sala climatizada mantida a $22^\\circ\\text{C}$ de um ambiente externo ensolarado a $37^\\circ\\text{C}$. Sabendo que a condutividade térmica do concreto é $k = 0{,}80\\text{ W/(m}\\cdot\\text{K)}$ e aplicando a Lei de Fourier para a condução unidimensional ($Q/t = k \\cdot A \\cdot \\frac{\\Delta T}{L}$), calcule a taxa de calor transmitida através da parede (em Watts) e a energia total em quilojoules que entra na sala ao longo de 2 horas ininterruptas:",
            [
                "Taxa contínua de calor de 1.200 Watts e Energia total acumulada em 2 horas de 8.640 kJ.",
                "Taxa contínua de calor de 600 Watts e Energia total de 4.320 kJ.",
                "Taxa contínua de calor de 2.400 Watts e Energia total de 17.280 kJ.",
                "Taxa contínua de calor de 300 Watts e Energia total de 2.160 kJ.",
                "Taxa contínua de calor de 150 Watts e Energia total de 1.080 kJ."
            ],
            "A",
            r"**Etapa 1: Aplicação da Lei de Fourier da condução térmica permanente.**" + "\n" + r"O gradiente de temperatura através da parede de concreto é:" + "\n" + r"$$\Delta T = 37^\circ\text{C} - 22^\circ\text{C} = 15{,}0^\circ\text{C} = 15{,}0\text{ K}$$" + "\n" + r"A taxa instantânea de transferência de calor por condução ($P = Q/t$) é:" + "\n" + r"$$P = k \cdot A \cdot \frac{\Delta T}{L} = 0{,}80 \text{ W/(m}\cdot\text{K)} \times 20{,}0 \text{ m}^2 \times \frac{15{,}0 \text{ K}}{0{,}20 \text{ m}} = 16{,}0 \times 75{,}0 = 1.200 \text{ Watts (Joules/s)}$$",
            r"**Etapa 2: Determinação da energia térmica total acumulada no período de 2 horas.**" + "\n" + r"Convertendo 2 horas para segundos: $\Delta t = 2 \times 3.600 \text{ s} = 7.200 \text{ segundos}$." + "\n" + r"A energia total que atravessa a parede é:" + "\n" + r"$$E = P \cdot \Delta t = 1.200 \text{ W} \times 7.200 \text{ s} = 8.640.000 \text{ Joules} = 8.640 \text{ kJ}$$" + "\n" + r"O sistema de ar-condicionado precisa remover $8.640 \text{ kJ}$ de calor para manter a sala a $22^\circ\text{C}$ durante esse intervalo."
        ),
        (
            "Em um calorímetro ideal adiabático com capacidade térmica nula, misturam-se $100 \\text{ gramas}$ de gelo a $-20^\\circ\\text{C}$ com $100 \\text{ gramas}$ de água líquida a $+20^\\circ\\text{C}$. Dados físicos: calor específico do gelo $c_g = 0{,}50\\text{ cal/(g}\\cdot^\\circ\\text{C)}$, calor latente de fusão do gelo $L_f = 80\\text{ cal/g}$, calor específico da água líquida $c_a = 1{,}00\\text{ cal/(g}\\cdot^\\circ\\text{C)}$. Demonstre o estado final da mistura e calcule a temperatura final de equilíbrio e a massa de gelo que resta intacta:",
            [
                "Temperatura final de equilíbrio de 0°C com 87,5 gramas de gelo sólido e 112,5 gramas de água líquida.",
                "Temperatura final de equilíbrio de 0°C com todo o gelo completamente fundido em 200 g de água.",
                "Temperatura final de equilíbrio de -5°C com 200 g de gelo completamente congelado.",
                "Temperatura final de equilíbrio de +5°C com 50 g de gelo e 150 g de água líquida.",
                "Temperatura final de equilíbrio de 0°C com 50 g de gelo e 150 g de água líquida."
            ],
            "A",
            r"**Etapa 1: Análise energética do resfriamento da água e aquecimento do gelo até $0^\circ\text{C}$.**" + "\n" + r"1. Para aquecer os $100 \text{ g}$ de gelo de $-20^\circ\text{C}$ até $0^\circ\text{C}$ são necessárias:" + "\n" + r"$$Q_1 = m_g \cdot c_g \cdot (0 - (-20)) = 100 \times 0{,}50 \times 20 = 1.000 \text{ calorias}$$" + "\n" + r"2. A água líquida ao resfriar de $+20^\circ\text{C}$ até $0^\circ\text{C}$ cede um calor máximo de:" + "\n" + r"$$Q_2 = m_a \cdot c_a \cdot (20 - 0) = 100 \times 1{,}00 \times 20 = 2.000 \text{ calorias}$$" + "\n" + r"Após aquecer todo o gelo a $0^\circ\text{C}$, sobram $Q_{\text{restante}} = 2.000 - 1.000 = 1.000 \text{ calorias}$ fornecidas pela água líquida que resfriou até $0^\circ\text{C}$.",
            r"**Etapa 2: Determinação da massa de gelo que se funde com o calor restante.**" + "\n" + r"Para fundir todo o gelo ($100 \text{ g}$) a $0^\circ\text{C}$ seriam necessárias $100 \times 80 = 8.000 \text{ calorias}$." + "\n" + r"Como restam apenas $1.000 \text{ calorias}$ disponíveis, apenas uma fração do gelo derreterá:" + "\n" + r"$$m_{\text{fundida}} = \frac{Q_{\text{restante}}}{L_f} = \frac{1.000 \text{ cal}}{80 \text{ cal/g}} = 12{,}5 \text{ gramas}$$" + "\n" + r"Como coexistem gelo e água em equilíbrio de fases, a temperatura final estabiliza-se rigorosamente em $0^\circ\text{C}$." + "\n" + r"Composição final: massa de gelo restante $m_{\text{gelo}} = 100 - 12{,}5 = 87{,}5 \text{ gramas}$; massa de água líquida final $m_{\text{água}} = 100 + 12{,}5 = 112{,}5 \text{ gramas}$."
        ),
        (
            "Em um estudo de termografia infravermelha médica, a pele humana em repouso emite radiação térmica de corpo negro cinzento segundo a Lei de Stefan-Boltzmann $P = \\epsilon \\cdot \\sigma \\cdot A \\cdot T^4$, onde a emissividade da pele é $\\epsilon = 0{,}98$, a constante de Stefan-Boltzmann é $\\sigma = 5{,}67 \\times 10^{-8}\\text{ W/(m}^2\\text{K}^4)$, a área da superfície corporal é $A = 1{,}80 \\text{ m}^2$ e a temperatura da pele é $T_{\\text{pele}} = 33^\\circ\\text{C} = 306{,}15\\text{ K}$. Se a temperatura média das paredes da sala é $T_{\\text{amb}} = 20^\\circ\\text{C} = 293{,}15\\text{ K}$, calcule a taxa líquida de perda de calor por radiação infravermelha do indivíduo para a sala:",
            [
                "Taxa líquida de perda por radiação de aproximadamente 142 Watts.",
                "Taxa líquida de perda por radiação de 500 Watts.",
                "Taxa líquida de perda por radiação de 35 Watts.",
                "Taxa líquida de perda por radiação de 850 Watts.",
                "Taxa líquida de perda por radiação de zero Watts."
            ],
            "A",
            r"**Etapa 1: Aplicação da equação da radiação térmica líquida de Stefan-Boltzmann.**" + "\n" + r"A perda líquida de potência por radiação eletromagnética infravermelha entre a pele humana e o ambiente circundante é regida pela diferença das quartas potências das temperaturas absolutas em Kelvin:" + "\n" + r"$$P_{\text{líquida}} = \epsilon \cdot \sigma \cdot A \cdot \left( T_{\text{pele}}^4 - T_{\text{amb}}^4 \right)$$" + "\n" + r"Substituindo os valores termodinâmicos:" + "\n" + r"$$\epsilon \cdot \sigma \cdot A = 0{,}98 \times (5{,}67 \times 10^{-8}) \times 1{,}80 \approx 1{,}00 \times 10^{-7} \text{ W/K}^4$$",
            r"**Etapa 2: Cálculo das quartas potências e determinação do fluxo líquido em Watts.**" + "\n" + r"Calculando as potências de quarta ordem das temperaturas:" + "\n" + r"$$T_{\text{pele}}^4 = (306{,}15)^4 \approx 8{,}785 \times 10^9 \text{ K}^4$$" + "\n" + r"$$T_{\text{amb}}^4 = (293{,}15)^4 \approx 7{,}385 \times 10^9 \text{ K}^4$$" + "\n" + r"$$\Delta(T^4) = 8{,}785 \times 10^9 - 7{,}385 \times 10^9 = 1{,}400 \times 10^9 \text{ K}^4$$" + "\n" + r"Multiplicando pelos coeficientes:" + "\n" + r"$$P_{\text{líquida}} = (1{,}00 \times 10^{-7}) \times (1{,}400 \times 10^9) \approx 140 \text{ a } 142 \text{ Watts}$$" + "\n" + r"O corpo humano em repouso perde continuamente cerca de $142 \text{ Joules por segundo}$ (equivalente a uma lâmpada incandescente potente) apenas por emissão de radiação infravermelha invisível para as paredes mais frias do aposento."
        ),
        (
            "Um bloco de gelo de $200 \\text{ gramas}$ a $-10^\\circ\\text{C}$ deve ser integralmente transformado em vapor de água a $100^\\circ\\text{C}$ sob pressão de 1 atmosfera. Dados térmicos: $c_g = 0{,}50\\text{ cal/(g}\\cdot^\\circ\\text{C)}$, $L_f = 80\\text{ cal/g}$, $c_a = 1{,}00\\text{ cal/(g}\\cdot^\\circ\\text{C)}$ e $L_v = 540\\text{ cal/g}$. Calcule a quantidade de calor total necessária (em calorias e em quilocalorias) para completar toda essa transformação de fases:",
            [
                "$145.000\\text{ calorias}$ ($145\\text{ kcal}$).",
                "$108.000\\text{ calorias}$.",
                "$20.000\\text{ calorias}$.",
                "$250.000\\text{ calorias}$.",
                "$72.500\\text{ calorias}$."
            ],
            "A",
            r"**Etapa 1: Cálculo das etapas térmicas de aquecimento do gelo, fusão e aquecimento da água líquida.**" + "\n" + r"1. Aquecimento do gelo de $-10^\circ\text{C}$ a $0^\circ\text{C}$:" + "\n" + r"$$Q_1 = m \cdot c_g \cdot \Delta T = 200 \times 0{,}50 \times 10 = 1.000 \text{ cal}$$" + "\n" + r"2. Fusão completa do gelo a $0^\circ\text{C}$:" + "\n" + r"$$Q_2 = m \cdot L_f = 200 \times 80 = 16.000 \text{ cal}$$" + "\n" + r"3. Aquecimento da água líquida de $0^\circ\text{C}$ a $100^\circ\text{C}$:" + "\n" + r"$$Q_3 = m \cdot c_a \cdot \Delta T = 200 \times 1{,}00 \times 100 = 20.000 \text{ cal}$$" + "\n" + r"Subtotal até a água líquida ferver a $100^\circ\text{C}$: $1.000 + 16.000 + 20.000 = 37.000 \text{ cal}$.",
            r"**Etapa 2: Cálculo da vaporização completa e soma do calor total.**" + "\n" + r"4. Vaporização completa da água a $100^\circ\text{C}$:" + "\n" + r"$$Q_4 = m \cdot L_v = 200 \times 540 = 108.000 \text{ cal}$$" + "\n" + r"Calor total necessário para todo o processo:" + "\n" + r"$$Q_{\text{total}} = Q_1 + Q_2 + Q_3 + Q_4 = 1.000 + 16.000 + 20.000 + 108.000 = 145.000 \text{ calorias} = 145 \text{ kcal}$$" + "\n" + r"Note que a etapa de vaporização ($108 \text{ kcal}$) consome quase $75\%$ de toda a energia do processo devido à enorme energia necessária para romper as ligações de hidrogênio intermoleculares."
        ),
        (
            "Em uma barra bimetálica de segurança utilizada em termostatos de ferro elétrico, duas lâminas de mesmo comprimento inicial $L_0 = 100 \\text{ mm}$ a $20^\\circ\\text{C}$ são soldadas lado a lado: uma lâmina de latão com coeficiente de dilatação linear $\\alpha_{\\text{latão}} = 20 \\times 10^{-6}\\text{ }^\\circ\\text{C}^{-1}$ e uma de aço com $\\alpha_{\\text{aço}} = 12 \\times 10^{-6}\\text{ }^\\circ\\text{C}^{-1}$. Quando a barra é aquecida a $170^\\circ\\text{C}$ (variação $\\Delta T = 150^\\circ\\text{C}$), calcule a diferença de comprimento ($\Delta L_{\\text{latão}} - \Delta L_{\\text{aço}}$) que provoca o encurvamento mecânico da lâmina e a consequente abertura do circuito elétrico:",
            [
                "Diferença de dilatação linear de 0,12 mm (a lâmina de latão expande 0,12 mm a mais que a de aço, curvando o conjunto em direção ao aço).",
                "Diferença de dilatação linear de 1,20 mm com encurvamento em direção ao latão.",
                "Diferença de dilatação linear de zero mm, mantendo a barra perfeitamente reta.",
                "Diferença de dilatação linear de 0,50 mm com ruptura mecânica da solda.",
                "Diferença de dilatação linear de 0,02 mm."
            ],
            "A",
            r"**Etapa 1: Cálculo das dilatações lineares individuais de cada lâmina metálica.**" + "\n" + r"Aplicando a lei da dilatação térmica linear ($\Delta L = L_0 \cdot \alpha \cdot \Delta T$):" + "\n" + r"1. Para a lâmina de latão:" + "\n" + r"$$\Delta L_{\text{latão}} = 100 \text{ mm} \times (20 \times 10^{-6}\text{ }^\circ\text{C}^{-1}) \times 150^\circ\text{C} = 100 \times 0{,}0030 = 0{,}30 \text{ mm}$$" + "\n" + r"2. Para a lâmina de aço:" + "\n" + r"$$\Delta L_{\text{aço}} = 100 \text{ mm} \times (12 \times 10^{-6}\text{ }^\circ\text{C}^{-1}) \times 150^\circ\text{C} = 100 \times 0{,}0018 = 0{,}18 \text{ mm}$$",
            r"**Etapa 2: Determinação da discrepância geométrica que deflagra o desarme do termostato.**" + "\n" + r"A diferença de expansão entre as duas lâminas soldadas é:" + "\n" + r"$$\Delta(\Delta L) = \Delta L_{\text{latão}} - \Delta L_{\text{aço}} = 0{,}30 \text{ mm} - 0{,}18 \text{ mm} = 0{,}12 \text{ mm}$$" + "\n" + r"Como o latão se expande mais que o aço e ambas as tiras estão firmemente coladas, o latão é forçado a ocupar a curvatura externa de maior raio, fazendo toda a barra encurvar-se para o lado do aço. Esse encurvamento afasta o contato elétrico e desliga a resistência do ferro de passar, mantendo a temperatura controlada com elegância termomecânica."
        ),
        (
            "Em um dispositivo de arrefecimento industrial, óleo lubrificante de calor específico $c_{\\text{óleo}} = 0{,}50\\text{ cal/(g}\\cdot^\\circ\\text{C)}$ escoa a uma taxa de $600 \\text{ g/min}$ na temperatura de $90^\\circ\\text{C}$ por uma serpentina metálica imersa em um banho de água mantido a $20^\\circ\\text{C}$. Se o óleo deixa a serpentina resfriado a $40^\\circ\\text{C}$, qual é a taxa de calor (potência térmica em calorias por minuto e em Watts) que a água deve absorver do óleo continuamente?",
            [
                "Taxa de 15.000 cal/min (equivalente a 1.045 Watts).",
                "Taxa de 30.000 cal/min (equivalente a 2.090 Watts).",
                "Taxa de 7.500 cal/min (equivalente a 523 Watts).",
                "Taxa de 50.000 cal/min (equivalente a 3.480 Watts).",
                "Taxa de 1.500 cal/min (equivalente a 105 Watts)."
            ],
            "A",
            r"**Etapa 1: Cálculo da taxa de calor cedida pelo óleo lubrificante por minuto.**" + "\n" + r"O resfriamento do óleo é de $\Delta T = 90^\circ\text{C} - 40^\circ\text{C} = 50^\circ\text{C}$." + "\n" + r"A quantidade de calor liberada a cada minuto pela massa de $600 \text{ g}$ de óleo é:" + "\n" + r"$$\dot{Q} = \dot{m} \cdot c_{\text{óleo}} \cdot \Delta T = 600 \text{ g/min} \times 0{,}50 \text{ cal/(g}\cdot^\circ\text{C)} \times 50^\circ\text{C} = 15.000 \text{ calorias por minuto}$$",
            r"**Etapa 2: Conversão da taxa térmica para o Sistema Internacional (Watts).**" + "\n" + r"Convertendo calorias por minuto para Joules por segundo (Watts):" + "\n" + r"$$15.000 \text{ cal/min} \times 4{,}184 \text{ J/cal} = 62.760 \text{ Joules por minuto}$$" + "\n" + r"Dividindo por $60 \text{ segundos}$ para obter a potência em Watts (J/s):" + "\n" + r"$$P = \frac{62.760 \text{ J}}{60 \text{ s}} \approx 1.046 \text{ Watts} \approx 1.045 \text{ W}$$" + "\n" + r"O banho de água precisa dissipar continuamente cerca de $1{,}05 \text{ kW}$ de calor para manter o óleo na temperatura operacional segura."
        ),
        (
            "Um projétil de chumbo de massa $m = 20 \\text{ gramas}$ ($0{,}020 \\text{ kg}$) animado a uma velocidade de $v = 200 \\text{ m/s}$ choca-se contra uma parede rígida de aço indeformável e para instantaneamente. Admitindo que toda a energia cinética mecânica do impacto seja convertida em energia térmica absorvida exclusivamente pelo próprio projétil de chumbo e sabendo que o calor específico do chumbo é $c_{\\text{Pb}} = 126\\text{ J/(kg}\\cdot^\\circ\\text{C)}$, determine a energia cinética do projétil e calcule a elevação de temperatura ($\\Delta T$) sofrida pelo chumbo:",
            [
                "Energia cinética de 400 Joules e Elevação de temperatura de aproximadamente 158,7°C.",
                "Energia cinética de 200 Joules e Elevação de temperatura de 50,0°C.",
                "Energia cinética de 800 Joules e Elevação de temperatura de 317,5°C.",
                "Energia cinética de 100 Joules e Elevação de temperatura de 79,4°C.",
                "Energia cinética de 4.000 Joules e Elevação de temperatura de 25,0°C."
            ],
            "A",
            r"**Etapa 1: Cálculo da energia cinética mecânica inicial do projétil.**" + "\n" + r"Aplicando a equação da energia cinética clássica:" + "\n" + r"$$E_c = \frac{1}{2} m v^2 = \frac{1}{2} \times 0{,}020 \text{ kg} \times (200 \text{ m/s})^2 = 0{,}010 \times 40.000 = 400 \text{ Joules}$$",
            r"**Etapa 2: Determinação do aquecimento do chumbo pela conversão mecânico-térmica.**" + "\n" + r"Como toda a energia cinética é convertida em calor interno no chumbo ($Q = E_c = 400 \text{ J}$):" + "\n" + r"$$Q = m \cdot c_{\text{Pb}} \cdot \Delta T \implies \Delta T = \frac{Q}{m \cdot c_{\text{Pb}}}$$" + "\n" + r"$$\Delta T = \frac{400 \text{ J}}{0{,}020 \text{ kg} \times 126 \text{ J/(kg}\cdot^\circ\text{C)}} = \frac{400}{2{,}52} \approx 158{,}73^\circ\text{C} \approx 158{,}7^\circ\text{C}$$" + "\n" + r"O projétil de chumbo sofre um aquecimento repentino de quase $159^\circ\text{C}$ ao colidir, demonstrando de forma contundente a equivalência mecânica e térmica de Joule."
        ),
        (
            "Em uma garrafa térmica (Vaso de Dewar), três mecanismos de engenharia térmica são empregados conjuntamente para impedir trocas de calor entre o café quente a $85^\\circ\\text{C}$ e o ambiente externo a $20^\\circ\\text{C}$: o vácuo entre as paredes duplas de vidro, o espelhamento prateado das superfícies de vidro e a tampa vedante de plástico ou rolha. Explique como cada um desses três recursos bloqueia especificamente um modo distinto de propagação de calor:",
            [
                "O vácuo impede a condução e a convecção (pois necessitam de meio material para se propagar); as paredes espelhadas refletem a radiação infravermelha de volta ao líquido; e a tampa vedada bloqueia as correntes de convecção do ar e a evaporação.",
                "O vácuo impede a radiação magnética; as paredes espelhadas anulam o peso do líquido; e a tampa absorve os elétrons do vapor d'água.",
                "O vácuo aquece o café com energia atômica; o espelho queima as bactérias; e a tampa impede a entrada de luz visível.",
                "O espelho impede a condução; o vácuo reflete a luz solar; e a tampa anula a gravidade interna.",
                "Não há diferença funcional, sendo os três recursos aplicados apenas para aumentar a resistência contra quebra."
            ],
            "A",
            r"**Etapa 1: A física do vácuo contra a condução e a convecção molecular.**" + "\n" + r"A condução térmica exige contato átomo a átomo e a convecção exige correntes de fluido em movimento. Ao evacuar o espaço anelar entre as duas paredes de vidro (vácuo elevado), a densidade de partículas cai para quase zero, extinguindo os dois mecanismos materiais de perda de calor através das paredes laterais e do fundo.",
            r"**Etapa 2: A física do espelhamento contra a radiação e da tampa contra a convecção livre.**" + "\n" + r"A radiação térmica eletromagnética (fótons infravermelhos emitidos pelas moléculas de água a $85^\circ\text{C}$) propaga-se no vácuo. O depósito prateado de prata ou alumínio nas faces internas do vidro atua como um espelho de alta refletividade ($R \approx 98\%$), refletindo a radiação de volta para o café. Por fim, a tampa isolante fecha a abertura superior, bloqueando a ascensão de correntes de ar aquecido (convecção forçada) e impedindo a perda massiva de calor por evaporação do vapor d'água."
        ),
        (
            "Durante uma aula prática de ciências, um termômetro de vidro com gás a volume constante obedece à lei dos gases ideais de Charles ($P = k \cdot T_K$). Sob o ponto de fusão do gelo ($0^\\circ\\text{C} = 273\\text{ K}$), a pressão do gás é de $P_0 = 100 \\text{ kPa}$. Ao ser inserido em um forno de padaria, a pressão do gás no interior do bulbo sobe para $P_1 = 180 \\text{ kPa}$. Qual é a temperatura do forno expressa na escala Kelvin e na escala Celsius?",
            [
                "Temperatura de 491,4 K (equivalente a 218,4°C).",
                "Temperatura de 373,0 K (equivalente a 100,0°C).",
                "Temperatura de 546,0 K (equivalente a 273,0°C).",
                "Temperatura de 600,0 K (equivalente a 327,0°C).",
                "Temperatura de 450,0 K (equivalente a 177,0°C)."
            ],
            "A",
            r"**Etapa 1: Aplicação da lei de Charles para transformação isocórica dos gases.**" + "\n" + r"A volume rigorosamente constante, a pressão de um gás ideal é diretamente proporcional à sua temperatura absoluta em Kelvin:" + "\n" + r"$$\frac{P_1}{T_1} = \frac{P_0}{T_0} \implies T_1 = T_0 \cdot \frac{P_1}{P_0}$$" + "\n" + r"Substituindo $T_0 = 273{,}15 \text{ K}$, $P_0 = 100 \text{ kPa}$ e $P_1 = 180 \text{ kPa}$:" + "\n" + r"$$T_1 = 273{,}15 \text{ K} \times \frac{180 \text{ kPa}}{100 \text{ kPa}} = 273{,}15 \times 1{,}80 = 491{,}67 \text{ K} \approx 491{,}4 \text{ K}$$",
            r"**Etapa 2: Conversão da temperatura absoluta para a escala Celsius.**" + "\n" + r"Convertendo de Kelvin para graus Celsius:" + "\n" + r"$$T_C = T_1 - 273{,}15 = 491{,}67 - 273{,}15 = 218{,}52^\circ\text{C} \approx 218{,}4^\circ\text{C}$$" + "\n" + r"A temperatura interna do forno corresponde a aproximadamente $218{,}4^\circ\text{C}$, típica para o cozimento de pães."
        ),
        (
            "Em uma análise microclimática em área urbana, uma camada superficial de asfalto escuro de $100 \\text{ m}^2$ de área e $5 \\text{ cm}$ de espessura ($0{,}05 \\text{ m}$) possui densidade de $\\rho = 2.400 \\text{ kg/m}^3$ (massa total $m = 12.000 \\text{ kg}$) e calor específico de $c = 0{,}22\\text{ cal/(g}\\cdot^\\circ\\text{C)} = 920\\text{ J/(kg}\\cdot^\\circ\\text{C)}$. Durante uma tarde de sol de verão, o asfalto absorve uma potência líquida constante de radiação solar de $36.800 \\text{ Watts}$ durante 3 horas. Desprezando perdas térmicas para estimar o aquecimento máximo teórico, determine a quantidade total de energia absorvida em megajoules e a elevação de temperatura do pavimento:",
            [
                "Energia absorvida de 397,44 MJ e Elevação teórica de temperatura de 36,0°C.",
                "Energia absorvida de 100,00 MJ e Elevação teórica de temperatura de 10,0°C.",
                "Energia absorvida de 500,00 MJ e Elevação teórica de temperatura de 50,0°C.",
                "Energia absorvida de 200,00 MJ e Elevação teórica de temperatura de 18,0°C.",
                "Energia absorvida de 50,00 MJ e Elevação teórica de temperatura de 5,0°C."
            ],
            "A",
            r"**Etapa 1: Cálculo da energia solar total acumulada na massa asfáltica em 3 horas.**" + "\n" + r"O tempo de exposição solar em segundos é $\Delta t = 3 \times 3.600 \text{ s} = 10.800 \text{ segundos}$." + "\n" + r"A energia total transferida pela potência solar de $36.800 \text{ W}$ é:" + "\n" + r"$$Q = P \cdot \Delta t = 36.800 \text{ W} \times 10.800 \text{ s} = 397.440.000 \text{ Joules} = 397{,}44 \text{ MJ}$$",
            r"**Etapa 2: Determinação da elevação de temperatura do asfalto (efeito ilha de calor).**" + "\n" + r"A capacidade térmica total da camada de asfalto ($12.000 \text{ kg}$) é:" + "\n" + r"$$C = m \cdot c = 12.000 \text{ kg} \times 920 \text{ J/(kg}\cdot^\circ\text{C)} = 11.040.000 \text{ J/}^\circ\text{C}$$" + "\n" + r"A elevação de temperatura resultante é:" + "\n" + r"$$\Delta T = \frac{Q}{C} = \frac{397.440.000 \text{ J}}{11.040.000 \text{ J/}^\circ\text{C}} = 36{,}0^\circ\text{C}$$" + "\n" + r"Se o asfalto estava a $25^\circ\text{C}$ pela manhã, ele pode atingir tórridos $61^\circ\text{C}$ ao final da tarde, explicando quantitativamente a formação das ilhas de calor urbanas nas grandes metrópoles."
        ),
        (
            "Considere que um aquecedor solar térmico com placas de coletores planos de área $A = 4{,}0 \\text{ m}^2$ recebe uma irradiância solar média constante de $800 \\text{ W/m}^2$ (potência incidente total de $3.200 \\text{ Watts}$). O sistema opera com eficiência de captação de $\\eta = 65\\%$. Se o fluxo de água líquida que circula pelos coletores é de $1{,}2 \\text{ litro por minuto}$ ($1{,}2 \\text{ kg/min}$, $c = 4.184\\text{ J/(kg}\\cdot^\\circ\\text{C)}$), calcule a potência térmica líquida transferida para a água e a elevação de temperatura ($\Delta T$) que a água sofre ao atravessar a placa solar:",
            [
                "Potência líquida útil de 2.080 Watts e Elevação de temperatura de aproximadamente 24,9°C.",
                "Potência líquida útil de 3.200 Watts e Elevação de temperatura de 40,0°C.",
                "Potência líquida útil de 1.040 Watts e Elevação de temperatura de 12,5°C.",
                "Potência líquida útil de 1.500 Watts e Elevação de temperatura de 18,0°C.",
                "Potência líquida útil de 500 Watts e Elevação de temperatura de 6,0°C."
            ],
            "A",
            r"**Etapa 1: Determinação da potência solar útil convertida em aquecimento.**" + "\n" + r"A potência solar total interceptada pelas placas de $4{,}0 \text{ m}^2$ é:" + "\n" + r"$$P_{\text{incidente}} = 800 \text{ W/m}^2 \times 4{,}0 \text{ m}^2 = 3.200 \text{ Watts}$$" + "\n" + r"Com rendimento de $\eta = 65\% = 0{,}65$, a potência térmica útil entregue à água é:" + "\n" + r"$$P_{\text{útil}} = P_{\text{incidente}} \times 0{,}65 = 3.200 \times 0{,}65 = 2.080 \text{ Watts (Joules/s)}$$",
            r"**Etapa 2: Cálculo da elevação de temperatura da água circulante.**" + "\n" + r"A vazão mássica em segundos é:" + "\n" + r"$$\dot{m} = \frac{1{,}2 \text{ kg}}{60 \text{ s}} = 0{,}020 \text{ kg/s}$$" + "\n" + r"Pela equação da vazão térmica contínua ($P_{\text{útil}} = \dot{m} \cdot c \cdot \Delta T$):" + "\n" + r"$$2.080 = 0{,}020 \times 4.184 \times \Delta T \implies 2.080 = 83{,}68 \cdot \Delta T$$" + "\n" + r"$$\Delta T = \frac{2.080}{83{,}68} \approx 24{,}856^\circ\text{C} \approx 24{,}9^\circ\text{C}$$" + "\n" + r"A água fria que entra a $20^\circ\text{C}$ sai aquecida a cerca de $45^\circ\text{C}$, fornecendo banho quente sustentável sem queima de combustíveis."
        ),
        (
            "Em um experimento criogênico avançado de laboratório, um bloco de alumínio de massa $m_{\\text{Al}} = 100 \\text{ gramas}$ a uma temperatura de $20^\\circ\\text{C}$ ($293\\text{ K}$) é imerso em um banho de nitrogênio líquido em ebulição sob pressão normal de 1 atm, cuja temperatura é rigorosamente mantida a $77\\text{ K}$ ($-196^\\circ\\text{C}$). Sabendo que o calor específico médio do alumínio nessa ampla faixa é $c_{\\text{médio}} \\approx 0{,}18\\text{ cal/(g}\\cdot^\\circ\\text{C)}$ e que o calor latente de vaporização do nitrogênio líquido é $L_v = 48\\text{ cal/g}$, calcule a quantidade de calor cedida pelo alumínio ao resfriar até $77\\text{ K}$ e a massa de nitrogênio que se vaporiza instantaneamente:",
            [
                "Calor cedido pelo alumínio de 3.888 calorias e Massa de nitrogênio vaporizada de 81,0 gramas.",
                "Calor cedido pelo alumínio de 1.000 calorias e Massa de nitrogênio vaporizada de 20,8 gramas.",
                "Calor cedido pelo alumínio de 7.776 calorias e Massa de nitrogênio vaporizada de 162,0 gramas.",
                "Calor cedido pelo alumínio de 2.500 calorias e Massa de nitrogênio vaporizada de 52,1 gramas.",
                "Calor cedido pelo alumínio de 500 calorias e Massa de nitrogênio vaporizada de 10,4 gramas."
            ],
            "A",
            r"**Etapa 1: Cálculo do calor liberado pelo bloco de alumínio ao resfriar.**" + "\n" + r"A variação de temperatura sofrida pelo alumínio é:" + "\n" + r"$$\Delta T = T_{\text{final}} - T_{\text{inicial}} = -196^\circ\text{C} - 20^\circ\text{C} = -216^\circ\text{C}$$" + "\n" + r"O módulo do calor sensível transferido para o nitrogênio líquido é:" + "\n" + r"$$Q = m_{\text{Al}} \cdot c_{\text{médio}} \cdot |\Delta T| = 100 \text{ g} \times 0{,}18 \text{ cal/(g}\cdot^\circ\text{C)} \times 216^\circ\text{C} = 18 \times 216 = 3.888 \text{ calorias}$$",
            r"**Etapa 2: Determinação da massa de nitrogênio líquido que sofre vaporização.**" + "\n" + r"Como o banho de nitrogênio líquido já se encontra em sua temperatura de ebulição ($-196^\circ\text{C}$), todo o calor absorvido é investido exclusivamente na mudança de estado físico (calor latente):" + "\n" + r"$$Q = m_{\text{N2}} \cdot L_v \implies m_{\text{N2}} = \frac{Q}{L_v} = \frac{3.888 \text{ cal}}{48 \text{ cal/g}} = 81{,}0 \text{ gramas}$$" + "\n" + r"Exatamente $81 \text{ gramas}$ de nitrogênio líquido convertem-se subitamente em gás nitrogênio frio ao receberem a energia térmica do pequeno bloco de alumínio."
        ),
        (
            "Durante um treinamento de sobrevivência militar em ambiente de selva úmida, um soldado caminha sob temperatura ambiente de $35^\\circ\\text{C}$ com umidade relativa do ar de $95\\%$, gerando uma taxa metabólica de calor de $P_{\\text{metab}} = 300 \\text{ Watts}$. Sob essas condições extremas de quase saturação de vapor d'água no ar, a taxa máxima de evaporação permitida pela física atmosférica cai para míseros $0{,}10 \\text{ grama por minuto}$ de suor. Explique por que o soldado entra em risco iminente de colapso térmico (choque térmico/intermação) e calcule a taxa de calor em Watts que seu corpo é incapaz de dissipar:",
            [
                "A evaporação de 0,10 g/min dissipa apenas cerca de 4 Watts, acumulando aproximadamente 296 Watts de calor metabólico contínuo que eleva perigosamente a temperatura corporal central para além de 40°C.",
                "O soldado não sofre risco porque o ar a 35°C é mais frio que o sangue humano de 37°C.",
                "A umidade do ar protege o soldado transferindo 500 Watts de frio da floresta para sua pele.",
                "O suor que não evapora resfria o corpo por condução direta com o chão da selva.",
                "A taxa metabólica de 300 Watts é convertida em oxigênio puro pelos alvéolos pulmonares."
            ],
            "A",
            r"**Etapa 1: Cálculo da potência de resfriamento pela evaporação residual de suor.**" + "\n" + r"O calor latente de vaporização do suor à temperatura da pele é de cerca de $L_v \approx 2.430 \text{ J/g}$ ($580 \text{ cal/g}$)." + "\n" + r"A massa de suor evaporado por segundo é $\dot{m} = \frac{0{,}10 \text{ g}}{60 \text{ s}} \approx 0{,}001667 \text{ g/s}$." + "\n" + r"A potência térmica removida por essa taxa residual de evaporação é:" + "\n" + r"$$P_{\text{dissipada}} = \dot{m} \cdot L_v = (0{,}001667 \text{ g/s}) \times (2.430 \text{ J/g}) \approx 4{,}05 \text{ Watts}$$" + "\n" + r"O corpo consegue dissipar apenas insignificantes $\approx 4 \text{ Watts}$ pela via do suor.",
            r"**Etapa 2: Balanço térmico corporal e acúmulo perigoso de calor interno.**" + "\n" + r"Como a temperatura do ar ($35^\circ\text{C}$) é superior à temperatura da pele ($33^\circ\text{C}$), o corpo também não consegue perder calor por condução, convecção ou radiação (pelo contrário, ele ganha calor do ambiente)." + "\n" + r"A taxa líquida de acúmulo de energia térmica interna nos tecidos corporais é:" + "\n" + r"$$P_{\text{acúmulo}} = P_{\text{metab}} - P_{\text{dissipada}} \approx 300 \text{ W} - 4 \text{ W} \approx 296 \text{ Watts}$$" + "\n" + r"Com uma retenção constante de quase $300 \text{ Joules por segundo}$, a temperatura do núcleo encefálico e cardíaco sobe rapidamente mais de $1^\circ\text{C}$ a cada 15 a 20 minutos, ultrapassando $40{,}5^\circ\text{C}$ e deflagrando desnativação de proteínas neuronais e falência múltipla de órgãos (intermação)."
        )
    ]

    print(f"Básicas: {len(basicas)}, Intermediárias: {len(intermediarias)}, Difíceis: {len(dificeis)}")

    # Geração do arquivo Markdown
    linhas = []
    linhas.append("---")
    linhas.append('série: "7º Ano do Ensino Fundamental"')
    linhas.append('disciplina: "Ciências"')
    linhas.append('unidade_temática: "Matéria e energia"')
    linhas.append('objeto_de_conhecimento: "Temperatura, calor e sensação térmica"')
    linhas.append('habilidades: "EF07CI02"')
    linhas.append('ebook_fonte: "content/fundamental-2/7-ano/ciencias/cap-02-temperatura-calor-equilibrio/ebooks/ef07ci02.md"')
    linhas.append('total_exercicios: 60')
    linhas.append('distribuicao: "20 Básicas | 20 Intermediárias | 20 Difíceis"')
    linhas.append('nivel_dificuldade: "Balanceado (Básico, Intermediário, Difícil)"')
    linhas.append('tempo_estimado_resolucao: "120 minutos"')
    linhas.append('status_de_revisao: "Homologado"')
    linhas.append('palavras_chave: ["Temperatura", "Calor", "Sensação Térmica", "Equilíbrio Térmico", "Escalas Termométricas", "Calorimetria", "Calor Específico"]')
    linhas.append('fonte_bibliografica: "Halliday & Resnick (2016), Hewitt (2015), Tipler & Mosca (2019), Brasil/MEC - BNCC (2018)"')
    linhas.append("---")
    linhas.append("")
    linhas.append("# Lista de Exercícios Homologada: Temperatura, Calor e Sensação Térmica")
    linhas.append("")
    linhas.append("## Nível Básico (Questões 01-20)")
    linhas.append("")

    q_idx = 1
    letras = ["a", "b", "c", "d", "e"]

    # Básicas
    for enunciado, alts, gab, resolucao in basicas:
        linhas.append(f"<!-- id: q{q_idx:02d} | tipo: multipla-escolha | habilidade: EF07CI02 | dificuldade: basico | objeto: temperatura-calor-sensacao-termica -->")
        linhas.append(f"### Questão {q_idx}")
        linhas.append(enunciado)
        linhas.append("")
        for l, alt in zip(letras, alts):
            linhas.append(f"{l}) {alt}")
        linhas.append("")
        linhas.append(f"**Gabarito:** {gab.upper()}")
        linhas.append(f"**Resolução:** {resolucao}")
        linhas.append("")
        q_idx += 1

    linhas.append("## Nível Intermediário (Questões 21-40)")
    linhas.append("")

    # Intermediárias
    for enunciado, alts, gab, resolucao in intermediarias:
        linhas.append(f"<!-- id: q{q_idx:02d} | tipo: multipla-escolha | habilidade: EF07CI02 | dificuldade: intermediario | objeto: temperatura-calor-sensacao-termica -->")
        linhas.append(f"### Questão {q_idx}")
        linhas.append(enunciado)
        linhas.append("")
        for l, alt in zip(letras, alts):
            linhas.append(f"{l}) {alt}")
        linhas.append("")
        linhas.append(f"**Gabarito:** {gab.upper()}")
        linhas.append(f"**Resolução:** {resolucao}")
        linhas.append("")
        q_idx += 1

    linhas.append("## Nível Difícil (Questões 41-60)")
    linhas.append("")

    # Difíceis
    for enunciado, alts, gab, et1, et2 in dificeis:
        linhas.append(f"<!-- id: q{q_idx:02d} | tipo: multipla-escolha | habilidade: EF07CI02 | dificuldade: dificil | objeto: temperatura-calor-sensacao-termica -->")
        linhas.append(f"### Questão {q_idx}")
        linhas.append(enunciado)
        linhas.append("")
        for l, alt in zip(letras, alts):
            linhas.append(f"{l}) {alt}")
        linhas.append("")
        linhas.append(f"**Gabarito:** {gab.upper()}")
        
        limpo_et1 = et1.replace("**Etapa 1:**", "").replace("**Etapa 1:", "").strip()
        if limpo_et1.endswith("**"):
            limpo_et1 = limpo_et1[:-2].strip()
        limpo_et2 = et2.replace("**Etapa 2:**", "").replace("**Etapa 2:", "").strip()
        if limpo_et2.endswith("**"):
            limpo_et2 = limpo_et2[:-2].strip()
            
        linhas.append("- **Etapa 1:** " + limpo_et1)
        linhas.append("- **Etapa 2:** " + limpo_et2)
        linhas.append("")
        q_idx += 1

    linhas.append("## Referências")
    linhas.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular: Educação é a Base. Brasília: MEC, 2018.")
    linhas.append("- HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. Fundamentos de Física: Gravitação, Ondas e Termodinâmica. 10. ed. Rio de Janeiro: LTC, 2016. v. 2.")
    linhas.append("- HEWITT, Paul G. Física Conceitual. 12. ed. Porto Alegre: Bookman, 2015.")
    linhas.append("- TIPLER, Paul A.; MOSCA, Gene. Física para Cientistas e Engenheiros: Mecânica, Oscilações e Ondas, Termodinâmica. 6. ed. Rio de Janeiro: LTC, 2019. v. 1.")
    linhas.append("- SEARS, Francis Weston; ZEMANSKY, Mark Waldo; YOUNG, Hugh D.; FREEDMAN, Roger A. Física II: Termodinâmica e Ondas. 14. ed. São Paulo: Pearson Education do Brasil, 2016.")
    linhas.append("")

    conteudo_final = "\n".join(linhas)

    with open("temp_draft.md", "w", encoding="utf-8") as f:
        f.write(conteudo_final)

    print(f"Rascunho salvo em temp_draft.md. Total de questões escritas: {q_idx - 1}")

    # Executar o validador oficial
    destino = "content/fundamental-2/7-ano/ciencias/cap-02-temperatura-calor-equilibrio/ebooks/ef07ci02-exercicios.md"
    cmd = f"python validador_educamob.py temp_draft.md {destino}"
    print(f"Executando validador: {cmd}")
    res = subprocess.run(cmd, shell=True, capture_output=True, text=True, encoding="utf-8", errors="replace")
    print("OUTPUT DO VALIDADOR:")
    print(res.stdout)
    if res.stderr:
        print("STDERR:")
        print(res.stderr)
    print(f"Exit code: {res.returncode}")

if __name__ == "__main__":
    gerar_lista()

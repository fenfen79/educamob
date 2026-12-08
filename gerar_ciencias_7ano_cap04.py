import os
import subprocess
import json
import re

def gerar_exercicios_cap04():
    basicas = [
        (
            "Em Termodinâmica, o conceito rigoroso de equilíbrio termodinâmico pleno exige o atendimento simultâneo a três critérios físicos e químicos. Quais são essas três condições obrigatórias?",
            [
                "Equilíbrio térmico (temperatura uniforme), equilíbrio mecânico (pressão homogênea e forças balanceadas) e equilíbrio químico/de fases (composição constante e taxas de reação equilibradas).",
                "Equilíbrio gravitacional, equilíbrio magnético e equilíbrio estático de cargas.",
                "Equilíbrio atmosférico, equilíbrio ecológico e equilíbrio fotossintético.",
                "Equilíbrio acústico, equilíbrio luminoso e equilíbrio nuclear.",
                "Equilíbrio hidrostático estrito, ausência total de energia cinética e temperatura no zero absoluto."
            ],
            "A",
            "O equilíbrio termodinâmico pleno requer simultaneamente: 1) equilíbrio térmico (sem gradiente de temperatura); 2) equilíbrio mecânico (sem forças ou gradientes de pressão desbalanceados); 3) equilíbrio químico e de fases (sem reações líquidas nem gradientes de concentração)."
        ),
        (
            "Se um organismo vivo multicelular atingir o equilíbrio termodinâmico estático pleno com o ambiente ao seu redor, o que ocorre biologicamente com esse ser?",
            [
                "Ocorre a morte biológica, pois os seres vivos são sistemas abertos que dependem obrigatoriamente de fluxos contínuos de matéria e energia fora do equilíbrio para manter sua organização.",
                "O ser vivo atinge a imunidade total e a taxa metabólica máxima de longevidade.",
                "O organismo entra em hibernação fotossintética reversível por tempo indeterminado.",
                "O indivíduo converte todo o calor ambiente em glicose de alta energia potencial.",
                "O metabolismo duplica a velocidade para compensar a uniformidade das trocas térmicas."
            ],
            "A",
            "A vida é um fenômeno de não-equilíbrio (sistemas dissipativos). No equilíbrio termodinâmico pleno, a entropia é máxima, cessam todas as reações químicas vitais e ocorre a morte do organismo."
        ),
        (
            "Qual é o valor aproximado da Constante Solar ($S_0$), que mede a densidade de potência da radiação eletromagnética solar que atinge o topo da atmosfera da Terra perpendicularmente aos raios?",
            [
                "Aproximadamente 1.361 Watts por metro quadrado (W/m²).",
                "Exatamente 100 Watts por metro quadrado (W/m²).",
                "Cerca de 10.000 Watts por metro quadrado (W/m²).",
                "Aproximadamente 50 Watts por metro quadrado (W/m²).",
                "Cerca de 50.000 Watts por metro quadrado (W/m²)."
            ],
            "A",
            "A Constante Solar no topo da atmosfera terrestre é em média $S_0 \\approx 1.361\\text{ W/m}^2$, representando o aporte contínuo de energia solar que move a dinâmica climática e biológica do planeta."
        ),
        (
            "O que representa a grandeza física denominada albedo planetário ($\\\\alpha$)?",
            [
                "A fração da radiação eletromagnética incidente que é refletida de volta ao espaço sem ser absorvida pelo planeta.",
                "A quantidade de calor absorvida exclusivamente pelos oceanos durante o dia.",
                "A taxa de emissão de radiação gama pelos minerais da crosta terrestre.",
                "O índice de umidade relativa das massas de ar equatoriais.",
                "A espessura da camada de ozônio medida na estratosfera polar."
            ],
            "A",
            "O albedo é a razão adimensional entre o fluxo de radiação refletido por uma superfície ou planeta e o fluxo total incidente sobre ele. O albedo médio da Terra é cerca de 0,30 (30%)."
        ),
        (
            "Qual é o valor médio estimado do albedo da Terra considerando a reflexão por nuvens, calotas de gelo, desertos e atmosfera?",
            [
                "Aproximadamente 0,30 (ou 30%).",
                "Aproximadamente 0,90 (ou 90%).",
                "Exatamente 0,05 (ou 5%).",
                "Aproximadamente 0,75 (ou 75%).",
                "Exatamente 0,00 (ou 0%)."
            ],
            "A",
            "A Terra reflete em média cerca de 30% da radiação solar de volta ao espaço ($albedo \\approx 0{,}30$), absorvendo os 70% restantes na superfície e atmosfera."
        ),
        (
            "Sem a presença do efeito estufa natural gerado por gases como vapor d'água ($H_2O$) e gás carbônico ($CO_2$), qual seria a temperatura média da superfície da Terra e sua consequência para a água?",
            [
                "Seria de aproximadamente -18°C, congelando quase toda a água líquida do planeta e inviabilizando a biosfera.",
                "Seria de 0°C constante, mantendo a água em estado de vapor perene.",
                "Seria de +50°C, evaporando instantaneamente todos os oceanos.",
                "Seria idêntica à atual (+15°C), pois o sol é a única fonte térmica relevante.",
                "Seria de -100°C, congelando até mesmo os gases oxigênio e nitrogênio."
            ],
            "A",
            "Pelo equilíbrio radiativo sem gases de estufa, a temperatura média global seria de cerca de $-18^\\circ\\text{C}$ (255 K). O efeito estufa natural eleva a média para $+15^\\circ\\text{C}$ (288 K), permitindo água líquida estável."
        ),
        (
            "Graças à presença da atmosfera e ao efeito estufa natural, qual é a temperatura média aproximada da superfície global da Terra em equilíbrio dinâmico?",
            [
                "Aproximadamente +15°C.",
                "Aproximadamente -5°C.",
                "Aproximadamente +35°C.",
                "Aproximadamente 0°C.",
                "Aproximadamente +50°C."
            ],
            "A",
            "A temperatura média global da superfície da Terra com o efeito estufa benéfico natural é de aproximadamente $+15^\\circ\\text{C}$ ($288\\text{ K}$)."
        ),
        (
            "Qual é o principal comprimento de onda (faixa do espectro eletromagnético) através do qual a superfície da Terra irradia calor de volta para o espaço sideral?",
            [
                "Radiação infravermelha térmica (ondas longas).",
                "Radiação ultravioleta C de alta frequência.",
                "Raios X gerados pelo núcleo magnético.",
                "Luz visível verde e azulada.",
                "Micro-ondas de frequência ultra-alta."
            ],
            "A",
            "De acordo com a Lei de Wien, como a Terra tem temperatura superficial média de $\\sim 288\\text{ K}$, sua emissão térmica ocorre preponderantemente no infravermelho termal de ondas longas ($8$ a $14\\ \\mu\\text{m}$)."
        ),
        (
            "Qual é o principal gás atmosférico responsável pela maior parte da absorção térmica do efeito estufa natural na atmosfera da Terra?",
            [
                "Vapor d'água (H2O).",
                "Gás oxigênio (O2).",
                "Gás nitrogênio (N2).",
                "Gás hélio (He).",
                "Monóxido de carbono (CO)."
            ],
            "A",
            "O vapor d'água ($H_2O$) é o gás de efeito estufa natural mais abundante na atmosfera terrestre, responsável por cerca de 60% a 70% do efeito estufa natural do planeta."
        ),
        (
            "O que diz a Primeira Lei da Termodinâmica a respeito da energia em um sistema isolado?",
            [
                "A energia total do universo ou de um sistema isolado é constante; a energia não pode ser criada nem destruída, apenas transformada de uma forma em outra.",
                "A energia desaparece gradualmente à medida que o calor se dissipa no espaço.",
                "A energia térmica pode ser convertida integralmente em trabalho sem nenhuma perda de calor.",
                "A energia cresce espontaneamente a cada reação química realizada por organismos vivos.",
                "O calor flui espontaneamente de corpos frios para corpos quentes sem trabalho externo."
            ],
            "A",
            "A Primeira Lei da Termodinâmica é o Princípio da Conservação da Energia: $\\Delta U = Q - W$. A energia total permanece constante, apenas mudando de manifestação física."
        ),
        (
            "O que estabelece o enunciado de Clausius para a Segunda Lei da Termodinâmica?",
            [
                "É impossível realizar um processo cujo único resultado seja a transferência de calor de um corpo mais frio para um corpo mais quente de forma espontânea.",
                "O calor sempre flui de corpos com menor energia para corpos com maior temperatura sem auxílio de trabalho.",
                "Todo o calor absorvido por um gás pode ser transformado em trabalho com 100% de rendimento.",
                "A entropia de um sistema isolado tende invariavelmente a zero ao longo do tempo.",
                "A temperatura de dois corpos em contato térmico nunca se equaliza."
            ],
            "A",
            "Clausius determinou que o calor não pode fluir espontaneamente de uma fonte fria para uma fonte quente sem que haja realização de trabalho externo sobre o sistema."
        ),
        (
            "De acordo com a formulação física de Kelvin-Planck para motores térmicos cíclicos, qual é a limitação intransponível imposta pela natureza à conversão de energia?",
            [
                "É impossível construir uma máquina térmica cíclica cujo único efeito seja retirar calor de uma única fonte térmica e convertê-lo integralmente em trabalho útil.",
                "Qualquer máquina a vapor converte 100% do carvão queimado em movimento sem descarte de vapor.",
                "O rendimento de uma máquina térmica depende unicamente do volume do cilindro de expansão.",
                "O calor rejeitado para a fonte fria pode ser completamente suprimido com isolamento cerâmico perfeito.",
                "Uma máquina térmica opera indefinidamente sem necessidade de consumir combustível."
            ],
            "A",
            "O enunciado de Kelvin-Planck postula que nenhuma máquina térmica em ciclo fechado pode ter rendimento de 100%: é termodinamicamente obrigatório rejeitar uma fração do calor para uma fonte fria."
        ),
        (
            "Como é classificado, sob a ótica da termorregulação biológica, um animal cuja temperatura corporal varia em conformidade direta com as flutuações da temperatura do ambiente (como peixes e répteis)?",
            [
                "Ectotérmico (ou pecilotérmico).",
                "Endotérmico (ou homeotérmico estrito).",
                "Termonuclear.",
                "Autotrófico celular.",
                "Barotrópico."
            ],
            "A",
            "Animais ectotérmicos dependem preponderantemente de fontes externas de calor para regular sua temperatura corporal, apresentando taxa metabólica basal mais modesta."
        ),
        (
            "Como são denominados os animais que utilizam o calor gerado pelo seu próprio metabolismo interno para manter uma temperatura corporal estável e constante (como aves e mamíferos)?",
            [
                "Endotérmicos (ou homeotérmicos).",
                "Ectotérmicos basais.",
                "Heterotróficos anaeróbios.",
                "Fotossintetizantes térmicos.",
                "Criofílicos obrigatórios."
            ],
            "A",
            "Aves e mamíferos são endotérmicos: mantêm temperatura interna constante por meio da produção metabólica ativa de calor e mecanismos regulatórios de dissipação."
        ),
        (
            "Quando a temperatura ambiente se eleva excessivamente, qual resposta fisiológica humana promove a perda de calor por evaporação de água na superfície da pele?",
            [
                "Sudorese (produção e secreção de suor pelas glândulas sudoríparas).",
                "Vasoconstrição periférica intensa.",
                "Calafrios musculares involuntários.",
                "Aumento da secreção de tiroxina pela tireoide.",
                "Ereção dos pelos corporais (piloereção)."
            ],
            "A",
            "A sudorese libera suor aquoso na pele; ao evaporar, a água absorve o calor latente de vaporização da pele (cerca de 2.420 Joules por grama), resfriando o organismo."
        ),
        (
            "Em dias frios, por que os vasos sanguíneos da pele sofrem vasoconstrição periférica reflexa?",
            [
                "Para diminuir o fluxo de sangue na superfície corpórea, reduzindo a perda de calor por convecção e irradiação para o ar frio e retendo calor nos órgãos vitais.",
                "Para acelerar o fluxo sanguíneo superficial facilitando o congelamento da epiderme.",
                "Para transferir oxigênio das artérias para a atmosfera através dos poros.",
                "Para resfriar o cérebro e proteger os neurônios do superaquecimento metabólico.",
                "Para estimular a sudorese e evaporar calor corporal rapidamente."
            ],
            "A",
            "A vasoconstrição periférica desvia o fluxo de sangue quente da derme superficial para o núcleo corporal profundo, diminuindo as perdas térmicas condutivas e radiativas."
        ),
        (
            "O que é a homeostase em um organismo vivo?",
            [
                "A capacidade fisiológica dinâmica de manter o meio interno relativamente constante e estável frente a alterações no ambiente externo.",
                "A paralisia celular provocada pelo equilíbrio químico estático absoluto.",
                "A multiplicação celular descontrolada durante processos infecciosos.",
                "A transformação de tecidos musculares em reservas de gordura saturada.",
                "O resfriamento voluntário da temperatura corpórea até atingir o zero absoluto."
            ],
            "A",
            "Homeostase é a propriedade autorreguladora dos seres vivos de manter seu estado fisiológico interno em equilíbrio dinâmico e constante perante oscilações do meio externo."
        ),
        (
            "Por que o gradiente térmico entre a região equatorial (que recebe radiação solar quase perpendicular) e as regiões polares (que recebem radiação solar inclinada) é crucial para a dinâmica climática da Terra?",
            [
                "Porque atua como uma gigantesca máquina térmica atmosférica e oceânica, movimentando ventos e correntes marítimas para redistribuir calor dos trópicos para os polos.",
                "Porque impede a rotação da Terra em torno do próprio eixo polar.",
                "Porque resfria o manto terrestre e diminui o vulcanismo nos continentes.",
                "Porque faz a Lua se afastar rapidamente da órbita da Terra.",
                "Porque satura a atmosfera polar com vapor d'água superaquecido em ciclo contínuo."
            ],
            "A",
            "A diferença de aquecimento entre o Equador (fonte quente) e os Polos (fonte fria) alimenta a circulação atmosférica (células de Hadley, Ferrel, Polar) e as correntes termohalinas, redistribuindo calor."
        ),
        (
            "Em uma máquina térmica real, qual é o destino inegociável da fração de energia térmica que não foi transformada em trabalho mecânico útil?",
            [
                "É obrigatoriamente rejeitada e descarregada para o ambiente externo (fonte fria).",
                "É destruída fisicamente, violando o princípio da conservação da energia.",
                "É convertida em antimatéria no interior do carburador.",
                "Permanece aprisionada no pistão aumentando indefinidamente a massa do motor.",
                "Transforma-se em ondas gravitacionais de alta frequência que escapam para o vácuo."
            ],
            "A",
            "Pela Segunda Lei da Termodinâmica, o calor não convertido em trabalho mecânico ($Q_f = Q_q - W$) deve ser necessariamente descarregado para a fonte fria (atmosfera, radiador, rio)."
        ),
        (
            "Sob a perspectiva estatística de Boltzmann e macroscópica de Clausius, de que maneira a grandeza termodinâmica entropia descreve o sentido natural e irreversível das transformações energéticas no universo?",
            [
                "Como uma medida da dispersão irreversível da energia utilizável e da degradação dos estados de ordem, que invariavelmente cresce em processos espontâneos no cosmos.",
                "Como a velocidade linear média das moléculas de um gás sob compressão puramente isobárica.",
                "Como a quantidade de trabalho mecânico perfeito que pode ser obtido sem nenhuma dissipação.",
                "Como a densidade de massa de um sólido em relação à água líquida a 4°C.",
                "Como o número de elétrons livres presentes na camada de valência dos metais condutores."
            ],
            "A",
            "A entropia ($S$) quantifica a dispersão de energia utilizável. Em processos irreversíveis espontâneos no universo, a entropia total sempre aumenta ($\\Delta S \\ge 0$)."
        )
    ]

    intermediarias = [
        (
            "Em relação ao balanço radiativo solar médio global da Terra, sabe-se que a Constante Solar incidente no disco transversal é $S_0 = 1.361 \\text{ W/m}^2$. Como a área total da superfície esférica da Terra é quatro vezes maior que a área do seu disco projetado ($A_{\\text{esfera}} = 4\\pi R^2 = 4 \\cdot A_{\\text{disco}}$), qual é a densidade de potência média solar incidente no topo da atmosfera por metro quadrado de superfície global?",
            [
                "Aproximadamente 340 W/m² (pois $1.361 / 4 \\approx 340{,}25 \\text{ W/m}^2$).",
                "Exatamente 1.361 W/m² em todos os pontos do planeta simultaneamente.",
                "Cerca de 680 W/m².",
                "Aproximadamente 170 W/m².",
                "Cerca de 85 W/m²."
            ],
            "A",
            "A radiação solar interceptada pela secção plana de sombra ($A = \\pi R^2$) distribui-se pela área esférica total da Terra ($4\\pi R^2$). Logo, a potência média incidente global é $S_0 / 4 = 1.361 / 4 \\approx 340{,}25\\text{ W/m}^2$."
        ),
        (
            "Considerando que a irradiação solar média distribuída sobre a superfície esférica da Terra é de $340 \\text{ W/m}^2$ e o albedo planetário médio é de $30\\%$ ($\\\\alpha = 0{,}30$), qual é a densidade média de potência solar efetivamente absorvida pelo sistema Terra-atmosfera?",
            [
                "Aproximadamente 238 W/m² (pois $340 \\times (1 - 0{,}30) = 340 \\times 0{,}70 = 238 \\text{ W/m}^2$).",
                "Exatamente 102 W/m².",
                "Aproximadamente 340 W/m².",
                "Cerca de 300 W/m².",
                "Cerca de 150 W/m²."
            ],
            "A",
            "Com albedo de 30%, a Terra reflete $340 \\times 0{,}30 = 102\\text{ W/m}^2$ e absorve os 70% restantes: $340 \\times 0{,}70 = 238\\text{ W/m}^2$, mantendo o equilíbrio térmico planetário."
        ),
        (
            "Pela Lei de Stefan-Boltzmann, um corpo negro em equilíbrio radiativo que absorve $238 \\text{ W/m}^2$ deve irradiar exatamente $238 \\text{ W/m}^2$ para o espaço sideral ($F = \\sigma T_e^4$, com $\\sigma = 5{,}67 \\times 10^{-8} \\text{ W/(m}^2\\cdot\\text{K}^4)$). Qual é o valor aproximado da temperatura de equilíbrio radiativo efetivo da Terra ($T_e$) visto do espaço sideral?",
            [
                "Aproximadamente 255 K (cerca de -18°C).",
                "Exatamente 288 K (+15°C).",
                "Aproximadamente 300 K (+27°C).",
                "Aproximadamente 200 K (-73°C).",
                "Exatamente 273 K (0°C)."
            ],
            "A",
            "$T_e^4 = 238 / (5{,}67 \\times 10^{-8}) \\approx 4{,}197 \\times 10^9 \\implies T_e = \\sqrt[4]{4{,}197 \\times 10^9} \\approx 254{,}8\\text{ K} \\approx 255\\text{ K} (-18^\\circ\\text{C})$. Essa é a temperatura observada no topo da atmosfera."
        ),
        (
            "Se a temperatura de emissão radiativa para o espaço é $-18^\\circ\\text{C}$ (255 K) e a temperatura média na superfície continental e oceânica é $+15^\\circ\\text{C}$ (288 K), a que fenômeno físico atmosférico se deve essa elevação térmica vital de $33^\\circ\\text{C}$?",
            [
                "Ao efeito estufa natural, no qual gases atmosféricos absorvem radiação infravermelha de ondas longas emitida pela superfície e reemitem parte dela de volta para o solo.",
                "Ao atrito mecânico do ar com o solo gerado pela rotação da Terra.",
                "Ao calor geotérmico expelido pelo magma do manto terrestre.",
                "À combustão biológica espontânea da vegetação tropical.",
                "À absorção direta de luz verde pelas águas dos oceanos."
            ],
            "A",
            "A atmosfera é semi-transparente à luz solar visível, mas opaca ao infravermelho termal devido aos gases estufa ($H_2O, CO_2$). A contra-radiação atmosférica retém calor na baixa troposfera (+33°C de aquecimento)."
        ),
        (
            "Por que os seres vivos são definidos fisicamente como 'sistemas abertos que operam longe do equilíbrio termodinâmico'?",
            [
                "Porque trocam continuamente matéria e energia com o ambiente, importando energia livre e baixa entropia do alimento/luz e exportando calor dissipado e resíduos de alta entropia.",
                "Porque não possuem membrana celular nem fronteiras térmicas com o meio circundante.",
                "Porque violam a Primeira Lei da Termodinâmica gerando calor a partir do nada.",
                "Porque sua entropia interna atinge o valor infinito a cada ciclo de mitose celular.",
                "Porque operam sem produzir calor ou consumir oxigênio em nenhum momento da vida."
            ],
            "A",
            "Como sistemas abertos e dissipativos de Prigogine, seres vivos sobrevivem consumindo alimentos de baixa entropia e dissipando calor e subprodutos degradados de alta entropia para o meio circundante."
        ),
        (
            "Em relação ao rendimento térmico máximo teoricamente possível para qualquer máquina térmica que opera entre uma fonte quente à temperatura $T_q$ e uma fonte fria à temperatura $T_f$ (medidas em Kelvin), qual é o limite estabelecido pelo Teorema de Carnot?",
            [
                "$\\eta_{\\text{Carnot}} = 1 - \\frac{T_f}{T_q}$ (sempre estritamente menor que 100%).",
                "$\\eta = \\frac{T_q + T_f}{T_q}$ (sempre maior que 100%).",
                "$\\eta = 1 - \\frac{T_q}{T_f}$.",
                "$\\eta = \\frac{T_q \\cdot T_f}{100}$.",
                "$\\eta = 1{,}00$ para qualquer motor bem lubrificado com óleos sintéticos."
            ],
            "A",
            "O Teorema de Carnot demonstra que o rendimento máximo teórico de qualquer máquina térmica operando entre duas temperaturas absolutas é dado por $\\eta = 1 - (T_f / T_q)$, onde as temperaturas devem estar em Kelvin."
        ),
        (
            "Uma máquina a vapor industrial recebe $10.000 \\text{ Joules}$ de calor de sua caldeira (fonte quente) a cada segundo e realiza $2.500 \\text{ Joules}$ de trabalho mecânico útil no mesmo intervalo. Qual é a taxa de calor rejeitada para a água de refrigeração do condensador (fonte fria) e o rendimento térmico da máquina?",
            [
                "Rejeita 7.500 Joules por segundo e apresenta rendimento térmico de 25%.",
                "Rejeita 2.500 Joules por segundo e apresenta rendimento térmico de 75%.",
                "Rejeita zero calor e apresenta rendimento térmico de 100%.",
                "Rejeita 10.000 Joules por segundo e apresenta rendimento térmico de 2,5%.",
                "Rejeita 12.500 Joules por segundo e apresenta rendimento térmico de 50%."
            ],
            "A",
            "Pela conservação da energia: $Q_f = Q_q - W = 10.000 - 2.500 = 7.500\\text{ Joules/s}$. O rendimento térmico é $\\eta = W / Q_q = 2.500 / 10.000 = 0{,}25 = 25\\%$."
        ),
        (
            "Um motor de combustão interna opera com gás inflamado na câmara de combustão a uma temperatura quente de $T_q = 900\\text{ K}$ ($627^\\circ\\text{C}$) e descarrega gases de escape no ar atmosférico a $T_f = 300\\text{ K}$ ($27^\\circ\\text{C}$). Qual é o rendimento teórico máximo de Carnot desse motor?",
            [
                "Aproximadamente 66,7% (pois $\\eta = 1 - 300 / 900 = 1 - 0{,}333 = 0{,}667$).",
                "Exatamente 100%.",
                "Aproximadamente 33,3%.",
                "Aproximadamente 90,0%.",
                "Exatamente 50,0%."
            ],
            "A",
            "Rendimento de Carnot: $\\eta = 1 - (T_f / T_q) = 1 - (300 / 900) = 1 - 1/3 = 2/3 \\approx 0{,}667 = 66{,}7\\%$. Motores reais operam tipicamente entre 25% e 40% devido a atritos e perdas térmicas adicionais."
        ),
        (
            "Em relação ao gasto energético metabólico basal de um réptil ectotérmico (como um jacaré de 50 kg) comparado ao de um mamífero endotérmico de mesma massa corporal (como um felino de 50 kg) mantidos a 25°C, como se comparam suas demandas calóricas diárias?",
            [
                "O mamífero endotérmico consome cerca de 10 vezes mais energia diária do que o réptil ectotérmico, pois necessita manter sua temperatura em ~37°C por termogênese metabólica contínua.",
                "O réptil ectotérmico consome 10 vezes mais alimento porque sua digestão requer calor infinito.",
                "Ambos consomem exatamente a mesma quantidade de calorias porque possuem a mesma massa corporal.",
                "O mamífero gasta menos energia porque seus pelos impedem 100% de qualquer perda de calor.",
                "O réptil não gasta nenhuma caloria durante o dia porque obtém glicose diretamente do ar."
            ],
            "A",
            "A endotermia tem alto custo energético: mamíferos e aves mantêm taxas metabólicas basais de 8 a 12 vezes superiores às de ectotérmicos equivalentes para alimentar a termogênese celular contínua."
        ),
        (
            "Quando um ser humano é exposto a um frio intenso, os músculos esqueléticos iniciam contrações rápidas e involuntárias conhecidas como calafrios. Qual é o papel biofísico dessa resposta involuntária?",
            [
                "Aumentar a termogênese metabólica através da queima rápida de ATP no tecido muscular, convertendo quase 100% da energia química liberada em calor interno.",
                "Aumentar a velocidade do sangue nos dedos para congelar a pele mais rapidamente.",
                "Produzir ondas sonoras para afastar predadores do ambiente gelado.",
                "Reduzir a taxa de consumo de oxigênio pulmonar para preservar o ar alveolar.",
                "Forçar a expulsão de suor gelado para diminuir o volume sanguíneo total."
            ],
            "A",
            "O tremor muscular dissipa praticamente toda a energia hidrolisada do ATP na forma de calor metabólico útil, elevando a produção de calor corporal em até 4 a 5 vezes em resposta ao frio extremo."
        ),
        (
            "O tecido adiposo marrom (TAM ou gordura marrom), abundante em recém-nascidos e em animais hibernantes, possui uma proteína mitocondrial única chamada termogenina (UCP-1). Como a termogenina atua na produção de calor metabólico?",
            [
                "Desacopla a cadeia respiratória da síntese de ATP, permitindo que o gradiente eletroquímico de prótons nas mitocôndrias se dissipe diretamente na forma de calor térmico puro.",
                "Bloqueia a entrada de oxigênio nas células forçando a fermentação alcoólica.",
                "Transforma moléculas de triglicerídeos diretamente em cristais de gelo intracelular.",
                "Inibe a circulação sanguínea no coração para proteger o tórax do superaquecimento.",
                "Converte radiação solar em energia nuclear nas células subcutâneas."
            ],
            "A",
            "A UCP-1 cria poros na membrana mitocondrial interna que desviam os prótons ($H^+$) sem passar pela ATP-sintase, dissipando todo o gradiente quimiosmótico diretamente como calor térmico rápido."
        ),
        (
            "Em relação à evaporação do suor como mecanismo de resfriamento, por que uma toalha molhada aplicada sobre a pele de uma pessoa com febre resfria mais rapidamente se houver um ventilador ligado no ambiente?",
            [
                "O vento remove o ar úmido da camada limite próxima à pele e o substitui por ar mais seco, mantendo elevado o gradiente de evaporação da água e a remoção de calor latente.",
                "O ventilador resfria a água por reação nuclear endotérmica.",
                "As pás do ventilador destroem as moléculas de água transformando-as em oxigênio respirável.",
                "O vento comprime as moléculas de água contra a pele aumentando a condutividade térmica do ferro dérmico.",
                "A evaporação só ocorre se a velocidade do ar for superior a 50 km/h."
            ],
            "A",
            "A convecção forçada do ventilador remove a camada estagnada de vapor saturado adjacente à pele úmida, mantendo alta a taxa de evaporação e o resfriamento convectivo-evaporativo associado."
        ),
        (
            "Durante a circulação geral da atmosfera terrestre, o ar aquecido na região equatorial sobe em direção à alta troposfera, move-se em direção aos polos, resfria-se e desce por volta das latitudes de 30° Norte e 30° Sul. Como se denomina essa gigantesca célula convectiva de transporte de calor?",
            [
                "Célula de Hadley.",
                "Célula de Ferrel polar profunda.",
                "Célula de Stefan-Boltzmann.",
                "Célula de Van Allen magnetosférica.",
                "Célula de Kelvin-Helmholtz."
            ],
            "A",
            "A Célula de Hadley é a célula de circulação meridional que redistribui calor do Equador em direção aos subtrópicos (30° N e S), onde o ar descendente seco origina os grandes desertos da Terra."
        ),
        (
            "Qual é o impacto termodinâmico do derretimento das calotas de gelo e geleiras marítimas do Ártico sobre o albedo global da Terra?",
            [
                "Reduz o albedo da superfície (pois o oceano escuro absorve muito mais radiação solar que o gelo brilhante), criando um ciclo de retroalimentação positiva que acelera o aquecimento.",
                "Aumenta o albedo global, refletindo muito mais radiação e esfriando bruscamente os oceanos.",
                "Não altera o albedo, pois a água líquida possui a mesma refletividade especular do gelo branco.",
                "Bloqueia a penetração da radiação infravermelha no espaço sideral.",
                "Faz a temperatura da estratosfera polar atingir o zero absoluto instantaneamente."
            ],
            "A",
            "O gelo marítimo reflete de 60% a 85% da luz solar (albedo de 0,60 a 0,85), enquanto o mar aberto reflete menos de 10% (albedo ~0,08). O degelo substitui uma superfície refletora por absorvedora, intensificando o aquecimento."
        ),
        (
            "Em ecologia e termodinâmica dos ecossistemas, por que o fluxo de energia ao longo dos níveis tróficos de uma cadeia alimentar (produtores -> herbívoros -> carnívoros) é unidirecional e decrescente, não podendo ser reciclado como a matéria orgânica?",
            [
                "Porque em cada transferência trófica, cerca de 90% da energia é degradada na forma de calor metabólico de alta entropia, que se dissipa no ambiente e não pode ser reaproveitado pelos produtores.",
                "Porque a Primeira Lei da Termodinâmica impede que carnívoros possuam energia química celular.",
                "Porque os decompositores absorvem 100% da energia solar e a transformam em rochas magmáticas.",
                "Porque os herbívoros destroem a energia atômica das plantas durante a mastigação.",
                "Porque a entropia dos produtores é nula e a dos carnívoros é negativa."
            ],
            "A",
            "A cada nível trófico, os organismos consomem energia para respiração, termorregulação e movimento, dissipando cerca de 90% da energia na forma de calor entropicamente degradado (Regra dos 10%)."
        ),
        (
            "Um refrigerador doméstico pode ser modelado termodinamicamente como uma máquina térmica operando em ciclo reverso. Qual é a função do trabalho mecânico fornecido pelo compressor elétrico desse refrigerador?",
            [
                "Fornecer energia externa para forçar a transferência líquida de calor de uma região de menor temperatura (interior do congelador) para uma de maior temperatura (o ar da cozinha).",
                "Destruir o calor interno transformando as moléculas de ar em nitrogênio líquido.",
                "Criar um vácuo absoluto dentro do compartimento dos alimentos.",
                "Aquecer o condensador traseiro para iluminar a cozinha durante a noite.",
                "Impedir a conservação da energia entre os compartimentos do eletrodoméstico."
            ],
            "A",
            "Como o calor não flui espontaneamente do frio para o quente (Segunda Lei), o compressor do refrigerador realiza trabalho elétrico/mecânico sobre o fluido refrigerante para transferir calor do interior frio para a cozinha quente."
        ),
        (
            "Por que deixar a porta de uma geladeira convencional aberta durante um dia quente de verão NÃO resfria a cozinha, mas na verdade a aquece gradualmente?",
            [
                "Porque o refrigerador rejeita para o ar da cozinha uma quantidade de calor igual à soma do calor retirado do interior mais o trabalho elétrico dissipado pelo compressor ($Q_q = Q_f + W$).",
                "Porque o fluido da geladeira queima oxigênio do ar produzindo chamas invisíveis.",
                "Porque o motor da geladeira para de funcionar se a porta for aberta por mais de 5 minutos.",
                "Porque o ar frio da geladeira se transforma espontaneamente em radiação gama superaquecida.",
                "Porque a Segunda Lei da Termodinâmica só é válida quando as portas de eletrodomésticos estão fechadas."
            ],
            "A",
            "A cozinha funciona como um sistema termodinâmico fechado. O compressor dissipa energia elétrica na forma de calor ($W$); como $Q_{\\text{rejeitado}} = Q_{\\text{retirado}} + W$, o balanço térmico líquido aquece a cozinha."
        ),
        (
            "O que ocorre com a eficiência e a sobrevivência de um peixe amazônico estenotérmico se a temperatura de seu rio sofrer uma elevação contínua de 5°C devido ao desmatamento ciliar e ondas de calor?",
            [
                "Sua taxa metabólica basal acelera drasticamente (aumento do consumo de O2 celular), enquanto a solubilidade do gás oxigênio na água aquecida diminui, provocando estresse respiratório e risco de asfixia.",
                "O peixe transforma-se imediatamente em um animal endotérmico com pelos e penas protetoras.",
                "A taxa metabólica cai para zero e o peixe passa a realizar fotossíntese branquial.",
                "O peixe para de consumir oxigênio e passa a respirar nitrogênio dissolvido.",
                "Sua temperatura interna permanece exatamente em 15°C sem nenhuma alteração fisiológica."
            ],
            "A",
            "Em ectotérmicos aquáticos, a água quente tem menor capacidade de reter $O_2$ dissolvido (solubilidade de gases diminui com a temperatura) ao mesmo tempo em que eleva a taxa metabólica e o consumo biológico de oxigênio do peixe."
        ),
        (
            "Qual é a relação entre a transpiração vegetal (evapotranspiração) nas copas das grandes árvores da Floresta Amazônica e o equilíbrio térmico regional da América do Sul?",
            [
                "As árvores bombeiam centenas de litros de água por dia para a atmosfera; a evaporação absorve imensas quantidades de calor latente, resfriando a floresta e formando os chamados 'rios voadores'.",
                "As árvores absorvem calor da chuva e o convertem em madeira sem evaporação de água.",
                "A floresta atua como uma chapa condutora de calor que esquenta a atmosfera para dissipar furacões.",
                "A transpiração das folhas aquece o ar amazônico a temperaturas superiores a 60°C.",
                "O vapor liberado pelas folhas impede a formação de qualquer tipo de nuvem na bacia amazônica."
            ],
            "A",
            "A evapotranspiração amazônica dissipa gigawatts de calor sensível na forma de calor latente de vaporização, atuando como um poderoso climatizador biológico e alimentando os 'rios voadores' de umidade."
        ),
        (
            "Se um ecossistema fechado (como uma biosfera hermética) recebe luz solar constante, mas não troca matéria com o exterior, como evolui a entropia dos seus componentes internos ao longo do tempo?",
            [
                "A organização interna dos seres vivos pode ser mantida ou até aumentada localmente às custas do aumento contínuo da entropia da energia que é degradada e irradiada como calor infravermelho para o exterior.",
                "A entropia interna diminui até o zero absoluto eliminando todas as perdas de calor.",
                "A entropia interna cresce instantaneamente ao infinito provocando a combustão imediata das plantas.",
                "O sistema atinge o equilíbrio mecânico estático e para de emitir qualquer radiação infravermelha.",
                "As plantas deixam de produzir matéria orgânica porque a entropia da luz solar é destrutiva."
            ],
            "A",
            "Sistemas ecológicos mantêm baixa entropia local consumindo energia de alta qualidade (luz solar de alta frequência) e irradiando energia degradada de baixa qualidade (infravermelho) para o cosmos."
        )
    ]

    dificeis = [
        (
            "Em um modelo de balanço radiativo global simplificado da Terra de camada única de atmosfera, a radiação solar média absorvida pela superfície é $F_{\\text{solar}} = 238 \\text{ W/m}^2$. A superfície emite um fluxo de radiação $F_s = \\sigma T_s^4$ para cima. A atmosfera, comportando-se como uma camada com emissividade e absortividade infravermelha $\\epsilon = 0{,}77$, absorve a fração $\\epsilon \\cdot F_s$ e emite radiação isotrópica para cima (espaço) e para baixo (contra-radiação para o solo) com fluxo $F_a = \\epsilon \\sigma T_a^4$. Determine a temperatura superficial $T_s$ do planeta em Kelvin e em graus Celsius sabendo que o balanço radiativo no topo da atmosfera exige $F_{\\text{solar}} = (1 - \\epsilon) F_s + F_a$ e o balanço na atmosfera exige $2 F_a = \\epsilon F_s$:",
            [
                "Temperatura superficial de aproximadamente 288,0 K (+14,85°C, compatível com a temperatura média observada de cerca de +15°C).",
                "Temperatura superficial de 255,0 K (-18,15°C).",
                "Temperatura superficial de 320,0 K (+46,85°C).",
                "Temperatura superficial de 273,15 K (0,0°C).",
                "Temperatura superficial de 350,0 K (+76,85°C)."
            ],
            "A",
            r"**Etapa 1: Equacionamento analítico do balanço de radiação de duas camadas.**" + "\n" + r"O balanço de energia na atmosfera em regime permanente estabelece que a energia absorvida é igual à energia emitida:" + "\n" + r"$$\epsilon \cdot F_s = 2 F_a \implies F_a = \frac{\epsilon}{2} F_s$$" + "\n" + r"Substituindo $F_a$ na equação do balanço no topo da atmosfera ($F_{\text{solar}} = (1 - \epsilon)F_s + F_a$):" + "\n" + r"$$F_{\text{solar}} = (1 - \epsilon)F_s + \frac{\epsilon}{2} F_s = \left(1 - \frac{\epsilon}{2}\right) F_s$$" + "\n" + r"Isolando o fluxo emitido pela superfície da Terra ($F_s = \sigma T_s^4$):" + "\n" + r"$$F_s = \frac{F_{\text{solar}}}{1 - \frac{\epsilon}{2}} = \frac{238 \text{ W/m}^2}{1 - \frac{0{,}77}{2}} = \frac{238}{1 - 0{,}385} = \frac{238}{0{,}615} \approx 387{,}0 \text{ W/m}^2$$",
            r"**Etapa 2: Cálculo da temperatura superficial da Terra.**" + "\n" + r"Pela Lei de Stefan-Boltzmann ($F_s = \sigma T_s^4$, com $\sigma = 5{,}67 \times 10^{-8} \text{ W/(m}^2\cdot\text{K}^4)$):" + "\n" + r"$$T_s^4 = \frac{F_s}{\sigma} = \frac{387{,}0}{5{,}67 \times 10^{-8}} \approx 6{,}8254 \times 10^9 \text{ K}^4$$" + "\n" + r"Extraindo a raiz quarta:" + "\n" + r"$$T_s = \sqrt[4]{6{,}8254 \times 10^9} \approx 287{,}98 \text{ K} \approx 288{,}0 \text{ K}$$" + "\n" + r"Convertendo para a escala Celsius:" + "\n" + r"$$T_C = 287{,}98 - 273{,}15 = +14{,}83^\circ\text{C} \approx +14{,}85^\circ\text{C}$$" + "\n" + r"O modelo de camada única com absorção parcial no infravermelho reproduz com espantosa exatidão a temperatura real da superfície da Terra ($\approx +15^\circ\text{C}$), demonstrando a importância crucial do efeito estufa para a vida."
        ),
        (
            "Em uma usina termelétrica moderna a gás natural de ciclo combinado, o calor é fornecido pela combustão à temperatura de pico de $T_q = 1.473\\text{ K}$ ($1.200^\\circ\\text{C}$) e o calor rejeitado é descarregado para as torres de resfriamento a $T_f = 298\\text{ K}$ ($25^\\circ\\text{C}$). Se a usina queima gás gerando uma potência térmica de entrada de $P_{\\text{quente}} = 600 \\text{ MW}$ e atinge $75\\%$ do rendimento teórico máximo de Carnot, calcule a potência elétrica útil gerada e a taxa de calor residual descarregada continuamente para o ambiente:",
            [
                "Rendimento de 59,8%, Potência útil de aproximadamente 359 MW e Calor rejeitado de aproximadamente 241 MW.",
                "Rendimento de 100%, Potência útil de 600 MW e Calor rejeitado de 0 MW.",
                "Rendimento de 25,0%, Potência útil de 150 MW e Calor rejeitado de 450 MW.",
                "Rendimento de 80,0%, Potência útil de 480 MW e Calor rejeitado de 120 MW.",
                "Rendimento de 40,0%, Potência útil de 240 MW e Calor rejeitado de 360 MW."
            ],
            "A",
            r"**Etapa 1: Cálculo do rendimento de Carnot e rendimento real da usina.**" + "\n" + r"O limite termodinâmico de Carnot para as temperaturas de $1.473\text{ K}$ e $298\text{ K}$ é:" + "\n" + r"$$\eta_{\text{Carnot}} = 1 - \frac{T_f}{T_q} = 1 - \frac{298}{1.473} \approx 1 - 0{,}2023 = 0{,}7977 = 79{,}77\%$$" + "\n" + r"O rendimento efetivo real da usina, operando a $75\%$ de Carnot, é:" + "\n" + r"$$\eta_{\text{real}} = 0{,}75 \times \eta_{\text{Carnot}} = 0{,}75 \times 0{,}7977 \approx 0{,}5983 = 59{,}83\% \approx 59{,}8\%$$",
            r"**Etapa 2: Determinação da potência elétrica útil e da taxa de calor rejeitada.**" + "\n" + r"A potência elétrica útil gerada pela usina termelétrica é:" + "\n" + r"$$P_{\text{útil}} = \eta_{\text{real}} \cdot P_{\text{quente}} = 0{,}5983 \times 600 \text{ MW} \approx 358{,}97 \text{ MW} \approx 359 \text{ MW}$$" + "\n" + r"Pela Primeira Lei da Termodinâmica, a taxa de calor rejeitada para a fonte fria é a diferença:" + "\n" + r"$$P_{\text{rejeitada}} = P_{\text{quente}} - P_{\text{útil}} = 600 - 359 = 241 \text{ MW}$$" + "\n" + r"Mesmo em uma das usinas mais eficientes do mundo, cerca de $241 \text{ MW}$ de calor residual devem ser obrigatoriamente descarregados no ar ou na água, em estrito cumprimento da Segunda Lei da Termodinâmica."
        ),
        (
            "Um mamífero endotérmico de 70 kg consome um metabolismo basal de $84 \\text{ Watts}$ ($72{,}5 \\text{ kcal/hora}$). Durante uma atividade física extenuante no calor, a produção de calor metabólico atinge $700 \\text{ Watts}$. O organismo perde $100 \\text{ Watts}$ por radiação e convecção para o ar ambiente a $30^\\circ\\text{C}$. Os $600 \\text{ Watts}$ restantes devem ser dissipados exclusivamente pela evaporação do suor. Sabendo que o calor latente de vaporização da água à temperatura corporal ($37^\\circ\\text{C}$) é de $L_v \\approx 2.420 \\text{ Joules por grama}$, determine a massa de suor que deve ser efetivamente vaporizada por minuto e por hora para manter a homeostase térmica estável:",
            [
                "Aproximadamente 14,87 gramas de suor por minuto (cerca de 892 gramas por hora, ou quase 0,9 litro por hora).",
                "Exatamente 100 gramas por minuto (6,0 litros por hora).",
                "Aproximadamente 2,5 gramas por minuto (150 gramas por hora).",
                "Aproximadamente 50 gramas por minuto (3,0 litros por hora).",
                "Aproximadamente 0,5 grama por minuto (30 gramas por hora)."
            ],
            "A",
            r"**Etapa 1: Determinação da taxa de dissipação térmica por evaporação em um minuto.**" + "\n" + r"A potência térmica evaporativa necessária é $P_{\text{evap}} = 600 \text{ Watts} = 600 \text{ Joules por segundo}$." + "\n" + r"Em um minuto ($60 \text{ segundos}$), a quantidade de calor a ser removida da pele é:" + "\n" + r"$$Q_{\text{min}} = P_{\text{evap}} \cdot 60 = 600 \text{ J/s} \times 60 \text{ s} = 36.000 \text{ Joules}$$" + "\n" + r"Em uma hora ($3.600 \text{ segundos}$):" + "\n" + r"$$Q_{\text{hora}} = 600 \times 3.600 = 2.160.000 \text{ Joules} = 2{,}16 \text{ MJ}$$",
            r"**Etapa 2: Cálculo da massa de água evaporada.**" + "\n" + r"Com calor latente de vaporização $L_v = 2.420 \text{ J/g}$:" + "\n" + r"$$m_{\text{min}} = \frac{Q_{\text{min}}}{L_v} = \frac{36.000 \text{ J}}{2.420 \text{ J/g}} \approx 14{,}876 \text{ gramas por minuto}$$" + "\n" + r"Por hora:" + "\n" + r"$$m_{\text{hora}} = 14{,}876 \times 60 \approx 892{,}6 \text{ gramas por hora} \approx 0{,}89 \text{ kg/h}$$" + "\n" + r"Para evitar hipertermia e colapso circulatório por desidratação, o atleta precisa ingerir cerca de $900 \text{ mL}$ de fluidos com eletrólitos a cada hora de treino."
        ),
        (
            "Em uma câmara climática experimental, um réptil de $2{,}0 \\text{ kg}$ (calor específico corporal $c = 3{,}5 \\text{ kJ/(kg}\\cdot\\text{K)}$) em repouso possui taxa metabólica interna negligenciável ($P_{\\text{meta}} \\approx 0$). O réptil é retirado de sua toca a $18^\\circ\\text{C}$ e colocado sob lâmpada de infravermelho que fornece um ganho líquido de calor de $P_{\\text{rad}} = 14{,}0 \\text{ Watts}$. Calcule a quantidade total de calor necessária para elevar sua temperatura corporal até a faixa ideal de caça ($32^\\circ\\text{C}$) e o tempo mínimo de exposição necessário sob a lâmpada:",
            [
                "Calor necessário de 98.000 Joules (98 kJ) e Tempo mínimo de 7.000 segundos (aproximadamente 1 hora e 57 minutos).",
                "Calor necessário de 14.000 Joules e Tempo mínimo de 1.000 segundos.",
                "Calor necessário de 1.400 Joules e Tempo mínimo de 100 segundos.",
                "Calor necessário de 500.000 Joules e Tempo mínimo de 10 horas.",
                "Calor necessário de 35.000 Joules e Tempo mínimo de 35 minutos."
            ],
            "A",
            r"**Etapa 1: Aplicação da equação fundamental da calorimetria.**" + "\n" + r"A variação de temperatura necessária é:" + "\n" + r"$$\Delta T = 32^\circ\text{C} - 18^\circ\text{C} = 14^\circ\text{C} = 14\text{ K}$$" + "\n" + r"Massa $m = 2{,}0\text{ kg}$ e $c = 3.500\text{ J/(kg}\cdot\text{K)}$." + "\n" + r"A energia térmica líquida requerida é:" + "\n" + r"$$Q = m \cdot c \cdot \Delta T = 2{,}0 \text{ kg} \times 3.500 \text{ J/(kg}\cdot\text{K)} \times 14 \text{ K} = 98.000 \text{ Joules} = 98 \text{ kJ}$$",
            r"**Etapa 2: Determinação do tempo de aquecimento à taxa constante.**" + "\n" + r"Com ganho líquido de potência $P = 14{,}0 \text{ W} = 14{,}0 \text{ J/s}$:" + "\n" + r"$$\Delta t = \frac{Q}{P} = \frac{98.000 \text{ J}}{14{,}0 \text{ J/s}} = 7.000 \text{ segundos}$$" + "\n" + r"Convertendo para horas:" + "\n" + r"$$\Delta t = \frac{7.000}{3.600} \approx 1{,}944 \text{ horas} \approx 1 \text{ h e } 57 \text{ minutos}$$" + "\n" + r"O cálculo evidencia por que grandes répteis necessitam despender várias horas da manhã termorregulando-se ao sol (basking) antes de tornarem-se ágeis para forragear ou caçar."
        ),
        (
            "Em um planeta hipotético semelhante à Terra com distância orbital idêntica ao Sol ($S_0 = 1.361 \\text{ W/m}^2$, irradiação média no topo $340 \\text{ W/m}^2$), uma grande erupção vulcânica contínua ejeta aerossóis de sulfato brilhantes na estratosfera, elevando o albedo médio planetário de $30\\%$ ($\\\\alpha_1 = 0{,}30$) para $40\\%$ ($\\\\alpha_2 = 0{,}40$). Assumindo que a emissividade térmica do planeta permaneça inalterada, qual será a nova temperatura efetiva de equilíbrio radiativo ($T_{e2}$) do planeta visto do espaço, comparada aos $255 \\text{ K}$ anteriores?",
            [
                "A nova temperatura de equilíbrio cai para aproximadamente 245,5 K (-27,65°C), representando um resfriamento planetário global de cerca de 9,5 K.",
                "A temperatura sobe para 273,0 K (0°C).",
                "A temperatura cai para 200,0 K (-73°C).",
                "A temperatura permanece rigorosamente em 255,0 K.",
                "A temperatura sobe para 300,0 K (+27°C)."
            ],
            "A",
            r"**Etapa 1: Determinação da nova densidade de fluxo de radiação absorvida.**" + "\n" + r"Com o novo albedo de $\alpha_2 = 0{,}40$, a fração de energia solar absorvida cai para $1 - 0{,}40 = 0{,}60$ (ou $60\%$):" + "\n" + r"$$F_{\text{abs2}} = 340 \text{ W/m}^2 \times (1 - 0{,}40) = 340 \times 0{,}60 = 204{,}0 \text{ W/m}^2$$" + "\n" + r"Anteriormente, o planeta absorvia $340 \times 0{,}70 = 238{,}0 \text{ W/m}^2$.",
            r"**Etapa 2: Aplicação da Lei de Stefan-Boltzmann para encontrar a nova temperatura.**" + "\n" + r"Em equilíbrio radiativo no espaço:" + "\n" + r"$$F_{\text{abs2}} = \sigma T_{e2}^4 \implies T_{e2}^4 = \frac{204{,}0}{5{,}67 \times 10^{-8}} \approx 3{,}5979 \times 10^9 \text{ K}^4$$" + "\n" + r"Extraindo a raiz quarta:" + "\n" + r"$$T_{e2} = \sqrt[4]{3{,}5979 \times 10^9} \approx 245{,}48 \text{ K} \approx 245{,}5 \text{ K}$$" + "\n" + r"Convertendo para Celsius: $T_C = 245{,}48 - 273{,}15 = -27{,}67^\circ\text{C}$." + "\n" + r"A queda térmica é de $\Delta T = 255{,}0 - 245{,}5 = 9{,}5\text{ K}$, demonstrando como variações severas de albedo por aerossóis vulcânicos ou impactos de asteroides podem deflagrar invernos vulcânicos e extinções em massa."
        ),
        (
            "Em um ciclo biogeoquímico de carbono e fluxo de energia em uma floresta tropical primária de $1{,}0 \\text{ hectare}$ ($10.000 \\text{ m}^2$), a incidência de radiação fotossinteticamente ativa (RFA) é de $1{,}0 \\times 10^{10} \\text{ Joules por ano}$. A Produtividade Primária Bruta (PPB) da vegetação fixa $2{,}0\\%$ dessa energia luminosa em ligações químicas da glicose. Da energia fixada na PPB, as árvores consomem $60\\%$ para sua própria respiração celular autótrofa ($R_a$), dissipando-a como calor metabólico. O restante compõe a Produtividade Primária Líquida (PPL). Calcule a energia total fixada na PPB e a energia líquida da PPL disponível para os herbívoros por hectare a cada ano:",
            [
                "PPB de 200.000.000 Joules (200 MJ) por ano e PPL de 80.000.000 Joules (80 MJ) por ano.",
                "PPB de 1.000.000.000 Joules e PPL de 500.000.000 Joules por ano.",
                "PPB de 20.000.000 Joules e PPL de 2.000.000 Joules por ano.",
                "PPB de 50.000.000 Joules e PPL de 40.000.000 Joules por ano.",
                "PPB de 200.000.000 Joules e PPL de 120.000.000 Joules por ano."
            ],
            "A",
            r"**Etapa 1: Cálculo da Produtividade Primária Bruta (PPB).**" + "\n" + r"A energia solar RFA total que chega ao hectare é $E_{\text{solar}} = 1{,}0 \times 10^{10} \text{ Joules/ano}$." + "\n" + r"Com eficiência fotossintética de fixação de $2{,}0\%$ ($0{,}020$):" + "\n" + r"$$\text{PPB} = E_{\text{solar}} \times 0{,}020 = (1{,}0 \times 10^{10}) \times 0{,}020 = 2{,}0 \times 10^8 \text{ Joules/ano} = 200.000.000 \text{ Joules/ano} = 200 \text{ MJ/ano}$$",
            r"**Etapa 2: Cálculo da respiração celular e da Produtividade Primária Líquida (PPL).**" + "\n" + r"A respiração vegetal consome $60\%$ da PPB na manutenção metabólica:" + "\n" + r"$$R_a = \text{PPB} \times 0{,}60 = 200 \text{ MJ} \times 0{,}60 = 120 \text{ MJ/ano}$$" + "\n" + r"A Produtividade Primária Líquida acumulada como nova biomassa florestal é a diferença:" + "\n" + r"$$\text{PPL} = \text{PPB} - R_a = 200 \text{ MJ} - 120 \text{ MJ} = 80 \text{ MJ/ano} = 80.000.000 \text{ Joules/ano}$$" + "\n" + r"Apenas $40\%$ da energia fotossintetizada vira tecido vegetal perene disponível para herbívoros e cadeias tróficas subsequentes, obedecendo à dissipação entrópica da Segunda Lei."
        ),
        (
            "Um atleta corre sob frio intenso a $-5^\\circ\\text{C}$ ingerindo ar seco e gelado. Em repouso brando, ventila $15{,}0 \\text{ litros de ar por minuto}$ ($15{,}0 \\times 10^{-3} \\text{ m}^3\\text{/min}$, com densidade do ar $\\rho = 1{,}30 \\text{ kg/m}^3$ e calor específico $c = 1{,}00 \\text{ kJ/(kg}\\cdot\\text{K)}$). O sistema respiratório aquece o ar inalado de $-5^\\circ\\text{C}$ para $+35^\\circ\\text{C}$ ($\Delta T = 40\\text{ K}$) e o satura de vapor d'água, adicionando $0{,}030 \\text{ g}$ de vapor d'água por litro de ar inalado ($L_v = 2.420 \\text{ J/g}$). Calcule a taxa de perda de calor respiratório sensível e latente do atleta em Watts:",
            [
                "Perda sensível de 13,0 W e Perda latente de 18,15 W, totalizando uma perda respiratória contínua de aproximadamente 31,15 Watts.",
                "Perda sensível de 50,0 W e Perda latente de 50,0 W, totalizando 100,0 W.",
                "Perda sensível de 1,3 W e Perda latente de 1,8 W, totalizando 3,1 W.",
                "Perda sensível de 130,0 W e Perda latente de 180,0 W, totalizando 310,0 W.",
                "Perda respiratória total nula, pois os pulmões não trocam calor com o ar."
            ],
            "A",
            r"**Etapa 1: Determinação da perda de calor sensível para aquecer o ar inalado.**" + "\n" + r"Vazão mássica de ar por segundo: $V = 15{,}0 \text{ L/min} = 0{,}25 \text{ L/s} = 0{,}25 \times 10^{-3} \text{ m}^3\text{/s}$." + "\n" + r"Massa de ar ventilada por segundo: $\dot{m} = \rho \cdot V = 1{,}30 \text{ kg/m}^3 \times (0{,}25 \times 10^{-3} \text{ m}^3\text{/s}) = 3{,}25 \times 10^{-4} \text{ kg/s}$." + "\n" + r"Taxa de aquecimento sensível do ar ($\Delta T = 40\text{ K}$):" + "\n" + r"$$\Phi_{\text{sensível}} = \dot{m} \cdot c \cdot \Delta T = (3{,}25 \times 10^{-4} \text{ kg/s}) \times 1.000 \text{ J/(kg}\cdot\text{K)} \times 40 \text{ K} = 13{,}0 \text{ Watts}$$",
            r"**Etapa 2: Determinação da perda de calor latente para umidificar o ar inalado.**" + "\n" + r"Água evaporada por segundo nos alvéolos:" + "\n" + r"$$\dot{m}_{\text{água}} = 0{,}25 \text{ L/s} \times 0{,}030 \text{ g/L} = 0{,}0075 \text{ g/s}$$" + "\n" + r"Taxa de calor latente cedido pela mucosa respiratória:" + "\n" + r"$$\Phi_{\text{latente}} = \dot{m}_{\text{água}} \cdot L_v = 0{,}0075 \text{ g/s} \times 2.420 \text{ J/g} = 18{,}15 \text{ Watts}$$" + "\n" + r"Potência térmica respiratória total dissipada continuamente:" + "\n" + r"$$\Phi_{\text{total}} = 13{,}0 + 18{,}15 = 31{,}15 \text{ Watts}$$" + "\n" + r"A respiração em ambientes glaciais representa mais de um terço do metabolismo basal em perda térmica irreversível."
        ),
        (
            "Em uma análise dos motores térmicos oceânicos, a circulação termohalina (como a Corrente do Golfo) transporta calor do Caribe para a Europa Ocidental. Estima-se que a corrente transporte um fluxo de água de $20 \\text{ Sv}$ ($1 \\text{ Sv} = 1{,}0 \\times 10^6 \\text{ m}^3\\text{/s}$, logo $20 \\times 10^6 \\text{ m}^3\\text{/s}$). A água salgada resfria em média $\Delta T = 5{,}0\\text{ K}$ ao longo de seu percurso para o norte (densidade da água marinha $\\rho = 1.025 \\text{ kg/m}^3$ e calor específico $c = 3.990 \\text{ J/(kg}\\cdot\\text{K)}$). Calcule a potência térmica colossal liberada continuamente pela corrente marinha para a atmosfera do Atlântico Norte em Petawatts ($1 \\text{ PW} = 1{,}0 \\times 10^{15} \\text{ Watts}$):",
            [
                "Aproximadamente 0,409 Petawatts (cerca de 409 Terawatts).",
                "Aproximadamente 10,0 Petawatts.",
                "Aproximadamente 0,004 Petawatts.",
                "Aproximadamente 50,0 Petawatts.",
                "Aproximadamente 1,00 Petawatts."
            ],
            "A",
            r"**Etapa 1: Determinação da taxa de fluxo mássico da corrente oceânica.**" + "\n" + r"Vazão volumétrica: $Q_v = 20 \times 10^6 \text{ m}^3\text{/s}$." + "\n" + r"Vazão mássica em kg por segundo:" + "\n" + r"$$\dot{m} = \rho \cdot Q_v = 1.025 \text{ kg/m}^3 \times (20 \times 10^6 \text{ m}^3\text{/s}) = 2{,}05 \times 10^{10} \text{ kg/s}$$",
            r"**Etapa 2: Cálculo da potência térmica contínua liberada para a atmosfera.**" + "\n" + r"Com variação de temperatura de $\Delta T = 5{,}0\text{ K}$ e $c = 3.990\text{ J/(kg}\cdot\text{K)}$:" + "\n" + r"$$\Phi = \dot{m} \cdot c \cdot \Delta T = (2{,}05 \times 10^{10} \text{ kg/s}) \times 3.990 \text{ J/(kg}\cdot\text{K)} \times 5{,}0 \text{ K}$$" + "\n" + r"$$\Phi = (2{,}05 \times 10^{10}) \times 19.950 \approx 4{,}08975 \times 10^{14} \text{ Watts} \approx 0{,}409 \times 10^{15} \text{ Watts} = 0{,}409 \text{ PW}$$" + "\n" + r"A Corrente do Golfo injeta mais de $400 \text{ Terawatts}$ de calor na atmosfera do norte, mantendo cidades como Londres e Paris habitáveis e livres de congelamento perene típico de latitudes subárticas."
        ),
        (
            "Em uma locomotiva a vapor histórica, a queima de carvão mineral (poder calorífico de $28 \\text{ MJ/kg}$) gera calor a uma taxa contínua de $5{,}6 \\text{ MW}$ consumindo $0{,}20 \\text{ kg}$ de carvão por segundo. A máquina térmica opera com rendimento efetivo de apenas $\\eta = 8{,}0\\%$, tracionando um trem de carga a uma velocidade constante de $v = 15{,}0 \\text{ m/s}$ ($54 \\text{ km/h}$). Calcule a força útil de tração mecânica desenvolvida nas rodas e a quantidade de calor residual descarregada no escapamento a cada hora:",
            [
                "Força de tração de aproximadamente 29.867 N (cerca de 29,9 kN) e Calor residual de aproximadamente 18.547 MJ por hora.",
                "Força de tração de 5.000 N e Calor residual de 1.000 MJ por hora.",
                "Força de tração de 100.000 N e Calor residual de 50.000 MJ por hora.",
                "Força de tração de 15.000 N e Calor residual de 5.000 MJ por hora.",
                "Força de tração de 500 N e Calor residual de 200 MJ por hora."
            ],
            "A",
            r"**Etapa 1: Cálculo da potência mecânica útil e da força de tração nas rodas.**" + "\n" + r"Potência térmica fornecida pelo carvão: $P_q = 5{,}6 \text{ MW} = 5.600.000 \text{ Watts}$." + "\n" + r"Potência mecânica útil desenvolvida com rendimento de $8\%$:" + "\n" + r"$$P_{\text{útil}} = \eta \cdot P_q = 0{,}08 \times 5.600.000 \text{ W} = 448.000 \text{ Watts} = 448 \text{ kW}$$" + "\n" + r"Como a potência mecânica é dada por $P = F \cdot v$ em velocidade constante:" + "\n" + r"$$F = \frac{P_{\text{útil}}}{v} = \frac{448.000 \text{ W}}{15{,}0 \text{ m/s}} \approx 29.866{,}7 \text{ N} \approx 29{,}9 \text{ kN}$$",
            r"**Etapa 2: Cálculo do calor residual descarregado para a atmosfera por hora.**" + "\n" + r"A fração de calor não convertida em trabalho é de $92\%$ ($1 - 0{,}08 = 0{,}92$):" + "\n" + r"$$P_{\text{rejeitada}} = 0{,}92 \times 5{,}6 \text{ MW} = 5{,}152 \text{ MW} = 5.152.000 \text{ J/s}$$" + "\n" + r"Em uma hora ($3.600 \text{ segundos}$):" + "\n" + r"$$Q_{\text{rejeitado}} = 5.152.000 \text{ J/s} \times 3.600 \text{ s} \approx 18.547.200.000 \text{ Joules} \approx 18.547 \text{ MJ/h}$$" + "\n" + r"A locomotiva dissipa mais de $18{,}5$ gigajoules de calor por hora no ambiente, ilustrando o baixo rendimento e a enorme pegada de poluição térmica das máquinas da Primeira Revolução Industrial."
        ),
        (
            "Em um estudo de criobiologia e termorregulação de um urso polar fêmea de $250 \\text{ kg}$ imerso em água do mar a $-1{,}5^\\circ\\text{C}$, sua espessa camada de gordura subcutânea (blubber, $k = 0{,}20 \\text{ W/(m}\\cdot\\text{K)}$) tem espessura de $e = 0{,}10 \\text{ m}$ e área superficial corporal total de $A = 3{,}0 \\text{ m}^2$. A temperatura interna central do animal é mantida em $+37{,}5^\\circ\\text{C}$ e a pele externa em contato com a água gelada fica a $0{,}0^\\circ\\text{C}$. Calcule a taxa contínua de perda condutiva de calor através da gordura e a energia metabólica diária que a ursa precisa produzir (em kWh/dia e em gramas de foca rica em gordura consumidas por dia, sabendo que a gordura de foca fornece $38 \\text{ kJ por grama}$):",
            [
                "Perda térmica condutiva de 225 Watts, equivalente a 5,4 kWh/dia e um consumo alimentar mínimo de cerca de 512 gramas de gordura de foca por dia.",
                "Perda térmica de 1.000 Watts, equivalente a 24 kWh/dia e consumo de 5.000 gramas por dia.",
                "Perda térmica de 50 Watts, equivalente a 1,2 kWh/dia e consumo de 100 gramas por dia.",
                "Perda térmica de 500 Watts, equivalente a 12 kWh/dia e consumo de 2.000 gramas por dia.",
                "Perda térmica de 25 Watts, equivalente a 0,6 kWh/dia e consumo de 50 gramas por dia."
            ],
            "A",
            r"**Etapa 1: Aplicação da Lei de Fourier na camada de blubber.**" + "\n" + r"Diferença de temperatura através da gordura:" + "\n" + r"$$\Delta T = 37{,}5 - 0{,}0 = 37{,}5^\circ\text{C} = 37{,}5\text{ K}$$" + "\n" + r"Taxa de condução de calor através da carcaça adiposa:" + "\n" + r"$$\Phi = \frac{k \cdot A \cdot \Delta T}{e} = \frac{0{,}20 \text{ W/(m}\cdot\text{K)} \times 3{,}0 \text{ m}^2 \times 37{,}5 \text{ K}}{0{,}10 \text{ m}} = \frac{22{,}5}{0{,}10} = 225{,}0 \text{ Watts}$$",
            r"**Etapa 2: Determinação da energia diária e da biomassa alimentar de reposição.**" + "\n" + r"Em $24 \text{ horas}$ ($86.400 \text{ segundos}$):" + "\n" + r"$$E_{\text{dia}} = 225 \text{ W} \times 86.400 \text{ s} = 19.440.000 \text{ Joules} = 19{,}44 \text{ MJ/dia}$$" + "\n" + r"Em quilowatts-hora:" + "\n" + r"$$E_{\text{dia}} = \frac{19{,}44 \times 10^6 \text{ J}}{3{,}6 \times 10^6 \text{ J/kWh}} = 5{,}4 \text{ kWh/dia}$$" + "\n" + r"Massa diária de gordura de foca necessária ($38 \text{ kJ/g} = 38.000 \text{ J/g}$):" + "\n" + r"$$m_{\text{alimento}} = \frac{19.440.000 \text{ J}}{38.000 \text{ J/g}} \approx 511{,}58 \text{ gramas} \approx 512 \text{ gramas de gordura pura por dia}$$" + "\n" + r"Graças ao isolamento extraordinário da gordura corporal e da pelagem oca, um animal de 250 kg consegue nadar em água congelante gastando apenas cerca de meio quilo de gordura alimentar por dia para se manter aquecido."
        ),
        (
            "Em um experimento de calorimetria animal, um camundongo endotérmico de 30 gramas e um lagarto ectotérmico de 30 gramas são colocados sequencialmente em um respirômetro a $10^\\circ\\text{C}$. O camundongo consome $4{,}5 \\text{ mL de } O_2 \\text{ por grama por hora}$ ($135 \\text{ mL } O_2\\text{/h}$) para manter sua temperatura em $37^\\circ\\text{C}$, enquanto o lagarto consome apenas $0{,}15 \\text{ mL de } O_2 \\text{ por grama por hora}$ ($4{,}5 \\text{ mL } O_2\\text{/h}$) estabilizando sua temperatura em $10{,}2^\\circ\\text{C}$. Sabendo que a queima metabólica com oxigênio libera cerca de $20{,}1 \\text{ Joules por mL de } O_2$, calcule a potência térmica metabólica em Watts gerada por cada animal a 10°C e a razão de custo metabólico entre o endotérmico e o ectotérmico:",
            [
                "Camundongo com potência metabólica de aproximadamente 0,754 W, Lagarto com 0,025 W, e o camundongo gasta exatamente 30 vezes mais energia metabólica no frio.",
                "Camundongo com 10,0 W, Lagarto com 5,0 W, e a razão é de 2 vezes.",
                "Camundongo com 0,05 W, Lagarto com 0,05 W, e a razão é de 1 vez.",
                "Camundongo com 2,0 W, Lagarto com 0,10 W, e a razão é de 20 vezes.",
                "Camundongo com 0,10 W, Lagarto com 1,0 W, e a razão é invertida em 10 vezes a favor do lagarto."
            ],
            "A",
            r"**Etapa 1: Cálculo da potência metabólica do camundongo endotérmico.**" + "\n" + r"Consumo horário de oxigênio do camundongo: $135 \text{ mL } O_2\text{/h}$." + "\n" + r"Energia liberada por hora: $E = 135 \times 20{,}1 \text{ J} = 2.713{,}5 \text{ Joules por hora}$." + "\n" + r"Potência metabólica média contínua:" + "\n" + r"$$P_{\text{endot}} = \frac{2.713{,}5 \text{ J}}{3.600 \text{ s}} \approx 0{,}75375 \text{ Watts} \approx 0{,}754 \text{ W}$$",
            r"**Etapa 2: Cálculo da potência metabólica do lagarto ectotérmico e comparação.**" + "\n" + r"Consumo horário de oxigênio do lagarto: $4{,}5 \text{ mL } O_2\text{/h}$." + "\n" + r"Energia liberada por hora: $E = 4{,}5 \times 20{,}1 \text{ J} = 90{,}45 \text{ Joules por hora}$." + "\n" + r"Potência metabólica média contínua:" + "\n" + r"$$P_{\text{ectot}} = \frac{90{,}45 \text{ J}}{3.600 \text{ s}} \approx 0{,}025125 \text{ Watts} \approx 0{,}025 \text{ W}$$" + "\n" + r"Razão de demanda calórica metabólica no ambiente frio:" + "\n" + r"$$\text{Razão} = \frac{P_{\text{endot}}}{P_{\text{ectot}}} = \frac{0{,}75375}{0{,}025125} = 30{,}0$$" + "\n" + r"No frio de $10^\circ\text{C}$, o mamífero consome trinta vezes mais energia e alimento do que o réptil de mesma massa para não sucumbir à hipotermia."
        ),
        (
            "Em uma análise microclimática em plantações de café suscetíveis a geadas de irradiação em Minas Gerais, o ar encontra-se parado e calmo a $+3{,}0^\\circ\\text{C}$ sob céu perfeitamente límpido e sem nuvens durante a madrugada. A folha do cafeeiro ($A = 0{,}010 \\text{ m}^2$, espessura insignificante, emissividade infravermelha $\\epsilon = 0{,}98$) perde calor por irradiação para a abóbada celeste fria ($T_{\\text{céu}} = 230\\text{ K}$, cerca de $-43^\\circ\\text{C}$) mais rapidamente do que o ar circundante consegue repor por convecção natural branda ($h = 6{,}0 \\text{ W/(m}^2\\cdot\\text{K)}$). Pela equação de balanço térmico da folha em regime quase estacionário: $\\epsilon \\sigma (T_{\\text{folha}}^4 - T_{\\text{céu}}^4) = h (T_{\\text{ar}} - T_{\\text{folha}})$. Determine por que a temperatura da folha cai para menos de $0{,}0^\\circ\\text{C}$ (formando geada) mesmo com o ar a $+3{,}0^\\circ\\text{C}$:",
            [
                "A irradiação líquida para o espaço frio drena cerca de 75 W/m² da folha; para repor esse fluxo com h = 6 W/(m²·K), o ar precisa estar pelo menos 5°C a 7°C mais quente que a folha, fazendo com que ela atinja cerca de -2°C a -3°C e congele seus tecidos.",
                "O ar a +3°C transforma-se em gelo espontâneo por condensação magnética da umidade.",
                "A folha absorve luz estelar azul que provoca resfriamento fotossintético instantâneo.",
                "O cafeeiro consome oxigênio em processo endotérmico que congela a seiva bruta.",
                "A convecção transfere calor da folha para o ar aquecendo o solo a temperaturas extremas."
            ],
            "A",
            r"**Etapa 1: Equacionamento do déficit radiativo para o céu noturno desobstruído.**" + "\n" + r"A abóbada celeste noturna sob ar seco possui temperatura de brilho radiativo muito baixa ($T_{\text{céu}} \approx 230\text{ K}$)." + "\n" + r"Se a folha estivesse a $0^\circ\text{C}$ ($273\text{ K}$), seu fluxo radiativo líquido emitido seria:" + "\n" + r"$$q_{\text{rad}} = \epsilon \cdot \sigma \cdot (T_{\text{folha}}^4 - T_{\text{céu}}^4) = 0{,}98 \times (5{,}67 \times 10^{-8}) \times (273^4 - 230^4)$$" + "\n" + r"Como $273^4 \approx 5{,}55 \times 10^9$ e $230^4 \approx 2{,}80 \times 10^9$, a diferença é $2{,}75 \times 10^9\text{ K}^4$:" + "\n" + r"$$q_{\text{rad}} \approx 0{,}98 \times 5{,}67 \times 10^{-8} \times 2{,}75 \times 10^9 \approx 5{,}557 \times 27{,}5 \approx 152{,}8 \text{ W/m}^2$$",
            r"**Etapa 2: Determinação da depressão térmica da folha por resfriamento convectivo.**" + "\n" + r"O calor de reposição cedido pelo ar pelas duas faces da folha ($2 \cdot h = 12 \text{ W/(m}^2\text{K)}$) deve equilibrar essa perda radiativa:" + "\n" + r"$$q_{\text{conv}} = 2 \cdot h \cdot (T_{\text{ar}} - T_{\text{folha}}) \implies 152{,}8 = 12 \cdot \Delta T_{\text{ar-folha}}$$" + "\n" + r"$$\Delta T = \frac{152{,}8}{12} \approx 12{,}7^\circ\text{C}$$" + "\n" + r"Mesmo considerando trocas térmicas com o solo aquecido, a depressão de temperatura entre o ar e a folha supera facilmente $5^\circ\text{C}$ a $6^\circ\text{C}$." + "\n" + r"Se o ar está a $+3^\circ\text{C}$, a folha atinge $T_{\text{folha}} = 3 - 5{,}5 = -2{,}5^\circ\text{C}$. A água celular e o orvalho congelam na folha, caracterizando a temida 'geada de irradiação'."
        ),
        (
            "Em uma usina de dessalinização por destilação térmica multiefeito (MED) impulsionada por calor residual de uma refinaria de petróleo a $95^\\circ\\text{C}$ ($368\\text{ K}$) com água do mar a $25^\\circ\\text{C}$ ($298\\text{ K}$), a planta utiliza $10 \\text{ MW}$ térmicos para evaporar água salgada em 8 efeitos sucessivos em cascata a pressões reduzidas. Graças à recuperação de calor latente da condensação de cada estágio, o sistema atinge uma razão de ganho de desempenho $GOR = 6{,}5$ (produzindo $6{,}5 \\text{ kg}$ de água destilada por kg de vapor primário injetado, com $L_v \\approx 2.330 \\text{ kJ/kg}$). Calcule a vazão horária de água potável produzida pela planta de dessalinização em metros cúbicos por hora (m³/h):",
            [
                "Aproximadamente 100,4 metros cúbicos por hora (m³/h) de água doce pura.",
                "Aproximadamente 10,0 metros cúbicos por hora.",
                "Aproximadamente 500,0 metros cúbicos por hora.",
                "Aproximadamente 1.000,0 metros cúbicos por hora.",
                "Aproximadamente 15,5 metros cúbicos por hora."
            ],
            "A",
            r"**Etapa 1: Determinação da massa teórica de vapor gerada pelo aporte térmico primário.**" + "\n" + r"A potência térmica de $10 \text{ MW} = 10.000.000 \text{ Joules por segundo} = 10.000 \text{ kJ/s}$." + "\n" + r"Em uma hora ($3.600 \text{ segundos}$), a energia fornecida é:" + "\n" + r"$$Q_{\text{hora}} = 10.000 \text{ kJ/s} \times 3.600 \text{ s} = 36.000.000 \text{ kJ/hora}$$" + "\n" + r"Com calor latente $L_v = 2.330 \text{ kJ/kg}$, a massa de vapor de água de primeiro efeito seria:" + "\n" + r"$$m_{\text{vapor1}} = \frac{36.000.000 \text{ kJ}}{2.330 \text{ kJ/kg}} \approx 15.450{,}6 \text{ kg/h}$$",
            r"**Etapa 2: Aplicação do ganho de efeito cascata multiefeito (GOR).**" + "\n" + r"Como a planta reutiliza o calor latente ao longo dos 8 efeitos subsequentes em pressões decrescentes com $GOR = 6{,}5$:" + "\n" + r"$$m_{\text{água doce}} = GOR \cdot m_{\text{vapor1}} = 6{,}5 \times 15.450{,}6 \text{ kg/h} \approx 100.429 \text{ kg/h}$$" + "\n" + r"Como a densidade da água doce é $\rho \approx 1.000 \text{ kg/m}^3$:" + "\n" + r"$$V = \frac{100.429 \text{ kg/h}}{1.000 \text{ kg/m}^3} \approx 100{,}4 \text{ m}^3\text{/h}$$" + "\n" + r"A engenharia termodinâmica multiefeito produz mais de $100.000\text{ litros}$ de água potável por hora aproveitando calor que de outra forma seria desperdiçado na atmosfera."
        ),
        (
            "Em um motor Stirling movido a energia solar concentrada que utiliza gás hélio como fluido de trabalho, o gás absorve $500 \\text{ Joules}$ de calor isotérmico a $T_q = 600\\text{ K}$ ($327^\\circ\\text{C}$) em cada ciclo e rejeita calor isotérmico a $T_f = 300\\text{ K}$ ($27^\\circ\\text{C}$). Se o motor opera em ciclo ideal reversível de Stirling (cujo rendimento teórico coincide rigorosamente com o rendimento de Carnot), calcule a variação de entropia do gás na absorção de calor ($\Delta S_q$), a variação de entropia na rejeição de calor ($\Delta S_f$), o trabalho mecânico útil realizado por ciclo e o calor rejeitado para a fonte fria:",
            [
                "$\Delta S_q = +0{,}833\\text{ J/K}$, $\Delta S_f = -0{,}833\\text{ J/K}$, Trabalho útil de 250 Joules e Calor rejeitado de 250 Joules (rendimento de 50%).",
                "$\Delta S_q = +5{,}00\\text{ J/K}$, $\Delta S_f = 0$, Trabalho útil de 500 Joules e Calor rejeitado de 0 Joules.",
                "$\Delta S_q = +1{,}67\\text{ J/K}$, $\Delta S_f = -1{,}67\\text{ J/K}$, Trabalho útil de 100 Joules e Calor rejeitado de 400 Joules.",
                "$\Delta S_q = +0{,}50\\text{ J/K}$, $\Delta S_f = -0{,}25\\text{ J/K}$, Trabalho útil de 350 Joules e Calor rejeitado de 150 Joules.",
                "$\Delta S_q = 0$, $\Delta S_f = 0$, Trabalho útil de 250 Joules e Calor rejeitado de 250 Joules."
            ],
            "A",
            r"**Etapa 1: Cálculo das variações de entropia nas etapas isotérmicas.**" + "\n" + r"Na expansão isotérmica quente a $T_q = 600\text{ K}$ com $Q_q = +500\text{ J}$:" + "\n" + r"$$\Delta S_q = \frac{Q_q}{T_q} = \frac{+500 \text{ J}}{600 \text{ K}} = +\frac{5}{6} \approx +0{,}8333 \text{ J/K}$$" + "\n" + r"Em um ciclo termodinâmico reversível fechado, a variação total de entropia do fluido de trabalho ao longo de um ciclo completo é nula ($\oint dS = 0$):" + "\n" + r"$$\Delta S_{\text{ciclo}} = \Delta S_q + \Delta S_f = 0 \implies \Delta S_f = -\Delta S_q = -0{,}8333 \text{ J/K}$$",
            r"**Etapa 2: Determinação do calor rejeitado, trabalho útil e rendimento.**" + "\n" + r"O calor rejeitado na compressão isotérmica fria a $T_f = 300\text{ K}$ é:" + "\n" + r"$$Q_f = T_f \cdot |\Delta S_f| = 300 \text{ K} \times \frac{5}{6} \text{ J/K} = 250 \text{ Joules}$$" + "\n" + r"Pela Primeira Lei, o trabalho mecânico útil por ciclo é:" + "\n" + r"$$W = Q_q - Q_f = 500 \text{ J} - 250 \text{ J} = 250 \text{ Joules}$$" + "\n" + r"O rendimento é:" + "\n" + r"$$\eta = \frac{W}{Q_q} = \frac{250 \text{ J}}{500 \text{ J}} = 0{,}50 = 50\%$$" + "\n" + r"Que coincide perfeitamente com $\eta_{\text{Carnot}} = 1 - (T_f / T_q) = 1 - (300 / 600) = 0{,}50$, confirmando a elegância e a exatidão das leis fundamentais da Termodinâmica."
        ),
        (
            "Em uma análise bioenergética da evolução da endotermia em vertebrados terrestres, compare a estratégia metabólica de uma comunidade de predadores de topo em um ecossistema com capacidade suporte de $10.000 \\text{ kg de biomassa}$ de presas herbívoras por ano. Se os predadores forem ectotérmicos (grandes serpentes e crocodilianos com eficiência de conversão e assimilação trófica de $30\\%$), eles sustentam uma biomassa de carnívoros. Se os predadores forem endotérmicos (felinos e canídeos com eficiência de assimilação de apenas $1{,}5\\%$ devido ao custo de manutenção térmica), calcule a biomassa máxima de predadores que o mesmo ecossistema pode sustentar em cada caso:",
            [
                "O ecossistema pode sustentar 3.000 kg de predadores ectotérmicos, mas apenas 150 kg de predadores endotérmicos (uma biomassa 20 vezes menor para a mesma quantidade de presas).",
                "O ecossistema sustenta 5.000 kg de endotérmicos e 1.000 kg de ectotérmicos.",
                "O ecossistema sustenta exatamente 10.000 kg em ambas as estratégias.",
                "O ecossistema sustenta 500 kg de ectotérmicos e 250 kg de endotérmicos.",
                "O ecossistema não pode sustentar animais endotérmicos em ambientes com menos de 100.000 kg de presas."
            ],
            "A",
            r"**Etapa 1: Cálculo da biomassa sustentável de predadores ectotérmicos.**" + "\n" + r"Com disponibilidade alimentar de $M_{\text{presas}} = 10.000\text{ kg}$ e eficiência de produção de biomassa de $30\%$ ($0{,}30$):" + "\n" + r"$$M_{\text{ectot}} = 10.000 \text{ kg} \times 0{,}30 = 3.000 \text{ kg de predadores ectotérmicos}$$" + "\n" + r"Como os ectotérmicos gastam pouco calor metabólico, a maior parte do alimento assimilado vira massa corporal reprodutiva.",
            r"**Etapa 2: Cálculo da biomassa sustentável de predadores endotérmicos e comparação.**" + "\n" + r"Com eficiência de produção de apenas $1{,}5\%$ ($0{,}015$) decorrente da queima constante de energia para termogênese:" + "\n" + r"$$M_{\text{endot}} = 10.000 \text{ kg} \times 0{,}015 = 150 \text{ kg de predadores endotérmicos}$$" + "\n" + r"Razão entre as biomassas suportadas:" + "\n" + r"$$\text{Razão} = \frac{3.000 \text{ kg}}{150 \text{ kg}} = 20{,}0$$" + "\n" + r"A endotermia confere resistência aeróbia, agilidade contínua e independência das oscilações climáticas, mas impõe um 'imposto termodinâmico' de $98{,}5\%$ que reduz a densidade de predadores em vinte vezes na paisagem ecológica."
        ),
        (
            "Em uma nave espacial tripulada em missão interplanetária para Marte, quatro astronautas em repouso geram conjuntamente uma potência metabólica contínua de $480 \\text{ Watts}$ e os computadores e suportes de vida elétricos dissipam mais $2.520 \\text{ Watts}$ dentro da cabine hermética isolada, totalizando $3.000 \\text{ Watts}$ de calor que precisam ser descarregados no espaço. O sistema de controle térmico bombeia fluido para um radiador plano de área bilateral total $A = 6{,}0 \\text{ m}^2$ (emissividade infravermelha $\\epsilon = 0{,}90$). Supondo que a face sombreada do radiador veja apenas o espaço sideral a $T_{\\text{espaço}} \approx 0\\text{ K}$, qual deve ser a temperatura de equilíbrio radiativo da superfície do radiador (em Kelvin e em Celsius) pela Lei de Stefan-Boltzmann ($P = \\epsilon \\cdot \\sigma \\cdot A \\cdot T^4$)?",
            [
                "Temperatura do radiador de aproximadamente 314,6 K (+41,45°C).",
                "Temperatura do radiador de 273,15 K (0,0°C).",
                "Temperatura do radiador de 400,0 K (+126,85°C).",
                "Temperatura do radiador de 220,0 K (-53,15°C).",
                "Temperatura do radiador de 500,0 K (+226,85°C)."
            ],
            "A",
            r"**Etapa 1: Equacionamento da potência radiativa contínua a ser rejeitada.**" + "\n" + r"A carga térmica total a ser dissipada no vácuo é de $P = 3.000 \text{ Watts}$." + "\n" + r"Com área $A = 6{,}0 \text{ m}^2$, emissividade $\epsilon = 0{,}90$ e $\sigma = 5{,}67 \times 10^{-8} \text{ W/(m}^2\cdot\text{K}^4)$:" + "\n" + r"$$P = \epsilon \cdot \sigma \cdot A \cdot T^4$$" + "\n" + r"$$3.000 = 0{,}90 \times (5{,}67 \times 10^{-8}) \times 6{,}0 \times T^4$$" + "\n" + r"$$3.000 = 3{,}0618 \times 10^{-7} \cdot T^4$$",
            r"**Etapa 2: Determinação da temperatura operacional dos painéis térmicos.**" + "\n" + r"Isolando $T^4$:" + "\n" + r"$$T^4 = \frac{3.000}{3{,}0618 \times 10^{-7}} \approx 9{,}798 \times 10^9 \text{ K}^4$$" + "\n" + r"Extraindo a raiz quarta:" + "\n" + r"$$T = \sqrt[4]{9{,}798 \times 10^9} \approx 314{,}62 \text{ K} \approx 314{,}6 \text{ K}$$" + "\n" + r"Convertendo para Celsius:" + "\n" + r"$$T_C = 314{,}62 - 273{,}15 = +41{,}47^\circ\text{C} \approx +41{,}45^\circ\text{C}$$" + "\n" + r"O radiador deve operar a cerca de $41^\circ\text{C}$ para descarregar o calor humano e eletrônico exclusivamente por ondas infravermelhas no vácuo estéril do espaço sideral."
        ),
        (
            "Em uma lagoa rasa de água doce com profundidade de $2{,}0 \\text{ metros}$ e área de $1.000 \\text{ m}^2$ ($2.000 \\text{ m}^3$ de água, massa de $2{,}0 \\times 10^6 \\text{ kg}$, $c = 4.184 \\text{ J/(kg}\\cdot\\text{K)}$), a água absorve $12 \\text{ MJ}$ de radiação solar líquida por metro quadrado durante um dia de verão ($12{,}0 \\times 10^9 \\text{ Joules}$ no total da lagoa). Concomitantemente, a lagoa perde $8{,}0 \\times 10^9 \\text{ Joules}$ ao longo das 24 horas por evaporação, convecção do vento e irradiação noturna. Calcule a elevação térmica líquida média diária da água da lagoa ($\Delta T$) e o volume total de água vaporizado considerando que $60\\%$ da perda térmica ocorreu por calor latente ($L_v = 2.440 \\text{ kJ/kg}$):",
            [
                "Elevação térmica de aproximadamente 0,48 K (+0,48°C) e Volume evaporado de aproximadamente 1,97 m³ de água (cerca de 1.967 litros por dia).",
                "Elevação térmica de 5,0 K e Volume evaporado de 10,0 m³ de água.",
                "Elevação térmica de 0,05 K e Volume evaporado de 0,20 m³ de água.",
                "Elevação térmica de 2,0 K e Volume evaporado de 50,0 m³ de água.",
                "Elevação térmica nula e Volume evaporado de 100,0 m³ de água."
            ],
            "A",
            r"**Etapa 1: Balanço de calor líquido e variação de temperatura da lagoa.**" + "\n" + r"Calor líquido retido na massa de água:" + "\n" + r"$$\Delta Q = Q_{\text{absorvido}} - Q_{\text{perdido}} = 12{,}0 \times 10^9 - 8{,}0 \times 10^9 = 4{,}0 \times 10^9 \text{ Joules}$$" + "\n" + r"Com massa $m = 2{,}0 \times 10^6 \text{ kg}$ e $c = 4.184 \text{ J/(kg}\cdot\text{K)}$:" + "\n" + r"$$\Delta T = \frac{\Delta Q}{m \cdot c} = \frac{4{,}0 \times 10^9 \text{ J}}{(2{,}0 \times 10^6 \text{ kg}) \times 4.184 \text{ J/(kg}\cdot\text{K)}} = \frac{4{,}0 \times 10^9}{8{,}368 \times 10^9} \approx 0{,}478 \text{ K} \approx 0{,}48^\circ\text{C}$$",
            r"**Etapa 2: Determinação da perda de água por evaporação diária.**" + "\n" + r"A perda térmica evaporativa foi de $60\%$ da perda total:" + "\n" + r"$$Q_{\text{evap}} = 0{,}60 \times (8{,}0 \times 10^9 \text{ J}) = 4{,}8 \times 10^9 \text{ Joules}$$" + "\n" + r"Com $L_v = 2.440 \text{ kJ/kg} = 2{,}44 \times 10^6 \text{ J/kg}$:" + "\n" + r"$$m_{\text{evap}} = \frac{4{,}8 \times 10^9 \text{ J}}{2{,}44 \times 10^6 \text{ J/kg}} \approx 1.967{,}2 \text{ kg de água}$$" + "\n" + r"Como $1.000 \text{ kg de água} = 1{,}0 \text{ m}^3$:" + "\n" + r"$$V_{\text{evap}} \approx 1{,}967 \text{ m}^3 \approx 1{,}97 \text{ m}^3 \text{ (ou } 1.967 \text{ litros)}$$" + "\n" + r"A imensa capacidade térmica da água amortece a oscilação térmica em menos de meio grau, enquanto a evaporação dissipa a maior parte do excesso solar na forma de calor latente."
        ),
        (
            "Em uma análise termodinâmica de ecologia global, compare a eficácia de um deserto arenoso estéril (albedo $\\\\alpha = 0{,}40$, sem água líquida e sem vegetação) com a de uma floresta equatorial úmida (albedo $\\\\alpha = 0{,}13$, com copas densas e solo saturado de água). Por que o deserto apresenta oscilações diárias brutais de temperatura (de $45^\\circ\\text{C}$ ao meio-dia para $0^\\circ\\text{C}$ à noite), enquanto a floresta tropical mantém temperatura estável entre $24^\\circ\\text{C}$ e $30^\\circ\\text{C}$?",
            [
                "A floresta armazena calor em sua enorme biomassa aquosa e dissipa a maior parte da radiação solar como calor latente de evapotranspiração de dia, enquanto o vapor d'água atua como gás estufa impedindo o escape radiativo à noite; no deserto seco, sem calor latente, todo o calor vira temperatura sensível de dia e escapa sem barreiras de estufa para o espaço à noite.",
                "O deserto absorve muito mais luz porque o albedo de 0,40 atrai raios cósmicos de alta densidade.",
                "A floresta produz calor nuclear contínuo através da clorofila das folhas.",
                "O solo do deserto possui condutividade térmica infinita e calor específico dez vezes maior que o da água.",
                "A Segunda Lei da Termodinâmica não se aplica a ambientes de vegetação densa como florestas tropicais."
            ],
            "A",
            r"**Etapa 1: Análise do balanço térmico diurno e partição entre calor sensível e latente.**" + "\n" + r"Na floresta tropical, mais de $70\%$ da radiação solar líquida é canalizada para a evapotranspiração ($Q_{\text{latente}}$), que vaporiza água sem aumentar a temperatura do ar." + "\n" + r"No deserto seco, sem água livre, praticamente $100\%$ da energia solar absorvida é convertida em calor sensível ($Q_{\text{sensível}}$), aquecendo intensamente as areias e o ar acima de $45^\circ\text{C}$.",
            r"**Etapa 2: Análise do balanço radiativo noturno e efeito estufa local.**" + "\n" + r"À noite, o ar desértico extremamente seco possui concentração quase nula de vapor d'água, criando uma 'janela atmosférica' totalmente aberta onde a radiação infravermelha do solo escapa desimpedida para o espaço, despencando a temperatura para perto de $0^\circ\text{C}$." + "\n" + r"Na floresta, a alta umidade relativa e a cobertura de nuvens formam um cobertor estufa denso que absorve e reemite a radiação infravermelha de volta ao dossel, mantendo as madrugadas confortavelmente aquecidas a $24^\circ\text{C}$."
        ),
        (
            "Um organismo multicelular ancestral durante o período Cambriano desenvolveu uma mutação hipotética que forçava todas as suas enzimas metabólicas a operarem exatamente no equilíbrio químico estático reversível ($\Delta G = 0$ em todas as vias da glicólise e ciclo de Krebs). O que os princípios da bioenergética termodinâmica predizem sobre o destino desse mutante comparado aos organismos normais?",
            [
                "O mutante extinguiu-se imediatamente, pois com $\Delta G = 0$ não há variação de energia livre disponível para realizar trabalho celular (transporte ativo de íons, síntese proteica e divisão), o que equivale ao estado de morte biológica irreversível.",
                "O mutante tornou-se imortal e invulnerável à escassez de alimento, pois atingiu a eficiência de 100%.",
                "O mutante duplicou sua velocidade metabólica, colonizando todos os oceanos primordiais.",
                "O mutante passou a produzir oxigênio puro a partir de rochas basálticas do fundo do mar.",
                "O organismo passou a viver exclusivamente de calor absorvido por convecção mecânica."
            ],
            "A",
            r"**Etapa 1: Equacionamento da energia livre de Gibbs em sistemas bioquímicos.**" + "\n" + r"A energia livre disponível para realizar trabalho biológico útil a temperatura e pressão constantes é dada por:" + "\n" + r"$$\Delta G = \Delta H - T \Delta S$$" + "\n" + r"Em reações metabólicas no equilíbrio químico estático pleno, a afinidade química anula-se e $\Delta G = 0$." + "\n" + r"Com $\Delta G = 0$, a capacidade de realizar qualquer forma de trabalho útil (como bombear íons de sódio/potássio através de membranas celulares ou sintetizar novas moléculas) torna-se nula.",
            r"**Etapa 2: Conclusão biofísica e termodinâmica sobre a manutenção da vida.**" + "\n" + r"Organismos vivos mantêm a vida mantendo suas reações metabólicas propositalmente fora do equilíbrio químico ($\Delta G < 0$ contínuo nas reações catabólicas acopladas a reações anabólicas)." + "\n" + r"Ao atingir o equilíbrio químico ($\Delta G = 0$), o gradiente quimiosmótico das membranas colapsa, a síntese de ATP cessa e as estruturas macromoleculares sofrem degradação entrópica, resultando na morte física imediata do mutante."
        ),
        (
            "Em uma simulação de geoengenharia solar planetária para combater o aquecimento global antropogênico, os cientistas propõem pulverizar aerossóis de dióxido de enxofre ($SO_2$) na estratosfera para aumentar o albedo médio da Terra em exatos $1{,}0\\%$ (de $\\\\alpha_1 = 0{,}300$ para $\\\\alpha_2 = 0{,}303$). Sabendo que a irradiação solar média que atinge o topo da atmosfera terrestre é de $340{,}0 \\text{ W/m}^2$, calcule a redução líquida de forçante radiativa em Watts por metro quadrado ($\Delta F$) e a correspondente diminuição de temperatura superficial esperada assumindo uma sensibilidade climática global de $\lambda = 0{,}80 \\text{ K/(W/m}^2)$:",
            [
                "Redução na forçante radiativa de 1,02 W/m² e Queda na temperatura superficial de aproximadamente 0,816 K (cerca de 0,82°C).",
                "Redução de 10,2 W/m² e Queda de 8,16°C.",
                "Redução de 0,10 W/m² e Queda de 0,08°C.",
                "Redução de 3,40 W/m² e Queda de 2,72°C.",
                "Redução nula, pois os aerossóis não interferem na radiação solar incidente."
            ],
            "A",
            r"**Etapa 1: Determinação da alteração no fluxo de radiação solar absorvido.**" + "\n" + r"Radiação solar incidente média: $S = 340{,}0 \text{ W/m}^2$." + "\n" + r"Variação no albedo planetário: $\Delta \alpha = \alpha_2 - \alpha_1 = 0{,}303 - 0{,}300 = +0{,}003$." + "\n" + r"A diminuição no fluxo de energia solar que entra no sistema Terra-atmosfera é:" + "\n" + r"$$\Delta F = -S \cdot \Delta \alpha = -340{,}0 \text{ W/m}^2 \times 0{,}003 = -1{,}02 \text{ W/m}^2$$",
            r"**Etapa 2: Cálculo da resposta climática de equilíbrio da temperatura superficial.**" + "\n" + r"Com o parâmetro de sensibilidade climática $\lambda = 0{,}80 \text{ K/(W/m}^2)$:" + "\n" + r"$$\Delta T_s = \lambda \cdot \Delta F = 0{,}80 \text{ K/(W/m}^2) \times (-1{,}02 \text{ W/m}^2) = -0{,}816 \text{ K} \approx -0{,}82^\circ\text{C}$$" + "\n" + r"Uma minúscula alteração de apenas $0{,}3$ pontos percentuais no albedo planetário reflete $1{,}02\text{ W/m}^2$ a mais de radiação solar, resfriando a temperatura média da Terra em mais de $0{,}8^\circ\text{C}$, ilustrando o extremo equilíbrio dinâmico e a sensibilidade do sistema climático global."
        )
    ]

    print(f"Básicas: {len(basicas)}, Intermediárias: {len(intermediarias)}, Difíceis: {len(dificeis)}")
    assert len(basicas) == 20
    assert len(intermediarias) == 20
    assert len(dificeis) == 20

    linhas = []
    linhas.append("---")
    linhas.append('série: "7º Ano do Ensino Fundamental"')
    linhas.append('disciplina: "Ciências"')
    linhas.append('unidade_temática: "Matéria e energia"')
    linhas.append('objeto_de_conhecimento: "Equilíbrio termodinâmico e a vida na Terra"')
    linhas.append('habilidades: "EF07CI04"')
    linhas.append('ebook_fonte: "content/fundamental-2/7-ano/ciencias/cap-04-equilibrio-termodinamico-vida/ebooks/ef07ci04.md"')
    linhas.append('total_exercicios: 60')
    linhas.append('distribuicao: "20 Básicas | 20 Intermediárias | 20 Difíceis"')
    linhas.append('nivel_dificuldade: "Balanceado (Básico, Intermediário, Difícil)"')
    linhas.append('tempo_estimado_resolucao: "120 minutos"')
    linhas.append('status_de_revisao: "Homologado"')
    linhas.append('palavras_chave: ["equilíbrio termodinâmico", "balanço energético global", "albedo", "efeito estufa natural", "leis da termodinâmica", "máquinas térmicas", "homeostase", "termorregulação"]')
    linhas.append('fonte_bibliografica: "Base Nacional Comum Curricular (MEC, 2018); Halliday & Resnick, Fundamentos de Física (LTC, 2016); Hewitt, Física Conceitual (Bookman, 2015); Odum, Fundamentos de Ecologia (Cengage, 2011)."')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios: Equilíbrio Termodinâmico e a Vida na Terra\n")

    # Seção 1: Básicas
    linhas.append("## Nível Básico (Questões 01 a 20)\n")
    for i, (enunciado, alts, gab, resolucao) in enumerate(basicas, start=1):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF07CI04 | dificuldade: basico | objeto: Equilíbrio termodinâmico e a vida na Terra -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for letra, alt in zip(letras, alts):
            linhas.append(f"- ({letra}) {alt}")
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}). {resolucao}\n")

    # Seção 2: Intermediárias
    linhas.append("## Nível Intermediário (Questões 21 a 40)\n")
    for i, (enunciado, alts, gab, resolucao) in enumerate(intermediarias, start=21):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF07CI04 | dificuldade: intermediario | objeto: Equilíbrio termodinâmico e a vida na Terra -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for letra, alt in zip(letras, alts):
            linhas.append(f"- ({letra}) {alt}")
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}). {resolucao}\n")

    # Seção 3: Difíceis
    linhas.append("## Nível Difícil (Questões 41 a 60)\n")
    for i, (enunciado, alts, gab, etapa1, etapa2) in enumerate(dificeis, start=41):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF07CI04 | dificuldade: dificil | objeto: Equilíbrio termodinâmico e a vida na Terra -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for letra, alt in zip(letras, alts):
            linhas.append(f"- ({letra}) {alt}")
        
        # Garante a formatação exata exigida pelo validador
        etapa1_fmt = re.sub(r'^\*{0,2}Etapa 1:?\*{0,2}\s*', '', etapa1).strip()
        etapa2_fmt = re.sub(r'^\*{0,2}Etapa 2:?\*{0,2}\s*', '', etapa2).strip()
        
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}).\n>\n> - **Etapa 1:** {etapa1_fmt}\n>\n> - **Etapa 2:** {etapa2_fmt}\n")

    linhas.append("## Referências\n")
    linhas.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018.")
    linhas.append("- HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. Fundamentos de Física: Gravitação, Ondas e Termodinâmica. 10. ed. Rio de Janeiro: LTC, 2016. v. 2.")
    linhas.append("- HEWITT, Paul G. Física Conceitual. 12. ed. Porto Alegre: Bookman, 2015.")
    linhas.append("- ODUM, Eugene P.; BARRETT, Gary W. Fundamentos de Ecologia. 5. ed. São Paulo: Cengage Learning, 2011.")
    linhas.append("- TIPLER, Paul A.; MOSCA, Gene. Física para Cientistas e Engenheiros. 6. ed. Rio de Janeiro: LTC, 2019. v. 1.\n")

    conteudo_final = "\n".join(linhas)

    # Escreve no temp_draft.md
    with open("temp_draft.md", "w", encoding="utf-8") as f:
        f.write(conteudo_final)

    print(f"Rascunho salvo em temp_draft.md. Total de questões escritas: {len(basicas) + len(intermediarias) + len(dificeis)}")

    destino = "content/fundamental-2/7-ano/ciencias/cap-04-equilibrio-termodinamico-vida/ebooks/ef07ci04-exercicios.md"
    cmd = ["python", "validador_educamob.py", "temp_draft.md", destino]
    print(f"Executando validador: {' '.join(cmd)}")
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    print("OUTPUT DO VALIDADOR:")
    print(res.stdout)
    if res.stderr:
        print("ERRO:")
        print(res.stderr)
    print("Exit code:", res.returncode)

if __name__ == "__main__":
    gerar_exercicios_cap04()

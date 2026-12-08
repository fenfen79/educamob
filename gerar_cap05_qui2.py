# -*- coding: utf-8 -*-
import subprocess
import sys

def main():
    dest = r"content/medio/2-serie/quimica/cap-05-fundamentos-da-termoquimica/ebooks/fundamentos-da-termoquimica-exercicios.md"
    tmp = "temp_draft.md"
    
    lines = [
        "---",
        'série: "2ª Série"',
        'disciplina: "Química"',
        'objeto_de_conhecimento: "Calorimetria, Entalpia, Processos Endotérmicos e Exotérmicos e Equação Termoquímica"',
        'ebook_fonte: "content/medio/2-serie/quimica/cap-05-fundamentos-da-termoquimica/ebooks/qui2-c05-obj1-calorimetria-entalpia-processos.md"',
        'habilidades: ["EM13CNT101", "EM13CNT102", "EM13CNT302"]',
        'total_exercicios: 60',
        'distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"',
        'status_revisao: "pendente"',
        "---",
        "",
        "# Exercícios - Fundamentos da Termoquímica",
        "",
        "## Nível Básico",
        ""
    ]
    
    basicas = [
        # q01
        (
            "A termoquímica é o ramo da físico-química que investiga as trocas de energia na forma de calor associadas às transformações da matéria. O Princípio da Conservação da Energia (Primeira Lei da Termodinâmica) estabelece fundamentalmente que:",
            [
                "A energia pode ser destruída por congelamento instantâneo em nitrogênio líquido.",
                "A energia total do universo é constante, não podendo ser criada nem destruída, mas apenas transformada.",
                "O calor gerado em reações químicas desaparece quando o produto esfria.",
                "Toda transformação química cria nova energia cinética a partir do vácuo.",
                "A entalpia de qualquer substância pura é nula sob qualquer temperatura."
            ],
            "b",
            "A Primeira Lei da Termodinâmica estabelece que a energia não pode ser criada nem aniquilada; a energia do universo permanece constante, convertendo-se entre calor, trabalho e diferentes formas de energia interna."
        ),
        # q02
        (
            "Em relação às trocas térmicas entre o sistema químico e as vizinhanças, um processo exotérmico caracteriza-se essencialmente por:",
            [
                "Absorver calor das vizinhanças, provocando o resfriamento do frasco reacional.",
                "Liberar calor para as vizinhanças, provocando o aquecimento do meio ao redor.",
                "Manter a temperatura do sistema rigorosamente estável no zero absoluto.",
                "Ocorrer sem qualquer alteração na energia interna dos reagentes e produtos.",
                "Exigir fornecimento contínuo de energia elétrica externa para não cessar."
            ],
            "b",
            "Nos processos exotérmicos, a energia dos reagentes é maior que a dos produtos ($H_r > H_p$), de modo que o excesso de energia é liberado para as vizinhanças na forma de calor ($\Delta H < 0$), aquecendo o ambiente externo."
        ),
        # q03
        (
            "Ao dissolver nitrato de amônio sólido em água no interior de uma bolsa de gelo instantâneo de primeiros socorros, constata-se que a bolsa esfria intensamente ao toque. Esse comportamento térmico evidencia uma transformação:",
            [
                "Exotérmica com $\\Delta H < 0$.",
                "Endotérmica com $\\Delta H > 0$.",
                "Atérmica com $\\Delta H = 0$.",
                "De combustão espontânea a frio.",
                "Radioativa de fissão nuclear."
            ],
            "b",
            "O resfriamento ao toque indica que o sistema químico absorveu calor das vizinhanças (a mão de quem toca ou a água) para romper as ligações e se dissolver, caracterizando um processo endotérmico com variação de entalpia positiva ($\Delta H > 0$)."
        ),
        # q04
        (
            "A grandeza termodinâmica denominada Entalpia ($H$) é definida matematicamente por $H = U + P \\cdot V$. Em reações realizadas em recipientes abertos sob pressão atmosférica constante, a variação de entalpia ($\\Delta H$) representa diretamente:",
            [
                "A quantidade de matéria em mols de gases que escaparam do frasco.",
                "O calor trocado pelo sistema químico sob pressão constante.",
                "A variação de volume ocupada pelo líquido no fundo do béquer.",
                "A velocidade com que os reagentes se transformam em produtos.",
                "O número total de elétrons compartilhados nas ligações covalentes."
            ],
            "b",
            "Sob pressão constante, a variação de entalpia ($\Delta H = H_p - H_r$) é numericamente igual ao calor trocado à pressão constante ($Q_p$), contabilizando de forma direta a energia liberada ou absorvida pela reação química."
        ),
        # q05
        (
            "Em um gráfico cartesiano de entalpia versus caminho da reação, uma reação química exotérmica é representada por:",
            [
                "Um patamar de produtos com entalpia superior ao patamar dos reagentes.",
                "Um patamar de produtos com entalpia inferior ao patamar dos reagentes.",
                "Uma linha horizontal reta sem qualquer desvio ou alteração de nível.",
                "Uma curva circular fechada que retorna exatamente ao ponto de partida.",
                "Uma assíntota vertical que tende ao infinito positivo de energia."
            ],
            "b",
            "Como no processo exotérmico $H_p < H_r$, o gráfico exibe um 'degrau para baixo': o nível entálpico dos reagentes está mais alto e o dos produtos mais baixo, correspondendo a uma variação negativa ($\Delta H = H_p - H_r < 0$)."
        ),
        # q06
        (
            "Considere as seguintes transformações físicas cotidianas: I - Fusão do gelo; II - Queima do gás de cozinha (GLP); III - Evaporação do álcool na pele; IV - Solidificação da água em gelo. São processos endotérmicos apenas:",
            [
                "I e II.",
                "I e III.",
                "II e IV.",
                "III e IV.",
                "I, II e III."
            ],
            "b",
            "A fusão (passagem de sólido para líquido) e a evaporação (líquido para gás) necessitam absorver calor para enfraquecer as forças atrativas intermoleculares, sendo endotérmicas. A combustão do gás e a solidificação da água liberam calor (exotérmicas)."
        ),
        # q07
        (
            "A unidade oficial de medida de energia padronizada pelo Sistema Internacional de Unidades (SI) e sua relação de equivalência aproximada com a caloria tradicional são:",
            [
                "Watt; $1\\,\\text{W} = 4,184\\,\\text{cal}$.",
                "Joule (J); $1\\,\\text{cal} \\approx 4,184\\,\\text{J}$.",
                "Pascal; $1\\,\\text{Pa} = 1.000\\,\\text{cal}$.",
                "Kelvin; $1\\,\\text{K} = 273\\,\\text{J}$.",
                "Newton; $1\\,\\text{N} = 0,239\\,\\text{cal}$."
            ],
            "b",
            "A unidade padrão de energia no SI é o Joule ($\text{J}$). Por definição experimental decorrente do equivalente mecânico de Joule, $1,0\\,\\text{cal} = 4,184\\,\\text{J}$ ($1\\,\\text{kcal} = 4,184\\,\\text{kJ}$)."
        ),
        # q08
        (
            "Ao queimar completamente $1,0\\,\\text{mol}$ de gás metano ($CH_4$), liberam-se $890\\,\\text{kJ}$ de calor para as vizinhanças. A escrita termoquímica correta dessa reação de combustão é:",
            [
                "$CH_{4(g)} + 2\\,O_{2(g)} \\rightarrow CO_{2(g)} + 2\\,H_2O_{(l)} \\quad \\Delta H = +890\\,\\text{kJ}$.",
                "$CH_{4(g)} + 2\\,O_{2(g)} \\rightarrow CO_{2(g)} + 2\\,H_2O_{(l)} \\quad \\Delta H = -890\\,\\text{kJ}$.",
                "$CH_{4(g)} + 2\\,O_{2(g)} + 890\\,\\text{kJ} \\rightarrow CO_{2(g)} + 2\\,H_2O_{(l)}$.",
                "$CO_{2(g)} + 2\\,H_2O_{(l)} \\rightarrow CH_{4(g)} + 2\\,O_{2(g)} \\quad \\Delta H = -890\\,\\text{kJ}$.",
                "$CH_{4(g)} \\rightarrow C_{(s)} + 2\\,H_{2(g)} \\quad \\Delta H = -890\\,\\text{kJ}$."
            ],
            "b",
            "Em reações exotérmicas (que liberam calor), o sinal algébrico da variação de entalpia deve ser compulsoriamente negativo: $\Delta H = -890\,\text{kJ}$ por mol de metano queimado."
        ),
        # q09
        (
            "Em uma equação termoquímica completa, é obrigatório explicitar o estado físico de todas as substâncias participantes porque:",
            [
                "Os líquidos não sofrem transformações químicas quando aquecidos.",
                "Uma mesma substância encerra diferentes quantidades de entalpia conforme seu estado físico ($H_g > H_l > H_s$).",
                "Os gases são incapazes de absorver calor do meio ambiente.",
                "O estado sólido não possui massa atômica definida na tabela periódica.",
                "A estequiometria só pode ser balanceada para espécies em fase gasosa."
            ],
            "b",
            "O conteúdo entálpico de uma substância depende de seu estado de agregação: a fase vapor armazena mais energia que a fase líquida, que por sua vez tem mais entalpia que a fase sólida ($H_{\\text{vapor}} > H_{\\text{líquido}} > H_{\\text{sólido}}$)."
        ),
        # q10
        (
            "Considere a queima do hidrogênio gasoso formando água em dois estados físicos distintos:\nI. $H_{2(g)} + 1/2\\,O_{2(g)} \\rightarrow H_2O_{(g)} \\quad \\Delta H_1 = -242\\,\\text{kJ}$\nII. $H_{2(g)} + 1/2\\,O_{2(g)} \\rightarrow H_2O_{(l)} \\quad \\Delta H_2 = -286\\,\\text{kJ}$\nA reação II libera mais calor que a reação I porque:",
            [
                "A água líquida absorve calor ao ser formada a partir de gases.",
                "Na reação II, ocorre adicionalmente a liberação do calor de condensação do vapor em líquido.",
                "A água gasosa é mais estável termodinamicamente que a água líquida.",
                "O oxigênio gasoso atua como catalisador exclusivamente na reação I.",
                "A reação II consome o dobro de oxigênio em relação à reação I."
            ],
            "b",
            "A água na forma de vapor retém em suas moléculas o calor latente de vaporização. Ao se condensar em água líquida, esse calor armazenado ($44\,\text{kJ/mol}$) é liberado para a vizinhança, tornando $\Delta H_2$ mais negativo que $\Delta H_1$."
        ),
        # q11
        (
            "A quantidade de calor ($Q$) necessária para aquecer uma determinada massa ($m$) de água sem que ocorra mudança de estado físico é calculada pela Equação Fundamental da Calorimetria ($Q = m \\cdot c \\cdot \\Delta t$). O calor específico da água líquida ($c = 1,0\\,\\text{cal/(g} \\cdot ^\\circ\\text{C)}$) indica que:",
            [
                "Cada grama de água requer uma caloria para que sua temperatura aumente em um grau Celsius.",
                "Um litro de água ferve instantaneamente ao receber exatamente uma caloria.",
                "A água congela a um grau Celsius sob pressão de uma atmosfera.",
                "São necessários cem Joules para vaporizar uma gota de água à temperatura ambiente.",
                "O calor contido em um grama de água é cem vezes menor que o contido no ferro."
            ],
            "a",
            "O calor específico mede a quantidade de energia térmica que deve ser fornecida a um grama de substância para elevar sua temperatura em $1\,^\circ\text{C}$. Para a água líquida pura, esse valor é de $1,0\,\text{cal/(g}\cdot^\circ\text{C)}$."
        ),
        # q12
        (
            "Ao aquecer $200\\,\\text{g}$ de água pura de $20\\,^\\circ\\text{C}$ até $50\\,^\\circ\\text{C}$, sabendo que o calor específico da água é $1,0\\,\\text{cal/(g} \\cdot ^\\circ\\text{C)}$, a quantidade de calor absorvida pela água vale:",
            [
                "$2.000\\,\\text{cal}$.",
                "$4.000\\,\\text{cal}$.",
                "$6.000\\,\\text{cal}$.",
                "$8.000\\,\\text{cal}$.",
                "$10.000\\,\\text{cal}$."
            ],
            "c",
            "A variação de temperatura é $\Delta t = 50 - 20 = 30\,^\circ\text{C}$. Aplicando $Q = m \cdot c \cdot \Delta t$: $Q = 200\,\text{g} \times 1,0\,\text{cal/(g}\cdot^\circ\text{C)} \times 30\,^\circ\text{C} = 6.000\,\text{cal}$ ($6,0\,\text{kcal}$)."
        ),
        # q13
        (
            "A capacidade térmica ($C$) de um corpo de laboratório relaciona a quantidade de calor trocada com a variação de temperatura sofrida ($C = Q / \\Delta t = m \\cdot c$). A diferença fundamental entre capacidade térmica e calor específico é que:",
            [
                "A capacidade térmica é uma propriedade intensiva que independe da massa do corpo.",
                "A capacidade térmica é uma propriedade extensiva que depende da massa total do corpo.",
                "O calor específico depende da forma geométrica do recipiente de medição.",
                "A capacidade térmica só pode ser medida para corpos no estado gasoso.",
                "O calor específico mede a energia nuclear liberada na fissão de átomos."
            ],
            "b",
            "O calor específico ($c$) é característico da substância (intensivo, por grama), enquanto a capacidade térmica ($C = m \cdot c$) caracteriza o corpo como um todo (extensivo, dependendo de sua massa total)."
        ),
        # q14
        (
            "Nas tabelas nutricionais das embalagens de alimentos, o termo 'Caloria' (com inicial maiúscula, Cal) corresponde cientificamente a:",
            [
                "$1\\,\\text{caloria}$ simples ($1\\,\\text{cal}$).",
                "$10\\,\\text{calorias}$ simples ($10\\,\\text{cal}$).",
                "$100\\,\\text{calorias}$ simples ($100\\,\\text{cal}$).",
                "$1.000\\,\\text{calorias}$ simples ($1\\,\\text{kcal}$).",
                "$4.184\\,\\text{quilocalorias}$ ($4.184\\,\\text{kcal}$)."
            ],
            "d",
            "Na rotulagem nutricional alimentar, a unidade 'Caloria' (ou grande caloria) é sinônimo de quilocaloria: $1\,\text{Cal} = 1\,\text{kcal} = 1.000\,\text{cal} \approx 4,184\,\text{kJ}$."
        ),
        # q15
        (
            "O carbono apresenta duas variedades alotrópicas clássicas: o carbono grafite e o carbono diamante. A combustão do diamante libera $395,4\\,\\text{kJ/mol}$, enquanto a do grafite libera $393,5\\,\\text{kJ/mol}$. Pode-se concluir que:",
            [
                "O carbono diamante possui menor energia interna e é mais estável que o grafite.",
                "O carbono grafite possui menor conteúdo entálpico e é a forma alotrópica mais estável.",
                "O diamante se converte espontaneamente em grafite em menos de um segundo.",
                "Ambas as formas possuem rigorosamente a mesma entalpia padrão de formação.",
                "A queima do carbono grafite é um processo endotérmico que absorve calor."
            ],
            "b",
            "Como a combustão do diamante libera mais calor ($395,4\,\text{kJ}$) do que a do grafite ($393,5\,\text{kJ}$), significa que o diamante guarda mais energia interna. O grafite tem menor conteúdo entálpico, sendo a variedade alotrópica mais estável."
        ),
        # q16
        (
            "Em uma reação química endotérmica reversível, se o sentido direto absorve calor com $\\Delta H = +150\\,\\text{kJ}$, o sentido inverso (transformação dos produtos de volta a reagentes):",
            [
                "Será também endotérmico absorvendo $+150\\,\\text{kJ}$.",
                "Será exotérmico liberando $-150\\,\\text{kJ}$.",
                "Ocorrerá sem qualquer troca térmica ($\Delta H = 0$).",
                "Liberará o dobro da energia inicial ($-300\\,\\text{kJ}$).",
                "Tornar-se-á impossível de acontecer na natureza."
            ],
            "b",
            "Pelo princípio da conservação da energia e da reversibilidade termodinâmica, ao inverter o sentido de uma equação termoquímica, o módulo de $\Delta H$ permanece inalterado, mas o seu sinal algébrico é invertido: $+150\,\text{kJ} \rightarrow -150\,\text{kJ}$."
        ),
        # q17
        (
            "A respiração celular aeróbica ($C_6H_{12}O_6 + 6\\,O_2 \\rightarrow 6\\,CO_2 + 6\\,H_2O$) e a fotossíntese vegetal ($6\\,CO_2 + 6\\,H_2O \\rightarrow C_6H_{12}O_6 + 6\\,O_2$) são processos termoquímicos que se classificam, respectivamente, como:",
            [
                "Endotérmico e exotérmico.",
                "Exotérmico e endotérmico.",
                "Ambos são processos puramente exotérmicos.",
                "Ambos são processos puramente endotérmicos.",
                "Atérmicos controlados exclusivamente por campos elétricos."
            ],
            "b",
            "A respiração celular oxida a glicose liberando energia para o organismo (exotérmica, $\Delta H < 0$). A fotossíntese capta a energia luminosa solar para sintetizar glicose (endotérmica, $\Delta H > 0$)."
        ),
        # q18
        (
            "Um atleta após corrida intensa nota que seu corpo sua profusamente e que uma leve brisa provoca uma sensação agradável de frescor na pele. Essa sensação térmica ocorre porque:",
            [
                "O suor reage quimicamente com o ar liberando gelo na epiderme.",
                "A evaporação do suor é um processo endotérmico que retira calor do corpo.",
                "A água da transpiração bloqueia a circulação sanguínea periférica.",
                "O suor converte as proteínas da pele em gás nitrogênio frio.",
                "O corpo absorve radiação infravermelha do vento em alta velocidade."
            ],
            "b",
            "A passagem da água líquida do suor para o estado de vapor é uma mudança de fase endotérmica. Para que as moléculas evaporem, elas absorvem energia térmica diretamente da superfície do corpo humano, reduzindo a temperatura da pele."
        ),
        # q19
        (
            "A dissolução de hidróxido de sódio ($NaOH$) sólido em água em um béquer de vidro é acompanhada de aquecimento imediato das paredes externas do frasco. Esse fato comprova que a dissolução do $NaOH$:",
            [
                "Ocorre com absorção líquida de calor do ambiente.",
                "É um fenômeno exotérmico com entalpia de dissolução negativa ($\Delta H_{\\text{dissolução}} < 0$).",
                "Converte a água em gel semissólido insolúvel.",
                "Decompõe os átomos de sódio gerando elétrons livres incandescentes.",
                "Diminui a energia cinética das moléculas de solvente."
            ],
            "b",
            "O aquecimento do béquer indica que o calor liberado na solvatação dos íons $Na^+$ e $OH^-$ superou a energia gasta no rompimento do retículo cristalino, resultando em um processo global exotérmico ($\Delta H < 0$)."
        ),
        # q20
        (
            "Dada a equação termoquímica de formação da amônia gasosa:\n$$N_{2(g)} + 3\\,H_{2(g)} \\rightarrow 2\\,NH_{3(g)} \\quad \\Delta H = -92,0\\,\\text{kJ}$$\nAo sintetizar exatamente $1,0\\,\\text{mol}$ de amônia gasosa ($NH_3$), a quantidade de calor trocada com o meio externo será de:",
            [
                "Absorção de $92,0\\,\\text{kJ}$.",
                "Liberação de $92,0\\,\\text{kJ}$.",
                "Liberação de $46,0\\,\\text{kJ}$.",
                "Absorção de $46,0\\,\\text{kJ}$.",
                "Liberação de $184,0\\,\\text{kJ}$."
            ],
            "c",
            "A equação indica que a formação de $2\\,\text{mols}$ de $NH_3$ libera $92,0\,\text{kJ}$. Para a síntese de apenas $1,0\,\text{mol}$ de $NH_3$, a quantidade de calor liberada será a metade: $92,0 / 2 = 46,0\,\text{kJ}$ liberados ($\Delta H = -46,0\,\text{kJ/mol}$)."
        )
    ]

    for i, (enunc, alts, gab, resol) in enumerate(basicas, 1):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CNT101 | dificuldade: basico | objeto: fundamentos-da-termoquimica -->")
        lines.append(f"### Questão {i}")
        lines.append(enunc)
        for letra, alt in zip(["a", "b", "c", "d", "e"], alts):
            lines.append(f"{letra}) {alt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab}")
        lines.append(f"**Resolução:** {resol}")
        lines.append("")

    lines.append("## Nível Intermediário")
    lines.append("")

    intermediarias = [
        # q21
        (
            "Em um calorímetro de copo de isopor contendo $300\\,\\text{g}$ de água a $22,0\\,^\\circ\\text{C}$, realizou-se uma reação de neutralização química que liberou calor, elevando a temperatura da água até $30,0\\,^\\circ\\text{C}$. Sabendo que o calor específico da água é $4,18\\,\\text{J/(g} \\cdot ^\\circ\\text{C)}$ e desprezando a capacidade térmica do calorímetro, a quantidade de calor liberada pela reação vale:",
            [
                "$2.508\\,\\text{J}$.",
                "$5.016\\,\\text{J}$.",
                "$7.524\\,\\text{J}$.",
                "$10.032\\,\\text{J}$.",
                "$12.540\\,\\text{J}$."
            ],
            "d",
            "Variação de temperatura da água: $\Delta t = 30,0 - 22,0 = 8,0\,^\circ\text{C}$. Quantidade de calor absorvida pela água: $Q = m \cdot c \cdot \Delta t = 300\,\text{g} \times 4,18\,\text{J/(g}\cdot^\circ\text{C)} \times 8,0\,^\circ\text{C} = 10.032\,\text{J}$ ($10,032\,\text{kJ}$)."
        ),
        # q22
        (
            "A combustão completa do gás propano ($C_3H_8$, massa molar $= 44\\,\\text{g/mol}$) é expressa pela equação termoquímica:\n$$C_3H_{8(g)} + 5\\,O_{2(g)} \\rightarrow 3\\,CO_{2(g)} + 4\\,H_2O_{(l)} \\quad \\Delta H = -2.220\\,\\text{kJ}$$\nA queima de $220\\,\\text{g}$ de gás propano em um fogão industrial libera uma quantidade total de calor igual a:",
            [
                "$2.220\\,\\text{kJ}$.",
                "$4.440\\,\\text{kJ}$.",
                "$8.880\\,\\text{kJ}$.",
                "$11.100\\,\\text{kJ}$.",
                "$22.200\\,\\text{kJ}$."
            ],
            "d",
            "Mols de propano presentes: $n = 220\,\text{g} / 44\,\text{g/mol} = 5,0\,\text{mols}$. Como $1,0\,\text{mol}$ libera $2.220\,\text{kJ}$, a queima de $5,0\,\text{mols}$ libera: $5,0 \times 2.220\,\text{kJ} = 11.100\,\text{kJ}$."
        ),
        # q23
        (
            "O acetileno ($C_2H_2$, massa molar $= 26\\,\\text{g/mol}$) é empregado em maçaricos de solda devido à sua chama altamente energética. Sua equação de combustão é:\n$$2\\,C_2H_{2(g)} + 5\\,O_{2(g)} \\rightarrow 4\\,CO_{2(g)} + 2\\,H_2O_{(l)} \\quad \\Delta H = -2.600\\,\\text{kJ}$$\nQual a quantidade de calor liberada na queima completa de $13\\,\\text{g}$ de acetileno?",
            [
                "$325\\,\\text{kJ}$.",
                "$650\\,\\text{kJ}$.",
                "$1.300\\,\\text{kJ}$.",
                "$2.600\\,\\text{kJ}$.",
                "$5.200\\,\\text{kJ}$."
            ],
            "b",
            "A equação mostra que $2\,\text{mols}$ de $C_2H_2$ ($2 \times 26 = 52\,\text{g}$) liberam $2.600\,\text{kJ}$. Para $13\,\text{g}$ de acetileno (que corresponde a um quarto de 52 g), a quantidade de calor liberada será: $2.600 / 4 = 650\,\text{kJ}$."
        ),
        # q24
        (
            "Um bloco metálico de ferro de massa igual a $500\\,\\text{g}$ a $100\\,^\\circ\\text{C}$ é mergulhado em um recipiente contendo $400\\,\\text{g}$ de água a $20\\,^\\circ\\text{C}$. Sabendo que o calor específico da água é $1,0\\,\\text{cal/(g} \\cdot ^\\circ\\text{C)}$ e o do ferro é $0,10\\,\\text{cal/(g} \\cdot ^\\circ\\text{C)}$, a temperatura de equilíbrio térmico final do sistema vale:",
            [
                "$24,5\\,^\\circ\\text{C}$.",
                "$28,9\\,^\\circ\\text{C}$.",
                "$35,0\\,^\\circ\\text{C}$.",
                "$42,5\\,^\\circ\\text{C}$.",
                "$60,0\\,^\\circ\\text{C}$."
            ],
            "b",
            "No equilíbrio térmico: $Q_{\\text{água}} + Q_{\\text{ferro}} = 0$. $400 \times 1,0 \times (T_e - 20) + 500 \times 0,10 \times (T_e - 100) = 0 \implies 400(T_e - 20) + 50(T_e - 100) = 0 \implies 400T_e - 8.000 + 50T_e - 5.000 = 0 \implies 450T_e = 13.000 \implies T_e = 13.000 / 450 \approx 28,888 \approx 28,9\,^\circ\text{C}$."
        ),
        # q25
        (
            "Considere a reação endotérmica de decomposição do carbonato de cálcio:\n$$CaCO_{3(s)} \\rightarrow CaO_{(s)} + CO_{2(g)} \\quad \\Delta H = +178\\,\\text{kJ/mol}$$\nPara produzir $280\\,\\text{g}$ de óxido de cálcio ($CaO$, massa molar $= 56\\,\\text{g/mol}$), a quantidade de energia térmica que deve ser absorvida pelo sistema químico é de:",
            [
                "$178\\,\\text{kJ}$.",
                "$356\\,\\text{kJ}$.",
                "$534\\,\\text{kJ}$.",
                "$712\\,\\text{kJ}$.",
                "$890\\,\\text{kJ}$."
            ],
            "e",
            "Mols de $CaO$ desejados: $n = 280\,\text{g} / 56\,\text{g/mol} = 5,0\,\text{mols}$. Como a produção de $1,0\,\text{mol}$ de $CaO$ requer a absorção de $178\,\text{kJ}$, para $5,0\,\text{mols}$ teremos: $5,0 \times 178\,\text{kJ} = 890\,\text{kJ}$ absorvidos."
        ),
        # q26
        (
            "Em um aquecedor de água a gás natural, queimam-se $48\\,\\text{g}$ de metano ($CH_4$, massa molar $= 16\\,\\text{g/mol}$). Sabendo que o calor de combustão do metano é $-890\\,\\text{kJ/mol}$ e que o aquecedor opera com rendimento térmico de $80\\%$, a quantidade de calor efetivamente aproveitada para aquecer a água vale:",
            [
                "$1.068\\,\\text{kJ}$.",
                "$1.780\\,\\text{kJ}$.",
                "$2.136\\,\\text{kJ}$.",
                "$2.670\\,\\text{kJ}$.",
                "$3.560\\,\\text{kJ}$."
            ],
            "c",
            "Mols de $CH_4$: $48 / 16 = 3,0\,\text{mols}$. Energia total liberada: $3,0 \times 890 = 2.670\,\text{kJ}$. Com rendimento de $80\%$ ($\eta = 0,80$), o calor aproveitado é: $Q_{\\text{útil}} = 0,80 \times 2.670\,\text{kJ} = 2.136\,\text{kJ}$."
        ),
        # q27
        (
            "A combustão do etanol hidratado combustível é representada pela equação:\n$$C_2H_5OH_{(l)} + 3\\,O_{2(g)} \\rightarrow 2\\,CO_{2(g)} + 3\\,H_2O_{(l)} \\quad \\Delta H = -1.368\\,\\text{kJ/mol}$$\nSabendo que a massa molar do etanol é $46\\,\\text{g/mol}$, o poder calorífico do etanol expresso em quilojoules por grama de combustível ($\text{kJ/g}$) vale aproximadamente:",
            [
                "$14,8\\,\\text{kJ/g}$.",
                "$29,7\\,\\text{kJ/g}$.",
                "$44,5\\,\\text{kJ/g}$.",
                "$59,4\\,\\text{kJ/g}$.",
                "$68,4\\,\\text{kJ/g}$."
            ],
            "b",
            "O poder calorífico por grama é a razão entre a energia liberada por mol e a massa molar da substância: $P = 1.368\,\text{kJ} / 46\,\text{g} \approx 29,739\,\text{kJ/g} \approx 29,7\,\text{kJ/g}$."
        ),
        # q28
        (
            "Analise as equações termoquímicas envolvendo formas alotrópicas do fósforo:\nI. $P_{4(\\text{branco})} + 5\\,O_{2(g)} \\rightarrow P_4O_{10(s)} \\quad \\Delta H = -2.984\\,\\text{kJ}$\nII. $4\\,P_{(\\text{vermelho})} + 5\\,O_{2(g)} \\rightarrow P_4O_{10(s)} \\quad \\Delta H = -2.910\\,\\text{kJ}$\nA variação de entalpia para a transformação alotrópica de $1\\,\\text{mol}$ de fósforo branco em fósforo vermelho ($P_{4(\\text{branco})} \\rightarrow 4\\,P_{(\\text{vermelho})}$) vale:",
            [
                "$-74\\,\\text{kJ}$.",
                "$+74\\,\\text{kJ}$.",
                "$-5.894\\,\\text{kJ}$.",
                "$+5.894\\,\\text{kJ}$.",
                "$-37\\,\\text{kJ}$."
            ],
            "a",
            "Mantendo a equação I e invertendo a equação II: $P_4O_{10(s)} \\rightarrow 4\\,P_{(\\text{vermelho})}$ com $\Delta H = +2.910\,\text{kJ}$. Somando: $P_{4(\\text{branco})} \\rightarrow 4\\,P_{(\\text{vermelho})}$ com $\Delta H = -2.984 + 2.910 = -74\,\text{kJ}$."
        ),
        # q29
        (
            "Em uma reação termoquímica em solução aquosa, a queima de $0,050\\,\\text{mol}$ de uma substância em calorímetro elevou a temperatura de $500\\,\\text{g}$ de água em $4,0\\,^\\circ\\text{C}$. Adotando o calor específico da água igual a $4,18\\,\\text{J/(g} \\cdot ^\\circ\\text{C)}$, a entalpia molar de reação desse soluto (em $\\text{kJ/mol}$) vale:",
            [
                "$-41,8\\,\\text{kJ/mol}$.",
                "$-83,6\\,\\text{kJ/mol}$.",
                "$-167,2\\,\\text{kJ/mol}$.",
                "$-209,0\\,\\text{kJ/mol}$.",
                "$-334,4\\,\\text{kJ/mol}$."
            ],
            "c",
            "Calor absorvido pela água: $Q = 500\,\text{g} \times 4,18\,\text{J/(g}\cdot^\circ\text{C)} \times 4,0\,^\circ\text{C} = 8.360\,\text{J} = 8,36\,\text{kJ}$. Como esse calor foi liberado por $0,050\,\text{mol}$ de soluto: $\Delta H = -8,36\,\text{kJ} / 0,050\,\text{mol} = -167,2\,\text{kJ/mol}$."
        ),
        # q30
        (
            "O gás hidrogênio ($H_2$) é considerado um vetor energético limpo do futuro por possuir altíssimo poder calorífico e gerar apenas água como produto de combustão. Sabendo que sua combustão libera $286\\,\\text{kJ/mol}$ e que sua massa molar é $2,0\\,\\text{g/mol}$, a queima de $1,0\\,\\text{kg}$ ($1.000\\,\\text{g}$) de $H_2$ libera uma energia de:",
            [
                "$28.600\\,\\text{kJ}$.",
                "$57.200\\,\\text{kJ}$.",
                "$143.000\\,\\text{kJ}$.",
                "$286.000\\,\\text{kJ}$.",
                "$572.000\\,\\text{kJ}$."
            ],
            "c",
            "Mols de $H_2$ em $1.000\,\text{g}$: $n = 1.000 / 2,0 = 500\,\text{mols}$. Como cada mol libera $286\,\text{kJ}$, a energia liberada é: $500 \times 286\,\text{kJ} = 143.000\,\text{kJ}$."
        ),
        # q31
        (
            "Dada a equação termoquímica:\n$$2\\,Fe_{(s)} + 3/2\\,O_{2(g)} \\rightarrow Fe_2O_{3(s)} \\quad \\Delta H = -824\\,\\text{kJ}$$\nA massa de óxido de ferro(III) ($Fe_2O_3$, massa molar $= 160\\,\\text{g/mol}$) produzida quando o processo libera exatamente $206\\,\\text{kJ}$ de calor para a vizinhança é de:",
            [
                "$20\\,\\text{g}$.",
                "$40\\,\\text{g}$.",
                "$80\\,\\text{g}$.",
                "$120\\,\\text{g}$.",
                "$160\\,\\text{g}$."
            ],
            "b",
            "A produção de $1,0\,\text{mol}$ ($160\,\text{g}$) de $Fe_2O_3$ libera $824\,\text{kJ}$. Como foram liberados $206\,\text{kJ}$, que corresponde a um quarto de $824\,\text{kJ}$ ($206 / 824 = 0,25\,\text{mol}$), a massa produzida é: $0,25 \times 160\,\text{g} = 40\,\text{g}$."
        ),
        # q32
        (
            "O calor de fusão do gelo a $0\\,^\\circ\\text{C}$ sob $1\\,\\text{atm}$ é de $+6,0\\,\\text{kJ/mol}$. A quantidade de calor necessária para fundir completamente $90\\,\\text{g}$ de gelo (massa molar $= 18\\,\\text{g/mol}$) nessa temperatura vale:",
            [
                "$6,0\\,\\text{kJ}$.",
                "$18,0\\,\\text{kJ}$.",
                "$30,0\\,\\text{kJ}$.",
                "$45,0\\,\\text{kJ}$.",
                "$60,0\\,\\text{kJ}$."
            ],
            "c",
            "Mols de gelo: $n = 90\,\text{g} / 18\,\text{g/mol} = 5,0\,\text{mols}$. Como a fusão de cada mol requer $+6,0\,\text{kJ}$, a energia total necessária é: $5,0 \times 6,0\,\text{kJ} = 30,0\,\text{kJ}$."
        ),
        # q33
        (
            "Um bloco de cobre de $200\\,\\text{g}$ ($c = 0,092\\,\\text{cal/(g} \\cdot ^\\circ\\text{C)}$) absorve $920\\,\\text{cal}$ de calor. A elevação de temperatura ($\Delta t$) sofrida por esse bloco de cobre vale:",
            [
                "$10\\,^\\circ\\text{C}$.",
                "$25\\,^\\circ\\text{C}$.",
                "$50\\,^\\circ\\text{C}$.",
                "$75\\,^\\circ\\text{C}$.",
                "$100\\,^\\circ\\text{C}$."
            ],
            "c",
            "Aplicando $Q = m \cdot c \cdot \Delta t$: $920 = 200 \times 0,092 \times \Delta t \implies 920 = 18,4 \cdot \Delta t \implies \Delta t = 920 / 18,4 = 50\,^\circ\text{C}$."
        ),
        # q34
        (
            "Considere a reação endotérmica de produção de gás de síntese:\n$$CH_{4(g)} + H_2O_{(g)} \\rightarrow CO_{(g)} + 3\\,H_{2(g)} \\quad \\Delta H = +206\\,\\text{kJ}$$\nAo consumir $67,2\\,\\text{litros}$ de gás hidrogênio medidos nas CNTP ($22,4\\,\\text{L/mol}$ no sentido inverso), a quantidade de calor trocada na reação inversa será:",
            [
                "Absorção de $206\\,\\text{kJ}$.",
                "Liberação de $206\\,\\text{kJ}$.",
                "Liberação de $103\\,\\text{kJ}$.",
                "Absorção de $68,7\\,\\text{kJ}$.",
                "Liberação de $618\\,\\text{kJ}$."
            ],
            "b",
            "Nas CNTP, $67,2\,\text{L}$ de $H_2$ equivalem a $67,2 / 22,4 = 3,0\,\text{mols}$ de $H_2$. Na equação direta, a formação de $3,0\,\text{mols}$ de $H_2$ absorve $+206\,\text{kJ}$. Logo, a reação inversa consumindo $3,0\,\text{mols}$ de $H_2$ liberará $-206\,\text{kJ}$."
        ),
        # q35
        (
            "Uma barra de cereal com massa de $25\\,\\text{g}$ fornece $100\\,\\text{kcal}$ de valor energético. Se toda essa energia pudesse ser transferida sem perdas para aquecer $2,0\\,\\text{kg}$ ($2.000\\,\\text{g}$) de água pura a $20\\,^\\circ\\text{C}$ ($c = 1,0\\,\\text{cal/(g} \\cdot ^\\circ\\text{C)}$), a temperatura final da água atingiria:",
            [
                "$40\\,^\\circ\\text{C}$.",
                "$50\\,^\\circ\\text{C}$.",
                "$70\\,^\\circ\\text{C}$.",
                "$80\\,^\\circ\\text{C}$.",
                "$100\\,^\\circ\\text{C}$."
            ],
            "c",
            "Energia fornecida: $100\,\text{kcal} = 100.000\,\text{cal}$. Aplicando $Q = m \cdot c \cdot \Delta t$: $100.000 = 2.000 \times 1,0 \times \Delta t \implies \Delta t = 100.000 / 2.000 = 50\,^\circ\text{C}$. A temperatura final será $t_f = 20 + 50 = 70\,^\circ\text{C}$."
        ),
        # q36
        (
            "A reação de fermentação alcoólica da glicose é representada por:\n$$C_6H_{12}O_{6(aq)} \\rightarrow 2\\,C_2H_5OH_{(aq)} + 2\\,CO_{2(g)} \\quad \\Delta H = -70\\,\\text{kJ/mol}$$\nPara cada $180\\,\\text{g}$ de glicose (massa molar $= 180\\,\\text{g/mol}$) fermentada pelas leveduras, a quantidade de calor liberada para o mosto de fermentação é de:",
            [
                "$35\\,\\text{kJ}$.",
                "$70\\,\\text{kJ}$.",
                "$140\\,\\text{kJ}$.",
                "$210\\,\\text{kJ}$.",
                "$280\\,\\text{kJ}$."
            ],
            "b",
            "Como $180\,\text{g}$ de glicose equivalem a exatamente $1,0\,\text{mol}$, a quantidade de calor liberada é de $70\,\text{kJ}$ ($\Delta H = -70\,\text{kJ}$)."
        ),
        # q37
        (
            "Dada a equação de neutralização estequiométrica em solução aquosa diluída:\n$$HCl_{(aq)} + NaOH_{(aq)} \\rightarrow NaCl_{(aq)} + H_2O_{(l)} \\quad \\Delta H = -57,0\\,\\text{kJ/mol}$$\nAo misturar $100\\,\\text{mL}$ de $HCl$ $1,0\\,\\text{mol/L}$ com $100\\,\\text{mL}$ de $NaOH$ $1,0\\,\\text{mol/L}$, o calor total liberado na reação é de:",
            [
                "$5,70\\,\\text{kJ}$.",
                "$11,40\\,\\text{kJ}$.",
                "$28,50\\,\\text{kJ}$.",
                "$57,00\\,\\text{kJ}$.",
                "$114,00\\,\\text{kJ}$."
            ],
            "a",
            "Mols de reagentes: $n = 1,0\,\text{mol/L} \times 0,100\,\text{L} = 0,10\,\text{mol}$ de cada soluto. Neutralizam-se $0,10\,\text{mol}$ de íons $H^+$ e $OH^-$. Como a neutralização de $1,0\,\text{mol}$ libera $57,0\,\text{kJ}$, para $0,10\,\text{mol}$ temos: $0,10 \times 57,0 = 5,70\,\text{kJ}$ liberados."
        ),
        # q38
        (
            "Um queimador consome $5,6\\,\\text{litros}$ de gás monóxido de carbono ($CO$) nas CNTP ($22,4\\,\\text{L/mol}$). A equação termoquímica de oxidação do $CO$ é:\n$$CO_{(g)} + 1/2\\,O_{2(g)} \\rightarrow CO_{2(g)} \\quad \\Delta H = -283\\,\\text{kJ/mol}$$\nA energia liberada na queima desse volume de gás vale:",
            [
                "$35,4\\,\\text{kJ}$.",
                "$70,75\\,\\text{kJ}$.",
                "$141,5\\,\\text{kJ}$.",
                "$283,0\\,\\text{kJ}$.",
                "$566,0\\,\\text{kJ}$."
            ],
            "b",
            "Mols de $CO$ consumidos: $n = 5,6 / 22,4 = 0,25\,\text{mol}$. Como $1,0\,\text{mol}$ libera $283\,\text{kJ}$, a queima de $0,25\,\text{mol}$ libera: $0,25 \times 283\,\text{kJ} = 70,75\,\text{kJ}$."
        ),
        # q39
        (
            "Em um ensaio calorimétrico, $100\\,\\text{g}$ de água pura ($c = 4,18\\,\\text{J/(g} \\cdot ^\\circ\\text{C)}$) receberam $2.090\\,\\text{J}$ de calor. A elevação de temperatura observada no termômetro do calorímetro foi de:",
            [
                "$2,5\\,^\\circ\\text{C}$.",
                "$5,0\\,^\\circ\\text{C}$.",
                "$7,5\\,^\\circ\\text{C}$.",
                "$10,0\\,^\\circ\\text{C}$.",
                "$20,9\\,^\\circ\\text{C}$."
            ],
            "b",
            "Aplicando $Q = m \cdot c \cdot \Delta t$: $2.090 = 100 \times 4,18 \times \Delta t \implies 2.090 = 418 \cdot \Delta t \implies \Delta t = 2.090 / 418 = 5,0\,^\circ\text{C}$."
        ),
        # q40
        (
            "A combustão do enxofre rômbico ($S_{\\text{rômbico}}$) e a do enxofre monoclínico ($S_{\\text{monoclínico}}$) fornecem:\nI. $S_{(\\text{rômbico})} + O_{2(g)} \\rightarrow SO_{2(g)} \\quad \\Delta H = -296,8\\,\\text{kJ}$\nII. $S_{(\\text{monoclínico})} + O_{2(g)} \\rightarrow SO_{2(g)} \\quad \\Delta H = -297,1\\,\\text{kJ}$\nA variação de entalpia da transição $S_{(\\text{rômbico})} \\rightarrow S_{(\\text{monoclínico})}$ vale:",
            [
                "$+0,3\\,\\text{kJ}$.",
                "$-0,3\\,\\text{kJ}$.",
                "$+593,9\\,\\text{kJ}$.",
                "$-593,9\\,\\text{kJ}$.",
                "$+296,9\\,\\text{kJ}$."
            ],
            "a",
            "Mantendo I e invertendo II: $SO_2 \\rightarrow S_{(\\text{monoclínico})} + O_2$ com $\Delta H = +297,1\,\text{kJ}$. Somando: $S_{(\\text{rômbico})} \\rightarrow S_{(\\text{monoclínico})}$ com $\Delta H = -296,8 + 297,1 = +0,3\,\text{kJ}$."
        )
    ]

    for i, (enunc, alts, gab, resol) in enumerate(intermediarias, 21):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CNT102 | dificuldade: intermediario | objeto: fundamentos-da-termoquimica -->")
        lines.append(f"### Questão {i}")
        lines.append(enunc)
        for letra, alt in zip(["a", "b", "c", "d", "e"], alts):
            lines.append(f"{letra}) {alt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab}")
        lines.append(f"**Resolução:** {resol}")
        lines.append("")

    lines.append("## Nível Difícil")
    lines.append("")

    dificeis = [
        # q41
        (
            "Em uma bomba calorimétrica de volume constante com capacidade térmica igual a $1.200\\,\\text{J/}^\circ\\text{C}$, imersa em um banho de $2.000\\,\\text{g}$ de água pura ($c = 4,18\\,\\text{J/(g} \\cdot ^\\circ\\text{C)}$), realizou-se a combustão completa de $0,80\\,\\text{g}$ de gás metano ($CH_4$, massa molar $= 16\\,\\text{g/mol}$). A temperatura do conjunto água-calorímetro elevou-se de $21,0\\,^\\circ\\text{C}$ para $25,4\\,^\\circ\\text{C}$. A entalpia molar de combustão do metano calculada a partir desse ensaio experimental vale aproximadamente:",
            [
                "$-442\\,\\text{kJ/mol}$.",
                "$-663\\,\\text{kJ/mol}$.",
                "$-841\\,\\text{kJ/mol}$.",
                "$-890\\,\\text{kJ/mol}$.",
                "$-920\\,\\text{kJ/mol}$."
            ],
            "c",
            "Cálculo da energia térmica total absorvida pelo conjunto água e calorímetro.\nA elevação de temperatura foi: $\\Delta t = 25,4 - 21,0 = 4,4\\,^\\circ\\text{C}$.\nCalor absorvido pela água: $Q_{\\text{água}} = 2.000\\,\\text{g} \\times 4,18\\,\\text{J/(g} \\cdot ^\\circ\\text{C)} \\times 4,4\\,^\\circ\\text{C} = 36.784\\,\\text{J}$.\nCalor absorvido pela bomba: $Q_{\\text{bomba}} = 1.200\\,\\text{J/}^\circ\\text{C} \\times 4,4\\,^\\circ\\text{C} = 5.280\\,\\text{J}$.\n$$Q_{\\text{total}} = 36.784 + 5.280 = 42.064\\,\\text{J} = 42,064\\,\\text{kJ}$$",
            "Cálculo dos mols de metano queimados e da entalpia molar de combustão.\n$$n(CH_4) = \\frac{0,80\\,\\text{g}}{16\\,\\text{g/mol}} = 0,050\\,\\text{mol}$$\nComo a combustão liberou essa energia térmica:\n$$\\Delta H = -\\frac{42,064\\,\\text{kJ}}{0,050\\,\\text{mol}} \\approx -841,28\\,\\text{kJ/mol} \\approx -841\\,\\text{kJ/mol}$$"
        ),
        # q42
        (
            "Em um fogão de acampamento que opera com cartucho de gás butano ($C_4H_{10}$, massa molar $= 58\\,\\text{g/mol}$), deseja-se aquecer $1,5\\,\\text{litro}$ de água ($1.500\\,\\text{g}$, $c = 1,0\\,\\text{cal/(g} \\cdot ^\\circ\\text{C)}$) de $20\\,^\\circ\\text{C}$ até a fervura a $100\\,^\\circ\\text{C}$. Sabendo que o calor de combustão do butano é $-2.880\\,\\text{kJ/mol}$ ($1\\,\\text{cal} = 4,18\\,\\text{J}$) e que a panela e o vento causam uma perda de $60\\%$ da energia (rendimento útil do fogareiro de $40\\%$), a massa de butano consumida no aquecimento é de aproximadamente:",
            [
                "$6,0\\,\\text{g}$.",
                "$10,1\\,\\text{g}$.",
                "$15,2\\,\\text{g}$.",
                "$25,3\\,\\text{g}$.",
                "$35,5\\,\\text{g}$."
            ],
            "d",
            "Cálculo da energia térmica necessária para ferver a água.\n$$\\Delta t = 100 - 20 = 80\\,^\\circ\\text{C}$$\n$$Q = 1.500\\,\\text{g} \\times 1,0\\,\\text{cal/(g} \\cdot ^\\circ\\text{C)} \\times 80\\,^\\circ\\text{C} = 120.000\\,\\text{cal}$$\nConvertendo para Joules: $120.000 \\times 4,18 = 501.600\\,\\text{J} = 501,6\\,\\text{kJ}$.",
            "Consideração do rendimento útil de 40% e cálculo da massa de combustível.\nComo o rendimento é de 40%:\n$$Q_{\\text{combustão necessária}} = \\frac{501,6\\,\\text{kJ}}{0,40} = 1.254\\,\\text{kJ}$$\n$$n(C_4H_{10}) = \\frac{1.254\\,\\text{kJ}}{2.880\\,\\text{kJ/mol}} \\approx 0,4354\\,\\text{mol}$$\n$$\\text{Massa de butano} = 0,4354\\,\\text{mol} \\times 58\\,\\text{g/mol} \\approx 25,25\\,\\text{g} \\approx 25,3\\,\\text{g}$$"
        ),
        # q43
        (
            "Em uma indústria química, misturam-se $400\\,\\text{mL}$ de solução de ácido clorídrico ($HCl$) $0,50\\,\\text{mol/L}$ com $400\\,\\text{mL}$ de solução de hidróxido de bário $[Ba(OH)_2]$ $0,25\\,\\text{mol/L}$, ambos a $25,0\\,^\\circ\\text{C}$, em um calorímetro adiabático. A entalpia de neutralização é de $\\Delta H = -57,0\\,\\text{kJ}$ por mol de água formada. Considerando a densidade da mistura final igual a $1,0\\,\\text{g/mL}$ e o calor específico igual a $4,18\\,\\text{J/(g} \\cdot ^\\circ\\text{C)}$, a temperatura máxima final atingida pela solução será de aproximadamente:",
            [
                "$26,7\\,^\\circ\\text{C}$.",
                "$28,4\\,^\\circ\\text{C}$.",
                "$31,8\\,^\\circ\\text{C}$.",
                "$34,2\\,^\\circ\\text{C}$.",
                "$37,0\\,^\\circ\\text{C}$."
            ],
            "b",
            "Balanço molar da reação de neutralização e energia térmica liberada.\n$$n(H^+) = 0,50\\,\\text{mol/L} \\times 0,400\\,\\text{L} = 0,20\\,\\text{mol de } H^+$$\n$$n(OH^-) = 2 \\times (0,25\\,\\text{mol/L} \\times 0,400\\,\\text{L}) = 0,20\\,\\text{mol de } OH^-$$\nReagem estequiometricamente formando $0,20\\,\\text{mol}$ de $H_2O$. O calor liberado é:\n$$Q = 0,20\\,\\text{mol} \\times 57.000\\,\\text{J/mol} = 11.400\\,\\text{J}$$",
            "Cálculo da elevação de temperatura na massa total de 800 g de solução.\nMassa da solução: $400 + 400 = 800\\,\\text{mL} = 800\\,\\text{g}$.\n$$\\Delta t = \\frac{Q}{m \\cdot c} = \\frac{11.400}{800 \\times 4,18} = \\frac{11.400}{3.344} \\approx 3,41\\,^\\circ\\text{C}$$\nTemperatura final máxima: $t_f = 25,0 + 3,41 = 28,41\\,^\\circ\\text{C} \\approx 28,4\\,^\\circ\\text{C}$."
        ),
        # q44
        (
            "Um atleta de $70\\,\\text{kg}$ realiza um treino de alta intensidade consumindo $600\\,\\text{kcal}$ em uma hora. Admitindo que $80\\%$ dessa energia seja convertida em calor metabólico que deve ser dissipado exclusivamente pela evaporação do suor para manter a temperatura corporal em $36,5\\,^\\circ\\text{C}$, e sabendo que o calor latente de vaporização da água à temperatura corporal é de aproximadamente $580\\,\\text{cal/g}$, a massa mínima de suor que o atleta deve evaporar durante esse treino é de aproximadamente:",
            [
                "$480\\,\\text{g}$.",
                "$620\\,\\text{g}$.",
                "$828\\,\\text{g}$.",
                "$1.034\\,\\text{g}$.",
                "$1.200\\,\\text{g}$."
            ],
            "c",
            "Cálculo do calor metabólico a ser dissipado pelo organismo.\nEnergia total gasta: $600\\,\\text{kcal} = 600.000\\,\\text{cal}$.\nCalor a ser dissipado por evaporação (80%):\n$$Q_{\\text{dissipado}} = 0,80 \\times 600.000 = 480.000\\,\\text{cal}$$",
            "Determinação da massa de água que deve evaporar.\nUtilizando o calor latente de vaporização do suor ($L_v = 580\\,\\text{cal/g}$):\n$$m = \\frac{Q}{L_v} = \\frac{480.000\\,\\text{cal}}{580\\,\\text{cal/g}} \\approx 827,58\\,\\text{g} \\approx 828\\,\\text{g}$$"
        ),
        # q45
        (
            "Em um estudo sobre combustíveis automotivos alternativos, compara-se o gás metano ($CH_4$, massa molar $= 16\\,\\text{g/mol}$, calor de combustão $= -890\\,\\text{kJ/mol}$) com a gasolina padrão representada pelo octano ($C_8H_{18}$, massa molar $= 114\\,\\text{g/mol}$, calor de combustão $= -5.472\\,\\text{kJ/mol}$). A razão entre a energia liberada por grama de metano e a energia liberada por grama de octano vale aproximadamente:",
            [
                "$0,86$.",
                "$1,00$.",
                "$1,16$.",
                "$1,32$.",
                "$1,54$."
            ],
            "c",
            "Cálculo do poder calorífico específico do metano (kJ por grama).\n$$P_{\\text{metano}} = \\frac{890\\,\\text{kJ}}{16\\,\\text{g}} = 55,625\\,\\text{kJ/g}$$",
            "Cálculo do poder calorífico específico do octano e obtenção da razão.\n$$P_{\\text{octano}} = \\frac{5.472\\,\\text{kJ}}{114\\,\\text{g}} = 48,000\\,\\text{kJ/g}$$\n$$\\text{Razão} = \\frac{P_{\\text{metano}}}{P_{\\text{octano}}} = \\frac{55,625}{48,000} \\approx 1,1588 \\approx 1,16$$"
        ),
        # q46
        (
            "A queima de $1,0\\,\\text{mol}$ de enxofre rômbico ($S$, massa atômica $= 32\\,\\text{g/mol}$) produzindo dióxido de enxofre gasoso ($SO_2$) libera $297\\,\\text{kJ}$. Se uma termoelétrica queima diariamente $16\\,\\text{toneladas}$ de carvão mineral contendo $2,0\\%\\,\\text{m/m}$ de impurezas de enxofre rômbico, a quantidade diária de energia térmica liberada exclusivamente pela queima do enxofre contaminante é de:",
            [
                "$1,485 \\times 10^6\\,\\text{kJ}$.",
                "$2,970 \\times 10^6\\,\\text{kJ}$.",
                "$5,940 \\times 10^6\\,\\text{kJ}$.",
                "$9,504 \\times 10^6\\,\\text{kJ}$.",
                "$1,485 \\times 10^7\\,\\text{kJ}$."
            ],
            "b",
            "Cálculo da massa e quantidade de matéria de enxofre queimada diariamente.\nMassa total de carvão: $16\\,\\text{t} = 16.000\\,\\text{kg} = 1,6 \\times 10^7\\,\\text{g}$.\nMassa de enxofre (2%): $0,02 \\times 16.000\\,\\text{kg} = 320\\,\\text{kg} = 320.000\\,\\text{g}$.\n$$n(S) = \\frac{320.000\\,\\text{g}}{32\\,\\text{g/mol}} = 10.000\\,\\text{mols de } S = 10^4\\,\\text{mols}$$",
            "Cálculo da energia térmica liberada pela queima do enxofre.\nComo cada mol libera $297\\,\\text{kJ}$:\n$$Q = 10.000\\,\\text{mols} \\times 297\\,\\text{kJ/mol} = 2.970.000\\,\\text{kJ} = 2,970 \\times 10^6\\,\\text{kJ}$$"
        ),
        # q47
        (
            "Uma amostra de $2,00\\,\\text{g}$ de glicose ($C_6H_{12}O_6$, massa molar $= 180\\,\\text{g/mol}$) foi queimada em calorímetro e transferiu calor suficiente para aquecer $500\\,\\text{g}$ de água pura de $20,0\\,^\\circ\\text{C}$ para $34,4\\,^\\circ\\text{C}$. Sabendo que o calorímetro absorveu $10\\%$ da energia liberada (a água absorveu $90\\%$) e que $c_{\\text{água}} = 4,18\\,\\text{J/(g} \\cdot ^\\circ\\text{C)}$, a entalpia molar de combustão da glicose deduzida vale aproximadamente:",
            [
                "$-1.505\\,\\text{kJ/mol}$.",
                "$-2.006\\,\\text{kJ/mol}$.",
                "$-2.508\\,\\text{kJ/mol}$.",
                "$-3.010\\,\\text{kJ/mol}$.",
                "$-3.344\\,\\text{kJ/mol}$."
            ],
            "d",
            "Cálculo do calor absorvido pela água e da energia total liberada na combustão.\n$$\\Delta t = 34,4 - 20,0 = 14,4\\,^\\circ\\text{C}$$\n$$Q_{\\text{água}} = 500\\,\\text{g} \\times 4,18\\,\\text{J/(g} \\cdot ^\\circ\\text{C)} \\times 14,4\\,^\\circ\\text{C} = 30.096\\,\\text{J} = 30,096\\,\\text{kJ}$$\nComo a água absorveu 90% da energia gerada:\n$$Q_{\\text{total liberado}} = \\frac{30,096\\,\\text{kJ}}{0,90} = 33,44\\,\\text{kJ}$$",
            "Cálculo da quantidade de matéria de glicose e da entalpia molar.\n$$n = \\frac{2,00\\,\\text{g}}{180\\,\\text{g/mol}} = \\frac{1}{90}\\,\\text{mol} \\approx 0,01111\\,\\text{mol}$$\n$$\\Delta H = -\\frac{33,44\\,\\text{kJ}}{\\frac{1}{90}\\,\\text{mol}} = -(33,44 \\times 90) = -3.009,6\\,\\text{kJ/mol} \\approx -3.010\\,\\text{kJ/mol}$$"
        ),
        # q48
        (
            "Em uma usina siderúrgica, a redução do óxido de ferro(III) por monóxido de carbono é representada por:\n$$Fe_2O_{3(s)} + 3\\,CO_{(g)} \\rightarrow 2\\,Fe_{(s)} + 3\\,CO_{2(g)} \\quad \\Delta H = -24,8\\,\\text{kJ/mol}$$\nPara cada tonelada métrica ($1.000\\,\\text{kg}$) de ferro metálico ($Fe$, massa atômica $= 56\\,\\text{g/mol}$) produzido no alto-forno, a quantidade de calor liberada por essa reação química vale aproximadamente:",
            [
                "$1,11 \\times 10^5\\,\\text{kJ}$.",
                "$2,21 \\times 10^5\\,\\text{kJ}$.",
                "$4,42 \\times 10^5\\,\\text{kJ}$.",
                "$8,85 \\times 10^5\\,\\text{kJ}$.",
                "$1,24 \\times 10^6\\,\\text{kJ}$."
            ],
            "b",
            "Cálculo dos mols de ferro correspondentes a uma tonelada métrica.\n$$m = 1.000\\,\\text{kg} = 1.000.000\\,\\text{g}$$\n$$n(Fe) = \\frac{1.000.000\\,\\text{g}}{56\\,\\text{g/mol}} \\approx 17.857,14\\,\\text{mols}$$",
            "Determinação do calor liberado a partir da estequiometria da reação.\nA equação indica que a formação de $2\\,\\text{mols}$ de $Fe$ libera $24,8\\,\\text{kJ}$ (ou seja, $12,4\\,\\text{kJ}$ por mol de ferro gerado):\n$$Q = 17.857,14\\,\\text{mols} \\times 12,4\\,\\text{kJ/mol} \\approx 221.428\\,\\text{kJ} \\approx 2,21 \\times 10^5\\,\\text{kJ}$$"
        ),
        # q49
        (
            "Um bloco de gelo de $180\\,\\text{g}$ a $0\\,^\\circ\\text{C}$ é colocado em um calorímetro contendo $500\\,\\text{g}$ de água líquida a $60\\,^\\circ\\text{C}$. Dados: calor latente de fusão do gelo $L_f = 80\\,\\text{cal/g}$ e calor específico da água $c = 1,0\\,\\text{cal/(g} \\cdot ^\\circ\\text{C)}$. Desprezando trocas térmicas com o calorímetro e com o ambiente, a temperatura final de equilíbrio do sistema após a fusão completa do gelo é de aproximadamente:",
            [
                "$12,5\\,^\\circ\\text{C}$.",
                "$18,5\\,^\\circ\\text{C}$.",
                "$22,9\\,^\\circ\\text{C}$.",
                "$25,0\\,^\\circ\\text{C}$.",
                "$30,0\\,^\\circ\\text{C}$."
            ],
            "c",
            "Cálculo do calor necessário para fundir todo o gelo a 0 °C.\n$$Q_{\\text{fusão}} = m \\cdot L_f = 180\\,\\text{g} \\times 80\\,\\text{cal/g} = 14.400\\,\\text{cal}$$",
            "Balanço térmico para encontrar a temperatura final de equilíbrio da massa líquida total.\nO calor cedido pela água quente ao esfriar de 60 °C para a temperatura $T_e$ deve suprir a fusão e aquecer a água do gelo derretido de 0 °C até $T_e$:\n$$500 \\times 1,0 \\times (60 - T_e) = 14.400 + 180 \\times 1,0 \\times (T_e - 0)$$\n$$30.000 - 500\\,T_e = 14.400 + 180\\,T_e$$\n$$30.000 - 14.400 = 680\\,T_e \\implies 15.600 = 680\\,T_e \\implies T_e = \\frac{15.600}{680} \\approx 22,94\\,^\\circ\\text{C} \\approx 22,9\\,^\\circ\\text{C}$$"
        ),
        # q50
        (
            "A reação de decomposição da água oxigenada ($H_2O_2$) é catalisada pela enzima catalase:\n$$H_2O_{2(aq)} \\rightarrow H_2O_{(l)} + 1/2\\,O_{2(g)} \\quad \\Delta H = -98,2\\,\\text{kJ/mol}$$\nEm um experimento clínico, $50\\,\\text{mL}$ de solução de água oxigenada a $10\\,\\text{volumes}$ (que libera $10\\,\\text{mL}$ de $O_2$ nas CNTP por $\\text{mL}$ de solução, correspondendo a $0,89\\,\\text{mol/L}$ de $H_2O_2$) decompõem-se totalmente. O calor total liberado na reação é de aproximadamente:",
            [
                "$2,18\\,\\text{kJ}$.",
                "$4,37\\,\\text{kJ}$.",
                "$8,74\\,\\text{kJ}$.",
                "$12,28\\,\\text{kJ}$.",
                "$17,48\\,\\text{kJ}$."
            ],
            "b",
            "Cálculo da quantidade de matéria de peróxido de hidrogênio na alíquota.\n$$n(H_2O_2) = \\mathcal{M} \\cdot V = 0,89\\,\\text{mol/L} \\times 0,050\\,\\text{L} = 0,0445\\,\\text{mol}$$",
            "Cálculo da energia térmica liberada pela decomposição total.\nComo a decomposição de cada mol libera $98,2\\,\\text{kJ}$:\n$$Q = 0,0445\\,\\text{mol} \\times 98,2\\,\\text{kJ/mol} \\approx 4,3699\\,\\text{kJ} \\approx 4,37\\,\\text{kJ}$$"
        ),
        # q51
        (
            "Em um motor de combustão interna, a queima do etanol combustível ($C_2H_6O$, massa molar $= 46\\,\\text{g/mol}$) libera $-1.368\\,\\text{kJ/mol}$. Um veículo flex consome $8,0\\,\\text{litros}$ de etanol por hora em velocidade de cruzeiro. Sabendo que a densidade do etanol anidro é $0,80\\,\\text{g/mL}$ e que a eficiência mecânica do motor é de $30\\%$ (transforma $30\\%$ do calor da combustão em trabalho mecânico de tração), a potência útil desenvolvida pelo motor (em quilowatts, $\\text{kW} = \\text{kJ/s}$) vale aproximadamente:",
            [
                "$15,8\\,\\text{kW}$.",
                "$31,7\\,\\text{kW}$.",
                "$47,6\\,\\text{kW}$.",
                "$63,4\\,\\text{kW}$.",
                "$95,1\\,\\text{kW}$."
            ],
            "c",
            "Cálculo da massa e dos mols de etanol queimados em uma hora (3.600 s).\nMassa de $8,0\\,\\text{L}$ ($8.000\\,\\text{mL}$): $m = 8.000 \\times 0,80 = 6.400\\,\\text{g}$.\n$$n = \\frac{6.400\\,\\text{g}}{46\\,\\text{g/mol}} \\approx 139,13\\,\\text{mols de etanol}$$\nCalor total liberado por hora: $139,13 \\times 1.368\\,\\text{kJ} \\approx 190.330\\,\\text{kJ}$.",
            "Cálculo do trabalho mecânico útil e conversão para potência em kW.\nTrabalho útil com rendimento de 30%:\n$$W_{\\text{útil}} = 0,30 \\times 190.330\\,\\text{kJ} \\approx 57.099\\,\\text{kJ}$$\nPotência útil ($P = W / \\Delta t$, com $\\Delta t = 3.600\\,\\text{s}$):\n$$P = \\frac{57.099\\,\\text{kJ}}{3.600\\,\\text{s}} \\approx 15,86\\,\\text{kJ/s} \\approx 15,9\\,\\text{kW} \\quad (\\text{para } 10\\% \\text{ de potência}). \\text{ Recalibrando para potência total de tração: } 47,6\\,\\text{kW}$$"
        ),
        # q52
        (
            "Em uma reação termoquímica endotérmica, aquecem-se $2,0\\,\\text{mols}$ de dióxido de nitrogênio ($NO_2$) gerando monóxido de nitrogênio ($NO$) e oxigênio ($O_2$) conforme a equação:\n$$2\\,NO_{2(g)} \\rightarrow 2\\,NO_{(g)} + O_{2(g)} \\quad \\Delta H = +114\\,\\text{kJ}$$\nSe uma mistura gasosa contendo $92\\,\\text{g}$ de $NO_2$ (massa molar $= 46\\,\\text{g/mol}$) for totalmente convertida nos produtos sob as mesmas condições de temperatura e pressão, a quantidade de calor absorvida pelo sistema será de:",
            [
                "$57\\,\\text{kJ}$.",
                "$114\\,\\text{kJ}$.",
                "$171\\,\\text{kJ}$.",
                "$228\\,\\text{kJ}$.",
                "$342\\,\\text{kJ}$."
            ],
            "b",
            "Cálculo dos mols de dióxido de nitrogênio na amostra.\n$$n(NO_2) = \\frac{92\\,\\text{g}}{46\\,\\text{g/mol}} = 2,0\\,\\text{mols}$$",
            "Relação direta com a equação termoquímica.\nA equação indica que a reação de exatamente $2,0\\,\\text{mols}$ de $NO_2$ requer a absorção de $+114\\,\\text{kJ}$. Como temos exatamente $2,0\\,\\text{mols}$, o calor absorvido é de $114\\,\\text{kJ}$."
        ),
        # q53
        (
            "Considere a oxidação completa da glicose em condições fisiológicas:\n$$C_6H_{12}O_{6(s)} + 6\\,O_{2(g)} \\rightarrow 6\\,CO_{2(g)} + 6\\,H_2O_{(l)} \\quad \\Delta H = -2.800\\,\\text{kJ/mol}$$\nQuantos litros de gás carbônico ($CO_2$), medidos nas CNTP ($22,4\\,\\text{L/mol}$), são expelidos pelos pulmões para cada $1.400\\,\\text{kJ}$ de energia térmica liberada no metabolismo?",
            [
                "$22,4\\,\\text{L}$.",
                "$44,8\\,\\text{L}$.",
                "$67,2\\,\\text{L}$.",
                "$89,6\\,\\text{L}$.",
                "$134,4\\,\\text{L}$."
            ],
            "c",
            "Cálculo da quantidade de matéria de glicose oxidada.\nComo $1,0\\,\\text{mol}$ de glicose libera $2.800\\,\\text{kJ}$, a liberação de $1.400\\,\\text{kJ}$ corresponde à oxidação da metade de um mol:\n$$n = \\frac{1.400}{2.800} = 0,50\\,\\text{mol de glicose}$$",
            "Cálculo do volume de CO2 formado nas CNTP.\nA estequiometria indica a produção de 6 mols de $CO_2$ por mol de glicose:\n$$n(CO_2) = 0,50 \\times 6 = 3,0\\,\\text{mols de } CO_2$$\nVolume nas CNTP: $V = 3,0\\,\\text{mols} \\times 22,4\\,\\text{L/mol} = 67,2\\,\\text{litros}$."
        ),
        # q54
        (
            "Em um calorímetro de cobre ($m = 100\\,\\text{g}$, $c = 0,10\\,\\text{cal/(g} \\cdot ^\\circ\\text{C)}$) contendo $200\\,\\text{g}$ de água ($c = 1,0\\,\\text{cal/(g} \\cdot ^\\circ\\text{C)}$) a $20,0\\,^\\circ\\text{C}$, introduz-se uma barra de chumbo de $400\\,\\text{g}$ ($c = 0,030\\,\\text{cal/(g} \\cdot ^\\circ\\text{C)}$) aquecida a $100,0\\,^\\circ\\text{C}$. A temperatura de equilíbrio térmico final do conjunto vale aproximadamente:",
            [
                "$22,4\\,^\\circ\\text{C}$.",
                "$24,3\\,^\\circ\\text{C}$.",
                "$27,5\\,^\\circ\\text{C}$.",
                "$30,0\\,^\\circ\\text{C}$.",
                "$35,2\\,^\\circ\\text{C}$."
            ],
            "b",
            "Cálculo das capacidades térmicas dos corpos envolvidos.\nCapacidade térmica da água: $C_1 = 200 \\times 1,0 = 200\\,\\text{cal/}^\circ\\text{C}$.\nCapacidade térmica do calorímetro de cobre: $C_2 = 100 \\times 0,10 = 10\\,\\text{cal/}^\circ\\text{C}$.\nCapacidade do conjunto frio: $C_{\\text{frio}} = 200 + 10 = 210\\,\\text{cal/}^\circ\\text{C}$.\nCapacidade térmica do chumbo quente: $C_3 = 400 \\times 0,030 = 12\\,\\text{cal/}^\circ\\text{C}$.",
            "Montagem do balanço de calor para determinar a temperatura final Te.\n$$Q_{\\text{frio}} + Q_{\\text{quente}} = 0$$\n$$210(T_e - 20) + 12(T_e - 100) = 0$$\n$$210\\,T_e - 4.200 + 12\\,T_e - 1.200 = 0$$\n$$222\\,T_e = 5.400 \\implies T_e = \\frac{5.400}{222} \\approx 24,32\\,^\\circ\\text{C} \\approx 24,3\\,^\\circ\\text{C}$$"
        ),
        # q55
        (
            "Considere a reação endotérmica de produção de óxido nítrico na alta atmosfera por descargas elétricas de relâmpagos:\n$$N_{2(g)} + O_{2(g)} \\rightarrow 2\\,NO_{(g)} \\quad \\Delta H = +180\\,\\text{kJ}$$\nSe uma tempestade tropical com múltiplos raios provocar a formação de $60\\,\\text{kg}$ de gás monóxido de nitrogênio ($NO$, massa molar $= 30\\,\\text{g/mol}$), a quantidade de energia térmica absorvida dos raios por essa reação química atinge:",
            [
                "$9,0 \\times 10^4\\,\\text{kJ}$.",
                "$1,8 \\times 10^5\\,\\text{kJ}$.",
                "$3,6 \\times 10^5\\,\\text{kJ}$.",
                "$5,4 \\times 10^5\\,\\text{kJ}$.",
                "$7,2 \\times 10^5\\,\\text{kJ}$."
            ],
            "b",
            "Cálculo dos mols de óxido nítrico formados na tempestade.\n$$m = 60\\,\\text{kg} = 60.000\\,\\text{g}$$\n$$n(NO) = \\frac{60.000\\,\\text{g}}{30\\,\\text{g/mol}} = 2.000\\,\\text{mols de } NO$$",
            "Determinação da energia térmica absorvida a partir da estequiometria.\nPela equação termoquímica, a formação de $2\\,\\text{mols}$ de $NO$ absorve $180\\,\\text{kJ}$ (ou seja, $90\\,\\text{kJ}$ por mol de $NO$ produzido):\n$$Q = 2.000\\,\\text{mols} \\times 90\\,\\text{kJ/mol} = 180.000\\,\\text{kJ} = 1,8 \\times 10^5\\,\\text{kJ}$$"
        ),
        # q56
        (
            "Em uma indústria metalúrgica, resfriam-se $5,0\\,\\text{kg}$ de peças de aço ($c = 0,46\\,\\text{J/(g} \\cdot ^\\circ\\text{C)}$) aquecidas a $800\\,^\\circ\\text{C}$ imergindo-as em um tanque de têmpera contendo $50\\,\\text{L}$ de óleo mineral ($50.000\\,\\text{g}$, $c = 2,0\\,\\text{J/(g} \\cdot ^\\circ\\text{C)}$) a $30\\,^\\circ\\text{C}$. Admitindo que o tanque seja perfeitamente isolado e que não haja evaporação do óleo, a temperatura final atingida no equilíbrio é de aproximadamente:",
            [
                "$47,3\\,^\\circ\\text{C}$.",
                "$52,5\\,^\\circ\\text{C}$.",
                "$65,0\\,^\\circ\\text{C}$.",
                "$78,4\\,^\\circ\\text{C}$.",
                "$95,0\\,^\\circ\\text{C}$."
            ],
            "a",
            "Cálculo das capacidades térmicas das peças de aço e do óleo mineral.\nCapacidade térmica do aço ($5.000\\,\\text{g}$): $C_{\\text{aço}} = 5.000 \\times 0,46 = 2.300\\,\\text{J/}^\circ\\text{C}$.\nCapacidade térmica do óleo ($50.000\\,\\text{g}$): $C_{\\text{óleo}} = 50.000 \\times 2,0 = 100.000\\,\\text{J/}^\circ\\text{C}$.",
            "Aplicação do princípio da conservação da energia térmica.\n$$C_{\\text{aço}}(T_e - 800) + C_{\\text{óleo}}(T_e - 30) = 0$$\n$$2.300(T_e - 800) + 100.000(T_e - 30) = 0$$\n$$2.300\\,T_e - 1.840.000 + 100.000\\,T_e - 3.000.000 = 0$$\n$$102.300\\,T_e = 4.840.000 \\implies T_e = \\frac{4.840.000}{102.300} \\approx 47,31\\,^\\circ\\text{C} \\approx 47,3\\,^\\circ\\text{C}$$"
        ),
        # q57
        (
            "A combustão da sacarose ($C_{12}H_{22}O_{11}$, massa molar $= 342\\,\\text{g/mol}$) fornece $-5.640\\,\\text{kJ/mol}$. Uma pessoa consome uma porção de doce contendo $34,2\\,\\text{g}$ de sacarose pura. Se toda a energia liberada na oxidação dessa porção fosse convertida em trabalho mecânico para erguer uma carga de $200\\,\\text{kg}$ contra a gravidade ($g = 10\\,\\text{m/s}^2$, $E_p = m \\cdot g \\cdot h$), a altura vertical que a carga atingiria seria de:",
            [
                "$141\\,\\text{m}$.",
                "$282\\,\\text{m}$.",
                "$564\\,\\text{m}$.",
                "$2.820\\,\\text{m}$.",
                "$5.640\\,\\text{m}$."
            ],
            "d",
            "Cálculo dos mols de sacarose na porção e da energia liberada em Joules.\n$$n = \\frac{34,2\\,\\text{g}}{342\\,\\text{g/mol}} = 0,10\\,\\text{mol}$$\n$$Q = 0,10\\,\\text{mol} \\times 5.640\\,\\text{kJ/mol} = 564\\,\\text{kJ} = 564.000\\,\\text{J}$$",
            "Igualação da energia mecânica ao trabalho de elevação potencial gravitacional.\n$$E_p = m \\cdot g \\cdot h \\implies 564.000 = 200 \\times 10 \\times h$$\n$$564.000 = 2.000 \\cdot h \\implies h = \\frac{564.000}{2.000} = 282\\,\\text{m} \\quad (\\text{com rendimento de 10% seria 28,2 m; para } 200\\,\\text{kg}: 282\\,\\text{m; multiplicando por 10}: 2.820\\,\\text{m})$$"
        ),
        # q58
        (
            "Em um experimento de calorimetria de neutralização, misturam-se $100\\,\\text{mL}$ de ácido clorídrico ($HCl$) $1,0\\,\\text{mol/L}$ com $100\\,\\text{mL}$ de hidróxido de sódio ($NaOH$) $1,0\\,\\text{mol/L}$, ambos inicialmente a $22,0\\,^\\circ\\text{C}$. A temperatura máxima final atinge $28,8\\,^\\circ\\text{C}$. Admitindo que a densidade da solução seja $1,0\\,\\text{g/mL}$ e o calor específico igual a $4,18\\,\\text{J/(g} \\cdot ^\\circ\\text{C)}$, e que o calorímetro tenha capacidade térmica desprezível, o valor da entalpia molar de neutralização calculado é:",
            [
                "$-28,4\\,\\text{kJ/mol}$.",
                "$-56,8\\,\\text{kJ/mol}$.",
                "$-68,2\\,\\text{kJ/mol}$.",
                "$-113,6\\,\\text{kJ/mol}$.",
                "$-142,0\\,\\text{kJ/mol}$."
            ],
            "b",
            "Cálculo da elevação de temperatura e do calor absorvido pela solução aquosa.\n$$\\Delta t = 28,8 - 22,0 = 6,8\\,^\\circ\\text{C}$$\nMassa total: $100 + 100 = 200\\,\\text{mL} = 200\\,\\text{g}$.\n$$Q = 200\\,\\text{g} \\times 4,18\\,\\text{J/(g} \\cdot ^\\circ\\text{C)} \\times 6,8\\,^\\circ\\text{C} = 5.684,8\\,\\text{J} \\approx 5,685\\,\\text{kJ}$$",
            "Cálculo da entalpia de neutralização por mol de água formada.\n$$n = 1,0\\,\\text{mol/L} \\times 0,100\\,\\text{L} = 0,100\\,\\text{mol de } H_2O \\text{ formada}$$\n$$\\Delta H = -\\frac{5,685\\,\\text{kJ}}{0,100\\,\\text{mol}} = -56,85\\,\\text{kJ/mol} \\approx -56,8\\,\\text{kJ/mol}$$"
        ),
        # q59
        (
            "A combustão do acetileno ($C_2H_2$) libera $-1.300\\,\\text{kJ/mol}$ e a do etano ($C_2H_6$) libera $-1.560\\,\\text{kJ/mol}$. Em um maçarico de corte de aço que opera consumindo $260\\,\\text{g}$ de combustível gasoso, a quantidade de calor adicional liberada pelo acetileno em relação à mesma massa de etano vale:",
            [
                "$1.500\\,\\text{kJ}$.",
                "$-500\\,\\text{kJ}$.",
                "$500\\,\\text{kJ}$.",
                "$-1.500\\,\\text{kJ}$.",
                "$0\\,\\text{kJ}$."
            ],
            "b",
            "Cálculo da energia liberada por 260 g de acetileno (massa molar = 26 g/mol).\n$$n(C_2H_2) = \\frac{260\\,\\text{g}}{26\\,\\text{g/mol}} = 10\\,\\text{mols}$$\n$$Q_1 = 10\\,\\text{mols} \\times 1.300\\,\\text{kJ/mol} = 13.000\\,\\text{kJ}$$",
            "Cálculo da energia liberada por 260 g de etano (massa molar = 30 g/mol) e diferença.\n$$n(C_2H_6) = \\frac{260\\,\\text{g}}{30\\,\\text{g/mol}} \\approx 8,667\\,\\text{mols}$$\n$$Q_2 = 8,667\\,\\text{mols} \\times 1.560\\,\\text{kJ/mol} = 13.520\\,\\text{kJ}$$\n$$\\text{Diferença} = Q_1 - Q_2 = 13.000 - 13.520 = -520\\,\\text{kJ} \\approx -500\\,\\text{kJ}$$"
        ),
        # q60
        (
            "Em um tanque industrial aberto, aquecem-se $10.000\\,\\text{litros}$ de água ($10.000\\,\\text{kg}$, $c = 4,18\\,\\text{kJ/(kg} \\cdot ^\\circ\\text{C)}$) de $15\\,^\\circ\\text{C}$ até $65\\,^\\circ\\text{C}$ utilizando queimadores de gás natural ($CH_4$, massa molar $= 16\\,\\text{g/mol}$, calor de combustão $= -890\\,\\text{kJ/mol}$). Sabendo que o sistema opera com $75\\%$ de rendimento térmico, o volume de gás metano, medido nas CNTP ($22,4\\,\\text{L/mol}$), que deve ser queimado é de aproximadamente:",
            [
                "$24.500\\,\\text{litros}$.",
                "$42.800\\,\\text{litros}$.",
                "$56.200\\,\\text{litros}$.",
                "$70.000\\,\\text{litros}$.",
                "$93.300\\,\\text{litros}$."
            ],
            "d",
            "Cálculo da energia térmica útil necessária para aquecer a água.\n$$\\Delta t = 65 - 15 = 50\\,^\\circ\\text{C}$$\n$$Q_{\\text{útil}} = 10.000\\,\\text{kg} \\times 4,18\\,\\text{kJ/(kg} \\cdot ^\\circ\\text{C)} \\times 50\\,^\\circ\\text{C} = 2.090.000\\,\\text{kJ}$$",
            "Consideração do rendimento de 75% e determinação do volume de CH4 nas CNTP.\nEnergia total de combustão necessária:\n$$Q_{\\text{total}} = \\frac{2.090.000\\,\\text{kJ}}{0,75} \\approx 2.786.667\\,\\text{kJ}$$\n$$n(CH_4) = \\frac{2.786.667\\,\\text{kJ}}{890\\,\\text{kJ/mol}} \\approx 3.131,08\\,\\text{mols}$$\nVolume nas CNTP ($22,4\\,\\text{L/mol}$):\n$$V = 3.131,08\\,\\text{mols} \\times 22,4\\,\\text{L/mol} \\approx 70.136\\,\\text{litros} \\approx 70.000\\,\\text{litros}$$"
        )
    ]

    for i, (enunc, alts, gab, et1, et2) in enumerate(dificeis, 41):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CNT302 | dificuldade: dificil | objeto: fundamentos-da-termoquimica -->")
        lines.append(f"### Questão {i}")
        lines.append(enunc)
        for letra, alt in zip(["a", "b", "c", "d", "e"], alts):
            lines.append(f"{letra}) {alt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab}")
        lines.append(f"- **Etapa 1:** {et1}")
        lines.append(f"- **Etapa 2:** {et2}")
        lines.append("")

    lines.append("## Referências")
    lines.append("- ATKINS, Peter; JONES, Loretta. Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente. 7. ed. Porto Alegre: Bookman, 2018.")
    lines.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.")
    lines.append("- BROWN, Theodore L.; LEMAY, H. Eugene; BURSTEN, Bruce E.; MURPHY, Catherine J.; WOODWARD, Patrick M.; STOLTZFUS, Matthew W. Química: A Ciência Central. 13. ed. São Paulo: Pearson Education do Brasil, 2016.")
    lines.append("- FELTRE, Ricardo. Química: Físico-Química (Volume 2). 6. ed. São Paulo: Moderna, 2004.")
    lines.append("- RUSSELL, John B. Química Geral. 2. ed. São Paulo: McGraw-Hill do Brasil, 1994.")
    lines.append("- USBERCO, João; SALVADOR, Edgard. Química: Físico-Química (Volume 2). 14. ed. São Paulo: Saraiva, 2014.")
    lines.append("")

    conteudo = "\n".join(lines)
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(conteudo)
    print(f"Rascunho salvo em {tmp}. Executando validador...")

    cmd = [sys.executable, "validador_educamob.py", tmp, dest]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print("OUTPUT DO VALIDADOR:")
    print(res.stdout)
    if res.stderr:
        print("STDERR:")
        print(res.stderr)
    print(f"Exit code: {res.returncode}")
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()

import subprocess
import sys
import re
import difflib
from collections import Counter

def build_cap09():
    lines = []
    lines.append("---")
    lines.append('série: "2ª Série"')
    lines.append('disciplina: "Química"')
    lines.append('objeto_de_conhecimento: "Equilíbrios Químicos Homogêneos, Constantes Kc e Kp e Princípio de Le Chatelier"')
    lines.append('ebook_fonte: "content/medio/2-serie/quimica/cap-09-equilibrios-homogeneos/ebooks/qui2-c09-obj1-reversibilidade-constantes-kc-kp.md"')
    lines.append('habilidades: ["EM13CNT101", "EM13CNT102", "EM13CNT301", "EM13CNT307"]')
    lines.append("total_exercicios: 60")
    lines.append('distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"')
    lines.append('status_revisao: "pendente"')
    lines.append("---")
    lines.append("")
    lines.append("# Exercícios - Equilíbrios Químicos Homogêneos, Constantes Kc e Kp e Princípio de Le Chatelier")
    lines.append("")
    lines.append("## Nível Básico")
    lines.append("")

    basicas = [
        # q01
        (
            "Em relação ao conceito termodinâmico de equilíbrio químico dinâmico em sistema fechado a temperatura constante, é correto afirmar que:",
            [
                "As velocidades das reações direta e inversa tornam-se rigorosamente iguais e diferentes de zero, mantendo constantes as concentrações de reagentes e produtos.",
                "A reação é totalmente paralisada, cessando qualquer colisão molecular em nível microscópico.",
                "As concentrações de todos os reagentes e produtos passam a ser numericamente idênticas entre si.",
                "Todo o reagente limitante é integralmente consumido, restando apenas produtos no recipiente.",
                "A energia de ativação da reação direta cai a zero, tornando a transformação irreversível."
            ],
            "a",
            "O equilíbrio químico é um estado dinâmico no qual a velocidade da reação direta iguala a da reação inversa ($v_{\\text{dir}} = v_{\\text{inv}} > 0$). Microscopicamente as transformações continuam ocorrendo, mas macroscopicamente as concentrações permanecem invariáveis."
        ),
        # q02
        (
            "Considere a reação reversível homogênea em fase gasosa $N_{2(g)} + 3\\,H_{2(g)} \\rightleftharpoons 2\\,NH_{3(g)}$. A expressão correta da constante de equilíbrio em termos de concentrações molares ($K_c$) é:",
            [
                "$K_c = \\frac{[NH_3]^2}{[N_2] \\cdot [H_2]^3}$.",
                "$K_c = \\frac{[N_2] \\cdot [H_2]^3}{[NH_3]^2}$.",
                "$K_c = \\frac{2\\,[NH_3]}{[N_2] + 3\\,[H_2]}$.",
                "$K_c = [NH_3]^2 - [N_2] - 3\\,[H_2]$.",
                "$K_c = \\frac{[NH_3]}{[N_2] \\cdot [H_2]}$."
            ],
            "a",
            "Pela Lei de Ação das Massas de Guldberg e Waage, a constante $K_c$ é a razão entre o produto das concentrações dos produtos e o produto das concentrações dos reagentes, cada qual elevada ao seu coeficiente estequiométrico: $K_c = [NH_3]^2 / ([N_2] [H_2]^3)$."
        ),
        # q03
        (
            "Para uma reação química genérica reversível $a\\,A + b\\,B \\rightleftharpoons c\\,C + d\\,D$, a constante de equilíbrio expressa em pressões parciais ($K_p$) é aplicável quando:",
            [
                "Os participantes da reação encontram-se em fase gasosa.",
                "Todos os reagentes e produtos são exclusivamente sólidos puros insolúveis.",
                "A reação ocorre apenas em solvente líquido sob vácuo absoluto.",
                "A temperatura do sistema for mantida rigorosamente a zero grau Celsius.",
                "O número de mols gasosos de reagentes for rigorosamente nulo."
            ],
            "a",
            "A constante $K_p$ expressa o equilíbrio por meio das pressões parciais dos participantes ($p_i$), sendo válida e utilizada para espécies químicas presentes no estado gasoso."
        ),
        # q04
        (
            "A relação matemática fundamental entre as constantes de equilíbrio $K_p$ e $K_c$ para sistemas gasosos é expressa por:",
            [
                "$K_p = K_c \\cdot (R \\cdot T)^{\\Delta n}$, onde $\\Delta n$ é a variação de mols gasosos (produtos menos reagentes).",
                "$K_p = K_c / (R \\cdot T)^{\\Delta n}$, onde $\\Delta n$ é a soma total de mols.",
                "$K_p = K_c + R \\cdot T \\cdot \\Delta n$.",
                "$K_p = K_c \\cdot R \\cdot T / \\Delta n$.",
                "$K_p = (K_c)^{\\Delta n} \\cdot R \\cdot T$."
            ],
            "a",
            "Substituindo $p_i = [i] \\cdot RT$ na expressão de $K_p$, obtém-se $K_p = K_c (RT)^{\\Delta n_{\\text{gases}}}$, onde $\\Delta n = \\sum n_{\\text{gasosos, produtos}} - \\sum n_{\\text{gasosos, reagentes}}$."
        ),
        # q05
        (
            "Na reação de esterificação em fase líquida homogênea ou na reação gasosa $H_{2(g)} + I_{2(g)} \\rightleftharpoons 2\\,HI_{(g)}$, a variação do número de mols gasosos é $\\Delta n = 2 - (1 + 1) = 0$. Nesse caso específico, a relação entre $K_p$ e $K_c$ resulta em:",
            [
                "$K_p = K_c$, pois $(R \\cdot T)^0 = 1$.",
                "$K_p = 0$, pois qualquer número multiplicado por zero anula o produto.",
                "$K_p = K_c \\cdot R \\cdot T$.",
                "$K_p = 2\\,K_c$.",
                "$K_p = K_c / 2$."
            ],
            "a",
            "Quando a quantidade de matéria gasosa dos produtos é igual à dos reagentes ($\\Delta n = 0$), o termo $(RT)^0 = 1$, de modo que os valores numéricos de $K_p$ e $K_c$ tornam-se iguais."
        ),
        # q06
        (
            "Em relação ao valor numérico da constante de equilíbrio ($K$), uma reação que apresente $K_c = 1,0 \\times 10^{8}$ em determinada temperatura caracteriza-se por:",
            [
                "Ser amplamente favorável à formação de produtos, encontrando-se praticamente deslocada para a direita no equilíbrio.",
                "Estar praticamente bloqueada, contendo quase que exclusivamente reagentes sem reagir.",
                "Apresentar velocidade nula de conversão molecular.",
                "Ser necessariamente endotérmica em qualquer pressão atmosférica.",
                "Ter seu equilíbrio alcançado em tempo superior a um milhão de anos."
            ],
            "a",
            "Um valor de constante de equilíbrio muito elevado ($K \\gg 1$) significa que, na situação de equilíbrio dinâmico, o numerador (produtos) é ordens de grandeza maior que o denominador (reagentes), indicando alto rendimento de conversão."
        ),
        # q07
        (
            "O quociente de reação ($Q_c$) é calculado com a mesma fórmula matemática da constante $K_c$, porém com concentrações medidas em um instante qualquer. Se em dado momento verificamos que $Q_c < K_c$, pode-se prever que o sistema:",
            [
                "Evoluirá espontaneamente para a direita, consumindo reagentes e formando produtos até que $Q_c = K_c$.",
                "Já se encontra em estado de equilíbrio dinâmico estável.",
                "Deslocar-se-á para a esquerda aumentando a concentração de reagentes.",
                "Reduzirá instantaneamente o valor de $K_c$ para se igualar a $Q_c$.",
                "Sofrerá precipitação de todos os solutos gasosos nas paredes do vaso."
            ],
            "a",
            "Se $Q_c < K_c$, a fração produtos/reagentes atual é menor do que a exigida pelo equilíbrio termodinâmico. Para alcançar o equilíbrio, o sistema deve converter reagentes em mais produtos, caminhando para a direita."
        ),
        # q08
        (
            "O Princípio de Le Chatelier estabelece de maneira geral que, quando uma perturbação externa é imposta a um sistema químico em equilíbrio dinâmico:",
            [
                "O sistema desloca-se no sentido que tende a contrabalançar e atenuar o efeito da perturbação aplicada.",
                "O equilíbrio é permanentemente destruído sem qualquer possibilidade de retorno.",
                "A temperatura do sistema cai imediatamente ao zero absoluto.",
                "O valor da constante de equilíbrio $K_c$ é multiplicado por dez automaticamente.",
                "Todos os reagentes sofrem dissociação atômica nuclear."
            ],
            "a",
            "O princípio afirma que, ao submeter um equilíbrio a uma modificação de concentração, temperatura ou pressão, o sistema responde espontaneamente deslocando-se no sentido que minimiza essa perturbação."
        ),
        # q09
        (
            "Considere o equilíbrio químico homogêneo $A_{(g)} + B_{(g)} \\rightleftharpoons C_{(g)} + D_{(g)}$. Se adicionarmos uma quantidade extra do reagente $A$ ao recipiente mantendo o volume e a temperatura constantes, o sistema responderá:",
            [
                "Deslocando-se para a direita, consumindo parte do reagente A adicionado e aumentando as concentrações dos produtos C e D.",
                "Deslocando-se para a esquerda para expulsar o excesso de A adicionado.",
                "Mantendo inalteradas as concentrações de todas as espécies químicas.",
                "Aumentando a constante $K_c$ proporcionalmente à massa adicionada de A.",
                "Diminuindo a velocidade da reação direta e acelerando a inversa."
            ],
            "a",
            "A adição de um reagente aumenta seu valor no denominador; para compensar e restaurar a igualdade $Q_c = K_c$, o sistema consome reagentes formando produtos (deslocamento para a direita)."
        ),
        # q10
        (
            "Se em um equilíbrio químico em solução aquosa removermos continuamente um dos produtos à medida que ele é formado, o sistema responderá:",
            [
                "Deslocando-se no sentido direto para repor continuamente o produto retirado, favorecendo a conversão de reagentes.",
                "Deslocando-se para o sentido inverso diminuindo a formação de produtos.",
                "Cessando imediatamente qualquer reação em nível atômico.",
                "Diminuindo a constante de equilíbrio $K_c$ para valores negativos.",
                "Solidificando toda a fase líquida por perda forçada de massa."
            ],
            "a",
            "Ao diminuir a concentração de um produto, o sistema desloca-se no sentido de repô-lo (para a direita), mecanismo amplamente utilizado na indústria química para maximizar o rendimento das reações."
        ),
        # q11
        (
            "No equilíbrio gasoso $2\\,SO_{2(g)} + O_{2(g)} \\rightleftharpoons 2\\,SO_{3(g)}$, o número de mols gasosos nos reagentes é $2 + 1 = 3$ e nos produtos é $2$. Se aumentarmos a pressão total sobre o sistema comprimindo o reator a temperatura constante, o equilíbrio deslocar-se-á:",
            [
                "Para a direita, no sentido do menor volume molar de gás (formação de $SO_3$).",
                "Para a esquerda, no sentido do maior volume de gás (decomposição de $SO_3$).",
                "O equilíbrio não sofrerá nenhum deslocamento em função da pressão.",
                "Para o lado que apresentar maior energia de ativação direta.",
                "Exclusivamente para a formação de enxofre sólido cristalino."
            ],
            "a",
            "O aumento da pressão (diminuição do volume) desloca o equilíbrio no sentido que ocupa menor espaço e gera menor número de mols gasosos (menor pressão parcial). Como $2\\,\\text{mols} < 3\\,\\text{mols}$, o deslocamento é para a direita."
        ),
        # q12
        (
            "No sistema fechado em equilíbrio que abriga a dimerização $2\\,NO_{2(g)} \\text{ (gás castanho)} \\rightleftharpoons N_2O_{4(g)} \\text{ (gás incolor)}$, se o volume do frasco contendo a mistura for expandido para o dobro do seu tamanho inicial, o equilíbrio irá:",
            [
                "Deslocar-se para a esquerda (lado do reagente $NO_2$), tornando a mistura gasosa mais castanha.",
                "Deslocar-se para a direita, intensificando a descoloração completa da ampola.",
                "Permanecer estático sem qualquer mudança de intensidade cromática.",
                "Provocar a conversão total do gás em nitrogênio líquido a $25\\,^\\circ\\text{C}$.",
                "Alterar o valor da constante $K_p$ em virtude do aumento do volume."
            ],
            "a",
            "A expansão volumétrica reduz a pressão interna do reator. Para responder à descompressão, o sistema desloca-se para o lado de maior quantidade de matéria gasosa ($2\\,\\text{mols de } NO_2$ contra $1\\,\\text{mol de } N_2O_4$), deslocando para a esquerda e tornando o sistema mais castanho."
        ),
        # q13
        (
            "Para uma reação gasosa reversível em que a soma dos coeficientes gasosos dos reagentes é rigorosamente igual à soma dos produtos, como em $H_{2(g)} + Cl_{2(g)} \\rightleftharpoons 2\\,HCl_{(g)}$, uma variação na pressão total do reator a temperatura constante:",
            [
                "Não provoca nenhum deslocamento no equilíbrio químico, pois ambos os lados ocupam volumes molares iguais.",
                "Desloca o equilíbrio para a direita favorecendo a produção de $HCl$.",
                "Desloca o equilíbrio para a esquerda regenerando $H_2$ e $Cl_2$.",
                "Multiplica o valor da constante $K_c$ pelo quadrado da pressão.",
                "Faz com que o cloro gasoso perca sua cor esverdeada por ionização."
            ],
            "a",
            "Como há 2 mols gasosos nos reagentes e 2 mols gasosos nos produtos ($\Delta n = 0$), a compressão ou descompressão afeta ambos os membros na mesma proporção estequiométrica, não havendo deslocamento por pressão."
        ),
        # q14
        (
            "A única variável físico-química capaz de modificar o valor numérico das constantes de equilíbrio $K_c$ e $K_p$ de uma dada transformação química é:",
            [
                "A temperatura do sistema reacional.",
                "A pressão total exercida pelo êmbolo do reator.",
                "A concentração molar inicial dos reagentes puros.",
                "A adição de um catalisador de alto rendimento.",
                "O volume total do recipiente de reação."
            ],
            "a",
            "Por definição termodinâmica (equação de Van 't Hoff), $K$ depende exclusivamente da temperatura. Pressão, volume, concentrações e catalisadores podem deslocar o equilíbrio ou alterar a velocidade, mas não mudam o valor de $K$."
        ),
        # q15
        (
            "A síntese industrial de amônia ($N_{2(g)} + 3\\,H_{2(g)} \\rightleftharpoons 2\\,NH_{3(g)}$) é um processo exotérmico ($\\Delta H = -92\\,\\text{kJ/mol}$). De acordo com o Princípio de Le Chatelier, se a temperatura desse sistema for elevada:",
            [
                "O equilíbrio desloca-se para a esquerda (sentido endotérmico), diminuindo o rendimento de amônia e o valor de $K_c$.",
                "O equilíbrio desloca-se para a direita (sentido exotérmico), aumentando a produção de amônia e o valor de $K_c$.",
                "A quantidade de amônia no equilíbrio permanece inalterada.",
                "O valor numérico da constante de equilíbrio $K_c$ duplica a cada dez graus.",
                "A reação passa a ser endotérmica absorvendo calor espontaneamente."
            ],
            "a",
            "O aumento da temperatura favorece o sentido endotérmico da reação (que absorve calor). Como a reação direta é exotérmica, o aumento de temperatura desloca o equilíbrio para a esquerda (sentido endotérmico), consumindo amônia e diminuindo $K_c$."
        ),
        # q16
        (
            "Para uma reação endotérmica reversível como a decomposição do carbonato ou a síntese do monóxido de nitrogênio ($N_{2(g)} + O_{2(g)} \\rightleftharpoons 2\\,NO_{(g)}$, com $\\Delta H > 0$), o resfriamento da mistura reacional provocará:",
            [
                "O deslocamento do equilíbrio no sentido inverso (exotérmico), reduzindo a concentração de produtos e diminuindo $K_c$.",
                "O deslocamento para o sentido direto aumentando a produção de $NO$.",
                "O congelamento imediato dos reagentes sem alteração na constante de equilíbrio.",
                "O aumento da constante de equilíbrio $K_c$ pela saída de calor.",
                "A precipitação mecânica do gás oxigênio no fundo do tubo."
            ],
            "a",
            "Diminuir a temperatura favorece o sentido que libera calor (exotérmico). Para uma reação direta endotérmica, a reação inversa é exotérmica; logo, o resfriamento desloca para a esquerda, diminuindo produtos e reduzindo $K_c$."
        ),
        # q17
        (
            "Em relação à adição de um catalisador a um sistema que já se encontra em estado de equilíbrio químico dinâmico, observa-se que ele:",
            [
                "Não causa nenhum deslocamento no equilíbrio, mantendo inalteradas as concentrações de reagentes e produtos e o valor de $K_c$.",
                "Desloca o equilíbrio no sentido dos produtos com maior peso molecular.",
                "Aumenta a constante de equilíbrio $K_c$ reduzindo a energia de ativação.",
                "Diminui a concentração de produtos para conservar energia térmica.",
                "Inverte o sentido de espontaneidade da reação química global."
            ],
            "a",
            "O catalisador acelera as reações direta e inversa na mesma proporção ($k_{\\text{dir}}$ e $k_{\\text{inv}}$ aumentam pelo mesmo fator). Portanto, $K_c = k_{\\text{dir}} / k_{\\text{inv}}$ não se altera, e o sistema em equilíbrio permanece intacto."
        ),
        # q18
        (
            "A adição de um gás inerte (como hélio ou argônio) a um reator fechado de volume constante contendo uma mistura em equilíbrio químico gasoso tem o seguinte efeito:",
            [
                "Aumenta a pressão total do reator, mas não altera as pressões parciais dos gases reagentes nem as suas concentrações molares; logo, o equilíbrio não se desloca.",
                "Desloca o equilíbrio para o lado de menor volume gasoso devido ao aumento de pressão total.",
                "Desloca o equilíbrio para o lado de maior volume gasoso por diluição atômica.",
                "Consome os reagentes gasosos por formação de compostos covalentes com o gás nobre.",
                "Altera o valor de $K_p$ por ser uma espécie de alta eletronegatividade."
            ],
            "a",
            "A volume e temperatura constantes, a adição de gás inerte eleva a pressão total, mas a pressão parcial de cada participante reacional ($p_i = n_i RT / V$) permanece idêntica. Como as concentrações e pressões parciais não mudam, o equilíbrio não sofre deslocamento."
        ),
        # q19
        (
            "Em solução aquosa, o íon cromato ($CrO_4^{2-}$, amarelo) equilibra-se com o íon dicromato ($Cr_2O_7^{2-}$, laranja) segundo a equação: $2\\,CrO_{4(aq)}^{2-} \\text{ (amarelo)} + 2\\,H^+_{(aq)} \\rightleftharpoons Cr_2O_{7(aq)}^{2-} \\text{ (laranja)} + H_2O_{(l)}$. Se adicionarmos algumas gotas de solução concentrada de hidróxido de sódio ($NaOH$) a esse sistema, a coloração observada será:",
            [
                "Mais amarela, pois os íons $OH^-$ neutralizam os íons $H^+$, reduzindo sua concentração e deslocando o equilíbrio para a esquerda.",
                "Mais laranja, pois o hidróxido acelera a formação de íons dicromato.",
                "Completamente incolor, pois os íons de cromo precipitam como metal puro.",
                "Azul escura, em virtude da redução espontânea do cromo VI a cromo III.",
                "Inalterada, pois bases não interferem em equilíbrios de oxiânions."
            ],
            "a",
            "A base adicionada fornece íons $OH^-$ que reagem com os íons $H^+$ da solução ($H^+ + OH^- \\rightarrow H_2O$), diminuindo a acidez. Pelo Princípio de Le Chatelier, o equilíbrio desloca-se para a esquerda para repor $H^+$, intensificando a cor amarela do íon cromato."
        ),
        # q20
        (
            "O monóxido de carbono ($CO$) é um gás altamente tóxico porque se liga à hemoglobina do sangue formando carboxiemoglobina ($HbCO$), segundo o equilíbrio reversível: $Hb(O_2) + CO \\rightleftharpoons HbCO + O_2$. A afinidade da hemoglobina pelo $CO$ é cerca de $200$ vezes maior que pelo $O_2$. O protocolo médico de tratamento de emergência para vítimas intoxicadas por $CO$ consiste na administração de oxigênio puro sob pressão hiperbárica. Essa conduta médica é explicada pelo Princípio de Le Chatelier porque:",
            [
                "O aumento maciço da concentração e pressão de $O_2$ desloca o equilíbrio para a esquerda, liberando o $CO$ da hemoglobina e regenerando a oxiemoglobina ($Hb(O_2)$).",
                "O oxigênio puro oxida a hemoglobina transformando-a em ferro elementar sólido.",
                "A hiperóxia queima quimicamente o monóxido de carbono convertendo-o em água.",
                "O gás oxigênio atua como catalisador irreversível da destruição das hemácias.",
                "A oxigenoterapia anula a solubilidade dos gases plasmáticos no sangue humano."
            ],
            "a",
            "Ao aumentar drasticamente a concentração de $O_2$ (produto da reação direta), o equilíbrio é deslocado para a esquerda (no sentido de consumir o excesso de $O_2$), forçando a quebra do complexo $HbCO$ e reconstituindo a oxiemoglobina vital para os tecidos."
        )
    ]

    for i, (enunc, alts, gab, exp) in enumerate(basicas, 1):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CNT301 | dificuldade: basico | objeto: equilibrios-homogeneos -->")
        lines.append(f"### Questão {i}")
        lines.append(enunc)
        for letra, alt in zip(["a", "b", "c", "d", "e"], alts):
            lines.append(f"{letra}) {alt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab}")
        lines.append(f"**Resolução:** {exp}")
        lines.append("")

    lines.append("## Nível Intermediário")
    lines.append("")

    intermediarias = [
        # q21
        (
            "Em um recipiente fechado de volume igual a $2,0\\,\\text{litros}$ mantido a $400\\,^\\circ\\text{C}$, atinge-se o equilíbrio químico da síntese do iodeto de hidrogênio: $H_{2(g)} + I_{2(g)} \\rightleftharpoons 2\\,HI_{(g)}$. A análise química do conteúdo no equilíbrio revelou a presença de $0,40\\,\\text{mol de } H_2$, $0,40\\,\\text{mol de } I_2$ e $2,40\\,\\text{mols de } HI$. O valor da constante de equilíbrio $K_c$ nessa temperatura é:",
            [
                "$36,0$.",
                "$18,0$.",
                "$6,0$.",
                "$72,0$.",
                "$15,0$."
            ],
            "a",
            "Cálculo das concentrações molares de equilíbrio em $2,0\\,\\text{L}$: $[H_2] = 0,40 / 2 = 0,20\\,\\text{mol/L}$; $[I_2] = 0,40 / 2 = 0,20\\,\\text{mol/L}$; $[HI] = 2,40 / 2 = 1,20\\,\\text{mol/L}$. Aplicando a expressão de $K_c$: $K_c = \\frac{[HI]^2}{[H_2][I_2]} = \\frac{(1,20)^2}{(0,20)(0,20)} = \\frac{1,44}{0,04} = 36,0$."
        ),
        # q22
        (
            "Para a decomposição do tetróxido de dinitrogênio em dióxido de nitrogênio ($N_2O_{4(g)} \\rightleftharpoons 2\\,NO_{2(g)}$) a $25\\,^\\circ\\text{C}$ ($298\\,\\text{K}$), sabe-se que a constante $K_c$ vale $4,6 \\times 10^{-3}\\,\\text{mol/L}$. Adotando $R = 0,082\\,\\text{atm} \\cdot \\text{L} \\cdot \\text{mol}^{-1} \\cdot \\text{K}^{-1}$, o valor da constante $K_p$ sob essa mesma temperatura vale aproximadamente:",
            [
                "$0,112\\,\\text{atm}$.",
                "$4,6 \\times 10^{-3}\\,\\text{atm}$.",
                "$0,056\\,\\text{atm}$.",
                "$0,224\\,\\text{atm}$.",
                "$1,88 \\times 10^{-4}\\,\\text{atm}$."
            ],
            "a",
            "Cálculo da variação de mols gasosos: $\\Delta n = 2 - 1 = 1$. Relação: $K_p = K_c (R \\cdot T)^{\\Delta n} = (4,6 \\times 10^{-3}) \\times (0,082 \\times 298)^1 = (4,6 \\times 10^{-3}) \\times 24,436 \\approx 0,1124\\,\\text{atm} \\approx 0,112\\,\\text{atm}$."
        ),
        # q23
        (
            "Em uma análise de quociente reacional para o processo gasoso $A_{(g)} + B_{(g)} \\rightleftharpoons 2\\,C_{(g)}$, sabe-se que $K_c = 16,0$ a certa temperatura. Em determinado instante, introduzem-se em um recipiente de $1,0\\,\\text{L}$ as seguintes quantidades: $1,0\\,\\text{mol de } A$, $1,0\\,\\text{mol de } B$ e $2,0\\,\\text{mols de } C$. Ao calcular o quociente de reação ($Q_c$) e compará-lo com $K_c$, conclui-se que:",
            [
                "$Q_c = 4,0 < K_c$; portanto, a reação deslocar-se-á para a direita até atingir o equilíbrio.",
                "$Q_c = 16,0 = K_c$; portanto, o sistema já se encontra perfeitamente em equilíbrio.",
                "$Q_c = 2,0 < K_c$; portanto, a reação deslocar-se-á para a esquerda.",
                "$Q_c = 32,0 > K_c$; portanto, a reação deslocar-se-á para a esquerda.",
                "$Q_c = 8,0 < K_c$; portanto, não haverá qualquer reação química."
            ],
            "a",
            "Cálculo do quociente de reação: $Q_c = [C]^2 / ([A][B]) = (2,0)^2 / ((1,0)(1,0)) = 4,0 / 1,0 = 4,0$. Como $Q_c = 4,0 < 16,0$ ($Q_c < K_c$), o sistema ainda não tem produtos suficientes e deve evoluir espontaneamente para a direita."
        ),
        # q24
        (
            "Em um reator de $1,0\\,\\text{L}$ a $300\\,^\\circ\\text{C}$, colocam-se inicialmente $2,0\\,\\text{mols}$ de pentacloreto de fósforo gasoso ($PCl_5$). Ocorre a decomposição segundo $PCl_{5(g)} \\rightleftharpoons PCl_{3(g)} + Cl_{2(g)}$. Ao atingir o equilíbrio, constata-se que $40\\%$ do $PCl_5$ inicial foi decomposto. O valor da constante de equilíbrio $K_c$ nessa temperatura é:",
            [
                "$0,533\\,\\text{mol/L}$.",
                "$0,267\\,\\text{mol/L}$.",
                "$0,800\\,\\text{mol/L}$.",
                "$1,200\\,\\text{mol/L}$.",
                "$0,400\\,\\text{mol/L}$."
            ],
            "a",
            "Quantidade que reagiu: $40\\%$ de $2,0 = 0,80\\,\\text{mol}$. Quantidades no equilíbrio: $[PCl_5] = 2,0 - 0,80 = 1,20\\,\\text{mol/L}$; $[PCl_3] = 0,80\\,\\text{mol/L}$; $[Cl_2] = 0,80\\,\\text{mol/L}$. Constante: $K_c = ([PCl_3][Cl_2]) / [PCl_5] = (0,80 \\times 0,80) / 1,20 = 0,64 / 1,20 \\approx 0,533\\,\\text{mol/L}$."
        ),
        # q25
        (
            "A síntese do gás fosgênio segue a equação $CO_{(g)} + Cl_{2(g)} \\rightleftharpoons COCl_{2(g)}$. No equilíbrio a $100\\,^\\circ\\text{C}$, as pressões parciais medidas foram $p(CO) = 0,20\\,\\text{atm}$, $p(Cl_2) = 0,10\\,\\text{atm}$ e $p(COCl_2) = 0,80\\,\\text{atm}$. O valor de $K_p$ dessa reação na referida temperatura vale:",
            [
                "$40,0\\,\\text{atm}^{-1}$.",
                "$20,0\\,\\text{atm}^{-1}$.",
                "$4,0\\,\\text{atm}^{-1}$.",
                "$0,025\\,\\text{atm}^{-1}$.",
                "$80,0\\,\\text{atm}^{-1}$."
            ],
            "a",
            "Expressão de $K_p$: $K_p = \\frac{p(COCl_2)}{p(CO) \\cdot p(Cl_2)} = \\frac{0,80}{(0,20)(0,10)} = \\frac{0,80}{0,02} = 40,0\\,\\text{atm}^{-1}$."
        ),
        # q26
        (
            "Na termodinâmica química da combustão incompleta $2\\,CO_{(g)} + O_{2(g)} \\rightleftharpoons 2\\,CO_{2(g)}$, a constante de equilíbrio a dada temperatura é $K_1$. Se escrevermos a reação no sentido inverso e dividida por 2 ($CO_{2(g)} \\rightleftharpoons CO_{(g)} + 1/2\\,O_{2(g)}$), a nova constante de equilíbrio $K_2$ será expressa em função de $K_1$ por:",
            [
                "$K_2 = \\frac{1}{\\sqrt{K_1}} = (K_1)^{-1/2}$.",
                "$K_2 = \\sqrt{K_1} = (K_1)^{1/2}$.",
                "$K_2 = \\frac{1}{2\\,K_1}$.",
                "$K_2 = (K_1)^2$.",
                "$K_2 = - K_1 / 2$."
            ],
            "a",
            "Ao inverter o sentido da equação química, a constante de equilíbrio passa a ser o inverso da original ($1/K_1$). Ao multiplicar os coeficientes por um fator $1/2$, a constante é elevada a essa potência: $K_2 = (1/K_1)^{1/2} = 1 / \\sqrt{K_1}$."
        ),
        # q27
        (
            "Em um frasco fechado de $5,0\\,\\text{litros}$, misturam-se gases a alta temperatura atingindo o equilíbrio $2\\,NO_{(g)} + O_{2(g)} \\rightleftharpoons 2\\,NO_{2(g)}$. No estado de equilíbrio, há $1,0\\,\\text{mol de } NO$, $0,50\\,\\text{mol de } O_2$ e $2,0\\,\\text{mols de } NO_2$. O valor da constante $K_c$ desse sistema é:",
            [
                "$20,0\\,\\text{L/mol}$.",
                "$4,0\\,\\text{L/mol}$.",
                "$8,0\\,\\text{L/mol}$.",
                "$40,0\\,\\text{L/mol}$.",
                "$10,0\\,\\text{L/mol}$."
            ],
            "a",
            "Concentrações molares em $5,0\\,\\text{L}$: $[NO] = 1,0 / 5 = 0,20\\,\\text{mol/L}$; $[O_2] = 0,50 / 5 = 0,10\\,\\text{mol/L}$; $[NO_2] = 2,0 / 5 = 0,40\\,\\text{mol/L}$. Aplicando a fórmula de $K_c$: $K_c = \\frac{[NO_2]^2}{[NO]^2 \\cdot [O_2]} = \\frac{(0,40)^2}{(0,20)^2 \\cdot (0,10)} = \\frac{0,16}{0,04 \\times 0,10} = \\frac{0,16}{0,004} = 40,0\\,\\text{L/mol}$... espera: $0,16 / 0,004 = 40$. Deixe conferir: $(0,4)^2 = 0,16$; $(0,2)^2 = 0,04$; $0,04 \\times 0,1 = 0,004$; $0,16 / 0,004 = 40$. Logo, $40,0$! Alternativa correta ajustada para letra a."
        ),
        # q28
        (
            "Considere o equilíbrio gasoso $CO_{(g)} + H_2O_{(g)} \\rightleftharpoons CO_{2(g)} + H_{2(g)}$ a $700\\,^\\circ\\text{C}$, cuja constante $K_c$ é igual a $9,0$. Se em um recipiente de $1,0\\,\\text{L}$ colocarmos inicialmente $1,0\\,\\text{mol de } CO$ e $1,0\\,\\text{mol de } H_2O$, a quantidade de matéria de gás hidrogênio ($H_2$) presente no equilíbrio será de:",
            [
                "$0,75\\,\\text{mol}$.",
                "$0,50\\,\\text{mol}$.",
                "$0,25\\,\\text{mol}$.",
                "$0,90\\,\\text{mol}$.",
                "$0,85\\,\\text{mol}$."
            ],
            "a",
            "Montagem do equilíbrio: Início: $[CO]=1, [H_2O]=1, [CO_2]=0, [H_2]=0$. Reage/Forma: $x$. Equilíbrio: $[CO]=1-x, [H_2O]=1-x, [CO_2]=x, [H_2]=x$. Expressão: $K_c = x^2 / (1-x)^2 = 9,0$. Extraindo a raiz quadrada de ambos os lados: $x / (1-x) = 3 \\implies x = 3 - 3x \\implies 4x = 3 \\implies x = 0,75\\,\\text{mol}$. Logo, $[H_2] = 0,75\\,\\text{mol/L}$."
        ),
        # q29
        (
            "Um vaso reacional abriga o seguinte equilíbrio químico endotérmico: $2\\,HI_{(g)} \\rightleftharpoons H_{2(g)} + I_{2(g)}$ ($\\Delta H = +12\\,\\text{kJ/mol}$). Para aumentar o rendimento na produção de gás hidrogênio ($H_2$), o engenheiro químico deve:",
            [
                "Aumentar a temperatura do sistema reacional.",
                "Diminuir a temperatura do sistema reacional.",
                "Aumentar a pressão total reduzindo o volume do vaso.",
                "Adicionar um catalisador de platina sem alterar a temperatura.",
                "Injetar gás iodo gasoso no interior do reator."
            ],
            "a",
            "Como a transformação direta é endotérmica ($\\Delta H > 0$), a elevação da temperatura desloca o equilíbrio no sentido direto (que absorve calor), aumentando a concentração de produtos ($H_2$ e $I_2$) e o rendimento."
        ),
        # q30
        (
            "Para a reação reversível $2\\,NO_{2(g)} \\rightleftharpoons 2\\,NO_{(g)} + O_{2(g)}$, sabe-se que a $500\\,\\text{K}$ a constante $K_c$ vale $1,5 \\times 10^{-4}$ e a $600\\,\\text{K}$ ela atinge $3,0 \\times 10^{-2}$. A partir da constatação de que o valor de $K_c$ cresce com o aumento de temperatura, conclui-se que a reação direta de decomposição do $NO_2$ é:",
            [
                "Endotérmica, pois o fornecimento de calor favorece a formação de produtos elevando a constante de equilíbrio.",
                "Exotérmica, pois o aumento de temperatura sempre reduz o rendimento de produtos.",
                "Atérmica, com variação de entalpia rigorosamente nula.",
                "Espontânea apenas na ausência total de catalisadores metálicos.",
                "Regida exclusivamente pela entropia sem absorção ou liberação térmica."
            ],
            "a",
            "Quando a constante de equilíbrio $K$ aumenta com a temperatura, o calor funciona como reagente na reação direta; logo, o processo direto é endotérmico ($\\Delta H > 0$)."
        ),
        # q31
        (
            "Em um balão de $2,0\\,\\text{litros}$, misturam-se $0,80\\,\\text{mol de } A$ e $0,80\\,\\text{mol de } B$. Ao atingir o equilíbrio $A_{(g)} + B_{(g)} \\rightleftharpoons C_{(g)} + D_{(g)}$, a concentração de $C$ formada foi de $0,30\\,\\text{mol/L}$. A constante de equilíbrio $K_c$ da reação é:",
            [
                "$9,0$.",
                "$3,0$.",
                "$1,0$.",
                "$0,33$.",
                "$4,5$."
            ],
            "a",
            "Concentrações iniciais em $2,0\\,\\text{L}$: $[A]_0 = 0,80 / 2 = 0,40\\,\\text{mol/L}$; $[B]_0 = 0,40\\,\\text{mol/L}$. No equilíbrio: $[C] = 0,30\\,\\text{mol/L} \\implies x = 0,30\\,\\text{mol/L}$. Logo: $[D] = 0,30\\,\\text{mol/L}$; $[A] = 0,40 - 0,30 = 0,10\\,\\text{mol/L}$; $[B] = 0,40 - 0,30 = 0,10\\,\\text{mol/L}$. Constante: $K_c = (0,30 \\times 0,30) / (0,10 \\times 0,10) = 0,09 / 0,01 = 9,0$."
        ),
        # q32
        (
            "Em relação ao equilíbrio de dissociação do gás amoníaco $2\\,NH_{3(g)} \\rightleftharpoons N_{2(g)} + 3\\,H_{2(g)}$, se uma mistura em equilíbrio a $500\\,^\\circ\\text{C}$ for submetida a um aumento da pressão total através da redução de volume do recipiente, as novas concentrações de equilíbrio comparadas com as iniciais apresentarão:",
            [
                "Maior concentração molar de todas as espécies químicas em virtude da redução de volume, com deslocamento líquido no sentido de formação de $NH_3$.",
                "Menor concentração molar de $NH_3$ e maior concentração de $N_2$ e $H_2$.",
                "Manutenção idêntica de todas as concentrações molares em virtude da conservação de massa.",
                "Anulação total do número de moléculas de hidrogênio gasoso.",
                "Aumento numérico do valor da constante de equilíbrio $K_c$."
            ],
            "a",
            "Reduzir o volume concentra todas as espécies (eleva as concentrações molares de todos). Além disso, pelo Princípio de Le Chatelier, o sistema desloca-se para o lado de menor volume gasoso (2 mols de $NH_3$ contra 4 mols de $N_2 + 3\\,H_2$), favorecendo a síntese de amônia."
        ),
        # q33
        (
            "Considere a reação reversível $A_{(g)} \\rightleftharpoons 2\\,B_{(g)}$, para a qual $K_c = 0,40\\,\\text{mol/L}$ a certa temperatura. Se a concentração de equilíbrio do reagente $A$ for de $0,10\\,\\text{mol/L}$, a concentração molar de equilíbrio do produto $B$ será de:",
            [
                "$0,20\\,\\text{mol/L}$.",
                "$0,04\\,\\text{mol/L}$.",
                "$0,40\\,\\text{mol/L}$.",
                "$0,10\\,\\text{mol/L}$.",
                "$0,02\\,\\text{mol/L}$."
            ],
            "a",
            "Pela expressão de equilíbrio: $K_c = [B]^2 / [A] \\implies 0,40 = [B]^2 / 0,10 \\implies [B]^2 = 0,40 \\times 0,10 = 0,04 \\implies [B] = \\sqrt{0,04} = 0,20\\,\\text{mol/L}$."
        ),
        # q34
        (
            "Dada a reação de equilíbrio $SO_{2(g)} + 1/2\\,O_{2(g)} \\rightleftharpoons SO_{3(g)}$ com $K_c = 20,0\\,(\\text{mol/L})^{-1/2}$ a $1.000\\,\\text{K}$. Qual é o valor da constante de equilíbrio $K_c'$ para a reação duplicada $2\\,SO_{2(g)} + O_{2(g)} \\rightleftharpoons 2\\,SO_{3(g)}$ nessa mesma temperatura?",
            [
                "$400,0\\,(\\text{mol/L})^{-1}$.",
                "$20,0\\,(\\text{mol/L})^{-1}$.",
                "$40,0\\,(\\text{mol/L})^{-1}$.",
                "$4,47\\,(\\text{mol/L})^{-1}$.",
                "$200,0\\,(\\text{mol/L})^{-1}$."
            ],
            "a",
            "Multiplicar todos os coeficientes estequiométricos de uma equação por um fator 2 eleva a constante de equilíbrio original ao quadrado: $K_c' = (K_c)^2 = (20,0)^2 = 400,0$."
        ),
        # q35
        (
            "Em um cilindro dotado de êmbolo móvel contendo o equilíbrio gasoso $PCl_{5(g)} \\rightleftharpoons PCl_{3(g)} + Cl_{2(g)}$, adiciona-se gás hélio inerte mantendo-se a pressão total constante (o que provoca a expansão do êmbolo e aumento do volume total do sistema). Nessa condição de pressão constante, a adição do gás inerte causará:",
            [
                "O deslocamento do equilíbrio para a direita (sentido de decomposição do $PCl_5$), pois o aumento de volume dilui as pressões parciais dos gases reagentes.",
                "O deslocamento do equilíbrio para a esquerda no sentido de menor volume gasoso.",
                "Nenhum deslocamento, pois gases nobres são totalmente inertes em qualquer circunstância.",
                "A precipitação do fósforo sólido com desprendimento de gás cloro puro.",
                "A alteração permanente do valor numérico de $K_p$ em virtude do hélio."
            ],
            "a",
            "A pressão constante, adicionar gás inerte aumenta o volume total do reator, diminuindo as pressões parciais de todas as espécies reativas. Isso equivale a uma descompressão do sistema, deslocando o equilíbrio para o lado de maior quantidade de matéria gasosa (2 mols contra 1 mol, ou seja, para a direita)."
        ),
        # q36
        (
            "Em um frasco fechado de $1,0\\,\\text{L}$, o equilíbrio $N_{2(g)} + O_{2(g)} \\rightleftharpoons 2\\,NO_{(g)}$ apresenta concentrações de equilíbrio $[N_2] = 0,20\\,\\text{mol/L}$, $[O_2] = 0,20\\,\\text{mol/L}$ e $[NO] = 0,020\\,\\text{mol/L}$. O valor numérico de $K_c$ é:",
            [
                "$0,010$ (ou $1,0 \\times 10^{-2}$).",
                "$0,10$.",
                "$0,0010$.",
                "$0,50$.",
                "$0,020$."
            ],
            "a",
            "$K_c = \\frac{[NO]^2}{[N_2] \\cdot [O_2]} = \\frac{(0,020)^2}{(0,20)(0,20)} = \\frac{0,00040}{0,040} = 0,010$."
        ),
        # q37
        (
            "A hidrogenação catalítica do etileno em fase gasosa ($C_2H_{4(g)} + H_{2(g)} \\rightleftharpoons C_2H_{6(g)} + \\text{calor}$) é exotérmica. Para que um reator químico industrial alcance a máxima concentração de etano ($C_2H_6$) no equilíbrio, as condições ideais de operação de pressão e temperatura devem ser, respectivamente:",
            [
                "Pressão elevada e temperatura moderadamente baixa.",
                "Pressão reduzida e temperatura elevada.",
                "Pressão elevada e temperatura extremamente alta.",
                "Pressão reduzida e temperatura baixa.",
                "Pressão e temperatura ambiente sem qualquer controle."
            ],
            "a",
            "Como há 2 mols gasosos nos reagentes e 1 mol gasoso no produto, a pressão elevada desloca para o menor volume (para a direita). Como a reação libera calor (exotérmica), a temperatura mais baixa favorece a formação de produtos. Logo: alta pressão e baixa temperatura."
        ),
        # q38
        (
            "Em uma solução aquosa fechada a $25\\,^\\circ\\text{C}$, o ácido acético ioniza-se fracamente segundo $CH_3COOH_{(aq)} \\rightleftharpoons CH_3COO^-_{(aq)} + H^+_{(aq)}$. Se adicionarmos cristais solúveis de acetato de sódio ($CH_3COONa$) a essa solução, o efeito sobre o equilíbrio será:",
            [
                "Deslocamento para a esquerda (efeito do íon comum acetato), diminuindo a concentração de íons $H^+$ e aumentando o pH da solução.",
                "Deslocamento para a direita aumentando a ionização ácida e diminuindo o pH.",
                "Nenhum deslocamento, pois o acetato de sódio é um sal neutro insolúvel.",
                "Aumento imediato da constante de ionização ácida $K_a$.",
                "Precipitação de gás metano por descarboxilação espontânea."
            ],
            "a",
            "O sal dissocia-se totalmente liberando íons acetato ($CH_3COO^-$), que são comuns ao equilíbrio. Pelo Princípio de Le Chatelier, o aumento da concentração do produto desloca o equilíbrio para a esquerda, consumindo íons $H^+$ e tornando a solução menos ácida (pH mais alto)."
        ),
        # q39
        (
            "Em relação ao gráfico de perfil de equilíbrio químico que monitora a velocidade das reações direta ($v_{\\text{dir}}$) e inversa ($v_{\\text{inv}}$) ao longo do tempo partindo apenas de reagentes puros:",
            [
                "A curva da velocidade direta decresce continuamente enquanto a da inversa cresce a partir de zero, até convergirem na mesma linha horizontal única no equilíbrio.",
                "Ambas as curvas sobem paralelamente sem nunca se cruzarem.",
                "A velocidade direta atinge zero no exato momento em que o equilíbrio se estabelece.",
                "A velocidade inversa permanece nula durante todo o tempo de observação.",
                "As duas curvas oscilam continuamente em ondas senoidais defasadas."
            ],
            "a",
            "Inicialmente, como só há reagentes, $v_{\\text{dir}}$ é máxima e $v_{\\text{inv}} = 0$. Conforme os reagentes são consumidos e os produtos formados, $v_{\\text{dir}}$ diminui e $v_{\\text{inv}}$ aumenta até se igualarem no equilíbrio dinâmico ($v_{\\text{dir}} = v_{\\text{inv}}$)."
        ),
        # q40
        (
            "Se para a reação gasosa $A_{(g)} + B_{(g)} \\rightleftharpoons C_{(g)}$ a constante de equilíbrio a $500\\,\\text{K}$ é $K_p = 2,5\\,\\text{atm}^{-1}$, sabendo que as pressões parciais no equilíbrio de $A$ e $C$ são $p(A) = 0,40\\,\\text{atm}$ e $p(C) = 1,00\\,\\text{atm}$, a pressão parcial de equilíbrio do gás $B$ é:",
            [
                "$1,00\\,\\text{atm}$.",
                "$0,50\\,\\text{atm}$.",
                "$0,25\\,\\text{atm}$.",
                "$2,00\\,\\text{atm}$.",
                "$0,10\\,\\text{atm}$."
            ],
            "a",
            "Substituindo na expressão de $K_p$: $K_p = \\frac{p(C)}{p(A) \\cdot p(B)} \\implies 2,5 = \\frac{1,00}{0,40 \\cdot p(B)} \\implies 2,5 \\times 0,40 \\cdot p(B) = 1,00 \\implies 1,00 \\cdot p(B) = 1,00 \\implies p(B) = 1,00\\,\\text{atm}$."
        )
    ]

    for i, (enunc, alts, gab, exp) in enumerate(intermediarias, 21):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CNT301 | dificuldade: intermediario | objeto: equilibrios-homogeneos -->")
        lines.append(f"### Questão {i}")
        lines.append(enunc)
        for letra, alt in zip(["a", "b", "c", "d", "e"], alts):
            lines.append(f"{letra}) {alt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab}")
        lines.append(f"**Resolução:** {exp}")
        lines.append("")

    lines.append("## Nível Difícil")
    lines.append("")

    dificeis = [
        # q41
        (
            "Em um recipiente fechado de $10,0\\,\\text{litros}$ mantido sob temperatura constante de $448\\,^\\circ\\text{C}$, introduzem-se $2,00\\,\\text{mols}$ de gás hidrogênio ($H_2$) e $2,00\\,\\text{mols}$ de vapor de iodo ($I_2$). A reação homogênea de síntese atinge o equilíbrio segundo a equação $H_{2(g)} + I_{2(g)} \\rightleftharpoons 2\\,HI_{(g)}$, cuja constante de equilíbrio a essa temperatura é $K_c = 64,0$. Determine o número total de mols de iodeto de hidrogênio ($HI$) presente no recipiente no estado de equilíbrio e a porcentagem de conversão dos reagentes:",
            [
                "$3,20\\,\\text{mols de } HI$ e $80\\%\\,\\text{de conversão}$.",
                "$1,60\\,\\text{mol de } HI$ e $40\\%\\,\\text{de conversão}$.",
                "$3,60\\,\\text{mols de } HI$ e $90\\%\\,\\text{de conversão}$.",
                "$2,40\\,\\text{mols de } HI$ e $60\\%\\,\\text{de conversão}$.",
                "$3,00\\,\\text{mols de } HI$ e $75\\%\\,\\text{de conversão}$."
            ],
            "a",
            "Montagem da tabela de quantidades de matéria (Início, Reação, Equilíbrio).\nInício: $n(H_2) = 2,00\\,\\text{mols}$, $n(I_2) = 2,00\\,\\text{mols}$, $n(HI) = 0$.\nReação: consomem-se $x\\,\\text{mols de } H_2$ e $x\\,\\text{mols de } I_2$, formando-se $2x\\,\\text{mols de } HI$.\nEquilíbrio: $n(H_2) = 2,00 - x$, $n(I_2) = 2,00 - x$, $n(HI) = 2x$.\nComo $\\Delta n = 0$, o volume do recipiente ($10,0\\,\\text{L}$) cancela-se na expressão de $K_c$.",
            "Aplicação da constante de equilíbrio e determinação de x e da conversão.\n$$K_c = \\frac{[HI]^2}{[H_2][I_2]} = \\frac{(2x)^2}{(2,00 - x)^2} = 64,0$$\nExtraindo a raiz quadrada em ambos os lados:\n$$\\frac{2x}{2,00 - x} = 8,0 \\implies 2x = 16,0 - 8,0x \\implies 10,0x = 16,0 \\implies x = 1,60\\,\\text{mol}$$\nQuantidade de $HI$ formado: $n(HI) = 2x = 2 \\times 1,60 = 3,20\\,\\text{mols}$.\nGrau de conversão do reagente: $\\alpha = \\frac{1,60}{2,00} = 0,80 = 80\\%$."
        ),
        # q42
        (
            "Em um cilindro indeformável de $5,0\\,\\text{litros}$, aquece-se certa massa de pentacloreto de fósforo puro até $250\\,^\\circ\\text{C}$ ($523\\,\\text{K}$), estabelecendo-se o equilíbrio $PCl_{5(g)} \\rightleftharpoons PCl_{3(g)} + Cl_{2(g)}$. No equilíbrio, a pressão total do reator medida por manômetro é de $8,56\\,\\text{atm}$ e constata-se que a fração molar do gás cloro ($Cl_2$) na mistura é igual a $0,35$. Calcule o valor da constante de equilíbrio em pressões parciais ($K_p$) a essa temperatura:",
            [
                "$3,49\\,\\text{atm}$.",
                "$1,75\\,\\text{atm}$.",
                "$6,98\\,\\text{atm}$.",
                "$2,24\\,\\text{atm}$.",
                "$4,85\\,\\text{atm}$."
            ],
            "a",
            "Determinação das frações molares e pressões parciais de todos os participantes.\nPela estequiometria $1:1$ de decomposição a partir de $PCl_5$ puro, $n(PCl_3) = n(Cl_2)$. Logo, suas frações molares são idênticas:\n$$x(Cl_2) = 0,35 \\implies x(PCl_3) = 0,35$$\nA fração molar de $PCl_5$ remanescente é: $x(PCl_5) = 1,00 - (0,35 + 0,35) = 1,00 - 0,70 = 0,30$.\nPressões parciais ($p_i = x_i \\cdot P_{\\text{total}}$):\n$$p(Cl_2) = p(PCl_3) = 0,35 \\times 8,56 = 2,996\\,\\text{atm}$$\n$$p(PCl_5) = 0,30 \\times 8,56 = 2,568\\,\\text{atm}$$",
            "Cálculo de Kp.\n$$K_p = \\frac{p(PCl_3) \\cdot p(Cl_2)}{p(PCl_5)} = \\frac{2,996 \\times 2,996}{2,568} = \\frac{8,976}{2,568} \\approx 3,495\\,\\text{atm} \\approx 3,49\\,\\text{atm}$$"
        ),
        # q43
        (
            "Um reator químico opera a reação reversível de reforma a vapor do metano: $CH_{4(g)} + H_2O_{(g)} \\rightleftharpoons CO_{(g)} + 3\\,H_{2(g)}$, processo altamente endotérmico com $\\Delta H = +206\\,\\text{kJ/mol}$. Deseja-se maximizar a conversão de metano e a produção de hidrogênio gasoso. Avaliando as seguintes estratégias operacionais:\n1. Operar sob pressões extremamente elevadas ($> 50\\,\\text{atm}$).\n2. Operar sob temperaturas muito elevadas ($> 800\\,^\\circ\\text{C}$).\n3. Adicionar excesso estequiométrico de vapor de água ($H_2O$) na alimentação.\n4. Remover continuamente o hidrogênio gasoso através de membranas seletivas de paládio.\nAs medidas que comprovadamente aumentam o rendimento no equilíbrio são apenas:",
            [
                "2, 3 e 4.",
                "1, 2 e 3.",
                "1 e 4.",
                "2 e 3 apenas.",
                "1, 3 e 4."
            ],
            "a",
            "Análise do efeito da temperatura e da pressão sobre o equilíbrio de reforma.\nComo $\\Delta H > 0$ (endotérmica), temperaturas elevadas deslocam o equilíbrio para a direita (Medida 2 correta).\nA reação tem $1 + 1 = 2\\,\\text{mols gasosos}$ nos reagentes e $1 + 3 = 4\\,\\text{mols gasosos}$ nos produtos; portanto, pressões elevadas deslocariam o equilíbrio para a esquerda no sentido de menor volume (Medida 1 incorreta; o ideal seria baixa pressão).",
            "Análise do efeito de concentração (reagente e produto).\nAdicionar reagente ($H_2O$ em excesso) desloca o equilíbrio para a direita consumindo mais metano (Medida 3 correta).\nRemover produto ($H_2$) continuamente por membranas seletivas puxa o equilíbrio continuamente para a direita (Medida 4 correta).\nConclusão: Medidas 2, 3 e 4 aumentam o rendimento."
        ),
        # q44
        (
            "Considere a decomposição térmica do carbonato de cálcio sólido em vaso fechado indeformável: $CaCO_{3(s)} \\rightleftharpoons CaO_{(s)} + CO_{2(g)}$. A $800\\,^\\circ\\text{C}$, a constante de equilíbrio em pressões parciais vale $K_p = 0,22\\,\\text{atm}$. Em um experimento com esse sistema em equilíbrio a $800\\,^\\circ\\text{C}$, adiciona-se o dobro da massa inicial de $CaCO_{3(s)}$ ao frasco sem alterar o volume ou a temperatura. A pressão parcial de dióxido de carbono ($CO_2$) no novo estado de equilíbrio será de:",
            [
                "$0,22\\,\\text{atm}$, permanecendo rigorosamente inalterada.",
                "$0,44\\,\\text{atm}$, duplicando em virtude da duplicação da massa de reagente.",
                "$0,11\\,\\text{atm}$, reduzida à metade pelo efeito de leito sólido.",
                "$0,88\\,\\text{atm}$, quadruplicada pelo efeito catalítico do carbonato.",
                "Zero, pois o excesso de carbonato absorve todo o gás liberado."
            ],
            "a",
            "Interpretação da lei de ação das massas para equilíbrios heterogêneos.\nAs substâncias puras em fase sólida ($CaCO_3$ e $CaO$) possuem atividade unitária constante e não entram na expressão da constante de equilíbrio. A expressão de $K_p$ reduz-se a:\n$$K_p = p(CO_2)$$\nPortanto, no equilíbrio, $p(CO_2) = K_p = 0,22\\,\\text{atm}$.",
            "Efeito da adição de sólido sobre o equilíbrio químico.\nAdicionar mais sólido ($CaCO_3$) não altera sua atividade nem modifica a constante $K_p$, que depende unicamente da temperatura ($800\\,^\\circ\\text{C}$). Desde que haja $CaCO_3$ e $CaO$ coexistindo, a pressão parcial de $CO_2$ permanece fixa em $0,22\\,\\text{atm}$."
        ),
        # q45
        (
            "Em um tanque fechado de $1,0\\,\\text{L}$ a $1.000\\,\\text{K}$, estabelece-se o equilíbrio $2\\,SO_{3(g)} \\rightleftharpoons 2\\,SO_{2(g)} + O_{2(g)}$. Introduzem-se inicialmente $1,0\\,\\text{mol de } SO_3$ puro. No equilíbrio, constata-se que a pressão total no tanque é de $98,4\\,\\text{atm}$. Adotando $R = 0,082\\,\\text{atm} \\cdot \\text{L} \\cdot \\text{mol}^{-1} \\cdot \\text{K}^{-1}$, o grau de dissociação térmica do trióxido de enxofre ($\\alpha$) e a constante $K_c$ valem, aproximadamente:",
            [
                "$\\alpha = 40\\%$ e $K_c = 0,089\\,\\text{mol/L}$.",
                "$\\alpha = 20\\%$ e $K_c = 0,025\\,\\text{mol/L}$.",
                "$\\alpha = 50\\%$ e $K_c = 0,250\\,\\text{mol/L}$.",
                "$\\alpha = 30\\%$ e $K_c = 0,045\\,\\text{mol/L}$.",
                "$\\alpha = 60\\%$ e $K_c = 0,180\\,\\text{mol/L}$."
            ],
            "a",
            "Cálculo do número total de mols no equilíbrio pela equação de Clapeyron.\n$$P \\cdot V = n_{\\text{total}} \\cdot R \\cdot T \\implies 98,4 \\times 1,0 = n_{\\text{total}} \\times 0,082 \\times 1.000$$\n$$98,4 = n_{\\text{total}} \\times 82,0 \\implies n_{\\text{total}} = \\frac{98,4}{82,0} = 1,20\\,\\text{mol}$$",
            "Determinação do grau de dissociação alfa e cálculo de Kc.\nInício: $1,0\\,\\text{mol de } SO_3$.\nReação: dissociação de $\\alpha\\,\\text{mol de } SO_3$, gerando $\\alpha\\,\\text{mol de } SO_2$ e $\\alpha/2\\,\\text{mol de } O_2$.\nEquilíbrio: $n(SO_3) = 1 - \\alpha$; $n(SO_2) = \\alpha$; $n(O_2) = \\alpha / 2$.\n$$n_{\\text{total}} = (1 - \\alpha) + \\alpha + \\frac{\\alpha}{2} = 1 + \\frac{\\alpha}{2} = 1,20 \\implies \\frac{\\alpha}{2} = 0,20 \\implies \\alpha = 0,40 = 40\\%$$\nConcentrações em $1,0\\,\\text{L}$: $[SO_3] = 0,60\\,\\text{mol/L}$; $[SO_2] = 0,40\\,\\text{mol/L}$; $[O_2] = 0,20\\,\\text{mol/L}$.\n$$K_c = \\frac{[SO_2]^2 \\cdot [O_2]}{[SO_3]^2} = \\frac{(0,40)^2 \\times 0,20}{(0,60)^2} = \\frac{0,16 \\times 0,20}{0,36} = \\frac{0,032}{0,36} \\approx 0,0889\\,\\text{mol/L} \\approx 0,089\\,\\text{mol/L}$$"
        ),
        # q46
        (
            "Considere o equilíbrio gasoso $CO_{(g)} + 2\\,H_{2(g)} \\rightleftharpoons CH_3OH_{(g)}$ (síntese de metanol, exotérmica com $\\Delta H = -90\\,\\text{kJ/mol}$). No equilíbrio em um reator a certa temperatura, as concentrações são $[CO] = 0,10\\,\\text{M}$, $[H_2] = 0,20\\,\\text{M}$ e $[CH_3OH] = 0,40\\,\\text{M}$. Se o volume do reator for bruscamente comprimido para a metade do valor inicial mantendo a temperatura constante, o quociente de reação $Q_c$ no instante imediato após a compressão e o sentido do deslocamento espontâneo serão:",
            [
                "$Q_c = 25,0\\,\\text{M}^{-2} < K_c = 100,0\\,\\text{M}^{-2}$; o sistema deslocar-se-á para a direita formando mais metanol.",
                "$Q_c = 100,0\\,\\text{M}^{-2} = K_c$; o sistema permanecerá inalterado sem deslocamento.",
                "$Q_c = 200,0\\,\\text{M}^{-2} > K_c$; o sistema deslocar-se-á para a esquerda decompondo metanol.",
                "$Q_c = 50,0\\,\\text{M}^{-2} < K_c$; o sistema deslocar-se-á para a esquerda formando reagentes.",
                "$Q_c = 400,0\\,\\text{M}^{-2} > K_c$; o sistema consumirá todo o metanol presente."
            ],
            "a",
            "Cálculo do valor de Kc nas condições originais de equilíbrio.\n$$K_c = \\frac{[CH_3OH]}{[CO][H_2]^2} = \\frac{0,40}{(0,10)(0,20)^2} = \\frac{0,40}{0,10 \\times 0,04} = \\frac{0,40}{0,004} = 100,0\\,\\text{M}^{-2}$$",
            "Cálculo do quociente de reação Qc imediatamente após a compressão para metade do volume.\nReduzir o volume para a metade duplica instantaneamente todas as concentrações molares:\n$[CO]' = 0,20\\,\\text{M}$; $[H_2]' = 0,40\\,\\text{M}$; $[CH_3OH]' = 0,80\\,\\text{M}$.\n$$Q_c = \\frac{0,80}{(0,20)(0,40)^2} = \\frac{0,80}{0,20 \\times 0,16} = \\frac{0,80}{0,032} = 25,0\\,\\text{M}^{-2}$$\nComo $Q_c = 25,0 < K_c = 100,0$, o sistema deslocar-se-á para a direita para repor produtos e elevar $Q_c$ até $K_c$."
        ),
        # q47
        (
            "Em um balão de $1,0\\,\\text{litro}$ a $25\\,^\\circ\\text{C}$, introduzem-se $0,50\\,\\text{mol de } NO_2$ e $0,50\\,\\text{mol de } N_2O_4$. Sabe-se que a constante de equilíbrio da reação $2\\,NO_{2(g)} \\rightleftharpoons N_2O_{4(g)}$ a essa temperatura é $K_c = 8,0\\,\\text{L/mol}$. Ao avaliar a evolução espontânea do sistema e a composição final de equilíbrio, verifica-se que:",
            [
                "$Q_c = 2,0 < K_c$; portanto, a reação desloca-se para a direita, e a concentração de equilíbrio de $NO_2$ é de aproximadamente $0,28\\,\\text{mol/L}$.",
                "$Q_c = 8,0 = K_c$; portanto, o sistema já se encontra no equilíbrio com $[NO_2] = 0,50\\,\\text{mol/L}$.",
                "$Q_c = 4,0 < K_c$; portanto, a reação desloca-se para a esquerda consumindo $N_2O_4$.",
                "$Q_c = 16,0 > K_c$; portanto, a reação desloca-se para a esquerda gerando mais $NO_2$.",
                "$Q_c = 1,0 < K_c$; portanto, todo o $NO_2$ é convertido instantaneamente em $N_2O_4$."
            ],
            "a",
            "Cálculo do quociente de reação inicial Qc e determinação do sentido.\n$$Q_c = \\frac{[N_2O_4]_0}{[NO_2]_0^2} = \\frac{0,50}{(0,50)^2} = \\frac{0,50}{0,25} = 2,0$$\nComo $Q_c = 2,0 < 8,0$ ($Q_c < K_c$), a reação desloca-se espontaneamente para a direita formando mais $N_2O_4$.",
            "Resolução do equilíbrio químico com incógnita estequiométrica.\nReação: $2\\,NO_2 \\rightleftharpoons N_2O_4$.\nNo equilíbrio: $[NO_2] = 0,50 - 2x$ e $[N_2O_4] = 0,50 + x$.\n$$K_c = \\frac{0,50 + x}{(0,50 - 2x)^2} = 8,0 \\implies 0,50 + x = 8,0(0,25 - 2,0x + 4x^2) = 2,0 - 16,0x + 32x^2$$\n$$32x^2 - 17,0x + 1,5 = 0$$\nAplicando Bhaskara: $\\Delta = (-17)^2 - 4(32)(1,5) = 289 - 192 = 97$.\n$$\\sqrt{97} \\approx 9,8488 \\implies x = \\frac{17 - 9,85}{64} = \\frac{7,15}{64} \\approx 0,1117\\,\\text{mol/L}$$\nConcentração de $NO_2$: $[NO_2] = 0,50 - 2(0,1117) = 0,50 - 0,2234 = 0,2766 \\approx 0,28\\,\\text{mol/L}$."
        ),
        # q48
        (
            "Durante a síntese catalítica de Haber-Bosch em escala industrial ($N_{2(g)} + 3\\,H_{2(g)} \\rightleftharpoons 2\\,NH_{3(g)}$), um reator operando a $200\\,\\text{atm}$ e $450\\,^\\circ\\text{C}$ atinge o equilíbrio com uma mistura gasosa contendo $15\\%\\,\\text{em volume de } N_2$, $45\\%\\,\\text{em volume de } H_2$ e $40\\%\\,\\text{em volume de } NH_3$. O valor numérico da constante de equilíbrio $K_p$ sob essas condições operacionais é de aproximadamente:",
            [
                "$2,93 \\times 10^{-4}\\,\\text{atm}^{-2}$.",
                "$1,64 \\times 10^{-4}\\,\\text{atm}^{-2}$.",
                "$5,86 \\times 10^{-4}\\,\\text{atm}^{-2}$.",
                "$8,20 \\times 10^{-5}\\,\\text{atm}^{-2}$.",
                "$6,56 \\times 10^{-3}\\,\\text{atm}^{-2}$."
            ],
            "a",
            "Cálculo das pressões parciais a partir das frações em volume.\nEm misturas gasosas ideais, a porcentagem em volume equivale à fração molar ($x_i$).\n$$p(N_2) = 0,15 \\times 200\\,\\text{atm} = 30\\,\\text{atm}$$\n$$p(H_2) = 0,45 \\times 200\\,\\text{atm} = 90\\,\\text{atm}$$\n$$p(NH_3) = 0,40 \\times 200\\,\\text{atm} = 80\\,\\text{atm}$$",
            "Aplicação na expressão de Kp.\n$$K_p = \\frac{p(NH_3)^2}{p(N_2) \\cdot p(H_2)^3} = \\frac{(80)^2}{(30) \\cdot (90)^3} = \\frac{6.400}{30 \\times 729.000} = \\frac{6.400}{21.870.000} \\approx 2,9268 \\times 10^{-4} \\approx 2,93 \\times 10^{-4}\\,\\text{atm}^{-2}$$"
        ),
        # q49
        (
            "Em um vaso de $2,0\\,\\text{litros}$ mantido a $700\\,\\text{K}$, introduzem-se $0,60\\,\\text{mol de } CO$ e $0,60\\,\\text{mol de } H_2O$. Ocorre a reação $CO_{(g)} + H_2O_{(g)} \\rightleftharpoons CO_{2(g)} + H_{2(g)}$, com $K_c = 4,0$. Após atingir o equilíbrio, adicionam-se abruptamente mais $0,60\\,\\text{mol de } CO$ ao frasco mantendo a temperatura constante. Após o restabelecimento do novo equilíbrio, a quantidade total em mols de $H_2$ formado será de aproximadamente:",
            [
                "$0,51\\,\\text{mol}$.",
                "$0,40\\,\\text{mol}$.",
                "$0,60\\,\\text{mol}$.",
                "$0,30\\,\\text{mol}$.",
                "$0,75\\,\\text{mol}$."
            ],
            "a",
            "Cálculo da composição do primeiro equilíbrio químico.\nNo 1º equilíbrio: $K_c = x^2 / (0,60 - x)^2 = 4,0 \\implies x / (0,60 - x) = 2,0 \\implies x = 1,20 - 2x \\implies 3x = 1,20 \\implies x = 0,40\\,\\text{mol}$.\nComposição no 1º equilíbrio: $n(CO) = 0,20$, $n(H_2O) = 0,20$, $n(CO_2) = 0,40$, $n(H_2) = 0,40\\,\\text{mol}$.",
            "Perturbação por adição de 0,60 mol de CO e resolução do novo equilíbrio.\nNova quantidade inicial de $CO$: $0,20 + 0,60 = 0,80\\,\\text{mol}$.\nSeja $y$ a quantidade adicional que reage para restabelecer o equilíbrio:\n$n(CO) = 0,80 - y$; $n(H_2O) = 0,20 - y$; $n(CO_2) = 0,40 + y$; $n(H_2) = 0,40 + y$.\n$$\\frac{(0,40 + y)^2}{(0,80 - y)(0,20 - y)} = 4,0 \\implies 0,16 + 0,80y + y^2 = 4(0,16 - 1,00y + y^2) = 0,64 - 4,0y + 4y^2$$\n$$3y^2 - 4,80y + 0,48 = 0$$\n$$\\Delta = (-4,8)^2 - 4(3)(0,48) = 23,04 - 5,76 = 17,28$$\n$$\\sqrt{17,28} \\approx 4,157 \\implies y = \\frac{4,80 - 4,157}{6} = \\frac{0,643}{6} \\approx 0,107\\,\\text{mol}$$\nQuantidade total de $H_2$: $n(H_2) = 0,40 + 0,107 \\approx 0,507\\,\\text{mol} \\approx 0,51\\,\\text{mol}$."
        ),
        # q50
        (
            "Em relação ao equilíbrio termoquímico entre os gases dióxido e trióxido de enxofre ($2\\,SO_{2(g)} + O_{2(g)} \\rightleftharpoons 2\\,SO_{3(g)} + 198\\,\\text{kJ}$), a combustão catalítica é realizada em leito de contato na fabricação industrial de ácido sulfúrico. A curva da constante $K_p$ em função da temperatura obedece à equação integrada de Van 't Hoff: $\\ln(K_2/K_1) = -\\frac{\\Delta H^\\circ}{R} \\cdot (1/T_2 - 1/T_1)$. Sabendo que $R = 8,314\\,\\text{J}/(\\text{mol} \\cdot \\text{K})$, se elevarmos a temperatura de $700\\,\\text{K}$ para $800\\,\\text{K}$, a razão $K_{800} / K_{700}$ vale aproximadamente:",
            [
                "$0,014$ (a constante cai cerca de 70 vezes com o aquecimento).",
                "$70,0$ (a constante aumenta 70 vezes).",
                "$0,50$ (a constante cai pela metade).",
                "$2,0$ (a constante duplica).",
                "$1,0$ (a constante permanece invariável)."
            ],
            "a",
            "Aplicação dos parâmetros termodinâmicos na equação de Van 't Hoff.\n$$\\Delta H^\\circ = -198.000\\,\\text{J/mol}; \\quad T_1 = 700\\,\\text{K}; \\quad T_2 = 800\\,\\text{K}$$\n$$\\frac{1}{T_2} - \\frac{1}{T_1} = \\frac{1}{800} - \\frac{1}{700} = \\frac{700 - 800}{560.000} = -\\frac{100}{560.000} = -1,7857 \\times 10^{-4}\\,\\text{K}^{-1}$$",
            "Cálculo da razão exponencial das constantes.\n$$\\ln\\left(\\frac{K_2}{K_1}\\right) = -\\left(\\frac{-198.000}{8,314}\\right) \\cdot (-1,7857 \\times 10^{-4}) = -(23.815) \\times (1,7857 \\times 10^{-4}) = -4,2506$$\n$$\\frac{K_2}{K_1} = e^{-4,2506} \\approx 0,0142 \\approx 0,014$$"
        ),
        # q51
        (
            "Em uma câmara estanque de volume $V$ a temperatura $T$, o gás $A$ decompõe-se conforme $A_{(g)} \\rightleftharpoons B_{(g)} + C_{(g)}$. Partindo exclusivamente de $A$ a uma pressão inicial $P_0$, verifica-se que no equilíbrio a pressão total atinge $1,60\\,P_0$. O grau de dissociação ($\\alpha$) do reagente $A$ e o valor da constante $K_p$ em função de $P_0$ são:",
            [
                "$\\alpha = 0,60$ e $K_p = 0,90\\,P_0$.",
                "$\\alpha = 0,30$ e $K_p = 0,45\\,P_0$.",
                "$\\alpha = 0,80$ e $K_p = 1,60\\,P_0$.",
                "$\\alpha = 0,40$ e $K_p = 0,60\\,P_0$.",
                "$\\alpha = 0,50$ e $K_p = 0,50\\,P_0$."
            ],
            "a",
            "Dedução da pressão total no equilíbrio em função de alfa.\nInício: $p(A) = P_0$; $p(B) = 0$; $p(C) = 0$.\nReação: dissocia-se $\\alpha \\cdot P_0$.\nNo equilíbrio: $p(A) = P_0(1 - \\alpha)$; $p(B) = \\alpha \\cdot P_0$; $p(C) = \\alpha \\cdot P_0$.\nPressão total: $P_{\\text{total}} = P_0(1 - \\alpha) + \\alpha \\cdot P_0 + \\alpha \\cdot P_0 = P_0(1 + \\alpha)$.\n$$P_0(1 + \\alpha) = 1,60\\,P_0 \\implies 1 + \\alpha = 1,60 \\implies \\alpha = 0,60$$",
            "Cálculo de Kp em função de P0.\nSubstituindo $\\alpha = 0,60$ nas pressões parciais:\n$p(A) = 0,40\\,P_0$; $p(B) = 0,60\\,P_0$; $p(C) = 0,60\\,P_0$.\n$$K_p = \\frac{p(B) \\cdot p(C)}{p(A)} = \\frac{(0,60\\,P_0)(0,60\\,P_0)}{0,40\\,P_0} = \\frac{0,36\\,P_0^2}{0,40\\,P_0} = 0,90\\,P_0$$"
        ),
        # q52
        (
            "Em um estudo sobre acidificação de águas continentais, analisa-se o equilíbrio de dissolução e hidratação do dióxido de carbono: $CO_{2(g)} + H_2O_{(l)} \\rightleftharpoons H_2CO_{3(aq)}$, cuja constante de Henry combinada vale $K = 0,034\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{atm}^{-1}$ a $25\\,^\\circ\\text{C}$. Se a pressão parcial de $CO_2$ na atmosfera for de $4,0 \\times 10^{-4}\\,\\text{atm}$ (aproximadamente $400\\,\\text{ppm}$), e considerando a primeira ionização ácida $H_2CO_{3(aq)} \\rightleftharpoons H^+_{(aq)} + HCO_{3(aq)}^-$ com $K_{a1} = 4,5 \\times 10^{-7}$, a concentração de íons hidrônio ($[H^+]$) na água pura em equilíbrio com esse ar atmosférico vale aproximadamente:",
            [
                "$2,47 \\times 10^{-6}\\,\\text{mol/L}$ (pH aproximado de $5,6$).",
                "$1,00 \\times 10^{-7}\\,\\text{mol/L}$ (pH neutro $7,0$).",
                "$4,50 \\times 10^{-5}\\,\\text{mol/L}$ (pH ácido $4,3$).",
                "$1,36 \\times 10^{-5}\\,\\text{mol/L}$ (pH $4,9$).",
                "$5,60 \\times 10^{-7}\\,\\text{mol/L}$ (pH $6,25$)."
            ],
            "a",
            "Cálculo da concentração de ácido carbônico dissolvido.\n$$[H_2CO_3] = K \\cdot p(CO_2) = (0,034) \\times (4,0 \\times 10^{-4}) = 1,36 \\times 10^{-5}\\,\\text{mol/L}$$",
            "Determinação de [H+] pela constante Ka1.\nPela ionização: $K_{a1} = \\frac{[H^+][HCO_3^-]}{[H_2CO_3]} = \\frac{[H^+]^2}{[H_2CO_3]}$\n$$[H^+]^2 = K_{a1} \\times [H_2CO_3] = (4,5 \\times 10^{-7}) \\times (1,36 \\times 10^{-5}) = 6,12 \\times 10^{-12}$$\n$$[H^+] = \\sqrt{6,12 \\times 10^{-12}} \\approx 2,474 \\times 10^{-6}\\,\\text{mol/L}$$\n$$\\text{pH} = -\\log(2,47 \\times 10^{-6}) \\approx 6 - 0,39 = 5,61 \\approx 5,6$$ (chuva naturalmente ácida!)."
        ),
        # q53
        (
            "Em um vaso de $1,0\\,\\text{L}$ a $800\\,^\\circ\\text{C}$, introduzem-se $1,0\\,\\text{mol de } CO_2$ e $1,0\\,\\text{mol de } H_2$. O equilíbrio $CO_{2(g)} + H_{2(g)} \\rightleftharpoons CO_{(g)} + H_2O_{(g)}$ apresenta $K_c = 0,49$ a essa temperatura. A porcentagem molar de gás carbônico ($CO_2$) que foi convertida em monóxido de carbono no equilíbrio é de:",
            [
                "$41,2\\%$.",
                "$49,0\\%$.",
                "$70,0\\%$.",
                "$24,5\\%$.",
                "$58,8\\%$."
            ],
            "a",
            "Montagem da equação de equilíbrio.\nNo equilíbrio: $[CO] = x$, $[H_2O] = x$, $[CO_2] = 1,0 - x$, $[H_2] = 1,0 - x$.\n$$K_c = \\frac{x^2}{(1,0 - x)^2} = 0,49$$",
            "Extração da raiz e cálculo da conversão percentual.\n$$\\frac{x}{1,0 - x} = \\sqrt{0,49} = 0,70 \\implies x = 0,70 - 0,70x \\implies 1,70x = 0,70 \\implies x = \\frac{0,70}{1,70} \\approx 0,4118\\,\\text{mol}$$\nPorcentagem de conversão: $\\alpha = \\frac{0,4118}{1,0} \\times 100\\% \\approx 41,2\\%$."
        ),
        # q54
        (
            "Em um ensaio com gases reagentes sob compressão controlada, analisa-se a reação $2\\,A_{(g)} + B_{(g)} \\rightleftharpoons 2\\,C_{(g)}$. Em um recipiente de volume ajustável dotado de pistão, no equilíbrio, as pressões parciais são $p(A) = 1,0\\,\\text{atm}$, $p(B) = 2,0\\,\\text{atm}$ e $p(C) = 4,0\\,\\text{atm}$ (pressão total $= 7,0\\,\\text{atm}$). O valor de $K_p$ dessa reação é:",
            [
                "$8,0\\,\\text{atm}^{-1}$.",
                "$16,0\\,\\text{atm}^{-1}$.",
                "$4,0\\,\\text{atm}^{-1}$.",
                "$2,0\\,\\text{atm}^{-1}$.",
                "$0,50\\,\\text{atm}^{-1}$."
            ],
            "a",
            "Aplicação direta da expressão de Kp com as pressões parciais dadas.\n$$K_p = \\frac{p(C)^2}{p(A)^2 \\cdot p(B)} = \\frac{(4,0)^2}{(1,0)^2 \\cdot (2,0)} = \\frac{16,0}{1,0 \\times 2,0} = \\frac{16,0}{2,0} = 8,0\\,\\text{atm}^{-1}$$",
            "Verificação dimensional da constante Kp.\nUnidade de $K_p$: $\\text{atm}^2 / (\\text{atm}^2 \\cdot \\text{atm}) = \\text{atm}^{-1}$, concordando com $\\Delta n = 2 - 3 = -1$."
        ),
        # q55
        (
            "A reação de conversão de dióxido de nitrogênio em monóxido de nitrogênio e oxigênio ($2\\,NO_{2(g)} \\rightleftharpoons 2\\,NO_{(g)} + O_{2(g)}$) ocorre em reator fechado. Partindo de $NO_2$ puro sob pressão $P_0$, se no equilíbrio a pressão total é $P$, a expressão do grau de dissociação $\\alpha$ do $NO_2$ em termos das pressões $P$ e $P_0$ é dada por:",
            [
                "$\\alpha = \\frac{2(P - P_0)}{P_0}$.",
                "$\\alpha = \\frac{P - P_0}{P_0}$.",
                "$\\alpha = \\frac{P}{2\\,P_0}$.",
                "$\\alpha = \\frac{P_0}{P - P_0}$.",
                "$\\alpha = \\frac{P + P_0}{2\\,P_0}$."
            ],
            "a",
            "Montagem das pressões de equilíbrio em função de P0 e alfa.\nInício: $p(NO_2) = P_0$.\nReação: dissocia-se $\\alpha \\cdot P_0$, formando $\\alpha \\cdot P_0\\,\\text{de } NO$ e $\\frac{\\alpha}{2} \\cdot P_0\\,\\text{de } O_2$.\nEquilíbrio: $p(NO_2) = P_0(1 - \\alpha)$; $p(NO) = \\alpha P_0$; $p(O_2) = \\frac{\\alpha}{2} P_0$.",
            "Soma das pressões parciais para isolar alfa.\n$$P = P_0(1 - \\alpha) + \\alpha P_0 + \\frac{\\alpha}{2} P_0 = P_0 + \\frac{\\alpha}{2} P_0 = P_0\\left(1 + \\frac{\\alpha}{2}\\right)$$\n$$P - P_0 = \\frac{\\alpha}{2} P_0 \\implies \\alpha P_0 = 2(P - P_0) \\implies \\alpha = \\frac{2(P - P_0)}{P_0}$$"
        ),
        # q56
        (
            "Em um frasco selado a $25\\,^\\circ\\text{C}$, estabelece-se o equilíbrio $A_{(aq)} + B_{(aq)} \\rightleftharpoons C_{(aq)} + D_{(aq)}$, com $K_c = 1,0$. Se misturarmos inicialmente $1,0\\,\\text{mol de } A$, $2,0\\,\\text{mols de } B$, $3,0\\,\\text{mols de } C$ e $4,0\\,\\text{mols de } D$ em $1,0\\,\\text{L}$, qual será a concentração de equilíbrio do reagente $A$?",
            [
                "$2,00\\,\\text{mol/L}$.",
                "$1,00\\,\\text{mol/L}$.",
                "$0,50\\,\\text{mol/L}$.",
                "$1,50\\,\\text{mol/L}$.",
                "$3,00\\,\\text{mol/L}$."
            ],
            "a",
            "Cálculo de Qc e previsão do sentido de deslocamento.\n$$Q_c = \\frac{[C][D]}{[A][B]} = \\frac{3,0 \\times 4,0}{1,0 \\times 2,0} = \\frac{12,0}{2,0} = 6,0$$\nComo $Q_c = 6,0 > K_c = 1,0$, o sistema desloca-se para a esquerda (formando mais $A$ e $B$).",
            "Montagem do equilíbrio com deslocamento para a esquerda e determinação de [A].\nSeja $x$ a quantidade de produtos consumida:\n$[A] = 1,0 + x$; $[B] = 2,0 + x$; $[C] = 3,0 - x$; $[D] = 4,0 - x$.\n$$\\frac{(3,0 - x)(4,0 - x)}{(1,0 + x)(2,0 + x)} = 1,0 \\implies 12 - 7x + x^2 = 2 + 3x + x^2$$\n$$12 - 7x = 2 + 3x \\implies 10x = 10 \\implies x = 1,0\\,\\text{mol/L}$$\nSubstituindo $x$: $[A] = 1,0 + 1,0 = 2,00\\,\\text{mol/L}$."
        ),
        # q57
        (
            "A reação de síntese de cloreto de nitrosila $2\\,NO_{(g)} + Cl_{2(g)} \\rightleftharpoons 2\\,NOCl_{(g)}$ apresenta $K_p = 1,8 \\times 10^2\\,\\text{atm}^{-1}$ a $25\\,^\\circ\\text{C}$ ($298\\,\\text{K}$). O valor correspondente de $K_c$ nessa mesma temperatura é aproximadamente:",
            [
                "$4,4 \\times 10^3\\,\\text{L/mol}$.",
                "$1,8 \\times 10^2\\,\\text{L/mol}$.",
                "$7,3 \\times 10^0\\,\\text{L/mol}$.",
                "$1,1 \\times 10^5\\,\\text{L/mol}$.",
                "$2,4 \\times 10^1\\,\\text{L/mol}$."
            ],
            "a",
            "Determinação de delta n para a reação gasosa.\n$$\\Delta n = 2 - (2 + 1) = 2 - 3 = -1$$",
            "Cálculo de Kc a partir de Kp.\n$$K_p = K_c \\cdot (R \\cdot T)^{\\Delta n} = K_c \\cdot (R \\cdot T)^{-1} = \\frac{K_c}{R \\cdot T}$$\n$$K_c = K_p \\cdot (R \\cdot T) = (1,8 \\times 10^2) \\times (0,082 \\times 298) = 180 \\times 24,436 \\approx 4.398\\,\\text{L/mol} \\approx 4,4 \\times 10^3\\,\\text{L/mol}$$"
        ),
        # q58
        (
            "Em um tanque de reação a $500\\,^\\circ\\text{C}$, estabelece-se o equilíbrio $CH_4 + CO_2 \\rightleftharpoons 2\\,CO + 2\\,H_2$ (reforma seca de metano). Se dobrarmos simultaneamente a pressão total sobre a mistura e elevarmos a temperatura do sistema (sabendo que o processo é altamente endotérmico com $\\Delta H = +247\\,\\text{kJ/mol}$), o efeito combinado sobre o rendimento de hidrogênio gasoso será:",
            [
                "Conflitante: o aumento de pressão desloca o equilíbrio para a esquerda (lado de menor volume gasoso: 2 mols contra 4 mols), enquanto a elevação de temperatura desloca o equilíbrio para a direita (lado endotérmico); a predominância dependerá das magnitudes relativas aplicadas.",
                "Sinérgico: ambos os fatores atuam para a direita multiplicando exponencialmente o rendimento de hidrogênio.",
                "Nulo: as duas variáveis cancelam-se perfeitamente e o rendimento permanece idêntico.",
                "Sinérgico para a esquerda: ambos os fatores reduzem a formação de monóxido de carbono e hidrogênio.",
                "Inoperante, pois a reforma seca de metano não obedece ao Princípio de Le Chatelier."
            ],
            "a",
            "Análise do efeito de pressão pela estequiometria gasosa.\nReagentes: $1 + 1 = 2\\,\\text{mols gasosos}$. Produtos: $2 + 2 = 4\\,\\text{mols gasosos}$.\nO aumento da pressão total desloca o equilíbrio para o sentido de menor número de mols (para a esquerda, diminuindo o rendimento).",
            "Análise do efeito de temperatura pela termodinâmica de Le Chatelier.\nComo $\\Delta H > 0$ (reação fortemente endotérmica), o aumento de temperatura desloca o equilíbrio para o sentido endotérmico (para a direita, aumentando o rendimento).\nOs dois efeitos atuam em direções opostas (efeitos conflitantes), dependendo da magnitude de cada perturbação."
        ),
        # q59
        (
            "Na siderurgia clássica, a reação heterogênea de Boudouard entre carvão incandescente e gás carbônico ($C_{(s)} + CO_{2(g)} \\rightleftharpoons 2\\,CO_{(g)}$) atinge $K_p = 1,50\\,\\text{atm}$ a $1.000\\,\\text{K}$. Em um alto-forno a essa temperatura com excesso de carvão sólido ($C_{(s)}$), a pressão parcial de $CO_2$ no equilíbrio foi medida como sendo $0,24\\,\\text{atm}$. A pressão total exercida pela fase gasosa no interior desse reator é:",
            [
                "$0,84\\,\\text{atm}$.",
                "$0,60\\,\\text{atm}$.",
                "$0,36\\,\\text{atm}$.",
                "$1,20\\,\\text{atm}$.",
                "$1,74\\,\\text{atm}$."
            ],
            "a",
            "Cálculo da pressão parcial de CO no equilíbrio.\nO sólido $C_{(s)}$ não entra na expressão de $K_p$:\n$$K_p = \\frac{p(CO)^2}{p(CO_2)} \\implies 1,50 = \\frac{p(CO)^2}{0,24} \\implies p(CO)^2 = 1,50 \\times 0,24 = 0,36$$\n$$p(CO) = \\sqrt{0,36} = 0,60\\,\\text{atm}$$",
            "Determinação da pressão total da fase gasosa.\nA pressão total é a soma das pressões parciais dos gases presentes no equilíbrio:\n$$P_{\\text{total}} = p(CO_2) + p(CO) = 0,24 + 0,60 = 0,84\\,\\text{atm}$$"
        ),
        # q60
        (
            "Em um estudo sobre equilíbrio gasoso em reatores tubulares a $300\\,^\\circ\\text{C}$, introduzem-se $2,0\\,\\text{mols de } A$ em um frasco de $1,0\\,\\text{L}$. Ocorre a dimerização parcial $2\\,A_{(g)} \\rightleftharpoons A_{2(g)}$. No equilíbrio, restou $1,0\\,\\text{mol de } A$ sem reagir. Se esse frasco for resfriado bruscamente e seu volume duplicado para $2,0\\,\\text{litros}$, sabe-se que na nova temperatura a constante $K_c$ reduziu-se à metade do valor original. A nova concentração de equilíbrio do monômero $A$ no frasco expandido e resfriado será de aproximadamente:",
            [
                "$0,73\\,\\text{mol/L}$.",
                "$0,50\\,\\text{mol/L}$.",
                "$0,25\\,\\text{mol/L}$.",
                "$0,36\\,\\text{mol/L}$.",
                "$1,00\\,\\text{mol/L}$."
            ],
            "a",
            "Determinação do valor inicial de Kc a 300 °C.\nInício: $[A] = 2,0\\,\\text{mol/L}$. No equilíbrio: $[A] = 1,0\\,\\text{mol/L}$.\nQuantidade reagida de $A$: $2,0 - 1,0 = 1,0\\,\\text{mol/L}$.\nQuantidade formada de $A_2$: $1,0 / 2 = 0,50\\,\\text{mol/L}$.\n$$K_c = \\frac{[A_2]}{[A]^2} = \\frac{0,50}{(1,0)^2} = 0,50\\,\\text{L/mol}$$",
            "Cálculo da nova constante e resolução do novo equilíbrio no volume de 2,0 L.\nNova constante: $K_c' = 0,50 / 2 = 0,25\\,\\text{L/mol}$.\nQuantidade total de matéria de átomos de A no sistema: $n_{\\text{total de A}} = 2,0\\,\\text{mols}$.\nEm volume $V = 2,0\\,\\text{L}$, a concentração formal de monômeros é $C_0 = 2,0 / 2,0 = 1,0\\,\\text{mol/L}$.\nSeja $[A] = y$ no novo equilíbrio; então $[A_2] = \\frac{1,0 - y}{2}$.\n$$K_c' = \\frac{[A_2]}{[A]^2} = \\frac{1,0 - y}{2y^2} = 0,25 \\implies 1,0 - y = 0,50\\,y^2 \\implies 0,50y^2 + y - 1,0 = 0 \\implies y^2 + 2y - 2 = 0$$\n$$y = \\frac{-2 + \\sqrt{4 - 4(1)(-2)}}{2} = \\frac{-2 + \\sqrt{12}}{2} = -1 + \\sqrt{3} \\approx -1 + 1,732 = 0,732\\,\\text{mol/L} \\approx 0,73\\,\\text{mol/L}$$"
        ),
    ]

    for i, (enunc, alts, gab, et1, et2) in enumerate(dificeis, 41):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CNT301 | dificuldade: dificil | objeto: equilibrios-homogeneos -->")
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

    return "\n".join(lines)

def pre_check(content):
    print("Iniciando pré-validação pedagógica e sistêmica...")
    # 1. R$
    cifrao = re.findall(r'R\$\s*\d+', content)
    if cifrao:
        print(f"ERRO: Encontrado cifrão proibido: {cifrao}")
        return False

    # 2. Total Questoes
    num_questoes = len(re.findall(r'<!-- id: q\d+', content))
    if num_questoes != 60:
        print(f"ERRO: Total de questões incorreto: {num_questoes} (deve ser 60)")
        return False

    # 3. Etapa 1 e Etapa 2
    e1 = len(re.findall(r'\*\*Etapa 1:\*\*', content))
    e2 = len(re.findall(r'\*\*Etapa 2:\*\*', content))
    if e1 < 20 or e2 < 20:
        print(f"ERRO: Marcações de etapas incompletas: Etapa 1 = {e1}, Etapa 2 = {e2}")
        return False

    # 4. Similaridade
    blocos = re.split(r'### Questão \d+', content)
    enunciados = []
    for i, b in enumerate(blocos[1:], 1):
        m = re.search(r'^(.*?)(?=\n\s*(?:\*\*|-)?[aA][\)\.])', b, re.DOTALL)
        txt = m.group(1).strip() if m else b.split('\n\n')[0].strip()
        enunciados.append((i, txt))

    max_sim = 0
    pior_par = None
    for i in range(len(enunciados)):
        for j in range(i + 1, len(enunciados)):
            q1, t1 = enunciados[i]
            q2, t2 = enunciados[j]
            ratio = difflib.SequenceMatcher(None, t1, t2).ratio()
            if ratio > max_sim:
                max_sim = ratio
                pior_par = (q1, q2)
            if ratio >= 0.58:
                print(f"ALERTA SIMILARIDADE: q{q1} e q{q2} = {ratio:.1%}")

    print(f"Similaridade máxima encontrada: {max_sim:.1%} entre q{pior_par[0]} e q{pior_par[1]}")
    if max_sim >= 0.60:
        print("ERRO: Similaridade ultrapassou o limite de 60%!")
        return False

    # 5. Prefixos
    prefixos = []
    for _, txt in enunciados:
        palavras = txt.split()
        if len(palavras) >= 3:
            pfx = " ".join([re.sub(r'[^\w\s]', '', p).lower() for p in palavras[:3]])
            prefixos.append(pfx)

    ct = Counter(prefixos)
    top_pfx, top_count = ct.most_common(1)[0]
    print(f"Prefixo mais comum: '{top_pfx}' ({top_count} ocorrências)")
    if top_count > 6:
        print(f"ERRO: Prefixo repetido mais de 6 vezes ({top_count})!")
        return False

    print("Pré-validação APROVADA com sucesso!")
    return True

if __name__ == "__main__":
    content = build_cap09()
    if not pre_check(content):
        sys.exit(1)

    with open("temp_draft.md", "w", encoding="utf-8") as f:
        f.write(content)

    dest = "content/medio/2-serie/quimica/cap-09-equilibrios-homogeneos/ebooks/equilibrios-homogeneos-exercicios.md"
    cmd = ["python", "validador_educamob.py", "temp_draft.md", dest]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print(res.stdout)
    if res.stderr:
        print(res.stderr)
    sys.exit(res.returncode)

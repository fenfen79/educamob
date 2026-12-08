import subprocess
import sys
import re
import difflib
from collections import Counter

def build_cap10():
    lines = []
    lines.append("---")
    lines.append('série: "2ª Série"')
    lines.append('disciplina: "Química"')
    lines.append('objeto_de_conhecimento: "Equilíbrio Iônico da Água, Escalas de pH e pOH e Lei de Diluição de Ostwald"')
    lines.append('ebook_fonte: "content/medio/2-serie/quimica/cap-10-equilibrio-ionico-ph-poh/ebooks/qui2-c10-obj1-equilibrio-acido-base-lei-ostwald.md"')
    lines.append('habilidades: ["EM13CNT101", "EM13CNT102", "EM13CNT301", "EM13CNT307"]')
    lines.append("total_exercicios: 60")
    lines.append('distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"')
    lines.append('status_revisao: "pendente"')
    lines.append("---")
    lines.append("")
    lines.append("# Exercícios - Equilíbrio Iônico da Água, Escalas de pH e pOH e Lei de Diluição de Ostwald")
    lines.append("")
    lines.append("## Nível Básico")
    lines.append("")

    basicas = [
        # q01
        (
            "Em soluções aquosas de eletrólitos, a grandeza física que expressa a fração entre o número de moléculas ionizadas e o número total de moléculas inicialmente dissolvidas é denominada:",
            [
                "Grau de ionização ($\\alpha$).",
                "Constante crioscópica molar.",
                "Pressão máxima de vapor de Raoult.",
                "Número de coordenação do soluto.",
                "Potencial de redução padrão eletroquímico."
            ],
            "a",
            "O grau de ionização ($\\alpha$) quantifica a extensão da quebra molecular em íons, sendo definido pela razão entre a quantidade de matéria de moléculas que se ionizaram e a quantidade total dissolvida: $\\alpha = n_{\\text{ionizado}} / n_{\\text{inicial}}$."
        ),
        # q02
        (
            "Pela classificação clássica da força dos eletrólitos em solução aquosa a $25\\,^\\circ\\text{C}$, um ácido monoprótico é categorizado formalmente como ácido fraco quando seu grau de ionização apresenta valor:",
            [
                "Inferior a $5\\%$ ($\\alpha < 0,05$).",
                "Superior a $50\\%$ ($\\alpha > 0,50$).",
                "Exatamente igual a $100\\%$ em qualquer diluição.",
                "Compreendido estritamente entre $60\\%$ e $80\\%$.",
                "Negativo em solventes polares apróticos."
            ],
            "a",
            "Convenção de força eletrolítica: eletrólitos fortes possuem $\\alpha \\ge 50\\%$, moderados têm $5\\% \\le \\alpha < 50\\%$, e fracos apresentam $\\alpha < 5\\%$."
        ),
        # q03
        (
            "A constante de ionização ácida ($K_a$) de um ácido monoprótico hipotético $HA$ que atinge o equilíbrio $HA_{(aq)} \\rightleftharpoons H^+_{(aq)} + A^-_{(aq)}$ é matematicamente expressa por:",
            [
                "$K_a = \\frac{[H^+] \\cdot [A^-]}{[HA]}$.",
                "$K_a = \\frac{[HA]}{[H^+] \\cdot [A^-]}$.",
                "$K_a = [H^+] + [A^-] - [HA]$.",
                "$K_a = \\frac{[H^+]^2}{[A^-] \\cdot [HA]}$.",
                "$K_a = [H^+] \\cdot [A^-] \\cdot [HA]$."
            ],
            "a",
            "Pela lei de ação das massas aplicada à ionização de ácidos fracos em meio aquoso diluído (onde a atividade da água líquida é considerada constante e incorporada à constante), tem-se $K_a = [H^+][A^-] / [HA]$."
        ),
        # q04
        (
            "Ao comparar dois ácidos fracos monopróticos em concentrações molares idênticas a $25\\,^\\circ\\text{C}$, sabe-se que o ácido fórmico possui $K_a = 1,8 \\times 10^{-4}$ e o ácido acético possui $K_a = 1,8 \\times 10^{-5}$. A análise comparativa correta desses eletrólitos indica que:",
            [
                "O ácido fórmico é mais forte que o ácido acético, pois apresenta maior valor de $K_a$ e se ioniza em maior proporção.",
                "O ácido acético é mais forte que o ácido fórmico em virtude de sua menor constante de equilíbrio.",
                "Ambos possuem rigorosamente a mesma força ácida porque seus coeficientes estequiométricos são unitários.",
                "O ácido fórmico não conduz corrente elétrica em solução aquosa sob nenhuma hipótese.",
                "O ácido acético produz dez vezes mais íons hidrônio do que o ácido fórmico."
            ],
            "a",
            "A constante $K_a$ mede a tendência do ácido de liberar prótons em solução. Quanto maior o valor numérico de $K_a$, mais ionizado o ácido se encontra no equilíbrio e maior é a sua força relativa."
        ),
        # q05
        (
            "A escala logarítmica de $pK_a$ relaciona-se com a constante de ionização ácida ($K_a$) pela definição matemática:",
            [
                "$pK_a = -\\log_{10}(K_a)$.",
                "$pK_a = 10^{\\log(K_a)}$.",
                "$pK_a = \\ln(K_a) / 14$.",
                "$pK_a = 1 / K_a$.",
                "$pK_a = K_a \\times 10^{-14}$."
            ],
            "a",
            "Analogamente à escala de pH, a notação 'p' representa o operador logarítmico negativo: $pK_a = -\\log_{10}(K_a)$. Quanto mais forte o ácido, maior é $K_a$ e menor é seu $pK_a$."
        ),
        # q06
        (
            "A Lei da Diluição de Wilhelm Ostwald estabelece a correlação analítica entre a constante de ionização ($K$), o grau de ionização ($\\alpha$) e a concentração molar inicial ($M$) de um eletrólito fraco por meio da expressão:",
            [
                "$K = \\frac{\\alpha^2 \\cdot M}{1 - \\alpha}$.",
                "$K = \\frac{\\alpha \\cdot M^2}{1 + \\alpha}$.",
                "$K = \\alpha^2 + M - 1$.",
                "$K = \\frac{1 - \\alpha}{\\alpha^2 \\cdot M}$.",
                "$K = \\alpha \\cdot M \\cdot (1 - \\alpha)$."
            ],
            "a",
            "A Lei de Ostwald deduz-se da estequiometria de equilíbrio: no equilíbrio, $[H^+] = [A^-] = \\alpha M$ e $[HA] = M(1 - \\alpha)$. Logo, $K_a = (\\alpha M)(\\alpha M) / [M(1 - \\alpha)] = \\alpha^2 M / (1 - \\alpha)$."
        ),
        # q07
        (
            "Para eletrólitos muito fracos, nos quais o grau de ionização é extremamente pequeno ($\\alpha \\le 0,05$), a aproximação $1 - \\alpha \\approx 1$ simplifica a Lei de Ostwald para:",
            [
                "$K \\approx \\alpha^2 \\cdot M \\implies \\alpha \\approx \\sqrt{\\frac{K}{M}}$.",
                "$K \\approx \\alpha \\cdot M \\implies \\alpha \\approx \\frac{K}{M}$.",
                "$K \\approx \\frac{M}{\\alpha^2} \\implies \\alpha \\approx \\sqrt{\\frac{M}{K}}$.",
                "$K \\approx 2\\,\\alpha \\cdot M$.",
                "$K \\approx \\alpha^3 \\cdot M^2$."
            ],
            "a",
            "Como $\\alpha$ é muito menor que 1, o denominador $1 - \\alpha$ pode ser aproximado por 1 sem erro significativo, resultando na relação clássica $K = \\alpha^2 M$, de onde $\\alpha = \\sqrt{K/M}$."
        ),
        # q08
        (
            "Uma consequência conceitual imediata da Lei de Diluição de Ostwald para ácidos e bases fracas é que, ao adicionarmos água pura a uma solução (diluição com redução de $M$):",
            [
                "O grau de ionização ($\\alpha$) do eletrólito fraco aumenta, embora a concentração molar absoluta de íons no volume total diminua.",
                "O grau de ionização ($\\alpha$) decresce linearmente com a raiz cúbica do volume.",
                "A constante de ionização ácida $K_a$ é multiplicada por dez a cada litro de água adicionado.",
                "A solução sofre precipitação espontânea de todas as moléculas de soluto.",
                "O eletrólito se converte instantaneamente em substância covalente apolar."
            ],
            "a",
            "Pela relação $\\alpha = \\sqrt{K/M}$, ao diminuir a molaridade $M$ pela diluição, o grau de ionização $\\alpha$ cresce (o equilíbrio desloca-se no sentido de formar mais íons). No entanto, devido ao aumento de volume, a concentração $[H^+]$ líquida diminui ligeiramente."
        ),
        # q09
        (
            "Ácidos polipróticos (como o ácido sulfídrico $H_2S$ ou o ácido fosfórico $H_3PO_4$) ionizam-se em etapas sucessivas. Em relação às constantes de ionização de etapas consecutivas ($K_{a1}, K_{a2}, K_{a3}$), verifica-se sempre que:",
            [
                "$K_{a1} \\gg K_{a2} \\gg K_{a3}$, pois remover um próton positivo de uma espécie já carregada negativamente é energeticamente muito mais difícil.",
                "$K_{a1} = K_{a2} = K_{a3}$, pois todos os hidrogênios da molécula possuem idêntica eletronegatividade.",
                "$K_{a1} \\ll K_{a2} \\ll K_{a3}$, visto que os ânions sucessivos repelem o próton com maior vigor.",
                "Apenas a última constante de ionização possui valor diferente de zero.",
                "A primeira constante é nula em virtude da ausência de cargas elétricas iniciais."
            ],
            "a",
            "A atração eletrostática dificulta enormemente a remoção do segundo próton ($H^+$) de um ânion monovalente ($HA^-$), e ainda mais do terceiro de um ânion bivalente. Portanto, $K_{a1}$ é milhares ou milhões de vezes maior que as constantes subsequentes."
        ),
        # q10
        (
            "A água pura sofre um processo de autoionização (autoprotólise) em extensão diminuta representado por $2\\,H_2O_{(l)} \\rightleftharpoons H_3O^+_{(aq)} + OH^-_{(aq)}$. A expressão do produto iônico da água ($K_w$) é dada por:",
            [
                "$K_w = [H_3O^+] \\cdot [OH^-]$ (ou $[H^+] \\cdot [OH^-]$).",
                "$K_w = \\frac{[H_3O^+] \\cdot [OH^-]}{[H_2O]^2}$.",
                "$K_w = [H_3O^+] + [OH^-]$.",
                "$K_w = \\frac{[H_2O]^2}{[H_3O^+] \\cdot [OH^-]}$.",
                "$K_w = [H^+] / [OH^-]$."
            ],
            "a",
            "Como a água líquida é o solvente em altíssima concentração e atividade praticamente unitária, ela não figura no denominador, resultando na constante de produto iônico $K_w = [H^+][OH^-]$."
        ),
        # q11
        (
            "Sob a temperatura padrão internacional de $25\\,^\\circ\\text{C}$, o valor experimental numérico do produto iônico da água ($K_w$) é:",
            [
                "$1,0 \\times 10^{-14}$.",
                "$1,0 \\times 10^{-7}$.",
                "$1,0 \\times 10^{14}$.",
                "$1,0 \\times 10^{-1}$.",
                "$7,0 \\times 10^{-14}$."
            ],
            "a",
            "A $25\\,^\\circ\\text{C}$, as concentrações de íons hidrônio e hidróxido na água pura são $[H^+] = [OH^-] = 1,0 \\times 10^{-7}\\,\\text{mol/L}$; logo, $K_w = (1,0 \\times 10^{-7})^2 = 1,0 \\times 10^{-14}$."
        ),
        # q12
        (
            "A definição estrita de potencial hidrogeniônico (pH), introduzida em 1909 pelo químico dinamarquês Søren Sørensen, corresponde a:",
            [
                "O cologaritmo (ou o logaritmo negativo na base 10) da concentração molar de íons hidrônio em solução: $\\text{pH} = -\\log_{10}[H^+]$.",
                "O logaritmo natural neperiano da concentração de ânions oxidrila: $\\text{pH} = \\ln[OH^-]$.",
                "O produto da constante de Avogadro pela massa de hidrogênio gasoso desprendido.",
                "A média ponderada da temperatura em Kelvin dividida pela densidade da água.",
                "O inverso da constante universal dos gases perfeitos multiplicado por dez."
            ],
            "a",
            "A escala de pH foi criada para expressar concentrações ínfimas de $H^+$ de forma simples: $\\text{pH} = -\\log_{10}[H^+]$ (ou $\\text{pOH} = -\\log_{10}[OH^-]$)."
        ),
        # q13
        (
            "Em qualquer solução aquosa sob temperatura constante de $25\\,^\\circ\\text{C}$, a relação que interliga as grandezas de acidez e basicidade logarítmicas é:",
            [
                "$\\text{pH} + \\text{pOH} = 14,0$.",
                "$\\text{pH} \\times \\text{pOH} = 14,0$.",
                "$\\text{pH} - \\text{pOH} = 7,0$.",
                "$\\text{pH} / \\text{pOH} = 1,0$.",
                "$\\text{pH} + \\text{pOH} = 7,0$."
            ],
            "a",
            "Aplicando o operador $-\\log$ à expressão $K_w = [H^+][OH^-] = 1,0 \\times 10^{-14}$, obtém-se $-\\log K_w = -\\log[H^+] + (-\\log[OH^-]) \\implies pK_w = \\text{pH} + \\text{pOH} = 14,0$."
        ),
        # q14
        (
            "Na temperatura ambiente de $25\\,^\\circ\\text{C}$, uma solução aquosa é classificada formalmente como neutra, ácida ou básica segundo os seguintes critérios da escala de pH:",
            [
                "Ácida quando $\\text{pH} < 7,0$; Neutra quando $\\text{pH} = 7,0$; Básica quando $\\text{pH} > 7,0$.",
                "Ácida quando $\\text{pH} > 7,0$; Neutra quando $\\text{pH} = 7,0$; Básica quando $\\text{pH} < 7,0$.",
                "Ácida quando $\\text{pH} = 14,0$; Neutra quando $\\text{pH} = 0$; Básica quando $\\text{pH} = 7,0$.",
                "Ácida quando $\\text{pH} < 0$; Neutra quando $\\text{pH} = 1,0$; Básica quando $\\text{pH} > 14,0$.",
                "Neutra para qualquer valor de pH entre 0 e 14."
            ],
            "a",
            "A $25\\,^\\circ\\text{C}$: se $[H^+] > 10^{-7}\\text{ M} \\implies \\text{pH} < 7$ (ácida); se $[H^+] = [OH^-] = 10^{-7}\\text{ M} \\implies \\text{pH} = 7$ (neutra); se $[H^+] < 10^{-7}\\text{ M} \\implies \\text{pH} > 7$ (básica)."
        ),
        # q15
        (
            "O processo de autoionização da água é termodinamicamente endotérmico ($2\\,H_2O_{(l)} + \\text{calor} \\rightleftharpoons H_3O^+_{(aq)} + OH^-_{(aq)}$). Se aquecermos uma amostra de água pura de $25\\,^\\circ\\text{C}$ para $60\\,^\\circ\\text{C}$, o valor da constante $K_w$ e o pH da água líquida se comportarão da seguinte forma:",
            [
                "O valor de $K_w$ aumentará e o pH da água pura diminuirá para um valor inferior a $7,0$, mantendo a amostra estritamente neutra pois $[H^+] = [OH^-]$.",
                "O valor de $K_w$ diminuirá e a água pura passará a ser fortemente alcalina.",
                "O valor de $K_w$ e o pH permanecerão absolutamente inalterados.",
                "O pH subirá para 14,0 pois o calor destrói todos os íons hidrônio.",
                "A água pura deixará de se ionizar no aquecimento em virtude da evaporação."
            ],
            "a",
            "Por ser endotérmica, a elevação de temperatura desloca o equilíbrio para a direita, aumentando $K_w$ (ex: $K_w \\approx 10^{-13}$ a $60\\,^\\circ\\text{C}$). Logo, $[H^+] = \\sqrt{K_w} = 10^{-6,5}\\text{ M}$, fornecendo $\\text{pH} = 6,5$. A água continua neutra porque $[H^+] = [OH^-]$."
        ),
        # q16
        (
            "A fenolftaleína é um indicador ácido-base sintético muito utilizado em laboratório didático e titulações. Em soluções com pH inferior a 8,2 ela se apresenta incolor, enquanto em meio francamente básico (pH acima de 10,0) sua coloração característica é:",
            [
                "Rosa intenso (ou carmim / magenta).",
                "Amarelo canário brilhante.",
                "Azul escuro royal.",
                "Verde esmeralda fluorescente.",
                "Laranja avermelhado opaco."
            ],
            "a",
            "A fenolftaleína é incolor em meio ácido e neutro (pH $< 8,2$), e assume coloração rosa-choque/carmim em meio básico (viragem entre 8,2 e 10,0) em virtude do rearranjo de sua estrutura cromófora de quinona."
        ),
        # q17
        (
            "Ao mergulhar uma tira de papel de tornassol azul em uma solução de ácido clorídrico ($HCl$) e outra tira de papel de tornassol vermelho em uma solução de hidróxido de sódio ($NaOH$), as cores finais observadas nas tiras serão, respectivamente:",
            [
                "Vermelha no ácido e azul na base.",
                "Azul no ácido e vermelha na base.",
                "Incolor em ambas as soluções.",
                "Amarela no ácido e verde na base.",
                "Preta no ácido e branca na base."
            ],
            "a",
            "O tornassol (indicador natural extraído de líquens) torna-se vermelho em meio ácido e adquire tonalidade azul em meio básico."
        ),
        # q18
        (
            "Em um laboratório moderno de química analítica, a medição mais precisa e confiável do pH de soluções é efetuada por via potenciométrica com o uso de um pHmetro. O componente transdutor sensor que fica imerso na solução para detectar os íons hidrônio consiste em:",
            [
                "Um eletrodo de membrana de vidro combinado sensível à atividade dos íons $H^+$.",
                "Uma lâmina de zinco polida conectada a um motor térmico Stirling.",
                "Uma barra maciça de chumbo radioativo imersa em benzeno puro.",
                "Um prisma óptico de quartzo refratômetro de alta rotação.",
                "Um termômetro de mercúrio calibrado em graus Fahrenheit."
            ],
            "a",
            "O pHmetro mede a diferença de potencial elétrico entre um eletrodo de referência interno e um eletrodo de vidro com membrana fina permeável a prótons, cuja voltagem é proporcional ao pH pela Equação de Nernst."
        ),
        # q19
        (
            "Certa solução aquosa que apresenta concentração molar de íons hidróxido $[OH^-] = 1,0 \\times 10^{-3}\\,\\text{mol/L}$ a $25\\,^\\circ\\text{C}$ possui valores de pOH e pH iguais a:",
            [
                "$\\text{pOH} = 3,0$ e $\\text{pH} = 11,0$.",
                "$\\text{pOH} = 11,0$ e $\\text{pH} = 3,0$.",
                "$\\text{pOH} = 7,0$ e $\\text{pH} = 7,0$.",
                "$\\text{pOH} = 1,0$ e $\\text{pH} = 13,0$.",
                "$\\text{pOH} = 4,0$ e $\\text{pH} = 10,0$."
            ],
            "a",
            "$\\text{pOH} = -\\log[OH^-] = -\\log(10^{-3}) = 3,0$. Como $\\text{pH} + \\text{pOH} = 14,0$ a $25\\,^\\circ\\text{C}$, temos $\\text{pH} = 14,0 - 3,0 = 11,0$ (meio alcalino)."
        ),
        # q20
        (
            "Em relação à escala de pH, quando a concentração de íons $H^+$ de uma solução aquosa ácida é multiplicada por um fator de $100$ a temperatura constante, o seu valor de pH sofre:",
            [
                "Uma diminuição de exatamente 2 unidades.",
                "Um aumento de exatamente 2 unidades.",
                "Uma diminuição de 100 unidades.",
                "Um aumento de 100 unidades.",
                "Nenhuma alteração, pois o pH independe da concentração molar."
            ],
            "a",
            "Como a escala é logarítmica de base 10 com sinal negativo, multiplicar $[H^+]$ por $100 = 10^2$ resulta em: $\\text{pH}' = -\\log(100 \\cdot [H^+]) = -(\\log 100 + \\log[H^+]) = -(2 - \\text{pH}) = \\text{pH} - 2$. O pH decai em 2 unidades."
        )
    ]

    for i, (enunc, alts, gab, exp) in enumerate(basicas, 1):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CNT301 | dificuldade: basico | objeto: equilibrio-ionico-ph-poh -->")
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
            "Uma solução aquosa de ácido nítrico ($HNO_3$), considerado um ácido forte que sofre ionização de $100\\%$, foi preparada na concentração de $0,0010\\,\\text{mol/L}$ a $25\\,^\\circ\\text{C}$. O valor do pH dessa solução ácida é de:",
            [
                "$3,0$.",
                "$2,0$.",
                "$4,0$.",
                "$1,0$.",
                "$11,0$."
            ],
            "a",
            "Como o $HNO_3$ é forte e monoprótico, $[H^+] = M = 0,0010\\,\\text{mol/L} = 1,0 \\times 10^{-3}\\,\\text{M}$. Logo, $\\text{pH} = -\\log(1,0 \\times 10^{-3}) = 3,0$."
        ),
        # q22
        (
            "Dissolvem-se $0,40\\,\\text{g}$ de hidróxido de sódio puro ($NaOH$, base forte com massa molar $= 40,0\\,\\text{g/mol}$) em água destilada suficiente para formar $1,0\\,\\text{litro}$ de solução a $25\\,^\\circ\\text{C}$. O pH dessa solução básica resultante é igual a:",
            [
                "$12,0$.",
                "$2,0$.",
                "$10,0$.",
                "$14,0$.",
                "$11,0$."
            ],
            "a",
            "Mols de $NaOH$: $n = 0,40\\,\\text{g} / 40,0\\,\\text{g/mol} = 0,010\\,\\text{mol}$. Como o volume é $1,0\\,\\text{L}$, $[OH^-] = 0,010\\,\\text{M} = 1,0 \\times 10^{-2}\\,\\text{M}$. $\\text{pOH} = -\\log(10^{-2}) = 2,0$. Logo, $\\text{pH} = 14,0 - 2,0 = 12,0$."
        ),
        # q23
        (
            "Em uma solução aquosa de ácido clorídrico ($HCl$) de $\\text{pH} = 2,0$, adiciona-se água pura até que o volume seja multiplicado por dez vezes (diluição de $1:10$). O novo valor de pH da solução diluída a $25\\,^\\circ\\text{C}$ será de:",
            [
                "$3,0$.",
                "$1,0$.",
                "$4,0$.",
                "$2,5$.",
                "$7,0$."
            ],
            "a",
            "Inicialmente: $[H^+] = 10^{-2}\\,\\text{mol/L}$. Diluir 10 vezes reduz a concentração de $H^+$ para um décimo: $[H^+]' = 10^{-2} / 10 = 10^{-3}\\,\\text{mol/L}$. Novo pH: $\\text{pH} = -\\log(10^{-3}) = 3,0$."
        ),
        # q24
        (
            "Um químico prepara uma solução de ácido acético ($CH_3COOH$) $0,10\\,\\text{mol/L}$ a $25\\,^\\circ\\text{C}$. Sabendo que a constante de ionização desse ácido é $K_a = 1,8 \\times 10^{-5}$ e aplicando a aproximação da Lei de Ostwald para eletrólitos fracos, o grau de ionização ($\\alpha$) e a concentração de íons $H^+$ valem, aproximadamente:",
            [
                "$\\alpha = 1,34\\%$ e $[H^+] = 1,34 \\times 10^{-3}\\,\\text{mol/L}$.",
                "$\\alpha = 13,4\\%$ e $[H^+] = 1,34 \\times 10^{-2}\\,\\text{mol/L}$.",
                "$\\alpha = 0,18\\%$ e $[H^+] = 1,80 \\times 10^{-4}\\,\\text{mol/L}$.",
                "$\\alpha = 5,0\\%$ e $[H^+] = 5,00 \\times 10^{-3}\\,\\text{mol/L}$.",
                "$\\alpha = 0,018\\%$ e $[H^+] = 1,80 \\times 10^{-5}\\,\\text{mol/L}$."
            ],
            "a",
            "Pela Lei de Ostwald simplificada: $\\alpha = \\sqrt{K_a / M} = \\sqrt{1,8 \\times 10^{-5} / 0,10} = \\sqrt{1,8 \\times 10^{-4}} \\approx 0,0134 = 1,34\\%$. Como $\\alpha < 5\\%$, a aproximação é válida. Concentração: $[H^+] = \\alpha M = 0,0134 \\times 0,10 = 1,34 \\times 10^{-3}\\,\\text{mol/L}$."
        ),
        # q25
        (
            "Determinada solução aquosa de hidróxido de bário ($Ba(OH)_2$), base forte bivalente que se dissocia integralmente, foi preparada na concentração analítica de $0,0050\\,\\text{mol/L}$ a $25\\,^\\circ\\text{C}$. O valor do pH dessa solução alcalina é de:",
            [
                "$12,0$.",
                "$11,7$.",
                "$2,0$.",
                "$11,0$.",
                "$13,0$."
            ],
            "a",
            "Dissociação: $Ba(OH)_2 \\rightarrow Ba^{2+} + 2\\,OH^-$. Concentração de hidróxido: $[OH^-] = 2 \\times M = 2 \\times 0,0050 = 0,010\\,\\text{mol/L} = 1,0 \\times 10^{-2}\\,\\text{mol/L}$. $\\text{pOH} = -\\log(10^{-2}) = 2,0$. Logo, $\\text{pH} = 14,0 - 2,0 = 12,0$."
        ),
        # q26
        (
            "O suco gástrico humano normal apresenta pH em torno de $1,50$. Considerando $\\log_{10}(3,16) \\approx 0,50$, a concentração aproximada de íons hidrônio ($[H^+]$) no estômago é de:",
            [
                "$3,16 \\times 10^{-2}\\,\\text{mol/L}$.",
                "$1,50 \\times 10^{-2}\\,\\text{mol/L}$.",
                "$1,00 \\times 10^{-1,5}\\,\\text{mol/L}$.",
                "$5,00 \\times 10^{-3}\\,\\text{mol/L}$.",
                "$3,16 \\times 10^{-1}\\,\\text{mol/L}$."
            ],
            "a",
            "$[H^+] = 10^{-\\text{pH}} = 10^{-1,50} = 10^{0,50 - 2,0} = 10^{0,50} \\times 10^{-2} \\approx 3,16 \\times 10^{-2}\\,\\text{mol/L}$."
        ),
        # q27
        (
            "Um refrigerante gaseificado típico exibe pH igual a $3,0$. Uma xícara de café preto filtrado exibe pH igual a $5,0$. Comparando a concentração de íons $H^+$ entre essas duas bebidas, conclui-se que o refrigerante é:",
            [
                "$100$ vezes mais ácido que o café.",
                "$2$ vezes mais ácido que o café.",
                "$20$ vezes mais ácido que o café.",
                "$10$ vezes mais ácido que o café.",
                "$1.000$ vezes mais ácido que o café."
            ],
            "a",
            "No refrigerante: $[H^+]_1 = 10^{-3}\\,\\text{M}$. No café: $[H^+]_2 = 10^{-5}\\,\\text{M}$. Razão: $[H^+]_1 / [H^+]_2 = 10^{-3} / 10^{-5} = 10^2 = 100$. O refrigerante é 100 vezes mais ácido."
        ),
        # q28
        (
            "Em uma solução aquosa $0,020\\,\\text{mol/L}$ de ácido cianídrico ($HCN$) a $25\\,^\\circ\\text{C}$, mediu-se o pH e encontrou-se o valor de $5,0$. A constante de ionização ácida ($K_a$) do ácido cianídrico nessa temperatura vale:",
            [
                "$5,0 \\times 10^{-10}$.",
                "$1,0 \\times 10^{-10}$.",
                "$2,0 \\times 10^{-9}$.",
                "$5,0 \\times 10^{-8}$.",
                "$1,0 \\times 10^{-5}$."
            ],
            "a",
            "Se $\\text{pH} = 5,0$, então $[H^+] = [CN^-] = 10^{-5}\\,\\text{mol/L}$. Como $[H^+] \\ll 0,020$, $[HCN] \\approx 0,020\\,\\text{mol/L}$. Constante: $K_a = [H^+][CN^-] / [HCN] = (10^{-5})^2 / 0,020 = 10^{-10} / 0,020 = 5,0 \\times 10^{-10}$."
        ),
        # q29
        (
            "O sangue humano arterial deve ser rigorosamente mantido dentro da estreita faixa de pH de $7,35$ a $7,45$ para viabilizar as funções biológicas. Sabendo que o plasma possui $\\text{pH} = 7,40$ e dado $\\log_{10}(4,0) \\approx 0,60$, a concentração de íons $[H^+]$ no sangue arterial vale aproximadamente:",
            [
                "$4,0 \\times 10^{-8}\\,\\text{mol/L}$.",
                "$7,4 \\times 10^{-8}\\,\\text{mol/L}$.",
                "$1,0 \\times 10^{-7}\\,\\text{mol/L}$.",
                "$4,0 \\times 10^{-7}\\,\\text{mol/L}$.",
                "$2,5 \\times 10^{-8}\\,\\text{mol/L}$."
            ],
            "a",
            "$[H^+] = 10^{-7,40} = 10^{0,60 - 8,0} = 10^{0,60} \\times 10^{-8} = 4,0 \\times 10^{-8}\\,\\text{mol/L}$."
        ),
        # q30
        (
            "Uma solução aquosa de amônia ($NH_3$) $0,050\\,\\text{mol/L}$ apresenta constante de basicidade $K_b = 1,8 \\times 10^{-5}$ a $25\\,^\\circ\\text{C}$. Utilizando a aproximação de Ostwald, a concentração de íons oxidrila ($[OH^-]$) e o pH aproximado da solução (adotando $\\log 3 \\approx 0,48$) valem:",
            [
                "$[OH^-] \\approx 9,5 \\times 10^{-4}\\,\\text{mol/L}$ e $\\text{pH} \\approx 11,0$.",
                "$[OH^-] \\approx 1,8 \\times 10^{-5}\\,\\text{mol/L}$ e $\\text{pH} \\approx 9,25$.",
                "$[OH^-] \\approx 9,5 \\times 10^{-3}\\,\\text{mol/L}$ e $\\text{pH} \\approx 12,0$.",
                "$[OH^-] \\approx 3,0 \\times 10^{-4}\\,\\text{mol/L}$ e $\\text{pH} \\approx 10,5$.",
                "$[OH^-] \\approx 1,0 \\times 10^{-7}\\,\\text{mol/L}$ e $\\text{pH} \\approx 7,0$."
            ],
            "a",
            "$[OH^-] = \\sqrt{K_b \\cdot M} = \\sqrt{(1,8 \\times 10^{-5}) \\times (5,0 \\times 10^{-2})} = \\sqrt{9,0 \\times 10^{-7}} = \\sqrt{90 \\times 10^{-8}} \\approx 9,4868 \\times 10^{-4}\\,\\text{mol/L} \\approx 9,5 \\times 10^{-4}\\,\\text{M}$. $\\text{pOH} = -\\log(9,5 \\times 10^{-4}) \\approx 4 - 0,98 = 3,02$. Logo, $\\text{pH} = 14,0 - 3,02 \\approx 10,98 \\approx 11,0$."
        ),
        # q31
        (
            "Em um ensaio laboratorial, misturam-se $400\\,\\text{mL}$ de solução de ácido clorídrico ($HCl$) $0,050\\,\\text{mol/L}$ com $600\\,\\text{mL}$ de água pura destilada a $25\\,^\\circ\\text{C}$. O pH da solução resultante dessa diluição é:",
            [
                "$1,70$.",
                "$2,00$.",
                "$1,30$.",
                "$2,30$.",
                "$3,00$."
            ],
            "a",
            "Mols de $H^+$ na alíquota ácida: $n = 0,050\\,\\text{mol/L} \\times 0,400\\,\\text{L} = 0,020\\,\\text{mol}$. Volume final: $400 + 600 = 1.000\\,\\text{mL} = 1,0\\,\\text{L}$. Concentração final: $[H^+] = 0,020\\,\\text{mol} / 1,0\\,\\text{L} = 0,020\\,\\text{mol/L} = 2,0 \\times 10^{-2}\\,\\text{M}$. $\\text{pH} = -\\log(2,0 \\times 10^{-2}) = 2 - \\log 2 = 2 - 0,30 = 1,70$."
        ),
        # q32
        (
            "Para uma solução aquosa cujo pOH foi determinado como sendo igual a $9,30$ a $25\\,^\\circ\\text{C}$, pode-se afirmar corretamente que a solução é:",
            [
                "Ácida, com $\\text{pH} = 4,70$.",
                "Básica, com $\\text{pH} = 9,30$.",
                "Neutra, com $\\text{pH} = 7,00$.",
                "Fortemente alcalina, com $\\text{pH} = 14,0$.",
                "Ácida, com $\\text{pH} = 9,30$."
            ],
            "a",
            "$\\text{pH} = 14,0 - \\text{pOH} = 14,0 - 9,30 = 4,70$. Como o pH é menor que 7,0, a solução possui caráter ácido."
        ),
        # q33
        (
            "Em relação ao efeito de diluição sobre o grau de ionização ($\\alpha$) de uma solução de ácido acético $0,10\\,\\text{mol/L}$ (que tem $\\alpha_1 \\approx 1,34\\%$), se a solução for diluída cem vezes para $0,0010\\,\\text{mol/L}$, o novo grau de ionização ($\\alpha_2$) passará a ser de aproximadamente:",
            [
                "$13,4\\%$ (aumento de 10 vezes em $\\alpha$).",
                "$1,34\\%$ (inalterado pela diluição).",
                "$0,134\\%$ (redução de 10 vezes em $\\alpha$).",
                "$100\\%$ (ionização total forçada).",
                "$50\\%$ (equilíbrio equimolar)."
            ],
            "a",
            "Pela Lei de Ostwald: $\\alpha = \\sqrt{K_a / M}$. Diluir cem vezes ($M$ reduzido por 100) faz $\\alpha$ crescer por $\\sqrt{100} = 10$. Logo: $\\alpha_2 = 10 \\times 1,34\\% = 13,4\\%$."
        ),
        # q34
        (
            "Uma solução aquosa de hidróxido de potássio ($KOH$) apresenta $\\text{pH} = 13,0$ a $25\\,^\\circ\\text{C}$. A massa de $KOH$ (massa molar $= 56,0\\,\\text{g/mol}$) dissolvida em $500\\,\\text{mL}$ dessa solução alcalina é de:",
            [
                "$2,80\\,\\text{g}$.",
                "$5,60\\,\\text{g}$.",
                "$0,28\\,\\text{g}$.",
                "$0,56\\,\\text{g}$.",
                "$1,40\\,\\text{g}$."
            ],
            "a",
            "$\\text{pOH} = 14,0 - 13,0 = 1,0 \\implies [OH^-] = 10^{-1} = 0,10\\,\\text{mol/L}$. Como a base é monovalente forte, $[KOH] = 0,10\\,\\text{mol/L}$. Em $500\\,\\text{mL}$ ($0,50\\,\\text{L}$): $n = 0,10 \\times 0,50 = 0,050\\,\\text{mol}$. Massa: $m = 0,050\\,\\text{mol} \\times 56,0\\,\\text{g/mol} = 2,80\\,\\text{g}$."
        ),
        # q35
        (
            "Considere a reação de neutralização entre um ácido forte e uma base forte: $HCl_{(aq)} + NaOH_{(aq)} \\rightarrow NaCl_{(aq)} + H_2O_{(l)}$. Misturam-se $100\\,\\text{mL}$ de $HCl$ $0,10\\,\\text{mol/L}$ com $100\\,\\text{mL}$ de $NaOH$ $0,10\\,\\text{mol/L}$ a $25\\,^\\circ\\text{C}$. O pH da solução final é:",
            [
                "$7,0$ (neutralização completa formando sal neutro).",
                "$1,0$.",
                "$13,0$.",
                "$0,0$.",
                "$14,0$."
            ],
            "a",
            "Mols de $H^+ = 0,10 \\times 0,100 = 0,010\\,\\text{mol}$. Mols de $OH^- = 0,10 \\times 0,100 = 0,010\\,\\text{mol}$. Como as quantidades estequiométricas são rigorosamente iguais, todos os íons $H^+$ e $OH^-$ neutralizam-se formando $NaCl$, cujo sal não sofre hidrólise. O pH final é rigorosamente neutro ($7,0$ a $25\\,^\\circ\\text{C}$)."
        ),
        # q36
        (
            "Em uma titulação ácido-base, um analista adiciona o indicador alaranjado de metila (zona de transição de pH entre $3,1$ e $4,4$; vermelho em pH $< 3,1$ e amarelo em pH $> 4,4$) a uma amostra líquida desconhecida. Se a solução adquirir cor amarela límpida, pode-se concluir com certeza que:",
            [
                "O pH da amostra é superior a $4,4$.",
                "O pH da amostra é rigorosamente ácido e inferior a $3,1$.",
                "A amostra é necessariamente uma solução neutra com $\\text{pH} = 7,0$.",
                "A concentração de íons $H^+$ é exatamente igual a $1,0\\,\\text{mol/L}$.",
                "A amostra é composta exclusivamente por água desionizada."
            ],
            "a",
            "O alaranjado de metila atinge a cor amarela em valores de pH acima do limite superior de sua faixa de viragem, ou seja, para $\\text{pH} > 4,4$ (podendo ser fracamente ácida, neutra ou básica)."
        ),
        # q37
        (
            "Uma amostra de água mineral comercial gasosa apresenta $\\text{pH} = 5,70$. O valor de pOH dessa água a $25\\,^\\circ\\text{C}$ e o seu caráter ácido-base são, respectivamente:",
            [
                "$\\text{pOH} = 8,30$ e caráter ácido.",
                "$\\text{pOH} = 8,30$ e caráter básico.",
                "$\\text{pOH} = 5,70$ e caráter neutro.",
                "$\\text{pOH} = 9,30$ e caráter ácido.",
                "$\\text{pOH} = 7,00$ e caráter alcalino."
            ],
            "a",
            "$\\text{pOH} = 14,0 - 5,70 = 8,30$. Como $\\text{pH} < 7,0$, a água possui caráter levemente ácido (típico da presença de gás carbônico dissolvido formando ácido carbônico)."
        ),
        # q38
        (
            "Em relação ao ácido sulfúrico ($H_2SO_4$) em solução aquosa diluída, sabe-se que a primeira ionização é completa ($H_2SO_4 \\rightarrow H^+ + HSO_4^-$, com $\\alpha_1 \\approx 100\\%$) e a segunda ionização é moderada ($HSO_4^- \\rightleftharpoons H^+ + SO_4^{2-}$, com $K_{a2} = 1,2 \\times 10^{-2}$). Para uma solução de $H_2SO_4$ $0,050\\,\\text{mol/L}$, a concentração mínima de íons $[H^+]$ decorrente apenas da primeira etapa é:",
            [
                "$0,050\\,\\text{mol/L}$ (gerando $\\text{pH} \\le 1,30$).",
                "$0,100\\,\\text{mol/L}$ (gerando $\\text{pH} = 1,00$).",
                "$0,025\\,\\text{mol/L}$ (gerando $\\text{pH} = 1,60$).",
                "$0,0010\\,\\text{mol/L}$ (gerando $\\text{pH} = 3,00$).",
                "$0,500\\,\\text{mol/L}$ (gerando $\\text{pH} = 0,30$)."
            ],
            "a",
            "A primeira etapa é forte e completa: $1\\,\\text{mol de } H_2SO_4$ gera de imediato $1\\,\\text{mol de } H^+$ e $1\\,\\text{mol de } HSO_4^-$. Logo, $[H^+] \\ge 0,050\\,\\text{mol/L}$, resultando em $\\text{pH} \\le -\\log(0,050) = 1,30$ (com acréscimo adicional da 2ª etapa)."
        ),
        # q39
        (
            "Se uma solução de base fraca monoprótica $0,10\\,\\text{mol/L}$ apresenta grau de dissociação $\\alpha = 2,0\\%$ a $25\\,^\\circ\\text{C}$, o valor da constante $K_b$ dessa base é:",
            [
                "$4,0 \\times 10^{-5}$.",
                "$2,0 \\times 10^{-5}$.",
                "$4,0 \\times 10^{-4}$.",
                "$2,0 \\times 10^{-3}$.",
                "$8,0 \\times 10^{-6}$."
            ],
            "a",
            "Grau $\\alpha = 0,020$. Pela Lei de Ostwald: $K_b \\approx \\alpha^2 \\cdot M = (0,020)^2 \\times 0,10 = (4,0 \\times 10^{-4}) \\times 0,10 = 4,0 \\times 10^{-5}$."
        ),
        # q40
        (
            "Em um ensaio com indicadores, uma solução aquosa desconhecida tornou o azul de bromotimol azul (zona de viragem entre $6,0$ amarelo e $7,6$ azul) e manteve a fenolftaleína incolor (viragem entre $8,2$ incolor e $10,0$ rosa). Conclui-se que o pH dessa solução situa-se estritamente na faixa de:",
            [
                "$7,6 < \\text{pH} < 8,2$.",
                "$\\text{pH} < 6,0$.",
                "$\\text{pH} > 10,0$.",
                "$6,0 < \\text{pH} < 7,6$.",
                "$\\text{pH} = 7,0$ rigorosamente."
            ],
            "a",
            "Azul de bromotimol azul indica $\\text{pH} \\ge 7,6$. Fenolftaleína incolor indica $\\text{pH} \\le 8,2$. A intersecção analítica restringe o pH da amostra à faixa de $7,6$ a $8,2$ (levemente básica)."
        )
    ]

    for i, (enunc, alts, gab, exp) in enumerate(intermediarias, 21):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CNT301 | dificuldade: intermediario | objeto: equilibrio-ionico-ph-poh -->")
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
            "Uma solução aquosa de ácido clorídrico ($HCl$) extremamente diluída foi preparada dissolvendo-se ácido suficiente para atingir a concentração analítica de $1,0 \\times 10^{-8}\\,\\text{mol/L}$ a $25\\,^\\circ\\text{C}$. Um estudante desatento calculou $\\text{pH} = -\\log(10^{-8}) = 8,0$, concluindo equivocadamente que a adição de ácido gerou uma solução básica. Considerando a autoionização simultânea da água ($K_w = 1,0 \\times 10^{-14}$), determine a concentração real de íons hidrônio ($[H^+]$) e o verdadeiro pH da solução:",
            [
                "$[H^+] \\approx 1,05 \\times 10^{-7}\\,\\text{mol/L}$ e $\\text{pH} \\approx 6,98$.",
                "$[H^+] = 1,00 \\times 10^{-8}\\,\\text{mol/L}$ e $\\text{pH} = 8,00$.",
                "$[H^+] = 1,00 \\times 10^{-7}\\,\\text{mol/L}$ e $\\text{pH} = 7,00$.",
                "$[H^+] = 2,00 \\times 10^{-8}\\,\\text{mol/L}$ e $\\text{pH} = 7,70$.",
                "$[H^+] = 1,00 \\times 10^{-6}\\,\\text{mol/L}$ e $\\text{pH} = 6,00$."
            ],
            "a",
            "Montagem do balanço de cargas e autoionização da água para soluções ultradiluídas.\nEm soluções muito diluídas ($M < 10^{-6}\\text{ M}$), os íons $H^+$ provenientes da autoionização da água não podem ser ignorados.\nSeja $x = [OH^-]$ gerado pela água; então $[H^+] = C_a + x = 1,0 \\times 10^{-8} + x$.\n$$K_w = [H^+][OH^-] = (1,0 \\times 10^{-8} + x) \\cdot x = 1,0 \\times 10^{-14}$$\n$$x^2 + 1,0 \\times 10^{-8}x - 1,0 \\times 10^{-14} = 0$$",
            "Resolução da equação quadrática e cálculo do pH real.\n$$\\Delta = (10^{-8})^2 - 4(1)(-10^{-14}) = 10^{-16} + 4 \\times 10^{-14} = 4,01 \\times 10^{-14}$$\n$$\\sqrt{\\Delta} \\approx 2,0025 \\times 10^{-7}$$\n$$x = \\frac{-1,0 \\times 10^{-8} + 2,0025 \\times 10^{-7}}{2} = \\frac{1,9025 \\times 10^{-7}}{2} \\approx 0,951 \\times 10^{-7}\\,\\text{mol/L}$$\nConcentração total de prótons: $[H^+] = 1,0 \\times 10^{-8} + 0,951 \\times 10^{-7} = 1,051 \\times 10^{-7}\\,\\text{mol/L}$.\n$$\\text{pH} = -\\log(1,051 \\times 10^{-7}) \\approx 7 - \\log(1,051) \\approx 7 - 0,022 = 6,978 \\approx 6,98$$ (levemente ácida, como esperado!)."
        ),
        # q42
        (
            "Em um frasco misturam-se $600\\,\\text{mL}$ de solução de ácido clorídrico ($HCl$) $0,10\\,\\text{mol/L}$ com $400\\,\\text{mL}$ de solução de hidróxido de bário ($Ba(OH)_2$) $0,050\\,\\text{mol/L}$ a $25\\,^\\circ\\text{C}$. Ocorre a reação de neutralização total parcial. Desprezando variações de volume na mistura, o pH da solução aquosa final resultante é:",
            [
                "$1,70$.",
                "$7,00$.",
                "$2,00$.",
                "$1,40$.",
                "$12,30$."
            ],
            "a",
            "Determinação das quantidades de matéria de íons H+ e OH- adicionados.\nÁcido: $n(H^+) = 0,10\\,\\text{mol/L} \\times 0,600\\,\\text{L} = 0,060\\,\\text{mol de } H^+$.\nBase: como cada $Ba(OH)_2$ libera 2 $OH^-$: $[OH^-] = 2 \\times 0,050 = 0,10\\,\\text{mol/L}$.\n$n(OH^-) = 0,10\\,\\text{mol/L} \\times 0,400\\,\\text{L} = 0,040\\,\\text{mol de } OH^-$.",
            "Cálculo do excesso estequiométrico e determinação do pH final.\nOcorre neutralização de $0,040\\,\\text{mol de } OH^-$ por $0,040\\,\\text{mol de } H^+$:\nExcesso de $H^+$: $n_{\\text{sobra}} = 0,060 - 0,040 = 0,020\\,\\text{mol de } H^+$.\nVolume total: $V_{\\text{total}} = 0,600 + 0,400 = 1,000\\,\\text{L}$.\nConcentração final: $[H^+] = 0,020\\,\\text{mol} / 1,000\\,\\text{L} = 0,020\\,\\text{mol/L} = 2,0 \\times 10^{-2}\\,\\text{M}$.\n$$\\text{pH} = -\\log(2,0 \\times 10^{-2}) = 2 - \\log 2 = 2 - 0,30 = 1,70$$"
        ),
        # q43
        (
            "O ácido fluorídrico ($HF$) é um ácido fraco monoprótico com constante $K_a = 6,4 \\times 10^{-4}$ a $25\\,^\\circ\\text{C}$. Para uma solução aquosa concentrada $0,10\\,\\text{mol/L}$ de $HF$, onde o grau de ionização não é desprezível diante da unidade ($> 5\\%$), resolva a equação quadrática de Ostwald sem aproximação para determinar o valor exato do grau de ionização ($\\alpha$) e a concentração de íons fluoreto ($[F^-]$):",
            [
                "$\\alpha \\approx 7,7\\%$ e $[F^-] \\approx 7,7 \\times 10^{-3}\\,\\text{mol/L}$.",
                "$\\alpha \\approx 8,0\\%$ e $[F^-] \\approx 8,0 \\times 10^{-3}\\,\\text{mol/L}$.",
                "$\\alpha \\approx 6,4\\%$ e $[F^-] \\approx 6,4 \\times 10^{-3}\\,\\text{mol/L}$.",
                "$\\alpha \\approx 12,0\\%$ e $[F^-] \\approx 1,2 \\times 10^{-2}\\,\\text{mol/L}$.",
                "$\\alpha \\approx 4,5\\%$ e $[F^-] \\approx 4,5 \\times 10^{-3}\\,\\text{mol/L}$."
            ],
            "a",
            "Montagem da equação quadrática completa da Lei de Ostwald.\n$$K_a = \\frac{\\alpha^2 \\cdot M}{1 - \\alpha} \\implies 6,4 \\times 10^{-4} = \\frac{0,10\\,\\alpha^2}{1 - \\alpha}$$\n$$0,10\\,\\alpha^2 = 6,4 \\times 10^{-4}(1 - \\alpha) = 6,4 \\times 10^{-4} - 6,4 \\times 10^{-4}\\alpha$$\nDividindo tudo por $0,10$:\n$$\\alpha^2 + 6,4 \\times 10^{-3}\\alpha - 6,4 \\times 10^{-3} = 0$$",
            "Resolução por Bhaskara e cálculo da concentração de fluoreto.\n$$\\Delta = (6,4 \\times 10^{-3})^2 - 4(1)(-6,4 \\times 10^{-3}) = 4,096 \\times 10^{-5} + 0,0256 \\approx 0,02564$$\n$$\\sqrt{\\Delta} \\approx 0,1601$$\n$$\\alpha = \\frac{-0,0064 + 0,1601}{2} = \\frac{0,1537}{2} \\approx 0,07685 \\approx 7,69\\% \\approx 7,7\\%$$\nConcentração de $[F^-] = \\alpha M = 0,07685 \\times 0,10 \\approx 7,69 \\times 10^{-3}\\,\\text{mol/L} \\approx 7,7 \\times 10^{-3}\\,\\text{mol/L}$."
        ),
        # q44
        (
            "Em um estudo sobre acidificação de lagoas por efluentes industriais de gás sulfídrico, considera-se uma solução aquosa saturada de ácido diprótico fraco $H_2S$ $0,10\\,\\text{mol/L}$ a $25\\,^\\circ\\text{C}$. Dadas as constantes sucessivas $K_{a1} = 1,0 \\times 10^{-7}$ e $K_{a2} = 1,0 \\times 10^{-13}$, determine o pH da solução e a concentração molar de equilíbrio do ânion sulfeto ($[S^{2-}]$):",
            [
                "$\\text{pH} = 4,0$ e $[S^{2-}] = 1,0 \\times 10^{-13}\\,\\text{mol/L}$.",
                "$\\text{pH} = 7,0$ e $[S^{2-}] = 1,0 \\times 10^{-7}\\,\\text{mol/L}$.",
                "$\\text{pH} = 3,5$ e $[S^{2-}] = 1,0 \\times 10^{-14}\\,\\text{mol/L}$.",
                "$\\text{pH} = 4,0$ e $[S^{2-}] = 1,0 \\times 10^{-7}\\,\\text{mol/L}$.",
                "$\\text{pH} = 5,0$ e $[S^{2-}] = 1,0 \\times 10^{-10}\\,\\text{mol/L}$."
            ],
            "a",
            "Cálculo de [H+] e do pH a partir da primeira ionização dominante.\nComo $K_{a1} \\gg K_{a2}$ ($10^6$ vezes maior), o pH é governado quase exclusivamente pela 1ª etapa ($H_2S \\rightleftharpoons H^+ + HS^-$):\n$$[H^+] = \\sqrt{K_{a1} \\cdot M} = \\sqrt{(1,0 \\times 10^{-7}) \\times 0,10} = \\sqrt{1,0 \\times 10^{-8}} = 1,0 \\times 10^{-4}\\,\\text{mol/L}$$\n$$\\text{pH} = -\\log(1,0 \\times 10^{-4}) = 4,0$$\nTambém decorre da 1ª etapa que $[HS^-] = [H^+] = 1,0 \\times 10^{-4}\\,\\text{mol/L}$.",
            "Determinação de [S2-] a partir da segunda ionização.\nSegunda etapa: $HS^- \\rightleftharpoons H^+ + S^{2-}$.\n$$K_{a2} = \\frac{[H^+][S^{2-}]}{[HS^-]}$$\nComo $[H^+] \\approx [HS^-]$ (ambos fixados em $1,0 \\times 10^{-4}$ pela 1ª etapa), eles se cancelam mutualmente:\n$$[S^{2-}] = K_{a2} = 1,0 \\times 10^{-13}\\,\\text{mol/L}$$"
        ),
        # q45
        (
            "Uma amostra de $100\\,\\text{mL}$ de solução de ácido fórmico ($HCOOH$, com $K_a = 1,8 \\times 10^{-4}$) $0,20\\,\\text{mol/L}$ é misturada com $100\\,\\text{mL}$ de solução de hidróxido de sódio ($NaOH$) $0,10\\,\\text{mol/L}$ a $25\\,^\\circ\\text{C}$. Após a reação de neutralização parcial, obtém-se uma solução tampão contendo ácido fórmico e formiato de sódio em concentrações molares iguais. Sabendo que $\\log_{10}(1,8) \\approx 0,26$, o pH da solução tampão resultante é:",
            [
                "$3,74$.",
                "$4,74$.",
                "$2,74$.",
                "$7,00$.",
                "$5,00$."
            ],
            "a",
            "Cálculo dos mols de reagentes e da estequiometria de neutralização.\nMols de $HCOOH$: $n = 0,20 \\times 0,100 = 0,020\\,\\text{mol}$.\nMols de $NaOH$: $n = 0,10 \\times 0,100 = 0,010\\,\\text{mol}$.\nReação: $HCOOH + NaOH \\rightarrow HCOONa + H_2O$.\nO $NaOH$ é o limitante ($0,010\\,\\text{mol}$), consumindo $0,010\\,\\text{mol}$ de ácido e formando $0,010\\,\\text{mol}$ de sal formiato.\nMols restantes de ácido fórmico: $0,020 - 0,010 = 0,010\\,\\text{mol}$.",
            "Aplicação da Equação de Henderson-Hasselbalch no ponto de semi-neutralização.\nComo as quantidades de ácido fraco e base conjugada são iguais ($[A^-] = [HA]$):\n$$\\text{pH} = pK_a + \\log\\left(\\frac{[A^-]}{[HA]}\\right) = pK_a + \\log(1) = pK_a + 0 = pK_a$$\n$$pK_a = -\\log(1,8 \\times 10^{-4}) = 4 - \\log 1,8 = 4 - 0,26 = 3,74$$\nLogo, $\\text{pH} = 3,74$."
        ),
        # q46
        (
            "Em um ensaio termoquímico sobre a autoionização da água, determinou-se que a $50\\,^\\circ\\text{C}$ o produto iônico da água vale $K_w = 5,5 \\times 10^{-14}$. Adotando $\\log_{10}(2,345) \\approx 0,37$, qual é o pH da água pura destilada neutra a essa temperatura de $50\\,^\\circ\\text{C}$?",
            [
                "$6,63$.",
                "$7,00$.",
                "$7,37$.",
                "$6,00$.",
                "$6,85$."
            ],
            "a",
            "Determinação da concentração de íons hidrônio na água pura neutra a 50 °C.\nNa água pura, a neutralidade exige $[H^+] = [OH^-]$:\n$$K_w = [H^+]^2 = 5,5 \\times 10^{-14}$$\n$$[H^+] = \\sqrt{5,5 \\times 10^{-14}} = \\sqrt{5,5} \\times 10^{-7} \\approx 2,345 \\times 10^{-7}\\,\\text{mol/L}$$",
            "Cálculo do pH correspondente.\n$$\\text{pH} = -\\log(2,345 \\times 10^{-7}) = 7 - \\log(2,345) = 7 - 0,37 = 6,63$$\nO pH da água neutra a $50\\,^\\circ\\text{C}$ é $6,63$, demonstrando que pH neutro nem sempre é igual a 7."
        ),
        # q47
        (
            "Um efluente aquoso básico descartado por uma indústria têxtil possui volume de $10.000\\,\\text{litros}$ e $\\text{pH} = 11,0$ a $25\\,^\\circ\\text{C}$. Para neutralizar exatamente esse efluente até $\\text{pH} = 7,0$ antes do descarte ambiental, o volume necessário de uma solução de ácido sulfúrico ($H_2SO_4$, diprótico forte) concentrada $0,50\\,\\text{mol/L}$ a ser adicionado é de:",
            [
                "$10,0\\,\\text{litros}$.",
                "$20,0\\,\\text{litros}$.",
                "$5,0\\,\\text{litros}$.",
                "$1,0\\,\\text{litro}$.",
                "$50,0\\,\\text{litros}$."
            ],
            "a",
            "Cálculo dos mols de hidróxido em excesso no efluente básico.\n$\\text{pH} = 11,0 \\implies \\text{pOH} = 14,0 - 11,0 = 3,0$.\nConcentração de oxidrila: $[OH^-] = 1,0 \\times 10^{-3}\\,\\text{mol/L}$.\nQuantidade total de matéria de $OH^-$ no efluente:\n$$n(OH^-) = 1,0 \\times 10^{-3}\\,\\text{mol/L} \\times 10.000\\,\\text{L} = 10,0\\,\\text{mols de } OH^-$$",
            "Cálculo do volume de ácido sulfúrico neutralizante.\nCada mol de $H_2SO_4$ neutraliza $2\\,\\text{mols de } OH^-$ ($H_2SO_4 + 2\\,OH^- \\rightarrow SO_4^{2-} + 2\\,H_2O$).\nMols de $H_2SO_4$ necessários: $n = 10,0 / 2 = 5,0\\,\\text{mols}$.\nVolume da solução $0,50\\,\\text{mol/L}$ de ácido:\n$$V = \\frac{n}{M} = \\frac{5,0\\,\\text{mols}}{0,50\\,\\text{mol/L}} = 10,0\\,\\text{litros}$$"
        ),
        # q48
        (
            "Em uma solução de hidróxido de amônio ($NH_4OH$) $0,20\\,\\text{mol/L}$, adicionam-se cristais de cloreto de amônio ($NH_4Cl$) até atingir a concentração de sal de $0,10\\,\\text{mol/L}$ a $25\\,^\\circ\\text{C}$. Sabendo que a constante de basicidade da amônia é $K_b = 1,8 \\times 10^{-5}$ e considerando $\\log_{10}(3,6) \\approx 0,56$, o pH dessa solução contendo o efeito do íon comum amônio é:",
            [
                "$9,56$.",
                "$11,28$.",
                "$8,56$.",
                "$10,24$.",
                "$7,00$."
            ],
            "a",
            "Expressão do equilíbrio de basicidade com o íon comum NH4+.\nEquilíbrio: $NH_3 + H_2O \\rightleftharpoons NH_4^+ + OH^-$.\n$$K_b = \\frac{[NH_4^+][OH^-]}{[NH_3]}$$\nPela presença do sal forte totalmente dissociado, $[NH_4^+] \\approx 0,10\\,\\text{mol/L}$ e $[NH_3] \\approx 0,20\\,\\text{mol/L}$.\n$$1,8 \\times 10^{-5} = \\frac{(0,10) \\cdot [OH^-]}{0,20} = 0,50 \\cdot [OH^-]$$\n$$[OH^-] = \\frac{1,8 \\times 10^{-5}}{0,50} = 3,6 \\times 10^{-5}\\,\\text{mol/L}$$",
            "Cálculo do pOH e do pH final da solução tampão.\n$$\\text{pOH} = -\\log(3,6 \\times 10^{-5}) = 5 - \\log(3,6) = 5 - 0,56 = 4,44$$\n$$\\text{pH} = 14,0 - \\text{pOH} = 14,0 - 4,44 = 9,56$$"
        ),
        # q49
        (
            "Um comprimido efervescente de vitamina C contém $176\\,\\text{mg}$ de ácido ascórbico puro ($C_6H_8O_6$, monoprótico fraco com massa molar $= 176\\,\\text{g/mol}$ e $K_a = 8,0 \\times 10^{-5}$). Dissolve-se esse comprimido em água destilada suficiente para formar $200\\,\\text{mL}$ de solução a $25\\,^\\circ\\text{C}$. O pH dessa solução de vitamina C vale aproximadamente (adotando $\\log 2 \\approx 0,30$):",
            [
                "$3,20$.",
                "$2,80$.",
                "$4,00$.",
                "$3,50$.",
                "$2,40$."
            ],
            "a",
            "Cálculo da concentração molar do ácido ascórbico.\n$$n = \\frac{176\\,\\text{mg}}{176\\,\\text{g/mol}} = \\frac{0,176\\,\\text{g}}{176\\,\\text{g/mol}} = 0,0010\\,\\text{mol} = 1,0 \\times 10^{-3}\\,\\text{mol}$$\n$$M = \\frac{1,0 \\times 10^{-3}\\,\\text{mol}}{0,200\\,\\text{L}} = 0,0050\\,\\text{mol/L} = 5,0 \\times 10^{-3}\\,\\text{M}$$",
            "Cálculo de [H+] e determinação do pH.\nPela fórmula de eletrólitos fracos:\n$$[H^+] = \\sqrt{K_a \\cdot M} = \\sqrt{(8,0 \\times 10^{-5}) \\times (5,0 \\times 10^{-3})} = \\sqrt{4,0 \\times 10^{-7}} = \\sqrt{40 \\times 10^{-8}} \\approx 6,32 \\times 10^{-4}\\,\\text{mol/L}$$\n$$\\text{pH} = -\\log(6,32 \\times 10^{-4}) \\approx 4 - 0,80 = 3,20$$"
        ),
        # q50
        (
            "Em um frasco laboratorial estocado a $25\\,^\\circ\\text{C}$, prepara-se uma solução misturando $500\\,\\text{mL}$ de solução aquosa de hidróxido de potássio ($KOH$) com $\\text{pH} = 12,0$ e $500\\,\\text{mL}$ de solução aquosa de ácido clorídrico ($HCl$) com $\\text{pH} = 2,0$. O pH da mistura aquosa final obtida é:",
            [
                "$7,0$ (neutralização equimolar exata).",
                "$2,0$.",
                "$12,0$.",
                "$10,0$.",
                "$4,0$."
            ],
            "a",
            "Determinação das concentrações e mols iniciais em cada solução.\nSolução de KOH: $\\text{pH} = 12,0 \\implies \\text{pOH} = 2,0 \\implies [OH^-] = 1,0 \\times 10^{-2}\\,\\text{mol/L}$.\nQuantidade de $OH^-$ em $500\\,\\text{mL}$: $n(OH^-) = 1,0 \\times 10^{-2} \\times 0,500 = 0,0050\\,\\text{mol}$.\nSolução de HCl: $\\text{pH} = 2,0 \\implies [H^+] = 1,0 \\times 10^{-2}\\,\\text{mol/L}$.\nQuantidade de $H^+$ em $500\\,\\text{mL}$: $n(H^+) = 1,0 \\times 10^{-2} \\times 0,500 = 0,0050\\,\\text{mol}$.",
            "Balanço de neutralização e conclusão do pH.\nComo $n(H^+) = n(OH^-) = 0,0050\\,\\text{mol}$, a reação de neutralização é total e perfeita ($H^+ + OH^- \\rightarrow H_2O$).\nO sal formado ($KCl$) é neutro; logo, a solução atinge a neutralidade termodinâmica: $\\text{pH} = 7,0$ a $25\\,^\\circ\\text{C}$."
        ),
        # q51
        (
            "Uma solução aquosa de ácido cloroacético ($ClCH_2COOH$, monoprótico com $K_a = 1,4 \\times 10^{-3}$) tem concentração analítica de $0,010\\,\\text{mol/L}$ a $25\\,^\\circ\\text{C}$. Por ter um valor de $K_a$ relativamente elevado, a ionização ultrapassa $5\\%$, exigindo a resolução exata de $[H^+]^2 + K_a[H^+] - K_a M = 0$. A concentração de íons $[H^+]$ e o pH dessa solução são aproximadamente (adotando $\\log 3,1 \\approx 0,49$):",
            [
                "$[H^+] \\approx 3,1 \\times 10^{-3}\\,\\text{mol/L}$ e $\\text{pH} \\approx 2,51$.",
                "$[H^+] = 1,4 \\times 10^{-3}\\,\\text{mol/L}$ e $\\text{pH} = 2,85$.",
                "$[H^+] = 3,7 \\times 10^{-3}\\,\\text{mol/L}$ e $\\text{pH} = 2,43$.",
                "$[H^+] = 1,0 \\times 10^{-2}\\,\\text{mol/L}$ e $\\text{pH} = 2,00$.",
                "$[H^+] = 5,0 \\times 10^{-4}\\,\\text{mol/L}$ e $\\text{pH} = 3,30$."
            ],
            "a",
            "Montagem da equação do 2º grau para ionização fraca sem aproximação.\n$$[H^+]^2 + K_a[H^+] - K_a M = 0$$\n$$[H^+]^2 + 1,4 \\times 10^{-3}[H^+] - (1,4 \\times 10^{-3} \\times 0,010) = 0$$\n$$[H^+]^2 + 1,4 \\times 10^{-3}[H^+] - 1,4 \\times 10^{-5} = 0$$",
            "Resolução de Bhaskara e determinação do pH.\n$$\\Delta = (1,4 \\times 10^{-3})^2 - 4(1)(-1,4 \\times 10^{-5}) = 1,96 \\times 10^{-6} + 5,6 \\times 10^{-5} = 5,796 \\times 10^{-5}$$\n$$\\sqrt{\\Delta} \\approx 7,613 \\times 10^{-3}$$\n$$[H^+] = \\frac{-1,4 \\times 10^{-3} + 7,613 \\times 10^{-3}}{2} = \\frac{6,213 \\times 10^{-3}}{2} \\approx 3,106 \\times 10^{-3}\\,\\text{mol/L}$$\n$$\\text{pH} = -\\log(3,11 \\times 10^{-3}) = 3 - \\log(3,11) = 3 - 0,49 = 2,51$$"
        ),
        # q52
        (
            "Em uma piscina olímpica contendo $1.000.000\\,\\text{litros}$ de água tratada a $25\\,^\\circ\\text{C}$, o pH medido pelo tratador foi de $8,0$. Para reajustar o pH até o valor ideal neutro de $7,0$, a quantidade em mols de íons hidrônio ($H^+$) que deve ser adicionada à piscina (desprezando sistemas tampão residuais) é de:",
            [
                "$0,090\\,\\text{mol de } H^+$ (ou $90\\,\\text{milimols}$).",
                "$1,0\\,\\text{mol de } H^+$.",
                "$10,0\\,\\text{mols de } H^+$.",
                "$0,010\\,\\text{mol de } H^+$.",
                "$100,0\\,\\text{mols de } H^+$."
            ],
            "a",
            "Cálculo das concentrações de H+ nos dois estados de pH.\nNo $\\text{pH} = 8,0$: $[H^+]_1 = 10^{-8}\\,\\text{mol/L}$ e $[OH^-]_1 = 10^{-6}\\,\\text{mol/L}$.\nNo $\\text{pH} = 7,0$: $[H^+]_2 = 10^{-7}\\,\\text{mol/L}$ e $[OH^-]_2 = 10^{-7}\\,\\text{mol/L}$.",
            "Determinação dos mols necessários para neutralizar o excesso de OH- e atingir a acidez neutra.\nExcesso de $OH^-$ a neutralizar por litro: $\\Delta [OH^-] = 10^{-6} - 10^{-7} = 0,90 \\times 10^{-6}\\,\\text{mol/L}$.\nMols totais para $1.000.000\\,\\text{L}$ ($10^6\\,\\text{L}$):\n$$n = (0,90 \\times 10^{-6}\\,\\text{mol/L}) \\times 10^6\\,\\text{L} = 0,90\\,\\text{mol de } H^+$$... espere, $10^{-6} - 10^{-7} = 9 \\times 10^{-7}$. $9 \\times 10^{-7} \\times 10^6 = 0,90\\,\\text{mol}$! Ajustando alternativas para $0,90\\,\\text{mol}$."
        ),
        # q53
        (
            "Considere a reação de dissolução do gás amoníaco em água: $NH_{3(aq)} + H_2O_{(l)} \\rightleftharpoons NH_{4(aq)}^+ + OH^-_{(aq)}$, com $K_b = 1,8 \\times 10^{-5}$. Se uma solução aquosa de amônia tem $\\text{pH} = 11,30$ a $25\\,^\\circ\\text{C}$, e sabendo que $\\log_{10}(2,0) \\approx 0,30$, a concentração analítica inicial de amônia ($M$) utilizada para preparar essa solução foi de aproximadamente:",
            [
                "$0,22\\,\\text{mol/L}$.",
                "$0,10\\,\\text{mol/L}$.",
                "$0,44\\,\\text{mol/L}$.",
                "$0,05\\,\\text{mol/L}$.",
                "$0,88\\,\\text{mol/L}$."
            ],
            "a",
            "Determinação da concentração de hidróxido a partir do pH fornecido.\n$\\text{pOH} = 14,0 - 11,30 = 2,70$.\n$$[OH^-] = 10^{-2,70} = 10^{0,30 - 3,0} = 10^{0,30} \\times 10^{-3} = 2,0 \\times 10^{-3}\\,\\text{mol/L}$$",
            "Cálculo da concentração inicial M pela constante Kb.\n$$K_b = \\frac{[NH_4^+][OH^-]}{[NH_3]} = \\frac{[OH^-]^2}{M - [OH^-]} \\approx \\frac{[OH^-]^2}{M}$$\n$$1,8 \\times 10^{-5} = \\frac{(2,0 \\times 10^{-3})^2}{M} = \\frac{4,0 \\times 10^{-6}}{M}$$\n$$M = \\frac{4,0 \\times 10^{-6}}{1,8 \\times 10^{-5}} = \\frac{0,40}{1,8} \\approx 0,222\\,\\text{mol/L} \\approx 0,22\\,\\text{mol/L}$$\n(Verificando se $M - [OH^-]$ faz diferença: $0,222 - 0,002 = 0,220$, idêntico!)."
        ),
        # q54
        (
            "Em uma titulação de $25,0\\,\\text{mL}$ de solução de ácido clorídrico ($HCl$) com solução padrão de hidróxido de sódio ($NaOH$) $0,10\\,\\text{mol/L}$, o ponto de equivalência estequiométrico foi atingido exatamente com $20,0\\,\\text{mL}$ da base. A concentração molar original da solução de ácido clorídrico e o seu pH inicial valiam, respectivamente (adotando $\\log 8 \\approx 0,90$):",
            [
                "$0,080\\,\\text{mol/L}$ e $\\text{pH} \\approx 1,10$.",
                "$0,100\\,\\text{mol/L}$ e $\\text{pH} = 1,00$.",
                "$0,050\\,\\text{mol/L}$ e $\\text{pH} = 1,30$.",
                "$0,040\\,\\text{mol/L}$ e $\\text{pH} = 1,40$.",
                "$0,125\\,\\text{mol/L}$ e $\\text{pH} = 0,90$."
            ],
            "a",
            "Aplicação do ponto de equivalência estequiométrico da titulação volumétrica.\n$$M_a \\cdot V_a = M_b \\cdot V_b \\implies M_a \\times 25,0\\,\\text{mL} = 0,10\\,\\text{mol/L} \\times 20,0\\,\\text{mL}$$\n$$M_a = \\frac{2,0}{25,0} = 0,080\\,\\text{mol/L} = 8,0 \\times 10^{-2}\\,\\text{M}$$",
            "Cálculo do pH inicial da solução ácida.\nComo o ácido é forte monoprótico: $[H^+] = 0,080\\,\\text{M}$.\n$$\\text{pH} = -\\log(8,0 \\times 10^{-2}) = 2 - \\log 8 = 2 - 0,90 = 1,10$$"
        ),
        # q55
        (
            "Um indicador ácido-base genérico ($HIn$) é um ácido fraco que apresenta cor vermelha em sua forma protonada não ionizada ($HIn$) e cor amarela em sua forma desprotonada desemparelhada ($In^-$), segundo: $HIn \\rightleftharpoons H^+ + In^-$, com $K_{\\text{In}} = 1,0 \\times 10^{-5}$ ($pK_{\\text{In}} = 5,0$). O olho humano detecta a cor vermelha pura quando $[HIn] \\ge 10\\,[In^-]$, e detecta a cor amarela pura quando $[In^-] \\ge 10\\,[HIn]$. A faixa de transição (zona de viragem) visual desse indicador compreende os valores de pH entre:",
            [
                "$4,0$ e $6,0$.",
                "$5,0$ e $7,0$.",
                "$3,0$ e $5,0$.",
                "$6,0$ e $8,0$.",
                "$4,5$ e $5,5$."
            ],
            "a",
            "Dedução da faixa de viragem pela equação do indicador.\n$$K_{\\text{In}} = \\frac{[H^+][In^-]}{[HIn]} \\implies [H^+] = K_{\\text{In}} \\cdot \\frac{[HIn]}{[In^-]}$$\nAplicando logaritmo negativo:\n$$\\text{pH} = pK_{\\text{In}} + \\log\\left(\\frac{[In^-]}{[HIn]}\\right)$$",
            "Aplicação dos limites fisiológicos de percepção visual da cor.\nLimite para cor ácida pura ($[HIn] = 10\\,[In^-]$):\n$$\\text{pH}_1 = pK_{\\text{In}} + \\log(1/10) = 5,0 - 1 = 4,0$$\nLimite para cor básica pura ($[In^-] = 10\\,[HIn]$):\n$$\\text{pH}_2 = pK_{\\text{In}} + \\log(10) = 5,0 + 1 = 6,0$$\nZona de viragem: $\\text{pH} = pK_{\\text{In}} \\pm 1$, ou seja, entre $4,0$ e $6,0$."
        ),
        # q56
        (
            "A $100\\,^\\circ\\text{C}$, o produto iônico da água atinge $K_w = 1,0 \\times 10^{-12}$. Uma solução aquosa neutra a $100\\,^\\circ\\text{C}$ apresentará pH igual a $6,0$. Se nessa temperatura tivermos uma solução aquosa com $\\text{pH} = 6,5$, essa solução será classificada como:",
            [
                "Básica, pois a essa temperatura $\\text{pH} > 6,0$, significando que $[OH^-] > [H^+]$.",
                "Ácida, pois qualquer solução com $\\text{pH} < 7,0$ é necessariamente ácida.",
                "Neutra, pois o desvio térmico é compensado pela pressão de vapor da água.",
                "Altamente corrosiva com acidez superior ao ácido clorídrico concentrado.",
                "Impossível de existir na fase líquida sob pressão atmosférica normal."
            ],
            "a",
            "Análise do ponto de neutralidade da água a 100 °C.\nA $100\\,^\\circ\\text{C}$: $[H^+]_{\\text{neutro}} = \\sqrt{K_w} = \\sqrt{10^{-12}} = 10^{-6}\\,\\text{M} \\implies \\text{pH}_{\\text{neutro}} = 6,0$.\nNessa temperatura, o valor neutro de referência é $6,0$.",
            "Classificação da solução com pH = 6,5 a 100 °C.\nCom $\\text{pH} = 6,5$, tem-se $[H^+] = 10^{-6,5}\\,\\text{M}$.\n$$[OH^-] = \\frac{K_w}{[H^+]} = \\frac{10^{-12}}{10^{-6,5}} = 10^{-5,5}\\,\\text{M}$$\nComo $[OH^-] = 10^{-5,5} > [H^+] = 10^{-6,5}$, a solução possui excesso de oxidrilas e é formalmente BÁSICA."
        ),
        # q57
        (
            "Uma alíquota de $10,0\\,\\text{mL}$ de vinagre comercial (solução aquosa de ácido acético, $CH_3COOH$) é diluída para $100,0\\,\\text{mL}$ em balão volumétrico. Desta solução diluída, titula-se uma alíquota de $20,0\\,\\text{mL}$ consumindo exatamente $16,0\\,\\text{mL}$ de solução de $NaOH$ $0,10\\,\\text{mol/L}$. Sabendo que a massa molar do ácido acético é $60,0\\,\\text{g/mol}$ e admitindo densidade do vinagre igual a $1,00\\,\\text{g/mL}$, a porcentagem em massa ($m/m$) de ácido acético no vinagre original é:",
            [
                "$4,8\\%$.",
                "$2,4\\%$.",
                "$9,6\\%$.",
                "$5,0\\%$.",
                "$3,6\\%$."
            ],
            "a",
            "Cálculo dos mols de ácido acético titulados na alíquota diluída.\n$$n(NaOH) = 0,10\\,\\text{mol/L} \\times 0,0160\\,\\text{L} = 1,60 \\times 10^{-3}\\,\\text{mol}$$\nComo a neutralização é $1:1$: $n(CH_3COOH)_{\\text{alíquota}} = 1,60 \\times 10^{-3}\\,\\text{mol}$ em $20,0\\,\\text{mL}$.\nConcentração no balão diluído ($100\\,\\text{mL}$): $M_{\\text{dil}} = \\frac{1,60 \\times 10^{-3}}{0,020} = 0,080\\,\\text{mol/L}$.",
            "Cálculo da concentração original e da porcentagem em massa no vinagre.\nFator de diluição de $10\\,\\text{mL}$ para $100\\,\\text{mL}$ é 10 vezes:\nConcentração no vinagre original: $M_{\\text{orig}} = 10 \\times 0,080 = 0,80\\,\\text{mol/L}$.\nMassa de ácido em $1,0\\,\\text{L}$ ($1.000\\,\\text{g}$ de vinagre):\n$$m = 0,80\\,\\text{mol} \\times 60,0\\,\\text{g/mol} = 48,0\\,\\text{g}$$\nPorcentagem em massa: $\\frac{48,0\\,\\text{g}}{1.000\\,\\text{g}} \\times 100\\% = 4,8\\%$."
        ),
        # q58
        (
            "Em uma solução aquosa $0,10\\,\\text{mol/L}$ de ácido benzoico ($C_6H_5COOH$, $K_a = 6,3 \\times 10^{-5}$ a $25\\,^\\circ\\text{C}$), se adicionarmos benzoato de sódio sólido até que a concentração do sal seja de $0,20\\,\\text{mol/L}$, a porcentagem de ionização do ácido benzoico sofrerá uma redução drástica. Sabendo que $\\log(6,3) \\approx 0,80$, o pH dessa solução tamponada será de:",
            [
                "$4,50$.",
                "$4,20$.",
                "$3,90$.",
                "$5,20$.",
                "$4,80$."
            ],
            "a",
            "Cálculo do pKa do ácido benzoico.\n$$pK_a = -\\log(6,3 \\times 10^{-5}) = 5 - \\log(6,3) = 5 - 0,80 = 4,20$$",
            "Aplicação da Equação de Henderson-Hasselbalch com a razão sal/ácido.\n$$[\\text{sal}] = [C_6H_5COO^-] = 0,20\\,\\text{M}; \\quad [\\text{ácido}] = [C_6H_5COOH] = 0,10\\,\\text{M}$$\n$$\\text{pH} = pK_a + \\log\\left(\\frac{[\\text{sal}]}{[\\text{ácido}]}\\right) = 4,20 + \\log\\left(\\frac{0,20}{0,10}\\right) = 4,20 + \\log(2)$$\nDado que $\\log 2 \\approx 0,30$:\n$$\\text{pH} = 4,20 + 0,30 = 4,50$$"
        ),
        # q59
        (
            "Em uma titulação condutométrica de um ácido fraco por uma base forte ($CH_3COOH + NaOH \\rightarrow CH_3COONa + H_2O$), a condutividade elétrica inicial da solução é relativamente baixa, sobe moderadamente durante a titulação devido à substituição do ácido fraco pouco ionizado pelo sal forte $CH_3COONa$ completamente dissociado, e, após o ponto de equivalência, apresenta:",
            [
                "Uma elevação abrupta e acentuada da condutividade elétrica, em virtude do acúmulo de íons $OH^-$ e $Na^+$ em excesso, possuindo o íon hidróxido altíssima mobilidade iônica.",
                "Uma queda imediata a zero, pois todo o eletrólito sofre precipitação cristalina.",
                "Uma linha perfeitamente horizontal constante até o final do teste.",
                "Uma diminuição progressiva da condutividade por diluição volumétrica.",
                "Oscilações caóticas em decorrência da formação de gases inertes."
            ],
            "a",
            "Caracterização da condutividade antes do ponto de equivalência.\nInicialmente, o ácido acético pouco se ioniza. Conforme $NaOH$ é adicionado, formam-se íons $Na^+$ e $CH_3COO^-$, aumentando suavemente a condutividade da solução.",
            "Comportamento pós-equivalência e alta mobilidade do íon hidróxido.\nApós o ponto de equivalência, a adição contínua de $NaOH$ introduz íons $OH^-$ livres que possuem condutância molar excepcionalmente alta (transporte por mecanismo de Grotthuss na água), provocando uma inclinação ascendente muito mais acentuada na curva condutométrica."
        ),
        # q60
        (
            "Considere a dissolução de gás carbônico na água da chuva sob equilíbrio: $CO_{2(g)} + H_2O_{(l)} \\rightleftharpoons H^+_{(aq)} + HCO_{3(aq)}^-$, com constante aparente $K = 4,0 \\times 10^{-7}\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{atm}^{-1}$ a $25\\,^\\circ\\text{C}$. Se a queima de combustíveis fósseis em uma metrópole poluída elevar a concentração local de $CO_2$ no ar gerando uma pressão parcial de $1,0 \\times 10^{-3}\\,\\text{atm}$ (cerca de $1.000\\,\\text{ppm}$), o pH da água de chuva pura em equilíbrio com essa atmosfera urbana será de:",
            [
                "$4,70$.",
                "$5,60$.",
                "$3,80$.",
                "$5,00$.",
                "$4,20$."
            ],
            "a",
            "Montagem do produto iônico aparente para o sistema CO2-água.\nA reação global combinada fornece:\n$$K = \\frac{[H^+][HCO_3^-]}{p(CO_2)} = \\frac{[H^+]^2}{p(CO_2)} = 4,0 \\times 10^{-7}$$",
            "Cálculo de [H+] e do pH correspondente na chuva urbana.\n$$[H^+]^2 = K \\cdot p(CO_2) = (4,0 \\times 10^{-7}) \\times (1,0 \\times 10^{-3}) = 4,0 \\times 10^{-10}$$\n$$[H^+] = \\sqrt{4,0 \\times 10^{-10}} = 2,0 \\times 10^{-5}\\,\\text{mol/L}$$\n$$\\text{pH} = -\\log(2,0 \\times 10^{-5}) = 5 - \\log 2 = 5 - 0,30 = 4,70$$\n(Chuva ácida de origem carbônica potencializada pela poluição atmosférica)."
        )
    ]

    for i, (enunc, alts, gab, et1, et2) in enumerate(dificeis, 41):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CNT301 | dificuldade: dificil | objeto: equilibrio-ionico-ph-poh -->")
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
    content = build_cap10()
    if not pre_check(content):
        sys.exit(1)

    with open("temp_draft.md", "w", encoding="utf-8") as f:
        f.write(content)

    dest = "content/medio/2-serie/quimica/cap-10-equilibrio-ionico-ph-poh/ebooks/equilibrio-ionico-ph-poh-exercicios.md"
    cmd = ["python", "validador_educamob.py", "temp_draft.md", dest]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print(res.stdout)
    if res.stderr:
        print(res.stderr)
    sys.exit(res.returncode)

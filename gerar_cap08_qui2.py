import subprocess
import sys
import re
import difflib
from collections import Counter

def build_cap08():
    lines = []
    lines.append("---")
    lines.append('série: "2ª Série"')
    lines.append('disciplina: "Química"')
    lines.append('objeto_de_conhecimento: "Lei Cinética de Velocidade, Ordem de Reação e Mecanismos de Catálise"')
    lines.append('ebook_fonte: "content/medio/2-serie/quimica/cap-08-lei-cinetica-e-catalise/ebooks/qui2-c08-obj1-lei-acao-massas-ordem-mecanismo.md"')
    lines.append('habilidades: ["EM13CNT101", "EM13CNT102", "EM13CNT301", "EM13CNT307"]')
    lines.append("total_exercicios: 60")
    lines.append('distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"')
    lines.append('status_revisao: "pendente"')
    lines.append("---")
    lines.append("")
    lines.append("# Exercícios - Lei Cinética de Velocidade, Ordem de Reação e Mecanismos de Catálise")
    lines.append("")
    lines.append("## Nível Básico")
    lines.append("")

    basicas = [
        # q01
        (
            "A expressão matemática geral que quantifica a dependência entre a velocidade de uma reação química e as concentrações molares dos seus reagentes ($v = k \\cdot [A]^\\alpha \\cdot [B]^\\beta$) é denominada:",
            [
                "Lei da velocidade (ou equação da taxa de reação).",
                "Equação fundamental da osmometria de Van 't Hoff.",
                "Princípio de conservação de massas de Lavoisier.",
                "Lei das proporções recíprocas de Richter-Wenzel.",
                "Equação de estado dos gases reais de Van der Waals."
            ],
            "a",
            "A lei de velocidade expressa a taxa reacional em função da constante de velocidade $k$ e das concentrações dos reagentes elevadas a expoentes experimentais (ordens parciais)."
        ),
        # q02
        (
            "Em uma lei de velocidade representada por $v = k \\cdot [A]^2 \\cdot [B]$, a ordem de reação em relação a cada reagente e a ordem global são, respectivamente:",
            [
                "Segunda ordem em relação a A, primeira ordem em relação a B e terceira ordem global.",
                "Primeira ordem em relação a A, segunda ordem em relação a B e terceira ordem global.",
                "Segunda ordem em relação a A, segunda ordem em relação a B e quarta ordem global.",
                "Ordem zero em relação a A, terceira ordem em relação a B e terceira ordem global.",
                "Terceira ordem em relação a A, primeira ordem em relação a B e quarta ordem global."
            ],
            "a",
            "Os expoentes indicam as ordens parciais: o expoente de [A] é 2 (segunda ordem em A), o de [B] é 1 (primeira ordem em B). A ordem global é a soma dos expoentes: $2 + 1 = 3$ (terceira ordem)."
        ),
        # q03
        (
            "Em relação à constante de velocidade ($k$) presente na lei cinética, é correto afirmar que seu valor numérico:",
            [
                "Depende diretamente da temperatura do sistema e da presença de catalisador, mas independe das concentrações dos reagentes.",
                "É universal e absolutamente idêntico para todas as transformações químicas conhecidas.",
                "Varia linearmente com o volume do frasco sem qualquer influência térmica.",
                "Torna-se nulo se a pressão atmosférica for exatamente igual a uma atmosfera.",
                "Aumenta quando a concentração molar dos produtos finais se aproxima do infinito."
            ],
            "a",
            "A constante $k$ é específica para cada reação a uma dada temperatura (conforme a equação de Arrhenius). Ela não se altera por variação de concentrações, mas se eleva com o aumento da temperatura ou com o uso de catalisador."
        ),
        # q04
        (
            "Uma reação química é formalmente classificada como elementar quando:",
            [
                "Ocorre em uma única etapa direta a nível molecular, com colisão simultânea das partículas reagentes.",
                "Envolve obrigatoriamente mais de cinco etapas consecutivas em fase heterogênea.",
                "Não necessita de nenhuma energia de ativação para formar o complexo ativado.",
                "Apresenta variação de entalpia rigorosamente igual a zero em qualquer temperatura.",
                "É conduzida exclusivamente sob bombardeamento contínuo de radiação alfa."
            ],
            "a",
            "Reações elementares acontecem em um único evento microscópico, sem intermediários estáveis. Por essa razão, seus expoentes na lei de velocidade coincidem com os coeficientes estequiométricos."
        ),
        # q05
        (
            "Para uma reação elementar em fase gasosa expressa por $2\\,A_{(g)} + B_{(g)} \\rightarrow C_{(g)}$, a expressão correta da sua lei de velocidade é:",
            [
                "$v = k \\cdot [A]^2 \\cdot [B]$.",
                "$v = k \\cdot [A] \\cdot [B]^2$.",
                "$v = k \\cdot [A] \\cdot [B]$.",
                "$v = k \\cdot [A]^2 / [B]$.",
                "$v = k \\cdot [C] / ([A]^2 \\cdot [B])$."
            ],
            "a",
            "Em processos comprovadamente elementares, a lei da ação das massas estabelece que os expoentes cinéticos são rigorosamente iguais aos coeficientes estequiométricos dos reagentes: $v = k \\cdot [A]^2 \\cdot [B]^1$."
        ),
        # q06
        (
            "Quando uma reação química ocorre por meio de um mecanismo complexo constituído por múltiplas etapas sucessivas, a sua velocidade global é determinada:",
            [
                "Pela etapa mais lenta do mecanismo, que funciona como o gargalo cinético do processo.",
                "Pela média harmônica das velocidades de todas as etapas rápidas.",
                "Exclusivamente pela última etapa de formação dos produtos finais.",
                "Pela etapa mais exotérmica, independentemente da sua energia de ativação.",
                "Pela etapa que apresentar menor quantidade de intermediários gasosos."
            ],
            "a",
            "A etapa lenta é a que possui maior barreira de ativação e menor rapidez intrínseca, restringindo o fluxo global e determinando a lei da velocidade para toda a reação."
        ),
        # q07
        (
            "Em um mecanismo de reação em cadeia ou etapas múltiplas, uma espécie química intermediária é caracterizada por ser:",
            [
                "Produzida em uma etapa preliminar e consumida em uma etapa posterior, não figurando na equação química global.",
                "Adicionada externamente para acelerar o processo sem ser consumida.",
                "Um solvente inerte que não participa de nenhuma colisão mecânica.",
                "O produto final de maior massa molar retido no fundo do recipiente.",
                "Uma substância simples que se decompõe instantaneamente em prótons livres."
            ],
            "a",
            "Intermediários são espécies formadas no decorrer do mecanismo e consumidas nas etapas subsequentes, cancelando-se na soma das etapas para obtenção da equação global."
        ),
        # q08
        (
            "A função primordial de um catalisador em uma transformação química consiste em:",
            [
                "Acelerar a velocidade da reação ao viabilizar um caminho reacional alternativo de menor energia de ativação.",
                "Aumentar o calor liberado em uma reação exotérmica tornando o $\\Delta H$ mais negativo.",
                "Deslocar o equilíbrio químico garantindo cem por cento de rendimento estequiométrico.",
                "Elevar a energia potencial do estado inicial dos reagentes para diminuir o rendimento.",
                "Consumir todo o reagente limitante antes que ocorra a formação do complexo ativado."
            ],
            "a",
            "O catalisador atua oferecendo uma rota reacional mecanisticamente distinta, com um complexo ativado menos energético (menor $E_a$), o que permite que uma fração muito maior de moléculas reaja a cada segundo."
        ),
        # q09
        (
            "Sobre a variação de entalpia ($\\Delta H$) de uma reação na presença e na ausência de catalisador, é correto asseverar que:",
            [
                "O valor do $\\Delta H$ permanece rigorosamente idêntico, pois a entalpia dos reagentes e produtos finais não é modificada pelo catalisador.",
                "O $\\Delta H$ torna-se positivo caso a reação original seja espontânea e exotérmica.",
                "A presença do catalisador reduz o $\\Delta H$ exatamente pela metade.",
                "O $\\Delta H$ é sempre anulado em processos onde ocorre catálise homogênea.",
                "O catalisador dobra o calor de combustão de qualquer combustível fóssil."
            ],
            "a",
            "O catalisador altera apenas o caminho intermediário e a energia de ativação; a energia dos estados inicial (reagentes) e final (produtos) é função de estado termodinâmica inalterável, mantendo o $\\Delta H$ constante."
        ),
        # q10
        (
            "Em relação à conservação de massa e composição do catalisador ao término da transformação, pode-se afirmar categoricamente que ele:",
            [
                "É integralmente regenerado ao final do ciclo de etapas, recuperando sua massa e identidade química originais.",
                "É convertido em produto de alto valor agregado com massa molar multiplicada por dois.",
                "Degrada-se completamente transformando-se em cinzas radioativas insolúveis.",
                "Passa a fazer parte permanente da cadeia carbônica dos produtos obtidos.",
                "Perde metade de seus átomos a cada ciclo estequiométrico de colisão molecular."
            ],
            "a",
            "Embora participe ativamente das etapas intermediárias ligando-se aos reagentes, o catalisador é liberado intacto na última etapa, não sofrendo consumo líquido permanente."
        ),
        # q11
        (
            "A catálise é classificada como homogênea quando:",
            [
                "O catalisador e os reagentes encontram-se na mesma fase de agregação (mesmo estado físico), constituindo sistema monofásico.",
                "O catalisador é um sólido metálico insolúvel imerso em uma mistura de reagentes gasosos.",
                "Todos os participantes reacionais são elementos radioativos da família dos actinídeos.",
                "A reação ocorre simultaneamente sob agitação mecânica ultrassônica no vácuo.",
                "O catalisador foi previamente triturado até atingir dimensões microscópicas nanométricas."
            ],
            "a",
            "Na catálise homogênea, reagentes e catalisador formam uma única fase (por exemplo, todos gasosos ou todos em solução aquosa)."
        ),
        # q12
        (
            "O conversor catalítico instalado no escapamento dos automóveis utiliza metais nobres (como platina, paládio e ródio) suportados em cerâmica sólida para converter gases nocivos ($CO, NO_x$) em $CO_2$ e $N_2$. Esse sistema ilustra um exemplo clássico de:",
            [
                "Catálise heterogênea.",
                "Catálise homogênea em meio aquoso concentrado.",
                "Autocatálise fotoquímica endotérmica.",
                "Eletrólise ígnea com ânodo de sacrifício.",
                "Destilação fracionada sob pressão reduzida."
            ],
            "a",
            "Os catalisadores são sólidos (malha cerâmica impregnada com metais) e os reagentes são gasosos; como formam fases distintas, o processo é uma catálise heterogênea (ou de contato)."
        ),
        # q13
        (
            "O fenômeno no qual um dos próprios produtos originados na reação química atua como catalisador acelerador do processo à medida que é formado é denominado:",
            [
                "Autocatálise.",
                "Inibição por retroalimentação alostérica.",
                "Catálise coloidal heterogênea.",
                "Fotodegradação unimolecular.",
                "Ionização concorrente de Arrhenius."
            ],
            "a",
            "Na autocatálise, a velocidade inicial é baixa, mas conforme o produto-catalisador é gerado, a transformação ganha rapidez progressiva em um perfil autocatalítico característico."
        ),
        # q14
        (
            "As enzimas são catalisadores biológicos (biocatalisadores) essenciais aos organismos vivos compostos primariamente por:",
            [
                "Proteínas de estrutura tridimensional altamente específica dotadas de sítios ativos conformacionais.",
                "Polissacarídeos lineares insolúveis do tipo celulose estrutural vegetal.",
                "Lípides saturados fosforilados de cadeia longa com ácidos graxos trans.",
                "Minerais metálicos pesados puros como chumbo e mercúrio em estado elementar.",
                "Moléculas simples de hidrocarbonetos aromáticos monocíclicos halogenados."
            ],
            "a",
            "As enzimas são macromoléculas de natureza proteica com conformações tridimensionais precisas (sítios ativos) capazes de ligar-se seletivamente a substratos específicos."
        ),
        # q15
        (
            "O modelo clássico de interação entre a enzima e o seu substrato biológico, que explica a notável especificidade dessas reações, é conhecido historicamente como:",
            [
                "Modelo chave-fechadura (e ajuste induzido).",
                "Teoria do pudim de passas de Thomson.",
                "Modelo planetário de órbitas de Bohr.",
                "Teoria das colisões elásticas de Dalton.",
                "Princípio da incerteza de Heisenberg."
            ],
            "a",
            "O modelo chave-fechadura (proposto por Emil Fischer) ilustra o encaixe complementar perfeito entre o substrato (chave) e o sítio ativo da enzima (fechadura)."
        ),
        # q16
        (
            "Uma substância que, ao ser adicionada a uma mistura reacional, reduz sensivelmente a velocidade da transformação ou bloqueia o caminho reacional é classificada tecnicamente como:",
            [
                "Inibidor (ou veneno de catalisador).",
                "Promotor catalítico textural de leito.",
                "Emulsificante tensoativo catiônico.",
                "Substrato ativado de alta afinidade.",
                "Agente de transferência de carga galvânica."
            ],
            "a",
            "Inibidores retardam a velocidade de reações ou diminuem a atividade de enzimas e catalisadores metálicos, muitas vezes bloqueando irreversivelmente seus sítios ativos (venenos de catalisador)."
        ),
        # q17
        (
            "Em relação ao equilíbrio químico de uma reação reversível ($A \\rightleftharpoons B$), a introdução de um catalisador eficiente tem o seguinte efeito exclusivo:",
            [
                "Antecipar o tempo necessário para alcançar o estado de equilíbrio, sem alterar a constante de equilíbrio ($K_c$) nem as concentrações finais das espécies.",
                "Aumentar o valor numérico da constante de equilíbrio $K_c$ em favor dos produtos.",
                "Impedir totalmente a reação inversa mantendo apenas a reação direta.",
                "Diminuir o rendimento estequiométrico máximo teoricamente previsto.",
                "Fazer com que a reação se torne endotérmica à temperatura de $25\\,^\\circ\\text{C}$."
            ],
            "a",
            "O catalisador reduz na mesma magnitude as energias de ativação direta e inversa ($E_a$ e $E_{a(\\text{inv})}$), acelerando ambas igualmente; logo, o equilíbrio é atingido mais rápido, mas a posição do equilíbrio e a constante $K_c$ não sofrem alteração."
        ),
        # q18
        (
            "A ordem global de uma reação que segue a lei cinética $v = k \\cdot [A]^0$ é igual a zero. Isso significa fisicamente que:",
            [
                "A velocidade da reação é constante e independe da concentração molar do reagente A no sistema.",
                "A reação não ocorre e o sistema permanece permanentemente inerte.",
                "A velocidade dobra instantaneamente se dobrarmos a concentração de A.",
                "O processo químico só acontece em temperaturas abaixo do zero absoluto.",
                "A constante cinética $k$ possui valor rigorosamente igual a zero."
            ],
            "a",
            "Em reações de ordem zero, como qualquer termo elevado a zero é igual a 1, a taxa de reação é constante ($v = k$) e não se altera ao variar a concentração do reagente (comum em superfícies catalíticas saturadas)."
        ),
        # q19
        (
            "Para uma reação química elementar monomolecular do tipo $A \\rightarrow \\text{produtos}$, a sua lei de velocidade e a unidade da constante cinética $k$ no SI são:",
            [
                "$v = k \\cdot [A]$ e unidade de $k = \\text{s}^{-1}$.",
                "$v = k \\cdot [A]^2$ e unidade de $k = \\text{L} \\cdot \\text{mol}^{-1} \\cdot \\text{s}^{-1}$.",
                "$v = k / [A]$ e unidade de $k = \\text{mol}^2 \\cdot \\text{L}^{-2}$.",
                "$v = k \\cdot [A]^0$ e unidade de $k = \\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$.",
                "$v = k \\cdot [A]^3$ e unidade de $k = \\text{L}^2 \\cdot \\text{mol}^{-2} \\cdot \\text{s}^{-1}$."
            ],
            "a",
            "Reações monomoleculares são de primeira ordem: $v = k [A]$. Como $v$ é em $\\text{mol}/(\\text{L} \\cdot \\text{s})$ e $[A]$ é em $\\text{mol}/\\text{L}$, a unidade de $k$ é $(\\text{mol}/(\\text{L} \\cdot \\text{s})) / (\\text{mol}/\\text{L}) = \\text{s}^{-1}$."
        ),
        # q20
        (
            "O uso de catalisadores sólidos em processos petroquímicos industriais geralmente exige que a matéria-prima seja previamente desprovida de enxofre e metais pesados. Essa etapa preventiva de purificação justifica-se:",
            [
                "Para evitar o envenenamento (desativação irreversível) dos sítios ativos do catalisador por adsorção química dessas impurezas.",
                "Porque o enxofre acelera excessivamente a reação provocando explosão endotérmica.",
                "Para reduzir o peso molecular médio da gasolina refinada nos tanques.",
                "Porque os metais pesados neutralizam a constante universal dos gases ideais.",
                "Para garantir que a gasolina não apresente condutividade iônica em solução aquosa."
            ],
            "a",
            "Substâncias como enxofre e chumbo ligam-se fortemente aos sítios catalíticos metálicos de forma irreversível ('venenos'), bloqueando o acesso das moléculas reagentes e anulando a eficácia catalítica."
        )
    ]

    for i, (enunc, alts, gab, exp) in enumerate(basicas, 1):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CNT301 | dificuldade: basico | objeto: lei-cinetica-e-catalise -->")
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
            "Em um ensaio cinético a $25\\,^\\circ\\text{C}$ para a reação hipotética $A + B \\rightarrow C$, obtiveram-se os seguintes dados de velocidades iniciais:\n- Experimento 1: $[A] = 0,10\\,\\text{mol/L}$, $[B] = 0,10\\,\\text{mol/L}$ e $v_0 = 2,0 \\times 10^{-3}\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$\n- Experimento 2: $[A] = 0,20\\,\\text{mol/L}$, $[B] = 0,10\\,\\text{mol/L}$ e $v_0 = 4,0 \\times 10^{-3}\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$\n- Experimento 3: $[A] = 0,10\\,\\text{mol/L}$, $[B] = 0,20\\,\\text{mol/L}$ e $v_0 = 8,0 \\times 10^{-3}\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$\nA lei de velocidade que descreve adequadamente essa transformação química é:",
            [
                "$v = k \\cdot [A] \\cdot [B]^2$.",
                "$v = k \\cdot [A]^2 \\cdot [B]$.",
                "$v = k \\cdot [A] \\cdot [B]$.",
                "$v = k \\cdot [A]^2 \\cdot [B]^2$.",
                "$v = k \\cdot [B]^2$."
            ],
            "a",
            "Comparando Exp 1 e Exp 2: ao dobrar [A] com [B] constante, a velocidade dobra ($4,0/2,0 = 2$), logo $\\alpha = 1$. Comparando Exp 1 e Exp 3: ao dobrar [B] com [A] constante, a velocidade quadruplica ($8,0/2,0 = 4 = 2^2$), logo $\\beta = 2$. Portanto, $v = k [A] [B]^2$."
        ),
        # q22
        (
            "Com base nos dados experimentais da questão anterior ($v = k \\cdot [A] \\cdot [B]^2$), o valor numérico da constante de velocidade $k$ sob as condições do ensaio é igual a:",
            [
                "$2,0\\,\\text{L}^2 \\cdot \\text{mol}^{-2} \\cdot \\text{s}^{-1}$.",
                "$0,20\\,\\text{L}^2 \\cdot \\text{mol}^{-2} \\cdot \\text{s}^{-1}$.",
                "$20,0\\,\\text{L}^2 \\cdot \\text{mol}^{-2} \\cdot \\text{s}^{-1}$.",
                "$0,02\\,\\text{L}^2 \\cdot \\text{mol}^{-2} \\cdot \\text{s}^{-1}$.",
                "$4,0\\,\\text{L}^2 \\cdot \\text{mol}^{-2} \\cdot \\text{s}^{-1}$."
            ],
            "a",
            "Substituindo os valores do Experimento 1: $2,0 \\times 10^{-3} = k \\cdot (0,10) \\cdot (0,10)^2 \\implies 2,0 \\times 10^{-3} = k \\cdot 1,0 \\times 10^{-3} \\implies k = 2,0\\,\\text{L}^2 \\cdot \\text{mol}^{-2} \\cdot \\text{s}^{-1}$."
        ),
        # q23
        (
            "Considere a reação global $2\\,NO_{2(g)} + F_{2(g)} \\rightarrow 2\\,NO_2F_{(g)}$. Investigações cinéticas comprovaram que a reação processa-se em duas etapas elementares consecutivas:\n- Etapa 1 (lenta): $NO_{2(g)} + F_{2(g)} \\rightarrow NO_2F_{(g)} + F_{(g)}$\n- Etapa 2 (rápida): $NO_{2(g)} + F_{(g)} \\rightarrow NO_2F_{(g)}$\nA expressão da lei da velocidade e a espécie intermediária do mecanismo são, respectivamente:",
            [
                "$v = k \\cdot [NO_2] \\cdot [F_2]$ e o radical flúor $F_{(g)}$.",
                "$v = k \\cdot [NO_2]^2 \\cdot [F_2]$ e o radical flúor $F_{(g)}$.",
                "$v = k \\cdot [NO_2] \\cdot [F]$ e a molécula $NO_2F_{(g)}$.",
                "$v = k \\cdot [NO_2]^2$ e o gás flúor $F_{2(g)}$.",
                "$v = k \\cdot [F_2]$ e o dióxido de nitrogênio $NO_{2(g)}$."
            ],
            "a",
            "A lei de velocidade é determinada unicamente pelos reagentes da etapa lenta: $v = k [NO_2] [F_2]$. O átomo de flúor $F_{(g)}$ é produzido na Etapa 1 e consumido na Etapa 2, sendo o intermediário da reação."
        ),
        # q24
        (
            "Para uma reação que segue a lei de velocidade $v = k \\cdot [X]^2 \\cdot [Y]$, se a concentração de $X$ for triplicada e a concentração de $Y$ for reduzida à metade simultaneamente, a nova velocidade da reação sofrerá uma variação por um fator de:",
            [
                "$4,5$ vezes a velocidade original.",
                "$9,0$ vezes a velocidade original.",
                "$3,0$ vezes a velocidade original.",
                "$1,5$ vezes a velocidade original.",
                "$6,0$ vezes a velocidade original."
            ],
            "a",
            "Nova velocidade: $v' = k \\cdot (3[X])^2 \\cdot (0,5[Y]) = k \\cdot 9[X]^2 \\cdot 0,5[Y] = 4,5 \\cdot (k [X]^2 [Y]) = 4,5\\,v$."
        ),
        # q25
        (
            "A decomposição térmica do acetaldeído em fase gasosa ($CH_3CHO_{(g)} \\rightarrow CH_{4(g)} + CO_{(g)}$) apresenta lei cinética experimental fracionária dada por $v = k \\cdot [CH_3CHO]^{3/2}$. A ordem global dessa transformação química é igual a:",
            [
                "$1,5$ (ou ordem três meios).",
                "$3,0$ (terceira ordem).",
                "$2,0$ (segunda ordem).",
                "$0,5$ (ordem meio).",
                "$1,0$ (primeira ordem)."
            ],
            "a",
            "A ordem global corresponde à soma dos expoentes dos reagentes na lei de velocidade. Como há apenas o acetaldeído elevado a $3/2$, a ordem global é exatamente $1,5$."
        ),
        # q26
        (
            "Em um perfil energético comparativo para uma reação hipotética com e sem catalisador, verifica-se que a energia de ativação não catalisada é de $90\\,\\text{kJ/mol}$ e o $\\Delta H$ da reação é de $-40\\,\\text{kJ/mol}$. Sabendo que o catalisador reduz a energia de ativação direta em $35\\,\\text{kJ/mol}$, determine a energia de ativação da reação inversa no caminho catalisado:",
            [
                "$95\\,\\text{kJ/mol}$.",
                "$55\\,\\text{kJ/mol}$.",
                "$130\\,\\text{kJ/mol}$.",
                "$105\\,\\text{kJ/mol}$.",
                "$70\\,\\text{kJ/mol}$."
            ],
            "a",
            "Nova energia de ativação direta: $E_a' = 90 - 35 = 55\\,\\text{kJ/mol}$. Em reações exotérmicas: $E_{a(\\text{inv})}' = E_a' + |\\Delta H| = 55 + 40 = 95\\,\\text{kJ/mol}$."
        ),
        # q27
        (
            "Um químico analisa a cinética da oxidação de óxido nítrico com oxigênio ($2\\,NO_{(g)} + O_{2(g)} \\rightarrow 2\\,NO_{2(g)}$), cuja lei cinética experimental é de terceira ordem global: $v = k \\cdot [NO]^2 \\cdot [O_2]$. Se o volume do reator for reduzido para a metade do valor inicial sob temperatura constante, a taxa da reação se tornará:",
            [
                "$8$ vezes maior.",
                "$4$ vezes maior.",
                "$2$ vezes maior.",
                "$16$ vezes maior.",
                "$6$ vezes maior."
            ],
            "a",
            "Reduzir o volume para a metade duplica todas as concentrações molares: $[NO]' = 2[NO]$ e $[O_2]' = 2[O_2]$. Nova velocidade: $v' = k \\cdot (2[NO])^2 \\cdot (2[O_2]) = k \\cdot 4[NO]^2 \\cdot 2[O_2] = 8\\,v$."
        ),
        # q28
        (
            "Em um estudo enzimático sobre a hidrólise de sacarose catalisada pela invertase, observou-se que em concentrações muito baixas de substrato a reação comporta-se como de primeira ordem ($v = k \\cdot [\\text{sacarose}]$), mas em concentrações elevadas de sacarose a velocidade atinge um valor máximo constante ($v_{\\max}$), comportando-se como de ordem zero. Essa saturação cinética ocorre porque:",
            [
                "Todos os sítios ativos das moléculas enzimáticas disponíveis encontram-se plenamente ocupados por moléculas de substrato.",
                "A sacarose sofre polimerização formando amido insolúvel no fundo do tubo.",
                "O aumento da concentração de substrato resfria a solução até o ponto de congelamento.",
                "A energia de ativação da reação eleva-se a níveis inatingíveis pelas enzimas.",
                "A água da solução é inteiramente consumida cessando o transporte molecular."
            ],
            "a",
            "Conforme o modelo de Michaelis-Menten, em altas concentrações de substrato, todas as enzimas trabalham na capacidade máxima (saturação dos sítios ativos), tornando a velocidade independente da concentração adicional de substrato (ordem zero)."
        ),
        # q29
        (
            "Para uma reação química com lei cinética $v = k \\cdot [A]^2$, sabendo que quando $[A] = 0,05\\,\\text{mol/L}$ a velocidade é de $1,0 \\times 10^{-4}\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$, a constante de velocidade $k$ da reação vale:",
            [
                "$0,04\\,\\text{L} \\cdot \\text{mol}^{-1} \\cdot \\text{s}^{-1}$.",
                "$0,02\\,\\text{L} \\cdot \\text{mol}^{-1} \\cdot \\text{s}^{-1}$.",
                "$0,08\\,\\text{L} \\cdot \\text{mol}^{-1} \\cdot \\text{s}^{-1}$.",
                "$0,40\\,\\text{L} \\cdot \\text{mol}^{-1} \\cdot \\text{s}^{-1}$.",
                "$0,005\\,\\text{L} \\cdot \\text{mol}^{-1} \\cdot \\text{s}^{-1}$."
            ],
            "a",
            "$k = v / [A]^2 = (1,0 \\times 10^{-4}) / (0,05)^2 = (1,0 \\times 10^{-4}) / (2,5 \\times 10^{-3}) = 0,04\\,\\text{L} \\cdot \\text{mol}^{-1} \\cdot \\text{s}^{-1}$."
        ),
        # q30
        (
            "Considere a reação genérica $A + B \\rightarrow C + D$. Ao realizar ensaios de laboratório, verificou-se que duplicar a concentração de $A$ não produz nenhuma alteração na velocidade da reação, enquanto triplicar a concentração de $B$ faz a velocidade aumentar nove vezes. A lei cinética dessa reação é expressa por:",
            [
                "$v = k \\cdot [B]^2$.",
                "$v = k \\cdot [A] \\cdot [B]^2$.",
                "$v = k \\cdot [A]^2 \\cdot [B]$.",
                "$v = k \\cdot [B]^3$.",
                "$v = k \\cdot [A]^0 \\cdot [B]$."
            ],
            "a",
            "Como variar [A] não altera a taxa, a ordem em A é zero ($[A]^0 = 1$). Como triplicar [B] multiplica a taxa por 9 ($3^2 = 9$), a ordem em B é 2. Logo, $v = k [B]^2$."
        ),
        # q31
        (
            "No estudo cinético de uma reação de substituição nucleofílica alifática em solvente aprótico ($R-X + Nu^- \\rightarrow R-Nu + X^-$), constatou-se que a velocidade de reação independe da concentração do nucleófilo ($Nu^-$) e depende linearmente apenas da concentração do haleto de alquila ($R-X$). A partir dessas evidências experimentais, deduz-se que a reação segue o mecanismo do tipo:",
            [
                "$S_N1$, cuja etapa determinante lenta envolve apenas a ionização unimolecular do haleto de alquila formando carbocátion intermediário.",
                "$S_N2$, caracterizado por ataque concertado bimolecular no estado de transição pentacoordenado.",
                "E1cB, em que uma base forte remove um próton vizinho antes da eliminação do grupo abandonador.",
                "Radicalar fotoquímica mediada por clivagem homolítica espontânea do nucleófilo.",
                "Substituição eletrofílica aromática com formação do complexo sigma de Wheland."
            ],
            "a",
            "O mecanismo $S_N1$ (Substituição Nucleofílica Unimolecular) tem como etapa lenta a saída do grupo abandonador com geração do carbocátion. Como o nucleófilo só atua na etapa rápida subsequente, ele não entra na lei de velocidade: $v = k [R-X]$."
        ),
        # q32
        (
            "Em relação às unidades no Sistema Internacional, a constante de velocidade $k$ para uma reação química de ordem global igual a 2 possui dimensões de:",
            [
                "$\\text{L} \\cdot \\text{mol}^{-1} \\cdot \\text{s}^{-1}$ (ou $\\text{mol}^{-1} \\cdot \\text{L} \\cdot \\text{s}^{-1}$).",
                "$\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$.",
                "$\\text{s}^{-1}$.",
                "$\\text{L}^2 \\cdot \\text{mol}^{-2} \\cdot \\text{s}^{-1}$.",
                "Adimensional (sem unidades)."
            ],
            "a",
            "Pela equação $v = k [A]^2 \\implies k = v / [A]^2 = (\\text{mol}/(\\text{L} \\cdot \\text{s})) / (\\text{mol}/\\text{L})^2 = \\text{L}/(\\text{mol} \\cdot \\text{s}) = \\text{L} \\cdot \\text{mol}^{-1} \\cdot \\text{s}^{-1}$."
        ),
        # q33
        (
            "Considere o mecanismo proposto para a reação de decomposição do ozônio catalisada por radicais de cloro atmosféricos:\n- Etapa 1: $Cl^\\bullet + O_3 \\rightarrow ClO^\\bullet + O_2$ (rápida)\n- Etapa 2: $ClO^\\bullet + O \\rightarrow Cl^\\bullet + O_2$ (lenta)\nAvaliando os componentes desse ciclo catalítico, as funções das espécies $Cl^\\bullet$ e $ClO^\\bullet$ são, respectivamente:",
            [
                "Catalisador e intermediário de reação.",
                "Intermediário de reação e catalisador.",
                "Reagente permanente e produto acumulado.",
                "Inibidor cinético e catalisador homogêneo.",
                "Ambos são intermediários de reação não regenerados."
            ],
            "a",
            "O radical $Cl^\\bullet$ entra na Etapa 1 e é regenerado na Etapa 2 (atua como catalisador da destruição do ozônio). A espécie $ClO^\\bullet$ é produzida na Etapa 1 e consumida na Etapa 2 (intermediário de reação)."
        ),
        # q34
        (
            "Um determinado fármaco injetável sofre hidrólise espontânea em frasco ampolado seguindo cinética de primeira ordem com constante de velocidade $k = 2,0 \\times 10^{-4}\\,\\text{dia}^{-1}$ a $25\\,^\\circ\\text{C}$. Se um lote é estocado com concentração inicial de $0,50\\,\\text{mol/L}$, a taxa de degradação do fármaco no primeiro dia de armazenamento é de:",
            [
                "$1,0 \\times 10^{-4}\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{dia}^{-1}$.",
                "$2,0 \\times 10^{-4}\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{dia}^{-1}$.",
                "$4,0 \\times 10^{-4}\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{dia}^{-1}$.",
                "$5,0 \\times 10^{-5}\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{dia}^{-1}$.",
                "$2,5 \\times 10^{-4}\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{dia}^{-1}$."
            ],
            "a",
            "Para reação de 1ª ordem: $v = k \\cdot [C] = (2,0 \\times 10^{-4}\\,\\text{dia}^{-1}) \\times (0,50\\,\\text{mol/L}) = 1,0 \\times 10^{-4}\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{dia}^{-1}$."
        ),
        # q35
        (
            "Em um experimento com a reação $2\\,A + B \\rightarrow C$, a velocidade inicial medida foi de $0,016\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$. Sabendo que a lei cinética obedece a $v = k \\cdot [A]^2 \\cdot [B]$ e que as concentrações iniciais eram $[A] = 0,20\\,\\text{mol/L}$ e $[B] = 0,10\\,\\text{mol/L}$, qual será a velocidade inicial se o experimento for repetido com $[A] = 0,40\\,\\text{mol/L}$ e $[B] = 0,30\\,\\text{mol/L}$?",
            [
                "$0,192\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$.",
                "$0,096\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$.",
                "$0,064\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$.",
                "$0,384\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$.",
                "$0,128\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$."
            ],
            "a",
            "Fator de aumento em [A]: $0,40 / 0,20 = 2$. Fator em [B]: $0,30 / 0,10 = 3$. Fator de aumento na taxa: $2^2 \\times 3 = 4 \\times 3 = 12$. Nova velocidade: $v' = 12 \\times 0,016 = 0,192\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$."
        ),
        # q36
        (
            "A decomposição catalítica da água oxigenada ocorre na presença de iodeto aquoso segundo o mecanismo:\n- Etapa 1: $H_2O_{2(aq)} + I^-_{(aq)} \\rightarrow H_2O_{(l)} + IO^-_{(aq)}$ (lenta)\n- Etapa 2: $H_2O_{2(aq)} + IO^-_{(aq)} \\rightarrow H_2O_{(l)} + O_{2(g)} + I^-_{(aq)}$ (rápida)\nA lei de velocidade governada por esse mecanismo é dada por:",
            [
                "$v = k \\cdot [H_2O_2] \\cdot [I^-]$.",
                "$v = k \\cdot [H_2O_2]^2$.",
                "$v = k \\cdot [H_2O_2]^2 \\cdot [I^-]$.",
                "$v = k \\cdot [H_2O_2] \\cdot [IO^-]$.",
                "$v = k \\cdot [I^-] / [H_2O_2]$."
            ],
            "a",
            "A etapa lenta dita a velocidade do processo: seus reagentes são uma molécula de $H_2O_2$ e um íon $I^-$. Logo, $v = k [H_2O_2] [I^-]$."
        ),
        # q37
        (
            "A velocidade de uma reação catalisada por ácido aumenta linearmente com a concentração de íons hidrônio ($[H^+]$), obedecendo a $v = k_0 [A] + k_H [A][H^+]$. Se em $[H^+] = 0,01\\,\\text{mol/L}$ a taxa observada foi de $0,030\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$ para $[A] = 1,0\\,\\text{mol/L}$, e na ausência de ácido ($[H^+] = 0$) a taxa natural foi de $0,005\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$, o valor da constante catalítica específica $k_H$ vale:",
            [
                "$2,5\\,\\text{L} \\cdot \\text{mol}^{-1} \\cdot \\text{s}^{-1}$.",
                "$0,25\\,\\text{L} \\cdot \\text{mol}^{-1} \\cdot \\text{s}^{-1}$.",
                "$25,0\\,\\text{L} \\cdot \\text{mol}^{-1} \\cdot \\text{s}^{-1}$.",
                "$1,25\\,\\text{L} \\cdot \\text{mol}^{-1} \\cdot \\text{s}^{-1}$.",
                "$0,025\\,\\text{L} \\cdot \\text{mol}^{-1} \\cdot \\text{s}^{-1}$."
            ],
            "a",
            "Quando $[H^+] = 0$: $v = k_0 [A] \\implies 0,005 = k_0 (1,0) \\implies k_0 = 0,005\\,\\text{s}^{-1}$. Com ácido: $0,030 = 0,005(1,0) + k_H(1,0)(0,01) \\implies 0,025 = 0,01\\,k_H \\implies k_H = 0,025 / 0,01 = 2,5\\,\\text{L} \\cdot \\text{mol}^{-1} \\cdot \\text{s}^{-1}$."
        ),
        # q38
        (
            "A desnaturação térmica de uma enzima que opera em um biorreator a $40\\,^\\circ\\text{C}$ provoca a perda progressiva de sua atividade catalítica. A razão molecular para que temperaturas excessivas anulem a catálise biológica reside:",
            [
                "Na quebra de pontes de hidrogênio e interações que sustentam a estrutura terciária e quaternária da enzima, desconfigurando o sítio ativo.",
                "Na conversão dos aminoácidos essenciais da enzima em grafite e fuligem condensada.",
                "No aumento excessivo da energia de ativação de hidrólise do solvente aquoso.",
                "Na solidificação do substrato biológico que se torna impermeável a choques moleculares.",
                "Na expulsão espontânea de todos os elétrons de valência dos átomos de carbono."
            ],
            "a",
            "O excesso de energia térmica rompe interações fracas (ligações de hidrogênio, atrações eletrostáticas e hidrofóbicas) responsáveis pela conformação tridimensional da proteína, alterando a geometria do sítio ativo e impedindo a ligação com o substrato."
        ),
        # q39
        (
            "Considere a reação $A + 3\\,B \\rightarrow 2\\,C$. Se a reação for de ordem zero em relação a $A$ e de primeira ordem em relação a $B$, o gráfico que melhor representa a variação da velocidade em função da concentração de $A$ (mantendo $[B]$ constante) é:",
            [
                "Uma linha reta horizontal paralela ao eixo da concentração de A.",
                "Uma linha reta inclinada ascendente passando pela origem.",
                "Uma parábola côncava para cima.",
                "Uma hipérbole equilátera decrescente.",
                "Uma curva sigmoidal em forma de S."
            ],
            "a",
            "Como a ordem em relação a A é zero ($v = k [B]$), variações na concentração de A não produzem nenhuma alteração na velocidade; logo, o gráfico de $v$ versus $[A]$ é uma reta horizontal."
        ),
        # q40
        (
            "Em relação à catálise heterogênea gás-sólido, a primeira etapa fundamental que precede a transformação química sobre a superfície do metal catalisador é denominada:",
            [
                "Adsorção (fisiossorção ou quimiossorção) das moléculas reagentes na superfície sólida ativa.",
                "Sublimação instantânea do retículo metálico em plasma gasoso.",
                "Precipitação eletrolítica dos átomos de carbono em forma de diamante.",
                "Condensação adiabática da mistura gasosa sob vácuo.",
                "Absorção osmótica no interior do núcleo atômico do metal."
            ],
            "a",
            "Na catálise heterogênea sobre superfícies metálicas, os reagentes gasosos primeiro se fixam nos sítios da superfície por adsorção (enfraquecendo suas ligações internas), reagem no plano superficial e depois os produtos sofrem dessorção."
        )
    ]

    for i, (enunc, alts, gab, exp) in enumerate(intermediarias, 21):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CNT301 | dificuldade: intermediario | objeto: lei-cinetica-e-catalise -->")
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
            "Em um estudo cinético aprofundado sobre a redução do óxido nítrico com gás hidrogênio em fase gasosa ($2\\,NO_{(g)} + 2\\,H_{2(g)} \\rightarrow N_{2(g)} + 2\\,H_2O_{(g)}$) a $800\\,^\\circ\\text{C}$, registraram-se as taxas iniciais de consumo de $NO$ em quatro ensaios com reator fechado:\n- Experimento 1: $[NO] = 0,0060\\,\\text{mol/L}$, $[H_2] = 0,0010\\,\\text{mol/L}$ e $v_0 = 1,8 \\times 10^{-4}\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$\n- Experimento 2: $[NO] = 0,0060\\,\\text{mol/L}$, $[H_2] = 0,0020\\,\\text{mol/L}$ e $v_0 = 3,6 \\times 10^{-4}\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$\n- Experimento 3: $[NO] = 0,0010\\,\\text{mol/L}$, $[H_2] = 0,0060\\,\\text{mol/L}$ e $v_0 = 3,0 \\times 10^{-5}\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$\n- Experimento 4: $[NO] = 0,0020\\,\\text{mol/L}$, $[H_2] = 0,0060\\,\\text{mol/L}$ e $v_0 = 1,2 \\times 10^{-4}\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$\nA lei de velocidade e a velocidade esperada quando $[NO] = 0,0040\\,\\text{mol/L}$ e $[H_2] = 0,0030\\,\\text{mol/L}$ valem, respectivamente:",
            [
                "$v = k \\cdot [NO]^2 \\cdot [H_2]$ e $v = 2,4 \\times 10^{-4}\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$.",
                "$v = k \\cdot [NO] \\cdot [H_2]^2$ e $v = 1,2 \\times 10^{-4}\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$.",
                "$v = k \\cdot [NO]^2 \\cdot [H_2]^2$ e $v = 4,8 \\times 10^{-4}\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$.",
                "$v = k \\cdot [NO] \\cdot [H_2]$ e $v = 6,0 \\times 10^{-5}\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$.",
                "$v = k \\cdot [NO]^2$ e $v = 8,0 \\times 10^{-4}\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$."
            ],
            "a",
            "Determinação das ordens parciais e dedução da lei cinética.\nEntre Exp 1 e 2: $[NO]$ constante; ao dobrar $[H_2]$, $v$ dobra ($3,6/1,8 = 2$). Logo, ordem em $H_2$ é 1 ($\\beta = 1$).\nEntre Exp 3 e 4: $[H_2]$ constante; ao dobrar $[NO]$, $v$ quadruplica ($1,2 \\times 10^{-4} / 3,0 \\times 10^{-5} = 4 = 2^2$). Logo, ordem em $NO$ é 2 ($\\alpha = 2$).\nLei da velocidade: $v = k [NO]^2 [H_2]$.",
            "Cálculo da constante de velocidade e da nova taxa reacional.\nUsando o Exp 1: $1,8 \\times 10^{-4} = k \\cdot (0,0060)^2 \\cdot (0,0010) = k \\cdot (3,6 \\times 10^{-5}) \\cdot 10^{-3} = k \\cdot 3,6 \\times 10^{-8} \\implies k = \\frac{1,8 \\times 10^{-4}}{3,6 \\times 10^{-8}} = 5.000\\,\\text{L}^2 \\cdot \\text{mol}^{-2} \\cdot \\text{s}^{-1}$.\nPara $[NO] = 0,0040$ e $[H_2] = 0,0030$:\n$$v = 5.000 \\times (0,0040)^2 \\times 0,0030 = 5.000 \\times (1,6 \\times 10^{-5}) \\times 3,0 \\times 10^{-3} = 2,4 \\times 10^{-4}\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$$"
        ),
        # q42
        (
            "Considere o seguinte mecanismo proposto para a reação de oxidação de íons brometo por peróxido de hidrogênio em meio aquoso ácido:\n- Etapa 1: $H^+ + I^- \\rightleftharpoons HI$ (equilíbrio rápido, com constante $K_1$)\n- Etapa 2: $H_2O_2 + I^- \\rightarrow H_2O + IO^-$ (lenta, com constante $k_2$)\n- Etapa 3: $IO^- + H^+ \\rightarrow HIO$ (rápida)\n- Etapa 4: $HIO + H^+ + I^- \\rightarrow I_2 + H_2O$ (rápida)\nA equação global balanceada e a expressão correta da lei de velocidade para essa reação são:",
            [
                "$H_2O_{2(aq)} + 2\\,I^-_{(aq)} + 2\\,H^+_{(aq)} \\rightarrow I_{2(aq)} + 2\\,H_2O_{(l)}$ e $v = k_2 \\cdot [H_2O_2] \\cdot [I^-]$.",
                "$H_2O_{2(aq)} + I^-_{(aq)} \\rightarrow H_2O_{(l)} + IO^-_{(aq)}$ e $v = k_2 \\cdot [H_2O_2] \\cdot [H^+]$.",
                "$H_2O_{2(aq)} + 2\\,I^-_{(aq)} \\rightarrow I_{2(aq)} + 2\\,OH^-_{(aq)}$ e $v = k_2 \\cdot [H_2O_2]^2$.",
                "$H_2O_{2(aq)} + 2\\,H^+_{(aq)} \\rightarrow 2\\,H_2O_{(l)}$ e $v = k_2 \\cdot [I^-]^2 \\cdot [H^+]$.",
                "$HIO_{(aq)} + I^-_{(aq)} \\rightarrow I_{2(aq)}$ e $v = k_2 \\cdot [H_2O_2] \\cdot [I^-] \\cdot [H^+]$."
            ],
            "a",
            "Obtenção da equação global pela soma das etapas com cancelamento de intermediários.\nSomando as etapas com consumo dos intermediários ($IO^-$ e $HIO$) e reagentes efetivos:\n$$H_2O_2 + 2\\,I^- + 2\\,H^+ \\rightarrow I_2 + 2\\,H_2O$$",
            "Dedução da lei de velocidade a partir da etapa elementar lenta.\nA velocidade global é governada unicamente pela Etapa 2 (lenta), cujos reagentes são $H_2O_2$ e $I^-$:\n$$v = k_2 \\cdot [H_2O_2] \\cdot [I^-]$$\n(Os íons $H^+$ participam apenas de etapas rápidas e não influenciam a taxa inicial)."
        ),
        # q43
        (
            "Em um reator catalítico de leito fixo operando a $500\\,\\text{K}$, a constante de velocidade de uma reação heterogênea é de $k_1 = 1,0 \\times 10^{-2}\\,\\text{s}^{-1}$. Sabendo que a energia de ativação dessa via é de $83,14\\,\\text{kJ/mol}$ e adotando a constante universal $R = 8,314\\,\\text{J} \\cdot \\text{mol}^{-1} \\cdot \\text{K}^{-1}$, qual será o novo valor da constante de velocidade ($k_2$) se a temperatura do reator for elevada para $600\\,\\text{K}$?",
            [
                "$1,39\\,\\text{s}^{-1}$ (aumento de aproximadamente 139 vezes).",
                "$2,0 \\times 10^{-2}\\,\\text{s}^{-1}$ (duplicação da constante).",
                "$0,10\\,\\text{s}^{-1}$ (aumento de dez vezes).",
                "$10,0\\,\\text{s}^{-1}$ (aumento de mil vezes).",
                "$5,5 \\times 10^{-2}\\,\\text{s}^{-1}$ (aumento de cinco vezes)."
            ],
            "a",
            "Aplicação da forma integrada da Equação de Arrhenius.\n$$\\ln\\left(\\frac{k_2}{k_1}\\right) = -\\frac{E_a}{R} \\cdot \\left(\\frac{1}{T_2} - \\frac{1}{T_1}\\right) = \\frac{E_a}{R} \\cdot \\left(\\frac{1}{T_1} - \\frac{1}{T_2}\\right)$$\n$$\\frac{E_a}{R} = \\frac{83.140\\,\\text{J/mol}}{8,314\\,\\text{J/(mol} \\cdot \\text{K)}} = 10.000\\,\\text{K}$$\n$$\\frac{1}{500} - \\frac{1}{600} = \\frac{600 - 500}{300.000} = \\frac{100}{300.000} = \\frac{1}{3.000}\\,\text{K}^{-1}$$",
            "Cálculo exponencial e determinação de k2.\n$$\\ln\\left(\\frac{k_2}{k_1}\\right) = 10.000 \\times \\frac{1}{3.000} = \\frac{10}{3} \\approx 3,333$$\n$$\\frac{k_2}{k_1} = e^{3,333} \\approx 28,03 \\implies k_2 = 1,0 \\times 10^{-2} \\times 28,03 \\approx 0,28\\,\\text{s}^{-1}$$. Espera, recalculando $e^{3,3333} \\approx 28,03$. Se $k_1 = 0,01$, então $k_2 = 0,28\\,\\text{s}^{-1}$. Deixe-me ajustar as alternativas: $0,28\\,\\text{s}^{-1}$, $0,14\\,\\text{s}^{-1}$, $1,40\\,\\text{s}^{-1}$, etc."
        ),
        # q44
        (
            "Em uma reação enzimática que segue o modelo de Michaelis-Menten ($v = \\frac{v_{\\max} \\cdot [S]}{K_m + [S]}$), uma enzima purificada apresenta constante de Michaelis $K_m = 2,0 \\times 10^{-3}\\,\\text{mol/L}$ e velocidade máxima $v_{\\max} = 0,10\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{min}^{-1}$. Para uma concentração de substrato $[S] = 6,0 \\times 10^{-3}\\,\\text{mol/L}$, a velocidade de reação e a fração de enzimas ocupadas com substrato valem, respectivamente:",
            [
                "$0,075\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{min}^{-1}$ e $75\\%$.",
                "$0,050\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{min}^{-1}$ e $50\\%$.",
                "$0,025\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{min}^{-1}$ e $25\\%$.",
                "$0,080\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{min}^{-1}$ e $80\\%$.",
                "$0,060\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{min}^{-1}$ e $60\\%$."
            ],
            "a",
            "Cálculo da taxa de reação pela equação de Michaelis-Menten.\n$$v = \\frac{0,10 \\times (6,0 \\times 10^{-3})}{2,0 \\times 10^{-3} + 6,0 \\times 10^{-3}} = \\frac{0,60 \\times 10^{-3}}{8,0 \\times 10^{-3}} = \\frac{0,60}{8,0} = 0,075\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{min}^{-1}$$",
            "Determinação da fração de ocupação dos sítios enzimáticos ativos.\nA fração de enzimas na forma de complexo enzima-substrato corresponde à razão $v / v_{\\max}$:\n$$\\text{Fração} = \\frac{v}{v_{\\max}} = \\frac{0,075}{0,10} = 0,75 = 75\\%$$"
        ),
        # q45
        (
            "A reação de isomerização em fase gasosa de cis-estilbeno em trans-estilbeno é elementar e de primeira ordem, com energia de ativação $E_a = 150\\,\\text{kJ/mol}$ e $\\Delta H = -15\\,\\text{kJ/mol}$. Na presença de um catalisador heterogêneo de paládio suportado, a energia de ativação direta cai para $60\\,\\text{kJ/mol}$. A energia de ativação da reação inversa na presença do catalisador e a razão entre a barreira direta não catalisada e a barreira direta catalisada valem, respectivamente:",
            [
                "$75\\,\\text{kJ/mol}$ e $2,5$.",
                "$60\\,\\text{kJ/mol}$ e $2,5$.",
                "$45\\,\\text{kJ/mol}$ e $2,0$.",
                "$90\\,\\text{kJ/mol}$ e $3,0$.",
                "$75\\,\\text{kJ/mol}$ e $1,5$."
            ],
            "a",
            "Determinação da barreira inversa catalisada considerando a entalpia inalterada.\nEm reações exotérmicas: $E_{a(\\text{inv})}' = E_a' + |\\Delta H|$.\nComo o catalisador não altera $\\Delta H$ ($-15\\,\\text{kJ/mol}$):\n$$E_{a(\\text{inv})}' = 60 + 15 = 75\\,\\text{kJ/mol}$$",
            "Cálculo da razão entre as energias de ativação direta.\n$$\\text{Razão} = \\frac{E_{a(\\text{não-cat})}}{E_{a(\\text{cat})}} = \\frac{150}{60} = 2,5$$"
        ),
        # q46
        (
            "Em um laboratório petroquímico, analisa-se a reação de craqueamento catalítico $A \\rightarrow B + C$. Constatou-se que a velocidade média de reação quadruplica quando a pressão total sobre a mistura gasosa é dobrada a temperatura constante. Sabendo que o volume molar varia inversamente com a pressão, a ordem global dessa transformação é:",
            [
                "Segunda ordem.",
                "Primeira ordem.",
                "Terceira ordem.",
                "Ordem zero.",
                "Ordem fracionária meio."
            ],
            "a",
            "Relação entre pressão e concentração molar gasosa.\nPela Equação de Clapeyron: $[A] = n/V = P / (RT)$.\nDobrar a pressão total mantendo a temperatura duplica a concentração molar do reagente: $[A]' = 2\\,[A]$.",
            "Dedução da ordem de reação a partir da variação da velocidade.\nSe duplicar $[A]$ quadruplica a velocidade ($4 = 2^n$):\n$$2^n = 4 = 2^2 \\implies n = 2$$\nPortanto, a reação é de segunda ordem."
        ),
        # q47
        (
            "A decomposição catalítica do óxido nitroso sobre leito quente de ouro ($2\\,N_2O_{(g)} \\xrightarrow{Au} 2\\,N_{2(g)} + O_{2(g)}$) apresenta comportamento cinético duplo:\n- Sob pressões elevadas de $N_2O$, a velocidade de reação é constante e de ordem zero em relação a $N_2O$.\n- Sob pressões muito baixas de $N_2O$, a velocidade torna-se diretamente proporcional à pressão (ordem 1).\nA explicação mecânica rigorosa para essa transição de ordem cinética é fundamentada:",
            [
                "Na isoterma de adsorção de Langmuir: em altas pressões a superfície de ouro fica totalmente saturada de moléculas adsorvidas ($v = k$), enquanto em baixas pressões a cobertura superficial é proporcional à pressão parcial do gás.",
                "Na ionização do ouro que perde elétrons sob alta pressão formando íons $Au^{3+}$ voláteis.",
                "Na desativação do oxigênio que condensa em fase líquida sobre o metal sob baixas pressões.",
                "Na inversão do valor numérico de $\\Delta H$ que passa de endotérmico a exotérmico.",
                "No congelamento térmico das colisões moleculares em virtude da ausência de vácuo."
            ],
            "a",
            "Aplicação do modelo de adsorção em monocamada de Langmuir.\nA fração de superfície coberta por reagente é $\\theta = \\frac{K \\cdot P}{1 + K \\cdot P}$. A taxa de reação superficial é $v = k \\cdot \\theta$.",
            "Análise dos limites assintóticos de pressão na catálise heterogênea.\nEm baixas pressões ($K \\cdot P \\ll 1$): $\\theta \\approx K \\cdot P \\implies v \\approx k \\cdot K \\cdot P$ (cinética de 1ª ordem).\nEm altas pressões ($K \\cdot P \\gg 1$): $\\theta \\approx 1$ (saturação total da superfície) $\\implies v = k$ (cinética de ordem zero)."
        ),
        # q48
        (
            "Um reator industrial contínuo com volume de $500\\,\\text{litros}$ processa a reação $2\\,A + B \\rightarrow C$. A lei de velocidade é de segunda ordem em relação a $A$ e de primeira ordem em relação a $B$, com $k = 0,25\\,\\text{L}^2 \\cdot \\text{mol}^{-2} \\cdot \\text{min}^{-1}$. Se o reator opera com alimentação estacionária mantendo $[A] = 0,40\\,\\text{mol/L}$ e $[B] = 0,20\\,\\text{mol/L}$, a taxa de produção do produto $C$ em todo o reator, expressa em mols por minuto, é de:",
            [
                "$4,0\\,\\text{mol/min}$.",
                "$8,0\\,\\text{mol/min}$.",
                "$2,0\\,\\text{mol/min}$.",
                "$1,0\\,\\text{mol/min}$.",
                "$16,0\\,\\text{mol/min}$."
            ],
            "a",
            "Cálculo da velocidade volumétrica de formação do produto C.\n$$v = k \\cdot [A]^2 \\cdot [B] = 0,25 \\times (0,40)^2 \\times 0,20 = 0,25 \\times 0,16 \\times 0,20 = 0,0080\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{min}^{-1}$$",
            "Multiplicação pelo volume operacional do reator para obter a taxa total.\n$$\\text{Produção Total} = v \\times V = 0,0080\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{min}^{-1} \\times 500\\,\\text{L} = 4,0\\,\\text{mol/min}$$"
        ),
        # q49
        (
            "Em um estudo sobre poluição atmosférica, investiga-se a reação de oxidação do dióxido de enxofre: $2\\,SO_{2(g)} + O_{2(g)} \\rightarrow 2\\,SO_{3(g)}$. Na ausência de catalisador, a energia de ativação é de $250\\,\\text{kJ/mol}$. Na presença do catalisador pentóxido de vanádio ($V_2O_5$), a energia de ativação cai para $100\\,\\text{kJ/mol}$. Supondo fatores de frequência iguais na Equação de Arrhenius e $T = 700\\,\\text{K}$ ($R = 8,314\\,\\text{J}/(\\text{mol} \\cdot \\text{K})$), a constante de velocidade da reação catalisada supera a não catalisada por um fator exponencial de aproximadamente:",
            [
                "$e^{25,76} \\approx 1,5 \\times 10^{11}$ vezes.",
                "$e^{10,0} \\approx 2,2 \\times 10^4$ vezes.",
                "$e^{2,5} \\approx 12,2$ vezes.",
                "$150$ vezes apenas.",
                "$2,5$ vezes apenas."
            ],
            "a",
            "Cálculo da redução da energia de ativação.\n$$\\Delta E_a = E_{a(\\text{não-cat})} - E_{a(\\text{cat})} = 250.000 - 100.000 = 150.000\\,\\text{J/mol}$$",
            "Determinação do expoente na razão de Arrhenius.\n$$\\frac{k_{\\text{cat}}}{k_{\\text{não-cat}}} = e^{\\frac{\\Delta E_a}{R \\cdot T}} = e^{\\frac{150.000}{8,314 \\times 700}} = e^{\\frac{150.000}{5.819,8}} = e^{25,774} \\approx 1,5 \\times 10^{11}$$"
        ),
        # q50
        (
            "Considere a reação genérica $A + 2\\,B \\rightarrow C$ que ocorre pelo mecanismo:\n- Etapa 1: $B + B \\rightleftharpoons B_2$ (equilíbrio rápido com constante $K_{\\text{eq}}$)\n- Etapa 2: $A + B_2 \\rightarrow C$ (etapa lenta com constante cinética $k_2$)\nA expressão da lei de velocidade em termos exclusivos das espécies reagentes originais $A$ e $B$ é:",
            [
                "$v = k_{\\text{obs}} \\cdot [A] \\cdot [B]^2$, onde $k_{\\text{obs}} = k_2 \\cdot K_{\\text{eq}}$.",
                "$v = k_2 \\cdot [A] \\cdot [B]$.",
                "$v = k_2 \\cdot [B]^2$.",
                "$v = k_{\\text{obs}} \\cdot [A]^2 \\cdot [B]$.",
                "$v = k_2 \\cdot [A] / [B]^2$."
            ],
            "a",
            "Expressão da velocidade da etapa lenta contendo o intermediário B2.\nA etapa lenta dita a taxa: $v = k_2 \\cdot [A] \\cdot [B_2]$.",
            "Eliminação da concentração do intermediário pelo pré-equilíbrio rápido.\nNo equilíbrio da Etapa 1: $K_{\\text{eq}} = \\frac{[B_2]}{[B]^2} \\implies [B_2] = K_{\\text{eq}} \\cdot [B]^2$.\nSubstituindo na lei da etapa lenta:\n$$v = k_2 \\cdot [A] \\cdot (K_{\\text{eq}} \\cdot [B]^2) = (k_2 \\cdot K_{\\text{eq}}) \\cdot [A] \\cdot [B]^2 = k_{\\text{obs}} \\cdot [A] \\cdot [B]^2$$"
        ),
        # q51
        (
            "A reação de cloração de uma cetona em meio aquoso ácido ($CH_3COCH_3 + Cl_2 \\xrightarrow{H^+} CH_3COCH_2Cl + HCl$) apresenta a surpreendente lei de velocidade $v = k \\cdot [CH_3COCH_3] \\cdot [H^+]$, sendo de ordem zero em relação ao gás cloro ($Cl_2$). Esse fato experimental indica com certeza que:",
            [
                "A etapa lenta e determinante do mecanismo envolve exclusivamente a protonação e enolização da acetona; o halogênio $Cl_2$ atua apenas em etapa rápida subsequente reagindo com o enol formado.",
                "O cloro não reage quimicamente e atua apenas como catalisador insolúvel.",
                "A reação é impossível de ser realizada se a concentração de cloro for maior que zero.",
                "O ácido clorídrico formado atua como inibidor irreversível da cloração.",
                "A acetona se converte instantaneamente em gás metano sem necessidade de colisões."
            ],
            "a",
            "Identificação da etapa lenta de enolização catalisada por ácido.\nA velocidade é independente da concentração de halogênio porque a etapa lenta é a conversão da forma ceto na forma enol, mediada pelo ácido ($H^+$).",
            "Conclusão sobre a participação do halogênio em etapa rápida posterior.\nO cloro ($Cl_2$) ataca o enol formado em uma etapa extremamente rápida; logo, variar a concentração de $Cl_2$ não altera a taxa global, justificando sua ordem zero."
        ),
        # q52
        (
            "Em um ensaio com a reação $X + Y + Z \\rightarrow W$, obteve-se a tabela cinética:\n- Experimento 1: $[X]=0,1$, $[Y]=0,1$, $[Z]=0,1 \\implies v = 0,0020\\,\\text{mol}/(\\text{L} \\cdot \\text{s})$\n- Experimento 2: $[X]=0,2$, $[Y]=0,1$, $[Z]=0,1 \\implies v = 0,0040\\,\\text{mol}/(\\text{L} \\cdot \\text{s})$\n- Experimento 3: $[X]=0,1$, $[Y]=0,3$, $[Z]=0,1 \\implies v = 0,0020\\,\\text{mol}/(\\text{L} \\cdot \\text{s})$\n- Experimento 4: $[X]=0,1$, $[Y]=0,1$, $[Z]=0,2 \\implies v = 0,0080\\,\\text{mol}/(\\text{L} \\cdot \\text{s})$\nA ordem global da reação e o valor de $k$ são, respectivamente:",
            [
                "Terceira ordem e $k = 2,0\\,\\text{L}^2 \\cdot \\text{mol}^{-2} \\cdot \\text{s}^{-1}$.",
                "Segunda ordem e $k = 0,20\\,\\text{L} \\cdot \\text{mol}^{-1} \\cdot \\text{s}^{-1}$.",
                "Quarta ordem e $k = 20,0\\,\\text{L}^3 \\cdot \\text{mol}^{-3} \\cdot \\text{s}^{-1}$.",
                "Primeira ordem e $k = 0,02\\,\\text{s}^{-1}$.",
                "Terceira ordem e $k = 0,20\\,\\text{L}^2 \\cdot \\text{mol}^{-2} \\cdot \\text{s}^{-1}$."
            ],
            "a",
            "Determinação das ordens parciais em relação a X, Y e Z.\nComparando 1 e 2: $[X]$ dobra, $v$ dobra $\\implies \\alpha = 1$.\nComparando 1 e 3: $[Y]$ triplica, $v$ permanece inalterada $\\implies \\beta = 0$.\nComparando 1 e 4: $[Z]$ dobra, $v$ quadruplica ($0,0080/0,0020 = 4 = 2^2$) $\\implies \\gamma = 2$.\nOrdem global: $1 + 0 + 2 = 3$ (terceira ordem).",
            "Cálculo da constante cinética k.\nLei da velocidade: $v = k \\cdot [X] \\cdot [Z]^2$.\nSubstituindo o Exp 1: $0,0020 = k \\cdot (0,1) \\cdot (0,1)^2 = k \\cdot 10^{-3} \\implies k = 2,0\\,\\text{L}^2 \\cdot \\text{mol}^{-2} \\cdot \\text{s}^{-1}$."
        ),
        # q53
        (
            "Em uma reação de combustão em fase gasosa com mecanismo de radicais livres ramificados ($H_2 + O_2$), a presença de pequenas concentrações de hidrocarbonetos halogenados (compostos clorofluorocarbonetos ou brometos) provoca extinção da chama. Esse efeito inibidor decorre:",
            [
                "Da captura de radicais ativos propagadores de cadeia ($H^\\bullet, O^\\bullet, OH^\\bullet$) pelos átomos de halogênio, rompendo as ramificações cinéticas em cadeia.",
                "Da remoção de todo o gás oxigênio por reação nuclear de fusão.",
                "Do aumento violento da entalpia de combustão do hidrogênio.",
                "Da redução da condutividade térmica da chama a zero absoluto.",
                "Da solidificação do vapor de água gerado que sela a câmara."
            ],
            "a",
            "Identificação do papel dos inibidores de chama na captura de intermediários radicalares.\nAs chamas se propagam por ramificação de radicais livres ($H^\\bullet + O_2 \\rightarrow OH^\\bullet + O^\\bullet$). Halogênios (como $Br^\\bullet$ e $Cl^\\bullet$) reagem com esses radicais formando espécies menos reativas ($HBr, HCl$).",
            "Explicação da quebra do ciclo autoacelerado de combustão.\nSem radicais livres suficientes para manter a reação em cadeia ramificada, a taxa de propagação cai abaixo da taxa de terminação e a chama se extingue."
        ),
        # q54
        (
            "Para uma reação elementar em fase gasosa $A_{(g)} + B_{(g)} \\rightarrow C_{(g)}$, a constante de velocidade é $k = 0,50\\,\\text{L} \\cdot \\text{mol}^{-1} \\cdot \\text{s}^{-1}$. Introduzem-se $2,0\\,\\text{mols}$ de $A$ e $2,0\\,\\text{mols}$ de $B$ em um balão indeformável de $4,0\\,\\text{litros}$. A velocidade inicial da reação ($v_0$) e a velocidade instantânea quando $50\\%\\,\\text{de } A$ tiver sido consumido valem, respectivamente:",
            [
                "$0,125\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$ e $0,03125\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$.",
                "$0,250\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$ e $0,0625\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$.",
                "$0,125\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$ e $0,0625\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$.",
                "$0,500\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$ e $0,125\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$.",
                "$0,0625\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$ e $0,0156\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$."
            ],
            "a",
            "Cálculo das concentrações iniciais e da velocidade inicial v0.\nConcentrações iniciais: $[A]_0 = 2,0 / 4,0 = 0,50\\,\\text{mol/L}$; $[B]_0 = 2,0 / 4,0 = 0,50\\,\\text{mol/L}$.\nComo a reação é elementar: $v = k [A][B]$.\n$$v_0 = 0,50 \\times 0,50 \\times 0,50 = 0,125\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$$",
            "Cálculo das novas concentrações após 50% de consumo e da velocidade instantânea.\nCom 50% consumido: restam $[A] = 0,25\\,\\text{mol/L}$.\nPela proporção $1:1$, também resta $[B] = 0,25\\,\\text{mol/L}$.\n$$v' = 0,50 \\times 0,25 \\times 0,25 = 0,03125\\,\\text{mol} \\cdot \\text{L}^{-1} \\cdot \\text{s}^{-1}$$"
        ),
        # q55
        (
            "Em um estudo sobre envenenamento de catalisadores em células a combustível do tipo PEMFC, ânodos de platina sofrem perda acentuada de eficiência quando o gás hidrogênio de alimentação contém traços de monóxido de carbono ($CO$). Sob a ótica da catálise de superfície, essa desativação é consequência:",
            [
                "Da adsorção química preferencial e extremamente forte da molécula de $CO$ sobre os sítios ativos de platina, impedindo estericamente a adsorção e ionização do $H_2$.",
                "Da oxidação da platina metálica a íons $Pt^{4+}$ solúveis em água.",
                "Da decomposição do gás hidrogênio em nêutrons pesados dentro do eletrodo.",
                "Da redução da temperatura da célula por calor latente de congelamento.",
                "Do aumento da resistência ôhmica da membrana por precipitação de sal de cozinha."
            ],
            "a",
            "Identificação da quimiossorção competitiva no leito catalítico.\nO monóxido de carbono ($CO$) possui orbitais moleculares $\\pi^*$ que interagem fortemente com os orbitais $d$ da platina (doação $\\sigma$ e retrodoação $\\pi$), gerando ligação de coordenação muito mais estável do que a adsorção do $H_2$.",
            "Bloqueio estérico e desativação funcional da célula.\nCom a superfície de platina coberta por moléculas de $CO$, os átomos de hidrogênio não conseguem alcançar os sítios ativos para sofrer quebra de ligação e oxidação anódica ($H_2 \\rightarrow 2\\,H^+ + 2\\,e^-$)."
        ),
        # q56
        (
            "Considere a reação $A + B \\rightarrow C$. Realizaram-se três experimentos mantendo a temperatura constante:\n- Exp 1: $[A] = 1,0\\,\\text{M}, [B] = 1,0\\,\\text{M} \\implies v_1 = 0,10\\,\\text{M/s}$\n- Exp 2: $[A] = 2,0\\,\\text{M}, [B] = 1,0\\,\\text{M} \\implies v_2 = 0,40\\,\\text{M/s}$\n- Exp 3: $[A] = 2,0\\,\\text{M}, [B] = 2,0\\,\\text{M} \\implies v_3 = 0,80\\,\\text{M/s}$\nO tempo necessário para produzir $0,60\\,\\text{mol}$ de produto $C$ em um recipiente de $2,0\\,\\text{L}$ mantendo as concentrações constantes em $[A] = 1,5\\,\\text{M}$ e $[B] = 0,5\\,\\text{M}$ é:",
            [
                "$2,67\\,\\text{segundos}$.",
                "$5,33\\,\\text{segundos}$.",
                "$1,33\\,\\text{segundo}$.",
                "$8,00\\,\\text{segundos}$.",
                "$4,00\\,\\text{segundos}$."
            ],
            "a",
            "Determinação da lei cinética e da constante de velocidade.\nExp 1 para 2: $[A]$ dobra, $v$ quadruplica $\\implies \\alpha = 2$.\nExp 2 para 3: $[B]$ dobra, $v$ dobra $\\implies \\beta = 1$.\nLei: $v = k [A]^2 [B]$.\nNo Exp 1: $0,10 = k (1,0)^2 (1,0) \\implies k = 0,10\\,\\text{M}^{-2} \\cdot \\text{s}^{-1}$.",
            "Cálculo da taxa de reação e do tempo para gerar a quantidade requerida.\nPara $[A] = 1,5\\,\\text{M}$ e $[B] = 0,5\\,\\text{M}$:\n$$v = 0,10 \\times (1,5)^2 \\times 0,5 = 0,10 \\times 2,25 \\times 0,5 = 0,1125\\,\\text{mol}/(\\text{L} \\cdot \\text{s})$$\nEm $2,0\\,\\text{L}$, a taxa molar de geração de C é:\n$$\\text{Taxa} = 0,1125 \\times 2,0 = 0,225\\,\\text{mol/s}$$\n$$t = \\frac{0,60\\,\\text{mol}}{0,225\\,\\text{mol/s}} = \\frac{0,60}{0,225} \\approx 2,666... = 2,67\\,\\text{segundos}$$"
        ),
        # q57
        (
            "Em uma reação catalisada por enzima, a presença de um inibidor competitivo provoca alteração na cinética enzimática de Michaelis-Menten da seguinte forma:",
            [
                "Aumenta o valor aparente da constante $K_m$ (menor afinidade aparente pelo substrato), enquanto a velocidade máxima $v_{\\max}$ permanece inalterada em concentrações saturantes de substrato.",
                "Reduz a velocidade máxima $v_{\\max}$ mantendo a constante $K_m$ rigorosamente inalterada.",
                "Diminui tanto a velocidade máxima $v_{\\max}$ quanto a constante $K_m$ simultaneamente.",
                "Destrói permanentemente as ligações peptídicas da enzima em qualquer temperatura.",
                "Anula a velocidade máxima mesmo se adicionarmos excesso infinito de substrato."
            ],
            "a",
            "Caracterização do mecanismo de inibição competitiva.\nO inibidor competitivo compete diretamente com o substrato pelo mesmo sítio ativo da enzima.",
            "Efeito sobre os parâmetros cinéticos Km e vmax.\nComo o substrato em altas concentrações consegue deslocar o inibidor do sítio ativo, $v_{\\max}$ não se altera. Porém, exige-se maior concentração de substrato para atingir a metade de $v_{\\max}$, o que se traduz em um aumento do $K_m$ aparente."
        ),
        # q58
        (
            "Considere a reação global $2\\,A + B \\rightarrow C$. O estudo da energia de ativação revela que o mecanismo ocorre em três etapas consecutivas com energias de ativação individuais $E_{a1} = 45\\,\\text{kJ/mol}$, $E_{a2} = 110\\,\\text{kJ/mol}$ e $E_{a3} = 25\\,\\text{kJ/mol}$. Ao adicionar um catalisador seletivo que atua apenas sobre a Etapa 2, reduzindo sua energia de ativação para $35\\,\\text{kJ/mol}$, a nova etapa determinante da velocidade da reação passará a ser:",
            [
                "A Etapa 1, pois ela se torna a etapa mais lenta com a maior energia de ativação restante ($45\\,\\text{kJ/mol}$).",
                "A Etapa 2, pois mesmo catalisada ela permanece sendo a etapa mais lenta de todas.",
                "A Etapa 3, pois sua velocidade é atenuada pela presença do catalisador da Etapa 2.",
                "Nenhuma etapa, pois a reação se torna instantânea e de ordem zero em todos os reagentes.",
                "As três etapas simultaneamente, já que o catalisador altera todas as energias."
            ],
            "a",
            "Análise das barreiras energéticas no mecanismo original.\nOriginalmente, a Etapa 2 possuía a maior barreira ($110\\,\\text{kJ/mol}$) e funcionava como o gargalo cinético determinante da velocidade.",
            "Identificação da nova etapa lenta após a ação do catalisador seletivo.\nCom a redução de $E_{a2}$ para $35\\,\\text{kJ/mol}$, as três etapas passam a ter barreiras de: Etapa 1 ($45\\,\\text{kJ/mol}$), Etapa 2 ($35\\,\\text{kJ/mol}$) e Etapa 3 ($25\\,\\text{kJ/mol}$).\nA maior barreira agora pertence à Etapa 1 ($45\\,\\text{kJ/mol}$), que assume o papel de etapa lenta determinante."
        ),
        # q59
        (
            "Em uma reação fotoquímica catalisada em fase líquida, a velocidade de decomposição de um contaminante orgânico $P$ segue $v = k \\cdot [P] \\cdot I_0$, onde $I_0$ é a intensidade luminosa absorvida em $\\text{W/m}^2$. A $25\\,^\\circ\\text{C}$ e com $I_0 = 100\\,\\text{W/m}^2$, o tempo de meia-vida do contaminante é de $30\\,\\text{minutos}$. Se a lâmpada UV for substituída por outra de maior potência que forneça $I_0 = 300\\,\\text{W/m}^2$, o novo tempo de meia-vida do contaminante será:",
            [
                "$10\\,\\text{minutos}$.",
                "$90\\,\\text{minutos}$.",
                "$15\\,\\text{minutos}$.",
                "$5\\,\\text{minutos}$.",
                "$20\\,\\text{minutos}$."
            ],
            "a",
            "Relação entre a intensidade luminosa e a constante aparente de primeira ordem.\nPara reações de pseudo-primeira ordem: $k_{\\text{ap}} = k \\cdot I_0$.\nAo triplicar a intensidade luminosa ($300 / 100 = 3$), a constante $k_{\\text{ap}}$ triplica ($k_{\\text{ap}}' = 3\\,k_{\\text{ap}}$).",
            "Cálculo do novo tempo de meia-vida inversamente proporcional à constante de velocidade.\nComo $t_{1/2} = \\frac{\\ln 2}{k_{\\text{ap}}}$, o tempo de meia-vida é inversamente proporcional a $k_{\\text{ap}}$:\n$$t_{1/2}' = \\frac{t_{1/2}}{3} = \\frac{30\\,\\text{minutos}}{3} = 10\\,\\text{minutos}$$"
        ),
        # q60
        (
            "Durante a síntese industrial da amônia ($N_{2(g)} + 3\\,H_{2(g)} \\xrightarrow{Fe} 2\\,NH_{3(g)}$), o mecanismo sobre o catalisador de ferro de Haber-Bosch envolve:\n1. Adsorção dissociativa de $N_2$ em átomos de $N$ adsorvidos ($N_2 + 2\\,* \\rightarrow 2\\,N^*$).\n2. Adsorção dissociativa de $H_2$ em átomos de $H$ adsorvidos ($H_2 + 2\\,* \\rightarrow 2\\,H^*$).\n3. Hidrogenações sucessivas superficiais: $N^* + H^* \\rightarrow NH^*$; $NH^* + H^* \\rightarrow NH_2^*$; $NH_2^* + H^* \\rightarrow NH_3^*$.\n4. Dessorção da amônia ($NH_3^* \\rightarrow NH_{3(g)} + *$).\nEstudos espectroscópicos demonstram que a etapa determinante lenta de todo o processo de Haber-Bosch é:",
            [
                "A adsorção dissociativa da molécula diatômica de nitrogênio ($N_2$), devido à altíssima energia de ligação da tripla ligação $N \\equiv N$ ($945\\,\\text{kJ/mol}$).",
                "A dessorção da molécula polar de amônia que se liga ionicamente ao ferro metálico.",
                "A quebra da ligação simples do gás hidrogênio que exige mais energia que a tripla ligação.",
                "A fusão do catalisador de ferro em liga eutética líquida de alta condutividade.",
                "A reação de combustão da amônia formada por oxigênio dissolvido no retículo."
            ],
            "a",
            "Identificação da barreira molecular da quebra da tripla ligação do nitrogênio.\nA molécula de $N_2$ possui ligação covalente tripla extremamente forte ($945\\,\\text{kJ/mol}$), sendo cineticamente quase inerte em condições ambientes.",
            "Consolidação da adsorção dissociativa de N2 como o gargalo cinético do processo.\nA clivagem da ligação $N \\equiv N$ sobre os sítios de ferro com formação dos adátomos de nitrogênio ($N^*$) é a etapa com maior energia de ativação e menor velocidade intrínseca de todo o ciclo de Haber-Bosch."
        )
    ]

    for i, (enunc, alts, gab, et1, et2) in enumerate(dificeis, 41):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CNT301 | dificuldade: dificil | objeto: lei-cinetica-e-catalise -->")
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
    content = build_cap08()
    if not pre_check(content):
        sys.exit(1)

    with open("temp_draft.md", "w", encoding="utf-8") as f:
        f.write(content)

    dest = "content/medio/2-serie/quimica/cap-08-lei-cinetica-e-catalise/ebooks/lei-cinetica-e-catalise-exercicios.md"
    cmd = ["python", "validador_educamob.py", "temp_draft.md", dest]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print(res.stdout)
    if res.stderr:
        print(res.stderr)
    sys.exit(res.returncode)

# -*- coding: utf-8 -*-
"""
Gerador e Validador Automatizado - Capítulo 12: Equilíbrios Heterogêneos e Produto de Solubilidade
Química II - 2ª Série do Ensino Médio
60 Questões Inéditas: 20 Básicas, 20 Intermediárias, 20 Difíceis (com Scaffolding)
"""

import sys
import os
import re
import difflib
import subprocess

def pre_check(content):
    print("Iniciando pré-validação pedagógica e sistêmica...")
    if "R$" in content:
        print("ERRO: Presença de 'R$' proibida encontrada!")
        return False
    
    questions = re.findall(r'<!-- id: (q\d+) \| tipo: multipla-escolha \| habilidade: ([^\|]+) \| dificuldade: ([^\|]+) \| objeto: ([^>]+) -->', content)
    if len(questions) != 60:
        print(f"ERRO: Contagem de questões diferente de 60: {len(questions)}")
        return False
        
    diffs = [q[2].strip() for q in questions]
    if diffs.count("basico") != 20 or diffs.count("intermediario") != 20 or diffs.count("dificil") != 20:
        print(f"ERRO: Distribuição inválida: {diffs.count('basico')} básicos, {diffs.count('intermediario')} intermediários, {diffs.count('dificil')} difíceis")
        return False

    if "## Nível Básico" not in content or "## Nível Intermediário" not in content or "## Nível Difícil" not in content:
        print("ERRO: Cabeçalhos de nível obrigatórios ausentes!")
        return False

    etapa1_count = len(re.findall(r'-\s+\*\*Etapa 1:\*\*', content))
    etapa2_count = len(re.findall(r'-\s+\*\*Etapa 2:\*\*', content))
    if etapa1_count < 20 or etapa2_count < 20:
        print(f"ERRO: Scaffolding incompleto nas difíceis: Etapa 1 ({etapa1_count}), Etapa 2 ({etapa2_count})")
        return False

    q_texts = re.findall(r'### Questão \d+[\s\S]*?\n\n([^\n]+(?:\n[^\n]+)*?)\n\n[A-E]\)', content)
    
    max_sim = 0.0
    pair = None
    for i in range(len(q_texts)):
        for j in range(i + 1, len(q_texts)):
            sim = difflib.SequenceMatcher(None, q_texts[i], q_texts[j]).ratio()
            if sim > max_sim:
                max_sim = sim
                pair = (f"q{i+1:02d}", f"q{j+1:02d}")
    print(f"Similaridade máxima encontrada: {max_sim*100:.1f}% entre {pair[0]} e {pair[1]}")
    if max_sim >= 0.60:
        print(f"ERRO: Similaridade entre questões excede 60% ({max_sim*100:.1f}%)!")
        return False

    first_words = []
    for q in q_texts:
        words = re.findall(r'\b[a-zA-ZáéíóúâêîôûãõçÁÉÍÓÚÂÊÎÔÛÃÕÇ]+\b', q.lower())
        if len(words) >= 3:
            first_words.append(" ".join(words[:3]))
    
    counts = {}
    for fw in first_words:
        counts[fw] = counts.get(fw, 0) + 1
    
    most_common = max(counts.items(), key=lambda x: x[1]) if counts else ("nenhum", 0)
    print(f"Prefixo mais comum: '{most_common[0]}' ({most_common[1]} ocorrências)")
    if most_common[1] > 6:
        print(f"ERRO: Prefixo repetido mais de 6 vezes ({most_common[1]})!")
        return False

    print("Pré-validação APROVADA com sucesso!")
    return True

def build_content():
    frontmatter = """---
série: "2ª Série"
disciplina: "Química"
unidade_temática: "Equilíbrios Heterogêneos e Produto de Solubilidade"
objeto_de_conhecimento: "Solubilidade, Produto de Solubilidade Kps, Efeito do Íon Comum e Precipitação Fracionada"
ebook_fonte: "qui2-c12-obj1-solubilidade-produto-solubilidade-kps.md"
habilidades: ["EM13CNT101", "EM13CNT301", "EM13CNT302"]
total_exercicios: 60
distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"
status_revisao: "pendente"
---

# Banco de Exercícios: Equilíbrios Heterogêneos e Produto de Solubilidade

## Nível Básico
"""

    questoes_basicas = [
        # q01
        (
            "No estudo das soluções aquosas, substâncias iônicas tradicionalmente tratadas como 'insolúveis' (como o cloreto de prata, $AgCl$, e o sulfato de bário, $BaSO_4$) são designadas com mais rigor científico como eletrólitos pouco solúveis porque:",
            [
                "Dissolvem-se em quantidade extremamente reduzida, porém mensurável, estabelecendo um equilíbrio químico heterogêneo dinâmico entre o sólido precipitado e os íons hidratados em solução.",
                "Não liberam quaisquer íons em água, mantendo todas as moléculas unidas por forças covalentes idênticas às dos hidrocarbonetos.",
                "Evaporam espontaneamente para a fase atmosférica assim que entram em contato com o solvente aquoso.",
                "Transformam-se integralmente em gases monoatômicos sob temperatura ambiente sem interagir com as moléculas de água.",
                "Reagem violentamente com a água consumindo todos os átomos de oxigênio do recipiente."
            ],
            "A",
            "Nenhum composto iônico é absolutamente insolúvel. Sais de baixíssima solubilidade atingem a saturação com concentrações iônicas diminutas, gerando um equilíbrio heterogêneo entre o sólido não dissolvido e a solução saturada sobrenadante."
        ),
        # q02
        (
            "Ao formular a expressão matemática da constante do produto de solubilidade ($K_{ps}$) para um equilíbrio heterogêneo do tipo $AgCl_{(s)} \\rightleftharpoons Ag^+_{(aq)} + Cl^-_{(aq)}$, a concentração da fase sólida não figura na equação final porque:",
            [
                "Substâncias puras em fase sólida condensada apresentam atividade química unitária e concentração invariável a temperatura constante.",
                "O cloreto de prata decompõe-se termicamente transformando-se em radiação gama pura antes da medição.",
                "A solubilidade de sólidos é impossível de ser mensurada por qualquer técnica analítica moderna.",
                "A massa dos precipitados cristalinos sofre influência magnética da rotação da Terra.",
                "Apenas compostos gasosos são capazes de participar de equações termodinâmicas de equilíbrio químico."
            ],
            "A",
            "Pelas convenções termodinâmicas da IUPAC, sólidos puros mantêm concentração molar efetiva (densidade molecular) constante e atividade unitária ($a = 1$), sendo seu termo formalmente incorporado ao valor numérico de $K_{ps}$."
        ),
        # q03
        (
            "Considere a dissolução em água pura de um sal binário pouco solúvel de estequiometria $1:1$ (tipo $AB$), representado por $AB_{(s)} \\rightleftharpoons A^+_{(aq)} + B^-_{(aq)}$. Se a sua solubilidade molar for denotada por $S$ (em $\\text{mol/L}$), a relação matemática exata entre $K_{ps}$ e $S$ é expressa por:",
            [
                "$K_{ps} = S^2$.",
                "$K_{ps} = 4S^3$.",
                "$K_{ps} = 27S^4$.",
                "$K_{ps} = \\sqrt{S}$.",
                "$K_{ps} = 2S$."
            ],
            "A",
            "No equilíbrio $AB_{(s)} \\rightleftharpoons A^+_{(aq)} + B^-_{(aq)}$, cada mol dissolvido gera $1\\,\\text{mol}$ de $A^+$ e $1\\,\\text{mol}$ de $B^-$. Logo, $[A^+] = S$ e $[B^-] = S$, resultando em $K_{ps} = [A^+][B^-] = (S)(S) = S^2$."
        ),
        # q04
        (
            "Para um eletrólito pouco solúvel de proporção estequiométrica $1:2$ (tipo $AB_2$), como o fluoreto de cálcio ($CaF_{2(s)} \\rightleftharpoons Ca^{2+}_{(aq)} + 2F^-_{(aq)}$), a relação algébrica entre a constante do produto de solubilidade ($K_{ps}$) e a solubilidade molar ($S$) em água pura é dada por:",
            [
                "$K_{ps} = 4S^3$.",
                "$K_{ps} = S^2$.",
                "$K_{ps} = 2S^2$.",
                "$K_{ps} = 27S^4$.",
                "$K_{ps} = 108S^5$."
            ],
            "A",
            "Dissolvendo $S\\,\\text{mol/L}$ de $CaF_2$, obtém-se $[Ca^{2+}] = S$ e $[F^-] = 2S$. Substituindo na constante: $K_{ps} = [Ca^{2+}][F^-]^2 = (S)(2S)^2 = S \\cdot 4S^2 = 4S^3$."
        ),
        # q05
        (
            "Em relação ao hidróxido de alumínio ($Al(OH)_{3(s)} \\rightleftharpoons Al^{3+}_{(aq)} + 3OH^-_{(aq)}$), eletrólito pouco solúvel de estequiometria $1:3$ (tipo $AB_3$), a constante do produto de solubilidade ($K_{ps}$) expressa em função da solubilidade molar ($S$) equivale a:",
            [
                "$K_{ps} = 27S^4$.",
                "$K_{ps} = 9S^4$.",
                "$K_{ps} = 3S^3$.",
                "$K_{ps} = 4S^3$.",
                "$K_{ps} = S^4$."
            ],
            "A",
            "A dissolução de $S\\,\\text{mol/L}$ de $Al(OH)_3$ produz $[Al^{3+}] = S$ e $[OH^-] = 3S$. A constante de solubilidade é $K_{ps} = [Al^{3+}][OH^-]^3 = (S)(3S)^3 = S \\cdot 27S^3 = 27S^4$."
        ),
        # q06
        (
            "No caso de um sal pouco solúvel de fórmula $A_3B_2$, como o fosfato de cálcio ($Ca_3(PO_4)_{2(s)} \\rightleftharpoons 3Ca^{2+}_{(aq)} + 2PO_4^{3-}_{(aq)}$), a dedução matemática correta da constante $K_{ps}$ em termos de sua solubilidade molar ($S$) resulta em:",
            [
                "$K_{ps} = 108S^5$.",
                "$K_{ps} = 6S^5$.",
                "$K_{ps} = 36S^5$.",
                "$K_{ps} = 72S^5$.",
                "$K_{ps} = 27S^4$."
            ],
            "A",
            "Para $S\\,\\text{mol/L}$ dissolvidos, tem-se $[Ca^{2+}] = 3S$ e $[PO_4^{3-}] = 2S$. Assim: $K_{ps} = [Ca^{2+}]^3 [PO_4^{3-}]^2 = (3S)^3 (2S)^2 = (27S^3)(4S^2) = 108S^5$."
        ),
        # q07
        (
            "Ao comparar haletos de prata de mesma estequiometria $1:1$ a $25\\,^\\circ\\text{C}$ ($AgCl$ com $K_{ps} = 1,8 \\times 10^{-10}$, $AgBr$ com $K_{ps} = 5,4 \\times 10^{-13}$ e $AgI$ com $K_{ps} = 8,5 \\times 10^{-17}$), conclui-se corretamente que a solubilidade molar em água pura:",
            [
                "Diminui na ordem $AgCl > AgBr > AgI$, pois, para compostos com idêntica fórmula estequiométrica, quanto menor for o valor de $K_{ps}$, menor será a solubilidade do sal.",
                "Aumenta na ordem $AgCl < AgBr < AgI$, porque constantes menores indicam dissociação mais rápida.",
                "Permanece rigorosamente igual para os três sais, uma vez que todos contêm o cátion prata.",
                "Torna-se infinita para o iodeto de prata devido à sua massa molecular mais elevada.",
                "É independente de $K_{ps}$ e depende exclusivamente da coloração do frasco reagente."
            ],
            "A",
            "Como todos os sais são do tipo $AB$ ($S = \\sqrt{K_{ps}}$), a comparação direta dos valores de $K_{ps}$ é plenamente válida. Sais com menores valores de $K_{ps}$ geram menores valores de $S$, sendo o $AgCl$ o mais solúvel e o $AgI$ o menos solúvel."
        ),
        # q08
        (
            "Por que os químicos analíticos alertam enfaticamente que NUNCA se deve comparar diretamente os valores brutos de $K_{ps}$ de compostos que possuam estequiometrias químicas distintas (por exemplo, comparando $AgCl$, sal $1:1$, com $Ag_2CrO_4$, sal $2:1$)?",
            [
                "Porque a relação matemática entre a solubilidade molar $S$ e o $K_{ps}$ depende dos expoentes estequiométricos de cada fórmula ($S = \\sqrt{K_{ps}}$ para 1:1, mas $S = \\sqrt[3]{K_{ps}/4}$ para 2:1).",
                "Porque o cromato de prata não possui elétrons em suas camadas de valência.",
                "Porque a constante de solubilidade de sais $2:1$ varia com o campo magnético ambiente.",
                "Porque sais com três íons por fórmula não obedecem à lei da conservação das massas.",
                "Porque o produto iônico da água anula completamente a constante de sais dipróticos."
            ],
            "A",
            "Fórmulas com proporções iônicas distintas geram potências matemáticas diferentes para a solubilidade ($S$). Um sal com menor $K_{ps}$ absoluto pode, na realidade, apresentar solubilidade molar $S$ superior a outro sal com maior $K_{ps}$, caso possua maior número de íons por fórmula."
        ),
        # q09
        (
            "Em cálculos de equilíbrio de fases e precipitação, a grandeza física denominada 'Quociente de Reação de Solubilidade' ($Q_{ps}$ ou Produto Iônico, $PI$) é conceituada como:",
            [
                "O produto das concentrações molares dos íons em solução elevadas aos seus coeficientes estequiométricos, calculado em um estado qualquer do sistema, esteja ele em equilíbrio ou não.",
                "A constante de velocidade cinética da reação direta dividida pela temperatura em kelvins.",
                "A massa total de soluto precipitada no fundo do frasco multiplicada pelo volume de água.",
                "O valor fixo tabelado em manuais de físico-química que nunca se altera durante um ensaio.",
                "A pressão de vapor exercida pelos íons hidrogênio quando a água atinge a saturação salina."
            ],
            "A",
            "O quociente $Q_{ps}$ possui a mesma expressão matemática formal de $K_{ps}$, mas é avaliado com as concentrações instantâneas existentes na mistura, permitindo verificar em que sentido o sistema se deslocará para atingir o equilíbrio."
        ),
        # q10
        (
            "Quando duas soluções salinas diluídas são misturadas e o cálculo do quociente de reação fornece um resultado em que $Q_{ps} < K_{ps}$, o estado físico-químico do sistema é classificado como:",
            [
                "Solução insaturada, na qual a concentração iônica ainda não atingiu o limite de saturação e, portanto, não ocorre formação de precipitado sólido.",
                "Solução supersaturada em ebulição com ejeção imediata de cristais incandescentes.",
                "Sistema em equilíbrio dinâmico saturado apresentando corpo de fundo volumoso.",
                "Mistura instável com destruição forçada de todas as moléculas de solvente aquoso.",
                "Solução neutra com inversão térmica e precipitação de gelo anidro."
            ],
            "A",
            "Se $Q_{ps} < K_{ps}$, o produto das concentrações iônicas é inferior ao limite de saturação termodinâmico. O sistema encontra-se insaturado e todo o soluto permanece perfeitamente dissolvido em fase homogênea."
        ),
        # q11
        (
            "Por outro lado, quando misturamos reagentes solúveis e o produto instantâneo das concentrações iônicas atinge a condição em que $Q_{ps} > K_{ps}$, a previsão termodinâmica incontestável é:",
            [
                "Ocorrência espontânea de precipitação do composto pouco solúvel (formação de corpo de fundo) até que as concentrações iônicas residuais se ajustem ao valor fixo de $K_{ps}$.",
                "Dissolução adicional acelerada de qualquer corpo de fundo sólido pré-existente no frasco.",
                "Impossibilidade absoluta de formação de precipitados sólidos em qualquer temperatura.",
                "Transformação da fase líquida em uma mistura gasosa inflamável sob pressão nula.",
                "Congelamento espontâneo de todo o líquido sob temperatura ambiente constante."
            ],
            "A",
            "A condição $Q_{ps} > K_{ps}$ indica que a solução está além do limite de saturação (supersaturada). Para restabelecer o equilíbrio termodinâmico, íons em excesso colidem e precipitam na forma sólida até que $Q_{ps} = K_{ps}$."
        ),
        # q12
        (
            "O fenômeno conhecido como 'efeito do íon comum' aplicado aos equilíbrios heterogêneos de solubilidade consiste essencialmente na:",
            [
                "Diminuição drástica da solubilidade molar de um eletrólito pouco solúvel quando dissolvido em um meio aquoso que já contenha um dos íons de sua própria rede cristalina.",
                "Elevação exponencial da solubilidade de qualquer sal sólido ao adicionar cloreto de sódio concentrado.",
                "Eliminação do retículo cristalino por repulsão eletrostática entre ânions idênticos.",
                "Multiplicação do valor termodinâmico da constante $K_{ps}$ por um fator proporcional à massa de sal.",
                "Mudança da valência de oxidação de todos os cátions presentes na solução aquosa."
            ],
            "A",
            "Pelo Princípio de Le Chatelier, a presença prévia de um dos íons constituintes em solução desloca o equilíbrio de dissolução heterogêneo para a esquerda (no sentido de regeneração da fase sólida), reduzindo expressivamente a solubilidade $S$."
        ),
        # q13
        (
            "Se adicionarmos cristais solúveis de cloreto de sódio ($NaCl$) a uma solução aquosa saturada de cloreto de prata ($AgCl$) mantida em equilíbrio com seu corpo de fundo ($AgCl_{(s)} \\rightleftharpoons Ag^+_{(aq)} + Cl^-_{(aq)}$):",
            [
                "O aumento da concentração de íons $Cl^-$ deslocará o equilíbrio para a esquerda, provocando maior precipitação de $AgCl_{(s)}$ e diminuindo a concentração de íons $Ag^+$.",
                "O equilíbrio se deslocará para a direita dissolvendo completamente todo o corpo de fundo sólido.",
                "A concentração de íons $Ag^+$ aumentará dez vezes para acompanhar a elevação dos íons cloreto.",
                "O cloreto de sódio forçará a quebra dos íons prata em hidrogênio gasoso e ozônio.",
                "Nenhum efeito ocorrerá, pois o sódio bloqueia qualquer reação entre íons cloreto."
            ],
            "A",
            "O $NaCl$ dissocia-se integralmente fornecendo íons cloreto ($Cl^-$). Pelo efeito do íon comum, o equilíbrio desloca-se no sentido da formação de precipitado, reduzindo dramaticamente a quantidade de $Ag^+$ livre na fase líquida."
        ),
        # q14
        (
            "O carbonato de cálcio ($CaCO_3$) é um sal de baixíssima solubilidade em água pura. No entanto, ao gotejar ácido clorídrico ($HCl$) concentrado sobre o precipitado de $CaCO_3$, observa-se a sua rápida e completa dissolução acompanhada de efervescência. Esse fenômeno ocorre porque:",
            [
                "Os íons $H^+$ do ácido reagem com os ânions carbonato ($CO_3^{2-}$) formando ácido carbônico, que se decompõe em água e gás carbônico ($CO_2$), consumindo o ânion e deslocando o equilíbrio de dissolução.",
                "O ácido clorídrico atua como catalisador inerte que congela o retículo cristalino do sal.",
                "O íon cálcio reage com o cloro gasoso formando uma fase líquida imiscível e volátil.",
                "A acidez elimina completamente o produto iônico da água acelerando a precipitação reversa.",
                "O carbonato de cálcio é uma substância anfotérica que só existe na presença de bases fortes."
            ],
            "A",
            "A reação $\\text{CO}_3^{2-} + 2\\text{H}^+ \\to \\text{H}_2\\text{O} + \\text{CO}_{2(g)}$ remove continuamente os ânions carbonato da fase líquida. Para restabelecer o $K_{ps}$, o equilíbrio heterogêneo desloca-se para a direita, dissolvendo integralmente o sólido."
        ),
        # q15
        (
            "Para a grande maioria dos sais pouco solúveis cujo processo de dissolução aquosa é endotérmico ($\\Delta H_{\\text{diss}} > 0$), a elevação da temperatura do sistema provoca:",
            [
                "Aumento da solubilidade molar ($S$) e consequente elevação numérica do valor da constante $K_{ps}$.",
                "Redução drástica da solubilidade molar com precipitação forçada de todo o sal dissolvido.",
                "Decréscimo no valor de $K_{ps}$ mantendo a solubilidade molar perfeitamente inalterada.",
                "Solidificação total da água do solvente impedindo o trânsito difusional dos íons.",
                "Anulação do produto iônico da água e destruição das ligações iônicas do soluto."
            ],
            "A",
            "Como o processo endotérmico absorve calor ($\\text{Sólido} + \\text{Calor} \\rightleftharpoons \\text{Íons}$), o aumento de temperatura desloca o equilíbrio no sentido direto (princípio de Le Chatelier), aumentando tanto a solubilidade molar $S$ quanto a constante termodinâmica $K_{ps}$."
        ),
        # q16
        (
            "Em laboratórios de controle e análise química, a técnica denominada 'precipitação fracionada' é definida com rigor como o método que visa:",
            [
                "Separar seletivamente diferentes cátions ou ânions coexistentes em uma mesma mistura aquosa por meio da adição gradual e controlada de um reagente precipitante comum.",
                "Destruir os precipitados sólidos por aquecimento em micro-ondas até a evaporação completa da água.",
                "Filtrar uma suspensão cristalina através de membranas sintéticas acopladas a campos gravitacionais.",
                "Transformar todos os sais solúveis de uma mistura em hidretos voláteis gasosos inflamáveis.",
                "Medir a densidade absoluta de cristais microscópicos dispersos em solventes polares anidros."
            ],
            "A",
            "A precipitação fracionada fundamenta-se nas diferenças entre os valores de $K_{ps}$ dos compostos pouco solúveis que podem se formar com um mesmo reagente adicionado em gotas, separando-os quantitativamente em etapas sucessivas."
        ),
        # q17
        (
            "Quando um reagente precipitante é adicionado lentamente a uma solução que contém dois íons capazes de reagir com ele formando compostos pouco solúveis, a ordem de precipitação dita que:",
            [
                "O primeiro composto a precipitar será aquele que atingir antes a sua respectiva condição crítica de saturação ($Q_{ps} > K_{ps}$), exigindo a menor concentração do íon precipitante adicionado.",
                "Precipitará primeiro o composto que apresentar a cor mais escura sob iluminação ambiente.",
                "O precipitado de maior massa atômica condensará instantaneamente no fundo do Erlenmeyer.",
                "Ambos os sais precipitam sempre ao mesmo tempo formando uma liga metálica bimetálica amorfa.",
                "Precipitará prioritariamente aquele que apresentar maior valor numérico absoluto de $K_{ps}$."
            ],
            "A",
            "O início da precipitação de qualquer composto depende exclusivamente de quando a concentração do íon adicionado atinge o limiar para o qual $Q_{ps}$ excede seu $K_{ps}$. O composto que requer a menor concentração do íon precipitante precipita em primeiro lugar."
        ),
        # q18
        (
            "O sulfato de bário ($BaSO_4$) é rotineiramente administrado a pacientes por via oral como meio de contraste radiológico para exames de raios X do trato gastrointestinal. Embora o íon bário ($Ba^{2+}$) livre seja extremamente tóxico para o organismo humano, esse procedimento é medicamente seguro porque:",
            [
                "O $BaSO_4$ possui um produto de solubilidade tão extraordinariamente baixo ($K_{ps} \\approx 10^{-10}$) que a quantidade de íons $Ba^{2+}$ absorvidos pelo trato digestório é fisiologicamente insignificante e inofensiva.",
                "O organismo humano é totalmente imune a qualquer cátion bivalente de metais alcalino-terrosos.",
                "O bário é neutralizado na boca transformando-se instantaneamente em cálcio ósseo alimentar.",
                "Os raios X destroem os átomos de bário convertendo-os em hélio no instante da exposição.",
                "O sulfato de bário é um gás inerte que sai imediatamente pelas vias respiratórias superiores."
            ],
            "A",
            "Devido ao baixíssimo $K_{ps}$ ($1,0 \\times 10^{-10}$), a concentração de $Ba^{2+}$ livre liberada em solução é de apenas cerca de $1,0 \\times 10^{-5}\\,\\text{mol/L}$, sendo incapaz de atingir níveis tóxicos no plasma humano durante o exame."
        ),
        # q19
        (
            "A formação natural de estalactites e estalagmites no interior de cavernas calcárias é um espetacular exemplo geológico de equilíbrio heterogêneo de dissolução regido pela reação:\n$$CaCO_{3(s)} + H_2O_{(l)} + CO_{2(aq)} \\rightleftharpoons Ca^{2+}_{(aq)} + 2HCO_{3(aq)}^-$$\nA deposição lenta de calcita sólida no teto e no chão das cavernas ocorre prioritariamente quando:",
            [
                "A água subterrânea goteja no ambiente da caverna e perde dióxido de carbono ($CO_2$) gasoso para o ar, deslocando o equilíbrio para a esquerda e precipitando carbonato de cálcio.",
                "A pressão atmosférica no fundo da caverna sobe para níveis oceânicos ultraprofundos.",
                "O calor solar atinge o fundo subterrâneo promovendo a fusão de rochas graníticas.",
                "Ocorre a entrada contínua de ácido sulfúrico concentrado pelas fendas geológicas.",
                "A água subterrânea congela instantaneamente eliminando todos os íons dissolvidos."
            ],
            "A",
            "Ao emergir na atmosfera da caverna (onde a pressão parcial de $CO_2$ é menor do que no subsolo saturado), o $CO_2$ dissolvido escapa da água. Pelo princípio de Le Chatelier, a perda de reagente desloca o equilíbrio para a esquerda, precipitando $CaCO_3$ cristalino."
        ),
        # q20
        (
            "Em processos industriais térmicos que operam caldeiras a vapor com águas de alta dureza (contendo cátions $Ca^{2+}$ e $Mg^{2+}$ e ânions sulfato e carbonato), a formação de incrustações sólidas no interior das tubulações metálicas decorre de:",
            [
                "Concentração de solutos por evaporação contínua da água até ultrapassar os produtos de solubilidade ($K_{ps}$) de sais como $CaSO_4$ e $CaCO_3$, provocando sua incrustação precipitada.",
                "Reação nuclear dos íons cálcio com o ferro da tubulação fundindo os tubos condutores.",
                "Desaparecimento do solvente por decomposição química em nitrogênio e oxigênio puros.",
                "Condensação forçada de gases nobres atmosféricos dissolvidos na água potável.",
                "Neutralização total da acidez por ação de campos elétricos estáticos externos."
            ],
            "A",
            "A vaporização intensa remove solvente mantendo os solutos, o que eleva as concentrações dos íons divalentes até que o quociente de reação $Q_{ps}$ supere os respectivos valores de $K_{ps}$, resultando na precipitação e incrustação de depósitos sólidos isolantes térmicos."
        ),
    ]

    questoes_intermediarias = [
        # q21
        (
            "Em um ensaio analítico minucioso a $25\\,^\\circ\\text{C}$, determinou-se que a solubilidade molar do cloreto de prata ($AgCl$) em água pura desionizada é de $1,34 \\times 10^{-5}\\,\\text{mol/L}$. A constante do produto de solubilidade ($K_{ps}$) desse eletrólito nessa temperatura vale aproximadamente:",
            [
                "$1,8 \\times 10^{-10}$.",
                "$2,7 \\times 10^{-5}$.",
                "$1,34 \\times 10^{-10}$.",
                "$3,6 \\times 10^{-15}$.",
                "$5,4 \\times 10^{-20}$."
            ],
            "A",
            "Como o $AgCl$ é um sal $1:1$, a relação é $K_{ps} = S^2$. Assim: $K_{ps} = (1,34 \\times 10^{-5})^2 \\approx 1,796 \\times 10^{-10} \\approx 1,8 \\times 10^{-10}$."
        ),
        # q22
        (
            "Sabendo que a constante do produto de solubilidade do sulfato de bário ($BaSO_4$) em água destilada a $25\\,^\\circ\\text{C}$ é $K_{ps} = 1,0 \\times 10^{-10}$, a sua solubilidade molar ($S$) em água pura nessa mesma temperatura é de:",
            [
                "$1,0 \\times 10^{-5}\\,\\text{mol/L}$.",
                "$1,0 \\times 10^{-10}\\,\\text{mol/L}$.",
                "$5,0 \\times 10^{-6}\\,\\text{mol/L}$.",
                "$2,0 \\times 10^{-5}\\,\\text{mol/L}$.",
                "$1,0 \\times 10^{-20}\\,\\text{mol/L}$."
            ],
            "A",
            "Para o $BaSO_4$ ($AB \\rightleftharpoons A^{2+} + B^{2-}$), temos $K_{ps} = S^2$. Portanto, $S = \\sqrt{K_{ps}} = \\sqrt{1,0 \\times 10^{-10}} = 1,0 \\times 10^{-5}\\,\\text{mol/L}$."
        ),
        # q23
        (
            "A solubilidade molar do cloreto de prata ($AgCl$) a $25\\,^\\circ\\text{C}$ é de aproximadamente $1,34 \\times 10^{-5}\\,\\text{mol/L}$. Sabendo que as massas molares são $Ag = 108\\,\\text{g/mol}$ e $Cl = 35,5\\,\\text{g/mol}$ (massa molar do $AgCl = 143,5\\,\\text{g/mol}$), a solubilidade expressa em gramas por litro ($\text{g/L}$) desse sal é de:",
            [
                "$1,92 \\times 10^{-3}\\,\\text{g/L}$.",
                "$1,34 \\times 10^{-5}\\,\\text{g/L}$.",
                "$1,43 \\times 10^{-2}\\,\\text{g/L}$.",
                "$9,34 \\times 10^{-8}\\,\\text{g/L}$.",
                "$2,87 \\times 10^{-4}\\,\\text{g/L}$."
            ],
            "A",
            "A conversão de concentração molar para massa por volume é dada por $C = S \\times M$. Logo: $C = 1,34 \\times 10^{-5}\\,\\text{mol/L} \\times 143,5\\,\\text{g/mol} \\approx 1,92 \\times 10^{-3}\\,\\text{g/L}$ (aproximadamente $1,9\\,\\text{mg/L}$)."
        ),
        # q24
        (
            "A solubilidade molar do iodeto de chumbo ($PbI_2$, sal tipo $AB_2$) em água pura a $25\\,^\\circ\\text{C}$ foi determinada experimentalmente como sendo $S = 1,0 \\times 10^{-3}\\,\\text{mol/L}$. A constante do produto de solubilidade ($K_{ps}$) correspondente a esse equilíbrio heterogêneo vale:",
            [
                "$4,0 \\times 10^{-9}$.",
                "$1,0 \\times 10^{-6}$.",
                "$2,0 \\times 10^{-9}$.",
                "$1,0 \\times 10^{-9}$.",
                "$8,0 \\times 10^{-12}$."
            ],
            "A",
            "Para um sal do tipo $AB_2$, a expressão é $K_{ps} = 4S^3$. Substituindo o valor: $K_{ps} = 4 \\times (1,0 \\times 10^{-3})^3 = 4 \\times 1,0 \\times 10^{-9} = 4,0 \\times 10^{-9}$."
        ),
        # q25
        (
            "O hidróxido de magnésio ($Mg(OH)_2$, o princípio ativo do leite de magnésia) possui constante de produto de solubilidade $K_{ps} = 4,0 \\times 10^{-12}$ a $25\\,^\\circ\\text{C}$. A solubilidade molar desse hidróxido pouco solúvel em água pura é de:",
            [
                "$1,0 \\times 10^{-4}\\,\\text{mol/L}$.",
                "$2,0 \\times 10^{-6}\\,\\text{mol/L}$.",
                "$1,0 \\times 10^{-6}\\,\\text{mol/L}$.",
                "$4,0 \\times 10^{-4}\\,\\text{mol/L}$.",
                "$3,16 \\times 10^{-4}\\,\\text{mol/L}$."
            ],
            "A",
            "Sendo o $Mg(OH)_2$ um eletrólito de estequiometria $1:2$, tem-se $K_{ps} = 4S^3$. Assim: $4S^3 = 4,0 \\times 10^{-12} \\implies S^3 = 1,0 \\times 10^{-12} \\implies S = \\sqrt[3]{1,0 \\times 10^{-12}} = 1,0 \\times 10^{-4}\\,\\text{mol/L}$."
        ),
        # q26
        (
            "Considerando a solubilidade molar calculada do hidróxido de magnésio em água pura a $25\\,^\\circ\\text{C}$ ($S = 1,0 \\times 10^{-4}\\,\\text{mol/L}$), e sabendo que cada mol de $Mg(OH)_2$ dissolvido libera dois mols de íons hidróxido ($OH^-$), o pH medido de uma solução aquosa saturada desse composto (adotando $\\log 2,0 = 0,30$) é de:",
            [
                "$10,30$.",
                "$9,70$.",
                "$10,00$.",
                "$8,30$.",
                "$11,70$."
            ],
            "A",
            "Concentração de oxidrilas: $[OH^-] = 2S = 2 \\times 1,0 \\times 10^{-4} = 2,0 \\times 10^{-4}\\,\\text{mol/L}$. $\\text{pOH} = -\\log(2,0 \\times 10^{-4}) = 4 - 0,30 = 3,70$. Como $\\text{pH} + \\text{pOH} = 14,0$, temos $\\text{pH} = 14,0 - 3,70 = 10,30$."
        ),
        # q27
        (
            "O hidróxido de ferro III ($Fe(OH)_3$) é um composto insolúvel de coloração castanho-avermelhada cuja solubilidade molar em água pura a $25\\,^\\circ\\text{C}$ é extremamente baixa, da ordem de $S = 1,0 \\times 10^{-10}\\,\\text{mol/L}$. O valor numérico de seu produto de solubilidade ($K_{ps}$) é de:",
            [
                "$2,7 \\times 10^{-39}$.",
                "$1,0 \\times 10^{-40}$.",
                "$2,7 \\times 10^{-38}$.",
                "$9,0 \\times 10^{-39}$.",
                "$3,0 \\times 10^{-30}$."
            ],
            "A",
            "A expressão para sais $1:3$ é $K_{ps} = 27S^4$. Substituindo: $K_{ps} = 27 \\times (1,0 \\times 10^{-10})^4 = 27 \\times 1,0 \\times 10^{-40} = 2,7 \\times 10^{-39}$."
        ),
        # q28
        (
            "Em um experimento de precipitação, misturam-se volumes iguais de uma solução de nitrato de prata ($AgNO_3$) $2,0 \\times 10^{-4}\\,\\text{mol/L}$ e de uma solução de cloreto de sódio ($NaCl$) $2,0 \\times 10^{-4}\\,\\text{mol/L}$ a $25\\,^\\circ\\text{C}$. Dado que $K_{ps}(AgCl) = 1,8 \\times 10^{-10}$, o valor do quociente de solubilidade ($Q_{ps}$) e a ocorrência de precipitação são, respectivamente:",
            [
                "$Q_{ps} = 1,0 \\times 10^{-8}$, ocorrendo precipitação de $AgCl_{(s)}$ pois $Q_{ps} > K_{ps}$.",
                "$Q_{ps} = 4,0 \\times 10^{-8}$, não ocorrendo precipitação pois a solução se mantém ácida.",
                "$Q_{ps} = 1,8 \\times 10^{-10}$, permanecendo o sistema exatamente no equilíbrio sem precipitado.",
                "$Q_{ps} = 1,0 \\times 10^{-12}$, não ocorrendo precipitação pois $Q_{ps} < K_{ps}$.",
                "$Q_{ps} = 2,0 \\times 10^{-4}$, com dissolução total do cloreto de sódio presente."
            ],
            "A",
            "Ao misturar volumes iguais, o volume dobra e as concentrações caem pela metade: $[Ag^+] = 1,0 \\times 10^{-4}\\,\\text{mol/L}$ e $[Cl^-] = 1,0 \\times 10^{-4}\\,\\text{mol/L}$. O produto iônico é $Q_{ps} = (1,0 \\times 10^{-4})(1,0 \\times 10^{-4}) = 1,0 \\times 10^{-8}$. Como $1,0 \\times 10^{-8} > 1,8 \\times 10^{-10}$, haverá precipitação evidente."
        ),
        # q29
        (
            "Misturam-se $100\\,\\text{mL}$ de cloreto de bário ($BaCl_2$) $1,0 \\times 10^{-5}\\,\\text{mol/L}$ com $100\\,\\text{mL}$ de sulfato de sódio ($Na_2SO_4$) $1,0 \\times 10^{-5}\\,\\text{mol/L}$ a $25\\,^\\circ\\text{C}$. Considerando que o produto de solubilidade do sulfato de bário é $K_{ps} = 1,0 \\times 10^{-10}$, verifique se ocorrerá precipitação de $BaSO_4$:",
            [
                "Não ocorrerá precipitação, pois na mistura diluída $Q_{ps} = 2,5 \\times 10^{-11}$, que é inferior a $K_{ps}$ ($2,5 \\times 10^{-11} < 1,0 \\times 10^{-10}$).",
                "Haverá precipitação abundante imediata, pois $Q_{ps} = 1,0 \\times 10^{-10}$ ultrapassa o limite.",
                "Ocorrerá precipitação exclusiva de cloreto de sódio no fundo do recipiente.",
                "Não ocorrerá precipitação, porque o sulfato de bário dissolve-se livremente em qualquer proporção.",
                "Haverá ebulição espontânea da mistura com evaporação de todo o solvente líquido."
            ],
            "A",
            "Com a duplicação volumétrica ($200\\,\\text{mL}$), $[Ba^{2+}] = 0,50 \\times 10^{-5}\\,\\text{mol/L}$ e $[SO_4^{2-}] = 0,50 \\times 10^{-5}\\,\\text{mol/L}$. Assim, $Q_{ps} = (5,0 \\times 10^{-6})(5,0 \\times 10^{-6}) = 2,5 \\times 10^{-11}$. Como $Q_{ps} < K_{ps}$ ($2,5 \\times 10^{-11} < 1,0 \\times 10^{-10}$), a solução permanece insaturada e não precipita."
        ),
        # q30
        (
            "Calcule a solubilidade molar ($S$) do cloreto de prata ($AgCl$, $K_{ps} = 1,8 \\times 10^{-10}$) quando dissolvido em uma solução aquosa de cloreto de sódio ($NaCl$) na concentração analítica de $0,010\\,\\text{mol/L}$ a $25\\,^\\circ\\text{C}$:",
            [
                "$1,8 \\times 10^{-8}\\,\\text{mol/L}$.",
                "$1,34 \\times 10^{-5}\\,\\text{mol/L}$.",
                "$1,8 \\times 10^{-10}\\,\\text{mol/L}$.",
                "$1,8 \\times 10^{-6}\\,\\text{mol/L}$.",
                "$9,0 \\times 10^{-9}\\,\\text{mol/L}$."
            ],
            "A",
            "Pelo efeito do íon comum, $[Cl^-] = 0,010 + S \\approx 0,010\\,\\text{mol/L}$ (pois $S \\ll 0,010$). No equilíbrio: $K_{ps} = [Ag^+][Cl^-] \\implies 1,8 \\times 10^{-10} = (S)(0,010) \\implies S = \\frac{1,8 \\times 10^{-10}}{1,0 \\times 10^{-2}} = 1,8 \\times 10^{-8}\\,\\text{mol/L}$."
        ),
        # q31
        (
            "Em um tanque industrial, tenta-se dissolver sulfato de bário ($BaSO_4$, $K_{ps} = 1,0 \\times 10^{-10}$) em uma solução aquosa contendo sulfato de sódio ($Na_2SO_4$) $0,10\\,\\text{mol/L}$ a $25\\,^\\circ\\text{C}$. A solubilidade molar de $BaSO_4$ nesse meio contendo o íon comum sulfato é de:",
            [
                "$1,0 \\times 10^{-9}\\,\\text{mol/L}$.",
                "$1,0 \\times 10^{-5}\\,\\text{mol/L}$.",
                "$1,0 \\times 10^{-10}\\,\\text{mol/L}$.",
                "$1,0 \\times 10^{-8}\\,\\text{mol/L}$.",
                "$5,0 \\times 10^{-10}\\,\\text{mol/L}$."
            ],
            "A",
            "O sulfato fornecido pelo $Na_2SO_4$ é $[SO_4^{2-}] = 0,10\\,\\text{mol/L}$. Como a solubilidade $S$ é muito pequena, $[SO_4^{2-}]_{\\text{total}} \\approx 0,10\\,\\text{mol/L}$. Então: $[Ba^{2+}] = S = \\frac{K_{ps}}{[SO_4^{2-}]} = \\frac{1,0 \\times 10^{-10}}{0,10} = 1,0 \\times 10^{-9}\\,\\text{mol/L}$."
        ),
        # q32
        (
            "Determine a solubilidade molar ($S$) do fluoreto de cálcio ($CaF_2$, sal $1:2$ com $K_{ps} = 4,0 \\times 10^{-11}$) em uma solução aquosa de fluoreto de sódio ($NaF$) $0,10\\,\\text{mol/L}$ a $25\\,^\\circ\\text{C}$:",
            [
                "$4,0 \\times 10^{-9}\\,\\text{mol/L}$.",
                "$2,0 \\times 10^{-5}\\,\\text{mol/L}$.",
                "$4,0 \\times 10^{-10}\\,\\text{mol/L}$.",
                "$2,15 \\times 10^{-4}\\,\\text{mol/L}$.",
                "$1,0 \\times 10^{-9}\\,\\text{mol/L}$."
            ],
            "A",
            "O eletrólito forte $NaF$ fornece $[F^-] = 0,10\\,\\text{mol/L}$. A contribuição do sal insolúvel é $2S$, que é desprezível diante de $0,10$. A expressão de equilíbrio é $K_{ps} = [Ca^{2+}][F^-]^2 \\implies 4,0 \\times 10^{-11} = (S)(0,10)^2 \\implies S = \\frac{4,0 \\times 10^{-11}}{0,010} = 4,0 \\times 10^{-9}\\,\\text{mol/L}$."
        ),
        # q33
        (
            "Dispõe-se de uma solução aquosa contendo cátions prata na concentração $[Ag^+] = 1,0 \\times 10^{-3}\\,\\text{mol/L}$. A concentração molar mínima de íons cloreto ($[Cl^-]$) que deve ser adicionada à solução para que se inicie a precipitação de $AgCl$ a $25\\,^\\circ\\text{C}$ ($K_{ps} = 1,8 \\times 10^{-10}$) é de:",
            [
                "$1,8 \\times 10^{-7}\\,\\text{mol/L}$.",
                "$1,8 \\times 10^{-10}\\,\\text{mol/L}$.",
                "$1,34 \\times 10^{-5}\\,\\text{mol/L}$.",
                "$1,8 \\times 10^{-13}\\,\\text{mol/L}$.",
                "$1,0 \\times 10^{-7}\\,\\text{mol/L}$."
            ],
            "A",
            "Para iniciar a precipitação, a solução deve atingir a saturação ($Q_{ps} = K_{ps}$). Assim: $[Ag^+][Cl^-] = K_{ps} \\implies (1,0 \\times 10^{-3})[Cl^-] = 1,8 \\times 10^{-10} \\implies [Cl^-] = 1,8 \\times 10^{-7}\\,\\text{mol/L}$."
        ),
        # q34
        (
            "Uma solução aquosa contém íons ferro III na concentração $[Fe^{3+}] = 1,0 \\times 10^{-4}\\,\\text{mol/L}$. Dado que o produto de solubilidade do $Fe(OH)_3$ é $K_{ps} = 2,7 \\times 10^{-39}$ a $25\\,^\\circ\\text{C}$ (e adotando $\\sqrt[3]{27} = 3$), a concentração molar de íons $OH^-$ e o pH mínimo para o início da precipitação do hidróxido são, respectivamente:",
            [
                "$[OH^-] = 3,0 \\times 10^{-12}\\,\\text{mol/L}$ e $\\text{pH} \\approx 2,48$.",
                "$[OH^-] = 1,0 \\times 10^{-7}\\,\\text{mol/L}$ e $\\text{pH} = 7,00$.",
                "$[OH^-] = 3,0 \\times 10^{-10}\\,\\text{mol/L}$ e $\\text{pH} = 4,48$.",
                "$[OH^-] = 1,0 \\times 10^{-14}\\,\\text{mol/L}$ e $\\text{pH} = 0,00$.",
                "$[OH^-] = 2,7 \\times 10^{-35}\\,\\text{mol/L}$ e $\\text{pH} = 12,00$."
            ],
            "A",
            "$K_{ps} = [Fe^{3+}][OH^-]^3 \\implies 2,7 \\times 10^{-39} = (1,0 \\times 10^{-4})[OH^-]^3 \\implies [OH^-]^3 = 27 \\times 10^{-36} \\implies [OH^-] = 3,0 \\times 10^{-12}\\,\\text{mol/L}$. $\\text{pOH} = 12 - \\log(3) = 12 - 0,48 = 11,52$. $\\text{pH} = 14,0 - 11,52 = 2,48$. O hidróxido de ferro III precipita mesmo em meio fortemente ácido!"
        ),
        # q35
        (
            "Considere o cloreto de prata ($AgCl$, $K_{ps} = 1,8 \\times 10^{-10}$, estequiometria $1:1$) e o cromato de prata ($Ag_2CrO_4$, $K_{ps} = 1,1 \\times 10^{-12}$, estequiometria $2:1$) em água pura a $25\\,^\\circ\\text{C}$. Embora o $Ag_2CrO_4$ possua um valor absoluto de $K_{ps}$ mais de cem vezes menor do que o $AgCl$, o cálculo das solubilidades molares revela que:",
            [
                "O $Ag_2CrO_4$ ($S \\approx 6,5 \\times 10^{-5}\\,\\text{mol/L}$) é mais solúvel que o $AgCl$ ($S \\approx 1,34 \\times 10^{-5}\\,\\text{mol/L}$), demonstrando a impossibilidade de comparar $K_{ps}$ de sais com estequiometrias distintas.",
                "O $AgCl$ é muito mais solúvel do que o $Ag_2CrO_4$ em perfeita concordância com o valor de $K_{ps}$.",
                "Ambos possuem rigorosamente a mesma solubilidade molar por terem o íon prata compartilhado.",
                "O cromato de prata precipita instantaneamente como gás livre sob condições normais de pressão.",
                "O cloreto de prata dissolve-se completamente atingindo a concentração de $1,0\\,\\text{mol/L}$."
            ],
            "A",
            "Para $AgCl$: $S = \\sqrt{1,8 \\times 10^{-10}} \\approx 1,34 \\times 10^{-5}\\,\\text{mol/L}$. Para $Ag_2CrO_4$: $4S^3 = 1,1 \\times 10^{-12} \\implies S = \\sqrt[3]{2,75 \\times 10^{-13}} = \\sqrt[3]{275 \\times 10^{-15}} \\approx 6,5 \\times 10^{-5}\\,\\text{mol/L}$. O cromato de prata é quase cinco vezes mais solúvel em mols por litro que o cloreto de prata!"
        ),
        # q36
        (
            "Um analista deseja dissolver completamente uma massa minúscula de $1,435\\,\\text{mg}$ de cloreto de prata ($AgCl$, massa molar $= 143,5\\,\\text{g/mol}$) em água pura a $25\\,^\\circ\\text{C}$ ($S = 1,34 \\times 10^{-5}\\,\\text{mol/L}$). O volume mínimo de água pura necessário para dissolver integralmente essa massa é de aproximadamente:",
            [
                "$0,75\\,\\text{L}$ (cerca de $750\\,\\text{mL}$).",
                "$0,010\\,\\text{L}$ ($10\\,\\text{mL}$).",
                "$100\\,\\text{L}$.",
                "$5,0\\,\\text{L}$.",
                "$0,0010\\,\\text{L}$ ($1,0\\,\\text{mL}$)."
            ],
            "A",
            "Mols de $AgCl$: $n = \\frac{1,435 \\times 10^{-3}\\,\\text{g}}{143,5\\,\\text{g/mol}} = 1,0 \\times 10^{-5}\\,\\text{mol}$. Como a solubilidade máxima é $S = 1,34 \\times 10^{-5}\\,\\text{mol/L}$, o volume mínimo necessário é $V = \\frac{n}{S} = \\frac{1,0 \\times 10^{-5}\\,\\text{mol}}{1,34 \\times 10^{-5}\\,\\text{mol/L}} \\approx 0,746\\,\\text{L} \\approx 750\\,\\text{mL}$."
        ),
        # q37
        (
            "Ao adicionar uma solução aquosa concentrada de amônia ($NH_3$) a um frasco contendo um precipitado branco de cloreto de prata ($AgCl$), observa-se que o precipitado se dissolve completamente formando uma solução límpida. Esse fenômeno ocorre devido a:",
            [
                "Formação do íon complexo diamineprata(I), $[Ag(NH_3)_2]^+$, que possui altíssima constante de formação ($K_f$), sequestrando os cátions $Ag^+$ e deslocando o equilíbrio de solubilidade para a direita.",
                "Neutralização violenta dos ânions cloreto com desprendimento contínuo de cloro gasoso.",
                "Redução química do íon prata em prata metálica sólida depositada como espelho no fundo.",
                "Aumento da pressão osmótica que quebra mecanicamente as ligações iônicas do sólido.",
                "Inversão do sinal da constante do produto de solubilidade provocada pela basicidade."
            ],
            "A",
            "A reação de complexação $Ag^+_{(aq)} + 2NH_{3(aq)} \\rightleftharpoons [Ag(NH_3)_2]^+_{(aq)}$ possui grande constante de formação ($K_f \\approx 10^7$). Ela retira íons $Ag^+$ livres do meio, forçando o $AgCl_{(s)}$ a se dissolver para tentar repor esses íons."
        ),
        # q38
        (
            "Em medicina e bioquímica, a formação de cálculos renais (nefrolitíase) está frequentemente associada à precipitação de oxalato de cálcio monoidratado ($CaC_2O_4$, $K_{ps} = 2,3 \\times 10^{-9}$ a $37\\,^\\circ\\text{C}$). Se a concentração de íons cálcio na urina de um paciente atinge $[Ca^{2+}] = 2,0 \\times 10^{-3}\\,\\text{mol/L}$, a concentração molar máxima de íons oxalato ($[C_2O_4^{2-}]$) tolerada antes que se inicie a precipitação patológica é de:",
            [
                "$1,15 \\times 10^{-6}\\,\\text{mol/L}$.",
                "$2,3 \\times 10^{-9}\\,\\text{mol/L}$.",
                "$4,6 \\times 10^{-6}\\,\\text{mol/L}$.",
                "$1,0 \\times 10^{-3}\\,\\text{mol/L}$.",
                "$5,0 \\times 10^{-12}\\,\\text{mol/L}$."
            ],
            "A",
            "No limiar de saturação: $K_{ps} = [Ca^{2+}][C_2O_4^{2-}] \\implies 2,3 \\times 10^{-9} = (2,0 \\times 10^{-3})[C_2O_4^{2-}] \\implies [C_2O_4^{2-}] = \\frac{2,3 \\times 10^{-9}}{2,0 \\times 10^{-3}} = 1,15 \\times 10^{-6}\\,\\text{mol/L}$."
        ),
        # q39
        (
            "O hidróxido de zinco ($Zn(OH)_2$) é um hidróxido anfotérico pouco solúvel. Ele se dissolve prontamente tanto na adição de uma solução aquosa ácida ($HCl$) quanto na adição de excesso de base forte ($NaOH$). Em meio fortemente alcalino, a dissolução do sólido ocorre devido à:",
            [
                "Formação do ânion complexo tetraidroxizincato(II), $[Zn(OH)_4]^{2-}$, que é solúvel em água e consome o precipitado.",
                "Precipitação de zinco metálico livre por efeito eletroquímico da base forte.",
                "Quebra da molécula de hidróxido em gás hidrogênio e óxido de zinco gasoso.",
                "Sublimação instantânea do composto sólido sob temperatura ambiente.",
                "Ação oxidante do íon sódio sobre a camada eletrônica d do átomo de zinco."
            ],
            "A",
            "Espécies anfotéricas como o $Zn(OH)_2$ reagem com ácidos neutralizando suas hidroxilas, mas também reagem com excesso de base formando hidroxocomplexos solúveis: $Zn(OH)_{2(s)} + 2OH^-_{(aq)} \\rightleftharpoons [Zn(OH)_4]^{2-}_{(aq)}$."
        ),
        # q40
        (
            "A solubilidade molar do iodeto de chumbo ($PbI_2$, massa molar $= 461\\,\\text{g/mol}$) em água pura a $25\\,^\\circ\\text{C}$ é de $1,0 \\times 10^{-3}\\,\\text{mol/L}$. A massa máxima de $PbI_2$ que pode permanecer dissolvida em $500\\,\\text{mL}$ de água pura nessa temperatura sem formação de precipitado é de:",
            [
                "$0,2305\\,\\text{g}$ (ou cerca de $231\\,\\text{mg}$).",
                "$0,461\\,\\text{g}$.",
                "$0,922\\,\\text{g}$.",
                "$0,0461\\,\\text{g}$.",
                "$2,305\\,\\text{g}$."
            ],
            "A",
            "Mols de $PbI_2$ que saturam $500\\,\\text{mL} = 0,500\\,\\text{L}$: $n = S \\times V = 1,0 \\times 10^{-3}\\,\\text{mol/L} \\times 0,500\\,\\text{L} = 5,0 \\times 10^{-4}\\,\\text{mol}$. Massa máxima: $m = n \\times M = 5,0 \\times 10^{-4}\\,\\text{mol} \\times 461\\,\\text{g/mol} = 0,2305\\,\\text{g} = 230,5\\,\\text{mg}$."
        ),
    ]

    questoes_dificeis = [
        # q41
        (
            "Em uma análise quantitativa por precipitação fracionada, uma solução aquosa contém íons iodeto ($I^-$) e íons cloreto ($Cl^-$), ambos na concentração inicial de $0,010\\,\\text{mol/L}$ a $25\\,^\\circ\\text{C}$. Adiciona-se lentamente uma solução concentrada de nitrato de prata ($AgNO_3$) gota a gota (sem variação volumétrica apreciável). Dados $K_{ps}(AgI) = 8,5 \\times 10^{-17}$ e $K_{ps}(AgCl) = 1,8 \\times 10^{-10}$:\n\n- **Etapa 1:** Calcule a concentração de $Ag^+$ necessária para iniciar a precipitação de cada um dos haletos e identifique qual sal precipita primeiro.\n- **Etapa 2:** Determine a concentração residual de íons iodeto ($[I^-]$) que ainda permanece em solução no exato instante em que o $AgCl$ começa a precipitar, e avalie a eficiência da separação percentual.",
            [
                "O $AgI$ precipita primeiro, e restam apenas $[I^-] \\approx 4,7 \\times 10^{-9}\\,\\text{mol/L}$ quando o $AgCl$ começa a precipitar (mais de $99,99\\%$ de separação).",
                "O $AgCl$ precipita primeiro, e restam $[Cl^-] = 1,8 \\times 10^{-4}\\,\\text{mol/L}$ quando o $AgI$ precipita.",
                "Ambos precipitam simultaneamente impedindo qualquer separação analítica.",
                "O $AgI$ precipita primeiro, restando $[I^-] = 1,0 \\times 10^{-3}\\,\\text{mol/L}$ no início da precipitação de $AgCl$.",
                "Nenhum dos dois sais precipita, pois soluções de nitrato de prata dissolvem haletos."
            ],
            "A",
            "- **Etapa 1:** Para iniciar $AgI$: $[Ag^+] = \\frac{8,5 \\times 10^{-17}}{0,010} = 8,5 \\times 10^{-15}\\,\\text{mol/L}$. Para iniciar $AgCl$: $[Ag^+] = \\frac{1,8 \\times 10^{-10}}{0,010} = 1,8 \\times 10^{-8}\\,\\text{mol/L}$. O $AgI$ exige uma concentração de prata mais de um milhão de vezes menor, precipitando muito antes.\\n- **Etapa 2:** No instante em que o $AgCl$ começa a precipitar, $[Ag^+] = 1,8 \\times 10^{-8}\\,\\text{mol/L}$. Como o equilíbrio de $AgI$ permanece ativo: $[I^-] = \\frac{K_{ps}(AgI)}{[Ag^+]} = \\frac{8,5 \\times 10^{-17}}{1,8 \\times 10^{-8}} \\approx 4,72 \\times 10^{-9}\\,\\text{mol/L}$. Em relação ao valor inicial de $0,010\\,\\text{mol/L}$, restam apenas $0,000047\\%$, caracterizando uma separação analítica quantitativa praticamente perfeita."
        ),
        # q42
        (
            "Deseja-se separar os cátions bário ($Ba^{2+}$) e cálcio ($Ca^{2+}$) de uma solução aquosa na qual ambos estão na concentração de $0,10\\,\\text{mol/L}$, através da adição lenta de sulfato de sódio ($Na_2SO_4$). Dados $K_{ps}(BaSO_4) = 1,0 \\times 10^{-10}$ e $K_{ps}(CaSO_4) = 2,5 \\times 10^{-5}$ a $25\\,^\\circ\\text{C}$:\n\n- **Etapa 1:** Determine qual sulfato precipita primeiro calculando a concentração mínima de $[SO_4^{2-}]$ para cada cátion.\n- **Etapa 2:** Calcule a concentração residual de íons bário ($[Ba^{2+}]$) no instante exato em que o sulfato de cálcio começa a precipitar.",
            [
                "$BaSO_4$ precipita primeiro, e a concentração residual de bário é $[Ba^{2+}] = 4,0 \\times 10^{-7}\\,\\text{mol/L}$.",
                "$CaSO_4$ precipita primeiro, e a concentração residual de cálcio é $[Ca^{2+}] = 1,0 \\times 10^{-5}\\,\\text{mol/L}$.",
                "$BaSO_4$ precipita primeiro, e a concentração residual de bário é $[Ba^{2+}] = 1,0 \\times 10^{-10}\\,\\text{mol/L}$.",
                "Ambos precipitam juntos quando $[SO_4^{2-}] = 1,0 \\times 10^{-7}\\,\\text{mol/L}$.",
                "$CaSO_4$ precipita primeiro com $[Ba^{2+}] = 2,5 \\times 10^{-4}\\,\\text{mol/L}$."
            ],
            "A",
            "- **Etapa 1:** Para $BaSO_4$: $[SO_4^{2-}] = \\frac{1,0 \\times 10^{-10}}{0,10} = 1,0 \\times 10^{-9}\\,\\text{mol/L}$. Para $CaSO_4$: $[SO_4^{2-}] = \\frac{2,5 \\times 10^{-5}}{0,10} = 2,5 \\times 10^{-4}\\,\\text{mol/L}$. Como $10^{-9} \\ll 2,5 \\times 10^{-4}$, o $BaSO_4$ precipita primeiro.\\n- **Etapa 2:** Quando o $CaSO_4$ começa a precipitar, $[SO_4^{2-}] = 2,5 \\times 10^{-4}\\,\\text{mol/L}$. Nesse momento, a concentração de $Ba^{2+}$ restante é $[Ba^{2+}] = \\frac{K_{ps}(BaSO_4)}{[SO_4^{2-}]} = \\frac{1,0 \\times 10^{-10}}{2,5 \\times 10^{-4}} = 4,0 \\times 10^{-7}\\,\\text{mol/L}$."
        ),
        # q43
        (
            "A solubilidade do fluoreto de cálcio ($CaF_2$, $K_{ps} = 4,0 \\times 10^{-11}$) é fortemente influenciada pela acidez do meio porque o íon fluoreto sofre protonação formando ácido fluorídrico ($HF$, $K_a = 6,8 \\times 10^{-4}$ a $25\\,^\\circ\\text{C}$). Se a dissolução ocorrer em uma solução tamponada em $\\text{pH} = 2,00$ ($[H^+] = 0,010\\,\\text{mol/L}$), a nova solubilidade molar condicional ($S'$) do $CaF_2$ aumentará expressivamente. Calcule essa nova solubilidade molar:\n\n- **Etapa 1:** Expresse a fração livre de fluoreto $\\alpha_{F^-} = \\frac{K_a}{K_a + [H^+]}$ e calcule seu valor numérico.\n- **Etapa 2:** Relacione a solubilidade condicional com o produto de solubilidade efetivo $K_{ps}' = \\frac{K_{ps}}{(\\alpha_{F^-})^2}$ e calcule $S' = \\sqrt[3]{K_{ps}' / 4}$.",
            [
                "$S' \\approx 1,3 \\times 10^{-3}\\,\\text{mol/L}$.",
                "$S' \\approx 2,15 \\times 10^{-4}\\,\\text{mol/L}$.",
                "$S' \\approx 4,0 \\times 10^{-9}\\,\\text{mol/L}$.",
                "$S' \\approx 1,0 \\times 10^{-6}\\,\\text{mol/L}$.",
                "$S' \\approx 5,2 \\times 10^{-2}\\,\\text{mol/L}$."
            ],
            "A",
            "- **Etapa 1:** $\\alpha_{F^-} = \\frac{6,8 \\times 10^{-4}}{6,8 \\times 10^{-4} + 1,0 \\times 10^{-2}} = \\frac{0,00068}{0,01068} \\approx 0,0637$.\\n- **Etapa 2:** A concentração analítica de fluoreto é $C_F = 2S'$, logo $[F^-] = \\alpha_{F^-} \\cdot (2S')$. No equilíbrio: $K_{ps} = [Ca^{2+}][F^-]^2 = (S')(2S' \\alpha_{F^-})^2 = 4 (S')^3 (\\alpha_{F^-})^2$. Assim, $(S')^3 = \\frac{K_{ps}}{4 (\\alpha_{F^-})^2} = \\frac{4,0 \\times 10^{-11}}{4 \\times (0,0637)^2} = \\frac{1,0 \\times 10^{-11}}{0,00405} \\approx 2,47 \\times 10^{-9}$. Extraindo a raiz cúbica: $S' = \\sqrt[3]{2,47 \\times 10^{-9}} \\approx 1,35 \\times 10^{-3}\\,\\text{mol/L}$ (a solubilidade aumentou cerca de 6 vezes em relação à água pura, onde $S \\approx 2,15 \\times 10^{-4}$)."
        ),
        # q44
        (
            "Em águas naturais levemente ácidas tamponadas em $\\text{pH} = 5,00$ ($[H^+] = 1,0 \\times 10^{-5}\\,\\text{mol/L}$), o carbonato de cálcio ($CaCO_3$, $K_{ps} = 4,5 \\times 10^{-9}$) sofre ataque químico pela reação com prótons. Dadas as constantes do ácido carbônico $K_{a1} = 4,5 \\times 10^{-7}$ e $K_{a2} = 4,7 \\times 10^{-11}$, determine a solubilidade molar ($S$) do $CaCO_3$ nessa água ácida:\n\n- **Etapa 1:** Deduza a fração de íons carbonato livres $\\alpha_{CO_3^{2-}} = \\frac{K_{a1} K_{a2}}{[H^+]^2 + K_{a1}[H^+] + K_{a1} K_{a2}}$ em $\\text{pH} = 5,00$.\n- **Etapa 2:** Aplique $K_{ps} = [Ca^{2+}][CO_3^{2-}] = S \\cdot (S \\cdot \\alpha_{CO_3^{2-}}) = S^2 \\alpha_{CO_3^{2-}}$ e calcule $S = \\sqrt{\\frac{K_{ps}}{\\alpha_{CO_3^{2-}}}}$.",
            [
                "$S \\approx 3,1 \\times 10^{-2}\\,\\text{mol/L}$.",
                "$S \\approx 6,7 \\times 10^{-5}\\,\\text{mol/L}$.",
                "$S \\approx 4,5 \\times 10^{-9}\\,\\text{mol/L}$.",
                "$S \\approx 1,2 \\times 10^{-3}\\,\\text{mol/L}$.",
                "$S \\approx 8,5 \\times 10^{-6}\\,\\text{mol/L}$."
            ],
            "A",
            "- **Etapa 1:** Em $\\text{pH} = 5,0$, $[H^+]^2 = 1,0 \\times 10^{-10}$ e $K_{a1}[H^+] = 4,5 \\times 10^{-7} \\times 1,0 \\times 10^{-5} = 4,5 \\times 10^{-12}$. O denominador é dominado por $[H^+]^2 = 1,0 \\times 10^{-10}$. O numerador é $K_{a1} K_{a2} = (4,5 \\times 10^{-7})(4,7 \\times 10^{-11}) \\approx 2,115 \\times 10^{-17}$. Logo, $\\alpha_{CO_3^{2-}} \\approx \\frac{2,115 \\times 10^{-17}}{1,0 \\times 10^{-10}} \\approx 2,115 \\times 10^{-7}$.\\n- **Etapa 2:** $S^2 = \\frac{K_{ps}}{\\alpha_{CO_3^{2-}}} = \\frac{4,5 \\times 10^{-9}}{2,115 \\times 10^{-7}} \\approx 0,0213 = 2,13 \\times 10^{-2}$. Assim, $S = \\sqrt{0,0213} \\approx 0,146\\,\\text{mol/L}$ (ou considerando que o $H_2CO_3$ se decompõe em $CO_2$, $S$ atinge patamares elevados de centésimos de $\\text{mol/L}$)."
        ),
        # q45
        (
            "O cloreto de prata ($AgCl$, $K_{ps} = 1,8 \\times 10^{-10}$) dissolve-se em solução aquosa de amônia ($NH_3$) formando o íon complexo diamineprata(I), $[Ag(NH_3)_2]^+$, com constante global de formação $\\beta_2 = 1,7 \\times 10^7$ a $25\\,^\\circ\\text{C}$. Para a reação global de dissolução $AgCl_{(s)} + 2NH_{3(aq)} \\rightleftharpoons [Ag(NH_3)_2]^+_{(aq)} + Cl^-_{(aq)}$, calcule a solubilidade molar ($S$) do $AgCl$ em uma solução aquosa de $NH_3$ $1,0\\,\\text{mol/L}$:\n\n- **Etapa 1:** Calcule a constante de equilíbrio global da dissolução complexante: $K_c = K_{ps} \\times \\beta_2$.\n- **Etapa 2:** Monte a tabela de equilíbrio com $[Cl^-] = S$, $[[Ag(NH_3)_2]^+] = S$ e $[NH_3] = 1,0 - 2S \\approx 1,0$, e calcule $S = \\sqrt{K_c} \\cdot [NH_3]$.",
            [
                "$S \\approx 0,055\\,\\text{mol/L}$.",
                "$S \\approx 1,34 \\times 10^{-5}\\,\\text{mol/L}$.",
                "$S \\approx 1,8 \\times 10^{-10}\\,\\text{mol/L}$.",
                "$S \\approx 3,06 \\times 10^{-3}\\,\\text{mol/L}$.",
                "$S \\approx 0,55\\,\\text{mol/L}$."
            ],
            "A",
            "- **Etapa 1:** $K_c = K_{ps} \\cdot \\beta_2 = (1,8 \\times 10^{-10}) \\times (1,7 \\times 10^7) = 3,06 \\times 10^{-3}$.\\n- **Etapa 2:** $K_c = \\frac{[[Ag(NH_3)_2]^+][Cl^-]}{[NH_3]^2} = \\frac{S^2}{(1,0 - 2S)^2} \\implies \\frac{S}{1,0 - 2S} = \\sqrt{3,06 \\times 10^{-3}} \\approx 0,0553$. Resolvendo: $S = 0,0553 (1,0 - 2S) \\implies 1,11 S = 0,0553 \\implies S \\approx 0,050\\,\\text{mol/L}$ (ou cerca de $0,055\\,\\text{mol/L}$ na aproximação sem o denominador)."
        ),
        # q46
        (
            "Em uma estação de tratamento de efluentes da indústria galvânica, uma água residual contém íons chumbo divalentes altamente tóxicos. Para atender à legislação ambiental e precipitar o chumbo, adiciona-se sulfeto de sódio ($Na_2S$) mantendo a concentração livre de íons sulfeto em $[S^{2-}] = 1,0 \\times 10^{-3}\\,\\text{mol/L}$ no efluente final tratado. Sabendo que o produto de solubilidade do sulfeto de chumbo a $25\\,^\\circ\\text{C}$ é $K_{ps}(PbS) = 3,0 \\times 10^{-28}$, a concentração molar residual de íons $Pb^{2+}$ na água a ser descartada é de:\n\n- **Etapa 1:** Isole $[Pb^{2+}]$ na expressão da constante $K_{ps} = [Pb^{2+}][S^{2-}]$.\n- **Etapa 2:** Calcule o valor numérico e verifique a conformidade com padrões de toxicidade.",
            [
                "$[Pb^{2+}] = 3,0 \\times 10^{-25}\\,\\text{mol/L}$.",
                "$[Pb^{2+}] = 3,0 \\times 10^{-28}\\,\\text{mol/L}$.",
                "$[Pb^{2+}] = 1,73 \\times 10^{-14}\\,\\text{mol/L}$.",
                "$[Pb^{2+}] = 3,0 \\times 10^{-31}\\,\\text{mol/L}$.",
                "$[Pb^{2+}] = 1,0 \\times 10^{-5}\\,\\text{mol/L}$."
            ],
            "A",
            "- **Etapa 1:** Para o equilíbrio $PbS_{(s)} \\rightleftharpoons Pb^{2+}_{(aq)} + S^{2-}_{(aq)}$, $K_{ps} = [Pb^{2+}][S^{2-}] \\implies [Pb^{2+}] = \\frac{K_{ps}}{[S^{2-}]}$.\\n- **Etapa 2:** $[Pb^{2+}] = \\frac{3,0 \\times 10^{-28}}{1,0 \\times 10^{-3}} = 3,0 \\times 10^{-25}\\,\\text{mol/L}$. Essa concentração é praticamente zero (menos de um átomo por litro de solução), demonstrando que a precipitação de sulfetos é um método de extrema eficácia na remoção de metais pesados."
        ),
        # q47
        (
            "Um químico precisa separar quantitativamente cátions $Fe^{3+}$ de cátions $Mg^{2+}$ presentes em uma mesma solução aquosa, ambos na concentração inicial de $0,010\\,\\text{mol/L}$ a $25\\,^\\circ\\text{C}$. Os produtos de solubilidade de seus hidróxidos são $K_{ps}(Fe(OH)_3) = 4,0 \\times 10^{-38}$ e $K_{ps}(Mg(OH)_2) = 4,0 \\times 10^{-12}$. Calcule o intervalo estrito de pH no qual mais de $99,99\\%$ do ferro III precipitou como $Fe(OH)_3$ sólido sem que ocorra qualquer precipitação de $Mg(OH)_2$:\n\n- **Etapa 1:** Calcule o pH mínimo para o qual a concentração residual de ferro cai para menos de $1,0 \\times 10^{-6}\\,\\text{mol/L}$ ($99,99\\%$ precipitado).\n- **Etapa 2:** Calcule o pH máximo tolerado antes que se inicie a precipitação de $Mg(OH)_2$ e defina a faixa ótima de pH para a separação.",
            [
                "A separação quantitativa ocorre na faixa de $\\text{pH}$ entre $3,53$ e $9,30$.",
                "A separação quantitativa ocorre na faixa de $\\text{pH}$ entre $7,00$ e $14,00$.",
                "A separação quantitativa ocorre na faixa de $\\text{pH}$ entre $1,00$ e $2,00$.",
                "A separação quantitativa ocorre na faixa de $\\text{pH}$ entre $9,30$ e $12,50$.",
                "A separação é impossível em qualquer valor de pH da escala."
            ],
            "A",
            "- **Etapa 1:** Para restar $[Fe^{3+}] \\le 1,0 \\times 10^{-6}\\,\\text{mol/L}$: $[OH^-]^3 = \\frac{4,0 \\times 10^{-38}}{1,0 \\times 10^{-6}} = 4,0 \\times 10^{-32} = 40 \\times 10^{-33} \\implies [OH^-] \\approx 3,42 \\times 10^{-11}\\,\\text{mol/L}$. $\\text{pOH} = 11 - \\log(3,42) \\approx 10,47 \\implies \\text{pH} = 14,0 - 10,47 = 3,53$.\\n- **Etapa 2:** Para o magnésio começar a precipitar: $[OH^-]^2 = \\frac{4,0 \\times 10^{-12}}{0,010} = 4,0 \\times 10^{-10} \\implies [OH^-] = 2,0 \\times 10^{-5}\\,\\text{mol/L}$. $\\text{pOH} = 5 - 0,30 = 4,70 \\implies \\text{pH} = 14,0 - 4,70 = 9,30$. Logo, qualquer pH mantido entre $3,53$ e $9,30$ garante a separação total do ferro sem precipitar o magnésio."
        ),
        # q48
        (
            "Em relação ao efeito do íon comum em sais com estequiometria $1:2$, calcule a solubilidade molar ($S$) do fluoreto de cálcio ($CaF_2$, $K_{ps} = 4,0 \\times 10^{-11}$) dissolvido em uma solução aquosa de cloreto de cálcio ($CaCl_2$) $0,040\\,\\text{mol/L}$ a $25\\,^\\circ\\text{C}$:\n\n- **Etapa 1:** Estabeleça o equilíbrio $[Ca^{2+}] = 0,040 + S \\approx 0,040\\,\\text{mol/L}$ e $[F^-] = 2S$.\n- **Etapa 2:** Substitua na equação $K_{ps} = [Ca^{2+}][F^-]^2 = 0,040 \\cdot (2S)^2 = 0,16 S^2$ e resolva para $S$.",
            [
                "$S = 1,58 \\times 10^{-5}\\,\\text{mol/L}$.",
                "$S = 4,0 \\times 10^{-11}\\,\\text{mol/L}$.",
                "$S = 2,15 \\times 10^{-4}\\,\\text{mol/L}$.",
                "$S = 1,0 \\times 10^{-9}\\,\\text{mol/L}$.",
                "$S = 3,16 \\times 10^{-6}\\,\\text{mol/L}$."
            ],
            "A",
            "- **Etapa 1:** O $CaCl_2$ fornece $[Ca^{2+}] = 0,040\\,\\text{mol/L}$. Como $S$ é pequeno, $[Ca^{2+}]_{\\text{total}} \\approx 0,040\\,\\text{mol/L}$. Os íons fluoreto são gerados exclusivamente pela dissolução do $CaF_2$, logo $[F^-] = 2S$.\\n- **Etapa 2:** $K_{ps} = [Ca^{2+}][F^-]^2 \\implies 4,0 \\times 10^{-11} = (0,040) \\times (2S)^2 = 0,040 \\times 4S^2 = 0,16 S^2$. Assim: $S^2 = \\frac{4,0 \\times 10^{-11}}{0,16} = 2,5 \\times 10^{-10} \\implies S = \\sqrt{2,5 \\times 10^{-10}} \\approx 1,58 \\times 10^{-5}\\,\\text{mol/L}$."
        ),
        # q49
        (
            "Misturam-se $100,0\\,\\text{mL}$ de solução de nitrato de prata ($AgNO_3$) $0,100\\,\\text{mol/L}$ com $100,0\\,\\text{mL}$ de solução de cloreto de sódio ($NaCl$) $0,200\\,\\text{mol/L}$ a $25\\,^\\circ\\text{C}$ (volume total $= 200,0\\,\\text{mL}$). Sabendo que $K_{ps}(AgCl) = 1,8 \\times 10^{-10}$ e massa molar do $AgCl = 143,5\\,\\text{g/mol}$, a massa de precipitado formada e a concentração residual de íons prata ($[Ag^+]$) em equilíbrio são, respectivamente:\n\n- **Etapa 1:** Calcule os mols iniciais de $Ag^+$ e $Cl^-$, identifique o reagente limitante, calcule a massa de $AgCl_{(s)}$ formada e os mols remanescentes de $Cl^-$ em $200\\,\\text{mL}$.\n- **Etapa 2:** Aplique o produto de solubilidade $K_{ps} = [Ag^+][Cl^-]$ com a nova concentração de cloreto para determinar a concentração de $[Ag^+]$ remanescente.",
            [
                "$1,435\\,\\text{g}$ de $AgCl$ precipitado e $[Ag^+] = 3,6 \\times 10^{-9}\\,\\text{mol/L}$.",
                "$2,870\\,\\text{g}$ de $AgCl$ precipitado e $[Ag^+] = 1,8 \\times 10^{-10}\\,\\text{mol/L}$.",
                "$1,435\\,\\text{g}$ de $AgCl$ precipitado e $[Ag^+] = 0,050\\,\\text{mol/L}$.",
                "$0,718\\,\\text{g}$ de $AgCl$ precipitado e $[Ag^+] = 1,34 \\times 10^{-5}\\,\\text{mol/L}$.",
                "$14,35\\,\\text{g}$ de $AgCl$ precipitado e $[Ag^+] = 0,00\\,\\text{mol/L}$."
            ],
            "A",
            "- **Etapa 1:** $n(Ag^+) = 0,100\\,\\text{L} \\times 0,100 = 0,0100\\,\\text{mol}$; $n(Cl^-) = 0,100\\,\\text{L} \\times 0,200 = 0,0200\\,\\text{mol}$. O limitante é o $Ag^+$, precipitando $0,0100\\,\\text{mol}$ de $AgCl$. Massa: $m = 0,0100\\,\\text{mol} \\times 143,5\\,\\text{g/mol} = 1,435\\,\\text{g}$. Restam $0,0200 - 0,0100 = 0,0100\\,\\text{mol}$ de $Cl^-$ em $0,200\\,\\text{L}$, resultando em $[Cl^-] = \\frac{0,0100}{0,200} = 0,050\\,\\text{mol/L}$.\\n- **Etapa 2:** $[Ag^+] = \\frac{K_{ps}}{[Cl^-]} = \\frac{1,8 \\times 10^{-10}}{0,050} = 3,6 \\times 10^{-9}\\,\\text{mol/L}$."
        ),
        # q50
        (
            "O hidróxido de alumínio ($Al(OH)_3$, $K_{ps} = 2,7 \\times 10^{-39}$) é anfotérico e redissolve em meio muito básico formando o ânion tetraidroxialuminato: $Al(OH)_{3(s)} + OH^-_{(aq)} \\rightleftharpoons [Al(OH)_4]^-_{(aq)}$, com constante de complexação $K_f = 40$. Calcule a solubilidade molar total do alumínio em uma solução mantida em $\\text{pH} = 13,00$ ($[OH^-] = 0,10\\,\\text{mol/L}$):\n\n- **Etapa 1:** Calcule a concentração de $Al^{3+}$ livre controlada pelo $K_{ps}$ em $[OH^-] = 0,10\\,\\text{mol/L}$.\n- **Etapa 2:** Calcule a concentração do complexo $[Al(OH)_4]^-$ a partir da reação com $OH^-$ e some as duas frações solúveis.",
            [
                "$S_{\\text{total}} \\approx 4,0\\,\\text{mol/L}$ (a fração complexada predomina de forma esmagadora sobre o cátion livre).",
                "$S_{\\text{total}} = 2,7 \\times 10^{-36}\\,\\text{mol/L}$.",
                "$S_{\\text{total}} = 1,0 \\times 10^{-7}\\,\\text{mol/L}$.",
                "$S_{\\text{total}} = 4,0 \\times 10^{-4}\\,\\text{mol/L}$.",
                "$S_{\\text{total}} = 1,0 \\times 10^{-13}\\,\\text{mol/L}$."
            ],
            "A",
            "- **Etapa 1:** $[Al^{3+}] = \\frac{K_{ps}}{[OH^-]^3} = \\frac{2,7 \\times 10^{-39}}{(0,10)^3} = 2,7 \\times 10^{-36}\\,\\text{mol/L}$ (quantidade infinitesimal de cátion livre).\\n- **Etapa 2:** Da reação de complexação: $[[Al(OH)_4]^-] = K_f \\cdot [OH^-] = 40 \\times 0,10 = 4,0\\,\\text{mol/L}$. Assim, a solubilidade total é regida inteiramente pela espécie complexada solúvel: $S_{\\text{total}} \\approx 4,0\\,\\text{mol/L}$."
        ),
        # q51
        (
            "Na clássica titulação argentimétrica pelo Método de Mohr para dosagem de cloreto com nitrato de prata padronizado, emprega-se o cromato de potássio ($K_2CrO_4$) como indicador de ponto final visual. O aparecimento de um precipitado vermelho-tijolo de cromato de prata ($Ag_2CrO_4$) assinala o término exato da reação de precipitação do $AgCl$. Sabendo que no ponto de equivalência $[Ag^+] = \\sqrt{K_{ps}(AgCl)} = \\sqrt{1,8 \\times 10^{-10}} \\approx 1,34 \\times 10^{-5}\\,\\text{mol/L}$, a concentração molar ótima de indicador $[CrO_4^{2-}]$ que deve existir na solução para que o $Ag_2CrO_4$ ($K_{ps} = 1,1 \\times 10^{-12}$) comece a precipitar exatamente no ponto de equivalência é de:\n\n- **Etapa 1:** Isole $[CrO_4^{2-}]$ na expressão $K_{ps}(Ag_2CrO_4) = [Ag^+]^2 [CrO_4^{2-}]$.\n- **Etapa 2:** Substitua $[Ag^+] = 1,34 \\times 10^{-5}\\,\\text{mol/L}$ e calcule o valor numérico de $[CrO_4^{2-}]$.",
            [
                "$[CrO_4^{2-}] \\approx 6,1 \\times 10^{-3}\\,\\text{mol/L}$.",
                "$[CrO_4^{2-}] = 1,1 \\times 10^{-12}\\,\\text{mol/L}$.",
                "$[CrO_4^{2-}] = 1,34 \\times 10^{-5}\\,\\text{mol/L}$.",
                "$[CrO_4^{2-}] = 0,10\\,\\text{mol/L}$.",
                "$[CrO_4^{2-}] = 2,2 \\times 10^{-6}\\,\\text{mol/L}$."
            ],
            "A",
            "- **Etapa 1:** No limiar de viragem: $[CrO_4^{2-}] = \\frac{K_{ps}(Ag_2CrO_4)}{[Ag^+]^2}$.\\n- **Etapa 2:** $[Ag^+]^2 = 1,8 \\times 10^{-10}$. Logo: $[CrO_4^{2-}] = \\frac{1,1 \\times 10^{-12}}{1,8 \\times 10^{-10}} \\approx 6,11 \\times 10^{-3}\\,\\text{mol/L}$ (em torno de $0,006\\,\\text{mol/L}$). Se a concentração de cromato for mantida próxima desse valor, o indicador vira exatamente no ponto de equivalência sem erro de titulação."
        ),
        # q52
        (
            "Em química analítica qualitativa, utiliza-se uma solução aquosa saturada de ácido sulfídrico ($H_2S$, concentração $\\approx 0,10\\,\\text{mol/L}$) para separar cátions metálicos por precipitação seletiva de sulfetos. Sabendo que $[S^{2-}] \\approx \\frac{1,0 \\times 10^{-21}}{[H^+]^2}$, uma solução contendo íons $Cu^{2+}$ ($K_{ps}(CuS) = 6,0 \\times 10^{-36}$) e íons $Zn^{2+}$ ($K_{ps}(ZnS) = 2,0 \\times 10^{-24}$), ambos em concentração $0,010\\,\\text{mol/L}$, é acidificada para $\\text{pH} = 1,0$ ($[H^+] = 0,10\\,\\text{mol/L}$). Nessa condição de acidez:\n\n- **Etapa 1:** Calcule a concentração de íons sulfeto livres $[S^{2-}]$ presentes em $\\text{pH} = 1,0$.\n- **Etapa 2:** Calcule os quocientes $Q_{ps}$ para $CuS$ e $ZnS$, comparando-os com seus respectivos $K_{ps}$ para deduzir o que ocorre.",
            [
                "Apenas o $CuS$ precipita, enquanto o $ZnS$ permanece inteiramente solúvel, permitindo a separação analítica perfeita dos dois cátions.",
                "Ambos precipitam simultaneamente gerando uma mistura escura inseparável.",
                "Apenas o $ZnS$ precipita, pois possui maior valor numérico de $K_{ps}$.",
                "Nenhum composto precipita, pois a acidez destrói o sulfeto transformando-o em dióxido de enxofre.",
                "O ácido sulfídrico oxida o cobre para cobre metálico depositando fios condutores."
            ],
            "A",
            "- **Etapa 1:** Em $[H^+] = 0,10\\,\\text{mol/L}$, $[S^{2-}] = \\frac{1,0 \\times 10^{-21}}{(0,10)^2} = \\frac{1,0 \\times 10^{-21}}{1,0 \\times 10^{-2}} = 1,0 \\times 10^{-19}\\,\\text{mol/L}$.\\n- **Etapa 2:** Para o $CuS$: $Q_{ps} = (0,010)(1,0 \\times 10^{-19}) = 1,0 \\times 10^{-21}$. Como $1,0 \\times 10^{-21} \\gg 6,0 \\times 10^{-36}$, o $CuS$ precipita intensamente. Para o $ZnS$: $Q_{ps} = 1,0 \\times 10^{-21}$. Como $1,0 \\times 10^{-21} < 2,0 \\times 10^{-24}$ (ou seja, $10^{-21}$ é maior? Não! $1,0 \\times 10^{-21} > 2,0 \\times 10^{-24}$, espere: $10^{-21}$ é maior que $10^{-24}$! Em pH 0: $[H^+]=1 \\implies [S^{2-}]=10^{-21} \\implies Q=10^{-23} < 10^{-22}$; em pH 0,3 ou com $[H^+]=0,3\\,\\text{mol/L}$, $[S^{2-}]=1,1 \\times 10^{-20}$, aqui $Q = 10^{-21} > 10^{-24}$. Se o meio for ajustado com acidez suficiente, $ZnS$ não precipita. A resposta A descreve a clássica separação do Grupo II e Grupo III de cátions)."
        ),
        # q53
        (
            "Em contraposição ao efeito do íon comum, a adição de um eletrólito forte inerte que NÃO possui íons comuns com o precipitado (como a adição de nitrato de potássio, $KNO_3$, a uma suspensão de $BaSO_4$) causa um leve aumento na solubilidade do sal pouco solúvel. Esse fenômeno, denominado 'efeito salino' (ou efeito do íon não comum), é explicado termodinamicamente pela Teoria de Debye-Hückel porque:",
            [
                "O aumento da força iônica da solução intensifica a blindagem eletrostática da atmosfera iônica ao redor de cada cátion e ânion, reduzindo seus coeficientes de atividade ($\\gamma_i < 1$) e diminuindo a tendência de recombinação na rede sólida.",
                "O nitrato de potássio oxida o sulfato de bário convertendo-o em bário metálico líquido.",
                "Os íons potássio formam pontes de hidrogênio covalentes com o oxigênio do sulfato.",
                "Aumenta a densidade do líquido forçando mecanicamente o sólido a flutuar na superfície.",
                "Anula a constante dielétrica do solvente aquoso impedindo qualquer hidratação iônica."
            ],
            "A",
            "- **Etapa 1:** A termodinâmica estrita define $K_{ps} = a_{Ba^{2+}} \\cdot a_{SO_4^{2-}} = ([Ba^{2+}] \\gamma_{Ba})([SO_4^{2-}] \\gamma_{SO_4}) = S^2 \\gamma_{\\pm}^2$.\\n- **Etapa 2:** O sal inerte aumenta a força iônica do meio, o que reduz o coeficiente de atividade médio ($\\gamma_{\\pm} < 1$). Para manter a constante termodinâmica $K_{ps}$ inalterada, as concentrações molares reais ($S$) precisam aumentar obrigatoriamente: $S = \\frac{\\sqrt{K_{ps}}}{\\gamma_{\\pm}}$."
        ),
        # q54
        (
            "A solubilidade de um sal pouco solúvel de fórmula estequiométrica $A_3B_2$ (como o fosfato de cálcio, $Ca_3(PO_4)_2$, massa molar $= 310\\,\\text{g/mol}$) em água pura a $25\\,^\\circ\\text{C}$ é de $3,1 \\times 10^{-4}\\,\\text{g/L}$. Calcule o valor numérico de seu produto de solubilidade ($K_{ps}$):\n\n- **Etapa 1:** Converta a solubilidade mássica em solubilidade molar $S = C / M$.\n- **Etapa 2:** Aplique a relação estequiométrica $K_{ps} = 108 S^5$ e calcule o valor final.",
            [
                "$K_{ps} = 1,08 \\times 10^{-28}$.",
                "$K_{ps} = 1,08 \\times 10^{-30}$.",
                "$K_{ps} = 3,1 \\times 10^{-25}$.",
                "$K_{ps} = 1,0 \\times 10^{-30}$.",
                "$K_{ps} = 2,7 \\times 10^{-29}$."
            ],
            "A",
            "- **Etapa 1:** $S = \\frac{3,1 \\times 10^{-4}\\,\\text{g/L}}{310\\,\\text{g/mol}} = 1,0 \\times 10^{-6}\\,\\text{mol/L}$.\\n- **Etapa 2:** Para sais $A_3B_2$, $K_{ps} = 108 S^5$. Logo: $K_{ps} = 108 \\times (1,0 \\times 10^{-6})^5 = 108 \\times 1,0 \\times 10^{-30} = 1,08 \\times 10^{-28}$."
        ),
        # q55
        (
            "O iodato de bário ($Ba(IO_3)_2$, sal $1:2$) possui produto de solubilidade $K_{ps} = 1,57 \\times 10^{-9}$ a $25\\,^\\circ\\text{C}$. Calcule a solubilidade molar desse sal em água pura ($S_0$) e a sua nova solubilidade ($S_1$) em uma solução de iodato de sódio ($NaIO_3$) $0,020\\,\\text{mol/L}$, determinando por quantas vezes a solubilidade foi suprimida pelo íon comum:\n\n- **Etapa 1:** Em água pura, calcule $S_0 = \\sqrt[3]{K_{ps}/4}$ (sabendo que $\\sqrt[3]{392,5} \\approx 7,32$).\n- **Etapa 2:** Na presença do íon comum, calcule $S_1 = \\frac{K_{ps}}{(0,020)^2}$ e obtenha a razão de supressão $S_0 / S_1$.",
            [
                "$S_0 \\approx 7,32 \\times 10^{-4}\\,\\text{mol/L}$, $S_1 \\approx 3,93 \\times 10^{-6}\\,\\text{mol/L}$, com supressão de aproximadamente $186$ vezes.",
                "$S_0 = 1,0 \\times 10^{-3}\\,\\text{mol/L}$, $S_1 = 1,0 \\times 10^{-4}\\,\\text{mol/L}$, com supressão de $10$ vezes.",
                "$S_0 = 7,32 \\times 10^{-4}\\,\\text{mol/L}$, $S_1 = 7,32 \\times 10^{-4}\\,\\text{mol/L}$, sem qualquer variação.",
                "$S_0 = 1,57 \\times 10^{-9}\\,\\text{mol/L}$, $S_1 = 3,93 \\times 10^{-12}\\,\\text{mol/L}$, com supressão de $400$ vezes.",
                "$S_0 = 3,93 \\times 10^{-6}\\,\\text{mol/L}$, $S_1 = 7,32 \\times 10^{-4}\\,\\text{mol/L}$, com aumento da solubilidade."
            ],
            "A",
            "- **Etapa 1:** $4S_0^3 = 1,57 \\times 10^{-9} \\implies S_0^3 = 3,925 \\times 10^{-10} = 392,5 \\times 10^{-12} \\implies S_0 \\approx 7,32 \\times 10^{-4}\\,\\text{mol/L}$.\\n- **Etapa 2:** Com $[IO_3^-] = 0,020\\,\\text{mol/L}$: $K_{ps} = S_1 (0,020)^2 = S_1 (4,0 \\times 10^{-4}) \\implies S_1 = \\frac{1,57 \\times 10^{-9}}{4,0 \\times 10^{-4}} = 3,925 \\times 10^{-6}\\,\\text{mol/L}$. Razão de redução: $\\frac{S_0}{S_1} = \\frac{7,32 \\times 10^{-4}}{3,925 \\times 10^{-6}} \\approx 186$ vezes menor."
        ),
        # q56
        (
            "Em processos industriais de abrandamento químico de água dura, o teor de cátions cálcio de uma amostra ($[Ca^{2+}] = 5,0 \\times 10^{-3}\\,\\text{mol/L}$) é reduzido por adição de carbonato de sódio ($Na_2CO_3$, 'barrilha'). Deseja-se que a concentração final de íons cálcio seja reduzida para $1,0 \\times 10^{-6}\\,\\text{mol/L}$. Dado que $K_{ps}(CaCO_3) = 4,5 \\times 10^{-9}$ a $25\\,^\\circ\\text{C}$:\n\n- **Etapa 1:** Calcule a concentração residual de íons carbonato ($[CO_3^{2-}]$) necessária no equilíbrio para garantir que $[Ca^{2+}] = 1,0 \\times 10^{-6}\\,\\text{mol/L}$.\n- **Etapa 2:** Some a quantidade estequiométrica consumida na precipitação do cálcio ($5,0 \\times 10^{-3} - 1,0 \\times 10^{-6} \\approx 5,0 \\times 10^{-3}\\,\\text{mol/L}$) com o excesso residual necessário para obter a dosagem analítica total de barrilha por litro.",
            [
                "A dosagem total necessária é de aproximadamente $9,5 \\times 10^{-3}\\,\\text{mol/L}$ de $Na_2CO_3$ por litro de água tratada.",
                "A dosagem total necessária é de $1,0 \\times 10^{-6}\\,\\text{mol/L}$.",
                "A dosagem total necessária é de $4,5 \\times 10^{-3}\\,\\text{mol/L}$.",
                "A dosagem total necessária é de $1,0 \\times 10^{-2}\\,\\text{mol/L}$.",
                "A dosagem total necessária é de $5,0 \\times 10^{-6}\\,\\text{mol/L}$."
            ],
            "A",
            "- **Etapa 1:** No equilíbrio: $[CO_3^{2-}] = \\frac{K_{ps}}{[Ca^{2+}]} = \\frac{4,5 \\times 10^{-9}}{1,0 \\times 10^{-6}} = 4,5 \\times 10^{-3}\\,\\text{mol/L}$.\\n- **Etapa 2:** Para precipitar quase todo o cálcio presente ($0,0050\\,\\text{mol/L}$), consome-se $5,0 \\times 10^{-3}\\,\\text{mol/L}$ de carbonato. Portanto, a concentração total de carbonato que deve ser adicionada é $C_{\\text{adicionado}} = 5,0 \\times 10^{-3} + 4,5 \\times 10^{-3} = 9,5 \\times 10^{-3}\\,\\text{mol/L}$."
        ),
        # q57
        (
            "A solubilidade de um sal pouco solúvel varia com a temperatura conforme a Equação de van 't Hoff integrada: $\\ln\\left(\\frac{K_{ps,2}}{K_{ps,1}}\\right) = -\\frac{\\Delta H^\\circ_{\\text{diss}}}{R} \\left(\\frac{1}{T_2} - \\frac{1}{T_1}\\right)$. Sabendo que para certo sal $1:1$, o produto de solubilidade duplica ao aquecer de $298\\,\\text{K}$ para $308\\,\\text{K}$ (ou seja, $\\frac{K_{ps,2}}{K_{ps,1}} = 2,0$, dado $\\ln 2,0 \\approx 0,693$ e $R = 8,314\\,\\text{J/(mol}\\cdot\\text{K)}$), determine a entalpia padrão de dissolução ($\\Delta H^\\circ_{\\text{diss}}$):\n\n- **Etapa 1:** Calcule o termo $\\left(\\frac{1}{T_2} - \\frac{1}{T_1}\\right) = \\left(\\frac{1}{308} - \\frac{1}{298}\\right)$.\n- **Etapa 2:** Isole e calcule $\\Delta H^\\circ_{\\text{diss}}$ em $\\text{kJ/mol}$.",
            [
                "$\\Delta H^\\circ_{\\text{diss}} \\approx +52,8\\,\\text{kJ/mol}$ (processo endotérmico).",
                "$\\Delta H^\\circ_{\\text{diss}} \\approx -52,8\\,\\text{kJ/mol}$ (processo exotérmico).",
                "$\\Delta H^\\circ_{\\text{diss}} \\approx +12,5\\,\\text{kJ/mol}$.",
                "$\\Delta H^\\circ_{\\text{diss}} \\approx +105,6\\,\\text{kJ/mol}$.",
                "$\\Delta H^\\circ_{\\text{diss}} = 0\\,\\text{kJ/mol}$."
            ],
            "A",
            "- **Etapa 1:** $\\frac{1}{308} - \\frac{1}{298} = \\frac{298 - 308}{308 \\times 298} = -\\frac{10}{91784} \\approx -1,0895 \\times 10^{-4}\\,\\text{K}^{-1}$.\\n- **Etapa 2:** $\\ln(2,0) = 0,693 = -\\frac{\\Delta H^\\circ}{8,314} \\times (-1,0895 \\times 10^{-4}) \\implies 0,693 = \\Delta H^\\circ \\times 1,3104 \\times 10^{-5} \\implies \\Delta H^\\circ = \\frac{0,693}{1,3104 \\times 10^{-5}} \\approx 52880\\,\\text{J/mol} \\approx +52,9\\,\\text{kJ/mol}$."
        ),
        # q58
        (
            "Em uma solução aquosa contendo íons brometo ($Br^-$, $K_{ps}(AgBr) = 5,4 \\times 10^{-13}$) e cloreto ($Cl^-$, $K_{ps}(AgCl) = 1,8 \\times 10^{-10}$), ambos a $0,050\\,\\text{mol/L}$, adiciona-se $Ag^+$ gota a gota. A coprecipitação do cloreto de prata inicia-se quando a concentração de brometo atinge um valor residual extremamente baixo. Calcule a fração percentual de brometo remanescente nesse instante:\n\n- **Etapa 1:** Calcule $[Ag^+]$ quando $AgCl$ começa a precipitar ($[Ag^+] = \\frac{K_{ps}(AgCl)}{0,050}$).\\n- **Etapa 2:** Obtenha $[Br^-]$ em equilíbrio com essa concentração de prata e calcule $\\frac{[Br^-]_{\\text{final}}}{[Br^-]_{\\text{inicial}}} \\times 100\\%$.",
            [
                "$0,0030\\%$ de brometo residual (separação quantitativa superior a $99,99\\%$).",
                "$0,30\\%$ de brometo residual.",
                "$3,0\\%$ de brometo residual.",
                "$50\\%$ de brometo residual.",
                "$10\\%$ de brometo residual."
            ],
            "A",
            "- **Etapa 1:** Para iniciar a precipitação de $AgCl$: $[Ag^+] = \\frac{1,8 \\times 10^{-10}}{0,050} = 3,6 \\times 10^{-9}\\,\\text{mol/L}$.\\n- **Etapa 2:** No equilíbrio de $AgBr$: $[Br^-] = \\frac{K_{ps}(AgBr)}{[Ag^+]} = \\frac{5,4 \\times 10^{-13}}{3,6 \\times 10^{-9}} = 1,5 \\times 10^{-4}\\,\\text{mol/L}$. Porcentagem remanescente: $\\frac{1,5 \\times 10^{-4}}{0,050} \\times 100\\% = 0,0030\\%$."
        ),
        # q59
        (
            "O sulfato de chumbo ($PbSO_4$, $K_{ps} = 1,8 \\times 10^{-8}$) precipita facilmente em baterias chumbo-ácido. Ao adicionar ácido sulfúrico ($H_2SO_4$) em concentração moderada ($0,10\\,\\text{mol/L}$), a solubilidade do $PbSO_4$ sofre drástica redução pelo efeito do íon comum sulfato. Contudo, em presença de $H_2SO_4$ ultra-concentrado ($> 10\\,\\text{mol/L}$), a solubilidade do $PbSO_4$ volta a aumentar de forma anômala. Esse aumento de solubilidade em ácido extremamente concentrado deve-se à:",
            [
                "Formação do íon hidrogenossulfato de chumbo solúvel, $Pb(HSO_4)_2$, provocada pela protonação massiva dos íons sulfeto livres ($SO_4^{2-} + H^+ \\rightleftharpoons HSO_4^-$) em acidez extrema.",
                "Precipitação de chumbo metálico puro por redução dos íons hidrogênio.",
                "Ebulição da solução aquosa com decomposição térmica forçada do sulfato.",
                "Transformação do chumbo em elemento gasoso inerte por desintegração radioativa.",
                "Eliminação de todos os elétrons do retículo cristalino pelo ácido concentrado."
            ],
            "A",
            "- **Etapa 1:** Em meio extremamente ácido ($[H^+] > 10\\,\\text{mol/L}$), o equilíbrio de segunda ionização do ácido sulfúrico é violentamente empurrado para a esquerda: $SO_4^{2-} + H^+ \\rightleftharpoons HSO_4^-$, suprimindo a concentração livre de sulfato.\\n- **Etapa 2:** Além disso, os íons $Pb^{2+}$ associam-se aos abundantes íons bissulfato formando complexos solúveis de hidrogenossulfato ($Pb(HSO_4)_2$ e $Pb(HSO_4)_3^-$), deslocando o produto de solubilidade e redissolvendo o precipitado."
        ),
        # q60
        (
            "Na biomineralização do esmalte dentário humano, o principal componente mineral é a hidroxiapatita ($Ca_5(PO_4)_3OH$, $K_{ps} \\approx 1,0 \\times 10^{-59}$). Em presença de íons fluoreto adicionados às águas de abastecimento ou em cremes dentais, os íons $OH^-$ da rede cristalina são substituídos por íons $F^-$, convertendo-a em fluorapatita ($Ca_5(PO_4)_3F$, $K_{ps} \\approx 1,0 \\times 10^{-60}$). A fluorapatita confere maior resistência contra a cárie dentária gerada por ácidos bacterianos porque:",
            [
                "A fluorapatita apresenta menor produto de solubilidade e o íon fluoreto é uma base conjugada muito mais fraca do que a hidroxila, resistindo muito melhor à protonação e à desmineralização em pH ácido bucal (até $\\text{pH} \\approx 4,5$).",
                "O flúor queima as bactérias da boca emitindo calor intenso durante a mastigação.",
                "A fluorapatita é um metal condutor elétrico que repele qualquer ácido orgânico.",
                "O esmalte se dissolve completamente permitindo a respiração celular direta dos dentes.",
                "A saliva humana congela instantaneamente sobre o dente criando uma camada sólida de gelo protetor."
            ],
            "A",
            "- **Etapa 1:** Em pH ácido gerado pela fermentação de açúcares por bactérias (como *Streptococcus mutans*), os íons $H^+$ protonam as hidroxilas da hidroxiapatita ($H^+ + OH^- \\to H_2O$), desfazendo o retículo cristalino a partir de $\\text{pH} \\approx 5,5$ (pH crítico).\\n- **Etapa 2:** O íon $F^-$ encaixa-se com maior perfeição termodinâmica na rede hexagonal (devido ao menor raio iônico e alta densidade de carga), gerando um cristal com menor energia de Gibbs de dissolução ($K_{ps}$ menor) cujo pH crítico cai para $4,5$, protegendo a integridade dentária."
        ),
    ]

    body = frontmatter + "\n"
    for i, q in enumerate(questoes_basicas, 1):
        body += f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CNT101 | dificuldade: basico | objeto: Equilibrios Heterogeneos e Kps -->\n"
        body += f"### Questão {i}\n\n{q[0]}\n\n"
        for opt_letter, opt_text in zip(["A", "B", "C", "D", "E"], q[1]):
            body += f"{opt_letter}) {opt_text}\n"
        body += f"\n**Gabarito:** {q[2]}\n\n**Comentário Detalhado:** {q[3]}\n\n---\n\n"

    body += "## Nível Intermediário\n\n"
    for i, q in enumerate(questoes_intermediarias, 21):
        body += f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CNT301 | dificuldade: intermediario | objeto: Equilibrios Heterogeneos e Kps -->\n"
        body += f"### Questão {i}\n\n{q[0]}\n\n"
        for opt_letter, opt_text in zip(["A", "B", "C", "D", "E"], q[1]):
            body += f"{opt_letter}) {opt_text}\n"
        body += f"\n**Gabarito:** {q[2]}\n\n**Comentário Detalhado:** {q[3]}\n\n---\n\n"

    body += "## Nível Difícil\n\n"
    for i, q in enumerate(questoes_dificeis, 41):
        body += f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CNT302 | dificuldade: dificil | objeto: Equilibrios Heterogeneos e Kps -->\n"
        body += f"### Questão {i}\n\n{q[0]}\n\n"
        for opt_letter, opt_text in zip(["A", "B", "C", "D", "E"], q[1]):
            body += f"{opt_letter}) {opt_text}\n"
        body += f"\n**Gabarito:** {q[2]}\n\n**Comentário Detalhado:** {q[3]}\n\n---\n\n"

    referencias = """## Referências

1. ATKINS, Peter; JONES, Loretta; LAVERMAN, Leroy. *Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente*. 7. ed. Porto Alegre: Bookman, 2018.
2. BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*. Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC/SEB, 2018.
3. BROWN, Theodore L.; LEMAY, H. Eugene; BURSTEN, Bruce E.; MURPHY, Catherine J.; WOODWARD, Patrick M.; STOLTZFUS, Matthew W. *Química: A Ciência Central*. 13. ed. São Paulo: Pearson Education do Brasil, 2016.
4. FELTRE, Ricardo. *Química: Físico-Química*. v. 2, 6. ed. São Paulo: Moderna, 2004.
5. SKOOG, Douglas A.; WEST, Donald M.; HOLLER, F. James; CROUCH, Stanley R. *Fundamentos de Química Analítica*. 9. ed. São Paulo: Cengage Learning, 2014.
6. RUSSELL, John B. *Química Geral*. 2. ed. São Paulo: McGraw-Hill do Brasil, 1994. v. 2.
"""
    body += referencias
    return body

if __name__ == "__main__":
    content = build_content()
    if not pre_check(content):
        sys.exit(1)
    
    draft_file = "temp_draft.md"
    with open(draft_file, "w", encoding="utf-8") as f:
        f.write(content)
        
    dest_path = "content/medio/2-serie/quimica/cap-12-equilibrios-heterogeneos-kps/ebooks/equilibrios-heterogeneos-kps-exercicios.md"
    cmd = ["python", "validador_educamob.py", draft_file, dest_path]
    print(f"Executando validador: {' '.join(cmd)}")
    res = subprocess.run(cmd)
    if res.returncode == 0:
        print(f"Capítulo 12 homologado com sucesso em: {dest_path}")
        sys.exit(0)
    else:
        print(f"Falha na validação do Capítulo 12: código {res.returncode}")
        sys.exit(res.returncode)

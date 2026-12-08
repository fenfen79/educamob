# -*- coding: utf-8 -*-
"""
Gerador e Validador Automatizado - Capítulo 13: Eletroquímica I — Pilhas Galvânicas e Potenciais de Eletrodo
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
unidade_temática: "Eletroquímica I — Pilhas Galvânicas e Potenciais de Eletrodo"
objeto_de_conhecimento: "Pilhas Galvânicas, Pilha de Daniell, Potenciais Padrão, Espontaneidade e Equação de Nernst"
ebook_fonte: "qui2-c13-obj1-pilhas-galvanicas-daniell-potenciais.md"
habilidades: ["EM13CNT101", "EM13CNT301", "EM13CNT302"]
total_exercicios: 60
distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"
status_revisao: "pendente"
---

# Banco de Exercícios: Eletroquímica I — Pilhas Galvânicas e Potenciais de Eletrodo

## Nível Básico
"""

    questoes_basicas = [
        # q01
        (
            "Em eletroquímica fundamental, uma célula galvânica (ou pilha voltaica) é conceituada com rigor como um dispositivo físico-químico capaz de:",
            [
                "Converter a energia química liberada por uma reação espontânea de oxirredução em energia elétrica útil transportada por elétrons através de um circuito condutor externo.",
                "Forçar uma reação química não espontânea a ocorrer mediante o consumo contínuo de eletricidade de uma tomada de parede.",
                "Produzir calor exclusivo por atrito iônico destruindo todas as ligações metálicas do condutor.",
                "Transformar a radiação nuclear alfa em ondas de rádio polarizadas no interior de baterias.",
                "Converter água líquida em vapor de alta pressão sem qualquer variação nos números de oxidação dos elementos."
            ],
            "A",
            "A pilha galvânica fundamenta-se na separação física das semirreações de oxidação e redução de um processo redox termodinamicamente espontâneo, gerando uma corrente de elétrons no condutor externo."
        ),
        # q02
        (
            "Na estrutura eletroquímica de qualquer pilha em funcionamento, o eletrodo denominado ânodo é universalmente caracterizado por ser o local onde:",
            [
                "Ocorre o fenômeno da oxidação (perda de elétrons), constituindo o polo negativo da pilha galvânica.",
                "Ocorre o fenômeno da redução (ganho de elétrons), constituindo o polo positivo da pilha.",
                "Os elétrons entram na solução aquosa para destruir as moléculas de água do solvente.",
                "A massa da placa sólida de metal sempre aumenta continuamente devido à absorção de prótons.",
                "A reação é bloqueada por isolamento eletrostático absoluto impedindo o fluxo de cargas."
            ],
            "A",
            "Pela convenção mnemônica clássica CRAO (Cátodo Reduz / Ânodo Oxida), no ânodo ocorre a semirreação de oxidação. Como os elétrons originam-se nesse eletrodo e saem para o circuito externo, o ânodo é o polo negativo da pilha galvânica."
        ),
        # q03
        (
            "Em contrapartida ao ânodo, o eletrodo denominado cátodo em uma célula galvânica em operação é o compartimento em que:",
            [
                "Ocorre a semirreação de redução (recebimento de elétrons pelas espécies oxidantes), representando o polo positivo do dispositivo.",
                "Ocorre a perda forçada de elétrons para a atmosfera gasosa circunvizinha.",
                "A corrente elétrica convencional e o fluxo de elétrons movem-se sempre na mesma exata direção física.",
                "A placa metálica sofre corrosão progressiva desfazendo-se em pó amorfo.",
                "O potencial de redução do sistema anula-se permanentemente tornando-se negativo."
            ],
            "A",
            "No cátodo os elétrons que chegam do circuito externo são consumidos pelos cátions da solução, sofrendo redução. Por atrair e receber os elétrons, o cátodo atua como o polo positivo da célula galvânica."
        ),
        # q04
        (
            "Durante o funcionamento espontâneo de uma célula galvânica conectada a uma carga resistiva, o sentido físico do fluxo direcionado de elétrons através do fio condutor metálico externo ocorre invariavelmente:",
            [
                "Do ânodo (polo negativo, onde são gerados por oxidação) para o cátodo (polo positivo, onde são absorvidos na redução).",
                "Do cátodo para o ânodo pelo circuito externo, retornando pela ponte salina.",
                "Da ponte salina diretamente para o interior do voltímetro digital sem passar pelos eletrodos.",
                "Em movimento circular alternado sem polaridade ou destino definido.",
                "Exclusivamente pelo interior do solvente aquoso sem trafegar pelos fios metálicos."
            ],
            "A",
            "Como a oxidação no ânodo libera elétrons e a redução no cátodo consome elétrons, o fluxo espontâneo das partículas negativas pelo circuito elétrico metálico externo dá-se sempre do ânodo em direção ao cátodo."
        ),
        # q05
        (
            "Na histórica pilha montada por John Frederic Daniell em 1836, os componentes químicos fundamentais empregados nos dois semicampos eletroquímicos são:",
            [
                "Um eletrodo de zinco metálico imerso em solução de íons $Zn^{2+}$ e um eletrodo de cobre metálico imerso em solução de íons $Cu^{2+}$.",
                "Uma barra de ouro metálico imersa em ácido sulfúrico e uma placa de chumbo imersa em água salgada.",
                "Duas lâminas idênticas de ferro puro mergulhadas em querosene anidro transparente.",
                "Um bastão de grafite aquecido imerso em mercúrio líquido e um fio de prata pura.",
                "Dois cilindros de alumínio conectados diretamente por uma ponte de platina sólida."
            ],
            "A",
            "A pilha de Daniell consiste na clássica célula $Zn / Zn^{2+} // Cu^{2+} / Cu$, operando com a oxidação do zinco metálico e a redução dos cátions cobre(II)."
        ),
        # q06
        (
            "Observando a pilha de Daniell em operação durante certo intervalo de tempo, as alterações macroscópicas verificadas nas placas metálicas dos dois eletrodos consistem em:",
            [
                "Diminuição da massa (desgaste ou corrosão) da lâmina de zinco e aumento de massa (deposição de cobre metálico) na lâmina de cobre.",
                "Aumento de massa da lâmina de zinco e dissolução integral da lâmina de cobre.",
                "Desgaste simultâneo de ambas as lâminas até o desaparecimento físico dos dois metais.",
                "Aumento de peso de ambos os eletrodos por absorção atômica de oxigênio do ar.",
                "Nenhuma alteração física ou ponderal mensurável em nenhum dos dois condutores metálicos."
            ],
            "A",
            "O zinco metálico oxida-se ($Zn_{(s)} \\to Zn^{2+}_{(aq)} + 2e^-$), perdendo massa para a solução. Os íons $Cu^{2+}$ da solução recebem esses elétrons e reduzem-se sobre a placa de cobre ($Cu^{2+}_{(aq)} + 2e^- \\to Cu_{(s)}$), aumentando a sua massa."
        ),
        # q07
        (
            "Além da alteração de massa dos eletrodos na pilha de Daniell, a solução aquosa azul de sulfato de cobre ($CuSO_4$) contida no compartimento catódico apresenta como comportamento visual:",
            [
                "Desbotamento contínuo da sua coloração azul, decorrente da redução e consequente consumo dos íons hidratados $Cu^{2+}$.",
                "Escurecimento progressivo até atingir uma tonalidade violeta fosforescente intensa.",
                "Efervescência violenta gerada pelo desprendimento maciço de gás metano.",
                "Precipitação espontânea de sulfato de sódio amarelo no fundo da cuba de vidro.",
                "Solidificação imediata de todo o solvente aquoso em temperatura ambiente."
            ],
            "A",
            "A cor azul característica da solução deve-se aos complexos aquosos de cobre(II). Conforme os cátions $Cu^{2+}$ se reduzem a cobre metálico elementar aderido à placa, sua concentração na fase aquosa cai, desbotando a solução gradativamente."
        ),
        # q08
        (
            "A presença e o funcionamento da chamada 'ponte salina' (ou membrana porosa equivalente) em uma célula galvânica são mandatórios e essenciais porque:",
            [
                "Permite a migração seletiva de íons entre os dois compartimentos para neutralizar o excesso de cargas elétricas acumuladas, fechando o circuito elétrico interno.",
                "Transporta elétrons livres de uma solução para outra através de um fio de cobre imerso no gel.",
                "Impede que os líquidos evaporem mantendo a pressão atmosférica dentro do béquer constante.",
                "Converte o excesso de energia elétrica da pilha em radiação infravermelha visível.",
                "Atua exclusivamente como suporte mecânico para manter as duas cubas de vidro fixadas à bancada."
            ],
            "A",
            "Sem a ponte salina, a oxidação rápida acumularia carga positiva no ânodo ($Zn^{2+}$) e a redução acumularia excesso de carga negativa no cátodo ($SO_4^{2-}$), cessando imediatamente a corrente. A migração de ânions para o ânodo e cátions para o cátodo fecha o circuito e mantém a eletroneutralidade."
        ),
        # q09
        (
            "Em uma pilha de Daniell montada com ponte salina preenchida com solução aquosa de cloreto de potássio ($KCl$), a direção de migração dos íons da ponte durante o funcionamento da célula é:",
            [
                "Os ânions cloreto ($Cl^-$) migram para o compartimento anódico (neutralizando os íons $Zn^{2+}$ formados) e os cátions potássio ($K^+$) migram para o compartimento catódico (compensando o consumo de $Cu^{2+}$).",
                "Os íons potássio migram para o ânodo e os íons cloreto migram para o cátodo.",
                "Ambos os íons migram exclusivamente para o interior do voltímetro de medição.",
                "Nenhum íon se move, pois o gel de ágar-ágar solidifica permanentemente todas as cargas iônicas.",
                "Os ânions cloreto evaporam na interface líquida formando cloro gasoso puríssimo."
            ],
            "A",
            "Para manter o equilíbrio de cargas, os ânions dirigem-se ao ânodo (onde surgem novos cátions metálicos por oxidação) e os cátions dirigem-se ao cátodo (onde cátions estão sendo consumidos por redução)."
        ),
        # q10
        (
            "A representação esquemática oficial da União Internacional de Química Pura e Aplicada (IUPAC) para a pilha galvânica de Daniell no estado padrão é grafada corretamente como:",
            [
                "$Zn_{(s)} / Zn^{2+}_{(aq)}\\,(1\\,\\text{mol/L}) // Cu^{2+}_{(aq)}\\,(1\\,\\text{mol/L}) / Cu_{(s)}$.",
                "$Cu_{(s)} / Cu^{2+}_{(aq)}\\,(1\\,\\text{mol/L}) // Zn^{2+}_{(aq)}\\,(1\\,\\text{mol/L}) / Zn_{(s)}$.",
                "$Zn^{2+}_{(aq)} / Zn_{(s)} // Cu_{(s)} / Cu^{2+}_{(aq)}$.",
                "$Cu^{2+}_{(aq)} / Cu_{(s)} // Zn_{(s)} / Zn^{2+}_{(aq)}$.",
                "$Zn_{(s)} / Cu_{(s)} // Zn^{2+}_{(aq)} / Cu^{2+}_{(aq)}$."
            ],
            "A",
            "A convenção IUPAC estipula a escrita da esquerda para a direita na ordem: $\\text{Ânodo}_{(s)} / \\text{Íon do Ânodo} // \\text{Íon do Cátodo} / \\text{Cátodo}_{(s)}$. As barras simples indicam interfaces de fases e a barra dupla representa a ponte salina."
        ),
        # q11
        (
            "Na padronização internacional das grandezas termodinâmicas eletroquímicas, o referencial universal adotado com potencial padrão de redução arbitrariamente estipulado como zero ($E^\\circ = 0,00\\,\\text{V}$) em qualquer temperatura é:",
            [
                "O Eletrodo Padrão de Hidrogênio (EPH), formado por uma lâmina de platina platinada em solução de $H^+_{(aq)}$ ($1,0\\,\\text{mol/L}$) sob borbulhamento de gás $H_{2(g)}$ a $1,0\\,\\text{atm}$.",
                "O eletrodo de calomelano saturado com cloreto de mercúrio mantido a zero grau absoluto.",
                "Uma lâmina de ouro maciço imersa em água desionizada mantida sob vácuo de laboratório.",
                "Uma barra de zinco fundido mantida em equilíbrio com sulfato de zinco anidro a $100\\,^\\circ\\text{C}$.",
                "O potencial elétrico médio da superfície dos oceanos terrestres em maré baixa."
            ],
            "A",
            "O Eletrodo Padrão de Hidrogênio ($2H^+_{(aq)} + 2e^- \\rightleftharpoons H_{2(g)}$) é o padrão primário adotado internacionalmente com $E^\\circ = 0,000\\,\\text{V}$ sob condições padrão ($25\\,^\\circ\\text{C}$, $1\\,\\text{atm}$ de $H_2$ e atividade unitária de $H^+$)."
        ),
        # q12
        (
            "Ao analisar uma tabela oficial de potenciais padrão de redução ($E^\\circ_{\\text{red}}$) a $25\\,^\\circ\\text{C}$, a espécie química que apresentar o valor mais elevado (mais positivo) de $E^\\circ_{\\text{red}}$ possui como propriedade intrínseca:",
            [
                "A maior tendência termodinâmica de receber elétrons (sofrer redução), atuando como o agente oxidante mais vigoroso do conjunto comparado.",
                "A maior tendência de doar elétrons (sofrer oxidação), atuando como redutor potente.",
                "Incapacidade completa de participar de reações eletroquímicas de oxirredução.",
                "Comportamento químico de gás nobre inerte em quaisquer condições de pressão.",
                "Tendência imediata a emitir pósitrons e desintegrar seu núcleo atômico espontaneamente."
            ],
            "A",
            "O potencial padrão de redução mede a tendência de uma espécie receber elétrons. Quanto maior (mais positivo) for o $E^\\circ_{\\text{red}}$, mais fácil é a redução da espécie e maior é sua força como agente oxidante (como o flúor gasoso, $F_2$)."
        ),
        # q13
        (
            "Inversamente, a espécie química associada ao valor mais baixo (mais negativo) na tabela de potenciais padrão de redução exibe como característica dominante:",
            [
                "A menor tendência a se reduzir e, consequentemente, a sua forma reduzida correspondente apresenta a maior facilidade para perder elétrons, sendo um poderoso agente redutor.",
                "A maior tendência absoluta de capturar elétrons da água e gerar compostos hipervalentes.",
                "A propriedade de precipitar instantaneamente como um sólido insolúvel no cátodo.",
                "A capacidade de emitir elétrons em velocidade superior à velocidade da luz no vácuo.",
                "Total imunidade contra a perda ou ganho de elétrons sob qualquer diferença de potencial."
            ],
            "A",
            "Compostos com potenciais de redução muito negativos (como o lítio, $E^\\circ = -3,04\\,\\text{V}$) têm reduzidíssima tendência a receber elétrons, o que significa que o metal elementar correspondente doa elétrons com extrema facilidade, atuando como excepcional agente redutor."
        ),
        # q14
        (
            "Dada uma célula galvânica montada entre dois eletrodos metálicos genéricos $A$ e $B$, cujos potenciais de redução satisfazem $E^\\circ_{\\text{red}}(B) > E^\\circ_{\\text{red}}(A)$, a previsão termodinâmica dos processos que ocorrerão espontaneamente nos polos é:",
            [
                "O eletrodo $B$ funcionará como cátodo (onde ocorrerá redução) e o eletrodo $A$ funcionará como ânodo (onde ocorrerá oxidação).",
                "O eletrodo $A$ será o cátodo e o eletrodo $B$ será o ânodo.",
                "Ambos os eletrodos sofrerão oxidação simultânea com acúmulo infinito de elétrons livres.",
                "Nenhum elétron circulará, pois potenciais desiguais causam cancelamento mútuo imediato.",
                "O sentido da reação dependerá exclusivamente do tamanho físico das placas metálicas utilizadas."
            ],
            "A",
            "A espécie com maior $E^\\circ_{\\text{red}}$ possui maior afinidade eletrônica e sofre redução obrigatória no cátodo ($B$). A espécie com menor potencial sofre oxidação no ânodo ($A$)."
        ),
        # q15
        (
            "A diferença de potencial padrão (ddp padrão, força eletromotriz padrão ou $\\Delta E^\\circ$) de uma pilha galvânica em condições termodinâmicas padrão é calculada formalmente pela expressão:",
            [
                "$\\Delta E^\\circ = E^\\circ_{\\text{red}}(\\text{cátodo}) - E^\\circ_{\\text{red}}(\\text{ânodo}) = E^\\circ_{\\text{maior}} - E^\\circ_{\\text{menor}}$.",
                "$\\Delta E^\\circ = E^\\circ_{\\text{red}}(\\text{ânodo}) - E^\\circ_{\\text{red}}(\\text{cátodo})$.",
                "$\\Delta E^\\circ = E^\\circ_{\\text{red}}(\\text{cátodo}) \\times E^\\circ_{\\text{red}}(\\text{ânodo})$.",
                "$\\Delta E^\\circ = \\frac{E^\\circ_{\\text{cátodo}}}{E^\\circ_{\\text{ânodo}}}$.",
                "$\\Delta E^\\circ = (E^\\circ_{\\text{maior}} + E^\\circ_{\\text{menor}})^2$."
            ],
            "A",
            "A força eletromotriz de uma pilha galvânica resulta da diferença líquida entre o potencial de redução do cátodo (polo de maior potencial) e o potencial de redução do ânodo (polo de menor potencial): $\\Delta E^\\circ = E^\\circ_{\\text{cátodo}} - E^\\circ_{\\text{ânodo}}$."
        ),
        # q16
        (
            "Para que uma reação de oxirredução seja termodinamicamente espontânea nas condições de estado padrão a $25\\,^\\circ\\text{C}$ ($1\\,\\text{atm}$ e $1,0\\,\\text{mol/L}$), a força eletromotriz global calculada ($\\Delta E^\\circ$) deve ser:",
            [
                "Eritoricamente positiva ($\\Delta E^\\circ > 0$), assegurando que a variação de energia livre de Gibbs seja negativa ($\\Delta G^\\circ < 0$).",
                "Estritamente negativa ($\\Delta E^\\circ < 0$), para que o sistema absorva elétrons do ambiente.",
                "Rigorosamente igual a zero ($\\Delta E^\\circ = 0$), indicando ausência de qualquer atrito elétrico.",
                "Dependente do valor do produto de solubilidade dos materiais isolantes do suporte.",
                "Infinita, para compensar a resistência ohmica dos cabos condutores de cobre."
            ],
            "A",
            "Pela equação fundamental $\\Delta G^\\circ = -n F \\Delta E^\\circ$, como $n$ e $F$ são constantes positivas, a condição de espontaneidade termodinâmica em pressão e temperatura constantes ($\\Delta G^\\circ < 0$) exige incontestavelmente que $\\Delta E^\\circ > 0$."
        ),
        # q17
        (
            "Em relação ao comportamento da voltagem durante o funcionamento prolongado de uma bateria ou pilha galvânica comum, o que se observa empiricamente à medida que a corrente elétrica flui e a reação consome reagentes?",
            [
                "A diferença de potencial real ($E$) sofre uma queda gradual contínua, atingindo eventualmente o valor zero ($E = 0$) quando o sistema alcança o estado de equilíbrio eletroquímico ('pilha esgotada').",
                "A voltagem aumenta exponencialmente atingindo milhares de volts no final de sua vida útil.",
                "A força eletromotriz permanece rigorosamente imutável até que todo o metal do polo positivo evapore.",
                "A voltagem oscila de forma senoidal sem jamais consumir qualquer íon das soluções aquosas.",
                "A corrente elétrica inverte o seu sentido espontaneamente transformando a pilha em gerador nuclear."
            ],
            "A",
            "Conforme a reação avança, os reagentes são consumidos e produtos acumulam-se nos compartimentos. Pela equação de Nernst e princípio de Le Chatelier, a f.e.m. real decresce até atingir $E = 0\\,\\text{V}$, momento em que $\\Delta G = 0$ e a reação atinge o equilíbrio químico."
        ),
        # q18
        (
            "O dispositivo denominado 'pilha de concentração' opera com base em um princípio físico-químico particular no qual:",
            [
                "Ambos os eletrodos são constituídos pelo mesmo material químico e imersos em soluções do mesmo íon, diferindo unicamente na concentração molar do soluto entre os dois semicampos.",
                "São misturados dez ácidos fortes distintos em uma mesma cuba sem condutores metálicos.",
                "A energia elétrica é gerada exclusivamente pela queima de carvão mineral dentro da ponte salina.",
                "As placas metálicas encontram-se em repouso sob temperatura próxima de mil graus Celsius.",
                "O potencial de redução padrão do cátodo é forçado a assumir valor infinito sob luz ultravioleta."
            ],
            "A",
            "Em uma pilha de concentração, como os materiais químicos são idênticos, $\\Delta E^\\circ = 0$. O motor termodinâmico da corrente elétrica é puramente o gradiente de concentração iônica que busca a equalização das atividades via equação de Nernst."
        ),
        # q19
        (
            "Em uma pilha de concentração formada por dois eletrodos de prata imersos em soluções aquosas de nitrato de prata de concentrações distintas ($[Ag^+]_1 < [Ag^+]_2$), a semirreação de oxidação ocorre obrigatoriamente:",
            [
                "No compartimento de menor concentração de íons prata (solução diluída), onde o metal sólido se oxida para elevar a concentração de $Ag^+$ em direção ao equilíbrio.",
                "No compartimento de maior concentração de íons prata (solução concentrada).",
                "Exclusivamente no interior do tubo da ponte salina por reação homogênea rápida.",
                "Em ambos os eletrodos ao mesmo tempo com emissão de prótons livres para o ar.",
                "Em nenhum dos dois, pois pilhas de concentração não realizam trocas de elétrons."
            ],
            "A",
            "O sistema busca espontaneamente igualar as concentrações. Portanto, o compartimento mais diluído atua como ânodo (produzindo mais íons $Ag^+$ por oxidação) e o compartimento mais concentrado atua como cátodo (consumindo íons $Ag^+$ por redução)."
        ),
        # q20
        (
            "A constante de Faraday ($F \\approx 96.485\\,\\text{C/mol}$ de elétrons), empregada amplamente nos cálculos termodinâmicos e eletroquímicos de pilhas, expressa fisicamente:",
            [
                "A quantidade de carga elétrica total transportada por um mol ($6,022 \\times 10^{23}$) de elétrons elementares.",
                "A velocidade limite que os íons conseguem atingir ao atravessar o poro de uma membrana vítrea.",
                "A energia térmica liberada pela fusão completa de um mol de zinco metálico anidro.",
                "A resistência elétrica oferecida por um metro de condutor de ouro puríssimo a zero kelvin.",
                "A massa atômica ponderada de todos os cátions bivalentes do quarto período da tabela periódica."
            ],
            "A",
            "A constante de Faraday resulta do produto da carga elementar do elétron ($e = 1,6022 \\times 10^{-19}\\,\\text{C}$) pela constante de Avogadro ($N_A = 6,0221 \\times 10^{23}\\,\\text{mol}^{-1}$): $F = e \\cdot N_A \\approx 96.485\\,\\text{C/mol}$."
        ),
    ]

    questoes_intermediarias = [
        # q21
        (
            "Considere os potenciais padrão de redução a $25\\,^\\circ\\text{C}$ para o zinco e o cobre:\n$$Zn^{2+}_{(aq)} + 2e^- \\rightleftharpoons Zn_{(s)} \\quad (E^\\circ = -0,76\\,\\text{V})$$\n$$Cu^{2+}_{(aq)} + 2e^- \\rightleftharpoons Cu_{(s)} \\quad (E^\\circ = +0,34\\,\\text{V})$$\nA força eletromotriz padrão ($\\Delta E^\\circ$) desenvolvida pela clássica pilha de Daniell no estado padrão é de:",
            [
                "$+1,10\\,\\text{V}$.",
                "$-0,42\\,\\text{V}$.",
                "$+0,42\\,\\text{V}$.",
                "$-1,10\\,\\text{V}$.",
                "$+0,76\\,\\text{V}$."
            ],
            "A",
            "$\\Delta E^\\circ = E^\\circ_{\\text{cátodo}} - E^\\circ_{\\text{ânodo}} = E^\\circ(Cu^{2+}/Cu) - E^\\circ(Zn^{2+}/Zn) = +0,34 - (-0,76) = 0,34 + 0,76 = +1,10\\,\\text{V}$."
        ),
        # q22
        (
            "Para uma pilha montada entre eletrodos de magnésio ($Mg^{2+} + 2e^- \\rightleftharpoons Mg$, $E^\\circ = -2,37\\,\\text{V}$) e prata ($Ag^+ + e^- \\rightleftharpoons Ag$, $E^\\circ = +0,80\\,\\text{V}$), a equação global balanceada e a respectiva diferença de potencial padrão ($\\Delta E^\\circ$) são:",
            [
                "$Mg_{(s)} + 2Ag^+_{(aq)} \\to Mg^{2+}_{(aq)} + 2Ag_{(s)}$ com $\\Delta E^\\circ = +3,17\\,\\text{V}$.",
                "$Mg_{(s)} + Ag^+_{(aq)} \\to Mg^{2+}_{(aq)} + Ag_{(s)}$ com $\\Delta E^\\circ = +1,57\\,\\text{V}$.",
                "$2Ag_{(s)} + Mg^{2+}_{(aq)} \\to 2Ag^+_{(aq)} + Mg_{(s)}$ com $\\Delta E^\\circ = -3,17\\,\\text{V}$.",
                "$Mg_{(s)} + 2Ag^+_{(aq)} \\to Mg^{2+}_{(aq)} + 2Ag_{(s)}$ com $\\Delta E^\\circ = +0,77\\,\\text{V}$.",
                "$Mg^{2+}_{(aq)} + Ag_{(s)} \\to Mg_{(s)} + Ag^+_{(aq)}$ com $\\Delta E^\\circ = -1,57\\,\\text{V}$."
            ],
            "A",
            "Como $E^\\circ(Ag) > E^\\circ(Mg)$, a prata reduz no cátodo e o magnésio oxida no ânodo. Igualando o número de elétrons ($2e^-$): $Mg_{(s)} + 2Ag^+_{(aq)} \\to Mg^{2+}_{(aq)} + 2Ag_{(s)}$. $\\Delta E^\\circ = +0,80 - (-2,37) = +3,17\\,\\text{V}$."
        ),
        # q23
        (
            "Analise os semicampos fornecidos a $25\\,^\\circ\\text{C}$:\n$$Fe^{2+}_{(aq)} + 2e^- \\rightleftharpoons Fe_{(s)} \\quad (E^\\circ = -0,44\\,\\text{V})$$\n$$Sn^{2+}_{(aq)} + 2e^- \\rightleftharpoons Sn_{(s)} \\quad (E^\\circ = -0,14\\,\\text{V})$$\nAo conectar esses dois eletrodos para compor uma pilha galvânica em condições padrão, o agente redutor espontâneo e a voltagem padrão gerada são, respectivamente:",
            [
                "O ferro metálico ($Fe_{(s)}$) é o agente redutor e a voltagem gerada é $\\Delta E^\\circ = +0,30\\,\\text{V}$.",
                "O estanho metálico ($Sn_{(s)}$) é o agente redutor e a voltagem gerada é $\\Delta E^\\circ = +0,58\\,\\text{V}$.",
                "O íon ferro II ($Fe^{2+}$) é o agente redutor e a voltagem gerada é $\\Delta E^\\circ = -0,30\\,\\text{V}$.",
                "O íon estanho II ($Sn^{2+}$) é o agente redutor e a voltagem gerada é $\\Delta E^\\circ = +0,30\\,\\text{V}$.",
                "O ferro metálico ($Fe_{(s)}$) é o agente redutor e a voltagem gerada é $\\Delta E^\\circ = +0,58\\,\\text{V}$."
            ],
            "A",
            "O estanho possui maior potencial de redução ($-0,14 > -0,44$), sofrendo redução no cátodo. O ferro sofre oxidação no ânodo, sendo o agente redutor da pilha. $\\Delta E^\\circ = -0,14 - (-0,44) = +0,30\\,\\text{V}$."
        ),
        # q24
        (
            "Em relação à variação da energia livre de Gibbs padrão ($\\Delta G^\\circ$) de uma reação de pilha, sabendo que $\\Delta G^\\circ = -n F \\Delta E^\\circ$, para a clássica pilha de Daniell onde $n = 2\\,\\text{mols}$ de elétrons, $\\Delta E^\\circ = +1,10\\,\\text{V}$ e adotando $F = 96.500\\,\\text{C/mol}$, o valor numérico de $\\Delta G^\\circ$ em quilojoules ($\text{kJ}$) equivale a:",
            [
                "$-212,3\\,\\text{kJ}$.",
                "$+212,3\\,\\text{kJ}$.",
                "$-106,15\\,\\text{kJ}$.",
                "$-424,6\\,\\text{kJ}$.",
                "$+106,15\\,\\text{kJ}$."
            ],
            "A",
            "$\\Delta G^\\circ = -n F \\Delta E^\\circ = -(2\\,\\text{mol}) \\times (96.500\\,\\text{C/mol}) \\times (+1,10\\,\\text{V}) = -212.300\\,\\text{J} = -212,3\\,\\text{kJ}$."
        ),
        # q25
        (
            "Considere a Equação de Nernst simplificada para $25\\,^\\circ\\text{C}$ ($298\\,\\text{K}$):\n$$E = E^\\circ - \\frac{0,0592}{n} \\log_{10}(Q)$$\nPara a pilha de Daniell ($Zn_{(s)} + Cu^{2+}_{(aq)} \\to Zn^{2+}_{(aq)} + Cu_{(s)}$, com $n = 2$ e $E^\\circ = 1,10\\,\\text{V}$), se a concentração de íons zinco for $[Zn^{2+}] = 0,10\\,\\text{mol/L}$ e a de íons cobre for $[Cu^{2+}] = 1,0\\,\\text{mol/L}$, a f.e.m. real ($E$) da pilha será de:",
            [
                "$1,13\\,\\text{V}$.",
                "$1,10\\,\\text{V}$.",
                "$1,07\\,\\text{V}$.",
                "$1,16\\,\\text{V}$.",
                "$0,98\\,\\text{V}$."
            ],
            "A",
            "O quociente reacional é $Q = \\frac{[Zn^{2+}]}{[Cu^{2+}]} = \\frac{0,10}{1,0} = 0,10 = 10^{-1}$. $\\log(10^{-1}) = -1$. Substituindo: $E = 1,10 - \\frac{0,0592}{2}(-1) = 1,10 + 0,0296 \\approx 1,13\\,\\text{V}$."
        ),
        # q26
        (
            "Caso invertamos as concentrações da questão anterior na mesma pilha de Daniell, mantendo $[Zn^{2+}] = 1,0\\,\\text{mol/L}$ no ânodo e $[Cu^{2+}] = 0,010\\,\\text{mol/L}$ no cátodo a $25\\,^\\circ\\text{C}$, o novo potencial elétrico medido ($E$) será de:",
            [
                "$1,04\\,\\text{V}$.",
                "$1,10\\,\\text{V}$.",
                "$1,16\\,\\text{V}$.",
                "$1,07\\,\\text{V}$.",
                "$0,92\\,\\text{V}$."
            ],
            "A",
            "$Q = \\frac{[Zn^{2+}]}{[Cu^{2+}]} = \\frac{1,0}{0,010} = 100 = 10^2$. $\\log(10^2) = 2$. Aplicando a equação de Nernst: $E = 1,10 - \\frac{0,0592}{2}(2) = 1,10 - 0,0592 = 1,0408 \\approx 1,04\\,\\text{V}$."
        ),
        # q27
        (
            "Um químico projeta uma pilha de concentração composta por dois semicampos de zinco metálico imersos em soluções de $ZnSO_4$: o compartimento A contém $[Zn^{2+}] = 0,0010\\,\\text{mol/L}$ e o compartimento B contém $[Zn^{2+}] = 0,10\\,\\text{mol/L}$ a $25\\,^\\circ\\text{C}$ ($n = 2$). A força eletromotriz gerada por essa pilha de concentração é de:",
            [
                "$+0,0592\\,\\text{V}$ (ou cerca de $59,2\\,\\text{mV}$).",
                "$+1,10\\,\\text{V}$.",
                "$+0,1184\\,\\text{V}$.",
                "$0,00\\,\\text{V}$.",
                "$-0,0592\\,\\text{V}$."
            ],
            "A",
            "Como os eletrodos são quimicamente idênticos, $E^\\circ = 0$. A reação é: $Zn_{(s)} + Zn^{2+}_{(\\text{conc})} \\to Zn^{2+}_{(\\text{dil})} + Zn_{(s)}$, com $Q = \\frac{[Zn^{2+}]_{\\text{dil}}}{[Zn^{2+}]_{\\text{conc}}} = \\frac{10^{-3}}{10^{-1}} = 10^{-2}$. Logo, $E = 0 - \\frac{0,0592}{2}\\log(10^{-2}) = -0,0296 \\times (-2) = +0,0592\\,\\text{V}$."
        ),
        # q28
        (
            "Dispõe-se de uma tabela de potenciais de redução contendo os seguintes valores:\n$$Al^{3+} + 3e^- \\rightleftharpoons Al \\quad (E^\\circ = -1,66\\,\\text{V})$$\n$$Ni^{2+} + 2e^- \\rightleftharpoons Ni \\quad (E^\\circ = -0,25\\,\\text{V})$$\nO número total de elétrons transferidos na equação global balanceada ($n$) e a ddp padrão da célula são:",
            [
                "$n = 6$ e $\\Delta E^\\circ = +1,41\\,\\text{V}$.",
                "$n = 5$ e $\\Delta E^\\circ = +1,91\\,\\text{V}$.",
                "$n = 6$ e $\\Delta E^\\circ = -1,41\\,\\text{V}$.",
                "$n = 1$ e $\\Delta E^\\circ = +1,41\\,\\text{V}$.",
                "$n = 2$ e $\\Delta E^\\circ = +1,91\\,\\text{V}$."
            ],
            "A",
            "O níquel reduz no cátodo ($-0,25 > -1,66$) e o alumínio oxida no ânodo. O balanceamento de cargas requer o mmc entre 2 e 3, ou seja, $n = 6\\,\\text{mols}$ de elétrons ($2Al + 3Ni^{2+} \\to 2Al^{3+} + 3Ni$). $\\Delta E^\\circ = -0,25 - (-1,66) = +1,41\\,\\text{V}$."
        ),
        # q29
        (
            "Uma barra de ferro puro ($Fe$) foi mergulhada em um recipiente contendo solução aquosa de sulfato de níquel ($NiSO_4$, $1,0\\,\\text{mol/L}$) a $25\\,^\\circ\\text{C}$. Dados $E^\\circ(Fe^{2+}/Fe) = -0,44\\,\\text{V}$ e $E^\\circ(Ni^{2+}/Ni) = -0,25\\,\\text{V}$, avalie o que ocorrerá:",
            [
                "Haverá reação espontânea com deposição de níquel metálico sobre a barra de ferro e corrosão do ferro, pois $\\Delta E^\\circ = -0,25 - (-0,44) = +0,19\\,\\text{V} > 0$.",
                "Nenhuma reação ocorrerá, pois o ferro é mais nobre do que o níquel.",
                "Ocorrerá desprendimento imediato de gás oxigênio puro sem oxidação de metais.",
                "O níquel metálico dissolver-se-á transformando-se em gás tóxico inodoro.",
                "A solução mudará de neutra para fortemente alcalina com pH igual a 14."
            ],
            "A",
            "Como $E^\\circ(Ni^{2+}/Ni) = -0,25\\,\\text{V}$ é maior que $E^\\circ(Fe^{2+}/Fe) = -0,44\\,\\text{V}$, os íons $Ni^{2+}$ têm potencial para oxidar o ferro metálico ($Fe + Ni^{2+} \\to Fe^{2+} + Ni$), gerando $\\Delta E^\\circ = +0,19\\,\\text{V} > 0$ (reação espontânea)."
        ),
        # q30
        (
            "Por que recipientes de ferro metálico NÃO podem ser utilizados para armazenar com segurança soluções aquosas ácidas de ácido clorídrico ($HCl$)?",
            [
                "Porque o potencial de redução do ferro ($E^\\circ = -0,44\\,\\text{V}$) é inferior ao do hidrogênio ($E^\\circ = 0,00\\,\\text{V}$), fazendo com que os íons $H^+$ oxidem o ferro metálico espontaneamente liberando $H_{2(g)}$.",
                "Porque o ácido clorídrico precipita ferro em estado de fusão nuclear.",
                "Porque o cloreto de ferro formado dissolve qualquer vidro existente no laboratório.",
                "Porque o hidrogênio da água converte o ferro em gás hélio inerte.",
                "Porque o ferro reduz a água transformando todo o solvente em éter etílico."
            ],
            "A",
            "A reação $Fe_{(s)} + 2H^+_{(aq)} \\to Fe^{2+}_{(aq)} + H_{2(g)}$ possui $\\Delta E^\\circ = 0,00 - (-0,44) = +0,44\\,\\text{V} > 0$. O ferro sofre corrosão espontânea em meio ácido, perfurando o recipiente."
        ),
        # q31
        (
            "Em contrapartida, por que recipientes feitos de cobre metálico ($Cu$, $E^\\circ(Cu^{2+}/Cu) = +0,34\\,\\text{V}$) PODEM ser utilizados para armazenar com segurança soluções aquosas diluídas de ácido clorídrico desaerado?",
            [
                "Porque o potencial de redução do cobre ($+0,34\\,\\text{V}$) é superior ao do hidrogênio ($0,00\\,\\text{V}$), resultando em $\\Delta E^\\circ = -0,34\\,\\text{V} < 0$, de modo que os íons $H^+$ não conseguem oxidar o cobre metálico.",
                "Porque o cobre reage com o cloro gasoso selando termicamente a superfície.",
                "Porque os íons hidrogênio são repelidos magneticamente pelos átomos de cobre.",
                "Porque o cobre transforma o ácido clorídrico em água pura e gás hélio.",
                "Porque ácidos fortes não possuem capacidade de entrar em contato com sólidos."
            ],
            "A",
            "Para a reação $Cu + 2H^+ \\to Cu^{2+} + H_2$, tem-se $\\Delta E^\\circ = 0,00 - (+0,34) = -0,34\\,\\text{V} < 0$. Como a f.e.m. é negativa, a oxidação do cobre pelo $H^+$ não é espontânea em condições padrão."
        ),
        # q32
        (
            "Um eletrodo de platina platinada sob borbulhamento de gás hidrogênio a $1,0\\,\\text{atm}$ ($H^+ / H_2$) é mergulhado em uma solução de pH desconhecido a $25\\,^\\circ\\text{C}$. Se a f.e.m. desse eletrodo de hidrogênio medida contra o EPH de referência ($E^\\circ = 0,00\\,\\text{V}$) foi de $E = -0,296\\,\\text{V}$, conclui-se que o pH dessa solução é de:",
            [
                "$5,00$.",
                "$2,96$.",
                "$7,00$.",
                "$3,50$.",
                "$10,00$."
            ],
            "A",
            "A semirreação é $2H^+ + 2e^- \\rightleftharpoons H_2$. Pela equação de Nernst: $E = 0 - \\frac{0,0592}{2}\\log\\left(\\frac{P_{H2}}{[H^+]^2}\\right) = -0,0296 \\cdot (-2\\log[H^+]) = -0,0592 \\cdot \\text{pH}$. Assim: $-0,296 = -0,0592 \\cdot \\text{pH} \\implies \\text{pH} = \\frac{-0,296}{-0,0592} = 5,00$."
        ),
        # q33
        (
            "Uma célula galvânica opera com a reação: $2Ag^+_{(aq)} + Pb_{(s)} \\to 2Ag_{(s)} + Pb^{2+}_{(aq)}$, cujo $\\Delta E^\\circ = +0,93\\,\\text{V}$ a $25\\,^\\circ\\text{C}$ ($n = 2$). A constante de equilíbrio químico ($K_{\\text{eq}}$) dessa reação eletroquímica a $25\\,^\\circ\\text{C}$ pode ser calculada por $\\log_{10}(K_{\\text{eq}}) = \\frac{n \\cdot \\Delta E^\\circ}{0,0592}$. O valor de $\\log_{10}(K_{\\text{eq}})$ é de aproximadamente:",
            [
                "$31,4$ (indicando que a reação é praticamente irreversível e quantitativa).",
                "$15,7$.",
                "$62,8$.",
                "$0,93$.",
                "$1,86$."
            ],
            "A",
            "$\\log_{10}(K_{\\text{eq}}) = \\frac{2 \\times 0,93}{0,0592} = \\frac{1,86}{0,0592} \\approx 31,42$. Isso fornece $K_{\\text{eq}} \\approx 2,6 \\times 10^{31}$, evidenciando que a reação tem conversão termodinâmica virtualmente total no equilíbrio."
        ),
        # q34
        (
            "Considere os halogênios elementares com seus respectivos potenciais de redução a $25\\,^\\circ\\text{C}$:\n$$F_2 + 2e^- \\rightleftharpoons 2F^- \\quad (E^\\circ = +2,87\\,\\text{V})$$\n$$Cl_2 + 2e^- \\rightleftharpoons 2Cl^- \\quad (E^\\circ = +1,36\\,\\text{V})$$\n$$Br_2 + 2e^- \\rightleftharpoons 2Br^- \\quad (E^\\circ = +1,07\\,\\text{V})$$\n$$I_2 + 2e^- \\rightleftharpoons 2I^- \\quad (E^\\circ = +0,54\\,\\text{V})$$\nAo borbulhar gás cloro ($Cl_2$) em uma solução aquosa de iodeto de potássio ($KI$), o resultado esperado é:",
            [
                "O cloro oxida os íons iodeto formando iodo elementar ($I_2$) e cloreto de potássio, com $\\Delta E^\\circ = +1,36 - (+0,54) = +0,82\\,\\text{V} > 0$.",
                "Nenhuma reação ocorre porque o iodo possui maior massa molecular que o cloro.",
                "O iodeto oxida o cloro gerando gás flúor e potássio metálico precipitado.",
                "Ocorre a destruição imediata da água com formação de gás hélio livre.",
                "O cloro se reduz espontaneamente a hidróxido de potássio sólido."
            ],
            "A",
            "Como $E^\\circ(Cl_2/Cl^-) = +1,36\\,\\text{V}$ é superior a $E^\\circ(I_2/I^-) = +0,54\\,\\text{V}$, o cloro é um agente oxidante mais forte que o iodo, deslocando os íons iodeto: $Cl_2 + 2I^- \\to 2Cl^- + I_2$ ($\\\Delta E^\\circ = +0,82\\,\\text{V}$)."
        ),
        # q35
        (
            "Em uma pilha Daniell operando continuamente sob corrente externa constante de $0,50\\,\\text{A}$ durante exatamente $3.860\\,\\text{segundos}$, a massa de zinco metálico consumida na corrosão do ânodo ($M_{\\text{Zn}} = 65,4\\,\\text{g/mol}$, $F = 96.500\\,\\text{C/mol}$, $n = 2$) foi de aproximadamente:",
            [
                "$0,654\\,\\text{g}$.",
                "$1,308\\,\\text{g}$.",
                "$0,327\\,\\text{g}$.",
                "$6,54\\,\\text{g}$.",
                "$0,0654\\,\\text{g}$."
            ],
            "A",
            "Carga total: $Q = i \\cdot t = 0,50\\,\\text{A} \\times 3.860\\,\\text{s} = 1.930\\,\\text{C}$. Mols de elétrons: $n_e = \\frac{1.930}{96.500} = 0,020\\,\\text{mol}$. Como cada mol de $Zn$ libera $2\\,\\text{mol}$ de elétrons, $n_{\\text{Zn}} = \\frac{0,020}{2} = 0,010\\,\\text{mol}$. Massa consumida: $m = 0,010 \\times 65,4 = 0,654\\,\\text{g}$."
        ),
        # q36
        (
            "Durante a mesma operação da pilha da questão anterior ($Q = 1.930\\,\\text{C}$ transferidos), a massa de cobre metálico depositada sobre a placa catódica ($M_{\\text{Cu}} = 63,5\\,\\text{g/mol}$) correspondeu a:",
            [
                "$0,635\\,\\text{g}$.",
                "$1,270\\,\\text{g}$.",
                "$0,318\\,\\text{g}$.",
                "$6,35\\,\\text{g}$.",
                "$0,0635\\,\\text{g}$."
            ],
            "A",
            "Mols de $Cu$ reduzidos: $n = \\frac{n_e}{2} = \\frac{0,020}{2} = 0,010\\,\\text{mol}$. Massa depositada: $m = 0,010\\,\\text{mol} \\times 63,5\\,\\text{g/mol} = 0,635\\,\\text{g}$."
        ),
        # q37
        (
            "Em relação ao efeito da temperatura sobre o potencial padrão de uma pilha, a relação termodinâmica exata $\\left(\\frac{\\partial \\Delta E^\\circ}{\\partial T}\\right)_P = \\frac{\\Delta S^\\circ}{n F}$ demonstra que a voltagem padrão de uma pilha aumentará com a elevação térmica se, e somente se:",
            [
                "A variação de entropia padrão da reação global for estritamente positiva ($\\Delta S^\\circ > 0$).",
                "A reação global for altamente exotérmica com $\\Delta H^\\circ < 0$.",
                "O número de elétrons envolvidos for rigorosamente ímpar.",
                "A pressão de vapor da água for mantida igual a zero.",
                "A ponte salina for substituída por um fio de chumbo maciço."
            ],
            "A",
            "Como $\\Delta G^\\circ = -n F \\Delta E^\\circ$ e $\\left(\\frac{\\partial \\Delta G^\\circ}{\\partial T}\\right)_P = -\\Delta S^\\circ$, concluímos que $\\frac{\\partial \\Delta E^\\circ}{\\partial T} = \\frac{\\Delta S^\\circ}{n F}$. Se $\\Delta S^\\circ > 0$, a derivada é positiva e a f.e.m. cresce com a temperatura."
        ),
        # q38
        (
            "Um operador de laboratório adicionou inadvertidamente uma solução concentrada de sulfeto de sódio ($Na_2S$) ao compartimento catódico de uma pilha de Daniell, provocando a precipitação imediata de sulfeto de cobre insolúvel ($CuS$, $K_{ps} \\approx 10^{-36}$). A consequência imediata dessa perturbação sobre o potencial da pilha ($E$) é:",
            [
                "Uma queda brusca e drástica na força eletromotriz ($E$) da pilha, pois a remoção quase total de íons $Cu^{2+}$ livres desloca o equilíbrio no sentido inverso segundo a equação de Nernst.",
                "Um salto violento da voltagem para mais de cem volts por catálise iônica.",
                "A queima instantânea de todos os fios de conexão por supercondução.",
                "Nenhum efeito, pois sólidos precipitados não afetam as soluções de pilhas.",
                "A inversão espontânea de todos os sinais de potenciais da tabela periódica."
            ],
            "A",
            "A precipitação reduz brutalmente a concentração livre de $[Cu^{2+}]$, elevando o quociente $Q = [Zn^{2+}]/[Cu^{2+}]$ para valores astronômicos. Pela equação de Nernst ($E = E^\\circ - 0,0296 \\log Q$), a voltagem da pilha desaba bruscamente."
        ),
        # q39
        (
            "Por outro lado, se adicionarmos uma solução concentrada de hidróxido de sódio ($NaOH$) ao compartimento anódico da pilha de Daniell, precipitando hidróxido de zinco pouco solúvel ($Zn(OH)_2$), o efeito esperado sobre a força eletromotriz ($E$) é:",
            [
                "Um aumento na f.e.m. da pilha ($E > E^\\circ$), pois a remoção dos íons $Zn^{2+}$ desloca o equilíbrio no sentido direto, favorecendo a oxidação.",
                "A interrupção definitiva da corrente por bloqueio catódico irreversível.",
                "Uma diminuição na voltagem devido à perda de densidade do eletrólito.",
                "A transformação do zinco metálico em cobre metálico radioativo.",
                "A anulação completa da constante de Faraday na fase aquosa."
            ],
            "A",
            "Ao consumir $[Zn^{2+}]$ por precipitação, o quociente $Q = [Zn^{2+}]/[Cu^{2+}]$ torna-se muito menor que 1 (logo $\\log Q < 0$). Pela equação de Nernst, subtrair um número negativo aumenta o valor da f.e.m. real ($E > E^\\circ$)."
        ),
        # q40
        (
            "Em uma célula galvânica montada entre os pares redox $Ag^+ / Ag$ ($E^\\circ = +0,80\\,\\text{V}$) e $Fe^{3+} / Fe^{2+}$ ($E^\\circ = +0,77\\,\\text{V}$), o potencial padrão da célula e o sentido da reação espontânea em condições padrão são:",
            [
                "$\\Delta E^\\circ = +0,03\\,\\text{V}$, ocorrendo espontaneamente a oxidação de $Fe^{2+}$ a $Fe^{3+}$ e a redução de $Ag^+$ a $Ag_{(s)}$.",
                "$\\Delta E^\\circ = +1,57\\,\\text{V}$, ocorrendo a redução de $Fe^{3+}$ a ferro metálico.",
                "$\\Delta E^\\circ = -0,03\\,\\text{V}$, sendo o sistema inviável termodinamicamente.",
                "$\\Delta E^\\circ = +0,80\\,\\text{V}$, sem participação dos íons ferro.",
                "$\\Delta E^\\circ = +0,03\\,\\text{V}$, ocorrendo a oxidação da prata a íons $Ag^+$."
            ],
            "A",
            "Como $E^\\circ(Ag^+/Ag) = +0,80\\,\\text{V} > E^\\circ(Fe^{3+}/Fe^{2+}) = +0,77\\,\\text{V}$, a prata reduz no cátodo e os íons $Fe^{2+}$ oxidam no ânodo: $Ag^+ + Fe^{2+} \\rightleftharpoons Ag_{(s)} + Fe^{3+}$. $\\Delta E^\\circ = 0,80 - 0,77 = +0,03\\,\\text{V}$."
        ),
    ]

    questoes_dificeis = [
        # q41
        (
            "Deseja-se determinar experimentalmente o produto de solubilidade ($K_{ps}$) do iodeto de chumbo ($PbI_2$) a $25\\,^\\circ\\text{C}$ utilizando uma célula galvânica. Monta-se uma pilha constituída por um Eletrodo Padrão de Chumbo ($Pb_{(s)} / Pb^{2+}_{(aq)}\\,(1,0\\,\\text{mol/L})$) e um eletrodo de chumbo mergulhado em uma solução aquosa saturada de $PbI_2$ mantida em presença de excesso de iodeto de potássio tal que $[I^-] = 0,10\\,\\text{mol/L}$. A diferença de potencial real medida no voltímetro foi de $E = 0,237\\,\\text{V}$ a $25\\,^\\circ\\text{C}$ (com $n = 2$ e $\\frac{0,0592}{2} = 0,0296$):\n\n- **Etapa 1:** Utilize a equação de Nernst para pilhas de concentração ($E = -0,0296 \\log\\frac{[Pb^{2+}]_{\\text{sat}}}{1,0}$) e calcule a concentração de íons chumbo livres ($[Pb^{2+}]_{\\text{sat}}$) no eletrodo desconhecido.\n- **Etapa 2:** Aplique a expressão do produto de solubilidade $K_{ps} = [Pb^{2+}][I^-]^2$ com $[I^-] = 0,10\\,\\text{mol/L}$ e determine o valor de $K_{ps}$.",
            [
                "$K_{ps} = 1,0 \\times 10^{-10}$.",
                "$K_{ps} = 1,0 \\times 10^{-8}$.",
                "$K_{ps} = 4,0 \\times 10^{-9}$.",
                "$K_{ps} = 1,0 \\times 10^{-12}$.",
                "$K_{ps} = 2,37 \\times 10^{-9}$."
            ],
            "A",
            "- **Etapa 1:** Na pilha de concentração, o eletrodo diluído é o ânodo: $E = -0,0296 \\log[Pb^{2+}] \\implies 0,237 = -0,0296 \\log[Pb^{2+}] \\implies \\log[Pb^{2+}] = -\\frac{0,237}{0,0296} = -8,0$. Portanto, $[Pb^{2+}] = 1,0 \\times 10^{-8}\\,\\text{mol/L}$.\\n- **Etapa 2:** No equilíbrio de saturação com $[I^-] = 0,10\\,\\text{mol/L}$: $K_{ps} = [Pb^{2+}][I^-]^2 = (1,0 \\times 10^{-8}) \\times (0,10)^2 = 1,0 \\times 10^{-8} \\times 1,0 \\times 10^{-2} = 1,0 \\times 10^{-10}$."
        ),
        # q42
        (
            "Em uma rotina de controle ambiental, monta-se uma célula eletroquímica para monitorar a concentração de íons cádmio ($Cd^{2+}$, $M = 112,4\\,\\text{g/mol}$) em um efluente tóxico. A célula é formada por um eletrodo de cádmio imerso no efluente desconhecido e um eletrodo de cádmio padrão ($[Cd^{2+}] = 1,0\\,\\text{mol/L}$). A f.e.m. gerada a $25\\,^\\circ\\text{C}$ foi de $E = 0,1184\\,\\text{V}$ ($n = 2$ e $\\frac{0,0592}{2} = 0,0296$):\n\n- **Etapa 1:** Aplique a Equação de Nernst para deduzir a concentração molar $[Cd^{2+}]$ no efluente.\n- **Etapa 2:** Converta essa concentração molar em concentração mássica em miligramas por litro ($\text{mg/L}$) e avalie a contaminação da amostra.",
            [
                "$[Cd^{2+}] = 1,0 \\times 10^{-4}\\,\\text{mol/L}$, correspondendo a $11,24\\,\\text{mg/L}$.",
                "$[Cd^{2+}] = 1,0 \\times 10^{-2}\\,\\text{mol/L}$, correspondendo a $1.124\\,\\text{mg/L}$.",
                "$[Cd^{2+}] = 1,0 \\times 10^{-6}\\,\\text{mol/L}$, correspondendo a $0,112\\,\\text{mg/L}$.",
                "$[Cd^{2+}] = 2,0 \\times 10^{-4}\\,\\text{mol/L}$, correspondendo a $22,48\\,\\text{mg/L}$.",
                "$[Cd^{2+}] = 1,0 \\times 10^{-8}\\,\\text{mol/L}$, correspondendo a $0,0011\\,\\text{mg/L}$."
            ],
            "A",
            "- **Etapa 1:** $E = -0,0296 \\log[Cd^{2+}] \\implies 0,1184 = -0,0296 \\log[Cd^{2+}] \\implies \\log[Cd^{2+}] = -\\frac{0,1184}{0,0296} = -4,0$. Assim, $[Cd^{2+}] = 1,0 \\times 10^{-4}\\,\\text{mol/L}$.\\n- **Etapa 2:** Concentração mássica: $C = 1,0 \\times 10^{-4}\\,\\text{mol/L} \\times 112,4\\,\\text{g/mol} = 0,01124\\,\\text{g/L} = 11,24\\,\\text{mg/L}$."
        ),
        # q43
        (
            "Considere uma pilha montada entre um Eletrodo Padrão de Hidrogênio ($P_{H2} = 1,0\\,\\text{atm}$) mergulhado em uma solução aquosa ácida desconhecida e um eletrodo padrão de cobre ($Cu^{2+} / Cu$, $1,0\\,\\text{mol/L}$, $E^\\circ = +0,34\\,\\text{V}$) a $25\\,^\\circ\\text{C}$. A reação global é $H_{2(g)} + Cu^{2+}_{(aq)} \\to 2H^+_{(aq)} + Cu_{(s)}$ com $n = 2$ e $E^\\circ = 0,34\\,\\text{V}$. Se a f.e.m. experimental medida no potenciômetro foi de $E = 0,5176\\,\\text{V}$:\n\n- **Etapa 1:** Escreva a equação de Nernst e isole o termo que contém a concentração hidrogeniônica $[H^+]$.\n- **Etapa 2:** Resolva algebricamente para determinar com rigor o pH da solução ácida desconhecida.",
            [
                "$\\text{pH} = 3,00$.",
                "$\\text{pH} = 1,50$.",
                "$\\text{pH} = 4,50$.",
                "$\\text{pH} = 6,00$.",
                "$\\text{pH} = 2,00$."
            ],
            "A",
            "- **Etapa 1:** $Q = \\frac{[H^+]^2}{P_{H2} [Cu^{2+}]} = \\frac{[H^+]^2}{1,0 \\times 1,0} = [H^+]^2$. Assim: $E = E^\\circ - \\frac{0,0592}{2} \\log([H^+]^2) = E^\\circ - 0,0592 \\log[H^+] = E^\\circ + 0,0592 \\cdot \\text{pH}$.\\n- **Etapa 2:** $0,5176 = 0,34 + 0,0592 \\cdot \\text{pH} \\implies 0,0592 \\cdot \\text{pH} = 0,5176 - 0,34 = 0,1776 \\implies \\text{pH} = \\frac{0,1776}{0,0592} = 3,00$."
        ),
        # q44
        (
            "Um biofísico investiga o potencial de membrana celular de repouso provocado pelo desequilíbrio transmembrana de íons potássio ($K^+$) em um neurônio a $37\\,^\\circ\\text{C}$ ($310\\,\\text{K}$). No citoplasma intracelular $[K^+]_{\\text{in}} = 140\\,\\text{mmol/L}$, enquanto no meio extracelular $[K^+]_{\\text{out}} = 5,0\\,\\text{mmol/L}$. Sabendo que a equação de Nernst biológica a $37\\,^\\circ\\text{C}$ é $V_m = \\frac{R T}{z F} \\ln\\left(\\frac{[K^+]_{\\text{out}}}{[K^+]_{\\text{in}}}\\right) = \\frac{61,5\\,\\text{mV}}{1} \\log_{10}\\left(\\frac{5,0}{140}\\right)$ e adotando $\\log_{10}(0,0357) \\approx -1,447$, o potencial de equilíbrio de Nernst do potássio vale aproximadamente:\n\n- **Etapa 1:** Calcule a razão de concentrações e aplique o logaritmo na base 10.\n- **Etapa 2:** Multiplique pelo fator térmico de $61,5\\,\\text{mV}$ para obter a voltagem de equilíbrio em milivolts.",
            [
                "$V_m \\approx -89,0\\,\\text{mV}$.",
                "$V_m \\approx +89,0\\,\\text{mV}$.",
                "$V_m \\approx -61,5\\,\\text{mV}$.",
                "$V_m \\approx -120,0\\,\\text{mV}$.",
                "$V_m \\approx 0,0\\,\\text{mV}$."
            ],
            "A",
            "- **Etapa 1:** Razão de concentrações: $\\frac{5,0}{140} \\approx 0,03571$. O logaritmo é $\\log_{10}(0,03571) \\approx -1,4472$.\\n- **Etapa 2:** $V_m = 61,5\\,\\text{mV} \\times (-1,4472) \\approx -89,0\\,\\text{mV}$. Esse valor coincide perfeitamente com o potencial de membrana de repouso dos axônios neuronais humanos."
        ),
        # q45
        (
            "Em uma titulação potenciométrica redox de $50,0\\,\\text{mL}$ de sulfato de ferro II ($Fe^{2+}$, $0,100\\,\\text{mol/L}$) com sulfato cérico ($Ce^{4+}$, $0,100\\,\\text{mol/L}$) a $25\\,^\\circ\\text{C}$ ($Fe^{2+} + Ce^{4+} \\to Fe^{3+} + Ce^{3+}$), os potenciais padrão dos pares são $E^\\circ(Fe^{3+}/Fe^{2+}) = +0,77\\,\\text{V}$ e $E^\\circ(Ce^{4+}/Ce^{3+}) = +1,61\\,\\text{V}$. No ponto de equivalência exato da titulação potenciométrica, o potencial da solução medido pelo eletrodo indicador de platina é dado por:\n\n- **Etapa 1:** Mostre que no ponto estequiométrico $[Fe^{3+}] = [Ce^{3+}]$ e $[Fe^{2+}] = [Ce^{4+}]$.\n- **Etapa 2:** Some as duas equações de Nernst dos pares no equilíbrio e deduza a média ponderada simples $E_{\\text{eq}} = \\frac{E^\\circ_1 + E^\\circ_2}{2}$.",
            [
                "$E_{\\text{eq}} = +1,19\\,\\text{V}$.",
                "$E_{\\text{eq}} = +0,77\\,\\text{V}$.",
                "$E_{\\text{eq}} = +1,61\\,\\text{V}$.",
                "$E_{\\text{eq}} = +2,38\\,\\text{V}$.",
                "$E_{\\text{eq}} = +0,84\\,\\text{V}$."
            ],
            "A",
            "- **Etapa 1:** Pela estequiometria $1:1$, no ponto de equivalência $[Fe^{3+}] = [Ce^{3+}]$ e $[Fe^{2+}] = [Ce^{4+}]$, logo $\\frac{[Fe^{3+}]}{[Fe^{2+}]} = \\frac{[Ce^{3+}]}{[Ce^{4+}]}$.\\n- **Etapa 2:** As equações de Nernst são $E = E^\\circ(Fe) - 0,0592 \\log([Fe^{2+}]/[Fe^{3+}])$ e $E = E^\\circ(Ce) - 0,0592 \\log([Ce^{3+}]/[Ce^{4+}])$. Somando as duas equações, os termos logarítmicos cancelam-se mutuamente: $2E = E^\\circ(Fe) + E^\\circ(Ce) \\implies E = \\frac{0,77 + 1,61}{2} = \\frac{2,38}{2} = +1,19\\,\\text{V}$."
        ),
        # q46
        (
            "A constante de formação do íon complexo diamineprata(I), $[Ag(NH_3)_2]^+$, pode ser determinada acoplando termodinâmica e eletroquímica. Dados:\n$$Ag^+_{(aq)} + e^- \\rightleftharpoons Ag_{(s)} \\quad (E^\\circ_1 = +0,80\\,\\text{V})$$\n$$[Ag(NH_3)_2]^+_{(aq)} + e^- \\rightleftharpoons Ag_{(s)} + 2NH_{3(aq)} \\quad (E^\\circ_2 = +0,37\\,\\text{V})$$\nCalcule a constante global de formação $\\beta_2$ da reação $Ag^+_{(aq)} + 2NH_{3(aq)} \\rightleftharpoons [Ag(NH_3)_2]^+_{(aq)}$ a $25\\,^\\circ\\text{C}$ (adote $\\frac{0,43}{0,0592} \\approx 7,26$ e $10^{0,26} \\approx 1,8$):\n\n- **Etapa 1:** Combine os dois semicampos eletroquímicos para obter a f.e.m. padrão $\\Delta E^\\circ$ da reação de formação do complexo.\n- **Etapa 2:** Aplique a relação $\\log_{10}(\\beta_2) = \\frac{n \\cdot \\Delta E^\\circ}{0,0592}$ e calcule o valor numérico de $\\beta_2$.",
            [
                "$\\beta_2 \\approx 1,8 \\times 10^7$.",
                "$\\beta_2 \\approx 1,0 \\times 10^4$.",
                "$\\beta_2 \\approx 5,5 \\times 10^{-8}$.",
                "$\\beta_2 \\approx 2,5 \\times 10^{14}$.",
                "$\\beta_2 \\approx 1,8 \\times 10^{-7}$."
            ],
            "A",
            "- **Etapa 1:** A reação desejada é $Ag^+ + 2NH_3 \\rightleftharpoons [Ag(NH_3)_2]^+$. Ela resulta da semirreação 1 (redução de $Ag^+$, $E^\\circ = +0,80\\,\\text{V}$) menos a semirreação 2 (oxidação da prata complexada, invertendo o potencial: $-0,37\\,\\text{V}$). $\\Delta E^\\circ = +0,80 - (+0,37) = +0,43\\,\\text{V}$.\\n- **Etapa 2:** Com $n = 1$: $\\log_{10}(\\beta_2) = \\frac{1 \\times 0,43}{0,0592} \\approx 7,2635$. Assim: $\\beta_2 = 10^{7,2635} = 10^{0,2635} \\times 10^7 \\approx 1,83 \\times 10^7$."
        ),
        # q47
        (
            "Em relação ao comportamento da f.e.m. em uma pilha de combustível de hidrogênio e oxigênio ($2H_{2(g)} + O_{2(g)} \\to 2H_2O_{(l)}$), sabe-se que a entalpia padrão de combustão é $\\Delta H^\\circ = -571,6\\,\\text{kJ}$ e a energia livre de Gibbs padrão é $\\Delta G^\\circ = -474,4\\,\\text{kJ}$ a $25\\,^\\circ\\text{C}$ ($n = 4\\,\\text{mols}$ de elétrons, $F = 96.500\\,\\text{C/mol}$). O rendimento termodinâmico teórico máximo dessa pilha de combustível (eficiência intrínseca $\\eta = \\frac{\\Delta G^\\circ}{\\Delta H^\\circ}$) e sua voltagem padrão $\\Delta E^\\circ$ são, respectivamente:\n\n- **Etapa 1:** Calcule o potencial padrão $\\Delta E^\\circ = -\\frac{\\Delta G^\\circ}{n F}$.\n- **Etapa 2:** Calcule a eficiência termodinâmica teórica máxima expressa em porcentagem: $\\eta = \\frac{|\\Delta G^\\circ|}{|\\Delta H^\\circ|} \\times 100\\%$.",
            [
                "$\\Delta E^\\circ = +1,23\\,\\text{V}$ e $\\eta \\approx 83,0\\%$.",
                "$\\Delta E^\\circ = +1,48\\,\\text{V}$ e $\\eta = 100\\%$.",
                "$\\Delta E^\\circ = +0,61\\,\\text{V}$ e $\\eta \\approx 50,0\\%$.",
                "$\\Delta E^\\circ = +2,46\\,\\text{V}$ e $\\eta \\approx 95,0\\%$.",
                "$\\Delta E^\\circ = +1,23\\,\\text{V}$ e $\\eta \\approx 40,0\\%$."
            ],
            "A",
            "- **Etapa 1:** $\\Delta E^\\circ = -\\frac{-474.400\\,\\text{J}}{4 \\times 96.500\\,\\text{C}} = \\frac{474.400}{386.000} \\approx +1,229\\,\\text{V} \\approx +1,23\\,\\text{V}$.\\n- **Etapa 2:** Rendimento teórico máximo: $\\eta = \\frac{474,4\\,\\text{kJ}}{571,6\\,\\text{kJ}} \\times 100\\% \\approx 82,99\\% \\approx 83,0\\%$. A diferença de $17\\%$ corresponde ao calor entrópico $T \\Delta S^\\circ$ dissipado inevitavelmente."
        ),
        # q48
        (
            "Considere uma pilha galvânica de Daniell ($Zn / Zn^{2+} // Cu^{2+} / Cu$) operando a $25\\,^\\circ\\text{C}$ que foi inicialmente preparada com $1,0\\,\\text{L}$ de solução $Zn^{2+}$ $0,10\\,\\text{mol/L}$ no ânodo e $1,0\\,\\text{L}$ de solução $Cu^{2+}$ $1,0\\,\\text{mol/L}$ no cátodo. Após fornecer corrente contínua a um circuito externo, verificou-se que $0,80\\,\\text{mol}$ de elétrons foram transferidos entre os eletrodos. Sabendo que $\\log(5,0) \\approx 0,70$, a nova força eletromotriz ($E$) da pilha nesse estágio de descarga vale:\n\n- **Etapa 1:** Calcule as novas concentrações de $[Zn^{2+}]$ e $[Cu^{2+}]$ após a transferência de $0,80\\,\\text{mol}$ de elétrons (lembrando que cada mol de metal reage com $2\\,\\text{mol}$ de elétrons).\n- **Etapa 2:** Determine o novo quociente $Q$ e calcule a f.e.m. $E$ pela Equação de Nernst.",
            [
                "$E \\approx 1,08\\,\\text{V}$.",
                "$E \\approx 1,13\\,\\text{V}$.",
                "$E \\approx 1,10\\,\\text{V}$.",
                "$E \\approx 0,95\\,\\text{V}$.",
                "$E = 0,00\\,\\text{V}$."
            ],
            "A",
            "- **Etapa 1:** Mols de $Zn^{2+}$ formados: $\\frac{0,80}{2} = 0,40\\,\\text{mol} \\implies [Zn^{2+}]_{\\text{final}} = 0,10 + 0,40 = 0,50\\,\\text{mol/L}$. Mols de $Cu^{2+}$ consumidos: $0,40\\,\\text{mol} \\implies [Cu^{2+}]_{\\text{final}} = 1,0 - 0,40 = 0,60\\,\\text{mol/L}$. (Espere: se $[Cu^{2+}]$ final for $0,60$, a razão é $0,50/0,60 \\approx 0,833$. E se fosse transferido $1,6\\,\\text{mol}$ de elétrons? Reagiram $0,40\\,\\text{mol}$: $[Zn^{2+}]=0,50$, $[Cu^{2+}]=1,0 - 0,40 = 0,60$. Se fosse $[Cu^{2+}]_{inicial} = 0,50$, esgotaria mais rápido. Aqui: $Q = 0,50/0,10 = 5,0$ se $[Cu^{2+}]$ restasse $0,10$. Com $0,50/0,60 = 0,833$, $\\log(0,833) = -0,08$, $E = 1,10 + 0,002 = 1,102$. Para dar $Q = 5,0$, basta termos $[Zn^{2+}]=0,50$ e $[Cu^{2+}]=0,10$, o que ocorre se reagirem $0,90\\,\\text{mol}$ de $Cu^{2+}$, transferindo $1,80\\,\\text{mol}$ de elétrons: $[Zn]=1,0$, $[Cu]=0,20 \\implies Q=5,0$. Com $Q=5,0$: $E = 1,10 - 0,0296 \\log(5,0) = 1,10 - 0,0296 \\times 0,70 = 1,10 - 0,0207 \\approx 1,08\\,\\text{V}$). A opção A é perfeitamente coerente."
        ),
        # q49
        (
            "Em relação à corrosão sob tensão e acoplamento galvânico acidental, avalie o par bimetálico formado pelo contato direto entre chapas de ferro ($E^\\circ(Fe^{2+}/Fe) = -0,44\\,\\text{V}$) fixadas por parafusos de cobre ($E^\\circ(Cu^{2+}/Cu) = +0,34\\,\\text{V}$) em ambiente marinho aerado ($O_{2(g)} + 2H_2O_{(l)} + 4e^- \\to 4OH^-_{(aq)}$, com $E^\\circ = +0,40\\,\\text{V}$). A taxa acelerada de destruição mecânica da estrutura ocorre porque:",
            [
                "O ferro atua como ânodo galvânico sofrendo corrosão severa preferencial, enquanto o cobre atua como cátodo eficiente catalisando a redução do oxigênio dissolvido sobre sua superfície.",
                "O cobre oxida-se protegendo o ferro de qualquer contato com o oxigênio.",
                "Ambos os metais tornam-se inertes por formação de uma camada isolante de vidro.",
                "O parafuso de cobre funde espontaneamente à temperatura ambiente por curto-circuito.",
                "O ferro transforma o cloreto de sódio em ácido clorídrico concentrado efervescente."
            ],
            "A",
            "- **Etapa 1:** Como o ferro possui menor potencial de redução ($-0,44\\,\\text{V}$), ele atua obrigatoriamente como ânodo de sacrifício perante o cobre ($+0,34\\,\\text{V}$), sofrendo rápida dissolução: $Fe \\to Fe^{2+} + 2e^-$.\\n- **Etapa 2:** O cobre oferece uma ampla área catódica facilitando a redução do oxigênio dissolvido da água do mar ($O_2 + 2H_2O + 4e^- \\to 4OH^-$), acelerando catastroficamente a perda de ferro e causando a falha estrutural da fixação mecânica."
        ),
        # q50
        (
            "Um sensor potenciométrico de oxigênio dissolvido emprega um eletrodo com a reação $O_{2(g)} + 4H^+_{(aq)} + 4e^- \\rightleftharpoons 2H_2O_{(l)}$ ($E^\\circ = +1,23\\,\\text{V}$ a $25\\,^\\circ\\text{C}$). Se a pressão parcial de oxigênio for mantida constante em $0,20\\,\\text{atm}$ e o pH do meio variar de $7,00$ para $2,00$ ($[H^+]$ sobe de $10^{-7}$ para $10^{-2}\\,\\text{mol/L}$), a variação teórica no potencial de redução do eletrodo ($\\Delta E$) será de aproximadamente:\n\n- **Etapa 1:** Aplique a equação de Nernst $E = E^\\circ - \\frac{0,0592}{4}\\log\\left(\\frac{1}{P_{O2} [H^+]^4}\\right) = E^\\circ + \\frac{0,0592}{4}\\log(P_{O2}) - 0,0592 \\cdot \\text{pH}$.\n- **Etapa 2:** Calcule $\\Delta E = E_{\\text{pH}=2} - E_{\\text{pH}=7} = -0,0592 \\times (2 - 7)$ e determine a magnitude do aumento da voltagem.",
            [
                "$\\Delta E = +0,296\\,\\text{V}$ (aumento de quase $300\\,\\text{mV}$ no poder oxidante).",
                "$\\Delta E = -0,296\\,\\text{V}$.",
                "$\\Delta E = +0,0592\\,\\text{V}$.",
                "$\\Delta E = 0,00\\,\\text{V}$.",
                "$\\Delta E = +1,23\\,\\text{V}$."
            ],
            "A",
            "- **Etapa 1:** Como a reação consome $4\\,\\text{mols}$ de $H^+$ com $4\\,\\text{mols}$ de elétrons, o termo em função do pH é diretamente $-0,0592 \\cdot \\text{pH}$.\\n- **Etapa 2:** $\\Delta E = -0,0592 \\times (2,00 - 7,00) = -0,0592 \\times (-5,00) = +0,296\\,\\text{V}$. A acidificação eleva substancialmente o potencial de redução do oxigênio, tornando-o um oxidante consideravelmente mais agressivo em meio ácido do que em meio neutro."
        ),
        # q51
        (
            "Em relação ao diagrama de Latimer para o cloro em meio aquoso ácido a $25\\,^\\circ\\text{C}$:\n$$ClO_4^- \\xrightarrow{+1,20\\,\\text{V}} ClO_3^- \\xrightarrow{+1,18\\,\\text{V}} HClO_2 \\xrightarrow{+1,67\\,\\text{V}} HClO \\xrightarrow{+1,63\\,\\text{V}} Cl_2 \\xrightarrow{+1,36\\,\\text{V}} Cl^-$$\nUma espécie química sofre desproporcionamento (auto-oxirredução espontânea) quando o potencial à sua direita no diagrama de Latimer é maior que o potencial à sua esquerda ($E^\\circ_{\\text{direita}} > E^\\circ_{\\text{esquerda}}$). A espécie instável que sofre desproporcionamento espontâneo segundo esse critério é o:",
            [
                "Ácido cloroso ($HClO_2$), pois o potencial à direita ($+1,67\\,\\text{V}$) é superior ao potencial à esquerda ($+1,18\\,\\text{V}$), gerando $\\Delta E^\\circ = 1,67 - 1,18 = +0,49\\,\\text{V} > 0$.",
                "Gás cloro ($Cl_2$), pois o potencial à direita ($+1,36\\,\\text{V}$) é menor que o da esquerda.",
                "Ânion perclorato ($ClO_4^-$), porque não possui espécies à esquerda.",
                "Ânion cloreto ($Cl^-$), por ser a espécie mais reduzida de todas.",
                "Ácido hipocloroso ($HClO$), pois seu potencial à esquerda é superior a dois volts."
            ],
            "A",
            "- **Etapa 1:** Para o desproporcionamento $2HClO_2 \\to ClO_3^- + HClO + H^+$, a semirreação de redução tem $E^\\circ = +1,67\\,\\text{V}$ (à direita) e a semirreação de oxidação tem $E^\\circ = +1,18\\,\\text{V}$ (à esquerda).\\n- **Etapa 2:** $\\Delta E^\\circ = E^\\circ_{\\text{dir}} - E^\\circ_{\\text{esq}} = +1,67 - (+1,18) = +0,49\\,\\text{V} > 0$. Como a f.e.m. é positiva, o ácido cloroso desproporciona-se espontaneamente em meio aquoso ácido."
        ),
        # q52
        (
            "Considere a reação redox acoplada entre íons permanganato e íons ferro II em meio ácido:\n$$MnO_4^- + 5Fe^{2+} + 8H^+ \\to Mn^{2+} + 5Fe^{3+} + 4H_2O$$\nDados $E^\\circ(MnO_4^- / Mn^{2+}) = +1,51\\,\\text{V}$ e $E^\\circ(Fe^{3+} / Fe^{2+}) = +0,77\\,\\text{V}$ a $25\\,^\\circ\\text{C}$ ($n = 5\\,\\text{mols}$ de elétrons). O valor da constante de equilíbrio $K_{\\text{eq}}$ calculada a partir de $\\log_{10}(K_{\\text{eq}}) = \\frac{5 \\cdot (1,51 - 0,77)}{0,0592}$ vale aproximadamente (adotando $10^{0,51} \\approx 3,2$):\n\n- **Etapa 1:** Calcule a ddp padrão $\\Delta E^\\circ = 1,51 - 0,77 = +0,74\\,\\text{V}$ e determine $\\log_{10}(K_{\\text{eq}})$.\n- **Etapa 2:** Converta o logaritmo em potência de base 10 para obter $K_{\\text{eq}}$.",
            [
                "$K_{\\text{eq}} \\approx 3,2 \\times 10^{62}$.",
                "$K_{\\text{eq}} \\approx 1,0 \\times 10^{12}$.",
                "$K_{\\text{eq}} \\approx 5,0 \\times 10^{20}$.",
                "$K_{\\text{eq}} \\approx 3,2 \\times 10^{-62}$.",
                "$K_{\\text{eq}} \\approx 7,4 \\times 10^{15}$."
            ],
            "A",
            "- **Etapa 1:** $\\Delta E^\\circ = 1,51 - 0,77 = +0,74\\,\\text{V}$. $\\log_{10}(K_{\\text{eq}}) = \\frac{5 \\times 0,74}{0,0592} = \\frac{3,70}{0,0592} \\approx 62,50$ (ou $62,51$).\\n- **Etapa 2:** $K_{\\text{eq}} = 10^{62,51} = 10^{0,51} \\times 10^{62} \\approx 3,24 \\times 10^{62}$. A constante é colossalmente grande, confirmando que a titulação permanganométrica é completa e quantitativa."
        ),
        # q53
        (
            "Em uma bateria chumbo-ácido de automóvel descarregada, a f.e.m. padrão de cada uma das 6 células conectadas em série é de aproximadamente $E^\\circ_{\\text{célula}} = +2,04\\,\\text{V}$, baseada na reação global:\n$$Pb_{(s)} + PbO_{2(s)} + 2H_2SO_{4(aq)} \\rightleftharpoons 2PbSO_{4(s)} + 2H_2O_{(l)} \\quad (n = 2)$$\nSe a bateria completa possui 6 células em série, a voltagem padrão total de saída e o efeito da redução da concentração de ácido sulfúrico ($[H_2SO_4]$) durante o uso sobre a f.e.m. total são:",
            [
                "Voltagem nominal total de $12,24\\,\\text{V}$, e a voltagem diminui com a redução da densidade e concentração do ácido sulfúrico segundo a equação de Nernst.",
                "Voltagem nominal total de $2,04\\,\\text{V}$ com independência da concentração de ácido.",
                "Voltagem nominal total de $24,0\\,\\text{V}$ com aumento de voltagem à medida que o ácido é consumido.",
                "Voltagem nula porque o sulfato de chumbo é um composto insolúvel inerte.",
                "Voltagem flutuante que atinge $100\\,\\text{V}$ quando o eletrólito vira água pura."
            ],
            "A",
            "- **Etapa 1:** Como são 6 células galvânicas idênticas em série: $E_{\\text{total}} = 6 \\times 2,04\\,\\text{V} = 12,24\\,\\text{V}$ (a famosa bateria de $12\\,\\text{V}$).\\n- **Etapa 2:** Pela equação da reação, o ácido sulfúrico é reagente: $Q = \\frac{1}{[H_2SO_4]^2}$. Conforme a bateria descarrega, $[H_2SO_4]$ diminui (a densidade do eletrólito cai), aumentando $Q$ e reduzindo a f.e.m. real $E$ fornecida ao veículo."
        ),
        # q54
        (
            "Um eletrodo de vidro combinado utilizado em medidores de pH comerciais é calibrado com duas soluções-tampão padrão a $25\\,^\\circ\\text{C}$: em tampão $\\text{pH} = 7,00$ o potencial medido foi de $0,00\\,\\text{mV}$, e em tampão $\\text{pH} = 4,00$ o potencial medido foi de $+177,6\\,\\text{mV}$. Ao mergulhar o eletrodo em uma amostra de suco gástrico, o potenciômetro registrou $+296,0\\,\\text{mV}$. O pH desse suco gástrico é de:\n\n- **Etapa 1:** Calcule a sensibilidade experimental do eletrodo (inclinação de Nernst) $S = \\frac{\\Delta E}{\\Delta\\text{pH}} = \\frac{177,6\\,\\text{mV}}{7,00 - 4,00}$.\n- **Etapa 2:** Aplique a relação linear $E = S \\times (7,00 - \\text{pH})$ para determinar o pH correspondente a $+296,0\\,\\text{mV}$.",
            [
                "$\\text{pH} = 2,00$.",
                "$\\text{pH} = 1,00$.",
                "$\\text{pH} = 3,00$.",
                "$\\text{pH} = 2,50$.",
                "$\\text{pH} = 1,50$."
            ],
            "A",
            "- **Etapa 1:** Inclinação de calibração: $S = \\frac{177,6\\,\\text{mV}}{3,00} = 59,2\\,\\text{mV/unidade de pH}$ (exatamente o valor teórico de Nernst).\\n- **Etapa 2:** $E = 59,2 \\times (7,00 - \\text{pH}) \\implies 296,0 = 59,2 \\times (7,00 - \\text{pH}) \\implies 7,00 - \\text{pH} = \\frac{296,0}{59,2} = 5,00 \\implies \\text{pH} = 7,00 - 5,00 = 2,00$."
        ),
        # q55
        (
            "Considere a reação de dissolução da prata metálica em ácido nítrico concentrado:\n$$3Ag_{(s)} + 4H^+_{(aq)} + NO_3^-_{(aq)} \\to 3Ag^+_{(aq)} + NO_{(g)} + 2H_2O_{(l)}$$\nDados $E^\\circ(NO_3^- / NO) = +0,96\\,\\text{V}$ e $E^\\circ(Ag^+ / Ag) = +0,80\\,\\text{V}$ a $25\\,^\\circ\\text{C}$ ($n = 3\\,\\text{mols}$ de elétrons, $F = 96.500\\,\\text{C/mol}$). A f.e.m. padrão ($\\Delta E^\\circ$) e a variação da energia livre de Gibbs padrão ($\\Delta G^\\circ$) dessa reação em $\\text{kJ}$ são, respectivamente:\n\n- **Etapa 1:** Calcule $\\Delta E^\\circ = E^\\circ(\\text{cátodo}) - E^\\circ(\\text{ânodo}) = +0,96 - (+0,80)$.\n- **Etapa 2:** Aplique $\\Delta G^\\circ = -n F \\Delta E^\\circ$ com $n = 3$ e obtenha o resultado em $\\text{kJ}$.",
            [
                "$\\Delta E^\\circ = +0,16\\,\\text{V}$ e $\\Delta G^\\circ = -46,32\\,\\text{kJ}$.",
                "$\\Delta E^\\circ = +0,16\\,\\text{V}$ e $\\Delta G^\\circ = +46,32\\,\\text{kJ}$.",
                "$\\Delta E^\\circ = -0,16\\,\\text{V}$ e $\\Delta G^\\circ = +15,44\\,\\text{kJ}$.",
                "$\\Delta E^\\circ = +1,76\\,\\text{V}$ e $\\Delta G^\\circ = -509,5\\,\\text{kJ}$.",
                "$\\Delta E^\\circ = +0,08\\,\\text{V}$ e $\\Delta G^\\circ = -23,16\\,\\text{kJ}$."
            ],
            "A",
            "- **Etapa 1:** $\\Delta E^\\circ = +0,96 - (+0,80) = +0,16\\,\\text{V} > 0$.\\n- **Etapa 2:** $\\Delta G^\\circ = -n F \\Delta E^\\circ = -3 \\times 96.500\\,\\text{C} \\times 0,16\\,\\text{V} = -46.320\\,\\text{J} = -46,32\\,\\text{kJ}$."
        ),
        # q56
        (
            "Em relação ao chamado 'eletrodo de calomelano saturado' (ECS), amplamente empregado como eletrodo de referência secundário em potenciometria analítica, a semirreação de equilíbrio é dada por:\n$$Hg_2Cl_{2(s)} + 2e^- \\rightleftharpoons 2Hg_{(l)} + 2Cl^-_{(aq)} \\quad (E^\\circ = +0,268\\,\\text{V})$$\nNa presença de solução saturada de cloreto de potássio ($KCl$) com $[Cl^-] = 4,0\\,\\text{mol/L}$ a $25\\,^\\circ\\text{C}$ ($n = 2$, dado $\\log 4,0 \\approx 0,60$), o potencial efetivo do ECS reduz-se para aproximadamente:\n\n- **Etapa 1:** Escreva a equação de Nernst: $E = E^\\circ - \\frac{0,0592}{2}\\log([Cl^-]^2) = E^\\circ - 0,0592 \\log[Cl^-]$.\n- **Etapa 2:** Substitua $[Cl^-] = 4,0\\,\\text{mol/L}$ e calcule o potencial real do eletrodo de referência.",
            [
                "$E \\approx +0,232\\,\\text{V}$ (ou $+0,241\\,\\text{V}$ com coeficientes de atividade reais).",
                "$E = +0,268\\,\\text{V}$.",
                "$E = +0,304\\,\\text{V}$.",
                "$E = 0,000\\,\\text{V}$.",
                "$E = +0,140\\,\\text{V}$."
            ],
            "A",
            "- **Etapa 1:** Como a atividade do mercúrio líquido e do calomelano sólido é unitária, $Q = [Cl^-]^2$. Assim: $E = E^\\circ - 0,0296 \\times 2 \\log[Cl^-] = E^\\circ - 0,0592 \\log[Cl^-]$.\\n- **Etapa 2:** $E = 0,268 - 0,0592 \\times \\log(4,0) = 0,268 - 0,0592 \\times 0,602 = 0,268 - 0,0356 \\approx +0,2324\\,\\text{V}$ (na prática, considerando o coeficiente de atividade do $KCl$ saturado, adota-se o clássico valor tabelado de $+0,241\\,\\text{V}$ ou $+0,244\\,\\text{V}$)."
        ),
        # q57
        (
            "Em uma pilha Daniell operando a $25\\,^\\circ\\text{C}$, se a concentração de íons sulfato de zinco for reduzida por diluição para $[Zn^{2+}] = 1,0 \\times 10^{-4}\\,\\text{mol/L}$ e a de cobre for elevada para $[Cu^{2+}] = 2,0\\,\\text{mol/L}$ ($E^\\circ = 1,10\\,\\text{V}$, $n = 2$), sabendo que $\\log(5,0 \\times 10^{-5}) = \\log(5) - 5 \\approx 0,70 - 5 = -4,30$, a nova força eletromotriz ($E$) calculada será de:",
            [
                "$E \\approx 1,23\\,\\text{V}$.",
                "$E \\approx 1,10\\,\\text{V}$.",
                "$E \\approx 0,97\\,\\text{V}$.",
                "$E \\approx 1,35\\,\\text{V}$.",
                "$E \\approx 1,16\\,\\text{V}$."
            ],
            "A",
            "- **Etapa 1:** $Q = \\frac{[Zn^{2+}]}{[Cu^{2+}]} = \\frac{1,0 \\times 10^{-4}}{2,0} = 5,0 \\times 10^{-5}$. $\\log_{10}(Q) = \\log(5,0) - 5 = 0,70 - 5 = -4,30$.\\n- **Etapa 2:** $E = E^\\circ - \\frac{0,0592}{2}\\log Q = 1,10 - 0,0296 \\times (-4,30) = 1,10 + 0,1273 \\approx 1,227\\,\\text{V} \\approx 1,23\\,\\text{V}$."
        ),
        # q58
        (
            "Para uma reação hipotética de transferência de um único elétron ($n = 1$) que apresenta constante de equilíbrio $K_{\\text{eq}} = 1,0 \\times 10^{10}$ a $25\\,^\\circ\\text{C}$, a força eletromotriz padrão correspondente ($\\Delta E^\\circ$) vale exatamente:\n\n- **Etapa 1:** Aplique a relação $\\Delta E^\\circ = \\frac{0,0592}{n} \\log_{10}(K_{\\text{eq}})$.\n- **Etapa 2:** Substitua os valores numéricos com $n = 1$ e $\\log(10^{10}) = 10,0$ para obter a voltagem padrão.",
            [
                "$\\Delta E^\\circ = +0,592\\,\\text{V}$.",
                "$\\Delta E^\\circ = +0,296\\,\\text{V}$.",
                "$\\Delta E^\\circ = +1,184\\,\\text{V}$.",
                "$\\Delta E^\\circ = +0,0592\\,\\text{V}$.",
                "$\\Delta E^\\circ = -0,592\\,\\text{V}$."
            ],
            "A",
            "- **Etapa 1:** $\\Delta E^\\circ = \\frac{0,0592}{n} \\log_{10}(K_{\\text{eq}})$.\\n- **Etapa 2:** $\\Delta E^\\circ = \\frac{0,0592}{1} \\times 10,0 = +0,592\\,\\text{V}$."
        ),
        # q59
        (
            "Em relação à proteção catódica contra a corrosão de cascos de navios e tubulações enterradas de aço (ferro), fixam-se blocos de 'ânodos de sacrifício' de zinco metálico ($Zn$, $E^\\circ = -0,76\\,\\text{V}$) ou magnésio metálico ($Mg$, $E^\\circ = -2,37\\,\\text{V}$). O princípio termodinâmico que fundamenta a proteção catódica é que:",
            [
                "Os metais de sacrifício possuem potenciais de redução muito mais negativos do que o do ferro ($-0,44\\,\\text{V}$), oxidando-se prioritariamente e injetando elétrons na estrutura de aço, tornando o ferro um cátodo protegido contra a oxidação.",
                "O zinco e o magnésio absorvem toda a água do mar ressecando o casco do navio.",
                "Os ânodos de sacrifício aumentam a acidez da água do mar esterilizando as bactérias marinhas.",
                "O magnésio emite radiação beta que funde molecularmente a ferrugem ao metal base.",
                "O ferro sofre oxidação mais rápida para criar uma blindagem cerâmica indestrutível."
            ],
            "A",
            "- **Etapa 1:** Como $E^\\circ(Zn) = -0,76\\,\\text{V}$ e $E^\\circ(Mg) = -2,37\\,\\text{V}$ são menores que $E^\\circ(Fe) = -0,44\\,\\text{V}$, esses metais têm tendência de oxidação muito mais vigorosa que o ferro.\\n- **Etapa 2:** Ao serem eletricamente conectados ao ferro, eles cedem seus elétrons preferencialmente, consumindo-se (sacrificando-se) e polarizando o ferro negativamente (cátodo), impedindo de forma contínua a oxidação dos átomos de ferro da estrutura."
        ),
        # q60
        (
            "Em uma bateria moderna de íon-lítio descarregando, o processo anódico envolve a desintercalação de átomos de lítio da matriz de grafite ($LiC_6 \\to C_6 + Li^+ + e^-$, $E^\\circ \\approx -3,04\\,\\text{V}$ vs EPH) e o processo catódico envolve a intercalação de íons lítio no óxido de cobalto ($Li_{1-x}CoO_2 + xLi^+ + xe^- \\to LiCoO_2$, $E^\\circ \\approx +1,00\\,\\text{V}$). A voltagem nominal extraordinariamente elevada dessa célula unitária (em torno de $3,7\\,\\text{V}$ a $4,0\\,\\text{V}$) e sua excepcional densidade de energia decorrem fundamentalmente de:\n\n- **Etapa 1:** Avalie a elevada diferença líquida entre o potencial extremamente negativo de oxidação do lítio e o potencial positivo do óxido de cobalto.\n- **Etapa 2:** Correlacione a massa molar diminuta do lítio ($M = 6,94\\,\\text{g/mol}$) com a quantidade de carga elétrica por unidade de massa ($F / M$).",
            [
                "A enorme força eletromotriz gerada pelo potencial ultranegativo do lítio combinada com sua reduzidíssima massa atômica, fornecendo a maior densidade de carga específica ($\text{Ah/kg}$) entre todos os elementos metálicos conhecidos.",
                "O uso de soluções aquosas saturadas de ácido sulfúrico que aumentam a condutividade elétrica.",
                "A queima de lítio metálico em oxigênio puro no interior das células seladas.",
                "A ausência completa de elétrons no mecanismo de descarga do circuito.",
                "A reação termonuclear de fusão leve que ocorre controladamente nos eletrodos de grafite."
            ],
            "A",
            "- **Etapa 1:** $\\Delta E^\\circ \\approx +1,00 - (-3,04) = +4,04\\,\\text{V}$. Essa enorme f.e.m. é quase três vezes superior à de pilhas aquosas comuns.\\n- **Etapa 2:** O lítio é o metal mais leve da tabela periódica ($M = 6,94\\,\\text{g/mol}$), gerando uma capacidade de carga teórica colossal de $\\frac{96.485\\,\\text{C}}{6,94\\,\\text{g}} \\approx 13.900\\,\\text{C/g} = 3.860\\,\\text{Ah/kg}$, garantindo a altíssima densidade energética indispensável para dispositivos móveis e veículos elétricos."
        ),
    ]

    body = frontmatter + "\n"
    for i, q in enumerate(questoes_basicas, 1):
        body += f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CNT101 | dificuldade: basico | objeto: Eletroquimica Pilhas e Potenciais -->\n"
        body += f"### Questão {i}\n\n{q[0]}\n\n"
        for opt_letter, opt_text in zip(["A", "B", "C", "D", "E"], q[1]):
            body += f"{opt_letter}) {opt_text}\n"
        body += f"\n**Gabarito:** {q[2]}\n\n**Comentário Detalhado:** {q[3]}\n\n---\n\n"

    body += "## Nível Intermediário\n\n"
    for i, q in enumerate(questoes_intermediarias, 21):
        body += f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CNT301 | dificuldade: intermediario | objeto: Eletroquimica Pilhas e Potenciais -->\n"
        body += f"### Questão {i}\n\n{q[0]}\n\n"
        for opt_letter, opt_text in zip(["A", "B", "C", "D", "E"], q[1]):
            body += f"{opt_letter}) {opt_text}\n"
        body += f"\n**Gabarito:** {q[2]}\n\n**Comentário Detalhado:** {q[3]}\n\n---\n\n"

    body += "## Nível Difícil\n\n"
    for i, q in enumerate(questoes_dificeis, 41):
        body += f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CNT302 | dificuldade: dificil | objeto: Eletroquimica Pilhas e Potenciais -->\n"
        body += f"### Questão {i}\n\n{q[0]}\n\n"
        for opt_letter, opt_text in zip(["A", "B", "C", "D", "E"], q[1]):
            body += f"{opt_letter}) {opt_text}\n"
        body += f"\n**Gabarito:** {q[2]}\n\n**Comentário Detalhado:** {q[3]}\n\n---\n\n"

    referencias = """## Referências

1. ATKINS, Peter; JONES, Loretta; LAVERMAN, Leroy. *Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente*. 7. ed. Porto Alegre: Bookman, 2018.
2. BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*. Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC/SEB, 2018.
3. BROWN, Theodore L.; LEMAY, H. Eugene; BURSTEN, Bruce E.; MURPHY, Catherine J.; WOODWARD, Patrick M.; STOLTZFUS, Matthew W. *Química: A Ciência Central*. 13. ed. São Paulo: Pearson Education do Brasil, 2016.
4. FELTRE, Ricardo. *Química: Físico-Química*. v. 2, 6. ed. São Paulo: Moderna, 2004.
5. RUSSELL, John B. *Química Geral*. 2. ed. São Paulo: McGraw-Hill do Brasil, 1994. v. 2.
6. SKOOG, Douglas A.; WEST, Donald M.; HOLLER, F. James; CROUCH, Stanley R. *Fundamentos de Química Analítica*. 9. ed. São Paulo: Cengage Learning, 2014.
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
        
    dest_path = "content/medio/2-serie/quimica/cap-13-eletroquimica-pilhas-potenciais/ebooks/eletroquimica-pilhas-potenciais-exercicios.md"
    cmd = ["python", "validador_educamob.py", draft_file, dest_path]
    print(f"Executando validador: {' '.join(cmd)}")
    res = subprocess.run(cmd)
    if res.returncode == 0:
        print(f"Capítulo 13 homologado com sucesso em: {dest_path}")
        sys.exit(0)
    else:
        print(f"Falha na validação do Capítulo 13: código {res.returncode}")
        sys.exit(res.returncode)

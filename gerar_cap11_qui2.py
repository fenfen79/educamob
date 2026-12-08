# -*- coding: utf-8 -*-
"""
Gerador e Validador Automatizado - Capítulo 11: Soluções-Tampão, Hidrólise Salina e Titulação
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
unidade_temática: "Soluções-Tampão, Hidrólise Salina e Titulação"
objeto_de_conhecimento: "Hidrólise Salina, Soluções-Tampão, Equação de Henderson-Hasselbalch e Curvas de Titulação"
ebook_fonte: "qui2-c11-obj1-hidrolise-salina-constante-grau.md"
habilidades: ["EM13CNT101", "EM13CNT301", "EM13CNT302"]
total_exercicios: 60
distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"
status_revisao: "pendente"
---

# Banco de Exercícios: Soluções-Tampão, Hidrólise Salina e Titulação

## Nível Básico
"""

    questoes_basicas = [
        # q01
        (
            "Em química analítica, o fenômeno da hidrólise salina é rigorosamente conceituado como:",
            [
                "A reação iônica reversível em que cátions ou ânions provenientes de um sal reagem com a água, alterando o balanço estequiométrico entre os íons $H^+$ e $OH^-$.",
                "A dissolução puramente física de qualquer sólido iônico em solvente orgânico polar sem ionização.",
                "A evaporação endotérmica do solvente que causa a precipitação espontânea de cristais salinos.",
                "A quebra completa da molécula de água em hidrogênio gasoso e oxigênio gasoso por passagem de corrente elétrica.",
                "O processo exclusivo de neutralização total e irreversível que sempre produz uma solução aquosa com pH rigorosamente igual a $7,0$."
            ],
            "A",
            "A hidrólise salina ocorre quando íons derivados de ácidos fracos (ânions) ou bases fracas (cátions) reagem com as moléculas de água, deslocando a autoionização da água e modificando as concentrações relativas de $H^+$ e $OH^-$."
        ),
        # q02
        (
            "Considere a dissolução do cloreto de sódio ($NaCl$) em água destilada a $25\\,^\\circ\\text{C}$. Como o cátion $Na^+$ provém da base forte $NaOH$ e o ânion $Cl^-$ provém do ácido forte $HCl$, o comportamento do meio aquoso resultante é:",
            [
                "Rigorosamente neutro com $\\text{pH} = 7,0$, pois nenhum dos íons constituintes possui afinidade apreciável para reagir com a água.",
                "Fortemente alcalino com $\\text{pH} > 12,0$, devido à alta volatilidade dos íons cloreto.",
                "Ligeiramente ácido com $\\text{pH} \\approx 5,0$, pois o sódio sequestra íons hidróxido da água.",
                "Instável e heterogêneo, gerando efervescência contínua de cloro gasoso.",
                "Tamponado com pH fixo em $10,0$, impedindo a variação da condutibilidade iônica."
            ],
            "A",
            "Cátions de bases fortes ($Na^+$) e ânions de ácidos fortes ($Cl^-$) são conjugados inertes sem afinidade protônica apreciável, não sofrendo hidrólise salina e mantendo $[\text{H}^+] = [\text{OH}^-] = 10^{-7}\\,\\text{mol/L}$ ($\text{pH} = 7,0$)."
        ),
        # q03
        (
            "Ao dissolver acetato de sódio ($CH_3COONa$) em água pura a $25\\,^\\circ\\text{C}$, verifica-se experimentalmente que a solução gerada adquire caráter alcalino ($\text{pH} > 7,0$). Esse efeito decorre do fato de que:",
            [
                "O ânion acetato ($CH_3COO^-$), base conjugada de um ácido fraco, hidrolisa a água capturando prótons $H^+$ e liberando íons $OH^-$ livres.",
                "O cátion sódio ($Na^+$) reage espontaneamente com a água formando gás hidrogênio e íons $H^+$.",
                "O acetato oxida a água convertendo todo o solvente em peróxido de hidrogênio concentrado.",
                "A molécula de sal precipita integralmente removendo todos os íons hidrônio da fase líquida.",
                "Ocorre decomposição térmica do solvente aquoso com produção de amoníaco gasoso."
            ],
            "A",
            "O acetato é a base conjugada do ácido acético (ácido fraco). Ao interagir com a água, reage segundo: $\\text{CH}_3\\text{COO}^- + \\text{H}_2\\text{O} \\rightleftharpoons \\text{CH}_3\\text{COOH} + \\text{OH}^-$, aumentando a alcalinidade do meio."
        ),
        # q04
        (
            "A dissolução do sal cloreto de amônio ($NH_4Cl$) em água pura desionizada a $25\\,^\\circ\\text{C}$ produz uma solução límpida com caráter:",
            [
                "Ácido ($\text{pH} < 7,0$), provocada pela hidrólise do cátion amônio ($NH_4^+$), que atua como ácido conjugado da amônia liberando prótons para a água.",
                "Básico ($\text{pH} > 7,0$), decorrente da atração repulsiva do ânion cloreto sobre os prótons livres.",
                "Neutro ($\text{pH} = 7,0$), uma vez que todos os sais inorgânicos produzem invariavelmente soluções perfeitamente neutras.",
                "Fortemente redutor com precipitação imediata de amônia sólida metálica no fundo do recipiente.",
                "Inerte e anidro, impedindo qualquer solvatação pelas moléculas do solvente aquoso."
            ],
            "A",
            "O íon $NH_4^+$ é o ácido conjugado da base fraca $NH_3$. Ao hidrolisar: $\\text{NH}_4^+ + \\text{H}_2\\text{O} \\rightleftharpoons \\text{NH}_3 + \\text{H}_3\\text{O}^+$, elevando $[\text{H}^+]$ e resultando em $\\text{pH} < 7,0$."
        ),
        # q05
        (
            "Quando um sal é formado pela reação entre um ácido fraco e uma base fraca (como o cianeto de amônio, $NH_4CN$), o caráter ácido, básico ou neutro de sua solução aquosa dependerá fundamentalmente de:",
            [
                "Comparação direta entre as grandezas das constantes de ionização $K_a$ do ácido fraco progenitor e $K_b$ da base fraca progenitora.",
                "Massa molar do recipiente de vidro utilizado durante o ensaio de bancada.",
                "Volume total da solução independentemente de quaisquer constantes termodinâmicas de equilíbrio.",
                "Pressão barométrica local, que altera exclusivamente a cor dos ânions espectadores.",
                "Velocidade de rotação do agitador magnético empregado durante a solubilização."
            ],
            "A",
            "Para sais de ácido fraco e base fraca, ambos os íons sofrem hidrólise. Se $K_a > K_b$, o meio é ácido; se $K_b > K_a$, o meio é básico; se $K_a = K_b$, a solução apresenta neutralidade estrita."
        ),
        # q06
        (
            "No âmbito do equilíbrio químico, uma solução-tampão é definida rigorosamente como um sistema aquoso que:",
            [
                "Resiste a variações expressivas de pH mediante a adição de pequenas quantidades de ácidos fortes ou bases fortes, ou por diluição moderada.",
                "Mantém seu volume inalterado independentemente da evaporação térmica do solvente em ebulição.",
                "Neutraliza instantaneamente qualquer quantidade ilimitada de ácido concentrado derramado sem saturação.",
                "Apresenta condutibilidade elétrica nula por ser desprovida de quaisquer espécies ionizadas ou dissociadas.",
                "Converte qualquer soluto dissolvido em um sal insolúvel de coloração verde intensa."
            ],
            "A",
            "A característica definidora de uma solução-tampão é a capacidade de amortecer e mitigar alterações de pH perante adições moderadas de ácidos fortes ou bases fortes devido ao equilíbrio de um par conjugado ácido-base."
        ),
        # q07
        (
            "Qual das opções abaixo descreve a composição química típica e necessária para a formação de uma solução-tampão de caráter ácido?",
            [
                "Mistura aquosa contendo um ácido fraco e o sal formado pela sua respectiva base conjugada (como ácido acético e acetato de sódio).",
                "Mistura aquosa de dois ácidos fortes extremamente concentrados (como ácido sulfúrico e ácido clorídrico).",
                "Solução saturada de hidróxido de sódio adicionada a cloreto de potássio anidro.",
                "Água destilada desaerada pura mantida rigorosamente sob vácuo absoluto a zero grau Celsius.",
                "Suspensão heterogênea de carbonato de cálcio sólido em álcool etílico absoluto a $100\\%$."
            ],
            "A",
            "Um tampão ácido típico é composto por um par conjugado Brønsted-Lowry formado por um ácido fraco ($HA$) e sua base conjugada presente em um sal solúvel ($A^-$)."
        ),
        # q08
        (
            "Em contrapartida aos tampões ácidos, uma solução-tampão de caráter alcalino (básico) é classicamente constituída pela associação de:",
            [
                "Uma base fraca e o seu sal derivado contendo o cátion conjugado correspondente (como hidróxido de amônio e cloreto de amônio).",
                "Uma base forte e um ácido forte misturados em proporções perfeitamente estequiométricas.",
                "Duas bases fortes solúveis em concentrações saturadas (como hidróxido de bário e hidróxido de potássio).",
                "Um sal insolúvel de chumbo disperso em óleo mineral puro e neutro.",
                "Gás hélio borbulhado sob alta pressão em solução diluída de sacarose alimentar."
            ],
            "A",
            "Um tampão alcalino é constituído por uma base fraca ($B$) em coexistência com seu ácido conjugado ($BH^+$), usualmente suprido na forma de um sal com ácido forte, como $NH_3$ e $NH_4Cl$."
        ),
        # q09
        (
            "A formulação matemática empregada para estimar com precisão o pH de uma solução-tampão constituída por um par ácido-base conjugado é consagrada como:",
            [
                "Equação de Henderson-Hasselbalch, dada por $\\text{pH} = \\text{p}K_a + \\log\\left(\\frac{[\\text{base conjugada}]}{[\\text{ácido fraco}]}\\right)$.",
                "Equação de Arrhenius para ativação cinética bimolecular em fase gasosa rarefeita.",
                "Primeira Lei da Termodinâmica para expansão adiabática de gases ideais monoatômicos.",
                "Relação estequiométrica de Proust para proporções ponderais fixas em compostos anidros.",
                "Equação de van der Waals para correção de volume molecular e atração intermolecular."
            ],
            "A",
            "A Equação de Henderson-Hasselbalch provém do isolamento de $[H^+]$ na expressão de equilíbrio $K_a = [H^+][A^-]/[HA]$, aplicando a função logarítmica negativa: $\\text{pH} = \\text{p}K_a + \\log([A^-]/[HA])$."
        ),
        # q10
        (
            "Diz-se que uma solução-tampão atinge sua condição ótima e sua máxima capacidade tamponante quando a concentração do ácido fraco é exatamente igual à concentração de sua base conjugada ($[HA] = [A^-]$). Sob essa circunstância específica:",
            [
                "O pH da solução-tampão torna-se numericamente igual ao $\\text{p}K_a$ do ácido fraco constituinte ($\text{pH} = \\text{p}K_a$).",
                "O pH da solução atinge obrigatoriamente o valor de $14,0$, anulando todos os cátions presentes.",
                "O pOH da solução anula-se completamente passando a valer rigorosamente zero.",
                "A constante de equilíbrio $K_a$ torna-se dependente da pressão atmosférica externa.",
                "O produto iônico da água ($K_w$) é forçado a sofrer redução espontânea para $1,0 \\times 10^{-28}$."
            ],
            "A",
            "Quando $[A^-] = [HA]$, a razão $[A^-]/[HA] = 1$. Como $\\log(1) = 0$, a equação de Henderson-Hasselbalch reduz-se diretamente a $\\text{pH} = \\text{p}K_a + 0 = \\text{p}K_a$."
        ),
        # q11
        (
            "A faixa prática e eficiente de tamponamento de um sistema amortecedor ácido-base, considerando a tolerância funcional para razões entre espécies de $1:10$ a $10:1$, é delimitada pelo intervalo de:",
            [
                "$\\text{pH} = \\text{p}K_a \\pm 1$.",
                "$\\text{pH} = \\text{p}K_a \\pm 7$.",
                "$\\text{pH} = 0$ a $\\text{pH} = 14$ indistintamente.",
                "$\\text{pH} = \\text{p}K_w \\pm 2$.",
                "$\\text{pH} = 2 \\times \\text{p}K_a$ invariavelmente."
            ],
            "A",
            "Como a razão $[A^-]/[HA]$ opera com eficácia prática entre $0,1$ e $10$, e dado que $\\log(0,1) = -1$ e $\\log(10) = +1$, a faixa útil de tamponamento situa-se formalmente no intervalo de $\\text{p}K_a \\pm 1$."
        ),
        # q12
        (
            "Em um tampão constituído por ácido acético ($CH_3COOH$) e acetato de sódio ($CH_3COONa$), ao ser adicionada uma pequena quantidade de ácido forte ($HCl$), o mecanismo químico responsável por amortecer a variação de pH consiste em:",
            [
                "Reação dos prótons adicionados ($H^+$) com os ânions acetato ($CH_3COO^-$) da reserva salina, formando ácido acético fracamente ionizado.",
                "Reação direta do íon cloreto com a água para gerar gás cloro e precipitar sódio metálico.",
                "Destruição imediata de todas as moléculas de água do solvente sem alterar íons livres.",
                "Neutralização exclusiva mediada pelo cátion sódio gerando hidróxido de sódio in situ.",
                "Evaporação instantânea do ácido clorídrico introduzido sob forma gasosa efervescente."
            ],
            "A",
            "A adição de prótons exógenos consome a base conjugada de reserva: $\\text{H}^+ + \\text{CH}_3\\text{COO}^- \\to \\text{CH}_3\\text{COOH}$. Como o ácido acético formado é fraco, quase não se dissocia, contendo a elevação de $[H^+]$."
        ),
        # q13
        (
            "Se ao mesmo tampão de ácido acético e acetato de sódio adicionarmos uma alíquota de base forte ($NaOH$), os íons hidróxido ($OH^-$) inseridos são amortecidos quimicamente porque:",
            [
                "Reagem com as moléculas intactas de ácido acético ($CH_3COOH$) da reserva ácida, gerando ânions acetato e água.",
                "Reagem com o íon sódio formando cristais insolúveis de hidróxido de sódio que decantam.",
                "São reduzidos a gás oxigênio livre pelo ânion acetato presente em abundância.",
                "Desaparecem do sistema por tunelamento quântico ao colidirem com as paredes de vidro.",
                "Promovem a acidificação catalítica forçada do solvente aquoso sem tocar no ácido fraco."
            ],
            "A",
            "A espécie ácida de reserva consome os íons hidróxido: $\\text{OH}^- + \\text{CH}_3\\text{COOH} \\to \\text{CH}_3\\text{COO}^- + \\text{H}_2\\text{O}$, neutralizando a base e evitando salto brusco no pH."
        ),
        # q14
        (
            "No sangue humano, o principal sistema tampão extracelular responsável por manter o pH plasmático estritamente regulado na faixa fisiológica compatível com a vida (em torno de $7,35$ a $7,45$) é formado pelo par:",
            [
                "Ácido carbônico e íon bicarbonato ($H_2CO_3 / HCO_3^-$).",
                "Ácido clorídrico e cloreto de cálcio ($HCl / CaCl_2$).",
                "Hidróxido de magnésio e sulfato de ferro ($Mg(OH)_2 / FeSO_4$).",
                "Ácido nítrico e nitrato de chumbo ($HNO_3 / Pb(NO_3)_2$).",
                "Ácido fluorídrico e fluoreto de lítio ($HF / LiF$)."
            ],
            "A",
            "O equilíbrio $CO_{2(aq)} + H_2O_{(l)} \\rightleftharpoons H_2CO_{3(aq)} \\rightleftharpoons H^+_{(aq)} + HCO^-_{3(aq)}$ é o tampão mestre do plasma humano, mantendo o pH sanguíneo em torno de $7,4$ integrado aos pulmões e rins."
        ),
        # q15
        (
            "Ao adicionar um volume moderado de água destilada desaerada a uma solução-tampão já preparada, observa-se que o seu pH praticamente não se altera. Isso ocorre porque:",
            [
                "A diluição afeta igualmente o numerador e o denominador da razão $[\\text{base conjugada}]/[\\text{ácido fraco}]$, preservando a proporção molar entre as espécies.",
                "A água pura atua destruindo quimicamente todas as constantes de equilíbrio existentes no universo.",
                "O número de mols totais do solvente impede a movimentação browniana dos íons livres.",
                "O produto iônico da água é inteiramente eliminado em presença de espécies tampão.",
                "A constante $K_a$ é multiplicada pelo mesmo fator de volume de água adicionada."
            ],
            "A",
            "Na equação de Henderson-Hasselbalch, o termo logarítmico contém a razão $[A^-]/[HA] = (n_{A^-}/V)/(n_{HA}/V) = n_{A^-}/n_{HA}$. Como os volumes se cancelam, a diluição pura preserva a razão molar inalterada."
        ),
        # q16
        (
            "Em uma análise volumétrica quantitativa de neutralização ácido-base, o chamado 'ponto de equivalência' (ou ponto estequiométrico) representa o instante exato em que:",
            [
                "A quantidade de matéria de íons $H^+$ provenientes do ácido equivale estequiometricamente à quantidade de matéria de íons $OH^-$ adicionados pela base.",
                "A solução atinge a temperatura crítica de ebulição com precipitação integral de sais anidros.",
                "O indicador visual atinge rigorosamente a metade exata do seu intervalo espectral visível.",
                "O volume de titulante adicionado na bureta esgota completamente a capacidade do frasco coletor.",
                "Ocorre a destruição definitiva de todas as ligações covalentes da molécula de titulante."
            ],
            "A",
            "O ponto de equivalência é o momento puramente teórico e estequiométrico da titulação no qual o número de equivalentes de ácido misturado é idêntico ao número de equivalentes de base adicionada."
        ),
        # q17
        (
            "Na titulação volumétrica de um ácido forte monoprótico (como $HCl$) por uma base forte monoprótica (como $NaOH$), ambas a $25\\,^\\circ\\text{C}$, o valor do pH no ponto de equivalência é:",
            [
                "Rigorosamente igual a $7,0$, pois os íons espectadores formados ($Na^+$ e $Cl^-$) não sofrem hidrólise salina.",
                "Igual a $1,0$, pois o ácido forte residual prevalece sobre toda a massa de solvente aquoso.",
                "Igual a $13,0$, devido ao excesso natural de base que sempre acompanha a titulação.",
                "Zero, uma vez que toda a eletricidade da solução é neutralizada de forma irreversível.",
                "Dependente da velocidade de rotação manual da torneira da bureta de vidro."
            ],
            "A",
            "Na neutralização de ácido forte por base forte a $25\\,^\\circ\\text{C}$, as espécies em solução no ponto estequiométrico são íons espectadores e água pura, resultando em $[\text{H}^+] = [\text{OH}^-] = 1,0 \\times 10^{-7}\\,\\text{mol/L}$ ($\text{pH} = 7,0$)."
        ),
        # q18
        (
            "Considere o procedimento laboratorial de volumetria de neutralização de uma alíquota de vinagre comercial (ácido acético fraco) empregando uma solução padronizada de hidróxido de sódio. Ao atingir com rigor o ponto estequiométrico da titulação, o valor do pH medido pelo potenciômetro será:",
            [
                "Básico ($\text{pH} > 7,0$), em virtude da hidrólise do ânion acetato formado na neutralização.",
                "Ácido ($\text{pH} < 7,0$), porque os ácidos fracos continuam liberando prótons indefinidamente.",
                "Exatamente $7,0$, pois qualquer reação de neutralização atinge o valor de neutralidade estrita.",
                "Negativo, já que a base forte remove os elétrons periféricos do solvente aquoso.",
                "Indeterminado, visto que soluções de ácidos fracos não atingem o ponto estequiométrico."
            ],
            "A",
            "No ponto de equivalência da titulação de ácido fraco por base forte, todo o ácido foi convertido em seu sal conjugado ($CH_3COONa$). A hidrólise do ânion básico $CH_3COO^-$ libera $OH^-$, tornando o meio básico ($\text{pH} > 7$)."
        ),
        # q19
        (
            "Por outro lado, na titulação de uma base fraca (como a amônia aquosa) utilizando uma solução-padrão de ácido forte (como o ácido clorídrico), o pH medido no ponto de equivalência é:",
            [
                "Ácido ($\text{pH} < 7,0$), decorrente da hidrólise salina do cátion amônio formado na reação.",
                "Básico ($\text{pH} > 7,0$), pois as bases mantêm sua alcalinidade natural mesmo após titulação.",
                "Neutro ($\text{pH} = 7,0$), pois a reação envolveu um ácido forte de alto poder de conversão.",
                "Igual a $14,0$, em decorrência da saturação forçada de íons cloreto na camada de difusão.",
                "Instável e flutuante, porque o cloreto de amônio se decompõe espontaneamente em hélio gasoso."
            ],
            "A",
            "No ponto de equivalência resta uma solução de cloreto de amônio ($NH_4Cl$). A hidrólise do cátion amônio ($NH_4^+ + H_2O \\rightleftharpoons NH_3 + H_3O^+$) gera prótons livres, conferindo caráter ácido ao meio ($\text{pH} < 7$)."
        ),
        # q20
        (
            "Para que um indicador ácido-base de transição de cor seja considerado adequado para sinalizar o término visual de uma titulação quantitativa, o critério técnico mandatório é que:",
            [
                "A sua faixa de viragem de pH coincida com a região de variação brusca (salto de pH) nas proximidades do ponto de equivalência.",
                "A sua cor na forma ácida seja obrigatoriamente idêntica à cor da solução do titulante na bureta.",
                "O indicador possua massa molar exatamente dez vezes maior que a massa molar do solvente.",
                "A temperatura de ebulição do indicador coincida com a temperatura ambiente de trabalho.",
                "O indicador seja solúvel apenas em solventes orgânicos apolares imiscíveis com água."
            ],
            "A",
            "Um indicador visual só reflete acuradamente o ponto final se o seu intervalo de transição de cor (zona de viragem) estiver contido no salto vertical de pH característico das vizinhanças imediatas do ponto de equivalência."
        ),
    ]

    questoes_intermediarias = [
        # q21
        (
            "Analise os sais inorgânicos a seguir quando dissolvidos individualmente em água pura desionizada a $25\\,^\\circ\\text{C}$: $KNO_3$, $Na_2CO_3$, $NH_4Cl$ e $NaF$. As soluções desses quatro sais apresentam, respectivamente, caráter:",
            [
                "Neutro, básico, ácido e básico.",
                "Ácido, neutro, básico e neutro.",
                "Básico, ácido, neutro e ácido.",
                "Neutro, ácido, básico e neutro.",
                "Básico, básico, neutro e ácido."
            ],
            "A",
            "1. $KNO_3$ (base forte/ácido forte) = neutro. 2. $Na_2CO_3$ (base forte/ácido fraco) = básico. 3. $NH_4Cl$ (base fraca/ácido forte) = ácido. 4. $NaF$ (base forte/ácido fraco) = básico. Logo: neutro, básico, ácido e básico."
        ),
        # q22
        (
            "Em relação aos parâmetros termodinâmicos que governam o equilíbrio de hidrólise de um sal de ácido fraco monoprótico e base forte, a constante de hidrólise ($K_h$) correlaciona-se formalmente com o produto iônico da água ($K_w$) e a constante de ionização ácida ($K_a$) pela expressão:",
            [
                "$K_h = \\frac{K_w}{K_a}$.",
                "$K_h = K_w \\times K_a$.",
                "$K_h = \\frac{K_a}{K_w}$.",
                "$K_h = K_w - K_a$.",
                "$K_h = \\sqrt{K_w \\times K_a}$."
            ],
            "A",
            "Multiplicando a expressão da constante da hidrólise do ânion básico ($K_h = [HA][OH^-]/[A^-]$) por $[H^+]/[H^+]$, obtém-se diretamente $K_h = \\frac{[HA]}{[A^-][H^+]} \\cdot [H^+][OH^-] = \\frac{1}{K_a} \\cdot K_w = \\frac{K_w}{K_a}$."
        ),
        # q23
        (
            "De forma análoga, para a hidrólise do cátion proveniente de um sal de ácido forte e base fraca (como $NH_4^+$ derivado de $NH_4Cl$), a respectiva constante de hidrólise ($K_h$) é calculada teoricamente pela relação:",
            [
                "$K_h = \\frac{K_w}{K_b}$.",
                "$K_h = \\frac{K_b}{K_w}$.",
                "$K_h = K_w + K_b$.",
                "$K_h = (K_w \\times K_b)^2$.",
                "$K_h = \\log(K_w / K_b)$."
            ],
            "A",
            "Para o cátion ácido derivado de base fraca, o equilíbrio $\\text{B}^+ + \\text{H}_2\\text{O} \\rightleftharpoons \\text{BOH} + \\text{H}^+$ possui constante $K_h = [BOH][H^+]/[B^+]$. Multiplicando por $[OH^-]/[OH^-]$, conclui-se que $K_h = \\frac{K_w}{K_b}$."
        ),
        # q24
        (
            "Sabendo que a constante de ionização ácida do ácido acético a $25\\,^\\circ\\text{C}$ é $K_a = 1,8 \\times 10^{-5}$ e que o produto iônico da água é $K_w = 1,0 \\times 10^{-14}$, a constante de hidrólise ($K_h$) do ânion acetato ($CH_3COO^-$) presente no acetato de potássio vale aproximadamente:",
            [
                "$5,6 \\times 10^{-10}$.",
                "$1,8 \\times 10^{-19}$.",
                "$1,8 \\times 10^{9}$.",
                "$5,6 \\times 10^{-5}$.",
                "$1,0 \\times 10^{-7}$."
            ],
            "A",
            "$K_h = \\frac{K_w}{K_a} = \\frac{1,0 \\times 10^{-14}}{1,8 \\times 10^{-5}} \\approx 0,555 \\times 10^{-9} = 5,6 \\times 10^{-10}$."
        ),
        # q25
        (
            "Uma solução aquosa de acetato de sódio ($CH_3COONa$) foi preparada na concentração analítica de $0,10\\,\\text{mol/L}$ a $25\\,^\\circ\\text{C}$. Sabendo que a constante de hidrólise do acetato é $K_h = 5,6 \\times 10^{-10}$, a concentração de íons oxidrila ($[OH^-]$) e o pH aproximado da solução (adote $\\log 7,5 \\approx 0,88$) são:",
            [
                "$[OH^-] \\approx 7,5 \\times 10^{-6}\\,\\text{mol/L}$ e $\\text{pH} \\approx 8,88$.",
                "$[OH^-] \\approx 1,0 \\times 10^{-7}\\,\\text{mol/L}$ e $\\text{pH} \\approx 7,00$.",
                "$[OH^-] \\approx 5,6 \\times 10^{-11}\\,\\text{mol/L}$ e $\\text{pH} \\approx 3,75$.",
                "$[OH^-] \\approx 2,4 \\times 10^{-3}\\,\\text{mol/L}$ e $\\text{pH} \\approx 11,38$.",
                "$[OH^-] \\approx 7,5 \\times 10^{-9}\\,\\text{mol/L}$ e $\\text{pH} \\approx 5,88$."
            ],
            "A",
            "$[OH^-] = \\sqrt{K_h \\cdot M} = \\sqrt{5,6 \\times 10^{-10} \\cdot 0,10} = \\sqrt{56 \\times 10^{-12}} \\approx 7,48 \\times 10^{-6}\\,\\text{mol/L}$. Assim, $\\text{pOH} = -\\log(7,5 \\times 10^{-6}) = 6 - 0,88 = 5,12$. Portanto, $\\text{pH} = 14 - 5,12 = 8,88$."
        ),
        # q26
        (
            "Para uma solução aquosa de cloreto de amônio ($NH_4Cl$) $0,10\\,\\text{mol/L}$ a $25\\,^\\circ\\text{C}$, cuja constante de hidrólise é $K_h = 5,6 \\times 10^{-10}$, o grau de hidrólise salina ($h$) expresso em porcentagem corresponde a:",
            [
                "$0,0075\\%$.",
                "$0,75\\%$.",
                "$5,6\\%$.",
                "$0,056\\%$.",
                "$1,34\\%$."
            ],
            "A",
            "Pela aproximação de Ostwald para hidrólise: $h = \\sqrt{\\frac{K_h}{M}} = \\sqrt{\\frac{5,6 \\times 10^{-10}}{0,10}} = \\sqrt{5,6 \\times 10^{-9}} = \\sqrt{56 \\times 10^{-10}} \\approx 7,48 \\times 10^{-5}$. Multiplicando por 100 para obter porcentagem: $h \\approx 0,0075\\%$."
        ),
        # q27
        (
            "Considere a mesma solução de cloreto de amônio ($NH_4Cl$) $0,10\\,\\text{mol/L}$ a $25\\,^\\circ\\text{C}$, sabendo que $K_b(NH_3) = 1,8 \\times 10^{-5}$ e $K_w = 1,0 \\times 10^{-14}$. Adotando $\\log 7,5 \\approx 0,88$, o pH dessa solução salina é de:",
            [
                "$5,12$.",
                "$6,88$.",
                "$7,00$.",
                "$8,88$.",
                "$4,12$."
            ],
            "A",
            "$[H^+] = \\sqrt{K_h \\cdot M} = \\sqrt{\\frac{1,0 \\times 10^{-14}}{1,8 \\times 10^{-5}} \\cdot 0,10} = \\sqrt{5,6 \\times 10^{-11}} \\approx 7,5 \\times 10^{-6}\\,\\text{mol/L}$. Logo, $\\text{pH} = -\\log(7,5 \\times 10^{-6}) = 6 - 0,88 = 5,12$."
        ),
        # q28
        (
            "Deseja-se preparar uma solução-tampão em laboratório. Entre as combinações equimolares de solutos listadas a seguir, qual delas formará efetivamente um sistema tamponante estável?",
            [
                "$0,1\\,\\text{mol/L}$ de $CH_3COOH$ misturado com $0,1\\,\\text{mol/L}$ de $CH_3COONa$.",
                "$0,1\\,\\text{mol/L}$ de $HCl$ misturado com $0,1\\,\\text{mol/L}$ de $NaCl$.",
                "$0,1\\,\\text{mol/L}$ de $NaOH$ misturado com $0,1\\,\\text{mol/L}$ de $NaCl$.",
                "$0,1\\,\\text{mol/L}$ de $HNO_3$ misturado com $0,1\\,\\text{mol/L}$ de $KNO_3$.",
                "$0,1\\,\\text{mol/L}$ de $H_2SO_4$ misturado com $0,1\\,\\text{mol/L}$ de $Na_2SO_4$."
            ],
            "A",
            "Apenas a mistura de ácido fraco ($CH_3COOH$) com seu sal de base forte ($CH_3COONa$) constitui um par conjugado amortecedor. As demais opções trazem ácidos fortes ou bases fortes, que não formam tampões."
        ),
        # q29
        (
            "Um químico misturou volumes iguais de soluções aquosas $0,20\\,\\text{mol/L}$ de ácido acético e $0,20\\,\\text{mol/L}$ de acetato de sódio a $25\\,^\\circ\\text{C}$. Sabendo que o $\\text{p}K_a$ do ácido acético nessa temperatura é exatamente $4,74$, o pH final da solução-tampão resultante é:",
            [
                "$4,74$.",
                "$7,00$.",
                "$9,26$.",
                "$2,37$.",
                "$5,74$."
            ],
            "A",
            "Como os volumes e concentrações iniciais são iguais, no tampão tem-se $[CH_3COO^-] = [CH_3COOH] = 0,10\\,\\text{mol/L}$. Pela equação de Henderson-Hasselbalch: $\\text{pH} = \\text{p}K_a + \\log(0,10/0,10) = 4,74 + \\log(1) = 4,74 + 0 = 4,74$."
        ),
        # q30
        (
            "Certa solução-tampão foi preparada contendo ácido fórmico ($HCOOH$, $\\text{p}K_a = 3,74$) na concentração molar de $0,10\\,\\text{mol/L}$ e formiato de sódio ($HCOONa$) na concentração de $1,0\\,\\text{mol/L}$. O valor de pH calculado para esse tampão é:",
            [
                "$4,74$.",
                "$3,74$.",
                "$2,74$.",
                "$5,74$.",
                "$1,00$."
            ],
            "A",
            "Pela equação de Henderson-Hasselbalch: $\\text{pH} = \\text{p}K_a + \\log\\left(\\frac{[HCOO^-]}{[HCOOH]}\\right) = 3,74 + \\log\\left(\\frac{1,0}{0,10}\\right) = 3,74 + \\log(10) = 3,74 + 1,00 = 4,74$."
        ),
        # q31
        (
            "Em um frasco contendo um tampão básico amoniacal, misturou-se amônia aquosa ($NH_3$) $0,10\\,\\text{mol/L}$ e cloreto de amônio ($NH_4Cl$) $0,10\\,\\text{mol/L}$ a $25\\,^\\circ\\text{C}$. Dado que o $\\text{p}K_b$ da amônia vale $4,74$, os valores do pOH e do pH desse tampão são, respectivamente:",
            [
                "$\\text{pOH} = 4,74$ e $\\text{pH} = 9,26$.",
                "$\\text{pOH} = 9,26$ e $\\text{pH} = 4,74$.",
                "$\\text{pOH} = 7,00$ e $\\text{pH} = 7,00$.",
                "$\\text{pOH} = 1,00$ e $\\text{pH} = 13,00$.",
                "$\\text{pOH} = 5,74$ e $\\text{pH} = 8,26$."
            ],
            "A",
            "Pela equação de Henderson-Hasselbalch para bases fracas: $\\text{pOH} = \\text{p}K_b + \\log\\left(\\frac{[NH_4^+]}{[NH_3]}\\right) = 4,74 + \\log(1) = 4,74$. Como $\\text{pH} + \\text{pOH} = 14,0$, temos $\\text{pH} = 14,0 - 4,74 = 9,26$."
        ),
        # q32
        (
            "Um pesquisador precisa formular uma solução-tampão acética com $\\text{pH} = 5,04$. Sabendo que o $\\text{p}K_a$ do ácido acético é $4,74$ e adotando o dado de que $\\log(2,0) = 0,30$, a razão molar necessária entre a base conjugada e o ácido ($[CH_3COO^-] / [CH_3COOH]$) deve ser de:",
            [
                "$2,0$.",
                "$0,50$.",
                "$1,0$.",
                "$3,0$.",
                "$10,0$."
            ],
            "A",
            "$\\text{pH} = \\text{p}K_a + \\log\\left(\\frac{[A^-]}{[HA]}\\right) \\implies 5,04 = 4,74 + \\log\\left(\\frac{[A^-]}{[HA]}\\right) \\implies \\log\\left(\\frac{[A^-]}{[HA]}\\right) = 0,30$. Como $\\log(2,0) = 0,30$, a razão necessária é $2,0$."
        ),
        # q33
        (
            "Durante a construção gráfica de uma curva de titulação de $50\\,\\text{mL}$ de ácido acético $0,10\\,\\text{mol/L}$ por hidróxido de sódio $0,10\\,\\text{mol/L}$, o 'ponto de meia-titulação' (ou ponto de semi-equivalência) ocorre com a adição de $25\\,\\text{mL}$ de base. Nesse ponto exato da curva:",
            [
                "A metade do ácido inicial foi convertida em sal, de modo que $[CH_3COOH] = [CH_3COO^-]$ e, portanto, $\\text{pH} = \\text{p}K_a$.",
                "Todo o ácido foi neutralizado e o pH atinge o patamar de neutralidade estrita de $7,00$.",
                "A solução atinge condutibilidade elétrica máxima e o pH se estabiliza em $14,0$.",
                "Ocorre a precipitação cristalina do sal e o pH cai abruptamente para zero.",
                "A solução perde completamente a capacidade de sofrer diluição volumétrica."
            ],
            "A",
            "Na meia-equivalência, metade da quantidade inicial de ácido fraco reagiu gerando sal, resultando em concentrações idênticas de ácido e base conjugada. Assim, a razão vale 1 e o pH é numericamente idêntico ao $\\text{p}K_a$."
        ),
        # q34
        (
            "Em uma titulação de controle analítico, uma alíquota de $25,0\\,\\text{mL}$ de ácido clorídrico ($HCl$) $0,20\\,\\text{mol/L}$ é neutralizada por uma solução de hidróxido de sódio ($NaOH$) padronizada na concentração de $0,10\\,\\text{mol/L}$. O volume de titulante necessário para atingir o ponto de equivalência é de:",
            [
                "$50,0\\,\\text{mL}$.",
                "$25,0\\,\\text{mL}$.",
                "$12,5\\,\\text{mL}$.",
                "$100,0\\,\\text{mL}$.",
                "$75,0\\,\\text{mL}$."
            ],
            "A",
            "No ponto estequiométrico: $n_a = n_b \\implies M_a \\cdot V_a = M_b \\cdot V_b \\implies 0,20\\,\\text{mol/L} \\times 25,0\\,\\text{mL} = 0,10\\,\\text{mol/L} \\times V_b \\implies V_b = \\frac{5,0}{0,10} = 50,0\\,\\text{mL}$."
        ),
        # q35
        (
            "Considere a titulação de $100\\,\\text{mL}$ de $HCl$ $0,10\\,\\text{mol/L}$ com $NaOH$ $0,10\\,\\text{mol/L}$ a $25\\,^\\circ\\text{C}$. Ao adicionar apenas $50\\,\\text{mL}$ de titulante (antes do ponto de equivalência), sabendo que $\\log 3,33 \\approx 0,52$, o pH medido nessa mistura reacional é aproximadamente:",
            [
                "$1,48$.",
                "$1,00$.",
                "$2,00$.",
                "$3,33$.",
                "$7,00$."
            ],
            "A",
            "Mols de $H^+$ inicial: $0,100\\,\\text{L} \\times 0,10 = 0,010\\,\\text{mol}$. Mols de $OH^-$ adicionados: $0,050\\,\\text{L} \\times 0,10 = 0,005\\,\\text{mol}$. Restam $0,005\\,\\text{mol}$ de $H^+$ em volume total de $150\\,\\text{mL} = 0,150\\,\\text{L}$. $[H^+] = 0,005/0,150 = 0,0333\\,\\text{mol/L} = 3,33 \\times 10^{-2}\\,\\text{mol/L}$. $\\text{pH} = 2 - \\log(3,33) = 2 - 0,52 = 1,48$."
        ),
        # q36
        (
            "Na mesma titulação de $100\\,\\text{mL}$ de $HCl$ $0,10\\,\\text{mol/L}$ com $NaOH$ $0,10\\,\\text{mol/L}$, quando o volume de titulante adicionado atinge $110\\,\\text{mL}$ (após o ponto de equivalência com excesso de base forte), o pH da solução (dado $\\log 4,76 \\approx 0,68$) vale aproximadamente:",
            [
                "$11,68$.",
                "$12,00$.",
                "$13,00$.",
                "$9,32$.",
                "$8,68$."
            ],
            "A",
            "Mols de $OH^-$ total: $0,110\\,\\text{L} \\times 0,10 = 0,0110\\,\\text{mol}$. Mols de $H^+$ inicial: $0,0100\\,\\text{mol}$. Excesso de $OH^-$: $0,0010\\,\\text{mol}$ em $V = 100 + 110 = 210\\,\\text{mL} = 0,210\\,\\text{L}$. $[OH^-] = 0,0010/0,210 \\approx 4,76 \\times 10^{-3}\\,\\text{mol/L}$. $\\text{pOH} = 3 - 0,68 = 2,32$. Portanto, $\\text{pH} = 14,0 - 2,32 = 11,68$."
        ),
        # q37
        (
            "Em uma titulação de $25\\,\\text{mL}$ de ácido acético $0,10\\,\\text{mol/L}$ com $NaOH$ $0,10\\,\\text{mol/L}$, sabe-se que o ponto de equivalência ocorre em $\\text{pH} \\approx 8,72$. Dentre os indicadores visuais disponíveis: alaranjado de metila (faixa $3,1$ a $4,4$), vermelho de metila (faixa $4,2$ a $6,3$) e fenolftaleína (faixa $8,2$ a $10,0$), o indicador mais apropriado para minimizar o erro de titulação é:",
            [
                "A fenolftaleína, cuja faixa de viragem alcalina ($8,2$ a $10,0$) engloba com exatidão o pH de equivalência do sistema.",
                "O alaranjado de metila, pois sua viragem ácida evita a saturação iônica dos ânions acetato.",
                "O vermelho de metila, porque ácidos fracos sempre viram na metade da escala de pH.",
                "Qualquer um indistintamente, já que indicadores visuais não dependem da faixa de pH.",
                "Nenhum, pois não é possível titular ácidos fracos em laboratório por via volumétrica."
            ],
            "A",
            "Como o sal formado (acetato de sódio) sofre hidrólise básica com pH no ponto de equivalência em $8,72$, a fenolftaleína é o indicador perfeito, pois sua zona de viragem ($8,2$ a $10,0$) sobrepõe-se com precisão ao ponto estequiométrico."
        ),
        # q38
        (
            "Dispõe-se de dois frascos de soluções-tampão acéticas, ambas formuladas na proporção $[CH_3COO^-]/[CH_3COOH] = 1,0$ ($\text{pH} = 4,74$): o Frasco A possui concentrações analíticas de $1,0\\,\\text{mol/L}$ de cada espécie, enquanto o Frasco B possui concentrações de $0,010\\,\\text{mol/L}$ de cada espécie. Comparando os dois tampões:",
            [
                "Ambos apresentam rigorosamente o mesmo pH inicial ($4,74$), mas o Frasco A possui capacidade tamponante cem vezes maior que o Frasco B.",
                "O Frasco A possui pH muito mais alcalino que o Frasco B devido à maior massa dissolvida.",
                "O Frasco B resiste muito melhor à adição de ácidos do que o Frasco A por ser mais diluído.",
                "Ambos possuem a mesma exata capacidade de amortecimento frente a adições de ácidos e bases fortes.",
                "O Frasco A perde suas propriedades tamponantes imediatamente por excesso de concentração salina."
            ],
            "A",
            "O pH depende da razão entre base e ácido (que é $1,0$ em ambos, logo $\\text{pH} = 4,74$). No entanto, a capacidade tamponante (quantidade de ácido ou base forte suportada sem variação expressiva) é proporcional às concentrações absolutas das espécies, sendo cem vezes maior em A."
        ),
        # q39
        (
            "Adiciona-se $0,010\\,\\text{mol}$ de gás $HCl$ anidro a $1,0\\,\\text{L}$ de uma solução-tampão contendo ácido acético $0,10\\,\\text{mol/L}$ e acetato de sódio $0,10\\,\\text{mol/L}$ (volume mantido constante, $\\text{p}K_a = 4,74$). Adotando $\\log(0,090/0,110) = \\log(0,818) \\approx -0,09$, o novo valor do pH do tampão é:",
            [
                "$4,65$.",
                "$3,74$.",
                "$4,74$.",
                "$4,83$.",
                "$2,00$."
            ],
            "A",
            "A adição de $0,010\\,\\text{mol}$ de $H^+$ consome acetato e forma ácido acético: $[A^-]_{novo} = 0,10 - 0,010 = 0,090\\,\\text{mol/L}$ e $[HA]_{novo} = 0,10 + 0,010 = 0,110\\,\\text{mol/L}$. $\\text{pH} = 4,74 + \\log(0,090/0,110) = 4,74 - 0,09 = 4,65$."
        ),
        # q40
        (
            "Se, por outro lado, adicionarmos $0,010\\,\\text{mol}$ de pastilhas de $NaOH$ sólido a $1,0\\,\\text{L}$ do mesmo tampão acético original ($0,10\\,\\text{mol/L}$ em cada componente, $\\text{p}K_a = 4,74$, sem variação volumétrica), dado que $\\log(0,110/0,090) \\approx +0,09$, o novo pH do meio é:",
            [
                "$4,83$.",
                "$4,74$.",
                "$4,65$.",
                "$5,74$.",
                "$12,00$."
            ],
            "A",
            "O $OH^-$ adicionado consome o ácido fraco e forma acetato: $[HA]_{novo} = 0,10 - 0,010 = 0,090\\,\\text{mol/L}$ e $[A^-]_{novo} = 0,10 + 0,010 = 0,110\\,\\text{mol/L}$. $\\text{pH} = 4,74 + \\log(0,110/0,090) = 4,74 + 0,09 = 4,83$."
        ),
    ]

    questoes_dificeis = [
        # q41
        (
            "O cianeto de sódio ($NaCN$) é um sal tóxico derivado do ácido cianídrico ($HCN$, um ácido fraquíssimo com $K_a = 4,9 \\times 10^{-10}$ a $25\\,^\\circ\\text{C}$). Um analista ambiental prepara uma solução aquosa de $NaCN$ na concentração analítica de $0,050\\,\\text{mol/L}$ a $25\\,^\\circ\\text{C}$ ($K_w = 1,0 \\times 10^{-14}$). Considerando a hidrólise do ânion cianeto ($CN^- + H_2O \\rightleftharpoons HCN + OH^-$) e sabendo que $\\log 3,2 \\approx 0,51$, determine o valor do pH dessa solução aquosa:\n\n- **Etapa 1:** Calcule a constante de hidrólise ($K_h$) do ânion cianeto a partir da razão entre $K_w$ e $K_a$.\n- **Etapa 2:** Aplique o equilíbrio para determinar $[OH^-]$, calcule o pOH e converta para a escala de pH.",
            [
                "$11,01$.",
                "$9,82$.",
                "$8,51$.",
                "$12,49$.",
                "$7,00$."
            ],
            "A",
            "- **Etapa 1:** $K_h = \\frac{K_w}{K_a} = \\frac{1,0 \\times 10^{-14}}{4,9 \\times 10^{-10}} \\approx 2,04 \\times 10^{-5}$.\\n- **Etapa 2:** Como $K_h$ é pequeno, $[OH^-] = \\sqrt{K_h \\cdot M} = \\sqrt{2,04 \\times 10^{-5} \\times 0,050} = \\sqrt{1,02 \\times 10^{-6}} \\approx 1,01 \\times 10^{-3}\\,\\text{mol/L}$. $\\text{pOH} = -\\log(1,01 \\times 10^{-3}) \\approx 2,995 \\approx 3,00$ (ou mais refinado: $\\sqrt{1,02} \\approx 1,01$). Logo, $\\text{pH} = 14,0 - 2,99 = 11,01$."
        ),
        # q42
        (
            "Em relação ao sal formiato de amônio ($HCOONH_4$), tanto o cátion quanto o ânion sofrem hidrólise salina simultânea a $25\\,^\\circ\\text{C}$. Dados $K_a(HCOOH) = 1,8 \\times 10^{-4}$, $K_b(NH_3) = 1,8 \\times 10^{-5}$ e $K_w = 1,0 \\times 10^{-14}$, deduza e calcule o pH resultante da solução aquosa desse sal:\n\n- **Etapa 1:** Avalie a dedução clássica da concentração hidrogeniônica para sais de ácido fraco e base fraca, dada por $[H^+] = \\sqrt{\\frac{K_w \\cdot K_a}{K_b}}$.\n- **Etapa 2:** Substitua os valores numéricos, extraia a raiz quadrada e calcule o pH sabendo que $\\text{pH} = 7 + \\frac{1}{2}(\\text{p}K_a - \\text{p}K_b)$.",
            [
                "$6,50$.",
                "$7,50$.",
                "$7,00$.",
                "$5,50$.",
                "$8,00$."
            ],
            "A",
            "- **Etapa 1:** Em sais de ácido fraco e base fraca, o equilíbrio independe da concentração molar do sal em primeira aproximação, sendo regido por $[H^+] = \\sqrt{\\frac{K_w \\cdot K_a}{K_b}}$.\\n- **Etapa 2:** $\\text{p}K_a = -\\log(1,8 \\times 10^{-4}) = 3,74$ e $\\text{p}K_b = -\\log(1,8 \\times 10^{-5}) = 4,74$. Aplicando a expressão: $\\text{pH} = 7 + \\frac{1}{2}(3,74 - 4,74) = 7 + \\frac{1}{2}(-1,00) = 7 - 0,50 = 6,50$. O meio é ligeiramente ácido porque $K_a > K_b$."
        ),
        # q43
        (
            "Cátions metálicos trivalentes hidratados de reduzido raio iônico, como o íon alumínio ($[Al(H_2O)_6]^{3+}$), atuam em solução aquosa como ácidos conjugados fortes sofrendo desprotonação sucessiva. Considere uma solução aquosa $0,010\\,\\text{mol/L}$ de cloreto de alumínio ($AlCl_3$) a $25\\,^\\circ\\text{C}$, cuja primeira constante de hidrólise ácida do complexo hidratado é $K_a = 1,0 \\times 10^{-5}$. Determine o pH dessa solução:\n\n- **Etapa 1:** Equacione o equilíbrio $[Al(H_2O)_6]^{3+}_{(aq)} + H_2O_{(l)} \\rightleftharpoons [Al(H_2O)_5(OH)]^{2+}_{(aq)} + H_3O^+_{(aq)}$ e monte a expressão de $K_a$.\n- **Etapa 2:** Calcule $[H^+] = \\sqrt{K_a \\cdot M}$ e obtenha o pH.",
            [
                "$3,50$.",
                "$5,00$.",
                "$2,00$.",
                "$4,50$.",
                "$6,00$."
            ],
            "A",
            "- **Etapa 1:** O complexo hexa-aquoso de alumínio atua como ácido de Brønsted desprotonando a água com constante $K_a = \\frac{[[Al(H_2O)_5(OH)]^{2+}][H_3O^+]}{[[Al(H_2O)_6]^{3+}]}$.\\n- **Etapa 2:** Como a ionização é baixa, $[H^+] = \\sqrt{K_a \\cdot M} = \\sqrt{1,0 \\times 10^{-5} \\times 0,010} = \\sqrt{1,0 \\times 10^{-7}} = \\sqrt{10 \\times 10^{-8}} \\approx 3,16 \\times 10^{-4}\\,\\text{mol/L}$. $\\text{pH} = -\\log(10^{-3,5}) = 3,50$."
        ),
        # q44
        (
            "Para mimetizar o ambiente intracelular em ensaios biológicos, um biotecnologista necessita formular $1,0\\,\\text{L}$ de tampão fosfato na concentração analítica total de solutos de $0,10\\,\\text{mol/L}$ e rigorosamente ajustado em $\\text{pH} = 7,40$. O par conjugado selecionado é $H_2PO_4^- / HPO_4^{2-}$ derivado do ácido fosfórico, cujo $\\text{p}K_{a2}$ vale $7,20$. Adotando $10^{0,20} \\approx 1,58$, calcule a quantidade de matéria (em mols) necessária de monohidrogenofosfato ($HPO_4^{2-}$) para preparar esse litro de tampão:\n\n- **Etapa 1:** Utilize a equação de Henderson-Hasselbalch para calcular a razão molar $R = [HPO_4^{2-}] / [H_2PO_4^-]$.\n- **Etapa 2:** Estabeleça o sistema linear com a concentração analítica total $[HPO_4^{2-}] + [H_2PO_4^-] = 0,10\\,\\text{mol/L}$ e resolva para $[HPO_4^{2-}]$.",
            [
                "$0,061\\,\\text{mol}$.",
                "$0,039\\,\\text{mol}$.",
                "$0,050\\,\\text{mol}$.",
                "$0,082\\,\\text{mol}$.",
                "$0,015\\,\\text{mol}$."
            ],
            "A",
            "- **Etapa 1:** $\\text{pH} = \\text{p}K_{a2} + \\log(R) \\implies 7,40 = 7,20 + \\log(R) \\implies \\log(R) = 0,20 \\implies R = 1,58$. Logo, $[HPO_4^{2-}] = 1,58 \\cdot [H_2PO_4^-]$.\\n- **Etapa 2:** $[HPO_4^{2-}] + [H_2PO_4^-] = 0,10 \\implies 1,58 [H_2PO_4^-] + [H_2PO_4^-] = 0,10 \\implies 2,58 [H_2PO_4^-] = 0,10 \\implies [H_2PO_4^-] \\approx 0,0388\\,\\text{mol/L}$. Portanto, $[HPO_4^{2-}] = 0,10 - 0,0388 \\approx 0,0612\\,\\text{mol/L}$. Para $1,0\\,\\text{L}$, necessita-se de aproximadamente $0,061\\,\\text{mol}$."
        ),
        # q45
        (
            "Em um frasco de laboratório, tem-se $500\\,\\text{mL}$ de um tampão amoniacal contendo $NH_3$ $0,20\\,\\text{mol/L}$ e $NH_4Cl$ $0,20\\,\\text{mol/L}$ ($\text{p}K_b = 4,74$, $\\text{pH}_{inicial} = 9,26$). A essa solução adicionam-se $50\\,\\text{mL}$ de ácido clorídrico ($HCl$) $0,50\\,\\text{mol/L}$ (supondo volumes rigorosamente aditivos). Adotando $\\log(0,075/0,125) = \\log(0,60) \\approx -0,22$, o novo pH da solução após a introdução do ácido é de:\n\n- **Etapa 1:** Calcule as quantidades de mols iniciais de $NH_3$, $NH_4^+$ e os mols de $H^+$ adicionados, determinando as novas quantidades de matéria após a neutralização estequiométrica.\n- **Etapa 2:** Aplique a equação de Henderson-Hasselbalch para o par amônia/amônio e determine o novo pH.",
            [
                "$9,04$.",
                "$8,74$.",
                "$9,26$.",
                "$9,48$.",
                "$8,26$."
            ],
            "A",
            "- **Etapa 1:** $n(NH_3) = 0,500 \\times 0,20 = 0,100\\,\\text{mol}$; $n(NH_4^+) = 0,100\\,\\text{mol}$. Adiciona-se $n(H^+) = 0,050 \\times 0,50 = 0,025\\,\\text{mol}$. Reação: $NH_3 + H^+ \\to NH_4^+$. Mols finais: $n(NH_3) = 0,100 - 0,025 = 0,075\\,\\text{mol}$; $n(NH_4^+) = 0,100 + 0,025 = 0,125\\,\\text{mol}$.\\n- **Etapa 2:** $\\text{pOH} = \\text{p}K_b + \\log(n(NH_4^+)/n(NH_3)) = 4,74 + \\log(0,125/0,075) = 4,74 + \\log(1,667) = 4,74 + 0,22 = 4,96$. Logo, $\\text{pH} = 14,0 - 4,96 = 9,04$."
        ),
        # q46
        (
            "Um volume de $1,0\\,\\text{L}$ de solução-tampão acética foi preparado com ácido acético $0,40\\,\\text{mol/L}$ e acetato de sódio $0,40\\,\\text{mol/L}$ ($\text{p}K_a = 4,74$). A essa solução é adicionado hidróxido de sódio sólido até que metade ($50\\%$) de todo o ácido acético originalmente presente seja neutralizado e convertido em íon acetato (despreze a variação de volume). Sabendo que $\\log(3) \\approx 0,48$, o pH final atingido é de:\n\n- **Etapa 1:** Calcule a nova composição molar de ácido acético e acetato de sódio após a neutralização de $50\\%$ do ácido acético.\n- **Etapa 2:** Aplique a equação de Henderson-Hasselbalch com a nova razão molar e determine o valor do pH.",
            [
                "$5,22$.",
                "$4,74$.",
                "$4,26$.",
                "$5,50$.",
                "$6,00$."
            ],
            "A",
            "- **Etapa 1:** Mols iniciais: $n(HA) = 0,40\\,\\text{mol}$, $n(A^-) = 0,40\\,\\text{mol}$. Reagem $50\\%$ de $HA$, ou seja, $0,20\\,\\text{mol}$ de $HA$ consom $OH^-$ e viram $A^-$. Finais: $n(HA) = 0,40 - 0,20 = 0,20\\,\\text{mol}$; $n(A^-) = 0,40 + 0,20 = 0,60\\,\\text{mol}$.\\n- **Etapa 2:** Razão $[A^-]/[HA] = 0,60/0,20 = 3,0$. $\\text{pH} = \\text{p}K_a + \\log(3,0) = 4,74 + 0,48 = 5,22$."
        ),
        # q47
        (
            "Em um ensaio analítico de padronização, um químico pesou exatamente $0,610\\,\\text{g}$ de um ácido orgânico fraco monoprótico desconhecido e dissolveu-o em $100\\,\\text{mL}$ de água pura. A titulação dessa amostra exigiu exatamente $50,0\\,\\text{mL}$ de $NaOH$ $0,100\\,\\text{mol/L}$ para atingir o ponto de equivalência. Além disso, no ponto de meia-equivalência (ao adicionar $25,0\\,\\text{mL}$ de base), o pH medido foi de $4,20$. A massa molar do ácido e a sua constante de ionização ácida ($K_a$) são, respectivamente (dado $10^{-4,20} \\approx 6,3 \\times 10^{-5}$):\n\n- **Etapa 1:** Determine os mols de ácido titulados a partir da relação estequiométrica $n_{ácido} = M_b \\cdot V_b$ e calcule a massa molar $M = m / n$.\n- **Etapa 2:** No ponto de meia-titulação, utilize a equivalência $\\text{pH} = \\text{p}K_a$ para determinar o valor da constante $K_a$.",
            [
                "$122\\,\\text{g/mol}$ e $6,3 \\times 10^{-5}$.",
                "$61,0\\,\\text{g/mol}$ e $1,0 \\times 10^{-4}$.",
                "$244\\,\\text{g/mol}$ e $1,6 \\times 10^{-5}$.",
                "$180\\,\\text{g/mol}$ e $6,3 \\times 10^{-5}$.",
                "$122\\,\\text{g/mol}$ e $1,8 \\times 10^{-4}$."
            ],
            "A",
            "- **Etapa 1:** $n(OH^-) = 0,100\\,\\text{mol/L} \\times 0,0500\\,\\text{L} = 0,00500\\,\\text{mol}$. Como o ácido é monoprótico, $n_{ácido} = 0,00500\\,\\text{mol}$. Massa molar $M = \\frac{0,610\\,\\text{g}}{0,00500\\,\\text{mol}} = 122\\,\\text{g/mol}$ (correspondendo à massa do ácido benzoico, $C_7H_6O_2$).\\n- **Etapa 2:** No ponto de semi-equivalência ($25,0\\,\\text{mL}$), $[HA] = [A^-]$, logo $\\text{p}K_a = \\text{pH} = 4,20$. Assim, $K_a = 10^{-4,20} \\approx 6,3 \\times 10^{-5}$."
        ),
        # q48
        (
            "Um ácido diprótico fraco ($H_2A$, como o ácido maleico) possui constantes de ionização sucessivas bem distintas ($K_{a1} = 1,0 \\times 10^{-2}$ e $K_{a2} = 1,0 \\times 10^{-6}$). Ao titular uma alíquota de $20\\,\\text{mL}$ desse ácido $0,10\\,\\text{mol/L}$ com $NaOH$ $0,10\\,\\text{mol/L}$, a curva de titulação exibirá dois pontos de equivalência nítidos. Os volumes de base necessários para alcançar o primeiro e o segundo ponto de equivalência são, respectivamente:\n\n- **Etapa 1:** Equacione as duas desprotonações consecutivas e calcule os mols de $OH^-$ para neutralizar o primeiro próton formando $HA^-$.\n- **Etapa 2:** Calcule os mols adicionais de base para neutralizar o segundo próton convertendo $HA^-$ em $A^{2-}$ e determine o volume acumulado total de titulante.",
            [
                "$20\\,\\text{mL}$ e $40\\,\\text{mL}$.",
                "$10\\,\\text{mL}$ e $20\\,\\text{mL}$.",
                "$20\\,\\text{mL}$ e $20\\,\\text{mL}$.",
                "$40\\,\\text{mL}$ e $80\\,\\text{mL}$.",
                "$10\\,\\text{mL}$ e $30\\,\\text{mL}$."
            ],
            "A",
            "- **Etapa 1:** $n(H_2A) = 0,020\\,\\text{L} \\times 0,10\\,\\text{mol/L} = 0,0020\\,\\text{mol}$. Para converter $H_2A \\to HA^-$ consome-se $0,0020\\,\\text{mol}$ de $OH^-$. Volume de $NaOH$ $0,10\\,\\text{mol/L}$: $V_1 = \\frac{0,0020}{0,10} = 0,020\\,\\text{L} = 20\\,\\text{mL}$.\\n- **Etapa 2:** Para converter $HA^- \\to A^{2-}$, consome-se mais $0,0020\\,\\text{mol}$ de $OH^-$, exigindo outros $20\\,\\text{mL}$. O volume total acumulado na bureta no segundo ponto de equivalência é $20 + 20 = 40\\,\\text{mL}$."
        ),
        # q49
        (
            "Uma amostra de $50,0\\,\\text{mL}$ de ácido benzoico ($C_6H_5COOH$, $K_a = 6,3 \\times 10^{-5}$ a $25\\,^\\circ\\text{C}$) $0,10\\,\\text{mol/L}$ é titulada com solução-padrão de $NaOH$ $0,10\\,\\text{mol/L}$. Sabendo que no ponto de equivalência o volume total da solução é de $100,0\\,\\text{mL}$ e adotando $\\log 2,8 \\approx 0,45$, calcule o valor do pH exatamente no ponto de equivalência:\n\n- **Etapa 1:** Determine a concentração analítica de benzoato de sódio na solução final de $100\\,\\text{mL}$ e calcule a constante de hidrólise $K_h = K_w / K_a$.\n- **Etapa 2:** Aplique $[OH^-] = \\sqrt{K_h \\cdot M}$, calcule o pOH e converta para pH.",
            [
                "$8,45$.",
                "$7,00$.",
                "$9,55$.",
                "$5,55$.",
                "$8,90$."
            ],
            "A",
            "- **Etapa 1:** Mols de sal formado: $0,050\\,\\text{L} \\times 0,10 = 0,0050\\,\\text{mol}$. Volume total = $50 + 50 = 100\\,\\text{mL} = 0,100\\,\\text{L}$. Concentração do sal: $M = 0,0050/0,100 = 0,050\\,\\text{mol/L}$. $K_h = \\frac{1,0 \\times 10^{-14}}{6,3 \\times 10^{-5}} \\approx 1,59 \\times 10^{-10}$.\\n- **Etapa 2:** $[OH^-] = \\sqrt{1,59 \\times 10^{-10} \\times 0,050} = \\sqrt{7,95 \\times 10^{-12}} \\approx 2,82 \\times 10^{-6}\\,\\text{mol/L}$. $\\text{pOH} = 6 - 0,45 = 5,55$. Logo, $\\text{pH} = 14,0 - 5,55 = 8,45$."
        ),
        # q50
        (
            "Em uma titulação de $20,0\\,\\text{mL}$ de solução de amônia ($NH_3$, $K_b = 1,8 \\times 10^{-5}$) $0,150\\,\\text{mol/L}$ com ácido clorídrico ($HCl$) $0,150\\,\\text{mol/L}$ a $25\\,^\\circ\\text{C}$, atinge-se o ponto de equivalência com a adição de $20,0\\,\\text{mL}$ de ácido (volume total $= 40,0\\,\\text{mL}$). Sabendo que $\\log 6,5 \\approx 0,81$, o pH no ponto de equivalência vale aproximadamente:\n\n- **Etapa 1:** Determine a concentração molar de íons amônio ($NH_4^+$) na mistura e a respectiva constante de hidrólise $K_h$.\n- **Etapa 2:** Calcule $[H^+] = \\sqrt{K_h \\cdot M}$ e deduza o pH do meio resultante.",
            [
                "$5,19$.",
                "$7,00$.",
                "$4,81$.",
                "$6,19$.",
                "$8,81$."
            ],
            "A",
            "- **Etapa 1:** Mols de $NH_4Cl$ formado: $0,020\\,\\text{L} \\times 0,150\\,\\text{mol/L} = 0,0030\\,\\text{mol}$. Volume final $= 40,0\\,\\text{mL} = 0,040\\,\\text{L}$. Concentração de $NH_4^+$: $M = 0,0030/0,040 = 0,075\\,\\text{mol/L}$. $K_h = \\frac{1,0 \\times 10^{-14}}{1,8 \\times 10^{-5}} \\approx 5,56 \\times 10^{-10}$.\\n- **Etapa 2:** $[H^+] = \\sqrt{5,56 \\times 10^{-10} \\times 0,075} = \\sqrt{4,17 \\times 10^{-11}} = \\sqrt{41,7 \\times 10^{-12}} \\approx 6,46 \\times 10^{-6}\\,\\text{mol/L}$. $\\text{pH} = 6 - \\log(6,5) = 6 - 0,81 = 5,19$."
        ),
        # q51
        (
            "Em situações clínicas de hipoventilação pulmonar obstrutiva, a retenção de dióxido de carbono ($CO_2$) gasoso no organismo eleva a concentração plasmática de ácido carbônico ($H_2CO_3$), gerando um quadro conhecido como acidose respiratória. Considerando a equação de Henderson-Hasselbalch adaptada ao sangue humano:\n$$\\text{pH} = 6,10 + \\log\\left(\\frac{[HCO_3^-]}{0,030 \\cdot P_{CO2}}\\right)$$\nSe a pressão parcial $P_{CO2}$ sobe de $40\\,\\text{mmHg}$ (normal) para $80\\,\\text{mmHg}$, enquanto a concentração de bicarbonato ($[HCO_3^-]$) permanece inicialmente em $24\\,\\text{mmol/L}$, adote $\\log(10) = 1,0$ e determine o novo pH plasmático:\n\n- **Etapa 1:** Calcule a concentração dissolvida de $CO_2$ a partir do produto $0,030 \\times P_{CO2}$ em $\\text{mmol/L}$.\n- **Etapa 2:** Aplique a equação e determine a variação no pH plasmático.",
            [
                "$7,10$.",
                "$7,40$.",
                "$6,80$.",
                "$7,70$.",
                "$6,10$."
            ],
            "A",
            "- **Etapa 1:** Concentração de $CO_2$ dissolvido: $0,030 \\times 80 = 2,40\\,\\text{mmol/L}$.\\n- **Etapa 2:** Razão $[HCO_3^-]/[CO_2] = 24 / 2,40 = 10$. Aplicando na equação: $\\text{pH} = 6,10 + \\log(10) = 6,10 + 1,00 = 7,10$. Trata-se de uma severa acidose respiratória (o pH fisiológico caiu de $7,40$ para $7,10$)."
        ),
        # q52
        (
            "Para evidenciar de forma inequívoca o efeito tamponante, um estudante compara a adição de $1,0\\,\\text{mL}$ de $HCl$ $1,0\\,\\text{mol/L}$ a dois sistemas distintos: Sistema 1 ($1,0\\,\\text{L}$ de água pura com $\\text{pH} = 7,0$) e Sistema 2 ($1,0\\,\\text{L}$ de tampão acético $0,10\\,\\text{mol/L}$ / acetato $0,10\\,\\text{mol/L}$ com $\\text{pH} = 4,74$). A variação de pH ($\\|\\Delta\\text{pH}\\|$) observada no Sistema 1 e no Sistema 2 é, respectivamente (dado $\\log(0,099/0,101) \\approx -0,009$):\n\n- **Etapa 1:** Calcule o novo pH do Sistema 1 após diluir $1,0 \\times 10^{-3}\\,\\text{mol}$ de $H^+$ em $1,0\\,\\text{L}$ de água pura.\n- **Etapa 2:** Calcule o novo pH do Sistema 2 aplicando Henderson-Hasselbalch e compare as grandezas de $\\|\\Delta\\text{pH}\\|$.",
            [
                "$\\|\\Delta\\text{pH}\\| = 4,00$ no Sistema 1 e $\\|\\Delta\\text{pH}\\| \\approx 0,01$ no Sistema 2.",
                "$\\|\\Delta\\text{pH}\\| = 0,01$ no Sistema 1 e $\\|\\Delta\\text{pH}\\| = 4,00$ no Sistema 2.",
                "$\\|\\Delta\\text{pH}\\| = 1,00$ em ambos os sistemas.",
                "$\\|\\Delta\\text{pH}\\| = 0,10$ no Sistema 1 e $\\|\\Delta\\text{pH}\\| = 2,00$ no Sistema 2.",
                "$\\|\\Delta\\text{pH}\\| = 7,00$ no Sistema 1 e $\\|\\Delta\\text{pH}\\| = 0,00$ no Sistema 2."
            ],
            "A",
            "- **Etapa 1:** Na água pura, $[H^+] = 1,0 \\times 10^{-3}\\,\\text{mol/L}$, resultando em $\\text{pH} = 3,00$. Assim, $\\|\\Delta\\text{pH}\\| = |3,00 - 7,00| = 4,00$ (uma variação brutal de 4 unidades de pH).\\n- **Etapa 2:** No tampão: $[A^-] = 0,10 - 0,001 = 0,099$ e $[HA] = 0,10 + 0,001 = 0,101$. $\\text{pH} = 4,74 + \\log(0,099/0,101) = 4,74 - 0,009 = 4,731$. A variação é $\\|\\Delta\\text{pH}\\| = |4,731 - 4,74| \\approx 0,01$ unidade."
        ),
        # q53
        (
            "Em uma análise potenciométrica de uma mistura líquida contendo ácido clorídrico ($HCl$) e ácido acético ($CH_3COOH$) titulados conjuntamente com $NaOH$ padronizado, observam-se no gráfico de titulação dois saltos sucessivos de pH. O primeiro salto brusco de pH corresponde à:",
            [
                "Neutralização completa e preferencial do ácido forte ($HCl$), antes que o ácido fraco comece a ser apreciável e estequiometricamente desprotonado.",
                "Precipitação imediata de cloreto de sódio sob forma de suspensão coloidal insolúvel.",
                "Neutralização exclusiva do ácido fraco, permanecendo o ácido forte completamente inerte.",
                "Decomposição explosiva das moléculas de solvente por efeito de ressonância nuclear.",
                "Conversão quantitativa de íons sódio em gás hidrogênio atômico livre."
            ],
            "A",
            "- **Etapa 1:** O ácido forte ($HCl$) está totalmente dissociado ($[H^+] = [HCl]$) e consome preferencialmente os íons $OH^-$ adicionados, suprimindo ainda mais a ionização do ácido acético.\\n- **Etapa 2:** Apenas quando praticamente todo o $HCl$ foi neutralizado (primeiro ponto de equivalência com salto de pH), a base passa a neutralizar as moléculas intactas de $CH_3COOH$, gerando a região de tamponamento e o segundo salto de pH."
        ),
        # q54
        (
            "A capacidade tamponante diferencial (índice de Van Slyke, $\\beta$) expressa matematicamente a quantidade de base forte (em mols) necessária para variar em uma unidade o pH de um litro de solução-tampão:\n$$\\beta = 2,303 \\cdot C_{total} \\cdot \\frac{K_a [H^+]}{([H^+] + K_a)^2}$$\nO valor matemático máximo de $\\beta$ ocorre rigorosamente quando:",
            [
                "$[H^+] = K_a$ ($\text{pH} = \\text{p}K_a$), situação em que o termo fracionário assume seu valor limite máximo de $0,25$, resultando em $\\beta_{máx} \\approx 0,576 \\cdot C_{total}$.",
                "$[H^+] = 0$ ($\text{pH} = 14,0$), quando a solução se torna desprovida de prótons solvatados.",
                "$[H^+] \\gg K_a$, onde apenas o ácido fraco não dissociado resiste à diluição osmótica.",
                "$C_{total} = 0$, quando a solução pura de água exibe resistência infinita a ácidos.",
                "$K_a = 1,0 \\times 10^{-14}$, igualando a constante ácida ao produto da água."
            ],
            "A",
            "- **Etapa 1:** A função $f(x) = \\frac{x \\cdot K}{(x + K)^2}$ atinge seu ponto crítico de máximo quando derivada em relação a $x$ e igualada a zero, o que ocorre precisamente em $x = [H^+] = K_a$.\\n- **Etapa 2:** Substituindo $[H^+] = K_a$, obtém-se $\\frac{K_a^2}{(2K_a)^2} = \\frac{1}{4} = 0,25$. Assim, $\\beta_{máx} = 2,303 \\times C_{total} \\times 0,25 \\approx 0,576 \\cdot C_{total}$."
        ),
        # q55
        (
            "O hidrogenocarbonato de sódio ($NaHCO_3$) dissocia-se liberando o ânion anfiprótico bicarbonato ($HCO_3^-$), capaz de atuar simultaneamente como doador e aceptor de prótons em água pura. Dadas as constantes sucessivas do ácido carbônico $K_{a1} = 4,5 \\times 10^{-7}$ ($\text{p}K_{a1} = 6,35$) e $K_{a2} = 4,7 \\times 10^{-11}$ ($\text{p}K_{a2} = 10,33$) a $25\\,^\\circ\\text{C}$, o pH de uma solução aquosa $0,10\\,\\text{mol/L}$ de $NaHCO_3$ é estimado por:\n\n- **Etapa 1:** Deduza que, para um ânion intermediário anfiprótico com concentrações moderadas, a concentração hidrogeniônica aproxima-se de $[H^+] \\approx \\sqrt{K_{a1} \\cdot K_{a2}}$.\n- **Etapa 2:** Aplique o operador logarítmico negativo e calcule o pH pela média aritmética $\\text{pH} = \\frac{\\text{p}K_{a1} + \\text{p}K_{a2}}{2}$.",
            [
                "$8,34$.",
                "$7,00$.",
                "$6,35$.",
                "$10,33$.",
                "$9,15$."
            ],
            "A",
            "- **Etapa 1:** Combinando os equilíbrios de hidrólise básica e ionização ácida do ânion anfiprótico $HCO_3^-$, deduz-se que $[H^+] = \\sqrt{\\frac{K_{a1} K_{a2} M + K_{a1} K_w}{M + K_{a1}}}$. Como $M \\gg K_{a1}$ e $K_{a2} M \\gg K_w$, simplifica-se para $[H^+] \\approx \\sqrt{K_{a1} K_{a2}}$.\\n- **Etapa 2:** $\\text{pH} = \\frac{\\text{p}K_{a1} + \\text{p}K_{a2}}{2} = \\frac{6,35 + 10,33}{2} = \\frac{16,68}{2} = 8,34$."
        ),
        # q56
        (
            "Em muitas rotinas de síntese laboratorial, prepara-se um tampão ácido não por adição direta do sal, mas pela neutralização parcial de um ácido fraco com uma base forte. Se um operador mistura $100\\,\\text{mL}$ de ácido acético $0,30\\,\\text{mol/L}$ com $100\\,\\text{mL}$ de hidróxido de sódio $0,10\\,\\text{mol/L}$ ($\text{p}K_a = 4,74$), o pH da solução resultante (sabendo que $\\log(0,50) \\approx -0,30$) será de:\n\n- **Etapa 1:** Calcule os mols iniciais de $CH_3COOH$ e $NaOH$ e determine as quantidades molares remanescentes após a reação estequiométrica.\n- **Etapa 2:** Obtenha a razão molar $[A^-]/[HA]$ no equilíbrio e calcule o pH por Henderson-Hasselbalch.",
            [
                "$4,44$.",
                "$4,74$.",
                "$5,04$.",
                "$3,74$.",
                "$7,00$."
            ],
            "A",
            "- **Etapa 1:** $n(HA)_{inicial} = 0,100\\,\\text{L} \\times 0,30 = 0,030\\,\\text{mol}$; $n(OH^-)_{adicionado} = 0,100\\,\\text{L} \\times 0,10 = 0,010\\,\\text{mol}$. Após a reação: $n(A^-) = 0,010\\,\\text{mol}$ e $n(HA)_{restante} = 0,030 - 0,010 = 0,020\\,\\text{mol}$.\\n- **Etapa 2:** Razão $[A^-]/[HA] = 0,010 / 0,020 = 0,50$. $\\text{pH} = 4,74 + \\log(0,50) = 4,74 - 0,30 = 4,44$."
        ),
        # q57
        (
            "Analogamente, um tampão básico pode ser obtido pela adição controlada de um ácido forte sobre excesso de base fraca. Adicionam-se $100\\,\\text{mL}$ de ácido clorídrico ($HCl$) $0,10\\,\\text{mol/L}$ a $100\\,\\text{mL}$ de amônia aquosa ($NH_3$) $0,30\\,\\text{mol/L}$ ($\text{p}K_b = 4,74$). Sabendo que $\\log(0,50) \\approx -0,30$, o pH final estabilizado na mistura é de:\n\n- **Etapa 1:** Determine os mols de amônia remanescentes e de íons amônio formados na reação com o ácido forte.\n- **Etapa 2:** Calcule o pOH pela equação de Henderson-Hasselbalch básica e converta para a escala de pH.",
            [
                "$9,56$.",
                "$9,26$.",
                "$8,96$.",
                "$4,44$.",
                "$7,00$."
            ],
            "A",
            "- **Etapa 1:** $n(NH_3)_{inicial} = 0,100 \\times 0,30 = 0,030\\,\\text{mol}$; $n(H^+) = 0,100 \\times 0,10 = 0,010\\,\\text{mol}$. Finais: $n(NH_4^+) = 0,010\\,\\text{mol}$; $n(NH_3)_{restante} = 0,020\\,\\text{mol}$.\\n- **Etapa 2:** $\\text{pOH} = \\text{p}K_b + \\log(n(NH_4^+)/n(NH_3)) = 4,74 + \\log(0,010/0,020) = 4,74 + \\log(0,50) = 4,74 - 0,30 = 4,44$. Logo, $\\text{pH} = 14,0 - 4,44 = 9,56$."
        ),
        # q58
        (
            "Caso um operador selecione inadvertidamente o alaranjado de metila (zona de viragem entre $3,1$ e $4,4$, transição de vermelho para amarelo) para titular uma solução de ácido acético com hidróxido de sódio, ocorrerá um erro sistemático analítico gravíssimo denominado erro de titulação. A consequência prática desse equívoco técnico é que:",
            [
                "A titulação será interrompida prematuramente com volume de titulante muito inferior ao ponto estequiométrico, subestimando drasticamente o teor real de ácido da amostra.",
                "A titulação consumirá o triplo do volume teórico de base forte antes de qualquer mudança de cor visual.",
                "O indicador reagirá irreversivelmente com os íons sódio fundindo o frasco de Erlenmeyer.",
                "O ponto estequiométrico será determinado com exatidão perfeita superior à potenciometria.",
                "O ácido acético será convertido espontaneamente em ácido perclórico por catálise ácida."
            ],
            "A",
            "- **Etapa 1:** O ponto de equivalência da titulação de ácido acético com $NaOH$ ocorre em $\\text{pH} \\approx 8,7$ (região básica devido à hidrólise do acetato).\\n- **Etapa 2:** Como o alaranjado de metila muda de cor prematuramente na faixa ácida ($3,1$ a $4,4$), o analista interromperá a adição de base muito antes do ponto estequiométrico ser alcançado, gerando um erro sistemático por defeito (volume lido muito menor que o real)."
        ),
        # q59
        (
            "A estabilidade térmica de uma solução-tampão depende da entalpia padrão de ionização ($\\Delta H^\\circ$) do equilíbrio envolvido. Em um tampão amoniacal ($NH_3 / NH_4^+$), cujo pH é condicionado pela dissociação da água através de $K_w$ ($\\text{pH} = 14 - \\text{pOH}$ a $25\\,^\\circ\\text{C}$), se elevarmos a temperatura da solução para $50\\,^\\circ\\text{C}$, verifica-se que:",
            [
                "O pH do tampão amoniacal diminui sensivelmente, em larga medida porque o produto iônico da água ($K_w$) aumenta com a temperatura devido ao caráter fortemente endotérmico da autoionização da água.",
                "O pH do tampão amoniacal sobe bruscamente para $14,0$ devido à solidificação do cátion amônio.",
                "O tampão perde a água instantaneamente por ionização sem passar pelo estado de vapor.",
                "A constante de basicidade $K_b$ torna-se rigorosamente zero anulando todas as espécies.",
                "O pH permanece termodinamicamente inalterado em qualquer temperatura de zero a mil graus."
            ],
            "A",
            "- **Etapa 1:** A reação de autoionização da água ($H_2O \\rightleftharpoons H^+ + OH^-$) é endotérmica ($\\Delta H^\\circ > 0$), de modo que o aumento de temperatura desloca o equilíbrio para a direita, aumentando $K_w$ e diminuindo $\\text{p}K_w$.\\n- **Etapa 2:** Em tampões alcalinos, $\\text{pH} = \\text{p}K_w - \\text{pOH}$. Como $\\text{p}K_w$ sofre decréscimo apreciável com a elevação térmica enquanto o pOH varia pouco, o valor numérico do pH sofre uma redução nítida."
        ),
        # q60
        (
            "Em oceanografia química, o pH da água do mar (em torno de $8,1$) é amortecido pelo sistema tampão carbonato em equilíbrio termodinâmico aberto com o dióxido de carbono da atmosfera:\n$$CO_{2(g)} \\rightleftharpoons CO_{2(aq)} + H_2O_{(l)} \\rightleftharpoons H_2CO_{3(aq)} \\rightleftharpoons H^+_{(aq)} + HCO_{3(aq)}^- \\rightleftharpoons 2H^+_{(aq)} + CO_{3(aq)}^{2-}$$\nCom o aumento contínuo da pressão parcial de $CO_2$ atmosférico decorrente das emissões antrópicas (acidificação oceânica), o deslocamento encadeado desses equilíbrios químicos resulta em:\n\n- **Etapa 1:** Avalie a dissolução e ionização adicional de ácido carbônico aumentando a concentração de íons $H^+$ livres no meio marinho.\n- **Etapa 2:** Analise a reação dos prótons excedentes com os íons carbonato ($CO_3^{2-} + H^+ \\to HCO_3^-$), prevendo as consequências para os organismos calcificadores marinhos.",
            [
                "Redução do pH marinho e diminuição na concentração de íons carbonato livres ($CO_3^{2-}$), dificultando a calcificação de corais, moluscos e foraminíferos.",
                "Aumento substancial do pH das águas oceânicas com precipitação massiva de bicarbonato de sódio.",
                "Eliminação completa de todas as moléculas de água da superfície dos oceanos.",
                "Transformação catalítica de todo o gás carbônico atmosférico em diamantes minerais puros.",
                "Estabilização imutável do pH exatamente em $7,00$ por absorção quântica da radiação solar."
            ],
            "A",
            "- **Etapa 1:** Pela Lei de Henry, maior $P_{CO2}$ aumenta $[CO_2]_{dissolvido}$, que reage com a água formando $H_2CO_3$, o qual se dissocia liberando mais prótons $H^+$ e reduzindo o pH da água oceânica.\\n- **Etapa 2:** Os íons $H^+$ em excesso reagem com os íons carbonato disponíveis ($H^+ + CO_3^{2-} \\to HCO_3^-$), reduzindo o estado de saturação da aragonita/calcita e comprometendo a biomineralização de esqueletos calcários em recifes de corais e moluscos."
        ),
    ]

    body = frontmatter + "\n"
    for i, q in enumerate(questoes_basicas, 1):
        body += f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CNT101 | dificuldade: basico | objeto: Hidrolise Salina e Solucoes-Tampao -->\n"
        body += f"### Questão {i}\n\n{q[0]}\n\n"
        for opt_letter, opt_text in zip(["A", "B", "C", "D", "E"], q[1]):
            body += f"{opt_letter}) {opt_text}\n"
        body += f"\n**Gabarito:** {q[2]}\n\n**Comentário Detalhado:** {q[3]}\n\n---\n\n"

    body += "## Nível Intermediário\n\n"
    for i, q in enumerate(questoes_intermediarias, 21):
        body += f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CNT301 | dificuldade: intermediario | objeto: Hidrolise Salina e Solucoes-Tampao -->\n"
        body += f"### Questão {i}\n\n{q[0]}\n\n"
        for opt_letter, opt_text in zip(["A", "B", "C", "D", "E"], q[1]):
            body += f"{opt_letter}) {opt_text}\n"
        body += f"\n**Gabarito:** {q[2]}\n\n**Comentário Detalhado:** {q[3]}\n\n---\n\n"

    body += "## Nível Difícil\n\n"
    for i, q in enumerate(questoes_dificeis, 41):
        body += f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CNT302 | dificuldade: dificil | objeto: Hidrolise Salina e Solucoes-Tampao -->\n"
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
        
    dest_path = "content/medio/2-serie/quimica/cap-11-tampao-hidrolise-titulacao/ebooks/tampao-hidrolise-titulacao-exercicios.md"
    cmd = ["python", "validador_educamob.py", draft_file, dest_path]
    print(f"Executando validador: {' '.join(cmd)}")
    res = subprocess.run(cmd)
    if res.returncode == 0:
        print(f"Capítulo 11 homologado com sucesso em: {dest_path}")
        sys.exit(0)
    else:
        print(f"Falha na validação do Capítulo 11: código {res.returncode}")
        sys.exit(res.returncode)

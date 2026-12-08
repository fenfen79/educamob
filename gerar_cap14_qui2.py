# -*- coding: utf-8 -*-
"""
Gerador e Validador Automatizado - Capítulo 14: Eletroquímica II — Baterias Comerciais e Corrosão Metálica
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
unidade_temática: "Eletroquímica II — Baterias Comerciais e Corrosão Metálica"
objeto_de_conhecimento: "Baterias Comerciais, Pilhas Primárias e Secundárias, Mecanismos de Corrosão e Métodos de Proteção"
ebook_fonte: "qui2-c14-obj1-baterias-comerciais-pilhas-primarias-secundarias.md"
habilidades: ["EM13CNT101", "EM13CNT301", "EM13CNT302"]
total_exercicios: 60
distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"
status_revisao: "pendente"
---

# Banco de Exercícios: Eletroquímica II — Baterias Comerciais e Corrosão Metálica

## Nível Básico
"""

    questoes_basicas = [
        # q01
        (
            "No âmbito da tecnologia eletroquímica comercial, as baterias e células são divididas em duas grandes classes: primárias e secundárias. A distinção conceitual exata entre essas duas categorias fundamenta-se no fato de que:",
            [
                "As pilhas primárias são não recarregáveis, pois suas reações redox de descarga são irreversíveis ou degradam os eletrodos, enquanto as secundárias são recarregáveis mediante corrente elétrica externa reversa.",
                "As primárias funcionam apenas em temperaturas abaixo de zero grau e as secundárias em alta temperatura.",
                "As pilhas secundárias não utilizam condutores metálicos e as primárias contêm fios de ouro.",
                "As primárias geram corrente contínua e as secundárias geram corrente alternada de alta frequência.",
                "As baterias primárias armazenam elétrons livres e as secundárias armazenam prótons isolados."
            ],
            "A",
            "Pilhas primárias não admitem recarga eficiente e devem ser descartadas após a descarga. Pilhas secundárias (acumuladores) realizam ciclos reversíveis de oxirredução por centenas a milhares de vezes quando submetidas a uma fonte externa de corrente contínua."
        ),
        # q02
        (
            "Em uma pilha seca comum de Leclanché (pilha de zinco-carbono), o material que atua como ânodo da célula e o elemento condutor inerte que funciona como cátodo são, respectivamente:",
            [
                "A própria carcaça externa metálica de zinco (ânodo) e um bastão central inerte de grafite (cátodo).",
                "O bastão central de grafite (ânodo) e a carcaça de zinco (cátodo).",
                "Uma lâmina de cobre puro (ânodo) e uma esponja de chumbo anidro (cátodo).",
                "Um fio de platina platinada (ânodo) e um cilindro de mercúrio líquido (cátodo).",
                "Uma pasta de óxido de silício (ânodo) e um anel de alumínio anodizado (cátodo)."
            ],
            "A",
            "Na pilha de Leclanché, a oxidação ocorre no copo de zinco metálico que envolve a pilha ($Zn \\to Zn^{2+} + 2e^-$). O bastão de grafite central não reage, servindo unicamente de condutor eletrônico inerte para a redução do dióxido de manganês ($MnO_2$)."
        ),
        # q03
        (
            "Na mesma pilha seca de Leclanché, o dióxido de manganês ($MnO_2$) finamente pulverizado misturado à pasta eletrolítica desempenha a função essencial de:",
            [
                "Atuar como agente despolarizante, sofrendo redução e impedindo o acúmulo isolante de gás hidrogênio sobre o bastão de grafite.",
                "Servir como lubrificante mecânico para facilitar o fechamento da tampa metálica.",
                "Elevar o ponto de fusão do zinco para permitir o uso da pilha em fornos de alta temperatura.",
                "Absorver a umidade ambiental para ressecar completamente a pasta interna de eletrólitos.",
                "Emitir luz visível indicando ao consumidor que a pilha está carregada."
            ],
            "A",
            "Sem o $MnO_2$, a redução de íons amônio produziria gás $H_2$, que formaria uma película gasosa isolante sobre a grafite (polarização da pilha), interrompendo a corrente. O $MnO_2$ oxida o hidrogênio nascente a água, atuando como despolarizante."
        ),
        # q04
        (
            "Em comparação com a pilha seca de Leclanché tradicional, a pilha alcalina moderna oferece maior durabilidade e estabilidade de voltagem durante a descarga porque:",
            [
                "Utiliza hidróxido de potássio ($KOH$) básico como eletrólito em vez de cloreto de amônio ácido, e zinco em pó poroso de altíssima área de contato superficial.",
                "É construída inteiramente com ouro metálico maciço e fios condutores de diamante.",
                "Opera sem qualquer eletrólito líquido ou pastoso em seu interior sob vácuo total.",
                "Converte os elétrons em pósitrons de maior carga elétrica durante a descarga.",
                "Emprega ácido sulfúrico fumegante que dissolve instantaneamente qualquer impureza metálica."
            ],
            "A",
            "A substituição do eletrólito fracamente ácido ($NH_4Cl$) por uma base forte concentrada ($KOH$) evita a corrosão ácida espontânea do zinco em repouso e mantém a carcaça íntegra, além de fornecer maior densidade de corrente graças ao zinco finamente particionado."
        ),
        # q05
        (
            "As baterias automotivas convencionais de chumbo-ácido utilizadas na partida de veículos a combustão operam através de reações eletroquímicas que envolvem:",
            [
                "Placas de chumbo esponjoso como ânodo, placas de dióxido de chumbo ($PbO_2$) como cátodo e uma solução aquosa concentrada de ácido sulfúrico ($H_2SO_4$) como eletrólito.",
                "Lâminas de ferro doce mergulhadas em solução de cloreto de sódio neutra.",
                "Barras de alumínio e cobre mergulhadas em vinagre comercial anidro.",
                "Lítio metálico fundido mantido em contato com gás flúor superpressurizado.",
                "Um bloco de carvão mineral ativado mergulhado em querosene de aviação."
            ],
            "A",
            "A bateria chumbo-ácido emprega a oxidação do chumbo metálico ($Pb + HSO_4^- \\to PbSO_4 + H^+ + 2e^-$) no ânodo e a redução do dióxido de chumbo ($PbO_2 + HSO_4^- + 3H^+ + 2e^- \\to PbSO_4 + 2H_2O$) no cátodo, em meio aquoso de $H_2SO_4$."
        ),
        # q06
        (
            "Durante a descarga de uma bateria de chumbo-ácido de automóvel, o composto sólido branco que se deposita em AMBOS os eletrodos (tanto no ânodo quanto no cátodo) é o:",
            [
                "Sulfato de chumbo II ($PbSO_4$).",
                "Óxido de chumbo IV ($PbO_2$).",
                "Cloreto de chumbo II ($PbCl_2$).",
                "Carbonato de chumbo básico.",
                "Nitrato de chumbo monoidratado."
            ],
            "A",
            "A reação global de descarga é: $Pb_{(s)} + PbO_{2(s)} + 2H_2SO_{4(aq)} \\to 2PbSO_{4(s)} + 2H_2O_{(l)}$. Tanto a placa anódica quanto a catódica convertem seus reagentes em sulfato de chumbo ($PbSO_4$), fenômeno conhecido como sulfatação."
        ),
        # q07
        (
            "As modernas baterias de íon-lítio que alimentam smartphones, notebooks e automóveis elétricos destacam-se amplamente no mercado em relação às baterias de chumbo-ácido e níquel-cádmio principalmente porque:",
            [
                "Apresentam altíssima densidade energética gravimétrica ($\text{Wh/kg}$), elevada voltagem por célula ($\approx 3,7\\,\\text{V}$), ausência de efeito memória e reduzida auto-descarga.",
                "Utilizam eletrólitos à base de água pura congelada que elimina qualquer risco de aquecimento.",
                "São as únicas baterias capazes de funcionar sem necessidade de condutores de carga.",
                "Produzem gás hélio como subproduto enriquecendo a atmosfera ambiente.",
                "Possuem vida útil infinita imune a qualquer degradação termodinâmica ou mecânica."
            ],
            "A",
            "O lítio é o elemento metálico mais leve e com o potencial de redução mais negativo ($-3,04\\,\\text{V}$), conferindo às baterias de íon-lítio incomparável leveza, altíssima voltagem nominal e ausência de efeito memória de carga."
        ),
        # q08
        (
            "Em uma célula a combustível (como a célula de hidrogênio e oxigênio), a principal vantagem operacional em relação às pilhas galvânicas convencionais fechadas consiste no fato de que:",
            [
                "Os reagentes energéticos são alimentados continuamente de fontes externas, permitindo geração ininterrupta de eletricidade sem exigir horas de recarga elétrica estática.",
                "A sua carcaça externa é consumida como combustível durante o funcionamento.",
                "A voltagem gerada é mantida fixa em exatamente dez mil volts em corrente alternada.",
                "O dispositivo opera sem qualquer troca de elétrons entre os compartimentos.",
                "Todo o calor gerado é convertido em ondas sonoras audíveis de baixa frequência."
            ],
            "A",
            "Células a combustível são sistemas abertos termodinamicamente: enquanto houver fluxo contínuo de combustível ($H_2$, gás natural ou etanol) e oxidante ($O_2$ do ar), o dispositivo gera eletricidade ininterruptamente sem esgotar os eletrodos."
        ),
        # q09
        (
            "O processo de corrosão do ferro atmosférico, que culmina na formação da vulgarmente conhecida 'ferrugem', requer como condição estritamente mandatória e indispensável a presença simultânea de:",
            [
                "Água líquida (ou umidade condensada) e gás oxigênio ($O_2$).",
                "Ácido sulfúrico concentrado e ausência total de água.",
                "Gás hidrogênio puro sob iluminação ultravioleta intensa.",
                "Óleo mineral automotivo e atmosfera desprovida de oxigênio.",
                "Vácuo absoluto e radiação infravermelha direta."
            ],
            "A",
            "A formação da ferrugem é um processo eletroquímico acoplado. Em ar seco isento de umidade o ferro não oxida; da mesma forma, em água pura desaerada (sem oxigênio dissolvido) a corrosão não se sustenta."
        ),
        # q10
        (
            "Na corrosão eletroquímica do ferro em meio neutro ou fracamente básico aerado, a semirreação que ocorre na chamada região catódica (onde os elétrons liberados pelo ferro são absorvidos) é representada por:",
            [
                "$O_{2(g)} + 2H_2O_{(l)} + 4e^- \\to 4OH^-_{(aq)}$.",
                "$Fe^{2+}_{(aq)} + 2e^- \\to Fe_{(s)}$.",
                "$2H^+_{(aq)} + 2e^- \\to H_{2(g)}$.",
                "$4OH^-_{(aq)} \\to O_{2(g)} + 2H_2O_{(l)} + 4e^-$.",
                "$Zn^{2+}_{(aq)} + 2e^- \\to Zn_{(s)}$."
            ],
            "A",
            "Nas microcélulas galvânicas de ferrugem em meio aquoso aerado, os elétrons cedidos pelo ferro metálico viajam pela massa de aço e são capturados pelo oxigênio dissolvido nas bordas da gota de água, reduzindo-o a íons hidróxido ($OH^-$)."
        ),
        # q11
        (
            "A composição química fundamental da ferrugem formada sobre superfícies de aço expostas às intempéries corresponde principalmente a uma mistura hidratada de:",
            [
                "Óxido de ferro III hidratado ($Fe_2O_3 \\cdot xH_2O$) e hidróxido de ferro III ($Fe(OH)_3$).",
                "Sulfato de ferro II heptaidratado puro e cristalino.",
                "Ferro metálico coloidal amorfo finamente disperso.",
                "Carboneto de ferro bivalente insolúvel.",
                "Hidreto de ferro gasoso instável."
            ],
            "A",
            "Os íons $Fe^{2+}$ gerados no ânodo precipitam com os íons $OH^-$ do cátodo formando $Fe(OH)_2$, o qual é oxidado pelo oxigênio a $Fe(OH)_3$ e desidratado lentamente a óxido de ferro III hidratado ($Fe_2O_3 \\cdot xH_2O$)."
        ),
        # q12
        (
            "Em cidades litorâneas, a velocidade de corrosão de estruturas metálicas de ferro e aço é notoriamente muito superior à observada em cidades do interior seco. Essa aceleração destrutiva deve-se a:",
            [
                "A presença de aerossóis marinhos (maresia) ricos em cloreto de sódio ($NaCl$), que aumentam consideravelmente a condutibilidade elétrica do filme de água superficial e desestabilizam camadas protetoras.",
                "A ação direta das ondas do mar que batem fisicamente em todos os edifícios urbanos.",
                "A temperatura da areia que aquece o metal até o ponto de fusão do ferro.",
                "A ausência completa de gás oxigênio na atmosfera da orla marítima.",
                "A emissão de radiações gama gerada pela decomposição biológica de algas marinhas."
            ],
            "A",
            "A névoa salina deposita íons $Na^+$ e $Cl^-$ sobre o filme de umidade condensada, transformando-o em um eletrólito de alta condutibilidade iônica, reduzindo a resistência ôhmica das microcélulas galvânicas e acelerando drasticamente o transporte de cargas."
        ),
        # q13
        (
            "O fenômeno de 'aeração diferencial' explica por que pregos ou chapas de aço sofrem corrosão mais intensa em regiões sob gotas d'água, fendas ou junções de parafusos. Segundo esse princípio eletroquímico:",
            [
                "A região que recebe menor teor de oxigênio dissolvido torna-se anódica (sofrendo oxidação acelerada), enquanto a região mais aerada funciona como cátodo.",
                "A região com maior oxigenação atua como ânodo e corrói primeiro.",
                "O oxigênio impede que o metal conduza eletricidade isolando a superfície.",
                "A umidade evapora mais rápido nas frestas aumentando o atrito mecânico.",
                "A pressão atmosférica interna na fenda converte o ferro em gás cloro."
            ],
            "A",
            "O oxigênio atua como aceptor catódico de elétrons. Onde há farto $O_2$ (bordas da gota ou superfícies expostas), estabelece-se o cátodo. Onde há escassez de $O_2$ (fendas, frestas ou centro da gota), o potencial de redução cai, transformando o ponto em ânodo corrosivo concentrado."
        ),
        # q14
        (
            "A técnica denominada 'galvanização' (ou zincagem) consiste em recobrir uma peça de ferro ou aço com uma fina camada aderente de zinco metálico. O grande diferencial técnico da galvanização perante outros revestimentos é que:",
            [
                "Mesmo que a camada superficial de zinco seja riscada ou sofra arranhões profundos, o zinco continuará protegendo o ferro porque oxida preferencialmente atuando como ânodo de sacrifício.",
                "O zinco converte o ferro subjacente em ouro metálico por fusão catalítica.",
                "O revestimento é transparente e não impede a passagem de raios cósmicos solares.",
                "O zinco torna o aço imune à ação do fogo resistindo a milhares de graus sem deformar.",
                "A peça galvanizada perde metade do seu peso facilitando o transporte aéreo."
            ],
            "A",
            "Como o potencial padrão de redução do zinco ($E^\\circ = -0,76\\,\\text{V}$) é mais negativo que o do ferro ($E^\\circ = -0,44\\,\\text{V}$), o zinco exposto doa elétrons ao ferro exposto, sacrificando-se e protegendo o aço catodicamente mesmo após riscos mecânicos."
        ),
        # q15
        (
            "Em contrapartida, as latas de conserva de alimentos em folhas-de-flandres utilizam aço revestido internamente por uma fina película de estanho ($Sn$, $E^\\circ = -0,14\\,\\text{V}$). Caso essa lata sofra um amassamento severo com arranhão que exponha o ferro ($E^\\circ = -0,44\\,\\text{V}$), o resultado será:",
            [
                "Uma corrosão acelerada e catastrófica do ferro no ponto do risco, pois o ferro possui potencial de redução menor que o estanho e atuará como ânodo de alta densidade de corrente perante o grande cátodo de estanho.",
                "A cicatrização instantânea do metal com regeneração química da folha de estanho.",
                "A proteção contínua do ferro sem qualquer alteração na taxa de corrosão.",
                "A absorção do ferro pelo estanho formando uma liga amorfa indestrutível.",
                "A solidificação dos alimentos contidos no interior da embalagem metálica."
            ],
            "A",
            "O estanho é mais nobre que o ferro ($-0,14\\,\\text{V} > -0,44\\,\\text{V}$). Enquanto o filme estiver contínuo, a proteção é física por barreira. Havendo risco, o ferro vira ânodo e o estanho atua como amplo cátodo, concentrando a corrosão na pequena área de ferro exposto e perfurando a lata."
        ),
        # q16
        (
            "O método de proteção catódica por 'ânodo de sacrifício' amplamente empregado em cascos de navios, plataformas petrolíferas e tubulações enterradas fundamenta-se em:",
            [
                "Conectar eletricamente a estrutura de ferro a blocos de metais com potencial de redução mais negativo (como magnésio ou zinco), forçando-os a oxidar no lugar da estrutura.",
                "Pintar a tubulação com tintas solúveis em água para lavar os poluentes atmosféricos.",
                "Conectar o casco a fios de platina para atrair elétrons do ar atmosférico.",
                "Revestir o aço com salmoura saturada para neutralizar a acidez natural do mar.",
                "Substituir os parafusos metálicos por pinos plásticos flexíveis isolantes."
            ],
            "A",
            "Metais mais eletropositivos (como $Mg$ ou $Zn$) doam elétrons espontaneamente para a estrutura de aço, mantendo o ferro continuamente polarizado como cátodo e impedindo sua dissolução oxidativa. Periodicamente, apenas os blocos de sacrifício corroídos são substituídos."
        ),
        # q17
        (
            "Em instalações industriais de grande porte, utiliza-se a 'proteção catódica por corrente impressa' em vez de blocos de sacrifício galvânicos. Esse sistema técnico opera por meio de:",
            [
                "Uma fonte externa de corrente contínua cujo polo negativo é conectado à tubulação de aço (tornando-a cátodo protegido) e o polo positivo conectado a ânodos inertes enterrados.",
                "Um gerador de corrente alternada que aquece a tubulação até o ponto de incandescência.",
                "A passagem contínua de ondas eletromagnéticas de rádio pelo interior dos dutos de petróleo.",
                "O bombeamento de ácido nítrico concentrado para queimar qualquer bactéria corrosiva.",
                "A desconexão de todo o aterramento elétrico para criar isolamento eletrostático."
            ],
            "A",
            "Na corrente impressa, um retificador converte corrente alternada em contínua, forçando elétrons para a estrutura a proteger (polo negativo = cátodo), enquanto ânodos inertes auxiliares (como grafite ou titânio platinado) suportam o processo anódico no solo ou na água."
        ),
        # q18
        (
            "Metais como o alumínio ($Al$, $E^\\circ = -1,66\\,\\text{V}$) e o cromo ($Cr$, $E^\\circ = -0,74\\,\\text{V}$) apresentam potenciais de redução muito mais negativos do que o do ferro e, teoricamente, deveriam corroer de forma extremamente rápida ao ar livre. No entanto, esquadrias de alumínio duram décadas sem se deteriorar. Esse fenômeno notável é explicado cientificamente por:",
            [
                "Passivação metálica, caracterizada pela formação espontânea de uma película nanométrica superficial de óxido ($Al_2O_3$) extremamente aderente, impermeável e contínua, que isola o metal do ambiente.",
                "Inversão quântica dos potenciais de redução gerada pela luz solar diurna.",
                "Presença de gases nobres dissolvidos na rede cristalina das ligas de alumínio.",
                "Incapacidade do alumínio de reagir com oxigênio em qualquer temperatura.",
                "Transformação da camada externa do metal em uma suspensão líquida inerte."
            ],
            "A",
            "Ao entrar em contato com o ar, o alumínio oxida-se instantaneamente na superfície, gerando uma camada ultrafina de alumina ($Al_2O_3$). Como o volume molar do óxido é compatível com o do metal base, a película é densa e isenta de poros, cessando a corrosão do interior da peça."
        ),
        # q19
        (
            "Em contrapartida à película protetora de alumina no alumínio, por que a ferrugem ($Fe_2O_3 \\cdot xH_2O$) NÃO consegue passivar nem proteger o ferro metálico contra a continuidade da corrosão?",
            [
                "Porque a ferrugem é uma camada porosa, friável, quebradiça e permeável, com volume molar maior que o do metal base, que descasca e permite a penetração ininterrupta de água e oxigênio até o substrato.",
                "Porque o ferro é imiscível com qualquer composto contendo átomos de oxigênio.",
                "Porque a ferrugem evapora instantaneamente assim que se forma sobre a chapa de aço.",
                "Porque os óxidos de ferro atraem elétrons livres da atmosfera acelerando a combustão.",
                "Porque as bactérias do solo se alimentam exclusivamente da ferrugem sólida recém-formada."
            ],
            "A",
            "A ferrugem expande-se ao se formar, trincando e esfarelando sobre a superfície. Essa natureza porosa e desaderente mantém canais abertos que conduzem água, oxigênio e eletrólitos continuamente para o metal fresco subjacente, destruindo a peça integralmente com o tempo."
        ),
        # q20
        (
            "O aço inoxidável, amplamente empregado em cubas de cozinha, talheres e equipamentos cirúrgicos, deve sua excelente resistência à corrosão atmosférica à presença na sua liga de uma porcentagem mínima de:",
            [
                "Cerca de $10,5\\%$ a $12\\%$ de cromo ($Cr$), que forma uma película passivadora invisível de óxido de cromo ($Cr_2O_3$) na superfície do metal.",
                "Mais de $50\\%$ de mercúrio líquido que repele qualquer contato com a água.",
                "Pelo menos $30\\%$ de ouro puro dissolvido homogeneamente na fase austenítica.",
                "Pequenas esferas de chumbo que absorvem os elétrons do oxigênio atmosférico.",
                "Camadas alternadas de silício e diamante coladas com adesivo epóxi."
            ],
            "A",
            "O cromo adicionado ao aço reage preferencialmente com o oxigênio atmosférico gerando uma película passiva de óxido de cromo(III), autorregenerável na presença de ar, que protege a liga contra ataques oxidantes comuns."
        ),
    ]

    questoes_intermediarias = [
        # q21
        (
            "Em uma bateria automotiva chumbo-ácido de $12\\,\\text{V}$, a célula é composta pela associação em série de 6 elementos galvânicos individuais. A reação global que ocorre durante o processo de descarga de cada elemento individual é:\n$$Pb_{(s)} + PbO_{2(s)} + 2H_2SO_{4(aq)} \\to 2PbSO_{4(s)} + 2H_2O_{(l)}$$\nO número de mols de elétrons ($n$) transferidos na reação estequiométrica balanceada por elemento individual e a força eletromotriz teórica aproximada de cada elemento são:",
            [
                "$n = 2\\,\\text{mols}$ de elétrons e $E^\\circ_{\\text{elemento}} \\approx +2,04\\,\\text{V}$.",
                "$n = 4\\,\\text{mols}$ de elétrons e $E^\\circ_{\\text{elemento}} \\approx +12,0\\,\\text{V}$.",
                "$n = 1\\,\\text{mol}$ de elétrons e $E^\\circ_{\\text{elemento}} \\approx +0,50\\,\\text{V}$.",
                "$n = 6\\,\\text{mols}$ de elétrons e $E^\\circ_{\\text{elemento}} \\approx +1,10\\,\\text{V}$.",
                "$n = 2\\,\\text{mols}$ de elétrons e $E^\\circ_{\\text{elemento}} \\approx +6,0\\,\\text{V}$."
            ],
            "A",
            "O chumbo metálico varia de $Nox = 0$ para $+2$ no ânodo (perda de $2e^-$) e o chumbo do $PbO_2$ varia de $+4$ para $+2$ no cátodo (ganho de $2e^-$). Logo, $n = 2\\,\\text{mols}$ de elétrons. Cada célula individual gera nominalmente cerca de $2,04\\,\\text{V}$, e 6 células em série fornecem os $12,24\\,\\text{V}$ da bateria."
        ),
        # q22
        (
            "Durante a recarga elétrica de uma bateria de chumbo-ácido em uma oficina automotiva, conecta-se a bateria a um carregador de corrente contínua externo com voltagem ligeiramente superior à da bateria. O processo químico forçado que ocorre no polo positivo durante a recarga é a:",
            [
                "Oxidação do sulfato de chumbo II ($PbSO_4$) a dióxido de chumbo ($PbO_2$), regenerando o material ativo original do cátodo.",
                "Redução do dióxido de chumbo transformando-se em chumbo metálico coloidal.",
                "Decomposição total do eletrólito em gás cloro e hidróxido de sódio.",
                "Precipitação irreversível de óxido de zinco nas paredes plásticas da bateria.",
                "Evaporação completa da água pura para elevar a concentração de sulfeto."
            ],
            "A",
            "Na recarga, o dispositivo opera como célula eletrolítica: o processo inverso é forçado pela fonte externa. No polo positivo ocorre a oxidação anódica forçada: $PbSO_{4(s)} + 2H_2O_{(l)} \\to PbO_{2(s)} + HSO_{4(aq)}^- + 3H^+_{(aq)} + 2e^-$, regenerando o $PbO_2$."
        ),
        # q23
        (
            "Em testes de manutenção de baterias chumbo-ácido de veículos, utiliza-se frequentemente um densímetro de bulbo de vidro para medir a densidade do líquido eletrolítico. Uma bateria com carga plena exibe densidade em torno de $1,28\\,\\text{g/cm}^3$, enquanto uma bateria descarregada exibe densidade próxima de $1,10\\,\\text{g/cm}^3$. Essa variação significativa da densidade ocorre porque:",
            [
                "A descarga consome ácido sulfúrico concentrado e produz água pura líquida, reduzindo a densidade do eletrólito.",
                "O chumbo dissolve-se transformando-se em gás que infla o volume da solução.",
                "A corrente elétrica remove os prótons da água tornando-a mais leve.",
                "Ocorre o vazamento forçado de mercúrio metálico pelo duto de ventilação.",
                "A bateria absorve nitrogênio atmosférico durante o funcionamento de partida."
            ],
            "A",
            "Pela equação global $Pb + PbO_2 + 2H_2SO_4 \\to 2PbSO_4 + 2H_2O$, o ácido sulfúrico (líquido denso, densidade do $H_2SO_4$ puro $\\approx 1,84\\,\\text{g/cm}^3$) é consumido e substituído por água líquida (densidade $1,00\\,\\text{g/cm}^3$), provocando a queda progressiva da densidade."
        ),
        # q24
        (
            "Em uma pilha seca comum de Leclanché ($1,5\\,\\text{V}$), se um usuário esquecer a pilha descarregada dentro de um aparelho eletrônico por muitos meses, é frequente observar o vazamento de uma pasta corrosiva branca e pegajosa que danifica os contatos metálicos. Esse vazamento químico deve-se a:",
            [
                "Corrosão e perfuração contínua da carcaça anódica de zinco pelo eletrólito ácido de cloreto de amônio remanescente, expondo a pasta eletrolítica úmida.",
                "Ebulição da grafite central gerada pela ação de campos magnéticos terrestres.",
                "Reação nuclear do manganês que funde a vedação plástica superior da pilha.",
                "Condensação de vapor de água externo que dissolve a tampa metálica de latão.",
                "Pressão estática do oxigênio atmosférico que esmaga mecanicamente o invólucro."
            ],
            "A",
            "O copo de zinco atua simultaneamente como ânodo da reação e como carcaça física da pilha. O meio interno fracamente ácido ($NH_4Cl$) continua atacando lentamente o zinco metálico mesmo sem consumo externo de corrente, gerando microfissuras e vazamento da pasta de $ZnCl_2$ e $NH_4Cl$."
        ),
        # q25
        (
            "As pilhas de botão de óxido de prata ($Zn / Ag_2O$) fornecem voltagem extremamente estável de $1,60\\,\\text{V}$ e são utilizadas em relógios de pulso de precisão e aparelhos auditivos. A reação global do dispositivo é dada por:\n$$Zn_{(s)} + Ag_2O_{(s)} + H_2O_{(l)} \\to Zn(OH)_{2(s)} + 2Ag_{(s)}$$\nA razão pela qual essa pilha mantém sua diferença de potencial praticamente inalterada do início ao fim de sua vida útil é que:",
            [
                "Todos os reagentes e produtos redox são substâncias puras sólidas de atividade química unitária e invariável, mantendo o quociente de reação $Q = 1$ constante segundo Nernst.",
                "O óxido de prata dissocia-se em gás prata que pressuriza o interior do relógio.",
                "O zinco é um metal nobre que não sofre variação de potencial elétrico.",
                "A pilha opera por transmissão quântica sem depender de equilíbrios químicos.",
                "A água formada é decomposta instantaneamente por radiação cósmica constante."
            ],
            "A",
            "Na expressão de Nernst ($E = E^\\circ - \\frac{RT}{nF} \\ln Q$), o quociente reacional $Q$ conteria apenas atividades de sólidos puros condensados ($Zn$, $Ag_2O$, $Zn(OH)_2$ e $Ag$), sendo todos unitários ($Q = 1$). Como $\\log(1) = 0$, a f.e.m. não varia com o avanço da reação até o esgotamento total."
        ),
        # q26
        (
            "Uma célula a combustível operando com hidrogênio e oxigênio puros a $25\\,^\\circ\\text{C}$ sob pressão de $1,0\\,\\text{atm}$ possui semirreações padrão:\n$$\\text{Ânodo: } 2H_{2(g)} \\to 4H^+_{(aq)} + 4e^- \\quad (E^\\circ = 0,00\\,\\text{V})$$\n$$\\text{Cátodo: } O_{2(g)} + 4H^+_{(aq)} + 4e^- \\to 2H_2O_{(l)} \\quad (E^\\circ = +1,23\\,\\text{V})$$\nA voltagem padrão teórica de saída desenvolvida por essa célula unitária individual é de:",
            [
                "$+1,23\\,\\text{V}$.",
                "$+2,46\\,\\text{V}$.",
                "$+0,615\\,\\text{V}$.",
                "$+0,41\\,\\text{V}$.",
                "$0,00\\,\\text{V}$."
            ],
            "A",
            "$\\Delta E^\\circ = E^\\circ_{\\text{cátodo}} - E^\\circ_{\\text{ânodo}} = +1,23 - 0,00 = +1,23\\,\\text{V}$."
        ),
        # q27
        (
            "Em um experimento de corrosão, quatro pregos idênticos de ferro polido foram acondicionados em quatro tubos de ensaio distintos a $25\\,^\\circ\\text{C}$:\n- Tubo 1: ar atmosférico completamente seco (com sílica-gel dissecante);\n- Tubo 2: água fervida e desaerada selada com espessa camada de óleo mineral;\n- Tubo 3: água de torneira comum exposta ao ar;\n- Tubo 4: solução aquosa de cloreto de sódio ($NaCl$) a $3,5\\%$ exposta ao ar.\nApós duas semanas, observou-se formação de ferrugem visível:",
            [
                "Apenas nos Tubos 3 e 4, sendo a formação de ferrugem consideravelmente mais rápida e volumosa no Tubo 4.",
                "Em todos os quatro tubos com a mesma intensidade e taxa de corrosão.",
                "Apenas no Tubo 1, pois o ar seco acelera a quebra de ligações do ferro.",
                "Apenas no Tubo 2, porque a ausência de oxigênio induz a ferrugem bacteriana.",
                "Em nenhum dos tubos, pois pregos de ferro polido não sofrem oxidação em água."
            ],
            "A",
            "No Tubo 1 falta água líquida e no Tubo 2 falta oxigênio dissolvido; em ambos não ocorre corrosão. Nos Tubos 3 e 4 há água e oxigênio simultâneos, ocorrendo corrosão. No Tubo 4 a presença dos íons de salmoura aumenta a condutividade elétrica do meio, acelerando intensamente a formação de ferrugem."
        ),
        # q28
        (
            "Considere uma placa de aço (ferro, $E^\\circ(Fe^{2+}/Fe) = -0,44\\,\\text{V}$) fixada em contato elétrico direto com uma barra de magnésio ($Mg, E^\\circ(Mg^{2+}/Mg) = -2,37\\,\\text{V}$) e mergulhada em água do mar aerada. A diferença de potencial galvânica gerada entre os dois metais em contato é de:",
            [
                "$\\Delta E^\\circ = +1,93\\,\\text{V}$, atuando o magnésio como ânodo e o ferro como cátodo protegido.",
                "$\\Delta E^\\circ = +2,81\\,\\text{V}$, sofrendo o ferro oxidação imediata.",
                "$\\Delta E^\\circ = -1,93\\,\\text{V}$, não havendo fluxo de elétrons.",
                "$\\Delta E^\\circ = +0,88\\,\\text{V}$, ocorrendo corrosão simultânea de ambos os metais.",
                "$\\Delta E^\\circ = 0,00\\,\\text{V}$, neutralizando todas as cargas elétricas da liga."
            ],
            "A",
            "$\\Delta E^\\circ = E^\\circ(\\text{maior}) - E^\\circ(\\text{menor}) = -0,44 - (-2,37) = -0,44 + 2,37 = +1,93\\,\\text{V}$. O magnésio, tendo potencial muito mais negativo, atua como ânodo de sacrifício doando elétrons para o ferro."
        ),
        # q29
        (
            "Caso a mesma placa de ferro ($E^\\circ = -0,44\\,\\text{V}$) seja acoplada a uma barra de níquel ($Ni, E^\\circ = -0,25\\,\\text{V}$) em ambiente marinho corrosivo, o resultado desse acoplamento bimetálico sobre o ferro será:",
            [
                "A aceleração severa da corrosão do ferro, pois o níquel atua como cátodo ($E^\\circ_{\\text{Ni}} > E^\\circ_{\\text{Fe}}$) e o ferro atua como ânodo de sacrifício involuntário perante o níquel.",
                "A proteção integral do ferro contra qualquer ataque oxidativo.",
                "A formação de uma camada cerâmica de óxido de níquel sobre o ferro.",
                "A redução espontânea dos íons ferro II presentes na água do mar.",
                "A desintegração instantânea da barra de níquel em temperatura ambiente."
            ],
            "A",
            "Como $E^\\circ(Ni) = -0,25\\,\\text{V}$ é maior que $E^\\circ(Fe) = -0,44\\,\\text{V}$, o níquel atua como cátodo receptor de elétrons e o ferro atua como ânodo oxidante, intensificando a destruição do ferro."
        ),
        # q30
        (
            "Em relação às baterias de níquel-cádmio (NiCd), um problema tecnológico crônico que motivou sua gradual substituição no mercado pelas baterias de hidreto metálico (NiMH) e íon-lítio é o chamado 'efeito memória'. Esse fenômeno consiste em:",
            [
                "A perda aparente de capacidade útil de armazenamento de carga que ocorre quando a bateria é recarregada repetidas vezes sem ter sido completamente descarregada previamente.",
                "O armazenamento espontâneo de dados de computadores na rede cristalina do cádmio.",
                "A queima definitiva do chip eletrônico do dispositivo móvel conectado.",
                "A expansão volumétrica contínua que arrebenta a blindagem externa de aço.",
                "O congelamento do eletrólito pastoso em temperatura ambiente."
            ],
            "A",
            "O efeito memória no NiCd decorre do crescimento de cristais microscópicos de cádmio em ciclos de recargas parciais consecutivas, reduzindo a área superficial de contato ativo e diminuindo a tensão disponível antes do fim da descarga completa."
        ),
        # q31
        (
            "Além do efeito memória, as antigas baterias de níquel-cádmio e pilhas de mercúrio enfrentam rígidas restrições legais e de descarte ambiental pelo CONAMA em todo o território brasileiro porque:",
            [
                "O cádmio e o mercúrio são metais pesados cumulativos de altíssima toxicidade biológica, capazes de contaminar solos e lençóis freáticos e causar danos renais e neurológicos severos.",
                "Liberam grandes quantidades de gás cloro na atmosfera destruindo a camada de ozônio.",
                "Atraem raios cósmicos de alta frequência para o interior das residências.",
                "Causam combustão espontânea de qualquer resíduo plástico presente no lixo comum.",
                "Destroem quimicamente todos os compostos nitrogenados utilizados na adubação."
            ],
            "A",
            "Metais pesados como $Cd$ e $Hg$ não são biodegradáveis. Quando pilhas contendo esses elementos são descartadas no lixo comum e chegam a aterros sanitários ou lixões, os metais lixiviam para o lençol freático, bioacumulando-se na cadeia alimentar e provocando doenças graves (como a doença de Itai-itai e o mal de Minamata)."
        ),
        # q32
        (
            "Em uma célula de íon-lítio em processo de descarga, o movimento microscópico dos íons lítio ($Li^+$) no interior do eletrólito não aquoso dá-se:",
            [
                "Do ânodo de grafite desintercalada em direção ao cátodo de óxido misto metálico (como $LiCoO_2$), acompanhando internamente o fluxo de elétrons do circuito externo.",
                "Do cátodo de óxido de cobalto em direção ao ânodo de grafite.",
                "Em círculos concêntricos ao redor do separador polimérico poroso.",
                "Exclusivamente para fora da carcaça metálica da bateria.",
                "Do polo positivo diretamente para a tomada da rede elétrica residencial."
            ],
            "A",
            "Na descarga de baterias de íon-lítio ('cadeira de balanço' ou *rocking-chair*), os íons $Li^+$ deixam a rede hospedeira de grafite no ânodo e migram pelo eletrólito líquido/polimérico até serem intercalados no óxido do cátodo, equilibrando as cargas eletrônicas."
        ),
        # q33
        (
            "A corrosão por pites (ou corrosão por *pitting*) em superfícies de aço inoxidável ocorre com frequência em presença de íons cloreto ($Cl^-$). Esse tipo perigoso de deterioração caracteriza-se por:",
            [
                "Ataque localizado extremamente profundo e pontual provocado pelo rompimento localizado da película passiva de $Cr_2O_3$ pelos íons cloreto, gerando cavidades estreitas quase invisíveis na superfície.",
                "Desgaste uniforme e homogêneo de toda a área metálica exposta ao ambiente.",
                "Mudança imediata da cor do aço de prateado para verde fluorescente.",
                "Solidificação da fase líquida com formação de cristais de diamante sintético.",
                "Perda instantânea de todas as propriedades magnéticas e de condutividade."
            ],
            "A",
            "A corrosão por pites é insidiosa e crítica porque causa perfurações profundas sem perda de massa perceptível a olho nu na superfície externa, originando-se do ataque agressivo de haletos que penetram microfraturas da camada de passivação."
        ),
        # q34
        (
            "Para evitar a corrosão interna das caldeiras industriais a vapor, a água de alimentação passa por um processo rigoroso de desoxigenação (desaeração física e química com adição de hidrazina ou sulfito de sódio). Esse tratamento preventivo é eficaz porque:",
            [
                "Remove completamente o gás oxigênio ($O_2$) dissolvido na água, eliminando o reagente catódico indispensável para a sustentação das microcélulas galvânicas de corrosão do ferro.",
                "Transforma toda a água da caldeira em vapor superaquecido a zero grau Celsius.",
                "Aumenta a acidez da água para valores de pH inferiores a zero.",
                "Reveste o interior dos tubos com uma camada espessa de grafite lubrificante.",
                "Impede que a água entre em ebulição sob pressões industriais elevadas."
            ],
            "A",
            "Sem a espécie receptora de elétrons ($O_2$), a reação catódica de redução do oxigênio é suprimida ($O_2 + 2H_2O + 4e^- \\to 4OH^-$), paralisando o circuito eletroquímico e impedindo a formação de óxidos de ferro no interior da caldeira."
        ),
        # q35
        (
            "Ao calcular a massa teórica de magnésio metálico consumida anualmente em um ânodo de sacrifício que fornece uma corrente de proteção contínua constante de $0,20\\,\\text{A}$ a uma tubulação enterrada ($M_{\\text{Mg}} = 24,3\\,\\text{g/mol}$, $F = 96.500\\,\\text{C/mol}$, $n = 2$, considerando um ano $= 3,15 \\times 10^7\\,\\text{segundos}$), a massa gasta em quilogramas ($\text{kg}$) é de aproximadamente:",
            [
                "$0,79\\,\\text{kg}$ de magnésio por ano.",
                "$7,9\\,\\text{kg}$ de magnésio por ano.",
                "$0,079\\,\\text{kg}$ de magnésio por ano.",
                "$15,8\\,\\text{kg}$ de magnésio por ano.",
                "$1,58\\,\\text{kg}$ de magnésio por ano."
            ],
            "A",
            "Carga anual: $Q = i \\cdot t = 0,20\\,\\text{A} \\times 3,15 \\times 10^7\\,\\text{s} = 6,30 \\times 10^6\\,\\text{C}$. Mols de elétrons: $n_e = \\frac{6,30 \\times 10^6}{96.500} \\approx 65,28\\,\\text{mol}$. Como cada mol de $Mg$ libera $2\\,\\text{mols}$ de elétrons: $n_{\\text{Mg}} = \\frac{65,28}{2} \\approx 32,64\\,\\text{mol}$. Massa consumida: $m = 32,64\\,\\text{mol} \\times 24,3\\,\\text{g/mol} \\approx 793\\,\\text{g} \\approx 0,79\\,\\text{kg}$."
        ),
        # q36
        (
            "Em um navio transoceânico, a instalação de ânodos de sacrifício de zinco no casco de aço visa proteger prioritariamente as hélices de bronze (liga de cobre e estanho) e o casco de aço. Em termos de série galvânica na água do mar, a ordem crescente de nobreza (do metal mais anódico para o mais catódico) desses três componentes é:",
            [
                "Zinco (mais anódico/sacrifício) < Aço/Ferro (intermediário) < Bronze/Cobre (mais catódico/nobre).",
                "Bronze < Aço < Zinco.",
                "Aço < Zinco < Bronze.",
                "Zinco < Bronze < Aço.",
                "Bronze < Zinco < Aço."
            ],
            "A",
            "O zinco possui o menor potencial (mais anódico), o ferro tem potencial intermediário e o bronze possui o maior potencial de redução (mais catódico). Por isso, o zinco corrói preferencialmente, protegendo tanto o casco de ferro quanto a hélice de bronze."
        ),
        # q37
        (
            "O hidróxido de ferro II recém-formado na corrosão do ferro em meio aerado sofre oxidação subsequente rápida pelo oxigênio dissolvido segundo a equação balanceada:\n$$4Fe(OH)_{2(s)} + O_{2(g)} + 2H_2O_{(l)} \\to 4Fe(OH)_{3(s)}$$\nNessa reação de conversão oxidativa, a variação no número de oxidação do átomo de ferro e o papel do gás oxigênio são, respectivamente:",
            [
                "O ferro oxida de $+2$ para $+3$, enquanto o gás oxigênio atua como agente oxidante sofrendo redução de zero para $-2$.",
                "O ferro reduz de $+3$ para $+2$, e o oxigênio atua como agente redutor.",
                "O ferro não sofre variação de Nox, mantendo-se em $+2$.",
                "O oxigênio oxida-se de $-2$ para zero formando ozônio livre.",
                "O ferro oxida de zero para $+3$ por desintegração radioativa beta."
            ],
            "A",
            "No $Fe(OH)_2$ o ferro possui $\\text{Nox} = +2$. No $Fe(OH)_3$ o ferro assume $\\text{Nox} = +3$ (oxidação). O gás oxigênio elementar ($Nox = 0$) recebe elétrons e passa a $\\text{Nox} = -2$ nas hidroxilas formadas, atuando como o agente oxidante clássico."
        ),
        # q38
        (
            "Em relação ao uso de inibidores de corrosão em sistemas industriais de recirculação de água de resfriamento, os chamados 'inibidores anódicos' (como cromatos e nitritos) são substâncias químicas que atuam:",
            [
                "Promovendo a formação ou reparação de uma película passivadora compacta sobre os sítios anódicos da superfície do metal, bloqueando a dissolução dos átomos de ferro.",
                "Precipitanto sobre os cátodos formando uma camada insolúvel de carbonato.",
                "Removendo eletricamente todos os elétrons do fio de aterramento.",
                "Aumentando a concentração de íons cloreto para acelerar a queima iônica.",
                "Convertendo a água líquida em vapor antes do contato com a tubulação."
            ],
            "A",
            "Inibidores anódicos oxidam a superfície metálica formando óxidos densos e insolúveis (passivação) nas microáreas anódicas, elevando o potencial do metal e bloqueando a oxidação anódica."
        ),
        # q39
        (
            "Por que os químicos e engenheiros de materiais consideram os inibidores de corrosão anódicos como 'inibidores perigosos' caso sua dosagem na água seja insuficiente ou caia abaixo da concentração crítica recomendada?",
            [
                "Porque, em subdosagem, eles deixam pequenas áreas anódicas desprotegidas cercadas por grandes áreas catódicas, concentrando todo o ataque corrosivo em poucos pontos e provocando severa perfuração localizada (pites).",
                "Porque eles explodem espontaneamente em contato com a água fria.",
                "Porque dissolvem o concreto armado ao redor dos pilares industriais.",
                "Porque transformam o ferro em pó radioativo de alta toxicidade.",
                "Porque anulam completamente a pressão de vapor do circuito fechado."
            ],
            "A",
            "A taxa de corrosão por área depende da razão entre a área do cátodo e a área do ânodo ($A_{\\text{cátodo}} / A_{\\text{ânodo}}$). Se a maioria da peça for passivada mas restarem pequenos poros desprotegidos, a corrente galvânica inteira converge para essas micropunturas anódicas, perfurando a tubulação rapidamente."
        ),
        # q40
        (
            "Em baterias recarregáveis modernas de veículos elétricos, o sistema de gerenciamento de bateria (BMS — *Battery Management System*) desempenha papel crítico para evitar a degradação acelerada das células de íon-lítio, controlando com precisão:",
            [
                "A temperatura das células, a voltagem máxima de carga, a profundidade máxima de descarga e o balanceamento elétrico de carga entre todas as células da bateria.",
                "A rotação mecânica dos pistões do motor de combustão interna auxiliar.",
                "A cor externa do painel frontal da cabine do motorista.",
                "A pressão interna dos pneus dianteiros e traseiros do veículo.",
                "A radioatividade gama emitida pelos eletrodos de grafite."
            ],
            "A",
            "O BMS monitora constantemente a voltagem, corrente e temperatura de cada célula para evitar sobrecarga (que causa decomposição exotérmica do eletrólito e risco de *thermal runaway*), sobredescarga (que degrada os eletrodos) e desbalanceamento de capacidade entre as células conectadas."
        ),
    ]

    questoes_dificeis = [
        # q41
        (
            "Um tanque de armazenamento cilíndrico de aço carbono contendo $100\\,\\text{m}^2$ de superfície externa enterrada em solo úmido é protegido contra a corrosão por um sistema de corrente impressa que aplica uma densidade de corrente protetora contínua de $20\\,\\text{mA/m}^2$. A fonte retificadora opera continuamente $24\\,\\text{horas}$ por dia durante um ano inteiro ($365\\,\\text{dias} = 3,1536 \\times 10^7\\,\\text{segundos}$). Sabendo que o ânodo inerte auxiliar emprega barras de grafite que sofrem consumo eletroquímico por oxidação da água a gás carbônico ($C_{(s)} + 2H_2O_{(l)} \\to CO_{2(g)} + 4H^+_{(aq)} + 4e^-$, com $M_{\\text{C}} = 12,0\\,\\text{g/mol}$ e $F = 96.500\\,\\text{C/mol}$):\n\n- **Etapa 1:** Calcule a intensidade de corrente elétrica total ($I = j \\times A$) e a carga elétrica total transportada em um ano ($Q = I \\cdot t$).\n- **Etapa 2:** Determine a massa teórica de grafite (em quilogramas, $\\text{kg}$) consumida anualmente nos ânodos auxiliares.",
            [
                "$m \\approx 1,96\\,\\text{kg}$ de grafite por ano.",
                "$m \\approx 7,84\\,\\text{kg}$ de grafite por ano.",
                "$m \\approx 0,49\\,\\text{kg}$ de grafite por ano.",
                "$m \\approx 19,6\\,\\text{kg}$ de grafite por ano.",
                "$m \\approx 0,196\\,\\text{kg}$ de grafite por ano."
            ],
            "A",
            "- **Etapa 1:** Corrente total: $I = 20 \\times 10^{-3}\\,\\text{A/m}^2 \\times 100\\,\\text{m}^2 = 2,0\\,\\text{A}$. Carga anual: $Q = 2,0\\,\\text{A} \\times 3,1536 \\times 10^7\\,\\text{s} = 6,3072 \\times 10^7\\,\\text{C}$.\\n- **Etapa 2:** Mols de elétrons: $n_e = \\frac{6,3072 \\times 10^7}{96.500} \\approx 653,6\\,\\text{mol}$. Como a oxidação de cada átomo de carbono consome $4\\,\\text{mols}$ de elétrons: $n_{\\text{C}} = \\frac{653,6}{4} \\approx 163,4\\,\\text{mol}$. Massa de grafite: $m = 163,4\\,\\text{mol} \\times 12,0\\,\\text{g/mol} = 1.960,8\\,\\text{g} \\approx 1,96\\,\\text{kg}$."
        ),
        # q42
        (
            "Em uma plataforma de exploração petrolífera *offshore*, uma estaca cilíndrica de aço imersa na água do mar sofre perda contínua de massa por corrosão galvânica à taxa uniforme de $0,280\\,\\text{mm/ano}$ de espessura de parede. Sabendo que a densidade do ferro é $\\rho = 7,87\\,\\text{g/cm}^3$, a massa molar do ferro é $M = 55,85\\,\\text{g/mol}$ e cada átomo de ferro se oxida a $Fe^{2+}$ ($n = 2$, com $F = 96.500\\,\\text{C/mol}$ e $1\\,\\text{ano} = 3,15 \\times 10^7\\,\\text{s}$):\n\n- **Etapa 1:** Calcule a massa de ferro perdida por metro quadrado ($1\\,\\text{m}^2$) de área em um ano: $m = \\text{Área} \\times \\text{espessura} \\times \\rho$.\n- **Etapa 2:** Converta essa perda de massa em intensidade de densidade de corrente de corrosão ($j_{\\text{corr}}$ em $\\text{mA/m}^2$) associada a esse desgaste eletroquímico.",
            [
                "$j_{\\text{corr}} \\approx 241\\,\\text{mA/m}^2$ (ou cerca de $0,24\\,\\text{A/m}^2$).",
                "$j_{\\text{corr}} \\approx 120\\,\\text{mA/m}^2$.",
                "$j_{\\text{corr}} \\approx 482\\,\\text{mA/m}^2$.",
                "$j_{\\text{corr}} \\approx 24,1\\,\\text{mA/m}^2$.",
                "$j_{\\text{corr}} \\approx 50\\,\\text{mA/m}^2$."
            ],
            "A",
            "- **Etapa 1:** Volume desgastado em $1\\,\\text{m}^2$: $V = 1,0\\,\\text{m}^2 \\times (0,280 \\times 10^{-3}\\,\\text{m}) = 2,80 \\times 10^{-4}\\,\\text{m}^3 = 280\\,\\text{cm}^3$. Massa perdida: $m = 280\\,\\text{cm}^3 \\times 7,87\\,\\text{g/cm}^3 = 2.203,6\\,\\text{g} \\approx 2,204\\,\\text{kg/m}^2$ por ano.\\n- **Etapa 2:** Mols de ferro: $n = \\frac{2.203,6}{55,85} \\approx 39,455\\,\\text{mol}$. Carga total: $Q = n \\times 2 \\times 96.500 = 39,455 \\times 193.000 \\approx 7,615 \\times 10^6\\,\\text{C/m}^2$. Densidade de corrente: $j = \\frac{Q}{t} = \\frac{7,615 \\times 10^6}{3,15 \\times 10^7} \\approx 0,2417\\,\\text{A/m}^2 \\approx 241,7\\,\\text{mA/m}^2$."
        ),
        # q43
        (
            "Em um estudo eletroquímico sobre a corrosão ácida do ferro em ausência de oxigênio (desprendimento de gás hidrogênio segundo $Fe_{(s)} + 2H^+_{(aq)} \\to Fe^{2+}_{(aq)} + H_{2(g)}$):\n- Semicampo anódico: $Fe^{2+} + 2e^- \\rightleftharpoons Fe$ ($E^\\circ = -0,44\\,\\text{V}$);\n- Semicampo catódico: $2H^+ + 2e^- \\rightleftharpoons H_2$ ($E^\\circ = 0,00\\,\\text{V}$).\nSe o meio aquoso possui $[Fe^{2+}] = 1,0 \\times 10^{-3}\\,\\text{mol/L}$, a pressão parcial de hidrogênio gasoso é $P_{H2} = 1,0\\,\\text{atm}$ e a temperatura é $25\\,^\\circ\\text{C}$, determine o valor máximo de pH da solução a partir do qual a reação deixa de ser espontânea (isto é, quando a f.e.m. real atinge $E = 0$):\n\n- **Etapa 1:** Escreva a equação de Nernst para a reação global: $E = \\Delta E^\\circ - \\frac{0,0592}{2}\\log\\left(\\frac{[Fe^{2+}] P_{H2}}{[H^+]^2}\\right)$ com $\\Delta E^\\circ = +0,44\\,\\text{V}$.\n- **Etapa 2:** Iguale $E = 0$, isole $[H^+]$ e resolva para determinar o pH de equilíbrio limiar.",
            [
                "$\\text{pH} \\approx 8,93$ (em pH alcalino acima desse valor o ferro não se oxida espontaneamente pelo próton em ausência de $O_2$).",
                "$\\text{pH} = 7,00$.",
                "$\\text{pH} = 4,40$.",
                "$\\text{pH} = 14,00$.",
                "$\\text{pH} = 1,00$."
            ],
            "A",
            "- **Etapa 1:** $E = 0,44 - 0,0296 \\log\\left(\\frac{10^{-3} \\times 1,0}{[H^+]^2}\\right) = 0,44 - 0,0296 \\left[\\log(10^{-3}) - 2\\log[H^+]\\right] = 0,44 - 0,0296 [-3 + 2\\,\\text{pH}] = 0,44 + 0,0888 - 0,0592\\,\\text{pH} = 0,5288 - 0,0592\\,\\text{pH}$.\\n- **Etapa 2:** Fazendo $E = 0$: $0,5288 - 0,0592\\,\\text{pH} = 0 \\implies \\text{pH} = \\frac{0,5288}{0,0592} \\approx 8,932$."
        ),
        # q44
        (
            "Em relação ao diagrama de Pourbaix (diagrama de potencial vs. pH) para o sistema ferro-água a $25\\,^\\circ\\text{C}$, a termodinâmica clássica subdivide o comportamento do ferro em três zonas distintas: imunidade, corrosão e passivação. A condição físico-química que caracteriza estritamente a chamada 'zona de passivação' do ferro é:",
            [
                "A região de potenciais oxidantes e pH moderadamente alcalino a básico (tipicamente pH entre 9 e 13) na qual o ferro forma termodinamicamente filmes estáveis e insolúveis de hidróxidos ou óxidos sólidos ($Fe(OH)_2$, $Fe_3O_4$ ou $Fe_2O_3$), que reduzem drasticamente a taxa de corrosão.",
                "A região de potenciais altamente redutores (abaixo de $-0,6\\,\\text{V}$) onde o ferro metálico é termodinamicamente estável e não reage.",
                "A região de pH extremamente ácido onde todos os íons precipitam como cloreto.",
                "A região sob temperatura de zero absoluto com paralisia atômica.",
                "A faixa de pH em que o solvente aquoso é convertido espontaneamente em peróxido."
            ],
            "A",
            "- **Etapa 1:** Na zona de imunidade ($E < -0,6\\,\\text{V}$), o ferro metálico elementar $Fe_{(s)}$ é a espécie mais estável.\\n- **Etapa 2:** Na zona de passivação, o ferro oxida-se mas forma fases condensadas sólidas insolúveis e protetoras (como magnetita $Fe_3O_4$ e hematita $Fe_2O_3$), que blindam a superfície do metal impedindo a passagem contínua de íons solúveis $Fe^{2+}$ ou $Fe^{3+}$ para o meio líquido."
        ),
        # q45
        (
            "Uma bateria automotiva chumbo-ácido de $12\\,\\text{V}$ possui capacidade nominal de armazenamento de $60\\,\\text{Ah}$ (ampères-hora). Se um veículo desligado tiver um circuito de fuga consumindo uma corrente contínua constante de $0,25\\,\\text{A}$, o tempo teórico necessário para que a bateria sofra descarga completa e a massa total de ácido sulfúrico consumida nesse período ($M_{\\text{H2SO4}} = 98,0\\,\\text{g/mol}$, $F = 96.500\\,\\text{C/mol}$, com $2\\,\\text{mols}$ de $H_2SO_4$ consumidos por cada $2\\,\\text{mols}$ de elétrons em cada uma das 6 células em série) são, respectivamente:\n\n- **Etapa 1:** Calcule o tempo de autonomia em horas ($t = \\text{Capacidade} / I$) e converta a capacidade total em coulombs: $Q = 60\\,\\text{Ah} \\times 3.600\\,\\text{s/h}$.\n- **Etapa 2:** Calcule a quantidade de matéria de elétrons transferida através das 6 células em série e determine a massa total de $H_2SO_4$ convertida em sulfato de chumbo e água.",
            [
                "$240\\,\\text{horas}$ (10 dias) e $1.314\\,\\text{g}$ de $H_2SO_4$ consumidos.",
                "$120\\,\\text{horas}$ e $657\\,\\text{g}$ de $H_2SO_4$ consumidos.",
                "$480\\,\\text{horas}$ e $2.628\\,\\text{g}$ de $H_2SO_4$ consumidos.",
                "$240\\,\\text{horas}$ e $219\\,\\text{g}$ de $H_2SO_4$ consumidos.",
                "$60\\,\\text{horas}$ e $500\\,\\text{g}$ de $H_2SO_4$ consumidos."
            ],
            "A",
            "- **Etapa 1:** Tempo: $t = \\frac{60\\,\\text{Ah}}{0,25\\,\\text{A}} = 240\\,\\text{horas} = 10\\,\\text{dias}$. Carga transferida pelo circuito: $Q = 60 \\times 3.600 = 216.000\\,\\text{C}$.\\n- **Etapa 2:** Mols de elétrons: $n_e = \\frac{216.000}{96.500} \\approx 2,2383\\,\\text{mol}$. Como a corrente atravessa sequencialmente todas as 6 células galvânicas em série, em cada célula ocorre a reação estequiométrica consumindo $1\\,\\text{mol}$ de $H_2SO_4$ por mol de elétrons ($2\\,\\text{mols}$ de ácido para cada $2e^-$). Logo, em 6 células o consumo total de ácido é $n_{\\text{ácido}} = 6 \\times 2,2383 \\approx 13,43\\,\\text{mol}$. Massa de ácido consumida: $m = 13,43\\,\\text{mol} \\times 98,0\\,\\text{g/mol} \\approx 1.316\\,\\text{g} \\approx 1,31\\,\\text{kg}$."
        ),
        # q46
        (
            "Em uma célula a combustível alcalina de hidrogênio e oxigênio (AFC — *Alkaline Fuel Cell*), o eletrólito empregado é uma solução concentrada de hidróxido de potássio ($KOH$) mantida a $80\\,^\\circ\\text{C}$. As semirreações que ocorrem nos eletrodos sob condições alcalinas são:\n$$\\text{Ânodo: } 2H_{2(g)} + 4OH^-_{(aq)} \\to 4H_2O_{(l)} + 4e^-$$\n$$\\text{Cátodo: } O_{2(g)} + 2H_2O_{(l)} + 4e^- \\to 4OH^-_{(aq)}$$\nEm relação ao balanço de massa e à reciclagem do eletrólito alcalino nessa tecnologia, conclui-se que:",
            [
                "Os íons hidróxido ($OH^-$) atuam como intermediários catalíticos de transporte de carga, consumidos no ânodo e regenerados na mesma proporção estequiométrica no cátodo, produzindo água líquida pura que deve ser continuamente purgada do compartimento anódico.",
                "O hidróxido de potássio é consumido irreversivelmente exigindo reposição diária de pastilhas de base.",
                "O oxigênio gasoso atua como combustível e o hidrogênio como comburente oxidante.",
                "A célula não realiza troca de elétrons devido à precipitação do potássio metálico.",
                "O produto final da reação é ácido clorídrico gasoso desprendido nos escapamentos."
            ],
            "A",
            "- **Etapa 1:** Somando as duas semirreações, os $4OH^-$ consumidos no ânodo são integralmente regenerados no cátodo, mantendo a quantidade total de soluto de $KOH$ constante na célula.\\n- **Etapa 2:** O produto líquido global é a formação líquida de duas moléculas de água ($2H_2 + O_2 \\to 2H_2O$), geradas fisicamente no ânodo. O excesso de água formada deve ser removido por evaporação controlada para não diluir excessivamente o eletrólito."
        ),
        # q47
        (
            "Um pesquisador desenvolve uma bateria avançada de lítio-enxofre ($Li-S$), cuja reação global teórica de descarga completa é $16Li + S_8 \\to 8Li_2S$. Sabendo que o potencial padrão médio dessa célula é de $E^\\circ \\approx 2,15\\,\\text{V}$, a massa molar do enxofre octatômico é $M(S_8) = 256,5\\,\\text{g/mol}$, a massa molar do lítio é $M(Li) = 6,94\\,\\text{g/mol}$ e $F = 96.500\\,\\text{C/mol}$ (com $n = 16\\,\\text{mols}$ de elétrons para cada mol de $S_8$):\n\n- **Etapa 1:** Calcule a capacidade específica teórica máxima do enxofre em ampères-hora por quilograma ($\text{Ah/kg}$) a partir de $C_{\\text{esp}} = \\frac{16 \\times 96.500\\,\\text{C}}{256,5 \\times 10^{-3}\\,\\text{kg} \\times 3.600\\,\\text{s/h}}$.\n- **Etapa 2:** Determine a densidade de energia teórica gravimétrica máxima do cátodo em watt-hora por quilograma ($\text{Wh/kg}$) multiplicando pelo potencial $E^\\circ = 2,15\\,\\text{V}$.",
            [
                "$C_{\\text{esp}} \\approx 1.672\\,\\text{Ah/kg}$ e densidade de energia $\\approx 3.595\\,\\text{Wh/kg}$ (quase cinco vezes superior às baterias convencionais de íon-lítio).",
                "$C_{\\text{esp}} \\approx 500\\,\\text{Ah/kg}$ e densidade de energia $\\approx 1.075\\,\\text{Wh/kg}$.",
                "$C_{\\text{esp}} \\approx 3.860\\,\\text{Ah/kg}$ e densidade de energia $\\approx 8.300\\,\\text{Wh/kg}$.",
                "$C_{\\text{esp}} \\approx 836\\,\\text{Ah/kg}$ e densidade de energia $\\approx 1.800\\,\\text{Wh/kg}$.",
                "$C_{\\text{esp}} \\approx 167\\,\\text{Ah/kg}$ e densidade de energia $\\approx 360\\,\\text{Wh/kg}$."
            ],
            "A",
            "- **Etapa 1:** Carga por mol de $S_8$: $Q = 16 \\times 96.500 = 1.544.000\\,\\text{C}$. Capacidade específica: $C = \\frac{1.544.000\\,\\text{C}}{3.600\\,\\text{s/h} \\times 0,2565\\,\\text{kg}} \\approx \\frac{428,89}{0,2565} \\approx 1.672\\,\\text{Ah/kg}$.\\n- **Etapa 2:** Densidade de energia teórica gravimétrica do cátodo de enxofre: $E_{\\text{grav}} = 1.672\\,\\text{Ah/kg} \\times 2,15\\,\\text{V} \\approx 3.595\\,\\text{Wh/kg}$."
        ),
        # q48
        (
            "Em uma estrutura de concreto armado de uma ponte marítima exposta à maresia, os íons cloreto difundem-se através dos microporos do concreto até atingirem a barra de reforço de aço (vergalhão de ferro). Ao atingirem a superfície metálica, os cloretos provocam o fenômeno de despassivação do ferro. Esse colapso estrutural decorre de:",
            [
                "Destruição localizada da película alcalina protetora de óxido de ferro formada pelo cimento (pH $\\approx 12,5$), iniciando corrosão eletroquímica com formação de óxidos de ferro volumosos que expandem e trincam o concreto por pressão interna.",
                "Reação nuclear entre o cloro e o silício do cimento que liquefaz os pilares de concreto.",
                "Absorção de luz solar que funde a armadura interna de aço.",
                "Sublimação do ferro em forma gasosa desinflando os pilares de sustentação.",
                "Ação biológica de fungos que convertem o ferro em celulose orgânica pura."
            ],
            "A",
            "- **Etapa 1:** No concreto novo, a alta basicidade da água dos poros ($pH > 12,5$ devido ao $Ca(OH)_2$) mantém o aço perfeitamente passivado por uma fina camada aderente de óxidos.\\n- **Etapa 2:** Quando a concentração de $Cl^-$ atinge um limiar crítico (teor crítico de cloretos), a película passiva é quebrada pontualmente. A oxidação do ferro gera produtos de corrosão com volume de 2 a 6 vezes maior que o ferro original, gerando gigantescas tensões mecânicas internas de tração que estufam, fissuram e provocam o destacamento do concreto."
        ),
        # q49
        (
            "Para proteger contra a corrosão interna uma tubulação de aço enterrada que transporta gás natural, utiliza-se um retificador de corrente impressa com voltímetro que mede o potencial tubo-solo contra um eletrodo de referência de sulfato de cobre saturado ($Cu/CuSO_4$, $E = +0,316\\,\\text{V}$ vs EPH). Segundo as normas internacionais de proteção catódica (NACE), a proteção efetiva e completa do aço é garantida quando o potencial tubo-solo polarizado atinge no mínimo:",
            [
                "$-850\\,\\text{mV}$ (ou $-0,850\\,\\text{V}$) em relação ao eletrodo de referência de $Cu/CuSO_4$.",
                "$0,00\\,\\text{mV}$ em relação ao eletrodo de calomelano saturado.",
                "$+850\\,\\text{mV}$ em relação ao Eletrodo Padrão de Hidrogênio.",
                "$-100\\,\\text{mV}$ em relação a uma lâmina de platina pura.",
                "$-10,0\\,\\text{V}$ sob corrente alternada de alta voltagem."
            ],
            "A",
            "- **Etapa 1:** O critério padrão internacional estabelecido pela NACE International e ABNT estipula o limiar termodinâmico de polarização catódica segura para ligas de ferro e aço em solo ou água.\\n- **Etapa 2:** A estrutura é considerada plenamente imune à corrosão se o seu potencial for mantido mais negativo do que $-850\\,\\text{mV}$ ($-0,85\\,\\text{V}$) medido contra o eletrodo de referência de cobre/sulfato de cobre saturado ($CSE$)."
        ),
        # q50
        (
            "Em relação ao fenômeno de fragilização por hidrogênio em aços de alta resistência submetidos à proteção catódica excessiva (superproteção catódica), o risco técnico decorre do fato de que:",
            [
                "Um potencial catódico excessivamente negativo induz a eletrólise intensa da água com desprendimento de hidrogênio atômico ($H^+$ ou $H_2O + e^- \\to H_{\\text{ads}} + OH^-$), cujos átomos diminutos penetram no retículo cristalino do metal, acumulando-se nas discordâncias e provocando trincamento catastrófico sob tensão.",
                "O excesso de elétrons derrete mecanicamente a barra de ferro por calor ohmico.",
                "O hidrogênio atômico queima o solo ao redor da tubulação com labaredas invisíveis.",
                "O aço é convertido integralmente em grafite pura desprovida de resistência mecânica.",
                "Os átomos de ferro são repelidos pelo polo negativo flutuando para fora da vala."
            ],
            "A",
            "- **Etapa 1:** Se a fonte de corrente impressa aplicar voltagem mais negativa que o potencial de desprendimento de hidrogênio (superpolarização), forma-se hidrogênio atômico adsorvido ($H_{\\text{ads}}$) na superfície do aço.\\n- **Etapa 2:** Como o hidrogênio possui raio atômico minúsculo, ele difunde-se para o interior da rede cúbica do ferro, recombinando-se em microbolsas internas e gerando pressões locais de milhares de atmosferas que causam fratura frágil repentina da estrutura sob tensão mecânica."
        ),
        # q51
        (
            "Considere a reação eletroquímica de desproporcionamento do ferro durante a corrosão sob frestas em meio contendo cloretos. A hidrólise dos íons ferro II hidrolisados dentro da cavidade anódica confinada é expressa por:\n$$Fe^{2+}_{(aq)} + 2H_2O_{(l)} \\rightleftharpoons Fe(OH)_{2(s)} + 2H^+_{(aq)}$$\nA migração eletrostática contínua de ânions cloreto ($Cl^-$) para o interior da fresta combinada com essa reação de hidrólise resulta em:",
            [
                "Uma drástica acidificação do meio interno da fenda (o pH pode cair para $2,0$ ou menos) e acúmulo de ácido clorídrico concentrado ($FeCl_2 / HCl$), acelerando autocataliticamente a dissolução do ferro.",
                "Alcalinização violenta com elevação do pH para 14 que passiva permanentemente a fenda.",
                "Precipitação de ouro coloidal puro bloqueando o avanço do processo corrosivo.",
                "Solidificação da água impedindo o trânsito difusional dos reagentes.",
                "Evaporação instantânea de todos os íons metálicos da microcavidade."
            ],
            "A",
            "- **Etapa 1:** No interior da fresta confina-se a semirreação anódica de dissolução do ferro ($Fe \\to Fe^{2+} + 2e^-$), gerando acúmulo de carga positiva que atrai ânions cloreto do exterior para manter a neutralidade.\\n- **Etapa 2:** A hidrólise dos íons $Fe^{2+}$ libera prótons livres ($H^+$). Sem renovação de líquido com o meio externo, a concentração de $HCl$ sobe, despencando o pH para níveis fortemente ácidos e acelerando a corrosão por um mecanismo autocatalítico devastador."
        ),
        # q52
        (
            "Em baterias secundárias de sódio-íon ($Na$-íon), que despontam como alternativa ecológica e econômica às de íon-lítio para armazenamento estacionário na rede elétrica, a utilização de coletores de corrente de folha de alumínio em ambos os eletrodos (tanto no ânodo quanto no cátodo) é viável. Em contrapartida, nas baterias de íon-lítio o ânodo obrigatoriamente deve usar folhas de cobre. Essa vantagem técnica exclusiva das baterias de sódio decorre do fato de que:",
            [
                "O sódio não forma ligas de intercalação com o alumínio em baixos potenciais elétricos, ao passo que o lítio forma uma liga intermetálica prejudicial ($LiAl$) que desintegra coletores de alumínio no ânodo.",
                "O alumínio é mais pesado e denso do que o cobre metálico refinado.",
                "O cobre funde espontaneamente na presença de íons de sódio solvatados.",
                "As baterias de sódio operam sem condutores eletrônicos nos terminais de carga.",
                "O alumínio atua absorvendo os elétrons do sódio e convertendo-os em calor radiante."
            ],
            "A",
            "- **Etapa 1:** Em baterias de lítio, no potencial anódico próximo de $0\\,\\text{V}$ vs $Li/Li^+$, o lítio reage com o alumínio formando a fase intermetálica frágil $LiAl$, destruindo o coletor. Por isso, usa-se o cobre (mais pesado e caro), que não liga com o lítio.\\n- **Etapa 2:** O sódio, por possuir maior raio iônico, não forma ligas estáveis com o alumínio nesses baixos potenciais, permitindo o uso do alumínio (muito mais barato e leve que o cobre) em ambos os eletrodos."
        ),
        # q53
        (
            "Em uma célula galvânica de corrosão microbiologicamente induzida (MIC — *Microbiologically Influenced Corrosion*), colônias de Bactérias Redutoras de Sulfato (BRS, como *Desulfovibrio desulfuricans*) proliferam em biofilmes sob condições estritamente anaeróbias em oleodutos. Essas bactérias aceleram a corrosão do aço porque:",
            [
                "Utilizam enzimas hidrogenases para consumir o hidrogênio molecular adsorvido na superfície catódica do ferro ($4H_2 + SO_4^{2-} \\to S^{2-} + 4H_2O$), despolarizando o cátodo e produzindo sulfeto de ferro corrosivo ($FeS$).",
                "Alimentam-se de núcleos de ferro quebrando-os por fissão atômica natural.",
                "Produzem oxigênio molecular puro que inflama o interior dos dutos de gás.",
                "Emitem calor bacteriano suficiente para fundir as chapas de aço dos oleodutos.",
                "Consomem elétrons livres para convertê-los em matéria orgânica lipídica pura."
            ],
            "A",
            "- **Etapa 1:** Em ausência de oxigênio, a reação catódica natural é a lenta redução de prótons formando película de hidrogênio que polarizaria e pararia a corrosão.\\n- **Etapa 2:** As BRS possuem sistemas enzimáticos que oxidam esse hidrogênio catódico acoplado à redução metabólica do sulfato ($SO_4^{2-}$). Esse processo despolariza o cátodo mantendo a corrente de corrosão ativa e gera íons $S^{2-}$, que precipitam com $Fe^{2+}$ formando sulfeto de ferro negro e pites profundos."
        ),
        # q54
        (
            "Um engenheiro eletroquímico dimensiona um banco de baterias de íon-lítio para um veículo elétrico que exige potência contínua de cruzeiro de $60\\,\\text{kW}$ sob tensão nominal de barramento de $400\\,\\text{V}$. A corrente de descarga contínua solicitada da bateria e a quantidade de carga elétrica transferida durante uma viagem contínua de duas horas ($7.200\\,\\text{segundos}$) são, respectivamente:\n\n- **Etapa 1:** Calcule a intensidade de corrente a partir da potência elétrica: $I = P / V$.\n- **Etapa 2:** Calcule a carga total transferida em ampères-hora ($\text{Ah}$) e em coulombs ($\text{C}$).",
            [
                "$I = 150\\,\\text{A}$ e carga transferida de $300\\,\\text{Ah}$ ($1,08 \\times 10^6\\,\\text{C}$).",
                "$I = 240\\,\\text{A}$ e carga transferida de $480\\,\\text{Ah}$ ($1,73 \\times 10^6\\,\\text{C}$).",
                "$I = 75\\,\\text{A}$ e carga transferida de $150\\,\\text{Ah}$ ($5,40 \\times 10^5\\,\\text{C}$).",
                "$I = 150\\,\\text{A}$ e carga transferida de $150\\,\\text{Ah}$ ($5,40 \\times 10^5\\,\\text{C}$).",
                "$I = 300\\,\\text{A}$ e carga transferida de $600\\,\\text{Ah}$ ($2,16 \\times 10^6\\,\\text{C}$)."
            ],
            "A",
            "- **Etapa 1:** Potência $P = 60\\,\\text{kW} = 60.000\\,\\text{W}$. Corrente elétrica: $I = \\frac{P}{V} = \\frac{60.000\\,\\text{W}}{400\\,\\text{V}} = 150\\,\\text{A}$.\\n- **Etapa 2:** Capacidade consumida em 2 horas: $Q = 150\\,\\text{A} \\times 2,0\\,\\text{h} = 300\\,\\text{Ah}$. Em coulombs: $Q = 150\\,\\text{A} \\times 7.200\\,\\text{s} = 1.080.000\\,\\text{C} = 1,08 \\times 10^6\\,\\text{C}$."
        ),
        # q55
        (
            "Em relação à oxidação a quente e corrosão gasosa de ligas de níquel em turbinas de aviação operando a $1.000\\,^\\circ\\text{C}$, a relação de Pilling-Bedworth ($PB = \\frac{V_{\\text{óxido}}}{V_{\\text{metal}}} = \\frac{M_{\\text{óxido}} \\cdot \\rho_{\\text{metal}}}{n \\cdot M_{\\text{metal}} \\cdot \\rho_{\\text{óxido}}}$) avalia a capacidade protetora da camada de óxido formada. A condição ideal para que o óxido seja passivador e não se rompa nem descasque exige que:",
            [
                "A relação de Pilling-Bedworth esteja compreendida na faixa estrita entre $1,0$ e $2,0$, indicando que o óxido cobre completamente a superfície sem gerar tensões internas excessivas de compressão.",
                "O valor da relação seja estritamente inferior a zero para evitar condensação.",
                "O volume do óxido seja cem vezes maior que o volume do metal hospedeiro.",
                "A densidade do óxido seja numericamente igual a zero no estado sólido.",
                "O metal não contenha elétrons de valência em sua camada de condução."
            ],
            "A",
            "- **Etapa 1:** Se $PB < 1$, o volume do óxido é menor que o do metal consumido, gerando uma película porosa com trincas de tração incapaz de passivar o metal.\\n- **Etapa 2:** Se $PB > 2$ a $3$, o volume do óxido é excessivo, criando gigantescas tensões mecânicas de compressão que provocam o estufamento e descascamento (*spallation*) da camada. A faixa ótima de aderência e proteção contínua situa-se classicamente entre $1,0$ e $2,0$ (como no óxido de cromo e alumina)."
        ),
        # q56
        (
            "Em um ensaio eletroquímico de polarização potenciodinâmica de uma amostra de aço carbono em solução de $NaCl$, obteve-se o potencial de corrosão livre $E_{\\text{corr}} = -0,480\\,\\text{V}$ vs ECS e corrente de corrosão $I_{\\text{corr}} = 10,0\\,\\mu\\text{A}$ em um corpo de prova com área de $1,0\\,\\text{cm}^2$. Se a massa molar do ferro for $55,85\\,\\text{g/mol}$ e cada átomo liberar $2\\,\\text{elétrons}$ ($F = 96.500\\,\\text{C/mol}$), a taxa de massa consumida por segundo por essa amostra metálica é de aproximadamente:\n\n- **Etapa 1:** Converta a corrente elétrica para coulombs por segundo: $I = 10,0 \\times 10^{-6}\\,\\text{A} = 1,0 \\times 10^{-5}\\,\\text{C/s}$.\n- **Etapa 2:** Aplique a Primeira Lei de Faraday para determinar a perda mássica $dm/dt = \\frac{I \\cdot M}{n \\cdot F}$ em gramas por segundo.",
            [
                "$\\frac{dm}{dt} \\approx 2,89 \\times 10^{-9}\\,\\text{g/s}$.",
                "$\\frac{dm}{dt} \\approx 5,78 \\times 10^{-9}\\,\\text{g/s}$.",
                "$\\frac{dm}{dt} \\approx 1,45 \\times 10^{-9}\\,\\text{g/s}$.",
                "$\\frac{dm}{dt} \\approx 2,89 \\times 10^{-6}\\,\\text{g/s}$.",
                "$\\frac{dm}{dt} \\approx 1,00 \\times 10^{-5}\\,\\text{g/s}$."
            ],
            "A",
            "- **Etapa 1:** $I = 1,0 \\times 10^{-5}\\,\\text{C/s}$.\\n- **Etapa 2:** $\\frac{dm}{dt} = \\frac{(1,0 \\times 10^{-5}\\,\\text{C/s}) \\times 55,85\\,\\text{g/mol}}{2 \\times 96.500\\,\\text{C/mol}} = \\frac{5,585 \\times 10^{-4}}{1,93 \\times 10^5} \\approx 2,894 \\times 10^{-9}\\,\\text{g/s}$."
        ),
        # q57
        (
            "Considere a reação de descarga de uma pilha alcalina comercial comum de dióxido de manganês e zinco:\n$$Zn_{(s)} + 2MnO_{2(s)} \\to ZnO_{(s)} + Mn_2O_{3(s)}$$\nSabendo que a entalpia padrão da reação é $\\Delta H^\\circ = -276,0\\,\\text{kJ}$ e a variação da energia livre de Gibbs padrão é $\\Delta G^\\circ = -289,5\\,\\text{kJ}$ a $25\\,^\\circ\\text{C}$ ($n = 2\\,\\text{mols}$ de elétrons, $F = 96.500\\,\\text{C/mol}$), a f.e.m. padrão teórica ($\Delta E^\\circ$) e o calor de reação trocado com o ambiente sob corrente reversível ideal ($q_{\\text{rev}} = T \\Delta S^\\circ = \\Delta H^\\circ - \\Delta G^\\circ$) são, respectivamente:\n\n- **Etapa 1:** Calcule a f.e.m. $\\Delta E^\\circ = -\\frac{\\Delta G^\\circ}{n F}$.\n- **Etapa 2:** Calcule $q_{\\text{rev}} = \\Delta H^\\circ - \\Delta G^\\circ$ e determine se a pilha absorve ou libera calor entrópico reversível durante a descarga lenta.",
            [
                "$\\Delta E^\\circ = +1,50\\,\\text{V}$ e $q_{\\text{rev}} = +13,5\\,\\text{kJ}$ (absorve calor do ambiente em operação reversível ideal).",
                "$\\Delta E^\\circ = +1,50\\,\\text{V}$ e $q_{\\text{rev}} = -13,5\\,\\text{kJ}$ (libera calor).",
                "$\\Delta E^\\circ = +3,00\\,\\text{V}$ e $q_{\\text{rev}} = +27,0\\,\\text{kJ}$.",
                "$\\Delta E^\\circ = +1,23\\,\\text{V}$ e $q_{\\text{rev}} = 0,0\\,\\text{kJ}$.",
                "$\\Delta E^\\circ = +0,75\\,\\text{V}$ e $q_{\\text{rev}} = +13,5\\,\\text{kJ}$."
            ],
            "A",
            "- **Etapa 1:** $\\Delta E^\\circ = -\\frac{-289.500\\,\\text{J}}{2 \\times 96.500\\,\\text{C}} = \\frac{289.500}{193.000} = +1,50\\,\\text{V}$ (exatamente a voltagem nominal de $1,5\\,\\text{V}$ de pilhas alcalinas).\\n- **Etapa 2:** $q_{\\text{rev}} = \\Delta H^\\circ - \\Delta G^\\circ = -276,0\\,\\text{kJ} - (-289,5\\,\\text{kJ}) = +13,5\\,\\text{kJ}$. Como $q_{\\text{rev}} > 0$, a reação possui $\\Delta S^\\circ > 0$ e absorve calor reversível do ambiente durante a descarga teórica lenta."
        ),
        # q58
        (
            "Em sistemas de distribuição predial de água potável, a interligação direta e desavisada de tubos de cobre ($Cu$) com tubos de ferro galvanizado ($Fe/Zn$) sem a utilização de conexões dielétricas isolantes de plástico gera o fenômeno de corrosão galvânica acelerada. A sequência de degradação das camadas metálicas na interface é:",
            [
                "A camada superficial de zinco é consumida rapidamente em primeiro lugar, seguida pela perfuração acelerada do ferro da tubulação adjacente à junta de cobre.",
                "O cobre corrói primeiro protegendo completamente o zinco e o ferro.",
                "Todos os metais fundem-se em temperatura ambiente gerando uma liga líquida amarela.",
                "A água potável perde seu oxigênio cessando qualquer possibilidade de corrosão.",
                "O tubo de ferro converte o cobre em ouro por transmutação química induzida."
            ],
            "A",
            "- **Etapa 1:** Na série galvânica, o zinco é o mais reativo ($-0,76\\,\\text{V}$), o ferro é intermediário ($-0,44\\,\\text{V}$) e o cobre é nobre ($+0,34\\,\\text{V}$). Conectados eletricamente, forma-se uma pilha galvânica de alta diferença de potencial.\\n- **Etapa 2:** Inicialmente o zinco da galvanização corrói preferencialmente como ânodo sacrificial. Quando o zinco se esgota na região do contato, o ferro do duto passa a atuar como ânodo perante o cátodo de cobre, sofrendo rápida corrosão e vazamento no ponto de união."
        ),
        # q59
        (
            "Na fabricação de latas de aço para refrigerantes e sucos cítricos (bebidas ácidas com pH entre $2,5$ e $3,5$), o interior da embalagem recebe um revestimento interno polimérico (verniz epóxi de grau alimentício). A função físico-química indispensável desse verniz isolante é:",
            [
                "Evitar o contato direto do meio ácido com o metal da lata, prevenindo tanto a corrosão do ferro quanto a reação de redução do hidrogênio com liberação de gás $H_2$, que estufaria perigosamente a lata e alteraria o sabor do produto.",
                "Manter o refrigerante permanentemente em estado de ebulição até o consumo.",
                "Dissolver o excesso de açúcar adicionado na formulação da bebida.",
                "Aumentar o teor alcoólico do refrigerante através de fermentação contínua.",
                "Transformar a lata em um acumulador recarregável de energia elétrica doméstica."
            ],
            "A",
            "- **Etapa 1:** Os ácidos orgânicos e inorgânicos dos refrigerantes fornecem farta concentração de prótons $H^+$ livres ($pH < 3$). Sem o verniz, o ferro sofreria oxidação espontânea: $Fe + 2H^+ \\to Fe^{2+} + H_{2(g)}$.\\n- **Etapa 2:** O desprendimento de gás hidrogênio na embalagem hermeticamente selada provocaria o estufamento mecânico da lata (*hydrogen swell*) e contaminaria a bebida com concentrações inaceitáveis de íons metálicos, alterando sabor e segurança."
        ),
        # q60
        (
            "Em uma visão holística da transição energética global e da sustentabilidade ambiental, a reciclagem hidrometalúrgica e pirometalúrgica de baterias de íon-lítio descartadas visa recuperar principalmente quais elementos químicos críticos de alta escassez geológica e elevado impacto geopolítico de mineração?",
            [
                "Lítio ($Li$), Cobalto ($Co$), Níquel ($Ni$) e Cobre ($Cu$), reduzindo a pegada de carbono da mineração primária e prevenindo a contaminação ambiental severa.",
                "Apenas chumbo e mercúrio em pó fino para reuso em tintas residenciais.",
                "Ouro maciço e platina que compõem noventa por cento da carcaça plástica.",
                "Gás hidrogênio comprimido que é reenvasado para uso medicinal hospitalar.",
                "Ácido sulfúrico anidro para fabricação de fertilizantes fosfatados comuns."
            ],
            "A",
            "- **Etapa 1:** As baterias de íon-lítio contêm metais de alto valor agregado e suprimento geológico concentrado, como o lítio (salmoura/espodumênio), cobalto (mineração na República Democrática do Congo) e níquel classe 1.\\n- **Etapa 2:** A reciclagem em circuito fechado recupera os precursores catódicos e o cobre com mais de $95\\%$ de eficiência, diminuindo a demanda por nova extração mineral intensiva em água e energia e evitando a contaminação de solos por metais tóxicos."
        ),
    ]

    body = frontmatter + "\n"
    for i, q in enumerate(questoes_basicas, 1):
        body += f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CNT101 | dificuldade: basico | objeto: Baterias Comerciais e Corrosao Metalica -->\n"
        body += f"### Questão {i}\n\n{q[0]}\n\n"
        for opt_letter, opt_text in zip(["A", "B", "C", "D", "E"], q[1]):
            body += f"{opt_letter}) {opt_text}\n"
        body += f"\n**Gabarito:** {q[2]}\n\n**Comentário Detalhado:** {q[3]}\n\n---\n\n"

    body += "## Nível Intermediário\n\n"
    for i, q in enumerate(questoes_intermediarias, 21):
        body += f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CNT301 | dificuldade: intermediario | objeto: Baterias Comerciais e Corrosao Metalica -->\n"
        body += f"### Questão {i}\n\n{q[0]}\n\n"
        for opt_letter, opt_text in zip(["A", "B", "C", "D", "E"], q[1]):
            body += f"{opt_letter}) {opt_text}\n"
        body += f"\n**Gabarito:** {q[2]}\n\n**Comentário Detalhado:** {q[3]}\n\n---\n\n"

    body += "## Nível Difícil\n\n"
    for i, q in enumerate(questoes_dificeis, 41):
        body += f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CNT302 | dificuldade: dificil | objeto: Baterias Comerciais e Corrosao Metalica -->\n"
        body += f"### Questão {i}\n\n{q[0]}\n\n"
        for opt_letter, opt_text in zip(["A", "B", "C", "D", "E"], q[1]):
            body += f"{opt_letter}) {opt_text}\n"
        body += f"\n**Gabarito:** {q[2]}\n\n**Comentário Detalhado:** {q[3]}\n\n---\n\n"

    referencias = """## Referências

1. ATKINS, Peter; JONES, Loretta; LAVERMAN, Leroy. *Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente*. 7. ed. Porto Alegre: Bookman, 2018.
2. BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*. Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC/SEB, 2018.
3. BROWN, Theodore L.; LEMAY, H. Eugene; BURSTEN, Bruce E.; MURPHY, Catherine J.; WOODWARD, Patrick M.; STOLTZFUS, Matthew W. *Química: A Ciência Central*. 13. ed. São Paulo: Pearson Education do Brasil, 2016.
4. FELTRE, Ricardo. *Química: Físico-Química*. v. 2, 6. ed. São Paulo: Moderna, 2004.
5. GENTIL, Vicente. *Corrosão*. 6. ed. Rio de Janeiro: LTC, 2011.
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
        
    dest_path = "content/medio/2-serie/quimica/cap-14-baterias-e-corrosao/ebooks/baterias-e-corrosao-exercicios.md"
    cmd = ["python", "validador_educamob.py", draft_file, dest_path]
    print(f"Executando validador: {' '.join(cmd)}")
    res = subprocess.run(cmd)
    if res.returncode == 0:
        print(f"Capítulo 14 homologado com sucesso em: {dest_path}")
        sys.exit(0)
    else:
        print(f"Falha na validação do Capítulo 14: código {res.returncode}")
        sys.exit(res.returncode)

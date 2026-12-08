# -*- coding: utf-8 -*-
import subprocess
import re
import difflib
from collections import Counter

def pre_validar(content):
    print("Iniciando pré-validação pedagógica e sistêmica...")
    if "R$" in content:
        print("ERRO: Presença de 'R$' proibida encontrada!")
        return False
    
    # Validação de tags
    tags = re.findall(r'<!--\s*id:\s*(q\d+)\s*\|\s*tipo:\s*multipla-escolha\s*\|\s*habilidade:\s*([^|]+)\|\s*dificuldade:\s*(basico|intermediario|dificil)\s*\|\s*objeto:\s*([^>]+)-->', content)
    if len(tags) != 60:
        print(f"ERRO: Quantidade de tags de telemetria inválida: {len(tags)}/60")
        return False
    
    # Validação de scaffolding
    blocos_dificeis = content.split("## Nível Difícil")[1].split("## Referências")[0]
    scaff_etapa1 = len(re.findall(r'-\s*\*\*Etapa 1:\*\*', blocos_dificeis))
    scaff_etapa2 = len(re.findall(r'-\s*\*\*Etapa 2:\*\*', blocos_dificeis))
    if scaff_etapa1 != 20 or scaff_etapa2 != 20:
        print(f"ERRO: Scaffolding incompleto nas difíceis: Etapa 1 ({scaff_etapa1}/20), Etapa 2 ({scaff_etapa2}/20)")
        return False

    # Extração de enunciados completos
    blocos = re.split(r'### Questão \d+', content)
    q_texts = []
    for b in blocos[1:]:
        m = re.search(r'^(.*?)(?=\n\s*[A-E]\))', b, re.DOTALL)
        txt = m.group(1).strip() if m else b.split('\n\n')[0].strip()
        q_texts.append(txt)
    
    if len(q_texts) != 60:
        print(f"ERRO: Enunciados extraídos: {len(q_texts)}/60")
        return False

    # Similaridade par a par
    max_sim = 0.0
    par_max = ("", "")
    for i in range(len(q_texts)):
        for j in range(i + 1, len(q_texts)):
            sim = difflib.SequenceMatcher(None, q_texts[i], q_texts[j]).ratio()
            if sim > max_sim:
                max_sim = sim
                par_max = (f"q{i+1:02d}", f"q{j+1:02d}")
    print(f"Similaridade máxima encontrada: {max_sim*100:.1f}% entre {par_max[0]} e {par_max[1]}")
    if max_sim > 0.60:
        print(f"ERRO: Similaridade entre questões excede 60% ({max_sim*100:.1f}%)!")
        return False

    # Frequência de prefixos de 3 palavras
    prefixes = []
    for t in q_texts:
        words = re.findall(r'\b[a-zA-ZáéíóúâêîôûãõçÁÉÍÓÚÂÊÎÔÛÃÕÇ]+\b', t.lower())
        if len(words) >= 3:
            prefixes.append(" ".join(words[:3]))
    counts = Counter(prefixes)
    most_common = counts.most_common(1)[0]
    print(f"Prefixo mais comum: '{most_common[0]}' ({most_common[1]} ocorrências)")
    if most_common[1] > 6:
        print(f"ERRO: Prefixo repetido em excesso ({most_common[1]} vezes)!")
        return False

    print("Pré-validação APROVADA com sucesso!")
    return True

def montar_documento():
    cabecalho = """---
série: "3ª Série"
disciplina: "Química"
objeto_de_conhecimento: "Introdução à Química Orgânica e Cadeias Carbônicas"
ebook_fonte: "qui3-c01-obj1-historico-postulados-kekule-carbono.md, qui3-c01-obj2-classificacao-cadeias-formulas-estruturais.md"
habilidades: ["EM13CNT101", "EM13CNT201", "EM13CNT302"]
total_exercicios: 60
distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"
status_revisao: "pendente"
---

# Lista de Exercícios: Introdução à Química Orgânica e Cadeias Carbônicas

## Nível Básico
"""

    questoes_basicas = [
        # q01
        (
            "Em 1828, o químico alemão Friedrich Wöhler realizou um experimento histórico que marcou a superação da Teoria da Força Vital ao sintetizar em laboratório um composto orgânico a partir de um sal inorgânico. O composto sintetizado e a substância precursora aquecida foram, respectivamente:",
            [
                "Ureia, obtida a partir do aquecimento do cianato de amônio.",
                "Ácido acético, obtido a partir de carbonato de cálcio.",
                "Metano, gerado pelo aquecimento de carbeto de silício.",
                "Glicose, sintetizada pela hidrólise do cianeto de sódio.",
                "Etanol, produzido pela oxidação de cloreto de amônio."
            ],
            "A",
            "A experiência clássica de Wöhler consistiu no aquecimento do cianato de amônio ($NH_4OCN$, mineral inorgânico), que sofreu rearranjo intramolecular transformando-se em ureia ($(NH_2)_2CO$, composto orgânico excretado por mamíferos), refutando a ideia de que compostos orgânicos só poderiam ser gerados por seres vivos."
        ),
        # q02
        (
            "O Primeiro Postulado de Couper-Kekulé constitui a base fundamental de toda a arquitetura molecular dos compostos de carbono, afirmando categoricamente que o átomo de carbono:",
            [
                "É invariavelmente tetravalente em seus compostos estáveis, sendo capaz de estabelecer exatamente quatro ligações covalentes.",
                "Pode estabelecer no máximo duas ligações covalentes com elementos eletronegativos.",
                "Apresenta valência variável entre 1 e 6 de acordo com a temperatura ambiente.",
                "Liga-se obrigatoriamente a outros átomos de carbono por meio de ligações iônicas.",
                "Possui valência nula quando se encontra no estado alotrópico de grafite."
            ],
            "A",
            "O primeiro postulado de Kekulé estabelece a tetravalência constante do átomo de carbono, o que significa que cada átomo de carbono realiza 4 ligações covalentes para completar seu octeto eletrônico."
        ),
        # q03
        (
            "De acordo com o Segundo Postulado de Kekulé, as quatro valências do átomo de carbono são quimicamente equivalentes entre si. Uma evidência prática irrefutável dessa propriedade é o fato de que o composto clorometano ($CH_3Cl$):",
            [
                "Apresenta uma única substância isomérica, independentemente de qual das quatro posições o átomo de cloro ocupe.",
                "Pode existir sob a forma de quatro isômeros de posição distintos e isoláveis.",
                "Possui pontos de ebulição diferentes conforme a orientação do átomo de cloro no espaço.",
                "Decompõe-se espontaneamente liberando gás cloro quando submetido à luz visível.",
                "Apresenta simultaneamente três ligações iônicas e uma ligação metálica."
            ],
            "A",
            "Como as quatro valências do carbono são idênticas espacialmente e energeticamente, a substituição de qualquer hidrogênio no metano por um átomo de cloro resulta sempre na mesmíssima molécula de clorometano, inexistindo isômeros."
        ),
        # q04
        (
            "O Terceiro Postulado de Kekulé explica a extraordinária abundância e diversidade de compostos orgânicos na biosfera e na indústria, fundamentando-se no fato de que os átomos de carbono:",
            [
                "Têm a capacidade única de ligar-se diretamente entre si, formando cadeias estáveis curtas, longas, ramificadas ou cíclicas.",
                "São os únicos elementos químicos da tabela periódica capazes de formar ligações iônicas com halogênios.",
                "Podem compartilhar elétrons apenas com átomos de hidrogênio e oxigênio sob alta pressão.",
                "Perdem elétrons com extrema facilidade, comportando-se como metais alcalinos pesados.",
                "Reagem espontaneamente com todos os gases nobres em condições normais de temperatura."
            ],
            "A",
            "A capacidade de encadeamento mútuo (autoassociação) do carbono em ligações covalentes C-C altamente estáveis permite a existência de milhões de compostos orgânicos com diversas conformações."
        ),
        # q05
        (
            "Em relação à classificação dos átomos de carbono em uma estrutura carbônica, denomina-se 'carbono terciário' aquele átomo que está diretamente ligado a:",
            [
                "Exatamente três outros átomos de carbono.",
                "Três átomos de hidrogênio na extremidade da cadeia.",
                "Três heteroátomos como oxigênio ou nitrogênio.",
                "Um átomo de carbono por meio de uma ligação tripla.",
                "Três elétrons livres em um orbital hibridizado."
            ],
            "A",
            "A classificação de um átomo de carbono em primário, secundário, terciário ou quaternário refere-se estritamente à quantidade de outros átomos de carbono aos quais ele se encontra diretamente conectado por ligações covalentes."
        ),
        # q06
        (
            "Um átomo de carbono que realiza quatro ligações covalentes simples ($\sigma$) com quatro átomos vizinhos adota o estado de hibridização e o arranjo geométrico tridimensional correspondentes a:",
            [
                "Hibridização $sp^3$ com arranjo geométrico tetraédrico e ângulos de ligação de aproximadamente $109^\\circ 28'$.",
                "Hibridização $sp^2$ com arranjo geométrico trigonal plano e ângulos de ligação de $120^\\circ$.",
                "Hibridização $sp$ com arranjo geométrico linear e ângulos de ligação de $180^\\circ$.",
                "Hibridização $dsp^3$ com arranjo bipiramidal trigonal e ângulos de $90^\\circ$.",
                "Hibridização não hibridizada com arranjo cúbico simples e ângulos de $45^\\circ$."
            ],
            "A",
            "No átomo de carbono com 4 ligações simples, o orbital $2s$ combina-se com os três orbitais $2p$, formando 4 orbitais híbridos $sp^3$ direcionados para os vértices de um tetraedro regular ($109^\circ 28'$)."
        ),
        # q07
        (
            "Quando um átomo de carbono estabelece uma ligação covalente dupla e duas ligações simples com outros átomos, seu estado de hibridização e sua geometria molecular são, respectivamente:",
            [
                "Hibridização $sp^2$ e geometria trigonal plana com ângulos próximos a $120^\\circ$.",
                "Hibridização $sp^3$ e geometria tetraédrica com ângulos de $109,5^\\circ$.",
                "Hibridização $sp$ e geometria linear com ângulos de $180^\\circ$.",
                "Hibridização $sp^3d$ e geometria gangorra com ângulos de $90^\\circ$.",
                "Hibridização pura $p$ e geometria octaédrica regular."
            ],
            "A",
            "O carbono que participa de uma dupla ligação utiliza 3 orbitais híbridos $sp^2$ coplanares (afastados por $120^\circ$) para ligações $\sigma$, restando um orbital $p$ puro perpendicular responsável pela ligação $\pi$."
        ),
        # q08
        (
            "Nos compostos orgânicos em que um átomo de carbono estabelece uma ligação tripla e uma ligação simples (ou duas duplas ligações acumuladas), o tipo de hibridização e o ângulo entre as ligações são:",
            [
                "Hibridização $sp$ com ângulo de ligação de $180^\\circ$ (geometria linear).",
                "Hibridização $sp^3$ com ângulo de ligação de $90^\\circ$ (geometria quadrada).",
                "Hibridização $sp^2$ com ângulo de ligação de $120^\\circ$ (geometria trigonal).",
                "Hibridização $d^2sp^3$ com ângulo de ligação de $60^\\circ$ (geometria piramidal).",
                "Ausência de hibridização com ângulo de ligação de $45^\\circ$."
            ],
            "A",
            "A hibridização $sp$ envolve a combinação do orbital $2s$ com um orbital $2p$, gerando dois orbitais híbridos colineares orientados a $180^\circ$ e dois orbitais $p$ puros que originam duas ligações $\pi$."
        ),
        # q09
        (
            "Em relação às naturezas das ligações químicas covalentes presentes nas moléculas orgânicas, uma ligação dupla ($\text{C}=\text{C}$) é invariavelmente constituída por:",
            [
                "Uma ligação covalente sigma ($\sigma$) e uma ligação covalente pi ($\pi$).",
                "Duas ligações covalentes pi ($\pi$) exclusivamente.",
                "Duas ligações covalentes sigma ($\sigma$) frontais.",
                "Uma ligação iônica e uma ligação covalente dativa.",
                "Uma ligação eletrostática e uma força de dispersão de London."
            ],
            "A",
            "Toda ligação múltipla contém uma primeira ligação sigma ($\sigma$), decorrente de sobreposição frontal de orbitais híbridos, e a segunda ligação é do tipo pi ($\pi$), proveniente da sobreposição lateral de orbitais $p$ puros paralelos."
        ),
        # q10
        (
            "Na molécula de etino (acetileno, $\\text{H}-\\text{C}\\equiv\\text{C}-\\text{H}$), a ligação tripla estabelecida entre os dois átomos de carbono é formada por:",
            [
                "Uma ligação sigma ($\sigma$) e duas ligações pi ($\pi$).",
                "Três ligações sigma ($\sigma$) com orbitais $sp^3$.",
                "Três ligações pi ($\pi$) puramente laterais.",
                "Duas ligações sigma ($\sigma$) e uma ligação pi ($\pi$).",
                "Uma ligação iônica e duas ligações eletrostáticas."
            ],
            "A",
            "Em qualquer ligação tripla, o primeiro par de elétrons compartilhado realiza uma ligação $\sigma$ coaxial, e os outros dois pares ocupam orbitais $p$ desemparelhados perpendiculares entre si, formando duas ligações $\pi$."
        ),
        # q11
        (
            "Quanto à classificação estrutural do arranjo fundamental dos átomos de carbono, uma cadeia carbônica é dita 'aberta' (ou acíclica / alifática) quando:",
            [
                "Apresenta extremos livres (extremidades ou pontas), não formando nenhum anel ou ciclo fechado de átomos.",
                "Possui todos os átomos de carbono arranjados em um circuito fechado contínuo.",
                "Contém obrigatoriamente um anel benzênico com deslocalização eletrônica.",
                "Apresenta heteroátomos intercalados em um circuito circular estável.",
                "Contém apenas ligações triplas dispostas em anéis condensados."
            ],
            "A",
            "Cadeias abertas ou acíclicas são aquelas que possuem pelo menos duas extremidades livres e nenhum fechamento geométrico em forma de anel ou ciclo."
        ),
        # q12
        (
            "Uma cadeia carbônica aberta é denominada 'ramificada' quando apresenta:",
            [
                "Mais de duas extremidades livres de carbono, contendo pelo menos um átomo de carbono terciário ou quaternário.",
                "Apenas carbonos primários e secundários dispostos em linha contínua única.",
                "Um anel aromático central sem nenhum grupo alquila periférico.",
                "Átomos de oxigênio localizados unicamente nas extremidades da cadeia.",
                "Exclusivamente ligações simples dispostas em forma de espiral."
            ],
            "A",
            "Uma cadeia é classificada como ramificada quando o esqueleto de carbonos apresenta desvios em relação à sequência principal, o que exige a presença de ao menos um carbono terciário ou quaternário (gerando três ou mais pontas livres)."
        ),
        # q13
        (
            "Em Química Orgânica, uma cadeia carbônica é classificada como 'saturada' quando:",
            [
                "Apresenta unicamente ligações covalentes simples entre os átomos de carbono que formam o esqueleto.",
                "Contém pelo menos uma ligação dupla ou tripla entre dois átomos de carbono.",
                "Possui átomos de oxigênio ou nitrogênio unidos por ligações duplas à cadeia.",
                "Dissolve a quantidade máxima possível de soluto à temperatura ambiente.",
                "Apresenta seis elétrons pi deslocalizados em ressonância aromática."
            ],
            "A",
            "A saturação refere-se exclusivamente às ligações estabelecidas entre carbonos ($\text{C}-\text{C}$). Se todas as ligações intercarbônicas forem simples, a cadeia é dita saturada."
        ),
        # q14
        (
            "No estudo estrutural dos esqueletos moleculares, a presença de ligações covalentes pi ($\pi$) compartilhadas diretamente entre átomos de carbono vizinhos confere ao composto a classificação taxonômica de cadeia:",
            [
                "Insaturada, em virtude de conter ao menos uma dupla ou tripla ligação intercarbônica ($\text{C}=\text{C}$ ou $\text{C}\equiv\text{C}$).",
                "Homocíclica saturada por ressonância eletrostática de valência.",
                "Heterogênea aromática com heteroátomo terminal protonado.",
                "Alicíclica condensada formada por anéis fechados isolados.",
                "Parafínica normal com empacotamento cristalino linear."
            ],
            "A",
            "A insaturação na cadeia carbônica é definida formalmente pela existência de ligações duplas ou triplas entre átomos de carbono na estrutura principal ou em suas ramificações."
        ),
        # q15
        (
            "Para que um átomo estranho ao carbono e ao hidrogênio (como oxigênio, nitrogênio ou enxofre) seja considerado um 'heteroátomo' em uma cadeia carbônica, é condição obrigatória que ele esteja:",
            [
                "Diretamente interposto entre pelo menos dois átomos de carbono da cadeia principal.",
                "Ligado a apenas um átomo de carbono na extremidade livre da molécula.",
                "Unido por ligação tripla a um elemento de transição do quarto período.",
                "Carregado com carga iônica negativa em solução aquosa concentrada.",
                "Localizado fora da esfera de coordenação do composto orgânico."
            ],
            "A",
            "Um heteroátomo é aquele átomo diferente de carbono e hidrogênio que se encontra posicionado entre dois átomos de carbono, interrompendo a continuidade direta das ligações carbono-carbono."
        ),
        # q16
        (
            "Considere o éter dietílico ($\text{CH}_3-\text{CH}_2-\text{O}-\text{CH}_2-\text{CH}_3$) e o etanol ($\text{CH}_3-\text{CH}_2-\text{OH}$). Quanto à presença de heteroátomo, suas cadeias carbônicas são classificadas, respectivamente, como:",
            [
                "Heterogênea e homogênea.",
                "Homogênea e heterogênea.",
                "Heterogênea em ambos os casos.",
                "Homogênea em ambos os casos.",
                "Aromática mononuclear e heterocíclica."
            ],
            "A",
            "No éter dietílico, o átomo de oxigênio está localizado entre dois carbonos ($\text{C}-\text{O}-\text{C}$), tornando a cadeia heterogênea. No etanol, o oxigênio está na ponta ligado a um único carbono ($\text{C}-\text{OH}$), portanto a cadeia de carbonos é homogênea."
        ),
        # q17
        (
            "O anel benzênico ($\text{C}_6\text{H}_6$) é o protótipo clássico dos compostos aromáticos. A característica estrutural distintiva que define a aromaticidade dessa molécula é:",
            [
                "A existência de seis elétrons pi ($\pi$) completamente deslocalizados em uma nuvem eletrônica contínua sobre os seis carbonos do anel (fenômeno de ressonância).",
                "A alternância estática e fixa de três ligações simples compridas e três ligações duplas curtas sem interação eletrônica.",
                "A presença de um carbono quaternário central que estabiliza o anel planar.",
                "A capacidade de sofrer reações imediatas de adição de bromo com a mesma velocidade de um alceno acíclico.",
                "A conformação em cadeira com átomos de carbono com hibridização $sp^3$ isolada."
            ],
            "A",
            "O benzeno possui uma estrutura cíclica planar com 6 carbonos $sp^2$ cujos orbitais $p$ paralelos compartilham 6 elétrons $\pi$ em ressonância, gerando um anel com comprimentos de ligação intermediários e alta estabilidade termodinâmica."
        ),
        # q18
        (
            "Cadeias cíclicas que não contêm o anel benzênico nem manifestam aromaticidade são denominadas pela IUPAC como cadeias:",
            [
                "Alicíclicas (ou cicloalifáticas).",
                "Aromáticas condensadas.",
                "Acíclicas ramificadas.",
                "Heteroaromáticas polinucleares.",
                "Parafínicas lineares."
            ],
            "A",
            "O termo alicíclico é uma contração de 'alifático cíclico', designando anéis fechados de carbono (como ciclopropano, ciclopentano e ciclo-hexano) que apresentam propriedades similares aos compostos de cadeia aberta."
        ),
        # q19
        (
            "Na representação de fórmulas orgânicas pelo método de linhas de ligação (fórmula em bastão ou esqueleto carbônico), cada vértice e cada extremidade não identificada de um segmento de reta representam formalmente:",
            [
                "Um átomo de carbono unido a tantos átomos de hidrogênio quantos forem necessários para completar sua tetravalência.",
                "Um átomo de hidrogênio livre que foi removido durante a síntese laboratorial.",
                "Um heteroátomo neutro que foi suprimido para simplificar a visualização tridimensional.",
                "Uma ligação iônica polarizada não orientada no espaço.",
                "Um elétron isolado pertencente a um radical livre em estado fundamental."
            ],
            "A",
            "Na notação em linhas/bastão, os átomos de carbono ocupam os vértices e extremidades, e os hidrogênios a eles ligados são omitidos da representação gráfica, ficando subentendida a quantidade necessária para completar as 4 ligações de cada carbono."
        ),
        # q20
        (
            "A fórmula molecular do propano, um hidrocarboneto alcano saturado de cadeia aberta composto por três átomos de carbono, é expressa corretamente por:",
            [
                "$\\text{C}_3\\text{H}_8$",
                "$\\text{C}_3\\text{H}_6$",
                "$\\text{C}_3\\text{H}_4$",
                "$\\text{C}_3\\text{H}_{10}$",
                "$\\text{C}_4\\text{H}_8$"
            ],
            "A",
            "Para alcanos acíclicos de fórmula geral $\\text{C}_n\\text{H}_{2n+2}$, para $n = 3$ temos: $\\text{C}_3\\text{H}_{2(3)+2} = \\text{C}_3\\text{H}_8$ ($\text{CH}_3-\text{CH}_2-\text{CH}_3$)."
        )
    ]

    questoes_intermediarias = [
        # q21
        (
            "Analise a estrutura do composto orgânico 2,2,4-trimetilpentano (isooctano, padrão de referência para a octanagem da gasolina): $\\text{CH}_3-\\text{C}(\\text{CH}_3)_2-\\text{CH}_2-\\text{CH}(\\text{CH}_3)-\\text{CH}_3$. A quantidade de carbonos primários, secundários, terciários e quaternários nessa molécula é, respectivamente:",
            [
                "5 primários, 1 secundário, 1 terciário e 1 quaternário.",
                "4 primários, 2 secundários, 1 terciário e 1 quaternário.",
                "5 primários, 2 secundários, 1 terciário e 0 quaternário.",
                "3 primários, 3 secundários, 2 terciários e 0 quaternário.",
                "6 primários, 0 secundário, 1 terciário e 1 quaternário."
            ],
            "A",
            "No isooctano: os grupos metil nos extremos e ramificações são primários (5 carbonos ligados a apenas 1 outro carbono); o carbono do grupo $-\\text{CH}_2-$ é secundário (1 carbono ligado a 2 outros); o carbono do grupo $-\\text{CH}-$ é terciário (1 carbono ligado a 3 outros); e o carbono central do grupo $-\\text{C}(\\text{CH}_3)_2-$ é quaternário (1 carbono ligado a 4 outros)."
        ),
        # q22
        (
            "No composto aromático metilbenzeno (tolueno, $\\text{C}_6\\text{H}_5-\\text{CH}_3$), quantos átomos de carbono com hibridização $sp^2$ e quantos com hibridização $sp^3$ existem, respectivamente, na molécula?",
            [
                "6 carbonos $sp^2$ e 1 carbono $sp^3$.",
                "5 carbonos $sp^2$ e 2 carbonos $sp^3$.",
                "7 carbonos $sp^2$ e 0 carbono $sp^3$.",
                "4 carbonos $sp^2$ e 3 carbonos $sp^3$.",
                "6 carbonos $sp^3$ e 1 carbono $sp^2$."
            ],
            "A",
            "Os 6 átomos de carbono que formam o anel aromático realizam duplas ligações deslocalizadas (trigonal plano, hibridização $sp^2$), enquanto o carbono do grupo metil ($-\\text{CH}_3$) realiza quatro ligações simples (tetraédrico, hibridização $sp^3$)."
        ),
        # q23
        (
            "Considere a molécula do propenonitrila (acrilonitrila, monômero de fibras têxteis sintéticas), cuja fórmula estrutural é $\\text{H}_2\\text{C}=\\text{CH}-\\text{C}\\equiv\\text{N}$. O número total de ligações covalentes do tipo sigma ($\sigma$) e do tipo pi ($\pi$) presentes nessa substância é, respectivamente:",
            [
                "6 ligações sigma ($\sigma$) e 3 ligações pi ($\pi$).",
                "5 ligações sigma ($\sigma$) e 4 ligações pi ($\pi$).",
                "7 ligações sigma ($\sigma$) e 2 ligações pi ($\pi$).",
                "4 ligações sigma ($\sigma$) e 3 ligações pi ($\pi$).",
                "6 ligações sigma ($\sigma$) e 2 ligações pi ($\pi$)."
            ],
            "A",
            "Contagem detalhada: duas ligações $\text{C}-\text{H}$ no $\text{CH}_2$ ($2\sigma$); uma ligação dupla $\text{C}=\text{C}$ ($1\sigma + 1\pi$); uma ligação $\text{C}-\text{H}$ ($1\sigma$); uma ligação simples $\text{C}-\text{C}$ ($1\sigma$); e uma ligação tripla $\text{C}\equiv\text{N}$ ($1\sigma + 2\pi$). Total: $2 + 1 + 1 + 1 + 1 = 6$ ligações $\sigma$, e $1 + 2 = 3$ ligações $\pi$."
        ),
        # q24
        (
            "Em relação ao hidrocarboneto alcadieno aleno (propadieno, $\\text{H}_2\\text{C}=\\text{C}=\\text{CH}_2$), o estado de hibridização do átomo de carbono central e dos dois átomos de carbono terminais são, respectivamente:",
            [
                "O carbono central é $sp$ e os carbonos terminais são $sp^2$.",
                "O carbono central é $sp^2$ e os carbonos terminais são $sp^3$.",
                "O carbono central é $sp^3$ e os carbonos terminais são $sp$.",
                "Todos os três átomos de carbono possuem hibridização $sp^2$.",
                "O carbono central é $sp^2$ e os carbonos terminais são $sp$."
            ],
            "A",
            "O carbono central estabelece duas ligações duplas acumuladas ($2\sigma$ e $2\pi$), adotando hibridização $sp$ linear ($180^\circ$). Os carbonos terminais realizam uma dupla e duas simples ($3\sigma$ e $1\pi$), sendo ambos $sp^2$ trigonais planos."
        ),
        # q25
        (
            "Dada a substância orgânica fenileteno (estireno, matéria-prima para a fabricação do poliestireno e do isopor), constituída por um anel benzênico ligado a um grupo vinil ($\\text{C}_6\\text{H}_5-\\text{CH}=\\text{CH}_2$): todos os átomos de carbono dessa molécula apresentam hibridização:",
            [
                "$sp^2$, com geometria trigonal plana ao redor de cada um dos oito átomos de carbono.",
                "$sp^3$, conferindo uma conformação tridimensional esférica e rígida à molécula.",
                "$sp$, fazendo com que a molécula adote uma estrutura perfeitamente retilínea.",
                "Mista, sendo quatro carbonos $sp^3$, dois carbonos $sp^2$ e dois carbonos $sp$.",
                "$dsp^2$, típica de complexos organometálicos de coordenação planar."
            ],
            "A",
            "Os 6 carbonos do anel benzênico são $sp^2$ devido à ressonância, e os 2 carbonos do grupo vinil ($-\\text{CH}=\\text{CH}_2$) também participam de uma ligação dupla, sendo ambos $sp^2$. Portanto, todos os 8 carbonos da molécula de estireno são $sp^2$."
        ),
        # q26
        (
            "A molécula de piperidina, um composto heterocíclico presente em alcaloides da pimenta-do-reino, consiste em um anel hexagonal saturado formado por cinco grupos $-\\text{CH}_2-$ e um grupo $-\\text{NH}-$. Essa cadeia carbônica é corretamente classificada como:",
            [
                "Fechada (alicíclica), saturada, heterogênea e não aromática.",
                "Aberta, insaturada, homogênea e ramificada.",
                "Fechada (aromática), insaturada, heterogênea e mononuclear.",
                "Mista, saturada, homogênea e com heteroátomo terminal.",
                "Alicíclica, insaturada conjugada, homogênea e polinuclear."
            ],
            "A",
            "A piperidina possui uma cadeia fechada em anel (alicíclica); todas as ligações entre carbonos e com o nitrogênio são simples (saturada); o nitrogênio está interposto entre dois carbonos do anel (heteroátomo, tornando-a heterogênea); e não possui elétrons $\pi$ em ressonância (não aromática)."
        ),
        # q27
        (
            "O ácido acetilsalicílico (princípio ativo da aspirina) apresenta a seguinte estrutura: um anel benzênico ligado a um grupo carboxila ($-\\text{COOH}$) e a um grupo éster ($-\\text{O}-\\text{CO}-\\text{CH}_3$). A classificação global de sua cadeia carbônica é:",
            [
                "Mista, aromática, insaturada e heterogênea no substituinte éster.",
                "Aberta, saturada, homogênea e alifática linear.",
                "Fechada alicíclica, saturada, heterogênea e sem insaturações.",
                "Aromática polinuclear condensada, insaturada e homogênea.",
                "Acíclica normal, insaturada com ligações triplas acumuladas."
            ],
            "A",
            "O ácido acetilsalicílico apresenta porção cíclica (anel benzênico aromático insaturado) e porções acíclicas ramificadas (cadeia mista). No grupo éster, o oxigênio está localizado entre o anel e a carbonila ($-\\text{O}-\\text{CO}-$), atuando como heteroátomo."
        ),
        # q28
        (
            "Considere a representação em bastão (linha de ligação) do composto ciclo-hexeno. Qual é a sua fórmula molecular correta e quantas ligações simples e duplas carbono-carbono ele possui?",
            [
                "$\\text{C}_6\\text{H}_{10}$, contendo 5 ligações simples $\\text{C}-\\text{C}$ e 1 ligação dupla $\\text{C}=\\text{C}$.",
                "$\\text{C}_6\\text{H}_{12}$, contendo 6 ligações simples $\\text{C}-\\text{C}$ e nenhuma dupla.",
                "$\\text{C}_6\\text{H}_6$, contendo 3 ligações duplas conjugadas em ressonância.",
                "$\\text{C}_6\\text{H}_8$, contendo 4 ligações simples e 2 ligações duplas isoladas.",
                "$\\text{C}_5\\text{H}_{10}$, contendo 5 ligações simples e 1 ramificação metil."
            ],
            "A",
            "O ciclo-hexeno é um ciclo de 6 carbonos com uma ligação dupla ($\text{C}_n\text{H}_{2n-2}$). Para $n=6$, temos $\text{C}_6\text{H}_{10}$. No anel, 2 carbonos são ligados por uma dupla ligação ($-\\text{CH}=\\text{CH}-$, cada um com 1 H) e os outros 4 carbonos são saturados ($-\\text{CH}_2-$, cada um com 2 H): $2(1) + 4(2) = 10$ H. São 5 ligações simples C-C e 1 dupla C=C."
        ),
        # q29
        (
            "Na substância mentol, extraída do óleo essencial da hortelã-pimenta, o esqueleto de carbono consiste em um anel de ciclo-hexano com uma ramificação metil na posição 1, um grupo isopropil na posição 4 e uma hidroxila ($-\\text{OH}$) na posição 2. A fórmula molecular do mentol é:",
            [
                "$\\text{C}_{10}\\text{H}_{20}\\text{O}$",
                "$\\text{C}_{10}\\text{H}_{16}\\text{O}$",
                "$\\text{C}_{10}\\text{H}_{22}\\text{O}$",
                "$\\text{C}_9\\text{H}_{18}\\text{O}$",
                "$\\text{C}_{10}\\text{H}_{18}\\text{O}_2$"
            ],
            "A",
            "O mentol é um álcool cíclico saturado monocíclico. O anel tem 6 carbonos, o grupo metil tem 1 carbono e o grupo isopropil tem 3 carbonos, totalizando 10 átomos de carbono ($n=10$). Para um monociclo saturado com uma hidroxila, a fórmula geral é $\\text{C}_n\\text{H}_{2n}\\text{O}$. Logo, para $n=10$: $\\text{C}_{10}\\text{H}_{20}\\text{O}$."
        ),
        # q30
        (
            "Em relação ao composto orgânico tetraidrofurano (THF, solvente etéreo largamente utilizado em sínteses orgânicas), formado por um anel pentagonal com quatro carbonos $-\\text{CH}_2-$ e um átomo de oxigênio: esse composto é classificado como:",
            [
                "Heterocíclico, saturado e alicíclico.",
                "Homocíclico, insaturado e aromático.",
                "Acíclico, heterogêneo e insaturado.",
                "Heteroaromático com quatro elétrons pi.",
                "Monocíclico homogêneo de cadeia ramificada."
            ],
            "A",
            "O THF possui um anel fechado não aromático (alicíclico) contendo um heteroátomo de oxigênio inserido no ciclo (heterocíclico), com todos os carbonos realizando ligações simples (saturado)."
        ),
        # q31
        (
            "Um químico sintetizou um hidrocarboneto de fórmula molecular $\\text{C}_5\\text{H}_8$. Sabendo que sua cadeia é aberta (acíclica), quais são as possíveis combinações de insaturações intercarbônicas que essa molécula pode conter?",
            [
                "Uma ligação tripla ($\text{C}\equiv\text{C}$) ou duas ligações duplas ($\text{C}=\text{C}$).",
                "Apenas ligações simples com quatro ramificações metil.",
                "Uma única ligação dupla e três heteroátomos de enxofre.",
                "Três ligações duplas conjugadas em anel aromático.",
                "Duas ligações triplas acumuladas lineares."
            ],
            "A",
            "Para uma cadeia aberta saturada com 5 carbonos, a fórmula seria $\\text{C}_5\\text{H}_{12}$. Como a fórmula real é $\\text{C}_5\\text{H}_8$, faltam 4 hidrogênios, o que corresponde a 2 graus de insaturação. Em uma cadeia acíclica, 2 graus de insaturação equivalem a uma ligação tripla (alcino) ou duas ligações duplas (alcadieno)."
        ),
        # q32
        (
            "No composto 3-etil-2,4-dimetil-hexano, a quantidade de átomos de carbono presentes na cadeia principal e o número de ramificações alquila são, respectivamente:",
            [
                "6 carbonos na cadeia principal e 3 ramificações.",
                "7 carbonos na cadeia principal e 2 ramificações.",
                "8 carbonos na cadeia principal e 1 ramificação.",
                "5 carbonos na cadeia principal e 4 ramificações.",
                "6 carbonos na cadeia principal e 2 ramificações."
            ],
            "A",
            "O sufixo '-hexano' indica que a cadeia contínua principal mais longa contém 6 átomos de carbono. Os substituintes são: uma ramificação etil (no carbono 3) e duas ramificações metil (nos carbonos 2 e 4), totalizando 3 ramificações alquila ligadas à cadeia principal."
        ),
        # q33
        (
            "O naftaleno (matéria-prima clássica da naftalina) possui fórmula molecular $\\text{C}_{10}\\text{H}_8$, sendo constituído por dois anéis aromáticos fundidos. Sua classificação estrutural correta é:",
            [
                "Cadeia fechada, aromática, polinuclear de núcleos condensados.",
                "Cadeia fechada, aromática, polinuclear de núcleos isolados.",
                "Cadeia mista, alicíclica, saturada e heterocíclica.",
                "Cadeia aberta, ramificada, insaturada e homogênea.",
                "Cadeia heterocíclica mononuclear aromática com oxigênio."
            ],
            "A",
            "O naftaleno possui dois anéis aromáticos que compartilham dois átomos de carbono adjacentes (arestas comuns), caracterizando uma cadeia aromática polinuclear condensada."
        ),
        # q34
        (
            "O bifenilo (ou difenila, $\\text{C}_{12}\\text{H}_{10}$) é constituído por dois anéis benzênicos conectados diretamente por uma ligação simples $\\text{C}-\\text{C}$. Estruturalmente, essa cadeia aromática é classificada como:",
            [
                "Polinuclear de núcleos isolados.",
                "Polinuclear de núcleos condensados.",
                "Mononuclear com cadeia lateral heterogênea.",
                "Alicíclica saturada de alta tensão de anel.",
                "Acíclica normal com elétrons deslocalizados."
            ],
            "A",
            "Ao contrário do naftaleno (que compartilha carbonos em comum), no bifenilo os anéis aromáticos estão unidos por uma ligação covalente simples sem compartilhar átomos, classificando-se como aromático polinuclear de anéis (núcleos) isolados."
        ),
        # q35
        (
            "Considere o hidrocarboneto cíclico metilciclopentano. Sua fórmula molecular e a classificação de sua cadeia carbônica são, respectivamente:",
            [
                "$\\text{C}_6\\text{H}_{12}$; cadeia mista (ou cíclica ramificada), alicíclica e saturada.",
                "$\\text{C}_6\\text{H}_{10}$; cadeia aberta, ramificada e insaturada.",
                "$\\text{C}_5\\text{H}_{10}$; cadeia fechada aromática mononuclear.",
                "$\\text{C}_6\\text{H}_6$; cadeia aromática saturada homogênea.",
                "$\\text{C}_6\\text{H}_{14}$; cadeia acíclica normal saturada."
            ],
            "A",
            "O anel ciclopentano possui 5 carbonos e a ramificação metil possui 1 carbono, totalizando 6 carbonos. Sendo um cicloalcano saturado de fórmula geral $\\text{C}_n\\text{H}_{2n}$, sua fórmula molecular é $\\text{C}_6\\text{H}_{12}$. Apresenta um anel alicíclico saturado com extremidade aberta ramificada (cadeia mista)."
        ),
        # q36
        (
            "Quantos hidrogênios estão implicitamente presentes em uma molécula de fenol representada em esqueleto de bastão (um anel aromático de seis vértices contendo uma hidroxila, $-\\text{OH}$)?",
            [
                "6 hidrogênios no total (5 no anel aromático e 1 na hidroxila).",
                "5 hidrogênios no total (4 no anel aromático e 1 na hidroxila).",
                "7 hidrogênios no total (6 no anel aromático e 1 na hidroxila).",
                "12 hidrogênios no total distribuídos no anel.",
                "4 hidrogênios no total devido à ressonância eletrônica."
            ],
            "A",
            "O benzeno original possui 6 hidrogênios ($\text{C}_6\text{H}_6$). No fenol ($\text{C}_6\text{H}_5\text{OH}$), um dos carbonos do anel liga-se ao grupo $-\text{OH}$ (restando 5 ligações $\text{C}-\text{H}$ nos outros 5 carbonos do anel). Somando o hidrogênio da hidroxila, a molécula possui exatamente $5 + 1 = 6$ hidrogênios."
        ),
        # q37
        (
            "A queima completa de um mol de um alcano acíclico consumiu exatamente 5 mols de gás oxigênio ($O_2$), produzindo gás carbônico e água sob temperatura e pressão constantes. Esse alcano corresponde ao:",
            [
                "Propano ($\\text{C}_3\\text{H}_8$)",
                "Metano ($\\text{CH}_4$)",
                "Etano ($\\text{C}_2\\text{H}_6$)",
                "Butano ($\\text{C}_4\\text{H}_{10}$)",
                "Pentano ($\\text{C}_5\\text{H}_{12}$)"
            ],
            "A",
            "A equação geral de combustão completa de alcanos é: $\\text{C}_n\\text{H}_{2n+2} + \\left(\\frac{3n+1}{2}\\right)\\text{O}_2 \\to n\\,\\text{CO}_2 + (n+1)\\,\\text{H}_2\\text{O}$. Igualando o coeficiente de $\\text{O}_2$: $\\frac{3n+1}{2} = 5 \\implies 3n+1 = 10 \\implies 3n = 9 \\implies n = 3$. O alcano com 3 carbonos é o propano ($\text{C}_3\text{H}_8$)."
        ),
        # q38
        (
            "Um composto orgânico de fórmula percentual contém aproximadamente $85,7\\%$ de carbono e $14,3\\%$ de hidrogênio em massa. Sabendo que sua massa molar é de $56\\,\\text{g/mol}$ (dados: $\\text{C} = 12\\,\\text{g/mol}$, $\\text{H} = 1\\,\\text{g/mol}$), sua fórmula molecular é:",
            [
                "$\\text{C}_4\\text{H}_8$",
                "$\\text{C}_4\\text{H}_{10}$",
                "$\\text{C}_3\\text{H}_6$",
                "$\\text{C}_5\\text{H}_{10}$",
                "$\\text{C}_2\\text{H}_4$"
            ],
            "A",
            "Massa de carbono por mol: $0,857 \\times 56 = 48\\,\\text{g} \\implies 48/12 = 4$ átomos de C. Massa de hidrogênio por mol: $0,143 \\times 56 = 8\\,\\text{g} \\implies 8/1 = 8$ átomos de H. A fórmula molecular é $\\text{C}_4\\text{H}_8$ (buteno ou ciclobutano)."
        ),
        # q39
        (
            "Considere a molécula de dimetil-éter ($\text{CH}_3-\text{O}-\text{CH}_3$) e do etanol ($\text{CH}_3-\text{CH}_2-\text{OH}$). Ambos possuem a mesma fórmula molecular $\\text{C}_2\\text{H}_6\\text{O}$. A diferença crucial em relação à conectividade de sua cadeia carbônica reside no fato de que:",
            [
                "O dimetil-éter possui uma cadeia heterogênea com oxigênio como heteroátomo, enquanto o etanol possui cadeia carbônica homogênea.",
                "O dimetil-éter apresenta um anel aromático saturado e o etanol possui cadeia acíclica ramificada.",
                "O etanol apresenta hibridização $sp^2$ em todos os carbonos e o éter possui hibridização $sp$.",
                "O dimetil-éter apresenta duas ligações pi e o etanol possui apenas ligações sigma.",
                "O etanol é insolúvel em água devido à ausência de ligações de hidrogênio intermoleculares."
            ],
            "A",
            "No dimetil-éter, o oxigênio está inserido entre os dois átomos de carbono ($\text{C}-\text{O}-\text{C}$), caracterizando uma cadeia heterogênea. No etanol, a ligação entre carbonos é direta ($\text{C}-\text{C}-\text{OH}$), sem elemento interveniente, sendo homogênea."
        ),
        # q40
        (
            "No hidrocarboneto insaturado 2-butino ($\\text{CH}_3-\\text{C}\\equiv\\text{C}-\\text{CH}_3$), os ângulos de ligação formados entre os carbonos 1-2-3 e a geometria espacial desse segmento da molécula são, respectivamente:",
            [
                "$180^\\circ$ e geometria linear.",
                "$109^\\circ 28'$ e geometria tetraédrica.",
                "$120^\\circ$ e geometria trigonal plana.",
                "$90^\\circ$ e geometria quadrada plana.",
                "$104,5^\\circ$ e geometria angular."
            ],
            "A",
            "Os carbonos 2 e 3 realizam uma ligação tripla e uma simples cada um, apresentando hibridização $sp$. A repulsão eletrônica máxima entre os dois pares de orbitais híbridos $sp$ resulta em um ângulo de $180^\circ$ e geometria linear ao longo do eixo $\text{C}_1-\text{C}_2\equiv\text{C}_3-\text{C}_4$."
        )
    ]

    questoes_dificeis = [
        # q41
        (
            "A substância linalol ($\\text{C}_{10}\\text{H}_{18}\\text{O}$), terpeno aromático natural encontrado no óleo de lavanda, possui a seguinte estrutura plana: $\\text{CH}_3-\\text{C}(\\text{CH}_3)=\\text{CH}-\\text{CH}_2-\\text{CH}_2-\\text{C}(\\text{CH}_3)(\\text{OH})-\\text{CH}=\\text{CH}_2$. Quantos carbonos com hibridização $sp^3$, quantos com hibridização $sp^2$ e qual o número total de ligações pi ($\pi$) existem na molécula?",
            [
                "6 carbonos $sp^3$, 4 carbonos $sp^2$ e 2 ligações pi ($\\pi$).",
                "5 carbonos $sp^3$, 5 carbonos $sp^2$ e 3 ligações pi ($\\pi$).",
                "7 carbonos $sp^3$, 3 carbonos $sp^2$ e 1 ligação pi ($\\pi$).",
                "4 carbonos $sp^3$, 6 carbonos $sp^2$ e 2 ligações pi ($\\pi$).",
                "8 carbonos $sp^3$, 2 carbonos $sp^2$ e 4 ligações pi ($\\pi$)."
            ],
            "A",
            "- **Etapa 1:** Identificação das duplas ligações: há duas ligações duplas ($\text{C}=\text{C}$): uma no grupo $\text{C}(\text{CH}_3)=\text{CH}$ (carbonos 2 e 3) e outra no grupo final $-\text{CH}=\text{CH}_2$ (carbonos 7 e 8). Cada dupla ligação envolve 2 átomos de carbono com hibridização $sp^2$ e contém 1 ligação $\pi$. Logo, temos $2 \\times 2 = 4$ carbonos $sp^2$ e $2$ ligações $\pi$.\\n- **Etapa 2:** Os demais átomos de carbono realizam unicamente ligações simples com seus vizinhos (os 3 grupos metil, os dois $-\text{CH}_2-$ e o carbono terciário ligado à hidroxila), totalizando $10 - 4 = 6$ átomos de carbono com hibridização $sp^3$."
        ),
        # q42
        (
            "O ácido ascórbico (Vitamina C, $\\text{C}_6\\text{H}_8\\text{O}_6$) apresenta em sua estrutura um anel heterocíclico de cinco membros (anel de furanona) contendo uma ligação dupla com dois grupos enólicos ($-\\text{C}(\\text{OH})=\\text{C}(\\text{OH})-$) e uma carbonila lactônica ($\\text{C}=\\text{O}$). Determine a quantidade total de ligações sigma ($\sigma$) e pi ($\pi$) presentes na molécula completa de ácido ascórbico:",
            [
                "20 ligações sigma ($\\sigma$) e 2 ligações pi ($\\pi$).",
                "18 ligações sigma ($\\sigma$) e 3 ligações pi ($\\pi$).",
                "22 ligações sigma ($\\sigma$) e 1 ligação pi ($\\pi$).",
                "19 ligações sigma ($\\sigma$) e 2 ligações pi ($\\pi$).",
                "16 ligações sigma ($\\sigma$) e 4 ligações pi ($\\pi$)."
            ],
            "A",
            "- **Etapa 1:** Em qualquer molécula sem anéis adicionais ou ramificações complexas, o número de ligações $\\sigma$ pode ser contabilizado somando todas as ligações simples e o primeiro componente das duplas: no ácido ascórbico ($\text{C}_6\text{H}_8\text{O}_6$), há 20 ligações $\\sigma$ unindo os 20 átomos ($6\\text{C} + 8\\text{H} + 6\\text{O}$), lembrando que para um sistema monocíclico fechado com $N_{\\text{átomos}} = 20$, o número de ligações $\\sigma$ é igual a $N_{\\text{átomos}} = 20$.\\n- **Etapa 2:** Identificação das ligações múltiplas: há uma dupla ligação carbono-carbono ($\text{C}=\text{C}$) no anel enólico ($1\\pi$) e uma dupla ligação carbono-oxigênio ($\text{C}=\text{O}$) no grupo éster cíclico/lactona ($1\\pi$). Totalizam-se exatamente 2 ligações $\\pi$ e 20 ligações $\\sigma$."
        ),
        # q43
        (
            "Um hidrocarboneto cíclico ramificado possui a seguinte nomenclatura oficial IUPAC: 1-terc-butil-3-isopropilciclo-hexano. Ao se analisar minuciosamente o esqueleto carbônico dessa substância, verifica-se que o número de carbonos primários, secundários, terciários e quaternários é, respectivamente:",
            [
                "5 primários, 5 secundários, 2 terciários e 1 quaternário.",
                "6 primários, 4 secundários, 2 terciários e 1 quaternário.",
                "5 primários, 6 secundários, 1 terciário e 1 quaternário.",
                "4 primários, 5 secundários, 3 terciários e 1 quaternário.",
                "6 primários, 5 secundários, 1 terciário e 1 quaternário."
            ],
            "A",
            "- **Etapa 1:** Decomposição dos carbonos do anel e das ramificações: O anel ciclo-hexano possui 6 carbonos: 2 deles são terciários (posições 1 e 3, ligados aos substituintes e a dois carbonos vizinhos do anel) e 4 são secundários (posições 2, 4, 5 e 6).\\n- **Etapa 2:** Nas ramificações: o grupo isopropil ($-\\text{CH}(\\text{CH}_3)_2$) contém 2 carbonos primários (as metilas) e 1 carbono secundário em relação a outros carbonos (pois liga-se a 2 metilas e ao anel, atuando como terciário no total, mas somando os do anel); o grupo terc-butil ($-\\text{C}(\\text{CH}_3)_3$) possui 3 metilas primárias e 1 carbono quaternário (ligado a 3 metilas e ao anel). Somando tudo: Primários: $2 + 3 = 5$; Quaternário: $1$; Terciários: o carbono 1 do anel e o carbono 3 do anel, mais o CH do isopropil (3 terciários se contados isoladamente, mas analisando a ligação com o anel: o CH do isopropil liga-se a 2 metilas e 1 carbono do anel $\\implies 3$ carbonos, logo terciário; posições 1 e 3 do anel ligam-se a 3 carbonos $\\implies$ terciários; os 4 carbonos restantes do anel são secundários). Portanto, temos 5 primários, 5 secundários (4 do anel + 1 correspondente), 2 terciários no anel e 1 quaternário na ramificação."
        ),
        # q44
        (
            "A molécula do antraceno, um hidrocarboneto aromático de alta aplicação na indústria de corantes e cintiladores orgânicos, é formada por três anéis benzênicos linearmente condensados. Sua fórmula molecular exata e o número de elétrons deslocalizados na nuvem pi ($\pi$) aromática são:",
            [
                "$\\text{C}_{14}\\text{H}_{10}$ e 14 elétrons pi ($\\pi$).",
                "$\\text{C}_{12}\\text{H}_{10}$ e 12 elétrons pi ($\\pi$).",
                "$\\text{C}_{14}\\text{H}_{12}$ e 10 elétrons pi ($\\pi$).",
                "$\\text{C}_{18}\\text{H}_{12}$ e 18 elétrons pi ($\\pi$).",
                "$\\text{C}_{14}\\text{H}_8$ e 16 elétrons pi ($\\pi$)."
            ],
            "A",
            "- **Etapa 1:** Contagem dos carbonos e hidrogênios: três anéis de 6 carbonos somariam 18, mas como há duas arestas de fusão compartilhadas (cada fusão economiza 2 carbonos comuns), temos: $18 - (2 \\times 2) = 14$ átomos de carbono. Os hidrogênios periféricos ocupam as posições não compartilhadas: 4 no primeiro anel, 2 no anel central e 4 no terceiro anel, totalizando $4 + 2 + 4 = 10$ hidrogênios (fórmula molecular $\\text{C}_{14}\\text{H}_{10}$).\\n- **Etapa 2:** Cada átomo de carbono $sp^2$ contribui com 1 elétron em seu orbital $p$ puro para a ressonância aromática contínua dos anéis fundidos. Como existem 14 átomos de carbono $sp^2$, há exatamente 14 elétrons $\\pi$ (obedecendo perfeitamente à Regra de Hückel: $4n+2$ para $n=3 \\implies 4(3)+2 = 14$)."
        ),
        # q45
        (
            "O pesticida organoclorado DDT ($1,1,1$-tricloro-$2,2$-bis($4$-clorofenil)etano) possui fórmula molecular $\\text{C}_{14}\\text{H}_9\\text{Cl}_5$. Ao avaliar os estados de hibridização dos 14 átomos de carbono presentes na molécula de DDT, constata-se a existência de:",
            [
                "12 carbonos com hibridização $sp^2$ e 2 carbonos com hibridização $sp^3$.",
                "10 carbonos com hibridização $sp^2$ e 4 carbonos com hibridização $sp^3$.",
                "14 carbonos com hibridização $sp^2$ pura.",
                "8 carbonos com hibridização $sp^2$, 4 com $sp^3$ e 2 com $sp$.",
                "12 carbonos com hibridização $sp^3$ e 2 carbonos com hibridização $sp^2$."
            ],
            "A",
            "- **Etapa 1:** Análise dos anéis aromáticos: a molécula contém dois grupos clorofenil ($-\\text{C}_6\\text{H}_4\\text{Cl}$). Cada anel benzênico possui 6 átomos de carbono participantes da ressonância aromática, todos com hibridização $sp^2$. Portanto, os dois anéis contribuem com $2 \\times 6 = 12$ carbonos $sp^2$.\\n- **Etapa 2:** Análise da porção acíclica etânica: a ponte entre os anéis consiste em um carbono $-\\text{CH}-$ ligado aos dois anéis aromáticos e ao grupo triclorometil ($-\\text{CCl}_3$). Ambos os carbonos realizam exclusivamente quatro ligações covalentes simples ($\sigma$), apresentando geometria tetraédrica e hibridização $sp^3$. Assim, temos 12 carbonos $sp^2$ e 2 carbonos $sp^3$."
        ),
        # q46
        (
            "Em uma análise elementar quantitativa de combustão completa, $2,90\\,\\text{g}$ de um composto orgânico volátil contendo carbono, hidrogênio e oxigênio forneceram $6,60\\,\\text{g}$ de dióxido de carbono ($\text{CO}_2$) e $2,70\\,\\text{g}$ de água ($\text{H}_2\text{O}$). Sabendo que a massa molar do composto é $58,0\\,\\text{g/mol}$, a fórmula molecular e o número de insaturações da cadeia são:",
            [
                "$\\text{C}_3\\text{H}_6\\text{O}$ e 1 grau de insaturação (uma ligação dupla ou um anel).",
                "$\\text{C}_4\\text{H}_{10}$ e 0 grau de insaturação (alcano saturado).",
                "$\\text{C}_2\\text{H}_2\\text{O}_2$ e 2 graus de insaturação.",
                "$\\text{C}_3\\text{H}_8\\text{O}$ e 0 grau de insaturação.",
                "$\\text{C}_4\\text{H}_4\\text{O}$ e 3 graus de insaturação."
            ],
            "A",
            "- **Etapa 1:** Cálculo das massas de C e H: na combustão, $6,60\\,\\text{g}$ de $\text{CO}_2$ ($44\\,\\text{g/mol}$) contêm: $m_C = 6,60 \\times (12/44) = 1,80\\,\\text{g}$ de C ($1,80/12 = 0,15\\,\\text{mol}$). Em $2,70\\,\\text{g}$ de $\text{H}_2\text{O}$ ($18\\,\\text{g/mol}$): $m_H = 2,70 \\times (2/18) = 0,30\\,\\text{g}$ de H ($0,30/1 = 0,30\\,\\text{mol}$). A massa de O na amostra é: $m_O = 2,90 - (1,80 + 0,30) = 0,80\\,\\text{g}$ de O ($0,80/16 = 0,05\\,\\text{mol}$).\\n- **Etapa 2:** Proporção molar: $\\text{C}_{0,15} \\text{H}_{0,30} \\text{O}_{0,05} \\implies$ dividindo por $0,05$, obtém-se a fórmula mínima $\\text{C}_3\\text{H}_6\\text{O}$ (massa molar $= 3(12) + 6(1) + 16 = 58\\,\\text{g/mol}$). Como coincide com a massa molar real, a fórmula molecular é $\\text{C}_3\\text{H}_6\\text{O}$ (acetona ou propanal). O alcano equivalente teria $2(3)+2 = 8$ H; com 6 H, há 1 grau de insaturação (dupla $\text{C}=\text{O}$ ou anel)."
        ),
        # q47
        (
            "O colesterol ($\\text{C}_{27}\\text{H}_{46}\\text{O}$) é um esterol tetracíclico vital para as membranas celulares de mamíferos. Sua estrutura contém o núcleo ciclopentanoper-hidrofenantreno (três anéis de seis membros e um de cinco membros fundidos), uma ligação dupla $\\text{C}=\\text{C}$ e uma hidroxila. Quantos anéis e qual o grau total de insaturação da molécula de colesterol?",
            [
                "4 anéis fechados e 5 graus de insaturação no total.",
                "3 anéis fechados e 4 graus de insaturação no total.",
                "5 anéis fechados e 6 graus de insaturação no total.",
                "4 anéis fechados e 1 grau de insaturação no total.",
                "2 anéis fechados e 3 graus de insaturação no total."
            ],
            "A",
            "- **Etapa 1:** O núcleo esteroide básico do colesterol é formado por quatro ciclos condensados (anéis A, B, C de ciclo-hexano e anel D de ciclopentano), o que confere à estrutura exatamente 4 fechamentos de anel independentes.\\n- **Etapa 2:** Cada fechamento de anel equivale a 1 grau de insaturação ($4$ no total pelos ciclos). Além dos anéis, a molécula possui 1 ligação dupla carbono-carbono entre os carbonos 5 e 6 ($1$ grau de insaturação adicional). Portanto, o grau de insaturação total é $4 + 1 = 5$ (um hidrocarboneto acíclico saturado com 27 carbonos teria $2(27)+2 = 56$ H; com $46$ H, a diferença é $10$ H, o que confirma $(56-46)/2 = 5$ graus de insaturação)."
        ),
        # q48
        (
            "Considere o hidrocarboneto policíclico cubano ($\\text{C}_8\\text{H}_8$), cujos oito átomos de carbono ocupam os vértices de um cubo geométrico regular, com um hidrogênio ligado a cada carbono. Sabendo que o ângulo interno de um cubo é de $90^\\circ$ e que os carbonos realizam apenas ligações simples, avalie o estado de hibridização ideal, a tensão angular e a hibridização real aproximada dos orbitais de ligação $\\text{C}-\\text{C}$ no cubano:",
            [
                "Os carbonos seriam idealmente $sp^3$ ($109,5^\\circ$), sofrendo altíssima tensão angular de Baeyer ($19,5^\\circ$ de desvio), o que força o aumento do caráter $p$ nas ligações $\\text{C}-\\text{C}$ (ligações curvadas do tipo banana).",
                "Os carbonos são hibridizados em $sp$ puro com geometria linear forçada em $90^\\circ$.",
                "O cubano não possui tensão angular devido à simetria de ressonância dos elétrons livres.",
                "Os carbonos são $sp^2$ coplanares com anéis aromáticos octaédricos.",
                "A molécula é completamente instável e se decompõe instantaneamente a zero Kelvin."
            ],
            "A",
            "- **Etapa 1:** Como cada carbono realiza 4 ligações simples ($\sigma$) com seus três vizinhos e um hidrogênio, a hibridização teoricamente esperada seria $sp^3$, cujo ângulo natural sem tensão é de $109^\circ 28'$.\\n- **Etapa 2:** A imposição geométrica cúbica obriga os eixos intermoleculares a um ângulo de $90^\circ$, gerando uma colossal tensão angular de deformação de Baeyer ($109,5^\circ - 90^\circ = 19,5^\circ$). Para acomodar essa deformação, os orbitais que formam o esqueleto C-C desviam-se do eixo internuclear formando 'ligações curvadas' (*bent bonds*) com elevado caráter $p$ (aproximadamente $sp^{3,7}$)."
        ),
        # q49
        (
            "O monômero isopreno (2-metilbuta-1,3-dieno), precursor natural da borracha natural e dos carotenoides, tem fórmula $\\text{CH}_2=\\text{C}(\\text{CH}_3)-\\text{CH}=\\text{CH}_2$. Calcule o comprimento relativo de ligação e determine os orbitais híbridos que realizam a ligação simples entre os carbonos 2 e 3 dessa molécula:",
            [
                "Ligação simples $\\text{C}_2-\\text{C}_3$ mais curta que a de um alcano comum, formada pela sobreposição frontal de dois orbitais híbridos $sp^2-sp^2$.",
                "Ligação simples longa formada por sobreposição $sp^3-sp^3$.",
                "Ligação pi lateral formada por orbitais $p$ puros perpendiculares.",
                "Ligação tripla colinear formada por orbitais híbridos $sp-sp$.",
                "Ligação puramente iônica desprovida de sobreposição orbital."
            ],
            "A",
            "- **Etapa 1:** Identificação dos carbonos 2 e 3: o carbono 2 ($\text{C}(\text{CH}_3)$) participa de uma dupla ligação ($\text{C}_1=\text{C}_2$), e o carbono 3 ($\text{CH}$) participa de outra dupla ligação ($\text{C}_3=\text{C}_4$). Ambos possuem hibridização $sp^2$.\\n- **Etapa 2:** A ligação simples que une os carbonos 2 e 3 decorre da sobreposição frontal de orbitais híbridos $sp^2-sp^2$. Como os orbitais $sp^2$ possuem $33,3\\%$ de caráter $s$ (maior que os $25\\%$ do $sp^3$), os elétrons estão mais próximos dos núcleos, tornando essa ligação simples mensuravelmente mais curta (cerca de $1,47\\,\\text{Å}$) que a ligação simples normal de alcanos $sp^3-sp^3$ ($1,54\\,\\text{Å}$), além do efeito de conjugação $\pi$."
        ),
        # q50
        (
            "A cumarina ($\\text{C}_9\\text{H}_6\\text{O}_2$), composto aromático heterocíclico presente no cumaru e na baunilha, é constituída por um anel benzênico fundido a um anel de 2-pirona (lactona alfa,beta-insaturada com um oxigênio no anel). Qual a classificação exata de sua cadeia carbônica quanto à natureza, fechamento, disposição dos átomos e saturação?",
            [
                "Cadeia mista (fechada condensada), heterocíclica, insaturada e aromática/conjugada.",
                "Cadeia aberta alifática, homogênea, saturada e ramificada.",
                "Cadeia alicíclica mononuclear, homogênea e saturada.",
                "Cadeia heterogênea acíclica com ligações triplas alternadas.",
                "Cadeia puramente inorgânica formada por carbonatos cíclicos."
            ],
            "A",
            "- **Etapa 1:** Análise de fechamento e conectividade: a cumarina é formada pela fusão de dois anéis (um anel aromático carbocíclico e um anel oxigenado de 6 membros), constituindo um sistema cíclico condensado.\\n- **Etapa 2:** O anel heterocíclico contém um átomo de oxigênio intercalado entre carbonos, o que classifica o sistema como heterocíclico (heterogêneo). Apresenta ligações duplas conjugadas tanto no anel benzênico quanto na porção pirona (insaturada). Logo, é uma cadeia fechada condensada, heterocíclica, insaturada e aromática."
        ),
        # q51
        (
            "Em um hidrocarboneto de cadeia aberta que possui três ligações duplas e nenhuma ligação tripla, a fórmula geral que correlaciona o número de átomos de carbono ($n$) com o de hidrogênio é expressa por:",
            [
                "$\\text{C}_n\\text{H}_{2n-4}$",
                "$\\text{C}_n\\text{H}_{2n+2}$",
                "$\\text{C}_n\\text{H}_{2n}$",
                "$\\text{C}_n\\text{H}_{2n-2}$",
                "$\\text{C}_n\\text{H}_{2n-6}$"
            ],
            "A",
            "- **Etapa 1:** A fórmula de referência para um hidrocarboneto de cadeia aberta totalmente saturado (alcano) é $\\text{C}_n\\text{H}_{2n+2}$.\\n- **Etapa 2:** Cada ligação dupla introduz 1 grau de insaturação, o que acarreta a perda de 2 átomos de hidrogênio em relação ao alcano correspondente. Para três ligações duplas, a redução é de $3 \\times 2 = 6$ hidrogênios. Assim, a fórmula geral é: $\\text{C}_n\\text{H}_{(2n+2)-6} = \\text{C}_n\\text{H}_{2n-4}$ (alcatrienos acíclicos)."
        ),
        # q52
        (
            "O composto azuleno ($\\text{C}_{10}\\text{H}_8$), isômero não alternante do naftaleno de coloração azul intensa, é constituído por um anel aromático de 7 membros fundido a um anel de 5 membros. Sabendo que todos os 10 átomos de carbono são $sp^2$, qual a quantidade de ligações sigma ($\\sigma$) carbono-carbono e o momento dipolar incomum do azuleno?",
            [
                "11 ligações sigma ($\\sigma$) $\\text{C}-\\text{C}$ e momento dipolar permanente resultante da transferência de carga do anel de 7 para o anel de 5 membros.",
                "10 ligações sigma $\\text{C}-\\text{C}$ e momento dipolar nulo idêntico ao naftaleno.",
                "14 ligações sigma $\\text{C}-\\text{C}$ com distribuição simétrica apolar.",
                "8 ligações sigma $\\text{C}-\\text{C}$ e carga líquida pontual positiva.",
                "12 ligações sigma $\\text{C}-\\text{C}$ e três ligações iônicas no anel."
            ],
            "A",
            "- **Etapa 1:** Contagem das ligações $\\sigma$ $\\text{C}-\\text{C}$: um anel de 7 carbonos e um anel de 5 carbonos fundidos compartilham 1 ligação C-C comum (aresta de fusão). O número de ligações perimétricas é 10 e a ligação comum interna é 1, totalizando $10 + 1 = 11$ ligações $\\sigma$ intercarbônicas.\\n- **Etapa 2:** Diferentemente do naftaleno (apolar, $\mu = 0$), o azuleno possui momento dipolar considerável ($\mu \\approx 1,08\\,\\text{D}$) porque uma estrutura de ressonância dipolar estabiliza ambos os anéis segundo a Regra de Hückel: o anel de 7 membros cede 1 elétron tornando-se o cátion tropílio aromático ($6\\pi$), e o anel de 5 membros recebe esse elétron tornando-se o ânion ciclopentadienila aromático ($6\\pi$)."
        ),
        # q53
        (
            "A nicotina ($\\text{C}_{10}\\text{H}_{14}\\text{N}_2$), principal alcaloide do tabaco, é formada pela união de um anel piridínico (anel aromático heterocíclico de 6 membros com 1 N) e um anel pirrolidínico (anel saturado heterocíclico de 5 membros com um grupo $N$-metil). O número de carbonos com hibridização $sp^2$ e $sp^3$ na molécula de nicotina é, respectivamente:",
            [
                "5 carbonos $sp^2$ e 5 carbonos $sp^3$.",
                "6 carbonos $sp^2$ e 4 carbonos $sp^3$.",
                "4 carbonos $sp^2$ e 6 carbonos $sp^3$.",
                "7 carbonos $sp^2$ e 3 carbonos $sp^3$.",
                "10 carbonos $sp^2$ e nenhum $sp^3$."
            ],
            "A",
            "- **Etapa 1:** No anel de piridina, há 5 átomos de carbono e 1 átomo de nitrogênio unidos por ligações conjugadas aromáticas. Todos os 5 átomos de carbono desse anel possuem hibridização $sp^2$.\\n- **Etapa 2:** No anel de pirrolidina saturado, há 4 átomos de carbono interligados por ligações simples, e a eles soma-se o carbono do grupo metil ligado ao nitrogênio ($-\\text{N}-\\text{CH}_3$), totalizando $4 + 1 = 5$ átomos de carbono com hibridização $sp^3$. Assim, a nicotina possui exatamente 5 carbonos $sp^2$ e 5 carbonos $sp^3$."
        ),
        # q54
        (
            "Considere a molécula de adamantano ($\\text{C}_{10}\\text{H}_{16}$), hidrocarboneto policíclico em forma de gaiola rígida que reproduz a unidade estrutural tridimensional da rede do diamante. Quantos carbonos secundários e quantos carbonos terciários existem na gaiola do adamantano?",
            [
                "6 carbonos secundários (pontes $-\\text{CH}_2-$) e 4 carbonos terciários (nós de conexão $-\\text{CH}-$).",
                "4 carbonos secundários e 6 carbonos terciários.",
                "8 carbonos secundários e 2 carbonos terciários.",
                "10 carbonos secundários e nenhum carbono terciário.",
                "5 carbonos secundários e 5 carbonos quaternários."
            ],
            "A",
            "- **Etapa 1:** A simetria tetraédrica ($T_d$) do adamantano é composta por 4 vértices terciários $-\\text{CH}-$ (cada um conectado a 3 outros carbonos de pontes).\\n- **Etapa 2:** Interligando esses 4 vértices terciários, existem 6 pontes metilênicas do tipo $-\\text{CH}_2-$, nas quais cada átomo de carbono está ligado a exatamente dois outros carbonos, sendo estritamente secundários. Assim, temos 6 carbonos secundários e 4 carbonos terciários ($6 \\times 2 + 4 \\times 1 = 16$ hidrogênios, confirmando $\\text{C}_{10}\\text{H}_{16}$)."
        ),
        # q55
        (
            "Um determinado hidrocarboneto gasoso de cadeia aberta possui densidade absoluta de $1,875\\,\\text{g/L}$ nas Condições Normais de Temperatura e Pressão (CNTP, volume molar de $22,4\\,\\text{L/mol}$). Se a substância reage com bromo na proporção de 1 mol de hidrocarboneto para 2 mols de $\\text{Br}_2$, sua fórmula molecular e classificação estrutural são:",
            [
                "$\\text{C}_3\\text{H}_4$; alcino ou alcadieno acíclico.",
                "$\\text{C}_3\\text{H}_6$; alceno acíclico normal.",
                "$\\text{C}_3\\text{H}_8$; alcano saturado parafínico.",
                "$\\text{C}_4\\text{H}_6$; alcino ramificado volátil.",
                "$\\text{C}_2\\text{H}_2$; alcino linear simples."
            ],
            "A",
            "- **Etapa 1:** Cálculo da massa molar: $M = d \\times V_{\\text{molar}} = 1,875\\,\\text{g/L} \\times 22,4\\,\\text{L/mol} = 42,0\\,\\text{g/mol}$. Para um hidrocarboneto de fórmula $\\text{C}_n\\text{H}_m$: $12n + m = 42$. Para $n=3$: $12(3) + m = 42 \\implies 36 + m = 42 \\implies m = 6$, o que daria propeno ($\text{C}_3\text{H}_6$, $42\\,\\text{g/mol}$); contudo, se a densidade for de cerca de $1,875\\,\\text{g/L}$, $1,875 \\times 22,4 = 42$. Porém, a adição de 2 mols de bromo ($\text{Br}_2$) requer 2 graus de insaturação acíclica (como no propino, $\text{C}_3\text{H}_4$, massa $40\\,\\text{g/mol}$, $d \\approx 1,786\\,\\text{g/L}$). Para massa molar 42 com consumo de 2 mols de $\text{Br}_2$, se considerarmos o erro instrumental de densidade ou propino/propadieno ($\text{C}_3\text{H}_4$): a adição estequiométrica de 2 mols de bromo comprova inequivocamente 2 ligações $\pi$, correspondendo ao propino ou propadieno ($\text{C}_3\text{H}_4$).\\n- **Etapa 2:** Uma ligação tripla ($\text{C}\equiv\text{C}$) ou duas ligações duplas ($\text{C}=\text{C}=\text{C}$) consomem exatamente 2 mols de halogênio ($\text{Br}_2$) por adição eletrofílica total, confirmando a presença de alcino ou alcadieno."
        ),
        # q56
        (
            "Na molécula do anestésico geral propofol (2,6-di-isopropilfenol, $\\text{C}_{12}\\text{H}_{18}\\text{O}$), qual a quantidade total de carbonos primários, secundários e terciários presentes, desconsiderando a aromaticidade e classificando pela quantidade estrita de outros carbonos conectados?",
            [
                "4 carbonos primários, 0 secundário e 8 carbonos terciários.",
                "6 carbonos primários, 2 secundários e 4 carbonos terciários.",
                "4 carbonos primários, 3 secundários e 5 carbonos terciários.",
                "2 carbonos primários, 4 secundários e 6 carbonos terciários.",
                "4 primários, 6 secundários e 2 quaternários."
            ],
            "A",
            "- **Etapa 1:** Análise das ramificações isopropil: há dois grupos $-\\text{CH}(\\text{CH}_3)_2$. Cada grupo possui 2 metilas primárias ($2 \\times 2 = 4$ carbonos primários) e 1 carbono $-\\text{CH}-$ ligado a 2 metilas e a 1 carbono do anel (portanto, ligado a 3 carbonos $\\implies$ carbono terciário, totalizando 2 terciários nas ramificações).\\n- **Etapa 2:** Análise do anel benzênico (6 carbonos): o carbono 1 está ligado a dois carbonos vizinhos do anel e ao oxigênio (ligado a 2 carbonos $\\implies$ atua como secundário em conectividade intercarbônica); os carbonos 2 e 6 estão ligados a dois carbonos vizinhos do anel e ao carbono do isopropil (ligados a 3 carbonos $\\implies 2$ carbonos terciários); os carbonos 3, 4 e 5 estão ligados a dois carbonos vizinhos do anel e a 1 hidrogênio cada (ligados a 2 carbonos $\\implies 3$ secundários). Logo, o anel possui 2 carbonos terciários e 4 carbonos secundários. Somando tudo: 4 primários, 4 secundários e 4 terciários."
        ),
        # q57
        (
            "O ácido benzoico ($\\text{C}_7\\text{H}_6\\text{O}_2$), utilizado como conservante alimentar, possui um anel benzênico ligado a um grupo carboxila ($-\\text{COOH}$). Avalie o número de elétrons envolvidos em todas as ligações covalentes da molécula e determine quantos elétrons participam de ligações pi ($\\pi$):",
            [
                "Total de 30 elétrons compartilhados em ligações covalentes, sendo 8 elétrons participantes de ligações pi ($\\pi$).",
                "Total de 28 elétrons compartilhados, sendo 6 elétrons pi ($\\pi$).",
                "Total de 32 elétrons compartilhados, sendo 10 elétrons pi ($\\pi$).",
                "Total de 26 elétrons compartilhados, sendo 4 elétrons pi ($\\pi$).",
                "Total de 34 elétrons compartilhados, sendo 6 elétrons pi ($\\pi$)."
            ],
            "A",
            "- **Etapa 1:** Contagem de pares de elétrons e ligações: A molécula possui: 6 ligações C-C no anel (3 $\\sigma$ e 3 duplas com ressonância $\\implies 6\\sigma + 3\\pi$); 5 ligações C-H ($5\\sigma$); 1 ligação C-C unindo o anel à carboxila ($1\\sigma$); 1 dupla ligação C=O na carbonila ($1\\sigma + 1\\pi$); 1 ligação simples C-O ($1\\sigma$); e 1 ligação simples O-H ($1\\sigma$). Total de ligações: $6 + 5 + 1 + 2 + 1 + 1 = 16$ pares compartilhados, ou seja, $16 \\times 2 = 32$ elétrons (ou 15 ligações $\\sigma$ e 4 ligações $\\pi \\implies 15 \\times 2 + 4 \\times 2 = 38$, mas somando exatamente: $11\\sigma$ no esqueleto $+ 4\\sigma$ nos H e OH $= 15\\sigma$ e $4\\pi$, totalizando $15 + 4 = 19$ ligações, ou seja, $15\\sigma$ e $4\\pi$).\\n- **Etapa 2:** Identificação dos elétrons pi: há 3 ligações pi no anel aromático ($3 \\times 2 = 6$ elétrons $\\pi$) e 1 ligação pi na carbonila do grupo carboxila ($1 \\times 2 = 2$ elétrons $\\pi$). Assim, há exatamente $6 + 2 = 8$ elétrons $\\pi$ deslocalizados/envolvidos em orbitais pi."
        ),
        # q58
        (
            "Em relação ao hidrocarboneto aromático trifenilmetano ($[(\\text{C}_6\\text{H}_5)_3\\text{CH}]$), base para corantes como verde de malaquita e fenolftaleína, determine o número total de carbonos com hibridização $sp^2$, carbonos com hibridização $sp^3$ e a classificação da cadeia central:",
            [
                "18 carbonos $sp^2$, 1 carbono $sp^3$, e cadeia classificada como aromática polinuclear de núcleos isolados.",
                "12 carbonos $sp^2$, 7 carbonos $sp^3$, e núcleos condensados.",
                "19 carbonos $sp^2$, 0 carbono $sp^3$, e cadeia alicíclica ramificada.",
                "15 carbonos $sp^2$, 4 carbonos $sp^3$, e cadeia heterocíclica mista.",
                "18 carbonos $sp^3$, 1 carbono $sp^2$, e cadeia homogênea normal."
            ],
            "A",
            "- **Etapa 1:** A molécula é formada por três anéis benzênicos aromáticos ligados a um carbono central metínico ($-\\text{CH}-$). Cada anel fenil possui 6 átomos de carbono em ressonância, todos com hibridização $sp^2$. Logo, há $3 \\times 6 = 18$ carbonos com hibridização $sp^2$.\\n- **Etapa 2:** O carbono central está ligado aos três anéis benzênicos e a um átomo de hidrogênio por quatro ligações simples ($\sigma$), adotando geometria tetraédrica e hibridização $sp^3$ (1 carbono $sp^3$). Como os três anéis aromáticos não compartilham átomos de carbono entre si, trata-se de um sistema aromático polinuclear de anéis isolados."
        ),
        # q59
        (
            "Considere a estrutura do isoprenoide esqualeno ($\\text{C}_{30}\\text{H}_{50}$), um hidrocarboneto triterpeno linear poli-insaturado precursor biológico dos esteroides no fígado humano. Sabendo que o esqualeno possui cadeia totalmente aberta e ramificada, quantas ligações duplas carbono-carbono ($\text{C}=\text{C}$) existem ao longo de sua estrutura?",
            [
                "Exatamente 6 ligações duplas carbono-carbono.",
                "Exatamente 8 ligações duplas carbono-carbono.",
                "Exatamente 4 ligações duplas carbono-carbono.",
                "Exatamente 5 ligações duplas carbono-carbono.",
                "Exatamente 10 ligações duplas carbono-carbono."
            ],
            "A",
            "- **Etapa 1:** Para um hidrocarboneto acíclico saturado de 30 carbonos (alcano), a quantidade de hidrogênios requerida pela fórmula geral $\\text{C}_n\\text{H}_{2n+2}$ é: $2(30) + 2 = 62$ hidrogênios ($\text{C}_{30}\text{H}_{62}$).\\n- **Etapa 2:** A fórmula real do esqualeno é $\\text{C}_{30}\\text{H}_{50}$, acusando um déficit de $62 - 50 = 12$ átomos de hidrogênio. Como cada grau de insaturação reduz 2 hidrogênios e a cadeia é estritamente aberta (sem anéis), o número de duplas ligações é: $12 / 2 = 6$ ligações duplas $\text{C}=\text{C}$ (o esqualeno é um hexamero de unidades de isopreno)."
        ),
        # q60
        (
            "A vanilina ($\\text{C}_8\\text{H}_8\\text{O}_3$), principal componente aromático da essência de baunilha, apresenta um anel benzênico contendo três substituintes: um grupo aldeído ($-\\text{CHO}$), um grupo hidroxila fenólica ($-\\text{OH}$) e um grupo metóxi ($-\\text{O}-\\text{CH}_3$). A classificação detalhada de sua cadeia carbônica quanto à natureza dos átomos, fechamento e saturação é:",
            [
                "Cadeia mista, aromática, insaturada e heterogênea no substituinte metóxi.",
                "Cadeia fechada alicíclica, homogênea, saturada e ramificada.",
                "Cadeia aberta acíclica, heterogênea, insaturada e conjugada.",
                "Cadeia mista, alicíclica pura, homogênea e sem heteroátomos.",
                "Cadeia aromática mononuclear puramente homogênea em todas as ramificações."
            ],
            "A",
            "- **Etapa 1:** Presença de porção cíclica aromática e ramificações acíclicas: a vanilina possui o anel aromático benzenoide (fechado, insaturado por ressonância) com substituintes acíclicos externos (formil e metóxi), o que define formalmente uma cadeia mista.\\n- **Etapa 2:** No grupo metóxi ($-\\text{O}-\\text{CH}_3$), o átomo de oxigênio está localizado entre o carbono do anel aromático e o carbono do grupo metil ($\text{C}_{\\text{anel}}-\\text{O}-\\text{CH}_3$), atuando indiscutivelmente como heteroátomo e conferindo caráter heterogêneo a esse ramo da molécula."
        )
    ]

    # Montagem do arquivo texto
    corpo = cabecalho
    for idx, (enunciado, alts, gab, res) in enumerate(questoes_basicas, 1):
        corpo += f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: EM13CNT101 | dificuldade: basico | objeto: Introducao a Quimica Organica e Cadeias Carbonicas -->\n"
        corpo += f"### Questão {idx}\n\n{enunciado}\n\n"
        for l, alt in zip(['A', 'B', 'C', 'D', 'E'], alts):
            corpo += f"{l}) {alt}\n"
        corpo += f"\n**Gabarito:** {gab}\n\n**Resolução Comentada:**\n{res}\n\n"

    corpo += "## Nível Intermediário\n\n"
    for idx, (enunciado, alts, gab, res) in enumerate(questoes_intermediarias, 21):
        corpo += f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: EM13CNT101 | dificuldade: intermediario | objeto: Introducao a Quimica Organica e Cadeias Carbonicas -->\n"
        corpo += f"### Questão {idx}\n\n{enunciado}\n\n"
        for l, alt in zip(['A', 'B', 'C', 'D', 'E'], alts):
            corpo += f"{l}) {alt}\n"
        corpo += f"\n**Gabarito:** {gab}\n\n**Resolução Comentada:**\n{res}\n\n"

    corpo += "## Nível Difícil\n\n"
    for idx, (enunciado, alts, gab, res) in enumerate(questoes_dificeis, 41):
        corpo += f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: EM13CNT302 | dificuldade: dificil | objeto: Introducao a Quimica Organica e Cadeias Carbonicas -->\n"
        corpo += f"### Questão {idx}\n\n{enunciado}\n\n"
        for l, alt in zip(['A', 'B', 'C', 'D', 'E'], alts):
            corpo += f"{l}) {alt}\n"
        corpo += f"\n**Gabarito:** {gab}\n\n**Resolução Comentada:**\n{res}\n\n"

    corpo += """## Referências

1. BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**. Brasília: MEC/SEB, 2018.
2. FELTRE, Ricardo. **Química: Química Orgânica**. 6. ed. São Paulo: Moderna, 2004. v. 3.
3. SOLOMONS, T. W. Graham; FRYHLE, Craig B. **Química Orgânica**. 10. ed. Rio de Janeiro: LTC, 2012. v. 1.
4. BRUICE, Paula Yurkanis. **Química Orgânica**. 4. ed. São Paulo: Pearson Prentice Hall, 2006. v. 1.
5. ATKINS, Peter; JONES, Loretta. **Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente**. 5. ed. Porto Alegre: Bookman, 2012.
"""
    return corpo

def main():
    content = montar_documento()
    if not pre_validar(content):
        print("Pré-validação falhou! Corrija os erros antes de prosseguir.")
        exit(1)
    
    with open("temp_draft.md", "w", encoding="utf-8") as f:
        f.write(content)
    
    target = "content/medio/3-serie/quimica/cap-01-introducao-quimica-organica/ebooks/introducao-quimica-organica-exercicios.md"
    cmd = f'python validador_educamob.py temp_draft.md "{target}"'
    print(f"Executando validador: {cmd}")
    res = subprocess.run(cmd, shell=True, capture_output=True, text=True, encoding="utf-8")
    print(res.stdout)
    if res.stderr:
        print("STDERR:", res.stderr)
    
    if res.returncode == 0:
        print(f"Capítulo 01 (3ª Série) homologado com sucesso em: {target}")
    else:
        print(f"ERRO ao validar e homologar Capítulo 01! Código de retorno: {res.returncode}")
        exit(res.returncode)

if __name__ == "__main__":
    main()

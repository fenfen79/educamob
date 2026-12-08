# -*- coding: utf-8 -*-
"""
Script de geração e homologação da Lista de Exercícios:
Capítulo 07: Estrutura Eletrônica e Propriedades Físicas dos Compostos Orgânicos (Química III - 3ª Série EM)
Objeto: Orbitais Híbridos, Geometria Molecular, Polaridade, Forças Intermoleculares e Propriedades Físicas
Habilidades BNCC: EM13CNT101, EM13CNT104, EM13CNT207, EM13CNT307
"""

import sys
import subprocess
from difflib import SequenceMatcher

DEST_PATH = "content/medio/3-serie/quimica/cap-07-estrutura-propriedades-compostos-organicos/ebooks/estrutura-propriedades-compostos-organicos-exercicios.md"

FRONTMATTER = """---
série: "3ª Série"
disciplina: "Química"
objeto_de_conhecimento: "Orbitais Híbridos, Geometria Molecular, Polaridade, Forças Intermoleculares e Propriedades Físicas dos Compostos Orgânicos"
ebook_fonte: "qui3-c07-obj1-orbitais-hibridos-estrutura-ligacoes.md, qui3-c07-obj2-polaridade-intermoleculares-propriedades-fisicas.md"
habilidades: ["EM13CNT101", "EM13CNT104", "EM13CNT207", "EM13CNT307"]
total_exercicios: 60
distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"
status_revisao: "pendente"
---

# Lista de Exercícios: Estrutura Eletrônica e Propriedades Físicas dos Compostos Orgânicos
"""

questoes = [
    # =========================================================================
    # NÍVEL BÁSICO (q01 a q20)
    # =========================================================================
    {
        "id": "q01",
        "dificuldade": "basico",
        "habilidade": "EM13CNT101",
        "objeto": "Orbitais Híbridos e Geometria Molecular",
        "enunciado": "No metano ($\\text{CH}_4$), o átomo central de carbono forma quatro ligações covalentes simples idênticas orientadas para os vértices de um arranjo espacial simétrico. O estado de hibridização do carbono e os ângulos aproximados entre as ligações são:",
        "alternativas": {
            "A": "Hibridização $sp^3$ com geometria tetraédrica e ângulos de $109^\\circ 28'$.",
            "B": "Hibridização $sp^2$ com geometria trigonal plana e ângulos de $120^\\circ$.",
            "C": "Hibridização $sp$ com geometria linear e ângulos de $180^\\circ$.",
            "D": "Hibridização $dsp^3$ com geometria bipiramidal trigonal e ângulos de $90^\\circ$.",
            "E": "Hibridização $d^2sp^3$ com geometria octaédrica regular de $90^\\circ$."
        },
        "gabarito": "A",
        "explicacao": "O carbono saturado no metano une 1 orbital s com 3 orbitais p, gerando 4 orbitais híbridos $sp^3$ degenerados direcionados para os vértices de um tetraedro regular com ângulos de $109^\\circ 28'$."
    },
    {
        "id": "q02",
        "dificuldade": "basico",
        "habilidade": "EM13CNT101",
        "objeto": "Orbitais Híbridos e Geometria Molecular",
        "enunciado": "A molécula de eteno (etileno, $\\text{H}_2\\text{C}=\\text{CH}_2$) apresenta uma ligação dupla entre os dois átomos de carbono. Esse tipo de ligação dupla é constituído essencialmente por:",
        "alternativas": {
            "A": "Uma ligação sigma ($\sigma$) formada pela interpenetração frontal de orbitais híbridos $sp^2$ e uma ligação pi ($\pi$) por sobreposição lateral de orbitais $p$ puros.",
            "B": "Duas ligações sigma ($\sigma$) paralelas formadas por orbitais $s$ esféricos.",
            "C": "Duas ligações pi ($\pi$) perpendiculares sem nenhuma ligação frontal.",
            "D": "Uma ligação iônica polarizada e uma ligação de hidrogênio intramolecular.",
            "E": "Uma ligação metálica covalente com nuvem eletrônica totalmente livre."
        },
        "gabarito": "A",
        "explicacao": "A ligação dupla em alcenos é formada por uma ligação forte $\sigma$ (eixo internuclear, sobreposição frontal de orbitais $sp^2$) e uma ligação $\pi$ (eixo lateral paralelo de orbitais atômicos $p$ não hibridizados)."
    },
    {
        "id": "q03",
        "dificuldade": "basico",
        "habilidade": "EM13CNT101",
        "objeto": "Orbitais Híbridos e Geometria Molecular",
        "enunciado": "Na molécula de etino (acetileno, $\\text{H}-\\text{C}\\equiv\\text{C}-\\text{H}$), cada átomo de carbono adota a hibridização $sp$. A geometria molecular em torno de cada carbono e a composição da ligação tripla são, respectivamente:",
        "alternativas": {
            "A": "Linear ($180^\\circ$), contendo uma ligação sigma ($\sigma$) e duas ligações pi ($\pi$).",
            "B": "Trigonal plana ($120^\\circ$), contendo duas ligações sigma ($\sigma$) e uma pi ($\pi$).",
            "C": "Tetraédrica ($109^\\circ$), contendo três ligações sigma ($\sigma$) idênticas.",
            "D": "Angular ($104^\\circ$), contendo três ligações pi ($\pi$) equivalentes.",
            "E": "Piramidal ($107^\\circ$), contendo uma ligação iônica e duas covalentes."
        },
        "gabarito": "A",
        "explicacao": "Carbonos com hibridização $sp$ possuem dois orbitais híbridos colineares em ângulo de $180^\\circ$ (geometria linear). A ligação tripla é formada por 1 ligação frontal $\sigma$ e 2 ligações laterais $\pi$ perpendiculares entre si."
    },
    {
        "id": "q04",
        "dificuldade": "basico",
        "habilidade": "EM13CNT104",
        "objeto": "Polaridade Molecular",
        "enunciado": "O tetracloreto de carbono ($\\text{CCl}_4$) possui quatro ligações $\\text{C}-\\text{Cl}$ fortemente polarizadas devido à diferença de eletronegatividade entre o carbono e o cloro. Apesar disso, o $\\text{CCl}_4$ é uma substância globalmente apolar porque:",
        "alternativas": {
            "A": "A sua geometria tetraédrica altamente simétrica faz com que a soma vetorial dos momentos dipolares de ligação seja estritamente nula.",
            "B": "O átomo central de carbono perde elétrons transformando a molécula em um cristal iônico.",
            "C": "O cloro repele os elétrons do carbono eliminando a atração nuclear entre os átomos.",
            "D": "As quatro ligações rompem-se espontaneamente na presença de luz ambiente.",
            "E": "O momento dipolar de cada ligação individual é rigorosamente igual a zero."
        },
        "gabarito": "A",
        "explicacao": "A geometria tetraédrica regular do $\\text{CCl}_4$ distribui os quatro vetores de momento dipolar simetricamente no espaço tridimensional. O vetor momento dipolar resultante é zero ($\mu_{\\text{total}} = 0$), conferindo caráter apolar à molécula."
    },
    {
        "id": "q05",
        "dificuldade": "basico",
        "habilidade": "EM13CNT207",
        "objeto": "Forças Intermoleculares",
        "enunciado": "A interação intermolecular predominante entre moléculas apolares de hidrocarbonetos, como o metano, o propano e o hexano, é denominada:",
        "alternativas": {
            "A": "Forças de dispersão de London (dipolo induzido - dipolo induzido).",
            "B": "Ligações de hidrogênio clássicas.",
            "C": "Interação dipolo permanente - dipolo permanente.",
            "D": "Ligação iônica intermolecular.",
            "E": "Interação íon-dipolo solvatado."
        },
        "gabarito": "A",
        "explicacao": "Moléculas apolares não possuem dipolos elétricos permanentes. Elas interagem exclusivamente por flutuações instantâneas na distribuição eletrônica que geram dipolos induzidos passageiros, denominados forças de dispersão de London."
    },
    {
        "id": "q06",
        "dificuldade": "basico",
        "habilidade": "EM13CNT207",
        "objeto": "Forças Intermoleculares e Ponto de Ebulição",
        "enunciado": "O etanol ($\\text{CH}_3\\text{CH}_2\\text{OH}$) e o éter dimetílico ($\\text{CH}_3-\\text{O}-\\text{CH}_3$) são isômeros de fórmula molecular $\\text{C}_2\\text{H}_6\\text{O}$. No entanto, à pressão de 1 atm, o etanol ferve a $78^\\circ\\text{C}$ enquanto o éter dimetílico ferve a $-24^\\circ\\text{C}$. Essa notável diferença de volatilidade decorre do fato de que:",
        "alternativas": {
            "A": "As moléculas de etanol estabelecem ligações de hidrogênio intermoleculares intensas entre seus grupos hidroxila.",
            "B": "O éter dimetílico realiza ligações covalentes intramoleculares muito mais fracas que as do etanol.",
            "C": "O etanol é uma molécula apolar que se agrega por forças de London extremamente densas.",
            "D": "O átomo de oxigênio do éter dimetílico possui carga positiva permanente que dissocia o líquido.",
            "E": "O éter decompõe-se espontaneamente em gás hidrogênio e monóxido de carbono."
        },
        "gabarito": "A",
        "explicacao": "O etanol possui o átomo de hidrogênio ligado diretamente ao oxigênio ($- \\text{O}-\\text{H}$), o que possibilita a formação de fortes ligações de hidrogênio intermoleculares. O éter dimetílico interage apenas por dipolo permanente mais fraco, possuindo ponto de ebulição muito menor."
    },
    {
        "id": "q07",
        "dificuldade": "basico",
        "habilidade": "EM13CNT307",
        "objeto": "Solubilidade e Regra Semelhante Dissolve Semelhante",
        "enunciado": "Ao se misturar água líquida pura com gasolina (mistura de hidrocarbonetos alifáticos e aromáticos), observa-se a formação de um sistema bifásico imiscível. A razão química fundamental dessa imiscibilidade reside na constatação de que:",
        "alternativas": {
            "A": "A água é um solvente altamente polar que forma rede de ligações de hidrogênio, enquanto os hidrocarbonetos da gasolina são apolares.",
            "B": "A gasolina reage quimicamente neutralizando a água por decomposição iônica ácida.",
            "C": "As moléculas de água sofrem repulsão magnética pelos núcleos de carbono dos alcanos.",
            "D": "A densidade da água impede o contato físico molecular com qualquer líquido orgânico.",
            "E": "A gasolina evapora instantaneamente impedindo a termodinâmica de dissolução."
        },
        "gabarito": "A",
        "explicacao": "Pelo princípio 'semelhante dissolve semelhante', solventes fortemente polares que formam pontes de hidrogênio (como a água) são incapazes de dissolver eficientemente solutos apolares mantidos apenas por forças de London, resultando em separação de fases."
    },
    {
        "id": "q08",
        "dificuldade": "basico",
        "habilidade": "EM13CNT101",
        "objeto": "Orbitais Híbridos",
        "enunciado": "Em relação à proporção de características quânticas dos orbitais atômicos nos orbitais híbridos do carbono, o orbital híbrido $sp^3$ apresenta uma distribuição de:",
        "alternativas": {
            "A": "25% de caráter s e 75% de caráter p.",
            "B": "50% de caráter s e 50% de caráter p.",
            "C": "33,3% de caráter s e 66,7% de caráter p.",
            "D": "10% de caráter s e 90% de caráter p.",
            "E": "75% de caráter s e 25% de caráter p."
        },
        "gabarito": "A",
        "explicacao": "Como o orbital $sp^3$ resulta da combinação matemática de 1 orbital $s$ com 3 orbitais $p$ (totalizando 4 partes), a fração de caráter $s$ é $1/4 = 25\\%$ e a de caráter $p$ é $3/4 = 75\\%$."
    },
    {
        "id": "q09",
        "dificuldade": "basico",
        "habilidade": "EM13CNT207",
        "objeto": "Propriedades Físicas dos Alcanos",
        "enunciado": "Dentre os alcanos lineares de cadeia normal não ramificada a seguir, aquele que apresenta o maior ponto de ebulição sob pressão ambiente de 1 atm é o:",
        "alternativas": {
            "A": "Decano ($\\text{C}_{10}\\text{H}_{22}$).",
            "B": "Hexano ($\\text{C}_6\\text{H}_{14}$).",
            "C": "Butano ($\\text{C}_4\\text{H}_{10}$).",
            "D": "Propano ($\\text{C}_3\\text{H}_8$).",
            "E": "Metano ($\\text{CH}_4$)."
        },
        "gabarito": "A",
        "explicacao": "Em uma mesma série homóloga de moléculas apolares, o aumento da cadeia carbônica eleva a massa molar e a área superficial da molécula, intensificando as forças de dispersão de London e elevando o ponto de ebulição."
    },
    {
        "id": "q10",
        "dificuldade": "basico",
        "habilidade": "EM13CNT307",
        "objeto": "Vitaminas Hidrossolúveis e Lipossolúveis",
        "enunciado": "A vitamina C (ácido ascórbico) é prontamente solúvel em água (hidrossolúvel), sendo facilmente eliminada pelo organismo humano através da urina. Essa solubilidade em meio aquoso deve-se principalmente à presença em sua molécula de:",
        "alternativas": {
            "A": "Múltiplos grupos hidroxila ($- \\text{OH}$) capazes de formar extensas ligações de hidrogênio com as moléculas de água.",
            "B": "Uma longa cadeia carbônica saturada linear de mais de trinta átomos de carbono.",
            "C": "Átomos de halogênio pesados como o iodo e o bromo em sua estrutura aromática.",
            "D": "Cátions metálicos de cálcio e magnésio complexados em anéis benzênicos.",
            "E": "Ligações iônicas puras entre elementos alcalinos do primeiro período."
        },
        "gabarito": "A",
        "explicacao": "O ácido ascórbico contém quatro grupos hidroxila ($- \\text{OH}$) em uma estrutura carbônica compacta de 6 carbonos, o que confere elevada densidade de polaridade e permite interagir com a água via ligações de hidrogênio."
    },
    {
        "id": "q11",
        "dificuldade": "basico",
        "habilidade": "EM13CNT101",
        "objeto": "Orbitais e Comprimento de Ligação",
        "enunciado": "Ao comparar o comprimento das ligações carbono-carbono simples ($\\text{C}-\\text{C}$), dupla ($\\text{C}=\\text{C}$) e tripla ($\\text{C}\\equiv\\text{C}$), constata-se que a distância internuclear decresce na ordem:",
        "alternativas": {
            "A": "$\\text{C}-\\text{C} > \\text{C}=\\text{C} > \\text{C}\\equiv\\text{C}$.",
            "B": "$\\text{C}\\equiv\\text{C} > \\text{C}=\\text{C} > \\text{C}-\\text{C}$.",
            "C": "$\\text{C}=\\text{C} > \\text{C}-\\text{C} > \\text{C}\\equiv\\text{C}$.",
            "D": "$\\text{C}-\\text{C} = \\text{C}=\\text{C} = \\text{C}\\equiv\\text{C}$.",
            "E": "$\\text{C}=\\text{C} > \\text{C}\\equiv\\text{C} > \\text{C}-\\text{C}$."
        },
        "gabarito": "A",
        "explicacao": "À medida que a ordem de ligação aumenta de simples para dupla e para tripla, mais pares de elétrons são compartilhados na região internuclear, aumentando a atração pelos núcleos e encurtando o comprimento de ligação: $\\text{C}-\\text{C} (154\\text{ pm}) > \\text{C}=\\text{C} (134\\text{ pm}) > \\text{C}\\equiv\\text{C} (120\\text{ pm})$."
    },
    {
        "id": "q12",
        "dificuldade": "basico",
        "habilidade": "EM13CNT207",
        "objeto": "Forças Intermoleculares nas Amidas",
        "enunciado": "A etanamida (acetamida, $\\text{CH}_3\\text{CONH}_2$) é um sólido cristalino em temperatura ambiente com ponto de fusão superior a $80^\\circ\\text{C}$, enquanto compostos de massa molar semelhante, como o éster acetato de metila, são líquidos muito voláteis. O fator determinante para essa elevada coesão cristalina nas amidas primárias é a:",
        "alternativas": {
            "A": "Formação de uma robusta rede tridimensional de ligações de hidrogênio intermoleculares envolvendo os grupos $\\text{N}-\\text{H}$ e a carbonila $\\text{C}=\\text{O}$.",
            "B": "Ocorrência de combustão incompleta à temperatura ambiente que fixa os cristais.",
            "C": "Presença de ligações iônicas entre átomos de nitrogênio e oxigênio puros.",
            "D": "Ausência total de momentos dipolares permanentes em sua molécula plana.",
            "E": "Inércia mecânica conferida pela ausência de elétrons de valência desemparelhados."
        },
        "gabarito": "A",
        "explicacao": "Amidas primárias contêm doadores de ligação de hidrogênio fortes (os dois hidrogênios do grupo $-\\text{NH}_2$) e aceptores excepcionalmente eficientes (o oxigênio da carbonila com densidade eletrônica acentuada pela ressonância amídica), estruturando redes cristalinas estáveis."
    },
    {
        "id": "q13",
        "dificuldade": "basico",
        "habilidade": "EM13CNT101",
        "objeto": "Geometria Molecular e Orbitais",
        "enunciado": "Na molécula de propanona (acetona, $\\text{CH}_3\\text{COCH}_3$), os carbonos dos radicais metila e o carbono central da carbonila apresentam, respectivamente, os seguintes estados de hibridização:",
        "alternativas": {
            "A": "Os carbonos das metilas são $sp^3$ e o carbono carbonílico é $sp^2$.",
            "B": "Todos os três átomos de carbono são $sp^3$.",
            "C": "Todos os três átomos de carbono são $sp^2$.",
            "D": "O carbono central é $sp$ e os terminais são $sp^3$.",
            "E": "Os carbonos das metilas são $sp$ e o central é $sp^3$."
        },
        "gabarito": "A",
        "explicacao": "Os dois carbonos das metilas são saturados com quatro ligações simples sigma ($sp^3$, geometria tetraédrica). O carbono central da carbonila faz uma dupla ligação com oxigênio e duas simples com carbonos, possuindo três nuvens eletrônicas sigma ($sp^2$, geometria trigonal plana)."
    },
    {
        "id": "q14",
        "dificuldade": "basico",
        "habilidade": "EM13CNT307",
        "objeto": "Lipossolubilidade e Vitaminas",
        "enunciado": "A vitamina A (retinol) é classificada como uma vitamina lipossolúvel essencial para a visão e imunidade. Sua absorção e armazenamento biológico ocorrem preferencialmente em tecidos ricos em gordura devido ao fato de sua molécula possuir:",
        "alternativas": {
            "A": "Uma vasta cadeia carbônica predominantemente apolar hidrofóbica com 20 átomos de carbono e apenas um grupo hidroxila polar.",
            "B": "Vinte grupos hidroxila ligados a um único átomo central de carbono.",
            "C": "Comportamento idêntico ao do cloreto de sódio dissolvido em solução aquosa pura.",
            "D": "Estrutura inorgânica metálica desprovida de qualquer átomo de carbono ou hidrogênio.",
            "E": "Gás nitrogênio dissolvido em seu interior que expulsa a água por pressão interna."
        },
        "gabarito": "A",
        "explicacao": "A molécula de retinol possui uma cauda hidrocarbônica longa e volumosa com 20 carbonos e múltiplas duplas ligações conjugadas, cuja hidrofobicidade supera a modesta polaridade da única hidroxila presente, tornando-a altamente solúvel em lipídios e quase insolúvel em água."
    },
    {
        "id": "q15",
        "dificuldade": "basico",
        "habilidade": "EM13CNT207",
        "objeto": "Polaridade Molecular e Momento Dipolar",
        "enunciado": "Considere o cloreto de metila ($\\text{CH}_3\\text{Cl}$) e o metano ($\\text{CH}_4$). Diferentemente do metano, o cloreto de metila é uma molécula polar. Essa polaridade permanente decorre da:",
        "alternativas": {
            "A": "Elevada eletronegatividade do cloro em relação ao carbono e hidrogênio, gerando um momento dipolar resultante não nulo na geometria tetraédrica deformada.",
            "B": "Geometria perfeitamente linear assumida pela molécula de cloreto de metila.",
            "C": "Ausência total de orbitais híbridos nos átomos que compõem o cloreto de metila.",
            "D": "Capacidade do metano de formar pontes de hidrogênio que anulam suas cargas.",
            "E": "Formação de ligações pi deslocalizadas entre os hidrogênios terminais."
        },
        "gabarito": "A",
        "explicacao": "No $\\text{CH}_3\\text{Cl}$, a ligação $\\text{C}-\\text{Cl}$ é bastante polarizada ($\text{Cl}^{\\delta-}$ e $\text{C}^{\\delta+}$). Como os outros três ligantes são hidrogênios com menor eletronegatividade, a simetria tetraédrica é distorcida e os vetores de momento dipolar não se anulam, resultando em $\\mu_{\\text{total}} > 0$."
    },
    {
        "id": "q16",
        "dificuldade": "basico",
        "habilidade": "EM13CNT101",
        "objeto": "Ressonância do Benzeno",
        "enunciado": "A teoria da ressonância explica a extraordinária estabilidade e a geometria do anel benzênico ($\\text{C}_6\\text{H}_6$). Todos os seis átomos de carbono do anel de benzeno encontram-se no mesmo plano e apresentam hibridização:",
        "alternativas": {
            "A": "$sp^2$, com 6 elétrons pi deslocalizados em um orbital molecular conjugado circular sobre o anel.",
            "B": "$sp^3$, formando um anel tridimensional pregueado em formato de cadeira estática.",
            "C": "$sp$, com ângulos de ligação colineares de 180 graus entre átomos adjacentes.",
            "D": "$dsp^2$, típica de complexos de coordenação planar quadrada.",
            "E": "Não hibridizada, operando apenas com orbitais d vazios."
        },
        "gabarito": "A",
        "explicacao": "No anel benzênico, todos os 6 carbonos são $sp^2$ com geometria planar e ângulos de $120^\\circ$. Cada carbono contribui com um elétron $p$ perpendicular ao plano do anel, formando uma nuvem contínua deslocalizada de 6 elétrons $\pi$ (sexteto aromático de Hückel)."
    },
    {
        "id": "q17",
        "dificuldade": "basico",
        "habilidade": "EM13CNT207",
        "objeto": "Efeito da Ramificação no Ponto de Ebulição",
        "enunciado": "O pentano linear ($\text{n-pentano}$) e o 2,2-dimetilpropano (neopentano) são isômeros de cadeia com a mesma fórmula molecular $\\text{C}_5\\text{H}_{12}$. O pentano ferve a $36^\\circ\\text{C}$, enquanto o neopentano ferve a apenas $9,5^\\circ\\text{C}$. Essa diferença expressiva no ponto de ebulição ocorre porque:",
        "alternativas": {
            "A": "A estrutura ramificada do neopentano é mais compacta e quase esférica, reduzindo a área superficial de contato molecular e enfraquecendo as forças de dispersão de London.",
            "B": "O pentano forma ligações de hidrogênio intermoleculares que inexistem no neopentano.",
            "C": "O neopentano apresenta ligações iônicas no interior de seu carbono quaternário.",
            "D": "O pentano linear possui maior massa molar do que o seu isômero neopentano.",
            "E": "A temperatura de ebulição do neopentano é reduzida por evaporação nuclear espontânea."
        },
        "gabarito": "A",
        "explicacao": "Isômeros com cadeias mais ramificadas adotam conformações espaciais mais compactas e esféricas. Isso diminui a área superficial disponível para contato mútuo entre moléculas vizinhas, tornando as forças atrativas de dispersão de London menos intensas e reduzindo o ponto de ebulição."
    },
    {
        "id": "q18",
        "dificuldade": "basico",
        "habilidade": "EM13CNT307",
        "objeto": "Forças Intermoleculares e Solubilidade",
        "enunciado": "O sabão tradicional é constituído por sais de sódio ou potássio de ácidos graxos de cadeia longa, como o estearato de sódio. A capacidade do sabão de remover sujeiras oleosas e gorduras em meio aquoso repousa na formação de:",
        "alternativas": {
            "A": "Micelas, nas quais as caudas carbônicas apolares aprisionam o óleo no interior e as cabeças iônicas polares interagem com a água na superfície.",
            "B": "Gases inflamáveis que expulsam mecanicamente as gorduras por pressão de vapor.",
            "C": "Redes cristalinas insolúveis que cortam as moléculas de gordura por fricção abrasiva.",
            "D": "Soluções homogêneas de mercúrio líquido que dissolvem as impurezas orgânicas.",
            "E": "Cristais iônicos rígidos que neutralizam o oxigênio atmosférico."
        },
        "gabarito": "A",
        "explicacao": "As moléculas de sabão são anfifílicas. Em água, organizam-se em agregados esféricos chamados micelas: as caudas apolares interagem com as gorduras no interior lipofílico, enquanto as cabeças carregadas negativamente ficam voltadas para fora solvatadas pela água."
    },
    {
        "id": "q19",
        "dificuldade": "basico",
        "habilidade": "EM13CNT101",
        "objeto": "Tensões de Anel de Baeyer",
        "enunciado": "A Teoria das Tensões de Anel proposta por Adolf von Baeyer sugere que anéis planos de pequenos ciclos carbônicos sofrem tensão angular quando seus ângulos de ligação se desviam do ângulo tetraédrico ideal ($109^\\circ 28'$). Dentre os cicloalcanos abaixo, aquele que apresenta a maior tensão angular e, portanto, maior reatividade de abertura de anel é o:",
        "alternativas": {
            "A": "Ciclopropano (ângulos internos forçados a $60^\\circ$).",
            "B": "Ciclo-hexano (conformação em cadeira com ângulos de $109^\\circ$).",
            "C": "Ciclopentano (ângulos internos de aproximadamente $108^\\circ$).",
            "D": "Ciclo-octano (geometria flexível com ângulos aliviados).",
            "E": "Ciclododecano (macrociclo de alta estabilidade conformacional)."
        },
        "gabarito": "A",
        "explicacao": "No ciclopropano, os três átomos de carbono formam um triângulo equilátero rígido com ângulos internos de $60^\\circ$. Esse desvio de quase $50^\\circ$ em relação ao ângulo ideal de $109^\\circ 28'$ gera severa tensão angular e ligações 'curvadas' (ligações banana), tornando o ciclo extremamente instável e reativo."
    },
    {
        "id": "q20",
        "dificuldade": "basico",
        "habilidade": "EM13CNT207",
        "objeto": "Propriedades Físicas dos Ácidos Carboxílicos",
        "enunciado": "Os ácidos monocarboxílicos de baixa massa molar, como o ácido acético ($\\text{CH}_3\\text{COOH}$), apresentam pontos de ebulição excepcionalmente elevados (o ácido acético ferve a $118^\\circ\\text{C}$), superando até mesmo álcoois de massa molar comparável (como o propan-1-ol, que ferve a $97^\\circ\\text{C}$). Isso ocorre fundamentalmente porque no estado líquido os ácidos carboxílicos:",
        "alternativas": {
            "A": "Formam dímeros estáveis unidos por duas pontes de hidrogênio intermoleculares simétricas e fortes.",
            "B": "Polimerizam espontaneamente formando cadeias covalentes infinitas não voláteis.",
            "C": "Possuem ligação iônica entre o carbono e o oxigênio da carbonila.",
            "D": "Dissociam-se totalmente em íons livres com carga elétrica formal em meio anidro.",
            "E": "Apresentam geometria linear que maximiza as atrações magnéticas nucleares."
        },
        "gabarito": "A",
        "explicacao": "As moléculas de ácidos carboxílicos pareiam-se espacialmente formando dímeros cíclicos de oito membros, unidos por duas ligações de hidrogênio muito fortes entre a carbonila de uma molécula e a hidroxila de outra ($\text{C}=\text{O}\\cdots\\text{H}-\\text{O}$), dobrando efetivamente a massa molar e elevando o ponto de ebulição."
    },

    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (q21 a q40)
    # =========================================================================
    {
        "id": "q21",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT101",
        "objeto": "Conformações do Ciclo-hexano",
        "enunciado": "O ciclo-hexano não é uma molécula plana, adotando diversas conformações espaciais tridimensionais para aliviar tensões angulares e torsionais. A conformação termodinamicamente mais estável do ciclo-hexano em temperatura ambiente é a conformação:",
        "alternativas": {
            "A": "Cadeira, na qual todos os ângulos de ligação são de aproximadamente $109,5^\\circ$ e todas as ligações $\\text{C}-\\text{H}$ adjacentes encontram-se alternadas (sem tensão torsional).",
            "B": "Barco, na qual os hidrogênios dos mastros sofrem atração covalente permanente.",
            "C": "Planar perfeita, com ângulos rígidos de $120^\\circ$ e máxima repulsão eclipsada.",
            "D": "Torcida simétrica, gerando cargas iônicas estáticas nos vértices alternados.",
            "E": "Envelope, exclusiva de anéis rígidos de quatro átomos de carbono."
        },
        "gabarito": "A",
        "explicacao": "Na conformação em cadeira, os ângulos $\\text{C}-\\text{C}-\\text{C}$ atingem $109,5^\\circ$ (livres de tensão angular de Baeyer) e todas as ligações em carbonos adjacentes estão perfeitamente alternadas (livres de tensão torsional/eclipsamento), tornando a cadeira a conformação de menor energia."
    },
    {
        "id": "q22",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT101",
        "objeto": "Posições Axiais e Equatoriais no Ciclo-hexano",
        "enunciado": "Na conformação em cadeira do ciclo-hexano monossubstituído, como o metilciclo-hexano, o grupo metila pode ocupar uma posição axial ou uma posição equatorial. O equilíbrio conformacional favorece amplamente a conformação em que o grupo metila está em posição:",
        "alternativas": {
            "A": "Equatorial, pois minimiza as repulsões estéricas desestabilizadoras (interações 1,3-diaxiais) com os hidrogênios axiais dos carbonos 3 e 5.",
            "B": "Axial, pois permite a aproximação e sobreposição de orbitais pi com o centro do anel.",
            "C": "Axial, devido ao aumento da densidade iônica no eixo perpendicular da molécula.",
            "D": "Equatorial, unicamente por diminuir a massa molar relativa do substituinte alquila.",
            "E": "Ambas as posições são rigorosamente idênticas em termos de energia livre de Gibbs."
        },
        "gabarito": "A",
        "explicacao": "Quando um substituinte volumoso (como o metil) ocupa a posição axial, ele colide estericamente com os hidrogênios axiais situados nas posições 3 e 5 do mesmo lado do anel (interações 1,3-diaxiais). Na posição equatorial, o substituinte aponta para fora do anel em arranjo alternado livre de impedimento espacial, sendo mais estável."
    },
    {
        "id": "q23",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT104",
        "objeto": "Polaridade em Isômeros Geométricos Cis e Trans",
        "enunciado": "Considere os isômeros geométricos do 1,2-dicloroeteno: o *cis*-1,2-dicloroeteno e o *trans*-1,2-dicloroeteno. Analisando a geometria molecular e a polaridade global dessas substâncias, conclui-se corretamente que:",
        "alternativas": {
            "A": "O isômero *cis* é polar (momento dipolar resultante não nulo) e possui ponto de ebulição mais elevado que o isômero *trans*, que é apolar por cancelamento vetorial simétrico.",
            "B": "Ambos os isômeros são absolutamente apolares devido à hibridização $sp^2$ dos carbonos.",
            "C": "O isômero *trans* é polar e ferve em temperatura substancialmente superior à do *cis*.",
            "D": "O isômero *cis* decompõe-se espontaneamente por não possuir estabilidade orbital.",
            "E": "O cancelamento vetorial de cargas ocorre exclusivamente no isômero *cis*."
        },
        "gabarito": "A",
        "explicacao": "No *cis*-1,2-dicloroeteno, os dois átomos de cloro encontram-se do mesmo lado do plano da dupla ligação; os vetores $\\text{C}-\\text{Cl}$ somam-se conferindo momento dipolar permanente ($\mu_{\\text{total}} > 0$) e maior ponto de ebulição ($60^\\circ\\text{C}$). No *trans*, os vetores apontam em sentidos opostos a $180^\\circ$, anulando-se perfeitamente ($\mu_{\\text{total}} = 0$, ponto de ebulição $48^\\circ\\text{C}$)."
    },
    {
        "id": "q24",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT207",
        "objeto": "Forças Intermoleculares e Ponto de Fusão",
        "enunciado": "Diferentemente do ponto de ebulição, que depende predominantemente da magnitude das forças atrativas intermoleculares no estado líquido, o ponto de fusão de um sólido orgânico é extremamente sensível à:",
        "alternativas": {
            "A": "Simetria molecular e eficiência do empacotamento das moléculas no retículo cristalino sólido.",
            "B": "Constante dielétrica do ar atmosférico circundante ao tubo capilar de ensaio.",
            "C": "Quantidade de elétrons de valência do gás hélio disperso no ambiente.",
            "D": "Presença obrigatória de halogênios de transição na cadeia carbônica.",
            "E": "Velocidade de propagação da luz no interior dos orbitais moleculares sigma."
        },
        "gabarito": "A",
        "explicacao": "Moléculas de alta simetria compactam-se com facilidade e regularidade geométrica na rede cristalina sólida. Um melhor empacotamento cristalino exige mais energia térmica para desestruturar a rede na fusão, resultando em pontos de fusão surpreendentemente elevados (como no caso do neopentano ou do benzeno)."
    },
    {
        "id": "q25",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT307",
        "objeto": "Comportamento Tensoativo e CMC",
        "enunciado": "Em soluções aquosas de surfactantes (como o laurilsulfato de sódio), a Concentração Micelar Crítica (CMC) representa um limiar fundamental a partir do qual:",
        "alternativas": {
            "A": "As moléculas individuais de tensoativo atingem a saturação da interface água-ar e passam a autoagregar-se espontaneamente na forma de micelas coloidais no seio da solução.",
            "B": "O sabão se decompõe liberando sódio elementar e hidróxido gasoso tóxico.",
            "C": "A água pura congela instantaneamente à temperatura ambiente por expulsão de calor.",
            "D": "Todas as forças intermoleculares do sistema transformam-se em ligações iônicas reversíveis.",
            "E": "Ocorre a precipitação total de polímeros insolúveis de alta massa molecular."
        },
        "gabarito": "A",
        "explicacao": "Abaixo da CMC, as moléculas de surfactante comportam-se como monômeros dispersos e concentram-se na superfície reduzindo a tensão superficial da água. Ao atingir a CMC, a superfície fica saturada e o sistema passa a formar micelas termodinamicamente favoráveis no interior da solução."
    },
    {
        "id": "q26",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT101",
        "objeto": "Comprimentos e Energias de Ligação",
        "enunciado": "Ao comparar as ligações carbono-carbono no etano ($\\text{CH}_3-\\text{CH}_3$), no eteno ($\\text{CH}_2=\\text{CH}_2$) e no benzeno ($\\text{C}_6\\text{H}_6$), as medidas cristalográficas mostram que o comprimento de ligação no anel benzênico é de $139\\text{ pm}$. Esse valor intermediário entre a ligação simples ($154\\text{ pm}$) e a dupla ($134\\text{ pm}$) comprova que:",
        "alternativas": {
            "A": "No benzeno, a ressonância deslocaliza os elétrons pi por todos os seis carbonos, tornando as seis ligações $\\text{C}-\\text{C}$ equivalentes e com ordem de ligação intermediária de aproximadamente 1,5.",
            "B": "O benzeno é uma mistura em equilíbrio dinâmico ultrarrápido de duas moléculas distintas que se alternam.",
            "C": "Três ligações no anel são simples longas e três são duplas curtas e estáticas no espaço.",
            "D": "O anel benzênico é formado por átomos de boro que alteram o tamanho da ligação.",
            "E": "A temperatura ambiente contrai os orbitais híbridos sp3 gerando ligações metálicas."
        },
        "gabarito": "A",
        "explicacao": "O benzeno não possui ligações simples e duplas alternadas estáticas; os elétrons $\pi$ estão completamente deslocalizados em um orbital anular contínuo. Todas as seis ligações $\\text{C}-\\text{C}$ têm exatamente o mesmo comprimento ($139\\text{ pm}$), correspondendo a uma ordem de ligação fracionária de 1,5."
    },
    {
        "id": "q27",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT207",
        "objeto": "Forças Intermoleculares e Solubilidade de Álcoois",
        "enunciado": "O metanol, o etanol e o propan-1-ol são infinitamente solúveis (miscíveis em qualquer proporção) em água pura a $25^\\circ\\text{C}$. Já o hexan-1-ol apresenta solubilidade em água de apenas cerca de $0,6\\text{ g/100 mL}$. Essa expressiva redução na solubilidade em água deve-se:",
        "alternativas": {
            "A": "Ao aumento do tamanho da cauda alquila apolar hidrofóbica de 6 carbonos, que desestabiliza a rede de ligações de hidrogênio da água (efeito hidrofóbico entropicamente desfavorável).",
            "B": "À quebra da ligação covalente carbono-oxigênio nos álcoois de cadeia mais longa.",
            "C": "À perda do caráter básico de Lewis do átomo de oxigênio da hidroxila.",
            "D": "Ao fato de o hexan-1-ol ser uma espécie gasosa à pressão atmosférica normal.",
            "E": "À diminuição da massa molar que impede a dispersão das moléculas no líquido."
        },
        "gabarito": "A",
        "explicacao": "Nos álcoois pequenos, a hidroxila polar predomina e forma pontes de hidrogênio com a água. A partir do butanol e pentanol, a longa cauda apolar não polarizável (hidrofóbica) não interage favoravelmente com a água e exige a organização de uma 'gaiola' de moléculas de água ao seu redor, o que é entropicamente desfavorável, reduzindo drasticamente a solubilidade."
    },
    {
        "id": "q28",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT101",
        "objeto": "Efeito do Caráter s na Eletronegatividade",
        "enunciado": "A eletronegatividade efetiva do átomo de carbono não é rigorosamente fixa, variando de acordo com o seu estado de hibridização. Ordenando os carbonos com hibridização $sp^3$, $sp^2$ e $sp$ em ordem crescente de eletronegatividade, obtém-se:",
        "alternativas": {
            "A": "$sp^3 < sp^2 < sp$.",
            "B": "$sp < sp^2 < sp^3$.",
            "C": "$sp^2 < sp < sp^3$.",
            "D": "$sp^3 = sp^2 = sp$.",
            "E": "$sp^2 < sp^3 < sp$."
        },
        "gabarito": "A",
        "explicacao": "Orbitais do tipo s são mais esféricos e mantêm os elétrons mais próximos do núcleo atômico positivo em comparação aos orbitais p. Portanto, quanto maior a fração de caráter s do híbrido ($sp = 50\\%$, $sp^2 = 33,3\\%$, $sp^3 = 25\\%$), mais fortemente o carbono atrai os elétrons da ligação, conferindo a ordem: $sp^3 < sp^2 < sp$."
    },
    {
        "id": "q29",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT207",
        "objeto": "Propriedades Térmicas de Aminas",
        "enunciado": "Considere três aminas isoméricas de fórmula molecular $\\text{C}_3\\text{H}_9\\text{N}$: propilamina (amina primária), etilmetilamina (amina secundária) e trimetilamina (amina terciária). A trimetilamina ferve a $3^\\circ\\text{C}$, enquanto a propilamina ferve a $48^\\circ\\text{C}$. A baixa temperatura de ebulição da trimetilamina explica-se porque:",
        "alternativas": {
            "A": "O átomo de nitrogênio da amina terciária não possui nenhum átomo de hidrogênio ligado a ele, impedindo a formação de ligações de hidrogênio intermoleculares entre si.",
            "B": "A trimetilamina é uma espécie iônica insolúvel que sublima espontaneamente a frio.",
            "C": "As ligações covalentes da propilamina rompem-se antes da transição para a fase vapor.",
            "D": "A trimetilamina é incapaz de interagir por forças de dipolo elétrico permanente.",
            "E": "O arranjo linear da propilamina neutraliza todas as suas cargas parciais."
        },
        "gabarito": "A",
        "explicacao": "Aminas primárias e secundárias possuem hidrogênios conectados diretamente ao eletronegativo nitrogênio ($\text{N}-\text{H}$), formando ligações de hidrogênio entre suas moléculas. A amina terciária (trimetilamina, $(\\text{CH}_3)_3\\text{N}$) não possui hidrogênios ligados ao nitrogênio; suas moléculas interagem apenas por dipolo permanente mais fraco, possuindo baixíssimo ponto de ebulição."
    },
    {
        "id": "q30",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT307",
        "objeto": "Comportamento de Fármacos e Solubilidade",
        "enunciado": "Fármacos contendo grupos amina (como a procaína ou o propranolol) são comercializados habitualmente sob a forma de seus sais de cloridrato (por exemplo, cloridrato de procaína) e não na forma de amina livre neutra. Essa modificação química tem como objetivo farmacotécnico primordial:",
        "alternativas": {
            "A": "Converter a molécula em uma espécie iônica altamente solúvel em água e em fluidos biológicos aquosos, facilitando sua administração injetável e absorção sistêmica.",
            "B": "Eliminar todos os carbonos da cadeia para impedir a metabolização hepática.",
            "C": "Transformar o fármaco em uma substância apolar volátil inalada como gás puro.",
            "D": "Aumentar a toxicidade seletiva contra hemácias e leucócitos saudáveis.",
            "E": "Evitar a degradação do vidro dos frascos hospitalares por ataques alcalinos."
        },
        "gabarito": "A",
        "explicacao": "Aminas livres de elevada massa molar são frequentemente insolúveis em água pura devido ao predomínio de esqueletos lipofílicos. A reação com ácido clorídrico ($\text{HCl}$) protona a amina, formando um sal de amônio quaternário ($\text{R}_3\text{NH}^+\\text{Cl}^-$) que se dissolve vigorosamente em água por interações íon-dipolo."
    },
    {
        "id": "q31",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT101",
        "objeto": "Tensões Angulares em Ciclos de Baeyer",
        "enunciado": "O ciclopentano não é completamente plano; ele adota conformações tridimensionais ligeiramente enrugadas conhecidas como conformações em 'envelope' ou 'meia-cadeira'. Essa deformação fora do plano ocorre para:",
        "alternativas": {
            "A": "Aliviar a tensão torsional decorrente do eclipsamento de dez ligações $\\text{C}-\\text{H}$ adjacentes que ocorreria se o anel fosse rigidamente plano.",
            "B": "Permitir a formação de ligações pi deslocalizadas entre os carbonos do anel.",
            "C": "Aumentar o momento dipolar para que a molécula torne-se polarizada como a água.",
            "D": "Forçar os ângulos internos a assumirem valores lineares de 180 graus.",
            "E": "Facilitar a quebra do anel com formação espontânea de gás metano."
        },
        "gabarito": "A",
        "explicacao": "Se o ciclopentano fosse perfeitamente plano, seus ângulos internos seriam de $108^\\circ$ (muito próximos dos $109,5^\\circ$ ideais), mas todos os hidrogênios vizinhos estariam eclipsados, gerando intensa tensão torsional (tensão de Pitzer). Dobrando um carbono fora do plano (conformação envelope), o ciclo reduz o eclipsamento com mínimo custo de tensão angular."
    },
    {
        "id": "q32",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT207",
        "objeto": "Polarizabilidade e Forças de London",
        "enunciado": "À medida que se desce no grupo dos halogênios, os pontos de ebulição dos haletos de alquila correspondentes (como $\\text{CH}_3\\text{F}$, $\\text{CH}_3\\text{Cl}$, $\\text{CH}_3\\text{Br}$ e $\\text{CH}_3\\text{I}$) aumentam continuamente. O conceito físico que explica o aumento das forças de atração no iodometano em relação ao fluorometano é a:",
        "alternativas": {
            "A": "Maior polarizabilidade da nuvem eletrônica do átomo de iodo, cujos elétrons mais externos e distantes do núcleo são facilmente deformados por moléculas vizinhas.",
            "B": "Menor raio atômico do iodo que concentra a carga elétrica positiva no centro.",
            "C": "Maior eletronegatividade do iodo que atrai os pares eletrônicos com maior vigor.",
            "D": "Capacidade do iodo de emitir radiação beta que aquece o meio intermolecular.",
            "E": "Formação de ligações covalentes intramoleculares duplas entre o carbono e o iodo."
        },
        "gabarito": "A",
        "explicacao": "A polarizabilidade mede a facilidade com que a distribuição de elétrons de um átomo ou molécula pode ser distorcida por um campo elétrico externo. O iodo possui muitos elétrons em camadas energéticas externas distantes do núcleo, tornando sua nuvem extremamente deformável (polarizável), gerando intensas forças de dispersão de London."
    },
    {
        "id": "q33",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT101",
        "objeto": "Geometria Molecular e Pares de Elétrons Livres",
        "enunciado": "A teoria da repulsão dos pares de elétrons da camada de valência (VSEPR) prevê que na molécula de água ($\\text{H}_2\\text{O}$) e na molécula de dimetiléter ($\\text{CH}_3-\\text{O}-\\text{CH}_3$), o átomo de oxigênio adota uma hibridização do tipo $sp^3$. No entanto, o ângulo de ligação $\\text{C}-\\text{O}-\\text{C}$ no éter ($111,7^\\circ$) é superior ao ângulo $\\text{H}-\\text{O}-\\text{H}$ na água ($104,5^\\circ$). Isso ocorre porque:",
        "alternativas": {
            "A": "Os dois grupos metila volumosos exercem repulsão estérica mútua entre si, forçando a abertura do ângulo de ligação para além do valor tetraédrico ideal.",
            "B": "O éter não possui pares de elétrons livres isolados sobre o oxigênio.",
            "C": "A ligação no éter adota hibridização linear sp com deslocalização aromática.",
            "D": "A água apresenta momento dipolar resultante absolutamente nulo no espaço.",
            "E": "O oxigênio do éter perdeu dois elétrons para os carbonos vizinhos."
        },
        "gabarito": "A",
        "explicacao": "Embora os dois pares de elétrons livres do oxigênio tendam a comprimir o ângulo de ligação (como ocorre na água, onde os minúsculos hidrogênios permitem o fechamento para $104,5^\\circ$), no dimetiléter os dois grupos metila ($- \\text{CH}_3$) são volumosos e repelem-se estericamente, forçando a abertura do ângulo para cerca de $112^\\circ$."
    },
    {
        "id": "q34",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT207",
        "objeto": "Pontes de Hidrogênio Intramoleculares vs Intermoleculares",
        "enunciado": "O 2-nitrofenol (*orto*-nitrofenol) e o 4-nitrofenol (*para*-nitrofenol) possuem a mesma massa molar e fórmula molecular $\\text{C}_6\\text{H}_5\\text{NO}_3$. No entanto, o *orto*-nitrofenol é volátil em corrente de vapor e ferve a $216^\\circ\\text{C}$, enquanto o *para*-nitrofenol decompõe-se próximo a $280^\\circ\\text{C}$ e é muito menos volátil. Essa marcante diferença física reside na formação de:",
        "alternativas": {
            "A": "Uma ligação de hidrogênio intramolecular no *orto*-nitrofenol, que impede sua associação com moléculas vizinhas, enquanto o *para*-nitrofenol realiza fortes ligações de hidrogênio intermoleculares.",
            "B": "Ligações covalentes iônicas insolúveis exclusivamente no isômero *orto*.",
            "C": "Forças de London descontroladas no *para*-nitrofenol que quebram o benzeno.",
            "D": "Polímeros lineares de alta densidade no isômero *orto* à temperatura ambiente.",
            "E": "Nuvens de elétrons pi estáticas que repelem o oxigênio atmosférico."
        },
        "gabarito": "A",
        "explicacao": "No *orto*-nitrofenol, a proximidade geométrica entre o grupo fenol ($- \\text{OH}$) e o grupo nitro ($- \\text{NO}_2$) adjacentes permite uma ligação de hidrogênio intramolecular fechando um anel de 6 membros; isso 'esconde' os grupos polares, diminuindo as forças intermoleculares. No *para*-nitrofenol, os grupos estão distantes, forçando extensas ligações de hidrogênio intermoleculares."
    },
    {
        "id": "q35",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT307",
        "objeto": "Biodisponibilidade e Regra de Lipinski",
        "enunciado": "A 'Regra dos Cinco' de Lipinski é amplamente utilizada no desenvolvimento de fármacos administrados por via oral. Um dos parâmetros físico-químicos avaliados é o coeficiente de partição octanol-água ($\\log P$), que quantifica a:",
        "alternativas": {
            "A": "Lipofilia relativa da molécula, medindo seu equilíbrio de solubilidade entre um solvente orgânico apolar (octan-1-ol) e a água polar.",
            "B": "Taxa de radioatividade residual do composto em meio líquido alcalino.",
            "C": "Velocidade instantânea de evaporação do fármaco à pressão de zero atmosfera.",
            "D": "Quantidade de ligações duplas conjugadas por unidade de massa molecular.",
            "E": "Constante de dissociação de complexos de coordenação com metais pesados."
        },
        "gabarito": "A",
        "explicacao": "O $\\log P$ é a razão de partição de uma substância entre octan-1-ol (que mimetiza as bicamadas lipídicas das membranas celulares) e água. Valores balanceados de $\\log P$ garantem que o fármaco seja solúvel nos fluidos aquosos do trato gastrintestinal e ao mesmo tempo permeável pelas membranas lipídicas das células."
    },
    {
        "id": "q36",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT101",
        "objeto": "Estruturas de Ressonância e Cargas Formais",
        "enunciado": "Ao se desenhar as estruturas de ressonância do íon fenolato ($\\text{C}_6\\text{H}_5\\text{O}^-$), observa-se que a carga negativa do oxigênio deslocaliza-se pelo anel aromático. As posições do anel benzênico que adquirem densidade de carga negativa por efeito de ressonância são preferencialmente:",
        "alternativas": {
            "A": "As posições *orto* e *para* (carbonos 2, 4 e 6 em relação ao oxigênio).",
            "B": "Exclusivamente as posições *meta* (carbonos 3 e 5).",
            "C": "Todos os seis carbonos do anel com exatamente a mesma densidade uniforme.",
            "D": "Apenas o carbono 1 diretamente ligado ao átomo de oxigênio.",
            "E": "Nenhum átomo de carbono recebe carga, permanecendo ela estática no oxigênio."
        },
        "gabarito": "A",
        "explicacao": "O par de elétrons do oxigênio forma uma ligação dupla com o carbono 1 do anel, forçando a deslocalização do par $\\pi$ do anel para as posições alternadas: *orto* (C2 e C6) e *para* (C4). As posições *meta* (C3 e C5) não recebem carga formal negativa nas formas canônicas de ressonância."
    },
    {
        "id": "q37",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT207",
        "objeto": "Efeito Indutivo na Polaridade e Acidez",
        "enunciado": "O ácido cloroacético ($\\text{Cl}-\\text{CH}_2-\\text{COOH}$) é um ácido consideravelmente mais forte ($pKa = 2,86$) do que o ácido acético ($\\text{CH}_3\\text{COOH}$, $pKa = 4,76$). Essa elevação na acidez é provocada fundamentalmente pelo:",
        "alternativas": {
            "A": "Efeito indutivo retirador de elétrons ($-I$) do átomo de cloro, que estabiliza a base conjugada (ânion carboxilato) dispersando sua carga negativa.",
            "B": "Efeito mesomérico doador de elétrons do grupo metila na carboxila.",
            "C": "Aumento do volume da cadeia que impede a hidratação do próton em água.",
            "D": "Fato de o cloro ligar-se diretamente ao hidrogênio ácido da hidroxila.",
            "E": "Cancelamento do momento dipolar da molécula de ácido cloroacético."
        },
        "gabarito": "A",
        "explicacao": "O átomo de cloro é muito eletronegativo e retira densidade eletrônica através das ligações sigma (efeito indutivo retirador, $-I$). Isso enfraquece a ligação $\\text{O}-\\text{H}$ e deslocaliza a carga negativa do ânion cloroacetato formado após a ionização, aumentando significativamente a estabilidade da base conjugada."
    },
    {
        "id": "q38",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT307",
        "objeto": "Transmissão da Cor e Conjugação Eletrônica",
        "enunciado": "O betacaroteno, pigmento responsável pela intensa coloração alaranjada de cenouras e abóboras, é uma molécula constituída por 40 átomos de carbono e 11 ligações duplas conjugadas alternadas. A absorção de luz no espectro visível (e consequente surgimento de cor) decorre do fato de que a extensa conjugação de ligações duplas:",
        "alternativas": {
            "A": "Diminui a diferença de energia entre o orbital molecular ocupado de maior energia (HOMO) e o orbital desocupado de menor energia (LUMO), permitindo a excitação eletrônica por fótons de luz visível.",
            "B": "Aumenta a energia de ionização impedindo a absorção de qualquer onda eletromagnética.",
            "C": "Transforma todas as ligações de hidrogênio em ligações triplas estáveis.",
            "D": "Reflete a luz ultravioleta na forma de radiação gama de alta intensidade.",
            "E": "Cria um campo elétrico polarizado estático que absorve moléculas de água pura."
        },
        "gabarito": "A",
        "explicacao": "À medida que o número de ligações duplas conjugadas alternadas aumenta em um polieno, os orbitais moleculares $\\pi$ deslocalizados desdobram-se em níveis muito próximos. A lacuna energética (gap HOMO-LUMO, $\\Delta E$) diminui até atingir a faixa de energia dos fótons da luz visível (na região azul-violeta), refletindo o comprimento de onda complementar alaranjado."
    },
    {
        "id": "q39",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT101",
        "objeto": "Hiperconjugação e Estabilidade de Carbocátions",
        "enunciado": "A estabilidade relativa dos carbocátions alquila segue a ordem decrescente: terciário > secundário > primário > metila. O mecanismo eletrônico estabilizador primário que atua sobre o carbocátion terciário é a:",
        "alternativas": {
            "A": "Hiperconjugação, que consiste na sobreposição deslocalizadora entre os orbitais sigma $\\text{C}-\\text{H}$ das metilas vizinhas e o orbital $p$ vazio do carbono deficiente em elétrons.",
            "B": "Ligação iônica intramolecular que doa pares de nêutrons livres ao carbocátion.",
            "C": "Inversão geométrica que transforma o carbono $sp^2$ em um arranjo octaédrico com nove elétrons.",
            "D": "Expulsão espontânea de radicais metila mantendo a carga neutra no centro.",
            "E": "Formação de ligações pi simétricas com o hidrogênio do solvente aprótico."
        },
        "gabarito": "A",
        "explicacao": "A hiperconjugação envolve a interação do orbital $p$ desocupado do carbocátion com orbitais moleculares $\sigma$ vizinhos ($\text{C}-\text{H}$ ou $\text{C}-\text{C}$). No carbocátion terciário existem 9 ligações $\text{C}-\text{H}$ adjacentes capazes de dispersar a carga positiva por hiperconjugação, conferindo-lhe estabilidade máxima."
    },
    {
        "id": "q40",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT207",
        "objeto": "Forças Intermoleculares e Volatilidade",
        "enunciado": "Considere o propano-1,2,3-triol (glicerol ou glicerina, $\\text{C}_3\\text{H}_8\\text{O}_3$). Esse líquido apresenta densidade elevada ($1,26\\text{ g/cm}^3$), altíssima viscosidade e ponto de ebulição extremamente alto ($290^\\circ\\text{C}$). Essas propriedades físicas singulares do glicerol são explicadas pela:",
        "alternativas": {
            "A": "Presença de três grupos hidroxila alcoólicos em uma cadeia pequena, estruturando uma rede tridimensional excepcionalmente densa e extensa de ligações de hidrogênio intermoleculares.",
            "B": "Existência de ligações covalentes simples que se rompem à temperatura ambiente gerando atrito térmico.",
            "C": "Natureza apolar simétrica de suas moléculas lineares que se comportam como cristais metálicos.",
            "D": "Formação de radicais livres altamente reativos que polimerizam a água circundante.",
            "E": "Ausência total de orbitais híbridos nos átomos de oxigênio de sua estrutura."
        },
        "gabarito": "A",
        "explicacao": "Com três grupos hidroxila ($- \\text{OH}$) conectados a cada um dos três átomos de carbono, cada molécula de glicerol pode agir simultaneamente como doadora e aceptora de até seis ligações de hidrogênio, tecendo uma malha tridimensional extraordinariamente coesa e viscosa."
    },

    # =========================================================================
    # NÍVEL DIFÍCIL (q41 a q60) - COM SCAFFOLDING OBRIGATÓRIO
    # =========================================================================
    {
        "id": "q41",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT101",
        "objeto": "Energias Conformacionais e Tensão de Torção",
        "enunciado": "A rotação em torno da ligação simples carbono-carbono central do butano ($\text{n-butano}$) gera conformações espaciais com diferentes energias potenciais: anti-periplanar (ângulo diedro de $180^\\circ$), eclipsada parcial (diedro de $120^\\circ$), gauche (diedro de $60^\\circ$) e eclipsada total/sin-periplanar (diedro de $0^\\circ$). Ao analisar a estabilidade conformacional do butano, determine a conformação de menor energia absoluta e a conformação de maior energia potencial, justificando com base nas interações estéricas e torsionais:",
        "alternativas": {
            "A": "A conformação de menor energia é a anti-periplanar (mínima repulsão estérica entre as duas metilas volumosas a $180^\\circ$) e a de maior energia é a sin-periplanar/eclipsada total (máxima repulsão estérica e torsional com sobreposição frontal das duas metilas a $0^\\circ$).",
            "B": "A conformação de menor energia é a eclipsada total e a de maior energia é a conformação gauche.",
            "C": "A conformação de menor energia é a gauche devido à formação de pontes de hidrogênio entre as metilas apolares.",
            "D": "Todas as quatro conformações possuem rigorosamente a mesma energia de Gibbs em solução.",
            "E": "A conformação anti-periplanar é a de maior energia potencial devido à proximidade forçada dos grupos metila."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Análise da conformação anti-periplanar ($180^\\circ$): As duas metilas volumosas terminais encontram-se o mais afastadas possível no espaço tridimensional (diedro de $180^\\circ$). Todas as ligações $\\text{C}-\\text{H}$ e $\\text{C}-\\text{C}$ estão alternadas, eliminando a tensão torsional e minimizando o impedimento estérico (mínimo global de energia).\n- **Etapa 2:** Análise da conformação sin-periplanar ($0^\\circ$): As duas volumosas metilas estão forçadas a colidir frontalmente no mesmo plano (diedro de $0^\\circ$), sobrepondo suas nuvens de van der Waals e acumulando tensão de eclipsamento torsional somada à extrema repulsão estérica (máximo global de energia, cerca de $19\\text{ kJ/mol}$ acima da anti)."
    },
    {
        "id": "q42",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT104",
        "objeto": "Momento Dipolar e Geometria Molecular",
        "enunciado": "Avalie a polaridade molecular das substâncias: dióxido de carbono ($\\text{CO}_2$), água ($\\text{H}_2\\text{O}$), trifluoreto de boro ($\\text{BF}_3$), amônia ($\\text{NH}_3$) e diclorometano ($\\text{CH}_2\\text{Cl}_2$). Determine quais dessas moléculas são estritamente apolares (momento dipolar resultante nulo) e explique o papel da geometria e dos pares isolados nesse resultado:",
        "alternativas": {
            "A": "Apenas $\\text{CO}_2$ e $\\text{BF}_3$ são apolares; o $\\text{CO}_2$ possui geometria linear com vetores opostos que se cancelam, e o $\\text{BF}_3$ possui geometria trigonal plana perfeita a $120^\\circ$ cujos três dipolos somam zero.",
            "B": "Apenas $\\text{H}_2\\text{O}$ e $\\text{NH}_3$ são apolares devido à simetria esférica dos elétrons de valência.",
            "C": "Todas as cinco moléculas são polares devido à diferença de eletronegatividade entre os átomos.",
            "D": "Apenas o $\\text{CH}_2\\text{Cl}_2$ é apolar por apresentar quatro ligantes simétricos tetraédricos.",
            "E": "Nenhuma molécula que possua átomos de flúor ou oxigênio pode ter momento dipolar resultante nulo."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Análise das espécies com simetria completa de cancelamento: No $\\text{CO}_2$, a geometria é linear ($180^\\circ$) sem pares isolados no carbono central; os dois dipolos $\\text{C}=\\text{O}$ de igual magnitude anulam-se ($\mu_{\\text{total}} = 0$). No $\\text{BF}_3$, a geometria é trigonal plana ($120^\\circ$) sem par livre no boro; a resultante vetorial dos três dipolos $\\text{B}-\\text{F}$ é rigorosamente zero ($\mu_{\\text{total}} = 0$).\n- **Etapa 2:** Análise das espécies com resultante não nula: $\\text{H}_2\\text{O}$ é angular ($104,5^\\circ$) com dois pares livres; $\\text{NH}_3$ é piramidal ($107^\\circ$) com um par livre; e $\\text{CH}_2\\text{Cl}_2$ é tetraédrica assimétrica com ligantes desiguais (dois H e dois Cl). Em todas essas três, a resultante vetorial é diferente de zero, sendo moléculas polares."
    },
    {
        "id": "q43",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT207",
        "objeto": "Efeito Hidrofóbico e Termodinâmica de Solvatação",
        "enunciado": "A dissolução de um hidrocarboneto apolar como o metano em água pura a $25^\\circ\\text{C}$ apresenta uma variação de entalpia ligeiramente negativa ou próxima de zero ($\\Delta H^\\circ \\approx 0$), mas a variação de energia livre de Gibbs é francamente positiva ($\\Delta G^\\circ > 0$), tornando o processo termodinamicamente não espontâneo e justificando a insolubilidade dos hidrocarbonetos. O fator termodinâmico preponderante que impõe essa insolubilidade reside na:",
        "alternativas": {
            "A": "Variação de entropia desfavorável e fortemente negativa ($\\Delta S^\\circ < 0$), provocada pela organização das moléculas de água em uma estrutura rígida e altamente ordenada ('gaiola de clatrato') ao redor do soluto apolar.",
            "B": "Absorção endotérmica maciça de calor com $\\Delta H^\\circ > 5000\\text{ kJ/mol}$ que congela a solução.",
            "C": "Ruptura irreversível das ligações covalentes da molécula de água.",
            "D": "Formação de bolhas de gás hélio supercrítico que expulsam o hidrocarboneto.",
            "E": "Diminuição da constante dielétrica que anula a gravidade local no tubo de ensaio."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Termodinâmica do efeito hidrofóbico: Pela equação fundamental $\\Delta G^\\circ = \\Delta H^\\circ - T\\Delta S^\\circ$, para que a dissolução seja não espontânea ($\\Delta G^\\circ > 0$) com $\\Delta H^\\circ \\le 0$, o termo entrópico $-T\\Delta S^\\circ$ deve ser expressivamente positivo, o que requer $\\Delta S^\\circ < 0$.\n- **Etapa 2:** Origem microscópica da queda de entropia: Para manter suas pontes de hidrogênio sem interagir favoravelmente com o soluto apolar inerte, as moléculas de água líquida reorientam-se e imobilizam-se formando uma estrutura ordenada semelhante ao gelo (gaiola de solvatação ou clatrato) ao redor da molécula apolar. Essa perda severa de liberdade conformacional da água impõe um custo entrópico desfavorável que repele o hidrocarboneto."
    },
    {
        "id": "q44",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT101",
        "objeto": "Equilíbrio Conformacional em Ciclo-hexanos Dissubstituídos",
        "enunciado": "Considere o *trans*-1,4-dimetilciclo-hexano e o *cis*-1,4-dimetilciclo-hexano. Ao se analisar o equilíbrio conformacional em cadeira de ambos os isômeros, conclui-se corretamente sobre suas conformações preferenciais que:",
        "alternativas": {
            "A": "O isômero *trans*-1,4 adota majoritariamente a conformação diequatorial (1e, 4e), tornando-o termodinamicamente mais estável que o isômero *cis*-1,4, que é obrigado a manter uma metila axial e outra equatorial (1a, 4e) em qualquer conformação cadeira.",
            "B": "O isômero *cis*-1,4 é mais estável porque pode colocar as duas metilas simultaneamente em posições equatoriais.",
            "C": "Ambos os isômeros possuem energias absolutamente idênticas com 50% de metilas axiais.",
            "D": "O isômero *trans*-1,4 prefere a conformação diaxial (1a, 4a) para escapar da repulsão do solvente.",
            "E": "Nenhum ciclo-hexano dissubstituído pode atingir conformação cadeira estável sem romper ligações C-C."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Análise do *trans*-1,4-dimetilciclo-hexano: Na posição *trans*, um grupo aponta para cima e o outro para baixo. Na cadeira, isso corresponde às conformações (1e, 4e) ou (1a, 4a). A conformação diequatorial (1e, 4e) alivia simultaneamente todas as interações 1,3-diaxiais para ambas as metilas, correspondendo a um mínimo de energia extremamente favorável.\n- **Etapa 2:** Análise do *cis*-1,4-dimetilciclo-hexano: Na posição *cis*, ambos os grupos apontam para o mesmo lado. Na cadeira, uma posição é necessariamente axial e a outra é equatorial (1e, 4a $\\rightleftharpoons$ 1a, 4e). Como não é possível ter as duas metilas simultaneamente equatoriais no isômero *cis*, ele acumula a tensão estérica de uma metila axial, possuindo maior energia livre que o isômero *trans* diequatorial."
    },
    {
        "id": "q45",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT307",
        "objeto": "Interações Moleculares em Biomoléculas (DNA)",
        "enunciado": "A estabilidade conformacional da dupla hélice do DNA é garantida pelo emparelhamento específico das bases nitrogenadas heterocíclicas aromáticas no interior da estrutura. O par adenina-timina ($A-T$) e o par guanina-citosina ($G-C$) unem-se por ligações de hidrogênio e empilhamento pi ($\\pi$-stacking). Avalie as etapas que determinam a força de ligação relativa entre esses pares:",
        "alternativas": {
            "A": "O par $G-C$ é estabilizado por três ligações de hidrogênio intermoleculares com arranjo de doador/aceptor perfeitamente complementar, enquanto o par $A-T$ une-se por apenas duas ligações de hidrogênio; logo, regiões ricas em $G-C$ exigem maior temperatura de desnaturação térmica ($T_m$).",
            "B": "O par $A-T$ possui quatro ligações de hidrogênio e por isso exige o dobro de energia para ser desnaturado que o par $G-C$.",
            "C": "Ambos os pares estabelecem exclusivamente ligações iônicas com os íons magnésio da água.",
            "D": "O emparelhamento é mantido apenas por forças de dispersão de London sem nenhuma ligação de hidrogênio.",
            "E": "A timina forma ligações covalentes irreversíveis com a guanina desestabilizando a cromatina celular."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Estequiometria das ligações de hidrogênio nas bases: O par guanina-citosina forma três ligações de hidrogênio intermoleculares ($\text{N}-\text{H}\\cdots\\text{O}$, $\text{N}-\text{H}\\cdots\\text{N}$ e $\text{O}\\cdots\\text{H}-\\text{N}$). Em contrapartida, o par adenina-timina forma apenas duas ligações de hidrogênio ($\text{N}-\text{H}\\cdots\\text{O}$ e $\text{N}\\cdots\\text{H}-\\text{N}$).\n- **Etapa 2:** Temperatura de desnaturação ($T_m$): Como a dissociação do par $G-C$ requer o rompimento de mais uma ponte de hidrogênio somado ao seu empilhamento aromático $\\pi$ favorável, fragmentos de DNA com alto teor de $G-C$ possuem temperatura de fusão térmica ($T_m$) consideravelmente mais alta do que sequências ricas em $A-T$."
    },
    {
        "id": "q46",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT101",
        "objeto": "Efeito de Deslocalização e Aromaticidade de Hückel",
        "enunciado": "A Regra de Hückel estabelece que sistemas monocíclicos coplanares conjugados que contenham $(4n+2)$ elétrons pi ($\pi$), onde $n$ é um número inteiro não negativo ($n = 0, 1, 2, \\dots$), possuem estabilidade aromática especial. Avalie o ciclopropenil cátion (anel de 3 membros com 1 dupla e carga positiva), o ciclopentadienil ânion (anel de 5 membros com 2 duplas e 1 par livre aniônico) e o ciclo-octatetraeno (anel de 8 membros com 4 duplas alternadas) quanto à aromaticidade:",
        "alternativas": {
            "A": "O cátion ciclopropenil possui 2 elétrons $\pi$ ($n=0$) e o ânion ciclopentadienil possui 6 elétrons $\pi$ ($n=1$), sendo ambos aromáticos e muito estáveis; o ciclo-octatetraeno possui 8 elétrons $\pi$ (regra $4n$, antiaromático se plano), adotando uma conformação não plana em forma de 'banheira' para evitar a antiaromaticidade.",
            "B": "Todos os três compostos são rigidamente aromáticos planos com $n=2$.",
            "C": "O ciclo-octatetraeno é o mais aromático de todos por apresentar o maior número de ligações duplas.",
            "D": "Nenhum composto que contenha cargas elétricas positivas ou negativas pode ser classificado como aromático.",
            "E": "O ânion ciclopentadienil é instável e decompõe-se espontaneamente por possuir 4 elétrons de valência."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Aplicação da Regra de Hückel nos íons cíclicos: O cátion ciclopropenil tem 2 elétrons $\pi$ doando para o ciclo de 3 carbonos $sp^2$ ($4(0)+2 = 2$), satisfazendo Hückel (aromático). O ânion ciclopentadienil possui duas duplas (4 elétrons $\pi$) mais o par livre do carbono desprotonado em orbital $p$ (2 elétrons), totalizando 6 elétrons $\pi$ ($4(1)+2 = 6$), sendo planar e intensamente aromático.\n- **Etapa 2:** Comportamento conformacional do ciclo-octatetraeno: Com 8 elétrons $\pi$, se fosse plano, ele conteria $4n$ elétrons ($n=2$), sendo desestabilizado por antiaromaticidade. Para escapar dessa instabilidade, o anel flexibiliza-se e adota uma conformação tridimensional em banheira (não planar), que desacopla os orbitais $p$ vizinhos e o torna não aromático, comportando-se como um polieno comum."
    },
    {
        "id": "q47",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT207",
        "objeto": "Acidez de Fenóis Substituídos e Efeitos Eletrônicos",
        "enunciado": "O fenol comum apresenta $pKa = 9,95$. A introdução de grupos substituintes no anel aromático altera drasticamente sua constante de acidez. Comparando-se o 4-nitrofenol ($pKa = 7,15$) e o 4-metoxifenol ($pKa = 10,20$), justifique detalhadamente a variação nos valores de pKa:",
        "alternativas": {
            "A": "O grupo nitro ($- \\text{NO}_2$) na posição *para* exerce fortes efeitos indutivo e de ressonância retiradores de elétrons, dispersando a carga negativa do fenolato por sobre seus oxigênios e aumentando a acidez; já o grupo metóxi ($- \\text{OCH}_3$) atua por efeito mesomérico doador de elétrons (+M), desestabilizando o ânion fenolato e diminuindo a acidez.",
            "B": "O grupo nitro é um doador de elétrons que fecha as ligações covalentes do fenol.",
            "C": "O grupo metóxi destrói a ressonância do anel benzeno tornando o fenol um hidrocarboneto apolar.",
            "D": "Ambos os grupos aumentam a basicidade do oxigênio eliminando a dissociação ácida em água.",
            "E": "O pKa menor do 4-nitrofenol decorre da sua menor massa molar relativa."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Efeito do grupo nitro na posição *para*: O grupo nitro é fortemente retirador de densidade eletrônica por efeito indutivo ($-I$) e, crucialmente, por ressonância ($-M$). Ao desprotonar o 4-nitrofenol, o ânion resultante tem uma forma de ressonância adicional de altíssima estabilidade na qual a carga negativa fica alocada diretamente sobre os átomos de oxigênio do grupo nitro, estabilizando a base conjugada e elevando a acidez ($pKa$ cai para 7,15).\n- **Etapa 2:** Efeito do grupo metóxi na posição *para*: O oxigênio do metóxi possui pares de elétrons livres que injetam densidade eletrônica no anel por efeito mesomérico ($+M$). Essa repulsão intensifica a carga negativa sobre o oxigênio do fenolato, desestabilizando a base conjugada e enfraquecendo o ácido ($pKa$ sobe para 10,20)."
    },
    {
        "id": "q48",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT101",
        "objeto": "Energia de Ressonância e Calor de Hidrogenação",
        "enunciado": "O calor molar de hidrogenação catalítica do ciclo-hexeno (1 dupla ligação) a ciclo-hexano é de cerca de $-120\\text{ kJ/mol}$. Se o benzeno correspondesse rigorosamente a um hipotético ciclo-hexatrieno com 3 duplas ligações isoladas e localizadas, seu calor de hidrogenação esperado seria de $-360\\text{ kJ/mol}$ ($3 \\times -120$). No entanto, o valor experimental medido para a hidrogenação completa do benzeno é de apenas $-208\\text{ kJ/mol}$. A diferença de $152\\text{ kJ/mol}$ entre o valor teórico e o experimental é definida como:",
        "alternativas": {
            "A": "A energia de ressonância (ou energia de estabilização aromática) do benzeno, que demonstra que o sistema de elétrons pi deslocalizados possui conteúdo entálpico muito menor e maior estabilidade termodinâmica do que três duplas isoladas.",
            "B": "A energia de ativação necessária para iniciar a quebra homolítica de ligações C-H no escuro.",
            "C": "O calor latente de fusão do platô endotérmico do grafite cristalino.",
            "D": "A energia de repulsão eletrostática entre os elétrons sigma dos hidrogênios terminais.",
            "E": "O trabalho mecânico de expansão dos gases de hidrogênio à temperatura ambiente."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Comparação dos calores de hidrogenação teórico e experimental: O modelo clássico de Kekulé prevê: $\\Delta H_{\\text{teor}} = 3 \\times (-120\\text{ kJ/mol}) = -360\\text{ kJ/mol}$. O valor medido no calorímetro é $\\Delta H_{\\text{exp}} = -208\\text{ kJ/mol}$.\n- **Etapa 2:** Cálculo e significado físico da energia de ressonância: A diferença: $|-360 - (-208)| = 152\\text{ kJ/mol}$ (ou $\\approx 36\\text{ kcal/mol}$). O benzeno real libera muito menos calor do que o previsto porque ele já se encontra em um patamar de energia potencial significativamente mais baixo e estável graças à deslocalização aromática contínua dos elétrons $\\pi$ pelo anel."
    },
    {
        "id": "q49",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT207",
        "objeto": "Efeito da Solvatação na Basicidade de Aminas",
        "enunciado": "Em fase gasosa isolada (sem solvente), a basicidade das aminas alifáticas segue estritamente a ordem de doação indutiva dos grupos alquila: terciária > secundária > primária > amônia. Entretanto, em solução aquosa, a ordem de basicidade anômala observada experimentalmente é: secundária > primária > terciária > amônia. A razão termodinâmica para a amina terciária ser menos básica em água do que a secundária reside no(a):",
        "alternativas": {
            "A": "Efeito estérico e menor grau de solvatação do cátion amônio terciário por ligações de hidrogênio com a água, já que o íon $\\text{R}_3\\text{NH}^+$ possui apenas um hidrogênio disponível para solvatação, enquanto o secundário $\\text{R}_2\\text{NH}_2^+$ possui dois.",
            "B": "Quebra das ligações de carbono da amina terciária por hidrólise ácida espontânea.",
            "C": "Incapacidade da amina secundária de formar pares de elétrons livres no nitrogênio.",
            "D": "Ausência de momentos dipolares permanentes nas aminas primárias em meio polar.",
            "E": "Precipitação imediata das aminas terciárias sob a forma de polímeros iônicos insolúveis."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Competição entre efeito indutivo e solvatação aquosa: O efeito indutivo doador de elétrons ($+I$) dos grupos alquila aumenta a densidade de carga no nitrogênio e favorece a protonação na ordem $3^\\circ > 2^\\circ > 1^\\circ$.\n- **Etapa 2:** Estabilização por solvatação do cátion conjugado: O cátion amônio formado após a protonação é estabilizado termodinamicamente por pontes de hidrogênio com as moléculas de água do meio. O cátion da amina primária ($\text{RNH}_3^+$) faz 3 pontes; o da secundária ($\text{R}_2\text{NH}_2^+$) faz 2 pontes; e o da terciária ($\text{R}_3\text{NH}^+$) faz apenas 1 ponte e sofre severo impedimento estérico dos três grupos volumosos. O balanço ótimo entre efeito indutivo favorável e boa solvatação aquosa torna a amina secundária a base mais forte em água."
    },
    {
        "id": "q50",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT101",
        "objeto": "Hibridização e Geometria de Intermediários Radicais",
        "enunciado": "Considere a estrutura eletrônica e a geometria molecular do radical metila ($\\text{CH}_3^\\bullet$), do carbocátion metila ($\\text{CH}_3^+$) e do carbânion metila ($\\text{CH}_3^-$). Avalie os estados de hibridização do átomo central de carbono e suas respectivas geometrias espaciais:",
        "alternativas": {
            "A": "O carbocátion $\\text{CH}_3^+$ é $sp^2$ planar ($120^\\circ$) com orbital $p$ vazio; o radical $\\text{CH}_3^\\bullet$ é planar ou quase planar ($sp^2$) com o elétron desemparelhado em orbital $p$; e o carbânion $\\text{CH}_3^-$ é $sp^3$ piramidal trigonal ($107^\\circ$) com o par de elétrons não compartilhado no orbital híbrido.",
            "B": "Todos os três intermediários adotam rigorosamente geometria tetraédrica regular $sp^3$.",
            "C": "O carbânion é perfeitamente linear $sp$ com ângulo de 180 graus entre as ligações C-H.",
            "D": "O carbocátion é esférico com elétrons girando em torno de um núcleo sem orbitais.",
            "E": "O radical livre metila é octaédrico devido à presença de seis elétrons pi em rotação."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Estrutura do carbocátion e do radical: O carbocátion $\\text{CH}_3^+$ possui 3 pares de elétrons ligantes e nenhuma sobra eletrônica (3 domínios eletrônicos); adota hibridização $sp^2$, geometria trigonal plana e ângulo de $120^\\circ$ com o orbital $p_z$ desocupado. O radical $\\text{CH}_3^\\bullet$ tem 3 pares ligantes e 1 elétron desemparelhado em orbital $p$, assumindo geometria praticamente planar $sp^2$.\n- **Etapa 2:** Estrutura do carbânion: O carbânion $\\text{CH}_3^-$ possui 3 pares ligantes e 1 par de elétrons livres isolado (4 domínios eletrônicos tetraédricos); adota hibridização $sp^3$ com geometria piramidal trigonal similar à amônia (ângulo $\\approx 107^\\circ$ devido à repulsão exercida pelo par isolado)."
    },
    {
        "id": "q51",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT307",
        "objeto": "Polimorfismo Cristalino e Biodisponibilidade",
        "enunciado": "Muitos fármacos orgânicos sólidos (como o ritonavir e o paracetamol) exibem o fenômeno do polimorfismo cristalino, existindo em diferentes formas cristalinas (polimorfos) ou como sólido amorfo. Esse comportamento de estado sólido é de extrema relevância na farmacologia porque:",
        "alternativas": {
            "A": "Diferentes arranjos de empacotamento intermolecular na rede cristalina conferem energias reticulares distintas, alterando significativamente a solubilidade, a velocidade de dissolução e a biodisponibilidade oral do medicamento no organismo.",
            "B": "O polimorfismo altera a fórmula molecular do fármaco transformando-o em uma proteína insolúvel.",
            "C": "Polimorfos amorfos emitem radiação alfa que esteriliza o trato gastrintestinal do paciente.",
            "D": "A presença de redes cristalinas distintas impede que o fármaco seja pesado na balança analítica.",
            "E": "Diferentes polimorfos convertem instantaneamente todas as ligações covalentes em ligações metálicas."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Definição física de polimorfismo: Polimorfos são sólidos que possuem a mesmíssima composição química molecular, mas que se arranjam em redes cristalinas tridimensionais geométricas distintas devido a diferentes interações de van der Waals e redes de ligações de hidrogênio.\n- **Etapa 2:** Impacto termodinâmico na dissolução: A forma metaestável (de menor energia de rede cristalina) ou a forma amorfa exige menos energia para desestruturar a rede sólida, dissolvendo-se muito mais rapidamente no fluido estomacal e atingindo concentrações plasmáticas terapêuticas superiores em comparação à forma estável de empacotamento denso."
    },
    {
        "id": "q52",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT101",
        "objeto": "Tensões Angulares de Baeyer vs Tensão Torsional",
        "enunciado": "A energia de combustão por unidade de grupo metileno ($- \\text{CH}_2-$) em cicloalcanos permite quantificar com exatidão a tensão total de anel em relação ao ciclo-hexano (que possui tensão nula). O ciclobutano apresenta tensão total de anel de cerca de $110\\text{ kJ/mol}$. Para minimizar essa tensão, a molécula de ciclobutano adota uma conformação:",
        "alternativas": {
            "A": "Levemente dobrada ou 'em borboleta' (ângulo diedro de aproximadamente $25^\\circ$ fora do plano), que sacrifica um pouco de ângulo interno em troca de uma grande diminuição da tensão de eclipsamento de suas oito ligações $\\text{C}-\\text{H}$.",
            "B": "Perfeitamente plana e quadrada regular com ângulos rígidos de 90 graus exatos.",
            "C": "Linear aberta com eliminação contínua de duas moléculas de gás hidrogênio.",
            "D": "Em formato de cadeira perfeita idêntica à do ciclo-hexano de seis carbonos.",
            "E": "Esférica sem orbitais moleculares direcionados no espaço tridimensional."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Tensão em um ciclobutano plano: Se fosse perfeitamente quadrado e plano, os ângulos internos seriam de $90^\\circ$ (desvio de quase $20^\\circ$ do ângulo tetraédrico de $109,5^\\circ$), e todos os 8 átomos de hidrogênio estariam estritamente eclipsados, gerando severa tensão torsional (tensão de Pitzer).\n- **Etapa 2:** Dobramento conformacional fora do plano: Ao dobrar-se em conformação de borboleta (diedro de $\\approx 25^\\circ$), o ângulo interno fecha ligeiramente para cerca de $88^\\circ$ (pequeno aumento na tensão angular de Baeyer), mas os hidrogênios tornam-se parcialmente alternados. O alívio drástico da tensão torsional compensa o leve custo angular, minimizando a energia global da molécula."
    },
    {
        "id": "q53",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT207",
        "objeto": "Forças Intermoleculares e Cristais Líquidos",
        "enunciado": "Os cristais líquidos termotrópicos, fundamentais na fabricação de telas de exibição visual (displays de LCD), são constituídos por compostos orgânicos que exibem um estado intermediário da matéria (mesofase) entre o sólido cristalino ordenado e o líquido isotrópico. As características estruturais e intermoleculares típicas requeridas para que uma molécula apresente comportamento nemático de cristal líquido são:",
        "alternativas": {
            "A": "Estrutura molecular alongada, rígida e filamentar (forma de bastonete), com núcleos aromáticos conjugados e extremidades polares e apolares que conferem anisotropia às forças atrativas intermoleculares.",
            "B": "Geometria perfeitamente esférica e flexível desprovida de qualquer momento dipolar permanente.",
            "C": "Estrutura iônica exclusivamente inorgânica sem átomos de carbono ou ligações sigma.",
            "D": "Presença de cadeias ramificadas globulares que se repelem por atrito aerodinâmico.",
            "E": "Propriedade de sublimação instantânea em contato com o ar ambiente à temperatura corporal."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Requisitos geométricos da mesofase: Moléculas que geram cristais líquidos termotrópicos necessitam de forte anisotropia geométrica (formato de bastonete rígido ou disco plano). Geralmente possuem anéis benzênicos conectados diretamente ou por pontes rígidas ($\text{C}\\equiv\\text{C}$, $\text{N}=\text{N}$, ésteres trans).\n- **Etapa 2:** Anisotropia das forças intermoleculares: As atrações dipolares e de dispersão são muito mais intensas ao longo do comprimento paralelo das moléculas do que transversalmente. Isso permite que elas fluam como um líquido mantendo orientação direcional paralela mútua ordenada no espaço (fase nemática)."
    },
    {
        "id": "q54",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT101",
        "objeto": "Efeito Anomérico em Carboidratos",
        "enunciado": "Na química dos carboidratos, ao se analisar as formas piranosídicas cíclicas de seis membros (como nos derivados da D-glicose), grupos eletronegativos ligados ao carbono anomérico (C1) frequentemente preferem adotar a posição axial em vez da posição equatorial termodinamicamente esperada por impedimento estérico. Essa anomalia conformacional é conhecida como efeito anomérico e decorre da:",
        "alternativas": {
            "A": "Estabilização por hiperconjugação entre um par de elétrons livres do heteroátomo de oxigênio do anel e o orbital antiligante sigma estirado ($\\sigma^*$) da ligação carbono-substituinte axial adjacente.",
            "B": "Repulsão magnética gerada pelos núcleos de hidrogênio da água de hidratação.",
            "C": "Quebra homolítica reversível da ligação glicosídica em meio fortemente básico.",
            "D": "Formação de uma ponte de hidrogênio com o solvente hexano apolar.",
            "E": "Fusão quântica dos orbitais d do carbono central em arranjo octaédrico."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Geometria dos orbitais no carbono anomérico: No anel de piranose, o oxigênio possui um par de elétrons não ligante em um orbital $2p$ ou $sp^3$. Quando o substituinte eletronegativo (como $- \\text{OMe}$ ou $- \\text{Cl}$) está na posição axial, o orbital antiligante $\\sigma^*$ da ligação $\\text{C}-\\text{X}$ fica perfeitamente coplanar e anti-periplanar em relação a esse orbital do oxigênio.\n- **Etapa 2:** Doação estabilizadora por hiperconjugação: O par de elétrons livres do oxigênio deslocaliza-se para dentro do orbital vazio $\\sigma^*_{\\text{C}-\\text{X}}$ ($n \\to \\sigma^*$), liberando energia e encurtando a ligação $\\text{C}-\\text{O}$ do anel. Esse ganho eletrônico supera o pequeno custo estérico da posição axial."
    },
    {
        "id": "q55",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT207",
        "objeto": "Ponto de Ebulição e Forças de London em Halogênios",
        "enunciado": "Considere as moléculas de tetraclorometano ($\\text{CCl}_4$, massa molar $154\\text{ g/mol}$) e tetrabromometano ($\\text{CBr}_4$, massa molar $332\\text{ g/mol}$). Ambas são rigorosamente apolares no espaço tridimensional devido à simetria tetraédrica regular perfeita. No entanto, o $\\text{CCl}_4$ é um líquido volátil que ferve a $77^\\circ\\text{C}$, enquanto o $\\text{CBr}_4$ é um sólido em temperatura ambiente com ponto de fusão de $90^\\circ\\text{C}$ e ebulição em quase $190^\\circ\\text{C}$. Justifique detalhadamente essa expressiva disparidade de estados físicos:",
        "alternativas": {
            "A": "Os átomos de bromo possuem nuvem eletrônica muito mais volumosa, difusa e polarizável que os de cloro, intensificando drasticamente a magnitude das forças de dispersão de London transitórias e elevando a coesão intermolecular.",
            "B": "O $\\text{CBr}_4$ estabelece ligações de hidrogênio intermoleculares com o oxigênio do ar.",
            "C": "O tetrabromometano sofre ionização instantânea gerando rede iônica condutora sólida.",
            "D": "O cloro repele os elétrons do carbono transformando o $\\text{CCl}_4$ em gás ideal sob 1 atm.",
            "E": "A ligação C-Br é mais forte e mais curta do que a ligação C-Cl em todas as temperaturas."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Relação entre raio atômico, polarizabilidade e dispersão de London: O átomo de bromo pertence ao 4º período da tabela periódica, contendo 35 elétrons distribuídos em camadas mais afastadas do núcleo positivo do que o átomo de cloro (17 elétrons, 3º período). A nuvem eletrônica periférica do bromo é consideravelmente mais frouxa e deformável (alta polarizabilidade).\n- **Etapa 2:** Magnitude das atrações e coesão de rede: Em moléculas apolares simétricas, a intensidade das forças de atração por dipolos induzidos temporários (forças de London) cresce exponencialmente com a polarizabilidade e a área de contato. No $\\text{CBr}_4$, essa atração cumulativa atinge magnitude suficiente para manter as moléculas firmemente retidas em um retículo cristalino sólido à temperatura ambiente."
    },
    {
        "id": "q56",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT101",
        "objeto": "Anti-Aromaticidade e Teoria dos Orbitais Moleculares",
        "enunciado": "O ciclobutadieno ($\\text{C}_4\\text{H}_4$) é uma molécula cíclica planar com quatro elétrons pi em um anel de 4 membros que possui extrema instabilidade e tempo de meia-vida desprezível mesmo a temperaturas próximas do zero absoluto. Utilizando o Diagrama do Círculo de Frost da Teoria dos Orbitais Moleculares (TOM), determine o diagrama de preenchimento dos elétrons pi do ciclobutadieno e justifique sua acentuada antiaromaticidade:",
        "alternativas": {
            "A": "O ciclobutadieno possui um orbital ligante totalmente ocupado (2 elétrons) e dois orbitais não ligantes degenerados contendo cada um um elétron desemparelhado segundo a Regra de Hund (estado de birradical dirradicalar instável com $4n$ elétrons pi).",
            "B": "O ciclobutadieno possui todos os seus orbitais pi ligantes totalmente preenchidos sem elétrons desemparelhados.",
            "C": "O anel decompõe-se espontaneamente por não conter átomos de hidrogênio suficientes.",
            "D": "O ciclobutadieno adota uma geometria tridimensional esférica que anula o campo magnético.",
            "E": "O diagrama de Frost prevê seis orbitais ligantes degenerados com energia nula."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Construção do Círculo de Frost para anel de 4 membros: Inscreve-se um quadrado com um vértice apontado para baixo em um círculo. O nível inferior é um orbital molecular ligante ($\psi_1$); os dois vértices intermediários no eixo horizontal são dois orbitais moleculares não ligantes degenerados ($\psi_2$ e $\psi_3$); e o vértice superior é um orbital antiligante ($\psi_4$).\n- **Etapa 2:** Distribuição dos 4 elétrons $\pi$: Os dois primeiros elétrons emparelham-se no orbital ligante $\psi_1$. Os dois elétrons restantes devem ocupar os dois orbitais não ligantes $\psi_2$ e $\psi_3$ com spins paralelos, conforme a Regra de Hund. A molécula planar comporta-se como um birradical de camada aberta altamente instável e de energia muito elevada, caracterizando o estado antiaromático ($4n$ elétrons $\pi$ para $n=1$)."
    },
    {
        "id": "q57",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT307",
        "objeto": "Solubilidade de Gases em Líquidos Orgânicos e Lei de Henry",
        "enunciado": "A solubilidade de gases apolares como o oxigênio molecular ($\\text{O}_2$) e o dióxido de carbono ($\\text{CO}_2$) em sangue e fluidos orgânicos depende da constante de Henry e da natureza das interações intermoleculares com o solvente. Em substitutos artificiais de sangue baseados em perfluorocarbonetos líquidos (PFCs, hidrocarbonetos nos quais todos os átomos de hidrogênio foram substituídos por flúor), a solubilidade do gás oxigênio é extraordinariamente alta (mais de vinte vezes superior à da água pura). Essa notável capacidade carreadora de oxigênio dos PFCs decorre do fato de que:",
        "alternativas": {
            "A": "As moléculas de perfluorocarbonetos possuem forças intermoleculares coesivas extremamente fracas entre si e cavidades transitórias amplas na fase líquida, facilitando a solubilização termodinâmica favorável de pequenas moléculas de gases apolares como o oxigênio.",
            "B": "O flúor forma ligações covalentes com o oxigênio gerando gás ozônio condensado.",
            "C": "Os perfluorocarbonetos são agentes oxidantes fortes que quebram o oxigênio a íons óxido.",
            "D": "A água pura repele o oxigênio por ação de campos elétricos permanentes nos alvéolos.",
            "E": "O oxigênio liquefaz-se instantaneamente sob a ação de ligações de hidrogênio com o carbono."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Natureza das forças intermoleculares em perfluorocarbonetos: Embora a ligação $\\text{C}-\\text{F}$ individual seja polarizada, a carapaça cilíndrica uniforme de átomos de flúor altamente eletronegativos e pouco polarizáveis blinda a cadeia e gera baixíssima coesão intermolecular (baixa tensão superficial e baixíssimo trabalho de cavitação na fase líquida).\n- **Etapa 2:** Mecanismo de dissolução do gás oxigênio: Como as interações líquido-líquido entre moléculas de PFC são fracas, a criação de cavidades para acomodar moléculas apolares de gás $\\text{O}_2$ exige baixíssimo dispêndio energético. O oxigênio dissolve-se livremente por forças de dispersão nas amplas lacunas do fluido, operando como carreadores biológicos artificiais de oxigênio."
    },
    {
        "id": "q58",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT101",
        "objeto": "Tautometria Ceto-Enólica e Estabilização Intramolecular",
        "enunciado": "Em compostos monocarbonílicos simples como a propanona (acetona), o equilíbrio tautomérico ceto-enólico é extremamente deslocado no sentido da forma cetônica (mais de $99,9\\%$ de cetona). No entanto, em compostos $\\beta$-dicarbonílicos como o pentano-2,4-diona (acetilacetona), a forma enólica predomina amplamente no estado líquido puro (mais de $75\\%$ de enol em temperatura ambiente). Os dois fatores estruturais convergentes que justificam essa extraordinária estabilização da forma enólica na acetilacetona são:",
        "alternativas": {
            "A": "A formação de um sistema de ligações pi conjugadas alternadas (dupla $\\text{C}=\\text{C}$ conjugada com a carbonila $\\text{C}=\\text{O}$) associada ao fechamento de um anel pseudo-aromático de seis membros estabilizado por uma forte ligação de hidrogênio intramolecular.",
            "B": "A quebra homolítica de ligações C-C que transforma a cetona em um sal iônico insolúvel.",
            "C": "O aumento da repulsão de van der Waals que expulsa prótons livres para o meio ambiente.",
            "D": "A isomerização geométrica que converte o carbono central em um arranjo tetraédrico inerte.",
            "E": "A precipitação do composto na forma de cristais de diamante microscópicos."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Conjugação do sistema eletrônico: A enolização de uma das carbonilas do $\\beta$-dicarbonílico gera a estrutura $\\text{CH}_3-\\text{C}(\\text{OH})=\\text{CH}-\\text{CO}-\\text{CH}_3$. A dupla ligação $\\text{C}=\\text{C}$ recém-formada encontra-se conjugada com a carbonila vizinha remanescente ($\text{C}=\text{C}-\\text{C}=\\text{O}$), promovendo expressiva estabilização por deslocalização de elétrons $\\pi$.\n- **Etapa 2:** Ligação de hidrogênio intramolecular e anel de 6 membros: A hidroxila enólica ($- \\text{OH}$) e o oxigênio da carbonila adjacente orientam-se perfeitamente no espaço para formar uma ligação de hidrogênio intramolecular simétrica e extremamente forte, fechando um anel quase planar de seis membros com ressonância estabilizadora, tornando o enol a espécie majoritária."
    },
    {
        "id": "q59",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT207",
        "objeto": "Viscosidade e Forças Intermoleculares em Polímeros",
        "enunciado": "O etilenoglicol (etano-1,2-diol) e o polietilenoglicol (PEG com massa molar de $20.000\\text{ g/mol}$) contêm unidades repetitivas fundamentadas na mesma função química oxigenada. Contudo, enquanto o etilenoglicol é um líquido móvel pouco viscoso, o PEG-20000 é um sólido ceroso de elevadíssima viscosidade no estado fundido. A correlação macromolecular que explica a viscosidade gigantesca de polímeros lineares em relação a suas moléculas monoméricas baseia-se no(a):",
        "alternativas": {
            "A": "Emurchecimento e emaranhamento macromolecular (reptação de cadeias longas poliméricas), que geram imensa resistência ao escoamento mútuo somada à soma acumulativa de milhares de forças intermoleculares ao longo da cadeia.",
            "B": "Formação de ligações iônicas covalentes estáticas que fundem os núcleos atômicos de carbono.",
            "C": "Ausência total de orbitais moleculares sigma nos polímeros sintetizados industrialmente.",
            "D": "Decomposição instantânea das pontes de hidrogênio em pressões superiores a 1 atm.",
            "E": "Propriedade dos polímeros de perderem massa por evaporação quântica reversível."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Forças de atração cumulativas: Embora a magnitude da força intermolecular por unidade de repetição seja a mesma, em uma macromolécula contendo centenas ou milhares de unidades conectadas covalentemente, a soma total das forças atrativas de dispersão e dipolo atinge grandezas imensas.\n- **Etapa 2:** Emaranhamento e teoria da reptação: Acima de um certo comprimento crítico de cadeia, as macromoléculas poliméricas enrolam-se umas nas outras formando emaranhados físicos densos. Para escoar sob tensão de cisalhamento, cada cadeia deve serpentear por dentro de um tubo confinador formado pelas cadeias vizinhas (reptação de de Gennes), conferindo viscosidade colossal ao fundido."
    },
    {
        "id": "q60",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT101",
        "objeto": "Acidez de Hidrocarbonetos e Hibridização",
        "enunciado": "A constante de acidez ($Ka$) de hidrocarbonetos varia em mais de vinte ordens de magnitude em virtude da hibridização do átomo de carbono. O pKa do etano ($\text{C}_2\text{H}_6$, carbono $sp^3$) é de aproximadamente 50; o do eteno ($\text{C}_2\text{H}_4$, carbono $sp^2$) é de cerca de 44; e o do etino ($\text{C}_2\text{H}_2$, carbono $sp$) é de aproximadamente 25. Essa fantástica diferença de $10^{25}$ vezes na acidez do etino em relação ao etano explica-se rigorosamente pela:",
        "alternativas": {
            "A": "Estabilidade da base conjugada (ânion acetileto, $\\text{H}-\\text{C}\\equiv\\text{C}^-$), cujo par de elétrons não compartilhado reside em um orbital híbrido $sp$ com 50% de caráter s, mantendo a carga negativa muito mais próxima do núcleo atômico positivo.",
            "B": "Menor energia da ligação C-C do etino que se rompe antes de o próton ser liberado.",
            "C": "Formação de ligações de hidrogênio intermoleculares com o gás nitrogênio atmosférico.",
            "D": "Inexistência de elétrons de valência desemparelhados nas moléculas de etano e eteno.",
            "E": "Presença de cargas magnéticas deslocalizadas no interior da ligação simples do etano."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Análise do orbital onde reside a carga negativa da base conjugada: Quando um hidrocarboneto atua como ácido de Brønsted e cede um próton ($H^+$), o par de elétrons remanescente aloja-se no orbital híbrido original do carbono desprotonado: no ânion etil ($-\\text{CH}_2^-$) reside em orbital $sp^3$ (25% caráter s); no vinil reside em $sp^2$ (33% caráter s); e no acetileto ($- \\text{C}\\equiv\\text{C}^-$) reside em orbital $sp$ (50% caráter s).\n- **Etapa 2:** Efeito eletrostático do caráter s: Os orbitais do tipo s penetram profundamente até as imediações do núcleo. Com 50% de caráter s, o orbital $sp$ é muito menor e mantém o par de elétrons livres da base conjugada sob atração eletrostática potente e próxima dos prótons do núcleo de carbono, estabilizando extraordinariamente o ânion acetileto e tornando o etino comparativamente ácido."
    }
]

def validar_e_gerar():
    print("Iniciando pré-validação pedagógica e sistêmica...")
    
    # 1. Checar total de questões
    assert len(questoes) == 60, f"Total de questões incorreto: {len(questoes)}"
    
    # 2. Checar distribuição de dificuldade
    basicos = [q for q in questoes if q["dificuldade"] == "basico"]
    inter = [q for q in questoes if q["dificuldade"] == "intermediario"]
    dif = [q for q in questoes if q["dificuldade"] == "dificil"]
    assert len(basicos) == 20, f"Básicos incorretos: {len(basicos)}"
    assert len(inter) == 20, f"Intermediários incorretos: {len(inter)}"
    assert len(dif) == 20, f"Difíceis incorretos: {len(dif)}"
    
    # 3. Checar alternativas, scaffolding e ausência de R$
    for q in questoes:
        assert len(q["alternativas"]) == 5, f"Questão {q['id']} sem 5 alternativas"
        assert set(q["alternativas"].keys()) == {"A", "B", "C", "D", "E"}, f"Chaves inválidas em {q['id']}"
        assert q["gabarito"] in {"A", "B", "C", "D", "E"}, f"Gabarito inválido em {q['id']}"
        
        # Scaffolding em difíceis
        if q["dificuldade"] == "dificil":
            assert "- **Etapa 1:**" in q["explicacao"], f"Sem Etapa 1 na questão difícil {q['id']}"
            assert "- **Etapa 2:**" in q["explicacao"], f"Sem Etapa 2 na questão difícil {q['id']}"
            
        # Cifrão proibido
        texto_total = q["enunciado"] + "".join(q["alternativas"].values()) + q["explicacao"]
        assert "R$" not in texto_total, f"Cifrão R$ proibido encontrado na questão {q['id']}"

    # 4. Checar similaridade de enunciados
    for i in range(len(questoes)):
        for j in range(i + 1, len(questoes)):
            sim = SequenceMatcher(None, questoes[i]["enunciado"], questoes[j]["enunciado"]).ratio()
            if sim >= 0.60:
                print(f"ALERTA SIMILARIDADE: {sim*100:.1f}% entre {questoes[i]['id']} e {questoes[j]['id']}")
                assert sim < 0.60, f"Similaridade excessiva entre {questoes[i]['id']} e {questoes[j]['id']}"

    # 5. Checar prefixos repetidos
    prefixos = {}
    for q in questoes:
        palavras = q["enunciado"].strip().split()
        prefixo = " ".join(palavras[:3]).lower()
        prefixos[prefixo] = prefixos.get(prefixo, 0) + 1
    
    max_pref = max(prefixos.values())
    p_mais_comum = max(prefixos, key=prefixos.get)
    print(f"Prefixo mais comum: '{p_mais_comum}' ({max_pref} ocorrências)")
    assert max_pref <= 6, f"Prefixo excessivo: '{p_mais_comum}' ocorre {max_pref} vezes (limite: 6)"

    print("Pré-validação APROVADA com sucesso!")
    
    # Montar Markdown
    md_content = FRONTMATTER + "\n## Nível Básico\n\n"
    for idx, q in enumerate(questoes, 1):
        if idx == 21:
            md_content += "## Nível Intermediário\n\n"
        elif idx == 41:
            md_content += "## Nível Difícil\n\n"
            
        md_content += f"<!-- id: {q['id']} | tipo: multipla-escolha | habilidade: {q['habilidade']} | dificuldade: {q['dificuldade']} | objeto: {q['objeto']} -->\n"
        md_content += f"### Questão {int(q['id'][1:])}\n\n"
        md_content += f"{q['enunciado']}\n\n"
        for letra in ["A", "B", "C", "D", "E"]:
            md_content += f"{letra}) {q['alternativas'][letra]}\n"
        md_content += f"\n**Gabarito:** {q['gabarito']}\n\n"
        md_content += f"**Resolução Comentada:**\n{q['explicacao']}\n\n"

    md_content += """## Referências

1. BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**. Brasília: MEC/SEB, 2018.
2. FELTRE, Ricardo. **Química: Química Orgânica**. 6. ed. São Paulo: Moderna, 2004. v. 3.
3. SOLOMONS, T. W. Graham; FRYHLE, Craig B. **Química Orgânica**. 10. ed. Rio de Janeiro: LTC, 2012. v. 1.
4. BRUICE, Paula Yurkanis. **Química Orgânica**. 4. ed. São Paulo: Pearson Prentice Hall, 2006. v. 1.
5. ATKINS, Peter; JONES, Loretta. **Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente**. 5. ed. Porto Alegre: Bookman, 2012.
"""

    temp_draft = "temp_draft.md"
    with open(temp_draft, "w", encoding="utf-8") as f:
        f.write(md_content)
        
    print(f"Rascunho gravado em {temp_draft}. Chamando validador_educamob.py...")
    cmd = [sys.executable, "validador_educamob.py", temp_draft, DEST_PATH]
    print(f"Executando validador: {' '.join(cmd)}")
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print(res.stdout)
    if res.returncode != 0:
        print("ERRO NO VALIDADOR:")
        print(res.stderr)
        sys.exit(res.returncode)
        
    print(f"\nCapítulo 07 (3ª Série) homologado com sucesso em: {DEST_PATH}\n")

if __name__ == "__main__":
    validar_e_gerar()

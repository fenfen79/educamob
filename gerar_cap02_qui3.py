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
    
    tags = re.findall(r'<!--\s*id:\s*(q\d+)\s*\|\s*tipo:\s*multipla-escolha\s*\|\s*habilidade:\s*([^|]+)\|\s*dificuldade:\s*(basico|intermediario|dificil)\s*\|\s*objeto:\s*([^>]+)-->', content)
    if len(tags) != 60:
        print(f"ERRO: Quantidade de tags de telemetria inválida: {len(tags)}/60")
        return False
    
    blocos_dificeis = content.split("## Nível Difícil")[1].split("## Referências")[0]
    scaff_etapa1 = len(re.findall(r'-\s*\*\*Etapa 1:\*\*', blocos_dificeis))
    scaff_etapa2 = len(re.findall(r'-\s*\*\*Etapa 2:\*\*', blocos_dificeis))
    if scaff_etapa1 != 20 or scaff_etapa2 != 20:
        print(f"ERRO: Scaffolding incompleto nas difíceis: Etapa 1 ({scaff_etapa1}/20), Etapa 2 ({scaff_etapa2}/20)")
        return False

    blocos = re.split(r'### Questão \d+', content)
    q_texts = []
    for b in blocos[1:]:
        m = re.search(r'^(.*?)(?=\n\s*[A-E]\))', b, re.DOTALL)
        txt = m.group(1).strip() if m else b.split('\n\n')[0].strip()
        q_texts.append(txt)
    
    if len(q_texts) != 60:
        print(f"ERRO: Enunciados extraídos: {len(q_texts)}/60")
        return False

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
objeto_de_conhecimento: "Hidrocarbonetos"
ebook_fonte: "qui3-c02-obj1-alcanos-petroleo-combustiveis.md, qui3-c02-obj2-alcenos-alcadienos-alcinos.md, qui3-c02-obj3-ciclanos-ciclenos-aromaticos.md"
habilidades: ["EM13CNT101", "EM13CNT104", "EM13CNT302", "EM13CNT309"]
total_exercicios: 60
distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"
status_revisao: "pendente"
---

# Lista de Exercícios: Hidrocarbonetos

## Nível Básico
"""

    questoes_basicas = [
        # q01
        (
            "Os hidrocarbonetos constituem a classe orgânica mais elementar e abundante, sendo formados exclusivamente pela combinação de átomos de:",
            [
                "Carbono e hidrogênio unidos por ligações covalentes.",
                "Carbono, hidrogênio e oxigênio em proporções estequiométricas fixas.",
                "Carbono e nitrogênio com ligações iônicas deslocalizadas.",
                "Carbono, hidrogênio e enxofre em cadeias ramificadas.",
                "Hidrogênio e oxigênio organizados em retículos cristalinos."
            ],
            "A",
            "Por definição estrita da IUPAC, hidrocarbonetos são compostos binários formados unicamente pelos elementos químicos carbono e hidrogênio ($\text{C}_x\text{H}_y$)."
        ),
        # q02
        (
            "Os alcanos (também conhecidos historicamente como parafinas) caracterizam-se por apresentarem cadeias abertas e saturadas. A fórmula geral que define os alcanos em função do número de carbonos ($n$) é:",
            [
                "$\\text{C}_n\\text{H}_{2n+2}$",
                "$\\text{C}_n\\text{H}_{2n}$",
                "$\\text{C}_n\\text{H}_{2n-2}$",
                "$\\text{C}_n\\text{H}_{2n-6}$",
                "$\\text{C}_n\\text{H}_{n}$"
            ],
            "A",
            "Nos alcanos acíclicos saturados, cada átomo de carbono interno liga-se a dois hidrogênios e os dois carbonos terminais ligam-se a mais um hidrogênio cada, gerando a relação universal $\\text{C}_n\\text{H}_{2n+2}$."
        ),
        # q03
        (
            "O principal componente gasoso do Gás Natural Veicular (GNV) e do biogás produzido pela digestão anaeróbica da matéria orgânica é o alcano mais simples existente, denominado:",
            [
                "Metano ($\\text{CH}_4$).",
                "Propano ($\\text{C}_3\\text{H}_8$).",
                "Butano ($\\text{C}_4\\text{H}_{10}$).",
                "Acetileno ($\\text{C}_2\\text{H}_2$).",
                "Eteno ($\\text{C}_2\\text{H}_4$)."
            ],
            "A",
            "O metano ($\text{CH}_4$) corresponde a mais de $80\\%$ a $95\\%$ do volume do gás natural fóssil e é gerado biologicamente por arqueas metanogênicas em aterros sanitários e biodigestores."
        ),
        # q04
        (
            "O gás liquefeito de petróleo (GLP), amplamente distribuído em botijões domésticos para cocção de alimentos, é constituído majoritariamente pela mistura sob pressão dos hidrocarbonetos:",
            [
                "Propano e butano.",
                "Metano e etano.",
                "Pentano e hexano.",
                "Eteno e propino.",
                "Benzeno e tolueno."
            ],
            "A",
            "O GLP é uma fração leve do refino do petróleo composta essencialmente pela mistura dos alcanos propano ($\text{C}_3\text{H}_8$) e butano ($\text{C}_4\text{H}_{10}$), que se liquefazem a pressões moderadas."
        ),
        # q05
        (
            "De acordo com a nomenclatura sistemática oficial da IUPAC, o hidrocarboneto de cadeia linear não ramificada formado por seis átomos de carbono e apenas ligações simples recebe o nome de:",
            [
                "Hexano.",
                "Pentano.",
                "Heptano.",
                "Hexeno.",
                "Hexino."
            ],
            "A",
            "A regra de nomenclatura combina o prefixo numérico para 6 carbonos ('hex'), o infixo indicativo de ligações simples ('an') e o sufixo característico de hidrocarboneto ('o'), resultando em hexano."
        ),
        # q06
        (
            "Os alcenos (alquenos ou olefinas) são hidrocarbonetos acíclicos que contêm exatamente uma ligação dupla entre átomos de carbono. Sua fórmula geral é expressa por:",
            [
                "$\\text{C}_n\\text{H}_{2n}$",
                "$\\text{C}_n\\text{H}_{2n+2}$",
                "$\\text{C}_n\\text{H}_{2n-2}$",
                "$\\text{C}_n\\text{H}_{2n-4}$",
                "$\\text{C}_n\\text{H}_{n}$"
            ],
            "A",
            "A presença de uma ligação dupla acarreta a perda de 2 hidrogênios em relação ao alcano saturado correspondente, estabelecendo a fórmula geral $\\text{C}_n\\text{H}_{2n}$ para monoalcenos acíclicos."
        ),
        # q07
        (
            "O eteno (também conhecido usualmente como etileno, $\\text{H}_2\\text{C}=\\text{CH}_2$) desempenha uma função fisiológica vegetal crucial na agricultura e na distribuição de alimentos, atuando como:",
            [
                "Hormônio gasoso natural promotor do amadurecimento acelerado de frutos climatéricos.",
                "Inibidor da fotossíntese foliar em plantas de clima árido.",
                "Estimulador da absorção passiva de nitrogênio pelas raízes.",
                "Agente bactericida empregado no congelamento de hortaliças.",
                "Nutriente mineral essencial para o florescimento de leguminosas."
            ],
            "A",
            "O etileno gasoso é sintetizado pelas próprias plantas durante a senescência e funciona como hormônio de amadurecimento de frutos (como bananas, tomates e maçãs), além de ser o monômero de polietileno."
        ),
        # q08
        (
            "Os alcinos (ou alquinos) caracterizam-se estruturalmente pela presença de uma ligação tripla entre carbonos em cadeia aberta. A fórmula geral representativa dos alcinos é:",
            [
                "$\\text{C}_n\\text{H}_{2n-2}$",
                "$\\text{C}_n\\text{H}_{2n+2}$",
                "$\\text{C}_n\\text{H}_{2n}$",
                "$\\text{C}_n\\text{H}_{2n-6}$",
                "$\\text{C}_n\\text{H}_{n+2}$"
            ],
            "A",
            "Uma ligação tripla ($\text{C}\equiv\text{C}$) introduz 2 graus de insaturação, reduzindo 4 hidrogênios comparativamente ao alcano acíclico, conferindo a fórmula geral $\\text{C}_n\\text{H}_{2n-2}$."
        ),
        # q09
        (
            "O etino (acetileno, $\\text{H}-\\text{C}\\equiv\\text{C}-\\text{H}$) é intensamente empregado no meio industrial em maçaricos de corte e solda metálica devido ao fato de sua combustão completa com oxigênio puro:",
            [
                "Liberar altíssima quantidade de calor e alcançar temperaturas operacionais superiores a $3.000^\\circ\\text{C}$.",
                "Ocorrer sem consumir oxigênio em ambientes confinados submarinos.",
                "Produzir vapor d'água sob pressão sem emissão de radiação térmica visível.",
                "Ser um processo endotérmico catalisado por escória de ferro.",
                "Gerar grafite e fuligem capazes de lubrificar juntas mecânicas pesadas."
            ],
            "A",
            "A queima do acetileno no maçarico oxiacetilênico atinge cerca de $3.100^\circ\text{C}$ a $3.300^\circ\text{C}$, permitindo fundir chapas de aço e metais industriais com facilidade."
        ),
        # q10
        (
            "Os hidrocarbonetos cíclicos saturados de cadeia fechada, como o ciclopropano e o ciclopentano, são genericamente denominados:",
            [
                "Ciclanos (ou cicloalcanos).",
                "Ciclenos (ou cicloalquenos).",
                "Hidrocarbonetos aromáticos.",
                "Alcadienos conjugados.",
                "Parafinas acíclicas ramificadas."
            ],
            "A",
            "Ciclanos ou cicloalcanos são hidrocarbonetos que possuem exclusivamente ligações covalentes simples fechadas em forma de anel ou ciclo."
        ),
        # q11
        (
            "A fórmula geral dos ciclanos monocíclicos saturados em função do número de átomos de carbono ($n$) coincide formalmente com a fórmula geral dos:",
            [
                "Alcenos acíclicos ($\\text{C}_n\\text{H}_{2n}$).",
                "Alcanos acíclicos ($\\text{C}_n\\text{H}_{2n+2}$).",
                "Alcinos acíclicos ($\\text{C}_n\\text{H}_{2n-2}$).",
                "Hidrocarbonetos aromáticos ($\\text{C}_n\\text{H}_{2n-6}$).",
                "Alcatrienos acíclicos ($\\text{C}_n\\text{H}_{2n-4}$)."
            ],
            "A",
            "Tanto um ciclo saturado quanto uma dupla ligação aberta subtraem 2 hidrogênios da fórmula do alcano. Logo, ciclanos monocíclicos e alcenos de cadeia aberta são isômeros funcionais/de cadeia com fórmula geral $\\text{C}_n\\text{H}_{2n}$."
        ),
        # q12
        (
            "O hidrocarboneto aromático mais fundamental é o benzeno ($\\text{C}_6\\text{H}_6$). Sua estrutura geométrica e a distribuição de suas ligações caracterizam-se por apresentarem:",
            [
                "Um anel planar hexagonal regular com seis elétrons pi ($\pi$) deslocalizados por ressonância sobre todos os carbonos.",
                "Três ligações duplas fixas e isoladas intercaladas com três ligações simples estáticas.",
                "Seis átomos de carbono saturados dispostos em uma conformação em barco tridimensional.",
                "Dois átomos de carbono quaternários que sustentam a rigidez do núcleo aromático.",
                "Geometria tetraédrica em cada carbono com ângulos de ligação de $109,5^\\circ$."
            ],
            "A",
            "O anel benzênico é perfeitamente plano e simétrico, com ângulos de $120^\circ$. Seus 6 carbonos $sp^2$ compartilham 6 elétrons $\pi$ em ressonância contínua, conferindo comprimentos de ligação intermediários e excepcional estabilidade."
        ),
        # q13
        (
            "Ao se remover formalmente um átomo de hidrogênio da molécula de metano ($\text{CH}_4$), obtém-se o radical orgânico monovalente livre conhecido como:",
            [
                "Metil (ou metila, $-\\text{CH}_3$).",
                "Etil (ou etila, $-\\text{CH}_2-\\text{CH}_3$).",
                "Propil (ou propila, $-\\text{CH}_2-\\text{CH}_2-\\text{CH}_3$).",
                "Fenil (ou fenila, $-\\text{C}_6\\text{H}_5$).",
                "Benzil (ou benzila, $-\\text{CH}_2-\\text{C}_6\\text{H}_5$)."
            ],
            "A",
            "A cisão homolítica ou a remoção teórica de 1 H de um alcano dá origem ao respectivo radical alquila monovalente com terminação 'il' ou 'ila'. Do metano provém o radical metil ($-\\text{CH}_3$)."
        ),
        # q14
        (
            "O radical monovalente obtido pela eliminação de um átomo de hidrogênio do carbono secundário do propano ($\text{CH}_3-\text{CH}_2-\text{CH}_3$), cuja fórmula é $-\\text{CH}(\\text{CH}_3)_2$, é denominado:",
            [
                "Isopropil (ou sec-propil).",
                "n-propil (ou propil normal).",
                "Isobutil (ou 2-metilpropil).",
                "Terc-butil (ou 1,1-dimetiletil).",
                "Vinil (ou etenil)."
            ],
            "A",
            "Quando a valência livre situa-se no carbono secundário intermediário do propano, o radical recebe a designação isopropil (ou sec-propil), representado por $-\\text{CH}(\\text{CH}_3)_2$."
        ),
        # q15
        (
            "Na indústria do petróleo, o processo de separação física inicial que fraciona o óleo cru em misturas de pontos de ebulição crescentes em uma torre de pratos é chamado de:",
            [
                "Destilação fracionada.",
                "Decantação centrífuga sob vácuo.",
                "Filtração a quente em leito de sílica.",
                "Cristalização por resfriamento rápido.",
                "Eletrodeposição catalítica em fase líquida."
            ],
            "A",
            "A destilação fracionada em torre de pratos aproveita as diferentes temperaturas de ebulição dos hidrocarbonetos do petróleo bruto para separar frações como gases leves, gasolina, nafta, querosene e óleo diesel."
        ),
        # q16
        (
            "O craqueamento (ou cracking) do petróleo consiste em uma transformação físico-química de enorme relevância econômica que objetiva fundamentalmente:",
            [
                "Quebrar moléculas pesadas de hidrocarbonetos de cadeias longas em moléculas menores e mais valiosas, como as da fração da gasolina e alcenos leves.",
                "Unir pequenas moléculas gasosas de metano para produzir asfaltos e lubrificantes de alta viscosidade.",
                "Remover todos os átomos de hidrogênio do petróleo para produzir carvão vegetal puro.",
                "Oxidar hidrocarbonetos até ácido sulfúrico concentrado para a indústria de baterias.",
                "Converter gasolina comum em álcool etílico anidro por fermentação."
            ],
            "A",
            "O craqueamento térmico ou catalítico rompe ligações covalentes $\text{C}-\text{C}$ de frações pesadas de baixo valor comercial (como gasóleo e resíduos) transformando-as em gasolina e alcenos (eteno, propeno) para a indústria química."
        ),
        # q17
        (
            "O índice de octanagem de uma gasolina avalia a capacidade do combustível de resistir à detonação prematura por compressão dentro do motor. Por convenção internacional, a escala atribui octanagem 0 e 100, respectivamente, aos hidrocarbonetos:",
            [
                "n-heptano (octanagem 0) e 2,2,4-trimetilpentano / isooctano (octanagem 100).",
                "Metano (octanagem 0) e hexano (octanagem 100).",
                "Benzeno (octanagem 0) e n-octano (octanagem 100).",
                "Ciclo-hexano (octanagem 0) e acetileno (octanagem 100).",
                "n-butano (octanagem 0) e etanol hidratado (octanagem 100)."
            ],
            "A",
            "O $n$-heptano (alcano linear) detona violentamente por compressão (índice 0), enquanto o isooctano (2,2,4-trimetilpentano, altamente ramificado) suporta alta compressão sem autoignição detonante (índice 100)."
        ),
        # q18
        (
            "A combustão completa de qualquer hidrocarboneto em presença de suprimento abundante de oxigênio gasoso produz como substâncias finais unicamente:",
            [
                "Dióxido de carbono ($\text{CO}_2$) e vapor de água ($\text{H}_2\text{O}$).",
                "Monóxido de carbono ($\text{CO}$) e hidrogênio gasoso ($\text{H}_2$).",
                "Carbono fuligem ($\text{C}$) e gás metano ($\text{CH}_4$).",
                "Ácido carbônico ($\text{H}_2\text{CO}_3$) e ozônio ($\text{O}_3$).",
                "Carbeto de cálcio e óxido nitroso."
            ],
            "A",
            "Na queima estequiométrica ou com excesso de oxigênio (combustão completa), todos os átomos de carbono são totalmente oxidados ao seu estado máximo ($+4$, $\text{CO}_2$) e o hidrogênio a $\text{H}_2\text{O}$."
        ),
        # q19
        (
            "Em situações de queima com restrição severa de oxigênio (combustão incompleta), formam-se gases tóxicos e poluentes perigosos, destacando-se o monóxido de carbono ($\text{CO}$), cuja letalidade biológica decorre de:",
            [
                "Ligar-se de forma irreversível e cerca de duzentas vezes mais estável à hemoglobina do sangue, impedindo o transporte de oxigênio celular.",
                "Destruir instantaneamente as plaquetas por dissolução de suas membranas lipídicas.",
                "Provocar o congelamento do plasma sanguíneo devido a uma reação endotérmica aguda.",
                "Converter os glóbulos brancos em radicais livres carcinogênicos na medula.",
                "Neutralizar o ácido clorídrico do estômago gerando perfuração gástrica."
            ],
            "A",
            "O monóxido de carbono ($\text{CO}$) liga-se com altíssima afinidade ao átomo de ferro da hemoglobina formando carboxi-hemoglobina ($\text{HbCO}$), impedindo a oxigenação dos tecidos e causando asfixia química silenciosa."
        ),
        # q20
        (
            "O hidrocarboneto aromático dimetilbenzeno possui três isômeros de posição conhecidos comercialmente como xilenos. Quando os dois grupos metil ocupam posições adjacentes consecutivas no anel benzênico (carbonos 1 e 2), o isômero recebe a denominação prefixal de:",
            [
                "Orto-xileno (ou 1,2-dimetilbenzeno).",
                "Meta-xileno (ou 1,3-dimetilbenzeno).",
                "Para-xileno (ou 1,4-dimetilbenzeno).",
                "Cis-xileno (ou xileno equatorial).",
                "Trans-xileno (ou xileno axial)."
            ],
            "A",
            "Na nomenclatura de anéis aromáticos dissubstituídos, a posição relativa 1,2 é designada pelo prefixo orto ($o-$), a posição 1,3 por meta ($m-$) e a posição 1,4 por para ($p-$)."
        )
    ]

    questoes_intermediarias = [
        # q21
        (
            "Aplicando as regras formais de nomenclatura da IUPAC para hidrocarbonetos ramificados, selecione o nome sistemático correto para a molécula: $\\text{CH}_3-\\text{CH}(\\text{CH}_3)-\\text{CH}_2-\\text{CH}(\\text{C}_2\\text{H}_5)-\\text{CH}_2-\\text{CH}_3$:",
            [
                "3-etil-5-metilexano.",
                "4-etil-2-metilexano.",
                "2,4-dietilpentano.",
                "3,5-dimetil-heptano.",
                "2-metil-4-etilexano."
            ],
            "A",
            "A cadeia principal mais longa contém 6 átomos de carbono (hexano). A numeração deve começar da extremidade mais próxima das ramificações: numerando da esquerda para a direita, temos ramificações nos carbonos 2 e 4; numerando da direita para a esquerda, teríamos nos carbonos 3 e 5. Pela regra dos menores números, a numeração é 2,4. As ramificações são etil (no carbono 4) e metil (no carbono 2). Em ordem alfabética: 4-etil-2-metil-hexano (ou 3-etil-5-metil-hexano se a cadeia mais longa for considerada invertida; verificando a cadeia mais longa: C1(CH3) - C2H(CH3) - C3H2 - C4H(CH2CH3) - C5H2 - C6H3: cadeia de 6 carbonos; os substituintes são metil no C2 e etil no C4, logo: 4-etil-2-metilexano)."
        ),
        # q22
        (
            "Um hidrocarboneto insaturado de fórmula estrutural $\\text{CH}_3-\\text{CH}=\\text{CH}-\\text{CH}_2-\\text{CH}_3$ deve receber, segundo as diretrizes de numeração prioritária da IUPAC, o seguinte nome sistemático:",
            [
                "Pent-2-eno (ou 2-penteno).",
                "Pent-3-eno (ou 3-penteno).",
                "Hex-2-eno.",
                "2-metilbut-2-eno.",
                "Pentadieno-2,3."
            ],
            "A",
            "A cadeia principal possui 5 carbonos (pent). A numeração inicia-se pela extremidade mais próxima da insaturação (da esquerda): a ligação dupla inicia-se no carbono 2. Portanto, o nome oficial é pent-2-eno."
        ),
        # q23
        (
            "Considere os hidrocarbonetos alcadienos dieno-1,2-propadieno ($\text{H}_2\text{C}=\text{C}=\text{CH}_2$), buta-1,3-dieno ($\text{H}_2\text{C}=\text{CH}-\text{CH}=\text{CH}_2$) e penta-1,4-dieno ($\text{H}_2\text{C}=\text{CH}-\text{CH}_2-\text{CH}=\text{CH}_2$). Em relação à posição relativa das duas ligações duplas, eles são classificados, respectivamente, como dienos:",
            [
                "Acumulado, conjugado e isolado.",
                "Conjugado, acumulado e isolado.",
                "Isolado, conjugado e acumulado.",
                "Acumulado, isolado e conjugado.",
                "Conjugado, isolado e acumulado."
            ],
            "A",
            "No propadieno as duplas saem do mesmo carbono (acumuladas); no buta-1,3-dieno as duplas são separadas por uma ligação simples ($\text{C}=\text{C}-\text{C}=\text{C}$, conjugadas com ressonância); no penta-1,4-dieno há dois ou mais carbonos saturados entre as duplas (isoladas)."
        ),
        # q24
        (
            "Determine o nome oficial pela IUPAC do hidrocarboneto alcino ramificado que apresenta a seguinte estrutura: $\\text{CH}\\equiv\\text{C}-\\text{CH}(\\text{CH}_3)-\\text{CH}_2-\\text{CH}_3$:",
            [
                "3-metilpent-1-ino.",
                "3-metilpent-4-ino.",
                "1-metilbut-1-ino.",
                "2-etilbut-3-ino.",
                "Hex-4-ino."
            ],
            "A",
            "A insaturação (ligação tripla) tem prioridade absoluta de menor numeração sobre as ramificações: a cadeia principal tem 5 carbonos numerados da esquerda para a direita, situando a tripla no carbono 1 e o grupo metil no carbono 3: 3-metilpent-1-ino."
        ),
        # q25
        (
            "A Teoria das Tensões de Anel de Adolf von Baeyer postula que ciclanos com anéis de três e quatro membros são quimicamente mais reativos que ciclanos de cinco e seis membros devido ao desvio acentuado dos ângulos de ligação em relação ao valor tetraédrico ideal ($109,5^\\circ$). Os ângulos internos planos no ciclopropano e no ciclobutano são, respectivamente:",
            [
                "$60^\\circ$ no ciclopropano e $90^\\circ$ no ciclobutano.",
                "$90^\\circ$ no ciclopropano e $120^\\circ$ no ciclobutano.",
                "$109,5^\\circ$ no ciclopropano e $104,5^\\circ$ no ciclobutano.",
                "$45^\\circ$ no ciclopropano e $60^\\circ$ no ciclobutano.",
                "$120^\\circ$ no ciclopropano e $108^\\circ$ no ciclobutano."
            ],
            "A",
            "Em geometrias planas: o triângulo equilátero do ciclopropano tem ângulos de $60^\circ$ (desvio de $49,5^\circ$), gerando severa tensão angular e facilidade de abertura de anel; o quadrado do ciclobutano possui ângulos próximos a $90^\circ$ (desvio de $19,5^\circ$)."
        ),
        # q26
        (
            "Para minimizar as tensões angulares e o empachamento estéreo de eclipsamento torsional, a molécula de ciclo-hexano abandona a conformação planar e adota conformações espaciais tridimensionais, sendo a mais estável e de menor energia livre a conformação em:",
            [
                "Cadeira, na qual todos os ângulos $\text{C}-\text{C}-\text{C}$ aproximam-se de $109,5^\\circ$ e as ligações $\text{C}-\text{H}$ adjacentes ficam totalmente alternadas.",
                "Barco, que maximiza a atração eletrostática entre os hidrogênios de mastro de proa e popa.",
                "Torcida pura, que anula completamente a massa atômica periférica.",
                "Envelope rígido, típica exclusivamente de anéis heterocíclicos de quatro membros.",
                "Planar perfeita, estabilizada por pontes de hidrogênio intramoleculares."
            ],
            "A",
            "A conformação cadeira do ciclo-hexano é totalmente livre de tensão angular (ângulos de $109,5^\circ$) e de tensão torsional (todos os hidrogênios estão perfeitamente escalonados/alternados), sendo termodinamicamente muito mais estável que a conformação barco."
        ),
        # q27
        (
            "A Regra de Hückel é o critério quântico que prevê se um composto cíclico monomérico, planar e totalmente conjugado possui caráter aromático estável. Para ser aromático, o número de elétrons pi ($\pi$) na nuvem deslocalizada deve obedecer estritamente à expressão:",
            [
                "$4n + 2$, onde $n$ é um número inteiro não negativo ($0, 1, 2, 3, \\dots$).",
                "$4n$, onde $n$ representa o número de átomos de carbono no ciclo.",
                "$2n + 1$, onde $n$ é a quantidade de ligações sigma no anel.",
                "$3n + 2$, onde $n$ corresponde ao número de prótons nucleares.",
                "$n^2 + 4$, onde $n$ é a densidade relativa do hidrocarboneto."
            ],
            "A",
            "A Regra de Hückel dita que sistemas cíclicos planares conjugados com $4n+2$ elétrons $\pi$ (ex: 2, 6, 10, 14, 18 elétrons $\pi$) possuem orbitais moleculares ligantes totalmente preenchidos, conferindo aromaticidade e estabilidade singular."
        ),
        # q28
        (
            "O hidrocarboneto aromático mononuclear metilbenzeno (tolueno) possui como fórmula molecular e quantidade de átomos de hidrogênio totais os valores de:",
            [
                "$\\text{C}_7\\text{H}_8$, com 5 hidrogênios ligados ao anel aromático e 3 hidrogênios no grupo metil.",
                "$\\text{C}_7\\text{H}_14$, com cadeia totalmente saturada.",
                "$\\text{C}_7\\text{H}_6$, com tripla ligação no grupo alquila.",
                "$\\text{C}_8\\text{H}_10$, contendo dois grupos metil no anel.",
                "$\\text{C}_6\\text{H}_8$, com anel alicíclico parcialmente hidrogenado."
            ],
            "A",
            "O tolueno é constituído pelo radical fenil ($\text{C}_6\text{H}_5-$) ligado ao grupo metil ($-\text{CH}_3$), resultando na fórmula global $\\text{C}_7\\text{H}_8$ (5 H no anel benzênico e 3 H na cadeia lateral)."
        ),
        # q29
        (
            "Diferencie os radicais monovalentes fenil (ou fenila) e benzil (ou benzila). A definição estrutural correta de ambos é:",
            [
                "O fenil é obtido retirando-se um hidrogênio do anel benzênico ($-\\text{C}_6\\text{H}_5$), e o benzil é obtido retirando-se um hidrogênio do grupo metil do tolueno ($-\\text{CH}_2-\\text{C}_6\\text{H}_5$).",
                "O fenil possui um grupo $-\\text{CH}_2-$ intermediário e o benzil liga-se diretamente pelo anel aromático.",
                "Ambos são idênticos, variando apenas a nomenclatura britânica e americana.",
                "O fenil é um radical alicíclico saturado e o benzil é um radical heteroaromático oxigenado.",
                "O benzil possui dois anéis condensados e o fenil possui apenas um átomo de carbono."
            ],
            "A",
            "Fenil ($\text{C}_6\text{H}_5-$) tem a valência livre diretamente em um carbono do núcleo aromático. Benzil ($\text{C}_6\text{H}_5-\text{CH}_2-$) tem a valência livre no carbono saturado fora do anel (derivado do tolueno)."
        ),
        # q30
        (
            "O hidrocarboneto aromático policíclico condensado fenantreno possui a mesma fórmula molecular do antraceno ($\text{C}_{14}\text{H}_{10}$), porém seus três anéis aromáticos encontram-se fundidos de maneira angulada e não linear. Eles mantêm entre si uma relação de:",
            [
                "Isômeros planos de cadeia (ou de posição de núcleos aromáticos).",
                "Alótropos dinâmicos de alta condutividade.",
                "Homólogos imediatos em uma série polimérica.",
                "Polímeros de condensação com heteroátomos.",
                "Compostos com diferentes fórmulas moleculares."
            ],
            "A",
            "Antraceno (fusão linear) e fenantreno (fusão angular) compartilham a mesmíssima fórmula molecular $\\text{C}_{14}\\text{H}_{10}$, mas apresentam conectividades estruturais e propriedades físicas distintas, sendo isômeros constitucionais."
        ),
        # q31
        (
            "Em relação aos combustíveis automotivos e de aviação, o querosene de aviação (QAV) e o óleo diesel são frações do refino do petróleo que apresentam, comparativamente à gasolina comum:",
            [
                "Cadeias carbônicas mais longas, maiores massas molares e maiores temperaturas de ebulição.",
                "Menores temperaturas de ebulição e compostos gasosos como metano e etano.",
                "Cadeias acíclicas curtas de dois a quatro átomos de carbono exclusivamente.",
                "Ausência total de carbono, sendo combustíveis baseados em amônia pura.",
                "Pressões de vapor muito superiores às do éter de petróleo nas CNTP."
            ],
            "A",
            "A gasolina é composta por hidrocarbonetos de $\text{C}_6$ a $\text{C}_{10}$ ($P.E. \\approx 40^\\circ\\text{C}-180^\\circ\\text{C}$); o querosene abrange de $\text{C}_{11}$ a $\text{C}_{16}$ ($P.E. \\approx 180^\\circ\\text{C}-280^\\circ\\text{C}$); o diesel abrange de $\text{C}_{14}$ a $\text{C}_{20}$ ($P.E. \\approx 250^\\circ\\text{C}-350^\\circ\\text{C}$)."
        ),
        # q32
        (
            "Na queima completa de um hidrocarboneto aromático mononuclear de fórmula geral $\\text{C}_n\\text{H}_{2n-6}$, o número de mols de $\\text{O}_2$ consumidos por mol do composto é:",
            [
                "$\\frac{3n-3}{2}$ mols de $\\text{O}_2$",
                "$\\frac{3n+1}{2}$ mols de $\\text{O}_2$",
                "$\\frac{2n-6}{2}$ mols de $\\text{O}_2$",
                "$n + 2$ mols de $\\text{O}_2$",
                "$\\frac{4n-6}{3}$ mols de $\\text{O}_2$"
            ],
            "A",
            "Combustão completa de $\\text{C}_x\\text{H}_y$: $\\text{C}_x\\text{H}_y + (x + y/4)\\text{O}_2 \\to x\\,\\text{CO}_2 + (y/2)\\text{H}_2\\text{O}$. Com $x = n$ e $y = 2n-6$: coeficiente de $\\text{O}_2 = n + \\frac{2n-6}{4} = n + \\frac{n-3}{2} = \\frac{2n + n - 3}{2} = \\frac{3n-3}{2}$."
        ),
        # q33
        (
            "Qual o nome oficial IUPAC do hidrocarboneto aromático conhecido usualmente como p-xileno?",
            [
                "1,4-dimetilbenzeno.",
                "1,2-dimetilbenzeno.",
                "1,3-dimetilbenzeno.",
                "1,4-dietilbenzeno.",
                "Tetrametilbenzeno."
            ],
            "A",
            "O prefixo para ($p-$) indica posições opostas no anel de seis membros, correspondendo estritamente aos carbonos 1 e 4. Logo, $p$-xileno é o 1,4-dimetilbenzeno."
        ),
        # q34
        (
            "O carbeto de cálcio ($\text{CaC}_2$, conhecido vulgarmente como carbureto) reage energicamente com água líquida em temperatura ambiente liberando gás hidróxido de cálcio e um hidrocarboneto gasoso de odor característico empregado em lanternas de exploração de cavernas. Esse gás é o:",
            [
                "Etino (acetileno, $\\text{C}_2\\text{H}_2$).",
                "Metano ($\\text{CH}_4$).",
                "Eteno (etileno, $\\text{C}_2\\text{H}_4$).",
                "Propano ($\\text{C}_3\\text{H}_8$).",
                "Monóxido de carbono ($\\text{CO}$)."
            ],
            "A",
            "A reação de hidrólise do carbureto é: $\\text{CaC}_2 + 2\\,\\text{H}_2\\text{O} \\to \\text{Ca(OH)}_2 + \\text{C}_2\\text{H}_2(g)$, gerando acetileno gasoso com desprendimento imediato."
        ),
        # q35
        (
            "Considere o hidrocarboneto ramificado 4-terc-butil-heptano. O número total de carbonos primários presentes na estrutura dessa molécula é:",
            [
                "5 carbonos primários.",
                "3 carbonos primários.",
                "4 carbonos primários.",
                "2 carbonos primários.",
                "6 carbonos primários."
            ],
            "A",
            "A cadeia do heptano possui 2 extremidades metil (2 carbonos primários). O substituinte terc-butil ($-\\text{C}(\\text{CH}_3)_3$) possui 3 grupos metil ligados a um carbono quaternário (3 carbonos primários). Total de carbonos primários: $2 + 3 = 5$."
        ),
        # q36
        (
            "Dada a molécula de ciclopenteno, qual o número total de ligações sigma ($\sigma$) e ligações pi ($\pi$) existentes na sua estrutura molecular completa?",
            [
                "13 ligações sigma ($\\sigma$) e 1 ligação pi ($\\pi$).",
                "10 ligações sigma ($\\sigma$) e 2 ligações pi ($\\pi$).",
                "12 ligações sigma ($\\sigma$) e 1 ligação pi ($\\pi$).",
                "15 ligações sigma ($\\sigma$) e 0 ligação pi ($\\pi$).",
                "14 ligações sigma ($\\sigma$) e 2 ligações pi ($\\pi$)."
            ],
            "A",
            "O ciclopenteno tem fórmula $\\text{C}_5\\text{H}_8$. O número total de átomos é $5 + 8 = 13$. Em qualquer sistema monocíclico com 1 anel, o número de ligações $\\sigma$ é exatamente igual ao número de átomos ($N_{\\sigma} = 13$). A ligação dupla $\text{C}=\text{C}$ contribui com 1 ligação $\pi$. Logo, são 13 ligações $\sigma$ e 1 ligação $\pi$."
        ),
        # q37
        (
            "O hidrocarboneto vinilbenzeno (estireno) é submetido a uma reação de hidrogenação catalítica total com gás hidrogênio em excesso sob alta pressão e aquecimento. O produto orgânico completamente saturado obtido ao final da reação é o:",
            [
                "Etilciclo-hexano.",
                "Etilbenzeno.",
                "Metilciclo-hexano.",
                "Octano linear.",
                "1,2-dimetilciclo-hexano."
            ],
            "A",
            "O estireno possui um anel benzênico e uma cadeia lateral vinil ($\text{C}_6\text{H}_5-\text{CH}=\text{CH}_2$). Na hidrogenação total, consome-se 1 mol de $\text{H}_2$ para saturar o grupo vinil ($-\\text{CH}_2-\\text{CH}_3$) e 3 mols de $\text{H}_2$ para saturar o anel aromático transformando-o em ciclo-hexano. O produto final saturado é o etilciclo-hexano."
        ),
        # q38
        (
            "Em relação ao hidrocarboneto aromático naftaleno ($\text{C}_{10}\text{H}_8$), quantos mols de oxigênio gasoso ($\text{O}_2$) são rigorosamente necessários para realizar a combustão completa de 1 mol desse sólido?",
            [
                "12 mols de $\\text{O}_2$",
                "10 mols de $\\text{O}_2$",
                "14 mols de $\\text{O}_2$",
                "8 mols de $\\text{O}_2$",
                "15 mols de $\\text{O}_2$"
            ],
            "A",
            "Equação de combustão: $\\text{C}_{10}\\text{H}_8 + x\\,\\text{O}_2 \\to 10\\,\\text{CO}_2 + 4\\,\\text{H}_2\\text{O}$. Átomos de oxigênio nos produtos: $10 \\times 2 + 4 \\times 1 = 20 + 4 = 24$ átomos de O. Mols de $\\text{O}_2$: $24 / 2 = 12$ mols de $\\text{O}_2$."
        ),
        # q39
        (
            "Identifique a alternativa que apresenta exclusivamente hidrocarbonetos que pertencem à série homóloga dos alcenos:",
            [
                "Eteno, propeno, but-1-eno e pent-2-eno.",
                "Metano, eteno, propino e benzeno.",
                "Ciclopropano, ciclobutano e ciclopentano.",
                "Etino, propino, but-1-ino e pent-2-ino.",
                "Hexano, ciclo-hexeno e tolueno."
            ],
            "A",
            "Uma série homóloga é formada por compostos da mesma função química que diferem entre si sucessivamente por um grupo $-\\text{CH}_2-$. Os alcenos monoinsaturados de cadeia aberta $\\text{C}_2\\text{H}_4, \\text{C}_3\\text{H}_6, \\text{C}_4\\text{H}_8, \\text{C}_5\\text{H}_{10}$ formam uma série homóloga perfeita."
        ),
        # q40
        (
            "O hidrocarboneto alicíclico limoneno, constituinte principal do óleo essencial da casca de frutas cítricas como laranja e limão, possui fórmula molecular $\\text{C}_{10}\\text{H}_{16}$ e apresenta um anel de seis membros com duas duplas ligações (uma endocíclica e uma exocíclica). Quantos graus de insaturação o limoneno possui?",
            [
                "3 graus de insaturação (1 ciclo e 2 ligações duplas).",
                "2 graus de insaturação (apenas as duas ligações duplas).",
                "4 graus de insaturação (1 anel aromático e 1 ramificação).",
                "1 grau de insaturação correspondente ao anel.",
                "5 graus de insaturação distribuídos em ressonância."
            ],
            "A",
            "O alcano acíclico correspondente com 10 carbonos teria $\text{C}_{10}\text{H}_{22}$. O limoneno possui fórmula $\text{C}_{10}\text{H}_{16}$, faltando $22 - 16 = 6$ hidrogênios, o que equivale a $6 / 2 = 3$ graus de insaturação (1 anel fechado $+ 2$ ligações duplas $\text{C}=\text{C}$)."
        )
    ]

    questoes_dificeis = [
        # q41
        (
            "Uma amostra de $4,40\\,\\text{g}$ de uma mistura gasosa contendo exclusivamente propano ($\text{C}_3\text{H}_8$) e butano ($\text{C}_4\text{H}_{10}$) foi completamente submetida à combustão com excesso de oxigênio, produzindo $13,42\\,\\text{g}$ de dióxido de carbono ($\text{CO}_2$). Sabendo que as massas molares são: $\text{propano} = 44\\,\\text{g/mol}$, $\text{butano} = 58\\,\\text{g/mol}$ e $\text{CO}_2 = 44\\,\\text{g/mol}$, determine a porcentagem em massa de propano presente na mistura inicial:",
            [
                "Aproximadamente $50,0\\%$ de propano em massa.",
                "Aproximadamente $25,0\\%$ de propano em massa.",
                "Aproximadamente $75,0\\%$ de propano em massa.",
                "Aproximadamente $10,0\\%$ de propano em massa.",
                "Aproximadamente $90,0\\%$ de propano em massa."
            ],
            "A",
            "- **Etapa 1:** Montagem do sistema estequiométrico: Sejam $x$ o número de mols de $\\text{C}_3\\text{H}_8$ e $y$ o número de mols de $\\text{C}_4\\text{H}_{10}$. A massa total é: $44x + 58y = 4,40$. O número de mols de $\\text{CO}_2$ gerado é: $n_{\\text{CO}_2} = 13,42 / 44 = 0,305\\,\\text{mol}$. Como cada mol de propano produz 3 mols de $\\text{CO}_2$ e cada mol de butano produz 4 mols de $\\text{CO}_2$: $3x + 4y = 0,305$.\\n- **Etapa 2:** Resolução do sistema: multiplicando a segunda equação por $14,5$ ou isolando $x$: de $3x = 0,305 - 4y \\implies x = 0,10167 - 1,333y$. Substituindo na primeira: $44(0,10167 - 1,333y) + 58y = 4,40 \\implies 4,473 - 58,667y + 58y = 4,40 \\implies 0,073 = 0,667y \\implies y \\approx 0,038\\,\\text{mol}$ de butano. Massa de butano: $m_{\\text{butano}} = 0,038 \\times 58 \\approx 2,20\\,\\text{g}$. Massa de propano: $m_{\\text{propano}} = 4,40 - 2,20 = 2,20\\,\\text{g}$. Porcentagem em massa de propano: $(2,20 / 4,40) \\times 100 = 50,0\\%$."
        ),
        # q42
        (
            "Em uma refinaria, uma tonelada ($1.000\\,\\text{kg}$) de óleo combustível pesado contendo o alcano linear hexadecano ($\text{C}_{16}\text{H}_{34}$, massa molar $226\\,\\text{g/mol}$) é submetida ao craqueamento catalítico térmico completo, gerando uma mistura equimolar de octano ($\text{C}_8\text{H}_{18}$, massa molar $114\\,\\text{g/mol}$) e oct-1-eno ($\text{C}_8\text{H}_{16}$, massa molar $112\\,\\text{g/mol}$) segundo a reação: $\\text{C}_{16}\\text{H}_{34} \\to \\text{C}_8\\text{H}_{18} + \\text{C}_8\\text{H}_{16}$. Se o rendimento do processo for de $90,4\\%$, a massa de octano obtida para enriquecer o pool de gasolina é:",
            [
                "Aproximadamente $456\\,\\text{kg}$ de octano.",
                "Aproximadamente $504\\,\\text{kg}$ de octano.",
                "Aproximadamente $228\\,\\text{kg}$ de octano.",
                "Aproximadamente $904\\,\\text{kg}$ de octano.",
                "Aproximadamente $350\\,\\text{kg}$ de octano."
            ],
            "A",
            "- **Etapa 1:** Estequiometria teórica de 1 mol de reagente para 1 mol de produto: $226\\,\\text{g}$ de $\\text{C}_{16}\\text{H}_{34}$ produzem teoricamente $114\\,\\text{g}$ de $\\text{C}_8\\text{H}_{18}$. Para $1.000\\,\\text{kg}$ de hexadecano com $100\\%$ de rendimento: $m_{\\text{teórica}} = 1.000\\,\\text{kg} \\times (114 / 226) \\approx 504,4\\,\\text{kg}$ de octano.\\n- **Etapa 2:** Aplicação do rendimento industrial: Com eficiência de $90,4\\%$, a massa real obtida é: $m_{\\text{real}} = 504,4\\,\\text{kg} \\times 0,904 \\approx 456,0\\,\\text{kg}$ de octano."
        ),
        # q43
        (
            "O hidrocarboneto aromático policíclico cancerígeno benzo[a]pireno ($\text{C}_{20}\text{H}_{12}$), abundante na fumaça do tabaco e no alcatrão da queima de carvão, é formado pela condensação de cinco anéis benzênicos. Avalie a quantidade de elétrons pi ($\pi$) aromáticos deslocalizados e calcule a quantidade de ligações sigma ($\sigma$) carbono-carbono existentes no esqueleto molecular desse composto:",
            [
                "20 elétrons pi ($\pi$) deslocalizados e 24 ligações sigma ($\sigma$) carbono-carbono.",
                "18 elétrons pi ($\pi$) deslocalizados e 20 ligações sigma ($\sigma$) carbono-carbono.",
                "22 elétrons pi ($\pi$) deslocalizados e 26 ligações sigma ($\sigma$) carbono-carbono.",
                "16 elétrons pi ($\pi$) deslocalizados e 22 ligações sigma ($\sigma$) carbono-carbono.",
                "24 elétrons pi ($\pi$) deslocalizados e 25 ligações sigma ($\sigma$) carbono-carbono."
            ],
            "A",
            "- **Etapa 1:** Contagem dos elétrons $\\pi$: Como todos os 20 átomos de carbono do benzo[a]pireno possuem hibridização $sp^2$ e participam integralmente do sistema aromático conjugado plano, cada carbono fornece 1 elétron $p$ puro para a nuvem de ressonância, totalizando exatamente 20 elétrons $\\pi$.\\n- **Etapa 2:** Contagem das ligações $\\sigma$ $\\text{C}-\\text{C}$: Em um sistema policíclico planar formado por $V = 20$ vértices de carbono e $F = 5$ anéis (faces), a relação de Euler para grafos planares determina: $A = V + F - 1 = 20 + 5 - 1 = 24$ arestas (ligações $\\sigma$ entre átomos de carbono)."
        ),
        # q44
        (
            "Um determinado hidrocarboneto gasoso nas CNTP apresenta composição centesimal de $80,0\\%$ de carbono e $20,0\\%$ de hidrogênio em massa. Uma massa de $1,50\\,\\text{g}$ desse gás ocupa um volume de $1,12\\,\\text{L}$ nas CNTP (volume molar $= 22,4\\,\\text{L/mol}$). Sua fórmula molecular e a quantidade de ligações covalentes simples ($\sigma$) presentes em uma molécula dessa substância são:",
            [
                "$\\text{C}_2\\text{H}_6$ e 7 ligações simples sigma ($\\sigma$).",
                "$\\text{CH}_4$ e 4 ligações simples sigma ($\\sigma$).",
                "$\\text{C}_3\\text{H}_8$ e 10 ligações simples sigma ($\\sigma$).",
                "$\\text{C}_2\\text{H}_4$ e 5 ligações simples sigma ($\\sigma$).",
                "$\\text{C}_2\\text{H}_2$ e 3 ligações simples sigma ($\\sigma$)."
            ],
            "A",
            "- **Etapa 1:** Determinação da massa molar: $n = 1,12 / 22,4 = 0,050\\,\\text{mol}$. A massa molar é: $M = 1,50\\,\\text{g} / 0,050\\,\\text{mol} = 30,0\\,\\text{g/mol}$. Em $30,0\\,\\text{g}$: massa de $\\text{C} = 0,80 \\times 30 = 24,0\\,\\text{g}$ ($24/12 = 2$ átomos de C); massa de $\\text{H} = 0,20 \\times 30 = 6,0\\,\\text{g}$ ($6/1 = 6$ átomos de H). A fórmula molecular é $\\text{C}_2\\text{H}_6$ (etano).\\n- **Etapa 2:** Contagem de ligações $\\sigma$: No etano ($\text{H}_3\text{C}-\text{CH}_3$), há 1 ligação simples $\text{C}-\text{C}$ e 6 ligações simples $\text{C}-\text{H}$, totalizando $1 + 6 = 7$ ligações covalentes simples $\\sigma$."
        ),
        # q45
        (
            "A combustão de $1,0\\,\\text{mol}$ de um alcadieno de cadeia aberta consumiu integralmente $7,0\\,\\text{mols}$ de gás oxigênio ($\text{O}_2$). Sabendo que a hidrogenação catalítica desse alcadieno com $\text{H}_2$ fornece um alcano ramificado contendo dois carbonos secundários, identifique o nome IUPAC do alcadieno:",
            [
                "2-metilbuta-1,3-dieno (isopreno).",
                "Penta-1,4-dieno.",
                "Hexa-1,5-dieno.",
                "2,3-dimetilbuta-1,3-dieno.",
                "Ciclo-hexadieno-1,3."
            ],
            "A",
            "- **Etapa 1:** Equação de combustão de um alcadieno acíclico ($\text{C}_n\text{H}_{2n-2}$): $\\text{C}_n\\text{H}_{2n-2} + \\left(\\frac{3n-1}{2}\\right)\\text{O}_2 \\to n\\,\\text{CO}_2 + (n-1)\\,\\text{H}_2\\text{O}$. Igualando o coeficiente do $\\text{O}_2$: $\\frac{3n-1}{2} = 7 \\implies 3n-1 = 14 \\implies 3n = 15 \\implies n = 5$. O hidrocarboneto possui 5 átomos de carbono ($\text{C}_5\text{H}_8$).\\n- **Etapa 2:** Análise estrutural: o enunciado informa que a hidrogenação total produz um alcano ramificado (isopentano: 2-metilbutano: $\text{CH}_3-\text{CH}(\text{CH}_3)-\text{CH}_2-\text{CH}_3$). O 2-metilbutano possui 3 carbonos primários, 1 secundário (carbono 3) e 1 terciário (carbono 2). Dentre os dienos de 5 carbonos ramificados, o 2-metilbuta-1,3-dieno é o isopreno."
        ),
        # q46
        (
            "Considere o hidrocarboneto cíclico não aromático ciclo-octatetraeno (COT, $\text{C}_8\text{H}_8$), que possui quatro ligações duplas conjugadas em um anel de 8 membros. Apesar de possuir ligações duplas alternadas, o composto não é aromático e reage prontamente como um alceno comum. A explicação físico-química definitiva para a não aromaticidade do COT reside no fato de que:",
            [
                "Se fosse planar, possuiria 8 elétrons pi ($\pi$), violando a Regra de Hückel ($4n$ antiaromático); por isso, a molécula adota conformação não planar em forma de banheira (tub-shaped) para escapar da desestabilização antiaromática.",
                "O anel é perfeitamente planar, mas todos os átomos de carbono apresentam hibridização $sp^3$.",
                "O ciclo-octatetraeno possui elétrons livres que neutralizam o campo magnético induzido.",
                "Os elétrons pi são expulsos do anel sob a forma de pósitrons térmicos.",
                "O composto é um polímero linear de cadeia aberta infinita sem ligações duplas."
            ],
            "A",
            "- **Etapa 1:** Análise do número de elétrons $\\pi$: O anel com 4 ligações duplas possui $4 \\times 2 = 8$ elétrons $\\pi$. Se fosse planar e conjugado, obedeceria à regra $4n$ ($n = 2$), o que caracterizaria um sistema antiaromático altamente instável energeticamente.\\n- **Etapa 2:** Conformação espacial de escape: Para evitar a antiaromaticidade, o anel de 8 membros flexiona-se fora do plano adotando a conformação de 'banheira' (*tub-shape*). Nessa geometria distorcida, os orbitais $p$ adjacentes não mantêm paralelismo contínuo, impedindo a sobreposição lateral efetiva e comportando-se simplesmente como 4 olefinas isoladas de alta reatividade."
        ),
        # q47
        (
            "Um químico adicionou bromo líquido ($\text{Br}_2$) dissolvido em tetracloreto de carbono ($\text{CCl}_4$) a dois frascos incolores rotulados A e B. O frasco A continha ciclo-hexeno e o frasco B continha benzeno. Observou-se a rápida descoloração da solução castanha-avermelhada no frasco A sem necessidade de catalisador, enquanto no frasco B a coloração permaneceu inalterada. Esse comportamento analítico comprova que:",
            [
                "O ciclo-hexeno sofre reação de adição eletrofílica imediata à dupla ligação $\text{C}=\text{C}$, ao passo que o benzeno resiste à adição para preservar a elevada energia de ressonância aromática do anel.",
                "O benzeno é um alcano saturado incapaz de sofrer qualquer tipo de transformação química.",
                "O ciclo-hexeno oxida o bromo a gás oxigênio incolor em meio aprótico.",
                "O benzeno possui caráter ácido extremo que neutraliza o halogênio por precipitação.",
                "O ciclo-hexeno é um composto aromático mais estável que o benzeno."
            ],
            "A",
            "- **Etapa 1:** No frasco A (ciclo-hexeno), a ligação pi localizada e exposta de um alceno comum reage espontaneamente via mecanismo de adição eletrofílica halogênica com $\text{Br}_2$, formando o 1,2-dibromociclo-hexano incolor e consumindo o bromo rapidamente.\\n- **Etapa 2:** No frasco B (benzeno), a adição de bromo destruiria a deslocalização contínua dos 6 elétrons $\pi$ e anularia a enorme energia de ressonância aromática (cerca de $150\\,\\text{kJ/mol}$). Por isso, o benzeno não sofre adição em condições brandas, exigindo ácidos de Lewis (como $\text{FeBr}_3$) para forçar reações de substituição eletrofílica que regenerem a aromaticidade."
        ),
        # q48
        (
            "Em relação ao hidrocarboneto aromático trifenileno ($\text{C}_{18}\text{H}_{12}$), formado por um anel central fundido a três anéis benzênicos periféricos em arranjo simétrico estrelado: determine a quantidade total de ligações simples sigma ($\sigma$) carbono-carbono e o número de elétrons pi ($\pi$) do sistema aromático:",
            [
                "21 ligações sigma ($\sigma$) $\\text{C}-\\text{C}$ e 18 elétrons pi ($\\pi$).",
                "18 ligações sigma ($\sigma$) $\\text{C}-\\text{C}$ e 12 elétrons pi ($\\pi$).",
                "24 ligações sigma ($\sigma$) $\\text{C}-\\text{C}$ e 16 elétrons pi ($\\pi$).",
                "20 ligações sigma ($\sigma$) $\\text{C}-\\text{C}$ e 20 elétrons pi ($\\pi$).",
                "19 ligações sigma ($\sigma$) $\\text{C}-\\text{C}$ e 14 elétrons pi ($\\pi$)."
            ],
            "A",
            "- **Etapa 1:** Contagem de carbonos e elétrons $\\pi$: A molécula de trifenileno contém 18 átomos de carbono, todos com hibridização $sp^2$ em um sistema planar conjugado. Logo, cada carbono contribui com 1 elétron $p$, totalizando 18 elétrons $\\pi$ (obedecendo a Hückel: $4n+2$ com $n=4$).\\n- **Etapa 2:** Contagem das ligações $\\sigma$ $\\text{C}-\\text{C}$: A estrutura possui 4 anéis fundidos (faces $F = 4$) e 18 vértices de carbono ($V = 18$). Aplicando a fórmula planar $A = V + F - 1 = 18 + 4 - 1 = 21$ ligações $\\sigma$ intercarbônicas."
        ),
        # q49
        (
            "Um volume de $100\\,\\text{mL}$ de um hidrocarboneto gasoso desconhecido foi misturado com $600\\,\\text{mL}$ de oxigênio gasoso ($\text{O}_2$) em um eudiômetro e submetido à queima completa por centelha elétrica. Após o resfriamento dos produtos à temperatura ambiente (com condensação total do vapor de água), o volume gasoso residual resultante foi de $450\\,\\text{mL}$. A passagem desse gás residual por uma solução concentrada de hidróxido de potássio ($\text{KOH}$) reduziu o volume para $150\\,\\text{mL}$ (oxigênio não reagido). A fórmula molecular do hidrocarboneto é:",
            [
                "$\\text{C}_3\\text{H}_6$",
                "$\\text{C}_3\\text{H}_8$",
                "$\\text{C}_2\\text{H}_6$",
                "$\\text{C}_4\\text{H}_8$",
                "$\\text{C}_4\\text{H}_{10}$"
            ],
            "A",
            "- **Etapa 1:** Determinação dos volumes consumidos e formados: O $\\text{KOH}$ absorve seletivamente o dióxido de carbono ($\text{CO}_2$). Logo: $V_{\\text{CO}_2} = 450 - 150 = 300\\,\\text{mL}$. Como reagiram $100\\,\\text{mL}$ do hidrocarboneto: $n_{\\text{C}} = 300 / 100 = 3$ átomos de carbono ($x = 3$).\\n- **Etapa 2:** Balanço de oxigênio: O volume de $\\text{O}_2$ inicialmente introduzido foi $600\\,\\text{mL}$ e sobraram $150\\,\\text{mL}$ não reagidos. Volume de $\\text{O}_2$ consumido: $V_{\\text{O}_2} = 600 - 150 = 450\\,\\text{mL}$. Pela estequiometria: $V_{\\text{O}_2} / V_{\\text{hidrocarboneto}} = (x + y/4) \\implies 450 / 100 = 4,5 = 3 + y/4 \\implies y/4 = 1,5 \\implies y = 6$. A fórmula molecular é $\\text{C}_3\\text{H}_6$ (propeno ou ciclopropano)."
        ),
        # q50
        (
            "A reação de polimerização do gás etino (acetileno) sob aquecimento e presença de catalisadores metálicos de níquel ou cobre promove uma trimetização cíclica de alto rendimento. O produto orgânico majoritário formado nessa transformação é:",
            [
                "Benzeno ($3\\,\\text{C}_2\\text{H}_2 \\to \\text{C}_6\\text{H}_6$).",
                "Ciclo-hexano.",
                "Hex-1-eno.",
                "Naftaleno.",
                "Buta-1,3-dieno."
            ],
            "A",
            "- **Etapa 1:** Trimerização do acetileno: Três moléculas do alcino etino ($\text{H}-\text{C}\equiv\text{C}-\text{H}$, $3 \\times \\text{C}_2\\text{H}_2 = \\text{C}_6\\text{H}_6$) passam por um rearranjo pericíclico em tubo de ferro aquecido ou na presença de complexos de Ziegler-Natta/Ni.\\n- **Etapa 2:** Uma ligação $\pi$ de cada acetileno se rompe para formar três novas ligações simples $\sigma$ carbono-carbono entre as moléculas, gerando o anel benzênico perfeitamente estabilizado por ressonância ($\text{C}_6\text{H}_6$)."
        ),
        # q51
        (
            "Considere o ânion ciclopentadienila ($\text{C}_5\text{H}_5^-$), gerado pela desprotonação do ciclopentadieno com base forte. Por que esse intermediário reativo possui estabilidade termodinâmica excepcionalmente anômala?",
            [
                "Porque o ânion adota geometria planar com cinco carbonos $sp^2$, compartilhando o par de elétrons livres do carbanion com as duas ligações duplas, totalizando exatamente 6 elétrons pi ($\pi$), o que satisfaz a Regra de Hückel ($4n+2$ com $n=1$) conferindo aromaticidade.",
                "Porque o ânion forma ligações iônicas intramoleculares que anulam suas cargas elétricas.",
                "Porque o carbono protonado converte-se em orbital $sp^3$ de altíssima densidade energética.",
                "Porque o composto perde sua ressonância eletrônica tornando-se parafínico.",
                "Porque os elétrons livres repelem os prótons do núcleo com força supercondutora."
            ],
            "A",
            "- **Etapa 1:** Contagem dos elétrons deslocalizados: O ciclopentadieno neutro possui 4 elétrons $\pi$ (duas duplas ligações). Ao perder um próton ($\text{H}^+$), o carbono $sp^3$ restante adota hibridização $sp^2$, alocando seu par de elétrons livres não ligantes em um orbital $p$ perpendicular.\\n- **Etapa 2:** A sobreposição cíclica desse orbital $p$ com os orbitais $p$ das duas duplas gera uma nuvem planar contínua com $4 + 2 = 6$ elétrons $\pi$. Como 6 é um número de Hückel ($4(1)+2 = 6$), o ânion ciclopentadienila torna-se formalmente aromático, justificando o fato de o ciclopentadieno possuir um pKa incomumente ácido para um hidrocarboneto ($pKa \\approx 16$)."
        ),
        # q52
        (
            "Em contrapartida ao ânion ciclopentadienila, o cátion ciclopentadienila ($\text{C}_5\text{H}_5^+$), obtido pela perda teórica de um ânion hidreto, é extraordinariamente instável e difícil de ser sintetizado porque:",
            [
                "Apresenta 4 elétrons pi ($\pi$) em um sistema cíclico planar conjugado, enquadrando-se como uma espécie antiaromática de alta desestabilização quântica segundo a regra $4n$.",
                "Contém 6 elétrons pi e sofre desintegração por emissão alfa nuclear.",
                "Possui todos os átomos de carbono com hibridização $sp$ linear incompatível com o anel.",
                "Seus elétrons emparelham-se formando uma ligação quádrupla entre carbonos.",
                "O anel é grande demais para sustentar cargas elétricas positivas dispersas."
            ],
            "A",
            "- **Etapa 1:** No cátion $\text{C}_5\text{H}_5^+$, o carbono que perdeu o hidreto possui um orbital $p$ vazio. O sistema cíclico conjugado contém unicamente os elétrons das duas ligações duplas, totalizando 4 elétrons $\pi$.\\n- **Etapa 2:** Pela teoria dos orbitais moleculares, sistemas cíclicos planares conjugados com $4n$ elétrons $\pi$ ($n=1$) possuem elétrons desemparelhados em orbitais não ligantes degenerados (estado dirradicalar), configurando caráter antiaromático com energia substancialmente superior à de análogos de cadeia aberta."
        ),
        # q53
        (
            "A molécula do carotenoide beta-caroteno ($\text{C}_{40}\text{H}_{56}$), pigmento alaranjado antioxidante essencial da cenoura e precursor da vitamina A, possui uma extensa cadeia poliênica de 11 duplas ligações carbono-carbono conjugadas. Essa conjugação eletrônica estendida é diretamente responsável por:",
            [
                "Diminuir a diferença de energia entre o orbital ocupado de maior energia (HOMO) e o orbital desocupado de menor energia (LUMO), permitindo a absorção de fótons na região da luz visível azul-esverdeada e refletindo a cor alaranjada.",
                "Tornar o composto altamente solúvel em água por pontes de hidrogênio com a luz.",
                "Transformar a molécula em um condutor metálico rígido à temperatura ambiente.",
                "Anular a combustão do hidrocarboneto mesmo em presença de fogo direto.",
                "Conferir caráter aromático idêntico ao do benzeno em toda a cadeia aberta."
            ],
            "A",
            "- **Etapa 1:** Efeito da conjugação no gap eletrônico: Quanto maior o número de duplas ligações alternadas com ligações simples em ressonância, maior é a deslocalização dos elétrons $\pi$, o que reduz progressivamente o intervalo de energia ($\Delta E$) entre o HOMO e o LUMO.\\n- **Etapa 2:** Com 11 duplas conjugadas, a energia de transição $\pi \to \pi^*$ cai para a faixa de comprimentos de onda da luz visível (cerca de $450-480\\,\\text{nm}$, correspondente ao azul). A absorção da luz azul faz com que a cor complementar refletida seja o laranja vibrante característico."
        ),
        # q54
        (
            "Um alcano ramificado $X$ de massa molar $72,0\\,\\text{g/mol}$ foi submetido à reação de monocloração fotoquímica com gás cloro ($\text{Cl}_2$) na presença de luz ultravioleta. Surpreendentemente, a análise cromatográfica revelou a formação de um único produto monoclorado isomérico ($100\\%$ de seletividade estequiométrica). O hidrocarboneto $X$ e o nome IUPAC de seu derivado monoclorado são:",
            [
                "2,2-dimetilpropano (neopentano) e 1-cloro-2,2-dimetilpropano.",
                "Pentano linear e 1-cloropentano.",
                "2-metilbutano e 2-cloro-2-metilbutano.",
                "Ciclo-hexano e clorociclo-hexano.",
                "Butano e 1-clorobutano."
            ],
            "A",
            "- **Etapa 1:** Determinação da fórmula molecular: Como a massa molar é $72\\,\\text{g/mol}$: para alcanos $\text{C}_n\text{H}_{2n+2}$, $12n + 2n + 2 = 72 \implies 14n = 70 \implies n = 5$. O composto é um dos três isômeros do pentano ($\text{C}_5\text{H}_{12}$).\\n- **Etapa 2:** Análise de simetria: O pentano linear gera três isômeros de monocloração (1-cloro, 2-cloro e 3-cloropentano); o 2-metilbutano gera quatro isômeros (1-cloro, 2-cloro, 3-cloro e 1-cloro-2-metilbutano). Já o 2,2-dimetilpropano (neopentano) possui um carbono quaternário central ligado a quatro grupos metil perfeitamente equivalentes: todos os 12 hidrogênios são quimicamente indistinguíveis. A substituição de qualquer um deles resulta exclusivamente no 1-cloro-2,2-dimetilpropano (cloreto de neopentila)."
        ),
        # q55
        (
            "Em relação ao índice de octanagem da gasolina comercial brasileira, a adição compulsória de etanol anidro (atualmente em teor aproximado de $27\\%$) tem como efeito principal sobre a queima do combustível:",
            [
                "Elevar o índice antidetonante (octanagem RON/MON) da mistura devido à alta resistência do etanol à detonação, atuando como antidetonante oxigenado ecológico em substituição ao chumbo-tetraetila.",
                "Diminuir a densidade do combustível e acelerar a corrosão plástica no bico injetor.",
                "Reduzir o poder calorífico a zero por anulação das ligações químicas do combustível.",
                "Provocar a precipitação de fuligem de carbono puro no interior do cabeçote.",
                "Eliminar completamente as emissões de água e vapor na atmosfera urbana."
            ],
            "A",
            "- **Etapa 1:** Propriedades antidetonantes do etanol: O etanol possui elevado número de octanas (RON superior a 108), muito acima da gasolina pura base refinada (cerca de 80 a 87 octanas).\\n- **Etapa 2:** Benefício ambiental e químico: Ao ser misturado à gasolina, o etanol atua como agente antidetonante eficiente, permitindo taxas de compressão mais altas nos motores sem causar a batida de pino (detonação). Além disso, o oxigênio em sua molécula ($\text{C}_2\text{H}_5\text{OH}$) melhora a combustão e reduz as emissões de monóxido de carbono ($\text{CO}$), substituindo aditivos tóxicos como o chumbo-tetraetila e o MTBE."
        ),
        # q56
        (
            "O hidrocarboneto policíclico condensado coroneno ($\text{C}_{24}\text{H}_{12}$), denominado 'superbenzeno', é composto por um anel central de seis carbonos circundado simetricamente por seis anéis benzênicos fundidos formando um disco planar hexagonal. Quantos elétrons pi ($\pi$) e qual a fração atômica de hidrogênio em relação ao carbono na molécula de coroneno?",
            [
                "24 elétrons pi ($\pi$) deslocalizados e razão atômica H/C de 0,50 (12 H para 24 C).",
                "18 elétrons pi ($\pi$) deslocalizados e razão H/C de 1,00.",
                "30 elétrons pi ($\pi$) deslocalizados e razão H/C de 0,75.",
                "20 elétrons pi ($\pi$) deslocalizados e razão H/C de 0,25.",
                "26 elétrons pi ($\pi$) deslocalizados e razão H/C de 0,60."
            ],
            "A",
            "- **Etapa 1:** Contagem dos elétrons $\\pi$: Como todos os 24 átomos de carbono da rede planar do coroneno possuem orbitais $p$ paralelos compartilhados em ressonância aromática contínua, o sistema possui exatamente 24 elétrons $\\pi$ (com distribuição em dois circuitos concêntricos de sextetos aromáticos de Clar).\\n- **Etapa 2:** Razão estequiométrica: Os 12 hidrogênios ocupam as posições periféricas não compartilhadas dos seis anéis externos ($12$ átomos de H). A razão atômica hidrogênio/carbono é $12 / 24 = 0,50$. À medida que as folhas de hidrocarbonetos policíclicos crescem em direção ao grafeno, a razão H/C tende progressivamente a zero."
        ),
        # q57
        (
            "Em relação ao hidrocarboneto aromático estilbeno (1,2-difenileteno, $\text{C}_6\text{H}_5-\text{CH}=\text{CH}-\text{C}_6\text{H}_5$), o isômero geométrico trans-estilbeno possui ponto de fusão ($125^\\circ\\text{C}$) substancialmente superior ao do isômero cis-estilbeno ($6^\\circ\\text{C}$). A causa físico-química fundamental para essa discrepância térmica é:",
            [
                "A molécula do trans-estilbeno possui alta simetria planar centrosimétrica que favorece um empacotamento cristalino sólido muito mais eficiente e compacto do que a conformação cis distorcida por repulsão estérica entre os anéis.",
                "O trans-estilbeno estabelece ligações de hidrogênio intermoleculares fortes enquanto o cis não as possui.",
                "O cis-estilbeno sofre ionização espontânea à temperatura ambiente comportando-se como sal solúvel.",
                "O isômero trans possui massa molar duas vezes maior que o isômero cis.",
                "O cis-estilbeno decompõe-se espontaneamente liberando metano gasoso."
            ],
            "A",
            "- **Etapa 1:** No *trans*-estilbeno, os dois anéis benzênicos encontram-se em lados opostos da ligação dupla central, permitindo que a molécula adote uma conformação praticamente coplanar sem impedimento estérico severo, com momento dipolar nulo ($\mu = 0$) e elevada simetria cristalográfica.\\n- **Etapa 2:** No *cis*-estilbeno, a proximidade dos dois volumosos anéis fenila causa forte repulsão estérica entre seus hidrogênios orto, forçando os anéis a girarem fora do plano da dupla. Essa geometria tridimensional desfavorável impede o empacotamento compacto na rede sólida cristalina, reduzindo dramaticamente a energia necessária para fundir o retículo e derrubando o ponto de fusão para $6^\circ\text{C}$."
        ),
        # q58
        (
            "Um cilindro metálico selado de $10,0\\,\\text{L}$ contém uma mistura de metano ($\text{CH}_4$) e etino ($\text{C}_2\text{H}_2$) sob pressão total de $2,46\\,\\text{atm}$ a $27^\\circ\\text{C}$ ($300\\,\\text{K}$). Sabendo que a queima completa dessa mistura exigiu exatamente $2,30\\,\\text{mols}$ de gás oxigênio ($\text{O}_2$), a fração molar de etino na mistura gasosa é (Dado: $R = 0,082\\,\\text{atm}\\cdot\\text{L}/(\\text{mol}\\cdot\\text{K})$):",
            [
                "Fração molar de etino igual a 0,60 (ou $60\\%$).",
                "Fração molar de etino igual a 0,40 (ou $40\\%$).",
                "Fração molar de etino igual a 0,50 (ou $50\\%$).",
                "Fração molar de etino igual a 0,25 (ou $25\\%$).",
                "Fração molar de etino igual a 0,80 (ou $80\\%$)."
            ],
            "A",
            "- **Etapa 1:** Cálculo do número total de mols na mistura gasosa pela equação de Clapeyron: $n_{\\text{total}} = \\frac{PV}{RT} = \\frac{2,46 \\times 10,0}{0,082 \\times 300} = 1,00\\,\\text{mol}$.\\n- **Etapa 2:** Balanço de oxigênio: Sejam $x$ os mols de $\\text{CH}_4$ e $y$ os mols de $\\text{C}_2\\text{H}_2$. Com $x + y = 1,00 \\implies x = 1,00 - y$. As combustões consomem: $2\\,\\text{O}_2$ por mol de $\\text{CH}_4$ e $2,5\\,\\text{O}_2$ por mol de $\\text{C}_2\\text{H}_2$. Logo: $2x + 2,5y = 2,30 \\implies 2(1,00 - y) + 2,5y = 2,30 \\implies 0,5y = 0,30 \\implies y = 0,60\\,\\text{mol}$. A fração molar de etino é $0,60 / 1,00 = 0,60$ ($60\\%$)."
        ),
        # q59
        (
            "O hidrocarboneto acíclico 2,2,3,3-tetrametilbutano (hexametiletano, $\text{C}_8\text{H}_{18}$) possui uma estrutura esférica ultracompacta altamente ramificada. Em decorrência dessa conformação molecular quase esférica com alta simetria interna, essa substância apresenta:",
            [
                "Ponto de fusão extraordinariamente elevado ($101^\\circ\\text{C}$), sublimando facilmente próximo ao seu ponto de ebulição ($106^\\circ\\text{C}$), em nítido contraste com o n-octano líquido (PF de $-57^\\circ\\text{C}$).",
                "Ponto de fusão extremamente baixo de $-150^\\circ\\text{C}$ por ausência de ligações químicas estáveis.",
                "Aromaticidade imediata com condução de eletricidade em estado sólido.",
                "Reatividade explosiva com nitrogênio gasoso nas CNTP.",
                "Incapacidade absoluta de sofrer combustão em presença de fogo."
            ],
            "A",
            "- **Etapa 1:** A molécula do 2,2,3,3-tetrametilbutano é formada por dois grupos terc-butil conectados diretamente por uma ligação simples central. Seu formato globular esférico confere alta simetria tridimensional e entropia de fusão muito baixa.\\n- **Etapa 2:** Moléculas esféricas compactas empacotam-se com facilidade excepcional na rede cristalina sólida, exigindo altas energias térmicas para desestruturar o cristal. Por isso, funde a $101^\circ\text{C}$ (temperatura impressionantemente alta para um alcano de 8 carbonos) e entra em ebulição a $106^\circ\text{C}$, exibindo uma janela líquida de apenas $5^\circ\text{C}$."
        ),
        # q60
        (
            "Em relação ao hidrocarboneto aromático azuleno ($\text{C}_{10}\text{H}_8$), determine o número de elétrons pi ($\pi$) que participam da deslocalização aromática e justifique por que o azuleno absorve radiação na região da luz visível vermelha (refletindo sua cor azul intensa) enquanto o seu isômero naftaleno é um sólido branco incolor:",
            [
                "Possui 10 elétrons pi ($\pi$) em conformidade com Hückel ($4n+2$ para $n=2$); a separação de cargas entre o anel de sete membros (elétron-doador) e o anel de cinco membros (elétron-receptor) reduz substancialmente o gap de energia HOMO-LUMO em comparação ao naftaleno, permitindo absorção de fótons visíveis de menor energia ($600-700\\,\\text{nm}$).",
                "Possui 12 elétrons pi violando a regra de Hückel e emitindo fluorescência gama azul.",
                "Apresenta ligações iônicas puras entre os anéis que refletem o comprimento de onda do azul.",
                "É constituído por radicais livres monovalentes que interagem com o oxigênio atmosférico.",
                "O azuleno contém íons de cobre hidratados quelados em seu núcleo aromático."
            ],
            "A",
            "- **Etapa 1:** Contagem dos elétrons $\\pi$: O anel bicíclico fundido de 7 e 5 membros é formado por 10 carbonos $sp^2$, contendo 10 elétrons $\\pi$ deslocalizados ($4(2)+2 = 10$, aromático segundo Hückel).\\n- **Etapa 2:** Efeito dipolar e gap espectral: A estrutura dipolar canônica (cátion tropílio de 6 elétrons $\\pi$ fundido ao ânion ciclopentadienila de 6 elétrons $\\pi$) causa polarização interna permanente e estabiliza o orbital LUMO, estreitando drasticamente a diferença de energia HOMO-LUMO. Isso desloca a transição eletrônica para o espectro visível (absorção do vermelho/laranja), fazendo com que a substância seja intensamente azul, diferentemente do naftaleno apolar simétrico que absorve apenas no ultravioleta profundo."
        )
    ]

    corpo = cabecalho
    for idx, (enunciado, alts, gab, res) in enumerate(questoes_basicas, 1):
        corpo += f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: EM13CNT101 | dificuldade: basico | objeto: Hidrocarbonetos -->\n"
        corpo += f"### Questão {idx}\n\n{enunciado}\n\n"
        for l, alt in zip(['A', 'B', 'C', 'D', 'E'], alts):
            corpo += f"{l}) {alt}\n"
        corpo += f"\n**Gabarito:** {gab}\n\n**Resolução Comentada:**\n{res}\n\n"

    corpo += "## Nível Intermediário\n\n"
    for idx, (enunciado, alts, gab, res) in enumerate(questoes_intermediarias, 21):
        corpo += f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: EM13CNT104 | dificuldade: intermediario | objeto: Hidrocarbonetos -->\n"
        corpo += f"### Questão {idx}\n\n{enunciado}\n\n"
        for l, alt in zip(['A', 'B', 'C', 'D', 'E'], alts):
            corpo += f"{l}) {alt}\n"
        corpo += f"\n**Gabarito:** {gab}\n\n**Resolução Comentada:**\n{res}\n\n"

    corpo += "## Nível Difícil\n\n"
    for idx, (enunciado, alts, gab, res) in enumerate(questoes_dificeis, 41):
        corpo += f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: EM13CNT302 | dificuldade: dificil | objeto: Hidrocarbonetos -->\n"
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
    
    target = "content/medio/3-serie/quimica/cap-02-hidrocarbonetos/ebooks/hidrocarbonetos-exercicios.md"
    cmd = f'python validador_educamob.py temp_draft.md "{target}"'
    print(f"Executando validador: {cmd}")
    res = subprocess.run(cmd, shell=True, capture_output=True, text=True, encoding="utf-8")
    print(res.stdout)
    if res.stderr:
        print("STDERR:", res.stderr)
    
    if res.returncode == 0:
        print(f"Capítulo 02 (3ª Série) homologado com sucesso em: {target}")
    else:
        print(f"ERRO ao validar e homologar Capítulo 02! Código de retorno: {res.returncode}")
        exit(res.returncode)

if __name__ == "__main__":
    main()

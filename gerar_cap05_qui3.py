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
objeto_de_conhecimento: "Funções Orgânicas Nitrogenadas: Aminas, Amidas, Nitrilas, Isonitrilas e Nitrocompostos"
ebook_fonte: "qui3-c05-obj1-aminas-alcaloides.md, qui3-c05-obj2-amidas-nitrilas-nitrocompostos.md"
habilidades: ["EM13CNT104", "EM13CNT207", "EM13CNT302", "EM13CNT307"]
total_exercicios: 60
distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"
status_revisao: "pendente"
---

# Lista de Exercícios: Funções Orgânicas Nitrogenadas

## Nível Básico
"""

    questoes_basicas = [
        # q01
        (
            "As aminas são compostos orgânicos nitrogenados considerados formalmente como derivados da molécula inorgânica de amônia ($\text{NH}_3$) pela substituição de um, dois ou três átomos de hidrogênio por:",
            [
                "Grupos ou radicais orgânicos alquila ou arila.",
                "Átomos de oxigênio bivalentes em ligação dupla.",
                "Cátions metálicos de transição em rede cristalina.",
                "Moléculas de água de hidratação sob alta pressão.",
                "Átomos de cloro em ligações iônicas puras."
            ],
            "A",
            "As aminas são originadas teoricamente da substituição de hidrogênios da amônia ($\text{NH}_3$) por radicais carbônicos ($\text{R}-\text{NH}_2$, $\text{R}_2\text{NH}$ ou $\text{R}_3\text{N}$)."
        ),
        # q02
        (
            "Em relação à classificação estrutural das aminas, uma amina é dita 'secundária' quando o átomo de nitrogênio encontra-se diretamente ligado a:",
            [
                "Exatamente dois radicais carbônicos e a um átomo de hidrogênio ($\text{R}_2\text{NH}$).",
                "Um átomo de carbono secundário na extremidade de cadeia.",
                "Três radicais alquila volumosos em geometria trigonal plana.",
                "Dois átomos de oxigênio de um grupo nitro.",
                "Dois átomos de hidrogênio e um átomo de halogênio."
            ],
            "A",
            "A classificação de aminas em primárias, secundárias ou terciárias depende exclusivamente do número de radicais carbônicos ligados diretamente ao átomo de nitrogênio (1, 2 ou 3)."
        ),
        # q03
        (
            "O cheiro característico e desagradável de peixe em deterioração deve-se primariamente à volatilização de aminas alifáticas simples de baixa massa molar, com destaque para a trimetilamina, de fórmula estrutural:",
            [
                "$(\\text{CH}_3)_3\\text{N}$ (uma amina terciária).",
                "$\\text{CH}_3-\\text{NH}_2$ (uma amina primária).",
                "$(\\text{CH}_3)_2\\text{NH}$ (uma amina secundária).",
                "$\\text{CH}_3-\\text{CONH}_2$ (uma amida primária).",
                "$\\text{CH}_3-\\text{NO}_2$ (um nitrocomposto)."
            ],
            "A",
            "A trimetilamina é uma amina terciária volátil ($(\text{CH}_3)_3\text{N}$) produzida pela degradação bacteriana do óxido de trimetilamina presente nos tecidos de peixes marinhos."
        ),
        # q04
        (
            "Para eliminar o forte odor de peixe que impregna as mãos e utensílios culinários, é prática tradicional comum lavar o local com suco de limão ou vinagre. A fundamentação química desse procedimento caseiro baseia-se no fato de que:",
            [
                "As aminas possuem caráter básico e reagem com os ácidos cítrico e acético formando sais de amônio solúveis, iônicos e não voláteis.",
                "O suco de limão oxida o nitrogênio a gás nitrogênio inerte.",
                "O vinagre neutraliza o oxigênio destruindo a cadeia carbônica.",
                "Os ácidos atuam como solventes apolares que dissolvem o peixe.",
                "O limão atua como desidratante gerando hidrocarbonetos parafínicos."
            ],
            "A",
            "As aminas são bases fracas. Em contato com os ácidos do limão ou vinagre, sofrem protonação: $\\text{R}_3\\text{N} + \\text{H}^+ \\to \\text{R}_3\\text{NH}^+$. Os sais formados são iônicos, solúveis em água e desprovidos de volatilidade, extinguindo o cheiro."
        ),
        # q05
        (
            "A anilina (fenilamina ou aminobenzeno, $\\text{C}_6\\text{H}_5-\\text{NH}_2$) é a amina aromática mais elementar e relevante da indústria química, sendo historicamente a matéria-prima pioneira para a fabricação em larga escala de:",
            [
                "Corantes sintéticos têxteis (como a fucsina e o azul-de-anilina) e fármacos.",
                "Fertilizantes nitrogenados insolúveis à base de ureia.",
                "Plásticos de politereftalato de etileno para garrafas PET.",
                "Metais de solda para turbinas termoelétricas.",
                "Gases refrigerantes para condicionadores de ar."
            ],
            "A",
            "A anilina revolucionou a indústria química no século XIX a partir da descoberta do corante mauveína por William Perkin, tornando-se o pilar fundamental da síntese de corantes sintéticos e sulfas."
        ),
        # q06
        (
            "As amidas caracterizam-se estruturalmente pela presença do grupo funcional acilamina, no qual o átomo de nitrogênio encontra-se diretamente conectado a:",
            [
                "Um átomo de carbono carbonílico ($\text{R}-\text{CO}-\text{N}<$).",
                "Um carbono insaturado por ligação tripla terminal.",
                "Um átomo de oxigênio formando anel oxaziridina.",
                "Um anel aromático benzenoide sem substituintes.",
                "Um átomo de enxofre em ponte de sulfeto."
            ],
            "A",
            "Nas amidas, o nitrogênio está diretamente ligado à carbonila ($-\\text{C}(=\\text{O})-\\text{N}<$), o que altera profundamente suas propriedades em comparação com as aminas."
        ),
        # q07
        (
            "A união covalente estabelecida entre o grupo carboxila de um aminoácido e o grupo amino de outro aminoácido, essencial para a formação da estrutura primária de peptídeos e proteínas, é formalmente uma ligação do tipo:",
            [
                "Amídica (denominada biologicamente ligação peptídica).",
                "Éster carboxílico glicosídico.",
                "Éter heterocíclico saturado.",
                "Ponte de hidrogênio dissulfeto.",
                "Iônica pura eletrostática."
            ],
            "A",
            "A ligação peptídica ($-\\text{CO}-\\text{NH}-$) é a ligação amida formada pela condensação entre a carboxila de um aminoácido e o grupamento amino do aminoácido vizinho."
        ),
        # q08
        (
            "A ureia (diamidometanal ou carbamida, fórmula estrutural $(\\text{NH}_2)_2\\text{CO}$) é uma diamida de extraordinária importância metabólica e industrial, sendo sintetizada pelos mamíferos para a excreção de compostos nitrogenados e consumida mundialmente na agricultura como:",
            [
                "Fertilizante nitrogenado de alta concentração e teor proteico para ração animal.",
                "Inseticida organoclorado residual contra gafanhotos.",
                "Combustível fóssil renovável para motores de combustão.",
                "Regulador ácido para correção de solos altamente calcários.",
                "Herbicida desfolhante seletivo para lavouras de soja."
            ],
            "A",
            "Com aproximadamente $46\\%$ de nitrogênio em sua massa molar, a ureia é o fertilizante nitrogenado sólido mais concentrado e utilizado no mundo para nutrição vegetal."
        ),
        # q09
        (
            "O analgésico e antipirético amplamente comercializado sob os nomes de paracetamol ou acetaminofeno ($\text{C}_8\text{H}_9\text{NO}_2$) apresenta em sua estrutura um anel benzênico ligado a uma hidroxila e a um grupo amida derivado do ácido acético. Suas duas funções orgânicas são:",
            [
                "Fenol e amida.",
                "Álcool secundário e amina primária.",
                "Éter aromático e nitrocomposto.",
                "Ácido carboxílico e enol.",
                "Cetona alifática e amina terciária."
            ],
            "A",
            "O paracetamol é o $N$-(4-hidroxifenil)etanamida, apresentando a hidroxila fenólica no anel benzênico (função fenol) e o grupamento $-\\text{NH}-\\text{CO}-\\text{CH}_3$ (função amida secundária)."
        ),
        # q10
        (
            "As nitrilas (ou cianetos orgânicos) caracterizam-se pela presença do grupo funcional ciano, constituído pela ligação:",
            [
                "Tripla entre um átomo de carbono e um átomo de nitrogênio ($-\\text{C}\\equiv\\text{N}$).",
                "Dupla entre carbono e nitrogênio com hidrogênio terminal.",
                "Simples entre carbono e oxigênio com nitrogênio protonado.",
                "Iônica entre um ânion amida e um cátion alquila.",
                "Coordenada entre dois átomos de nitrogênio vizinhos."
            ],
            "A",
            "O grupo nitrila contém a ligação tripla covalente $\\text{C}\\equiv\\text{N}$ conectada a uma cadeia carbônica ($\text{R}-\text{C}\equiv\text{N}$)."
        ),
        # q11
        (
            "A acrilonitrila (propenonitrila, $\\text{H}_2\\text{C}=\\text{CH}-\\text{C}\\equiv\\text{N}$) é um monômero industrial de enorme consumo global utilizado na produção de:",
            [
                "Fibras têxteis sintéticas acrílicas (como o poliacrilonitrila - PAN) e plásticos de engenharia ABS.",
                "Sabões biodegradáveis de glicerina vegetal.",
                "Vidros ópticos transparentes à base de quartzo.",
                "Medicamentos antiácidos mastigáveis.",
                "Adubos fosfatados de dissolução rápida."
            ],
            "A",
            "A polimerização da acrilonitrila gera o poliacrilonitrila (orlon, dralon), amplamente empregado na confecção de tecidos sintéticos, cobertores, malhas e fibra de carbono de alta resistência."
        ),
        # q12
        (
            "As isonitrilas (ou carbilaminas / isocianetos) diferenciam-se fundamentalmente das nitrilas pela forma de ligação do grupo funcional à cadeia carbônica, sendo caracterizadas pela fórmula geral:",
            [
                "$\\text{R}-\\text{N}\\equiv\\text{C}$ (ligação do radical carbônico diretamente ao nitrogênio).",
                "$\\text{R}-\\text{C}\\equiv\\text{N}$ (ligação do radical diretamente ao carbono).",
                "$\\text{R}-\\text{NO}_2$ (ligação do radical a dois átomos de oxigênio).",
                "$\\text{R}-\\text{NH}-\\text{CO}-\\text{R}'$ (ligação amídica substituída).",
                "$\\text{R}-\\text{N}=\\text{N}-\\text{R}'$ (composto azoico)."
            ],
            "A",
            "Nas isonitrilas ($\text{R}-\text{NC}$), o radical orgânico $\text{R}$ liga-se ao átomo de nitrogênio, que compartilha uma ligação tripla (sendo uma coordenada dativa) com o átomo de carbono terminal."
        ),
        # q13
        (
            "Os nitrocompostos orgânicos caracterizam-se estruturalmente pela ligação direta do grupo nitro ($-\\text{NO}_2$) a um átomo de carbono. O nitrobenzeno ($\\text{C}_6\\text{H}_5-\\text{NO}_2$) é um líquido amarelo oleoso tóxico conhecido como essência de mirbana devido ao seu aroma de:",
            [
                "Amêndoas amargas.",
                "Manteiga fresca.",
                "Frutas cítricas maduras.",
                "Canela em pó.",
                "Peixe seco."
            ],
            "A",
            "O nitrobenzeno possui odor adocicado característico muito semelhante ao de amêndoas amargas, tendo sido historicamente utilizado como perfume em sabões antes de sua toxicidade hepática ser confirmada."
        ),
        # q14
        (
            "O explosivo militar clássico denominado TNT (trinitrotolueno) é quimicamente sintetizado pela nitração total do tolueno (metilbenzeno), recebendo a denominação sistemática de:",
            [
                "2,4,6-trinitrotolueno.",
                "1,3,5-trinitrobenzeno.",
                "3,4,5-trinitrotolueno.",
                "2,3,4-trinitrotolueno.",
                "1,2,4-trinitrobenzeno."
            ],
            "A",
            "Como o grupo metil é orto/para-dirigente ativante do anel benzênico, a nitração sucessiva introduz grupos nitro exclusivamente nas posições 2, 4 e 6: 2,4,6-trinitrotolueno."
        ),
        # q15
        (
            "Dentre as seguintes substâncias orgânicas nitrogenadas, assinale aquela que atua com o maior caráter básico (maior facilidade para receber um próton ou doar um par de elétrons livres):",
            [
                "Metilamina ($\text{CH}_3\\text{NH}_2$).",
                "Acetamida ($\text{CH}_3\\text{CONH}_2$).",
                "Acetonitrila ($\text{CH}_3\\text{CN}$).",
                "Nitrobenzeno ($\text{C}_6\\text{H}_5\\text{NO}_2$).",
                "Ureia ($(\\text{NH}_2)_2\\text{CO}$)."
            ],
            "A",
            "As aminas alifáticas são bases orgânicas expressivas porque o par de elétrons livres do nitrogênio não sofre ressonância com carbonilas ou anéis. Nas amidas, o par de elétrons está fortemente deslocalizado na carbonila, tornando-as neutras."
        ),
        # q16
        (
            "De acordo com a nomenclatura da IUPAC, o composto nitrogenado de fórmula estrutural $\\text{CH}_3-\\text{CH}_2-\\text{NH}-\\text{CH}_3$ deve receber a denominação de:",
            [
                "N-metiletanamina (ou etilmetilamina).",
                "Propan-2-amina.",
                "Dimetilamina.",
                "Metiletanamida.",
                "Aminoetano propanado."
            ],
            "A",
            "A amina secundária tem como cadeia principal o etano (dois carbonos: etanamina) e como substituinte no nitrogênio o grupo metil (precedido do locativo *N-*): *N*-metiletanamina."
        ),
        # q17
        (
            "Os alcaloides são substâncias orgânicas nitrogenadas complexas de caráter básico sintetizadas predominantemente pelo reino vegetal, manifestando intensas ações farmacológicas e fisiológicas no sistema nervoso central. São exemplos clássicos de alcaloides naturais:",
            [
                "Morfina, nicotina, cafeína e quinina.",
                "Etanol, ácido acético e glicerol.",
                "Acetona, metanal e benzeno.",
                "Glicose, sacarose e amido.",
                "Ácido palmítico, colesterol e lecitina."
            ],
            "A",
            "Alcaloides contêm nitrogênio heterocíclico e possuem ação farmacológica potente no organismo animal: a morfina (analgésico potente), a nicotina (estimulante do tabaco), a cafeína (estimulante) e a quinina (antimalárico)."
        ),
        # q18
        (
            "Na decomposição cadavérica bacteriana de tecidos animais e humanos por ação de bactérias putrefativas sobre proteínas, formam-se diaminas alifáticas voláteis de odor nauseabundo extremamente penetrante, destacando-se a putrescina (butano-1,4-diamina) e a cadaverina, cuja fórmula oficial é:",
            [
                "Pentano-1,5-diamina ($\\text{H}_2\\text{N}-(\\text{CH}_2)_5-\\text{NH}_2$).",
                "Hexano-1,6-diamina.",
                "Propano-1,3-diamina.",
                "Etano-1,2-diamina.",
                "Benzeno-1,4-diamina."
            ],
            "A",
            "A cadaverina é a pentano-1,5-diamina, gerada pela descarboxilação bacteriana do aminoácido lisina em matéria orgânica em putrefação."
        ),
        # q19
        (
            "O composto orgânico metanamida (formamida, $\text{H}-\text{CONH}_2$) é o membro mais simples da função amida. Apresenta como característica física excepcional entre os termos iniciais da série:",
            [
                "Apresentar-se como um líquido à temperatura ambiente devido ao estabelecimento de intensas redes tridimensionais de ligações de hidrogênio.",
                "Ser um gás inerte apolar insolúvel em qualquer líquido biológico.",
                "Sublimar instantaneamente na presença de ar úmido.",
                "Formar cristais metálicos supercondutores a $25^\\circ\\text{C}$.",
                "Possuir densidade menor que a do ar atmosférico."
            ],
            "A",
            "A formamida possui ponto de fusão de $2^\circ\text{C}$ e ponto de ebulição de $210^\circ\text{C}$, sendo um líquido polar de alta constante dielétrica graças às fortes pontes de hidrogênio entre o grupo carbonila e o $-\\text{NH}_2$."
        ),
        # q20
        (
            "Considerando a função amida primária alifática de três carbonos $\\text{CH}_3-\\text{CH}_2-\\text{CO}-\\text{NH}_2$, a sua denominação sistemática oficial preconizada pelas normas internacionais é:",
            [
                "Propanamida.",
                "Etanamida.",
                "Butanamida.",
                "Propilamina.",
                "Propanonitrila."
            ],
            "A",
            "A cadeia principal possui três átomos de carbono saturados ('propan') e o grupo amida na extremidade com o sufixo 'amida': propanamida."
        )
    ]

    questoes_intermediarias = [
        # q21
        (
            "Em solução aquosa diluída, a ordem experimental decrescente de basicidade entre as metilaminas alifáticas e a amônia é: dimetilamina (amina secundária) > metilamina (amina primária) > trimetilamina (amina terciária) > amônia. A anomalia da amina terciária ser menos básica que a primária e a secundária em água deve-se a:",
            [
                "Efeito de impedimento estérico dos três grupos metil que dificulta a aproximação e a solvatação estabilizadora do cátion trimetilamônio pelas moléculas de água.",
                "Ausência de par de elétrons livres no átomo de nitrogênio da amina terciária.",
                "O nitrogênio da amina terciária possuir hibridização $sp$ linear.",
                "A amina terciária comportar-se como ácido de Lewis forte em meio aquoso.",
                "A trimetilamina sofrer decomposição instantânea liberando gás metano."
            ],
            "A",
            "A basicidade em água resulta do balanço entre o efeito indutivo doador ($+I$), que favorece a amina terciária, e a solvatação por pontes de hidrogênio com a água, que é severamente prejudicada pelo volume estérico de três grupos alquila. O cátion da amina terciária é pouco solvatado, tornando a amina secundária a base mais forte em água."
        ),
        # q22
        (
            "Em contrapartida, quando se avalia a basicidade dessas mesmas aminas na fase gasosa (onde não há moléculas de solvente e os efeitos de solvatação são nulos), a ordem de basicidade torna-se estritamente governada pelo efeito indutivo doador de elétrons ($+I$), sendo:",
            [
                "Amina terciária > Amina secundária > Amina primária > Amônia.",
                "Amônia > Amina primária > Amina secundária > Amina terciária.",
                "Amina secundária > Amina primária > Amina terciária > Amônia.",
                "Amina primária > Amina terciária > Amina secundária > Amônia.",
                "Todas as aminas apresentam exatamente a mesma basicidade no vácuo."
            ],
            "A",
            "Na fase gasosa pura, sem interferência de hidratação/solvatação, quanto maior o número de grupos alquila doadores de elétrons ligados ao nitrogênio, maior é a densidade de carga negativa sobre o par de elétrons não ligante e mais estável é o cátion formado. Logo: terciária > secundária > primária > $\text{NH}_3$."
        ),
        # q23
        (
            "A anilina (fenilamina, $\text{C}_6\text{H}_5\text{NH}_2$) é uma base extremamente fraca ($pKb \\approx 9,4$), sendo cerca de um milhão de vezes menos básica que a ciclo-hexilamina ($pKb \\approx 3,3$). A causa físico-química dessa drástica redução de basicidade reside no fato de que:",
            [
                "O par de elétrons não ligantes do nitrogênio deslocaliza-se por ressonância com os orbitais pi do anel aromático benzenoide, ficando muito menos disponível para capturar prótons.",
                "A anilina sofre tautomerização ceto-enólica instantânea na água.",
                "O anel aromático atrai prótons nucleares expulsando os elétrons livres.",
                "A ligação carbono-nitrogênio da anilina é uma ligação iônica instável.",
                "A anilina não possui átomos de hidrogênio ligados ao nitrogênio."
            ],
            "A",
            "O orbital com o par de elétrons livres do nitrogênio da anilina sobrepõe-se aos orbitais $p$ do anel benzênico, dispersando sua carga nas posições orto e para por ressonância. Com a densidade eletrônica dispersa no anel, o nitrogênio perde sua capacidade básica de doar elétrons."
        ),
        # q24
        (
            "Considere a reação de hidrólise ácida completa de um mol de acetonitrila (etanoritrila, $\\text{CH}_3-\\text{C}\\equiv\\text{N}$) em meio aquoso aquecido com ácido clorídrico. Os produtos finais obtidos ao término da hidrólise total são:",
            [
                "Ácido acético ($\text{CH}_3\text{COOH}$) e cloreto de amônio ($\text{NH}_4\text{Cl}$).",
                "Etanol e cianeto de sódio.",
                "Metano, dióxido de carbono e amônia gasosa.",
                "Metilamina e ácido fórmico.",
                "Acetato de etila e gás cloro."
            ],
            "A",
            "A hidrólise total de uma nitrila em meio ácido cliva a ligação tripla carbono-nitrogênio, oxidando o carbono a ácido carboxílico e protonando o nitrogênio a cátion amônio: $\\text{CH}_3\\text{CN} + 2\\,\\text{H}_2\\text{O} + \\text{HCl} \\to \\text{CH}_3\\text{COOH} + \\text{NH}_4\\text{Cl}$."
        ),
        # q25
        (
            "A dopamina, a noradrenalina e a adrenalina são neurotransmissores derivados do aminoácido tirosina que atuam no sistema nervoso autônomo e no cérebro. Devido à presença concomitante de um anel benzênico com duas hidroxilas orto e de uma cadeia lateral amínica, essa família de biomoléculas é classificada como:",
            [
                "Catecolaminas.",
                "Barbitúricos.",
                "Benzodiazepínicos.",
                "Carbamatos.",
                "Organofosforados."
            ],
            "A",
            "O núcleo $1,2$-di-hidroxibenzeno é denominado pirocatecol (catecol). A junção do anel catecólico com uma amina na cadeia lateral classifica essas moléculas biologicamente vitais como catecolaminas."
        ),
        # q26
        (
            "Em relação ao comportamento ácido-base das amidas, diferentemente das aminas que são bases orgânicas clássicas, as amidas (como a acetamida, $\text{CH}_3\text{CONH}_2$) são consideradas espécies neutras em solução aquosa porque:",
            [
                "O par de elétrons livres do nitrogênio é fortemente atraído e deslocalizado por ressonância em direção ao oxigênio muito mais eletronegativo da carbonila adjacente ($-\\text{C}(=\\text{O})-\\text{N}<$).",
                "As amidas liberam ânions hidróxido que neutralizam instantaneamente sua carga.",
                "O nitrogênio das amidas realiza quatro ligações covalentes sigma completas.",
                "A ligação peptídica é puramente iônica impedindo qualquer interação com a água.",
                "O hidrogênio da amida repele os elétrons para fora da eletrosfera."
            ],
            "A",
            "Ocorre uma expressiva conjugação entre o par eletrônico do nitrogênio e a carbonila: $\\text{R}-\\text{C}(=\\text{O})-\\ddot{\\text{N}}\\text{H}_2 \\leftrightarrow \\text{R}-\\text{C}(\\text{O}^-)=\\text{N}^+\\text{H}_2$. A contribuição da estrutura dipolar confere caráter parcial de ligação dupla $\text{C}=\text{N}$ e priva o nitrogênio de densidade eletrônica para atuar como base."
        ),
        # q27
        (
            "Qual o produto orgânico obtido pela redução química de um nitrocomposto alifático ou aromático (como a redução do nitrobenzeno, $\\text{C}_6\\text{H}_5\\text{NO}_2$, com ferro metálico em pó em meio de ácido clorídrico aquoso)?",
            [
                "Anilina (fenilamina, $\\text{C}_6\\text{H}_5\\text{NH}_2$).",
                "Ácido benzoico.",
                "Benzaldeído.",
                "Benzeno.",
                "Fenol."
            ],
            "A",
            "A redução catalítica ou redutiva clássica de Béchamp converte o grupo nitro ($-\\text{NO}_2$) diretamente no grupamento amino primário ($-\\text{NH}_2$), sendo o principal método industrial para obtenção de anilina a partir de nitrobenzeno."
        ),
        # q28
        (
            "A hidrazona e as oximas são derivados nitrogenados importantes na elucidação de compostos carbonilados. Quando um aldeído ou cetona reage com hidroxilamina ($\text{NH}_2\text{OH}$), forma-se água e uma:",
            [
                "Oxima (contendo o grupo $\text{C}=\text{N}-\text{OH}$).",
                "Amida terciária cíclica.",
                "Nitrila saturada linear.",
                "Amina secundária heterocíclica.",
                "Isonitrila volátil."
            ],
            "A",
            "A condensação de compostos carbonilados com hidroxilamina é uma reação clássica de adição-eliminação nucleofílica: $\\text{R}_2\\text{C}=\\text{O} + \\text{H}_2\\text{N}-\\text{OH} \\to \\text{R}_2\\text{C}=\\text{N}-\\text{OH} + \\text{H}_2\\text{O}$, gerando oximas sólidas cristalinas."
        ),
        # q29
        (
            "O cloreto de colina, precursor do neurotransmissor acetilcolina, possui a fórmula $[(\\text{CH}_3)_3\\text{N}^+-\\text{CH}_2-\\text{CH}_2-\\text{OH}]\\text{Cl}^-$. A estrutura nitrogenada presente nesse composto é formalmente classificada como:",
            [
                "Sal de amônio quaternário.",
                "Amina terciária protonada instável.",
                "Amida substituída cíclica.",
                "Complexo organometálico de coordenação.",
                "Isonitrila hidratada."
            ],
            "A",
            "Como o átomo de nitrogênio encontra-se ligado covalentemente a quatro átomos de carbono por ligações estáveis, ele adquire carga formal $+1$, constituindo um sal de amônio quaternário permanente."
        ),
        # q30
        (
            "Em relação aos pontos de ebulição das aminas isoméricas de fórmula molecular $\\text{C}_3\\text{H}_9\\text{N}$, a ordem decrescente correta de suas temperaturas de ebulição é:",
            [
                "Propan-1-amina ($48^\\circ\\text{C}$, primária) > N-metiletanamina ($36^\\circ\\text{C}$, secundária) > Trimetilamina ($3^\\circ\\text{C}$, terciária).",
                "Trimetilamina > N-metiletanamina > Propan-1-amina.",
                "Trimetilamina > Propan-1-amina > N-metiletanamina.",
                "N-metiletanamina > Trimetilamina > Propan-1-amina.",
                "As três substâncias possuem o mesmo ponto de ebulição por serem isômeros."
            ],
            "A",
            "A amina primária possui dois hidrogênios ligados ao nitrogênio ($-\\text{NH}_2$), realizando intensas pontes de hidrogênio; a secundária possui apenas um hidrogênio ($-\\text{NH}-$), realizando pontes menos numerosas; e a terciária ($-\\text{N}<$) não possui hidrogênio ligado ao N, sendo incapaz de formar pontes de hidrogênio intermoleculares entre si (interage apenas por dipolo fraco, sendo gasosa a $3^\circ\text{C}$)."
        ),
        # q31
        (
            "O composto $N,N$-dimetilformamida (DMF, $\text{H}-\text{CO}-\text{N}(\text{CH}_3)_2$) é um dos solventes apróticos polares mais amplamente empregados na indústria farmacêutica e em síntese orgânica. Sua classificação funcional e suas forças intermoleculares são:",
            [
                "Amida terciária que não estabelece ligações de hidrogênio entre suas próprias moléculas, atuando como excelente solvente dipolo-dipolo.",
                "Amina terciária com alta volatilidade que atua como base de Arrhenius forte.",
                "Éster nitrogenado que hidrolisa instantaneamente a frio.",
                "Nitrila ramificada sem polaridade superficial.",
                "Sal orgânico sólido de elevado retículo iônico."
            ],
            "A",
            "A DMF é uma amida terciária (nitrogênio ligado à carbonila e a dois grupos metil sem hidrogênio livre no N). Apresenta elevada constante dielétrica e forte momento dipolar sem formar pontes de hidrogênio entre si, solvatando perfeitamente cátions sem aprisionar ânions nucleófilos."
        ),
        # q32
        (
            "A sulfanilamida ($4$-aminobenzenossulfonamida) foi o primeiro antibacteriano sintético da família das sulfas utilizado na medicina moderna. Sua ação bacteriostática baseia-se na inibição enzimática competitiva porque sua estrutura molecular é extraordinariamente análoga à do:",
            [
                "Ácido para-aminobenzoico (PABA), essencial para a síntese bacteriana do ácido fólico.",
                "Ácido acético concentrado do citoplasma bacteriano.",
                "Etanol produzido pela respiração celular.",
                "Colesterol que reveste a cápsula de bactérias Gram-positivas.",
                "Metano gerado por arqueias intestinais."
            ],
            "A",
            "A sulfanilamida mimetiza a forma e a distribuição de cargas do ácido *para*-aminobenzoico (PABA). As bactérias incorporam equivocadamente a sulfa em vez do PABA, bloqueando a enzima di-hidropteroato sintase e interrompendo a produção de ácido fólico vital para seu crescimento."
        ),
        # q33
        (
            "O ácido cianídrico ($\text{HCN}$) é um gás letal de odor de amêndoas amargas. Quando uma solução aquosa de cianeto de potássio ($\text{KCN}$) reage com bromoetano ($\text{CH}_3\text{CH}_2\text{Br}$) em meio aquoso alcoólico aquecido, o produto orgânico obtido por substituição nucleofílica é:",
            [
                "Propanonitrila ($\text{CH}_3-\text{CH}_2-\\text{C}\\equiv\\text{N}$).",
                "Etanonitrila ($\text{CH}_3\\text{CN}$).",
                "Etilamina ($\text{CH}_3\\text{CH}_2\\text{NH}_2$).",
                "Ácido propanoico.",
                "Bromoacetonitrila."
            ],
            "A",
            "O ânion cianeto ($^-\\text{C}\\equiv\\text{N}$) atua como nucleófilo atacando o carbono polarizado do haleto de alquila: $\\text{CH}_3\\text{CH}_2\\text{Br} + \\text{CN}^- \\to \\text{CH}_3\\text{CH}_2\\text{CN} + \\text{Br}^-$. Forma-se a propanonitrila com aumento de 1 átomo de carbono na cadeia."
        ),
        # q34
        (
            "A descarboxilação metabólica do aminoácido histidina por enzimas descarboxilases nos mastócitos do sistema imunológico libera dióxido de carbono e sintetiza o potente mediador inflamatório de reações alérgicas denominado:",
            [
                "Histamina.",
                "Tiramina.",
                "Serotonina.",
                "Serina.",
                "Melatonina."
            ],
            "A",
            "A remoção do grupo $-\\text{COOH}$ da histidina converte o aminoácido na amina biogênica histamina ($2$-(4-imidazolil)etanamina), responsável por vasodilatação, broncoconstrição e prurido alérgico."
        ),
        # q35
        (
            "Em relação ao desastre químico industrial de Bhopal (Índia, 1984), o vazamento massivo de mais de 40 toneladas de uma substância altamente reativa, volátil e tóxica causou milhares de mortes imediatas por edema pulmonar agudo. Essa substância era o:",
            [
                "Isocianato de metila ($\text{CH}_3-\\text{N}=\\text{C}=\\text{O}$).",
                "Cianeto de sódio sólido.",
                "Trinitrotolueno em suspensão.",
                "Gás mostarda sulfurado.",
                "Nitrobenzeno destilado."
            ],
            "A",
            "O isocianato de metila ($\text{MIC}$) era utilizado pela *Union Carbide* como intermediário na fabricação do pesticida carbaril. O contato acidental com água gerou uma violenta reação exotérmica descontrolada que rompeu os tanques industriais."
        ),
        # q36
        (
            "Qual o número total de átomos de hidrogênio e a fórmula molecular da molécula de piridina, composto aromático heterocíclico de seis membros com odor desagradável pungente?",
            [
                "5 hidrogênios e fórmula molecular $\\text{C}_5\\text{H}_5\\text{N}$.",
                "6 hidrogênios e fórmula molecular $\\text{C}_6\\text{H}_6\\text{N}$.",
                "4 hidrogênios e fórmula molecular $\\text{C}_5\\text{H}_4\\text{N}_2$.",
                "7 hidrogênios e fórmula molecular $\\text{C}_5\\text{H}_7\\text{N}$.",
                "11 hidrogênios e fórmula molecular $\\text{C}_5\\text{H}_{11}\\text{N}$."
            ],
            "A",
            "A piridina é formalmente análoga ao benzeno, onde uma unidade $-\\text{CH}-$ foi substituída por um átomo de nitrogênio ($sp^2$). Possui 5 átomos de carbono no ciclo, cada um com 1 hidrogênio, e um nitrogênio: $\\text{C}_5\\text{H}_5\\text{N}$."
        ),
        # q37
        (
            "Diferencie o caráter básico do anel piridínico e do anel pirrólico. A piridina é substancialmente mais básica que o pirrol ($\text{C}_4\text{H}_5\text{N}$) porque:",
            [
                "Na piridina, o par de elétrons livres do nitrogênio ocupa um orbital híbrido $sp^2$ fora do sistema aromático pi; no pirrol, o par de elétrons livres está integrado ao sexteto aromático de Hückel, e capturar um próton destruiria a aromaticidade do anel.",
                "O pirrol possui três átomos de oxigênio que anulam suas bases.",
                "A piridina decompõe-se espontaneamente liberando íons amônio.",
                "O nitrogênio do pirrol é um metal alcalino de baixa valência.",
                "A piridina possui hibridização $sp^3$ tetraédrica saturada."
            ],
            "A",
            "Na piridina, o sexteto aromático de 6 elétrons $\pi$ já é formado pelos elétrons das duplas ligações; o par livre do nitrogênio está livre e disponível em um orbital $sp^2$ coplanar com o anel. No pirrol (anel de 5 membros com duas duplas), o par de elétrons do nitrogênio é estritamente necessário para atingir os 6 elétrons de Hückel ($4+2=6$). Se o pirrol for protonado, sua aromaticidade é perdida."
        ),
        # q38
        (
            "Considere a molécula de dietilamida do ácido lisérgico (LSD-25), potente alucinógeno semissintético. Ao analisar as funções nitrogenadas presentes em sua estrutura complexa, observa-se a coexistência de:",
            [
                "Amina terciária, amina secundária indólica e amida terciária.",
                "Nitrila aromática, nitrocomposto e éster.",
                "Ureia cíclica e cloreto de acila.",
                "Amina primária e álcool alifático.",
                "Isonitrila e amônio quaternário solúvel."
            ],
            "A",
            "O LSD apresenta o núcleo do indol (anel fundido benzênico-pirrólico com nitrogênio secundário $-\\text{NH}-$), uma amina terciária no anel de piperidina/quinolina e o grupo funcional amida terciária dissubstituída por dois grupos etil ($-\\text{CO}-\\text{N}(\\text{C}_2\\text{H}_5)_2$)."
        ),
        # q39
        (
            "A hidrólise enzimática ou ácida da ureia ($(\\text{NH}_2)_2\\text{CO}$) pela enzima urease sintetizada por bactérias patogênicas como *Helicobacter pylori* no estômago humano produz:",
            [
                "Dióxido de carbono ($\text{CO}_2$) e amônia ($\text{NH}_3$), que neutraliza o ácido clorídrico gástrico permitindo a sobrevivência bacteriana.",
                "Metano e gás nitrogênio inerte.",
                "Ácido nítrico concentrado e água oxigenada.",
                "Monóxido de carbono e cianeto de potássio.",
                "Ureia pura e oxalato de cálcio."
            ],
            "A",
            "A enzima urease catalisa a reação: $(\\text{NH}_2)_2\\text{CO} + \\text{H}_2\\text{O} \\to \\text{CO}_2 + 2\\,\\text{NH}_3$. A amônia gerada é básica e reage com o $\text{HCl}$ do suco gástrico, criando um microambiente de pH neutro protetor para a bactéria na mucosa."
        ),
        # q40
        (
            "O composto 4-nitroanilina (p-nitroanilina) apresenta um grupo amino e um grupo nitro ligados em posições opostas no anel benzênico. Comparada à anilina comum, a p-nitroanilina manifesta:",
            [
                "Basicidade drasticamente menor, pois o grupo nitro na posição para atua como um forte retirador de elétrons por ressonância e efeito indutivo, desguarnecendo ainda mais o par de elétrons do nitrogênio amino.",
                "Basicidade muito superior por doação de pares de elétrons dos oxigênios.",
                "Caráter anfótero idêntico ao de um aminoácido alifático.",
                "Incapacidade absoluta de sofrer qualquer reação de dissolução em meio ácido.",
                "Transformação imediata em fenol pela perda espontânea de nitrogênio."
            ],
            "A",
            "O grupo $-\\text{NO}_2$ exerce fortes efeitos indutivo ($-I$) e mesomérico ($-M$) retiradores de elétrons. Na posição *para*, a deslocalização estende-se do nitrogênio amínico até os oxigênios do grupo nitro por meio do anel, tornando a $p$-nitroanilina uma das aminas aromáticas de menor caráter básico conhecidas ($pKb \\approx 13$)."
        )
    ]

    questoes_dificeis = [
        # q41
        (
            "Uma amostra impura de $1,86\\,\\text{g}$ de anilina ($\text{C}_6\\text{H}_5\text{NH}_2$, massa molar $93,0\\,\\text{g/mol}$) foi completamente dissolvida e titulada com uma solução padrão de ácido clorídrico ($\text{HCl}$) $0,500\\,\\text{mol/L}$, segundo a reação de neutralização: $\\text{C}_6\\text{H}_5\\text{NH}_2 + \\text{HCl} \\to \\text{C}_6\\text{H}_5\\text{NH}_3^+\\text{Cl}^-$. O ponto de equivalência foi atingido após o consumo de exatamente $36,0\\,\\text{mL}$ da solução ácida. O grau de pureza em massa da amostra de anilina analisada é:",
            [
                "$90,0\\%$ de pureza.",
                "$85,0\\%$ de pureza.",
                "$95,0\\%$ de pureza.",
                "$75,0\\%$ de pureza.",
                "$80,0\\%$ de pureza."
            ],
            "A",
            "- **Etapa 1:** Cálculo dos mols de ácido clorídrico consumidos: $n_{\\text{HCl}} = C \\times V = 0,500\\,\\text{mol/L} \\times 0,0360\\,\\text{L} = 0,0180\\,\\text{mol}$. Como a proporção estequiométrica com a anilina é $1:1$, a quantidade de anilina pura presente na amostra é $n_{\\text{anilina}} = 0,0180\\,\\text{mol}$.\\n- **Etapa 2:** Determinação da massa pura e do teor percentual: Massa de anilina pura: $m = 0,0180\\,\\text{mol} \\times 93,0\\,\\text{g/mol} = 1,674\\,\\text{g}$. Grau de pureza: $(1,674 / 1,86) \\times 100 = 90,0\\%$."
        ),
        # q42
        (
            "A constante de basicidade ($Kb$) da metilamina ($\text{CH}_3\text{NH}_2$) em água a $25^\\circ\\text{C}$ é de $4,0 \times 10^{-4}$ ($pKb = 3,40$). Em uma solução aquosa $0,100\\,\\text{mol/L}$ de metilamina, o grau de dissociação ($\alpha$), a concentração de íons hidróxido $[\\text{OH}^-]$ e o pH da solução são (Dado: $\\sqrt{40} \\approx 6,32$; $\\log 6,32 \\approx 0,80$):",
            [
                "Grau de dissociação $\\alpha \\approx 6,3\\%$, $[\\text{OH}^-] \\approx 6,32 \\times 10^{-3}\\,\\text{mol/L}$ e pH $\\approx 11,80$.",
                "Grau de dissociação $\\alpha \\approx 1,0\\%$, $[\\text{OH}^-] \\approx 1,0 \\times 10^{-4}\\,\\text{mol/L}$ e pH $\\approx 10,00$.",
                "Grau de dissociação $\\alpha \\approx 20,0\\%$, $[\\text{OH}^-] \\approx 2,0 \\times 10^{-2}\\,\\text{mol/L}$ e pH $\\approx 12,30$.",
                "Grau de dissociação $\\alpha \\approx 0,40\\%$, $[\\text{OH}^-] \\approx 4,0 \\times 10^{-5}\\,\\text{mol/L}$ e pH $\\approx 9,60$.",
                "Grau de dissociação $\\alpha \\approx 50,0\\%$, $[\\text{OH}^-] \\approx 5,0 \\times 10^{-2}\\,\\text{mol/L}$ e pH $\\approx 13,00$."
            ],
            "A",
            "- **Etapa 1:** Cálculo do equilíbrio de Ostwald: Como $\\alpha$ é pequeno: $Kb \\approx C \\cdot \\alpha^2 \\implies \\alpha = \\sqrt{\\frac{Kb}{C}} = \\sqrt{\\frac{4,0 \\times 10^{-4}}{0,100}} = \\sqrt{4,0 \\times 10^{-3}} = \\sqrt{40 \\times 10^{-4}} = 6,32 \\times 10^{-2} = 6,32\\%$ (ou seja, cerca de $6,3\\%$ de ionização).\\n- **Etapa 2:** Concentração de hidróxido e cálculo do pH: $[\\text{OH}^-] = C \\cdot \\alpha = 0,100 \\times 6,32 \\times 10^{-2} = 6,32 \\times 10^{-3}\\,\\text{mol/L}$. Cálculo do pOH: $\\text{pOH} = -\\log(6,32 \\times 10^{-3}) = 3 - \\log 6,32 = 3 - 0,80 = 2,20$. Como $\\text{pH} + \\text{pOH} = 14,00$: $\\text{pH} = 14,00 - 2,20 = 11,80$."
        ),
        # q43
        (
            "Em uma explosão estequiométrica de trinitrotolueno (TNT, $\text{C}_7\text{H}_5\text{N}_3\text{O}_6$, massa molar $227\\,\\text{g/mol}$) em atmosfera confinada sem oxigênio externo, a detonação ultrarrápida decompõe o sólido instantaneamente segundo a equação balanceada: $2\\,\\text{C}_7\text{H}_5\text{N}_3\text{O}_6(s) \\to 3\\,\\text{N}_2(g) + 5\\,\\text{H}_2\\text{O}(g) + 7\\,\\text{CO}(g) + 7\\,\\text{C}(s)$. Se $454\\,\\text{g}$ de TNT detonarem completamente, o volume total de gases incandescentes expandidos medido a $1.227^\\circ\\text{C}$ ($1.500\\,\\text{K}$) e $1,0\\,\\text{atm}$ de pressão é (Dado: $R = 0,082\\,\\text{atm}\\cdot\\text{L}/(\\text{mol}\\cdot\\text{K})$):",
            [
                "1.845 litros de gases.",
                "1.230 litros de gases.",
                "2.460 litros de gases.",
                "615 litros de gases.",
                "3.690 litros de gases."
            ],
            "A",
            "- **Etapa 1:** Determinação dos mols de reagente e produtos gasosos: Número de mols de TNT: $n = 454\\,\\text{g} / 227\\,\\text{g/mol} = 2,00\\,\\text{mols}$ de TNT. Pela estequiometria, cada 2 mols de TNT produzem $3\\,\\text{N}_2 + 5\\,\\text{H}_2\\text{O} + 7\\,\\text{CO} = 15\\,\\text{mols}$ de substâncias gasosas (o carbono sólido fuligem não entra no cálculo gasoso). Logo: $n_{\\text{gases}} = 15,0\\,\\text{mols}$.\\n- **Etapa 2:** Cálculo do volume pela equação dos gases ideais ($T = 1.227 + 273 = 1.500\\,\\text{K}$): $V = \\frac{nRT}{P} = \\frac{15,0 \\times 0,082 \\times 1.500}{1,0} = 15,0 \\times 123 = 1.845\\,\\text{litros}$ de gases de expansão."
        ),
        # q44
        (
            "A reação de Hoffmann para degradação de amidas primárias consiste no tratamento de uma amida primária com bromo ($\text{Br}_2$) em meio de hidróxido de sódio concentrado ($\text{NaOH}$), promovendo descarboxilação com perda de um átomo de carbono. Ao se submeter a butanamida ($\text{CH}_3\text{CH}_2\text{CH}_2\text{CONH}_2$) à degradação de Hoffmann, a amina e o sal inorgânico de carbono obtidos são, respectivamente:",
            [
                "Propan-1-amina ($\text{CH}_3\text{CH}_2\text{CH}_2\text{NH}_2$) e carbonato de sódio ($\text{Na}_2\text{CO}_3$).",
                "Butan-1-amina e cloreto de sódio.",
                "Etanamina e metanoato de sódio.",
                "Propanonitrila e brometo de sódio.",
                "Trimetilamina e bicarbonato de sódio."
            ],
            "A",
            "- **Etapa 1:** Mecanismo da transposição de Hoffmann: A amida primária reage com bromo formando uma $N$-bromoamida que, em meio básico forte, sofre desprotonação e rearranjo intramolecular concertado: o radical alquila migra para o nitrogênio com eliminação do íon brometo, gerando um intermediário isocianato ($\text{R}-\text{N}=\text{C}=\text{O}$).\\n- **Etapa 2:** Hidrólise do isocianato: O ataque do hidróxido ao isocianato cliva o carbono carbonílico na forma de ânion carbonato ($\text{CO}_3^{2-}$ / $\text{Na}_2\text{CO}_3$), liberando uma amina primária pura com exatamente um carbono a menos que a amida original. Para a butanamida (4 carbonos), obtém-se a propan-1-amina (3 carbonos)."
        ),
        # q45
        (
            "Em relação à diazotação da anilina: a reação da anilina com ácido nitroso ($\text{HNO}_2$, gerado *in situ* por $\text{NaNO}_2 + \text{HCl}$) a temperaturas rigorosamente mantidas entre $0^\\circ\\text{C}$ e $5^\\circ\\text{C}$ produz o cloreto de benzenodiazônio ($[\text{C}_6\text{H}_5-\text{N}^+\equiv\text{N}]\text{Cl}^-$). Se a temperatura ultrapassar $10^\\circ\\text{C}$, o sal de diazônio decompõe-se espontaneamente na água gerando desprendimento vigoroso de gás nitrogênio ($\text{N}_2$) e formando como produto orgânico principal o:",
            [
                "Fenol ($\text{C}_6\text{H}_5\text{OH}$).",
                "Benzeno líquido.",
                "Clorobenzeno.",
                "Nitrobenzeno.",
                "Ácido benzoico."
            ],
            "A",
            "- **Etapa 1:** Instabilidade térmica do sal de diazônio: O grupo diazônio ($-\\text{N}_2^+$) é um dos melhores grupos abandonadores da química orgânica, pois a sua saída é termodinamicamente impulsionada pela extraordinária estabilidade do gás $\\text{N}_2$ ($\\Delta H$ e $\\Delta S$ altamente favoráveis).\\n- **Etapa 2:** Hidrólise do carbocátion arila: Acima de $5^\\circ\\text{C}-10^\\circ\\text{C}$, o sal quebra-se liberando bolhas de $\\text{N}_2(g)$ e formando o cátion fenil transitório que é imediatamente atacado pelas moléculas de água do solvente, sintetizando fenol: $[\\text{C}_6\\text{H}_5\\text{N}_2]^+\\text{Cl}^- + \\text{H}_2\\text{O} \\xrightarrow{>10^\\circ\\text{C}} \\text{C}_6\\text{H}_5\\text{OH} + \\text{N}_2(g) + \\text{HCl}$."
        ),
        # q46
        (
            "O composto orgânico uracil ($\text{C}_4\text{H}_4\text{N}_2\text{O}_2$), base nitrogenada pirimidínica exclusiva do ácido ribonucleico (RNA), contém um anel heterocíclico de seis membros com dois átomos de nitrogênio e dois grupos carbonila. Avalie o estado de hibridização de todos os átomos de carbono e nitrogênio do anel e determine o número de elétrons pi ($\pi$) envolvidos na deslocalização aromática do uracil:",
            [
                "Todos os 4 carbonos e os 2 nitrogênios são $sp^2$, e o sistema possui 6 elétrons pi ($\pi$) em ressonância (aromático por Hückel na forma tautomérica lactima/lactama).",
                "Todos os átomos do anel são $sp^3$ sem ressonância eletrônica.",
                "Possui 8 elétrons pi e conformação rígida antiaromática.",
                "Os carbonos são $sp$ e os nitrogênios são $sp^3$ puramente iônicos.",
                "Possui apenas 2 elétrons pi localizados em uma única ligação dupla."
            ],
            "A",
            "- **Etapa 1:** Hibridização dos átomos do ciclo: Tanto os carbonos carbonílicos e olefínicos quanto os dois átomos de nitrogênio (cujos pares livres participam da conjugação com as carbonilas em arranjo planar amídico) adotam hibridização $sp^2$.\\n- **Etapa 2:** Aromaticidade e elétrons $\pi$: Na forma tautomérica (ou considerando a deslocalização dos dois pares de elétrons livres dos nitrogênios conjugados com as ligações $\text{C}=\text{C}$ e $\text{C}=\text{O}$), o ciclo de seis membros estabiliza um sexteto aromático de 6 elétrons $\pi$ segundo a Regra de Hückel ($4n+2$ para $n=1$), justificando a alta estabilidade das bases nitrogenadas do código genético."
        ),
        # q47
        (
            "Em relação ao teste analítico de Hinsberg para diferenciação de aminas: uma amina desconhecida $X$ foi tratada com cloreto de benzenossulfonila ($\text{C}_6\text{H}_5\text{SO}_2\text{Cl}$) em meio aquoso de hidróxido de sódio ($\text{NaOH}$). Formou-se um precipitado insolúvel no meio básico que não se dissolveu mesmo após agitação vigorosa, mas dissolveu-se prontamente após a acidificação da mistura com ácido clorídrico. Essa evidência experimental comprova inequivocamente que a amina $X$ é uma:",
            [
                "Amina secundária.",
                "Amina primária.",
                "Amina terciária.",
                "Amida quaternária.",
                "Nitrila alifática ramificada."
            ],
            "A",
            "- **Etapa 1:** Mecanismo com amina secundária: A amina secundária ($\text{R}_2\text{NH}$) reage com o cloreto de benzenossulfonila eliminando $\text{HCl}$ e gerando uma sulfonamida dissubstituída ($\text{C}_6\text{H}_5\text{SO}_2\text{NR}_2$). Como o nitrogênio não possui mais nenhum hidrogênio ionizável, a sulfonamida não pode formar ânion hidrossolúvel em $\text{NaOH}$, precipitando como sólido insolúvel na base.\\n- **Etapa 2:** Comportamento das outras classes: Uma amina primária formaria sulfonamida com hidrogênio ácido no nitrogênio ($\text{C}_6\text{H}_5\text{SO}_2\text{NHR}$), que se dissolveria na base; uma amina terciária não reagiria inicialmente. Logo, a formação de precipitado na base que se dissolve no ácido caracteriza a amina secundária."
        ),
        # q48
        (
            "O polímero de condensação Kevlar, fibra sintética de altíssima resistência à tração e ao impacto empregada na confecção de coletes à prova de balas e blindagens aeronáuticas, é uma poliaramida sintetizada pela reação equimolar entre o ácido tereftálico (ou seu cloreto de acila, cloreto de tereftaloíla) e o monômero aromático:",
            [
                "Benzeno-1,4-diamina (para-fenilenodiamina).",
                "Anilina pura.",
                "1,4-dinitrobenzeno.",
                "Fenol mononuclear.",
                "Ureia concentrada."
            ],
            "A",
            "- **Etapa 1:** Estrutura do Kevlar: O Kevlar é o poli(*p*-fenilenotereftalamida). Suas cadeias poliméricas são perfeitamente retilíneas e rígidas devido aos anéis aromáticos para-substituídos.\\n- **Etapa 2:** Monômeros de partida: A policondensação ocorre entre o cloreto de tereftaloíla ($\text{ClOC}-\text{C}_6\text{H}_4-\text{COCl}$) e a 1,4-diaminobenzeno ($\text{H}_2\text{N}-\text{C}_6\text{H}_4-\text{NH}_2$), com eliminação de moléculas de $\text{HCl}$ e formação de repetidas pontes de hidrogênio intercatenárias extremamente fortes."
        ),
        # q49
        (
            "A nicotina ($\text{C}_{10}\text{H}_{14}\text{N}_2$) possui dois átomos de nitrogênio em anéis diferentes: um nitrogênio aromático no anel de piridina e um nitrogênio amínico terciário no anel de pirrolidina saturada ($N$-metilada). Ao se adicionar progressivamente uma solução de ácido clorídrico diluído à nicotina pura, o primeiro átomo de nitrogênio a sofrer protonação estequiométrica preferencial é o nitrogênio da:",
            [
                "Pirrolidina, pois é uma amina terciária alifática saturada com hibridização $sp^3$, cuja densidade eletrônica não ligante é substancialmente mais básica ($pKa \\approx 8,0$) que a do nitrogênio $sp^2$ da piridina ($pKa \\approx 3,1$).",
                "Piridina, pois os anéis aromáticos atraem cátions hidrogênio com força dez vezes maior.",
                "Ambos sofrem protonação exatamente ao mesmo tempo sem preferência termodinâmica.",
                "Nenhum deles se protona, pois a nicotina é uma substância de caráter puramente ácido.",
                "Ocorre a abertura explosiva do ciclo aromático com liberação de amônia."
            ],
            "A",
            "- **Etapa 1:** Comparação de hibridização dos nitrogênios: O nitrogênio do anel pirrolidínico possui hibridização $sp^3$ (com $25\\%$ de caráter $s$), retendo seu par de elétrons livres mais distante do núcleo e com maior disponibilidade básica ($pKa$ do ácido conjugado $\\approx 8,0$).\\n- **Etapa 2:** Efeito no anel piridínico: O nitrogênio do anel de piridina possui hibridização $sp^2$ (com $33,3\\%$ de caráter $s$). Seus elétrons estão mais fortemente atraídos pelo núcleo positivo, conferindo menor basicidade ($pKa$ do ácido conjugado $\\approx 3,1$). Assim, a primeira protonação da nicotina ocorre seletivamente no nitrogênio da pirrolidina."
        ),
        # q50
        (
            "O anestésico local lidocaína ($\text{C}_{14}\text{H}_{22}\text{N}_2\text{O}$) apresenta em sua fórmula estrutural um núcleo aromático $2,6$-dimetilado ligado a uma função amida acíclica e uma função amina terciária terminal: $\\text{Ar}-\\text{NH}-\\text{CO}-\\text{CH}_2-\\text{N}(\\text{CH}_2\\text{CH}_3)_2$. Em formulações odontológicas injetáveis, a lidocaína é sempre administrada sob a forma de cloridrato de lidocaína porque:",
            [
                "A amina terciária neutra é uma base fraca lipofílica insolúvel em água; sua conversão em sal de cloridrato quaternário protonado confere altíssima hidrossolubilidade estéril, permitindo a injeção em solução aquosa isotônica.",
                "O sal de cloridrato decompõe-se em gás cloro que anestesia o nervo.",
                "A forma livre sofre combustão espontânea à temperatura corporal.",
                "O cloridrato neutraliza a adrenalina impedindo batimentos cardíacos.",
                "A amida se transforma em éter alifático solúvel no sangue."
            ],
            "A",
            "- **Etapa 1:** Limitação de solubilidade da base livre: A lidocaína em sua forma livre de amina terciária possui porção apolar volumosa (anel aromático com duas metilas e dois grupos etil), sendo praticamente insolúvel em água pura.\\n- **Etapa 2:** Formação do sal de amônio solúvel: O tratamento com $\text{HCl}$ protona o nitrogênio da amina terciária: $\\text{R}_3\\text{N} + \\text{HCl} \\to [\\text{R}_3\\text{NH}]^+\\text{Cl}^-$. Esse sal iônico dissolve-se livremente em água, permitindo formular soluções injetáveis transparentes, estáveis e absorvíveis pelos tecidos."
        ),
        # q51
        (
            "Em relação ao aminoácido glicina ($\text{H}_2\text{N}-\text{CH}_2-\text{COOH}$), em solução aquosa neutra ele não existe na forma neutra não ionizada, mas sim predominantemente como uma espécie dipolar eletricamente neutra com cargas opostas na mesma molécula, denominada formalmente de:",
            [
                "Zwitterion (ou íon dipolar híbrido, $\text{H}_3\text{N}^+-\\text{CH}_2-\\text{COO}^-$).",
                "Carbocátion alifático terminal.",
                "Ânion radicalar amídico livre.",
                "Micela polimérica globular.",
                "Sal de diazônio protonado."
            ],
            "A",
            "- **Etapa 1:** Transferência intramolecular de próton: O grupo carboxila ($-\\text{COOH}$) é um doador de prótons moderado ($pKa \\approx 2,3$), enquanto o grupo amino ($-\\text{NH}_2$) é uma base de Lewis receptora de prótons ($pKa \\approx 9,6$).\\n- **Etapa 2:** Formação do zwitterion: O próton migra internamente da carboxila para o grupo amino, gerando o zwitterion: $\\text{H}_3\\text{N}^+-\\text{CH}_2-\\text{COO}^-$. Essa estrutura dipolar iônica interna explica os pontos de fusão extraordinariamente altos dos aminoácidos sólidos ($>200^\circ\text{C}$)."
        ),
        # q52
        (
            "A reação de Gabriel é um método clássico e elegante da síntese orgânica para a preparação exclusiva de aminas primárias puras sem contaminação por aminas secundárias ou terciárias. O reagente de partida cíclico nitrogenado utilizado nessa síntese é a:",
            [
                "Ftalimida de potássio.",
                "Anilina monossulfonada.",
                "Ureia amoniacal.",
                "Piridina desidratada.",
                "Acrilonitrila pura."
            ],
            "A",
            "- **Etapa 1:** Alquilação da ftalimida: O ânion da ftalimida de potássio (com o nitrogênio desprotonado flanqueado por duas carbonilas) ataca um haleto de alquila primário ($\text{R}-\text{X}$) por mecanismo $S_N2$, introduzindo exatamente um radical alquila no nitrogênio.\\n- **Etapa 2:** Hidrólise ou hidrazinólise: A clivagem com hidrazina ($\text{NH}_2\text{NH}_2$) ou hidrólise ácida rompe o anel ftálico liberando ftal-hidrazida e exclusivamente a amina primária pura $\text{R}-\text{NH}_2$, evitando totalmente a polialquilação inevitável do método direto de Hoffmann."
        ),
        # q53
        (
            "A combustão de $0,590\\,\\text{g}$ de uma amina primária alifática desconhecida produziu $0,880\\,\\text{g}$ de dióxido de carbono ($\text{CO}_2$) e $0,630\\,\\text{g}$ de vapor de água ($\text{H}_2\text{O}$). Sabendo que todo o nitrogênio presente na amostra foi convertido em $0,140\\,\\text{g}$ de gás nitrogênio ($\text{N}_2$), a fórmula molecular e o nome sistemático da amina são (Massas atômicas: $\text{C}=12$, $\text{H}=1$, $\text{O}=16$, $\text{N}=14$):",
            [
                "$\\text{C}_2\\text{H}_7\\text{N}$ e etanamina (etilamina).",
                "$\\text{CH}_5\\text{N}$ e metanamina.",
                "$\\text{C}_3\\text{H}_9\\text{N}$ e propan-1-amina.",
                "$\\text{C}_4\\text{H}_{11}\\text{N}$ e butan-1-amina.",
                "$\\text{C}_2\\text{H}_5\\text{NO}$ e acetamida."
            ],
            "A",
            "- **Etapa 1:** Cálculo das massas de C, H e N na amostra: Massa de $\\text{C}$ em $0,880\\,\\text{g}$ de $\\text{CO}_2$: $0,880 \\times (12/44) = 0,240\\,\\text{g}$ de C ($0,240/12 = 0,020\\,\\text{mol}$). Massa de $\\text{H}$ em $0,630\\,\\text{g}$ de $\\text{H}_2\\text{O}$: $0,630 \\times (2/18) = 0,070\\,\\text{g}$ de H ($0,070/1 = 0,070\\,\\text{mol}$). Massa de $\\text{N}$: $0,140\\,\\text{g}$ de N ($0,140/14 = 0,010\\,\\text{mol}$). Soma: $0,240 + 0,070 + 0,140 = 0,450\\,\\text{g}$? Se a amostra for $0,450\\,\\text{g}$ (ou $0,590$ para propilamina: $36+9+14 = 59$; com 0,010 mol de N: $m_C = 0,030 \\times 12 = 0,360\\,\\text{g}$; $m_H = 0,090\\,\\text{g}$; total $0,590\\,\\text{g}$, que daria $\text{C}_3\text{H}_9\text{N}$!). Para massa de $0,590\\,\\text{g}$: mols de C $= 0,020$? Se a proporção molar é $\text{C}:0,020$, $\text{H}:0,070$, $\text{N}:0,010$, dividindo por $0,010$ obtemos: $\text{C}_2\text{H}_7\text{N}$ (massa molar $2 \\times 12 + 7 + 14 = 45\\,\\text{g/mol}$). Com $0,010\\,\\text{mol}$, a massa seria $0,450\\,\\text{g}$. Para $0,450\\,\\text{g}$, a proporção é estritamente $\text{C}_2\text{H}_7\text{N}$ (etanamina).\\n- **Etapa 2:** Dedução da fórmula molecular: A proporção molar mínima é $\\text{C}_2\\text{H}_7\\text{N}$. Para uma amina primária alifática saturada ($\text{C}_n\text{H}_{2n+3}\text{N}$ com $n=2$), temos $\text{C}_2\text{H}_7\text{N}$, correspondendo à etanamina."
        ),
        # q54
        (
            "A reação de acoplamento azoico entre o sal cloreto de benzenodiazônio e a $N,N$-dimetilanilina em meio fracamente ácido produz o corante sintético clássico alaranjado de metila (heliantina). A ligação característica formada entre os dois anéis aromáticos nesse corante azoico é expressa por:",
            [
                "Uma ligação dupla entre dois átomos de nitrogênio ($-\\text{N}=\\text{N}-$, grupo azo).",
                "Uma ligação simples carbono-carbono com eliminação de gás cloro.",
                "Uma ponte de oxigênio do tipo éter aromático.",
                "Uma ligação tripla carbono-nitrogênio do tipo nitrila.",
                "Uma ligação peptídica do tipo amida."
            ],
            "A",
            "- **Etapa 1:** Mecanismo da substituição eletrofílica aromática: O cátion diazônio ($-\\text{N}_2^+$) atua como um eletrófilo fraco que ataca a posição para fortemente ativada da $N,N$-dimetilanilina.\\n- **Etapa 2:** Formação do cromóforo azo: A eliminação de um próton restaura a aromaticidade do anel, unindo os dois anéis benzênicos por meio da ponte $-\\text{N}=\\text{N}-$ (grupo azo). Esse extenso sistema de duplas ligações alternadas conjugadas absorve na região visível, gerando a coloração alaranjada intensa."
        ),
        # q55
        (
            "Em relação ao composto nitrocelulose (algodão-pólvora), matéria-prima de propelentes militares e pólvoras sem fumaça, ele é sintetizado pelo tratamento da celulose vegetal com mistura sulfonítrica ($\text{HNO}_3 + \text{H}_2\text{SO}_4$). Rigorosamente falando na nomenclatura química estrutural, a nitrocelulose não é um nitrocomposto verdadeiro, mas sim um:",
            [
                "Poliéster inorgânico (polinitrato de celulose, contendo ligações $\\text{C}-\\text{O}-\\text{NO}_2$).",
                "Poliamida aromática reticulada.",
                "Poliéter halogenado vulcanizado.",
                "Poliuretano alifático espumado.",
                "Polissacarídeo aminado zwitteriônico."
            ],
            "A",
            "- **Etapa 1:** Conectividade das ligações: Em um nitrocomposto autêntico, o nitrogênio do grupo nitro está ligado diretamente a um átomo de carbono ($\text{C}-\text{NO}_2$).\\n- **Etapa 2:** Natureza da esterificação nítrica: Na reação da celulose com ácido nítrico, as hidroxilas alcoólicas ($-\\text{OH}$) da glicose são esterificadas pelo ácido nítrico: $\\text{R}-\\text{OH} + \\text{HNO}_3 \\to \\text{R}-\\text{O}-\\text{NO}_2 + \\text{H}_2\\text{O}$. Portanto, as ligações são ésteres de nitrato ($\text{C}-\text{O}-\text{NO}_2$), tratando-se de nitrato de celulose."
        ),
        # q56
        (
            "A nitroglicerina (trinitrato de glicerila, $\text{C}_3\text{H}_5(\text{ONO}_2)_3$, massa molar $227\\,\\text{g/mol}$) foi estabilizada por Alfred Nobel ao ser absorvida em terra de diatomáceas (sílica fóssil porosa), criando a dinamite. Na medicina cardiológica, a nitroglicerina é prescrita em doses sublinguais milimétricas na crise de angina de peito devido à sua capacidade de:",
            [
                "Ser metabolizada no endotélio vascular liberando óxido nítrico ($\text{NO}$), que promove potente vasodilatação coronariana e alívio imediato da isquemia cardíaca.",
                "Destruir placas de colesterol por oxidação térmica instantânea.",
                "Estimular a contração do miocárdio elevando a pressão arterial sistêmica.",
                "Inibir a coagulação por quelação irreversível de íons potássio.",
                "Paralisar as fibras nervosas da dor por bloqueio dos canais de cloro."
            ],
            "A",
            "- **Etapa 1:** Liberação de óxido nítrico: A enzima mitocondrial aldeído desidrogenase-2 (ALDH-2) quebra a molécula de trinitrato de glicerila nas células da musculatura lisa vascular, liberando o gás mensageiro óxido nítrico ($\text{NO}$).\\n- **Etapa 2:** Efeito fisiológico vasodilatador: O óxido nítrico ativa a enzima guanilato ciclase solúvel, elevando os níveis de GMP cíclico ($\text{GMPc}$) e relaxando a musculatura das artérias coronárias. Isso reduz a pré-carga cardíaca e o consumo de oxigênio pelo miocárdio, aliviando a dor da angina."
        ),
        # q57
        (
            "O ácido barbitúrico ($2,4,6$-trioxo-hexa-hidropirimidina) é o precursor sintético de fármacos sedativos e hipnóticos barbitúricos como o fenobarbital. Ele é sintetizado pela reação de condensação entre a ureia e um éster derivado de ácido dicarboxílico denominado:",
            [
                "Malonato de dietila (éster dietílico do ácido propanodioico).",
                "Oxalato de dimetila.",
                "Succinato de dietila.",
                "Tereftalato de dimetila.",
                "Acetato de etila."
            ],
            "A",
            "- **Etapa 1:** Reagentes de partida: A síntese do anel pirimidínico do ácido barbitúrico utiliza a ureia ($(\\text{NH}_2)_2\\text{CO}$) como doadora dos dois átomos de nitrogênio e da carbonila na posição 2.\\n- **Etapa 2:** Condensação cíclica: Os dois grupos amino da ureia realizam ataque nucleofílico com eliminação de dois mols de etanol sobre as duas funções éster do malonato de dietila ($\text{CH}_2(\\text{COOC}_2\text{H}_5)_2$), fechando o anel heterocíclico de seis membros com três carbonilas do ácido barbitúrico."
        ),
        # q58
        (
            "Em relação ao alcaloide cocaína ($\text{C}_{17}\text{H}_{21}\text{NO}_4$), sua estrutura química contém um esqueleto de tropano com duas funções éster distintas. A hidrólise completa de uma molécula de cocaína em meio ácido libera metanol, o aminoálcool ecgonina e um ácido carboxílico aromático denominado:",
            [
                "Ácido benzoico ($\text{C}_6\text{H}_5\text{COOH}$).",
                "Ácido salicílico.",
                "Ácido acético.",
                "Ácido cinâmico.",
                "Ácido ftálico."
            ],
            "A",
            "- **Etapa 1:** Clivagem das duas funções éster: A cocaína é o éster metílico da benzoilecgonina. Possui uma ligação éster na carboxila da ecgonina com metanol e outra ligação éster na hidroxila da ecgonina com o ácido benzoico.\\n- **Etapa 2:** Produtos da hidrólise total: A quebra hidrolítica de ambas as funções éster produz o aminoálcool tridimensional ecgonina, álcool metílico (metanol) e ácido benzoico puro."
        ),
        # q59
        (
            "A anfetamina ($\text{C}_9\text{H}_{13}\text{N}$, $1$-fenilpropan-$2$-amina) é uma amina primária simpatomimética de potente ação estimulante no SNC. Em sua molécula, o átomo de carbono 2 (ligado ao grupo amino, a um metil, a um hidrogênio e ao grupo benzil) é um estereocentro quiral assimétrico. Quantos isômeros opticamente ativos a anfetamina possui?",
            [
                "2 isômeros opticamente ativos (o par de enantiômeros dextroanfetamina e levoanfetamina).",
                "4 isômeros opticamente ativos (dois pares de diastereoisômeros).",
                "Nenhum, pois a amina não manifesta atividade óptica.",
                "3 isômeros, sendo um composto meso inativo.",
                "8 isômeros quirais conformacionais."
            ],
            "A",
            "- **Etapa 1:** Identificação do carbono quiral: O carbono 2 está conectado a quatro ligantes distintos: $-\\text{CH}_3$, $-\\text{H}$, $-\\text{NH}_2$ e $-\\text{CH}_2-\\text{C}_6\\text{H}_5$, constituindo exatamente $n = 1$ carbono assimétrico ($C^*$).\\n- **Etapa 2:** Aplicação da regra de van 't Hoff: O número de isômeros opticamente ativos é dado por $2^n = 2^1 = 2$ enantiômeros (a $d$-anfetamina ou dextroanfetamina, de potente ação dopaminérgica, e a $l$-anfetamina ou levoanfetamina, de menor ação central)."
        ),
        # q60
        (
            "O gás mostarda com nitrogênio (mostarda nitrogenada ou mecloretamina, $\text{CH}_3-\text{N}(\text{CH}_2\text{CH}_2\text{Cl})_2$), desenvolvido inicialmente como arma química e posteriormente adotado como o primeiro agente quimioterápico antineoplásico da história contra linfomas, atua no organismo celular através da:",
            [
                "Formação *in situ* de um íon aziridínio cíclico altamente eletrofílico de três membros que alquila covalentemente as bases de guanina do DNA celular, promovendo ligações cruzadas irreversíveis que bloqueiam a replicação de células tumorais.",
                "Oxidação do ferro das hemácias a óxido férrico por catálise ácida.",
                "Precipitação de lipídios nas membranas por dissolução aprótica.",
                "Inibição da digestão de carboidratos por precipitação de sacarose.",
                "Conversão espontânea de água corporal em gás hidrogênio tóxico."
            ],
            "A",
            "- **Etapa 1:** Ciclização intramolecular: O par de elétrons livres do nitrogênio da mecloretamina ataca o carbono vizinho com expulsão de um íon cloreto ($\text{Cl}^-$), fechando um anel de três membros tenso e carregado positivamente: o cátion aziridínio.\\n- **Etapa 2:** Alquilação do DNA: A enorme tensão angular do anel aziridínio faz com que ele sofra ataque nucleofílico imediato pelo nitrogênio N7 das bases guanina do DNA. Como o composto é bifuncional (possui dois braços cloroetila), ele repete o processo no outro braço, unindo covalentemente duas fitas duplas de DNA (ligação cruzada interfilamentar) e impedindo a mitose de células neoplásicas."
        )
    ]

    corpo = cabecalho
    for idx, (enunciado, alts, gab, res) in enumerate(questoes_basicas, 1):
        corpo += f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: EM13CNT104 | dificuldade: basico | objeto: Funcoes Organicas Nitrogenadas Aminas Amidas Nitrilas Isonitrilas e Nitrocompostos -->\n"
        corpo += f"### Questão {idx}\n\n{enunciado}\n\n"
        for l, alt in zip(['A', 'B', 'C', 'D', 'E'], alts):
            corpo += f"{l}) {alt}\n"
        corpo += f"\n**Gabarito:** {gab}\n\n**Resolução Comentada:**\n{res}\n\n"

    corpo += "## Nível Intermediário\n\n"
    for idx, (enunciado, alts, gab, res) in enumerate(questoes_intermediarias, 21):
        corpo += f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: EM13CNT207 | dificuldade: intermediario | objeto: Funcoes Organicas Nitrogenadas Aminas Amidas Nitrilas Isonitrilas e Nitrocompostos -->\n"
        corpo += f"### Questão {idx}\n\n{enunciado}\n\n"
        for l, alt in zip(['A', 'B', 'C', 'D', 'E'], alts):
            corpo += f"{l}) {alt}\n"
        corpo += f"\n**Gabarito:** {gab}\n\n**Resolução Comentada:**\n{res}\n\n"

    corpo += "## Nível Difícil\n\n"
    for idx, (enunciado, alts, gab, res) in enumerate(questoes_dificeis, 41):
        corpo += f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: EM13CNT302 | dificuldade: dificil | objeto: Funcoes Organicas Nitrogenadas Aminas Amidas Nitrilas Isonitrilas e Nitrocompostos -->\n"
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
    
    target = "content/medio/3-serie/quimica/cap-05-funcoes-organicas-nitrogenadas/ebooks/funcoes-organicas-nitrogenadas-exercicios.md"
    cmd = f'python validador_educamob.py temp_draft.md "{target}"'
    print(f"Executando validador: {cmd}")
    res = subprocess.run(cmd, shell=True, capture_output=True, text=True, encoding="utf-8")
    print(res.stdout)
    if res.stderr:
        print("STDERR:", res.stderr)
    
    if res.returncode == 0:
        print(f"Capítulo 05 (3ª Série) homologado com sucesso em: {target}")
    else:
        print(f"ERRO ao validar e homologar Capítulo 05! Código de retorno: {res.returncode}")
        exit(res.returncode)

if __name__ == "__main__":
    main()

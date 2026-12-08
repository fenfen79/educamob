# -*- coding: utf-8 -*-
"""
Script de geração e homologação da Lista de Exercícios:
Capítulo 09: Isomeria Espacial (Química III - 3ª Série EM)
Objeto: Isomeria Espacial: Isomeria Geométrica (Cis-Trans / E-Z) e Isomeria Óptica (Quiralidade)
Habilidades BNCC: EM13CNT101, EM13CNT104, EM13CNT207, EM13CNT302, EM13CNT307
"""

import sys
import subprocess
from difflib import SequenceMatcher

DEST_PATH = "content/medio/3-serie/quimica/cap-09-isomeria-espacial/ebooks/isomeria-espacial-exercicios.md"

FRONTMATTER = """---
série: "3ª Série"
disciplina: "Química"
objeto_de_conhecimento: "Isomeria Espacial: Isomeria Geométrica (Cis-Trans / E-Z) e Isomeria Óptica (Quiralidade)"
ebook_fonte: "qui3-c09-obj1-isomeria-geometrica-cis-trans-ez.md, qui3-c09-obj2-isomeria-optica-quiralidade.md"
habilidades: ["EM13CNT101", "EM13CNT104", "EM13CNT207", "EM13CNT302", "EM13CNT307"]
total_exercicios: 60
distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"
status_revisao: "pendente"
---

# Lista de Exercícios: Isomeria Espacial
"""

questoes = [
    # =========================================================================
    # NÍVEL BÁSICO (q01 a q20)
    # =========================================================================
    {
        "id": "q01",
        "dificuldade": "basico",
        "habilidade": "EM13CNT101",
        "objeto": "Isomeria Geométrica",
        "enunciado": "A ocorrência de isomeria geométrica (cis-trans) em alcenos acíclicos requer obrigatoriamente a presença de dois fatores estruturais simultâneos: uma ligação dupla que impeça a livre rotação e:",
        "alternativas": {
            "A": "Dois ligantes diferentes entre si em cada um dos carbonos integrantes da dupla ligação.",
            "B": "Quatro ligantes rigorosamente idênticos conectados aos dois carbonos.",
            "C": "Pelo menos um anel aromático conjugado na extremidade da cadeia.",
            "D": "Um heteroátomo de nitrogênio ou oxigênio posicionado entre os carbonos.",
            "E": "Três ligações triplas consecutivas sem átomos de hidrogênio."
        },
        "gabarito": "A",
        "explicacao": "Para que haja isomeria cis-trans em alcenos, é indispensável que a rotação em torno do eixo $\\text{C}=\\text{C}$ seja impedida pela sobreposição $\\pi$, e que em cada átomo de carbono da dupla os dois grupos ligados sejam diferentes ($R_1 \\ne R_2$ e $R_3 \\ne R_4$)."
    },
    {
        "id": "q02",
        "dificuldade": "basico",
        "habilidade": "EM13CNT101",
        "objeto": "Isomeria Cis-Trans",
        "enunciado": "No but-2-eno ($\\text{CH}_3-\\text{CH}=\\text{CH}-\\text{CH}_3$), o isômero que apresenta os dois grupos metila posicionados do mesmo lado do plano imaginário perpendicular que passa pela dupla ligação recebe a designação de:",
        "alternativas": {
            "A": "Cis-but-2-eno.",
            "B": "Trans-but-2-eno.",
            "C": "Isobuteno.",
            "D": "Ciclobutano.",
            "E": "But-1-eno."
        },
        "gabarito": "A",
        "explicacao": "O prefixo latino 'cis' indica que os ligantes principais idênticos ou de maior prioridade (no caso, os grupos metila) situam-se do mesmo lado do plano da ligação dupla."
    },
    {
        "id": "q03",
        "dificuldade": "basico",
        "habilidade": "EM13CNT101",
        "objeto": "Isomeria Cis-Trans",
        "enunciado": "Qual dos seguintes hidrocarbonetos monoinsaturados NÃO apresenta isomeria geométrica cis-trans?",
        "alternativas": {
            "A": "Prop-1-eno ($\\text{CH}_2=\\text{CH}-\\text{CH}_3$).",
            "B": "But-2-eno ($\\text{CH}_3-\\text{CH}=\\text{CH}-\\text{CH}_3$).",
            "C": "Pent-2-eno ($\\text{CH}_3-\\text{CH}=\\text{CH}-\\text{CH}_2\\text{CH}_3$).",
            "D": "Hex-3-eno ($\\text{CH}_3\\text{CH}_2-\\text{CH}=\\text{CH}-\\text{CH}_2\\text{CH}_3$).",
            "E": "1,2-dicloroeteno ($\\text{CHCl}=\\text{CHCl}$)."
        },
        "gabarito": "A",
        "explicacao": "No propeno, o carbono 1 está ligado a dois átomos idênticos de hidrogênio ($- \\text{CH}_2$). Como os ligantes desse carbono são iguais, a inversão espacial não gera uma nova molécula, impossibilitando a isomeria geométrica."
    },
    {
        "id": "q04",
        "dificuldade": "basico",
        "habilidade": "EM13CNT104",
        "objeto": "Quiralidade e Carbono Assimétrico",
        "enunciado": "Um átomo de carbono é classificado como assimétrico ou centro quiral ($C^*$) quando se encontra hibridizado em $sp^3$ e ligado covalentemente a:",
        "alternativas": {
            "A": "Quatro grupos ou átomos ligantes completamente diferentes entre si.",
            "B": "Três átomos de hidrogênio e um grupo alquila linear.",
            "C": "Duas ligações duplas conjugadas lineares.",
            "D": "Dois átomos de cloro e dois de flúor.",
            "E": "Quatro átomos de carbono com o mesmo número de massa."
        },
        "gabarito": "A",
        "explicacao": "O carbono assimétrico (centro estereogênico) possui geometria tetraédrica ($sp^3$) e está unido a quatro grupos ligantes distintos ($a \\ne b \\ne c \\ne d$), gerando assimetria molecular e ausência de plano interno de simetria."
    },
    {
        "id": "q05",
        "dificuldade": "basico",
        "habilidade": "EM13CNT104",
        "objeto": "Enantiômeros",
        "enunciado": "Dois isômeros espaciais que guardam entre si a relação de objeto e imagem especular e que não podem ser sobrepostos no espaço tridimensional são denominados:",
        "alternativas": {
            "A": "Enantiômeros (ou antípodas ópticos).",
            "B": "Diastereoisômeros geométricos.",
            "C": "Isômeros de função.",
            "D": "Tautômeros dinâmicos.",
            "E": "Isômeros conformacionais de cadeira."
        },
        "gabarito": "A",
        "explicacao": "Enantiômeros são estereoisômeros que se relacionam como imagens especulares não sobreponíveis (como as mãos esquerda e direita), exibindo quiralidade."
    },
    {
        "id": "q06",
        "dificuldade": "basico",
        "habilidade": "EM13CNT207",
        "objeto": "Atividade Óptica",
        "enunciado": "Ao atravessar uma substância opticamente ativa colocada em um polarímetro, o plano de vibração da luz polarizada sofre rotação. Uma substância que desvia o plano da luz para o lado direito (sentido horário) é classificada como:",
        "alternativas": {
            "A": "Dextrogira (indicada pelo sinal $+$ ou prefixo d).",
            "B": "Levogira (indicada pelo sinal $-$ ou prefixo l).",
            "C": "Racêmica inativa.",
            "D": "Mesoaquiral.",
            "E": "Anisotrópica planar."
        },
        "gabarito": "A",
        "explicacao": "Compostos que giram o plano da luz polarizada no sentido horário (para a direita do observador) são chamados de dextrogiros ($d$ ou $+$), enquanto os que giram no sentido anti-horário são levogiros ($l$ ou $-$)."
    },
    {
        "id": "q07",
        "dificuldade": "basico",
        "habilidade": "EM13CNT207",
        "objeto": "Mistura Racêmica",
        "enunciado": "Uma mistura racêmica (ou racemato) é constituída por uma proporção equimolar ($50\\%$ e $50\\%$) de dois enantiômeros (dextrogiro e levogiro). Em relação ao desvio da luz polarizada, a mistura racêmica apresenta:",
        "alternativas": {
            "A": "Inatividade óptica por compensação externa, pois os desvios iguais e opostos de ambos os enantiômeros anulam-se mutuamente.",
            "B": "Atividade óptica dupla no sentido horário.",
            "C": "Fluorescência verde visível a olho nu.",
            "D": "Inversão da cor da luz para o espectro infravermelho.",
            "E": "Desvio dependente unicamente da pressão atmosférica local."
        },
        "gabarito": "A",
        "explicacao": "Como os dois enantiômeros possuem rotações específicas de mesma magnitude mas com sinais contrários ($+\\alpha$ e $-\\alpha$), a presença de quantidades equimolares em solução neutraliza macroscopicamente o desvio polarimétrico por compensação externa."
    },
    {
        "id": "q08",
        "dificuldade": "basico",
        "habilidade": "EM13CNT307",
        "objeto": "Gorduras Trans",
        "enunciado": "Na hidrogenação industrial parcial de óleos vegetais para fabricação de margarinas, ácidos graxos insaturados naturais com conformação cis sofrem isomerização parcial formando ácidos graxos trans. O consumo frequente de gorduras trans é prejudicial à saúde cardiovascular porque:",
        "alternativas": {
            "A": "Eleva os níveis sanguíneos de colesterol LDL ('ruim') e reduz os de HDL ('bom'), aumentando o risco de aterosclerose.",
            "B": "Promove a dissolução imediata do esqueleto ósseo por acidez metabólica.",
            "C": "Impede a respiração celular por neutralização irreversível de hemoglobina.",
            "D": "Causa a perda repentina da visão noturna por destruição de vitamina A.",
            "E": "Bloqueia a filtração renal formando cristais de carbono elementar."
        },
        "gabarito": "A",
        "explicacao": "Gorduras trans possuem cadeias lineares rígidas que se empacotam como gorduras saturadas, alterando negativamente o perfil lipídico sérico ao aumentar o colesterol aterogênico (LDL) e reduzir o protetor (HDL)."
    },
    {
        "id": "q09",
        "dificuldade": "basico",
        "habilidade": "EM13CNT104",
        "objeto": "Carbono Quiral no Ácido Lático",
        "enunciado": "O ácido lático (ácido 2-hidroxipropanoico, $\\text{CH}_3-\\text{CH}(\\text{OH})-\\text{COOH}$) é produzido nos músculos durante exercícios anaeróbicos intensos. Quantos átomos de carbono quiral assimétrico existem na molécula do ácido lático?",
        "alternativas": {
            "A": "Exatamente 1 carbono quiral (o carbono 2).",
            "B": "Nenhum carbono quiral.",
            "C": "Dois carbonos quirais.",
            "D": "Três carbonos quirais.",
            "E": "Quatro centros estereogênicos."
        },
        "gabarito": "A",
        "explicacao": "No ácido lático, o carbono 2 está conectado a 4 ligantes diferentes: $-\\text{CH}_3$, $-\\text{H}$, $-\\text{OH}$ e $-\\text{COOH}$, constituindo um centro quiral assimétrico ($n=1$)."
    },
    {
        "id": "q10",
        "dificuldade": "basico",
        "habilidade": "EM13CNT101",
        "objeto": "Sistema E-Z",
        "enunciado": "O sistema de nomenclatura estereoquímica $E-Z$ foi desenvolvido pela IUPAC para superar as limitações da nomenclatura cis-trans tradicional quando os alcenos apresentam três ou quatro ligantes distintos. Esse sistema baseia-se na determinação da prioridade dos grupos ligantes pelas Regras de:",
        "alternativas": {
            "A": "Cahn-Ingold-Prelog (CIP).",
            "B": "Kekulé e van 't Hoff.",
            "C": "Markovnikov e Saytzeff.",
            "D": "Arrhenius e Brønsted-Lowry.",
            "E": "Lewis e Dalton."
        },
        "gabarito": "A",
        "explicacao": "As regras de prioridade de Cahn-Ingold-Prelog (CIP) ordenam os ligantes com base no número atômico ($Z$) decrescente dos átomos diretamente conectados aos carbonos da dupla."
    },
    {
        "id": "q11",
        "dificuldade": "basico",
        "habilidade": "EM13CNT101",
        "objeto": "Sistema E-Z",
        "enunciado": "No sistema $E-Z$, um alceno recebe a denominação $(Z)$ quando os dois grupos de maior prioridade em cada carbono da dupla ligação encontram-se:",
        "alternativas": {
            "A": "Do mesmo lado do plano da ligação dupla (da palavra alemã *zusammen*, juntos).",
            "B": "Em lados opostos do plano da ligação dupla (da palavra alemã *entgegen*, opostos).",
            "C": "Conectados exatamente ao mesmo átomo de carbono terminal.",
            "D": "Alinhados em geometria perfeitamente colinear de 180 graus.",
            "E": "Totalmente desprovidos de elétrons na camada de valência."
        },
        "gabarito": "A",
        "explicacao": "A letra $Z$ provém do alemão *zusammen* (juntos), designando o arranjo onde os grupos de maior prioridade estão do mesmo lado da dupla. A letra $E$ vem de *entgegen* (opostos), para lados contrários."
    },
    {
        "id": "q12",
        "dificuldade": "basico",
        "habilidade": "EM13CNT307",
        "objeto": "Farmacologia dos Enantiômeros",
        "enunciado": "A tragédia histórica da talidomida na década de 1950 evidenciou a crucial importância da estereoisomeria na indústria farmacêutica. Enquanto um dos enantiômeros atuava eficientemente como sedativo e antinauseante em gestantes, o outro enantiômero causava:",
        "alternativas": {
            "A": "Severa ação teratogênica, provocando má-formação congênita nos membros de fetos (focomelia).",
            "B": "Hipervitaminose instantânea com necrose dos dentes.",
            "C": "Aceleração metabólica levando a queimaduras espontâneas.",
            "D": "Petrificação das cartilagens articulares por depósito de sílica.",
            "E": "Mutação celular que transformava glóbulos brancos em hemácias."
        },
        "gabarito": "A",
        "explicacao": "A molécula de talidomida é quiral. Enquanto o enantiômero R conferia efeito sedativo terapêutico contra náuseas, o enantiômero S possuía potente atividade teratogênica, causando o nascimento de milhares de crianças com focomelia (ausência ou encurtamento dos membros)."
    },
    {
        "id": "q13",
        "dificuldade": "basico",
        "habilidade": "EM13CNT104",
        "objeto": "Regra de van 't Hoff",
        "enunciado": "Para uma molécula orgânica que apresenta $n$ átomos de carbono quirais assimétricos diferentes entre si e nenhuma simetria interna, o número máximo de isômeros opticamente ativos ($IOA$) previsto pela Regra de van 't Hoff é dado por:",
        "alternativas": {
            "A": "$2^n$.",
            "B": "$2n$.",
            "C": "$n^2$.",
            "D": "$2^{n-1}$.",
            "E": "$n + 2$."
        },
        "gabarito": "A",
        "explicacao": "Segundo a formulação clássica de van 't Hoff e Le Bel, uma molécula com $n$ carbonos assimétricos dissimilares possui $2^n$ isômeros opticamente ativos (que se combinam aos pares em $2^{n-1}$ misturas racêmicas)."
    },
    {
        "id": "q14",
        "dificuldade": "basico",
        "habilidade": "EM13CNT101",
        "objeto": "Isomeria Geométrica em Ciclos",
        "enunciado": "A isomeria geométrica cis-trans pode manifestar-se em compostos cíclicos saturados (como no 1,2-dimetilciclopropano) devido à:",
        "alternativas": {
            "A": "Rigidez do anel carbônico, que impede a livre rotação em torno das ligações simples carbono-carbono que integram o ciclo.",
            "B": "Presença obrigatória de ligações duplas conjugadas dentro do anel.",
            "C": "Existência de elétrons pi livres flutuando sobre o plano do ciclo.",
            "D": "Incompatibilidade da geometria cíclica com o elemento hidrogênio.",
            "E": "Formação de radicais livres transitórios em temperatura ambiente."
        },
        "gabarito": "A",
        "explicacao": "Nos cicloalcanos, a estrutura fechada do anel impede que os átomos de carbono girem livremente em torno das ligações simples sem romper o ciclo. Grupos substituintes podem assim estar fixados no mesmo lado da face do anel (cis) ou em faces opostas (trans)."
    },
    {
        "id": "q15",
        "dificuldade": "basico",
        "habilidade": "EM13CNT207",
        "objeto": "Propriedades Físicas dos Enantiômeros",
        "enunciado": "Dois enantiômeros puros de uma mesma substância quiral apresentam propriedades físicas escalares em ambiente aquiral (como ponto de fusão, ponto de ebulição, densidade e solubilidade em solventes apolares):",
        "alternativas": {
            "A": "Rigorosamente idênticas entre si.",
            "B": "Completamente dissemelhantes e de ordens de grandeza distintas.",
            "C": "Opostas em sinal com valores positivos e negativos.",
            "D": "Nulas no enantiômero levogiro e infinitas no dextrogiro.",
            "E": "Idênticas apenas quando submetidos a temperaturas próximas do zero absoluto."
        },
        "gabarito": "A",
        "explicacao": "Como os enantiômeros possuem as mesmíssimas distâncias interatômicas e interações intramoleculares, suas forças intermoleculares em meio aquiral são rigorosamente iguais. Eles compartilham idênticos pontos de fusão, ebulição, densidade e solubilidade em solventes aquirais."
    },
    {
        "id": "q16",
        "dificuldade": "basico",
        "habilidade": "EM13CNT104",
        "objeto": "Composto Meso",
        "enunciado": "Um composto meso é definido como uma substância que possui centros quirais assimétricos em sua estrutura molecular, mas que é globalmente opticamente inativa devido à:",
        "alternativas": {
            "A": "Presença de um plano interno de simetria que divide a molécula em duas metades especulares que se compensam internamente.",
            "B": "Mistura em proporções iguais de dois líquidos dextrogiros puros.",
            "C": "Destruição da luz polarizada por absorção total na faixa ultravioleta.",
            "D": "Ausência de hidrogênios conectados aos carbonos tetraédricos.",
            "E": "Inexistência de elétrons de valência em seus orbitais híbridos sp3."
        },
        "gabarito": "A",
        "explicacao": "Um composto meso possui centros estereogênicos, mas é aquiral e opticamente inativo por possuir um plano interno de simetria (ou centro de inversão) que divide a molécula em metades especulares opostas (compensação interna)."
    },
    {
        "id": "q17",
        "dificuldade": "basico",
        "habilidade": "EM13CNT302",
        "objeto": "Diastereoisômeros",
        "enunciado": "Na classificação ampla da estereoisomeria, quando comparamos dois isômeros de configuração espacial que não são imagens especulares reflexivas um do outro, eles recebem formalmente a designação de:",
        "alternativas": {
            "A": "Diastereoisômeros (ou diastereômeros).",
            "B": "Enantiômeros perfeitos.",
            "C": "Tautômeros funcionais.",
            "D": "Isômeros de núcleo.",
            "E": "Isômeros de compensação homogênea."
        },
        "gabarito": "A",
        "explicacao": "Diastereoisômeros são estereoisômeros que não são imagens no espelho um do outro. Ao contrário dos enantiômeros, os diastereoisômeros exibem propriedades físicas (pontos de fusão, ebulição, solubilidade) e reatividades químicas diferentes."
    },
    {
        "id": "q18",
        "dificuldade": "basico",
        "habilidade": "EM13CNT101",
        "objeto": "Ácido Maleico e Fumárico",
        "enunciado": "O ácido butenodioico apresenta dois isômeros geométricos: o ácido maleico (isômero cis) e o ácido fumárico (isômero trans). O ácido maleico desidrata-se facilmente por aquecimento moderado formando anidrido maleico cíclico, enquanto o ácido fumárico não forma anidrido sob as mesmas condições. Isso ocorre porque no ácido maleico:",
        "alternativas": {
            "A": "Os dois grupos carboxila encontram-se do mesmo lado do plano da dupla ligação, facilitando a interação e eliminação de água com fechamento de ciclo.",
            "B": "A cadeia carbônica possui ligações triplas lineares que atraem água.",
            "C": "Os grupos carboxila repelem-se fortemente e se decompõem em metano.",
            "D": "O átomo de oxigênio sofre fusão iônica com o catalisador metálico.",
            "E": "A geometria trans força as carboxilas a se unirem por pontes covalentes."
        },
        "gabarito": "A",
        "explicacao": "No ácido maleico (cis), as duas carboxilas estão no mesmo semiplano (lado proximal), permitindo que reajam entre si eliminando $\\text{H}_2\\text{O}$ e formando o anidrido cíclico estável de cinco membros. No ácido fumárico (trans), as carboxilas estão em lados opostos a $180^\\circ$, impossibilitando a ciclização intramolecular."
    },
    {
        "id": "q19",
        "dificuldade": "basico",
        "habilidade": "EM13CNT307",
        "objeto": "Quiralidade de Aminoácidos Naturais",
        "enunciado": "Com exceção da glicina, todos os vinte aminoácidos primários formadores de proteínas em seres vivos são quirais. A glicina (ácido 2-aminoetanoico, $\\text{H}_2\\text{N}-\\text{CH}_2-\\text{COOH}$) é o único alfa-aminoácido aquiral (opticamente inativo) porque:",
        "alternativas": {
            "A": "Seu carbono alfa está ligado a dois átomos idênticos de hidrogênio.",
            "B": "Não possui grupo carboxila em sua extremidade terminal.",
            "C": "Apresenta hibridização linear sp com ângulos de 180 graus.",
            "D": "Dissocia-se instantaneamente na água em gás nitrogênio livre.",
            "E": "É um polímero de condensação insolúvel na fase aquosa."
        },
        "gabarito": "A",
        "explicacao": "O carbono alfa da glicina está ligado a: $-\\text{COOH}$, $-\\text{NH}_2$, $-\\text{H}$ e outro $-\\text{H}$. A presença de dois ligantes idênticos (dois hidrogênios) anula a assimetria molecular, tornando a molécula aquiral."
    },
    {
        "id": "q20",
        "dificuldade": "basico",
        "habilidade": "EM13CNT104",
        "objeto": "Luz Polarizada",
        "enunciado": "A luz natural não polarizada (emitida pelo Sol ou por lâmpadas comuns) é uma onda eletromagnética cujos vetores campo elétrico vibram:",
        "alternativas": {
            "A": "Em infinitos planos perpendiculares à direção de propagação do feixe luminoso.",
            "B": "Em um único e exclusivo plano perfeitamente alinhado verticalmente.",
            "C": "Apenas em trajetórias circulares helicoidais no vácuo estrito.",
            "D": "Em velocidade superior à velocidade da luz polarizada no vidro.",
            "E": "Exclusivamente em frequências situadas na faixa de micro-ondas."
        },
        "gabarito": "A",
        "explicacao": "A luz ordinária é não polarizada porque seus campos elétricos oscilam em todas as direções e planos perpendiculares à direção de propagação. Ao atravessar um filtro polarizador (como um prisma de Nicol ou folha de Polaroid), apenas as ondas que vibram em um único plano são transmitidas, gerando a luz plano-polarizada."
    },

    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (q21 a q40)
    # =========================================================================
    {
        "id": "q21",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT101",
        "objeto": "Aplicação das Regras CIP no Sistema E-Z",
        "enunciado": "Considere o alceno representado pela estrutura $\\text{Cl}(\\text{CH}_3)\\text{C}=\\text{C}(\\text{H})\\text{CH}_2\\text{CH}_3$. Aplicando as Regras de Prioridade de Cahn-Ingold-Prelog (CIP), assinale a opção que indica a prioridade correta dos ligantes em cada carbono da dupla ligação e a configuração estereoquímica quando o grupo cloro e o grupo etila encontram-se do mesmo lado do plano da ligação dupla:",
        "alternativas": {
            "A": "No carbono 1, $\\text{Cl} (Z=17) > \\text{CH}_3 (Z=6)$; no carbono 2, $-\\text{CH}_2\\text{CH}_3 (Z=6) > -\\text{H} (Z=1)$. Como os dois grupos de maior prioridade ($\text{Cl}$ e etil) estão do mesmo lado, o composto é o isômero (Z).",
            "B": "No carbono 1, $\\text{CH}_3 > \\text{Cl}$; no carbono 2, $-\\text{H} > -\\text{CH}_2\\text{CH}_3$, configurando o isômero (E).",
            "C": "Ambos os carbonos possuem ligantes de igual prioridade, de modo que o sistema E-Z é inaplicável.",
            "D": "O grupo etila possui prioridade inferior ao hidrogênio por ser saturado.",
            "E": "O composto é opticamente ativo e não possui isomeria geométrica."
        },
        "gabarito": "A",
        "explicacao": "Pelas regras CIP: no carbono da esquerda, o cloro (número atômico 17) tem prioridade sobre o carbono da metila (número atômico 6). No carbono da direita, o carbono da etila (número atômico 6) tem prioridade sobre o hidrogênio (número atômico 1). Estando os dois ligantes de maior prioridade ($\text{Cl}$ e $-\text{CH}_2\text{CH}_3$) do mesmo lado, a configuração é $(Z)$ (zusammen)."
    },
    {
        "id": "q22",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT104",
        "objeto": "Carbonos Quirais e Enantiômeros",
        "enunciado": "Considere o composto 3-cloropentan-2-ol, de fórmula estrutural $\\text{CH}_3-\\text{CH}(\\text{OH})-\\text{CH}(\\text{Cl})-\\text{CH}_2\\text{CH}_3$. Avalie os centros estereogênicos dessa molécula e determine o número de carbonos quirais e a quantidade máxima de estereoisômeros opticamente ativos possíveis:",
        "alternativas": {
            "A": "Possui 2 carbonos quirais assimétricos não idênticos (C2 e C3), resultando em $2^2 = 4$ estereoisômeros opticamente ativos (dois pares de enantiômeros).",
            "B": "Possui 1 carbono quiral, gerando 2 isômeros ópticos apenas.",
            "C": "Possui 3 carbonos quirais, gerando 8 isômeros ópticos ativos.",
            "D": "Não possui nenhum centro quiral por ser um derivado halogenado.",
            "E": "Possui 2 carbonos quirais com plano de simetria, resultando em 3 isômeros ópticos."
        },
        "gabarito": "A",
        "explicacao": "O carbono 2 liga-se a: $-\\text{H}$, $-\\text{OH}$, $-\\text{CH}_3$ e $-\\text{CH}(\\text{Cl})\\text{CH}_2\\text{CH}_3$ (4 ligantes distintos). O carbono 3 liga-se a: $-\\text{H}$, $-\\text{Cl}$, $-\\text{CH}_2\\text{CH}_3$ e $-\\text{CH}(\\text{OH})\\text{CH}_3$ (4 ligantes distintos). Sendo $n=2$ centros assimétricos dissimilares, o número de estereoisômeros opticamente ativos é $2^n = 2^2 = 4$."
    },
    {
        "id": "q23",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT207",
        "objeto": "Polaridade e Ponto de Ebulição em Isômeros Cis-Trans",
        "enunciado": "Considere os isômeros geométricos do 1,2-dicloroeteno: o *cis*-1,2-dicloroeteno e o *trans*-1,2-dicloroeteno. Medições físico-químicas indicam que o isômero *cis* apresenta momento dipolar de 1,9 D e ponto de ebulição de $60^\\circ\\text{C}$, enquanto o isômero *trans* apresenta momento dipolar nulo (0 D) e ponto de ebulição de $48^\\circ\\text{C}$. A causa do menor ponto de ebulição do isômero *trans* reside no fato de que:",
        "alternativas": {
            "A": "Sendo estritamente apolar por cancelamento simétrico dos vetores de ligação, suas moléculas interagem apenas por forças de dispersão de London mais fracas, desprovidas da atração dipolo-dipolo permanente presente no isômero cis.",
            "B": "O isômero trans decompõe-se espontaneamente na fase líquida antes de entrar em ebulição.",
            "C": "A ligação dupla do isômero trans é mais instável e quebra-se em meio anidro.",
            "D": "O isômero cis forma pontes de hidrogênio intermoleculares com o átomo de cloro.",
            "E": "O isômero trans possui massa molar consideravelmente menor que a do isômero cis."
        },
        "gabarito": "A",
        "explicacao": "No isômero cis, os dipolos das ligações $\\text{C}-\\text{Cl}$ somam-se no mesmo semiplano, conferindo-lhe momento dipolar permanente e atração intermolecular dipolo-dipolo acentuada. No trans, os dipolos cancelam-se a $180^\\circ$, resultando em molécula apolar agregada apenas por forças de London, que exigem menor energia térmica para ebulição."
    },
    {
        "id": "q24",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT104",
        "objeto": "Composto Meso e Ácido Tartárico",
        "enunciado": "O ácido tartárico (ácido 2,3-di-hidroxibutanodioico, $\\text{HOOC}-\\text{CH}(\\text{OH})-\\text{CH}(\\text{OH})-\\text{COOH}$) foi objeto dos estudos pioneiros de Louis Pasteur em 1848. Apesar de possuir 2 carbonos assimétricos com ligantes rigorosamente idênticos em cada centro, o ácido tartárico possui no total:",
        "alternativas": {
            "A": "Exatamente 3 estereoisômeros: um par de enantiômeros opticamente ativos (ácido d-tartárico e ácido l-tartárico) e uma forma meso opticamente inativa por simetria interna.",
            "B": "Quatro estereoisômeros opticamente ativos independentes.",
            "C": "Apenas dois estereoisômeros inativos.",
            "D": "Seis estereoisômeros planares aromáticos.",
            "E": "Um único composto de fórmula rígida."
        },
        "gabarito": "A",
        "explicacao": "Como os dois centros quirais têm os mesmos quatro ligantes ($-\\text{H}$, $-\\text{OH}$, $-\\text{COOH}$ e o outro fragmento idêntico), quando as hidroxilas estão orientadas no mesmo sentido espacial surge um plano de simetria interno que divide a molécula em duas metades especulares equivalentes: o ácido mesotartárico (inativo). Os outros dois arranjos formam o par de enantiômeros ($+$) e ($-$), totalizando exatamente 3 estereoisômeros."
    },
    {
        "id": "q25",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT307",
        "objeto": "Resolução de Misturas Racêmicas",
        "enunciado": "A separação física dos dois enantiômeros puros presentes em uma mistura racêmica é denominada resolução racêmica. Como os enantiômeros possuem idênticos pontos de ebulição, solubilidade e densidade, a destilação fracionada comum é ineficaz para separá-los. Um método químico clássico eficiente para separar enantiômeros de um ácido carboxílico quiral consiste em:",
        "alternativas": {
            "A": "Fazê-los reagir com uma base quiral enantiomericamente pura para formar um par de sais diastereoisômeros, os quais possuem solubilidades diferentes e podem ser separados por cristalização fracionada.",
            "B": "Aquecer a mistura até $500^\\circ\\text{C}$ para queimar seletivamente o enantiômero levogiro.",
            "C": "Adicionar um ímã de neodímio potente para atrair as moléculas dextrogiras.",
            "D": "Filtrar a mistura em papel de filtro comum em ambiente saturado de gás oxigênio.",
            "E": "Submeter a mistura a ultrassom para transformar o levogiro em dextrogiro."
        },
        "gabarito": "A",
        "explicacao": "A reação de uma mistura racêmica de enantiômeros (R e S) com um reagente quiral puro (R') gera um par de diastereoisômeros: (R-R' e S-R'). Como diastereoisômeros possuem propriedades físicas e solubilidades distintas, eles podem ser facilmente separados por cristalização fracionada e, posteriormente, hidrolisados de volta aos enantiômeros puros isolados."
    },
    {
        "id": "q26",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT101",
        "objeto": "Isomeria Geométrica em Cicloalcanos",
        "enunciado": "Considere o 1,2-dimetilciclopentano. Essa molécula cíclica pode existir sob a forma de isômeros geométricos cis e trans. Analisando a estereoisomeria desse composto, constata-se corretamente que:",
        "alternativas": {
            "A": "O isômero trans possui centros quirais assimétricos e existe como um par de enantiômeros quirais não sobreponíveis, enquanto o isômero cis possui um plano de simetria interno e constitui uma forma meso aquiral.",
            "B": "Nenhum dos isômeros possui centros quirais.",
            "C": "Ambos os isômeros cis e trans são obrigatoriamente formas meso inativas.",
            "D": "O isômero cis é opticamente ativo e o trans é aquiral.",
            "E": "O anel de ciclopentano rompe-se espontaneamente na presença de luz polarizada."
        },
        "gabarito": "A",
        "explicacao": "No *cis*-1,2-dimetilciclopentano, as duas metilas apontam para a mesma face do anel e há um plano de simetria interno passando pelo carbono 4 e bissectando a ligação C1-C2, tornando-o um composto meso (aquiral). No *trans*-1,2-dimetilciclopentano, uma metila aponta para cima e outra para baixo, quebrando a simetria e gerando um par quiral de enantiômeros (1R,2R e 1S,2S)."
    },
    {
        "id": "q27",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT307",
        "objeto": "Reconhecimento Quiral em Receptores Olfativos",
        "enunciado": "O limoneno é um hidrocarboneto terpênico quiral de fórmula molecular $\\text{C}_{10}\\text{H}_{16}$. O enantiômero (R)-(+)-limoneno apresenta agradável aroma cítrico característico de laranja, enquanto o seu enantiômero (S)-(-)-limoneno apresenta forte odor de pinho/terebintina. Essa notável percepção sensorial olfativa discrepante de duas moléculas de mesma conectividade atômica é explicada pelo fato de que:",
        "alternativas": {
            "A": "Os receptores olfativos celulares são proteínas constituídas por aminoácidos quirais, atuando como sítios de reconhecimento estereosseletivo tridimensional ('modelo chave-fechadura quiral').",
            "B": "O enantiômero levogiro queima as mucosas olfativas por ionização espontânea.",
            "C": "O (R)-limoneno decompõe-se na fase gasosa liberando monóxido de carbono aromático.",
            "D": "As moléculas dextrogiras possuem menor massa atômica relativa.",
            "E": "O ar atmosférico reage exclusivamente com enantiômeros levogiros."
        },
        "gabarito": "A",
        "explicacao": "Os receptores biológicos olfativos são macromoléculas proteicas intrinsecamente quirais. O encaixe espacial tridimensional de um enantiômero em um sítio quiral assimétrico requer o acoplamento de pelo menos três pontos de interação. O enantiômero R acopla-se a um tipo de receptor ativando a percepção de laranja, enquanto o enantiômero S acopla-se diferentemente a outro receptor ativando o odor de pinho."
    },
    {
        "id": "q28",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT104",
        "objeto": "Configuração Absoluta R e S",
        "enunciado": "No sistema de designação estereoquímica absoluta $R/S$ de Cahn-Ingold-Prelog, para determinar se um centro quiral possui configuração $(R)$ ou $(S)$, o observador deve visualizar a molécula de modo que o ligante de menor prioridade (frequentemente o hidrogênio) fique direcionado para trás (afastando-se da visão). Se a sequência decrescente de prioridades dos outros três ligantes ($1 \\to 2 \\to 3$) descrever uma trajetória no sentido horário, a configuração absoluta é designada como:",
        "alternativas": {
            "A": "$(R)$, da palavra latina *rectus* (direita).",
            "B": "$(S)$, da palavra latina *sinister* (esquerda).",
            "C": "$(Z)$, da palavra alemã *zusammen* (juntos).",
            "D": "$(E)$, da palavra alemã *entgegen* (opostos).",
            "E": "$(D)$, indicando desvio dextrogiro obrigatório."
        },
        "gabarito": "A",
        "explicacao": "Com o ligante de menor prioridade projetado para trás: sentido horário dos grupos 1 $\\to$ 2 $\\to$ 3 define a configuração $(R)$ (*rectus*); sentido anti-horário define a configuração $(S)$ (*sinister*)."
    },
    {
        "id": "q29",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT207",
        "objeto": "Ponto de Fusão e Empacotamento de Isômeros Cis e Trans",
        "enunciado": "O ácido maleico (cis) funde-se a $131^\\circ\\text{C}$, enquanto o seu isômero geométrico ácido fumárico (trans) apresenta ponto de fusão extraordinariamente mais elevado, fundindo-se a $287^\\circ\\text{C}$. Essa expressiva diferença de mais de $150^\\circ\\text{C}$ no ponto de fusão do isômero trans deve-se fundamentalmente à:",
        "alternativas": {
            "A": "Maior simetria molecular da conformação trans, que possibilita um empacotamento cristalino sólido muito mais denso e ordenado no retículo tridimensional.",
            "B": "Inexistência de ligações de hidrogênio no ácido maleico sólido.",
            "C": "Menor massa molar do ácido maleico em relação ao ácido fumárico.",
            "D": "Formação de ligações metálicas no interior da rede cristalina do ácido fumárico.",
            "E": "Decomposição espontânea do ácido maleico em gás nitrogênio a frio."
        },
        "gabarito": "A",
        "explicacao": "O ácido fumárico (trans) possui geometria linear simétrica e centro de inversão que facilitam a aproximação mútua das moléculas e o estabelecimento de uma rede cristalina rígida com empacotamento eficiente. Uma maior energia reticular exige muito mais calor para desestruturar a rede na fusão, elevando o ponto de fusão para $287^\\circ\\text{C}$."
    },
    {
        "id": "q30",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT104",
        "objeto": "Carbono Quiral em Compostos Ramificados",
        "enunciado": "Analise a estrutura do hidrocarboneto 3-metil-hexano: $\\text{CH}_3-\\text{CH}_2-\\text{CH}(\\text{CH}_3)-\\text{CH}_2-\\text{CH}_2-\\text{CH}_3$. O átomo de carbono 3 é assimétrico porque está ligado a quatro grupos distintos que correspondem a:",
        "alternativas": {
            "A": "Hidrogênio, metila, etila e propila.",
            "B": "Hidrogênio, duas metilas e uma etila.",
            "C": "Duas etilas, um hidrogênio e uma metila.",
            "D": "Três grupos metila e um átomo de cloro.",
            "E": "Quatro cadeias alquílicas lineares idênticas."
        },
        "gabarito": "A",
        "explicacao": "O carbono 3 liga-se a: 1) $-\\text{H}$; 2) $-\\text{CH}_3$ (metil); 3) $-\\text{CH}_2\\text{CH}_3$ (etil); e 4) $-\\text{CH}_2\\text{CH}_2\\text{CH}_3$ (propil). Sendo os quatro ligantes diferentes entre si, o carbono 3 é um centro quiral assimétrico."
    },
    {
        "id": "q31",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT302",
        "objeto": "Diastereoisômeros e Propriedades Químicas",
        "enunciado": "Diastereoisômeros exibem propriedades químicas distintas não apenas frente a reagentes quirais, mas também frente a reagentes químicos comuns aquirais. Um exemplo clássico disso é que:",
        "alternativas": {
            "A": "Apresentam velocidades de reação diferentes, constantes de dissociação ácida ($Ka$) dissemelhantes e rendimentos distintos em processos de eliminação ou esterificação.",
            "B": "Um deles sempre explode espontaneamente na presença de ar puro.",
            "C": "Reagem exclusivamente com luz ultravioleta sem interagir com bases.",
            "D": "Não participam de nenhuma reação orgânica clássica de síntese.",
            "E": "Possuem o mesmo ponto de ebulição em qualquer solvente orgânico."
        },
        "gabarito": "A",
        "explicacao": "Como os diastereoisômeros têm energias livres de estado fundamental e energias livres de ativação ($\\Delta G^\\ddagger$) diferentes devido a impedimentos estéricos e geometrias distintas, suas velocidades de reação e constantes de equilíbrio ($Ka, Kb$) frente a qualquer reagente aquiral divergem significativamente."
    },
    {
        "id": "q32",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT101",
        "objeto": "Isomeria Geométrica em Polienos",
        "enunciado": "O hexa-2,4-dieno ($\\text{CH}_3-\\text{CH}=\\text{CH}-\\text{CH}=\\text{CH}-\\text{CH}_3$) possui duas ligações duplas conjugadas capazes de manifestar isomeria geométrica. Quantos estereoisômeros geométricos distintos existem para essa substância?",
        "alternativas": {
            "A": "Exatamente 3 isômeros: o (2E,4E), o (2Z,4Z) e o (2E,4Z), sendo a forma (2Z,4E) superponível a esta última por simetria.",
            "B": "Quatro isômeros totalmente assimétricos.",
            "C": "Apenas dois isômeros cis e trans.",
            "D": "Oito isômeros quirais planares.",
            "E": "Nenhum, pois polienos conjugados não admitem estereoisomeria."
        },
        "gabarito": "A",
        "explicacao": "Como a molécula é simétrica (termina com metilas em ambas as pontas), o isômero $(2E,4Z)$ é idêntico ao $(2Z,4E)$ por rotação da molécula em $180^\\circ$ no plano. Assim, restam apenas 3 isômeros geométricos: $(2E,4E)$, $(2Z,4Z)$ e $(2E,4Z)$."
    },
    {
        "id": "q33",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT104",
        "objeto": "Quiralidade sem Carbono Assimétrico (Alenos)",
        "enunciado": "Embora a grande maioria dos compostos quirais possua carbonos assimétricos tetraédricos, certas moléculas desprovidas de centro assimétrico tradicional podem ser quirais se apresentarem um eixo de quiralidade que impeça a simetria de reflexão. Um exemplo clássico desse fenômeno ocorre nos:",
        "alternativas": {
            "A": "Alenos adequadamente dissubstituídos nas extremidades (como o penta-2,3-dieno), onde os planos dos grupos terminais são ortogonais (perpendiculares a 90 graus entre si).",
            "B": "Alcanos lineares saturados como o propano e o butano.",
            "C": "Hidrocarbonetos aromáticos monocíclicos como o benzeno.",
            "D": "Alcinos lineares com ligações triplas contíguas.",
            "E": "Álcoois primários simétricos dissolvidos em éter anidro."
        },
        "gabarito": "A",
        "explicacao": "Nos alenos com duas duplas acumuladas ($\\text{C}=\\text{C}=\\text{C}$), o carbono central é $sp$ e os dois orbitais $p$ que formam as ligações $\\pi$ são perpendiculares entre si. Isso força os ligantes de uma ponta a ficarem em um plano perpendicular ($90^\\circ$) aos ligantes da outra ponta. Se cada extremidade possuir dois ligantes diferentes, a molécula é quiral por assimetria axial (quiralidade axial)."
    },
    {
        "id": "q34",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT207",
        "objeto": "Lei de Biot e Poder Rotatório Específico",
        "enunciado": "A rotação observada ($\alpha$) em um polarímetro é regida pela Lei de Biot: $\\alpha = [\\alpha]_D^T \\cdot c \\cdot l$, onde $[\\alpha]_D^T$ é o poder rotatório específico, $c$ é a concentração em $\\text{g/mL}$ e $l$ é o comprimento do tubo polarimétrico em decímetros (dm). Se uma solução de uma substância quiral pura de concentração $0,10\\text{ g/mL}$ em um tubo de $2\\text{ dm}$ produz um desvio angular medido de $+4,0^\\circ$, o poder rotatório específico $[\\alpha]_D^T$ do composto é igual a:",
        "alternativas": {
            "A": "$+20^\\circ \\cdot \\text{mL}/(\\text{g} \\cdot \\text{dm})$.",
            "B": "$+40^\\circ \\cdot \\text{mL}/(\\text{g} \\cdot \\text{dm})$.",
            "C": "$+2,0^\\circ \\cdot \\text{mL}/(\\text{g} \\cdot \\text{dm})$.",
            "D": "$-20^\\circ \\cdot \\text{mL}/(\\text{g} \\cdot \\text{dm})$.",
            "E": "$+8,0^\\circ \\cdot \\text{mL}/(\\text{g} \\cdot \\text{dm})$."
        },
        "gabarito": "A",
        "explicacao": "Isolando o poder rotatório específico na fórmula de Biot: $[\\alpha] = \\frac{\\alpha}{c \\cdot l} = \\frac{+4,0}{0,10 \\times 2} = \\frac{4,0}{0,20} = +20^\\circ$."
    },
    {
        "id": "q35",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT307",
        "objeto": "Esterificação e Bioquímica de Gorduras Cis e Trans",
        "enunciado": "O ácido oleico é um ácido graxo monoinsaturado natural com conformação cis abundante no azeite de oliva, enquanto o ácido elaídico é o seu isômero geométrico trans formado industrialmente. Em temperatura ambiente ($25^\\circ\\text{C}$), o ácido oleico é um líquido viscoso (funde a $13^\\circ\\text{C}$), enquanto o ácido elaídico é um sólido (funde a $45^\\circ\\text{C}$). Essa fluidez superior do ácido oleico cis decorre do fato de que:",
        "alternativas": {
            "A": "A dupla ligação cis introduz uma dobra rígida ('cotovelo') na cadeia hidrocarbônica que impede o empacotamento compacto e ordenado das moléculas, enfraquecendo as forças de dispersão de London intermoleculares.",
            "B": "O ácido oleico evapora espontaneamente formando vapor saturado à temperatura ambiente.",
            "C": "A ligação trans quebra-se na presença de oxigênio tornando a gordura líquida.",
            "D": "O ácido oleico não possui grupos carboxila funcionais em sua cadeia terminal.",
            "E": "O ácido elaídico forma cristais iônicos metálicos com sais de sódio no vácuo."
        },
        "gabarito": "A",
        "explicacao": "A geometria cis provoca uma dobra angular de aproximadamente $120^\\circ$ na cauda carbônica. Essa distorção espacial impede que as cadeias lipídicas se alinhem paralelamente de forma compacta, diminuindo as forças atrativas de London e mantendo o azeite de oliva em estado líquido a temperaturas bem mais baixas."
    },
    {
        "id": "q36",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT104",
        "objeto": "Atividade Óptica e Enantiômeros em Fármacos",
        "enunciado": "O anti-inflamatório ibuprofeno possui um centro estereogênico quiral. O enantiômero $(S)-(+)$-ibuprofeno é o responsável pela inibição da enzima ciclo-oxigenase (COX) e pelo alívio da dor e inflamação, enquanto o enantiômero $(R)-(-)$-ibuprofeno é terapeuticamente inativo. No entanto, o fármaco é comercializado com segurança na forma de mistura racêmica porque no organismo humano ocorre:",
        "alternativas": {
            "A": "Uma conversão metabólica enzimática unidirecional *in vivo* que transforma o enantiômero inativo (R) no enantiômero ativo (S).",
            "B": "A destruição do enantiômero R no estômago por combustão estomacal.",
            "C": "A precipitação do enantiômero inativo na saliva sem entrar no sangue.",
            "D": "A isomerização geométrica que converte o enantiômero em um alceno trans inofensivo.",
            "E": "A incorporação do enantiômero inativo na estrutura dos ossos como cálcio."
        },
        "gabarito": "A",
        "explicacao": "No fígado humano, uma enzima estereoespecífica (a acil-CoA sintetase/racemase) converte metabolicamente cerca de $60\\%$ do enantiômero inativo $(R)$-ibuprofeno no enantiômero ativo $(S)$-ibuprofeno através de uma inversão quiral unidirecional, permitindo a comercialização da mistura racêmica com eficácia terapêutica preservada."
    },
    {
        "id": "q37",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT101",
        "objeto": "Isomeria Geométrica em Iminas e Oximas",
        "enunciado": "A isomeria geométrica não é exclusiva de ligações duplas carbono-carbono, podendo ocorrer também em ligações duplas carbono-nitrogênio ($\text{C}=\text{N}$), como nas oximas e iminas. Nas oximas derivadas de aldeídos (aldoximas, $\text{R}-\text{CH}=\text{N}-\text{OH}$), a existência de dois isômeros geométricos é viabilizada pelo fato de que:",
        "alternativas": {
            "A": "O átomo de nitrogênio sp2 possui um par de elétrons livres isolado atuando como um ligante coplanar rígido distinto do grupo hidroxila ($- \\text{OH}$).",
            "B": "O hidrogênio da oxima se move livremente entre as ligações sigma.",
            "C": "O oxigênio adota uma geometria linear em ângulo de 180 graus.",
            "D": "A ligação simples carbono-hidrogênio impede a rotação do grupo aromático.",
            "E": "As oximas decompõem-se instantaneamente na presença de solventes apolares."
        },
        "gabarito": "A",
        "explicacao": "No nitrogênio da oxima com hibridização $sp^2$, existem dois 'ligantes' no mesmo plano: o grupo $-\\text{OH}$ e o par de elétrons não compartilhados. Como eles ocupam posições estericamente fixas e impedidas de rotação em torno da dupla $\\text{C}=\\text{N}$, surgem os isômeros geométricos sin (hidroxila e H no mesmo lado) e anti (hidroxila e H em lados opostos)."
    },
    {
        "id": "q38",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT104",
        "objeto": "Projeções de Fischer",
        "enunciado": "As Projeções de Fischer são representações gráficas bidimensionais padronizadas amplamente empregadas na bioquímica para representar monossacarídeos e aminoácidos. Pelas convenções de Emil Fischer, as ligações químicas representadas na linha horizontal e na linha vertical significam, respectivamente:",
        "alternativas": {
            "A": "Linhas horizontais projetam-se para a frente do plano do papel (em direção ao observador) e linhas verticais projetam-se para trás do plano do papel (afastando-se do observador).",
            "B": "Linhas horizontais projetam-se para trás e verticais projetam-se para a frente.",
            "C": "Ambas as linhas encontram-se exatamente coplanares no plano estrito do papel.",
            "D": "Linhas verticais indicam ligações iônicas e horizontais ligações metálicas.",
            "E": "Linhas horizontais representam pares de elétrons livres não compartilhados."
        },
        "gabarito": "A",
        "explicacao": "Na convenção de Fischer, o átomo de carbono assimétrico é colocado no cruzamento das linhas: as ligações dispostas na linha horizontal apontam para fora do plano na direção do observador (cunhas cheias), e as ligações na linha vertical apontam para trás do papel afastando-se do observador (cunhas tracejadas)."
    },
    {
        "id": "q39",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT307",
        "objeto": "Isomeria Espacial na Visão Humana",
        "enunciado": "O mecanismo bioquímico elementar da visão humana na retina ocular envolve a proteína rodopsina e o cromóforo retinal. A detecção do estímulo luminoso (fóton) dispara uma reação fotoquímica ultrarrápida de isomerização que consiste na conversão do:",
        "alternativas": {
            "A": "11-cis-retinal em todo-trans-retinal (all-trans-retinal), induzindo uma alteração conformacional na opsina que desencadeia o impulso nervoso visual.",
            "B": "Retinol aquiral em vitamina A saturada não reativa.",
            "C": "Betacaroteno em duas moléculas de ácido maleico insolúvel.",
            "D": "Ácido ascórbico em ácido lático por quebra térmica.",
            "E": "Isômero trans-retinal em glicerol fosfatado na membrana celular."
        },
        "gabarito": "A",
        "explicacao": "Na escuridão, o retinal está acoplado à opsina na conformação curvada *11-cis*. Ao absorver um fóton de luz, a ligação dupla C11=C12 sofre fotoisomerização quase instantânea (em femtosegundos) para a conformação linear *todo-trans*. A retificação da cadeia obriga a proteína opsina a mudar de conformação tridimensional, disparando a cascata elétrica de sinalização neuronal que o cérebro interpreta como visão."
    },
    {
        "id": "q40",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT104",
        "objeto": "Pseudossimetria e Isômeros Ópticos",
        "enunciado": "Para um composto de fórmula molecular geral que possui 3 centros quirais assimétricos dissimilares e nenhuma simetria interna, o número de misturas racêmicas distintas que podem ser formadas com os seus estereoisômeros opticamente ativos é:",
        "alternativas": {
            "A": "Exatamente 4 misturas racêmicas (já que $2^3 = 8$ isômeros ativos agrupam-se aos pares em $8/2 = 4$ pares enantioméricos).",
            "B": "Apenas 1 mistura racêmica universal.",
            "C": "Duas misturas racêmicas diastereoméricas.",
            "D": "Oito misturas racêmicas independentes.",
            "E": "Três misturas racêmicas polares."
        },
        "gabarito": "A",
        "explicacao": "Com $n=3$ carbonos assimétricos diferentes, o número total de isômeros opticamente ativos é $2^n = 2^3 = 8$. Como cada mistura racêmica é composta pelo par de um dextrogiro e seu respectivo levogiro enantiomérico, o número de misturas racêmicas possíveis é $2^{n-1} = 2^{3-1} = 2^2 = 4$."
    },

    # =========================================================================
    # NÍVEL DIFÍCIL (q41 a q60) - COM SCAFFOLDING OBRIGATÓRIO
    # =========================================================================
    {
        "id": "q41",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT101",
        "objeto": "Determinação Estereoquímica E-Z em Moléculas Polifuncionais",
        "enunciado": "Considere o composto orgânico 3-bromo-4-metil-hex-3-enoato de metila. Avalie os grupos ligados a cada um dos carbonos integrantes da ligação dupla e determine a configuração estereoquímica absoluta do isômero no qual o átomo de bromo e o grupo etila encontram-se do mesmo lado do plano da ligação dupla:",
        "alternativas": {
            "A": "Configuração $(E)$; no carbono 3 a prioridade decrescente é $-\\text{Br} > -\\text{CH}_2\\text{COOCH}_3$, e no carbono 4 a prioridade decrescente é $-\\text{CH}_2\\text{CH}_3 > -\\text{CH}_3$; estando bromo e etila no mesmo lado, os dois grupos de maior prioridade ($\text{Br}$ no C3 e etil no C4) situam-se do mesmo lado, sendo a designação correta $(Z)$.",
            "B": "Configuração $(E)$, pois o grupo éster tem a maior prioridade absoluta de toda a molécula.",
            "C": "Configuração $(Z)$, pois o bromo possui menor número atômico que o carbono da metila.",
            "D": "Configuração aquiral sem impedimento rotacional na dupla ligação.",
            "E": "Configuração $(E)$, pois a cadeia principal linear é sempre oposta aos substituintes."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Prioridades no Carbono 3: Os ligantes são o átomo de bromo e o grupo $-\\text{CH}_2\\text{COOCH}_3$. Comparando os primeiros átomos conectados: bromo ($Z = 35$) e carbono ($Z = 6$). Como $35 > 6$, o bromo possui prioridade máxima (prioridade 1) e o grupo carboxialquila possui prioridade 2.\n- **Etapa 2:** Prioridades no Carbono 4: Os ligantes são a metila ($-\\text{CH}_3$) e a etila ($-\\text{CH}_2\\text{CH}_3$). Ambos ligam-se pelo carbono ($Z = 6$); avançando para os átomos seguintes na cadeia: na metila temos três hidrogênios $(\\text{H,H,H})$, enquanto na etila temos um carbono e dois hidrogênios $(\\text{C,H,H})$. Como carbono supera hidrogênio, a etila tem prioridade máxima (prioridade 1) e a metila tem prioridade 2. Estando bromo e etila do mesmo lado, os dois grupos de maior prioridade encontram-se no mesmo semiplano, conferindo a configuração $(Z)$ (*zusammen*)."
    },
    {
        "id": "q42",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT104",
        "objeto": "Determinação de Configuração Absoluta R/S",
        "enunciado": "Analise a estrutura do (R)-gliceraldeído [2,3-di-hidroxipropanal, $\\text{O}=\\text{CH}-\\text{C}^*\\text{H}(\\text{OH})-\\text{CH}_2\\text{OH}$] representado em uma Projeção de Fischer na qual o grupo aldeído ($- \\text{CHO}$) ocupa o topo vertical, o grupo hidroximetil ($- \\text{CH}_2\\text{OH}$) ocupa a base vertical, e o hidrogênio e a hidroxila ocupam a linha horizontal. Para que essa projeção represente fidedignamente o enantiômero com configuração absoluta (R), a hidroxila ($- \\text{OH}$) deve obrigatoriamente estar posicionada:",
        "alternativas": {
            "A": "À direita na projeção horizontal; pelas regras CIP a ordem de prioridades é $-\\text{OH} (1) > -\\text{CHO} (2) > -\\text{CH}_2\\text{OH} (3) > -\\text{H} (4)$; com o $-\\text{H}$ na horizontal (apontando para a frente), a sequência $1 \\to 2 \\to 3$ anti-horária inverte-se para configuração (R).",
            "B": "À esquerda na projeção, pois o hidrogênio na horizontal não altera a direção aparente do giro.",
            "C": "No topo da projeção vertical em substituição direta ao grupo carbonílico.",
            "D": "Na base da projeção horizontal sem interferir na quiralidade absoluta.",
            "E": "Em qualquer posição indistintamente por ser uma molécula aquiral simétrica."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Ordem de prioridade CIP no carbono 2:\n1) $-\\text{OH}$ (oxigênio, $Z=8$);\n2) $-\\text{CHO}$ (carbono ligado a $(O,O,H)$ por conta da dupla ligação);\n3) $-\\text{CH}_2\\text{OH}$ (carbono ligado a $(O,H,H)$);\n4) $-\\text{H}$ (hidrogênio, $Z=1$).\n- **Etapa 2:** Aplicação das regras de projeção de Fischer: Quando o grupo de menor prioridade ($-\\text{H}$) está na linha horizontal (voltado para a frente), o resultado visual aparente inverte-se. Se a hidroxila estiver à direita, com $-\\text{CHO}$ no topo e $-\\text{CH}_2\\text{OH}$ na base, o sentido dos grupos 1 ($-\\text{OH}$, direita) $\\to$ 2 ($-\\text{CHO}$, topo) $\\to$ 3 ($-\\text{CH}_2\\text{OH}$, base) é anti-horário. Invertendo pela posição horizontal do hidrogênio, obtém-se a configuração absoluta $(R)$ (*D-gliceraldeído*)."
    },
    {
        "id": "q43",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT207",
        "objeto": "Isomeria Geométrica e Desidratação Intramolecular",
        "enunciado": "O ácido maleico (cis-butenodioico) e o ácido fumárico (trans-butenodioico) reagem de maneira profundamente contrastante frente ao aquecimento a $150^\\circ\\text{C}$ na ausência de solvente. O ácido maleico converte-se quantitativamente em anidrido maleico e vapor de água, enquanto o ácido fumárico sublime inalterado ou exige temperaturas superiores a $250^\\circ\\text{C}$ para converter-se no mesmíssimo anidrido maleico. Justifique mecanisticamente essa diferença estrutural e termodinâmica:",
        "alternativas": {
            "A": "No ácido maleico (isômero cis), a proximidade espacial das duas carboxilas no mesmo lado do plano facilita o ataque nucleofílico intramolecular com eliminação de água; no ácido fumárico (isômero trans), a ciclização é geometricamente impossível a $180^\\circ$, exigindo calor extremo para romper a ligação pi e permitir a rotação térmica preliminar para a conformação cis.",
            "B": "O ácido fumárico é uma espécie puramente iônica e não pode formar anidridos orgânicos.",
            "C": "O ácido maleico decompõe-se espontaneamente liberando gás monóxido de carbono e metano.",
            "D": "A ligação dupla do ácido fumárico é destruída pelo oxigênio atmosférico na sublimação.",
            "E": "O anidrido formado pelo ácido fumárico é linear e solúvel em gases nobres."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Análise do ácido maleico (cis): As duas funções carboxila encontram-se orientadas para a mesma face da molécula (configuração cis). O oxigênio da hidroxila de uma carboxila ataca a carbonila da outra carboxila adjacente, eliminando uma molécula de água e fechando com extrema facilidade um anel cíclico tenso de 5 membros: o anidrido maleico.\n- **Etapa 2:** Análise do ácido fumárico (trans): As carboxilas encontram-se rigidamente travadas em faces opostas a $180^\\circ$. A ciclização intramolecular direta é geometricamente impossível sem romper a sobreposição $\\pi$ da dupla ligação. A temperaturas extremas ($>250^\\circ\\text{C}$), a barreira de ativação térmica para clivagem temporária da ligação $\\pi$ é superada, permitindo a rotação para o isômero cis que imediatamente desidrata no anidrido maleico."
    },
    {
        "id": "q44",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT104",
        "objeto": "Estereoisomeria em Moléculas com Vários Centros Quirais",
        "enunciado": "A aldo-hexose D-glicose em sua forma acíclica de cadeia aberta possui a fórmula estrutural $\\text{HOCH}_2-\\text{CH}(\\text{OH})-\\text{CH}(\\text{OH})-\\text{CH}(\\text{OH})-\\text{CH}(\\text{OH})-\\text{CHO}$. Quantos átomos de carbono quirais assimétricos existem na cadeia aberta da D-glicose e quantos estereoisômeros aldo-hexoses acíclicos no total são previstos por van 't Hoff?",
        "alternativas": {
            "A": "Exatamente 4 carbonos quirais (C2, C3, C4 e C5), prevendo-se $2^4 = 16$ estereoisômeros acíclicos (8 pares de enantiômeros, compreendendo as 8 D-aldo-hexoses e as 8 L-aldo-hexoses).",
            "B": "Exatamente 5 carbonos quirais, gerando 32 estereoisômeros.",
            "C": "Apenas 2 carbonos quirais, gerando 4 estereoisômeros.",
            "D": "Exatamente 3 carbonos quirais, gerando 8 estereoisômeros.",
            "E": "Exatamente 6 carbonos quirais por possuir seis átomos de carbono."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Identificação dos carbonos assimétricos na cadeia aberta da glicose: O carbono C1 é a carbonila do aldeído ($sp^2$, aquiral). O carbono C6 é o $-\\text{CH}_2\\text{OH}$ saturado com dois hidrogênios iguais (aquiral). Os quatro carbonos intermediários C2, C3, C4 e C5 possuem, cada um, quatro ligantes distintos: $-\\text{H}$, $-\\text{OH}$ e duas porções carbônicas desiguais, totalizando $n = 4$ centros quirais.\n- **Etapa 2:** Aplicação da regra de van 't Hoff: Como os 4 centros são dissimilares e não há plano interno de simetria, o número de estereoisômeros é $2^n = 2^4 = 16$ aldo-hexoses (incluindo D-glicose, D-galactose, D-manose e seus respectivos enantiômeros da série L)."
    },
    {
        "id": "q45",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT307",
        "objeto": "Quiralidade e Efeito Eudísmico em Farmacologia",
        "enunciado": "Em farmacologia, o enantiômero de um fármaco que exibe maior afinidade de ligação e atividade biológica potente sobre o receptor celular alvo é denominado eutômero, enquanto o enantiômero de menor atividade (ou prejudicial) é denominado distômero. A razão entre as potências farmacológicas dos dois enantiômeros é definida como a Razão Eudísmica. Avalie a base biofísica molecular que fundamenta a Hipótese de Easson-Stedman para explicar a alta razão eudísmica de fármacos quirais:",
        "alternativas": {
            "A": "A interação estereoespecífica entre um substrato quiral e o sítio ativo de uma enzima ou receptor requer uma interação de acoplamento simultâneo em pelo menos três pontos distintos (interação de três pontos); o eutômero satisfaz simultaneamente esses três contatos complementares, enquanto o distômero só consegue alinhar no máximo dois pontos.",
            "B": "O distômero é repelido pelo campo magnético da membrana plasmática celular.",
            "C": "O eutômero quebra as ligações peptídicas do receptor por hidrólise ácida.",
            "D": "O distômero evapora espontaneamente na corrente circulatória pulmonar.",
            "E": "Ambos os enantiômeros ligam-se de forma idêntica, sendo a diferença decorrente apenas de placebo."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Modelo de Três Pontos de Easson-Stedman: Para que uma molécula assimétrica exerça sua máxima resposta biológica, seus grupos funcionais farmacofóricos devem interagir simultaneamente com sítios complementares específicos na fenda proteica quiral do receptor (ex: uma ligação de hidrogênio, uma atração iônica e uma cavidade hidrofóbica).\n- **Etapa 2:** Justificativa da disparidade de afinidade: O eutômero possui a geometria espacial que permite o contato congruente e concomitante de todos os 3 sítios. No distômero, ao posicionar corretamente dois desses grupos funcionais, o terceiro grupo aponta inevitavelmente para a direção errada no espaço tridimensional (colidindo estericamente ou não alcançando a ligação), resultando em afinidade de ligação infinitamente menor (alta razão eudísmica)."
    },
    {
        "id": "q46",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT101",
        "objeto": "Estereoisomeria em Derivados de Ciclo-hexano e Atropoisomeria",
        "enunciado": "O cis-1,3-dimetilciclo-hexano adota a conformação em cadeira com ambas as metilas ocupando posições equatoriais (1e, 3e). Ao avaliar se esse composto é quiral ou aquiral, determine se ele possui atividade óptica e justifique analisando sua simetria:",
        "alternativas": {
            "A": "É uma molécula aquiral e opticamente inativa (composto meso); apesar de possuir dois carbonos assimétricos (C1 e C3), ela apresenta um plano interno de simetria vertical ($\\sigma$) que bissecta o carbono C2 e o carbono C5, dividindo o anel em metades especulares equivalentes.",
            "B": "É uma molécula quiral que existe como um par estável de enantiômeros opticamente ativos.",
            "C": "É uma molécula antiaromática que decompõe o solvente aprótico por oxidação.",
            "D": "É opticamente ativa em temperaturas elevadas quando adota a conformação em barco.",
            "E": "É desprovida de planos de simetria e apresenta rotação específica $[\alpha] = +180^\\circ$."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Análise da conformação e plano de simetria: Na conformação em cadeira diequatorial mais estável do *cis*-1,3-dimetilciclo-hexano, ambas as metilas apontam para fora nas posições equatoriais 1 e 3. Um plano vertical de simetria passa pelo carbono 2 (que possui dois hidrogênios idênticos) e pelo carbono 5 oposto, cortando a molécula exatamente ao meio.\n- **Etapa 2:** Conclusão de quiralidade: O carbono 1 é a imagem especular do carbono 3. Como a molécula inteira é perfeitamente sobreponível à sua própria imagem especular gerada através desse plano de simetria, ela é aquiral (composto meso) e rigorosamente inativa em ensaios polarimétricos."
    },
    {
        "id": "q47",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT104",
        "objeto": "Atropoisomeria em Bifenilas Substituídas",
        "enunciado": "O ácido 6,6'-dinitro-2,2'-difenodicarboxílico (um derivado bifenila orto-tetrassubstituído) não possui nenhum átomo de carbono assimétrico tetraédrico $sp^3$. No entanto, essa substância pode ser resolvida em dois enantiômeros opticamente ativos estáveis à temperatura ambiente. Esse fenômeno é conhecido como atropoisomeria e decorre do fato de que:",
        "alternativas": {
            "A": "Os quatro grupos volumosos nas posições orto colidem estericamente entre si, impedindo a livre rotação em torno da ligação simples carbono-carbono que une os anéis benzênicos e travando os dois anéis em planos mutuamente perpendiculares assimétricos.",
            "B": "Os anéis aromáticos unem-se por ligações iônicas espontâneas na presença de ácido nítrico.",
            "C": "Ocorre a quebra de um dos anéis com formação de um anel heterocíclico de três membros.",
            "D": "O composto é uma substância iônica insolúvel que desvia a luz por refração de cristais.",
            "E": "A temperatura ambiente força as ligações C-C a girarem na velocidade da luz."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Impedimento estérico à rotação da ligação Ar-Ar: Em bifenilas sem substituintes volumosos nas posições *orto*, os anéis giram livremente em torno da ligação simples $\\text{C}-\\text{C}$ que os conecta. Contudo, quando há substituintes grandes (como $-\\text{NO}_2$ e $-\\text{COOH}$) nas posições 2, 2', 6 e 6', a colisão estérica entre eles impõe uma barreira de energia de ativação rotacional muito alta ($>100\\text{ kJ/mol}$).\n- **Etapa 2:** Eixo de quiralidade (atropoisomeria): Os dois anéis são forçados a permanecer em planos ortogonais (quase perpendiculares). Como cada anel individualmente é assimétrico em relação aos seus ligantes, a molécula inteira perde qualquer plano ou centro de simetria, existindo como enantiômeros conformacionais isoláveis (atropoisômeros)."
    },
    {
        "id": "q48",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT207",
        "objeto": "Quiralidade e Estereoquímica de Reações de Adição",
        "enunciado": "A reação de halogenação do *cis*-but-2-eno com bromo molecular ($\\text{Br}_2$) em solvente inerte ($\\text{CH}_2\\text{Cl}_2$) no escuro transcorre por meio de um intermediário cíclico íon bromônio com ataque nucleofílico dorsal obrigatório (*anti-adição*). Avalie a estereoquímica do produto orgânico 2,3-dibromobutano obtido nessa reação:",
        "alternativas": {
            "A": "Forma exclusivamente uma mistura racêmica de enantiômeros $[(2R,3R)$-2,3-dibromobutano e $(2S,3S)$-2,3-dibromobutano], opticamente inativa por compensação externa.",
            "B": "Forma exclusivamente o estereoisômero meso-2,3-dibromobutano opticamente inativo por simetria interna.",
            "C": "Forma apenas o isômero puro dextrogiro $(2R,3R)$ com rendimento de 100%.",
            "D": "Produz but-2-ino por eliminação de brometo de hidrogênio.",
            "E": "Gera uma mistura equimolar de cis e transbutano sem incorporação de bromo."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Mecanismo da anti-adição ao alceno cis: A formação do íon bromônio cíclico de três membros pode ocorrer tanto pela face superior quanto pela face inferior do *cis*-but-2-eno com igual probabilidade ($50\\%$ cada).\n- **Etapa 2:** Abertura do anel bromônio por ataque dorsal: O ânion brometo ($\text{Br}^-$) ataca obrigatoriamente pela face oposta ao anel com inversão de configuração no carbono atacado. A anti-adição a um alceno *cis* com ligantes idênticos gera estritamente o par de enantiômeros $(2R,3R)$ e $(2S,3S)$ em proporção equimolar, resultando em uma mistura racêmica $(\\pm)$ (enquanto a anti-adição ao alceno *trans* geraria o composto meso)."
    },
    {
        "id": "q49",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT104",
        "objeto": "Excesso Enantiomérico (% ee)",
        "enunciado": "Uma amostra sintética de um fármaco quiral que possui rotação óptica específica pura $[\\alpha]_{\\text{puro}} = +120^\\circ$ foi analisada em laboratório e apresentou uma rotação observada equivalente a um poder rotatório específico de $+96^\\circ$. Calcule o excesso enantiomérico ($\\% ee$) dessa amostra e a porcentagem exata de cada um dos enantiômeros presente na mistura:",
        "alternativas": {
            "A": "Excesso enantiomérico de $80\\%$; a mistura é composta por $90\\%$ do enantiômero dextrogiro $(+)$ e $10\\%$ do enantiômero levogiro $(-)$.",
            "B": "Excesso enantiomérico de $96\\%$; composta por $98\\%$ do $(+)$ e $2\\%$ do $(-)$.",
            "C": "Excesso enantiomérico de $50\\%$; composta por $75\\%$ do $(+)$ e $25\\%$ do $(-)$.",
            "D": "Excesso enantiomérico de $24\\%$; composta por $62\\%$ do $(+)$ e $38\\%$ do $(-)$.",
            "E": "Excesso enantiomérico de $80\\%$; composta por $80\\%$ do $(+)$ e $20\\%$ do $(-)$."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Cálculo do excesso enantiomérico ($\\% ee$):\n$$\\% ee = \\frac{[\\alpha]_{\\text{mistura}}}{[\\alpha]_{\\text{puro}}} \\times 100 = \\frac{+96}{+120} \\times 100 = 0,80 \\times 100 = 80\\%$$\n- **Etapa 2:** Cálculo das porcentagens de cada enantiômero: O excesso de $80\\%$ é do enantiômero majoritário $(+)$. Os $20\\%$ restantes constituem uma mistura racêmica equimolar ($10\\%$ de $+$ e $10\\%$ de $-$). Portanto:\nTeor do enantiômero $(+) = 80\\% + 10\\% = 90\\%$.\nTeor do enantiômero $(-)$ minoritário $= 10\\%$."
    },
    {
        "id": "q50",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT302",
        "objeto": "Diastereoisômeros Eritro e Treo",
        "enunciado": "Na estereoquímica clássica, os termos eritro e treo são usados para caracterizar diastereoisômeros que contêm dois carbonos assimétricos adjacentes com pelo menos dois pares de ligantes idênticos em projeção de Fischer. O diastereoisômero é classificado como eritro quando, em projeção de Fischer padronizada:",
        "alternativas": {
            "A": "Os dois ligantes idênticos (ou similares) em cada carbono assimétrico encontram-se do mesmo lado da linha vertical.",
            "B": "Os dois ligantes idênticos encontram-se em lados opostos da linha vertical.",
            "C": "A molécula possui apenas um único átomo de carbono quiral no centro.",
            "D": "O composto é obrigatoriamente um sal iônico insolúvel em água.",
            "E": "As duas hidroxilas estão ligadas por pontes covalentes a um anel de benzeno."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Nomenclatura eritro: Na projeção de Fischer, quando os grupos idênticos ou mais semelhantes nos dois centros quirais estão posicionados do mesmo lado da cadeia vertical, o isômero é denominado *eritro* (termo derivado do carboidrato eritrose).\n- **Etapa 2:** Nomenclatura treo: Quando os grupos idênticos ou similares encontram-se em lados opostos da cadeia vertical na projeção de Fischer, o diastereoisômero é denominado *treo* (termo derivado da treose)."
    },
    {
        "id": "q51",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT101",
        "objeto": "Estereoisomeria em Moléculas com Duplas e Centros Quirais",
        "enunciado": "Considere a molécula 4-cloro-hex-2-eno: $\\text{CH}_3-\\text{CH}=\\text{CH}-\\text{CH}(\\text{Cl})-\\text{CH}_2-\\text{CH}_3$. Avalie os elementos estereogênicos presentes na estrutura e determine o número total de estereoisômeros (geométricos e ópticos) existentes:",
        "alternativas": {
            "A": "Exatamente 4 estereoisômeros: $(2E,4R)$, $(2E,4S)$, $(2Z,4R)$ e $(2Z,4S)$, correspondendo a dois pares de enantiômeros diastereoisoméricos entre si.",
            "B": "Apenas 2 estereoisômeros cis e trans.",
            "C": "Oito estereoisômeros opticamente ativos.",
            "D": "Três estereoisômeros contendo uma forma meso.",
            "E": "Seis estereoisômeros quirais lineares."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Identificação dos centros estereogênicos: A molécula possui uma dupla ligação capaz de manifestar isomeria geométrica ($E/Z$) entre os carbonos C2 e C3, e possui um centro quiral assimétrico no carbono C4 ($-\\text{H}$, $-\\text{Cl}$, etil e o fragmento propenil).\n- **Etapa 2:** Cálculo do número de estereoisômeros totais: O número total de estereoisômeros é dado pela combinação das configurações possíveis: $2^1 \\text{ (da dupla E/Z)} \\times 2^1 \\text{ (do carbono quiral R/S)} = 4$ estereoisômeros no total: $(2E,4R)$, $(2E,4S)$, $(2Z,4R)$ e $(2Z,4S)$."
    },
    {
        "id": "q52",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT307",
        "objeto": "Quiralidade em Centros Não Carbônicos (Sulfóxidos)",
        "enunciado": "O omeprazol, fármaco inibidor da bomba de prótons utilizado no tratamento de úlceras e refluxo gastroesofágico, é comercializado como mistura racêmica, enquanto o seu enantiômero puro esomeprazol é patenteado como princípio ativo isolado de ação terapêutica prolongada. O centro quiral responsável pela quiralidade no esomeprazol é um:",
        "alternativas": {
            "A": "Átomo de enxofre quiral em geometria piramidal trigonal (sulfóxido), onde a alta barreira de inversão piramidal do par de elétrons livres impede a racemização espontânea à temperatura ambiente.",
            "B": "Átomo de nitrogênio em amina terciária que inverte rapidamente sua configuração.",
            "C": "Átomo de oxigênio de um grupo éter cíclico planar.",
            "D": "Carbono saturado ligado a quatro átomos de flúor.",
            "E": "Cátion de ferro metálico coordenado no centro da molécula."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Centro estereogênico no átomo de enxofre: No grupo sulfóxido ($\\text{R}-\\text{S}(=\\text{O})-\\text{R}'$), o átomo de enxofre está ligado a dois radicais orgânicos diferentes, a um oxigênio e possui um par de elétrons não ligante isolado (4 domínios tetraédricos, geometria piramidal trigonal).\n- **Etapa 2:** Barreira de inversão piramidal: Enquanto aminas sofrem inversão de guarda-chuva rápida à temperatura ambiente racemizando instantaneamente, o átomo de enxofre possui barreira energética de inversão piramidal muito elevada ($>150\\text{ kJ/mol}$), permitindo o isolamento estável dos enantiômeros (como no esomeprazol, o enantiômero $S$ do omeprazol)."
    },
    {
        "id": "q53",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT104",
        "objeto": "Relações de Simetria e Quiralidade",
        "enunciado": "Para que uma molécula seja rigorosamente classificada como aquiral (não quiral), ela deve obrigatoriamente possuir um elemento de simetria imprópria ($S_n$). Na grande maioria das moléculas orgânicas comuns de interesse biológico, a ausência de quiralidade é facilmente identificada pela detecção de:",
        "alternativas": {
            "A": "Um plano de simetria especular interno ($\\sigma$ ou $S_1$) ou um centro de inversão pontual ($i$ ou $S_2$).",
            "B": "Um eixo de rotação própria simples de ordem 2 ($C_2$).",
            "C": "Um número par de átomos de carbono na cadeia principal.",
            "D": "Apenas ligações duplas entre átomos de oxigênio e nitrogênio.",
            "E": "Presença obrigatória de átomos de hidrogênio em todos os vértices."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Elementos de simetria de reflexão: Uma molécula é aquiral se, e somente se, puder ser sobreposta à sua própria imagem especular. A condição geométrica necessária e suficiente para isso é a presença de um eixo de rotação-reflexão imprópria ($S_n$).\n- **Etapa 2:** Elementos usuais $\\sigma$ e $i$: Na prática da química orgânica, o elemento $S_1$ corresponde ao plano de simetria ($\\sigma$) e o elemento $S_2$ corresponde ao centro de inversão ($i$). Se a molécula contiver um plano $\\sigma$ ou centro $i$, ela é invariavelmente aquiral."
    },
    {
        "id": "q54",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT207",
        "objeto": "Quiralidade e Mutarrotação de Carboidratos",
        "enunciado": "Quando cristais puros de $\\alpha$-D-glicopiranose ($[\\alpha]_D = +112^\\circ$) são dissolvidos em água pura, a rotação específica da solução decresce gradativamente até estabilizar-se em $+52,7^\\circ$. Do mesmo modo, cristais de $\\beta$-D-glicopiranose ($[\\alpha]_D = +18,7^\\circ$) dissolvidos em água sofrem elevação do poder rotatório até o mesmíssimo valor de $+52,7^\\circ$. Calcule a porcentagem de cada um dos dois anômeros presentes no equilíbrio de mutarrotação à temperatura ambiente:",
        "alternativas": {
            "A": "Aproximadamente $64\\%$ de $\\beta$-D-glicopiranose e $36\\%$ de $\\alpha$-D-glicopiranose (com traços desprezíveis da forma aberta acíclica).",
            "B": "Exatamente $50\\%$ de cada anômero em mistura racêmica inativa.",
            "C": "$90\\%$ de $\\alpha$-D-glicopiranose e $10\\%$ de $\\beta$-D-glicopiranose.",
            "D": "$80\\%$ de $\\beta$-D-glicopiranose e $20\\%$ de $\\alpha$-D-glicopiranose.",
            "E": "A solução converte-se totalmente em frutose aquiral."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Montagem da equação média ponderada no equilíbrio:\nSeja $x$ a fração do anômero $\\alpha$ e $(1-x)$ a fração do anômero $\\beta$:\n$$x(+112^\\circ) + (1-x)(+18,7^\\circ) = +52,7^\\circ$$\n$$112x + 18,7 - 18,7x = 52,7$$\n$$93,3x = 34,0 \\implies x = \\frac{34,0}{93,3} \\approx 0,364 \\text{ (ou } 36,4\\%\\text{)}$$\n- **Etapa 2:** Fração do anômero $\\beta$: $1 - 0,364 = 0,636$ (ou aproximadamente $64\\%$). A maior abundância da $\\beta$-D-glicose decorre do fato de todas as suas hidroxilas volumosas e o grupo hidroximetil estarem simultaneamente posicionados no plano equatorial do anel cadeira, minimizando as tensões 1,3-diaxiais."
    },
    {
        "id": "q55",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT101",
        "objeto": "Regras CIP com Isótopos e Ligações Múltiplas",
        "enunciado": "Aplique rigorosamente as Regras de Prioridade de Cahn-Ingold-Prelog (CIP) para determinar o ordenamento decrescente de prioridade dos seguintes quatro ligantes conectados a um centro estereogênico:\nI) $-\\text{CH}=\\text{CH}_2$ (vinil)\nII) $-\\text{C}\\equiv\\text{CH}$ (etinil)\nIII) $-\\text{CH}(\\text{CH}_3)_2$ (isopropil)\nIV) $-\\text{CH}_2\\text{CH}_2\\text{CH}_3$ (propil normal)\nA sequência correta de prioridades da maior para a menor é:",
        "alternativas": {
            "A": "II > I > III > IV (etinil > vinil > isopropil > propil normal).",
            "B": "I > II > III > IV.",
            "C": "III > IV > II > I.",
            "D": "IV > III > I > II.",
            "E": "II > III > I > IV."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Regra das ligações múltiplas duplicadas e triplicadas nas regras CIP: A ligação tripla $-\\text{C}\\equiv\\text{CH}$ equivale a um carbono ligado a três átomos de carbono $(\\text{C,C,C})$. A ligação dupla $-\\text{CH}=\\text{CH}_2$ equivale a um carbono ligado a dois carbonos e um hidrogênio $(\\text{C,C,H})$.\n- **Etapa 2:** Comparação com os grupos alquila saturados: O grupo isopropil $-\\text{CH}(\\text{CH}_3)_2$ é um carbono ligado a dois carbonos e um hidrogênio $(\\text{C,C,H})$; porém, ao avançar para os átomos seguintes da cadeia, o grupo vinil tem carbonos insaturados com ligações duplicadas que vencem os hidrogênios das metilas do isopropil. O grupo propil normal $-\\text{CH}_2\\text{CH}_2\\text{CH}_3$ é um carbono ligado a apenas um carbono e dois hidrogênios $(\\text{C,H,H})$, tendo a menor prioridade. Portanto: II $(\\text{C,C,C}) >$ I $(\\text{C,C,H}) >$ III $(\\text{C,C,H}) >$ IV $(\\text{C,H,H})$."
    },
    {
        "id": "q56",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT307",
        "objeto": "Quiralidade na Indústria de Fragrâncias e Alimentos",
        "enunciado": "A carvona ($\text{C}_{10}\text{H}_{14}\text{O}$) é uma cetona terpênica monocíclica insaturada que possui um centro quiral. O enantiômero $(R)-(-)$-carvona é o principal responsável pelo aroma doce característico do óleo de hortelã-verde (*spearmint*), enquanto o enantiômero $(S)-(+)$-carvona é o responsável pelo aroma marcante de cominho e alcaravia. Do ponto de vista de suas propriedades físicas escalares em laboratório, a distinção inequívoca entre esses dois compostos puros só pode ser efetuada mediante:",
        "alternativas": {
            "A": "A medição do sinal do ângulo de desvio da luz plano-polarizada em um polarímetro ou por cromatografia com fase estacionária quiral.",
            "B": "A determinação do ponto de ebulição sob pressão reduzida de 10 mmHg.",
            "C": "A medição do índice de refração do líquido puro com refratômetro de Abbe.",
            "D": "A medida de condutividade elétrica em água destilada desaerada.",
            "E": "A titulação ácido-base comum com solução padrão de hidróxido de sódio."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Identidade de propriedades escalares aquirais: Sendo enantiômeros perfeitos, a $(R)$-carvona e a $(S)$-carvona apresentam rigorosamente o mesmo ponto de ebulição ($231^\\circ\\text{C}$), mesma densidade ($0,96\\text{ g/cm}^3$), mesmo índice de refração e idêntico espectro de massas comum.\n- **Etapa 2:** Interação quiral discriminatória: A única forma de distingui-los fisicamente sem o uso do olfato biológico é submetê-los a uma sonda quiral física (como os fótons com quiralidade helicoidal circular da luz polarizada em polarímetro, medindo $+61^\\circ$ versus $-61^\\circ$) ou através da interação de afinidade diferencial em colunas cromatográficas constituídas por fases estacionárias quirais (como ciclodextrinas modificadas)."
    },
    {
        "id": "q57",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT104",
        "objeto": "Estereoisomeria em Moléculas Meso com Três Centros Quirais",
        "enunciado": "Considere o pentano-2,3,4-triol: $\\text{CH}_3-\\text{CH}(\\text{OH})-\\text{CH}(\\text{OH})-\\text{CH}(\\text{OH})-\\text{CH}_3$. O carbono central C3 está ligado a uma hidroxila, a um hidrogênio e a dois radicais $-\\text{CH}(\\text{OH})\\text{CH}_3$ que são idênticos em constituição química, mas que podem apresentar configurações absolutas iguais ou opostas. O carbono C3 é formalmente denominado centro pseudossimétrico porque:",
        "alternativas": {
            "A": "Ele só se torna estereogênico e quiralmente determinante quando os carbonos C2 e C4 adotam configurações absolutas opostas (um R e outro S), gerando diastereoisômeros meso geometricamente distintos.",
            "B": "Ele sofre hidrólise espontânea em solventes orgânicos polares.",
            "C": "Ele perde seus elétrons de valência convertendo-se em um cátion estável.",
            "D": "Ele não possui orbitais híbridos sp3 à temperatura ambiente.",
            "E": "Ele força a cadeia carbônica a se curvar em um anel aromático de 5 membros."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Definição de centro pseudossimétrico: Se C2 e C4 tiverem a mesma configuração (ambos R ou ambos S), a molécula é assimétrica e os dois ramos são estericamente equivalentes, tornando C3 não estereogênico.\n- **Etapa 2:** Configurações opostas nos extremos: Quando C2 for (R) e C4 for (S), os dois ramos tornam-se enantiomórficos (não equivalentes por quiralidade oposta). Nesse caso, a inversão da hidroxila no carbono central C3 gera dois diastereoisômeros meso distintos (um com hidroxila voltada para um lado e outro para o lado oposto em relação ao plano de simetria interno), recebendo os descritores pseudossimétricos em minúsculas ($r$ ou $s$)."
    },
    {
        "id": "q58",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT207",
        "objeto": "Dicroísmo Circular e Dispersão Óptica Rotatória",
        "enunciado": "A quiralidade macromolecular de biopolímeros (como o enovelamento de proteínas em hélices alfa ou a conformação de fitas duplas de DNA) é monitorada espectroscopicamente por Dicroísmo Circular (CD). O princípio físico fundamental no qual se fundamenta o Dicroísmo Circular consiste na medição da:",
        "alternativas": {
            "A": "Diferença na absorção da luz polarizada circularmente para a esquerda frente à luz polarizada circularmente para a direita ($\\Delta \\epsilon = \\epsilon_L - \\epsilon_D$) ao atravessar o meio quiral.",
            "B": "Taxa de emissão de partículas alfa excitadas por lasers infravermelhos.",
            "C": "Variação da condutividade térmica do vidro polarizador com o tempo.",
            "D": "Velocidade de desintegração de ligações de hidrogênio sob aquecimento estático.",
            "E": "Intensidade da luz refletida em espelhos parabólicos perfeitos de alumínio."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Luz polarizada circularmente: A luz polarizada circularmente é composta por dois feixes ortogonais cuja resultante descreve uma hélice tridimensional no espaço: a hélice circular esquerda (L) e a hélice circular direita (D). Como uma hélice é uma estrutura inerentemente quiral, os feixes L e D são enantiômeros ópticos físicos um do outro.\n- **Etapa 2:** Absorção assimétrica em cromóforos quirais: Moléculas quirais interagem de forma diferente com essas duas hélices de luz. O Dicroísmo Circular mede a diferença entre os coeficientes de absortividade molar: $\\Delta A = A_L - A_D$ (ou $\\Delta \\epsilon = \\epsilon_L - \\epsilon_D$). Esse sinal espectral permite determinar instantaneamente se uma proteína está desdobrada ou organizada em alfa-hélices e folhas-beta pregueadas."
    },
    {
        "id": "q59",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT101",
        "objeto": "Síntese Estereosseletiva e Auxiliares Quirais",
        "enunciado": "Na síntese assimétrica contemporânea de fármacos enantiomericamente puros (como no desenvolvimento de antivirais e antibióticos), os químicos utilizam auxiliares quirais (como as oxazolidinonas de Evans) ou catalisadores quirais organometálicos (como nos catalisadores de Noyori). O papel fundamental de um catalisador quiral em uma síntese estereosseletiva é:",
        "alternativas": {
            "A": "Interagir com um substrato aquiral formando estados de transição diastereoisoméricos de energias livres diferentes ($\\Delta G^\\ddagger_1 \\ne \\Delta G^\\ddagger_2$), canalizando a reação preferencialmente pela via de menor energia de ativação para gerar majoritariamente um único enantiômero desejado.",
            "B": "Neutralizar termicamente o solvente impedindo qualquer choque mecânico intermolecular.",
            "C": "Converter todos os átomos de oxigênio em átomos de nitrogênio por transmutação química.",
            "D": "Acelerar a velocidade de decomposição da molécula em gás carbônico puro.",
            "E": "Tornar o produto final completamente imune à ação da luz natural polarizada."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Estados de transição diastereoisoméricos: Se uma reação entre moléculas aquirais gerar um produto quiral, os dois estados de transição que conduzem aos enantiômeros R e S são imagens especulares de mesmíssima energia ($\\Delta G^\\ddagger_R = \\Delta G^\\ddagger_S$), gerando sempre uma mistura racêmica 50:50.\n- **Etapa 2:** Efeito do catalisador quiral: Ao introduzir um catalisador quiral puro, a interação com o substrato gera dois complexos de estados de transição que são diastereoisoméricos entre si. Como diastereoisômeros têm energias livres diferentes, o estado de transição de menor energia é percorrido com velocidade muito superior (cinética favorável), gerando seletivamente um dos enantiômeros com altíssimo excesso enantiomérico (síntese enantiosseletiva)."
    },
    {
        "id": "q60",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT307",
        "objeto": "Quiralidade da Vida e Homociralidade Biológica",
        "enunciado": "Um dos maiores mistérios fundamentais da química prebiótica e da origem da vida na Terra reside no fenômeno da homociralidade biológica: todas as proteínas em todos os seres vivos conhecidos são compostas exclusivamente por L-aminoácidos, e todos os ácidos nucleicos (DNA e RNA) são compostos exclusivamente por D-açúcares (D-ribose e D-desoxirribose). A preservação rigorosa dessa pureza enantiomérica estrita é essencial para a manutenção da vida porque:",
        "alternativas": {
            "A": "A introdução de um D-aminoácido em uma cadeia polipeptídica ou de um L-açúcar no DNA desestabiliza e rompe o arranjo helicoidal tridimensional regular das proteínas (alfa-hélices e folhas-beta) e a dupla hélice do DNA, destruindo sua função catalítica enzimática e de replicação genética.",
            "B": "D-aminoácidos entram em combustão espontânea em contato com a água celular aquosa.",
            "C": "A quiralidade inversa transforma a matéria biológica em antimatéria nuclear pura.",
            "D": "Os L-açúcares não contêm elétrons em seus orbitais de ligação com os fosfatos.",
            "E": "A mistura de enantiômeros na célula bloqueia a absorção de luz solar pela pele."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Homociralidade e empacotamento estrutural: As estruturas secundárias e terciárias de biomoléculas (como a alfa-hélice e o enrolamento do DNA) dependem de uma repetição estereoespecífica periódica de ligações de hidrogênio orientadas no espaço tridimensional.\n- **Etapa 2:** Colapso conformacional por impureza quiral: A inserção aleatória de um aminoácido com quiralidade invertida (D-aminoácido) faz com que a sua cadeia lateral aponte para o interior da hélice em vez de apontar para fora, colidindo estericamente com o esqueleto peptídico e desestruturando completamente a proteína. A homociralidade estrita de $100\\%$ é indispensável para que as enzimas catalisem reações com precisão geométrica atômica."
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
        
    print(f"\nCapítulo 09 (3ª Série) homologado com sucesso em: {DEST_PATH}\n")

if __name__ == "__main__":
    validar_e_gerar()

# -*- coding: utf-8 -*-
"""
Script de geração e validação automática da Lista de Exercícios - Capítulo 12 (Química 3ª Série)
Tema: Reações de Eliminação (Intramolecular, Intermolecular e Regra de Saytzeff)
"""

import sys
import subprocess
from difflib import SequenceMatcher
from collections import Counter

FRONTMATTER = """---
série: "3ª Série"
disciplina: "Química"
objeto_de_conhecimento: "Reações de Eliminação Intramolecular e Intermolecular e Regra de Saytzeff"
ebook_fonte: "qui3-c12-obj1-eliminacao-intramolecular-intermolecular-saytzeff.md"
habilidades:
  - "EM13CNT101"
  - "EM13CNT302"
  - "EM13CNT307"
total_exercicios: 60
distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"
status_revisao: "pendente"
---
"""

DESTINO_FINAL = "content/medio/3-serie/quimica/cap-12-reacoes-de-eliminacao/ebooks/reacoes-de-eliminacao-exercicios.md"

QUESTOES_BASICAS = [
    {
        "id": "q01",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Conceito de Reação de Eliminação",
        "enunciado": "As transformações químicas conhecidas como reações de eliminação constituem formalmente o processo inverso das reações de adição. Em uma eliminação beta típica (eliminação 1,2), o processo caracteriza-se fundamentalmente pela:",
        "alternativas": [
            "A) substituição de uma ligação dupla por dois novos grupos funcionais saturados.",
            "B) remoção de dois substituintes de carbonos vizinhos contíguos com concomitante formação de uma ligação pi.",
            "C) quebra homolítica de ligações simples sem formação de qualquer insaturação.",
            "D) transferência de elétrons do solvente para o substrato gerando carbânions estáveis.",
            "E) condensação oxidativa de duas moléculas com aumento da massa molar total."
        ],
        "gabarito": "B",
        "explicacao": "Na eliminação 1,2 (ou eliminação beta), dois átomos ou grupos químicos ligados a carbonos vizinhos são eliminados da molécula substrato, convertendo duas ligações sigma em uma nova ligação pi e originando uma insaturação (ligação dupla ou tripla) ou fechamento de ciclo."
    },
    {
        "id": "q02",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Fator Entrópico em Eliminações",
        "enunciado": "Em termos termodinâmicos, as reações de eliminação tornam-se marcadamente mais favoráveis quando o sistema é submetido a temperaturas elevadas. Essa dependência térmica explica-se pelo fato de que:",
        "alternativas": [
            "A) a variação de entropia ($\Delta S^\circ$) é positiva, já que uma única molécula reagente fragmenta-se em duas ou mais espécies independentes, amplificando o termo $-T\Delta S^\circ$ na energia livre de Gibbs.",
            "B) o aquecimento anula completamente a energia de ativação de qualquer processo orgânico.",
            "C) a formação de ligações pi possui entalpia de ligação superior à de ligações sigma equivalentes.",
            "D) o solvente orgânico perde sua densidade dielétrica tornando os núcleos atômicos neutros.",
            "E) a constante de equilíbrio decresce exponencialmente com o calor liberado."
        ],
        "gabarito": "A",
        "explicacao": "Na equação $\Delta G^\circ = \Delta H^\circ - T\Delta S^\circ$, a eliminação apresenta $\Delta S^\circ > 0$, pois uma molécula de partida gera dois ou mais produtos ($\text{Substrato} \to \text{Alceno} + \text{Pequena Molécula}$). Com o aumento da temperatura $T$, o termo entrópico $-T\Delta S^\circ$ torna-se cada vez mais negativo, favorecendo espontaneamente a eliminação em detrimento da adição."
    },
    {
        "id": "q03",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Desidro-halogenação com KOH Alcoólico",
        "enunciado": "A conversão do bromoetano em eteno (gás etileno) por desidro-halogenação requer como reagente e condição operacional padrão:",
        "alternativas": [
            "A) hidróxido de potássio em solução aquosa diluída a frio.",
            "B) hidróxido de potássio dissolvido em etanol sob aquecimento a refluxo.",
            "C) ácido sulfúrico concentrado anidro a $140^\circ\text{C}$.",
            "D) cloreto de alumínio anidro disperso em éter de petróleo.",
            "E) água destilada saturada com gás oxigênio a pressão atmosférica."
        ],
        "gabarito": "B",
        "explicacao": "Para promover a desidro-halogenação (eliminação de $\text{HBr}$), utiliza-se base forte concentrada em meio alcoólico sob refluxo quente ($\text{KOH}_{\text{etanol}} + \Delta$). O etanol reage com o hidróxido gerando íon etóxido ($\text{CH}_3\text{CH}_2\text{O}^-$), uma base mais forte que favorece a eliminação frente à substituição."
    },
    {
        "id": "q04",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Competição Solvente KOH Aquoso vs Alcoólico",
        "enunciado": "Ao tratar o 2-cloropropano com hidróxido de potássio em meio aquoso a temperatura branda, o produto orgânico predominante difere radicalmente daquele obtido quando se emprega hidróxido de potássio em meio etanólico sob aquecimento vigoroso. Os produtos formados nessas duas condições são, respectivamente:",
        "alternativas": [
            "A) propeno em meio aquoso e propano em meio alcoólico.",
            "B) propan-2-ol (substituição) em meio aquoso e propeno (eliminação) em meio alcoólico.",
            "C) éter dipropílico em meio aquoso e propanona em meio alcoólico.",
            "D) ácido propanoico em meio aquoso e cloroeteno em meio alcoólico.",
            "E) ciclopropano em meio aquoso e propino em meio alcoólico."
        ],
        "gabarito": "B",
        "explicacao": "Em meio aquoso ($\text{KOH}_{(aq)}$), a água solvata fortemente o íon $\text{OH}^-$, que atua primordialmente como nucleófilo promovendo substituição nucleofílica ($S_N$) para gerar propan-2-ol. Em meio alcoólico a quente ($\text{KOH}_{\text{etanol}} + \Delta$), forma-se etóxido que atua como base forte retirando um próton beta, canalizando a reação para a eliminação ($E$) e gerando propeno."
    },
    {
        "id": "q05",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Regra de Saytzeff no 2-bromobutano",
        "enunciado": "Segundo a clássica regra de Saytzeff (Zaitsev), na eliminação de haletos de hidrogênio a partir de haletos de alquila secundários assimétricos como o 2-bromobutano, o hidrogênio eliminado sai preferencialmente do carbono vizinho:",
        "alternativas": [
            "A) mais hidrogenado, fornecendo o but-1-eno como produto majoritário.",
            "B) menos hidrogenado, fornecendo o but-2-eno como produto majoritário.",
            "C) quaternário mais afastado do centro da molécula.",
            "D) que contenha o maior número de ramificações metílicas terminais.",
            "E) terminal da cadeia de modo a preservar as ligações simples internas."
        ],
        "gabarito": "B",
        "explicacao": "A regra de Saytzeff estabelece que o átomo de hidrogênio sai preferencialmente do carbono beta menos hidrogenado (carbono mais substituído). No 2-bromobutano, o carbono 3 (secundário, 2 hidrogênios) perde o hidrogênio com maior facilidade do que o carbono 1 (primário, 3 hidrogênios), produzindo majoritariamente o but-2-eno (alceno mais estável)."
    },
    {
        "id": "q06",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Desidratação Intramolecular de Álcoois",
        "enunciado": "Quando o etanol é aquecido a cerca de $170^\circ\text{C}$ a $180^\circ\text{C}$ na presença de excesso de ácido sulfúrico concentrado ($\text{H}_2\text{SO}_4$), ocorre uma reação de desidratação intramolecular que produz predominantemente:",
        "alternativas": [
            "A) éter dietílico (etoxietano).",
            "B) eteno (gás etileno).",
            "C) etanal (acetaldeído).",
            "D) ácido etanoico (ácido acético).",
            "E) acetato de etila."
        ],
        "gabarito": "B",
        "explicacao": "A temperaturas elevadas ($\approx 170^\circ\text{C}$ a $180^\circ\text{C}$), a desidratação do etanol é estritamente intramolecular: a saída do grupo $-\text{OH}$ e de um hidrogênio do carbono adjacente na mesmíssima molécula gera água e a ligação dupla do gás eteno ($\text{CH}_2=\text{CH}_2$)."
    },
    {
        "id": "q07",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Desidratação Intermolecular de Álcoois",
        "enunciado": "A reação industrial clássica para a preparação de éter dietílico (éter sulfúrico ordinário) consiste no aquecimento de etanol na presença de ácido sulfúrico. Para maximizar a obtenção do éter em detrimento do eteno gasoso, a temperatura do reator deve ser rigorosamente mantida em torno de:",
        "alternativas": [
            "A) $0^\circ\text{C}$ a $10^\circ\text{C}$.",
            "B) $60^\circ\text{C}$ a $70^\circ\text{C}$.",
            "C) $135^\circ\text{C}$ a $145^\circ\text{C}$.",
            "D) $175^\circ\text{C}$ a $190^\circ\text{C}$.",
            "E) mais de $350^\circ\text{C}$ com catalisador de platina."
        ],
        "gabarito": "C",
        "explicacao": "A desidratação intermolecular (condensação de duas moléculas de álcool eliminando uma de água para gerar éter) opera a temperaturas moderadas ($\approx 140^\circ\text{C}$). Acima de $170^\circ\text{C}$, o processo desvia imediatamente para desidratação intramolecular gerando o alceno correspondente."
    },
    {
        "id": "q08",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Facilidade de Desidratação de Álcoois",
        "enunciado": "A facilidade com que os álcoois sofrem desidratação intramolecular catalisada por ácido sulfúrico segue uma ordem bem estabelecida. O álcool que se desidrata com maior facilidade e sob condições de menor temperatura e menor concentração de ácido é o:",
        "alternativas": [
            "A) metanol.",
            "B) etanol.",
            "C) propan-1-ol.",
            "D) 2-metilpropan-2-ol (álcool terc-butílico).",
            "E) butan-1-ol."
        ],
        "gabarito": "D",
        "explicacao": "A facilidade de desidratação segue a ordem: Terciário > Secundário > Primário. O 2-metilpropan-2-ol é um álcool terciário; sua protonação seguida de perda de água gera um carbocátion terciário altamente estável, permitindo a eliminação ocorrer suavemente em ácidos diluídos sob aquecimento moderado."
    },
    {
        "id": "q09",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "De-halogenação de Di-haletos Vicinais com Zinco",
        "enunciado": "Ao se aquecer o 1,2-dibromoetano na presença de raspas de zinco metálico em pó ($\text{Zn}^0$) em meio alcoólico, ocorre uma reação de de-halogenação vicinal. Os produtos obtidos nessa transformação são:",
        "alternativas": [
            "A) eteno e brometo de zinco ($\text{ZnBr}_2$).",
            "B) etano e gás bromo livre ($\text{Br}_2$).",
            "C) etino e hidróxido de zinco.",
            "D) bromoetano e brometo de hidrogênio.",
            "E) ciclopropano e óxido de zinco."
        ],
        "gabarito": "A",
        "explicacao": "O zinco metálico atua como agente redutor, abstraindo os dois átomos de bromo dos carbonos adjacentes 1 e 2 para formar o sal inorgânico $\text{ZnBr}_2$, consolidando simultaneamente a ligação dupla pi entre os carbonos, liberando gás eteno ($\text{CH}_2=\text{CH}_2$)."
    },
    {
        "id": "q10",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Desidratação de Ácidos Carboxílicos a Anidridos",
        "enunciado": "O aquecimento vigoroso de ácido acético glacial ($\text{CH}_3-\text{COOH}$) na presença de pentóxido de fósforo ($\text{P}_2\text{O}_5$) promove a eliminação de água intermolecular entre duas moléculas de ácido, fornecendo como produto orgânico principal:",
        "alternativas": [
            "A) anidrido acético (anidrido etanoico).",
            "B) acetato de etila.",
            "C) acetona.",
            "D) eteno.",
            "E) formaldeído."
        ],
        "gabarito": "A",
        "explicacao": "O pentóxido de fósforo ($\text{P}_2\text{O}_5$) é um desidratante químico de extraordinária avidez por água. Ele retira uma molécula de água a partir de dois mols de ácido carboxílico, condensando as funções em um anidrido de ácido ($2\,\text{CH}_3\text{COOH} \to \text{CH}_3\text{COOCOCH}_3 + \text{H}_2\text{O}$)."
    },
    {
        "id": "q11",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Desidratação Intramolecular em Ácidos Dicarboxílicos",
        "enunciado": "O ácido ftálico (ácido benzeno-1,2-dicarboxílico) difere de ácidos dicarboxílicos de cadeias longas por sofrer desidratação intramolecular espontânea sob aquecimento brando, gerando anidrido ftálico. Essa notável facilidade de desidratação é explicada pelo fato de:",
        "alternativas": [
            "A) os dois grupos carboxila vizinhos estarem em posições orto contíguas no anel benzênico, favorecendo o fechamento de um anel estável de cinco membros com perda de água.",
            "B) o anel benzênico perder temporariamente sua aromaticidade durante a ciclização.",
            "C) os átomos de oxigênio sofrerem fusão termodinâmica concertada.",
            "D) o ácido ftálico possuir massa molecular muito baixa comparada ao ácido acético.",
            "E) as carboxilas realizarem ressonância destrutiva que ejeta íons cloreto."
        ],
        "gabarito": "A",
        "explicacao": "Por estarem na posição *orto* (adjacentes no anel aromático), as duas carboxilas encontram-se espacialmente muito próximas. O aquecimento elimina uma molécula de água fechando um anel heterocíclico de 5 membros perfeitamente estável e livre de tensões acentuadas: o anidrido ftálico."
    },
    {
        "id": "q12",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Desidratação Térmica de Sais de Amônio",
        "enunciado": "O aquecimento controlado e prolongado do acetato de amônio ($\text{CH}_3-\text{COO}^-\text{NH}_4^+$) sob desidratação térmica consecutiva gera, em primeira e segunda etapas sucessivas:",
        "alternativas": [
            "A) etanamida (amida) seguida de etanonitrila (nitrila).",
            "B) metilamina e gás metano.",
            "C) ácido fórmico e amônia anidra.",
            "D) etanol e gás nitrogênio molecular.",
            "E) acetato de metila e nitrato de amônio."
        ],
        "gabarito": "A",
        "explicacao": "Na primeira etapa de aquecimento, o acetato de amônio perde 1 molécula de água e converte-se em etanamida ($\text{CH}_3-\text{CONH}_2$). Aquecendo a amida sob presença de agente desidratante ($\text{P}_2\text{O}_5$), ocorre a perda de uma segunda molécula de água gerando a etanonitrila ($\text{CH}_3-\text{C}\equiv\text{N}$)."
    },
    {
        "id": "q13",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Impossibilidade de Desidratação Intramolecular no Metanol",
        "enunciado": "Quando o metanol ($\text{CH}_3\text{OH}$) é aquecido a $170^\circ\text{C}$ com ácido sulfúrico concentrado, não se observa a formação de nenhum alceno correspondente. A razão química evidente para essa impossibilidade reside no fato de:",
        "alternativas": [
            "A) o metanol possuir apenas um átomo de carbono, sendo geometricamente impossível estabelecer uma ligação dupla carbono-carbono ($\text{C}=\text{C}$) em uma molécula de um único carbono.",
            "B) a ligação carbono-oxigênio do metanol ser infinitamente mais forte que a dos demais álcoois.",
            "C) o metanol degradar-se instantaneamente em grafite sólida e água.",
            "D) o metanol ser completamente imiscível em qualquer proporção com ácido sulfúrico.",
            "E) o hidrogênio da hidroxila metílica não possuir caráter ácido de Bronsted."
        ],
        "gabarito": "A",
        "explicacao": "Para que ocorra uma eliminação 1,2 com formação de ligação dupla $\text{C}=\text{C}$, são necessários no mínimo dois átomos de carbono adjacentes. Como o metanol contém apenas um átomo de carbono, ele é estruturalmente incapaz de sofrer desidratação intramolecular (podendo apenas sofrer condensação intermolecular a éter dimetílico)."
    },
    {
        "id": "q14",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Eliminação 1,3 e Fechamento de Ciclopropano",
        "enunciado": "Ao se promover a reação entre o 1,3-dicloropropano e raspas de zinco metálico a quente em solvente orgânico, observa-se a perda de dois átomos de cloro sem formação de ligação dupla terminal. O produto orgânico monocíclico isolado nessa eliminação 1,3 é o:",
        "alternativas": [
            "A) propeno.",
            "B) ciclopropano.",
            "C) ciclobutano.",
            "D) propano.",
            "E) propino."
        ],
        "gabarito": "B",
        "explicacao": "Como os átomos de cloro estão localizados nas posições 1 e 3, a saída induzida pelo zinco acarreta a junção direta dos dois carbonos terminais livres, gerando uma nova ligação sigma com fechamento do anel triangular de três membros do ciclopropano."
    },
    {
        "id": "q15",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Desidrogenação do Etilbenzeno a Estireno",
        "enunciado": "Na cadeia petroquímica de síntese de polímeros para a fabricação de poliestireno (isopor e copos plásticos descartáveis), o monômero estireno (vinilbenzeno) é obtido industrialmente por meio da reação de:",
        "alternativas": [
            "A) hidratação catalítica do estireno com ácido nítrico.",
            "B) desidrogenação catalítica do etilbenzeno a altas temperaturas sobre catalisadores de óxidos metálicos ($\text{Cr}_2\text{O}_3/\text{Al}_2\text{O}_3$).",
            "C) alquilação de Friedel-Crafts com cloreto de vinila.",
            "D) cloração radicalar seguida de hidrólise com carbonato de cálcio.",
            "E) combustão incompleta do benzeno em atmosfera de hidrogênio."
        ],
        "gabarito": "B",
        "explicacao": "O etilbenzeno ($\text{C}_6\text{H}_5-\text{CH}_2\text{CH}_3$) passa sobre leito catalítico de óxidos metálicos a cerca de $600^\circ\text{C}$, eliminando uma molécula de gás hidrogênio ($\text{H}_2$) da cadeia lateral etila, gerando a ligação dupla do estireno ($\text{C}_6\text{H}_5-\text{CH}=\text{CH}_2$)."
    },
    {
        "id": "q16",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Estabilidade de Alcenos e Hiperconjugação",
        "enunciado": "A regra de Saytzeff preconiza a formação preferencial do alceno mais substituído por grupos alquila. Essa maior estabilidade termodinâmica dos alcenos mais substituídos em relação aos menos substituídos fundamenta-se eletronicamente na:",
        "alternativas": [
            "A) repulsão eletrostática mútua entre as nuvens de elétrons dos grupos metila.",
            "B) estabilização por hiperconjugação, na qual a densidade eletrônica das ligações sigma C-H adjacentes deslocaliza-se favoravelmente no orbital molecular pi antiligante ($\pi^*$).",
            "C) redução do número de orbitais atômicos na molécula após a eliminação.",
            "D) polarização nula das ligações sigma em moléculas de simetria tetraédrica rígida.",
            "E) atração magnética gerada pelos núcleos de hidrogênio livres."
        ],
        "gabarito": "B",
        "explicacao": "A hiperconjugação consiste na sobreposição favorável dos orbitais ligantes $\sigma_{\text{C}-\text{H}}$ dos grupos alquila vizinhos com o orbital $\pi^*$ ou com os elétrons pi da ligação dupla. Quanto mais substituintes alquila ligados à dupla, maior é a estabilização energética global da molécula de alceno."
    },
    {
        "id": "q17",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Desidratação de Álcool Secundário Simétrico",
        "enunciado": "Ao se aquecer o pentan-3-ol ($\text{CH}_3-\text{CH}_2-\text{CH(OH)}-\text{CH}_2-\text{CH}_3$) a $170^\circ\text{C}$ na presença de ácido sulfúrico concentrado, o produto único de desidratação intramolecular obtido é o:",
        "alternativas": [
            "A) pent-1-eno.",
            "B) pent-2-eno.",
            "C) ciclopentano.",
            "D) 2-metilbut-2-eno.",
            "E) éter dipentílico."
        ],
        "gabarito": "B",
        "explicacao": "O pentan-3-ol é um álcool secundário estritamente simétrico. Os dois carbonos vizinhos (carbono 2 e carbono 4) são idênticos em ambiente químico (ambos são grupos $\text{CH}_2$). A saída de hidrogênio de qualquer um deles resulta exclusivamente no pent-2-eno ($\text{CH}_3-\text{CH}_2-\text{CH}=\text{CH}-\text{CH}_3$)."
    },
    {
        "id": "q18",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Síntese de Alcinos por Dupla Eliminação",
        "enunciado": "Para converter o 1,1,2,2-tetrabromoetano diretamente em etino (acetileno, $\text{HC}\equiv\text{CH}$) por meio de uma dupla de-halogenação, o substrato deve ser aquecido em meio alcoólico com exatamente:",
        "alternativas": [
            "A) 1 mol de raspas de ferro metálico.",
            "B) 2 mols de zinco metálico em pó ($\text{Zn}^0$).",
            "C) excesso de água acidulada com ácido bórico.",
            "D) 1 mol de cloreto de sódio dissolvido.",
            "E) vapor superaquecido de tetracloreto de carbono."
        ],
        "gabarito": "B",
        "explicacao": "Cada mol de $\text{Zn}^0$ remove 1 par de halogênios vicinais (2 átomos de $\text{Br}$) formando $\text{ZnBr}_2$. Como o substrato possui 4 átomos de bromo, são necessários estequiometricamente 2 mols de $\text{Zn}^0$ para eliminar os dois pares de bromo, gerando a ligação tripla carbono-carbono do etino."
    },
    {
        "id": "q19",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Identificação de Produto de Saytzeff vs Hofmann",
        "enunciado": "Na desidro-halogenação do 2-cloro-2-metilbutano, a eliminação pode teoricamente fornecer dois alcenos isoméricos: o 2-metilbut-2-eno e o 2-metilbut-1-eno. De acordo com os fundamentos clássicos da química orgânica, o produto de Saytzeff (mais substituído) e o produto de Hofmann (menos substituído) são, respectivamente:",
        "alternativas": [
            "A) 2-metilbut-1-eno (Saytzeff) e 2-metilbut-2-eno (Hofmann).",
            "B) 2-metilbut-2-eno (Saytzeff) e 2-metilbut-1-eno (Hofmann).",
            "C) but-2-eno (Saytzeff) e 3-metilbut-1-eno (Hofmann).",
            "D) ciclopenteno (Saytzeff) e metilciclobutano (Hofmann).",
            "E) 2-metilbutano (Saytzeff) e buta-1,3-dieno (Hofmann)."
        ],
        "gabarito": "B",
        "explicacao": "O 2-metilbut-2-eno é um alceno trissubstituído $[(\text{CH}_3)_2\text{C}=\text{CH}-\text{CH}_3]$, configurando o produto de Saytzeff (mais estável). O 2-metilbut-1-eno é um alceno dissubstituído terminal $[\text{CH}_2=\text{C}(\text{CH}_3)-\text{CH}_2-\text{CH}_3]$, configurando o produto de Hofmann (menos substituído)."
    },
    {
        "id": "q20",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Papel do Ácido na Desidratação de Álcoois",
        "enunciado": "A desidratação intramolecular de álcoois requer obrigatoriamente a presença de um ácido forte como catalisador porque:",
        "alternativas": [
            "A) o grupo hidroxila ($-\\text{OH}$) no álcool neutro é um péssimo grupo abandonador, mas ao ser protonado converte-se em $-\\text{OH}_2^+$, um excelente grupo abandonador na forma de água neutra.",
            "B) os ácidos fortes oxidam a ligação sigma em radicais livres de carbono.",
            "C) o oxigênio alcoólico repele prótons e força a saída imediata do carbono adjacente.",
            "D) o ácido consome estequiometricamente os hidrogênios da molécula de álcool.",
            "E) a água formada precipita na forma de sais hidratados insolúveis."
        ],
        "gabarito": "A",
        "explicacao": "O ânion hidróxido ($\text{OH}^-$) é uma base forte e, por isso, atua como um péssimo grupo abandonador. A protonação pelo ácido converte a hidroxila no íon alqui-oxônio ($\text{R}-\text{OH}_2^+$), cuja saída como molécula estável e neutra de água ($\text{H}_2\text{O}$) possui barreira de ativação muito baixa."
    }
]

QUESTOES_INTERMEDIARIAS = [
    {
        "id": "q21",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Diferença Mecanística E1 vs E2",
        "enunciado": "As reações de eliminação beta podem ocorrer por mecanismos unimoleculares (E1) ou bimoleculares (E2). A principal distinção mecanística entre esses dois caminhos reside no fato de que:",
        "alternativas": [
            "A) no mecanismo E1 a saída do grupo abandonador e a desprotonação ocorrem em etapa única concertada, enquanto no E2 forma-se um carbânion livre.",
            "B) o mecanismo E1 ocorre em duas etapas com formação prévia de um intermediário carbocátion na etapa determinante de velocidade, enquanto o E2 ocorre em etapa única concertada na qual a base arranca o próton beta simultaneamente à saída do grupo abandonador.",
            "C) o mecanismo E2 opera exclusivamente em álcoois primários na presença de ácidos fracos.",
            "D) o mecanismo E1 apresenta velocidade com dependência direta da concentração da base forte adicionada.",
            "E) o mecanismo E2 requer inversão geométrica completa da hibridização de todos os carbonos aromáticos."
        ],
        "gabarito": "B",
        "explicacao": "No mecanismo E1, a etapa lenta é a ionização do substrato para formar um carbocátion, cuja velocidade depende apenas do substrato ($v = k[\text{Substrato}]$). No mecanismo E2, a base e o substrato participam do mesmo estado de transição concertado de alta energia ($v = k[\text{Substrato}][\text{Base}]$), sem existência de intermediários livres."
    },
    {
        "id": "q22",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Desvio para Hofmann com Bases Volumosas",
        "enunciado": "Ao se submeter o 2-bromo-2-metilbutano à eliminação bimolecular (E2) utilizando terc-butóxido de potássio ($t-\text{BuOK}$) em terc-butanol como base, constata-se a inversão do produto majoritário esperado por Saytzeff, obtendo-se o 2-metilbut-1-eno com rendimento superior a $70\%$. A causa para esse favorecimento cinético do produto de Hofmann consiste no:",
        "alternativas": [
            "A) elevado caráter nucleofílico do ânion terc-butóxido que ataca a carbonila inexistente.",
            "B) expressivo impedimento estérico da base volumosa ramificada, que encontra grande dificuldade para acessar o próton interno do carbono secundário mais impedido, abstraindo preferencialmente os hidrogênios dos grupos metila terminais mais acessíveis.",
            "C) abaixamento térmico promovido pela evaporação rápida do terc-butanol.",
            "D) efeito de solvente polar prótico que desestabiliza a ligação dupla tetrassubstituída.",
            "E) colapso do anel aromático por efeito de blindagem eletrônica."
        ],
        "gabarito": "B",
        "explicacao": "O ânion terc-butóxido $[(\text{CH}_3)_3\text{C}-\text{O}^-]$ possui três volumosos grupos metila. Seu tamanho avantajado impede estericamente a aproximação ao hidrogênio do carbono secundário interno (mais apinhado), obrigando a base a abstrair os prótons dos carbonos primários terminais, muito mais expostos e desimpedidos, gerando preferencialmente o produto cinético de Hofmann."
    },
    {
        "id": "q23",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Rearranjo de Carbocátion na Desidratação E1",
        "enunciado": "A desidratação intramolecular do 3,3-dimetilbutan-2-ol aquecido a $170^\circ\text{C}$ com ácido fosfórico ou sulfúrico fornece como produto principal majoritário o 2,3-dimetilbut-2-eno (alceno tetrassubstituído), e não o 3,3-dimetilbut-1-eno. Esse comportamento decorre:",
        "alternativas": [
            "A) de um mecanismo de adição anti-Markovnikov catalisado por resíduos de fosfato.",
            "B) da perda de água gerando um carbocátion secundário que sofre rápida transposição 1,2 de grupo metila (rearranjo de Wagner-Meerwein) para originar um carbocátion terciário muito mais estável antes da desprotonação final.",
            "C) da polimerização térmica do álcool com subsequente fragmentação homolítica simétrica.",
            "D) da clivagem da ligação C-C liberando etano e propeno em equilíbrio dinâmico.",
            "E) da inversão estérica total de Walden durante o ataque concertado da base conjugada."
        ],
        "gabarito": "B",
        "explicacao": "A protonação e saída de água formam o carbocátion secundário $[(\text{CH}_3)_3\text{C}-\text{CH}^+-\text{CH}_3]$. Esse cátion sofre transposição 1,2 de metila migrando um ânion meteto ($\text{CH}_3^-$) do carbono quaternário adjacente, convertendo-se no carbocátion terciário $[(\text{CH}_3)_2\text{C}^+-\text{CH}(\text{CH}_3)_2]$. A perda de próton pelo ácido conjugado deste intermediário gera o 2,3-dimetilbut-2-eno, alceno tetrassubstituído extremamente estável."
    },
    {
        "id": "q24",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Requisito Estereoquímico Antiperiplanar do Mecanismo E2",
        "enunciado": "Em uma reação de eliminação bimolecular E2 concertada, para que ocorra a máxima sobreposição contínua entre os orbitais em quebra e a formação eficiente da ligação pi, é rigorosamente obrigatório que o átomo de hidrogênio e o grupo abandonador adotem uma geometria conformacional relativa do tipo:",
        "alternativas": [
            "A) sin-coplanar com ângulo diedro de $0^\circ$ entre $\text{C}-\text{H}$ e $\text{C}-X$.",
            "B) antiperiplanar com ângulo diedro de aproximadamente $180^\circ$ entre a ligação $\text{C}-\text{H}$ e a ligação $\text{C}-X$.",
            "C) ortogonal perpendicular com ângulo diedro de $90^\circ$.",
            "D) helicoidal assimétrica com inversão de spin nuclear.",
            "E) eclipsada gauche com ângulo de torção de $60^\circ$ estabilizada por pontes polares."
        ],
        "gabarito": "B",
        "explicacao": "No mecanismo E2, a geometria antiperiplanar (ângulo de torção de $180^\circ$) permite que os elétrons do orbital $\sigma_{\text{C}-\text{H}}$ fluam diretamente para o orbital antiligante $\sigma^*_{\text{C}-X}$ que está sendo desocupado pela saída do halogênio. Essa orientação paralela dos orbitais minimiza a repulsão estérica e eletrônica entre a base e o grupo abandonador, diminuindo a barreira de ativação."
    },
    {
        "id": "q25",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Eliminação de Hofmann em Sais de Amônio Quaternário",
        "enunciado": "Quando um iodeto de amônio quaternário é tratado com óxido de prata aquoso ($\text{Ag}_2\text{O} / \text{H}_2\text{O}$) e subsequentemente pirolisado sob aquecimento brando (degradação de Hofmann), o produto insaturado predominante obtido é o alceno menos substituído (produto de Hofmann). Esse desfecho característico justifica-se primariamente:",
        "alternativas": [
            "A) pelo volume estéreo colossal e forte efeito indutivo atrator ($-I$) do grupo amina tri-alquilado neutralizado, que torna os hidrogênios dos carbonos primários terminais mais ácidos e mais acessíveis ao ataque da base hidróxido.",
            "B) pela perda instantânea de nitrogênio gasoso que força a quebra homolítica do esqueleto carbônico.",
            "C) pela formação exclusiva de intermediários carbocátions vinílicos instáveis.",
            "D) pelo consumo dos prótons por precipitação com sais de prata elementar coloidal.",
            "E) pela estabilização termodinâmica conferida pela hibridização sp residual da cadeia terminal."
        ],
        "gabarito": "A",
        "explicacao": "Na eliminação de Hofmann, o grupo abandonador $-\text{N}^+\text{R}_3$ é extremamente volumoso e fortemente desativador por efeito $-I$. A repulsão estérica impede a conformação antiperiplanar nos carbonos mais substituídos internos e aumenta a acidez relativa dos hidrogênios nos carbonos primários externos ($\beta$-primários). Assim, a base $\text{OH}^-$ abstrai o próton mais ácido e acessível, gerando o alceno menos substituído."
    },
    {
        "id": "q26",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Desidratação de Álcoois e Isomeria Geométrica",
        "enunciado": "Na desidratação intramolecular do pentan-2-ol catalisada por ácido sulfúrico a $170^\circ\text{C}$, formam-se como produtos os isômeros pent-1-eno, trans-pent-2-eno e cis-pent-2-eno. Dentre esses três alcenos, o isômero que se forma em MAIOR proporção molar percentual na mistura em equilíbrio termodinâmico é o:",
        "alternativas": [
            "A) pent-1-eno, por ser o alceno com menor impedimento estéreo nas extremidades.",
            "B) cis-pent-2-eno, devido à interação atrativa dipolo-dipolo entre os grupos metila e etila vizinhos.",
            "C) trans-pent-2-eno, pois além de ser o alceno dissubstituído mais estável pela regra de Saytzeff, a disposição trans afasta as cadeias alquila volumosas minimizando a repulsão estérica de Van der Waals.",
            "D) ciclopentano, por fechamento pericíclico concertado induzido pela temperatura.",
            "E) os três isômeros formam-se em proporções rigorosamente idênticas de 33,3% cada."
        ],
        "gabarito": "C",
        "explicacao": "Pela regra de Saytzeff, os alcenos dissubstituídos internos (pent-2-eno) são termodinamicamente mais estáveis que o alceno monossubstituído terminal (pent-1-eno). Entre as duas formas geométricas do pent-2-eno, o isômero *trans* é substancialmente mais estável que o *cis*, pois no *trans* os volumosos grupos metila e etila apontam em sentidos opostos, minimizando o estresse estérico."
    },
    {
        "id": "q27",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Eliminação E2 em Ciclo-hexanos Substituídos",
        "enunciado": "Para que um haleto de ciclo-hexila sofra eliminação E2 rápida quando tratado com uma base forte a quente, é uma exigência conformacional estrita que o átomo de hidrogênio e o halogênio estejam dispostos no anel em conformação de cadeira na relação:",
        "alternativas": [
            "A) equatorial-equatorial.",
            "B) axial-equatorial.",
            "C) trans-diaxial (ambos ocupando ligações axiais paralelas orientadas em direções opostas).",
            "D) pseudo-eclipsada na conformação de barco torcido.",
            "E) totalmente coplanares com ângulos diedros de zero grau."
        ],
        "gabarito": "C",
        "explicacao": "A exigência mecanística de antiperiplanaridade ($180^\circ$) na eliminação E2 só é geometricamente satisfeita na conformação em cadeira de anéis de ciclo-hexano quando ambos os substituintes eliminados (o átomo de hidrogênio e o grupo halogênio) encontram-se simultaneamente em posições axiais em carbonos contíguos (relação trans-diaxial)."
    },
    {
        "id": "q28",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Desidratação de Dióis Vicinais (Rearranjo Pinacólico)",
        "enunciado": "Quando o 2,3-dimetilbutan-2,3-diol (pinacol) é aquecido com ácido sulfúrico concentrado aquoso, não se isola um dieno insaturado convencional. O produto principal obtido é a 3,3-dimetilbutan-2-ona (pinacolona). Essa notável transformação clássica ilustra:",
        "alternativas": [
            "A) uma desidratação bimolecular que polimeriza em poliéster termoplástico.",
            "B) o rearranjo pinacólico, no qual a saída da hidroxila protonada gera um carbocátion que sofre migração 1,2 de grupo metila concomitante à estabilização pela formação de ligação dupla carbono-oxigênio (carbonila).",
            "C) a combustão parcial do diol vicinal mediada pelo enxofre do ácido.",
            "D) a isomerização geométrica trans para cis com retenção de um éter epóxido.",
            "E) a oxidação enérgica de Baeyer que destrói o esqueleto carbônico."
        ],
        "gabarito": "B",
        "explicacao": "A protonação de uma das hidroxilas do pinacol e perda de $\text{H}_2\text{O}$ gera um carbocátion terciário vicinal à outra hidroxila. A migração 1,2 de um grupo metila é energeticamente impulsionada pela doação de elétrons do oxigênio vizinho, que forma um íon oxônio estável $[\text{C}=\text{O}^+-\text{H}]$ que, após desprotonação, gera a pinacolona ($\text{CH}_3-\text{CO}-\text{C}(\text{CH}_3)_3$)."
    },
    {
        "id": "q29",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Desidratação de Álcoois Alílicos e Benzílicos",
        "enunciado": "Álcoois em posições benzílicas (como o 1-feniletanol, $\text{C}_6\text{H}_5-\text{CH(OH)}-\text{CH}_3$) desidratam-se sob condições extraordinariamente mais brandas de acidez e temperatura do que álcoois secundários alifáticos simples (como o propan-2-ol). A causa dessa enorme labilidade reacional reside:",
        "alternativas": [
            "A) na formação de um carbocátion benzílico intermediário cuja carga positiva é fortemente estabilizada pela deslocalização de elétrons por ressonância com o anel aromático.",
            "B) no enfraquecimento das ligações C-H alifáticas por radiação gama ambiente.",
            "C) na destruição da aromaticidade de Hückel com liberação entálpica favorável.",
            "D) na repulsão estérica intransponível imposta pelo anel fenila sobre o solvente aquoso.",
            "E) no efeito indutivo fortemente repelente de elétrons exercido pelo anel de seis carbonos."
        ],
        "gabarito": "A",
        "explicacao": "A ionização do 1-feniletanol protonado gera o carbocátion 1-feniletila $[\text{C}_6\text{H}_5-\text{CH}^+-\text{CH}_3]$. A vacância eletrônica encontra-se no carbono adjacente ao anel benzênico, permitindo que a carga positiva seja distribuída por ressonância entre as posições orto e para do anel. Essa estabilização diminui a energia de ativação e acelera dramaticamente a desidratação para formar estireno."
    },
    {
        "id": "q30",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Eliminação com Amideto de Sódio para Síntese de Alcinos",
        "enunciado": "A conversão de um 1,2-di-haloalcano vicinal terminal (como o 1,2-dibromopropano) em um alcino terminal (propino, $\text{CH}_3-\text{C}\equiv\text{CH}$) requer a utilização de amideto de sódio ($\text{NaNH}_2$) em amônia líquida em vez de hidróxido de potássio comum. A justificativa para a necessidade do amideto de sódio reside no fato de que:",
        "alternativas": [
            "A) o $\text{KOH}$ oxida o haleto a ácido carboxílico terminal.",
            "B) a primeira desidro-halogenação gera um haleto de vinila resistente, cuja segunda eliminação requer uma base extremamente forte ($\text{NH}_2^-$ com $\text{p}K_a \approx 38$) para arrancar o próton do carbono $sp^2$ e desprotonar quantitativamente o alcino terminal resultante, deslocando o equilíbrio.",
            "C) o propino dissolve-se exclusivamente em amônia condensada em temperatura ambiente.",
            "D) a ligação simples carbono-carbono não sofre rotação na presença de hidróxido de potássio.",
            "E) o sódio metálico atua como catalisador heterogêneo de adição redutiva."
        ],
        "gabarito": "B",
        "explicacao": "Após a primeira eliminação de $\text{HBr}$, forma-se um bromoalceno vinílico. A ligação $\text{C}-\text{Br}$ vinílica é mais curta e forte, e o hidrogênio ligado a carbono $sp^2$ é menos lábil para a base $\text{OH}^-$. O íon amideto ($\text{NH}_2^-$), sendo uma base colossalmente mais forte, promove a segunda eliminação e, ao desprotonar o alcino terminal formando o acetileto insolúvel, desloca irreversivelmente a reação para o produto desejado."
    },
    {
        "id": "q31",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Desidratação de Álcool com Ácido Clorídrico",
        "enunciado": "Ao se tentar realizar a desidratação intramolecular do butan-2-ol aquecendo-o a $170^\circ\text{C}$ utilizando ácido clorídrico concentrado ($\text{HCl}$) no lugar de ácido sulfúrico concentrado ($\text{H}_2\text{SO}_4$), o químico fracassa em isolar alcenos, obtendo primariamente o 2-clorobutano. Esse resultado adverso é justificado porque:",
        "alternativas": [
            "A) o íon sulfato atua como um nucleófilo mais agressivo que o cloreto em qualquer pH.",
            "B) o íon cloreto ($\text{Cl}^-$) é um excelente nucleófilo que ataca imediatamente o carbocátion intermediário formado (reação de substituição nucleofílica $S_N$), enquanto o íon bissulfato ($\text{HSO}_4^-$) do ácido sulfúrico é um nucleófilo muito fraco e volumoso, atuando exclusivamente como base na eliminação.",
            "C) o ácido clorídrico se decompõe termicamente a $100^\circ\text{C}$ em cloro e hidrogênio gasoso.",
            "D) o cloro forma complexos insolúveis com o oxigênio impedindo a saída de água.",
            "E) o carbocátion intermediário é destruído pelo cloro molecular volátil."
        ],
        "gabarito": "B",
        "explicacao": "Para promover a desidratação (eliminação de água), é imperativo usar ácidos cujos ânions conjugados sejam péssimos nucleófilos (como $\text{H}_2\text{SO}_4$ e $\text{H}_3\text{PO}_4$). O íon $\text{Cl}^-$ do $\text{HCl}$ é um nucleófilo ativo que colide com o carbocátion muito mais rápido do que abstrai um próton, canalizando o sistema para a substituição nucleofílica ($S_N1$) com formação de haleto de alquila."
    },
    {
        "id": "q32",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Eliminação Térmica Concertada de Chugaev",
        "enunciado": "A reação de Chugaev é um método de síntese de alcenos sem ocorrência de rearranjos esqueléticos que envolve a conversão de um álcool em um xantato de metila, seguida de pirólise a cerca de $150^\circ\text{C}$ a $200^\circ\text{C}$. A particularidade mecanística que impede rearranjos nessa eliminação é o fato de:",
        "alternativas": [
            "A) envolver um mecanismo pericíclico unimolecular concertado ($E_i$) através de um estado de transição cíclico de seis membros com adição/eliminação sin, sem a formação de intermediários carbocátions livres.",
            "B) gerar radicais livres altamente estáveis que repõem os hidrogênios do esqueleto carbônico.",
            "C) utilizar mercúrio metálico como matriz de absorção de hidretos.",
            "D) transformar a hidroxila em um anel aromático heterocíclico insolúvel.",
            "E) ocorrer exclusivamente sob irradiação de nêutrons lentos."
        ],
        "gabarito": "A",
        "explicacao": "A eliminação de Chugaev e a pirólise de ésteres operam pelo mecanismo $E_i$ (eliminação intramolecular concertada). O átomo de enxofre carbonílico do xantato ataca o hidrogênio beta pela mesma face do grupo abandonador (estereoespecificidade sin) em um anel de seis membros concertado. Sem a existência de carbocátions, não há migração de hidreto ou alquila, preservando intacto o esqueleto de carbono original."
    },
    {
        "id": "q33",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Regioseletividade em Haletos Neopentílicos",
        "enunciado": "O cloreto de neopentila (1-cloro-2,2-dimetilpropano, $[(\text{CH}_3)_3\text{C}-\text{CH}_2\text{Cl}]$) é notoriamente inerte frente a reações de eliminação bimolecular E2 com bases fortes comuns. Essa extraordinária resistência cinética à eliminação deve-se:",
        "alternativas": [
            "A) à ausência total de átomos de hidrogênio no carbono beta adjacente (o carbono beta é quaternário), tornando impossível uma eliminação 1,2 convencional sem migração prévia de esqueleto.",
            "B) à presença de elétrons pi delocalizados que protegem o átomo de cloro.",
            "C) ao fato de o carbono que porta o cloro possuir carga formal negativa permanente.",
            "D) à insolubilidade do cloreto de neopentila em todos os solventes polares e apolares.",
            "E) à elevada acidez dos hidrogênios do carbono primário que sequestram a base."
        ],
        "gabarito": "A",
        "explicacao": "Para que ocorra uma reação de eliminação beta (1,2), o carbono adjacente ao grupo abandonador (o carbono $\beta$) DEVE conter pelo menos um átomo de hidrogênio passível de abstração pela base. No cloreto de neopentila, o carbono $\beta$ está ligado a três grupos metila e ao carbono alfa (é um carbono quaternário); logo, não possui nenhum hidrogênio beta, inviabilizando a eliminação E2."
    },
    {
        "id": "q34",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Eliminação E1cB em Substratos com Grupos Eletroatraentes",
        "enunciado": "O mecanismo de eliminação via base conjugada ($E1cB$) opera quando o substrato orgânico contém um grupo fortemente atrator de elétrons no carbono beta e um grupo abandonador relativamente pobre no carbono alfa. Esse mecanismo caracteriza-se por:",
        "alternativas": [
            "A) desprotonação rápida pelo ataque da base gerando um intermediário carbânion estabilizado na primeira etapa, seguida pela saída lenta e subsequente do grupo abandonador na segunda etapa.",
            "B) formação de um radical livre birradicular neutro em fase vapor.",
            "C) saída instantânea do grupo abandonador antes de qualquer contato com a base.",
            "D) inserção de um átomo de oxigênio na ligação carbono-carbono com expansão de anel.",
            "E) precipitação de complexos organometálicos insolúveis de boro."
        ],
        "gabarito": "A",
        "explicacao": "Na rota $E1cB$ (Elimination Unimolecular Conjugate Base), a presença de grupos retiradores de elétrons (como carbonila, nitro ou ciano) no carbono beta torna o hidrogênio altamente ácido. A base remove esse próton gerando um ânion estável (carbânion / base conjugada do substrato). Na etapa subsequente, os elétrons do carbânion empurram a saída do grupo abandonador, estabelecendo a dupla ligação."
    },
    {
        "id": "q35",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Síntese de Cicloalcenos por Desidratação",
        "enunciado": "Ao se desidratar o 2-metilciclo-hexanol na presença de ácido fosfórico a quente, o alceno cíclico majoritário obtido em estrita concordância com a regra de Saytzeff é o:",
        "alternativas": [
            "A) 3-metilciclo-hexeno.",
            "B) 1-metilciclo-hexeno.",
            "C) metilenociclo-hexano.",
            "D) ciclo-hepteno por expansão do anel.",
            "E) tolueno por aromatização oxidativa espontânea."
        ],
        "gabarito": "B",
        "explicacao": "O carbono 1 suporta a hidroxila. Seus vizinhos são o carbono 6 ($\text{CH}_2$) e o carbono 2 ($\text{CH}-\text{CH}_3$, carbono terciário portador de apenas 1 hidrogênio). Pela regra de Saytzeff, o hidrogênio sai do carbono menos hidrogenado (carbono 2), consolidando a ligação dupla entre os carbonos 1 e 2, gerando o 1-metilciclo-hexeno (alceno trissubstituído endocíclico mais estável)."
    },
    {
        "id": "q36",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Desidratação de Ácidos Maleico e Fumárico",
        "enunciado": "O ácido maleico (isômero cis-butenodioico) sofre desidratação intramolecular com aquecimento brando a cerca de $140^\circ\text{C}$ formando anidrido maleico. Já o ácido fumárico (isômero trans-butenodioico) não se desidrata nessa temperatura, necessitando de mais de $250^\circ\text{C}$ para formar anidrido. Essa marcante diferença de reatividade é consequência:",
        "alternativas": [
            "A) do impedimento espacial geométrico: no isômero cis, as duas carboxilas encontram-se na mesma face da ligação dupla rigidamente paralelas, facilitando o ataque intramolecular e perda de água; no isômero trans, as carboxilas apontam em direções opostas ($180^\circ$), exigindo energia para quebrar termicamente a ligação pi e isomerizar antes da ciclização.",
            "B) da conversão instantânea do ácido fumárico em gás cianeto em baixas temperaturas.",
            "C) da ausência de hidrogênios ionizáveis na molécula do ácido fumárico.",
            "D) da formação preferencial de ligações iônicas no isômero trans que bloqueiam o solvente.",
            "E) da maior massa molar que o isômero cis adquire na fase de vapor."
        ],
        "gabarito": "A",
        "explicacao": "No ácido maleico (*cis*), a proximidade espacial das duas carboxilas permite a rápida perda de água em baixa energia ($140^\circ\text{C}$) fechando o anidrido cíclico. No ácido fumárico (*trans*), as duas carboxilas estão a $180^\circ$ de distância; a molécula não pode sofrer desidratação intramolecular a menos que a temperatura seja tão elevada ($>250^\circ\text{C}$) que promova a ruptura térmica da ligação pi para permitir a rotação conformacional para a forma cis."
    },
    {
        "id": "q37",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Influência do Grupo Abandonador na Eliminação",
        "enunciado": "A reatividade relativa dos haletos de alquila frente a reações de desidro-halogenação bimolecular (E2) varia na ordem decrescente: $\text{R}-\text{I} > \text{R}-\text{Br} > \text{R}-\text{Cl} \gg \text{R}-\text{F}$. O fator determinante para essa ordem de reatividade reside no fato de que:",
        "alternativas": [
            "A) o iodeto é a base mais forte entre todos os íons haleto na água.",
            "B) a energia da ligação carbono-halogênio decresce e a estabilidade do haleto como grupo abandonador (menor basicidade do ânion solvatado) aumenta ao descer no grupo 17 da tabela periódica.",
            "C) o flúor possui menor número de nêutrons em sua eletrosfera atômica.",
            "D) o átomo de iodo exerce atração dipolo-dipolo irreversível com a base inorgânica.",
            "E) o cloreto e o brometo formam exclusivamente ligações covalentes triplas no estado de transição."
        ],
        "gabarito": "B",
        "explicacao": "A ligação $\text{C}-\text{I}$ é a mais fraca ($213\\text{ kJ/mol}$) e o íon iodeto ($\text{I}^-$) é a base conjugada mais fraca (melhor grupo abandonador), facilitando a ruptura no estado de transição. Em contrapartida, a ligação $\text{C}-\text{F}$ é extraordinariamente forte ($467\\text{ kJ/mol}$) e o fluoreto é uma base relativamente dura, sendo péssimo grupo abandonador."
    },
    {
        "id": "q38",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Eliminação de Cope com N-Óxidos de Amina",
        "enunciado": "A reação de eliminação de Cope consiste na pirólise de N-óxidos de aminas terciárias sob aquecimento moderado ($80^\circ\text{C}$ a $120^\circ\text{C}$) fornecendo um alceno e uma hidroxilamina. Esse processo destaca-se por ocorrer através de:",
        "alternativas": [
            "A) uma eliminação intramolecular concertada estritamente sin através de um estado de transição cíclico planar de cinco membros, no qual o átomo de oxigênio do N-óxido abstrai o próton beta.",
            "B) um mecanismo iônico com geração de carbânions livres em solução alcoólica.",
            "C) uma adição nucleofílica de água à cadeia carbônica com expansão aromática.",
            "D) uma clivagem radicalar ativada por peróxidos orgânicos fotoquímicos.",
            "E) uma substituição nucleofílica aromática intramolecular em anéis tensionados."
        ],
        "gabarito": "A",
        "explicacao": "A eliminação de Cope opera pelo mecanismo $E_i$ com geometria estritamente sin. O oxigênio negativamente polarizado do grupo $-\text{N}^+(\text{O}^-)\text{R}_2$ atua como base interna, capturando o hidrogênio beta pela mesma face em um anel de cinco membros concertado, liberando o alceno correspondente sob condições brandas."
    },
    {
        "id": "q39",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Desidratação de Glicerol e Formação de Acroleína",
        "enunciado": "Ao se aquecer vigorosamente o glicerol (propan-1,2,3-triol) na presença de hidrogenossulfato de potássio anidro ($\text{KHSO}_4$), ocorre uma dupla desidratação intramolecular que libera um odor extremamente irritante e pungente característico de gordura queimada. O composto orgânico insaturado responsável por esse odor é o:",
        "alternativas": [
            "A) propenal (acroleína).",
            "B) acetaldeído.",
            "C) propeno.",
            "D) ácido propanoico.",
            "E) acetona."
        ],
        "gabarito": "A",
        "explicacao": "O aquecimento do glicerol com agente desidratante forte promove a perda de duas moléculas de água seguida de tautomeria ceto-enólica, isolando o propenal (aldeído acrílico ou acroleína, $\text{CH}_2=\text{CH}-\text{CHO}$), substância de odor asfixiante e lacrimogêneo típico de frituras carbonizadas."
    },
    {
        "id": "q40",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Regra de Bredt em Sistemas Bicíclicos",
        "enunciado": "Ao se tentar promover a eliminação em haletos bicíclicos com ponte rígida, como o 1-bromobiciclo[2.2.1]heptano, utilizando bases fortes a quente, não se observa a formação de nenhum produto de eliminação. A clássica Regra de Bredt justifica essa impossibilidade afirmando que:",
        "alternativas": [
            "A) os compostos com átomos de bromo em cabeças de ponte perdem espontaneamente o átomo de halogênio por sublimação.",
            "B) não pode existir uma ligação dupla em um carbono 'cabeça de ponte' de um sistema bicíclico pequeno, pois a geometria forçada da ponte impediria a coplanaridade dos orbitais p paralelos da ligação pi, gerando uma tensão angular e torsional proibitiva.",
            "C) o anel bicíclico oxida-se imediatamente a benzeno sob contato com bases alcoólicas.",
            "D) a rotação livre das ligações sigma nos carbonos ponte neutraliza qualquer aproximação de bases.",
            "E) as ligações C-H dos carbonos ponte possuem caráter básico que repele o ataque nucleofílico."
        ],
        "gabarito": "B",
        "explicacao": "A Regra de Bredt estabelece que a formação de uma ligação dupla carbono-carbono em uma cabeça de ponte de um anel bicíclico rígido de pequeno a médio porte é termodinâmica e geometricamente inviável. A geometria em gaiola impede que os orbitais p dos carbonos $sp^2$ alinhem-se paralelamente para formar a ligação pi sem impor uma tensão de torção destrutiva à molécula."
    }
]

QUESTOES_DIFICEIS = [
    {
        "id": "q41",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Estereoquímica E2 nos Isômeros do Clorometilciclo-hexano",
        "enunciado": "Considere o comportamento de dois estereoisômeros frente à eliminação bimolecular E2 sob refluxo com etóxido de sódio em etanol: o cis-1-cloro-2-metilciclo-hexano e o trans-1-cloro-2-metilciclo-hexano. O isômero cis reage muito mais rapidamente e fornece quase que exclusivamente o 1-metilciclo-hexano (produto de Saytzeff), enquanto o isômero trans reage lentamente fornecendo quase exclusivamente o 3-metilciclo-hexano (produto de Hofmann). A justificativa conformacional rigorosa para esse contraste de seletividade fundamenta-se:",
        "alternativas": [
            "A) na volatilidade superior do isômero cis que acelera a velocidade de colisão com a base.",
            "B) na necessidade de que a eliminação E2 ocorra via arranjo trans-diaxial entre o halogênio e o hidrogênio beta: no isômero cis, o cloro axial possui um hidrogênio trans-diaxial no carbono 2 mais substituído; no isômero trans, quando o cloro assume conformação axial, o carbono 2 sustenta uma metila axial, forçando a eliminação a ocorrer exclusivamente com o hidrogênio axial do carbono 6 menos substituído.",
            "C) na inversão de Walden que converte seletivamente a metila em grupo doador de prótons.",
            "D) na racemização fotoquímica exclusiva do isômero trans mediada pelo solvente alcoólico.",
            "E) na decomposição do solvente etanol em íons hidreto que neutralizam o carbono 1."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Análise conformacional do isômero cis (1-cloro-2-metilciclo-hexano): Na conformação de cadeira com o grupo metila equatorial mais estável, o átomo de cloro encontra-se em posição axial. O carbono adjacente 2 (que suporta a metila equatorial) possui um átomo de hidrogênio em posição perfeitamente axial. Esse hidrogênio está em relação trans-diaxial direta com o cloro, permitindo a eliminação E2 instantânea e altamente regiosseletiva para formar o 1-metilciclo-hexano (alceno trissubstituído de Saytzeff).\n- **Etapa 2:** Análise conformacional do isômero trans: Para que o cloro fique em posição axial para sofrer E2, o anel precisa adotar uma conformação de cadeira de maior energia com o grupo metila também em posição axial. Nessa conformação, o carbono 2 não possui hidrogênio axial (porta a metila axial); o único hidrogênio em relação trans-diaxial com o cloro encontra-se no carbono 6 (o $\text{CH}_2$ menos substituído). Em consequência, a eliminação é forçada a ocorrer exclusivamente em direção ao carbono 6, gerando o 3-metilciclo-hexano (produto de Hofmann)."
    },
    {
        "id": "q42",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Efeito Isotópico Cinético Primário em Mecanismos E2 vs E1",
        "enunciado": "Para elucidar o mecanismo de desidro-halogenação de um brometo de alquila terciário com base forte concentrada em etanol, mediu-se a taxa de reação do composto hidrogenado ($k_{\text{H}}$) e do seu análogo deuterado no carbono beta ($k_{\text{D}}$), encontrando-se uma razão $k_{\text{H}}/k_{\text{D}} = 6{,}7$. Por outro lado, para a solvólise do mesmo haleto em água pura a velocidade de eliminação resultou em $k_{\text{H}}/k_{\text{D}} = 1{,}1$. A interpretação físico-química inequívoca desse resultado atesta que:",
        "alternativas": [
            "A) a reação em água ocorre via mecanismo radicalar em cadeia ativado pela massa do deutério.",
            "B) a razão $6{,}7$ comprova um efeito isotópico cinético primário marcante (KIE), demonstrando que a ligação C-H está sendo rompida na etapa determinante de velocidade (mecanismo E2), enquanto a razão $1{,}1$ atesta um efeito isotópico secundário ausente de quebra de C-H na etapa lenta de ionização do carbocátion (mecanismo E1).",
            "C) o deutério se transforma em hélio por decaimento radioativo acelerado em solventes etanólicos.",
            "D) a ligação carbono-bromo é fortalecida pela presença de deutério nos carbonos aromáticos.",
            "E) ambas as reações operam via mecanismo concertado de Diels-Alder de quatro centros."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Interpretação do Efeito Isotópico Cinético Primário (KIE): Como a ligação $\text{C}-\text{D}$ possui maior massa reduzida e menor energia de ponto zero ($\text{ZPE}$) do que a ligação $\text{C}-\text{H}$, requer maior energia de ativação para ser quebrada. Quando a quebra da ligação $\text{C}-\text{H(D)}$ ocorre na etapa determinante da velocidade (etapa lenta), a razão $k_{\text{H}}/k_{\text{D}}$ típica situa-se entre $3$ e $8$ (KIE primário), comprovando que o ataque da base com quebra do próton ocorre na etapa lenta (mecanismo concertado E2).\n- **Etapa 2:** Interpretação da solvólise sem KIE: Na solvólise em água pura, a etapa lenta e determinante da velocidade é exclusivamente a ionização heterolítica da ligação carbono-halogênio para formar o carbocátion (mecanismo E1). Como a quebra da ligação $\text{C}-\text{H}$ ocorre apenas na segunda etapa rápida e subsequente, a substituição por deutério praticamente não afeta a velocidade global ($k_{\text{H}}/k_{\text{D}} \approx 1{,}1$), confirmando a rota E1."
    },
    {
        "id": "q43",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Estereoquímica E2 em Diastereômeros de Haletos Acíclicos",
        "enunciado": "A desidro-halogenação bimolecular (E2) estereoespecífica do diastereômero (2R,3R)-2-bromo-3-fenilbutano com etóxido de sódio a quente conduz exclusivamente à formação do (E)-2-fenilbut-2-eno. Já o diastereômero (2R,3S)-2-bromo-3-fenilbutano, sob as mesmíssimas condições reacionais, fornece rigorosamente o isômero (Z)-2-fenilbut-2-eno. A razão teórica fundamental para essa estrita estereoespecificidade diastereomérica reside:",
        "alternativas": [
            "A) no equilíbrio térmico reversível que interconverte alcenos após a separação dos produtos.",
            "B) na exigência mecanística de conformação antiperiplanar exclusiva entre o átomo de hidrogênio e o átomo de bromo no estado de transição E2, que trava rigidamente a orientação espacial relativa dos grupos fenila e metila nos produtos.",
            "C) na inversão completa da quiralidade dos núcleos atômicos de carbono por troca com o solvente.",
            "D) na precipitação seletiva de sais de sódio quirais em meio etanólico básico.",
            "E) na quebra homolítica de radicais fenila induzida pelo campo magnético da molécula."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Análise do diastereômero (2R,3R): Ao desenhar a projeção de Newman ao longo da ligação $\text{C}_2-\text{C}_3$ e posicionar o hidrogênio do carbono 3 em orientação estritamente antiperiplanar ($180^\circ$) ao átomo de bromo no carbono 2, os grupos fenila e metila adjacentes ficam dispostos em lados opostos da molécula. A saída simultânea concertada dos grupos fixa os substituintes diretamente na geometria (E)-alceno.\n- **Etapa 2:** Análise do diastereômero (2R,3S): No diastereômero oposto, a rotação conformacional necessária para atingir o arranjo antiperiplanar de $180^\circ$ entre $\text{H}$ e $\text{Br}$ força os grupos volumosos (fenila e metila) a ficarem orientados para a mesma face. A eliminação concertada transfere essa geometria para o produto insaturado, gerando exclusivamente o diastereômero (Z)-2-fenilbut-2-eno."
    },
    {
        "id": "q44",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Fragmentação de Grob",
        "enunciado": "A fragmentação de Grob é uma reação de eliminação concertada especial na qual um substrato portador de um átomo eletrodoador ($\text{N}$ ou $\text{O}$ desprotonado) na posição gama sofre a clivagem simultânea de uma ligação carbono-carbono com expulsão de um grupo abandonador na posição alfa. Ao se tratar o 4-cloro-1-azabiciclo[2.2.2]octano com base, constata-se a formação ultraveloz de fragmentos não cíclicos. Essa reatividade colossal é proporcionada:",
        "alternativas": [
            "A) pelo alinhamento antiperiplanar estrito e contínuo entre o par de elétrons livres do heteroátomo doador, a ligação sigma C-C central e a ligação sigma C-Cl que se rompem concertadamente em uma única etapa sem acúmulo de carga localizada.",
            "B) pela quebra radicalar mediada por solvente aprótico contendo oxigênio livre.",
            "C) pela formação de um carbânion livre na ponte de nitrogênio em temperatura ambiente.",
            "D) pela contração irreversível da gaiola bicíclica em anéis aromáticos piridínicos.",
            "E) pela decomposição fotoquímica ativada pelo cloro elementar aquoso."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Requisitos orbitais da fragmentação de Grob: Para que a fragmentação concertada de Grob ocorra com aceleração extrema, o par de elétrons livres do átomo doador de elétrons ($\text{N}$), a ligação sigma carbono-carbono em fragmentação ($\text{C}_\beta-\text{C}_\gamma$) e a ligação com o grupo abandonador ($\text{C}_\alpha-\text{Cl}$) devem estar perfeitamente coplanares e orientadas de forma antiperiplanar mútua.\n- **Etapa 2:** Sincronismo cinético: No sistema bicíclico rígido em gaiola, os orbitais já se encontram perfeitamente travados na conformação antiperiplanar ótima. O par de elétrons do nitrogênio empurra a densidade eletrônica clivando a ligação $\text{C}-\text{C}$ e expulsando o cloreto em um fluxo concertado contínuo com barreira de ativação mínima."
    },
    {
        "id": "q45",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Eliminação Térmica Syn em Sulfóxidos e Selenóxidos",
        "enunciado": "Na síntese moderna de compostos naturais e fármacos sensíveis a ácidos e bases fortes, a oxidação de sulfetos ou selenetos de alquila a selenóxidos (gerados in situ por tratamento com $\text{H}_2\text{O}_2$ ou $\text{NaIO}_4$) conduz espontaneamente à eliminação de selenóxido já em temperatura ambiente ($25^\circ\text{C}$), fornecendo alcenos terminais com excelentes rendimentos. O fator determinante para a suavidade e alta regiosseletividade dessa reação consiste no fato de:",
        "alternativas": [
            "A) a reação operar por eliminação concertada intramolecular syn com estado de transição cíclico planar de cinco membros, não exigindo condições térmicas drásticas nem reagentes fortemente ácidos ou alcalinos.",
            "B) o selênio ligar-se covalentemente aos dois carbonos adjacentes formando carbetos estáveis.",
            "C) a molécula desprotonar-se instantaneamente por ataque do solvente aprótico polar.",
            "D) haver quebra homolítica reversível com expulsão de gás selênio metálico atômico.",
            "E) ocorrer a conversão quantitativa do alceno em álcool alílico antes da redução."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Mecanismo da eliminação de selenóxido: A eliminação de selenóxido processa-se através de um mecanismo pericíclico unimolecular concertado ($E_i$), no qual o oxigênio semipolarizado ligado ao selênio abstrai um átomo de hidrogênio beta pela mesma face da molécula (adição/eliminação estritamente syn).\n- **Etapa 2:** Suavidade termodinâmica: Devido ao grande comprimento da ligação carbono-selênio e ao tamanho expansivo dos orbitais do selênio, a barreira de energia de ativação para atingir o estado de transição cíclico de cinco membros é extremamente baixa ($\Delta G^\ddagger \approx 80\\text{ kJ/mol}$), permitindo que a eliminação ocorra suavemente em temperatura ambiente sem agredir grupos funcionais sensíveis presentes na molécula."
    },
    {
        "id": "q46",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Competição SN2 vs E2 com Haletos Primários Volumosos",
        "enunciado": "Quando o 1-bromo-2,2-dimetilpropano (brometo de neopentila) ou o 1-bromo-2-metilpropano (brometo de isobutila) são tratados com etóxido de sódio a quente, constata-se que o brometo de neopentila não reage nem por $S_N2$ nem por $E2$, enquanto o brometo de isobutila reage preferencialmente por eliminação E2 em vez de $S_N2$. Essa inversão do caminho usual em haletos primários decorre do fato de que:",
        "alternativas": [
            "A) o haleto primário com ramificação no carbono beta sofre severo apinhamento estérico pela face posterior, desfavorecendo o ataque $S_N2$ no carbono alfa e canalizando o etóxido para atuar como base abstraindo o hidrogênio beta menos impedido.",
            "B) os brometos primários sofrem ionização espontânea gerando carbocátions primários ultrarrápidos.",
            "C) a ligação carbono-bromo sofre ressonância com os hidrogênios terminais do solvente.",
            "D) o sódio metálico reduz a cadeia a alcano na presença de ramificações alquílicas.",
            "E) a temperatura de ebulição do brometo de neopentila inibe colisões em fase líquida."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Impedimento estérico no ataque $S_N2$: Em haletos primários ramificados no carbono beta (como o brometo de isobutila), a trajetória de ataque pela retaguarda necessária para o deslocamento bimolecular $S_N2$ encontra considerável bloqueio estérico pelos grupos metila vizinhos.\n- **Etapa 2:** Favorecimento da eliminação E2: Como a aproximação ao carbono $\alpha$ está dificultada, o íon etóxido atua como base de Bronsted, abstraindo o hidrogênio do carbono beta (mais acessível na periferia da molécula), canalizando a reação para a via de eliminação E2, gerando o 2-metilpropeno com alto rendimento."
    },
    {
        "id": "q47",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Desidratação de Mentol e Neomentol",
        "enunciado": "O mentol e o neomentol são dois diastereômeros de ciclo-hexano substituído (1-isopropil-4-metilciclo-hexan-3-ol). Ao serem submetidos à desidratação ácida a quente, o neomentol reage com velocidade consideravelmente superior à do mentol e fornece com alta regiosseletividade o 3-metil-6-isopropilciclo-hexeno. A explicação conformacional para essa expressiva superioridade cinética do neomentol fundamenta-se no fato de que:",
        "alternativas": [
            "A) no neomentol, o grupo hidroxila protonado encontra-se em posição axial na conformação mais estável (com os dois grupos alquila equatoriais), posicionando-se perfeitamente trans-diaxial em relação a dois hidrogênios beta vizinhos, facilitando a saída de água sem requerer inversão conformacional do anel.",
            "B) no mentol, a hidroxila encontra-se em posição equatorial rígida bloqueada por pontes de hidrogênio.",
            "C) o mentol possui massa molecular distinta da do neomentol gerando barreiras de difusão.",
            "D) o neomentol se oxida instantaneamente a cetona aromática estável.",
            "E) o anel de seis membros do mentol se transforma em conformação de barco planar permanente."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Conformação do neomentol: No neomentol, os dois grupos alquila volumosos (metila e isopropila) encontram-se em posições equatoriais estáveis, forçando o grupo $-\text{OH}$ a ocupar uma posição estritamente axial. Estando axial, a hidroxila protonada possui alinhamento trans-diaxial imediato com o hidrogênio terciário do carbono portador do grupo isopropila, permitindo eliminação antiperiplanar veloz.\n- **Etapa 2:** Conformação do mentol: No mentol, os três substituintes (metila, isopropila e hidroxila) estão em posições equatoriais em sua conformação de menor energia. Para sofrer eliminação antiperiplanar, o anel precisa inverter para uma conformação de cadeira desfavorável de altíssima energia com todos os três substituintes axiais, tornando a velocidade de desidratação ordens de magnitude menor."
    },
    {
        "id": "q48",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Eliminação de Hofmann vs Saytzeff com Haletos de Alquila Fluoretados",
        "enunciado": "Ao se submeter o 2-fluoropentano à eliminação bimolecular com metóxido de sódio a quente, constata-se a formação anômala de mais de $80\%$ de pent-1-eno (produto de Hofmann), em nítido contraste com o 2-bromopentano que produz amplamente o trans-pent-2-eno (produto de Saytzeff). Esse predomínio da regra de Hofmann na eliminação de fluoretos de alquila decorre da:",
        "alternativas": [
            "A) extrema eletronegatividade do flúor e de seu fraco caráter como grupo abandonador, que impõe ao estado de transição um caráter acentuadamente carbaniônico (mecanismo do tipo E1cB-like), no qual a carga negativa parcial é melhor estabilizada no carbono primário menos substituído.",
            "B) volatilidade do fluoreto que remove seletivamente o pent-2-eno do frasco reacional.",
            "C) ação do metóxido como ácido de Lewis que se complexa com o flúor gerando fluoreto de metila.",
            "D) insolubilidade absoluta dos alcenos trans em meios contendo íons fluoreto.",
            "E) destruição dos orbitais pi terminais pela polaridade da água residual."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Força da ligação C-F e descompasso temporal: A ligação $\text{C}-\text{F}$ é muito forte e o fluoreto é um grupo abandonador péssimo. No estado de transição da eliminação E2, a base remove o próton com muito mais rapidez do que a ligação $\text{C}-\text{F}$ consegue se romper. Isso acarreta o acúmulo de expressiva densidade de carga negativa no carbono beta (estado de transição carbaniônico ou E1cB-like).\n- **Etapa 2:** Estabilidade do carbânion incipiente: Como a ordem de estabilidade de carbânions é inversa à de carbocátions ($\text{Primário} > \text{Secundário} > \text{Terciário}$), a carga negativa parcial formada é muito mais bem tolerada e estável no carbono primário 1 do que no carbono secundário 3. Assim, a desprotonação ocorre preferencialmente no carbono 1, canalizando a reação para o alceno menos substituído (pent-1-eno, produto de Hofmann)."
    },
    {
        "id": "q49",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Desidratação de Álcoois e Efeito de Solventes Não Nucleofílicos",
        "enunciado": "A conversão seletiva de álcoois secundários e terciários sensíveis em alcenos sem formação de subprodutos halogenados nem condensação a éter é realizada industrialmente empregando oxicloreto de fósforo em piridina pura anidra ($\text{POCl}_3 / \text{piridina}$ a $0^\circ\text{C}$). A sequência mecanística que viabiliza essa transformação em temperatura moderada envolve:",
        "alternativas": [
            "A) a oxidação do álcool a ácido carboxílico seguida de descarboxilação térmica.",
            "B) a conversão do grupo hidroxila em um diclorofosfato estéreo-ativado ($-\\text{O}-\\text{POCl}_2$), transformando o $-\\text{OH}$ em um excelente grupo abandonador neutro que sofre eliminação bimolecular E2 mediada pela piridina atuando como base suave.",
            "C) a formação de um complexo de fósforo pentavalente que atua como radical livre redutor.",
            "D) a precipitação do álcool como sal de piridínio insolúvel no meio reacional.",
            "E) a quebra homolítica de ligações simples com recombinação em fase sólida."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Ativação do grupo hidroxila: O par de elétrons da hidroxila ataca o fósforo eletrofílico do $\text{POCl}_3$, eliminando um cloreto e gerando um éster diclorofosfato intermediário ($-\text{O}-\text{POCl}_2$). O grupo hidroxila, que era um péssimo grupo abandonador, é convertido em um dos melhores grupos abandonadores da química sintética.\n- **Etapa 2:** Eliminação E2 suave: A piridina, atuando como base orgânica moderada e solvente básico livre de nucleófilos fortes, abstrai o hidrogênio do carbono beta contíguo em arranjo antiperiplanar, promovendo a eliminação E2 suave em temperatura de gelo ($0^\circ\text{C}$), fornecendo o alceno limpo com ausência total de rearranjos de carbocátion."
    },
    {
        "id": "q50",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Regra de Zaitsev em Haletos Cíclicos e Estereoquímica Anti",
        "enunciado": "Quando o trans-1-bromo-4-(terc-butil)ciclo-hexano é tratado com etóxido de sódio em etanol a quente, observa-se velocidade de reação extremamente lenta, enquanto o isômero cis-1-bromo-4-(terc-butil)ciclo-hexano reage quase instantaneamente. A análise estrutural comprova que:",
        "alternativas": [
            "A) o grupo volumoso terc-butila atua como âncora conformacional, travando-se rigidamente na posição equatorial; no isômero cis, o átomo de bromo fica forçado em posição axial trans-diaxial com os hidrogênios das posições 2 e 6, sofrendo E2 rápido; no isômero trans, o bromo é forçado a permanecer em posição equatorial, não possuindo nenhum hidrogênio beta em relação antiperiplanar a $180^\circ$ sem antes inverter o anel para uma conformação proibitiva em termos de energia.",
            "B) o terc-butila atrai os elétrons do átomo de bromo neutralizando sua carga parcial.",
            "C) o bromo no isômero trans sofre isomerização para iodo elementar sob a ação da base.",
            "D) os dois compostos diferem em sua massa molecular e número de elétrons de valência.",
            "E) a molécula cis adota conformação em barco torcido com deslocalização aromática de Hückel."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** O papel do grupo terc-butila como âncora conformacional: O grupo terc-butila $[-\text{C}(\text{CH}_3)_3]$ possui colossal energia conformacional ($\approx 21\\text{ kJ/mol}$), sendo incapaz de ocupar posição axial em temperatura ambiente, travando rigidamente a cadeira com a terc-butila na posição equatorial.\n- **Etapa 2:** E2 estereoespecífica: No isômero cis, o bromo é forçado a assumir a orientação axial na mesma cadeira, apresentando dois hidrogênios trans-diaxiais nos carbonos 2 e 6 contíguos, permitindo eliminação E2 imediata. No isômero trans, o bromo encontra-se na posição equatorial; como os hidrogênios vizinhos formam ângulos diedros de $60^\circ$ (gauche) e não de $180^\circ$ com a ligação $\text{C}-\text{Br}$, a reação E2 não pode ocorrer sem a inversão da cadeira. Como a inversão colocaria o volumoso grupo terc-butila em posição axial (barreira energética intransponível), a velocidade de reação decresce a níveis residuais."
    },
    {
        "id": "q51",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Eliminação de Boord na Síntese de Alcenos",
        "enunciado": "A síntese de alcenos de Boord consiste no tratamento de $\beta$-haloéteres ($\text{R}-\text{CH(OR)}-\text{CH}_2-X$) com zinco metálico ou magnésio em solvente etéreo, promovendo a eliminação simultânea do halogênio e do grupo alcoxila. O diferencial dessa metodologia frente à desidratação ácida tradicional de álcoois é:",
        "alternativas": [
            "A) a fixação inequívoca da posição da ligação dupla sem migração de insaturação nem rearranjo esquelético, pois a eliminação 1,2 processa-se via organometálico intermediário sem a formação de carbocátions livres.",
            "B) a conversão de todos os carbonos alifáticos em sistemas aromáticos fundidos.",
            "C) a liberação estequiométrica de gás cloro sem formação de resíduos inorgânicos.",
            "D) a necessidade de manter o reator em vácuo criogênico absoluto de $-200^\circ\text{C}$.",
            "E) a polimerização instantânea dos fragmentos em elastômeros condutores de eletricidade."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Formação do intermediário organozinco: O zinco metálico insere-se na ligação carbono-halogênio ($\text{C}-X$) gerando o intermediário organozinco $[\text{R}-\text{CH}(\text{OR}')-\text{CH}_2-\text{Zn}X]$.\n- **Etapa 2:** Eliminação beta concertada regiosseletiva: O par de elétrons da ligação $\text{C}-\text{Zn}$ descarrega-se concertadamente expulsando o grupo alcoxilato vizinho ($-\text{OR}'$), que se coordena com o zinco. A eliminação ocorre com estrita regiosseletividade na posição pré-determinada, eliminando totalmente qualquer rearranjo de esqueleto ou mistura de isômeros que frequentemente contamina a desidratação de álcoois em meio ácido forte."
    },
    {
        "id": "q52",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Desidratação de Álcoois Terciários em Meio Ácido Brando",
        "enunciado": "Quando o 1-fenilciclopentanol é aquecido a apenas $50^\circ\text{C}$ na presença de traços de ácido p-toluenossulfônico ($\text{TsOH}$) em benzeno, isola-se com rendimento quantitativo o 1-fenilciclopenteno. A força motriz termodinâmica responsável pela ocorrência dessa desidratação sob condições excepcionalmente suaves decorre:",
        "alternativas": [
            "A) do alívio da repulsão intramolecular dos hidrogênios terminais do solvente.",
            "B) da geração de um sistema insaturado conjugado estável, no qual a nova ligação pi do alceno ciclopentênico fica em sobreposição direta e ressonância contínua com a nuvem de elétrons pi do anel aromático fenila, conferindo excepcional ganho de energia de ressonância.",
            "C) da perda de aromaticidade temporária do fenil que induz quebra homolítica.",
            "D) da retenção quântica exercida pelo anel de cinco membros em conformação de envelope.",
            "E) da desprotonação dos carbonos aromáticos do ácido p-toluenossulfônico."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Formação de carbocátion altamente estável: O 1-fenilciclopentanol é um álcool terciário e simultaneamente benzílico. A saída da água protonada gera um carbocátion benzílico-terciário excepcionalmente estável por hiperconjugação e delocalização de ressonância aromática no anel de seis membros.\n- **Etapa 2:** Conjugação estendida no produto final: A desprotonação beta subsequente gera o 1-fenilciclopenteno, composto no qual a ligação dupla $\text{C}=\text{C}$ do anel de cinco membros está diretamente conjugada com o sexteto aromático do anel benzênico. Essa conjugação estendida dissipa elétrons e confere colossal estabilidade termodinâmica, reduzindo a barreira de ativação para valores extremamente baixos."
    },
    {
        "id": "q53",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Eliminação de Hofmann com Inibição por Efeito Térmico",
        "enunciado": "Na pirólise de hidróxidos de amônio quaternário que possuem simultaneamente cadeias etila e n-propila ligadas ao átomo de nitrogênio ($[\text{CH}_3\text{CH}_2-\text{N}^+(\text{CH}_3)_2-\text{CH}_2\text{CH}_2\text{CH}_3]\text{OH}^-$), observa-se que a eliminação de Hofmann gera preferencialmente eteno em vez de propeno. Essa seletividade entre os dois grupos alquila decorre fundamentalmente:",
        "alternativas": [
            "A) da maior acidez e menor impedimento estéreo dos hidrogênios beta do grupo etila (carbono primário não ramificado) em relação aos hidrogênios beta do grupo propila (carbono secundário), diminuindo a barreira de energia do estado de transição para a abstração do próton.",
            "B) da condensação instantânea do propano com o nitrogênio quaternário.",
            "C) da insolubilidade do eteno na fase aquosa que desloca o equilíbrio de Le Chatelier.",
            "D) da decomposição do hidróxido em radicais livres hidroxila que atacam o eteno.",
            "E) da inversão óptica dos carbonos do grupo propila durante a fase gasosa."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Comparação dos centros de abstração: O grupo etila porta hidrogênios beta em um carbono primário ($\text{CH}_3$). O grupo propila porta hidrogênios beta em um carbono secundário ($\text{CH}_2$).\n- **Etapa 2:** Acidez e acessibilidade estérica: Os hidrogênios do carbono metílico da etila são estericamente muito mais expostos ao ataque da base $\text{OH}^-$. Além disso, na eliminação de Hofmann (que possui caráter carbaniônico incipiente no estado de transição), a carga negativa incipiente é substancialmente mais estável em carbono primário do que em secundário. Consequentemente, a taxa de eliminação da cadeia etila é maior, liberando majoritariamente eteno e $\text{N,N}$-dimetilpropan-1-amina."
    },
    {
        "id": "q54",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Competição entre Substituição e Eliminação em Haletos Terciários com Bases Fracas",
        "enunciado": "Quando o 2-bromo-2-metilpropano (brometo de terc-butila) é submetido à solvólise em etanol puro na ausência de bases fortes adicionadas a $25^\circ\text{C}$, obtém-se uma mistura contendo cerca de $80\%$ de éter etil-terc-butílico (produto de substituição nucleofílica $S_N1$) e $20\%$ de 2-metilpropeno (produto de eliminação $E1$). No entanto, ao se elevar a temperatura do etanol para $60^\circ\text{C}$, o rendimento de 2-metilpropeno sobe expressivamente para quase $60\%$. Esse expressivo aumento da fração de produto de eliminação é governado:",
        "alternativas": [
            "A) pelo favorecimento termodinâmico entrópico das reações de eliminação em altas temperaturas, já que o termo $-T\Delta S^\circ$ na equação de Gibbs reduz a energia livre do caminho de eliminação com maior intensidade do que a do caminho de substituição.",
            "B) pela clivagem do etanol em acetato de sódio que consome os carbocátions formados.",
            "C) pela formação de ligações de hidrogênio intramoleculares no brometo de terc-butila.",
            "D) pela inversão estérica obrigatória imposta pelo aumento da densidade do solvente.",
            "E) pela desprotonação espontânea do bromo que gera átomos de hidrogênio atômico livre."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Intermediário comum de carbocátion: Em ambas as transformações ($S_N1$ e $E1$), o carbocátion terc-butila $[\text{C}(\text{CH}_3)_3^+]$ é gerado na primeira etapa lenta de ionização.\n- **Etapa 2:** Diferenciação entrópica controlada por temperatura: No caminho de substituição ($S_N1$), duas espécies colidem e consolidam uma nova ligação gerando uma única molécula de produto orgânico protonado ($\Delta S^\circ \approx 0$ ou levemente negativo). No caminho de eliminação ($E1$), a molécula de etanol atua como base retirando um próton, gerando duas moléculas independentes (o alceno e o íon etil-oxônio protonado), com variação de entropia positiva ($\Delta S^\circ > 0$). Conforme a temperatura $T$ sobe, a contribuição de $-T\Delta S^\circ$ diminui a energia livre $\Delta G^\ddagger$ do estado de transição de eliminação, aumentando substancialmente a proporção de alceno."
    },
    {
        "id": "q55",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Desidratação de Álcoois com Reagente de Burgess",
        "enunciado": "O reagente de Burgess (sal interno de metil N-(trietilenossulfonil)carbamato) é um dos reagentes mais seletivos e elegantes da química orgânica sintética moderna para desidratação de álcoois secundários e terciários sob condições rigorosamente neutras. A reação opera por:",
        "alternativas": [
            "A) um ataque nucleofílico intramolecular com estereoespecificidade antiperiplanar concertada promovida pelo sulfamato interno, permitindo desidratações limpas a temperatura ambiente sem gerar ácidos fortes residuais que possam isomerizar ligações duplas sensíveis.",
            "B) oxidação radicalar em cadeia ativada por luz visível e peróxidos.",
            "C) precipitação do alceno como polímero termoplástico condutor insolúvel.",
            "D) formação de carbenos bicíclicos que capturam o oxigênio da água em fase de vapor.",
            "E) substituição bimolecular direta dos hidrogênios aromáticos do anel carbônico."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Coordenação e formação do éster de sulfamato: A hidroxila do álcool ataca o átomo de enxofre eletrofílico do reagente de Burgess, eliminando a trietilamina e formando um éster de sulfamato ativado neutro.\n- **Etapa 2:** Eliminação intramolecular estereoespecífica: A amina terciária liberada (ou a porção básica interna do carbamato) abstrai o hidrogênio beta em arranjo antiperiplanar em um estado de transição concertado, liberando o alceno e subprodutos neutros de sulfato em solventes inertes (como $\text{THF}$ a $25^\circ\text{C}$), impedindo qualquer ataque ácido destrutivo a insaturações ou grupos protetores lábeis."
    },
    {
        "id": "q56",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Regiosseletividade na Eliminação em Haletos de Vinila e Alcenos E/Z",
        "enunciado": "A conversão de haletos de vinila em alcinos por desidro-halogenação com bases fortes depende drasticamente da estereoquímica da ligação dupla original. Quando o (Z)-1-cloroprop-1-eno e o (E)-1-cloroprop-1-eno são tratados separadamente com amideto de sódio em amônia líquida a $-33^\circ\text{C}$, constata-se que o isômero (Z) reage com velocidade dezenas de milhares de vezes mais rápida que o isômero (E). Esse contraste cinético monumental é atribuído:",
        "alternativas": [
            "A) à exigência de conformação antiperiplanar estrita na eliminação E2: no isômero (Z), o hidrogênio vinílico e o átomo de cloro estão em lados opostos da ligação dupla ($180^\circ$ anti), viabilizando a sobreposição orbital imediata; no isômero (E), o hidrogênio e o cloro estão em conformação sin ($0^\circ$), cuja barreira de ativação para eliminação sin-eliminação é imensamente superior.",
            "B) à maior densidade eletrônica do isômero (E) que neutraliza o amideto de sódio.",
            "C) à sublimação imediata do isômero (E) em baixas temperaturas.",
            "D) à quebra homolítica de ligações C-H assistida exclusivamente pelo isômero cis.",
            "E) à inversão de spin nuclear induzida pelos elétrons solvatados da amônia."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Estereoquímica antiperiplanar no isômero (Z): No (Z)-1-cloroprop-1-eno, o átomo de hidrogênio ligado ao carbono 2 encontra-se trans (antiperiplanar, $180^\circ$) em relação ao átomo de cloro no carbono 1. Essa orientação espacial permite que o orbital $\sigma_{\text{C}-\text{H}}$ que se quebra pela ação da base descarregue seus elétrons diretamente no orbital $\sigma^*_{\text{C}-\text{Cl}}$ em alinhamento ideal, consolidando a ligação pi do alcino instantaneamente.\n- **Etapa 2:** Barreira cinética colossal no isômero (E): No isômero (E), o hidrogênio e o cloro encontram-se no mesmo lado da dupla (relação sin). A eliminação sin de haletos vinílicos possui barreira de energia de ativação extremamente elevada por desfavorabilidade orbital e repulsão eletrostática mútua entre a base e o halogênio, fazendo com que a reação seja ordens de grandeza mais lenta."
    },
    {
        "id": "q57",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Controle Regioquímico em Eliminações de Beta-Halogenoésteres",
        "enunciado": "Ao se submeter o 3-bromobutanoato de etila ($\text{CH}_3-\text{CH(Br)}-\text{CH}_2-\text{COOCH}_2\text{CH}_3$) à desidro-halogenação com trietilamina em temperatura branda, obtém-se exclusivamente o but-2-enoato de etila ($\text{CH}_3-\text{CH}=\text{CH}-\text{COOCH}_2\text{CH}_3$), sem nenhuma detecção de but-3-enoato de etila. Essa regiosseletividade absoluta decorre:",
        "alternativas": [
            "A) do impedimento estérico do carbono 4 que atrai o solvente aprótico.",
            "B) da acentuada acidez dos hidrogênios em posição alfa à carbonila (carbono 2) provocada pela forte atração indutiva e mesomérica do grupo éster retirador de elétrons, canalizando o ataque da base para gerar um alceno conjugado $\alpha,\beta$-insaturado de extraordinária estabilidade por ressonância.",
            "C) da formação de um éter cíclico intermediário de três membros instável.",
            "D) da redução do bromo por transferência direta de elétrons do grupo etóxido.",
            "E) da incapacidade dos átomos de halogênio de sofrerem eliminação vicinal em ésteres."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Acidez seletiva do hidrogênio alfa: Os hidrogênios ligados ao carbono 2 situam-se imediatamente adjacentes à carbonila do éster ($-\text{COOR}$), apresentando $\text{p}K_a \approx 20-25$ (muito mais ácidos que os hidrogênios alifáticos comuns do carbono 4 com $\text{p}K_a \approx 50$), sendo facilmente desprotonados até mesmo por bases orgânicas brandas como a trietilamina.\n- **Etapa 2:** Estabilização por conjugação enoato: A eliminação consolida a ligação dupla entre os carbonos 2 e 3, gerando o but-2-enoato de etila, composto no qual a ligação $\text{C}=\text{C}$ está diretamente conjugada com o orbital pi da carbonila de éster ($\text{C}=\text{C}-\text{C}=\text{O}$), maximizando o ganho termodinâmico de energia de ressonância."
    },
    {
        "id": "q58",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Desidratação de Ciclopentilcarbinol e Expansão de Anel",
        "enunciado": "A reação de desidratação intramolecular do ciclopentilmetanol (ciclopentilcarbinol) com ácido fosfórico a quente conduz preferencialmente ao ciclo-hexeno, e não ao metilenociclopentano. A explicação mecanística para a obtenção do alceno com anel de seis membros envolve:",
        "alternativas": [
            "A) a quebra homolítica de radicais livres assistida por solvente aprótico polar.",
            "B) a protonação da hidroxila com saída de água gerando um carbocátion primário exocíclico, o qual sofre transposição 1,2 de ligação sigma C-C com expansão do anel de ciclopentila para carbocátion ciclorreticular secundário de seis membros, aliviando tensões angulares antes da desprotonação final.",
            "C) a formação de um complexo de transferência de carga aromático com cinco elétrons pi livres.",
            "D) a polimerização reversível do anel com subsequente cisão catalítica simétrica.",
            "E) a descarbonilação fotoquímica mediada por traços de luz ambiente."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Formação do carbocátion primário e força motriz: A protonação da hidroxila e expulsão de água formam inicialmente o carbocátion ciclopentilmetila $[c-\text{C}_5\text{H}_9-\text{CH}_2^+]$. Esse carbocátion é primário e o anel de cinco membros associado possui tensão conformacional residual de torção de envelope.\n- **Etapa 2:** Expansão de anel por rearranjo de Wagner-Meerwein: Uma das ligações sigma $\text{C}-\text{C}$ do anel de cinco membros migra para o carbono deficiente $\text{CH}_2^+$, promovendo a expansão do anel para ciclo-hexila e convertendo o carbocátion primário no carbocátion ciclo-hexila secundário, livre de tensão angular e torsional na conformação de cadeira. A subsequente desprotonação por base conjugada consolida a dupla ligação do ciclo-hexeno."
    },
    {
        "id": "q59",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Eliminação em Haletos de Alquila com Grupo Retirador de Elétrons (Mecanismo E1cB)",
        "enunciado": "A eliminação de fluoreto de hidrogênio a partir do 1,1,1-trifluoro-2,2-dicloroetano ($\text{CF}_3-\text{CHCl}_2$) conduzida em meio aquoso fortemente básico opera com taxa de troca isotópica deutério-hidrogênio muito mais rápida que a taxa de formação de alceno insaturado. Essa evidência experimental comprova inequivocamente que a eliminação segue o mecanismo:",
        "alternativas": [
            "A) E2 concertado sincrônico puro.",
            "B) E1 com formação de carbocátion estável.",
            "C) E1cB em etapas (Elimination Unimolecular Conjugate Base), no qual a base arranca o próton de forma reversível gerando um carbânion intermediário de vida longa estabilizado pelos átomos de cloro, seguido pela expulsão lenta e determinante de velocidade do íon fluoreto.",
            "D) radicalar em cadeia ativado por clivagem homolítica da ligação C-Cl.",
            "E) pericíclico térmico de seis elétrons pi deslocalizados."
        ],
        "gabarito": "C",
        "explicacao": "- **Etapa 1:** Troca isotópica rápida e equilíbrio do carbânion: Quando a reação é conduzida em meio com água deuterada ($\text{D}_2\text{O}$), observa-se que o substrato que ainda não reagiu incorpora deutério no carbono 2 com rapidez monumental. Isso prova que a desprotonação pela base é reversível e veloz, gerando um carbânion intermediário estável ($-\text{C}^-\text{Cl}_2$) estabilizado pelo efeito indutivo dos dois cloros.\n- **Etapa 2:** Saída lenta do grupo abandonador: Como o fluoreto é um péssimo grupo abandonador, sua expulsão da molécula carbaniônica é a etapa lenta e determinante da velocidade global ($k_2 \ll k_{-1}$). Esse padrão cinético e isotópico define rigorosamente o mecanismo $E1cB$ clássico."
    },
    {
        "id": "q60",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Síntese de Benzeno de Dewar e De-halogenação em Biciclos Tensionados",
        "enunciado": "A síntese clássica do benzeno de Dewar (biciclo[2.2.0]hexa-2,5-dieno) foi viabilizada pela de-halogenação com amálgama de sódio ou zinco em pó a frio de um di-haleto bicíclico vicinal rígido contendo átomos de bromo em posições exo. A viabilidade de consolidação da segunda ligação dupla nessa estrutura altamente tensionada deve-se:",
        "alternativas": [
            "A) à quebra térmica total do anel com formação transitória de acetileno livre.",
            "B) à geometria estritamente syn ou antiperiplanar forçada pela rigidez do anel bicíclico de quatro membros fundido, onde a transferência de dois elétrons pelo metal redutor força a expulsão concertada dos dois ânions brometo antes que ocorra a quebra homolítica da ligação central de cabeça de ponte C-C.",
            "C) à ressonância aromática de Hückel de dezessete elétrons gerada pela amálgama.",
            "D) à isomerização de valência do benzeno ordinário sob irradiação infravermelha.",
            "E) à desidratação intermolecular induzida por traços de ácido sulfúrico concentrado."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Rigidez do esqueleto de biciclo[2.2.0]: No sistema bicíclico fundido de dois anéis de ciclobutano, os carbonos que sustentam os halogênios encontram-se rigidamente imobilizados no espaço, sem liberdade de rotação conformacional em torno da ligação carbono-carbono.\n- **Etapa 2:** Ejeção concertada pelo agente redutor: O tratamento com zinco metálico ou amálgama de sódio promove a transferência de dois elétrons para a ligação carbono-halogênio, ejetando simultaneamente os dois íons brometo e forçando a consolidação de uma ligação pi $\text{C}=\text{C}$ altamente tensionada na face do anel de ciclobuteno, isolando o isômero de valência metaestável do benzeno (benzeno de Dewar) antes de sua conversão térmica lenta para benzeno aromático planar."
    }
]

REFERENCIAS_ABNT = """## Referências

- ATKINS, Peter; JONES, Loretta. *Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente*. 5. ed. Porto Alegre: Bookman, 2012.
- BRUICE, Paula Yurkanis. *Química Orgânica*. 4. ed. São Paulo: Pearson Prentice Hall, 2006. v. 1 e 2.
- CAREY, Francis A.; SUNDBERG, Richard J. *Advanced Organic Chemistry: Part A: Structure and Mechanisms*. 5. ed. New York: Springer, 2007.
- FELTRE, Ricardo. *Química: Química Orgânica*. 6. ed. São Paulo: Moderna, 2004. v. 3.
- MARCH, Jerry; SMITH, Michael B. *March's Advanced Organic Chemistry: Reactions, Mechanisms, and Structure*. 6. ed. Hoboken: John Wiley & Sons, 2007.
- SOLOMONS, T. W. Graham; FRYHLE, Craig B. *Química Orgânica*. 10. ed. Rio de Janeiro: LTC, 2012. v. 1 e 2.
- VOLLHARDT, K. Peter C.; SCHORE, Neil E. *Química Orgânica: Estrutura e Função*. 6. ed. Porto Alegre: Bookman, 2013.
"""

def checar_reais(texto):
    for i, linha in enumerate(texto.split('\n'), 1):
        if 'R$' in linha:
            return False, f"Linha {i}: Encontrado 'R$': {linha}"
    return True, "OK"

def checar_similaridade(questoes):
    textos = [q["enunciado"] for q in questoes]
    max_sim = 0.0
    par_max = ()
    for i in range(len(textos)):
        for j in range(i + 1, len(textos)):
            sim = SequenceMatcher(None, textos[i], textos[j]).ratio()
            if sim > max_sim:
                max_sim = sim
                par_max = (questoes[i]["id"], questoes[j]["id"], sim)
    return max_sim, par_max

def checar_prefixos(questoes):
    prefixos = []
    for q in questoes:
        palavras = q["enunciado"].strip().split()[:3]
        prefixo = " ".join(palavras).lower()
        prefixos.append(prefixo)
    contagem = Counter(prefixos)
    mais_comum = contagem.most_common(1)[0]
    return mais_comum

def formatar_questao(q):
    linhas = []
    linhas.append(f"<!-- id: {q['id']} | tipo: multipla-escolha | habilidade: {q['habilidade']} | dificuldade: {q['dificuldade']} | objeto: {q['objeto']} -->")
    linhas.append(f"### Questão {q['id'][1:]}")
    linhas.append("")
    linhas.append(q["enunciado"])
    linhas.append("")
    for alt in q["alternativas"]:
        linhas.append(alt)
    linhas.append("")
    linhas.append(f"**Gabarito:** {q['gabarito']}")
    linhas.append("")
    linhas.append(f"**Justificativa:** {q['explicacao']}")
    linhas.append("")
    return "\n".join(linhas)

def construir_documento():
    todas = QUESTOES_BASICAS + QUESTOES_INTERMEDIARIAS + QUESTOES_DIFICEIS
    assert len(todas) == 60, f"Esperado 60 questoes, obtido {len(todas)}"
    
    sim, par = checar_similaridade(todas)
    print(f"Similaridade máxima: {sim*100:.2f}% entre {par[0]} e {par[1]}")
    if sim >= 0.60:
        raise ValueError(f"Similaridade léxica muito alta: {sim*100:.2f}% entre {par[0]} e {par[1]}")
        
    prefixo, qtd = checar_prefixos(todas)
    print(f"Prefixo mais comum: '{prefixo}' ({qtd} ocorrências)")
    if qtd > 6:
        raise ValueError(f"Prefixo de 3 palavras excede 6: '{prefixo}' ({qtd}x)")
        
    for q in QUESTOES_DIFICEIS:
        if "- **Etapa 1:**" not in q["explicacao"] or "- **Etapa 2:**" not in q["explicacao"]:
            raise ValueError(f"Questão difícil {q['id']} sem scaffolding!")

    doc = []
    doc.append(FRONTMATTER.strip())
    doc.append("")
    doc.append("# Lista de Exercícios: Reações de Eliminação")
    doc.append("")
    
    doc.append("## Nível Básico")
    doc.append("")
    for q in QUESTOES_BASICAS:
        doc.append(formatar_questao(q))
        
    doc.append("## Nível Intermediário")
    doc.append("")
    for q in QUESTOES_INTERMEDIARIAS:
        doc.append(formatar_questao(q))
        
    doc.append("## Nível Difícil")
    doc.append("")
    for q in QUESTOES_DIFICEIS:
        doc.append(formatar_questao(q))
        
    doc.append(REFERENCIAS_ABNT.strip())
    doc.append("")
    
    conteudo = "\n".join(doc)
    
    ok, msg = checar_reais(conteudo)
    if not ok:
        raise ValueError(msg)
        
    return conteudo

def main():
    print("Iniciando pré-validação pedagógica e sistêmica...")
    conteudo = construir_documento()
    print("Pré-validação APROVADA com sucesso!")
    
    with open("temp_draft.md", "w", encoding="utf-8") as f:
        f.write(conteudo)
    print("Rascunho gravado em temp_draft.md. Chamando validador_educamob.py...")
    
    cmd = [sys.executable, "validador_educamob.py", "temp_draft.md", DESTINO_FINAL]
    print(f"Executando validador: {' '.join(cmd)}")
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    
    print(res.stdout)
    if res.stderr:
        print(res.stderr)
        
    if res.returncode != 0:
        print(f"[ERRO] Validador retornou código {res.returncode}")
        sys.exit(res.returncode)
        
    print(f"\nCapítulo 12 (3ª Série) homologado com sucesso em: {DESTINO_FINAL}\n")

if __name__ == "__main__":
    main()

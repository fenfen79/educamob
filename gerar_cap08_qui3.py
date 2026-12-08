# -*- coding: utf-8 -*-
"""
Script de geração e homologação da Lista de Exercícios:
Capítulo 08: Isomeria Plana (Química III - 3ª Série EM)
Objeto: Isomeria Plana: Cadeia, Posição, Metameria, Função e Tautomeria
Habilidades BNCC: EM13CNT101, EM13CNT302
"""

import sys
import subprocess
from difflib import SequenceMatcher

DEST_PATH = "content/medio/3-serie/quimica/cap-08-isomeria-plana/ebooks/isomeria-plana-exercicios.md"

FRONTMATTER = """---
série: "3ª Série"
disciplina: "Química"
objeto_de_conhecimento: "Isomeria Plana: Cadeia, Posição, Metameria, Função e Tautomeria"
ebook_fonte: "qui3-c08-obj1-isomeria-cadeia-posicao-metameria.md, qui3-c08-obj2-isomeria-funcao-tautomeria.md"
habilidades: ["EM13CNT101", "EM13CNT302"]
total_exercicios: 60
distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"
status_revisao: "pendente"
---

# Lista de Exercícios: Isomeria Plana
"""

questoes = [
    # =========================================================================
    # NÍVEL BÁSICO (q01 a q20)
    # =========================================================================
    {
        "id": "q01",
        "dificuldade": "basico",
        "habilidade": "EM13CNT101",
        "objeto": "Conceito de Isomeria",
        "enunciado": "O fenômeno químico da isomeria ocorre fundamentalmente quando duas ou mais substâncias distintas apresentam:",
        "alternativas": {
            "A": "A mesmíssima fórmula molecular, porém estruturas químicas e propriedades físico-químicas diferentes.",
            "B": "A mesma massa molecular com diferentes quantidades estequiométricas de elementos químicos.",
            "C": "Estruturas químicas idênticas com massas molares completamente diferentes.",
            "D": "Exclusivamente átomos de carbono e hidrogênio em proporções centesimais variáveis.",
            "E": "Propriedades físicas idênticas e fórmulas moleculares discrepantes."
        },
        "gabarito": "A",
        "explicacao": "Isômeros são compostos que possuem rigorosamente a mesma fórmula molecular (mesmo número e tipo de átomos), mas diferem na forma como os átomos se conectam ou se organizam no espaço, resultando em propriedades distintas."
    },
    {
        "id": "q02",
        "dificuldade": "basico",
        "habilidade": "EM13CNT101",
        "objeto": "Isomeria de Cadeia",
        "enunciado": "Os compostos butano ($\\text{CH}_3\\text{CH}_2\\text{CH}_2\\text{CH}_3$) e 2-metilpropano (isobutano, $\\text{CH}_3\\text{CH}(\\text{CH}_3)\\text{CH}_3$) compartilham a mesma fórmula molecular $\\text{C}_4\\text{H}_{10}$ e pertencem à função dos alcanos. O tipo de isomeria plana existente entre eles é denominado:",
        "alternativas": {
            "A": "Isomeria de cadeia (ou de núcleo).",
            "B": "Isomeria de função (funcional).",
            "C": "Isomeria de compensação (metameria).",
            "D": "Tautomeria dinâmica.",
            "E": "Isomeria de posição."
        },
        "gabarito": "A",
        "explicacao": "Ambos pertencem à mesma função orgânica (hidrocarbonetos alcanos), mas o butano possui cadeia carbônica linear (normal) enquanto o 2-metilpropano possui cadeia ramificada, caracterizando isomeria plana de cadeia."
    },
    {
        "id": "q03",
        "dificuldade": "basico",
        "habilidade": "EM13CNT101",
        "objeto": "Isomeria de Posição",
        "enunciado": "Considere o pentan-1-ol ($\\text{CH}_3\\text{CH}_2\\text{CH}_2\\text{CH}_2\\text{CH}_2\\text{OH}$) e o pentan-2-ol ($\\text{CH}_3\\text{CH}_2\\text{CH}_2\\text{CH}(\\text{OH})\\text{CH}_3$). Ambos possuem a fórmula molecular $\\text{C}_5\\text{H}_{12}\\text{O}$ e a mesma cadeia normal de 5 carbonos. Esses compostos constituem um par de isômeros de:",
        "alternativas": {
            "A": "Posição.",
            "B": "Cadeia.",
            "C": "Função.",
            "D": "Metameria.",
            "E": "Tautomeria."
        },
        "gabarito": "A",
        "explicacao": "Os dois compostos compartilham a mesma função orgânica (álcool) e o mesmo esqueleto carbônico linear, diferindo unicamente na localização do grupo funcional hidroxila na cadeia (carbono 1 vs carbono 2)."
    },
    {
        "id": "q04",
        "dificuldade": "basico",
        "habilidade": "EM13CNT101",
        "objeto": "Isomeria de Posição",
        "enunciado": "O but-1-eno ($\\text{CH}_2=\\text{CH}-\\text{CH}_2-\\text{CH}_3$) e o but-2-eno ($\\text{CH}_3-\\text{CH}=\\text{CH}-\\text{CH}_3$) apresentam a mesma fórmula molecular $\\text{C}_4\\text{H}_8$ e a mesma cadeia linear. Eles diferenciam-se pela:",
        "alternativas": {
            "A": "Posição da ligação dupla (insaturação) na cadeia principal.",
            "B": "Presença de ramificações alifáticas distintas.",
            "C": "Pertinência a famílias de funções orgânicas diferentes.",
            "D": "Quantidade de átomos de oxigênio incorporados.",
            "E": "Geometria do heteroátomo central."
        },
        "gabarito": "A",
        "explicacao": "A isomeria de posição ocorre quando compostos da mesma função química e com a mesma cadeia principal diferem na posição de uma insaturação, de um grupo funcional ou de um substituinte."
    },
    {
        "id": "q05",
        "dificuldade": "basico",
        "habilidade": "EM13CNT101",
        "objeto": "Metameria (Compensação)",
        "enunciado": "A metameria (ou isomeria de compensação) é uma modalidade especial de isomeria plana que ocorre tipicamente em cadeias heterogêneas. Ela se caracteriza pela diferença na:",
        "alternativas": {
            "A": "Posição do heteroátomo ao longo da cadeia carbônica.",
            "B": "Posição da insaturação entre carbonos terminais.",
            "C": "Função orgânica em virtude da migração de hidrogênio.",
            "D": "Quantidade de ramificações na cadeia aromática.",
            "E": "Estrutura tridimensional dos enantiômeros quirais."
        },
        "gabarito": "A",
        "explicacao": "Na metameria, os isômeros pertencem à mesma função química e possuem o mesmo heteroátomo (ex: oxigênio em éteres, nitrogênio em aminas secundárias, enxofre em tioéteres), mas o heteroátomo ocupa posições diferentes dividindo a cadeia de modo distinto."
    },
    {
        "id": "q06",
        "dificuldade": "basico",
        "habilidade": "EM13CNT101",
        "objeto": "Metameria",
        "enunciado": "O metoxipropano ($\\text{CH}_3-\\text{O}-\\text{CH}_2\\text{CH}_2\\text{CH}_3$) e o etoxietano (éter dietílico, $\\text{CH}_3\\text{CH}_2-\\text{O}-\\text{CH}_2\\text{CH}_3$) possuem a fórmula molecular $\\text{C}_4\\text{H}_{10}\\text{O}$. A relação isomérica plana existente entre essas duas substâncias é classificada como:",
        "alternativas": {
            "A": "Metameria (isomeria de compensação).",
            "B": "Isomeria de função.",
            "C": "Isomeria de cadeia.",
            "D": "Tautomeria.",
            "E": "Isomeria geométrica."
        },
        "gabarito": "A",
        "explicacao": "Ambos são éteres de fórmula $\\text{C}_4\\text{H}_{10}\\text{O}$. No primeiro, o heteroátomo oxigênio divide a cadeia em um grupo metil (1C) e um propil (3C); no segundo, divide em dois grupos etil (2C e 2C), configurando metameria."
    },
    {
        "id": "q07",
        "dificuldade": "basico",
        "habilidade": "EM13CNT302",
        "objeto": "Isomeria de Função",
        "enunciado": "O etanol ($\\text{CH}_3\\text{CH}_2\\text{OH}$) e o metoximetano (éter dimetílico, $\\text{CH}_3-\\text{O}-\\text{CH}_3$) compartilham rigorosamente a fórmula molecular $\\text{C}_2\\text{H}_6\\text{O}$. Como pertencem a classes funcionais diferentes (álcool e éter), constituem um exemplo clássico de isomeria de:",
        "alternativas": {
            "A": "Função (ou funcional).",
            "B": "Cadeia.",
            "C": "Posição.",
            "D": "Compensação.",
            "E": "Tautomeria."
        },
        "gabarito": "A",
        "explicacao": "Compostos que possuem a mesma fórmula molecular mas pertencem a famílias ou funções químicas orgânicas distintas são classificados como isômeros de função."
    },
    {
        "id": "q08",
        "dificuldade": "basico",
        "habilidade": "EM13CNT302",
        "objeto": "Isomeria de Função",
        "enunciado": "Qual dos seguintes pares de substâncias orgânicas representa um exemplo de isomeria de função?",
        "alternativas": {
            "A": "Propanal (aldeído) e propanona (cetona), ambos de fórmula $\\text{C}_3\\text{H}_6\\text{O}$.",
            "B": "Butan-1-ol e butan-2-ol, ambos de fórmula $\\text{C}_4\\text{H}_{10}\\text{O}$.",
            "C": "Pentano e 2-metilbutano, ambos de fórmula $\\text{C}_5\\text{H}_{12}$.",
            "D": "Etoxietano e metoxipropano, ambos de fórmula $\\text{C}_4\\text{H}_{10}\\text{O}$.",
            "E": "Pent-1-eno e pent-2-eno, ambos de fórmula $\\text{C}_5\\text{H}_{10}$."
        },
        "gabarito": "A",
        "explicacao": "Aldeídos e cetonas acíclicos saturados de mesma quantidade de carbonos compartilham a fórmula geral $\\text{C}_n\\text{H}_{2n}\\text{O}$ e constituem um par clássico de isômeros de função (como propanal e propanona, $\\text{C}_3\\text{H}_6\\text{O}$)."
    },
    {
        "id": "q09",
        "dificuldade": "basico",
        "habilidade": "EM13CNT302",
        "objeto": "Isomeria de Função",
        "enunciado": "Ácidos monocarboxílicos saturados e ésteres de cadeia aberta saturados que apresentam o mesmo número de átomos de carbono compartilham a fórmula geral $\\text{C}_n\\text{H}_{2n}\\text{O}_2$. Um exemplo representativo desse par de isômeros de função é constituído por:",
        "alternativas": {
            "A": "Ácido propanoico e etanoato de metila, ambos com fórmula $\\text{C}_3\\text{H}_6\\text{O}_2$.",
            "B": "Ácido etanoico e metanol em mistura equimolar.",
            "C": "Propanona e propan-1-ol com três carbonos cada.",
            "D": "Ácido butanoico e butan-1-ol saturados.",
            "E": "Metanoato de etila e acetona sob aquecimento."
        },
        "gabarito": "A",
        "explicacao": "O ácido propanoico ($\\text{CH}_3\\text{CH}_2\\text{COOH}$) é um ácido carboxílico e o etanoato de metila ($\\text{CH}_3\\text{COOCH}_3$) é um éster; ambos têm fórmula molecular $\\text{C}_3\\text{H}_6\\text{O}_2$, formando um par de isômeros de função."
    },
    {
        "id": "q10",
        "dificuldade": "basico",
        "habilidade": "EM13CNT302",
        "objeto": "Tautomeria",
        "enunciado": "A tautomeria (ou isomeria dinâmica) é um tipo especial de isomeria de função na qual os isômeros coexistem em solução sob equilíbrio químico dinâmico. O equilíbrio tautomérico mais comum e amplamente estudado em química orgânica é o equilíbrio:",
        "alternativas": {
            "A": "Ceto-enólico (entre uma cetona ou aldeído e seu respectivo enol).",
            "B": "Ácido-éster (entre um ácido carboxílico e um éster aromático).",
            "C": "Alcano-alceno (entre um hidrocarboneto saturado e um insaturado).",
            "D": "Álcool-éter (entre álcoois primários e éteres simétricos).",
            "E": "Amina-amida (entre aminas aromáticas e amidas alifáticas)."
        },
        "gabarito": "A",
        "explicacao": "No equilíbrio ceto-enólico, um átomo de hidrogênio e uma ligação dupla migram dinamicamente entre o carbono alfa e o oxigênio carbonílico, estabelecendo um equilíbrio dinâmico entre o composto carbonílico (forma ceto) e o enol correspondente."
    },
    {
        "id": "q11",
        "dificuldade": "basico",
        "habilidade": "EM13CNT101",
        "objeto": "Isomeria de Cadeia",
        "enunciado": "O propeno ($\\text{CH}_2=\\text{CH}-\\text{CH}_3$) e o ciclopropano apresentam ambos a mesma fórmula molecular $\\text{C}_3\\text{H}_6$. Como o propeno tem cadeia aberta (acíclica) e o ciclopropano tem cadeia fechada (cíclica), a relação isomérica entre eles é classificada como:",
        "alternativas": {
            "A": "Isomeria de cadeia.",
            "B": "Isomeria de posição.",
            "C": "Metameria.",
            "D": "Tautomeria.",
            "E": "Isomeria óptica."
        },
        "gabarito": "A",
        "explicacao": "Ambos são hidrocarbonetos (mesma função), mas diferem na natureza de sua cadeia (aberta insaturada vs fechada saturada). Diferenças entre cadeias abertas e fechadas, lineares e ramificadas, ou homogêneas e heterogêneas constituem isomeria de cadeia."
    },
    {
        "id": "q12",
        "dificuldade": "basico",
        "habilidade": "EM13CNT101",
        "objeto": "Isomeria Plana",
        "enunciado": "Qual dos seguintes hidrocarbonetos NÃO possui nenhum isômero de cadeia ou de posição plano?",
        "alternativas": {
            "A": "Propano ($\\text{C}_3\\text{H}_8$).",
            "B": "Butano ($\\text{C}_4\\text{H}_{10}$).",
            "C": "Pentano ($\\text{C}_5\\text{H}_{12}$).",
            "D": "Hexano ($\\text{C}_6\\text{H}_{14}$).",
            "E": "But-1-eno ($\\text{C}_4\\text{H}_8$)."
        },
        "gabarito": "A",
        "explicacao": "Para alcanos, o número mínimo de carbonos necessário para manifestar isomeria de cadeia é 4 (o butano possui o isobutano). O metano ($\\text{CH}_4$), o etano ($\\text{C}_2\\text{H}_6$) e o propano ($\\text{C}_3\\text{H}_8$) não possuem isômeros."
    },
    {
        "id": "q13",
        "dificuldade": "basico",
        "habilidade": "EM13CNT302",
        "objeto": "Tautomeria",
        "enunciado": "Na tautomeria ceto-enólica do etanal (acetaldeído, $\\text{CH}_3\\text{CHO}$), o composto encontra-se em equilíbrio dinâmico com o seu tautômero enólico, cuja estrutura química é o:",
        "alternativas": {
            "A": "Etenol ($\\text{CH}_2=\\text{CH}-\\text{OH}$).",
            "B": "Etanol ($\\text{CH}_3\\text{CH}_2\\text{OH}$).",
            "C": "Ácido etanoico ($\\text{CH}_3\\text{COOH}$).",
            "D": "Metoximetano ($\\text{CH}_3-\\text{O}-\\text{CH}_3$).",
            "E": "Etino ($\\text{HC}\\equiv\\text{CH}$)."
        },
        "gabarito": "A",
        "explicacao": "A migração do próton do carbono vizinho para o oxigênio da carbonila, acompanhada do deslocamento da dupla ligação, converte o etanal ($\text{CH}_3-\text{CH}=\text{O}$) no enol etenol ($\text{CH}_2=\text{CH}-\text{OH}$)."
    },
    {
        "id": "q14",
        "dificuldade": "basico",
        "habilidade": "EM13CNT101",
        "objeto": "Isomeria de Posição",
        "enunciado": "O 1,2-dimetilbenzeno (*orto*-xileno), o 1,3-dimetilbenzeno (*meta*-xileno) e o 1,4-dimetilbenzeno (*para*-xileno) compartilham a mesma fórmula molecular $\\text{C}_8\\text{H}_{10}$. Esses três hidrocarbonetos aromáticos são classificados como isômeros de:",
        "alternativas": {
            "A": "Posição.",
            "B": "Cadeia.",
            "C": "Função.",
            "D": "Compensação.",
            "E": "Tautomeria."
        },
        "gabarito": "A",
        "explicacao": "Os três xilenos possuem o mesmo anel aromático e as mesmas duas ramificações metila, diferindo exclusivamente pela posição relativa dos substituintes no anel benzênico (posições 1,2; 1,3 e 1,4), constituindo isômeros de posição."
    },
    {
        "id": "q15",
        "dificuldade": "basico",
        "habilidade": "EM13CNT302",
        "objeto": "Isomeria de Função",
        "enunciado": "O ciclo-hexanol ($\\text{C}_6\\text{H}_{11}\\text{OH}$) e o hexan-2-ona ($\\text{C}_6\\text{H}_{12}\\text{O}$) não são isômeros porque apresentam:",
        "alternativas": {
            "A": "Fórmulas moleculares diferentes, uma vez que o ciclo-hexanol possui 12 hidrogênios e o hexan-2-ona também possui 12, mas um cicloalcanol possui fórmula molecular idêntica a uma cetona apenas se ambos tiverem a mesma saturação equivalente.",
            "B": "Massas atômicas distintas para os átomos de oxigênio de suas carbonilas.",
            "C": "Propriedades físicas rigorosamente idênticas à pressão ambiente.",
            "D": "Incompatibilidade mecânica que impede a comparação estrutural.",
            "E": "Comportamentos iônicos que anulam a definição de isomeria plana."
        },
        "gabarito": "A",
        "explicacao": "O ciclo-hexanol possui fórmula molecular $\\text{C}_6\\text{H}_{12}\\text{O}$ (um anel conta como 1 grau de insaturação). O hexan-2-ona possui fórmula $\\text{C}_6\\text{H}_{12}\\text{O}$ (uma carbonila conta como 1 insaturação). Ambos têm a MESMA fórmula molecular ($\text{C}_6\text{H}_{12}\text{O}$) e pertencem a funções diferentes (álcool cíclico e cetona alifática), constituindo isômeros de função."
    },
    {
        "id": "q16",
        "dificuldade": "basico",
        "habilidade": "EM13CNT101",
        "objeto": "Isomeria Plana",
        "enunciado": "O número total de isômeros de cadeia alcanos acíclicos com fórmula molecular $\\text{C}_4\\text{H}_{10}$ é igual a:",
        "alternativas": {
            "A": "2 isômeros (butano e 2-metilpropano).",
            "B": "3 isômeros.",
            "C": "4 isômeros.",
            "D": "5 isômeros.",
            "E": "1 único composto."
        },
        "gabarito": "A",
        "explicacao": "Existem exatamente dois alcanos estruturalmente distintos com a fórmula molecular $\\text{C}_4\\text{H}_{10}$: o n-butano (linear) e o 2-metilpropano (isobutano, ramificado)."
    },
    {
        "id": "q17",
        "dificuldade": "basico",
        "habilidade": "EM13CNT101",
        "objeto": "Metameria em Aminas",
        "enunciado": "A dipropilamina ($\\text{CH}_3\\text{CH}_2\\text{CH}_2-\\text{NH}-\\text{CH}_2\\text{CH}_2\\text{CH}_3$) e a butiletilamina ($\\text{CH}_3\\text{CH}_2\\text{CH}_2\\text{CH}_2-\\text{NH}-\\text{CH}_2\\text{CH}_3$) possuem fórmula $\\text{C}_6\\text{H}_{15}\\text{N}$. A relação isomérica entre essas aminas secundárias é de:",
        "alternativas": {
            "A": "Metameria (isomeria de compensação).",
            "B": "Isomeria de cadeia.",
            "C": "Isomeria de função.",
            "D": "Tautomeria amínica.",
            "E": "Isomeria óptica pura."
        },
        "gabarito": "A",
        "explicacao": "Ambas são aminas secundárias com o heteroátomo nitrogênio dividindo a cadeia carbônica: em dois grupos propil (3C e 3C) na dipropilamina, e em um grupo butil e um etil (4C e 2C) na butiletilamina, caracterizando metameria."
    },
    {
        "id": "q18",
        "dificuldade": "basico",
        "habilidade": "EM13CNT302",
        "objeto": "Isomeria de Função",
        "enunciado": "Compostos aromáticos de fórmula molecular $\\text{C}_7\\text{H}_8\\text{O}$ podem pertencer a diferentes classes funcionais. Dentre eles, o álcool benzílico ($\\text{C}_6\\text{H}_5\\text{CH}_2\\text{OH}$) e o metoxibenzeno (anisole, $\\text{C}_6\\text{H}_5-\\text{O}-\\text{CH}_3$) exemplificam isomeria de:",
        "alternativas": {
            "A": "Função (álcool aromático e éter aromático).",
            "B": "Posição no anel benzênico.",
            "C": "Compensação de oxigênio terminal.",
            "D": "Tautomeria em equilíbrio dinâmico.",
            "E": "Cadeia entre hidrocarbonetos saturados."
        },
        "gabarito": "A",
        "explicacao": "O álcool benzílico contém a função álcool ($- \\text{OH}$ em carbono alifático saturado) e o metoxibenzeno contém a função éter ($- \\text{O}-$ heteroátomo); ambos compartilham a fórmula $\\text{C}_7\\text{H}_8\\text{O}$, constituindo isômeros funcionais."
    },
    {
        "id": "q19",
        "dificuldade": "basico",
        "habilidade": "EM13CNT101",
        "objeto": "Isomeria de Posição",
        "enunciado": "A diferença essencial entre um par de isômeros de cadeia e um par de isômeros de posição reside no fato de que:",
        "alternativas": {
            "A": "Nos isômeros de posição o esqueleto carbônico básico permanece inalterado, enquanto nos isômeros de cadeia a própria arquitetura do esqueleto carbônico é modificada.",
            "B": "Os isômeros de posição apresentam funções químicas distintas.",
            "C": "Os isômeros de cadeia não possuem a mesma fórmula molecular.",
            "D": "A isomeria de posição ocorre apenas em compostos inorgânicos gasosos.",
            "E": "A isomeria de cadeia exige obrigatoriamente a presença de um heteroátomo."
        },
        "gabarito": "A",
        "explicacao": "Na isomeria de cadeia, a estrutura da cadeia varia (aberta vs fechada, linear vs ramificada). Na isomeria de posição, a cadeia principal é mantida idêntica, mudando apenas onde se localiza o grupo funcional, substituinte ou insaturação."
    },
    {
        "id": "q20",
        "dificuldade": "basico",
        "habilidade": "EM13CNT302",
        "objeto": "Tautomeria",
        "enunciado": "O ácido cianídrico ($\\text{H}-\\text{C}\\equiv\\text{N}$) coexiste em solução com traços de ácido isocianídrico ($\\text{H}-\\text{N}\\equiv\\text{C}$). Esse tipo especial de equilíbrio tautomérico é frequentemente denominado tautomeria:",
        "alternativas": {
            "A": "Cianídrica (ou ciano-isociano).",
            "B": "Ceto-enólica.",
            "C": "Aldo-enólica.",
            "D": "Amida-imida.",
            "E": "Nitro-acinitro."
        },
        "gabarito": "A",
        "explicacao": "O equilíbrio dinâmico entre nitrila/cianeto e isonitrila/isocianeto decorre da migração do hidrogênio entre o carbono e o nitrogênio, caracterizando a tautomeria cianídrica."
    },

    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (q21 a q40)
    # =========================================================================
    {
        "id": "q21",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT101",
        "objeto": "Contagem de Isômeros de Alcanos",
        "enunciado": "Para a fórmula molecular $\\text{C}_5\\text{H}_{12}$, quantos isômeros planos de cadeia (alcanos acíclicos) distintos existem na química orgânica?",
        "alternativas": {
            "A": "Exatamente 3 isômeros: pentano, 2-metilbutano e 2,2-dimetilpropano.",
            "B": "Exatamente 2 isômeros: n-pentano e isopentano.",
            "C": "Exatamente 4 isômeros estruturais.",
            "D": "Exatamente 5 isômeros constitucionais.",
            "E": "Exatamente 6 isômeros acíclicos."
        },
        "gabarito": "A",
        "explicacao": "Os três isômeros de cadeia do pentano ($\text{C}_5\text{H}_{12}$) são: 1) pentano (cadeia normal); 2) 2-metilbutano ou isopentano (uma ramificação); 3) 2,2-dimetilpropano ou neopentano (duas ramificações no carbono central)."
    },
    {
        "id": "q22",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT302",
        "objeto": "Propriedades Físicas de Isômeros de Função",
        "enunciado": "Considere o ácido propanoico ($\\text{CH}_3\\text{CH}_2\\text{COOH}$) e o acetato de metila ($\\text{CH}_3\\text{COOCH}_3$), ambos com fórmula molecular $\\text{C}_3\\text{H}_6\\text{O}_2$. À pressão ambiente de 1 atm, o ácido propanoico ferve a $141^\\circ\\text{C}$ e é totalmente miscível em água, enquanto o acetato de metila ferve a $57^\\circ\\text{C}$ e tem solubilidade limitada em água. Essa disparidade marcante de propriedades físicas é explicada pelo fato de que:",
        "alternativas": {
            "A": "O ácido propanoico forma dímeros unidos por fortes ligações de hidrogênio intermoleculares, enquanto o éster interage apenas por forças dipolo-dipolo moderadas e não doa ligações de hidrogênio.",
            "B": "O acetato de metila possui menor massa molecular do que o ácido propanoico.",
            "C": "O ácido propanoico é uma substância iônica e o éster é puramente covalente apolar.",
            "D": "O oxigênio do éster repele as moléculas de água por ressonância desfavorável.",
            "E": "O éster decompõe-se espontaneamente na fase vapor antes de entrar em ebulição."
        },
        "gabarito": "A",
        "explicacao": "O ácido carboxílico possui a hidroxila carboxílica ($- \\text{O}-\\text{H}$), permitindo a formação de fortes ligações de hidrogênio e dímeros associados de elevado ponto de ebulição ($141^\\circ\\text{C}$). O éster não possui hidrogênio ligado a oxigênio, sendo incapaz de formar pontes de hidrogênio entre si, resultando em volatilidade muito superior ($57^\\circ\\text{C}$)."
    },
    {
        "id": "q23",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT101",
        "objeto": "Isomeria Plana em Cicloalcanos e Alcenos",
        "enunciado": "Considere a fórmula molecular $\\text{C}_4\\text{H}_8$. Dentre as opções a seguir, assinale o conjunto que contém exclusivamente isômeros planos dessa mesma fórmula molecular:",
        "alternativas": {
            "A": "But-1-eno, but-2-eno, 2-metilpropeno, ciclobutano e metilciclopropano.",
            "B": "Butano, ciclobutano, 2-metilpropano e ciclobuteno.",
            "C": "But-1-ino, but-2-ino, buta-1,3-dieno e ciclobutano.",
            "D": "Butan-1-ol, butan-2-ol, dietiléter e ciclobutano.",
            "E": "Ciclobutano, metilciclopropano, butano e 2-metilbutano."
        },
        "gabarito": "A",
        "explicacao": "A fórmula $\\text{C}_4\\text{H}_8$ possui 1 grau de insaturação ($2n+2 - 8 = 2$ hidrogênios a menos, ou seja, 1 dupla ou 1 anel). Os alcenos correspondentes são but-1-eno, but-2-eno e 2-metilpropeno. Os cicloalcanos são ciclobutano e metilciclopropano. Todos esses 5 compostos possuem a fórmula $\\text{C}_4\\text{H}_8$."
    },
    {
        "id": "q24",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT101",
        "objeto": "Isomeria de Posição em Haletos",
        "enunciado": "Quantos isômeros de posição distintos existem para os diclorobenzenos (compostos derivados do benzeno com dois átomos de cloro como substituintes no anel aromático)?",
        "alternativas": {
            "A": "Exatamente 3 isômeros: 1,2-diclorobenzeno (orto), 1,3-diclorobenzeno (meta) e 1,4-diclorobenzeno (para).",
            "B": "Apenas 2 isômeros constitucionais.",
            "C": "Exatamente 4 isômeros planares.",
            "D": "Exatamente 5 isômeros geométricos.",
            "E": "Exatamente 6 isômeros aromáticos."
        },
        "gabarito": "A",
        "explicacao": "No anel benzênico dissubstituído simétrico, existem apenas 3 posições relativas possíveis: orto (1,2), meta (1,3) e para (1,4). Posições como 1,5 e 1,6 são identicamente equivalentes a 1,3 e 1,2 pela simetria do anel."
    },
    {
        "id": "q25",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT302",
        "objeto": "Tautomeria e Fatores de Estabilidade",
        "enunciado": "No equilíbrio tautomérico ceto-enólico de aldeídos e cetonas alifáticas simples (como a propanona e o etanal), a espécie predominante no equilíbrio termodinâmico em temperatura ambiente é amplamente a forma:",
        "alternativas": {
            "A": "Cetônica/carbonílica (mais de 99%), porque a energia de ligação da carbonila $\\text{C}=\\text{O}$ é consideravelmente maior e mais estável que a da ligação dupla $\\text{C}=\\text{C}$ associada à hidroxila do enol.",
            "B": "Enólica (mais de 99%), devido à menor reatividade dos álcoois insaturados.",
            "C": "Enólica, pois as ligações de hidrogênio com o solvente forçam a quebra da carbonila.",
            "D": "Ambas coexistem em proporção estritamente equimolar de 50% e 50%.",
            "E": "Carboxílica, por conversão oxidativa instantânea no ar."
        },
        "gabarito": "A",
        "explicacao": "A ligação dupla carbono-oxigênio ($\text{C}=\text{O}$) possui energia de ligação de cerca de $745\\text{ kJ/mol}$, sendo termodinamicamente muito mais favorável que o conjunto de ligações $\\text{C}=\\text{C}$ ($610\\text{ kJ/mol}$) e $\\text{O}-\\text{H}$ do enol. Em compostos monocarbonílicos simples, a forma ceto predomina com mais de $99,9\\%$ de abundância."
    },
    {
        "id": "q26",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT101",
        "objeto": "Isômeros Constitucionais de Álcoois e Éteres",
        "enunciado": "Investigando a composição química estequiométrica representada por $\\text{C}_3\\text{H}_8\\text{O}$, um pesquisador avalia os arranjos estruturais planares possíveis tanto para álcoois quanto para éteres. O número total de estruturas constitucionais distintas que satisfazem a essa composição é igual a:",
        "alternativas": {
            "A": "3 isômeros: propan-1-ol, propan-2-ol e metoxietano.",
            "B": "2 isômeros alcoólicos apenas.",
            "C": "4 isômeros funcionais.",
            "D": "5 isômeros de cadeia.",
            "E": "6 isômeros de compensação."
        },
        "gabarito": "A",
        "explicacao": "Com fórmula $\\text{C}_3\\text{H}_8\\text{O}$ saturada: temos 2 álcoois isômeros de posição (propan-1-ol e propan-2-ol) e 1 éter isômero de função (metoxietano ou metil-etil-éter). O total de isômeros planos é exatamente 3."
    },
    {
        "id": "q27",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT302",
        "objeto": "Isomeria de Função em Nitrocompostos",
        "enunciado": "O nitroetano ($\\text{CH}_3\\text{CH}_2-\\text{NO}_2$) e o nitrito de etila ($\\text{CH}_3\\text{CH}_2-\\text{O}-\\text{N}=\\text{O}$) compartilham a fórmula molecular $\\text{C}_2\\text{H}_5\\text{NO}_2$. A relação isomérica entre essas substâncias é de:",
        "alternativas": {
            "A": "Isomeria de função, pois no nitrocomposto o carbono se liga diretamente ao nitrogênio ($\text{C}-\text{N}$), enquanto no éster de nitrito o carbono se liga ao oxigênio ($\text{C}-\text{O}-\text{N}$).",
            "B": "Isomeria de posição da ligação dupla do nitrogênio.",
            "C": "Metameria clássica de cadeias homogêneas.",
            "D": "Tautomeria em equilíbrio ultrarrápido com formação de amida.",
            "E": "Isomeria óptica de enantiômeros dextrógiros."
        },
        "gabarito": "A",
        "explicacao": "No nitroetano, temos a função nitrocomposto com ligação direta carbono-nitrogênio ($\text{C}-\text{NO}_2$). No nitrito de etila, temos a função éster inorgânico (nitrito de alquila) com ligação $\text{C}-\text{O}-\text{NO}$. Tratando-se de funções químicas completamente distintas com a mesma fórmula molecular, configuram isomeria de função."
    },
    {
        "id": "q28",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT101",
        "objeto": "Metameria vs Isomeria de Posição",
        "enunciado": "Muitos estudantes confundem metameria com isomeria de posição. Assinale a alternativa que apresenta um critério correto e rigoroso para distinguir essas duas formas de isomeria:",
        "alternativas": {
            "A": "Na metameria a mudança de posição ocorre obrigatoriamente sobre um heteroátomo (átomo diferente de carbono situado entre átomos de carbono), enquanto na isomeria de posição a mudança ocorre em grupos substituintes, insaturações ou grupos funcionais terminais/pendentes.",
            "B": "A metameria ocorre somente em hidrocarbonetos saturados e a isomeria de posição em compostos aromáticos.",
            "C": "A isomeria de posição exige que os compostos pertençam a funções orgânicas diferentes.",
            "D": "A metameria só ocorre entre compostos que apresentem propriedades biológicas venenosas.",
            "E": "Não há nenhuma diferença teórica ou prática, sendo termos sinônimos exatos."
        },
        "gabarito": "A",
        "explicacao": "A metameria (compensação) é definida estritamente pelo deslocamento de um heteroátomo no meio da cadeia carbônica (como o oxigênio em éteres ou nitrogênio em aminas secundárias). Se a mudança de localização não envolve o heteroátomo dividindo a cadeia (mas sim um radical, hidroxila ou dupla ligação), trata-se de isomeria de posição."
    },
    {
        "id": "q29",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT302",
        "objeto": "Tautomeria Imida-Ácido Imídico e Bases Nitrogenadas",
        "enunciado": "A tautomeria desempenha papel biológico crítico nas mutações espontâneas do DNA durante a replicação celular. As bases púricas e pirimídicas (como timina e guanina) existem preferencialmente na forma ceto/lactama, mas podem raramente transitar para a forma enol/lactima. Quando a timina adota a sua forma tautomérica enólica rara, ela passa a emparelhar-se erroneamente com a:",
        "alternativas": {
            "A": "Guanina, induzindo uma mutação de transição no código genético.",
            "B": "Adenina, com três ligações covalentes permanentes.",
            "C": "Molécula de uracila por hidrólise catalítica.",
            "D": "Ribose livre no citoplasma celular.",
            "E": "Citosina, formando um dímero cristalino insolúvel."
        },
        "gabarito": "A",
        "explicacao": "Na forma ceto comum, a timina pareia exclusivamente com a adenina ($A-T$). Na forma tautomérica enólica rara, a nova distribuição de doadores e aceptores de pontes de hidrogênio da timina mimetiza a citosina, permitindo o pareamento anômalo com a guanina ($T_{\\text{enol}}-G$), o que resulta em mutação pontual na fita duplicada de DNA."
    },
    {
        "id": "q30",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT101",
        "objeto": "Isomeria Plana em Aminas",
        "enunciado": "Para a fórmula molecular $\\text{C}_3\\text{H}_9\\text{N}$, é possível formular aminas primárias, secundárias e terciárias. Assinale a alternativa que correlaciona corretamente os isômeros constitucionais dessa fórmula:",
        "alternativas": {
            "A": "Duas aminas primárias (propan-1-amina e propan-2-amina), uma secundária (etilmetilamina) e uma terciária (trimetilamina).",
            "B": "Apenas uma amina primária e três aminas terciárias aromáticas.",
            "C": "Quatro aminas secundárias cíclicas simétricas.",
            "D": "Três aminas terciárias e nenhuma primária.",
            "E": "Duas aminas secundárias e duas amidas alifáticas."
        },
        "gabarito": "A",
        "explicacao": "Com fórmula $\\text{C}_3\\text{H}_9\\text{N}$: primárias = propan-1-amina e propan-2-amina (isômeros de posição); secundária = etilmetilamina (isômero de compensação/metâmero); terciária = trimetilamina. Total de 4 isômeros planos."
    },
    {
        "id": "q31",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT302",
        "objeto": "Isomeria de Função em Compostos Fenólicos",
        "enunciado": "Considere as substâncias de fórmula molecular $\\text{C}_7\\text{H}_8\\text{O}$: o *orto*-cresol (2-metilfenol), o álcool benzílico e o metoxibenzeno (anisole). Em relação à acidez e à reatividade química frente a uma base forte como o hidróxido de sódio aquoso ($\\text{NaOH}$), observa-se que:",
        "alternativas": {
            "A": "O *orto*-cresol reage com o $\\text{NaOH}$ formando sal de fenolato solúvel devido ao caráter ácido do fenol, enquanto o álcool benzílico e o anisole não reagem com bases fortes diluídas.",
            "B": "O anisole reage vigorosamente com liberação de gás hidrogênio inflamável.",
            "C": "O álcool benzílico neutraliza a base formando sal de carboxilato.",
            "D": "Todos os três compostos reagem de forma idêntica por possuírem anel benzênico.",
            "E": "Nenhum composto orgânico que contenha oxigênio reage com hidróxido de sódio."
        },
        "gabarito": "A",
        "explicacao": "Fenóis (como o cresol) possuem hidrogênio suficientemente ácido ($pKa \\approx 10$) para reagir com bases fortes como $\\text{NaOH}$ gerando fenolatos solúveis. Álcoois comuns (como o álcool benzílico, $pKa \\approx 16$) e éteres (como o anisole) não reagem com soluções aquosas de $\\text{NaOH}$, ilustrando como isômeros de função exibem reatividades químicas contrastantes."
    },
    {
        "id": "q32",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT101",
        "objeto": "Alcenos e Cicloalcanos Isômeros",
        "enunciado": "O ciclo-hexano e o hex-1-eno são isômeros de fórmula molecular $\\text{C}_6\\text{H}_{12}$. Em um teste laboratorial clássico com água de bromo (solução castanho-avermelhada de $\\text{Br}_2$ em tetracloreto de carbono) no escuro, observa-se que:",
        "alternativas": {
            "A": "O hex-1-eno descolore rapidamente a solução pela reação de adição eletrofílica à ligação dupla, enquanto o ciclo-hexano não reage no escuro mantendo a cor avermelhada.",
            "B": "O ciclo-hexano descolore a solução liberando gás bromídrico vigoroso.",
            "C": "Ambos os compostos descolorem instantaneamente o bromo por substituição aromática.",
            "D": "Nenhum dos dois reage por serem hidrocarbonetos puramente apolares.",
            "E": "O hex-1-eno quebra sua cadeia liberando seis moléculas de monóxido de carbono."
        },
        "gabarito": "A",
        "explicacao": "Alcenos realizam prontamente reação de adição eletrofílica com bromo ($\text{Br}_2$) sem necessidade de catalisador ou luz, descolorindo a solução. Cicloalcanos saturados de anel estável (como o ciclo-hexano) não sofrem adição nem reagem com halogênios no escuro, permitindo diferenciar quimicamente esses isômeros de cadeia."
    },
    {
        "id": "q33",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT302",
        "objeto": "Tautomeria em Compostos Dicarbonílicos",
        "enunciado": "A pentano-2,4-diona (acetilacetona) é um composto dicarbonílico que apresenta elevado percentual de sua forma enólica em equilíbrio termodinâmico (mais de 75% no líquido puro). Ao reagir com íons férricos ($\\text{Fe}^{3+}$), a solução desenvolve coloração avermelhada intensa característica. Esse teste analítico evidencia a presença da forma:",
        "alternativas": {
            "A": "Enólica, que se comporta de maneira análoga a um fenol quelando o íon metálico em um complexo estável.",
            "B": "Cetônica pura, por quebra de ligações pi em meio alcalino.",
            "C": "Carboxílica, gerada por oxidação com oxigênio do ar.",
            "D": "Éster de nitrato, precipitada no fundo do tubo.",
            "E": "Alcano linear, por evaporação seletiva de oxigênio."
        },
        "gabarito": "A",
        "explicacao": "Enóis possuem a hidroxila conectada a um carbono insaturado ($-\\text{C}(\\text{OH})=\\text{C}-$), exibindo comportamento químico semelhante ao dos fenóis frente a soluções de cloreto férrico ($\text{FeCl}_3$), formando complexos quelatos coloridos intensos."
    },
    {
        "id": "q34",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT101",
        "objeto": "Isomeria Plana em Ácidos e Ésteres",
        "enunciado": "Quantos ésteres isômeros constitucionais distintos podem ser formados com a fórmula molecular $\\text{C}_3\\text{H}_6\\text{O}_2$?",
        "alternativas": {
            "A": "Exatamente 2 ésteres: metanoato de etila e etanoato de metila.",
            "B": "Apenas 1 éster simples.",
            "C": "Exatamente 3 ésteres alifáticos.",
            "D": "Exatamente 4 ésteres conjugados.",
            "E": "Nenhum, pois essa fórmula pertence apenas a ácidos carboxílicos."
        },
        "gabarito": "A",
        "explicacao": "Para $\\text{C}_3\\text{H}_6\\text{O}_2$, além do ácido propanoico, os ésteres possíveis são: 1) metanoato de etila (formiato de etila, $\\text{HCOOCH}_2\\text{CH}_3$); 2) etanoato de metila (acetato de metila, $\\text{CH}_3\\text{COOCH}_3$). Portanto, existem exatamente 2 ésteres."
    },
    {
        "id": "q35",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT302",
        "objeto": "Isomeria de Função entre Enóis, Cetonas e Aldeídos",
        "enunciado": "A substância prop-2-en-1-ol (álcool alílico, $\\text{CH}_2=\\text{CH}-\\text{CH}_2\\text{OH}$) possui fórmula molecular $\\text{C}_3\\text{H}_6\\text{O}$. Ela é um isômero de função da propanona (acetona) e do propanal. Por que o álcool alílico NÃO está em equilíbrio tautomérico com a propanona?",
        "alternativas": {
            "A": "Porque a hidroxila do álcool alílico está ligada a um carbono saturado sp3 e não ao carbono da dupla ligação sp2, de modo que não é um enol autêntico.",
            "B": "Porque o álcool alílico não possui átomos de hidrogênio em sua estrutura.",
            "C": "Porque a propanona é uma espécie gasosa à temperatura ambiente.",
            "D": "Porque o oxigênio do álcool alílico encontra-se na forma de ânion livre.",
            "E": "Porque a reação de tautomeria só pode ocorrer entre compostos de quatro carbonos."
        },
        "gabarito": "A",
        "explicacao": "Um enol autêntico requer a hidroxila conectada diretamente a um carbono com ligação dupla ($\text{C}=\text{C}-\text{OH}$). No álcool alílico, a hidroxila está ligada a um carbono saturado ($sp^3$) vizinho da dupla ($\text{CH}_2=\text{CH}-\text{CH}_2-\text{OH}$); portanto, trata-se de um álcool insaturado estável, e não de um tautômero em equilíbrio espontâneo."
    },
    {
        "id": "q36",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT101",
        "objeto": "Isomeria de Cadeia em Ciclos",
        "enunciado": "Considere os cicloalcanos de fórmula molecular $\\text{C}_5\\text{H}_{10}$. Dentre eles, o ciclopentano, o metilciclobutano e o 1,2-dimetilciclopropano constituem exemplos de isômeros de:",
        "alternativas": {
            "A": "Cadeia (tamanhos de anel diferentes de 5, 4 e 3 membros).",
            "B": "Função química.",
            "C": "Compensação de heteroátomo.",
            "D": "Tautomeria de anel.",
            "E": "Isomeria geométrica pura."
        },
        "gabarito": "A",
        "explicacao": "Todos pertencem à mesma função orgânica (cicloalcanos), mas o tamanho do anel carbônico varia de 5 para 4 e para 3 membros (com diferentes ramificações), caracterizando isomeria de cadeia."
    },
    {
        "id": "q37",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT302",
        "objeto": "Tautomeria Amida-Ácido Imídico",
        "enunciado": "A etanamida ($\text{CH}_3\text{CONH}_2$) pode coexistir em solução com pequenas frações de sua forma tautomérica imídica (ácido etanimídico, $\text{CH}_3\text{C}(\text{OH})=\text{NH}$). Nesse equilíbrio tautomérico, a migração do átomo de hidrogênio ocorre entre:",
        "alternativas": {
            "A": "O átomo de nitrogênio e o oxigênio da carbonila com deslocamento concomitante da ligação pi.",
            "B": "O carbono da metila e o nitrogênio sem alteração de elétrons pi.",
            "C": "Dois átomos de hidrogênio gasosos que se fundem na solução.",
            "D": "O oxigênio e a água do solvente em reação irreversível.",
            "E": "O núcleo de carbono e os elétrons livres de halogênios."
        },
        "gabarito": "A",
        "explicacao": "Na tautomeria amida-ácido imídico, o próton migra do nitrogênio amídico para o oxigênio carbonílico, enquanto o par de elétrons $\\pi$ migra da carbonila ($\\text{C}=\\text{O}$) para formar a ligação dupla carbono-nitrogênio ($\\text{C}=\\text{N}$), gerando $\\text{R}-\\text{C}(\\text{OH})=\\text{NH}$."
    },
    {
        "id": "q38",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT101",
        "objeto": "Isomeria de Posição em Alcinos",
        "enunciado": "O but-1-ino e o but-2-ino possuem a fórmula molecular $\\text{C}_4\\text{H}_6$. Ao reagir com sódio metálico ou com amideto de sódio ($\\text{NaNH}_2$), apenas o but-1-ino desprende gás hidrogênio ($\\text{H}_2$). Essa distinção de reatividade entre os dois isômeros de posição deve-se ao fato de que:",
        "alternativas": {
            "A": "O but-1-ino é um alcino terminal contendo um hidrogênio ligado a um carbono sp com acentuado caráter ácido, o qual inexiste no but-2-ino.",
            "B": "O but-2-ino possui cadeia ramificada que impede o ataque do sódio.",
            "C": "O but-1-ino é uma amina terciária que reage por neutralização.",
            "D": "O but-2-ino se decompõe em metano antes de entrar em contato com a base.",
            "E": "O sódio ataca exclusivamente alcinos que contenham anéis benzênicos."
        },
        "gabarito": "A",
        "explicacao": "Alcinos verdadeiros ou terminais (como o but-1-ino, $\\text{H}-\\text{C}\\equiv\\text{C}-\\text{CH}_2\\text{CH}_3$) possuem o hidrogênio acetilênico ligado a carbono sp ($50\\%$ caráter s), conferindo-lhe acidez suficiente ($pKa \\approx 25$) para reagir com bases muito fortes liberando hidrogênio. Alcinos internos (como o but-2-ino) não possuem hidrogênio acetilênico."
    },
    {
        "id": "q39",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT302",
        "objeto": "Isomeria de Função em Compostos de Nitrogênio",
        "enunciado": "A cianamida ($\\text{H}_2\\text{N}-\\text{C}\\equiv\\text{N}$) e a carbodi-imida ($\\text{HN}=\\text{C}=\\text{NH}$) compartilham a fórmula molecular $\\text{CH}_2\\text{N}_2$. A relação isomérica entre essas substâncias sob equilíbrio prototrópico é classificada como:",
        "alternativas": {
            "A": "Tautomeria (ou isomeria dinâmica prototrópica).",
            "B": "Isomeria de cadeia entre alcenos ramificados.",
            "C": "Isomeria geométrica cis-trans pura.",
            "D": "Isomeria óptica de diastereômeros.",
            "E": "Metameria de cadeias homogêneas."
        },
        "gabarito": "A",
        "explicacao": "A cianamida e a carbodi-imida interconvertem-se pela migração reversível de próton e realocação de elétrons $\\pi$ entre átomos de nitrogênio, configurando um caso autêntico de tautomeria prototrópica."
    },
    {
        "id": "q40",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT101",
        "objeto": "Determinação de Grau de Insaturação",
        "enunciado": "A fórmula do Grau de Insaturação (ou Índice de Deficiência de Hidrogênio, IDH) é dada por $\\text{IDH} = C + 1 - \\frac{H}{2} + \\frac{N}{2} - \\frac{X}{2}$, onde $X$ é halogênio. Para um composto de fórmula molecular $\\text{C}_4\\text{H}_6\\text{O}_2$, o valor do IDH é igual a 2. Isso significa que seus possíveis isômeros constitucionais podem conter:",
        "alternativas": {
            "A": "Duas ligações duplas, ou uma ligação tripla, ou dois anéis, ou um anel e uma ligação dupla.",
            "B": "Exclusivamente quatro ligações triplas lineares.",
            "C": "Apenas ligações simples sigma sem nenhum ciclo ou insaturação.",
            "D": "Três anéis aromáticos benzênicos condensados.",
            "E": "Nenhuma ligação covalente entre carbonos."
        },
        "gabarito": "A",
        "explicacao": "O cálculo: $\\text{IDH} = 4 + 1 - (6/2) = 5 - 3 = 2$. Cada unidade de IDH corresponde a uma ligação dupla ou a um anel cíclico. Logo, IDH = 2 representa qualquer combinação que totalize 2 elementos de insaturação (ex: 2 duplas, 1 tripla, 1 anel + 1 dupla, ou 2 anéis)."
    },

    # =========================================================================
    # NÍVEL DIFÍCIL (q41 a q60) - COM SCAFFOLDING OBRIGATÓRIO
    # =========================================================================
    {
        "id": "q41",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT101",
        "objeto": "Enumeração Sistemática de Isômeros Constitucionais",
        "enunciado": "Considere todos os isômeros constitucionais (planos) acíclicos com fórmula molecular $\\text{C}_6\\text{H}_{14}$ (hexanos). Analise as possibilidades estruturais de ramificação do esqueleto de carbono e determine o número total exato de isômeros existentes, identificando suas respectivas nomenclaturas IUPAC:",
        "alternativas": {
            "A": "Exatamente 5 isômeros: hexano, 2-metilpentano, 3-metilpentano, 2,2-dimetilbutano e 2,3-dimetilbutano.",
            "B": "Exatamente 4 isômeros: hexano, 2-metilpentano, 3-metilpentano e neohexano.",
            "C": "Exatamente 6 isômeros: incorporando o 4-metilpentano e o ciclo-hexano.",
            "D": "Exatamente 3 isômeros: hexano, iso-hexano e neohexano apenas.",
            "E": "Exatamente 7 isômeros alifáticos saturados."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Esqueletos de 6 e 5 carbonos: Com 6 carbonos na cadeia principal, temos o hexano linear (1 isômero). Com 5 carbonos na cadeia principal (pentano), a metila pode entrar na posição 2 (2-metilpentano) ou na posição 3 (3-metilpentano) — a posição 4 é quimicamente idêntica à 2 por numeração da extremidade mais próxima (total de 2 isômeros com 5C).\n- **Etapa 2:** Esqueletos de 4 carbonos: Com 4 carbonos na cadeia principal (butano), duas metilas podem ser inseridas: ambas no mesmo carbono (2,2-dimetilbutano) ou em carbonos vizinhos (2,3-dimetilbutano). Somando todas as estruturas acíclicas: $1 + 2 + 2 = 5$ isômeros constitucionais."
    },
    {
        "id": "q42",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT302",
        "objeto": "Termodinâmica do Equilíbrio Ceto-Enólico de Beta-Dicarbonílicos",
        "enunciado": "A análise espectroscópica da pentano-2,4-diona revela que a $25^\\circ\\text{C}$ na fase líquida pura, cerca de $76\\%$ do composto existe sob a forma enólica e apenas $24\\%$ na forma dicetônica. Em contraste, na fase aquosa diluída, a fração de enol cai drasticamente para cerca de $15\\%$. Avalie os fatores termodinâmicos em jogo e justifique essa inversão na posição do equilíbrio tautomérico em função da natureza do solvente:",
        "alternativas": {
            "A": "No líquido puro ou solventes apolares, o enol é estabilizado por uma forte ligação de hidrogênio intramolecular e conjugação em anel de 6 membros; em água, as moléculas do solvente competem eficientemente formando fortes ligações de hidrogênio intermoleculares com a forma cetônica mais polarizada, desfavorecendo o enol.",
            "B": "A água hidrolisa irreversivelmente o enol transformando-o em ácido acético puro.",
            "C": "O enol precipita como sal insolúvel na presença de água polar.",
            "D": "A temperatura da água quebra as ligações carbono-carbono da forma enólica.",
            "E": "A forma dicetônica possui menor momento dipolar e por isso prefere interagir com a água."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Estabilidade do enol em meio apolar ou líquido puro: A forma enólica forma um anel pseudo-aromático de seis membros fechado por ligação de hidrogênio intramolecular entre a hidroxila e a carbonila ($\text{O}-\text{H}\\cdots\\text{O}$), além de estabilização por ressonância $\\pi$ conjugada. Essa blindagem interna é termodinamicamente ótima em meio não prótico.\n- **Etapa 2:** Efeito de solvatação por solvente aquoso prótico: A água é um doador e aceptor potente de ligações de hidrogênio. Ela quebra a ponte intramolecular do enol ao solvatar fortemente as carbonilas individuais da forma dicetônica (que possui momento dipolar consideravelmente superior), estabilizando a forma ceto e deslocando o equilíbrio no sentido dicetônico."
    },
    {
        "id": "q43",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT101",
        "objeto": "Isômeros Constitucionais de Haletos de Alquila",
        "enunciado": "A monocloração radicalar do 2-metilbutano por reação fotoquímica com cloro gasoso ($\\text{Cl}_2$, luz $h\\nu$) gera uma mistura de todos os possíveis derivados monoclorados isoméricos constitucionais de fórmula molecular $\\text{C}_5\\text{H}_{11}\\text{Cl}$. Quantos isômeros planos monoclorados distintos são formados nesse processo?",
        "alternativas": {
            "A": "Exatamente 4 isômeros constitucionais: 1-cloro-2-metilbutano, 2-cloro-2-metilbutano, 2-cloro-3-metilbutano e 1-cloro-3-metilbutano.",
            "B": "Apenas 2 isômeros: o produto primário e o terciário.",
            "C": "Exatamente 3 isômeros de posição.",
            "D": "Exatamente 5 isômeros de cadeia.",
            "E": "Exatamente 6 isômeros aromáticos condensados."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Análise dos carbonos e hidrogênios quimicamente não equivalentes no 2-metilbutano ($\text{CH}_3-\text{CH}(\text{CH}_3)-\text{CH}_2-\text{CH}_3$): Existem 4 tipos distintos de átomos de hidrogênio disponíveis para substituição pelo cloro.\n- **Etapa 2:** Enumeração dos produtos monoclorados:\n1) Substituição nas metilas do C1: 1-cloro-2-metilbutano;\n2) Substituição no C2 terciário: 2-cloro-2-metilbutano;\n3) Substituição no C3 secundário: 2-cloro-3-metilbutano (ou 3-cloro-2-metilbutano);\n4) Substituição na metila terminal C4: 1-cloro-3-metilbutano.\nTotalizando rigorosamente 4 isômeros constitucionais planos."
    },
    {
        "id": "q44",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT302",
        "objeto": "Isomeria de Função e Mecanismo de Diferenciação Espectroscópica",
        "enunciado": "Dois compostos desconhecidos $X$ e $Y$ possuem a mesmíssima fórmula molecular $\\text{C}_4\\text{H}_8\\text{O}_2$. O composto $X$ reage com bicarbonato de sódio aquoso liberando efervescência de gás carbônico ($\\text{CO}_2$) e apresenta no infravermelho uma banda larga intensa em $2500-3300\\text{ cm}^{-1}$ e outra em $1710\\text{ cm}^{-1}$. O composto $Y$ não reage com bicarbonato de sódio, não possui banda de hidroxila no infravermelho, mas apresenta uma banda fina intensa de carbonila em $1740\\text{ cm}^{-1}$ e sofre hidrólise básica fornecendo metanol e propanoato de sódio. Identifique as funções e as estruturas de $X$ e $Y$:",
        "alternativas": {
            "A": "$X$ é o ácido butanoico (ácido carboxílico) e $Y$ é o propanoato de metila (éster), tratando-se de um par de isômeros de função.",
            "B": "$X$ é o acetato de etila e $Y$ é o ácido acético.",
            "C": "$X$ é o butan-1-ol e $Y$ é a butanona.",
            "D": "$X$ é o éter dietílico e $Y$ é o propanal.",
            "E": "$X$ e $Y$ são ambos cetonas cíclicas saturadas."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Dedução estrutural do composto $X$: A reação com bicarbonato de sódio com desprendimento de $\\text{CO}_2$ aliada à banda larga de absorção de estiramento $\\text{O}-\\text{H}$ centrado em $3000\\text{ cm}^{-1}$ superposta aos estiramentos $\\text{C}-\\text{H}$ com carbonila em $1710\\text{ cm}^{-1}$ é diagnóstico inequívoco de ácido carboxílico de 4 carbonos: ácido butanoico (ou ácido 2-metilpropanoico).\n- **Etapa 2:** Dedução estrutural do composto $Y$: A ausência de acidez com bicarbonato e de banda $\\text{O}-\\text{H}$, associada ao estiramento de carbonila de éster em $1740\\text{ cm}^{-1}$ e produtos de hidrólise metanol ($\text{CH}_3\text{OH}$) e propanoato de sódio ($\text{CH}_3\text{CH}_2\text{COO}^-$), prova que $Y$ é o éster propanoato de metila ($\text{CH}_3\text{CH}_2\text{COOCH}_3$), caracterizando isomeria funcional."
    },
    {
        "id": "q45",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT101",
        "objeto": "Grau de Insaturação e Isomeria Constitucional",
        "enunciado": "Um composto orgânico aromático oxigenado apresenta a fórmula molecular $\\text{C}_8\\text{H}_8\\text{O}$. Calcule o seu Índice de Deficiência de Hidrogênio (IDH) e determine a quantidade de isômeros que pertencem à função cetona aromática e à função aldeído aromático com anel benzênico intacto:",
        "alternativas": {
            "A": "$\\text{IDH} = 5$; existe exatamente 1 cetona aromática (acetofenona) e 4 aldeídos aromáticos contendo o núcleo benzênico (fenilacetaldeído e os três isômeros orto, meta e para-tolualdeído).",
            "B": "$\\text{IDH} = 2$; existem duas cetonas e nenhum aldeído viável.",
            "C": "$\\text{IDH} = 4$; existe apenas o benzaldeído e o tolueno.",
            "D": "$\\text{IDH} = 6$; existem sete ésteres aromáticos e três ácidos.",
            "E": "$\\text{IDH} = 3$; todos os isômeros são alcinos alifáticos lineares."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Cálculo do IDH: $\\text{IDH} = C + 1 - H/2 = 8 + 1 - 8/2 = 9 - 4 = 5$. O anel benzênico consome 4 graus de insaturação (1 anel + 3 duplas $\\pi$). O grau de insaturação restante (1) corresponde a uma carbonila ($\text{C}=\text{O}$).\n- **Etapa 2:** Identificação dos isômeros carbonílicos aromáticos: Para a função cetona, temos a acetofenona (metil-fenil-cetona, $\\text{C}_6\\text{H}_5-\\text{CO}-\\text{CH}_3$, 1 isômero). Para a função aldeído, temos o fenilacetaldeído ($\text{C}_6\text{H}_5-\\text{CH}_2-\\text{CHO}$) e os três isômeros com o anel contendo uma metila e um formil: 2-metilbenzaldeído, 3-metilbenzaldeído e 4-metilbenzaldeído (orto, meta e para-tolualdeído, totalizando 4 aldeídos)."
    },
    {
        "id": "q46",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT302",
        "objeto": "Tautomeria em Fenóis: Fenol-Ciclo-hexadienona",
        "enunciado": "Embora o fenol comum ($\\text{C}_6\\text{H}_5\\text{OH}$) possua uma hidroxila ligada diretamente a um carbono $sp^2$ de ligação dupla (arranjo similar ao de um enol), o seu equilíbrio tautomérico com a respectiva forma cetônica (a ciclo-hexa-2,4-dien-1-ona) é quase que $100\\%$ deslocado no sentido da forma fenólica. Em contrapartida, enóis alifáticos são quase que totalmente convertidos na forma ceto. O fator termodinâmico preponderante que força o fenol a existir exclusivamente na forma 'enólica' reside no(a):",
        "alternativas": {
            "A": "Enorme ganho de energia de estabilização aromática (cerca de $152\\text{ kJ/mol}$) decorrente do sexteto de elétrons pi de Hückel no anel benzênico, o qual é perdido na forma cetônica ciclo-hexadienona.",
            "B": "Fato de a ciclo-hexadienona ser um gás volátil que se perde na atmosfera.",
            "C": "Impossibilidade geométrica de a carbonila formar ligações covalentes com carbonos sp2.",
            "D": "Incompatibilidade da água de dissolver substâncias cetônicas cíclicas.",
            "E": "Presença de ligações iônicas entre os átomos de carbono do fenol."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Aromaticidade do fenol: No fenol, o anel benzênico possui aromaticidade perfeita com 6 elétrons $\\pi$ deslocalizados, o que confere uma estabilização de ressonância termodinâmica colossal de aproximadamente $152\\text{ kJ/mol}$ ($36\\text{ kcal/mol}$).\n- **Etapa 2:** Perda de aromaticidade na forma cetônica: Para formar a ciclo-hexa-2,4-dien-1-ona, o carbono ligado à carbonila perde o hidrogênio e o carbono vizinho é protonado, tornando-se um carbono saturado $sp^3$ ($\\text{-CH}_2\\text{-}$). Isso interrompe a conjugação contínua do anel e destrói o sistema aromático. Como o ganho da energia de ligação $\\text{C}=\\text{O}$ não compensa a perda de $152\\text{ kJ/mol}$ da aromaticidade, a forma fenólica predomina com estabilidade quase absoluta."
    },
    {
        "id": "q47",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT101",
        "objeto": "Enumeração de Isômeros de Posição em Derivados Trissubstituídos",
        "enunciado": "Ao se introduzirem três grupos metila idênticos em posições distintas do anel benzênico para gerar compostos aromáticos de fórmula molecular $\\text{C}_9\\text{H}_{12}$ (trimetilbenzenos), determina-se a quantidade de arranjos posicionais constitucionais viáveis. O número total de isômeros aromáticos estruturais resultantes e suas designações sistemáticas são:",
        "alternativas": {
            "A": "Exatamente 3 isômeros: 1,2,3-trimetilbenzeno (vicinal), 1,2,4-trimetilbenzeno (assimétrico) e 1,3,5-trimetilbenzeno (mesitileno ou simétrico).",
            "B": "Exatamente 4 isômeros aromáticos.",
            "C": "Exatamente 5 isômeros constitucionais.",
            "D": "Apenas 2 isômeros: o simétrico e o assimétrico.",
            "E": "Exatamente 6 isômeros espaciais."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Análise das combinações trissubstituídas simétricas: No anel benzênico de 6 membros com três substituintes iguais, as configurações possíveis são:\n1) Três metilas em carbonos consecutivos: 1,2,3-trimetilbenzeno (hemimeliteno ou padrão vicinal);\n2) Duas metilas adjacentes e uma afastada: 1,2,4-trimetilbenzeno (pseudocumeno ou padrão assimétrico);\n3) Três metilas intercaladas de modo equidistante: 1,3,5-trimetilbenzeno (mesitileno ou padrão simétrico).\n- **Etapa 2:** Verificação de redundâncias por rotação e reflexão: Qualquer outra combinação numérica (ex: 1,3,4 ou 1,4,5) é quimicamente indistinguível das três já listadas após renumeração no sentido de menor numeração. Logo, existem exatamente 3 isômeros de posição."
    },
    {
        "id": "q48",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT302",
        "objeto": "Isomeria de Função e Reação de Saponificação",
        "enunciado": "Um éster alifático de fórmula molecular $\\text{C}_4\\text{H}_8\\text{O}_2$ é submetido à hidrólise básica com hidróxido de sódio a quente (saponificação), produzindo um sal orgânico e um álcool. O álcool isolado é submetido à oxidação branda com dicromato de potássio em meio ácido e fornece uma cetona de 3 carbonos (a propanona). Com base nessas evidências analíticas, identifique o éster de partida e o seu isômero de função monocarboxílico de cadeia linear:",
        "alternativas": {
            "A": "O éster de partida é o metanoato de isopropila (formiato de isopropila) e o isômero de função monocarboxílico linear é o ácido butanoico.",
            "B": "O éster de partida é o etanoato de etila e o ácido é o ácido metanoico.",
            "C": "O éster de partida é o propanoato de metila e o ácido é o ácido 2-metilpropanoico.",
            "D": "O éster de partida é o butanoato de metila e o ácido é o ácido propanoico.",
            "E": "O éster de partida é o carbonato de dimetila e o ácido é o ácido fórmico."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Identificação do álcool e do éster: A oxidação branda que gera uma cetona com 3 carbonos (propanona) exige obrigatoriamente que o álcool seja secundário: o propan-2-ol (isopropanol, $\\text{CH}_3\\text{CH}(\\text{OH})\\text{CH}_3$). Como o éster original possui fórmula $\\text{C}_4\\text{H}_8\\text{O}_2$ (4 carbonos) e o álcool consome 3 carbonos, a porção ácida do éster possui apenas 1 carbono (metanoato/formiato). Logo, o éster é o metanoato de isopropila ($\text{HCOOCH}(\text{CH}_3)_2$).\n- **Etapa 2:** Identificação do isômero de função monocarboxílico linear: Um ácido carboxílico linear com 4 carbonos é o ácido butanoico ($\text{CH}_3\text{CH}_2\text{CH}_2\text{COOH}$), que possui rigorosamente a fórmula $\\text{C}_4\\text{H}_8\\text{O}_2$."
    },
    {
        "id": "q49",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT101",
        "objeto": "Metameria e Isomeria de Posição em Compostos Polifuncionais",
        "enunciado": "Considere as quatro moléculas representadas pelas fórmulas seguintes:\nI) $\\text{CH}_3-\\text{S}-\\text{CH}_2\\text{CH}_2\\text{CH}_3$\nII) $\\text{CH}_3\\text{CH}_2-\\text{S}-\\text{CH}_2\\text{CH}_3$\nIII) $\\text{CH}_3-\\text{CH}(\\text{CH}_3)-\\text{S}-\\text{CH}_3$\nIV) $\\text{CH}_3\\text{CH}_2\\text{CH}_2\\text{CH}_2-\\text{SH}$\nAssinale a opção que classifica de modo correto e inequívoco as relações de isomeria plana entre esses compostos:",
        "alternativas": {
            "A": "I e II são metâmeros; I e III são isômeros de cadeia (ou metâmeros com ramificação); e I e IV são isômeros de função (tioéter e tiol).",
            "B": "I e II são isômeros de função; e III e IV são isômeros ópticos.",
            "C": "Todos os quatro compostos são tautômeros em equilíbrio dinâmico permanente.",
            "D": "II e IV são isômeros geométricos cis-trans.",
            "E": "Nenhum par constitui isômeros por apresentarem massas molares distintas."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Relação I e II: Ambos são tioéteres saturados de fórmula $\\text{C}_4\\text{H}_{10}\\text{S}$. O heteroátomo de enxofre desloca-se de posição dividindo a cadeia em 1C e 3C (em I) e em 2C e 2C (em II), caracterizando metameria.\n- **Etapa 2:** Relação I e III, e I e IV: III possui o grupo isopropil ramificado ligado ao enxofre, sendo isômero de cadeia frente a I. Por fim, IV é um tiol (função tioálcool, grupo $-\\text{SH}$ terminal) enquanto I é um tioéter (heteroátomo $-\\text{S}-$), configurando um autêntico par de isômeros de função."
    },
    {
        "id": "q50",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT302",
        "objeto": "Isomeria de Função em Compostos de Adição",
        "enunciado": "Na síntese de polímeros acrílicos, o monômero acetato de vinila ($\\text{CH}_3\\text{COOCH}=\\text{CH}_2$) é um éster insaturado de fórmula molecular $\\text{C}_4\\text{H}_6\\text{O}_2$. Qual dos seguintes compostos é um isômero de função do acetato de vinila que pertence à classe dos ácidos monocarboxílicos?",
        "alternativas": {
            "A": "Ácido but-2-enoico (ácido crotônico, $\\text{CH}_3\\text{CH}=\\text{CH}-\\text{COOH}$).",
            "B": "Ácido butanoico saturado.",
            "C": "Ácido 2-hidroxipropanoico (ácido lático).",
            "D": "Ácido succínico dicarboxílico.",
            "E": "Ácido acético concentrado."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Fórmula molecular do acetato de vinila: $\\text{CH}_3\\text{COOCH}=\\text{CH}_2$ possui 4 carbonos, 6 hidrogênios e 2 oxigênios ($\\text{C}_4\\text{H}_6\\text{O}_2$), com $\\text{IDH} = 2$ (uma carbonila e uma dupla $\\text{C}=\\text{C}$).\n- **Etapa 2:** Formulação do ácido isômero: Um ácido carboxílico de fórmula $\\text{C}_4\\text{H}_6\\text{O}_2$ precisa ter 4 carbonos e conter uma insaturação além da carbonila ácida (um ácido carboxílico monoinsaturado). O ácido but-2-enoico ($\text{CH}_3-\text{CH}=\text{CH}-\text{COOH}$) atende a esses requisitos estequiométricos e funcionais, sendo um isômero funcional do acetato de vinila."
    },
    {
        "id": "q51",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT101",
        "objeto": "Isomeria Constitucional de Álcoois Alifáticos",
        "enunciado": "Quantos álcoois isoméricos constitucionais (planos) saturados existem com a fórmula molecular $\\text{C}_4\\text{H}_{10}\\text{O}$? Classifique-os segundo a conectividade do átomo de carbono que porta a hidroxila em primários, secundários ou terciários:",
        "alternativas": {
            "A": "Exatamente 4 álcoois: dois primários (butan-1-ol e 2-metilpropan-1-ol), um secundário (butan-2-ol) e um terciário (2-metilpropan-2-ol).",
            "B": "Apenas 2 álcoois: um primário e um terciário.",
            "C": "Exatamente 3 álcoois de cadeia normal.",
            "D": "Exatamente 5 álcoois quirais.",
            "E": "Exatamente 6 álcoois secundários."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Álcoois com cadeia linear de 4 carbonos (butano): A hidroxila pode entrar no C1, gerando o butan-1-ol (álcool primário), ou no C2, gerando o butan-2-ol (álcool secundário).\n- **Etapa 2:** Álcoois com cadeia ramificada de 3 carbonos (2-metilpropano): A hidroxila pode ligar-se a uma das metilas terminais, gerando o 2-metilpropan-1-ol ou isobutanol (álcool primário), ou ao carbono central que já porta a metila, gerando o 2-metilpropan-2-ol ou terc-butanol (álcool terciário). Total: exatamente 4 álcoois planos."
    },
    {
        "id": "q52",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT302",
        "objeto": "Tautomeria Ring-Chain (Anel-Cadeia) em Monossacarídeos",
        "enunciado": "A D-glicose em solução aquosa sofre o fenômeno da mutarrotação, existindo como uma mistura em equilíbrio dinâmico entre a forma acíclica de cadeia aberta (aldotetraidroxiexanal) e duas formas cíclicas hemiacetálicas de seis membros ($\\alpha$-D-glicopiranose e $\\beta$-D-glicopiranose). Esse equilíbrio químico dinâmico entre a forma de cadeia aberta e as formas cíclicas hemiacetálicas é classificado fundamentalmente como:",
        "alternativas": {
            "A": "Tautomeria anel-cadeia (ou tautomeria cíclico-acíclica / oxo-ciclo).",
            "B": "Isomeria geométrica cis-trans catalisada por calor.",
            "C": "Polimerização por condensação com perda de oxigênio.",
            "D": "Isomeria de posição da ligação éter terminal.",
            "E": "Metameria simples entre éteres simétricos de glicerol."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Mecanismo da mutarrotação na glicose: A hidroxila do carbono 5 realiza um ataque nucleofílico intramolecular reversível à carbonila do aldeído no carbono 1, fechando o anel hemiacetálico de seis membros (piranose).\n- **Etapa 2:** Classificação isomérica: Como a interconversão entre a cadeia aberta e o ciclo é espontânea, rápida e estabelece um equilíbrio químico dinâmico reversível em meio aquoso mediante migração protônica e rearranjo de ligações, ela constitui um caso paradigmático de tautomeria anel-cadeia (ring-chain tautomerism)."
    },
    {
        "id": "q53",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT101",
        "objeto": "Isomeria de Posição em Derivados Naftalênicos",
        "enunciado": "O naftaleno ($\text{C}_{10}\text{H}_8$) é um hidrocarboneto aromático formado por dois anéis benzênicos fundidos. Quantos isômeros de posição monoclorados ($\text{C}_{10}\text{H}_7\text{Cl}$) e quantos diclorados ($\text{C}_{10}\text{H}_6\text{Cl}_2$) com ambos os cloros no mesmo anel existem para o naftaleno?",
        "alternativas": {
            "A": "Exatamente 2 isômeros monoclorados (1-cloronaftaleno ou alfa e 2-cloronaftaleno ou beta) e 4 isômeros diclorados homonucleares (1,2; 1,3; 1,4 e 2,3-dicloronaftaleno).",
            "B": "Apenas 1 isômero monoclorado e 2 diclorados.",
            "C": "Exatamente 4 monoclorados e 8 diclorados.",
            "D": "Exatamente 3 monoclorados e 6 diclorados.",
            "E": "Nenhum, pois o naftaleno não admite isomeria constitucional."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Isômeros monoclorados do naftaleno: Por simetria planar, as posições 1, 4, 5 e 8 são equivalentes (posições $\\alpha$), e as posições 2, 3, 6 e 7 são equivalentes (posições $\\beta$). Portanto, a substituição de 1 hidrogênio por cloro gera exclusivamente 2 isômeros: o 1-cloronaftaleno ($\alpha$) e o 2-cloronaftaleno ($\beta$).\n- **Etapa 2:** Isômeros diclorados homonucleares (no mesmo anel): As combinações vicinais e relativas no mesmo anel de 6 carbonos fundido são: 1,2; 1,3; 1,4; e 2,3-dicloronaftaleno, totalizando exatamente 4 isômeros homonucleares."
    },
    {
        "id": "q54",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT302",
        "objeto": "Tautomeria Ceto-Enólica e Enolização Ácido-Base",
        "enunciado": "A interconversão tautomérica entre a propanona e o propen-2-ol pode ser catalisada tanto por ácidos de Brønsted ($\text{H}^+$) quanto por bases de Brønsted ($\text{OH}^-$). No mecanismo catalisado por base forte em meio aquoso, a primeira etapa do processo consiste na:",
        "alternativas": {
            "A": "Abstração de um próton do carbono alfa pela hidroxila básica, gerando um ânion enolato estabilizado por ressonância entre o carbono e o oxigênio.",
            "B": "Protonação do oxigênio carbonílico com formação de um íon oxônio instável.",
            "C": "Quebra da ligação simples carbono-carbono com expulsão de metano gasoso.",
            "D": "Ataque nucleofílico direto do hidróxido ao carbono da carbonila formando um diol geminal estável.",
            "E": "Adição de elétrons livres aos hidrogênios da metila terminal sem ionização."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Catálise básica e formação do enolato: A base ($\text{OH}^-$) remove um próton ácido do carbono alfa ($\text{-CH}_3$ adjacente à carbonila), gerando água e o ânion intermediário enolato: $[\\text{CH}_2-\\text{CO}-\\text{CH}_3]^- \\leftrightarrow [\\text{CH}_2=\\text{C}(\\text{O}^-)-\\text{CH}_3]$.\n- **Etapa 2:** Protonação do oxigênio na segunda etapa: O oxigênio carregado negativamente do intermediário enolato atua como base de Lewis e arranca um próton de uma molécula de água, regenerando o catalisador $\\text{OH}^-$ e fornecendo a molécula do enol neutro (propen-2-ol)."
    },
    {
        "id": "q55",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT101",
        "objeto": "Enumeração de Isômeros de Fórmula Condensada Complexa",
        "enunciado": "Considere a fórmula molecular $\\text{C}_3\\text{H}_5\\text{Cl}$. Essa substância possui $\\text{IDH} = 1$. Quantos isômeros constitucionais (planos) de cadeia e de posição distintos podem ser formulados com essa estequiometria?",
        "alternativas": {
            "A": "Exatamente 4 isômeros planos: 1-cloroprop-1-eno, 2-cloroprop-1-eno, 3-cloroprop-1-eno (cloreto de alila) e o clorociclopropano.",
            "B": "Apenas 2 isômeros: um alceno e um cicloalcano.",
            "C": "Exatamente 3 isômeros de cadeia aberta apenas.",
            "D": "Exatamente 5 isômeros aromáticos.",
            "E": "Exatamente 6 isômeros espaciais ópticos."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Isômeros acíclicos com ligação dupla (propeno): O cloro pode se ligar ao C1 da dupla (1-cloroprop-1-eno), ao C2 da dupla (2-cloroprop-1-eno) ou ao carbono C3 saturado da metila alílica (3-cloroprop-1-eno ou cloreto de alila), totalizando 3 isômeros acíclicos planos.\n- **Etapa 2:** Isômeros cíclicos saturados (anel de 3 carbonos): O cloro pode se ligar a um carbono do anel de ciclopropano, formando o clorociclopropano (1 isômero). Somando todos os isômeros constitucionais: $3 + 1 = 4$ isômeros planos."
    },
    {
        "id": "q56",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT302",
        "objeto": "Isomeria de Função em Derivados de Ácido Carbônico",
        "enunciado": "A ureia [$\\text{CO}(\\text{NH}_2)_2$], sintetizada historicamente por Friedrich Wöhler em 1828 a partir do cianato de amônio ($\\text{NH}_4\\text{OCN}$), revolucionou os rumos da ciência ao derrubar a Teoria da Força Vital. A transformação do cianato de amônio (um composto inorgânico iônico) em ureia (um composto orgânico molecular) constitui uma reação de isomerização entre espécies que apresentam a fórmula molecular $\\text{CH}_4\\text{N}_2\\text{O}$. A relação isomérica entre essas duas substâncias é categorizada como:",
        "alternativas": {
            "A": "Isomeria de função (constitucional entre um sal inorgânico iônico e uma diamida orgânica covalente).",
            "B": "Isomeria geométrica cis-trans em meio aquoso.",
            "C": "Isomeria de cadeia com ciclo de três membros.",
            "D": "Isomeria óptica de enantiômeros dextrógiros.",
            "E": "Metameria pura em cadeias poliméricas lineares."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Análise estrutural dos reagentes e produtos de Wöhler: O cianato de amônio é um sal iônico constituído pelo cátion amônio ($\\text{NH}_4^+$) e pelo ânion cianato ($\\text{OCN}^-$). A ureia é uma diamida neutra formada por uma carbonila central ligada a dois grupos amino ($\text{H}_2\text{N}-\text{CO}-\text{NH}_2$).\n- **Etapa 2:** Relação isomérica: Ambos compartilham rigorosamente a mesmíssima quantidade estequiométrica atômica (1 C, 4 H, 2 N, 1 O, fórmula $\\text{CH}_4\\text{N}_2\\text{O}$), mas exibem tipos de ligações, arranjos funcionais e propriedades físico-químicas totalmente distintas, configurando isomeria funcional de relevância histórica marcante."
    },
    {
        "id": "q57",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT101",
        "objeto": "Isomeria Constitucional e Pontos de Ebulição",
        "enunciado": "Considere os seguintes três isômeros constitucionais de fórmula molecular $\\text{C}_4\\text{H}_{10}\\text{O}$:\nI) Butan-1-ol\nII) Dietiléter\nIII) 2-metilpropan-2-ol (terc-butanol)\nAo ordenar essas três substâncias em ordem decrescente de ponto de ebulição sob pressão atmosférica normal (1 atm), obtém-se a sequência correta:",
        "alternativas": {
            "A": "I > III > II (Butan-1-ol > terc-butanol > dietiléter).",
            "B": "II > I > III.",
            "C": "III > I > II.",
            "D": "II > III > I.",
            "E": "I = III > II."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Diferenciação entre éter e álcoois: O dietiléter (II) não possui ligação $\\text{O}-\\text{H}$ e interage apenas por forças fracas dipolo-dipolo e London, fervendo a apenas $34,6^\\circ\\text{C}$ (o mais volátil).\n- **Etapa 2:** Comparação entre os dois álcoois: Ambos formam fortes pontes de hidrogênio. Contudo, o butan-1-ol (I) possui cadeia linear não impedida e maior área superficial de contato para forças de London, fervendo a $117,7^\\circ\\text{C}$. O terc-butanol (III) possui geometria ramificada quase esférica compacta que diminui a área superficial e causa impedimento estérico ao redor da hidroxila, fervendo a $82,4^\\circ\\text{C}$. Logo: I ($118^\\circ\\text{C}$) > III ($82^\\circ\\text{C}$) > II ($35^\\circ\\text{C}$)."
    },
    {
        "id": "q58",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT302",
        "objeto": "Tautomeria em Ácidos Barbitúricos e Medicamentos",
        "enunciado": "O barbital e outros derivados do ácido barbitúrico utilizados historicamente como sedativos e hipnóticos exibem tautomeria amida-imida (ou lactama-lactima). Na forma tri-lactama, o composto exibe três grupos carbonila secundários; na forma tri-lactima, as três carbonilas convertem-se em grupos hidroxila enólicos/imídicos acoplados a duplas $\text{C}=\text{N}$ no anel. A relevância farmacológica desse equilíbrio tautomérico lactama-lactima reside no fato de que:",
        "alternativas": {
            "A": "A forma lactímica protona-se e desprotona-se facilmente alterando o grau de ionização e a lipofilia da molécula, modulando sua capacidade de atravessar a barreira hematoencefálica e atuar nos receptores GABAérgicos cerebrais.",
            "B": "A forma lactâmica quebra espontaneamente liberando gás cianídrico venenoso.",
            "C": "A forma lactímica é um metal líquido altamente condutor de eletricidade.",
            "D": "O equilíbrio impede que o fármaco seja administrado por via oral.",
            "E": "A tautomeria transforma o composto em glicose pura durante a digestão."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Equilíbrio lactama-lactima: A interconversão reversível entre a forma ceto amídica ($\text{NH}-\text{C}=\text{O}$) e a forma enólica imídica ($\text{N}=\text{C}-\text{OH}$) no anel de seis membros governa as propriedades ácido-base do ácido barbitúrico ($pKa \\approx 4,0$ na forma ácida desprotonada).\n- **Etapa 2:** Impacto na permeabilidade biológica: Conforme o pH fisiológico varia, a proporção entre a espécie neutra lipofílica (capaz de transpor a barreira hematoencefálica rica em lipídios) e a espécie ionizada hidrofílica se altera, determinando a farmacocinética, a velocidade de ação central e a duração da sedação."
    },
    {
        "id": "q59",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT101",
        "objeto": "Isomeria Constitucional de Éteres Alifáticos",
        "enunciado": "Considerando compostos pertencentes exclusivamente à função éter que possuam a fórmula molecular $\\text{C}_5\\text{H}_{12}\\text{O}$, analise a conectividade dos radicais carbônicos ligados ao oxigênio heteroatômico. A quantidade máxima de estruturas de éteres planares constitucionais (englobando metâmeros e isômeros de cadeia) possíveis de serem formuladas é:",
        "alternativas": {
            "A": "Exatamente 6 éteres: metoxibutano, 1-metoxi-2-metilpropano, 2-metoxi-2-metilpropano, 2-metoxibutano, etoxipropano e etoxi-isopropano.",
            "B": "Apenas 3 éteres lineares.",
            "C": "Exatamente 4 éteres acíclicos.",
            "D": "Exatamente 5 éteres homogêneos.",
            "E": "Exatamente 8 éteres ramificados."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Éteres metílicos ($\text{CH}_3-\text{O}-\text{C}_4\text{H}_9$): O grupo butil ($\text{C}_4\text{H}_9$) possui 4 formas isoméricas (n-butil, sec-butil, isobutil e terc-butil). Isso gera 4 éteres metílicos distintos: 1-metoxibutano, 2-metoxibutano, 1-metoxi-2-metilpropano e 2-metoxi-2-metilpropano.\n- **Etapa 2:** Éteres etílicos ($\text{C}_2\text{H}_5-\text{O}-\text{C}_3\text{H}_7$): O grupo propil ($\text{C}_3\text{H}_7$) possui 2 formas isoméricas (propil normal e isopropil). Isso gera 2 éteres etílicos distintos: 1-etoxipropano e 2-etoxipropano (etoxi-isopropano). Somando todas as estruturas: $4 + 2 = 6$ éteres isômeros."
    },
    {
        "id": "q60",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT302",
        "objeto": "Tautomeria de Curtius e Rearranjo em Síntese Orgânica",
        "enunciado": "Em síntese orgânica moderna, o controle tautomérico é frequentemente explorado para direcionar reações de condensação aldólica cruzada e alquilações regiosseletivas. Na conversão da ciclo-hexanona em seu éter de silil enol através do uso de di-isopropilamideto de lítio (LDA) a $-78^\\circ\\text{C}$ frente a condições com trietilamina a $25^\\circ\\text{C}$, obtêm-se produtos enólicos sob controle cinético versus controle termodinâmico. Essa distinção termodinâmica e cinética decorre da:",
        "alternativas": {
            "A": "Velocidade de desprotonação irreversível do hidrogênio alfa menos impedido estericamente em temperaturas criogênicas com base volumosa (enólicos cinéticos) versus a formação do enol com ligação dupla mais substituída e termodinamicamente mais estável em temperaturas moderadas sob condições de equilíbrio.",
            "B": "Destruição térmica do anel de ciclo-hexano formando gás acetileno.",
            "C": "Incapacidade de bases fortes desprotonarem cetonas alifáticas em qualquer meio.",
            "D": "Substituição eletrofílica aromática do oxigênio sobre átomos de lítio.",
            "E": "Formação de polímeros insolúveis de alta densidade sem elétrons livres."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Controle cinético de enolização: Em baixíssimas temperaturas ($-78^\\circ\\text{C}$) com base forte, estérica e não nucleofílica (LDA), o próton alfa menos impedido estericamente é abstraído muito mais rapidamente (menor energia de ativação $E_a$), gerando regiosseletivamente o enolato cinético (dupla ligação menos ramificada).\n- **Etapa 2:** Controle termodinâmico: Em temperaturas mais altas com base mais fraca em condições reversíveis, os enolatos interconvertem-se por equilíbrio dinâmico, acumulando majoritariamente o enolato termodinâmico, cuja dupla ligação $\\text{C}=\\text{C}$ possui mais substituintes alquila e é consideravelmente mais estável."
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
        
    print(f"\nCapítulo 08 (3ª Série) homologado com sucesso em: {DEST_PATH}\n")

if __name__ == "__main__":
    validar_e_gerar()

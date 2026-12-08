# -*- coding: utf-8 -*-
"""
Script de geração e validação automática da Lista de Exercícios - Capítulo 13 (Química 3ª Série)
Tema: Caráter Ácido-Básico na Química Orgânica
"""

import sys
import subprocess
from difflib import SequenceMatcher
from collections import Counter

FRONTMATTER = """---
série: "3ª Série"
disciplina: "Química"
objeto_de_conhecimento: "Caráter Ácido-Básico na Química Orgânica, Escalas Ka/pKa e Kb/pKb e Efeitos Eletrônicos"
ebook_fonte: "qui3-c13-obj1-acidez-compostos-organicos-efeitos-eletronicos.md, qui3-c13-obj2-basicidade-aminas-acidos-lewis.md"
habilidades:
  - "EM13CNT101"
  - "EM13CNT104"
  - "EM13CNT207"
  - "EM13CNT302"
  - "EM13CNT307"
total_exercicios: 60
distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"
status_revisao: "pendente"
---
"""

DESTINO_FINAL = "content/medio/3-serie/quimica/cap-13-carater-acido-basico-organica/ebooks/carater-acido-basico-organica-exercicios.md"

QUESTOES_BASICAS = [
    {
        "id": "q01",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Definição de Ka e pKa",
        "enunciado": "A extensão da ionização de um ácido orgânico em solução aquosa diluída é quantificada pela constante de acidez ($K_a$) e pelo seu respectivo potencial hidrogeniônico logarítmico ($\text{p}K_a$). A relação correta entre essas duas grandezas e a força ácida estabelece que:",
        "alternativas": [
            "A) quanto maior o valor numérico de $K_a$, maior é o $\text{p}K_a$ e mais fraco é o ácido orgânico correspondente.",
            "B) quanto maior o valor de $K_a$, menor é o valor de $\text{p}K_a$ e maior é a força ácida do composto.",
            "C) compostos com $\text{p}K_a$ negativo são bases de Bronsted fracas desprovidas de constante de ionização mensurável.",
            "D) o valor de $K_a$ depende exclusivamente da pressão atmosférica externa ao recipiente.",
            "E) valores elevados de $\text{p}K_a$ indicam dissociação eletrolítica quantitativa de $100\%$ em água."
        ],
        "gabarito": "B",
        "explicacao": "Pela definição matemática $\text{p}K_a = -\log_{10}(K_a)$, um valor maior de $K_a$ reflete maior concentração de íons $\text{H}_3\text{O}^+$ no equilíbrio de ionização, o que corresponde a um valor numericamente menor de $\text{p}K_a$, caracterizando um ácido mais forte."
    },
    {
        "id": "q02",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Estabilidade da Base Conjugada",
        "enunciado": "O princípio termodinâmico fundamental que dita a força de qualquer ácido de Brønsted ($\text{H}-\text{A}$) na química orgânica afirma que a molécula cederá seu próton com maior facilidade quando a sua base conjugada desprotonada ($\text{A}^-$):",
        "alternativas": [
            "A) concentrar a carga negativa pontualmente em um único átomo de carbono saturado.",
            "B) for altamente instável e de elevada reatividade química em meio aquoso.",
            "C) apresentar sua carga negativa amplamente dispersa, acomodada e estabilizada por efeitos eletrônicos.",
            "D) possuir momento dipolar molecular nulo e geometria rigorosamente linear.",
            "E) precipitar irreversivelmente na forma de um sal polimérico cristalino insolúvel."
        ],
        "gabarito": "C",
        "explicacao": "A extensão do equilíbrio de desprotonação ($\text{H}-\text{A} \rightleftharpoons \text{A}^- + \text{H}^+$) é controlada pela estabilidade termodinâmica da base conjugada $\text{A}^-$. Quanto mais dispersa e deslocalizada estiver a densidade de carga negativa no ânion, menor será sua energia livre, deslocando o equilíbrio para a forma ionizada (maior força ácida)."
    },
    {
        "id": "q03",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Comparação de Acidez entre Funções Orgânicas Oxigenadas",
        "enunciado": "Ao se comparar o caráter ácido entre o ácido etanoico (ácido carboxílico), o fenol e o etanol (álcool alifático), a ordem decrescente de acidez em solução aquosa é:",
        "alternativas": [
            "A) etanol > fenol > ácido etanoico.",
            "B) ácido etanoico > fenol > etanol.",
            "C) fenol > ácido etanoico > etanol.",
            "D) ácido etanoico > etanol > fenol.",
            "E) etanol > ácido etanoico > fenol."
        ],
        "gabarito": "B",
        "explicacao": "O ácido etanoico ($\text{p}K_a \approx 4{,}8$) é o mais ácido devido à deslocalização da carga negativa entre dois oxigênios equivalentes no carboxilato. O fenol ($\text{p}K_a \approx 10{,}0$) é intermediário, pois a carga negativa é deslocalizada para o anel benzênico. O etanol ($\text{p}K_a \approx 16$) é o mais fraco, pois o ânion etóxido possui carga negativa confinada no oxigênio desprovida de ressonância."
    },
    {
        "id": "q04",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Efeito da Ressonância no Íon Carboxilato",
        "enunciado": "A acentuada superioridade de acidez dos ácidos carboxílicos frente aos álcoois alifáticos simples é explicada estruturalmente pelo fato de que o ânion carboxilato ($\text{R}-\text{COO}^-$):",
        "alternativas": [
            "A) possui hibridização $sp$ linear que impede a reprotonação pelo hidrônio.",
            "B) deslocaliza sua carga negativa por ressonância entre dois átomos idênticos de oxigênio de alta eletronegatividade.",
            "C) atua como base conjugada dura que decompõe o solvente espontaneamente.",
            "D) ejeta elétrons para a atmosfera gasosa sob a forma de radiação ultravioleta.",
            "E) estabelece ligações triplas estáveis entre o oxigênio e a cadeia de carbono."
        ],
        "gabarito": "B",
        "explicacao": "No ânion carboxilato, os elétrons pi e o par de elétrons livres estão perfeitamente deslocalizados sobre o sistema $\text{O}-\text{C}-\text{O}$, gerando duas estruturas de ressonância idênticas e de mesma energia. Cada átomo de oxigênio suporta exatamente meia carga negativa ($-1/2$), resultando em excepcional estabilidade termodinâmica."
    },
    {
        "id": "q05",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Efeito Indutivo Retirador (-I) em Ácidos Carboxílicos",
        "enunciado": "Ao comparar a força ácida entre o ácido acético ($\text{CH}_3\text{COOH}$) e o ácido cloroacético ($\text{Cl}-\text{CH}_2\text{COOH}$), verifica-se que o ácido cloroacético é cerca de 100 vezes mais forte. Esse aumento pronunciado de acidez decorre do:",
        "alternativas": [
            "A) efeito indutivo doador ($+I$) do átomo de cloro que bombeia elétrons para a carboxila.",
            "B) efeito indutivo retirador de elétrons ($-I$) do átomo de cloro, que drena densidade eletrônica da carboxila e ajuda a dispersar a carga negativa do ânion carboxilato.",
            "C) aumento do raio atômico que diminui a atração gravitaçional dos núcleos vizinhos.",
            "D) rompimento homolítico da ligação carbono-cloro com formação de radicais livres de cloro.",
            "E) aprisionamento de prótons no interior do orbital molecular ligante do cloro."
        ],
        "gabarito": "B",
        "explicacao": "O cloro é consideravelmente mais eletronegativo que o carbono, exercendo um efeito indutivo atrator de elétrons ($-I$) através das ligações sigma. Esse efeito polariza as ligações no sentido do cloro, dispersando a densidade de carga negativa do ânion cloroacetato formado e tornando-o mais estável do que o acetato não substituído."
    },
    {
        "id": "q06",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Efeito da Distância no Efeito Indutivo",
        "enunciado": "Dentre os ácidos monobromobutanoicos isoméricos listados a seguir, o que apresenta o MENOR valor de $\text{p}K_a$ (maior acidez) é o:",
        "alternativas": [
            "A) ácido 4-bromobutanoico.",
            "B) ácido 3-bromobutanoico.",
            "C) ácido 2-bromobutanoico ($\alpha$-bromobutanoico).",
            "D) ácido butanoico não halogenado.",
            "E) todos apresentam exatamente o mesmo valor de $\text{p}K_a$ em virtude de conterem igual número de átomos de carbono."
        ],
        "gabarito": "C",
        "explicacao": "O efeito indutivo opera através das ligações sigma e decai exponencialmente com a distância em relação ao centro reacional. No ácido 2-bromobutanoico, o bromo está no carbono $\alpha$ (imediatamente contíguo à carboxila), exercendo sua máxima atração eletrônica sobre o ânion carboxilato, resultando no menor $\text{p}K_a$ e maior acidez."
    },
    {
        "id": "q07",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Acidez dos Ácidos Sulfônicos",
        "enunciado": "Os ácidos sulfônicos aromáticos, como o ácido benzenossulfônico ($\text{C}_6\text{H}_5\text{SO}_3\text{H}$), destacam-se por apresentar caráter ácido comparável ao dos ácidos minerais inorgânicos fortes ($\text{p}K_a \approx -2{,}8$). Essa extraordinária acidez fundamenta-se:",
        "alternativas": [
            "A) na volatilidade térmica absoluta do enxofre que evapora com facilidade.",
            "B) na estabilização por ressonância do ânion sulfonato, que deslocaliza a carga negativa entre três átomos de oxigênio altamente eletronegativos.",
            "C) na ausência total de elétrons de valência no anel benzênico.",
            "D) na capacidade do enxofre de realizar pontes de hidrogênio com solventes apolares.",
            "E) na formação instantânea de carbenos aromáticos neutros em solução."
        ],
        "gabarito": "B",
        "explicacao": "A desprotonação do ácido sulfônico gera o ânion sulfonato ($-\text{SO}_3^-$). A carga negativa residual encontra-se distribuída simetricamente por ressonância entre três átomos de oxigênio equivalentes ligados ao enxofre, conferindo estabilidade termodinâmica colossal à base conjugada, aproximando sua força ácida daquela do ácido sulfúrico."
    },
    {
        "id": "q08",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Acidez de Hidrocarbonetos e Hibridização",
        "enunciado": "Ao se analisar a acidez dos hidrocarbonetos de cadeia simples, constata-se que o etino (acetileno, $\text{HC}\equiv\text{CH}$) é consideravelmente mais ácido ($\text{p}K_a \approx 25$) do que o eteno ($\text{p}K_a \approx 44$) e o etano ($\text{p}K_a \approx 50$). Essa maior acidez dos alcinos terminais fundamenta-se:",
        "alternativas": [
            "A) na hibridização $sp$ dos carbonos da tripla ligação, cujo maior caráter $s$ ($50\%$) mantém os elétrons do ânion acetileto mais próximos e fortemente retidos pelo núcleo atômico.",
            "B) no comprimento excessivamente longo da ligação tripla que repele os hidrogênios.",
            "C) na inexistência de ligações pi na molécula do acetileno gasoso.",
            "D) na facilidade com que o etano forma pontes de hidrogênio intramoleculares.",
            "E) no efeito indutivo doador exercido pelos orbitais $p$ desocupados."
        ],
        "gabarito": "A",
        "explicacao": "Quanto maior a porcentagem de caráter $s$ do orbital híbrido ($sp = 50\%$, $sp^2 = 33{,}3\%$, $sp^3 = 25\%$), mais próximos do núcleo positivo encontram-se os elétrons. O ânion acetileto gerado na desprotonação do etino aloja o par de elétrons em um orbital $sp$, estabilizando a carga negativa com maior eficácia, conferindo acidez detectável a alcinos terminais frente a bases fortes."
    },
    {
        "id": "q09",
        "habilidade": "EM13CNT104",
        "dificuldade": "basico",
        "objeto": "Origem da Basicidade em Aminas",
        "enunciado": "Na química orgânica, as aminas comportam-se tipicamente como bases de Brønsted-Lowry e de Lewis. Essa propriedade alcalina essencial é conferida primordialmente pela:",
        "alternativas": [
            "A) presença de ligações covalentes simples apolares entre carbono e hidrogênio.",
            "B) existência de um par de elétrons não ligantes (par isolado) no átomo de nitrogênio disponível para captura de prótons ou doação a eletrófilos.",
            "C) hibridização estritamente $sp$ linear adotada pelo átomo de nitrogênio em todas as aminas.",
            "D) capacidade de sofrerem desidratação intramolecular em meio básico aquoso.",
            "E) oxidação espontânea do esqueleto carbônico a dióxido de carbono dissolvido."
        ],
        "gabarito": "B",
        "explicacao": "O átomo de nitrogênio pertence ao grupo 15 e possui cinco elétrons na camada de valência. Nas aminas, três elétrons participam de ligações sigma e resta um par de elétrons isolado não ligante. Esse par atua como base de Lewis (doador de elétrons) e como base de Bronsted (aceitador de $\text{H}^+$)."
    },
    {
        "id": "q10",
        "habilidade": "EM13CNT104",
        "dificuldade": "basico",
        "objeto": "Escalas Kb e pKb em Bases Orgânicas",
        "enunciado": "Para soluções aquosas de bases orgânicas aminadas, a relação correta entre a constante de basicidade ($K_b$), o seu potencial $\text{p}K_b$ e a força alcalina expressa-se por:",
        "alternativas": [
            "A) maior $K_b \implies$ menor $\text{p}K_b \implies$ base mais forte.",
            "B) maior $K_b \implies$ maior $\text{p}K_b \implies$ base mais forte.",
            "C) menor $K_b \implies$ menor $\text{p}K_b \implies$ base mais forte.",
            "D) bases fortes possuem $K_b$ negativo em qualquer temperatura.",
            "E) aminas aromáticas não possuem valor de $\text{p}K_b$ por serem ácidos de Arrhenius puros."
        ],
        "gabarito": "A",
        "explicacao": "Analogamente ao $\text{p}K_a$, define-se $\text{p}K_b = -\log_{10}(K_b)$. Quanto maior a constante de equilíbrio de basicidade $K_b$, mais deslocada para a direita está a protonação da base, gerando maior concentração de íons $\text{OH}^-$ e resultando em um menor valor numérico de $\text{p}K_b$ (base mais forte)."
    },
    {
        "id": "q11",
        "habilidade": "EM13CNT104",
        "dificuldade": "basico",
        "objeto": "Basicidade em Fase Gasosa vs Efeito Indutivo",
        "enunciado": "Quando se avalia a basicidade de aminas alifáticas isoladas em fase gasosa pura (na ausência absoluta de moléculas de solvente), a ordem decrescente de basicidade obedece rigorosamente ao acúmulo de grupos alquila doadores de elétrons ($+I$), sendo expressa por:",
        "alternativas": [
            "A) amônia > amina primária > amina secundária > amina terciária.",
            "B) amina terciária > amina secundária > amina primária > amônia.",
            "C) amina secundária > amina primária > amina terciária > amônia.",
            "D) amina primária > amina terciária > amina secundária > amônia.",
            "E) amônia > amina terciária > amina secundária > amina primária."
        ],
        "gabarito": "B",
        "explicacao": "Na fase gasosa, sem a interferência da solvatação, a basicidade é governada exclusivamente pelo efeito indutivo doador de elétrons ($+I$) dos grupos alquila. Cada grupo alquila ligado ao nitrogênio aumenta a densidade eletrônica sobre o par de elétrons e estabiliza a carga positiva do cátion amônio formado, ditando a ordem: $3^\circ > 2^\circ > 1^\circ > \text{NH}_3$."
    },
    {
        "id": "q12",
        "habilidade": "EM13CNT104",
        "dificuldade": "basico",
        "objeto": "Basicidade das Aminas em Meio Aquoso",
        "enunciado": "Em meio aquoso real, a ordem de basicidade das aminas alifáticas sofre alteração marcante em relação à fase gasosa devido à competição entre o efeito indutivo doador e a hidratação por pontes de hidrogênio do cátion amônio. A classe de aminas alifáticas mais básica em solução aquosa é a das:",
        "alternativas": [
            "A) aminas terciárias.",
            "B) aminas secundárias.",
            "C) aminas aromáticas com grupos nitro.",
            "D) amidas neutras.",
            "E) nitrilas alifáticas lineares."
        ],
        "gabarito": "B",
        "explicacao": "Em meio aquoso, as aminas secundárias ($\text{R}_2\text{NH}$) representam o equilíbrio ótimo entre o efeito indutivo doador de elétrons (fornecido por dois grupos alquila) e a facilidade de solvatação do cátion $[\text{R}_2\text{NH}_2^+]$ por pontes de hidrogênio com a água (sem sofrer o severo impedimento estérico que prejudica as aminas terciárias)."
    },
    {
        "id": "q13",
        "habilidade": "EM13CNT104",
        "dificuldade": "basico",
        "objeto": "Baixa Basicidade da Anilina",
        "enunciado": "A anilina (fenilamina, $\text{C}_6\text{H}_5\text{NH}_2$) é uma base de Brønsted consideravelmente mais fraca ($\text{p}K_b \approx 9{,}4$) do que a ciclo-hexilamina ($\text{p}K_b \approx 3{,}3$) e a própria amônia ($\text{p}K_b \approx 4{,}7$). A causa primária para essa drástica atenuação do caráter básico da anilina reside no:",
        "alternativas": [
            "A) efeito mesomérico (ressonância), no qual o par de elétrons isolado do nitrogênio deslocaliza-se para o interior do anel benzênico, tornando-se menos disponível para capturar prótons.",
            "B) fato de a anilina ser uma substância insolúvel em qualquer solvente orgânico.",
            "C) elevado ponto de ebulição do anel aromático benzenoide.",
            "D) consumo dos elétrons de valência por reações de fissão espontânea do núcleo de nitrogênio.",
            "E) caráter ácido conferido pelos hidrogênios saturados da cadeia lateral."
        ],
        "gabarito": "A",
        "explicacao": "Na anilina, o par de elétrons livres do átomo de nitrogênio encontra-se conjugado com os elétrons pi do anel aromático. Ocorre deslocalização por ressonância para as posições orto e para do anel benzênico, diminuindo acentuadamente a densidade eletrônica sobre o nitrogênio e desfavorecendo o ataque a prótons $\text{H}^+$."
    },
    {
        "id": "q14",
        "habilidade": "EM13CNT104",
        "dificuldade": "basico",
        "objeto": "Caráter Praticamente Neutro das Amidas",
        "enunciado": "Diferentemente das aminas, as amidas primárias alifáticas simples, como a etanamida ($\text{CH}_3-\text{CO}-\text{NH}_2$), comportam-se como substâncias praticamente neutras em solução aquosa neutra ($\text{p}K_b \approx 14$ a $15$). Esse comportamento quase não básico das amidas decorre da:",
        "alternativas": [
            "A) ausência de elétrons livres no átomo de nitrogênio amídico.",
            "B) intensa deslocalização por ressonância do par de elétrons livres do nitrogênio em direção ao oxigênio carbonílico altamente eletronegativo ($-\ddot{\text{N}}\text{H}_2-\text{C}=\text{O} \leftrightarrow -\text{N}^+\text{H}_2=\text{C}-\text{O}^-$).",
            "C) polimerização em rede tridimensional com quebra de todas as ligações sigma.",
            "D) formação preferencial de cátions amônio instáveis de três elétrons desemparelhados.",
            "E) sublimação imediata de fragmentos gasosos nitrogenados em temperatura ambiente."
        ],
        "gabarito": "B",
        "explicacao": "O grupo carbonila ($\text{C}=\text{O}$) adjacente exerce um fortíssimo efeito retirador de elétrons por ressonância. O par de elétrons isolado do nitrogênio encontra-se fortemente atraído e deslocalizado em direção ao oxigênio da carbonila, adquirindo considerável caráter de ligação dupla $\text{C}=\text{N}$, tornando o nitrogênio indisponível para atuar como base."
    },
    {
        "id": "q15",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Ácido Pícrico e Hiperacidez de Fenóis",
        "enunciado": "O 2,4,6-trinitrofenol, popularmente denominado ácido pícrico, é um fenol atípico cuja acidez é comparável ou até superior à de ácidos minerais fortes ($\text{p}K_a \approx 0{,}38$), sendo capaz de decompor bicarbonato de sódio. Esse enorme aumento de acidez em relação ao fenol comum ($\text{p}K_a \approx 10$) deve-se à:",
        "alternativas": [
            "A) ação cumulativa de três grupos nitro ($-I$ e $-M$) em posições orto e para, que dispersam massivamente a carga negativa do ânion picrato formado.",
            "B) oxidação quantitativa dos três átomos de oxigênio em peróxidos inflamáveis.",
            "C) presença de ligações iônicas puras entre os carbonos do anel aromático.",
            "D) redução da massa molar que favorece a cinética de transferência de massa.",
            "E) desativação completa da ressonância no anel benzenoide."
        ],
        "gabarito": "A",
        "explicacao": "Os grupos nitro ($-\text{NO}_2$) são substituintes com fortíssimo efeito retirador de elétrons indutivo ($-I$) e mesomérico ($-M$). Estando localizados simultaneamente nas duas posições orto (2 e 6) e na posição para (4) — exatamente onde a densidade do fenolato se concentra —, eles dispersam a carga negativa com tremenda eficácia, tornando o ânion picrato extraordinariamente estável."
    },
    {
        "id": "q16",
        "habilidade": "EM13CNT302",
        "dificuldade": "basico",
        "objeto": "Piridina vs Pirrol",
        "enunciado": "A piridina e o pirrol são dois heterociclos aromáticos nitrogenados de grande importância biológica. Enquanto a piridina atua como uma base orgânica moderada ($\text{p}K_b \approx 8{,}8$), o pirrol é uma base extremamente fraca e praticamente neutra ($\text{p}K_b \approx 13{,}6$). A explicação eletrônica para essa notável discrepância reside no fato de que:",
        "alternativas": [
            "A) na piridina o par de elétrons do nitrogênio ocupa um orbital híbrido $sp^2$ fora do sistema aromático, enquanto no pirrol o par isolado do nitrogênio faz parte indispensável do sexteto aromático de seis elétrons pi de Hückel.",
            "B) o pirrol não possui elétrons pi em sua estrutura molecular planar.",
            "C) a piridina é uma molécula alifática não planar desprovida de ressonância.",
            "D) o nitrogênio do pirrol possui carga formal positiva permanente em seu núcleo.",
            "E) a piridina sofre combustão espontânea na presença de água ácida."
        ],
        "gabarito": "A",
        "explicacao": "Na piridina, o anel benzênico possui 6 elétrons pi fornecidos pelos carbonos e pelo nitrogênio (via elétron p); seu par isolado ocupa um orbital $sp^2$ coplanar ao anel, livre para receber prótons sem destruir a aromaticidade. No pirrol (anel de 5 membros), o par de elétrons do nitrogênio é fundamental para completar o sexteto aromático ($4n+2=6$); protonar esse par destruiria a aromaticidade do anel, o que acarreta enorme penalidade energética."
    },
    {
        "id": "q17",
        "habilidade": "EM13CNT302",
        "dificuldade": "basico",
        "objeto": "Conceito de Ácidos e Bases de Lewis Orgânicos",
        "enunciado": "Segundo a teoria eletrônica proposta por Gilbert N. Lewis em 1923, espécies moleculares ou iônicas são classificadas como ácidos ou bases de acordo com a transferência de pares de elétrons. Na química orgânica, atuam tipicamente como ácido de Lewis e base de Lewis, respectivamente:",
        "alternativas": [
            "A) o trifluoreto de boro ($\text{BF}_3$, aceptor de par de elétrons) e a trietilamina (doadora de par de elétrons).",
            "B) o metano e o etano.",
            "C) o hidróxido de sódio e o ácido clorídrico.",
            "D) o cloreto de sódio e a glicose aquosa.",
            "E) o gás argônio e o hélio molecular."
        ],
        "gabarito": "A",
        "explicacao": "O $\text{BF}_3$ possui o átomo de boro com octeto incompleto (apenas 6 elétrons de valência e um orbital $2p$ vazio), comportando-se como um clássico ácido de Lewis (eletrófilo). A trietilamina $[\text{N}(\text{CH}_2\text{CH}_3)_3]$ possui um par de elétrons não ligantes livre no nitrogênio, atuando como base de Lewis (nucleófilo)."
    },
    {
        "id": "q18",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Acidez dos Álcoois vs Tióis",
        "enunciado": "Ao se comparar a acidez de Brønsted entre o etanotiol ($\text{CH}_3\text{CH}_2\text{SH}$, $\text{p}K_a \approx 10{,}5$) e o etanol ($\text{CH}_3\text{CH}_2\text{OH}$, $\text{p}K_a \approx 16$), verifica-se que o tiol é muito mais ácido. A justificativa para a maior acidez dos tióis frente aos álcoois fundamenta-se no:",
        "alternativas": [
            "A) maior raio atômico e maior polarizabilidade do átomo de enxofre em relação ao oxigênio, dispersando a carga negativa do ânion tiolato sobre um volume eletrônico significativamente maior.",
            "B) fato de o oxigênio ser um metal alcalino de baixa energia de ionização.",
            "C) efeito mesomérico doador do enxofre que destrói a cadeia de carbono.",
            "D) rompimento espontâneo de ligações carbono-carbono nos álcoois.",
            "E) menor caráter covalente da ligação simples carbono-hidrogênio nos tióis."
        ],
        "gabarito": "A",
        "explicacao": "Embora o oxigênio seja mais eletronegativo que o enxofre, o enxofre é um elemento do terceiro período com raio atômico e volume consideravelmente maiores. A densidade de carga no ânion tiolato ($-\text{S}^-$) fica muito mais diluída e polarizável sobre um orbital volumoso $3p$, tornando a base conjugada mais estável e a ligação $\text{S}-\text{H}$ mais fraca e ácida que a ligação $\text{O}-\text{H}$."
    },
    {
        "id": "q19",
        "habilidade": "EM13CNT302",
        "dificuldade": "basico",
        "objeto": "Superbases Orgânicas e a Guanidina",
        "enunciado": "A guanidina $[(\text{H}_2\text{N})_2\text{C}=\text{NH}]$ destaca-se por ser uma das bases orgânicas neutras mais fortes conhecidas na química ($\text{p}K_b \approx 0{,}4$), apresentando basicidade comparável à de hidróxidos inorgânicos. Essa excepcional basicidade é conferida:",
        "alternativas": [
            "A) pela formação do cátion guanidínio após a protonação, cuja carga positiva é perfeitamente deslocalizada por ressonância entre três átomos de nitrogênio equivalentes.",
            "B) pela clivagem violenta da molécula com expulsão de gás nitrogênio livre.",
            "C) pela ausência de elétrons não ligantes nos átomos de nitrogênio terminais.",
            "D) pela precipitação de sais de amônio insolúveis em água.",
            "E) pela transformação espontânea da molécula em ácido cianídrico volátil."
        ],
        "gabarito": "A",
        "explicacao": "Ao aceitar um próton, a guanidina forma o cátion guanidínio $[(\text{H}_2\text{N})_3\text{C}]^+$, espécie planar de simetria $D_{3h}$ na qual a carga positiva está simétrica e perfeitamente compartilhada por ressonância entre os três átomos de nitrogênio idênticos. Essa extraordinária estabilização termodinâmica do ácido conjugado desloca o equilíbrio fortemente para a forma protonada."
    },
    {
        "id": "q20",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Diferenciação Prática por Reação com Bicarbonato",
        "enunciado": "Em ensaios qualitativos de bancada, a distinção inequívoca entre uma amostra de ácido benzoico e uma amostra de fenol é realizada pela adição de uma solução aquosa de bicarbonato de sódio ($\text{NaHCO}_3$, cujo ácido conjugado $\text{H}_2\text{CO}_3$ possui $\text{p}K_a \approx 6{,}4$). Observa-se que:",
        "alternativas": [
            "A) o fenol reage com efervescência vigorosa de gás oxigênio e o ácido benzoico não reage.",
            "B) o ácido benzoico ($\text{p}K_a \approx 4{,}2$, mais ácido que o $\text{H}_2\text{CO}_3$) reage desprendendo efervescência de $\text{CO}_2$, enquanto o fenol ($\text{p}K_a \approx 10{,}0$, mais fraco que o $\text{H}_2\text{CO}_3$) não reage.",
            "C) ambos os compostos reagem com liberação idêntica de gás cloro tóxico.",
            "D) o bicarbonato neutraliza o fenol gerando um éter insolúvel aromático.",
            "E) nenhum dos dois compostos orgânicos interage com sais inorgânicos de sódio."
        ],
        "gabarito": "B",
        "explicacao": "Em uma reação ácido-base, um ácido mais forte desloca um ácido mais fraco de seus sais. O ácido benzoico ($\text{p}K_a \approx 4{,}2$) é mais forte que o ácido carbônico ($\text{p}K_a \approx 6{,}4$), reagindo com bicarbonato e liberando $\text{CO}_2$ gasoso com efervescência. O fenol ($\text{p}K_a \approx 10{,}0$) é um ácido mais fraco que o carbônico, sendo incapaz de ser desprotonado pelo íon bicarbonato."
    }
]

QUESTOES_INTERMEDIARIAS = [
    {
        "id": "q21",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Efeito Mesomérico Retirador vs Doador em Fenóis Substituídos",
        "enunciado": "Ao se medir a acidez do 4-nitrofenol ($\text{p}K_a = 7{,}15$), do fenol puro ($\text{p}K_a = 9{,}95$) e do 4-metoxifenol ($\text{p}K_a = 10{,}20$), observa-se um padrão claro de modulação eletrônica. A justificativa físico-química para o 4-nitrofenol ser o mais ácido e o 4-metoxifenol ser o menos ácido reside no fato de:",
        "alternativas": [
            "A) o grupo nitro atuar como doador de elétrons e o metóxi como retirador por efeito indutivo.",
            "B) o grupo nitro ($-M, -I$) retirar densidade eletrônica do anel e estabilizar fortemente a carga negativa do ânion fenolato, enquanto o grupo metoxila ($+M$) injetar densidade eletrônica por ressonância no anel, desestabilizando a base conjugada.",
            "C) a metoxila impedir fisicamente o contato do oxigênio com o solvente aquoso.",
            "D) o nitrogênio do grupo nitro formar ligações covalentes triplas com o hidrogênio.",
            "E) os três compostos sofrerem oxidação irreversível na presença de bases alcalinas."
        ],
        "gabarito": "B",
        "explicacao": "O grupo $-\text{NO}_2$ na posição *para* possui forte efeito mesomérico retirador ($-M$), permitindo que o par de elétrons do oxigênio do fenolato seja deslocalizado até os átomos de oxigênio do próprio grupo nitro, aumentando substancialmente a acidez. Por outro lado, o grupo $-\text{OCH}_3$ possui efeito mesomérico doador ($+M$) através de seu par de elétrons livres, bombeando elétrons para o anel benzênico e desestabilizando o ânion fenolato, reduzindo a acidez."
    },
    {
        "id": "q22",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Acidez de Compostos Dicarbonilados (Enolização)",
        "enunciado": "Compostos $\beta$-dicarbonilados, como o pentano-2,4-diona (acetilacetona), apresentam hidrogênios no carbono central com acentuado caráter ácido ($\text{p}K_a \approx 9$), sendo ordens de magnitude mais ácidos que cetonas simples como a acetona ($\text{p}K_a \approx 19$). Essa acidez excepcional deve-se:",
        "alternativas": [
            "A) à desprotonação do carbono metilênico central gerando um ânion enolato cuja carga negativa é deslocalizada por ressonância simultaneamente entre dois átomos de oxigênio de alta eletronegatividade.",
            "B) à clivagem da molécula em dois fragmentos de ácidos monocarboxílicos voláteis.",
            "C) ao efeito doador indutivo das duas metilas que força a saída do próton central.",
            "D) à hibridização $sp$ que o carbono central adquire no estado fundamental neutro.",
            "E) à decomposição fotoquímica ativada pela luz fluorescente do laboratório."
        ],
        "gabarito": "A",
        "explicacao": "Ao desprotonar o carbono central ($\text{C}_3$) situado entre as duas carbonilas, o carbânion formado é intensamente estabilizado por ressonância. A carga negativa não fica confinada no carbono, mas é compartilhada entre os dois oxigênios das duas carbonilas adjacentes através de três formas canônicas de ressonância perfeitamente conjugadas, gerando um enolato muito estável."
    },
    {
        "id": "q23",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Efeito Orto em Ácidos Benzoicos Substituídos",
        "enunciado": "O ácido 2-metilbenzoico (ácido o-toluico) apresenta $\text{p}K_a = 3{,}91$, sendo consideravelmente mais ácido que o ácido benzoico não substituído ($\text{p}K_a = 4{,}20$) e que seus isômeros meta ($\text{p}K_a = 4{,}24$) e para ($\text{p}K_a = 4{,}37$). Esse aumento de acidez provocado por substituintes na posição orto (independente de sua natureza eletrônica) é conhecido como 'Efeito Orto' e justifica-se primariamente:",
        "alternativas": [
            "A) pela formação de radicais livres de metila que abstraem o hidrogênio da água.",
            "B) pelo impedimento estérico do substituinte orto que força o grupo carboxilato a girar fora do plano do anel aromático, quebrando a coplanaridade e a doação de elétrons pi do anel para a carbonila, permitindo que a carboxila concentre a estabilização por ressonância exclusivamente entre seus dois oxigênios.",
            "C) pela atração magnética quântica entre os prótons do anel e os nêutrons da metila.",
            "D) pelo consumo estequiométrico do solvente aquoso em temperatura ambiente.",
            "E) pela transformação irreversível do ácido carboxílico em um éter bicíclico."
        ],
        "gabarito": "B",
        "explicacao": "No ácido benzoico plano, a ressonância entre o anel e a carbonila compete com a ressonância interna do carboxilato. A presença de um grupo na posição orto gera repulsão estérica que desvia o grupo carboxilato do plano do anel. Desconjugado do anel, o carboxilato deslocaliza sua carga negativa exclusivamente entre seus dois oxigênios com máxima simetria e estabilidade, favorecendo a desprotonação (Efeito Orto)."
    },
    {
        "id": "q24",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Basicidade de Aminas Alifáticas Cíclicas",
        "enunciado": "Ao se comparar a basicidade em meio aquoso entre a ciclo-hexilamina e a piperidina (heterociclo saturado de seis membros contendo um átomo de nitrogênio secundário), constata-se que a piperidina é uma base consideravelmente mais forte ($\text{p}K_b \approx 2{,}9$) do que a ciclo-hexilamina ($\text{p}K_b \approx 3{,}3$). Essa maior basicidade da piperidina explica-se pelo fato de:",
        "alternativas": [
            "A) a piperidina ser uma amina secundária cujo arranjo cíclico 'amarra' para trás as cadeias carbônicas alquílicas, diminuindo expressivamente o impedimento estérico frontal e expondo amplamente o par de elétrons livres do nitrogênio para a captura de prótons e solvatação do cátion.",
            "B) o anel saturado de seis membros comportar-se como um sexteto aromático de Hückel.",
            "C) a ciclo-hexilamina não conter átomos de hidrogênio ligados ao nitrogênio.",
            "D) a ligação carbono-nitrogênio da ciclo-hexilamina ser estritamente iônica.",
            "E) a piperidina perder espontaneamente elétrons para a atmosfera inerte."
        ],
        "gabarito": "A",
        "explicacao": "A piperidina é uma amina secundária cíclica. A inclusão dos grupos alquila em um anel de seis membros restringe a rotação e afasta as cadeias carbônicas para trás do plano frontal, reduzindo o estresse estérico e deixando o par de elétrons livres desimpedido para atacar prótons, além de viabilizar excelente solvatação do íon piperidínio aquoso."
    },
    {
        "id": "q25",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Acidez do Ácido Fluoracético vs Cloro, Bromo e Iodoacético",
        "enunciado": "A constante de acidez ($K_a$) para os ácidos monohaloacéticos varia monotonicamente na seguinte ordem: $\text{F}-\text{CH}_2\text{COOH} > \text{Cl}-\text{CH}_2\text{COOH} > \text{Br}-\text{CH}_2\text{COOH} > \text{I}-\text{CH}_2\text{COOH}$. O parâmetro atômico que correlaciona perfeitamente essa gradação de acidez é a:",
        "alternativas": [
            "A) eletronegatividade de Pauling dos halogênios ($\text{F} > \text{Cl} > \text{Br} > \text{I}$), que dita a intensidade da atração indutiva de elétrons ($-I$) exercida através da cadeia de ligações sigma.",
            "B) massa atômica molar dos halogênios que desacelera a difusão na água.",
            "C) polarizabilidade de van der Waals dos orbitais $d$ vazios dos halogênios.",
            "D) constante de solubilidade de sais insolúveis precipitados no meio ácido.",
            "E) radioatividade natural dos isótopos instáveis de flúor e cloro."
        ],
        "gabarito": "A",
        "explicacao": "Como todos os halogênios estão localizados exatamente à mesma distância da carboxila (no carbono $\alpha$), a intensidade do efeito indutivo atrator de elétrons ($-I$) depende estritamente da eletronegatividade do halogênio ($\text{F} = 4{,}0 > \text{Cl} = 3{,}16 > \text{Br} = 2{,}96 > \text{I} = 2{,}66$). Quanto mais eletronegativo, maior a dispersão da carga do ânion e mais forte o ácido."
    },
    {
        "id": "q26",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Basicidade de Anilinas Substituídas e Gráficos de Hammett",
        "enunciado": "Ao se introduzir substituintes na posição para da anilina ($\text{p}-\text{X}-\text{C}_6\text{H}_4-\text{NH}_2$), o caráter básico do grupo amino é profundamente alterado. A amina que apresenta a MAIOR basicidade (menor valor de $\text{p}K_b$) entre as opções a seguir é a:",
        "alternativas": [
            "A) 4-nitroanilina ($\text{X} = -\text{NO}_2$).",
            "B) 4-metoxianilina (p-anisidina, $\text{X} = -\text{OCH}_3$).",
            "C) 4-cloroanilina ($\text{X} = -\text{Cl}$).",
            "D) 4-cianoanilina ($\text{X} = -\text{CN}$).",
            "E) anilina não substituída ($\text{X} = -\text{H}$)."
        ],
        "gabarito": "B",
        "explicacao": "O grupo metoxila ($-\text{OCH}_3$) na posição para atua como forte grupo doador de elétrons por ressonância ($+M$). Ele injeta densidade de elétrons no anel benzênico, contrabalançando a deslocalização do par de elétrons do nitrogênio e aumentando a densidade eletrônica sobre o $-\text{NH}_2$, tornando a 4-metoxianilina a base mais forte do grupo."
    },
    {
        "id": "q27",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Acidez do Ácido Carbônico vs Fenol e Ácido Acético",
        "enunciado": "Considere os valores aproximados de $\text{p}K_a$: ácido acético ($\text{p}K_a \approx 4{,}8$), ácido carbônico ($\text{H}_2\text{CO}_3$, $\text{p}K_a \approx 6{,}4$) e fenol ($\text{p}K_a \approx 10{,}0$). Ao borbulhar gás carbônico ($\text{CO}_2$) em uma solução aquosa contendo fenolato de sódio ($\text{C}_6\text{H}_5\text{O}^-\text{Na}^+$), constata-se a precipitação de fenol puro. Esse resultado é justificado porque:",
        "alternativas": [
            "A) o fenol é um ácido mais forte que o ácido carbônico e expulsa o gás carbônico do meio.",
            "B) o ácido carbônico formado pela dissolução do $\text{CO}_2$ em água é um ácido mais forte que o fenol, doando prótons ao ânion fenolato e regenerando o fenol neutro insolúvel.",
            "C) o dióxido de carbono oxida o fenolato a ácido benzoico aquoso.",
            "D) o cátion sódio se sublima sob a pressão gasosa de $\text{CO}_2$.",
            "E) a água pura decompõe o anel benzênico por hidrólise alcalina forçada."
        ],
        "gabarito": "B",
        "explicacao": "Como o ácido carbônico ($\text{p}K_a \approx 6{,}4$) é consideravelmente mais ácido que o fenol ($\text{p}K_a \approx 10{,}0$), ele atua como doador de prótons para a base conjugada mais fraca (o ânion fenolato): $\text{C}_6\text{H}_5\text{O}^- + \text{H}_2\text{CO}_3 \rightleftharpoons \text{C}_6\text{H}_5\text{OH}\downarrow + \text{HCO}_3^-$, deslocando o equilíbrio e turvando a solução com fenol precipitado."
    },
    {
        "id": "q28",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Basicidade do Imidazol e Amortecedor Fisiológico",
        "enunciado": "O imidazol (heterociclo presente na cadeia lateral do aminoácido histidina) atua como o principal tampão fisiológico no interior das hemácias em pH sanguíneo normal ($7{,}4$), apresentando $\text{p}K_a$ de seu ácido conjugado em torno de $6{,}0$ a $7{,}0$. A capacidade do imidazol de aceitar e ceder prótons reversivelmente nessa faixa de pH decorre do fato de que:",
        "alternativas": [
            "A) possui dois átomos de nitrogênio no anel: um nitrogênio 'tipo pirrol' cujo par de elétrons faz parte do anel aromático e um nitrogênio 'tipo piridina' cujo par de elétrons está desimpedido em orbital $sp^2$ fora do sexteto aromático, cuja protonação gera um cátion imidazol com duas formas de ressonância perfeitamente equivalentes e aromáticas.",
            "B) degrada-se em formaldeído e amônia sob qualquer variação de temperatura biológica.",
            "C) perde elétrons de valência para os grupos fosfato do plasma celular.",
            "D) atua como um ácido mineral inorgânico de Arrhenius não tamponado.",
            "E) não admite formas de ressonância em meio aquoso isotônico."
        ],
        "gabarito": "A",
        "explicacao": "No anel do imidazol, o nitrogênio $\text{N}_1$ (ligado a $\text{H}$) contribui com seu par isolado para o sistema aromático de 6 elétrons. O nitrogênio $\text{N}_3$ porta seu par isolado em um orbital $sp^2$ livre. A protonação em $\text{N}_3$ gera o cátion imidazólio, que preserva integralmente a aromaticidade e reparte a carga positiva simetricamente entre os dois nitrogênios por ressonância, conferindo um $\text{p}K_a$ ideal para ação biológica."
    },
    {
        "id": "q29",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Acidez do Ácido Ciclopentadieno e Aromaticidade",
        "enunciado": "O ciclopentadieno ($\text{C}_5\text{H}_6$) é um hidrocarboneto neutro que exibe uma acidez excepcionalmente elevada ($\text{p}K_a \approx 16$), sendo tão ácido quanto o etanol e milhões de vezes mais ácido que o ciclopentano ($\text{p}K_a \approx 50$). Essa colossal propensão a ceder um próton fundamenta-se no fato de:",
        "alternativas": [
            "A) a desprotonação do carbono $sp^3$ gerar o ânion ciclopentadienila, uma espécie cíclica planar com 6 elétrons pi delocalizados que atende com rigor à Regra de Aromaticidade de Hückel ($4n+2$, com $n=1$), adquirindo tremenda energia de estabilização aromática.",
            "B) o anel de cinco membros sofrer tensão angular catastrófica na forma neutra.",
            "C) os átomos de hidrogênio estarem ligados por ligações iônicas ao oxigênio da água.",
            "D) o ciclopentadieno formar dímeros radicalares fotoquímicos insolúveis.",
            "E) ocorrer a emissão de radiação gama durante a quebra da ligação sigma."
        ],
        "gabarito": "A",
        "explicacao": "Ao perder um próton do carbono saturado $\text{CH}_2$, os dois elétrons remanescentes alojam-se em um orbital $p$ perpendicular. Esse par conjuga-se com as duas duplas ligações existentes, formando o ânion ciclopentadienila ($c-\text{C}_5\text{H}_5^-$), sistema cíclico completamente conjugado com 6 elétrons pi. Pela regra de Hückel ($4n+2 = 6$), ele é aromaticamente estável, impulsionando a acidez."
    },
    {
        "id": "q30",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Efeito de Ligação de Hidrogênio Intramolecular na Acidez",
        "enunciado": "Ao comparar a primeira constante de ionização ácida ($\text{p}K_{a1}$) entre o ácido 2-hidroxibenzoico (ácido salicílico, $\text{p}K_{a1} = 2{,}97$) e o ácido 4-hidroxibenzoico ($\text{p}K_{a1} = 4{,}58$), observa-se que o ácido salicílico é cerca de 40 vezes mais ácido. Essa superioridade ácida é explicada estruturalmente pela:",
        "alternativas": [
            "A) formação de uma ligação de hidrogênio intramolecular forte de seis membros entre a hidroxila fenólica em posição orto e o ânion carboxilato recém-formado, estabilizando preferencialmente a base conjugada.",
            "B) sublimação espontânea do isômero para na temperatura ambiente do ensaio.",
            "C) destruição do anel aromático benzenoide no ácido salicílico desprotonado.",
            "D) incapacidade do ácido 4-hidroxibenzoico de interagir com bases de Arrhenius.",
            "E) presença de grupos alquila doadores de elétrons na molécula orto."
        ],
        "gabarito": "A",
        "explicacao": "No ácido salicílico, o grupo $-\text{OH}$ fenólico situa-se contíguo à carboxila (posição orto). Após a perda do primeiro próton da carboxila, o ânion mono-carboxilato resultante é estabilizado por uma ponte de hidrogênio intramolecular com o hidrogênio da hidroxila adjacente, fechando um anel quase planar de 6 membros de altíssima estabilidade termodinâmica."
    },
    {
        "id": "q31",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Basicidade das Amidinas vs Aminas Simples",
        "enunciado": "As amidinas alifáticas simples, que contêm a estrutura funcional $\text{R}-\text{C}(=\text{NH})-\text{NH}_2$, apresentam valores de $\text{p}K_b$ em torno de $2$ a $3$, sendo bases consideravelmente mais fortes do que as aminas primárias convencionais ($\text{p}K_b \approx 3{,}5$ a $4{,}5$). O átomo de nitrogênio que é preferencialmente protonado e a causa da elevada basicidade são:",
        "alternativas": [
            "A) a protonação ocorre no nitrogênio $sp^3$ da função amino ($-\text{NH}_2$) com quebra da ligação dupla.",
            "B) a protonação ocorre no nitrogênio $sp^2$ da ligação dupla ($=\text{NH}$), pois o cátion amidínio resultante deslocaliza a carga positiva simetricamente entre os dois átomos de nitrogênio por ressonância.",
            "C) a protonação ocorre exclusivamente no carbono central com formação de carbocátions terciários.",
            "D) ambos os nitrogênios protonam-se simultaneamente repelindo a água do meio.",
            "E) a molécula se decompõe gerando cianeto livre que absorve os prótons do ácido."
        ],
        "gabarito": "B",
        "explicacao": "A protonação ocorre no nitrogênio imínico ($=\text{NH}$). O cátion amidínio resultante $[\text{R}-\text{C}(\text{NH}_2)_2]^+$ é excepcionalmente estável, pois a carga positiva fica distribuída de forma perfeitamente simétrica por ressonância entre dois átomos de nitrogênio equivalentes ($-\text{C}(=\text{N}^+\text{H}_2)-\text{NH}_2 \leftrightarrow -\text{C}(\text{NH}_2)=\text{N}^+\text{H}_2$), diminuindo drasticamente a energia do ácido conjugado."
    },
    {
        "id": "q32",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Acidez do Ácido Ascórbico (Vitamina C)",
        "enunciado": "O ácido L-ascórbico (vitamina C) é um ácido orgânico notável ($\text{p}K_a = 4{,}1$) que não possui nenhuma função ácido carboxílico ($-\text{COOH}$) em sua fórmula molecular. O hidrogênio ionizável responsável por esse caráter ácido acentuado e sua estabilização fundamentam-se:",
        "alternativas": [
            "A) na desprotonação da hidroxila da função enol, gerando um ânion enolato que deslocaliza sua carga negativa por ressonância através do sistema pi conjugado com o grupo carbonila da lactona cíclica.",
            "B) na quebra homolítica de ligações C-H da cadeia lateral de diol terminal.",
            "C) na acidez do anel aromático benzenoide ausente na molécula.",
            "D) na esterificação intramolecular contínua ativada por enzimas hepáticas.",
            "E) na ionização do éter cíclico tetraidrofurânico em meio aquoso concentrado."
        ],
        "gabarito": "A",
        "explicacao": "A vitamina C contém um grupamento endiol (dois grupos $-\text{OH}$ ligados a carbonos de uma ligação dupla $\text{C}=\text{C}$) conjugado com a carbonila de uma $\gamma$-lactona. A desprotonação da hidroxila enólica no carbono 3 gera um ânion enolato estabilizado por ressonância estendida sobre os oxigênios dos carbonos 1 e 3, conferindo acidez comparável à do ácido acético."
    },
    {
        "id": "q33",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Efeito do Solvente em Equilíbrios Ácido-Base Orgânicos",
        "enunciado": "Ao se transferir o ácido acético de um meio aquoso ($\text{p}K_a \approx 4{,}8$) para um solvente dipolar aprótico como o dimetilsulfóxido ($\text{DMSO}$), constata-se que o seu valor de $\text{p}K_a$ eleva-se dramaticamente para cerca de $12{,}3$ (o ácido torna-se muito mais fraco). A causa dessa enorme queda de força ácida em $\text{DMSO}$ reside no fato de:",
        "alternativas": [
            "A) os solventes apróticos não possuírem átomos de hidrogênio ligados a oxigênio ou nitrogênio, sendo incapazes de formar pontes de hidrogênio estabilizadoras para solvatar ânions pequenos e duros como o carboxilato, desestabilizando a base conjugada.",
            "B) o DMSO decompor os ácidos carboxílicos em metano e dióxido de enxofre.",
            "C) a constante dielétrica do DMSO ser infinitamente superior à da água pura.",
            "D) o ácido acético solidificar-se instantaneamente na presença de solventes com enxofre.",
            "E) ocorrer a protonação do carbono metílico impedindo qualquer ionização."
        ],
        "gabarito": "A",
        "explicacao": "A água é um solvente prótico excelente na solvatação de ânions por meio de pontes de hidrogênio fortes com o íon carboxilato ($\text{CH}_3\text{COO}^-$). O $\text{DMSO}$, sendo aprótico, solvata bem cátions mas solvata ânions com grande deficiência. Sem solvatação adequada, o ânion carboxilato fica muito instável em $\text{DMSO}$, deslocando o equilíbrio para a forma molecular não dissociada ($\text{p}K_a$ sobe de $4{,}8$ para $12{,}3$)."
    },
    {
        "id": "q34",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Acidez do Ácido Maleico vs Fumárico (pK1 e pK2)",
        "enunciado": "Os ácidos maleico (cis-butenodioico) e fumárico (trans-butenodioico) são isômeros geométricos que apresentam discrepâncias notáveis em suas duas constantes de ionização ácida sucessivas: o ácido maleico possui $\text{p}K_{a1} = 1{,}9$ e $\text{p}K_{a2} = 6{,}2$, enquanto o ácido fumárico possui $\text{p}K_{a1} = 3{,}0$ e $\text{p}K_{a2} = 4{,}4$. A razão pela qual o ácido maleico possui o menor $\text{p}K_{a1}$ e simultaneamente o maior $\text{p}K_{a2}$ é explicada por:",
        "alternativas": [
            "A) na primeira ionização do ácido maleico, a proximidade espacial das duas carboxilas cis viabiliza uma forte ligação de hidrogênio intramolecular que estabiliza o monoânion (diminuindo $\text{p}K_{a1}$); na segunda ionização, remover o segundo próton desse ânion requer quebrar essa ponte e acomodar duas cargas negativas contíguas sob forte repulsão eletrostática (aumentando $\text{p}K_{a2}$).",
            "B) o ácido maleico ser uma molécula linear não polar desprovida de dipolo.",
            "C) a ligação dupla do ácido fumárico quebrar-se espontaneamente durante a primeira desprotonação.",
            "D) a oxidação seletiva do isômero trans liberar íons hidreto que neutralizam o segundo ácido.",
            "E) ambos os ácidos ionizarem-se quantitativamente em etapa única concertada."
        ],
        "gabarito": "A",
        "explicacao": "No ácido maleico (*cis*), as carboxilas estão próximas. O primeiro ânion mono-desprotonado forma uma fortíssima ligação de hidrogênio intramolecular de 7 membros, diminuindo a energia livre e facilitando a saída do primeiro próton ($\text{p}K_{a1} = 1{,}9$). Porém, a saída do segundo próton exige quebrar essa ponte estável e colocar duas cargas negativas extremamente próximas, gerando repulsão coulômbica severa ($\text{p}K_{a2} = 6{,}2$). No fumárico (*trans*), as carboxilas estão distantes, sem ponte intramolecular."
    },
    {
        "id": "q35",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Basicidade de Espécies de Esponjas de Prótons",
        "enunciado": "O 1,8-bis(dimetilamino)naftaleno, comercializado sob o nome registrado de 'Esponja de Prótons', exibe basicidade gigantesca frente a prótons ($\text{p}K_a$ do ácido conjugado $\approx 12{,}3$), mas reage com extrema lentidão frente a eletrófilos volumosos como iodeto de metila. Esse comportamento singular decorre da:",
        "alternativas": [
            "A) atração magnética gerada pela corrente de anel do naftaleno.",
            "B) intensa repulsão estérica e eletrônica entre os dois pares de elétrons livres dos nitrogênios adjacentes na molécula neutra, a qual é aliviada pela captura de um próton pequeno que se aloja entre eles formando uma ponte de hidrogênio intramolecular simétrica de baixíssima energia.",
            "C) clivagem do anel naftalênico em dois fragmentos de benzeno voláteis.",
            "D) perda quantitativa de metilaminas por hidrólise ácida imediata.",
            "E) precipitação seletiva como sal de diazônio em qualquer solvente apolar."
        ],
        "gabarito": "B",
        "explicacao": "Na molécula neutra, os dois volumosos grupos $-\text{N}(\text{CH}_3)_2$ nas posições peri (1 e 8) do naftaleno sofrem colossal repulsão mútua entre seus pares de elétrons livres e grupos metila. Ao capturar um próton $\text{H}^+$, o próton encaixa-se perfeitamente no espaço intramolecular entre os dois nitrogênios, formando uma ligação de hidrogênio interna simétrica fortíssima que alivia o estresse estéreo-eletrônico."
    },
    {
        "id": "q36",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Acidez de Malonato de Dietila e Síntese Malônica",
        "enunciado": "O malonato de dietila ($\text{CH}_2(\text{COOCH}_2\text{CH}_3)_2$) é um éster amplamente utilizado na síntese orgânica malônica para a preparação de ácidos carboxílicos substituídos. A propriedade estrutural que permite ao malonato de dietila ser quantitativamente desprotonado por etóxido de sódio ($\text{NaOCH}_2\text{CH}_3$) em etanol é:",
        "alternativas": [
            "A) a insolubilidade dos ésteres etílicos em meio alcoólico anidro.",
            "B) a acentuada acidez dos hidrogênios do carbono metilênico central ($\text{p}K_a \approx 13{,}3$), cujo carbânion formado é estabilizado por ressonância com os dois grupos carbonila de éster vizinhos, sendo mais ácido que o etanol solvente ($\text{p}K_a \approx 16$).",
            "C) a formação de um complexo de coordenação octaédrico insolúvel com o sódio.",
            "D) a degradação térmica instantânea do malonato com ejeção de gás etileno.",
            "E) a presença de anéis aromáticos fundidos que blindam os elétrons sigma."
        ],
        "gabarito": "B",
        "explicacao": "O carbono central do malonato de dietila situa-se entre duas carbonilas de éster retiradoras de elétrons. Seu $\text{p}K_a \approx 13{,}3$ é expressivamente mais baixo que o do etanol ($\text{p}K_a \approx 16$). Assim, a base etóxido de sódio desprotona quantitativamente o malonato gerando o ânion enolato do éster malônico, nucleófilo chave na alquilação malônica."
    },
    {
        "id": "q37",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Efeito Mesomérico de Halogênios em Fenóis",
        "enunciado": "Ao se analisar a acidez dos monobromofenóis isoméricos, constata-se a seguinte ordem de $\text{p}K_a$: 2-bromofenol ($\text{p}K_a = 8{,}4$) < 3-bromofenol ($\text{p}K_a = 9{,}0$) < 4-bromofenol ($\text{p}K_a = 9{,}3$) < fenol puro ($\text{p}K_a = 10{,}0$). O fato de o 3-bromofenol (meta) ser mais ácido que o 4-bromofenol (para) deve-se ao fato de que:",
        "alternativas": [
            "A) na posição meta, o átomo de bromo opera exclusivamente por efeito indutivo retirador de elétrons ($-I$), enquanto na posição para o efeito mesomérico doador ($+M$) do par isolado do bromo opõe-se parcialmente à atração indutiva, reduzindo a estabilização da carga negativa do fenolato.",
            "B) o bromo na posição meta desprotona-se espontaneamente formando gás bromídrico.",
            "C) a posição para bloqueia fisicamente o acesso de qualquer base inorgânica.",
            "D) a rotação livre do anel aromático anula o dipolo molecular no isômero 3.",
            "E) o 4-bromofenol existe exclusivamente sob a forma de carbeno livre aquoso."
        ],
        "gabarito": "A",
        "explicacao": "Os halogênios possuem efeito indutivo retirador ($-I$, que aumenta a acidez) e efeito mesomérico doador ($+M$, que diminui a acidez). Na posição meta (3-bromofenol), o efeito mesomérico não consegue transferir elétrons para o carbono portador do oxigênio, atuando apenas o efeito $-I$ atrator. Na posição para, o efeito $+M$ deslocaliza elétrons para o carbono do oxigênio, neutralizando parte da atração indutiva e diminuindo a acidez."
    },
    {
        "id": "q38",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Acidez de Fenóis com Grupos Alquila",
        "enunciado": "Os cresóis (metilfenóis) apresentam acidez ligeiramente inferior à do fenol comum não substituído. Entre os isômeros do cresol, o p-cresol (4-metilfenol) exibe $\text{p}K_a \approx 10{,}26$, enquanto o fenol apresenta $\text{p}K_a \approx 9{,}95$. Essa diminuição da acidez provocada pelo grupo metila é atribuída:",
        "alternativas": [
            "A) ao efeito indutivo doador de elétrons ($+I$) e hiperconjugação do grupo alquila, que injetam densidade eletrônica no anel aromático, desestabilizando a carga negativa do ânion fenolato.",
            "B) à quebra de ligações pi induzida pela presença de hidrogênios saturados.",
            "C) à atração de van der Waals com o solvente apolar que inibe a saída de prótons.",
            "D) à conversão do grupo metila em carbocátion que neutraliza o oxigênio.",
            "E) à solidificação instantânea do p-cresol em soluções aquosas alcalinas."
        ],
        "gabarito": "A",
        "explicacao": "Grupos alquila (como o $-\text{CH}_3$) são fracos doadores de elétrons por efeito indutivo ($+I$) e por hiperconjugação com o sistema pi do anel. O aumento da densidade de carga no anel aromático desestabiliza a base conjugada fenolato (que já possui excesso de carga negativa), tornando o p-cresol um ácido mais fraco que o fenol comum."
    },
    {
        "id": "q39",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Trietanolamina e Efeito Indutivo de Heteroátomos na Basicidade",
        "enunciado": "Ao comparar a basicidade da trietilamina com a da trietanolamina ($[\text{N}(\text{CH}_2\text{CH}_2\text{OH})_3]$), observa-se que a trietanolamina é uma base consideravelmente mais fraca ($\text{p}K_b \approx 6{,}2$ vs $\text{p}K_b \approx 3{,}2$ da trietilamina). Essa pronunciada desativação da basicidade pelo grupo hidroxila terminal é explicada pelo:",
        "alternativas": [
            "A) efeito indutivo retirador de elétrons ($-I$) dos três átomos de oxigênio eletronegativos através das ligações sigma das cadeias etilênicas, diminuindo a densidade eletrônica sobre o par isolado do nitrogênio.",
            "B) consumo estequiométrico do nitrogênio por reações de combustão endotérmica.",
            "C) rompimento das ligações C-N com formação de amônia e etilenoglicol espontâneo.",
            "D) colapso estéreo-quântico dos orbitais de valência do oxigênio e do nitrogênio.",
            "E) aumento da basicidade de Bronsted conferido pelas pontes de hidrogênio livres."
        ],
        "gabarito": "A",
        "explicacao": "A introdução de três grupos hidroxila ($-\text{OH}$) altamente eletronegativos nas extremidades das cadeias etila gera um cumulativo efeito indutivo atrator de elétrons ($-I$). Esse efeito propaga-se pelas ligações sigma drenando densidade eletrônica do átomo de nitrogênio central, desestabilizando a formação do cátion amônio protonado e reduzindo a basicidade."
    },
    {
        "id": "q40",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Acidez do Cloreto de Alquilamônio",
        "enunciado": "Quando o sal inorgânico-orgânico cloreto de amônio ($\text{NH}_4\text{Cl}$) ou cloreto de etilamônio ($\text{CH}_3\text{CH}_2\text{NH}_3^+\text{Cl}^-$) é dissolvido em água pura a $25^\circ\text{C}$, a solução aquosa resultante apresenta caráter ácido ($\text{pH} < 7$). Esse comportamento hidrolítico ácido fundamenta-se:",
        "alternativas": [
            "A) na hidrólise do cátion alquilamônio ($\text{R}-\text{NH}_3^+$), que atua como ácido conjugado de Brønsted fraco, doando prótons para a água gerando íons hidrônio ($\text{H}_3\text{O}^+$), enquanto o íon cloreto atua como base espectadora inerte.",
            "B) na oxidação do íon cloreto a gás cloro elementar tóxico.",
            "C) na formação de hidróxido de etila insolúvel que precipita do meio.",
            "D) na quebra irreversível da molécula de água em gás hidrogênio atômico.",
            "E) na capacidade das aminas de atuarem como agentes redutores universais."
        ],
        "gabarito": "A",
        "explicacao": "O sal formado por uma base fraca (amina) e um ácido forte ($\text{HCl}$) sofre hidrólise do cátion amônio: $\text{R}-\text{NH}_3^+ + \text{H}_2\text{O} \rightleftharpoons \text{R}-\text{NH}_2 + \text{H}_3\text{O}^+$. O ânion cloreto ($\text{Cl}^-$) é a base conjugada extremamente fraca de um ácido forte, não sofrendo hidrólise perceptível, tornando a solução aquosa do sal nitidamente ácida."
    }
]

QUESTOES_DIFICEIS = [
    {
        "id": "q41",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Hiperacidez de Ácidos de Meldrum e Efeitos Conformacionais",
        "enunciado": "O ácido de Meldrum (2,2-dimetil-1,3-dioxano-4,6-diona) é um éster cíclico que exibe acidez extraordinariamente alta ($\text{p}K_a = 4{,}97$), sendo ordens de magnitude mais ácido que o malonato de dimetila acíclico correspondente ($\text{p}K_a \approx 15{,}9$) e apresentando força ácida comparável à de ácidos carboxílicos comuns. A justificativa conformacional rigorosa para essa impressionante discrepância de 11 unidades de pKa fundamenta-se:",
        "alternativas": [
            "A) na volatilidade do anel heterocíclico que sublima espontaneamente gerando íons hidreto.",
            "B) na rigidez conformacional do anel de dioxano de seis membros, que mantém os grupos carbonila travados na conformação s-trans (alinhados com as ligações C-H centrais) e no alívio de severas repulsões dipolares no estado neutro, enquanto no éster acíclico a conformação de menor energia é a s-cis desfavorável à deslocalização orbital do enolato.",
            "C) na presença de aromaticidade de Hückel de dezessete elétrons no anel de seis membros.",
            "D) na quebra térmica homolítica das duas ligações C-O liberando acetona gasosa estável.",
            "E) na decomposição fotoquímica irreversível induzida pela presença de hidrogênios terciários."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Análise conformacional do éster acíclico vs cíclico: No malonato de dimetila acíclico, as ligações dipolares das duas carbonilas minimizam a repulsão adotando uma conformação (Z,E) ou (E,E) na qual as ligações $\text{C}=\text{O}$ apontam em sentidos opostos, aumentando a barreira de sobreposição com o carbânion incipiente.\n- **Etapa 2:** Efeito conformacional e dipolo no ácido de Meldrum: No anel rígido de 1,3-dioxano-4,6-diona, as duas carbonilas são forçadas a manter os vetores de dipolo rigidamente paralelos e confinados em conformação (Z,Z). No estado neutro, isso impõe severa repulsão dipolar desestabilizadora; a desprotonação do carbono central alivia essa tensão dipolar e permite a sobreposição contínua ideal entre o orbital p do carbânion e os orbitais $\pi^*$ das duas carbonilas rigidamente alinhadas, impulsionando a acidez para $\text{p}K_a \approx 4{,}97$."
    },
    {
        "id": "q42",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Inversão de Acidez de Álcoois em Fase Gasosa vs Aquosa",
        "enunciado": "Em solução aquosa, a acidez dos álcoois alifáticos decresce com o aumento da cadeia alquila: $\text{metanol} > \text{etanol} > \text{isopropanol} > \text{terc-butanol}$ ($\text{p}K_a$ do terc-butanol $\approx 18$). Entretanto, experimentos clássicos de espectrometria de ressonância ciclotrônica de íons em fase gasosa revelaram que na ausência de solvente a ordem inverte-se completamente: $\text{terc-butanol} > \text{isopropanol} > \text{etanol} > \text{metanol}$. A explicação termodinâmica para essa inversão radical fundamenta-se:",
        "alternativas": [
            "A) na quebra homolítica de ligações simples que ocorre exclusivamente na fase vapor.",
            "B) no papel decisivo da polarizabilidade eletrônica intrínseca em fase gasosa (onde o volumoso grupo terc-butila dispersa a carga negativa sobre seus muitos elétrons de valência mais eficazmente) versus o papel dominante da solvatação aquosa em solução (onde o ânion terc-butóxido sofre severo impedimento estérico que bloqueia a aproximação de moléculas de água estabilizadoras).",
            "C) na formação de espécies aromáticas gasosas sob baixa pressão.",
            "D) na conversão de álcoois terciários em alcenos em fase gasosa.",
            "E) na ausência total de elétrons de valência nos álcoois primários em vácuo."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Análise da fase gasosa (polarizabilidade intrínseca): No vácuo, não há moléculas de solvente para solvatar os íons. A estabilidade do alcóxido depende da polarizabilidade intrínseca dos substituintes alquila. O grupo terc-butila possui 9 átomos de carbono e hidrogênio repletos de elétrons de valência polarizáveis, que se deslocam para afastar a densidade de carga do oxigênio, tornando o terc-butanol intrinsecamente mais ácido na fase gasosa.\n- **Etapa 2:** Análise em meio aquoso (efeito estérico de solvatação): Na água, a estabilização do alcóxido é dominada pela formação de pontes de hidrogênio com o solvente polar. O íon metóxido ($\text{CH}_3\text{O}^-$) é pequeno e totalmente desimpedido, permitindo intensa hidratação com múltiplas moléculas de água. Já o ânion terc-butóxido é cercado por três volumosas metilas que impedem estericamente a aproximação e empacotamento das moléculas de água, resultando em deficiente solvatação e revertendo a ordem de acidez."
    },
    {
        "id": "q43",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Basicidade das Poliaminas e Superbases DBU/DAP",
        "enunciado": "Bases orgânicas bicíclicas não nucleofílicas, como o DBU (1,8-diazabiciclo[5.4.0]undec-7-eno) e o DBN (1,5-diazabiciclo[4.3.0]non-5-eno), apresentam excepcional basicidade de Brønsted ($\text{p}K_a$ do ácido conjugado $\approx 12$ a $13{,}5$), sendo extensivamente empregadas para promover reações de eliminação E2 sem substituição competitiva. Essa superioridade termodinâmica de basicidade fundamenta-se:",
        "alternativas": [
            "A) no alívio de tensões de anel bicíclico que quebram a molécula em duas aminas primárias.",
            "B) na estrutura de amidina cíclica, na qual a protonação no nitrogênio $sp^2$ da imina gera um cátion amidínio cujas formas canônicas de ressonância deslocalizam a carga positiva entre os dois átomos de nitrogênio conjugados em um anel rígido sem perda conformacional.",
            "C) na destruição da nuvem de elétrons sigma dos ciclos saturados.",
            "D) na capacidade do DBU de doar elétrons de condução metálica direta ao solvente.",
            "E) na formação transitória de carbenos bicíclicos que capturam o próton em temperatura ambiente."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Identificação do sítio de protonação: O DBU contém um sistema de amidina conjugada em uma gaiola bicíclica. A protonação ocorre no átomo de nitrogênio imínico $sp^2$, que possui o par de elétrons direcionado para fora do anel.\n- **Etapa 2:** Estabilização por ressonância do cátion amidínio cíclico: O cátion formado $[\text{DBU}-\text{H}]^+$ é intensamente estabilizado por deslocalização de ressonância com o par de elétrons do outro átomo de nitrogênio amínico ($-\ddot{\text{N}}-\text{C}=\text{N}^+\text{H}- \leftrightarrow -\text{N}^+=\text{C}-\text{NH}-$). O travamento conformacional imposto pela estrutura bicíclica mantém os orbitais $p$ permanentemente alinhados para ressonância com baixíssimo custo entrópico, canalizando a basicidade para patamares extraordinários."
    },
    {
        "id": "q44",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Hiperacidez de Carbânions em Nitroalcanos e Equilíbrio Tautomérico",
        "enunciado": "O nitrometano ($\text{CH}_3\text{NO}_2$) possui hidrogênios com acentuado caráter ácido ($\text{p}K_a \approx 10{,}2$), reagindo prontamente com bases aquosas para formar sais solúveis estáveis. Ao se acidificar bruscamente uma solução alcalina de nitrometano a $0^\circ\text{C}$, isola-se transitoriamente uma espécie isomérica instável conhecida como 'forma aci' ou ácido nitrônico ($\text{CH}_2=\text{N}^+(\text{O}^-)-\text{OH}$), que apresenta $\text{p}K_a \approx 3{,}2$. Esse fenômeno comprova que:",
        "alternativas": [
            "A) a forma aci protonada no oxigênio é termodinamicamente mais estável que o nitrometano original.",
            "B) a desprotonação do nitrometano gera o ânion nitronato cuja densidade de carga negativa situa-se majoritariamente sobre os átomos de oxigênio do grupo nitro, fazendo com que a protonação cinética em meio ácido ocorra preferencialmente no oxigênio formando o ácido nitrônico aci de alta acidez antes da tautomeria lenta reversível de volta para o carbono.",
            "C) o grupo nitro decompõe-se espontaneamente em monóxido de nitrogênio e metanol.",
            "D) o carbono saturado do nitrometano perde elétrons por fissão heterolítica espontânea.",
            "E) a forma aci possui hibridização $sp$ linear que impede a reprotonação."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Estrutura de ressonância do ânion nitronato: Ao perder um próton do carbono, a carga negativa deslocaliza-se predominantemente sobre os dois oxigênios altamente eletronegativos do grupo nitro ($-\text{CH}_2-\text{NO}_2 \rightleftharpoons [\text{CH}_2=\text{NO}_2]^- \leftrightarrow \text{CH}_2=\text{N}^+(\text{O}^-)_2$).\n- **Etapa 2:** Controle cinético vs termodinâmico na protonação: Como a maior densidade eletrônica do ânion reside nos oxigênios, a protonação por ácidos fortes adicionados bruscamente a frio ocorre no oxigênio (produto cinético: ácido nitrônico aci, $\text{p}K_a \approx 3{,}2$). Essa espécie ácida tautomeriza-se lentamente ao longo do tempo para o isômero termodinâmico nitrometano (protonado no carbono, $\text{p}K_a \approx 10{,}2$)."
    },
    {
        "id": "q45",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Basicidade em Pirazóis e Imidazóis e Efeito de Posição dos Heteroátomos",
        "enunciado": "Ao comparar a basicidade do imidazol (1,3-diazol, $\text{p}K_a$ do ácido conjugado $\approx 7{,}0$) com a do pirazol (1,2-diazol, $\text{p}K_a$ do ácido conjugado $\approx 2{,}5$), verifica-se que o imidazol é cerca de 30.000 vezes mais básico que o pirazol. A causa dessa colossal superioridade básica do imidazol reside:",
        "alternativas": [
            "A) na ausência total de ligações pi aromáticas no anel do pirazol.",
            "B) no fato de que no pirazol os dois átomos de nitrogênio eletronegativos encontram-se em posições 1,2 adjacentes diretas, impondo forte efeito indutivo atrator ($-I$) de vizinhança e repulsão eletrostática mútua entre os pares isolados, desestabilizando o cátion protonado; no imidazol (posições 1,3), os nitrogênios encontram-se separados por um carbono, viabilizando ressonância simétrica perfeita e menor desestabilização indutiva.",
            "C) na sublimação instantânea do pirazol quando em contato com cátions hidrônio.",
            "D) na capacidade exclusiva do imidazol de formar ligações iônicas com o ar atmosférico.",
            "E) no fato de a protonação do pirazol quebrar a aromaticidade de Hückel do anel."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Efeito de vizinhança no pirazol (1,2-diazol): Os dois átomos de nitrogênio estão diretamente conectados por uma ligação covalente. A forte atração eletrônica indutiva ($-I$) de um nitrogênio vizinho sobre o outro reduz drasticamente a densidade eletrônica disponível e introduz repulsões de pares isolados, diminuindo a basicidade ($\text{p}K_a \approx 2{,}5$).\n- **Etapa 2:** Separação 1,3 e ressonância no imidazol: No imidazol, a intercalação de um átomo de carbono entre os dois nitrogênios elimina o efeito indutivo direto desfavorável e viabiliza a formação de um cátion imidazólio simétrico, no qual a carga positiva é compartilhada por ressonância com equivalente estabilidade entre ambas as posições nitrogenadas ($\text{p}K_a \approx 7{,}0$)."
    },
    {
        "id": "q46",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Hiperacidez de Ácidos de Escuárico e Aromático 2-Pi",
        "enunciado": "O ácido esquárico (3,4-di-hidroxiciclobut-3-eno-1,2-diona) é um ácido orgânico dicarboxílico cíclico que não possui nenhuma função carboxila ($-\text{COOH}$), mas exibe uma primeira ionização ácida extraordinariamente alta ($\text{p}K_{a1} \approx 1{,}5$ e $\text{p}K_{a2} \approx 3{,}4$), superando a maioria dos ácidos carboxílicos alifáticos. Essa elevada acidez é governada pelo fato de:",
        "alternativas": [
            "A) o dianion esquarato resultante da dupla desprotonação ser uma espécie perfeitamente simétrica e aromática de 2 elétrons pi delocalizados sobre um anel rígido de quatro membros, com a carga negativa uniformemente distribuída entre os quatro átomos de oxigênio equivalentes.",
            "B) o anel ciclobutênico explodir em monóxido de carbono ao entrar em contato com água.",
            "C) as hidroxilas do ácido esquárico realizarem ligações iônicas puras com o oxigênio atmosférico.",
            "D) a molécula atuar como superbase de Lewis que capta radicais livres de cloro.",
            "E) haver isomerização instantânea para ciclopentano planar em meio ácido concentrado."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Análise do diânion esquarato: A perda dos dois prótons das hidroxilas enólicas gera o diânion esquarato $[\text{C}_4\text{O}_4]^{2-}$.\n- **Etapa 2:** Aromaticidade e deslocalização quádrupla: Esse diânion possui geometria planar com simetria $D_{4h}$. As quatro ligações carbono-carbono apresentam comprimentos rigorosamente idênticos, e a carga negativa $-2$ é distribuída uniformemente entre os quatro oxigênios equivalentes. O sistema conjugado no anel comporta 2 elétrons pi delocalizados, atendendo à regra de Hückel de aromaticidade ($4n+2$, com $n=0$), conferindo colossal energia de ressonância estabilizadora à base conjugada."
    },
    {
        "id": "q47",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Basicidade das Fosfinas vs Aminas",
        "enunciado": "Ao comparar a basicidade de Brønsted entre a fosfina trimetílica ($(\text{CH}_3)_3\text{P}$) e a amina trimetílica ($(\text{CH}_3)_3\text{N}$) em solução aquosa diluída, verifica-se que a fosfina é uma base de Brønsted muito mais fraca ($\text{p}K_a$ do ácido conjugado $\approx 8{,}6$ vs $\approx 9{,}8$ da amina). No entanto, frente a ácidos de Lewis moles (como complexos de metais de transição $\text{Pd}^{0}$ e $\text{Pt}^{2+}$), a fosfina atua como base de Lewis incomparavelmente superior. Essa dualidade comportamental fundamenta-se:",
        "alternativas": [
            "A) no maior caráter s do par isolado do fósforo (que se aloja em orbitais quase puros $3s$, dificultando a doação ao próton duro $\text{H}^+$) combinado à sua alta polarizabilidade e presença de orbitais $d$ acessíveis ou orbitais $\sigma^*$ para retrodoação pi com metais de transição macios (Teoria HSAB de Pearson).",
            "B) na oxidação espontânea das fosfinas a gás hidrogênio atômico.",
            "C) na ausência de orbitais ligantes na molécula da trimetilfosfina.",
            "D) no fato de o fósforo ser infinitamente mais eletronegativo que o nitrogênio.",
            "E) na decomposição fotoquímica das fosfinas em vácuo criogênico."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Basicidade de Brønsted frente a $\text{H}^+$ (ácido duro): Nas fosfinas terciárias, o par de elétrons livres reside em um orbital com grande caráter $3s$, menos direcional e menos disponível para se sobrepor ao orbital $1s$ vazio do próton $\text{H}^+$ do que o par $sp^3$ da trimetilamina, tornando a fosfina menos básica frente a Brønsted.\n- **Etapa 2:** Basicidade de Lewis frente a metais macios (Teoria HSAB): O átomo de fósforo é do 3º período, possuindo grande raio atômico, alta polarizabilidade e orbitais expansivos (base mole). Ele interage fortemente com cátions de metais de transição moles e suporta retrodoação $\pi$ de elétrons do metal em seus orbitais $\sigma^*_{\text{P}-\text{C}}$, tornando as fosfinas os ligantes coordenantes de Lewis supremos na catálise organometálica."
    },
    {
        "id": "q48",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Acidez de Ácidos Carboxílicos Perfluorados (Ácido Trifluoroacético)",
        "enunciado": "O ácido trifluoroacético ($\text{CF}_3\text{COOH}$, TFA) é um ácido carboxílico de extraordinária força ácida ($\text{p}K_a \approx 0{,}23$), sendo mais de $30.000$ vezes mais ácido que o ácido acético comum ($\text{CH}_3\text{COOH}$, $\text{p}K_a \approx 4{,}76$). A causa da magnitude colossal dessa hiperacidez reside no fato de:",
        "alternativas": [
            "A) os três átomos de flúor doarem elétrons por efeito mesomérico direto para a carboxila.",
            "B) o efeito indutivo retirador de elétrons ($-I$) de três átomos de flúor altamente eletronegativos drenar drasticamente a densidade eletrônica da ligação C-C, polarizando a ligação O-H e dispersando a carga negativa do ânion trifluoroacetato sobre todo o volume molecular.",
            "C) a molécula de TFA dissociar-se liberando radicais livres de flúor que atacam a água.",
            "D) a ligação carbono-flúor sofrer hidrólise quantitativa gerando ácido fluorídrico.",
            "E) o grupo trifluorometila comportar-se como um anel aromático benzenoide."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Eletronegatividade extrema do flúor: Com valor de eletronegatividade igual a $4{,}0$, cada átomo de flúor polariza intensamente as ligações $\text{C}-\text{F}$.\n- **Etapa 2:** Efeito indutivo retirador cumulativo: O grupo $-\text{CF}_3$ atua como uma 'esponja eletrônica' colossal por efeito $-I$. Essa atração indutiva enfraquece a ligação $\text{O}-\text{H}$ e, fundamentalmente, estabiliza a base conjugada desprotonada dispersando a carga negativa do carboxilato por toda a estrutura da molécula, rebaixando o $\text{p}K_a$ para patamares de ácidos minerais fortes."
    },
    {
        "id": "q49",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Basicidade das Fosfazenas como Superbases Neutras",
        "enunciado": "As superbases de fosfazeno de Schwesinger (como a base $\text{P}_4-t-\text{Bu}$, com fórmula geral $[(t-\text{Bu}-\text{N}=\text{P}(\text{NMe}_2)_3)-...]$) representam algumas das bases neutras não iônicas mais poderosas da química orgânica, alcançando valores de $\text{p}K_a$ de seu ácido conjugado superiores a $42$ em acetonitrila (suficientes para desprotonar hidrocarbonetos extremamente fracos). A origem dessa excepcional força alcalina fundamenta-se na:",
        "alternativas": [
            "A) protonação em um nitrogênio imínico terminal, formando um cátion no qual a carga positiva resultante é deslocalizada por ressonância estendida sobre múltiplos átomos de nitrogênio e fósforo através de deslocalização sigma e pi em toda a rede molecular ramificada.",
            "B) emissão espontânea de nêutrons térmicos durante a captura de prótons.",
            "C) presença de anéis aromáticos de 14 elétrons pi fundidos.",
            "D) insolubilidade absoluta do reagente em qualquer líquido condutor.",
            "E) decomposição do reagente em fosfato inorgânico solúvel de alta energia."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Sítio de basicidade nas fosfazenas: As bases de fosfazeno possuem ligações duplas fósforo-nitrogênio ($\text{P}=\text{N}-\text{R}$) conjugadas com múltiplos grupos amino fosforilados ($-\text{P}(\text{NMe}_2)_3$). O nitrogênio imínico terminal atua como sítio básico de altíssima densidade eletrônica.\n- **Etapa 2:** Estabilização por hiper-ressonância do cátion fosfazênio: A protonação gera um cátion poliatômico volumoso no qual a carga positiva não fica localizada, mas sim dispersa e deslocalizada por ressonância sobre múltiplos centros de nitrogênio e fósforo ($-\text{P}=\text{N}^+-\text{H} \leftrightarrow -\text{P}^+-\text{NH}-$). O enorme volume molecular e a blindagem estérica impedem que o ânion emparelhado desestabilize o sistema, gerando superbases neutras solúveis em solventes apolares."
    },
    {
        "id": "q50",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Acidez de Fenóis com Substituintes Volumosos e Impedimento Estérico de Solvatação",
        "enunciado": "Ao se comparar a acidez em meio aquoso entre o fenol ($\text{p}K_a = 9{,}95$), o 2,6-dimetilfenol ($\text{p}K_a = 10{,}60$) e o 2,6-di-terc-butilfenol ($\text{p}K_a = 12{,}20$), observa-se um expressivo declínio da força ácida conforme aumenta o volume dos substituintes orto. Esse enfraquecimento acentuado da acidez com o aumento do tamanho dos grupos alquila é explicado por:",
        "alternativas": [
            "A) uma redução na massa atômica dos carbonos do anel aromático benzenoide.",
            "B) impedimento estérico de solvatação: os volumosos grupos terc-butila adjacentes à hidroxila blindam espacialmente o átomo de oxigênio do ânion fenolato, impedindo fisicamente que as moléculas de água do solvente se aproximem para formar ligações de hidrogênio estabilizadoras, desestabilizando intensamente a base conjugada.",
            "C) oxidação enérgica do anel benzênico a dióxido de carbono aquoso.",
            "D) formação preferencial de carbenos cíclicos tensionados em pH básico.",
            "E) quebra espontânea da ligação carbono-oxigênio com liberação de gás oxigênio."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Importância da solvatação no ânion fenolato: A estabilização de ânions oxigenados em solução aquosa depende criticamente da formação de uma densa camada de solvatação por pontes de hidrogênio com as moléculas de água do meio.\n- **Etapa 2:** Impedimento estérico de solvatação (efeito estéreo-inibidor): No 2,6-di-terc-butilfenol, os dois gigantescos grupos terc-butila ladeiam a função fenólica. Ao sofrer desprotonação, a carga negativa no oxigênio fica 'enclausurada' em uma cavidade estérica inacessível, impedindo que as moléculas polares de água se aproximem e formem pontes de hidrogênio. Sem solvatação, a base conjugada torna-se extremamente instável em água, rebaixando a acidez em mais de duas ordens de magnitude."
    },
    {
        "id": "q51",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Acidez do Tropileno e Formação de Carbocátions Aromáticos vs Carbânions Anti-aromáticos",
        "enunciado": "Enquanto o ciclopentadieno ($\text{C}_5\text{H}_6$) é um ácido extraordinariamente forte com $\text{p}K_a \approx 16$, o ciclo-hepta-1,3,5-trieno ($\text{C}_7\text{H}_8$, tropileno) é um ácido incrivelmente fraco com $\text{p}K_a > 36$. Por outro lado, a perda de um íon hidreto ($\text{H}^-$) do tropileno ocorre com facilidade colossal gerando o cátion tropílio ($\text{C}_7\text{H}_7^+$). A explicação teórica para o tropileno recusar a desprotonação ácida reside no fato de que:",
        "alternativas": [
            "A) a desprotonação do tropileno geraria o ânion ciclo-heptatrienila com 8 elétrons pi cíclicos conjugados, uma espécie anti-aromática ($4n$, com $n=2$) de extraordinária instabilidade eletrônica.",
            "B) o anel de sete membros ser incapaz de formar ligações covalentes com a água.",
            "C) os átomos de hidrogênio possuírem hibridização $sp$ permanente.",
            "D) o tropileno sofrer isomerização irreversível para eteno gasoso em meio básico.",
            "E) a constante de velocidade da reação de adição anular qualquer ionização ácida."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Análise da desprotonação (ânion ciclo-heptatrienila): A remoção de um próton $\text{H}^+$ do carbono $\text{CH}_2$ saturado introduz um par de elétrons no sistema conjugado, gerando um anel de 7 carbonos com 8 elétrons pi conjugados ($4n$, onde $n=2$). De acordo com a Teoria de Hückel e de Breslow, sistemas cíclicos planares com $4n$ elétrons pi são anti-aromáticos e possuem desestabilização quântica colossal, tornando a desprotonação termodinamicamente proibitiva ($\text{p}K_a > 36$).\n- **Etapa 2:** Contraste com a saída de hidreto (cátion tropílio): A retirada de um hidreto ($\text{H}^-$) deixa o carbono com orbital p vazio, gerando o cátion tropílio com 6 elétrons pi ($4n+2$, com $n=1$), espécie aromática de excepcional estabilidade."
    },
    {
        "id": "q52",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Acidez de Fenóis com Nitro em Meta vs Para",
        "enunciado": "Ao comparar a constante de acidez entre o 3-nitrofenol ($\text{m-nitrofenol}$, $\text{p}K_a = 8{,}36$) e o 4-nitrofenol ($\text{p-nitrofenol}$, $\text{p}K_a = 7{,}15$), observa-se que o isômero para é mais de 15 vezes mais ácido que o isômero meta. Essa diferença substancial de acidez entre posições no mesmo anel benzênico fundamenta-se:",
        "alternativas": [
            "A) no fato de que na posição para o grupo nitro participa diretamente da deslocalização por ressonância mesomérica ($-M$), gerando uma forma canônica adicional na qual a carga negativa do oxigênio fenolato é alojada diretamente sobre os oxigênios do grupo nitro; na posição meta, o grupo nitro é incapaz de participar de ressonância direta com a carga do fenolato, operando apenas por efeito indutivo ($-I$).",
            "B) na combustão instantânea do isômero meta em soluções alcalinas frias.",
            "C) na menor densidade molecular que o isômero para adquire na água.",
            "D) no fato de o isômero meta possuir ligações covalentes simples apolares C-N.",
            "E) na precipitação de nitrato de sódio quando o isômero para é desprotonado."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Ressonância no 4-nitrofenol (isômero para): A deslocalização da carga negativa do fenolato transfere elétrons para as posições orto e para do anel benzênico. Estando o grupo $-\text{NO}_2$ exatamente na posição para, a carga negativa atinge o carbono ligado ao nitrogênio, permitindo estender a ressonância até os átomos de oxigênio do grupo nitro, gerando uma estrutura de ressonância de estabilidade excepcional.\n- **Etapa 2:** Ausência de ressonância no 3-nitrofenol (isômero meta): No 3-nitrofenol, as formas canônicas de ressonância do fenolato colocam carga negativa nas posições 2, 4 e 6 do anel, NUNCA na posição 3 (meta). Assim, o grupo nitro na posição meta não pode participar da ressonância com a carga negativa, estabilizando o ânion unicamente por efeito indutivo atrator ($-I$), o que resulta em menor acidez que a forma para."
    },
    {
        "id": "q53",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Basicidade das Anilinas Fluoradas no Anel",
        "enunciado": "A pentafluoroanilina ($\text{C}_6\text{F}_5\text{NH}_2$) é uma amina aromática na qual todos os cinco hidrogênios do anel benzênico foram substituídos por átomos de flúor. Em solução aquosa, a pentafluoroanilina comporta-se como uma base incrivelmente fraca ($\text{p}K_b \approx 16{,}7$, comparável a amidas). Essa aniquilação quase completa da basicidade da anilina pelo flúor é explicada:",
        "alternativas": [
            "A) pelo colossal e cumulativo efeito indutivo retirador de elétrons ($-I$) exercido pelos cinco átomos de flúor altamente eletronegativos, que drena a densidade eletrônica do anel e do átomo de nitrogênio, desestabilizando dramaticamente o cátion amônio protonado.",
            "B) pela formação de ligações de hidrogênio intramoleculares insolúveis entre o flúor e o ar.",
            "C) pela quebra homolítica de radicais fenila em meio aquoso alcalino.",
            "D) pela conversão irreversível da anilina em gás nitrogênio molecular e teflon.",
            "E) pelo aumento da blindagem magnética quântica dos orbitais do nitrogênio."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** O flúor como átomo mais eletronegativo: A presença de cinco átomos de flúor ligados ao anel aromático cria um anel perfluorado de fortíssimo caráter atrator de elétrons por efeito indutivo ($-I$).\n- **Etapa 2:** Desestabilização do cátion pentafluoroanipróton: A atração eletrônica massiva retira densidade de elétrons do anel e do nitrogênio adjacente. Protonar esse nitrogênio geraria uma carga positiva adjacente a um centro profundamente empobrecido de elétrons, impondo enorme barreira termodinâmica e reduzindo a basicidade a patamares praticamente nulos em água."
    },
    {
        "id": "q54",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Acidez de Ácidos Dicarboxílicos e Efeito de Cadeia (Ácido Oxálico vs Malônico vs Succínico)",
        "enunciado": "Ao se analisar o primeiro valor de $\text{p}K_{a1}$ para a série homóloga dos ácidos dicarboxílicos alifáticos lineares: ácido oxálico ($\text{HOOC}-\text{COOH}$, $\text{p}K_{a1} = 1{,}23$), ácido malônico ($\text{HOOC}-\text{CH}_2-\text{COOH}$, $\text{p}K_{a1} = 2{,}83$) e ácido succínico ($\text{HOOC}-(\text{CH}_2)_2-\text{COOH}$, $\text{p}K_{a1} = 4{,}19$), observa-se um expressivo declínio da força ácida. A justificativa para a extraordinária acidez do ácido oxálico fundamenta-se:",
        "alternativas": [
            "A) no fato de que no ácido oxálico os dois grupos carboxila encontram-se diretamente conectados por ligação C-C sem nenhum carbono intermediário, permitindo que a segunda carboxila não dissociada exerça seu máximo efeito indutivo atrator de elétrons ($-I$) sobre a primeira carboxila, estabilizando com vigor máximo o ânion mono-oxalato.",
            "B) na formação de anéis aromáticos de cinco membros durante a ionização.",
            "C) na quebra térmica da ligação carbono-carbono com expulsão de monóxido de carbono.",
            "D) na sublimação do ácido oxálico na forma de cristais neutros de oxalato.",
            "E) na capacidade de o ácido succínico atuar como doador de elétrons pi."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** O grupo carboxila neutro como retirador de elétrons: O grupo $-\text{COOH}$ neutro possui o carbono carbonílico polarizado positivamente, atuando como um forte substituinte retirador de elétrons por efeito indutivo ($-I$).\n- **Etapa 2:** Efeito da distância nos ácidos dicarboxílicos: No ácido oxálico, os dois grupos $-\text{COOH}$ estão ligados diretamente entre si ($\text{distância} = 1\text{ ligação}$). O efeito $-I$ atrator da carboxila vizinha estabiliza vigorosamente o ânion mono-oxalato resultante da primeira ionização ($\text{p}K_{a1} = 1{,}23$). Conforme se inserem grupos metileno intermediários no malônico ($-\text{CH}_2-$) e succínico ($-(\text{CH}_2)_2-$), a distância aumenta e o efeito indutivo enfraquece exponencialmente, elevando o $\text{p}K_{a1}$ em direção aos valores de ácidos monocarboxílicos comuns ($\approx 4{,}8$)."
    },
    {
        "id": "q55",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Basicidade de N-Óxidos e Aminas Oxidadas",
        "enunciado": "A oxidação da piridina com ácido peroxiacético fornece o N-óxido de piridina ($\text{C}_5\text{H}_5\text{N}^+-\text{O}^-$). Enquanto a piridina atua como uma base de Brønsted moderada em água ($\text{p}K_a$ do ácido conjugado $\approx 5{,}2$), o N-óxido de piridina é uma base de Brønsted extraordinariamente mais fraca ($\text{p}K_a$ do ácido conjugado $\approx 0{,}8$). Esse enfraquecimento do caráter básico decorre da:",
        "alternativas": [
            "A) perda permanente da aromaticidade do anel heterocíclico.",
            "B) presença da carga formal positiva permanente sobre o átomo de nitrogênio e da ligação dipolo $\text{N}^+-\text{O}^-$, na qual a protonação no oxigênio gera um cátion divalente $[\text{C}_5\text{H}_5\text{N}^+-\text{OH}]$ de altíssima energia com severa repulsão de carga positiva sobre o anel deficiente em elétrons.",
            "C) combustão do anel piridínico catalisada pelo perácido orgânico residual.",
            "D) transformação espontânea da molécula em anidrido acético gasoso.",
            "E) neutralização eletrostática de todos os elétrons pi por sais de sódio aquosos."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Estrutura eletrônica do N-óxido: O N-óxido de piridina é formalmente representado com carga positiva no átomo de nitrogênio e carga negativa no átomo de oxigênio ($\text{N}^+-\text{O}^-$).\n- **Etapa 2:** Desfavorabilidade da protonação: O átomo de nitrogênio não possui pares de elétrons livres disponíveis. A protonação deve ocorrer no oxigênio, formando a espécie hidroxi-piridínio protonada $[\text{C}_5\text{H}_5\text{N}^+-\text{OH}]$. Essa espécie possui carga positiva líquida retida em um anel aromático já fortemente empobrecido de elétrons pela presença do cátion nitrogênio quaternário, resultando em altíssima energia de ativação e acentuada labilidade ácida ($\text{p}K_a \approx 0{,}8$)."
    },
    {
        "id": "q56",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Acidez do Ácido Bórico com Dióis e Complexos Quirais",
        "enunciado": "O ácido bórico ($\text{B(OH)}_3$) é um ácido de Lewis muito fraco em água pura ($\text{p}K_a \approx 9{,}2$), atuando pela captura de um íon hidróxido da água e não pela doação direta de prótons de sua estrutura. No entanto, quando se adiciona glicerol, manitol ou etilenoglicol à solução aquosa de ácido bórico, o pH da mistura despenca drasticamente e o complexo passa a comportar-se como um ácido forte capaz de ser titulado com precisão por $\text{NaOH}$. Esse notável aumento de acidez deve-se à:",
        "alternativas": [
            "A) reação de esterificação cruzada cíclica com os dióis vicinais formando um complexo de borato quelado bicíclico estável que acomoda perfeitamente a geometria tetraédrica do boro com dispersão da carga negativa sobre múltiplos átomos de oxigênio (Efeito Quelação), liberando quantitativamente íons $\text{H}_3\text{O}^+$ no meio.",
            "B) oxidação violenta do boro metálico a gás diborano espontâneo.",
            "C) formação de precipitados de carbonato de boro insolúveis.",
            "D) quebra das ligações carbono-oxigênio do manitol liberando ácido fórmico concentrado.",
            "E) transformação do glicerol em acroleína tóxica com liberação de elétrons livres."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Mecanismo de acidez do ácido bórico: Em água pura, o boro planar $sp^2$ é um aceptor de par de elétrons (ácido de Lewis): $\text{B(OH)}_3 + 2\,\text{H}_2\text{O} \rightleftharpoons \text{B(OH)}_4^- + \text{H}_3\text{O}^+$, com constante de equilíbrio muito baixa ($\text{p}K_a \approx 9{,}2$).\n- **Etapa 2:** Efeito Quelação com dióis vicinais: Dióis como o manitol formam complexos cíclicos de borato bis-quelados de 5 membros extremamente estáveis com o ânion tetraédrico $[\text{B}(\text{diol})_2]^-$. A formação desse quelato é favorecida tanto entalpicamente quanto entropicamente (Efeito Quelação), deslocando o equilíbrio termodinâmico quase quantitativamente para a direita e abaixando o $\text{p}K_a$ para cerca de $4$ a $5$, permitindo a titulação volumétrica direta com hidróxido de sódio."
    },
    {
        "id": "q57",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Basicidade das Aminas Quirais e Indução Assimétrica",
        "enunciado": "A quinuclidina (1-azabiciclo[2.2.2]octano) é uma amina alifática terciária que apresenta basicidade excepcionalmente elevada ($\text{p}K_a$ do ácido conjugado $\approx 11{,}0$), sendo substancialmente mais básica que a trietilamina acíclica ($\text{p}K_a \approx 9{,}8$ em água). A causa para essa expressiva superioridade básica da quinuclidina reside no fato de:",
        "alternativas": [
            "A) a estrutura em gaiola bicíclica 'amarrar' rigidamente as três cadeias etilênicas para trás do átomo de nitrogênio, expondo frontalmente o par de elétrons livres sem nenhum impedimento estérico e eliminando totalmente o estresse conformacional de solvatação presente em aminas terciárias acíclicas flexíveis.",
            "B) o nitrogênio da quinuclidina sofrer inversão piramidal em velocidade superior à da luz.",
            "C) a quinuclidina polimerizar-se espontaneamente em fases polares condensadas.",
            "D) haver ressonância aromática contínua entre as três pontes saturadas da gaiola.",
            "E) a molécula desidratar o solvente etanólico liberando gás etileno puro."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Impedimento estérico nas aminas terciárias acíclicas: Na trietilamina $[\text{N}(\text{CH}_2\text{CH}_3)_3]$, a rotação livre dos três grupos alquila cria um volumoso escudo estéreo ao redor do nitrogênio, dificultando a aproximação e organização de moléculas de água de solvatação ao redor do cátion protonado.\n- **Etapa 2:** Travamento conformacional na quinuclidina: Na quinuclidina, as pontes bicíclicas encontram-se rigidamente travadas para trás do átomo de nitrogênio na cabeça de ponte. O par de elétrons livres fica permanentemente e totalmente exposto na face convexa, viabilizando rápida captura do próton e excelente solvatação aquosa, elevando o $\text{p}K_a$ para $11{,}0$."
    },
    {
        "id": "q58",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Acidez dos Ácidos Fenilacéticos e Efeito de Grupos Substituintes na Transmissão Indutiva",
        "enunciado": "Ao se medir o valor de $\text{p}K_a$ para uma série de ácidos fenilacéticos para-substituídos ($\text{p}-\text{X}-\text{C}_6\text{H}_4-\text{CH}_2\text{COOH}$), verifica-se que a influência dos substituintes na acidez é sensivelmente menor do que a observada na série dos ácidos benzoicos correspondentes ($\text{p}-\text{X}-\text{C}_6\text{H}_4-\text{COOH}$). A razão físico-química para essa atenuação da sensibilidade reacional fundamenta-se:",
        "alternativas": [
            "A) na interposição do grupo metileno ($-\text{CH}_2-$) saturado ($sp^3$) entre o anel aromático e a carboxila, o qual interrompe a sobreposição de orbitais pi e a transmissão por ressonância mesomérica ($\pm M$), permitindo a transmissão eletrônica exclusivamente através do efeito indutivo atenuado pela distância adicional.",
            "B) na volatilidade térmica superior dos derivados de ácido fenilacético.",
            "C) na destruição da planaridade do anel aromático pela presença da carboxila terminal.",
            "D) no consumo estequiométrico de prótons por quebra homolítica de ligações C-H alifáticas.",
            "E) na constante dielétrica constante de solventes aromáticos em meio alcalino."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Transmissão eletrônica em ácidos benzoicos: No ácido benzoico, o carbono carbonílico $sp^2$ está diretamente conectado ao anel benzênico $sp^2$, viabilizando a transmissão direta de efeitos mesoméricos ($\pm M$) e indutivos ($\pm I$) com alta sensibilidade aos substituintes (constante de sensibilidade de Hammett $\rho = 1{,}00$).\n- **Etapa 2:** O grupo metileno como isolante eletrônico pi: No ácido fenilacético, a presença do carbono metilênico $sp^3$ isola os elétrons pi do anel em relação ao carboxilato. Sem deslocalização por ressonância, os substituintes conseguem atuar apenas por efeito indutivo atenuado pela distância extra de duas ligações, reduzindo a constante de Hammett para $\rho \approx 0{,}49$ (sensibilidade mais do que cortada pela metade)."
    },
    {
        "id": "q59",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Hiperacidez de Carbânions em Trinitrometano e Cianofórmio",
        "enunciado": "O trinitrometano (nitrofórmio, $\text{HC}(\text{NO}_2)_3$) e o tricianometano (cianofórmio, $\text{HC}(\text{CN})_3$) são hidrocarbonetos tri-funcionalizados que apresentam valores de $\text{p}K_a$ negativos ($\text{p}K_a \approx 0{,}1$ e $-5{,}1$, respectivamente), comportando-se como ácidos fortes comparáveis aos ácidos sulfúrico e perclórico. Essa extraordinária hiperacidez de um hidrogênio ligado a carbono é justificada:",
        "alternativas": [
            "A) pela ação cumulativa de três grupos fortemente retiradores de elétrons ($-I$ e $-M$) sobre o mesmo átomo de carbono, permitindo que a carga negativa do carbânion seja massivamente dispersa por ressonância sobre seis átomos de oxigênio (no nitrofórmio) ou três átomos de nitrogênio (no cianofórmio), gerando ânions planares perfeitamente deslocalizados e simétricos.",
            "B) pela emissão de partículas alfa induzida pelo colapso das ligações carbono-nitrogênio.",
            "C) pela formação de ligações de coordenação metálica com a água pesada.",
            "D) pelo fato de o carbono central possuir carga nuclear nula no estado ionizado.",
            "E) pela insolubilidade do próton livre que se precipita na forma de gás metano puro."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Ação sinérgica de três grupos fortemente retiradores: A convergência de três substituintes retiradores intensos por efeito indutivo ($-I$) e mesomérico ($-M$), sejam grupos nitro ($-\text{NO}_2$) ou ciano ($-\text{C}\equiv\text{N}$), polariza fortemente a ligação $\text{C}-\text{H}$ central.\n- **Etapa 2:** Deslocalização planar nos heteroátomos eletronegativos: A desprotonação gera um carbânion planar com hibridização $sp^2$. No ânion nitrofórmio $[c-\text{C}(\text{NO}_2)_3]^-$, a carga negativa é deslocalizada por ressonância entre nada menos que 6 átomos de oxigênio de alta eletronegatividade. No ânion tricianometaneto $[c-\text{C}(\text{CN})_3]^-$, a carga é deslocalizada sobre três átomos de nitrogênio terminais lineares em simetria $D_{3h}$. Essa colossal estabilização torna os prótons mais ácidos que os de ácidos minerais fortes usuais."
    },
    {
        "id": "q60",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Basicidade em Complexos de Macrociclos Criptandos e Esferandos",
        "enunciado": "Os criptandos e esferandos (éteres-coroa bicíclicos nitrogenados macrocíclicos desenvolvidos por Jean-Marie Lehn e Donald Cram) são capazes de aprisionar prótons $\text{H}^+$ no interior de sua cavidade molecular tridimensional, atuando como superbases cinéticas excepcionalmente lentas para desprotonar. Ao se protonar o criptando [2.2.2] com ácido forte, forma-se o complexo cryptato interno $[\text{H}^+\subset\text{criptando}]$, no qual o próton encapsulado resiste ao contato com bases inorgânicas fortes concentradas ($\text{OH}^-$ aquoso a quente). A justificativa físico-química para essa blindagem e hiperestabilidade do complexo reside na:",
        "alternativas": [
            "A) desativação nuclear dos átomos de oxigênio por ressonância magnética nuclear.",
            "B) inclusão topológica tridimensional do próton no centro da cavidade macrocíclica esférica, onde ele é coordenado simultaneamente por pontes de hidrogênio e pares de elétrons de múltiplos átomos de nitrogênio e oxigênio voltados para o interior, enquanto a superfície hidrofóbica externa da molécula impede fisicamente que nucleófilos e bases aquosas atinjam o próton enclausurado.",
            "C) quebra homolítica de todas as pontes de etileno da gaiola macrocíclica sob ação de ácidos.",
            "D) transformação espontânea do criptando em grafite e água purificada.",
            "E) precipitação seletiva de sais de amônio poliméricos condutores insolúveis."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Topologia de inclusão em cavidade tridimensional: O criptando [2.2.2] possui uma cavidade interna tridimensional forrada por pares de elétrons de dois átomos de nitrogênio e seis átomos de oxigênio. Ao capturar o próton, a molécula adota a conformação endo-endo, encapsulando o $\text{H}^+$ no coração da gaiola macrocíclica.\n- **Etapa 2:** Efeito macrocíclico e barreira estérica de dessolvatação: O próton é coordenado simultaneamente por uma rede densa de interações polares internas. Para que uma base externa (como o $\text{OH}^-$) consiga remover esse próton, a base precisaria penetrar no interior da cavidade hidrofóbica ou o criptando precisaria abrir sua conformação termodinâmica de menor energia (uma barreira cinética e entrópica proibitiva), tornando a desprotonação do cryptato praticamente impossível sob condições moderadas."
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
    doc.append("# Lista de Exercícios: Caráter Ácido-Básico na Química Orgânica")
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
        
    print(f"\nCapítulo 13 (3ª Série) homologado com sucesso em: {DESTINO_FINAL}\n")

if __name__ == "__main__":
    main()

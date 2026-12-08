# -*- coding: utf-8 -*-
"""
Script de geração e homologação da Lista de Exercícios:
Capítulo 10: Reações de Substituição (Química III - 3ª Série EM)
Objeto: Reações de Substituição: Cisões Covalentes, Radicalar em Alcanos, Nucleofílica (SN1/SN2) e Eletrofílica Aromática (SEAr)
Habilidades BNCC: EM13CNT101, EM13CNT302, EM13CNT307
"""

import sys
import subprocess
from difflib import SequenceMatcher

DEST_PATH = "content/medio/3-serie/quimica/cap-10-reacoes-de-substituicao/ebooks/reacoes-de-substituicao-exercicios.md"

FRONTMATTER = """---
série: "3ª Série"
disciplina: "Química"
objeto_de_conhecimento: "Reações de Substituição: Cisões Covalentes, Substituição Radicalar em Alcanos, Substituição Nucleofílica (SN1 e SN2) e Substituição Eletrofílica Aromática (SEAr)"
ebook_fonte: "qui3-c10-obj1-substituicao-alcanos-haletos.md, qui3-c10-obj2-substituicao-eletrofilica-aromatica.md"
habilidades: ["EM13CNT101", "EM13CNT302", "EM13CNT307"]
total_exercicios: 60
distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"
status_revisao: "pendente"
---

# Lista de Exercícios: Reações de Substituição
"""

questoes = [
    # =========================================================================
    # NÍVEL BÁSICO (q01 a q20)
    # =========================================================================
    {
        "id": "q01",
        "dificuldade": "basico",
        "habilidade": "EM13CNT101",
        "objeto": "Cisões Covalentes",
        "enunciado": "A quebra simétrica de uma ligação covalente, na qual cada um dos átomos participantes retém um elétron do par compartilhado, gerando espécies eletricamente neutras com elétrons desemparelhados, é denominada:",
        "alternativas": {
            "A": "Cisão homolítica (homólise), que origina radicais livres.",
            "B": "Cisão heterolítica (heterólise), que gera íons carbocátion e carbânion.",
            "C": "Substituição eletrofílica aromática concertada.",
            "D": "Ionização iônica de Lewis em fase sólida.",
            "E": "Tautomeria prototrópica anel-cadeia."
        },
        "gabarito": "A",
        "explicacao": "Na homólise, a quebra simétrica reparte igualmente o par eletrônico entre os átomos ligantes ($\text{A}-\text{B} \to \text{A}^\bullet + \text{B}^\bullet$), produzindo radicais livres neutros e de alta reatividade."
    },
    {
        "id": "q02",
        "dificuldade": "basico",
        "habilidade": "EM13CNT101",
        "objeto": "Cisões Covalentes",
        "enunciado": "Na cisão heterolítica (heterólise) de uma ligação carbono-halogênio ($\text{C}-\text{Cl}$), o par de elétrons da ligação covalente permanece integralmente com o átomo de cloro por ser mais eletronegativo. Essa quebra assimétrica produz como espécies químicas:",
        "alternativas": {
            "A": "Um carbocátion com carga positiva sobre o carbono ($\text{C}^+$) e um ânion cloreto ($\text{Cl}^-$).",
            "B": "Dois radicais livres eletricamente neutros em ressonância.",
            "C": "Um carbânion negativo e um cátion cloro positivo de alta densidade.",
            "D": "Uma molécula gasosa de hidrogênio e um anel aromático.",
            "E": "Um sal metálico insolúvel desprovido de cargas elétricas."
        },
        "gabarito": "A",
        "explicacao": "Como o cloro é mais eletronegativo que o carbono ($\chi_{\text{Cl}} = 3,16 > \chi_{\text{C}} = 2,55$), ele atrai o par eletrônico na heterólise formando $\text{Cl}^-$, enquanto o carbono perde seu elétron tornando-se um carbocátion ($\text{C}^+$)."
    },
    {
        "id": "q03",
        "dificuldade": "basico",
        "habilidade": "EM13CNT302",
        "objeto": "Substituição Radicalar em Alcanos",
        "enunciado": "A reação de halogenação de alcanos sob ação de radiação ultravioleta ou calor é classificada mecanisticamente como uma reação de:",
        "alternativas": {
            "A": "Substituição radicalar em cadeia.",
            "B": "Adição eletrofílica bimolecular.",
            "C": "Eliminação unimolecular espontânea.",
            "D": "Substituição nucleofílica de segunda ordem.",
            "E": "Condensação aldólica cruzada."
        },
        "gabarito": "A",
        "explicacao": "A halogenação de alcanos (ex: cloração ou bromação) ocorre por mecanismo de radicais livres em cadeia, envolvendo três fases clássicas: iniciação fotoquímica, propagação e terminação."
    },
    {
        "id": "q04",
        "dificuldade": "basico",
        "habilidade": "EM13CNT302",
        "objeto": "Substituição Radicalar em Alcanos",
        "enunciado": "Em relação à facilidade de substituição de átomos de hidrogênio em alcanos por radicais livres, a ordem decrescente correta de reatividade é dada por:",
        "alternativas": {
            "A": "Hidrogênio terciário > hidrogênio secundário > hidrogênio primário > hidrogênio do metano.",
            "B": "Hidrogênio do metano > hidrogênio primário > hidrogênio secundário > hidrogênio terciário.",
            "C": "Hidrogênio primário > hidrogênio secundário > hidrogênio terciário.",
            "D": "Todos os átomos de hidrogênio possuem exatamente a mesma reatividade relativa.",
            "E": "Hidrogênio secundário > hidrogênio primário > hidrogênio terciário."
        },
        "gabarito": "A",
        "explicacao": "A saída do hidrogênio terciário gera um carbarradical terciário muito mais estável devido à hiperconjugação e ao efeito indutivo doador dos grupos alquila vizinhos; logo, a energia de ativação é menor e a reatividade é maior no carbono terciário."
    },
    {
        "id": "q05",
        "dificuldade": "basico",
        "habilidade": "EM13CNT302",
        "objeto": "Substituição Nucleofílica",
        "enunciado": "Um reagente nucleófilo (do grego *philos*, amigo do núcleo) caracteriza-se quimicamente por ser uma espécie que:",
        "alternativas": {
            "A": "Possui par de elétrons livres disponível para ser doado a um centro deficiente em elétrons (atuando como base de Lewis).",
            "B": "Apresenta orbital vazio buscando receber pares de elétrons de terceiros.",
            "C": "Possui carga positiva permanente em órbita circular deslocalizada.",
            "D": "Não interage com campos eletrostáticos por ser rigorosamente apolar.",
            "E": "Reage exclusivamente com halogênios gasosos na estratosfera."
        },
        "gabarito": "A",
        "explicacao": "Nucleófilos são espécies ricas em elétrons (ânions como $\text{OH}^-$, $\text{CN}^-$, $\text{I}^-$ ou moléculas neutras com pares isolados como $\text{H}_2\text{O}$ e $\text{NH}_3$) que atacam centros moleculares eletrofílicos deficientes em elétrons."
    },
    {
        "id": "q06",
        "dificuldade": "basico",
        "habilidade": "EM13CNT302",
        "objeto": "Substituição Nucleofílica",
        "enunciado": "A reação entre o bromoetano ($\text{CH}_3\text{CH}_2\text{Br}$) e uma solução aquosa diluída de hidróxido de sódio ($\text{NaOH}$) produz como compostos finais:",
        "alternativas": {
            "A": "Etanol ($\text{CH}_3\text{CH}_2\text{OH}$) e brometo de sódio ($\text{NaBr}$).",
            "B": "Eteno gasoso e hidreto de bromo.",
            "C": "Éter dietílico e gás hidrogênio.",
            "D": "Ácido etanoico e gás metano.",
            "E": "Acetato de etila e água pura."
        },
        "gabarito": "A",
        "explicacao": "O íon hidróxido ($\text{OH}^-$) atua como nucleófilo atacando o carbono polarizado positivamente do bromoetano e expulsando o brometo ($\text{Br}^-$) como grupo abandonador, em uma clássica substituição nucleofílica alifática gerando etanol."
    },
    {
        "id": "q07",
        "dificuldade": "basico",
        "habilidade": "EM13CNT101",
        "objeto": "Substituição Eletrofílica Aromática",
        "enunciado": "Diferentemente dos alcenos que realizam prontamente reações de adição, o benzeno reage preferencialmente por substituição eletrofílica aromática porque:",
        "alternativas": {
            "A": "A reação de substituição preserva a estabilidade de ressonância aromática do sexteto pi no anel benzênico final.",
            "B": "O benzeno não possui ligações duplas em nenhuma de suas formas de ressonância.",
            "C": "A adição quebraria ligações iônicas intramoleculares indestrutíveis.",
            "D": "Os átomos de carbono do benzeno não admitem hibridização do tipo sp2.",
            "E": "O benzeno decompõe-se espontaneamente na presença de qualquer catalisador."
        },
        "gabarito": "A",
        "explicacao": "Uma adição destruiria o sistema conjugado circular de 6 elétrons $\pi$ do benzeno, perdendo a extraordinária energia de estabilização aromática ($152\text{ kJ/mol}$). Na substituição, um hidrogênio é expelido como próton ($\text{H}^+$), regenerando integralmente o anel aromático."
    },
    {
        "id": "q08",
        "dificuldade": "basico",
        "habilidade": "EM13CNT307",
        "objeto": "Nitração do Benzeno",
        "enunciado": "Na nitração clássica do anel benzênico, utiliza-se a mistura sulfonítrica composta por ácido nítrico concentrado e ácido sulfúrico concentrado ($\text{HNO}_3 + \text{H}_2\text{SO}_4$). O papel fundamental do ácido sulfúrico nesse processo é:",
        "alternativas": {
            "A": "Atuar como catalisador ácido e desidratante gerando o eletrófilo ativo íon nitrônio ($\text{NO}_2^+$).",
            "B": "Atuar como agente redutor transformando o benzeno em ciclo-hexano.",
            "C": "Neutralizar os vapores tóxicos de dióxido de nitrogênio liberados no meio.",
            "D": "Substituir diretamente os hidrogênios do anel por grupos sulfonato.",
            "E": "Impedir que a temperatura da reação atinja vinte graus Celsius."
        },
        "gabarito": "A",
        "explicacao": "O ácido sulfúrico (ácido mais forte que o nítrico) protona o $\text{HNO}_3$, induzindo a eliminação de água e a geração do cátion nitrônio: $\text{HNO}_3 + 2\text{ H}_2\text{SO}_4 \rightleftharpoons \text{NO}_2^+ + \text{H}_3\text{O}^+ + 2\text{ HSO}_4^-$. O $\text{NO}_2^+$ é o eletrófilo potente que ataca o benzeno."
    },
    {
        "id": "q09",
        "dificuldade": "basico",
        "habilidade": "EM13CNT302",
        "objeto": "Halogenação do Benzeno",
        "enunciado": "A reação de cloração ou bromação do benzeno requer a presença de um ácido de Lewis como catalisador (por exemplo, $\text{FeCl}_3$, $\text{FeBr}_3$ ou $\text{AlCl}_3$). A função desse catalisador inorgânico é:",
        "alternativas": {
            "A": "Polarizar e clivar heteroliticamente a molécula de halogênio, gerando a espécie eletrofílica halogenante ativa ($\text{Cl}^+$ ou $\text{Br}^+$).",
            "B": "Fornecer elétrons pi adicionais para expandir o anel de seis membros.",
            "C": "Reduzir o solvente orgânico a gás metano puro.",
            "D": "Absorver a umidade para solidificar o benzeno na forma de cristais.",
            "E": "Evitar a emissão de radiação infravermelha pelo sistema reacional."
        },
        "gabarito": "A",
        "explicacao": "O halogênio neutro ($\text{Cl}_2$ ou $\text{Br}_2$) não é eletrofílico o suficiente para romper o sexteto aromático. O catalisador ácido de Lewis coordena-se a um dos átomos de halogênio ($\text{FeCl}_3 + \text{Cl}_2 \to [\text{FeCl}_4]^- \cdots \text{Cl}^+$), gerando o cátion halogênio eletrofílico altamente reativo."
    },
    {
        "id": "q10",
        "dificuldade": "basico",
        "habilidade": "EM13CNT101",
        "objeto": "Efeitos de Dirigência no Benzeno",
        "enunciado": "Grupos substituintes já presentes no anel benzênico afetam a velocidade da reação e a orientação espacial da entrada de um segundo grupo. Os grupos ativantes do anel benzênico orientam a substituição eletrofílica aromática preferencialmente para as posições:",
        "alternativas": {
            "A": "Orto e para (posições 2, 4 e 6).",
            "B": "Exclusivamente para a posição meta (posições 3 e 5).",
            "C": "Apenas para o carbono central do anel.",
            "D": "Para nenhuma posição, bloqueando totalmente a reação.",
            "E": "De modo aleatório e estatisticamente uniforme em todos os carbonos."
        },
        "gabarito": "A",
        "explicacao": "Grupos ativantes (como $-\text{OH}$, $-\text{NH}_2$, $-\text{OCH}_3$ e grupos alquila $-\text{R}$) doam densidade eletrônica ao anel por efeito mesomérico ou indutivo, aumentando a densidade de carga nas posições orto e para, orientando novos eletrófilos para essas posições."
    },
    {
        "id": "q11",
        "dificuldade": "basico",
        "habilidade": "EM13CNT101",
        "objeto": "Efeitos de Dirigência no Benzeno",
        "enunciado": "Qual dos seguintes grupos substituintes ligados ao anel benzênico atua como um desativante forte e orientador meta (meta-dirigente)?",
        "alternativas": {
            "A": "Grupo nitro ($-\\text{NO}_2$).",
            "B": "Grupo hidroxila ($-\\text{OH}$).",
            "C": "Grupo amino ($-\\text{NH}_2$).",
            "D": "Grupo metila ($-\\text{CH}_3$).",
            "E": "Grupo metóxi ($-\\text{OCH}_3$)."
        },
        "gabarito": "A",
        "explicacao": "O grupo nitro ($-\\text{NO}_2$) possui um átomo de nitrogênio com carga formal positiva ligado a oxigênios altamente eletronegativos, retirando elétrons do anel por efeito indutivo ($-I$) e por ressonância ($-M$), desativando o anel e direcionando novos ataques para a posição meta."
    },
    {
        "id": "q12",
        "dificuldade": "basico",
        "habilidade": "EM13CNT302",
        "objeto": "Reações de Friedel-Crafts",
        "enunciado": "A reação entre o benzeno e o cloreto de metila ($\text{CH}_3\text{Cl}$) em presença de tricloreto de alumínio anidro ($\text{AlCl}_3$) catalítico produz como produto orgânico principal o metilbenzeno (tolueno). Essa clássica reação orgânica é denominada:",
        "alternativas": {
            "A": "Alquilação de Friedel-Crafts.",
            "B": "Acilação de Friedel-Crafts.",
            "C": "Sulfonação aromática concentrada.",
            "D": "Halogenação fotoquímica radicalar.",
            "E": "Combustão incompleta catalítica."
        },
        "gabarito": "A",
        "explicacao": "A introdução de um grupo alquila (como o radical metil) no anel aromático mediante o uso de um haleto de alquila e um ácido de Lewis ($\text{AlCl}_3$) é formalmente conhecida como Alquilação de Friedel-Crafts."
    },
    {
        "id": "q13",
        "dificuldade": "basico",
        "habilidade": "EM13CNT302",
        "objeto": "Reações de Friedel-Crafts",
        "enunciado": "Na acilação de Friedel-Crafts, o benzeno reage com um haleto de acila (como o cloreto de etanoíla/acetila, $\text{CH}_3\text{COCl}$) catalisado por $\text{AlCl}_3$, formando como produto orgânico uma:",
        "alternativas": {
            "A": "Cetona aromática (acetofenona).",
            "B": "Mistura de alcanos lineares de cadeia longa.",
            "C": "Molécula de éter alifático simétrico.",
            "D": "Amina terciária insolúvel em água.",
            "E": "Amostra de grafite amorfo cristalino."
        },
        "gabarito": "A",
        "explicacao": "A reação com haletos de acila insere o grupo acila ($\text{R}-\text{C}=\text{O}$) no anel aromático através do cátion acílio ($\text{R}-\text{C}^+\equiv\text{O}$), produzindo cetonas aromáticas estáveis (ex: acetofenona, $\text{C}_6\text{H}_5-\text{CO}-\text{CH}_3$)."
    },
    {
        "id": "q14",
        "dificuldade": "basico",
        "habilidade": "EM13CNT101",
        "objeto": "Sulfonação do Benzeno",
        "enunciado": "A sulfonação do benzeno é realizada com ácido sulfúrico fumegante (óleo de vitríolo enriquecido com trióxido de enxofre gasoso, $\text{H}_2\text{SO}_4 + \text{SO}_3$). O produto orgânico formado nessa substituição eletrofílica é o:",
        "alternativas": {
            "A": "Ácido benzenossulfônico ($\text{C}_6\text{H}_5\text{SO}_3\text{H}$).",
            "B": "Sulfato de dimetila.",
            "C": "Etanotiol aromático purificado.",
            "D": "Ácido acético condensado.",
            "E": "Fenol monoinsaturado."
        },
        "gabarito": "A",
        "explicacao": "O eletrófilo $\text{SO}_3$ ataca o anel benzênico introduzindo o grupo ácido sulfônico ($-\\text{SO}_3\text{H}$), formando o ácido benzenossulfônico, matéria-prima para detergentes e corantes industriais."
    },
    {
        "id": "q15",
        "dificuldade": "basico",
        "habilidade": "EM13CNT302",
        "objeto": "Substituição Nucleofílica SN2",
        "enunciado": "O mecanismo de substituição nucleofílica bimolecular ($S_N2$) em haletos de alquila alifáticos caracteriza-se por ocorrer em uma única etapa elementar concertada, na qual:",
        "alternativas": {
            "A": "O ataque do nucleófilo e a saída do grupo abandonador acontecem simultaneamente por lados opostos da molécula, promovendo a inversão espacial de configuração.",
            "B": "Ocorre a formação prévia de um carbocátion planar estável em etapa lenta dissociativa.",
            "C": "Três radicais livres unem-se em um anel de cinco membros sob luz ultravioleta.",
            "D": "O grupo abandonador ataca a água gerando gases halogênios espontâneos.",
            "E": "A ligação dupla quebra-se em duas ligações simples por redução catódica."
        },
        "gabarito": "A",
        "explicacao": "A reação $S_N2$ é concertada: o nucleófilo ataca o carbono tetraédrico pelo lado dorsal (a $180^\circ$ do halogênio) ao mesmo tempo em que o grupo abandonador se afasta, passando por um estado de transição pentacoordenado e invertendo a geometria espacial (inversão de Walden)."
    },
    {
        "id": "q16",
        "dificuldade": "basico",
        "habilidade": "EM13CNT302",
        "objeto": "Substituição Nucleofílica SN1",
        "enunciado": "O mecanismo de substituição nucleofílica unimolecular ($S_N1$) é favorecido tipicamente em haletos de alquila terciários (como o cloreto de terc-butila). A etapa lenta determinante da velocidade desse processo consiste na:",
        "alternativas": {
            "A": "Ionização espontânea da ligação carbono-halogênio com saída do grupo abandonador e formação de um carbocátion planar intermediário estável.",
            "B": "Colisão simultânea de três moléculas de reagente em alta pressão atmosférica.",
            "C": "Substituição de hidrogênios gasosos por elétrons desemparelhados de bases fortes.",
            "D": "Inversão estereoquímica concertada com velocidade independente da temperatura.",
            "E": "Precipitação de cloreto de sódio na forma de cristais macroscópicos."
        },
        "gabarito": "A",
        "explicacao": "No mecanismo $S_N1$, a etapa lenta e unimolecular envolve apenas a quebra heterolítica da ligação $\text{C}-\text{X}$, liberando $\text{X}^-$ e gerando o carbocátion terciário plano ($sp^2$), estabilizado por hiperconjugação. O nucleófilo ataca apenas na etapa rápida subsequente."
    },
    {
        "id": "q17",
        "dificuldade": "basico",
        "habilidade": "EM13CNT101",
        "objeto": "Efeito de Halogênios no Benzeno",
        "enunciado": "Os halogênios ligados diretamente ao anel benzênico (como no clorobenzeno) exibem um comportamento de dirigência peculiar e atípico nas reações de substituição eletrofílica aromática: eles são:",
        "alternativas": {
            "A": "Desativantes do anel benzênico, mas com orientação orto-para dirigente.",
            "B": "Ativantes potentes com orientação estritamente meta dirigente.",
            "C": "Completamente inertes sem qualquer influência sobre o anel aromático.",
            "D": "Ativantes ultrarrápidos que forçam a polimerização espontânea do benzeno.",
            "E": "Desativantes com destruição imediata da aromaticidade sob aquecimento."
        },
        "gabarito": "A",
        "explicacao": "Os halogênios são eletronegativos e desativam o anel por efeito indutivo retirador de elétrons ($-I$). No entanto, seus pares de elétrons livres podem ser doados por ressonância ($+M$) para estabilizar o intermediário carbocátion nas posições orto e para, tornando-os os únicos desativantes orto-para dirigentes."
    },
    {
        "id": "q18",
        "dificuldade": "basico",
        "habilidade": "EM13CNT307",
        "objeto": "Síntese do TNT",
        "enunciado": "O trinitrotolueno (TNT), consagrado explosivo militar e industrial, é produzido quimicamente a partir do tolueno (metilbenzeno) por meio de três etapas sucessivas de:",
        "alternativas": {
            "A": "Nitração aromática com mistura sulfonítrica em temperaturas progressivamente mais elevadas.",
            "B": "Alquilação fotoquímica com gás metano sob pressão.",
            "C": "Hidrólise ácida total com desprendimento de ozônio.",
            "D": "Halogenação catalítica em presença de ferro metálico.",
            "E": "Desidratação de ésteres graxos com ácido acético concentrado."
        },
        "gabarito": "A",
        "explicacao": "O TNT é obtido pela nitração do tolueno: a metila orto-para dirigente facilita a primeira e a segunda nitração formando o 2,4-dinitrotolueno. A terceira nitração requer condições térmicas e sulfonítricas mais drásticas para superar a desativação do anel, inserindo o terceiro grupo nitro na posição 6 e gerando o 2,4,6-trinitrotolueno."
    },
    {
        "id": "q19",
        "dificuldade": "basico",
        "habilidade": "EM13CNT302",
        "objeto": "Síntese de Williamson",
        "enunciado": "A síntese de Williamson consiste na reação entre um alcóxido de sódio ($\text{R}-\text{O}^-\text{Na}^+$) e um haleto de alquila primário ($\text{R}'-\text{X}$), sendo amplamente utilizada para a preparação industrial e laboratorial de:",
        "alternativas": {
            "A": "Éteres simétricos e assimétricos via substituição nucleofílica bimolecular ($S_N2$).",
            "B": "Ácidos carboxílicos insaturados de cadeia ramificada.",
            "C": "Alcanos cíclicos de alta tensão angular de anel.",
            "D": "Aminas terciárias alifáticas solúveis em ácido diluído.",
            "E": "Aldeídos aromáticos conjugados voláteis."
        },
        "gabarito": "A",
        "explicacao": "Na síntese de Williamson, o íon alcóxido atua como um nucleófilo forte atacando o haleto de alquila não impedido estericamente em mecanismo $S_N2$, deslocando o haleto e formando ligações éter ($\text{R}-\text{O}-\text{R}'$)."
    },
    {
        "id": "q20",
        "dificuldade": "basico",
        "habilidade": "EM13CNT101",
        "objeto": "Intermediário de Wheland",
        "enunciado": "Na primeira etapa de uma reação de substituição eletrofílica aromática ($S_E\text{Ar}$), o ataque do anel benzênico ao eletrófilo potente forma um intermediário catiônico não aromático de alta energia denominado:",
        "alternativas": {
            "A": "Complexo sigma ($\sigma$) ou Intermediário de Wheland.",
            "B": "Radical livre metila centrado no carbono tetraédrico.",
            "C": "Carbânion deslocalizado com hibridização linear sp.",
            "D": "Dímero de éster cíclico com quatro oxigênios.",
            "E": "Complexo metálico quelato de coordenação quadrada."
        },
        "gabarito": "A",
        "explicacao": "O ataque dos elétrons $\pi$ do benzeno ao eletrófilo $\text{E}^+$ rompe a aromaticidade temporariamente, gerando o cátion ciclo-hexadienila estabilizado por ressonância entre três formas canônicas, denominado Complexo $\sigma$ ou Intermediário de Wheland."
    },

    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (q21 a q40)
    # =========================================================================
    {
        "id": "q21",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT302",
        "objeto": "Seletividade de Halogenação Radicalar",
        "enunciado": "Ao se submeter o 2-metilpropano (isobutano) à cloração fotoquímica a $25^\circ\text{C}$, obtém-se $64\\%$ de 1-cloro-2-metilpropano e $36\\%$ de 2-cloro-2-metilpropano. Já na bromação fotoquímica sob condições idênticas, obtém-se mais de $99\\%$ de 2-bromo-2-metilpropano. Essa expressiva disparidade de seletividade entre o cloro e o bromo decorre do fato de que:",
        "alternativas": {
            "A": "A abstração de hidrogênio pelo radical bromo é endotérmica, gerando pelo Postulado de Hammond um estado de transição tardio muito semelhante ao carbarradical terciário intermediário mais estável.",
            "B": "O cloro não reage com carbonos que contenham ramificações metila adjacentes.",
            "C": "O bromo é mais volátil que o cloro e evapora dos carbonos primários.",
            "D": "A cloração ocorre exclusivamente por substituição nucleofílica de segunda ordem.",
            "E": "O átomo de cloro sofre repulsão nuclear impedindo a ligação com carbonos terciários."
        },
        "gabarito": "A",
        "explicacao": "A etapa de abstração de hidrogênio por $\text{Br}^\bullet$ é endotérmica ($\Delta H > 0$); pelo Postulado de Hammond, o estado de transição ocorre tardiamente na coordenada de reação, assemelhando-se fortemente ao radical livre em formação. Como o radical terciário é muito mais estável que o primário, a energia de ativação para sua formação é muito menor, resultando em seletividade extrema ($>99\\%$ para o bromo)."
    },
    {
        "id": "q22",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT101",
        "objeto": "Dirigência e Síntese de Derivados Benzênicos",
        "enunciado": "Um químico deseja sintetizar o ácido 3-nitrobenzoico (*meta*-nitrobenzoico) com alto rendimento a partir do tolueno (metilbenzeno). Para garantir que o grupo nitro seja inserido na posição meta em relação à carboxila, a sequência cronológica correta das etapas reacionais deve ser:",
        "alternativas": {
            "A": "1º) Oxidação enérgica da cadeia lateral de metila a ácido carboxílico ($- \\text{COOH}$, grupo meta-dirigente); 2º) Nitração com mistura sulfonítrica concentrada.",
            "B": "1º) Nitração com mistura sulfonítrica; 2º) Oxidação enérgica com permanganato de potássio.",
            "C": "1º) Cloração catalítica com $\text{FeCl}_3$; 2º) Redução de Clemmensen.",
            "D": "1º) Sulfonação aromática; 2º) Reação com cianeto de sódio.",
            "E": "1º) Hidrogenação catalítica completa; 2º) Esterificação ácida."
        },
        "gabarito": "A",
        "explicacao": "A metila original do tolueno é orto-para dirigente. Se a nitração fosse realizada primeiro, formaria 2-nitrotolueno e 4-nitrotolueno. Para obter o produto *meta*, deve-se oxidar primeiro a metila a ácido carboxílico ($-\\text{COOH}$, que é desativante e meta-dirigente), para que a nitração subsequente ocorra obrigatoriamente na posição meta."
    },
    {
        "id": "q23",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT302",
        "objeto": "Substituição Nucleofílica e Solvente",
        "enunciado": "A reação entre o 1-bromobutano (haleto primário) e o cianeto de sódio ($\text{NaCN}$) ocorre por mecanismo $S_N2$. Ao se substituir o solvente prótico metanol por um solvente aprótico polar como o dimetilsulfóxido (DMSO), a velocidade da reação aumenta extraordinariamente (mais de mil vezes). Esse ganho cinético espetacular ocorre porque:",
        "alternativas": {
            "A": "O DMSO não forma ligações de hidrogênio com o ânion cianeto, mantendo-o 'desolvatado' e livre para atacar o substrato eletrofílico com energia de ativação muito menor.",
            "B": "O metanol destrói o brometo de sódio por combustão espontânea a frio.",
            "C": "O DMSO altera o mecanismo de reação transformando-o em adição eletrofílica.",
            "D": "O solvente aprótico quebra as ligações carbono-carbono do 1-bromobutano.",
            "E": "O cianeto de sódio só se dissolve em líquidos puramente apolares como o benzeno."
        },
        "gabarito": "A",
        "explicacao": "Em solventes próticos polares (como água e metanol), o ânion nucleofílico fica aprisionado em uma densa gaiola de pontes de hidrogênio, o que amortece sua nucleofilia. Solventes apróticos polares (como DMSO e acetona) solvatam apenas os cátions ($\text{Na}^+$), deixando os ânions 'nus', desolvatados e extremamente reativos na $S_N2$."
    },
    {
        "id": "q24",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT302",
        "objeto": "Rearranjo de Carbocátions em Friedel-Crafts",
        "enunciado": "Ao se tentar sintetizar o propilbenzeno através da alquilação de Friedel-Crafts do benzeno com 1-cloropropano em presença de $\text{AlCl}_3$, descobre-se que o produto majoritário obtido é, na verdade, o isopropilbenzeno (cumeno). O fenômeno mecanístico responsável por esse resultado inesperado é:",
        "alternativas": {
            "A": "O rearranjo de carbocátion via migração de hidreto ($\text{H}^-$), convertendo o carbocátion primário menos estável no carbocátion secundário mais estável antes do ataque ao anel.",
            "B": "A oxidação do anel benzênico provocada pelo cloreto de alumínio anidro.",
            "C": "A quebra homolítica de radicais livres secundários catalisada pela luz.",
            "D": "A dimerização espontânea do 1-cloropropano em hexano saturado.",
            "E": "A precipitação de polietileno amorfo na parede do frasco reacional."
        },
        "gabarito": "A",
        "explicacao": "O carbocátion propila primário formado inicialmente ($\text{CH}_3\text{CH}_2\text{CH}_2^+$) sofre rápida transposição de hidreto ($1,2\text{-shift}$): um próton com seu par de elétrons migra do carbono 2 para o carbono 1, gerando o carbocátion isopropila secundário ($\text{CH}_3\text{CH}^+\text{CH}_3$), mais estável por hiperconjugação, atacando o anel e formando o cumeno."
    },
    {
        "id": "q25",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT307",
        "objeto": "Acilação seguida de Redução para Alquilbenzenos",
        "enunciado": "Para sintetizar o propilbenzeno linear puro sem a ocorrência indesejada de rearranjos de carbocátions de Friedel-Crafts, a estratégia sintética clássica mais eficiente e consagrada na química orgânica consiste em:",
        "alternativas": {
            "A": "Acilação de Friedel-Crafts do benzeno com cloreto de propanoíla gerando a etil-fenil-cetona, seguida de redução do grupo carbonila por Clemmensen ($\text{Zn(Hg)} / \text{HCl}$) ou Wolff-Kishner.",
            "B": "Alquilação com 1-bromopropano a temperaturas superiores a $500^\circ\text{C}$ sob vácuo.",
            "C": "Reação direta de halogenação do benzeno seguida de queima com propano gasoso.",
            "D": "Adição de ácido sulfúrico concentrado em presença de hidreto de sódio aquoso.",
            "E": "Tautomeria forçada em meio básico saturado com hidróxido de potássio."
        },
        "gabarito": "A",
        "explicacao": "Na acilação com cloreto de acila ($\text{CH}_3\text{CH}_2\text{COCl}$), o intermediário é o cátion acílio ($\text{CH}_3\text{CH}_2\text{C}^+\equiv\text{O}$), estabilizado por ressonância com o oxigênio e imune a rearranjos de cadeia. A cetona intermediária é posteriormente reduzida ao hidrocarboneto de cadeia linear intacta via redução de Clemmensen."
    },
    {
        "id": "q26",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT101",
        "objeto": "Halogenação de Alquilbenzenos: Anel vs Cadeia Lateral",
        "enunciado": "O tolueno (metilbenzeno) pode reagir com cloro gasoso ($\text{Cl}_2$) sob duas condições reacionais distintas. Quando a reação é conduzida com catalisador $\text{FeCl}_3$ no escuro a frio, obtém-se o produto $X$; quando é conduzida sob aquecimento e irradiação luminosa ultravioleta ($h\nu$) na ausência de $\text{FeCl}_3$, obtém-se o produto $Y$. Os produtos $X$ e $Y$ são, respectivamente:",
        "alternativas": {
            "A": "$X$ é uma mistura de 2-clorotolueno e 4-clorotolueno (SEAr no anel) e $Y$ é o cloreto de benzila ($\text{C}_6\text{H}_5\text{CH}_2\text{Cl}$, substituição radicalar na cadeia lateral).",
            "B": "$X$ é o cloreto de benzila e $Y$ é o 3-clorotolueno.",
            "C": "$X$ é o clorobenzeno puro e $Y$ é o ciclo-hexano clorado.",
            "D": "$X$ e $Y$ são idênticos em todas as condições de laboratório.",
            "E": "$X$ é o ácido benzoico e $Y$ é o cloreto de benzoíla."
        },
        "gabarito": "A",
        "explicacao": "Com catalisador ácido de Lewis ($\text{FeCl}_3$) no escuro, ocorre Substituição Eletrofílica Aromática (SEAr) no anel benzênico nas posições orto e para (dirigidas pela metila). Sob irradiação UV ($h\nu$) e calor sem catalisador, o mecanismo é por radicais livres com quebra homolítica do cloro, atacando exclusivamente a cadeia lateral na posição benzílica altamente estável."
    },
    {
        "id": "q27",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT302",
        "objeto": "Estereoquímica de Reações SN1 e SN2",
        "enunciado": "Considere a substituição nucleofílica de um haleto de alquila secundário enantiomericamente puro com centro quiral. Ao se comparar o resultado estereoquímico dos produtos obtidos em uma via puramente $S_N2$ frente a uma via puramente $S_N1$, observa-se que:",
        "alternativas": {
            "A": "A via $S_N2$ transcorre com inversão completa de configuração (inversão de Walden), enquanto a via $S_N1$ resulta em racemização (formação de mistura de enantiômeros).",
            "B": "A via $S_N2$ gera mistura racêmica e a via $S_N1$ retém a configuração absoluta inicial.",
            "C": "Ambas as vias preservam rigorosamente a configuração estereoquímica inicial.",
            "D": "Ambas as vias geram exclusivamente alcinos sem centros de quiralidade.",
            "E": "A via $S_N1$ forma compostos meso e a $S_N2$ produz radicais livres aprisionados."
        },
        "gabarito": "A",
        "explicacao": "Na $S_N2$, o ataque dorsal a $180^\circ$ inverte como um guarda-chuva a geometria do carbono quiral (inversão de Walden). Na $S_N1$, a saída do grupo abandonador gera um carbocátion planar trigonal ($sp^2$) simétrico; o nucleófilo pode atacar com igual probabilidade por ambas as faces da molécula, levando à racemização."
    },
    {
        "id": "q28",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT101",
        "objeto": "Ativação e Desativação de Anéis Aromáticos",
        "enunciado": "Ao se comparar as velocidades de nitração eletrofílica aromática do anisol (metoxibenzeno), do benzeno e do nitrobenzeno sob as mesmíssimas condições reacionais de temperatura e concentração de mistura sulfonítrica, constata-se a seguinte ordem decrescente de reatividade:",
        "alternativas": {
            "A": "Anisol > benzeno > nitrobenzeno.",
            "B": "Nitrobenzeno > benzeno > anisol.",
            "C": "Benzeno > anisol > nitrobenzeno.",
            "D": "Nitrobenzeno > anisol > benzeno.",
            "E": "Anisol = benzeno = nitrobenzeno."
        },
        "gabarito": "A",
        "explicacao": "O grupo metóxi ($-\\text{OCH}_3$) possui par de elétrons livres que ressoa com o anel (efeito mesomérico doador $+M$), sendo um forte ativante que acelera a reação em relação ao benzeno. O grupo nitro ($-\\text{NO}_2$) retira elétrons por efeitos indutivo e mesomérico ($-I$ e $-M$), desativando fortemente o anel."
    },
    {
        "id": "q29",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT302",
        "objeto": "Qualidade do Grupo Abandonador em SN1 e SN2",
        "enunciado": "A eficiência de um grupo abandonador em reações de substituição nucleofílica alifática depende da estabilidade do ânion após ser expulso do substrato. Sabendo-se que bases fracas são excelentes grupos abandonadores, assinale a opção que apresenta a ordem correta de facilidade de saída entre os ânions haletos:",
        "alternativas": {
            "A": "$\\text{I}^- > \\text{Br}^- > \\text{Cl}^- > \\text{F}^-$.",
            "B": "$\\text{F}^- > \\text{Cl}^- > \\text{Br}^- > \\text{I}^-$.",
            "C": "$\\text{Cl}^- > \\text{F}^- > \\text{I}^- > \\text{Br}^-$.",
            "D": "$\\text{Br}^- > \\text{I}^- > \\text{F}^- > \\text{Cl}^-$.",
            "E": "Todos os quatro haletos são grupos abandonadores rigorosamente equivalentes."
        },
        "gabarito": "A",
        "explicacao": "O ácido iodídrico ($\text{HI}$) é o mais forte dos halogenídricos, o que significa que o ânion iodeto ($\text{I}^-$) é a base conjugada mais fraca e mais estável (maior raio atômico e melhor dispersão de carga). Portanto, a nucleofugacidade decresce na ordem: $\text{I}^- > \text{Br}^- > \text{Cl}^- > \text{F}^-$."
    },
    {
        "id": "q30",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT307",
        "objeto": "Substituição Nucleofílica Aromática (SNAr)",
        "enunciado": "Enquanto o clorobenzeno comum é inerte à substituição nucleofílica em condições brandas, o 1-cloro-2,4-dinitrobenzeno reage rapidamente com hidróxido de sódio aquoso a apenas $50^\circ\text{C}$ para produzir o 2,4-dinitrofenol. Essa drástica elevação de reatividade por Substituição Nucleofílica Aromática ($S_N\\text{Ar}$) via intermediário de Meisenheimer ocorre porque:",
        "alternativas": {
            "A": "Os fortes grupos nitro retiradores de elétrons nas posições orto e para dispersam eficazmente a carga negativa do carbânion intermediário de Meisenheimer por ressonância.",
            "B": "O cloro sofre oxidação espontânea transformando-se em gás ozônio purificado.",
            "C": "A reação transforma o benzeno em um cicloalcano totalmente saturado e solúvel.",
            "D": "Os grupos nitro doam pares de elétrons livres diretamente para o íon hidróxido.",
            "E": "O catalisador de ferro metálico dissocia todas as ligações de hidrogênio do meio."
        },
        "gabarito": "A",
        "explicacao": "Na $S_N\text{Ar}$ por adição-eliminação, o nucleófilo ataca o carbono portador do halogênio gerando o intermediário aniônico de Meisenheimer. A presença de grupos nitro fortemente retiradores de elétrons nas posições orto e para permite acomodar a carga negativa diretamente sobre os oxigênios dos grupos nitro, abaixando a energia de ativação e acelerando a reação."
    },
    {
        "id": "q31",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT101",
        "objeto": "Substituição Eletrofílica em Fenóis",
        "enunciado": "A reação do fenol com água de bromo ($\text{Br}_2$ em água) transcorre instantaneamente à temperatura ambiente sem a necessidade de nenhum catalisador ácido de Lewis, provocando a descoloração da solução e a formação de um precipitado branco característico constituído por:",
        "alternativas": {
            "A": "2,4,6-tribromofenol.",
            "B": "4-bromofenol exclusivamente.",
            "C": "Brometo de fenila puro.",
            "D": "Bromobenzeno e gás oxigênio.",
            "E": "Ácido bromídrico anidro em cristais."
        },
        "gabarito": "A",
        "explicacao": "O grupo hidroxila ($- \text{OH}$) é um ativante tão poderoso do anel benzênico (devido à intensa doação do par de elétrons por ressonância) que a bromação não cessa no produto mono-halogenado: ocorre a polibromação imediata em todas as posições ativadas (orto, para e orto'), gerando o 2,4,6-tribromofenol como precipitado branco insolúvel."
    },
    {
        "id": "q32",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT302",
        "objeto": "Impedimento Estérico em SN2",
        "enunciado": "A velocidade das reações de substituição nucleofílica do tipo $S_N2$ é governada fundamentalmente pelo impedimento estérico ao redor do carbono eletrofílico. Ordenando os seguintes substratos bromados em ordem decrescente de reatividade em via $S_N2$ com nucleófilo iodeto, obtém-se:",
        "alternativas": {
            "A": "Bromometano > bromoetano > 2-bromopropano > 2-bromo-2-metilpropano.",
            "B": "2-bromo-2-metilpropano > 2-bromopropano > bromoetano > bromometano.",
            "C": "2-bromopropano > bromometano > bromoetano > 2-bromo-2-metilpropano.",
            "D": "Bromoetano > bromometano > 2-bromo-2-metilpropano > 2-bromopropano.",
            "E": "Todos os quatro brometos reagem exatamente com a mesma taxa de velocidade."
        },
        "gabarito": "A",
        "explicacao": "Como o nucleófilo na $S_N2$ precisa aproximar-se da face oposta do carbono, quanto menos grupos volumosos estiverem ligados a esse carbono, menor será o impedimento estérico e mais rápida a reação. A reatividade decresce na ordem: metílico > primário > secundário > terciário (o qual é essencialmente inerte por $S_N2$)."
    },
    {
        "id": "q33",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT307",
        "objeto": "Alquilação da Anilina e Proteção de Grupo",
        "enunciado": "Ao se tentar realizar a acilação ou alquilação de Friedel-Crafts diretamente sobre a anilina (aminobenzeno) utilizando $\text{AlCl}_3$, a reação fracassa completamente e não ocorre a substituição no anel aromático. A razão para esse insucesso sintético reside no fato de que:",
        "alternativas": {
            "A": "O par de elétrons livres da amina atua como base de Lewis e coordena-se fortemente ao catalisador ácido de Lewis $\text{AlCl}_3$, convertendo o grupo amino em um cátion amônio fortemente desativante do anel.",
            "B": "A anilina evapora instantaneamente quando entra em contato com haletos de alquila.",
            "C": "O anel benzênico da anilina perde todas as suas ligações pi conjugadas na presença de alumínio.",
            "D": "O grupo amino sofre combustão espontânea liberando gás nitrogênio puro.",
            "E": "O $\text{AlCl}_3$ dissolve o núcleo benzênico transformando-o em grafite coloidal."
        },
        "gabarito": "A",
        "explicacao": "O grupo $-\text{NH}_2$ é uma base de Lewis nucleofílica que reage imediatamente com o catalisador $\text{AlCl}_3$ (ácido de Lewis forte): $-\text{NH}_2 + \text{AlCl}_3 \to -\text{NH}_2^+-\text{AlCl}_3^-$. A carga positiva gerada sobre o nitrogênio transforma-o em um substituinte meta-dirigente fortemente desativante, inativando o catalisador e paralisando a reação de Friedel-Crafts."
    },
    {
        "id": "q34",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT101",
        "objeto": "Reversibilidade da Sulfonação Aromática",
        "enunciado": "Diferentemente da nitração e da halogenação, a sulfonação do benzeno é uma reação de substituição eletrofílica aromática reversível. O ácido benzenossulfônico pode ser facilmente dessulfonado e regenerado em benzeno livre através do:",
        "alternativas": {
            "A": "Aquecimento do ácido benzenossulfônico em presença de vapor de água e ácido diluído a cerca de $100-150^\circ\text{C}$.",
            "B": "Resfriamento da mistura até a temperatura de liquefação do hélio sob vácuo.",
            "C": "Adição de permanganato de potássio básico a frio com luz ultravioleta.",
            "D": "Contato direto com hidrogênio gasoso e platina metálica a 1000 atmosferas.",
            "E": "Tratamento com solução concentrada de cloreto de sódio em meio apolar."
        },
        "gabarito": "A",
        "explicacao": "A sulfonação é um equilíbrio termodinâmico reversível: $\text{Ar}-\text{H} + \text{SO}_3 \rightleftharpoons \text{Ar}-\text{SO}_3\text{H}$. Para promover a reação inversa (dessulfonação), aquece-se o composto em meio aquoso ácido diluído; o excesso de água desloca o equilíbrio no sentido dos reagentes, removendo o grupo $-\text{SO}_3\text{H}$ e regenerando o anel aromático desprotegido."
    },
    {
        "id": "q35",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT302",
        "objeto": "Halogenação Alílica e Regioseletividade",
        "enunciado": "A reação do propeno com $N$-bromossuccinimida (NBS) sob irradiação luminosa diluída promove a bromação seletiva do alceno sem atacar a ligação dupla carbono-carbono, gerando o 3-bromoprop-1-eno (brometo de alila). Essa reação é altamente regiosseletiva porque:",
        "alternativas": {
            "A": "O radical livre alila intermediário formado pela abstração do hidrogênio alílico é fortemente estabilizado por ressonância com a ligação pi vizinha.",
            "B": "A ligação dupla impede a aproximação de qualquer átomo de bromo por repulsão estérica.",
            "C": "O bromo decompõe-se espontaneamente na presença de carbonos sp2.",
            "D": "A NBS atua como agente redutor convertendo a dupla em ligação tripla.",
            "E": "O carbono terminal perde elétrons transformando-se em um carbânion planar inerte."
        },
        "gabarito": "A",
        "explicacao": "Na bromação alílica com NBS, o hidrogênio retirado pertence ao carbono saturado $sp^3$ vizinho da dupla (posição alílica). O radical alila resultante ($\text{CH}_2=\text{CH}-\text{CH}_2^\bullet \leftrightarrow ^\bullet\text{CH}_2-\text{CH}=\text{CH}_2$) possui extraordinária estabilidade por deslocalização de elétrons $\pi$, favorecendo a substituição alílica frente à adição na dupla."
    },
    {
        "id": "q36",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT302",
        "objeto": "Substituição Nucleofílica com Retenção ou Inversão",
        "enunciado": "Ao se tratar o $(S)$-butan-2-ol com cloreto de tionila ($\text{SOCl}_2$) em presença de piridina como solvente básico, obtém-se o $(R)$-2-clorobutano. Por outro lado, quando a mesmíssima reação é realizada em éter dietílico puro sem piridina, obtém-se o $(S)$-2-clorobutano. Essa divergência de resultado estereoquímico decorre do fato de que:",
        "alternativas": {
            "A": "Na presença de piridina o mecanismo é $S_N2$ (ataque dorsal de cloreto com inversão), enquanto em éter anidro opera o mecanismo de substituição nucleofílica interna ($S_Ni$) com retenção de configuração.",
            "B": "O éter dietílico promove racemização térmica instantânea por quebra de ligações C-C.",
            "C": "A piridina quebra o carbono quiral transformando a molécula em um alceno aquiral.",
            "D": "Em éter o oxigênio evapora da molécula impedindo qualquer alteração estereoquímica.",
            "E": "O cloreto de tionila só é quiral quando dissolvido em bases inorgânicas fortes."
        },
        "gabarito": "A",
        "explicacao": "Sem base, o intermediário clorossulfito decompõe-se internamente via mecanismo $S_Ni$: o átomo de cloro é transferido pela mesma face onde estava o oxigênio, preservando a estereoquímica (retenção). Com piridina, a base remove o próton e libera íons cloreto livres ($\text{Cl}^-$), que realizam um ataque nucleofílico dorsal típico de $S_N2$ com inversão de configuração."
    },
    {
        "id": "q37",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT101",
        "objeto": "Dirigência em Derivados Dissubstituídos do Benzeno",
        "enunciado": "Considere o 4-metilfenol (*para*-cresol), que apresenta no anel aromático uma hidroxila ($- \\text{OH}$) na posição 1 e uma metila ($- \\text{CH}_3$) na posição 4. Ao se submeter essa substância à monocloração eletrofílica aromática com $\text{Cl}_2 / \text{FeCl}_3$, o produto majoritário formado terá o átomo de cloro inserido na posição:",
        "alternativas": {
            "A": "2 (posição orto em relação à hidroxila), pois o grupo hidroxila é um ativante muito mais potente do que o grupo metila e predomina no direcionamento.",
            "B": "3 (posição orto em relação à metila), pois a metila prevalece sobre o fenol.",
            "C": "4, provocando a expulsão do radical metila na forma de metano.",
            "D": "1, substituindo diretamente a hidroxila por cloro em via radicalar.",
            "E": "Em todas as posições com idêntico rendimento percentual de 25% cada."
        },
        "gabarito": "A",
        "explicacao": "Quando dois grupos ativantes competem pela orientação no anel, o grupo ativante mais forte governa a regiosseletividade. A hidroxila ($- \text{OH}$) ativa o anel por efeito mesomérico doador potente ($+M$) com elétrons livres, superando largamente a ativação mais fraca por efeito indutivo ($+I$) e hiperconjugação da metila. Portanto, o novo substituinte entra preferencialmente na posição orto em relação à hidroxila (posição 2)."
    },
    {
        "id": "q38",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT302",
        "objeto": "Competição entre Substituição e Eliminação",
        "enunciado": "A reação entre o 2-bromopropano (haleto secundário) e uma base/nucleófilo pode seguir vias competitivas de substituição ($S_N2$) ou eliminação ($E2$). Para maximizar a formação do produto de substituição (propan-2-ol) e minimizar a formação do alceno propeno, deve-se empregar:",
        "alternativas": {
            "A": "Um nucleófilo com boa nucleofilia e basicidade moderada em solução aquosa diluída a temperaturas baixas/moderadas.",
            "B": "Uma base muito forte, estericamente impedida e volumosa (como terc-butóxido de potássio) a quente.",
            "C": "Solvente puramente apolar em refluxo prolongado a $200^\circ\text{C}$.",
            "D": "Um ácido mineral concentrado saturado com gás cloro sob pressão.",
            "E": "Presença obrigatória de catalisador metálico de ferro anidro."
        },
        "gabarito": "A",
        "explicacao": "Reações de eliminação ($E2$) são favorecidas por bases fortes e volumosas (que sofrem impedimento estérico para atacar o carbono tetraédrico e preferem arrancar o próton vizinho) e por temperaturas elevadas (favorecimento entrópico, $\Delta S > 0$). Para favorecer a substituição em haletos secundários, usam-se temperaturas moderadas e espécies com boa nucleofilia."
    },
    {
        "id": "q39",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT101",
        "objeto": "Nitração do Benzoato de Metila",
        "enunciado": "O benzoato de metila ($\text{C}_6\text{H}_5\text{COOCH}_3$) possui um grupo éster ligado diretamente ao anel benzênico. Ao ser submetido à nitração com mistura sulfonítrica a $15^\circ\text{C}$, o produto orgânico isolado como majoritário é o:",
        "alternativas": {
            "A": "3-nitrobenzoato de metila (produto meta-nitrado).",
            "B": "2-nitrobenzoato de metila exclusivamente.",
            "C": "4-nitrobenzoato de metila puro.",
            "D": "Mistura equimolar de 2-nitro e 4-nitrobenzoato de metila.",
            "E": "Ácido benzoico puro com perda total do grupo éster."
        },
        "gabarito": "A",
        "explicacao": "O carbono carbonílico do grupo éster ligado diretamente ao anel benzênico possui densidade de carga parcial positiva ($\text{C}^{\delta+}$) devido à eletronegatividade do oxigênio. Ele atua como um substituinte desativante e meta-dirigente, orientando a entrada do grupo nitro para a posição 3 (*meta*)."
    },
    {
        "id": "q40",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT307",
        "objeto": "Poluição Ambiental por Halogenação e Dioxinas",
        "enunciado": "A cloração industrial de compostos fenólicos para fabricação de pesticidas e desinfetantes pode gerar subprodutos extremamente perigosos conhecidos como dioxinas (em especial a 2,3,7,8-tetraclorodibenzo-p-dioxina, TCDD). Essa contaminação ambiental constitui grave problema toxicológico porque as dioxinas:",
        "alternativas": {
            "A": "Apresentam altíssima estabilidade química e lipossolubilidade, acumulando-se no tecido adiposo de animais e provocando efeitos teratogênicos e cancerígenos por bioacumulação.",
            "B": "Dissolvem-se instantaneamente na água evaporando como vapor inofensivo.",
            "C": "São biodegradadas em poucas horas por bactérias comuns do solo.",
            "D": "Transformam-se espontaneamente em calcário mineral inofensivo.",
            "E": "Atuam como fertilizantes agrícolas enriquecendo o teor de fósforo do solo."
        },
        "gabarito": "A",
        "explicacao": "Dioxinas policloradas são compostos aromáticos halogenados altamente persistentes (POPs). Devido ao seu caráter hidrofóbico/lipofílico e à extrema inércia à degradação biológica, elas sofrem biomagnificação nas teias alimentares, atuando como potentes disruptores endócrinos e agentes cancerígenos."
    },

    # =========================================================================
    # NÍVEL DIFÍCIL (q41 a q60) - COM SCAFFOLDING OBRIGATÓRIO
    # =========================================================================
    {
        "id": "q41",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT302",
        "objeto": "Mecanismo Detalhado de Cloração Radicalar e Cinética",
        "enunciado": "A reação fotoquímica de monocloração do propano gasoso com cloro molecular a $25^\circ\text{C}$ produz $45\\%$ de 1-cloropropano e $55\\%$ de 2-cloropropano. Sabendo-se que o propano possui 6 átomos de hidrogênio primários e 2 secundários, calcule a reatividade relativa intrínseca de um hidrogênio secundário em relação a um primário na cloração fotoquímica a essa temperatura:",
        "alternativas": {
            "A": "Aproximadamente 3,7 vezes mais reativo; demonstrando que a estabilidade superior do carbarradical secundário supera amplamente a desvantagem estatística de haver três vezes menos hidrogênios secundários.",
            "B": "Exatamente 1,2 vezes mais reativo.",
            "C": "Cerca de 55 vezes mais reativo com relação direta à porcentagem.",
            "D": "Menos reativo (fator de 0,5) devido à barreira estérica do carbono secundário.",
            "E": "Idêntico (fator de 1,0) pois a cloração radicalar não distingue tipos de ligação C-H."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Cálculo das taxas por átomo de hidrogênio:\nO rendimento observado decorre do produto: $\\text{Rendimento} \\propto (\\text{Número de hidrogênios}) \\times (\\text{Reatividade relativa, } r)$.\nPara os hidrogênios primários ($1^\circ$): $6 \\times r_1 = 45\\% \\implies r_1 = 45 / 6 = 7,5$.\nPara os hidrogênios secundários ($2^\circ$): $2 \\times r_2 = 55\\% \\implies r_2 = 55 / 2 = 27,5$.\n- **Etapa 2:** Determinação da razão de reatividade relativa intrínseca:\n$$\\frac{r_2}{r_1} = \\frac{27,5}{7,5} \\approx 3,67$$\nCada hidrogênio secundário é aproximadamente 3,7 vezes mais reativo que um primário frente ao radical cloro a $25^\circ\text{C}$. Embora haja 3 vezes mais hidrogênios primários (fator estatístico 6:2), a maior velocidade de abstração do hidrogênio secundário compensa e faz com que o 2-cloropropano seja o produto majoritário."
    },
    {
        "id": "q42",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT101",
        "objeto": "Intermediário de Wheland e Estabilidade de Ressonância",
        "enunciado": "Na nitração eletrofílica aromática do tolueno (metilbenzeno), o ataque do cátion nitrônio ($\text{NO}_2^+$) na posição orto gera um Complexo sigma ($\sigma$) intermediário de Wheland que possui uma forma canônica de ressonância com estabilidade excepcional inexistente no ataque na posição meta. Descreva essa estrutura canônica e justifique por que o grupo metila é orto-para dirigente:",
        "alternativas": {
            "A": "O ataque orto (ou para) gera uma forma canônica na qual a carga positiva recai diretamente sobre o carbono que porta a metila, sendo fortemente estabilizada pelo efeito indutivo doador e pela hiperconjugação do grupo alquila; no ataque meta, a carga positiva nunca alcança o carbono da metila.",
            "B": "O ataque orto quebra a metila transformando-a em um grupo carboxila com perda de próton.",
            "C": "O ataque meta forma um carbocátion aromático perfeito com dez elétrons pi.",
            "D": "O grupo metila atua retirando densidade eletrônica por ressonância negativa desestabilizadora.",
            "E": "Na posição meta ocorre a formação de ligações de hidrogênio intramoleculares espontâneas."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Análise das formas de ressonância do ataque orto/para: Ao desenhar as três formas de ressonância do complexo de Wheland para o ataque orto (e para), uma dessas formas posiciona a carga positiva do anel exatamente sobre o átomo de carbono terciário ligado ao radical metil ($-\\text{C}^+(\\text{CH}_3)-$). Esse carbocátion terciário é intensamente estabilizado por efeito indutivo doador ($+I$) e hiperconjugação dos orbitais $\\sigma_{\\text{C}-\\text{H}}$ da metila.\n- **Etapa 2:** Comparação com o ataque meta: Nas três formas de ressonância do ataque na posição meta, a carga positiva distribui-se apenas pelos outros carbonos secundários do anel, nunca recaindo sobre o carbono ligado à metila. Logo, o estado de transição do ataque orto-para é de energia significativamente menor, direcionando a reação para orto e para."
    },
    {
        "id": "q43",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT101",
        "objeto": "Comportamento Anômalo dos Halogênios em SEAr",
        "enunciado": "O clorobenzeno é desativado frente à nitração aromática (reage mais lentamente que o benzeno), mas o produto majoritário obtido é uma mistura de *orto* e *para*-cloronitrobenzeno (orientação orto-para dirigente). Justifique de modo rigoroso e detalhado a coexistência desses dois comportamentos aparentemente contraditórios (desativante e orto-para dirigente):",
        "alternativas": {
            "A": "O efeito indutivo fortemente retirador de elétrons ($-I$) do cloro diminui a densidade eletrônica global do anel e eleva a energia de ativação de todas as posições (desativante); contudo, no ataque orto e para, o par de elétrons livres do cloro pode ser doado por ressonância ($+M$) gerando uma quarta forma canônica em que todos os átomos possuem octeto completo, estabilizando preferencialmente essas posições frente à posição meta.",
            "B": "O cloro perde seus elétrons de valência para o solvente ácido aquoso transformando o anel em um carbânion.",
            "C": "O efeito indutivo doador supera a ressonância tornando o clorobenzeno o anel mais reativo da química orgânica.",
            "D": "O cloro impede mecanicamente o ataque do eletrófilo nas posições meta por colisão de van der Waals.",
            "E": "A temperatura ambiente quebra a ligação carbono-cloro regenerando benzeno puro."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Desativação global por efeito indutivo: O cloro é muito eletronegativo ($\chi = 3,16$). Por efeito indutivo retirador através das ligações sigma ($-I$), ele suga densidade de elétrons do anel, tornando o benzeno halogenado um nucleófilo mais fraco e menos reativo que o benzeno desimpedido (desativante da velocidade global).\n- **Etapa 2:** Dirigência orto-para por ressonância mesomérica: Nos ataques nas posições orto e para, a carga positiva recai no carbono portador do cloro. O par de elétrons não ligante do orbital $p$ do cloro é doado para o carbono, formando uma ligação dupla transitória ($\text{C}=\text{Cl}^+$). Essa forma canônica extra tem grande estabilidade porque TODOS os átomos (incluindo o cloro e os carbonos) completam o octeto eletrônico. Como essa estabilização por ressonância é impossível no ataque meta, os ataques orto e para predominam."
    },
    {
        "id": "q44",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT302",
        "objeto": "Cinética e Efeito Isotópico Cinético em SEAr",
        "enunciado": "Na nitração do benzeno comum ($\text{C}_6\text{H}_6$) e do hexadeuteriobenzeno ($\text{C}_6\text{D}_6$, onde todos os hidrogênios foram substituídos por deutério, isótopo pesado $^{2}\text{H}$), medições cinéticas constatam que a velocidade de reação é rigorosamente idêntica ($k_{\text{H}} / k_{\text{D}} = 1,0$), indicando ausência de Efeito Isotópico Cinético primário. Esse fato experimental comprova conclusivamente que:",
        "alternativas": {
            "A": "A etapa determinante da velocidade (etapa lenta) da substituição eletrofílica aromática é o ataque inicial do eletrófilo para formar o complexo sigma de Wheland, e não o rompimento subsequente da ligação carbono-hidrogênio (ou carbono-deutério), que ocorre em etapa rápida.",
            "B": "A ligação carbono-deutério possui a mesmíssima energia de dissociação que a ligação carbono-hidrogênio.",
            "C": "O deutério é um elemento metálico que acelera reações fotoquímicas de adição.",
            "D": "A nitração é um processo concertado de uma única etapa sem formação de intermediários.",
            "E": "O ácido sulfúrico reage exclusivamente com nêutrons do núcleo de deutério."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Interpretação do Efeito Isotópico Cinético primário: A ligação $\text{C}-\text{D}$ é mais forte que a $\text{C}-\text{H}$ devido à menor energia de ponto zero do deutério. Se a quebra da ligação $\text{C}-\text{H}$ fizesse parte da etapa lenta determinante da velocidade, a reação do composto deuterado seria consideravelmente mais lenta ($k_{\text{H}}/k_{\text{D}} > 2$).\n- **Etapa 2:** Confirmação do perfil de duas etapas da SEAr: Como $k_{\text{H}}/k_{\text{D}} = 1,0$, a quebra da ligação $\text{C}-\text{H}$ ocorre em uma etapa rápida posterior. A etapa lenta (com maior barreira de energia de ativação) é estritamente o ataque do eletrófilo à nuvem $\pi$ com perda temporária de aromaticidade para formação do Complexo $\sigma$ de Wheland."
    },
    {
        "id": "q45",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT302",
        "objeto": "Solvólise e Mecanismo SN1 de Haletos de Alquila Alílicos e Benzílicos",
        "enunciado": "O cloreto de alila ($\text{CH}_2=\text{CH}-\text{CH}_2\text{Cl}$) e o cloreto de benzila ($\text{C}_6\text{H}_5\text{CH}_2\text{Cl}$) são haletos primários; contudo, quando aquecidos em água ou etanol puro (solvólise), eles reagem extraordinariamente mais rápido por mecanismo $S_N1$ do que o 1-cloropropano (que é inerte em via $S_N1$). A justificativa mecanística e termodinâmica para a elevada velocidade de ionização dos haletos alílicos e benzílicos reside no fato de que:",
        "alternativas": {
            "A": "A perda do ânion cloreto gera carbocátions alílicos e benzílicos primários excepcionalmente estáveis, cuja carga positiva é amplamente deslocalizada por ressonância com os elétrons pi adjacentes da dupla ligação ou do anel aromático.",
            "B": "O solvente prótico oxida o grupo abandonador cloreto em gás cloro molecular.",
            "C": "O carbono primário desses compostos sofre inversão de Walden instantânea por catálise ácida.",
            "D": "A aromaticidade do anel benzênico é destruída permanentemente na primeira etapa.",
            "E": "O oxigênio da água doa elétrons d vazios para estabilizar a cadeia saturada."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Formação e deslocalização do carbocátion alílico: A ionização do cloreto de alila gera o cátion $[\text{CH}_2=\text{CH}-\text{CH}_2^+ \leftrightarrow ^+\text{CH}_2-\text{CH}=\text{CH}_2]$. A carga positiva é compartilhada simetricamente entre dois carbonos através do sistema deslocalizado de 2 elétrons $\pi$, conferindo-lhe estabilidade comparável a um carbocátion secundário ou terciário comum.\n- **Etapa 2:** Deslocalização no cátion benzila: No carbocátion benzila ($\text{C}_6\text{H}_5-\text{CH}_2^+$), o orbital $p$ vazio do carbono benzílico conjuga-se com os orbitais $\pi$ do anel aromático. A carga positiva é deslocalizada por ressonância entre quatro formas canônicas (dispersando-se pelas posições orto e para do anel), rebaixando drasticamente a energia de ativação da etapa lenta de dissociação heterolítica $S_N1$."
    },
    {
        "id": "q46",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT302",
        "objeto": "Rearranjo de Neopentila em Reações SN1",
        "enunciado": "Quando o 1-bromo-2,2-dimetilpropano (brometo de neopentila, um haleto primário com carbono quaternário vizinho) é aquecido em etanol aquoso, a reação de substituição nucleofílica transcorre lentamente e gera como produto orgânico majoritário o 2-etóxi-2-metilbutano (um éter terciário), e não o éter neopentílico primário esperado. Avalie o mecanismo que rege essa transformação:",
        "alternativas": {
            "A": "A saída do brometo é acompanhada pela transposição simultânea de metila (migração 1,2-metil com par eletrônico), convertendo o carbocátion primário altamente impedido no carbocátion terciário termodinamicamente mais estável.",
            "B": "A reação transcorre por ataque dorsal SN2 no qual o etanol ataca o carbono quaternário central.",
            "C": "O etanol polimeriza o brometo de neopentila em polietileno de alta massa molar.",
            "D": "O grupo metila evapora na forma de gás metano por quebra homolítica no calor.",
            "E": "O brometo de neopentila quebra suas ligações formando um anel aromático de seis membros."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Impedimento estérico extremo: O brometo de neopentila ($(\\text{CH}_3)_3\text{C}-\text{CH}_2\text{Br}$) possui um carbono primário totalmente blindado por três volumosos grupos metila vizinhos, inviabilizando completamente qualquer ataque nucleofílico dorsal via $S_N2$.\n- **Etapa 2:** Dissociação e rearranjo 1,2 de metila: A perda do brometo assistida pelo solvente prótico ocorre simultaneamente à migração de um grupo metil com seu par de elétrons ($\text{CH}_3^-$) do carbono quaternário para o carbono primário deficiente (rearranjo de Wagner-Meerwein). O carbocátion gerado é terciário: $(\text{CH}_3)_2\text{C}^+-\text{CH}_2\text{CH}_3$ (o cátion *terc*-pentila). O etanol então ataca esse carbocátion terciário, produzindo o éter 2-etóxi-2-metilbutano."
    },
    {
        "id": "q47",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT101",
        "objeto": "Ipso-Substituição e Proteção com Sulfonação",
        "enunciado": "Na síntese orgânica de fármacos e intermediários aromáticos finos, o grupo ácido sulfônico ($- \\text{SO}_3\\text{H}$) é frequentemente utilizado como 'grupo bloqueador ou protetor' temporário no anel benzênico. Em uma rota sintética para preparar o 2-clorotolueno puro livre do isômero 4-clorotolueno a partir do tolueno, o papel estratégico da sulfonação seguida de dessulfonação é:",
        "alternativas": {
            "A": "Sulfonar o tolueno para ocupar a posição para (formando o ácido 4-metilbenzenossulfônico), clorar na posição 2 orto livre e desproteger removendo o grupo sulfônico por aquecimento em meio ácido aquoso diluído.",
            "B": "Destruir a metila para impedir a oxidação a ácido benzoico.",
            "C": "Transformar o anel benzênico em um alcano cíclico não reativo.",
            "D": "Inibir qualquer ataque nucleofílico de bases inorgânicas.",
            "E": "Converter o cloro em um radical livre altamente volátil."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Bloqueio da posição para: Como a metila do tolueno orienta para orto e para, a cloração direta gera uma mistura inseparável de 2-cloro e 4-clorotolueno. Introduzindo primeiro o grupo volumoso $-\text{SO}_3\text{H}$ sob condições termodinâmicas, ele se fixa exclusivamente na posição 4 (*para*).\n- **Etapa 2:** Cloração orto e dessulfonação protetora: Com a posição 4 bloqueada, a cloração subsequente com $\text{Cl}_2/\text{FeCl}_3$ só pode ocorrer na posição 2 (*orto*). Em seguida, o grupo sulfônico é removido quantitativamente por hidrólise ácida a quente (dessulfonação), liberando o 2-clorotolueno puro e com alto rendimento."
    },
    {
        "id": "q48",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT302",
        "objeto": "Halogenação Radicalar e Estabilidade de Radicais Livres",
        "enunciado": "A energia de dissociação de ligação carbono-hidrogênio ($\text{BDE}$) varia sensivelmente conforme o ambiente químico molecular: $\\text{C}-\\text{H}$ vinílica ($465\\text{ kJ/mol}$), $\\text{C}-\\text{H}$ do metano ($440\\text{ kJ/mol}$), $\\text{C}-\\text{H}$ primária ($420\\text{ kJ/mol}$), $\\text{C}-\\text{H}$ secundária ($400\\text{ kJ/mol}$), $\\text{C}-\\text{H}$ terciária ($390\\text{ kJ/mol}$) e $\\text{C}-\\text{H}$ benzílica ($375\\text{ kJ/mol}$). Correlacione esses valores termodinâmicos com a facilidade de quebra homolítica e a estabilidade dos carbarradicais formados:",
        "alternativas": {
            "A": "Menores energias de dissociação de ligação indicam que a quebra homolítica é termodinamicamente mais fácil e que o radical livre formado é mais estável; logo, o radical benzílico é o mais estável e fácil de formar, enquanto o radical vinílico é o mais instável.",
            "B": "Maiores energias de ligação indicam que o radical livre formado é infinitamente mais estável.",
            "C": "A estabilidade do carbarradical é independente da energia de quebra da ligação C-H.",
            "D": "O radical do metano é o mais estável de todos devido à ausência de outros carbonos.",
            "E": "A ligação C-H terciária exige mais energia térmica para ser rompida que a primária."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Relação inversa entre BDE e estabilidade do radical: Quanto menor a energia necessária para quebrar homoliticamente a ligação $\text{C}-\text{H}$ ($\text{BDE}$), menor é a barreira de energia de ativação e mais estável é o carbarradical livre gerado.\n- **Etapa 2:** Ordenamento de estabilidade dos carbarradicais: A ligação benzílica exige apenas $375\text{ kJ/mol}$ (o radical $\text{C}_6\text{H}_5-\text{CH}_2^\bullet$ é intensamente estabilizado por ressonância com o anel aromático). Seguem-se os radicais terciário ($390\text{ kJ/mol}$), secundário ($400\text{ kJ/mol}$) e primário ($420\text{ kJ/mol}$). O hidrogênio vinílico ($\text{C}=\text{C}-\text{H}$, em carbono $sp^2$) exige enormes $465\text{ kJ/mol}$, sendo extremamente difícil de cindir homoliticamente."
    },
    {
        "id": "q49",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT302",
        "objeto": "Reatividade de Haletos de Alquila em SN2: Efeito do Nucleófilo",
        "enunciado": "Em uma reação de substituição nucleofílica bimolecular ($S_N2$) conduzida em solvente prótico como a água, a nucleofilia dos ânions haletos segue a ordem: $\\text{I}^- > \\text{Br}^- > \\text{Cl}^- > \\text{F}^-$. No entanto, quando a mesmíssima reação é realizada em solvente aprótico polar como a acetona anidra, a ordem de nucleofilia inverte-se completamente para: $\\text{F}^- > \\text{Cl}^- > \\text{Br}^- > \\text{I}^-$. A razão fundamental para essa inversão na nucleofilia relativa reside no fato de que:",
        "alternativas": {
            "A": "Em solvente prótico, o íon fluoreto ($\text{F}^-$) minúsculo concentra alta densidade de carga e é fortemente enjaulado por ligações de hidrogênio (desativando-o), enquanto em solvente aprótico ele permanece 'desolvatado', tornando sua alta basicidade a força motriz determinante da nucleofilia.",
            "B": "O átomo de iodo evapora espontaneamente quando dissolvido em acetona pura.",
            "C": "O fluoreto quebra covalentemente as moléculas de acetona em meio básico anidro.",
            "D": "O solvente prótico anula o momento dipolar de todos os substratos halogenados.",
            "E": "O íon iodeto sofre oxidação eletroquímica a iodo sólido em solventes apróticos."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Efeito de solvatação em solventes próticos: Como o íon $\text{F}^-$ possui raio iônico pequeno, sua densidade superficial de carga é enorme. Na água, ele forma ligações de hidrogênio extraordinariamente fortes com as moléculas de solvente; para atuar como nucleófilo, essa densa concha de solvatação deve ser quebrada, o que exige alta energia e torna o $\text{F}^-$ o pior nucleófilo em meio prótico. O volumoso $\text{I}^-$, com nuvem polarizável e fraca solvatação, é o melhor nucleófilo aquoso.\n- **Etapa 2:** Efeito em solventes apróticos polares: Na acetona, não há hidrogênios ácidos para formar pontes com ânions. Todos os haletos ficam desolvatados ('ânions nus'). Sem o bloqueio estérico da esfera de hidratação, a nucleofilia passa a refletir diretamente a basicidade de Lewis intrínseca (força da atração eletrostática por prótons/núcleos), na qual o menor e mais básico ânion ($\text{F}^-$) ataca muito mais rápido que o $\text{I}^-$."
    },
    {
        "id": "q50",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT101",
        "objeto": "Nitração da Piridina vs Pirrol",
        "enunciado": "A piridina ($\text{C}_5\text{H}_5\text{N}$, anel aromático de seis membros com um nitrogênio) e o pirrol ($\text{C}_4\text{H}_5\text{N}$, anel aromático de cinco membros com um nitrogênio) exibem reatividades dramaticamente opostas frente à Substituição Eletrofílica Aromática ($S_E\text{Ar}$). Enquanto o pirrol é extremamente reativo e sofre nitração e halogenação em condições brandas, a piridina é extremamente inerte, exigindo temperaturas superiores a $300^\circ\text{C}$ e catalisadores agressivos para sofrer nitração (que ocorre exclusivamente na posição 3 meta). Avalie as estruturas eletrônicas desses heterociclos aromáticos e justifique essa discrepância:",
        "alternativas": {
            "A": "Na piridina, o átomo de nitrogênio eletronegativo retira elétrons do anel por indução e ressonância ('anel pi-deficiente') e é protonado no meio ácido gerando o cátion piridínio com carga positiva repelente; no pirrol, o par de elétrons do nitrogênio é doado para o anel de cinco membros ('anel pi-excessivo'), tornando-o extraordinariamente rico em elétrons e nucleofílico.",
            "B": "A piridina não possui aromaticidade e rompe-se na presença de qualquer ácido mineral.",
            "C": "O pirrol é uma substância iônica inorgânica desprovida de átomos de hidrogênio.",
            "D": "O anel de pirrol funde-se instantaneamente formando um dímero insolúvel.",
            "E": "A piridina reage exclusivamente por substituição radicalar fotoquímica na posição 2."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Desativação extrema da piridina: O nitrogênio $sp^2$ da piridina é mais eletronegativo que o carbono e atrai elétrons do anel ($\pi$-deficiente). Além disso, em meio fortemente ácido de nitração ($\text{HNO}_3/\text{H}_2\text{SO}_4$), o par de elétrons do nitrogênio é protonado gerando o íon piridínio ($\text{C}_5\text{H}_5\text{NH}^+$); a carga positiva formal desativa colossalmente o anel frente a novos eletrófilos positivos.\n- **Etapa 2:** Superativação do pirrol: No pirrol, o par de elétrons do nitrogênio participa obrigatoriamente do sexteto aromático de Hückel em um ciclo de apenas 5 átomos ($\pi$-excessivo, com densidade média de $1,2$ elétrons $\pi$ por átomo de anel). Essa riqueza eletrônica torna o pirrol milhões de vezes mais reativo que o benzeno em vias $S_E\text{Ar}$."
    },
    {
        "id": "q51",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT302",
        "objeto": "Substituição Nucleofílica com Participação de Grupo Vizinho (NGP)",
        "enunciado": "A hidrólise do 2-cloroetanol ($\text{Cl}-\text{CH}_2\text{CH}_2-\text{OH}$) em solução aquosa alcalina diluída ocorre cerca de $10^4$ vezes mais rápido do que a hidrólise do cloroetano ($\text{CH}_3\text{CH}_2\text{Cl}$) sob idênticas condições. Além disso, quando o substrato é opticamente ativo, a reação ocorre com completa retenção de configuração. Esse fenômeno cinético e estereoquímico é explicado pela:",
        "alternativas": {
            "A": "Participação de grupo vizinho (assistência anquimérica), na qual o oxigênio do grupo alcóxido desprotonado realiza um ataque nucleofílico intramolecular ultrarrápido formando um intermediário cíclico tenso de três membros (oxirano/epóxido), que é posteriormente aberto pelo nucleófilo externo.",
            "B": "Formação de ligações metálicas intramoleculares entre o cloro e o hidrogênio da água.",
            "C": "Combustão espontânea do cloroetano na presença de hidróxido de sódio a frio.",
            "D": "Aceleração fotoquímica que transforma a hidroxila em gás oxigênio na primeira etapa.",
            "E": "Inexistência de elétrons de valência desemparelhados nas moléculas de cloroetano."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Ataque intramolecular e assistência anquimérica: Em meio básico, o grupo $-\text{OH}$ é desprotonado formando o alcóxido ($-\text{O}^-$). O oxigênio carregado atua como um nucleófilo interno no mesmo esqueleto molecular, atacando o carbono vizinho pelo lado dorsal e expulsando o cloreto em uma etapa intramolecular muito rápida (cinética unimolecular favorecida entropicamente), fechando o anel epóxido (oxirano) com uma 1ª inversão de configuração.\n- **Etapa 2:** Abertura do anel epóxido: Em seguida, o íon hidróxido da água ataca o anel epóxido abrindo-o em uma 2ª inversão de configuração. Como a sequência envolve duas inversões sucessivas ($S_N2$ intramolecular seguida de $S_N2$ intermolecular), o resultado estereoquímico líquido é a completa RETENÇÃO de configuração e aceleração cinética maciça."
    },
    {
        "id": "q52",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT101",
        "objeto": "Substituição Eletrofílica no Naftaleno",
        "enunciado": "Ao se submeter o naftaleno ($\text{C}_{10}\text{H}_8$) à monocloração ou nitração eletrofílica aromática a temperaturas moderadas ($25^\circ\text{C}$), obtém-se quase que exclusivamente o isômero 1-substituído (posição alfa), sendo o isômero 2-substituído (posição beta) obtido em rendimento residual mínimo. A justificativa físico-química para essa expressiva regiosseletividade alfa reside na:",
        "alternativas": {
            "A": "Maior estabilidade do intermediário de Wheland no ataque alfa, que possui duas formas canônicas de ressonância com anel benzênico aromático totalmente preservado e intacto, enquanto no ataque beta apenas uma forma preserva a aromaticidade benzênica plena.",
            "B": "Incompatibilidade da posição beta com elementos do grupo 17 da tabela periódica.",
            "C": "Menor densidade eletrônica na posição alfa provocada por repulsão eletrostática.",
            "D": "Presença de ligações triplas lineares na posição beta do naftaleno.",
            "E": "Decomposição espontânea do anel aromático quando atacado na posição beta."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Comparação dos complexos de Wheland para o naftaleno: O intermediário de carbocátion que resulta do ataque eletrofílico na posição 1 ($\alpha$) possui 7 formas canônicas de ressonância no total. Crucialmente, duas dessas formas mantêm o anel benzênico adjacente com o sexteto aromático intacto ($152\text{ kJ/mol}$ de energia aromática preservada).\n- **Etapa 2:** Análise do complexo no ataque na posição 2 ($\beta$): No ataque beta, embora haja 6 formas de ressonância, apenas UMA forma canônica preserva o anel aromático vizinho intacto. Com duas estruturas de menor energia preservando o benzeno, o estado de transição alfa é significativamente mais baixo em energia livre de ativação ($\Delta G^\ddagger_\alpha < \Delta G^\ddagger_\beta$), canalizando o produto sob controle cinético quase que exclusivamente para o 1-substituído."
    },
    {
        "id": "q53",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT302",
        "objeto": "Mecanismo da Reação de Sandmeyer via Sais de Diazônio",
        "enunciado": "A substituição do grupo amino primário da anilina por halogênios ($\text{Cl}, \text{Br}$) ou cianeto ($\text{CN}$) diretamente no anel aromático não é viável por substituição nucleofílica convencional. A reação de Sandmeyer resolve esse desafio sintético convertendo primeiro a anilina em cloreto de benzenodiazônio ($[\text{C}_6\text{H}_5-\text{N}^+\equiv\text{N}]\text{Cl}^-$) a $0-5^\circ\text{C}$, seguido de tratamento com sais de cobre(I) ($\text{CuCl}, \text{CuBr}$ ou $\text{CuCN}$). O fator termodinâmico primordial que atua como força motriz colossal para essa substituição aromática reside na:",
        "alternativas": {
            "A": "Liberação irreversível e espontânea de gás nitrogênio molecular ($\text{N}_2$), uma molécula excepcionalmente estável com ligação tripla cuja expulsão confere tremendo ganho entálpico e entrópico ao processo.",
            "B": "Oxidação do cobre metálico a gás oxigênio puro que resfria a reação.",
            "C": "Quebra instantânea do anel aromático gerando uma cadeia acíclica saturada.",
            "D": "Formação de precipitados insolúveis de calcário na fase aquosa da reação.",
            "E": "Inexistência de elétrons de valência nos átomos de nitrogênio do sal de diazônio."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** O grupo diazônio como grupo abandonador supremo: O grupo $-\text{N}_2^+$ ligado ao carbono aromático é um dos melhores grupos abandonadores de toda a química orgânica. A ligação $\text{N}\equiv\text{N}$ possui energia colossal de $945\text{ kJ/mol}$.\n- **Etapa 2:** Força motriz termodinâmica: A saída de $\text{N}_2$ como gás gera enorme ganho entrópico ($\Delta S > 0$) e entálpico, impulsionando a clivagem da ligação carbono-nitrogênio mediada por transferência de elétron único via cobre(I) (mecanismo radicalar de Sandmeyer), inserindo o novo grupo no anel com rendimentos elevados."
    },
    {
        "id": "q54",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT101",
        "objeto": "Substituição Eletrofílica em Fenóis: Reação de Kolbe-Schmitt",
        "enunciado": "A síntese industrial do ácido salicílico (matéria-prima para a fabricação da aspirina) é realizada pelo processo de Kolbe-Schmitt, no qual o fenolato de sódio ($\text{C}_6\text{H}_5\text{O}^-\text{Na}^+$) seco é aquecido sob pressão de cerca de $100\text{ atm}$ de dióxido de carbono ($\text{CO}_2$) a $125^\circ\text{C}$, seguido de acidificação. Essa reação constitui um caso notável de substituição eletrofílica aromática em que:",
        "alternativas": {
            "A": "O ânion fenolato é um nucleófilo tão extraordinariamente ativado que consegue atacar o dióxido de carbono (um eletrófilo linear neutro relativamente fraco), formando regiosseletivamente o salicilato de sódio orto-carboxilado por quelação com o cátion sódio.",
            "B": "O dióxido de carbono dissolve o anel benzênico em monóxido de carbono e água.",
            "C": "O fenol sofre quebra homolítica fotoquímica com eliminação de gás cloro.",
            "D": "Ocorre a desidratação intermolecular dos anéis aromáticos formando anidridos insolúveis.",
            "E": "O cátion sódio atua como um ácido de Lewis que ioniza o benzeno a carbono grafite."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Reatividade do fenolato frente a eletrófilos fracos: O dióxido de carbono linear ($\text{O}=\text{C}=\text{O}$) possui carbono eletrofílico fraco, incapaz de reagir com benzeno comum. No entanto, a desprotonação do fenol gera o ânion fenolato, cuja densidade de elétrons $\pi$ no anel é hiperativada por efeito mesomérico doador do oxigênio desprotonado ($-\text{O}^-$).\n- **Etapa 2:** Regiosseletividade orto por quelação: O cátion sódio ($\text{Na}^+$) coordena-se simultaneamente ao oxigênio do fenolato e a um dos oxigênios do $\text{CO}_2$, atuando como uma ponte de quelação de 6 membros que orienta o ataque estritamente para a posição *orto*, produzindo o ácido salicílico após acidificação."
    },
    {
        "id": "q55",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT302",
        "objeto": "Mecanismo de Substituição Nucleofílica Aromática via Benzino",
        "enunciado": "Quando o clorobenzeno isotopicamente marcado com carbono-14 na posição 1 ($\text{C}_6\text{H}_5\text{Cl}$) é tratado com amideto de sódio ($\text{NaNH}_2$) em amônia líquida a $-33^\circ\text{C}$, obtém-se anilina como produto final. No entanto, a análise do produto revela que exatamente $50\\%$ da anilina possui o grupo $-\text{NH}_2$ ligado no carbono-14 marcado e os outros $50\\%$ possuem o $-\text{NH}_2$ no carbono 2 adjacente. Esse clássico experimento de rotulagem isotópica de Roberts (1953) comprovou que a reação ocorre via intermediário de:",
        "alternativas": {
            "A": "Benzino (desidrobenzeno), uma espécie altamente tenso e reativa contendo uma ligação tripla formal no anel de seis membros formada por eliminação e posterior adição.",
            "B": "Carbocátion fenila livre planar com carga positiva localizada em orbital sp.",
            "C": "Radical livre aromático que gira na velocidade do som na solução.",
            "D": "Complexo de Wheland protonado por amônia líquida saturada.",
            "E": "Dímero de bifenila simétrico sem anéis benzênicos."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Eliminação gerando o benzino: A base fortíssima amideto ($\text{NH}_2^-$) abstrai um hidrogênio do carbono orto (C2) com concomitante expulsão do cloreto do carbono C1 marcado com $^{14}\text{C}$. Isso forma o intermediário instável benzino, que possui uma ligação tripla formal entre C1 e C2 (gerada pela sobreposição lateral imperfeita de dois orbitais $sp^2$ no mesmo plano do anel).\n- **Etapa 2:** Adição nucleofílica com probabilidade equimolar: O íon $\text{NH}_2^-$ pode atacar o benzino tanto no carbono C1 quanto no C2 com rigorosamente a mesma probabilidade ($50\\%$ cada), seguido de protonação. A distribuição isotópica de $50:50$ comprovou o mecanismo de eliminação-adição via benzino."
    },
    {
        "id": "q56",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT302",
        "objeto": "Reação de Finkelstein e Solubilidade de Sais",
        "enunciado": "A reação de Finkelstein é um método eficiente para sintetizar iodetos de alquila primários a partir de cloretos ou brometos de alquila, utilizando iodeto de sódio ($\text{NaI}$) dissolvido em acetona pura anidra: $\\text{R}-\\text{Cl} + \\text{NaI} \\xrightarrow{\\text{acetona}} \\text{R}-\\text{I} + \\text{NaCl}_{\\text{(s)}} \\downarrow$. Embora a reação seja reversível em teoria, ela é conduzida até rendimentos próximos de $100\\%$ graças a um fator termodinâmico fundamentado no Princípio de Le Chatelier, que é:",
        "alternativas": {
            "A": "A insolubilidade do cloreto de sódio ($\text{NaCl}$) e do brometo de sódio ($\text{NaBr}$) em acetona, que precipitam como sólidos brancos assim que são formados, retirando continuamente os íons haleto da fase líquida e deslocando o equilíbrio irreversivelmente para os produtos.",
            "B": "A quebra homolítica de radicais livres induzida pela evaporação da acetona.",
            "C": "A oxidação irreversível do iodo a ácido periódico gasoso.",
            "D": "O aumento da temperatura da solução acima do ponto de fusão do vidro.",
            "E": "A perda de massa atômica do carbono na presença de sais alcalinos."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Solubilidade diferencial em solvente aprótico: O iodeto de sódio ($\text{NaI}$) é bastante solúvel em acetona devido ao grande raio atômico e à facilidade de dispersão do ânion iodeto. Em contrapartida, os sais $\text{NaCl}$ e $\text{NaBr}$ possuem retículos cristalinos com energias de rede muito elevadas que não são compensadas pela solvatação com a acetona, sendo praticamente insolúveis nesse solvente.\n- **Etapa 2:** Deslocamento do equilíbrio de Le Chatelier: À medida que a reação $S_N2$ ocorre, o $\text{NaCl}$ precipita na forma sólida no fundo do balão. Pelo Princípio de Le Chatelier, a remoção contínua de um dos produtos do equilíbrio homogêneo desloca a reação quantitativamente para a direita, garantindo a conversão completa no iodeto de alquila."
    },
    {
        "id": "q57",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT101",
        "objeto": "Acilação de Gattermann-Koch do Benzeno",
        "enunciado": "A formilação direta do benzeno pelo método de Friedel-Crafts comum com cloreto de metanoíla ($\text{HCOCl}$) é inviável porque esse haleto de acila é termodinamicamente instável e decompõe-se espontaneamente em monóxido de carbono e ácido clorídrico à temperatura ambiente. A reação de Gattermann-Koch contorna esse problema gerando o eletrófilo ativo *in situ* através da mistura de:",
        "alternativas": {
            "A": "Monóxido de carbono ($\text{CO}$) e ácido clorídrico gasoso ($\text{HCl}$) sob alta pressão na presença de $\text{AlCl}_3$ e cloreto de cobre(I) ($\text{CuCl}$), formando o benzaldeído.",
            "B": "Dióxido de carbono sólido e ácido acético glacial com ferro metálico.",
            "C": "Gás metano e cloro molecular sob irradiação de raios gama.",
            "D": "Metanol puro e permanganato de potássio em meio básico aquoso.",
            "E": "Formaldeído e hidróxido de sódio a temperaturas criogênicas."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Geração in situ do eletrófilo formilante: Como o cloreto de formila ($\text{HCOCl}$) se decompõe espontaneamente, a reação de Gattermann-Koch borbulha monóxido de carbono ($\text{CO}$) e $\text{HCl}$ na presença de $\text{AlCl}_3$ e $\text{CuCl}$ (que atua como carreador de $\text{CO}$), gerando o cátion formílio transitório $[\text{H}-\text{C}^+\equiv\text{O}]$.\n- **Etapa 2:** Substituição eletrofílica: O cátion formílio ataca o benzeno em via clássica de $S_E\text{Ar}$, eliminando um próton e fornecendo o benzaldeído ($\text{C}_6\text{H}_5\text{CHO}$) com alto rendimento industrial."
    },
    {
        "id": "q58",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT302",
        "objeto": "Efeito Alfa na Nucleofilia",
        "enunciado": "Em química orgânica, o 'efeito alfa' refere-se ao aumento anômalo e surpreendente da reatividade nucleofílica exibido por nucleófilos que possuem um átomo eletronegativo dotado de pares de elétrons livres adjacente (em posição alfa) ao átomo nucleofílico atacante (como no íon hidroperóxido $\text{HO}-\text{O}^-$, na hidrazina $\text{H}_2\text{N}-\text{NH}_2$ e na hidroxilamina $\text{HO}-\text{NH}_2$). A justificativa eletrônica para o efeito alfa reside na:",
        "alternativas": {
            "A": "Repulsão eletrônica entre os pares de elétrons não ligantes adjacentes, que eleva o nível de energia do orbital molecular ocupado de maior energia (HOMO) do nucleófilo, diminuindo o gap energético com o orbital LUMO do eletrófilo.",
            "B": "Diminuição da eletronegatividade dos átomos de oxigênio a valores próximos de zero.",
            "C": "Fusão quântica dos núcleos atômicos com geração de cátions pesados na solução.",
            "D": "Capacidade desses compostos de emitirem radiação beta durante a substituição.",
            "E": "Impossibilidade de formar pontes de hidrogênio com solventes aquosos."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Interação de orbitais com pares isolados adjacentes: Quando dois átomos com pares de elétrons livres estão conectados diretamente ($\text{N}-\text{N}$, $\text{O}-\text{O}$, $\text{N}-\text{O}$), a repulsão mútua entre os pares isolados desestabiliza o estado fundamental e empurra a energia do orbital molecular ocupado de maior energia ($\text{HOMO}$) para cima.\n- **Etapa 2:** Cinética da Teoria dos Orbitais Moleculares de Fronteira (FMO): Com o $\text{HOMO}$ mais alto, a diferença de energia ($\Delta E$) em relação ao orbital desocupado de menor energia ($\text{LUMO}$) do centro eletrofílico diminui drasticamente, acelerando imensamente a velocidade do ataque nucleofílico em comparação a nucleófilos normais de mesma basicidade de Brønsted."
    },
    {
        "id": "q59",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT101",
        "objeto": "Acilação Intramolecular de Friedel-Crafts e Síntese de Ciclos",
        "enunciado": "A reação do ácido 4-fenilbutanoico ($\text{C}_6\text{H}_5-\text{CH}_2\text{CH}_2\text{CH}_2-\text{COOH}$) com cloreto de tionila ($\text{SOCl}_2$), seguida de tratamento com tricloreto de alumínio anidro ($\text{AlCl}_3$) em meio diluído, transcorre por uma acilação de Friedel-Crafts intramolecular. O produto orgânico monocíclico condensado resultante dessa transformação sintética é o:",
        "alternativas": {
            "A": "1-tetralona ($\alpha$-tetralona, um sistema bicíclico fundido de 6 membros contendo um anel benzênico e uma ciclo-hexanona com carbonila na posição alfa).",
            "B": "Indano aromático saturado sem grupos oxigenados.",
            "C": "Antraceno com três anéis aromáticos coplanares.",
            "D": "Fenantreno contendo um anel de três membros tenso.",
            "E": "Ácido benzoico puro e etano gasoso."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Conversão a cloreto de acila: O ácido 4-fenilbutanoico reage com $\text{SOCl}_2$ formando o cloreto de 4-fenilbutanoíla ($\text{C}_6\text{H}_5-\text{CH}_2\text{CH}_2\text{CH}_2-\text{COCl}$).\n- **Etapa 2:** Acilação intramolecular: Na presença de $\text{AlCl}_3$, o grupo acila ativado com carga positiva ataca intramolecularmente a posição orto do anel benzênico da própria molécula. A cadeia de 4 carbonos fecha perfeitamente um novo anel estável de seis membros fundido ao benzeno (livre de tensão angular), gerando a 3,4-di-hidronaftalen-1(2H)-ona, consagrada comercialmente como $\alpha$-tetralona (1-tetralona)."
    },
    {
        "id": "q60",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT307",
        "objeto": "Mecanismo Químico dos Agentes Mostarda em Quimioterapia",
        "enunciado": "Os agentes alquilantes mostardas nitrogenadas (como a ciclofosfamida e a mecloretamina) revolucionaram a terapia oncológica contra leucemias e linfomas ao explorarem reações de substituição nucleofílica alifática no interior das células tumorais. O mecanismo molecular detalhado pelo qual a mecloretamina [$\\text{CH}_3\\text{N}(\\text{CH}_2\\text{CH}_2\\text{Cl})_2$] inibe de forma irreversível a replicação do DNA baseia-se em:",
        "alternativas": {
            "A": "Ciclização intramolecular com expulsão de cloreto para formar um cátion aziridínio eletrofílico cíclico de três membros, que sofre ataque nucleofílico pelo nitrogênio N7 da guanina; a repetição do processo pelo segundo braço cloroetila estabelece ligações cruzadas covalentes interfilamentosas irreversíveis entre duas fitas de DNA.",
            "B": "Quebra oxidativa dos fosfatos de DNA liberando gás cloro na membrana nuclear.",
            "C": "Adição eletrofílica aos açúcares desoxirribose quebrando a hélice em aminoácidos.",
            "D": "Redução catódica do ferro mitocondrial gerando cristais insolúveis de hematita.",
            "E": "Combustão térmica das proteínas ribossomais à temperatura corporal normal."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Formação do íon aziridínio por assistência anquimérica: O nitrogênio da mecloretamina possui um par de elétrons livres que ataca intramolecularmente o carbono beta adjacente, expulsando o primeiro íon $\text{Cl}^-$ e fechando um anel tenso de três membros carregado positivamente: o cátion aziridínio.\n- **Etapa 2:** Alquilação bifuncional do DNA (cross-linking): A extrema tensão angular do anel de 3 membros torna o aziridínio um eletrófilo potente atacado avidamente pelo átomo de nitrogênio N7 das bases nitrogenadas guanina do DNA. Como a molécula é bifuncional (possui dois braços cloroetila), ela repete a ciclização e ataca outra guanina na fita complementar oposta, formando uma ponte covalente irreversível (ligação cruzada interfilamentar) que impede a abertura da dupla hélice pelas polimerases, bloqueando a mitose e levando a célula neoplásica à apoptose."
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
        
    print(f"\nCapítulo 10 (3ª Série) homologado com sucesso em: {DEST_PATH}\n")

if __name__ == "__main__":
    validar_e_gerar()

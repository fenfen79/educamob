# -*- coding: utf-8 -*-
"""
Script de geração e validação automática da Lista de Exercícios - Capítulo 15 (Química 3ª Série)
Tema: Outras Reações Orgânicas (Esterificação, Saponificação, Transesterificação, Grignard e Diels-Alder)
"""

import sys
import subprocess
from difflib import SequenceMatcher
from collections import Counter

FRONTMATTER = """---
série: "3ª Série"
disciplina: "Química"
objeto_de_conhecimento: "Outras Reações Orgânicas: Esterificação, Saponificação, Transesterificação (Biodiesel), Grignard e Diels-Alder"
ebook_fonte: "qui3-c15-obj1-esterificacao-hidrolise-transesterificacao.md, qui3-c15-obj2-sinteses-organicas-grignard-diels-alder.md"
habilidades:
  - "EM13CNT101"
  - "EM13CNT104"
  - "EM13CNT302"
  - "EM13CNT307"
  - "EM13CNT309"
total_exercicios: 60
distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"
status_revisao: "pendente"
---
"""

DESTINO_FINAL = "content/medio/3-serie/quimica/cap-15-outras-reacoes-organicas/ebooks/outras-reacoes-organicas-exercicios.md"

QUESTOES_BASICAS = [
    {
        "id": "q01",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Esterificação de Fischer e Reagentes",
        "enunciado": "O processo clássico de esterificação de Fischer consiste na formação de um éster orgânico e água a partir da reação reversível catalisada por ácido entre:",
        "alternativas": [
            "A) um aldeído e uma amina primária.",
            "B) um ácido carboxílico e um álcool.",
            "C) um éter alifático e um haleto de alquila.",
            "D) uma cetona aromática e um alcano saturado.",
            "E) um fenol e um sal inorgânico de sódio."
        ],
        "gabarito": "B",
        "explicacao": "A esterificação clássica de Fischer é a condensação reversível entre um ácido carboxílico ($\text{R}-\text{COOH}$) e um álcool ($\text{R}'-\text{OH}$) na presença de um catalisador ácido mineral ($\text{H}_2\text{SO}_4$), produzindo um éster ($\text{R}-\text{COO}-\text{R}'$) e água."
    },
    {
        "id": "q02",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Marcação Isotópica de Oxigênio na Esterificação",
        "enunciado": "Experimentos clássicos utilizando o isótopo estável oxigênio-18 ($^{18}\text{O}$) demonstraram de maneira inequívoca a origem dos átomos na formação da água na esterificação de Fischer. Ao reagir ácido acético comum com metanol marcado com oxigênio-18 ($\text{CH}_3-^{18}\text{O}-\text{H}$), constatou-se que:",
        "alternativas": [
            "A) o oxigênio-18 foi incorporado na molécula de água liberada.",
            "B) o oxigênio-18 permaneceu incorporado no éster (acetato de metila), provando que o grupo hidroxila ($-\text{OH}$) eliminado provém do ácido carboxílico.",
            "C) o oxigênio-18 desvaneceu-se na forma de radiação gama detectável.",
            "D) a reação foi impedida devido à diferença de massa atômica do isótopo.",
            "E) ambos os oxigênios da carboxila trocaram de lugar com o carbono do álcool."
        ],
        "gabarito": "B",
        "explicacao": "A espectrometria de massas comprovou que o átomo de $^{18}\text{O}$ do álcool fica retido integralmente na ligação éster ($\text{CH}_3-\text{COO}-^{18}\text{CH}_3$), e que a água formada contém exclusivamente $^{16}\text{O}$, demonstrando que o $-\text{OH}$ sai do ácido carboxílico e apenas o $\text{H}$ sai do álcool."
    },
    {
        "id": "q03",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Deslocamento de Equilíbrio na Esterificação",
        "enunciado": "Como a esterificação de Fischer é uma reação em equilíbrio químico reversível com rendimento convencional de cerca de 66%, a técnica experimental clássica de laboratório para aumentar o rendimento em éster consiste em:",
        "alternativas": [
            "A) resfriar bruscamente o sistema a zero grau sob vácuo constante.",
            "B) utilizar grande excesso de um dos reagentes (geralmente o álcool) ou remover continuamente a água do meio reacional por destilação ou uso de desidratante.",
            "C) neutralizar o ácido sulfúrico com hidróxido de sódio antes do início do aquecimento.",
            "D) adicionar sabão neutro para emulsionar a fase aquosa.",
            "E) borbulhar gás oxigênio puro para oxidar a água residual."
        ],
        "gabarito": "B",
        "explicacao": "Pelo Princípio de Le Chatelier, para deslocar o equilíbrio para a direita (formação do éster), emprega-se excesso de um dos reagentes mais acessíveis (como o álcool) e remove-se continuamente a água formada (com aparato Dean-Stark ou excesso de $\text{H}_2\text{SO}_4$ desidratante)."
    },
    {
        "id": "q04",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Hidrólise Básica (Saponificação)",
        "enunciado": "A hidrólise alcalina de ésteres graxos, historicamente denominada saponificação, consiste na hidrólise de ésteres sob catálise de base inorgânica forte aquosa (como $\text{NaOH}$ ou $\text{KOH}$). Diferentemente da hidrólise ácida, a saponificação é um processo considerado IRREVERSÍVEL porque:",
        "alternativas": [
            "A) a água se evapora instantaneamente durante a mistura.",
            "B) o ácido carboxílico formado é imediatamente desprotonado pela base forte gerando um ânion carboxilato não eletrofílico que não sofre ataque nucleofílico do álcool liberado.",
            "C) o álcool formado polimeriza-se em resina insolúvel de alto peso molecular.",
            "D) os reagentes sofrem quebra homolítica transformando-se em gases.",
            "E) o íon sódio atua como veneno catalítico que destrói as ligações simples."
        ],
        "gabarito": "B",
        "explicacao": "Na hidrólise alcalina, o ácido carboxílico produzido reage instantaneamente com a base em uma reação ácido-base irreversível: $\text{R}-\text{COOH} + \text{OH}^- \to \text{R}-\text{COO}^- + \text{H}_2\text{O}$. O ânion carboxilato possui carga negativa estabilizada por ressonância e repele nucleófilos neutros como o álcool, impedindo a reação inversa."
    },
    {
        "id": "q05",
        "habilidade": "EM13CNT309",
        "dificuldade": "basico",
        "objeto": "Fabricação de Sabão a partir de Triglicerídeos",
        "enunciado": "Na manufatura de sabões artesanais ou industriais, óleos vegetais ou gorduras animais (triacilgliceróis) são aquecidos com soda cáustica ($\text{NaOH}$). Os dois produtos químicos formados nessa clássica reação são:",
        "alternativas": [
            "A) biodiesel líquido e etanol.",
            "B) sais de sódio de ácidos graxos (sabão comum) e glicerol (propan-1,2,3-triol / glicerina).",
            "C) éter dietílico e monóxido de carbono.",
            "D) ácido acético e acetona pura.",
            "E) parafina sólida e gás metano."
        ],
        "gabarito": "B",
        "explicacao": "Os triacilgliceróis são triésteres formados por uma molécula de glicerol e três ácidos graxos de cadeia longa. A saponificação com $\text{NaOH}$ cliva as três ligações éster, fornecendo três moléculas de sais de sódio de ácidos graxos (o sabão comercial) e regenerando o propan-1,2,3-triol (glicerina)."
    },
    {
        "id": "q06",
        "habilidade": "EM13CNT309",
        "dificuldade": "basico",
        "objeto": "Transesterificação e Obtenção de Biodiesel",
        "enunciado": "O biodiesel é um biocombustível renovável obtido industrialmente pela reação de transesterificação de óleos vegetais com um álcool de cadeia curta (metanol ou etanol) na presença de um catalisador alcalino. A reação química estequiométrica converte 1 mol de triglicerídeo e 3 mols de álcool em:",
        "alternativas": [
            "A) 1 mol de sabão sólido e 3 mols de água.",
            "B) 3 mols de ésteres alquílicos de ácidos graxos (biodiesel) e 1 mol de glicerol (glicerina).",
            "C) 3 mols de alcanos pesados e gás carbônico.",
            "D) 1 mol de querosene de aviação e 3 mols de hidróxido.",
            "E) ácido sulfúrico concentrado e etanol puro."
        ],
        "gabarito": "B",
        "explicacao": "Na transesterificação, os três radicais acila do triglicerídeo são transferidos para o álcool mono-hídrico (metanol ou etanol) por substituição nucleofílica acílica, gerando três moléculas de ésteres metílicos ou etílicos (biodiesel) e liberando 1 mol de glicerol como subproduto de grande valor industrial."
    },
    {
        "id": "q07",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Síntese de Wurtz de Alcanos Simétricos",
        "enunciado": "Desenvolvido em meados do século XIX, o acoplamento de Wurtz consiste no aquecimento de haletos de alquila na presença de sódio metálico elementar ($\text{Na}^0$) em éter anidro. Ao se tratar o bromoetano ($\text{CH}_3\text{CH}_2\text{Br}$) com sódio metálico, o hidrocarboneto alcano saturado simétrico obtido é o:",
        "alternativas": [
            "A) etano.",
            "B) butano ($\text{CH}_3\text{CH}_2\text{CH}_2\text{CH}_3$).",
            "C) propano.",
            "D) hexano.",
            "E) eteno."
        ],
        "gabarito": "B",
        "explicacao": "Na reação de Wurtz, duas moléculas de haleto de alquila acoplam-se com eliminação de dois mols de haleto de sódio: $2\,\text{CH}_3\text{CH}_2\text{Br} + 2\,\text{Na}^0 \to \text{CH}_3\text{CH}_2-\text{CH}_2\text{CH}_3 + 2\,\text{NaBr}$, duplicando o tamanho da cadeia e gerando o butano simétrico."
    },
    {
        "id": "q08",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Limitação da Síntese de Wurtz",
        "enunciado": "Ao se tentar sintetizar o propano através da reação de Wurtz misturando-se clorometano ($\text{CH}_3\text{Cl}$) e cloroetano ($\text{CH}_3\text{CH}_2\text{Cl}$) com sódio metálico, constata-se um grave fracasso sintético caracterizado pela:",
        "alternativas": [
            "A) decomposição imediata de todos os reagentes em carvão elementar.",
            "B) formação de uma mistura estatística complexa de três alcanos diferentes (etano, propano e butano) de difícil separação fracionada.",
            "C) reação exclusiva do sódio com o solvente etéreo com explosão térmica.",
            "D) produção quantitativa de benzeno por ciclização aromática.",
            "E) incapacidade do cloroetano de sofrer acoplamento com sódio metálico."
        ],
        "gabarito": "B",
        "explicacao": "O acoplamento entre dois haletos distintos gera três produtos concorrentes por recombinação cruzada e homolítica: metil com metil (etano), etil com etil (butano) e metil com etil (propano). Como as propriedades físicas dos três alcanos são próximas, a separação é onerosa, inviabilizando o método para alcanos assimétricos."
    },
    {
        "id": "q09",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Síntese de Wurtz-Fittig",
        "enunciado": "O método sintético de Wurtz-Fittig constitui uma importante extensão do acoplamento de Wurtz empregada para a síntese de alquilbenzenos. Ao se reagir bromobenzeno ($\text{C}_6\text{H}_5\text{Br}$) e brometo de metila ($\text{CH}_3\text{Br}$) com sódio metálico em éter seco, obtém-se como produto principal o:",
        "alternativas": [
            "A) fenol.",
            "B) tolueno (metilbenzeno).",
            "C) etilbenzeno.",
            "D) anisol.",
            "E) difenilmetano."
        ],
        "gabarito": "B",
        "explicacao": "A reação de Wurtz-Fittig acopla um haleto de arila e um haleto de alquila mediada por sódio metálico: $\text{C}_6\text{H}_5\text{Br} + \text{CH}_3\text{Br} + 2\,\text{Na}^0 \to \text{C}_6\text{H}_5-\text{CH}_3 + 2\,\text{NaBr}$, isolando o tolueno."
    },
    {
        "id": "q10",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Síntese de Williamson de Éteres",
        "enunciado": "A Síntese de Williamson é o método mais consagrado em química orgânica para a preparação de éteres simétricos e assimétricos. Ela opera através do ataque nucleofílico de um:",
        "alternativas": [
            "A) haleto de arila a um ácido carboxílico protonado.",
            "B) íon alcóxido de sódio ($\text{R}-\text{O}^-\text{Na}^+$) a um haleto de alquila primário desimpedido ($\text{R}'-X$) via mecanismo $S_N2$.",
            "C) carbocátion terciário a uma amina aromática primária.",
            "D) álcool a um alceno sob catálise alcalina concentrada.",
            "E) acetato de chumbo a um aldeído alifático saturado."
        ],
        "gabarito": "B",
        "explicacao": "Na síntese de Williamson, o alcóxido ($\text{R}-\text{O}^-$), excelente nucleófilo, ataca um haleto de alquila preferencialmente primário ($\text{R}'-X$) por mecanismo de substituição bimolecular $S_N2$, ejetando o haleto e formando o éster da ligação éter ($\text{R}-\text{O}-\text{R}'$)."
    },
    {
        "id": "q11",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Alongamento de Cadeia com Acetiletos de Sódio",
        "enunciado": "Para sintetizar o pent-1-ino ($\text{CH}_3\text{CH}_2\text{CH}_2-\text{C}\equiv\text{CH}$) aumentando a cadeia carbônica a partir do acetileno (etino), o protocolo químico clássico consiste em desprotonar o etino com amideto de sódio e tratar o acetileto resultante com:",
        "alternativas": [
            "A) 1-bromopropano via substituição nucleofílica.",
            "B) propan-1-ol em meio ácido sulfúrico concentrado.",
            "C) propanona na presença de zinco metálico.",
            "D) gás propano sob aquecimento a $500^\circ\text{C}$.",
            "E) ciclorpropano sob refluxo alcalino."
        ],
        "gabarito": "A",
        "explicacao": "O etino reage com $\text{NaNH}_2$ gerando acetileto de sódio $[\text{HC}\equiv\text{C}^-\text{Na}^+]$. O ataque nucleofílico do acetileto ao 1-bromopropano ($\text{Br}-\text{CH}_2\text{CH}_2\text{CH}_3$) desloca o brometo por via $S_N2$, adicionando a cadeia propila e consolidando o pent-1-ino."
    },
    {
        "id": "q12",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Destruição de Reagentes de Grignard por Água",
        "enunciado": "Os reagentes organometálicos de Grignard ($\text{R}-\text{MgX}$) devem ser obrigatoriamente manipulados e sintetizados em vidraria perfeitamente seca e sob atmosfera inerte com solventes anidros (como éter etílico ou THF). O contato acidental com traços de água destrói imediatamente o reagente porque:",
        "alternativas": [
            "A) a água atua como eletrófilo oxidando o magnésio a gás hélio.",
            "B) o carbono ligado ao magnésio possui forte caráter de carbânion básico, sendo protonado instantaneamente pela água para formar o hidrocarboneto alcano correspondente ($\text{R}-\text{H}$) e precipitado inorgânico básico de magnésio.",
            "C) o solvente etéreo queima espontaneamente em contato com vapor d'água.",
            "D) o magnésio dissolve-se na água formando cloreto de sódio isotópico.",
            "E) o halogênio sofre fissão atômica espontânea liberando calor excessivo."
        ],
        "gabarito": "B",
        "explicacao": "Nos reagentes de Grignard, a grande diferença de eletronegatividade ($\text{C} = 2{,}5$ vs $\text{Mg} = 1{,}2$) polariza a ligação: $\text{R}^{\delta-}-\text{Mg}^{\delta+}X$. O grupo alquila atua como uma superbase de Bronsted ($\text{p}K_a \approx 50$), desprotonando imediatamente a água ($\text{p}K_a = 15{,}7$) em uma reação exotérmica violenta: $\text{R}-\text{MgX} + \text{H}_2\text{O} \to \text{R}-\text{H} + \text{Mg(OH)}X$."
    },
    {
        "id": "q13",
        "habilidade": "EM13CNT302",
        "dificuldade": "basico",
        "objeto": "Cicloadição de Diels-Alder (Geral)",
        "enunciado": "Descoberta em 1928 e laureada com o Nobel em 1950, a cicloadição de Diels-Alder consiste na cicloadição concertada entre um dieno conjugado e uma espécie insaturada ativada denominada dienófilo. A transformação converte reagentes acíclicos em um anel de seis membros insaturado classificado como:",
        "alternativas": [
            "A) ciclobutano saturado.",
            "B) ciclo-hexeno substituído.",
            "C) benzeno totalmente aromático em etapa única.",
            "D) ciclopentadieno.",
            "E) ciclo-octatetraeno tensionado."
        ],
        "gabarito": "B",
        "explicacao": "A cicloadição $[4+2]$ de Diels-Alder envolve 4 elétrons pi do dieno conjugado e 2 elétrons pi do dienófilo. O fluxo concertado de seis elétrons rompe duas ligações pi e estabelece duas novas ligações sigma e uma nova ligação pi, fechando um anel de seis membros (derivado de ciclo-hexeno)."
    },
    {
        "id": "q14",
        "habilidade": "EM13CNT302",
        "dificuldade": "basico",
        "objeto": "Conformação Obrigatória do Dieno em Diels-Alder",
        "enunciado": "Para que um dieno conjugado participe com sucesso de uma cicloadição de Diels-Alder, é uma exigência conformacional estrita que o dieno adote a conformação:",
        "alternativas": [
            "A) s-trans estendida planar com ângulo de torção de $180^\circ$.",
            "B) s-cis coplanar, na qual as duas duplas ligações apontam para a mesma face da ligação simples central.",
            "C) helicoidal ortogonal perpendicular.",
            "D) cadeira rígida saturada.",
            "E) anti-periplonar com momentos dipolares nulos."
        ],
        "gabarito": "B",
        "explicacao": "No estado de transição cíclico de 6 membros da reação de Diels-Alder, as extremidades (carbonos 1 e 4) do dieno devem aproximar-se simultaneamente dos dois carbonos do dienófilo. Isso só é geometricamente possível quando o dieno rotaciona em torno da ligação simples central para adotar a conformação s-cis."
    },
    {
        "id": "q15",
        "habilidade": "EM13CNT104",
        "dificuldade": "basico",
        "objeto": "Alquilação de Hofmann de Aminas",
        "enunciado": "A reação entre a amônia ($\text{NH}_3$) e excesso de iodeto de metila ($\text{CH}_3\text{I}$) conduz, através de sucessivas etapas de substituição nucleofílica e desprotonação, ao estágio final de exaustão alquílica, isolando como produto final estável um:",
        "alternativas": [
            "A) sal de amônio quaternário (iodeto de tetrametilamônio, $[(\text{CH}_3)_4\text{N}^+\text{I}^-]$).",
            "B) gás metano e nitrogênio puro.",
            "C) cianeto de metila.",
            "D) aminoácido essencial ramificado.",
            "E) éter metílico aromático."
        ],
        "gabarito": "A",
        "explicacao": "A amina primária formada na primeira etapa é mais nucleofílica que a amônia original, atacando outro iodometano para gerar amina secundária, depois terciária e, finalmente, o sal de amônio quaternário $[(\text{CH}_3)_4\text{N}^+]\text{I}^-$, esgotando todos os pares de elétrons livres disponíveis."
    },
    {
        "id": "q16",
        "habilidade": "EM13CNT104",
        "dificuldade": "basico",
        "objeto": "Reação de Sandmeyer com Cobre(I)",
        "enunciado": "A transformação de Sandmeyer fundamenta-se no tratamento de sais de benzenodiazônio fresco a $0-5^\circ\text{C}$ com sais de cobre(I) ($\text{CuCl}$, $\text{CuBr}$ ou $\text{CuCN}$). Essa transformação sintética é de grande importância porque viabiliza:",
        "alternativas": [
            "A) a quebra do anel aromático em hidrocarbonetos lineares.",
            "B) a substituição seletiva do grupo amino primário da anilina (via diazônio) por cloro, bromo ou cianeto diretamente ligados ao anel aromático, com desprendimento quantitativo de gás nitrogênio ($\text{N}_2$).",
            "C) a redução de aminas a alcanos voláteis.",
            "D) a polimerização da anilina em borrachas sintéticas vulcanizadas.",
            "E) a oxidação do benzeno a dióxido de carbono aquoso."
        ],
        "gabarito": "B",
        "explicacao": "A reação de Sandmeyer converte o grupo diazônio ($-\text{N}_2^+$) em halogênios ($\text{Cl}, \text{Br}$) ou nitrila ($-\text{CN}$) aromáticos com liberação irreversível de $\text{N}_2$ gasoso (força motriz entrópica), permitindo introduzir substituintes no anel benzênico que seriam difíceis de obter por substituição eletrofílica direta."
    },
    {
        "id": "q17",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Adição de Grignard a Ésteres",
        "enunciado": "Quando o benzoato de etila ($\text{C}_6\text{H}_5\text{COOCH}_2\text{CH}_3$) reage com excesso (2 mols) de cloreto de metilmagnésio ($\text{CH}_3\text{MgCl}$), seguido de hidrólise ácida final, obtém-se como produto orgânico principal um:",
        "alternativas": [
            "A) aldeído benzílico aromático.",
            "B) álcool terciário, especificamente o 2-fenilpropan-2-ol.",
            "C) acetato de etila e metano.",
            "D) éter feniletílico simétrico.",
            "E) ácido benzoico e etanol puro."
        ],
        "gabarito": "B",
        "explicacao": "Os ésteres consomem 2 mols de reagente de Grignard: o primeiro mol ataca a carbonila eliminando o grupo etóxido e gerando acetofenona ($\text{C}_6\text{H}_5-\text{CO}-\text{CH}_3$). A acetofenona consome imediatamente o segundo mol de $\text{CH}_3\text{MgCl}$, fornecendo após hidrólise ácida o álcool terciário 2-fenilpropan-2-ol."
    },
    {
        "id": "q18",
        "habilidade": "EM13CNT302",
        "dificuldade": "basico",
        "objeto": "Reatividade do Dienófilo em Diels-Alder",
        "enunciado": "A velocidade da cicloadição de Diels-Alder convencional de demanda eletrônica normal é acelerada por ordens de magnitude quando o alceno dienófilo possui:",
        "alternativas": [
            "A) grupos fortemente doadores de elétrons como alquilas volumosas saturadas.",
            "B) grupos fortemente retiradores de elétrons conjugados com a ligação dupla, tais como carbonila ($-\\text{CHO}, -\\text{COCH}_3$), anidrido, nitrila ($-\\text{CN}$) ou nitro ($-\\text{NO}_2$).",
            "C) ligações iônicas com cátions de metais alcalinos terrosos.",
            "D) simetria esférica perfeita com átomos de hélio adsorvidos.",
            "E) solventes apolares puros mantidos a temperaturas criogênicas."
        ],
        "gabarito": "B",
        "explicacao": "Na reação de Diels-Alder clássica, a interação dos orbitais moleculares ocorre entre o orbital HOMO do dieno (rico em elétrons) e o orbital LUMO do dienófilo. Grupos retiradores de elétrons conjugados diminuem a energia do LUMO do dienófilo, reduzindo a diferença de energia ($\Delta E$) e acelerando espetacularmente a taxa de reação."
    },
    {
        "id": "q19",
        "habilidade": "EM13CNT101",
        "dificuldade": "basico",
        "objeto": "Síntese de Fenol a partir de Sal de Diazônio",
        "enunciado": "Ao se aquecer uma solução aquosa ácida de cloreto de benzenodiazônio ($[\text{C}_6\text{H}_5\text{N}_2^+]\text{Cl}^-$) a cerca de $50^\circ\text{C}-100^\circ\text{C}$, ocorre a liberação vigorosa de gás nitrogênio e a formação de:",
        "alternativas": [
            "A) clorobenzeno puríssimo.",
            "B) fenol ($\text{C}_6\text{H}_5\text{OH}$).",
            "C) benzeno líquido desoxigenado.",
            "D) ácido benzoico.",
            "E) anilina pura."
        ],
        "gabarito": "B",
        "explicacao": "Em meio aquoso aquecido, o cátion benzenodiazônio sofre hidrólise térmica com expulsão do grupo abandonador $\text{N}_2$ gasoso, sendo o anel aromático atacado nucleofilicamente pela água do solvente, isolando-se fenol com excelente pureza."
    },
    {
        "id": "q20",
        "habilidade": "EM13CNT309",
        "dificuldade": "basico",
        "objeto": "Propriedades Anfipáticas do Sabão",
        "enunciado": "A ação detergente e de limpeza dos sabões e detergentes em água deve-se à natureza anfipática (anfifílica) de suas moléculas, as quais possuem simultaneamente:",
        "alternativas": [
            "A) duas extremidades apolares insolúveis em gorduras.",
            "B) uma longa cauda carbônica apolar hidrofóbica (lipofílica) que se dissolve nas sujidades oleosas e uma cabeça iônica polar hidrofílica que interage fortemente com as moléculas de água, formando micelas coloidais.",
            "C) átomos de carbono com cargas formais nulas e geometria exclusivamente linear.",
            "D) capacidade de sofrerem combustão espontânea em contato com poeira.",
            "E) densidade superior à do mercúrio metálico em temperatura ambiente."
        ],
        "gabarito": "B",
        "explicacao": "As moléculas de sabão possuem uma cabeça iônica polar polarizada ($-\text{COO}^-\text{Na}^+$) que se hidrata com a água e uma cauda apolar hidrofóbica formada pela longa cadeia carbônica de ácido graxo ($\approx 12$ a $18$ carbonos) que se dissolve em óleos e gorduras, organizando-se em micelas esféricas que emulsionam e removem a sujeira na lavagem."
    }
]

QUESTOES_INTERMEDIARIAS = [
    {
        "id": "q21",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Regra Endo em Diels-Alder",
        "enunciado": "Na cicloadição de Diels-Alder entre o ciclopentadieno e o anidrido maleico conduzida a temperaturas moderadas, isola-se com acentuada seletividade o aduto bicíclico endo em vez do isômero exo. A causa físico-química para o predomínio do produto cinético endo decorre da:",
        "alternativas": [
            "A) repulsão estérica nula entre as pontes de hidrogênio e o solvente apolar.",
            "B) estabilização do estado de transição endo por interações orbitais secundárias atrativas entre os orbitais pi dos grupos carbonila do dienófilo e os orbitais pi em desenvolvimento nos carbonos internos do dieno conjugado.",
            "C) menor densidade molar do produto endo que favorece sua precipitação no balão.",
            "D) polimerização seletiva do isômero exo antes da análise espectroscópica.",
            "E) conversão fotoquímica reversível em estado excitado sob luz ambiente."
        ],
        "gabarito": "B",
        "explicacao": "No estado de transição endo, os grupos retiradores de elétrons insaturados (as carbonilas do anidrido maleico) orientam-se diretamente sob o sistema pi do dieno. A sobreposição orbital secundária favorável entre os orbitais moleculares das carbonilas e os carbonos 2 e 3 do dieno diminui a energia de ativação ($\Delta G^\ddagger_{\text{endo}} < \Delta G^\ddagger_{\text{exo}}$), acelerando a formação do produto cinético endo (Regra Endo de Alder)."
    },
    {
        "id": "q22",
        "habilidade": "EM13CNT101",
        "dificuldade": "intermediario",
        "objeto": "Síntese de Williamson com Haletos Secundários e Terciários",
        "enunciado": "Ao se tentar sintetizar o éter terc-butil-etílico aquecendo-se terc-butóxido de sódio com bromoetano, obtém-se o éter desejado com rendimento aceitável. Entretanto, quando se tenta realizar a síntese invertendo os reagentes (reagindo etóxido de sódio com brometo de terc-butila), o rendimento do éter é nulo ($0\%$), obtendo-se exclusivamente o 2-metilpropeno. Esse desfecho adverso é explicado pelo fato de:",
        "alternativas": [
            "A) o etóxido de sódio ser insolúvel em qualquer haleto orgânico.",
            "B) o brometo de terc-butila ser um haleto terciário impedido estericamente pela face dorsal, impossibilitando o mecanismo bimolecular $S_N2$, forçando o íon etóxido a atuar como base forte promovendo exclusivamente a eliminação bimolecular E2.",
            "C) o bromoetano sublimar-se antes de colidir com o alcóxido de sódio.",
            "D) ocorrer a decomposição do brometo de terc-butila em radicais metila gasosos.",
            "E) a constante de equilíbrio da reação de Williamson ser sempre desfavorável para éteres mistos."
        ],
        "gabarito": "B",
        "explicacao": "A síntese de Williamson opera estritamente via mecanismo $S_N2$. Em haletos terciários como o brometo de terc-butila, o ataque dorsal nucleofílico é completamente bloqueado pelo impedimento estérico dos três grupos metila. Como o etóxido é também uma base forte de Bronsted, ele atua abstraindo um próton beta, canalizando $100\%$ da reação para a via de eliminação E2 com formação de 2-metilpropeno e etanol."
    },
    {
        "id": "q23",
        "habilidade": "EM13CNT101",
        "dificuldade": "intermediario",
        "objeto": "Adição de Reagente de Grignard a Epóxidos (Oxiranos)",
        "enunciado": "A reação entre o brometo de fenilmagnésio ($\text{C}_6\text{H}_5\text{MgBr}$) e o oxirano (óxido de etileno, epóxido de dois carbonos) em éter dietílico anidro, seguida de hidrólise ácida aquosa, constitui um método valioso para estender cadeias em exatamente dois átomos de carbono. O produto orgânico primário obtido é o:",
        "alternativas": [
            "A) 1-feniletanol.",
            "B) 2-feniletanol ($\text{C}_6\text{H}_5-\text{CH}_2\text{CH}_2\text{OH}$).",
            "C) fenol e gás eteno.",
            "D) óxido de estireno.",
            "E) acetofenona puríssima."
        ],
        "gabarito": "B",
        "explicacao": "O carbono nucleofílico do anel fenila do reagente de Grignard ataca um dos carbonos do anel epóxido por abertura nucleofílica com alívio da tensão angular de três membros. A ligação $\text{C}-\text{O}$ se rompe gerando o alcóxido $[\text{C}_6\text{H}_5-\text{CH}_2\text{CH}_2\text{O}^-\text{MgBr}^+]$, que após protonação em meio aquoso ácido fornece o 2-feniletanol puro."
    },
    {
        "id": "q24",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Estereoquímica Estrita do Dienófilo em Diels-Alder",
        "enunciado": "A cicloadição de Diels-Alder é uma reação estereoespecífica sincrônica que preserva rigorosamente a geometria relativa dos substituintes do dienófilo no produto final. Ao reagir o buta-1,3-dieno com o dimetil-maleato (éster cis) e com o dimetil-fumarato (éster trans) separadamente, os produtos ciclo-hexênicos obtidos são, respectivamente:",
        "alternativas": [
            "A) produto trans a partir do maleato e produto cis a partir do fumarato.",
            "B) produto cis-dissubstituído a partir do maleato e produto trans-dissubstituído a partir do fumarato.",
            "C) misturas racêmicas equimolares idênticas em ambos os experimentos.",
            "D) compostos monocíclicos saturados sem nenhuma ligação dupla residual.",
            "E) polímeros termoplásticos condutores insolúveis."
        ],
        "gabarito": "B",
        "explicacao": "Como a reação de Diels-Alder é concertada e ocorre em etapa única sem intermediários birradicais, a configuração dos substituintes do dienófilo é retida com $100\%$ de fidelidade: o dienófilo cis (maleato) fornece rigorosamente o aduto de ciclo-hexeno cis-dissubstituído; o dienófilo trans (fumarato) fornece o aduto de ciclo-hexeno trans-dissubstituído."
    },
    {
        "id": "q25",
        "habilidade": "EM13CNT309",
        "dificuldade": "intermediario",
        "objeto": "Acidez Livre em Matérias-Primas de Biodiesel e Saponificação Competitiva",
        "enunciado": "Na produção industrial de biodiesel por transesterificação alcalina convencional (com $\text{KOH}$ ou metóxido de sódio em metanol), se o óleo vegetal utilizado contiver elevado teor de ácidos graxos livres (acima de $1-2\%$, comum em óleos de fritura usados), observa-se um grave problema operacional decorrente da:",
        "alternativas": [
            "A) polimerização explosiva do metanol sob pressão de vapor.",
            "B) reação de saponificação concorrente entre o catalisador básico e os ácidos graxos livres, formando sabões que provocam forte emulsificação, dificultando a decantação e a separação da fase biodiesel da fase glicerina.",
            "C) formação de cloreto de sódio insolúvel que corrói os tanques de aço inoxidável.",
            "D) conversão dos triglicerídeos em gás metano e fuligem sólida.",
            "E) oxidação dos ésteres a dióxido de carbono com perda de massa líquida."
        ],
        "gabarito": "B",
        "explicacao": "Os ácidos graxos livres presentes em óleos degradados reagem rapidamente com o catalisador alcalino ($\text{KOH}/\text{NaOH}$) em reação ácido-base, consumindo o catalisador e gerando sabão. O sabão atua como tensoativo emulsificante, impedindo a separação por densidade entre a camada superior de biodiesel e a camada inferior densa de glicerol."
    },
    {
        "id": "q26",
        "habilidade": "EM13CNT104",
        "dificuldade": "intermediario",
        "objeto": "Substituição do Grupo Diazônio por Hipofosforoso (Desaminação)",
        "enunciado": "A conversão de uma anilina substituída de volta ao respectivo hidrocarboneto benzênico sem o grupo nitrogenado (desaminação aromática redutiva) é realizada tratando-se o sal de diazônio com:",
        "alternativas": [
            "A) ácido hipofosforoso ($\text{H}_3\text{PO}_2$) ou etanol sob aquecimento brando.",
            "B) permanganato de potássio em ácido nítrico concentrado.",
            "C) cloreto de alumínio anidro e benzeno líquido.",
            "D) hidróxido de sódio concentrado em autoclave a $200^\circ\text{C}$.",
            "E) cianeto de sódio na presença de sais de ferro(III)."
        ],
        "gabarito": "A",
        "explicacao": "O ácido hipofosforoso ($\text{H}_3\text{PO}_2$) ou o etanol aquecido atuam como agentes redutores suaves capazes de doar um íon hidreto ($\text{H}^-$) para o radical fenila formado após a ejeção de nitrogênio gasoso ($\text{N}_2$), substituindo o grupo diazônio por um átomo de hidrogênio ($-\text{N}_2^+ \to -\text{H}$)."
    },
    {
        "id": "q27",
        "habilidade": "EM13CNT101",
        "dificuldade": "intermediario",
        "objeto": "Síntese de Ácidos Carboxílicos via Carbonatação de Grignard",
        "enunciado": "Ao se preparar um reagente de Grignard a partir do brometo de ciclo-hexila e tratá-lo sequencialmente com gelo-seco moído ($\text{CO}_2$ sólido), seguido de adição de solução aquosa acidulada de $\text{HCl}$, isola-se com excelente pureza o:",
        "alternativas": [
            "A) ciclo-hexanol.",
            "B) ácido ciclo-hexanocarboxílico.",
            "C) ciclo-hexanona.",
            "D) ciclo-hexano e bicarbonato de sódio.",
            "E) benzoato de ciclo-hexila."
        ],
        "gabarito": "B",
        "explicacao": "O brometo de ciclo-hexilmagnésio ataca nucleofilicamente o carbono eletrofílico do dióxido de carbono linear ($\text{O}=\text{C}=\text{O}$), gerando o sal halogenomagnesiano do carboxilato $[c-\text{C}_6\text{H}_{11}-\text{COO}^-\text{MgBr}^+]$. A acidificação final com $\text{HCl}$ protona o carboxilato, fornecendo o ácido ciclo-hexanocarboxílico."
    },
    {
        "id": "q28",
        "habilidade": "EM13CNT101",
        "dificuldade": "intermediario",
        "objeto": "Lactonização Intramolecular de Hidroxiácidos",
        "enunciado": "Os ácidos $\gamma$-hidroxicarboxílicos (como o ácido 4-hidroxibutanoico) e $\delta$-hidroxicarboxílicos (como o ácido 5-hidroxipentanoico) diferem de outros hidroxiácidos por sofrerem esterificação intramolecular espontânea sob aquecimento brando em meio ácido. Essas transformações resultam na formação de ésteres cíclicos estáveis denominados:",
        "alternativas": [
            "A) anidridos acíclicos.",
            "B) lactonas ($\gamma$-lactonas e $\delta$-lactonas com anéis estáveis de 5 e 6 membros).",
            "C) lactamas bicíclicas tensionadas.",
            "D) polímeros termoplásticos insolúveis.",
            "E) acetatos de vinila voláteis."
        ],
        "gabarito": "B",
        "explicacao": "Quando o grupo hidroxila ($-\text{OH}$) e o grupo carboxila ($-\text{COOH}$) encontram-se na mesma cadeia carbônica separados por 3 ou 4 carbonos, a reação de esterificação intramolecular é termodinâmica e cineticamente muito favorável, pois fecha anéis de 5 membros ($\gamma$-lactona) ou 6 membros ($\delta$-lactona) livres de tensão de anel expressiva."
    },
    {
        "id": "q29",
        "habilidade": "EM13CNT101",
        "dificuldade": "intermediario",
        "objeto": "Diferença entre Sabão e Detergente Sintético em Água Dura",
        "enunciado": "Em regiões onde a água de abastecimento é classificada como 'água dura' (rica em íons cálcio $\text{Ca}^{2+}$ e magnésio $\text{Mg}^{2+}$ dissolvidos), os sabões comuns à base de carboxilatos de sódio perdem quase totalmente sua eficácia de lavagem, enquanto os detergentes sintéticos à base de alquilbenzenossulfonatos mantêm sua ação de limpeza intacta. A justificativa química para esse comportamento diferencial consiste no fato de que:",
        "alternativas": [
            "A) os íons cálcio oxidam os sabões em gases voláteis tóxicos.",
            "B) os íons $\text{Ca}^{2+}$ e $\text{Mg}^{2+}$ reagem com os carboxilatos de sabão formando sais insolúveis que precipitam como escória esbranquiçada e inativa, enquanto os sais de cálcio e magnésio de alquilsulfonatos de detergentes sintéticos são solúveis em água.",
            "C) os detergentes sintéticos não possuem cauda carbônica apolar.",
            "D) a água dura evapora rapidamente na presença de sabões de ácidos graxos.",
            "E) os sabões dissolvem exclusivamente sujidades polares hidrofílicas."
        ],
        "gabarito": "B",
        "explicacao": "Os ânions carboxilato de ácidos graxos ($\text{R}-\text{COO}^-$) formam sais de cálcio e magnésio insolúveis em água ($(\text{RCOO})_2\text{Ca}\downarrow$), precipitando como uma crosta pegajosa que anula o poder de espuma e lavagem. Por outro lado, os detergentes sintéticos utilizam o grupo sulfonato ($-\text{SO}_3^-$), cujos sais com cátions divalentes permanecem perfeitamente solúveis em água dura."
    },
    {
        "id": "q30",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Regiosseletividade em Diels-Alder com Substituintes Assimétricos",
        "enunciado": "A cicloadição de Diels-Alder entre o 2-metilbuta-1,3-dieno (isopreno) e o propenal (acroleína, $\text{CH}_2=\text{CH}-\text{CHO}$) pode teoricamente originar dois regioisômeros: o 4-metilciclo-hex-3-enocarbaldeído (orientação 1,4 / para) ou o 3-metilciclo-hex-3-enocarbaldeído (orientação 1,3 / meta). Na prática, o produto majoritário isolado com alta regiosseletividade é o isômero 1,4 (para). Essa regiosseletividade preferencial é explicada pela:",
        "alternativas": [
            "A) repulsão eletrostática mútua entre as duas ligações duplas do dieno.",
            "B) concordância dos coeficientes dos orbitais moleculares de fronteira (HOMO do dieno e LUMO do dienófilo) e alinhamento dos centros de maior densidade de carga e polarização nos estados de transição.",
            "C) maior solubilidade do isômero 1,4 em solventes apróticos apolares.",
            "D) conversão fotoquímica reversível em anéis aromáticos fundidos.",
            "E) quebra espontânea da carbonila aldeídica durante a colisão bimolecular."
        ],
        "gabarito": "B",
        "explicacao": "Na Teoria dos Orbitais Moleculares de Fronteira (FMO), o grupo doador metila no carbono 2 do isopreno maximiza o coeficiente do orbital HOMO no carbono terminal 1. No dienófilo, o grupo retirador carbonila polariza a dupla e maximiza o coeficiente do LUMO no carbono terminal $\beta$. A máxima sobreposição e menor barreira de energia ocorrem quando os centros com maiores coeficientes orbitais interagem entre si, favorecendo esmagadoramente o produto 1,4 (para-like)."
    },
    {
        "id": "q31",
        "habilidade": "EM13CNT101",
        "dificuldade": "intermediario",
        "objeto": "Esterificação de Álcoois Terciários e Mecanismo de Clivagem Alquílica",
        "enunciado": "Embora a esterificação de Fischer de álcoois primários e secundários com ácidos carboxílicos ocorra via clivagem da ligação acila-oxigênio do ácido com ataque nucleofílico do oxigênio do álcool, a reação de ácido acético com 2-metilpropan-2-ol (álcool terc-butílico) em meio ácido concentrado opera predominantemente por clivagem da ligação alquil-oxigênio do próprio álcool. Essa inversão mecanicista fundamenta-se:",
        "alternativas": [
            "A) no impedimento estérico do álcool terc-butílico associado à excepcional facilidade com que o álcool protonado perde uma molécula de água para gerar o carbocátion terc-butila estável, que é subsequentemente capturado pelo ácido carboxílico neutro atuando como nucleófilo.",
            "B) na oxidação espontânea do álcool terciário a ácido dicarboxílico correspondente.",
            "C) na destruição da carboxila do ácido acético com desprendimento de gás metano.",
            "D) na sublimação do éster antes de atingir a temperatura de refluxo.",
            "E) no caráter estritamente radicalar exibido por moléculas polares em solventes próticos."
        ],
        "gabarito": "A",
        "explicacao": "Em álcoois terciários, o ataque nucleofílico direto pela hidroxila é severamente impedido estericamente. No entanto, o álcool terc-butílico protonado sofre rápida perda de água gerando o cátion terciário $[\text{C}(\text{CH}_3)_3^+]$ altamente estável. O oxigênio do ácido acético ataca esse carbocátion via mecanismo $S_N1$, operando a esterificação com quebra da ligação alquila-oxigênio do álcool."
    },
    {
        "id": "q32",
        "habilidade": "EM13CNT101",
        "dificuldade": "intermediario",
        "objeto": "Reação de Acoplamento de Ullmann",
        "enunciado": "A reação clássica de Fritz Ullmann consiste no aquecimento de haletos de arila (como o iodobenzeno, $\text{C}_6\text{H}_5\text{I}$) na presença de cobre metálico em pó ($\text{Cu}^0$) a temperaturas elevadas ($200^\circ\text{C}$). Essa transformação sintética é empregada para a obtenção de:",
        "alternativas": [
            "A) ciclo-hexano e gás cloro.",
            "B) bifenilas simétricas ($\text{C}_6\text{H}_5-\text{C}_6\text{H}_5$) através da formação de novas ligações carbono aromático-carbono aromático ($\text{C}_{sp^2}-\text{C}_{sp^2}$).",
            "C) anilina e brometo cuproso.",
            "D) fenol e iodeto de cobre insolúvel.",
            "E) ácido benzoico e anidrido acético."
        ],
        "gabarito": "B",
        "explicacao": "A Reação de Ullmann é o acoplamento redutivo térmico de haletos de arila ativados ou não mediado por pó de cobre metálico: $2\\,\\text{Ar}-\\text{I} + 2\\,\\text{Cu}^0 \\to \\text{Ar}-\\text{Ar} + 2\\,\\text{CuI}$, constituindo uma rota clássica de síntese de núcleos biarílicos (como o bifenilo)."
    },
    {
        "id": "q33",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Diels-Alder Retrorreversível (Retro-Diels-Alder)",
        "enunciado": "O ciclopentadieno monomerizado é uma espécie tão reativa que se dimeriza espontaneamente à temperatura ambiente por reação de Diels-Alder, formando o diciclopentadieno sólido. Para regenerar o monômero líquido puro de ciclopentadieno para uso imediato em sínteses, os químicos submetem o dímero ao processo de 'cracking' ou destilação a cerca de $180^\circ\text{C}$. Essa regeneração térmica baseia-se:",
        "alternativas": [
            "A) na quebra radicalar homolítica desordenada de todas as ligações pi.",
            "B) na reação de Retro-Diels-Alder, na qual o fornecimento de energia térmica em altas temperaturas supera a barreira de ativação e é favorecido pelo colossal aumento de entropia ($\Delta S^\circ > 0$), convertendo uma molécula de dímero em duas moléculas de monômero.",
            "C) na oxidação do anel bicíclico pelo oxigênio dissolvido no meio.",
            "D) na precipitação de polímeros insolúveis na caldeira do alambique.",
            "E) no deslocamento do equilíbrio pela condensação de gás nitrogênio atmosférico."
        ],
        "gabarito": "B",
        "explicacao": "A reação de Diels-Alder é reversível. Sob temperaturas moderadas, o processo direto é favorecido entalpicamente. Sob aquecimento vigoroso ($180^\circ\text{C}$), o termo entrópico $-T\Delta S^\circ$ passa a dominar a energia livre de Gibbs ($\Delta G^\circ = \Delta H^\circ - T\Delta S^\circ$), pois a quebra do dímero gera duas moléculas de monômero ($\Delta S^\circ > 0$), impulsionando a reação retrorreversa (Retro-Diels-Alder)."
    },
    {
        "id": "q34",
        "habilidade": "EM13CNT101",
        "dificuldade": "intermediario",
        "objeto": "Síntese de Cloretos de Ácido com Cloreto de Tionila",
        "enunciado": "A conversão de ácidos carboxílicos em cloretos de acila (reagentes acilantes altamente reativos) é amplamente realizada tratando-se o ácido com cloreto de tionila ($\text{SOCl}_2$). Uma vantagem operacional decisiva desse reagente em relação a cloretos de fósforo consiste no fato de que:",
        "alternativas": [
            "A) os subprodutos inorgânicos formados são dióxido de enxofre ($\text{SO}_2$) e cloreto de hidrogênio ($\text{HCl}$), ambos gasosos que se desprendem espontaneamente do balão, deixando o cloreto de acila puro sem requerer purificação complexa.",
            "B) a reação ocorre exclusivamente sob temperatura de congelamento em banho de gelo seco.",
            "C) o cloreto de tionila não reage com oxigênio sob nenhuma condição térmica.",
            "D) o enxofre se precipita como sólido cristalino amarelo inerte e inodoro.",
            "E) dispensa o uso de solventes e equipamentos de exaustão em capela."
        ],
        "gabarito": "A",
        "explicacao": "A equação da reação é: $\\text{R}-\\text{COOH} + \\text{SOCl}_2 \\to \\text{R}-\\text{COCl} + \\text{SO}_{2(g)} + \\text{HCl}_{(g)}$. Como os dois subprodutos inorgânicos são gases que escapam continuamente do frasco reacional, o equilíbrio é deslocado irreversivelmente para a direita e o cloreto de ácido resultante é facilmente isolado com altíssimo grau de pureza."
    },
    {
        "id": "q35",
        "habilidade": "EM13CNT309",
        "dificuldade": "intermediario",
        "objeto": "Glicerina como Coproduto da Indústria de Biodiesel e Valorização",
        "enunciado": "A expansão em larga escala da produção de biodiesel a partir da transesterificação de óleos vegetais gerou um excedente massivo de glicerol (glicerina residual) no mercado químico mundial. Dentre as rotas modernas de valorização química sustentável da glicerina residual, inclui-se a sua conversão em:",
        "alternativas": [
            "A) gás nobre inerte por condensação fracionada.",
            "B) propan-1,3-diol, carbonato de glicerol e ácido acrílico através de biotransformações fermentativas e processos catalíticos de desidratação e oxidação.",
            "C) querosene de aviação por decantação estática.",
            "D) benzeno puro por eletrólise aquosa alcalina.",
            "E) sais de amônio quaternário por aquecimento sob vácuo."
        ],
        "gabarito": "B",
        "explicacao": "O excedente de glicerol derivado da produção de biodiesel é uma importante plataforma da química renovável (biorrefinaria). Ele pode ser convertido cataliticamente ou biotecnologicamente em solventes ecológicos (carbonato de glicerol), intermediários poliméricos (propan-1,3-diol) e monômeros vinílicos (acroleína e ácido acrílico)."
    },
    {
        "id": "q36",
        "habilidade": "EM13CNT101",
        "dificuldade": "intermediario",
        "objeto": "Adição de Grignard a Cloretos de Acila",
        "enunciado": "Considere a síntese orgânica na qual um derivado de ácido carboxílico altamente reativo, o cloreto de acetila ($\text{CH}_3\text{COCl}$), é submetido ao ataque de dois equivalentes molares de um reagente organometálico de Grignard ($\text{CH}_3\text{MgCl}$ em éter anidro). Após o término da reação e subsequente hidrólise com solução aquosa acidulada, a função orgânica e o composto isolado caracterizam-se como:",
        "alternativas": [
            "A) álcool secundário alifático linear.",
            "B) álcool terciário, especificamente o 2-metilpropan-2-ol (álcool terc-butílico).",
            "C) éter dietílico por desidratação imediata.",
            "D) anidrido acético puríssimo.",
            "E) ácido acético e cloro gasoso."
        ],
        "gabarito": "B",
        "explicacao": "O primeiro equivalente de reagente de Grignard ataca o cloreto de acila via adição-eliminação nucleofílica, expulsando o íon cloreto como bom grupo abandonador e gerando acetona ($\text{CH}_3\text{COCH}_3$). A acetona consome imediatamente o segundo mol de $\text{CH}_3\text{MgCl}$, fornecendo após hidrólise o álcool terc-butílico $[(\text{CH}_3)_3\text{C}-\text{OH}]$."
    },
    {
        "id": "q37",
        "habilidade": "EM13CNT104",
        "dificuldade": "intermediario",
        "objeto": "Copulação Azoica de Sais de Diazônio (Corantes Azo)",
        "enunciado": "O processo de copulação azoica envolve o tratamento de um cátion benzenodiazônio fresco com compostos aromáticos fortemente ativados, tais como fenóis em meio alcalino brando ou aminas aromáticas em meio fracamente ácido. Essa reação é de primordial importância industrial para a síntese de:",
        "alternativas": [
            "A) plásticos termofixos biodegradáveis.",
            "B) corantes e pigmentos azoicos intensamente coloridos (como o alaranjado de metila e o vermelho de metila), caracterizados pela presença do grupamento cromóforo azo ($-\\text{N}=\\text{N}-$).",
            "C) solventes orgânicos inflamáveis incolores.",
            "D) combustíveis de alta octanagem desprovidos de insaturações.",
            "E) aminoácidos sulfurados essenciais para ração animal."
        ],
        "gabarito": "B",
        "explicacao": "O cátion diazônio é um eletrófilo fraco que ataca anéis aromáticos altamente ativados em posições orto ou para em uma clássica substituição eletrofílica aromática ($S_E\text{Ar}$). A formação da ponte azo ($-\text{N}=\text{N}-$) conecta dois sistemas aromáticos em extensa conjugação pi, absorvendo luz visível e originando a mais importante classe de corantes têxteis: os corantes azoicos."
    },
    {
        "id": "q38",
        "habilidade": "EM13CNT101",
        "dificuldade": "intermediario",
        "objeto": "Reação de Acilação com Anidridos de Ácido",
        "enunciado": "A síntese laboratorial e industrial do ácido acetilsalicílico (aspirina) realiza-se tratando o ácido salicílico (ácido 2-hidroxibenzoico) com anidrido acético na presença de gotas de ácido fosfórico ou sulfúrico como catalisador. Essa transformação constitui uma reação de:",
        "alternativas": [
            "A) redução do grupo carboxila a álcool primário.",
            "B) esterificação (acetilação) do grupo hidroxila fenólico pelo anidrido de ácido, liberando ácido acético como subproduto.",
            "C) desidratação intramolecular com fechamento de lactona aromática.",
            "D) substituição radicalar nos carbonos do anel benzenoide.",
            "E) condensação aldólica com eliminação de gás monóxido de carbono."
        ],
        "gabarito": "B",
        "explicacao": "O oxigênio da hidroxila fenólica do ácido salicílico ataca nucleofilicamente o carbono da carbonila do anidrido acético ativado por ácido. Ocorre a saída de um ânion acetato como ácido acético ($\text{CH}_3\text{COOH}$), esterificando o fenol e gerando o ácido acetilsalicílico (aspirina)."
    },
    {
        "id": "q39",
        "habilidade": "EM13CNT101",
        "dificuldade": "intermediario",
        "objeto": "Diferença entre Transesterificação Ácida e Básica",
        "enunciado": "A transesterificação de triacilgliceróis para obtenção de biodiesel pode ser conduzida sob catálise ácida homogênea ($\text{H}_2\text{SO}_4$) ou alcalina homogênea ($\text{NaOH}/\text{KOH}/\text{NaOCH}_3$). Em relação a essas duas rotas industriais, é correto afirmar que:",
        "alternativas": [
            "A) a catálise ácida é ordens de magnitude mais rápida que a catálise alcalina em qualquer condição térmica.",
            "B) a catálise alcalina é muito mais rápida (taxas até 4.000 vezes superiores) e opera sob temperaturas moderadas ($60^\circ\text{C}$), sendo a rota preferida industrialmente para óleos refinados de baixa acidez, enquanto a catálise ácida é mais lenta mas imune à formação indesejada de sabões na presença de matérias-primas com alto teor de ácidos graxos livres.",
            "C) a catálise ácida não gera glicerol como coproduto.",
            "D) a catálise alcalina necessita obrigatoriamente de vácuo absoluto de 0,001 mmHg.",
            "E) ambas as rotas destroem a cadeia hidrocarbônica dos ésteres graxos gerando fuligem."
        ],
        "gabarito": "B",
        "explicacao": "O íon alcóxido formado na catálise alcalina é um nucleófilo potentíssimo, tornando a transesterificação alcalina muito veloz. Porém, se houver ácidos graxos livres no óleo, a base sofre saponificação. A catálise ácida é substancialmente mais lenta, mas não consome base e converte simultaneamente ácidos graxos livres em ésteres por esterificação de Fischer, sendo a escolha para óleos ácidos brutos."
    },
    {
        "id": "q40",
        "habilidade": "EM13CNT302",
        "dificuldade": "intermediario",
        "objeto": "Diels-Alder Intramolecular (IMDA)",
        "enunciado": "A cicloadição de Diels-Alder intramolecular (IMDA) consiste na reação na qual tanto o dieno conjugado quanto o dienófilo encontram-se conectados covalentemente na mesmíssima cadeia poliatômica precursora. Essa metodologia é celebrada na síntese total de produtos naturais policíclicos porque:",
        "alternativas": [
            "A) anula a formação de ligações carbono-carbono saturadas.",
            "B) constrói simultaneamente dois novos anéis fundidos ou em ponte e até quatro novos centros estereogênicos quirais com altíssimo controle estereoquímico em uma única etapa reacional limpa.",
            "C) degrada a molécula em hidrocarbonetos aromáticos voláteis de baixa massa molar.",
            "D) independe do alinhamento geométrico e da conformação s-cis dos orbitais pi.",
            "E) ocorre exclusivamente na presença de sais de cianeto insolúveis."
        ],
        "gabarito": "B",
        "explicacao": "Na reação IMDA, a proximidade espacial das duas unidades insaturadas na mesma molécula reduz a barreira entrópica de colisão. O fechamento simultâneo das duas ligações sigma fecha dois anéis fundidos (como sistemas decalínicos ou hidrindânicos) e estabelece simultaneamente e de maneira previsível a estereoquímica de múltiplos centros quirais."
    }
]

QUESTOES_DIFICEIS = [
    {
        "id": "q41",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Mecanismo da Esterificação de Fischer em Ácidos Mesitoicos (Mecanismo AAC1)",
        "enunciado": "O ácido 2,4,6-trimetilbenzoico (ácido mesitoico) não sofre esterificação de Fischer convencional quando aquecido com metanol na presença de quantidades catalíticas de ácido sulfúrico diluído, devido ao severo impedimento estérico imposto pelos dois grupos metila orto que bloqueiam o ataque nucleofílico ao carbono carbonílico. No entanto, quando o ácido mesitoico é dissolvido em ácido sulfúrico concentrado puro a $100\%$ e a solução resultante é vertida sobre metanol gelado, obtém-se o mesitoato de metila com rendimento quase quantitativo. Esse fenômeno fundamenta-se:",
        "alternativas": [
            "A) na sublimação térmica dos grupos metila sob ação do ácido concentrado.",
            "B) na operação pelo mecanismo AAC1 (Acil-Clivagem Unimolecular), no qual o ácido sulfúrico concentrado atua como desidratante vigoroso protonando a hidroxila e promovendo a expulsão de água para gerar um intermediário cátion acílio planar linear $[\text{Ar}-\text{C}^+\equiv\text{O}]$, livre de impedimento estérico, que é atacado instantaneamente pelo metanol.",
            "C) na destruição da aromaticidade do anel mesitoico por quebra homolítica reversível.",
            "D) na conversão prévia do metanol em gás metano puro antes da condensação.",
            "E) na precipitação de sulfato de metila cristalino que atua como catalisador heterogêneo."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Formação do cátion acílio em meio superácido: Em $\text{H}_2\text{SO}_4$ concentrado puro, a protonação da hidroxila da carboxila do ácido mesitoico é seguida da saída unimolecular espontânea de uma molécula de água. O intermediário gerado é o cátion acílio $[\text{Ar}-\text{C}^+\equiv\text{O} \leftrightarrow \text{Ar}-\text{C}=\text{O}^+]$.\n- **Etapa 2:** Geometria linear desimpedida e ataque do álcool: O cátion acílio possui hibridização $sp$ no carbono com geometria rigorosamente linear. Os substituintes orto volumosos não conseguem impor impedimento estérico frontal ao carbono acílio linear desprovido de substituintes tetraédricos. Ao verter em metanol, o álcool colide desimpedido com o centro eletrofílico linear, capturando o cátion e liberando o éster com alto rendimento."
    },
    {
        "id": "q42",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Acoplamento Cruzado de Suzuki-Miyaura (Catálise com Paládio)",
        "enunciado": "Contemplado com o Prêmio Nobel em 2010, o acoplamento cruzado de Suzuki-Miyaura é um dos pilares da química sintética moderna para a construção de ligações carbono-carbono entre haletos de arila e ácidos arilborônicos catalisada por paládio(0) em meio básico aquoso. A sequência rigorosa de etapas elementares que compõem o ciclo catalítico de Suzuki é expressa por:",
        "alternativas": [
            "A) eliminação redutiva, adição nucleofílica, quebra radicalar e precipitação de paládio.",
            "B) adição oxidativa do haleto de arila ao $\text{Pd}^0$, transmetalação mediada pela base com o ácido arilborônico ativado e eliminação redutiva do produto biarílico com regeneração do catalisador ativo de $\text{Pd}^0$.",
            "C) oxidação enérgica do solvente com transferência concertada de elétrons de boro.",
            "D) isomerização cis-trans, hidrogenação catalítica heterogênea e descarbonilação térmica.",
            "E) cicloadição pericíclica $[4+2]$ concertada de Diels-Alder em fase gasosa."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Adição oxidativa e ativação da base: O catalisador de $\text{Pd}^0$ insere-se na ligação $\text{Ar}-X$, oxidando-se a $\text{Pd(II)}$ (adição oxidativa). A base alcalina adicionada ($\text{OH}^-$ ou $\text{CO}_3^{2-}$) coordena-se ao átomo de boro do ácido borônico gerando um ânion boronato tetracoordenado ('borato'), aumentando exponencialmente a nucleofilicidade do grupo arila.\n- **Etapa 2:** Transmetalação e eliminação redutiva: Ocorre a transferência do radical arila do boro para o paládio(II) (transmetalação). Em seguida, os dois grupos arila contíguos no paládio sofrem acoplamento concertado na etapa de eliminação redutiva, formando a ligação covalente $\text{Ar}-\text{Ar}'$ e liberando o complexo de $\text{Pd}^0$ intacto para reiniciar o ciclo."
    },
    {
        "id": "q43",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Regra Endo e Orbitais Moleculares em Diels-Alder com Dienos Cíclicos",
        "enunciado": "Ao se realizar a cicloadição de Diels-Alder entre o ciclopentadieno e o maleato de dimetila sob condições de equilíbrio termodinâmico a temperaturas elevadas ($>150^\circ\text{C}$ e tempos longos de reação), constata-se uma inversão da composição isomérica em relação à reação a frio: o diastereômero exo passa a ser o produto preponderante em detrimento do endo. A razão termodinâmica para essa prevalência do produto exo a altas temperaturas decorre do fato de:",
        "alternativas": [
            "A) o isômero exo sofrer menos repulsão estérica de Van der Waals na estrutura rígida final do biciclo[2.2.1]hepteno, pois os grupos éster volumosos apontam para fora da cavidade côncava inferior do anel bicíclico, conferindo maior estabilidade termodinâmica global ($\Delta G^\circ_{\text{exo}} < \Delta G^\circ_{\text{endo}}$).",
            "B) o produto endo ser destruído por combustão oxidativa seletiva.",
            "C) a ponte metilênica se decompor liberando gás metano em temperaturas elevadas.",
            "D) o maleato de dimetila sofrer racemização óptica em fase gasosa.",
            "E) o anel bicíclico sofrer fissão heterolítica das ligações sigma centrais."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Controle cinético (endo a frio): A temperaturas moderadas, as interações orbitais secundárias atrativas diminuem a energia de ativação do estado de transição endo, tornando-o o produto cinético majoritário.\n- **Etapa 2:** Controle termodinâmico (exo a quente): No aduto endo final, os grupos funcionais éster ficam posicionados sob a ponte bicíclica em arranjo côncavo, sofrendo severo apinhamento estéreo com os hidrogênios inferiores das posições 5 e 6 do anel. No diastereômero exo, os grupos éster apontam para a face convexa externa livre de impedimento estéreo. Em temperaturas elevadas onde a reação torna-se reversível (retro-Diels-Alder), prevalece o produto termodinâmico mais estável: o isômero exo."
    },
    {
        "id": "q44",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Transesterificação Enzimática e Resolução Cinética de Enantiômeros",
        "enunciado": "A transesterificação catalisada por lipases imobilizadas (como a lipase de *Candida antarctica* B, CAL-B) em solventes orgânicos anidros utilizando acetato de vinila ou acetato de etila como doador de acila é uma das metodologias mais refinadas para a resolução cinética de álcoois racêmicos secundários. A particularidade que garante a irreversibilidade quantitativa desse processo quando se emprega o acetato de vinila consiste no fato de que:",
        "alternativas": [
            "A) o álcool vinílico liberado como subproduto colapsa instantaneamente por tautomeria ceto-enólica irreversível em etanal (acetaldeído), retirando o coproduto do equilíbrio e impedindo a reação reversa de hidrólise.",
            "B) o acetato de vinila quebra a enzima em aminoácidos insolúveis.",
            "C) a lipase evapora o solvente orgânico por aquecimento metabólico.",
            "D) os dois enantiômeros sofrem combustão seletiva no sítio enzimático.",
            "E) o acetaldeído gerado atua como catalisador de Friedel-Crafts no meio."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Resolução cinética enantiosseletiva: O sítio ativo quiral da lipase reconhece preferencialmente apenas um dos enantiômeros do álcool secundário racêmico (geralmente o enantiômero R), esterificando-o enquanto deixa o enantiômero S intacto.\n- **Etapa 2:** Força motriz da tautomeria irreversível: Ao transferir o grupo acila para o álcool, o acetato de vinila libera etenol ($\text{CH}_2=\text{CH}-\text{OH}$), um enol instável. O etenol tautomeriza-se instantaneamente para etanal (acetaldeído). Como o aldeído formado não possui hidroxila para realizar a reação inversa, o processo torna-se estritamente irreversível e com rendimento termodinâmico de $100\%$ sobre o enantiômero selecionado."
    },
    {
        "id": "q45",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Reação de Nef e Conversão de Nitrocompostos em Carbonilados",
        "enunciado": "A clássica Reação de Nef consiste no tratamento de nitroalcanos primários ou secundários com base forte concentrada para gerar o sal de nitronato estável, seguido pela adição súbita da solução alcalina sobre ácido sulfúrico aquoso concentrado a frio. Essa transformação promove a conversão do nitrocomposto em:",
        "alternativas": [
            "A) hidrocarboneto alcano correspondente sem perda de massa.",
            "B) aldeídos (a partir de nitroalcanos primários) ou cetonas (a partir de nitroalcanos secundários) com liberação estequiométrica de óxido nitroso ($\text{N}_2\text{O}$) gasoso.",
            "C) aminas primárias por redução extrema com solvente.",
            "D) sais de diazônio explosivos em temperatura ambiente.",
            "E) anidridos carboxílicos cíclicos simétricos."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Desprotonação e protonação ácida do nitronato: A base converte o nitroalcano em seu ânion nitronato. Ao ser vertido em ácido concentrado a frio, o nitronato é protonado no oxigênio formando o ácido nitrônico (forma aci).\n- **Etapa 2:** Hidrólise e fragmentação: O ácido nitrônico protonado sofre ataque nucleofílico da molécula de água em seu carbono $\alpha$. A fragmentação subsequente da espécie hidratada cliva a ligação carbono-nitrogênio, colapsando o esqueleto carbônico na respectiva carbonila ($\text{C}=\text{O}$, gerando aldeído ou cetona) e expulsando o nitrogênio na forma de óxido nitroso ($\text{N}_2\text{O}$) e água."
    },
    {
        "id": "q46",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Esterificação com Reagentes de Acoplamento de Carbodi-imida (DCC/DMAP)",
        "enunciado": "Em síntese orgânica de biomoléculas e fármacos lábeis (como na síntese de peptídeos ou esterificação de Steglich), a reação entre um ácido carboxílico e um álcool secundário ou terciário em temperatura ambiente é promovida por diciclo-hexilcarbodi-imida (DCC) e uma quantidade catalítica de 4-dimetilaminopiridina (DMAP). A razão pela qual o método de Steglich opera suavemente a $25^\circ\text{C}$ sem aquecimento ácido reside no fato de:",
        "alternativas": [
            "A) a DCC evaporar a água do meio sob forma de aerossol gasoso inerte.",
            "B) o ácido carboxílico reagir com a carbodi-imida gerando uma O-acilisoureia intermediária altamente ativada, que é capturada pelo nucleófilo catalítico DMAP gerando um intermediário acilpiridínio muito eletrofílico, atacado pelo álcool com precipitação irreversível da diciclo-hexilureia (DCU) insolúvel.",
            "C) a DMAP atuar como agente redutor forte que quebra as ligações duplas.",
            "D) a reação dispensar qualquer solvente e ocorrer exclusivamente em fase sólida.",
            "E) os álcoois sofrerem isomerização para ésteres por radiação visível."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Ativação do ácido pela DCC: O carboxilato adiciona-se à ligação $\text{N}=\text{C}=\text{N}$ da DCC formando a O-acilisoureia. Essa espécie é um potente agente acilante equivalente a um anidrido misto ativado.\n- **Etapa 2:** Catálise nucleofílica por DMAP e força motriz da DCU: A DMAP ataca a O-acilisoureia gerando um cátion acilpiridínio ativado e expulsando a $N,N'$-diciclo-hexilureia (DCU), sólido branco insolúvel que precipita do solvente orgânico, fornecendo a força motriz termodinâmica irreversível da reação. O álcool ataca o acilpiridínio regenerando a DMAP e isolando o éster limpo a $25^\circ\text{C}$."
    },
    {
        "id": "q47",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Transesterificação sob Catálise Heterogênea (Biodiesel de 2ª Geração)",
        "enunciado": "A transesterificação heterogênea empregando catalisadores sólidos básicos (como óxido de cálcio, $\text{CaO}$, hidrotalcitas ou zeólitas básicas) tem sido amplamente investigada para substituir os catalisadores homogêneos solúveis ($\text{NaOH}/\text{KOH}$) na indústria de biocombustíveis. O principal avanço ambiental e tecnológico proporcionado pela catálise heterogênea reside no fato de:",
        "alternativas": [
            "A) converter o biodiesel em gás natural pressurizado durante o processo.",
            "B) permitir a recuperação e reutilização imediata do catalisador sólido por simples filtração mecânica, eliminando as onerosas e poluentes etapas industriais de lavagem aquosa ácida e descarte de efluentes salinos que neutralizam os catalisadores homogêneos solúveis.",
            "C) eliminar completamente a produção de glicerol coproduto da reação.",
            "D) permitir o uso de água residual como reagente nucleofílico principal.",
            "E) dispensar o uso de metanol ou etanol na cadeia de produção."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Desvantagens dos catalisadores homogêneos convencionais: A catálise homogênea com $\text{NaOH}$ exige neutralização com ácido, lavagens sucessivas com água para remover sais e glicerina e complexo tratamento de efluentes líquidos.\n- **Etapa 2:** Vantagens da catálise heterogênea sólida: Catalisadores sólidos como o $\text{CaO}$ mantêm os sítios ativos básicos na superfície do mineral insolúvel. Após a reação, o catalisador é recuperado por decantação ou filtração simples, reduzindo custos de purificação, permitindo múltiplos ciclos de reuso e gerando glicerina pura livre de sais alcalinos solúveis."
    },
    {
        "id": "q48",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Síntese de Cloretos de Ácido via Reagente de Ghosez",
        "enunciado": "O reagente de Ghosez (1-cloro-N,N,2-trimetilprop-1-en-1-amina) é um reagente moderno e extremamente suave para converter ácidos carboxílicos sensíveis em cloretos de acila sob condições rigorosamente neutras. A reação opera por:",
        "alternativas": [
            "A) oxidação térmica com quebra de todas as ligações carbono-nitrogênio.",
            "B) ataque nucleofílico do carboxilato ao carbono ativado da cloro-enamina com expulsão de cloreto, gerando um intermediário imínio ativado que sofre subsequente ataque do íon cloreto livre liberando o cloreto de acila puro e a N,N-dimetilisobutiramida neutra como subproduto inerte não ácido.",
            "C) quebra homolítica de radicais livres assistida por luz infravermelha.",
            "D) precipitação instantânea de polímeros acrílicos condutores no meio.",
            "E) conversão quantitativa de ácidos carboxílicos em aldeídos voláteis."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Formação do aduto imínio ativado: O oxigênio do ácido carboxílico ataca o centro da cloro-enamina (reagente de Ghosez), ejetando o átomo de cloro como íon cloreto ($\text{Cl}^-$) e formando um intermediário imínio-éster acílico de alta reatividade.\n- **Etapa 2:** Deslocamento nucleofílico neutro: O íon cloreto livre ataca a carbonila do acila, colapsando o intermediário e expulsando a $N,N$-dimetilisobutiramida neutra. A enorme vantagem desse método sobre o cloreto de tionila ou cloreto de oxalila é a ausência total de desprendimento de $\text{HCl}$ ácido gasoso, viabilizando a síntese de haletos de acila em moléculas portadoras de grupos ácido-sensíveis (como acetais ou éteres de silício)."
    },
    {
        "id": "q49",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Diels-Alder Heteroatômica (Hetero-Diels-Alder)",
        "enunciado": "A cicloadição de Hetero-Diels-Alder (HDA) ocorre quando um dos participantes insaturados contém um heteroátomo incorporado na ligação múltipla (como um aldeído $\text{C}=\text{O}$, uma imina $\text{C}=\text{N}$ ou um composto nitroso $\text{N}=\text{O}$). Quando o buta-1,3-dieno reage com formaldeído ($\text{H}_2\text{C}=\text{O}$) na presença de um ácido de Lewis como catalisador, o composto heterocíclico saturado/insaturado obtido é um derivado de:",
        "alternativas": [
            "A) piridina aromática em etapa única.",
            "B) 3,6-di-hidro-2H-pirano (éter cíclico insaturado de seis membros).",
            "C) pirrolidina saturada de cinco membros.",
            "D) ciclo-hexano puro sem heteroátomo.",
            "E) anidrido succínico cíclico."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Participação da ligação carbonila como dienófilo: Na reação hetero-Diels-Alder oxigenada, a ligação dupla carbono-oxigênio ($\text{C}=\text{O}$) do formaldeído atua como o componente $2\pi$ da cicloadição concertada.\n- **Etapa 2:** Fechamento do heterociclo pirânico: Os 4 elétrons pi do buta-1,3-dieno interagem concertadamente com os 2 elétrons da carbonila ativada por ácido de Lewis, consolidando duas novas ligações sigma (uma $\text{C}-\text{C}$ e uma $\text{C}-\text{O}$) e uma nova dupla $\text{C}=\text{C}$, gerando o anel de seis membros oxigenado correspondente ao 3,6-di-hidro-2H-pirano."
    },
    {
        "id": "q50",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Saponificação de Ésteres com Oxigênio Quiral e Mecanismo BAC2",
        "enunciado": "A hidrólise alcalina (saponificação) de ésteres alifáticos simples procede canonicamente pelo mecanismo BAC2 (Clivagem Básica Acila-Oxigênio Bimolecular). Ao se submeter um éster derivado de um álcool secundário opticamente ativo quiral puro, como o (R)-2-acetoxioctano, à saponificação com hidróxido de sódio aquoso a quente, o produto alcoólico secundário isolado (octan-2-ol) apresentará:",
        "alternativas": [
            "A) inversão completa de configuração com formação de 100% de (S)-octan-2-ol.",
            "B) retenção rigorosa e absoluta de configuração com obtenção de 100% do enantiômero (R)-octan-2-ol, comprovando que a clivagem na saponificação ocorre exclusivamente na ligação acila-oxigênio sem tocar em nenhuma das ligações do centro estereogênico quiral do álcool.",
            "C) perda total de atividade óptica por racemização fotoquímica em meio básico.",
            "D) destruição do esqueleto de octano com desprendimento de gás metano.",
            "E) inversão de quiralidade nos átomos de oxigênio da molécula."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Mecanismo da saponificação (BAC2): O íon hidróxido ($\text{OH}^-$) ataca o carbono da carbonila acílica do éster gerando o intermediário tetraédrico. O colapso desse intermediário elimina o ânion alcóxido ($\text{R}-\text{O}^-$), quebrando a ligação acila-oxigênio ($\text{R}-\text{CO} \text{ --- } \text{O}-\text{R}'$).\n- **Etapa 2:** Retenção absoluta de estereoquímica: Como a ligação covalente entre o átomo de oxigênio e o carbono estereogênico quiral ($\text{O}-\text{C}^*$) permanece absolutamente intocada durante todo o curso reacional, a configuração espacial tridimensional original do álcool é $100\%$ preservada, isolando o (R)-octan-2-ol com retenção perfeita de configuração."
    },
    {
        "id": "q51",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Acoplamento Cruzado de Sonogashira (Alcinos Terminais com Haletos de Arila)",
        "enunciado": "O acoplamento cruzado de Sonogashira é um método consagrado para a síntese de alcinos conjugados e diarilalcinos a partir da reação entre um alcino terminal ($\text{R}-\text{C}\equiv\text{CH}$) e um haleto de arila ou vinila ($\text{Ar}-X$). O sistema catalítico opera através de uma co-catálise sinérgica que emprega obrigatoriamente:",
        "alternativas": [
            "A) paládio metálico associado a um sal de cobre(I) (como $\text{CuI}$) e uma base amínica orgânica.",
            "B) ferro metálico em ácido nítrico fumegante.",
            "C) sódio metálico e amônia anidra criogênica.",
            "D) platina coloidal dispersa em solvente clorado sob vácuo.",
            "E) ácido sulfúrico concentrado e permanganato de potássio."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Ciclo catalítico do cobre (Ciclo A): O sal de cobre(I) coordena-se ao alcino terminal na presença da amina básica, que desprotona o alcino gerando um acetileto de cobre(I) intermediário in situ sem requerer bases organometálicas fortes.\n- **Etapa 2:** Ciclo catalítico do paládio (Ciclo B): O complexo de paládio(0) sofre adição oxidativa com o haleto de arila ($\text{Ar}-X \to \text{Ar}-\text{Pd(II)}-X$). Em seguida, ocorre a transmetalação entre o acetileto de cobre e o complexo de paládio, transferindo o grupo alquinila para o paládio. A subsequente eliminação redutiva consolida a nova ligação $\text{Ar}-\text{C}\equiv\text{C}-\text{R}$ e regenera o $\text{Pd}^0$ ativo."
    },
    {
        "id": "q52",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Síntese de Éteres pelo Método de Mitsunobu",
        "enunciado": "Na síntese orgânica fina, o método de Mitsunobu converte um álcool secundário e um pronucleófilo ácido (como um fenol, ácido carboxílico ou imida) em um éter, éster ou amina na presença de trifenilfosfina ($\text{PPh}_3$) e azodicarboxilato de dietila ($\text{DEAD}$). Em relação à estereoquímica do álcool secundário quiral de partida, a reação de Mitsunobu opera com:",
        "alternativas": [
            "A) retenção rigorosa da configuração óptica com mecanismo intramolecular syn.",
            "B) inversão de configuração estrita e completa ($100\%$ de inversão do centro estereogênico via mecanismo de deslocamento bimolecular $S_N2$ no carbono alifático).",
            "C) racemização termodinâmica completa por formação de carbocátion planar livre.",
            "D) dimerização radicalar com quebra de todas as ligações pi da fosfina.",
            "E) clivagem do esqueleto carbônico com liberação de monóxido de carbono."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Ativação do álcool pelo aduto fosfina-DEAD: A trifenilfosfina e o DEAD formam o aduto de betaina. O oxigênio do álcool ataca o átomo de fósforo, convertendo a hidroxila em um excelente grupo abandonador alcoxifosfônio $[-\text{O}-\text{P}^+\text{Ph}_3]$.\n- **Etapa 2:** Deslocamento $S_N2$ com inversão estérica de Walden: O nucleófilo desprotonado ataca o carbono do centro quiral pela face dorsal (oposta ao grupo oxifosfônio), quebrando a ligação $\text{C}-\text{O}$ em um clássico deslocamento bimolecular $S_N2$, gerando o produto com inversão estrita de configuração e óxido de trifenilfosfina ($\text{O}=\text{PPh}_3$) altamente estável como subproduto."
    },
    {
        "id": "q53",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Acoplamento de Heck (Alquilação de Alcenos por Catálise com Paládio)",
        "enunciado": "A Reação de Mizoroki-Heck (Prêmio Nobel de 2010) promove a funcionalização direta de alcenos através do acoplamento com haletos de arila ou vinila na presença de catalisador de $\text{Pd}^0$ e uma base orgânica a quente. A etapa do ciclo catalítico que é responsável pela determinação da estereoquímica trans predominante no produto alceno substituído consiste na:",
        "alternativas": [
            "A) clivagem homolítica de radicais livres assistida por solvente alcoólico.",
            "B) $\beta$-eliminação de hidreto sincrônica estereoespecífica a partir do complexo arilalquilpaládio intermediário, na qual o átomo de hidrogênio e o paládio devem obrigatoriamente alinhar-se em conformação syn-coplanar antes da ejeção, gerando preferencialmente o alceno trans termodinamicamente mais estável.",
            "C) precipitação do paládio coloidal na forma de óxidos insolúveis.",
            "D) inversão de Walden durante a transferência de elétrons da base.",
            "E) combustão parcial do alceno na superfície cristalina do reator."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Migração e inserção sin da ligação dupla: Após a adição oxidativa do $\text{Ar}-X$ ao $\text{Pd}^0$, o alceno coordena-se ao complexo e sofre inserção migratória syn da ligação aril-paládio através da ligação dupla ($\text{C}=\text{C}$).\n- **Etapa 2:** Rotação conformacional e $\beta$-eliminação de hidreto syn: Para sofrer a etapa seguinte de $\beta$-eliminação de hidreto, o complexo de paládio precisa alinhar-se em conformação rigorosamente syn-coplanar ($0^\circ$) com um hidrogênio $\beta$. A rotação conformacional que minimiza as repulsões estéricas entre o grupo arila volumoso e a cadeia alquila posiciona os substituintes em lados opostos, fornecendo quase com exclusividade o alceno de geometria trans ((E)-alceno)."
    },
    {
        "id": "q54",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Reação de Diels-Alder com Alcinos Dienófilos (Síntese de Ciclo-hexa-1,4-dienos)",
        "enunciado": "Quando um alcino ativado contendo grupos retiradores de elétrons, como o acetilenodicarboxilato de dimetila ($\text{CH}_3\text{OOC}-\text{C}\equiv\text{C}-\text{COOCH}_3$), atua como dienófilo em uma cicloadição de Diels-Alder com o buta-1,3-dieno, o produto cíclico obtido difere dos adutos usuais de alcenos por conter:",
        "alternativas": [
            "A) um anel de seis membros com duas ligações duplas carbono-carbono isoladas (ciclo-hexa-1,4-dieno 1,2-dissubstituído), uma vez que a ligação tripla consome apenas um par de elétrons pi na cicloadição, mantendo sua segunda ligação pi intacta no esqueleto cíclico.",
            "B) um anel aromático benzenoide totalmente planar em etapa única a frio.",
            "C) um anel ciclobutênico fundido tensionado.",
            "D) uma cadeia polimérica linear aberta desprovida de ciclos.",
            "E) um composto diazônico explosivo desprovido de oxigênio."
        ],
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Participação da ligação tripla em Diels-Alder: A ligação tripla $-\text{C}\equiv\text{C}-$ possui duas ligações pi perpendiculares. Na cicloadição $[4+2]$, apenas uma das ligações pi do alcino participa do fluxo de elétrons concertado com o dieno.\n- **Etapa 2:** Estrutura do aduto de ciclo-hexa-1,4-dieno: As duas novas ligações sigma fecham o anel de seis membros, a ligação central do dieno converte-se em uma ligação dupla e a ligação múltipla do dienófilo converte-se de tripla para dupla. Assim, o produto final é um ciclo-hexa-1,4-dieno substituído por dois grupos carboxilato, excelente intermediário para posterior aromatização oxidativa a derivados de benzeno."
    },
    {
        "id": "q55",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Química dos Sabões e Efeito Salting-Out",
        "enunciado": "Na manufatura industrial tradicional de sabão (processo de fervura em caldeiras), após a saponificação completa dos triglicerídeos com soda cáustica aquosa concentrada, adiciona-se uma quantidade expressiva de cloreto de sódio refinado ($\text{NaCl}$) sob agitação. Esse procedimento físico-químico, denominado 'salgamento' (salting-out), tem como função primordial:",
        "alternativas": [
            "A) aumentar o ponto de fusão do glicerol para que ele se solidifique no fundo do tanque.",
            "B) aumentar drasticamente a força iônica da fase aquosa, diminuindo a constante de solubilidade do sal orgânico de carboxilato de sódio (efeito do íon comum $\text{Na}^+$), provocando a separação e coagulação imediata do sabão em uma camada superior flutuante e límpida, enquanto a glicerina permanece dissolvida na salmoura inferior.",
            "C) clorar o esqueleto carbônico das gorduras tornando o sabão mais denso.",
            "D) decompor os resíduos alcalinos em oxigênio e hidrogênio gasosos.",
            "E) neutralizar o cheiro do óleo vegetal através de complexação de cloro."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Aumentando a força iônica e efeito do íon comum: O sabão dissolve-se parcialmente em água quente formando soluções micelares. A adição massiva de $\text{NaCl}$ inunda o meio com cátions $\text{Na}^+$, saturando a fase aquosa e deslocando o equilíbrio de solubilidade dos carboxilatos de sódio ($\text{R}-\text{COO}^-\text{Na}^+$).\n- **Etapa 2:** Separação de fases límpida: O sabão perde sua solubilidade coloidal e coagula na forma de uma crosta sólida esponjosa menos densa que flutua na superfície da caldeira. A glicerina (propan-1,2,3-triol), sendo uma molécula polar não iônica de alta solubilidade em água e salmouras densas, permanece dissolvida na camada aquosa inferior ('lixívia de glicerina'), permitindo o dreno e recuperação isolada de ambos os produtos industriais."
    },
    {
        "id": "q56",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Esterificação de Yamaguchi para Macrolactonização",
        "enunciado": "A Macrolactonização de Yamaguchi é um dos métodos mais poderosos da química sintética moderna para fechar anéis macrocíclicos de grande porte (macrolídeos de 12 a 24 membros, comuns em antibióticos) a partir de $\omega$-hidroxiácidos de cadeia longa. O protocolo utiliza o cloreto de 2,4,6-triclorobenzoíla (reagente de Yamaguchi) na presença de trietilamina e DMAP em alta diluição. O fator crucial que impede a polimerização intermolecular indesejada e favorece o fechamento macrocíclico intramolecular é:",
        "alternativas": [
            "A) a quebra das ligações simples em altas pressões hidrostáticas.",
            "B) a técnica de extrema alta diluição estequiométrica (concentrações molares da ordem de $10^{-3}$ a $10^{-4}\text{ mol/L}$), que minimiza a probabilidade de colisão bimolecular entre duas moléculas separadas, favorecendo cineticamente a aproximação intramolecular das duas extremidades da mesmíssima molécula ativada pelo reagente de Yamaguchi.",
            "C) a formação de ligações covalentes com as paredes de vidro borossilicato do reator.",
            "D) a ausência absoluta de elétrons pi no anel benzênico triclorado.",
            "E) o uso de luz ultravioleta pulsada em banho criogênico de mercúrio."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Ativação pelo anidrido misto de Yamaguchi: O ácido reage com o cloreto de 2,4,6-triclorobenzoíla formando um anidrido misto de esterificação. A presença dos três átomos de cloro desativa o anel triclorado, forçando o ataque nucleofílico a ocorrer exclusivamente na carbonila correta.\n- **Etapa 2:** Efeito cinético de alta diluição (Princípio de Ruggli-Ziegler): O fechamento de anéis macrocíclicos compete com a condensação intermolecular (polimerização). Como a velocidade da reação intramolecular é de primeira ordem ($v_{\text{intra}} = k_{\text{intra}}[\text{Substrato}]$) e a da reação intermolecular é de segunda ordem ($v_{\text{inter}} = k_{\text{inter}}[\text{Substrato}]^2$), operar sob diluição extrema reduz a taxa intermolecular de forma quadrática, canalizando o sistema com altíssimo rendimento para a macrolactonização intramolecular."
    },
    {
        "id": "q57",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Reação de Diels-Alder Catalisada por Ácidos de Lewis e Teoria FMO",
        "enunciado": "A adição de quantidades catalíticas de um ácido de Lewis forte (como $\text{AlCl}_3, \text{BF}_3\cdot\text{OEt}_2$ ou $\text{TiCl}_4$) a uma reação de Diels-Alder convencional entre um dieno e um dienófilo carbonilado (como acroleína ou metil-vinil-cetona) promove um aumento gigantesco na velocidade da reação (milhares de vezes mais rápida a $0^\circ\text{C}$) e melhora drasticamente a regiosseletividade e a seletividade endo. Em termos da Teoria dos Orbitais Moleculares de Fronteira (FMO), essa espetacular ativação catalítica é explicada pelo fato de:",
        "alternativas": [
            "A) o ácido de Lewis quebrar o alceno em radicais livres de carbono monoméricos.",
            "B) o ácido de Lewis coordenar-se ao oxigênio da carbonila do dienófilo, aumentando a retirada de densidade de elétrons e rebaixando substancialmente a energia do orbital molecular desocupado de menor energia (LUMO) do dienófilo, reduzindo o hiato de energia ($\Delta E = E_{\text{LUMO}} - E_{\text{HOMO}}$) com o orbital HOMO do dieno, além de acentuar a polarização e a disparidade entre os coeficientes atômicos dos orbitais de fronteira.",
            "C) o catalisador atuar como base de Arrhenius desprotonando o dieno conjugado.",
            "D) haver precipitação de sais de alumínio que aquecem adiabaticamente a solução.",
            "E) a molécula de dieno perder sua hibridização $sp^2$ planar."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Rebaixamento da energia do LUMO pelo ácido de Lewis: A coordenação de um ácido de Lewis ao oxigênio carbonílico polariza intensamente a ligação $\text{C}=\text{O}$, drenando elétrons do sistema pi do dienófilo. Isso provoca um rebaixamento considerável no nível de energia do orbital $\text{LUMO}$, estreitando a diferença energética com o $\text{HOMO}$ do dieno, o que reduz dramaticamente a energia livre de ativação ($\Delta G^\ddagger$) do estado de transição.\n- **Etapa 2:** Amplificação da regiosseletividade e estereoespecificidade: A coordenação assimétrica acentua a diferença de magnitude entre os coeficientes dos orbitais nos dois carbonos da dupla do dienófilo, amplificando o direcionamento regioquímico da sobreposição e fortalecendo as interações orbitais secundárias responsáveis pela seletividade endo."
    },
    {
        "id": "q58",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Hidrólise de Ésteres com Oxigênio Terciário em Meio Ácido (Mecanismo AAL1)",
        "enunciado": "A desproteção de ésteres terc-butílicos (como o acetato de terc-butila, $\text{CH}_3\text{COOC}(\text{CH}_3)_3$) na presença de ácido trifluoroacético ($\text{TFA}$) em diclorometano à temperatura ambiente é amplamente utilizada para regenerar ácidos carboxílicos em síntese orgânica. Diferentemente dos ésteres primários (que se hidrolisam via mecanismo AAC2 com ataque de água na carbonila), o éster terc-butílico sofre clivagem rápida pelo mecanismo AAL1 (Clivagem Ácida Alquila-Oxigênio Unimolecular). O diferencial mecanístico desse processo decorre:",
        "alternativas": [
            "A) da volatilidade do grupo acetato que sublima como anidrido acético.",
            "B) da protonação do oxigênio éter seguida pela quebra heterolítica unimolecular da ligação alquil-oxigênio ($\text{C}-\text{O}$), liberando diretamente o ácido carboxílico intacto e gerando o cátion terc-butila estável, que perde um próton para a base do meio gerando 2-metilpropeno (isobuteno) gasoso.",
            "C) da redução do éster a hidrocarboneto saturado por transferência de hidreto.",
            "D) da formação transitória de carbenos aromáticos de alta energia livre.",
            "E) da inversão completa da quiralidade dos átomos de carbono da carbonila."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Protonação e quebra unimolecular da ligação $\text{C}-\text{O}$: Em meio ácido forte ($\text{TFA}$), o oxigênio do éster protona-se. Em vez de receber um ataque nucleofílico na carbonila impedida, a molécula sofre clivagem heterolítica na ligação entre o oxigênio e o carbono terc-butílico (mecanismo AAL1).\n- **Etapa 2:** Força motriz da expulsão do carbocátion terciário estável: A quebra é impulsionada pela formação do carbocátion terc-butila $[(\text{CH}_3)_3\text{C}^+]$ excepcionalmente estável. O cátion perde rapidamente um próton beta, desprendendo gás 2-metilpropeno (isobuteno), enquanto o ácido carboxílico desprotegido permanece na solução, constituindo uma das reações de desproteção mais limpas da síntese de fármacos peptídicos."
    },
    {
        "id": "q59",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Reação de Diels-Alder com Demanda Eletrônica Inversa (IEDDA)",
        "enunciado": "A cicloadição de Diels-Alder de Demanda Eletrônica Inversa (IEDDA), consagrada na química bioortogonal moderna e imagem molecular in vivo (como a reação entre 1,2,4,5-tetrazinas e trans-ciclo-octenos tensionados), difere fundamentalmente da cicloadição de Diels-Alder clássica porque:",
        "alternativas": [
            "A) opera exclusivamente sob catálise de nêutrons térmicos sem orbitais pi.",
            "B) envolve a sobreposição dominante entre o orbital HOMO de um dienófilo rico em elétrons (ou tensionado) e o orbital LUMO de um dieno deficiente em elétrons funcionalizado com heteroátomos e grupos fortemente retiradores, ocorrendo com velocidades de reação extraordinariamente rápidas em meio biológico aquoso sem requerer catalisadores tóxicos.",
            "C) necessita de irradiação constante de micro-ondas em autoclave metálica.",
            "D) degrada o dieno em fragmentos de cianeto e amônia gasosa.",
            "E) ocorre com destruição total da simetria dos orbitais moleculares de fronteira."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** Inversão dos orbitais de fronteira (IEDDA): Na reação de Diels-Alder comum, o dieno é rico em elétrons ($\text{HOMO}$) e o dienófilo é pobre em elétrons ($\text{LUMO}$). Na demanda eletrônica inversa (IEDDA), a relação é invertida: o dieno (como as tetrazinas aromáticas) possui múltiplos heteroátomos altamente eletronegativos que rebaixam drasticamente o seu orbital $\text{LUMO}$, enquanto o dienófilo (como o trans-ciclo-octeno) possui o orbital $\text{HOMO}$ muito elevado devido ao alívio de imensa tensão conformacional do anel de oito membros.\n- **Etapa 2:** Aplicação bioortogonal in vivo: O emparelhamento desses orbitais de fronteira possui energia de ativação extremamente baixa, viabilizando o acoplamento instantâneo em concentrações micromolares na presença de água, proteínas e células vivas, sem interferir na biologia nativa do organismo."
    },
    {
        "id": "q60",
        "habilidade": "EM13CNT307",
        "dificuldade": "dificil",
        "objeto": "Síntese de Polímeros Biodegradáveis por Polimerização por Abertura de Anel (ROP)",
        "enunciado": "O poli(ácido lático) (PLA) é um dos poliésteres termoplásticos biodegradáveis mais importantes da atualidade, amplamente empregado em suturas cirúrgicas absorvíveis, próteses ortopédicas temporárias e filamentos para impressão 3D ecológica. Na indústria química moderna, o PLA de alta massa molar e excelentes propriedades mecânicas não é produzido pela policondensação direta de Fischer do ácido lático, mas sim pela Polimerização por Abertura de Anel (ROP) do dímero cíclico lactídeo. A justificativa metodológica para o emprego da rota ROP do lactídeo fundamenta-se no fato de:",
        "alternativas": [
            "A) a policondensação direta exigir a queima de todos os reagentes a $400^\circ\text{C}$.",
            "B) a policondensação direta do ácido lático sofrer severa limitação termodinâmica pelo acúmulo de água no meio em equilíbrio reversível, que hidrolisa as cadeias em crescimento e interrompe a polimerização em baixas massas molares friáveis; enquanto a polimerização por abertura de anel (ROP) do lactídeo catalisada por octanoato de estanho(II) é uma reação em cadeia por adição que não libera nenhuma molécula de água, viabilizando a obtenção de polímeros de altíssimo peso molecular ($M_w > 100.000\text{ g/mol}$).",
            "C) o lactídeo atuar como gás propelente que acelera a velocidade da extrusão mecânica.",
            "D) o ácido lático formar ligações iônicas puras insolúveis em matrizes biológicas.",
            "E) a rota de condensação direta gerar compostos aromáticos cancerígenos de benzopireno."
        ],
        "gabarito": "B",
        "explicacao": "- **Etapa 1:** O gargalo termodinâmico da policondensação direta: Na policondensação de Fischer ($\text{ácido} + \text{álcool} \rightleftharpoons \text{poliéster} + \text{H}_2\text{O}$), a remoção de traços residuais de água de uma massa polimérica altamente viscosa torna-se cineticamente impossível. Conforme a água se acumula, o equilíbrio de Le Chatelier desvia para a hidrólise, limitando a massa molar média a valores baixos ($M_w < 20.000\text{ g/mol}$) com propriedades mecânicas imprestáveis.\n- **Etapa 2:** A supremacia da abertura de anel (ROP): Na ROP, o ácido lático é previamente dimerizado e desidratado no diéster cíclico lactídeo de seis membros. A polimerização do lactídeo ocorre por mecanismo de coordenação-inserção no catalisador $[\text{Sn}(\text{Oct})_2]$, no qual o anel abre-se sucessivamente e insere-se na cadeia polimérica sem liberar água nem qualquer subproduto condensável, permitindo atingir massas molares gigantescas ($M_w > 150.000\text{ g/mol}$) com rigoroso controle de polidispersão."
    }
]

REFERENCIAS_ABNT = """## Referências

- ATKINS, Peter; JONES, Loretta. *Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente*. 5. ed. Porto Alegre: Bookman, 2012.
- BRUICE, Paula Yurkanis. *Química Orgânica*. 4. ed. São Paulo: Pearson Prentice Hall, 2006. v. 1 e 2.
- CAREY, Francis A.; SUNDBERG, Richard J. *Advanced Organic Chemistry: Part B: Reactions and Synthesis*. 5. ed. New York: Springer, 2007.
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
    doc.append("# Lista de Exercícios: Outras Reações Orgânicas")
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
        
    print(f"\nCapítulo 15 (3ª Série) homologado com sucesso em: {DESTINO_FINAL}\n")

if __name__ == "__main__":
    main()

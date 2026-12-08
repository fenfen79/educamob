# -*- coding: utf-8 -*-
"""
Script de geração e homologação da Lista de Exercícios:
Capítulo 06: Outras Funções e Séries Orgânicas (Química III - 3ª Série EM)
Objeto: Haletos Orgânicos, Funções Sulfuradas, Organometálicos, Séries Orgânicas e Funções Mistas
Habilidades BNCC: EM13CNT104, EM13CNT105, EM13CNT307, EM13CNT101, EM13CNT302
"""

import sys
import subprocess
from difflib import SequenceMatcher

DEST_PATH = "content/medio/3-serie/quimica/cap-06-outras-funcoes-series-organicas/ebooks/outras-funcoes-series-organicas-exercicios.md"

FRONTMATTER = """---
série: "3ª Série"
disciplina: "Química"
objeto_de_conhecimento: "Haletos Orgânicos, Funções Sulfuradas, Organometálicos, Séries Orgânicas e Funções Mistas"
ebook_fonte: "qui3-c06-obj1-haletos-sulfurados-organometalicos.md, qui3-c06-obj2-funcoes-mistas-nomenclatura-series.md"
habilidades: ["EM13CNT104", "EM13CNT105", "EM13CNT307", "EM13CNT101", "EM13CNT302"]
total_exercicios: 60
distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"
status_revisao: "pendente"
---

# Lista de Exercícios: Outras Funções e Séries Orgânicas
"""

questoes = [
    # =========================================================================
    # NÍVEL BÁSICO (q01 a q20)
    # =========================================================================
    {
        "id": "q01",
        "dificuldade": "basico",
        "habilidade": "EM13CNT104",
        "objeto": "Haletos Orgânicos",
        "enunciado": "Os haletos orgânicos caracterizam-se estruturalmente pela presença de pelo menos um átomo de halogênio ligado à cadeia carbônica. Assinale o grupo de elementos da Tabela Periódica que compõe os halogênios típicos presentes nesses compostos:",
        "alternativas": {
            "A": "Flúor, cloro, bromo e iodo.",
            "B": "Oxigênio, enxofre, selênio e telúrio.",
            "C": "Nitrogênio, fósforo, arsênio e antimônio.",
            "D": "Lítio, sódio, potássio e rubídio.",
            "E": "Hélio, neônio, argônio e criptônio."
        },
        "gabarito": "A",
        "explicacao": "Os halogênios pertencem ao grupo 17 (antiga família 7A) da Tabela Periódica e incluem flúor (F), cloro (Cl), bromo (Br) e iodo (I), que ao se ligarem covalentemente ao carbono formam os haletos orgânicos."
    },
    {
        "id": "q02",
        "dificuldade": "basico",
        "habilidade": "EM13CNT104",
        "objeto": "Haletos Orgânicos",
        "enunciado": "A nomenclatura sistemática da IUPAC para o composto de fórmula molecular $\\text{CH}_3\\text{CH}_2\\text{Cl}$ designa-o como:",
        "alternativas": {
            "A": "Cloroetano.",
            "B": "Clorometano.",
            "C": "1-cloropropano.",
            "D": "Cloreto de metila.",
            "E": "Dicloroetano."
        },
        "gabarito": "A",
        "explicacao": "A cadeia principal possui dois átomos de carbono saturados (etano) ligados a um átomo de cloro, recebendo o nome oficial IUPAC de cloroetano (ou usualmente cloreto de etila)."
    },
    {
        "id": "q03",
        "dificuldade": "basico",
        "habilidade": "EM13CNT105",
        "objeto": "Impactos Socioambientais dos Haletos",
        "enunciado": "A sigla CFC refere-se aos clorofluorocarbonetos, substâncias amplamente utilizadas no século XX em sistemas de refrigeração e propelentes de aerossóis. O principal impacto ambiental global decorrente da emissão desses gases na atmosfera é a:",
        "alternativas": {
            "A": "Destruição catalítica da camada estratosférica de ozônio.",
            "B": "Eutrofização acelerada de corpos d'água fluviais.",
            "C": "Formação imediata de chuva ácida com ácido clorídrico concentrado.",
            "D": "Salinização de aquíferos subterrâneos de água potável.",
            "E": "Contaminação radioativa de solos agrícolas."
        },
        "gabarito": "A",
        "explicacao": "Os CFCs sofrem fotólise sob ação da radiação UV na estratosfera, liberando radicais livres de cloro que destroem cataliticamente o ozônio ($O_3$), comprometendo a proteção contra raios UV nocivos."
    },
    {
        "id": "q04",
        "dificuldade": "basico",
        "habilidade": "EM13CNT104",
        "objeto": "Funções Sulfuradas",
        "enunciado": "Os tióis (também denominados mercaptanas ou tioálcoois) são análogos sulfurados dos álcoois. O grupo funcional característico que define um tiol é o:",
        "alternativas": {
            "A": "$-\\text{SH}$ (sulfidrila).",
            "B": "$-\\text{OH}$ (hidroxila).",
            "C": "$-\\text{SO}_3\\text{H}$ (ácido sulfônico).",
            "D": "$-\\text{S}-$ (sulfeto/tioéter).",
            "E": "$-\\text{COOH}$ (carboxila)."
        },
        "gabarito": "A",
        "explicacao": "Os tióis contêm o grupo sulfidrila ($-\\text{SH}$) ligado a um átomo de carbono saturado, funcionando como o equivalente com átomo de enxofre da hidroxila alcoólica."
    },
    {
        "id": "q05",
        "dificuldade": "basico",
        "habilidade": "EM13CNT307",
        "objeto": "Funções Sulfuradas",
        "enunciado": "No botijão de gás liquefeito de petróleo (GLP), que é originalmente inodoro, adicionam-se pequenas quantidades de etanotiol (etilmercaptana). Essa medida tem como finalidade primordial:",
        "alternativas": {
            "A": "Conferir odor característico forte para facilitar a detecção imediata de vazamentos de gás.",
            "B": "Aumentar o calor de combustão da mistura gasosa no queimador do fogão.",
            "C": "Evitar a liquefação do gás propano e butano em temperaturas baixas.",
            "D": "Inibir a corrosão das paredes metálicas internas do botijão de aço.",
            "E": "Reduzir as emissões de dióxido de carbono durante o cozimento de alimentos."
        },
        "gabarito": "A",
        "explicacao": "Os tióis de baixa massa molar possuem odor intenso e penetrante detectável pelo olfato humano em concentrações ínfimas (partes por bilhão), servindo como odorizante de segurança contra vazamentos de gás combustível."
    },
    {
        "id": "q06",
        "dificuldade": "basico",
        "habilidade": "EM13CNT104",
        "objeto": "Organometálicos",
        "enunciado": "Os compostos organometálicos são definidos pela presença de uma ligação direta entre pelo menos um átomo de carbono e um átomo metálico. Um exemplo histórico célebre de reagente organometálico em síntese orgânica é o reagente de Grignard, cuja fórmula geral é dada por:",
        "alternativas": {
            "A": "$\\text{R}-\\text{Mg}-\\text{X}$, em que $\\text{X}$ representa um halogênio.",
            "B": "$\\text{R}-\\text{OH}$, em que $\\text{R}$ é um grupo alquila saturado.",
            "C": "$\\text{R}-\\text{CO}-\\text{O}-\\text{R}'$, caracterizando um éster volátil.",
            "D": "$\\text{R}-\\text{NH}_2$, caracterizando uma amina primária.",
            "E": "$\\text{R}-\\text{SO}_3\\text{Na}$, caracterizando um detergente sulfonato."
        },
        "gabarito": "A",
        "explicacao": "Os reagentes de Grignard são haletos de alquilmagnésio ou arilmagnésio com fórmula geral $\\text{R}-\\text{Mg}-\\text{X}$, onde o magnésio faz a ponte covalente/iônica com o carbono e o halogênio."
    },
    {
        "id": "q07",
        "dificuldade": "basico",
        "habilidade": "EM13CNT101",
        "objeto": "Funções Mistas",
        "enunciado": "Uma molécula é classificada como polifuncional heterogênea (função mista) quando:",
        "alternativas": {
            "A": "Apresenta dois ou mais grupos funcionais distintos em sua estrutura molecular.",
            "B": "Contém apenas átomos de carbono e hidrogênio em proporção estequiométrica idêntica.",
            "C": "Possui exclusivamente ligações iônicas entre elementos não metálicos.",
            "D": "Apresenta apenas múltiplos grupos de uma mesma e única família química.",
            "E": "Apresenta decomposição espontânea ao ser dissolvida em solventes apolares."
        },
        "gabarito": "A",
        "explicacao": "Compostos de função mista abrigam simultaneamente duas ou mais funções orgânicas de famílias diferentes (por exemplo, amina e ácido carboxílico nos aminoácidos, ou fenol e aldeído na vanilina)."
    },
    {
        "id": "q08",
        "dificuldade": "basico",
        "habilidade": "EM13CNT101",
        "objeto": "Funções Mistas",
        "enunciado": "Os aminoácidos constituem monômeros fundamentais para a biossíntese proteica. Quais são as duas funções orgânicas obrigatórias que coexistem na estrutura de qualquer alfa-aminoácido?",
        "alternativas": {
            "A": "Amina e ácido carboxílico.",
            "B": "Álcool e éter.",
            "C": "Cetona e aldeído.",
            "D": "Haleto orgânico e éster.",
            "E": "Nitrila e hidrocarboneto aromático."
        },
        "gabarito": "A",
        "explicacao": "A própria denominação 'aminoácido' decorre da coexistência do grupo amina ($-\\text{NH}_2$) e do grupo carboxila de ácido carboxílico ($-\\text{COOH}$) ligados na mesma molécula."
    },
    {
        "id": "q09",
        "dificuldade": "basico",
        "habilidade": "EM13CNT302",
        "objeto": "Séries Orgânicas",
        "enunciado": "Em química orgânica, uma 'série homóloga' é caracterizada por um conjunto de substâncias que pertencem à mesma função orgânica e cujos membros sucessivos diferem entre si pela quantidade fixa de um grupo:",
        "alternativas": {
            "A": "$-\\text{CH}_2-$ (metileno).",
            "B": "$-\\text{CH}_3$ (metila).",
            "C": "$-\\text{OH}$ (hidroxila).",
            "D": "$-\\text{NH}_2$ (amino).",
            "E": "$-\\text{COOH}$ (carboxila)."
        },
        "gabarito": "A",
        "explicacao": "Em uma série homóloga, os compostos compartilham a mesma função química e apresentam fórmulas moleculares sucessivas que diferem exatamente por uma unidade metilênica ($-\\text{CH}_2-$), equivalente a $14\\text{ g/mol}$."
    },
    {
        "id": "q10",
        "dificuldade": "basico",
        "habilidade": "EM13CNT104",
        "objeto": "Haletos Orgânicos",
        "enunciado": "Classifica-se como haleto de arila o composto em que o átomo de halogênio se encontra diretamente ligado a um:",
        "alternativas": {
            "A": "Carbono integrante de um anel aromático.",
            "B": "Carbono saturado primário de cadeia aberta.",
            "C": "Carbono terciário de cadeia alifática ramificada.",
            "D": "Carbono sp3 de um ciclopentano saturado.",
            "E": "Átomo de hidrogênio de uma molécula inorgânica de água."
        },
        "gabarito": "A",
        "explicacao": "Haletos de arila (como o clorobenzeno) possuem o halogênio diretamente ligado a um anel benzênico ou aromático, diferindo dos haletos de alquila alifáticos."
    },
    {
        "id": "q11",
        "dificuldade": "basico",
        "habilidade": "EM13CNT104",
        "objeto": "Funções Sulfuradas",
        "enunciado": "Os tioéteres (ou sulfetos orgânicos) apresentam estrutura geral $\\text{R}-\\text{S}-\\text{R}'$. Eles podem ser compreendidos como análogos sulfurados diretos da família dos:",
        "alternativas": {
            "A": "Éteres ($\\text{R}-\\text{O}-\\text{R}'$).",
            "B": "Ésteres ($\\text{R}-\\text{COO}-\\text{R}'$).",
            "C": "Álcoois ($\\text{R}-\\text{OH}$).",
            "D": "Cetonas ($\\text{R}-\\text{CO}-\\text{R}'$).",
            "E": "Aldeídos ($\\text{R}-\\text{CHO}$)."
        },
        "gabarito": "A",
        "explicacao": "Os tioéteres têm um átomo de enxofre como heteroátomo ligando duas cadeias carbônicas, sendo análogos sulfurados dos éteres oxigenados."
    },
    {
        "id": "q12",
        "dificuldade": "basico",
        "habilidade": "EM13CNT105",
        "objeto": "Impactos Socioambientais dos Haletos",
        "enunciado": "O inseticida organoclorado DDT (diclorodifeniltricloroetano), amplamente utilizado no controle de vetores de malária no século XX, foi banido em quase todo o mundo por causar acentuada:",
        "alternativas": {
            "A": "Bioacumulação e biomagnificação ao longo dos níveis tróficos das cadeias alimentares.",
            "B": "Solubilidade irrestrita em corpos hídricos promovendo oxigenação excessiva das águas.",
            "C": "Neutralização acelerada de solos alcalinos em zonas tropicais.",
            "D": "Degradação biológica ultrarrápida que impede sua ação contra insetos nocivos.",
            "E": "Emissão de radiação gama em níveis incompatíveis com a agricultura familiar."
        },
        "gabarito": "A",
        "explicacao": "O DDT é lipofílico e muito resistente à biodegradação. Essa persistência causa bioacumulação nos tecidos adiposos dos organismos e biomagnificação, concentrando-se nos predadores do topo da cadeia alimentar."
    },
    {
        "id": "q13",
        "dificuldade": "basico",
        "habilidade": "EM13CNT101",
        "objeto": "Ordem de Prioridade IUPAC",
        "enunciado": "Pelas normas sistemáticas de nomenclatura da IUPAC, quando uma molécula apresenta simultaneamente um grupo carboxila ($-\\text{COOH}$) e uma hidroxila alcoólica ($-\\text{OH}$), o sufixo principal que define o nome da substância deve ser o de:",
        "alternativas": {
            "A": "Ácido carboxílico, atuando a hidroxila como substituinte prefixado 'hidróxi'.",
            "B": "Álcool, atuando a carboxila como substituinte prefixado 'carboxi'.",
            "C": "Éter aromático, eliminando as demais denominações funcionais.",
            "D": "Aldeído, com terminação padronizada em 'al'.",
            "E": "Amina secundária, com terminação padronizada em 'amina'."
        },
        "gabarito": "A",
        "explicacao": "Na hierarquia de prioridade oficial da IUPAC para funções orgânicas, o ácido carboxílico possui prioridade superior sobre o álcool. Portanto, a substância é nomeada como ácido e a hidroxila passa a ser identificada pelo prefixo substituinte 'hidróxi' (ex: ácido 2-hidroxipropanoico)."
    },
    {
        "id": "q14",
        "dificuldade": "basico",
        "habilidade": "EM13CNT302",
        "objeto": "Séries Orgânicas",
        "enunciado": "A série isóloga é definida como um grupo de compostos que apresentam a mesma função orgânica, o mesmo número de átomos de carbono na molécula, mas cujos membros sucessivos diferem entre si pela proporção de átomos de:",
        "alternativas": {
            "A": "Dois átomos de hidrogênio ($\\text{H}_2$), alterando o grau de insaturação da cadeia.",
            "B": "Um átomo de carbono e dois de hidrogênio ($-\\text{CH}_2-$).",
            "C": "Um átomo de oxigênio incorporado em ligação éter.",
            "D": "Um halogênio substituinte fixo em posição terminal.",
            "E": "Três átomos de nitrogênio em grupos amino conjugados."
        },
        "gabarito": "A",
        "explicacao": "Em uma série isóloga, os compostos têm o mesmo número de carbonos e a mesma função, mas diferem por $\\text{H}_2$ entre membros vizinhos, refletindo variações no número de ligações duplas ou triplas (ex: etano $\\text{C}_2\\text{H}_6$, eteno $\\text{C}_2\\text{H}_4$, etino $\\text{C}_2\\text{H}_2$)."
    },
    {
        "id": "q15",
        "dificuldade": "basico",
        "habilidade": "EM13CNT104",
        "objeto": "Funções Sulfuradas",
        "enunciado": "Os ácidos sulfônicos caracterizam-se pela presença direta do grupo funcional ácido sulfônico conectado à cadeia orgânica. A fórmula desse grupo funcional é representada por:",
        "alternativas": {
            "A": "$-\\text{SO}_3\\text{H}$.",
            "B": "$-\\text{SH}$.",
            "C": "$-\\text{S}-\\text{S}-$.",
            "D": "$-\\text{SO}_4^{2-}$.",
            "E": "$-\\text{S}-\\text{CH}_3$."
        },
        "gabarito": "A",
        "explicacao": "Os ácidos sulfônicos contêm o grupo funcional $-\\text{SO}_3\\text{H}$ ligado ao carbono da cadeia orgânica, sendo ácidos orgânicos bastante fortes comparáveis a ácidos inorgânicos."
    },
    {
        "id": "q16",
        "dificuldade": "basico",
        "habilidade": "EM13CNT104",
        "objeto": "Haletos Orgânicos",
        "enunciado": "Um di-haleto em que os dois átomos de halogênio estão conectados exatamente ao mesmo átomo de carbono recebe a classificação de:",
        "alternativas": {
            "A": "Di-haleto geminal.",
            "B": "Di-haleto vicinal.",
            "C": "Di-haleto aromático conjugado.",
            "D": "Poli-haleto hipervalente.",
            "E": "Haleto de alquila primário."
        },
        "gabarito": "A",
        "explicacao": "Quando dois halogênios ocupam o mesmo átomo de carbono, o composto é chamado de di-haleto geminal (do latim *gemini*, gêmeos). Quando ocupam carbonos vizinhos, denomina-se di-haleto vicinal."
    },
    {
        "id": "q17",
        "dificuldade": "basico",
        "habilidade": "EM13CNT105",
        "objeto": "Organometálicos e Saúde",
        "enunciado": "O composto organometálico chumbo tetraetila, de fórmula $\\text{Pb}(\\text{C}_2\\text{H}_5)_4$, foi adicionado à gasolina durante décadas para atuar como agente antidetonante. O abandono desse aditivo deveu-se à:",
        "alternativas": {
            "A": "Alta toxicidade neurológica dos vapores e particulados de chumbo emitidos pelo escapamento dos veículos.",
            "B": "Incompatibilidade mecânica que causava liquefação imediata dos pistões de alumínio.",
            "C": "Formação de depósitos de diamante puro que obstruíam as válvulas de admissão do motor.",
            "D": "Incidência de combustão espontânea da gasolina em contato com o ar ambiente à temperatura de zero grau.",
            "E": "Capacidade de dissolver completamente os pneus de borracha vulcanizada em contato com o asfalto."
        },
        "gabarito": "A",
        "explicacao": "A queima do chumbo tetraetila liberava compostos tóxicos de chumbo para a atmosfera urbana, causando saturnismo e graves déficits neurocognitivos em populações humanas, motivando sua proibição global."
    },
    {
        "id": "q18",
        "dificuldade": "basico",
        "habilidade": "EM13CNT101",
        "objeto": "Funções Mistas",
        "enunciado": "O ácido salicílico (ácido 2-hidroxibenzoico), precursor do ácido acetilsalicílico (aspirina), apresenta em seu anel benzênico os grupos:",
        "alternativas": {
            "A": "Carboxila e hidroxila fenólica.",
            "B": "Amino e aldeído.",
            "C": "Éter e nitrocomposto.",
            "D": "Haleto e sulfeto.",
            "E": "Nitrila e amida primária."
        },
        "gabarito": "A",
        "explicacao": "O ácido salicílico é um composto aromático bifuncional que possui um grupo carboxila ($-\\text{COOH}$) e um grupo hidroxila ($-\\text{OH}$) ligado ao anel benzênico, conferindo características simultâneas de ácido carboxílico e fenol."
    },
    {
        "id": "q19",
        "dificuldade": "basico",
        "habilidade": "EM13CNT302",
        "objeto": "Séries Orgânicas",
        "enunciado": "A série heteróloga na química orgânica congrega compostos que possuem:",
        "alternativas": {
            "A": "O mesmo número de átomos de carbono na estrutura, mas pertencem a funções químicas distintas.",
            "B": "A mesma função química e diferem sucessivamente por um grupo metileno.",
            "C": "Exclusivamente elementos metálicos alcalinos na extremidade terminal da cadeia.",
            "D": "Estruturas cíclicas aromáticas idênticas com o mesmo ponto de ebulição absoluto.",
            "E": "Zero ligações covalentes em seu esqueleto estrutural principal."
        },
        "gabarito": "A",
        "explicacao": "Uma série heteróloga reúne compostos que mantêm o mesmo esqueleto ou quantidade de carbonos, mas exibem grupos funcionais diferentes (ex: etano, etanol, etanal, ácido etanoico e cloroetano, todos com 2 carbonos)."
    },
    {
        "id": "q20",
        "dificuldade": "basico",
        "habilidade": "EM13CNT104",
        "objeto": "Funções Sulfuradas",
        "enunciado": "As pontes dissulfeto ($- \\text{S}-\\text{S}-$) são ligações covalentes essenciais na bioquímica de proteínas estruturais, tais como a queratina presente nos cabelos. Essa ligação resulta da oxidação de grupos tiol presentes no aminoácido:",
        "alternativas": {
            "A": "Cisteína.",
            "B": "Glicina.",
            "C": "Alanina.",
            "D": "Valina.",
            "E": "Leucina."
        },
        "gabarito": "A",
        "explicacao": "A cisteína possui cadeia lateral contendo o grupo tiol ($-\\text{CH}_2-\\text{SH}$). A oxidação de duas moléculas de cisteína estabelece a ligação dissulfeto (formando a cistina), responsável por sustentar a estrutura tridimensional da queratina."
    },

    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (q21 a q40)
    # =========================================================================
    {
        "id": "q21",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT104",
        "objeto": "Haletos Orgânicos",
        "enunciado": "A reação entre o propeno e o ácido clorídrico gasoso ($\\text{HCl}$) produz majoritariamente um haleto de alquila. Segundo a Regra de Markovnikov, o produto principal obtido é o:",
        "alternativas": {
            "A": "2-cloropropano.",
            "B": "1-cloropropano.",
            "C": "1,2-dicloropropano.",
            "D": "2,2-dicloropropano.",
            "E": "Clorociclopropano."
        },
        "gabarito": "A",
        "explicacao": "Na adição eletrofílica de haletos de hidrogênio a alcenos assimétricos, o próton ($H^+$) liga-se ao carbono da dupla mais hidrogenado, gerando o carbocátion secundário mais estável. O cloreto ataca então o carbono 2, formando majoritariamente o 2-cloropropano."
    },
    {
        "id": "q22",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT104",
        "objeto": "Haletos Orgânicos",
        "enunciado": "Considere as propriedades físicas dos haletos de alquila $\\text{CH}_3\\text{F}$, $\\text{CH}_3\\text{Cl}$, $\\text{CH}_3\\text{Br}$ e $\\text{CH}_3\\text{I}$. À pressão de 1 atm, a substância que apresenta o maior ponto de ebulição nessa série é o:",
        "alternativas": {
            "A": "Iodometano ($\\text{CH}_3\\text{I}$), devido à maior massa molar e nuvem eletrônica mais polarizável (forças de dispersão de London mais intensas).",
            "B": "Fluorometano ($\\text{CH}_3\\text{F}$), por apresentar a ligação mais iônica e a maior eletronegatividade do flúor.",
            "C": "Clorometano ($\\text{CH}_3\\text{Cl}$), em razão de possuir o maior momento dipolar permanente da série.",
            "D": "Bromometano ($\\text{CH}_3\\text{Br}$), por ser a única espécie capaz de formar pontes de hidrogênio intermoleculares.",
            "E": "Fluorometano ($\\text{CH}_3\\text{F}$), devido à menor densidade molecular em relação aos demais haletos."
        },
        "gabarito": "A",
        "explicacao": "Embora o C-F tenha maior diferença de eletronegatividade, o átomo de iodo possui uma nuvem eletrônica muito mais volumosa e polarizável. O aumento drástico das forças de dispersão de London e da massa molar faz com que o $\\text{CH}_3\\text{I}$ possua o maior ponto de ebulição da série homogênea de mono-halometanos."
    },
    {
        "id": "q23",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT104",
        "objeto": "Organometálicos",
        "enunciado": "Na preparação laboratorial de um reagente de Grignard, como o brometo de metilmagnésio ($\\text{CH}_3\\text{MgBr}$), faz-se reagir o bromometano com magnésio metálico. O solvente empregado deve ser rigorosamente anidro, utilizando-se comumente o éter dietílico. A presença de umidade no meio reacional é prejudicial porque:",
        "alternativas": {
            "A": "A água reage violentamente com o carbânion do reagente de Grignard, destruindo-o por hidrólise e formando o hidrocarboneto correspondente.",
            "B": "A água dissolve o magnésio metálico na forma de nitrato insolúvel inativando o processo.",
            "C": "A umidade transforma o éter dietílico em etanol puro, que inibe a polarização do haleto.",
            "D": "O oxigênio da água oxida o carbono do reagente de Grignard transformando-o em grafite elementar.",
            "E": "A água polimeriza as moléculas de bromometano em polietileno de alta densidade."
        },
        "gabarito": "A",
        "explicacao": "Nos reagentes de Grignard, o carbono ligado ao magnésio possui caráter de carbânion fortemente básico ($\\text{R}^{\\delta-}-\\text{Mg}^{\\delta+}\\text{X}$). Ele reage imediatamente com qualquer fonte de prótons ácidos, inclusive a água: $\\text{R}-\\text{MgX} + \\text{H}_2\\text{O} \\rightarrow \\text{R}-\\text{H} + \\text{Mg}(\\text{OH})\\text{X}$, destruindo o reagente."
    },
    {
        "id": "q24",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT104",
        "objeto": "Organometálicos",
        "enunciado": "A reação entre o cloreto de etilmagnésio ($\\text{CH}_3\\text{CH}_2\\text{MgCl}$) e o metanal (formaldeído, $\\text{HCHO}$), seguida de acidificação aquosa, produz como composto orgânico principal um:",
        "alternativas": {
            "A": "Álcool primário com 3 átomos de carbono (propan-1-ol).",
            "B": "Álcool secundário com 4 átomos de carbono (butan-2-ol).",
            "C": "Álcool terciário ramificado (2-metilpropan-2-ol).",
            "D": "Ácido carboxílico alifático (ácido propanoico).",
            "E": "Éter simétrico saturado (dietiléter)."
        },
        "gabarito": "A",
        "explicacao": "A adição de um reagente de Grignard ao formaldeído (metanal) estende a cadeia carbônica e resulta invariavelmente em um álcool primário. O grupo etila (2 carbonos) adiciona-se ao carbono carbonílico do formaldeído (1 carbono), produzindo o propan-1-ol após a hidrólise ácida."
    },
    {
        "id": "q25",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT105",
        "objeto": "Impactos Socioambientais dos Haletos",
        "enunciado": "O Protocolo de Montreal (1987) estabeleceu o banimento progressivo dos CFCs, que foram substituídos inicialmente pelos HCFCs (hidroclorofluorocarbonetos) e, posteriormente, pelos HFCs (hidrofluorocarbonetos). A grande vantagem ecológica dos HFCs sobre os CFCs é que eles:",
        "alternativas": {
            "A": "Não possuem átomos de cloro em sua molécula, apresentando potencial nulo de destruição da camada de ozônio.",
            "B": "São totalmente absorvidos pelas plantas atuando como fertilizantes nitrogenados naturais.",
            "C": "Possuem potencial nulo de aquecimento global (GWP igual a zero absoluto).",
            "D": "Reagem espontaneamente na troposfera gerando oxigênio líquido puro.",
            "E": "Transformam-se em calcário biodegradável quando expostos à luz solar."
        },
        "gabarito": "A",
        "explicacao": "Por não conterem cloro (possuem apenas C, H e F), os HFCs não liberam radicais livres de cloro na estratosfera e, por conseguinte, têm Potencial de Destruição do Ozônio (ODP) igual a zero (embora ainda exijam controle por serem potentes gases de efeito estufa)."
    },
    {
        "id": "q26",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT104",
        "objeto": "Funções Sulfuradas",
        "enunciado": "Comparando-se o etanol ($\\text{CH}_3\\text{CH}_2\\text{OH}$) e o etanotiol ($\\text{CH}_3\\text{CH}_2\\text{SH}$), observa-se que o ponto de ebulição do etanol ($78^\\circ\\text{C}$) é substancialmente mais alto que o do etanotiol ($35^\\circ\\text{C}$). Essa disparidade térmica é explicada pelo fato de que:",
        "alternativas": {
            "A": "As moléculas de etanol formam pontes de hidrogênio intermoleculares muito mais fortes, pois o oxigênio é consideravelmente mais eletronegativo que o enxofre.",
            "B": "O enxofre possui maior massa atômica que o oxigênio, tornando o etanotiol completamente apolar.",
            "C": "O etanotiol realiza ligações iônicas intramoleculares que impedem a vaporização do líquido.",
            "D": "O oxigênio do etanol repele os elétrons vizinhos reduzindo a pressão de vapor a zero.",
            "E": "O etanotiol sofre combustão espontânea à temperatura ambiente na ausência de oxigênio."
        },
        "gabarito": "A",
        "explicacao": "A eletronegatividade do oxigênio ($3,44$) é bem maior que a do enxofre ($2,58$). Por isso, a ligação O-H é altamente polarizada, permitindo fortes pontes de hidrogênio no etanol. No etanotiol, as ligações S-H são pouco polarizadas e não formam pontes de hidrogênio eficazes, resultando em menor ponto de ebulição."
    },
    {
        "id": "q27",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT104",
        "objeto": "Funções Sulfuradas",
        "enunciado": "A oxidação controlada do etanotiol ($\\text{CH}_3\\text{CH}_2\\text{SH}$) em presença de oxidantes brandos (como o gás oxigênio ou iodo) promove o acoplamento de duas moléculas, formando como produto uma substância que contém a ligação:",
        "alternativas": {
            "A": "Dissulfeto ($\\text{CH}_3\\text{CH}_2-\\text{S}-\\text{S}-\\text{CH}_2\\text{CH}_3$).",
            "B": "Éster sulfúrico cíclico.",
            "C": "Sulfona aromática condensada.",
            "D": "Tioéter com eliminação de gás sulfídrico puro.",
            "E": "Ácido carboxílico com retenção de enxofre molecular."
        },
        "gabarito": "A",
        "explicacao": "A oxidação branda de tióis gera a formação de dissulfetos ($2\\text{ R-SH} + [\\text{O}] \\rightarrow \\text{R-S-S-R} + \\text{H}_2\\text{O}$), mecanismo crucial para o enovelamento de proteínas via pontes dissulfeto."
    },
    {
        "id": "q28",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT101",
        "objeto": "Funções Mistas",
        "enunciado": "Analise a estrutura do paracetamol (acetaminofeno), analgésico e antipirético amplamente utilizado, representado quimicamente por $N$-(4-hidroxifenil)etanamida. Quais funções orgânicas estão simultaneamente presentes nessa molécula?",
        "alternativas": {
            "A": "Fenol e amida.",
            "B": "Álcool e amina primária.",
            "C": "Ácido carboxílico e éter aromático.",
            "D": "Cetona e nitrila alifática.",
            "E": "Éster e haleto de arila."
        },
        "gabarito": "A",
        "explicacao": "O paracetamol contém uma hidroxila ligada diretamente ao anel benzênico (função fenol) e um grupo acetil ligado ao nitrogênio (função amida, $-\\text{NH}-\\text{CO}-\\text{CH}_3$), tratando-se de um composto de função mista fenol-amida."
    },
    {
        "id": "q29",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT101",
        "objeto": "Ordem de Prioridade IUPAC",
        "enunciado": "Considere o composto que possui um anel benzênico contendo um grupo carboxila ($-\\text{COOH}$) e um grupo aldeído ($-\\text{CHO}$) em posições relativas 1 e 4 (para). Aplicando as regras oficiais de prioridade da IUPAC, a denominação correta dessa substância é:",
        "alternativas": {
            "A": "Ácido 4-formilbenzoico.",
            "B": "4-carboxibenzaldeído.",
            "C": "Ácido benzaldeidocarboxílico.",
            "D": "Benzaldeído-4-oico.",
            "E": "1-carboxi-4-metanalbenzeno."
        },
        "gabarito": "A",
        "explicacao": "A função ácido carboxílico possui prioridade hierárquica máxima sobre os aldeídos. Por conseguinte, a cadeia principal é o ácido benzoico e o grupo aldeído é tratado como substituinte secundário prefixado pelo termo 'formil', gerando o nome ácido 4-formilbenzoico."
    },
    {
        "id": "q30",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT101",
        "objeto": "Funções Mistas",
        "enunciado": "A vanilina, substância responsável pelo aroma característico da baunilha, possui a designação sistemática de 4-hidróxi-3-metoxibenzaldeído. As três funções orgânicas oxigenadas presentes na vanilina são:",
        "alternativas": {
            "A": "Fenol, éter e aldeído.",
            "B": "Álcool primário, éster e cetona.",
            "C": "Ácido carboxílico, éter e fenol.",
            "D": "Enol, amida e aldeído.",
            "E": "Fenol, peróxido e anidrido acético."
        },
        "gabarito": "A",
        "explicacao": "A vanilina apresenta uma hidroxila fenólica no carbono 4 (fenol), um grupo metóxi no carbono 3 ($-\\text{O}-\\text{CH}_3$, função éter) e o grupo formil no carbono 1 ($-\\text{CHO}$, função aldeído)."
    },
    {
        "id": "q31",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT302",
        "objeto": "Séries Orgânicas",
        "enunciado": "Considere os seguintes três ácidos carboxílicos alifáticos saturados lineares: ácido metanoico ($\\text{HCOOH}$), ácido etanoico ($\\text{CH}_3\\text{COOH}$) e ácido propanoico ($\\text{CH}_3\\text{CH}_2\\text{COOH}$). Eles constituem um exemplo clássico de:",
        "alternativas": {
            "A": "Série homóloga, com variação regular de massa molar de 14 g/mol entre membros sucessivos.",
            "B": "Série isóloga, com diminuição contínua de átomos de hidrogênio.",
            "C": "Série heteróloga, com alteração das funções orgânicas presentes.",
            "D": "Isômeros de cadeia com o mesmo ponto de ebulição sob condições padrão.",
            "E": "Compostos polifuncionais nitrogenados insolúveis em água."
        },
        "gabarito": "A",
        "explicacao": "Os ácidos citados pertencem à mesma família química (ácidos monocarboxílicos saturados lineares) e diferem sequencialmente por um grupo metileno ($-\\text{CH}_2-$), que tem massa molecular de $14\\text{ g/mol}$ ($12 + 2 = 14$), caracterizando uma série homóloga."
    },
    {
        "id": "q32",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT104",
        "objeto": "Haletos Orgânicos",
        "enunciado": "Quando o 2-bromo-2-metilpropano é aquecido em solução aquosa básica de hidróxido de sódio diluído, ocorre uma reação de substituição nucleofílica unimolecular ($S_N1$). A etapa lenta e determinante da velocidade dessa reação envolve a:",
        "alternativas": {
            "A": "Formação de um carbocátion terciário estável pela saída espontânea do ânion brometo.",
            "B": "Aproximação simultânea do íon hidróxido pelo lado oposto ao bromo em estado de transição concertado.",
            "C": "Protonação do grupo metila formando íon hidrônio gasoso.",
            "D": "Ruptura homolítica da ligação C-Br com geração de radicais livres de carbono.",
            "E": "Precipitação de sódio metálico no fundo do frasco de reação."
        },
        "gabarito": "A",
        "explicacao": "Nos haletos terciários submetidos a condições $S_N1$, a etapa lenta unimolecular consiste na ionização da ligação carbono-halogênio com a perda do grupo abandonador (brometo), gerando o carbocátion terciário plano altamente estabilizado por hiperconjugação."
    },
    {
        "id": "q33",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT104",
        "objeto": "Funções Sulfuradas",
        "enunciado": "Os sulfatos de alquilbenzeno sulfonados, tais como o dodecilbenzenossulfonato de sódio, são amplamente empregados na produção de detergentes sintéticos. Essa propriedade tensoativa decorre do fato de a molécula ser anfifílica, apresentando:",
        "alternativas": {
            "A": "Uma longa cadeia carbônica apolar hidrofóbica e uma extremidade polar iônica sulfonato ($-\\text{SO}_3^-\\text{Na}^+$).",
            "B": "Quatro anéis aromáticos contíguos totalmente insolúveis em gorduras e óleos.",
            "C": "Apenas ligações de hidrogênio intramoleculares rígidas que desestabilizam a água.",
            "D": "Um átomo central de magnésio que reage quebrando as moléculas de sabão tradicional.",
            "E": "Estrutura globular simétrica com índice de refração idêntico ao do ar atmosférico."
        },
        "gabarito": "A",
        "explicacao": "O detergente sintético tem estrutura anfifílica: a cauda hidrocarbônica longa dissolve-se em gorduras e óleos (lipofílica/apolar), enquanto o grupo sulfonato iônico ($-\\text{SO}_3^-$) interage fortemente com as moléculas de água (hidrofílico/polar)."
    },
    {
        "id": "q34",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT101",
        "objeto": "Ordem de Prioridade IUPAC",
        "enunciado": "O nome oficial sistemático da molécula $\\text{CH}_3-\\text{CH}(\\text{OH})-\\text{CH}_2-\\text{CO}-\\text{CH}_3$ de acordo com as diretrizes da IUPAC é:",
        "alternativas": {
            "A": "4-hidroxipentan-2-ona.",
            "B": "2-hidroxipentan-4-ona.",
            "C": "4-oxopentan-2-ol.",
            "D": "2-oxopentan-4-ol.",
            "E": "3-hidroxipropil metil cetona."
        },
        "gabarito": "A",
        "explicacao": "Entre a função cetona e a função álcool, a cetona tem prioridade IUPAC superior. A numeração inicia pela extremidade mais próxima da carbonila (carbono 2). Assim, a cetona fica na posição 2 (pentan-2-ona) e a hidroxila alcoólica atua como substituinte prefixado no carbono 4, gerando 4-hidroxipentan-2-ona."
    },
    {
        "id": "q35",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT302",
        "objeto": "Séries Orgânicas",
        "enunciado": "O eteno ($\\text{C}_2\\text{H}_4$), o propeno ($\\text{C}_3\\text{H}_6$) e o but-1-eno ($\\text{C}_4\\text{H}_8$) pertencem a uma mesma série homóloga de alcenos acíclicos. A fórmula geral que descreve matematicamente a relação entre a quantidade de átomos de carbono ($n$) e de hidrogênio nessa série é:",
        "alternativas": {
            "A": "$\\text{C}_n\\text{H}_{2n}$.",
            "B": "$\\text{C}_n\\text{H}_{2n+2}$.",
            "C": "$\\text{C}_n\\text{H}_{2n-2}$.",
            "D": "$\\text{C}_n\\text{H}_{n}$.",
            "E": "$\\text{C}_n\\text{H}_{2n+1}\\text{OH}$."
        },
        "gabarito": "A",
        "explicacao": "Alcenos acíclicos monoinsaturados possuem fórmula geral $\\text{C}_n\\text{H}_{2n}$ (onde $n \\ge 2$). Por exemplo: para $n=2$, $\\text{C}_2\\text{H}_4$; para $n=3$, $\\text{C}_3\\text{H}_6$; para $n=4$, $\\text{C}_4\\text{H}_8$."
    },
    {
        "id": "q36",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT104",
        "objeto": "Organometálicos",
        "enunciado": "Diferentemente da maioria das reações orgânicas onde o carbono comporta-se como centro eletrofílico (possuindo carga parcial positiva), nos compostos organometálicos como o metillítio ($\\text{CH}_3\\text{Li}$) ou brometo de metilmagnésio ($\\text{CH}_3\\text{MgBr}$) o carbono comporta-se como um:",
        "alternativas": {
            "A": "Nucleófilo forte com densidade de carga negativa, devido à menor eletronegatividade do metal.",
            "B": "Eletrófilo fraco receptor de pares de elétrons livres.",
            "C": "Átomo inerte quimicamente blindado por prótons deslocalizados.",
            "D": "Cátion estável que atrai ânions haleto em reações de precipitação física.",
            "E": "Radical livre instável que polimeriza espontaneamente com gás hélio."
        },
        "gabarito": "A",
        "explicacao": "Como os metais ($\text{Li}, \text{Mg}$) têm eletronegatividade muito menor que o carbono (C tem eletronegatividade $\\approx 2,55$, enquanto $\text{Mg}$ tem $1,31$ e $\text{Li}$ tem $0,98$), a ligação C-Metal fica fortemente polarizada com o carbono negativo ($C^{\\delta-}$), conferindo-lhe extraordinário caráter de nucleófilo/base de Lewis."
    },
    {
        "id": "q37",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT104",
        "objeto": "Haletos Orgânicos",
        "enunciado": "A reação de eliminação bimolecular ($E2$) de um haleto de alquila secundário como o 2-bromobutano, conduzida com uma base forte e concentrada em meio alcoólico a quente, segue a Regra de Zaitsev. O produto orgânico majoritário resultante dessa eliminação é o:",
        "alternativas": {
            "A": "But-2-eno (alceno mais ramificado/substituído e termodinamicamente mais estável).",
            "B": "But-1-eno (alceno terminal menos estável).",
            "C": "Butano saturado por hidrogenação colateral.",
            "D": "Ciclobutano por fechamento de anel concertado.",
            "E": "Butan-2-ol por substituição competitiva pura."
        },
        "gabarito": "A",
        "explicacao": "A Regra de Zaitsev (Saytzeff) afirma que na desidro-halogenação de haletos com bases não impedidas, a eliminação de hidrogênio ocorre preferencialmente no carbono vizinho menos hidrogenado, gerando o alceno com maior número de substituintes alquila na dupla ligação, que é o but-2-eno (mais estável termodinamicamente)."
    },
    {
        "id": "q38",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT101",
        "objeto": "Funções Mistas",
        "enunciado": "O neurotransmissor adrenalina (epinefrina) desempenha papel central nas respostas fisiológicas de estresse. Sua estrutura molecular apresenta um núcleo aromático ligado a duas hidroxilas em carbonos adjacentes (difenol), uma cadeia lateral com uma hidroxila e um grupo amino secundário. Quantos grupos funcionais oxigenados e nitrogenados distintos existem na adrenalina?",
        "alternativas": {
            "A": "Três funções distintas: fenol, álcool e amina.",
            "B": "Apenas uma função: éter cíclico.",
            "C": "Duas funções distintas: amida e éster.",
            "D": "Quatro funções distintas: aldeído, cetona, ácido e nitrila.",
            "E": "Duas funções distintas: fenol e hidrocarboneto aromático."
        },
        "gabarito": "A",
        "explicacao": "A adrenalina apresenta hidroxilas fenólicas conectadas ao anel benzênico (fenol), uma hidroxila em carbono alifático sp3 na cadeia lateral (álcool) e um grupo $-\\text{NH}-\\text{CH}_3$ ligado à cadeia carbônica (amina secundária)."
    },
    {
        "id": "q39",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT105",
        "objeto": "Impactos Socioambientais dos Haletos",
        "enunciado": "As dioxinas e furanos policlorados constituem subprodutos indesejáveis altamente tóxicos formados durante a incineração inadequada de compostos orgânicos clorados (como o plástico PVC). Esses poluentes orgânicos persistentes (POPs) são perigosos à saúde humana principalmente devido à sua:",
        "alternativas": {
            "A": "Alta lipossolubilidade e resistência à degradação biológica, acumulando-se no tecido adiposo e agindo como disruptores endócrinos cancerígenos.",
            "B": "Extrema solubilidade em água pura causando desoxigenação total dos oceanos em segundos.",
            "C": "Ação alcalinizante instantânea que eleva o pH sanguíneo a valores superiores a 14.",
            "D": "Conversão biológica imediata em gás nitrogênio inerte durante a respiração celular.",
            "E": "Capacidade de magnetizar as hemácias do sangue impedindo o fluxo arterial."
        },
        "gabarito": "A",
        "explicacao": "Dioxinas e compostos correlatos são organoclorados aromáticos persistentes e extremamente lipofílicos. Por não serem facilmente metabolizados, sofrem biomagnificação e atuam como potentes toxinas celulares e agentes teratogênicos e cancerígenos."
    },
    {
        "id": "q40",
        "dificuldade": "intermediario",
        "habilidade": "EM13CNT307",
        "objeto": "Haletos Orgânicos",
        "enunciado": "O teflon (politetrafluoroetileno - PTFE) é um polímero de haleto orgânico com excepcional inércia química, resistência a temperaturas elevadas e coeficiente de atrito extremamente baixo. Essas propriedades singulares do teflon são atribuídas fundamentalmente à:",
        "alternativas": {
            "A": "Grande energia e alta força de ligação covalente entre o carbono e o flúor (C-F), associada à densa blindagem eletrônica dos elétrons não compartilhados do flúor sobre a cadeia carbônica.",
            "B": "Presença de ligações iônicas puras entre os átomos de flúor e oxigênio da atmosfera.",
            "C": "Estrutura porosa que permite a passagem livre de qualquer solvente corrosivo sem atrito.",
            "D": "Baixa densidade eletrônica dos átomos de flúor que se desintegram em radiação alfa.",
            "E": "Facilidade de hidrólise com a água que mantém o polímero eternamente lubrificado."
        },
        "gabarito": "A",
        "explicacao": "A ligação C-F é uma das ligações simples mais fortes da química orgânica (cerca de $485\\text{ kJ/mol}$). Além disso, os átomos de flúor circundam a cadeia principal de carbono formando uma blindagem eletrônica protetora impenetrável contra agentes químicos e oxidantes."
    },

    # =========================================================================
    # NÍVEL DIFÍCIL (q41 a q60) - COM SCAFFOLDING OBRIGATÓRIO
    # =========================================================================
    {
        "id": "q41",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT104",
        "objeto": "Organometálicos",
        "enunciado": "Um químico deseja sintetizar o 2-metilbutan-2-ol (um álcool terciário) utilizando a reação de Grignard. Para isso, ele dispõe de reagentes de Grignard derivados de mono-haloalcanos e de compostos carbonílicos simples. Analise as etapas e identifique a combinação correta de reagentes de partida para obter o composto desejado após a hidrólise ácida:",
        "alternativas": {
            "A": "Propanona (acetona) e brometo de etilmagnésio ($\\text{CH}_3\\text{CH}_2\\text{MgBr}$).",
            "B": "Butanona e brometo de metilmagnésio em meio básico saturado sem ácido.",
            "C": "Metanal (formaldeído) e brometo de sec-butilmagnésio.",
            "D": "Etanal (acetaldeído) e iodeto de isopropilmagnésio.",
            "E": "Metanoato de etila e cloreto de metilmagnésio estequiométrico 1:1."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Análise da estrutura do produto: O 2-metilbutan-2-ol possui a estrutura $\\text{CH}_3-\\text{C}(\\text{CH}_3)(\\text{OH})-\\text{CH}_2\\text{CH}_3$. Trata-se de um álcool terciário em que o carbono que porta a hidroxila está ligado a duas metilas e a uma etila.\n- **Etapa 2:** Desconexão sintética: Para obter um álcool terciário via Grignard, deve-se adicionar um reagente de Grignard a uma cetona. A adição do grupo etila (brometo de etilmagnésio, $\\text{CH}_3\\text{CH}_2\\text{MgBr}$) à propanona (acetona, $\\text{CH}_3\\text{COCH}_3$) fornece o alcóxido intermediário que, após hidrólise ácida, resulta exatamente no 2-metilbutan-2-ol."
    },
    {
        "id": "q42",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT101",
        "objeto": "Ordem de Prioridade IUPAC",
        "enunciado": "Considere a molécula que apresenta a seguinte estrutura: $\\text{CH}_3-\\text{CH}(\\text{NH}_2)-\\text{CH}_2-\\text{CO}-\\text{CH}_2-\\text{COOH}$. Determine a nomenclatura sistemática oficial segundo as regras vigentes da IUPAC:",
        "alternativas": {
            "A": "Ácido 5-amino-3-oxo-hexanoico.",
            "B": "5-amino-3-oxocaproico.",
            "C": "Ácido 2-amino-4-oxocaproico.",
            "D": "Ácido 2-oxo-4-amino-hexanoico.",
            "E": "6-carboxi-2-amino-hexan-4-ona."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Determinação da função de maior prioridade e numeração: As funções presentes são ácido carboxílico ($- \\text{COOH}$), cetona ($-\\text{CO}-$) e amina ($- \\text{NH}_2$). A hierarquia oficial da IUPAC estabelece a prioridade: ácido carboxílico > cetona > amina. A cadeia principal é o ácido com 6 carbonos (hexanoico), com o carbono 1 na carboxila ($\\text{C}1$).\n- **Etapa 2:** Identificação dos substituintes e ordenação alfabética: O grupo cetona no $\\text{C}3$ atua como substituinte com o prefixo 'oxo'. O grupo amina no $\\text{C}5$ atua como substituinte com o prefixo 'amino'. Em ordem alfabética ('amino' antes de 'oxo'), obtém-se o nome oficial: Ácido 5-amino-3-oxo-hexanoico."
    },
    {
        "id": "q43",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT104",
        "objeto": "Haletos Orgânicos",
        "enunciado": "A solvólise de dois haletos de alquila enantiomericamente puros — o enantiômero (R)-2-bromobutano (haleto secundário em solvente prótico como água/etanol) e o enantiômero (R)-2-bromooctano com iodeto em acetona anidra — transcorre por mecanismos distintos ($S_N1$ e $S_N2$, respectivamente). Avalie o comportamento estereoquímico dos produtos orgânicos gerados em cada uma dessas reações:",
        "alternativas": {
            "A": "A solvólise $S_N1$ gera uma mistura racêmica (racemização com leve excesso de inversão) por ataque a um carbocátion planar, enquanto a reação $S_N2$ gera inversão completa de configuração (inversão de Walden).",
            "B": "Ambas as reações transcorrem com retenção estrita da configuração estereoquímica inicial.",
            "C": "A reação $S_N1$ retém a configuração absoluta e a $S_N2$ forma uma mistura equimolar racêmica.",
            "D": "Ambas as reações produzem alcinos terminais sem centros quirais remanescentes.",
            "E": "A reação $S_N2$ promove a quebra homolítica com geração exclusiva de diastereômeros ópticos inativos."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Mecanismo $S_N1$ e estereoquímica: A saída do grupo abandonador gera um intermediário carbocátion planar com hibridização $sp^2$. O nucleófilo pode atacar com igual probabilidade por ambas as faces da molécula, levando à racemização (mistura dos enantiômeros R e S).\n- **Etapa 2:** Mecanismo $S_N2$ e estereoquímica: O nucleófilo ataca o carbono tetraédrico obrigatoriamente pela face oposta ao grupo abandonador (ataque dorsal a $180^\\circ$), em uma etapa concertada única. Isso causa uma inversão completa da geometria tridimensional espacial (inversão de Walden)."
    },
    {
        "id": "q44",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT104",
        "objeto": "Funções Sulfuradas",
        "enunciado": "Os tióis possuem acidez consideravelmente superior à de seus análogos alcoólicos. Por exemplo, o pKa do etanotiol ($\\text{CH}_3\\text{CH}_2\\text{SH}$) é de aproximadamente 10,5, enquanto o do etanol ($\\text{CH}_3\\text{CH}_2\\text{OH}$) é de cerca de 16. O fator termodinâmico preponderante que justifica essa acidez cerca de $10^5$ vezes maior do tiol reside na:",
        "alternativas": {
            "A": "Maior dimensão atômica do átomo de enxofre (raio atômico superior ao do oxigênio), que dispersa a carga negativa do ânion tiolato em um volume eletrônico muito maior e possui menor energia de ligação S-H.",
            "B": "Eletronegatividade superior do átomo de enxofre em relação ao oxigênio que atrai o par eletrônico com mais força.",
            "C": "Capacidade exclusiva do enxofre de realizar pontes de hidrogênio intermoleculares com a água.",
            "D": "Hibridização $sp$ linear adotada pelo átomo de enxofre em compostos alifáticos.",
            "E": "Formação de ligações metálicas intramoleculares entre o enxofre e o hidrogênio ácido."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Deslocalização e densidade de carga da base conjugada: O enxofre pertence ao 3º período da Tabela Periódica e tem raio atômico muito maior que o oxigênio (2º período). No ânion tiolato ($-\\text{S}^-$), a carga negativa está dispersa em um orbital $3p$ muito mais difuso e volumoso, conferindo-lhe maior estabilidade termodinâmica em comparação ao ânion alcóxido ($- \\text{O}^-$).\n- **Etapa 2:** Energia de dissociação da ligação: A ligação $\\text{S}-\\text{H}$ é significativamente mais fraca e mais longa (cerca de $365\\text{ kJ/mol}$) do que a ligação $\\text{O}-\\text{H}$ (cerca de $465\\text{ kJ/mol}$), facilitando a ionização e a liberação do próton em solução aquosa."
    },
    {
        "id": "q45",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT105",
        "objeto": "Impactos Socioambientais dos Haletos",
        "enunciado": "A reação em cadeia de destruição catalítica do ozônio estratosférico pelo CFC-11 (triclorofluorometano, $\\text{CFCl}_3$) transcorre por meio de radicais livres excitados por fótons solares de alta energia ($h\\nu$). Avalie as reações e determine o papel do radical livre de cloro ($\text{Cl}^\\bullet$) e a espécie reservatório que temporariamente inativa esse ciclo catalítico na atmosfera:",
        "alternativas": {
            "A": "O radical $\text{Cl}^\\bullet$ atua como catalisador (consumido na primeira etapa e regenerado na etapa subsequente com oxigênio atômico); sua inativação ocorre pela reação com metano formando cloreto de hidrogênio ($\text{HCl}$) e com dióxido de nitrogênio formando nitrato de cloro ($\text{ClONO}_2$).",
            "B": "O radical $\text{Cl}^\\bullet$ atua como reagente limitante de ordem zero que se precipita na forma de sal marinho nas calotas polares.",
            "C": "O radical $\text{Cl}^\\bullet$ atua como inibidor cinético que acelera a conversão de oxigênio molecular em ozônio protetor.",
            "D": "O radical $\text{Cl}^\\bullet$ funde-se instantaneamente com o hélio estratosférico formando moléculas inertes de hélio-cloro.",
            "E": "O radical $\text{Cl}^\\bullet$ decompõe o vapor de água gerando hidrogênio líquido condensado na troposfera."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Ciclo catalítico de destruição do ozônio: $\text{Cl}^\\bullet + \\text{O}_3 \\rightarrow \\text{ClO}^\\bullet + \\text{O}_2$, seguido de $\\text{ClO}^\\bullet + \\text{O} \\rightarrow \\text{Cl}^\\bullet + \\text{O}_2$. Como o radical $\text{Cl}^\\bullet$ é regenerado, um único átomo de cloro pode destruir mais de $100.000$ moléculas de $\\text{O}_3$ antes de ser removido.\n- **Etapa 2:** Espécies reservatório: O cloro ativo é temporariamente sequestrado por reações com espécies traço da atmosfera: $\text{Cl}^\\bullet + \\text{CH}_4 \\rightarrow \\text{HCl} + \\text{CH}_3^\\bullet$ e $\\text{ClO}^\\bullet + \\text{NO}_2 \\rightarrow \\text{ClONO}_2$. Essas espécies reservatório inertes mantêm o cloro inativo até que nuvens estratosféricas polares promovam reações heterogêneas no inverno antártico."
    },
    {
        "id": "q46",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT104",
        "objeto": "Organometálicos",
        "enunciado": "A reação entre um éster como o acetato de etila ($\\text{CH}_3\\text{COOCH}_2\\text{CH}_3$) e um excesso estequiométrico (pelo menos 2 equivalentes) de brometo de metilmagnésio ($\\text{CH}_3\\text{MgBr}$), seguida por acidificação, resulta na formação de:",
        "alternativas": {
            "A": "2-metilpropan-2-ol (álcool terciário simétrico com relação a duas metilas adicionadas) e etanol.",
            "B": "Propan-2-ol e acetato de metila.",
            "C": "Ácido acético puro e etano gasoso.",
            "D": "Butan-2-ona pura sem formação de intermediários oxigenados.",
            "E": "Éter dimetílico e metanoato de magnésio."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Adição do 1º equivalente de Grignard e eliminação: O ataque nucleofílico do primeiro equivalente de $\\text{CH}_3^-$ ao carbono carbonílico do éster gera um intermediário tetraédrico. O grupo etóxido ($- \\text{OCH}_2\\text{CH}_3$) atua como grupo abandonador, expelindo-se e formando uma cetona intermediária (a propanona, acetona).\n- **Etapa 2:** Adição do 2º equivalente de Grignard e hidrólise: Como as cetonas são ainda mais reativas que os ésteres frente a nucleófilos, um segundo equivalente de $\\text{CH}_3\\text{MgBr}$ ataca imediatamente a propanona, formando um alcóxido terciário que, após protonação com ácido diluído, fornece o 2-metilpropan-2-ol (juntamente com o etanol proveniente do etóxido eliminado)."
    },
    {
        "id": "q47",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT302",
        "objeto": "Séries Orgânicas",
        "enunciado": "Um estudante de química investiga a série homóloga dos álcoois primários alifáticos lineares: metanol, etanol, propan-1-ol, butan-1-ol e pentan-1-ol. Ao correlacionar as massas molares com os pontos de ebulição e a solubilidade em água pura a $25^\\circ\\text{C}$, conclui-se corretamente que, à medida que a cadeia carbônica se alonga na série homóloga:",
        "alternativas": {
            "A": "O ponto de ebulição aumenta gradualmente devido à maior intensidade das forças de dispersão de London, enquanto a solubilidade em água diminui acentuadamente devido ao predomínio do caráter hidrofóbico da cauda carbônica apolar.",
            "B": "O ponto de ebulição diminui e a solubilidade em água aumenta, pois a molécula torna-se mais polarizável e gasosa.",
            "C": "Tanto o ponto de ebulição quanto a solubilidade em água aumentam indefinidamente sem qualquer limite físico.",
            "D": "O ponto de ebulição permanece estritamente constante e a densidade relativa decresce a zero.",
            "E": "A solubilidade em água torna-se infinita a partir do quarto carbono devido à formação de micelas iônicas."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Ponto de ebulição em séries homólogas: O acréscimo de grupos $-\\text{CH}_2-$ aumenta a massa molecular e a área superficial de contato molecular, intensificando as forças de dispersão de London somadas às pontes de hidrogênio da hidroxila, elevando progressivamente o ponto de ebulição.\n- **Etapa 2:** Solubilidade em solvente polar (água): Enquanto metanol, etanol e propanol são infinitamente miscíveis em água devido à predominância das pontes de hidrogênio da hidroxila, a partir do butanol a longa cauda alquílica apolar hidrofóbica passa a predominar sobre a hidroxila, restringindo drasticamente a solvatação aquosa."
    },
    {
        "id": "q48",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT101",
        "objeto": "Ordem de Prioridade IUPAC",
        "enunciado": "A nomenclatura sistemática da IUPAC para o composto $\\text{CH}_2=\\text{CH}-\\text{CH}_2-\\text{CO}-\\text{CH}_2-\\text{CHO}$ deve ser determinada aplicando-se a hierarquia funcional e as regras de numeração. O nome oficial correto dessa molécula polifuncional é:",
        "alternativas": {
            "A": "3-oxohex-5-enal.",
            "B": "4-oxohex-1-en-6-al.",
            "C": "1-al-3-oxohex-5-eno.",
            "D": "hex-1-en-4-on-6-al.",
            "E": "5-en-3-oxohexanal."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Função prioritária e numeração da cadeia: As funções presentes são aldeído ($- \\text{CHO}$), cetona ($-\\text{CO}-$) e alceno (dupla ligação $\\text{C}=\\text{C}$). A ordem de prioridade oficial é: aldeído > cetona > alceno. Portanto, o carbono do aldeído é obrigatoriamente o carbono 1 ($\\text{C}1$), e o sufixo principal será '-al'.\n- **Etapa 2:** Montagem do nome com insaturação e substituinte: A cadeia principal possui 6 carbonos (hex). A cetona no $\\text{C}3$ atua como substituinte prefixado '3-oxo'. A insaturação dupla encontra-se entre os carbonos 5 e 6 ('5-en'). Integrando todas as partes: 3-oxohex-5-enal."
    },
    {
        "id": "q49",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT104",
        "objeto": "Haletos Orgânicos",
        "enunciado": "A síntese de Williamson consiste na reação entre um alcóxido de sódio ($\\text{R}-\\text{O}^-\\text{Na}^+$) e um haleto de alquila ($\\text{R}'-\\text{X}$) para a obtenção de éteres assimétricos. Se um químico pretende sintetizar o éter *terc*-butil-metílico (MTBE, $\\text{CH}_3-\\text{O}-\\text{C}(\\text{CH}_3)_3$), qual rota sintética é mecanisticamente viável e eficiente?",
        "alternativas": {
            "A": "Reação entre terc-butóxido de potássio ($(\\text{CH}_3)_3\\text{C}-\\text{O}^-\\text{K}^+$) e iodometano ($\\text{CH}_3\\text{I}$) via mecanismo $S_N2$.",
            "B": "Reação entre metóxido de sódio ($\\text{CH}_3\\text{O}^-\\text{Na}^+$) e cloreto de terc-butila via mecanismo $S_N2$.",
            "C": "Aquecimento de terc-butanol em meio aquoso de cloreto de sódio neutro.",
            "D": "Combustão incompleta de metano com gás cloro sob alta pressão catalítica.",
            "E": "Reação entre clorobenzeno e terc-butanol em presença de ácido sulfúrico concentrado."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Avaliação mecanística do substrato haleto: A síntese de Williamson transcorre por mecanismo $S_N2$. O ataque nucleofílico requer um haleto estericamente desimpedido (metílico ou primário). Se for usado um haleto terciário (como o cloreto de terc-butila), a forte basicidade do alcóxido induz quase que exclusivamente uma reação de eliminação $E2$, formando o alceno isobuteno em vez do éter.\n- **Etapa 2:** Escolha da rota correta: Para viabilizar a substituição $S_N2$ sem eliminação competitiva, deve-se empregar o haleto metílico (iodometano, livre de impedimento estérico) atacado pelo nucleófilo terc-butóxido, produzindo eficientemente o éter desejado (MTBE)."
    },
    {
        "id": "q50",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT104",
        "objeto": "Funções Sulfuradas",
        "enunciado": "A quelação de íons de metais pesados tóxicos no organismo humano (como mercúrio $\\text{Hg}^{2+}$, chumbo $\\text{Pb}^{2+}$ e arsênio $\\text{As}^{3+}$) é efetuada clinicamente por agentes antídotos como o dimercaprol (BAL - *British Anti-Lewisite*, 2,3-dimercaptopropan-1-ol). O princípio químico fundamental de coordenação que torna esse composto um antídoto eficaz contra o mercúrio é a:",
        "alternativas": {
            "A": "Altíssima afinidade entre o íon mercúrio (ácido de Lewis 'mole' e polarizável) e os grupos sulfidrila/tiol (bases de Lewis 'moles' e volumosas), formando quelatos cíclicos de cinco membros estáveis e elimináveis na urina.",
            "B": "Redução catódica do mercúrio a gás hélio inerte no interior dos alvéolos pulmonares.",
            "C": "Neutralização de cargas iônicas gerando precipitado insolúvel de calcário na corrente sanguínea.",
            "D": "Capacidade dos grupos tiol de oxidar o mercúrio a ouro elementar estável.",
            "E": "Formação de pontes de hidrogênio covalentes puras entre o mercúrio e o oxigênio do ar alveolar."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Teoria de Ácidos e Bases Duros e Moles de Pearson (HSAB): Espécies com nuvens eletrônicas volumosas e alta polarizabilidade são classificadas como 'moles'. O cátion $\\text{Hg}^{2+}$ é um ácido de Pearson extremamente mole, possuindo afinidade extraordinária por bases moles contendo enxofre (como os grupos tiol/mercaptanos, de onde deriva o nome *mercurium captans*).\n- **Etapa 2:** Efeito quelato e desintoxicação: A presença de dois grupos tiol vicinais no dimercaprol permite a formação de um complexo de quelação bidentado cíclico estável de cinco membros com o íon $\\text{Hg}^{2+}$, arrancando-o dos sítios enzimáticos biológicos e permitindo sua excreção renal segura."
    },
    {
        "id": "q51",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT101",
        "objeto": "Funções Mistas",
        "enunciado": "A aspirina (ácido acetilsalicílico) é sintetizada a partir da reação de esterificação entre o ácido salicílico (ácido 2-hidroxibenzoico) e o anidrido acético em meio ácido catalítico. Avalie a transformação dos grupos funcionais durante essa síntese e identifique as funções orgânicas finais presentes na molécula da aspirina:",
        "alternativas": {
            "A": "A hidroxila fenólica do ácido salicílico é acetilada formando um éster aromático, enquanto a carboxila original é preservada; logo, a aspirina contém as funções ácido carboxílico e éster.",
            "B": "A carboxila do ácido salicílico é convertida em amida primária e o fenol transforma-se em éter cíclico.",
            "C": "Ambos os grupos do ácido salicílico são convertidos em cetonas alifáticas por oxidação branda.",
            "D": "Ocorre descarboxilação com formação exclusiva de um derivado de fenol mono-halogenado.",
            "E": "A reação gera um dímero aromático simétrico contendo apenas funções éter e amina secundária."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Sítio reativo e mecanismo de esterificação: O ácido salicílico possui uma carboxila ($- \\text{COOH}$) e uma hidroxila fenólica ($- \\text{OH}$). Frente ao anidrido acético ($(\\text{CH}_3\\text{CO})_2\\text{O}$), a hidroxila fenólica atua como nucleófilo atacando a carbonila do anidrido e sofrendo acetilação com perda de uma molécula de ácido acético.\n- **Etapa 2:** Constituição funcional da aspirina: O grupo fenólico é transformado em um éster ($- \\text{O}-\\text{CO}-\\text{CH}_3$), enquanto o grupo ácido carboxílico ($- \\text{COOH}$) ligado ao anel não sofre alteração. Portanto, o ácido acetilsalicílico é uma molécula mista contendo ácido carboxílico e éster."
    },
    {
        "id": "q52",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT302",
        "objeto": "Séries Orgânicas",
        "enunciado": "Deseja-se correlacionar os membros de uma série homóloga de alcanos com as suas densidades e calores de combustão padrão ($\\Delta H_c^\\circ$). Sabendo-se que o calor de combustão molar do metano ($\\text{CH}_4$) é de cerca de $-890\\text{ kJ/mol}$, do etano ($\\text{C}_2\\text{H}_6$) é $-1560\\text{ kJ/mol}$ e do propano ($\\text{C}_3\\text{H}_8$) é $-2220\\text{ kJ/mol}$, determine a variação média de entalpia liberada por cada unidade metileno ($- \\text{CH}_2-$) adicionada à cadeia e explique o impacto dessa regularidade:",
        "alternativas": {
            "A": "Aproximadamente 660 kJ/mol por unidade metileno; essa regularidade termodinâmica é propriedade intrínseca de séries homólogas cujos acréscimos estruturais aditivos conferem previsibilidade energética linear.",
            "B": "Exatamente 14 kJ/mol por carbono; refletindo apenas a massa molar relativa do grupo alquila terminal.",
            "C": "Zero kJ/mol; uma vez que a energia de ligação em alcanos é invariante independentemente do número de carbonos.",
            "D": "Mais de 5000 kJ/mol por unidade; em virtude da fusão nuclear dos átomos de hidrogênio adicionais.",
            "E": "Cerca de 80 kJ/mol; correspondendo unicamente à quebra de ligações pi deslocalizadas na cadeia saturada."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Cálculo da diferença termodinâmica entre termos sucessivos:\nDo metano para o etano: $1560 - 890 = 670\\text{ kJ/mol}$.\nDo etano para o propano: $2220 - 1560 = 660\\text{ kJ/mol}$.\nA diferença média é de aproximadamente $660\\text{ kJ/mol}$ por grupo $-\\text{CH}_2-$ inserido na série.\n- **Etapa 2:** Significado físico em séries homólogas: A combustão de cada unidade $-\\text{CH}_2-$ adicional requer a quebra de ligações $\\text{C}-\\text{C}$ e $\\text{C}-\\text{H}$ e a formação de $1\\text{ CO}_2$ e $1\\text{ H}_2\\text{O}$, gerando um incremento termodinâmico constante e altamente previsível, característica fundante do conceito de série homóloga."
    },
    {
        "id": "q53",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT104",
        "objeto": "Haletos Orgânicos",
        "enunciado": "Em uma reação de halogenação radicalar de alcanos, o propano é submetido à cloração e à bromação sob irradiação luminosa ($h\\nu$). Enquanto a cloração do propano produz $45\\%$ de 1-cloropropano e $55\\%$ de 2-cloropropano a $25^\\circ\\text{C}$, a bromação sob condições similares produz mais de $98\\%$ de 2-bromopropano. Essa expressiva seletividade da bromação em relação à cloração decorre:",
        "alternativas": {
            "A": "Do caráter endotérmico da etapa de abstração de hidrogênio pelo radical bromo, que pelo Postulado de Hammond resulta em um estado de transição tardio muito semelhante ao carbarradical secundário intermediário (maior seletividade termodinâmica).",
            "B": "Do fato de o radical bromo reagir exclusivamente por substituição nucleofílica de segunda ordem na superfície do recipiente de vidro.",
            "C": "Da velocidade infinita da cloração que impede o cloro de interagir com o carbono secundário mais estável.",
            "D": "Da repulsão eletrostática que força o átomo de cloro a ligar-se preferencialmente a carbonos com menos hidrogênios.",
            "E": "Da isomerização espontânea do bromo para iodo que inibe os produtos primários."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Postulado de Hammond e termoquímica das etapas de propagação: A abstração de hidrogênio por $\\text{Cl}^\\bullet$ é exotérmica, resultando em um estado de transição inicial ('precoce'), onde a ligação C-H está pouco rompida e as diferenças de estabilidade entre radicais têm pouco reflexo na energia de ativação.\n- **Etapa 2:** Seletividade do bromo: A abstração de hidrogênio por $\\text{Br}^\\bullet$ é endotérmica, gerando um estado de transição tardio ('tardio'), muito semelhante ao radical livre que está sendo formado. Assim, a energia de ativação para formar o radical secundário é muito menor que para o primário, conferindo seletividade superior a $98\\%$ para o 2-bromopropano."
    },
    {
        "id": "q54",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT104",
        "objeto": "Organometálicos",
        "enunciado": "A reação entre o brometo de fenilmagnésio ($\\text{C}_6\\text{H}_5\\text{MgBr}$) e o dióxido de carbono sólido (gelo-seco, $\\text{CO}_2$), seguida de hidrólise em meio aquoso ácido ($\text{H}_3\text{O}^+$), constitui um método sintético clássico para a obtenção de:",
        "alternativas": {
            "A": "Ácido benzoico ($\\text{C}_6\\text{H}_5\\text{COOH}$).",
            "B": "Benzaldeído aromático puro.",
            "C": "Fenol e monóxido de carbono gasoso.",
            "D": "Tolueno (metilbenzeno).",
            "E": "Benzoato de fenila em cadeia dimerizada."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Ataque nucleofílico ao dióxido de carbono: O carbono carbaniónico do anel aromático no reagente de Grignard ataca o carbono eletrofílico central da molécula linear de $\\text{CO}_2$, gerando o carboxilato de bromomagnésio intermediário ($\\text{C}_6\\text{H}_5-\\text{COO}^-\\text{MgBr}^+$).\n- **Etapa 2:** Protonação na hidrólise ácida: A adição de ácido aquoso protona o íon carboxilato, liberando o ácido benzoico cristalino puro ($\\text{C}_6\\text{H}_5\\text{COOH}$) e o sal inorgânico $\\text{MgBr(OH)}$."
    },
    {
        "id": "q55",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT101",
        "objeto": "Funções Mistas",
        "enunciado": "Em meio aquoso fisiológico (pH $\\approx 7,4$), os aminoácidos neutros como a glicina (ácido 2-aminoetanoico) não existem na forma neutra não ionizada $\\text{H}_2\\text{N}-\\text{CH}_2-\\text{COOH}$, mas sob a forma de um íon dipolar denominado *zwitterion*. Avalie as cargas elétricas e a reatividade ácido-base do zwitterion da glicina quando submetido a meios extremamente ácido (pH 1) e extremamente básico (pH 12):",
        "alternativas": {
            "A": "O zwitterion possui carga líquida zero com grupos $-\\text{NH}_3^+$ e $-\\text{COO}^-$; em pH 1, o carboxilato é protonado gerando um cátion com carga líquida $+1$; em pH 12, o amônio perde um próton gerando um ânion com carga líquida $-1$.",
            "B": "O zwitterion possui carga negativa líquida $-2$; em pH ácido ele evapora como gás amônia.",
            "C": "Em qualquer faixa de pH o zwitterion mantém rigidamente carga líquida $+2$ sem sofrer trocas protônicas.",
            "D": "Em pH 1 ocorre a clivagem da ligação carbono-carbono formando metanoato de sódio.",
            "E": "Em pH básico a molécula precipita como um polímero cíclico insolúvel apolar."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Estrutura e equilíbrio do zwitterion: O grupo carboxila ($pKa \\approx 2,3$) cede espontaneamente seu próton para o grupo amino básico ($pKa \\approx 9,6$), formando a espécie dipolar com carga líquida nula: $\\text{H}_3\\text{N}^+-\\text{CH}_2-\\text{COO}^-$.\n- **Etapa 2:** Comportamento anfotérico em extremos de pH: Em meio fortemente ácido (pH 1, abaixo do pKa da carboxila), o íon $-\\text{COO}^-$ aceita próton tornando-se $-\\text{COOH}$, predominando o cátion $\\text{H}_3\\text{N}^+-\\text{CH}_2-\\text{COOH}$ (carga $+1$). Em meio alcalino (pH 12, acima do pKa do amônio), o grupo $-\\text{NH}_3^+$ cede seu próton transformando-se em amina neutra $-\\text{NH}_2$, predominando o ânion $\\text{H}_2\\text{N}-\\text{CH}_2-\\text{COO}^-$ (carga $-1$)."
    },
    {
        "id": "q56",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT302",
        "objeto": "Séries Orgânicas",
        "enunciado": "A série isóloga de hidrocarbonetos de 2 átomos de carbono é composta por etano ($\\text{C}_2\\text{H}_6$), eteno ($\\text{C}_2\\text{H}_4$) e etino ($\\text{C}_2\\text{H}_2$). Ao se analisar a distância interatômica de ligação carbono-carbono e a acidez relativa dos hidrogênios terminais ao longo dessa série, constata-se que do etano para o etino:",
        "alternativas": {
            "A": "O comprimento da ligação C-C encurta progressivamente ($154\\text{ pm} \\rightarrow 134\\text{ pm} \\rightarrow 120\\text{ pm}$) e a acidez dos átomos de hidrogênio aumenta expressivamente devido ao aumento do caráter 's' dos orbitais híbridos ($sp^3 \\rightarrow sp^2 \\rightarrow sp$).",
            "B": "O comprimento da ligação C-C aumenta devido ao acúmulo de elétrons pi e a acidez cai a zero.",
            "C": "O comprimento da ligação torna-se infinito e a molécula de etino perde a capacidade de reagir com bases.",
            "D": "A acidez permanece exatamente constante e a geometria molecular converte-se em tetraédrica perfeita.",
            "E": "A eletronegatividade do carbono diminui de modo que o etano torna-se mais ácido que a água líquida."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Variação do comprimento de ligação em séries isólogas: A introdução de ligações $\\pi$ aumenta a densidade eletrônica internuclear e a atração pelos núcleos de carbono. A ligação simples do etano tem $154\\text{ pm}$, a dupla do eteno tem $134\\text{ pm}$ e a tripla do etino tem apenas $120\\text{ pm}$.\n- **Etapa 2:** Efeito do caráter s na eletronegatividade e acidez: No etino, os orbitais híbridos são $sp$ ($50\\%$ de caráter $s$). Como os elétrons $s$ estão mais próximos do núcleo positivo, o carbono $sp$ é muito mais eletronegativo que o $sp^3$ ($25\\%$ de caráter $s$). Isso polariza fortemente a ligação C-H, permitindo que o etino tenha $pKa \\approx 25$ e atue como ácido fraco capaz de ser desprotonado por amideto de sódio ($\\text{NaNH}_2$)."
    },
    {
        "id": "q57",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT104",
        "objeto": "Funções Sulfuradas",
        "enunciado": "O sulfóxido de dimetila (DMSO, $(\\text{CH}_3)_2\\text{S}=\\text{O}$ ou $(\\text{CH}_3)_2\\text{S}^+-\\text{O}^-$) é um solvente aprótico polar extraordinariamente importante em síntese química orgânica, especialmente para reações de substituição nucleofílica bimolecular ($S_N2$). A justificativa termodinâmica e cinética para o DMSO acelerar dramaticamente as reações $S_N2$ em comparação a solventes próticos (como água ou metanol) baseia-se no fato de que o DMSO:",
        "alternativas": {
            "A": "Solvata eficazmente os cátions do meio (deixando os ânions nucleofílicos 'nus', desolvatados e altamente reativos) e não forma pontes de hidrogênio com o nucleófilo.",
            "B": "Forma uma gaiola rígida de pontes de hidrogênio ao redor do ânion impedindo sua aproximação ao carbono.",
            "C": "Reage com o substrato transformando todas as ligações covalentes em ligações metálicas condutoras.",
            "D": "Reduz a constante dielétrica do meio a zero eliminando a repulsão entre elétrons de valência.",
            "E": "Solidifica a mistura reacional forçando o choque mecânico por vibração de rede cristalina."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Interação com cátions e nucleófilos em solventes apróticos polares: O DMSO possui oxigênio com carga parcial negativa exposta capaz de solvatar fortemente os contra-íons positivos (ex: $\\text{Na}^+$, $\\text{K}^+$).\n- **Etapa 2:** Desolvatação de nucleófilos e aceleração cinética: Como o DMSO não possui hidrogênios ácidos ligados a átomos eletronegativos (não é doador de pontes de hidrogênio), os nucleófilos aniônicos (como $\\text{CN}^-$, $\\text{I}^-$, $\\text{N}_3^-$) permanecem fracamente solvatados ('ânions nus'). Sem a barreira de energia necessária para romper uma esfera de solvatação prótica, a energia de ativação cai drasticamente e a velocidade da $S_N2$ aumenta milhares de vezes."
    },
    {
        "id": "q58",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT104",
        "objeto": "Haletos Orgânicos",
        "enunciado": "A reação do clorobenzeno com hidróxido de sódio aquoso em condições normais de laboratório ($25^\\circ\\text{C}$ e 1 atm) não ocorre, evidenciando a inércia dos haletos de arila frente a substituições nucleofílicas convencionais. No entanto, o processo industrial Dow para obtenção de fenol requer temperaturas extremas de cerca de $350^\\circ\\text{C}$ e pressões de $300\\text{ atm}$. A elevada resistência dos haletos de arila à substituição nucleofílica alifática padrão ($S_N1$ ou $S_N2$) deve-se à:",
        "alternativas": {
            "A": "Ressonância do par de elétrons do halogênio com o anel aromático conferindo caráter parcial de dupla ligação à ligação C-X, somada ao impedimento estérico dorsal do anel benzênico ao ataque $S_N2$ e à instabilidade extrema do cátion fenila em vias $S_N1$.",
            "B": "Presença de cargas magnéticas no núcleo benzênico que repelem fisicamente os íons hidróxido da água.",
            "C": "Impossibilidade termodinâmica de o cloro formar sais inorgânicos com elementos do grupo 1 da tabela periódica.",
            "D": "Conversão espontânea do clorobenzeno em grafite sob a presença de qualquer agente nucleofílico básico.",
            "E": "Hibridização $sp^3$ dos carbonos do anel aromático que impede a aproximação planar de reagentes químicos."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Efeito de ressonância e força da ligação C-Halogênio: Os pares de elétrons livres do átomo de halogênio deslocalizam-se por ressonância com os orbitais $\\pi$ do anel aromático. Isso confere caráter parcial de ligação dupla à ligação $\\text{C}-\\text{Cl}$, tornando-a muito mais curta, forte e difícil de romper do que em haletos de alquila normais.\n- **Etapa 2:** Inviabilidade mecânica de rotas $S_N1$ e $S_N2$: Para um ataque $S_N2$, o nucleófilo teria que atacar pela face oposta através do centro do anel benzênico, o que é geometricamente impossível devido à repulsão da nuvem eletrônica $\\pi$. Para uma rota $S_N1$, a perda do halogênio geraria o cátion fenila com carga positiva em um orbital $sp^2$ coplanar e ortogonal ao sistema $\\pi$, espécie termodinamicamente instável e de altíssima energia."
    },
    {
        "id": "q59",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT101",
        "objeto": "Ordem de Prioridade IUPAC",
        "enunciado": "A atorvastatina e outros fármacos modernos complexos exibem múltiplas funções orgânicas. Considere uma molécula sintética que contém os grupos funcionais éster ($- \\text{COOCH}_3$), ácido carboxílico ($- \\text{COOH}$), nitrila ($- \\text{C}\\equiv\\text{N}$), álcool ($- \\text{OH}$) e amina primária ($- \\text{NH}_2$). Ao se aplicar o protocolo hierárquico estrito da IUPAC, identifique a função que define o sufixo principal da cadeia e os prefixos designados para os demais grupos substituintes secundários:",
        "alternativas": {
            "A": "Função principal: ácido carboxílico (sufixo '-oico'); grupos secundários como prefixos: 'metoxicarbonil' (éster), 'ciano' (nitrila), 'hidróxi' (álcool) e 'amino' (amina).",
            "B": "Função principal: éster (sufixo '-oato'); grupos secundários como prefixos: 'carboxi', 'nitril', 'ol' e 'azoto'.",
            "C": "Função principal: nitrila (sufixo '-nitrila'); grupos secundários como prefixos: 'ácido', 'éster' e 'hidroxil'.",
            "D": "Função principal: álcool (sufixo '-ol'); prevalecendo por afinidade com solventes aquosos biológicos.",
            "E": "Função principal: amina (sufixo '-amina'); por ser a única espécie contendo nitrogênio protonável."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Hierarquia oficial de prioridade IUPAC: A ordem decrescente de prioridade para a denominação de funções principais é: Ácido carboxílico > Éster > Amida > Nitrila > Aldeído > Cetona > Álcool > Tiol > Amina > Éter > Haleto / Nitrocomposto. Logo, o ácido carboxílico assume a primazia absoluta com o sufixo 'ácido ...-oico'.\n- **Etapa 2:** Conversão dos demais grupos em prefixos substituintes: Quando subordinados a uma função de maior prioridade, o éster atua como 'metoxicarbonil' (ou alcoxicarbonil), a nitrila atua como 'ciano', o álcool como 'hidróxi' e a amina como 'amino', organizados em ordem alfabética no nome final."
    },
    {
        "id": "q60",
        "dificuldade": "dificil",
        "habilidade": "EM13CNT104",
        "objeto": "Organometálicos",
        "enunciado": "A reação de acoplamento cruzado de Suzuki-Miyaura (reconhecida com o Prêmio Nobel de Química de 2010) permite a formação precisa de ligações carbono-carbono entre um ácido arilborônico [$\\text{Ar}-\\text{B}(\\text{OH})_2$, um composto organometaloide] e um haleto de arila ($\\text{Ar}'-\\text{X}$), catalisada por complexos de paládio(0) em presença de base. As três etapas fundamentais que compõem o ciclo catalítico desse processo são, sequencialmente:",
        "alternativas": {
            "A": "Adição oxidativa do haleto de arila ao catalisador de $\\text{Pd}(0)$, transmetalação com o reagente de boro ativado pela base, e eliminação redutiva liberando o produto biarílico ($\text{Ar}-\text{Ar}'$) e regenerando o $\\text{Pd}(0)$.",
            "B": "Eliminação redutiva preliminar de gás metano, fissão nuclear do paládio e substituição iônica espontânea.",
            "C": "Hidrólise ácida total do complexo, combustão catalítica do boro e precipitação de haleto de prata insolúvel.",
            "D": "Substituição eletrofílica aromática concertada sem modificação do estado de oxidação do metal.",
            "E": "Condensação aldólica cruzada intramolecular com perda de três moléculas de ozônio gasoso."
        },
        "gabarito": "A",
        "explicacao": "- **Etapa 1:** Adição oxidativa: O catalisador $\\text{Pd}(0)$ coordena-se e insere-se na ligação $\\text{Ar}'-\\text{X}$ do haleto de arila, oxidando-se a $\\text{Pd}(\\text{II})$ e formando o complexo intermediário $[\text{Ar}'-\\text{Pd}(\\text{II})-\\text{X}]$.\n- **Etapa 2:** Transmetalação e eliminação redutiva: A base promove a ativação do ácido borônico na forma de boronato nucleofílico. Na etapa de transmetalação, o grupo $\\text{Ar}$ transfere-se do boro para o paládio, gerando $[\text{Ar}'-\\text{Pd}(\\text{II})-\text{Ar}]$. Por fim, na eliminação redutiva, os dois grupos aromáticos unem-se formando a ligação $\\text{C}-\\text{C}$ do biarila desejado ($\text{Ar}-\text{Ar}'$) com a concomitante redução do paládio de volta a $\\text{Pd}(0)$, fechando o ciclo catalítico."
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
    
    # 3. Checar alternativas e scaffolding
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
        
    print(f"\nCapítulo 06 (3ª Série) homologado com sucesso em: {DEST_PATH}\n")

if __name__ == "__main__":
    validar_e_gerar()

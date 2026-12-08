# -*- coding: utf-8 -*-
"""
Gerador de Lista de Exercícios - Ciências 6º Ano - Capítulo 06
Objeto de Conhecimento: Níveis hierárquicos de organização biológica (células a organismos)
Habilidade BNCC: EF06CI06
Quantidade: Exatas 60 questões (20 Básicas, 20 Intermediárias, 20 Difíceis)
Regras rígidas: Sem R$, tags HTML obrigatórias, Etapas 1 e 2 no nível difícil.
"""

import sys
import os
import subprocess

def main():
    dest = "content/fundamental-2/6-ano/ciencias/cap-06-organizacao-dos-seres-vivos/ebooks/ef06ci06-exercicios.md"
    tmp = "temp_draft.md"

    lines = []
    lines.append("---")
    lines.append('série: "6º Ano do Ensino Fundamental"')
    lines.append('disciplina: "Ciências"')
    lines.append('unidade_temática: "Vida e evolução"')
    lines.append('objeto_de_conhecimento: "Níveis hierárquicos de organização biológica (células a organismos)"')
    lines.append('habilidades: "EF06CI06"')
    lines.append('ebook_fonte: "content/fundamental-2/6-ano/ciencias/cap-06-organizacao-dos-seres-vivos/ebooks/ef06ci06.md"')
    lines.append('total_exercicios: 60')
    lines.append('distribuicao: "20 Básicas | 20 Intermediárias | 20 Difíceis"')
    lines.append('tempo_estimado_resolucao: "120 minutos"')
    lines.append('status_revisao: "Homologado"')
    lines.append('palavras_chave: ["Níveis de Organização", "Célula", "Tecido", "Órgão", "Sistema", "Organismo", "Diferenciação Celular", "Propriedades Emergentes"]')
    lines.append('fonte_bibliografica: "Junqueira & Carneiro (2013), Tortora & Derrickson (2016), Campbell et al. (2014), Guyton & Hall (2016), BNCC (2018)"')
    lines.append("---")
    lines.append("")
    lines.append("# Lista de Exercícios Homologada: Níveis de Organização Biológica dos Seres Vivos")
    lines.append("")
    lines.append("## Nível Básico (Questões 01-20)")
    lines.append("")

    basicas = [
        (
            "Qual é a sequência hierárquica correta e crescente dos níveis de organização estrutural que compõem o corpo de um organismo multicelular?",
            [
                "Célula -> Tecido -> Órgão -> Sistema -> Organismo.",
                "Tecido -> Célula -> Sistema -> Órgão -> Organismo.",
                "Organismo -> Sistema -> Órgão -> Tecido -> Célula.",
                "Órgão -> Tecido -> Célula -> Organismo -> Sistema.",
                "Célula -> Órgão -> Tecido -> Organismo -> Sistema."
            ],
            "A",
            "A organização biológica corporal obedece à escala de complexidade crescente: células semelhantes agrupam-se em tecidos, tecidos formam órgãos, órgãos cooperam em sistemas e o conjunto de sistemas forma o organismo completo."
        ),
        (
            "Em biologia e histologia, como é formalmente conceituado um 'Tecido' corporal?",
            [
                "Um conjunto integrado de células semelhantes em formato, origem e função, associadas a uma quantidade variável de matriz extracelular.",
                "Uma camada inerte de casca externa feita exclusivamente de sílica mineral e ar puro.",
                "Um órgão mecânico independente capaz de viver isolado fora do corpo sem nutrientes.",
                "Um tipo de osso rígido presente exclusivamente nos dedos das mãos humanas.",
                "Uma organela intracelular encarregada de quebrar açúcares no núcleo da célula."
            ],
            "A",
            "Um tecido é um agrupamento especializado de células com formato e especialização morfofuncional correlacionados, imersas em matriz extracelular, cumprindo tarefas coordenadas."
        ),
        (
            "No corpo humano e nos animais vertebrados, todos os tecidos existentes são classificados pela histologia clássica em quatro tecidos fundamentais básicos. Quais são eles?",
            [
                "Tecido Epitelial, Tecido Conjuntivo, Tecido Muscular e Tecido Nervoso.",
                "Tecido Ósseo, Tecido Sanguíneo, Tecido Cartilaginoso e Tecido Adiposo apenas.",
                "Tecido Celulósico, Tecido Lignificado, Tecido Cuticular e Tecido Clorofiliano.",
                "Tecido Gasoso, Tecido Mineral, Tecido Aquoso e Tecido Metálico condutor.",
                "Tecido Bucal, Tecido Gástrico, Tecido Pulmonar e Tecido Renal isolados."
            ],
            "A",
            "Os quatro tecidos animais fundamentais são o epitelial (revestimento e secreção), conjuntivo (preenchimento, sustentação e transporte), muscular (movimento e contração) e nervoso (comunicação rápida)."
        ),
        (
            "Qual tecido animal caracteriza-se por possuir células justapostas intimamente unidas por junções intercelulares, com matriz extracelular praticamente nula e ausência de vasos sanguíneos (sendo nutrido por difusão a partir do conjuntivo subjacente)?",
            [
                "Tecido Epitelial.",
                "Tecido Ósseo.",
                "Tecido Muscular Estriado.",
                "Tecido Sanguíneo.",
                "Tecido Conjuntivo Denso."
            ],
            "A",
            "O tecido epitelial é avascular e apresenta células densamente unidas com mínima substância intercelular, atuando no revestimento de superfícies e cavidades corporais e na secreção glandular."
        ),
        (
            "Qual tecido biológico é o mais abundante e amplamente distribuído no organismo humano, apresentando células amplamente dispersas imersas em uma abundante e rica matriz extracelular?",
            [
                "Tecido Conjuntivo.",
                "Tecido Epitelial.",
                "Tecido Muscular Estriado.",
                "Tecido Nervoso puro.",
                "Tecido Epitelial Glandular."
            ],
            "A",
            "O tecido conjuntivo caracteriza-se pela abundância de matriz extracelular amorfa e fibras proteicas (colágeno e elastina) que separam as células, cumprindo papéis mecânicos, metabólicos e de sustentação."
        ),
        (
            "As células musculares (miócitos) possuem uma propriedade funcional única que as distingue de todas as outras células do organismo, que é a:",
            [
                "Capacidade de contração mecânica ativa e encurtamento longitudinal através do deslizamento das proteínas actina e miosina.",
                "Capacidade de realizar fotossíntese capturando a luz solar através dos poros da pele.",
                "Capacidade de flutuar livremente no ar transportando sons por vibrações térmicas.",
                "Ausência total de DNA e mitocôndrias em seu interior em qualquer fase da vida.",
                "Capacidade de transformar sangue em ossos sólidos instantaneamente sob comando da mente."
            ],
            "A",
            "A contratilidade é a propriedade fisiológica cardeal das células musculares, mediada pelo deslizamento dependente de ATP e cálcio entre os miofilamentos de actina e miosina."
        ),
        (
            "O tecido nervoso é encarregado da recepção de estímulos e transmissão veloz de impulsos eletroquímicos. Ele é constituído primordialmente por quais dois grupos de células?",
            [
                "Neurônios e Células da Glia (Neuróglia).",
                "Hemácias e Glóbulos Brancos neutrófilos.",
                "Osteoblastos e Osteoclastos ósseos.",
                "Condrócitos e Fibras de Colágeno densas.",
                "Adipócitos e Células Epiteliais pavimentosas."
            ],
            "A",
            "O tecido nervoso integra os neurônios (células nobres excitáveis condutoras do impulso) e as células da glia (astrócitos, oligodendrócitos, micróglia e células de Schwann, que sustentam, nutrem e protegem os neurônios)."
        ),
        (
            "O músculo que compõe as paredes do coração humano, responsável por bombear o sangue ritmicamente de forma vigorosa e involuntária, é classificado como:",
            [
                "Tecido Muscular Estriado Cardíaco (Miocárdio).",
                "Tecido Muscular Estriado Esquelético voluntário.",
                "Tecido Muscular Liso não estriado de contração voluntária.",
                "Tecido Conjuntivo Frouxo elástico sem miofilamentos.",
                "Tecido Epitelial de Revestimento estratificado."
            ],
            "A",
            "O miocárdio é formado por tecido muscular estriado cardíaco, cujas células ramificadas unidas por discos intercalares realizam contrações vigorosas, rítmicas e rigorosamente involuntárias."
        ),
        (
            "Em relação ao conceito anatômico de 'Órgão', assinale a afirmação correta:",
            [
                "Um órgão é uma unidade anatômica formada pela combinação organizada e colaborativa de dois ou mais tecidos diferentes que trabalham juntos para cumprir funções específicas.",
                "Um órgão é composto sempre por um único tipo de tecido puro sem nenhuma outra variedade presente.",
                "Um órgão é uma organela subcelular menor do que uma molécula de água líquida.",
                "Apenas os animais vertebrados possuem órgãos, sendo inexistentes nas plantas com flores.",
                "Um órgão é a menor unidade microscópica viva capaz de realizar respiração celular autônoma."
            ],
            "A",
            "Um órgão resulta da integração arquitetônica e cooperativa de múltiplos tecidos distintos (epitelial, conjuntivo, muscular e nervoso) que operam coordenados para uma meta fisiológica comum."
        ),
        (
            "O estômago é considerado um clássico exemplo de órgão porque em sua estrutura podemos encontrar de forma integrada:",
            [
                "Revestimento interno de epitélio glandular mucoso, submucosa de tecido conjuntivo com vasos, camadas de tecido muscular liso e redes de tecido nervoso entérico.",
                "Apenas tecido muscular esquelético preso aos ossos das costelas torácicas.",
                "Exclusivamente uma massa homogênea de células de gordura adiposa sem vasos sanguíneos.",
                "Apenas neurônios motores mielinizados sem nenhuma célula epitelial ou muscular.",
                "Uma carcaça rígida mineralizada de osso maciço desprovida de cavidade oca."
            ],
            "A",
            "O estômago conjuga o tecido epitelial (secreção de muco e ácido), conjuntivo (vascularização e suporte elástico), muscular liso (movimentos peristálticos) e nervoso (plexos mioentéricos de regulação)."
        ),
        (
            "O conjunto coordenado de múltiplos órgãos correlacionados que operam sinergicamente para realizar uma grande função fisiológica macroscópica no corpo (como a digestão ou a respiração) é denominado:",
            [
                "Sistema corporal (ou aparelho).",
                "Célula totipotente.",
                "Tecido amorfo primário.",
                "Comunidade ecológica.",
                "Organela citoplasmática."
            ],
            "A",
            "O nível de sistema congrega diversos órgãos interdependentes dedicados a uma função vital comum integrada (ex: boca, esôfago, estômago, intestinos e glândulas anexas formando o sistema digestório)."
        ),
        (
            "A entidade biológica completa, autônoma e integrada, resultante da cooperação harmônica e simultânea de todos os seus sistemas de órgãos, corresponde ao nível de:",
            [
                "Organismo.",
                "Tecido básico.",
                "Molécula inorgânica.",
                "Organela isolada.",
                "Plexo visceral."
            ],
            "A",
            "O organismo é o indivíduo biológico em sua totalidade funcional integrada, onde os sistemas corporais operam conjuntamente em perfeita homeostase."
        ),
        (
            "O conceito biológico de 'Propriedades Emergentes' estabelece que:",
            [
                "A cada salto de nível hierárquico surgem propriedades e capacidades novas que não existiam nos componentes isolados e que resultam da interação e arranjo coordenado entre eles.",
                "As funções do corpo humano diminuem e simplificam-se conforme novos órgãos são adicionados.",
                "Todas as propriedades de um ser vivo podem ser plenamente explicadas pelo estudo de um átomo isolado de carbono.",
                "Os órgãos funcionam de modo totalmente isolado sem nenhuma dependência em relação aos tecidos que os formam.",
                "As células do corpo perdem todas as suas funções vitais quando se unem para formar um tecido."
            ],
            "A",
            "Propriedades emergentes são qualidades que brotam da sinergia entre os elementos de um nível inferior: 'o todo é maior e funcionalmente distinto da simples soma aritmética de suas partes individuais'."
        ),
        (
            "Se todas as células do corpo de um indivíduo contêm o mesmíssimo código genético de DNA herdado do zigoto, qual processo biológico explica a existência de neurônios, hemácias e miócitos tão diferentes em forma e função?",
            [
                "Diferenciação celular através da ativação e do silenciamento programado de genes específicos em cada linhagem celular.",
                "Perda irreversível de todos os cromossomos nas células que formam a pele e os músculos.",
                "Troca contínua de DNA com bactérias invasoras que habitam o estômago humano.",
                "Mutações genéticas acidentais provocadas pelo calor do sangue em cada órgão diferente.",
                "Divisão celular por fissão binária que remove os núcleos de todas as células do corpo."
            ],
            "A",
            "A diferenciação celular é um processo epigenético no qual fatores de transcrição regulam a expressão gênica seletiva: cada tipo celular expressa apenas o subconjunto de genes necessário à sua especialização tecidual."
        ),
        (
            "O tecido adiposo é uma variedade especializada de tecido conjuntivo cujas células armazenam volumosas gotículas de lipídios triglicerídeos. Suas funções primordiais incluem:",
            [
                "Reserva energética a longo prazo, isolamento térmico contra o frio e amortecimento mecânico contra impactos ao redor de órgãos vitais.",
                "Produção contínua de impulsos elétricos para fazer os ossos dos braços dobrarem.",
                "Fotossíntese cutânea que transforma raios solares em açúcares no sangue.",
                "Respiração aérea pulmonar através da filtração de gás carbônico na pele.",
                "Transporte rápido de oxigênio gasoso dos pulmões para o cérebro humano."
            ],
            "A",
            "Os adipócitos acumulam triglicerídeos que funcionam como reserva de calorias altamente concentrada, barreira térmica contra variações de temperatura ambiente e coxins de absorção de choques físicos."
        ),
        (
            "O tecido ósseo é um tecido conjuntivo de sustentação altamente mineralizado. Qual componente inorgânico confere rigidez e dureza à sua matriz extracelular?",
            [
                "Cristais de fosfato de cálcio na forma de hidroxiapatita associados a fibras de colágeno.",
                "Gotas de mercúrio metálico líquido misturadas com glicose concentrada.",
                "Grãos de areia de sílica pura trazidos do solo pelos alimentos ingeridos.",
                "Placas de chumbo metálico oxidado que refletem a radiação do ambiente.",
                "Fibras de celulose vegetal sintetizadas pelos glóbulos vermelhos do sangue."
            ],
            "A",
            "A matriz óssea conjuga a fração orgânica (fibras de colágeno, que conferem flexibilidade e resistência à tração) à fração inorgânica mineralizada (cristais de hidroxiapatita de cálcio e fósforo, que conferem dureza)."
        ),
        (
            "O sangue é classificado pela histologia como um tipo especializado de tecido conjuntivo porque:",
            [
                "Possui células e fragmentos dispersos em uma abundante matriz extracelular líquida denominada plasma sanguíneo.",
                "É formado por células duras e imóveis presas diretamente aos tendões musculares.",
                "Não contém água nem nutrientes em sua composição sendo puramente gasoso.",
                "Origina-se exclusivamente da epiderme da pele durante o banho quente diário.",
                "Apresenta contração muscular voluntária dependente de comando consciente da mente."
            ],
            "A",
            "O sangue atende rigorosamente à definição de tecido conjuntivo: elementos figurados (hemácias, leucócitos e plaquetas) imersos em matriz extracelular líquida farta (plasma sanguíneo com água, proteínas e íons)."
        ),
        (
            "O tecido cartilaginoso reveste as superfícies articulares dos ossos, forma a cartilagem da orelha, septo nasal e traqueia. Uma de suas características marcantes é:",
            [
                "Ser um tecido avascular e flexível, nutrido pela difusão de nutrientes a partir do tecido conjuntivo vizinho (pericôndrio).",
                "Ser altamente inervado transmitindo choques elétricos a cada passo que o indivíduo dá.",
                "Apresentar células que se multiplicam mais rápido do que qualquer outro tecido em ferimentos.",
                "Possuir contração mecânica involuntária responsável pelos batimentos cardíacos.",
                "Ser composto inteiramente por cristais de diamante inquebráveis de carbono puro."
            ],
            "A",
            "A cartilagem não possui vasos sanguíneos nem nervos próprios (avascular e aneural); condrócitos recebem oxigênio e glicose por difusão passiva através da matriz hidratada a partir dos capilares do pericôndrio."
        ),
        (
            "Nas plantas vasculares (vegetais superiores), a hierarquia biológica também se aplica. Qual é a correspondência correta entre estruturas vegetais e seus níveis de organização?",
            [
                "Célula vegetal (estômato/clorênquima) -> Tecido (xilema/parênquima) -> Órgão vegetal (folha/raiz/caule) -> Organismo (a planta completa).",
                "Folha é uma célula, xilema é um organismo e a raiz é um sistema isolado no solo.",
                "A planta completa é um tecido único e homogêneo sem órgãos ou especializações.",
                "O caule é uma organela celular e as folhas são tecidos epiteliais de gordura.",
                "Plantas não possuem células sendo formadas apenas por madeira mineral inorgânica."
            ],
            "A",
            "Vegetais superiores seguem os mesmos estratos organizacionais: células especializadas formam tecidos de condução, revestimento e sustentação, que compõem órgãos vegetais (raízes, caules, folhas, flores e frutos)."
        ),
        (
            "A pele humana é considerada formalmente o maior órgão do corpo humano porque:",
            [
                "É uma estrutura anatômica complexa formada pela integração do tecido epitelial (epiderme) e do tecido conjuntivo (derme), provida de inervação, vascularização e glândulas.",
                "É apenas uma célula gigante que envolve todo o esqueleto humano externamente.",
                "É um sistema planetário que orbita ao redor do coração dos seres vivos mamíferos.",
                "É composta por uma folha de plástico inerte que não troca matéria com o corpo.",
                "Não possui nenhuma ligação com o sistema circulatório ou com o sistema nervoso."
            ],
            "A",
            "A pele (tegumento) é um órgão clássico: combina a epiderme (epitélio estratificado pavimentoso queratinizado) com a derme (tecido conjuntivo denso e frouxo com vasos e terminações nervosas) para cumprir múltiplas funções vitais."
        )
    ]

    intermediarias = [
        (
            "No tecido epitelial, as membranas das células adjacentes mantêm-se fortemente unidas por estruturas proteicas transmembranares especializadas. Quais estruturas selam o espaço intercelular impedindo a passagem descontrolada de fluidos e quais conferem adesão mecânica resistente à tração?",
            [
                "Zônulas de oclusão (tight junctions) realizam a vedação do espaço intercelular, enquanto desmossomos conferem ancoragem mecânica resistente entre os filamentos intermediários.",
                "Mitocôndrias selam a membrana e os centríolos empurram as células para longe umas das outras.",
                "Cílios epiteliais colam as células e os flagelos bacterianos impedem o vazamento de água.",
                "Cristais de cálcio fecham as células e as paredes de celulose conferem adesão voluntária.",
                "Complexos de poro nuclear unem o citoplasma de células vizinhas através de túbulos de gordura."
            ],
            "A",
            "Zônulas de oclusão (claudinas e ocludinas) formam uma barreira de impermeabilização seletiva apical, enquanto desmossomos (caderinas ancoradas a filamentos de queratina) conferem alta resistência mecânica contra atrito."
        ),
        (
            "Em relação aos tecidos epiteliais glandulares, qual é a diferença funcional e anatômica primordial entre uma glândula exócrina e uma glândula endócrina, e por que o pâncreas é classificado como uma glândula mista (anfícrina)?",
            [
                "Glândulas exócrinas lançam suas secreções através de ductos em cavidades corporais ou na superfície do corpo (ex: salivares e sudoríparas), enquanto glândulas endócrinas secretam hormônios diretamente no sangue; o pâncreas é misto porque secreta suco pancreático por ducto (exócrino) e insulina/glucagon no sangue (endócrino).",
                "Glândulas exócrinas secretam apenas sangue puro e as endócrinas produzem ar atmosférico para respiração.",
                "O pâncreas é misto porque funciona como pulmão durante o dia e como coração durante o sono noturno.",
                "Glândulas endócrinas possuem canais abertos para o exterior do corpo e exócrinas não possuem células vivas.",
                "Todas as glândulas do corpo humano são exócrinas, não existindo nenhuma glândula sem ductos excretores."
            ],
            "A",
            "A porção exócrina do pâncreas (ácinos pancreáticos) verte enzimas digestivas no duodeno pelo ducto pancreático, enquanto a porção endócrina (ilhotas de Langerhans) verte insulina e glucagon nos capilares sanguíneos."
        ),
        (
            "A matriz extracelular (MEC) do tecido conjuntivo é composta por fibras proteicas e substância fundamental amorfa. Qual é a contribuição biomecânica respectiva das fibras de colágeno e das fibras elásticas para os tecidos?",
            [
                "O colágeno confere extraordinária resistência à tração mecânica e rigidez estrutural, enquanto as fibras elásticas concedem resiliência, permitindo ao tecido deformar-se sob estresse e retornar à forma original.",
                "O colágeno dissolve a água do tecido e a elastina impede a circulação de sangue nos membros.",
                "As fibras elásticas tornam o tecido quebradiço como vidro e o colágeno produz calor por combustão.",
                "O colágeno serve apenas para transportar impulsos elétricos e a elastina armazena gorduras triglicerídeas.",
                "Ambas as fibras desempenham idêntica função de transformar oxigênio gasoso em cristais de fosfato."
            ],
            "A",
            "O colágeno (tripla hélice de alta resistência) suporta forças tracionárias sem romper-se, ao passo que a elastina (rede polimérica hidrofóbica flexível) confere elasticidade reversível em artérias, pulmões e pele."
        ),
        (
            "Durante a cicatrização de um corte profundo na pele que atinge a derme e o tecido subcutâneo, qual tipo celular do tecido conjuntivo prolifera ativamente, migra para a lesão e sintetiza nova matriz extracelular rica em colágeno para fechar o ferimento?",
            [
                "Fibroblastos (que se diferenciam em miofibroblastos contráteis).",
                "Osteoclastos de reabsorção óssea profunda.",
                "Neurônios sensitivos do corno posterior da medula.",
                "Hemácias anucleadas transportadoras de oxigênio.",
                "Pneumócitos epiteliais alveolares do pulmão."
            ],
            "A",
            "Os fibroblastos são as células operárias do conjuntivo: proliferam sob estímulo de citocinas inflamatórias, sintetizam proteoglicanos e colágeno formando o tecido de granulação e aproximam as bordas da ferida."
        ),
        (
            "Ao comparar o tecido muscular estriado esquelético com o tecido muscular liso sob o ponto de vista fisiológico de controle neural, verifica-se que:",
            [
                "O músculo esquelético possui contração rápida, forte e sob controle consciente voluntário (sistema nervoso somático), enquanto o músculo liso possui contração lenta, sustentada e involuntária (sistema nervoso autônomo).",
                "O músculo liso obedece estritamente à vontade consciente humana e o esquelético opera apenas quando dormimos.",
                "O músculo esquelético não possui actina nem miosina, movimentando-se apenas por impulsos magnéticos externos.",
                "O músculo liso localiza-se nos membros superiores e o esquelético reveste as artérias e o estômago oco.",
                "Ambos os músculos possuem contração voluntária idêntica que consome gás carbônico em vez de ATP celular."
            ],
            "A",
            "Músculos esqueléticos inserem-se nos ossos e respondem a neurônios motores voluntários (motoneurônios alfa), ao passo que a musculatura lisa das vísceras e vasos é governada pelo sistema simpático/parassimpático autônomo."
        ),
        (
            "No miocárdio, os discos intercalares que conectam as extremidades das células musculares cardíacas desempenham dois papéis fundamentais. Quais são essas estruturas mecânicas e elétricas integradas?",
            [
                "Desmossomos e fáscias de adesão (que ancoram as células impedindo a separação mecânica durante as contrações vigorosas) e junções comunicantes/gap junctions (que permitem a passagem ultrarrápida de íons para sincício elétrico).",
                "Centríolos múltiplos de divisão mitótica contínua e paredes celulósicas de separação estanque.",
                "Válvulas mecânicas de ferro que fecham a circulação de sangue no interior do citoplasma dos miócitos.",
                "Cílios móveis na membrana que realizam a natação contínua das células dentro das cavidades do coração.",
                "Bainhas de mielina espessas que cobrem todas as fibras musculares impedindo a passagem de eletricidade."
            ],
            "A",
            "Os discos intercalares acoplam os miócitos biomecanicamente (desmossomos suportam o estresse mecânico) e bioeletricamente (gap junctions de conexina permitem a difusão iônica e a propagação sincrônica do potencial de ação)."
        ),
        (
            "No tecido nervoso, a bainha de mielina que recobre em intervalos regulares os axônios é de natureza lipídica e é sintetizada por células gliais específicas. Quais células formam a mielina no Sistema Nervoso Central (SNC) e no Sistema Nervoso Periférico (SNP), respectivamente?",
            [
                "Oligodendrócitos no SNC e Células de Schwann no SNP.",
                "Astrócitos no SNC e Micróglia fagocitária no SNP.",
                "Células ependimárias no SNC e Neurônios pseudounipolares no SNP.",
                "Hemácias no SNC e Fibroblastos conjuntivos no SNP.",
                "Osteoblastos no SNC e Condrócitos hialinos no SNP."
            ],
            "A",
            "No cérebro e medula espinhal (SNC), cada oligodendrócito projeta prolongamentos que mielinizam múltiplos axônios; nos nervos periféricos (SNP), cada célula de Schwann envolve um único segmento axonal (internodo)."
        ),
        (
            "Entre as diversas células da glia (neuróglia) que apoiam o funcionamento neuronal no encéfalo humano, quais são responsáveis por formar a Barreira Hematoencefálica (BHE) e quais atuam como o sistema imunológico e fagocitário residente?",
            [
                "Astrócitos (através de pés vasculares que envolvem os capilares sanguíneos) e Micróglia (macrófagos especializados residentes).",
                "Oligodendrócitos formam a BHE e as células de Schwann realizam a fagocitose de vírus e bactérias.",
                "Pneumócitos tipo I formam a BHE e os leucócitos circulantes formam as sinapses químicas encéfalo-medulares.",
                "As células da glia não realizam nenhuma função fisiológica sendo apenas resíduos sem vida do desenvolvimento.",
                "Fibroblastos epiteliais formam a BHE e osteoclastos fagocitam os impulsos nervosos em excesso."
            ],
            "A",
            "Astrócitos mantêm a homeostase iônica e induzem junções de oclusão nos capilares (BHE) via pés vasculares perivasculares; a micróglia, derivada da linhagem de monócitos embrionários, patrulha e remove debris celulares no SNC."
        ),
        (
            "A hematose pulmonar — troca passiva de oxigênio do ar alveolar para o sangue dos capilares e de gás carbônico em sentido inverso — ilustra com perfeição o nível de órgão e sistema. Quais tecidos compõem a finíssima barreira de difusão alvéolo-capilar?",
            [
                "Tecido epitelial simples pavimentoso dos alvéolos (pneumócitos tipo I), lâmina basal delgada fundida e o endotélio capilar simples pavimentoso.",
                "Tecido ósseo esponjoso mineralizado e três camadas de tecido muscular estriado esquelético espesso.",
                "Tecido epitelial estratificado queratinizado espesso idêntico à sola do pé humano com queratina pura.",
                "Tecido conjuntivo denso repleto de cartilagem calcificada que bloqueia a passagem de líquidos e gases.",
                "Tecido adiposo marrom com gotículas de gordura que dissolvem os gases respiratórios em óleo combustível."
            ],
            "A",
            "A barreira hematoaérea alvéolo-capilar possui espessura ultramicroscópica (< 0,5 micrômetros) formada pelo epitélio alveolar simples pavimentoso, membranas basais e endotélio capilar, maximizando a taxa de difusão de Fick."
        ),
        (
            "O rim é um órgão primordial do sistema urinário. No interior de cada rim humano residem cerca de um milhão de unidades microscópicas filtradoras e processadoras denominadas néfrons. Como se organizam funcionalmente o corpúsculo e os túbulos do néfron?",
            [
                "O glomérulo de capilares enovelados filtra o plasma sanguíneo para a cápsula de Bowman, e o filtrado percorre túbulos renais onde a água e nutrientes úteis são reabsorvidos e resíduos são secretados.",
                "O rim queima as células do sangue transformando os resíduos em vapor quente eliminado pelos pulmões.",
                "O néfron bombeia o sangue diretamente para a bexiga sem nenhuma filtragem de resíduos nitrogenados.",
                "O sangue é congelado nos túbulos renais para que os cristais de ureia quebrem por choque mecânico.",
                "O néfron atua apenas produzindo bile para digestão de gorduras pesadas no intestino grosso."
            ],
            "A",
            "O néfron integra o corpúsculo renal (filtração do sangue sob pressão hidrostática) com o sistema tubular proximal, alça de Henle e túbulo distal (reabsorção seletiva de 99% da água/íons e secreção ativa de toxinas na urina)."
        ),
        (
            "Na biologia ecológica, a escala hierárquica continua acima do nível de organismo individual. Qual é a sequência correta e crescente dos níveis ecológicos de organização?",
            [
                "Organismo -> População -> Comunidade -> Ecossistema -> Biosfera.",
                "Biosfera -> Ecossistema -> População -> Comunidade -> Organismo.",
                "Organismo -> Ecossistema -> Comunidade -> População -> Biosfera.",
                "Comunidade -> População -> Organismo -> Biosfera -> Ecossistema.",
                "População -> Organismo -> Ecossistema -> Biosfera -> Comunidade."
            ],
            "A",
            "Acima do indivíduo (organismo), indivíduos da mesma espécie formam populações; o conjunto de populações de diferentes espécies forma a comunidade; a comunidade associada aos fatores abióticos forma o ecossistema; e todos os ecossistemas formam a biosfera."
        ),
        (
            "O sistema imunitário e circulatório integra órgãos linfoides vitais. Qual é a função respectiva da Medula Óssea vermelha, do Timo e do Baço na organização fisiológica do corpo humano?",
            [
                "A medula óssea produz todas as células sanguíneas e linfócitos; o timo atua na maturação dos linfócitos T; o baço filtra o sangue removendo hemácias velhas e patógenos.",
                "A medula óssea produz suco digestivo; o timo mastiga alimentos sólidos; o baço bombeia sangue voluntário.",
                "O timo queima gordura marrom; o baço armazena urina concentrada; a medula óssea conduz impulsos nervosos motores.",
                "Os órgãos linfoides são apenas tecidos fósseis inertes que perderam suas funções na evolução humana moderna.",
                "O baço realiza respiração branquial e a medula óssea armazena ar atmosférico nos ossos longos."
            ],
            "A",
            "A medula óssea é o órgão hematopoético primário gerador de células imunes; o timo seleciona e matura os linfócitos T; o baço (órgão linfoide secundário) filtra hemácias senescentes (hemocaterese) e hospeda vigilância imunitária."
        ),
        (
            "Nos vegetais superiores, os tecidos vasculares de condução são especializados no transporte de duas correntes de seiva distintas. Quais são os tecidos e suas funções respectivas?",
            [
                "Xilema (conduz seiva bruta: água e sais minerais absorvidos do solo pelas raízes até as folhas, em fluxo unidirecional ascendente) e Floema (conduz seiva elaborada: açúcares da fotossíntese das folhas para todas as partes da planta).",
                "Floema conduz apenas oxigênio molecular gasoso e o xilema conduz terra do solo até as flores.",
                "Xilema conduz sangue arterial das folhas para o caule e o floema bombeia urina vegetal pelas raízes.",
                "O xilema funciona apenas durante a noite de lua cheia e o floema evapora toda a água dos frutos no calor.",
                "Ambos os tecidos são idênticos e conduzem apenas água destilada sem nenhuma substância dissolvida."
            ],
            "A",
            "O xilema (lenho) é formado por células mortas lignificadas (traqueídes e elementos de vaso) que transportam seiva mineral ascendente; o floema (líber) possui células crivadas vivas que translocam sacarose e aminoácidos para órgãos de consumo e reserva."
        ),
        (
            "As folhas dos vegetais são órgãos fotossintéticos especializados. O tecido de preenchimento que abriga a maior densidade de cloroplastos para capturar fótons solares é o:",
            [
                "Parênquima clorofiliano (ou clorênquima), dividido em parênquima paliçádico e lacunoso.",
                "Esclerênquima de fibras mortas com paredes de lignina impenetráveis à luz.",
                "Epiderme foliar externa de células espessas cobertas de cera opaca impermeável.",
                "Córtex medular de células ocas desprovidas de qualquer molécula orgânica.",
                "Meristema apical primário que realiza divisão mitótica ininterrupta sem clorofila."
            ],
            "A",
            "O parênquima clorofiliano (mesofilo foliar) congrega o parênquima paliçádico (células alongadas e justapostas perto da face adaxial para captura de luz) e o lacunoso (com amplos espaços intercelulares para difusão gasosa de CO2 e O2)."
        ),
        (
            "Na epiderme das folhas de uma planta com flores, pequenas estruturas microscópicas regulam ativamente a entrada de gás carbônico para a fotossíntese e a saída de vapor de água na transpiração. Como se denominam essas estruturas e como operam?",
            [
                "Estômatos; cada um é formado por um par de células-guarda clorofiladas que se tornam túrgidas e afastam-se abrindo o poro (ostíolo) ou murcham fechando o poro.",
                "Tricomas pontiagudos que perfuram as nuvens para atrair chuva durante as secas.",
                "Lenticelas de cortiça dura que realizam a contração muscular do caule da árvore.",
                "Floemas que se abrem exclusivamente quando a temperatura do ar atinge cem graus.",
                "Vacúolos de ar que inflam as folhas fazendo os ramos flutuarem acima do solo da floresta."
            ],
            "A",
            "Os estômatos modulam as trocas gasosas: o influxo ativo de íons potássio (K+) induz a entrada de água por osmose nas células-guarda, tornando-as túrgidas; a parede celular espessada voltada para o poro encurva-se, abrindo o ostíolo."
        ),
        (
            "O tecido ósseo organiza-se histologicamente em tecido ósseo compacto e esponjoso. O que caracteriza a arquitetura microscópica do osso compacto em vertebrados mamíferos?",
            [
                "Organização em unidades cilíndricas concêntricas denominadas Sistemas de Havers (ou Ósteons), formados por lamelas de matriz mineralizada ao redor de um canal central com vasos sanguíneos e nervos.",
                "Presença de cavidades ocas gigantes preenchidas exclusivamente por vácuo mineral sem células.",
                "Estrutura desprovida de qualquer vaso de sangue onde os ossos são nutridos pelo ar dos pulmões.",
                "Matriz macia e gelatinosa sem nenhum mineral de cálcio ou fibras de sustentação.",
                "Células musculares esqueléticas que deslizam dentro dos ossos para gerar calor corporal."
            ],
            "A",
            "O osso compacto é estruturado em ósteons: lamelas concêntricas de colágeno mineralizado circundam o canal de Havers (vascularizado e inervado), com lacunas contendo osteócitos comunicando-se por canalículos canaliculares radiados."
        ),
        (
            "O pericárdio que envolve o coração, a pleura que envolve os pulmões e o peritônio que reveste as vísceras abdominais são membranas serosas essenciais. Quais tecidos compõem essas membranas e qual é a função primordial do líquido seroso secretado em seu interior?",
            [
                "São formadas por uma camada delgada de epitélio simples pavimentoso (mesotélio) apoiada em tecido conjuntivo frouxo; o líquido seroso atua como um lubrificante biológico que reduz o atrito mecânico gerado pelos movimentos contínuos dos órgãos internos.",
                "São compostas exclusivamente por tecido ósseo compacto que impede qualquer movimento dos órgãos durante a respiração.",
                "São membranas de borracha sintética que evaporam o sangue impedindo a circulação de calor no corpo.",
                "São formadas por cartilagem mineralizada com dentes afiados que mastigam o ar no interior do tórax.",
                "Não possuem nenhuma função fisiológica sendo apenas resíduos descartáveis que devem ser retirados cirurgicamente."
            ],
            "A",
            "As membranas serosas conjugam mesotélio e conjuntivo frouxo, delimitando cavidades virtuais preenchidas por filme líquido seroso que minimiza a fricção visceral durante as sístoles, ventilação e peristaltismo."
        ),
        (
            "Tendões e ligamentos são órgãos de conexão biomecânica essenciais ao sistema locomotor. Qual é o tecido conjuntivo que os forma e qual é a orientação funcional de suas fibras colágenas?",
            [
                "Tecido Conjuntivo Denso Modelado (com feixes espessos de fibras de colágeno alinhados em uma única direção paralela para suportar tensões mecânicas unidirecionais intensas).",
                "Tecido Conjuntivo Frouxo elástico com fibras desordenadas que se rompem a qualquer estresse mecânico leve.",
                "Tecido Epitelial Glandular mucoso que desliza livremente sem nenhuma resistência à tração.",
                "Tecido Ósseo Esponjoso preenchido por gordura amarela e sem fibras de colágeno estruturais.",
                "Tecido Nervoso amielínico composto puramente por dendritos de neurônios motores."
            ],
            "A",
            "O tecido conjuntivo denso modelado possui feixes paralelos compactados de fibras colágenas tipo I orientadas no sentido da tração mecânica gerada pela contração muscular (tendões) ou estabilização articular (ligamentos)."
        ),
        (
            "Em cirurgias de transplante de órgãos (como rim, fígado ou coração), o organismo receptor pode rejeitar o órgão do doador. Essa rejeição ocorre fundamentalmente no nível tecidual porque:",
            [
                "O sistema imunológico do receptor reconhece as proteínas da superfície celular do órgão doador (moléculas do Complexo de Histocompatibilidade Principal, MHC/HLA) como antígenos estranhos e deflagra ataque inflamatório citotóxico mediado por linfócitos T.",
                "O órgão doador para de receber sangue porque o coração do receptor se recusa a bater para órgãos novos.",
                "Os glóbulos vermelhos do doador comem todas as células saudáveis do corpo do receptor em poucas horas.",
                "O órgão transplantado tenta transformar o receptor em uma planta através de fotossíntese hepática.",
                "A rejeição de órgãos é um mito hospitalar e o corpo humano aceita qualquer tecido biológico sem imunidade."
            ],
            "A",
            "A alo-imunidade baseia-se na incompatibilidade genética dos antígenos de histocompatibilidade (HLA): linfócitos T CD4+ e CD8+ do hospedeiro ativam resposta citotóxica e inflamatória contra as células endoteliais e parênquima do enxerto."
        ),
        (
            "A capacidade regenerativa após uma lesão varia drasticamente entre os tecidos do corpo humano adulto. Quais tecidos possuem altíssima capacidade mitótica e regenerativa e quais apresentam baixíssima ou praticamente nula capacidade de regeneração?",
            [
                "O tecido epitelial e o tecido ósseo possuem altíssima capacidade de renovação e cicatrização; o tecido nervoso do SNC e o músculo cardíaco apresentam capacidade regenerativa extremamente baixa ou nula.",
                "O tecido nervoso regenera-se em poucas horas e a epiderme da pele nunca mais se refaz após um corte.",
                "O coração humano substitui todas as suas células musculares a cada semana por divisões mitóticas contínuas.",
                "O tecido ósseo quebra-se permanentemente não existindo nenhuma soldagem de fraturas na espécie humana.",
                "Todos os tecidos do corpo humano possuem idêntica velocidade regenerativa de dez segundos para qualquer lesão."
            ],
            "A",
            "Células epiteliais basais e osteoblastos mantêm alta taxa de divisão celular e células-tronco ativas; já neurônios centrais e cardiomiócitos adultos estão bloqueados em G0 definitiva, resultando em cicatrizes fibróticas pós-lesão."
        )
    ]

    dificeis = [
        (
            r"A biofísica molecular da contração muscular estriada esquelética apoia-se no modelo dos filamentos deslizantes formalizado por Andrew Huxley e Hugh Huxley. Em um sarcômero humano em repouso de comprimento $L_0 = 2{,}4\text{ }\mu\text{m}$, as cabeças globulares de miosina encontram-se ligadas a $\text{ADP} + \text{P}_i$ em conformação de alta energia (estado pré-golpe de força). A estimulação neural despolariza o sarcolema e os túbulos T, provocando a abertura dos receptores de rianodina ($\text{RyR1}$) e o influxo massivo de íons cálcio ($\text{Ca}^{2+}$) do retículo sarcoplasmático para o sarcoplasma. Explique a cascata alostérica do complexo regulador **Troponina-Tropomiosina** desencadeada pelo cálcio que desmascara os sítios de ligação da actina e descreva a estequeometria mecanoquímica da etapa de **Golpe de Força** (*power stroke*), liberação de nucleotídeo e desligamento da ponte cruzada por nova molécula de $\text{ATP}$, detalhando por que a depleção post-mortem de ATP causa o estado clínico de *Rigor Mortis*.",
            [
                r"O Ca2+ liga-se à Troponina C induzindo um deslocamento estéreo-espacial da Tropomiosina que expõe o sítio de união da actina; a cabeça de miosina acopla-se à actina, libera Pi e dispara o golpe de força angular de 70 a 45 graus tracionando o filamento fino em cerca de 10 nm; o ADP é liberado e a ligação de um novo ATP é mandatória para dissociar a miosina da actina; sem ATP após a morte, a miosina permanece irreversivelmente travada na actina no rigor mortis.",
                "O cálcio queima as proteínas contráteis dissolvendo as fibras musculares em água líquida que escorre pelos poros.",
                "O golpe de força da miosina ocorre por atração gravitacional sem nenhuma intervenção de nucleotídeos de ATP.",
                "O rigor mortis é causado pela proliferação de bactérias que congelam o citoplasma das células a frio.",
                "A troponina e a tropomiosina realizam respiração anaeróbia dentro do túbulo T gerando choques de alta voltagem."
            ],
            "A",
            r"Interação alostérica cálcio-troponina e deslocamento da tropomiosina: Em baixas concentrações sarcoplasmáticas de repouso ($[\text{Ca}^{2+}] < 0{,}1\text{ }\mu\text{mol/L}$), a molécula filamentosa de *tropomiosina* repousa sobre a fita dupla helicoidal de F-actina, cobrindo estericamente os sítios específicos de ligação das cabeças de miosina. Quando o influxo de cálcio eleva a concentração livre para mais de $10\text{ }\mu\text{mol/L}$, os íons $\text{Ca}^{2+}$ ligam-se cooperativamente aos quatro domínios EF-hand da subunidade *Troponina C* ($\text{TnC}$). Essa ocupação iônica induz uma transição conformacional que traciona a subunidade inibidora *Troponina I* ($\text{TnI}$) para longe da actina e reorganiza a *Troponina T* ($\text{TnT}$). A tropomiosina é deslocada lateralmente em aproximadamente $25^\circ$ para o interior do sulco da fita de actina, desmascarando integralmente os resíduos de ancoragem da cabeça da miosina.",
            r"Cinética do golpe de força mecanoquímico e a física do rigor mortis: Com o sítio exposto, a cabeça de miosina pré-ativada liga-se fortemente ao monômero de actina formando a ponte cruzada transiente. A ancoragem aciona a imediata liberação do fosfato inorgânico ($\text{P}_i$) do sítio catalítico: essa perda do $\text{P}_i$ desestabiliza o domínio do colo globular, forçando uma rotação mecânica angular de $70^\circ$ para $45^\circ$ da alavanca de braço da miosina (*Golpe de Força* ou *Power Stroke*). Essa torção traciona o filamento fino de actina em direção ao centro da banda A (linha M) por um deslocamento linear de aproximadamente $8\text{ a } 11\text{ nm}$, desenvolvendo uma força de tração microscópica da ordem de $3\text{ a } 5\text{ pN}$ por ponte cruzada individual. Em seguida, a molécula de $\text{ADP}$ dissociase da cabeça. Para que o ciclo de pontes cruzadas recomece, uma nova molécula de $\text{ATP}$ livre deve ligar-se ao sítio nucleotídico da miosina: a união do ATP induz instantaneamente um colapso de afinidade da miosina pela actina (queda de mais de mil vezes), soltando o filamento. A miosina hidrolisa o novo ATP em $\text{ADP} + \text{P}_i$, 'rearmando' a alavanca conformacionalmente para um novo ciclo. No indivíduo falecido, a parada respiratória e o colapso mitocondrial extinguem a síntese de ATP celular. Conforme os estoques celulares de ATP caem a zero, as cabeças de miosina que realizaram o golpe de força tornam-se incapazes de se dissociar da actina: o músculo fica irreversivelmente travado no estado rígido e encurtado de *Rigor Mortis* (rigidez cadavérica), que só se dissipa dezenas de horas depois pela proteólise e autólise lisossômica post-mortem dos miofilamentos."
        ),
        (
            r"A transmissão ultraveloz de sinais eletroquímicos no tecido nervoso depende da biofísica de canais iônicos voltagem-dependentes expressos nos axônios mielinizados. O modelo quantitativo pioneiro de Alan Hodgkin e Andrew Huxley (Prêmio Nobel de 1963) descreve a condutância ao sódio ($g_{\text{Na}}$) pela abertura de três comportas ativadoras $m$ e o fechamento lento de uma comporta inibidora $h$: $g_{\text{Na}} = \bar{g}_{\text{Na}} \cdot m^3 \cdot h$. Nos axônios do sistema nervoso humano recobertos por bainha de mielina, a resistência elétrica transmembrana nos internodos é elevadíssima e a capacitância é extremamente baixa, forçando o potencial de ação a propagar-se exclusivamente por condução saltatória nos **Nodos de Ranvier**, onde a densidade de canais de sódio voltagem-dependentes ($\text{Na}_V1.6$) atinge espombosos $1.000\text{ a } 2.000\text{ canais por }\mu\text{m}^2$ de membrana. Explique o papel dos portões $m$ e $h$ na geração do período refratário absoluto axonal e fundamente por que a desmielinização autoimune observada na **Esclerose Múltipla** colapsa a velocidade de condução do impulso nervoso (de até $120\text{ m/s}$ para menos de $2\text{ m/s}$), resultando em bloqueio de condução axonal.",
            [
                r"Na despolarização, as 3 comportas m abrem-se velozmente permitindo o influxo maciço de Na+; no pico do potencial, a comporta h fecha-se inativando o canal no período refratário absoluto; na Esclerose Múltipla, a destruição da mielina expõe a membrana internodal que possui altíssima capacitância e vazamento de K+ sem canais de Na+ suficientes, dispersando a corrente iônica e impedindo a despolarização dos nós subsequentes com bloqueio de condução.",
                "As comportas m e h queimam os neurônios através de chamas químicas provocadas por excesso de glicose.",
                "A esclerose múltipla acelera o impulso nervoso em dez mil vezes provocando exaustão elétrica cerebral.",
                "Os nodos de Ranvier são canais mecânicos de ferro por onde circula oxigênio atmosférico puro.",
                "A condução saltatória ocorre porque os neurônios realizam saltos físicos no interior da caixa craniana."
            ],
            "A",
            r"Cinética dos portões de Hodgkin-Huxley e o Período Refratário Absoluto: Em repouso ($-70\text{ mV}$), o canal de sódio dependente de voltagem ($\text{Na}_V$) encontra-se no estado fechado-ativável: as três comportas de ativação $m$ voltadas para o poro estão fechadas e a comporta de inativação citoplasmática globular $h$ (o motivo peptídico $\text{IFM}$ - isoleucina-fenilalanina-metionina) está aberta. Quando um estímulo despolariza a membrana até o limiar de disparo ($\sim -55\text{ mV}$), os sensores de carga positiva das hélices S4 deslizam para fora da bicamada: as três comportas $m$ abrem-se em fração de milissegundo ($m \rightarrow 1$), elevando a condutância $g_{\text{Na}}$ ao seu máximo e permitindo o influxo explosivo de íons $\text{Na}^+$ que despolariza o axônio até $+30\text{ mV}$. Contudo, essa mesma despolarização ativa o fechamento estocástico e dependente de tempo da comporta $h$ ($h \rightarrow 0$): o peptídeo IFM encaixa-se como uma rolha na boca interna do canal (*Mecanismo de Bola e Corrente*). No estado inativado, nenhum influxo de sódio é possível, independentemente da magnitude de um novo estímulo: a membrana entra no **Período Refratário Absoluto**, garantindo que o impulso elétrico propague-se estritamente em sentido unidirecional anterógrado (do cone de implantação até as sinapses).",
            r"Biofísica da desmielinização e o colapso na Esclerose Múltipla: A velocidade de condução saltatória obedece às constantes de espaço ($\lambda = \sqrt{r_m / r_i}$) e de tempo ($\tau = r_m \cdot c_m$) da teoria dos cabos biofísicos. A espessa camada de múltiplas lâminas fosfolipídicas de mielina depositada pelos oligodendrócitos eleva a resistência transmembrana ($r_m$) em mais de cem vezes e reduz a capacitância ($c_m$) drasticamente: a corrente despolarizante gerada em um Nodo de Ranvier não se dissipa no meio extracelular; ela viaja longitudinalmente pelo axoplasma ($r_i$) como uma onda eletrotônica quase instantânea até o próximo nó a $1-2\text{ mm}$ de distância. Na **Esclerose Múltipla**, linfócitos T autorreativos e macrófagos atacam e digerem a mielina no SNC. Com a remoção da bainha: a resistência de membrana internodal despenca e a capacitância explode. Pior: a membrana internodal desnudada é biologicamente desprovida de canais $\text{Na}_V$ suficientes para sustentar um potencial de ação e abriga densos canais retificadores de potássio ($\text{K}_V1.1/1.2$). Conforme a corrente iônica do nodo anterior avança pelo segmento desmielinizado, ela vaza massivamente para o espaço intersticial antes de atingir o nodo subsequente. O fator de segurança de transmissão despenca abaixo da unidade ($< 1$): o potencial de ação dissipa-se e morre (*Bloqueio de Condução*), manifestando-se clinicamente como perda súbita de visão (neurite óptica), paralisia muscular e ataxia motora."
        ),
        (
            r"A difusão passiva de gases respiratórios ($\text{O}_2$ e $\text{CO}_2$) através da barreira hematoaérea alvéolo-capilar no nível de sistema e órgão obedece rigorosamente à **Primeira Lei de Fick para Difusão em Membranas Biológicas**: $\dot{V}_{\text{gas}} = \frac{A \cdot D \cdot \Delta P}{T}$, onde $\dot{V}_{\text{gas}}$ é o fluxo difusional de gás por unidade de tempo, $A$ é a área de superfície de troca disponível, $T$ é a espessura da membrana de difusão, $\Delta P$ é o gradiente de pressão parcial do gás entre o alvéolo e o capilar e $D = \frac{S}{\sqrt{PM}}$ é a constante de difusividade molecular de Graham (razão entre a solubilidade de Henry $S$ e a raiz quadrada do peso molecular do gás). Sabendo que a barreira alvéolo-capilar humana saudável possui colossal área $A \approx 100\text{ m}^2$ e espessura nanométrica $T \approx 0{,}5\text{ }\mu\text{m}$, e que a solubilidade do $\text{CO}_2$ em água líquida é cerca de $24\text{ vezes}$ superior à do $\text{O}_2$: analise o impacto biofísico de um quadro clínico grave de **Fibrose Pulmonar Idiopática** (na qual a inflamação conjuntiva crônica deposita feixes espessos de colágeno no interstício, quadruplicando a espessura $T$ para $2{,}0\text{ }\mu\text{m}$ e obliterando alvéolos reduzindo a área $A$ pela metade) sobre a troca de $\text{O}_2$ e explique por que a hipoxemia arterial grave manifesta-se muito antes do aparecimento de hipercapnia retentiva de $\text{CO}_2$.",
            [
                r"Pela Lei de Fick, o fluxo difusional de oxigênio despenca para um oitavo (1/8) do normal (caindo 87,5%) devido à redução de A pela metade e aumento de T em quatro vezes; a hipoxemia instala-se muito antes da retenção de CO2 porque o dióxido de carbono possui solubilidade tecidual 24 vezes maior que a do oxigênio, difundindo-se com extrema facilidade através da membrana espessada antes que o oxigênio consiga se equilibrar.",
                "A difusão de oxigênio aumenta em oito vezes porque o colágeno acelera a velocidade dos gases pulmonares.",
                "O gás carbônico não se difunde pela lei de Fick porque os pulmões humanos não realizam trocas de CO2.",
                "A espessura da barreira pulmonar não influencia a respiração de acordo com a lei de Lavoisier.",
                "A fibrose pulmonar melhora a absorção de oxigênio transformando os alvéolos em brônquios rígidos."
            ],
            "A",
            r"Modelagem biofísica quantitativa pela Lei de Fick: Pela equação clássica de difusão: $\dot{V}_{\text{gas}} \propto \frac{A}{T} \cdot \Delta P$. No pulmão saudável: consideremos $\dot{V}_0 \propto \frac{A_0}{T_0}$. Com a instalação da fibrose pulmonar patológica, a área de troca alveolar funcional é reduzida à metade ($A = 0{,}5 A_0$) e a deposição intersticial desordenada de fibras colágenas tipo I e III pelos miofibroblastos eleva a espessura da barreira em quatro vezes ($T = 4{,}0 T_0$). Substituindo os novos valores biométricos na relação de Fick: $\dot{V}_{\text{fibrose}} \propto \frac{0{,}5 A_0}{4{,}0 T_0} = \frac{1}{8} \left( \frac{A_0}{T_0} \right) = 0{,}125 \cdot \dot{V}_0$. O fluxo difusional de gases cai catastroficamente para apenas $12{,}5\%$ da taxa fisiológica normal — uma perda líquida de $87{,}5\%$ na capacidade de transferência mecânica de gases por segundo.",
            r"Assimetria difusional e o diferencial de solubilidade CO2/O2: O tempo normal de trânsito de uma hemácia ao longo de um capilar pulmonar em repouso é de aproximadamente $0{,}75\text{ segundo}$. Em condições saudáveis, o $\text{O}_2$ atinge o equilíbrio de difusão completo com o sangue capilar no primeiro terço do trajeto ($0{,}25\text{ segundo}$). Contudo, com a capacidade de difusão reduzida a um oitavo, o tempo necessário para o oxigênio equilibrar-se ultrapassa os $0{,}75\text{ s}$ disponíveis de trânsito: o sangue deixa o capilar antes de atingir a saturação de $\text{PO}_2$, precipitando um quadro severo de *hipoxemia arterial* ($\text{PaO}_2 < 60\text{ mmHg}$), que se agrava dramaticamente ao menor esforço físico (quando o débito cardíaco acelerado encurta o tempo de trânsito capilar para $0{,}25\text{ s}$). Por outro lado, o dióxido de carbono ($\text{CO}_2$) não sofre retenção precoce (*normocapnia* ou até hipocapnia compensatória por hiperventilação reflexa). Pela Lei de Graham-Henry: a constante de difusibilidade $D$ do $\text{CO}_2$ é cerca de $20\text{ a } 24\text{ vezes}$ maior do que a do $\text{O}_2$, reflexo direto de sua extraordinária solubilidade dipolar nos meios biológicos aquosos ($S_{\text{CO}_2} \gg S_{\text{O}_2}$). Mesmo através de uma membrana intersticial quatro vezes mais espessa, o gradiente de difusão do $\text{CO}_2$ é vencido em frações mínimas de segundo, poupando inicialmente o paciente de acidose respiratória hipercapnica até estágios terminais pré-óbito."
        ),
        (
            r"A formação da urina nos rins no nível do órgão apoia-se na dinâmica de filtração glomerular, governada pelas **Forças de Starling Capilares** transmembranares: $\text{TFG} = K_f \cdot [ (P_{\text{GC}} - P_{\text{BS}}) - (\pi_{\text{GC}} - \pi_{\text{BS}}) ]$, onde $\text{TFG}$ é a Taxa de Filtração Glomerular (normalmente calibrada em $125\text{ mL/min}$ ou $180\text{ L/dia}$ em um adulto), $K_f$ é o coeficiente de ultrafiltração capilar glomerular, $P_{\text{GC}} = 55\text{ mmHg}$ é a pressão hidrostática no interior do capilar glomerular, $P_{\text{BS}} = 15\text{ mmHg}$ é a pressão hidrostática retrógrada no interior da cápsula de Bowman, $\pi_{\text{GC}} = 30\text{ mmHg}$ é a pressão oncótica coloidosmótica das proteínas plasmáticas no capilar e $\pi_{\text{BS}} \approx 0\text{ mmHg}$ é a pressão oncótica no espaço urinário. Calcule a Pressão Efetiva de Filtração ($\text{PEF}$) líquida em $\text{mmHg}$ e explique o mecanismo autorregulatório de **Feedback Tubuloglomerular** mediado pelas células da *Mácula Densa* no aparelho justaglomerular quando ocorre um aumento súbito na pressão arterial sistêmica.",
            [
                r"A Pressão Efetiva de Filtração líquida é PEF = 10 mmHg; sob hipertensão sistêmica, o aumento da TFG sobrecarrega o néfron com NaCl; a Mácula Densa no túbulo distal detecta esse influxo iônico via cotransportador NKCC2 e secreta Adenosina no interstício, a qual induz vasoconstrição reflexa da arteríola aferente via receptores A1, restaurando a PEF e a TFG aos níveis normais.",
                "A pressão efetiva calculada é de zero mmHg demonstrando que a urina não é filtrada por pressão física.",
                "A PEF é de quinhentos mmHg rompendo os glomérulos e transformando os rins em tecido de cartilagem.",
                "A mácula densa atua eliminando gás oxigênio puro para queimar as proteínas do sangue na bexiga.",
                "O feedback tubuloglomerular independe de íons cloreto operando apenas por telepatia eletromagnética."
            ],
            "A",
            r"Cálculo estequiométrico da Pressão Efetiva de Filtração ($\text{PEF}$): Pela equação de forças hidrostáticas e oncóticas de Starling: $\text{PEF} = (P_{\text{GC}} - P_{\text{BS}}) - (\pi_{\text{GC}} - \pi_{\text{BS}})$. Substituindo os parâmetros hemodinâmicos normais: as forças favoráveis à filtração somam $P_{\text{GC}} + \pi_{\text{BS}} = 55\text{ mmHg} + 0\text{ mmHg} = 55\text{ mmHg}$. As forças opostas à filtração somam $P_{\text{BS}} + \pi_{\text{GC}} = 15\text{ mmHg} + 30\text{ mmHg} = 45\text{ mmHg}$. Subtraindo as forças antagônicas: $\text{PEF} = 55\text{ mmHg} - 45\text{ mmHg} = 10\text{ mmHg}$. Essa discreta pressão líquida resultante de apenas $10\text{ mmHg}$, multiplicada pelo elevadíssimo coeficiente $K_f$ dos capilares fenestrados glomerulares (mais de cem vezes mais permeáveis que capilares musculares), é suficiente para filtrar $180\text{ litros}$ de plasma sanguíneo por dia nos rins humanos.",
            r"Circuito de Feedback Tubuloglomerular e autorregulação pela Mácula Densa: Se a pressão arterial média sistêmica subir bruscamente (por exemplo, de $90$ para $140\text{ mmHg}$), a pressão hidrostática capilar $P_{\text{GC}}$ e a TFG tenderiam a disparar descontroladamente, o que provocaria perda catastrófica de água e solutos vitais na urina. Para blindar o glomérulo contra essas oscilações hemodinâmicas, o néfron opera o *Feedback Tubuloglomerular* ($\text{TGF}$). A mácula densa consiste em uma placa especializada de células epiteliais no túbulo contorcido distal localizada exatamente na bifurcação entre as arteríolas aferente e eferente do mesmo néfron. Quando a TFG aumenta, o fluxo tubular acelerado excede a capacidade de reabsorção do túbulo proximal e da alça de Henle: uma quantidade anormalmente alta de íons $\text{Na}^+$ e $\text{Cl}^-$ atinge a mácula densa. As células da mácula densa captam esse excesso de sal via cotransportadores transmembranares $\text{NKCC2}$ ($\text{Na}^+-\text{K}^+-2\text{Cl}^-$): o influxo massivo despolariza a célula epitelial, eleva o $[\text{Ca}^{2+}]$ intracelular e ativa a degradação de ATP em *Adenosina*. A adenosina é secretada no espaço justaglomerular e liga-se a receptores purinérgicos $\text{A}_1$ acoplados à proteína $\text{G}_i$ nas células musculares lisas da **arteríola aferente**: a musculatura da arteríola aferente contrai-se intensamente (*vasoconstrição seletiva*). O aumento da resistência vascular a montante estrangula o fluxo de entrada no tufo glomerular: a pressão $P_{\text{GC}}$ cai imediatamente de volta a $55\text{ mmHg}$ e a TFG é estabilizada com exatidão em $125\text{ mL/min}$."
        ),
        (
            r"O coração humano como órgão mecânico e muscular obedece à clássica **Lei do Coração de Frank-Starling** (Otto Frank e Ernest Starling), que estabelece a relação biofísica intrínseca entre o volume diastólico final (VDF / pré-carga) e o volume sistólico de ejeção (volume de sangue impulsionado a cada contração sistólica). Sob a ótica da ultraestrutura do tecido muscular estriado cardíaco, a força de contração dos miócitos aumenta progressivamente conforme o ventrículo é mais preenchido e distendido pelo retorno venoso durante a diástole. Explique a base molecular e mecanoquímica da Lei de Frank-Starling fundamentada no grau de sobreposição dos filamentos finos e grossos no sarcômero (curva comprimento-tensão ativa) e no fenômeno de **Sensibilização ao Cálcio dependente de comprimento**, diferenciando esse mecanismo miogênico intrínseco do efeito inotrópico positivo exercido pelo sistema nervoso simpático via receptores adrenérgicos $\beta_1$ mediado por fosforilação da proteína fosfolambano.",
            [
                r"O estiramento miocárdico pelo volume diastólico otimiza a sobreposição espacial entre actina e miosina aproximando as pontes cruzadas e eleva a afinidade da Troponina C pelo Ca2+ (mecanismo intrínseco); já a estimulação simpática beta-1 ativa PKA que fosforila canais de Ca2+ e a fosfolambano, acelerando a captação de cálcio pela bomba SERCA2a e amplificando a força de contração independentemente do comprimento do sarcômero.",
                "A lei de Frank-Starling decorre da contração de ossos torácicos que comprimem o coração contra os pulmões.",
                "O retorno venoso distende o coração até romper as células cardíacas que se transformam em tecido ósseo rígido.",
                "A proteína fosfolambano impede qualquer batimento cardíaco paralisando o coração em sístole perpétua.",
                "O sistema simpático diminui a força de contração cardíaca para economizar sangue durante o exercício físico."
            ],
            "A",
            r"A biomecânica sarcomérica da Lei de Frank-Starling: Em repouso, o comprimento do sarcômero cardíaco opera na faixa ascendente de sua curva de tensão ativa ($\sim 1{,}8\text{ a } 1{,}9\text{ }\mu\text{m}$), significativamente abaixo de seu comprimento ótimo de sobreposição ($L_{\max} \approx 2{,}2\text{ }\mu\text{m}$). Nesse estado sub-distendido: os filamentos finos de actina de extremidades opostas invadem o centro da banda A e colidem entre si no meio do sarcômero, gerando impedimento estérico que bloqueia a ancoragem das cabeças de miosina. Quando o retorno venoso de sangue aumenta (maior pré-carga): as quatro câmaras ventriculares distendem-se passivamente, esticando os sarcômeros em direção a $2{,}2\text{ }\mu\text{m}$. Essa deformação mecânica afasta os filamentos de actina da zona de colisão e reduz a distância radial de separação lateral entre a haste de miosina e a fita de actina (devido à compressão isométrica do volume celular). Concomitantemente, a tensão mecânica exercida pela titina (a mola elástica gigante do sarcômero) induz uma mudança conformacional alostérica na subunidade Troponina C que eleva sua afinidade de ligação por íons $\text{Ca}^{2+}$ (*Sensibilização ao Cálcio Dependente de Comprimento*). Consequentemente, para a mesmíssima concentração de cálcio citosólico, um número significativamente maior de pontes cruzadas ativas de actina-miosina é forjado por milissegundo, aumentando a força de ejeção mecânica sistólica e garantindo que o coração bombeie automaticamente todo o volume de sangue que recebe das veias.",
            r"Modulação inotrópica simpática via $\beta_1$-Adrenoreceptores e Fosfolambano: Em contraste com a adaptação intrínseca puramente geométrica de Starling, a regulação neuroendócrina extrínseca mediada pelo Sistema Nervoso Simpático altera a contratilidade miocárdica em qualquer comprimento sarcomérico pré-existente (*Inotropismo Positivo*). A noradrenalina liberada pelas terminações pós-ganglionares cardíacas liga-se a receptores transmembranares $\beta_1\text{-adrenérgicos}$ acoplados à proteína $\text{G}_s$, ativando a enzima adenilil ciclase e gerando um pico citoplasmático de $\text{AMPc}$, que ativa a Proteína Quinase A ($\text{PKA}$). A PKA catalisa a fosforilação direta de dois alvos biofísicos primordiais: 1) Fosforila os canais de cálcio dependentes de voltagem do tipo L ($\text{Ca}_V1.2$) no sarcolema, aumentando drasticamente a probabilidade de abertura de poro e o influxo de cálcio desencadeador durante o potencial de ação; 2) Fosforila a proteína regulatória integral da membrana do retículo sarcoplasmático denominada **Fosfolambano** ($\text{PLN}$). Em repouso, o fosfolambano desfosforilado atua como um potente inibidor físico da bomba de cálcio $\text{SERCA2a}$. Quando a PKA fosforila o resíduo de $\text{Serina-16}$ da fosfolambano, sua conformação inibidora desaba: a bomba $\text{SERCA2a}$ é hiperativada, recapturando íons cálcio do sarcoplasma para o interior do retículo a velocidades ultrarrápidas. Isso não apenas acelera o relaxamento ventricular diastólico (*Lucitropismo Positivo*), como hipertrofia os estoques internos de cálcio no retículo sarcoplasmático: na sístole seguinte, uma onda colossal de cálcio é descarregada pelos receptores de rianodina, gerando contrações incrivelmente mais vigorosas e rápidas para ejetar sangue contra elevadas pressões vasculares."
        ),
        (
            r"O desenvolvimento ósseo e a histogênese esquelética ocorrem através de dois processos fundamentais distintos: a **Ossificação Intramembranosa** e a **Ossificação Endocondral**. Enquanto a ossificação intramembranosa forma a maioria dos ossos chatos do crânio e clavículas por diferenciação direta de células mesenquimais em osteoblastos no interior de uma membrana conjuntiva embrionária, a ossificação endocondral é responsável pela formação dos ossos longos (como fêmur, úmero e tíbia), onde uma matriz prévia de cartilagem hialina serve de molde temporário que é progressivamente degradado e substituído por tecido ósseo verdadeiro. Descreva as transformações ultraestruturais pelas quais passam os condrócitos na zona de hipertrofia da placa epifisária (placa de crescimento), destacando a secreção de fatores angiogênicos como o **VEGF** e o processo de mineralização da matriz cartilaginosa por fosfatase alcalina, e explique por que a fusão e o fechamento completo das placas epifisárias sob a ação de hormônios sexuais (estrogênios) no final da puberdade encerra irreversivelmente o crescimento longitudinal em estatura dos seres humanos.",
            [
                r"Na zona hipertrófica, os condrócitos aumentam de volume, secretam VEGF que atrai brotos capilares e fosfatase alcalina que calcifica a matriz, morrendo por apoptose para que osteoblastos depositem matriz óssea osteoide sobre as espículas cartilaginosas remanescentes; ao final da puberdade, o estrogênio estimula a diferenciação e senescência acelerada dos condrócitos proliferativos, esgotando a placa epifisária que é inteiramente ossificada encerrando o crescimento estatural.",
                "A cartilagem transforma-se em metal ferroso endurecido que impede os músculos de crescerem.",
                "O fechamento epifisário ocorre porque os ossos perdem todo o cálcio tornando-se porosos e moles.",
                "A ossificação endocondral ocorre exclusivamente no interior dos dentes durante a velhice humana.",
                "O VEGF atua como um veneno celular que impede a chegada de sangue aos tecidos dos membros inferiores."
            ],
            "A",
            r"A histodinâmica da placa epifisária de crescimento e a substituição condro-óssea: A placa epifisária de um osso longo em crescimento ativo é estruturada em zonas histológicas funcionais estratificadas em direção à diáfise: 1) Zona de Cartilagem de Reserva; 2) Zona de Proliferação (condrócitos dividem-se ativamente em colunas de 'pilhas de moedas'); 3) Zona de Cartilagem Hipertrófica; 4) Zona de Cartilagem Calcificada; 5) Zona de Ossificação. Na *Zona Hipertrófica*, os condrócitos interrompem as mitoses e aumentam dramaticamente de volume celular (hipertrofia de mais de 10 vezes), acumulando glicogênio e remodelando seu citoesqueleto sob o comando do fator de transcrição $\text{Runx2}$. Esses condrócitos hipertróficos desempenham dois atos bioquímicos cruciais: a) Sintetizam e secretam vesículas de matriz enriquecidas com a enzima *Fosfatase Alcalina*, que hidrolisa ésteres de fosfato e eleva a concentração local de íons $\text{PO}_4^{3-}$, disparando a precipitação de fosfato de cálcio amorfo nos septos cartilaginosos circundantes (*Zona de Calcificação*); b) Secretam o Fator de Crescimento Endotelial Vascular (*VEGF*). O VEGF difunde-se para a cavidade diafisária adjacente e estimula a brotação angiogênica vigorosa de capilares sanguíneos que perfuram a cartilagem calcificada acompanhados por células osteoprogenitoras mesenquimais. Privados de difusão de nutrientes pela calcificação de sua matriz e sofrendo estresse de retículo, os condrócitos hipertróficos entram em apoptose programada. Os osteoblastos carreados pelo sangue ancoram-se sobre os fragmentos de matriz cartilaginosa calcificada deixados para trás e secretam camadas concêntricas de matriz orgânica óssea (*osteoide*, rico em colágeno tipo I), a qual se mineraliza rapidamente em trabéculas ósseas verdadeiras.",
            r"O fechamento epifisário puberal mediado por Estrogênio e o encerramento do crescimento estatural: O crescimento linear em comprimento dos ossos longos depende estritamente do delicado equilíbrio cinético entre a velocidade de proliferação celular dos condrócitos na zona 2 (que alonga a placa) e a velocidade de invasão óssea na zona 5 (que consome a cartilagem). Na infância, a velocidade de proliferação acompanha a ossificação mantendo a espessura da placa estável sob controle do hormônio do crescimento ($\text{GH}$) e da somatomedina C ($\text{IGF-1}$). Contudo, durante o estirão puberal, a maturação gonadal eleva drasticamente os níveis circulantes de hormônios sexuais esteroides. Embora a testosterona nos meninos e o estradiol nas meninas acelerem o crescimento temporariamente, o **Estradiol** (sintetizado nos ovários ou aromatizado a partir da testosterona nos tecidos ósseos masculinos) atua nos receptores de estrogênio alfa ($\text{ER}\alpha$) dos condrócitos proliferativos epifisários. Em altas concentrações puberais, o estrogênio desencadeia a exaustão proliferativa clonal das células-tronco condrogênicas de reserva e acelera sua diferenciação terminal em condrócitos hipertróficos senescentes. A taxa de invasão e mineralização óssea supera a capacidade de divisão da cartilagem: a frente de ossificação avança e oblitera completamente a placa epifisária de ponta a ponta. A cartilagem de crescimento desaparece, restando apenas uma cicatriz óssea densa na metáfise denominada *Linha Epifisária*. A partir desse momento biológico irreversível, a fusão entre a epífise e a diáfise está consolidada: o osso longo perde a plasticidade de alongamento longitudinal e a estatura adulta definitiva do indivíduo é permanentemente selada."
        ),
        (
            r"A **Barreira Hematoencefálica** (BHE) é a unidade estrutural e funcional neurovascular que isola com precisão milimétrica o microambiente neural do encéfalo das flutuações químicas, toxinas e patógenos da circulação sistêmica. Ao contrário dos capilares fenestrados do fígado ou glomérulos renais, os capilares cerebrais da BHE são desprovidos de fenestrações e possuem taxas mínimas de pinocitose transcítica inespecífica. A integridade física estanque da barreira é estabelecida por uma rede contínua de complexos juncionais interendoteliais apicais compostos por **Zônulas de Oclusão** (*Tight Junctions*), formadas pelas proteínas transmembranares **Claudina-3**, **Claudina-5** e **Ocludina**, associadas a proteínas intracelulares de ancoragem **ZO-1**, **ZO-2** e **ZO-3** que se conectam ao citoesqueleto de actina. Circundando a lâmina basal do endotélio encontram-se pericitos contráteis e os 'Pés Vasculares' (pedicelos) dos **Astrócitos**, que regulam dinamicamente a permeabilidade da barreira. Explique por que substâncias lipofílicas de baixo peso molecular atravessam a BHE por difusão passiva livre enquanto moléculas hidrofílicas essenciais (como a $\text{D-glicose}$ e a $\text{L-dopa}$) requerem transportadores transmembranares carreadores específicos, e descreva o papel das bombas de efluxo dependentes de ATP como a **P-glicoproteína** (MDR1 / ABCB1) na resistência farmacológica cerebral a fármacos antitumorais e antivirais.",
            [
                r"Moléculas lipofílicas dissolvem-se na bicamada endotelial e cruzam por difusão simples, enquanto compostos polares requerem proteínas carreadoras como GLUT1 (glicose) e LAT1 (aminoácidos neutros e L-dopa); além disso, a P-glicoproteína atua na membrana luminal bombeando ativamente xenobióticos e fármacos lipofílicos de volta ao sangue com gasto de ATP, conferindo quimiorresistência cerebral.",
                "A barreira hematoencefálica é impermeável a qualquer molécula fazendo os neurônios viverem de vácuo puro.",
                "A P-glicoproteína atua digerindo a glicose do sangue para impedir que o cérebro consuma carboidratos.",
                "A passagem pela BHE depende de gravidade onde moléculas mais pesadas caem diretamente no tecido cerebral.",
                "Os astrócitos destroem os vasos sanguíneos do encéfalo transformando o tecido nervoso em cartilagem hialina."
            ],
            "A",
            r"Biofísica da permeabilidade endotelial e os sistemas de transporte facilitado: O endotélio capilar da BHE exibe uma resistência elétrica transendotelial extraordinariamente alta ($\text{TEER} > 1.500\text{ }\Omega \cdot \text{cm}^2$), reflexo do selamento molecular perfeito imposto pelas claudinas 3 e 5 e ocludinas, que eliminam virtualmente as fendas aquosas paracelulares. Consequentemente, para que uma molécula atinja o fluido intersticial cerebral, ela deve atravessar transcelularmente a membrana plasmática das células endoteliais. Pela regra de Overton, a permeabilidade passiva é estritamente proporcional à lipofilia (coeficiente de partição óleo/água $\log P$) e inversamente proporcional ao peso molecular ($\text{PM} < 400-500\text{ Da}$): gases apolares ($\text{O}_2$, $\text{CO}_2$), água, etanol, nicotina e anestésicos gerais lipofílicos atravessam a barreira quase instantaneamente por difusão passiva direta através das bicamadas lipídicas. Por outro lado, solutos polares, carregados ou macromoléculas hidrofílicas essenciais ao metabolismo neural encontram uma barreira intransponível na ausência de transportadores de membrana dedicados: a glicose é captada pelo transportador de difusão facilitada de alta capacidade $\text{GLUT1}$ (isoforma de $55\text{ kDa}$ intensamente expressa no endotélio); aminoácidos neutros grandes (leucina, fenilalanina) e fármacos que mimetizam sua conformação molecular (como a $\text{L-DOPA}$, precursora da dopamina no tratamento da Doença de Parkinson) atravessam via transportador $\text{LAT1}$ ($\text{SLC7A5}$).",
            r"O escudo de efluxo ativo mediado pela P-Glicoproteína (MDR1 / ABCB1): Para além da barreira física mecânica das junções de oclusão e da barreira metabólica enzimática (como a monoamina oxidase e citocromo P450 expressos nos pericitos e endotélio), a BHE é guarnecida por uma poderosa 'barreira ativa de bombeamento de efluxo'. Na membrana luminal voltada diretamente para o fluxo sanguíneo capilar expressa-se densamente a **P-glicoproteína** (P-gp / $\text{ABCB1}$), uma bomba proteica transmembrana pertencente à superfamília de transportadores de cassete de ligação a ATP ($\text{ABC}$). A P-gp opera como um 'aspirador de pó hidrofóbico': ela reconhece fármacos lipofílicos, quimioterápicos (como doxorrubicina, paclitaxel e vincristina), antivirais e peptídeos estranhos que tenham acabado de se dissolver na folheto interno da bicamada lipídica endotelial. Antes que esses compostos consigam cruzar o citoplasma endotelial e emergir no tecido cerebral, a P-gp hidrolisa ATP e expele mecanicamente o fármaco de volta para o lúmen vascular contra formidáveis gradientes químicos de concentração. Esse mecanismo de vigilância evolutiva constitui um dos maiores entraves na neurofarmacologia contemporânea: ele blinda o encéfalo contra toxinas ambientais, mas simultaneamente impede a quimioterapia eficaz de gliomas e tumores cerebrais malignos."
        ),
        (
            r"Durante a embriogênese precoce dos animais triploblásticos vertebrados, o evento morfogenético crucial da **Gastrulação** reorganiza a blástula esférica em uma gástula tridimensional composta por três folhetos embrionários germinativos primordiais: a **Ectoderme**, a **Mesoderme** e a **Endoderme**. A histologia do corpo humano adulto traça a origem embrionária de cada um dos quatro tecidos fundamentais e de seus órgãos aos três folhetos embrionários. Estabeleça a correlação embrionária exata entre os três folhetos germinativos e os respectivos tecidos e órgãos derivados no organismo adulto, analisando por que a pele humana é um órgão quimérico de dupla origem embrionária (epiderme originada da ectoderme e derme originada da mesoderme).",
            [
                r"A Ectoderme origina o tecido nervoso e a epiderme da pele; a Mesoderme origina os tecidos musculares, conjuntivos, esqueleto, sistema cardiovascular e urogenital; a Endoderme origina o revestimento epitelial dos tratos digestório e respiratório, fígado e pâncreas; a pele é quimérica porque conjuga a epiderme (ectoderme de superfície) e a derme (mesoderme embrionária).",
                "A Endoderme origina o tecido ósseo e a ectoderme origina exclusivamente os glóbulos vermelhos do sangue.",
                "A Mesoderme origina o encéfalo e a medula espinhal enquanto a ectoderme forma o estômago e o intestino.",
                "Todos os órgãos do corpo humano originam-se exclusivamente da ectoderme sem participação de outros folhetos.",
                "A gastrulação transforma as células embrionárias em bactérias unicelulares que colonizam o útero materno."
            ],
            "A",
            r"Derivação ontogenética dos folhetos embrionários primordiais: A gastrulação estabelece os planos corporais fundamentais através da invaginação celular pela linha primitiva: 1) A **Ectoderme** dá origem à ectoderme de superfície (que formará a epiderme cutânea e seus anexos como pelos, unhas, glândulas sudoríparas e sebáceas, além do esmalte dentário, cristalino e epitélio da cavidade nasal e bucal) e ao neuroectoderma (placa e tubo neural, que originam todo o Sistema Nervoso Central — encéfalo e medula espinhal —, neurônios motores e células da glia; e a crista neural, que origina gânglios sensitivos, melanócitos da pele e cartilagens craniofaciais); 2) A **Mesoderme** subdivide-se em paraxial (somitos que formam os ossos da coluna, derme e músculos esqueléticos), intermediária (que origina os rins, ureteres e gônadas do sistema urogenital) e lateral (que forma o tecido muscular liso das vísceras, o músculo estriado cardíaco, os vasos sanguíneos, células do sangue, tecido ósseo dos membros e as membranas serosas como pleura, pericárdio e peritônio); 3) A **Endoderme** sofre pregueamento para formar o tubo digestivo primitivo, originando o revestimento epitelial de revestimento e glandular do trato gastrintestinal (do esôfago ao reto), o revestimento epitelial da traqueia, brônquios e alvéolos do sistema respiratório, a bexiga urinária e o parênquima funcional glandular dos órgãos anexos: o fígado e o pâncreas.",
            r"A natureza quimérica tecidual da Pele Humana: A pele exemplifica com magnitude didática como tecidos fundamentais de linhagens ontogenéticas completamente distintas congregam-se arquitetonicamente para constituir um órgão único e integrado. A camada superficial protetora — a **Epiderme** (epitélio estratificado pavimentoso queratinizado) — deriva diretamente da ectoderme de superfície embrionária que cobria o embrião; nela imigram células de crista neural (melanócitos produtores de pigmento de melanina) e da medula óssea mesodérmica (células de Langerhans imunológicas). Logo abaixo, ancorada pela lâmina basal, a camada espessa e resistente de sustentação — a **Derme** (tecido conjuntivo denso e frouxo, repleto de colágeno, vasos capilares e folículos pilosos) — origina-se do dermatomo (somitos da mesoderme paraxial) e da mesoderme lateral da placa somática. Essa colaboração embriológica quimérica ectoderme-mesoderme é biologicamente orquestrada por cascatas de sinalização parácrina recíproca (vias Wnt, Sonic Hedgehog e FGF), sem a qual a morfogênese dos folículos pilosos e o estratificação córnea da pele humana entrariam em colapso congênito."
        ),
        (
            r"A especialização funcional de células eucariontes durante a diferenciação celular reside no controle epigenético fino da cromatina, e sua reversibilidade foi desvendada por John Gurdon e Shinya Yamanaka (Prêmio Nobel de Fisiologia ou Medicina de 2012). Células somáticas adultas diferenciadas e terminalmente restritas (como fibroblastos cutâneos maduros) mantêm seu repertório genético intacto, mas silenciam os genes de pluripotência através da hipermetilação de ilhas CpG de DNA mediada por DNA metiltransferases ($\text{DNMTs}$) e da condensação da heterocromatina via trimetilação da lisina 27 da histona H3 ($\text{H3K27me3}$) catalisada pelo complexo repressivo Polycomb 2 ($\text{PRC2}$). Yamanaka demonstrou que a superexpressão retroviral forçada de apenas quatro fatores de transcrição específicos — os **Fatores de Yamanaka** (**Oct4**, **Sox2**, **Klf4** e **c-Myc** / OSKM) — é suficiente para reprogramar fibroblastos adultos em **Células-Tronco Pluripotentes Induzidas** (iPSCs), morfologicamente e funcionalmente indistinguíveis de células-tronco embrionárias. Explique como os fatores pioneiros Oct4 e Sox2 atuam na abertura de regiões fechadas de cromatina e por que o remodelamento epigenético da conformação bivalente de histonas ($\text{H3K4me3}$ ativadora acoplada à $\text{H3K27me3}$ repressora) nos promotores de genes desenvolvimentais confere às células-tronco a capacidade de se diferenciar em qualquer linhagem celular dos três folhetos germinativos.",
            [
                r"Oct4 e Sox2 atuam como fatores de transcrição pioneiros invadindo a heterocromatina condensada e recrutando complexos remodeladores de cromatina que removem marcas repressivas e metilações de DNA; o estado de bivalência da cromatina (coexistência da marca ativadora H3K4me3 e repressora H3K27me3) mantém genes de desenvolvimento em estado silencioso mas 'pronto para ativação rápida', permitindo a diferenciação em qualquer um dos três folhetos embrionários.",
                "Os fatores de Yamanaka funcionam dissolvendo o DNA em cinzas inorgânicas sem genes.",
                "A reprogramação celular transforma fibroblastos humanos em células bacterianas sem núcleo.",
                "O fator c-Myc destrói todas as mitocôndrias da célula induzindo a morte celular por dessecação.",
                "A bivalência da cromatina é um defeito genético incurável provocado por consumo de gorduras trans."
            ],
            "A",
            r"Ação dos fatores de transcrição pioneiros e desrepressão da heterocromatina: A imensa maioria dos fatores de transcrição canônicos só consegue reconhecer e se ligar a seus motivos de DNA alvos quando a fita dupla encontra-se em conformação aberta de eucromatina acessível. Em contraste, os fatores de transcrição centrais **Oct4** (POU5F1) e **Sox2** possuem a extraordinária capacidade biofísica de atuar como *Fatores de Transcrição Pioneiros*: seus domínios de ligação ao DNA penetram na cromatina condensada e inacessível e ancoram-se em seus sítios cognatos mesmo quando o DNA está enrolado sobre o octâmero de histonas nucleossomal. Uma vez ancorados, Oct4 e Sox2 funcionam como uma âncora mecanoquímica que recruta complexos remodeladores de cromatina dependentes de ATP (como o complexo SWI/SNF e acetiltransferases de histonas p300/CBP) e enzimas demetilases (como TET1/2 e KDM6A/B). Esses complexos acetilam histonas, removem grupos metila de citosinas ($\text{5mC} \rightarrow \text{5hmC}$) e descompactam as alças de heterocromatina: promotores endógenos de pluripotência (como *Nanog*, *Lin28* e os próprios loci *Oct4* e *Sox2*) são desenfaixados, ativando circuitos autoregulatórios de feedback positivo que sustentam o estado pluripotente indefinidamente.",
            r"O conceito de 'Bivalência da Cromatina' e a plasticidade desenvolvimental: Em células-tronco pluripotentes embrionárias ou iPSCs, os promotores de centenas de genes reguladores mestres de diferenciação de tecidos específicos (como genes homeobox *Hox*, *Pax6* neural, *MyoD* muscular e *Gata4* cardíaco) exibem uma assinatura epigenética paradoxal e fascinante denominada **Domínios de Cromatina Bivalente** (descoberta por Bradley Bernstein). Nesses promotores coexistem espacialmente duas marcas pós-traducionais de histonas diametralmente opostas: a marca *H3K4me3* (trimetilação ativadora da lisina 4 da histona H3, depositada pelo complexo Trithorax/MLL) e a marca *H3K27me3* (trimetilação repressora da lisina 27, depositada pelo complexo Polycomb PRC2). Essa conformação bivalente mantém esses genes em estado de 'pausa transcricional poética': a enzima RNA polimerase II encontra-se atracada no promotor mas não elonga; o gene permanece rigorosamente silenciado no estado pluripotente indiferenciado, porém mantido em alerta de prontidão máxima sem sofrer o bloqueio irreversível por heterocromatinização profunda de DNA. Quando a célula recebe um sinal indutor embrionário externo (como BMP, Wnt ou ácido retinoico), uma das marcas é rapidamente apagada de forma unilateral: se a marca repressora for removida, o gene desenvolvimental dispara sua transcrição em minutos; se a marca ativadora for removida, o locus é permanentemente heterocromatinizado. Essa plasticidade epigenética bivalente é o motor molecular que confere a essas células a capacidade totipotente de orquestrar a formação de todos os tecidos e órgãos que compõem o organismo adulto."
        ),
        (
            r"A hemodinâmica cardiovascular governa o fluxo de sangue no sistema circulatório integrando conceitos de hidrodinâmica e reologia tecidual. Em tubos rígidos cilíndricos com fluxo laminar uniforme, o fluxo volumétrico ($Q$) obedece à clássica **Equação de Hagen-Poiseuille**: $Q = \frac{\Delta P \cdot \pi \cdot r^4}{8 \cdot \eta \cdot L}$, onde $\Delta P$ é o gradiente pressórico arteriovenoso, $r$ é o raio interno do vaso, $\eta$ é a viscosidade dinâmica do sangue e $L$ é o comprimento do circuito vascular. A Resistência Vascular Periférica total ($\text{RVP}$) é deduzida diretamente como $\text{RVP} = \frac{\Delta P}{Q} = \frac{8 \cdot \eta \cdot L}{\pi \cdot r^4}$, demonstrando uma dependência extrema da **quarta potência do raio** ($r^4$). Sabendo que as **arteríolas** são os vasos de resistência primários do organismo humano: calcule o efeito percentual sobre a resistência vascular se a contração da musculatura lisa arteriolar sob estimulação simpática adrenérgica reduzir o raio interno de uma arteríola em apenas $20\%$ ($r = 0{,}80 r_0$) mantendo o comprimento e a viscosidade constantes, e explique a anomalia reológica da microcirculação conhecida como **Efeito Fåhræus-Lindqvist**.",
            [
                r"Uma redução de 20% no raio eleva a resistência vascular arteriolar em cerca de 144% (R = 2,44 R0); já o Efeito Fahraeus-Lindqvist consiste na diminuição anômala da viscosidade aparente do sangue em capilares com diâmetros inferiores a 300 micrômetros, provocada pela migração axial das hemácias para o centro do vaso ladeadas por uma camada periférica de plasma livre de células que atua como lubrificante hidrodinâmico.",
                "A redução de 20% no raio diminui a resistência pela metade facilitando o retorno venoso para os pulmões.",
                "A resistência arteriolar independe do raio do vaso de acordo com o princípio de conservação de momento linear.",
                "O efeito Fahraeus-Lindqvist faz com que o sangue congele a zero grau nos capilares musculares periféricos.",
                "A contração arteriolar reduz a pressão arterial para zero paralisando o coração em sístole diastólica."
            ],
            "A",
            r"Cálculo estequiométrico da dependência de $r^4$ na Resistência Vascular: Pela dedução da Equação de Poiseuille: $\text{RVP} \propto \frac{1}{r^4}$. Seja $R_0 = \frac{k}{r_0^4}$ a resistência vascular basal. Com uma vasoconstrição de $20\%$, o novo raio luminal interno passa a ser $r_1 = 0{,}80 \cdot r_0$. Elevando o novo raio à quarta potência: $r_1^4 = (0{,}80)^4 \cdot r_0^4 = (0{,}64)^2 \cdot r_0^4 = 0{,}4096 \cdot r_0^4$. A nova resistência vascular $R_1$ será: $R_1 = \frac{k}{r_1^4} = \frac{k}{0{,}4096 \cdot r_0^4} = \frac{1}{0{,}4096} R_0 \approx 2{,}4414 \cdot R_0$. Esse resultado biofísico é estarrecedor: uma redução modesta e sutil de meros $20\%$ no calibre de um vaso eleva sua resistência mecânica ao escoamento em **$144{,}1\%$** (mais de duas vezes e meia a resistência basal). Essa extraordinária sensibilidade da lei da quarta potência explica por que as arteríolas — cujas paredes abrigam densas camadas concêntricas de musculatura lisa governadas pelo tônus simpático e óxido nítrico endotelial — funcionam como os 'torneirões' centrais que controlam a pressão arterial sistêmica e a distribuição do débito cardíaco entre os órgãos corporais.",
            r"O Efeito Fåhræus-Lindqvist e a reologia microvascular: O sangue não é um fluido homogêneo newtoniano ideal, mas uma suspensão concentrada de elementos figurados (hematócrito de $\sim 45\%$) em plasma viscoso. Pela teoria clássica, vasos estreitos deveriam apresentar atrito e viscosidade crescentes. Contudo, Robin Fåhræus e Torsten Lindqvist demonstraram experimentalmente um fenômeno contraintuitivo: conforme o sangue entra em microvasos com diâmetro interno inferior a $300\text{ }\mu\text{m}$ (especialmente na faixa de $8\text{ a } 50\text{ }\mu\text{m}$ dos capilares e arteríolas terminais), a *viscosidade aparente do sangue decresce progressivamente*, atingindo um valor mínimo em capilares de calibre próximo ao das próprias hemácias ($\sim 7\text{ a } 8\text{ }\mu\text{m}$). A explicação biofísica reside na *Migração Axial das Hemácias*: sob forças hidrodinâmicas de cisalhamento centrípetas, os eritrócitos flexíveis e deformáveis são empurrados para o centro do vaso (eixo de maior velocidade do fluxo laminar), alinhando-se em fileira unifilar. Junto à parede endotelial endotelial forma-se uma camada periférica contínua composta puramente por plasma livre de células (*Camada Marginal de Plasma*). Como o plasma possui uma viscosidade muito menor do que o sangue total com células, ele atua como uma 'capa lubrificante líquida' que reduz a tensão de atrito cisalhante contra as paredes do vaso, permitindo que o coração bombeie sangue através de milhares de quilômetros de capilares microscópicos nos tecidos com um custo bioenergético incrivelmente baixo."
        ),
        (
            r"A estabilidade mecânica dos alvéolos pulmonares e a prevenção do colapso respiratório no nível do órgão apoiam-se na biofísica da interface ar-líquido governada pela **Lei de Laplace para Esferas Ocas**: $P = \frac{2\gamma}{r}$, onde $P$ é a pressão de colapso retrógrada gerada pela tensão superficial voltada para o centro da esfera, $\gamma$ é o coeficiente de tensão superficial da película líquida e $r$ é o raio do alvéolo esférico. Se a película de revestimento alveolar fosse composta puramente por água ou fluido seroso inalterado ($\gamma \approx 72\text{ mN/m}$): como os alvéolos pulmonares possuem raios desiguais ($r_{\text{pequeno}} \approx 50\text{ }\mu\text{m}$ versus $r_{\text{grande}} \approx 150\text{ }\mu\text{m}$), a pressão interna no alvéolo menor ($P_1 = \frac{2\gamma}{r_1}$) seria três vezes superior à do maior ($P_2 = \frac{2\gamma}{r_2}$), forçando o ar do menor a esvaziar-se no maior e colapsando os pequenos alvéolos em atelectasia maciça. Qual é a composição lipoproteica do **Surfactante Pulmonar** sintetizado e secretado pelos **Pneumócitos tipo II** (com destaque para o fosfolipídio anfipático dipalmitoilfosfatidilcolina, $\text{DPPC}$), e como a compactação dinâmica dessas moléculas na expiração reduz $\gamma$ a quase zero nos alvéolos menores, estabilizando as pressões e prevenindo a Síndrome do Desconforto Respiratório Agudo (SDRA)?",
            [
                r"O surfactante pulmonar é composto por cerca de 90% de lipídios (com 50% de DPPC) e 10% de proteínas específicas (SP-A, SP-B, SP-C e SP-D); as moléculas de DPPC inserem suas cabeças polares na água e caudas hidrofóbicas no ar rompendo as pontes de hidrogênio; na expiração, conforme o alvéolo encolhe, as moléculas de DPPC compactam-se e reduzem a tensão superficial gama proporcionalmente ao raio r, igualando as pressões P = 2*gama/r entre alvéolos de tamanhos diferentes e impedindo o colapso atelectásico.",
                "O surfactante é uma camada de cera rígida que impede os alvéolos de realizarem trocas gasosas no ar.",
                "A lei de Laplace estabelece que os alvéolos menores devem explodir durante o repouso noturno.",
                "O colapso alveolar é prevenido por ossos microscópicos de sustentação presentes no interior dos pulmões.",
                "A DPPC quebra as moléculas de oxigênio em nitrogênio molecular reduzindo a pressão pulmonar para zero."
            ],
            "A",
            r"A física da instabilidade de Laplace e a paradoxal tendência ao colapso alveolar: Em um modelo simplificado onde múltiplos alvéolos de diâmetros distintos comunicam-se em paralelo através de ductos alveolares comuns: pela Lei de Laplace ($P = \frac{2\gamma}{r}$), se a tensão superficial $\gamma$ fosse constante e invariável em toda a superfície úmida pulmonar (como na água líquida pura), o alvéolo com raio menor ($r = 50\text{ }\mu\text{m}$) desenvolveria uma pressão transmembrana interna muito mais alta do que o alvéolo de raio maior ($r = 150\text{ }\mu\text{m}$): $P_{\text{pequeno}} = \frac{2 \times 72 \times 10^{-3}\text{ N/m}}{50 \times 10^{-6}\text{ m}} = 2.880\text{ Pa}$ ($\approx 21{,}6\text{ mmHg}$), enquanto $P_{\text{grande}} = \frac{2 \times 72 \times 10^{-3}\text{ N/m}}{150 \times 10^{-6}\text{ m}} = 960\text{ Pa}$ ($\approx 7{,}2\text{ mmHg}$). Pelo gradiente barométrico gerado, o ar fluiria espontaneamente do alvéolo menor (alta pressão) para o alvéolo maior (baixa pressão). O alvéolo pequeno colapsaria completamente (*atelectasia*), enquanto o maior hiperinsuflaria. Ao fim de poucas respirações, milhões de alvéolos estariam colapsados e o trabalho elástico de insuflação pulmonar tornaria-se biologicamente insustentável.",
            r"O papel tensoativo da DPPC e a regulação dinâmica da histerese alveolar: Para anular esse colapso catastrófico, os **Pneumócitos tipo II** sintetizam nos corpos lamelares e exocitam no fluido alveolar o **Surfactante Pulmonar**. Esse complexo macromolecular é composto por aproximadamente $90\%$ de lipídios e $10\%$ de apoproteínas surfactantes exclusivas ($\text{SP-A}$, $\text{SP-B}$, $\text{SP-C}$ e $\text{SP-D}$). O componente funcional chave é a **Dipalmitoilfosfatidilcolina** ($\text{DPPC}$), um fosfolipídio anfipático cujas duas caudas de ácidos graxos palmitoil são totalmente saturadas e hidrofóbicas e sua cabeça fosforilcolina é polar. As moléculas de DPPC orientam-se espontaneamente na interface ar-líquido: as cabeças polares mergulham na camada aquosa superficial e as caudas apolares projetam-se perpendicularmente para o ar alveolar. As fortes forças de repulsão intermolecular entre as moléculas de DPPC interpõem-se entre as moléculas de água líquida, quebrando a rede de pontes de hidrogênio e despencando a tensão superficial de $72\text{ mN/m}$ para cerca de $25\text{ mN/m}$ no pulmão expandido. Mais espetacularmente, na expiração: conforme o alvéolo encolhe, sua área de superfície diminui; as moléculas de DPPC empacotam-se e compactam-se na interface com altíssima densidade molecular, reduzindo a tensão superficial $\gamma$ a valores inacreditavelmente baixos — **próximos de zero** ($\gamma \approx 1-2\text{ mN/m}$) no alvéolo de menor raio. Como $\gamma$ despenca proporcionalmente à redução de $r$, a razão $\frac{2\gamma}{r}$ permanece constante e equalizada em alvéolos de quaisquer diâmetros: a pressão de Laplace é igualada entre eles, estabilizando o parênquima pulmonar e prevenindo o colapso expiratório. Na prematuridade extrema onde pneumócitos tipo II ainda não amadureceram, a ausência de surfactante provoca a *Síndrome da Angústia Respiratória Neonatal*, exigindo instilação de surfactante exógeno e ventilação com pressão positiva."
        ),
        (
            r"A integridade tecidual do órgão intestino delgado depende da barreira epitelial e da homeostase imune da mucosa. Na **Doença Celíaca** — uma enteropatia inflamatória autoimune mediada por linfócitos que acomete indivíduos geneticamente predispostos portadores dos alelos de antígenos leucocitários humanos **HLA-DQ2** ou **HLA-DQ8** —, a ingestão de **Glúten** (especificamente peptídeos da proteína $\alpha$-gliadina resistente à digestão gástrica) desencadeia a desestruturação histológica profunda da arquitetura do órgão. Explique como a enzima tecidual **Transglutaminase Tecidual** ($\text{tTG}-2$) desamida a gliadina gerando epitopos de altíssima afinidade pelas fendas do HLA-DQ2/8 e descreva as alterações patognomônicas observadas na biópsia histológica da mucosa duodenal pela Classificação de Marsh (atrofia das vilosidades intestinais, hiperplasia de criptas e infiltração de linfócitos intraepiteliais), fundamentando por que a perda da área absortiva luminal causa diarreia crônica osmótica, esteatorreia e síndrome de má absorção generalizada.",
            [
                r"A tTG-2 desamida resíduos de glutamina da gliadina em ácido glutâmico carregado negativamente, conferindo afinidade extrema pelo sulco positivo de HLA-DQ2/8; isso ativa linfócitos T CD4+ e CD8+ citotóxicos que destroem os enterócitos, provocando o padrão histológico de Marsh: atrofia e apagamento das vilosidades intestinais, hiperplasia das criptas e infiltração maciça de linfócitos, colapsando a área de superfície absortiva e causando má absorção de gorduras, ferro, cálcio e vitaminas.",
                "A transglutaminase tecidual transforma o glúten em pedras de calcário que perfuram o intestino grosso.",
                "A doença celíaca é uma infecção bacteriana aguda transmitida por picadas de mosquitos de água doce.",
                "Os alelos HLA-DQ2 e HLA-DQ8 atuam acelerando a digestão intestinal curando a diarreia em minutos.",
                "A atrofia de vilosidades intestinais aumenta a absorção de nutrientes em dez vezes gerando obesidade súbita."
            ],
            "A",
            r"Desamidação pela Transglutaminase Tecidual e apresentação antigênica por HLA-DQ2/8: A gliadina é rica nos aminoácidos prolina e glutamina, conferindo conformação rígida resistente às endopeptidases do estômago e pâncreas: fragmentos intactos de 33 aminoácidos (como o peptídeo 33-mer) alcançam o lúmen duodenal. Em indivíduos celíacos, esses peptídeos estimulam a liberação de zonulina, que afrouxa as junções de oclusão epiteliais e permite a passagem da gliadina para a lâmina própria conjuntiva. Na lâmina própria, a enzima tecidual **Transglutaminase Tecidual 2** ($\text{tTG}-2$) atua cataliticamente: ela desamida resíduos específicos de glutamina neutra transformando-os em ácido glutâmico carregado negativamente. Essa carga negativa pontual encaixa-se com complementaridade eletrostática perfeita nos bolsões básicos carregados positivamente das fendas das moléculas de apresentação antigênica **HLA-DQ2** ou **HLA-DQ8** em células apresentadoras de antígenos (dendríticas e macrófagos). Essa ligação ultraconforme deflagra a ativação vigorosa de linfócitos T auxiliares ($\text{CD4}^+$), que secretam interferon-gama ($\text{IFN}-\gamma$) e interleucina-21 ($\text{IL}-21$).",
            r"A destruição citoarquitetônica de Marsh e a Síndrome de Má Absorção: A tempestade de citocinas inflamatórias reprograma os linfócitos intraepiteliais ($\text{CD8}^+$ e células NK) em linfócitos citotóxicos que reconhecem receptores de estresse epitelial ($\text{MICA/MICB}$) nos enterócitos. Dispara-se a morte apoptótica em massa dos enterócitos da camada vilosa. A análise histopatológica pela escala de *Marsh-Oberhuber* revela as marcas da doença celíaca ativa: 1) Infiltração linfocítica intraepitelial densa ($> 25\text{ IELs}$ por 100 enterócitos); 2) **Hiperplasia de Criptas de Lieberkühn** (resposta proliferativa compensatória frenética com mitoses aceleradas para substituir as células perdidas); 3) **Atrofia e Achatamento Completo das Vilosidades Intestinais** (as dobras e projeções digitiformes vilosas desaparecem, transformando a mucosa em um tapete plano e desnudado). Em condições normais, as vilosidades e microvilosidades do bordo em escova expandem a área superficial útil de absorção do intestino delgado para mais de $250\text{ m}^2$ (o tamanho de uma quadra de tênis). Com o apagamento das vilosidades na doença celíaca, a área absortiva despenca em mais de $90\%$: dissacarídeos e triglicerídeos não são digeridos nem absorvidos, permanecendo no lúmen onde exercem pressão osmótica e são fermentados pela microbiota colônica (diarreia osmótica aquosa e meteorismo); a gordura fecal não clivada é expelida em fezes brilhantes e fétidas (*esteatorreia*); e o paciente entra em caquexia por má absorção generalizada de ferro (anemia ferropriva refratária), cálcio e vitamina D (osteopenia/osteoporose precoce) e ácido fólico."
        ),
        (
            r"A regulação sistêmica integrada da pressão arterial e do volume hídrico corporal no nível de sistemas de órgãos (integrando os Rins, Fígado, Pulmões, Coração e Glândulas Adrenais) apoia-se no **Sistema Renina-Angiotensina-Aldosterona** (SRAA). Quando a pressão de perfusão na arteríola aferente renal cai (por desidratação ou hemorragia), as células mioepiteliais do aparelho justaglomerular secretam a enzima proteolítica **Renina** na corrente circulatória. A renina cliva o decapeptídeo **Angiotensina I** a partir do **Angiotensinogênio** (sintetizado constitutivamente pelo fígado). Em seguida, ao fluir pela microcirculação endotelial pulmonar, a Angiotensina I é clivada pela **Enzima Conversora de Angiotensina** (ECA) no octapeptídeo biologicamente ativo **Angiotensina II**. Detalhe os três mecanismos fisiológicos primordiais pelos quais a Angiotensina II restaura com rapidez a pressão arterial média sistêmica (ação direta sobre receptores $AT_1$ da musculatura lisa vascular, estímulo à secreção de **Aldosterona** pela zona glomerulosa do córtex adrenal e estimulo central à sede e liberação de **Vasopressina/ADH** pela neuroipófise).",
            [
                r"A Angiotensina II liga-se a receptores AT1 promovendo vasoconstrição arteriolar sistêmica potente (elevando a RVP); estimula a zona glomerulosa adrenal a secretar Aldosterona (que aumenta a reabsorção de Na+ e água nos túbulos coletores renais via canais ENaC); e atua no hipotálamo disparando a sede e a liberação de Vasopressina/ADH que insere aquaporinas-2 renais concentrando a urina e recuperando a volemia.",
                "A renina é um hormônio que destrói o fígado e pulmões provocando desmaios em menos de dez minutos.",
                "A angiotensina II atua diminuindo a pressão arterial para zero para impedir que o sangue circule.",
                "A aldosterona atua forçando os rins a eliminarem toda a água do corpo provocando dessecação instantânea.",
                "O sistema SRAA funciona exclusivamente em peixes marinhos não existindo em mamíferos terrestres."
            ],
            "A",
            r"Cascata enzimática multiorgânica do Sistema Renina-Angiotensina: O SRAA é o modelo por excelência da cooperação sistêmica entre múltiplos órgãos vitais. O estímulo primário é a queda da pressão de perfusão renal detectada por barorreceptores na arteríola aferente ou a queda de sódio na mácula densa: as células granulares do aparelho justaglomerular renal secretam a aspartil protease *Renina*. A renina atua enzimaticamente sobre o substrato circulante *Angiotensinogênio* (uma glicoproteína de 452 aminoácidos produzida pelo parênquima hepático), clivando a ligação covalente Leu10-Val11 e liberando o decapeptídeo inativo *Angiotensina I* ($\text{Ang I}$). Conforme a Ang I percorre o leito vascular capilar pulmonar, a enzima transmembrana ectoenzimática de superfície endotelial *Enzima Conversora de Angiotensina* ($\text{ECA}$ / CD143) cliva os dois aminoácidos terminais His-Leu, gerando o octapeptídeo altamente potente **Angiotensina II** ($\text{Ang II}$).",
            r"Mecanismos integrados de restauração hemodinâmica: A Angiotensina II atua em múltiplos órgãos-alvo ligando-se a receptores acoplados à proteína $\text{G}_q/\text{G}_{11}$ denominados **Receptores $\text{AT}_1$**: 1) *Vasculatura Sistêmica (Ação Rápida em Segundos):* A ligação nos receptores $\text{AT}_1$ das células musculares lisas arteriolares ativa a fosfolipase C ($\text{PLC}\beta$), gerando $\text{IP}_3$ e liberando cálcio intracelular. Ocorre vasoconstrição arteriolar generalizada vigorosa (a Ang II é cerca de 40 vezes mais potente que a noradrenalina): a Resistência Vascular Periférica ($\text{RVP}$) dispara, elevando a Pressão Arterial Média instantaneamente ($\text{PA} = \text{DC} \times \text{RVP}$); 2) *Córtex Adrenal (Ação Hormonal Sustentada):* A Ang II estimula a síntese e secreção de **Aldosterona** pelas células da zona glomerulosa do córtex da glândula adrenal. A aldosterona difunde-se até as células principais do túbulo contorcido distal e ducto coletor renal, ativando receptores mineralocorticoides nucleares que aumentam a síntese e inserção na membrana apical de canais epiteliais de sódio ($\text{ENaC}$) e bombas $\text{Na}^+/\text{K}^+\text{ ATPase}$ basolaterais. O rim reabsorve ativamente sódio do lúmen urinário para o sangue, seguido passivamente de água por osmose, enquanto secreta íons potássio ($\text{K}^+$) e prótons ($\text{H}^+$); 3) *Sistema Nervoso Central e Neuroipófise:* A Ang II ultrapassa órgãos circunventriculares encefálicos (como o órgão subfornicial e o órgão vasculoso da lâmina terminal) e ativa o centro hipotalâmico da sede (induzindo ingestão compulsiva de água) e estimula a secreção do **Hormônio Antidiurético** ($\text{ADH}$ / Vasopressina) pela hipófise posterior. O ADH recruta vesículas de aquaporina-2 para a membrana luminal dos ductos coletores renais, promovendo reabsorção maciça de água livre. A expansão do volume plasmático (volemia) e a vasoconstrição arteriolar restauram com perfeição o débito cardíaco e a pressão arterial sistólica e diastólica."
        ),
        (
            r"O transporte de água e sais minerais no nível de órgão vegetal das raízes até as copas de árvores gigantescas (como as sequoias da Califórnia, que ultrapassam $100\text{ metros}$ de altura) é explicado pela **Teoria da Coesão-Tensão de Dixon-Joly**. Sabendo que a pressão barométrica atmosférica normal ao nível do mar ($1\text{ atm} \approx 101{,}3\text{ kPa}$) só consegue sustentar uma coluna estática de água de no máximo $10{,}33\text{ metros}$ de altura (pelo experimento histórico de Torricelli), a subida da seiva bruta xilemática não pode ser impulsionada por bombeamento positivo da pressão de raiz. A teoria de Dixon-Joly demonstra que a força motriz resulta de uma colossal **tensão hidrostática negativa** gerada pela **transpiração foliar** nos estômatos, que puxa a coluna de água sob tração física contínua. Descreva o conceito termodinâmico de **Potencial Hídrico** ($\Psi_w = \Psi_s + \Psi_p$) ao longo do eixo solo-planta-atmosfera e explique por que a extraordinária força de **Coesão** (pontes de hidrogênio entre moléculas de água vizinhas) e **Adesão** (atração às paredes celulósicas e lignificadas dos vasos do xilema) impede o rompimento da coluna de água e a formação de bolhas de gás letais denominadas **Cavitação e Embolia Xilemática**.",
            [
                r"A evaporação da água nos estômatos cria uma pressão hidrostática fortemente negativa (tensões de até -3 MPa nas folhas) em relação ao solo (-0,1 MPa), estabelecendo um gradiente decrescente espontâneo de potencial hídrico; a coluna de água mantém-se contínua sob tração mecânica extrema graças à coesão das pontes de hidrogênio e à adesão à celulose/lignina, que suportam tensões de ruptura evitando a cavitação e embolia.",
                "A seiva bruta sobe porque as árvores possuem corações mecânicos no tronco que pulsam água pura.",
                "O transporte ocorre por fervura vulcânica nas raízes que transforma a água em vapor sob alta pressão.",
                "A coesão da água independe de pontes de hidrogênio sendo um fenômeno de magnetismo atômico de ferro.",
                "A embolia xilemática é uma doença infecciosa causada por fungos que comem a clorofila dos frutos."
            ],
            "A",
            r"O Gradiente Decrescente de Potencial Hídrico ($\Delta \Psi_w$) no Contínuo Solo-Planta-Atmosfera (SPAC): A água líquida move-se espontaneamente de regiões com maior potencial hídrico (menos negativo, mais próximo de zero) para regiões com menor potencial hídrico (mais negativo), em conformidade com o segundo princípio da termodinâmica. O potencial hídrico é definido por $\Psi_w = \Psi_s + \Psi_p$, onde $\Psi_s$ é o potencial osmótico de solutos (sempre negativo em soluções) e $\Psi_p$ é o potencial hidrostático de pressão (positivo sob turgor, negativo sob tensão/sucção). Em um solo úmido bem drenado, o potencial hídrico situa-se em torno de $\Psi_{\text{solo}} \approx -0{,}1\text{ a } -0{,}3\text{ MPa}$. Na raiz, a captação de minerais confere $\Psi_{\text{raiz}} \approx -0{,}5\text{ MPa}$. No xilema do tronco, o atrito e a gravidade geram $\Psi_{\text{tronco}} \approx -1{,}2\text{ MPa}$. Nas folhas expostas ao sol, a evaporação de água líquida dos meniscos formados nas paredes celulares do parênquima lacunoso para as câmaras subestomáticas gera raios de curvatura microscópicos diminutos: a tensão superficial da água cria um potencial hidrostático de tensão imensamente negativo, fazendo o potencial foliar despencar para $\Psi_{\text{folha}} \approx -2{,}0\text{ a } -3{,}0\text{ MPa}$. Pior: na atmosfera externa com umidade relativa de $50\%$, o potencial hídrico do ar atinge brutais $\Psi_{\text{ar}} \approx -100\text{ MPa}$. Esse gigantesco gradiente físico contínuo puxa a água de forma puramente passiva ao longo de todo o organismo vegetal sem gasto direto de ATP.",
            r"Biofísica da Coesão molecular e a barreira contra Cavitação e Embolia: Puxar um fluido líquido sob tensão mecânica negativa de dezenas de atmosferas ($\Psi_p < -2\text{ MPa} \approx -20\text{ atm}$) impõe um desafio biofísico formidável: líquidos sob tensão encontram-se em estado metaestável e tendem espontaneamente a fraturar e ferver em bolhas de vapor (*Cavitação*). A coluna ininterrupta de seiva xilemática só consegue suportar essas tensões monumentais devido a duas propriedades físico-químicas extraordinárias da água líquida: 1) A **Coesão Intermolecular**: cada molécula dipolar de $\text{H}_2\text{O}$ estabelece até quatro pontes de hidrogênio cooperativas com suas vizinhas, conferindo à coluna d'água uma 'resistência mecânica à tração' teórica superior a $30\text{ MPa}$ (comparável à resistência de um cabo fino de aço de mesmo diâmetro); 2) A **Adesão**: as cabeças polares da água interagem fortemente com os grupos hidroxila da celulose e anéis fenólicos da lignina que revestem internamente os vasos condutores do xilema, estabilizando as paredes contra colapso elástico centrípeto. Caso o vegetal enfrente seca extrema prolongada ou congelamento severo, a tensão negativa excessiva pode aspirar bolhas de ar através dos poros microscópicos das pontuações areoladas (*air-seeding*): o vaso sofre *Cavitação*, e a expansão da bolha de ar bloqueia o fluxo de água (*Embolia Xilemática*). Os vegetais contornam esse problema compartimentando os vasos com membranas de pontuação dotadas de toro espessado que colapsam lateralmente selando o canal embolizado, impedindo a propagação da bolha gasosa aos vasos condutores adjacentes."
        ),
        (
            r"O transporte e distribuição de nutrientes orgânicos fotossintetizados (seiva elaborada rica em sacarose e aminoácidos) através do tecido condutor **Floema** em vegetais vasculares é governado pela célebre **Hipótese do Fluxo em Massa por Pressão** formulada pelo fisiologista Ernst Münch em 1930. O transporte ocorre dos **Órgãos Fonte** (como as folhas maduras fotossintetizantes) para os **Órgãos Dreno** (como raízes, frutos em crescimento, tubérculos e meristemas apicais). No órgão fonte, a sacarose é carreada ativamente para o interior dos complexos células companheiras-elementos de tubos crivados através de simporte $\text{H}^+/\text{sacarose}$ dependente de próton-ATPases. Explique a cascata osmótica e biofísica decorrente desse acúmulo de sacarose na fonte e do seu descarregamento no dreno, detalhando como o gradiente de **Pressão de Turgor Hidrostática** ($\Delta \Psi_p$) aciona o fluxo em massa unidirecional contínuo de fluido através dos crivos das placas crivadas.",
            [
                r"O carregamento ativo de sacarose na fonte reduz drasticamente o potencial osmótico no tubo crivado atraindo água do xilema adjacente por osmose, o que gera altíssima pressão hidrostática de turgor; no dreno, a sacarose é descarregada ativamente e o potencial sobe, forçando a água a sair de volta para o xilema com queda da pressão; essa diferença de pressão hidrostática (alta na fonte / baixa no dreno) empurra mecanicamente a seiva por fluxo em massa através das placas crivadas.",
                "O fluxo floemático ocorre por gravidade e os açúcares caem passivamente das folhas até a raiz sem água.",
                "A hipótese de Münch afirma que o floema queima a glicose transformando a seiva elaborada em gás carbônico.",
                "O tubo crivado é composto por células mortas sem citoplasma por onde a sacarose viaja como poeira seca.",
                "As placas crivadas fecham-se na presença de sacarose impedindo o transporte de fotoassimilados na planta."
            ],
            "A",
            r"O circuito biofísico osmótico de Münch no Órgão Fonte: No mesofilo das folhas maduras (*Fonte*), o Ciclo de Calvin e a síntese citosólica produzem grandes concentrações de dissacarídeo sacarose. Essa sacarose é transportada ativamente para o interior dos elementos de tubos crivados e células companheiras do floema menor via cotransportadores simporte transmembranares $\text{SUC2/SUT1}$ ($\text{Sacarose-H}^+$), alimentados por bombas $\text{H}^+\text{-ATPase}$ que gastam ATP (*Carregamento do Floema*). Esse acúmulo intracelular massivo de sacarose (atingindo concentrações molares de $0{,}8\text{ a } 1{,}5\text{ mol/L}$) faz o potencial osmótico despencar para valores fortemente negativos ($\Psi_s \approx -2{,}5\text{ a } -3{,}0\text{ MPa}$). Como os vasos do xilema correm paralelamente a poucos micrômetros de distância no feixe vascular, estabelece-se um vigoroso gradiente de potencial hídrico transmembrana: água pura migra rapidamente do xilema para o interior do tubo crivado por osmose através de aquaporinas. Como os elementos de tubo crivado são delimitados por paredes celulares rígidas: esse influxo hídrico osmótico gera uma gigantesca **Pressão Hidrostática de Turgor** positiva ($\Psi_p \approx +1{,}5\text{ a } +2{,}0\text{ MPa}$) no interior do lúmen crivado da fonte.",
            r"O descarregamento no Dreno e a propulsão hidrodinâmica do Fluxo em Massa: Simultaneamente, nos órgãos consumidores e de reserva (*Drenos*, como ápices radiculares e frutos em maturação), a sacarose é continuamente consumida pela respiração mitocondrial para gerar ATP ou convertida enzimaticamente em amido polimérico insolúvel nos amiloplastos. Para tanto, a sacarose é ativamente descarregada do tubo crivado para as células parenquimatosas vizinhas via transporte ativo ou difusão simplástica (*Descarregamento do Floema*). Com a saída do soluto, o potencial osmótico luminal eleva-se (torna-se menos negativo, $\Psi_s \approx -0{,}5\text{ MPa}$): a água deixa o tubo crivado e retorna para o xilema por osmose. Consequentemente, a pressão hidrostática no dreno despenca para patamares baixíssimos ($\Psi_p \approx +0{,}2\text{ a } +0{,}4\text{ MPa}$). Estabelece-se, portanto, um gradiente contínuo de pressão hidrostática longitudinal entre a fonte e o dreno: $\Delta \Psi_p = \Psi_{p,\text{fonte}} - \Psi_{p,\text{dreno}} \approx 1{,}5\text{ MPa}$ (mais de $15\text{ atmosferas}$ de pressão diferencial). Essa diferença física de pressão empurra mecanicamente toda a solução aquosa de fotoassimilados por **Fluxo em Massa em Bloco** (*Bulk Flow*) através dos poros hidrofílicos das placas crivadas a velocidades notáveis de $0{,}5\text{ a } 1{,}5\text{ metro por hora}$, abastecendo com açúcares e energia todas as células do vegetal."
        ),
        (
            r"A regulação hormonal da glicemia sanguínea no nível do órgão e sistema exemplifica a homeostase através do controle endócrino bi-hormonal antagônico operado pelas células das **Ilhotas de Langerhans** do pâncreas humano: as células $\alpha$ secretoras do peptídeo hiperglicemiante **Glucagon** e as células $\beta$ secretoras do peptídeo hipoglicemiante **Insulina**. Sob hipoglicemia de jejum ($< 70\text{ mg/dL}$), o glucagon atua primordialmente nos hepatócitos estimulando a degradação do glicogênio (**Glicogenólise**) e a síntese de nova glicose a partir de lactato, glicerol e aminoácidos (**Gliconeogênese**). A transdução intracelular do glucagon ocorre através de receptores acoplados à proteína $\text{G}_s$, que ativam a adenilil ciclase e elevam o $\text{AMPc}$, o qual ativa a **Proteína Quinase A** (PKA). A PKA fosforila e inativa a *Glicogênio Sintase* enquanto fosforila e ativa a enzima *Fosforilase Quinase*, a qual fosforila e converte a *Glicogênio Fosforilase b* inativa na forma ativa *Glicogênio Fosforilase a*. Explique como essa cascata enzimática de amplificação catalítica quebra o glicogênio em glicose-1-fosfato no fígado e diferencie esse mecanismo da rota anabólica disparada pela Insulina após uma refeição hiperglicêmica via receptores de tirosina quinase e ativação da cascata PI3K-Akt nos tecidos muscular e adiposo.",
            [
                r"A PKA ativada pelo glucagon aciona uma cascata em pirâmide de amplificação que converte glicogênio fosforilase em sua forma catalítica a, liberando milhões de moléculas de glicose-1-P no sangue em segundos e inibindo a síntese de glicogênio; em oposição, a insulina liga-se a receptores tirosina quinase autofosforilados que ativam a via PI3K-Akt, promovendo a desfosforilação ativadora da glicogênio sintase e a translocação de vesículas GLUT4 para captar glicose.",
                "O glucagon dissolve os ossos transformando cálcio em glicose sob a ação de bactérias intestinais.",
                "A insulina atua destruindo o pâncreas para impedir que o corpo absorva água após as refeições.",
                "A fosforilação da glicogênio fosforilase impede qualquer liberação de glicose no sangue gerando coma.",
                "O tecido adiposo não responde à insulina porque as células de gordura não possuem receptores hormonais."
            ],
            "A",
            r"A cascata bioquímica em pirâmide do Glucagon e amplificação catalítica na Glicogenólise hepática: Uma única molécula do hormônio peptídico Glucagon ligada a um receptor transmembrana serpentina de 7 domínios acoplado à proteína heterotrimérica $\text{G}_s$ nos hepatócitos é capaz de deflagrar a liberação de mais de **um milhão de moléculas de glicose livre** na corrente sanguínea em poucos segundos, operando o mais espetacular exemplo de *amplificação catalítica em cascata*: 1) Uma molécula de glucagon ativa centenas de subunidades $\text{G}\alpha_s$-GTP; 2) Cada subunidade ativa a enzima transmembrana *Adenilil Ciclase*, sintetizando milhares de moléculas de segundo mensageiro $\text{AMPc}$; 3) Quatro moléculas de $\text{AMPc}$ ligam-se às subunidades regulatórias da *Proteína Quinase A* ($\text{PKA}$), liberando duas subunidades catalíticas ativas; 4) Cada PKA fosforila centenas de moléculas da enzima *Fosforilase Quinase*; 5) Cada fosforilase quinase ativada fosforila e converte centenas de moléculas de *Glicogênio Fosforilase b* inativas na forma fosforilada ativa *Glicogênio Fosforilase a*; 6) A glicogênio fosforilase $a$ cliva cataliticamente as ligações glicosídicas $\alpha-1,4$ dos ramos terminais do glicogênio por fosforólise, liberando $\text{Glicose-1-Fosfato}$. A enzima fosfoglicomutase isomeriza $\text{G1P} \rightarrow \text{G6P}$, e a enzima luminal do retículo hepático *Glicose-6-Fosfatase* cliva o fosfato, gerando **D-Glicose livre**, que é expelida no sangue via transportadores GLUT2 restabelecendo a normoglicemia ($90-100\text{ mg/dL}$) durante o jejum prolongado.",
            r"A rota anabólica da Insulina via Receptor Tirosina Quinase e sinalização PI3K-Akt: Após o consumo de uma refeição rica em carboidratos, o pico de glicemia estimula as células $\beta$ das ilhotas a secretarem **Insulina**. A insulina orquestra o programa metabólico inverso de armazenamento anabólico. Ela liga-se ao domínio extracelular do seu receptor transmembrana heterotetramérico ($\alpha_2\beta_2$), ativando a atividade intrínseca de **Tirosina Quinase** das subunidades $\beta$ citoplasmáticas: o receptor autofosforila múltiplos resíduos de tirosina. Esses resíduos fosforilados atuam como sítios de ancoragem de alta afinidade para as proteínas adaptadoras de Substrato do Receptor de Insulina (*IRS-1* e *IRS-2*). O IRS fosforilado recruta e ativa a enzima lipídica **PI3K** (Fosfatidilinositol 3-Quinase), que fosforila o fosfolipídio de membrana $\text{PIP}_2$ no potente segundo mensageiro lipídico $\text{PIP}_3$. O $\text{PIP}_3$ ancora e ativa as cinases PDK1 e **Akt** (Proteína Quinase B). A quinase Akt ativada fosforila a enzima $\text{GSK3}$ (Glicogênio Sintase Quinase 3), inativando-a: livre da inibição por GSK3, a enzima *Glicogênio Sintase* é desfosforilada pela Fosfatase-1 ($\text{PP1}$) e passa ao seu estado catalítico hiperativo, sintetizando reservas maciças de glicogênio no fígado e músculos. Crucialmente, no músculo esquelético e tecido adiposo, a Akt ativada promove a fosforilação da proteína $\text{AS160}$ (uma GAP de Rab), estimulando a fusão exocítica imediata de vesículas intracelulares de armazenamento enriquecidas com o transportador **GLUT4** com a membrana plasmática: a densidade de transportadores de glicose na superfície celular salta em mais de vinte vezes, acelerando o influxo tecidual de glicose e limpando o excesso de açúcar da circulação sanguínea."
        ),
        (
            r"A transmissão sináptica química na **Junção Neuromuscular** (placa motora) entre o terminal axonal de um motoneurônio alfa e o sarcolema da fibra muscular estriada esquelética apoia-se no conceito de **Liberação Quantal de Neurotransmissor**, formalizado por Bernard Katz (Prêmio Nobel de 1970). Quando o potencial de ação atinge o botão pré-sináptico, a abertura de canais de cálcio voltagem-dependentes do tipo P/Q eleva transitoriamente a concentração local de $\text{Ca}^{2+}$ citosólico de $0{,}1\text{ }\mu\text{mol/L}$ para mais de $50-100\text{ }\mu\text{mol/L}$ em microdomínios adjacentes às zonas ativas, acionando o sensor de cálcio **Sinaptotagmina-1** que catalisa a fusão de aproximadamente $200\text{ a } 300\text{ vesículas sinápticas}$ com a membrana pré-sináptica. Cada vesícula individual contém um 'quântico' estequiométrico de cerca de $10.000\text{ moléculas de Acetilcolina}$ ($\text{ACh}$). As moléculas de $\text{ACh}$ difundem-se pela fenda sináptica de $50\text{ nm}$ e ligam-se aos **Receptores Nicotínicos de Acetilcolina** ($\text{nAChR}$) pós-sinápticos pentaméricos ($\alpha_2\beta\gamma\delta$), provocando a entrada de cátions e gerando o Potencial de Placa Motora ($\text{EPP}$). Explique o mecanismo de amplificação pelo qual o EPP ultrapassa o limiar mecânico e dispara o potencial de ação ao longo do sarcolema muscular, e fundamente a importância biológica vital da enzima **Acetilcolinesterase** ($\text{AChE}$) na terminação ultrarrápida do sinal químico, descrevendo as consequências clínicas letais da inibição irreversível dessa enzima por agentes neurotóxicos organofosforados (como o gás Sarin).",
            [
                r"O influxo de Na+ através dos receptores nicotínicos despolariza a placa motora gerando o EPP que atinge o limiar e abre canais de Na+ voltagem-dependentes adjacentes disparando a contração; a Acetilcolinesterase hidrolisa a ACh em milissegundos encerrando o sinal e permitindo o relaxamento muscular; a inibição por Sarin impede a degradação da ACh gerando despolarização contínua, paralisia muscular espástica e colapso respiratório fatal por asfixia.",
                "A acetilcolina atua quebrando os ossos do corpo humano através de calor vulcânico.",
                "O receptor nicotínico transporta elétrons de ferro que magnetizam o sarcolema impedindo qualquer movimento.",
                "A inibição da acetilcolinesterase cura a fadiga muscular permitindo contrações infinitas sem consumo de ATP.",
                "O potencial de placa motora independe da abertura de canais iônicos operando apenas por telepatia neural."
            ],
            "A",
            r"Eletrofisiologia da transmissão quântica e geração do Potencial de Ação Muscular: O receptor nicotínico de acetilcolina ($\text{nAChR}$) na crista das pregas juncionais da membrana pós-sináptica é um canal iônico ionotrópico pentamérico intrínseco formado por cinco subunidades homólogas ($\alpha_1\beta_1\gamma\delta$). Para que o canal se abra, **duas moléculas de acetilcolina** devem ligar-se cooperativamente aos dois sítios interfaces formados pelas subunidades $\alpha-\gamma$ e $\alpha-\delta$. A ligação induz uma rotação angular conformacional rápida das hélices M2 que alargam o diâmetro do poro aquoso central para cerca de $0{,}65\text{ nm}$. O poro aberto é permeável a cátions monovalentes: como o gradiente eletroquímico para o sódio é imensamente favorável no potencial de repouso muscular ($-90\text{ mV}$), um influxo massivo de cátions $\text{Na}^+$ invade a fibra muscular, gerando uma despolarização local graduada denominada **Potencial de Placa Motora** ($\text{EPP}$). Em junções normais, a quantidade de ACh liberada excede de 3 a 5 vezes o necessário (*Fator de Segurança da Transmissão Neuromuscular*): o EPP atinge magnitude despolarizante de $+30\text{ a } +40\text{ mV}$, ultrapassando com folga o limiar de disparo ($-55\text{ mV}$). Nas dobras profundas da fenda juncional residem densos canais de sódio dependentes de voltagem ($\text{Na}_V1.4$): o EPP despolariza essas regiões e ativa esses canais, deflagrando um potencial de ação muscular regenerativo do tipo 'tudo-ou-nada' que se propaga por todo o sarcolema e penetra nos túbulos T, acionando a liberação de cálcio e a contração mecânica.",
            r"Cinética ultraveloz da Acetilcolinesterase e toxicologia dos Inibidores Organofosforados: Para que o músculo esquelético consiga executar contrações repetitivas ou relaxar prontamente, a molécula de acetilcolina não pode permanecer ligada ao receptor pós-sináptico: se a membrana permanecer despolarizada continuamente, os canais $\text{Na}_V1.4$ entram em inativação por comporta $h$ e o músculo entra em bloqueio de condução despolarizante flácido. Ancorada à lâmina basal da fenda sináptica através de caudas de colágeno reside a enzima **Acetilcolinesterase** ($\text{AChE}$), uma das máquinas enzimáticas mais eficientes do universo biológico, operando próxima ao limite teórico da difusão pura: uma única molécula de AChE hidrolisa mais de $25.000\text{ moléculas de ACh por segundo}$ ($k_{\text{cat}} \approx 10^4\text{ s}^{-1}$), clivando o neurotransmissor em *acetato* e *colina* (que é recaptada pelo botão pré-sináptico) em menos de **um milissegundo**. Agentes neurotóxicos organofosforados (como os pesticidas paration e malation e as armas químicas de guerra Sarin, Soman e VX) contêm átomos de fósforo eletrofílicos que atacam covalentemente o oxigênio nucleofílico do resíduo catalítico de $\text{Serina-200}$ no sítio ativo da AChE, formando uma ligação fosfoéster irreversível (*envelhecimento enzimático*). Com a AChE inativada permanentemente, a acetilcolina acumula-se em concentrações astronômicas na fenda sináptica e estimula ininterruptamente os receptores nicotínicos e muscarínicos em todo o organismo (*Síndrome Colinérgica*). Inicialmente, o paciente apresenta fasciculações musculares violentas e convulsões; em poucos minutos, a despolarização contínua trava os canais de sódio na conformação inativada e dessensibiliza os receptores nicotínicos: a placa motora colapsa em paralisia muscular flácida total. A musculatura do diafragma e os músculos intercostais são paralisados, matando o indivíduo em menos de 10 minutos por asfixia mecânica aguda."
        ),
        (
            r"A homeostase ácido-base no nível de sistemas fisiológicos integrados garante a sobrevivência celular mantendo o $\text{pH}$ do sangue arterial estritamente dentro da faixa estreita de $7{,}35\text{ a } 7{,}45$. O amortecimento químico primário baseia-se no **Sistema Tampão Bicarbonato/Ácido Carbônico**: $\text{CO}_2 + \text{H}_2\text{O} \xrightleftharpoons{\text{Anidrase Carbônica}} \text{H}_2\text{CO}_3 \rightleftharpoons \text{H}^+ + \text{HCO}_3^-$. O comportamento quantitativo desse equilíbrio é formalizado pela clássica **Equação de Henderson-Hasselbalch**: $\text{pH} = \text{pK}_a + \log_{10} \left( \frac{[\text{HCO}_3^-]}{\alpha \cdot \text{P}_{\text{CO}_2}} \right)$, onde $\text{pK}_a = 6{,}10$ para o tampão a $37^\circ\text{C}$, $[\text{HCO}_3^-]$ é a concentração de bicarbonato renal regulada (normalmente $24\text{ mmol/L}$), $\alpha = 0{,}030\text{ mmol/L por mmHg}$ é o coeficiente de solubilidade de Henry do $\text{CO}_2$ e $\text{P}_{\text{CO}_2}$ é a pressão parcial de gás carbônico pulmonar (normalmente $40\text{ mmHg}$). Calcule o valor numérico exato do $\text{pH}$ arterial resultante desses parâmetros normais e analise a interação e a velocidade de resposta entre a **Compensação Respiratória** ultraveloz (via quimiorreceptores bulbares e carotídeos que alteram o volume minuto ventilatório) e a **Compensação Renal** sustentada (via reabsorção de bicarbonato e secreção tubular de prótons pelo transportador $\text{NHE3}$) em um paciente portador de Cetoacidose Diabética descompensada.",
            [
                r"O pH arterial normal calculado é pH = 7,40; na cetoacidose diabética onde o acúmulo de cetoácidos consome o bicarbonato, o centro respiratório bulbar responde em minutos hiperventilando vigorosamente (respiração de Kussmaul) para expelir CO2 e baixar a PCO2 compensando o pH, enquanto os rins respondem lentamente em dias maximizando a síntese de amônio e a reabsorção de bicarbonato.",
                "O pH arterial normal é pH = 1,00 idêntico ao ácido clorídrico concentrado das baterias de carro.",
                "A compensação respiratória queima o gás oxigênio do sangue elevando o pH para 14 alcalino.",
                "Os rins não participam do equilíbrio ácido-base eliminando apenas água pura na urina.",
                "A equação de Henderson-Hasselbalch não se aplica ao corpo humano por violar as leis da relatividade."
            ],
            "A",
            r"Cálculo estequiométrico quantitativo pela Equação de Henderson-Hasselbalch: Aplicando os valores fisiológicos padrão de referência no formalismo matemático: O denominador correspondente à concentração de $\text{CO}_2$ dissolvido no sangue arterial é: $[\text{CO}_2]_{\text{dissolvido}} = \alpha \cdot \text{P}_{\text{CO}_2} = 0{,}030\text{ mmol/(L}\cdot\text{mmHg)} \times 40\text{ mmHg} = 1{,}20\text{ mmol/L}$. A razão entre o componente metabólico (bicarbonato) e o respiratório (gás carbônico) é: $\frac{[\text{HCO}_3^-]}{[\text{CO}_2]_{\text{dissolvido}}} = \frac{24\text{ mmol/L}}{1{,}20\text{ mmol/L}} = 20{,}0$. Calculando o logaritmo decimal dessa razão estequiométrica: $\log_{10}(20) = \log_{10}(2 \times 10) = \log_{10}(2) + \log_{10}(10) \approx 0{,}3010 + 1{,}0 = 1{,}30103$. Somando ao $\text{pK}_a$ do sistema ácido carbônico/bicarbonato: $\text{pH} = 6{,}10 + 1{,}30103 \approx 7{,}401 \approx 7{,}40$. Esse elegante equilíbrio de vinte moléculas de bicarbonato para cada molécula de ácido carbônico gasoso sustenta com exatidão o $\text{pH} = 7{,}40$ essencial à estabilidade terciária de enzimas e canais iônicos.",
            r"Cinética integrada da Compensação na Cetoacidose Diabética: Na *Cetoacidose Diabética* (CAD), a ausência grave de insulina força a lipólise acelerada no tecido adiposo e a $\beta$-oxidação hepática desenfreada, gerando acúmulo massivo dos cetoácidos orgânicos fortes ácido acetoacético e ácido $\beta$-hidroxibutírico. Os prótons ($\text{H}^+$) dissociados desses ácidos são imediatamente capturados pelos íons bicarbonato no plasma sanguíneo: a concentração $[\text{HCO}_3^-]$ desaba drasticamente (frequentemente para $< 10\text{ mmol/L}$). O organismo ativa duas linhas de defesa sistêmicas integradas: 1) *Compensação Respiratória (Ação Ultrarrápida em Minutos):* A acidemia e o aumento de $\text{H}^+$ estimulam os quimiorreceptores periféricos nos corpos carotídeos e aórticos e os quimiorreceptores centrais no bulbo encefálico. O centro respiratório dispara um padrão ventilatório de hiperpneia profunda e compassada (*Respiração de Kussmaul*). A hiperventilação expulsa rapidamente dióxido de carbono dos pulmões, despencando a $\text{P}_{\text{CO}_2}$ arterial de $40\text{ mmHg}$ para até $15-20\text{ mmHg}$. Reduzindo o denominador na equação de Henderson-Hasselbalch, o $\text{pH}$ é amortecido e impedido de atingir valores fatais ($< 7{,}00$); 2) *Compensação Renal (Ação Lenta Sustentada em Horas e Dias):* O rim mobiliza suas células epiteliais tubulares proximais: o transportador apical $\text{NHE3}$ ($\text{Na}^+/\text{H}^+$ antiporter) hipertrofia a secreção de prótons para a luz tubular acoplado à anidrase carbônica intra e extracelular, reabsorvendo praticamente $100\%$ do bicarbonato filtrado. Simultaneamente, o rim ativa a *Amoniogênese*: a enzima glutaminase desamina o aminoácido glutamina nos túbulos proximais, sintetizando íons amônio ($\text{NH}_4^+$) que são excretados na urina carregando prótons livres, enquanto gera 'novo bicarbonato' ($\text{HCO}_3^-$) que é transportado para o sangue pelo cotransportador basolateral $\text{NBCe1}$ ($\text{Na}^+-3\text{HCO}_3^-$), recompondo os estoques plasmáticos consumidos."
        ),
        (
            r"O sincronismo rítmico autônomo do coração depende do sistema de condução cardíaco intrínseco. As células do **Nó Sinoatrial** (marcapasso cardíaco natural no átrio direito) exibem a propriedade biofísica de **Automaticidade Marcapasso**, caracterizada por uma lenta e espontânea despolarização diastólica de repouso (Potencial de Marcapasso) que atinge o limiar sem necessidade de nenhum estímulo nervoso externo. O condutor biofísico cardeal dessa despolarização espontânea é a corrente de marcapasso denominada **Corrente Funny** ($I_f$), conduzida por canais ativados por hiperpolarização e nucleotídeos cíclicos da família **HCN** (especialmente o canal $\text{HCN4}$). Explique a propriedade biofísica anômala do canal HCN que se abre em resposta à hiperpolarização da membrana (e não à despolarização) conduzindo cátions mistos de $\text{Na}^+$ e $\text{K}^+$, e detalhe como a modulação simpática (via $\text{AMPc}$ que desloca a curva de ativação de $I_f$ para potenciais mais positivos) acelera a frequência cardíaca (*Efeito Cronotrópico Positivo*), enquanto a estimulação parassimpática vagal (via acetilcolina em receptores muscarínicos $M_2$ que inibem o $\text{AMPc}$ e ativam a corrente de potássio $I_{\text{K,ACh}}$) reduz a frequência cardíaca.",
            [
                r"Os canais HCN possuem comportamento 'engraçado' (funny) porque abrem-se na hiperpolarização ao final do potencial de ação permitindo influxo despolarizante lento de Na+ que gera o potencial de marcapasso; o simpático eleva o AMPc ligando-se diretamente ao domínio CNBD do canal HCN acelerando o disparo (taquicardia), enquanto o parassimpático reduz o AMPc e abre canais GIRK/IK,ACh hiperpolarizando a célula e retardando o disparo (bradicardia).",
                "Os canais HCN transportam exclusivamente elétrons de cobre que desligam o coração na diástole.",
                "O nó sinoatrial necessita que o cérebro envie choques elétricos a cada segundo para poder bater.",
                "A acetilcolina atua acelerando os batimentos cardíacos para mais de trezentos batimentos por minuto no sono.",
                "A corrente Funny queima glicose mitocondrial transformando o átrio direito em osso mineral estático."
            ],
            "A",
            r"Biofísica da Corrente Funny ($I_f$) e dos Canais HCN: A grande maioria dos canais iônicos voltagem-dependentes clássicos ($\text{Na}_V$, $\text{K}_V$, $\text{Ca}_V$) abre-se em resposta à despolarização da membrana celular. Em contraste estarrecedor, os canais da família **HCN** (canais catiônicos ativados por hiperpolarização e regulados por nucleotídeos cíclicos) exibem um comportamento eletrofisiológico bizarro e invertido que rendeu à sua corrente a designação histórica de *Corrente Funny* ($I_f$, corrente engraçada/estranha, descoberta por Dario DiFrancesco em 1979). Quando o potencial de ação da célula marcapasso sinoatrial atinge sua repolarização máxima ao término da sístole (atingindo o potencial diastólico máximo de cerca de $-65\text{ mV}$): a hiperpolarização atua como o gatilho de conformação que força a abertura dos quatro domínios transmembranares dos canais $\text{HCN4}$. Os canais HCN abertos exibem permeabilidade mista aos íons $\text{Na}^+$ e $\text{K}^+$ com razão de permeabilidade $P_{\text{Na}}/P_{\text{K}} \approx 1:3-1:5$. Como a $-65\text{ mV}$ o potencial elétrico encontra-se muito distante do potencial de equilíbrio de Nernst do sódio ($E_{\text{Na}} \approx +60\text{ mV}$), a força eletromotriz impulsiona um influxo contínuo e progressivo de cargas positivas de $\text{Na}^+$: a célula marcapasso despolariza-se lenta e inexoravelmente durante a diástole (*Fase 4 do potencial de ação marcapasso*), ativando na sequência canais de cálcio transientes tipo T ($\text{Ca}_V3.1/3.2$) e do tipo L ($\text{Ca}_V1.2$), que atingem o limiar de disparo ($-40\text{ mV}$) e disparam o potencial de ação.",
            r"Modulação Cronotrópica Autonômica Biphasica (Simpático versus Parassimpático): A frequência intrínseca de disparo do nó sinoatrial é finamente calibrada pelo sistema nervoso autônomo através da modulação alostérica da corrente $I_f$: 1) *Efeito Cronotrópico Positivo Simpático:* A estimulação simpática adrenérgica ativa receptores $\beta_1$ no nó sinoatrial, ativando a enzima adenilil ciclase e gerando um pico citoplasmático de **AMPc**. Os canais HCN possuem em sua extremidade carboxi-terminal citoplasmática um Domínio de Ligação de Nucleotídeos Cíclicos (**CNBD**). A ligação direta do $\text{AMPc}$ ao domínio CNBD (sem necessidade de fosforilação por quinases) induz uma mudança alostérica que alivia a auto-inibição do poro, deslocando a curva de ativação voltagem-dependente da corrente $I_f$ em até $+10\text{ a } +15\text{ mV}$ para potenciais mais despolarizados. Os canais HCN abrem-se mais cedo e com maior condutância durante a diástole: a inclinação da Fase 4 acelera-se dramaticamente, o limiar é atingido mais rápido e o coração acelera sua frequência de batimentos (*Taquicardia*); 2) *Efeito Cronotrópico Negativo Parassimpático:* O nervo vago libera **Acetilcolina** ($\text{ACh}$) no nó sinoatrial, ativando receptores muscarínicos $\text{M}_2$ acoplados à proteína $\text{G}_i/\text{G}_o$. A subunidade $\text{G}\alpha_i$ inibe a adenilil ciclase, despencando os níveis basais de $\text{AMPc}$: os canais HCN perdem o $\text{AMPc}$ e sua curva de ativação é empurrada para potenciais hiperpolarizados mais negativos, enfraquecendo a corrente $I_f$. Simultaneamente, o heterodímero livre de subunidades $\text{G}\beta\gamma$ liga-se diretamente e abre canais de potássio ativados por acetilcolina (**GIRK1/4** / $I_{\text{K,ACh}}$): um efluxo de potássio hiperpolariza o potencial diastólico máximo para valores ainda mais negativos ($-75\text{ mV}$), afastando a célula do limiar de disparo e desacelerando o coração (*Bradicardia de Repouso*)."
        ),
        (
            r"A biomecânica esquelética no nível de órgão e tecido obedece à célebre **Lei de Wolff** (Julius Wolff, 1892), que postula que o osso vivo adapta sua arquitetura e densidade mineral às cargas mecânicas funcionais às quais é submetido (aumentando a aposição mineral onde as forças de compressão e tração são elevadas e sofrendo reabsorção osteopênica sob imobilização prolongada ou microgravidade espacial). O sistema mecanossensorial primordial que detecta as deformações e tensões mecânicas no interior da matriz óssea mineralizada é constituído pela densa rede em sincício tridimensional dos **Osteócitos** — células ósseas maduras alojadas em lacunas que interconectam seus longos prolongamentos citoplasmáticos através de milhares de canalículos preenchidos por fluido intersticial acoplados por gap junctions de Conexina-43. Explique como o estresse mecânico de cisalhamento do fluido intersticial lacuno-canalicular (*Fluid Shear Stress*) é transduzido pelos osteócitos em sinais bioquímicos através de mecanotransdutores (primocílios, integrinas $\alpha_v\beta_3$ e canais piezo-elétricos **Piezo1**), regulando a secreção de **Esclerostina** (produto do gene *SOST*, inibidor da via anabólica Wnt/$\beta$-catenina) e a razão **RANKL / Osteoprotegerina** (OPG) para coordenar o ciclo de remodelação óssea equilibrando osteoblastos e osteoclastos.",
            [
                r"A deformação óssea força o fluxo de fluido nos canalículos gerando estresse de cisalhamento que ativa canais Piezo1 e integrinas nos osteócitos; sob carga, os osteócitos desligam a secreção de Esclerostina (desbloqueando a via Wnt que induz osteoblastos a formarem osso novo) e elevam a Osteoprotegerina (OPG) que neutraliza o RANKL impedindo a reabsorção por osteoclastos; no desuso ou imobilismo, a esclerostina e RANKL disparam, causando perda óssea acelerada.",
                "A lei de Wolff postula que os ossos transformam-se em cartilagem flexível sempre que sofrem impactos mecânicos.",
                "Os osteócitos quebram o colágeno em vapor de água aquecido para dissolver o cálcio dos membros inferiores.",
                "A esclerostina atua estimulando o crescimento ilimitado de ossos gigantescos em todos os tecidos moles.",
                "O canal Piezo1 é uma estrutura magnética que atrai ferro atmosférico para os dentes durante o sono.",
            ],
            "A",
            r"Mecanobiologia lacuno-canalicular e mecanotransdução pelos Osteócitos: Embora a matriz óssea cortical pareça estática e inanimada, a deformação elástica fisiológica microscópica imposta pela gravidade e locomoção (tensões de $1.000\text{ a } 3.000\text{ microstrains}$, isto é, deformação de $0{,}1\text{ a } 0{,}3\%$) comprime a matriz porosa mineralizada. Essa compressão periódica gera gradientes de pressão hidrostática que forçam o fluido intersticial pericelular a escoar em alta velocidade pelo estreitíssimo espaço anular ($0{,}1\text{ }\mu\text{m}$) que circunda os prolongamentos dos osteócitos no interior dos canalículos ósseos. Esse escoamento mecânico impõe um vigoroso estresse de cisalhamento por atrito viscoso (*Fluid Shear Stress*, $\tau \approx 0{,}8\text{ a } 3\text{ Pa}$) sobre a membrana dos osteócitos. Os osteócitos detectam esse estímulo através de múltiplos mecanossensores integrados: 1) O cílio primário solitário flexiona-se; 2) Complexos focais de integrinas $\alpha_v\beta_3$ ancorados à parede canalicular tracionam o citoesqueleto; 3) Abrem-se canais iônicos mecano-sensíveis ativados por estiramento da família **Piezo1** e **Piezo2** (cuja elucidação rendeu o Nobel de 2021 a Ardem Patapoutian). O influxo massivo de $\text{Ca}^{2+}$ por canais Piezo1 dispara a produção de óxido nítrico ($\text{NO}$) pela eNOS e prostaglandina $\text{E}_2$ ($\text{PGE}_2$), que se propagam por toda a rede osteocitária através das junções comunicantes de Conexina-43.",
            r"O eixo Wnt-Esclerostina e o sistema regulador RANKL/OPG na remodelação esquelética: O sinal mecanotransduzido converge para duas vias moleculares mestras que controlam a aposição ou reabsorção de osso: 1) *Via Anabólica Wnt e Repressão da Esclerostina:* Os osteócitos em repouso constitutivamente secretam no canalículo a proteína **Esclerostina** (codificada pelo gene *SOST*). A esclerostina é um potente inibidor parácrino que se liga aos correceptores $\text{LRP5/6}$ nas células de linhagem osteoblástica, bloqueando a cascata canônica $\text{Wnt}/\beta\text{-catenina}$ e impedindo a formação de novo tecido ósseo. Sob carga mecânica ativa: a via Piezo1-$\text{PGE}_2$ **desliga dramaticamente a transcrição do gene *SOST*** nos osteócitos. Sem esclerostina inibidora, os ligantes Wnt ligam-se livremente a Frizzled/LRP5/6 nos osteoblastos: a $\beta$-catenina estabiliza-se e ativa genes de síntese de colágeno tipo I e fosfatase alcalina, depositando vigorosa matriz óssea osteoide no local de estresse mecânico (*Osteogênese funcional*); 2) *Controle do Acoplamento Osteoclástico via RANKL/OPG:* Simultaneamente, a carga mecânica induz os osteócitos a secretarem **Osteoprotegerina** ($\text{OPG}$), um receptor chamariz solúvel que se liga e neutraliza a citocina **RANKL** (Ligante do Receptor Ativador do Fator Nuclear $\kappa\text{B}$). Sem RANKL livre para ativar os receptores RANK nos pré-osteoclastos, a diferenciação osteoclástica é bloqueada, inibindo a reabsorção óssea. Pelo contrário: na ausência de gravidade (astronautas em voo orbital) ou na imobilização em leito pós-fratura: o fluxo canalicular cessa; os osteócitos disparam a secreção de esclerostina (bloqueando os osteoblastos) e hipersecretam RANKL (recrutando osteoclastos que escavam a matriz). O balanço líquido inclina-se para a osteopenia catastrófica, com perda de até $1\%\text{ a } 2\%$ da massa óssea ao mês."
        )
    ]

    # Processa Básicas
    for i, (enunciado, alts, gab, exp) in enumerate(basicas, 1):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF06CI06 | dificuldade: basico | objeto: niveis-hierarquicos-organizacao-biologica-celulas-organismos -->")
        lines.append(f"### Questão {i}")
        lines.append(enunciado)
        lines.append("")
        for letra, alt in zip(["a", "b", "c", "d", "e"], alts):
            lines.append(f"{letra}) {alt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab.upper()}")
        lines.append(f"**Resolução:** {exp}")
        lines.append("")

    lines.append("## Nível Intermediário (Questões 21-40)")
    lines.append("")

    # Processa Intermediárias
    for i, (enunciado, alts, gab, exp) in enumerate(intermediarias, 21):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF06CI06 | dificuldade: intermediario | objeto: niveis-hierarquicos-organizacao-biologica-celulas-organismos -->")
        lines.append(f"### Questão {i}")
        lines.append(enunciado)
        lines.append("")
        for letra, alt in zip(["a", "b", "c", "d", "e"], alts):
            lines.append(f"{letra}) {alt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab.upper()}")
        lines.append(f"**Resolução:** {exp}")
        lines.append("")

    lines.append("## Nível Difícil (Questões 41-60)")
    lines.append("")

    # Processa Difíceis
    for i, (enunciado, alts, gab, et1, et2) in enumerate(dificeis, 41):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF06CI06 | dificuldade: dificil | objeto: niveis-hierarquicos-organizacao-biologica-celulas-organismos -->")
        lines.append(f"### Questão {i}")
        lines.append(enunciado)
        lines.append("")
        for letra, alt in zip(["a", "b", "c", "d", "e"], alts):
            lines.append(f"{letra}) {alt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab.upper()}")
        lines.append("- **Etapa 1:** " + et1)
        lines.append("- **Etapa 2:** " + et2)
        lines.append("")

    lines.append("## Referências")
    lines.append("- ALBERTS, Bruce et al. Biologia Molecular da Célula. 6. ed. Porto Alegre: Artmed, 2017.")
    lines.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC/SEB, 2018.")
    lines.append("- CAMPBELL, Neil A. et al. Biologia de Campbell. 10. ed. Porto Alegre: Artmed, 2014.")
    lines.append("- GUYTON, Arthur C.; HALL, John E. Tratado de Fisiologia Médica. 13. ed. Rio de Janeiro: Elsevier, 2016.")
    lines.append("- JUNQUEIRA, Luiz Carlos; CARNEIRO, José. Biologia Celular e Tecidual. 9. ed. Rio de Janeiro: Guanabara Koogan, 2013.")
    lines.append("- TORTORA, Gerard J.; DERRICKSON, Bryan. Princípios de Anatomia e Fisiologia. 14. ed. Rio de Janeiro: Guanabara Koogan, 2016.")
    lines.append("")

    conteudo = "\n".join(lines)
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(conteudo)
    print(f"Rascunho salvo em {tmp}. Executando validador...")

    cmd = [sys.executable, "validador_educamob.py", tmp, dest]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print("OUTPUT DO VALIDADOR:")
    print(res.stdout)
    if res.stderr:
        print("STDERR:")
        print(res.stderr)
    print(f"Exit code: {res.returncode}")
    sys.exit(res.returncode)

if __name__ == "__main__":
    main()

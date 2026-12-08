import os
import subprocess
import random

def create_cap09_questions():
    lines = []
    lines.append("---")
    lines.append('série: "6º Ano do Ensino Fundamental"')
    lines.append('disciplina: "Ciências"')
    lines.append('unidade_temática: "Vida e evolução"')
    lines.append('objeto_de_conhecimento: "Integração do sistema locomotor: esqueleto, músculos e articulações"')
    lines.append('habilidades: "EF06CI09"')
    lines.append('ebook_fonte: "content/fundamental-2/6-ano/ciencias/cap-09-sistema-locomotor/ebooks/ef06ci09.md"')
    lines.append('total_exercicios: 60')
    lines.append('distribuicao: "20 Básicas | 20 Intermediárias | 20 Difíceis"')
    lines.append('nivel_dificuldade: "Balanceado (Básico, Intermediário, Difícil)"')
    lines.append('tempo_estimado_resolucao: "120 minutos"')
    lines.append('status_de_revisao: "Homologado"')
    lines.append('palavras_chave: ["Sistema Locomotor", "Sistema Esquelético", "Articulações Sinoviais", "Junção Neuromuscular", "Músculos Antagônicos", "Alavancas Biológicas", "Biomecânica"]')
    lines.append('fonte_bibliografica: "Dangelo & Fattini (2007), Tortora & Derrickson (2016), Guyton & Hall (2017), Halliday & Resnick (2016), BNCC (2018)"')
    lines.append("---")
    lines.append("")
    lines.append("# Lista de Exercícios Homologada: Integração do Sistema Locomotor")
    lines.append("")
    lines.append("## Nível Básico (Questões 01-20)")
    lines.append("")

    basicas = [
        (
            "O corpo humano de um adulto saudável é sustentado por uma armação rígida de ossos articulados. Quantos ossos compõem o esqueleto humano adulto completamente formado?",
            [
                "206 ossos.",
                "150 ossos.",
                "300 ossos.",
                "512 ossos.",
                "108 ossos."
            ],
            "A",
            "O esqueleto humano adulto possui exatamente 206 ossos, resultado da fusão anatômica de diversos ossos menores presentes no recém-nascido (que possui cerca de 270 a 300 estruturas ósseas)."
        ),
        (
            "Além de sustentar as estruturas corporais e permitir a locomoção, os ossos desempenham uma importante função hematológica. Em que região do esqueleto ocorre a produção contínua das células sanguíneas (hematopoiese)?",
            [
                "Na medula óssea vermelha, situada no interior de ossos esponjosos e cavidades ósseas.",
                "Na cartilagem hialina lisa presente nas bordas externas articulares.",
                "No periósteo fibroso que envolve externamente a diáfise do osso.",
                "No líquido sinovial viscoso contido na bolsa articular.",
                "Nos tendões inelásticos de colágeno que unem o músculo ao osso."
            ],
            "A",
            "A hematopoiese ocorre na medula óssea vermelha presente nos ossos planos e epífises de ossos longos (como costelas, esterno, vértebras e ossos da bacia), gerando hemácias, leucócitos e plaquetas."
        ),
        (
            "Anatomicamente, o esqueleto humano é subdividido em duas porções principais: axial e apendicular. Qual grupo de estruturas ósseas pertence exclusivamente ao esqueleto axial?",
            [
                "Crânio, coluna vertebral e caixa torácica (costelas e esterno).",
                "Fêmur, tíbia, patela e ossos do tarso.",
                "Úmero, rádio, ulna e falanges da mão.",
                "Escápula, clavícula e ossos da bacia pélvica.",
                "Carpo, metacarpo e falanges proximais dos membros superiores."
            ],
            "A",
            "O esqueleto axial ocupa o eixo longitudinal do corpo e é formado por 80 ossos: crânio e ossos da face, coluna vertebral com 33 vértebras e caixa torácica (esterno e 12 pares de costelas)."
        ),
        (
            "Os membros superiores e inferiores ligam-se ao eixo central do corpo por meio de arcos denominados cinturas anatômicas. Quais ossos constituem a cintura escapular humana?",
            [
                "Clavícula e escápula.",
                "Ílio, ísquio e púbis.",
                "Úmero e esterno.",
                "Fêmur e tíbia.",
                "Costelas e vértebras torácicas."
            ],
            "A",
            "A cintura escapular (ou cíngulo do membro superior) é formada pelo par de clavículas e pelo par de escápulas, articulando os braços ao tronco torácico."
        ),
        (
            "Qual é o maior, mais pesado e mais resistente osso de todo o esqueleto humano, localizado no segmento da coxa?",
            [
                "Fêmur.",
                "Tíbia.",
                "Úmero.",
                "Fíbula.",
                "Rádio."
            ],
            "A",
            "O fêmur é o osso mais longo e resistente do organismo, projetado para suportar cargas verticais e forças compressivas imensas durante o caminhar e a corrida."
        ),
        (
            "As juntas entre os ossos do crânio em adultos são firmemente fundidas por tecido conjuntivo fibroso e não permitem nenhum tipo de deslocamento. Essa classe de articulação imóvel é denominada:",
            [
                "Sinartrose (articulação fibrosa).",
                "Diartrose (articulação sinovial).",
                "Anfiartrose (articulação cartilaginosa).",
                "Sinóvia elástica muscular.",
                "Menisco fibrocartilaginoso móvel."
            ],
            "A",
            "As sinartroses são articulações imóveis cujas superfícies ósseas estão unidas por tecido conjuntivo fibroso denso, como as suturas que conectam as placas ósseas cranianas."
        ),
        (
            "Entre as vértebras adjacentes da coluna vertebral existem discos de fibrocartilagem que absorvem impactos e possibilitam mobilidade controlada ao tronco. Como são classificadas essas articulações semimóveis?",
            [
                "Anfiartroses.",
                "Sinartroses.",
                "Diartroses.",
                "Suturas ósseas.",
                "Fontanelas sinoviais."
            ],
            "A",
            "As anfiartroses são articulações cartilaginosas semimóveis unidas por fibrocartilagem ou cartilagem hialina, permitindo movimentos limitados e atuando como amortecedores entre as vértebras e na sínfise púbica."
        ),
        (
            "Articulações com ampla liberdade de movimentação, como o joelho, o ombro e o cotovelo, contam com uma bolsa selada preenchida por um fluido viscoso que reduz o atrito. Qual é o nome desse lubrificante natural?",
            [
                "Líquido sinovial.",
                "Plasma sanguíneo.",
                "Líquido cefalorraquidiano.",
                "Humor aquoso.",
                "Suco gástrico."
            ],
            "A",
            "O líquido sinovial é produzido pela membrana sinovial da cápsula articular; sua elevada viscosidade (rica em ácido hialurônico) nutre os condrócitos e praticamente anula o atrito mecânico nas diartroses."
        ),
        (
            "Para impedir que os ossos se desloquem fora de sua cavidade durante a flexão ou extensão de um membro, estruturas fibrosas muito fortes conectam diretamente um osso ao outro. Essas estruturas são os:",
            [
                "Ligamentos.",
                "Tendões.",
                "Sarcômeros.",
                "Discos epifisários.",
                "Miócitos lisos."
            ],
            "A",
            "Os ligamentos são feixes densos e resistentes de colágeno que conectam osso a osso, estabilizando as articulações e impedindo luxações patológicas."
        ),
        (
            "A contração da musculatura esquelética só é transmitida aos ossos para produzir movimento físico porque os músculos estão ancorados ao periósteo ósseo através de:",
            [
                "Tendões.",
                "Ligamentos articulares.",
                "Meniscos hialinos.",
                "Bainhas de mielina.",
                "Plexos venosos."
            ],
            "A",
            "Os tendões são cordões fibrosos densos de colágeno altamente resistentes que transmitem a tração mecânica desenvolvida pela contração muscular diretamente às alavancas ósseas."
        ),
        (
            "O impulso motor transmitido pelo sistema nervoso atinge a fibra muscular esquelética em uma região especializada de contato químico. Qual é o neurotransmissor disparador da contração muscular na placa motora?",
            [
                "Acetilcolina.",
                "Dopamina.",
                "Adrenalina.",
                "Melatonina.",
                "Insulina."
            ],
            "A",
            "Na junção neuromuscular, o neurônio motor libera acetilcolina no espaço sináptico, a qual se liga a receptores nicotínicos no sarcolema, desencadeando o potencial de ação muscular."
        ),
        (
            "No interior do sarcômero da fibra muscular esquelética, duas proteínas contráteis fundamentais deslizam entre si para gerar o encurtamento do tecido. Quais são essas duas proteínas?",
            [
                "Actina e Miosina.",
                "Colágeno e Elastina.",
                "Queratina e Hemoglobina.",
                "Albumina e Fibrinogênio.",
                "Amilase e Pepsina."
            ],
            "A",
            "O mecanismo molecular da contração baseia-se no deslizamento dos filamentos finos de actina sobre os filamentos grossos de miosina sob a presença de íons cálcio e consumo de moléculas de ATP."
        ),
        (
            "Uma regra biomecânica fundamental rege o funcionamento dos músculos esqueléticos em nosso corpo: os músculos esqueléticos executam trabalho mecânico ativo exclusivamente:",
            [
                "Puxando (encurtando-se ativamente por contração), jamais empurrando ossos.",
                "Empurrando ativamente os ossos para longe por expansão gasosa celular.",
                "Girando em torno do próprio tendão para atuar como brocas rotativas.",
                "Solidificando-se instantaneamente em cristais de fosfato inerte.",
                "Aumentando seu comprimento por absorção de ar atmosférico alveolar."
            ],
            "A",
            "Fibras musculares esqueléticas geram tração unidirecional apenas por encurtamento ativo (puxar); são incapazes de exercer força de empuxo compressivo sobre as peças esqueléticas."
        ),
        (
            "Em decorrência da incapacidade muscular de empurrar os ossos, os movimentos das articulações exigem a atuação coordenada de pares funcionais opostos. Como são denominados esses pares de músculos?",
            [
                "Músculos antagônicos (ou pares agonista-antagonista).",
                "Músculos sinartróficos e anfiartríticos.",
                "Músculos estriados cardíacos pareados.",
                "Fibras periósteas reflexas.",
                "Músculos apendiculares inertes."
            ],
            "A",
            "Os movimentos corporais dependem de pares de músculos antagônicos: enquanto um contrai e encurta (agonista), o outro relaxa e alonga-se suavemente (antagonista), invertendo as funções no movimento de retorno."
        ),
        (
            "Durante a flexão voluntária do antebraço em direção ao tórax, qual músculo do braço atua como agonista contraindo-se ativamente?",
            [
                "Músculo bíceps braquial.",
                "Músculo tríceps braquial.",
                "Músculo gastrocnêmio da panturrilha.",
                "Músculo quadríceps femoral.",
                "Músculo glúteo máximo."
            ],
            "A",
            "Na flexão do antebraço, o bíceps braquial é o músculo agonista que se contrai e encurta, enquanto o tríceps braquial atua como músculo antagonista, relaxando passivamente."
        ),
        (
            "Quando estendemos o braço reto para a frente, revertendo a flexão do antebraço, qual é o papel desempenhado pelo músculo tríceps braquial situado na face posterior do braço?",
            [
                "Contrai-se ativamente, funcionando como músculo agonista da extensão.",
                "Permanece completamente paralisado e sem vascularização sanguínea.",
                "Dissolve-se em líquido sinovial para lubrificar a cavidade da ulna.",
                "Relaxa involuntariamente enquanto o bíceps realiza força dupla de tração.",
                "Desconecta-se do osso da ulna temporariamente até novo comando motor."
            ],
            "A",
            "Na extensão do antebraço, o tríceps braquial contrai-se ativamente puxando o olécrano da ulna para esticar o braço, assumindo o papel de agonista, enquanto o bíceps relaxa."
        ),
        (
            "Em uma alavanca mecânica biológica do tipo interfixa, onde se posiciona o ponto de apoio (fulcro) em relação à força potente e à força resistente?",
            [
                "O ponto de apoio situa-se entre o ponto de aplicação da potência e o da resistência.",
                "A força resistente fica posicionada no centro entre o apoio e a potência.",
                "A força potente atua exatamente no meio entre o apoio e a resistência.",
                "O ponto de apoio não existe, pois os ossos flutuam livremente no sangue.",
                "As duas forças atuam no mesmo ponto geométrico anulando qualquer rotação."
            ],
            "A",
            "Na alavanca interfixa (como em uma gangorra ou na articulação atlanto-occipital da cabeça sobre a coluna cervical), o ponto de apoio situa-se entre a força potente muscular e a força resistente do peso."
        ),
        (
            "Qual exemplo do corpo humano representa perfeitamente uma alavanca interpotente, em que a força muscular é aplicada entre a junta articular e a carga a ser erguida?",
            [
                "A flexão do antebraço pelo músculo bíceps braquial sustentando um objeto na mão.",
                "A articulação da cabeça sobre a vértebra atlas na região posterior da nuca.",
                "A elevação na ponta dos pés pelo músculo gastrocnêmio sobre os metatarsos.",
                "O fechamento das mandíbulas pelo músculo temporal ao morder alimentos moles.",
                "A curvatura passiva da coluna vertebral ao se deitar de barriga para cima."
            ],
            "A",
            "A flexão do antebraço é o clássico exemplo de alavanca interpotente: o cotovelo é o apoio em uma ponta, o bíceps traciona o rádio logo adiante (potência central), e o peso da mão situa-se na extremidade oposta."
        ),
        (
            "Uma lesão articular caracterizada pelo estiramento violento ou ruptura de ligamentos sem que os ossos saiam definitivamente do encaixe anatômico é denominada:",
            [
                "Entorse (ou torção articular).",
                "Fratura exposta com perda de massa óssea.",
                "Luxação completa de cabeça óssea.",
                "Osteoporose senil congênita.",
                "Ancilose óssea por calcificação total."
            ],
            "A",
            "O entorse ocorre quando uma força rotacional ou torção excessiva estira ou rompe ligamentos estabilizadores da articulação, sem que haja o desencaixe permanente das superfícies ósseas."
        ),
        (
            "Quando a extremidade articular de um osso se desencaixa por completo de sua cavidade natural (como no ombro deslocado após uma queda), a condição clínica é diagnosticada como:",
            [
                "Luxação articular.",
                "Entorse ligamentar de primeiro grau.",
                "Tendinite calcária crônica.",
                "Hematopoiese perióstea aguda.",
                "Lordose postural fisiológica."
            ],
            "A",
            "A luxação é o desencaixe ou deslocamento completo dos topos ósseos para fora da cavidade articular, exigindo imediata manobra médica ortopédica de redução e contenção."
        )
    ]

    intermediarias = [
        (
            "Um médico radiologista avalia a radiografia de tórax de uma criança e constata a presença de cartilagens de crescimento nas extremidades dos ossos longos. No tecido ósseo maduro, como se equilibra a renovação contínua da matriz óssea mineralizada?",
            [
                "Pela ação integrada entre osteoblastos (que secretam colágeno e matriz óssea nova) e osteoclastos (que reabsorvem e degradam a matriz velha).",
                "Pela multiplicação contínua de condrócitos que se liquefazem em gordura perióstea sem intervenção celular.",
                "Por deposição exclusiva de cristais trazidos pelo ar alveolar que penetram nas artérias coronárias.",
                "Pela regeneração única dos neurônios motores que solidificam os sarcômeros da cartilagem epifisária.",
                "Pelo acúmulo passivo de cálcio vindo dos alimentos, sem nenhuma atividade metabólica de células ósseas."
            ],
            "A",
            "A remodelação óssea é um processo biológico ativo em que osteoblastos constroem matriz óssea nova e os osteoclastos degradam matriz antiga por acidificação e proteólise, permitindo reparo e ajuste estrutural."
        ),
        (
            "A coluna vertebral de um adulto apresenta 33 vértebras organizadas em regiões anatômicas com morfologia e mobilidade distintas. Assinale a alternativa que correlaciona corretamente a região com seu número de vértebras:",
            [
                "7 cervicais, 12 torácicas, 5 lombares, 5 sacrais fundidas e 4 coccígeas fundidas.",
                "12 cervicais, 7 torácicas, 10 lombares e 4 sacrais livres.",
                "5 cervicais, 5 torácicas, 12 lombares e 11 cócciges fundidos.",
                "8 cervicais, 10 torácicas, 6 lombares e 9 sacrais móveis.",
                "3 cervicais, 15 torácicas, 8 lombares e 7 pélvicas rígidas."
            ],
            "A",
            "A coluna vertebral humana distribui-se em 7 vértebras cervicais no pescoço, 12 vértebras torácicas associadas às costelas, 5 vértebras lombares de sustentação de carga, 5 sacrais fundidas e 4 coccígeas fundidas."
        ),
        (
            "Bebês recém-nascidos apresentam regiões membranosas flexíveis no topo da calota craniana conhecidas popularmente como 'moleiras'. Qual é a denominação anatômica e a função biológica vital dessas estruturas?",
            [
                "Fontanelas; facilitam a moldagem da cabeça durante o parto e possibilitam o acelerado crescimento do encéfalo no primeiro ano de vida.",
                "Suturas calcificadas; impedem que o cérebro do bebê se expanda para evitar excesso de peso na cabeça.",
                "Sinóvias encefálicas; produzem o líquido sinovial que preenche as câmaras dos ventrículos cerebrais.",
                "Sínfises púbicas; conectam o crânio diretamente aos ossos do quadril durante a gestação fetal.",
                "Meniscos cranianos; servem de amortecedor contra a pressão sonora de gritos maternos no nascimento."
            ],
            "A",
            "As fontanelas (fontículos) são junções fibrosas não ossificadas do crânio neonatal que cedem durante o parto por compressão suave e acomodam o rápido crescimento encefálico na primeira infância."
        ),
        (
            "Em uma articulação sinovial (diartrose), o revestimento cartilaginoso que recobre as superfícies ósseas em atrito não possui vasos sanguíneos nem inervação direta. De onde provêm o oxigênio e a glicose necessários à sobrevivência dos condrócitos?",
            [
                "Do líquido sinovial, por difusão facilitada impulsionada pelo bombeamento das cargas mecânicas do movimento.",
                "De artérias calibrosas que perfuram o centro da lâmina cartilaginosa até a cavidade.",
                "Do ar atmosférico que penetra livremente através de poros microscópicos na pele articular.",
                "Das fibras nervosas motoras que descarregam nutrientes através de sinapses no periósteo.",
                "Dos eritrócitos produzidos na medula óssea que transitam por canais abertos na sinóvia."
            ],
            "A",
            "A cartilagem articular é um tecido avascular e aneural; sua nutrição e oxigenação dependem integralmente da difusão de solutos a partir do líquido sinovial, processo facilitado pela compressão mecânica cíclica."
        ),
        (
            "Ao analisar o mecanismo da contração muscular no nível subcelular, qual íon inorgânico armazenado no retículo sarcoplasmático atua como a 'chave' molecular que desobstrui o sítio de ligação da actina para a miosina?",
            [
                "Íon Cálcio ($Ca^{2+}$).",
                "Íon Ferro ($Fe^{3+}$).",
                "Íon Sódio ($Na^{+}$).",
                "Íon Cloreto ($Cl^{-}$).",
                "Íon Chumbo ($Pb^{2+}$)."
            ],
            "A",
            "A despolarização do sarcolema provoca a liberação de cálcio ($Ca^{2+}$) pelo retículo sarcoplasmático. O cálcio liga-se à troponina, provocando mudança conformacional que expõe os sítios ativos da actina para a miosina."
        ),
        (
            "Por que o rigor mortis (rigidez cadavérica) se instala nos músculos de um indivíduo algumas horas após o falecimento?",
            [
                "Pela interrupção na síntese celular de ATP; sem ATP, as cabeças de miosina não conseguem se desligar dos filamentos de actina, mantendo o músculo travado em contração.",
                "Pelo congelamento repentino de todo o sangue que circula nas veias do tecido esquelético periférico.",
                "Pela proliferação acelerada de ossos microscópicos que crescem no meio do tecido muscular esquelético.",
                "Pela perda de cálcio para o meio externo através da transpiração cutânea pós-morte espontânea.",
                "Pelo estiramento violento de todos os tendões de colágeno causado pelo peso corporal relaxado."
            ],
            "A",
            "A separação das pontes cruzadas entre actina e miosina exige a ligação de uma nova molécula de ATP. Na morte celular, os estoques de ATP esgotam-se e os complexos actina-miosina permanecem rigidamente travados."
        ),
        (
            "No movimento de ficar na ponta dos pés (elevação plantar), o corpo utiliza o princípio de uma alavanca inter-resistente. Identifique a correspondência correta entre apoio, carga resistente e potência muscular nesse movimento:",
            [
                "Apoio nas articulações metatarsofalângicas (ponta dos pés), resistência pelo peso corporal descendo pela tíbia, e potência na tração do músculo gastrocnêmio puxando o calcanhar.",
                "Apoio no tendão de Aquiles, resistência na ponta dos dedos e potência aplicada nos joelhos.",
                "Apoio no fêmur, resistência na cabeça do úmero e potência nas vértebras lombares.",
                "Apoio na rótula do joelho, resistência no calcanhar e potência na musculatura da coxa anterior.",
                "Apoio na coluna sacral, resistência nos ossos do quadril e potência na ponta dos dedos dos pés."
            ],
            "A",
            "Na flexão plantar na ponta dos pés, o fulcro está no apoio dos dedos no chão; a carga de todo o peso corporal desce pela tíbia no meio do pé; e a força potente é aplicada atrás, no calcâneo, pela panturrilha."
        ),
        (
            "A alavanca formada pelo conjunto antebraço, cotovelo e bíceps é classificada como interpotente. Sob o ponto de vista biofísico, qual é a principal vantagem biomecânica proporcionada por esse tipo de alavanca?",
            [
                "Grande amplificação de velocidade angular e amplitude de movimento da mão, apesar de exigir maior força do músculo.",
                "Economia extrema de esforço muscular multiplicando a força do bíceps por mais de cem vezes.",
                "Eliminação completa da necessidade de cálcio e oxigênio para sustentar cargas pesadas no ar.",
                "Proteção total da articulação do ombro contra impactos mecânicos verticais de tração.",
                "Imobilização do punho para impedir que objetos segurados caiam involuntariamente no solo."
            ],
            "A",
            "As alavancas interpotentes possuem desvantagem mecânica de força (exigem que o músculo gere tração muito maior que o peso da carga), mas oferecem enorme vantagem biomecânica de velocidade e amplitude motora."
        ),
        (
            "Qual estrutura fibrocartilaginosa especializada existe no interior da articulação do joelho entre o fêmur e a tíbia com a função primária de aprofundar o encaixe ósseo e distribuir pressões axiais?",
            [
                "Meniscos articulares (medial e lateral).",
                "Discos de Merkel cutâneos.",
                "Bainhas sinoviais dos adutores.",
                "Septos intermusculares profundos.",
                "Cristas ilíacas trabeculares."
            ],
            "A",
            "Os meniscos são discos semicirculares de fibrocartilagem que adaptam as superfícies ósseas incongruentes do fêmur e da tíbia no joelho, distribuindo o peso corporal e amortecendo choques axiais."
        ),
        (
            "Um atleta de corrida sofre uma forte dor na face posterior da perna após um arranque brusco. O médico constata lesão no tendão calcâneo (tendão de Aquiles). Qual músculo da perna conecta-se ao osso calcâneo por esse tendão?",
            [
                "Músculo gastrocnêmio e sóleo (tríceps sural).",
                "Músculo quadríceps femoral anterior.",
                "Músculo peitoral maior esternal.",
                "Músculo trapézio cervical superior.",
                "Músculo sartório da coxa medial."
            ],
            "A",
            "O tendão calcâneo (de Aquiles) fixa os músculos gastrocnêmio e sóleo da panturrilha ao osso calcâneo do pé, permitindo a propulsão da marcha, da corrida e do salto."
        ),
        (
            "A coluna vertebral humana em vista sagital possui quatro curvaturas fisiológicas normais. Quais são elas em sequência craniocaudal?",
            [
                "Lordose cervical, cifose torácica, lordose lombar e cifose sacral.",
                "Cifose cervical, lordose torácica, cifose lombar e lordose sacral.",
                "Escoliose torácica, lordose dorsal, lordose plantar e cifose cefálica.",
                "Quatro lordoses contínuas sem qualquer alternância de concavidade.",
                "Quatro cifoses rígidas voltadas anteriormente para o tórax e abdômen."
            ],
            "A",
            "As quatro curvaturas fisiológicas normais da coluna vertebral são: lordose cervical (convexa anteriormente), cifose torácica (côncava anteriormente), lordose lombar e cifose sacral."
        ),
        (
            "Um desvio lateral anômalo da coluna vertebral em forma de 'C' ou 'S' observado quando a pessoa é examinada de costas é diagnosticado clinicamente como:",
            [
                "Escoliose.",
                "Hiperlordose lombar fisiológica.",
                "Hipercifose torácica postural.",
                "Hérnia discal ciática.",
                "Espondilolistese congênita."
            ],
            "A",
            "A escoliose é uma deformidade tridimensional da coluna vertebral caracterizada pelo desvio lateral anormal do eixo da coluna quando vista em projeção frontal ou posterior."
        ),
        (
            "Organizações médicas e pediátricas recomendam que o peso total de uma mochila escolar carregada com livros e materiais didáticos não ultrapasse um percentual seguro do peso corporal do estudante. Qual é esse limite recomendado?",
            [
                "No máximo 10% do peso corporal do estudante.",
                "No máximo 50% do peso corporal do estudante.",
                "No mínimo 30% e no máximo 75% do peso corporal da criança.",
                "Não há limite numérico, desde que a mochila seja puxada em uma única mão.",
                "Exatamente o dobro da massa magra aferida em bioimpedância."
            ],
            "A",
            "Recomenda-se que a mochila escolar não ultrapasse 10% do peso corporal da criança ou adolescente (por exemplo, no máximo 4 kg para um aluno de 40 kg), com uso de ambas as alças acolchoadas nos ombros."
        ),
        (
            "A osteoporose é uma alteração metabólica óssea prevalente na população idosa, especialmente em mulheres na pós-menopausa. Qual alteração fisiopatológica define essa enfermidade?",
            [
                "Redução progressiva da densidade mineral e deterioração da microarquitetura do tecido ósseo, elevando drasticamente a fragilidade e o risco de fraturas.",
                "Superprodução descontrolada de cartilagem elástica nas vértebras, travando os movimentos do tronco.",
                "Aumento excessivo na quantidade de ferro no plasma, tornando os ossos pretos e pesados.",
                "Crescimento de osteoblastos gigantes que perfuram os pulmões e o pericárdio cardíaco.",
                "Fusão prematura de todos os ossos apendiculares em uma única peça rígida contínua."
            ],
            "A",
            "A osteoporose caracteriza-se pela perda de massa óssea e rarefação das trabéculas ósseas (desequilíbrio em que a reabsorção por osteoclastos supera a síntese por osteoblastos), tornando os ossos porosos e propensos a fraturas."
        ),
        (
            "Qual vitamina lipossolúvel sintetizada na pele sob a influência da radiação solar ultravioleta B (UVB) é essencial para a absorção intestinal eficiente do cálcio presente nos alimentos?",
            [
                "Vitamina D (colecalciferol).",
                "Vitamina C (ácido ascórbico).",
                "Vitamina B12 (cobalamina).",
                "Vitamina K1 (filoquinona).",
                "Vitamina A (retinol puro)."
            ],
            "A",
            "A vitamina D estimula a síntese de proteínas carreadoras de cálcio (como a calbindina) nos enterócitos do intestino delgado; sua carência prejudica a mineralização óssea, causando raquitismo em crianças e osteomalácia em adultos."
        ),
        (
            "Um praticante de musculação realiza o exercício de agachamento erguendo uma barra com pesos. Durante a subida do movimento (extensão do joelho contra a gravidade), qual grupo muscular anterior da coxa atua como agonista principal?",
            [
                "Quadríceps femoral.",
                "Bíceps braquial.",
                "Deltóide anterior.",
                "Latíssimo do dorso.",
                "Trapézio descendente."
            ],
            "A",
            "O músculo quadríceps femoral (composto por reto femoral, vasto lateral, vasto medial e vasto intermédio) estende a perna no joelho, operando como agonista motor potente na subida do agachamento."
        ),
        (
            "Diferentemente dos músculos esqueléticos voluntários, os músculos que revestem as paredes das artérias, do estômago e dos intestinos não apresentam estrias transversais visíveis e seu controle é autônomo. Esse tecido muscular é denominado:",
            [
                "Músculo liso (ou tecido muscular não estriado).",
                "Músculo estriado cardíaco ventricular.",
                "Músculo estriado esquelético apendicular.",
                "Tecido conjuntivo frouxo periósteo.",
                "Fáscia tendinosa calcificada."
            ],
            "A",
            "O músculo liso é formado por células mononucleadas fusiformes desprovidas de estriações transversais; sua contração é involuntária e lenta, controlada pelo sistema nervoso autônomo e mediadores hormonais."
        ),
        (
            "O coração dos mamíferos é constituído por um tipo de tecido muscular exclusivo que combina estriações transversais e contração involuntária rítmica contínua. Esse tecido é o:",
            [
                "Músculo estriado cardíaco (miocárdio).",
                "Músculo liso visceral involuntário.",
                "Músculo estriado esquelético somático.",
                "Periósteo medular osteogênico.",
                "Tecido epitelial sinovial lamelar."
            ],
            "A",
            "O miocárdio (músculo estriado cardíaco) possui células ramificadas unidas por discos intercalares com junções comunicantes, permitindo a propagação rápida do impulso elétrico de forma involuntária e sincrônica."
        ),
        (
            "Por que os ossos de uma pessoa que permanece muito tempo acamada ou de astronautas em gravidade zero perdem massa óssea rapidamente (osteopenia por desuso)?",
            [
                "Porque o tecido ósseo é piezoelétrico e responsivo a cargas mecânicas: sem impacto e tração muscular, os osteoblastos reduzem sua atividade enquanto os osteoclastos continuam reabsorvendo cálcio.",
                "Porque a gravidade zero evapora a água intracelular de todos os sarcômeros do corpo em minutos.",
                "Porque os osteoblastos se transformam em neurônios sensitivos e abandonam o tecido esquelético.",
                "Porque a ausência de peso faz com que o esqueleto se transforme inteiramente em gordura amarela.",
                "Porque o coração para de bombear hemácias nos vasos sanguíneos haversianos dos ossos longos."
            ],
            "A",
            "De acordo com a Lei de Wolff, o tecido ósseo adapta-se às forças mecânicas que sofre rotineiramente. A falta de carga mecânica e impacto inibe o estímulo anabólico dos osteoblastos, resultando em reabsorção líquida da massa óssea."
        ),
        (
            "Quando um músculo esquelético se contrai com tanta intensidade e duração que os vasos capilares locais ficam temporariamente colabados pela pressão interna, qual via metabólica anaeróbia emergencial produz energia e ácido lático?",
            [
                "Glicólise anaeróbia lática no citoplasma.",
                "Fosforilação oxidativa mitocondrial aeróbia.",
                "Ciclo de Krebs acelerado na matriz.",
                "Hematopoiese na medula óssea vermelha.",
                "Fotossíntese celular cloroplastidial."
            ],
            "A",
            "Sob esforço máximo sem oxigenação tecidual suficiente, as fibras musculares recorrem à glicólise anaeróbia citoplasmática, gerando ATP rapidamente e convertendo piruvato em lactato através da enzima desidrogenase lática."
        )
    ]

    dificeis = [
        (
            "Um estudante de 45 kg segura horizontalmente em sua mão um livro escolar com massa de 2 kg, mantendo o antebraço flexionado a 90 graus em relação ao braço. O cotovelo funciona como ponto de apoio da alavanca. A distância entre a articulação do cotovelo e o centro de gravidade do livro na mão é de 35 cm ($0{,}35 \\text{ m}$). O tendão do músculo bíceps insere-se na tuberosidade do rádio a uma distância de apenas 3,5 cm ($0{,}035 \\text{ m}$) da articulação do cotovelo. Considerando a aceleração da gravidade local como $g = 10 \\text{ m/s}^2$ e desprezando o peso do antebraço para simplificação do modelo físico, qual deve ser a força de tração desenvolvida pelo músculo bíceps para manter o sistema em equilíbrio estático rotacional?",
            [
                "200 Newtons.",
                "20 Newtons.",
                "2 Newtons.",
                "700 Newtons.",
                "35 Newtons."
            ],
            "A",
            "**Etapa 1: Determinação do peso resistente e dos braços de alavanca.**\nO peso do livro a ser sustentado na mão é calculado pela relação fundamental da gravidade terrestre:\n$$P = m \\cdot g = 2 \\text{ kg} \\times 10 \\text{ m/s}^2 = 20 \\text{ Newtons}$$\nIdentificamos os comprimentos dos respectivos braços de alavanca em relação ao eixo de rotação no cotovelo:\n- Braço de resistência da carga ($b_R$): $35 \\text{ cm} = 0{,}35 \\text{ metros}$\n- Braço de potência do músculo bíceps ($b_P$): $3{,}5 \\text{ cm} = 0{,}035 \\text{ metros}$",
            "**Etapa 2: Aplicação do princípio do torque em equilíbrio estático.**\nPara que o antebraço permaneça imóvel na posição horizontal, o somatório dos momentos de força (torques) em torno do ponto de apoio deve ser nulo:\n$$\\text{Torque da Força Muscular} = \\text{Torque do Peso Resistente}$$\n$$F_{\\text{bíceps}} \\times b_P = P_{\\text{livro}} \\times b_R$$\n$$F_{\\text{bíceps}} \\times 0{,}035 = 20 \\times 0{,}35$$\n$$F_{\\text{bíceps}} \\times 0{,}035 = 7$$\n$$F_{\\text{bíceps}} = \\frac{7}{0{,}035} = 200 \\text{ Newtons}$$\nAssim, para sustentar um livro de 2 kg (20 N), o músculo bíceps precisa aplicar 200 N de tração devido à desvantagem mecânica da alavanca interpotente."
        ),
        (
            "Em uma análise biomecânica do tornozelo humano na posição em que o indivíduo fica na ponta dos pés (alavanca inter-resistente), a força de compressão que desce pela tíbia sobre o tálus é igual ao peso corporal de $600 \\text{ Newtons}$. O ponto de apoio da alavanca localiza-se na articulação dos metatarsos com os dedos dos pés no solo. A linha de ação do peso do corpo dista $12 \\text{ cm}$ ($0{,}12 \\text{ m}$) do ponto de apoio anterior. O tendão calcâneo (de Aquiles), acionado pelo músculo tríceps sural da panturrilha, traciona o calcanhar verticalmente para cima a uma distância total de $18 \\text{ cm}$ ($0{,}18 \\text{ m}$) do ponto de apoio no solo. Calcule a força muscular de tração exercida pelo tendão calcâneo para sustentar o corpo em repouso nessa posição:",
            [
                "400 Newtons.",
                "600 Newtons.",
                "900 Newtons.",
                "120 Newtons.",
                "300 Newtons."
            ],
            "A",
            "**Etapa 1: Identificação dos elementos da alavanca inter-resistente.**\nNa alavanca de elevação plantar (ponta do pé):\n- O ponto de apoio situa-se na extremidade anterior (dedos no chão, $d = 0$).\n- A força resistente de compressão do peso corporal ($R = 600 \\text{ N}$) atua no tornozelo a uma distância $b_R = 0{,}12 \\text{ m}$ do apoio.\n- A força potente ($F_P$) gerada pelo tendão calcâneo atua na extremidade posterior do calcanhar a uma distância $b_P = 0{,}18 \\text{ m}$ do apoio anterior.",
            "**Etapa 2: Cálculo da força potente muscular por equilíbrio rotacional.**\nIgualando os momentos de rotação em torno do fulcro dos metatarsos:\n$$F_P \\times b_P = R \\times b_R$$\n$$F_P \\times 0{,}18 = 600 \\times 0{,}12$$\n$$F_P \\times 0{,}18 = 72$$\n$$F_P = \\frac{72}{0{,}18} = 400 \\text{ Newtons}$$\nPortanto, o músculo da panturrilha necessita desenvolver 400 N de força para suportar uma carga resistente corporal de 600 N, demonstrando a clássica vantagem mecânica de força de uma alavanca inter-resistente."
        ),
        (
            "A cabeça humana apoia-se sobre a primeira vértebra cervical (atlas), formando uma alavanca interfixa. O centro de gravidade da cabeça situa-se a $4 \\text{ cm}$ ($0{,}04 \\text{ m}$) à frente da articulação atlanto-occipital, criando uma tendência natural de tombamento da face para a frente. O peso da cabeça de um adulto é de aproximadamente $50 \\text{ Newtons}$. Os músculos extensores da nuca inserem-se na base do crânio a uma distância de $5 \\text{ cm}$ ($0{,}05 \\text{ m}$) atrás do ponto de apoio articular. Qual é a força muscular que a musculatura posterior do pescoço deve exercer continuamente para manter a cabeça na posição horizontal neutra olhando para a frente?",
            [
                "40 Newtons.",
                "50 Newtons.",
                "10 Newtons.",
                "125 Newtons.",
                "200 Newtons."
            ],
            "A",
            "**Etapa 1: Caracterização das grandezas na alavanca interfixa.**\nA articulação atlanto-occipital no topo da coluna cervical atua como ponto de apoio central fixo:\n- A força resistente é o peso da cabeça: $P_{\\text{cabeça}} = 50 \\text{ N}$, atuando com braço de resistência $b_R = 4 \\text{ cm} = 0{,}04 \\text{ m}$ à frente do apoio.\n- Os músculos da nuca aplicam força potente de tração com braço de potência $b_P = 5 \\text{ cm} = 0{,}05 \\text{ m}$ atrás do ponto de apoio.",
            "**Etapa 2: Determinação da força extensora necessária para equilíbrio.**\nAplicando o equilíbrio de torques opostos em relação ao apoio cervical:\n$$F_{\\text{nuca}} \\times b_P = P_{\\text{cabeça}} \\times b_R$$\n$$F_{\\text{nuca}} \\times 0{,}05 = 50 \\times 0{,}04$$\n$$F_{\\text{nuca}} \\times 0{,}05 = 2{,}0$$\n$$F_{\\text{nuca}} = \\frac{2{,}0}{0{,}05} = 40 \\text{ Newtons}$$\nAssim, os músculos da nuca mantêm uma tensão tônica isométrica contínua de 40 N para impedir que a cabeça caia para frente."
        ),
        (
            "Considere que um halterofilista sustenta um peso de $300 \\text{ Newtons}$ com a mão, mantendo o braço a 90 graus. O ponto de inserção do tendão do bíceps dista $4 \\text{ cm}$ ($0{,}04 \\text{ m}$) do cotovelo, e a distância do peso até o cotovelo é de $36 \\text{ cm}$ ($0{,}36 \\text{ m}$). Além disso, o antebraço do atleta possui um peso próprio de $20 \\text{ Newtons}$, cujo centro de massa localiza-se a $15 \\text{ cm}$ ($0{,}15 \\text{ m}$) do cotovelo. Qual é a força total de tração que o músculo bíceps deve gerar para sustentar esse sistema em repouso estático?",
            [
                "2.775 Newtons.",
                "320 Newtons.",
                "1.200 Newtons.",
                "4.500 Newtons.",
                "150 Newtons."
            ],
            "A",
            "**Etapa 1: Levantamento dos torques resistentes do sistema.**\nHá duas forças resistentes gerando rotação no sentido horário em torno do cotovelo:\n1. Torque do peso do halter na mão: $\\tau_1 = 300 \\text{ N} \\times 0{,}36 \\text{ m} = 108 \\text{ N}\\cdot\\text{m}$\n2. Torque do peso do próprio antebraço: $\\tau_2 = 20 \\text{ N} \\times 0{,}15 \\text{ m} = 3{,}0 \\text{ N}\\cdot\\text{m}$\nTorque resistente total a ser equilibrado: $\\tau_{\\text{total}} = 108 + 3{,}0 = 111 \\text{ N}\\cdot\\text{m}$.",
            "**Etapa 2: Cálculo da força potente desenvolvida pelo músculo bíceps.**\nO bíceps atua no sentido anti-horário com braço de alavanca $b_P = 0{,}04 \\text{ m}$:\n$$F_{\\text{bíceps}} \\times b_P = \\tau_{\\text{total}}$$\n$$F_{\\text{bíceps}} \\times 0{,}04 = 111$$\n$$F_{\\text{bíceps}} = \\frac{111}{0{,}04} = 2.775 \\text{ Newtons}$$\nA tração exercida pelo tendão do bíceps atinge o impressionante valor de 2.775 N (equivalente a sustentar mais de 270 kg na ponta do tendão)."
        ),
        (
            "Em um estudo de ergonomia escolar, um estudante de 40 kg carrega uma mochila com massa de 8 kg apoiada sobre um único ombro. A recomendação médica pediátrica fixa que a mochila não deve exceder 10% da massa corporal do aluno. Analise quantitativamente o excesso de massa transportado e o desfecho biomecânico decorrente do uso unilateral da mochila:",
            [
                "A mochila transporta 4 kg de excesso sobre o limite seguro (que seria de 4 kg), e o uso unilateral gera momento de força lateral que induz desvio compensatório da coluna (risco de escoliose postural).",
                "A mochila está dentro do limite regulamentar seguro, pois estudantes podem carregar até 50% de seu peso sem qualquer alteração articular.",
                "A mochila possui excesso de apenas 1 kg, sem provocar assimetria de torque muscular nos eretores da espinha dorsal.",
                "O uso em um único ombro é biomecanicamente mais recomendável que duas alças porque estimula a dilatação sinovial da escápula.",
                "A massa da mochila não afeta a coluna vertebral, pois todo o peso é transmitido unicamente para as falanges distais dos dedos das mãos."
            ],
            "A",
            "**Etapa 1: Análise percentual do limite de peso recomendado.**\nO limite máximo recomendado por consensos de ortopedia pediátrica é de 10% da massa corporal do estudante:\n$$\\text{Massa máxima segura} = 0{,}10 \\times 40 \\text{ kg} = 4 \\text{ kg}$$\nComo a mochila pesa 8 kg, o excesso é de $8 - 4 = 4 \\text{ kg}$ (100% acima do recomendado).",
            "**Etapa 2: Avaliação biomecânica do carregamento unilateral.**\nAo carregar a mochila em apenas uma alça sobre um ombro, o centro de gravidade do tronco é deslocado lateralmente, gerando um torque de inclinação constante. Para compensar esse desequilíbrio e manter os olhos no horizonte, a musculatura paravertebral do lado oposto contrai-se em sobrecarga assimétrica, forçando a coluna em curvatura lateral contínua (escoliose funcional postural)."
        ),
        (
            "Na junção neuromuscular esquelética, toxinas bacterianas e fármacos podem interferir drasticamente na sinalização química motora. A toxina botulínica impede a fusão das vesículas de acetilcolina na membrana pré-sináptica, enquanto o veneno curare bloqueia competitivamente os receptores nicotínicos pós-sinápticos no sarcolema. Qual é a consequência fisiológica direta comum a esses dois bloqueios sobre o sistema locomotor?",
            [
                "Paralisia muscular flácida, devido à incapacidade de gerar potencial de ação e despolarizar o sarcolema para liberar íons cálcio.",
                "Rigidez muscular espástica generalizada contínua por excesso de quebra de moléculas de ATP intracelular.",
                "Aceleração descontrolada do deslizamento de actina e miosina com hipertermia esquelética permanente.",
                "Multiplicação celular rápida de osteoblastos calcificando as fibras musculares em minutos.",
                "Estimulação parassimpática levando ao aumento involuntário da massa óssea do fêmur e tíbia."
            ],
            "A",
            "**Etapa 1: Compreensão dos mecanismos de ação farmacológica e toxicológica.**\n- A toxina botulínica cliva proteínas do complexo SNARE, bloqueando a exocitose pré-sináptica de acetilcolina na fenda sináptica.\n- O curare (tubocurarina) ocupa os receptores colinérgicos nicotínicos no sarcolema pós-sináptico, impedindo que a acetilcolina se ligue.",
            "**Etapa 2: Integração fisiopatológica do desfecho neuromuscular.**\nEm ambos os mecanismos, o resultado final é a ausência de influxo de íons $Na^+$ e a não despolarização da membrana da fibra muscular. Sem potencial de ação muscular, os canais de rianodina do retículo sarcoplasmático permanecem fechados, não há liberação de $Ca^{2+}$ para o citosol, os sarcômeros não encurtam e ocorre paralisia muscular flácida completa por ausência de contração motora."
        ),
        (
            "O sarcolema da fibra muscular propaga potenciais de ação que penetram profundamente na espessura da célula através de estruturas tubulares invaginadas especializadas. Como se denominam essas estruturas condutoras e qual é sua relevância funcional para o sincronismo da contração de milhões de sarcômeros simultâneos?",
            [
                "Túbulos transversos (Túbulos T); conduzem o potencial elétrico para o interior da célula, garantindo liberação uniforme e síncrona de cálcio por todas as cisternas do retículo sarcoplasmático.",
                "Canais de Havers; realizam o transporte de eritrócitos dos ossos para dentro dos feixes de actina periférica.",
                "Bainhas mielínicas musculares; aceleram a passagem de oxigênio gasoso dos capilares para a matriz mitocondrial.",
                "Discos intercalares de Schwalbe; produzem ácido hialurônico para lubrificar as miofibrilas durante o encurtamento.",
                "Fáscias elásticas aponeuróticas; transformam o cálcio citoplasmático em cristais de colágeno resistente."
            ],
            "A",
            "**Etapa 1: Descrição anatômica e histológica dos Túbulos T.**\nOs túbulos transversos (túbulos T) são invaginações cilíndricas profundas da membrana plasmática (sarcolema) que formam uma rede que circunda cada miofibrila na junção das bandas A e I.",
            "**Etapa 2: Função biomecânica no acoplamento excitação-contração.**\nDevido à grande espessura das fibras musculares esqueléticas, se o potencial de ação ficasse restrito à superfície externa, os sarcômeros centrais levariam muito tempo para serem ativados por difusão passiva. Os túbulos T propagam a onda de despolarização quase instantaneamente ao interior da fibra, acionando sensores de di-hidropiridina acoplados aos canais de rianodina do retículo sarcoplasmático e permitindo a contração uniforme de toda a fibra muscular."
        ),
        (
            "Em um experimento de fisiologia com uma preparação de fibra muscular isolada mantida in vitro, removeu-se completamente o ATP do meio citoplasmático enquanto se manteve alta concentração de íons cálcio livre ($Ca^{2+}$). Ao observar as proteínas contráteis em microscópio eletrônico, qual estado mecânico dos sarcômeros foi verificado?",
            [
                "Fibras travadas em estado de rigor molecular (pontes cruzadas de miosina permanentemente acopladas à actina sem relaxamento).",
                "Relaxamento completo e desmonte instantâneo de todos os filamentos de miosina e actina.",
                "Alongamento exponencial dos sarcômeros até o dobro do seu comprimento de repouso.",
                "Oscilação rítmica autônoma contínua entre contração e relaxamento a cada milissegundo.",
                "Fusão das linhas Z vizinhas formando esferas de cartilagem hialina amorfa."
            ],
            "A",
            "**Etapa 1: Papel do ATP no ciclo das pontes cruzadas.**\nO ciclo de contração exige ATP para duas etapas distintas:\n1. A quebra de ATP em ADP e Pi 'arma' a cabeça da miosina com energia potencial.\n2. A ligação de uma nova molécula de ATP à cabeça de miosina é absolutamente necessária para provocar a dissociação física entre o filamento de actina e a miosina.",
            "**Etapa 2: Desfecho na ausência de ATP com cálcio disponível.**\nCom a presença de cálcio, os sítios de ligação da actina continuam expostos e a miosina acopla-se à actina executando a flexão de tração. Porém, na ausência de novas moléculas de ATP para se ligarem à miosina, as pontes cruzadas tornam-se incapazes de se desprender da actina. O tecido muscular entra em rigidez molecular irreversível (análoga ao rigor mortis cadavérico)."
        ),
        (
            "Um médico ortopedista examina um paciente após trauma esportivo no joelho. O teste de gaveta anterior mostra deslocamento anômalo da tíbia para a frente em relação ao fêmur. Qual ligamento intra-articular fundamental teve sua integridade rompida nessa lesão?",
            [
                "Ligamento cruzado anterior (LCA).",
                "Ligamento colateral fibular lateral.",
                "Tendão patelar de fixação distal.",
                "Ligamento periodontal ósseo.",
                "Ligamento sacroilíaco posterior dorsal."
            ],
            "A",
            "**Etapa 1: Função biomecânica dos ligamentos cruzados do joelho.**\nO joelho é estabilizado internamente por dois robustos ligamentos cruzados que unem o fêmur à tíbia:\n- O Ligamento Cruzado Anterior (LCA) impede que a tíbia deslize anteriormente para a frente do fêmur durante forças de desaceleração e rotação.\n- O Ligamento Cruzado Posterior (LCP) impede que a tíbia se desloque para trás.",
            "**Etapa 2: Interpretação clínica do teste ortopédico.**\nO teste da gaveta anterior consiste em tracionar a extremidade proximal da tíbia para a frente com o joelho fletido a 90 graus. A translação anterior anormal do platô tibial evidencia a perda da restrição mecânica do LCA por estiramento com ruptura ligamentar parcial ou total, exigindo comumente reconstrução cirúrgica com enxerto tendíneo."
        ),
        (
            "Durante a consolidação óssea após uma fratura fechada do osso da tíbia, a regeneração não ocorre por simples colagem cicatricial conjuntiva; ela reproduz etapas da ossificação endocondral. Qual é a sequência cronológica correta dos eventos histológicos que restauram a resistência óssea?",
            [
                "Hematoma de fratura e inflamação $\\rightarrow$ Formação do calo cartilaginoso mole $\\rightarrow$ Substituição por calo ósseo duro (osso esponjoso imaturo) $\\rightarrow$ Remodelação por osteoclastos e osteoblastos formando osso compacto lamelar.",
                "Calcificação instantânea por osteoclastos $\\rightarrow$ Dilatação sinovial $\\rightarrow$ Crescimento de meniscos fibrosos $\\rightarrow$ Formação de osso sem vascularização.",
                "Remoção cirúrgica do periósteo $\\rightarrow$ Solidificação da medula amarela em osso compacto $\\rightarrow$ Ruptura dos tendões adjacentes.",
                "Invasão por tecido muscular estriado $\\rightarrow$ Produção de colágeno elástico $\\rightarrow$ Liquefação de cálcio nos capilares venosos.",
                "Formação imediata de osso compacto lamelar definitivo no primeiro minuto após o trauma sem passagem por fases intermediárias."
            ],
            "A",
            "**Etapa 1: Fases iniciais de resposta inflamatória e calo cartilaginoso.**\nImediatamente após a ruptura dos vasos ósseos e periósteos, forma-se um hematoma na fenda de fratura com migração de macrófagos e fibroblastos. Em poucos dias, condroblastos e fibroblastos depositam matriz rica em colágeno e proteoglicanos, gerando o calo mole (fibrocartilaginoso) que une provisoriamente os fragmentos.",
            "**Etapa 2: Ossificação e remodelação tecidual final.**\nCapilares sanguíneos invadem o calo mole e osteoblastos realizam osteogênese endocondral, substituindo a cartilagem por trabéculas ósseas mineralizadas (formação do calo ósseo duro de osso trabecular imaturo). Ao longo de vários meses, sob a ação das forças mecânicas diárias, osteoclastos e osteoblastos remodelam o calo, reabsorvendo os excessos e reconstituindo a arquitetura cortical compacta e o canal medular original com restauração plena da resistência mecânica."
        ),
        (
            "Em uma pessoa saudável, a concentração sérica de cálcio ionizado no sangue deve ser rigorosamente mantida em faixa estreita (em torno de $9$ a $10{,}5 \\text{ mg/dL}$). Se o nível plasmático de cálcio cai abaixo do normal, qual glândula endócrina secreta o hormônio restaurador da homeostase e qual é sua ação biológica direta sobre os ossos?",
            [
                "As glândulas paratireoides secretam o Paratormônio (PTH), que estimula a atividade dos osteoclastos a reabsorverem matriz óssea e liberarem cálcio para a circulação sanguínea.",
                "A glândula tireoide secreta Calcitonina, que paralisa imediatamente os osteoclastos forçando o cálcio a se depositar no esqueleto.",
                "A glândula hipófise anterior secreta Prolactina, que transforma os ossos longos em cartilagem flexível sem perda de sais minerais.",
                "A medula da suprarrenal secreta Adrenalina, que atua nas articulações sinoviais absorvendo o cálcio do líquido sinovial.",
                "O pâncreas secreta Glucagon, que estimula os eritrócitos a sintetizarem fosfato de cálcio insolúvel no fígado."
            ],
            "A",
            "**Etapa 1: Regulação hormonal do cálcio plasmático.**\nQuando ocorre hipocalcemia (queda de cálcio no sangue), os receptores sensíveis ao cálcio nas células principais das glândulas paratireoides detectam a variação e secretam o paratormônio (PTH).",
            "**Etapa 2: Ação osteoclástica na mobilização mineral.**\nO PTH atua nos osteoblastos para liberar o ligante RANKL, estimulando a diferenciação e ativação dos osteoclastos. Estes secretam íons hidrogênio e enzimas proteolíticas (como a catepsina K) sobre a matriz óssea, promovendo reabsorção osteoclástica e transferindo íons $Ca^{2+}$ e fosfato da reserva mineral do esqueleto diretamente para o sangue, normalizando a calcemia."
        ),
        (
            "Um atleta de corrida de longa distância (maratonista) possui predominância funcional de fibras musculares esqueléticas do Tipo I (oxidativas lentas), enquanto um velocista de 100 metros rasos possui predominância de fibras do Tipo IIx (glicolíticas rápidas). Compare as propriedades metabólicas e de fadiga dessas duas classes de fibras:",
            [
                "Fibras Tipo I possuem alto teor de mioglobina, muitas mitocôndrias, metabolismo oxidativo aeróbio e alta resistência à fadiga; fibras Tipo IIx possuem baixo teor de mioglobina, poucas mitocôndrias, via glicolítica rápida anaeróbia e fatigam-se rapidamente.",
                "Fibras Tipo I operam exclusivamente sem oxigênio gerando contrações supersônicas; fibras Tipo IIx realizam apenas respiração aeróbia e não contraem em esforços rápidos.",
                "Ambas as fibras possuem as mesmas características bioquímicas e diferem apenas pela presença de cálcio iônico em seus tendões.",
                "Fibras Tipo I não realizam quebra de ATP; fibras Tipo IIx sintetizam glicogênio a partir de cristais de queratina articular.",
                "Fibras Tipo I localizam-se somente no coração humano; fibras Tipo IIx formam a musculatura lisa dos vasos sanguíneos cerebrais."
            ],
            "A",
            "**Etapa 1: Características das Fibras Tipo I (vermelhas / oxidativas lentas).**\nAs fibras Tipo I apresentam diâmetro menor, densa vascularização capilar, elevadíssima concentração de mioglobina (o que lhes confere cor avermelhada) e grande volume mitocondrial. Possuem velocidade de contração moderada e hidrólise lenta de ATP, sendo altamente especializadas na produção sustentada de ATP por fosforilação oxidativa aeróbia com resistência extrema à fadiga.",
            "**Etapa 2: Características das Fibras Tipo IIx (brancas / glicolíticas rápidas).**\nAs fibras Tipo IIx apresentam maior diâmetro, menor suprimento vascular e menos mioglobina e mitocôndrias. Têm alta atividade da enzima miosina-ATPase e ricas reservas de glicogênio citoplasmático, desenvolvendo contrações de máxima potência e velocidade através da glicólise anaeróbia; contudo, acumulam subprodutos metabólicos rapidamente, atingindo a fadiga em poucos segundos de esforço anaeróbio intenso."
        ),
        (
            "Em uma alavanca biológica interpotente (antebraço), o músculo bíceps aplica sua força a $3 \\text{ cm}$ do ponto de apoio. Um objeto na mão situa-se a $30 \\text{ cm}$ do apoio. Se o tendão do bíceps encurtar-se $1 \\text{ cm}$ em uma fração de segundo, determine qual será o deslocamento linear percorrido pela mão na extremidade da alavanca e a razão de amplificação de movimento:",
            [
                "A mão desloca-se 10 cm, resultando em uma amplificação de movimento e velocidade de 10 vezes.",
                "A mão desloca-se exatamente 1 cm, pois as distâncias angulares são idênticas em qualquer ponto da barra.",
                "A mão desloca-se apenas 0,1 cm, havendo perda severa de amplitude de movimento.",
                "A mão desloca-se 30 cm, multiplicando o movimento por trinta vezes sem rotação no cotovelo.",
                "A mão não se move, pois o encurtamento do tendão gera apenas aquecimento térmico estático."
            ],
            "A",
            "**Etapa 1: Relação geométrica de semelhança de triângulos na rotação.**\nQuando a barra rígida do antebraço gira em torno do ponto de apoio (cotovelo), o ângulo de rotação $\\theta$ (em radianos) percorrido por qualquer ponto da alavanca é rigorosamente idêntico:\n$$\\Delta s = r \\cdot \\theta \\implies \\theta = \\frac{\\Delta s_{\\text{bíceps}}}{b_P} = \\frac{\\Delta s_{\\text{mão}}}{b_R}$$",
            "**Etapa 2: Cálculo da amplitude de deslocamento linear da mão.**\nSubstituindo os valores conhecidos:\n$$\\frac{1 \\text{ cm}}{3 \\text{ cm}} = \\frac{\\Delta s_{\\text{mão}}}{30 \\text{ cm}}$$\n$$\\Delta s_{\\text{mão}} = 1 \\times \\frac{30}{3} = 10 \\text{ cm}$$\nA razão de amplificação cinemática é:\n$$\\text{Ganho de velocidade/amplitude} = \\frac{b_R}{b_P} = \\frac{30 \\text{ cm}}{3 \\text{ cm}} = 10$$\nPortanto, cada centímetro de contração no músculo converte-se em 10 centímetros de deslocamento veloz na mão, justificando a evolução biológica dessa configuração anatômica."
        ),
        (
            "A espondilolistese e a hérnia de disco são lesões frequentes da coluna vertebral causadas por sobrecargas crônicas e má postura. Em relação à anatomia funcional do disco intervertebral, assinale a opção que explica corretamente o mecanismo patológico da hérnia de disco:",
            [
                "Ruptura ou fissura do anel fibroso periférico permitindo o extravasamento ou abaulamento do núcleo pulposo gelatinoso, comprimindo raízes nervosas adjacentes da medula espinhal.",
                "Crescimento de osteócitos gigantes no interior do canal carpal que bloqueiam o nervo óptico.",
                "Inflamação das membranas sinoviais que formam o líquido cefalorraquidiano dentro do crânio.",
                "Calcificação prematura de todas as cartilagens costais fundindo o esterno à vértebra atlas.",
                "Prolapso dos ligamentos colaterais do tornozelo para o interior dos discos torácicos vertebrais."
            ],
            "A",
            "**Etapa 1: Estrutura funcional do disco intervertebral.**\nCada disco intervertebral é constituído por duas partes integradas: uma porção periférica resistente formada por lâminas concêntricas de fibrocartilagem (o anel fibroso) e um centro hidrofílico viscoso e elástico rico em proteoglicanos (o núcleo pulposo), projetado para amortecer pressões axiais.",
            "**Etapa 2: Fisiopatologia da hérnia discal.**\nSob cargas mecânicas assimétricas excessivas (como erguer pesos pesados com a coluna curvada em flexão), as fibras do anel fibroso desgastam-se e sofrem microrrupturas. O núcleo pulposo sob pressão é empurrado posteriormente ou posterolateralmente, projetando-se para o canal vertebral ou forame intervertebral, onde comprime mecanicamente e inflama quimicamente a raiz de um nervo espinhal (como o nervo ciático), desencadeando dor intensa irradiada e deficits sensitivo-motores."
        ),
        (
            "Em uma pessoa que ingere dieta cronicamente carente de cálcio e sem exposição adequada à luz solar, a homeostase mineral do sangue é mantida à custa de qual mecanismo fisiológico esquelético adaptativo?",
            [
                "O hormônio paratormônio (PTH) permanece elevado continuamente, ativando os osteoclastos para retirar cálcio dos ossos e lançar no sangue, preservando a contração cardíaca e transmissão neural ao custo de perda de densidade óssea.",
                "O organismo começa a produzir cálcio do zero a partir da glicólise anaeróbia realizada nos eritrócitos.",
                "Os osteoblastos multiplicam a síntese de colágeno até transformar o esqueleto em aço biológico puro.",
                "A tireoide desliga a circulação do coração para economizar o pouco cálcio presente nas mitocôndrias.",
                "Os ossos absorvem cálcio do ar atmosférico por respiração cutânea através dos poros das costelas."
            ],
            "A",
            "**Etapa 1: Prioridade da homeostase plasmática sobre a integridade esquelética.**\nA calcemia estrita é vital para funções imediatas insubstituíveis: potenciais de ação neurológicos, contração do miocárdio cardíaco e cascata de coagulação sanguínea. A sobrevivência imediata depende da concentração plasmática de $Ca^{2+}$.",
            "**Etapa 2: Ação osteoclástica compensatória crônica.**\nNa carência alimentar prolongada de cálcio e vitamina D, o organismo eleva a secreção de PTH (hiperparatireoidismo secundário). O PTH mobiliza sistematicamente os estoques minerais do esqueleto por osteoclastogênese acelerada, retirando íons fosfato e cálcio das trabéculas ósseas para manter a concentração sanguínea estável, provocando osteopenia e osteoporose severa ao longo do tempo."
        ),
        (
            "Ao correr em alta velocidade, as articulações dos membros inferiores suportam forças verticais equivalentes a até 3 a 5 vezes o peso corporal total a cada passada. Qual conjunto de estruturas atua de maneira coordenada como sistema primário de amortecimento biológico para dissipar essa imensa energia cinética?",
            [
                "Cartilagens articulares hialinas, meniscos de fibrocartilagem, curvaturas elásticas do arco plantar do pé e contração excêntrica controlada dos músculos quadríceps e da panturrilha.",
                "Exclusivamente as suturas cranianas imóveis e as fontanelas que absorvem a pressão que sobe pelas pernas.",
                "Os dentes incisivos e molares que amortecem a onda de choque pelo impacto da mordida fechada.",
                "A medula óssea vermelha que liquefaz o cálcio intracelular transformando o fêmur em borracha macia.",
                "Os ossos do carpo e do metacarpo das mãos que se fecham em punho fechado para amortecer o solo."
            ],
            "A",
            "**Etapa 1: Estruturas passivas e anatômicas de amortecimento.**\nO impacto com o solo é inicialmente absorvido pelo coxim adiposo do calcâneo e pela deformação elástica dos arcos plantares longitudinal e transversal do pé. Em seguida, a cartilagem articular hialina e os meniscos fibrocartilaginosos do joelho deformam-se elasticamente sob compressão hidrostática do líquido sinovial, distribuindo a carga mecânica sobre áreas maiores de contato.",
            "**Etapa 2: Papel da contração muscular excêntrica ativa.**\nO principal dissipador de energia cinética durante a fase de apoio da corrida é o maquinário muscular: os músculos quadríceps femoral e tríceps sural realizam contração excêntrica (alongam-se sob tensão ativa resistida), funcionando como molas e freios dinâmicos que absorvem o impacto, protegendo os ossos e as superfícies cartilaginosas articulares contra fraturas por estresse e artrose precoce."
        ),
        (
            "Na patologia da Miastenia Gravis, o sistema imunológico do indivíduo produz autoanticorpos patológicos direcionados contra os receptores de acetilcolina na membrana pós-sináptica da placa motora. Qual é a manifestação clínica típica decorrente dessa alteração e como ela responde ao repouso?",
            [
                "Fraqueza muscular progressiva e fadiga rápida durante atividades repetitivas (como ptose palpebral e mastigação cansativa), que melhora temporariamente após períodos de repouso.",
                "Contração muscular convulsiva ininterrupta com quebra de dentes e fraturas ósseas espontâneas.",
                "Endurecimento imediato dos tendões de colágeno transformando as juntas em blocos de granito estático.",
                "Aumento extraordinário da força física muscular permitindo erguer o triplo do peso corporal sem esforço.",
                "Paralisia permanente dos neurônios sensitivos sem nenhum impacto sobre os músculos esqueléticos."
            ],
            "A",
            "**Etapa 1: Mecanismo fisiopatológico autoimune da Miastenia Gravis.**\nOs autoanticorpos ligam-se aos receptores nicotínicos de acetilcolina no sarcolema da junção neuromuscular, bloqueando-os competitivamente, induzindo sua endocitose e destruindo a arquitetura das pregas juncionais através do sistema complemento.",
            "**Etapa 2: Relação fisiológica entre esforço, fadiga e recuperação no repouso.**\nCom a redução drástica de receptores disponíveis, os potenciais de placa motora tornam-se submáximos. Durante o esforço repetitivo continuado, a liberação de acetilcolina a cada potencial decresce fisiologicamente (depleção pré-sináptica normal), e a transmissão neuromuscular falha progressivamente, manifestando-se como fraqueza muscular marcante e fadiga motora rápida. O repouso permite o restabelecimento do reservatório vesicular pré-sináptico de acetilcolina, recuperando temporariamente a força muscular."
        ),
        (
            "Em uma alavanca biológica interfixa da cabeça humana sobre a primeira vértebra cervical (atlas), a massa da cabeça é de $6 \\text{ kg}$ ($g = 10 \\text{ m/s}^2$, resultando em peso de $60 \\text{ Newtons}$). O centro de massa da face está localizado a $3 \\text{ cm}$ ($0{,}03 \\text{ m}$) à frente da junta articular. Os músculos posteriores da nuca aplicam sua tração de ancoragem a uma distância de $6 \\text{ cm}$ ($0{,}06 \\text{ m}$) atrás da articulação. Supondo que a cabeça esteja em equilíbrio estático perfeito, calcule a força total de compressão vertical que a primeira vértebra cervical (atlas) suporta sobre seus côndilos articulares:",
            [
                "90 Newtons.",
                "60 Newtons.",
                "30 Newtons.",
                "120 Newtons.",
                "180 Newtons."
            ],
            "A",
            "**Etapa 1: Determinação da força potente exercida pelos músculos da nuca.**\nAplicando a condição de equilíbrio de rotação em torno da junta atlanto-occipital:\n$$F_{\\text{nuca}} \\times b_P = P_{\\text{cabeça}} \\times b_R$$\n$$F_{\\text{nuca}} \\times 0{,}06 \\text{ m} = 60 \\text{ N} \\times 0{,}03 \\text{ m}$$\n$$F_{\\text{nuca}} \\times 0{,}06 = 1{,}8$$\n$$F_{\\text{nuca}} = \\frac{1{,}8}{0{,}06} = 30 \\text{ Newtons}$$",
            "**Etapa 2: Aplicação do equilíbrio de forças verticais sobre a vértebra de apoio.**\nPara o equilíbrio translacional estático da cabeça na direção vertical, o somatório de todas as forças verticais deve ser zero:\n$$\\sum F_y = 0 \\implies F_{\\text{suporte articular}} = P_{\\text{cabeça}} + F_{\\text{nuca}}$$\nAmbas as forças (o peso da cabeça de 60 N e a força muscular de 30 N para baixo) empurram o crânio contra a vértebra atlas:\n$$F_{\\text{compressão no atlas}} = 60 \\text{ N} + 30 \\text{ N} = 90 \\text{ Newtons}$$\nAssim, a articulação suporta a soma do peso da cabeça e da tração muscular equilibradora (90 N no total)."
        ),
        (
            "O osso longo humano típico é macroscopicamente dividido em três regiões anatômicas principais: epífises (extremidades dilatadas), metáfises (regiões de transição e crescimento) e diáfise (haste cilíndrica central). Sob a perspectiva biomecânica dos materiais, qual é a vantagem funcional de a diáfise ser um tubo oco preenchido por canal medular em vez de uma haste maciça pesada de osso cortical?",
            [
                "Maximiza o momento de inércia polar conferindo extrema resistência a flexões e torções com economia substancial de massa óssea e peso corporal.",
                "Permite que o ar atmosférico circule livremente do pulmão até os pés por dentro dos ossos.",
                "Possibilita o armazenamento de quilos de água doce para situações de desidratação extrema no deserto.",
                "Elimina a necessidade de circulação sanguínea no tecido ósseo tornando o esqueleto invulnerável.",
                "Facilita a fragmentação espontânea do osso em caso de corridas de longa distância."
            ],
            "A",
            "**Etapa 1: Princípios da resistência dos materiais aplicados aos tubos ocos.**\nEm engenharia mecânica e biomecânica, a resistência de um cilindro à flexão e à torção depende da distribuição de sua massa em relação ao eixo neutro central (segundo momento de área ou momento de inércia da seção transversal). Concentrar o material nas bordas periféricas afasta a massa do centro neutro.",
            "**Etapa 2: Vantagem biológica da relação resistência/peso.**\nUm tubo oco rígido com as mesmas dimensões externas de uma barra maciça oferece resistência biomecânica à flexão quase equivalente à haste maciça, mas com redução drástica no peso estrutural do organismo. Essa arquitetura tubular confere máxima rigidez e leveza funcional aos ossos longos, além de abrir o espaço central da cavidade medular para abrigar a medula óssea vermelha e amarela."
        ),
        (
            "Em uma lesão do sistema locomotor, qual é a distinção fundamental de prognóstico biológico e capacidade de regeneração tecidual espontânea entre uma fratura óssea fechada e uma lesão completa da cartilagem articular sinovial hialina de um jovem adulto?",
            [
                "O osso possui vascularização rica e células osteogênicas ativas regenerando-se com reconstituição perfeita do tecido original (restitutio ad integrum), enquanto a cartilagem articular é avascular e aneural, possuindo capacidade regenerativa espontânea quase nula e cicatrizando apenas com fibrocartilagem mecânica inferior.",
                "O osso nunca se regenera exigindo transplante de titânio, enquanto a cartilagem se reconstitui perfeitamente em 24 horas por divisão celular síncrona.",
                "Ambos os tecidos possuem capacidade idêntica de cicatrização acelerada através da deposição contínua de fibrina plasmática.",
                "O tecido ósseo dissolve-se no sangue e desaparece, enquanto a cartilagem forma novos neurônios sensitivos.",
                "A cartilagem regenera-se sintetizando cristais de apatita de ferro, superando a resistência do osso original."
            ],
            "A",
            "**Etapa 1: Fisiologia vascular e potencial osteogênico do tecido ósseo.**\nO osso é ricamente vascularizado por canais de Havers e Volkmann e envelopado pelo periósteo e endósteo repletos de células osteoprogenitoras e células-tronco mesenquimais. Essa infraestrutura nutricional e celular garante regeneração histológica autêntica, restaurando a arquitetura mineral sem deixar tecido cicatricial permanente.",
            "**Etapa 2: Avascularidade e limitação reparatória da cartilagem articular.**\nA cartilagem hialina articular adulta é completamente destituída de vasos sanguíneos, vasos linfáticos e inervação. Seus condrócitos maduros encontram-se isolados em lacunas na densa matriz extracelular, com baixíssima taxa de divisão mitótica e migração restrita. Lesões cartilaginosas não contam com a formação de hematoma reparador, não cicatrizam espontaneamente e, quando reparadas cirurgicamente, formam fibrocartilagem de colágeno Tipo I, mecanicamente inferior ao colágeno Tipo II original, predispondo à osteoartrose secundária."
        )
    ]

    print(f"Básicas: {len(basicas)}, Intermediárias: {len(intermediarias)}, Difíceis: {len(dificeis)}")

    # Geração das questões
    q_num = 1

    # Nível Básico
    for i, (enunciado, alts, gab, exp) in enumerate(basicas, 1):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF06CI09 | dificuldade: basico | objeto: integracao-sistema-locomotor -->")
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

    # Nível Intermediário
    for i, (enunciado, alts, gab, exp) in enumerate(intermediarias, 21):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF06CI09 | dificuldade: intermediario | objeto: integracao-sistema-locomotor -->")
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

    # Nível Difícil
    for i, (enunciado, alts, gab, et1, et2) in enumerate(dificeis, 41):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF06CI09 | dificuldade: dificil | objeto: integracao-sistema-locomotor -->")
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
    lines.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC/SEB, 2018.")
    lines.append("- DANGELO, José Geraldo; FATTINI, Carlo Américo. Anatomia Humana Sistêmica e Segmentar. 3. ed. São Paulo: Atheneu, 2007.")
    lines.append("- GUYTON, Arthur C.; HALL, John E. Tratado de Fisiologia Médica. 13. ed. Rio de Janeiro: Elsevier, 2017.")
    lines.append("- HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. Fundamentos de Física: Mecânica. 10. ed. Rio de Janeiro: LTC, 2016. v. 1.")
    lines.append("- TORTORA, Gerard J.; DERRICKSON, Bryan. Princípios de Anatomia e Fisiologia. 14. ed. Rio de Janeiro: Guanabara Koogan, 2016.")
    lines.append("")

    # Salva no arquivo temporário
    draft_path = "temp_draft.md"
    content = "\n".join(lines) + "\n"
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(content)
        
    print(f"Rascunho salvo em {draft_path}. Total de questões escritas: {q_num - 1}")

    # Executa o validador oficial Educamob
    target_path = "content/fundamental-2/6-ano/ciencias/cap-09-sistema-locomotor/ebooks/ef06ci09-exercicios.md"
    cmd = ["python", "validador_educamob.py", draft_path, target_path]
    print(f"Executando validador: {' '.join(cmd)}")
    result = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    
    print("OUTPUT DO VALIDADOR:")
    print(result.stdout)
    if result.stderr:
        print("ERRO / STDERR:")
        print(result.stderr)
        
    print(f"Exit code: {result.returncode}")
    return result.returncode

if __name__ == "__main__":
    create_cap09_questions()

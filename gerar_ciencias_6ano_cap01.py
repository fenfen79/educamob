# -*- coding: utf-8 -*-
"""
Script gerador da lista de 60 exercícios atômicos de Ciências do 6º Ano - Capítulo 01:
Objeto de Conhecimento: Misturas homogêneas, heterogêneas e soluções
Habilidade: EF06CI01
Destino: content/fundamental-2/6-ano/ciencias/cap-01-misturas-homogeneas-heterogeneas/ebooks/ef06ci01-exercicios.md
"""

import sys
import subprocess

def main():
    dest = "content/fundamental-2/6-ano/ciencias/cap-01-misturas-homogeneas-heterogeneas/ebooks/ef06ci01-exercicios.md"
    tmp = "temp_draft.md"

    lines = []
    lines.append("---")
    lines.append('série: "6º Ano do Ensino Fundamental"')
    lines.append('disciplina: "Ciências"')
    lines.append('objeto_de_conhecimento: "Misturas homogêneas, heterogêneas e soluções"')
    lines.append('ebook_fonte: "content/fundamental-2/6-ano/ciencias/cap-01-misturas-homogeneas-heterogeneas/ebooks/ef06ci01.md"')
    lines.append('habilidades: "EF06CI01"')
    lines.append("total_exercicios: 60")
    lines.append("distribuicao:")
    lines.append("  basico: 20")
    lines.append("  intermediario: 20")
    lines.append("  dificil: 20")
    lines.append("---")
    lines.append("")
    lines.append("# Lista de Exercícios: Misturas Homogêneas, Heterogêneas e Soluções Químicas")
    lines.append("")
    lines.append("## Nível Básico (Questões 1-20)")
    lines.append("")

    basicas = [
        (
            "Qual das seguintes alternativas apresenta uma mistura homogênea líquida de uso cotidiano?",
            [
                "Água mineral filtrada com cloreto de sódio totalmente dissolvido.",
                "Água pura misturada com óleo vegetal de cozinha.",
                "Água da torneira misturada com grãos de areia no fundo.",
                "Suco concentrado de maracujá com sementes inteiras boiando.",
                "Leite com pedaços sólidos de cereal de milho crocante."
            ],
            "A",
            "A água com sal totalmente dissolvido constitui uma solução monofásica homogênea, exibindo propriedades uniformes em toda a extensão."
        ),
        (
            "Em relação à definição de fase em um sistema material, como os cientistas caracterizam uma fase química?",
            [
                "Uma porção contínua e uniforme de matéria que apresenta as mesmas propriedades físicas e químicas em toda a sua extensão.",
                "A quantidade total de elementos químicos diferentes registrados na tabela periódica.",
                "O tempo necessário para que um líquido evapore totalmente sob o calor do Sol.",
                "A massa em quilogramas medida na balança de precisão de um laboratório.",
                "O volume de gás liberado exclusivamente durante reações de combustão explosiva."
            ],
            "A",
            "Fase é qualquer porção homogênea de um sistema, macroscopicamente e microscopicamente uniforme, delimitada por interfaces nítidas."
        ),
        (
            "Quando misturamos água líquida e óleo de soja em um copo de vidro transparente, por que observamos duas camadas separadas?",
            [
                "Porque a água e o óleo são líquidos imiscíveis que não se dissolvem mutuamente, formando um sistema heterogêneo bifásico.",
                "Porque a água ferve instantaneamente ao entrar em contato com o óleo vegetal.",
                "Porque o óleo dissolve a água transformando o líquido transparente em fumaça branca.",
                "Porque as moléculas de óleo realizam reações nucleares que repelem o oxigênio.",
                "Porque a gravidade só atua sobre a água puxando-a para cima enquanto o óleo cai."
            ],
            "A",
            "A polaridade da água e a apolaridade do óleo impedem a dissolução mútua, gerando duas fases imiscíveis com o óleo flutuando pela menor densidade."
        ),
        (
            "Um copo de vidro contém água mineral pura líquida e três cubos de gelo de água pura boiando. Quantos componentes químicos e quantas fases esse sistema apresenta?",
            [
                "Apenas um componente químico (água) e duas fases distintas (líquida e sólida).",
                "Dois componentes químicos diferentes e duas fases distintas.",
                "Apenas um componente químico e apenas uma fase líquida uniforme.",
                "Três componentes químicos diferentes e três fases sólidas.",
                "Dois componentes químicos e quatro fases gasosas em equilíbrio."
            ],
            "A",
            "O sistema é formado unicamente pela substância H2O (1 componente), presente nos estados sólido e líquido (2 fases)."
        ),
        (
            "Como é classificada tecnicamente toda mistura homogênea na química, independentemente de ela ser sólida, líquida ou gasosa?",
            [
                "Solução química.",
                "Coloide instável.",
                "Suspensão grosseira.",
                "Substância pura simples.",
                "Composto iônico precipitado."
            ],
            "A",
            "Toda mistura homogênea é, por definição científica, uma solução química monofásica."
        ),
        (
            "No preparo de um soro caseiro, dissolve-se completamente uma colher pequena de açúcar e uma pitada de sal em um copo de água filtrada. Nessa solução, o que a água representa?",
            [
                "O solvente da solução.",
                "O soluto precipitado.",
                "A fase dispersa insolúvel.",
                "O catalisador biológico sólido.",
                "A impureza heterogênea do sistema."
            ],
            "A",
            "A água atua como o solvente (componente dispersante majoritário) que dissolve o açúcar e o sal (solutos)."
        ),
        (
            "Qual das seguintes rochas ígneas comuns é um exemplo clássico de mistura heterogênea sólida com grãos visíveis a olho nu?",
            [
                "Granito, formado por quartzo, feldspato e mica.",
                "Ouro dezoito quilates polido.",
                "Aço inoxidável de talheres cirúrgicos.",
                "Vidro plano de janela temperado.",
                "Bronze de estátuas comemorativas."
            ],
            "A",
            "O granito é uma rocha heterogênea polifásica onde se distinguem nitidamente os minerais quartzo, feldspato e mica."
        ),
        (
            "Sobre o ar atmosférico seco e livre de poluição, qual é a sua classificação física correta como sistema material?",
            [
                "Mistura homogênea gasosa composta principalmente por nitrogênio e oxigênio.",
                "Substância pura simples formada exclusivamente por átomos isolados de oxigênio.",
                "Mistura heterogênea trifásica composta por água, óleo e pedras minerais.",
                "Suspensão mecânica opaca que impede a propagação de qualquer feixe de luz.",
                "Solução sólida de carbono metálico prensado sob alta pressão atmosférica."
            ],
            "A",
            "O ar atmosférico seco é uma solução homogênea de gases (mistura homogênea gasosa monofásica)."
        ),
        (
            "Quando apontamos uma caneta laser através de um copo com água pura com gotas de leite, o feixe torna-se visível no líquido. Qual é o nome desse fenômeno óptico?",
            [
                "Efeito Tyndall.",
                "Reflexão metálica.",
                "Sublimação coloidal.",
                "Sedimentação gravitacional.",
                "Ebulição isotérmica."
            ],
            "A",
            "O Efeito Tyndall é o espalhamento da luz por partículas coloidais em suspensão, tornando visível o caminho do feixe."
        ),
        (
            "Por que o leite integral de vaca, apesar de parecer branco e uniforme a olho nu, é classificado cientificamente como uma mistura heterogênea (coloide)?",
            [
                "Porque sob o microscópio óptico é possível visualizar gotículas de gordura e proteínas dispersas na água.",
                "Porque ele se transforma em pedra sólida pura instantaneamente ao ser aquecido no fogo.",
                "Porque o leite é composto por mercúrio líquido misturado com raspas de ferro metálico.",
                "Porque ele não contém nenhuma molécula de água em sua composição química natural.",
                "Porque a gordura do leite evapora transformando o líquido em gás carbônico incolor."
            ],
            "A",
            "O leite é uma emulsão coloidal: macroscópica mente parece uniforme, mas microscopicamente é heterogêneo com glóbulos de gordura e micelas proteicas."
        ),
        (
            "Identifique a liga metálica que representa um exemplo real de solução sólida homogênea:",
            [
                "Bronze, uma mistura homogênea sólida de cobre e estanho.",
                "Areia de praia úmida misturada com pedriscos.",
                "Concreto armado com brita e barras de ferro.",
                "Salada de frutas com maçã, banana e calda.",
                "Água barrenta de enxurrada com folhas secas."
            ],
            "A",
            "O bronze é uma solução sólida monofásica (liga metálica) onde os átomos de estanho estão dispersos homogeneamente no cobre."
        ),
        (
            "Se adicionarmos uma colher de areia em um copo com água líquida e agitarmos bastante, o que acontecerá após deixarmos o copo em repouso?",
            [
                "A areia depositar-se-á no fundo do copo por decantação, formando um sistema heterogêneo bifásico.",
                "A areia dissolver-se-á integralmente transformando a água em um gás incolor.",
                "A água reagirá com a areia formando uma barra de ouro sólida no topo.",
                "A mistura tornará-se uma solução homogênea monofásica límpida e transparente.",
                "O copo quebrará espontaneamente devido à dissolução ácida da sílica pura."
            ],
            "A",
            "A areia é insolúvel em água e mais densa, decantando no fundo e formando um sistema heterogêneo com duas fases (água líquida e areia sólida)."
        ),
        (
            "Qual das opções abaixo contém unicamente misturas heterogêneas?",
            [
                "Água com óleo, água com serragem e granito.",
                "Ar atmosférico limpo, vinagre e soro caseiro.",
                "Álcool 70%, água mineral e latão dourado.",
                "Ouro 18 quilates, água destilada e gás oxigênio puro.",
                "Salmoura totalmente dissolvida, vinagre e ar puro."
            ],
            "A",
            "Água com óleo (bifásico), água com serragem (bifásico) e granito (trifásico) são todas misturas heterogêneas."
        ),
        (
            "Em uma solução de vinagre comum de cozinha, qual substância química atua como o principal soluto dissolvido na água?",
            [
                "Ácido acético.",
                "Cloreto de sódio.",
                "Carbonato de cálcio.",
                "Óleo de soja.",
                "Gás hélio."
            ],
            "A",
            "O vinagre é uma solução aquosa cujo principal soluto é o ácido acético (cerca de 4% a 5% em volume)."
        ),
        (
            "O que diferencia fundamentalmente uma substância pura de uma mistura de substâncias?",
            [
                "A substância pura possui composição química fixa e pontos de fusão e ebulição constantes; a mistura possui composição variável e faixas de temperatura de mudança de estado.",
                "A substância pura é sempre líquida e as misturas são sempre sólidos cristalinos.",
                "A substância pura é encontrada apenas na Lua e as misturas existem apenas no solo da Terra.",
                "A substância pura não possui átomos em sua estrutura molecular interna.",
                "A mistura não pode ser separada por nenhum método físico ou mecânico conhecido."
            ],
            "A",
            "Substâncias puras exibem propriedades termodinâmicas bem definidas (pontos de fusão/ebulição fixos), enquanto misturas fervem e fundem em intervalos de temperatura variáveis."
        ),
        (
            "Um laboratorista mistura álcool etílico líquido e água destilada líquida em um frasco fechado. O que ele observará visualmente?",
            [
                "Uma única fase líquida homogênea e transparente, pois a água e o álcool são líquidos miscíveis em qualquer proporção.",
                "Duas camadas líquidas totalmente separadas com o álcool no fundo e a água flutuando.",
                "A solidificação instantânea dos dois líquidos formando pedras de gelo seco.",
                "A separação imediata de uma camada de pó preto no fundo do frasco.",
                "A formação de três fases gasosas coloridas com cheiro de enxofre."
            ],
            "A",
            "Água e etanol são totalmente miscíveis devido à formação de fortes ligações de hidrogênio mútuas, originando uma mistura homogênea monofásica."
        ),
        (
            "Qual componente do sangue humano em suspensão pode ser separado do plasma líquido através de uma centrífuga em laboratório clínico?",
            [
                "As células sanguíneas (glóbulos vermelhos, glóbulos brancos e plaquetas).",
                "O calor gerado pelo metabolismo do coração durante o repouso.",
                "A eletricidade estática armazenada nos vasos sanguíneos da pele.",
                "A radiação ultravioleta emitida pelas artérias pulmonares.",
                "O oxigênio molecular que é destruído durante a rotação mecânica."
            ],
            "A",
            "A centrifugação separa as fases de um coloide/suspensão por densidade: os elementos figurados celulares sedimentam no fundo, restando o plasma límpido no sobrenadante."
        ),
        (
            "Ao abrir uma garrafa de refrigerante ou água com gás, formam-se dezenas de bolhas gasosas que sobem pelo líquido. Nesse momento, o sistema deve ser classificado como:",
            [
                "Mistura heterogênea bifásica, composta por uma fase líquida e uma fase gasosa dispersa.",
                "Substância pura simples no estado sólido cristalino.",
                "Solução homogênea gasosa monofásica sem nenhuma partícula líquida.",
                "Mistura homogênea de quatro fases sólidas incolores.",
                "Sistema homogêneo porque as bolhas são invisíveis a olho nu."
            ],
            "A",
            "A liberação de bolhas de gás carbônico (CO2) na água açucarada líquida configura um sistema heterogêneo de duas fases (líquida e gasosa)."
        ),
        (
            "Qual é o estado físico do soluto e do solvente na liga metálica de latão utilizada na fabricação de torneiras e instrumentos de sopro?",
            [
                "Soluto sólido (zinco) dissolvido em solvente sólido (cobre).",
                "Soluto gasoso dissolvido em solvente líquido.",
                "Soluto líquido dissolvido em solvente gasoso.",
                "Soluto sólido boiando em água destilada gelada.",
                "Solvente líquido misturado com bolhas de ar quente."
            ],
            "A",
            "O latão é uma solução sólida homogênea formada por zinco (soluto sólido) disperso na matriz cristalina de cobre (solvente sólido)."
        ),
        (
            "Durante a preparação de café coado com filtro de papel, a água quente atravessa o pó retendo o pó e recolhendo as substâncias solúveis. O café coado na xícara é:",
            [
                "Uma solução aquosa homogênea de compostos solúveis do grão de café.",
                "Uma mistura heterogênea sólida formada por pedregulhos minerais.",
                "Uma substância pura composta de hidrogênio líquido puro.",
                "Um sistema bifásico com água embaixo e café puro flutuando seco.",
                "Um elemento químico isolado recém-descoberto na tabela periódica."
            ],
            "A",
            "O café coado límpido é uma mistura homogênea líquida (solução aquosa) contendo água e substâncias aromáticas e cafeína dissolvidas."
        )
    ]

    intermediarias = [
        (
            "Em um experimento de termodinâmica e solubilidade a 20 graus Celsius, sabe-se que o coeficiente de solubilidade do sal de cozinha (NaCl) em água é de 36 gramas de sal para cada 100 gramas de água. Se um estudante adicionar 50 gramas de NaCl em 100 gramas de água nessa temperatura e misturar bem, o que ocorrerá com o sistema final?",
            [
                "Dissolver-se-ão 36 gramas de sal na água, restando 14 gramas de sal sólido no fundo como corpo de chão, formando um sistema heterogêneo bifásico.",
                "Todas as 50 gramas de sal dissolver-se-ão integralmente formando uma solução homogênea insaturada.",
                "O sal reagirá quimicamente com a água transformando todo o líquido em gás cloro venenoso.",
                "A água congelará espontaneamente devido à absorção de calor pelo sal dissolvido.",
                "O sistema continuará sendo monofásico porque sais de cozinha nunca precipitam em água doce."
            ],
            "A",
            "O limite de saturação a 20°C é 36 g/100 g de água; o excesso de 14 g precipita no fundo, resultando em um sistema heterogêneo bifásico (solução saturada + corpo de chão)."
        ),
        (
            "Um recipiente cilíndrico fechado contém: água líquida pura, 20 mL de gasolina líquida (imiscível e menos densa que a água), um cubo de gelo de água pura flutuando na interface e ar atmosférico na parte superior. Quantos componentes químicos e quantas fases coexistem nesse sistema fechado?",
            [
                "Três componentes químicos principais (água, hidrocarbonetos da gasolina e mistura gasosa do ar) e quatro fases distintas (gasosa, gasolina líquida, gelo sólido e água líquida).",
                "Quatro componentes químicos e duas fases líquidas.",
                "Dois componentes químicos e duas fases sólidas homogêneas.",
                "Cinco componentes químicos e uma única fase líquida.",
                "Apenas um componente químico distribuído em quatro estados físicos."
            ],
            "A",
            "Fases presentes (4): ar gasoso, gasolina líquida, gelo sólido e água líquida. Componentes (3 principais): ar, gasolina e água (presente na fase líquida e sólida)."
        ),
        (
            "Por que todas as misturas formadas exclusivamente por gases em qualquer proporção (como gás hélio, gás nitrogênio e dióxido de carbono) são invariavelmente misturas homogêneas monofásicas?",
            [
                "Porque as moléculas gasosas possuem alta energia cinética e grande espaçamento intermolecular, difundindo-se espontaneamente e ocupando todo o volume de forma uniforme.",
                "Porque os gases atraem-se por gravidade eletrostática formando ligações metálicas rígidas.",
                "Porque os gases perdem sua massa atômica ao se misturarem tornando-se imateriais.",
                "Porque os gases sofrem combustão espontânea eliminando qualquer fronteira de densidade.",
                "Porque a pressão atmosférica comprime todos os gases até transformá-los em sólidos transparentes."
            ],
            "A",
            "A grande distância intermolecular e o movimento caótico contínuo dos gases garantem difusão completa e homogeneidade perfeita em escala molecular (sempre monofásicos)."
        ),
        (
            "Um perito criminalístico precisa determinar se um líquido transparente apreendido em um frasco sem identificação é uma solução verdadeira ou uma dispersão coloidal. Qual ensaio físico rápido ele deve realizar no laboratório?",
            [
                "Incidir um feixe de luz laser colimado no frasco em ambiente escuro e verificar a ocorrência do Efeito Tyndall.",
                "Pesar o frasco em duas balanças com calibrações térmicas diferentes.",
                "Aquecer o frasco até quebrar o vidro para observar o formato dos cacos.",
                "Congelar o líquido a 100 graus negativos e medir a velocidade do som no ar.",
                "Expor o líquido a um ímã de neodímio para verificar se ele atrai parafusos de ferro."
            ],
            "A",
            "O teste do Efeito Tyndall permite diferenciar imediatamente: soluções verdadeiras não espalham a luz (feixe invisível lateralmente); coloides espalham a luz tornando o trajeto visível."
        ),
        (
            "Sobre a composição e propriedades do ouro dezoito quilates utilizado em joalheria, por que os ourives misturam prata e cobre ao ouro puro em vez de utilizarem o ouro 24 quilates nativo?",
            [
                "Porque o ouro puro é excessivamente maleável e macio, e a solução sólida com cobre e prata aumenta a dureza e a resistência mecânica da joia.",
                "Porque o ouro puro enferruja rapidamente em contato com o ar e com a água do mar.",
                "Porque o ouro puro é radioativo e precisa ser desativado pelo cobre metálico.",
                "Porque a prata e o cobre tornam a peça mais leve permitindo que a joia flutue na água.",
                "Porque o ouro puro derrete em temperatura ambiente no verão brasileiro."
            ],
            "A",
            "O ouro 24k é muito mole para anéis e correntes; a liga de ouro 18k (75% ouro, 25% cobre/prata) é uma solução sólida que confere resistência mecânica e durabilidade."
        ),
        (
            "Em uma estação de tratamento de água municipal (ETA), adiciona-se sulfato de alumínio à água bruta para transformar partículas microscópicas de argila em suspensão em flocos gelatinosos pesados que afundam. Que tipo de transição de sistema material ocorre nessa etapa de floculação?",
            [
                "A agregação de partículas coloidais em suspensão grosseira heterogênea que decanta por gravidade.",
                "A transformação de uma solução aquosa salina em gás hidrogênio inflamável.",
                "A dissolução atômica da argila tornando a água uma solução pura de silício.",
                "A quebra das moléculas de água em oxigênio puro que evapora para o ar.",
                "A conversão do sulfato de alumínio em pedras preciosas de esmeralda sólida."
            ],
            "A",
            "A argila em suspensão coloidal é neutralizada pelo coagulante, agrupando-se em flocos densos (suspensão grosseira) que decantam facilmente nos tanques."
        ),
        (
            "Ao preparar uma xícara de chá com folhas soltas e adicionar açúcar em quantidade moderada que dissolve totalmente, como se caracteriza o sistema antes e depois de passar pelo infusor/peneira?",
            [
                "Antes de coar é um sistema heterogêneo bifásico (líquido com folhas sólidas); após coar é uma mistura homogênea líquida monofásica.",
                "Antes de coar é uma substância pura simples e após coar torna-se um coloide gasoso.",
                "O chá é sempre um sistema heterogêneo de quatro fases independentemente de ser coado.",
                "Antes de coar o açúcar flutua como gás e após coar transforma-se em sal de cozinha.",
                "A peneira transforma as moléculas de água em óleo de soja através de filtração atômica."
            ],
            "A",
            "As folhas de chá dispersas na água formam mistura heterogênea (fase sólida + fase líquida); ao reter as folhas, a solução de chá açucarada límpida torna-se monofásica homogênea."
        ),
        (
            "Dois líquidos transparentes e incolores, Líquido X e Líquido Y, são colocados em um mesmo tubo de ensaio. Após agitação vigorosa, eles separam-se em duas camadas nítidas com uma linha divisória perfeita entre elas. O que se pode deduzir sobre esses líquidos?",
            [
                "São líquidos imiscíveis com diferentes densidades e polaridades intermoleculares distintas.",
                "São compostos pela mesma substância química com temperaturas exatamente idênticas.",
                "Possuem rigorosamente a mesma densidade e misturam-se em nível atômico.",
                "Reagiram quimicamente destruindo a gravidade dentro do tubo de ensaio.",
                "São misturas gasosas que se condensaram por pressão magnética externa."
            ],
            "A",
            "A formação de duas fases líquidas comprova imiscibilidade (geralmente um polar e outro apolar) e diferença de densidade, que posiciona o mais denso no fundo."
        ),
        (
            "Um médico patologista observa uma amostra de sangue recém-coletado em um tubo com anticoagulante. O sangue aparenta ser um líquido vermelho uniforme. Após 10 minutos de centrifugação em alta rotação, o tubo exibe três frações sobrepostas: células vermelhas no fundo, uma película branca de leucócitos no meio e plasma amarelo translúcido no topo. Essa observação comprova que o sangue:",
            [
                "É um coloide/suspensão heterogênea cujas fases celulares separam-se sob aceleração centrífuga.",
                "É uma solução homogênea verdadeira que se decompôs por quebra de ligações atômicas.",
                "É uma substância pura simples que evapora com facilidade em tubos de vidro.",
                "Transformou-se em granito artificial devido à pressão centrífuga do motor.",
                "Contém óleo vegetal misturado com água destilada em proporções estequiométricas."
            ],
            "A",
            "O sangue é um sistema heterogêneo coloidal; a centrifugação acelera a sedimentação dos componentes celulares mais densos no fundo, isolando o plasma no topo."
        ),
        (
            "Em relação à maionese caseira feita com gema de ovo, óleo vegetal e vinagre, qual é a função das proteínas e fosfolipídios (como a lecitina) da gema no sistema?",
            [
                "Atuam como agentes emulsionantes que estabilizam a dispersão coloidal de gotículas de óleo na água.",
                "Destroem quimicamente todas as moléculas de gordura transformando-as em sal refinado.",
                "Fervem o vinagre por calor térmico para evaporar o excesso de líquido da mistura.",
                "Impedem a passagem de oxigênio tornando o alimento imune a bactérias para sempre.",
                "Solidificam o óleo em cristais de gelo que flutuam na superfície da maionese."
            ],
            "A",
            "A lecitina é um surfactante anfipático (possui extremidade polar e apolar) que reduz a tensão interfacial, estabilizando a emulsão de óleo em água da maionese."
        ),
        (
            "Se aquecermos uma amostra de água do mar filtrada em uma panela aberta até que toda a água evapore, o que restará no fundo da panela?",
            [
                "Uma crosta de cristais sólidos de sais minerais (como cloreto de sódio e magnésio) que estavam dissolvidos.",
                "Nenhum resíduo sólido porque a água do mar é uma substância pura simples volátil.",
                "Uma barra de ouro metálico puro de dez quilos gerada pela evaporação.",
                "Uma camada de óleo de baleia que se forma pela condensação do calor.",
                "Um gás azul escuro que explode em contato com o ar ambiente da cozinha."
            ],
            "A",
            "A água do mar é uma solução salina; a evaporação do solvente (água) força a cristalização e deposição dos solutos minerais sólidos no fundo."
        ),
        (
            "Um estudante de química prepara quatro sistemas diferentes em frascos idênticos contendo 100 mL de água a 25 graus Celsius: Frasco 1: 5 g de sal totalmente dissolvido; Frasco 2: 100 g de sal com 64 g de depósito sólido no fundo; Frasco 3: 20 mL de álcool etílico; Frasco 4: 20 mL de querosene. Quais desses frascos contêm misturas heterogêneas?",
            [
                "Os Frascos 2 e 4.",
                "Apenas o Frasco 1.",
                "Os Frascos 1 e 3.",
                "Apenas o Frasco 3.",
                "Todos os quatro frascos."
            ],
            "A",
            "O Frasco 2 tem solução salina + precipitado sólido (bifásico); o Frasco 4 tem água + querosene imiscível (bifásico). Frascos 1 e 3 são soluções homogêneas monofásicas."
        ),
        (
            "Por que a fumaça de queimadas e a neblina matinal são consideradas dispersões coloidais do tipo aerossol?",
            [
                "Porque consistem em micropartículas sólidas (na fumaça) ou gotículas líquidas (na neblina) dispersas em uma fase gasosa (ar).",
                "Porque são compostas exclusivamente por gás carbônico puro sem nenhuma partícula em suspensão.",
                "Porque são soluções sólidas com alta condutividade térmica e elétrica de metais nobres.",
                "Porque caem do céu como meteoritos incandescentes em noites de chuva de verão.",
                "Porque não sofrem espalhamento de luz transmitindo lasers sem nenhuma difusão."
            ],
            "A",
            "Fumaça é um aerossol sólido (partículas de cinza e fuligem em gás) e neblina é um aerossol líquido (microgotículas de água em gás), ambos coloides que espalham luz."
        ),
        (
            "Durante a fabricação do concreto na construção civil, misturam-se cimento em pó, água, areia média e pedras britadas de granito. Como se classifica o concreto endurecido estruturalmente?",
            [
                "Mistura heterogênea sólida polifásica de agregados minerais unidos por pasta de cimento hidratado.",
                "Solução homogênea gasosa de alta compressão piezoelétrica.",
                "Substância pura composta com ponto de fusão rigorosamente constante em zero grau.",
                "Solução líquida transparente capaz de conduzir ondas sonoras na velocidade da luz.",
                "Mistura monofásica em que todas as pedras se dissolvem no cimento em escala atômica."
            ],
            "A",
            "O concreto é um material compósito heterogêneo polifásico, exibindo interfaces nítidas entre a matriz de cimento, grãos de areia e agregados de brita."
        ),
        (
            "Em relação ao comportamento óptico de soluções verdadeiras e coloides, o que acontece com um feixe de luz monocromático ao atravessar uma solução aquosa límpida de cloreto de cálcio?",
            [
                "A luz atravessa sem ser espalhada lateralmente pelas partículas do soluto, tornando o trajeto do feixe invisível de lado.",
                "A luz divide-se em sete cores do arco-íris devido ao peso atômico do cálcio dissolvido.",
                "O feixe de luz é totalmente absorvido nos primeiros dois milímetros aquecendo a água a 100 graus.",
                "A luz sofre reflexão em 180 graus voltando em direção ao olho do experimentador.",
                "O líquido transforma-se em um gel viscoso fosforescente verde instantaneamente."
            ],
            "A",
            "Em soluções verdadeiras, íons hidratados são menores que 1 nm, não espalhando a luz visível (ausência de Efeito Tyndall; feixe invisível lateralmente)."
        ),
        (
            "Um joalheiro funde 750 gramas de ouro puro com 150 gramas de prata pura e 100 gramas de cobre puro, resfriando a mistura até a solidificação completa. Qual é o teor em quilates dessa liga e sua classificação?",
            [
                "Ouro 18 quilates (75% de ouro em massa), constituindo uma solução sólida homogênea.",
                "Ouro 24 quilates com três fases líquidas separadas por densidade.",
                "Mistura heterogênea trifásica onde o ouro flutua sobre a prata e o cobre.",
                "Substância pura composta formada por moléculas covalentes de ouro.",
                "Liga de bronze quebradiça com duas fases gasosas em equilíbrio."
            ],
            "A",
            "750 g em 1.000 g total representam 75% de ouro ($75\\% \\times 24 = 18\\text{ quilates}$), formando uma solução sólida monofásica homogênea."
        ),
        (
            "Se misturarmos álcool etílico comercial 96% com gasolina comum de posto (que é apolar), o que ocorrerá com esses dois líquidos?",
            [
                "Eles misturam-se perfeitamente formando uma mistura homogênea monofásica límpida.",
                "Eles separam-se instantaneamente em duas camadas líquidas com a gasolina no fundo.",
                "A gasolina dissolve o álcool transformando-o em pedras de carvão mineral seco.",
                "Ocorre uma explosão atômica imediata que destrói o recipiente de vidro.",
                "Eles formam um sistema trifásico com água líquida se formando no meio."
            ],
            "A",
            "O etanol possui cadeia carbônica apolar que confere miscibilidade total na gasolina automotiva, constituindo uma mistura homogênea líquida."
        ),
        (
            "No tratamento de efluentes industriais com separação de fases, quando um óleo mineral forma pequenas gotículas suspensas na água sem se dissolver, que processo mecânico permite acelerar a separação dessas fases?",
            [
                "Caixa separadora de água e óleo (SAO) operando por diferença de densidade e flotação natural do óleo.",
                "Destilação fracionada em fornos siderúrgicos a mil graus de temperatura.",
                "Eletrólise ígnea com fusão de cloreto de sódio a alta voltagem.",
                "Peneiramento com malhas de arame grosso de cinco centímetros.",
                "Queima do óleo com maçarico de acetileno dentro da tubulação de esgoto."
            ],
            "A",
            "Por ser imiscível e menos denso que a água ($\approx 0{,}85 \\text{ g/cm}^3$), o óleo sobe e aglutina-se na superfície por flotação na caixa separadora SAO."
        ),
        (
            "Um frasco com xarope medicinal infantil traz na bula a seguinte recomendação: 'Agite vigorosamente o frasco antes de usar'. Essa instrução revela que o medicamento é:",
            [
                "Uma suspensão heterogênea cujas partículas de princípio ativo sedimentam no fundo durante o repouso.",
                "Uma solução homogênea pura que se decompõe se não for agitada todos os dias.",
                "Um gás rarefeito sob alta pressão que precisa de calor para condensar.",
                "Uma barra de gelo que precisa ser quebrada com a força do movimento manual.",
                "Uma substância simples formada por átomos de hélio voláteis e instáveis."
            ],
            "A",
            "Xaropes em suspensão contêm princípios ativos sólidos dispersos em líquido; com o repouso eles sedimentam, exigindo agitação para homogeneizar a dose."
        ),
        (
            "Como se comporta a curva de aquecimento de uma mistura comum de água e sal quando comparada à curva de aquecimento da água pura destilada à pressão de 1 atmosfera?",
            [
                "A água pura ferve a temperatura constante de 100 graus Celsius; a mistura de água e sal inicia a ebulição acima de 100 graus e sua temperatura sobe continuamente durante a fervura.",
                "A água com sal ferve a zero grau e a água pura ferve a duzentos graus com temperatura variável.",
                "Ambas fervem exatamente na mesma temperatura constante sem nenhuma alteração termodinâmica.",
                "A água pura não possui ponto de ebulição e a mistura de sal ferve em temperatura negativa.",
                "A adição de sal faz a água ferver mais rápido em temperatura de cinquenta graus Celsius fixos."
            ],
            "A",
            "Substâncias puras fervem em temperatura fixa (patamar térmico); misturas comuns sofrem ebulição com temperatura continuamente ascendente devido ao aumento da concentração de soluto."
        )
    ]

    dificeis = [
        (
            r"Pela Regra das Fases de Josiah Willard Gibbs aplicada a equilíbrios termodinâmicos multiprotocolo sem reação química, o número de graus de liberdade intensivos independentes ($F$) de um sistema em equilíbrio é dado analiticamente por: $F = C - P + 2$, onde $C$ representa o número de componentes químicos independentes e $P$ é o número de fases em equilíbrio físico. Um sistema fechado em laboratório é preparado a partir de uma mistura heterogênea composta por água líquida, gelo de água pura boiando e vapor d'água em equilíbrio com seu líquido a uma pressão de 1 atmosfera. Determine o número de componentes ($C$), o número de fases ($P$) e os graus de liberdade ($F$) desse sistema. Em seguida, calcule quantos graus de liberdade restariam se adicionássemos cloreto de sódio suficiente para saturar a solução líquida mantendo cristais de sal não dissolvidos no fundo em contato com o gelo, água líquida salgada e vapor d'água.",
            [
                r"Inicialmente: $C = 1$ ($\text{H}_2\text{O}$), $P = 3$ (gelo, líquido, vapor) $\implies F = 1 - 3 + 2 = 0$ (sistema invariante no Ponto Triplo); com sal saturado e precipitado: $C = 2$ ($\text{H}_2\text{O}$ e $\text{NaCl}$), $P = 4$ (sal sólido, gelo sólido, solução líquida e vapor) $\implies F = 2 - 4 + 2 = 0$ (invariante, equilíbrio fixo a uma única temperatura e pressão determinadas).",
                "Inicialmente o sistema possui cinco graus de liberdade podendo variar temperatura, pressão e volume sem alterar as fases.",
                "O número de componentes com sal é de dez e as fases evaporam destruindo a regra de Gibbs.",
                "A regra das fases de Gibbs não tem validade física quando substâncias sólidas estão presentes no meio.",
                "O sistema inicial possui três graus de liberdade permitindo alterar livremente a temperatura de fusão."
            ],
            "A",
            r"Aplicação da Regra das Fases de Gibbs ao sistema unicomponente: No sistema água líquida + gelo + vapor d'água: Todos os estados físicos provêm de uma única espécie química: a molécula de água. Portanto, o número de componentes é $C = 1$. O sistema apresenta três estados de agregação macroscopicamente distintos separados por interfaces nítidas: fase sólida (gelo), fase líquida (água) e fase gasosa (vapor d'água), logo o número de fases é $P = 3$. Aplicando a equação termodinâmica fundamental de Gibbs: $F = C - P + 2 = 1 - 3 + 2 = 0$. Um grau de liberdade nulo ($F = 0$) significa que o sistema é *invariante*: as três fases da água pura só conseguem coexistir em equilíbrio termodinâmico estável em um único ponto fixo universal da natureza — o célebre Ponto Triplo da água ($T = 0{,}01^\circ\text{C} = 273{,}16\text{ K}$ e $P = 611{,}65\text{ Pa} \approx 0{,}006\text{ atm}$). Se qualquer parâmetro intensivo for alterado, pelo menos uma das fases desaparecerá.",
            r"Análise do sistema binário com adição de soluto e precipitação: Ao introduzir cloreto de sódio ($\text{NaCl}$) em quantidade superior ao limite de solubilidade: O número de componentes químicos independentes passa a ser $C = 2$ ($\text{H}_2\text{O}$ e $\text{NaCl}$). O sistema agora apresenta quatro fases distintas em equilíbrio termodinâmico: 1) Fase sólida 1: cristais de cloreto de sódio precipitados no fundo; 2) Fase sólida 2: cristais de gelo de água; 3) Fase líquida: solução aquosa salina saturada de $\text{NaCl}$; 4) Fase gasosa: vapor d'água em equilíbrio acima do líquido. Assim, o número de fases é $P = 4$. Recalculando os graus de liberdade de Gibbs: $F = C - P + 2 = 2 - 4 + 2 = 0$. O sistema permanece rigorosamente invariante ($F = 0$): a coexistência simultânea dessas quatro fases define um ponto eutético criocelular único e invariável na termodinâmica de soluções, demonstrando a elegância e precisão matemática da física dos sistemas materiais."
        ),
        (
            r"A solubilidade de sais inorgânicos em água varia termodinamicamente em função da temperatura de acordo com a entalpia de dissolução ($\Delta H_{\text{dissol}}$). A solubilidade do nitrato de potássio ($\text{KNO}_3$) em água é de $S_1 = 30 \text{ g}$ de sal por $100 \text{ g}$ de água a $20^\circ\text{C}$ e sobe para $S_2 = 110 \text{ g}$ de sal por $100 \text{ g}$ de água a $60^\circ\text{C}$. Um químico dissolve completamente $220 \text{ g}$ de $\text{KNO}_3$ em $200 \text{ g}$ de água destilada a $60^\circ\text{C}$, obtendo uma solução homogênea límpida. Em seguida, essa solução é resfriada lentamente sob agitação controlada até atingir a temperatura de equilíbrio de $20^\circ\text{C}$. Calcule analiticamente a massa de nitrato de potássio que se cristalizará no fundo do recipiente como corpo de chão (precipitado sólido) e a massa de solução aquosa saturada líquida que permanecerá sobrenadante.",
            [
                r"A massa cristalizada que precipita no fundo é de $160 \text{ g}$ de $\text{KNO}_3$ sólido e a massa de solução aquosa saturada líquida remanescente é de $260 \text{ g}$ ($200 \text{ g}$ de água contendo $60 \text{ g}$ de sal dissolvido).",
                "Todo o sal permanecerá dissolvido a 20 graus porque a solubilidade não depende da temperatura.",
                "A massa de precipitado será de 220 gramas com a água evaporando completamente.",
                "Apenas 10 gramas de sal precipitarão restando 410 gramas de solução gasosa no topo.",
                "O resfriamento destrói os íons de potássio transformando a solução em nitrogênio líquido."
            ],
            "A",
            r"Cálculo da solubilidade na temperatura final e separação do precipitado: Na temperatura de $60^\circ\text{C}$, o coeficiente de solubilidade é $110\text{ g}$ por $100\text{ g}$ de água. Em $200\text{ g}$ de água, a capacidade máxima de dissolução é: $m_{\text{máx}}(60^\circ\text{C}) = \frac{110\text{ g}}{100\text{ g H}_2\text{O}} \times 200\text{ g H}_2\text{O} = 220\text{ g}$. Como foram adicionados exatamente $220\text{ g}$, a solução a $60^\circ\text{C}$ estava perfeitamente saturada e sem corpo de chão. Ao resfriar o sistema para $20^\circ\text{C}$, a solubilidade cai para $30\text{ g}$ de sal por $100\text{ g}$ de água. Em $200\text{ g}$ de água, a massa máxima de $\text{KNO}_3$ que consegue permanecer termodinamicamente dissolvida na fase líquida é: $m_{\text{dissolvida}}(20^\circ\text{C}) = \frac{30\text{ g}}{100\text{ g H}_2\text{O}} \times 200\text{ g H}_2\text{O} = 60\text{ g}$.",
            r"Balanço de massa da fase líquida e do corpo de fundo precipitado: Pela Lei da Conservação das Massas (Lavoisier), a massa total de soluto presente no sistema ($220\text{ g}$) deve se distribuir entre a fase líquida saturada e a fase sólida cristalizada: $m_{\text{total}} = m_{\text{dissolvida}} + m_{\text{precipitado}} \implies m_{\text{precipitado}} = 220\text{ g} - 60\text{ g} = 160\text{ g}$ de cristais de nitrato de potássio no fundo. A fase líquida é composta pela água ($200\text{ g}$) somada ao sal que permaneceu dissolvido ($60\text{ g}$), totalizando uma massa de solução líquida saturada de: $m_{\text{solução líquida}} = 200\text{ g} + 60\text{ g} = 260\text{ g}$. A massa total do sistema heterogêneo bifásico resultante preserva-se rigorosamente: $160\text{ g (precipitado)} + 260\text{ g (solução)} = 420\text{ g}$, exemplificando o princípio fundamental de purificação por recristalização fracionada na indústria química e farmacêutica."
        ),
        (
            r"A termodinâmica da miscibilidade de líquidos é regida pela Variação da Energia Livre de Gibbs de Mistura: $\Delta G_{\text{mist}} = \Delta H_{\text{mist}} - T \Delta S_{\text{mist}}$. Para que dois líquidos se misturem espontaneamente formando uma solução homogênea monofásica a temperatura constante $T$, a condição termodinâmica obrigatória é $\Delta G_{\text{mist}} < 0$. Como a entropia de mistura entre dois líquidos é sempre positiva ($\Delta S_{\text{mist}} > 0$) devido ao aumento da desordem molecular espacial, por que a água líquida polar e o óleo mineral apolar (composto por hidrocarbonetos de cadeia longa) são completamente imiscíveis e formam uma mistura heterogênea bifásica, exibindo o chamado 'Efeito Hidrofóbico'?",
            [
                r"Porque a quebra das fortes ligações de hidrogênio intermoleculares entre as moléculas de água para acomodar cadeias carbônicas apolares é energeticamente muito desfavorável ($\Delta H_{\text{mist}} \gg 0$) e as moléculas de água formam uma 'gaiola' de solvatação ordenada ao redor do óleo ($\Delta S_{\text{água}} < 0$), resultando em $\Delta G_{\text{mist}} > 0$ e forçando a separação espontânea de fases.",
                "Porque o óleo mineral possui carga elétrica nuclear positiva que repele os elétrons da água por força gravitacional.",
                "Porque a água evapora instantaneamente em contato com hidrocarbonetos impedindo a dissolução líquida.",
                "Porque a densidade do óleo é zero no vácuo violando o princípio da conservação da energia de Einstein.",
                "A imiscibilidade decorre exclusivamente da viscosidade do óleo que impede o movimento mecânico da água."
            ],
            "A",
            r"Termodinâmica molecular do Efeito Hidrofóbico: Na água líquida pura, as moléculas de $\text{H}_2\text{O}$ estão unidas por uma densa rede tridimensional cooperativa de ligações de hidrogênio (energia de ligação de cerca de $20\text{ kJ/mol}$). O óleo mineral, por sua vez, é composto por alcanos apolares unidos por forças fracas de dispersão de London (van der Waals). Para misturar as duas espécies, seria necessário romper as ligações de hidrogênio altamente favoráveis entre moléculas de água vizinhas para criar cavidades intermoleculares capazes de acomodar as volumosas cadeias carbônicas hidrofóbicas. Como a interação atrativa dipolo-dipolo induzido entre a água e o alcano é muito fraca, o processo de mistura requer um custo entálpico positivo colossal: $\Delta H_{\text{mist}} \gg 0$ (processo fortemente endotérmico).",
            r"O fator entrópico das gaiolas de clatrato e a separação de fases: O fator ainda mais decisivo e sutil é a entropia estrutural da água ($\Delta S$). Quando uma molécula apolar de hidrocarboneto é forçada a entrar em contato com a água, as moléculas de $\text{H}_2\text{O}$ ao redor da cadeia apolar reorientam-se para manter suas ligações de hidrogênio entre si, congelando-se em uma estrutura altamente ordenada em forma de gaiola rígida e imóvel denominada *estrutura de clatrato*. Essa ordenação forçada das moléculas de água provoca uma queda drástica na entropia do solvente ($\Delta S_{\text{água}} < 0$). Inserindo esses termos na equação de Gibbs: $\Delta G_{\text{mist}} = \Delta H_{\text{mist}} - T \Delta S_{\text{mist}} > 0$. Como a variação de energia livre é estritamente positiva ($\Delta G_{\text{mist}} > 0$), o processo de homogeneização é não espontâneo e termodinamicamente proibido. O sistema minimiza sua energia livre separando-se espontaneamente em duas fases distintas com a menor área interfacial possível: uma fase aquosa densa no fundo e uma fase oleosa apolar na superfície, fundamentando a separação biológica das membranas lipídicas celulares."
        ),
        (
            r"No estudo físico-químico das dispersões coloidais e estabilidade de sistemas heterogêneos, a Teoria DLVO (desenvolvida por Derjaguin, Landau, Verwey e Overbeek) modela o potencial de energia de interação total entre duas partículas coloidais esféricas de raio $a$ separadas por uma distância $h$: $V_{\text{total}}(h) = V_{\text{vdW}}(h) + V_{\text{elec}}(h)$, onde $V_{\text{vdW}}$ é a atração atrativa de van der Waals e $V_{\text{elec}}$ é a repulsão eletrostática da dupla camada elétrica medida pelo Potencial Zeta ($\zeta$). Um leite coloidal ou efluente industrial torna-se instável e sofre coagulação e floculação espontânea quando o módulo do Potencial Zeta cai abaixo de um limiar crítico ($|\zeta| < 15 \text{ a } 20 \text{ mV}$). Qual é o mecanismo físico através do qual a adição de um eletrólito com cátions polivalentes (como o sulfato de alumínio, $\text{Al}_2(\text{SO}_4)_3$, liberando íons $\text{Al}^{3+}$) comprime a dupla camada elétrica (efeito da Lei de Schulze-Hardy) e anula a barreira de repulsão eletrostática, permitindo a separação de fases por coagulação?",
            [
                r"Os cátions trivalentes de alumínio ($\text{Al}^{3+}$) possuem altíssima densidade de carga elétrica, comprimindo drasticamente a espessura da dupla camada de Debye ($\kappa^{-1}$) e reduzindo o Potencial Zeta; a repulsão eletrostática colapsa e as forças atrativas de van der Waals passam a predominar, fazendo as partículas coloidais colidirem e aglutinarem-se em flocos pesados que decantam.",
                "O alumínio reage com o oxigênio aquecendo a água a mil graus e evaporando o líquido instantaneamente.",
                "A coagulação ocorre porque o sulfato de alumínio atrai as partículas coloidais por magnetismo de ferro.",
                "Os íons de alumínio dissolvem as partículas sólidas transformando-as em gás hélio incolor.",
                "A lei de Schulze-Hardy proíbe o uso de sais em coloides porque o sal congela a água à temperatura ambiente."
            ],
            "A",
            r"A estrutura da Dupla Camada Elétrica e a barreira de potencial da Teoria DLVO: Partículas coloidais em meio aquoso (como glóbulos de caseína no leite ou micelas de argila em água) adquirem carga elétrica superficial por ionização de grupos químicos ou adsorção preferencial de íons. Essa carga superficial atrai contra-íons do líquido circundante, formando a *Dupla Camada Elétrica* (Camada de Stern rígida interna mais Camada Difusa de Gouy-Chapman externa). A espessura característica dessa camada difusa é o comprimento de Debye: $\kappa^{-1} = \sqrt{\frac{\epsilon_r \epsilon_0 k_B T}{2000 e^2 N_A I}}$, onde $I$ é a força iônica da solução. O Potencial Zeta ($\zeta$) é o potencial elétrico no plano de cisalhamento hidrodinâmico da partícula. Quando duas partículas se aproximam sob agitação browniana, a sobreposição das duplas camadas elétricas gera uma força de repulsão eletrostática repulsiva: $V_{\text{elec}}(h) \propto \zeta^2 e^{-\kappa h}$.",
            r"O colapso da barreira de repulsão pela Lei de Schulze-Hardy e a floculação: Simultaneamente à repulsão elétrica, atua a atração quântica eletrodinâmica de longo alcance de van der Waals (forças de dispersão de London somadas em todo o volume das partículas): $V_{\text{vdW}}(h) = -\frac{A_H \cdot a}{12 h}$, onde $A_H$ é a constante de Hamaker. Em suspensões estáveis com $|\zeta| > 30\text{ mV}$, a curva de energia total $V_{\text{total}} = V_{\text{elec}} + V_{\text{vdW}}$ exibe uma barreira de energia potencial positiva alta ($E_{\text{barreira}} \gg k_B T$), impedindo o contato físico entre as partículas. Ao adicionar sulfato de alumínio ($\text{Al}_2(\text{SO}_4)_3$), a solução é inundada com cátions trivalentes $\text{Al}^{3+}$. Pela célebre *Lei de Schulze-Hardy*, a Concentração Crítica de Coagulação (CCC) é inversamente proporcional à sexta potência da valência do contra-íon: $\text{CCC} \propto \frac{1}{z^6}$. Para um cátion trivalente ($z = 3$), a eficiência de desestabilização é $3^6 / 1^6 = 729$ vezes superior à de um íon monovalente como $\text{Na}^+$. O íon $\text{Al}^{3+}$ penetra na camada difusa, neutraliza as cargas negativas da superfície coloidal e comprime o raio de Debye ($\kappa^{-1} \to 0$), fazendo o potencial zeta despencar para próximo de zero ($|\zeta| \approx 0$). Sem repulsão eletrostática, a atração de van der Waals domina irrestritamente em todas as distâncias: ao se chocarem pelo movimento browniano, as partículas aderem irreversivelmente no poço de potencial primário, aglutinando-se em agregados macroscópicos volumosos (flocos) que sedimentam por gravidade, permitindo a separação mecânica de fases em estações de tratamento de água."
        ),
        (
            r"A física óptica do Efeito Tyndall diferencia-se fundamentalmente do Espalhamento de Rayleigh puro (que ocorre em moléculas individuais de gases atmosféricos) pelo regime de tamanho das partículas dispersas modelado pela Teoria de Espalhamento de Gustav Mie. No espalhamento de Rayleigh por moléculas gasosas ($d \ll \lambda$, com diâmetro inferior a 1 nanômetro), a intensidade da luz espalhada é inversamente proporcional à quarta potência do comprimento de onda: $I_{\text{Rayleigh}} \propto \frac{1}{\lambda^4}$, o que faz a luz azul ($\lambda \approx 450 \text{ nm}$) ser espalhada cerca de dez vezes mais fortemente que a luz vermelha ($\lambda \approx 700 \text{ nm}$), originando o céu azul diurno. Em contrapartida, em um coloide típico (com partículas de tamanho $d \approx 200 \text{ nm} \text{ a } 1000 \text{ nm}$, comparáveis ao comprimento de onda da luz visível), o espalhamento obedece ao regime de Mie. Como a dependência espectral suave de Mie ($I_{\text{Mie}} \propto \frac{1}{\lambda^\alpha}$, onde $\alpha \approx 0 \text{ a } 1$) explica por que as nuvens no céu, o leite e a fumaça densa exibem coloração branca uniforme sob iluminação solar em vez de brilharem em azul intenso?",
            [
                r"Porque no regime de Mie as partículas coloidais possuem dimensões comparáveis ou superiores aos comprimentos de onda da luz visível, espalhando todos os comprimentos de onda (azul, verde e vermelho) com intensidades praticamente equivalentes; a recombinação óptica de todas as cores espalhadas juntas atinge a retina como luz branca uniforme.",
                "Porque as nuvens e o leite absorvem toda a luz solar emitindo apenas radiação gama esbranquiçada.",
                "Porque o espalhamento de Mie só ocorre no vácuo espacial congelado de acordo com a teoria de Einstein.",
                "Porque as partículas coloidais queimam os fótons azuis transformando a frequência da luz em calor cinético.",
                "A cor branca decorre da presença de tinta de cal adicionada artificialmente à atmosfera e ao leite."
            ],
            "A",
            r"A física do Espalhamento de Rayleigh em escala molecular: Quando a radiação eletromagnética da luz visível incide sobre partículas muito menores que o seu comprimento de onda ($d \le 0{,}1 \lambda$, ou seja, $d < 50\text{ nm}$), como as moléculas diatômicas de nitrogênio ($\text{N}_2$) e oxigênio ($\text{O}_2$) na atmosfera, o campo elétrico da onda induz um dipolo oscilante pontual. A potência total re-irradiada por esse dipolo eletromagnético obedece à equação de Rayleigh: $I_{\text{espalhada}}(\lambda) = I_0 \frac{8\pi^4 \alpha^2}{\lambda^4 r^2} (1 + \cos^2\theta)$. A sensibilidade extrema à quarta potência inversa do comprimento de onda ($1/\lambda^4$) favorece drasticamente comprimentos de onda curtos: $\frac{I_{\text{azul}}(450\text{ nm})}{I_{\text{vermelho}}(700\text{ nm})} \approx \left(\frac{700}{450}\right)^4 \approx (1{,}555)^4 \approx 5{,}85$ (aproximadamente seis a dez vezes mais potente para luz azul/violeta). É por esse mecanismo molecular estrito que a atmosfera límpida espalha a luz solar preferencialmente na cor azul.",
            r"O Espalhamento de Mie e a neutralidade cromática de coloides: Quando o sistema material transita para o domínio coloidal (gotículas de água em névoas e nuvens com diâmetros de $1\text{ a } 20 \, \mu\text{m}$, ou glóbulos de gordura e micelas de caseína no leite com $d \sim 100\text{ a } 1000\text{ nm}$), o diâmetro da partícula é comparável ou maior que o comprimento de onda da luz visível ($\lambda \approx 400\text{ a } 700\text{ nm}$). Nesse regime, as soluções analíticas rigorosas das Equações de Maxwell formuladas por Gustav Mie (1908) demonstram que as diferentes porções da partícula coloidal experimentam fases distintas da onda incidente: ocorrem ressonâncias dielétricas internas e interferências construtivas predominantemente na direção frontal (*forward scattering*). O expoente da dependência com o comprimento de onda despenca de $\alpha = 4$ para $\alpha \approx 0 \text{ a } 1$. Isso significa que o espalhamento de Mie é essencialmente *acromático*: a intensidade espalhada de fótons vermelhos ($\sim 700\text{ nm}$), verdes ($\sim 550\text{ nm}$) e azuis ($\sim 450\text{ nm}$) é praticamente idêntica. Quando a luz branca do Sol atinge a neblina, uma nuvem ou um copo de leite, todos os fótons do espectro visível sofrem múltiplos espalhamentos sucessivos sem seleção cromática. Ao emergirem da dispersão coloidal e incidirem simultaneamente sobre os três tipos de cones da retina humana, a síntese aditiva dessas frequências luminosas equilibradas projeta no cérebro a percepção visual do branco leitoso opaco imaculado."
        ),
        (
            r"Em química ambiental, farmacologia e toxicologia de poluentes, o Coeficiente de Partição Octanol-Água ($K_{\text{ow}}$ ou $\log K_{\text{ow}}$) é o parâmetro físico-químico internacionalmente consagrado para quantificar a lipofilicidade e a partição de uma substância entre duas fases líquidas imiscíveis em equilíbrio a $25^\circ\text{C}$: $K_{\text{ow}} = \frac{[\text{Soluto}]_{\text{octanol}}}{[\text{Soluto}]_{\text{água}}}$. O pesticida organoclorado DDT ($\text{C}_{14}\text{H}_9\text{Cl}_5$) possui um altíssimo coeficiente de partição: $\log K_{\text{ow}} = 6{,}0 \implies K_{\text{ow}} = 10^6 = 1.000.000$. Um frasco de laboratório contendo uma mistura heterogênea bifásica de 100 mL de 1-octanol líquido e 100 mL de água líquida é dopado com $1{,}001 \text{ miligrama}$ de DDT e agitado vigorosamente até atingir o equilíbrio de fases termodinâmico completo. Calcule a massa de DDT (em miligramas e microgramas) que se concentrará na fase de octanol e a massa que restará na fase aquosa, explicando por que compostos com alto $\log K_{\text{ow}}$ sofrem bioacumulação em tecidos adiposos e biomagnificação trófica nas cadeias alimentares.",
            [
                r"A massa de DDT na fase orgânica de octanol é de exatamente $1{,}000 \text{ mg}$ ($99{,}999\%$) e na fase aquosa resta apenas $0{,}001 \text{ mg}$ ($1 \, \mu\text{g}$); por ser um milhão de vezes mais solúvel em lipídios e solventes apolares do que em água, o DDT acumula-se preferencialmente no tecido adiposo e gordura de peixes e aves predadoras sem ser excretado na urina aquosa.",
                "A massa de DDT divide-se igualmente em 50% para cada líquido porque ambos têm o mesmo volume.",
                "O DDT evapora integralmente transformando-se em gás cloro que destrói a camada de ozônio da sala.",
                "A fase aquosa absorve 100% do pesticida porque a água destrói substâncias apolares por eletrólise.",
                "O coeficiente de partição Kow é zero para pesticidas organoclorados segundo a convenção de Estocolmo."
            ],
            "A",
            r"Cálculo quantitativo da partição de equilíbrio bifásico de Nernst: Pela Lei de Distribuição de Nernst, a razão entre as concentrações de um soluto em equilíbrio químico entre duas fases líquidas imiscíveis em temperatura e pressão constantes é estritamente constante: $K_{\text{ow}} = \frac{C_{\text{oct}}}{C_{\text{água}}} = \frac{m_{\text{oct}} / V_{\text{oct}}}{m_{\text{água}} / V_{\text{água}}}$. Como os volumes das duas fases são rigorosamente idênticos ($V_{\text{oct}} = V_{\text{água}} = 100\text{ mL} = 0{,}10\text{ L}$), a razão simplifica-se para a razão direta entre as massas do soluto: $K_{\text{ow}} = \frac{m_{\text{oct}}}{m_{\text{água}}} = 10^6 = 1.000.000 \implies m_{\text{oct}} = 10^6 \cdot m_{\text{água}}$. Pela conservação da massa total do pesticida adicionado: $m_{\text{oct}} + m_{\text{água}} = m_{\text{total}} = 1{,}001\text{ mg}$. Substituindo: $10^6 \cdot m_{\text{água}} + m_{\text{água}} = 1{,}001\text{ mg} \implies m_{\text{água}} (1.000.001) = 1{,}001\text{ mg} \implies m_{\text{água}} = \frac{1{,}001\text{ mg}}{1.000.001} = 0{,}001\text{ mg} = 1 \, \mu\text{g}$ (um micrograma). Portanto, a massa particionada na fase de octanol é: $m_{\text{oct}} = 1{,}001\text{ mg} - 0{,}001\text{ mg} = 1{,}000\text{ mg}$ ($99{,}999\%$ do total adicionado).",
            r"Mecanismos toxicológicos de Bioacumulação e Biomagnificação: O 1-octanol ($\text{CH}_3(\text{CH}_2)_7\text{OH}$) é adotado como modelo biológico padrão porque sua estrutura de cadeia alifática de 8 carbonos com grupo polar terminal mimetiza com exatidão a polaridade das bicamadas fosfolipídicas e dos triglicerídeos do tecido adiposo animal. Moléculas hidrofílicas ($\log K_{\text{ow}} < 1$) dissolvem-se na água extracelular e são prontamente filtradas pelos glomérulos renais e excretadas na urina. Em contrapartida, moléculas persistentes com altíssimo $\log K_{\text{ow}} \ge 5$ (como os agrotóxicos organoclorados DDT, dieldrin e os PCBs) são praticamente insolúveis na água do sangue, mas possuem afinidade termodinâmica colossal pela gordura corporal. Ao serem ingeridos por organismos aquáticos microscópicos (zooplâncton), o DDT fixa-se irreversivelmente nas membranas celulares e adipócitos (*bioacumulação*). Quando peixes pequenos devoram milhares de zooplânctons, acumulam todo o pesticida em seus tecidos sem metabolizá-lo; peixes maiores devoram centenas de peixes pequenos, e aves de rapina de topo de cadeia (como a águia-pescadora e o falcão-peregrino) devoram os peixes grandes. A cada nível trófico consecutivo, a concentração de DDT por quilograma de biomassa multiplica-se por ordens de magnitude (*biomagnificação trófica*), atingindo níveis tóxicos crônicos que inibem a enzima anidrase carbônica no oviduto das aves, afinando as cascas dos ovos até que se quebrem durante a incubação, catástrofe ecológica desvendada por Rachel Carson em seu clássico 'Primavera Silenciosa' (1962)."
        ),
        (
            r"Em ciência dos materiais e metalurgia física, as 'Soluções Sólidas Metálicas' podem ocorrer sob duas arquiteturas cristalográficas fundamentais: Soluções Sólidas Substitucionais (onde átomos do soluto substituem átomos do solvente nas posições da rede cristalina) e Soluções Sólidas Intersticiais (onde átomos de soluto muito pequenos alojam-se nos vazios e interstícios entre os átomos da matriz). As célebres 'Regras de Hume-Rothery' estabelecem quatro condições empíricas para que dois metais formem uma solução sólida substitucional com solubilidade completa ilimitada (100% homogênea em qualquer proporção): 1) Diferença de raios atômicos inferior a 15% ($|\Delta r|/r_{\text{solvente}} < 0{,}15$); 2) Mesma estrutura de rede cristalina; 3) Eletronegatividade similar; 4) Mesma valência química. Por que a liga de Cobre e Níquel (Monel / Cuproníquel) forma uma solução sólida substitucional perfeita de solubilidade ilimitada, enquanto a liga de Ferro e Carbono (o Aço) forma forçosamente uma solução sólida intersticial com solubilidade máxima de carbono limitada a apenas cerca de 2,14% em massa na austenita?",
            [
                r"Porque cobre e níquel possuem raios atômicos quase idênticos (diferença de apenas ~2,5%), mesma rede cristalina cúbica de faces centradas (CFC) e eletronegatividades próximas, preenchendo todas as regras de Hume-Rothery; enquanto o átomo de carbono é muito menor que o ferro e aloja-se nos interstícios da rede, distorcendo elasticamente a estrutura e limitando a solubilidade máxima a 2,14% antes de precipitar carbeto de ferro (cementita).",
                "Porque o carbono evapora como diamante líquido impedindo a fusão com o ferro metálico.",
                "Porque cobre e níquel são elementos gasosos que se condensam sob a gravidade da Terra.",
                "As regras de Hume-Rothery proíbem a existência de soluções sólidas com mais de um metal.",
                "O ferro não aceita carbono porque o aço é uma mistura heterogênea de borracha com quartzo."
            ],
            "A",
            r"Análise cristalográfica do par Cobre-Níquel pelas Regras de Hume-Rothery: O cobre ($\text{Cu}$, número atômico 29) e o níquel ($\text{Ni}$, número atômico 28) são vizinhos na tabela periódica e exibem compatibilidade atômica quase perfeita: 1) *Fator de tamanho atômico:* O raio atômico do cobre é $r_{\text{Cu}} \approx 0{,}128\text{ nm}$ e o do níquel é $r_{\text{Ni}} \approx 0{,}125\text{ nm}$. A diferença percentual relativa é: $\frac{|\Delta r|}{r} = \frac{|0{,}128 - 0{,}125|}{0{,}128} = \frac{0{,}003}{0{,}128} \approx 2{,}34\%$, valor infinitamente inferior ao teto de $15\%$ de Hume-Rothery; 2) *Estrutura cristalina:* Ambos os metais cristalizam na rede cúbica de faces centradas (CFC, *FCC*); 3) *Eletronegatividade de Pauling:* Cu ($1{,}90$) e Ni ($1{,}91$), praticamente nula; 4) *Valências químicas:* Ambos operam com valências comuns $+2$. Em virtude do preenchimento estrito de todos os critérios, átomos de níquel podem substituir aleatoriamente átomos de cobre em qualquer sítio da rede cristalina sem gerar distorções elásticas severas na rede, formando um diagrama de fases isomorfo contínuo com miscibilidade sólida completa de 0% a 100% de concentração (solução sólida substitucional perfeita).",
            r"Cristalografia do Aço e a solubilidade intersticial limitada do Carbono: Em contrapartida, no sistema Ferro-Carbono: O raio atômico do ferro é $r_{\text{Fe}} \approx 0{,}126\text{ nm}$, enquanto o raio covalente do carbono é de apenas $r_{\text{C}} \approx 0{,}077\text{ nm}$. A razão de raios atômicos é $\frac{r_{\text{C}}}{r_{\text{Fe}}} \approx \frac{0{,}077}{0{,}126} \approx 0{,}61$. Como o carbono é muito pequeno para substituir um átomo de ferro na rede, ele se aloja nos interstícios octaédricos vazios entre os átomos de ferro da matriz cristalina (solução sólida intersticial). No entanto, o raio do sítio intersticial da austenita (fase CFC $\gamma$-Fe) mede apenas cerca de $0{,}052\text{ nm}$, sendo consideravelmente menor que o raio do átomo de carbono ($0{,}077\text{ nm}$). A inserção forçada do carbono dilata a rede cristalina, acumulando uma tremenda energia elástica de deformação de rede (*strain energy*). Conforme a concentração de soluto sobe, a energia de deformação supera a entalpia de mistura: o sistema atinge o limiar de saturação termodinâmica em rigorosamente $2{,}14\%$ de carbono a $1.147^\circ\text{C}$ (e apenas $0{,}022\%$ na ferrita CCC a $727^\circ\text{C}$). Acima desse teor crítico de carbono, o excesso de soluto precipita obrigatoriamente na forma de uma nova fase intermetálica cerâmica extremamente dura e quebradiça — a Cementita ($\text{Fe}_3\text{C}$), transformando o aço monofásico em um sistema heterogêneo polifásico bifásico perolítico de alta resistência mecânica."
        ),
        (
            r"O comportamento de fluidos puros no Ponto Crítico e a transição para Fluidos Supercríticos (como o dióxido de carbono supercrítico, $\text{scCO}_2$, operando acima de $T_c = 31{,}1^\circ\text{C}$ e $P_c = 73{,}8 \text{ bar}$) eliminam a distinção física entre a fase líquida e a fase gasosa. Conforme um recipiente fechado de volume constante contendo líquido e vapor em equilíbrio é aquecido progressivamente em direção à temperatura crítica ($T \to T_c$), a densidade da fase líquida diminui (devido à dilatação térmica volumétrica) e a densidade da fase de vapor aumenta exponencialmente (devido à vaporização sob alta pressão). Pela teoria da Tensão Superficial e a equação de Eötvös ($\gamma \propto (T_c - T)$), o que acontece com a tensão interfacial e com o menisco que separa a fase líquida da fase gasosa no instante exato em que a temperatura atinge o Ponto Crítico ($T = T_c$)?",
            [
                r"A tensão superficial da interface líquida anula-se rigorosamente ($\gamma = 0$) e a densidade do líquido iguala-se perfeitamente à densidade do vapor; a linha de fronteira do menisco desvanece e desaparece por completo, transformando o sistema heterogêneo bifásico em uma única fase homogênea fluida supercrítica contínua.",
                "O menisco transforma-se em uma chapa de aço sólido espessa separando os gases por vácuo.",
                "A água líquida congela em gelo cristalino enquanto o gás carbônico sofre combustão atômica.",
                "O fluido supercrítico separa-se em dez fases coloridas que giram em redemoinhos magnéticos.",
                "A densidade do líquido torna-se infinita quebrando as paredes de qualquer recipiente metálico."
            ],
            "A",
            r"Física do equilíbrio líquido-vapor em direção ao Ponto Crítico: Em temperaturas subcríticas ($T < T_c$), as forças atrativas intermoleculares de van der Waals no interior do líquido denso são muito mais intensas do que no vapor rarefeito. As moléculas na superfície do líquido experimentam uma atração líquida resultante dirigida para o interior da fase líquida, gerando uma energia livre de interface por unidade de área denominada Tensão Superficial ($\gamma$, em $\text{N/m}$). Essa descontinuidade de densidade e índice de refração produz a interface física visível a olho nu — o menisco curvo de separação de fases. Pela célebre Equação de Eötvös e a Lei de Ramsay-Shields: $\gamma \left(\frac{M}{\rho_L - \rho_V}\right)^{2/3} = k (T_c - T)$, a tensão superficial decai continuamente de forma linear com a elevação da temperatura.",
            r"O desaparecimento do menisco e a unificação em Fluido Supercrítico: Conforme o sistema aproxima-se do Ponto Crítico ($T \to T_c$): 1) A agitação térmica expande a fase líquida, reduzindo sua massa específica ($\rho_L \downarrow$); 2) A pressão de vapor sobe vertiginosamente, forçando mais moléculas gasosas para o mesmo volume, elevando a massa específica do vapor ($\rho_V \uparrow$). Na temperatura crítica exata ($T = T_c$), a diferença de densidades colapsa: $\rho_L = \rho_V = \rho_c$. Substituindo na equação de Eötvös: $\gamma(T_c) = 0$. A tensão superficial entre as duas fases zera-se rigorosamente. Sem tensão superficial e sem gradiente de densidade, o menisco óptico desvanece e apaga-se completamente diante dos olhos do observador. As duas fases heterogêneas originais fundem-se em um estado singular da matéria: o *Fluido Supercrítico*. O $\text{scCO}_2$ combina a densidade de um líquido (capaz de dissolver solutos apolares como cafeína e óleos essenciais) com a viscosidade ultrabaixa e a difusividade rápida de um gás (capaz de penetrar nos microporos dos grãos de café verde). Esse princípio viabilizou a moderna indústria de descafeinação verde limpa de café e a extração supercrítica de aromas sem deixar resíduos de solventes químicos tóxicos."
        ),
        (
            r"O processo termodinâmico de Separação de Fases por 'Decomposição Espinodal' em ligas metálicas, polímeros e vidros borossilicatos ocorre quando uma solução homogênea de alta temperatura é bruscamente resfriada para o interior da curva espinodal no diagrama de energia livre de Gibbs ($G$ vs. composição $x$). Nesse regime, a segunda derivada da energia livre de mistura em relação à concentração é estritamente negativa: $\frac{\partial^2 G}{\partial x^2} < 0$. Como essa instabilidade termodinâmica intrínseca permite que a separação de fases ocorra espontaneamente sem nenhuma barreira de ativação de nucleação clássica, operando sob 'Difusão Up-Hill' (na qual átomos de soluto migram espontaneamente contra o gradiente de concentração, do ponto de menor concentração para o ponto de maior concentração) e gerando microestruturas interpenetradas esponjosas bicontínuas?",
            [
                r"Porque com $\frac{\partial^2 G}{\partial x^2} < 0$ qualquer flutuação infinitesimal de concentração diminui a energia livre do sistema; o coeficiente de difusão efetivo torna-se negativo e os átomos difundem-se morro acima em direção às regiões mais ricas em soluto, formando domínios nanométricos entrelaçados sem necessidade de formar núcleos com energia de interface.",
                "Porque a decomposição espinodal anula as forças atômicas transformando o metal sólido em gás hélio puro.",
                "Porque a difusão up-hill é uma violação da segunda lei da termodinâmica que só ocorre em gravidade zero.",
                "A separação espinodal ocorre porque os elétrons do metal congelam a 500 graus Celsius positivos.",
                "O fenômeno decorre da atração gravitacional da Lua que puxa as moléculas de zinco para a superfície."
            ],
            "A",
            r"Termodinâmica da instabilidade espinodal e a ausência de barreira de nucleação: Em uma transição de fase clássica de primeira ordem fora da espinodal (região metaestável entre a curva binodal e a espinodal), a segunda derivada é positiva ($\frac{\partial^2 G}{\partial x^2} > 0$). Qualquer pequena flutuação local de concentração eleva a energia livre do sistema. Para que uma nova fase se separe, é mandatória a formação de um embrião ou núcleo com raio superior ao raio crítico ($r > r^*$), superando a barreira de energia de ativação interfacial de Gibbs ($\Delta G^* \propto \frac{\gamma^3}{\Delta G_v^2}$). Contudo, dentro da região espinodal instável, a curvatura da energia livre inverte-se: $\frac{\partial^2 G}{\partial x^2} < 0$. Pela teoria de Cahn-Hilliard da mecânica estatística, a variação de energia livre provocada por qualquer flutuação espacial infinitesimal contínua de composição $\delta x$ é estritamente negativa ($\Delta G \approx \frac{1}{2} \frac{\partial^2 G}{\partial x^2} (\delta x)^2 < 0$). O sistema é termodinamicamente instável frente a flutuações de qualquer amplitude: a separação de fases dispara instantaneamente em todo o volume do material sem exigir tempo de incubação nem energia de nucleação.",
            r"A física da Difusão Up-Hill e a morfologia bicontínua esponjosa: Pela Lei de Fick generalizada da termodinâmica de não equilíbrio de Onsager, o fluxo difusivo de átomos ($\vec{J}$) não é impulsionado pelo gradiente de concentração geométrica ($\nabla x$), mas sim pelo gradiente do potencial químico: $\vec{J} = -M \nabla \mu$, onde $M > 0$ é a mobilidade atômica e $\mu = \frac{\partial G}{\partial x}$ é o potencial químico do soluto. Expandindo o gradiente: $\nabla \mu = \frac{\partial \mu}{\partial x} \nabla x = \left(\frac{\partial^2 G}{\partial x^2}\right) \nabla x$. Substituindo na equação do fluxo: $\vec{J} = -M \left(\frac{\partial^2 G}{\partial x^2}\right) \nabla x = -\tilde{D} \nabla x$, onde o coeficiente de interdifusão efetivo é $\tilde{D} = M \left(\frac{\partial^2 G}{\partial x^2}\right)$. Como o sistema está na região espinodal ($\frac{\partial^2 G}{\partial x^2} < 0$), o coeficiente de difusão torna-se estritamente negativo: $\tilde{D} < 0$. Consequentemente: $\vec{J} = +|\tilde{D}| \nabla x$. O fluxo difusivo aponta *no mesmo sentido* do gradiente de concentração: em vez de os átomos migrarem de onde há mais para onde há menos (difusão ordinária de Fick), eles migram espontaneamente de onde há menos para onde já há mais soluto (*difusão morro acima* ou *Up-Hill Diffusion*). Regiões ligeiramente ricas em soluto tornam-se progressivamente mais ricas até atingirem a composição de equilíbrio, enquanto regiões pobres empobrecem ainda mais. Como todas as direções espaciais flutuam simultaneamente com comprimentos de onda de Cahn característicos ($\lambda_c \sim 5 \text{ a } 50 \text{ nm}$), o material auto-organiza-se em uma espetacular microestrutura bicontínua e interpenetrada de duas fases em forma de labirinto esponjoso tridimensional. Esse fenômeno é a base da fabricação de vidros porosos de alta resistência (vidro Vycor) e de ligas magnéticas permanentes de Alnico para motores aeroespaciais."
        ),
        (
            r"Em química analítica forense e bioquímica clínica, a técnica de Eletroforese em Gel de Poliacrilamida (SDS-PAGE) separa macromoléculas de proteínas a partir de uma mistura heterogênea biológica complexa contendo milhares de espécies moleculares. Para eliminar os efeitos variáveis da conformação tridimensional nativa e das cargas elétricas residuais das proteínas originais, a amostra é fervida com o surfactante aniônico dodecilsulfato de sódio (SDS, $\text{CH}_3(\text{CH}_2)_{11}\text{OSO}_3^-\text{Na}^+$) e beta-mercaptoetanol. O SDS desnatura as proteínas lineares e se liga a elas em uma proporção estequiométrica constante de aproximadamente 1,4 grama de SDS para cada 1,0 grama de proteína (cerca de um ânion SDS para cada dois aminoácidos). Por que essa saturação uniforme de cargas negativas do SDS confere a todas as proteínas da mistura uma 'razão carga/massa constante' ($q/m \approx \text{constante}$), fazendo com que a separação no gel de poliacrilamida sob campo elétrico uniforme dependa estritamente do peso molecular (tamanho da cadeia polipeptídica) por fricção hidrodinâmica na malha?",
            [
                r"Porque a densidade de cargas negativas mascaram as cargas próprias da proteína tornando a razão carga/massa uniforme para todas as espécies; a força elétrica e o coeficiente de atrito escalam de modo que a velocidade de migração no gel de poliacrilamida depende unicamente do tamanho molecular e do efeito de peneiramento da malha porosa.",
                "Porque o SDS transforma todas as proteínas em átomos de ferro metálico atraídos por eletroímãs.",
                "A separação no gel decorre da evaporação da água fervida que empurra as moléculas por vapor.",
                "O SDS altera o código genético das proteínas destruindo a massa molecular de cada aminoácido.",
                "A razão carga/massa constante só é obtida quando o gel é resfriado com nitrogênio líquido a vácuo."
            ],
            "A",
            r"Bioquímica da desnaturação molecular e saturação estequiométrica pelo SDS: No estado nativo folded, as proteínas exibem conformações tridimensionais globulares ou fibrosas desiguais e cargas elétricas líquidas dependentes do ponto isoelétrico ($pI$) e do $\text{pH}$ do tampão, tornando impossível prever a velocidade eletroforética puramente pela massa. O dodecilsulfato de sódio (SDS) é um detergente aniônico com cauda hidrofóbica de 12 carbonos e cabeça hidrofílica sulfato negativamente carregada ($\text{SO}_4^-$). Na presença do agente redutor beta-mercaptoetanol (que quebra pontes dissulfeto covalentes $-\text{S}-\text{S}-$), o SDS desdobra a estrutura terciária e secundária das proteínas, convertendo-as em cadeias polipeptídicas lineares abertas e esticadas com conformação estatística uniforme em bastonete. As caudas apolares do SDS ligam-se às cadeias de aminoácidos por interações hidrofóbicas na proporção invariável de $1{,}4\text{ g SDS} / 1\text{ g proteína}$. Como o SDS adiciona uma densidade colossal de cargas negativas idênticas ao longo de todo o comprimento da cadeia polipeptídica, a carga elétrica intrínseca original dos aminoácidos torna-se desprezível. A carga negativa total adquirida ($q$) passa a ser estritamente proporcional à massa molecular ($M$): $q \propto M \implies \frac{q}{M} \approx \text{constante}$.",
            r"Física do transporte eletroforético em malha polimérica e a Equação de Ferguson: Quando uma diferença de potencial elétrico contínua $V$ é aplicada através do gel de poliacrilamida de comprimento $L$, o campo elétrico uniforme gerado é $E = V/L$. A força eletrostática aceleradora que atua sobre uma cadeia polipeptídica saturada de SDS é dada por $F_{\text{el}} = q E \propto M \cdot E$. Em contrapartida, conforme a molécula migra através da rede porosa tridimensional reticulada de poliacrilamida (tamanho médio de poro determinado pela concentração de acrilamida e bis-acrilamida, $\%T$ e $\%C$), ela sofre uma força de resistência e atrito hidrodinâmico viscoso governada pela Lei de Stokes modificada: $F_{\text{atrito}} = f \cdot v$, onde $f$ é o coeficiente de fricção hidrodinâmico e $v$ é a velocidade de migração eletroforética. Como a cadeia molecular comporta-se como uma hélice estendida de raio efetivo proporcional ao seu peso molecular, o coeficiente de atrito na malha porosa escala com a massa: $f \propto M^\beta$ (onde $\beta > 1$ devido ao confinamento nos poros). Igualando as forças no regime de velocidade terminal estacionária ($F_{\text{el}} = F_{\text{atrito}}$): $q E = f \cdot v \implies v = \frac{q E}{f} \propto \frac{M \cdot E}{M^\beta} \propto \frac{E}{M^{\beta - 1}}$. Pela clássica Equação empírica de Ferguson: a mobilidade eletroforética $\mu = v/E$ decai logaritmicamente com o peso molecular: $\log(M) = -A \cdot R_f + B$, onde $R_f$ é a distância relativa percorrida pela banda no gel. Proteínas gigantescas de alta massa molecular (como miosina, $\sim 200\text{ kDa}$) sofrem severo impedimento estérico nos microporos da malha, migrando muito lentamente e ficando retidas no topo do gel; já peptídeos minúsculos de baixa massa molecular (como lisozima, $\sim 14\text{ kDa}$) passam com facilidade através dos interstícios da poliacrilamida, migrando velozmente até a parte inferior da placa, transformando a eletroforese na ferramenta analítica suprema para determinação de massa e pureza proteica."
        ),
        (
            r"O processo de refino de petróleo e fracionamento de hidrocarbonetos na indústria petroquímica opera a separação de uma mistura heterogênea complexa fóssil em cortes puros de combustíveis através de 'Destilação Fracionada Industrial' em colunas de pratos perfurados. Pela Lei de Raoult ($P_i = x_i \cdot P_i^\circ$) e pela Lei de Dalton das pressões parciais ($y_i = P_i / P_{\text{total}}$), a Volatilidade Relativa ($\alpha_{ij}$) entre dois componentes de uma mistura binária ideal é definida como a razão entre as razões de equilíbrio líquido-vapor: $\alpha_{ij} = \frac{y_i / x_i}{y_j / x_j} = \frac{P_i^\circ}{P_j^\circ}$. Em uma refinaria, uma mistura equimolar líquida ($x_A = x_B = 0{,}50$) de Benzeno (Componente A, mais volátil, com pressão de vapor $P_A^\circ = 75 \text{ kPa}$ a $80^\circ\text{C}$) e Tolueno (Componente B, menos volátil, com $P_B^\circ = 30 \text{ kPa}$ a $80^\circ\text{C}$) atinge a ebulição em um prato teórico da torre de destilação. Calcule analiticamente a volatilidade relativa ($\alpha_{AB}$), a pressão total de vapor da mistura em ebulição ($P_{\text{total}}$) e a fração molar de benzeno no vapor gerado ($y_A$), explicando por que a proximidade de $\alpha_{AB}$ com a unidade ($\alpha \to 1$) impede a separação por destilação simples e exige colunas de fracionamento com dezenas de pratos teóricos de refluxo contínuo.",
            [
                r"A volatilidade relativa é $\alpha_{AB} = \frac{75}{30} = 2{,}50$; a pressão total de vapor é $P_{\text{total}} = (0{,}50 \times 75) + (0{,}50 \times 30) = 37{,}5 + 15{,}0 = 52{,}5 \text{ kPa}$; a fração molar de benzeno no vapor é $y_A = \frac{37{,}5}{52{,}5} \approx 0{,}714$ ($71{,}4\%$); a destilação fracionada com múltiplos pratos é necessária porque um único prato só enriquece de 50% para 71,4%, exigindo evaporações e condensações sucessivas para atingir alta pureza.",
                "A volatilidade relativa calculada é de zero e a pressão total é negativa em -100 kPa.",
                "O benzeno e o tolueno decompõem-se instantaneamente em diamante sólido no primeiro prato.",
                "A fração molar no vapor é de 100% de benzeno puro em qualquer temperatura de destilação.",
                "A lei de Raoult não se aplica a hidrocarbonetos aromáticos segundo as regras da IUPAC."
            ],
            "A",
            r"Aplicação da Lei de Raoult e cálculo da composição de equilíbrio líquido-vapor: Considere a mistura binária de Benzeno ($A$) e Tolueno ($B$) operando como uma solução homogênea líquida ideal em conformidade rigorosa com a Lei de Raoult (pois ambos são hidrocarbonetos aromáticos de estruturas intermoleculares muito semelhantes). A pressão de vapor parcial exercida por cada componente na fase de vapor acima do líquido em equilíbrio é proporcional à sua fração molar na fase líquida ($x_i$): $P_A = x_A P_A^\circ = 0{,}50 \times 75\text{ kPa} = 37{,}5\text{ kPa}$; $P_B = x_B P_B^\circ = 0{,}50 \times 30\text{ kPa} = 15{,}0\text{ kPa}$. Pela Lei de Dalton das pressões parciais, a pressão total exercida pela fase de vapor na temperatura de $80^\circ\text{C}$ é a soma das pressões parciais: $P_{\text{total}} = P_A + P_B = 37{,}5\text{ kPa} + 15{,}0\text{ kPa} = 52{,}5\text{ kPa}$. A fração molar do componente mais volátil (Benzeno) na fase gasosa é dada pela razão entre sua pressão parcial e a pressão total: $y_A = \frac{P_A}{P_{\text{total}}} = \frac{37{,}5\text{ kPa}}{52{,}5\text{ kPa}} = \frac{375}{525} = \frac{5}{7} \approx 0{,}7143$ ($71{,}43\%$). A fração molar de Tolueno no vapor é complementar: $y_B = 1 - y_A = 1 - 0{,}7143 = 0{,}2857$ ($28{,}57\%$).",
            r"Dedução da Volatilidade Relativa e a Equação de Fenske para colunas fracionadas: A Volatilidade Relativa mede a facilidade de separação dos dois componentes químicos pelo processo térmico de equilíbrio líquido-vapor: $\alpha_{AB} = \frac{y_A / x_A}{y_B / x_B} = \frac{0{,}7143 / 0{,}50}{0{,}2857 / 0{,}50} = \frac{0{,}7143}{0{,}2857} \approx 2{,}50$. Esse mesmo valor pode ser deduzido diretamente da razão entre as pressões de vapor dos componentes puros: $\alpha_{AB} = \frac{P_A^\circ}{P_B^\circ} = \frac{75\text{ kPa}}{30\text{ kPa}} = 2{,}50$. Um único estágio térmico de equilíbrio de destilação simples consegue enriquecer a fase gasosa de $50\%$ para apenas cerca de $71{,}4\%$ de pureza de benzeno, o que é inaceitável para especificações petroquímicas (que exigem purezas superiores a $99{,}5\%$). Pela Equação de Fenske para refluxo total, o número mínimo de pratos teóricos ($N_{\text{mín}}$) necessários para separar uma mistura com fração molar de entrada $x$ até uma pureza de topo $x_D$ e fundo $x_B$ é: $N_{\text{mín}} = \frac{\ln\left(\frac{x_D / (1 - x_D)}{x_B / (1 - x_B)}\right)}{\ln(\alpha_{AB})}$. Conforme a volatilidade relativa aproxima-se de 1 ($\alpha \to 1$), como ocorre em isômeros de hidrocarbonetos ou componentes com pontos de ebulição muito próximos ($\Delta T_b < 5^\circ\text{C}$), o termo $\ln(\alpha)$ no denominador tende a zero ($\ln 1 = 0$), exigindo colunas gigantescas com mais de 50 a 100 pratos de borbulhamento perfurados e alta razão de refluxo líquido-vapor para viabilizar a separação de cortes puros de nafta, querosene e óleo diesel."
        ),
        (
            r"O fenômeno da 'Micelização' de surfactantes em solução aquosa e a Concentração Micelar Crítica (CMC) constituem um dos pilares da termodinâmica de coloides aplicados ao saneamento, detergência e indústria de petróleo. Uma molécula de sabão (como o estearato de sódio, $\text{CH}_3(\text{CH}_2)_{16}\text{COO}^-\text{Na}^+$) é um composto anfifílico possuindo uma longa cauda hidrocarbônica apolar hidrofóbica e uma cabeça carboxilato polar hidrofílica. Em concentrações extremamente baixas ($C < \text{CMC}$), o sabão dissolve-se como monômeros isolados na água, reduzindo acentuadamente a tensão superficial da interface líquido-ar. Contudo, ao atingir a CMC ($C = \text{CMC}$), o sistema sofre auto-organização espontânea cooperativa formando agregados esféricos nanométricos denominados 'Micelas'. Pela termodinâmica de pseudofase de micelização ($\Delta G_{\text{mic}}^\circ \approx R T \ln(\text{CMC})$), como as micelas aprisionam sujeiras e manchas de graxas insolúveis no interior de seu 'núcleo apolar hidrofóbico' enquanto suas cabeças polares interagem com a água circundante, viabilizando a solubilização micelar e a limpeza de superfícies?",
            [
                r"As caudas hidrofóbicas apolares dos surfactantes agrupam-se no interior da micela esférica isolando-se da água e criando um microambiente oleoso que dissolve graxas e óleos apolares insolúveis; as cabeças polares carregadas ficam voltadas para fora em contato com a água, mantendo a micela em dispersão coloidal estável e arrastando a sujeira no enxágue.",
                "As micelas de sabão quebram as ligações nucleares das gorduras transformando o óleo em gás hidrogênio inflamável.",
                "O sabão atua como um ácido corrosivo que dissolve o tecido de algodão junto com as manchas de gordura.",
                "As micelas funcionam por magnetismo atraindo partículas de ferro contidas no óleo vegetal da cozinha.",
                "A micelização é uma reação de combustão a frio que evapora a água e a sujeira simultaneamente."
            ],
            "A",
            r"Termodinâmica da Concentração Micelar Crítica (CMC) e o Efeito Hidrofóbico: Em concentrações muito baixas abaixo da CMC, as moléculas de surfactante dissolvem-se como eletrólitos comuns monoméricos. As caudas apolares de hidrocarboneto de 16 a 18 carbonos forçam as moléculas de água adjacentes a se organizarem em gaiolas rígidas de clatrato de baixa entropia ($\Delta S < 0$). Conforme mais surfactante é adicionado à água, as moléculas saturam a superfície livre do líquido, com suas caudas apolares projetando-se para o ar. Ao atingir uma concentração crítica característica ($C = \text{CMC}$, que para sabões comuns gira em torno de $10^{-3} \text{ a } 10^{-2} \text{ mol/L}$), a superfície do líquido satura-se por completo. Pelo modelo de separação de pseudofase, qualquer adição adicional de surfactante força a agregação espontânea cooperativa das moléculas em micelas esféricas com número de agregação típico de $N_{\text{agg}} \approx 50 \text{ a } 100$ monômeros por micela. A variação de energia livre padrão de micelização é governada fundamentalmente pelo ganho entrópico da água: $\Delta G_{\text{mic}}^\circ = R T \ln(\text{CMC}) < 0$. Ao se juntarem, as caudas apolares libertam as moléculas de água das gaiolas de clatrato de volta para o estado líquido desordenado ($\Delta S_{\text{água}} \gg 0$), acionando a automontagem supramolecular espontânea.",
            r"Arquitetura micelar e o mecanismo de Solubilização Micelar de graxas: A micela adquire uma geometria termodinâmica ideal: 1) *Núcleo Hidrofóbico Interno:* Todas as caudas apolares de hidrocarboneto agrupam-se no centro da esfera de raio $R \sim 2\text{ a } 3\text{ nm}$, formando um microambiente líquido apolar contínuo anidro (sem água), com propriedades solventes praticamente idênticas às de um alcano líquido como o hexano ou octano; 2) *Superfície Polar Externa (Camada de Stern):* As cabeças carboxilato com carga negativa ($\text{COO}^-$) e seus contra-íons hidratados de sódio ($\text{Na}^+$) ficam expostos na superfície exterior da micela, interagindo favoravelmente com a água através de intensas forças íon-dipolo e pontes de hidrogênio. Quando o sabão entra em contato com uma mancha de graxa, óleo mineral ou sebo cutâneo insolúvel aderida a um prato ou tecido, o núcleo apolar líquido das micelas penetra na gordura e a 'dissolve' internamente (*solubilização micelar*). As moléculas insolúveis de óleo passam a ser encapsuladas no interior termodinâmico seguro da micela. A repulsão eletrostática entre as cabeças carboxilato negativas na superfície externa das diferentes micelas impede que elas se fundam ou colapsem, mantendo as gotas de óleo emulsionadas como uma dispersão coloidal estável na água. Ao enxaguar a pia com água corrente, as micelas contendo a graxa encapsulada são facilmente carreadas pelo escoamento líquido, consagrando o princípio físico-químico basilar de toda a higiene sanitária da civilização moderna."
        ),
        (
            r"O processo biológico e fisiológico da 'Sedimentação de Hemácias' (VHS, Velocidade de Hemossedimentação) é um dos exames laboratoriais de triagem clínica de processos inflamatórios e infecciosos mais antigos e universais da medicina moderna (introduzido por Robin Fåhræus e Alf Westergren em 1921). Em um tubo capilar vertical graduado com sangue anticoagulado, as hemácias (células bicôncavas de raio efetivo $r$ e densidade $\rho_p \approx 1{,}095 \text{ g/cm}^3$) sedimentam por gravidade através do plasma líquido (densidade $\rho_f \approx 1{,}025 \text{ g/cm}^3$ e viscosidade $\eta \approx 1{,}5 \times 10^{-3} \text{ Pa}\cdot\text{s}$). Pela Lei de Stokes da hidrodinâmica para uma partícula esférica sob regime laminar de baixo número de Reynolds: $v = \frac{2}{9} \frac{(\rho_p - \rho_f) g r^2}{\eta}$. Por que pacientes acometidos por inflamações agudas graves (como pneumonia bacteriana, artrite reumatoide ou sepse) apresentam elevação drástica na VHS (de valores normais de $< 15 \text{ mm/h}$ para mais de $80 \text{ a } 100 \text{ mm/h}$), decorrente do aumento de proteínas plasmáticas de fase aguda (como o Fibrinogênio e a Proteína C-Reativa) que neutralizam o Potencial Zeta das hemácias e induzem a formação de agregados empilhados em 'moedas' (*Rouleaux*) com maior raio hidrodinâmico equivalente ($r_{\text{agregado}} \gg r_{\text{isolada}}$)?",
            [
                r"Porque o fibrinogênio neutraliza as cargas negativas de ácido siálico das hemácias permitindo que elas se aglutinem em pilhas lineares de células (rouleaux); como a velocidade de sedimentação de Stokes cresce com o quadrado do raio equivalente ($v \propto r^2$), o aumento do tamanho dos agregados acelera em múltiplas vezes a taxa de decantação no tubo.",
                "Porque o sangue de pacientes com inflamação ferve a cinquenta graus Celsius evaporando o plasma líquido.",
                "A VHS aumenta porque o coração do paciente infectado para de bombear sangue dentro do tubo capilar de vidro.",
                "O fibrinogênio transforma os glóbulos vermelhos em gás oxigênio que sobe para o topo do tubo capilar.",
                "A lei de Stokes é uma fórmula teórica da astronomia sem aplicação à biologia ou hidrodinâmica celular."
            ],
            "A",
            r"Física da suspensão de hemácias e o Potencial Zeta fisiológico: No sangue humano normal de um indivíduo sadio, as hemácias (eritrócitos) circulam livres e dispersas sem formar aglomerados. A membrana plasmática dos glóbulos vermelhos é densamente recoberta por resíduos de ácido siálico covalentemente ligados a glicoproteínas (como a glicoforina A), conferindo à superfície celular uma densa carga elétrica negativa líquida em $\text{pH}$ fisiológico ($7{,}40$). Essa carga eletrostática gera um Potencial Zeta celular de repulsão eletrostática de aproximadamente $\zeta \approx -15\text{ mV}$. A repulsão coulombiana mútua impede que as hemácias se aproximem a distâncias inferiores a cerca de $20\text{ nm}$, superando a atração de van der Waals e mantendo o sangue como uma suspensão celular coloidal perfeitamente estável. Uma hemácia individual possui forma de disco bicôncavo com diâmetro de $~8 \, \mu\text{m}$ e espessura de $~2 \, \mu\text{m}$, com um raio hidrodinâmico esférico equivalente de $r_0 \approx 2{,}8 \, \mu\text{m} = 2{,}8 \times 10^{-6}\text{ m}$.",
            r"A formação de Rouleaux e a dependência quadrática na Lei de Stokes: Em processos inflamatórios sistêmicos, macrófagos e células imunes liberam interleucinas inflamatórias ($\text{IL}-1$, $\text{IL}-6$, $\text{TNF}-\alpha$) que estimulam os hepatócitos no fígado a sintetizarem grandes quantidades de *proteínas de fase aguda*, com destaque colossal para o Fibrinogênio (cuja concentração plasmática pode quadruplicar de $250\text{ mg/dL}$ para mais de $1.000\text{ mg/dL}$). O fibrinogênio é uma macromolécula proteica longa e assimétrica em forma de bastonete fibrilar com comprimento de quase $45\text{ nm}$. Essa macromolécula assimétrica atua por dois mecanismos combinados: 1) Neutraliza e blinda as cargas negativas superficiais de ácido siálico, reduzindo o módulo do potencial zeta para próximo de zero; 2) Age como uma 'ponte molecular macromolecular', ligando fisicamente a membrana de uma hemácia à membrana da célula vizinha. As hemácias aderem-se firmemente face a face, formando longas colunas cilíndricas empilhadas de células idênticas a pilhas de moedas — a célebre formação em *Rouleaux*. Um agregado de rouleaux típico pode reunir dezenas a centenas de eritrócitos agrupados, comportando-se hidrodinamicamente como um corpo macroscópico único de raio efetivo equivalente $R_{\text{agregado}}$ dezenas de vezes maior que o raio de uma hemácia isolada ($R_{\text{agregado}} \approx 3 \text{ a } 5 \times r_0$). Pela Equação de Stokes da sedimentação gravitacional viscosa: $v = \frac{2}{9} \frac{(\rho_p - \rho_f) g}{\eta} r^2$. Como a velocidade terminal escala com o *quadrado do raio* ($v \propto r^2$), um aumento de apenas três vezes no raio hidrodinâmico efetivo multiplica a velocidade de decantação por $3^2 = 9$ vezes, e um aumento de cinco vezes multiplica por $5^2 = 25$ vezes. As pilhas densas de eritrócitos vencem com tremenda facilidade a resistência viscosa do plasma, despencando para o fundo do tubo graduado de Westergren em poucos minutos e elevando a marcação de VHS de um valor normal de $10\text{ mm/h}$ para mais de $100\text{ mm/h}$, funcionando como um dos biomarcadores biofísicos mais célebres e confiáveis do diagnóstico clínico hospitalar."
        ),
        (
            r"O processo de dessalinização de água do mar por 'Osmose Reversa' (RO, *Reverse Osmosis*) é a tecnologia dominante no mundo para produção de água potável a partir de soluções salinas aquosas marinhas de alta concentração. A pressão osmótica ($\Pi$) de uma solução contendo solutos iônicos dissociados é quantificada rigorosamente pela Equação de Van 't Hoff para soluções diluídas: $\Pi = i \cdot M \cdot R \cdot T$, onde $i$ é o fator de Van 't Hoff de van der Waals (grau de dissociação iônica, para o $\text{NaCl}$ com $i \approx 1{,}90$), $M$ é a concentração molar de sal ($M \approx 0{,}60 \text{ mol/L} = 600 \text{ mol/m}^3$ para água do mar padrão), $R = 8{,}314 \text{ J/(mol}\cdot\text{K)}$ é a constante universal dos gases e $T = 298 \text{ K}$ ($25^\circ\text{C}$). Calcule analiticamente a pressão osmótica natural ($\Pi$) da água do mar em atmosferas (onde $1 \text{ atm} \approx 101.325 \text{ Pa}$) e explique por que a osmose reversa exige bombas hidráulicas industriais aplicando pressões mecânicas muito superiores a 50 ou 70 atmosferas contra membranas de poliamida semipermeáveis para forçar a separação de fases de água pura.",
            [
                r"A pressão osmótica natural calculada é $\Pi \approx 1{,}90 \times 600 \times 8{,}314 \times 298 \approx 2{,}82 \times 10^6 \text{ Pa} \approx 27{,}8 \text{ atm}$; para reverter o fluxo natural e forçar a água a migrar da solução salina concentrada para o lado da água pura através da membrana semipermeável, a bomba de alta pressão precisa aplicar uma pressão hidráulica mecânica superior à pressão osmótica ($P_{\text{bomba}} > \Pi$, operando comumente entre 55 e 70 atm para vencer a resistência hidráulica e garantir vazão permeável).",
                "A pressão osmótica da água do mar é de zero atmosferas porque os sais minerais não exercem pressão física.",
                "A osmose reversa funciona utilizando ímãs que atraem o cloro deixando apenas hidrogênio no tanque.",
                "A pressão aplicada deve ser negativa de -100 atm para que a água ferva a temperatura ambiente.",
                "A equação de Van 't Hoff só tem validade para gases nobres sendo inaplicável a cloreto de sódio dissolvido."
            ],
            "A",
            r"Dedução da Pressão Osmótica de Van 't Hoff para eletrólitos marinhos: A osmose é um fenômeno termodinâmico coligativo espontâneo que ocorre quando duas soluções com concentrações diferentes de soluto são separadas por uma membrana semipermeável (que permite a passagem de moléculas do solvente água, mas bloqueia íons dissolvidos de $\text{Na}^+$ e $\text{Cl}^-$). Pelo segundo princípio da termodinâmica, o potencial químico da água pura ($\mu_{\text{água}}^\circ$) é estritamente superior ao potencial químico da água em uma solução contendo solutos dissolvidos ($\mu_{\text{água}} = \mu_{\text{água}}^\circ + R T \ln a_{\text{água}} < \mu_{\text{água}}^\circ$). Para igualar os potenciais químicos, moléculas de água migram espontaneamente do lado puro para o lado salino concentrado, gerando uma pressão hidrostática de equilíbrio denominada *Pressão Osmótica* ($\Pi$). Pela célebre Equação de Van 't Hoff expandida para eletrólitos dissociados: $\Pi = i M R T$. Na água do mar média, a concentração molar de sais é de aproximadamente $M \approx 0{,}60\text{ mol/L} = 600\text{ mol/m}^3$ (equivalente a cerca de $35\text{ g/L}$ de sais dissolvidos). Como o $\text{NaCl}$ dissocia-se em íons $\text{Na}^+$ e $\text{Cl}^-$, considerando a formação parcial de pares iônicos em alta força iônica, o fator de Van 't Hoff experimental é $i \approx 1{,}90$. Substituindo as constantes: $\Pi = (1{,}90) \times (600\text{ mol/m}^3) \times (8{,}3145\text{ J/(mol}\cdot\text{K)}) \times (298{,}15\text{ K}) = 1{,}90 \times 600 \times 2.478{,}97 \approx 2{,}826 \times 10^6\text{ N/m}^2 = 2{,}826\times 10^6\text{ Pa}$. Convertendo para atmosferas ($1\text{ atm} = 101.325\text{ Pa}$): $\Pi = \frac{2{,}826 \times 10^6}{101.325} \approx 27{,}89\text{ atm} \approx 28\text{ bar}$.",
            r"O princípio físico e a hidrodinâmica da Osmose Reversa: Na osmose natural, a água pura dilui a solução salina. Para produzir água potável a partir do mar, é necessário inverter o sentido natural do fluxo termodinâmico — forçando a água a sair da solução salina concentrada e atravessar a membrana em direção ao compartimento de água pura (*Osmose Reversa*). O fluxo volumétrico de água através da membrana semipermeável de poliamida aromática de filme fino (TFC, *Thin-Film Composite*) é quantificado pela equação de transporte de Kedem-Katchalsky: $J_w = A (\Delta P - \sigma \Delta \Pi)$, onde $A$ é o coeficiente de permeabilidade hidráulica da membrana, $\Delta P$ é a pressão mecânica hidrostática aplicada pelas bombas, $\sigma$ é o coeficiente de rejeição de soluto da membrana ($\sigma \approx 0{,}995$ a $0{,}998$ para $\text{NaCl}$) e $\Delta \Pi$ é a diferença de pressão osmótica entre os dois lados da membrana. Se a pressão aplicada for menor que a pressão osmótica ($\Delta P < \Pi$), o fluxo natural continua em direção ao mar. Se a pressão for idêntica ($\Delta P = \Pi$), o fluxo de água cessa por completo ($J_w = 0$). Para que ocorra a extração ativa de água pura contra o gradiente de potencial químico com vazão industrial comercialmente viável ($J_w \gg 0$), a pressão hidrostática externa aplicada deve superar com folga expressiva a pressão osmótica intrínseca da água do mar: $\Delta P \gg \Pi$. Na engenharia de usinas de dessalinização reais (como as gigantescas plantas de Sorek e Ashkelon em Israel ou Ras Al Khair na Arábia Saudita), bombas centrífugas de alta pressão de aço inoxidável duplex aplicam pressões de operação contínuas de $55\text{ a } 75\text{ atmosferas}$ ($55\text{ a } 75\text{ bar} \approx 5{,}5\text{ a } 7{,}5\text{ MPa}$). Essa pressão colossal comprime a solução contra a membrana com poros subnanométricos ($\sim 0{,}3\text{ a } 0{,}5\text{ nm}$), forçando as moléculas de água a atravessarem por difusão atômica enquanto os íons hidratados de sódio ($\sim 0{,}72\text{ nm}$) e cloreto ($\sim 0{,}66\text{ nm}$) são barrados por impedimento estérico e repulsão dielétrica, produzindo água potável cristalina para milhões de seres humanos em regiões áridas do planeta."
        ),
        (
            r"A termodinâmica de 'Equilíbrio Químico em Sistemas Heterogêneos' e o Produto de Solubilidade ($K_{\text{ps}}$) governam a precipitação e dissolução de compostos pouco solúveis. O sulfato de bário ($\text{BaSO}_4$) é um composto inorgânico radiopaco insolúvel administrado oralmente a pacientes como contraste em exames de tomografia computadorizada e raios X do trato gastrointestinal. Em equilíbrio termodinâmico com a água líquida pura a $25^\circ\text{C}$, ocorre a dissociação heterogênea: $\text{BaSO}_{4(s)} \rightleftharpoons \text{Ba}^{2+}_{(aq)} + \text{SO}_{4(aq)}^{2-}$, cujo produto de solubilidade tabelado é extremamente diminuto: $K_{\text{ps}} = [\text{Ba}^{2+}] \cdot [\text{SO}_4^{2-}] = 1{,}0 \times 10^{-10}$. Calcule a solubilidade molar ($S$) do $\text{BaSO}_4$ em água pura e a concentração de íons bário tóxicos em solução. Em seguida, calcule a nova concentração de íons $\text{Ba}^{2+}$ livres se um médico adicionar sulfato de sódio ($\text{Na}_2\text{SO}_4$, um sal totalmente solúvel) suficiente para manter a concentração de íons sulfato em $[\text{SO}_4^{2-}] = 0{,}10 \text{ mol/L}$, explicando o princípio do Efeito do Íon Comum na proteção dos pacientes contra o envenenamento por bário.",
            [
                r"Em água pura: $S = \sqrt{K_{\text{ps}}} = \sqrt{1{,}0 \times 10^{-10}} = 1{,}0 \times 10^{-5} \text{ mol/L}$; na presença de sulfato 0,10 mol/L (efeito do íon comum): $[\text{Ba}^{2+}] = \frac{1{,}0 \times 10^{-10}}{0{,}10} = 1{,}0 \times 10^{-9} \text{ mol/L}$; a adição de sulfato desloca o equilíbrio para a esquerda por Le Chatelier, reduzindo a concentração de íons tóxicos de bário livre em dez mil vezes para níveis biologicamente inofensivos.",
                "A solubilidade do sulfato de bário em água pura é de 10 mol/L transformando a água em ácido puro.",
                "A adição de sulfato de sódio dissolve todo o precipitado liberando bário gasoso explosivo.",
                "O produto de solubilidade Kps torna-se infinito quando sais de sódio são misturados à água.",
                "Os íons bário não possuem toxicidade biológica sendo ingeridos puros em hospitais sem contraste."
            ],
            "A",
            r"Cálculo analítico da solubilidade do BaSO4 em água pura: O sulfato de bário é um sal iônico que se dissolve de acordo com a estequiometria $1:1$: $\text{BaSO}_{4(s)} \rightleftharpoons \text{Ba}^{2+}_{(aq)} + \text{SO}_{4(aq)}^{2-}$. Se a solubilidade molar do sal em água for $S$ (em $\text{mol/L}$), a dissolução de $S$ mols de sólido em $1\text{ L}$ de água produz rigorosamente: $[\text{Ba}^{2+}] = S$ e $[\text{SO}_4^{2-}] = S$. Pela expressão da constante de equilíbrio heterogêneo de solubilidade: $K_{\text{ps}} = [\text{Ba}^{2+}][\text{SO}_4^{2-}] = S \cdot S = S^2$. Inserindo o valor da constante: $S^2 = 1{,}0 \times 10^{-10} \implies S = \sqrt{1{,}0 \times 10^{-10}} = 1{,}0 \times 10^{-5}\text{ mol/L}$. Portanto, em água pura, a concentração de íons bário livres em solução é de $[\text{Ba}^{2+}] = 1{,}0 \times 10^{-5}\text{ mol/L}$. Multiplicando pela massa molar do bário ($M_{\text{Ba}} \approx 137{,}3\text{ g/mol}$), a concentração em massa é de aproximadamente $1{,}37\text{ mg/L}$.",
            r"O Efeito do Íon Comum pelo Princípio de Le Chatelier e a segurança clínica: Íons bário livres ($\text{Ba}^{2+}$) são venenos metabólicos e neurológicos extremamente potentes e letais para o corpo humano: eles bloqueiam os canais de potássio dependentes de voltagem nas membranas dos miócitos cardíacos e neurônios, induzindo arritmias ventriculares graves, paralisia muscular e parada cardíaca fatal. Para administrar com segurança absoluta centenas de gramas de papas de sulfato de bário como contraste radiopaco em exames digestivos de pacientes, a concentração de $\text{Ba}^{2+}$ livre no fluido deve ser suprimida para níveis subquímicos infinitamente seguros. Isso é alcançado através do *Efeito do Íon Comum*, fundamentado no Princípio de Le Chatelier. Ao adicionar à formulação farmacêutica uma pequena concentração controlada de um sal de sulfato inerte e totalmente solúvel como o sulfato de sódio ($\text{Na}_2\text{SO}_4 \to 2\text{Na}^+ + \text{SO}_4^{2-}$), de modo que $[\text{SO}_4^{2-}]_{\text{comum}} = 0{,}10\text{ mol/L}$: Pelo produto de solubilidade constante: $K_{\text{ps}} = [\text{Ba}^{2+}][\text{SO}_4^{2-}] = 1{,}0 \times 10^{-10}$. Como a concentração de sulfato fornecida pelo $\text{Na}_2\text{SO}_4$ ($0{,}10\text{ mol/L}$) é centenas de milhares de vezes superior à fração proveniente do bário: $[\text{SO}_4^{2-}] \approx 0{,}10\text{ mol/L}$. Isolando a concentração de íons bário residuais no equilíbrio: $[\text{Ba}^{2+}] = \frac{K_{\text{ps}}}{[\text{SO}_4^{2-}]} = \frac{1{,}0 \times 10^{-10}}{0{,}10} = 1{,}0 \times 10^{-9}\text{ mol/L}$. A concentração de íons tóxicos de bário livre no lúmen gástrico despenca de $10^{-5}\text{ mol/L}$ para meros $10^{-9}\text{ mol/L}$ — uma redução brutal de dez mil vezes ($99{,}99\%$ de supressão de toxicidade!), tornando o contraste radiológico totalmente seguro e inócuo ao organismo humano."
        ),
        (
            r"O fenômeno da 'Floculação por Polímeros em Pontes' (Bridging Flocculation) é o processo pelo qual polieletrólitos orgânicos sintéticos lineares de massa molecular ultraelevada (como a Poliacrilamida de cadeia longa com massa molecular de $M_w \sim 10^7 \text{ g/mol}$ e comprimento estendido de até $10 \, \mu\text{m}$) desestabilizam e separam suspensões coloidais colapsadas na clarificação de caldos de cana-de-açúcar na indústria sucroalcooleira e na mineração de minério de ferro. Pela teoria estatística de adsorção polimérica de Simha, Frisch e Eirich, a conformação de um polímero linear adsorvido em uma partícula coloidal decompõe-se em três domínios espaciais: Trens (*Trains*, segmentos adsorvidos em contato direto com a superfície da partícula), Alças (*Loops*, segmentos intermediários estendidos no solvente) e Caudas (*Tails*, extremidades livres estendidas para o líquido). Sob que condição estequiométrica ideal de cobertura superficial de polímero ($\theta \approx 0{,}50$, ou seja, exatamente 50% da área da superfície da partícula coberta por cadeias poliméricas) ocorre a máxima eficiência de floculação mecânica em pontes?",
            [
                r"Com cobertura fracionária de exatamente 50% ($\theta \approx 0{,}5$), metade da superfície da partícula possui caudas e alças poliméricas livres e a outra metade possui sítios de adsorção vagos disponíveis; ao colidirem sob agitação suave, as caudas de uma partícula ancoram-se instantaneamente nos sítios vagos da outra, formando pontes mecânicas tridimensionais gigantescas que precipitam em segundos.",
                "Com cobertura de 100% onde todas as partículas são inteiramente blindadas por plástico polimérico rígido.",
                "Com cobertura de 0% porque os polímeros só funcionam quando não entram em contato físico com as partículas.",
                "A eficiência máxima ocorre quando a temperatura do caldo de cana é elevada a quinhentos graus Celsius.",
                "A teoria de pontes poliméricas é anulada pela gravidade não tendo validade mecânica em coloides aquosos."
            ],
            "A",
            r"Física e conformação de polímeros solúveis de alta massa molecular em superfícies: Quando uma macromolécula linear sintética de poliacrilamida solúvel em água (composta por dezenas de milhares de monômeros de acrilamida e comprimento estendido de contorno de mais de $10\text{ a } 15 \, \mu\text{m}$, superando em dezenas de vezes o diâmetro das partículas coloidais) é adicionada a uma suspensão coloidal de turbidez, ela sofre adsorção sobre as superfícies das partículas minerais ou orgânicas por meio de interações eletrostáticas, pontes de hidrogênio ou forças de dispersão. Pelo modelo conformacional de Simha-Frisch-Eirich, a cadeia flexível não se deita achatada sobre a superfície: apenas uma fração dos segmentos poliméricos forma contato direto com o substrato sólido (*Trens* ou *Trains*), enquanto os segmentos intermediários projetam-se tridimensionalmente para o seio da fase aquosa formando *Alças* (*Loops*) e as extremidades terminais livres formam longas *Caudas* (*Tails*). O comprimento de extensão hidrodinâmica dessas alças e caudas ultrapassa largamente o alcance da dupla camada elétrica de repulsão eletrostática ($\kappa^{-1} \sim 1 \text{ a } 10\text{ nm}$).",
            r"O modelo de La Mer e Healy e o ponto ótimo de 50% de cobertura de superfície: O mecanismo clássico de 'Floculação em Pontes' proposto pelos químicos coloidais Victor La Mer e Thomas Healy formula que, para duas partículas coloidais serem unidas mecanicamente por uma mesma cadeia polimérica em ponte, duas condições probabilísticas independentes devem ser satisfeitas simultaneamente durante a colisão induzida por cisalhamento hidrodinâmico (*ortocinética*): 1) A primeira partícula precisa conter uma cauda ou alça polimérica estendida projetando-se para o solvente; 2) A segunda partícula precisa obrigatoriamente possuir uma área de superfície nua desprovida de polímero (*sítio de adsorção vago*) para que a cauda da primeira partícula possa colidir e adsorver-se nela. Se definirmos a fração da área superficial coberta por polímero como $\theta$ (onde $0 \le \theta \le 1$), a probabilidade de encontrar um segmento polimérico adsorvido na partícula 1 é proporcional a $\theta$, e a probabilidade de encontrar um sítio vago de ancoragem na partícula 2 é proporcional a $(1 - \theta)$. A taxa de formação de pontes interpartículas e a velocidade de floculação ($R_{\text{floc}}$) é o produto das duas probabilidades: $R_{\text{floc}} \propto \theta \cdot (1 - \theta)$. Diferenciando em relação a $\theta$ para encontrar o ponto crítico de máxima eficiência: $\frac{d}{d\theta}[\theta(1 - \theta)] = 1 - 2\theta = 0 \implies \theta_{\text{ótimo}} = 0{,}50$ (cobertura ideal de rigorosamente $50\%$). Se a dosagem de polímero for insuficiente ($\theta \ll 0{,}5$), há poucos filamentos para estender pontes. Se a dosagem for excessiva ($\theta \to 1{,}0$, superdosagem de polímero), 100% da superfície de todas as partículas é recoberta por uma camada densa de polímero; quando duas partículas colidem, as camadas poliméricas repelem-se por compressão osmótica e estérica (*estabilização estérica*), impedindo qualquer contato e re-estabilizando a suspensão turva. Na cobertura precisa de $50\%$, as macromoléculas tecem redes tridimensionais gigantescas que agregam bilhões de partículas em 'flocos macroscópicos' que sedimentam instantaneamente a velocidades superiores a $1 \text{ metro por minuto}$, viabilizando a clarificação límpida de sucos e águas industriais."
        ),
        (
            r"No refino de metais de altíssima pureza e na indústria de semicondutores para fabricação de chips eletrônicos de silício com pureza 'onze noves' (99,999999999% de silício puro), a técnica de 'Fusão por Zona' (*Zone Refining*, inventada por William Gardner Pfann nos Laboratórios Bell em 1952) explora a redistribuição termodinâmica de solutos na interface sólido-líquido em equilíbrio durante a solidificação fracionada. O Coeficiente de Distribuição de Equilíbrio ($k_0$) é definido como a razão entre a fração de impurezas no sólido cristalino recém-congelado ($C_s$) e a fração de impurezas no líquido fundido adjacente ($C_L$): $k_0 = \frac{C_s}{C_L}$. Em uma barra de silício sólido cilíndrica contendo impurezas de boro e fósforo com coeficiente $k_0 = 0{,}80$, uma bobina de aquecimento por indução de radiofrequência derrete uma estreita zona líquida móvel de largura $l$ que viaja lentamente ao longo da barra da esquerda para a direita a uma velocidade de poucos milímetros por hora. Por que a passagem repetida de múltiplas zonas fundidas no mesmo sentido arrasta e concentra progressivamente todas as impurezas para a extremidade final da barra, deixando a extremidade inicial como um monocristal de silício de pureza atômica extrema?",
            [
                r"Porque com $k_0 = 0{,}80 < 1$, as impurezas são mais solúveis na fase líquida fundida do que na fase sólida cristalina; conforme a zona fundida se desloca, o sólido que congela atrás dela contém menos impurezas ($C_s = k_0 C_L$) e a zona líquida absorve o excesso de soluto, transportando as impurezas até a ponta final da barra que é cortada e descartada.",
                "Porque o aquecedor de indução queima as impurezas de silício transformando-as em gás oxigênio puro.",
                "A fusão por zona só funciona com ouro e diamante sendo inoperante para elementos semicondutores.",
                "As impurezas são atraídas pela gravidade da Terra caindo no chão da fábrica durante o aquecimento.",
                "O coeficiente k0 menor que um indica que o sólido não congela permanecendo líquido para sempre."
            ],
            "A",
            r"Termodinâmica de equilíbrio de fases e o Coeficiente de Distribuição de Pfann: Durante a solidificação de uma solução homogênea a partir do estado fundido, o diagrama de fases de temperatura versus composição ($T$ vs. $x$) estabelece as curvas do *liquidus* (que define a composição da fase líquida $C_L$) e do *solidus* (que define a composição da fase sólida $C_s$ em equilíbrio à mesma temperatura). Para a imensa maioria dos elementos dopantes e impurezas no silício e germânio (como boro, fósforo, ferro, cobre e ouro), a presença do soluto rebaixa a temperatura de congelamento da matriz. O Coeficiente de Distribuição de Equilíbrio é a razão entre essas composições: $k_0 = \frac{C_s}{C_L}$. Como a curva do *solidus* situa-se à esquerda da curva do *liquidus*, temos forçosamente $k_0 < 1$ (para impurezas comuns no silício, $k_0$ varia tipicamente entre $0{,}80$ e $10^{-4}$). Esse desequilíbrio termodinâmico significa que os átomos de impureza são termodinamicamente 'rejeitados' pela rede cristalina rígida ordenada do sólido em formação, preferindo dissolver-se na fase líquida desordenada adjacente.",
            r"O mecanismo de varredura direcional de múltiplas passagens da Fusão por Zona: Em um lingote sólido de comprimento $L$ com concentração inicial uniforme de impurezas $C_0$: Uma bobina circular de aquecimento de radiofrequência funde uma estreita zona líquida de comprimento $l$. Conforme a bobina desloca-se lentamente ao longo do eixo da barra a uma velocidade linear constante $v$: 1) *Na frente de fusão dianteira:* O sólido impuro original de concentração $C_0$ é derretido e absorvido pela poça líquida; 2) *Na frente de solidificação traseira:* O silício líquido resfria-se e recristaliza-se. Pelo coeficiente de partição, o sólido recém-congelado incorpora apenas uma fração $k_0$ da concentração de impurezas presente no líquido: $C_s = k_0 C_L$. Como $k_0 < 1$ (por exemplo, $k_0 = 0{,}80$), o sólido formado é $20\%$ mais puro que o líquido que o gerou. O excesso de impurezas rejeitado pela rede sólida é empurrado de volta para o interior da zona líquida móvel. Conforme a zona viaja da esquerda para a direita, ela atua como uma 'esponja térmica móvel' que varre e acumula continuamente as impurezas ao longo de todo o comprimento da barra. Pela célebre Equação de Perfil de Concentração de Pfann após uma passagem: $C_s(x) = C_0 [1 - (1 - k_0) e^{-k_0 x / l}]$. Ao submeter a barra a 10 ou 20 passagens sucessivas de zonas fundidas na mesma direção, a concentração de impurezas na extremidade inicial ($x = 0$) decai exponencialmente para teores inferiores a uma parte por bilhão ($< 10^{-9}$ ou $< 1 \text{ ppb}$). A extremidade final oposta ($x = L$), onde todas as impurezas foram concentradas e congeladas, é mecanicamente serrada e descartada, coroando a fusão por zona como a tecnologia de purificação física de sistemas heterogêneos de materiais que viabilizou a revolução dos transistores, computadores e microprocessadores modernos da humanidade."
        ),
        (
            r"O fenômeno das 'Misturas Azeotrópicas' desafia a separação convencional de soluções líquidas por destilação fracionada. Enquanto uma solução ideal obedece à Lei de Raoult e exibe volatilidade relativa estritamente diferente da unidade ($\alpha \neq 1$), misturas líquidas com fortes desvios positivos da idealidade (como a mistura binária de etanol e água a 1 atm) formam um 'Azeótropo de Mínimo Ponto de Ebulição' em uma fração mássica exata de aproximadamente 95,6% de etanol e 4,4% de água, fervendo a uma temperatura constante de $78{,}15^\circ\text{C}$ (inferior ao ponto de ebulição do etanol puro, $78{,}3^\circ\text{C}$, e da água pura, $100^\circ\text{C}$). Por que nesse ponto azeotrópico exato a composição da fase de vapor gerada é rigorosamente idêntica à composição da fase líquida remanescente ($y_{\text{etanol}} = x_{\text{etanol}} = 0{,}956$), impossibilitando a obtenção de álcool anidro 100% puro por destilação fracionada simples sem a introdução de um terceiro componente (como benzeno ou ciclohexano) ou destilação a vácuo?",
            [
                r"Porque no ponto azeotrópico as curvas do liquidus e vapor coincidem tangencialmente tornando a volatilidade relativa unitária ($\alpha = 1$); a fase de vapor gerada tem composição rigorosamente idêntica à do líquido em ebulição, fazendo o sistema comportar-se termodinamicamente como se fosse uma substância pura com temperatura de ebulição constante.",
                "Porque a água transforma-se em petróleo sólido quando atinge 95,6% de concentração de álcool.",
                "A separação azeotrópica é impossível porque o calor de ebulição queima os átomos de carbono do etanol.",
                "O azeótropo é uma mistura heterogênea de borracha com quartzo que não evapora sob calor.",
                "A destilação simples é proibida pelas leis da termodinâmica que impedem ferver líquidos inflamáveis."
            ],
            "A",
            r"Termodinâmica de desvios não ideais da Lei de Raoult e a formação de azeótropos: Em soluções reais com componentes que exibem atrações intermoleculares dissimilares, a pressão de vapor parcial é expressa por $P_i = \gamma_i x_i P_i^\circ$, onde $\gamma_i$ é o coeficiente de atividade termodinâmica. No sistema binário água-etanol, as moléculas de água formam pontes de hidrogênio muito mais coesas entre si do que com as caudas etila apolares do etanol. As interações atrativas cruzadas etanol-água ($A-B$) são mais fracas que a média das interações puras ($A-A$ e $B-B$). Isso gera um forte *Desvio Positivo da Lei de Raoult* ($\gamma_i > 1$): as moléculas de ambos os líquidos sofrem repulsão relativa e tendem a escapar para a fase de vapor mais facilmente do que em uma solução ideal. A pressão total de vapor da mistura exibe um pico máximo local em função da composição ($P_{\text{total}} > P_{\text{ideal}}$). Pela equação de Gibbs-Duhem e a Lei de Konovalov, a existência de um ponto de máximo na curva de pressão de vapor impõe obrigatoriamente um correspondente ponto de mínimo absoluto na curva de temperatura de ebulição ($T_{\text{eb}} = 78{,}15^\circ\text{C}$).",
            r"A tangência das curvas de equilíbrio e a quebra do azeótropo: No ponto azeotrópico de mínimo ($\approx 95{,}6\%$ em massa de etanol a $1\text{ atm}$), a curva da fase líquida (*bubble point*) toca tangencialmente a curva da fase de vapor (*dew point*). A Volatilidade Relativa entre os componentes colapsa para a unidade exata: $\alpha = \frac{y / (1 - y)}{x / (1 - x)} = 1{,}00 \implies y_{\text{etanol}} = x_{\text{etanol}}$. Conforme a mistura azeotrópica ferve, o vapor desprendido contém exatamente $95{,}6\%$ de etanol e $4{,}4\%$ de água, deixando no fundo um líquido com exatamente os mesmos $95{,}6\%$ de etanol e $4{,}4\%$ de água. O sistema ferve em temperatura rigorosamente constante ($78{,}15^\circ\text{C}$), mimetizando perfeitamente o comportamento de uma substância pura unicomponente. A destilação fracionada comum de qualquer coluna industrial esbarra nessa barreira física intransponível, não conseguindo ultrapassar $95{,}6\%$ de concentração. Para produzir o etanol anidro ($99{,}5\%$ a $99{,}9\%$) exigido como combustível e reagente puro, a indústria utiliza estratégias termodinâmicas avançadas: 1) *Destilação Azeotrópica Heterogênea:* Adiciona-se um terceiro solvente imiscível com água (como o ciclohexano), que forma um azeótropo ternário de menor ponto de ebulição, arrastando a água pelo topo e permitindo a separação de fases líquidas em um decantador; 2) *Peneiras Moleculares de Zeólitas:* Passagem do vapor por leitos de aluminossilicatos cristalinos com poros nanométricos de exatamente $3\text{ \AA}$, que adsorvem seletivamente as pequenas moléculas de água ($\sim 2{,}8\text{ \AA}$) e deixam passar as moléculas maiores de etanol ($\sim 4{,}4\text{ \AA}$)."
        ),
        (
            r"O estudo termodinâmico das 'Propriedades Coligativas' de soluções fundamenta o fenômeno da Crioscopia (abaixamento da temperatura de congelamento de um solvente provocado pela dissolução de um soluto não volátil). A variação crioscópica ($\Delta T_c$) é modelada pela equação de Raoult-Van 't Hoff: $\Delta T_c = K_c \cdot m \cdot i$, onde $K_c$ é a constante crioscópica molal da água ($K_c = 1{,}86^\circ\text{C}\cdot\text{kg/mol}$), $m$ é a molalidade da solução (em $\text{mol de soluto por kg de solvente}$) e $i$ é o fator de Van 't Hoff. Durante rigorosos invernos na América do Norte e Europa, caminhões espalham sal de cloreto de cálcio sólido ($\text{CaCl}_2$) sobre as pistas congeladas de rodovias para derreter o gelo e evitar derrapagens a $-10^\circ\text{C}$. Sabendo que o $\text{CaCl}_2$ dissocia-se em três íons ($\text{Ca}^{2+} + 2\text{Cl}^-$, adotando $i \approx 3{,}0$) e possui massa molar de $M \approx 111 \text{ g/mol}$, calcule a molalidade mínima ($m$) e a massa em gramas de $\text{CaCl}_2$ que deve ser dissolvida em 1.000 g (1 kg) de gelo/água para rebaixar o ponto de congelamento da mistura líquida para exatamente $-10{,}0^\circ\text{C}$ ($\Delta T_c = 10{,}0^\circ\text{C}$), explicando por que o $\text{CaCl}_2$ é muito mais eficiente que o $\text{NaCl}$ ($i \approx 2{,}0$) no degelo rodoviário em temperaturas extremamente baixas.",
            [
                r"A molalidade necessária é $m = \frac{\Delta T_c}{K_c \cdot i} = \frac{10{,}0}{1{,}86 \times 3{,}0} \approx \frac{10{,}0}{5{,}58} \approx 1{,}792 \text{ mol/kg}$; multiplicando pela massa molar: $m_{\text{CaCl}_2} \approx 1{,}792 \times 111 \approx 199 \text{ g de sal por kg de água}$; o CaCl2 é superior ao NaCl porque libera 3 íons por fórmula (i = 3 contra i = 2 do NaCl), produzindo 50% mais partículas coligativas por mol e atingindo temperaturas de congelamento muito mais baixas (até -30°C).",
                "A molalidade calculada é de zero mol/kg e o sal queima o gelo por reação química exotérmica.",
                "A massa necessária é de dez quilos de sal para cada grama de gelo inviabilizando o uso rodoviário.",
                "O cloreto de cálcio não altera a temperatura de fusão da água de acordo com a lei de Lavoisier.",
                "A adição de cloreto de cálcio congela a água instantaneamente a mais de cem graus Celsius positivos."
            ],
            "A",
            r"Dedução da depressão do ponto de congelamento pela termodinâmica de soluções: A dissolução de um soluto não volátil em um líquido reduz o potencial químico da fase líquida ($\mu_L < \mu_L^\circ$), enquanto o potencial químico da fase sólida cristalina pura (gelo) permanece inalterado ($\mu_S = \mu_S^\circ$). Para que a água líquida e o gelo coexistam em equilíbrio termodinâmico estável ($\mu_L = \mu_S$), a temperatura deve cair abaixo de $0^\circ\text{C}$. Pela Equação de Clapeyron e a relação de Van 't Hoff: $\Delta T_c = K_c \cdot m \cdot i$, onde o produto $m_{\text{efetiva}} = m \cdot i$ representa a concentração molal total de partículas ativas dispersas em solução. Para obter um rebaixamento térmico de $\Delta T_c = 10{,}0^\circ\text{C}$ (permitindo que a água permaneça líquida e escorra da pista a $-10{,}0^\circ\text{C}$): $10{,}0 = (1{,}86) \times m \times (3{,}0) \implies 10{,}0 = 5{,}58 \cdot m \implies m = \frac{10{,}0}{5{,}58} \approx 1{,}7921\text{ mol de CaCl}_2\text{ por kg de água}$. Multiplicando a quantidade de matéria pela massa molar do cloreto de cálcio ($M_{\text{CaCl}_2} = 40{,}08 + (2 \times 35{,}45) = 110{,}98\text{ g/mol} \approx 111\text{ g/mol}$): $m_{\text{sal}} = 1{,}7921\text{ mol} \times 110{,}98\text{ g/mol} \approx 198{,}89\text{ g} \approx 199\text{ gramas de CaCl}_2\text{ por kg de gelo}$.",
            r"Comparação termodinâmica entre CaCl2 e NaCl na desobstrução de rodovias: As propriedades coligativas dependem estritamente do *número total de partículas de soluto dispersas* por quilograma de solvente e independem da natureza química da espécie. Comparando os dois sais comuns de degelo: 1) O cloreto de sódio dissocia-se em dois íons: $\text{NaCl}_{(s)} \to \text{Na}^+ + \text{Cl}^- \implies i \approx 2{,}0$. A molalidade necessária de $\text{NaCl}$ para produzir os mesmos $\Delta T_c = 10^\circ\text{C}$ seria $m = \frac{10{,}0}{1{,}86 \times 2{,}0} = \frac{10{,}0}{3{,}72} \approx 2{,}688\text{ mol/kg}$, exigindo $2{,}688 \times 58{,}44 \approx 157\text{ g}$. Contudo, o ponto eutético de congelamento mais baixo possível para o sistema $\text{NaCl}-\text{H}_2\text{O}$ na saturação é de apenas $-21{,}1^\circ\text{C}$. Abaixo de $-15^\circ\text{C}$, a taxa de dissolução do $\text{NaCl}$ torna-se extremamente lenta e ineficaz; 2) O cloreto de cálcio dissocia-se em três íons: $\text{CaCl}_{2(s)} \to \text{Ca}^{2+} + 2\text{Cl}^- \implies i \approx 3{,}0$. Cada mol de $\text{CaCl}_2$ adicionado gera $50\%$ mais partículas ionizadas na água do que um mol de $\text{NaCl}$. Além disso, a dissolução do $\text{CaCl}_2$ em água é altamente *exotérmica* ($\Delta H_{\text{dissol}} \approx -82{,}8\text{ kJ/mol}$, liberando grande quantidade de calor que derrete ativamente o gelo ao redor dos grânulos), enquanto a dissolução do $\text{NaCl}$ é endotérmica ($\Delta H \approx +3{,}9\text{ kJ/mol}$, resfriando o gelo). Por fim, o ponto eutético criocelular da solução de $\text{CaCl}_2$ atinge impressionantes $-51^\circ\text{C}$. Em nevascas severas com temperaturas abaixo de $-15^\circ\text{C}$ a $-25^\circ\text{C}$, o $\text{NaCl}$ falha completamente e congela a pista, tornando o cloreto de cálcio o composto salvador indispensável para garantir a segurança viária em rodovias polares."
        ),
        (
            r"Em nanotecnologia coloidal e formulação farmacêutica avançada, as 'Emulsões de Pickering' representam uma classe fascinante de dispersões heterogêneas imiscíveis (como óleo disperso em água, $\text{O/A}$) que são estabilizadas termodinamicamente sem a utilização de nenhum surfactante químico orgânico tradicional, empregando exclusivamente nanopartículas sólidas insolúveis (como nanopartículas esféricas de sílica, $\text{SiO}_2$, ou celulose nanocristalina de raio $r$). A adsorção de uma nanopartícula sólida na interface óleo-água com tensão interfacial $\gamma_{\text{ow}}$ reduz a área de contato livre entre os dois líquidos imiscíveis. A energia livre de dessorção de Gibbs ($\Delta E$) necessária para remover uma única nanopartícula da interface líquida e puxá-la de volta para a fase aquosa é formulada rigorosamente por: $\Delta E = \pi r^2 \gamma_{\text{ow}} (1 - \cos\theta)^2$, onde $\theta$ é o ângulo de contato de Young da partícula na interface trifásica sólida-óleo-água. Para uma nanopartícula com raio $r = 10 \text{ nm} = 10^{-8} \text{ m}$, tensão interfacial $\gamma_{\text{ow}} = 30 \text{ mN/m} = 0{,}030 \text{ N/m}$ e ângulo de contato neutro de $\theta = 90^\circ$ ($\cos 90^\circ = 0$), calcule a energia de dessorção $\Delta E$ em Joules e compare-a com a energia de agitação térmica molecular média ($k_B T \approx 4{,}1 \times 10^{-21} \text{ J}$ a $298 \text{ K}$), explicando por que as nanopartículas de Pickering ficam presas irreversivelmente na interface formando uma couraça mecânica rígida que impede para sempre a coalescência das gotas de óleo.",
            [
                r"A energia de dessorção é $\Delta E = \pi (10^{-8})^2 (0{,}030) (1 - 0)^2 \approx 9{,}42 \times 10^{-18} \text{ Joules}$; essa energia equivale a aproximadamente $2.300 \cdot k_B T$, superando a energia térmica de colisões moleculares em milhares de vezes; as nanopartículas ficam aprisionadas de forma irreversível na interface, criando uma blindagem esférica rígida impenetrável que impede fisicamente que duas gotas de óleo se toquem e coalesçam.",
                "A energia de dessorção calculada é de zero Joules indicando que as partículas de sílica caem no fundo.",
                "As nanopartículas dissolvem-se na água transformando a emulsão em uma solução de vidro líquido pura.",
                "A estabilidade de Pickering decorre da repulsão magnética de polos norte dos grãos de celulose.",
                "A energia térmica molecular decompõe as nanopartículas de sílica em gás hélio radioativo instantaneamente."
            ],
            "A",
            r"Dedução da Energia de Ancoragem Interfacial de Pickering: Considere uma nanopartícula sólida esférica de raio $r$ posicionada na interface plana entre uma fase aquosa ($w$) e uma fase oleosa ($o$). A posição de equilíbrio mecânico da partícula na interface é descrita pela célebre Equação de Young para o ângulo de contato trifásico: $\cos\theta = \frac{\gamma_{\text{so}} - \gamma_{\text{sw}}}{\gamma_{\text{ow}}}$, onde $\gamma_{\text{so}}$, $\gamma_{\text{sw}}$ e $\gamma_{\text{ow}}$ são as energias livres interfaciais sólido-óleo, sólido-água e óleo-água, respectivamente. Quando a nanopartícula adsorve-se na interface, ela substitui uma área circular plana de contato óleo-água dada por $A_{\text{removida}} = \pi r^2 \sin^2\theta$, diminuindo a energia livre de Gibbs do sistema interfacial. A energia mecânica de ancoragem $\Delta E$ requerida para arrancar essa nanopartícula da interface líquida e transportá-la de volta para o interior da fase aquosa contínua é calculada pela integração termodinâmica da variação de área interfacial: $\Delta E = \pi r^2 \gamma_{\text{ow}} (1 - \cos\theta)^2$.",
            r"Cálculo quantitativo e o aprisionamento irreversível ultraestável: Substituindo os parâmetros nanotecnológicos: Raio da partícula: $r = 10\text{ nm} = 1{,}0 \times 10^{-8}\text{ m}$; tensão interfacial óleo-água: $\gamma_{\text{ow}} = 30\text{ mN/m} = 0{,}030\text{ N/m}$; ângulo de contato: $\theta = 90^\circ \implies \cos(90^\circ) = 0 \implies (1 - \cos 90^\circ)^2 = (1 - 0)^2 = 1$. Multiplicando os termos: $\Delta E = \pi \times (1{,}0 \times 10^{-8}\text{ m})^2 \times (0{,}030\text{ N/m}) \times (1) = \pi \times 1{,}0 \times 10^{-16} \times 0{,}030 \approx 9{,}4248 \times 10^{-18}\text{ Joules}$. A escala de energia da agitação térmica aleatória das moléculas do solvente (o bombardeio térmico browniano de colisões) é dada pelo produto da constante de Boltzmann pela temperatura absoluta: $E_{\text{térmica}} = k_B T = (1{,}3806 \times 10^{-23}\text{ J/K}) \times (298{,}15\text{ K}) \approx 4{,}116 \times 10^{-21}\text{ Joules}$. Calculando a razão entre a energia de ancoragem da nanopartícula e a energia térmica molecular: $\frac{\Delta E}{k_B T} = \frac{9{,}425 \times 10^{-18}\text{ J}}{4{,}116 \times 10^{-21}\text{ J}} \approx 2.290$ (mais de duas mil e duzentas vezes superior ao choque térmico de $k_B T$!). Enquanto moléculas de surfactantes orgânicos comuns possuem energias de adsorção fracas de apenas $1 \text{ a } 5 \, k_B T$ (adsorvendo e dessorvendo continuamente em frações de microssegundo), as nanopartículas de Pickering ficam presas em um profundo poço de potencial mecânico irremovível. Milhares de nanopartículas empacotam-se na superfície de cada microgota de óleo formando uma 'armadura cristalina sólida coloidal' compacta (blindagem por esferas duras). Quando duas gotas de óleo colidem em suspensão, a barreira mecânica intransponível das nanopartículas impede o contato físico direto entre as fases líquidas apolares: a coalescência é $100\%$ bloqueada, gerando emulsões com estabilidade perpétua que duram anos sem coalescer, amplamente empregadas em cosméticos hipoalergênicos sem surfactantes e entrega direcionada de fármacos anticâncer."
        )
    ]

    # Processa as 20 questões básicas
    for i, (enunciado, alts, gab, exp) in enumerate(basicas, 1):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF06CI01 | dificuldade: basico | objeto: misturas-homogeneas-heterogeneas-solucoes -->")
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

    # Processa as 20 questões intermediárias
    for i, (enunciado, alts, gab, exp) in enumerate(intermediarias, 21):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF06CI01 | dificuldade: intermediario | objeto: misturas-homogeneas-heterogeneas-solucoes -->")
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

    # Processa as 20 questões difíceis
    for i, (enunciado, alts, gab, et1, et2) in enumerate(dificeis, 41):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF06CI01 | dificuldade: dificil | objeto: misturas-homogeneas-heterogeneas-solucoes -->")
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
    lines.append("- ATKINS, Peter; JONES, Loretta. Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente. 5. ed. Porto Alegre: Bookman, 2012.")
    lines.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC/SEB, 2018.")
    lines.append("- BRADY, James E.; SENESE, Fred. Química: A Matéria e Suas Transformações. 4. ed. Rio de Janeiro: LTC, 2004.")
    lines.append("- KOTZ, John C.; TREICHEL, Paul M.; TOWNSEND, John R.; TREICHEL, David A. Química Geral e Reações Químicas. 9. ed. São Paulo: Cengage Learning, 2015.")
    lines.append("- RUSSELL, John B. Química Geral. 2. ed. São Paulo: Makron Books, 1994.")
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

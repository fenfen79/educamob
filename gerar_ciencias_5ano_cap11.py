# -*- coding: utf-8 -*-
"""
Script gerador da lista de 60 exercícios atômicos de Ciências do 5º Ano - Capítulo 11:
Objeto de Conhecimento: Instrumentos ópticos de observação e tecnologias de imagem
Habilidade: EF05CI13
Destino: content/fundamental-1/5-ano/ciencias/cap-11-instrumentos-oticos/ebooks/ef05ci13-exercicios.md
"""

import sys
import subprocess

def main():
    dest = "content/fundamental-1/5-ano/ciencias/cap-11-instrumentos-oticos/ebooks/ef05ci13-exercicios.md"
    tmp = "temp_draft.md"

    lines = []
    lines.append("---")
    lines.append('série: "5º Ano do Ensino Fundamental"')
    lines.append('disciplina: "Ciências"')
    lines.append('objeto_de_conhecimento: "Instrumentos ópticos de observação e tecnologias de imagem"')
    lines.append('ebook_fonte: "content/fundamental-1/5-ano/ciencias/cap-11-instrumentos-oticos/ebooks/ef05ci13.md"')
    lines.append('habilidades: "EF05CI13"')
    lines.append("total_exercicios: 60")
    lines.append("distribuicao:")
    lines.append("  basico: 20")
    lines.append("  intermediario: 20")
    lines.append("  dificil: 20")
    lines.append("---")
    lines.append("")
    lines.append("# Lista de Exercícios: Instrumentos Ópticos de Observação e Tecnologias de Imagem")
    lines.append("")
    lines.append("## Nível Básico (Questões 1-20)")
    lines.append("")

    basicas = [
        (
            "Qual é o fenômeno ondulatório da luz que ocorre quando um raio luminoso atravessa o vidro curvo de uma lente de aumento sofrendo desvio em sua velocidade e trajetória?",
            [
                "Refração luminosa.",
                "Reflexão metálica.",
                "Difusão térmica.",
                "Absorção atômica.",
                "Polarização magnética."
            ],
            "A",
            "A refração ocorre quando a luz transita entre meios de densidades ópticas distintas (como ar e vidro), alterando sua velocidade e sofrendo desvio angular."
        ),
        (
            "Em uma lupa simples de mão, que formato geométrico de lente transparente é utilizado para fazer os raios de luz convergirem e formarem uma imagem ampliada?",
            [
                "Lente convergente biconvexa, mais espessa no centro do que nas bordas.",
                "Lente divergente côncava, mais fina no centro do que nas bordas.",
                "Lâmina de vidro plano com faces perfeitamente paralelas.",
                "Espelho plano opaco coberto por película de prata.",
                "Prisma triangular fechado preenchido com mercúrio líquido."
            ],
            "A",
            "Lupas utilizam lentes biconvexas (convergentes), que desviam os raios de luz em direção ao eixo central focal, ampliando a imagem percebida."
        ),
        (
            "Qual instrumento óptico clássico combina espelhos planos inclinados a 45 graus para permitir a um observador olhar por cima de muros ou da água sem se expor?",
            [
                "Periscópio.",
                "Microscópio.",
                "Telescópio espacial.",
                "Câmera escura.",
                "Astrolábio náutico."
            ],
            "A",
            "O periscópio utiliza dois espelhos planos em ângulo de 45° que realizam reflexões sucessivas de 90°, viabilizando a visão sobre obstáculos."
        ),
        (
            "Na luneta astronômica refratora aperfeiçoada por Galileu Galilei em 1609, qual é a função primordial da lente objetiva localizada na extremidade frontal do tubo?",
            [
                "Captar a luz vinda do astro distante e concentrá-la formando uma imagem real interna.",
                "Aumentar o brilho das estrelas injetando fótons gerados por eletricidade.",
                "Bloquear 100% da luz solar para permitir apenas a entrada de raios gama.",
                "Girar o tubo mecânico para acompanhar a rotação da Terra automaticamente.",
                "Projetar calor térmico para evitar que as lentes congelem no sereno noturno."
            ],
            "A",
            "A objetiva possui grande abertura e foco longo para coletar a luz tênue emitida pelo objeto celeste e formar a imagem intermediária."
        ),
        (
            "Quando observamos a projeção de uma árvore em uma câmera escura de orifício minúsculo (pinhole), como a imagem se projeta na parede oposta?",
            [
                "A imagem projeta-se real e invertida de cabeça para baixo e da esquerda para a direita.",
                "A imagem surge totalmente borrada sem nenhuma nitidez de contorno.",
                "A imagem mantém-se perfeitamente direita sem qualquer modificação geométrica.",
                "A imagem reflete em tamanho dez vezes maior que a árvore verdadeira.",
                "A imagem desaparece instantaneamente porque a luz é absorvida pelo orifício."
            ],
            "A",
            "Devido à propagação retilínea da luz, os raios superiores cruzam o orifício em direção à base e os inferiores sobem para o topo, invertendo a imagem."
        ),
        (
            "Identifique o cientista que, em 1665, utilizou um microscópio composto para analisar fatias de cortiça vegetal e utilizou pela primeira vez a palavra 'célula':",
            [
                "Robert Hooke.",
                "Isaac Newton.",
                "Galileu Galilei.",
                "Johannes Kepler.",
                "Nicolau Copérnico."
            ],
            "A",
            "Robert Hooke publicou em seu livro Micrographia (1665) a observação dos poros ocos regulares da cortiça, batizando-os de 'células'."
        ),
        (
            "Qual componente óptico foi introduzido por Isaac Newton em seu telescópio refletor de 1668 para eliminar o problema de franjas coloridas (aberração cromática)?",
            [
                "Um espelho primário côncavo de metal polido no fundo do tubo óptico.",
                "Um conjunto de cinco lentes de cristal de quartzo sobrepostas.",
                "Um filtro de água destilada instalado na entrada do tubo.",
                "Uma lâmpada incandescente acoplada na ocular traseira.",
                "Um prisma de vidro rotativo que mistura todas as cores do arco-íris."
            ],
            "A",
            "Espelhos refletores operam por reflexão independente do comprimento de onda da luz, eliminando completamente a aberração cromática das lentes."
        ),
        (
            "Sobre o funcionamento do microscópio óptico composto biológico, como se calcula a sua ampliação total a partir das lentes objetiva e ocular?",
            [
                "Multiplicando o fator de aumento da lente objetiva pelo fator de aumento da lente ocular.",
                "Somando os números de aumento das duas lentes em uma escala aritmética simples.",
                "Subtraindo o aumento da ocular do valor nominal registrado na objetiva.",
                "Dividindo a distância focal da objetiva pelo comprimento total do tubo metálico.",
                "Calculando a média ponderada do diâmetro das lentes de vidro instaladas."
            ],
            "A",
            "O aumento total de um microscópio composto é multiplicativo: $M_{\\text{total}} = M_{\\text{obj}} \\times M_{\\text{oc}}$."
        ),
        (
            "Em relação à propagação da luz em um meio homogêneo e transparente como o ar puro, qual é o princípio físico que rege sua trajetória?",
            [
                "Propagação retilínea da luz ao longo de feixes em linha reta.",
                "Propagação parabólica contínua curvando-se espontaneamente para o norte.",
                "Movimento helicoidal em espiral ao redor das moléculas gasosas.",
                "Deslocamento em zigue-zague oscilando em ângulos retos constantes.",
                "Propagação esférica caótica que impede a formação de sombras geométricas."
            ],
            "A",
            "A luz propaga-se estritamente em linha reta em meios homogêneos e isótropos, princípio basilar da óptica geométrica."
        ),
        (
            "Um estudante utiliza uma lupa manual para ler uma palavra impressa em letras muito pequenas. Para que ele veja a imagem ampliada e direita, onde o papel deve ficar posicionado?",
            [
                "A uma distância da lente inferior à sua distância focal.",
                "A uma distância de dez metros da superfície curva da lente.",
                "No infinito óptico apontado para o zênite do céu aberto.",
                "A uma distância equivalente ao quádruplo da distância focal.",
                "Colado aos olhos do observador com a lupa encostada na parede oposta."
            ],
            "A",
            "Para formar uma imagem virtual, direita e maior através de uma lente convergente, o objeto deve situar-se entre o foco e o centro óptico ($d < f$)."
        ),
        (
            "A Lei da Reflexão da luz estabelece que, ao incidir sobre um espelho plano perfeitamente polido, o ângulo de incidência em relação à reta normal é:",
            [
                "Exatamente igual ao ângulo de reflexão.",
                "Sempre a metade do ângulo formado pelo raio refletido.",
                "O dobro do ângulo medido na saída da superfície.",
                "Inversamente proporcional à temperatura ambiente do espelho.",
                "Independente do feixe incidente variando entre 0 e 180 graus aleatoriamente."
            ],
            "A",
            "Pela Lei da Reflexão, o ângulo de incidência é rigorosamente igual ao ângulo de reflexão: $\\theta_i = \\theta_r$."
        ),
        (
            "Como a invenção da luneta astronômica por Galileu transformou a visão humana sobre o Sistema Solar no início do século XVII?",
            [
                "Revelou crateras na Lua, luas em Júpiter e fases em Vênus, refutando o modelo geocêntrico.",
                "Provou que o Sol girava em torno da Terra em uma órbita rígida de cristal.",
                "Descobriu que todas as estrelas eram lâmpadas elétricas fixadas no firmamento.",
                "Demonstrou que os planetas eram planos e flutuavam em um oceano espacial de éter.",
                "Confirmou que a Terra era o centro geométrico imóvel de todo o Universo."
            ],
            "A",
            "As descobertas de Galileu com a luneta forneceram evidências visuais irrefutáveis que sustentaram o modelo heliocêntrico de Copérnico."
        ),
        (
            "Qual dispositivo de observação indireta foi crucial para a tripulação de submarinos militares monitorar navios na superfície do oceano mantendo o casco submerso?",
            [
                "Periscópio óptico.",
                "Microscópio binocular.",
                "Luneta de Galileu.",
                "Lupa de bancada.",
                "Câmera de difração de raios X."
            ],
            "A",
            "O periscópio permite a observação da superfície marítima a partir de uma embarcação submersa através de reflexões em espelhos ou prismas."
        ),
        (
            "Se um microscópio escolar possui uma lente ocular de 10x e o estudante seleciona um revólver com lente objetiva de 20x, qual é a ampliação final da amostra biológica?",
            [
                "200 vezes.",
                "30 vezes.",
                "100 vezes.",
                "20 vezes.",
                "2.000 vezes."
            ],
            "A",
            "A ampliação total é calculada por $M_{\\text{total}} = 10 \\times 20 = 200\\times$."
        ),
        (
            "Por que os telescópios de grandes observatórios astronômicos modernos são construídos no topo de montanhas altas e distantes de grandes cidades?",
            [
                "Para evitar a poluição luminosa urbana e operar sob uma atmosfera mais rarefeita e estável.",
                "Para ficar mais perto das estrelas reduzindo a distância da viagem dos fótons em 90%.",
                "Para proteger os espelhos ópticos contra o calor do núcleo de magma da Terra.",
                "Porque as montanhas possuem gravidade zero que facilita o giro mecânico do telescópio.",
                "Para impedir que os satélites artificiais colidam fisicamente com as cúpulas metálicas."
            ],
            "A",
            "Altitudes elevadas possuem menor turbulência atmosférica, ar mais seco e estão livres das luzes urbanas que ofuscam objetos tênues."
        ),
        (
            "O que acontece com os raios luminosos paralelos que atingem a face curva de uma lente esférica biconvexa?",
            [
                "Convergem em direção a um ponto focal comum no eixo principal.",
                "Espalham-se em leque divergindo como se partissem de um ponto virtual traseiro.",
                "Refletem em 180 graus retornando integralmente para a fonte de luz emissora.",
                "Transformam-se em raios laser monocromáticos verdes de alta energia.",
                "São totalmente absorvidos pela matéria transformando a lente em um corpo negro."
            ],
            "A",
            "Lentes convergentes biconvexas refratam feixes paralelos concentrando-os em seu ponto focal ($F$)."
        ),
        (
            "Qual é o componente das máquinas fotográficas digitais modernas que substituiu os antigos filmes fotográficos químicos para capturar a luz e registrar a imagem?",
            [
                "Sensor eletrônico de imagem (CMOS ou CCD) feito de silício semicondutor.",
                "Prisma de vidro giratório preenchido com mercúrio prateado líquido.",
                "Placa de cobre perfurada com milhares de agulhas microscópicas.",
                "Bateria de lítio fosforescente que absorve calor atmosférico radiante.",
                "Disco magnético giratório revestido com gelatina animal e brometo."
            ],
            "A",
            "Os sensores semicondutores CCD e CMOS convertem fótons luminosos incidentes em sinais elétricos que geram arquivos digitais de imagem."
        ),
        (
            "Ao apontar uma câmera escura com papel vegetal para uma lâmpada acesa, por que a imagem formada no papel não se espalha como um borrão uniforme de luz?",
            [
                "Porque o pequeno orifício seleciona raios que viajam em linha reta conectando cada ponto do objeto a um ponto específico da tela.",
                "Porque o orifício emite ondas de ultrassom que ordenam os fótons em fila indiana rígida.",
                "Porque a caixa de papelão atrai as partículas de luz com sua força magnética interna.",
                "Porque o ar dentro da caixa é resfriado a zero grau impedindo que os fótons colidam.",
                "Porque a lâmpada reconhece a presença do orifício e modula seus raios automaticamente."
            ],
            "A",
            "O pequeno diâmetro do estenopo restringe a passagem dos feixes, garantindo correspondência unívoca ponto a ponto pela propagação retilínea."
        ),
        (
            "Qual das seguintes atividades profissionais depende diretamente do uso de microscópios ópticos de alta precisão em seu cotidiano?",
            [
                "Médicos patologistas analisando biópsias para identificar células tumorais em tecidos.",
                "Pilotos de avião comercial navegando em voos de cruzeiro intercontinentais.",
                "Mestres de obras calculando a quantidade de cimento necessária para uma laje.",
                "Engenheiros florestais utilizando mapas de satélite para demarcar limites de parques.",
                "Astrônomos medindo o período de rotação de asteroides no cinturão de Kuiper."
            ],
            "A",
            "A análise histológica e citopatológica de tecidos humanos em biópsias exige magnificação microscópica para identificar anomalias celulares."
        ),
        (
            "Em relação ao uso de óculos de grau por pessoas com miopia ou hipermetropia, qual é a função das lentes colocadas diante dos olhos?",
            [
                "Ajustar a refração da luz para que a imagem seja focada com precisão sobre a retina.",
                "Aumentar a quantidade de cores visíveis pelo olho humano além do espectro óptico.",
                "Bloquear 100% da luz solar para manter a pupila sempre dilatada no escuro.",
                "Substituir o cristalino biológico por vidro líquido injetado diretamente na córnea.",
                "Emitir feixes elétricos contínuos que estimulam os neurônios do nervo óptico cerebral."
            ],
            "A",
            "As lentes corretivas compensam falhas de convergência ou divergência ocular, redirecionando o plano focal diretamente para a fóvea da retina."
        )
    ]

    intermediarias = [
        (
            "Um grupo de estudantes constrói uma luneta astronômica utilizando dois tubos de PVC. A lente objetiva possui uma distância focal de 600 mm e a lente ocular possui uma distância focal de 15 mm. Qual é o aumento angular produzido por essa luneta?",
            [
                "40 vezes.",
                "615 vezes.",
                "585 vezes.",
                "25 vezes.",
                "9.000 vezes."
            ],
            "A",
            "O aumento angular de uma luneta astronômica é dado pela razão $\\gamma = f_{\\text{obj}} / f_{\\text{oc}} = 600 / 15 = 40\\times$."
        ),
        (
            "Durante a montagem de um periscópio com caixa de papelão, dois alunos fixam os dois espelhos planos com ângulos diferentes: o superior a 45 graus e o inferior a 60 graus. O que acontecerá quando eles tentarem observar o ambiente?",
            [
                "A luz refletida pelo primeiro espelho não será direcionada horizontalmente para os olhos, impedindo a visão do alvo.",
                "A imagem será ampliada em vinte vezes como se o periscópio fosse um microscópio.",
                "A imagem ficará invertida de ponta-cabeça com as cores do arco-íris sobrepostas.",
                "Os espelhos quebrarão instantaneamente sob a pressão da luz concentrada no vidro.",
                "A visualização será perfeita porque qualquer ângulo de espelho produz imagens idênticas."
            ],
            "A",
            "Para que a luz sofra dois desvios retos de 90° e retorne à trajetória horizontal paralela, ambos os espelhos devem estar estritamente a 45°."
        ),
        (
            "Em uma câmera escura de orifício com profundidade de 20 cm, projeta-se a imagem de um prédio de 10 metros de altura situado a 50 metros de distância do orifício. Qual é a altura da imagem invertida projetada no fundo da câmera?",
            [
                "4 centímetros.",
                "10 centímetros.",
                "2 centímetros.",
                "8 centímetros.",
                "1 centímetro."
            ],
            "A",
            "Pela semelhança de triângulos retilíneos: $h_i / H_o = d_i / D_o \\implies h_i / 10 = 0{,}20 / 50 \\implies h_i = 10 \\times 0{,}004 = 0{,}04\\text{ m} = 4\\text{ cm}$."
        ),
        (
            "Por que as lunetas refratoras antigas apresentavam o defeito óptico de 'aberração cromática', fazendo com que as bordas de planetas e estrelas aparecessem com franjas coloridas?",
            [
                "Porque o vidro da lente refrata cada cor do espectro visível com um índice ligeiramente diferente, focando cada cor em pontos desiguais.",
                "Porque a poeira cósmica espacial queima em contato com os tubos de madeira das lunetas antigas.",
                "Porque a retina humana perde a capacidade de distinguir cores ao olhar através de tubos longos.",
                "Porque os vidros fabricados no século XVII continham pigmentos de tinta azul e vermelha na massa.",
                "Porque a luz das estrelas viaja no tempo perdendo energia cinética ao atingir o ar da Terra."
            ],
            "A",
            "A dispersão cromática ocorre porque a velocidade da luz no vidro varia com o comprimento de onda ($n(\\lambda)$), dispersando as cores em focos distintos."
        ),
        (
            "Um pesquisador em laboratório microbiológico dispõe de um microscópio composto com oculares de 10x e três opções de objetivas: 4x, 10x e 40x. Para observar bactérias cujo diâmetro é de aproximadamente 2 micrômetros, qual configuração proporciona maior ampliação?",
            [
                "Ocular de 10x com a objetiva de 40x, totalizando um aumento de 400 vezes.",
                "Ocular de 10x com a objetiva de 4x, totalizando um aumento de 40 vezes.",
                "Ocular de 10x com a objetiva de 10x, totalizando um aumento de 100 vezes.",
                "Usar apenas a lente ocular removendo todas as objetivas para diminuir a resistência da luz.",
                "Inverter a posição colocando a objetiva perto do olho e a ocular sobre a lâmina de vidro."
            ],
            "A",
            "A maior ampliação disponível é obtida com a objetiva mais potente: $10 \\times 40 = 400\\times$, ideal para visualizar contornos de bactérias maiores."
        ),
        (
            "Qual é a diferença física basilar entre uma imagem 'real' e uma imagem 'virtual' formada por sistemas ópticos de lentes ou espelhos?",
            [
                "Imagens reais são formadas pelo cruzamento efetivo de raios luminosos e podem ser projetadas em anteparos; virtuais formam-se pelo prolongamento dos raios e só são vistas olhando através do instrumento.",
                "Imagens reais existem apenas na mente do observador e imagens virtuais são gravadas em placas metálicas.",
                "Imagens reais são sempre pretas e brancas e imagens virtuais possuem cores brilhantes em alta definição.",
                "Imagens reais propagam-se na velocidade do som e imagens virtuais propagam-se na velocidade da luz.",
                "Não existe diferença física real, sendo apenas termos comerciais criados por fabricantes de câmeras fotográficas."
            ],
            "A",
            "Imagens reais resultam da convergência física dos feixes e podem ser capturadas em telas; imagens virtuais emergem da divergência percebida pelo olho."
        ),
        (
            "Em relação à conservação da nitidez na câmera escura de orifício, o que ocorre se o orifício de entrada de luz for alargado de 1 mm para 2 cm de diâmetro?",
            [
                "A imagem ganha muita claridade, porém torna-se extremamente borrada e perde toda a nitidez de detalhes.",
                "A imagem torna-se vinte vezes mais nítida permitindo enxergar átomos do ar em tempo real.",
                "A imagem deixa de ser invertida passando a ficar automaticamente em pé e espelhada.",
                "A luz sofre reflexão total interna no ar impedindo qualquer projeção de fótons no fundo da caixa.",
                "A caixa quebra pela concentração de calor luminoso provocando combustão instantânea do papel vegetal."
            ],
            "A",
            "Um orifício largo permite que múltiplos cones de luz de cada ponto do objeto atinjam regiões sobrepostas da tela, gerando borrão (círculos de confusão)."
        ),
        (
            "Ao mergulhar uma caneta em um copo com água límpida, observamos que a haste da caneta parece 'quebrada' ou deslocada na linha de fronteira entre o ar e a água. Qual é a causa desse efeito visual?",
            [
                "A refração da luz decorrente da alteração de velocidade da onda luminosa ao passar da água para o ar.",
                "A reflexão total dos raios solares que são bloqueados pela densidade do plástico da caneta.",
                "A dissolução química imediata da tinta da caneta que deforma sua estrutura sólida.",
                "A contração térmica do vidro do copo provocada pelo peso das moléculas de água fria.",
                "A ilusão mental gerada pelo cansaço dos músculos oculares após longos períodos de leitura."
            ],
            "A",
            "A velocidade da luz na água ($v \\approx 225.000\\text{ km/s}$) é menor que no ar ($v \\approx 300.000\\text{ km/s}$); o desvio angular na refração desloca a imagem aparente."
        ),
        (
            "Por que os telescópios espaciais como o Hubble e o James Webb são colocados em órbita fora da atmosfera da Terra em vez de ficarem no solo?",
            [
                "Para evitar a turbulência, absorção de radiação e distorções causadas pela atmosfera terrestre, alcançando nitidez e resolução inalcançáveis no solo.",
                "Para escapar da gravidade da Terra para que as fotos não caiam durante o processo de download digital.",
                "Porque o vidro dos espelhos espaciais não suporta o oxigênio da Terra sem quebrar em pedaços.",
                "Para encurtar a distância até a galáxia de Andrômeda em 99% facilitando a captura de fotos rápidas.",
                "Para evitar que as nuvens espaciais colidam com as montanhas dos continentes durante tempestades."
            ],
            "A",
            "A atmosfera absorve faixas de infravermelho e ultravioleta e a turbulência térmica cintila as estrelas; no espaço, a visão é límpida e difração-limitada."
        ),
        (
            "Em uma feira de ciências escolar, estudantes utilizam uma lente biconvexa para concentrar a luz solar sobre uma folha de papel preto seco até que ela comece a fumegar. Que propriedade da lente viabiliza esse experimento?",
            [
                "A lente converge feixes paralelos de energia solar radiante sobre um ponto focal minúsculo, elevando drasticamente a densidade térmica pontual.",
                "A lente adiciona energia atômica gerada por fissão nuclear das moléculas de sílica do vidro.",
                "A lente esfria o ar circundante gerando uma faísca piezoelétrica de eletricidade estática pura.",
                "A cor preta do papel repele a gravidade forçando a madeira a liberar oxigênio em chamas espontâneas.",
                "A luz solar converte o vidro transparente em diamante artificial refletor de micro-ondas de rádio."
            ],
            "A",
            "Ao concentrar a irradiância solar de uma área ampla em um foco diminuto ($P/A$), a temperatura ultrapassa o ponto de ignição da celulose."
        ),
        (
            "Como funciona o sistema de foco de um microscópio óptico composto dotado de parafusos macrométrico e micrométrico?",
            [
                "O macrométrico realiza movimentos verticais rápidos e amplos da platina para busca inicial; o micrométrico faz ajustes finos milimétricos de extrema precisão.",
                "O macrométrico altera a cor da luz da lâmpada e o micrométrico gira o espelho de bronze no rodapé.",
                "O macrométrico troca o tipo de vidro da lente e o micrométrico adiciona gotas de óleo sobre o olho.",
                "O macrométrico move o microscópio para a esquerda e o micrométrico move o instrumento para a direita.",
                "Ambos os parafusos realizam rigorosamente a mesma função sendo apenas peças sobressalentes de reposição."
            ],
            "A",
            "O parafuso macrométrico estabelece o plano focal aproximado da amostra, enquanto o micrométrico garante a focagem milimétrica de alta resolução."
        ),
        (
            "Qual é o papel do condensador óptico e do diafragma de íris situados logo abaixo da mesa (platina) de um microscópio de laboratório?",
            [
                "Concentrar o feixe luminoso da lâmpada sobre a amostra e controlar a intensidade e abertura angular do cone de luz incidente.",
                "Resfriar a lâmina de vidro com jatos de ar comprimido para que as bactérias não evaporem com o calor.",
                "Medir o peso atômico das células biológicas utilizando sensores gravimétricos embutidos no metal.",
                "Armazenar energia solar em baterias químicas para garantir o funcionamento durante apagões de rede.",
                "Filtrar as bactérias perigosas impedindo que elas escapem pelo tubo de observação ocular."
            ],
            "A",
            "O condensador converge a iluminação sobre o espécime e o diafragma modula a intensidade luminosa e o contraste de refração."
        ),
        (
            "Um astrônomo amador deseja aumentar o poder de coleta de luz de seu telescópio para enxergar nebulosas tênues no céu profundo. Qual modificação estrutural ele deve priorizar?",
            [
                "Aumentar o diâmetro (abertura) da lente objetiva ou do espelho primário coletor.",
                "Trocar a ocular por uma lente de plástico com o menor diâmetro físico possível.",
                "Pintar a parte externa do tubo metálico com tinta prateada automotiva brilhante.",
                "Aumentar o comprimento do tubo óptico em dez metros sem alterar o tamanho do espelho.",
                "Instalar uma bateria elétrica mais potente para iluminar o interior do tubo com LEDs vermelhos."
            ],
            "A",
            "O poder de captação de luz escala com a área da abertura ($A \\propto D^2$); dobrar o diâmetro quadruplica a quantidade de fótons capturados."
        ),
        (
            "Em relação ao telescópio refletor newtoniano, como a imagem formada pelo espelho primário no fundo do tubo é direcionada para os olhos do observador na lateral?",
            [
                "Através de um pequeno espelho secundário plano inclinado a 45 graus posicionado próximo à entrada do tubo óptico.",
                "Através de cabos de fibra óptica de plástico que dobram a luz por dentro das paredes do metal.",
                "Por meio de uma lente divergente que empurra a luz para fora pela extremidade traseira.",
                "Utilizando um ventilador centrífugo que suga os fótons em direção ao topo do instrumento.",
                "A imagem viaja por ondas de rádio bluetooth até uma tela de cristal líquido instalada na ocular."
            ],
            "A",
            "O espelho secundário plano inclinado a 45° intercepta o cone de luz do primário e o deflete em 90° para a lateral do tubo, onde fica a ocular."
        ),
        (
            "Qual fenômeno óptico é o responsável pela formação de arco-íris na atmosfera e fundamentou a descoberta de Isaac Newton sobre a luz branca usando prismas de vidro?",
            [
                "Dispersão luminosa da luz por refração diferencial de cores.",
                "Reflexão difusa por partículas sólidas de fuligem em suspensão.",
                "Polarização magnética do oxigênio atmosférico pelo vento polar.",
                "Absorção térmica da luz azul pelas folhas verdes das florestas.",
                "Emissão espontânea de laser pelas gotas de chuva em queda livre."
            ],
            "A",
            "A dispersão ocorre porque cada cor possui comprimento de onda próprio e sofre refração com ângulo diferente no vidro ou na gota de chuva."
        ),
        (
            "Em uma câmera fotográfica digital, qual elemento mecânico ou eletrônico controla a quantidade de tempo durante a qual o sensor de imagem fica exposto à entrada de luz?",
            [
                "O obturador.",
                "A distância focal da objetiva.",
                "O visor óptico pentaprisma.",
                "O anel manual de foco da lente.",
                "A carcaça plástica externa do corpo."
            ],
            "A",
            "O obturador atua como uma cortina mecânica ou digital que regula o tempo exato de exposição do sensor aos raios luminosos."
        ),
        (
            "Se um estudante aproxima um objeto de uma lente convergente de modo que ele fique posicionado a uma distância exatamente igual ao dobro da distância focal ($d = 2f$), como será a imagem projetada em uma tela no lado oposto?",
            [
                "A imagem será real, invertida e com tamanho rigorosamente idêntico ao do objeto original.",
                "A imagem será virtual, direita e dez vezes maior que o objeto inicial.",
                "A imagem desaparecerá completamente no infinito sem possibilidade de projeção.",
                "A imagem ficará reduzida a um ponto brilhante microscópico de calor puro.",
                "A imagem projeta-se distorcida em forma de arco-íris circular sem nenhuma nitidez."
            ],
            "A",
            "Pela equação dos pontos conjugados de Gauss, quando $p = 2f$, temos $p' = 2f$ e o aumento linear transversal é $A = -p'/p = -1$ (real, invertida e do mesmo tamanho)."
        ),
        (
            "Como a invenção do microscópio óptico impactou a teoria da 'Geração Espontânea' (abiogênese), que afirmava que seres vivos podiam nascer de matéria inanimada podre?",
            [
                "Permitiu descobrir microrganismos e ovos microscópicos invisíveis a olho nu, provando que a vida sempre provém de outros seres vivos preexistentes.",
                "Confirmou que pedras e tecidos velhos geram larvas de moscas por forças mágicas espontâneas.",
                "Provou que os micróbios nascem do pó através de reações eletrostáticas de calor no ar.",
                "Não teve nenhuma influência nas pesquisas biológicas da época de Louis Pasteur.",
                "Mostrou que a água fervida atrai bactérias que caem de meteoritos cósmicos do espaço."
            ],
            "A",
            "O microscópio revelou os microrganismos e esporos suspensos no ar, permitindo a Redi, Spallanzani e Pasteur derrubarem a abiogênese."
        ),
        (
            "Por que os espelhos retrovisores externos do lado do passageiro em veículos modernos são espelhos esféricos ligeiramente convexos em vez de espelhos planos?",
            [
                "Porque espelhos convexos proporcionam um campo visual muito mais amplo, diminuindo os pontos cegos perigosos na direção.",
                "Porque espelhos convexos aproximam as imagens dos carros dando a ilusão de que estão mais perto.",
                "Porque espelhos convexos eliminam a luz dos faróis altos transformando o feixe em luz azul.",
                "Porque vidros convexos são imunes a quebras mecânicas em colisões de trânsito em rodovias.",
                "Por uma exigência puramente estética dos fabricantes de automóveis esportivos sem finalidade física."
            ],
            "A",
            "Espelhos convexos formam imagens virtuais, direitas e reduzidas, comprimindo um campo angular muito mais vasto no campo visual do motorista."
        ),
        (
            "Um médico utiliza um endoscópio médico para examinar o interior do estômago de um paciente. Qual é o princípio da física óptica que transporta a luz por cabos flexíveis até o interior do corpo sem perdas pelo caminho?",
            [
                "Reflexão total interna da luz no interior de fibras ópticas flexíveis de vidro de alta pureza.",
                "Refração contínua da luz pelo suco gástrico do aparelho digestório do paciente.",
                "Emissão de ondas de rádio FM que aquecem as paredes mucosas do estômago.",
                "Difusão de raios cósmicos de nêutrons através de membranas de chumbo flexível.",
                "Condução elétrica direta da luz por fios de cobre revestidos com borracha preta."
            ],
            "A",
            "A reflexão total interna ocorre quando a luz incide na fronteira núcleo-casca da fibra sob ângulo superior ao ângulo limite crítico, guiando os feixes com zero perda."
        )
    ]

    dificeis = [
        (
            r"Pela Equação dos Fabricantes de Lentes (Fórmula de Halley) aplicada a uma lente delgada imersa no ar ($n_{\text{ar}} = 1$), a distância focal $f$ depende do índice de refração do vidro ($n$) e dos raios de curvatura das duas faces esféricas ($R_1$ e $R_2$): $\frac{1}{f} = (n - 1) \left( \frac{1}{R_1} - \frac{1}{R_2} \right)$. Um laboratório de óptica projeta uma lente biconvexa simétrica para a objetiva de uma luneta escolar, utilizando vidro crown com índice de refração $n = 1{,}50$. Sabendo que ambas as faces possuem raios de curvatura com mesmo módulo $|R| = 40 \text{ cm}$ (adotando pela convenção de sinais que $R_1 = +40 \text{ cm}$ para a face convexa frontal e $R_2 = -40 \text{ cm}$ para a face convexa traseira), determine analiticamente a convergência (vergence em dioptrias, $V = 1/f$) e a distância focal ($f$) da lente. Em seguida, calcule a que distância da lente deve ser posicionado um objeto real para que ela projete em um anteparo uma imagem real invertida com exatamente o triplo do tamanho do objeto ($|A| = 3$).",
            [
                r"A distância focal é $f = +40 \text{ cm}$ ($V = +2{,}5 \text{ dioptrias}$); para obter aumento linear transversal $|A| = 3$ com imagem real ($A = -3$), o objeto deve ser posicionado a uma distância de $p = \frac{4}{3} f = 53{,}33 \text{ cm}$ do centro óptico da lente.",
                "A distância focal calculada é de $10 \text{ cm}$ e o objeto deve ficar a $2 \text{ metros}$ da lente.",
                "A convergência é negativa em $-5 \text{ dioptrias}$ provando que a lente é divergente plana.",
                "A distância focal é infinita demonstrando que lentes de vidro crown não curvam a luz no ar.",
                "O objeto precisa ser posicionado no foco exato de $40 \text{ cm}$ para formar imagem de tamanho triplo."
            ],
            "A",
            r"Cálculo analítico da distância focal e da convergência: Pela fórmula dos fabricantes de lentes delgadas: $\frac{1}{f} = (n - 1) \left( \frac{1}{R_1} - \frac{1}{R_2} \right)$. Inserindo os dados ópticos ($n = 1{,}50$, $R_1 = +0{,}40 \text{ m}$ e $R_2 = -0{,}40 \text{ m}$): $\frac{1}{f} = (1{,}50 - 1) \left( \frac{1}{0{,}40} - \left(-\frac{1}{0{,}40}\right) \right) = 0{,}50 \left( 2{,}5 + 2{,}5 \right) = 0{,}50 \times 5{,}0 = 2{,}5 \text{ m}^{-1}$. Portanto, a convergência da lente é $V = +2{,}5 \text{ dioptrias}$ (graus) e a distância focal é $f = \frac{1}{2{,}5} = 0{,}40 \text{ m} = +40 \text{ cm}$.",
            r"Resolução cinemática da posição do objeto para aumento transversal triplo: O aumento linear transversal relaciona as distâncias do objeto ($p$) e da imagem ($p'$) ao centro óptico por $A = -\frac{p'}{p}$. Como a imagem projetada em anteparo é forçosamente real e invertida, o aumento deve ser negativo: $A = -3 \implies -\frac{p'}{p} = -3 \implies p' = 3p$. Aplicando a célebre Equação de Gauss dos pontos conjugados: $\frac{1}{f} = \frac{1}{p} + \frac{1}{p'} \implies \frac{1}{f} = \frac{1}{p} + \frac{1}{3p} = \frac{3 + 1}{3p} = \frac{4}{3p}$. Isolando a distância do objeto $p$: $p = \frac{4}{3} f$. Substituindo a distância focal encontrada ($f = 40 \text{ cm}$): $p = \frac{4 \times 40}{3} = \frac{160}{3} \approx 53{,}33 \text{ cm}$. A imagem se formará em $p' = 3 \times 53{,}33 = 160 \text{ cm}$ atrás da lente, comprovando analiticamente a formação de uma imagem nítida, real, invertida e três vezes magnificada."
        ),
        (
            r"O Critério de Resolução Angular de Rayleigh estabelece o limite físico fundamental de difração imposto pelo comprimento de onda da luz ($\lambda$) sobre a abertura circular de diâmetro $D$ de um telescópio astronômico: $\theta_{\text{min}} \approx 1{,}22 \frac{\lambda}{D}$ (em radianos). Dois astrônomos utilizam um telescópio refletor com espelho primário de diâmetro $D = 20 \text{ cm}$ ($0{,}20 \text{ m}$) para observar a cratera lunar Copérnico sob luz visível média ($\lambda = 550 \text{ nm} = 5{,}5 \times 10^{-7} \text{ m}$). Sabendo que a distância média Terra-Lua é de $d_{\text{TL}} \approx 384.400 \text{ km}$, deduza a resolução angular teórica mínima do telescópio (em radianos e em segundos de arco, onde $1 \text{ rad} \approx 206.265''$) e calcule a menor separação linear mínima mensurável entre duas formações rochosas na superfície lunar ($s \approx d_{\text{TL}} \cdot \theta_{\text{min}}$) que esse instrumento é capaz de distinguir sem que seus discos de Airy se fundam.",
            [
                r"A resolução angular teórica é $\theta_{\text{min}} \approx 1{,}22 \times \frac{5{,}5 \times 10^{-7}}{0{,}20} \approx 3{,}355 \times 10^{-6} \text{ rad} \approx 0{,}69''$ (segundos de arco); multiplicando pela distância lunar obtém-se uma resolução linear mínima na superfície da Lua de $s \approx 384.400 \text{ km} \times (3{,}355 \times 10^{-6}) \approx 1{,}29 \text{ km}$, demonstrando o limite físico intransponível da difração para essa abertura.",
                "A resolução calculada é de zero metros permitindo enxergar as pegadas dos astronautas da Terra.",
                "A separação mínima é de $500 \text{ km}$ provando que telescópios de 20 cm não enxergam a Lua.",
                "O critério de Rayleigh é anulado pela reflexão metálica dos espelhos parabólicos de Newton.",
                "A resolução angular depende exclusivamente da potência da lente ocular e não do diâmetro do espelho."
            ],
            "A",
            r"Dedução da difração por abertura circular e o Critério de Rayleigh: A luz é uma onda eletromagnética que, ao atravessar a pupila de entrada circular de diâmetro $D$ do telescópio, sofre difração de Fraunhofer. A imagem de uma fonte pontual distante (como uma estrela) não é um ponto geométrico infinitesimal, mas sim um padrão concêntrico de difração denominado Disco de Airy, circundado por anéis secundários tênues. O raio angular do primeiro mínimo escuro de intensidade nula é dado analiticamente pela primeira raiz da função de Bessel de primeira espécie: $\sin\theta \approx \theta = 1{,}21966 \frac{\lambda}{D} \approx 1{,}22 \frac{\lambda}{D}$. Pelo Critério de Rayleigh, duas fontes pontuais adjacentes são consideradas no limiar de resolução quando o pico central do disco de Airy da primeira fonte coincide exatamente com o primeiro mínimo escuro do padrão da segunda fonte.",
            r"Resolução quantitativa para a órbita lunar: Inserindo as grandezas operacionais: $\lambda = 5{,}5 \times 10^{-7} \text{ m}$ e $D = 0{,}20 \text{ m}$. O ângulo de resolução teórica é: $\theta_{\text{min}} = 1{,}22 \times \frac{5{,}5 \times 10^{-7}}{0{,}20} = 1{,}22 \times 2{,}75 \times 10^{-6} = 3{,}355 \times 10^{-6} \text{ radianos}$. Convertendo para segundos de arco sexagesimais ($1 \text{ rad} \approx \frac{180 \times 3600}{\pi} \approx 206.265''$): $\theta_{\text{min}} = 3{,}355 \times 10^{-6} \times 206.265'' \approx 0{,}692''$ (aproximadamente $0{,}7$ segundo de arco). Para calcular a menor estrutura geológica distinguível na superfície lunar, utiliza-se a aproximação para pequenos ângulos na distância Terra-Lua ($d_{\text{TL}} = 384.400 \text{ km} = 3{,}844 \times 10^8 \text{ m}$): $s = d_{\text{TL}} \cdot \theta_{\text{min}} = (384.400 \text{ km}) \times (3{,}355 \times 10^{-6}) \approx 1{,}289 \text{ km} \approx 1{,}29 \text{ km}$. Duas crateras de impacto vizinhas ou fendas de lava separadas por menos de cerca de 1,3 quilômetro parecerão fundidas em uma única mancha luminosa difusa, evidenciando por que a astronomia moderna exige espelhos coletores colossais de múltiplos metros de abertura."
        ),
        (
            r"Na física óptica do microscópio composto biológico, o limite de resolução espacial de Ernst Abbe ($d_{\text{Abbe}}$) define a menor distância entre dois pontos de uma célula que podem ser discernidos separadamente sob iluminação de comprimento de onda $\lambda$: $d_{\text{Abbe}} = \frac{\lambda}{2 \cdot \text{AN}}$, onde $\text{AN} = n \cdot \sin(\alpha)$ é a Abertura Numérica da lente objetiva, $n$ é o índice de refração do meio entre a lamínula e a lente frontal, e $\alpha$ é o semiângulo do cone de aceitação de luz capturado pela objetiva. Uma objetiva microscópica de alta resolução trabalha em ar ($n_{\text{ar}} = 1{,}00$) com semiângulo $\alpha = 45^\circ$, operando sob luz azul ($\lambda = 450 \text{ nm}$). Em seguida, o patologista aplica uma gota de óleo de cedro de imersão ($n_{\text{óleo}} = 1{,}515$) preenchendo o espaço entre a lamínula e uma objetiva especial de imersão em óleo com semiângulo $\alpha = 60^\circ$. Calcule a Abertura Numérica e o limite de resolução de Abbe para ambos os casos, demonstrando matematicamente por que a técnica de imersão em óleo é indispensável na microbiologia celular avançada.",
            [
                r"No ar: $\text{AN} = 1{,}00 \cdot \sin 45^\circ \approx 0{,}71$ e $d_{\text{Abbe}} = \frac{450}{2 \times 0{,}71} \approx 317 \text{ nm}$; com óleo de imersão: $\text{AN} = 1{,}515 \cdot \sin 60^\circ \approx 1{,}31$ e $d_{\text{Abbe}} = \frac{450}{2 \times 1{,}31} \approx 172 \text{ nm}$; o óleo quase dobra a Abertura Numérica e reduz o limite de resolução para 172 nm, permitindo visualizar detalhes subcelulares internos que seriam difusos a seco.",
                "No ar o limite de resolução é de 10 micrômetros e com óleo o microscópio cega o operador por reflexão total.",
                "A abertura numérica com óleo torna-se negativa diminuindo a luz em 99% de acordo com a lei de Snell.",
                "O óleo de imersão altera o DNA da bactéria para fazê-la brilhar em cores fluorescentes artificiais.",
                "A fórmula de Abbe não se aplica a lentes com óleo porque o líquido anula a velocidade de fase da luz."
            ],
            "A",
            r"Fundamentos da teoria de difração de Ernst Abbe para microscopia: Em 1873, Ernst Abbe demonstrou que a formação da imagem em um microscópio não é explicável puramente por raios retilíneos, mas sim pela interferência no plano focal posterior das ondas difratadas pela estrutura periódica da amostra microscópica. Para que uma estrutura espacial periódica de período $d$ seja resolvida, a lente objetiva precisa obrigatoriamente capturar pelo menos o feixe de difração de ordem zero e os feixes de primeira ordem ($\pm 1$). Pela condição de difração na abertura da lente de semiângulo $\alpha$ imersa em meio de índice $n$: $d \cdot (n \sin\alpha) \ge \frac{\lambda}{2} \implies d_{\text{min}} = \frac{\lambda}{2 \cdot \text{AN}}$, onde $\text{AN} = n \sin\alpha$ representa a capacidade da lente de coletar cones largos de luz difratada.",
            r"Resolução quantitativa comparativa e a física do óleo de imersão: 1) *Operação a seco no ar ($n = 1{,}00$, $\alpha = 45^\circ$):* Abertura numérica: $\text{AN}_{\text{ar}} = 1{,}00 \times \sin(45^\circ) = 1{,}00 \times \frac{\sqrt{2}}{2} \approx 0{,}707$. Limite de resolução de Abbe para luz azul ($\lambda = 450 \text{ nm} = 0{,}45 \, \mu\text{m}$): $d_{\text{Abbe, ar}} = \frac{450 \text{ nm}}{2 \times 0{,}707} \approx 318 \text{ nm} \approx 0{,}32 \, \mu\text{m}$. Estruturas celulares menores que $318 \text{ nm}$ sofrem difração destrutiva e não são discerníveis. 2) *Operação com óleo de imersão ($n = 1{,}515$, $\alpha = 60^\circ$):* Quando a luz transita do vidro da lamínula ($n \approx 1{,}52$) para o ar ($n = 1{,}00$), os feixes altamente oblíquos de grande ângulo sofrem reflexão total interna ou refração divergente acentuada para fora da lente frontal da objetiva, perdendo informação de altas frequências espaciais. Ao inserir o óleo de imersão de índice quase idêntico ao do vidro ($n_{\text{óleo}} \approx 1{,}515$), a descontinuidade óptica é eliminada: a luz viaja em linha reta sem reflexão total nem desvio na interface. Abertura numérica resultante: $\text{AN}_{\text{óleo}} = 1{,}515 \times \sin(60^\circ) = 1{,}515 \times \frac{\sqrt{3}}{2} \approx 1{,}515 \times 0{,}8660 \approx 1{,}312$. Limite de resolução de Abbe: $d_{\text{Abbe, óleo}} = \frac{450 \text{ nm}}{2 \times 1{,}312} \approx 171{,}5 \text{ nm} \approx 0{,}17 \, \mu\text{m}$. O poder resolutivo linear é aprimorado em quase $185\%$, transpondo a fronteira dos $200 \text{ nm}$ e viabilizando o diagnóstico morfológico de bactérias diminutas, flagelos e organelas citoplasmáticas."
        ),
        (
            r"Em um periscópio prismático náutico militar de alta tecnologia utilizado na marinha de guerra, os espelhos planos metálicos convencionais são integralmente substituídos por dois prismas de Porro retos de ângulo $45^\circ-90^\circ-45^\circ$ operando sob o princípio de Reflexão Total Interna (TIR, *Total Internal Reflection*). O vidro óptico utilizado possui índice de refração $n_{\text{vidro}} = 1{,}52$ e o periscópio está imerso no ar atmosférico ($n_{\text{ar}} = 1{,}00$). Calcule o ângulo limite crítico de incidência ($\theta_c$) para a interface vidro-ar através da Lei de Snell-Descartes ($\sin\theta_c = n_{\text{ar}}/n_{\text{vidro}}$) e justifique detalhadamente por que a reflexão total em prismas de vidro proporciona refletância luminosa de 100% sem degradação ou perda de feixes, ao passo que espelhos planos convencionais metalizados perdem de 4% a 10% de luz por absorção e sofrem oxidação e dupla reflexão parasita no vidro.",
            [
                r"O ângulo crítico é $\theta_c = \arcsin(1{,}00 / 1{,}52) \approx 41{,}1^\circ$; como os raios incidem na hipotenusa interna sob ângulo de $45^\circ > \theta_c$, ocorre Reflexão Total Interna com coeficiente de refletância eletromagnética de rigorosamente 100%, sem perdas térmicas ôhmicas de absorção que degradam espelhos metálicos prateados.",
                "O ângulo crítico calculado é de 90 graus tornando impossível que a luz sofra qualquer reflexão no vidro.",
                "A reflexão nos prismas perde 50% de energia luminosa por aquecimento radiativo das moléculas de boro.",
                "Os prismas de Porro funcionam invertendo a polarização da luz gerando imagens virtuais em preto e branco.",
                "O ângulo limite depende da intensidade das ondas do mar não obedecendo às equações de Maxwell da óptica."
            ],
            "A",
            r"Dedução da condição de Reflexão Total Interna pela Lei de Snell: Pela Lei de Snell-Descartes da refração: $n_1 \sin\theta_1 = n_2 \sin\theta_2$. Ao transitar de um meio mais refringente ($n_1 = n_{\text{vidro}} = 1{,}52$) para um meio menos refringente ($n_2 = n_{\text{ar}} = 1{,}00$), o raio afasta-se da normal ($\theta_2 > \theta_1$). O ângulo crítico $\theta_c$ ocorre quando o feixe refratado tangencia a interface plana ($\theta_2 = 90^\circ \implies \sin\theta_2 = 1$). Assim: $\sin\theta_c = \frac{n_2}{n_1} = \frac{1{,}00}{1{,}52} \approx 0{,}65789 \implies \theta_c = \arcsin(0{,}65789) \approx 41{,}14^\circ$. Para qualquer ângulo de incidência interno superior ao ângulo crítico ($\theta_i > \theta_c$), não existe solução real para a onda transmitida refratada: toda a energia eletromagnética da onda é refletida de volta para o interior do vidro.",
            r"Geometria do prisma de Porro e vantagens físicas sobre espelhos metálicos: No prisma de ângulo reto isósceles ($45^\circ-90^\circ-45^\circ$), a luz entra perpendicularmente por uma das faces cateto ($\theta_i = 0^\circ$), penetrando sem sofrer desvio de refração. Ao atingir a face hipotenusa interna, a geometria triangular impõe um ângulo de incidência de exatamente $\theta = 45^\circ$. Como $45^\circ > 41{,}14^\circ$ ($\theta > \theta_c$), a condição de Reflexão Total Interna é preenchida com folga angular de quase $4^\circ$. Pela teoria eletromagnética das Equações de Maxwell e coeficientes de Fresnel, a refletância na reflexão total interna é rigorosamente $R = 1{,}000$ ($100{,}0\%$). Em contrapartida, espelhos comuns de segunda superfície (vidro com película traseira de prata ou alumínio) apresentam severas desvantagens operacionais: 1) A camada de metal reflete por oscilação de elétrons livres que dissipam calor ôhmico, absorvendo entre 4% e 12% da luz incidente em cada espelho (em dois espelhos, a perda cumulativa atinge quase 20%); 2) Ocorre uma 'dupla reflexão parasita' indesejável na superfície frontal do vidro; 3) A prata oxida-se com a salinidade marinha e umidade, corroendo a película reflexiva. Os prismas de reflexão total mantêm transmissão integral perpétua de fótons, garantindo luminosidade e contraste cirúrgicos em instrumentos militares."
        ),
        (
            r"O modelo de 'Olho Reduzido' de Gullstrand e a óptica da acomodação visual humana tratam o olho como um sistema óptico convergente esférico centrado de potência refrativa variável. O olho emétrope (visão perfeita em repouso) possui uma convergência basal de aproximadamente $V_{\text{repouso}} \approx +60 \text{ dioptrias}$ focando objetos distantes no infinito sobre a retina situada a $d_{\text{retina}} \approx 16{,}7 \text{ mm}$ ($0{,}0167 \text{ m}$) atrás do centro óptico. Em um paciente diagnosticado com alta Miopia axial, o globo ocular possui um comprimento anteroposterior alongado de $d_{\text{axial}} = 20 \text{ mm}$ ($0{,}020 \text{ m}$), fazendo com que os feixes paralelos de objetos distantes convirjam prematuramente antes da retina quando o cristalino está relaxado. Determine analiticamente a vergência excessiva do olho míope e calcule o tipo e a convergência em dioptrias da lente de contato oftálmica delgada necessária para corrigir esse defeito e permitir a focalização nítida de objetos no infinito na retina.",
            [
                r"O olho relaxado possui vergência necessária de $1/0{,}020 = +50 \text{ dioptrias}$; como o olho míope opera com $+60 \text{ dioptrias}$, há um excesso convergente de $+10 \text{ dioptrias}$; a correção oftalmológica exige uma lente divergente (côncava) de convergência $V_{\text{lente}} = -10 \text{ dioptrias}$ (ou ajustada pela distância vértice).",
                "A correção exige uma lente convergente de $+10 \text{ dioptrias}$ aumentando a convergência do olho para 70.",
                "O paciente deve utilizar espelhos parabólicos de Newton colados na córnea para desviar os feixes.",
                "A miopia axial é corrigida com lentes cilíndricas planas de zero graus que reduzem o brilho do Sol.",
                "O cálculo prova que o paciente não tem miopia mas sim hipermetropia curável com lupas manuais."
            ],
            "A",
            r"Fisiologia óptica da miopia axial e a convergência ocular: O poder refrativo total do olho humano decorre principalmente da curvatura externa da córnea ($\sim +42 \text{ a } +44 \text{ dioptrias}$) somada ao cristalino relaxado ($\sim +16 \text{ a } +18 \text{ dioptrias}$), totalizando $V_{\text{olho}} \approx +60 \text{ dioptrias}$. Para um olho relaxado focalizar feixes paralelos vindos de um objeto no infinito ($p \to \infty \implies 1/p = 0$), a distância focal da imagem deve coincidir exatamente com a posição da retina: $p' = f = d_{\text{axial}}$. Para um globo ocular patologicamente alongado de $d_{\text{axial}} = 20 \text{ mm} = 0{,}020 \text{ m}$, a vergência ideal necessária seria: $V_{\text{ideal}} = \frac{1}{f_{\text{ideal}}} = \frac{1}{0{,}020 \text{ m}} = +50 \text{ dioptrias}$.",
            r"Cálculo da lente corretiva pelo Teorema de Aditividade de Vergências: O sistema óptico do paciente possui uma convergência intrínseca de $V_{\text{olho}} = +60 \text{ dioptrias}$, apresentando um excesso convergente patológico de $\Delta V = V_{\text{olho}} - V_{\text{ideal}} = +60 - (+50) = +10 \text{ dioptrias}$. Os raios de luz sofrem refração excessiva e cruzam-se no vítreo antes de atingir a retina, projetando sobre as células fotorreceptoras (cones e bastonetes) um círculo de confusão borrado. Pelo teorema das lentes delgadas justapostas, a convergência total de duas lentes em contato é a soma algébrica direta de suas vergências: $V_{\text{total}} = V_{\text{lente}} + V_{\text{olho}} = V_{\text{ideal}} \implies V_{\text{lente}} + 60 = 50 \implies V_{\text{lente}} = 50 - 60 = -10 \text{ dioptrias}$. O oftalmologista prescreve uma lente de contato esférica divergente (bicôncava) com potência de $-10 \text{ D}$. Essa lente afasta levemente os feixes luminosos antes de eles penetrarem na córnea, compensando milimetricamente o excesso de refração e empurrando o plano focal de volta para a superfície sensorial da retina."
        ),
        (
            r"Em astrofotografia digital de céu profundo, a relação focal ($f/\#$ ou *f-stop*) de um telescópio óptico é definida como a razão entre a distância focal do sistema ($f$) e o diâmetro da abertura de entrada ($D$): $N = f / D$. A iluminância e a densidade de fluxo de energia luminosa incidente por unidade de área no sensor eletrônico de silício escalam com o inverso do quadrado da relação focal ($E \propto 1 / N^2$). Um astrofotógrafo compara dois telescópios para capturar a tênue radiação da Nebulosa de Órion: o Telescópio A possui abertura $D_A = 200 \text{ mm}$ com razão focal $f/4$ ($f_A = 800 \text{ mm}$); o Telescópio B possui a mesma abertura $D_B = 200 \text{ mm}$ com razão focal $f/8$ ($f_B = 1.600 \text{ mm}$). Se o Telescópio A necessita de um tempo de exposição do obturador de 30 segundos para atingir uma determinada relação sinal-ruído (SNR) na imagem, qual tempo de exposição será exigido pelo Telescópio B para registrar idêntica densidade fotométrica no sensor?",
            [
                r"120 segundos (2 minutos), porque a intensidade luminosa por pixel decai com o quadrado da razão focal ($E \propto 1/N^2$); como a razão focal duplicou de f/4 para f/8 ($8/4 = 2$), a irradiância no plano focal cai por um fator de $2^2 = 4$, exigindo quadruplicar o tempo de exposição ($30 \text{ s} \times 4 = 120 \text{ s}$).",
                "30 segundos porque os dois telescópios possuem rigorosamente a mesma abertura de 200 mm.",
                "60 segundos porque o tempo de exposição cresce de forma linear proporcional com a distância focal.",
                "15 segundos porque telescópios com distâncias focais mais longas capturam fótons mais depressa.",
                "600 segundos porque o vidro de distâncias focais longas bloqueia 90% da luz eletromagnética visível."
            ],
            "A",
            r"Física da formação de imagem estendida e a densidade de fluxo no plano focal: Considere um objeto celeste estendido de raio angular $\theta$ (como uma nebulosa difusa). A área geométrica da imagem formada no plano focal do telescópio é dada por $A_{\text{imagem}} \propto (f \cdot \theta)^2 \propto f^2$. Por outro lado, a potência luminosa total capturada pelo espelho primário e concentrada nessa imagem é proporcional à área de abertura do coletor: $P_{\text{coletada}} \propto D^2$. A iluminância média (potência luminosa por unidade de área do sensor, em $\text{W/m}^2$) no plano focal é a razão entre a potência capturada e a área projetada da imagem: $E = \frac{P_{\text{coletada}}}{A_{\text{imagem}}} \propto \frac{D^2}{f^2} = \left(\frac{D}{f}\right)^2 = \frac{1}{N^2}$, onde $N = f/D$ é o número de abertura (*f-number*). Essa lei fotométrica fundamental demonstra que a intensidade de brilho superficial projetada em cada pixel do sensor depende estritamente da razão focal $N$ e não do diâmetro isolado do telescópio.",
            r"Cálculo comparativo do tempo de exposição equivalente: Para que o sensor CCD/CMOS acumule a mesma densidade superficial de carga eletrônica (mesma contagem de elétrons por pixel gerados por efeito fotoelétrico), a exposição total de energia luminosa por unidade de área deve ser idêntica: $H = E \cdot t = \text{constante} \implies \frac{t}{N^2} = \text{constante} \implies t_B = t_A \cdot \left(\frac{N_B}{N_A}\right)^2$. Inserindo as razões focais dos dois telescópios: $N_A = 4$ e $N_B = 8$. A razão entre os números de abertura é $\frac{N_B}{N_A} = \frac{8}{4} = 2$. Elevando ao quadrado: $\left(\frac{8}{4}\right)^2 = 2^2 = 4$. Portanto: $t_B = 30 \text{ s} \times 4 = 120 \text{ segundos}$ ($2 \text{ minutos}$). Esse resultado fundamenta por que sistemas com razões focais baixas ($f/2$ a $f/4$) são consagrados como telescópios 'rápidos' (*fast optics*), permitindo aos astrofotógrafos registrar estruturas nebulosas tênues com um quarto do tempo de integração requerido por tubos 'lentos' de $f/8$ ou $f/10$."
        ),
        (
            r"Na ótica geométrica das aberrações esféricas presentes em telescópios refletores e lunetas, a aberração esférica longitudinal ($\text{LSA}$) ocorre porque os raios marginais que incidem nas bordas externas de uma superfície esférica sofrem desvio mais acentuado do que os raios paraxiais que incidem próximos ao eixo óptico central, gerando múltiplos planos focais sobrepostos. Para eliminar 100% da aberração esférica em feixes paralelos que chegam de estrelas no infinito, qual perfil cônico tridimensional rigoroso deve ser esculpido e polido na superfície do espelho primário de um telescópio refletor e qual é a propriedade geométrica pura dessa cônica que viabiliza a focalização estigmática perfeita?",
            [
                r"Perfil de um paraboloide de revolução (cônica com excentricidade $e = 1$); pela definição geométrica da parábola, todos os raios paralelos ao eixo de simetria que incidem na curva refletem-se exatamente em direção ao foco único com caminhos ópticos idênticos, extinguindo qualquer aberração esférica.",
                "Perfil perfeitamente plano com espessura variável de cristal de ametista nos cantos.",
                "Perfil hiperbólico de revolução com excentricidade zero para espalhar os feixes em círculos.",
                "Superfície cilíndrica horizontal revestida com camada magnética de ferro líquido rotativo.",
                "Formato esférico simples polido com lixa grossa de quartzo sem qualquer correção parabólica."
            ],
            "A",
            r"Geometria da aberração esférica em superfícies esféricas: Em uma superfície esférica de raio de curvatura $R$, a reta normal em qualquer ponto coincide com o raio que passa pelo centro de curvatura $C$. Pela Lei da Reflexão, um feixe incidente paralelo ao eixo óptico a uma altura de abertura $h$ reflete-se e cruza o eixo a uma distância focal marginal $f(h) = R - \frac{R}{2\cos\theta} \approx \frac{R}{2} - \frac{h^2}{4R} - \dots$. Para raios paraxiais centrais ($h \to 0$), a distância focal é $f_0 = R/2$. Contudo, para raios periféricos de borda ($h \gg 0$), o foco marginal situa-se consideravelmente mais próximo do espelho que o foco paraxial. Essa dispersão de planos focais ao longo do eixo óptico forma uma mancha focal borrada (círculo de menor confusão), degradando a resolução e impedindo a obtenção de imagens pontuais nítidas de astros celestes.",
            r"A solução parabólica estigmática e o Princípio de Fermat: Pelo Princípio de Fermat do tempo mínimo, para que todos os raios paralelos de uma frente de onda plana formem uma imagem perfeitamente pontual (estigma perfeito) sem dispersão de fase, o caminho óptico percorrido desde o plano da frente de onda até a reflexão e desta até o foco comum $F$ deve ser rigorosamente constante para qualquer altura $h$. Pela definição matemática clássica das seções cônicas, uma parábola é o lugar geométrico dos pontos no espaço equidistantes de um ponto fixo (o foco $F$) e de uma reta diretriz plana de referência: $d(P, F) = d(P, \text{diretriz})$. Ao girar essa curva em torno de seu eixo de simetria, gera-se um *Paraboloide de Revolução* ($z = \frac{x^2 + y^2}{4f}$, com excentricidade $e = 1$). Todo raio incidente paralelo ao eixo óptico atinge a superfície parabólica e reflete-se com precisão milimétrica convergindo para o foco geométrico único $F$, com aberração esférica rigorosamente nula. Essa perfeição analítica tornou o espelho parabólico o padrão supremo dos refletores newtonianos e dos maiores radiotelescópios do planeta."
        ),
        (
            r"A profundidade de campo (DoF, *Depth of Field*) em uma câmera fotográfica digital descreve a extensão da zona de nitidez aceitável situada imediatamente à frente e atrás do plano de foco exato. A abertura do diafragma de íris controla o diâmetro da pupila de entrada da lente ($D = f / N$). Mantendo fixos a distância do objeto, a distância focal da lente e o tamanho do círculo de confusão permissível no sensor eletrônico, como a alteração do diafragma de uma abertura grande de $f/2$ para uma abertura fechada de $f/16$ afeta analiticamente o ângulo dos cones de luz incidentes e a profundidade de campo resultante da cena?",
            [
                r"Fechar o diafragma para f/16 reduz o diâmetro físico da abertura e estreita o ângulo dos cones de luz que convergem para o sensor, fazendo com que os círculos de confusão cresçam muito mais devagar fora do plano focal e expandindo consideravelmente a profundidade de campo da cena.",
                "Fechar para f/16 anula a profundidade de campo fazendo com que apenas um micrômetro da imagem fique em foco.",
                "A profundidade de campo independe da abertura do diafragma sendo controlada unicamente pela velocidade do vento.",
                "A abertura f/16 amplia os cones de luz transformando todos os objetos de fundo em manchas fluorescentes.",
                "O diafragma em f/16 impede a passagem de cores quentes permitindo apenas a captura de luz ultravioleta."
            ],
            "A",
            r"Geometria dos cones luminosos e o Círculo de Confusão: Quando uma lente objetiva foca perfeitamente um ponto objeto situado à distância $p$, o feixe de luz que emerge da pupila de saída forma um cone convergente cujo vértice atinge exatamente o plano do sensor eletrônico na distância $p'$. Pontos situados ligeiramente mais próximos ($p_1 < p$) ou mais distantes ($p_2 > p$) convergem para vértices fora do plano do sensor (antes ou depois dele). Ao interceptarem o sensor bidimensional, esses cones truncados projetam pequenas manchas circulares luminosas denominadas *Círculos de Confusão* ($c$). Desde que o diâmetro dessa mancha seja inferior ao tamanho do pixel do sensor ou ao poder de resolução do olho humano na cópia impressa ($c \le c_{\text{máx}}$), o ponto é percebido pelo cérebro como perfeitamente nítido.",
            r"Dedução da dependência com a abertura relativa: A abertura angular do cone de luz é proporcional ao diâmetro de abertura da lente: $D = f / N$. Para uma grande abertura de diafragma ($N = 2 \implies f/2$), o diâmetro $D$ é grande e os cones de luz convergem com ângulos extremamente obtusos e íngremes. Qualquer pequeno deslocamento espacial em relação ao plano de foco faz o diâmetro do cone expandir-se rapidamente, ultrapassando o limite $c_{\text{máx}}$ em pouquíssimos milímetros de tolerância (profundidade de campo extremamente rasa, ideal para isolar retratos com fundo desfocado *bokeh*). Ao fechar o diafragma para um valor numérico alto ($N = 16 \implies f/16$), o diâmetro da abertura é reduzido em oito vezes ($D_{16} = D_2 / 8$). Os cones de luz tornam-se extremamente estreitos, finos e pontiagudos. A taxa de expansão geométrica da mancha fora do plano focal torna-se minúscula: o feixe viaja longas distâncias antes que o círculo de confusão atinja o limiar de desfoque. A profundidade de campo cresce proporcionalmente ao número de abertura ($DoF \propto N$), permitindo que em fotos de paisagens e arquitetura todos os planos — desde as flores no primeiro plano até as montanhas no horizonte infinito — permaneçam simultaneamente nítidos."
        ),
        (
            r"Em um microscópio composto de pesquisa avançada, utiliza-se a técnica de 'Microscopia de Contraste de Fase', inventada pelo físico holandês Frits Zernike em 1934 (pela qual recebeu o Prêmio Nobel de Física em 1953). Espécimes biológicos vivos incolores (como amebas, bactérias e células humanas em cultura) são essencialmente 'objetos de fase': são quase 100% transparentes e praticamente não absorvem luz visível (não alteram a amplitude da onda), introduzindo apenas pequenas defasagens angulares ópticas microscópicas na onda luminosa ($\Delta \phi \approx \frac{2\pi}{\lambda} (n_{\text{célula}} - n_{\text{água}}) t \ll 1 \text{ rad}$). Como o anel de fase e a placa de defasagem de quarto de onda ($\pi/2$ ou $90^\circ$) do microscópio de Zernike transformam essas defasagens invisíveis de fase em variações mensuráveis de intensidade luminosa e brilho visíveis aos olhos do pesquisador?",
            [
                r"A placa de fase introduz uma defasagem artificial de um quarto de onda ($\pi/2$) entre a luz direta não difratada e a luz difratada pela célula; essa alteração converte a defasagem pura em interferência quântica construtiva e destrutiva de amplitudes, gerando contraste de claro e escuro correspondente à densidade das organelas celulares sem necessidade de corantes tóxicos.",
                "O microscópio aquece as células a 500 graus fazendo o citoplasma entrar em combustão incandescente colorida.",
                "A técnica utiliza raios gama de alta energia que tingem o núcleo da célula com pigmentos fluorescentes.",
                "A placa de Zernike bloqueia a refração da água congelando as células vivas em cristais de gelo rígidos.",
                "O contraste é gerado por algoritmos de inteligência artificial sem qualquer alteração óptica real na luz."
            ],
            "A",
            r"A física dos objetos de fase biológicos: Células vivas em meio aquoso são transparentes porque o índice de refração do citoplasma ($n_{\text{cito}} \approx 1{,}35 \text{ a } 1{,}38$) é muito próximo ao da água líquida ($n_{\text{água}} \approx 1{,}33$). Quando a luz atravessa a célula, sua amplitude não sofre atenuação apreciável ($A \approx A_0$), mas a onda que passa pelo núcleo ou membrana sofre um ligeiro atraso temporal de fase em relação à onda que viaja pela água ao redor: $E(x) = A_0 e^{i \phi(x)}$. Como o atraso de fase é muito pequeno ($\phi \ll 1$), expandindo em série de Taylor: $E(x) \approx A_0 [1 + i \phi(x)]$. O primeiro termo ($A_0$) representa a onda direta transmitida sem difração (ordem zero), e o segundo termo imaginário ($i A_0 \phi$) representa a onda de luz espalhada/difratada pela estrutura celular, que se encontra naturalmente em quadratura de fase de $90^\circ$ ($i = e^{i\pi/2}$). Como os detectores ópticos e a retina humana medem apenas a intensidade média da onda ($I = |E|^2 = E \cdot E^*$), a intensidade resultante é $I \approx A_0^2 [1^2 + \phi^2] \approx A_0^2$ (pois $\phi^2 \approx 0$). O olho enxerga apenas um fundo uniformemente iluminado, sem nenhum contraste de imagem.",
            r"A genial solução de Zernike com a placa de atraso de fase: Frits Zernike concebeu uma intervenção óptica magistral no plano focal traseiro da objetiva microscópica. Um anel anular condensa a iluminação direta em um feixe tubular. No plano focal traseiro, instala-se uma lâmina com um anel de vidro de espessura controlada (*placa de fase*) que intercepta com precisão exclusiva a luz direta não difratada de ordem zero. Essa placa atrasa (ou adianta) a fase da luz direta em exatamente mais um quarto de onda ($\Delta \theta = +\pi/2$ radianos, ou seja, multiplicando por $+i$). Ao sofrer essa defasagem, a onda direta passa a ser representada por $i A_0$. No plano da imagem final, a onda direta modificada e a onda difratada interferem: $E_{\text{total}} = i A_0 + i A_0 \phi(x) = i A_0 [1 + \phi(x)]$. Calculando a intensidade de brilho resultante medida pelo olho humano: $I(x) = |E_{\text{total}}|^2 = A_0^2 [1 + \phi(x)]^2 \approx A_0^2 [1 + 2\phi(x)]$. A intensidade de luz agora varia linearmente com a defasagem de fase $\phi(x)$ da estrutura biológica. Regiões com maior índice de refração ou maior espessura (como cromossomos em mitose, membranas e vacúolos) geram interferência destrutiva ou construtiva acentuada, surgindo na ocular como relevos contrastados em preto e branco sobre um fundo cinza neutro, permitindo o estudo dinâmico da fisiologia celular de bactérias e células vivas sem o emprego de corantes químicos letais."
        ),
        (
            r"O telescópio espacial James Webb (JWST) orbita o segundo Ponto de Lagrange Sol-Terra ($L_2$, a 1,5 milhão de km da Terra) e opera na faixa espectral do infravermelho próximo e médio ($\lambda \sim 0{,}6 \, \mu\text{m} \text{ a } 28 \, \mu\text{m}$) para perscrutar as primeiras galáxias formadas após o Big Bang. O instrumento possui um espelho primário segmentado composto por 18 espelhos hexagonais de berílio revestidos por uma camada microscópica de ouro puro com apenas 100 nanômetros de espessura. Por que os engenheiros da NASA e ESA selecionaram especificamente o berílio como material estrutural e o ouro metálico como revestimento reflexivo em vez de utilizarem o tradicional vidro borossilicato com película de alumínio ou prata?",
            [
                r"O berílio possui altíssima rigidez mecânica e expansão térmica quase nula em temperaturas criogênicas extremas (cerca de 40 Kelvin no espaço profundo), e o ouro possui a maior refletância eletromagnética de todo o espectro na faixa do infravermelho (acima de 98% a 99%), onde o alumínio e o vidro perdem eficiência.",
                "O ouro foi selecionado exclusivamente para aumentar o valor monetário de venda da nave após a missão espacial.",
                "O berílio é um metal magnético que atrai fótons de matéria escura em direção aos computadores de bordo.",
                "O vidro borossilicato derrete no frio do vácuo espacial transformando-se em gás hélio espontâneo.",
                "O revestimento de ouro serve para refletir raios laser emitidos por civilizações de exoplanetas vizinhos."
            ],
            "A",
            r"Propriedades termomecânicas criogênicas do berílio: O JWST opera protegido por um escudo térmico de cinco camadas de Kapton do tamanho de uma quadra de tênis que bloqueia a radiação solar e da Terra, mantendo os instrumentos científicos resfriados passivamente a temperaturas criogênicas extremas de aproximadamente $40 \text{ K}$ (cerca de $-233^\circ\text{C}$). O vidro óptico comum ou o alumínio convencional sofreriam deformações mecânicas desiguais imprevisíveis e trincas catastróficas ao transitar da temperatura ambiente de lançamento ($+20^\circ\text{C}$) para o frio profundo de $40 \text{ K}$. O elemento berílio ($\text{Be}$, número atômico 4) é um metal alcalinoterroso de densidade extraordinariamente baixa ($\rho \approx 1{,}85 \text{ g/cm}^3$) combinado a um altíssimo módulo de elasticidade de Young ($\sim 287 \text{ GPa}$) e calor específico elevado. Sob temperaturas abaixo de $100 \text{ K}$, o coeficiente de expansão térmica linear do berílio aproxima-se assintoticamente de zero ($\alpha \to 0$): os espelhos hexagonais mantêm sua figura óptica parabólica milimetricamente inalterada com tolerâncias inferiores a frações de nanômetro.",
            r"Refletância eletromagnética do ouro no infravermelho e o desvio para o vermelho cosmológico: A principal missão científica do JWST é detectar a luz das primeiras estrelas e protogaláxias que se acenderam no Universo primordial (cerca de 200 a 400 milhões de anos após o Big Bang). Devido à expansão métrica do tecido do espaço-tempo ao longo de mais de 13 bilhões de anos cósmicos, a radiação ultravioleta e visível emitida por essas galáxias sofreu um monumental Desvio para o Vermelho Cosmológico (*Redshift* $z \approx 10 \text{ a } 20$), sendo esticada para comprimentos de onda da faixa do infravermelho médio ($\lambda \sim 1 \text{ a } 28 \, \mu\text{m}$). Na física da óptica dos metais regida pelo modelo de Drude-Lorentz dos elétrons de condução livres, o alumínio é excelente no visível e ultravioleta, mas sua refletância cai no infravermelho. A prata reflete bem, mas oxida-se e degrada na presença de traços atmosféricos. O ouro metálico ($\text{Au}$), por outro lado, possui uma estrutura eletrônica de orbitais com frequência de plasma no visível que proporciona refletância reflexiva insuperável de mais de $98{,}5\%$ a $99{,}2\%$ em todo o espectro infravermelho entre $0{,}8 \, \mu\text{m}$ e $30 \, \mu\text{m}$, garantindo a captação dos fótons mais débeis e ancestrais da história do Cosmos."
        ),
        (
            r"Em radiometria e termografia óptica médica, as câmeras térmicas infravermelhas de ondas longas (LWIR, *Long-Wave Infrared*, operando na faixa de $\lambda \sim 8 \, \mu\text{m} \text{ a } 14 \, \mu\text{m}$) produzem imagens térmicas diagnósticas sem iluminação visível externa, captando a radiação eletromagnética emitida naturalmente pelo corpo humano ($T \approx 36{,}5^\circ\text{C} \approx 309{,}65 \text{ K}$). Pela Lei do Deslocamento de Wien ($\lambda_{\text{pico}} \cdot T = b$, onde $b \approx 2{,}898 \times 10^{-3} \text{ m}\cdot\text{K}$) e pela Lei de Stefan-Boltzmann ($R = \epsilon \sigma T^4$), calcule analiticamente o comprimento de onda de pico da emissão térmica de uma pessoa e explique por que as lentes de câmeras termográficas comuns não podem ser fabricadas com vidro óptico de silício convencional, exigindo elementos transparentes exóticos como o metalóide Germânio puro ($n_{\text{Ge}} \approx 4{,}0$).",
            [
                r"O comprimento de onda de pico calculado pela Lei de Wien é $\lambda_{\text{pico}} \approx \frac{2{,}898 \times 10^{-3} \text{ m}\cdot\text{K}}{310 \text{ K}} \approx 9{,}35 \, \mu\text{m}$; o vidro de sílica comum é completamente opaco na faixa de 8 a 14 micrômetros devido à absorção por ressonância vibracional da ligação silício-oxigênio, ao passo que o germânio monocristalino é altamente transparente a essa radiação térmica.",
                "O pico de emissão do corpo humano é na faixa de raios X exigindo lentes de chumbo para evitar radiação.",
                "A lei de Wien indica que o corpo humano não emite radiação eletromagnética operando por calor cinético puro.",
                "O germânio é utilizado porque esfria a luz a zero absoluto para que o sensor digital não derreta.",
                "As lentes de vidro comum quebram na presença de feixes infravermelhos por choque térmico piezoelétrico."
            ],
            "A",
            r"Aplicação analítica da Lei do Deslocamento de Wien ao corpo humano: Todo corpo material mantido a uma temperatura absoluta $T$ acima do zero absoluto emite radiação eletromagnética contínua segundo a Lei de Planck de corpo negro. A Lei de Wien determina o comprimento de onda no qual a densidade espectral de emissão atinge o seu valor máximo: $\lambda_{\text{pico}} = \frac{b}{T}$, com a constante empírica de Wien $b \approx 2{,}89777 \times 10^{-3} \text{ m}\cdot\text{K}$. Para uma pessoa saudável com temperatura média da pele de $T \approx 36{,}5^\circ\text{C} = 309{,}65 \text{ K} \approx 310 \text{ K}$: $\lambda_{\text{pico}} = \frac{2{,}898 \times 10^{-3} \text{ m}\cdot\text{K}}{310 \text{ K}} \approx 9{,}348 \times 10^{-6} \text{ m} \approx 9{,}35 \, \mu\text{m}$. Essa emissão situa-se profundamente instalada na janela espectral do infravermelho termal de ondas longas (LWIR, $8 \text{ a } 14 \, \mu\text{m}$), invisível para os olhos humanos, mas portando um fluxo radiativo contínuo dado por Stefan-Boltzmann de $R \approx 0{,}98 \times (5{,}67 \times 10^{-8}) \times (310)^4 \approx 513 \text{ W/m}^2$.",
            r"Física do estado sólido e a opacidade do vidro de silício versus a transparência do germânio: O vidro óptico padrão de laboratório (vidro crown ou borossilicato) é uma rede vítrea amorfa de dióxido de silício ($\text{SiO}_2$). Na faixa do infravermelho médio e longo ($\lambda > 3{,}5 \, \mu\text{m}$), a energia dos fótons incidentes coincide com as frequências naturais de vibração molecular quântica das ligações covalentes $\text{Si}-\text{O}$ na rede cristalina (ressonâncias fônicas ópticas). O vidro absorve integralmente toda a radiação na faixa de $9 \, \mu\text{m}$ em uma camada superficial microscópica de poucos micrômetros de profundidade, comportando-se como uma barreira 100% opaca e preta para o calor radiante humano. Para projetar uma lente de câmera térmica, os físicos recorrem ao Germânio semicondutor ($\text{Ge}$), um elemento de número atômico 32 com estrutura cristalina tipo diamante. Por ter átomos muito mais pesados que o silício e ligações mais fracas, as frequências de ressonância fônica da rede cristalina do germânio ocorrem em comprimentos de onda muito mais longos ($\lambda > 30 \, \mu\text{m}$). Como o *bandgap* eletrônico do germânio é estreito ($E_g \approx 0{,}66 \text{ eV}$), ele absorve fótons de alta energia da luz visível (parecendo aos nossos olhos como um metal cinza escuro brilhante e opaco), mas exibe transparência cristalina quase perfeita de mais de 95% para os fótons térmicos humanos de baixa energia entre $8 \, \mu\text{m}$ e $14 \, \mu\text{m}$. Combinado ao seu extraordinário índice de refração de $n \approx 4{,}0$, lentes finas de germânio conseguem convergir a radiação térmica com curvaturas suaves, permitindo mapear inflamações vasculares, febres e termografia clínica com precisão de frações de centésimo de grau Celsius."
        ),
        (
            r"O fenômeno da 'Aberração Cromática Lateral' (ou transversal) em sistemas de lentes refratoras compostas difere da aberração cromática longitudinal por gerar variações cromáticas no tamanho aparente da imagem em vez de dispersão linear de foco ao longo do eixo. Pela teoria da óptica de dispersão de vidros formulada por Ernst Abbe, o Número de Abbe ($V_d$) quantifica a dispersão cromática relativa de um material através da razão: $V_d = \frac{n_d - 1}{n_F - n_C}$, onde $n_d$, $n_F$ e $n_C$ representam os índices de refração nas linhas espectrais do hélio/sódio ($587{,}6 \text{ nm}$), do hidrogênio azul ($486{,}1 \text{ nm}$) e do hidrogênio vermelho ($656{,}3 \text{ nm}$). Para eliminar a aberração cromática primária em uma luneta astronômica, os projetistas combinam duas lentes coladas em um 'Dublete Acromático': uma lente convergente de vidro crown (alta dispersão, $V_1$) e uma lente divergente de vidro flint (baixa dispersão, $V_2$). Sob a condição analítica de acromatismo de Fraunhofer ($\frac{1}{f_1 V_1} + \frac{1}{f_2 V_2} = 0$), determine a relação matemática estrita entre as distâncias focais das duas lentes ($f_1$ e $f_2$) e explique por que a lente divergente de flint precisa ter uma distância focal mais longa em módulo que a lente convergente de crown.",
            [
                r"A relação matemática é $\frac{f_2}{f_1} = -\frac{V_2}{V_1}$; como o vidro flint possui dispersão cromática muito mais forte (menor número de Abbe, $V_2 < V_1$), sua distância focal precisa ser maior em módulo ($|f_2| > f_1$), permitindo anular a dispersão das cores azul e vermelha e mantendo a convergência líquida positiva ($f_{\text{total}} > 0$).",
                "As duas lentes devem ter distâncias focais idênticas em sinal e módulo para cancelar o campo elétrico.",
                "A relação exige que a lente convergente tenha distância focal negativa violando a geometria óptica.",
                "O dublete acromático só funciona se as duas lentes forem fabricadas com o mesmo tipo de vidro crown.",
                "A condição de Fraunhofer proíbe o uso de vidro flint em lunetas por gerar aberrações térmicas magnéticas."
            ],
            "A",
            r"Dedução da condição analítica de acromatismo de Fraunhofer: Considere duas lentes delgadas justapostas de distâncias focais $f_1$ e $f_2$. A distância focal combinada equivalente do dublete é dada por: $\frac{1}{f_{\text{total}}} = \frac{1}{f_1} + \frac{1}{f_2}$. Pela fórmula dos fabricantes de lentes, para cada lente individual: $\frac{1}{f_i} = (n_i - 1) K_i$, onde $K_i = \left(\frac{1}{R_{i1}} - \frac{1}{R_{i2}}\right)$ é a constante geométrica de curvatura. A variação da potência focal entre os comprimentos de onda extremos vermelho ($C$) e azul ($F$) é: $\Delta \left(\frac{1}{f_i}\right) = (n_{iF} - n_{iC}) K_i = \frac{n_{iF} - n_{iC}}{n_{id} - 1} \frac{1}{f_i} = \frac{1}{V_i f_i}$, onde $V_i = \frac{n_{id} - 1}{n_{iF} - n_{iC}}$ é a definição clássica do Número de Abbe do material.",
            r"Resolução do dublete e a preservação do poder convergente total: Para que o sistema óptico seja acromático primário (foco idêntico para a luz vermelha e azul, $\Delta (1/f_{\text{total}}) = 0$), a soma das variações cromáticas deve se anular rigorosamente: $\Delta \left(\frac{1}{f_{\text{total}}}\right) = \Delta \left(\frac{1}{f_1}\right) + \Delta \left(\frac{1}{f_2}\right) = 0 \implies \frac{1}{f_1 V_1} + \frac{1}{f_2 V_2} = 0$. Isolando a razão entre as distâncias focais: $\frac{1}{f_2 V_2} = -\frac{1}{f_1 V_1} \implies \frac{f_2}{f_1} = -\frac{V_2}{V_1}$. Essa equação impõe dois requisitos físicos e de engenharia cruciais: 1) O sinal negativo exige que uma das lentes seja obrigatoriamente convergente ($f_1 > 0$) e a outra seja divergente ($f_2 < 0$); 2) Como a luneta astronômica tem a finalidade precípua de convergir os feixes estelares para formar uma imagem real focalizada no interior do tubo, a potência combinada deve ser forçosamente convergente: $\frac{1}{f_{\text{total}}} = \frac{1}{f_1} + \frac{1}{f_2} > 0 \implies \frac{1}{f_1} > -\frac{1}{f_2} \implies |f_2| > f_1$. Para satisfazer $|f_2| > f_1$, a equação de Fraunhofer impõe que $\frac{V_1}{V_2} = \frac{|f_2|}{f_1} > 1 \implies V_1 > V_2$. Assim, a lente convergente precisa ser feita de um material de baixa dispersão (vidro crown, com número de Abbe alto, ex: $V_1 \approx 60$), enquanto a lente divergente é feita de vidro de alta dispersão cromática (vidro flint com chumbo, com número de Abbe baixo, ex: $V_2 \approx 36$). A lente divergente fina de flint compensa integralmente a dispersão cromática da lente grossa de crown sem destruir o seu poder convergente primário, criando o salto tecnológico que transformou as lunetas no século XVIII em instrumentos científicos de altíssima fidelidade cromática."
        ),
        (
            r"O Telescópio Espacial Hubble (HST), lançado em 1990 com um espelho primário de $D = 2{,}4 \text{ metros}$ e distância focal de $f = 57{,}6 \text{ metros}$ (sistema Ritchey-Chrétien de relação focal $f/24$), sofreu um dos erros de metrologia óptica industrial mais famosos da história da ciência moderna: durante o polimento na fábrica da Perkin-Elmer, o instrumento medidor de teste reflexivo nulo (*reflective null corrector*) foi montado com uma arruela de espaçamento deslocada por meros 1,3 milímetro. Esse erro induziu o polimento do espelho com uma imperfeição de aberração esférica na qual a borda do espelho primário ficou cerca de 2 micrômetros ($2 \, \mu\text{m}$, menos de um trigésimo da espessura de um fio de cabelo) mais plana do que a hipérbole prescrita. Como a aberração esférica resultante degradou a Fração de Energia Encirculada no disco central de Airy de 70% para apenas 15%, e qual foi a solução óptica engenhosa instalada pelos astronautas da missão de serviço STS-61 em 1993 através do módulo COSTAR (*Corrective Optics Space Telescope Axial Replacement*)?",
            [
                r"A imperfeição de 2 micrômetros dispersava 85% dos fótons em um halo borrado em torno do núcleo estelar; o COSTAR inseriu pares de espelhos corretivos microscópicos móveis posicionados exatamente na trajetória da luz que possuíam aberração esférica de magnitude idêntica mas sinal oposto, cancelando perfeitamente o erro e restaurando a resolução difração-limitada prevista.",
                "Os astronautas poliram o espelho de 2,4 metros manualmente no espaço utilizando lixas de diamante e graxa de vácuo.",
                "A NASA instalou um filtro de vidro de óculos gigantesco de 3 metros na entrada externa frontal do tubo.",
                "O erro foi corrigido girando o telescópio de costas para o Sol e usando a reflexão traseira do berílio.",
                "A agência espacial desativou os espelhos e substituiu o Hubble por uma luneta de Galileu automatizada."
            ],
            "A",
            r"A física do erro de conformação óptica e a perda de energia encirculada: O sistema óptico Ritchey-Chrétien do Hubble utiliza um espelho primário hiperbólico côncavo e um espelho secundário hiperbólico convexo para eliminar tanto a aberração esférica quanto o coma em um campo visual amplo. Devido ao deslocamento micrométrico de 1,3 mm em uma haste medidora a laser no teste nulo de laboratório em terra, o polimento computadorizado removeu vidro em excesso nas bordas do espelho de 2,4 metros, gerando uma aberração esférica longitudinal de amplitude de frente de onda de aproximadamente $\Delta W \approx 0{,}5 \lambda$ em $\lambda = 633 \text{ nm}$ (uma aberração de quase meia onda, onde a tolerância teórica exigia menos de $\lambda/20$). Em vez de concentrar mais de $70\%$ a $80\%$ da energia luminosa de uma estrela pontual dentro do núcleo central nítido do Disco de Airy de diâmetro angular $\theta \approx 0{,}05''$, a interferência desestruturada espalhou cerca de $85\%$ de todos os fótons incidentes em um halo difuso estendido de mais de $1''$ de arco de raio. Embora o núcleo ainda mantivesse resolução fina, a perda dramática de contraste e brilho tornou inviável detectar galáxias distantes ou discernir estrelas em aglomerados densos.",
            r"A genial arquitetura corretiva do módulo COSTAR: Como seria tecnicamente impraticável e perigoso trazer o espelho primário monolítico de 2,4 metros de volta à Terra para repolimento, a equipe de cientistas e engenheiros da NASA projetou o módulo COSTAR (*Corrective Optics Space Telescope Axial Replacement*). O módulo foi inserido no compartimento de instrumentos traseiro do Hubble pelos astronautas da missão espacial STS-61 a bordo do ônibus espacial Endeavour em dezembro de 1993. O COSTAR operava abrindo braços mecânicos robóticos de alta precisão que posicionavam pequenos espelhos refletores (do tamanho de moedas de dez centavos) imediatamente à frente das fendas de entrada dos instrumentos científicos focais originais (a Câmera de Objetos Tênues FOC e os Espectrógrafos GHRS e FOS). Esses minúsculos espelhos intermediários foram meticulosamente esculpidos e polidos com uma aberração esférica geométrica de curvatura matematicamente idêntica à do primário, porém com sinal estritamente inverso ($\Delta W_{\text{corretor}} = -\Delta W_{\text{primário}}$). Ao sofrer a reflexão corretiva no contra-espelho, a frente de onda luminosa distorcida teve suas fases espaciais perfeitamente recompostas e retificadas: a aberração esférica líquida do sistema foi reduzida a zero absoluto. O Hubble alcançou sua performance óptica difração-limitada original com energia encirculada superior a $75\%$, inaugurando a era de ouro da astrofísica observacional que redefiniu a idade do Universo e confirmou a existência de buracos negros supermassivos."
        ),
        (
            r"O Microscópio Eletrônico de Transmissão (TEM) supera o limite físico intransponível da difração da luz visível na microscopia óptica (limite de Abbe de $\sim 200 \text{ nm}$) ao substituir feixes de fótons luminosos por feixes de elétrons acelerados por altíssimas tensões elétricas sob vácuo estrito. Pela hipótese ondulatória quântica de Louis de Broglie (Prêmio Nobel de 1929), o comprimento de onda associado a qualquer partícula de massa de repouso $m_0$ e velocidade relativística $v$ é: $\lambda = \frac{h}{p} = \frac{h}{\gamma m_0 v}$. Em um TEM com tensão de aceleração eletrostática de $V = 100 \text{ kV}$ ($100.000 \text{ volts}$), os elétrons atingem velocidades relativísticas ($v \approx 0{,}55 c$). Pela equação quântico-relativística: $\lambda = \frac{h}{\sqrt{2 m_0 e V \left(1 + \frac{e V}{2 m_0 c^2}\right)}}$, deduza a ordem de grandeza do comprimento de onda de Broglie desses elétrons (em picômetros, $1 \text{ pm} = 10^{-12} \text{ m}$) e explique por que esse salto quântico permite ampliações atômicas de mais de 1.000.000 de vezes em estruturas celulares e redes cristalinas.",
            [
                r"O comprimento de onda de Broglie resultante é de aproximadamente $\lambda \approx 3{,}7 \text{ picômetros}$ ($0{,}0037 \text{ nm}$), valor mais de 100.000 vezes menor que o comprimento de onda da luz visível ($~500 \text{ nm}$); essa diminuição infinitesimal do comprimento de onda reduz o limite de difração para a escala subatômica, permitindo resolver átomos individuais em biomoléculas.",
                "O comprimento de onda de Broglie é de dez centímetros gerando ampliações com imagens do tamanho de salas.",
                "Os elétrons transformam-se em fótons ultravioleta de baixa frequência que iluminam a amostra sem lentes.",
                "A ampliação atômica decorre da atração gravitacional dos elétrons sobre o vidro das lentes ópticas.",
                "A fórmula de Louis de Broglie só funciona para nêutrons térmicos sendo inaplicável a microscópios eletrônicos."
            ],
            "A",
            r"Fundamentos da dualidade onda-partícula de De Broglie e correção relativística: Em 1924, Louis de Broglie postulou que toda partícula material em movimento manifesta propriedades corpusculares e ondulatórias simultâneas, com comprimento de onda quântico associado dado pelo quociente entre a constante de Planck ($h \approx 6{,}626 \times 10^{-34} \text{ J}\cdot\text{s}$) e o momento linear da partícula ($p$): $\lambda = h/p$. Em um Microscópio Eletrônico de Transmissão (TEM), elétrons emitidos por um filamento aquecido de tungstênio ou cristal de hexaboreto de lantânio ($\text{LaB}_6$) são acelerados por uma diferença de potencial elétrico monumental de $V = 100.000 \text{ V}$. A energia cinética adquirida pelos elétrons ($E_k = e V = 100 \text{ keV}$) representa cerca de $20\%$ da sua energia de repouso ($m_0 c^2 \approx 511 \text{ keV}$), tornando mandatória a incorporação da Teoria da Relatividade Restrita de Einstein: $E^2 = p^2 c^2 + m_0^2 c^4$. Relacionando o momento à diferença de potencial de aceleração: $p = \sqrt{2 m_0 e V \left(1 + \frac{e V}{2 m_0 c^2}\right)}$.",
            r"Cálculo numérico do comprimento de onda eletrônico e o salto na resolução: Inserindo as constantes fundamentais da mecânica quântica: Constante de Planck: $h = 6{,}626 \times 10^{-34} \text{ J}\cdot\text{s}$; massa de repouso do elétron: $m_0 = 9{,}109 \times 10^{-31} \text{ kg}$; carga elementar: $e = 1{,}602 \times 10^{-19} \text{ C}$; potencial: $V = 10^5 \text{ V}$; fator relativístico de correção: $1 + \frac{e V}{2 m_0 c^2} = 1 + \frac{100 \text{ keV}}{1.022 \text{ keV}} \approx 1{,}0978$. Multiplicando os termos do denominador: $2 m_0 e V \approx 2 \times (9{,}109 \times 10^{-31}) \times (1{,}602 \times 10^{-19}) \times 10^5 \approx 2{,}9185 \times 10^{-43} \text{ kg}^2\cdot\text{m}^2/\text{s}^2$. Multiplicando pelo termo relativístico: $(2{,}9185 \times 10^{-43}) \times 1{,}0978 \approx 3{,}204 \times 10^{-43}$. Extraindo a raiz quadrada para obter o momento $p$: $p = \sqrt{3{,}204 \times 10^{-43}} \approx 1{,}790 \times 10^{-22} \text{ kg}\cdot\text{m/s}$. Calculando o comprimento de onda quântico de De Broglie: $\lambda = \frac{6{,}626 \times 10^{-34}}{1{,}790 \times 10^{-22}} \approx 3{,}70 \times 10^{-12} \text{ m} = 3{,}70 \text{ pm} = 0{,}0037 \text{ nm}$. Enquanto um fóton de luz azul-esverdeada possui $\lambda_{\text{luz}} \approx 500 \text{ nm}$, o feixe de elétrons acelerados a $100 \text{ kV}$ possui um comprimento de onda mais de 135.000 vezes menor. Pela equação de difração de Abbe ($d \propto \lambda$), esse valor extraordinariamente minúsculo esmaga o limite clássico de difração: lentes magnéticas solenóides focam os elétrons permitindo ampliações diretas de mais de $1.000.000\times$, revelando a estrutura terciária de proteínas virais, duplas fitas de DNA e colunas de átomos individuais de silício em semicondutores com resolução atômica de frações de angstrom."
        ),
        (
            r"A técnica de Interferometria Óptica Estelar de Michelson e o Very Large Telescope Interferometer (VLTI, no deserto do Atacama, Chile) combinam coerentemente feixes luminosos capturados por quatro telescópios de $8{,}2 \text{ metros}$ separados por uma linha de base física máxima de $B = 130 \text{ metros}$. Pelo Teorema de Van Cittert-Zernike e a teoria de síntese de abertura interferométrica, a resolução angular teórica do conjunto não é ditada pelo diâmetro isolado de cada espelho individual ($D$), mas sim pela separação máxima da linha de base ($B$): $\theta_{\text{res}} \approx \frac{\lambda}{B}$. Calcule a resolução angular do VLTI operando no infravermelho próximo ($\lambda = 2{,}2 \, \mu\text{m} = 2{,}2 \times 10^{-6} \text{ m}$) e determine se esse interferômetro possui poder de resolução suficiente para medir o diâmetro angular aparente da supergigante vermelha Betelgeuse ($\theta_{\text{Betelgeuse}} \approx 45 \text{ milissegundos de arco} = 0{,}045''$).",
            [
                r"A resolução angular teórica do VLTI é $\theta_{\text{res}} \approx \frac{2{,}2 \times 10^{-6}}{130} \approx 1{,}69 \times 10^{-8} \text{ rad} \approx 0{,}0035''$ ($3{,}5 \text{ milissegundos de arco}$); como $3{,}5 \text{ mas} \ll 45 \text{ mas}$, o instrumento resolve perfeitamente a superfície de Betelgeuse, permitindo mapear células de convecção gigantes e manchas térmicas em sua fotosfera.",
                "A resolução do VLTI é de dez graus sendo incapaz de distinguir qualquer estrela da Via Láctea.",
                "O interferômetro requer que todos os quatro telescópios colidam fisicamente para formar uma única imagem.",
                "A síntese de abertura só funciona com ondas sonoras no ar sendo inoperante para radiação eletromagnética.",
                "A resolução angular calculada é de zero segundos de arco violando o princípio da incerteza de Heisenberg."
            ],
            "A",
            r"Fundamentos físicos da síntese de abertura interferométrica: Construir um espelho óptico monolítico contínuo de 130 metros de diâmetro é tecnicamente impossível pela engenharia estrutural moderna devido ao peso mecânico, deformações gravitacionais e custo bilionário. A interferometria de Michelson resolve essa barreira capturando as frentes de onda em estações de telescópios distintas separadas por uma distância vetorial de linha de base $\vec{B}$. A luz coletada é conduzida por túneis subterrâneos a vácuo com espelhos móveis de linhas de retardo óptico milimétricas piezoelétricas que igualam o caminho óptico percorrido pelos feixes com precisão de frações de comprimento de onda ($\Delta L \ll \lambda$). No laboratório central de recombinação, os feixes sofrem interferência mútua gerando um padrão de franjas de interferência espacial com contraste de visibilidade $V = \frac{I_{\text{máx}} - I_{\text{mín}}}{I_{\text{máx}} + I_{\text{mín}}}$.",
            r"Cálculo numérico da resolução angular e a medição de Betelgeuse: Pelo Teorema de Van Cittert-Zernike da óptica estatística, a função de visibilidade das franjas espaciais de interferência é a transformada de Fourier da distribuição de brilho bidimensional da fonte estelar. A frequência espacial angular amostrada é $u = B / \lambda$. O limiar analítico de resolução angular de duas cristas de difração adjacentes é dado por: $\theta_{\text{res}} \approx \frac{\lambda}{B}$. Inserindo os dados: $\lambda = 2{,}2 \times 10^{-6} \text{ m}$ e $B = 130 \text{ m}$. Temos: $\theta_{\text{res}} = \frac{2{,}2 \times 10^{-6}}{130} \approx 1{,}6923 \times 10^{-8} \text{ radianos}$. Convertendo para milissegundos de arco (onde $1 \text{ rad} \approx 206.264{,}8'' \implies 1 \text{ rad} \approx 206.264.800 \text{ mas}$): $\theta_{\text{res}} = (1{,}6923 \times 10^{-8}) \times (2{,}06265 \times 10^8) \approx 3{,}49 \text{ milissegundos de arco}$ ($0{,}0035''$). O diâmetro aparente da supergigante vermelha Betelgeuse no céu da Terra é de $\theta_{\text{estrela}} \approx 45 \text{ mas}$. Como o poder de resolução do VLTI ($3{,}5 \text{ mas}$) é quase treze vezes mais fino que o diâmetro angular da estrela, o instrumento não apenas resolve o disco estelar estendido, mas consegue discernir plumas eruptivas de gás e gigantescas células de convecção térmica borbulhando na atmosfera de Betelgeuse."
        ),
        (
            r"O fenômeno da 'Polarização da Luz' por refração e reflexão e a Lei de Malus descrevem o comportamento vetorial transversal da onda eletromagnética. Um feixe de luz natural não polarizada de intensidade $I_0$ incide sobre um primeiro filtro polarizador linear vertical (Polarizador 1). Em seguida, a luz linearmente polarizada atravessa um segundo filtro polarizador (Polarizador 2, o Analisador) cujo eixo de transmissão está inclinado de um ângulo $\theta = 60^\circ$ em relação ao eixo vertical do primeiro. Pela Lei da Metade de Fresnel e pela Lei de Malus ($I = I_{\text{incidente}} \cos^2\theta$), calcule a intensidade final transmitida $I_{\text{final}}$ em função de $I_0$ e explique por que a inserção de um terceiro polarizador intermediário inclinado a $\theta_3 = 30^\circ$ entre os dois filtros cruzados a 90° restaura a transmissão de luz em vez de bloqueá-la integralmente.",
            [
                r"Após o primeiro filtro a intensidade cai pela metade ($I_1 = I_0/2$); após o segundo inclinado a 60°, $I_{\text{final}} = (I_0/2) \cos^2(60^\circ) = \frac{I_0}{2} \left(\frac{1}{2}\right)^2 = \frac{I_0}{8} = 0{,}125 I_0$ (12,5% da intensidade inicial); com três filtros, o polarizador intermediário a 30° decompõe o vetor campo elétrico projetando uma componente não nula sobre o terceiro filtro a 90°, restabelecendo o fluxo luminoso por projeção vetorial quântica.",
                "A intensidade final é de 100% porque filtros polarizadores amplificam os fótons por ressonância magnética.",
                "A intensidade resultante é zero porque polarizadores inclinados a 60 graus absorvem toda a matéria da luz.",
                "O terceiro polarizador impede a passagem da luz porque três filtros sobrepostos bloqueiam qualquer onda física.",
                "A lei de Malus só tem validade para lâmpadas a laser de hélio-neônio sendo inaplicável a filtros de plástico."
            ],
            "A",
            r"Dedução da Lei de Malus pela decomposição do vetor campo elétrico: A luz natural emitida por lâmpadas ou pelo Sol é não polarizada: o vetor campo elétrico $\vec{E}$ oscila em todas as direções perpendiculares à propagação com simetria axial uniforme. Ao atravessar um filtro polarizador linear ideal (como uma lâmina polimérica de Polaroid de cadeias de iodo alinhadas), apenas a componente paralela ao eixo de transmissão é transmitida, enquanto a perpendicular é absorvida por condução ôhmica. O valor médio temporal da componente ao longo de uma direção aleatória é $\langle\cos^2\phi\rangle = 1/2$. Logo, a intensidade que emerge do Polarizador 1 é exatamente a metade da inicial: $I_1 = \frac{I_0}{2}$. O feixe agora é uma onda plana linearmente polarizada com amplitude $E_1 = E_0 / \sqrt{2}$. Ao incidir no Polarizador 2 cujo eixo está inclinado de um ângulo $\theta = 60^\circ$, apenas a projeção do campo elétrico sobre esse novo eixo é transmitida: $E_2 = E_1 \cos\theta$. Como a intensidade eletromagnética é proporcional ao quadrado do campo elétrico ($I \propto E^2$), a intensidade resultante obedece à Lei de Malus: $I_2 = I_1 \cos^2\theta = \frac{I_0}{2} \cos^2(60^\circ)$.",
            r"Cálculo numérico fracionário e o paradoxo do terceiro polarizador: Substituindo $\cos(60^\circ) = 0{,}5 = 1/2$: $I_2 = \frac{I_0}{2} \times \left(\frac{1}{2}\right)^2 = \frac{I_0}{2} \times \frac{1}{4} = \frac{I_0}{8} = 0{,}125 I_0$ ($12{,}5\%$ da intensidade original da fonte). Agora considere o espetacular 'Paradoxo dos Três Polarizadores': Se o segundo polarizador estivesse a $\theta = 90^\circ$ (filtros cruzados), teríamos $\cos(90^\circ) = 0 \implies I_2 = 0$ (escuridão total). Contudo, se inserirmos um *terceiro polarizador intermediário* inclinado a $\theta_{\text{inter}} = 30^\circ$ entre eles: 1) O feixe de intensidade $I_1$ atinge o polarizador a $30^\circ$: a intensidade transmitida é $I_{\text{inter}} = I_1 \cos^2(30^\circ) = I_1 \left(\frac{\sqrt{3}}{2}\right)^2 = \frac{3}{4} I_1$; 2) O feixe que sai do intermediário está agora polarizado a $30^\circ$ e atinge o polarizador final que está a $90^\circ$. O ângulo relativo entre eles é $\Delta \theta = 90^\circ - 30^\circ = 60^\circ$. A intensidade final transmitida é: $I_{\text{final}} = I_{\text{inter}} \cos^2(60^\circ) = \left(\frac{3}{4} I_1\right) \left(\frac{1}{2}\right)^2 = \frac{3}{16} I_1 = \frac{3}{16} \left(\frac{I_0}{2}\right) = \frac{3}{32} I_0 \approx 9{,}375\% I_0$. A adição de um obstáculo físico a mais no caminho da luz não bloqueia a luz, mas paradoxalmente *acende a luz*: na mecânica clássica e quântica, o filtro intermediário atua como um projetor de estado vetorial, girando o plano de oscilação do campo elétrico para um ângulo que volta a ter uma projeção não nula sobre o polarizador final."
        ),
        (
            r"A tecnologia de 'Óptica Adaptativa' (AO, *Adaptive Optics*) revolucionou os grandes telescópios terrestres modernos de 8 a 10 metros (como o Keck Observatory no Havaí e o VLT no Chile), permitindo que eles atinjam resolução angular igual ou superior à do telescópio espacial Hubble no solo. A turbulência térmica na atmosfera da Terra quebra as frentes de onda planas de estrelas distantes em múltiplos remansos ópticos (*speckles*) caracterizados pela escala de Fried ($r_0 \approx 10 \text{ a } 20 \text{ cm}$ no visível). Como o sistema de Óptica Adaptativa utiliza sensores de frente de onda Shack-Hartmann, estrelas-guia de laser de sódio excitadas na mesosfera a 90 km de altitude e espelhos deformáveis controlados por atuadores piezoelétricos operando a mais de 1.000 Hertz para restaurar frentes de onda planas em tempo real?",
            [
                r"O laser excita átomos de sódio na mesosfera criando uma estrela artificial de referência; o sensor Shack-Hartmann mede os desvios de inclinação da frente de onda centenas de vezes por segundo e um computador comanda centenas de atuadores mecânicos piezoelétricos que deformam a superfície do espelho em milissegundos com relevo inverso à turbulência, cancelando a aberração atmosférica.",
                "O laser de sódio esquenta a atmosfera até transformá-la em vácuo eliminando todo o ar ao redor do telescópio.",
                "Os atuadores piezoelétricos giram a cúpula do observatório na mesma velocidade da luz para evitar o vento.",
                "A óptica adaptativa congela o espelho de vidro a zero absoluto para que os átomos de sílica não vibrem.",
                "O sistema utiliza espelhos de bronze líquido que absorvem as moléculas de ar turbulento por magnetismo."
            ],
            "A",
            r"A física da turbulência atmosférica de Kolmogorov e a Escala de Fried: A atmosfera terrestre é um meio dinâmico caótico de convecção térmica turbulenta. Variações microscópicas de temperatura de fração de grau geram flutuações locais no índice de refração do ar ($n \approx 1 + 77{,}6 \times 10^{-6} \frac{P}{T}$). Quando uma frente de onda luminosa plana vinda de uma estrela a anos-luz atravessa a troposfera, diferentes porções da frente de onda sofrem atrasos temporais aleatórios. A coerência espacial da onda é destruída em células turbulentas de diâmetro característico denominado Parâmetro de Fried ($r_0 \sim 15 \text{ cm}$ em luz visível). Sem correção, qualquer telescópio terrestre de 8 metros tem sua resolução angular limitada não pela sua abertura colossal ($D = 8 \text{ m}$), mas pelo tamanho medíocre da célula turbulenta ($D_{\text{efetivo}} \approx r_0 = 0{,}15 \text{ m}$), degradando o poder de resolução em dezenas de vezes para o borrão de *seeing* ($\theta \approx 0{,}8'' \text{ a } 1{,}5''$).",
            r"O ciclo de controle fechado em tempo real da Óptica Adaptativa: O sistema opera em um ciclo fechado de altíssima frequência temporal ($> 1 \text{ kHz}$): 1) *Estrela-Guia Laser de Sódio (LGS):* Como nem sempre há uma estrela brilhante natural próxima ao alvo científico, um laser amarelo sintonizado em $\lambda = 589 \text{ nm}$ é disparado ao céu, excitando resonantemente a camada atômica de sódio depositada por micrometeoritos na mesosfera terrestre (entre 85 e 95 km de altitude). A fluorescência atômica brilha como uma 'estrela artificial pontual' de referência calibrada no topo da atmosfera. 2) *Sensor de Frente de Onda Shack-Hartmann:* A luz da estrela-guia refletida pelo telescópio atinge uma matriz de micro-lentes que subdivide o feixe em centenas de pequenos subfeixes, projetando uma malha de pontos luminosos sobre um sensor ultrarrápido. O deslocamento de cada ponto em relação à posição ideal mede o gradiente local de inclinação da frente de onda ($\nabla W(x, y)$). 3) *Espelho Deformável piezoelétrico (DM):* Um computador de alta performance de processamento paralelo resolve as equações diferenciais de reconstrução de fase em menos de 1 milissegundo. Ele comanda um espelho reflexivo fino de silício flexível sustentado por uma matriz de mais de 1.000 atuadores piezoelétricos cerâmicos independentes. Cada atuador empurra ou puxa a membrana do espelho por frações de micrômetro, gerando na superfície reflexiva uma curvatura de relevo que é o espelho negativo exato da distorção atmosférica instantânea. Ao refletir no espelho deformável, a frente de onda corrompida pela atmosfera tem suas cristas e vales corrigidos perfeitamente: a onda volta a ser perfeitamente plana e atinge a câmera científica com difração limitada pura ($\theta \approx 1{,}22 \lambda / D \approx 0{,}015''$), transformando borrões em imagens estelares de nitidez cristalina."
        ),
        (
            r"O Microscópio Confocal de Varredura a Laser (CLSM, *Confocal Laser Scanning Microscope*) superou a limitação das imagens microscópicas convencionais de fluorescência em campo amplo, que sofrem de forte névoa borrada provocada pela luz emitida por planos fora de foco situados acima e abaixo da espessura de corte celular. A inovação estrutural primordial do sistema confocal consiste na introdução de um diafragma com orifício estenopeico de abertura regulável (o *Pinhole* Confocal) posicionado no plano da imagem imediatamente à frente do detector fotomultiplicador (PMT). Pela óptica de frentes de onda conjugadas de Marvin Minsky (1957), explique o princípio físico que permite ao pinhole confocal bloquear a radiação fora de foco e descreva como a aquisição serial de múltiplos planos horizontais viabiliza a reconstrução tomográfica tridimensional (*z-stack*) de células e tecidos espessos.",
            [
                r"O pinhole é posicionado em um plano focal conjugado com o ponto iluminado na amostra: a luz emitida pelo plano focal exato converge através do orifício até o detector, enquanto os feixes de fluorescência de planos fora de foco atingem o anteparo desregrados em cones largos e são quase 100% bloqueados pela borda opaca do pinhole, permitindo cortes ópticos seletivos de alta resolução.",
                "O pinhole confocal emite radiação de micro-ondas que vaporiza todas as células mortas da lâmina.",
                "O sistema funciona girando o tubo de lentes a dez mil rotações por minuto por força centrífuga.",
                "O orifício estenopeico atrai elétrons magnéticos impedindo que as cores da amostra sofram refração.",
                "A reconstrução 3D é gerada pintando a tela do computador com aerógrafo digital sem dados físicos reais."
            ],
            "A",
            r"A óptica de planos conjugados e a rejeição espacial de luz fora de foco: Em um microscópio de fluorescência convencional de campo amplo (*widefield*), a lâmpada ilumina todo o volume da amostra biológica simultaneamente. Quando moléculas fluorescentes emitem fótons verdes ou vermelhos, o detector capta a luz do plano focal selecionado somada a toda a radiação difusa emitida pelos planos espessos situados acima e abaixo da profundidade de campo. Essa radiação parasita fora de foco gera uma névoa esbranquiçada difusa que obscurece contornos e degrada dramaticamente o contraste e a resolução axial ($z$). A genialidade da microscopia confocal patenteada por Marvin Minsky reside no conceito de *conjugação óptica focal* (daí o termo *con-focal*). Um feixe de laser de excitação é focado por uma objetiva de alta abertura numérica em um único volume focal difração-limitado minúsculo no interior da célula (um *voxel*).",
            r"O mecanismo do Pinhole e a aquisição volumétrica tomográfica (Z-Stack): A fluorescência emitida por esse ponto focal da amostra é capturada pela mesma objetiva, refletida por um espelho dicroico e direcionada para um plano focal intermediário antes do tubo fotomultiplicador (PMT). Exatamente nesse plano conjugado, posiciona-se uma placa opaca perfurada com um minúsculo orifício circular milimétrico ajustável: o *Pinhole Detector*. 1) *Raios do plano focal em foco:* Os raios que emanam do ponto focado convergem estigmaticamente para um vértice pontual no centro exato do orifício, atravessando o estenopo com transmissão quase total para atingir o detector. 2) *Raios de planos fora de foco:* Os fótons emitidos por camadas celulares situadas fora do plano focal (mais profundas ou superficiais) convergem para pontos antes ou depois do plano do pinhole. Ao cruzarem a placa do pinhole, formam círculos de confusão gigantescos e desfocados: mais de $98\%$ a $99\%$ da sua energia luminosa colide com a borda sólida opaca da placa e é fisicamente bloqueada, não atingindo o detector. O sinal capturado representa com pureza matemática exclusiva um corte óptico bidimensional infinitamente fino daquela fatia celular ($\Delta z \sim 0{,}5 \, \mu\text{m}$). Motores piezoelétricos galvanométricos varrem o feixe em uma grade $xy$ e deslocam a platina verticalmente em passos nanométricos ao longo do eixo $z$, empilhando dezenas de fatias ópticas seriais (*z-stack*). Um algoritmo de renderização volumétrica computa a matriz tridimensional de voxels, reconstruindo o tecido biológico, vasos sanguíneos e redes neurais em modelos tridimensionais interativos com visualização translúcida de estruturas intracelulares profundas."
        ),
        (
            r"A eficiência de transmissão luminosa em lentes fotográficas profissionais multicamadas (que contêm até 15 ou 20 elementos de vidro sobrepostos) depende de 'Revestimentos Antirreflexo' (AR, *Anti-Reflective Coating*) baseados em interferência destrutiva por filme fino de quarto de onda. Quando a luz visível incide do ar ($n_0 = 1{,}00$) sobre uma lente de vidro flint denso de índice $n_s = 1{,}69$, a reflectância na interface desprovida de tratamento é dada pelo coeficiente de Fresnel de incidência normal: $R = \left(\frac{n_s - n_0}{n_s + n_0}\right)^2$. Para extinguir a reflexão de luz verde média ($\lambda_0 = 550 \text{ nm}$), deposita-se por evaporação sob vácuo uma película delgada de fluoreto de magnésio ($\text{MgF}_2$) de espessura uniforme $d$. Pela teoria ondulatória eletromagnética da interferência em filmes finos, o índice de refração ideal da película para anulação perfeita é $n_f = \sqrt{n_0 \cdot n_s}$ e a espessura óptica requerida para interferência destrutiva por defasagem de meio comprimento de onda ($\pi$ radianos) é $n_f \cdot d = \frac{\lambda_0}{4}$. Calcule analiticamente a reflectância sem tratamento, o índice ideal da película, a espessura física $d$ requerida (em nanômetros) e explique por que a reflexão de comprimentos de onda de borda (azul e vermelho) confere o reflexo violáceo/magenta característico a lentes de alta qualidade.",
            [
                r"Sem película, a reflectância é $R = \left(\frac{1{,}69 - 1}{1{,}69 + 1}\right)^2 \approx (0{,}2565)^2 \approx 0{,}0658$ (cerca de 6,6% por superfície); o índice de refração ideal é $n_f = \sqrt{1 \times 1{,}69} = 1{,}30$; adotando o MgF2 real ($n_f \approx 1{,}38$), a espessura física é $d = \frac{550}{4 \times 1{,}38} \approx 99{,}6 \text{ nm}$; a extinção é perfeita na luz verde central, e a pequena reflexão residual de luz azul (400 nm) e vermelha (700 nm) nas extremidades combina-se gerando o reflexo púrpura/magenta.",
                "A reflectância sem tratamento é de 100% tornando a lente de vidro opaca como um espelho de metal.",
                "A espessura física do filme de magnésio deve ser de cinco centímetros bloqueando toda a luz incidente.",
                "O revestimento antirreflexo funciona emitindo radiação beta que desintegra os fótons refletidos no ar.",
                "O brilho magenta nas lentes indica contaminação por fungos biológicos que destroem o policarbonato."
            ],
            "A",
            r"Física da reflexão de Fresnel e a condição de interferência destrutiva em filmes finos: Ao incidir perpendicularmente sobre uma superfície de separação ar-vidro ($n_0 = 1{,}00$ e $n_s = 1{,}69$), a fração de potência refletida por Fresnel é: $R_0 = \left(\frac{1{,}69 - 1{,}00}{1{,}69 + 1{,}00}\right)^2 = \left(\frac{0{,}69}{2{,}69}\right)^2 = (0{,}2565)^2 \approx 0{,}0658 \approx 6{,}58\%$. Em uma objetiva zoom complexa com 16 superfícies ar-vidro desprovidas de tratamento, a perda cumulativa de transmissão seria catastrófica: $T_{\text{total}} \approx (1 - 0{,}0658)^{16} \approx (0{,}9342)^{16} \approx 0{,}337$, ou seja, dois terços de toda a luz seriam perdidos em reflexões parasitas e *flare*. Para cancelar a reflexão, deposita-se uma película fina de índice intermediário ($n_0 < n_f < n_s$). O feixe sofre reflexão na primeira interface (ar-película) e na segunda interface (película-vidro). Como ambas as reflexões ocorrem na transição de um meio menos refringente para um mais refringente, ambas sofrem um salto quântico de fase de $\pi$ radianos ($180^\circ$). Para que os dois feixes refletidos interfiram destrutivamente no ar, a diferença de caminho óptico percorrida pelo segundo feixe ao atravessar a película duas vezes (ida e volta) deve equivaler a exatamente meio comprimento de onda: $\Delta L = 2 n_f d = \frac{\lambda_0}{2} \implies n_f d = \frac{\lambda_0}{4}$ (camada de quarto de onda). Além disso, para anulação estrita das amplitudes dos dois feixes refletidos, a razão de índices nas duas interfaces deve ser idêntica: $\frac{n_f}{n_0} = \frac{n_s}{n_f} \implies n_f^2 = n_0 n_s \implies n_f = \sqrt{n_0 n_s}$.",
            r"Cálculo quantitativo da espessura do filme e a origem da coloração magenta: Substituindo os índices: $n_f = \sqrt{1{,}00 \times 1{,}69} = 1{,}30$. Na indústria óptica real, o material dielétrico rígido e insolúvel de menor índice e alta dureza disponível é o Fluoreto de Magnésio ($\text{MgF}_2$), cujo índice de refração é $n_f \approx 1{,}38$ (muito próximo ao ideal de 1,30). Para zerar a reflexão no comprimento de onda de máxima sensibilidade fotópica do olho humano no meio do espectro visível ($\lambda_0 = 550 \text{ nm}$ - luz verde): $d = \frac{\lambda_0}{4 n_f} = \frac{550 \text{ nm}}{4 \times 1{,}38} = \frac{550}{5{,}52} \approx 99{,}64 \text{ nm} \approx 100 \text{ nm}$ (um décimo de micrômetro!). Com esse filme fino de $100 \text{ nm}$, a reflexão de luz verde em $\lambda = 550 \text{ nm}$ é reduzida de $6{,}6\%$ para menos de $0{,}3\%$, elevando a transmissão total da lente para mais de $99{,}7\%$. Contudo, como a espessura física $d$ é fixa, a condição de quarto de onda deixa de ser perfeitamente satisfeita para comprimentos de onda menores (luz azul/violeta em $\lambda \sim 400 \text{ nm}$, onde a espessura óptica é maior que $\lambda/4$) e comprimentos de onda maiores (luz vermelha em $\lambda \sim 700 \text{ nm}$, onde a espessura óptica é menor que $\lambda/4$). Essas extremidades sofrem uma leve reflexão residual de cerca de $1\%$. A mistura óptica aditiva da luz azul refletida com a luz vermelha refletida gera o elegante e icônico reflexo púrpura-azulado (*magenta bloom*) visível nas lentes fotográficas e binóculos militares de alta precisão."
        ),
        (
            r"O Prêmio Nobel de Física de 2018 laureou Arthur Ashkin pelo desenvolvimento pioneiro das 'Pinças Ópticas' (*Optical Tweezers*), instrumentos que utilizam o momento linear de feixes de laser altamente focalizados por objetivas de microscópio de altíssima abertura numérica para aprisionar e manipular mecanicamente partículas microscópicas, vírus, filamentos de DNA e bactérias vivas sem contato físico direto. Pela teoria eletromagnética da Força de Gradiente Óptica e Força de Espalhamento formulada por Ashkin para partículas dielétricas de raio $a$ e índice de refração superior ao meio circundante ($n_p > n_m$), como os raios de luz sofrem refração assimétrica ao atravessar a esfera dielétrica transparente, gerando por conservação do momento linear uma força restauradora líquida em direção ao ponto de máxima intensidade focal (cintura do feixe laser)?",
            [
                r"Cada raio de luz sofre refração na entrada e saída da esfera sofrendo variação de momento linear ($\Delta \vec{p}_{\text{luz}}$); pela Terceira Lei de Newton, a partícula experimenta uma reação de força de gradiente de magnitude idêntica e sentido oposto ($-\Delta \vec{p}_{\text{luz}}$) que a puxa continuamente em direção ao ponto focal central mais intenso do feixe laser.",
                "A pinça óptica funciona congelando a bactéria em um cubo de gelo através de resfriamento atômico laser.",
                "A força de atração é magnética decorrente da magnetização instantânea das proteínas de ferro da bactéria.",
                "O feixe de laser queima a membrana da célula gerando propulsão por jato de vapor superaquecido.",
                "As pinças ópticas utilizam cabos de fibra de carbono invisíveis que amarram a partícula ao microscópio."
            ],
            "A",
            r"Momento linear da radiação eletromagnética e a teoria de raios de Ashkin: Pela teoria eletromagnética de Maxwell e pela mecânica quântica, a luz transporta momento linear. Um feixe contínuo de luz de potência $P$ viajando em um meio dielétrico de índice de refração $n_m$ carrega uma densidade de fluxo de momento linear dada por $p = \frac{n_m E}{c}$, onde $E$ é a energia luminosa e $c$ é a velocidade da luz no vácuo. Ao interagir com uma micropartícula dielétrica transparente de raio maior que o comprimento de onda ($a > \lambda$, regime de óptica geométrica) e índice de refração $n_p > n_m$ (como uma bactéria de índice $n \approx 1{,}38$ em água $n \approx 1{,}33$), os raios de luz são refratados nas duas interfaces esféricas. Ao mudar de direção na refração, a trajetória do feixe sofre um desvio angular, resultando em uma variação vetorial de momento linear na luz: $\Delta \vec{p}_{\text{luz}} = \vec{p}_{\text{saída}} - \vec{p}_{\text{entrada}}$. Pela Terceira Lei de Newton de ação e reação mecânica, a variação de momento experimentada pela partícula é estritamente igual e oposta: $\Delta \vec{p}_{\text{partícula}} = -\Delta \vec{p}_{\text{luz}}$.",
            r"O equilíbrio dinâmico entre a Força de Espalhamento e a Força de Gradiente: A força óptica líquida atuando sobre a partícula decompõe-se em duas componentes competitivas: 1) *Força de Espalhamento (*Scattering Force*):* Aponta no sentido de propagação do feixe laser ($+z$), impulsionando a partícula para a frente devido à pressão de radiação dos fótons refletidos e espalhados; 2) *Força de Gradiente (*Gradient Force*):* Aponta na direção do gradiente espacial de intensidade de campo elétrico ($\vec{F}_{\text{grad}} \propto \nabla |\vec{E}|^2$). Quando uma bactéria desloca-se ligeiramente para fora do centro do feixe focalizado (por exemplo, para a esquerda), os raios mais intensos do feixe atingem o seu lado direito. Pela geometria de curvatura esférica, a refração desvia esse feixe potente para a esquerda. Como a luz sofreu variação de momento para a esquerda ($\Delta \vec{p}_{\text{luz}}$ para a esquerda), a partícula sofre uma força de reação mecânica direcionada de volta para a direita ($-\Delta \vec{p}$ para a direita), ou seja, em direção ao centro mais brilhante do feixe. Para estabilizar o aprisionamento tridimensional estático no eixo óptico ($z$) contra a força de espalhamento para frente, a objetiva do microscópio deve possuir altíssima Abertura Numérica ($\text{AN} > 1{,}2$), convergindo o cone de laser sob ângulos extremamente abertos e íngremes. O gradiente de intensidade axial gerado no foco supera a força de espalhamento, transformando a cintura do feixe laser em um poço de potencial gravitacional-óptico tridimensional microscópico com forças na escala de piconewtons ($1 \text{ a } 100 \text{ pN}$), permitindo aos biofísicos medir com exatidão a elasticidade mecânica de cromossomos, a força gerada pelo motor da enzima RNA polimerase e a cinética de vírus individuais sem matar as células estudadas."
        ),
        (
            r"O Espectrômetro Óptico de Rede de Difração é o instrumento basilar da astrofísica observacional e da química analítica, transformando telescópios e microscópios em laboratórios de identificação atômica. Uma rede de difração de transmissão plana possui uma densidade de ranhuras gravadas de $N = 600 \text{ linhas por milímetro}$ ($d = \frac{1}{600} \text{ mm} \approx 1{,}667 \, \mu\text{m}$). A luz de uma estrela distante atravessa a rede sob incidência normal perpendicular. Pela equação da rede de difração ($d \cdot \sin\theta_m = m \cdot \lambda$), calcule o ângulo de desvio de difração de primeira ordem ($m = 1$) para a linha de emissão H-alfa do hidrogênio interestelar em repouso ($\lambda_0 = 656{,}3 \text{ nm} = 6{,}563 \times 10^{-7} \text{ m}$) e explique como o Efeito Doppler-Fizeau da luz permite aos astrônomos medir a velocidade radial de afastamento ou aproximação de estrelas e detectar exoplanetas invisíveis por perturbação espectrométrica periódica.",
            [
                r"O ângulo de difração de primeira ordem é $\theta_1 = \arcsin\left(\frac{6{,}563 \times 10^{-7}}{1{,}667 \times 10^{-6}}\right) \approx \arcsin(0{,}3938) \approx 23{,}19^\circ$; pelo Efeito Doppler, se a estrela se afasta, suas linhas espectrais sofrem desvio para o vermelho ($z > 0$), e se aproxima sofrem desvio para o azul ($z < 0$); o balanço gravitacional provocado por um exoplaneta faz a estrela oscilar em velocidade radial periódica mensurável por Doppler.",
                "O ângulo de difração calculado é de noventa graus e a estrela explode ao emitir a linha H-alfa.",
                "A rede de difração separa a luz por peso magnético e não por comprimento de onda eletromagnético.",
                "O efeito Doppler só ocorre com sirenes de ambulâncias terrestres não tendo nenhuma relação com a luz de estrelas.",
                "A velocidade da estrela é medida calculando a temperatura do vidro da rede de difração com termômetros."
            ],
            "A",
            r"Física da difração por redes e cálculo analítico angular: Uma rede de difração consiste em uma placa de vidro transparente sobre a qual foram traçadas milhares de ranhuras paralelas microscópicas equidistantes separadas por um período de rede $d$. Quando uma onda luminosa plana incide perpendicularmente, cada fenda transparente atua como uma fonte coerente de ondas secundárias cilíndricas pelo Princípio de Huygens-Fresnel. A condição para interferência construtiva entre ondas secundárias que emergem de fendas adjacentes sob um ângulo $\theta$ é que a diferença de caminho óptico seja um múltiplo inteiro do comprimento de onda: $\Delta L = d \sin\theta_m = m \lambda$, onde $m = 0, \pm 1, \pm 2, \dots$ representa a ordem espectral. O espaçamento da rede com $N = 600 \text{ linhas/mm}$ é: $d = \frac{10^{-3} \text{ m}}{600} \approx 1{,}6667 \times 10^{-6} \text{ m} = 1{,}667 \, \mu\text{m}$. Para a linha espectral vermelha H-alfa do hidrogênio ($\lambda = 656{,}3 \text{ nm} = 6{,}563 \times 10^{-7} \text{ m}$) na primeira ordem de difração ($m = 1$): $\sin\theta_1 = \frac{1 \times 6{,}563 \times 10^{-7} \text{ m}}{1{,}6667 \times 10^{-6} \text{ m}} = 0{,}39378 \implies \theta_1 = \arcsin(0{,}39378) \approx 23{,}189^\circ \approx 23{,}19^\circ$. A rede atua como um potente dispersor óptico angular, separando cada comprimento de onda com uma resolução cromática centenas de vezes superior à de um prisma comum.",
            r"O Efeito Doppler-Fizeau e a detecção de exoplanetas por velocidade radial: Cada elemento químico emite e absorve luz em comprimentos de onda de ressonância atômica discretos estritamente determinados pela mecânica quântica dos orbitais eletrônicos de Bohr (como as linhas de Fraunhofer do hidrogênio, ferro e cálcio). Quando uma estrela se move com uma velocidade radial $v_r$ em relação ao telescópio na Terra ($v_r \ll c$), a frequência e o comprimento de onda observados sofrem o Efeito Doppler da luz: $\frac{\Delta \lambda}{\lambda_0} = \frac{\lambda_{\text{obs}} - \lambda_0}{\lambda_0} \approx \frac{v_r}{c}$. Se a estrela recua afastando-se de nós ($v_r > 0$), as frentes de onda são esticadas e as linhas espectrais deslocam-se para comprimentos de onda maiores em direção à extremidade vermelha (*Redshift*); se a estrela aproxima-se ($v_r < 0$), as linhas comprimem-se e deslocam-se para o azul (*Blueshift*). Quando um exoplaneta invisível orbita uma estrela distante, a atração gravitacional mútua faz com que ambos orbitem o centro de massa comum (baricentro) do sistema planetário. Esse movimento orbital imprime à estrela uma sutil velocidade de oscilação reflexa de vaivém de poucos metros por segundo ($v \sim 1 \text{ m/s}$, equivalente à velocidade de uma pessoa caminhando). Espectrômetros astronômicos de altíssima estabilidade térmica (como o HARPS e o ESPRESSO no ESO) conseguem medir desvios espectrais de frações de picômetro na posição das linhas de absorção, detectando a presença, o período orbital e a massa mínima de planetas extrasolares a centenas de anos-luz de distância."
        ),
        (
            r"Em 1822, o físico e engenheiro francês Augustin-Jean Fresnel revolucionou a segurança da navegação marítima mundial ao inventar a 'Lente de Fresnel' para faróis costeiros. Lentes condensadoras biconvexas convencionais de vidro para faróis precisavam ter diâmetros colossais de até 2 metros para capturar a luz tênue de lâmpadas de óleo e projetá-la em feixes paralelos concentrados no horizonte marítimo a mais de 30 quilômetros de distância. Contudo, uma lente convencional desse tamanho pesaria mais de 2 toneladas, seria opaca no centro espesso devido à absorção vítrea e trincaria facilmente pelo calor da chama. Como a genial intervenção geométrica de Fresnel (ao fatiar a lente esférica em anéis concêntricos prismáticos e descartar a massa de vidro interna inútil) permitiu reduzir o peso da lente em mais de 85% preservando exatamente a mesma curvatura de refração superficial e a mesma distância focal?",
            [
                r"Fresnel reconheceu que a refração da luz ocorre exclusivamente na fronteira curva externa da lente e não no volume interno; ao colapsar a superfície esférica em anéis prismáticos concêntricos escalonados sobre uma placa fina, ele eliminou o excesso de vidro mantendo a mesma curvatura angular de refração e mesma distância focal com peso drasticamente reduzido.",
                "Fresnel substituiu o vidro comum por borracha vulcanizada preenchida com água salgada sob pressão.",
                "A lente de Fresnel funciona utilizando prismas magnéticos que atraem raios gama radioativos do mar.",
                "A redução de peso foi obtida perfurando a lente com milhões de orifícios de pinhole para o ar circular.",
                "A invenção de Fresnel eliminou as leis de refração de Snell permitindo que a luz viaje sem tocar no vidro."
            ],
            "A",
            r"A física da refração e a redundância da massa vítrea interna: Pela Lei de Snell-Descartes da refração ($n_1 \sin\theta_1 = n_2 \sin\theta_2$), o desvio angular sofrido por um raio de luz ao atravessar uma lente ocorre estritamente na interface de separação entre o ar e o vidro: a primeira refração ocorre na superfície de entrada e a segunda refração ocorre na superfície de saída. Toda a imensa massa de vidro homogêneo situada no interior sólido da lente entre essas duas superfícies atua meramente como um meio de propagação transparente linear, não introduzindo nenhum desvio angular adicional na direção dos feixes. Em lentes biconvexas grossas de grande abertura ($D \sim 2 \text{ m}$), a espessura central de vidro maciço precisaria atingir dezenas de centímetros de profundidade. Essa espessura gigantesca gerava três problemas graves para os faróis do século XIX: 1) O peso mecânico colossal de toneladas exigia engrenagens de rotação ciclópicas que emperravam continuamente; 2) O vidro espesso absorvia de 50% a 70% da luz da chama; 3) O gradiente térmico da lâmpada de óleo dilatava o centro mais do que as bordas, partindo o vidro em pedaços por choque térmico.",
            r"A geometria dos anéis anulares concêntricos de Fresnel: Augustin Fresnel concebeu uma simplificação geométrica brilhante: manter a curvatura angular superficial externa de cada trecho da lente esférica, mas fatiá-la em anéis circulares concêntricos escalonados (*zonas de Fresnel*) e projetar essas seções sobre uma base plana comum fina de poucos centímetros de espessura. Cada anel concêntrico individual preserva exatamente o mesmo raio de curvatura e a mesma inclinação normal que teria na lente esférica original correspondente, comportando-se essencialmente como um prisma anular curvo que desvia os raios luminosos divergentes da lâmpada central e os colima em um feixe de raios rigorosamente paralelos direcionados ao horizonte infinito. Ao remover todo o volume redundante de vidro interno, a lente de Fresnel reduziu a massa e o peso do sistema em mais de $85\%$ a $90\%$, eliminou quase integralmente a perda por absorção interna de vidro e possibilitou que faróis projetassem fachos de luz brilhantes a mais de 20 milhas náuticas ($~37 \text{ km}$) no oceano escuro, salvando milhares de navios e vidas humanas de naufrágios em recifes. Hoje, o princípio de Fresnel é empregado em retroprojetores, sensores de presença infravermelhos passivos (PIR), concentradores de energia solar fotovoltaica e lentes ultraleves de capacetes de Realidade Virtual (VR)."
        ),
        (
            r"O Prêmio Nobel de Química de 2014 foi concedido a Stefan Hell, Eric Betzig e William Moerner pelo desenvolvimento da 'Microscopia de Fluorescência de Super-resolução', técnica que quebrou de forma definitiva a histórica barreira de difração da luz formulada por Ernst Abbe em 1873 ($d \approx \lambda / (2 \text{AN}) \approx 200 \text{ nm}$). Na modalidade inventada por Stefan Hell denominada Depleção por Emissão Estimulada (STED, *Stimulated Emission Depletion*), utilizam-se dois pulsos de laser ultracurtos sincronizados: um primeiro feixe laser de excitação focalizado no limite de difração ($\lambda_{\text{exc}} \approx 488 \text{ nm}$), seguido imediatamente por um segundo feixe laser de depleção modulado com uma máscara de fase helicoidal que projeta sobre a amostra um perfil em forma de 'rosquinha' (*donut-shaped beam*) com intensidade de luz nula exatamente no ponto central. Pela física quântica da emissão estimulada de Einstein e fotofísica molecular de estados excitados, como o feixe STED força os fluoróforos da periferia a decaírem sem fluorescência, encolhendo a área efetiva de emissão para uma escala nanométrica de menos de 20 nanômetros?",
            [
                r"O laser de depleção em forma de rosquinha induz emissão estimulada nos fluoróforos periféricos forçando-os a emitir fótons em comprimento de onda desviado filtrado pelo detector; apenas as moléculas situadas no ponto zero central do donut emitem fluorescência espontânea, reduzindo a mancha emissora a um ponto nanométrico que quebra o limite de Abbe de 200 nm.",
                "O laser em forma de rosquinha queima e destrói as moléculas periféricas com calor térmico radiativo.",
                "A técnica STED utiliza raios gama cósmicos para empurrar os elétrons para dentro do núcleo atômico.",
                "O feixe de depleção funciona diminuindo a velocidade da luz para zero no interior do citoplasma celular.",
                "A barreira de Abbe foi quebrada trocando o vidro do microscópio por plástico polarizado comum."
            ],
            "A",
            r"A barreira de difração clássica e a fotofísica quântica dos fluoróforos: Pelo limite de difração de Abbe, a imagem de um feixe de luz focalizado por uma lente óptica não pode ser reduzida abaixo do Disco de Airy de diâmetro $d \approx \frac{\lambda}{2 \text{AN}} \approx 200 \text{ a } 250 \text{ nm}$. Se dois anticorpos marcados com moléculas fluorescentes estiverem separados por menos de $200 \text{ nm}$ no interior de um axônio neural ou vírus, ambos serão excitados simultaneamente pelo feixe de luz e seus discos de difração fundir-se-ão em um único borrão óptico inseparável. Stefan Hell compreendeu que a chave para superar essa barreira física não consistia em 'modificar as leis da óptica de difração da luz', mas sim em 'controlar quanticamente a transição eletrônica dos estados moleculares dos próprios fluoróforos'. Um fluoróforo no estado fundamental $S_0$ absorve um fóton do feixe de excitação e sobe para o estado excitado $S_1$. Cerca de 1 a 4 nanossegundos depois, ele decai espontaneamente de volta para $S_0$, emitindo um fóton de fluorescência verde característico com deslocamento de Stokes ($\lambda_{\text{fluo}} \approx 520 \text{ nm}$) captado pelo detector.",
            r"O mecanismo quântico da depleção por emissão estimulada e a resolução subdifrativa: Imediatamente após o pulso de excitação (frações de picosegundo depois), aplica-se um segundo feixe de laser potente denominado feixe STED. Esse feixe possui comprimento de onda mais longo ($\lambda_{\text{STED}} \approx 592 \text{ nm}$), sintonizado exatamente na cauda de decaimento do fluoróforo, e passa por uma placa de fase espiral que produz interferência destrutiva no eixo central, moldando o feixe em uma 'rosquinha' luminosa (*donut*) com intensidade de luz rigorosamente nula no centro ($I_{\text{STED}}(0) = 0$) e intensidade altíssima na periferia circundante. Nas regiões periféricas sob a rosquinha, a radiação intensa de fótons de $592 \text{ nm}$ atinge as moléculas excitadas em $S_1$ e dispara o processo de *Emissão Estimulada de Einstein*: as moléculas são forçadas a decair instantaneamente para $S_0$ emitindo fótons clonados idênticos de $592 \text{ nm}$. Esses fótons vermelhos são 100% bloqueados por filtros ópticos de barreira espectral colocados à frente do detector. Em contrapartida, no ponto central microscópico onde a rosquinha tem intensidade estritamente zero, a emissão estimulada não ocorre: as moléculas ali mantêm-se em $S_1$ e decaem por fluorescência espontânea normal verde ($520 \text{ nm}$), que é capturada pelo detector. Pela equação de resolução estendida de Stefan Hell: $d_{\text{STED}} = \frac{\lambda}{2 \text{AN} \sqrt{1 + I_{\text{STED}} / I_{\text{sat}}}}$, onde $I_{\text{sat}}$ é a intensidade de saturação da molécula. Conforme a intensidade do laser de depleção periférico $I_{\text{STED}}$ aumenta, a abertura central não depletada encolhe progressivamente, transpondo o limite de Abbe e alcançando resoluções laterais extraordinárias de $d \approx 10 \text{ a } 20 \text{ nm}$ (resolução nanoscópica atômica). Pela primeira vez na história da biologia, cientistas puderam filmar em tempo real proteínas individuais sinápticas se movendo dentro de neurônios vivos de mamíferos."
        )
    ]

    # Processa as 20 questões básicas
    for i, (enunciado, alts, gab, exp) in enumerate(basicas, 1):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF05CI13 | dificuldade: basico | objeto: instrumentos-opticos-observacao-tecnologias-imagem -->")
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
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF05CI13 | dificuldade: intermediario | objeto: instrumentos-opticos-observacao-tecnologias-imagem -->")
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
    for i, (enunciado, alts, gab, et1, et2) in enumerate(dificeis[:20], 41):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF05CI13 | dificuldade: dificil | objeto: instrumentos-opticos-observacao-tecnologias-imagem -->")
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
    lines.append("- HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. Fundamentos de Física: Volume 4 - Óptica e Física Moderna. 10. ed. Rio de Janeiro: LTC, 2016.")
    lines.append("- HECHT, Eugene. Optics. 4. ed. San Francisco: Addison-Wesley, 2002.")
    lines.append("- HEWITT, Paul G. Física Conceitual. 12. ed. Porto Alegre: Bookman, 2015.")
    lines.append("- NUSSENZVEIG, H. Moysés. Curso de Física Básica: 4 - Óptica, Relatividade e Física Quântica. 2. ed. São Paulo: Blucher, 2014.")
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

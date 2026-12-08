# -*- coding: utf-8 -*-
"""
Gerador de Lista de Exercícios - Ciências 6º Ano - Capítulo 08
Objeto de Conhecimento: Fisiologia da visão humana e óptica de lentes corretivas
Habilidade BNCC: EF06CI08
Quantidade: Exatas 60 questões (20 Básicas, 20 Intermediárias, 20 Difíceis)
Regras rígidas: Sem R$, tags HTML obrigatórias, Etapas 1 e 2 no nível difícil.
"""

import sys
import os
import subprocess

def main():
    dest = "content/fundamental-2/6-ano/ciencias/cap-08-visao-humana-lentes-corretivas/ebooks/ef06ci08-exercicios.md"
    tmp = "temp_draft.md"

    lines = []
    lines.append("---")
    lines.append('série: "6º Ano do Ensino Fundamental"')
    lines.append('disciplina: "Ciências"')
    lines.append('unidade_temática: "Vida e evolução"')
    lines.append('objeto_de_conhecimento: "Fisiologia da visão humana e óptica de lentes corretivas"')
    lines.append('habilidades: "EF06CI08"')
    lines.append('ebook_fonte: "content/fundamental-2/6-ano/ciencias/cap-08-visao-humana-lentes-corretivas/ebooks/ef06ci08.md"')
    lines.append('total_exercicios: 60')
    lines.append('distribuicao: "20 Básicas | 20 Intermediárias | 20 Difíceis"')
    lines.append('tempo_estimado_resolucao: "120 minutos"')
    lines.append('status_revisao: "Homologado"')
    lines.append('palavras_chave: ["Fisiologia Ocular", "Globo Ocular", "Córnea", "Cristalino", "Retina", "Miopia", "Hipermetropia", "Astigmatismo", "Presbiopia", "Lentes Corretivas"]')
    lines.append('fonte_bibliografica: "Guyton & Hall (2017), Hecht (2002), Halliday & Resnick (2016), Silverthorn (2017), BNCC (2018)"')
    lines.append("---")
    lines.append("")
    lines.append("# Lista de Exercícios Homologada: Fisiologia da Visão e Óptica de Lentes Corretivas")
    lines.append("")
    lines.append("## Nível Básico (Questões 01-20)")
    lines.append("")

    basicas = [
        (
            "O olho humano atua como um instrumento óptico biológico sofisticado. Qual estrutura transparente e curva localizada na porção anterior do globo ocular é responsável pela maior parte da refração dos raios de luz que penetram no olho (cerca de dois terços do poder refrativo total)?",
            [
                "Córnea.",
                "Íris colorida.",
                "Retina neural.",
                "Corpo vítreo.",
                "Ponto cego."
            ],
            "A",
            "A córnea é uma lente convergente fixa que provê cerca de 40 a 43 dioptrias de refração (mais de 65% do poder óptico total do olho), devido à diferença de índice de refração entre o ar e o tecido corneano."
        ),
        (
            "A íris é a estrutura visível que confere a cor dos olhos. No centro da íris existe uma abertura circular por onde a luz penetra no globo ocular, cujo diâmetro é ajustado automaticamente pela musculatura lisa. Essa abertura denomina-se:",
            [
                "Pupila.",
                "Cristalino.",
                "Fóvea central.",
                "Esclera.",
                "Zônula de Zinn."
            ],
            "A",
            "A pupila é o orifício central da íris que regula a quantidade de luz que atinge a retina: contrai-se em ambientes iluminados (miose) e dilata-se na penumbra (midríase)."
        ),
        (
            "O cristalino humano é uma lente biológica biconvexa, transparente e flexível localizada logo atrás da pupila. Como o cristalino executa a focalização de objetos próximos e distantes (processo de acomodação visual)?",
            [
                "Alterando sua curvatura e espessura através da ação do músculo ciliar e ligamentos zonulares: torna-se mais espesso para focar objetos próximos e mais achatado para focar objetos distantes.",
                "Deslocando-se fisicamente para frente e para trás em trilhos mecânicos como a lente de vidro de uma câmera fotográfica.",
                "Girando em torno do próprio eixo em alta rotação para refletir os raios luminosos de volta ao ambiente.",
                "Tornando-se opaco e escuro para impedir que qualquer raio de luz chegue ao fundo do olho.",
                "Produzindo lágrimas de glicose que cobrem a superfície anterior da esclera branca."
            ],
            "A",
            "A acomodação visual baseia-se na deformabilidade elástica do cristalino: para perto, o músculo ciliar contrai-se e o cristalino fica mais espesso e convergente; para longe, o músculo relaxa e o cristalino aplaina-se."
        ),
        (
            "A retina é a membrana fotossensível localizada no fundo do olho humano que contém fotorreceptores responsáveis por converter energia luminosa em impulsos elétricos. Quais são esses dois tipos de células receptoras?",
            [
                "Cones e Bastonetes.",
                "Neurônios piramidais e Células de Schwann.",
                "Osteoblastos e Condrócitos.",
                "Miócitos esqueléticos e Fibras de colágeno.",
                "Hemácias e Leucócitos mononucleados."
            ],
            "A",
            "A retina abriga bastonetes (altamente sensíveis à luz, responsáveis pela visão noturna e periférica em preto e branco) e cones (responsáveis pela visão em cores e alta acuidade visual diurna)."
        ),
        (
            "A região central da retina humana onde se encontra a maior concentração de cones, responsável pela visão de máxima nitidez e detalhes finos, denomina-se:",
            [
                "Fóvea central (localizada no centro da mácula lútea).",
                "Ponto cego do nervo óptico.",
                "Canal de Schlemm anterior.",
                "Limbo esclerocorneano.",
                "Corpo ciliar posterior."
            ],
            "A",
            "A fóvea central é uma depressão microscópica da mácula revestida exclusivamente por cones compactados sem camadas celulares sobrepostas, proporcionando a resolução espacial máxima da visão humana."
        ),
        (
            "No fundo do olho existe uma pequena área circular onde os axônios das células ganglionares se unem para formar o nervo óptico. Essa região não possui nenhum fotorreceptor (nem cones nem bastonetes) e é conhecida como:",
            [
                "Ponto cego (ou disco óptico).",
                "Fóvea central de cones.",
                "Pupila dilatada.",
                "Córnea estromal.",
                "Íris pigmentar."
            ],
            "A",
            "O ponto cego (papila óptica) é o local de saída do nervo óptico e vasos retinianos da retina; por ser desprovido de fotorreceptores, estímulos luminosos focados sobre ele não são percebidos pelo olho."
        ),
        (
            "Como se denomina o olho com anatomia óptica perfeita, no qual os raios de luz paralelos que partem de um objeto distante convergem com exatidão sobre a retina sem necessidade de esforço de acomodação?",
            [
                "Olho Emétrope (emetropia).",
                "Olho Míope axial.",
                "Olho Hipermetrope plano.",
                "Olho Astigmático assimétrico.",
                "Olho Présbita senil."
            ],
            "A",
            "A emetropia é o estado refrativo ideal: o comprimento ântero-posterior do globo ocular é perfeitamente compatível com o poder refrativo da córnea e do cristalino, focando raios paralelos na retina em repouso."
        ),
        (
            "Na Miopia, o indivíduo apresenta dificuldade para enxergar objetos distantes com nitidez. Qual é a causa anatômica e onde a imagem dos objetos distantes se forma em relação à retina?",
            [
                "O globo ocular é excessivamente longo (ou a córnea é muito curva); os raios de luz convergem e formam o foco antes da retina (à frente dela).",
                "O globo ocular é muito curto; a imagem se forma teoricamente atrás da retina.",
                "A córnea não possui curvatura sendo perfeitamente plana como um vidro de janela.",
                "O nervo óptico é interrompido impedindo a chegada de sangue ao cérebro.",
                "O cristalino endurece tornando impossível a dilatação da pupila na luz."
            ],
            "A",
            "No olho míope, devido ao comprimento axial aumentado ou excesso de poder refrativo, os raios de luz paralelos de objetos distantes convergem e cruzam-se antes de atingir o plano da retina."
        ),
        (
            "Qual tipo de lente corretiva deve ser receitada para um paciente diagnosticado com Miopia pura e qual é o sinal matemático de sua dioptria ('grau')?",
            [
                "Lente Divergente (côncava), com dioptria de sinal negativo (-).",
                "Lente Convergente (convexa), com dioptria de sinal positivo (+).",
                "Lente Cilíndrica pura sem nenhum sinal matemático associado.",
                "Lente Plana transparente sem curvatura ou poder de refração.",
                "Lente Opaca fosca que bloqueia a passagem de luz visível."
            ],
            "A",
            "Lentes divergentes (côncavas, de bordas mais grossas que o centro) afastam levemente os raios luminosos incidentes, compensando o excesso de convergência do olho míope e jogando o foco sobre a retina."
        ),
        (
            "Um jovem relata cansaço visual e dores de cabeça intensas após algumas horas de leitura de apostilas, apesar de enxergar nitidamente placas e montanhas a longa distância. Ao avaliar o caso clínico, o médico oftalmologista identifica encurtamento do diâmetro axial do globo ocular. Sem a ação compensatória de acomodação, em que localização espacial convergiriam os raios luminosos paralelos nesse paciente com hipermetropia?",
            [
                "Teoricamente em um plano posterior à retina (atrás do fundo do olho).",
                "No interior da câmara anterior, exatamente entre a córnea e a íris.",
                "Diretamente no centro do humor vítreo, muito antes de alcançar a membrana retiniana.",
                "Na superfície externa do filme lacrimal corneano, sem penetrar no globo.",
                "No estroma do cristalino, impedindo totalmente a passagem da luz incidente."
            ],
            "A",
            "Devido ao diâmetro axial reduzido do olho hipermetrope (ou poder refrativo corneano diminuído), os feixes luminosos paralelos atingem o fundo de olho antes de se cruzarem, projetando seu ponto focal teórico atrás da retina."
        ),
        (
            "Para corrigir a Hipermetropia, o médico oftalmologista prescreve óculos ou lentes de contato que possuam:",
            [
                "Lentes Convergentes (convexas), com dioptrias de sinal positivo (+).",
                "Lentes Divergentes (côncavas), com dioptrias de sinal negativo (-).",
                "Lentes Cilíndricas espelhadas para refletir a luz solar para trás.",
                "Lentes de Vidro Plano sem nenhuma curvatura ou poder óptico.",
                "Lentes Negativas grossas nas bordas e finas no centro óptico."
            ],
            "A",
            "Lentes convergentes (convexas, de centro mais espesso que as bordas) fornecem convergência adicional aos raios luminosos, compensando a deficiência refrativa do olho hipermetrope e antecipando o foco para a retina."
        ),
        (
            "O Astigmatismo é uma ametropia caracterizada pela visão borrada e distorcida tanto de longe quanto de perto. Qual é a principal alteração anatômica que causa o astigmatismo?",
            [
                "Curvatura assimétrica ou irregular da superfície da córnea (ou cristalino), apresentando raios de curvatura diferentes em meridianos perpendiculares (formato ovalado de bola de futebol americano).",
                "Aumento repentino do diâmetro dos axônios do nervo óptico no fundo da órbita.",
                "Presença de água salgada no interior do corpo vítreo que impede a passagem de luz.",
                "Desaparecimento completo de todos os cones da fóvea central na primeira infância.",
                "Quebra das fibras musculares da íris que impede o movimento voluntário dos olhos."
            ],
            "A",
            "No astigmatismo, a córnea possui curvaturas desiguais ao longo de seus meridianos ortogonais: a luz que incide em um eixo foca em um ponto diferente da luz que incide no eixo perpendicular, gerando focos múltiplos."
        ),
        (
            "Qual variedade de lente oftálmica é utilizada especificamente para corrigir o erro de refração provocado pelo Astigmatismo?",
            [
                "Lente Cilíndrica (ou tórica), associada a um eixo de inclinação específico medido em graus.",
                "Lente Esférica pura uniforme em todos os meridianos sem eixo marcado.",
                "Lente Biconvexa grossa de leitura sem nenhuma orientação espacial.",
                "Lente de Contato fosca que bloqueia a visão central dos fotorreceptores.",
                "Lente Bifocal mecânica sem poder refrativo para a luz solar diurna."
            ],
            "A",
            "Lentes cilíndricas ou tóricas possuem poder de refração aplicado exclusivamente em um eixo meridional específico, compensando exatamente a diferença de curvatura entre os meridianos assimétricos da córnea."
        ),
        (
            "A partir dos 40 a 45 anos de idade, quase todas as pessoas desenvolvem a chamada 'Presbiopia' (popularmente conhecida como 'vista cansada'), sentindo necessidade de afastar os textos para conseguir ler. Qual é a causa fisiológica da presbiopia?",
            [
                "Envelhecimento natural do cristalino, que perde sua elasticidade e flexibilidade, associado à perda gradual de força contrátil do músculo ciliar, prejudicando a acomodação para perto.",
                "Deformação súbita dos ossos da face que comprimem o globo ocular lateralmente.",
                "Perda irreversível de todos os bastonetes da retina responsável pela visão noturna.",
                "Secura do canal lacrimal que impede a lubrificação da esclera durante o piscar.",
                "Diminuição no número de neurônios do córtex occipital em noventa por cento."
            ],
            "A",
            "A presbiopia decorre da esclerose progressiva das fibras proteicas do cristalino com a idade: o cristalino perde a capacidade de aumentar sua convexidade na visão de perto, exigindo lentes convergentes de leitura."
        ),
        (
            "Para uma pessoa com mais de 45 anos que já possui miopia para enxergar de longe e desenvolve presbiopia para enxergar de perto, qual é a solução óptica moderna que permite enxergar com nitidez em todas as distâncias sem precisar trocar de óculos?",
            [
                "Lentes Multifocais (progressivas), que possuem transição contínua entre campos de visão de longe, intermediária e perto.",
                "Lentes Divergentes puras que aumentam o tamanho de todos os objetos à frente.",
                "Uso de óculos escuros de sol comuns que bloqueiam a radiação ultravioleta da lâmpada.",
                "Lentes Monofocais rígidas que não permitem focalizar a luz em nenhuma distância.",
                "Cirurgia para remoção de toda a retina humana e substituição por sensores mecânicos."
            ],
            "A",
            "Lentes multifocais progressivas combinam múltiplos poderes dióptricos sem linhas visíveis: a porção superior corrige a visão distante, a intermediária atende ao computador e a inferior atende à leitura próxima."
        ),
        (
            "Como é a imagem geométrica de um objeto externo formada pelo sistema óptico da córnea e cristalino sobre a retina de um olho humano vivo?",
            [
                "Real, invertida (de ponta-cabeça) e menor que o objeto.",
                "Virtual, direita (na mesma orientação) e maior que o objeto.",
                "Real, direita e gigantesca de tamanho infinito.",
                "Virtual, invertida e de cor cinza fosca uniforme.",
                "A imagem não se forma na retina mas sim no cristalino anterior."
            ],
            "A",
            "Sendo o olho um sistema de lentes convergentes, a imagem projetada sobre a retina é real, invertida e menor; o cérebro (córtex visual primário) desinverte a imagem durante o processamento neural consciente."
        ),
        (
            "O Daltonismo (discromatopsia) é uma anomalia genética na visão de cores. Qual estrutura microscópica da retina apresenta alteração nos indivíduos daltônicos (com maior frequência para a distinção entre vermelho e verde)?",
            [
                "Deficiência ou ausência funcional dos pigmentos de fotopsinas presentes em um ou mais tipos de Cones da retina.",
                "Destruição de todos os bastonetes por falta de vitamina C alimentar no sangue.",
                "Espessamento excessivo da esclera branca que impede a passagem de luz azul.",
                "Ausência total da córnea anterior desde a primeira semana após o nascimento.",
                "Acúmulo de gordura amarela no interior do humor aquoso que bloqueia as cores."
            ],
            "A",
            "O daltonismo decorre de mutações nos genes que codificam as opsinas dos cones sensíveis ao comprimento de onda longo (vermelho) ou médio (verde), localizados no cromossomo X, prejudicando a discriminação cromática."
        ),
        (
            "A Catarata é uma das principais causas reversíveis de cegueira no mundo, especialmente em pessoas idosas. O que ocorre no olho de um paciente com catarata?",
            [
                "Perda progressiva da transparência do cristalino, que se torna opaco e esbranquiçado, impedindo a passagem nítida da luz em direção à retina.",
                "Deslocamento mecânico da córnea para o interior da garganta através do esôfago.",
                "Rompimento espontâneo do nervo óptico com derramamento de sangue no cérebro.",
                "Transformação da íris em cartilagem mineralizada com dentes mastigatórios duros.",
                "Inchaço dos bastonetes que duplicam a visão noturna tornando o dia escuro."
            ],
            "A",
            "A catarata é a opacificação do cristalino decorrente da desnaturação e agregação de proteínas cristalinas; o tratamento é cirúrgico (facectomia com implante de lente intraocular artificial dobrável)."
        ),
        (
            "O Glaucoma é uma doença oftálmica grave e insidiosa que pode levar à perda visual irreversível caso não seja diagnosticada e tratada a tempo. O principal fator de risco modificável associado ao glaucoma é:",
            [
                "O aumento da Pressão Intraocular (PIO) decorrente do bloqueio na drenagem do humor aquoso, levando à compressão e morte progressiva das fibras do nervo óptico.",
                "A exposição a baixas temperaturas de inverno que congelam a lágrima no olho.",
                "O consumo de alimentos ricos em fibras vegetais que secam a córnea.",
                "A leitura prolongada de livros em ambientes iluminados por luz natural solar.",
                "O uso contínuo de óculos de sol que aumentam a acuidade visual das cores."
            ],
            "A",
            "No glaucoma, o desequilíbrio entre a produção e a drenagem do humor aquoso (pela malha trabecular) eleva a pressão intraocular acima de 21 mmHg, comprimindo e necrosando os axônios do nervo óptico."
        ),
        (
            "Na óptica oftálmica, a unidade de medida do poder de refração (vergência ou convergência) de uma lente corretiva de óculos, comumente chamada de 'grau', é a:",
            [
                "Dioptria (D), definida como o inverso da distância focal da lente expressa em metros (D = 1/f).",
                "Decibel (dB), que mede a intensidade sonora dos raios de luz sobre a pupila.",
                "Newton (N), que mede a força mecânica com que os óculos apoiam sobre o nariz.",
                "Caloria térmica (cal), que quantifica o calor transmitido pela lente aos olhos.",
                "Quilowatt-hora (kWh), que indica o consumo de energia elétrica das armações."
            ],
            "A",
            "A dioptria ($1\text{ D} = 1\text{ m}^{-1}$) quantifica a convergência ou divergência de uma lente: uma lente convergente com distância focal de $0{,}5\text{ metro}$ possui poder dióptrico de $+2{,}00\text{ dioptrias}$."
        )
    ]

    intermediarias = [
        (
            "A equação de conjugação de lentes delgadas (Equação de Gauss) é formalizada como $\\frac{1}{f} = \\frac{1}{p} + \\frac{1}{p'}$, onde $f$ é a distância focal, $p$ é a distância do objeto à lente e $p'$ é a distância da imagem à lente. Um objeto luminoso é posicionado a $50\\text{ cm}$ ($0{,}50\\text{ m}$) de uma lente convergente cuja distância focal é $f = +25\\text{ cm}$ ($+0{,}25\\text{ m}$). A que distância da lente ($p'$) a imagem real será projetada e focada?",
            [
                "A exatamente 50 cm do outro lado da lente (p' = +0,50 m).",
                "A 25 cm da lente formando-se no mesmo plano do foco principal.",
                "A 10 cm da lente com ampliação de duzentas vezes o tamanho original.",
                "No infinito óptico não sendo possível a formação de nenhuma imagem real.",
                "A 100 metros de distância com perda total de luminosidade e nitidez."
            ],
            "A",
            "Aplicando Gauss: $\\frac{1}{0{,}25} = \\frac{1}{0{,}50} + \\frac{1}{p'} \\implies 4 = 2 + \\frac{1}{p'} \\implies \\frac{1}{p'} = 2 \\implies p' = 0{,}50\\text{ m} = 50\\text{ cm}$. A imagem real e invertida forma-se a $50\\text{ cm}$."
        ),
        (
            "Um jovem de 16 anos consulta um oftalmologista e relata não conseguir enxergar com nitidez a lousa da sala de aula. O médico constata que seu Ponto Remoto (a máxima distância em que ele ainda enxerga sem esforço de acomodação) situa-se a apenas $50\\text{ cm}$ ($0{,}50\\text{ m}$) dos olhos. Para que ele enxergue nitidamente objetos situados no infinito ($p = \\infty$), qual deve ser a vergência (dioptria) da lente corretiva de contato a ser prescrita?",
            [
                "-2,00 dioptrias (lente divergente com f = -0,50 m).",
                "+2,00 dioptrias (lente convergente com f = +0,50 m).",
                "-0,50 dioptria (lente cilíndrica com eixo a zero grau).",
                "+4,00 dioptrias (lente bifocal de alta ampliação para perto).",
                "Zero dioptria demonstrando que a visão do estudante é perfeitamente normal."
            ],
            "A",
            "Para o míope enxergar no infinito, a lente divergente deve gerar uma imagem virtual no seu ponto remoto: $\\frac{1}{f} = \\frac{1}{\\infty} - \\frac{1}{0{,}50} = 0 - 2 = -2{,}00\\text{ D}$."
        ),
        (
            "Um paciente de 50 anos apresenta presbiopia avançada e seu Ponto Próximo recuou para $100\\text{ cm}$ ($1{,}00\\text{ m}$). Para realizar leitura confortável a uma distância padrão de $25\\text{ cm}$ ($0{,}25\\text{ m}$), qual deve ser a vergência (potência em dioptrias) da lente convergente receitada para seus óculos de leitura?",
            [
                "+3,00 dioptrias (lente convergente).",
                "-3,00 dioptrias (lente divergente).",
                "+1,00 dioptria (lente cilíndrica de eixo horizontal).",
                "-1,00 dioptria (lente plana de proteção contra poeira).",
                "+4,00 dioptrias (lente convexa de magnificação macroscópica)."
            ],
            "A",
            "A lente convergente deve conjugar um objeto em $p = 0{,}25\\text{ m}$ com uma imagem virtual no ponto próximo do olho ($p' = -1{,}00\\text{ m}$): $D = \\frac{1}{0{,}25} - \\frac{1}{1{,}00} = 4 - 1 = +3{,}00\\text{ D}$."
        ),
        (
            "A fototransdução é a cascata bioquímica através da qual a absorção de luz pelos fotorreceptores da retina é convertida em sinal elétrico. O que ocorre molecularmente nos bastonetes quando a luz incide sobre a molécula de Rodopsina?",
            [
                "A luz provoca a fotoisomerização do 11-cis-retinal em todo-trans-retinal, ativando a proteína G transducina e a fosfodiesterase (PDE), que degrada cGMP, fechando canais de Na+/Ca2+ e hiperpolarizando o fotorreceptor.",
                "A luz queima as moléculas de rodopsina transformando os bastonetes em tecido muscular estriado.",
                "Os canais de sódio abrem-se massivamente despolarizando a membrana e gerando faíscas ópticas no olho.",
                "A luz sintetiza glicose a partir de água do humor vítreo por fotossíntese animal direta.",
                "A rodopsina evapora do olho saindo pela pupila em forma de vapor colorido fluorescente."
            ],
            "A",
            "No escuro, os bastonetes estão despolarizados pela corrente de escuridão; a absorção de fótons ativa a rodopsina e transducina, ativando a PDE que hidrolisa cGMP: os canais de sódio fecham-se e a célula se hiperpolariza."
        ),
        (
            "Em relação à convergência neural na retina, por que a fóvea central possui uma acuidade visual (resolução espacial de detalhes) infinitamente superior à periferia da retina?",
            [
                "Na fóvea, cada cone individual conecta-se a uma única célula bipolar e a uma única célula ganglionar (relação 1:1 sem perda de resolução), enquanto na periferia centenas de bastonetes convergem para uma única célula ganglionar.",
                "Porque a fóvea é iluminada por uma lâmpada elétrica interna que não existe na periferia do olho.",
                "Porque os cones da fóvea possuem dentes de esmalte mineral que mastigam os fótons de luz solar.",
                "Porque a periferia da retina não é irrigada por sangue sendo composta por tecido ósseo morto.",
                "Porque o cérebro desliga a visão periférica toda vez que o indivíduo abre os dois olhos juntos."
            ],
            "A",
            "A relação 1:1 na fóvea central preserva a identidade de ponto a ponto no campo visual garantindo máxima acuidade espacial; na periferia, a alta somação convergente maximiza a sensibilidade à luz tênue às custas da nitidez."
        ),
        (
            "O reflexo fotomotor pupilar é o mecanismo reflexo que contrai a pupila quando uma fonte luminosa incide sobre o olho. Qual é o arco reflexo neurológico envolvido e por que a iluminação de um único olho contrai ambas as pupilas (reflexo consensual)?",
            [
                "O sinal aferente viaja pelo nervo óptico (II par) aos núcleos pré-tectais no mesencéfalo, que projetam bilateralmente para os núcleos parassimpáticos de Edinger-Westphal, disparando a contração de ambas as pupilas via nervo oculomotor (III par).",
                "O sinal viaja pelo nervo ciático até o calcanhar e retorna pelos ossos cranianos em poucos segundos.",
                "O olho iluminado contrai a pupila e o outro olho explode devido à pressão excessiva do humor aquoso.",
                "A contração pupilar decorre da atração magnética que a lâmpada exerce sobre o pigmento da íris.",
                "O reflexo pupilar é uma ação voluntária planejada exclusivamente pelo lobo frontal consciente."
            ],
            "A",
            "O sinal aferente óptico projeta-se bilateralmente nos núcleos pré-tectais do tronco encefálico e núcleos de Edinger-Westphal; axônios parassimpáticos eferentes do III par inervam o esfíncter pupilar de ambos os olhos."
        ),
        (
            "No quiasma óptico, localizado na base do encéfalo logo acima da glândula hipófise, as fibras que conduzem informações visuais sofrem um cruzamento anatômico parcial. Quais fibras cruzam e quais seguem do mesmo lado?",
            [
                "As fibras provenientes da metade nasal da retina de cada olho cruzam para o lado oposto (conduzindo a visão do campo temporal), enquanto as fibras da metade temporal da retina não cruzam e seguem ipsilateralmente.",
                "Todas as fibras de ambos os olhos cruzam completamente para o lado oposto sem exceção.",
                "Nenhuma fibra cruza o quiasma sendo um canal oco por onde circula apenas ar atmosférico.",
                "As fibras que detectam cores cruzam e as fibras que detectam preto e branco permanecem na córnea.",
                "O quiasma óptico é uma estrutura muscular que comanda a mastigação dos alimentos duros."
            ],
            "A",
            "Fibras da hemirretina nasal cruzam no quiasma (decussação óptica), projetando os campos visuais temporais contralaterais para o trato óptico oposto, permitindo a unificação binocular no córtex occipital."
        ),
        (
            "Um tumor benigno da hipófise (adenoma hipofisário) que cresça verticalmente em direção ao quiasma óptico comprime o centro do quiasma. Qual déficit característico de campo visual esse paciente apresentará?",
            [
                "Hemianopsia bitemporal (perda da visão da metade externa/temporal de ambos os campos visuais: 'visão em túnel').",
                "Cegueira total instantânea no olho direito mantendo o olho esquerdo perfeitamente normal.",
                "Perda exclusiva da visão de objetos que estejam pintados na cor azul marinho.",
                "Aumento extraordinário da visão noturna permitindo enxergar através de paredes grossas.",
                "Incapacidade de enxergar os próprios dedos das mãos com preservação da leitura distante."
            ],
            "A",
            "A compressão do centro do quiasma óptico lesa especificamente as fibras decussantes das hemirretinas nasais de ambos os olhos, as quais captam a luz dos campos visuais temporais laterais (hemianopsia bitemporal)."
        ),
        (
            "A cirurgia refrativa corneana a laser (como as técnicas LASIK e PRK) corrige definitivamente erros refrativos sem necessidade de óculos. Como o laser excimer atua na córnea para corrigir um paciente com Miopia?",
            [
                "Realiza a ablação e escultura microscópica precisa do estroma corneano central, aplanando a curvatura da córnea e diminuindo seu poder de convergência para posicionar o foco sobre a retina.",
                "Aumenta a curvatura da córnea tornando-a muito mais pontuda e convergente do que antes.",
                "Substitui a córnea humana por uma lente de vidro mineral colada com resina acrílica.",
                "Congela a córnea a duzentos graus negativos para endurecer o tecido transparente.",
                "Perfura a pupila para permitir que a luz entre diretamente na cavidade do crânio."
            ],
            "A",
            "Na miopia, o excimer laser vaporiza camadas nanométricas de colágeno no centro da córnea, aplanando sua curvatura óptica: ao reduzir a vergência corneana, o foco da imagem é deslocado para trás, sobre a retina."
        ),
        (
            "Em relação ao Astigmatismo regular, qual é a diferença geométrica entre os meridianos principais da córnea?",
            [
                "Os dois meridianos principais de curvatura máxima e mínima situam-se rigorosamente perpendiculares entre si (a 90 graus de diferença angular).",
                "Os meridianos cruzam-se em ângulos aleatórios variáveis que mudam a cada batimento cardíaco.",
                "Um meridiano é feito de osso compacto e o outro meridiano é composto por cartilagem hialina.",
                "A córnea não possui meridianos sendo perfeitamente esférica em todas as direções espaciais.",
                "O meridiano vertical desaparece durante a noite e reaparece ao amanhecer sob a luz do sol."
            ],
            "A",
            "No astigmatismo regular, os meridianos de maior e menor poder dióptrico formam um ângulo ortogonal de 90° entre si (ex: eixo a 90° e 180°), o que permite a correção óptica precisa por lentes cilíndricas."
        ),
        (
            "A Retinopatia Diabética é uma complicação microvascular crônica comum em pacientes com diabetes descompensado. Qual é a causa fisiopatológica primária das lesões e hemorragias que ameaçam a visão na retina?",
            [
                "A hiperglicemia crônica danifica as células endoteliais dos capilares da retina, provocando microaneurismas, extravasamento de plasma (edema macular) e hipóxia que induz neovascularização proliferativa frágil via VEGF.",
                "O açúcar dissolvido no sangue cristaliza-se formando pedras de doce que cortam os fotorreceptores da retina.",
                "A insulina atua destruindo o cristalino tornando o olho completamente impermeável à luz solar.",
                "Ocorre a transformação do humor vítreo em melaço espesso que bloqueia a passagem de impulsos elétricos.",
                "A retina perde a cor verde natural transformando-se em epitélio queratinizado idêntico à pele."
            ],
            "A",
            "A glicotoxicidade crônica destrói pericitos e capilares retinianos: a isquemia resultante estimula a liberação do fator angiogênico VEGF, que induz proliferação desordenada de neovasos frágeis que sangram na retina."
        ),
        (
            "A Degeneração Macular Relacionada à Idade (DMRI) afeta a visão central de leitura em idosos. Qual região anatômica da retina é primariamente destruída nessa condição e qual parte do campo visual é perdida?",
            [
                "Acomete a mácula lútea (e a fóvea central), provocando a perda da visão central de alta nitidez e leitura (escotoma central), preservando a visão periférica de orientação.",
                "Acomete exclusivamente a periferia da retina deixando o indivíduo com visão periférica perfeita e cegueira total.",
                "Destrói o cristalino transformando a lente ocular em um espelho plano que reflete todo o ar ambiente.",
                "Provoca a queima das pálpebras impedindo o fechamento dos olhos durante o sono noturno.",
                "Destrói a esclera branca permitindo que o sangue escorra continuamente para fora do bulbo ocular."
            ],
            "A",
            "A DMRI compromete a área macular fotossensível de cones: o paciente perde a visão central (dificuldade de ler, reconhecer rostos ou ver detalhes finos), embora mantenha a visão periférica de navegação espacial."
        ),
        (
            "O Descolamento de Retina é uma emergência oftalmológica aguda. O que ocorre anatômica e fisiologicamente nessa grave condição?",
            [
                "A camada neurossensorial da retina separa-se fisicamente do epitélio pigmentar da retina subjacente, privando os fotorreceptores de seu suprimento vascular coróideo, o que provoca morte celular rápida se não colada cirurgicamente.",
                "O olho se desprende da órbita óssea do crânio caindo sobre as bochechas do paciente.",
                "A retina transforma-se em cartilagem de crescimento ósseo fundindo-se com o osso frontal.",
                "Ocorre o congelamento instantâneo do humor aquoso que racha a córnea ao meio como vidro fino.",
                "O nervo óptico divide-se em dez nervos espinhais que inervam os músculos dos ombros e braços."
            ],
            "A",
            "A retina neural depende do Epitélio Pigmentar da Retina (EPR) e da coroide para nutrição, reciclagem de retinal e oxigenação; a separação mecânica acarreta isquemia retiniana aguda e necrose irreversível dos fotorreceptores."
        ),
        (
            "A visão tridimensional de profundidade e relevo espacial (Estereoscopia) na espécie humana é possibilitada primariamente porque:",
            [
                "Os olhos situam-se na face frontal separados por uma distância interpupilar média de 6 centímetros, captando imagens com ângulos ligeiramente desiguais (disparidade binocular) que o cérebro funde em uma cena 3D única.",
                "O olho direito enxerga exclusivamente no passado e o olho esquerdo enxerga o futuro simultaneamente.",
                "O cristalino humano emite pulsos de ondas de radar ecolocalizadoras semelhantes aos morcegos cavernícolas.",
                "A retina humana é formada por três camadas de ossos que vibram na presença de objetos distantes.",
                "Os olhos realizam rotação de trezentos e sessenta graus dentro da cabeça durante o estado de vigília."
            ],
            "A",
            "A visão binocular frontal com sobreposição de campos visuais gera disparidade retiniana: o córtex visual estriado (V1) e áreas visuais associativas processam as diferenças angulares relativas decodificando profundidade e relevo."
        ),
        (
            "No exame oftalmológico de rotina, a 'Tonometria de Aplanação de Goldmann' é um teste clínico fundamental realizado para medir qual parâmetro ocular vital?",
            [
                "A Pressão Intraocular (PIO), expressa em milímetros de mercúrio (mmHg), para rastreamento e controle do Glaucoma.",
                "A quantidade de açúcar glicosado secretado na lágrima durante momentos de tristeza.",
                "A espessura da pele das pálpebras superiores em micrômetros de colágeno denso.",
                "A temperatura do sangue que passa pelas artérias coronárias do músculo miocárdico.",
                "O comprimento exato dos ossos dos braços e pernas de crianças em fase de crescimento."
            ],
            "A",
            "O tonômetro de aplanação mede a força necessária para aplanar uma área calibrada da córnea (3,06 mm²), aferindo a pressão hidrostática intraocular (fisiologicamente entre 10 e 21 mmHg)."
        ),
        (
            "Em relação à acomodação do cristalino para a visão de perto em indivíduos jovens, o que ocorre com o músculo ciliar e com os ligamentos da zônula de Zinn?",
            [
                "O músculo ciliar contrai-se em direção ao centro, afrouxando a tensão dos ligamentos zonulares e permitindo que o cristalino aumente sua convexidade e poder convergente por elasticidade própria.",
                "O músculo ciliar relaxa completamente esticando os ligamentos e achatando o cristalino ao máximo.",
                "Os ligamentos da zônula quebram-se e são substituídos por novas fibras a cada minuto de leitura.",
                "O cristalino achata-se tornando-se uma lâmina fina côncava de poder divergente negativo.",
                "O músculo ciliar paralisa impedindo a dilatação da pupila sob a luz de lâmpadas incandescentes."
            ],
            "A",
            "Pela mecânica de Helmholtz: a contração do anel do músculo ciliar diminui seu diâmetro, aliviando a tração sobre as fibras da zônula; livre da tensão externa, a cápsula elástica do cristalino arredonda a lente aumentando o grau."
        ),
        (
            "Para que serve a lâmpada de fenda (Biomicroscópio) em um consultório oftalmológico?",
            [
                "Projetar um feixe luminoso em fenda com iluminação focal e magnificação óptica para examinar em detalhes as estruturas do segmento anterior (córnea, câmara anterior, íris e cristalino).",
                "Aquecer o olho do paciente para derreter a cera acumulada nas glândulas lacrimais.",
                "Emitir radiação gama de alta energia para destruir infecções bacterianas na retina profunda.",
                "Fotografar exclusivamente os ossos do crânio através de raios-X convencionais no escuro.",
                "Medir a velocidade da circulação sanguínea no interior dos pulmões através dos olhos."
            ],
            "A",
            "A lâmpada de fenda é o instrumento de biomicroscopia óptico padrão: combina luz focal colimada em fenda e microscópio binocular estereoscópico para inspecionar com altíssima resolução córnea, íris, cristalino e retina."
        ),
        (
            "O humor aquoso é produzido continuamente nos processos ciliares e drena para a circulação venosa na câmara anterior do olho. Qual é a principal via anatômica de escoamento do humor aquoso?",
            [
                "A Malha Trabecular e o Canal de Schlemm no ângulo iridocorneano da câmara anterior.",
                "O orifício do nervo óptico no fundo da retina em direção ao líquor cerebral.",
                "Os poros da pele da testa através de evaporação de suor salgado durante o dia.",
                "O canal lacrimal que escorre o humor aquoso diretamente para dentro do nariz.",
                "As veias dos braços que sugam o líquido do olho através de bombas mecânicas."
            ],
            "A",
            "Cerca de 80 a 90% do humor aquoso drena pela via convencional: passa pela pupila, atinge a malha trabecular no ângulo da câmara anterior, penetra no Canal de Schlemm e deságua nas veias episclerais."
        ),
        (
            "Por que pessoas com olhos claros (azuis ou verdes) costumam relatar maior sensibilidade à luz solar intensa (fotofobia) do que pessoas com olhos castanhos escuros?",
            [
                "Porque a íris clara contém menor quantidade de pigmento melanina em seu estroma anterior, permitindo que uma fração maior de luz difusa atravesse a íris além da pupila, sobrecarregando a retina.",
                "Porque os olhos azuis não possuem cones ou bastonetes no interior da fóvea central.",
                "Porque a córnea dos olhos claros queima os raios solares transformando luz em calor térmico.",
                "Porque a pupila de pessoas com olhos verdes permanece permanentemente dilatada sem contração.",
                "Porque a melanina dos olhos castanhos produz oxigênio gasoso que resfria a câmara vítrea."
            ],
            "A",
            "A melanina na íris atua como uma cortina opaca que bloqueia a transmissão de luz difusa: em íris com baixa densidade de melanina, a luz transilumina o estroma, aumentando o ofuscamento visual e a fotofobia."
        ),
        (
            "Em uma receita oftálmica, o termo 'Adição' (+2,50 D, por exemplo) refere-se especificamente a:",
            [
                "O poder dióptrico convergente adicional somado à graduação de longe para permitir a focalização nítida na distância de leitura (correção da presbiopia).",
                "O número de novos pares de óculos que o paciente deve comprar no mesmo ano civil.",
                "A quantidade de sal que deve ser colocada na comida para fortalecer os músculos dos olhos.",
                "O valor financeiro adicional a ser pago pela consulta médica oftalmológica especializada.",
                "A ampliação telescópica necessária para enxergar objetos situados na superfície da Lua."
            ],
            "A",
            "A 'Adição' é a diferença de poder refrativo entre a correção de longe e a de perto: representa a força dióptrica positiva necessária para compensar a perda de acomodação do cristalino na presbiopia."
        )
    ]

    dificeis = [
        (
            r"A biofísica da fototransdução nos bastonetes da retina humana é um modelo clássico de cascata enzimática de amplificação quântica molecular. No escuro, canais catiônicos permeáveis a $\text{Na}^+$ e $\text{Ca}^{2+}$ na membrana do segmento externo (canais $\text{CNG}$) são mantidos permanentemente abertos pela ligação contínua de guanosina monofosfato cíclico ($\text{cGMP}$), sustentando o potencial de repouso despolarizado de escuridão ($V_m \approx -40\text{ mV}$) e uma liberação tônica contínua de glutamato na fenda sináptica. A absorção de um único fóton por uma molécula de **Rodopsina** converte o cromóforo $11\text{-cis-retinal}$ em **todo-$trans$-retinal**, gerando a Metarrodopsina II ativa ($\text{R}^*$). Essa molécula ativa catalisa a ativação de cerca de $500\text{ moléculas}$ da proteína heterotrimérica **Transducina** ($\text{G}_t$), cuja subunidade $\text{G}\alpha_t\text{-GTP}$ ativa a enzima **Fosfodiesterase de cGMP** ($\text{PDE6}$). A PDE6 hidrolisa mais de $10^5\text{ moléculas de cGMP por segundo}$ em $5'\text{-GMP}$. Explique o evento biofísico elétrico transmembrana decorrente do desmoronamento da concentração de cGMP citosólico (fechamento dos canais CNG e hiperpolarização de até $-70\text{ mV}$), e fundamente por que essa hiperpolarização diminui a liberação de glutamato na sinapse com as células bipolares, decodificando a luz no sistema nervoso através de uma resposta elétrica hiperpolarizante em vez de despolarizante.",
            [
                r"A quebra enzimática acelerada do cGMP esgota os níveis citosólicos do nucleotídeo, forçando o fechamento em massa dos canais catiônicos CNG; o bloqueio da entrada de Na+ e Ca2+ associado ao efluxo contínuo de K+ no segmento interno hiperpolariza a membrana para -70 mV, fechando canais de cálcio voltagem-dependentes pré-sinápticos e cessando a liberação de glutamato, o que desinibe as células bipolares de centro-on.",
                "A degradação do cGMP abre canais de ferro que despolarizam o bastonete para mais de duzentos milivolts positivos.",
                "A hiperpolarização queima a rodopsina transformando todo o retinal em cinzas de grafite condutor de eletricidade.",
                "O fotorreceptor despolariza-se na presença de luz liberando toneladas de glutamato tóxico que destrói a retina.",
                "Os canais CNG transportam exclusivamente moléculas gasosas de oxigênio dispensando o uso de íons minerais."
            ],
            "A",
            r"A Biofísica do Silenciamento Catiônico e a Hiperpolarização por Fótons: No segmento externo do bastonete no escuro, uma densa corrente de influxo contínuo de cátions ($\text{Na}^+$ e $\text{Ca}^{2+}$) flui através dos canais ativados por nucleotídeos cíclicos (**canais CNG**). Essa 'Corrente de Escuridão' mantêm o potencial intracelular em $-40\text{ mV}$, sustentando a abertura contínua de canais de cálcio do tipo L nos terminais axônicos (esférulas) e uma secreção ininterrupta de vesículas do neurotransmissor **Glutamato**. Quando o fóton isomeriza o retinal e ativa a rodopsina: cada molécula de PDE6 ativada pela transducina cliva cGMP na velocidade colossal de $k_{\text{cat}} \approx 2.000\text{ s}^{-1}$. A concentração citoplasmática livre de $\text{cGMP}$ despenca de cerca de $4\text{ }\mu\text{mol/L}$ para valores submicromolares em milissegundos. Conforme o cGMP se dissocia cooperativamente de suas subunidades regulatórias, os canais CNG fecham-se hermeticamente. Como os canais retificadores de potássio dependentes de voltagem ($\text{K}_V$) no segmento interno continuam abertos permitindo o efluxo ininterrupto de cargas positivas de $\text{K}^+$, a célula perde cargas positivas e sua membrana sofre uma imediata e pronunciada **Hiperpolarização Elétrica**, atingindo de $-65\text{ a } -70\text{ mV}$.",
            r"A Lógica Invertida da Sinapse Retiniana e a Desinibição das Células On: Essa hiperpolarização voltagem-dependente fecha os canais de cálcio dependentes de voltagem ($\text{Ca}_V1.4$) localizados na fita sináptica pré-sináptica do bastonete: a exocitose de glutamato despenca para quase zero. Essa redução na secreção do neurotransmissor constitui o sinal biológico universal que decodifica a presença de luz. O sistema visual humano opera por uma 'lógica neural invertida': o fotorreceptor não dispara potenciais de ação nem libera mais transmissor no claro; ele sinaliza a chegada da luz *cessando a liberação de seu sinal tônico de escuridão*. Na retina intermediária, as **Células Bipolares de Centro-On** expressam receptores metabotrópicos de glutamato do tipo **mGluR6** acoplados à proteína $\text{G}_o$. No escuro, o glutamato atracava no receptor mGluR6, fechando canais catiônicos TRPM1 e mantendo a célula bipolar inibida e hiperpolarizada. Na luz, com a retirada do glutamato pelo fotorreceptor hiperpolarizado: o receptor mGluR6 desliga-se, os canais TRPM1 abrem-se espontaneamente e a célula bipolar despolariza-se (*Desinibição Sináptica*), transmitindo a informação luminosa para as células ganglionares do nervo óptico com altíssima fidelidade e amplificação de sinal."
        ),
        (
            r"Um paciente jovem de 18 anos procura atendimento médico oftalmológico queixando-se de visão progressivamente embaçada para longe, sendo diagnosticado com Miopia axial pura. No exame refrativo com colírio cicloplégico (paralisia completa da acomodação ciliar), verifica-se que o **Ponto Remoto** do olho direito situa-se a exatamente $d_R = 40\text{ cm}$ ($0{,}40\text{ m}$) de distância da córnea e seu Ponto Próximo está em $d_P = 10\text{ cm}$ ($0{,}10\text{ m}$). Calcule o poder dióptrico exato da lente esférica delgada de contato ($D_{\text{contato}}$) que deve ser posicionada sobre a córnea para que o olho em repouso focalize objetos no infinito ($p = \infty$) perfeitamente sobre a retina, e deduza a compensação necessária pela **Fórmula de Bobert para Distância Vértice** ($D_{\text{óculos}} = \frac{D_{\text{contato}}}{1 - d_v \cdot D_{\text{contato}}}$) se o paciente optar por óculos de grau montados em armação cuja lente fique afastada a uma distância vértice de $d_v = 12\text{ mm}$ ($0{,}012\text{ m}$) da superfície corneana.",
            [
                r"A lente de contato necessária é de D = -2,50 dioptrias; para óculos com distância vértice de 12 mm, a lente deve ser compensada para D_óculos = -2,43 dioptrias (aproximadamente -2,50 D na prática clínica), pois quanto mais uma lente divergente se afasta do olho, maior deve ser sua distância focal (menor poder absoluto) para manter a imagem no mesmo plano anatômico do ponto remoto.",
                "A lente de contato necessária é de +4,00 dioptrias convergentes para reading de perto.",
                "A dioptria para miopia calculada é de zero dioptrias demonstrando emetropia anatômica.",
                "A distância vértice afasta o foco para dentro do cérebro perfurando o lobo occipital.",
                "A lente de óculos deve ter dioptria de -50 graus para compensar a gravidade da cabeça."
            ],
            "A",
            r"Cálculo estequiométrico do Poder Dióptrico da Lente de Contato ($D_{\text{contato}}$): Para que o olho míope focalize um objeto situado no infinito óptico ($p \rightarrow \infty$) sem esforço de acomodação ciliar, a lente corretiva deve gerar uma imagem virtual desse objeto exatamente sobre o seu Ponto Remoto anatômico ($p' = -d_R = -0{,}40\text{ m}$). Pela Equação de Gauss: $D_{\text{contato}} = \frac{1}{f} = \frac{1}{p} + \frac{1}{p'} = \frac{1}{\infty} - \frac{1}{0{,}40} = 0 - 2{,}50 = -2{,}50\text{ Dioptrias}$. Sendo uma lente divergente de poder negativo de $-2{,}50\text{ D}$.",
            r"Compensação pela Distância Vértice na armação de Óculos: Quando a lente é montada em uma armação de óculos, o centro óptico da lente não repousa diretamente sobre o filme lacrimal da córnea, mas a uma distância física de separação denominada Distância Vértice ($d_v = 12\text{ mm} = 0{,}012\text{ m}$). Para que os raios emergentes continuem atingindo o ponto remoto a $40\text{ cm}$ da córnea, a distância focal da lente de óculos em relação à sua própria posição deve ser: $f_{\text{óculos}} = - (d_R - d_v) = - (0{,}40\text{ m} - 0{,}012\text{ m}) = -0{,}388\text{ m}$. Pela relação de equivalência de Bobert: $D_{\text{óculos}} = \frac{D_{\text{contato}}}{1 - d_v \cdot D_{\text{contato}}} = \frac{-2{,}50}{1 - (0{,}012 \times (-2{,}50))} = \frac{-2{,}50}{1 - (-0{,}030)} = \frac{-2{,}50}{1{,}03} \approx -2{,}427\text{ D} \approx -2{,}43\text{ D}$. Em dioptrias negativas mais elevadas (ex: miopia de $-8{,}00\text{ D}$), essa diferença torna-se brutalmente crítica: a lente de contato exige $-8{,}00\text{ D}$, enquanto os óculos necessitam de apenas $-7{,}30\text{ D}$. Esse princípio óptico fundamenta por que uma receita de óculos NUNCA pode ser copiada diretamente para lentes de contato sem o devido recálculo de compensação da distância vértice efetuado pelo especialista."
        ),
        (
            r"Um paciente de 55 anos queixa-se de astenopia (cansaço ocular), cefaleia frontal e incapacidade de ler a distâncias menores que $80\text{ cm}$ ($0{,}80\text{ m}$). O exame oftalmológico revela que o indivíduo possui emetropia para longe ($D_{\text{longe}} = 0{,}00\text{ D}$), mas seu Ponto Próximo recuou para $d_P = 80\text{ cm}$ devido à presbiopia senil. Calcule a amplitude de acomodação residual do cristalino desse paciente em dioptrias ($\text{Amp} = \frac{1}{d_P}$), determine o poder dióptrico exato da lente convergente que deve ser adicionada aos seus óculos para que ele consiga ler confortavelmente a uma distância ergonômica padrão de $p = 25\text{ cm}$ ($0{,}25\text{ m}$), e fundamente a **Regra de Meia Reserva Acomodativa** (regra de conforto visual de Sheard), que postula que um indivíduo só consegue manter leitura sustentada por horas sem fadiga muscular se não utilizar mais do que $50\%$ de sua amplitude de acomodação total.",
            [
                r"A amplitude residual do cristalino é de apenas 1,25 D; pela equação de Gauss pura, a adição estrita seria de +2,75 D (1/0,25 - 1/0,80 = 4,00 - 1,25); aplicando a Regra da Reserva de Conforto de Sheard onde o paciente gasta apenas metade de sua amplitude (0,625 D), a adição prescrita em consultório situa-se confortavelmente em +2,50 a +2,75 dioptrias positivas.",
                "A amplitude acomodativa é de dez dioptrias e o paciente não necessita de nenhuma lente para leitura.",
                "A adição deve ser de sinal negativo (-4,00 D) para forçar o cristalino a quebrar fibras de colágeno.",
                "A presbiopia deve ser corrigida com lentes cilíndricas de eixo a 45 graus sem componente esférico.",
                "O ponto próximo independe da idade mantendo-se em cinco centímetros durante toda a vida humana."
            ],
            "A",
            r"Cálculo estequiométrico da Amplitude Acomodativa Residual: Para um indivíduo emétrope em repouso para o infinito ($p_{\infty} \rightarrow \infty$, vergência de $0\text{ D}$), a amplitude de acomodação total desenvolvida pelo complexo músculo ciliar-cristalino corresponde ao inverso da distância do Ponto Próximo: $\text{Amp} = \frac{1}{d_P} = \frac{1}{0{,}80\text{ m}} = 1{,}25\text{ Dioptrias}$. Pela curva biométrica clássica de Donders: na infância um jovem exibe amplitude de até $14\text{ D}$ (ponto próximo a $7\text{ cm}$); aos 55 anos, o enrijecimento das fibras cristalinas colapsa essa amplitude para míseras $1{,}25\text{ D}$.",
            r"Dedução da Adição óptica e a Regra de Conforto de Sheard: Para focar uma página de livro a $p = 25\text{ cm} = 0{,}25\text{ m}$, a demanda dióptrica total imposta pelo objeto é: $D_{\text{demanda}} = \frac{1}{p} = \frac{1}{0{,}25\text{ m}} = +4{,}00\text{ Dioptrias}$. Se o paciente utilizar todo o seu esforço acomodativo residual ($1{,}25\text{ D}$), o déficit refrativo matemático absoluto será: $\text{Adição}_{\text{mínima}} = D_{\text{demanda}} - \text{Amp} = 4{,}00\text{ D} - 1{,}25\text{ D} = +2{,}75\text{ D}$. Contudo, na fisiologia neuromuscular oftálmica vigora a *Regra de Conforto de Sheard*: o músculo ciliar entra em fadiga espástica e astenopia severa se for mantido em contração máxima contínua de $100\%$ de sua capacidade; para leitura prolongada confortável, o indivíduo deve manter pelo menos metade ($50\%$) de sua amplitude em reserva elástica, consumindo no máximo $\frac{\text{Amp}}{2} = \frac{1{,}25}{2} = 0{,}625\text{ D}$. A adição clínica ideal para conforto diário será: $\text{Adição} = D_{\text{demanda}} - \frac{\text{Amp}}{2} = 4{,}00\text{ D} - 0{,}625\text{ D} = +3{,}375\text{ D}$ para $25\text{ cm}$, ou convenientemente calibrada para a distância usual de trabalho de $33-40\text{ cm}$ ($D_{\text{demanda}} = 2{,}50\text{ a } 3{,}00\text{ D}$), resultando na clássica prescrição de **Adição de $+2{,}25\text{ a } +2{,}50\text{ Dioptrias}$** presente nas receitas de pacientes nessa faixa etária."
        ),
        (
            r"O **Conoide de Sturm** é a figura geométrica tridimensional formada pela refração da luz através de um sistema óptico com **Astigmatismo Regular**, no qual os dois meridianos principais ortogonais possuem raios de curvatura e poderes refrativos desiguais. Em um olho com astigmatismo miópico composto: o meridiano vertical ($90^\circ$) possui poder dióptrico de $+45{,}00\text{ D}$ e o meridiano horizontal ($180^\circ$) possui poder de $+43{,}00\text{ D}$, gerando uma diferença refrativa de astigmatismo de $2{,}00\text{ dioptrias}$. Os raios luminosos convergem formando duas linhas focais perpendiculares distintas separadas pelo **Intervalo de Sturm**. No ponto médio dióptrico entre as duas linhas focais forma-se o **Círculo de Menor Confusão**, onde a seção transversal do feixe atinge diâmetro mínimo circular e a imagem retiniana atinge a melhor nitidez possível na ausência de correção. Explique a óptica geométrica da lente corretiva esferocilíndrica necessária para fechar o Conoide de Sturm colapsando as duas linhas focais em um único ponto focal estigmático perfeito sobre a retina, e demonstre o procedimento matemático de **Transposição de Cilindro** para converter a fórmula oftálmica em cilindro negativo: $+1{,}00\text{ D esf } -2{,}00\text{ D cil a } 90^\circ$ em sua notação equivalente em cilindro positivo.",
            [
                r"A lente esferocilíndrica compensa a diferença entre os meridianos adicionando poder dióptrico exclusivamente no eixo assimétrico, colapsando as duas linhas focais e o Círculo de Menor Confusão em um ponto focal único sobre a retina; pela transposição de cilindro: soma-se o cilindro à esfera (+1,00 + (-2,00) = -1,00 D esf), inverte-se o sinal do cilindro (+2,00 D cil) e gira-se o eixo em 90 graus (90 + 90 = 180°), obtendo a fórmula equivalente: -1,00 D esf +2,00 D cil a 180°.",
                "O conoide de Sturm é um músculo estriado que gira o globo ocular dentro da órbita óssea.",
                "A transposição de cilindro consiste em multiplicar o grau da lente pelo peso corporal do paciente.",
                "O círculo de menor confusão é um defeito incurável que provoca cegueira total para cores frias.",
                "No astigmatismo a luz não sofre refração viajando em linha reta através do osso da testa."
            ],
            "A",
            r"A geometria óptica do Conoide de Sturm e o Círculo de Menor Confusão: Quando um feixe cilíndrico de raios paralelos atravessa uma superfície óptica tórica com astigmatismo regular: o meridiano de maior poder refrativo (o meridiano mais curvo, vertical a $90^\circ$) desvia os raios com maior vigor, formando a *Primeira Linha Focal* anterior horizontal. Mais adiante, os raios que cruzaram o meridiano de menor poder (horizontal a $180^\circ$) convergem formando a *Segunda Linha Focal* posterior vertical. O espaço axial tridimensional compreendido entre essas duas linhas focais é o **Intervalo Focal de Sturm**. Entre essas duas linhas focais mutuamente perpendiculares, a seção transversal do feixe transita de uma elipse horizontal para uma elipse vertical; no ponto intermediário onde as divergências parciais se equivalem, a seção transversal adota formato rigorosamente circular: o **Círculo de Menor Confusão**. Para que o olho consiga formar uma imagem pontual perfeita (*estigmática*), as duas linhas focais devem ser aproximadas até que o Intervalo de Sturm colapse a zero sobre a retina.",
            r"A Álgebra Oftálmica da Transposição de Fórmulas Esferocilíndricas: Na prática oftalmológica e óptica, uma lente para astigmatismo pode ser descrita matematicamente em duas convenções de cilindro: notação em cilindro negativo (padrão preferido por oftalmologistas) ou notação em cilindro positivo (padrão tradicional de optometristas e laboratórios ópticos). As duas prescrições representam a mesmíssima lente física tridimensional. A regra matemática universal de **Transposição** executa três passos lógicos sequenciais: 1) *Nova Esfera:* é a soma algébrica simples da esfera original com o cilindro original: $D_{\text{esf,novo}} = D_{\text{esf}} + D_{\text{cil}} = (+1{,}00) + (-2{,}00) = -1{,}00\text{ D}$; 2) *Novo Cilindro:* inverte-se o sinal aritmético do valor cilíndrico mantendo seu módulo idêntico: $D_{\text{cil,novo}} = - (D_{\text{cil}}) = - (-2{,}00) = +2{,}00\text{ D}$; 3) *Novo Eixo:* gira-se o eixo em exatamente **$90^\circ$** (se o eixo original for $\le 90^\circ$, soma-se $90^\circ$; se for $> 90^\circ$, subtrai-se $90^\circ$): $\theta_{\text{novo}} = 90^\circ + 90^\circ = 180^\circ$. A fórmula resultante transposta é: **$-1{,}00\text{ D esf } +2{,}00\text{ D cil a } 180^\circ$**. Ambas as prescrições exercem exatamente $+1{,}00\text{ D}$ de convergência no meridiano de $90^\circ$ e $-1{,}00\text{ D}$ no meridiano de $180^\circ$, neutralizando com perfeição a assimetria corneana e garantindo que o Círculo de Menor Confusão seja compactado em um ponto focal perfeito sobre a fóvea retiniana."
        ),
        (
            r"O **Ciclo Visual do Retinoide** (Ciclo de Wald) é a via metabólica celular enzimática contínua compartilhada entre as células fotorreceptoras (bastonetes e cones) e a monocamada adjacente do **Epitélio Pigmentar da Retina** (EPR), essencial para a regeneração contínua do cromóforo fotossensível. Após a absorção de um fóton, o $11\text{-cis-retinal}$ é fotoisomerizado em todo-$trans$-retinal, desaloja-se da opsina e é reduzido no citoplasma do fotorreceptor pela enzima retinol desidrogenase em **todo-$trans$-retinol** (Vitamina A livre). Esse retinol é exportado para o interior das células do EPR mediado pela proteína carreadora $\text{IRBP}$. No EPR, o todo-$trans$-retinol é esterificado pela lecitina-retinol aciltransferase ($\text{LRAT}$) em éster de retinil, o qual é isomerizado e clivado de volta em **$11\text{-cis-retinol}$** pela enzima isomero-hidrolase transmembrana **RPE65**. Descreva as consequências clínicas da mutação com perda de função homozigota no gene **RPE65** no desencadeamento da **Amaurose Congênita de Leber** (LCA2, que causa cegueira noturna grave e perda visual precoce na infância) e explique o mecanismo inovador de terapia gênica com vetor viral adenoassociado recombinante (**Voretigene Neparvovec / Luxturna**) que restaura o ciclo visual e a visão de pacientes portadores dessa mutação.",
            [
                r"A mutação no gene RPE65 inativa a enzima isomero-hidrolase impedindo a conversão de todo-trans em 11-cis-retinal, bloqueando o ciclo visual e provocando morte degenerativa de fotorreceptores na Amaurose de Leber; a terapia gênica com Luxturna injeta cópias funcionais do gene RPE65 sob a retina via vetor AAV2, restaurando a síntese enzimática de RPE65 e a regeneração contínua de 11-cis-retinal, resgatando a sensibilidade visual à luz.",
                "A mutação no gene RPE65 transforma a retina em epitélio de pele com pelos e unhas queratinizadas.",
                "O voretigene neparvovec é um comprimido de ferro mineral que cura a catarata sem tocar na retina.",
                "A amaurose congênita de Leber ocorre exclusivamente em pessoas que consomem excesso de cenoura crua.",
                "O ciclo visual de Wald ocorre no interior dos ossos do quadril sendo transportado ao olho pelas artérias."
            ],
            "A",
            r"A bioquímica da regeneração do cromóforo pela isomero-hidrolase RPE65 no EPR: O fotorreceptor retinal é termodinamicamente incapaz de isomerizar o todo-$trans$-retinol de volta para a conformação ativa $11\text{-cis-retinal}$ por conta própria: ele depende estritamente da colaboração metabólica simbiótica do **Epitélio Pigmentar da Retina** ($\text{EPR}$). No lúmen do retículo endoplasmático liso das células do EPR opera a enzima chave de todo o ciclo visual: a **RPE65** (uma isomero-hidrolase de $65\text{ kDa}$ dependente de ferro $\text{Fe}^{2+}$). A RPE65 executa uma reação bioquímica desafiadora: quebra a ligação éster do palmitato de todo-$trans$-retinil e utiliza a energia de hidrólise para isomerizar simultaneamente a fita carbônica conjugada, forjando o esteroisômero de alta energia $11\text{-cis-retinol}$. Este é subsequentemente oxidado a $11\text{-cis-retinal}$, que é transportado de volta pela proteína $\text{IRBP}$ através da matriz intercelular até o segmento externo do bastonete, recombinando-se com a opsina descarregada para formar nova Rodopsina funcional pronta para captar novos fótons.",
            r"Fisiopatologia da Amaurose de Leber (LCA2) e a Revolução da Terapia Gênica Luxturna: Mutações autossômicas recessivas com perda de função no gene *RPE65* (responsáveis pela Amaurose Congênita de Leber tipo 2, $\text{LCA2}$) geram enzimas truncadas e inativas: o EPR torna-se incapaz de sintetizar $11\text{-cis-retinal}$. Privados de seu cofator cromóforo, os bastonetes e cones permanecem em estado de 'fome molecular fotoquímica crônica': as opsinas vazias geram sinalização de ruído constitutivo e o ciclo de captação luminosa entra em pane. Desde o nascimento, a criança apresenta nictalopia profunda (cegueira noturna completa), nistagmo sensorial errático e perda visual progressiva por apoptose degenerativa de fotorreceptores. Em 2017, o desenvolvimento do **Voretigene Neparvovec** (**Luxturna**) marcou o primeiro tratamento de terapia gênica *in vivo* aprovado pela FDA e ANVISA na história da medicina: através de uma microcirurgia de vitrectomia via *pars plana*, uma suspensão contendo vetores de **Vírus Adenoassociado sorotipo 2 recombinante** ($\text{AAV2}$) carregando o cDNA do gene humano funcional *RPE65* sob o controle de um promotor ubíquo é injetada no espaço sub-retiniano (entre o EPR e os fotorreceptores). Os capsídeos virais transduzem com altíssima especificidade as células do epitélio pigmentar: os núcleos do EPR passam a transcrever e traduzir moléculas normais e estáveis da enzima RPE65. Em poucas semanas, o ciclo visual é reativado: o EPR retoma a síntese de $11\text{-cis-retinal}$ e abastece os bastonetes sobreviventes. Crianças previamente cegas recuperam a sensibilidade à luz em ambientes escuros, passam a navegar autonomamente em labirintos de obstáculos e resgatam a visão funcional, comprovando a plasticidade regenerativa da bioquímica retiniana."
        ),
        (
            r"O processamento espacial de contraste de bordas e luminosidade na retina humana baseia-se na organização concêntrica dos campos receptivos com arquitetura de **Centro-Cercania Antagônica** (*Center-Surround Antagonism*), descoberta por Stephen Kuffler e Horace Barlow. Uma célula bipolar de **Centro-On** despolariza-se vigorosamente quando um foco pontual de luz atinge o centro de seu campo receptivo, mas é profundamente hiperpolarizada (inibida) se a luz incidir sobre a cercania periférica anular concêntrica circundante. O centro do campo é formado pela conexão direta sináptica vertical com os cones centrais, mediada pelo receptor metabotrópico de glutamato **mGluR6**. Explique como a via horizontal lateral — mediada pela rede de **Células Horizontais** interconectadas por gap junctions que secretam o neurotransmissor inibitório **GABA** de volta sobre os pedículos dos cones vizinhos — estabelece a **Inibição Lateral**, fundamentando a importância computacional desse mecanismo para a amplificação de contraste e detecção de bordas anatômicas visuais no mundo físico.",
            [
                r"A iluminação da cercania hiperpolariza cones periféricos que diminuem o glutamato sobre as células horizontais; menos ativadas, as células horizontais reduzem a liberação inibitória de GABA sobre o cone central, permitindo que este se despolarize e libere mais glutamato sobre a célula bipolar de centro-on, inibindo-a via mGluR6; essa inibição lateral cancela respostas a iluminação difusa uniforme e amplifica matematicamente o contraste nas bordas de transição de luz e sombra.",
                "As células horizontais queimam os cones periféricos com ácido gástrico para impedir a passagem de cores.",
                "O antagonismo centro-cercania ocorre porque a retina gira dentro do olho para desviar de sombras.",
                "A inibição lateral é um defeito óptico que cega o indivíduo sempre que ele olha para uma folha de papel.",
                "O receptor mGluR6 é um canal de cálcio que emite pulsos de calor para aquecer a fóvea central no inverno."
            ],
            "A",
            r"A biofísica vertical da via Centro-On e Centro-Off: Cada fotorreceptor cone no centro do campo receptivo estabelece sinapses paralelas divergentes com dois tipos fundamentais de células bipolares retinianas: 1) Células Bipolares *Centro-Off*: expressam receptores ionotrópicos de glutamato $\text{AMPA/Kainato}$; quando a luz atinge o centro, o cone hiperpolariza-se e reduz o glutamato: os canais AMPA fecham-se e a célula bipolar Off hiperpolariza-se; 2) Células Bipolares *Centro-On*: expressam receptores metabotrópicos $\text{mGluR6}$ acoplados à proteína $\text{G}_o$; a redução de glutamato pelo cone central alivia o fechamento dos canais $\text{TRPM1}$: a célula bipolar On despolariza-se e excita as células ganglionares On correspondentes.",
            r"A Inibição Lateral mediada por Células Horizontais e a Amplificação de Bordas: A arquitetura antagonista da cercania (*Surround*) é construída pela via lateral das **Células Horizontais**. As células horizontais são interneurônios GABAérgicos cujos longos dendritos ramificam-se lateralmente na camada plexiforme externa, recebendo sinapses excitatórias de dezenas de cones periféricos vizinhos e fazendo sinapses inibitórias de feedback direto de volta sobre as terminações sinápticas dos cones. Quando uma iluminação anular atinge a *cercania periférica*: os cones periféricos hiperpolarizam-se e reduzem a liberação de glutamato sobre a célula horizontal; a célula horizontal hiperpolariza-se e **reduz sua liberação inibitória de GABA** sobre o pedículo do cone central. Desinibido da inibição por GABA, o cone central despolariza-se e passa a secretar mais glutamato sobre a célula bipolar de centro-on: os receptores mGluR6 são ativados e a célula bipolar de centro-on hiperpolariza-se. A estimulação da cercania anula exatamente a estimulação do centro. Se uma luz homogênea e difusa cobrir todo o campo receptivo (centro + cercania): as respostas antagônicas cancelam-se quase que perfeitamente e a célula ganglionar praticamente não dispara potenciais de ação. Contudo, se uma **borda de contraste** (a fronteira nítida entre uma região clara e uma escura) cruzar o limite entre o centro e a cercania: a assimetria na inibição lateral dispara uma salva monumental de potenciais de ação nas células ganglionares. O olho humano não foi projetado pela evolução para medir a luminância absoluta do ambiente em lux ou candelas; ele opera como um sofisticado computador de derivadas matemáticas espaciais de segunda ordem que amplifica e realça descontinuidades, bordas, sombras e contornos de objetos, sem o qual o reconhecimento de formas tridimensionais no espaço seria impossível."
        ),
        (
            r"A hidrodinâmica do Humor Aquoso no segmento anterior do olho e a regulação biofísica da Pressão Intraocular (PIO) no glaucoma apoiam-se na **Equação de Goldmann**: $P_{\text{IO}} = \frac{F - U}{C} + P_{\text{EV}}$, onde $P_{\text{IO}}$ é a pressão intraocular estática (fisiologicamente de $10\text{ a } 21\text{ mmHg}$), $F$ é a taxa de secreção ativa de humor aquoso pelos processos ciliares (aproximadamente $2{,}5\text{ }\mu\text{L/min}$), $U$ é o fluxo de escoamento não convencional pela via uveoescleral (cerca de $0{,}3-0{,}5\text{ }\mu\text{L/min}$), $C$ é a facilidade de escoamento convencional através da Malha Trabecular e Canal de Schlemm ($C \approx 0{,}25\text{ }\mu\text{L}/(\text{min}\cdot\text{mmHg})$) e $P_{\text{EV}}$ é a pressão venosa episcleral das veias de drenagem ($P_{\text{EV}} \approx 8-10\text{ mmHg}$). Em um paciente portador de **Glaucoma Primário de Ângulo Aberto** (GPAA), o acúmulo patológico de glicosaminoglicanos sulfatados e matriz na malha justacanalicular trabecular colapsa a facilidade de escoamento para apenas $20\%$ do valor normal ($C' = 0{,}05\text{ }\mu\text{L}/(\text{min}\cdot\text{mmHg})$), mantendo a produção $F = 2{,}5\text{ }\mu\text{L/min}$, $U = 0{,}5\text{ }\mu\text{L/min}$ e $P_{\text{EV}} = 10\text{ mmHg}$. Calcule a nova Pressão Intraocular ($P_{\text{IO}}$) do paciente em $\text{mmHg}$ e analise como os análogos de prostaglandinas tópicos (como a Latanoprosta) e os betabloqueadores (como o Timolol) atuam farmacologicamente em termos dos parâmetros da equação de Goldmann para reduzir a PIO e proteger o nervo óptico.",
            [
                r"A nova pressão intraocular calculada sobe perigosamente para PIO = 50 mmHg; a Latanoprosta atua na equação aumentando drasticamente o escoamento uveoescleral U através da indução de metaloproteinases na musculatura ciliar, enquanto o Timolol atua diminuindo a taxa de secreção ativa F nos processos ciliares por bloqueio beta-adrenérgico, ambas reduzindo a PIO de volta para a faixa segura.",
                "A pressão intraocular calculada cai para zero mmHg congelando o globo ocular dentro da cavidade da órbita.",
                "A latanoprosta atua aumentando a produção de humor aquoso para dilatar o canal lacrimal do nariz.",
                "O timolol atua aumentando a pressão para cem mmHg acelerando a circulação de sangue no cérebro.",
                "A equação de Goldmann não se aplica a fluidos biológicos sendo uma fórmula exclusiva de engenharia naval."
            ],
            "A",
            r"Cálculo quantitativo da Pressão Intraocular pela Equação de Goldmann: Pela fórmula clássica de Goldmann: $P_{\text{IO}} = \frac{F - U}{C} + P_{\text{EV}}$. O fluxo líquido de humor aquoso que deve ser compulsoriamente drenado pela via convencional da malha trabecular é: $F_{\text{trabecular}} = F - U = 2{,}5\text{ }\mu\text{L/min} - 0{,}5\text{ }\mu\text{L/min} = 2{,}0\text{ }\mu\text{L/min}$. Substituindo a nova facilidade de escoamento trabecular deprimida pelo glaucoma ($C' = 0{,}05\text{ }\mu\text{L}/(\text{min}\cdot\text{mmHg})$) e a pressão venosa episcleral ($P_{\text{EV}} = 10\text{ mmHg}$): $P_{\text{IO}} = \frac{2{,}0\text{ }\mu\text{L/min}}{0{,}05\text{ }\mu\text{L}/(\text{min}\cdot\text{mmHg})} + 10\text{ mmHg} = 40\text{ mmHg} + 10\text{ mmHg} = 50\text{ mmHg}$. Esse resultado hemodinâmico de $50\text{ mmHg}$ situa-se em um patamar crítico de altíssimo risco cirúrgico (mais de duas vezes e meia o limite superior de segurança de $21\text{ mmHg}$), pressão hidrostática suficiente para colapsar o fluxo axoplasmático na lâmina crivosa escleral e estrangular as arteríolas do nervo óptico, induzindo apoptose fulminante de células ganglionares e escavação glaucomatosa irreversível em curto prazo.",
            r"Farmacodinâmica molecular das classes antiglaucomatosas na Equação de Goldmann: A terapêutica moderna do glaucoma visa reduzir a $P_{\text{IO}}$ manipulando matematicamente os termos da equação de Goldmann: 1) **Análogos de Prostaglandina $F_{2\alpha}$ (Latanoprosta, Travoprosta, Bimatoprosta):** São as drogas de primeira linha. Elas ligam-se aos receptores prostanoides FP no corpo ciliar e desencadeiam a transcrição e secreção de enzimas *Metaloproteinases de Matriz* ($\text{MMP-1, MMP-3, MMP-9}$). As MMPs clivam e remodelam as fibras de colágeno dos feixes intersticiais do músculo ciliar, alargando os espaços interfasciculares: o escoamento pela via uveoescleral **$U$ dispara de $0{,}5\text{ para mais de } 1{,}5\text{ }\mu\text{L/min}$**. Como mais líquido escapa por essa via alternativa desobstruída, a sobrecarga sobre a malha trabecular doente ($F - U$) despenca, reduzindo a PIO em até $30-35\%$; 2) **Antagonistas $\beta$-Adrenérgicos (Timolol):** Bloqueiam os receptores $\beta_2\text{-adrenérgicos}$ no epitélio ciliar não pigmentado, inibindo a adenilil ciclase e a via $\text{AMPc-PKA}$: as bombas iônicas de transporte ativo de sódio e bicarbonato que alimentam a produção aquosa são desativadas. O efeito clínico é a **redução direta na taxa de secreção $F$** (de $2{,}5$ para $\approx 1{,}6\text{ }\mu\text{L/min}$), diminuindo o numerador da equação e normalizando a pressão intraocular para patamares seguros sem afetar a drenagem trabecular."
        ),
        (
            r"A formação de aberrações ópticas no olho humano e em sistemas refrativos é modelada pela teoria da frente de onda (*Wavefront Analysis*) através da expansão em **Polinômios de Zernike**. As ametropias comuns — miopia, hipermetropia e astigmatismo regular — correspondem às **Aberrações de Baixa Ordem** ($2^{\text{a}}$ ordem de Zernike: desfoque $Z_2^0$ e astigmatismo $Z_2^{\pm 2}$), perfeitamente corrigíveis por lentes esferocilíndricas convencionais. Contudo, em condições patológicas da córnea como o **Ceratocone** (uma ectasia estromal progressiva com afinamento e protusão cônica apical da córnea), a assimetria geométrica severa dispara a magnitude de **Aberrações de Alta Ordem** ($3^{\text{a}}$ a $5^{\text{a}}$ ordem), com destaque patognomônico para o **Coma Vertical** ($Z_3^{-1}$) e a **Aberração Esférica** ($Z_4^0$). Explique a razão biofísica e geométrica pela qual óculos convencionais com lentes de grau não conseguem restaurar a nitidez visual em pacientes com ceratocone moderado a avançado, e fundamente por que a adaptação de **Lentes de Contato Rígidas Gás-Permeáveis** (RGP) ou o procedimento de **Crosslinking Corneano com Riboflavina e UVA** restabelecem a acuidade visual e estabilizam a arquitetura estromal.",
            [
                r"Óculos convencionais só possuem simetria esferocilíndrica de 2ª ordem sendo incapazes de corrigir aberrações assimétricas de alta ordem como o coma vertical; as lentes rígidas RGP assentam-se sobre a córnea e aprisionam um filme de lágrima que atua como lente lacrimal substituindo a superfície irregular por uma nova interface óptica esférica perfeita; o Crosslinking induz ligações covalentes entre as fibrilas de colágeno via radicais de riboflavina e UVA enrijecendo o estroma e contendo a progressão do cone.",
                "O ceratocone ocorre pela falta de ossos na órbita ocular permitindo que o olho caia sobre a bochecha.",
                "As lentes RGP derretem a córnea irregular transformando o tecido em plástico acrílico rígido.",
                "O crosslinking corneano quebra os vasos sanguíneos do olho para impedir a nutrição de bactérias na íris.",
                "Os polinômios de Zernike demonstram que as aberrações de alta ordem melhoram a visão noturna dos pacientes."
            ],
            "A",
            r"O Limite Óptico dos Óculos e as Aberrações de Alta Ordem de Zernike: Uma lente oftálmica de óculos comum só é capaz de modular frentes de onda esféricas (curvatura uniforme em $360^\circ$, termo $Z_2^0$) ou cilíndricas (curvatura com simetria axial a $90^\circ$, termos $Z_2^{\pm 2}$). No Ceratocone, a perda de integridade mecânica das lamelas de colágeno e a degradação de proteoglicanos provocam o ectasiamento cônico assimétrico do ápice paracentral inferior da córnea: a superfície anterior torna-se uma forma geométrica caótica e irregular sem nenhum eixo de simetria ortogonal. A frente de onda luminosa que cruza essa córnea sofre deformações de alta frequência espacial: a assimetria vertical dispara o polinômio de **Coma Vertical** ($Z_3^{-1} = \sqrt{8}(3\rho^3 - 2\rho)\sin\theta$) e aberrações trifólio. Como as lentes de óculos não possuem curvaturas microscópicas localizadas para neutralizar deformações não simétricas, a luz que atinge a retina permanece amplamente dispersa em halos, sombras fantasmas e distorções policromáticas severas (*monocular diplopia*), tornando os óculos inúteis.",
            r"A Neutralização pela Lente Lacrimal RGP e a Mecanobiologia do Crosslinking: A restauração da acuidade visual apoia-se em um dos mais brilhantes princípios da óptica biomédica: o **Menisco de Lente Lacrimal**. O índice de refração da córnea humana é $n_{\text{córnea}} \approx 1{,}376$ e o do filme lacrimal pré-corneano é $n_{\text{lágrima}} \approx 1{,}336$ (uma diferença refrativa mínima de apenas $\Delta n = 0{,}040$). Quando uma **Lente de Contato Rígida Gás-Permeável** ($\text{RGP}$) de superfície esférica perfeita é adaptada sobre o olho do paciente, ela não se deforma pela ectasia: o espaço irregular entre a face posterior da lente e a córnea protuberante é preenchido pelo fluido lacrimal natural. Esse menisco de lágrima anula até **$90\%$ de todo o astigmatismo irregular e coma da córnea anterior**: a superfície refratora anterior passa a ser a face óptica polida da lente RGP em contato com o ar ($n = 1{,}000 \rightarrow n_{\text{RGP}} \approx 1{,}49$), eliminando aberrações de alta ordem e restaurando a visão para $20/20$. Concomitantemente, para conter a progressão biomecânica da deformidade, realiza-se o **Crosslinking de Colágeno Corneano** ($\text{CXL}$): desepiteliza-se a córnea e instila-se colírio de *Riboflavina* (Vitamina $\text{B}_2$, fotossensibilizador), seguido de irradiação com luz **Ultravioleta A** ($\text{UVA}$, $\lambda = 365\text{ nm}$). A fotólise da riboflavina pelo oxigênio gera radicais livres de oxigênio singlete ($^1\text{O}_2$) que forjam ligações cruzadas covalentes intra e interfibrilares entre os resíduos de aminoácidos das moléculas de colágeno tipo I e proteoglicanos estromais: a rigidez biomecânica e o módulo de Young da córnea aumentam em mais de **$300\%$**, estabilizando a córnea contra deformações futuras e evitando o transplante penetrante de córnea."
        ),
        (
            r"A percepção visual das cores e a etiologia cromossômica do Daltonismo são governadas pela genética molecular dos pigmentos de **Opsinas** presentes nos cones da retina. Os seres humanos normais são primatas tricromatadas que expressam três genes de opsinas fotossensíveis: a opsina de ondas curtas (azul, **$\text{S-Opsina}$**, $\lambda_{\max} \approx 420\text{ nm}$), codificada pelo gene autossômico *OPN1SW* no cromossomo 7; a opsina de ondas médias (verde, **$\text{M-Opsina}$**, $\lambda_{\max} \approx 530\text{ nm}$), codificada pelo gene *OPN1MW*; e a opsina de ondas longas (vermelho, **$\text{L-Opsina}$**, $\lambda_{\max} \approx 560\text{ nm}$), codificada pelo gene *OPN1LW*. As sequências nucleotídicas dos genes *OPN1LW* e *OPN1MW* compartilham mais de $98\%$ de identidade de sequência e encontram-se dispostas em tandem em um arranjo direto cabeça-a-cauda na região telomérica do braço longo do **Cromossomo X** ($\text{Xq28}$), sob controle de uma região promotora compartilhada única denominada **Locus Control Region** (LCR). Explique como a extrema proximidade física e a homologia nucleotídica entre esses dois genes predispõem a erros mecânicos de emparelhamento e **Recombinação Homóloga Desigual** (*Unequal Crossing-Over*) durante a meiose feminina, gerando deleções gênicas ou genes híbridos quiméricos que causam **Protanopia**, **Deuteranopia** e **Tricromacia Anômala**, fundamentando a razão pela qual o daltonismo vermelho-verde manifesta-se em cerca de $8\%$ dos homens e em apenas $0{,}4-0{,}5\%$ das mulheres na espécie humana.",
            [
                r"A homologia de 98% e a disposição contígua em tandem no cromossomo X induzem pareamento incorreto na meiose e crossing-over desigual gerando deleções de genes de opsina ou fusões híbridas quiméricas; como os genes localizam-se no cromossomo X, a herança é recessiva ligada ao sexo: os homens (XY, hemizigotos) manifestam o daltonismo com apenas um alelo mutado herdado da mãe (8% de incidência), enquanto mulheres (XX) requerem dois alelos mutados simultâneos para expressar o fenótipo (0,5%).",
                "O daltonismo é transmitido exclusivamente pelo cromossomo Y afetando apenas mulheres idosas.",
                "A recombinação desigual quebra os ossos da bacia feminina liberando pigmentos tóxicos na gravidez.",
                "A opsina azul é destruída pelo consumo de sal marinho nos primeiros anos da infância.",
                "Homens possuem dois cromossomos X e mulheres possuem três cromossomos Y de acordo com Mendel."
            ],
            "A",
            r"Arquitetura genômica do cluster Xq28 e a recombinação homóloga desigual: Os genes das opsinas vermelha (*OPN1LW*) e verde (*OPN1MW*) originaram-se de um evento evolutivo relativamente recente de duplicação gênica há cerca de 30-40 milhões de anos em ancestrais primatas do Velho Mundo. No braço longo do cromossomo X ($\text{Xq28}$), o cluster organiza-se com um único gene *OPN1LW* seguido por uma ou mais cópias idênticas do gene *OPN1MW*, espaçados por regiões intergênicas curtas e precedidos pela região regulatória *LCR*. Como os éxons desses dois genes compartilham espombosos **$98\%$ de homologia na sequência de nucleotídeos**, durante o emparelhamento meiótico na prófase I da ovogênese materna, as cromátides homólogas frequentemente alinham-se de forma desalinhada e errônea (*Desemparelhamento Ectópico*). Se ocorrer uma permuta gênica (*Crossing-Over Desigual*): uma das cromátides recebe uma deleção que extirpa completamente o gene *OPN1MW* (gerando o genótipo da **Deuteranopia**, cegueira completa para o verde) ou o gene *OPN1LW* (gerando a **Protanopia**, cegueira para o vermelho); alternativamente, o ponto de quebra pode cair no meio de um éxon, forjando um **Gene Quimérico Híbrido** (como um gene $5'\text{-LWS}/3'\text{-MWS}$ que codifica uma opsina com espectro de absorção intermediário anômalo, gerando a *Protanomalia* ou *Deuteranomalia* - tricromacia anômala).",
            r"A Genética Populacional da Herança Recessiva Ligada ao Cromossomo X: A prevalência marcadamente assimétrica entre os sexos biológicos decorre dos princípios fundamentais da genética mendeliana de herança ligada ao cromossomo sexual X: 1) Os indivíduos do sexo biológico masculino possuem constituição cromossômica sexual **XY** (**Hemizigose**): possuem um único cromossomo X herdado exclusivamente da linhagem materna. Se esse único cromossomo X carregar uma mutação de deleção ou quimerismo no cluster das opsinas, o homem não possui uma segunda cópia alélica homóloga para compensar o defeito: ele manifestará obrigatoriamente o fenótipo do **Daltonismo**. A frequência fenotípica na população masculina ($q$) é idêntica à frequência do alelo mutado no pool gênico: $q \approx 0{,}08$ (**$8\%$ de todos os homens**); 2) As mulheres possuem constituição **XX**: possuem dois cromossomos X (um materno e outro paterno). Por ser uma anomalia de herança **Recessiva**, para que uma mulher expresse o daltonismo clínico, ela deve ser homozigota para a mutação — isto é, deve herdar simultaneamente um cromossomo X mutado de uma mãe portadora (ou daltônica) e obrigatoriamente um cromossomo X de um pai daltônico. Pela lei do equilíbrio genético de Hardy-Weinberg: a frequência de homozigotas femininas é o quadrado da frequência alélica masculina: $q^2 = (0{,}08)^2 = 0{,}0064 \approx \mathbf{0{,}4\%\text{ a } 0{,}5\%}$ (aproximadamente 1 mulher daltônica para cada 200 mulheres saudáveis). Essa discrepância estatística de vinte vezes a favor dos homens fundamenta por que o daltonismo é o mais célebre modelo didático de herança recessiva ligada ao sexo na biologia médica."
        ),
        (
            r"A fisiopatologia da **Retinopatia da Prematuridade** (ROP) — uma das maiores causas preveníveis de cegueira infantil em recém-nascidos prematuros de extremo baixo peso expostos à oxigenoterapia em unidades de terapia intensiva neonatal — divide-se em duas fases biofísicas e vasculares antagônicas coordenadas pela regulação molecular do fator de transcrição sensível ao oxigênio **HIF-1$\alpha$** (*Hypoxia-Inducible Factor 1-alpha*) e do **VEGF**. Em condições normais no ambiente uterino hipóxico fisiológico ($\text{PO}_2 \approx 25-30\text{ mmHg}$), a retina vasculariza-se progressivamente do nervo óptico até a periferia temporal (atingindo a ora serrata por volta da $40^{\text{a}}$ semana de gestação). Quando um bebê nasce prematuramente na $26^{\text{a}}$ semana e recebe oxigênio hiperóxico suplementar em incubadora: a hiperóxia arterial aguda desencadeia a **Fase 1 da ROP**. Explique o mecanismo pelo qual a hiperóxia induz a degradação proteassomal de HIF-1$\alpha$ mediada pela prolil-hidroxilase (PHD) e proteína VHL nos astrócitos retinianos, provocando o cessamento da secreção de VEGF e a vasoconstrição obliterativa com apoptose de capilares imaturos, e detalhe como o subsequente retorno do bebê ao ar ambiente dispara a **Fase 2 da ROP** com hipóxia retiniana severa e neovascularização fibrovascular desordenada que traciona e descola a retina.",
            [
                r"Na Fase 1, a hiperóxia arterial em incubadora degrada o HIF-1alfa inibindo a síntese de VEGF, cessando o crescimento vascular e obliterando capilares imaturos; na Fase 2, conforme a retina cresce metabolicamente sem vasos, instala-se uma hipóxia isquêmica profunda que estabiliza o HIF-1alfa e dispara a superexpressão desgovernada de VEGF, gerando neovasos desordenados frágeis que vazam sangue e formam membranas contráteis que descolam a retina.",
                "A ROP decorre da luz forte da lâmpada da incubadora que queima a córnea transformando-a em osso sólido.",
                "O fator HIF-1alfa é uma bactéria infecciosa do ar da UTI que destrói o nervo óptico em minutos.",
                "O oxigênio puro cura qualquer prematuro sem provocar nenhuma alteração em vasos sanguíneos corporais.",
                "A fase 2 da ROP ocorre porque os pulmões param de respirar forçando a retina a realizar fotossíntese."
            ],
            "A",
            r"Fase 1 da ROP (Hiperóxia e Cessamento da Vasculogênese mediado por degradação de HIF-1$\alpha$): Durante a gestação intrauterina normal, o feto desenvolve-se em um ambiente fisiologicamente hipóxico ($\text{PO}_2 \approx 30\text{ mmHg}$). Essa hipóxia relativa estabiliza o fator de transcrição **HIF-1$\alpha$** nos astrócitos e células de Müller da retina, estimulando a secreção contínua e gradual do Fator de Crescimento Endotelial Vascular (**VEGF**), o qual orienta a formação ordenada de capilares do disco óptico em direção à periferia avascular. Quando o bebê nasce prematuramente com menos de 30 semanas de gestação e é colocado em suporte ventilatório com concentrações elevadas de oxigênio suplementar ($\text{FiO}_2 > 40-60\%$): a pressão arterial de oxigênio atinge valores suprafisiológicos ($\text{PaO}_2 > 100-150\text{ mmHg}$). A hiperóxia maciça acelera a atividade das enzimas citoplasmáticas *Prolil Hidroxilases* ($\text{PHDs}$ dependentess de $\text{Fe}^{2+}$ e $\text{O}_2$), que hidroxilam resíduos de prolina (Pro402 e Pro564) do $\text{HIF-1}\alpha$. A proteína supressora tumoral de von Hippel-Lindau (**pVHL**) liga-se ao $\text{HIF-1}\alpha$ hidroxilado, promovendo sua poliubiquitinação e imediata destruição no proteassoma 26S. Sem HIF-1$\alpha$, a transcrição e **síntese de VEGF despencam abruptamente para zero**. Privados do sinal trófico de sobrevivência do VEGF, os capilares endoteliais retinianos recém-nascidos sofrem vasoespasmo severo e entram em apoptose em massa: os vasos periféricos obliteram-se e a frente de vascularização paralisa irreversivelmente, deixando um imenso território temporal da retina desprovido de qualquer vaso sanguíneo (*Fase 1 Isquêmica da ROP*).",
            r"Fase 2 da ROP (Hipóxia Tecidual Relativa e Neovascularização Fibrovascular Tracional): Conforme o recém-nascido amadurece, ele é gradualmente desmamado da incubadora e passa a respirar ar ambiente comum ($\text{FiO}_2 = 21\%$, $\text{PO}_2 = 80-90\text{ mmHg}$). Contudo, o consumo metabólico de oxigênio pelos fotorreceptores da retina em rápido crescimento aumentou dezenas de vezes. O tecido periférico avascular remanescente entra em um estado de **Hipóxia Isquêmica Retiniana Extrema**. Sem oxigênio, as enzimas PHDs são paralisadas: o fator $\text{HIF-1}\alpha$ deixa de ser degradado, acumula-se no citosol e transloca-se ao núcleo, dimerizando-se com o $\text{HIF-1}\beta$. Ocorre uma tempestade transcricional descontrolada: as células de Müller hipersecretam **quantidades astronômicas de VEGF e eritropoietina** na cavidade vítrea. Esse pico maciço de VEGF desencadeia a formação caótica e desordenada de vasos anômalos na linha de demarcação entre a retina vascularizada e a avascular (*Fase 2 Proliferativa*). Esses neovasos não crescem organizadamente no plano da retina: eles perfuram a membrana limitante interna e crescem desordenadamente para dentro do gel vítreo, associados a miofibroblastos contráteis (*cordões fibrovasculares*). Esses neovasos rompem-se facilmente causando hemorragias vítreas recorrentes; subsequentemente, as membranas fibrovasculares contraem-se mecanicamente, exercendo forças vetoriais de tração centrípeta contínua sobre a retina: a retina é tracionada e descola-se completamente da coroide em formato de funil (*Descolamento Tracional de Retina Total - Estágio 5 de ROP*), colapsando irreversivelmente a visão da criança se não houver ablação precoce a laser da retina avascular ou injeção intravítrea anti-VEGF oportuna."
        ),
        (
            r"A óptica oftálmica de alta precisão impõe que o centro óptico de uma lente corretiva de óculos seja montado perfeitamente alinhado com o eixo visual e o centro pupilar do paciente. Quando uma lente esférica de potência dióptrica $D$ é montada inadvertidamente descentrada por uma distância $c$ (medida em centímetros) em relação ao centro pupilar, a descentração introduz um efeito de prisma indesejado regido pela clássica **Lei de Prentice**: $\Delta = c \cdot |D|$, onde $\Delta$ é o poder prismático induzido expresso em **Dioptrias Prismáticas** ($\Delta = \text{cm/m}$, significando o desvio linear de $1\text{ cm}$ de um feixe de luz à distância de $1\text{ metro}$). Considere um paciente que utiliza óculos para hipermetropia elevada com lentes convergentes de potência $D = +6{,}00\text{ Dioptrias}$ em ambos os olhos. Por um erro mecânico de montagem no laboratório óptico, as lentes foram montadas com uma distância pupilar mais larga que a anatomia do paciente, provocando uma descentração temporal de $c = 0{,}5\text{ cm}$ ($5\text{ mm}$) para fora em cada olho. Calcule o desvio prismático total induzido em dioptrias prismáticas ($\Delta$), determine a orientação da base do prisma gerado em cada olho (base nasal ou base temporal) e explique por que esse erro força a convergência excessiva dos músculos retos mediais, desencadeando astenopia severa, cefaleia e diplopia binocular horizontal descompensada.",
            [
                r"Pela Lei de Prentice, cada lente induz um prisma de delta = 0,5 cm * 6 D = 3,00 dioptrias prismáticas com base temporal (base externa); o efeito binocular total é de 6,00 dioptrias prismáticas de base temporal, que desvia os raios para a base forçando as imagens para o lado nasal da retina, exigindo esforço contínuo e exaustivo de convergência dos músculos retos mediais para evitar diplopia, provocando fadiga muscular e dor de cabeça incapacitante.",
                "O desvio prismático induzido é rigorosamente zero porque lentes esféricas não formam prismas fora do centro.",
                "A lei de Prentice demonstra que a descentração melhora a visão transformando a lente em telescópio espacial.",
                "A descentração de lentes esféricas queima a esclera do paciente através de raios laser invisíveis.",
                "O prisma de base temporal induz estrabismo divergente permanente curado com cirurgia de miotomia óssea."
            ],
            "A",
            r"Dedução quantitativa pela Lei de Prentice: Uma lente convergente (convexa) pode ser modelada geometricamente como a justaposição de dois prismas unidos por suas bases no centro óptico. Se o eixo visual do paciente passa pelo centro óptico geométrico da lente ($c = 0$), os raios centrais cruzam sem desvio angular. Contudo, se o centro óptico da lente convergente ($+6{,}00\text{ D}$) for posicionado a uma distância de $c = 0{,}5\text{ cm}$ ($5\text{ mm}$) temporalmente (para fora) em relação ao centro da pupila: o olho do paciente estará olhando através da porção nasal da lente convergente — isto é, através de uma seção em cunha onde a base do prisma aponta para a porção mais espessa da lente (para fora, no sentido temporal). Pela Lei de Prentice: $\Delta = c \cdot |D| = 0{,}5\text{ cm} \times 6{,}00\text{ D} = 3{,}00\text{ Dioptrias Prismáticas}$ ($\Delta$). Sendo a lente convergente descentrada para fora: a base do prisma resultante posiciona-se orientada para a têmpora (**Base Temporal / Base Externa**). Como o mesmo erro de $0{,}5\text{ cm}$ ocorreu simetricamente em ambos os olhos, o sistema binocular sofre um efeito prismático aditivo total de: $\Delta_{\text{total}} = 3{,}00^\Delta + 3{,}00^\Delta = \mathbf{6{,}00\text{ Dioptrias Prismáticas de Base Externa}}$.",
            r"Fisiopatologia da Sobrecarga de Fusão e Diplopia Binocular: Um prisma óptico possui a propriedade física cardeal de desviar a trajetória dos raios de luz sempre em direção à sua **Base**, fazendo com que a imagem aparente observada pelo olho desloque-se em direção ao seu **Ápice** (vértice). Com um prisma de $3{,}00^\Delta$ de Base Temporal em cada olho: os raios de luz provenientes de um objeto à frente são refratados para fora (para a têmpora), incidindo na retina nasal de ambos os olhos. Pela projeção sensorial retinotópica: estímulos que incidem na hemirretina nasal são interpretados pelo cérebro como estando localizados no campo visual temporal (para fora). Consequentemente, as duas imagens oculares são projetadas no córtex visual separadas e cruzadas no espaço (*Disparidade Fixacional Binocular*). Para evitar a visão dupla (*Diplopia*), o sistema motor de fusão do tronco encefálico é obrigado a disparar uma ordem de **Convergência Fusional Máxima Compensatória**: os motoneurônios do III par craniano descarregam continuamente sobre os músculos **Retos Mediais** de ambos os olhos, forçando uma rotação mecânica centrípeta contínua para compensar o desvio óptico forçado de $6{,}00^\Delta$. Manter os músculos retos mediais em contração isométrica extenuante e sustentada para vencer $6$ dioptrias de prisma induzido sobrecarrega a reserva de fusão positiva: o paciente entra em colapso com **Astenopia Severa** (dor periocular lancinante em queimação, náuseas e cefaleia frontal intensa) e, ao fim de poucos minutos de leitura, os músculos esgotam-se e os olhos desalinham-se, culminando em **Diplopia Binocular Horizontal Descompensada**, comprovando o rigor biofísico mandatório no controle milimétrico da montagem óptica oftálmica."
        ),
        (
            r"O processamento visual central e a campimetria funcional correlacionam-se com a anatomia topográfica das vias visuais retroquiasmáticas. As fibras do trato óptico projetam-se e sinaptam com precisão retinotópica no **Núcleo Geniculado Lateral** (LGN) do tálamo dorsal, uma estrutura laminada em seis camadas concêntricas. As camadas magnocelulares ventrais $1$ e $2$ (que recebem sinais de células ganglionares parassol $M$) processam movimento, estereoscopia e baixa frequência espacial, enquanto as camadas parvocelulares dorsais $3, 4, 5$ e $6$ (células ganglionares anãs $P$) processam cores, formas estáticas e alta frequência espacial. A partir do LGN, as fibras das radiações ópticas trafegam até o **Córtex Visual Primário** (área V1 / estriada / área 17 de Brodmann). As fibras que conduzem a informação do quadrante visual superior descrevem uma curvatura ântero-inferior ao redor do corno temporal do ventrículo lateral denominada **Alça de Meyer**. Explique por que uma lesão cirúrgica ou isquêmica no lobo temporal esquerdo que seccione a Alça de Meyer provoca a **Quadrantanopsia Homônima Superior Direita** ('torta no céu' / *pie in the sky*), e fundamente por que infartos corticais occipitais por oclusão da Artéria Cerebral Posterior frequentemente cursam com **Preservação Macular** (*Macular Sparing*).",
            [
                r"A Alça de Meyer no lobo temporal carrega informações das retinas inferiores que enxergam o quadrante superior contralateral; sua transecção à esquerda gera quadrantanopsia superior direita; nos infartos da artéria cerebral posterior, a fóvea central é preservada porque a representação macular no polo occipital possui dupla circulação sanguínea colateral suprida tanto pela artéria cerebral posterior quanto por ramos terminais da artéria cerebral média.",
                "A alça de Meyer queima o lobo temporal provocando perda completa da audição de ambos os ouvidos.",
                "A preservação macular decorre da ausência de vasos sanguíneos na fóvea sendo nutrida pelo ar ambiente.",
                "O núcleo geniculado lateral atua produzindo lágrimas que escorrem para a cavidade craniana.",
                "As camadas magnocelulares detectam apenas odores de substâncias químicas voláteis no escuro."
            ],
            "A",
            r"A Neuroanatomia da Alça de Meyer e a Projeção Retinotópica Temporal: No Núcleo Geniculado Lateral ($\text{LGN}$), os axônios das células de saída da radiação óptica genículo-calcarina dividem-se em dois feixes anatômicos principais: 1) O feixe parietal superior (fibras diretas que trafegam pelo lobo parietal profundo até o lábio superior da fissura calcarina, conduzindo o campo visual inferior contralateral); 2) O feixe temporal inferior, que mergulha anteriormente no lobo temporal e contorna a ponta do corno temporal do ventrículo lateral antes de dobrar-se para trás em direção ao lábio inferior da fissura calcarina — a clássica **Alça de Meyer**. As fibras da Alça de Meyer transmitem sinais procedentes exclusivamente dos quadrantes retinianos inferiores, os quais captam fótons originados do **Quadrante Visual Superior Contralateral**. Portanto, uma lobectomia temporal anterior esquerda (ressecção comum para epilepsia refratária) ou um acidente vascular encefálico isquêmico temporal esquerdo que seccione a Alça de Meyer interrompe irreversivelmente essas fibras: o paciente perde a visão do quadrante superior direito de ambos os olhos, manifestando a patognomônica **Quadrantanopsia Homônima Superior Direita** (*Pie in the Sky*).",
            r"Biofísica Vascular da Preservação Macular (*Macular Sparing*): Quando um infarto isquêmico fulminante oclui o tronco principal da Artéria Cerebral Posterior ($\text{ACP}$), a face medial do lobo occipital e a fissura calcarina entram em necrose isquêmica, gerando a perda de metade de todo o campo visual oposto (*Hemianopsia Homônima Contralateral*). Contudo, na campimetria computadorizada de alta resolução, observa-se com espombosa frequência que os $5^\circ$ a $10^\circ$ centrais correspondentes à visão foveal macular permanecem perfeitamente preservados e funcionais (*Preservação Macular*). Duas razões anatômicas e hemodinâmicas convergentes explicam esse fenômeno: 1) **Dupla Vascularização Arterial Anastomótica:** Enquanto a maior parte da fissura calcarina é irrigada pela artéria calcarina (ramo terminal da $\text{ACP}$), o polo occipital terminal posterior — onde se projeta a fóvea — situa-se na zona de borda (*watershed zone*) e recebe circulação colateral redundante vigorosa de ramos parietais e temporais posteriores da **Artéria Cerebral Média** ($\text{ACM}$); 2) **Magnificação Cortical Macular:** A fóvea central, embora ocupe menos de $1\%$ da área total da retina periférica, projeta-se para mais de um terço de toda a superfície volumétrica do córtex estriado V1 (o fator de magnificação cortical $M$). Essa colossal dispersão anatômica de neurônios torna improvável que uma isquemia focal destrua a totalidade da representação foveal, preservando a acuidade de leitura $20/20$ no centro do olhar."
        ),
        (
            r"A biomecânica da acomodação do cristalino é descrita pela clássica **Teoria de Helmholtz** refinada pelos modelos ópticos de Gullstrand. Em repouso para visão distante, o cristalino emétrope adulto exibe um poder refrativo total de aproximadamente $+20{,}00\text{ Dioptrias}$, com raio de curvatura da face anterior de $R_1 \approx 10{,}0\text{ mm}$ e da face posterior de $R_2 \approx -6{,}0\text{ mm}$, com índice de refração médio equivalente de $n \approx 1{,}413$ em humor aquoso/vítreo de $n_0 = 1{,}336$. Na acomodação máxima de um jovem para leitura próxima a $10\text{ cm}$: a contração do músculo ciliar reduz o diâmetro do anel ciliar em cerca de $0{,}5\text{ mm}$, relaxando a zônula de Zinn; a cápsula elástica molda o córtex maleável, fazendo o raio de curvatura da face anterior encurvar-se bruscamente para **$R_1' \approx 6{,}0\text{ mm}$**, enquanto a espessura axial do cristalino salta de $3{,}6\text{ mm}$ para $4{,}0\text{ mm}$. Explique como essa deformação geométrica eleva o poder dióptrico total do cristalino de $+20\text{ D}$ para mais de $+33\text{ D}$ (ganho de mais de $13\text{ dioptrias}$ de acomodação), e analise a fisiopatologia molecular da **Presbiopia**, fundamentando por que a perda da complacência capsular, o acúmulo de ligações cruzadas insolúveis por oxidação e glicação não enzimática das proteínas **$\alpha$, $\beta$ e $\gamma$-cristalinas** no núcleo e o crescimento contínuo de novas fibras compactadas ao longo da vida tornam o cristalino rígido e inamovível a partir dos 45 anos.",
            [
                r"Pela equação dos fabricantes de lentes, o encurtamento do raio R1 de 10 mm para 6 mm aumenta dramaticamente a convergência da face anterior gerando um acréscimo de mais de 13 dioptrias de acomodação; com o envelhecimento, o cristalino continua produzindo fibras que se comprimem no núcleo sem descamação, enquanto cristalinas sofrem oxidação e pontes dissulfeto insolúveis, tornando a lente dura e incapaz de aumentar sua curvatura na presbiopia.",
                "O cristalino perde poder acomodativo porque a córnea derrete sob a ação de bactérias estromais.",
                "A teoria de Helmholtz afirma que o cristalino se desloca para a cavidade nasal durante a leitura.",
                "As proteínas alfa-cristalinas transformam-se em líquido que escorre pelo canal lacrimal aos 40 anos.",
                "O ganho de 13 dioptrias na acomodação ocorre por magnetismo estático dos músculos da órbita."
            ],
            "A",
            r"Modelagem Óptica Geométrica da Equação dos Fabricantes de Lentes: Pela equação clássica de vergência de uma lente espessa imersa em meio aquoso: o poder da superfície refrativa anterior do cristalino é $D_1 = \frac{n - n_0}{R_1}$, onde $n = 1{,}413$ é o índice de refração do cristalino e $n_0 = 1{,}336$ é o índice do humor aquoso ($\Delta n = 0{,}077$). Em repouso para visão distante ($R_1 = 10{,}0\text{ mm} = 0{,}010\text{ m}$): $D_1 = \frac{0{,}077}{0{,}010} = +7{,}7\text{ D}$. Quando o músculo ciliar contrai-se, a cápsula anterior altamente elástica projeta-se para a frente e o raio de curvatura anterior cai abruptamente para $R_1' = 6{,}0\text{ mm} = 0{,}006\text{ m}$. O novo poder dióptrico da face anterior salta para: $D_1' = \frac{0{,}077}{0{,}006} \approx +12{,}83\text{ D}$ (um acréscimo instantâneo de mais de $+5{,}1\text{ D}$ apenas na face anterior). Somado ao aumento da curvatura posterior ($R_2$ encurta de $-6\text{ mm}$ para $-5\text{ mm}$), ao aumento da espessura axial de $3{,}6$ para $4{,}0\text{ mm}$ e ao deslocamento do polo anterior em direção à córnea: o poder dióptrico total combinado do olho emétrope salta de $+59\text{ D}$ para mais de $+72\text{ D}$ — uma formidável **Amplitude de Acomodação de $+13\text{ a } +14\text{ Dioptrias}$**, suficiente para focar com nitidez absoluta letras minúsculas a meros $7\text{ centímetros}$ do rosto de uma criança.",
            r"Mecanobiologia Molecular do Enrijecimento Senil e a Etiologia da Presbiopia: Diferentemente de tecidos epiteliais como a pele (onde células mortas descamam continuamente no ambiente), o cristalino é uma estrutura embriológica selada por uma membrana basal contínua (a cápsula do cristalino) que **não possui mecanismo de descamação celular**. Células epiteliais da zona germinativa equatorial dividem-se ininterruptamente por toda a vida humana, diferenciando-se em fibras de cristalino alongadas que são comprimidas e empurradas para o centro geométrico da lente. Como consequência biométrica: a massa e a densidade do cristalino aumentam progressivamente a cada ano civil, duplicando de volume dos 20 aos 70 anos. No interior do núcleo cristaliniano, as células perdem suas organelas e núcleos, e seu citoplasma é densamente empacotado pelas proteínas estruturais chaperonas **$\alpha$-cristalinas**, **$\beta$-cristalinas** e **$\gamma$-cristalinas**. Ao longo de quatro décadas de exposição contínua a raios ultravioleta, estresse oxidativo e flutuações de glicose: as cristalinas sofrem glicação não enzimática (formação de produtos finais de glicação avançada, $\text{AGEs}$), desamidação e forjam pontes covalentes dissulfeto irreversíveis ($-\text{S}-\text{S}-$). Formam-se colossais agregados poliméricos insolúveis de alto peso molecular que aniquilam a maleabilidade plástica do tecido. Quando o músculo ciliar de um indivíduo de 45 anos contrai-se e a zônula relaxa: a cápsula elástica fina não possui mais força tênsil mecânica suficiente para deformar o núcleo compactado e petrificado do cristalino (*Teoria do Enrijecimento Lenticular de Hess-Gullstrand*). O cristalino permanece congelado em sua geometria achatada de visão distante: a amplitude acomodativa despenca para menos de $1-2\text{ D}$, consolidando a inexorável instalação da **Presbiopia** em toda a espécie humana."
        ),
        (
            r"Além dos cones e bastonetes da visão de imagem, a retina humana abriga uma terceira classe independente de fotorreceptores celulares descoberta na década de 1990 por David Berson e Ignacio Provencio: as **Células Ganglionares da Retina Intrinsicamente Fotossensíveis** (**ipRGCs**). Essas células representam cerca de $1\%$ de todas as células ganglionares da retina e expressam em sua membrana plasmática o fotopigmento opsínico **Melanopsina** (codificado pelo gene *OPN4*). A melanopsina possui pico de absorção espectral máxima rigorosamente centrado na faixa da **Luz Azul** em **$\lambda_{\max} \approx 480\text{ nm}$**, e, ao contrário dos cones e bastonetes clássicos que se hiperpolarizam com a luz, as ipRGCs sofrem **Despolarização Direta sustentada e duradoura** mediada por canais catiônicos TRPC acoplados à proteína $\text{G}_{q/11}$. Os axônios das ipRGCs formam o **Trato Retinohipotalâmico** (RHT), projetando-se diretamente para o **Núcleo Supraquiasmático** (SCN) do hipotálamo anterior (o marcapasso biológico central do ciclo circadiano) e para os núcleos pré-tectais do reflexo pupilar. Explique como a incidência noturna de luz azul artificial de telas de smartphones, tablets e computadores de LED ativa as ipRGCs e o SCN, detalhando a via sináptica que suprime a síntese do hormônio **Melatonina** na **Glândula Pineal**, fundamentando as causas neurofisiológicas da **Insônia de Início de Sono** e do atraso de fase circadiano em adolescentes e trabalhadores noturnos.",
            [
                r"A luz azul de 480 nm de telas ativa a melanopsina das ipRGCs que despolarizam e disparam sinais pelo trato retinohipotalâmico ao Núcleo Supraquiasmático (SCN); o SCN inibe o núcleo paraventricular e o gânglio cervical superior desligando a estimulação simpática noradrenérgica sobre a Glândula Pineal, cessando a síntese de Melatonina em plena noite e provocando vigília forçada e insônia crônica.",
                "As células ipRGCs realizam a digestão do humor vítreo transformando a luz azul em glicose líquida.",
                "A melanopsina atua destruindo o nervo óptico impedindo que o paciente consiga dormir para sempre.",
                "A melatonina é um hormônio do estômago que é destruído pelo consumo de café na escuridão.",
                "O trato retinohipotalâmico conecta a córnea aos dentes da mandíbula para mastigação de cores."
            ],
            "A",
            r"Biofísica da Fototransdução por Melanopsina nas ipRGCs: Enquanto os cones e bastonetes utilizam cascatas de proteína $\text{G}_t$ que fecham canais e hiperpolarizam o fotorreceptor na velocidade de milissegundos para decodificar imagens em alta resolução temporal, as **células ipRGCs** utilizam uma via ancestral semelhante à dos fotorreceptores rabdoméricos de invertebrados: a absorção de fótons pelo cromóforo cis-retinal acoplado à **Melanopsina** ($480\text{ nm}$, azul profundo) ativa a proteína heterotrimérica $\text{G}_{\alpha q/\text{11}}$, estimulando a fosfolipase C ($\text{PLC}\beta$). A hidrólise de $\text{PIP}_2$ abre canais catiônicos de potencial de receptor transitório canônicos (**canais TRPC6/TRPC7**), promovendo um influxo massivo de $\text{Na}^+$ e $\text{Ca}^{2+}$. A ipRGC **despolariza-se ativamente** e dispara salvas contínuas e duradouras de potenciais de ação que persistem por dezenas de segundos mesmo após a luz ser apagada (*resposta fásica-tônica integrativa de irradiância ambiental*). As ipRGCs operam como o 'fotômetro biológico integrado' do organismo: medem a quantidade absoluta de luz ambiente para sincronizar a fisiologia corporal com o dia solar.",
            r"O Circuito Neural de Supressão da Melatonina Pineal e a Insônia por Telas: Os axônios das ipRGCs não se projetam para o córtex visual occipital da visão consciente; eles segregam-se no quiasma óptico e formam o **Trato Retinohipotalâmico** ($\text{RHT}$), descarregando glutamato e o polipeptídeo ativador da adenilil ciclase hipofisária ($\text{PACAP}$) diretamente sobre os neurônios do **Núcleo Supraquiasmático** ($\text{SCN}$) do hipotálamo. O SCN opera um circuito polissináptico complexo de sinalização circadiana: durante o dia, os neurônios do SCN disparam em alta frequência e inibem, via projeções GABAérgicas, os neurônios pré-autonômicos do Núcleo Paraventricular do Hipotálamo ($\text{PVN}$). Do PVN projeta-se a via descendente que inerva a coluna intermédio-lateral da medula torácica alta ($\text{T}_1-\text{T}_3$), a qual envia fibras pré-ganglionares simpáticas para o **Gânglio Cervical Superior** ($\text{SCG}$), de onde partem os axônios pós-ganglionares noradrenérgicos que inervam a **Glândula Pineal**. Em condições naturais de escuridão noturna: a ausência de luz de $480\text{ nm}$ silencia as ipRGCs e o SCN; o PVN é desinibido e a via simpática do SCG descarrega noradrenalina nos receptores $\beta_1$ dos pinealócitos, ativando a enzima *Serotonina N-Acetiltransferase* ($\text{AANAT}$, a enzima limitante da síntese), que converte serotonina em **Melatonina**, inundando a circulação sanguínea e induzindo o sono reparador. Quando um adolescente utiliza smartphones ou monitores de LED com espectro enriquecido em luz azul a poucos centímetros dos olhos tarde da noite: a melanopsina das ipRGCs é intensamente ativada; o SCN é artificialmente estimulado e 'engana' o cérebro interpretando que ainda é meio-dia. A via simpática é bloqueada e a síntese de melatonina na glândula pineal despenca para quase zero. A temperatura corporal não cai, o sono profundo de ondas lentas é suprimido e o indivíduo entra em **Insônia de Conciliação Severa** e síndrome de atraso das fases do sono, com prejuízo devastador da consolidação de memória e da saúde mental."
        ),
        (
            r"O controle do diâmetro pupilar e da fenda palpebral depende do equilíbrio antagônico entre a inervação parassimpática (via nervo oculomotor, que contrai a pupila) e a via eferente oculosimpática. A via simpática ocular é um circuito trineuronal descendente longo e vulnerável: o **Primeiro Neurônio** (de primeira ordem) origina-se no hipotálamo posterolateral, desce pelo tronco encefálico e sinapta no **Centro Cilioespinhal de Budge** nos segmentos $\text{C}_8-\text{T}_2$ da medula espinhal; o **Segundo Neurônio** (pré-ganglionar) deixa a medula, passa pelo ápice pulmonar rente à artéria subclávia e sobe pela cadeia paravertebral cervical até sinaptar no **Gânglio Cervical Superior**; o **Terceiro Neurônio** (pós-ganglionar) ascende pela túnica adventícia da artéria carótida interna, entra no crânio e inerva o músculo dilatador da pupila, o músculo liso tarsal superior de Müller (que eleva a pálpebra em $2\text{ mm}$) e as glândulas sudoríparas da hemiface. A lesão dessa via em qualquer de seus trajetos desencadeia a clássica **Síndrome de Horner**. Descreva a tríade patognomônica da Síndrome de Horner (miose, ptose palpebral leve e anidrose facial ipsilateral), e fundamente o mecanismo farmacológico confirmatório do **Teste com Colírio de Apraclonidina** a $0{,}5\%$, explicando por que a apraclonidina (um agonista adrenérgico $\alpha_2$ com ação fraca em $\alpha_1$) reverte paradoxalmente a miose dilatando fortemente a pupila doente devido ao fenômeno de **Hipersensibilidade por Desnervação**.",
            [
                r"A Síndrome de Horner manifesta-se por ptose palpebral leve (paralisia do músculo de Müller), miose (paralisia do músculo dilatador da pupila) e anidrose hemifacial ipsilateral; a desnervação crônica faz o músculo dilatador pupilar super-expressar receptores alfa-1 na membrana (hipersensibilidade por desnervação): ao instilar Apraclonidina, sua fraca ação alfa-1 estimula vigorosamente esses receptores superexpressos dilatando a pupila patológica, confirmando o diagnóstico.",
                "A síndrome de Horner provoca a explosão do globo ocular após o uso de colírio de timolol.",
                "A apraclonidina atua dissolvendo a íris do paciente transformando o olho em uma esfera preta opaca.",
                "O teste de Horner é confirmado quando o paciente perde todos os dentes do lado esquerdo da face.",
                "A ptose palpebral decorre da contração violenta e espástica do músculo orbicular dos olhos."
            ],
            "A",
            r"A Neuroanatomia da Via Oculosimpática e a Tríade Clínica de Horner: A interrupção da via simpática de três neurônios em qualquer ponto de seu longo trajeto anatômico — por exemplo, por um tumor broncogênico de Pancoast no ápice do pulmão que comprime as raízes pré-ganglionares de $\text{C}_8-\text{T}_1$, ou por uma dissecção aguda da artéria carótida interna que lesa as fibras pós-ganglionares pericarotídeas — abole o tônus adrenérgico ipsilateral no olho. Instala-se a clássica **Síndrome de Horner**: 1) **Miose Unilateral:** O músculo dilatador radial da íris perde a inervação simpática ($\alpha_1$); o esfíncter pupilar parassimpático age sem oposição, tornando a pupila patológica significativamente menor que a normal, assimetria (anisocoria) que se acentua no escuro; 2) **Ptose Palpebral Parcial (Leve):** O músculo tarsal superior liso de Müller perde seu estímulo simpático, provocando a queda da pálpebra superior em cerca de $1{,}5\text{ a } 2{,}0\text{ mm}$ (diferente da ptose total por paralisia do músculo estriado levantador da pálpebra no III par); 3) **Anidrose Ipsilateral:** Perda da sudorese e vasodilatação com rubor cutâneo na hemiface afetada, decorrente da paralisia das fibras simpáticas que inervavam as glândulas sudoríparas e arteríolas da pele facial.",
            r"O Diagnóstico Farmacodinâmico com Apraclonidina e a Hipersensibilidade por Desnervação: Para confirmar clinicamente se uma anisocoria decorre de Síndrome de Horner, utiliza-se a fascinante propriedade da **Hipersensibilidade por Desnervação pós-juncional de Cannon**. Quando uma terminação nervosa simpática é lesada e deixa de liberar noradrenalina na fenda sináptica cronicamente: as células musculares lisas do músculo dilatador da íris respondem sintetizando e inserindo na membrana plasmática uma densidade gigantesca de **receptores adrenérgicos $\alpha_1$ supranumerários** (*up-regulation compensatória*). Instila-se no olho suspeito o colírio de **Apraclonidina a $0{,}5\%$**. A apraclonidina é primariamente um potente agonista adrenérgico $\alpha_2$ que exibe apenas uma atividade agonista residual extremamente fraca e insignificante sobre receptores $\alpha_1$: em um olho normal sadio, a apraclonidina não dilata a pupila (pode até induzir discreta miose por ação $\alpha_2$ pré-sináptica inibidora). Contudo, no olho afetado pela Síndrome de Horner: os receptores $\alpha_1$ encontram-se em altíssima densidade e hipersensibilizados. A fraca ação $\alpha_1$ da apraclonidina é suficiente para disparar uma contração vigorosa do músculo dilatador: **a pupila patológica dilata-se amplamente** em 30 minutos, enquanto a pupila normal permanece inalterada (*Inversão da Anisocoria*). A reversão do tamanho pupilar associada à elevação da pálpebra superior confirma inequivocamente o diagnóstico farmacológico de Síndrome de Horner."
        ),
        (
            r"Na cirurgia moderna de Catarata (facoemulsificação ultrassônica), o cristalino opacificado é aspirado e substituído por uma **Lente Intraocular** (LIO) artificial dobrável de acrílico hidrofóbico posicionada no saco capsular. O cálculo pré-operatório do poder dióptrico dessa LIO é uma das aplicações mais refinadas da óptica fisiológica e biometria óptica. A clássica fórmula biométrica de terceira geração **SRK/T** (*Sanders-Retzlaff-Kraff Theoretical*) modela a potência dióptrica da LIO ($P_{\text{LIO}}$) para atingir emetropia pós-operatória como uma função do Comprimento Axial do olho ($AL$, medido em milímetros por interferometria de coerência óptica), da Ceratometria média corneana ($K$, expressa em dioptrias) e da Constante $A$ intrínseca da lente fornecida pelo fabricante óptico: $P_{\text{LIO}} = A - 2{,}5 \cdot AL - 0{,}9 \cdot K$. Considere um paciente que apresenta catarata senil bilateral com biometria ocular revelando um Comprimento Axial normal de $AL = 24{,}0\text{ mm}$ e Ceratometria média de $K = 43{,}0\text{ D}$. Sabendo que a lente intraocular escolhida pelo cirurgião possui constante nominal de fabricante $A = 118{,}5$: calcule o poder dióptrico exato da LIO ($P_{\text{LIO}}$) em dioptrias que deve ser implantada no saco capsular desse olho para que o paciente atinja a emetropia para visão de longe ($0{,}00\text{ D}$) e analise o impacto refrativo iatrogênico de um erro biométrico de medição no qual o comprimento axial $AL$ seja subestimado em apenas $1{,}0\text{ mm}$ pelo operador.",
            [
                r"A potência calculada da lente intraocular é de P_LIO = +19,80 Dioptrias (arredondada para +20,00 D no implante clínico); um erro de medição biométrica que subestime o comprimento axial AL em 1,0 mm induz um erro de cálculo de 2,5 dioptrias a mais na lente, provocando uma Miopia pós-operatória iatrogênica indesejada de -2,50 D para longe no paciente.",
                "A potência calculada é de zero dioptrias dispensando a colocação de qualquer lente nos olhos.",
                "A fórmula SRK/T exige lentes divergentes de sinal negativo (-50 D) para curar a catarata.",
                "Um erro de 1 mm no comprimento axial não altera a visão de acordo com as leis de Newton.",
                "A lente intraocular dissolve o humor aquoso transformando o olho em uma esfera de vácuo estéril."
            ],
            "A",
            r"Cálculo estequiométrico biométrico pela fórmula de Sanders-Retzlaff-Kraff ($\text{SRK/T}$): Aplicando os parâmetros biométricos na equação de verificação óptica: $P_{\text{LIO}} = A - 2{,}5 \cdot AL - 0{,}9 \cdot K$. Substituindo os valores quantitativos fornecidos: $A = 118{,}5$, $AL = 24{,}0\text{ mm}$ e $K = 43{,}0\text{ D}$. O termo do comprimento axial é: $2{,}5 \times 24{,}0 = 60{,}0\text{ D}$. O termo da ceratometria corneana é: $0{,}9 \times 43{,}0 = 38{,}7\text{ D}$. Somando os termos redutores: $60{,}0 + 38{,}7 = 98{,}7\text{ D}$. Subtraindo da constante nominal $A$ da lente intraocular: $P_{\text{LIO}} = 118{,}5 - 98{,}7 = \mathbf{+19{,}80\text{ Dioptrias}}$. Como as lentes intraoculares comerciais são manufaturadas em passos discretos de $0{,}50\text{ D}$, o oftalmologista seleciona a lente de **$+20{,}00\text{ D}$** (ou $+19{,}50\text{ D}$ dependendo do alvo refrativo almejado com o paciente).",
            r"Sensibilidade Biométrica e a Fisiopatologia da Surpresa Refrativa Iatrogênica: A constante multiplicadora associada ao comprimento axial na equação de regressão teórica é de exatamente **$2{,}5\text{ D por milímetro}$**. Se o examinador executar uma ultrassonografia de biometria de contato e comprimir inadvertidamente a córnea com a sonda, ou se o feixe de laser biométrico falhar e medir o olho como tendo $AL = 23{,}0\text{ mm}$ (subestimando o comprimento em apenas $1{,}0\text{ mm}$ em relação aos $24{,}0\text{ mm}$ reais): o algoritmo calculará: $P' = 118{,}5 - (2{,}5 \times 23{,}0) - 38{,}7 = 118{,}5 - 57{,}5 - 38{,}7 = +22{,}30\text{ D}$. O cirurgião implantará uma lente de $+22{,}50\text{ D}$ no olho do paciente. Quando o paciente acordar da cirurgia, essa lente superpotente em um olho que é $1\text{ mm}$ mais longo fará com que os raios paralelos do infinito convirjam muito antes da retina: o paciente sofrerá uma **Surpresa Refrativa Miópica Iatrogênica de cerca de $-2{,}50\text{ Dioptrias}$**, tornando-se míope dependente de óculos para longe para o resto da vida se não for submetido a cirurgia refrativa corneana a laser complementar ou troca cirúrgica da LIO (*LIO exchange*), demonstrando que na biometria oftálmica cada fração de décimo de milímetro é vital para o desfecho visual."
        ),
        (
            r"A **Curva de Adaptação ao Escuro** (Curva de Kohlrausch) descreve quantitativamente o aumento exponencial na sensibilidade luminosa (diminuição do limiar de detecção de fótons) do olho humano após a transição súbita de um ambiente intensamente iluminado para a escuridão absoluta. Essa curva não é uma linha contínua monotônica: ela exibe um perfil bifásico característico com dois ramos temporais distintos separados por um ponto de descontinuidade de inflexão denominado **Intervalo de Cones-Bastonetes** (*Rod-Cone Break* ou Ponto Alfa de Kohlrausch), que ocorre por volta de $7\text{ a } 10\text{ minutos}$ de escuridão. O primeiro segmento rápido é governado pela regeneração dos pigmentos das fotopsinas nos Cones, enquanto o segundo segmento lento e profundo é governado pela lenta regeneração da Rodopsina nos Bastonetes. Explique a base molecular e celular pela qual o limiar de sensibilidade dos cones estabiliza-se rapidamente em um platô modesto após $7\text{ minutos}$, detalhando por que a regeneração contínua da rodopsina nos bastonetes continua elevando a sensibilidade visual por mais de $30\text{ a } 40\text{ minutos}$ na escuridão, atingindo um limiar final de detecção espomboso de mais de **$10.000\text{ vezes}$** mais sensível que o inicial.",
            [
                r"Nos primeiros 7 minutos os cones adaptam-se rapidamente mas possuem um platô de sensibilidade limitado por sua baixa afinidade e cinética de fotorreceptores diurnos; a partir do ponto de inflexão de Kohlrausch aos 7-10 minutos, a lenta regeneração molecular da rodopsina nos bastonetes via ciclo do retinoide assume a dominância da curva, elevando a sensibilidade em quatro ordens de magnitude (mais de 10.000 vezes) até atingir o limiar escotópico quântico final aos 30-40 minutos.",
                "A adaptação ao escuro decorre do crescimento de novos olhos dentro da cavidade orbitária.",
                "A rodopsina adapta-se em dois segundos e os cones levam dez anos para regenerar o pigmento retinal.",
                "O ponto de Kohlrausch é um defeito de nascença que cega o indivíduo sempre que ele desliga a luz.",
                "A sensibilidade ao escuro independe de pigmentos dependendo apenas do calor do sangue nos ouvidos."
            ],
            "A",
            r"Biofísica do primeiro ramo e o platô precoce dos Cones: Quando um indivíduo expõe-se à luz solar intensa, ocorre o 'branqueamento fotoquímico' (*bleaching*) da quase totalidade dos pigmentos da retina. Ao entrar em uma sala em escuridão absoluta, o limiar de detecção luminosa inicial é altíssimo (baixa sensibilidade). Nos primeiros **$5\text{ a } 7\text{ minutos}$**, o primeiro ramo da curva de Kohlrausch despenca vertiginosamente: a regeneração das opsinas dos Cones (vermelho, verde e azul) é extremamente rápida. Contudo, devido às características biofísicas intrínsecas dos cones — que necessitam de centenas de fótons coincidentes para fechar canais e possuem alta taxa de ruído térmico —, a sensibilidade dos cones atinge um platô limite estrito: mesmo completamente regenerados, os cones não conseguem detectar intensidades luminosas abaixo de um determinado limiar fotópico. Se a retina possuísse apenas cones, o ser humano permaneceria funcionalmente cego na penumbra noturna.",
            r"O 'Rod-Cone Break' e a amplificação quântica dos Bastonetes aos 40 minutos: Por volta de **$7\text{ a } 10\text{ minutos}$** de escuridão total, ocorre o **Intervalo Cones-Bastonetes** (*Rod-Cone Break*). A regeneração da Rodopsina nos Bastonetes — mediada pelo transporte lento de $11\text{-cis-retinal}$ a partir do epitélio pigmentar — atinge uma fração estequiométrica crítica de cerca de $10\%$. Nesse ponto exato da curva bifásica, a sensibilidade dos bastonetes ultrapassa a sensibilidade máxima dos cones: o controle do limiar visual é transferido dos cones para os bastonetes. A curva volta a declinar em uma segunda fase de adaptação lenta que se estende por **$30\text{ a } 40\text{ minutos}$**. Os bastonetes exibem uma das mais formidáveis sensibilidades físicas conhecidas na natureza: um bastonete completamente adaptado ao escuro é capaz de responder eletrofisiologicamente à colisão de **um único fóton de luz pura** ($h\nu$). Ao final de 40 minutos de permanência na escuridão, a sensibilidade luminosa da retina humana atinge um fator de amplificação superior a **$10.000\text{ a } 100.000\text{ vezes}$** em relação ao estado de claridade inicial, permitindo a navegação escotópica noturna sob a tênue luz das estrelas."
        ),
        (
            r"A **Aberração Cromática Longitudinal** (LCA, *Longitudinal Chromatic Aberration*) é uma imperfeição intrínseca a todos os sistemas de lentes refrativas biológicas e artificiais, decorrente do fenômeno físico da **Dispersão Cromática da Luz**, formalizada pela Dependência de Cauchy para o índice de refração dos meios oculares em função do comprimento de onda: $n(\lambda) = A + \frac{B}{\lambda^2}$. Como os comprimentos de onda curtos da luz azul ($\lambda \approx 400-450\text{ nm}$) experimentam um índice de refração $n$ mais elevado nos meios transparentes do olho (córnea e cristalino) do que os comprimentos de onda longos da luz vermelha ($\lambda \approx 650-700\text{ nm}$), a luz azul sofre maior desvio refrativo e **converge antes (mais para a frente)** no globo ocular do que a luz vermelha, gerando uma separação dióptrica cromática fisiológica média de cerca de **$2{,}00\text{ Dioptrias}$** entre os extremos do espectro visível no olho humano emétrope. Explique o fundamento biofísico do clássico **Teste Bicromático Vermelho-Verde** (*Duochrome Test*) utilizado rotineiramente em consultórios oftalmológicos para o refinamento preciso da refração esférica, detalhando em que plano da retina os comprimentos de onda verde ($535\text{ nm}$) e vermelho ($620\text{ nm}$) se posicionam e por que a queixa de que 'as letras no fundo verde estão mais nítidas e pretas' indica **hipercorreção miópica (excesso de lente divergente)** em um paciente míope.",
            [
                r"Devido à dispersão, o comprimento de onda verde foca antes e o vermelho foca atrás da retina; no olho perfeitamente corrigido, a retina situa-se exatamente no meio dióptrico e ambos os fundos parecem igualmente nítidos; se o míope relata que as letras no fundo verde estão mais pretas e nítidas, significa que o excesso de lente divergente empurrou o foco excessivamente para trás, posicionando o verde exatamente sobre a retina (hipercorreção/grau negativo em excesso).",
                "O teste duocromo serve para detectar se o paciente é portador de daltonismo congênito para a cor amarela.",
                "A luz vermelha sofre maior desvio que a luz azul porque fótons vermelhos possuem massa gravitacional maior.",
                "A aberração cromática ocular queima o cristalino transformando o olho em um prisma de gelo inorgânico.",
                "Se as letras no verde estão nítidas significa que o paciente deve ser operado de catarata imediatamente."
            ],
            "A",
            r"A física da Dispersão Cromática de Cauchy no Sistema Dióptrico Ocular: Pela lei da dispersão óptica dos meios dielétricos transparentes: o índice de refração de um meio é inversamente proporcional ao quadrado do comprimento de onda da radiação incidente ($n \propto \frac{1}{\lambda^2}$). A córnea ($n \approx 1{,}376$) e o cristalino ($n \approx 1{,}413$) desviam os raios de luz segundo a Lei de Snell-Descartes ($n_1 \sin\theta_1 = n_2 \sin\theta_2$). Como o comprimento de onda da luz azul ($\sim 450\text{ nm}$) e da luz verde ($\sim 535\text{ nm}$) é significativamente mais curto do que o da luz vermelha ($\sim 650\text{ nm}$), o olho exibe maior poder dióptrico para o verde/azul do que para o vermelho: a luz azul e verde converge com maior ângulo e cruza o eixo óptico **mais para a frente (mais anteriormente)** no vítreo, enquanto a luz vermelha converge **mais para trás (mais posteriormente)**. Em um olho humano perfeitamente emétrope e calibrado para o amarelo ($570\text{ nm}$, centro de máxima sensibilidade fotópica): o foco do verde localiza-se ligeiramente à frente da retina (cerca de $-0{,}25\text{ D}$) e o foco do vermelho localiza-se simetricamente atrás da retina (cerca de $+0{,}25\text{ D}$). Como a retina situa-se exatamente na bissetriz dióptrica equidistante entre os dois comprimentos de onda, os círculos de difusão em ambos os lados são idênticos em tamanho: o indivíduo relata que os optotipos pretos projetados sobre o fundo vermelho e sobre o fundo verde exibem exatamente o mesmo contraste e nitidez.",
            r"O Raciocínio Clínico no Teste Duocromo e a armadilha da Hipercorreção Miópica: No exame de refração subjetiva em consultório, o oftalmologista projeta na lousa uma tabela bipartida com metade dos caracteres sobre fundo vermelho e metade sobre fundo verde: 1) Se o paciente míope estiver *subcorrigido* (com falta de grau negativo): todo o bloco de focos ópticos situa-se anteriormente à retina; o foco vermelho (que está mais para trás) estará mais próximo da superfície retiniana do que o verde: o paciente informará espontaneamente que **'as letras no fundo vermelho parecem muito mais nítidas, pretas e destacadas'**; 2) Por outro lado, se o médico adicionar lentes negativas em excesso: o poder divergente excessivo empurra todo o feixe luminoso artificialmente para trás. O foco verde (que estava antes da retina) é empurrado exatamente para cima do plano da retina, enquanto o foco vermelho é jogado profundamente para trás no espaço retro-retiniano. O paciente míope afirmará que **'as letras no fundo verde estão mais nítidas e brilhantes'**. Essa queixa é a bandeira vermelha clássica da **Hipercorreção Miópica (Super-Prescrição de Grau Negativo)**. Prescrever óculos com excesso de dioptrias negativas força o músculo ciliar do paciente jovem a contrair-se ininterruptamente em acomodação compensatória sustentada para puxar o foco de volta para a retina, provocando astenopia crônica severa, espasmo acomodativo e cefaleia ao fim do dia. O teste bicromático vermelho-verde utiliza a dispersão física de Cauchy como um sensor nanométrico que impede o erro de supercorreção médica."
        ),
        (
            r"A estabilidade funcional e a transparência óptica da superfície anterior da córnea dependem criticamente da integridade biofísica do **Filme Lacrimal Pré-Corneano**, uma película estruturada de apenas $3\text{ a } 5\text{ }\mu\text{m}$ de espessura que reveste o epitélio. O modelo histológico clássico organiza o filme lacrimal em três camadas bioquímicas interdependentes: 1) A camada lipídica superficial externa (secretada pelas **Glândulas de Meibomius** tarsais das pálpebras); 2) A camada aquosa intermediária espessa (secretada pela glândula lacrimal principal e glândulas acessórias de Krause e Wolfring); 3) A camada mucosa profunda em contato direto com o epitélio (secretada pelas **Células Caliciformes** da conjuntiva na forma de mucinas gelatinosas como a $\text{MUC5AC}$, associadas a mucinas transmembranares do glicocálice microviloso epitelial $\text{MUC1, MUC4, MUC16}$). A disfunção crônica das glândulas de Meibomius por obstrução ductal desencadeia a forma mais comum de **Ceratoconjuntivite Seca (Olho Seco Evaporativo)**. Explique o papel hidrofóbico da camada lipídica na redução da taxa de evaporação da lágrima, detalhe o teste clínico do **Tempo de Quebra do Filme Lacrimal** (TBUT com fluoresceína sódica) e fundamente por que a **Hiperosmolaridade Lacrimal** resultante da evaporação acelerada deflagra uma cascata inflamatória mediada por $\text{MAPK}$ e metaloproteinases ($\text{MMP-9}$) que danifica as junções de oclusão do epitélio corneano, gerando ceratite pontuada e flutuações severas na acuidade visual.",
            [
                r"A camada lipídica atua como barreira hidrofóbica diminuindo a evaporação da lágrima em mais de 90%; sua disfunção colapsa o TBUT para menos de 5 segundos, acelerando a perda de água e induzindo hiperosmolaridade lacrimal; o estresse hiperosmótico ativa a via MAPK p38 nos ceratócitos secretando citocinas inflamatórias e MMP-9 que rompem junções intercelulares, descamando o epitélio corneano em ceratite pontuada com quebra da superfície óptica perfeita.",
                "As glândulas de Meibomius produzem osso mineral que protege o olho contra impactos de vento.",
                "O filme lacrimal é formado por óleo diesel puro que queima as impurezas do ar na córnea.",
                "O olho seco decorre da produção excessiva de água salgada que afoga os fotorreceptores da retina.",
                "O teste de quebra do filme lacrimal com fluoresceína serve para tingir a esclera branca na cor verde."
            ],
            "A",
            r"Biofísica da Arquitetura Trilaminar do Filme Lacrimal: A córnea nua é um tecido celular hidrofóbico que não seria uniformemente molhado pela água se não fosse a camada mucosa profunda: as glicoproteínas hidrofílicas densamente glicosiladas de mucina **$\text{MUC5AC}$** ancoram-se no glicocálice das microvilosidades do epitélio corneano, convertendo a superfície da córnea em uma interface altamente hidrofílica (*wettable*). Sobre essa base mucosa repousa a camada aquosa intermediária ($98\%$ de água contendo lisozima, lactoferrina e eletrólitos). Contudo, em temperatura corporal ($35^\circ\text{C}$) em ambiente com ar seco, essa finíssima lâmina aquosa evaporaria em frações de segundo. Na superfície externa da lágrima flutua a **Camada Lipídica Superficial** (uma monocamada de ceras, ésteres de colesterol e fosfolipídios polares sintetizados pelas **Glândulas de Meibomius** da borda palpebral). A camada lipídica atua como um 'escudo hidrofóbico de baixa tensão superficial': ela **reduz a taxa de evaporação da lágrima em mais de $90-95\%$**, garantindo que a superfície óptica do olho permaneça uma lente esférica lisa e hidratada entre as piscadas palpebrais sucessivas.",
            r"O Ciclo Vicioso da Hiperosmolaridade e a Queda do TBUT na Doença do Olho Seco: Quando as glândulas de Meibomius sofrem obstrução ductal por queratinização e alteração do perfil lipídico (*Blefarite / Disfunção das Glândulas de Meibomius*), a camada lipídica torna-se descontínua e fragmentada. No exame clínico com lâmpada de fenda instila-se colírio de *Fluoresceína Sódica*: o **Tempo de Quebra do Filme Lacrimal** (**TBUT**, *Tear Break-Up Time*) — o intervalo temporal entre uma piscada completa e o aparecimento espontâneo das primeiras manchas secas escuras na fluoresceína — **despenca de valores normais ($> 10\text{ segundos}$) para valores patológicos de menos de $3\text{ a } 5\text{ segundos}$**. Com a quebra ultraveloz da lágrima, a evaporação acelerada da água líquida deixa para trás os solutos e eletrólitos minerais concentrados: a lágrima entra em estado de **Hiperosmolaridade Lacrimal** ($> 316\text{ mOsm/L}$). O estresse osmótico atua como um potente estímulo lesivo para as células epiteliais da córnea: despolariza a membrana e ativa as cinases de estresse intracelular **$\text{p38 MAPK}$** e o fator nuclear **$\text{NF-}\kappa\text{B}$**. As células epiteliais secretam uma enxurrada de citocinas pró-inflamatórias ($\text{TNF}-\alpha$, $\text{IL}-1\beta$) e ativam a enzima proteolítica **$\text{MMP-9}$** (Metaloproteinase de Matriz 9). A MMP-9 digere as proteínas de ancoragem das zônulas de oclusão (*Tight Junctions*) e desmossomos: o epitélio descama e surgem erosões microscópicas puntiformes (*Ceratite Pontuada Superficial*). A superfície refratora anterior do olho perde sua homogeneidade óptica, transformando-se em uma superfície áspera e irregular que espalha a luz por difração caótica: o paciente queixa-se de ardência lancinante, sensação de areia nos olhos, fotofobia e **visão borrada flutuante** que piora ao usar telas e melhora temporariamente toda vez que ele pisca com força."
        ),
        (
            r"A avaliação objetiva quantitativa da integridade funcional das camadas neurais da retina e da condução axônica do nervo óptico apoia-se em exames biofísicos de eletrofisiologia visual clínica padronizados internacionalmente pela sociedade $\text{ISCEV}$ (*International Society for Clinical Electrophysiology of Vision*), com destaque para o **Eletrorretinograma de Campo Total** (ERG de Campo Total) e o **Potencial Evocado Visual** (PEV). No traçado clássico de um ERG obtido após adaptação ao escuro sob estímulo luminoso padronizado, registra-se uma onda bifásica característica composta por: uma **Onda $a$** inicial negativa (deflexão para baixo), imediatamente sucedida por uma **Onda $b$** positiva de alta voltagem (deflexão para cima). Explique a origem celular e biofísica específica da **Onda $a$** (corrente de hiperpolarização dos fotorreceptores cones e bastonetes) e da **Onda $b$** (despolarização das células bipolares On associada a correntes transretinianas de potássio amortecidas pelas células da glia de Müller), e fundamente por que em doenças como a **Retinose Pigmentar** ocorre a extinção eletrofisiológica precoce da onda $a$ escotópica, enquanto na isquemia aguda da Artéria Central da Retina observa-se o clássico traçado de **ERG Negativo** (onda $a$ preservada com abolição completa da onda $b$).",
            [
                r"A onda a negativa reflete a hiperpolarização primária dos fotorreceptores pelo fechamento de canais de sódio; a onda b positiva reflete a despolarização das células bipolares On e correntes de K+ das células gliais de Müller; na oclusão da artéria central da retina, a onda b desaparece gerando o 'ERG negativo' porque as camadas internas bipolares são irrigadas pela artéria central e sofrem necrose, enquanto os fotorreceptores (onda a) sobrevivem nutridos pela circulação coroidiana profunda.",
                "A onda a mede a contração mecânica dos músculos da pálpebra superior e a onda b mede a lágrima.",
                "O eletrorretinograma registra exclusivamente ondas de som ultrassônico emitidas pelo cristalino.",
                "Na retinose pigmentar a onda a atinge dez mil volts explodindo os eletrodos de contato da córnea.",
                "A onda b é gerada exclusivamente por bactérias que habitam o humor vítreo da câmara posterior."
            ],
            "A",
            r"Gênese Eletrofisiológica da Onda $a$ e da Onda $b$ no ERG de Campo Total: O Eletrorretinograma registra as correntes elétricas macroscópicas extracelulares que fluem radialmente através de toda a espessura da retina em resposta a um flash calibrado de luz difusa, captadas por um eletrodo de lente de contato assentado sobre a córnea em relação a um eletrodo de referência: 1) **A Onda $a$ (Deflexão Negativa Precoce):** Com latência ultracurta de cerca de $10-15\text{ ms}$, surge como uma rápida deflexão descendente negativa. Ela é a expressão biofísica pura da **Hiperpolarização dos Fotorreceptores** (bastonetes e cones). A absorção de fótons fecha os canais CNG no segmento externo: a supressão da 'Corrente de Escuridão' gera um sumidouro líquido de corrente extracelular positiva fluindo do segmento interno para o externo, o qual é registrado no eletrodo corneano como uma voltagem negativa estritamente proporcional ao número de fotorreceptores funcionais ativados; 2) **A Onda $b$ (Deflexão Positiva Tardia e Ampla):** Poucos milissegundos após a onda $a$, o traçado inverte bruscamente sua polaridade em uma vigorosa deflexão ascendente de alta amplitude ($300\text{ a } 600\text{ }\mu\text{V}$). A onda $b$ não é gerada pelos fotorreceptores, mas pela despolarização em massa das **Células Bipolares de Centro-On** na camada nuclear interna. Conforme as células bipolares despolarizam-se pelo influxo de cátions, elas liberam íons $\text{K}^+$ no espaço extracelular. As grandes células gliais de sustentação da retina — as **Células de Müller** — captam esse excesso de potássio e conduzem correntes elétricas transretinianas de tamponamento espacial do fundo do olho em direção à membrana limitante interna e córnea, erigindo a colossal onda $b$ positiva.",
            r"A Fisiopatologia Vascular do 'ERG Negativo' e a Retinose Pigmentar: A dissociação eletrofisiológica entre as ondas $a$ e $b$ fornece o mais poderoso mapa diagnóstico não invasivo das doenças retinianas devido à **Dupla Vascularização Independente da Retina Humana**: 1) Na **Retinose Pigmentar** (uma distrofia retiniana hereditária progressiva com mutações no gene da rodopsina *RHO* ou na fosfodiesterase *PDE6B*): o alvo primário da destruição apoptótica são os fotorreceptores bastonetes. Desde os estágios iniciais, a amplitude da **Onda $a$ escotópica decresce progressivamente até extinguir-se por completo**, confirmando a perda física dos segmentos externos dos bastonetes; 2) Em contraste patognomônico, na **Oclusão Aguda da Artéria Central da Retina** (AVC isquêmico do olho por embolia arterial): a artéria central da retina nutre exclusivamente as camadas retinianas internas (células ganglionares, células amácrinas e células bipolares), enquanto os fotorreceptores e o epitélio pigmentar da retina profunda são nutridos por difusão a partir da rica circulação vascular independente dos capilares da **Coroide** (suprida pelas artérias ciliares posteriores curtas). Na oclusão da artéria central: as células bipolares entram em necrose isquêmica imediata — a **Onda $b$ desaparece completamente**. Contudo, os fotorreceptores permanecem vivos e viáveis pela nutrição coroidiana: ao disparar o flash de luz, os fotorreceptores hiperpolarizam-se normalmente, gerando uma onda $a$ negativa perfeitamente preservada e profunda que nunca se recupera para cima (*Traçado de ERG Negativo / Onda Eletrofisiológica em Degrau*). Esse padrão comprova inequivocamente a lesão isquêmica restrita às camadas pós-fotorreceptoras internas, constituindo a assinatura biofísica definitiva da isquemia arterial retiniana."
        )
    ]

    # Processa Básicas
    for i, (enunciado, alts, gab, exp) in enumerate(basicas, 1):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF06CI08 | dificuldade: basico | objeto: fisiologia-visao-humana-optica-lentes-corretivas -->")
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
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF06CI08 | dificuldade: intermediario | objeto: fisiologia-visao-humana-optica-lentes-corretivas -->")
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
    print(f"Básicas: {len(basicas)}, Intermediárias: {len(intermediarias)}, Difíceis: {len(dificeis)}")

    for i, (enunciado, alts, gab, et1, et2) in enumerate(dificeis, 41):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF06CI08 | dificuldade: dificil | objeto: fisiologia-visao-humana-optica-lentes-corretivas -->")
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
    lines.append("- GUYTON, Arthur C.; HALL, John E. Tratado de Fisiologia Médica. 13. ed. Rio de Janeiro: Elsevier, 2017.")
    lines.append("- HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. Fundamentos de Física: Óptica e Física Moderna. 10. ed. Rio de Janeiro: LTC, 2016. v. 4.")
    lines.append("- HECHT, Eugene. Optics. 4. ed. San Francisco: Addison-Wesley, 2002.")
    lines.append("- SILVERTHORN, Dee Unglaub. Fisiologia Humana: Uma Abordagem Integrada. 7. ed. Porto Alegre: Artmed, 2017.")
    lines.append("")

    conteudo = "\n".join(lines)
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(conteudo)
    print(f"Rascunho salvo em {tmp}. Total de questões escritas: {len(basicas) + len(intermediarias) + len(dificeis)}")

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

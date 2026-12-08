# -*- coding: utf-8 -*-
"""
Script gerador da lista de 60 exercícios atômicos de Ciências do 6º Ano - Capítulo 05:
Objeto de Conhecimento: Estrutura celular, organelas e a célula como unidade vital
Habilidade: EF06CI05
Destino: content/fundamental-2/6-ano/ciencias/cap-05-celula-unidade-da-vida/ebooks/ef06ci05-exercicios.md
"""

import sys
import subprocess

def main():
    dest = "content/fundamental-2/6-ano/ciencias/cap-05-celula-unidade-da-vida/ebooks/ef06ci05-exercicios.md"
    tmp = "temp_draft.md"

    lines = []
    lines.append("---")
    lines.append('série: "6º Ano do Ensino Fundamental"')
    lines.append('disciplina: "Ciências"')
    lines.append('objeto_de_conhecimento: "Estrutura celular, organelas e a célula como unidade vital"')
    lines.append('ebook_fonte: "content/fundamental-2/6-ano/ciencias/cap-05-celula-unidade-da-vida/ebooks/ef06ci05.md"')
    lines.append('habilidades: "EF06CI05"')
    lines.append("total_exercicios: 60")
    lines.append("distribuicao:")
    lines.append("  basico: 20")
    lines.append("  intermediario: 20")
    lines.append("  dificil: 20")
    lines.append("---")
    lines.append("")
    lines.append("# Lista de Exercícios: Estrutura Celular, Organelas e Teoria Celular")
    lines.append("")
    lines.append("## Nível Básico (Questões 1-20)")
    lines.append("")

    basicas = [
        (
            "De acordo com a clássica Teoria Celular formulada no século XIX por Schleiden, Schwann e Virchow, qual é o princípio biológico fundamental sobre a constituição dos seres vivos?",
            [
                "Todos os seres vivos são constituídos por uma ou mais células, que representam as unidades estruturais e funcionais da vida.",
                "Apenas os animais de grande porte possuem células, enquanto plantas e fungos são minerais contínuos.",
                "As células nascem espontaneamente a partir de água da chuva parada e calor do Sol.",
                "O corpo humano é formado exclusivamente por ossos e sangue, sem nenhuma organização celular.",
                "As células são estruturas imaginárias que deixam de existir quando o organismo adormece à noite."
            ],
            "A",
            "A Teoria Celular postula que todos os organismos vivos são formados por células e que toda célula provém de outra célula preexistente."
        ),
        (
            "Quais são os três componentes estruturais básicos presentes em todas as células vivas conhecidas na Terra?",
            [
                "Membrana plasmática, citoplasma e material genético (DNA).",
                "Parede celular de pedra, pulmões e coração musculoso.",
                "Carioteca membranosa, cloroplastos verdes e pelos externos.",
                "Ossos de sustentação, clorofila e dentes molares afiados.",
                "Casca impermeável de queratina, penas e sangue quente."
            ],
            "A",
            "Toda célula, seja procarionte ou eucarionte, possui membrana plasmática como envoltório, citoplasma metabólico e DNA como código hereditário."
        ),
        (
            "Qual é a principal função da membrana plasmática celular segundo o modelo do mosaico fluido?",
            [
                "Exercer permeabilidade seletiva, controlando a entrada de nutrientes e a saída de resíduos da célula.",
                "Impedir para sempre que qualquer substância química atravesse o espaço intracelular.",
                "Queimar o oxigênio atmosférico gerando chamas contínuas no interior do núcleo.",
                "Produzir ossos duros de sustentação para que a célula consiga andar pelo solo.",
                "Transformar a água pura em sangue arterial de cor vermelha brilhante no citosol."
            ],
            "A",
            "A membrana plasmática atua como uma barreira semipermeável seletiva que regula o fluxo de solutos e solventes mantendo a homeostase."
        ),
        (
            "Qual característica marcante diferencia fundamentalmente uma célula procarionte (como uma bactéria) de uma célula eucarionte?",
            [
                "A célula procarionte não possui núcleo individualizado por membrana (carioteca), tendo seu DNA disperso no nucleoide.",
                "A célula procarionte possui um cérebro microscópico completo com neurônios pensantes.",
                "A célula eucarionte não possui DNA nem nenhum tipo de código genético hereditário.",
                "A célula procarionte é formada por metal inoxidável enquanto a eucarionte é de borracha.",
                "A célula eucarionte vive apenas dentro de vulcões quentes no fundo dos oceanos."
            ],
            "A",
            "Procariontes não possuem envoltório nuclear (carioteca) nem organelas membranosas, características presentes nos eucariontes."
        ),
        (
            "Qual organela citoplasmática é conhecida como a 'usina de energia' da célula eucarionte por realizar a respiração celular aeróbia e produzir ATP?",
            [
                "Mitocôndria.",
                "Complexo Golgiense.",
                "Lisossomo digestivo.",
                "Centríolo polar.",
                "Vacúolo de suco."
            ],
            "A",
            "As mitocôndrias realizam a respiração celular, oxidando nutrientes orgânicos com oxigênio para sintetizar moléculas de ATP ricas em energia."
        ),
        (
            "Qual estrutura citoplasmática microscópica é a responsável direta pela síntese de proteínas em todas as células, incluindo bactérias?",
            [
                "Ribossomo.",
                "Peroxissomo.",
                "Tonoplasto.",
                "Carioteca.",
                "Mesossomo."
            ],
            "A",
            "Os ribossomos são complexos ribonucleoproteicos que realizam a tradução do RNA mensageiro em cadeias de polipeptídeos e proteínas."
        ),
        (
            "No núcleo da célula eucarionte, qual molécula armazena as instruções genéticas hereditárias que determinam as características do organismo?",
            [
                "Ácido Desoxirribonucleico (DNA).",
                "Ácido sulfúrico mineral concentrado.",
                "Cloreto de sódio dissolvido puro.",
                "Dióxido de carbono comprimido.",
                "Gás oxigênio liquefeito a frio."
            ],
            "A",
            "O DNA codifica a informação genética na sequência de suas bases nitrogenadas, transmitindo o plano de construção celular aos descendentes."
        ),
        (
            "Qual organela membranosa formada por sacos achatados atua como uma 'central de empacotamento e exportação' de substâncias da célula?",
            [
                "Complexo Golgiense (Aparelho de Golgi).",
                "Cloroplasto fotossintético.",
                "Parede celular celulósica.",
                "Centríolo locomotor.",
                "Glioxissomo vegetal."
            ],
            "A",
            "O Complexo Golgiense recebe proteínas e lipídios do retículo endoplasmático, modifica-os bioquimicamente e despacha-os em vesículas secretoras."
        ),
        (
            "Qual organela esférica repleta de enzimas digestivas atua como o 'estômago da célula', realizando a digestão intracelular e reciclagem de componentes velhos?",
            [
                "Lisossomo.",
                "Mitocôndria.",
                "Cromoplasto.",
                "Cílios móveis.",
                "Nucléolo central."
            ],
            "A",
            "Os lisossomos contêm hidrolases ácidas que degradam partículas fagocitadas e realizam autofagia de organelas desgastadas."
        ),
        (
            "Qual das seguintes estruturas é exclusiva das células vegetais, estando ausente na imensa maioria das células animais?",
            [
                "Cloroplasto.",
                "Mitocôndria.",
                "Membrana plasmática.",
                "Ribossomo citosólico.",
                "Núcleo com DNA."
            ],
            "A",
            "Os cloroplastos contêm clorofila e realizam a fotossíntese em células vegetais e algas, não existindo em células de animais."
        ),
        (
            "Qual é a função da parede celular de celulose que envolve externamente as células dos vegetais?",
            [
                "Fornecer sustentação mecânica, proteção física e resistência contra o rompimento por excesso de água.",
                "Bombear sangue para o caule das árvores através de pulsações cardíacas automáticas.",
                "Permitir que a planta nade em lagos buscando presas animais durante a noite de lua cheia.",
                "Queimar as folhas secas da planta para gerar cinzas nutritivas ao redor da raiz.",
                "Impedir que a luz solar entre na planta garantindo escuridão absoluta nos tecidos."
            ],
            "A",
            "A parede celular celulósica é uma armadura semirrígida que protege a célula contra lise osmótica em meio hipotônico e confere rigidez aos tecidos."
        ),
        (
            "O vacúolo de suco celular central, que pode ocupar até 90% do volume interno de uma célula vegetal adulta, tem como função principal:",
            [
                "Armazenar água e substâncias dissolvidas, atuando no equilíbrio osmótico e turgescência da planta.",
                "Produzir espermatozoides e óvulos para reprodução animal nas folhas superiores.",
                "Aquecer a planta até cem graus Celsius para afastar insetos herbívoros da horta.",
                "Eliminar o oxigênio da Terra para que as plantas possam respirar nitrogênio líquido.",
                "Substituir o núcleo celular controlando os sentimentos e emoções do vegetal."
            ],
            "A",
            "O vacúolo central regula o turgor osmótico da célula vegetal contra a parede celular, mantendo folhas e caules jovens eretos e túrgidos."
        ),
        (
            "O Retículo Endoplasmático Rugoso (RER) recebe essa denominação porque apresenta em sua superfície externa:",
            [
                "Centenas de ribossomos aderidos à sua membrana, atuando na síntese de proteínas para exportação.",
                "Espinhos afiados de calcário para defender a célula contra vírus invasores da saliva.",
                "Grãos de areia recolhidos do solo para ajudar na mastigação de carboidratos.",
                "Microchips metálicos que conduzem correntes elétricas de telefonia móvel.",
                "Pedaços de ossos triturados que aumentam o peso da célula dentro do tecido."
            ],
            "A",
            "A granulosidade do RER decorre da presença de ribossomos fixados à sua face citoplasmática, conferindo papel chave na tradução de proteínas de secreção."
        ),
        (
            "O Retículo Endoplasmático Liso (REL) não possui ribossomos e atua em funções fundamentais como:",
            [
                "A síntese de lipídios e fosfolipídios e a detoxificação de álcool e medicamentos no fígado.",
                "A produção exclusiva de clorofila verde para que os seres humanos façam fotossíntese.",
                "O armazenamento de ar seco para permitir que o coração funcione sem oxigênio.",
                "A digestão de pedras ingeridas pelo estômago de animais de fazenda.",
                "A fabricação de lentes de vidro óptico dentro dos olhos dos mamíferos."
            ],
            "A",
            "O REL é especializado no metabolismo lipídico (síntese de colesterol e esteroides) e na neutralização/inativação de xenobióticos e toxinas no tecido hepático."
        ),
        (
            "Qual organela celular vegetal contém o pigmento verde clorofila e é o local exclusivo onde ocorre a fotossíntese?",
            [
                "Cloroplasto.",
                "Centríolo.",
                "Lisossomo.",
                "Ribossomo.",
                "Peroxissomo."
            ],
            "A",
            "Os cloroplastos capturam fótons solares através de clorofilas em suas membranas tilacoides, transformando CO2 e água em açúcares na fotossíntese."
        ),
        (
            "Durante a divisão celular em células animais, qual estrutura de microtúbulos organiza os polos e orienta a separação dos cromossomos?",
            [
                "Centríolos.",
                "Parede celular.",
                "Vacúolo de suco celular.",
                "Complexo Golgiense.",
                "Tonoplasto."
            ],
            "A",
            "Os centríolos formam o fuso mitótico que traciona os cromossomos para os polos opostos da célula durante a mitose e a meiose."
        ),
        (
            "Em relação ao número de células que compõem o corpo dos seres vivos, bactérias e protozoários que possuem o corpo formado por apenas uma única célula são classificados como:",
            [
                "Unicelulares.",
                "Pluricelulares (multicelulares).",
                "Acelulares totais.",
                "Fósseis inanimados.",
                "Minerais inorgânicos."
            ],
            "A",
            "Organismos unicelulares executam todas as funções vitais de nutrição, reprodução e excreção no âmbito de uma única célula autônoma."
        ),
        (
            "Os seres humanos, as árvores frutíferas e os animais vertebrados são formados por trilhões de células integradas em tecidos e órgãos. Esses seres são chamados de:",
            [
                "Pluricelulares (ou multicelulares).",
                "Unicelulares microscópicos.",
                "Vírus bacteriófagos puros.",
                "Parasitas intracelulares obrigatórios.",
                "Compostos atômicos desprovidos de vida."
            ],
            "A",
            "Organismos multicelulares possuem milhões ou trilhões de células diferenciadas e especializadas que atuam de forma coordenada e cooperativa."
        ),
        (
            "Qual organela citoplasmática é especializada em quebrar a água oxigenada tóxica (peróxido de hidrogênio, H2O2) em água líquida e gás oxigênio por meio da enzima catalase?",
            [
                "Peroxissomo.",
                "Lisossomo.",
                "Ribossomo.",
                "Centríolo.",
                "Parede de celulose."
            ],
            "A",
            "Os peroxissomos contêm a enzima catalase, que neutraliza o peróxido de hidrogênio (H2O2) gerado pelo metabolismo oxidativo, protegendo a célula."
        ),
        (
            "O que é o citoplasma de uma célula eucarionte viva?",
            [
                "O espaço interno delimitado pela membrana plasmática, preenchido pelo citosol fluido, citoesqueleto e diversas organelas funcionais.",
                "Uma camada dura de concreto que impede a passagem de sangue pelo corpo humano.",
                "Um osso redondo localizado exclusivamente no centro do crânio dos vertebrados.",
                "Um gás rarefeito inflamável que substitui o oxigênio atmosférico no repouso.",
                "Uma cavidade vazia preenchida por vácuo absoluto similar ao espaço sideral."
            ],
            "A",
            "O citoplasma compreende o citosol aquoso com íons e enzimas, a rede de filamentos do citoesqueleto e o conjunto de organelas celulares metabólicas."
        )
    ]

    intermediarias = [
        (
            "A Teoria Endossimbiótica formulada pela bióloga Lynn Margulis na década de 1960 explica a origem evolutiva de quais duas organelas fundamentais das células eucariontes?",
            [
                "Mitocôndrias e cloroplastos.",
                "Complexo Golgiense e lisossomos.",
                "Ribossomos e centríolos.",
                "Parede celular e vacúolo central.",
                "Retículo endoplasmático liso e rugoso."
            ],
            "A",
            "Mitocôndrias e cloroplastos evoluíram a partir de bactérias aeróbias e cianobactérias ancestrais englobadas por protoeucariontes em simbiose mútua."
        ),
        (
            "Quais evidências bioquímicas e genéticas incontestáveis comprovam a Teoria Endossimbiótica para mitocôndrias e cloroplastos no interior de nossas células?",
            [
                "Possuem DNA circular próprio similar ao bacteriano, ribossomos 70S e capacidade de autoduplicação binária independente do núcleo celular.",
                "Possuem ossos de cálcio e realizam digestão gástrica idêntica à do estômago humano.",
                "São cobertas por pelos de lã e realizam respiração pulmonar com brônquios microscópicos.",
                "Não possuem nenhuma molécula orgânica sendo formadas apenas por vidro mineral e areia.",
                "Desaparecem do corpo humano quando a pessoa bebe água gelada ou toma sol na praia."
            ],
            "A",
            "Ambas as organelas possuem dupla membrana, genoma circular independente, ribossomos procarióticos (70S) e divisão por fissão binária similar a bactérias."
        ),
        (
            "Ao observar células da epiderme de cebola tratadas com solução salina concentrada (meio hipertônico) ao microscópio óptico, nota-se que a membrana plasmática e o citoplasma encolhem-se afastando-se da parede celular rígida. Como se chama esse fenômeno osmótico?",
            [
                "Plasmólise celular.",
                "Turgência máxima.",
                "Lise osmótica de ruptura.",
                "Endocitose fagocitária.",
                "Divisão celular por mitose."
            ],
            "A",
            "Em meio hipertônico, a água sai da célula vegetal por osmose: o vacúolo e citoplasma murcham retraindo-se da parede rígida na plasmólise."
        ),
        (
            "Por que uma célula animal (como uma hemácia humana) se rompe (sofre lise) quando colocada em água destilada pura (meio hipotônico), enquanto uma célula vegetal colocada na mesma água permanece íntegra e túrgida?",
            [
                "Porque a célula vegetal possui uma parede celular celulósica rígida e resistente que suporta a pressão osmótica interna de turgor, enquanto a hemácia animal é delimitada apenas pela frágil membrana plasmática.",
                "Porque a célula vegetal queima toda a água destilada transformando o líquido em vapor quente.",
                "Porque a hemácia animal é composta exclusivamente de ferro que derrete em contato com água doce.",
                "Porque a célula vegetal não possui citoplasma vivendo apenas de vácuo mineral interno.",
                "Porque a água destilada atrai magneticamente a hemácia quebrando a célula contra a gravidade."
            ],
            "A",
            "A parede celular da célula vegetal exerce pressão contrária (pressão de turgor), impedindo a expansão volumétrica excessiva e a lise celular."
        ),
        (
            "O Modelo do Mosaico Fluido para a membrana plasmática descreve uma bicamada fosfolipídica na qual as moléculas possuem comportamento anfipático. O que significa afirmar que os fosfolipídios são anfipáticos?",
            [
                "Possuem uma cabeça polar hidrofílica (que tem afinidade pela água) e duas caudas apolares hidrofóbicas de ácidos graxos (que repelem a água).",
                "São substâncias radioativas pesadas que emitem partículas alfa quando entram em contato com sais.",
                "São compostos formados por ouro metálico maciço com propriedades ferromagnéticas puras.",
                "São solutos voláteis que evaporam espontaneamente na temperatura normal do corpo humano.",
                "Possuem cargas elétricas que se anulam transformando o sangue em pedra sólida no frio."
            ],
            "A",
            "A natureza anfipática orienta as cabeças polares fosfato para os meios aquosos (extra e intracelular) e as caudas de ácidos graxos para o interior apolar da bicamada."
        ),
        (
            "A glicólise é a etapa inicial de degradação da glicose em piruvato para geração de energia metabólica. Em qual compartimento celular a glicólise ocorre?",
            [
                "Livremente no citosol (matriz citoplasmática aquosa).",
                "Exclusivamente no interior do nucléolo celular.",
                "Dentro das cristas internas da mitocôndria.",
                "No espaço entre as paredes celulares das folhas.",
                "Na cavidade estomacal do lisossomo secundário."
            ],
            "A",
            "A glicólise é uma via metabólica anaeróbia universal que ocorre no citosol celular, sem necessidade de membranas ou organelas especializadas."
        ),
        (
            "O citoesqueleto das células eucariontes é formado por microtúbulos, microfilamentos de actina e filamentos intermediários. Qual é a importância vital dessa rede proteica?",
            [
                "Manter a forma geométrica da célula, ancorar organelas no espaço e permitir o transporte intracelular de vesículas motoras.",
                "Produzir gás oxigênio puro a partir da quebra de proteínas musculares do corpo.",
                "Aquecer o corpo a duzentos graus Celsius para esterilizar bactérias do sangue.",
                "Transformar a glicose do alimento em pedras minerais rígidas de calcário puro.",
                "Substituir o coração bombeando sangue pelos vasos capilares sem uso de pressão."
            ],
            "A",
            "O citoesqueleto atua como esqueleto e trilho celular: orienta o tráfego de vesículas via dineínas e cinesinas, organiza o fuso mitótico e suporta tensões mecânicas."
        ),
        (
            "Em espermatozoides humanos, nota-se uma enorme concentração de mitocôndrias organizadas em espiral na peça intermediária, exatamente na base do flagelo. Qual é a justificativa funcional para esse arranjo celular?",
            [
                "Fornecer um suprimento abundante de ATP necessário para abastecer o batimento mecânico vigoroso do flagelo em direção ao ovócito.",
                "Colorir a cauda do espermatozoide de verde fluorescente para enxergar no escuro.",
                "Destruir o óvulo através de enzimas digestivas antes da fertilização ocorrer.",
                "Diminuir a velocidade de natação para evitar que o gameta se canse rapidamente.",
                "Transformar o sêmen em gelo sólido para resistir à acidez do trato feminino."
            ],
            "A",
            "O batimento flagelar depende da hidrólise contínua de ATP pelas dineínas axonemais; as mitocôndrias fornecem essa energia química metabolicamente."
        ),
        (
            "O nucléolo é uma região intranuclear eletrodensa desprovida de membrana que pode ser observada com nitidez ao microscópio. Qual é a sua principal função biológica?",
            [
                "Atuar na síntese e transcrição de RNA ribossômico (rRNA) e na montagem das subunidades dos ribossomos.",
                "Produzir lipídios para exportação celular em vesículas do complexo golgiense.",
                "Queimar os nutrientes alimentares na cadeia respiratória de transporte de elétrons.",
                "Capturar a luz solar para realizar fotossíntese no interior dos neurônios cerebrais.",
                "Armazenar urina celular que é eliminada pelo suor durante a noite de sono."
            ],
            "A",
            "O nucléolo congrega genes de RNA ribossômico que são transcritos e montados com proteínas importadas do citoplasma, gerando subunidades ribossômicas."
        ),
        (
            "A Bomba de Sódio e Potássio (Na+/K+ ATPase) é um mecanismo de transporte ativo presente na membrana de quase todas as células animais. O que a caracteriza biologicamente?",
            [
                "Transporta íons contra seus gradientes de concentração (bombeando 3 íons sódio para fora e 2 íons potássio para dentro) consumindo energia de ATP.",
                "Transporta glicose a favor do gradiente sem nenhum gasto energético para a célula.",
                "Evapora o sal do sangue transformando o líquido extracelular em ar atmosférico puro.",
                "Bloqueia a passagem de elétrons paralisando os batimentos cardíacos permanentemente.",
                "Funciona apenas durante o congelamento do corpo humano em câmaras de gelo seco."
            ],
            "A",
            "A Na+/K+ ATPase mantém o potencial de repouso elétrico transmembrana e o volume celular expulsando 3 Na+ e internalizando 2 K+ contra gradientes com gasto de 1 ATP."
        ),
        (
            "Células do pâncreas humano que secretam insulina e glucagon e células plasmáticas que secretam anticorpos apresentam um desenvolvimento extraordinário de qual organela?",
            [
                "Retículo Endoplasmático Rugoso (RER) associado ao Complexo Golgiense.",
                "Cloroplastos verdes e vacúolos centrais de suco celular vegetal.",
                "Centríolos múltiplos em espiral sem nenhuma membrana ao redor.",
                "Parede celular de sílica e casca externa de celulose espessa.",
                "Cílios móveis na superfície que realizam natação contínua no sangue."
            ],
            "A",
            "Células especializadas na síntese e secreção maciça de proteínas e peptídeos possuem RER volumoso e cisternas de Golgi hiperdesenvolvidas para transporte exocítico."
        ),
        (
            "O acrossomo localizado na ponta da cabeça do espermatozoide é uma bolsa enzimática que perfura as camadas protetoras do óvulo na fertilização. Essa estrutura origina-se da fusão de vesículas de qual organela?",
            [
                "Complexo Golgiense.",
                "Mitocôndria aeróbia.",
                "Retículo endoplasmático liso.",
                "Centríolo distal.",
                "Peroxissomo hepático."
            ],
            "A",
            "O acrossomo é uma vesícula especializada derivada do Complexo Golgiense durante a espermiogênese, contendo hialuronidase e acrosina para penetrar a zona pelúcida."
        ),
        (
            "Glóbulos brancos do sistema imunológico (como macrófagos e neutrófilos) englobam bactérias invasoras por fagocitose e as digerem fundindo a vesícula com qual organela?",
            [
                "Lisossomo (formando o fagolisossomo).",
                "Cloroplasto (formando o tilacoide).",
                "Parede celular (formando o poro).",
                "Nucléolo (formando o ribossomo).",
                "Centríolo (formando o áster polar)."
            ],
            "A",
            "O fagossomo funde-se aos lisossomos primários formando o vacúolo digestivo heterofágico (fagolisossomo), onde enzimas ácidas destroem a bactéria."
        ),
        (
            "Células do fígado (hepatócitos) de uma pessoa que consome medicamentos e bebidas alcoólicas com frequência exibem proliferação acentuada de qual organela?",
            [
                "Retículo Endoplasmático Liso (REL), devido ao aumento das enzimas do citocromo P450 que detoxificam compostos químicos.",
                "Cloroplastos foliares que convertem o álcool em amido nutritivo por fotossíntese.",
                "Cílios vibráteis que expulsam os medicamentos pela respiração pulmonar.",
                "Paredes celulares de celulose que tornam o fígado rígido como madeira de lei.",
                "Centríolos polares que diminuem o número de células hepáticas em noventa por cento."
            ],
            "A",
            "O REL hipertrofia-se em resposta a xenobióticos para acelerar reações de oxidação e conjugação pela superfamília enzimática do citocromo P450."
        ),
        (
            "Por que os vírus NÃO são considerados células pela maioria dos biólogos contemporâneos?",
            [
                "Porque são entidades acelulares, desprovidas de membrana plasmática, citoplasma e metabolismo próprio, sendo parasitas intracelulares obrigatórios.",
                "Porque possuem tamanho gigantesco de mais de dez metros sendo visíveis a olho nu.",
                "Porque são compostos exclusivamente por ouro e prata sem conter material genético.",
                "Porque realizam fotossíntese em alta temperatura sem precisar de água nem de luz.",
                "Porque vivem apenas no núcleo do planeta Terra em meio a rochas derretidas por magma."
            ],
            "A",
            "Vírus não possuem organização celular nem síntese de ATP própria: são constituídos por capsídeo proteico e material genético, dependendo da célula hospedeira para replicação."
        ),
        (
            "Nas células musculares esqueléticas, o Retículo Endoplasmático Liso recebe a denominação especializada de 'Retículo Sarcoplasmático'. Qual é sua função primordial na contração muscular?",
            [
                "Armazenar e liberar íons cálcio (Ca2+) no citosol em resposta a impulsos nervosos, permitindo o deslizamento de actina e miosina.",
                "Produzir glicose pura a partir da queima de ossos nos tendões articulares.",
                "Eliminar o sangue dos músculos para impedir a circulação de calor no corpo.",
                "Transformar as fibras musculares em cartilagem elástica imune ao cansaço.",
                "Congelar o músculo a zero grau Celsius imediatamente após cada movimento corporal."
            ],
            "A",
            "O retículo sarcoplasmático atua como reservatório de Ca2+; a abertura de canais de cálcio desencadeia a interação actina-miosina e a contração muscular."
        ),
        (
            "Em uma lâmina histológica corada com Hematoxilina e Eosina (HE), por que o núcleo celular cora-se fortemente de roxo-azulado (basófilo)?",
            [
                "Porque a hematoxilina é um corante básico catiônico que se liga eletrostaticamente aos grupos fosfato ácidos carregados negativamente do DNA e RNA.",
                "Porque o núcleo absorve o calor da lâmpada do microscópio queimando os carboidratos.",
                "Porque a membrana do núcleo é feita de ferro que oxida e vira ferrugem azul no vidro.",
                "Porque o citoplasma repele toda a cor jogando o corante para o centro da célula.",
                "Porque o DNA celular é um metal brilhante que reflete exclusivamente a cor azul-marinho."
            ],
            "A",
            "A hematoxilina comporta-se como corante básico e tem afinidade por estruturas ricas em ácidos nucleicos com carga negativa (DNA/RNA), conferindo cor basófila azul-púrpura."
        ),
        (
            "Qual estrutura celular é responsável pela motilidade e locomoção do protozoário parasita Giardia lamblia e do espermatozoide humano?",
            [
                "Flagelos compostos por feixes de microtúbulos com arranjo interno 9+2 associados a dineínas motoras.",
                "Paredes celulares celulósicas que se contraem como foles mecânicos de borracha.",
                "Cloroplastos verdes que giram como hélices de ventilador impulsionadas por luz.",
                "Cristais de sílica afiados que perfuram a água permitindo o deslizamento mecânico.",
                "Membranas de celofane transparente que flutuam no vácuo dos vasos sanguíneos."
            ],
            "A",
            "Cílios e flagelos eucarióticos são constituídos pelo axonema (9 pares de microtúbulos periféricos + 1 par central) tracionados por braços de dineína com consumo de ATP."
        ),
        (
            "Por que os antibióticos que atacam a parede celular bacteriana de peptideoglicano (como as penicilinas e cefalosporinas) destroem as bactérias patogênicas sem causar danos diretos às células do corpo humano?",
            [
                "Porque as células humanas são eucariontes e não possuem parede celular de peptideoglicano, sendo biologicamente imunes ao mecanismo de ação do fármaco (toxicidade seletiva).",
                "Porque as células humanas absorvem o antibiótico e o utilizam como nutriente alimentar.",
                "Porque o sangue humano possui uma couraça de chumbo que repele qualquer medicamento.",
                "Porque os antibióticos só atacam organismos que possuem cloroplastos verdes e fotossíntese.",
                "Porque as bactérias são formadas por ar enquanto o ser humano é puramente mineral de pedra."
            ],
            "A",
            "A toxicidade seletiva baseia-se em diferenças estruturais: células animais não possuem parede celular de peptideoglicano, poupando os tecidos do hospedeiro."
        ),
        (
            "Qual é o destino celular das vesículas secretoras brotadas da face trans do Complexo Golgiense que contêm enzimas digestivas ativas destinadas ao meio extracelular?",
            [
                "Fundem-se com a membrana plasmática por exocitose, liberando seu conteúdo enzimático no fluido extracelular.",
                "Entram no núcleo celular destruindo o código genético de DNA da própria célula.",
                "Transformam-se em mitocôndrias aeróbias que produzem ATP no interior do vacúolo.",
                "Criam uma carcaça de osso que imobiliza a célula no interior do tecido conjuntivo.",
                "Desaparecem espontaneamente da matéria física de acordo com o princípio de Virchow."
            ],
            "A",
            "A exocitose envolve a ancoragem e fusão de membranas mediada por proteínas SNARE, descarregando o conteúdo luminal no espaço extracelular."
        )
    ]

    dificeis = [
        (
            r"A síntese mitocondrial de ATP pela teoria quimiosmótica de Peter Mitchell (Prêmio Nobel de 1978) apoia-se na geração de uma Força Próton-Motriz ($\Delta p$) através da membrana mitocondrial interna. Essa força motriz resulta da soma do potencial elétrico de membrana ($\Delta \Psi$) e do gradiente químico de concentração de prótons ($\Delta \text{pH}$): $\Delta p = \Delta \Psi - \left( \frac{2{,}303 \cdot R \cdot T}{F} \right) \Delta \text{pH}$. Em condições fisiológicas mitocondriais a $37^\circ\text{C}$ ($310\text{ K}$), onde o termo $\frac{2{,}303 \cdot R \cdot T}{F} \approx 61{,}5\text{ mV}$: a diferença de potencial elétrico transmembrana é $\Delta \Psi = 160\text{ mV}$ (com a matriz mitocondrial negativa em relação ao espaço intermembranas) e a diferença de $\text{pH}$ é $\Delta \text{pH} = \text{pH}_{\text{matriz}} - \text{pH}_{\text{intermembranas}} = 7{,}9 - 7{,}1 = 0{,}80$ unidades. Calcule o valor numérico total da Força Próton-Motriz ($\Delta p$) em milivolts ($\text{mV}$) e explique o mecanismo rotacional pelo qual o complexo multiproteico da $\text{ATP Sintase}$ ($\text{F}_0\text{F}_1$) converte o fluxo dissipativo de retorno desses prótons em energia de ligação química de ATP.",
            [
                r"A Força Próton-Motriz total é $\Delta p \approx 209{,}2\text{ mV}$; prótons no espaço intermembranas fluem a favor do gradiente eletroquímico através do canal F0 da ATP Sintase, impulsionando a rotação mecânica do anel c e da haste gama, a qual induz mudanças conformacionais sequenciais nas subunidades catalíticas beta do domínio F1, promovendo a fosforilação oxidativa de ADP + Pi em ATP.",
                "A Força Próton-Motriz calculada é rigorosamente zero milivolts demonstrando que a mitocôndria opera sem potencial elétrico.",
                "A força motriz é de dez mil volts gerando faíscas elétricas que queimam o citoplasma da célula.",
                "O complexo F0F1 atua como uma bomba que consome oxigênio para congelar a matriz mitocondrial a frio.",
                "A síntese de ATP ocorre por decaimento radioativo de prótons de hidrogênio no interior do nucléolo."
            ],
            "A",
            r"Cálculo quantitativo da Força Próton-Motriz ($\Delta p$): Pela clássica equação termodinâmica de Mitchell adaptada a $37^\circ\text{C}$: $\Delta p = \Delta \Psi - 61{,}5 \cdot (\text{pH}_{\text{matriz}} - \text{pH}_{\text{intermembranas}})$. Substituindo os parâmetros: $\Delta \Psi = 160\text{ mV}$ e $\Delta \text{pH} = 0{,}80$. O componente elétrico é $\Delta \Psi = 160\text{ mV}$; o componente osmótico químico decorrente do gradiente de concentração de $\text{H}^+$ é: $\Delta \mu_{\text{químico}} = 61{,}5 \times 0{,}80 = 49{,}2\text{ mV}$. Somando ambos os termos eletroquímicos direcionados para a matriz mitocondrial: $\Delta p = 160\text{ mV} + 49{,}2\text{ mV} = 209{,}2\text{ mV}$. Isso significa que cada mol de prótons que atravessa a membrana interna libera energia livre equivalente a mais de $20\text{ kJ/mol}$, força propulsora suficiente para sintetizar ATP contra a termodinâmica desfavorável.",
            r"O mecanismo catalítico rotacional da ATP Sintase ($F_0F_1$): A enzima ATP Sintase opera como o menor nanomoto elétrico rotativo do mundo biológico. O subcomplexo membranar transmembrana $F_0$ é composto por uma subunidade $a$ estática com dois semicanais aquosos de prótons e um anel rotativo $c$ contendo de 8 a 10 subunidades com resíduos de ácido aspártico ($\text{Asp61}$). Um próton proveniente do espaço intermembranas entra pelo primeiro semicanal e protona o aspartato neutro, forçando o anel $c$ a girar na membrana hidrofóbica; ao completar a rotação, o próton atinge o segundo semicanal voltado para a matriz (onde o $\text{pH}$ é mais alcalino) e desprotona-se, escoando para a matriz. O anel $c$ está rigidamente acoplado à haste assimétrica $\gamma$ central. Conforme a haste $\gamma$ gira no interior do hexâmero estático $(\alpha\beta)_3$ da cabeça $F_1$, sua assimetria geométrica induz sucessivamente três estados conformacionais distintos nos sítios catalíticos da subunidade $\beta$ (Mecanismo de Paul Boyer, Nobel de 1997): 1) Conformação *Aberta* (baixa afinidade, libera ATP formado e liga novo ADP e Pi); 2) Conformação *Frouxa* (aprisiona os substratos sem reagir); 3) Conformação *Apertada* (comprime ADP e fosfato inorgânico induzindo a formação da ligação fosfoanidrido de ATP). Três rotações completas sintetizam exatamente 3 moléculas de ATP puro."
        ),
        (
            r"A equação de Nernst e a equação de Goldman-Hodgkin-Katz (GHK) modelam o potencial elétrico transmembrana de repouso ($V_m$) de células excitáveis (neurônios e miócitos cardíacos). Em condições fisiológicas corporais a $37^\circ\text{C}$, a concentração intracelular de íons potássio é $[\text{K}^+]_{\text{in}} = 140\text{ mmol/L}$ e a extracelular é $[\text{K}^+]_{\text{out}} = 4{,}0\text{ mmol/L}$. Pela equação de Nernst para um íon monovalente positivo: $E_{\text{K}} = \frac{R \cdot T}{z \cdot F} \cdot \ln\left( \frac{[\text{K}^+]_{\text{out}}}{[\text{K}^+]_{\text{in}}} \right) = 61{,}5\text{ mV} \cdot \log_{10}\left( \frac{[\text{K}^+]_{\text{out}}}{[\text{K}^+]_{\text{in}}} \right)$. Calcule o Potencial de Equilíbrio de Nernst do íon potássio ($E_{\text{K}}$) em milivolts e explique por que o potencial de repouso real medido na membrana neuronal (cerca de $-70\text{ mV}$) aproxima-se muito do valor de $E_{\text{K}}$, fundamentando o papel dos canais de vazamento de potássio e da Bomba de Sódio-Potássio ($\text{Na}^+/\text{K}^+\text{ ATPase}$).",
            [
                r"O potencial de equilíbrio do potássio é $E_{\text{K}} \approx -94{,}9\text{ mV}$; o potencial de repouso real (-70 mV) é próximo a EK porque em repouso a membrana plasmática possui permeabilidade muito maior ao K+ do que ao Na+ (através de canais de vazamento constitutivos), enquanto a bomba Na+/K+ ATPase mantém os gradientes de concentração expulsando 3 Na+ e internalizando 2 K+ com gasto contínuo de ATP.",
                "O potencial de equilíbrio do potássio é de zero milivolts porque íons dissolvidos não possuem carga elétrica.",
                "O potencial calculado é de +500 mV gerando choques elétricos mortais nas terminações nervosas do corpo.",
                "O potencial independe da concentração externa de potássio de acordo com a conservação da massa de Lavoisier.",
                "A membrana plasmática neuronal é impermeável a qualquer íon mineral mantendo carga elétrica neutra."
            ],
            "A",
            r"Cálculo analítico do Potencial de Nernst do Potássio ($E_{\text{K}}$): Aplicando a relação com o fator termodinâmico a $37^\circ\text{C}$ ($61{,}54\text{ mV}$): $E_{\text{K}} = 61{,}54 \cdot \log_{10}\left( \frac{4{,}0}{140} \right)$. A razão de concentrações é: $\frac{4{,}0}{140} = \frac{1}{35} \approx 0{,}02857$. Calculando o logaritmo decimal: $\log_{10}(0{,}02857) = -\log_{10}(35) \approx -1{,}5441$. Multiplicando pelo termo de Nernst: $E_{\text{K}} = 61{,}54 \times (-1{,}5441) \approx -95{,}02\text{ mV} \approx -95\text{ mV}$. Esse é o potencial elétrico estrito que a face citoplasmática da membrana precisaria manter para impedir por atração eletrostática que os íons $\text{K}^+$ continuassem saindo da célula pelo gradiente químico de concentração.",
            r"A Equação de Goldman-Hodgkin-Katz e a permeabilidade seletiva em repouso: O potencial de repouso global medido na membrana plasmática neuronal é da ordem de $V_m \approx -70\text{ mV}$. Pela equação GHK: $V_m = 61{,}5 \cdot \log_{10} \left( \frac{P_{\text{K}}[\text{K}^+]_o + P_{\text{Na}}[\text{Na}^+]_o + P_{\text{Cl}}[\text{Cl}^-]_i}{P_{\text{K}}[\text{K}^+]_i + P_{\text{Na}}[\text{Na}^+]_i + P_{\text{Cl}}[\text{Cl}^-]_o} \right)$. Em repouso, canais de vazamento de potássio com dois domínios de poro ($\text{K}_{2P}$) permanecem permanentemente abertos, enquanto canais de sódio dependentes de voltagem estão inativos: a permeabilidade relativa ao potássio é de $20\text{ a } 50\text{ vezes}$ superior à do sódio ($P_{\text{K}} \gg P_{\text{Na}}$). Como o potássio 'domina' a condutância da membrana, o potencial de repouso é puxado fortemente para perto de $E_{\text{K}} = -95\text{ mV}$, sendo ligeiramente amortecido para $-70\text{ mV}$ pelo pequeno influxo residual de $\text{Na}^+$ e pela atividade eletrogênica da bomba de $\text{Na}^+/\text{K}^+$ ATPase (que expulsa $3\,\text{Na}^+$ contra $2\,\text{K}^+$ internalizados, gerando um déficit líquido de cargas positivas no interior)."
        ),
        (
            r"O processo de 'Autofagia Celular' — cuja elucidação molecular rendeu ao biólogo japonês Yoshinori Ohsumi o Prêmio Nobel de Fisiologia ou Medicina de 2016 — é a rota conservada de degradação e reciclagem de organelas defeituosas (como mitocôndrias senescentes danificadas) e agregados proteicos tóxicos em células eucariontes. O processo inicia-se com a nucleação de uma membrana lipídica em formato de crescente no citoplasma denominada 'fagóforo' (induzida pelo complexo quinase ULK1 sob privação de nutrientes e inibição da quinase mTORC1). Esse fagóforo alonga-se e fecha-se perfeitamente sobre a organela-alvo, formando uma vesícula de dupla membrana selada denominada 'Autofagossomo'. Em seguida, a membrana externa do autofagossomo funde-se à membrana de um lisossomo primário originando o 'Autolisossomo'. Qual classe de enzimas translocadas atua no interior do autolisossomo para hidrolisar as macromoléculas e quais transportadores na membrana da organela bombeiam prótons ($\text{H}^+$) para manter o $\text{pH}$ interno em cerca de $4{,}5-5{,}0$, ideal para o funcionamento dessas enzimas digestivas?",
            [
                r"Bombas de prótons do tipo V-ATPase (ATPase Vacuolar) consomem ATP para bombear ativamente íons H+ para o interior da organela mantendo o pH ácido em torno de 4,5 a 5,0; nessa acidez, ativam-se as hidrolases ácidas lisossomais (proteases, catepsinas, nucleases e lipases), que degradam os componentes em aminoácidos, nucleotídeos e ácidos graxos que são devolvidos ao citosol para reutilização celular.",
                "A acidez é gerada pela quebra de pedras de calcário que dissolvem o citoplasma em água destilada.",
                "O autolisossomo possui pH 14 alcalino gerado por canais de vazamento de gás amônia puro.",
                "As enzimas do lisossomo realizam fusão nuclear de hidrogênio gerando energia para o núcleo.",
                "A autofagia é um processo bacteriano proibido pelas leis biológicas de ocorrer em mamíferos."
            ],
            "A",
            r"Biofísica da acidificação lisossomal pela Bomba V-ATPase: As enzimas lisossomais (mais de 50 espécies distintas de hidrolases ácidas, como catepsinas B e D, fosfatases ácidas, glicosidases e desoxirribonucleases) possuem conformação catalítica ativa estritamente restrita a meios fortemente ácidos ($\text{pH} \approx 4{,}5\text{ a } 5{,}0$). Para manter essa gigantesca diferença de concentração de prótons em relação ao citosol neutro ($\text{pH} \approx 7{,}2$) — um gradiente de mais de cem vezes mais prótons no lúmen lisossomal —, a membrana do lisossomo abriga centenas de cópias da enzima transmembrana *V-ATPase* (ATPase Vacuolar de prótons). Essa bomba multiproteica hidrolisa ATP citosólico e utiliza a energia livre para transportar ativamente íons hidrônio ($\text{H}_3\text{O}^+$) para o interior da vesícula acoplada a canais de cloreto ($\text{ClC}-7$) que neutralizam o acúmulo de carga positiva, sustentando o $\text{pH}$ ácido sem colapso elétrico.",
            r"O papel protetor da acidificação e a reciclagem catabólica: Essa exigência de acidez extrema constitui um brilhante guardrail biológico de segurança celular: caso um lisossomo sofra ruptura acidental e suas enzimas extravasem para o citoplasma, o $\text{pH} = 7{,}2$ do citosol inativa imediatamente as hidrolases ácidas, impedindo a autodigestão acidental da célula saudável. No autolisossomo selado, as hidrolases clivam a mitocôndria degradada e os agregados proteicos em seus blocos constituintes elementares: aminoácidos livres, glicose, nucleosídeos e ácidos graxos. Transportadores específicos da família SLC permeiam a membrana lisossomal e bombeiam esses monômeros de volta ao citosol, onde são imediatamente reaproveitados pelos ribossomos e pelo metabolismo energético, garantindo a sobrevivência celular durante períodos prolongados de jejum e privação nutricional."
        ),
        (
            r"O tráfego vesicular intracelular entre o Retículo Endoplasmático Rugoso (RER) e o Complexo Golgiense foi elucidado por James Rothman e Randy Schekman (Prêmio Nobel de 2013). Proteínas nascentes recém-sintetizadas com sequências-sinal peptídicas de exportação brotam da membrana do RER encapsuladas em vesículas revestidas por complexos proteicos específicos. O transporte anterógrado (do RER para a face *cis* do Golgi) é mediado por vesículas revestidas por proteínas **COPII** (*Coat Protein II*), enquanto o transporte retrógrado de reciclagem de receptores e proteínas residentes no RER que escaparam para o Golgi é mediado por vesículas revestidas por **COPI** (*Coat Protein I*). Qual é o papel biológico da sequência conservada de quatro aminoácidos denominada 'Sinal KDEL' (Lisina-Aspartato-Glutamato-Leucina) localizada na extremidade carboxi-terminal das proteínas solúveis do RER e como as diferenças de $\text{pH}$ entre o Golgi e o RER governam a ligação e liberação dessa proteína pelo receptor KDEL?",
            [
                r"O sinal KDEL sinaliza que a proteína pertence residentemente ao lúmen do RER (como chaperonas BiP/GRP78); caso ela escape para o Complexo Golgiense, receptores KDEL ligam-se fortemente a esse sinal no pH mais ácido do Golgi (6,2), empacotando-a em vesículas COPI de retorno; ao atingir o RER com pH neutro (7,2), a afinidade desaba e o receptor descarrega a proteína no RER.",
                "O sinal KDEL orienta a proteína a destruir as mitocôndrias provocando a morte da célula por queima.",
                "O transporte retrógrado quebra a membrana plasmática permitindo que a célula absorva poeira externa.",
                "As proteínas COPI e COPII realizam respiração pulmonar no interior do citoplasma eucarionte.",
                "O sinal KDEL é um código genético exclusivo de vírus que infectam computadores de laboratório."
            ],
            "A",
            r"A biologia da retenção e recuperação pelo peptídeo sinal KDEL: No lúmen do Retículo Endoplasmático Rugoso residem centenas de chaperonas moleculares essenciais ao enovelamento correto de proteínas (como a proteína BiP/GRP78 e a dissulfeto isomerase PDI). Embora essas proteínas não devam ser secretadas para fora da célula, elas são frequentemente carreadas por fluxo em massa passivo nas vesículas de transporte COPII até a face *cis* do Complexo Golgiense. Para recuperá-las e evitar o esgotamento do maquinário de enovelamento do RER, todas essas enzimas possuem o tetrapeptídeo conservado $\text{Lys-Asp-Glu-Leu}$ ($\text{KDEL}$) em sua terminação $-\text{COOH}$.",
            r"Mecanismo alostérico de partição dependente de gradiente de pH luminal: As membranas das cisternas do Complexo Golgiense abrigam receptores transmembrana específicos para o sinal KDEL. O microambiente luminal exibe um gradiente decrescente de $\text{pH}$: enquanto o lúmen do RER é estritamente neutro ($\text{pH} \approx 7{,}2$), o lúmen do Complexo Golgiense é mantido ligeiramente acidificado ($\text{pH} \approx 6{,}2-6{,}4$) por bombas V-ATPase. Em $\text{pH} = 6{,}2$, resíduos de histidina no sítio de ligação do receptor KDEL sofrem protonação favorável, induzindo uma conformação de altíssima afinidade pela sequência KDEL da chaperona escapada. O complexo receptor-KDEL recruta adaptadores e polimeriza a capa proteica retrógrada **COPI**: a vesícula brota e viaja pelos microtúbulos de volta ao RER. Ao fundir-se com a membrana do RER no $\text{pH} = 7{,}2$, a desprotonação da histidina desestabiliza a ligação: o receptor sofre uma mudança alostérica, perde a afinidade e libera a chaperona intacta de volta ao seu departamento funcional, retornando vazio ao Golgi para um novo ciclo de vigilância."
        ),
        (
            r"O ciclo celular das células eucariontes é governado por um sistema de controle bioquímico central baseado na oscilação temporal de complexos enzimáticos formados por 'Cinases Dependentes de Ciclina' (CDKs) e suas subunidades ativadoras 'Ciclinas'. A transição crítica do Ponto de Checagem $\text{G}_1/\text{S}$ (Ponto de Restrição de Arthur Pardee), no qual a célula decide irreversivelmente replicar seu DNA e entrar em divisão celular ou entrar em dormência quiescente ($\text{G}_0$), é controlada pela fosforilação da proteína supressora de tumor do Retinoblastoma ($\text{pRb}$). Em células normais em repouso, a proteína pRb não fosforilada liga-se fortemente aos fatores de transcrição da família $\text{E2F}$, inibindo-os. Qual é o papel dos complexos Ciclina D-CDK4/6 e Ciclina E-CDK2 na fosforilação da pRb, e por que a mutação com perda de função do gene *RB1* ou a superexpressão de Ciclina D desencadeia a proliferação celular descontrolada em neoplasias e câncer?",
            [
                r"Complexos Ciclina D-CDK4/6 e Ciclina E-CDK2 hiperfosforilam a proteína pRb provocando sua dissociação alostérica do fator E2F; o E2F livre transloca-se ao DNA e ativa a transcrição de genes essenciais à replicação da fase S (como DNA polimerase e timidina quinase); mutações que inativam a pRb impedem o bloqueio do E2F, provocando mitoses perpétuas e tumores malignos.",
                "A proteína pRb atua como uma enzima que quebra os cromossomos em cinzas minerais secas.",
                "As ciclinas são carboidratos alimentares que a célula absorve do sangue para produzir energia muscular.",
                "A transição G1/S ocorre espontaneamente sem intervenção de nenhuma molécula química na célula.",
                "A perda do gene RB1 transforma a célula eucarionte em uma bactéria fotossintetizante unicelular."
            ],
            "A",
            r"Regulação bioquímica do Ponto de Restrição e o circuito pRb-E2F: Em tecidos somáticos adultos saudáveis, a proliferação celular requer sinais mitogênicos extracelulares específicos (fatores de crescimento como EGF e PDGF). Na ausência de mitógenos, a proteína do Retinoblastoma ($\text{pRb}$) encontra-se em estado hipofosforilado: ela atua como um 'freio molecular', complexando-se estéreo-especificamente com o domínio de ativação do fator de transcrição $\text{E2F}$ e recrutando desacetilases de histonas ($\text{HDACs}$) que condensam a cromatina e silenciam os promotores de genes da fase de replicação ($\text{S}$).",
            r"Fosforilação sequencial e a oncogênese por perda do freio molecular: Quando receptores de fatores de crescimento ativam a cascata de sinalização celular Ras-Raf-MEK-ERK: a célula transcreve e sintetiza a proteína Ciclina D. A Ciclina D acopla-se às cinases $\text{CDK4}$ e $\text{CDK6}$, formando complexos catalíticos que realizam a fosforilação primária de resíduos de serina e treonina da $\text{pRb}$. A pRb parcialmente fosforilada sofre uma ligeira mudança conformacional que permite à Ciclina E-CDK2 realizar a *hiperfosforilação completa* de até 16 sítios moleculares da proteína. A densa repulsão de cargas negativas de fosfato repele o fator $\text{E2F}$: o $\text{E2F}$ desliga-se da pRb e transativa instantaneamente os genes da DNA polimerase $\alpha$, helicases $\text{MCM}$ e Ciclina A. A célula cruza o Ponto de Restrição e replica seu DNA autonomamente. Em mais de $80\%$ de todos os cânceres humanos — incluindo retinoblastoma infantil, carcinomas de mama e osteossarcomas —, ocorrem deleções homozigotas no gene supressor *RB1* ou amplificações oncogênicas da Ciclina D: privado de seu freio central de checagem, o fator $\text{E2F}$ permanece constitutivamente ativo, condenando a célula a ciclos ininterruptos de divisões mitóticas caóticas e formação de metástases."
        ),
        (
            r"A estrutura molecular dos Ribossomos e o mecanismo de tradução e fidelidade do código genético foram desvendados por Venkatraman Ramakrishnan, Thomas Steitz e Ada Yonath (Prêmio Nobel de Química de 2009) por Cristalografia de Raios-X de alta resolução. O ribossomo bacteriano 70S (com massa molecular de aproximadamente $2{,}5\text{ MDa}$) é constituído por duas subunidades assimétricas: a subunidade menor 30S (composta pelo RNA ribossômico 16S de $1.540\text{ nucleotídeos}$ e 21 proteínas) e a subunidade maior 50S (composta pelos rRNAs 23S e 5S e 31 proteínas). O centro ativo onde ocorre a formação da ligação peptídica covalente entre os aminoácidos (o Centro da Peptidil Transferase, PTC) localiza-se na subunidade maior 50S. A análise cristalográfica atômica revelou um fato estarrecedor: em um raio de mais de $18\text{ \AA}$ ao redor do centro catalítico do PTC não existe uma única cadeia lateral de aminoácido de nenhuma proteína ribossômica; o sítio ativo é composto exclusivamente por resíduos conservados de nucleotídeos de adenina do rRNA 23S. Como essa descoberta comprovou que o ribossomo é essencialmente uma **Ribozima** (uma enzima catalítica de RNA) e qual é a sustentação que essa evidência molecular confere à clássica hipótese do 'Mundo de RNA' (*RNA World Hypothesis*) para a origem da primeira célula primordial na Terra?",
            [
                r"A comprovação de que o ribossomo é uma ribozima demonstra que o RNA ribossômico é o verdadeiro catalisador biológico da síntese proteica; isso apoia com rigor a Hipótese do Mundo de RNA, indicando que nos primórdios da vida as moléculas de RNA acumulavam a dupla função de carregar a informação genética hereditária e atuar como enzimas catalíticas antes da evolução de proteínas e DNA.",
                "O ribossomo é uma rocha inorgânica de quartzo que funde os aminoácidos através de calor vulcânico.",
                "A ausência de proteínas prova que o ribossomo não existe sendo uma alucinação de computadores.",
                "A hipótese do Mundo de RNA foi revogada pela biologia molecular por violar a teoria da abiogênese.",
                "O PTC sintetiza proteínas quebrando os átomos de fósforo do RNA em partículas subatômicas de luz."
            ],
            "A",
            r"A elucidação atômica do ribossomo como uma Ribozima verdadeira: Durante décadas, a bioquímica clássica postulou que as proteínas eram as únicas entidades macromoleculares capazes de atuar como catalisadores enzimáticos eficientes, assumindo-se que o RNA ribossômico servia apenas como um 'esqueleto estrutural' passivo para ancorar as proteínas ribossômicas. A resolução atômica por raios-X em escala sub-angstrom ($2{,}4\text{ \AA}$) da subunidade 50S desmentiu categoricamente esse paradigma: o Centro da Peptidil Transferase ($\text{PTC}$) é circundado estritamente pela alça do Domínio V do RNA ribossômico 23S (com destaque para a base conservada $\text{Adenina-2451}$). O ataque nucleofílico do grupo amino livre ($\alpha\text{-NH}_2$) do aminoacil-tRNA posicionado no sítio A sobre o carbono da carbonila esterificada do peptidil-tRNA no sítio P é catalisado pelo próprio arranjo tridimensional do RNA, que atua por orientação de substrato e transferência de prótons assistida por pontes de hidrogênio e íons $\text{Mg}^{2+}$. As proteínas ribossômicas localizam-se perifericamente na carcaça externa, atuando apenas como estabilizadores mecânicos da conformação do RNA.",
            r"O pilar supremo da Hipótese do 'Mundo de RNA' primordial: Na biologia contemporânea, vigora o clássico paradoxo molecular do 'ovo e da galinha': para produzir proteínas, a célula precisa de instruções no DNA e ribossomos funcionais; mas para replicar o DNA e transcrever RNA, a célula necessita de dezenas de enzimas proteicas especializadas (DNA polimerases, helicases, fatores de transcrição). A prova cabal de que a maquinaria central que constrói todas as proteínas de todos os seres vivos da biosfera é um fóssil molecular de RNA (uma ribozima) forneceu a peça que faltava para a Hipótese do *Mundo de RNA*: antes do surgimento das células modernas há mais de 3,8 bilhões de anos, existiram entidades protocelulares onde o RNA operava simultaneamente como genoma informacional (armazenando cópias hereditárias) e como ribozima catalítica (acelerando reações metabólicas vitais). Somente em um estágio evolutivo posterior, o DNA (quimicamente mais estável devido à desoxirribose) assumiu o arquivamento seguro dos genes, e as proteínas (com seu repertório de 20 aminoácidos) especializaram-se na catálise fina, deixando no coração do ribossomo a marca indelével da gênese do primeiro ancestral comum universal (LUCA)."
        ),
        (
            r"A mitocôndria humana possui seu próprio genoma circular compacto de DNA dupla-fita ($\text{mtDNA}$), composto por $16.569\text{ pares de bases}$ nitrogenadas que codificam 13 proteínas transmembrana essenciais da cadeia respiratória de fosforilação oxidativa (subunidades dos Complexos I, III, IV e ATP Sintase), além de 22 RNAs transportadores ($\text{tRNAs}$) e 2 RNAs ribossômicos ($12\text{S}$ e $16\text{S}$). Ao contrário do DNA nuclear, o genoma mitocondrial humano é herdado quase com $100\%$ de exclusividade por linhagem materna (*Herança Mitocondrial Materna*). Qual é o mecanismo celular e bioquímico pós-fertilização pelo qual as mitocôndrias paternas presentes na cauda do espermatozoide que penetram no ovócito são seletivamente destruídas pelo maquinário ovocitário, e qual é a relevância da 'Heteroplasmia' mitocondrial na manifestação clínica de neuropatias e miopatias mitocondriais hereditárias graves (como a Síndrome de Leigh)?",
            [
                r"As mitocôndrias paternas do espermatozoide são marcadas com a proteína ubiquitina e destruídas por autofagia seletiva (mitofagia) e proteólise no citoplasma do ovócito; a heteroplasmia refere-se à coexistência de genomas mitocondriais normais e mutados na mesma célula: a doença clínica só se manifesta quando a proporção de mtDNA mutado ultrapassa um limiar crítico (geralmente > 60% a 80%), colapsando a produção de ATP nos tecidos de alta demanda energética.",
                "As mitocôndrias paternas fundem-se com o núcleo celular transformando-se em cromossomos masculinos.",
                "O ovócito destrói as mitocôndrias do espermatozoide aquecendo o citoplasma a mais de noventa graus.",
                "A herança mitocondrial é exclusivamente paterna e as mães não transmitem nenhum gene aos filhos.",
                "A síndrome de Leigh é causada por bactérias que devoram o oxigênio atmosférico durante o parto."
            ],
            "A",
            r"Mitofagia paterna seletiva mediada por Ubiquitina: Durante a fertilização, o espermatozoide funde-se ao ovócito introduzindo seu núcleo haploide e de $50\text{ a } 100\text{ mitocôndrias}$ localizadas em sua peça intermediária. Contudo, em poucas horas após a fecundação, essas organelas paternas desaparecem sem deixar rastros. A citologia molecular revelou que as mitocôndrias do espermatozoide já saem da espermatogênese pré-marcadas ou são ativamente reconhecidas no citoplasma do oócito materno por ligases de ubiquitina (sistema de controle de qualidade). Cadeias de poliubiquitina ligadas a proteínas da membrana externa mitocondrial recrutam receptores adaptadores de autofagia (como p62/SQSTM1 e optineurina), que acoplam a organela paternal à proteína LC3 do fagóforo. O autofagossomo isola a mitocôndria paterna e funde-se aos lisossomos maternos: nucleases e catepsinas hidrolisam o $\text{mtDNA}$ paterno até a completa aniquilação molecular (*Mitofagia Paterna*), garantindo a transmissão clonal homoplásmica do genoma materno.",
            r"Dinâmica da Heteroplasmia e o Efeito Limiar de Patogenicidade: Cada célula humana eucarionte contém centenas ou milhares de mitocôndrias, totalizando de $1.000\text{ a } 100.000\text{ cópias}$ de $\text{mtDNA}$ por célula. Como o $\text{mtDNA}$ não possui histonas protetoras e localiza-se na matriz mitocondrial adjacente aos sítios de vazamento de radicais livres oxidativos da cadeia respiratória, sua taxa de mutação cumulativa é de $10\text{ a } 20\text{ vezes}$ superior à do DNA genômico nuclear. Quando uma mutação patogênica surge na linhagem germinativa materna, o ovócito pode carregar uma mistura de moléculas de $\text{mtDNA}$ normais (selvagens) e mutadas: essa condição celular denomina-se *Heteroplasmia*. Durante as mitoses embrionárias, as mitocôndrias segregam-se de forma estocástica e aleatória entre as células-filhas. Pela regra do *Efeito Limiar Mitocondrial*: as cópias normais de $\text{mtDNA}$ conseguem compensar a deficiência das cópias mutadas até um determinado patamar; contudo, se uma linhagem celular herda uma porcentagem de $\text{mtDNA}$ mutado que ultrapassa o limiar bioenergético crítico (usualmente entre $60\%\text{ e } 85\%$), a fosforilação oxidativa entra em colapso catastrófico. Tecidos dependentes de altíssimo fluxo contínuo de ATP — o córtex cerebral, a retina e os músculos esquelético e cardíaco — sofrem apoptose maciça, manifestando quadros clínicos devastadores como a Síndrome de Leigh (encefalopatia necrosante subaguda infantil) e a síndrome MELAS."
        ),
        (
            r"O citoesqueleto eucarionte é uma estrutura altamente dinâmica governada pela instabilidade dinâmica de polimerização e despolimerização de microtúbulos de $\alpha$-tubulina e $\beta$-tubulina tracionados pela hidrólise de GTP nucleotídico. Durante a fase de metáfase da divisão celular por mitose, os microtúbulos do fuso mitótico irradiam a partir dos centrossomos (organizados por pares de centríolos ortogonais) e conectam-se fisicamente aos cromossomos duplicados em um complexo multiproteico de mais de 100 proteínas acoplado aos centrômeros denominado **Cinetocoro**. Na anáfase, os cromossomos irmãos são separados e tracionados para os polos opostos por encurtamento mecânico dos microtúbulos cinetocóricos. Qual é o mecanismo de ação farmacológico de agentes quimioterápicos inibidores de fuso derivados de plantas e fungos — como o Paclitaxel (Taxol, extraído do teixo *Taxus brevifolia*, que hiperestabiliza os microtúbulos impedindo sua despolimerização) e a Vincristina (extraída da vinca-rosa *Catharanthus roseus*, que impede a polimerização da tubulina) —, e como esses fármacos induzem a parada do ciclo celular no 'Ponto de Checagem do Fuso' (*Spindle Assembly Checkpoint*, SAC) promovendo a apoptose de células tumorais em rápida divisão?",
            [
                r"Ao congelarem dinamicamente os microtúbulos (impedindo a polimerização ou despolimerização), esses quimioterápicos desestabilizam a tensão mecânica necessária nos cinetocoros; isso impede o desligamento do Ponto de Checagem do Fuso (SAC) mediado pelo complexo proteico Mad2-BubR1, bloqueando a ativação da ubiquitina ligase APC/C e paralisando a mitose em metáfase irreversível, o que dispara a morte celular por apoptose das células cancerosas.",
                "O taxol quebra o núcleo celular transformando os cromossomos em água pura através de ebulição térmica.",
                "A vincristina atua como um anestésico que faz os tumores dormirem sem afetar a divisão mitótica.",
                "Os fármacos de fuso aceleram a mitose em dez mil vezes forçando as células tumorais a envelhecerem em segundos.",
                "O ponto de checagem do fuso mitótico é uma estrutura imaginária sem nenhuma comprovação na medicina moderna."
            ],
            "A",
            r"A física da instabilidade dinâmica e a arquitetura do cinetocoro: Os microtúbulos são polímeros tubulares polares ocos formados por 13 protofilamentos de heterodímeros de $\alpha\beta\text{-tubulina}$. Eles exibem *instabilidade dinâmica*: alternam períodos de crescimento contínuo (*salvação*) e encurtamento catastrófico súbito (*catástrofe*) dependendo da presença de uma 'capa de GTP' protetora na extremidade positiva ($+$). Durante a prometáfase, as extremidades $(+)$ dos microtúbulos do fuso mitótico capturam a placa proteica externa do cinetocoro acoplada à cromatina centromérica do cromossomo duplicado via complexos de ancoragem $\text{Ndc80}$. Para que a célula progrida para a anáfase, cada cromatídeo irmão deve ser conectado por microtúbulos provenientes de polos opostos (*anfi-ancoragem bi-orientada*), gerando uma tensão mecânica de tração oposta mensurável através do centrômero.",
            r"O Ponto de Checagem do Fuso (SAC) e a catástrofe mitótica quimioterápica: Enquanto houver um único cinetocoro desprovido de microtúbulo ou sem a tensão mecânica adequada gerada pela dinâmica da tubulina, a quinase Aurora B mantém ativo o complexo de vigilância do SAC (*Spindle Assembly Checkpoint*). Proteínas sentinelas ($\text{Mad2}$, $\text{BubR1}$ e $\text{Bub3}$) formam o Complexo Inibidor da Anáfase ($\text{MCC}$), que sequestra e inativa o cofator $\text{Cdc20}$. Sem $\text{Cdc20}$ livre, o complexo ubiquitina ligase E3 $\text{APC/C}$ não é ativado: a proteína securina não é degradada, e a enzima separase permanece inibida, bloqueando a clivagem dos anéis proteicos de coesina que mantêm os cromossomos irmãos unidos. Fármacos antimicrotúbulos (como o Taxol e a Vincristina) congelam a instabilidade dinâmica da tubulina: a tensão nos cinetocoros desaparece. A mitose é congelada irreversivelmente em metáfase por dezenas de horas. A célula cancerosa em divisão bloqueada não consegue concluir o ciclo: os níveis de proteínas antiapoptóticas (como $\text{Mcl}-1$) degradam-se, ativando as proteínas pró-apoptóticas Bax e Bak na membrana mitocondrial, extravasando Citocromo C no citosol e desencadeando a clivagem por caspases (*Catástrofe Mitótica*), erradicando massas tumorais em rápida proliferação."
        ),
        (
            r"A permeabilidade seletiva da membrana plasmática a moléculas de água foi um enigma biofísico secular até a descoberta das **Aquaporinas** por Peter Agre (Prêmio Nobel de Química de 2003). As aquaporinas (como a Aquaporina-1, AQP1, nos túbulos renais e eritrócitos) são canais proteicos tetraméricos transmembranares que conduzem água líquida através de seus poros aquosos a taxas monumentais de mais de $3\text{ bilhões de moléculas de água por segundo}$ ($3 \times 10^9\text{ H}_2\text{O/s}$) por monômero, em velocidade que se aproxima do limite teórico da difusão pura. Contudo, para preservar o gradiente eletroquímico celular vital ($\Delta \Psi \approx -70\text{ mV}$) e a homeostase de $\text{pH}$, o canal deve ser categoricamente impermeável a prótons ($\text{H}^+$ ou íons hidrônio, $\text{H}_3\text{O}^+$, o que descarregaria instantaneamente o potencial elétrico celular por condução pelo Mecanismo de Grotthuss). Qual é o filtro físico de constrição estérica e o mecanismo eletrostático dos resíduos conservados de Asnaragina-Prolina-Alanina (o 'Motif NPA') no centro do poro da aquaporina que força a molécula de água a inverter sua orientação dipolar no meio do canal, rompendo as pontes de hidrogênio e bloqueando com $100\%$ de eficácia a passagem de prótons?",
            [
                r"O poro possui uma constrição aromática/arginina estreita de apenas 2,8 Angstroms que impede a passagem de íons hidratados maiores; no centro do canal, os dipolos positivos das hélices com o motivo NPA atraem o átomo de oxigênio da água, forçando a molécula a girar e quebrar a fita contínua de pontes de hidrogênio, impedindo a passagem de prótons pelo Mecanismo de Grotthuss.",
                "A aquaporina quebra as moléculas de água transformando todo o fluido em hidrogênio molecular gasoso.",
                "O bloqueio de prótons é realizado por uma válvula de ferro metálico que fecha a cada batimento cardíaco.",
                "As aquaporinas funcionam exclusivamente em bactérias termófilas de fontes vulcânicas submarinas.",
                "A permeabilidade à água depende da evaporação de sais minerais pela parede celulósica da célula animal."
            ],
            "A",
            r"Constrição estérica no Filtro de Seletividade aromático/arginina ($\text{ar/R}$): O canal monomérico da Aquaporina-1 é afunilado em formato de ampulheta tridimensional. Na porção mais externa do vestíbulo voltada para o meio extracelular, o canal atinge seu estreitamento máximo: o *Filtro de Seletividade ar/R* (formado pelos resíduos de Fenilalanina-56, Histidina-180, Cisteína-189 e Arginina-195). Com um diâmetro de abertura milimetricamente calibrado em apenas $2{,}8\text{ \AA}$ (o diâmetro exato de van der Waals de uma única molécula de água pura), as moléculas de água são forçadas a despojar-se de suas esferas de solvatação circundantes e alinhar-se em uma fileira rigorosamente unifilar (*single-file*). Qualquer íon hidratado maior (como $\text{Na}^+$ com raio hidratado de $3{,}6\text{ \AA}$ ou $\text{K}^+$ com $4{,}0\text{ \AA}$) é estericamente barrado pela impossibilidade física de transitar pelo poro sem desidratação energeticamente proibitiva.",
            r"O Motif NPA e o bloqueio da 'fita de prótons' de Grotthuss: Na água líquida livre, prótons ($\text{H}^+$) viajam a velocidades anômalas supersônicas por saltos quânticos contínuos através de uma rede interligada de pontes de hidrogênio entre moléculas vizinhas (o clássico *Mecanismo de Grotthuss*). Se uma fileira ininterrupta de água conectasse o exterior ao interior da célula, os prótons fluiriam livremente em cascata descarregando o potencial elétrico celular em milissegundos. No centro exato do poro da aquaporina convergem duas semihélices $\alpha$ intramembranares curtas contendo a tríade de aminoácidos estritamente conservada $\text{Asn-Pro-Ala}$ (Motif NPA). As terminações amino dessas hélices projetam cargas parciais positivas ($\delta^+$) de dipolo diretamente para o meio do canal. Conforme a molécula de água passa pelo centro: seus dois pares de elétrons livres do oxigênio são fortemente atraídos e coordenados pelos grupos amida das duas Asparaginas ($\text{Asn76}$ e $\text{Asn192}$). Essa interação força a molécula de água central a sofrer uma rotação espacial de $180^\circ$: ela entra com os hidrogênios voltados para a frente e sai com os hidrogênios voltados para trás. Essa inversão geométrica bipolar imposta quebra fisicamente a continuidade da fita de pontes de hidrogênio: a ponte de Grotthuss é cortada no meio, impedindo $100\%$ o salto de prótons enquanto permite a drenagem ultraveloz de bilhões de moléculas de água potável por segundo nos rins humanos."
        ),
        (
            r"A Criomicroscopia Eletrônica (Cryo-EM) de partícula única — laureada com o Prêmio Nobel de Química de 2017 para Jacques Dubochet, Joachim Frank e Richard Henderson — revolucionou a biologia estrutural ao desvendar a arquitetura atômica de grandes complexos macromoleculares e organelas celulares sem necessidade de cristalização prévia. O avanço biofísico crucial consistiu no processo de vitrificação rápida da amostra biológica em etano líquido resfriado por nitrogênio líquido a cerca de $-180^\circ\text{C}$ a velocidades ultraelevadas ($> 10^5\text{ K/s}$). Qual é a razão termodinâmica e estrutural pela qual a água ao redor e no interior da célula deve ser convertida em 'gelo vítreo amorfo' em vez do gelo cristalino hexagonal comum, e como os novos detectores de elétrons de transmissão direta (DEDs) superaram a destruição por radiação nas amostras?",
            [
                r"A vitrificação ultrarrápida impede que as moléculas de água se organizem em redes cristalinas hexagonais que se expandem e triturariam a estrutura molecular da célula; o gelo amorfo preserva o estado hidratado nativo, enquanto detectores diretos (DEDs) gravam filmes em alta taxa de quadros, permitindo alinhar e corrigir o desfoque de movimento induzido pelo feixe de elétrons.",
                "O etano líquido queima as células transformando toda a amostra em cinzas de grafite condutor.",
                "A formação de cristais de gelo hexagonal é necessária para aumentar a dureza dos cromossomos em microscopia de luz.",
                "O gelo amorfo atrai elétrons magneticamente acelerando a velocidade da luz no vácuo.",
                "A criomicroscopia destrói a amostra biológica porque elétrons não interagem com matéria orgânica."
            ],
            "A",
            r"Termodinâmica da vitrificação versus cristalização hexagonal da água: Em temperatura e pressão ambiente, a água líquida congela a $0^\circ\text{C}$ formando gelo hexagonal ($I_h$). Nesse retículo cristalino tetraédrico, as pontes de hidrogênio forçam as moléculas a se afastarem, gerando uma anômala expansão volumétrica de cerca de $9\%$. Ao microscópio eletrônico de transmissão, o congelamento lento é catastrófico: os cristais de gelo pontiagudos perfuram membranas lipídicas, fragmentam organelas e agregam proteínas por exclusão de soluto criogênico. Para contornar essa destruição física, Dubochet desenvolveu a *vitrificação*: mergulhando uma grade microscópica em etano líquido mantido logo acima de seu ponto de fusão ($\sim 90\text{ K}$), a altíssima condutividade térmica do etano remove calor da amostra a mais de $100.000^\circ\text{C}$ por segundo. A água passa do estado líquido para o estado sólido tão instantaneamente que as moléculas não dispõem de tempo cinético para ordenar-se em cristais: elas ficam congeladas na desordem líquida, formando 'gelo vítreo amorfo', sem expansão mecânica, preservando a morfologia tridimensional de ribossomos, vírus e organelas em estado hidratação nativo.",
            r"Revolução dos Detectores Diretos (DEDs) e correção computacional de movimento de feixe: O segundo gargalo da Cryo-EM era a radiólise: feixes de elétrons de alta energia ($200\text{ a } 300\text{ keV}$) quebram ligações covalentes orgânicas e ionizam a amostra biológica. Historicamente, usavam-se cintiladores que convertiam elétrons em fótons para gravação em filme fotográfico ou câmeras CCD, resultando em altíssimo ruído e perda de contraste de alta frequência espacial. A invenção dos detectores diretos de elétrons em semicondutores de óxido metálico complementares ($\text{CMOS-DEDs}$) permitiu registrar o impacto estocástico de cada elétron individual incidente em tempo real com excelente Função de Transferência de Modulação ($\text{MTF}$). Mais notavelmente, esses detectores gravam 'filmes' a centenas de quadros por segundo durante a exposição: algoritmos computacionais avançados rastreiam e compensam o deslocamento induzido pelo feixe (*beam-induced motion*), alinhando os quadros e restaurando detalhes de difração atômica com resolução de até $1{,}5\text{ \AA}$, superando as fronteiras da cristalografia de raios-X."
        ),
        (
            r"A fusão de membranas lipídicas que orienta a neurotransmissão nas sinapses e o tráfego vesicular intracelular é governada pelo complexo proteico multiproteico **SNARE** (*Soluble N-ethylmaleimide-sensitive factor Attachment protein Receptor*), cujo funcionamento rendeu o Nobel de 2013 a Thomas Südhof, James Rothman e Randy Schekman. As vesículas secretoras abrigam proteínas **v-SNARE** (como a sinaptobrevina/VAMP), enquanto a membrana plasmática alvo contém proteínas **t-SNARE** (como a sintaxina-1 e a SNAP-25). Ao interagirem, os motivos helicoidais dessas proteínas fecham-se como um zíper em um feixe de quatro hélices alfa antiparalelas de altíssima afinidade termodinâmica, tracionando as duas membranas uma contra a outra até colapsar a barreira de hidratação e permitir a exocitose. Qual é o mecanismo molecular pelo qual as neurotoxinas mais potentes conhecidas pela ciência — a Toxina Botulínica (*Clostridium botulinum*) e a Toxina Tetânica (*Clostridium tetani*) — causam paralisia muscular flácida e espástica, respectivamente?",
            [
                r"Ambas as toxinas são endopeptidases de zinco extremamente específicas que clivam proteoliticamente componentes do complexo SNARE (sinaptobrevina, sintaxina ou SNAP-25); a clivagem do complexo SNARE impede fisicamente a montagem do feixe de quatro hélices e a fusão de vesículas com a membrana plasmática, bloqueando a exocitose de acetilcolina na junção neuromuscular (botulismo) ou de neurotransmissores inibitórios GABA/glicina na medula espinhal (tétano).",
                "As toxinas botulínica e tetânica dissolvem os ossos do corpo humano através de soluções de ácido sulfúrico concentrado.",
                "As neurotoxinas bacterianas transformam a membrana plasmática em metal de cobre condutor de eletricidade.",
                "O complexo SNARE atua quebrando moléculas de ATP em partículas de luz fosforescente na pele.",
                "As toxinas atuam congelando a água do citoplasma a menos de duzentos graus negativos instantaneamente."
            ],
            "A",
            r"Biofísica da catálise mecânica de fusão de membranas pelo feixe SNARE: Duas membranas biológicas compostas por bicamadas de fosfolipídios com cabeças polares carregadas negativamente repelem-se fortemente quando aproximadas a distâncias inferiores a $2-3\text{ nm}$, devido à formidável força repulsiva de hidratação das camadas de água solvatada. Para vencer essa imensa barreira energética e fundir as membranas, as proteínas SNARE utilizam energia conformacional: uma hélice de sinaptobrevina na vesícula une-se a uma hélice de sintaxina e duas hélices da SNAP-25 na membrana alvo. Essas quatro hélices enrolam-se espontaneamente em um feixe extremamente estável denominado *trans-SNARE* (ou feixe zíper). A formação desse feixe libera cerca de $35\text{ kcal/mol}$ de energia livre, força mecânica suficiente para tracionar as bicamadas contra a barreira hidrofóbica, forçando a formação de um intermediário de hemifusão lipídica seguido da abertura do poro aquoso de exocitose.",
            r"Clivagem enzimática pelas neurotoxinas clostridiais: As toxinas botulínica e tetânica penetram nos neurônios por endocitose mediada por receptor. Suas cadeias leves atuam como metaloproteinases de zinco com especificidade catalítica cirúrgica: diferentes sorotipos de toxina botulínica clivam sítios moleculares distintos (o sorotipo A cliva resíduos da SNAP-25; os sorotipos B, D, F e G clivam a sinaptobrevina/VAMP; o sorotipo C cliva a sintaxina e SNAP-25). Sem o repertório íntegro dessas proteínas, o feixe de quatro hélices não consegue se zíperar. Na junção neuromuscular, a toxina botulínica impede a fusão das vesículas de acetilcolina, paralisando os músculos voluntários e a musculatura diafragmática (paralisia flácida mortal). Já a toxina tetânica sofre transporte retrógrado axonal até a medula espinhal e atinge os interneurônios inibitórios de Renshaw: ao clivar a sinaptobrevina nessas sinapses centrais, bloqueia a liberação dos neurotransmissores inibitórios GABA e glicina, deixando os neurônios motores em excitação contínua descontrolada e desencadeando espasmos tetânicos generalizados violentos."
        ),
        (
            r"Os **Peroxissomos** são organelas citoplasmáticas multifuncionais que realizam a $\beta$-oxidação de ácidos graxos de cadeia muito longa (com mais de 22 átomos de carbono, VLCFA, como o ácido hexacosanoico, $\text{C}_{26:0}$) que não podem ser processados diretamente pelas mitocôndrias. A primeira etapa dessa oxidação gera o potente oxidante peróxido de hidrogênio ($\text{H}_2\text{O}_2$) pela enzima acil-CoA oxidase, o qual é prontamente degradado pela enzima **Catalase**. Na doença genética peroxissomal grave denominada **Adrenoleucodistrofia ligada ao X** (X-ALD, retratada no clássico filme *O Óleo de Lorenzo*), ocorre mutação no gene *ABCD1*, que codifica uma proteína transmembrana transportadora dependente de ATP ($\text{ALDP}$) responsável por importar os VLCFA do citosol para a matriz do peroxissomo. Qual é a consequência celular do defeito no transportador ALDP sobre os níveis de $\text{C}_{26:0}$ e por que esse acúmulo desestabiliza catastroficamente a bainha de mielina dos axônios e o córtex adrenal?",
            [
                r"Sem o transportador ALDP funcional, os VLCFA (C26:0) não entram no peroxissomo para oxidação e acumulam-se no citosol, incorporando-se anormalmente nos fosfolipídios de membrana das células de Schwann e oligodendrócitos; isso desestabiliza a curvatura e a fluidez da bainha de mielina provocando desmielinização axonal severa e inflamação neurodegenerativa devastadora, além de falência do córtex adrenal.",
                "O transportador ALDP destrói os ribossomos provocando a paralisia total da síntese proteica no sangue.",
                "O acúmulo de ácidos graxos transforma o oxigênio celular em gás carbônico inerte sem energia.",
                "A adrenoleucodistrofia é causada pela falta de água no interior do núcleo de neurônios motores.",
                "A catalase peroxissomal transforma os lipídios em ferro mineral que quebra os axônios do cérebro."
            ],
            "A",
            r"Compartimentação metabólica da beta-oxidação peroxissomal: Enquanto a $\beta$-oxidação mitocondrial degrada ácidos graxos de cadeia média e longa (até 16-18 carbonos) acoplando a oxidação à produção de ATP, os ácidos graxos de cadeia muito longa ($\text{VLCFA} \ge 22\text{ carbonos}$) são estericamente incompatíveis com o sistema carnitina-palmitoil transferase das mitocôndrias. Sua degradação inicial depende estritamente do peroxissomo: a enzima transmembrana ALDP (uma proteína do tipo ABC cassette, subfamília D, membro 1) transporta ésteres de VLCFA-CoA através da membrana peroxissomal com gasto de ATP. No interior do lúmen, flavoproteínas oxidam o lipídio gerando $\text{H}_2\text{O}_2$, e os ciclos oxidativos sucessivos encurtam a cadeia carbônica até octanoil-CoA ou acetil-CoA, que são então exportados para a mitocôndria concluir a oxidação.",
            r"Fisiopatologia da incorporação lipídica e neurodegeneração na X-ALD: Na ausência do transportador ALDP decorrente de mutações no gene *ABCD1*, os ésteres de $\text{C}_{26:0}$ acumulam-se no citoplasma e circulam no plasma sanguíneo em concentrações muitas vezes superiores ao normal. A célula tenta lidar com esse excesso incorporando esses ácidos graxos ultralongos nos fosfolipídios de suas membranas estruturais, com especial afinidade pela esfingomielina e gangliosídeos que constituem a espessa camada de isolamento elétrico da bainha de mielina axonal no sistema nervoso central e periférico. As cadeias excessivamente longas de 26 carbonos não se empacotam harmonicamente na bicamada: geram rigidez patológica, estresse mecânico de membrana, desacoplamento de canais iônicos e acionam uma resposta inflamatória autoimune mediada por micróglia e macrófagos. Ocorre desmielinização axonal progressiva em massa, levando à perda de visão, perda motora e demência rápida na forma cerebral infantil, além de hipotensão e colapso por atrofia do córtex adrenal (que não consegue esterificar o colesterol adequadamente)."
        ),
        (
            r"A via intrínseca (mitocondrial) da morte celular programada por **Apoptose** é ativada em resposta a danos irreparáveis no DNA celular, estresse oxidativo ou privação de sinais de sobrevivência tecidual. O evento regulatório decisivo e irreversível consiste na Permeabilização da Membrana Externa Mitocondrial (MOMP), mediada pela oligomerização das proteínas pró-apoptóticas formadoras de poro **Bax** e **Bak** (da família Bcl-2). A MOMP acarreta o extravasamento de proteínas do espaço intermembranas para o citosol, destacando-se o **Citocromo c**. No citosol, o Citocromo c liga-se à proteína adaptadora **Apaf-1** (*Apoptotic Protease Activating Factor 1*) na presença de nucleotídeos dATP/ATP. Qual é a estrutura oligomérica em formato de roda dentada de sete pontas que o complexo Citocromo c-Apaf-1 forma, e como essa máquina molecular recruta e ativa as caspases para executar a desmontagem ordenada da célula?",
            [
                r"O complexo forma o Apoptossomo (uma estrutura heptamérica de 1,4 MDa com formato de roda de sete pás); os domínios CARD centrais do apoptossomo recrutam dímeros da pró-caspase-9 iniciadora, ativando-a por clivagem proteolítica de proximidade; a caspase-9 ativa então cliva e ativa cascatas maciças das caspases executoras 3 e 7, que degradam o citoesqueleto e ativam a nuclease CAD que fragmenta o DNA internucleossomalmente.",
                "O apoptossomo transforma a membrana da mitocôndria em uma carcaça de vidro que prende a célula em dormência.",
                "A liberação de citocromo c reverte o envelhecimento celular permitindo divisões mitóticas infinitas.",
                "O citocromo c liga-se ao ribossomo forçando a tradução exclusiva de proteínas de choque térmico.",
                "A apoptose é um processo infeccioso gerado exclusivamente por picadas de insetos transmissores de vírus."
            ],
            "A",
            r"O oligômero do Apoptossomo e a indução alostérica por Citocromo c: Em células saudáveis, o monômero de Apaf-1 reside no citosol em conformação enovelada inativa e autó-inibida. Quando a proteína pró-apoptótica Bax oligomeriza-se e perfura a membrana externa da mitocôndria, o Citocromo c (que normalmente transporta elétrons entre os complexos III e IV da fosforilação oxidativa) escapa em fluxo para o citoplasma. No citosol, o Citocromo c encaixa-se estéreo-especificamente no domínio de repetições WD40 da Apaf-1. Na presença de dATP ou ATP, essa ligação induz uma dramática mudança alostérica que desenrola a proteína e expõe seu domínio oligomerizador $\text{NOD/NB-ARC}$. Sete monômeros ativados de Apaf-1 convergem e polimerizam-se simetricamente em uma colossal estrutura em forma de roda de sete pás (*heptâmero*) com massa de $1{,}4\text{ MDa}$: o **Apoptossomo**.",
            r"Recrutamento pelo domínio CARD e a cascata proteolítica executora: No centro do disco do apoptossomo projeta-se uma coroa central formada por sete Domínios de Recrutamento de Caspase ($\text{CARD}$). Essa coroa estabelece interações homotípicas fortes com os domínios CARD presentes na região pró-peptídica da enzima zimogênica *pró-caspase-9*. Conforme os monômeros de pró-caspase-9 são concentrados no interior do anel central em altíssima proximidade geométrica, eles sofrem homodimerização forçada e autoclivagem catalítica cruzada, gerando a *Caspase-9 ativa*. A caspase-9 opera como uma protease ativadora primordial: ela cliva as pró-caspases executoras (com destaque para a *Caspase-3* e a *Caspase-7*). Uma vez ativadas, essas caspases executoras promovem a clivagem cirúrgica de centenas de proteínas vitais da célula: clivam as lâminas nucleares (colapsando o envelope nuclear), clivam as proteínas de adesão focal e citoesqueleto (provocando encolhimento e arredondamento celular) e clivam a proteína inibidora $\text{ICAD}$. Desprovida de seu inibidor, a nuclease $\text{CAD}$ migra para a cromatina e corta o DNA genômico nos intervalos entre nucleossomos (em fragmentos de $180-200\text{ pares de bases}$, o padrão escada da apoptose). A célula desfaz-se em corpos apoptóticos intactos sem liberar toxinas no meio, permitindo fagocitose limpa sem induzir inflamação tecidual."
        ),
        (
            r"O transporte macromolecular bidirecional entre o citoplasma e o interior do núcleo celular ocorre com exclusividade através dos **Complexos de Poro Nuclear** (NPC, *Nuclear Pore Complex*), imensas estruturas cilíndricas octogonais com massa de $\sim 125\text{ MDa}$ compostas por cerca de 30 nucleoporinas distintas (Nups). Enquanto íons e pequenas moléculas ($\le 40\text{ kDa}$) atravessam o poro por difusão passiva simples, proteínas maiores requerem um Sinal de Localização Nuclear (NLS, *Nuclear Localization Signal*) e transportadores solúveis da família das Carioferinas (**Importinas**). O ciclo de transporte e a direcionalidade vetorial do fluxo núcleo-citoplasma dependem criticamente do estado conformacional e do gradiente da pequena GTPase monomérica **Ran**. Qual é a distribuição espacial assimétrica das proteínas reguladoras **RanGAP** e **RanGEF** (RCC1) entre os compartimentos celular e nuclear, e como os estados **Ran-GTP** e **Ran-GDP** regulam a captura e liberação da carga proteica?",
            [
                r"RanGEF localiza-se exclusivamente ancorado à cromatina dentro do núcleo mantendo altos níveis de Ran-GTP nuclear, enquanto RanGAP reside ancorado na face citoplasmática dos poros mantendo Ran-GDP no citoplasma; no citoplasma, a Importina liga-se à carga com sinal NLS; ao penetrar no núcleo, o Ran-GTP liga-se à Importina provocando a soltura imediata da carga; no retorno ao citoplasma, RanGAP hidrolisa o GTP em GDP dissociando a Importina para novo ciclo.",
                "RanGEF e RanGAP são canais iônicos de cálcio que geram pulsos elétricos para atrair proteínas por magnetismo.",
                "O complexo de poro nuclear é permeável a qualquer macromolécula sem necessidade de sinais químicos ou receptores.",
                "O transporte nuclear ocorre por fervura térmica que evapora as proteínas do citosol para o interior do núcleo.",
                "A proteína Ran realiza a transcrição de RNA transportador a partir de fitas duplas de lipídios fosforilados."
            ],
            "A",
            r"A compartmentalização enzimática geradora do gradiente Ran-GTP/Ran-GDP: A pequena proteína de ligação a nucleotídeos de guanina Ran pode alternar entre dois estados moleculares: ligada a GTP ($\text{Ran-GTP}$) ou ligada a GDP ($\text{Ran-GDP}$). A interconversão entre esses dois estados é controlada assimetricamente por duas enzimas estrategicamente segregadas por barreira física: 1) A proteína ativadora de GTPase da Ran (*RanGAP*) e suas proteínas acessórias de ancoragem ($\text{RanBP1/2}$) residem estritamente na face externa citoplasmática do poro nuclear; 2) O fator de troca de nucleotídeo de guanina (*RanGEF*, também denominado $\text{RCC1}$) está covalentemente ancorado à cromatina no interior do lúmen nuclear. Consequentemente, no interior do núcleo, o RanGEF substitui rapidamente o GDP por GTP livre, mantendo uma concentração luminal elevadíssima de $\text{Ran-GTP}$; no citoplasma, a RanGAP induz a rápida hidrólise de qualquer GTP ligado, mantendo o pool citosólico quase que $100\%$ no estado de $\text{Ran-GDP}$. Esse impressionante gradiente compartimentado fornece o combustível vetorial que guia a direção do tráfego.",
            r"Ciclo de importação de carga e descarregamento alostérico pelo poro nuclear: No citoplasma, uma proteína que contém uma sequência de aminoácidos básica NLS clássica (como $-\text{Pro-Lys-Lys-Lys-Arg-Lys-Val}-$) é reconhecida pelo heterodímero de receptores de transporte $\text{Importina-}\alpha/\beta$. A $\text{Importina-}\beta$ estabelece interações hidrofóbicas transitórias sucessivas com as repetições fenilalanina-glicina (repetições FG) que preenchem o canal central do NPC como um gel polimérico flexível, permitindo que o complexo Importina-Carga atravesse o poro por difusão facilitada. Ao despontar na face nuclear do poro, o complexo colide com os abundantes níveis de $\text{Ran-GTP}$ nucleares. O $\text{Ran-GTP}$ encaixa-se alostericamente com altíssima afinidade em um sítio conservado da $\text{Importina-}\beta$: essa ligação induz uma imediata torção conformacional no receptor que colapsa sua afinidade pela carga NLS. A carga é descarregada livre no nucleoplasma para cumprir sua função (como fatores de transcrição e polimerases). A $\text{Importina-}\beta$, agora ligada ao $\text{Ran-GTP}$, viaja de volta pelos poros até o citoplasma. Ao emergir no citosol, a $\text{RanGAP}$ aciona a hidrólise do GTP: o $\text{Ran-GTP}$ converte-se em $\text{Ran-GDP}$ e fosfato inorgânico. O $\text{Ran-GDP}$ dissocia-se da importina, deixando o receptor completamente livre para capturar uma nova molécula de carga citosólica e reiniciar o ciclo."
        ),
        (
            r"A degradação seletiva e coordenada de proteínas intracelulares anômalas, oxidadas ou de meia-vida curta (como ciclinas, fatores de transcrição e supressores tumorais) é operada pela via do **Sistema Ubiquitina-Proteassoma 26S** (UPS), cuja descoberta rendeu o Prêmio Nobel de Química de 2004 a Aaron Ciechanover, Avram Hershko e Irwin Rose. A ubiquitina é um polipeptídeo altamente conservado de 76 aminoácidos que é conjugado covalentemente a resíduos de lisina da proteína-alvo através de uma cascata enzimática sequencial composta pelas enzimas **E1** (enzima ativadora de ubiquitina), **E2** (enzima conjugadora) e **E3** (ubiquitina ligase). Uma cauda de poliubiquitinação formada por ligações isopeptídicas específicas direciona a proteína para o Proteassoma 26S. Qual é a arquitetura funcional do Proteassoma 26S (distinguindo as partículas 19S regulatória e 20S catalítica) e qual é o papel das ATPases do complexo 19S na desmontagem mecânica do substrato?",
            [
                r"A partícula 19S regulatória reconhece a cauda de poliubiquitina, remove as ubiquitinas para reciclagem via DUBs e consome ATP através de seis subunidades de ATPase (família AAA+) para desenovelar a proteína nativa e enfiá-la linearmente no estreito canal central da partícula 20S; no núcleo 20S cilíndrico, três sítios catalíticos de treonina clivam a cadeia peptídica em pequenos oligopeptídeos de 3 a 15 aminoácidos.",
                "O proteassoma 26S é uma membrana de fosfolipídios que queima proteínas em alta temperatura com vapor de água.",
                "A enzima E1 transporta as proteínas defeituosas para fora da célula através da urina sem degradá-las.",
                "A ligação de ubiquitina estabiliza a proteína impedindo que ela seja degradada pelos lisossomos da célula.",
                "O sistema proteassomal atua exclusivamente em bactérias primitivas anaeróbias desprovidas de DNA nuclear."
            ],
            "A",
            r"A cascata enzimática E1-E2-E3 e o código de poliubiquitinação: O processo de marcação molecular inicia-se com a enzima $\text{E1}$ (ativadora), que hidrolisa ATP e forma uma ligação tioéster de alta energia entre seu resíduo de cisteína e o grupo carboxila terminal ($\text{Gly76}$) da ubiquitina. Em seguida, a ubiquitina ativada é transferida para o sítio ativo de cisteína de uma enzima da família $\text{E2}$ (conjugadora). A enzima $\text{E3}$ (ubiquitina ligase), que confere a extraordinária especificidade biológica do sistema (existindo centenas de isoformas E3 diferentes na célula humana para reconhecer sequências degeneradas denominadas degrons), catalisa a transferência da ubiquitina da E2 para o grupo $\epsilon\text{-amino}$ de resíduos específicos de lisina na proteína-alvo. Ciclos sucessivos adicionam novas moléculas de ubiquitina: se a cadeia polimérica for montada via resíduos de $\text{Lisina-48}$ ($\text{K48}$), forma-se o sinal canônico de degradação proteassomal imediata.",
            r"Mecatrônica molecular do complexo Proteassoma 26S: O Proteassoma 26S é um colossal complexo molecular de aproximadamente $2{,}5\text{ MDa}$ em formato de barril cilíndrico, composto por uma partícula catalítica central cilíndrica **20S** ladeada em uma ou ambas as extremidades por partículas regulatórias **19S** (a 'tampa' do barril). A partícula 19S possui subunidades que reconhecem a cauda poliubiquitina K48 e enzimas desubiquitinilantes ($\text{DUBs}$) que clivam e reciclam as moléculas de ubiquitina intactas de volta ao citoplasma. Imediatamente abaixo, um anel hexamérico de ATPases da família $\text{AAA+}$ atua como um potente motor mecanoquímico: utilizando a energia livre de hidrólise contínua de ATP, as ATPases exercem força mecânica tracionadora que desdobra o enovelamento globular da proteína-alvo, esticando a cadeia polipeptídica em um fio linear desenovelado. Esse fio é forçado a penetrar pelo estreitíssimo poro axial da partícula catalítica 20S. A câmara interna 20S é formada por quatro anéis empilhados ($\alpha_7\beta_7\beta_7\alpha_7$); nas subunidades internas $\beta_1$, $\beta_2$ e $\beta_5$ residem sítios proteolíticos com resíduos N-terminais de treonina catalítica que exibem atividades tipo-caspase, tipo-tripsina e tipo-quimiotripsina, respectivamente. Essas proteases cortam a cadeia peptídica linear em curtos fragmentos oligopeptídicos de $3\text{ a } 15\text{ aminoácidos}$, os quais são expelidos no citosol para reciclagem por peptidases em aminoácidos puros."
        ),
        (
            r"O transporte de glicose através da membrana plasmática de células de mamíferos é mediado por uma família de transportadores uniporter de difusão facilitada (família **GLUT** / SLC2A), cujas propriedades cinéticas ajustam-se com precisão milimétrica às demandas de cada tecido corporal. O fluxo passivo de glicose exibe uma cinética hiperbólica saturável que segue o formalismo análogo ao de Michaelis-Menten: $v = \frac{V_{\max} \cdot [S]}{K_m + [S]}$, onde a constante $K_m$ representa a concentração do substrato (glicose) na qual a taxa de transporte atinge a metade de sua velocidade máxima ($V_{\max}/2$). O transportador **GLUT1** (expresso em hemácias e endotélio da barreira hematoencefálica) possui baixíssimo $K_m \approx 1{,}5\text{ mmol/L}$, enquanto o **GLUT2** (expresso nas células $\beta$ do pâncreas e hepatócitos) possui altíssimo $K_m \approx 15-20\text{ mmol/L}$, e o **GLUT4** (em miócitos esqueléticos e adipócitos) possui $K_m \approx 5\text{ mmol/L}$ e requer estimulação por **Insulina** para translocar-se das vesículas intracelulares para a superfície celular. Sabendo que a glicemia plasmática humana de jejum é de aproximadamente $5{,}0\text{ mmol/L}$ ($\approx 90\text{ mg/dL}$): qual é o significado biofísico de o GLUT1 possuir $K_m = 1{,}5\text{ mmol/L}$ e por que o elevado $K_m$ do GLUT2 é biologicamente essencial para que a célula $\beta$ pancreática atue como um sensor fisiológico de hiperglicemia pós-prandial?",
            [
                r"Com Km = 1,5 mmol/L bem abaixo da glicemia basal de 5 mmol/L, o GLUT1 opera permanentemente saturado próximo de Vmax, garantindo influxo contínuo e invariável de glicose para o encéfalo mesmo durante hipoglicemia de jejum; já o GLUT2, com Km alto (15 a 20 mmol/L), opera em faixa linear insaturada: a taxa de entrada de glicose varia proporcionalmente aos picos de glicemia após as refeições, permitindo que a taxa de glicólise e ATP na célula beta suba proporcionalmente para deflagrar a secreção de insulina.",
                "O GLUT1 transporta exclusivamente água e sal marinho enquanto o GLUT2 sintetiza insulina a partir de lipídios da pele.",
                "O Km elevado do GLUT2 faz com que o pâncreas absorva toda a glicose do corpo desmaiando o indivíduo após cada refeição.",
                "Os transportadores GLUT realizam osmose contra o gradiente químico consumindo três moléculas de ATP por glicose.",
                "O GLUT4 é ativado pelo frio e não possui nenhuma relação fisiológica com o hormônio insulina ou o diabetes."
            ],
            "A",
            r"Cinética de saturação do GLUT1 e proteção neuroenergética: A equação de transporte hiperbólico estabelece que quando a concentração extracelular de substrato $[\text{S}]$ é muito maior do que a constante de afinidade ($[\text{S}] \gg K_m$), a fração de transportadores ocupados aproxima-se de $100\%$ e a velocidade de influxo atinge platô: $v \approx V_{\max}$. Como a concentração normal de glicose no sangue varia entre $4{,}5\text{ e } 5{,}5\text{ mmol/L}$ em jejum e o transportador GLUT1 na barreira hematoencefálica possui $K_m \approx 1{,}5\text{ mmol/L}$: a razão de saturação em jejum é $v = \frac{V_{\max} \cdot 5{,}0}{1{,}5 + 5{,}0} = \frac{5{,}0}{6{,}5} V_{\max} \approx 0{,}77 V_{\max}$ (quase $80\%$ de sua capacidade máxima). Mesmo se o indivíduo enfrentar períodos prolongados de jejum onde a glicemia caia temporariamente para $3{,}0\text{ mmol/L}$, o GLUT1 continua captando glicose com altíssima taxa ($v \approx 0{,}67 V_{\max}$), blindando o metabolismo energético dos neurônios cerebrais contra oscilações glicêmicas periféricas.",
            r"O GLUT2 como sensor proporcional de hiperglicemia nas células beta pancreáticas: Por outro lado, para que o pâncreas consiga dosar a quantidade exata de insulina a ser liberada no sangue, as células $\beta$ das ilhotas de Langerhans necessitam de um sistema detector cuja taxa de captação seja estritamente sensível a alterações dinâmicas na faixa pós-prandial ($5\text{ a } 12\text{ mmol/L}$). O transportador GLUT2 possui uma constante de afinidade muito mais fraca: $K_m \approx 17\text{ mmol/L}$. Como a glicemia fisiológica ($5\text{ mmol/L}$) situa-se bem abaixo desse $K_m$, o GLUT2 opera na porção linear ascendente da curva cinética, longe da saturação: em jejum ($5\text{ mmol/L}$), a captação é de apenas $\sim 22\%$ de $V_{\max}$. Quando o indivíduo consome uma refeição rica em carboidratos e a glicemia arterial sobe para $10\text{ mmol/L}$, a velocidade de influxo salta para $\sim 37\%$ de $V_{\max}$, praticamente duplicando o fluxo de glicose para o citosol. A enzima glicoquinase (também de alto $K_m$) acelera a glicólise: a razão $\text{ATP/ADP}$ citosólica dispara, fechando canais de potássio sensíveis a ATP ($\text{K}_{\text{ATP}}$), despolarizando a membrana plasmática, abrindo canais de cálcio dependentes de voltagem e provocando a exocitose imediata de vesículas de insulina na corrente sanguínea proporcionalmente à quantidade de alimento ingerido."
        ),
        (
            r"A motilidade celular ameboide, a formação de lamelipódios na fagocitose e a migração de leucócitos através dos tecidos inflamados dependem da montagem dinâmica de filamentos de actina polarizados (**F-actina**) a partir de monômeros globulares solúveis de **G-actina**. Os filamentos exibem polaridade intrínseca estrutural com uma ponta farpada (*barbed end*, ponta positiva, $+$) de polimerização ultraveloz e uma ponta pontiaguda (*pointed end*, ponta negativa, $-$) de despolimerização lenta. A hidrólise de ATP ligado à G-actina após a incorporação gera o fenômeno de **Treadmilling** (esteira rolante molecular), onde os filamentos mantêm comprimento constante enquanto monômeros fluem continuamente da ponta $(+)$ para a $(-)$. Como a polimerização ramificada de actina mediada pelo complexo multiproteico **Arp2/3** e ativada por proteínas da família WASP/WAVE gera a força mecânica hidrodinâmica necessária para deformar a membrana plasmática e projetar o lamelipódio para a frente?",
            [
                r"O complexo Arp2/3 liga-se lateralmente a um filamento pré-existente de actina e nucleia um novo filamento com uma angulação estrita e constante de 70 graus; o crescimento contínuo das pontas farpadas (+) contra a face interna da membrana plasmática empurra mecanicamente a bicamada lipídica para a frente, gerando a protusão laminar do lamelipódio que traciona a célula na migração.",
                "Os filamentos de actina transformam-se em ossos calcificados empurrando a célula por alavancas de ferro.",
                "O complexo Arp2/3 atua quebrando a água do citoplasma em vapor de alta pressão que infla a membrana.",
                "O treadmilling de actina impede qualquer movimento celular paralisando a célula em suspensão rígida.",
                "A migração ameboide é movida pelo batimento de cílios microscópicos aderidos ao envelope nuclear."
            ],
            "A",
            r"Biofísica do Treadmilling e hidrólise de ATP na actina polarizada: A molécula de G-actina é uma ATPase enzimática lenta: quando associada a ATP ($\text{G-Actina-ATP}$), possui altíssima afinidade pela ponta farpada $(+)$ do filamento polarizado, exibindo uma concentração crítica de polimerização muito baixa ($C_c^+ \approx 0{,}1\text{ }\mu\text{mol/L}$). Após ser incorporada na ponta $(+)$, o ATP é hidrolisado irreversivelmente em ADP e fosfato inorgânico ($\text{Pi}$), e a liberação lenta do $\text{Pi}$ gera $\text{F-Actina-ADP}$. A actina ligada ao ADP possui conformação mais instável e fraca afinidade por filamentos vizinhos: na ponta pontiaguda $(-)$, a concentração crítica é muito mais elevada ($C_c^- \approx 0{,}6\text{ }\mu\text{mol/L}$). Em concentrações citosólicas intermediárias de monômeros livres (entre $0{,}1\text{ e } 0{,}6\text{ }\mu\text{mol/L}$), ocorre o *Treadmilling*: a ponta $(+)$ polimeriza continuamente na mesma velocidade em que a ponta $(-)$ perde monômeros, criando um fluxo mecânico unidirecional de subunidades mantendo o comprimento macroscópico estável.",
            r"Nucleação ramificada a 70 graus pelo Complexo Arp2/3 e protusão mecânica: Na borda anterior de avanço de um macrófago migratório, quimiocinas ativam pequenas GTPases da família Rho (como Rac1 e Cdc42). Essas proteínas translocam proteínas ativadoras da família WASP/Scar para a membrana interna, as quais recrutam e ativam o complexo **Arp2/3** (formado por 7 subunidades, incluindo as proteínas relacionadas à actina Arp2 e Arp3). O complexo ativado mimetiza um dímero de actina estável e atraca na lateral de um microfilamento prévio, disparando a nucleação de uma nova ramificação que cresce em um ângulo estereoquímico rigorosamente fixo de **$70^\circ$**. Conforme milhares dessas pontas farpadas $(+)$ alongam-se simultaneamente logo abaixo da membrana celular, a inserção térmica estocástica de novos monômeros de actina no gap entre a ponta do filamento e a membrana (o clássico *Modelo da Catraca Browniana* de George Oster) impede a retração elástica da bicamada. O empuxo coletivo dessa rede dendrítica ramificada converte energia química de ATP em deformação mecânica macroscopicamente mensurável, projetando a lâmina citoplasmática do lamelipódio em direção ao gradiente quimiotático."
        ),
        (
            r"A etapa fotoquímica da fotossíntese nas membranas tilacoides dos **Cloroplastos** converte a energia radiante dos fótons solares em energia de ligação química de **ATP** e poder redutor de **NADPH**, liberando gás oxigênio ($\text{O}_2$) na atmosfera terrestre. O fluxo de elétrons inicia-se quando fótons de luz azul/vermelha colidem com os pigmentos do complexo antena do **Fotossistema II** (PSII, $P_{680}$). A energia de ressonância é canalizada para o dímero especial de clorofila $a$ $P_{680}$, promovendo um elétron para um orbital excitado de altíssima energia ($P_{680}^*$), o qual é transferido em picossegundos para a feofitina primária, convertendo a clorofila em um cátion radical extremamente oxidante ($P_{680}^{+\bullet}$), cujo potencial redox positivo de $+1{,}25\text{ V}$ é o mais poderoso gerado na biosfera viva. Qual é o papel biológico do **Complexo Gerador de Oxigênio** (OEC, contendo o cluster catalítico inorgânico de $\text{Mn}_4\text{CaO}_5$) na extração de elétrons de moléculas de água líquida para regenerar o $P_{680}$ e qual é a equação estequiométrica da fotólise da água?",
            [
                r"O cluster inorgânico de Mn4CaO5 no centro do Complexo Gerador de Oxigênio acumula quatro equivalentes oxidantes sucessivos (ciclo dos estados S de Joliot-Kok) ao transferir elétrons para regenerar o radical P680+; ao atingir o estado S4, o complexo catalisa a quebra de duas moléculas de água segundo a equação: 2 H2O -> O2 + 4 H+ + 4 e-, liberando 1 molécula de O2 na atmosfera e 4 prótons no lúmen do tilacoide que alimentam a síntese de ATP.",
                "O complexo OEC quebra o gás oxigênio da atmosfera para transformá-lo em água subterrânea pura na raiz.",
                "A fotólise da água quebra átomos de ferro do solo gerando calor vulcânico no interior do estroma vegetal.",
                "O fotossistema II absorve elétrons do gás carbônico transformando o carbono em pedras minerais de diamante.",
                "A oxidação da água no tilacoide consome NADPH destruindo a glicose celular das folhas verdes."
            ],
            "A",
            r"Biofísica da separação fotoquímica de cargas e o cluster $\text{Mn}_4\text{CaO}_5$: O centro de reação do Fotossistema II é a única máquina molecular biológica na face da Terra com potencial eletroquímico redox formal suficiente ($E^\circ \approx +1{,}25\text{ V}$) para arrancar elétrons da água líquida ($E^\circ = +0{,}82\text{ V}$ em $\text{pH } 7$). Quando a luz excita o par de clorofilas $P_{680}$, a separação ultraveloz de cargas gera $P_{680}^{+\bullet}$ e plastoquinona reduzida ($\text{PQH}_2$). Para evitar que o sistema se recombine e degrade, o elétron perdido pelo $P_{680}^{+\bullet}$ deve ser restituído instantaneamente. Esse elétron é suprido por um resíduo redox de tirosina ($\text{Tyr}_Z$) que, por sua vez, é reduzido pelo **Complexo Gerador de Oxigênio** (OEC). A peça central do OEC é um cluster inorgânico de quatro átomos de manganês, um átomo de cálcio e cinco pontes de oxigênio ($\text{Mn}_4\text{CaO}_5$), organizado em conformação espacial assimétrica de cadeira distorcida.",
            r"O Ciclo dos Estados S de Kok e a equação estequiométrica da oxidação da água: A quebra de duas moléculas de água líquida para liberar uma molécula diatômica de gás oxigênio exige a extração de **quatro elétrons** e a remoção de quatro prótons: $2\text{ H}_2\text{O} \longrightarrow \text{O}_2 + 4\text{ H}^+ + 4\text{ e}^-$. Contudo, a absorção de cada fóton por uma molécula de clorofila só pode mover um único elétron por vez. Para resolver essa assimetria cinético-quântica, o modelo cinético dos *Estados S de Pierre Joliot e Bessel Kok* (demonstrado por pulsos curtos de laser de femtossegundos) comprovou que o cluster $\text{Mn}_4\text{CaO}_5$ atua como uma 'bateria molecular' de passos graduais: ele transita sucessivamente por cinco estados de oxidação crescentes ($S_0 \rightarrow S_1 \rightarrow S_2 \rightarrow S_3 \rightarrow S_4$), armazenando um equivalente oxidante a cada pulso de luz recebido. Ao atingir o estado transiente altamente oxidado $S_4$, o complexo extrai espontaneamente quatro elétrons de duas moléculas de $\text{H}_2\text{O}$ coordenadas ao manganês e ao cálcio: a ligação covalente oxigênio-oxigênio ($\text{O}=\text{O}$) é forjada, liberando $1\text{ molécula de O}_2$ livre para a atmosfera (a fonte de todo o oxigênio que respiramos) e descarregando $4\text{ prótons}$ ($\text{H}^+$) diretamente no lúmen do tilacoide. Esse acúmulo luminal de prótons gera um vigoroso gradiente eletroquímico ($\Delta \text{pH}$) que impulsiona a rotação da ATP Sintase tilacoidal, produzindo o ATP essencial à fixação de $\text{CO}_2$ no Ciclo de Calvin."
        ),
        (
            r"A comunicação intercelular direta e o tráfego sinérgico de substâncias solúveis e sinais iônicos em tecidos animais e vegetais ocorrem por estruturas transmembranares especializadas: as **Junções Comunicantes** (*Gap Junctions*) no reino animal e os **Plasmodesmos** no reino vegetal. Nos tecidos animais, as junções comunicantes são formadas por hexâmeros proteicos transmembranares denominados **Conexons** (compostos por seis subunidades de conexina), os quais se alinham ponta a ponta com o conexon da célula adjacente através do espaço intercelular, criando um canal hidrofílico contínuo de diâmetro interno calibrado em cerca de $1{,}5\text{ nm}$ e limite de exclusão molecular de aproximadamente $1\text{ kDa}$. Qual é a importância funcional crucial do acoplamento iônico e metabólico propiciado pelas junções comunicantes nos tecidos musculares cardíacos (discos intercalares) e como os plasmodesmos nas células vegetais mantêm a continuidade do retículo endoplasmático entre células vizinhas através do 'Desmotúbulo'?",
            [
                r"No coração, as junções comunicantes acoplam eletricamente os cardiomiócitos permitindo o fluxo desimpedido de íons sódio e cálcio gerando a despolarização sincrônica e a contração muscular uníssona do miocárdio; nos vegetais, os plasmodesmos perfuram a parede celular celulósica conectando o citoplasma e abrigando um desmotúbulo (extensão contínua do retículo endoplasmático), estabelecendo a via de transporte simplástico contínuo.",
                "As junções comunicantes liberam anticorpos no sangue transformando as células vizinhas em neutrófilos.",
                "Os plasmodesmos são canais de ferro por onde as plantas absorvem oxigênio atmosférico na escuridão.",
                "Os conexons bloqueiam a passagem de íons para impedir que as células troquem informações químicas.",
                "As junções do miocárdio desfazem-se a cada batimento cardíaco para permitir que o sangue entre nas células."
            ],
            "A",
            r"Bioeletrogênese e sincronismo de sincício no miocárdio via Conexina-43: No músculo cardíaco humano, os potenciais de ação gerados ritmicamente pelas células marcapasso do nó sinoatrial devem propagar-se com velocidade extraordinária através das aurículas e ventrículos para produzir uma ejeção sistólica eficiente e coordenada de sangue. Nos discos intercalares que conectam os cardiomiócitos adjacentes, feixes densos de junções comunicantes ricas na proteína *Conexina-43* ($\text{Cx43}$) formam canais iônicos de baixíssima resistência elétrica. Quando um miócito sofre despolarização, íons $\text{Na}^+$ e $\text{Ca}^{2+}$ fluem passivamente e quase que instantaneamente pelo poro do conexon diretamente para o citosol do miócito vizinho. Essa corrente eletrotônica despolariza a célula adjacente até o limiar de disparo sem necessidade de liberação química de neurotransmissores: o coração comporta-se funcionalmente como um gigantesco 'sincício elétrico funcional', garantindo a contração mecânica homogênea do miocárdio.",
            r"A continuidade simplástica dos Plasmodesmos e a arquitetura do Desmotúbulo: Nas células vegetais, a presença de uma parede celular celulósica rígida e espessa (de $0{,}1\text{ a } 10\text{ }\mu\text{m}$) imporia uma barreira física insuperável ao tráfego direto de nutrientes e hormônios caso não existissem os **Plasmodesmos**. Durante a citocinese vegetal, a deposição da placa celular pelas vesículas do fragmoplasto deixa aberturas cilíndricas revestidas por membrana plasmática contínua entre as células-filhas. Pelo centro geométrico do canal do plasmodesmo projeta-se o **Desmotúbulo**: um túbulo cilíndrico altamente comprimido de membrana lipídica que conecta fisicamente o lúmen do Retículo Endoplasmático de uma célula ao da célula adjacente. As células de um tecido vegetal deixam de ser ilhas isoladas e integram-se em uma única rede citoplasmática contínua e interligada: o chamado **Simplasto** (*Symplast*). Por essa via simplástica protegida, açúcares, íons inorgânicos, aminoácidos e até RNAs reguladores migram de célula a célula regulando o crescimento e desenvolvimento de caules e raízes."
        ),
        (
            r"A ancoragem mecânica das células teciduais à **Matriz Extracelular** (MEC) e a transmissão bidirecional de forças mecânicas e sinais bioquímicos ocorrem através de complexos macromoleculares transmembranares denominados **Placas de Adesão Focal**. A família central de receptores transmembranares envolvida nessa ancoragem é composta pelas **Integrinas** — heterodímeros compostos por uma subunidade $\alpha$ e uma subunidade $\beta$ associadas de forma não covalente. O domínio extracelular das integrinas liga-se a glicoproteínas da matriz (como a fibronectina e a laminina) através do motivo tripéptico conservado **RGD** (Arginina-Glicina-Aspartato), enquanto sua cauda citoplasmática conecta-se aos filamentos de actina do citoesqueleto via proteínas adaptadoras (talina, vinculina e paxilina) e ativa a **Quinase de Adesão Focal** (FAK). O descolamento da integrina da matriz induz uma forma especializada de morte celular apoptótica denominada **Anoikis**. Como as integrinas executam a 'Sinalização Bidirecional' (de fora para dentro / de dentro para fora), e por que a aquisição de resistência ao anoikis é uma etapa crucial na progressão maligna de metástases tumorais?",
            [
                r"Na sinalização 'de dentro para fora', a ligação citoplasmática de talina induz extensão e ativação de alta afinidade das integrinas para ligar-se à matriz; na 'de fora para dentro', a ancoragem à fibronectina recruta e autofosforila a FAK, disparando cascatas de sobrevivência (PI3K-Akt) que inibem caspases; em carcinomas invasivos, a mutação que gera resistência ao anoikis permite que células neoplásicas sobrevivam descoladas da matriz na circulação sanguínea, disseminando metástases mortais.",
                "As integrinas digerem a matriz extracelular transformando o colágeno em gordura alimentar no sangue.",
                "O anoikis é um processo exclusivo de regeneração de ossos fraturados em recém-nascidos.",
                "A ligação de talina quebra o núcleo celular provocando a expulsão de todos os cromossomos para a saliva.",
                "As placas de adesão focal colam as células aos órgãos utilizando secreção de resina vegetal rígida."
            ],
            "A",
            r"Mecanobiologia e sinalização bidirecional das Integrinas: As integrinas operam como sofisticados transdutores mecanoquímicos bidirecionais transmembrana. No estado inativo de repouso, o heterodímero $\alpha\beta$ adota uma conformação curvada em 'gancho', mantendo a cabeça extracelular de ligação ao ligante recolhida e com baixa afinidade por proteínas da MEC. Na *Sinalização de Dentro para Fora* (*Inside-Out*), estímulos citoplasmáticos promovem a ancoragem da proteína adaptadora *Talina* à cauda intracelular da subunidade $\beta$-integrina: essa interação rompe um grampo salino eletrostático que unia as caudas $\alpha$ e $\beta$, forçando a molécula a esticar-se ereta como um mastro de $20\text{ nm}$. O sítio de ligação extracelular abre-se com afinidade mil vezes maior pelo motivo peptídico triplo $-\text{Arg-Gly-Asp}-$ ($\text{RGD}$) presente nas fibras de fibronectina e laminina da lâmina basal. Ao ancorar-se na matriz, a integrina dispara a *Sinalização de Fora para Dentro* (*Outside-In*): a tração mecânica resistiva da matriz de colágeno força a fosforilação da $\text{Quinase de Adesão Focal}$ ($\text{FAK}$) e da tirosina quinase Src.",
            r"A barreira do Anoikis e a evasão em metástases oncológicas: Células epiteliais saudáveis dependem dessa tensão física de ancoragem contínua para manterem-se vivas: a ativação contínua da FAK estimula a rota bioenergética e pró-sobrevivência $\text{PI3K-Akt}$, a qual fosforila e inativa proteínas pró-apoptóticas como a Bad e mantém os níveis de Bcl-2 elevados. Caso uma célula epitelial perca contato físico com sua matriz circundante — seja por descamação mecânica ou extravasamento indevido —, a desativação da FAK desliga a rota Akt: as caspases ativam-se e a célula executa seu suicídio programado em poucas horas. Esse mecanismo protetor de apoptose induzida por descolamento matricial denomina-se **Anoikis** (termo grego para 'desabrigo' ou perda de casa). A resistência ao anoikis (*Anoikis Resistance*) é uma das marcas características mais temíveis do câncer maligno (*Hallmarks of Cancer*): mutações oncogênicas (como em *KRAS* ou superexpressão do receptor de tirosina quinase TrkB) forçam a ativação constitutiva de Akt independentemente de adesão. A célula cancerosa descola-se de seu tecido primário, penetra nos capilares sanguíneos e linfáticos, viaja na corrente circulatória em suspensão sem morrer por anoikis e aloja-se em órgãos distantes (pulmões, fígado e cérebro), fixando focos metastáticos letais."
        )
    ]

    # Processa as 20 questões básicas
    for i, (enunciado, alts, gab, exp) in enumerate(basicas, 1):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF06CI05 | dificuldade: basico | objeto: estrutura-celular-organelas-unidade-vital -->")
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
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF06CI05 | dificuldade: intermediario | objeto: estrutura-celular-organelas-unidade-vital -->")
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
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF06CI05 | dificuldade: dificil | objeto: estrutura-celular-organelas-unidade-vital -->")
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
    lines.append("- JUNQUEIRA, Luiz Carlos; CARNEIRO, José. Biologia Celular e Tecidual. 9. ed. Rio de Janeiro: Guanabara Koogan, 2013.")
    lines.append("- LODISH, Harvey et al. Biologia Celular e Molecular. 7. ed. Porto Alegre: Artmed, 2014.")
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

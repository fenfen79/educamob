# -*- coding: utf-8 -*-
"""
Script gerador da lista de 60 exercícios atômicos de Ciências do 6º Ano - Capítulo 03:
Objeto de Conhecimento: Métodos físicos de separação de misturas
Habilidade: EF06CI03
Destino: content/fundamental-2/6-ano/ciencias/cap-03-separacao-de-materiais/ebooks/ef06ci03-exercicios.md
"""

import sys
import subprocess

def main():
    dest = "content/fundamental-2/6-ano/ciencias/cap-03-separacao-de-materiais/ebooks/ef06ci03-exercicios.md"
    tmp = "temp_draft.md"

    lines = []
    lines.append("---")
    lines.append('série: "6º Ano do Ensino Fundamental"')
    lines.append('disciplina: "Ciências"')
    lines.append('objeto_de_conhecimento: "Métodos físicos de separação de misturas"')
    lines.append('ebook_fonte: "content/fundamental-2/6-ano/ciencias/cap-03-separacao-de-materiais/ebooks/ef06ci03.md"')
    lines.append('habilidades: "EF06CI03"')
    lines.append("total_exercicios: 60")
    lines.append("distribuicao:")
    lines.append("  basico: 20")
    lines.append("  intermediario: 20")
    lines.append("  dificil: 20")
    lines.append("---")
    lines.append("")
    lines.append("# Lista de Exercícios: Métodos Físicos de Separação de Misturas e Aplicações Industriais")
    lines.append("")
    lines.append("## Nível Básico (Questões 1-20)")
    lines.append("")

    basicas = [
        (
            "Qual método de separação tradicional é empregado domesticamente para retirar manualmente pedrinhas e impurezas de grãos de feijão cru antes do cozimento?",
            [
                "Catação manual.",
                "Destilação fracionada.",
                "Centrifugação rápida.",
                "Filtração a vácuo.",
                "Sublimação forçada."
            ],
            "A",
            "A catação baseia-se na seleção visual e mecânica direta de sólidos de tamanhos ou aspectos perceptivelmente diferentes."
        ),
        (
            "Em uma obra de construção civil, qual procedimento é comumente realizado com uma tela de malha para separar a areia fina de pedregulhos maiores?",
            [
                "Peneiração (ou tamisação).",
                "Decantação gravitacional.",
                "Destilação simples.",
                "Cromatografia líquida.",
                "Levigação em calha."
            ],
            "A",
            "A peneiração utiliza telas com orifícios de tamanho calibrado para reter partículas maiores e deixar passar as menores."
        ),
        (
            "Ao assoprar uma mistura de grãos de amendoim torrado com suas cascas leves, as cascas voam para longe enquanto os grãos caem. Como se chama esse método?",
            [
                "Ventilação.",
                "Flotação.",
                "Imantação.",
                "Evaporação.",
                "Dissolução."
            ],
            "A",
            "A ventilação emprega uma corrente de ar que arrasta a fração de menor densidade e massa superficial, separando-a dos grãos mais densos."
        ),
        (
            "Na mineração artesanal em leitos de rios, o garimpeiro agita a bateia na água para que a areia leve seja arrastada e o ouro pesado permaneça no fundo. Esse processo é a:",
            [
                "Levigação.",
                "Destilação simples.",
                "Tamisação fina.",
                "Filtração a vácuo.",
                "Cristalização rápida."
            ],
            "A",
            "A levigação utiliza uma corrente de água corrente para transportar os sólidos menos densos, concentrando os sólidos densos no fundo."
        ),
        (
            "Qual propriedade física da matéria permite separar limalha de ferro misturada com pó de serragem de madeira usando um ímã?",
            [
                "O magnetismo (ferromagnetismo do ferro).",
                "O ponto de ebulição do ferro.",
                "A solubilidade do ferro em água.",
                "A cor avermelhada do metal.",
                "O estado de agregação gasoso."
            ],
            "A",
            "A separação magnética (ou imantação) aproveita a atração exercida por um campo magnético sobre materiais ferromagnéticos como ferro, cobalto e níquel."
        ),
        (
            "Para separar uma mistura sólida de serragem e areia, adiciona-se água líquida em um copo. A serragem flutua na superfície e a areia afunda. Como se denomina esse método?",
            [
                "Flotação.",
                "Centrifugação.",
                "Destilação fracionada.",
                "Sublimação reversa.",
                "Liquefação gasosa."
            ],
            "A",
            "A flotação ocorre quando se adiciona um líquido de densidade intermediária que faz o sólido menos denso flutuar e o mais denso decantar no fundo."
        ),
        (
            "No preparo matinal de café coado com pó e água quente, qual método físico separa a borra sólida da bebida líquida?",
            [
                "Filtração simples.",
                "Decantação lenta.",
                "Destilação a vácuo.",
                "Tamisação rotativa.",
                "Ventilação forçada."
            ],
            "A",
            "O filtro de papel poroso retém as partículas sólidas da borra de café maiores que seus poros microscópicos, deixando passar o extrato líquido solúvel."
        ),
        (
            "Deixar um copo de água barrenta em repouso por várias horas para que a terra assente no fundo é uma etapa fundamental de qual método de separação?",
            [
                "Decantação (sedimentação).",
                "Destilação simples.",
                "Centrifugação térmica.",
                "Evaporação a vácuo.",
                "Catação óptica."
            ],
            "A",
            "A decantação fundamenta-se na ação da gravidade que faz as partículas sólidas mais densas depositarem-se no fundo do vaso ao longo do repouso."
        ),
        (
            "Em laboratórios de análises clínicas, qual aparelho mecânico gira tubos de sangue em altíssima rotação para separar rapidamente o plasma das células sanguíneas?",
            [
                "Centrífuga de laboratório.",
                "Balão volumétrico.",
                "Coluna de destilação fracionada.",
                "Funil de decantação de bromo.",
                "Condensador de Liebig."
            ],
            "A",
            "A centrífuga acelera o processo de decantação mecânica aplicando aceleração centrífuga que força os elementos figurados densos para o fundo do tubo."
        ),
        (
            "Qual vidraria de laboratório dotada de torneira na base é especificamente utilizada para separar dois líquidos imiscíveis de densidades diferentes, como água e óleo?",
            [
                "Funil de decantação (ou funil de bromo).",
                "Pipeta graduada de vidro.",
                "Placa de Petri estéril.",
                "Tubo capilar de ensaio.",
                "Vidro de relógio fosco."
            ],
            "A",
            "O funil de decantação permite escoar pela torneira inferior o líquido mais denso que se posiciona na fase inferior, retendo a fase menos densa."
        ),
        (
            "Nas salinas litorâneas, de que maneira o sal de cozinha é extraído da água do mar em lagoas rasas ao ar livre?",
            [
                "Por evaporação da água sob ação contínua da luz solar e dos ventos.",
                "Por filtração da água marinha através de tecidos de algodão grosso.",
                "Por imantação dos cristais usando ímãs de alta potência.",
                "Por congelamento imediato de todo o volume do oceano atlântico.",
                "Por queima química do oceano em reatores nucleares selados."
            ],
            "A",
            "A evaporação natural remove o solvente volátil (água) para a atmosfera, atingindo o limite de solubilidade e provocando a cristalização do sal no fundo."
        ),
        (
            "Para purificar água salgada recuperando tanto a água líquida potável pura quanto o sal sólido, qual equipamento deve ser utilizado?",
            [
                "Um aparelho de destilação simples.",
                "Uma peneira de malha de aço fina.",
                "Um funil de papel comum aberto.",
                "Uma máquina de ventilação mecânica.",
                "Uma esteira de catação manual."
            ],
            "A",
            "A destilação simples vaporiza a água líquida no balão e a condensa em tubo resfriado, separando-a do sal sólido que possui ponto de ebulição extremamente elevado."
        ),
        (
            "Qual peça essencial de um aparelho de destilação é responsável por resfriar o vapor do líquido e fazê-lo voltar ao estado líquido?",
            [
                "O condensador.",
                "O bico de Bunsen.",
                "A tela de amianto.",
                "A coluna de catação.",
                "O termômetro de mercúrio."
            ],
            "A",
            "O condensador possui uma jaqueta de água fria em circulação contínua que retira calor do vapor, provocando sua condensação imediata em líquido puro."
        ),
        (
            "Para separar uma mistura homogênea de dois líquidos miscíveis que fervem em temperaturas diferentes (como água a 100 graus e acetona a 56 graus), utiliza-se a:",
            [
                "Destilação fracionada.",
                "Filtração simples.",
                "Levigação hidráulica.",
                "Decantação estática.",
                "Ventilação gravitacional."
            ],
            "A",
            "A destilação fracionada emprega uma coluna de fracionamento para separar líquidos miscíveis explorando a diferença nos seus pontos de ebulição."
        ),
        (
            "Nas refinarias de petróleo, o óleo cru bruto é separado em diversas frações úteis (gasolina, diesel, querosene) através de qual grande processo industrial?",
            [
                "Destilação fracionada em torres gigantescas de pratos.",
                "Catação manual de fragmentos em esteiras rolantes.",
                "Filtração simples por papel absorvente especial.",
                "Peneiração rotativa de partículas em moinhos.",
                "Flotação pura em tanques de água doce pura."
            ],
            "A",
            "A destilação fracionada contínua aquece o óleo bruto e separa os hidrocarbonetos em diferentes alturas da torre conforme seus pontos de ebulição decrescentes."
        ),
        (
            "Na primeira etapa de captação de uma Estação de Tratamento de Água (ETA), a passagem da água por grandes grades metálicas serve para:",
            [
                "Reter galhos, troncos, plásticos e folhas maiores (gradeamento).",
                "Esterilizar todas as bactérias e vírus patogênicos da represa.",
                "Evaporar os metais pesados presentes no lodo do fundo do rio.",
                "Adicionar flúor para proteger os dentes de toda a população da cidade.",
                "Transformar a água bruta em vapor d'água destilado puro instantaneamente."
            ],
            "A",
            "O gradeamento é uma retenção mecânica primária que impede a entrada de detritos grosseiros nos encanamentos e bombas da estação."
        ),
        (
            "Qual é a função do produto químico coagulante (como o sulfato de alumínio) adicionado à água na fase inicial de uma ETA?",
            [
                "Aglutinar partículas microscópicas de sujeira e argila coloidal em flocos densos na floculação.",
                "Colorir a água de azul para permitir a visualização óptica de peixes no tanque.",
                "Aumentar o salitre da água tornando-a salgada para preservação biológica.",
                "Congelar a água em pedras de gelo mineral no interior das canaletas.",
                "Evaporar todo o volume do reservatório para eliminar a umidade do ar."
            ],
            "A",
            "O coagulante desestabiliza as cargas elétricas das partículas coloidais de argila, permitindo que elas se choquem e formem flocos pesados fáceis de decantar."
        ),
        (
            "Se um estudante passar uma solução homogênea de água com açúcar totalmente dissolvido por um filtro de papel comum de laboratório, o que acontecerá?",
            [
                "A água e o açúcar passarão juntos pelo filtro, pois as moléculas de açúcar dissolvidas são infinitamente menores que os poros do papel.",
                "Todo o açúcar sólido ficará retido no papel e apenas a água pura descerá límpida.",
                "O papel de filtro se dissolverá instantaneamente virando vapor de celulose quente.",
                "O açúcar sofrerá combustão espontânea liberando fumaça cinzenta no béquer.",
                "A água evaporará instantaneamente deixando cubos de açúcar seco sobre o papel."
            ],
            "A",
            "Filtros comuns retêm apenas partículas sólidas de misturas heterogêneas; solutos em misturas homogêneas encontram-se dispersos molecularmente e atravessam os poros livremente."
        ),
        (
            "Qual propriedade física é diretamente responsável por fazer uma gota de azeite flutuar sobre a superfície da água líquida?",
            [
                "A menor densidade do azeite em comparação com a densidade da água.",
                "A temperatura de congelamento do azeite que é de duzentos graus negativos.",
                "O ponto de ebulição do azeite que é menor que o ponto de fusão do vidro.",
                "A atração magnética gerada pelas moléculas de clorofila da azeitona.",
                "A presença de oxigênio gasoso borbulhando continuamente na gordura vegetal."
            ],
            "A",
            "Líquidos imiscíveis organizam-se verticalmente pela densidade: o azeite flutua porque sua massa por unidade de volume é menor do que a da água líquida."
        ),
        (
            "Todos os métodos tradicionais de separação de misturas (filtração, decantação, destilação) caracterizam-se por:",
            [
                "Serem baseados exclusivamente em fenômenos físicos, sem alterar a identidade química das substâncias componentes.",
                "Destruírem os átomos das substâncias originais transformando-os em novos elementos da tabela.",
                "Exigirem reações de combustão com liberação permanente de fogo e fumaça em recipientes abertos.",
                "Serem processos químicos irreversíveis que nunca permitem recuperar a substância original intacta.",
                "Funcionarem apenas no vácuo espacial absoluto fora da atmosfera do planeta Terra."
            ],
            "A",
            "Os processos de separação de misturas fundamentam-se unicamente em discrepâncias de propriedades físicas (densidade, volatilidade, granulometria) preservando as moléculas originais."
        )
    ]

    intermediarias = [
        (
            "Para separar uma mistura de sal de cozinha (NaCl) e areia fina, um estudante adiciona água líquida, agita até dissolver o sal, filtra a mistura e aquece o líquido filtrado até a secura. Quais métodos físicos foram empregados sequencialmente nessa rota?",
            [
                "Dissolução fracionada, filtração simples e evaporação (ou cristalização).",
                "Catação manual, levigação em canal e destilação fracionada.",
                "Imantação magnética, decantação periforme e sublimação forçada.",
                "Tamisação em peneira de malha, ventilação de ar e centrifugação rápida.",
                "Flotação bifásica, liquefação gasosa e decantação gravimétrica."
            ],
            "A",
            "A água dissolve seletivamente o sal (dissolução fracionada); o papel retém a areia insolúvel (filtração); e o calor evapora a água cristalizando o sal puro (evaporação)."
        ),
        (
            "Em uma estação de tratamento de água de esgoto (ETE) ou de água potável (ETA), os leitos filtrantes rápidos de alta eficiência são montados com camadas sobrepostas de quais materiais granulares?",
            [
                "Carvão antracito, areia de diferentes granulações e cascalho (seixo rolado).",
                "Folhas de papel toalha, raspas de borracha de pneu e pedras de calcário puro.",
                "Limalha de ferro imantada, serragem de pinho e placas de cobre maciço.",
                "Farinha de trigo, sal grosso marinho e açúcar refinado industrial.",
                "Esferas de vidro ôco, algodão hidrófilo e pó de carvão vegetal ativo cru."
            ],
            "A",
            "Filtros de multicamadas utilizam materiais inertes de densidades e granulometrias decrescentes (antracito no topo, areia no meio e cascalho na base) para retenção profunda."
        ),
        (
            "No processo de destilação fracionada do petróleo, qual é a razão física pela qual frações como a gasolina e o querosene se separam em alturas diferentes da torre de refino?",
            [
                "Porque possuem massas molares e forças intermoleculares distintas, resultando em temperaturas de ebulição diferentes que condensam nos pratos da torre conforme o gradiente térmico vertical.",
                "Porque a gasolina contém elétrons mais pesados que descem para o fundo por atração magnética terrestre.",
                "Porque o querosene reage quimicamente com o metal da torre transformando-se em gás sólido invisível.",
                "Porque a torre de refino possui filtros de papel milimétricos que barram a passagem do diesel no topo.",
                "Porque a gravidade só puxa para baixo os hidrocarbonetos que possuem menos de três átomos de carbono."
            ],
            "A",
            "À medida que os vapores sobem na torre de fracionamento, a temperatura diminui: frações com maiores pontos de ebulição condensam nos pratos inferiores; frações mais voláteis atingem o topo."
        ),
        (
            "Durante a fabricação do queijo minas frescal, adiciona-se coalho ao leite morno. O leite talha formando uma massa gelatinosa densa e um líquido translúcido esverdeado (soro de leite). Qual método mecânico separa a massa de queijo do soro?",
            [
                "Filtração ou prensagem através de tecidos de algodão ou formas perfuradas (dessoragem).",
                "Destilação simples em balão de vidro com condensador de Liebig.",
                "Imantação magnética utilizando barras imantadas de alta intensidade.",
                "Sublimação em câmara fria abaixo de zero grau Celsius.",
                "Levigação em correnteza de água de rio cristalino."
            ],
            "A",
            "A dessoragem do queijo é uma operação de filtração e drenagem mecânica onde o soro líquido escoa pelos orifícios da forma retendo a coalhada sólida."
        ),
        (
            "Em usinas de reciclagem de resíduos sólidos urbanos de grande porte, qual método automatizado é utilizado para separar latas de ferro e aço de embalagens plásticas e latas de alumínio em uma esteira em movimento?",
            [
                "Separação magnética contínua através de polias ou tambores eletromagnéticos suspensos.",
                "Flotação mecânica utilizando óleo vegetal de soja aquecido a duzentos graus.",
                "Destilação a vácuo com colunas verticais de quarenta metros de altura.",
                "Tamisação em peneiras de tecido cirúrgico com malha nanométrica.",
                "Ventilação acústica por ondas sonoras que explodem o alumínio."
            ],
            "A",
            "Polias magnéticas posicionadas na extremidade de esteiras atraem seletivamente os materiais ferrosos (aço e ferro), desviando-os para caçambas próprias, enquanto plásticos e alumínio caem por inércia."
        ),
        (
            "Por que a destilação simples é plenamente eficiente para dessalinizar a água do mar, mas completamente ineficaz para separar uma mistura homogênea de água e álcool etílico?",
            [
                "Porque a diferença de ponto de ebulição entre a água (100°C) e o sal (1465°C) é gigantesca, enquanto a água e o etanol possuem pontos de ebulição relativamente próximos (100°C e 78°C), exigindo uma coluna de fracionamento.",
                "Porque o sal marinho evapora primeiro que a água destruindo o condensador de vidro.",
                "Porque o álcool etílico se transforma em sal quando entra em contato com o calor do fogo.",
                "Porque a água destilada é proibida pelas leis da física de conter moléculas orgânicas dissolvidas.",
                "Porque a mistura de água e álcool é heterogênea e deveria ser separada por um funil de decantação."
            ],
            "A",
            "A destilação simples exige que um componente seja significativamente não volátil. Quando ambos os líquidos são voláteis com pontos de ebulição próximos, seus vapores sobem juntos, exigindo os pratos de refluxo da destilação fracionada."
        ),
        (
            "Em indústrias químicas que processam minerais, o método de flotação é aprimorado pela injeção forçada de microbolhas de ar e agentes químicos surfactantes (espumantes e coletores). Esse processo de flotação por ar dissolvido atua:",
            [
                "Tornando certas partículas minerais hidrofóbicas, de modo que elas adiram às bolhas de ar e subam até a superfície formando uma espuma rica e concentrada.",
                "Dissolvendo o minério de ferro transformando as pedras em líquido incolor límpido.",
                "Congelando o fundo do tanque para que a gravidade empurre o metal para fora da cuba.",
                "Neutralizando a carga elétrica dos átomos para que eles evaporem na forma de gás hélio.",
                "Quebrando os núcleos atômicos do minério gerando calor de fissão que funde o rejeito."
            ],
            "A",
            "Na flotação industrial de minérios, coletores químicos ligam-se seletivamente a minerais de interesse tornando-os repelentes à água (hidrofóbicos); as bolhas de ar capturam essas partículas e as elevam à espuma sobrenadante."
        ),
        (
            "Ao abrir a torneira de um funil de decantação contendo uma mistura de água e tetracloreto de carbono (CCl4, solvente orgânico imiscível mais denso que a água), qual líquido deve ser escoado primeiro pelo fundo da vidraria?",
            [
                "O tetracloreto de carbono, pois é o líquido mais denso que se posiciona na fase inferior do funil.",
                "A água líquida, pois todos os líquidos aquosos sempre afundam abaixo de compostos orgânicos.",
                "Nenhum dos dois, pois a torneira de vidro funde os dois líquidos em uma pasta sólida incolor.",
                "Ambos os líquidos descem misturados em uma única corrente homogênea como se fossem solução.",
                "O ar atmosférico que estava dissolvido no gargalo superior do funil de vidro."
            ],
            "A",
            "O tetracloreto de carbono possui densidade de aproximadamente 1,59 g/cm3, superior à da água (1,00 g/cm3). Portanto, ocupa a fase inferior e é o primeiro a ser descarregado ao abrir a válvula."
        ),
        (
            "No refino de açúcar a partir do caldo de cana, após a concentração e evaporação do xarope, obtém-se uma massa cozida contendo cristais de sacarose envoltos em melaço líquido escuro. Qual método industrial separa os cristais de açúcar do melaço?",
            [
                "Centrifugação industrial em cestos perfurados de alta velocidade de rotação.",
                "Decantação natural lenta em lagoas profundas a céu aberto durante três anos.",
                "Catação manual de cada cristal de sacarose por operários munidos de pinças.",
                "Ventilação forçada em túneis de vento que dissolvem o melaço em ar quente.",
                "Imantação magnética utilizando imãs de neodímio aplicados ao açúcar doce."
            ],
            "A",
            "Centrífugas industriais de cesto perfurado giram a massa em alta velocidade angular: a força centrífuga expulsa o melaço líquido pelas perfurações laterais retendo a torta de cristais brancos de sacarose na tela."
        ),
        (
            "A naftalina sólida e o iodo metálico têm a capacidade de passar diretamente do estado sólido para o estado gasoso sem virar líquido. Se tivermos uma mistura de areia e naftalina, qual método térmico direto separa facilmente essas duas substâncias?",
            [
                "Sublimação fracionada (aquecimento brando recolhendo o vapor em superfície fria).",
                "Filtração a vácuo com papel de microfibra de vidro umedecido com acetona.",
                "Decantação em funil de bromo preenchido com mercúrio líquido pesado.",
                "Tamisação em peneira de malha de aço sob vibração ultrassônica mecânica.",
                "Levigação em bateia de garimpo utilizando fluxo constante de óleo diesel."
            ],
            "A",
            "Aquece-se a mistura; a naftalina sublima transformando-se em vapor, que condensa-se e recristaliza-se em uma tampa de vidro fria posicionada sobre o béquer, deixando a areia pura no fundo."
        ),
        (
            "Na indústria de perfumaria fina, como se realiza a extração do óleo essencial de pétalas delicadas de flores (como rosa e jasmim) sem que o calor excessivo queime ou decomponha as fragrâncias?",
            [
                "Por destilação por arraste a vapor d'água (ou extração por solventes orgânicos voláteis).",
                "Por queima direta das flores em fornalhas industriais a carvão mineral.",
                "Por peneiração mecânica das pétalas secas em telas vibratórias de cobre.",
                "Por centrifugação do solo das plantações onde as roseiras foram plantadas.",
                "Por imantação magnética das folhas usando eletroímãs de alta voltagem."
            ],
            "A",
            "No arraste a vapor, o vapor d'água arrasta compostos orgânicos voláteis imiscíveis em temperaturas inferiores ao ponto de ebulição do óleo puro, evitando a termodecomposição térmica das essências."
        ),
        (
            "A técnica de cromatografia em papel é frequentemente demonstrada desenhando um ponto com caneta esferográfica preta em uma tira de papel poroso e mergulhando a base em álcool. O que faz com que várias faixas de cores diferentes surjam ao longo da tira?",
            [
                "A fase móvel líquida sobe por capilaridade arrastando os diferentes pigmentos da tinta, que se separam de acordo com suas afinidades relativas entre o solvente e as fibras do papel.",
                "A caneta queima o papel de celulose formando cinzas coloridas por combustão espontânea.",
                "O álcool atua como uma lente de aumento óptica que divide a luz solar em cores primárias.",
                "As moléculas de tinta sofrem fissão nuclear liberando elétrons coloridos na atmosfera.",
                "O papel de filtro congela o corante preto transformando-o em pequenos cubos de gelo."
            ],
            "A",
            "A cromatografia explora a adsorção diferencial e partição dos solutos entre a fase estacionária sólida (celulose) e a fase móvel líquida (eluente) que ascende por capilaridade."
        ),
        (
            "Nas usinas de beneficiamento de café do Brasil, os grãos de café recém-colhidos são descarregados em tanques de água chamados de lavadores/separadores. Por que os grãos verdes e maduros de qualidade afundam enquanto os grãos 'bóia' (secos ou brocados) flutuam?",
            [
                "Porque os grãos perfeitos são densos e afundam na água, enquanto grãos danificados por pragas ou ressecados possuem ar interno e menor densidade, separando-se por flotação natural.",
                "Porque os grãos bóia são ferromagnéticos e repelem o campo magnético do tanque de água.",
                "Porque a água quente dissolve os grãos maduros transformando-os em vapor aromático.",
                "Porque os grãos verdes sofrem decantação magnética induzida pela eletricidade do motor.",
                "Porque o café maduro é menos denso que o ar atmosférico e sobe voando para fora do lavador."
            ],
            "A",
            "Trata-se de uma aplicação agroindustrial clássica de flotação e decantação por densidade diferencial na água pura, classificando os frutos de café automaticamente."
        ),
        (
            "O que diferencia fundamentalmente uma filtração a vácuo (filtração por sucção utilizando funil de Büchner e trompa de vácuo) de uma filtração simples por gravidade?",
            [
                "A filtração a vácuo aplica uma sucção na parte inferior do frasco kitassato, gerando um diferencial de pressão que acelera drasticamente a velocidade de passagem do líquido e produz um sólido mais seco.",
                "A filtração a vácuo transforma o líquido em vapor eliminando a necessidade de recolher o filtrado.",
                "A filtração simples altera a composição química do soluto transformando água em acetona.",
                "A filtração a vácuo só funciona com materiais radioativos pesados dentro de câmaras blindadas.",
                "Não há diferença técnica sendo apenas um recurso visual para modernizar o laboratório."
            ],
            "A",
            "O gradiente de pressão gerado pelo vácuo parcial no kitassato força o líquido a atravessar a barreira porosa rapidamente, superando a lenta drenagem por gravidade e desidratando o retido."
        ),
        (
            "Em uma indústria alimentícia, o leite integral passa por um desnatador centrífugo contínuo que separa o leite desnatado do creme de leite (nata rica em gordura). Como a física explica a separação da gordura nesse equipamento?",
            [
                "Os glóbulos de gordura lipídica possuem menor densidade que a fase aquosa e movem-se em direção ao eixo central de rotação da centrífuga, enquanto o soro mais denso é impelido para a periferia.",
                "A gordura do leite é repelida pelas lâminas de aço inoxidável por indução magnética pura.",
                "O calor do desnatador queima todas as proteínas do leite deixando apenas óleo vegetal no centro.",
                "A centrifugação congela a nata transformando a gordura do leite em gelo seco comestível.",
                "O leite desnatado evapora completamente saindo pela chaminé superior da centrífuga."
            ],
            "A",
            "Na centrifugação contínua de emulsões, o componente de menor densidade (glóbulos graxos) sofre menor força centrífuga e converge para o centro, enquanto a fase aquosa densa é arremessada para as bordas."
        ),
        (
            "Durante a extração industrial de salinas marinhas, por que o gesso (sulfato de cálcio) precipita antes do sal de cozinha (cloreto de sódio) nas lagoas de evaporação?",
            [
                "Porque o sulfato de cálcio possui um produto de solubilidade (Kps) muito menor que o cloreto de sódio, saturando e cristalizando primeiro com a perda inicial de água.",
                "Porque o sulfato de cálcio é um gás que cai das nuvens de chuva que passam sobre a salina.",
                "Porque o cloreto de sódio atrai calor destruindo os cristais de gesso dissolvidos na água.",
                "Porque os operadores da salina jogam ácido sulfúrico no mar para queimar as impurezas.",
                "Porque as leis da termodinâmica exigem que todo sal branco evapore a cinquenta graus Celsius."
            ],
            "A",
            "A cristalização fracionada em salinas segue a ordem de solubilidade: sais menos solúveis como CaSO4 precipitam nos primeiros evaporadores; o NaCl cristaliza puro nas lagoas cristalizadoras finais."
        ),
        (
            "A dessalinização por osmose reversa é um dos métodos mais modernos para obter água potável a partir da água do mar em regiões desérticas. Como esse processo mecânico opera?",
            [
                "Aplica-se uma altíssima pressão hidráulica sobre a água salgada superando a sua pressão osmótica natural, forçando as moléculas de água pura a atravessar uma membrana semipermeável de poros nanométricos que barra os íons de sal.",
                "Ferve-se o oceano inteiro a mais de quinhentos graus Celsius utilizando caldeiras a óleo diesel.",
                "Adicionam-se pedras de carvão ativado que dissolvem o sal transformando a água salgada em leite doce.",
                "Utilizam-se ímãs gigantescos instalados no fundo do oceano que atraem o sódio para o centro da Terra.",
                "Resfria-se a água até virar blocos de gelo salgado que são quebrados com britadeiras industriais."
            ],
            "A",
            r"Na osmose reversa, a pressão mecânica exercida supera a pressão osmótica da solução salina ($\sim 27\text{ atm}$), empurrando seletivamente a água através da membrana polimérica e retendo íons Na+ e Cl-."
        ),
        (
            "Em estações de tratamento de esgoto (ETEs), após a aeração biológica nos tanques de lodos ativados, a mistura líquida segue para os decantadores secundários. Qual é o papel dessa etapa na purificação do efluente?",
            [
                "Permitir que a biomassa bacteriana pesada (flocos biológicos) assente no fundo por sedimentação gravitacional, clarificando a água tratada para descarte seguro no rio.",
                "Evaporar todo o esgoto líquido transformando a sujeira em vapor aromático de rosas.",
                "Adicionar açúcar e sal para enriquecer o solo com nutrientes químicos alimentares.",
                "Eletrificar o esgoto com raios elétricos para transformar o lodo em barras de ferro puro.",
                "Filtrar o lodo em tecidos finos de seda artificial sob temperaturas de ebulição contínua."
            ],
            "A",
            "Os decantadores secundários clarificam o efluente biológico por gravidade: os flocos de bactérias decantam formando o lodo secundário (parte recirculada e parte descartada) e a água límpida verte pelo topo."
        ),
        (
            "Por que uma coluna de destilação fracionada de laboratório é preenchida internamente com obstáculos físicos como bolinhas de vidro ou anéis de porcelana?",
            [
                "Para multiplicar a área de contato e promover sucessivos ciclos de condensação e vaporização ao longo da coluna, garantindo que apenas o vapor da substância mais volátil alcance o topo puro.",
                "Para impedir que a luz da sala entre no balão de aquecimento alterando a cor do líquido.",
                "Para filtrar quimicamente os metais pesados transformando o vapor em ar atmosférico puro.",
                "Para reter os elétrons do líquido aquecido gerando eletricidade estática para a bancada.",
                "Para quebrar o vidro da vidraria caso a temperatura suba acima de cem graus Celsius."
            ],
            "A",
            "O recheio interno aumenta o número de 'pratos teóricos': vapores do composto menos volátil colidem, perdem calor, condensam e refluxam, enquanto o composto mais volátil avança desimpedido até o topo."
        ),
        (
            "Em laboratório, um aluno recebe a tarefa de recuperar o solvente líquido acetona a partir de uma solução homogênea de acetona contendo corante amarelo não volátil. Qual método e qual resultado visual serão observados no condensador?",
            [
                "Destilação simples; no frasco coletor gotejará acetona líquida perfeitamente incolor e pura, enquanto todo o corante amarelo permanecerá retido no balão de aquecimento.",
                "Filtração comum em papel; o corante ficará retido no papel e a acetona sairá amarela no fundo.",
                "Decantação lenta; o corante amarelo flutuará como uma lâmina de óleo sobre a acetona após repouso.",
                "Tamisação fina; o corante será retido em uma peneira plástica de cozinha e a acetona evaporará.",
                "Ventilação forçada; o corante voará para fora do frasco deixando a acetona líquida no chão."
            ],
            "A",
            "Como o corante é um soluto não volátil dissolvido em um líquido volátil puro (acetona, PE = 56°C), a destilação simples isola o líquido no condensador com 100% de pureza e retenção do pigmento no balão."
        )
    ]

    dificeis = [
        (
            r"A Lei de Darcy governa o fluxo de fluidos através de meios filtrantes porosos na engenharia química: $Q = \frac{K \cdot A \cdot \Delta P}{\mu \cdot L}$, onde $Q$ é a vazão volumétrica de filtrado ($\text{m}^3/\text{s}$), $K$ é a permeabilidade intrínseca da torta e do filtro ($\text{m}^2$), $A$ é a área superficial de filtração ($\text{m}^2$), $\Delta P$ é a queda de pressão hidráulica através do leito ($\text{N/m}^2$ ou $\text{Pa}$), $\mu$ é a viscosidade dinâmica do líquido ($\text{Pa}\cdot\text{s}$) e $L$ é a espessura do bolo de filtração retido ($\text{m}$). Em um filtro-prensa industrial com área $A = 2{,}0\text{ m}^2$, permeabilidade $K = 1{,}0 \times 10^{-11}\text{ m}^2$ e espessura inicial de torta $L = 0{,}02\text{ m}$, filtra-se uma suspensão aquosa com viscosidade $\mu = 1{,}0 \times 10^{-3}\text{ Pa}\cdot\text{s}$ sob uma pressão diferencial aplicada de $\Delta P = 4{,}0 \times 10^5\text{ Pa}$ ($4\text{ bar}$). Calcule a vazão inicial de líquido filtrado ($Q$) em metros cúbicos por segundo ($\text{m}^3/\text{s}$) e em litros por segundo ($\text{L/s}$), explicando por que a vazão cai continuamente conforme a filtração prossegue em pressão constante.",
            [
                r"A vazão inicial é $Q = 4{,}0 \times 10^{-4}\text{ m}^3/\text{s}$, equivalente a 0,40 litros por segundo; a vazão decresce progressivamente porque a deposição de novos sólidos na superfície aumenta a espessura da torta (L), elevando a resistência hidráulica ao escoamento.",
                "A vazão inicial é de 10 metros cúbicos por segundo e permanece perpétua independente do acúmulo de sólidos.",
                "A vazão inicial é zero porque líquidos viscosos são impedidos pelas leis da termodinâmica de atravessar filtros.",
                "A vazão inicial é de 0,001 L/s e duplica de velocidade a cada minuto devido à sucção magnética dos poros.",
                "A pressão aplicada de 4 bar destrói a viscosidade da água transformando a solução em vapor quente instantâneo."
            ],
            "A",
            r"Dedução e cálculo da vazão volumétrica pela equação de Darcy: Substituindo os parâmetros do filtro-prensa diretamente na Lei de Darcy: $Q = \frac{(1{,}0 \times 10^{-11}\text{ m}^2) \times (2{,}0\text{ m}^2) \times (4{,}0 \times 10^5\text{ Pa})}{(1{,}0 \times 10^{-3}\text{ Pa}\cdot\text{s}) \times (0{,}02\text{ m})}$. Multiplicando o numerador: $Numerador = 1{,}0 \times 10^{-11} \times 2{,}0 \times 4{,}0 \times 10^5 = 8{,}0 \times 10^{-6}\text{ m}^4\cdot\text{N}$. Multiplicando o denominador: $Denominador = 1{,}0 \times 10^{-3} \times 2{,}0 \times 10^{-2} = 2{,}0 \times 10^{-5}\text{ Pa}\cdot\text{s}\cdot\text{m}$. Dividindo os termos: $Q = \frac{8{,}0 \times 10^{-6}}{2{,}0 \times 10^{-5}} = 4{,}0 \times 10^{-1} \times 10^{-3} = 4{,}0 \times 10^{-4}\text{ m}^3/\text{s}$. Convertendo para litros por segundo ($1\text{ m}^3 = 1.000\text{ L}$): $Q = 4{,}0 \times 10^{-4} \times 1.000 = 0{,}40\text{ L/s}$.",
            r"Dinâmica de entupimento e acúmulo de resistência na torta de filtração: Conforme o processo de filtração avança em regime de diferencial de pressão constante ($\Delta P = \text{constante}$), mais partículas sólidas são retidas mecanicamente sobre a face do meio filtrante. A espessura do bolo retido ($L$) cresce em função direta do volume acumulado de filtrado: $L(t) = L_0 + \alpha \cdot V(t)$. Como a vazão $Q$ é estritamente inversamente proporcional à espessura total do leito ($Q \propto 1/L$), o acúmulo contínuo de material sólido expande a resistência friccional ao escoamento hidrodinâmico nos microcanais da torta. Isso provoca uma queda exponencial na vazão de líquido por unidade de tempo, exigindo que os ciclos industriais sejam periodicamente interrompidos para descarte do bolo de torta e lavagem dos tecidos filtrantes."
        ),
        (
            r"A Lei de Stokes formula a velocidade terminal de sedimentação gravitacional ($v_t$) de uma partícula esférica em regime laminar no seio de um fluido em repouso: $v_t = \frac{2 \cdot r^2 \cdot (\rho_p - \rho_f) \cdot g}{9 \cdot \mu}$, onde $r$ é o raio da partícula ($\text{m}$), $\rho_p$ é a densidade da partícula ($\text{kg/m}^3$), $\rho_f$ é a densidade do fluido ($\text{kg/m}^3$), $g$ é a aceleração da gravidade ($9{,}8\text{ m/s}^2$) e $\mu$ é a viscosidade dinâmica do fluido ($\text{Pa}\cdot\text{s}$). Em um tanque de decantação de uma ETA com água pura ($\rho_f = 1.000\text{ kg/m}^3$, $\mu = 1{,}0 \times 10^{-3}\text{ Pa}\cdot\text{s}$): no Cenário A, uma micropartícula isolada de argila coloidal possui raio $r_1 = 1{,}0 \times 10^{-6}\text{ m}$ ($1{,}0\,\mu\text{m}$) e densidade $\rho_p = 2.600\text{ kg/m}^3$. No Cenário B, após a adição de sulfato de alumínio e floculação, essa partícula aglomera-se em um floco hidratado com raio $r_2 = 1{,}0 \times 10^{-4}\text{ m}$ ($100\,\mu\text{m}$) e densidade efetiva $\rho_{p2} = 1.050\text{ kg/m}^3$. Calcule as velocidades de sedimentação $v_{t1}$ e $v_{t2}$ em metros por segundo ($\text{m/s}$) e determine o tempo necessário para descer $2{,}0\text{ metros}$ de lâmina de água em cada cenário, comprovando quantitativamente a necessidade imperiosa da floculação em estações de tratamento.",
            [
                r"A partícula isolada cai a $v_{t1} \approx 3{,}48 \times 10^{-6}\text{ m/s}$ levando cerca de 160 horas (quase 7 dias) para decantar 2 metros; o floco coagulado desce a $v_{t2} \approx 1{,}09 \times 10^{-3}\text{ m/s}$ decantando os mesmos 2 metros em apenas 30 minutos (uma aceleração de mais de 300 vezes).",
                "A partícula de argila afunda instantaneamente em um milissegundo tornando a adição de coagulante desnecessária.",
                "O floco coagulado flutua para fora do tanque porque densidades acima de 1.000 kg/m³ não sofrem gravidade.",
                "A velocidade de sedimentação calculada para ambos os casos é idêntica a zero de acordo com a conservação de Lavoisier.",
                "A partícula isolada atinge a velocidade da luz no fundo do tanque quebrando a parede de concreto da ETA."
            ],
            "A",
            r"Cálculo da velocidade terminal e tempo de queda da micropartícula isolada (Cenário A): Substituindo os valores na equação de Stokes: Raio: $r_1 = 1{,}0 \times 10^{-6}\text{ m} \implies r_1^2 = 1{,}0 \times 10^{-12}\text{ m}^2$; diferença de densidade: $\Delta \rho_1 = 2.600 - 1.000 = 1.600\text{ kg/m}^3$. $v_{t1} = \frac{2 \times (1{,}0 \times 10^{-12}) \times (1.600) \times (9{,}8)}{9 \times (1{,}0 \times 10^{-3})} = \frac{3{,}136 \times 10^{-8}}{9{,}0 \times 10^{-3}} \approx 3{,}484 \times 10^{-6}\text{ m/s}$. Para percorrer a profundidade de $H = 2{,}0\text{ m}$: $t_1 = \frac{H}{v_{t1}} = \frac{2{,}0}{3{,}484 \times 10^{-6}} \approx 574.052\text{ segundos} \approx 159{,}5\text{ horas} \approx 6{,}6\text{ dias}$. Seria absolutamente inviável manter tanques de água parados por uma semana inteira para clarificar um único lote.",
            r"Cálculo do floco formado por coagulação (Cenário B) e comprovação da engenharia sanitária: No floco: $r_2 = 1{,}0 \times 10^{-4}\text{ m} \implies r_2^2 = 1{,}0 \times 10^{-8}\text{ m}^2$; diferença de densidade: $\Delta \rho_2 = 1.050 - 1.000 = 50\text{ kg/m}^3$. $v_{t2} = \frac{2 \times (1{,}0 \times 10^{-8}) \times (50) \times (9{,}8)}{9 \times (1{,}0 \times 10^{-3})} = \frac{9{,}8 \times 10^{-6}}{9{,}0 \times 10^{-3}} \approx 1{,}089 \times 10^{-3}\text{ m/s} \approx 1{,}09\text{ mm/s}$. Calculando o tempo de sedimentação para os mesmos $2{,}0\text{ metros}$: $t_2 = \frac{2{,}0}{1{,}089 \times 10^{-3}} \approx 1.836\text{ segundos} \approx 30{,}6\text{ minutos}$. Embora o floco tenha menor diferença de densidade ($\Delta \rho$), seu raio foi multiplicado por cem ($r \times 100$). Como a velocidade depende do *quadrado do raio* ($r^2$, ganho de $10.000$ vezes), o tempo de decantação despenca de 7 dias para apenas meia hora, comprovando por que a coagulação química viabiliza o abastecimento contínuo de milhões de habitantes nas cidades."
        ),
        (
            r"Em análises hematológicas e biotecnologia molecular, a força exercida sobre partículas microscópicas em uma centrífuga de laboratório é expressa pelo Fator RCF (Relative Centrifugal Force, medido em 'número de g'): $\text{RCF} = 1{,}118 \times 10^{-5} \cdot r \cdot N^2$, onde $r$ é o raio do rotor da centrífuga em centímetros ($\text{cm}$) e $N$ é a frequência de rotação em rotações por minuto ($\text{RPM}$). Um biomédico posiciona tubos de ensaio contendo sangue total em uma centrífuga clínica com raio de rotor $r = 15{,}0\text{ cm}$ operando a $N = 3.000\text{ RPM}$. Calcule o valor numérico da força centrífuga relativa ($\text{RCF}$) gerada no fundo dos tubos e deduza a equação da velocidade de sedimentação forçada de Stokes em campo centrífugo substituindo a gravidade $g$ pela aceleração centrífuga $a_c = \omega^2 \cdot R$, justificando por que hemácias e leucócitos separam-se nitidamente do plasma líquido em apenas 5 minutos.",
            [
                r"O valor de RCF gerado é de aproximadamente 1.509 g (força mais de 1.500 vezes superior à gravidade terrestre); a velocidade de decantação cresce linearmente com a aceleração centrífuga ac, multiplicando a taxa de sedimentação e permitindo o fracionamento celular completo em minutos.",
                "O valor de RCF é de apenas 0,1 g tornando a rotação da centrífuga mais lenta que a gravidade natural do chão.",
                "O valor de RCF calculado é infinito destruindo as paredes celulares de todo o sangue por fissão atômica.",
                "A centrífuga não gera força centrífuga gerando exclusivamente vácuo gravitacional de atração lunar.",
                "O Fator RCF mede a temperatura da amostra que sobe para mais de mil graus Celsius esterilizando o plasma."
            ],
            "A",
            r"Cálculo analítico do Fator RCF da centrífuga clínica: Aplicando a fórmula padronizada de aceleração centrífuga relativa: $\text{RCF} = 1{,}118 \times 10^{-5} \times r \times N^2$. Substituindo $r = 15{,}0\text{ cm}$ e $N = 3.000\text{ RPM}$: $N^2 = (3.000)^2 = 9{,}0 \times 10^6\text{ RPM}^2$. Multiplicando os termos: $\text{RCF} = (1{,}118 \times 10^{-5}) \times (15{,}0) \times (9{,}0 \times 10^6) = 1{,}118 \times 135 \times 10 = 1{,}118 \times 1.350 \approx 1.509{,}3 \approx 1.509 \times g$. No fundo do tubo de ensaio, os elementos do sangue experimentam uma aceleração centrífuga correspondente a mais de $1.500$ vezes o peso de sua massa sob a gravidade normal da Terra.",
            r"Modificação da equação de Stokes e separação acelerada: Pela dinâmica dos fluidos, a velocidade terminal em centrifugação substitui $g$ por $a_c = \omega^2 \cdot r$, tornando-se: $v_{\text{centrífuga}} = \frac{2 \cdot r_p^2 \cdot (\rho_{\text{célula}} - \rho_{\text{plasma}}) \cdot \omega^2 r}{9 \cdot \mu}$. Como a aceleração efetiva saltou de $9{,}8\text{ m/s}^2$ para $1.509 \times 9{,}8 \approx 14.788\text{ m/s}^2$, a velocidade de descida de cada glóbulo vermelho cresce por esse mesmo fator de mais de $1.500$ vezes. O que levaria dias em decantação gravimétrica estacionária completa-se com perfeição nanométrica em apenas $3\text{ a } 5\text{ minutos}$, separando as hemácias mais densas ($\sim 1.090\text{ kg/m}^3$) no fundo, os leucócitos e plaquetas na camada intermediária (*buffy coat*) e o plasma aquoso límpido ($\sim 1.025\text{ kg/m}^3$) como sobrenadante límpido."
        ),
        (
            r"A Lei de Raoult e a volatilidade relativa ($\alpha$) fundamentam o equilíbrio líquido-vapor em colunas de destilação fracionada. Para uma mistura binária ideal de dois líquidos voláteis $A$ (benzeno, com pressão de vapor puro $P_A^\circ = 100\text{ kPa}$ a $80^\circ\text{C}$) e $B$ (tolueno, com pressão de vapor puro $P_B^\circ = 40\text{ kPa}$ a $80^\circ\text{C}$): a mistura líquida no balão contém fração molar $x_A = 0{,}40$ e $x_B = 0{,}60$. Calcule a pressão de vapor parcial de cada componente no equilíbrio ($P_A$ e $P_B$), a pressão total de vapor da mistura ($P_{\text{total}}$), a fração molar do composto mais volátil na fase de vapor ($y_A$) que sobe pela coluna e a Volatilidade Relativa ($\alpha_{AB}$), explicando por que a fase de vapor é enriquecida no componente mais volátil a cada prato da coluna.",
            [
                r"As pressões parciais são $P_A = 40\text{ kPa}$ e $P_B = 24\text{ kPa}$, gerando pressão total de $P_{\text{total}} = 64\text{ kPa}$; a fração molar na fase gasosa é $y_A = 0{,}625$ (62,5% de benzeno contra 40% no líquido original), e a volatilidade relativa é $\alpha_{AB} = 2{,}5$, comprovando o enriquecimento sucessivo do vapor no componente de menor ponto de ebulição.",
                "As pressões parciais são nulas porque líquidos ideais não possuem pressão de vapor mensurável.",
                "A fração molar no vapor é yA = 0,10 demonstrando que o composto menos volátil sobe mais rápido.",
                "A pressão total é de 1.000 kPa gerando explosão imediata da coluna de vidro por expansão molar.",
                "A volatilidade relativa calculada é de zero inviabilizando qualquer processo de destilação binária."
            ],
            "A",
            r"Cálculo das pressões parciais e pressão total pela Lei de Raoult: Pela Lei de Raoult: $P_i = x_i \cdot P_i^\circ$. Para o benzeno ($A$): $P_A = 0{,}40 \times 100\text{ kPa} = 40{,}0\text{ kPa}$. Para o tolueno ($B$): $P_B = 0{,}60 \times 40\text{ kPa} = 24{,}0\text{ kPa}$. Pela Lei de Dalton das pressões parciais, a pressão de vapor total da mistura gasosa em equilíbrio com o líquido é: $P_{\text{total}} = P_A + P_B = 40{,}0 + 24{,}0 = 64{,}0\text{ kPa}$.",
            r"Determinação da composição da fase vapor e volatilidade relativa ($\alpha$): A fração molar de cada gás na fase de vapor é dada pela razão da pressão parcial pela pressão total: $y_A = \frac{P_A}{P_{\text{total}}} = \frac{40{,}0\text{ kPa}}{64{,}0\text{ kPa}} = 0{,}625$ ($62{,}5\%$). A volatilidade relativa entre os dois componentes é calculada por: $\alpha_{AB} = \frac{P_A^\circ}{P_B^\circ} = \frac{100\text{ kPa}}{40\text{ kPa}} = 2{,}50$. Como $\alpha_{AB} > 1{,}0$, o vapor nascente é significativamente mais rico no componente mais volátil ($A$) do que a mistura líquida da qual ele se originou ($y_A = 0{,}625 > x_A = 0{,}40$). Ao condensar esse vapor no primeiro prato da coluna de fracionamento e evaporá-lo novamente, o novo vapor atingirá $y_{A2} > 0{,}80$, e no prato seguinte $y_{A3} > 0{,}95$, permitindo a purificação fracionada progressiva de hidrocarbonetos e solventes industriais com alto grau de pureza."
        ),
        (
            r"A Equação de Fenske permite calcular o número mínimo de estágios teóricos de separação ($N_{\text{mín}}$) em uma coluna de destilação fracionada operando sob refluxo total: $N_{\text{mín}} = \frac{\ln\left[ \left( \frac{x_{D,A}}{x_{D,B}} \right) \cdot \left( \frac{x_{B,B}}{x_{B,A}} \right) \right]}{\ln(\alpha_{\text{médio}})}$, onde $x_{D}$ representa as frações no destilado do topo, $x_{B}$ representa as frações no resíduo do fundo e $\alpha_{\text{médio}}$ é a volatilidade relativa média. Deseja-se separar uma mistura binária de dois hidrocarbonetos com volatilidade relativa média constante de $\alpha_{\text{médio}} = 2{,}0$. A especificação de engenharia exige obter no topo um destilado com $99\%$ do componente $A$ ($x_{D,A} = 0{,}99$; $x_{D,B} = 0{,}01$) e no fundo um resíduo contendo $99\%$ do componente $B$ ($x_{B,B} = 0{,}99$; $x_{B,A} = 0{,}01$). Calcule o valor exato do número mínimo de estágios teóricos de pratos ($N_{\text{mín}}$) arredondado para o número inteiro imediatamente superior (adotando $\ln(99) \approx 4{,}595$ e $\ln(2{,}0) \approx 0{,}693$), explicando a importância do refluxo na engenharia de torres de destilação.",
            [
                r"O número mínimo de estágios teóricos calculado é de exatamente 14 pratos ideais; o refluxo líquido que desce pela torre entra em íntimo contracorrente com os vapores ascendentes, garantindo trocas contínuas de massa e energia térmica indispensáveis para alcançar 99% de pureza.",
                "São necessários zero pratos porque hidrocarbonetos puros separam-se espontaneamente sem gasto de energia.",
                "São necessários mais de dez mil pratos tornando a destilação de hidrocarbonetos inviável no planeta Terra.",
                "O número de pratos é de exatamente 1 prato independente da pureza exigida no projeto industrial.",
                "A equação de Fenske proíbe a operação de colunas de destilação com hidrocarbonetos inflamáveis."
            ],
            "A",
            r"Cálculo algébrico do número mínimo de pratos pela Equação de Fenske: A razão de separação entre o topo e a base é expressa pelo termo logarítmico: $\text{Razão} = \left( \frac{x_{D,A}}{x_{D,B}} \right) \times \left( \frac{x_{B,B}}{x_{B,A}} \right) = \left( \frac{0{,}99}{0{,}01} \right) \times \left( \frac{0{,}99}{0{,}01} \right) = (99) \times (99) = 99^2 \approx 9.801$. Aplicando o logaritmo neperiano: $\ln(\text{Razão}) = \ln(99^2) = 2 \cdot \ln(99) = 2 \times 4{,}5951 \approx 9{,}1902$. Calculando o denominador: $\ln(\alpha_{\text{médio}}) = \ln(2{,}0) \approx 0{,}69315$. Dividindo os termos: $N_{\text{mín}} = \frac{9{,}1902}{0{,}69315} \approx 13{,}259$. Arredondando para o número inteiro superior de pratos físicos teóricos: $N_{\text{mín}} = 14\text{ estágios teóricos}$.",
            r"O papel fundamental do refluxo na transferência de massa interfacial: A condição de refluxo total ocorre quando todo o vapor condensado no topo da torre retorna como líquido descendente para a coluna, sem retirada de produto. Esse retorno de líquido frio e concentrado em contracorrente mecânico com os vapores quentes ascendentes é o que viabiliza a destilação contínua: em cada um dos 14 pratos, o líquido rouba calor do vapor, condensando as frações mais pesadas e forçando as frações mais voláteis a vaporizarem. Sem o refluxo, uma coluna seria apenas um duto de escape aberto incapaz de fracionar misturas complexas com $99\%$ de pureza analítica."
        ),
        (
            r"No balanço de massa e rendimento da produção industrial de sal marinho em uma salina litorânea de grande porte: a água do mar captada contém salinidade média de $35{,}0\text{ g de sais dissolvidos por litro}$ ($35\text{ kg/m}^3$), dos quais $28{,}0\text{ g/L}$ correspondem exclusivamente ao cloreto de sódio ($\text{NaCl}$, pureza comercial requerida de $95\%$). Para uma lagoa de evaporação rasa que recebe uma vazão de $10.000\text{ m}^3$ de água do mar por dia: sabendo que a densidade da água do mar é de aproximadamente $1.025\text{ kg/m}^3$ e que a evaporação solar remove $90\%$ de todo o volume hídrico até atingir a cristalização final, calcule a massa teórica de cloreto de sódio puro dissolvida no volume diário captado (em toneladas métricas) e determine a massa de água líquida que deve evaporar por dia para o ar ambiente.",
            [
                r"O volume diário de 10.000 m³ contém 280 toneladas de cloreto de sódio puro; a massa de água que deve evaporar para a atmosfera é de aproximadamente 9.000 m³ (cerca de 9.225 toneladas de vapor d'água desprendidas por dia).",
                "O volume diário contém apenas 1 quilo de sal e a água não precisa evaporar para cristalizar.",
                "São geradas 10.000 toneladas de sal puro e zero vapor d'água de acordo com a conservação de massas.",
                "A salinidade da água do mar é de 100% transformando o oceano em um bloco de sal seco em repouso.",
                "A evaporação solar nas salinas aniquila os átomos de cloro violando o princípio universal de Lavoisier."
            ],
            "A",
            r"Balanço de massa da extração de cloreto de sódio: O volume diário captado nas lagoas de decantação e concentração primária é $V = 10.000\text{ m}^3 = 1{,}0 \times 10^7\text{ litros}$. A concentração de cloreto de sódio dissolvido é $C_{\text{NaCl}} = 28{,}0\text{ g/L} = 0{,}028\text{ kg/L} = 28{,}0\text{ kg/m}^3$. A massa total de $\text{NaCl}$ puro veiculada pela água do mar é: $m_{\text{NaCl}} = V \cdot C_{\text{NaCl}} = 10.000\text{ m}^3 \times 28{,}0\text{ kg/m}^3 = 280.000\text{ kg} = 280\text{ toneladas métricas de sal puro por dia}$.",
            r"Cálculo volumétrico e ponderal da evaporação solar hídrica: O volume total de água do mar captado possui massa de: $M_{\text{total}} = V \cdot \rho_{\text{mar}} = 10.000\text{ m}^3 \times 1.025\text{ kg/m}^3 = 10.250.000\text{ kg} = 10.250\text{ toneladas}$. Para provocar a hipersaturação e a precipitação massiva dos cristais cúbicos brancos de halita no fundo dos cristalizadores, cerca de $90\%$ do volume da água deve ser evaporado continuamente pelo calor solar e pela ação de ventos secos: $V_{\text{evaporado}} = 10.000\text{ m}^3 \times 0{,}90 = 9.000\text{ m}^3\text{ de água}$. Considerando a densidade da fração aquosa pura, isso corresponde à liberação diária de cerca de $9.000\text{ toneladas de vapor d'água}$ para a atmosfera, demonstrando a gigantesca escala termodinâmica solar que sustenta as salinas da Costa Branca do Rio Grande do Norte."
        ),
        (
            r"No refino industrial do petróleo por destilação fracionada contínua, uma torre processa $100.000\text{ barris de petróleo cru por dia}$ (adotando $1\text{ barril} \approx 159\text{ litros}$ e densidade média do óleo cru de $\rho = 0{,}850\text{ kg/L}$). A alimentação diária corresponde a uma massa total de aproximadamente $13.515\text{ toneladas}$. A análise cromatográfica de fracionamento térmico fornece os seguintes rendimentos em massa percentuais das frações coletadas nos pratos da torre: GLP (Gás liquefeito): $3\%$; Gasolina: $22\%$; Querosene de aviação: $10\%$; Óleo Diesel: $35\%$; Óleos Lubrificantes pesados: $18\%$; Resíduo de fundo (asfalto/piche): $12\%$. Calcule a massa diária produzida (em toneladas métricas) de Gasolina automotiva e de Óleo Diesel combustível, e confirme se a soma total das massas das seis frações satisfaz rigorosamente a Lei da Conservação da Massa de Lavoisier.",
            [
                r"A refinaria produz diariamente 2.973,3 toneladas de gasolina e 4.730,25 toneladas de óleo diesel; a soma das frações resulta exatamente em 100% (13.515 toneladas), comprovando a conservação integral da matéria na operação física de separação.",
                "A refinaria produz 100 toneladas de gasolina e 10 toneladas de diesel perdendo 90% da matéria em calor.",
                "A produção de diesel é de zero toneladas porque o diesel só pode ser sintetizado por reações nucleares.",
                "A soma das frações atinge 200% demonstrando que a destilação fracionada cria matéria nova espontaneamente.",
                "O resíduo de asfalto aniquila o peso das frações mais leves violando a termodinâmica de Lavoisier."
            ],
            "A",
            r"Cálculo das massas das frações refinadas de combustíveis: Massa total de petróleo cru processada na torre por dia: $M_{\text{total}} = 13.515\text{ toneladas}$. 1) Produção de Gasolina automotiva ($22\%$ da carga total): $M_{\text{gasolina}} = 13.515\text{ t} \times 0{,}22 = 2.973{,}3\text{ toneladas por dia}$. 2) Produção de Óleo Diesel ($35\%$ da carga total): $M_{\text{diesel}} = 13.515\text{ t} \times 0{,}35 = 4.730{,}25\text{ toneladas por dia}$.",
            r"Comprovação do balanço global de conservação de massa: Calculando as frações remanescentes: GLP ($3\%$): $13.515 \times 0{,}03 = 405{,}45\text{ t}$; Querosene ($10\%$): $13.515 \times 0{,}10 = 1.351{,}5\text{ t}$; Lubrificantes ($18\%$): $13.515 \times 0{,}18 = 2.432{,}7\text{ t}$; Resíduo asfáltico ($12\%$): $13.515 \times 0{,}12 = 1.621{,}8\text{ t}$. Somando todas as massas fracionadas efluentes: $\sum M = 405{,}45 + 2.973{,}30 + 1.351{,}50 + 4.730{,}25 + 2.432{,}70 + 1.621{,}80 = 13.515{,}0\text{ toneladas}$. Como a massa dos efluentes coletados iguala-se à massa do óleo bruto alimentado na base da torre, o princípio de Lavoisier para processos físicos unitários é verificado com absoluta exatidão estequiométrica."
        ),
        (
            r"A termodinâmica da 'Osmose Reversa' é governada pela equação de van 't Hoff para a Pressão Osmótica teórica ($\Pi$): $\Pi = M \cdot R \cdot T \cdot i$, onde $M$ é a molaridade total de soluto ($\text{mol/L}$), $R = 0{,}082\text{ atm}\cdot\text{L}/(\text{mol}\cdot\text{K})$, $T$ é a temperatura absoluta ($298\text{ K}$, correspondente a $25^\circ\text{C}$) e $i$ é o fator de van 't Hoff. Considere a água do mar como uma solução de $\text{NaCl}$ com concentração molar de $M = 0{,}55\text{ mol/L}$ e dissociação total dos íons ($\text{Na}^+$ e $\text{Cl}^- \implies i = 2{,}0$). Calcule a pressão osmótica teórica ($\Pi$) da água do mar em atmosferas ($\text{atm}$) e em bar ($1\text{ atm} \approx 1{,}013\text{ bar}$), e determine a pressão hidráulica mínima ($P_{\text{bomba}}$) que as bombas de alta pressão da usina dessalinizadora devem aplicar sobre a membrana semipermeável para inverter o fluxo natural de água e produzir água doce potável.",
            [
                r"A pressão osmótica da água do mar é de aproximadamente 26,88 atm (cerca de 27,2 bar); a bomba de alta pressão deve aplicar uma pressão hidráulica estritamente superior a 27,2 bar (usualmente entre 55 e 70 bar na prática industrial) para superar a resistência osmótica e forçar a água através da membrana.",
                "A pressão osmótica é de zero atm e a osmose reversa opera sem consumo de nenhuma energia mecânica.",
                "A pressão calculada é de 1.000 atm exigindo reatores nucleares blindados para dessalinizar a água.",
                "A pressão da bomba deve ser negativa gerando vácuo absoluto de sucção em tubos capilares.",
                "A pressão osmótica independe da temperatura absoluta de acordo com o princípio de Lavoisier."
            ],
            "A",
            r"Dedução e cálculo analítico da Pressão Osmótica ($\Pi$): Pela clássica relação de van 't Hoff para soluções eletrolíticas diluídas: $\Pi = i \cdot M \cdot R \cdot T$. Substituindo os parâmetros oceânicos: $i = 2{,}0$; $M = 0{,}55\text{ mol/L}$; $R = 0{,}08206\text{ atm}\cdot\text{L}/(\text{mol}\cdot\text{K})$; e $T = 25 + 273{,}15 = 298{,}15\text{ K}$. Multiplicando: $\Pi = (2{,}0) \times (0{,}55) \times (0{,}08206) \times (298{,}15) = 1{,}10 \times 24{,}466 \approx 26{,}91\text{ atm} \approx 26{,}9\text{ atm}$. Convertendo para bar: $\Pi = 26{,}91\text{ atm} \times 1{,}01325\text{ bar/atm} \approx 27{,}27\text{ bar} \approx 27{,}3\text{ bar}$.",
            r"Condição termodinâmica de reversão de fluxo e operação industrial: A osmose natural é um processo espontâneo em que o solvente puro difunde-se através da membrana semipermeável em direção à fase salina mais concentrada para diluir os íons. Para forçar o movimento anti-natural — expulsando as moléculas de água pura para fora da solução salina contra o gradiente de potencial químico ($\Delta \mu_{\text{água}} < 0$) —, a pressão mecânica externa aplicada pelas bombas sobre a água do mar ($P_{\text{hid}}$) deve superar inexoravelmente a barreira da pressão osmótica intrínseca: $P_{\text{hid}} > \Pi$ ($P_{\text{hid}} > 27{,}3\text{ bar}$). Na prática de engenharia de dessalinização de água marinha, opera-se com pressões de $55\text{ a } 75\text{ bar}$ ($55\text{ a } 75\text{ atmosferas}$), garantindo fluxo transmembrana vigoroso de água desmineralizada pura e rejeitando uma salmoura concentrada de descarte."
        ),
        (
            r"Em uma Estação de Tratamento de Esgoto (ETE) operando por lodos ativados: um decantador secundário circular possui diâmetro $D = 20\text{ metros}$ (área superficial $A = \frac{\pi \cdot D^2}{4} \approx 314{,}16\text{ m}^2$) e recebe uma vazão afluente contínua de esgoto tratado de $Q = 7.540\text{ m}^3/\text{dia}$ contendo concentração de sólidos suspensos de $3{,}0\text{ g/L}$ ($3\text{ kg/m}^3$). A Taxa de Aplicação Superficial ($TAS$) é definida por $TAS = \frac{Q}{A}$ (expressa em $\text{m}^3/(\text{m}^2\cdot\text{dia})$). Calcule o valor da $TAS$ no decantador e verifique se a velocidade ascensional da água é inferior à velocidade terminal de sedimentação dos flocos biológicos ($v_t \approx 1{,}20\text{ m/h}$), garantindo que os flocos não sejam carreados pelo vertedouro superficial e permitindo o descarte límpido do efluente.",
            [
                r"A Taxa de Aplicação Superficial é de 24,0 m³/(m²·dia), que equivale a uma velocidade ascensional de exatamente 1,00 m/h; como 1,00 m/h é estritamente menor que a velocidade de sedimentação dos flocos (1,20 m/h), todos os flocos de biomassa decantam com sucesso no fundo e o efluente é clarificado com perfeição.",
                "A Taxa de Aplicação calculada é de zero m³/(m²·dia) indicando que a água do decantador permanece congelada.",
                "A velocidade ascensional é de 100 m/h gerando um gêiser que espirra todo o lodo para fora do decantador.",
                "A TAS é de 500 m³/(m²·dia) violando a legislação ambiental do Conselho Nacional do Meio Ambiente.",
                "A área superficial do tanque não afeta a decantação sendo regida unicamente pela cor do concreto armado."
            ],
            "A",
            r"Cálculo da Taxa de Aplicação Superficial (TAS): A área superficial de espelho d'água do decantador circular de raio $R = 10\text{ m}$ é: $A = \pi \cdot R^2 = \pi \times (10\text{ m})^2 \approx 314{,}159\text{ m}^2$. A vazão volumétrica afluente é $Q = 7.540\text{ m}^3/\text{dia}$. A taxa hidráulica de carregamento superficial é calculada por: $TAS = \frac{Q}{A} = \frac{7.540\text{ m}^3/\text{dia}}{314{,}16\text{ m}^2} \approx 24{,}0\text{ m}^3/(\text{m}^2\cdot\text{dia}) = 24{,}0\text{ m/dia}$.",
            r"Conversão horária e critério hidrodinâmico de decantação: A Taxa de Aplicação Superficial ($TAS$) representa fisicamente a velocidade média ascendente da corrente líquida de água clarificada que sobe em direção às calhas vertedoras perimétricas. Convertendo a velocidade ascensional de dias para horas ($1\text{ dia} = 24\text{ horas}$): $v_{\text{asc}} = \frac{24{,}0\text{ m/dia}}{24\text{ h/dia}} = 1{,}00\text{ m/h}$. Pelo critério estrito de sedimentação em tanques contínuos de Hazen: para que uma partícula sólida sedimente no fundo e não escape pelo vertedouro, sua velocidade vertical descendente de decantação gravitacional ($v_t$) deve superar a velocidade vertical ascendente de arraste do fluxo de água ($v_{\text{asc}}$). Como $v_t = 1{,}20\text{ m/h} > v_{\text{asc}} = 1{,}00\text{ m/h}$, a gravidade vence o fluxo ascensional: os flocos biológicos descem com velocidade relativa líquida de $0{,}20\text{ m/h}$ em direção ao fundo cônico, de onde são raspados e recirculados, deixando a lâmina superficial 100% clarificada."
        ),
        (
            r"No processo de extração e refino de óleos vegetais comestíveis (como óleo de soja) a partir de grãos moídos: utiliza-se a extração por solvente com hexano líquido ($\text{C}_6\text{H}_{14}$, solvente orgânico volátil apolar com ponto de ebulição de $69^\circ\text{C}$), que dissolve todos os triglicerídeos do farelo. A mistura resultante de óleo de soja e hexano — denominada industrialmente de 'miscela' — contém cerca de $25\%$ de óleo vegetal e $75\%$ de hexano em massa. Sabendo que o óleo de soja puro é composto por triglicerídeos pesados não voláteis (com ponto de decomposição acima de $250^\circ\text{C}$ sem entrar em ebulição), qual trem de operações de separação térmica consecutivas a indústria de alimentos emprega para recuperar $100\%$ do hexano e garantir que o óleo comestível final atenda aos padrões sanitários da ANVISA?",
            [
                r"Destilação simples e evaporação a vácuo em múltiplos estágios seguida por desolventização e 'stripping' com arraste a vapor direto em contracorrente sob alto vácuo, evaporando todo o hexano volátil e condensando-o para reutilização perpétua no processo, deixando o óleo desprovido de qualquer resíduo tóxico de solvente.",
                "Filtração comum em papel toalha grosso que retém o óleo de soja sólido deixando o hexano vazar no esgoto.",
                "Decantação lenta em lagoas abertas deixando a miscela exposta ao vento por vinte anos consecutivos.",
                "Imantação magnética por ímãs industriais que atraem as moléculas de hexano pelo seu polo norte magnético.",
                "Queima completa de todo o farelo de soja em fornalhas a lenha transformando a gordura em carvão vegetal."
            ],
            "A",
            r"A físico-química da miscela e a destilação de primeiro estágio: A miscela é uma solução homogênea límpida formada por triglicerídeos apolares de cadeia longa totalmente solubilizados em n-hexano. Devido à imensa discrepância de volatilidade entre o hexano ($\text{P.E.} = 68{,}7^\circ\text{C}$) e o óleo de soja ($\text{não volátil}$, decompondo-se acima de $250^\circ\text{C}$), a mistura é submetida inicialmente a evaporadores de película descendente aquecidos a vapor: cerca de $90\%$ do hexano evapora suavemente a temperaturas moderadas ($70-85^\circ\text{C}$) e seus vapores são direcionados a condensadores industriais de casco e tubo resfriados com água de torre, sendo recuperados líquidos em tanques de recirculação.",
            r"Desolventização final por 'stripping' a vácuo: A fração remanescente do óleo ainda retém entre $5\%$ e $10\%$ de hexano fortemente aprisionado por forças dispersivas de London nas caudas hidrocarbônicas dos ácidos graxos. Para atingir os rigorosos limites de biossegurança de resíduos de solvente da ANVISA ($< 1\text{ mg/kg}$ ou $1\text{ ppm}$), o óleo entra em uma coluna vertical de recheio operando sob vácuo severo ($\sim 50\text{ mmHg}$): injeta-se vapor d'água superaquecido diretamente na base da coluna em contracorrente (*steam stripping*). O vapor de água reduz a pressão parcial do hexano e o arrasta para o topo da coluna. A mistura efluente de vapor d'água e hexano condensa-se e separa-se espontaneamente por decantação líquida em um funil de separação contínuo (separador de fases hexano-água imiscíveis), devolvendo $100\%$ do hexano ao ciclo e entregando um óleo bruto comestível seguro e cristalino."
        ),
        (
            r"Na mineração e metalurgia extrativa do ouro ($\text{Au}$), o minério pulverizado é submetido ao clássico processo hidrometalúrgico de lixiviação com cianeto alcalino aerado (Processo de MacArthur-Forrest): $4\,\text{Au}(s) + 8\,\text{NaCN}(aq) + \text{O}_2(g) + 2\,\text{H}_2\text{O}(l) \longrightarrow 4\,\text{Na}[\text{Au(CN)}_2](aq) + 4\,\text{NaOH}(aq)$. A polpa lixiviada é uma mistura heterogênea contendo uma fase sólida de lama residual de quartzo e argila ('estéril') suspensa em uma fase aquosa líquida contendo o complexo solúvel de ouro di-cianoaurato $[\text{Au(CN)}_2]^-$. Quais duas tecnologias consolidadas de separação sólido-líquido e concentração são empregadas mundialmente para recuperar o complexo de ouro solúvel da polpa estéril?",
            [
                r"Espessamento e filtração em filtros de tambor rotativo a vácuo com lavagem contracorrente (Processo Merrill-Crowe) ou adsorção seletiva direta do complexo de ouro sobre grânulos de carvão ativado adicionados à polpa (Processo Carbon-in-Pulp, CIP), seguida por eluição térmica e eletrodeposição.",
                "Catação manual de cada átomo de ouro dissolvido através de pinças cirúrgicas microscópicas.",
                "Peneiração em peneiras domésticas de cozinha de plástico com furos de cinco milímetros.",
                "Ventilação acústica por buzinas de caminhão que evaporam o cianeto deixando barras de ouro secas.",
                "Congelamento da mina subterrânea com gelo comum transformando todo o minério em vapor d'água puro."
            ],
            "A",
            r"O processo Merrill-Crowe de separação física sólido-líquido: No método hidrometalúrgico tradicional, a polpa bruta passa por espessadores contínuos de gravidade auxiliados por polieletrólitos floculantes e, em seguida, por filtros rotativos de tambor a vácuo pré-revestidos com terra diatomácea. O líquido límpido contendo o complexo dourado dissolvido (solução 'prenhe') é aspirado através do tecido filtrante enquanto o estéril sólido é retido, lavado com água de recirculação e descartado como rejeito em barragens seladas. A solução clarificada sofre desoxigenação a vácuo e precipitação por adição de pó de zinco metálico fino ($\text{Zn}$).",
            r"A rota moderna Carbon-in-Pulp (CIP) de adsorção interfacial: Para contornar os elevados custos de filtração de lamas argilosas finas, desenvolveu-se o processo CIP: grânulos de carvão ativado de casca de coco com tamanho milimétrico calibrado ($1 \text{ a } 3\text{ mm}$) são adicionados diretamente dentro dos tanques de agitação da polpa. A colossal área superficial interna do carvão ativado ($\sim 1.000\text{ m}^2/\text{g}$) adsorve seletivamente os ânions $[\text{Au(CN)}_2]^-$ da fase aquosa. Em seguida, a polpa com carvão é vertida sobre peneiras metálicas vibratórias com malha de $0{,}8\text{ mm}$: a lama de rocha ultrafina ($< 0{,}074\text{ mm}$) atravessa a tela livremente e segue para neutralização, enquanto os grânulos grossos de carvão carregados de ouro ficam totalmente retidos na peneira. O ouro é então eluído do carvão com soda cáustica aquecida e recuperado como metal puro reluzente por eletrodeposição catódica."
        ),
        (
            r"No processamento de gás natural bruto fóssil extraído de reservatórios do Pré-Sal, o gás sai do poço contendo metano ($\text{CH}_4$), etano ($\text{C}_2\text{H}_6$), propano, butano, além de elevados teores de contaminantes ácidos corrosivos como o dióxido de carbono ($\text{CO}_2$) e o sulfeto de hidrogênio ($\text{H}_2\text{S}$). Para separar o $\text{CO}_2$ do metano combustível e evitar o congelamento do gás carbônico e o entupimento de dutos submarinos, qual rota integrada de separação química e física é empregada em plataformas FPSO?",
            [
                r"Absorção química reativa em colunas de recheio utilizando aminas líquidas aquosas (MEA ou MDEA) ou membranas poliméricas de permeação gasosa seletiva, seguida por desidratação em leitos de zeólitas moleculares e fracionamento criogênico dos hidrocarbonetos.",
                "Filtração em filtros de café de pano comum instalados na saída do duto de alta pressão da plataforma.",
                "Catação com pás mecânicas em alto-mar para recolher os blocos de gás metano sólido flutuantes.",
                "Destilação solar em bacias de plástico transparentes posicionadas no convés do navio petroleiro.",
                "Ventilação forçada com ventiladores de teto domésticos que sopram o gás carbônico de volta para o mar."
            ],
            "A",
            r"Absorção de gases ácidos por aminas e membranas de permeação: O gás natural bruto em alta pressão ($~60-80\text{ bar}$) entra na base de uma coluna de absorção em contracorrente com uma solução aquosa fria de alcanolaminas (como a metildietanolamina, MDEA). A amina alcalina reage quimicamente de forma reversível com o $\text{CO}_2$ e $\text{H}_2\text{S}$, absorvendo-os seletivamente na fase líquida rica. Em plataformas FPSO modernas com espaço restrito, utilizam-se módulos compactos de membranas de fibra oca polimérica: o $\text{CO}_2$ possui maior solubilidade e menor diâmetro cinético do que o metano, permeando preferencialmente através da parede da membrana e separando-se da corrente principal de gás hidrocarboneto.",
            r"Desidratação com zeólitas e fracionamento criogênico subsequente: O gás adoçado e livre de compostos ácidos ainda contém traços de vapor d'água. Ele atravessa leitos de desidratação preenchidos com peneiras moleculares (zeólitas sintéticas tipo $3\text{A}$ e $4\text{A}$), que adsorvem fisicamente as moléculas polares de água até níveis inferiores a $1\text{ ppm}$. Completamente seco, o gás é resfriado a temperaturas criogênicas extremas (abaixo de $-100^\circ\text{C}$) em caixas frias de trocadores de calor de placas de alumínio brasado: o etano, propano e butano condensam-se em líquidos e são separados em colunas de desmetanização e desetanização, entregando o metano gasoso puro para ser transportado por gasodutos submarinos para o continente."
        ),
        (
            r"Em química forense e exames antidoping no esporte olímpico, a identificação incontestável de esteroides anabolizantes sintéticos e metabólitos de drogas na urina de atletas exige o acoplamento 'hifenado' de um método de separação molecular de altíssima resolução com um método espectroscópico de identificação: a técnica de Cromatografia em Fase Gasosa acoplada à Espectrometria de Massas (GC-MS). Como essas duas técnicas complementares atuam em sequência física para isolar e comprovar a identidade de uma substância proibida presente em concentração de picogramas por mililitro?",
            [
                r"A cromatografia gasosa (GC) utiliza uma coluna capilar de dezenas de metros para separar fisicamente os componentes voláteis da urina com base em seus tempos de retenção específicos; ao saírem isolados da coluna, as moléculas entram no espectrômetro de massas (MS), onde são ionizadas e fragmentadas por impacto de elétrons, gerando um espectro de fragmentação de massas único que funciona como uma 'impressão digital' química inequívoca da substância.",
                "A cromatografia gasosa queima a urina em uma chama aberta e o espectrômetro mede a cor da fumaça visualmente.",
                "O teste de doping é realizado congelando a amostra e pesando o gelo em uma balança de mola comum.",
                "A urina é passada por uma peneira de pedreiro que retém os comprimidos inteiros de esteroides anabolizantes.",
                "O método GC-MS foi substituído por um teste de repolho roxo que vira azul se o atleta cometeu trapaça."
            ],
            "A",
            r"A separação física por cromatografia gasosa capilar (GC): A amostra de extrato de urina é vaporizada instantaneamente no injetor aquecido a $\sim 280^\circ\text{C}$ e carreada por um gás inerte (hélio puro de alta pureza) através de uma coluna capilar de sílica fundida com $30\text{ a } 60\text{ metros}$ de comprimento e diâmetro interno microscópico de $0{,}25\text{ mm}$, revestida internamente por um filme polimérico de polidimetilsiloxano (fase estacionária). As diferentes moléculas da mistura interagem de forma diferencial com a fase estacionária: compostos menos voláteis e com maior afinidade química demoram mais para percorrer a coluna, saindo em momentos perfeitamente cronometrados denominados *Tempos de Retenção* ($t_R$). Centenas de substâncias endógenas são separadas fisicamente em picos estreitos.",
            r"Identificação estrutural por Espectrometria de Massas (MS): Conforme cada composto molecular puro elui da coluna de GC, ele entra diretamente na câmara de alto vácuo do espectrômetro de massas. As moléculas são bombardeadas por um feixe de elétrons acelerados a $70\text{ eV}$ (Ionização por Impacto Eletrônico, EI), perdendo um elétron e fragmentando-se em cátions e radicais menores segundo caminhos unimoleculares ditados pelas energias de ligação da molécula. Esses fragmentos iônicos são acelerados em um analisador quadrupolar de massas que mede com precisão atômica a razão massa/carga ($m/z$). O gráfico resultante de abundância iônica por $m/z$ é o *Espectro de Massas*: um padrão estrutural exclusivo e reprodutível que é comparado automaticamente com bibliotecas digitais internacionais (como a NIST com mais de 300.000 compostos catalogados), fornecendo uma comprovação forense e jurídica irrefutável da presença do anabolizante sem margem para falso-positivo."
        ),
        (
            r"A separação isotópica de urânio para combustível nuclear de reatores de energia civil (como Angra 1 e 2 no Brasil) baseia-se na ultracentrifugação gasosa de hexafluoreto de urânio ($\text{UF}_6$). O urânio natural é uma mistura homogênea de dois isótopos quimicamente indistinguíveis: $^{238}\text{U}$ ($99{,}3\%$ de abundância, massa molecular do $^{238}\text{UF}_6 = 352\text{ g/mol}$) e o físsil $^{235}\text{U}$ ($0{,}7\%$ de abundância, massa molecular do $^{235}\text{UF}_6 = 349\text{ g/mol}$). O Fator de Separação Teórico de uma centrífuga rotativa cilíndrica de raio $r$ e velocidade angular $\omega$ em temperatura absoluta $T$ é modelado pela termodinâmica estatística de Boltzmann: $\alpha = \exp\left[ \frac{\Delta M \cdot \omega^2 r^2}{2 R T} \right]$, onde $\Delta M = M_{238} - M_{235} = 3{,}0 \times 10^{-3}\text{ kg/mol}$. Qual é o fundamento mecânico pelo qual a rotação ultrarrápida (com velocidades periféricas de mais de $400\text{ m/s}$) força a separação dos dois gases e por que milhares de centrífugas devem ser montadas em cascatas sequenciais em série?",
            [
                r"A molécula mais pesada de 238-UF6 sofre maior força centrífuga concentrando-se na parede periférica do cilindro, enquanto a molécula mais leve de 235-UF6 permanece enriquecida próxima ao eixo central; como a diferença de massa molar é diminuta (apenas 3 g/mol), o fator de separação de uma única centrífuga é muito modesto (alfa cerca de 1,2), exigindo cascatas em série para elevar o teor de 235-U de 0,7% para os 3% a 5% exigidos em usinas nucleares.",
                "A centrífuga quebra os átomos de flúor liberando calor de fusão que dissolve o urânio 238 em poeira leve.",
                "O urânio 235 é atraído magneticamente pela carcaça de aço enquanto o urânio 238 repele a gravidade.",
                "Uma única centrífuga atinge pureza de 100% de urânio 235 em três segundos dispensando o uso de cascatas.",
                "O processo de separação de isótopos altera a tabela periódica transformando urânio em chumbo estável."
            ],
            "A",
            r"Mecânica centrífuga e gradiente de potencial barométrico de Boltzmann: No rotor de uma ultracentrífuga que gira a frequências superiores a $1.000\text{ Hz}$ ($60.000\text{ RPM}$), o campo gravitacional efetivo atinge centenas de milhares de vezes a gravidade terrestre ($a_c = \omega^2 r > 500.000 \times g$). Pela distribuição de densidade em campos de força centrífuga: $P(r) = P_0 \exp\left( \frac{M \omega^2 r^2}{2 R T} \right)$. A espécie molecular de maior massa molar ($^{238}\text{UF}_6$, com $M = 352\text{ g/mol}$) experimenta maior aceleração radial e migra preferencialmente para as proximidades imediatas da parede rotativa do cilindro de fibra de carbono. Em contrapartida, a espécie ligeiramente mais leve ($^{235}\text{UF}_6$, com $M = 349\text{ g/mol}$) apresenta menor densidade periférica, permanecendo relativamente mais concentrada no núcleo axial central da centrífuga.",
            r"A necessidade de cascatas sequenciais de enriquecimento: Como a discrepância de massa relativa entre os dois isotopólogos é de apenas $\Delta M = 3\text{ g/mol}$ em $350\text{ g/mol}$ (menos de $1\%$ de diferença ponderal!), o fator de enriquecimento isotópico obtido por uma única passagem através de um rotor individual é modesto ($\alpha \approx 1{,}15\text{ a } 1{,}25$). Para elevar o teor isotópico do isótopo físsil $^{235}\text{U}$ de sua concentração natural de $0{,}7\%$ até o patamar de enriquecimento padrão para reatores de água pressurizada (PWR) — que opera na faixa entre $3{,}5\%$ e $5{,}0\%$ —, a engenharia nuclear conecta centenas ou milhares de ultracentrífugas em uma arquitetura em rede denominada 'cascata de contra-corrente' (*countercurrent cascade*): a corrente de gás enriquecido do topo de uma etapa alimenta a etapa seguinte, enquanto a corrente empobrecida do fundo é recirculada para a etapa anterior, multiplicando o fator de separação global sem perdas materiais."
        ),
        (
            r"Na indústria de alimentos funcionais e cafés especiais, a 'Extração por Fluido Supercrítico' (SFE) utilizando dióxido de carbono ($\text{scCO}_2$) é o método soberano para a descafeinização do café verde em grãos sem o emprego de solventes orgânicos clorados tóxicos. O dióxido de carbono puro atinge o estado supercrítico acima de seu Ponto Crítico termodinâmico ($T_c = 31{,}1^\circ\text{C}$ e $P_c = 73{,}8\text{ bar}$). Qual propriedade físico-química única dos fluidos supercríticos permite ao $\text{scCO}_2$ penetrar na matriz porosa dos grãos de café e dissolver seletivamente a cafeína, e como a cafeína extraída é recuperada no final do processo com $100\%$ de pureza?",
            [
                r"O dióxido de carbono supercrítico combina densidade elevada similar à de líquidos (conferindo altíssimo poder de dissolução sobre a cafeína apolar) com viscosidade ultrabaixa e difusividade elevada similares às de gases (penetrando facilmente nos microporos dos grãos de café); a cafeína é recuperada por simples despressurização do fluido, que faz o CO2 voltar instantaneamente ao estado gasoso e evaporar sem deixar nenhum resíduo químico nos grãos.",
                "O CO2 supercrítico queima os grãos de café em alta temperatura transformando a cafeína em cinzas de carvão mineral.",
                "O fluido supercrítico atua como um ímã que puxa os elétrons da cafeína sem quebrar a casca do café.",
                "A cafeína é destruída por reações químicas nucleares induzidas pelo oxigênio do gás carbônico.",
                "O CO2 transforma o café em líquido homogêneo exigindo posterior destilação simples a 500 graus Celsius."
            ],
            "A",
            r"Propriedades de transporte e solvatação do estado supercrítico: Acima da temperatura crítica ($T_c = 31{,}1^\circ\text{C}$) e pressão crítica ($P_c = 73{,}8\text{ bar}$), o menisco da interface líquido-vapor desaparece, e a matéria entra em um estado fluido uniforme intermediário singular. O $\text{scCO}_2$ adquire densidades da ordem de $600\text{ a } 900\text{ kg/m}^3$ (densidade líquida de solvente), o que lhe confere elevado poder de solvatação para dissolver solutos orgânicos lipofílicos moderadamente polares como a cafeína ($\text{C}_8\text{H}_{10}\text{N}_4\text{O}_2$). Simultaneamente, sua viscosidade é quase dez vezes menor que a de solventes líquidos comuns e sua difusividade molecular é centenas de vezes superior, permitindo-lhe permear com velocidade fulminante a rede celular de celulose do grão de café verde pré-umedecido.",
            r"Recuperação do soluto e regeneração perpétua do solvente: Após o $\text{scCO}_2$ extrair a cafeína dissolvida na coluna de extração em alta pressão ($~200-300\text{ bar}$), a corrente fluida rica passa por uma válvula reguladora de expansão e entra em um vaso separador despressurizado ($< 60\text{ bar}$). Ao cair abaixo da pressão crítica, a densidade do $\text{CO}_2$ despenca bruscamente e seu poder de solvatação colapsa para zero. A cafeína precipita instantaneamente como um pó branco cristalino puro no fundo do separador. O gás $\text{CO}_2$ puro que se desprende é simplesmente aspirado pelo topo, recompresso, resfriado e recirculado em circuito 100% fechado, entregando café descafeinado de padrão gourmet sem nenhuma contaminação química residual."
        ),
        (
            r"A fabricação de chips microprocessadores de silício para computadores exige silício metálico com pureza eletrônica ultra-alta ('grau eletrônico', superior a $99{,}9999999\%$, correspondente a menos de 1 átomo de impureza para cada 1 bilhão de átomos de silício). Para purificar as barras sólidas de silício já destiladas, utiliza-se a técnica de 'Refino Zonal' (*Zone Refining*), inventada por William Pfann. O método baseia-se na passagem lenta de um aquecedor de indução anelar ao longo de uma barra cilíndrica de silício, criando uma estreita zona de metal fundido que se desloca da extremidade esquerda para a direita. Pelo coeficiente de segregação ou partição de equilíbrio $k = \frac{C_S}{C_L}$ (onde $C_S$ é a concentração da impureza no sólido cristalino que se ressolidifica e $C_L$ é a concentração da impureza na fase líquida fundida), sabendo que para impurezas dopantes como boro e fósforo $k < 1{,}0$, explique por que as impurezas são 'varridas' para uma das pontas da barra de silício.",
            [
                r"Como o coeficiente de partição k é menor que 1, as impurezas são termodinamicamente mais solúveis na fase líquida fundida do que no cristal sólido; conforme a zona fundida caminha pela barra, o silício que cristaliza atrás da zona nasce ultra-puro, enquanto as impurezas ficam aprisionadas no líquido móvel e são empurradas para a ponta final da barra, que é cortada e descartada.",
                "O silício fundido evapora para o ar da sala deixando as impurezas presas em um filtro de cerâmica.",
                "A passagem do aquecedor quebra os átomos de boro transformando-os em silício por fusão estelar.",
                "As impurezas flutuam no ar por flotação acústica induzida pelo campo de radiofrequência da bobina.",
                "O refino zonal baseia-se na imantação magnética do silício que atrai todos os átomos de fósforo com ímãs."
            ],
            "A",
            r"Fundamentação termodinâmica do Coeficiente de Partição de Fases ($k$): O refino zonal apoia-se no diagrama de fases de equilíbrio sólido-líquido binário do sistema matriz-impureza. Quando uma liga metálica líquida começa a cristalizar solidificando-se, a distribuição de soluto na interface de avanço é ditada pelo Coeficiente de Distribuição de Equilíbrio: $k_0 = \frac{X_{\text{sólido}}}{X_{\text{líquido}}}$. Para quase todas as impurezas metálicas e dopantes presentes no silício metalúrgico (como ferro, alumínio, cálcio, boro e fósforo), os átomos de impureza desestabilizam o retículo cristalino da rede cúbica do diamante do silício puro, apresentando afinidade química e solubilidade muito maior no líquido desordenado do que no sólido ordenado, o que impõe valores de $k_0 \ll 1$ (para o ferro, $k_0 \approx 8 \times 10^{-6}$; para o alumínio, $k_0 \approx 2 \times 10^{-3}$).",
            r"Mecanismo de varredura mecânica por zonas móveis sucessivas: Uma bobina cilíndrica de indução eletromagnética por radiofrequência funde localmente uma faixa estreita de silício a mais de $1.414^\circ\text{C}$ (ponto de fusão do Si puro). Conforme a bobina desloca-se a uma velocidade milimétrica controlada ($\sim 1\text{ a } 5\text{ mm/min}$): na retaguarda da zona fundida, o silício líquido começa a resfriar e cristalizar com extrema pureza ($C_S = k \cdot C_L$). Como $k < 1$, o cristal expulsa as impurezas para a frente, enriquecendo o líquido fundido vizinho. A zona líquida atua como uma 'esponja de impurezas' que arrasta as espécies indesejadas ao longo do comprimento do lingote. Ao repetir essa varredura em dezenas de passagens consecutivas na mesma direção, o gradiente de pureza torna-se colossal: a região inicial do cilindro atinge o lendário grau eletrônico de 'nove noves' ($99{,}9999999\%$), enquanto a extremidade terminal onde todas as impurezas concentraram-se é mecanicamente serrada e reciclada."
        ),
        (
            r"A tecnologia de 'Eletrodiálise Reversa' (EDR) é um processo de separação eletroquímica por membranas amplamente empregado na dessalinização de águas salobras subterrâneas e na desmineralização de soro de queijo em laticínios. Uma célula de eletrodiálise é composta por um conjunto empilhado de centenas de compartimentos alternados separados por Membranas de Troca Catiônica (CMA, permeáveis apenas a cátions positivos) e Membranas de Troca Aniônica (AME, permeáveis apenas a ânions negativos), posicionadas entre um ânodo positivo e um cátodo negativo sob uma diferença de potencial elétrico ($\Delta V$). Qual é a força motriz que impulsiona a migração dos íons na eletrodiálise e como o arranjo alternado de membranas seletivas divide o fluxo afluente em duas correntes líquidas distintas (água dessalinizada e salmoura concentrada)?",
            [
                r"A força motriz é o gradiente de potencial elétrico gerado pela corrente contínua; cátions migram em direção ao cátodo negativo atravessando as membranas catiônicas e ânions migram para o ânodo atravessando as membranas aniônicas; a alternância de membranas bloqueia o avanço contínuo dos íons nos compartimentos vizinhos, gerando canais alternados de água purificada empobrecida em sais e canais de salmoura concentrada de descarte.",
                "A força motriz é a ebulição forçada da água por resistências elétricas que fervem o salmoura a cem graus.",
                "Os íons são atraídos pela luz solar que incide sobre o topo de tanques de plástico abertos.",
                "A eletrodiálise utiliza papel de filtro comum de celulose que absorve eletricidade estática estomacal.",
                "O processo de eletrodiálise quebra a água em gases hidrogênio e oxigênio secando os canais da fábrica."
            ],
            "A",
            r"Transporte iônico sob gradiente de potencial eletroquímico: Ao contrário da osmose reversa (onde a água se move através da membrana sob pressão mecânica), na eletrodiálise a água permanece praticamente estática enquanto os íons de soluto dissolvidos são fisicamente forçados a migrar através do fluido aquoso. A força propulsora é o campo elétrico contínuo ($\vec{E} = -\vec{\nabla} V$): pela Lei de Nernst-Planck para eletrodifusão, os cátions solvatados ($\text{Na}^+$, $\text{Ca}^{2+}$, $\text{Mg}^{2+}$) sofrem força eletrostática em direção ao polo negativo (cátodo), enquanto os ânions solvatados ($\text{Cl}^-$, $\text{SO}_4^{2-}$) sofrem força em direção ao polo positivo (ânodo).",
            r"Segregação espacial por empilhamento alternado de membranas de troca iônica: As membranas poliméricas possuem grupos químicos carregados fixos em sua matriz: as Membranas de Troca Catiônica contêm grupos sulfonato ($\text{SO}_3^-$) que deixam passar livremente cátions por condução iônica mas repelem ânions por exclusão de Donnan; as Membranas de Troca Aniônica possuem grupos amônio quaternário ($\text{NR}_3^+$) que permitem a passagem de ânions e barram cátions. No compartimento ímpar: os cátions saem pela direita e os ânions saem pela esquerda. Ao cruzarem suas respectivas membranas, ambos encontram no compartimento par seguinte uma membrana de carga oposta que os impede de prosseguir: os íons ficam encurralados no canal par. O resultado hidrodinâmico é que os canais ímpares perdem mais de $90\%$ de seus sais virando a corrente de 'produto desmineralizado' límpido, enquanto os canais pares acumulam todos os sais efluentes na forma de salmoura concentrada de rejeito."
        ),
        (
            r"A purificação industrial de Anticorpos Monoclonais terapêuticos (mAbs) utilizados na imunoterapia contra câncer e doenças autoimunes é o coração da moderna biotecnologia farmacêutica. O método soberano de captura e purificação primária baseia-se na 'Cromatografia de Bioafinidade por Proteína A'. A Proteína A de *Staphylococcus aureus* é covalentemente imobilizada sobre microesferas de agarose porosa em uma coluna de cromatografia. A cultura celular bruta é uma mistura extremamente heterogênea de milhares de proteínas contaminantes do hospedeiro, DNA celular e meio de cultura. Qual princípio de bio-reconhecimento macromolecular intermolecular rege a retenção do anticorpo na coluna e qual alteração química no tampão de eluição desfaz essa ligação para recuperar o anticorpo puro?",
            [
                r"A Proteína A reconhece estereoquimicamente a porção Fc do anticorpo através de uma rede precisa de pontes de hidrogênio e interações hidrofóbicas em pH fisiológico neutro (7,4), retendo exclusivamente o anticorpo na resina enquanto todos os contaminantes são lavados; a eluição é realizada baixando bruscamente o pH para 3,0 com tampão de glicina, o que protona resíduos de histidina desfazendo as atrações e liberando o anticorpo puro intacto.",
                "A Proteína A queima todas as proteínas contaminantes transformando a urina celular em fumaça de enxofre.",
                "A purificação ocorre por centrifugação mecânica com ímãs que atraem a cauda metálica das imunoglobulinas.",
                "O anticorpo é retido por filtração em tamanho porque é a única molécula maior que dez centímetros no frasco.",
                "A bioafinidade é um fenômeno nuclear que funde o anticorpo com a resina de vidro para sempre sem poder soltar."
            ],
            "A",
            r"Reconhecimento molecular estéreo-específico e interação Fc-Proteína A: A cromatografia de bioafinidade é o mais seletivo de todos os métodos de separação biológica conhecidos. A Proteína A imobilizada possui domínios helicoidais que se encaixam tridimensionalmente como uma chave em uma fechadura na região de contato entre os domínios $C_H2$ e $C_H3$ do fragmento cristalizável ($\text{Fc}$) de Imunoglobulinas da classe G ($\text{IgG}$). Em pH fisiológico neutro a ligeiramente alcalino ($\text{pH} \approx 7{,}2-7{,}5$), essa interação atinge altíssima constante de associação ($K_A \sim 10^8\text{ M}^{-1}$) sustentada por resíduos conservados de histidina, tirosina e leucina. As milhares de outras proteínas celulares do sobrenadante de biorreator não possuem essa conformação estéreo-específica e atravessam a coluna sem se ligar, sendo carreadas no fluxo de lavagem.",
            r"Mecanismo termodinâmico de desorção por alteração conformacional de pH: Para desprender a macromolécula terapêutica purificada retida na resina sem quebrar ligações covalentes peptídicas, a fase móvel é trocada por um tampão de baixa força iônica e caráter ácido (tampão citrato ou glicina-$\text{HCl}$ com $\text{pH}$ entre $3{,}0$ e $3{,}5$). Essa elevada concentração de prótons hidrônio ($\text{H}_3\text{O}^+$) promove a protonação eletrostática de resíduos críticos de histidina ($\text{His435}$ no anticorpo e $\text{His137}$ na Proteína A, cujo $\text{pKa}$ é $\approx 6{,}0$). Com cargas elétricas líquidas fortemente positivas adquiridas em ambas as superfícies moleculares, a repulsão eletrostática mútua supera o empacotamento hidrofóbico: a interface de contato desestabiliza-se instantaneamente e o anticorpo elui em um único pico concentrado com pureza superior a $98\%$, sendo imediatamente tamponado e neutralizado para garantir a sobrevivência biológica da droga."
        ),
        (
            r"A quebra de 'Misturas Azeotrópicas' — como a mistura azeotrópica de etanol e água ($95{,}6\%$ em massa de etanol e $4{,}4\%$ de água), na qual a fase de vapor possui rigorosamente a mesma composição da fase líquida inviabilizando a destilação fracionada comum — pode ser realizada por uma tecnologia moderna e limpa de separação por membranas denominada 'Pervaporação'. Na pervaporação, a mistura líquida aquecida entra em contato com a face anterior de uma membrana polimérica hidrofílica não porosa densa (como polímero de álcool polivinílico, PVA, reticulado), enquanto a face posterior da membrana é mantida sob vácuo severo ($P < 5\text{ mmHg}$). Qual modelo de transporte de massa governa a separação das moléculas de água e por que esse método atinge teores de etanol anidro de mais de $99{,}8\%$ sem demandar o uso de solventes cancerígenos adicionais como o benzeno?",
            [
                r"A pervaporação é regida pelo modelo de 'Solução-Difusão': a membrana densa hidrofílica possui altíssima afinidade termodinâmica por água, dissolvendo preferencialmente as moléculas de H2O e difundindo-as através de seus canais poliméricos; o vácuo na face posterior evapora a água instantaneamente mantendo o gradiente químico, retendo o etanol concentrado na corrente líquida com pureza de até 99,8% sem adição de solventes estranhos.",
                "A pervaporação quebra a água em gás hidrogênio utilizando correntes elétricas de quinhentos Volts.",
                "A membrana de PVA atua como uma peneira grossa de pedreiro que bloqueia o etanol por causa do seu peso atômico.",
                "O azeótropo desaparece porque o calor ambiente congela as moléculas de água transformando-as em areia sólida.",
                "A pervaporação é um método proibido pelas leis de conservação de massas por criar água a partir do vácuo."
            ],
            "A",
            r"O modelo de Solução-Difusão em membranas densas de pervaporação: Ao contrário de filtros porosos que separam por exclusão estérica mecânica de tamanho de poro, a pervaporação através de filmes poliméricos contínuos não porosos opera pelo clássico mecanismo de Solução-Difusão em três etapas sequenciais: 1) *Sorção seletiva:* A matriz hidrofílica do filme de álcool polivinílico ($\text{PVA}$) contém elevada densidade de grupos hidroxila ($\text{OH}$) polares, que estabelecem fortes pontes de hidrogênio com a água, conferindo-lhe uma solubilidade interfacial dezenas de vezes superior à do etanol; 2) *Difusão:* A água penetra e difunde-se velozmente através das microcavidades transitórias das cadeias poliméricas móveis pelo gradiente de concentração de Fick ($J = -D \cdot \frac{dC}{dx}$); 3) *Dessorção:* Na face posterior em vácuo, as moléculas de água evaporam instantaneamente na forma de vapor e são coletadas límpidas em um condensador criogênico.",
            r"Vantagens tecnológicas e sustentabilidade ambiental da quebra do azeótropo: Como o princípio de separação na pervaporação baseia-se nas interações químicas de afinidade molecular com a matriz sólida e na taxa de difusão — e independe do equilíbrio termodinâmico líquido-vapor de Raoult —, a barreira azeotrópica em $95{,}6\%$ de concentração simplesmente deixa de existir. A corrente retida não permeável enriquece-se continuamente em etanol até atingir teores anidros de $99{,}8\%$ a $99{,}9\%$, eliminando a tradicional destilação azeotrópica heterogênea que utilizava benzeno ou ciclohexano (solventes aromáticos carcinogênicos de alto risco ocupacional) e reduzindo o consumo energético da desidratação de bioetanol em mais de $50\%$ em biorrefinarias modernas."
        ),
        (
            r"No tratamento de efluentes industriais oleosos e águas residuárias de refinarias petroquímicas, a tecnologia de 'Flotação por Ar Dissolvido' (DAF, *Dissolved Air Flotation*) é a operação unitária primária para separar microgotículas de óleo emulsionadas e sólidos coloidais suspensos na água. O processo envolve a pressurização de uma fração da água clarificada em um vaso saturador de ar a pressões de $4\text{ a } 6\text{ bar}$ ($400\text{ a } 600\text{ kPa}$), dissolvendo ar até a saturação máxima regida pela Lei de Henry ($C = k_H \cdot P$). Em seguida, essa corrente pressurizada é descarregada na base do tanque de flotação através de válvulas especiais de descompressão súbita. Qual é a física interfacial de nucleação das microbolhas de ar geradas e como elas colidem com as gotas de óleo, diminuindo sua densidade aparente e forçando sua ascensão veloz para formar uma crosta superficial raspável?",
            [
                r"A queda abrupta da pressão de 5 bar para 1 atm reduz drasticamente a solubilidade do gás pela Lei de Henry, provocando a nucleação espontânea de bilhões de microbolhas de ar de 20 a 50 micrômetros; essas microbolhas aderem hidrofobicamente às microgotas de óleo e partículas sólidas, formando agregados bolha-partícula cuja densidade média torna-se muito inferior à da água, impulsionando sua flotação ascensional veloz segundo a Lei de Stokes modificada.",
                "A despressurização congela a água líquida em lâminas de gelo que empurram o óleo para o esgoto pluvial.",
                "As bolhas de ar reagem quimicamente com o óleo transformando todos os hidrocarbonetos em oxigênio puro.",
                "A flotação por ar dissolvido atrai as partículas de graxa com ímãs de neodímio fixados no fundo da bacia.",
                "O método DAF aquece a água a mais de quinhentos graus Celsius evaporando o efluente industrial instantaneamente."
            ],
            "A",
            r"Termodinâmica de nucleação de microbolhas pela Lei de Henry: A solubilidade de um gás em meio líquido sob equilíbrio termodinâmico é proporcional à sua pressão parcial: $C_{\text{ar}} = k_H \cdot P$. Na câmara de saturação a $5\text{ bar}$ ($5\text{ atmosferas}$), a água de reciclo dissolve cinco vezes mais ar atmosférico (nitrogênio e oxigênio) do que dissolveria sob pressão barométrica ambiente. Ao passar pelas válvulas de despressurização cônica no fundo do tanque DAF, a pressão hidráulica cai em milissegundos para $1\text{ atm}$. Essa colossal supersaturação de gás induz uma nucleação heterogênea ultrarrápida: o ar em excesso sai espontaneamente da solução formando uma densa 'nuvem leitosa' contendo bilhões de microbolhas perfeitamente esféricas com diâmetros estritamente controlados entre $20\text{ e } 50\text{ micrômetros}$ ($\mu\text{m}$).",
            r"Cinética de colisão interfacial e flotação segundo Stokes: As gotas de óleo livre e emulsão oleosa possuem superfícies hidrofóbicas apolares. Pela minimização da energia livre interfacial de Gibbs ($\Delta G_{\text{adesão}} < 0$), as microbolhas de ar ascendentes colidem e adsorvem-se fortemente às gotas de óleo e flocos químicos (ou são fisicamente aprisionadas no interior de suas malhas). O volume de ar ancorado expande o volume total do conjunto sem acrescentar massa significativa: a densidade aparente média do aglomerado óleo-ar despenca para valores entre $500\text{ e } 800\text{ kg/m}^3$, tornando-se brutalmente inferior à densidade da água ($1.000\text{ kg/m}^3$). Pela Lei de Stokes com empuxo positivo ($\rho_{\text{aglomerado}} < \rho_{\text{água}}$), os agregados ascendem velozmente em direção à superfície livre do tanque com velocidades ascensionais de $5\text{ a } 15\text{ metros por hora}$, formando uma espessa camada de lodo oleoso sobrenadante que é continuamente removida por raspadores mecânicos de pás rotativas, clarificando a água efluente com eficiência de remoção de óleos superior a $99\%$."
        )
    ]

    # Processa as 20 questões básicas
    for i, (enunciado, alts, gab, exp) in enumerate(basicas, 1):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF06CI03 | dificuldade: basico | objeto: metodos-separacao-misturas -->")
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
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF06CI03 | dificuldade: intermediario | objeto: metodos-separacao-misturas -->")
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
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF06CI03 | dificuldade: dificil | objeto: metodos-separacao-misturas -->")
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
    lines.append("- FOUST, Alan S. et al. Princípios das Operações Unitárias. 2. ed. Rio de Janeiro: LTC, 1982.")
    lines.append("- RUSSELL, John B. Química Geral. 2. ed. São Paulo: Makron Books, 1994.")
    lines.append("- SAMPAIO, João Alves; LUZ, Adão Benvindo da; LINS, Fernando Antonio Freitas. Tratamento de Minérios. 4. ed. Rio de Janeiro: CETEM/MCT, 2007.")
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

# -*- coding: utf-8 -*-
"""
Script de Geração e Homologação - Biologia Ensino Médio
Capítulo 55: Especiação, Isolamento Reprodutivo e Evolução Humana
Padrão-Ouro Educamob / ENEM e Grandes Vestibulares (15 a 17 anos).
"""

import sys
import os
import subprocess
import difflib

raw_questoes = [
    # =========================================================================
    # NÍVEL BÁSICO (Questões 1 a 20) — 1 passo cognitivo direto
    # =========================================================================
    {
        "enunciado": "De acordo com o Conceito Biológico de Espécie formulado por Ernst Mayr em 1942, uma espécie biológica é definida fundamentalmente como:",
        "correta": "Um grupo de populações naturais intercruzantes reprodutivamente isoladas de outros grupos semelhantes na natureza.",
        "distratores": [
            "Um conjunto de organismos que compartilham exatamente a mesma coloração e o mesmo peso corporal.",
            "Indivíduos que habitam compulsoriamente a mesma coordenada geográfica sem interagir com predadores.",
            "Organismos clonados em laboratório a partir de uma única célula somática haploide.",
            "Espécimes fósseis que possuem o mesmo padrão de dentes molares preservados em rochas sedimentares."
        ],
        "res": "O conceito biológico de Mayr fundamenta-se no fluxo gênico efetivo: organismos pertencem à mesma espécie se cruzam na natureza gerando descendentes férteis."
    },
    {
        "enunciado": "O processo evolutivo pelo qual uma linhagem ancestral divide-se e origina duas ou mais espécies filhas independentes é denominado:",
        "correta": "Especiação (ou cladogênese).",
        "distratores": [
            "Anagênese estrita sem ramificação.",
            "Deriva meiótica pontual.",
            "Panmixia artificial fechada.",
            "Fagocitose celular fagocitária."
        ],
        "res": "A cladogênese (especiação) promove a bifurcação de ramos evolutivos na árvore da vida mediante o surgimento de barreiras biológicas de isolamento reprodutivo."
    },
    {
        "enunciado": "Mecanismos de isolamento reprodutivo pré-zigóticos caracterizam-se por:",
        "correta": "Prevenir o acasalamento entre indivíduos ou impedir a fertilização e formação do zigoto.",
        "distratores": [
            "Provocar a esterilidade dos netos híbridos apenas na geração F2.",
            "Causar a morte prematura do feto após a formação da placenta.",
            "Impedir a segregação de cromossomos homólogos durante a mitose adulta.",
            "Induzir mutações genéticas deletérias após o nascimento dos filhotes."
        ],
        "res": "Barreiras pré-zigóticas (ecológica, temporal, comportamental, mecânica e gamética) impedem que ocorra a fecundação e a união dos gametas."
    },
    {
        "enunciado": "Quando duas espécies de anfíbios vivem na mesma mata, mas uma se reproduz exclusivamente em novembro e a outra em março, o mecanismo de isolamento pré-zigótico atuante é:",
        "correta": "Isolamento temporal (ou estacional / sazonal).",
        "distratores": [
            "Isolamento mecânico de genitálias.",
            "Isolamento gamético por pH ácido.",
            "Esterilidade híbrida meiótica.",
            "Degeneração cromossômica tardia."
        ],
        "res": "O isolamento temporal decorre da assincronia nas épocas de reprodução, cortejo ou maturação sexual entre as espécies."
    },
    {
        "enunciado": "O canto nupcial específico de pássaros machos que só atrai fêmeas de sua própria espécie constitui um exemplo de:",
        "correta": "Isolamento etológico (ou comportamental).",
        "distratores": [
            "Isolamento gamético celular.",
            "Isolamento mecânico esquelético.",
            "Inviabilidade embrionária prévia.",
            "Barreira vicariante continental."
        ],
        "res": "O isolamento etológico (comportamental) baseia-se em rituais de cortejo, cantos, danças ou sinais luminosos reconhecidos apenas por membros da mesma espécie."
    },
    {
        "enunciado": "A incompatibilidade anatômica entre as estruturas genitais de insetos de espécies diferentes que impede a cópula é chamada de:",
        "correta": "Isolamento mecânico (modelo chave-fechadura).",
        "distratores": [
            "Isolamento de hábitat aquático.",
            "Inviabilidade ontogenética embrionária.",
            "Degeneração do zigoto híbrido.",
            "Esterilidade gonadal primária."
        ],
        "res": "O isolamento mecânico impede a cópula em razão de peças genitais com formatos incompatíveis que não se acoplam fisicamente."
    },
    {
        "enunciado": "Em animais marinhos que liberam espermatozoides e óvulos na água, a incapacidade de os gametas se fundirem quimicamente exemplifica o:",
        "correta": "Isolamento gamético.",
        "distratores": [
            "Isolamento geográfico vicariante.",
            "Isolamento etológico de dança.",
            "Isolamento ecológico de nicho.",
            "Isolamento temporal estival."
        ],
        "res": "O isolamento gamético ocorre quando moléculas de reconhecimento de superfície (como a bindina) não se conectam entre gametas de espécies distintas."
    },
    {
        "enunciado": "O cruzamento entre um jumento (2n = 62) e uma égua (2n = 64) produz a mula, um animal vigoroso, porém estéril. Essa esterilidade representa um mecanismo de isolamento:",
        "correta": "Pós-zigótico.",
        "distratores": [
            "Pré-zigótico mecânico.",
            "Pré-zigótico comportamental.",
            "Pré-zigótico temporal.",
            "Pré-zigótico ecológico."
        ],
        "res": "A esterilidade do híbrido atua após a fecundação e formação do zigoto, enquadrando-se como mecanismo pós-zigótico."
    },
    {
        "enunciado": "Quantos cromossomos celulares compõem o cariótipo diploide de uma mula resultante do cruzamento de jumento e égua?",
        "correta": "2n = 63 cromossomos.",
        "distratores": [
            "2n = 62 cromossomos.",
            "2n = 64 cromossomos.",
            "2n = 126 cromossomos.",
            "2n = 31 cromossomos."
        ],
        "res": "A mula herda 31 cromossomos do espermatozoide do jumento (n = 31) e 32 cromossomos do óvulo da égua (n = 32), somando 63 cromossomos."
    },
    {
        "enunciado": "A principal causa citológica da esterilidade reprodutiva da mula durante a formação de seus gametas é:",
        "correta": "A falha no pareamento dos cromossomos homólogos na prófase I da meiose em virtude de cariótipo ímpar e não homólogo.",
        "distratores": [
            "A destruição total de suas mitocôndrias pela digestão celular de lisossomos.",
            "A ausência completa de ribossomos para sintetizar a tubulina do fuso meiótico.",
            "A incapacidade de realizar duplicação semiconservativa do DNA na fase S.",
            "A transformação espontânea de seus ovários em tecidos cartilaginosos secos."
        ],
        "res": "Com 63 cromossomos sem pares homólogos correspondentes, a meiose falha na sinapse da prófase I, gerando colapso meiótico e esterilidade."
    },
    {
        "enunciado": "A modalidade de especiação que tem início com a separação física de uma população ancestral por uma barreira geográfica intransponível é chamada de:",
        "correta": "Especiação alopátrica (ou geográfica).",
        "distratores": [
            "Especiação simpátrica pura.",
            "Especiação por brotamento clonal.",
            "Especiação partenogenética.",
            "Especiação anagenética linear."
        ],
        "res": "A especiação alopátrica (do grego allos = outro, patria = pátria) exige interrupção inicial do fluxo gênico por uma barreira física geográfica."
    },
    {
        "enunciado": "A especiação que ocorre sem que haja qualquer separação geográfica prévia entre as subpopulações que compartilham a mesma área territorial denomina-se:",
        "correta": "Especiação simpátrica.",
        "distratores": [
            "Especiação alopátrica vicariante.",
            "Especiação peripátrica de ilha.",
            "Especiação continental contínua.",
            "Especiação fixista clássica."
        ],
        "res": "Na especiação simpátrica (sym = junto), o isolamento reprodutivo surge dentro da mesma área geográfica compartilhada (por exemplo, por poliploidia vegetal)."
    },
    {
        "enunciado": "Em botânica, a duplicação acidental do número total de cromossomos celulares que gera novos indivíduos reprodutivamente isolados de seus genitores é chamada de:",
        "correta": "Poliploidia (ou autopoliploidia / alopoliploidia).",
        "distratores": [
            "Monossomia parcial somática.",
            "Translocação robertsoniana neutra.",
            "Crossing-over mitótico simples.",
            "Deleção pontual de promotores."
        ],
        "res": "A poliploidia cria instantaneamente uma nova linhagem reprodutivamente isolada das plantas diploides parentais, sendo fonte comum de especiação vegetal."
    },
    {
        "enunciado": "Sob a perspectiva anatômica, a transição postural para o bipedismo na linhagem dos hominídeos promoveu o deslocamento do forame magno no crânio para:",
        "correta": "A base inferior do crânio, alinhando a cabeça diretamente sobre a coluna vertebral vertical.",
        "distratores": [
            "A região posterior occipital superior, mantendo o pescoço curvado para frente.",
            "A porção frontal da mandíbula abaixo dos dentes incisivos centrais.",
            "As laterais temporais acima do pavilhão auditivo externo.",
            "A cavidade nasal para facilitar a passagem de ar úmido e quente."
        ],
        "res": "O forame magno posicionou-se na base inferior do crânio nos hominídeos bípedes, equilibrando a cabeça sem exigir potente musculatura nucal quadrupede."
    },
    {
        "enunciado": "O fóssil de 'Lucy', descoberto na Etiópia na década de 1970 com cerca de 3,2 milhões de anos e postura bípede documentada, pertence à espécie fóssil:",
        "correta": "Australopithecus afarensis.",
        "distratores": [
            "Homo habilis.",
            "Homo neanderthalensis.",
            "Homo floresiensis.",
            "Ardipithecus ramidus."
        ],
        "res": "Lucy é o espécime mais célebre de Australopithecus afarensis, atestando bipedismo locomotor com volume craniano pequeno (~400 a 450 cm³)."
    },
    {
        "enunciado": "A primeira espécie do gênero humano a produzir ferramentas rudimentares de pedra lascada para corte e descarnamento (indústria olduvaiense) foi:",
        "correta": "Homo habilis.",
        "distratores": [
            "Australopithecus africanus.",
            "Homo sapiens moderno.",
            "Sahelanthropus tchadensis.",
            "Paranthropus boisei."
        ],
        "res": "Homo habilis ('homem habilidoso'), datado de cerca de 2,4 a 1,6 milhão de anos, destaca-se pela confecção sistemática das primeiras ferramentas líticas de pedra lascada."
    },
    {
        "enunciado": "O domínio controlado do fogo e a primeira grande migração para fora da África em direção à Eurásia associam-se historicamente ao hominídeo:",
        "correta": "Homo erectus.",
        "distratores": [
            "Australopithecus anamensis.",
            "Homo habilis basal.",
            "Ardipithecus kadabba.",
            "Australopithecus garhi."
        ],
        "res": "Homo erectus expandiu-se pela África, Ásia e Europa, apresentando bipedismo moderno estrito, encefalização expressiva e controle habitual do fogo."
    },
    {
        "enunciado": "Fósseis de Homo neanderthalensis revelam que essa linhagem humana extinta habitou predominantemente:",
        "correta": "A Europa e o Oriente Médio durante o Pleistoceno, exibindo adaptações corporais a climas frios glaciais.",
        "distratores": [
            "As florestas equatoriais úmidas da América do Sul e América Central exclusivamente.",
            "A ilha de Madagascar e as savanas da África Ocidental subtropical.",
            "O arquipélago australiano e as ilhas da Polinésia no Oceano Pacífico.",
            "O manto de gelo permanente do polo sul da Antártica há dez mil anos."
        ],
        "res": "Neandertais viveram na Eurásia ocidental e Oriente Médio entre cerca de 400.000 e 40.000 anos atrás, adaptados a ambientes frios da era glacial."
    },
    {
        "enunciado": "A paleogenômica moderna liderada por Svante Pääbo demonstrou que populações humanas não africanas contemporâneas carregam em seus genomas:",
        "correta": "Cerca de 1% a 2% de sequências de DNA herdadas por cruzamento com os neandertais.",
        "distratores": [
            "Mais de 90% de cromossomos intactos herdados de répteis fósseis devonianos.",
            "Zero por cento de similaridade genética com qualquer outro primata hominídeo.",
            "Apenas plasmídeos de bactérias mutantes que não realizam divisão celular.",
            "Genes exclusivos de aves carnívoras que voavam sobre as geleiras alpinas."
        ],
        "res": "O sequenciamento de DNA fóssil revelou hibridização entre Homo sapiens e neandertais na Eurásia, deixando 1% a 2% de DNA neandertal em populações euroasiáticas."
    },
    {
        "enunciado": "O modelo científico amplamente aceito sobre a origem geográfica da nossa espécie (Homo sapiens) é denominado:",
        "correta": "Origem Africana Recente (hipótese 'Out of Africa').",
        "distratores": [
            "Modelo multirregional com criação independente em cada continente.",
            "Teoria do surgimento espontâneo no Ártico durante a última glaciação.",
            "Hipótese da descendência direta a partir de macacos do Novo Mundo.",
            "Modelo de especiação em cavernas isoladas da Austrália central."
        ],
        "res": "A hipótese 'Out of Africa' postula que o Homo sapiens surgiu na África há cerca de 300 mil anos e posteriormente migrou, povoando todos os continentes."
    },

    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40) — 2 passos cognitivos
    # =========================================================================
    {
        "enunciado": "Uma grande cordilheira montanhosa ergue-se lentamente ao longo de milhares de anos dividindo uma população contínua de roedores em dois grupos isolados. Com o tempo, mutações e pressões seletivas distintas acumulam-se em cada vertente. Quando a cordilheira sofre erosão e os grupos se reencontram, eles não conseguem mais cruzar. O processo evolutivo descrito é:",
        "correta": "Especiação alopátrica por vicariância.",
        "distratores": [
            "Especiação simpátrica por poliploidia somática.",
            "Anagênese pura sem diferenciação de genomas.",
            "Deriva genética estocástica reversa em grande população.",
            "Panmixia dirigida com fluxo gênico permanente."
        ],
        "res": "A barreira física que divide a população original (vicariância) impede o fluxo gênico, permitindo que mutações e seleção natural consolidem o isolamento reprodutivo."
    },
    {
        "enunciado": "Na especiação alopátrica, o isolamento geográfico por si só não cria a nova espécie, mas cumpre a função evolutiva crucial de:",
        "correta": "Interromper o fluxo gênico entre os dois grupos, permitindo que a divergência genética ocorra de forma independente.",
        "distratores": [
            "Forçar mutações pontuais idênticas a ocorrerem nos ribossomos dos dois grupos.",
            "Eliminar compulsoriamente os indivíduos heterozigotos por competição de nicho.",
            "Obrigar todos os animais a adotarem reprodução assexuada por brotamento.",
            "Acelerar a fossilização de esqueletos em rochas metamórficas sedimentares."
        ],
        "res": "A barreira geográfica interrompe o fluxo gênico homogeneizador; a especiação se concretiza quando surgem barreiras reprodutivas que impedem o intercruzamento."
    },
    {
        "enunciado": "Considere duas espécies de plantas que habitam a mesma encosta florestal. Uma delas é polinizada exclusivamente por beija-flores com bicos longos e finos, enquanto a outra é polinizada unicamente por mariposas noturnas. Qual barreira pré-zigótica assegura a independência reprodutiva entre essas espécies?",
        "correta": "Isolamento mecânico e comportamental mediado por polinizadores específicos.",
        "distratores": [
            "Esterilidade da prole híbrida resultante da meiose.",
            "Inviabilidade ontogenética do embrião no endosperma.",
            "Colapso meiótico na geração F2 dos frutos.",
            "Isolamento geográfico de grandes barreiras marinhas."
        ],
        "res": "A atração de polinizadores distintos (pela cor, formato tubular da flor e horário de abertura) impede a polinização cruzada entre as duas espécies na mesma encosta."
    },
    {
        "enunciado": "Quando duas espécies de sapos cruzam em um brejo, a fecundação ocorre com sucesso formando embriões que se dividem normalmente; todavia, as larvas morrem nos estágios iniciais de natação antes da metamorfose. Esse padrão representa:",
        "correta": "Inviabilidade do híbrido (mecanismo pós-zigótico).",
        "distratores": [
            "Isolamento ecológico de micro-habitat.",
            "Isolamento gamético por falha de fusão celular.",
            "Esterilidade mecânica de órgãos copuladores.",
            "Isolamento temporal estacional reprodutivo."
        ],
        "res": "A morte dos girinos híbridos antes de atingirem a maturidade reprodutiva constitui um caso de inviabilidade do híbrido pós-zigótica por incompatibilidade genética."
    },
    {
        "enunciado": "Em cruzamentos laboratoriais entre certas linhagens de moscas Drosophila, a geração F1 de híbridos desenvolve-se plenamente e apresenta fertilidade normal. No entanto, quando os híbridos F1 cruzam entre si, a geração F2 é raquítica e quase totalmente estéril. Esse fenômeno é conhecido como:",
        "correta": "Degeneração do híbrido (ou colapso do híbrido na geração F2).",
        "distratores": [
            "Isolamento mecânico preventivo de cópula.",
            "Isolamento gamético bioquímico primário.",
            "Inviabilidade embrionária pré-zigótica.",
            "Especiação simpátrica instantânea por clonagem."
        ],
        "res": "A degeneração do híbrido (hybrid breakdown) manifesta-se apenas na geração F2 ou no retrocruzamento, quando recombinações desarmônicas quebram blocos gênicos funcionais."
    },
    {
        "enunciado": "Na especiação peripátrica (um subtipo da especiação alopátrica), uma pequena colônia de poucos indivíduos dispersa-se para além da distribuição original da espécie, fundando uma nova população isolada. As forças microevolutivas que atuam intensamente nessa população periférica são:",
        "correta": "O efeito fundador associado à deriva genética estocástica e novas pressões seletivas.",
        "distratores": [
            "A panmixia infinita e o fluxo gênico maciço com o continente de origem.",
            "A supressão total de todas as mutações genéticas por radiação ultravioleta.",
            "O equilíbrio gênico estático que impede qualquer modificação alélica.",
            "A autofecundação meiótica clonal com fixação universal de heterozigotos."
        ],
        "res": "Em pequenos grupos fundadores periféricos, o efeito fundador e a deriva genética aceleram a divergência de frequências alélicas, facilitando a rápida especiação."
    },
    {
        "enunciado": "A diversificação adaptativa dos peixes ciclídeos nos grandes lagos do Leste Africano (Lagoe Vitória, Malawi e Tanganica), onde centenas de espécies distintas surgiram em um mesmo corpo d'água sem barreiras geográficas físicas, é amplamente aceita como exemplo clássico de:",
        "correta": "Especiação simpátrica associada à diferenciação de nichos ecológicos e seleção sexual por preferência visual de fêmeas.",
        "distratores": [
            "Especiação puramente alopátrica causada pela separação de placas tectônicas continentais.",
            "Extinção em massa causada por vulcanismo submarino no início da era cenozoica.",
            "Herança de caracteres adquiridos pelo esforço contínuo dos peixes em nadar no lodo.",
            "Clonagem reprodutiva de embriões fósseis que não sofrem seleção natural."
        ],
        "res": "Os ciclídeos africanos especiaram-se dentro dos mesmos lagos (simpatria) graças à especialização em diferentes profundidades/alimentos e escolha nupcial rigorosa por fêmeas."
    },
    {
        "enunciado": "Sob o ponto de vista postural e anatômico, qual conjunto de modificações esqueléticas diferencia o esqueleto locomotor bípede humano do esqueleto quadrúpede dos grandes macacos antropomorfos?",
        "correta": "Pelve curta e larga em formato de bacia, coluna vertebral com curvaturas em S e fêmures inclinados para dentro (valgismo).",
        "distratores": [
            "Pelve longa e estreita, coluna vertebral retilínea em C e polegar do pé totalmente oponível.",
            "Forame magno localizado na parte de trás da nuca e costelas fundidas à cintura escapular.",
            "Perda dos ossos dos membros inferiores com substituição por cartilagens elásticas moles.",
            "Aumento da caixa torácica com eliminação completa da articulação dos joelhos."
        ],
        "res": "A bipedismo exigiu pelve em bacia (para apoiar vísceras e músculos glúteos), curvaturas vertebrais em S (amortecimento) e valgismo femoral (centro de gravidade alinhado)."
    },
    {
        "enunciado": "O fóssil de Ardipithecus ramidus, datado de 4,4 milhões de anos na Etiópia, trouxe avanços decisivos para a paleoantropologia ao demonstrar que:",
        "correta": "A locomoção bípede primitiva já estava em desenvolvimento na linhagem dos hominídeos em ambiente florestal antes da expansão das savanas abertas.",
        "distratores": [
            "O cérebro humano aumentou de volume antes de qualquer alteração na postura corporal bípede.",
            "Os neandertais já produziam cerâmica cozida e tecidos sintéticos no Mioceno.",
            "Todos os primatas da África perderam a visão tridimensional colorida há cinco milhões de anos.",
            "Os hominídeos descenderam diretamente de carnívoros canídeos das estepes asiáticas."
        ],
        "res": "Ardipithecus ramidus revelou que o bipedismo funcional antecedeu o ambiente de savana aberta, desconstruindo a tese tradicional de que a savana fora o gatilho inicial."
    },
    {
        "enunciado": "As pegadas fósseis de Laetoli (Tanzânia), preservadas em cinzas vulcânicas umedecidas datadas de 3,6 milhões de anos, constituem evidência direta e indiscutível de:",
        "correta": "Bipedismo locomotor com arco plantar em hominídeos do gênero Australopithecus.",
        "distratores": [
            "Uso rotineiro de fogueiras controladas para cozimento de carnes por Homo habilis.",
            "Pinturas rupestres abstratas elaboradas com tintas vegetais por neandertais.",
            "Acasalamento promíscuo entre macacos cinodontes e grandes felinos dente-de-sabre.",
            "Natação sincronizada de primatas quadrúpedes em águas salobras pré-históricas."
        ],
        "res": "As pegadas de Laetoli documentam pegadas de indivíduos bípedes andando eretos, com calcanhar firme e hálux (dedão) alinhado aos outros dedos, sem função de preensão."
    },
    {
        "enunciado": "Em relação à evolução encefálica no gênero Homo, o crânio de Homo erectus revela um volume encefálico médio aproximado de:",
        "correta": "900 a 1.100 cm³, representando substancial ampliação em relação aos australopitecíneos.",
        "distratores": [
            "400 a 450 cm³, idêntico ao de chimpanzés adultos contemporâneos.",
            "Mais de 2.500 cm³, sendo o maior volume craniano já registrado na biosfera.",
            "Menos de 200 cm³, incompatível com qualquer vida social cooperativa.",
            "Exatamente 1.400 cm³, idêntico ao padrão médio da população humana moderna."
        ],
        "res": "O Homo erectus possuía encéfalo entre 900 e 1.100 cm³, marcando um salto cognitivo e metabólico decisivo acompanhado do cozimento de alimentos e caça cooperativa."
    },
    {
        "enunciado": "Fósseis e sítios arqueológicos associados a Homo neanderthalensis revelam comportamentos culturais sofisticados que incluem:",
        "correta": "Sepultamento intencional de mortos, confecção de adornos corporais e cuidados com indivíduos feridos ou idosos.",
        "distratores": [
            "Construção de embarcações marítimas a vela para cruzar o Oceano Atlântico.",
            "Domesticação de cavalos e agricultura irrigada de cereais em grande escala.",
            "Invenção da escrita cuneiforme em tábuas de argila cozida em fornos.",
            "Produção industrial de ferramentas com ligas metálicas de bronze e ferro."
        ],
        "res": "Neandertais praticavam sepultamento deliberado, produziam ferramentas musterienses refinadas e exibiam comportamento solidário e pensamento simbólico."
    },
    {
        "enunciado": "A descoberta de DNA antigo na caverna de Denisova, na Sibéria, revelou a existência dos denisovanos, uma linhagem humana arcaica que:",
        "correta": "Compartilhou ancestral comum próximo com os neandertais e intercruzou com ancestrais de populações humanas modernas da Oceania e Ásia.",
        "distratores": [
            "Pertenceu ao mesmo gênero fóssil dos dinossauros terópodes com penas da China.",
            "Extinguiu-se há mais de cinquenta milhões de anos no início da era dos mamíferos.",
            "Possuía esqueleto idêntico ao de anfíbios anuros sem membros articulados.",
            "Não apresentava DNA genômico celular, contendo apenas RNA mensageiro móvel."
        ],
        "res": "Os denisovanos foram identificados por análise genética de DNA fóssil; fragmentos de seu genoma persistem em melanésios e povos indígenas da Oceania (~4% a 6%)."
    },
    {
        "enunciado": "Em uma situação em que duas populações alopátricas acumularam divergências genéticas moderadas e voltam a entrar em contato em uma zona híbrida, a produção de híbridos de baixa aptidão biológica favorece a evolução de:",
        "correta": "Mecanismos pré-zigóticos mais eficazes para evitar acasalamentos errôneos (reforço reprodutivo).",
        "distratores": [
            "A fusão instantânea e completa de ambas as linhagens em uma única espécie homogênea.",
            "A extinção compulsória de todos os indivíduos das espécies parentais puras.",
            "A perda irreversível de todos os cromossomos sexuais dos machos da população.",
            "A suspensão temporária da seleção natural por decreto ecológico ambiental."
        ],
        "res": "O processo de reforço (reinforcement) ocorre quando a seleção natural seleciona traços que impedem o cruzamento interespecífico quando os híbridos gerados são desvantajosos."
    },
    {
        "enunciado": "A Teoria do Equilíbrio Pontuado (Gould e Eldredge) propõe uma dinâmica de especiação que difere do gradualismo filético clássico de Darwin porque sustenta que:",
        "correta": "A maior parte das modificações evolutivas e especiações ocorre em pulsos geológicos rápidos em pequenas populações isoladas, seguidos de longos períodos de estase.",
        "distratores": [
            "As espécies modificam-se a uma velocidade perfeitamente constante a cada mil anos.",
            "A seleção natural não tem qualquer participação na transformação dos seres vivos.",
            "Todas as novas espécies surgem unicamente por mutações induzidas pela vontade do organismo.",
            "O registro fóssil nunca preserva esqueletos de animais com membros locomotores."
        ],
        "res": "O Equilíbrio Pontuado descreve longos períodos de estase morfológica interrompidos (pontuados) por episódios breves de rápida especiação em isolados periféricos."
    },
    {
        "enunciado": "Em que se baseia a evidência genética de que a linhagem humana sofreu fusão cromossômica após a divergência em relação ao ancestral comum com os chimpanzés?",
        "correta": "O cromossomo 2 humano apresenta restos de telômeros internos e centrômero inativado, correspondendo à fusão de dois cromossomos acrocêntricos de grandes macacos (2n = 48 -> 2n = 46).",
        "distratores": [
            "Os seres humanos possuem apenas 10 pares de cromossomos celulares diploides no núcleo.",
            "Os chimpanzés possuem genoma composto exclusivamente por moléculas circulares de DNA bacteriano.",
            "O DNA mitocondrial humano não contém citocinas nem adeninas em suas fitas duplas.",
            "O número de cromossomos humanos varia entre 10 e 100 dependendo da estação climática."
        ],
        "res": "Humanos têm 23 pares (2n = 46) e grandes macacos têm 24 pares (2n = 48). O cromossomo 2 humano traz vestígios de telômeros internos que comprovam a fusão cabeça-com-cabeça de dois cromossomos ancestrais."
    },
    {
        "enunciado": "A presença do alelo EPAS1 em altas frequências nas populações tibetanas contemporâneas, que confere adaptação fisiológica à hipóxia de grande altitude, foi introduzida no pool gênico do Homo sapiens por:",
        "correta": "Introgressão adaptativa resultante do cruzamento pré-histórico com os denisovanos.",
        "distratores": [
            "Herança direta transmitida por pássaros migratórios que sobrevoam o Himalaia.",
            "Mutações cromossômicas maciças induzidas pelo frio glacial da cordilheira.",
            "Transformação somática decorrente de treinamento respiratório voluntário contínuo.",
            "Clonagem de embriões neolíticos por civilizações agrícolas do vale do rio Yangtzé."
        ],
        "res": "Estudos genômicos demonstraram que a variante adaptativa do gene EPAS1 para hipóxia nos tibetanos foi adquirida por hibridização antiga com hominídeos denisovanos."
    },
    {
        "enunciado": "Qual aspecto anatômico craniano exclusivo do Homo sapiens o diferencia de todos os outros hominídeos extintos, incluindo neandertais e Homo erectus?",
        "correta": "Presença de queixo ósseo proeminente na mandíbula e calota craniana globular com fronte vertical.",
        "distratores": [
            "Ausência completa de dentes molares e caninos na cavidade bucal adulta.",
            "Tórax exclusivamente em barril associado a arcos supraciliares massivos e contínuos.",
            "Presença de três olhos na cavidade craniana para percepção de luz polarizada.",
            "Mandíbula fundida ao osso hioide sem possibilidade de deglutição de sólidos."
        ],
        "res": "O queixo verdadeiro (mento) e o crânio globular com testa verticalizada e face retraída sob o encéfalo são autapomorfias anatômicas diagnósticas do Homo sapiens."
    },
    {
        "enunciado": "O conceito filogenético de espécie difere do conceito biológico de espécie primordialmente por:",
        "correta": "Identificar a espécie como o menor grupo monofilético diagnosticável por sinapomorfias moleculares ou morfológicas, aplicável a seres assexuados e fósseis.",
        "distratores": [
            "Exigir obrigatoriamente que todos os organismos realizem cópula sexuada em laboratório.",
            "Proibir o uso de sequenciamento de DNA e análises cladísticas na classificação biológica.",
            "Agrupar seres vivos unicamente com base na cor das penas ou pelos corporais.",
            "Considerar apenas animais marinhos invertebrados que vivem fixos ao substrato rochoso."
        ],
        "res": "O conceito filogenético baseia-se na história genealógica e monofiletismo, permitindo classificar organismos com reprodução assexuada e fósseis."
    },
    {
        "enunciado": "Durante a evolução humana, a redução do tamanho dos dentes caninos e o desaparecimento do diastema (espaço para acomodar caninos grandes) correlacionam-se biologicamente com:",
        "correta": "A redução da agressividade social entre machos por dominância e a utilização de ferramentas para manipulação de alimentos.",
        "distratores": [
            "A transição compulsória para uma dieta estritamente herbívora baseada em troncos secos.",
            "A perda total da capacidade de mastigar alimentos de consistência sólida ou pastosa.",
            "O surgimento de respiração traqueal direta sem utilização dos pulmões na caixa torácica.",
            "A infecção congênita por cáries bacterianas que destruíram a dentição de todos os fósseis."
        ],
        "res": "Caninos reduzidos refletem diminuição da exibição de ameaça agonística entre machos, coesão social ampliada e substituição funcional pela tecnologia lítica."
    },

    # =========================================================================
    # NÍVEL DIFÍCIL (Questões 41 a 60) — 3+ passos, resolução em Etapa 1 e Etapa 2
    # =========================================================================
    {
        "enunciado": "Em duas populações de uma planta com flores que habitam ilhas vizinhas, indivíduos com flores roxas cruzam artificialmente em estufa gerando sementes. Contudo, em 95% dos casos, o tubo polínico arrebenta antes de alcançar o óvulo em virtude de incompatibilidade enzimática do estilete. Nos 5% de cruzamentos onde o embrião se forma, a planta resultante é completamente estéril por irregularidade cromossômica. Sob a taxonomia evolutiva, quais barreiras operam respectivamente?",
        "correta": "Barreira pré-zigótica (isolamento gamético) primária e barreira pós-zigótica (esterilidade do híbrido) secundária.",
        "distratores": [
            "Barreira pré-zigótica ecológica e barreira pré-zigótica mecânica exclusivamente.",
            "Barreira pós-zigótica de inviabilidade embrionária e barreira pré-zigótica temporal.",
            "Isolamento puramente geográfico sem qualquer barreira biológica reprodutiva interna.",
            "Reforço etológico mediado por polinizadores e colapso de gerações avançadas F2."
        ],
        "res": "- **Etapa 1:** Analisar o primeiro bloqueio: o tubo polínico não fertiliza o óvulo por falha de crescimento no estilete; como o evento impede a união dos gametas e a formação do zigoto, trata-se de barreira pré-zigótica do tipo gamético.\n- **Etapa 2:** Analisar o segundo evento: quando a barreira pré-zigótica é vencida, forma-se o zigoto híbrido; este gera planta adulta viável, mas estéril na meiose, caracterizando barreira pós-zigótica de esterilidade do híbrido, consolidando o isolamento reprodutivo completo."
    },
    {
        "enunciado": "Considere um modelo genético de incompatibilidade pós-zigótica: uma linhagem ancestral tem genótipo AABB. Ao sofrer separação geográfica em duas populações, a linhagem 1 fixa o alelo mutante 'a' (gerando aaBB) e a linhagem 2 fixa o alelo mutante 'b' (gerando AAbb). Nenhum dos novos alelos causa prejuízo em seus genomas de origem. Todavia, quando indivíduos das duas populações se reencontram e cruzam, a prole híbrida heterozigota (AaBb) é completamente inviável. Como o modelo explica a inviabilidade?",
        "correta": "Epistasia negativa desarmônica entre os alelos 'a' e 'b', que nunca foram testados juntos pela seleção natural durante a divergência alopátrica.",
        "distratores": [
            "Mutações cromossômicas massivas que ocorrem instantaneamente no momento da fecundação do óvulo.",
            "Perda imediata de todos os genes de RNA transportador herdados pelo gameta materno.",
            "Ação de vírus bacteriófagos presentes na água que infectam exclusivamente embriões heterozigotos.",
            "Duplicação semiconservativa descontrolada do cariótipo diploide em todas as células embrionárias."
        ],
        "res": "- **Etapa 1:** Compreender a evolução em alopatria independente: o alelo 'a' evoluiu e funcionou perfeitamente em harmonia com o alelo 'B'; simultaneamente, o alelo 'b' evoluiu e harmonizou-se com 'A'.\n- **Etapa 2:** Analisar a interação epistática no híbrido: no genoma híbrido AaBb, os alelos 'a' e 'b' encontram-se pela primeira vez na história evolutiva; se os produtos de 'a' e 'b' forem mutuamente incompatíveis (epistasia negativa), ocorre colapso ontogenético e inviabilidade híbrida sem que nenhum dos alelos tenha sido deletério isoladamente."
    },
    {
        "enunciado": "A análise filogenética de sequências completas de DNA mitocondrial de milhares de mulheres ao redor do globo revelou que a coalescência de todas as linhagens mitocondriais humanas converge para uma população ancestral feminina que viveu na África há cerca de 150.000 a 200.000 anos ('Eva Mitocondrial'). A principal justificativa biológica para o uso do DNA mitocondrial nessa reconstrução filogeográfica reside em:",
        "correta": "Sua herança estritamente materna sem recombinação meiótica aliada a uma taxa de mutação relativamente constante e acelerada.",
        "distratores": [
            "Sua capacidade de realizar crossing-over com os cromossomos sexuais X e Y durante a ovogênese.",
            "Seu tamanho gigantesco contendo mais de três bilhões de pares de bases nitrogenadas nitrogenadas.",
            "Sua ausência completa em homens, sendo sintetizado exclusivamente nos ovários maduros femininos.",
            "Seu papel como enzima proteica que catalisa a digestão de amido no trato intestinal humano."
        ],
        "res": "- **Etapa 1:** Analisar as propriedades moleculares do mtDNA: o DNA mitocondrial é circular, transmitido quase que exclusivamente pelo citoplasma do ovócito materno (herança matrilinear unilinear) e não sofre recombinação homóloga meiótica.\n- **Etapa 2:** Concluir sobre o rastreamento filogenético: como as alterações acumuladas decorrem unicamente de mutações ao longo das gerações sucessivas, o acúmulo de substituições de bases funciona como um relógio molecular genealógico preciso, cujas raízes mais profundas e diversas situam-se no continente africano."
    },
    {
        "enunciado": "Duas espécies de insetos crípticos habitam a mesma mata e exibem anatomia idêntica. Em laboratório, produzem híbridos férteis em câmara escura. Contudo, na natureza, machos de uma espécie exibem reflexos esmeralda e cortejam fêmeas ao meio-dia na copa das árvores, enquanto a outra corteja ao crepúsculo no solo com feromônio específico. Sob a taxonomia evolutiva, conclui-se que:",
        "correta": "Trata-se de duas espécies biológicas válidas e distintas mantidas isoladas por barreiras pré-zigóticas (ecológica, temporal e etológica).",
        "distratores": [
            "Constituem uma única espécie biológica imperfeita que está em processo de degeneração genômica.",
            "São híbridos artificiais clonados que perderam a capacidade de realizar transcrição de RNAm.",
            "Pertencem à mesma espécie porque produzem descendência fértil quando forçados em laboratório.",
            "Não podem ser classificadas cientificamente até que sofram mutações induzidas por radiação gama."
        ],
        "res": "- **Etapa 1:** Avaliar o critério em condições naturais: o conceito biológico de Mayr enfatiza o isolamento reprodutivo em condições naturais de vida silvestre, e não em confinamentos forçados de laboratório.\n- **Etapa 2:** Analisar a barreira na natureza: a presença de isolamento de hábitat (copa vs solo), temporal (meio-dia vs crepúsculo) e etológico (visual vs feromonal) impede o fluxo gênico efetivo na mata; portanto, as populações são entidades evolutivas independentes e espécies biológicas autênticas."
    },
    {
        "enunciado": "Uma planta silvestre diploide (espécie X, 2n = 14) cruza acidentalmente com outra espécie afim (espécie Y, 2n = 16), gerando um indivíduo híbrido Z. Durante o desenvolvimento reprodutivo da planta Z, ocorre um erro meiótico com duplicação espontânea de todo o conjunto de cromossomos (alopoliploidia), restaurando a fertilidade. Qual é o número de cromossomos celulares diploides (2n) da nova espécie tetraploide gerada e qual é o seu status reprodutivo com as espécies parentais?",
        "correta": "2n = 30 cromossomos; é reprodutivamente isolada de ambas as espécies parentais, constituindo especiação simpátrica instantânea.",
        "distratores": [
            "2n = 15 cromossomos; é plenamente fértil com a espécie X e estéril com a espécie Y.",
            "2n = 60 cromossomos; perdeu a capacidade de realizar fotossíntese e síntese de clorofila.",
            "2n = 14 cromossomos; fundiu-se de volta ao genoma da espécie X por retrocruzamento.",
            "2n = 28 cromossomos; depende exclusivamente de reprodução assexuada por brotamento de gemas."
        ],
        "res": "- **Etapa 1:** Calcular os conjuntos cromossômicos: a espécie X produz gameta n = 7; a espécie Y produz gameta n = 8. O híbrido F1 inicial contém 7 + 8 = 15 cromossomos desemparelhados (estéril).\n- **Etapa 2:** Analisar a duplicação alopoliploide: com a duplicação genômica, cada cromossomo passa a ter um homólogo idêntico para parear na meiose (2n = 2*15 = 30 cromossomos). A planta resultante produz gametas viáveis (n = 15), mas ao cruzar com as parentais (n = 7 ou 8) geraria prole triploide estéril, concretizando especiação simpátrica instantânea."
    },
    {
        "enunciado": "A hipótese do tecido caro ('expensive-tissue hypothesis'), formulada por Aiello e Wheeler para explicar as pressões metabólicas na evolução dos hominídeos, postula que o aumento marcante do cérebro no gênero Homo só foi energeticamente viável porque foi acompanhado simultaneamente por:",
        "correta": "Uma redução compensatória do tamanho do trato gastrointestinal, viabilizada pelo consumo de carnes e alimentos cozidos de alta densidade calórica.",
        "distratores": [
            "Um aumento colossal do tamanho do estômago fermentador de folhas e celulose crua.",
            "A eliminação da circulação sanguínea encefálica durante o sono para poupar glicose celular.",
            "A interrupção de toda a atividade muscular esquelética durante os períodos de vigília diurna.",
            "O desenvolvimento de respiração anaeróbica lática contínua em todos os neurônios corticais."
        ],
        "res": "- **Etapa 1:** Avaliar os custos metabólicos relativos: tanto o cérebro quanto o trato digestório são tecidos metabolicamente caros em consumo basal de oxigênio e calorias por grama de tecido.\n- **Etapa 2:** Aplicar a hipótese evolutiva: cérebros grandes exigem suprimento maciço de glicose; a transição dietética para carnes, gorduras e alimentos processados pelo fogo reduziu o esforço digestivo, permitindo a atrofia relativa dos intestinos volumosos e liberando cota energética para a expansão cerebral do gênero Homo."
    },
    {
        "enunciado": "Estudos genômicos comparativos entre o ser humano e o chimpanzé revelaram que a divergência fenotípica extrema entre as duas espécies (cérebro triplicado, postura bípede, linguagem articulada e ausência de pelagem densa) não decorre primordialmente de grandes discrepâncias no catálogo de proteínas codificadas, mas sim de:",
        "correta": "Mutações em elementos reguladores cis-transcricionais (promotores e enhancers) que alteraram a intensidade, o tempo (heterocronia) e a localização da expressão de genes conservados.",
        "distratores": [
            "A presença de um código genético completamente diferente que não utiliza ribossomos para tradução.",
            "A perda total de todos os íntrons e éxons nos genes de desenvolvimento embrionário dos símios.",
            "A inexistência de divisão celular por mitose nos tecidos de chimpanzés em estado selvagem.",
            "O fato de os humanos possuírem DNA mitocondrial derivado diretamente de células vegetais."
        ],
        "res": "- **Etapa 1:** Analisar a identidade de sequências codificantes: humanos e chimpanzés compartilham cerca de 98,8% de identidade nas regiões proteicas codificadoras de seus genomas.\n- **Etapa 2:** Explicar a morfogênese diferencial: o contraste fenotípico advém da regulação da expressão gênica no espaço e no tempo de desenvolvimento (modificações em enhancers e promotores de genes mestre do desenvolvimento, como o gene *FOXP2* e enhancers encefálicos), sustentando a tese de que a evolução morfológica opera prioritariamente por rewiring regulador."
    },
    {
        "enunciado": "Em uma faixa de contato entre duas espécies de grilos, surgem híbridos com baixa fertilidade. Ao longo de 50 gerações, machos da espécie A desenvolveram cantos nupciais com frequência de pulsos contrastante em relação à espécie B apenas na zona de contato, evitando acasalamentos errôneos, enquanto em áreas alopátricas os cantos permaneceram semelhantes. Esse fenômeno evolutivo constitui:",
        "correta": "Deslocamento de caracteres reprodutivos gerado pelo reforço da barreira pré-zigótica.",
        "distratores": [
            "Especiação simpátrica instantânea induzida por poliploidia dos cromossomos sexuais.",
            "Efeito fundador que eliminou a capacidade auditiva de todas as fêmeas da zona híbrida.",
            "Convergência adaptativa que transforma espécies distintas em uma mesma linhagem biológica.",
            "Deriva genética estocástica pura que atua sem qualquer interferência da seleção natural."
        ],
        "res": "- **Etapa 1:** Identificar o custo reprodutivo: como os híbridos têm baixa fertilidade (inviabilidade pós-zigótica), acasalar com a outra espécie desperdiça gametas e reduz o sucesso reprodutivo.\n- **Etapa 2:** Analisar a consequência seletiva: na área de simpatria (zona híbrida), a seleção favorece indivíduos com cantos e preferências bem contrastantes para evitar cópulas errôneas (deslocamento de caracteres reprodutivo/reforço); nas áreas alopátricas sem risco de hibridização, o canto permanece na sua forma ancestral conservada."
    },
    {
        "enunciado": "O canal de parto da pelve feminina da espécie Homo sapiens exibe uma conformação anatômica complexa que exige rotações cefálicas do bebê durante o nascimento, processo denominado 'dilema obstétrico'. Qual combinação de vetores evolutivos antagônicos forjou essa restrição biomecânica?",
        "correta": "A seleção por bipedismo eficiente (que restringiu a largura da pelve para manter estabilidade mecânica) versus a seleção pela encefalização fetal acelerada (cérebros grandes ao nascer).",
        "distratores": [
            "A seleção por natação em águas profundas versus a necessidade de produzir ovos com casca calcária.",
            "A necessidade de correr em quatro apoios versus a atrofia total da musculatura glútea das mães.",
            "A eliminação das articulações da cintura pélvica versus o alongamento dos ossos das costelas.",
            "O espessamento das paredes uterinas estimulado pelo uso prolongado de calçados de couro rígido."
        ],
        "res": "- **Etapa 1:** Analisar a exigência mecânica da bipedestação: a eficiência biomecânica ao caminhar e correr exige uma cintura pélvica compacta, estreita e com acetábulos próximos para evitar balanço excessivo do tronco.\n- **Etapa 2:** Analisar a restrição obstétrica: em sentido oposto, a expansão encefálica da linhagem Homo exigiu a passagem de recém-nascidos com crânios volumosos; o equilíbrio adaptativo forjou o parto rotacional humano e a necessidade de que os bebês nasçam precocemente (altricialidade secundária) com grande desenvolvimento pós-natal."
    },
    {
        "enunciado": "O gene FOXP2 é frequentemente apelidado de 'gene da fala e linguagem'. Análises de DNA antigo do fóssil de neandertal revelaram que os neandertais compartilhavam com os humanos modernos exatamente as mesmas duas substituições de aminoácidos exclusivas no gene FOXP2 (em relação aos chimpanzés). O que esse achado paleogenômico implica sobre a evolução da linguagem articulada?",
        "correta": "As mutações que aperfeiçoaram os circuitos neurais e motores do gene FOXP2 surgiram no ancestral comum de humanos e neandertais antes da separação de suas linhagens.",
        "distratores": [
            "Os neandertais aprenderam a falar ouvindo transmissões de rádio emitidas por humanos modernos.",
            "O gene FOXP2 não participa de circuitos motores orofaciais nem de circuitos neurais da linguagem.",
            "A linguagem humana foi copiada de baleias e golfinhos durante cruzamentos em costas marítimas.",
            "Os chimpanzés perderam o gene FOXP2 de seus genomas por deleção completa de seus cromossomos."
        ],
        "res": "- **Etapa 1:** Compreender a função do *FOXP2*: codifica um fator de transcrição essencial para o controle motor fino da musculatura da laringe e boca, além de circuitos cerebrais ligados à sintaxe e linguagem.\n- **Etapa 2:** Inferir a cronologia filogenética: como as duas mutações diagnósticas estão presentes tanto no *Homo sapiens* quanto no *Homo neanderthalensis*, elas devem ter evoluído no ancestral comum de ambas as linhagens (como o *Homo heidelbergensis*) há mais de 500.000 anos, indicando que capacidades básicas de vocalização articulada antecedem a emergência do homem anatomicamente moderno."
    },
    {
        "enunciado": "Borboletas da espécie Heliconius exibem especiação simpátrica: machos com asas listradas evitam copular com fêmeas pontilhadas e vice-versa. Cruzamentos revelam que o gene do padrão alar (optix) é o mesmo que determina a preferência de cortejo visual dos machos. Na genética evolutiva, um gene único que controla tanto a adaptação ecológica quanto o reconhecimento nupcial é denominado:",
        "correta": "Traço mágico ('magic trait').",
        "distratores": [
            "Gene de efeito letal recessivo.",
            "Plasmídeo recombinante facultativo.",
            "Pseudogene inativo mitocondrial.",
            "Cístron de parada de tradução."
        ],
        "res": "- **Etapa 1:** Compreender a barreira teórica clássica da especiação simpátrica: se a adaptação ecológica e a escolha de parceiro dependerem de locos gênicos distintos, a recombinação meiótica (crossing-over) desfaz a associação entre os alelos, impedindo o isolamento reprodutivo.\n- **Etapa 2:** Definir o 'magic trait': quando um mesmo gene (pleiotropia) ou genes estreitamente ligados controlam simultaneamente a característica sob seleção ecológica (mimetismo das asas) e o sinal de reconhecimento pré-zigótico (escolha da parceira), a barreira à recombinação é eliminada, impulsionando a especiação simpátrica com grande eficiência."
    },
    {
        "enunciado": "O conceito de 'altricialidade secundária' refere-se ao fato de os bebês humanos nascerem notavelmente indefesos, fisiologicamente prematuros e neurologicamente incompletos em comparação com os filhotes de chimpanzés e gorilas. Qual a causa evolutiva e a consequência cultural desse fenômeno na história do Homo sapiens?",
        "correta": "Causa: a limitação física da pelve materna bípede que obriga o cérebro a crescer no ambiente pós-natal; Consequência: prolongado período de infância que favoreceu intensa aprendizagem social e cooperação familiar grupal.",
        "distratores": [
            "Causa: a ausência de cálcio nos ossos fetais; Consequência: a incapacidade definitiva de caminhar ereto na vida adulta.",
            "Causa: a infecção crônica por bactérias no útero; Consequência: a perda da fala articulada em todas as populações.",
            "Causa: a seleção contra o bipedismo na infância; Consequência: a necessidade de viver em árvores até a maturidade.",
            "Causa: a carência de proteínas na placenta; Consequência: o atrofiamento do sistema nervoso central de recém-nascidos."
        ],
        "res": "- **Etapa 1:** Compreender a restrição anatômica: se o cérebro humano completasse seu crescimento dentro do útero, a cabeça do bebê não conseguiria atravessar o canal de parto estreito moldado pela bipedestação materna.\n- **Etapa 2:** Analisar o impacto social: como nascemos com o encéfalo em rápida expansão fora do útero, os bebês necessitam de cuidados paternos e grupais estendidos por anos; essa vulnerabilidade ampliou os laços de cooperação coletiva, transmissão cultural de linguagem e plasticidade comportamental única da nossa espécie."
    },
    {
        "enunciado": "A análise citogenética de hibridização in situ fluorescente (FISH) revela que os cromossomos 2p e 2q dos chimpanzés compartilham padrões de bandas idênticos aos braços curto e longo do cromossomo 2 humano. O ponto central de junção no cromossomo 2 humano apresenta sequências repetitivas de telômeros voltadas umas contra as outras (TTAGGG e CCCTAA) e traços de um segundo centrômero inativo. Essas evidências comprovam de maneira categórica que:",
        "correta": "O cromossomo 2 humano originou-se pela fusão telomérica ponta-a-ponta de dois cromossomos acrocêntricos ancestrais presentes nos grandes primatas.",
        "distratores": [
            "Os chimpanzés perderam metade de seu cariótipo por digestão enzimática de suas células reprodutoras.",
            "O ser humano descende diretamente de bactérias que fundiram seus plasmídeos no solo da África.",
            "Os primatas hominídeos surgiram por clonagem celular sintética em laboratórios pré-históricos.",
            "As sequências de telômeros humanos são idênticas às fitas de RNA mensageiro de vírus envelopados."
        ],
        "res": "- **Etapa 1:** Analisar a discrepância cromossômica: grandes símios possuem 24 pares de cromossomos (2n = 48) e humanos possuem 23 pares (2n = 46), exigindo uma explicação meiótica precisa.\n- **Etapa 2:** Examinar as marcas moleculares: a presença de telômeros vestigiais no meio do cromossomo (e não nas pontas) e de um centrômero remanescente inativado documenta a fusão física exata de dois cromossomos ancestrais, confirmando o parentesco filogenético singular entre humanos e grandes macacos."
    },
    {
        "enunciado": "Peixes de uma espécie foram criados por 30 gerações em dois tanques (fundo arenoso claro e fundo rochoso escuro). Ao final, indivíduos de fundo claro cruzavam preferencialmente entre si, e peixes de fundo escuro faziam o mesmo. Sob iluminação vermelha monocromática (que anula o contraste visual), o acasalamento ocorria totalmente ao acaso. Conclui-se que:",
        "correta": "A seleção adaptativa de coloração gerou isolamento pré-zigótico etológico dependente de pistas visuais de cortejo nupcial.",
        "distratores": [
            "As populações desenvolveram esterilidade pós-zigótica meiótica irreversível em seus gametas.",
            "Os peixes sofreram inviabilidade ontogenética embrionária em virtude da ausência de luz azul.",
            "Ocorreu especiação alopátrica instantânea por duplicação do número total de cromossomos.",
            "A luz monocromática transformou o DNA dos peixes em moléculas lineares de peptídeos puros."
        ],
        "res": "- **Etapa 1:** Analisar o comportamento sob luz normal: a preferência nupcial seletiva baseia-se no reconhecimento de padrões visuais contrastantes moldados pela adaptação ao ambiente dos tanques (isolamento comportamental/etológico).\n- **Etapa 2:** Interpretar a anulação da barreira sob luz monocromática: como o acasalamento torna-se aleatório (panmítico) quando a pista visual é mascarada, comprova-se que não existem barreiras mecânicas, gaméticas ou pós-zigóticas consolidadas, demonstrando que o isolamento comportamental incipiente foi o primeiro estágio da especiação."
    },
    {
        "enunciado": "A descoberta fóssil de Homo floresiensis ('o Hobbit') na ilha de Flores, na Indonésia, com indivíduos adultos medindo cerca de 1 metro de altura e volume encefálico de 400 cm³ datados de cerca de 60.000 anos, é explicada evolutivamente pelo fenômeno de:",
        "correta": "Nanismo insular adaptativo, no qual a escassez de recursos alimentares e a ausência de grandes predadores em ilhas favorecem tamanhos corporais reduzidos.",
        "distratores": [
            "Microcefalia congênita patológica causada por infecção viral transmitida por mosquitos urbanos.",
            "Herança lamarckista de perda de estatura provocada pelo hábito repetido de se esconder em fendas de rochas.",
            "Clonagem de embriões de chimpanzés transportados por embarcações marítimas polinésias.",
            "Atrofia meiótica induzida por radiação gama emanada de meteoritos que caíram na ilha."
        ],
        "res": "- **Etapa 1:** Compreender a ecologia de ilhas: ecossistemas insulares impõem severas restrições calóricas e espaço geográfico limitado, com ausência de grandes predadores carnívoros de topo.\n- **Etapa 2:** Aplicar a regra de Foster (nanismo insular): em populações de grandes mamíferos isoladas em ilhas, indivíduos menores necessitam de menos alimento, água e abrigo, sofrendo seleção positiva que reduz progressivamente o tamanho corporal ao longo das gerações sem comprometer a viabilidade da espécie."
    },
    {
        "enunciado": "A árvore filogenética da família Hominidae (grandes primatas) construída a partir de dados genômicos comparativos estabelece que o grupo-irmão evolutivo mais próximo do ser humano moderno é:",
        "correta": "O gênero Pan (compreendendo o chimpanzé comum Pan troglodytes e o bonobo Pan paniscus).",
        "distratores": [
            "O gênero Gorilla (gorila-do-ocidente e gorila-do-oriente).",
            "O gênero Pongo (orangotangos de Bornéu e Sumatra).",
            "A família Hylobatidae (gibões e siamangues da Ásia).",
            "O gênero Macaca (macacos rhesus e babuínos do Velho Mundo)."
        ],
        "res": "- **Etapa 1:** Analisar a divergência dos nós filogenéticos: orangotangos divergiram há ~14 milhões de anos; gorilas divergiram há ~8 a 9 milhões de anos.\n- **Etapa 2:** Identificar o último ancestral comum compartilhado: a linhagem que originou o homem e a que originou os chimpanzés divergiram entre 6 e 7 milhões de anos atrás; portanto, os chimpanzés e bonobos são os parentes vivos filogeneticamente mais próximos da nossa espécie (*Homo sapiens*)."
    },
    {
        "enunciado": "O crânio do fóssil Sahelanthropus tchadensis ('Toumaï'), descoberto no Chade com idade estimada entre 6 e 7 milhões de anos, é considerado por paleoantropólogos como um dos primeiros registros da linhagem hominínea logo após a separação da linhagem dos chimpanzés porque apresenta:",
        "correta": "Forame magno posicionado anteriormente na base craniana indicando postura bípede, associado a dentes caninos pequenos e não projetados.",
        "distratores": [
            "Encéfalo gigante de 1.600 cm³ associado a mandíbula sem dentes incisivos.",
            "Queixo pontiagudo perfeitamente vertical idêntico ao do Homo sapiens moderno.",
            "Estrutura óssea com asas adaptadas para o voo planado sobre a vegetação florestal.",
            "Ausência de ossos frontais e parietais com cérebro exposto diretamente ao sol."
        ],
        "res": "- **Etapa 1:** Avaliar a cronologia da divergência: a datação de ~7 milhões de anos coincide perfeitamente com a janela temporal predita pelos relógios moleculares para o ancestral comum homem-chimpanzé.\n- **Etapa 2:** Analisar os caracteres derivados (sinapomorfias): a anteriorização do forame magno na base do crânio atesta locomoção bípede habitual, e os caninos reduzidos com desgaste apical confirmam o status basal desse espécime na linhagem hominínea."
    },
    {
        "enunciado": "A teoria da coalescência em genética de populações demonstra que a diversidade genética entre populações humanas nativas da África é significativamente maior do que toda a diversidade genética combinada do restante da população global fora da África. Esse padrão empírico é a prova genômica mais robusta de que:",
        "correta": "A humanidade moderna originou-se na África e as populações não africanas descendem de um pequeno subconjunto migratório que passou por efeito fundador serial.",
        "distratores": [
            "As populações fora da África foram criadas simultaneamente de forma independente por anagênese.",
            "A taxa de mutação celular em africanos é dez milhões de vezes maior do que em europeus e asiáticos.",
            "Os seres humanos fora da África descendem exclusivamente de neandertais sem ancestrais africanos.",
            "As populações não africanas sofreram extinção de todos os seus cromossomos autossômicos."
        ],
        "res": "- **Etapa 1:** Analisar o efeito de amostragem na migração (efeito fundador serial): quando um pequeno contingente populacional migra de uma população-fonte ancestral, ele transporta apenas uma fração limitada da variabilidade genética original.\n- **Etapa 2:** Concluir sobre a origem africana: como a África abriga a maior riqueza e profundidade de linhagens genéticas humanas, ela representa a população ancestral original ('berço da humanidade'), da qual pequenas ondas migratórias dispersaram-se para o resto do planeta."
    },
    {
        "enunciado": "Em uma espécie de ave canora que ocupa uma cordilheira montanhosa contínua que circunda um deserto inóspito central, a população A cruza com B, B cruza com C, C cruza com D e D cruza com E. No entanto, quando as extremidades da distribuição geográfica (A e E) se sobrepõem no extremo sul da cordilheira, indivíduos de A e E comportam-se como espécies totalmente distintas e não intercruzam na natureza. Esse fenômeno biogeográfico e evolutivo é denominado:",
        "correta": "Espécie em anel (ring species).",
        "distratores": [
            "Especiação simpátrica por poliploidia vegetal.",
            "Efeito gargalo induzido por predadores carnívoros.",
            "Clonagem assexuada em ambientes desérticos.",
            "Divergência induzida por seleção artificial agrícola."
        ],
        "res": "- **Etapa 1:** Compreender a continuidade genealógica geográfica: ao longo do anel de montanhas, cada população adjacente troca genes com sua vizinha imediata, mantendo fluxo gênico contínuo passo a passo.\n- **Etapa 2:** Analisar o encontro dos terminais: ao longo do circuito geográfico completo, as divergências genéticas acumuladas atingem magnitude tão expressiva que, no ponto final de fechamento do anel onde A e E coabitam, o isolamento reprodutivo já está consolidado, demonstrando a especiação em tempo real."
    },
    {
        "enunciado": "A paleogenética revelou que hominídeos arcaicos (Homo sapiens, Neandertais e Denisovanos) não apenas divergiram a partir de um ancestral comum africano, mas voltaram a trocar genes em episódios recorrentes de introgressão fértil ao longo de centenas de milhares de anos. Diante dessa realidade empírica, a evolução humana recente é mais acuradamente retratada pela metáfora:",
        "correta": "De um rio trançado (braided stream) com múltiplos canais anastomíticos que se separam e voltam a se fundir ao longo do tempo.",
        "distratores": [
            "De uma linha reta perfeitamente contínua e imutável desde o início do universo.",
            "De uma escada rígida e linear em que cada espécie substitui imediatamente a anterior.",
            "De círculos fechados isolados que nunca compartilharam átomos com o meio ambiente.",
            "De uma árvore sem galhos constituída unicamente por um tronco único de madeira fossilizada."
        ],
        "res": "- **Etapa 1:** Desconstruir a visão unilinear simplista: a clássica 'marcha do progresso' (escada linear) é conceitualmente errônea porque múltiplas espécies de hominídeos coexistiram na mesma época geológica na Terra.\n- **Etapa 2:** Adotar o modelo reticulado moderno: como as linhagens hominíneas separaram-se e posteriormente trocaram genes adaptativos viáveis via hibridização antes da consolidação definitiva do isolamento pós-zigótico, a genealogia humana conforma uma rede ou 'rio trançado' de populações interconectadas."
    }
]

def gerar_markdown():
    letras = ["A", "B", "C", "D", "E"]
    linhas = []

    linhas.append("---")
    linhas.append('série: "Ensino Médio"')
    linhas.append('disciplina: "Biologia"')
    linhas.append('objeto_de_conhecimento: "Mecanismos de Especiação, Barreiras de Isolamento Reprodutivo (Pré e Pós-Zigóticas) e a Evolução dos Hominídeos (Bipedismo e a Linhagem do Gênero Homo)"')
    linhas.append('ebook_fonte: "em-bio-c55-obj1-especiacao-isolamento-reprodutivo-evolucao-humana.md"')
    linhas.append('habilidades: "EM13CNT201, EM13CNT202, EM13CNT301"')
    linhas.append("total_exercicios: 60")
    linhas.append("distribuicao:")
    linhas.append("  basico: 20")
    linhas.append("  intermediario: 20")
    linhas.append("  dificil: 20")
    linhas.append("---")
    linhas.append("")
    linhas.append("# Banco de Exercícios — Especiação, Isolamento Reprodutivo e Evolução Humana")
    linhas.append("")

    for idx, q in enumerate(raw_questoes, 1):
        if idx == 1:
            linhas.append("## Nível Básico (Questões 1-20)")
            linhas.append("")
        elif idx == 21:
            linhas.append("## Nível Intermediário (Questões 21-40)")
            linhas.append("")
        elif idx == 41:
            linhas.append("## Nível Difícil (Questões 41-60)")
            linhas.append("")

        if idx <= 20:
            dif = "basico"
        elif idx <= 40:
            dif = "intermediario"
        else:
            dif = "dificil"

        objeto = "Especiação: Isolamento Pré e Pós-Zigótico, Modelos Evolutivos e Evolução dos Hominídeos"
        tag = f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: EM13CNT201 | dificuldade: {dif} | objeto: {objeto} -->"
        linhas.append(tag)
        linhas.append(f"### Questão {idx:02d}")
        linhas.append("")
        linhas.append(q["enunciado"])
        linhas.append("")

        target_letra = letras[(idx - 1) % 5]
        target_idx = letras.index(target_letra)

        opts = [None] * 5
        opts[target_idx] = q["correta"]

        d_idx = 0
        for i in range(5):
            if i != target_idx:
                opts[i] = q["distratores"][d_idx]
                d_idx += 1

        for i, opt in enumerate(opts):
            l = letras[i].lower()
            linhas.append(f"{l}) {opt}")

        linhas.append("")
        linhas.append(f"**Gabarito:** {target_letra}")
        if idx <= 40:
            linhas.append(f"**Resolução:** {q['res']}")
        else:
            linhas.append("**Resolução Detalhada:**")
            linhas.append(q["res"])
        linhas.append("")

    linhas.append("## Referências")
    linhas.append("")
    linhas.append("1. AMABIS, José Mariano; MARTHO, Gilberto Rodrigues. *Biologia Moderna*. 1. ed. São Paulo: Moderna, 2016.")
    linhas.append("2. BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.")
    linhas.append("3. FUTUYMA, Douglas J.; KIRKPATRICK, Mark. *Evolução*. 4. ed. Porto Alegre: Artmed, 2021.")
    linhas.append("4. GOULD, Stephen Jay. *A Falsa Medida do Homem*. São Paulo: Martins Fontes, 2014.")
    linhas.append("5. LOPES, Sônia; ROSSO, Sergio. *Bio: Volume Único*. 3. ed. São Paulo: Saraiva, 2016.")
    linhas.append("6. MAYR, Ernst. *O Desenvolvimento do Pensamento Biológico*. Brasília: Editora UnB, 1998.")
    linhas.append("7. PÄÄBO, Svante. *O Homem de Neandertal: Em Busca dos Genomas Perdidos*. Rio de Janeiro: Record, 2015.")
    linhas.append("8. RIDLEY, Mark. *Evolução*. 3. ed. Porto Alegre: Artmed, 2006.")

    return "\n".join(linhas)

def auditar_qualidade():
    print("[INFO] Executando auditoria prévia de qualidade...")
    assert len(raw_questoes) == 60, f"Total de questões deve ser 60, mas obteve {len(raw_questoes)}"

    # Verificar comprimentos
    for i, q in enumerate(raw_questoes):
        num = i + 1
        if len(q["enunciado"]) > 500:
            print(f"[ALERTA] Enunciado Q{num} tem {len(q['enunciado'])} caracteres (> 500)!")
        if len(q["correta"]) > 250:
            print(f"[ALERTA] Correta Q{num} tem {len(q['correta'])} caracteres (> 250)!")
        for d in q["distratores"]:
            if len(d) > 250:
                print(f"[ALERTA] Distrator Q{num} tem {len(d)} caracteres (> 250)!")

        # Scaffolding em difíceis
        if num >= 41:
            if "- **Etapa 1:**" not in q["res"] or "- **Etapa 2:**" not in q["res"]:
                print(f"[FALHA] Q{num} difícil sem scaffolding de duas etapas!")

    # Verificar similaridade pairwise
    enunciados = [q["enunciado"] for q in raw_questoes]
    max_sim = 0
    par_max = ()
    for i in range(len(enunciados)):
        for j in range(i + 1, len(enunciados)):
            sim = difflib.SequenceMatcher(None, enunciados[i], enunciados[j]).ratio()
            if sim > max_sim:
                max_sim = sim
                par_max = (i + 1, j + 1)
    print(f"[INFO] Maior similaridade entre enunciados: {max_sim*100:.1f}% (Par Q{par_max[0]} vs Q{par_max[1]})")
    if max_sim > 0.60:
        print(f"[ALERTA] Similaridade pairwise de {max_sim*100:.1f}% excede 60%!")

def main():
    auditar_qualidade()

    conteudo_md = gerar_markdown()
    caminho_draft = r"C:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\temp_draft_bio_em_c55.md"
    caminho_final = r"content/medio/volume-unico/biologia/cap-55-especiacao-isolamento-reprodutivo-evolucao-humana/ebooks/em-bio-c55-obj1-especiacao-isolamento-reprodutivo-evolucao-humana-exercicios.md"

    with open(caminho_draft, "w", encoding="utf-8") as f:
        f.write(conteudo_md)
    print(f"[OK] Rascunho temporário gerado em: {caminho_draft}")

    cmd = [
        sys.executable,
        r"C:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\validador_educamob.py",
        caminho_draft,
        caminho_final
    ]

    print("[INFO] Executando validador_educamob.py...")
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    print(res.stdout)
    if res.stderr:
        print("[ERRO STDERR]", res.stderr)

    if res.returncode == 0:
        print("[SUCESSO] Capítulo 55 HOMOLOGADO com Exit Code 0!")
    else:
        print(f"[FALHA] Validador retornou código {res.returncode}")
        sys.exit(res.returncode)

if __name__ == "__main__":
    main()

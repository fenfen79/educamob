# -*- coding: utf-8 -*-
"""
Script de Geração e Homologação - Biologia Ensino Médio
Capítulo 59: Sucessão Ecológica e Biomas Brasileiros e Mundiais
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
        "enunciado": "A sucessão ecológica primária diferencia-se fundamentalmente da sucessão secundária porque tem início em:",
        "correta": "Substratos virgens e estéreis desprovidos de solo pré-formado e de matéria orgânica prévia.",
        "distratores": [
            "Áreas agrícolas recém-aradas com solos ricos em húmus fértil.",
            "Clareiras abertas na floresta pela queda natural de grandes árvores.",
            "Pastagens degradadas que sofreram queimadas superficiais anuais.",
            "Florestas maduras em estágio clímax de máximo equilíbrio biológico."
        ],
        "res": "A sucessão primária ocorre em áreas antes inabitadas sem solo formado (rochas nuas, lava vulcânica recém-resfriada, dunas móveis), exigindo lenta pedogênese."
    },
    {
        "enunciado": "Os organismos pioneiros por excelência que iniciam a colonização e o intemperismo biológico sobre rochas nuas (ecese primária) são:",
        "correta": "Líquens e musgos (briófitas).",
        "distratores": [
            "Árvores frondosas com raízes tabulares.",
            "Gramíneas forrageiras de crescimento rápido.",
            "Arbustos lenhosos com caules tortuosos.",
            "Plantas carnívoras de solos alagados."
        ],
        "res": "Líquens e musgos colonizam superfícies rochosas estéreis, secretando ácidos que desgastam o mineral e acumulam a primeira camada milimétrica de matéria orgânica."
    },
    {
        "enunciado": "O estágio final de estabilidade relativa, máxima complexidade estrutural e homeostase de uma sucessão ecológica é denominado:",
        "correta": "Comunidade clímax.",
        "distratores": [
            "Comunidade pioneira ou ecese.",
            "Comunidade serial intermediária.",
            "Ecotono de transição regional.",
            "Hotspot secundário de extinção."
        ],
        "res": "O clímax é o ápice da sucessão ecológica, caracterizado por equilíbrio entre produção e respiração (P ≈ R) e teias alimentares intrincadas."
    },
    {
        "enunciado": "Ao longo da transição ecológica entre a comunidade pioneira e a comunidade clímax, a biomassa total do ecossistema e a diversidade de espécies:",
        "correta": "Aumentam progressivamente até atingirem os valores máximos no clímax.",
        "distratores": [
            "Diminuem continuamente até se tornarem nulas na fase clímax.",
            "Permanecem perfeitamente inalteradas em todas as fases seriais.",
            "Oscilam caoticamente sem qualquer tendência direcional definida.",
            "Atingem o pico na ecese e caem drasticamente na floresta madura."
        ],
        "res": "Conforme a sucessão avança, o solo se aprofunda, permitindo o estabelecimento de plantas maiores e nichos variados, elevando a biomassa e a biodiversidade."
    },
    {
        "enunciado": "Em uma floresta madura em estágio clímax de equilíbrio ecológico, a relação entre a fotossíntese bruta (P) e a respiração total da comunidade (R) apresenta o seguinte comportamento:",
        "correta": "A produção aproxima-se da respiração (P ≈ R), resultando em Produtividade Primária Líquida próxima de zero (PPL ≈ 0).",
        "distratores": [
            "A produção supera em dez vezes a respiração total (P >> R), sobrando oxigênio líquido para a Terra.",
            "A respiração torna-se compulsoriamente nula porque as árvores adultas param de respirar à noite.",
            "A relação P/R atinge o valor zero em virtude da ausência completa de organismos fotossintetizantes.",
            "A respiração consome toda a biomassa fazendo a floresta encolher de tamanho a cada década."
        ],
        "res": "No clímax, praticamente toda a matéria orgânica produzida na fotossíntese é consumida pela respiração das árvores e dos decompositores do solo: P ≈ R, logo PPL ≈ 0."
    },
    {
        "enunciado": "O bioma ártico caracterizado por invernos glaciais longos, verão curto e presença de solo permanentemente congelado (permafrost) é a:",
        "correta": "Tundra.",
        "distratores": [
            "Taiga (Floresta Boreal).",
            "Floresta Temperada Decídua.",
            "Savana tropical.",
            "Pradaria de estepe."
        ],
        "res": "A tundra situa-se nas altas latitudes do Hemisfério Norte, com permafrost subsuperficial e vegetação rasteira de musgos, líquens e ciperáceas."
    },
    {
        "enunciado": "A Floresta Boreal (ou Taiga), que circunda o norte do Canadá e da Eurásia, é dominada fisionomicamente por florestas de:",
        "correta": "Coníferas (pinheiros e abetos) com folhas aciculares persistentes.",
        "distratores": [
            "Árvores caducifólias que perdem todas as folhas no verão seco.",
            "Palmeiras de babaçu adaptadas a solos alagadiços tropicais.",
            "Cactos suculentos dotados de metabolismo ácido das crassuláceas.",
            "Lianas e epífitas gigantescas típicas de florestas equatoriais."
        ],
        "res": "A taiga é caracterizada por coníferas perenifólias em forma de cone, com folhas em agulha (aciculares) e resinas que resistem ao congelamento e ao peso da neve."
    },
    {
        "enunciado": "As quatro estações do ano bem demarcadas e a presença de árvores caducifólias que perdem suas folhas no outono para tolerar o frio do inverno são típicas da:",
        "correta": "Floresta Temperada Decídua.",
        "distratores": [
            "Floresta Tropical Pluvial.",
            "Tundra ártica costeira.",
            "Savana africana.",
            "Caatinga sertaneja."
        ],
        "res": "As florestas temperadas caducifólias (carvalhos, faias) perdem a folhagem no outono (caducidade) para reduzir a perda de água por transpiração no inverno gelado."
    },
    {
        "enunciado": "O maior bioma brasileiro em extensão territorial, caracterizado por clima equatorial quente e úmido e densa floresta pluvial estratificada, é a:",
        "correta": "Amazônia.",
        "distratores": [
            "Caatinga.",
            "Cerrado.",
            "Mata Atlântica.",
            "Pantanal."
        ],
        "res": "A Amazônia ocupa quase metade do território brasileiro, abrigando a maior bacia hidrográfica e a maior biodiversidade de floresta pluvial tropical do planeta."
    },
    {
        "enunciado": "Na Amazônia, a vegetação florestal que ocupa áreas permanentemente inundadas pelas águas escuras de rios e igarapés é denominada:",
        "correta": "Mata de igapó.",
        "distratores": [
            "Mata de várzea.",
            "Mata de terra firme.",
            "Cerradão denso.",
            "Restinga litorânea."
        ],
        "res": "A mata de igapó permanece submersa o ano todo; a mata de várzea inunda-se periodicamente nas cheias e a mata de terra firme nunca inunda."
    },
    {
        "enunciado": "O Cerrado é frequentemente chamado de 'caixa d'água do Brasil' porque suas chapadas e relevos abrigam as nascentes e áreas de recarga de importantes bacias hidrográficas, tais como:",
        "correta": "Bacias do São Francisco, do Tocantins-Araguaia e do Paraná/Paraguai.",
        "distratores": [
            "Bacias exclusivas do Rio Nilo e do Rio Congo africano.",
            "Apenas bacias litorâneas temporárias do sertão semiárido nordestino.",
            "Bacia do Rio Yangtzé e rios glaciais do extremo norte do Ártico.",
            "Nenhuma bacia hidrográfica relevante possui nascentes no planalto central."
        ],
        "res": "O relevo e o sistema radicular profundo do Cerrado alimentam os aquíferos que nutrem 8 das 12 principais regiões hidrográficas do país."
    },
    {
        "enunciado": "O solo típico do Cerrado brasileiro caracteriza-se quimicamente por ser:",
        "correta": "Ácido, pobre em nutrientes minerais essenciais e rico em alumínio tóxico (Al³⁺).",
        "distratores": [
            "Alcalino, hipersalino e composto unicamente por rochas de carbonato de cálcio.",
            "Extremamente fértil, neutro e enriquecido com grandes depósitos de fósforo puro.",
            "Saturado de água o ano todo formando pântanos lamacentos sem oxigênio.",
            "Composto exclusivamente por cinzas vulcânicas recentes ricas em basalto."
        ],
        "res": "Os latossolos do Cerrado são antigos, intemperizados, ácidos e lixiviados, com saturação por alumínio (Al³⁺), exigindo calagem para a agricultura intensiva."
    },
    {
        "enunciado": "Os troncos e galhos tortuosos característicos de muitas árvores do Cerrado decorrem principalmente de:",
        "correta": "Toxicidade por alumínio no solo e queima periódica das gemas apicais pelo fogo, forçando brotações laterais.",
        "distratores": [
            "Ventos furiosos que sopram ininterruptamente em sentido horário durante todo o ano.",
            "Falta total de radiação solar luminosa no estrato das árvores adultas.",
            "Ataques contínuos de cupins que mastigam o xilema em formato helicoidal.",
            "Parasitismo obrigatório causado por cipós aclorofilados do solo úmido."
        ],
        "res": "O alumínio edáfico e o fogo que queima as gemas apicais induzem morte da ponta dos ramos e proliferação de gemas laterais, conferindo tortuosidade aos caules."
    },
    {
        "enunciado": "A Caatinga é um bioma singular por ser:",
        "correta": "O único bioma com distribuição geográfica exclusivamente brasileira no planeta.",
        "distratores": [
            "Uma floresta tropical úmida que recebe mais de 4.000 mm de chuva por ano.",
            "Um ecossistema polar dominado por pinheiros coníferas perenifólios.",
            "Uma planície alagável contínua compartilhada com o Paraguai e a Bolívia.",
            "Um deserto frio sem qualquer presença de vegetação ou animais vertebrados."
        ],
        "res": "A Caatinga é um patrimônio biológico 100% endêmico do Brasil, ocupando a maior parte da região semiárida do Nordeste."
    },
    {
        "enunciado": "Adaptações xerofíticas marcantes encontradas em plantas da Caatinga (como o mandacaru e o xique-xique) incluem:",
        "correta": "Folhas modificadas em espinhos, caules fotossintetizantes suculentos e metabolismo CAM de estômatos noturnos.",
        "distratores": [
            "Folhas largas e delgadas com alta taxa de transpiração estomática ao meio-dia.",
            "Ausência de raízes com absorção hídrica exclusiva pelas flores carnosas aéreas.",
            "Raízes respiratórias do tipo pneumatóforo adaptadas a lamas hipóxicas marinhas.",
            "Troncos ocos com tecidos de reserva de água doce congelada internamente."
        ],
        "res": "Plantas xerófitas da Caatinga reduzem folhas a espinhos para conter a transpiração, armazenam água em cladódios verdes suculentos e abrem estômatos à noite (CAM)."
    },
    {
        "enunciado": "A perda sazonal de folhas (caducifólia estival) apresentada pela vegetação arbustiva da Caatinga durante a estação seca tem como função adaptativa imediata:",
        "correta": "Reduzir drasticamente a perda de água por transpiração foliar nos meses de seca severa.",
        "distratores": [
            "Permitir que a planta absorva oxigênio gasoso diretamente pelos frutos caídos.",
            "Eliminar compulsoriamente os vírus patogênicos presentes na casca do caule.",
            "Aquecer o solo rochoso através da fermentação anaeróbica da serapilheira seca.",
            "Atrair aves marinhas polinizadoras para construírem ninhos sobre os ramos nus."
        ],
        "res": "Ao perder as folhas na estiagem, as plantas da Caatinga interrompem a transpiração estomática, conservando a pouca água retida em seus tecidos até as primeiras chuvas."
    },
    {
        "enunciado": "A Mata Atlântica e o Cerrado são internacionalmente categorizados como 'Hotspots de Biodiversidade' porque reúnem dois critérios cruciais:",
        "correta": "Altíssima riqueza de espécies e elevado grau de endemismo, associados a uma perda histórica superior a 70% de sua cobertura original.",
        "distratores": [
            "Temperaturas médias superiores a 50 graus Celsius e vulcanismo basáltico ativo permanente.",
            "Ausência completa de intervenção humana e florestas totalmente intocadas desde o início da Terra.",
            "Extinção total de todas as espécies de aves e mamíferos na primeira metade do século XX.",
            "Presença exclusiva de animais carnívoros gigantes de topo de cadeia trófica quaternária."
        ],
        "res": "O conceito de hotspot (Norman Myers) exige pelo menos 1.500 espécies de plantas endêmicas e perda de mais de 70% da vegetação primária nativa por degradação antrópica."
    },
    {
        "enunciado": "O Pantanal Mato-Grossense destaca-se como a maior planície de inundação contínua da Terra, cujo funcionamento ecológico é ditado por:",
        "correta": "Um pulso anual de inundação (alternância cíclica de períodos de cheia e vazante) que fertiliza os solos com sedimentos orgânicos.",
        "distratores": [
            "Geada permanente que mantém as lagoas congeladas durante dez meses seguidos.",
            "Marés oceânicas de água salgada que sobem os rios duas vezes ao dia da praia.",
            "Infiltração rápida que seca completamente todos os canais fluviais em 24 horas.",
            "Terremotos regulares que remodelam as bacias sedimentares a cada estação chuvosa."
        ],
        "res": "O pulso de inundação do Pantanal dita o ciclo reprodutivo de peixes e aves aquáticas, espalhando nutrientes e sustentando rica teia alimentar estuarino-paludosa."
    },
    {
        "enunciado": "O Pampa (ou Campos Sulinos), situado no extremo sul do Brasil, é caracterizado fisionomicamente por relevo de colinas suaves (coxilhas) dominado por:",
        "correta": "Campos contínuos de gramíneas forrageiras e pequenas matas ciliares nos vales.",
        "distratores": [
            "Florestas equatoriais estratificadas com árvores de sessenta metros de altura.",
            "Desertos rochosos de areia móvel com ausência total de cobertura vegetal herbácea.",
            "Tundras árticas com permafrost subsuperficial e musgos rasteiros sem sol.",
            "Manguezais hipersalinos dominados por árvores halófitas com rizóforos aéreos."
        ],
        "res": "O Pampa gaúcho é marcado por pastagens naturais de gramíneas sobre coxilhas onduladas sob clima subtropical, historicamente utilizado para pecuária bovina."
    },
    {
        "enunciado": "No planalto sul-brasileiro de clima subtropical com geadas frequentes, a fisionomia arbórea do dossel da Mata dos Pinhais destaca-se pela presença marcante da conífera nativa:",
        "correta": "Araucaria angustifolia (pinheiro-do-paraná).",
        "distratores": [
            "Pinus elliottii de origem norte-americana.",
            "Eucalyptus grandis da flora australiana.",
            "Hevea brasiliensis (seringueira amazônica).",
            "Rhizophora mangle dos manguezais costeiros."
        ],
        "res": "Araucaria angustifolia é a conífera símbolo do Sul do Brasil, caracterizada por copas em forma de taça ou candelabro que produzem pinhões ricos em amido."
    },

    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40) — 2 passos cognitivos e dinâmicas
    # =========================================================================
    {
        "enunciado": "Em uma duna de areia litorânea recém-formada pelas marés (sucessão primária), a colonização inicial por gramíneas fixadoras de dunas viabiliza o estabelecimento posterior de arbustos porque:",
        "correta": "As raízes das gramíneas estabilizam a areia móvel e a decomposição de suas folhas mortas enriquece o substrato com matéria orgânica e umidade.",
        "distratores": [
            "As gramíneas secretam toxinas amensalistas que atraem aves marinhas predadoras para a praia.",
            "As plantas pioneiras resfriam o ar ambiente congelando a areia da praia em pedra maciça.",
            "As gramíneas realizam fotossíntese utilizando sal marinho puro sem gastar energia luminosa.",
            "O vento marítimo cessa compulsoriamente após a germinação da primeira semente herbácea."
        ],
        "res": "A ecese pioneira altera o biótopo local: fixa o substrato instável, diminui a temperatura superficial e adiciona nutrientes húmicos, facilitando a entrada de espécies seriais."
    },
    {
        "enunciado": "A comparação entre a estrutura trófica de uma comunidade pioneira e de uma floresta clímax demonstra que, no clímax, os nichos ecológicos das espécies são:",
        "correta": "Mais estreitos e altamente especializados, minimizando a sobreposição competitiva direta na teia alimentar complexa.",
        "distratores": [
            "Muito mais amplos e generalistas do que nas espécies pioneiras de campo aberto.",
            "Perfeitamente idênticos para todas as espécies animais em virtude do calor estável.",
            "Limitados unicamente a organismos decompositores que habitam a copa das árvores.",
            "Independentes da disponibilidade de luz solar e da concentração de oxigênio do ar."
        ],
        "res": "Na maturidade do clímax, a alta riqueza de espécies impõe intensa seleção diversificadora, forçando a partição de nichos especializados que estabilizam teias intrincadas."
    },
    {
        "enunciado": "As raízes profundas (pivotantes ou axiais) das árvores do Cerrado, que atingem lençóis freáticos a mais de 10 metros de profundidade, garantem como adaptação ecofisiológica:",
        "correta": "A manutenção da transpiração e da fotossíntese foliar mesmo durante os meses mais severos da estação seca de inverno.",
        "distratores": [
            "A quebra meiótica de cromossomos somáticos para produzir brotamentos assexuados rápidos.",
            "A absorção direta de petróleo bruto das bacias sedimentares subterrâneas do planalto.",
            "A eliminação da necessidade de água celular durante todas as fases do ciclo biológico.",
            "A sustentação mecânica de árvores que crescem flutuando sobre pântanos aquáticos profundos."
        ],
        "res": "Muitas árvores do Cerrado não perdem as folhas na seca porque suas raízes profundas captam água no lençol subterrâneo perene, sustentando a transpiração no inverno seco."
    },
    {
        "enunciado": "As queimadas naturais de baixa intensidade que ocorrem historicamente no Cerrado no final da estação seca, provocadas por raios de tempestades secas, cumprem a função ecológica de:",
        "correta": "Promover a quebra de dormência de sementes, mineralizar nutrientes da palhada seca e estimular a floração de gramíneas e ervas nativas.",
        "distratores": [
            "Destruir definitivamente todas as raízes subterrâneas e transformar o solo em deserto de dunas.",
            "Exterminar todas as espécies de formigas e cupins que constroem ninhos subterrâneos.",
            "Eliminar compulsoriamente os microrganismos decompositores que vivem nos horizontes profundos.",
            "Fundir os troncos de árvores vizinhas transformando-as em colônias anatômicas articuladas."
        ],
        "res": "O Cerrado é ecossistema adaptado ao fogo natural: a quebra de dormência, a rebrota de xilopódios subterrâneos e a rápida reciclagem de cinzas dependem do fogo periódico."
    },
    {
        "enunciado": "A fisionomia do bioma Cerrado varia em um mosaico contínuo de gradiente de densidade vegetal que vai de formações campestres abertas até florestais densas. A sequência que expressa o aumento progressivo de biomassa arbórea é:",
        "correta": "Campo Limpo -> Campo Sujo -> Campo Cerrado -> Cerrado Sentido Restrito -> Cerradão.",
        "distratores": [
            "Cerradão -> Cerrado Sentido Restrito -> Campo Cerrado -> Campo Sujo -> Campo Limpo.",
            "Campo Limpo -> Cerradão -> Mata de Igapó -> Campo Sujo -> Manguezal estuarino.",
            "Cerrado Sentido Restrito -> Caatinga Arbórea -> Campo Limpo -> Restingas dunas.",
            "Campo Sujo -> Floresta Temperada -> Cerradão -> Estepe de coxilhas -> Tundra ártica."
        ],
        "res": "O gradiente do Cerrado vai de vegetação estritamente herbácea (Campo Limpo) até floresta densa contínua de dossel fechado (Cerradão), regulado por fertilidade do solo e fogo."
    },
    {
        "enunciado": "Em solos da Caatinga submetidos a irrigação artificial incorreta por inundação em clima semiárido quente com evaporação extrema, o grave problema ambiental edáfico que se instala frequentemente é:",
        "correta": "A salinização do solo, decorrente da rápida evaporação da água que faz com que sais minerais dissolvidos precipitem na camada superficial fértil.",
        "distratores": [
            "O congelamento imediato dos horizontes superficiais por resfriamento adiabático puro.",
            "A proliferação descontrolada de árvores coníferas da taiga que acidificam as lagoas.",
            "A liquefação completa do relevo rochoso com escorregamento de montanhas inteiras.",
            "A transformação espontânea de toda a matéria orgânica em metano gasoso comprimido."
        ],
        "res": "No semiárido, a taxa de evaporação supera a precipitação; a irrigação mal drenada puxa sais por capilaridade para a superfície, esterilizando o solo agrícola por salinização."
    },
    {
        "enunciado": "Os manguezais são ecossistemas de transição flúvio-marinha de importância ecológica global insubstituível porque atuam como:",
        "correta": "Berçários naturais e zonas de alimentação e reprodução para inúmeras espécies de peixes, crustáceos e moluscos de valor ecológico e econômico.",
        "distratores": [
            "Zonas industriais de resfriamento de turbinas nucleares sem qualquer vida silvestre associada.",
            "Florestas produtoras de sementes aladas que realizam dispersão por ventos estratosféricos polares.",
            "Áreas desprovidas de decompositores onde a matéria orgânica nunca sofre qualquer reciclagem mineral.",
            "Desertos salinos onde a fotossíntese de plantas é proibida pela alta turbidez da água salobra."
        ],
        "res": "Os manguezais sustentam teias marinhas costeiras: raízes escoras protegem larvas e alevinos contra grandes predadores, garantindo a reprodução da ictiofauna litorânea."
    },
    {
        "enunciado": "As raízes respiratórias verticais (pneumatóforos) com aberturas microscópicas de aeração (lenticelas) apresentadas pelo mangue-preto (Avicennia schaueriana) são uma adaptação para:",
        "correta": "Capturar oxigênio diretamente do ar atmosférico durante a maré baixa para nutrir o sistema radicular imerso no lodo anóxico.",
        "distratores": [
            "Absorver água salgada sob altíssima pressão hidrostática para resfriar as folhas ao sol.",
            "Prender crustáceos carnívoros no lodo para realizar digestão carnívora subterrânea.",
            "Eliminar todo o gás carbônico do ar impedindo o desenvolvimento do efeito estufa local.",
            "Manter a planta flutuando sobre a água salgada sem qualquer ponto de contato com o solo."
        ],
        "res": "O sedimento de manguezal é pobre em oxigênio (anóxico); os pneumatóforos crescem verticalmente para fora do lodo e absorvem O2 gasoso através de suas lenticelas."
    },
    {
        "enunciado": "A vegetação de Restinga, que se desenvolve sobre cordões arenosos litorâneos adjacentes às praias marítimas, exibe plantas com:",
        "correta": "Tolerância à salinidade da maresia, folhas coriáceas com cutículas cerosas espessas e sistemas radiculares extensos para fixar a areia seca.",
        "distratores": [
            "Troncos ocos que realizam quimiossíntese utilizando o iodo presente na brisa do mar.",
            "Folhas largas e moles desprovidas de estômatos que absorvem água por orvalho noturno puro.",
            "Caules gigantescos de mais de oitenta metros de altura que sombreiam o oceano aberto.",
            "Flores carnívoras gigantescas que capturam gaivotas e tartarugas marinhas adultas."
        ],
        "res": "A restinga enfrenta solo arenoso pobre, seca fisiológica, radiação intensa e vento salino (maresia), selecionando espécies com cutículas cerosas e raízes fixadoras."
    },
    {
        "enunciado": "A Mata dos Cocais é uma importante faixa de transição biogeográfica (ecotono) no Nordeste brasileiro situada entre:",
        "correta": "A Floresta Amazônica a oeste, a Caatinga a leste e o Cerrado ao sul, dominada por palmeiras como o babaçu e a carnaúba.",
        "distratores": [
            "A Tundra ártica do norte e as florestas coníferas temperadas do Canadá meridional.",
            "O Pantanal mato-grossense e as cordilheiras vulcânicas dos Andes equatoriais.",
            "Os pampas gaúchos do Rio Grande do Sul e as florestas de araucária de planalto.",
            "O deserto do Saara africano e as savanas subtropicais de Madagascar ocidental."
        ],
        "res": "A Mata dos Cocais (no Maranhão e Piauí) é um ecotono de transição entre Amazônia, Caatinga e Cerrado, onde o babaçu e a carnaúba sustentam o extrativismo vegetal regional."
    },
    {
        "enunciado": "O bioma Pampa no Rio Grande do Sul enfrenta grave ameaça de degradação ambiental por sobrepastoreio contínuo e introdução de monoculturas agrícolas sobre solos arenosos frágeis, processo denominado:",
        "correta": "Arenização (formação e expansão de areais no solo desprotegido).",
        "distratores": [
            "Eutrofização estratosférica das coxilhas.",
            "Glaciação quaternária de planície.",
            "Acidificação cárstica profunda de cavernas.",
            "Inversão térmica das copas florestais."
        ],
        "res": "A arenização ocorre no sudoeste do Pampa quando o pisoteio do gado e o cultivo desprotegem solos areníticos frágeis, que sofrem erosão eólica e hídrica formando areais estéreis."
    },
    {
        "enunciado": "O conceito bioclimático de 'Ecotono' define:",
        "correta": "Uma zona de transição e sobreposição ecológica entre dois ou mais biomas adjacentes, caracterizada por alta heterogeneidade ambiental e rica biodiversidade.",
        "distratores": [
            "O topo rochoso de uma montanha onde nenhuma planta consegue sobreviver ao frio polar.",
            "A profundidade oceânica abissal onde a luz solar nunca penetra na coluna d'água.",
            "Um ambiente estéril recém-criado por lavas de vulcões que não possui propágulos.",
            "A área interna central de uma floresta virgem totalmente desprovida de luz solar."
        ],
        "res": "Ecotonos são faixas de transição (como o Pantanal e a Mata dos Cocais) onde elementos florísticos e faunísticos de diferentes biomas coexistem em alta diversidade."
    },
    {
        "enunciado": "A alta estratificação vertical de uma Floresta Tropical Pluvial (como a Amazônia ou Mata Atlântica), dividida em sub-bosque, dossel e árvores emergentes, acarreta como vantagem estrutural para a comunidade:",
        "correta": "Maximização da interceptação da luz solar e criação de múltiplos micro-hábitats em diferentes alturas, elevando a riqueza de nichos ecológicos.",
        "distratores": [
            "Interrupção compulsória de toda a transpiração estomática das folhas dos estratos inferiores.",
            "Eliminação da ação de microrganismos decompositores que passam a habitar apenas a copa.",
            "Resfriamento do solo até valores abaixo de zero grau durante todas as noites de verão.",
            "Conversão de todas as árvores inferiores em vegetais parasitas que sugam seiva da casca."
        ],
        "res": "A estratificação em andares verticais distribui a luminosidade e a umidade em gradiente contínuo, multiplicando nichos para epífitas, aves, primatas e insetos em cada estrato."
    },
    {
        "enunciado": "No Cerrado, muitas plantas arbustivas possuem órgãos subterrâneos de reserva ricos em água e amido denominados 'xilopódios'. A função adaptativa primordial do xilopódio é:",
        "correta": "Garantir a rebrota rápida da planta logo após a passagem rápida do fogo ou durante estiagens prolongadas.",
        "distratores": [
            "Absorver oxigênio gasoso da atmosfera durante tempestades de verão chuvoso.",
            "Secretar toxinas ácidas que perfuram rochas graníticas para criar cavernas profundas.",
            "Manter a planta flutuando na água para evitar que as sementes afundem na lama.",
            "Transformar o pólen em sementes sem a necessidade de fecundação por polinizadores."
        ],
        "res": "Xilopódios são estruturas subterrâneas espessadas que protegem gemas dormentes contra o calor do fogo superficial e estocam água e nutrientes para a rebrota rápida."
    },
    {
        "enunciado": "O mandacaru (Cereus jamacaru) e outras cactáceas da Caatinga realizam o metabolismo fotossintético denominado CAM (Metabolismo Ácido das Crassuláceas). Esse mecanismo fisiológico confere economia hídrica porque:",
        "correta": "Abre os estômatos exclusivamente à noite para fixar CO2 em ácido málico nos vacúolos e fecha os estômatos durante o dia quente, evitando transpiração.",
        "distratores": [
            "Elimina a etapa fotoquímica da fotossíntese produzindo carboidratos sem usar luz solar.",
            "Absorve todo o carbono através das raízes profundas diretamente das rochas sedimentares.",
            "Transforma a água celular em cristais sólidos de gelo que impedem a perda de umidade.",
            "Utiliza a luz da lua para quebrar a molécula de água na face externa da casca do caule."
        ],
        "res": "Plantas CAM captam CO2 à noite (quando a umidade relativa é maior e a temperatura menor), armazenam em malato e fecham os estômatos de dia, minimizando a transpiração sob sol forte."
    },
    {
        "enunciado": "A Teoria dos Refúgios Pleistocênicos (formulada por Aziz Ab'Sáber e Paulo Vanzolini) sugere que, durante as eras glaciais do Pleistoceno, o clima na América do Sul tornou-se mais frio e seco, provocando:",
        "correta": "A retração das florestas pluviais em 'ilhas florestais' isoladas (refúgios) cercadas por vegetação aberta, impulsionando a especiação alopátrica de aves e répteis.",
        "distratores": [
            "A inundação completa de todo o continente sul-americano por água salgada do degelo polar.",
            "A conversão de toda a bacia amazônica em um manto contínuo de gelo permanente glacial.",
            "A extinção irreversível de todas as espécies de plantas vasculares e briófitas da biosfera.",
            "A transformação compulsória de animais carnívoros em organismos quimiossintetizantes do solo."
        ],
        "res": "Durante períodos glaciais secos, as florestas úmidas fragmentaram-se em refúgios isolados cercados por cerrados/caatingas; o isolamento genético nos refúgios acelerou a especiação neotropical."
    },
    {
        "enunciado": "Em uma floresta tropical sobre latossolo pobre, o desmatamento total com posterior queima da serapilheira e lavagem do solo pelas chuvas pesadas (lixiviação) impede a regeneração rápida da floresta porque:",
        "correta": "Elimina a fina camada superficial de matéria orgânica e micorrizas onde se concentravam quase todos os nutrientes do ecossistema.",
        "distratores": [
            "Estimula a fotossíntese de rochas basálticas profundas que bloqueiam as sementes pioneiras.",
            "Congela os horizontes subterrâneos impedindo a penetração de qualquer tipo de raiz arbórea.",
            "Faz com que as bactérias do solo se transformem em parasitas carnívoros de árvores adultas.",
            "Multiplica o teor de oxigênio do ar em dez vezes sufocando os animais polinizadores nativos."
        ],
        "res": "A fertilidade da floresta tropical reside na reciclagem biológica rápida da serapilheira; ao desmatar e queimar, os nutrientes são lavados pelas chuvas e o solo torna-se infértil."
    },
    {
        "enunciado": "Aves marinhas que nidificam em ilhas costeiras depositam fezes ricas em nitrogênio e fósforo no solo das ilhas. Esse transporte biológico de nutrientes minerais do mar para a terra exemplifica:",
        "correta": "Um elo bioenergético e biogeoquímico ativo que conecta a produtividade marinha aos ecossistemas terrestres litorâneos.",
        "distratores": [
            "Uma relação interespecífica puramente amensalista que esteriliza os solos das ilhas marinhas.",
            "Um fenômeno estocástico sem qualquer relevância para a ciclagem de matéria no planeta Terra.",
            "Uma sucessão primária invertida que transforma rochas férteis em depósitos de lavas vulcânicas.",
            "Um mecanismo que impede que as aves marinhas realizem respiração celular no ambiente costeiro."
        ],
        "res": "Aves marinhas ictiófagas alimentam-se no oceano e depositam guano em terra, transferindo toneladas de fósforo e nitrogênio do meio marinho para os ciclos continentais."
    },
    {
        "enunciado": "Em relação à vulnerabilidade ecológica e regeneração, por que uma floresta clímax tropical madura, quando sofre corte raso em grande extensão contínua, tem imensa dificuldade de recuperar sua condição original?",
        "correta": "Porque as sementes de espécies clímax são grandes, pouco longevas e dependem de sombra, solo estruturado e fauna dispersora especializada ausente na área desmatada.",
        "distratores": [
            "Porque as espécies clímax são organismos geneticamente modificados que só crescem em estufas fechadas.",
            "Porque o oxigênio da área desmatada é compulsoriamente transformado em monóxido de carbono tóxico.",
            "Porque os animais carnívoros passam a devorar todas as pedras e areias da bacia hidrográfica.",
            "Porque a gravidade terrestre deixa de atuar sobre as sementes em áreas desprovidas de dossel florestal."
        ],
        "res": "Espécies clímax produzem sementes umbrófilas recalcitrantes e dependem de dispersores animais e microclima sombreado; no descampado seco e ensolarado, apenas pioneiras r-estrategistas toleram o ambiente."
    },
    {
        "enunciado": "Na dinâmica da sucessão ecológica em um lago que recebe sedimentos gradativos ao longo de séculos, a sequência de estágios que culmina em uma floresta terrestre é:",
        "correta": "Lago límpido oligotrófico -> Pântano raso paludoso -> Brejo turfoso com arbustos -> Floresta madura de terra firme.",
        "distratores": [
            "Floresta madura -> Lago límpido -> Dunas arenosas móveis -> Tundra congelada ártica.",
            "Manguezal estuarino -> Geleira polar -> Taiga de coníferas -> Caatinga de cactos secos.",
            "Lago hipersalino -> Recife de corais pétreos -> Estepe de gramíneas -> Deserto seco.",
            "Mar aberto abissal -> Planície de inundação -> Campo limpo de cerrado -> Clareira secundária."
        ],
        "res": "A hidrossere (sucessão aquática) envolve assoreamento natural por sedimentos e matéria orgânica: o lago raso vira brejo/pântano e, com o acúmulo de solo consolidado, transiciona para floresta terrestre."
    },

    # =========================================================================
    # NÍVEL DIFÍCIL (Questões 41 a 60) — 3+ passos, resolução em Etapa 1 e Etapa 2
    # =========================================================================
    {
        "enunciado": "Um ecólogo monitorou uma pastagem abandonada em regeneração secundária. No 5º ano (comunidade pioneira), a PPB foi de 12.000 kcal/m²/ano e a respiração vegetal de 4.000 kcal/m²/ano. No 50º ano (floresta clímax), a PPB alcançou 28.000 kcal/m²/ano e a respiração somou 27.500 kcal/m²/ano. Qual foi a variação observada na Produtividade Primária Líquida (PPL)?",
        "correta": "A PPL caiu de 8.000 kcal/m²/ano no 5º ano para apenas 500 kcal/m²/ano no 50º ano (tendendo a zero no clímax).",
        "distratores": [
            "A PPL aumentou de 4.000 kcal/m²/ano para 28.000 kcal/m²/ano no estágio clímax da floresta.",
            "A PPL permaneceu estável em exatamente 12.000 kcal/m²/ano em ambos os estágios ecológicos.",
            "A PPL foi nula no 5º ano e atingiu valor infinito no 50º ano com a maturidade florestal.",
            "A PPL tornou-se negativa no 5º ano em virtude do consumo total de glicose pelas plantas pioneiras."
        ],
        "res": "- **Etapa 1:** Calcular a PPL no 5º ano (comunidade serial pioneira): PPL_5 = PPB - R = 12.000 - 4.000 = 8.000 kcal/m²/ano. A comunidade acumula muita biomassa nova por ano (P/R = 3,0).\n- **Etapa 2:** Calcular a PPL no 50º ano (comunidade clímax): PPL_50 = PPB - R = 28.000 - 27.500 = 500 kcal/m²/ano (P/R = 1,02 ≈ 1). Como a imensa biomassa da floresta consome quase toda a produção na respiração, a PPL residual cai drasticamente, tendendo a zero."
    },
    {
        "enunciado": "Na Amazônia, duas clareiras foram comparadas: Clareira A (aberta pela queda natural de uma árvore) e Clareira B (corte raso de 500 ha com queima repetida e gado por 15 anos). Após 10 anos de abandono, a Clareira A regenerou uma floresta secundária fechada, enquanto a B continuou tomada por capim invasor. Qual fator edáfico e ecológico explica a disparidade?",
        "correta": "A Clareira A conservou o solo fértil, o banco de sementes nativo e a chuva contínua de sementes da floresta ao redor; a Clareira B perdeu o banco de sementes, teve o solo compactado e ficou distante de fontes colonizadoras.",
        "distratores": [
            "A Clareira A recebeu radiação cósmica polar que transformou as gramíneas em árvores adultas.",
            "A Clareira B perdeu a ação da gravidade impedindo que as raízes penetrassem no horizonte mineral.",
            "A temperatura na Clareira A atingiu cem graus Celsius acelerando a respiração mitocondrial foliar.",
            "As árvores ao redor da Clareira B secretaram antibióticos gasosos letais para todas as plantas."
        ],
        "res": "- **Etapa 1:** Analisar o distúrbio na Clareira A: a clareira natural preservou a integridade da serapilheira, a rede de micorrizas, bancos de propágulos no solo e a proximidade imediata de árvores matrizes fontes de sementes.\n- **Etapa 2:** Analisar a degradação na Clareira B: o uso prolongado com fogo e gado destruiu o banco de sementes nativas, compactou o solo, lixiviou nutrientes e o isolamento espacial (efeito de borda distante) impediu a chegada de sementes florestais pesadas dispersadas por animais."
    },
    {
        "enunciado": "A Mata Atlântica cobria originalmente cerca de 1,3 milhão de km² da faixa costeira brasileira, estendendo-se do Rio Grande do Norte ao Rio Grande do Sul. Hoje, restam cerca de 12% de sua cobertura florestal original, fragmentada em milhares de pequenos capões isolados em meio a pastagens e cidades. Qual é a principal consequência genética e ecológica da fragmentação florestal severa sobre as populações de primatas endêmicos (como o mico-leão-dourado)?",
        "correta": "Interrupção do fluxo gênico entre subpopulações isoladas, provocando endocruzamento (consanguinidade), perda de variabilidade genética por deriva e aumento da mortalidade pelo efeito de borda.",
        "distratores": [
            "Multiplicação acelerada do tamanho da população por ausência completa de competição interespecífica.",
            "Conversão dos primatas em animais anfíbios que passam a respirar oxigênio dissolvido na lama.",
            "Crescimento de asas membranosas funcionais para voar de um fragmento para outro da floresta.",
            "Fusão meiótica de todos os cromossomos autossômicos em uma única molécula circular de DNA."
        ],
        "res": "- **Etapa 1:** Analisar a barreira física: a matriz de pastagem impede a locomoção de primatas arborícolas entre fragmentos, confinando grupos a efetivos populacionais minúsculos (N pequeno).\n- **Etapa 2:** Analisar os efeitos genéticos e ecológicos: populações pequenas sofrem deriva genética acelerada e endogamia, expondo alelos recessivos deletérios; somado ao efeito de borda (mais vento, ressecamento e predadores invasores), a viabilidade populacional colapsa sem corredores ecológicos."
    },
    {
        "enunciado": "A teoria da Biogeografia de Ilhas de MacArthur e Wilson é frequentemente aplicada por biólogos da conservação no planejamento de Unidades de Conservação (UCs). Para maximizar a preservação da biodiversidade e minimizar a taxa de extinção de espécies em uma paisagem fragmentada, o desenho ideal de uma reserva florestal deve priorizar:",
        "correta": "Uma única reserva de grande área contínua e formato compacto (circular), conectada a outras áreas protegidas por corredores ecológicos florestados.",
        "distratores": [
            "Dezenas de microfragmentos minúsculos com formatos estreitos e alongados sem qualquer conexão entre si.",
            "Reservas com a maior extensão de bordas expostas possível para permitir a entrada de ventos secos.",
            "Áreas localizadas compulsoriamente a mais de dez mil quilômetros de qualquer outra floresta nativa.",
            "Reservas circundadas por muros de concreto impermeáveis que impeçam o ciclo da água e o fluxo de ar."
        ],
        "res": "- **Etapa 1:** Analisar o princípio de área e forma: áreas grandes comportam populações viáveis maiores e reduzem a extinção estocástica; formatos compactos (circulares) minimizam a proporção de borda exposta à dessecação e invasões biológicas.\n- **Etapa 2:** Analisar a conectividade: corredores biológicos viabilizam o fluxo gênico e o deslocamento de animais entre reservas, prevenindo a depressão por endogamia e permitindo recolonizações."
    },
    {
        "enunciado": "No Cerrado, plantas do estrato herbáceo-arbustivo apresentam órgãos subterrâneos que concentram até 70% de toda a sua biomassa corporal viva abaixo da superfície do solo. Essa alocação prioritária de biomassa subterrânea confere como vantagens adaptativas combinadas:",
        "correta": "Proteção térmica contra o calor das queimadas superficiais e acesso perene à água estocada em horizontes profundos do solo.",
        "distratores": [
            "Capacidade de realizar fotossíntese subterrânea utilizando calor geotérmico do manto terrestre.",
            "Fuga de predadores carnívoros aéreos que não conseguem escavar solos ricos em argila.",
            "Absorção direta de nitrogênio atômico gasoso das correntes de ar que circulam no subsolo.",
            "Eliminação definitiva da necessidade de produzir sementes ou flores para a reprodução."
        ],
        "res": "- **Etapa 1:** Analisar o estresse do fogo: o fogo no Cerrado é rápido e atinge temperaturas letais na superfície aérea, mas poucos centímetros abaixo do solo a temperatura quase não oscila.\n- **Etapa 2:** Analisar o estresse hídrico: estocar água, amido e gemas em rizomas, bulbos e xilopódios profundos permite sobreviver ao fogo e à seca de inverno, rebrotando vigorosamente nas primeiras chuvas."
    },
    {
        "enunciado": "A Floresta de Araucárias no planalto meridional brasileiro é classificada como Floresta Ombrófila Mista em razão de:",
        "correta": "Apresentar a coexistência do pinheiro-do-paraná (gimnosperma conífera) no dossel superior com diversas espécies de angiospermas folhosas (como a imbuia e a erva-mate) no sub-bosque.",
        "distratores": [
            "Ser formada por uma mistura de árvores de manguezal salobro com cactos gigantescos da Caatinga.",
            "Apresentar metade de suas espécies realizando fotossíntese e metade quimiossíntese subterrânea.",
            "Ter sido criada artificialmente no século XIX através de clonagem em laboratórios europeus.",
            "Ser composta por árvores que mudam de espécie a cada estação do ano dependendo da temperatura."
        ],
        "res": "- **Etapa 1:** Compreender a etimologia ecológica: 'Ombrófila' indica afinidade por alta pluviosidade sem seca severa; 'Mista' indica a mescla de elementos florísticos contrastantes.\n- **Etapa 2:** Identificar os táxons dominantes: o dossel superior aberto é dominado por gimnospermas arcaicas (*Araucaria angustifolia*), enquanto os estratos intermediário e inferior são ricos em angiospermas dicotiledôneas (*Ocotea*, *Ilex paraguariensis*)."
    },
    {
        "enunciado": "Em um manguezal, a retirada predatória da vegetação arbórea para instalação de tanques de criação intensiva de camarões (carcinicultura) provoca severos desequilíbrios costeiros porque:",
        "correta": "Destrói a barreira natural de amortecimento contra erosão marítima de tempestades, libera carbono estocado no lodo anóxico e elimina berçários de peixes e crustáceos nativos.",
        "distratores": [
            "Transforma a água salgada do oceano em água doce potável por ausência de evapotranspiração.",
            "Acelera a calcificação de conchas marinhas que passam a crescer sobre as praias arenosas.",
            "Elimina a ação da luz solar sobre o mar impedindo a fotossíntese de todas as algas abissais.",
            "Obriga os camarões cultivados a sofrerem mutações genéticas letais que eliminam suas brânquias."
        ],
        "res": "- **Etapa 1:** Analisar a função de proteção e bioestocagem: as raízes de mangue estabilizam a costa e aprisionam toneladas de carbono azul; sua destruição expõe a costa a ressacas e oxida o carbono lamoso em CO2.\n- **Etapa 2:** Analisar o impacto na pesca: com a perda do hábitat estuarino protegido, alevinos e pós-larvas de espécies marinhas comerciais não encontram abrigo nem alimento, colapsando a pesca artesanal marinha."
    },
    {
        "enunciado": "O modelo de facilitação na dinâmica sucessional de Connell e Slatyer preconiza que as espécies pioneiras inaugurais atuam no ecossistema:",
        "correta": "A colonização pelas espécies pioneiras modifica as propriedades físico-químicas do ambiente de forma a torná-lo mais favorável para a invasão e estabelecimento de espécies de estágios posteriores.",
        "distratores": [
            "As pioneiras secretam substâncias tóxicas letais que impedem qualquer outra planta de colonizar o solo.",
            "As espécies pioneiras permanecem como a comunidade dominante permanente por milhões de anos.",
            "As plantas pioneiras realizam digestão enzimática de todas as sementes que caem no terreno.",
            "O estabelecimento pioneiro depende de animais carnívoros que transportam solo fértil em suas garras."
        ],
        "res": "- **Etapa 1:** Compreender o modelo de facilitação: o ambiente inicial é excessivamente severo para espécies tardias (falta solo, água, sombra).\n- **Etapa 2:** Analisar a ação pioneira: as pioneiras quebram a rocha, criam solo, fixam nitrogênio e fornecem sombra inicial; ao modificar o biótopo, facilitam a germinação de espécies intermediárias que, eventualmente, competirão com elas e as substituirão."
    },
    {
        "enunciado": "A savanização da Amazônia é um cenário ecoclimático temido por cientistas caso o desmatamento acumulado da bacia amazônica ultrapasse o 'ponto de não retorno' (tipping point) estimado entre 20% e 25%. A engrenagem biofísica que dispararia essa transformação irreversível consiste em:",
        "correta": "A redução da evapotranspiração que quebra o ciclo de rios voadores e chuvas convectivas, prolongando a estação seca e tornando a floresta vulnerável a incêndios que a degradam em vegetação aberta.",
        "distratores": [
            "O congelamento imediato do Rio Amazonas decorrente da reflexão total da luz solar pelo solo nu.",
            "A proliferação de cactos africanos que devoram mecanicamente as raízes das árvores nativas.",
            "A perda total da camada de ozônio sobre o Equador que queima todas as moléculas de água do ar.",
            "A invasão de águas salgadas do Oceano Índico que inundam toda a planície continental brasileira."
        ],
        "res": "- **Etapa 1:** Analisar o acoplamento floresta-clima: a Amazônia recicla mais de 50% de sua própria precipitação via evapotranspiração e bomba biótica; o desmatamento reduz a massa de vapor na atmosfera regional.\n- **Etapa 2:** Identificar o ciclo vicioso de savanização: menos chuva alonga a seca; árvores de floresta úmida morrem por estresse hídrico e queimam facilmente; o fogo recorrente impede a regeneração arbórea, convertendo a densa floresta pluvial em uma savana degradada de baixa biomassa e biodiversidade empobrecida."
    },
    {
        "enunciado": "Em um estudo comparativo da diversidade alfa e beta ao longo de um gradiente sucessional florestal, verificou-se que a riqueza média de espécies em pequenas parcelas locais (diversidade alfa) aumentou continuamente da ecese ao clímax. No entanto, a taxa de substituição de espécies entre parcelas ao longo do espaço geográfico (diversidade beta) foi máxima nos estágios seriais intermediários. A explicação biológica para o pico de diversidade beta na fase intermediária é:",
        "correta": "A fase intermediária conforma um mosaico altamente heterogêneo de manchas em diferentes graus de regeneração, onde espécies pioneiras e tardias coexistem sob forte variação microambiental.",
        "distratores": [
            "A fase intermediária é completamente estéril e não abriga nenhuma espécie biológica viva.",
            "Todas as plantas dos estágios intermediários são clones geneticamente idênticos sem mutações.",
            "O clímax florestal é desprovido de árvores e possui apenas um único tipo de fungo no solo.",
            "A diversidade beta atinge valor nulo em todos os ecossistemas terrestres em virtude da gravidade."
        ],
        "res": "- **Etapa 1:** Definir diversidade beta: é a taxa de mudança ou substituição de composição de espécies entre diferentes pontos ou hábitats na paisagem.\n- **Etapa 2:** Analisar o estágio intermediário: enquanto o clímax homogeneíza a paisagem sob dossel contínuo, a fase serial média exibe clareiras, bordas, arbustos e árvores jovens em manchas desiguais, criando micro-habitats contrastantes que maximizam a diversidade beta da paisagem."
    },
    {
        "enunciado": "No Pantanal, a alternância entre cheia e seca cria o fenômeno biológico da 'diquada' logo após o início das inundações. A água cobre grandes extensões de pastagens secas, provocando rápida decomposição aeróbica da biomassa vegetal submersa por bactérias. O impacto imediato da diquada sobre a qualidade da água e sobre a fauna aquática de peixes consiste em:",
        "correta": "Queda abrupta na concentração de oxigênio dissolvido (anoxia) e aumento de gás carbônico e compostos amoniacais, provocando mortandade em massa de peixes por asfixia.",
        "distratores": [
            "Congelamento instantâneo de toda a coluna d'água matando os quelônios por hipotermia.",
            "Aumento da salinidade para níveis três vezes superiores aos do Mar Morto na Ásia.",
            "Eliminação de todos os parasitas e patógenos tornando os peixes imortais no período de cheia.",
            "Crescimento de dentes pontiagudos nas nadadeiras de todos os anfíbios e jacarés locais."
        ],
        "res": "- **Etapa 1:** Analisar a bioquímica da diquada: a subida das águas cobre capins secos acumulados na seca; bactérias heterotróficas multiplicam-se rapidamente consumindo a matéria orgânica e esgotando o O2 dissolvido.\n- **Etapa 2:** Avaliar a resposta ictiológica: a água torna-se escura (anóxica) e rica em CO2 e amônia; peixes nadam à superfície tentando respirar na película de ar ('boquejar'), e milhões morrem asfixiados caso a correnteza não renove a água oxigenada."
    },
    {
        "enunciado": "A Caatinga apresenta solos rasos e pedregosos (litólicos) assentados diretamente sobre o embasamento cristalino impermeável do semiárido. Do ponto de vista hidrogeológico e climático, qual a consequência direta dessa conformação do solo na dinâmica dos rios da bacia da Caatinga?",
        "correta": "A baixa capacidade de infiltração impede a recarga de lençóis freáticos profundos, fazendo com que a maioria dos rios seja intermitente (temporária), secando completamente no estio.",
        "distratores": [
            "Os rios tornam-se subterrâneos e fluem em cavernas cársticas congeladas sob o sertão.",
            "A água da chuva evapora antes de tocar o solo gerando nuvens eternas sem qualquer precipitação.",
            "Os leitos dos rios enchem-se de água salobra de maré oceânica durante os períodos de seca.",
            "A bacia fluvial apresenta vazão constante e idêntica à do Rio Amazonas durante o ano inteiro."
        ],
        "res": "- **Etapa 1:** Analisar o substrato cristalino raso: solos rasos sobre rochas impermeáveis têm baixíssima capacidade de retenção e infiltração hídrica; a água das chuvas torrenciais escorre rapidamente na superfície (escoamento superficial).\n- **Etapa 2:** Conectar à hidrologia fluvial: sem aquíferos subterrâneos volumosos para alimentar as nascentes no período de seca, os rios locais dependem exclusivamente do escoamento imediato das chuvas, secando completamente quando a estiagem se instala (rios temporários/intermitentes)."
    },
    {
        "enunciado": "Na dinâmica temporal de substituição de comunidades, os modelos de tolerância e de inibição diferenciam-se essencialmente pelo fato de que:",
        "correta": "No modelo de tolerância, as pioneiras não afetam o estabelecimento das tardias, que toleram menores níveis de recursos; no modelo de inibição, as pioneiras impedem ativamente o avanço de outras até que morram.",
        "distratores": [
            "No modelo de tolerância, as pioneiras são carnívoras e no de inibição são autotróficas obrigatórias.",
            "O modelo de inibição ocorre exclusivamente em ecossistemas de tundra polar congelada.",
            "O modelo de tolerância exige reprodução por clonagem meiótica de esporos bacterianos.",
            "Ambos os modelos foram refutados demonstrando que plantas não competem por espaço."
        ],
        "res": "- **Etapa 1:** Compreender a inibição: as primeiras colonizadoras monopolizam o espaço e recursos, inibindo ativamente outras espécies por competição ou alelopatia até sofrerem perturbação ou morte.\n- **Etapa 2:** Compreender a tolerância: espécies tardias conseguem se estabelecer na presença de pioneiras porque possuem maior eficiência e tolerância a níveis mais baixos de recursos limitantes (como a sombra no sub-bosque)."
    },
    {
        "enunciado": "A Floresta Ombrófila Densa da encosta da Serra do Mar (Mata Atlântica) recebe índices pluviométricos extraordinários (superiores a 3.500 mm/ano em pontos de Paranapiacaba, SP). Qual mecanismo orográfico gera essa hiperpluviosidade e qual a consequência geomorfológica sobre as encostas íngremes desmatadas?",
        "correta": "Chuvas orográficas geradas pela barreira mecânica da serra que força a ascensão e condensação dos ventos úmidos do Atlântico; o desmatamento das encostas desencadeia deslizamentos catastróficos de terra.",
        "distratores": [
            "Chuvas ácidas produzidas unicamente por vulcões ativos da costa que corroem rochas de calcário.",
            "Condensação de vapor polar que congela o oceano litorâneo formando geleiras costeiras permanentes.",
            "Evaporação da água do solo impulsionada por bactérias quimiossintetizantes que aquecem a serra.",
            "Precipitação convectiva que seca completamente os rios do planalto central brasileiro."
        ],
        "res": "- **Etapa 1:** Analisar o efeito orográfico: massas de ar marítimas quentes e úmidas colidem com os paredões da Serra do Mar, sobem forçadamente, resfriam-se adiabaticamente e condensam em chuvas torrenciais intensas.\n- **Etapa 2:** Analisar a estabilidade das encostas: as raízes emaranhadas da vegetação florestal atuam como rede mecânica que ancora o solo sobre as rochas; com a remoção da mata, a saturação hídrica supera o atrito do solo, deflagrando escorregamentos em massa catastróficos."
    },
    {
        "enunciado": "Em um experimento de ecologia florestal, mediu-se o tempo médio de decomposição completa da serapilheira (folhas e galhos caídos no chão) em dois biomas: na Floresta Amazônica o tempo foi de 6 meses; na Taiga boreal canadense o tempo médio foi de 14 anos. Qual combinação de fatores abióticos e microbiológicos governa essa discrepância extrema na taxa de ciclagem?",
        "correta": "A Amazônia combina altas temperaturas e umidade constante o ano todo que maximizam a atividade metabólica de fungos e bactérias decompositoras, enquanto a Taiga sofre frio severo que paralisa a decomposição.",
        "distratores": [
            "A Amazônia possui solo com radiação gama que quebra mecanicamente as folhas das árvores caídas.",
            "A Taiga é desprovida de oxigênio gasoso na atmosfera impedindo a digestão celular em qualquer época.",
            "As folhas de pinheiro da Taiga são compostas por calcário puro impermeável à água da chuva.",
            "A microbiota amazônica realiza fotossíntese subterrânea em vez de respiração celular aeróbica."
        ],
        "res": "- **Etapa 1:** Analisar a cinética enzimática na Amazônia: o calor tropical (~26°C) e a umidade permanente aceleram as taxas reacionais de enzimas fúngicas e bacterianas, mineralizando folhas em semanas.\n- **Etapa 2:** Analisar a limitação climática na Taiga: o solo permanece congelado ou próximo de 0°C a maior parte do ano; a baixa atividade microbiana somada a folhas coriáceas ricas em resina desacelera a decomposição, acumulando espessa camada de serapilheira ácida por décadas."
    },
    {
        "enunciado": "A palmeira carnaúba (Copernicia prunifera), conhecida como 'árvore da vida' do semiárido brasileiro, produz uma espessa camada de cera impermeabilizante que recobre totalmente a superfície de suas folhas em leque. Sob o aspecto ecofisiológico e agronômico, essa cera cumpre a função de:",
        "correta": "Reduzir a perda de água por transpiração cuticular sob sol intenso e refletir o excesso de radiação luminosa e térmica no ambiente semiárido.",
        "distratores": [
            "Atrair insetos herbívoros carnívoros para se alimentarem dos frutos carnosos na copa.",
            "Manter as folhas congeladas durante o inverno para induzir a dormência meiótica celular.",
            "Dissolver o solo pedregoso permitindo que as raízes absorvam água salgada do mar.",
            "Impedir que a luz solar penetre nos cloroplastos tornando a planta um fungo decompositor."
        ],
        "res": "- **Etapa 1:** Analisar o estresse de radiação e evaporação: a Caatinga e os vales secos recebem alta incidência de radiação solar direta e vento seco, favorecendo transpiração cuticular excessiva.\n- **Etapa 2:** Compreender a cera de carnaúba: o biofilme ceroso lipofílico impermeabiliza as epidermes e atua como espelho refletor térmico, protegendo os fotossistemas e retendo a água interna da planta."
    },
    {
        "enunciado": "Em uma bacia hidrográfica do bioma Cerrado, a substituição da vegetação nativa com raízes profundas por monoculturas de soja com raízes fasciculadas rasas de apenas 40 cm provocou alterações hidrológicas mensuráveis. Qual impacto negativo direto sobre a dinâmica dos rios regionais foi documentado?",
        "correta": "Redução drástica na recarga dos aquíferos profundos no período de chuvas e redução da vazão de base perene dos rios durante a estação seca.",
        "distratores": [
            "Aumento da vazão perene dos rios no inverno em mais de dez vezes o volume original.",
            "Congelamento imediato das nascentes por perda de calor geotérmico do manto terrestre.",
            "Transformação compulsória da água doce dos rios em soluções alcalinas de carbonato puro.",
            "Elevação permanente do nível do mar em virtude do afundamento do planalto central."
        ],
        "res": "- **Etapa 1:** Analisar a infiltração da água: as raízes pivotantes nativas do Cerrado criam macroporos que conduzem a água das chuvas para as camadas profundas, recarregando lençóis freáticos.\n- **Etapa 2:** Analisar o impacto da raiz rasa: com lavouras de soja, o solo compactado sofre maior escoamento superficial (enchentes e erosão na chuva) e menos infiltração profunda; sem recarga subterrânea, as nascentes secam na estiagem e a vazão perene dos rios colapsa."
    },
    {
        "enunciado": "A presença de bromélias do gênero Tillandsia (cravos-do-mato) fixadas em fios de postes elétricos em cidades litorâneas brasileiras demonstra um extremo grau de especialização ecológica. Sendo totalmente desprovidas de raízes no solo e de contato com tecidos vegetais vivos, como essas epífitas obtêm água e nutrientes minerais para sobreviver?",
        "correta": "Através de tricomas absorventes microscópicos modificados presentes na superfície de suas folhas escamosas, que capturam água e poeira mineral diretamente da atmosfera e da chuva.",
        "distratores": [
            "Absorvendo a corrente elétrica dos fios de cobre para realizar síntese de carboidratos puros.",
            "Realizando quimiossíntese anaeróbica a partir de gases nobres emitidos pelos motores a diesel.",
            "Parasitando o concreto dos postes e extraindo minerais através de haustórios de quitina.",
            "Capturando aves marinhas com folhas adesivas e digerindo seus esqueletos de cálcio."
        ],
        "res": "- **Etapa 1:** Analisar o epifitismo extremo (espécies atmosféricas): *Tillandsia* utiliza as raízes apenas como garras mecânicas adesivas para fixar-se em suportes estéreis (como postes e fios).\n- **Etapa 2:** Compreender a fisiologia foliar: a lâmina foliar é recoberta por tricomas peltados higroscópicos que abrem com a umidade, absorvendo água da chuva, orvalho e partículas de poeira mineral em suspensão, permitindo vida autônoma no ar."
    },
    {
        "enunciado": "O conceito de 'Resiliência Ecológica' versus 'Resistência Ecológica' diferencia as respostas de ecossistemas a perturbações externas. Um ecossistema altamente resiliente caracteriza-se por:",
        "correta": "A capacidade de retornar à sua estrutura e funcionamento ecológico original após ser alterado por uma perturbação ambiental severa.",
        "distratores": [
            "A capacidade de permanecer totalmente inalterado e rígido durante qualquer tipo de catástrofe.",
            "A perda irreversível de todas as espécies biológicas após a passagem de uma chuva leve.",
            "A transformação compulsória de florestas maduras em desertos salinos permanentes.",
            "A imunidade absoluta de todos os organismos celulares a mutações genéticas no DNA."
        ],
        "res": "- **Etapa 1:** Diferenciar os conceitos: Resistência é a capacidade de permanecer sem mudar diante de um distúrbio; Resiliência é a velocidade e capacidade de recuperação após ter sido alterado.\n- **Etapa 2:** Aplicar à ecologia: ecossistemas adaptados ao fogo periódico (como o Cerrado) exibem alta resiliência: a vegetação queima superficialmente, mas rebrotam em semanas, restaurando o equilíbrio funcional."
    },
    {
        "enunciado": "Um biogeógrafo e ecólogo resume: 'Os biomas da Terra são monumentos vivos esculpidos pela interseção milenar entre a energia solar, o regime de chuvas e a evolução adaptativa das espécies; destruir um bioma não é apenas derrubar árvores, é apagar bibliotecas evolutivas inteiras de soluções fisiológicas contra o estresse ambiental'. Sob a ecologia moderna, essa declaração é cientificamente exata porque:",
        "correta": "Cada bioma abriga linhagens com adaptações morfológicas, genéticas e fisiológicas exclusivas forjadas por milhões de anos de seleção natural sob pressões climáticas específicas, cuja perda é irreversível.",
        "distratores": [
            "As florestas e savanas são formadas unicamente por organismos clonados em laboratório sem variação genética.",
            "A destruição de um bioma não afeta os ciclos biogeoquímicos globais nem a estabilidade climática da Terra.",
            "As espécies extintas renascem automaticamente no solo a partir da fusão mecânica de minerais e água.",
            "A biosfera terrestre independe da radiação solar para manter a produtividade primária dos ecossistemas."
        ],
        "res": "- **Etapa 1:** Compreender a evolução em biomas específicos: do xerofitismo da Caatinga ao bipedismo dos hominídeos nas savanas e às copas estratificadas da Amazônia, cada bioma selecionou genomas únicos adaptados a desafios térmicos, hídricos e tróficos.\n- **Etapa 2:** Integrar os serviços ecossistêmicos globais: a integridade dos biomas regula os ciclos da água (rios voadores), do carbono (mitigação do efeito estufa) e sustenta a resiliência biosférica global frente às mudanças climáticas antrópicas."
    }
]

def gerar_markdown():
    letras = ["A", "B", "C", "D", "E"]
    linhas = []

    linhas.append("---")
    linhas.append('série: "Ensino Médio"')
    linhas.append('disciplina: "Biologia"')
    linhas.append('objeto_de_conhecimento: "Sucessão Ecológica e Biomas Brasileiros e Mundiais"')
    linhas.append('ebook_fonte: "em-bio-c59-obj1-sucessao-ecologica-biomas-brasileiros-mundiais.md"')
    linhas.append('habilidades: "EM13CNT101, EM13CNT203, EM13CNT206, EM13CNT301, EM13CNT302"')
    linhas.append("total_exercicios: 60")
    linhas.append("distribuicao:")
    linhas.append("  basico: 20")
    linhas.append("  intermediario: 20")
    linhas.append("  dificil: 20")
    linhas.append("---")
    linhas.append("")
    linhas.append("# Banco de Exercícios — Sucessão Ecológica e Biomas Brasileiros e Mundiais")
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

        objeto = "Sucessão Ecológica, Tendências Estruturais e Biomas Brasileiros e Mundiais"
        tag = f"<!-- id: q{idx:02d} | tipo: multipla-escolha | habilidade: EM13CNT101 | dificuldade: {dif} | objeto: {objeto} -->"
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
    linhas.append("1. AB'SÁBER, Aziz Nacib. *Os Domínios de Natureza no Brasil: Potencialidades Paisagísticas*. São Paulo: Ateliê Editorial, 2003.")
    linhas.append("2. AMABIS, José Mariano; MARTHO, Gilberto Rodrigues. *Biologia Moderna*. 1. ed. São Paulo: Moderna, 2016.")
    linhas.append("3. BEGON, Michael; TOWNSEND, Colin R.; HARPER, John L. *Ecologia: De Indivíduos a Ecossistemas*. 4. ed. Porto Alegre: Artmed, 2007.")
    linhas.append("4. BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.")
    linhas.append("5. LOPES, Sônia; ROSSO, Sergio. *Bio: Volume Único*. 3. ed. São Paulo: Saraiva, 2016.")
    linhas.append("6. ODUM, Eugene P.; BARRETT, Gary W. *Fundamentos de Ecologia*. 5. ed. São Paulo: Cengage Learning, 2011.")
    linhas.append("7. RICKLEFS, Robert E. *A Economia da Natureza*. 6. ed. Rio de Janeiro: Guanabara Koogan, 2010.")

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
    caminho_draft = r"C:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\temp_draft_bio_em_c59.md"
    caminho_final = r"content/medio/volume-unico/biologia/cap-59-sucessao-ecologica-biomas-brasileiros-mundiais/ebooks/em-bio-c59-obj1-sucessao-ecologica-biomas-brasileiros-mundiais-exercicios.md"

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
        print("[SUCESSO] Capítulo 59 HOMOLOGADO com Exit Code 0!")
    else:
        print(f"[FALHA] Validador retornou código {res.returncode}")
        sys.exit(res.returncode)

if __name__ == "__main__":
    main()

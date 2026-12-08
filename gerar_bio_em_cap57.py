# -*- coding: utf-8 -*-
"""
Script de Geração e Homologação - Biologia Ensino Médio
Capítulo 57: Ciclos Biogeoquímicos: Água, Carbono, Oxigênio, Nitrogênio e Fósforo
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
        "enunciado": "Ao contrário da energia, que flui de maneira unidirecional pelos ecossistemas, a matéria química na biosfera terrestre caracteriza-se por:",
        "correta": "Apresentar circulação cíclica contínua entre os compartimentos bióticos e abióticos do planeta.",
        "distratores": [
            "Ser destruída irreversivelmente a cada ciclo de respiração celular animal.",
            "Permanecer estática no interior de rochas ígneas sem qualquer troca biológica.",
            "Ser sintetizada do nada por fungos decompositores na camada superficial do solo.",
            "Escapar integralmente para o vácuo espacial durante os períodos de verão tropical."
        ],
        "res": "A matéria na biosfera é finita e reciclada perpetuamente através dos ciclos biogeoquímicos mediada por produtores, consumidores e decompositores."
    },
    {
        "enunciado": "Os ciclos biogeoquímicos são tradicionalmente classificados em duas grandes categorias com base na localização de seu reservatório principal: gasosos e sedimentares. Qual dos seguintes elementos apresenta ciclo prioritariamente sedimentar?",
        "correta": "Fósforo.",
        "distratores": [
            "Nitrogênio.",
            "Carbono.",
            "Oxigênio.",
            "Hidrogênio."
        ],
        "res": "O fósforo não possui fase gasosa significativa na atmosfera; seu reservatório primário reside nas rochas fosfatadas da litosfera e sedimentos marinhos."
    },
    {
        "enunciado": "No ciclo hidrológico, o circuito puramente abiótico (pequeno ciclo da água) compreende fundamentalmente os processos físicos de:",
        "correta": "Evaporação da água de superfícies líquidas, condensação na atmosfera e precipitação sob forma de chuva.",
        "distratores": [
            "Transpiração estomática das folhas vegetais e excreção de urina por mamíferos.",
            "Digestão celular de amido associada à absorção radicular por osmose.",
            "Fotólise da água na etapa fotoquímica da fotossíntese de plantas vasculares.",
            "Fermentação lática em tecidos musculares esqueléticos de vertebrados terrestres."
        ],
        "res": "O pequeno ciclo da água não envolve seres vivos: resume-se à evaporação solar direta de oceanos, lagos e rios, formação de nuvens e precipitação."
    },
    {
        "enunciado": "A devolução de água na forma de vapor para a atmosfera realizada pelas florestas através dos estômatos das folhas recebe o nome de:",
        "correta": "Evapotranspiração.",
        "distratores": [
            "Percolação profunda.",
            "Eutrofização superficial.",
            "Lixiviação laminar.",
            "Precipitação convectiva."
        ],
        "res": "A evapotranspiração combina a evaporação direta do solo com a transpiração biológica das plantas através da abertura de seus estômatos foliares."
    },
    {
        "enunciado": "O conceito de 'Rios Voadores' refere-se ao colossal fluxo atmosférico de massas de vapor de água que:",
        "correta": "É bombeado pela evapotranspiração da Floresta Amazônica e transportado por ventos até o Centro-Oeste e Sudeste do Brasil.",
        "distratores": [
            "Emerge dos desertos chilenos e precipita exclusivamente sobre a Cordilheira dos Andes.",
            "Nasce das correntes marítimas frias polares e avança sobre as praias do Nordeste brasileiro.",
            "Forma-se pelo degelo superficial de calotas da Antártica e banha os manguezais da foz do Amazonas.",
            "Origina-se da queima contínua de combustíveis fósseis nos grandes centros urbanos industriais."
        ],
        "res": "Os rios voadores são fluxos de umidade que a floresta amazônica bombeia para a atmosfera, que batem nos Andes e direcionam chuvas vitais para o sul do país."
    },
    {
        "enunciado": "No ciclo do carbono, o processo biológico responsável por retirar dióxido de carbono (CO2) da atmosfera e fixá-lo em compostos orgânicos é a:",
        "correta": "Fotossíntese.",
        "distratores": [
            "Respiração celular aeróbica.",
            "Combustão de carvão mineral.",
            "Fermentação alcoólica de leveduras.",
            "Desnitrificação bacteriana do lodo."
        ],
        "res": "A fotossíntese realizada por plantas e algas assimila o carbono inorgânico do CO2 atmosférico e incorpora-o em moléculas de carboidratos."
    },
    {
        "enunciado": "O principal mecanismo natural que devolve dióxido de carbono (CO2) para a atmosfera a partir da matéria viva é a:",
        "correta": "Respiração celular de produtores, consumidores e decompositores.",
        "distratores": [
            "Fotólise da água na membrana dos tilacoides.",
            "Nitrificação de compostos amoniacais no solo.",
            "Sedimentação lenta de rochas calcárias no mar.",
            "Fixação simbiótica por bactérias em raízes."
        ],
        "res": "A respiração celular oxida a matéria orgânica para obtenção de energia (ATP), liberando CO2 gasoso de volta ao meio abiótico."
    },
    {
        "enunciado": "O petróleo, o gás natural e o carvão mineral representam no ciclo global do carbono:",
        "correta": "Reservatórios geológicos fósseis de carbono orgânico soterrado há centenas de milhões de anos.",
        "distratores": [
            "Piscinas ativas de ciclagem diária de renovação instantânea pela atmosfera.",
            "Compostos sintetizados por bactérias fixadoras de nitrogênio em nódulos.",
            "Rochas puramente minerais que nunca tiveram ligação com seres vivos antigos.",
            "Gases inertes incapazes de reagir com o oxigênio durante a combustão."
        ],
        "res": "Combustíveis fósseis derivam de biomassa vegetal e fito/zooplanctônica soterrada no passado geológico sem sofrer decomposição aeróbica completa."
    },
    {
        "enunciado": "A fonte primordial de todo o gás oxigênio (O2) liberado na atmosfera terrestre através da fotossíntese é:",
        "correta": "A quebra química da molécula de água (H2O) na etapa fotoquímica (fotólise da água).",
        "distratores": [
            "A quebra enzimática do dióxido de carbono (CO2) no ciclo de Calvin.",
            "A respiração celular mitocondrial de animais herbívoros da floresta.",
            "A decomposição anaeróbica de proteínas musculares por bactérias do lodo.",
            "A dissolução superficial de rochas sedimentares ricas em carbonato de cálcio."
        ],
        "res": "Experimentos demonstraram que o oxigênio liberado na fotossíntese provém exclusivamente da água oxidada no fotossistema II, e não do CO2."
    },
    {
        "enunciado": "A camada de ozônio (O3), situada na estratosfera terrestre, cumpre o papel ecológico insubstituível de:",
        "correta": "Filtrar e absorver a maior parte da radiação ultravioleta nociva (UV-B e UV-C) emitida pelo Sol.",
        "distratores": [
            "Impedir a entrada de luz visível indispensável para a fotossíntese nos oceanos.",
            "Reter compulsoriamente todo o vapor de água nas camadas mais baixas do ar.",
            "Fornecer oxigênio direto para a respiração de aves que voam em grandes altitudes.",
            "Transformar o gás nitrogênio atmosférico em compostos fosfatados no solo."
        ],
        "res": "O ozônio estratosférico atua como escudo protetor contra radiações UV ionizantes que provocam mutações deletérias no DNA de seres vivos."
    },
    {
        "enunciado": "Embora o gás nitrogênio (N2) represente cerca de 78% do volume da atmosfera, a maioria esmagadora dos seres vivos não consegue utilizá-lo diretamente porque:",
        "correta": "A molécula de N2 possui uma ligação tripla covalente extremamente estável e de difícil quebra química.",
        "distratores": [
            "O nitrogênio gasoso é altamente tóxico e destrói os ribossomos eucarióticos.",
            "As plantas terrestres não possuem estômatos capazes de absorver gases atmosféricos.",
            "O N2 funde-se espontaneamente com a água formando ácidos sulfúricos letais.",
            "Apenas animais carnívoros possuem receptores nasais para absorver nitrogênio."
        ],
        "res": "A quebra da tripla ligação N≡N exige grande quantidade de energia metabólica, capacidade restrita a microrganismos dotados da enzima nitrogenase."
    },
    {
        "enunciado": "A transformação química do N2 atmosférico inerte em compostos amoniacais assimiláveis (NH3/NH4+) realizada por microrganismos dotados da enzima nitrogenase corresponde ao processo de:",
        "correta": "Fixação biológica de nitrogênio.",
        "distratores": [
            "Desnitrificação anaeróbica.",
            "Nitratação bacteriana.",
            "Amilólise vegetal.",
            "Fotólise fotoquímica."
        ],
        "res": "A fixação biológica converte N2 inerte em amônia utilizável, realizada por cianobactérias e bactérias de vida livre ou simbióticas."
    },
    {
        "enunciado": "Bactérias do gênero Rhizobium associam-se de forma mutualista às raízes de plantas leguminosas formando:",
        "correta": "Nódulos radiculares especializados na fixação biológica de nitrogênio.",
        "distratores": [
            "Micorrizas produtoras de esporos com cápsulas gelatinosas espessas.",
            "Tecidos de sustentação lenhosa ricos em cristais de sílica pura.",
            "Gemas apicais que realizam fotossíntese subterrânea em solo arenoso.",
            "Vasos condutores de seiva bruta impermeáveis à entrada de minerais."
        ],
        "res": "Bactérias Rhizobium colonizam raízes de leguminosas (feijão, soja, ervilha) e formam nódulos onde fixam N2 em troca de carboidratos da planta."
    },
    {
        "enunciado": "O processo de nitrificação no solo é realizado por bactérias quimiossintetizantes e compreende duas etapas consecutivas:",
        "correta": "Nitrosação (oxidação da amônia a nitrito) e nitratação (oxidação do nitrito a nitrato).",
        "distratores": [
            "Amonificação de folhas e hidrólise de peptídeos proteicos.",
            "Fixação física por relâmpagos e condensação em nuvens de chuva.",
            "Desnitrificação no fundo de lagos e liberação de metano gasoso.",
            "Respiração celular aeróbica e fermentação lática do solo."
        ],
        "res": "A nitrificação engloba a nitrosação (feita por Nitrosomonas) e a nitratação (feita por Nitrobacter), gerando nitrato (NO3-)."
    },
    {
        "enunciado": "A bactéria responsável pela conversão do nitrito (NO2-) em nitrato (NO3-) na segunda etapa da nitrificação pertence ao gênero:",
        "correta": "Nitrobacter.",
        "distratores": [
            "Nitrosomonas.",
            "Rhizobium.",
            "Pseudomonas.",
            "Azotobacter."
        ],
        "res": "Nitrobacter oxida nitrito (NO2-) a nitrato (NO3-), forma química preferencialmente absorvida pelas raízes da maioria dos vegetais."
    },
    {
        "enunciado": "Bactérias anaeróbicas que utilizam nitrato do solo como aceptor final de elétrons regeneram gás N2 para a atmosfera, fechando o ciclo planetário na etapa conhecida como:",
        "correta": "Desnitrificação.",
        "distratores": [
            "Amonificação.",
            "Nitrosação.",
            "Fixação simbiótica.",
            "Assimilação radicular."
        ],
        "res": "A desnitrificação fecha o ciclo: bactérias desnitrificantes usam nitrato como aceptor de elétrons em solos anóxicos e regeneram N2 para o ar."
    },
    {
        "enunciado": "No ciclo do fósforo, o intemperismo das rochas da crosta terrestre libera para o solo e para a água o elemento na forma de íon solúvel:",
        "correta": "Fosfato (PO4³⁻).",
        "distratores": [
            "Gás fosfina volátil (PH3).",
            "Fósforo elementar puro metálico.",
            "Ácido nítrico concentrado (HNO3).",
            "Monóxido de carbono fosforado."
        ],
        "res": "O intemperismo de minerais (como a apatita) solubiliza íons fosfato (PO4³⁻), a forma química assimilável por raízes vegetais e fitoplâncton."
    },
    {
        "enunciado": "Nas células vivas de todos os seres vivos, o elemento fósforo desempenha papel estrutural indispensável na formação de:",
        "correta": "Ácidos nucleicos (DNA e RNA), trifosfato de adenosina (ATP) e fosfolipídios de membrana.",
        "distratores": [
            "Cadeias polipeptídicas de queratina e colágeno exclusivamente.",
            "Fibras de celulose rígida presentes nas paredes de fungos e plantas.",
            "Moléculas gasosas de oxigênio que circulam ligadas à hemoglobina.",
            "Hormônios esteroides derivados do colesterol em gônadas maduras."
        ],
        "res": "O fosfato integra os esqueletos fosfodiéster do DNA/RNA, as ligações de alta energia do ATP e a bicamada fosfolipídica das membranas celulares."
    },
    {
        "enunciado": "O depósito de excrementos fossilizados de aves marinhas ictiófagas em ilhas costeiras do Pacífico, historicamente explorado como fertilizante, é denominado:",
        "correta": "Guano.",
        "distratores": [
            "Húmus.",
            "Turfa.",
            "Basalto.",
            "Xisto."
        ],
        "res": "O guano é rico em fósforo e nitrogênio, resultante do acúmulo milenar de fezes de aves marinhas que se alimentam de peixes marinhos."
    },
    {
        "enunciado": "O aporte excessivo de compostos de fósforo e nitrogênio em lagoas fechadas por despejo de esgoto ou lixiviação de fertilizantes desencadeia:",
        "correta": "Eutrofização artificial acelerada.",
        "distratores": [
            "Desertificação eólica pura.",
            "Acidificação estratosférica seca.",
            "Inversão térmica das águas profundas.",
            "Biomagnificação de oxigênio gasoso."
        ],
        "res": "A eutrofização decorre da hiperfertilização por fósforo e nitrogênio, causando proliferação descontrolada de algas, anoxia e morte de peixes."
    },

    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40) — 2 passos cognitivos e relações
    # =========================================================================
    {
        "enunciado": "A prática agronômica da 'adubação verde', na qual o agricultor cultiva leguminosas (como crotalária ou feijão-de-porco) e incorpora sua biomassa ao solo antes do plantio da cultura principal, enriquece a terra prioritariamente com:",
        "correta": "Nitrogênio assimilável, graças à fixação biológica realizada por bactérias Rhizobium simbióticas nas raízes.",
        "distratores": [
            "Gás oxigênio líquido estocado no interior dos vasos lenhosos do xilema.",
            "Metais pesados radioativos que eliminam todos os fungos microscópicos.",
            "Pesticidas sintéticos que permanecem ativos nos tecidos das raízes secas.",
            "Ácido sulfúrico concentrado capaz de dissolver rochas basálticas do solo."
        ],
        "res": "Leguminosas fixam grandes quantidades de N2 atmosférico em seus tecidos; ao serem decompostas, liberam nitrogênio orgânico que nutre a cultura seguinte."
    },
    {
        "enunciado": "A rotação de culturas intercalando gramíneas (como milho) com leguminosas (como soja) reduz a necessidade de fertilizantes nitrogenados industriais porque:",
        "correta": "A biomassa residual das leguminosas deixa o solo enriquecido com nitratos e amônia para o ciclo seguinte da gramínea.",
        "distratores": [
            "O milho realiza fixação biológica direta de N2 quando exposto ao pólen da soja.",
            "A soja absorve todo o fósforo do lençol freático impedindo o crescimento de ervas daninhas.",
            "As bactérias Rhizobium migram para as folhas do milho permitindo que ele sintetize ureia pura.",
            "As raízes do milho transformam-se espontaneamente em nódulos simbióticos bacterianos."
        ],
        "res": "O milho é altamente exigente em nitrogênio; o plantio prévio de soja incorpora nitrogênio biológico ao solo, diminuindo a demanda por insumos químicos."
    },
    {
        "enunciado": "A enzima nitrogenase, responsável por catalisar a conversão de N2 em NH3 na fixação biológica, é irreversivelmente inibida pelo gás oxigênio (O2). Como os nódulos radiculares das leguminosas contornam esse problema biofísico?",
        "correta": "Produzindo a proteína legemoglobina, que possui alta afinidade pelo oxigênio e mantém a concentração de O2 livre extremamente baixa no nódulo.",
        "distratores": [
            "Interrompendo completamente a respiração celular de todas as células das raízes da planta.",
            "Eliminando o citoplasma das bactérias e transformando-as em organelas de celulose pura.",
            "Bombardeando o solo com íons de cloro para queimar as moléculas de gás oxigênio do ar.",
            "Realizando fotossíntese anoxigênica profunda durante todas as madrugadas de inverno."
        ],
        "res": "A legemoglobina sequestra o oxigênio livre, entregando-o de forma controlada para a respiração bacteriana sem expor a nitrogenase à inativação oxidativa."
    },
    {
        "enunciado": "Em solos encharcados e compactados de arrozais inundados, a proliferação de bactérias desnitrificantes (como Pseudomonas denitrificans) acarreta como consequência agronômica direta:",
        "correta": "A perda de nitrogênio do solo na forma de gás N2 (ou N2O), empobrecendo a fertilidade do terreno em nitratos disponíveis.",
        "distratores": [
            "O acúmulo descontrolado de nitrato que intoxica as raízes das mudas de arroz.",
            "A conversão de todo o fósforo inorgânico em gás carbônico atmosférico.",
            "A acidificação extrema das folhas superiores por excesso de fixação de enxofre.",
            "A precipitação forçada de chuvas ácidas localizadas sobre as plantações."
        ],
        "res": "Em ambiente anaeróbico, as desnitrificantes utilizam o nitrato como aceptor de elétrons e liberam N2 para o ar, causando perda de nutrientes solúveis do solo."
    },
    {
        "enunciado": "O aumento acelerado na concentração atmosférica de dióxido de carbono (CO2) decorrente da queima de combustíveis fósseis provoca a acidificação das águas oceânicas através da seguinte sequência de reações químicas:",
        "correta": "CO2 + H2O -> H2CO3 -> H+ + HCO3-, elevando a concentração de H+ livre e reduzindo o pH da água do mar.",
        "distratores": [
            "CO2 + NaCl -> Na2CO3 + Cl2, liberando gás cloro venenoso nas correntes marítimas.",
            "CO2 + O2 -> CO3, consumindo todo o oxigênio e transformando as algas em carvão líquido.",
            "CO2 + H2SO4 -> H2CO3 + SO2, gerando erupções vulcânicas submarinas automáticas.",
            "CO2 + H2O -> C6H12O6 + O2, bloqueando a difusão luminosa por acúmulo de glicose no oceano."
        ],
        "res": "O CO2 dissolvido reage com a água formando ácido carbônico (H2CO3), que se dissocia em íons H+ e bicarbonato (HCO3-), reduzindo o pH dos oceanos."
    },
    {
        "enunciado": "A redução do pH oceânico causada pela absorção de CO2 prejudica gravemente corais, moluscos e equinodermos porque os íons H+ em excesso:",
        "correta": "Reagem com os íons carbonato (CO3²⁻) livres, diminuindo a disponibilidade deste íon essencial para a síntese e calcificação do carbonato de cálcio (CaCO3).",
        "distratores": [
            "Destroem as conchas por dissolução mecânica acelerada pela força das marés de sizígia.",
            "Inibem compulsoriamente a síntese proteica de actina e miosina nos tecidos musculares.",
            "Estimulam as zooxantelas mutualistas a realizarem digestão celular de esqueletos de calcita.",
            "Convertem o cálcio das conchas em átomos metálicos de chumbo radioativo insolúvel."
        ],
        "res": "Os íons H+ combinam-se com CO3²⁻ formando bicarbonato (HCO3-), escasseando o carbonato livre necessário para a precipitação de CaCO3 nas carapaças e corais."
    },
    {
        "enunciado": "A teoria da Bomba Biológica de Carbono Oceânica postula que os oceanos atuam como imensos sumidouros globais de carbono mediante:",
        "correta": "A fixação de carbono pelo fitoplâncton na zona fótica e o posterior soterramento de conchas de CaCO3 e matéria orgânica no fundo oceânico profundo.",
        "distratores": [
            "A absorção direta de petróleo bruto das bacias sedimentares por corais de águas rasas.",
            "A respiração celular de baleias carnívoras que metabolizam CO2 gasoso em calcário puro.",
            "A evaporação permanente de água que transporta o carbono orgânico direto para a estratosfera.",
            "A retenção estática de monóxido de carbono no gelo dos polos sem circulação hidrológica."
        ],
        "res": "O fitoplâncton fixa carbono na superfície; ao morrerem, organismos calcificados e detritos afundam para as profundezas ('neve marinha'), sequestrando carbono por milênios."
    },
    {
        "enunciado": "A destruição da camada de ozônio por compostos clorofluorcarbonetos (CFCs) ocorre porque a radiação ultravioleta catalisa a liberação de radicais livres de:",
        "correta": "Cloro atômico (Cl•), que reagem ciclicamente com o ozônio quebrando-o em gás oxigênio (O2) e monóxido de cloro (ClO).",
        "distratores": [
            "Enxofre gasoso que se combina com água formando granizo de ácido sulfúrico concentrado.",
            "Hidrogênio livre que queima as moléculas de ozônio por combustão espontânea instantânea.",
            "Cálcio metálico que precipita e perfura mecanicamente as membranas das nuvens altas.",
            "Nitrogênio líquido que congela a estratosfera interrompendo o ciclo de ventos alísios."
        ],
        "res": "Um único radical de cloro atua como catalisador cíclico destruindo até 100.000 moléculas de ozônio (Cl + O3 -> ClO + O2; ClO + O -> Cl + O2), degradando a camada protetora."
    },
    {
        "enunciado": "O ciclo do fósforo difere profundamente do ciclo do nitrogênio pelo fato de que o fósforo:",
        "correta": "Não possui fase gasosa atmosférica relevante e seu tempo geológico de ciclagem é significativamente mais lento.",
        "distratores": [
            "É o gás mais abundante da atmosfera correspondendo a mais de noventa por cento do ar.",
            "Não participa de nenhuma macromolécula celular dos seres vivos eucarióticos maduros.",
            "É reciclado unicamente por bactérias fotossintetizantes que produzem ácido clorídrico.",
            "Pode ser sintetizado do nada por plantas vasculares através da fotólise da água."
        ],
        "res": "O fósforo circula quase exclusivamente entre a litosfera, hidrosfera e seres vivos em processo sedimentar lento, sem reservatório gasoso atmosférico apreciável."
    },
    {
        "enunciado": "Em uma represa que recebe efluentes agrícolas com altas cargas de nitratos e fosfatos, o primeiro estágio visível do processo de eutrofização caracteriza-se por:",
        "correta": "Proliferação explosiva de cianobactérias e microalgas na superfície, formando uma densa camada verde que bloqueia a luz solar.",
        "distratores": [
            "Morte imediata de todas as algas microscópicas por intoxicação com fósforo elementar.",
            "Aumento instantâneo da profundidade da represa decorrente da digestão ácida do lodo.",
            "Transformação espontânea dos peixes carnívoros em animais terrestres quadrúpedes.",
            "Elevação dos teores de oxigênio dissolvido em todas as camadas profundas da represa."
        ],
        "res": "O bloom (floração) de microalgas e cianobactérias cria uma mancha superficial verde opaca ('bloom') que bloqueia a passagem de luz solar para os estratos submersos."
    },
    {
        "enunciado": "Ainda sobre o colapso eutrófico da represa citada, a consequência letal subsequente que culmina na mortandade em massa de peixes aeróbicos é:",
        "correta": "A decomposição aeróbica massiva das algas mortas por bactérias heterotróficas, que esgota o oxigênio dissolvido na água (anoxia).",
        "distratores": [
            "A ingestão compulsória de rochas sedimentares que quebra a dentição de todos os peixes.",
            "A evaporação completa de toda a água da represa em menos de vinte e quatro horas de sol.",
            "A queima espontânea do fitoplâncton decorrente do excesso de gás metano superficial.",
            "A redução forçada do volume de sangue de animais aquáticos por efeito osmótico salino."
        ],
        "res": "Com a morte das algas, bactérias decompositoras aeróbicas proliferam e consomem o O2 dissolvido; a anoxia resultante asfixia peixes e outros organismos aeróbicos."
    },
    {
        "enunciado": "As micorrizas (associações mutualistas entre fungos do solo e raízes de plantas) desempenham um papel decisivo no ciclo biogeoquímico do fósforo porque:",
        "correta": "As hifas fúngicas ampliam exponencialmente a área de exploração do solo e secretam fosfatases que solubilizam o fosfato fixado.",
        "distratores": [
            "Os fungos transformam átomos de carbono inorgânico em moléculas lineares de fosfato puro.",
            "As hifas impedem que a água da chuva entre em contato com os poros das raízes vegetais.",
            "Os micélios decompõem a madeira da planta para liberar fósforo direto para as folhas altas.",
            "A associação elimina a necessidade de fotossíntese tornando o vegetal quimiossintetizante."
        ],
        "res": "Como o íon fosfato tem baixíssima mobilidade e solubilidade no solo, a vasta rede de hifas micorrízicas amplia o alcance radicular e solubiliza o fosfato para a planta."
    },
    {
        "enunciado": "A 'Bomba Biótica' formulada por Gorshkov e Makarieva postula que as grandes florestas tropicais contínuas funcionam como motores hidrológicos planetários porque:",
        "correta": "A condensação vigorosa do vapor transpirado pela floresta reduz a pressão atmosférica local, atraindo os ventos oceânicos carregados de umidade para o interior do continente.",
        "distratores": [
            "As folhas das árvores produzem energia nuclear fria que aquece as nuvens estratosféricas.",
            "A transpiração das árvores consome toda a chuva do continente mantendo o solo sempre árido.",
            "As raízes das árvores amazônicas bombeiam água salgada direto do leito do Oceano Pacífico.",
            "A floresta repele mecanicamente todas as correntes de ventos alísios em direção à África."
        ],
        "res": "A rápida condensação do vapor sobre a floresta cria uma zona permanente de baixa pressão que 'suga' ar úmido do oceano para dentro do continente, mantendo as chuvas."
    },
    {
        "enunciado": "Em ecologia do solo, o processo de amonificação (ou mineralização do nitrogênio) é realizado principalmente por:",
        "correta": "Bactérias e fungos decompositores que hidrolisam proteínas, ureia e ácidos nucleicos de restos orgânicos mortos, liberando amônia (NH3/NH4+).",
        "distratores": [
            "Plantas carnívoras que absorvem N2 diretamente das correntes de ar superficiais.",
            "Animais carnívoros de topo que excretam cristais de amônia pura em suas fezes duras.",
            "Bactérias Nitrobacter que oxidam nitrato para sintetizar moléculas de amido foliar.",
            "Algas unicelulares marinhas que fundem nitrogênio atmosférico em rochas ígneas."
        ],
        "res": "A amonificação decompõe a matéria orgânica nitrogenada (cadáveres, fezes, urina), convertendo grupos amina em amônia livre no solo."
    },
    {
        "enunciado": "A queima descontrolada de combustíveis fósseis e o desmatamento na Amazônia afetam conjuntamente quais ciclos biogeoquímicos de forma mais imediata e profunda?",
        "correta": "Os ciclos do carbono (pela emissão massiva de CO2) e da água (pela ruptura da evapotranspiração e dos rios voadores).",
        "distratores": [
            "Os ciclos do fósforo e do cálcio exclusivamente, sem qualquer impacto na atmosfera.",
            "Apenas o ciclo do oxigênio líquido do manto terrestre profundo sem afetar o clima.",
            "O ciclo do hélio estratosférico e do sódio marinho em águas continentais abertas.",
            "Nenhum ciclo biogeoquímico é mensuravelmente alterado por queimadas florestais."
        ],
        "res": "Queimadas liberam gigatoneladas de CO2 (aquecimento global) e eliminam a cobertura arbórea transpiradora (rompimento do fluxo de vapor dos rios voadores e secas)."
    },
    {
        "enunciado": "O processo de Haber-Bosch, inventado no início do século XX para a síntese química industrial de amônia a partir de N2 e H2 sob alta pressão e temperatura, provocou no ciclo global do nitrogênio:",
        "correta": "A duplicação da quantidade total de nitrogênio reativo biologicamente fixado na biosfera, superando a taxa de fixação biológica natural planetária.",
        "distratores": [
            "A extinção total de todas as bactérias do gênero Rhizobium e Nitrosomonas do planeta.",
            "A eliminação de todo o gás nitrogênio da atmosfera da Terra em menos de cinquenta anos.",
            "O congelamento imediato dos solos agrícolas europeus pela absorção de calor do ar.",
            "A interrupção de toda a fotossíntese vegetal por excesso de amônia no ar das cidades."
        ],
        "res": "A síntese industrial de fertilizantes via Haber-Bosch introduziu mais nitrogênio reativo no planeta do que todas as fontes biológicas naturais somadas, gerando eutrofização e poluição."
    },
    {
        "enunciado": "Nas águas dos oceanos, os íons de cálcio (Ca²⁺) e de bicarbonato (HCO3⁻) são utilizados por organismos marinhos calcificadores (como foraminíferos, cocolitoforídeos e corais) na reação biomineral de:",
        "correta": "Ca²⁺ + 2HCO3⁻ -> CaCO3 + CO2 + H2O, precipitando o carbonato de cálcio de suas carapaças e esqueletos.",
        "distratores": [
            "Ca²⁺ + CO2 -> CaO + C, sintetizando grafite puro no fundo das fossas abissais.",
            "Ca²⁺ + H2O -> CaH2 + O2, gerando combustão espontânea nas brânquias de moluscos.",
            "Ca²⁺ + PO4³⁻ -> Ca3(PO4)2, que decompõe o DNA celular de células epiteliais.",
            "Ca²⁺ + NaCl -> CaCl2 + Na, que acidifica a urina de baleias e focas marinhas."
        ],
        "res": "A calcificação combina cálcio e bicarbonato para formar as estruturas duras de carbonato de cálcio (CaCO3), liberando uma molécula de CO2 para o meio aquático."
    },
    {
        "enunciado": "Durante uma tempestade com intensa incidência de relâmpagos, ocorre uma via abiótica de fixação de nitrogênio. A física e química desse fenômeno consistem em:",
        "correta": "A energia das descargas elétricas quebra a ligação N≡N do N2, reagindo com o O2 atmosférico para formar óxidos de nitrogênio (NO e NO2) carreados pela chuva como ácido nítrico (HNO3).",
        "distratores": [
            "Os relâmpagos queimam o nitrogênio transformando-o instantaneamente em fósforo radioativo no solo.",
            "A eletricidade atrai os átomos de hidrogênio da estratosfera formando bolsas de gás metano explosivo.",
            "As descargas elétricas induzem mutações que transformam a água da chuva em amônia pura líquida.",
            "O trovão quebra os núcleos dos átomos de oxigênio liberando elétrons livres para a mitose."
        ],
        "res": "A alta energia do arco elétrico fornece energia de ativação para oxidar o N2 atmosférico em óxidos de nitrogênio que, solúveis na chuva, caem no solo como nitratos utilizáveis."
    },
    {
        "enunciado": "Em ecossistemas florestais tropicais maduros sobre solos muito intemperizados e pobres (como os latossolos amazônicos), a esmagadora maioria do estoque de fósforo e nutrientes minerais encontra-se concentrada:",
        "correta": "Na própria biomassa viva vegetal e na fina camada de serapilheira em rápida reciclagem na superfície do solo.",
        "distratores": [
            "Nos horizontes minerais profundos do subsolo rochoso a mais de cem metros de profundidade.",
            "Na água do lençol freático fóssil confinada abaixo das camadas sedimentares impermeáveis.",
            "Na atmosfera gasosa sob a forma de compostos aromáticos voláteis de fósforo orgânico.",
            "Nos esqueletos calcificados de répteis fósseis enterrados no início do Cambriano."
        ],
        "res": "Os solos amazônicos são velhos e lixiviados; a floresta sobrevive graças a um circuito fechado de ciclagem rápida: os nutrientes estão na serapilheira e na biomassa viva das árvores."
    },
    {
        "enunciado": "A queima de vegetação e a aplicação excessiva de fertilizantes químicos à base de nitrato de amônio liberam óxido nitroso (N2O) na atmosfera. O N2O é uma molécula preocupante para a climatologia global porque:",
        "correta": "É um potente gás de efeito estufa (cerca de 300 vezes mais eficaz no aquecimento global que o CO2) e atua na degradação do ozônio estratosférico.",
        "distratores": [
            "Bloqueia totalmente a respiração de mamíferos por ser um gás asfixiante tóxico imediato.",
            "Destrói o campo magnético da Terra permitindo a entrada descontrolada de meteoritos de ferro.",
            "Reage com a luz solar transformando o oxigênio gasoso da troposfera em hélio líquido estático.",
            "Diminui compulsoriamente a temperatura global empurrando o planeta para uma era glacial."
        ],
        "res": "O óxido nitroso (N2O) possui alto potencial de aquecimento global (~300 vezes superior ao CO2) e longo tempo de permanência atmosférica, catalisando perdas de O3 na estratosfera."
    },

    # =========================================================================
    # NÍVEL DIFÍCIL (Questões 41 a 60) — 3+ passos, resolução em Etapa 1 e Etapa 2
    # =========================================================================
    {
        "enunciado": "Em um hectare de cultivo intensivo de soja, estimou-se que a fixação biológica realizada por bactérias Rhizobium simbióticas incorpora 200 kg de nitrogênio/ano no sistema solo-planta. Se a cultura for colhida e os grãos de soja (que contêm 70% de todo o nitrogênio fixado pela planta) forem exportados da propriedade, qual será o saldo líquido de nitrogênio deixado no solo pelo hectare cultivado após a decomposição das raízes e palhada remanescentes?",
        "correta": "+60 kg de nitrogênio por hectare/ano.",
        "distratores": [
            "+140 kg de nitrogênio por hectare/ano.",
            "-70 kg de nitrogênio por hectare/ano.",
            "+200 kg de nitrogênio por hectare/ano.",
            "Zero absoluto, pois toda a biomassa de leguminosas é exportada."
        ],
        "res": "- **Etapa 1:** Calcular o nitrogênio exportado nos grãos colhidos: 70% de 200 kg = 0,70 * 200 = 140 kg de N retirados na colheita comercial.\n- **Etapa 2:** Calcular o resíduo biológico que permanece no solo: o saldo que fica nas raízes, nódulos e restos culturais é de 200 - 140 = +60 kg de nitrogênio/hectare/ano, enriquecendo o terreno para safras subsequentes."
    },
    {
        "enunciado": "Em um lago costeiro de 10.000 m³ de volume com concentração inicial de oxigênio dissolvido de 8,0 mg/L (saturado), um despejo clandestino de esgoto orgânico lançou 50 kg de matéria orgânica biodegradável com Demanda Bioquímica de Oxigênio (DBO) de 1,2 kg de O2 consumido por kg de esgoto. Sabendo que as bactérias decompositoras aeróbicas consomem o oxigênio dissolvido, qual será a concentração residual de oxigênio dissolvido no lago se não houver aeração imediata?",
        "correta": "2,0 mg/L (estado crítico de hipóxia para peixes aeróbicos).",
        "distratores": [
            "6,0 mg/L.",
            "0,0 mg/L (anoxia total imediata).",
            "4,5 mg/L.",
            "7,2 mg/L."
        ],
        "res": "- **Etapa 1:** Calcular o oxigênio total presente no lago e a demanda total de oxigênio: Oxigênio disponível = 10.000 m³ * 1.000 L/m³ * 8 mg/L = 80.000.000 mg = 80 kg de O2. Demanda consumida pelas bactérias = 50 kg de esgoto * 1,2 kg O2/kg = 60 kg de O2 consumidos.\n- **Etapa 2:** Calcular a concentração residual: Oxigênio restante = 80 - 60 = 20 kg de O2 = 20.000.000 mg. Concentração final = 20.000.000 mg / 10.000.000 L = 2,0 mg/L, gerando asfixia severa para a ictiofauna."
    },
    {
        "enunciado": "A medição de isótopos estáveis de carbono (razão ¹³C/¹²C expressa como δ¹³C) na atmosfera demonstra um declínio progressivo da proporção de ¹³C em relação ao ¹²C ao longo das últimas décadas (efeito Suess). Como a física nuclear e a ecologia vegetal explicam esse empobrecimento isotópico atmosférico?",
        "correta": "As plantas preferem incorporar o isótopo leve ¹²C durante a fotossíntese; a queima de combustíveis fósseis (biomassa fóssil vegetal antiga) injeta maciçamente ¹²C no ar, diluindo a proporção de ¹³C.",
        "distratores": [
            "A radiação cósmica solar transmutou todos os átomos de ¹³C em moléculas de nitrogênio líquido.",
            "As bactérias decompositoras consomem seletivamente apenas o carbono ¹³C nos oceanos do mundo.",
            "A respiração de animais vertebrados produz exclusivamente átomos pesados de carbono ¹³C no ar.",
            "A fotólise da água na estratosfera destrói os elétrons livres do carbono ¹³C atmosférico."
        ],
        "res": "- **Etapa 1:** Compreender o fracionamento biológico da enzima Rubisco: a fotossíntese discrimina contra o isótopo mais pesado (¹³C), fixando preferencialmente o mais leve (¹²C); portanto, toda a matéria orgânica e os combustíveis fósseis são isotopicamente empobrecidos em ¹³C.\n- **Etapa 2:** Interpretar a diluição antrópica (efeito Suess): a queima massiva de carvão, petróleo e gás despeja bilhões de toneladas de CO2 rico em ¹²C na atmosfera, diminuindo a proporção relativa de ¹³C e fornecendo a 'impressão digital' irrefutável de que o CO2 adicional provém de fósseis humanos."
    },
    {
        "enunciado": "Em uma bacia hidrográfica de 500 km² coberta por floresta nativa, a precipitação anual média é de 2.000 mm/ano. Medições hidrológicas demonstram que 75% desse volume pluviométrico retorna à atmosfera através de evapotranspiração florestal. Qual é o volume total de água líquida em metros cúbicos que a floresta devolve à atmosfera por ano através de sua biomassa vegetal?",
        "correta": "750.000.000 m³ de água/ano (750 milhões de metros cúbicos).",
        "distratores": [
            "1.000.000.000 m³ de água/ano.",
            "250.000.000 m³ de água/ano.",
            "500.000.000 m³ de água/ano.",
            "75.000.000 m³ de água/ano."
        ],
        "res": "- **Etapa 1:** Converter área e calcular o volume total precipitado: Área = 500 km² = 500 * 10^6 m² = 500.000.000 m². Lâmina d'água = 2.000 mm = 2,0 metros. Volume precipitado total = 500.000.000 m² * 2,0 m = 1.000.000.000 m³ de água (1 bilhão de m³).\n- **Etapa 2:** Calcular a parcela evapotranspirada: 75% de 1.000.000.000 m³ = 0,75 * 10^9 = 750.000.000 m³ de água reciclados para a atmosfera pelos estômatos das árvores da floresta."
    },
    {
        "enunciado": "A reação quimiossintética de nitrosação realizada pela bactéria Nitrosomonas no solo é representada pela equação simplificada: 2NH3 + 3O2 -> 2NO2- + 2H+ + 2H2O + Energia. A liberação contínua de íons H+ decorrente do uso excessivo de fertilizantes amoniacais em solos agrícolas tropicais acarreta como impacto edáfico direto:",
        "correta": "Acidificação progressiva do solo com lixiviação de cátions básicos nutritivos (Ca²⁺, Mg²⁺ e K⁺) e solubilização tóxica de alumínio (Al³⁺).",
        "distratores": [
            "Elevação instantânea do pH para valores alcalinos superiores a 11,0 matando as raízes.",
            "Transformação compulsória do solo em depósitos sedimentares de carvão fóssil puro.",
            "Paralisação completa da absorção de água radicular por congelamento osmótico das raízes.",
            "Precipitação forçada de nitrato em cristais insolúveis que quebram as pás dos arados."
        ],
        "res": "- **Etapa 1:** Analisar a estequiometria da reação: a oxidação de cada mol de amônia por *Nitrosomonas* libera íons H+ no microambiente edáfico.\n- **Etapa 2:** Avaliar as consequências geoquímicas no solo: o acúmulo de prótons H+ desloca cátions básicos essenciais (Ca²⁺, Mg²⁺, K⁺) das cargas negativas da argila, lixiviando-os com as chuvas e solubilizando íons tóxicos de Al³⁺, exigindo calagem corretiva periódica com calcário."
    },
    {
        "enunciado": "Um oceanógrafo coletou amostras de corais em uma barreira de recifes em uma zona marinha onde a saturação de aragonita (Ω_arag, a forma de carbonato de cálcio dos corais) caiu de 4,0 para 1,5 em decorrência da acidificação das águas. A consequência biofísica direta dessa alteração no recife consiste em:",
        "correta": "Desaceleração severa da taxa de calcificação dos corais, com dissolução líquida do esqueleto calcário excedendo a capacidade de regeneração biológica.",
        "distratores": [
            "Proliferação de moluscos bivalves que constroem conchas três vezes mais espessas e duras.",
            "Transformação das zooxantelas fotossintetizantes em predadores carnívoros de peixes ósseos.",
            "Substituição do esqueleto mineral de carbonato por exoesqueletos de quitina articulada.",
            "Congelamento imediato das águas superficiais em virtude da ausência de íons bicarbonato."
        ],
        "res": "- **Etapa 1:** Compreender o estado de saturação de aragonita (Ω_arag): valores de Ω > 1 indicam água supersaturada propícia à precipitação de CaCO3; valores de Ω próximos ou inferiores a 1 tornam o esqueleto termodinamicamente instável e solúvel.\n- **Etapa 2:** Analisar a resposta fisiológica dos corais: com Ω caindo para 1,5, a energia metabólica requerida para precipitar calcário aumenta drasticamente, diminuindo o crescimento esquelético e tornando as colônias frágeis à quebra por tempestades e bioerosão."
    },
    {
        "enunciado": "Em um experimento de rotação de culturas, avaliou-se a retenção de fósforo em um latossolo argiloso rico em óxidos de ferro e alumínio (gibbsita e goethita). Ao aplicar superfosfato simples solúvel, constatou-se que 80% do fósforo foi 'fixado' pelo solo tornando-se indisponível para as plantas no primeiro ano. Qual mecanismo químico de quimiossorção governa essa imobilização do fósforo em solos tropicais?",
        "correta": "Adsorção específica do ânion fosfato (PO4³⁻) nas superfícies oxidadas de ferro e alumínio através de troca de ligantes com grupos hidroxila, formando complexos de esfera interna insolúveis.",
        "distratores": [
            "Evaporação acelerada do fósforo para a estratosfera sob a forma de gás fosfina inflamável.",
            "Digestão celular do fósforo inorgânico por bactérias que o convertem em nitrogênio gasoso.",
            "Quebra nuclear do núcleo dos átomos de fósforo liberando átomos de silício radioativo puro.",
            "Formação de pontes de hidrogênio voláteis que se dissolvem instantaneamente nas folhas da soja."
        ],
        "res": "- **Etapa 1:** Analisar a mineralogia de latossolos tropicais intemperizados: a abundância de óxidos e hidróxidos de Fe e Al confere sítios reativos altamente ávidos por ânions fosfato.\n- **Etapa 2:** Caracterizar a quimiossorção (fixação do fósforo): o fosfato estabelece ligações covalentes com a superfície dos óxidos (complexos de esfera interna), ligando-se fortemente e impedindo que as raízes o absorvam da solução do solo, exigindo adubações fosfatadas frequentes e uso de micorrizas."
    },
    {
        "enunciado": "A hipótese do 'Ferro Fertilizador' postulada pelo oceanógrafo John Martin preconiza que grandes extensões de oceanos com altos teores de nutrientes principais (nitrato e fosfato), mas com escassa biomassa fitoplanctônica (zonas marinhas com alto teor de nutrientes e baixa taxa de clorofila), são limitadas primordialmente por escassez de ferro biodisponível. Qual é a justificativa bioquímica que vincula o ferro à absorção de nitrogênio e à fotossíntese?",
        "correta": "O ferro é cofator catalítico indispensável dos citocromos e fotossistemas da fotossíntese, bem como das enzimas nitrogenase e nitrato redutase na assimilação de nitrogênio.",
        "distratores": [
            "O ferro substitui o átomo central de magnésio na molécula de clorofila durante a noite oceânica.",
            "O ferro atua como o principal aceptor final de elétrons na síntese de lipídios da membrana plasmática.",
            "O ferro reage com a água do mar gerando glicose líquida pura sem a necessidade de luz solar.",
            "O ferro impede que peixes carnívoros de topo consumam microalgas fitoplanctônicas na superfície."
        ],
        "res": "- **Etapa 1:** Identificar o papel enzimático do ferro: proteínas cruciais no transporte de elétrons fotossintéticos (ferredoxina, citocromos) contêm centros ferro-enxofre ou grupos heme.\n- **Etapa 2:** Conectar ao ciclo do nitrogênio: as enzimas nitrato redutase e nitrogenase exigem ferro para operar; sem ferro solúvel em quantidade suficiente, o fitoplâncton das essas regiões oceânicas abertas não consegue reduzir nitrato nem processar luz eficientemente, limitando o crescimento primário global."
    },
    {
        "enunciado": "Um modelo ecológico analisa as consequências do derretimento acelerado do 'permafrost' (camada de solo permanentemente congelado das tundras e taigas boreais do Hemisfério Norte) induzido pelo aquecimento global. Sob a ótica do ciclo do carbono e das mudanças climáticas, o grande perigo desse processo reside em:",
        "correta": "Descongelamento de gigantescas reservas de biomassa vegetal antiga que sofrerão decomposição anaeróbica em terrenos alagados, liberando bilhões de toneladas de gás metano (CH4) em um ciclo de retroalimentação positiva desestabilizador.",
        "distratores": [
            "Congelamento instantâneo de toda a atmosfera planetária provocando uma glaciação global permanente.",
            "Extinção imediata de todas as bactérias metanogênicas por intoxicação com oxigênio líquido.",
            "Aumento da taxa de fixação de fósforo mineral que transformará a tundra em rochas calcárias secas.",
            "Diminuição dos teores de vapor de água atmosférico com cessação definitiva de chuvas no mundo."
        ],
        "res": "- **Etapa 1:** Analisar o reservatório fóssil do permafrost: o solo congelado estoca cerca de 1.500 bilhões de toneladas de carbono orgânico preservado pelo frio milenar.\n- **Etapa 2:** Analisar a retroalimentação climática (*feedback* positivo): ao descongelar, solos encharcados tornam-se anóxicos; arqueias metanogênicas decompõem a matéria e liberam metano (CH4, potente gás de efeito estufa); mais metano aquece ainda mais o clima, descongelando mais permafrost em um circuito vicioso perigoso."
    },
    {
        "enunciado": "Em uma estação de tratamento de esgoto biológica (ETE), utiliza-se o processo de lodos ativados com aeração contínua seguida de decantação e desnitrificação anóxica. Se um operador cometer o erro de interromper a aeração do tanque aeróbico por 48 horas seguidas, qual falha biogeoquímica imediata ocorrerá no tratamento do efluente?",
        "correta": "Paralisação das bactérias Nitrosomonas e Nitrobacter por ausência de O2, impedindo a nitrificação e deixando o efluente carregado de amônia tóxica.",
        "distratores": [
            "Multiplicação acelerada de peixes predadores que consumirão toda a água da estação de tratamento.",
            "Transformação espontânea do nitrato residual em cristais de fósforo puro de alta dureza.",
            "Aumento compulsório do oxigênio dissolvido através de respiração celular anaeróbica invertida.",
            "Cura automática da amônia por decomposição fúngica acelerada sem consumo de energia."
        ],
        "res": "- **Etapa 1:** Compreender a exigência fisiológica da nitrificação: *Nitrosomonas* e *Nitrobacter* são bactérias quimiolitoautotróficas estritamente aeróbicas que exigem oxigênio como aceptor final de elétrons para oxidar NH3 e NO2-.\n- **Etapa 2:** Avaliar o colapso por anoxia: na ausência de aeração artificial forçada, a nitrificação cessa; a amônia não é convertida em nitrato, e o efluente liberado no corpo receptor conterá altas cargas de amônia livre tóxica para a vida aquática."
    },
    {
        "enunciado": "A queima em larga escala de turfeiras tropicais na Indonésia para plantio de palma de óleo (óleo de dendê) expõe horizontes orgânicos de até 10 metros de profundidade. A queima e oxidação dessas turfeiras representam uma perturbação extrema do ciclo do carbono porque:",
        "correta": "Convertem um dos mais massivos sumidouros terrestres de carbono estável milenar em uma gigantesca fonte emissora de CO2 e fuligem na atmosfera.",
        "distratores": [
            "Aceleram a taxa de fotossíntese nos oceanos globais aumentando o tamanho dos corais pétreos.",
            "Eliminam todo o oxigênio gasoso da atmosfera do Sudeste Asiático por tempo indeterminado.",
            "Transformam os solos queimados em depósitos de rochas de granito impenetráveis por raízes.",
            "Bloqueiam a fixação biológica de nitrogênio em todas as florestas temperadas do Hemisfério Norte."
        ],
        "res": "- **Etapa 1:** Identificar o papel das turfeiras: acumulam matéria vegetal não decomposta ao longo de milhares de anos sob água anóxica, atuando como imensos depósitos de carbono estável.\n- **Etapa 2:** Avaliar a combustão: ao drenar e queimar as turfeiras, o carbono milenar estocado entra em combustão contínua subterrânea difícil de apagar, emitindo centenas de milhões de toneladas de CO2 e poluentes atmosféricos graves."
    },
    {
        "enunciado": "Em uma fazenda de gado leiteiro com 500 vacas em confinamento, os dejetos líquidos são direcionados para um biodigestor anaeróbico hermeticamente fechado. O efluente digerido que sai do fundo do biodigestor (biofertilizante) apresenta elevados teores de nitrogênio amoniacal e fosfato, enquanto o topo libera biogás. A eficiência ecológica e sustentável desse sistema reside em:",
        "correta": "Capturar o gás metano (CH4) para geração de energia limpa no local e reciclar o nitrogênio e o fósforo líquidos como biofertilizante no solo.",
        "distratores": [
            "Destruir completamente todos os átomos de carbono impedindo que eles voltem à biosfera terrestre.",
            "Eliminar a necessidade de oxigênio na respiração celular das vacas confinadas no galpão leiteiro.",
            "Transformar os dejetos em compostos sintéticos de chumbo e mercúrio de alta densidade mineral.",
            "Impedir que as chuvas lavem o solo agrícola através da emissão contínua de ventos secos no ar."
        ],
        "res": "- **Etapa 1:** Avaliar o destino do carbono: as arqueias metanogênicas no digestor convertem matéria orgânica em metano (CH4); ao queimar o biogás, gera-se calor e eletricidade, substituindo fósseis e evitando a emissão direta de CH4 (que tem 28 vezes mais efeito estufa que o CO2 residual).\n- **Etapa 2:** Avaliar o destino dos nutrientes: o lodo líquido residual contém nitrogênio e fósforo mineralizados prontamente assimiláveis por plantas, fechando o ciclo de nutrientes e dispensando fertilizantes químicos sintéticos."
    },
    {
        "enunciado": "A teoria da bomba biótica amazônica estabelece que a taxa de evapotranspiração sobre a floresta contínua supera a evaporação sobre o Oceano Atlântico adjacente na mesma latitude. Essa disparidade termodinâmica é causada pelo fato de que:",
        "correta": "O dossel florestal estratificado multiandar desenvolve uma área foliar cumulativa (Índice de Área Foliar) de 5 a 8 m² de folhas para cada 1 m² de solo, multiplicando a superfície de evaporação.",
        "distratores": [
            "A água da floresta é composta por átomos de oxigênio com peso molecular duas vezes menor que o marinho.",
            "As árvores aquecem o solo até a temperatura de ebulição da água em todos os dias de verão.",
            "A radiação solar atinge unicamente as florestas tropicais, sendo repelida pelas águas oceânicas.",
            "As copas das árvores realizam fotossíntese utilizando calor corporal gerado por mamíferos arborícolas."
        ],
        "res": "- **Etapa 1:** Analisar a área superficial ativa: o oceano é uma superfície líquida plana bidimensional (1 m² de superfície d'água por m² horizontal).\n- **Etapa 2:** Analisar a arquitetura tridimensional da floresta: a floresta amazônica possui múltiplos estratos com Índice de Área Foliar (IAF) elevado (5 a 8 m² de folhas transpirando por m² de terreno); somado às raízes profundas que buscam água no subsolo durante a seca, a floresta bombeia mais vapor d'água que o próprio oceano aberto."
    },
    {
        "enunciado": "Em uma análise de águas subterrâneas de uma região com histórico de uso massivo de adubos químicos solúveis, detectou-se concentração de nitrato (NO3-) de 65 mg/L (o limite máximo de potabilidade pela OMS é de 50 mg/L). O consumo prolongado dessa água contaminada por bebês lactentes acarreta o risco clínico de:",
        "correta": "Metemoglobinemia (síndrome do bebê azul), provocada pela redução do nitrato a nitrito no trato digestivo, que oxida o Fe²⁺ da hemoglobina a Fe³⁺ impedindo o transporte de oxigênio.",
        "distratores": [
            "Calcificação precoce das articulações dos joelhos decorrente de precipitação de cristais de apatita.",
            "Aceleração descontrolada do crescimento corporal que duplica a estatura em menos de dois meses.",
            "Perda irreversível da audição por digestão enzimática da membrana do tímpano auricular.",
            "Desenvolvimento de bipedismo involuntário com curvatura exagerada dos ossos dos membros superiores."
        ],
        "res": "- **Etapa 1:** Analisar a rota patológica no organismo infantil: em lactentes, o pH gástrico menos ácido favorece bactérias que reduzem nitrato (NO3-) a nitrito (NO2-).\n- **Etapa 2:** Compreender a formação de metemoglobina: o nitrito absorvido no sangue oxida o ferro ferroso (Fe²⁺) da hemoglobina em ferro férrico (Fe³⁺); a metemoglobina resultante é incapaz de ligar e transportar oxigênio molecular, provocando hipóxia tecidual grave, cianose (coloração azulada da pele) e asfixia celular."
    },
    {
        "enunciado": "Em um manguezal estuarino, avaliou-se o ciclo biogeoquímico do carbono sob a perspectiva do 'Carbono Azul' (Blue Carbon). Qual mecanismo biofísico confere aos ecossistemas costeiros (manguezais e marismas) uma capacidade de estocagem de carbono por hectare substancialmente superior à de florestas terrestres maduras?",
        "correta": "O solo lamoso saturado de água salobra é anóxico, suprimindo quase totalmente a decomposição microbiana aeróbica e acumulando carbono orgânico por séculos nos sedimentos profundos.",
        "distratores": [
            "As árvores de mangue transformam o carbono gasoso em moléculas metálicas de chumbo inorgânico.",
            "As folhas de mangue realizam quimiossíntese subterrânea utilizando calor das marés oceânicas de lua cheia.",
            "Os caranguejos trituram o carbono em partículas subatômicas que se fundem ao calcário das conchas.",
            "Os manguezais não realizam respiração celular celular em nenhuma de suas raízes respiratórias aéreas."
        ],
        "res": "- **Etapa 1:** Avaliar as florestas terrestres: grande parte do carbono acumula-se na madeira viva; ao morrerem, troncos sofrem decomposição aeróbica rápida e o CO2 retorna à atmosfera, atingindo equilíbrio dinâmico no clímax.\n- **Etapa 2:** Avaliar os manguezais (Carbono Azul): os sedimentos de mangue acumulam-se continuamente sob marés em condições anóxicas profundas; a ausência de oxigênio impede a respiração de decompositores fúngicos e bacterianos eficientes, retendo o carbono orgânico no lodo por séculos ou milênios."
    },
    {
        "enunciado": "A fotólise da água na fotossíntese é catalisada pelo Complexo de Evolução do Oxigênio (OEC), localizado na face luminal do Fotossistema II nas membranas dos tilacoides. Esse complexo enzimático depende criticamente de um cluster inorgânico de íons metálicos composto por:",
        "correta": "Quatro átomos de manganês e um átomo de cálcio (cluster Mn4CaO5).",
        "distratores": [
            "Seis átomos de ferro associados a três moléculas de chumbo purificado.",
            "Cobre metálico puro ligado a cadeias peptídicas de hemoglobina foliar.",
            "Zinco eletrolítico conectado a anéis de clorofila livre no estroma.",
            "Três átomos de mercúrio combinados a enxofre inorgânico do solo."
        ],
        "res": "- **Etapa 1:** Localizar a maquinaria da quebra da água: a oxidação de 2H2O em O2 + 4H+ + 4e- ocorre no Fotossistema II (PSII) das plantas e cianobactérias.\n- **Etapa 2:** Identificar o centro catalítico: o sítio ativo é o cluster inorgânico *Mn4CaO5*, cujos múltiplos estados de oxidação do manganês (transições sucessivas de estados de oxidação) acumulam o potencial redox de quatro fótons para quebrar a molécula de água e gerar todo o O2 da biosfera."
    },
    {
        "enunciado": "O derramamento maciço de petróleo cru no litoral (maré negra) provoca a formação de uma extensa película oleosa opaca que flutua sobre a superfície da água. Do ponto de vista dos ciclos biogeoquímicos e da bioenergética marinha, o impacto imediato mais destrutivo dessa camada é:",
        "correta": "O bloqueio físico da penetração da radiação luminosa solar e a interrupção da difusão gasosa de oxigênio entre a atmosfera e a coluna d'água, colapsando a fotossíntese do fitoplâncton.",
        "distratores": [
            "A conversão instantânea de toda a água salgada oceânica em ácido sulfúrico concentrado efervescente.",
            "A proliferação descontrolada de árvores de grande porte nas areias da praia que devoram os peixes.",
            "A quebra mecânica dos núcleos de átomos de hidrogênio gerando reações de fissão nuclear nos corais.",
            "A aceleração forçada da evapotranspiração que esvazia as baías litorâneas em poucas semanas."
        ],
        "res": "- **Etapa 1:** Analisar a barreira óptica: a película de hidrocarbonetos bloqueia a luz na zona fótica, impedindo a fotossíntese do fitoplâncton e macroalgas, a base trófica oceânica.\n- **Etapa 2:** Analisar a barreira respiratória: a cobertura oleosa impede a difusão gasosa do O2 atmosférico para a água; combinada com a ação de bactérias hidrocarbonoclásticas que consomem oxigênio ao degradar o óleo, instala-se hipóxia profunda no ecossistema costeiro."
    },
    {
        "enunciado": "A queima de combustíveis fósseis contendo impurezas de enxofre (como carvão mineral e óleo diesel pesado) libera dióxido de enxofre (SO2) na troposfera. Ao reagir com oxidantes fotoquímicos e vapor de água, o SO2 transforma-se em ácido sulfúrico (H2SO4), precipitando como chuva ácida. O impacto edáfico do ácido sulfúrico no ciclo dos nutrientes vegetais consiste em:",
        "correta": "Lixiviação severa de cátions essenciais (como cálcio, magnésio e potássio) e liberação de íons tóxicos de alumínio no solo, danificando os ápices radiculares das árvores.",
        "distratores": [
            "Neutralização completa de todos os ácidos do solo elevando a fertilidade das lavouras em três vezes.",
            "Transformação do solo em rochas magmáticas impenetráveis por qualquer tipo de microrganismo.",
            "Estimulação forçada da síntese de clorofila nas raízes das plantas que passam a respirar gás cloro.",
            "Eliminação definitiva de toda a evapotranspiração florestal mantendo as nuvens sempre estáveis."
        ],
        "res": "- **Etapa 1:** Analisar a química da deposição ácida no solo: os íons H+ e sulfato (SO4²⁻) da chuva ácida infiltram-se no horizonte A do solo florestal.\n- **Etapa 2:** Identificar a perturbação nos nutrientes: os prótons H+ desprendem os nutrientes catiônicos (Ca²⁺, Mg²⁺) do complexo argilomineral, lavando-os para os lençóis freáticos e mobilizando Al³⁺ tóxico, o que queima as coifas radiculares e leva ao enfraquecimento e morte de florestas (Waldsterben)."
    },
    {
        "enunciado": "Em um estuário costeiro, bactérias anaeróbicas facultativas realizam o processo de 'Anammox' (Oxidação Anaeróbica da Amônia), descoberto recentemente pela microbiologia. Essa via metabólica acopla a oxidação da amônia à redução do nitrito sob anoxia: NH4⁺ + NO2⁻ -> N2 + 2H2O. Qual é a importância ecológica global do processo Anammox para o ciclo do nitrogênio?",
        "correta": "Atua como uma rota biológica direta de remoção de nitrogênio reativo aquático e devolução de N2 para a atmosfera, respondendo por até 50% de toda a produção marinha de N2.",
        "distratores": [
            "Transforma a água salgada do mar em água doce potável sem qualquer custo de energia osmótica.",
            "Substitui a fotossíntese nos oceanos profundos permitindo que peixes carnívoros sintetizem amido puro.",
            "Elimina compulsoriamente todo o oxigênio gasoso da atmosfera do planeta em ciclos de maré alta.",
            "Cria átomos de fósforo radioativo a partir da fusão mecânica de moléculas de água estuarina."
        ],
        "res": "- **Etapa 1:** Identificar o atalho metabólico do Anammox: ao contrário da desnitrificação clássica (que depende de carbono orgânico como doador de elétrons), o Anammox acopla amônio e nitrito de forma autotrófica.\n- **Etapa 2:** Avaliar a magnitude ecológica oceânica: em bacias marinhas e estuários anóxicos, o Anammox é responsável por 30% a 50% da conversão de compostos nitrogenados reativos de volta a N2 inerte, sendo peça-chave no controle da eutrofização global."
    },
    {
        "enunciado": "Um filósofo da ciência afirma: 'O átomo de carbono que hoje integra a hemoglobina de seu sangue já esteve na molécula de celulose de um tronco de samambaia fóssil do período Carbonífero, no exoesqueleto de um trilobita paleozoico e na atmosfera da Terra primitiva'. Sob as leis biogeoquímicas da biosfera, essa proposição é cientificamente exata porque:",
        "correta": "A matéria atômica da Terra é finita e reciclada perpetuamente através das vias metabólicas e geológicas dos ciclos biogeoquímicos há bilhões de anos.",
        "distratores": [
            "O universo cria novos átomos de carbono dentro dos pulmões dos mamíferos a cada ciclo respiratório.",
            "Todos os seres vivos são cópias clonadas sintéticas a partir de um único organismo ancestral pré-cambriano.",
            "O carbono é o único elemento da tabela periódica que não sofre qualquer reação química com o oxigênio.",
            "A fotossíntese transforma compulsoriamente partículas subatômicas de luz solar em átomos de carbono novos."
        ],
        "res": "- **Etapa 1:** Aplicar a Lei da Conservação das Massas (Lavoisier) à biosfera: a Terra é um sistema fechado em relação à matéria; com raras exceções de meteoritos, a mesma dotação de átomos circula ininterruptamente desde a formação da crosta terrestre.\n- **Etapa 2:** Integrar os ciclos biogeoquímicos: através da fotossíntese, digestão, respiração, decomposição e intemperismo de rochas, os mesmos átomos de carbono transitam repetidamente entre a biosfera, litosfera, atmosfera e hidrosfera ao longo de centenas de milhões de anos de evolução biológica."
    }
]

def gerar_markdown():
    letras = ["A", "B", "C", "D", "E"]
    linhas = []

    linhas.append("---")
    linhas.append('série: "Ensino Médio"')
    linhas.append('disciplina: "Biologia"')
    linhas.append('objeto_de_conhecimento: "Ciclos Biogeoquímicos: Água, Carbono, Oxigênio, Nitrogênio e Fósforo"')
    linhas.append('ebook_fonte: "em-bio-c57-obj1-ciclos-biogeoquimicos-agua-carbono-nitrogenio-oxigenio-fosforo.md"')
    linhas.append('habilidades: "EM13CNT101, EM13CNT203, EM13CNT206, EM13CNT301, EM13CNT302"')
    linhas.append("total_exercicios: 60")
    linhas.append("distribuicao:")
    linhas.append("  basico: 20")
    linhas.append("  intermediario: 20")
    linhas.append("  dificil: 20")
    linhas.append("---")
    linhas.append("")
    linhas.append("# Banco de Exercícios — Ciclos Biogeoquímicos: Água, Carbono, Oxigênio, Nitrogênio e Fósforo")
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

        objeto = "Ciclos Biogeoquímicos: Água, Carbono, Oxigênio, Nitrogênio e Fósforo"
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
    linhas.append("1. AMABIS, José Mariano; MARTHO, Gilberto Rodrigues. *Biologia Moderna*. 1. ed. São Paulo: Moderna, 2016.")
    linhas.append("2. BEGON, Michael; TOWNSEND, Colin R.; HARPER, John L. *Ecologia: De Indivíduos a Ecossistemas*. 4. ed. Porto Alegre: Artmed, 2007.")
    linhas.append("3. BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.")
    linhas.append("4. LOPES, Sônia; ROSSO, Sergio. *Bio: Volume Único*. 3. ed. São Paulo: Saraiva, 2016.")
    linhas.append("5. NOBRE, Antonio Donato. *O Futuro Climático da Amazônia: Relatório de Avaliação Científica*. São José dos Campos: ARA, 2014.")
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
    caminho_draft = r"C:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\temp_draft_bio_em_c57.md"
    caminho_final = r"content/medio/volume-unico/biologia/cap-57-ciclos-biogeoquimicos-agua-carbono-nitrogenio-oxigenio-fosforo/ebooks/em-bio-c57-obj1-ciclos-biogeoquimicos-agua-carbono-nitrogenio-oxigenio-fosforo-exercicios.md"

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
        print("[SUCESSO] Capítulo 57 HOMOLOGADO com Exit Code 0!")
    else:
        print(f"[FALHA] Validador retornou código {res.returncode}")
        sys.exit(res.returncode)

if __name__ == "__main__":
    main()

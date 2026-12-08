# -*- coding: utf-8 -*-
"""
Script gerador da lista de exercícios de Ciências - 7º Ano - Capítulo 13
Habilidade: EF07CI14
Objeto: Camada de ozônio e radiação ultravioleta
Destino: content/fundamental-2/7-ano/ciencias/cap-13-camada-de-ozonio-radiacao-uv/ebooks/ef07ci14-exercicios.md
"""

import os
import subprocess
import re
import random

questoes_basicas = [
    (
        "Em qual camada da atmosfera terrestre concentra-se aproximadamente 90% de todo o gás ozônio planetário?",
        [
            "Na estratosfera, em altitudes situadas aproximadamente entre 15 e 50 quilômetros acima do solo.",
            "Na troposfera inferior, exclusivamente nos primeiros 500 metros próximos ao nível do mar.",
            "Na termosfera superior, onde as temperaturas ultrapassam 1000°C devido aos raios X solares.",
            "Na mesosfera média, em altitudes superiores a 85 quilômetros na transição para o espaço exterior.",
            "Na exosfera externa, onde os gases atmosféricos se dispersam no vácuo interplanetário."
        ],
        "A",
        "A chamada ozonosfera ou camada de ozônio situa-se na estratosfera, entre cerca de 15 km e 50 km de altitude, onde ocorrem as reações fotoquímicas de formação e quebra do ozônio."
    ),
    (
        "Qual é a fórmula química molecular da substância simples que forma o gás ozônio?",
        [
            "O₃, composto por três átomos de oxigênio ligados covalentemente.",
            "O₂, que representa o gás oxigênio diatômico comum que respiramos.",
            "CO₂, que corresponde ao gás dióxido de carbono da atmosfera.",
            "H₂O, correspondente à molécula da água no estado de vapor.",
            "CH₄, que representa a molécula do gás metano inflamável."
        ],
        "A",
        "O ozônio é uma forma alotrópica instável do elemento oxigênio constituída por três átomos de oxigênio (O₃)."
    ),
    (
        "Qual é a função biológica e ecológica primordial desempenhada pela camada de ozônio na estratosfera?",
        [
            "Filtrar e absorver a maior parte da radiação ultravioleta (UV) solar prejudicial às células vivas.",
            "Refletir 100% da luz visível para evitar que a escuridão atinja as florestas tropicais da Terra.",
            "Reter o gás hélio radioativo no interior da crosta terrestre para impedir vulcanismos violentos.",
            "Impedir a entrada de meteoritos e cometas por meio de uma barreira de chumbo gasoso denso.",
            "Gerar calor ilimitado para evaporar todos os mares e oceanos das regiões polares geladas."
        ],
        "A",
        "A camada de ozônio age como um escudo natural que absorve a radiação ultravioleta de alta frequência emitida pelo Sol, impedindo danos letais ao DNA de organismos vivos."
    ),
    (
        "Como se divide a radiação ultravioleta (UV) solar emitida em direção à atmosfera terrestre?",
        [
            "Em três faixas energéticas principais denominadas UV-A, UV-B e UV-C.",
            "Em duas categorias térmicas conhecidas como infravermelho curto e longo.",
            "Em ondas sonoras de baixa frequência audíveis apenas por cetáceos marinhos.",
            "Em feixes de micro-ondas de alta intensidade e feixes de raios gama artificiais.",
            "Em partículas alfa pesadas e raios cósmicos de origem extragaláctica pura."
        ],
        "A",
        "O espectro UV é dividido didática e biologicamente em UV-C (comprimento de onda mais curto e mais energético), UV-B (intermediário) e UV-A (comprimento mais longo e menos energético)."
    ),
    (
        "Dentre as faixas da radiação ultravioleta, qual delas é a mais energética e completamente barrada pela atmosfera?",
        [
            "A radiação UV-C, com comprimentos de onda inferiores a 280 nanômetros, totalmente absorvida pelo O₂ e O₃.",
            "A radiação UV-A, que possui os maiores comprimentos de onda e não é absorvida por nenhum gás.",
            "A radiação infravermelha, que possui frequência intermediária e refrata no vapor de água.",
            "A radiação de ondas de rádio comerciais de modulação em frequência (FM).",
            "A luz verde visível com comprimento de onda exatamente em 550 nanômetros."
        ],
        "A",
        "A radiação UV-C possui fótons altamente energéticos e letais ao DNA, mas é integralmente bloqueada pelo oxigênio molecular e pelo ozônio nas camadas superiores da atmosfera."
    ),
    (
        "Qual fração da radiação ultravioleta solar é parcialmente absorvida pelo ozônio e causa queimaduras solares na pele humana?",
        [
            "A radiação UV-B, responsável direta por eritemas, queimaduras solares agudas e mutações genéticas no DNA cutâneo.",
            "A luz vermelha visível, que penetra na derme sem transferir qualquer tipo de energia fotônica.",
            "A radiação cósmica de fundo, gerada na formação inicial do Universo primordial.",
            "O feixe de laser verde sintetizado em laboratórios industriais de fotônica.",
            "A radiação de micro-ondas utilizada na transmissão de dados via satélite de telecomunicação."
        ],
        "A",
        "A radiação UV-B é absorvida em grande parte (cerca de 90% a 95%) pela camada de ozônio, mas a fração residual que atinge o solo provoca eritemas solares, envelhecimento precoce e câncer de pele."
    ),
    (
        "O que representa a chamada radiação UV-A no contexto da incidência de radiação solar sobre a superfície terrestre?",
        [
            "É a faixa de radiação UV menos energética, pouco absorvida pelo ozônio, atingindo a superfície quase em sua totalidade.",
            "É uma radiação fria que resfria a água do mar até o congelamento instantâneo nas zonas tropicais.",
            "É a radiação que cura instantaneamente lesões no DNA de todos os animais vertebrados e invertebrados.",
            "É uma radiação inexistente nos raios solares que atinge a Terra exclusivamente a partir de lâmpadas LED.",
            "É o feixe eletromagnético que converte oxigênio líquido em hidrogênio gasoso no solo."
        ],
        "A",
        "A radiação UV-A (315 nm a 400 nm) é fracamente atenuada pela camada de ozônio, penetra profundamente na derme humana gerando radicais livres e envelhecimento precoce."
    ),
    (
        "Qual classe de compostos químicos sintéticos industriais foi a grande causadora da destruição da camada de ozônio no século XX?",
        [
            "Os clorofluorcarbonetos (CFCs), utilizados amplamente como fluidos refrigerantes e propelentes de aerossóis.",
            "Os sais minerais comuns dissolvidos na água potável, como cloreto de sódio e carbonato de cálcio.",
            "Os gases nobres atmosféricos, como hélio, neônio, argônio e criptônio em concentrações naturais.",
            "Os ácidos graxos vegetais presentes em óleos de cozinha e no azeite de oliva prensado a frio.",
            "Os adubos orgânicos fermentados à base de esterco bovino e restos de folhas secas compostadas."
        ],
        "A",
        "Os CFCs (compostos de carbono, cloro e flúor), muito estáveis na troposfera, alcançavam a estratosfera intactos, onde liberavam átomos de cloro livres que catalisavam a destruição do ozônio."
    ),
    (
        "O que é cientificamente denominado pela comunidade científica como 'buraco na camada de ozônio'?",
        [
            "Um afinamento drástico sazonal da concentração de ozônio estratosférico, especialmente notável sobre a Antártida.",
            "Uma perfuração física circular na atmosfera por onde o ar do planeta escapa direto para o espaço cósmico.",
            "Um túnel óptico permanente por onde nuvens de poeira lunar caem sobre os oceanos tropicais.",
            "Uma fratura geológica na crosta terrestre provocada por testes nucleares subterrâneos na Sibéria.",
            "A ausência absoluta de ar e oxigênio ao longo de todo o equador terrestre durante os equinócios."
        ],
        "A",
        "O termo 'buraco' é uma metáfora para descrever o afinamento acentuado na concentração de ozônio (valores abaixo de 220 Unidades Dobson), que ocorre ciclicamente na primavera sobre os polos, principalmente a Antártida."
    ),
    (
        "Como os átomos de cloro liberados pelos CFCs na estratosfera agem sobre as moléculas de ozônio?",
        [
            "Eles atuam como catalisadores químicos destrutivos, quebrando milhares de moléculas de ozônio sem se consumirem rapidamente.",
            "Eles colidem com as moléculas de ozônio e transformam todo o gás em diamantes sólidos suspensos no ar.",
            "Eles absorvem calor e convertem as moléculas de ozônio em vapor de água potável que cai como chuva doce.",
            "Eles formam uma blindagem metálica permanente que repele qualquer contato com fótons de radiação solar.",
            "Eles reagem com o ozônio criando gás carbônico mineral que aduba as florestas boreais canadenses."
        ],
        "A",
        "O cloro atua cataliticamente: um único radical de cloro (Cl•) reage com O₃ formando ClO e O₂, e depois é regenerado, podendo destruir dezenas de milhares de moléculas de ozônio."
    ),
    (
        "Qual tratado internacional histórico, assinado em 1987, estabeleceu metas globais para banir a produção e consumo de substâncias que destroem o ozônio?",
        [
            "O Protocolo de Montreal sobre Substâncias que Destroem a Camada de Ozônio.",
            "O Tratado de Tordesilhas sobre limites territoriais entre potências ibéricas ultramarinas.",
            "O Acordo de Bretton Woods para estruturação do sistema monetário e bancário internacional.",
            "O Protocolo de Kyoto para regulamentação de mísseis balísticos intercontinentais nucleares.",
            "A Convenção de Genebra sobre tratamento humanitário de prisioneiros de guerra em frentes de batalha."
        ],
        "A",
        "O Protocolo de Montreal (1987) foi o tratado ambiental mais bem-sucedido da história, conseguindo a adesão de quase todos os países para eliminar gradativamente os CFCs e outras substâncias depletoras de ozônio."
    ),
    (
        "Qual é a unidade padrão de medida internacionalmente empregada pelos cientistas para quantificar a espessura total da coluna de ozônio atmosférico?",
        [
            "A Unidade Dobson (DU).",
            "O Quilômetro Cúbico por Segundo (km³/s).",
            "O Cavalo-Vapor de Potência (cv).",
            "O Newton por Metro Quadrado (Pa).",
            "O Graus Celsius por Centímetro (°C/cm)."
        ],
        "A",
        "A espessura da camada de ozônio é medida em Unidades Dobson (DU). Uma espessura média global típica é de 300 DU (equivalente a uma lâmina de 3 mm de espessura de ozônio puro em condições normais de temperatura e pressão)."
    ),
    (
        "Por qual motivo fundamental a vida multicelular complexa esteve confinada aos oceanos profundos nos primeiros bilhões de anos da história da Terra?",
        [
            "Porque a ausência de oxigênio e ozônio na atmosfera permitia que a radiação UV letal esterilizasse a superfície emersa.",
            "Porque a temperatura do ar nos continentes era permanentemente superior ao ponto de fusão do ferro maciço.",
            "Porque a força da gravidade nos continentes empurrava instantaneamente qualquer animal para o centro do planeta.",
            "Porque a luz solar não alcançava a Terra antes do surgimento das árvores angiospermas tropicais.",
            "Porque os continentes não existiam e a Terra era uma esfera homogênea de gelo seco sem nenhum tipo de rocha."
        ],
        "A",
        "Sem a camada de ozônio, que depende do oxigênio atmosférico gerado pela fotossíntese de cianobactérias marinhas, a radiação UV de ondas curtas incidia com intensidade esterilizante sobre a terra firme, impedindo a colonização terrestre."
    ),
    (
        "Qual é a principal consequência biológica direta da exposição crônica e desprotegida da pele humana a altos índices de radiação UV-B?",
        [
            "Quebras e mutações no DNA celular epidérmico, aumentando o risco de câncer de pele (como o melanoma e carcinomas).",
            "Aumento da taxa de regeneração muscular transformando tecidos adiposos em ossos de cartilagem pura.",
            "Neutralização imediata de todas as infecções virais internas sem necessidade de ação dos anticorpos.",
            "Proliferação de pelos térmicos de lã natural para isolamento contra ventos polares e geadas.",
            "Modificação do tipo sanguíneo de indivíduos adultos de O positivo para sangue sintético imune à anemia."
        ],
        "A",
        "A radiação UV-B induz a formação de dímeros de timina no DNA celular cutâneo, gerando mutações que, se não reparadas satisfatoriamente pelas enzimas celulares, podem deflagrar o câncer de pele."
    ),
    (
        "Além da pele humana, qual estrutura dos olhos é gravemente afetada pela absorção continuada de doses excessivas de radiação ultravioleta?",
        [
            "O cristalino, cuja opacificação gradual induzida por fotolesões nas proteínas leva ao desenvolvimento precoce de catarata.",
            "O nervo óptico, que se converte em tecido muscular motor capaz de movimentar os dentes da mandíbula.",
            "Os cílios externos, que passam a produzir saliva doce para lubrificação das pálpebras superiores.",
            "As artérias temporais, que se fecham impedindo a circulação de oxigênio nos pulmões e no fígado.",
            "O esmalte dentário adjacente, que sofre corrosão ácida por indução de campos magnéticos nos globos oculares."
        ],
        "A",
        "A exposição excessiva à radiação UV sem proteção ocular adequada causa fotoceratite na córnea e degeneração das proteínas do cristalino, culminando em opacificação progressiva e catarata."
    ),
    (
        "Nos ecossistemas aquáticos, qual grupo de organismos microscópicos situados na base das cadeias alimentares marinhas sofre severos impactos com a elevação da radiação UV-B?",
        [
            "O fitoplâncton, cuja taxa fotossintética e viabilidade reprodutiva diminuem sob estresse foto-oxidativo por UV-B.",
            "Os tubarões-brancos adultos, que se tornam cegos imediatamente por ingestão de sal marinho enriquecido.",
            "As baleias-azuis misticetas, cujo sistema circulatório para de bombear sangue em águas superficiais abertas.",
            "Os corais fósseis petrificados há milhões de anos soterrados sob camadas de rochas sedimentares profundas.",
            "As bactérias anaeróbias quimiossintetizantes que habitam fissuras hidrotermais no leito abissal a 4.000 metros de profundidade."
        ],
        "A",
        "O fitoplâncton flutua na zona fótica superficial para captar luz e realizar fotossíntese; o excesso de UV-B danifica seus pigmentos e DNA, desestruturando a base de toda a teia trófica marinha."
    ),
    (
        "Qual das seguintes medidas preventivas é recomendada por dermatologistas e órgãos de saúde para proteção individual diária contra os danos da radiação UV?",
        [
            "Uso diário de protetor solar de amplo espectro com FPS adequado, óculos de sol com proteção UV e chapéus de abas largas.",
            "Exposição solar contínua e sem proteção entre 10h e 16h para estimular a queima rápida e engrossamento da derme.",
            "Substituição de roupas de tecido por coberturas plásticas transparentes que amplificam a passagem de radiação.",
            "Ingestão diária de dois litros de refrigerante açucarado para dissolver substâncias mutagênicas no estômago.",
            "Aplicação de óleos de cozinha inflamáveis na face e no pescoço para concentrar os raios solares em focos intensos."
        ],
        "A",
        "A fotoproteção eficaz envolve o uso de filtros solares com proteção contra UV-A e UV-B, barreiras físicas (chapéus, óculos de sol certificados, roupas) e evitar a exposição solar direta nos horários de maior incidência (10h às 16h)."
    ),
    (
        "Quem formulou originalmente em 1930 o conjunto teórico de reações fotoquímicas de formação e quebra em equilíbrio dinâmico do ozônio na estratosfera?",
        [
            "O geofísico e matemático britânico Sydney Chapman.",
            "O físico alemão Albert Einstein em sua teoria da relatividade geral cósmica.",
            "O biólogo inglês Charles Darwin ao descrever a seleção natural nas Ilhas Galápagos.",
            "O químico francês Antoine Lavoisier ao enunciar a lei de conservação das massas em recipientes fechados.",
            "O astrônomo italiano Galileu Galilei ao observar os quatro maiores satélites de Júpiter."
        ],
        "A",
        "Sydney Chapman propôs em 1930 o modelo fotoquímico pioneiro (conhecido como Ciclo de Chapman) que descreve o nascimento do ozônio a partir da fotólise do O₂ e seu equilíbrio na estratosfera."
    ),
    (
        "Por que as moléculas de CFCs representavam uma ameaça tão grande e duradoura para a estratosfera terrestre?",
        [
            "Porque eram extremamente inertes e estáveis na troposfera, não sendo lavadas pela chuva nem degradadas antes de atingirem a estratosfera.",
            "Porque eram altamente explosivas e entravam em combustão espontânea assim que saíam dos tubos de aerossol.",
            "Porque continham urânio enriquecido radioativo que desintegrava os átomos de nitrogênio da atmosfera baixa.",
            "Porque atraíam a água do mar evaporada gerando tempestades de granizo fervente em desertos continentais.",
            "Porque se convertiam instantaneamente em ácido sulfúrico concentrado corrosivo que queimava as asas dos aviões comerciais."
        ],
        "A",
        "A estabilidade química dos CFCs (não inflamáveis, não tóxicos e insolúveis em água na baixa atmosfera) foi exatamente o que permitiu sua permanência por décadas no ar, até migrarem intactos para a estratosfera."
    ),
    (
        "Qual é o comportamento esperado para a camada de ozônio nas próximas décadas caso todos os países signatários continuem respeitando as diretrizes do Protocolo de Montreal?",
        [
            "Recuperação paulatina dos níveis globais de ozônio aos patamares anteriores à década de 1980 até meados do século XXI.",
            "Destruição irreversível e desaparecimento total da atmosfera do planeta Terra até o final do ano vigente.",
            "Espessamento monstruoso do ozônio até a estratosfera atingir o solo e congelar todos os trópicos.",
            "Conversão gradual de todo o oxigênio atmosférico em monóxido de carbono venenoso e sufocante.",
            "Transformação do vapor de água das nuvens em gasolina pura sem necessidade de refino de petróleo."
        ],
        "A",
        "Avaliações científicas da OMM e da ONU confirmam que, graças ao banimento mundial dos CFCs pelo Protocolo de Montreal, a camada de ozônio está em lenta e sólida trajetória de recuperação, devendo retornar aos níveis de 1980 por volta de 2040 na maior parte do mundo e até 2066 sobre a Antártida."
    )
]

questoes_intermediarias = [
    (
        "Analise a equação química: O₂ + hν (UV-C, λ < 240 nm) → 2 O•. Qual é o papel dessa reação no equilíbrio da ozonosfera?",
        [
            "Ela representa a fotodissociação do oxigênio molecular, que produz os átomos livres de oxigênio necessários para formar o ozônio (O• + O₂ + M → O₃ + M).",
            "Ela retrata a combustão completa do gás carbônico transformando energia solar em eletricidade para tempestades tropicais.",
            "Ela ilustra a quebra irreversível do nitrogênio diatômico que gera poeira lunar na estratosfera equatorial.",
            "Ela descreve a precipitação de ozônio líquido sobre os polos da Terra sob a forma de neve ácida congelada.",
            "Ela mostra a condensação do vapor de água em cristais de gelo responsáveis pelo efeito estufa estratosférico."
        ],
        "A",
        "A primeira etapa do Ciclo de Chapman exige fótons muito energéticos (UV-C, λ < 240 nm) para quebrar a ligação dupla forte do O₂, gerando dois radicais de oxigênio (O•) altamente reativos que reagem com outro O₂ para gerar O₃."
    ),
    (
        "Por que a reação de formação do ozônio (O• + O₂ + M → O₃ + M) necessita da participação de um terceiro corpo colisional inerte 'M' (como N₂ ou O₂)?",
        [
            "Para absorver o excesso de energia cinética e vibracional gerado na união dos átomos, estabilizando termicamente a nova molécula de O₃.",
            "Para doar elétrons de valência radioativos que tornam a molécula de ozônio magnética e impenetrável à gravidade.",
            "Para catalisar a evaporação da água estratosférica gerando nuvens de granizo que neutralizam o calor solar.",
            "Para evitar que o oxigênio se ligue ao nitrogênio formando nitrato de potássio explosivo na alta atmosfera.",
            "Para acelerar a quebra do ozônio e impedir que a temperatura do ar caia a zero absoluto na mesosfera."
        ],
        "A",
        "Quando um átomo livre de oxigênio reage com O₂, a energia liberada na formação da ligação covalente precisa ser absorvida por uma molécula vizinha M (geralmente N₂ ou O₂) para que a molécula de O₃ não se dissocie instantaneamente no mesmo instante."
    ),
    (
        "Qual é a reação química que ocorre quando o ozônio absorve fótons de radiação UV-B (entre 240 nm e 315 nm), cumprindo seu papel protetor biológico?",
        [
            "O₃ + hν (UV-B) → O₂ + O•, convertendo energia luminosa potencialmente danosa em calor inofensivo na estratosfera.",
            "O₃ + hν (UV-B) → C + Cl₂ + H₂O, transformando ar limpo em fumaça de queimadas florestais urbanas.",
            "O₃ + hν (UV-B) → N₂O + CH₄, gerando gases de efeito estufa que resfriam instantaneamente os polos.",
            "O₃ + hν (UV-B) → 3 O₃², triplicando a densidade de ozônio gasoso a cada segundo sem consumo de oxigênio.",
            "O₃ + hν (UV-B) → H₂ + O₂, produzindo combustível fóssil líquido que se precipita em oceanos profundos."
        ],
        "A",
        "A fotólise protetora do ozônio consiste na absorção da radiação UV-B para quebrar o O₃ em uma molécula de O₂ e um radical O•. Essa energia fotônica é dissipada como energia térmica, aquecendo a estratosfera (inversão térmica) sem atingir a superfície."
    ),
    (
        "Considere as seguintes afirmativas sobre a radiação ultravioleta e o ozônio:\nI. A radiação UV-A estimula a síntese de vitamina D na pele humana com menor poder mutagênico que a UV-B.\nII. A camada de ozônio é responsável direta pela manutenção do oxigênio na troposfera.\nIII. Os compostos CFCs contêm flúor, cloro e carbono e não sofrem degradação na baixa atmosfera.\nEstá correto o que se afirma em:",
        [
            "I e III, apenas.",
            "I, II e III.",
            "II, apenas.",
            "II e III, apenas.",
            "Nenhuma das afirmativas."
        ],
        "A",
        "A afirmativa II está incorreta porque a taxa de oxigênio na troposfera é mantida pela fotossíntese e respiração biológica celular de autotróficos e heterótrofos, e não pela camada de ozônio em si. I e III são cientificamente exatas."
    ),
    (
        "Na Antártida, o fenômeno do afinamento acentuado da camada de ozônio manifesta-se de forma muito mais drástica do que no Ártico. Qual condição meteorológica e física exclusiva favorece essa diferença?",
        [
            "A formação do Vórtice Polar Antártico extremamente estável e isolado, associada a temperaturas ultrabaixas que criam Nuvens Estratosféricas Polares (NEPs).",
            "A presença de dezenas de indústrias químicas pesadas operando fábricas clandestinas de aerossóis no continente antártico.",
            "O impacto direto de meteoritos de ferro que removem fisicamente as moléculas de ar dos polos em intervalos de três meses.",
            "A ausência completa de luz solar durante todo o ano, impedindo qualquer reação química fotoquímica ou térmica.",
            "A erupção contínua de mais de duzentos vulcões submarinos de lava fria que sugam o oxigênio polar para as fossas abissais."
        ],
        "A",
        "O continente antártico é cercado por um oceano ininterrupto, o que favorece o isolamento do ar por um poderoso Vórtice Polar circular estável. As temperaturas descem abaixo de -78°C, formando Nuvens Estratosféricas Polares (NEPs) cujos cristais de gelo aceleram reações catalíticas heterogêneas de liberação de cloro ativo."
    ),
    (
        "Qual é o papel catalítico das superfícies dos cristais de gelo nas Nuvens Estratosféricas Polares (NEPs) durante a longa noite de inverno antártico?",
        [
            "Converter compostos reservatórios inativos de cloro (HCl e ClONO₂) em cloro molecular diatômico (Cl₂) na escuridão polar.",
            "Fundir os átomos de cloro com chumbo metálico para criar uma barreira física que bloqueia a gravidade terrestre.",
            "Consumir todo o oxigênio da troposfera para acelerar a condensação de dióxido de carbono líquido nas geleiras.",
            "Dissolver o ozônio e convertê-lo em água oxigenada pura que envenena o ecossistema bentônico polar.",
            "Repelir os ventos alísios do hemisfério norte impedindo a circulação de calor para as zonas temperadas."
        ],
        "A",
        "As reações heterogêneas na superfície dos cristais das NEPs convertem espécies 'reservatório' estáveis de cloro (HCl e ClONO₂) em Cl₂ e HOCl. Quando a primavera polar desponta com os primeiros raios de Sol, o Cl₂ sofre fotólise instantânea gerando uma tempestade de radicais Cl• livres que destroem o ozônio em massa."
    ),
    (
        "Por que o surgimento da luz solar no início da primavera polar (setembro/outubro no hemisfério sul) desencadeia a súbita queda na concentração de ozônio?",
        [
            "A luz solar fotodissocia o Cl₂ acumulado durante o inverno polar, liberando radicais livres de cloro atômico que iniciam a destruição cíclica em massa do O₃.",
            "O calor do Sol derrete instantaneamente toda a atmosfera transformando os gases em cristais de rocha magmática.",
            "Os fótons solares convertem todas as moléculas de oxigênio em átomos pesados de ferro que afundam na crosta terrestre.",
            "A radiação solar da primavera atrai asteroides de nitrogênio líquido que congelam a estratosfera até o colapso estrutural.",
            "O ozônio é repelido para a troposfera e causa chuva ácida concentrada que esteriliza o solo dos desertos equatoriais."
        ],
        "A",
        "Durante o inverno escuro, formou-se muito Cl₂ nas NEPs. Com o nascer do Sol primaveril, a radiação UV rompe as ligações Cl-Cl (fotólise), liberando Cl• em altíssima concentração, o qual destrói vorazmente o ozônio acumulado."
    ),
    (
        "Qual das seguintes substâncias NÃO pertencia à categoria primária das Substâncias Destruidoras da Camada de Ozônio (SDOs) controladas inicialmente pelo Protocolo de Montreal?",
        [
            "Dióxido de silício puro (sílica vítrea inerte mineral).",
            "CFC-11 (triclorofluorometano).",
            "CFC-12 (diclorodifluorometano).",
            "Halons contendo bromo (bromoclorodifluorometano).",
            "Tetracloreto de carbono (CCl₄)."
        ],
        "A",
        "O dióxido de silício (SiO₂) é areia e quartzo mineral inerte, não volátil e sem qualquer participação na química de destruição da camada de ozônio. CFCs, halons e tetracloreto de carbono são clássicas SDOs cloradas ou bromadas."
    ),
    (
        "Por que os compostos químicos contendo átomos de bromo (como os halons utilizados em extintores de incêndio) são ainda mais agressivos à camada de ozônio do que os CFCs clorados?",
        [
            "Porque o radical livre de bromo (Br•) é termodinâmica e cineticamente até 60 vezes mais eficiente e rápido na destruição do ozônio que o cloro.",
            "Porque os halons reagem com a gravidade terrestre gerando buracos negros em miniatura na atmosfera alta.",
            "Porque o bromo absorve oxigênio e cria minerais pesados que caem no solo como blocos de granito maciço.",
            "Porque os extintores de incêndio liberam vapor de mercúrio puro que destrói a camada de gelo polar por aquecimento radiativo.",
            "Porque o bromo não interage com a radiação solar e atua apenas por ondas sonoras inaudíveis no vácuo estratosférico."
        ],
        "A",
        "O bromo atômico (Br•) possui ciclos catalíticos mais velozes e forma menos espécies reservatório estáveis do que o cloro, o que confere a ele um Potencial de Destruição do Ozônio (ODP) dezenas de vezes maior."
    ),
    (
        "Qual foi o principal grupo químico desenvolvido industrialmente para substituir temporariamente os CFCs nos anos 1990 e por que eles precisaram de nova regulamentação posterior (Emenda de Kigali)?",
        [
            "Os HFCs (hidrofluorcarbonetos), que não destroem o ozônio por não terem cloro, mas atuam como potentes gases de efeito estufa com altíssimo GWP.",
            "Os compostos à base de tório radioativo, que explodiam motores de refrigeradores após algumas semanas de uso doméstico.",
            "Os álcoois pesados parafínicos, que solidificavam nos dutos de ar condicionado entupindo as tubulações com plástico rígido.",
            "As águas gaseificadas aromatizadas com limão, que corroíam as hélices dos ventiladores industriais.",
            "Os óxidos de chumbo em pó, que causavam tempestades de areia tóxica no interior de residências fechadas."
        ],
        "A",
        "Os HFCs não contêm cloro nem bromo e, portanto, seu ODP é zero (salvam o ozônio). Contudo, têm altíssimo potencial de aquecimento global (GWP milhares de vezes superior ao do CO₂). A Emenda de Kigali (2016) ao Protocolo de Montreal determinou a redução gradual de seu consumo."
    ),
    (
        "Como a concentração do ozônio varia verticalmente no perfil da atmosfera e por que ele atinge um pico na estratosfera média?",
        [
            "Porque há um equilíbrio ótimo entre a intensidade suficiente de fótons UV para fotodissociar O₂ e a densidade suficiente de moléculas de ar para a colisão tripla que forma O₃.",
            "Porque na estratosfera a gravidade terrestre é nula e as moléculas pesadas flutuam em anéis dourados ao redor do equador.",
            "Porque os aviões supersônicos comerciais injetam todo o ozônio do planeta através do escapamento de suas turbinas a jato.",
            "Porque na mesosfera todo o oxigênio é destruído pelo campo magnético da Lua durante as noites de quarto minguante.",
            "Porque o ozônio é atraído pelo calor dos vulcões terrestres e sobe em linha reta acumulando-se nas nuvens de chuva ácida."
        ],
        "A",
        "Na alta estratosfera e mesosfera há radiação UV abundante, mas a densidade do ar é baixa demais para permitir colisões moleculares frequentes. Na baixa troposfera há alta densidade, mas a radiação UV-C necessária quase não chega. O pico de ozônio ocorre entre 20 e 30 km, onde essas duas variáveis se maximizam mutuamente."
    ),
    (
        "Qual é a relação causal demonstrada entre a radiação UV-B e a formação de dímeros de pirimidina (como dímeros de timina) no código genético celular?",
        [
            "A radiação UV-B é diretamente absorvida pelas bases nitrogenadas do DNA celular, induzindo ligações covalentes anômalas entre timinas adjacentes que distorcem a dupla hélice.",
            "A radiação UV-B converte a adenina em ferro metálico sólido, quebrando a membrana plasmática por peso mecânico.",
            "A radiação UV-B transforma as proteínas histonas em açúcares simples que atraem formigas para o interior do núcleo celular.",
            "A radiação UV-B duplica os telômeros celulares de forma indefinida, tornando o ser humano imortal sem envelhecimento.",
            "A radiação UV-B quebra apenas a água intracelular gerando diamantes sintéticos inertes nas mitocôndrias."
        ],
        "A",
        "O espectro de absorção do DNA tem pico na faixa de 260 nm e se estende até o UV-B. A absorção de um fóton UV-B induz a ligação entre duas bases timina vizinhas na mesma fita de DNA (dímero de timina), travando a replicação e transcrição gênica e podendo gerar mutações carcinogênicas."
    ),
    (
        "Em termos de saúde pública e prevenção individual, o que indica o 'Índice Ultravioleta' (IUV) amplamente divulgado em boletins meteorológicos?",
        [
            "Uma escala internacional padronizada que estima a intensidade da radiação UV solar com potencial para causar queimaduras na pele ao meio-dia solar.",
            "O número exato de moléculas de ozônio que atravessam a roupa de um indivíduo a cada segundo de caminhada ao ar livre.",
            "A probabilidade de um raio cair sobre guarda-sóis de metal em praias oceânicas durante tempestades elétricas de verão.",
            "O teor de oxigênio presente na água da torneira em cidades localizadas acima de 2.000 metros de altitude.",
            "A quantidade de salitre marinho suspenso no ar costeiro capaz de oxidar para-choques de automóveis utilitários."
        ],
        "A",
        "O IUV varia de 1 a 11+ (baixo, moderado, alto, muito alto e extremo). Ele quantifica a intensidade da radiação eritematosa na superfície terrestre, orientando a população sobre os riscos e o tempo máximo de exposição sem proteção."
    ),
    (
        "Por que as regiões de altitudes elevadas (como a Cordilheira dos Andes ou o Planalto Brasileiro) registram valores de Índice Ultravioleta (IUV) significativamente superiores às regiões ao nível do mar na mesma latitude?",
        [
            "Porque a coluna de atmosfera acima do observador é menos espessa, resultando em menor absorção e dispersão dos raios UV pelo ar.",
            "Porque o topo das montanhas está geometricamente mais próximo do Sol em milhões de quilômetros de distância astronômica.",
            "Porque as rochas das montanhas contêm baterias elétricas naturais que emitem radiação UV gerada pela crosta subterrânea.",
            "Porque a umidade relativa do ar em altas montanhas é de 100% permanente, concentrando a luz como uma lente gigante.",
            "Porque os ventos de alta montanha expulsam todas as moléculas de ozônio para os polos deixando o céu totalmente vazio."
        ],
        "A",
        "A cada 1.000 metros de elevação na altitude, os níveis de radiação UV aumentam entre 10% e 12%, pois a coluna de ar atmosférico e de aerossóis que atenua a radiação é consideravelmente menor."
    ),
    (
        "Qual é o impacto ecológico documentado do aumento da incidência de radiação UV-B sobre as lavouras agrícolas terrestres (como soja, trigo e feijão)?",
        [
            "Danos aos fotossistemas vegetais, redução da taxa fotossintética, diminuição da biomassa aérea e queda de produtividade de grãos.",
            "Aceleração ilimitada do crescimento de raízes transformando pés de soja em árvores de madeira de lei de cinquenta metros.",
            "Fixação espontânea de ouro mineral nas folhas das plantas dispensando a utilização de fertilizantes nitrogenados.",
            "Resistência absoluta de todas as lavouras a pragas de insetos, fungos e vírus agrícolas sem necessidade de defensivos.",
            "Conversão das sementes de feijão em cascalho de basalto estéril incapaz de germinar em solos tropicais enriquecidos."
        ],
        "A",
        "O excesso de UV-B inibe o fotossistema II, causa foto-oxidação da clorofila e reduz a taxa de assimilação de carbono em muitas espécies de angiospermas cultivadas, prejudicando o rendimento das colheitas."
    ),
    (
        "O que distingue o 'ozônio estratosférico' (conhecido didaticamente como 'bom ozônio') do 'ozônio troposférico' (o 'mau ozônio')?",
        [
            "A localização: na estratosfera ele atua como protetor essencial filtrando raios UV; na troposfera (nível do solo) ele é um poluente tóxico secundário irritante às vias respiratórias.",
            "A estrutura química: na estratosfera ele é O₃ e na troposfera ele é um metal líquido altamente inflamável derivado do mercúrio.",
            "O estado físico: na estratosfera ele é um sólido cristalino em barras e na troposfera ele é um plasma que gera relâmpagos diários.",
            "A cor: na estratosfera ele é verde fosforescente visível a olho nu e na troposfera ele brilha em vermelho escuro brilhante.",
            "A toxicidade: na estratosfera ele é respirado por astronautas para cura de asma e na troposfera ele transforma poeira em açúcar."
        ],
        "A",
        "Quimicamente a molécula é idêntica (O₃). Porém, a 25 km de altitude ela protege a biosfera bloqueando raios UV ('bom ozônio'). Na troposfera, ao nível do solo, ele é formado por reações fotoquímicas de poluentes veiculares (NOx e COVs) sob sol forte, sendo um oxidante severo que inflama mucosas e danifica plantas ('mau ozônio')."
    ),
    (
        "Quais foram os cientistas laureados com o Prêmio Nobel de Química em 1995 por suas descobertas pioneiras sobre a química fotoquímica da formação e decomposição do ozônio por CFCs?",
        [
            "Paul Crutzen, Mario Molina e F. Sherwood Rowland.",
            "Isaac Newton, Galileu Galilei e Johannes Kepler.",
            "Louis Pasteur, Robert Koch e Alexander Fleming.",
            "Dmitri Mendeleev, Niels Bohr e Ernest Rutherford.",
            "James Watson, Francis Crick e Rosalind Franklin."
        ],
        "A",
        "Crutzen elucidou a química dos óxidos de nitrogênio na destruição do ozônio; Rowland e Molina publicaram em 1974 o artigo seminal na Nature prevendo que os CFCs destruíam a ozonosfera estratosférica, o que lhes rendeu conjuntamente o Nobel de Química em 1995."
    ),
    (
        "Por que as regiões tropicais, embora sejam as principais áreas globais onde o ozônio é ativamente sintetizado fotoquimicamente pelo Sol, apresentam colunas médias de ozônio mais finas do que as regiões de médias e altas latitudes?",
        [
            "Devido à Circulação de Brewer-Dobson, que transporta lentamente o ozônio produzido na estratosfera tropical em direção aos polos terrestres.",
            "Porque os animais das florestas tropicais consomem todo o ozônio da atmosfera por inalação noturna contínua.",
            "Porque a gravidade equatorial é três vezes mais fraca e expulsa o ozônio tropical em direção ao cinturão de asteroides.",
            "Porque as águas do Oceano Atlântico absorvem quimicamente todas as moléculas de ozônio por osmose reversa das marés.",
            "Porque a rotação da Terra gira as moléculas de ar no sentido horário desintegrando ligações químicas de oxigênio."
        ],
        "A",
        "A circulação estratosférica global (Circulação de Brewer-Dobson) ascende na região equatorial aquecida pelo Sol e viaja em direção aos polos, transportando e acumulando o ozônio nas latitudes médias e polares antes que ele desça."
    ),
    (
        "Como a queima de combustíveis em aeronaves comerciais subsônicas e jatos supersônicos na alta atmosfera pode interferir no equilíbrio do ozônio estratosférico?",
        [
            "Pela emissão direta de óxidos de nitrogênio (NOx), que entram em ciclos catalíticos semelhantes aos do cloro decompondo o ozônio em oxigênio molecular.",
            "Pelo atrito físico das asas dos aviões, que corta mecanicamente a camada de ozônio em tiras finas desprovidas de gás.",
            "Pela liberação de poeira de carvão vegetal que converte a luz visível em raios X de alta frequência cósmica.",
            "Pela sucção de oxigênio estratosférico para abastecer os passageiros impedindo qualquer reação fotoquímica natural.",
            "Pelo aquecimento mecânico das turbinas que evapora instantaneamente todos os átomos de nitrogênio do ar polar."
        ],
        "A",
        "Os óxidos de nitrogênio (NO e NO₂) emitidos pela queima de querosene de aviação em altas altitudes reagem cataliticamente: NO + O₃ → NO₂ + O₂ e NO₂ + O• → NO + O₂. O resultado líquido é a conversão de O₃ e O• em duas moléculas de O₂, consumindo o ozônio."
    ),
    (
        "Se uma pessoa utiliza um protetor solar com Fator de Proteção Solar (FPS) igual a 30 aplicado de forma correta e homogênea, qual é o significado biofísico desse índice?",
        [
            "O protetor permite que a pele tolere teoricamente uma dose de radiação UV-B 30 vezes maior antes de desenvolver eritema (queimadura avermelhada) do que toleraria sem o protetor.",
            "O produto transforma 30% da luz solar em água mineral pura refrescante que hidrata os tecidos da derme profunda.",
            "A pele ficará 100% blindada contra qualquer raio eletromagnético durante exatamente trinta dias consecutivos sem reaplicação.",
            "O indivíduo deve tomar trinta banhos de mar antes que o protetor comece a fazer qualquer efeito na camada córnea.",
            "O filtro solar absorve 30 moléculas de ar por centímetro cúbico para repelir os mosquitos transmissores de febre amarela."
        ],
        "A",
        "O FPS mede primariamente a proteção contra a radiação UV-B. Um FPS 30 significa que a dose eritematosa mínima (tempo/intensidade para queimar) é multiplicada por um fator de 30 em comparação com a pele desprotegida, filtrando cerca de 97% da radiação UV-B incidente."
    )
]

questoes_dificeis = [
    (
        "Em um laboratório de fotoquímica estratosférica, analisa-se o ciclo catalítico do cloro sobre o ozônio. O ciclo é descrito pelas etapas reacionais:\nEtapa A: Cl• + O₃ → ClO• + O₂\nEtapa B: ClO• + O• → Cl• + O₂\nReação global: O₃ + O• → 2 O₂.\nCom base na cinética e na termodinâmica dessa catálise homogênea, qual interpretação analítica elucida o impacto cumulativo do radical livre de cloro na estratosfera?",
        [
            "O radical Cl• atua como um autêntico catalisador que diminui a energia de ativação da quebra do ozônio, sendo regenerado intacto na Etapa B para reentrar no ciclo até dezenas de milhares de vezes.",
            "O cloro atua como reagente limitante estequiométrico que se consome na primeira colisão, exigindo bilhões de toneladas de CFC por molécula de ozônio destruída.",
            "A reação global gera calor infinito que vaporiza a atmosfera impedindo a formação de qualquer outra ligação química covalente no planeta.",
            "O radical ClO• é um composto inerte ultraestável que precipita imediatamente como sal de cozinha sólido sobre a superfície das geleiras polares.",
            "A velocidade da reação global independe da temperatura e ocorre com idêntica intensidade em qualquer camada atmosférica ou no vácuo espacial absoluto."
        ],
        "A",
        "Identificação do papel cinético do radical livre de cloro como catalisador reativo que reduz a energia de ativação da decomposição do ozônio.",
        "Demonstração de que a regeneração contínua do átomo de cloro permite a destruição cíclica em cadeia de milhares de moléculas de O₃ antes que ele seja temporariamente sequestrado por espécies reservatório."
    ),
    (
        "Durante o inverno polar antártico, o aprisionamento de massas de ar pelo Vórtice Polar e a queda térmica para valores inferiores a -78°C levam à formação de Nuvens Estratosféricas Polares Tipo I (compostas por tri-hidrato de ácido nítrico, HNO₃·3H₂O) e Tipo II (cristais de gelo puro). Considerando a química heterogênea envolvida, como essas nuvens viabilizam o subsequente esgotamento massivo do ozônio na primavera?",
        [
            "A superfície das nuvens catalisa a conversão dos reservatórios estáveis de HCl e ClONO₂ em Cl₂ gasoso e remove o HNO₃ da fase gasosa (desnitrificação), impedindo que o NO₂ sequestre o ClO recém-formado na primavera.",
            "As nuvens absorvem toda a gravidade do polo sul, permitindo que as moléculas de ozônio flutuem para a estratosfera do hemisfério norte sem retornar.",
            "Os cristais de ácido nítrico entram em combustão espontânea aquecendo a estratosfera a 500°C e calcinando todas as substâncias químicas presentes.",
            "As nuvens funcionam como espelhos parabólicos gigantes que concentram a radiação infravermelha noturna destruindo mecanicamente o oxigênio diatômico.",
            "A presença das nuvens impede a passagem de meteoros, diminuindo a densidade do ar e fazendo com que a atmosfera antártica se torne vácuo puro."
        ],
        "A",
        "Análise das reações heterogêneas superficiais na interface das NEPs que ativam quimicamente os reservatórios clorados (HCl + ClONO₂ → Cl₂ + HNO₃).",
        "Avaliação do fenômeno da desnitrificação e sedimentação, que remove óxidos de nitrogênio do ar estratosférico e impede a desativação do monóxido de cloro (ClO) após o nascer do Sol polar."
    ),
    (
        "Considere duas amostras de tecido biológico submetidas a diferentes espectros de radiação ultravioleta com idêntica intensidade de fluxo de energia (em W/m²):\nAmostra A: exposta exclusivamente a UV-A (365 nm);\nAmostra B: exposta exclusivamente a UV-B (300 nm).\nAo avaliar os danos celulares e moleculares após 60 minutos, qual resultado comparativo é previsto pela biofísica celular?",
        [
            "A amostra B apresentará taxa substancialmente mais alta de dímeros de timina e mutações genéticas diretas no DNA, pois os fótons de 300 nm coincidem mais estreitamente com a curva de absorção de ácidos nucleicos.",
            "A amostra A sofrerá destruição imediata de todas as suas moléculas de água enquanto a amostra B permanecerá totalmente inalterada e revigorada.",
            "Ambas as amostras apresentarão exatamente a mesma taxa de mutações cromossômicas porque a energia de um fóton independe do seu comprimento de onda.",
            "A amostra B desenvolverá resistência biológica imediata tornando-se uma colônia de bactérias quimicamente imunes a venenos e radiações ionizantes.",
            "A amostra A sofrerá fissão nuclear espontânea de átomos de carbono enquanto a amostra B congelará em bloco rígido de gelo estéril."
        ],
        "A",
        "Aplicação da relação de Planck-Einstein (E = hc/λ), que demonstra que fótons de UV-B (menor λ) carregam significativamente maior energia individual do que fótons de UV-A.",
        "Correlação com o espectro de ação biológica para indução de fotolesões, onde a absorção direta pelo DNA é ordens de grandeza maior a 300 nm do que a 365 nm, gerando preponderantemente dímeros de pirimidina carcinogênicos."
    ),
    (
        "O Protocolo de Montreal estabeleceu o conceito de 'Potencial de Destruição do Ozônio' (ODP - Ozone Depletion Potential) como uma medida comparativa do impacto de substâncias químicas, adotando o CFC-11 (CCl₃F) como padrão de referência (ODP = 1,0). O bromometano (CH₃Br) possui ODP de aproximadamente 0,6, enquanto o Halon-1301 (CBrF₃) possui ODP em torno de 10,0 a 16,0. O que fundamenta a altíssima magnitude do ODP do Halon-1301 em comparação com o CFC-11?",
        [
            "A presença do átomo de bromo, que é cineticamente muito mais destrutivo e desprovido de reações eficientes de aprisionamento em espécies reservatório estáveis, combinada ao longo tempo de residência atmosférica do CBrF₃.",
            "O Halon-1301 é uma substância líquida ácida que dissolve os meteoritos da estratosfera liberando calor inflamável contínuo.",
            "O CFC-11 não possui cloro em sua estrutura molecular, atuando apenas como fertilizante inofensivo de algas e liquens boreais.",
            "O bromometano é um elemento nativo gasoso do núcleo da Terra que atrai relâmpagos magnéticos em direção ao oceano.",
            "O Halon-1301 emite raios gama de alta energia que provocam a combustão nuclear espontânea das moléculas de oxigênio diatômico."
        ],
        "A",
        "Compreensão analítica da métrica de ODP, que pondera a taxa de eficiência destrutiva do halogênio livre e o tempo de meia-vida do composto na atmosfera.",
        "Demonstração de que o ciclo catalítico do bromo atômico na ausência de reservatórios eficientes confere ao Halon-1301 uma eficácia depletora devastadora em relação ao CFC-11 padrão."
    ),
    (
        "A Unidade Dobson (DU) expressa a quantidade de ozônio em uma coluna vertical que se estende da superfície ao topo da atmosfera. Uma coluna com 300 DU significa que, se todo o ozônio fosse comprimido ao nível do mar nas CNTP (0°C e 1 atm), ele formaria uma lâmina de espessura correspondente a:",
        [
            "Exatamente 3,0 milímetros de espessura (0,01 mm por DU).",
            "Exatamente 300 metros de rocha pura suspensa no ar.",
            "Cerca de 30 quilômetros de gás inflamável de oxigênio líquido.",
            "Menos de 0,00003 micrômetros de vapor de mercúrio concentrado.",
            "Uma camada sólida de 3 metros de gelo polar transparente e denso."
        ],
        "A",
        "Compreensão da definição operacional de 1 Unidade Dobson, correspondente a 10⁻⁵ metros (0,01 mm) de ozônio gasoso puro comprimido nas Condições Normais de Temperatura e Pressão.",
        "Cálculo e interpretação quantitativa: 300 DU × 0,01 mm/DU = 3,0 mm, evidenciando a fragilidade e a extraordinária delgadeza do escudo protetor biológico que resguarda o planeta."
    ),
    (
        "Na estratosfera, as espécies gasosas HCl (cloreto de hidrogênio) e ClONO₂ (nitrato de cloro) são formalmente classificadas pelos químicos atmosféricos como 'espécies reservatório de cloro'. Sob condições estratosféricas médias fora dos polos, qual é a importância dessas espécies para a preservação temporária da camada de ozônio?",
        [
            "Elas sequestram os radicais ativos de cloro livre (Cl• e ClO•) em moléculas covalentes relativamente estáveis e não reativas com o O₃, reduzindo a taxa de destruição do ozônio.",
            "Elas atuam como fontes primárias de fertilizantes foliares que precipitam sobre as copas das florestas temperadas da Europa.",
            "Elas absorvem todo o calor solar gerando o fenômeno das monções e dos tufões no Sudeste Asiático costeiro.",
            "Elas convertem o oxigênio do ar em vapor de álcool isopropílico antisséptico para descontaminação dos continentes.",
            "Elas aceleram a evaporação dos oceanos tropicais e resfriam o manto terrestre impedindo a deriva das placas continentais."
        ],
        "A",
        "Caracterização físico-química dos radicais livres ativos (Cl•, ClO•) versus as espécies reservatório termodinamicamente mais estáveis (HCl, ClONO₂).",
        "Conclusão analítica de que a retenção do cloro nessas espécies temporariamente 'dormentes' limita o tempo em que o átomo de cloro atua ativamente na catálise de destruição do O₃."
    ),
    (
        "A absorção da radiação UV pelo ozônio estratosférico desempenha um papel geotérmico vital ao estabelecer o perfil vertical de temperatura da atmosfera. Como a presença do ozônio explica a chamada 'inversão térmica estratosférica', em que a temperatura do ar aumenta com a altitude na estratosfera (diferente da troposfera)?",
        [
            "A absorção contínua de fótons UV pelo ozônio dissipa energia eletromagnética como calor vibracional na colisão entre moléculas, aquecendo preferencialmente as porções superiores da estratosfera.",
            "A gravidade atrai as moléculas frias de ar para o espaço exterior e deixa apenas o ar superaquecido preso ao solo do planeta.",
            "A rotação da Terra freia os ventos polares na estratosfera gerando eletricidade estática que funde o nitrogênio diatômico.",
            "O ozônio atua como um condutor metálico de eletricidade cósmica que transmite raios solares diretamente para o centro da Terra.",
            "A troposfera é aquecida pela queda de meteoritos enquanto a estratosfera recebe chamas permanentes do vácuo lunar."
        ],
        "A",
        "Análise do mecanismo fototérmico: a quebra e recomposição contínua do ozônio no Ciclo de Chapman transfere energia fotônica para energia cinética molecular das partículas circunvizinhas (terceiro corpo M).",
        "Explicação do gradiente térmico positivo (inversão): como a densidade de radiação UV incidente é maior nas altitudes mais elevadas da estratosfera, o aquecimento térmico é máximo nas proximidades da estratopausa (~50 km), conferindo extraordinária estabilidade mecânica ao ar estratosférico."
    ),
    (
        "Um estudo epidemiológico avaliou a incidência de carcinoma basocelular em populações de mesma ancestralidade genética residentes em duas cidades distintas:\nCidade 1: localizada a 10° de latitude sul, ao nível do mar (alta incidência anual de IUV);\nCidade 2: localizada a 55° de latitude sul, ao nível do mar (baixa incidência anual de IUV).\nConsiderando a física da radiação solar e os mecanismos biológicos envolvidos, qual dedução científica explica as diferenças nas taxas observadas?",
        [
            "A Cidade 1 recebe raios solares com ângulo zenital menor ao longo de todo o ano, percorrendo menor massa de ar atenuadora, o que maximiza a dose eritematosa de UV-B acumulada na derme dos habitantes.",
            "A Cidade 2 possui maior incidência de radiação UV-C que elimina naturalmente todas as células mutagênicas da epiderme dos idosos.",
            "A atmosfera da Cidade 1 é desprovida de qualquer molécula de ozônio devido à presença de ventos alísios congelados da Antártida.",
            "A gravidade terrestre na latitude 55° atrai a radiação UV para o centro do globo, impedindo qualquer absorção pela pele humana.",
            "As populações da Cidade 1 sofrem mutações induzidas por ondas de rádio submarinas e não por radiação fotônica solar."
        ],
        "A",
        "Análise da geometria solar e da atenuação atmosférica (Lei de Beer-Lambert): latitudes equatoriais e tropicais apresentam o Sol mais próximo do zênite (ângulo reto), resultando em menor trajetória óptica (massa de ar) e menor dispersão de Rayleigh e absorção por ozônio.",
        "Correlação patológica: a dose cumulativa de radiação UV-B absorvida por ano é substancialmente mais alta na Cidade 1, elevando a probabilidade de falhas nos mecanismos de reparo por excisão de nucleotídeos e o subsequente surgimento de carcinomas cutâneos."
    ),
    (
        "Qual é o impacto ecológico documentado nos recifes de corais quando ocorre a combinação sinérgica entre o aumento da temperatura das águas tropicais e a alta penetração de radiação UV em águas rasas e translúcidas?",
        [
            "Estresse oxidativo severo no tecido do hospedeiro e nas zooxantelas simbiontes, deflagrando fotoinibição, produção massiva de radicais livres e o colapso simbiótico denominado branqueamento dos corais.",
            "Aceleração da biomineralização de carbonato de cálcio transformando os recifes de coral em montanhas de mármore branco em poucos dias.",
            "Conversão dos pólipos de coral em algas unicelulares gigantes que nadam ativamente em direção às regiões abissais.",
            "Dissolução instantânea da concha de todos os moluscos marinhos por fusão nuclear do cálcio com o oxigênio dissolvido.",
            "Desenvolvimento de esqueletos de chumbo metálico impermeáveis que repelem peixes e crustáceos para o oceano profundo."
        ],
        "A",
        "Identificação do mecanismo fisiológico de fotoinibição nas microalgas simbiontes (zooxantelas) induzido pelo excesso de radiação UV-B conjugado à hipertermia marinha.",
        "Compreensão do mecanismo do branqueamento: a liberação intracelular descontrolada de espécies reativas de oxigênio (ROS) força o cnidário a expelir suas zooxantelas, deixando seu esqueleto calcário exposto e vulnerável à morte por inanição."
    ),
    (
        "A Emenda de Kigali ao Protocolo de Montreal, negociada em 2016 e em vigor desde 2019, representou uma expansão crucial do escopo do tratado original. Sob qual fundamentação físico-química e climática os HFCs foram incluídos sob a fiscalização de um tratado focado originariamente na camada de ozônio?",
        [
            "Porque os HFCs, adotados mundialmente para substituir os CFCs por possuírem ODP nulo, revelaram-se supergases de efeito estufa com Potencial de Aquecimento Global (GWP) até milhares de vezes maior que o do CO₂.",
            "Porque os HFCs sofrem desintegração radioativa na estratosfera emitindo nêutrons que aquecem a crosta terrestre até a fusão do basalto.",
            "Porque os HFCs reagem com o nitrogênio do ar criando uma camada de vidro espelhado que impede a entrada de qualquer luz solar na Terra.",
            "Porque os HFCs consomem o oxigênio da troposfera e geram tempestades de ácido fluorídrico que derretem o asfalto das metrópoles mundiais.",
            "Porque os fabricantes de geladeiras solicitaram o banimento para voltar a utilizar amônia e dióxido de enxofre em todos os aparelhos domésticos."
        ],
        "A",
        "Análise do nexo causal da política ambiental: a resolução bem-sucedida da destruição do ozônio gerou como efeito colateral a explosão no consumo de HFCs (hidrofluorcarbonetos), substâncias com ODP = 0, mas dotadas de elevadíssimo GWP (Global Warming Potential).",
        "Compreensão analítica da governança global da Emenda de Kigali: ao limitar progressivamente os HFCs até 2045-2050, o Protocolo de Montreal evita até 0,4°C a 0,5°C de aquecimento global até 2100, demonstrando a interdependência entre química estratosférica e equilíbrio climático troposférico."
    ),
    (
        "Em um experimento de fotobiologia, avalia-se a capacidade de fotorreparo de bactérias Escherichia coli após irradiação letal com UV-C (254 nm). Constata-se que a sobrevivência bacteriana aumenta em mais de 100 vezes se as culturas irradiadas forem imediatamente expostas à luz visível azul (380 a 450 nm). Qual mecanismo enzimático fundamenta esse fenômeno de fotorreativação?",
        [
            "A ativação da enzima fotoliase pela luz visível, que utiliza a energia fotônica absorvida por seu cofator (FADH⁻) para clivar diretamente o anel ciclobutano dos dímeros de timina, restaurando o DNA original.",
            "A síntese imediata de uma nova membrana plasmática espessa formada por queratina impermeável a fótons eletromagnéticos.",
            "A combustão espontânea das fitas de DNA alteradas transformando a bactéria em um organismo estritamente anaeróbio metanogênico.",
            "A atração de elétrons livres do ar pela luz azul que convertem o ácido fosfórico celular em sacarose nutritiva concentrada.",
            "A fusão mecânica de duas bactérias vizinhas para compensar a perda do genoma por meio de brotamento simbiótico instantâneo."
        ],
        "A",
        "Identificação das lesões moleculares induzidas por UV no DNA (dímeros de pirimidina de ciclobutano - CPDs) e sua reversão direta dependente de luz.",
        "Explicação bioquímica da ação da enzima fotoliase, ausente em mamíferos placentários, que absorve fótons de luz visível azul/UV-A próximo para transferir elétrons e clivar a ligação covalente aberrante entre as timinas sem remoção de nucleotídeos."
    ),
    (
        "Por que as chamadas erupções vulcânicas plinianas altamente explosivas (como a do Monte Pinatubo em 1991) são capazes de acelerar temporariamente a perda de ozônio na estratosfera, mesmo que os vulcões não emitam quantidades significativas de CFCs sintéticos?",
        [
            "Porque elas injetam milhões de toneladas de dióxido de enxofre (SO₂) que se convertem em aerossóis de sulfato estratosféricos, cujas superfícies atuam como sítios de reações químicas heterogêneas de ativação do cloro antrópico pré-existente.",
            "Porque os vulcões lançam fragmentos incandescentes de magma que queimam fisicamente as moléculas de ozônio até cinzas minerais.",
            "Porque a fumaça vulcânica cria uma gravidade invertida que expulsa o oxigênio estratosférico em direção à atmosfera de Marte.",
            "Porque a cinza vulcânica reage com o nitrogênio gerando vapor de pólvora que neutraliza a radiação solar em escala milenar.",
            "Porque os gases vulcânicos contêm mercúrio metálico em estado de fusão que solidifica o ozônio transformando-o em chumbo sólido."
        ],
        "A",
        "Compreensão do papel dos aerossóis líquidos de ácido sulfúrico (H₂SO₄/H₂O) formados na estratosfera após a injeção maciça de SO₂ vulcânico.",
        "Demonstração de que a área superficial desses aerossóis mimetiza parcialmente a superfície das nuvens polares, catalisando reações heterogêneas que liberam cloro ativo a partir dos reservatórios antrópicos (CFCs previamente presentes no ar), intensificando temporariamente a taxa de destruição do O₃."
    ),
    (
        "Um técnico de segurança do trabalho monitora a soldagem a arco elétrico em uma caldeiraria industrial pesada. Os soldadores operam protegidos por máscaras especiais com visor escurecido automático e vestimentas de raspa de couro. Qual é a justificativa fotofísica e patológica para essas rigorosas medidas de barreira individual?",
        [
            "O arco elétrico atinge temperaturas plasmáticas extremas que emitem intensos fluxos de radiação UV-C e UV-B artificiais de alta densidade, capazes de causar fotoceratite aguda ('queimadura de solda' nos olhos) e eritemas severos na pele desprotegida.",
            "O arco elétrico absorve todo o ozônio do galpão industrial gerando vácuo que pode asfixiar mecanicamente a equipe em segundos.",
            "As vestimentas de couro servem apenas para impedir que fagulhas de ferro enferrujado atraiam raios magnéticos cósmicos da ionosfera.",
            "A soldagem emite exclusivamente feixes de raios gama radioativos que transformam os glóbulos vermelhos em hemoglobina sintética plástica.",
            "A máscara com visor escurecido tem a função de amplificar a luz visível noturna para que o operário enxergue no escuro profundo."
        ],
        "A",
        "Caracterização da soldagem a arco elétrico como fonte antrópica não solar de radiação ultravioleta de amplo espectro (incluindo as faixas UV-C e UV-B mais energéticas).",
        "Detalhamento dos riscos patológicos associados: a exposição de apenas alguns segundos aos raios desprotegidos lesiona o epitélio corneal (ceratoconjuntivite fotoelétrica aguda dolorosa) e provoca queimaduras epidérmicas similares à radiação solar extrema."
    ),
    (
        "Considere as curvas espectrais de absorção do gás oxigênio diatômico (O₂) e do gás ozônio (O₃) na alta atmosfera. O O₂ absorve com grande eficácia radiações com comprimentos de onda inferiores a 240 nm, enquanto o O₃ apresenta sua banda de absorção máxima (Banda de Hartley) centrada entre 240 nm e 310 nm. Como essa complementaridade espectral assegura a blindagem biológica planetária?",
        [
            "O O₂ absorve integralmente os fótons mais curtos e mais letais da radiação UV-C (< 240 nm), enquanto o O₃ cobre a janela espectral crítica restante (UV-B, 240 a 315 nm), impedindo que radiações ionizantes de alta frequência alcancem a troposfera.",
            "O O₂ bloqueia apenas as ondas de rádio e o O₃ repele a luz visível amarela gerando o azul do céu atmosférico.",
            "Ambos os gases deixam passar 100% dos raios UV-C e UV-B para manter a temperatura do mar aquecida acima de 90°C.",
            "O O₃ absorve apenas o infravermelho termal de ondas longas e o O₂ repele o calor das chaminés industriais urbanas.",
            "A sobreposição das duas bandas atrai a gravidade da Lua estabilizando as marés oceânicas duas vezes por dia."
        ],
        "A",
        "Análise comparativa das seções de choque de absorção fotoquímica: demonstração de que a forte ligação O=O requer fótons ultra-energéticos (UV-C e vácuo UV) para se romper.",
        "Compreensão da cooperação sinérgica atmosférica: a decomposição fotoquímica do O₂ não apenas bloqueia a radiação mais destrutiva (UV-C), como gera os átomos de oxigênio que sintetizam o O₃, o qual, por sua vez, preenche a faixa de absorção vital do UV-B, viabilizando a vida na terra firme."
    ),
    (
        "Determinada substância química X possui as seguintes características físico-químicas e atmosféricas:\n1. Não possui átomos de cloro ou bromo em sua composição (contém apenas C, H e F);\n2. É insolúvel em água e resiste ao ataque por radicais hidroxila (OH•) na troposfera por cerca de 200 anos;\n3. Absorve fortemente a radiação infravermelha termal na janela atmosférica entre 8 e 12 micrômetros.\nCom base nos princípios de química ambiental e governança climática, como essa substância é classificada?",
        [
            "Substância com Potencial de Destruição do Ozônio nulo (ODP = 0), porém com altíssimo Potencial de Aquecimento Global (GWP elevado), enquadrada na lista de controle da Emenda de Kigali.",
            "Substância destruidora crônica do ozônio (SDO prioritária) sujeita a banimento imediato sob o Protocolo de Kyoto original de 1997.",
            "Composto orgânico volátil inofensivo que aduba as florestas equatoriais por liberação lenta de nitrogênio atmosférico.",
            "Mineral inerte que decanta espontaneamente como sal de cálcio sobre os arrecifes de corais da Grande Barreira Australiana.",
            "Gás nobre ultraestável incapaz de reter qualquer energia térmica ou interagir com fótons eletromagnéticos solares."
        ],
        "A",
        "Análise estrutural: a ausência de cloro ou bromo garante que a substância não gera radicais catalíticos que agridem a camada de ozônio (ODP = 0).",
        "Avaliação radiativa e regulatória: o longo tempo de residência troposférica associado a fortes bandas de absorção no infravermelho caracteriza um poderoso gás de efeito estufa (HFC), regulado globalmente pela Emenda de Kigali para mitigar o forçamento radiativo antrópico."
    ),
    (
        "Por que a decomposição catalítica do ozônio por radicais hidroxila (OH•) e hidroperoxila (HO₂•) — derivados do vapor de água e do metano — constitui o mecanismo de perda dominante de ozônio nas porções superior e inferior da estratosfera, superando a via original de Chapman (O + O₃ → 2 O₂)?",
        [
            "Porque os ciclos catalíticos dos radicais hidrogenados (HOx) possuem energia de ativação substancialmente menor que a reação não catalisada de Chapman, acelerando a taxa cinética de recombinação de oxigênio mesmo em baixas concentrações de radicais.",
            "Porque a água estratosférica dissolve o ozônio transformando todo o ar em ácido nítrico concentrado que queima as nuvens polares.",
            "Porque os radicais de hidrogênio são repelidos pelo campo magnético da Terra colidindo exclusivamente com meteoros de passagem.",
            "Porque as moléculas de vapor de água atraem fótons de luz visível gerando eletricidade que aquece a mesosfera até o ponto de fusão do ferro.",
            "Porque a reação de Chapman nunca foi observada em condições reais, tratando-se de uma ficção astronômica sem validade empírica."
        ],
        "A",
        "Identificação dos ciclos catalíticos naturais da família HOx (OH• + O₃ → HO₂• + O₂ e HO₂• + O₃ → OH• + 2 O₂).",
        "Demonstração termodinâmica e cinética: o ciclo de Chapman puro superestimava a quantidade de ozônio estratosférico em cerca de duas vezes em modelos computacionais exatamente porque desconsiderava a catálise homogênea por radicais naturais (HOx e NOx), que consomem ozônio com energias de ativação significativamente mais baixas."
    ),
    (
        "Na troposfera poluída das grandes metrópoles, a concentração de ozônio aumenta perigosamente durante a tarde sob dias quentes, ensolarados e secos. O ciclo de formação do ozônio troposférico depende criticamente da presença de compostos orgânicos voláteis (COVs) e óxidos de nitrogênio (NOx). Por que, na ausência de COVs, o ciclo fotoquímico do NOx NÃO acumula ozônio em concentrações elevadas?",
        [
            "Porque o ozônio recém-gerado reage imediatamente com o monóxido de nitrogênio (NO + O₃ → NO₂ + O₂), estabelecendo um estado fotoestacionário (Equilíbrio Fotolítico de Leighton) sem ganho líquido de O₃.",
            "Porque o oxigênio troposférico escapa para a estratosfera impulsionado pelo calor dos motores a diesel dos caminhões urbanos.",
            "Porque o monóxido de nitrogênio se transforma em ouro metálico sólido que decanta sobre o asfalto das avenidas metropolitanas.",
            "Porque a radiação UV solar necessária para a reação fototérmica só existe em locais localizados acima de 3.000 metros de altitude.",
            "Porque as árvores urbanas absorvem 100% de todo o gás carbônico e nitrogênio gerando vapor de água doce purificada."
        ],
        "A",
        "Análise do ciclo fotoestacionário de Leighton na atmosfera urbana (NO₂ + hν → NO + O; O + O₂ → O₃; O₃ + NO → NO₂ + O₂).",
        "Demonstração do papel dos COVs: os radicais peroxila (RO₂•) derivados da oxidação de COVs oxidam NO a NO₂ sem consumir O₃, quebrando o ciclo nulo de Leighton e permitindo que o ozônio troposférico se acumule até concentrações tóxicas de smog fotoquímico."
    ),
    (
        "A camada de ozônio é frequentemente citada como um dos nove 'Limites Planetários' (Planetary Boundaries) definidos pelo Stockholm Resilience Centre. Qual critério científico fundamenta a inclusão da integridade do ozônio estratosférico como um limite planetário crítico para a humanidade?",
        [
            "O risco de um colapso biofísico planetário irreversível caso o esgotamento do ozônio ultrapasse limiares que exponham a produtividade biológica primária marinha e terrestre a doses esterilizantes de radiação UV-B.",
            "A possibilidade de a gravidade terrestre se extinguir caso a pressão da estratosfera atinja zero absoluto nas zonas temperadas.",
            "O perigo de o oxigênio do planeta ser sugado para o interior dos vulcões submarinos caso o ozônio atinja 500 Unidades Dobson.",
            "A perda irreversível de todas as conexões de internet sem fio e telecomunicações via satélite por atrito magnético do gás ozônio.",
            "A conversão de todo o gelo da Antártida em combustível fóssil líquido que inundaria todos os continentes habitados em três dias."
        ],
        "A",
        "Compreensão do conceito de Limites Planetários proposto por Rockström et al., que demarca um espaço operacional seguro para a civilização humana dentro do sistema Terra.",
        "Demonstração de que a integridade da ozonosfera é um dos limites onde a humanidade conseguiu, por meio da governança global do Protocolo de Montreal, afastar-se da zona de perigo e retornar à zona de segurança ecológica."
    ),
    (
        "Analise criticamente as duas asserções a seguir e a relação proposta entre elas:\nI. A destruição da camada de ozônio estratosférico e o aquecimento global de origem antrópica são fenômenos ambientais distintos com mecanismos físico-químicos primários diferentes.\nPORQUE\nII. A camada de ozônio decorre do equilíbrio fotoquímico de filtração da radiação ultravioleta na estratosfera, enquanto o aquecimento global é causado pela retenção de radiação infravermelha termal na troposfera por gases de efeito estufa.\nA respeito dessas asserções, assinale a alternativa correta:",
        [
            "As asserções I e II são proposições verdadeiras, e a II é uma justificativa correta da I.",
            "A asserção I é uma proposição verdadeira, e a II é uma proposição falsa.",
            "A asserção I é uma proposição falsa, e a II é uma proposição verdadeira.",
            "As asserções I e II são proposições falsas sem comprovação científica válida.",
            "As asserções I e II são proposições verdadeiras, mas a II não é uma justificativa correta da I."
        ],
        "A",
        "Diferenciação conceitual e termodinâmica rigorosa entre o escudo de ozônio (radiação UV de ondas curtas na estratosfera) e o efeito estufa intensificado (radiação infravermelha de ondas longas retida na troposfera por CO₂, CH₄, N₂O e vapor de água).",
        "Validação da relação lógica de causalidade explicativa expressa na conjunção 'PORQUE', elucidando que a confusão popular comum entre os dois fenômenos decorre de desinformação científica sobre os espectros eletromagnéticos e as camadas atmosféricas atuantes."
    ),
    (
        "Modelos climáticos e fotoquímicos acoplados de circulação geral demonstram que o resfriamento da estratosfera — decorrente do aprisionamento de calor na troposfera pelo excesso de gases de efeito estufa (como CO₂) — gera impactos contrastantes na camada de ozônio em diferentes latitudes. Qual interpretação física elucida esse efeito dual?",
        [
            "Na estratosfera global média, o resfriamento reduz a velocidade cinética das reações de perda de Chapman retardando a destruição térmica do ozônio, enquanto nos polos ele prolonga a formação de Nuvens Estratosféricas Polares, favorecendo a destruição catalítica por cloro.",
            "O resfriamento estratosférico congela o oxigênio em blocos de gelo seco que caem sobre a Floresta Amazônica em forma de meteoritos minerais.",
            "O aprisionamento térmico na troposfera expulsa todo o ozônio para o espaço cósmico acelerando o colapso da atmosfera em todos os continentes.",
            "A queda de temperatura na estratosfera faz com que o cloro evapore e deixe de reagir com qualquer substância química do ar polar.",
            "O efeito dual reside na transformação do ozônio em gás metano nos polos e em vapor de água destilada nas regiões equatoriais marítimas."
        ],
        "A",
        "Análise da dependência térmica da cinética química: a reação O + O₃ → 2 O₂ possui barreira de ativação positiva e, portanto, desacelera em temperaturas mais frias, permitindo maior acúmulo de ozônio na estratosfera tropical e temperada.",
        "Contraste com a química heterogênea polar: nos polos, temperaturas estratosféricas ainda mais baixas facilitam a nucleação e persistência de Nuvens Estratosféricas Polares (NEPs), dilatando a janela temporal de ativação de cloro livre e intensificando o afinamento sazonal do ozônio sobre os polos."
    )
]

def embaralhar_alternativas(questoes):
    questoes_embaralhadas = []
    letras = ["A", "B", "C", "D", "E"]
    for q in questoes:
        enunciado = q[0]
        alternativas = list(q[1])
        alt_correta = alternativas[0] # a primeira era a A original
        explicacao = q[3]
        etapa2 = q[4] if len(q) > 4 else None
        
        # shuffle alternatives
        random.shuffle(alternativas)
        novo_idx = alternativas.index(alt_correta)
        nova_letra = letras[novo_idx]
        
        if etapa2 is not None:
            questoes_embaralhadas.append((enunciado, alternativas, nova_letra, explicacao, etapa2))
        else:
            questoes_embaralhadas.append((enunciado, alternativas, nova_letra, explicacao))
            
    return questoes_embaralhadas

def gerar_lista():
    random.seed(42) # reprodutibilidade
    q_basicas = embaralhar_alternativas(questoes_basicas)
    q_intermediarias = embaralhar_alternativas(questoes_intermediarias)
    q_dificeis = embaralhar_alternativas(questoes_dificeis)

    caminho_final = "content/fundamental-2/7-ano/ciencias/cap-13-camada-de-ozonio-radiacao-uv/ebooks/ef07ci14-exercicios.md"
    arquivo_temporario = "temp_draft.md"

    linhas = []
    linhas.append("---")
    linhas.append('série: "7º Ano"')
    linhas.append('disciplina: "Ciências"')
    linhas.append('unidade_temática: "Terra e Universo"')
    linhas.append('objeto_de_conhecimento: "Camada de ozônio e radiação ultravioleta"')
    linhas.append("habilidades:")
    linhas.append('  - "EF07CI14"')
    linhas.append('ebook_fonte: "content/fundamental-2/7-ano/ciencias/cap-13-camada-de-ozonio-radiacao-uv/ebooks/ef07ci14.md"')
    linhas.append("total_exercicios: 60")
    linhas.append('distribuicao: "20 básicos, 20 intermediários, 20 difíceis"')
    linhas.append('nivel_dificuldade: "Gradual (Básico ao Difícil)"')
    linhas.append('tempo_estimado_resolucao: "120 minutos"')
    linhas.append('status_de_revisao: "Homologado"')
    linhas.append("palavras_chave:")
    linhas.append('  - "camada de ozônio"')
    linhas.append('  - "radiação ultravioleta"')
    linhas.append('  - "clorofluorcarbonetos"')
    linhas.append('  - "ciclo de Chapman"')
    linhas.append('  - "Protocolo de Montreal"')
    linhas.append('fonte_bibliografica: "Base Nacional Comum Curricular (MEC, 2018); Princípios de Química (Atkins et al., 2018); Química Ambiental (Baird & Cann, 2011); The Atmosphere (Lutgens et al., 2018); Scientific Assessment of Ozone Depletion (WMO, 2022)."')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios: Camada de Ozônio e Radiação Ultravioleta (EF07CI14)\n")

    # Seção 1: Básicas
    linhas.append("## Nível Básico (Questões 01 a 20)\n")
    for i, (enunciado, alts, gab, resolucao) in enumerate(q_basicas, start=1):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF07CI14 | dificuldade: basico | objeto: Camada de ozônio e radiação ultravioleta -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for letra, alt in zip(letras, alts):
            linhas.append(f"- ({letra}) {alt}")
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}). {resolucao}\n")

    # Seção 2: Intermediárias
    linhas.append("## Nível Intermediário (Questões 21 a 40)\n")
    for i, (enunciado, alts, gab, resolucao) in enumerate(q_intermediarias, start=21):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF07CI14 | dificuldade: intermediario | objeto: Camada de ozônio e radiação ultravioleta -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for letra, alt in zip(letras, alts):
            linhas.append(f"- ({letra}) {alt}")
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}). {resolucao}\n")

    # Seção 3: Difíceis
    linhas.append("## Nível Difícil (Questões 41 a 60)\n")
    for i, (enunciado, alts, gab, etapa1, etapa2) in enumerate(q_dificeis, start=41):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF07CI14 | dificuldade: dificil | objeto: Camada de ozônio e radiação ultravioleta -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for letra, alt in zip(letras, alts):
            linhas.append(f"- ({letra}) {alt}")
        
        etapa1_fmt = re.sub(r'^\*{0,2}Etapa 1:?\*{0,2}\s*', '', etapa1).strip()
        etapa2_fmt = re.sub(r'^\*{0,2}Etapa 2:?\*{0,2}\s*', '', etapa2).strip()
        
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}).\n>\n> - **Etapa 1:** {etapa1_fmt}\n>\n> - **Etapa 2:** {etapa2_fmt}\n")

    linhas.append("## Referências\n")
    linhas.append("- ATKINS, Peter; JONES, Loretta; LAVERMAN, Leroy. Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente. 7. ed. Porto Alegre: Bookman, 2018.")
    linhas.append("- BAIRD, Colin; CANN, Michael. Química Ambiental. 4. ed. Porto Alegre: Bookman, 2011.")
    linhas.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018.")
    linhas.append("- LUTGENS, Frederick K.; TARBUCK, Edward J.; TERMAN, Dennis G. The Atmosphere: An Introduction to Meteorology. 14. ed. Boston: Pearson, 2018.")
    linhas.append("- WMO. World Meteorological Organization. Scientific Assessment of Ozone Depletion: 2022. Genebra: WMO, 2022.\n")

    conteudo_final = "\n".join(linhas)

    print(f"Básicas: {len(q_basicas)}, Intermediárias: {len(q_intermediarias)}, Difíceis: {len(q_dificeis)}")

    with open(arquivo_temporario, "w", encoding="utf-8") as f:
        f.write(conteudo_final)

    print(f"Rascunho salvo em {arquivo_temporario}. Total de questões escritas: {len(q_basicas) + len(q_intermediarias) + len(q_dificeis)}")

    cmd = ["python", "validador_educamob.py", arquivo_temporario, caminho_final]
    print(f"Executando validador: {' '.join(cmd)}")
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    print("OUTPUT DO VALIDADOR:")
    print(res.stdout)
    if res.stderr:
        print("STDERR:")
        print(res.stderr)
    print(f"Exit code: {res.returncode}")
    if res.returncode != 0:
        raise SystemExit(f"Validador falhou com código {res.returncode}")

if __name__ == "__main__":
    gerar_lista()

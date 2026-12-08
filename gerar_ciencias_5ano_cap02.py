# -*- coding: utf-8 -*-
import os
import subprocess
import sys

def main():
    dest = r"content/fundamental-1/5-ano/ciencias/cap-02-ciclo-hidrologico-clima/ebooks/ef05ci02-exercicios.md"
    tmp = "temp_draft.md"
    
    lines = [
        "---",
        'série: "5º Ano"',
        'disciplina: "Ciências"',
        'objeto_de_conhecimento: "O Ciclo Hidrológico, Mudanças de Estado Físico da Água e Equilíbrio dos Ecossistemas"',
        'ebook_fonte: "ef05ci02.md"',
        'habilidades: "EF05CI02"',
        'total_exercicios: 60',
        'distribuicao:',
        '  basico: 20',
        '  intermediario: 20',
        '  dificil: 20',
        "---",
        "",
        "# Exercícios — O Ciclo Hidrológico e o Equilíbrio dos Ecossistemas",
        "",
        "## Nível Básico (Questões 1-20)",
        ""
    ]
    
    # 20 Questões Básicas (q01-q20)
    basicas = [
        (
            "Qual é a principal fonte de energia que impulsiona o ciclo hidrológico no planeta Terra?",
            [
                "A energia térmica e luminosa proveniente do Sol.",
                "O calor gerado pelos motores de automóveis.",
                "O magnetismo do núcleo terrestre.",
                "A força das marés provocada apenas pela Lua.",
                "A queima de lenha em florestas tropicais."
            ],
            "A",
            "A radiação solar fornece a energia térmica que aquece as águas superficiais do planeta, promovendo a evaporação e a circulação atmosférica."
        ),
        (
            "A passagem lenta e gradual da água líquida para o estado de vapor que ocorre na superfície dos rios e oceanos chama-se:",
            [
                "Solidificação.",
                "Evaporação.",
                "Sublimação inversa.",
                "Fusão.",
                "Liquefação forçada."
            ],
            "B",
            "A evaporação é o processo gradual e contínuo de vaporização superficial que ocorre em qualquer temperatura em que a água esteja líquida."
        ),
        (
            "Do ponto de vista científico, as nuvens visíveis no céu são formadas essencialmente por:",
            [
                "Vapor de água puramente gasoso e invisível.",
                "Milhões de microgotículas de água líquida ou cristais de gelo suspensos.",
                "Gás carbônico concentrado e fumaça de queimadas.",
                "Algodão vegetal suspenso pelas correntes de ar.",
                "Bolhas de sabão naturais originadas do mar."
            ],
            "B",
            "O vapor d'água é invisível; o que enxergamos como nuvem é o resultado da condensação, formando microgotículas líquidas ou cristais de gelo suspensos."
        ),
        (
            "O processo pelo qual o vapor de água se resfria e retorna ao estado líquido, formando nuvens ou gotículas na tampa de uma panela, é a:",
            [
                "Evaporação.",
                "Ebulição.",
                "Condensação.",
                "Fusão.",
                "Vaporização."
            ],
            "C",
            "A condensação (ou liquefação) é a transição de fase em que a substância passa do estado gasoso para o estado líquido mediante resfriamento."
        ),
        (
            "Quando a água acumulada nas nuvens atinge peso suficiente para vencer as correntes de ar e cair sobre o solo, temos a:",
            [
                "Precipitação (chuva).",
                "Transpiração biológica.",
                "Percolação profunda.",
                "Erosão eólica.",
                "Fotossíntese."
            ],
            "A",
            "A precipitação ocorre quando as microgotículas nas nuvens se fundem (coalescência) e adquirem massa suficiente para cair pela gravidade sob a forma de chuva, neve ou granizo."
        ),
        (
            "Como se denomina a liberação de vapor de água na atmosfera realizada pelas folhas das plantas?",
            [
                "Infiltração subterrânea.",
                "Transpiração vegetal.",
                "Solidificação celular.",
                "Digestão radicular.",
                "Decomposição anaeróbia."
            ],
            "B",
            "As plantas liberam vapor d'água na atmosfera através de aberturas microscópicas nas folhas chamadas estômatos, processo denominado transpiração."
        ),
        (
            "A soma da evaporação da água dos solos e mananciais com a transpiração dos seres vivos é chamada de:",
            [
                "Sublimação.",
                "Evapotranspiração.",
                "Precipitação orográfica.",
                "Condensação capilar.",
                "Filtração osmótica."
            ],
            "B",
            "Evapotranspiração é o termo técnico que engloba a evaporação direta da água do solo e superfícies líquidas juntamente com a transpiração biológica da vegetação."
        ),
        (
            "A porção da água da chuva que penetra nos poros do solo e fendas de rochas é denominada água de:",
            [
                "Infiltração.",
                "Erosão.",
                "Escoamento superficial rápido.",
                "Ebulição geotérmica.",
                "Sedimentação atmosférica."
            ],
            "A",
            "A água que atinge o terreno e penetra pelas camadas de terra e rocha permeáveis realiza o processo de infiltração e percolação."
        ),
        (
            "O nível superior da zona subterrânea totalmente encharcada de água abaixo do solo recebe o nome de:",
            [
                "Cratera vulcânica.",
                "Lençol freático.",
                "Dorsal oceânica.",
                "Fenda magmática.",
                "Geiser ativo."
            ],
            "B",
            "O lençol freático representa o limite superior da zona de saturação, onde todos os poros do solo e das rochas estão repletos de água subterrânea."
        ),
        (
            "A água da chuva que não se infiltra no solo e corre sobre a superfície do terreno em direção a riachos e bueiros realiza:",
            [
                "Escoamento superficial.",
                "Transpiração radicular.",
                "Evaporação imediata subterrânea.",
                "Fusão criogênica.",
                "Metamorfismo geológico."
            ],
            "A",
            "O escoamento superficial é o fluxo de água líquida que corre livremente pela superfície da terra impulsionado pela força gravitacional."
        ),
        (
            "Ao ferver água em uma chaleira ao nível do mar, a água passa rapidamente para vapor à temperatura de:",
            [
                "Zero graus Celsius.",
                "50 graus Celsius.",
                "100 graus Celsius.",
                "200 graus Celsius.",
                "Zero graus Kelvin."
            ],
            "C",
            "Ao nível do mar (pressão de 1 atmosfera), o ponto de ebulição da água pura ocorre a 100 graus Celsius."
        ),
        (
            "Uma poça de água na calçada da escola seca em poucas horas sob um dia de sol a 28 graus Celsius. Isso demonstra que:",
            [
                "A água só pode evaporar se atingir 100 graus Celsius.",
                "A evaporação superficial da água ocorre continuamente em qualquer temperatura em que ela esteja líquida.",
                "A calçada absorveu a água transformando-a em pedras sólidas.",
                "A água líquida foi destruída e sumiu do universo.",
                "O vento transformou o líquido em terra seca por reação química."
            ],
            "B",
            "A evaporação é um fenômeno de superfície que ocorre em qualquer temperatura líquida, diferentemente da ebulição que exige 100 graus Celsius ao nível do mar."
        ),
        (
            "O orvalho que observamos sobre as folhas e gramados nas manhãs frias de outono é formado pelo processo de:",
            [
                "Fusão de cristais de poeira.",
                "Condensação do vapor de água do ar em contato com superfícies mais frias.",
                "Transpiração excessiva de insetos noturnos.",
                "Evaporação acelerada do orvalho quente.",
                "Solidificação violenta de seiva vegetal."
            ],
            "B",
            "O orvalho forma-se quando o vapor d'água presente no ar entra em contato com superfícies vegetais que se resfriaram durante a noite, condensando-se em gotículas líquidas."
        ),
        (
            "A neve e o granizo são exemplos de precipitação atmosférica nos quais a água se encontra no estado:",
            [
                "Gasoso.",
                "Líquido.",
                "Sólido.",
                "Plasmático.",
                "Gelatinoso."
            ],
            "C",
            "Neve e granizo são formas sólidas de água que se precipitam das nuvens quando as temperaturas na atmosfera estão abaixo do ponto de congelamento (0 °C)."
        ),
        (
            "A passagem da água do estado sólido (gelo) para o estado líquido (água líquida) mediante aquecimento chama-se:",
            [
                "Vaporização.",
                "Condensação.",
                "Fusão.",
                "Sublimação.",
                "Solidificação."
            ],
            "C",
            "Fusão é a transição de fase física em que uma substância passa do estado sólido para o estado líquido."
        ),
        (
            "Por que os oceanos não secam, mesmo com bilhões de litros de água evaporando todos os dias sob o sol?",
            [
                "Porque o ciclo hidrológico devolve continuamente a água à superfície terrestre por meio das chuvas e do fluxo dos rios.",
                "Porque os peixes produzem água pura todos os dias através da respiração.",
                "Porque a água dos oceanos é feita de um material que não pode evaporar.",
                "Porque a Terra recebe cometas de gelo a cada cinco minutos reabastecendo o mar.",
                "Porque os navios jogam água doce nos oceanos para compensar as perdas."
            ],
            "A",
            "O ciclo da água é um sistema biogeoquímico fechado: a água evaporada sobe, condensa em nuvens e precipita, retornando aos oceanos diretamente ou através dos rios."
        ),
        (
            "Em relação ao calor específico da água, ela se aquece e se esfria muito lentamente comparada à terra e rochas. Essa propriedade física é responsável por:",
            [
                "Manter as temperaturas das regiões litorâneas mais estáveis ao longo do dia e da noite.",
                "Fazer os oceanos ferverem em dias de sol quente.",
                "Impedir que a água da chuva caia sobre as praias.",
                "Congelar a água do mar mesmo em dias de verão tropical.",
                "Fazer a areia da praia ficar sempre fria ao meio-dia."
            ],
            "A",
            "O alto calor específico da água faz com que grandes massas líquidas funcionem como reguladores térmicos naturais, moderando a amplitude térmica das regiões costeiras."
        ),
        (
            "Para que as gotículas de água se formem nas nuvens durante a condensação, são necessárias partículas microscópicas no ar chamadas:",
            [
                "Bolhas de vácuo.",
                "Núcleos de condensação (como poeira mineral e aerossóis marinhos).",
                "Fios de náilon em suspensão.",
                "Placas tectônicas atmosféricas.",
                "Moléculas pesadas de ferro fundido."
            ],
            "B",
            "Os núcleos de condensação (poeira, pólen, cristais de sal marinho) fornecem a superfície microscópica necessária para que o vapor d'água se agregue em gotículas líquidas."
        ),
        (
            "No Brasil, a maior parte da energia elétrica consumida em residências e indústrias é gerada a partir de:",
            [
                "Usinas nucleares no sertão.",
                "Usinas hidrelétricas que aproveitam a força das águas dos rios.",
                "Geradores a pilha descartável.",
                "Painéis solares espaciais fora da atmosfera.",
                "Queima exclusiva de carvão mineral importado."
            ],
            "B",
            "A hidreletricidade, que depende diretamente do regime de chuvas e da vazão das bacias hidrográficas, responde por mais de 60% da matriz elétrica brasileira."
        ),
        (
            "Um aquífero subterrâneo é definido como uma formação geológica capaz de:",
            [
                "Produzir magma incandescente para vulcões.",
                "Armazenar e transmitir quantidades significativas de água doce em seus poros e fraturas.",
                "Impedir que a água da chuva entre em contato com a terra.",
                "Transformar água salgada em ouro mineral.",
                "Secar todos os rios da superfície terrestre."
            ],
            "B",
            "Aquíferos são reservatórios subterrâneos constituídos por rochas porosas ou fraturadas que armazenam água doce infiltrada e alimentam nascentes e poços."
        )
    ]
    
    # 20 Questões Intermediárias (q21-q40)
    intermediarias = [
        (
            "Em um terrário fechado construído em garrafa de vidro transparente com terra úmida e pequenas plantas, os alunos observam névoa e gotículas escorrendo pela tampa todos os dias. Essa observação comprova que:",
            [
                "O ciclo da água ocorre perfeitamente mesmo em um ambiente isolado, com evapotranspiração, condensação e precipitação em miniatura.",
                "As plantas do terrário fabricam novos átomos de hidrogênio e oxigênio diariamente.",
                "O vidro da garrafa está derretendo e se transformando em água pura.",
                "O ar confinado não permite a condensação de vapores úmidos.",
                "A água dentro do frasco se esgotará totalmente em menos de três dias."
            ],
            "A",
            "O terrário funciona como um micromodelo do ciclo hidrológico planetário: a água evapora do solo e das plantas, condensa nas paredes frias e escorre como chuva interna, reciclando a umidade."
        ),
        (
            "O fenômeno meteorológico conhecido como 'Rios Voadores' refere-se a imensos fluxos de vapor de água atmosférico transportados pelos ventos a partir da Floresta Amazônica para o Centro-Oeste e Sudeste do Brasil. Esse fluxo é mantido principalmente pela:",
            [
                "Evapotranspiração massiva realizada pelas copas das árvores da floresta tropical.",
                "Queima contínua de biomassa florestal por comunidades ribeirinhas.",
                "Evaporação exclusiva de piscinas artificiais de grandes cidades.",
                "Respiração dos grandes mamíferos aquáticos do Oceano Pacífico.",
                "Descarga de usinas termoelétricas instaladas na região norte."
            ],
            "A",
            "As árvores amazônicas bombeiam diariamente bilhões de litros de água do solo para o ar por transpiração foliar, gerando corredores de umidade essenciais para as chuvas do Centro-Sul do país."
        ),
        (
            "Quando uma grande área verde de uma cidade é totalmente asfaltada e cimentada para a construção de avenidas e estacionamentos, o que acontece com a dinâmica do ciclo hidrológico local?",
            [
                "A infiltração da água no solo diminui drasticamente, aumentando o escoamento superficial e o risco de enchentes repentinas.",
                "O lençol freático passa a receber o dobro de água da chuva que antes da obra.",
                "A evapotranspiração da vegetação aumenta cinco vezes resfriando o bairro.",
                "As chuvas deixam de cair para sempre em todo o continente sul-americano.",
                "A água da chuva evapora no ar antes de tocar o piso de asfalto novo."
            ],
            "A",
            "A impermeabilização do solo impede a infiltração de água e a recarga dos aquíferos, forçando o volume de chuva a escoar velozmente pela superfície, sobrecarregando canais e causando enchentes."
        ),
        (
            "Durante um período de seca severa prolongada em uma bacia hidrográfica que abastece uma grande metrópole, as autoridades podem decretar rodízio de água porque:",
            [
                "A falta de chuvas impede a recarga natural dos reservatórios, represas e lençóis freáticos que alimentam a rede de abastecimento público.",
                "A água potável das represas congela espontaneamente no fundo do barro.",
                "O sol consome os canos de ferro da rede de distribuição subterrânea.",
                "As torneiras das residências começam a produzir areia seca por osmose.",
                "Os peixes das represas bebem toda a água armazenada para sobreviver."
            ],
            "A",
            "A estiagem interrompe a recarga de mananciais superficiais e subterrâneos, enquanto o consumo contínuo reduz os níveis dos reservatórios a patamares de alerta, exigindo racionamento."
        ),
        (
            "Em regiões agrícolas do interior, o desmatamento indiscriminado ao redor de nascentes de rios (matas ciliares) provoca:",
            [
                "Aumento da vazão perene e pureza extrema das águas ao longo de todo o ano.",
                "Erosão do solo, assoreamento do leito do rio com terra e secamento das nascentes durante o período de estiagem.",
                "Crescimento instantâneo de novas espécies de peixes marinhos.",
                "Transformação da água doce em água salgada mineralizada por calcário.",
                "Diminuição da temperatura ambiente em mais de vinte graus Celsius."
            ],
            "B",
            "A mata ciliar atua como uma barreira física que protege o solo contra a erosão das chuvas, facilita a infiltração para recarregar o lençol freático e evita que a terra assoreie o leito do rio."
        ),
        (
            "Por que sentimos muito calor e a sensação de 'abafamento' em dias quentes com umidade relativa do ar extremamente elevada (acima de 90%)?",
            [
                "Porque o ar saturado de umidade dificulta a evaporação do suor da nossa pele, retardando o resfriamento corporal natural.",
                "Porque a água da chuva começa a entrar pelos poros da pele humana aquecendo o sangue.",
                "Porque os pulmões param de absorver oxigênio quando o ar possui vapor de água.",
                "Porque o vapor de água atmosférico pega fogo espontaneamente em contato com a pele.",
                "Porque o suor se solidifica em gelo na superfície da epiderme impedindo a circulação."
            ],
            "A",
            "O corpo humano se resfria perdendo calor por meio da evaporação do suor. Se o ar atmosférico já está quase saturado de vapor d'água, o suor evapora com muita lentidão, elevando o desconforto térmico."
        ),
        (
            "Em uma bacia hidrográfica, qual é a importância da preservação da cobertura vegetal natural no topo de morros e encostas íngremes?",
            [
                "As raízes das árvores estruturam o solo e facilitam a infiltração lenta da água, prevenindo deslizamentos de encostas e recarregando os lençóis freáticos.",
                "As árvores dos morros servem unicamente para evitar que a gravidade atue na região.",
                "A vegetação do topo de morros atrai tempestades com granizo radioativo.",
                "As plantas impedem que o oxigênio chegue às cidades localizadas nos vales.",
                "A cobertura vegetal faz com que toda a água da chuva escoe em menos de um minuto."
            ],
            "A",
            "A vegetação nas encostas atua amortecendo o impacto direto das gotas de chuva, segurando o solo com sua rede de raízes e permitindo que a água infiltre suavemente, evitando tragédias geotécnicas."
        ),
        (
            "O Aquífero Guarani é uma das maiores reservas transfronteiriças de água doce subterrânea do planeta. Uma das principais ameaças ambientais à sustentabilidade desse recurso hídrico é:",
            [
                "O uso excessivo de agrotóxicos e fertilizantes químicos agrícolas que percolam no solo e contaminam a água subterrânea nas áreas de recarga.",
                "A evaporação total da água do aquífero causada pelo calor do manto terrestre.",
                "O consumo de água pelas raízes das árvores que bebem toda a água profunda da América do Sul.",
                "A atração gravitacional da Lua que puxa a água subterrânea em direção ao espaço sideral.",
                "O congelamento eterno da água em profundidades superiores a dez metros."
            ],
            "A",
            "Poluentes agrícolas (como nitratos e pesticidas) e chorume de lixões infiltrados nas zonas de afloramento e recarga do aquífero podem contaminar reservas subterrâneas por séculos."
        ),
        (
            "Durante a noite na praia, a areia esfria rapidamente, enquanto a água do mar permanece agradavelmente morna. A explicação científica para esse fato fundamenta-se no:",
            [
                "Fato de a água possuir calor específico muito maior que o da areia, retendo a energia térmica absorvida durante o dia por mais tempo.",
                "Calor gerado pelas conchas do mar que realizam combustão à noite.",
                "Fato de a areia ser um metal condutor que atrai o frio da Lua cheia.",
                "Efeito magnético que transforma a água salgada em vapor aquecido ao anoitecer.",
                "Fato de a água do mar receber luz solar mesmo durante a escuridão da noite."
            ],
            "A",
            "A areia tem baixo calor específico (aquece e esfria rápido). A água tem alto calor específico ($1{,}0 \text{ cal/g}^\circ\text{C}$), exigindo grande quantidade de calor para variar de temperatura, esfriando lentamente."
        ),
        (
            "Um agricultor percebeu que suas plantações sofrem menos com a falta de chuvas quando ele cobre o solo ao redor das plantas com palha seca (técnica de cobertura morta ou mulching). Essa técnica funciona porque:",
            [
                "A palha protege o solo contra a incidência direta do sol, reduzindo a evaporação e conservando a umidade por mais tempo.",
                "A palha produz água subterrânea através de atrito mecânico com as sementes.",
                "A palha transforma o oxigênio do ar em vapor de água por reação atômica.",
                "A palha impede que as raízes da planta absorvam água do solo desnecessariamente.",
                "A técnica atrai tempestades exclusivas para o terreno do agricultor."
            ],
            "A",
            "A cobertura com palha cria uma barreira térmica contra a radiação solar direta e o vento seco, minimizando a taxa de evaporação da água retida nos poros superficiais do solo."
        ),
        (
            "Em certas manhãs frias de inverno no Sul do Brasil, as pessoas acordam e encontram uma camada de cristais brancos de gelo cobrindo a grama e os telhados: a geada. Como se dá a formação física da geada?",
            [
                "O vapor de água do ar atmosférico entra em contato com superfícies com temperatura abaixo de zero grau Celsius e passa diretamente para o estado sólido (sublimação inversa/deposição).",
                "A chuva cai como líquido morno e o vento da manhã a congela em cinco minutos.",
                "As folhas das árvores transpiram cubos de gelo prontos para proteger os frutos.",
                "A terra expulsa água salgada congelada através de poços profundos.",
                "A luz da Lua resfria os minerais transformando-os em cristais de sal branco."
            ],
            "A",
            "A geada ocorre pela deposição direta do vapor d'água presente no ar em cristais de gelo quando as superfícies ao ar livre sofrem resfriamento radiativo noturno abaixo de 0 °C."
        ),
        (
            "Quando um reservatório hidrelétrico opera abaixo do chamado 'volume morto', quais são as consequências diretas para o sistema elétrico e para o meio ambiente?",
            [
                "A usina não consegue operar suas turbinas com segurança, forçando o acionamento de usinas termelétricas poluentes e encarecendo a conta de luz.",
                "A usina hidrelétrica passa a produzir eletricidade ilimitada sem precisar de água.",
                "O rio que corre abaixo da represa transborda e alaga todas as cidades vizinhas.",
                "A água restante torna-se potável instantaneamente sem necessidade de tratamento.",
                "As turbinas começam a sugar o ar atmosférico e produzem vento para todo o país."
            ],
            "A",
            "Sem volume útil de água, a pressão hidrostática não gira as turbinas, reduzindo a oferta de energia e exigindo a ligação de termelétricas fósseis com tarifas mais caras (bandeiras tarifárias)."
        ),
        (
            "Em uma bacia hidrográfica preservada, após uma tempestade torrencial de duas horas, a vazão do rio principal aumenta de forma suave e gradual ao longo de vários dias. Em uma bacia totalmente desmatada e urbanizada, após a mesma chuva, o rio sobe repentinamente em meia hora e depois seca. A causa dessa discrepância é:",
            [
                "A bacia preservada possui alta capacidade de infiltração e retenção no solo e na vegetação, enquanto na desmatada quase 100% da água escoa imediatamente pela superfície.",
                "A água da chuva na bacia florestada é mais pesada e se move mais devagar pela gravidade.",
                "Os animais da floresta bebem metade da água que cai do céu antes que ela chegue ao rio.",
                "As árvores desviam a água da chuva para outros países através de ventos supersônicos.",
                "Na cidade o asfalto evapora toda a água e a joga de volta nas nuvens em minutos."
            ],
            "A",
            "Solos florestados com matéria orgânica atuam como verdadeiras esponjas naturais: amortecem o pico de cheia, alimentam o fluxo de base subterrâneo e mantêm a vazão regular do rio por semanas."
        ),
        (
            "Nas estações de tratamento de água (ETA), a água bruta captada de rios e represas passa por etapas físicas e químicas para se tornar potável. Qual é o papel da etapa de filtração em leitos de areia e carvão antracito?",
            [
                "Reter partículas sólidas microscópicas e impurezas suspensas que não decantaram nas fases anteriores.",
                "Aquecer a água até a ebulição para que ela se transforme em vapor medicinal.",
                "Adicionar açúcar e sal para melhorar o sabor da água potável.",
                "Transformar a água turva em óleo lubrificante de máquinas industriais.",
                "Separar os átomos de oxigênio para comercializar em cilindros de hospitais."
            ],
            "A",
            "A filtração física em camadas de areia e carvão retém flocos residuais, sedimentos e microrganismos que permaneceram na água após a coagulação, floculação e decantação."
        ),
        (
            "Em muitas cidades brasileiras, no final de tardes quentes e ensolaradas de verão, formam-se tempestades rápidas e intensas, conhecidas popularmente como 'chuvas de verão'. O mecanismo físico predominante na gênese dessas chuvas é a:",
            [
                "Convecção térmica (o ar superficial superaquecido sobe rapidamente, transportando vapor que se expande, resfria e condensa em nuvens cúmulo-nimbo).",
                "Passagem de frentes frias glaciais vindas diretamente do Polo Norte a cada três horas.",
                "Respiração coletiva de todos os animais que soltam ar frio na atmosfera urbana.",
                "Solidificação da umidade do mar provocada por terremotos no fundo do oceano.",
                "Pressão exercida pela Lua que aperta as nuvens contra o solo no fim da tarde."
            ],
            "A",
            "As chuvas convectivas são típicas do verão tropical: o forte aquecimento solar gera correntes ascendentes vigorosas de ar quente e úmido que formam densas nuvens verticais (cumulonimbus) que descarregam pancadas de chuva."
        ),
        (
            "Durante a construção de cisternas em regiões semiáridas para a captação de água de chuva dos telhados das casas, deve-se descartar os primeiros minutos de chuva através de um dispositivo de desvio. Essa prática é necessária para:",
            [
                "Lavar previamente o telhado, evitando que poeira, fezes de pássaros e folhas secas contaminem a água armazenada na cisterna.",
                "Resfriar o solo para que a cisterna não derreta com a temperatura da água.",
                "Evitar que a cisterna transborde e cause inundações no sertão.",
                "Retirar o excesso de ouro e diamantes que vêm misturados nas primeiras gotas de chuva.",
                "Permitir que as plantas da calçada bebam água antes da família dona da casa."
            ],
            "A",
            "O descarte das primeiras águas (first flush) limpa o telhado de sujeiras acumuladas durante o período de estiagem, garantindo melhor qualidade físico-química e sanitária da água potável armazenada."
        ),
        (
            "Ao colocarmos água líquida na forma de cubos no congelador a -18 graus Celsius, as moléculas de água se organizam em uma rede cristalina hexagonal com espaços vazios maiores entre elas. Como consequência dessa estrutura molecular no estado sólido, o gelo:",
            [
                "Apresenta densidade menor que a da água líquida a 4 graus Celsius, flutuando nela.",
                "Fica dez vezes mais denso e afunda com grande velocidade em qualquer copo d'água.",
                "Perde toda a sua massa tornando-se um gás invisível dentro da geladeira.",
                "Passa a conduzir corrente elétrica com a mesma eficiência de um fio de cobre puro.",
                "Destrói quimicamente as moléculas de oxigênio ao redor do congelador."
            ],
            "A",
            "A água apresenta uma anomalia térmica: ao solidificar-se, sua rede hexagonal de ligações de hidrogênio expande o volume ocupado, reduzindo sua densidade para ~0,92 g/cm³, razão pela qual o gelo flutua na água líquida."
        ),
        (
            "Em regiões costeiras do semiárido ou em ilhas sem nascentes, o processo de dessalinização da água do mar é empregado para produzir água doce. O método térmico de dessalinização por destilação imita diretamente qual etapa do ciclo natural da água?",
            [
                "A evaporação da água salgada seguida da condensação do vapor puro em uma superfície resfriada.",
                "A sedimentação de rochas no fundo dos oceanos por gravidade.",
                "A evapotranspiração de algas marinhas microscópicas na praia.",
                "O congelamento instantâneo do sal em blocos de mármore.",
                "A absorção da água do mar pelas raízes de manguezais costeiros."
            ],
            "A",
            "A destilação térmica reproduz artificialmente o ciclo hidrológico: aquece-se a água do mar até vaporizar (deixando os sais dissolvidos para trás) e condensa-se o vapor d'água puro resultante em tubulações resfriadas."
        ),
        (
            "A poluição dos corpos hídricos por esgoto doméstico sem tratamento causa a eutrofização de lagoas e represas. O excesso de matéria orgânica provoca a proliferação descontrolada de algas na superfície, bloqueando a luz solar. Qual é a consequência direta para a vida aquática profunda?",
            [
                "A morte de plantas subaquáticas e o consumo de todo o oxigênio dissolvido pelas bactérias decompositoras, provocando a asfixia em massa dos peixes.",
                "O aumento da fotossíntese profunda e a multiplicação de cardumes de peixes de água doce.",
                "A transformação da lagoa em uma mina de carvão mineral de alta pureza energética.",
                "A evaporação imediata de toda a água da lagoa em menos de 24 horas.",
                "O resfriamento extremo da água transformando a superfície em uma pista de patinação de gelo."
            ],
            "A",
            "Sem luz solar, cessa a fotossíntese submersa. A morte das algas alimenta bactérias aeróbias que esgotam o oxigênio dissolvido na água, colapsando a cadeia alimentar aquática."
        ),
        (
            "Um grupo de biólogos estudou uma floresta nativa preservada e observou que a umidade do ar sob a copa das árvores manteve-se em 85% durante todo o dia, enquanto em uma pastagem vizinha a umidade caiu para 35% ao meio-dia. A floresta mantém a umidade estável porque:",
            [
                "As árvores reduzem a incidência direta de radiação solar sobre o solo e liberam continuamente vapor pela transpiração, criando um microclima ameno e úmido.",
                "A floresta atrai água mágica do centro da Terra através do tronco das árvores.",
                "As árvores impedem que o oxigênio escape, queimando o ar e gerando água líquida.",
                "O gado da pastagem bebe todo o vapor de água atmosférico durante o dia.",
                "A pastagem possui ímãs no solo que repelem a umidade para o espaço sideral."
            ],
            "A",
            "O dossel florestal amortece a radiação solar direta e o vento ressecante, e a contínua transpiração estomática das árvores injeta umidade constante no ambiente sub-bosque, criando um microclima protegido."
        )
    ]
    
    # 20 Questões Difíceis (q41-q60)
    dificeis = [
        (
            "Um município de 50.000 habitantes possui sua bacia hidrográfica delimitada por uma área de recarga de 100 km² (100.000.000 m²). Em um determinado ano, o índice pluviométrico total registrado foi de 1.500 mm (1,5 metros de precipitação). Estudos hidrogeológicos revelam que 50% dessa água precipita e evapotranspira de volta à atmosfera, 35% é perdida por escoamento superficial direto para outros municípios e apenas 15% infiltra efetivamente no solo para recarregar o aquífero subterrâneo local. A companhia municipal de água precisa dimensionar o volume máximo anual que pode ser bombeado dos poços artesianos sem provocar o rebaixamento do lençol freático. Determine a interpretação física e hidrológica correta para essa gestão sustentável.",
            [
                "A recarga anual do aquífero é de 22,5 milhões de metros cúbicos; portanto, o bombeamento total sustentável deve ser rigorosamente igual ou inferior a esse volume para evitar o colapso dos poços.",
                "O bombeamento seguro pode atingir 150 milhões de metros cúbicos anuais, pois o aquífero fabrica água nova espontaneamente no subsolo.",
                "A cidade não deve bombear nenhuma água subterrânea porque poços artesianos causam terremotos continentais imediatos.",
                "A recarga anual é de apenas 1.500 litros de água, tornando o uso de poços artesianos totalmente inviável para 50.000 habitantes.",
                "Toda a água precipitada (150 milhões de m³) infiltra e fica disponível no subsolo, permitindo consumo ilimitado pela população."
            ],
            "A",
            "Cálculo do volume total de precipitação na bacia: O volume total de chuva recebido pela área é $V_{\text{chuva}} = 100{,}000{,}000 \text{ m}^2 \times 1{,}5 \text{ m} = 150{,}000{,}000 \text{ m}^3$ de água por ano.",
            "Balanço hídrico e limite de exploração sustentável: Como apenas 15% da água infiltra e recarrega a zona saturada, o volume útil renovável anual é $V_{\text{recarga}} = 150{,}000{,}000 \times 0{,}15 = 22{,}500{,}000 \text{ m}^3$. Para que o sistema opere em estado estacionário sem rebaixamento crônico do lençol freático nem secamento de nascentes de cabeceira, a vazão média de extração antrópica não pode ultrapassar essa cota de recarga anual."
        ),
        (
            "Em um laboratório de meteorologia física, uma câmara hermética de vidro é preenchida com ar saturado de vapor de água a 25 graus Celsius e totalmente livre de partículas de poeira (ar ultrafiltrado). Ao reduzir rapidamente a pressão interna da câmara simulando a subida de uma massa de ar na atmosfera (expansão adiabática), os pesquisadores notam que a temperatura cai para 10 graus Celsius, mas NENHUMA nuvem visível se forma no interior do recipiente. Em seguida, injetam uma pequena quantidade de fumaça e poeira fina na câmara, e instantaneamente surge uma espessa e densa nuvem branca. Qual é a fundamentação física para esse fenômeno?",
            [
                "A condensação em gotículas visíveis na troposfera exige a presença de núcleos de condensação higroscópicos, sem os quais o vapor d'água permanece em estado metaestável de supersaturação sem agregar gotículas.",
                "A fumaça esfriou o ar instantaneamente até 500 graus negativos congelando o vidro da câmara.",
                "O ar ultrafiltrado não contém moléculas de água pura, que só existem na presença de fumaça tóxica.",
                "As partículas de poeira absorveram toda a água transformando-a em pedras pesadas transparentes.",
                "A redução da pressão quebrou as ligações químicas da água em átomos isolados de hidrogênio."
            ],
            "A",
            "Termodinâmica da nucleação homogênea vs heterogênea: Para que moléculas de vapor d'água se unam em gotículas microscópicas no ar limpo (nucleação homogênea), é necessária uma supersaturação extrema (centenas de por cento), pois a elevada curvatura de microgotículas recém-nascidas eleva drasticamente a pressão de vapor de equilíbrio (Efeito Kelvin).",
            "Papel dos aerossóis como núcleos de condensação: Na atmosfera real, a nucleação heterogênea ocorre com supersaturações diminutas (menores que 1%), porque os aerossóis em suspensão (fuligem, sal marinho, argilas minerais) fornecem superfícies prontas que reduzem a barreira energética de tensão superficial, permitindo a coalescência rápida de água líquida em gotículas formadoras de nuvens."
        ),
        (
            "Muitas pessoas expressam a preocupação de que 'a água do planeta Terra está acabando e um dia o mundo ficará sem nenhuma água'. Analise a veracidade científica dessa afirmação sob a ótica da conservação de massa e da ecologia dos recursos hídricos globais.",
            [
                "A afirmação é incorreta do ponto de vista da matéria total: o planeta é um sistema praticamente fechado e a quantidade total de água é constante; o que está em crise crítica é a disponibilidade de água doce limpa e potável devido à contaminação, desmatamento e gestão predatória.",
                "A afirmação é rigorosamente correta, pois a gravidade da Terra joga 10% de toda a água dos oceanos para o espaço sideral todos os anos.",
                "A afirmação é correta porque as plantas consomem a água e a transformam em areia seca através da fotossíntese irreversível.",
                "A afirmação é falsa porque os vulcões produzem oceanos inteiros de água nova a cada erupção submarina.",
                "A afirmação é correta porque a água doce se transforma em sal mineral e nunca mais pode voltar a ser líquida."
            ],
            "A",
            "Princípio de conservação da massa no sistema Terra: O ciclo hidrológico atua há mais de 4 bilhões de anos em um sistema planetário com troca quase nula de matéria com o cosmos. A massa total de água da Terra permanece fixa em cerca de 1,386 bilhão de quilômetros cúbicos.",
            "Crise de disponibilidade e estresse hídrico antrópico: A problemática contemporânea reside no fato de que mais de 97% dessa água é salgada e grande parte da água doce acessível restante (menos de 1% do total) é degradada por despejo de esgoto sem tratamento, superexploração de aquíferos, agrotóxicos e alteração das bacias por desmatamento, gerando crises de abastecimento em sociedades humanas locais."
        ),
        (
            "Em grandes metrópoles conurbadas, a substituição massiva da vegetação nativa por asfalto, concreto e telhados escuros, associada à canalização e retificação de córregos, gera as chamadas 'Ilhas de Calor Urbanas'. Explique como essa transformação do meio ambiente afeta o ciclo hidrológico local e a formação de temporais urbanos violentos.",
            [
                "O solo impermeável reduz a evapotranspiração latente e aquece o ar urbano, intensificando fortes correntes convectivas ascendentes que precipitam temporais catastróficos com enchentes imediatas por falta de infiltração.",
                "A presença do asfalto suga as nuvens para o subterrâneo e elimina qualquer possibilidade de chuva na cidade.",
                "O calor das cidades congela a umidade da atmosfera transformando todas as chuvas de verão em nevascas polares.",
                "Os prédios altos funcionam como gigantescas esponjas que absorvem a chuva antes que ela toque o chão da rua.",
                "A ilha de calor urbana transforma o oxigênio do ar em água salgada pesada que quebra os telhados das casas."
            ],
            "A",
            "Alteração do balanço de energia superficial: Sem vegetação e umidade superficial para absorver calor na forma de calor latente de evaporação, a radiação solar converte-se predominantemente em calor sensível, superaquecendo as superfícies minerais urbanas e criando bolsões de ar com temperaturas de 3 a 10 °C acima do entorno rural.",
            "Gênese de temporais e colapso de drenagem pluvial: O ar quente sobre a cidade ascende vigorosamente em correntes convectivas que sugam a umidade periférica, disparando a formação explosiva de nuvens cumulonimbus no final da tarde. Como 80% a 90% da superfície urbana é impermeabilizada, a torrente pluvial escoa instantaneamente para canais retificados com tempo de concentração baixíssimo, provocando transbordamentos e inundações devastadoras."
        ),
        (
            "Em uma árvore de grande porte da Floresta Amazônica com 45 metros de altura (como a sumaúma ou a castanheira), as raízes absorvem dezenas de litros de água por dia no solo e conduzem essa seiva até as folhas mais altas do dossel, sem que a planta utilize nenhuma bomba mecânica ou energia muscular. Analise os princípios físicos envolvidos nessa ascensão contínua contra a força gravitacional.",
            [
                "A água sobe pelos vasos microscópicos do xilema impulsionada pela tensão gerada pela evapotranspiração nas folhas, sustentada pelas fortes forças de coesão (ligações de hidrogênio) e adesão molecular da água (Teoria de Dixon).",
                "A água sobe porque as folhas das árvores produzem um ímã potente que atrai a água do solo por magnetismo estático.",
                "A seiva ascende porque o solo da floresta é superaquecido por magma que ferve a água empurrando-a como vapor sob pressão.",
                "A água sobe empurrada por formigas e cupins que carregam gotas líquidas nas costas por dentro da casca da árvore.",
                "A gravidade da Terra atua ao contrário dentro de florestas preservadas, fazendo todos os líquidos caírem para cima."
            ],
            "A",
            "Mecanismo de tensão e coesão de Dixon: A contínua evaporação da água pelos estômatos foliares gera um potencial hídrico negativo acentuado (pressão hidrostática negativa ou tensão de sucção) nas terminações das nervuras das folhas.",
            "Propriedades hidrodinâmicas do xilema: A alta polaridade da molécula de água sustenta vigorosas ligações de hidrogênio entre si (força de coesão) e com as paredes de celulose e lignina dos vasos condutores capilares (adesão). Essas forças mantêm a coluna d'água ininterrupta como uma corda molecular contínua que é puxada da raiz até o topo da copa, injetando toneladas de vapor na atmosfera sem gasto direto de energia metabólica pela planta."
        ),
        (
            "A água necessita absorver cerca de 540 calorias para evaporar cada grama líquida a 100 graus Celsius (calor latente de vaporização), sendo este um dos maiores valores entre todas as substâncias da natureza. Quando essa massa colossal de vapor d'água sobe e condensa-se nas altas camadas da atmosfera para formar nuvens e chuvas, o que acontece com essa imensa quantidade de energia térmica acumulada?",
            [
                "A energia térmica latente é liberada diretamente para o ar atmosférico circundante, aquecendo a massa de ar e alimentando a circulação de ventos, frentes meteorológicas e tempestades tropicais.",
                "O calor latente é totalmente aniquilado do universo, desrespeitando as leis da física clássica.",
                "A energia transforma-se em gravidade adicional que puxa a Lua para mais perto da Terra.",
                "O calor é absorvido pelas gotas de chuva líquida que caem sobre as cidades a mais de 200 graus Celsius.",
                "A energia se converte em ouro atômico depositado no interior das gotas de chuva."
            ],
            "A",
            "Armazenamento de calor latente na evaporação: Quando a água líquida evapora nos oceanos tropicais, ela sequestra calor das águas marinhas e o encapsula na forma de energia latente de separação molecular, sem alterar a temperatura do vapor.",
            "Liberação térmica na condensação atmosférica: Ao atingir altitudes elevadas e condensar em gotículas líquidas, as moléculas restauram as ligações de hidrogênio, liberando exatamente as 540 cal/g na forma de calor latente de condensação. Esse calor aquece a coluna de ar, sustentando as fortes correntes térmicas ascendentes que impulsionam furacões, tufões e a redistribuição energética dos trópicos para as zonas polares."
        ),
        (
            "Em uma bacia hidrográfica de relevo montanhoso, massas de ar oceânicas úmidas sopram do mar em direção ao continente. Ao encontrarem uma cadeia de montanhas íngreme (como a Serra do Mar no Brasil), o ar é forçado a subir a encosta, sofrendo expansão e resfriamento adiabático. Esse processo gera chuvas torrenciais na vertente voltada para o oceano (barlavento), enquanto a vertente oposta (sotavento) recebe ar seco e quente, formando uma região de estiagem crônica. Esse fenômeno meteorológico é denominado:",
            [
                "Chuva orográfica (ou chuva de relevo), com criação de uma zona de sombra de chuva no sotavento.",
                "Precipitação magnética provocada pelo minério de ferro das montanhas.",
                "Efeito estufa polar reverso exclusivo de regiões com morros.",
                "Tempestade de areia vulcânica decorrente da quebra de rochas continentais.",
                "Inversão térmica de inverno provocada por poluentes industriais."
            ],
            "A",
            "Mecanismo de elevação forçada e condensação no barlavento: O relevo montanhoso funciona como uma rampa física. Conforme a massa de ar sobe a vertente de barlavento, a pressão atmosférica cai com a altitude, o ar expande e resfria adiabaticamente, atingindo o ponto de orvalho e descarregando intensas chuvas orográficas.",
            "Descida adiabática e sombra de chuva no sotavento: Após transpor o cume da serra, a massa de ar perdeu quase toda a sua umidade líquida. Ao descer a encosta de sotavento, o ar sofre compressão adiabática, aquecendo-se a taxas secas de ~10 °C/km, tornando-se extremamente seco e inibindo a condensação, criando a chamada 'sombra de chuva' que condiciona faixas áridas ou semiáridas no interior."
        ),
        (
            "Um grupo de geólogos perfurou dois poços profundos em uma mesma fazenda. O Poço 1 extrai água de uma camada de areia e cascalho solto localizada entre 10 e 25 metros de profundidade, com nível de água livre conectado diretamente à superfície. O Poço 2 perfurou uma camada impermeável de argila e granito de 80 metros de espessura e atingiu um horizonte arenoso confinado a 120 metros de profundidade, onde a água jorrou espontaneamente sem bomba (poço artesiano surgente). Diferencie hidrogeologicamente os dois mananciais.",
            [
                "O Poço 1 capta água de um aquífero livre (freático), vulnerável a contaminações superficiais e oscilações de seca, enquanto o Poço 2 acessa um aquífero confinado sob pressão hidrostática, mais protegido por camadas impermeáveis.",
                "O Poço 1 retira água mineral gaseificada pronta e o Poço 2 retira água salgada venenosa.",
                "Ambos os poços captam rigorosamente a mesma água do mesmo cano de esgoto subterrâneo da fazenda.",
                "O Poço 2 jorra espontaneamente porque a água profunda do planeta é empurrada pelo fogo do centro da Terra.",
                "O Poço 1 não possui água líquida, apenas vapor a 300 graus Celsius de temperatura."
            ],
            "A",
            "Aquífero livre ou freático: A água subterrânea preenche poros de materiais geológicos permeáveis e sua superfície livre está em contato com a pressão atmosférica através dos poros do solo. A recarga é local e direta, tornando-o extremamente suscetível à seca estacional e à infiltração de defensivos agrícolas e fossas.",
            "Aquífero confinado ou artesiano: O estrato permeável está aprisionado entre camadas impermeáveis de rochas ou argilas consolidadas (aquitardos/aquicludos). A recarga ocorre em regiões distantes de afloramento. A água encontra-se confinada sob forte pressão piezométrica; ao ser perfurado o teto rochoso, a pressão eleva a coluna de água acima do nível do aquífero, podendo jorrar naturalmente na boca do poço (surgência artesiana)."
        ),
        (
            "Durante um experimento de ecologia florestal comparada, monitorou-se o destino de 1.000 mm de chuva anual em duas microbacias adjacentes de 10 hectares cada. A Microbacia Alpha é coberta por mata secundária densa com serapilheira espessa de folhas secas no solo; a Microbacia Beta teve sua floresta completamente desmatada e o solo queimado para plantio raso. Qual será o balanço comparativo aproximado de escoamento superficial versus infiltração nas duas áreas?",
            [
                "Na Microbacia Alpha, cerca de 70% da chuva infiltra suavemente e apenas 15% escoa superficialmente; na Microbacia Beta, o escoamento superficial atinge mais de 60%, causando erosão severa e rebaixando o lençol freático local.",
                "Ambas as microbacias absorvem rigorosamente 100% da água da chuva sem qualquer diferença mensurável.",
                "Na Microbacia Beta toda a chuva evapora instantaneamente no ar sem que nenhuma gota toque o solo estéril.",
                "Na Microbacia Alpha as árvores impedem que a chuva caia, jogando a água para a atmosfera por gravidade reversa.",
                "Na Microbacia Beta a água da chuva transforma a terra em petróleo combustível de alta octanagem."
            ],
            "A",
            "Hidrologia de bacias florestadas com serapilheira: O dossel atenua o impacto cinético das gotas, e a serapilheira orgânica no solo esponjoso retarda a velocidade da lâmina d'água, maximizando o tempo de contato e promovendo taxas de infiltração elevadas (70% ou mais) que sustentam o fluxo de base contínuo.",
            "Degradação hidrológica por desmatamento e queimada: A queima destrói a matéria orgânica e calcina o solo superficial, criando uma crosta impermeável (efeito hidrofóbico das cinzas). A ausência de raízes acelera a erosão laminar, e o escoamento superficial direto salta para 60% a 80%, assoreando canais a jusante e inviabilizando a recarga do lençol durante o período seco."
        ),
        (
            "Em regiões frias de latitudes altas no inverno, os grandes lagos de água doce congelam apenas na superfície, formando uma camada espessa de gelo de 30 a 50 cm de espessura, enquanto a água no fundo do lago permanece líquida a aproximadamente 4 graus Celsius. Esse comportamento permite que os peixes, plantas e organismos aquáticos sobrevivam durante os meses de frio congelante. Qual propriedade termodinâmica anômala da água é a causa fundamental dessa preservação da vida?",
            [
                "A densidade máxima da água líquida ocorre a 4 graus Celsius; ao resfriar abaixo de 4 graus até congelar, a água se expande e torna-se menos densa, flutuando e formando uma placa isolante térmica na superfície.",
                "O fundo dos lagos é aquecido por usinas nucleares instaladas pelos governos nos países frios.",
                "Os peixes nadam com extrema velocidade no fundo gerando calor por atrito suficiente para ferver o barro.",
                "A água do fundo não congela porque contém sal mineral e açúcar adicionados pelos animais marinhos.",
                "O gelo é um supercondutor de calor que canaliza a luz das estrelas diretamente para as algas do fundo."
            ],
            "A",
            "Anomalia volumétrica da água: Ao contrário da esmagadora maioria dos líquidos que se contraem continuamente até a solidificação, a água atinge sua densidade máxima no estado líquido a 3,98 °C (~4 °C). Abaixo dessa temperatura, as moléculas começam a pré-organizar redes tetraédricas abertas com ligações de hidrogênio, expandindo o volume específico.",
            "Estratificação térmica e isolamento físico do gelo: Em um lago exposto ao inverno, a água resfriada a 4 °C desce para o fundo por ser a mais densa. A água que continua se resfriando até 0 °C permanece na superfície por ser menos densa, congelando de cima para baixo. Como o gelo é um péssimo condutor de calor, a placa superficial atua como um isolante térmico que impede que o frio do ar ambiente atinja as camadas profundas, mantendo a água do fundo líquida a 4 °C e protegendo a biosfera aquática."
        ),
        (
            "A construção de grandes reservatórios de hidrelétricas em regiões de floresta tropical densa e quente, quando realizada sem o desmatamento prévio da biomassa vegetal inundada, provoca graves distúrbios na qualidade das águas e na química da atmosfera. Explique o processo biogeoquímico envolvido.",
            [
                "A decomposição anaeróbia submersa da imensa biomassa florestal esgota o oxigênio dissolvido da água e gera emissões massivas de gás metano (CH4), um potente gás de efeito estufa.",
                "A inundação de árvores vivas transforma a água doce do reservatório em gasolina de aviação.",
                "As folhas afundadas absorvem toda a gravidade do fundo da represa fazendo os peixes flutuarem no ar.",
                "As árvores submersas continuam vivas e consomem toda a água da represa em menos de três meses.",
                "A represa atrai furacões espaciais que desviam a órbita da Lua ao redor da Terra."
            ],
            "A",
            "Esgotamento de oxigênio por demanda biológica: A inundação de milhões de toneladas de matéria orgânica vegetal submerge folhas e troncos. As bactérias aeróbias consomem rapidamente todo o oxigênio dissolvido nas camadas profundas da coluna d'água (hipolímnio), tornando o meio anóxico e letal para a ictiofauna nativa.",
            "Metanogênese anaeróbia e impacto climático: Na ausência de oxigênio, bactérias metanogênicas decompõem a celulose e a lignina, liberando gás metano ($CH_4$) e gás sulfídrico ($H_2S$, corrosivo e com odor fétido). O metano sobe em bolhas e escapa para a atmosfera na passagem pelas turbinas, apresentando um potencial de aquecimento global mais de 28 vezes superior ao do gás carbônico ao longo de 100 anos."
        ),
        (
            "Em uma cidade costeira que bombeia intensamente água de poços artesianos subterrâneos para abastecer hotéis e condomínios, os moradores começam a notar que a água das torneiras está se tornando progressivamente salobra e intragável. Engenheiros ambientais alertam para o fenômeno da 'Intrusão Salina'. Qual é a mecânica hidrogeológica desse processo?",
            [
                "A retirada excessiva de água doce subterrânea reduz a pressão hidrostática do lençol freático, permitindo que a água salgada do oceano avance e contamine os aquíferos costeiros continentais.",
                "O sal da praia evapora e entra nos canos das casas pela rede de ventilação do telhado.",
                "Os canos de ferro dos poços foram corroídos por bactérias que soltam sal marinho no barro.",
                "A gravidade da Lua puxou a areia da praia diretamente para o interior dos motores elétricos das bombas.",
                "Os peixes do mar furaram túneis na areia para nadar dentro das caixas d'água dos hotéis."
            ],
            "A",
            "Equilíbrio de densidades na interface água doce / água salgada: No litoral, a água doce subterrânea (menos densa, $1{,}00 \text{ g/cm}^3$) flutua sobre a água salgada marinha infiltrada nas rochas costeiras (mais densa, $1{,}025 \text{ g/cm}^3$). A relação de Ghyben-Herzberg estabelece que para cada metro de lençol de água doce acima do nível do mar, existem cerca de 40 metros de água doce abaixo do nível do mar equilibrando a cunha salina.",
            "Rebaixamento piezométrico e invasão marinha: Quando o bombeamento antrópico supera a taxa de recarga natural, o nível piezométrico da água doce rebaixa acentuadamente. A perda de pressão faz a cunha salina marinha subir e invadir o interior do continente, salinizando os poços e tornando a recuperação hidrogeológica extremamente lenta e onerosa."
        ),
        (
            "A técnica de irrigação agrícola por gotejamento subterrâneo ou localizado apresenta eficiência de uso da água superior a 90%, enquanto a irrigação por aspersão convencional com canhões de alta pressão frequentemente não atinge 60% de eficiência em dias quentes e ventosos. A principal razão física dessa discrepância no ciclo hídrico local é:",
            [
                "Na aspersão aérea, grande parte da água pulverizada em gotículas finas evapora antes de tocar o solo ou é carreada pelo vento, enquanto o gotejamento deposita água diretamente na zona radicular sem perdas por evaporação prematura.",
                "A irrigação por aspersão destrói quimicamente a água transformando-a em nitrogênio puro no ar.",
                "O gotejamento subterrâneo atrai água das chuvas passadas por atrito magnético com a mangueira plástica.",
                "As plantas têm aversão a gotas de água que caem de cima, fechando suas folhas para não beber.",
                "A aspersão aérea consome todo o oxigênio do solo tornando as raízes secas e quebradiças."
            ],
            "A",
            "Mecanismos de perda hídrica na aspersão aérea: Ao lançar jatos d'água no ar em dias de baixa umidade relativa e vento, a alta relação superfície/volume das gotículas maximiza a taxa de evaporação direta e a deriva atmosférica, perdendo até 40% do volume antes mesmo que a água umedeça o solo.",
            "Eficiência de aplicação no gotejamento: A irrigação por gotejamento aplica vazões mínimas e contínuas rente ao colo ou sob a superfície do solo (zona radicular ativa). A lâmina d'água não é exposta à radiação solar nem ao vento, minimizando a evaporação e eliminando o escoamento superficial inútil."
        ),
        (
            "Em regiões de pastagens degradadas pelo pisoteio contínuo de gado bovino pesado, ocorre a chamada 'Compactação do Solo'. Sob a ótica do ciclo hidrológico e da conservação edáfica, quais são os impactos dessa compactação nas etapas de infiltração e recarga de aquíferos?",
            [
                "A compactação esmaga os macroporos do solo, reduzindo drasticamente a condutividade hidráulica e a taxa de infiltração, convertendo a precipitação em escoamento superficial erosivo e secando as nascentes no entorno.",
                "O solo compactado absorve água com velocidade três vezes maior do que uma floresta nativa preservada.",
                "O pisoteio do gado transforma a terra em uma esponja vegetal que elimina o risco de secas na região.",
                "A compactação impede que a água da chuva evapore para o ar, fazendo o sol se apagar gradualmente.",
                "As patas do gado perfuram poços artesianos naturais que jorram água mineral pura por toda a fazenda."
            ],
            "A",
            "Física do solo e alteração da porosidade estrutural: A pressão mecânica exercida pelas patas dos animais compacta os horizontes superficiais, eliminando os macroporos responsáveis pela aeração e condução rápida de fluidos e aumentando a densidade aparente do solo.",
            "Efeitos hidrológicos em cascata: Com a condutividade hidráulica saturada deprimida, a taxa de infiltração do terreno torna-se inferior à intensidade pluviométrica da maioria das chuvas. O excedente escoa em enxurradas superficiais que transportam camadas férteis de solo para os cursos d'água (erosão e assoreamento), e a redução na percolação impede a recarga hídrica profunda que alimenta as nascentes de cabeceira durante o estio."
        ),
        (
            "Em grandes bacias hidrográficas continentais, a implantação de Sistemas Agroflorestais (SAFs), que consorciam árvores nativas, frutíferas e lavouras agrícolas na mesma área com manejo contínuo de poda e adubação verde, melhora a resiliência hídrica do ecossistema. Explique como a presença dos múltiplos estratos vegetais atua sobre o ciclo hidrológico.",
            [
                "A diversidade de raízes em diferentes profundidades descompacta o perfil do solo, a serapilheira contínua conserva a umidade e o dossel multicamada amortece tempestades e sustenta a evapotranspiração regional.",
                "Os sistemas agroflorestais impedem que a água da chuva atinja o solo para não molhar as sementes.",
                "As árvores frutíferas bebem toda a água subterrânea e forçam a seca dos rios vizinhos propositalmente.",
                "O consórcio de plantas atrai terremotos que abrem fendas para o escoamento do magma terrestre.",
                "A agrofloresta elimina completamente a evaporação fazendo o ar da fazenda ficar 100% seco o ano todo."
            ],
            "A",
            "Arquitetura radicular e permeabilidade profunda: Em um SAF, árvores de dossel com raízes profundas rompem horizontes adensados (bioperfuração) e bombeiam nutrientes do subsolo, enquanto arbustos e culturas anuais ocupam camadas intermediárias, criando uma rede intrincada que otimiza a infiltração de água e a recarga dos aquíferos.",
            "Conservação de umidade por microclima e matéria orgânica: A poda periódica de biomassa gera espessa cobertura morta sobre o solo, protegendo-o contra a dessecação e servindo de alimento para microrganismos que estruturam agregados estáveis. O dossel estratificado reduz a temperatura local em vários graus, equilibrando a taxa de evapotranspiração e garantindo segurança hídrica mesmo em estiagens."
        ),
        (
            "A cobertura de neve e gelo nas calotas polares e geleiras continentais reflete de 80% a 90% da radiação solar incidente de volta para o espaço (alto albedo planetário). Com o aquecimento global, o derretimento do gelo expõe a água do oceano ou o solo escuro, que possuem albedo baixo e absorvem mais de 90% da energia solar. Esse mecanismo representa um exemplo clássico de:",
            [
                "Feedback positivo (retroalimentação amplificadora), no qual o derretimento do gelo reduz o albedo, absorve mais calor solar e acelera ainda mais o aquecimento e o derretimento do gelo restante.",
                "Feedback negativo estabilizador que resfria a Terra instantaneamente em dez graus.",
                "Transformação química nuclear espontânea da água salgada em vapor de mercúrio.",
                "Equilíbrio termodinâmico perfeito que anula os efeitos de gases de efeito estufa.",
                "Fenômeno puramente magnético sem qualquer correlação com calor ou energia solar."
            ],
            "A",
            "Mecânica do albedo de superfície: O albedo representa a fração da radiação eletromagnética solar refletida por uma superfície. Superfícies brancas e brilhantes de gelo e neve nova refletem até 90% dos raios solares sem absorvê-los.",
            "Alça de retroalimentação climática (Ice-Albedo Feedback): Ao retrair as geleiras, superfícies escuras de rocha e água marinha aberta (albedo ~10%) são expostas, convertendo luz em calor sensível. Esse acúmulo de energia térmica no oceano aquece as camadas baixas da atmosfera, derretendo mais gelo e intensificando a evaporação e o ciclo hidrológico de forma desestabilizadora."
        ),
        (
            "Durante um estudo hidrológico em uma região de cavernas e relevo cárstico (formado por rochas calcárias solúveis), os cientistas lançaram um corante vegetal atóxico fluorescente no sumidouro de um rio que desapareceu no interior da rocha. Quarenta e oito horas depois, o corante ressurgiu límpido em uma grande nascente ressurgente localizada a 15 km de distância. O que esse experimento evidencia sobre o escoamento em aquíferos cársticos?",
            [
                "Em aquíferos cársticos fraturados com condutos e cavernas de dissolução química, a água subterrânea flui velozmente por condutos livres, com velocidades comparáveis às de rios superficiais e baixa capacidade de filtragem natural.",
                "A rocha calcária transformou o corante vegetal em água salobra através de reações nucleares.",
                "A água subterrânea sempre se move a menos de um milímetro por ano em qualquer tipo de formação geológica.",
                "O corante evaporou no sumidouro e viajou em formato de nuvem de fumaça pela atmosfera externa até a nascente.",
                "O experimento fracassou totalmente porque rios subterrâneos não existem na natureza."
            ],
            "A",
            "Geomorfologia cárstica e porosidade secundária: Em terrenos calcários, a água da chuva acidificada pelo gás carbônico ($CO_2$) dissolve o carbonato de cálcio ($CaCO_3$), abrindo sumidouros, dolinas, galerias e condutos subterrâneos de dimensões métricas.",
            "Velocidade e vulnerabilidade hidrogeológica: Diferentemente de aquíferos sedimentares porosos (onde a água percolada avança centímetros ou metros por ano através de minúsculos poros), em sistemas cársticos o fluxo ocorre em regime turbulento por galerias abertas a velocidades de centenas de metros por hora. Isso implica que poluentes despejados na superfície podem percorrer dezenas de quilômetros em poucas horas sem passar por filtragem mecânica significativa, contaminando mananciais distantes."
        ),
        (
            "Em processos industriais modernos de conservação de recursos hídricos, implementa-se o conceito de 'Reúso de Água e Ciclo Fechado'. Em uma fábrica de celulose e papel, as águas residuais do processo fabril passam por tratamento biológico avançado, osmose reversa e desinfecção por ultravioleta, retornando para a caldeira e para a lavagem de matéria-prima. Sob a ótica do ciclo da água sustentável, essa prática resulta em:",
            [
                "Drástica redução na captação de água nova em rios e mananciais locais e eliminação do despejo de efluentes poluentes nos corpos receptores da bacia.",
                "Aumento inevitável do consumo de água doce dos rios em mais de trezentos por cento.",
                "Destruição das moléculas de água por excesso de passagens por bombas industriais.",
                "Liberação de radiação ultravioleta prejudicial sobre os peixes dos rios da cidade.",
                "Transformação da fábrica em uma usina termonuclear sem controle governamental."
            ],
            "A",
            "Conceito de economia circular aplicada a recursos hídricos: O modelo linear tradicional de 'captar da natureza, utilizar e descartar o efluente poluído' sobrecarrega a capacidade de suporte dos ecossistemas aquáticos e aumenta a vulnerabilidade da indústria a secas regionais.",
            "Benefícios ecossistêmicos do circuito fechado: O polimento de efluentes e sua recirculação interna permitem que uma mesma massa de água seja reutilizada dezenas de vezes antes de ser reposta, poupando a vazão ecológica dos mananciais vizinhos e preservando a qualidade biológica dos rios para as futuras gerações."
        ),
        (
            "Em uma feira de ciências sustentáveis, um grupo de alunos montou um dessalinizador solar passivo utilizando uma bacia preta com água do mar coberta por uma placa de vidro inclinada voltada para o sol, com uma canaleta de coleta na borda inferior. Ao final de um dia de sol forte, a bacia continha crostas de sal no fundo e a canaleta havia recolhido 1,5 litro de água doce perfeitamente potável. Explique a sequência termodinâmica de eventos que gerou a água doce pura.",
            [
                "A placa preta absorve a radiação solar e aquece a água salgada, acelerando sua evaporação; o vapor d'água puro ascende, condensa ao tocar o vidro superior mais frio e escorre por gravidade até a canaleta limpa.",
                "O vidro atrai os átomos de sal da água e os expulsa para fora da bacia por magnetismo.",
                "A luz solar queima o sal marinho transformando-o em vapor de oxigênio gasoso respirável.",
                "A água salgada atravessou os poros do vidro transparente enquanto o sal ficou preso no fundo da bacia.",
                "As bactérias da água do mar comeram todo o cloreto de sódio gerando água potável na canaleta."
            ],
            "A",
            "Captação de calor e separação de fase por evaporação: A cor preta da bacia atua como corpo negro que absorve o espectro solar visível e o converte em calor sensível, aquecendo a água do mar. O aumento da temperatura eleva a pressão de vapor d'água na interface líquida, acelerando a evaporação molecular. Como os sais dissolvidos (íons $Na^+$, $Cl^-$, $Mg^{2+}$) não evaporam nessas condições brandas, eles permanecem no fundo da bacia.",
            "Condensação e coleta gravitacional da água purificada: O vapor ascendente entra em contato com a superfície interna do vidro que está resfriada pelo ar ambiente externo. O vapor cede calor latente e condensa em gotículas puras de água destilada. A inclinação de 30° da placa de vidro direciona o escoamento contínuo das gotas condensadas por gravidade e tensão superficial até a canaleta coletora, entregando água doce limpa e segura para o consumo."
        ),
        (
            "As florestas ripárias (ou matas ciliares) localizadas nas margens de rios e lagos são consideradas Áreas de Preservação Permanente (APP) pela legislação ambiental brasileira (Código Florestal). Em situações de enchentes severas sazonais em bacias hidrográficas, qual é o papel desempenhado pela vegetação ripária no amortecimento de cheias e na proteção da infraestrutura de pontes e estradas a jusante?",
            [
                "A vegetação ripária e os troncos das árvores oferecem grande rugosidade hidráulica superficial, reduzindo a velocidade da correnteza de inundação e dissipando a energia destrutiva da enxurrada.",
                "As raízes das árvores ripárias puxam as pontes de concreto para baixo afundando-as de propósito.",
                "A mata ciliar impede que a água da enchente chegue ao oceano, forçando a água a voltar para o céu.",
                "As árvores ciliares aquecem a água do rio até ferver e evaporar em menos de cinco minutos.",
                "A presença de matas ciliares atrai enxurradas com o dobro de força destrutiva para as cidades."
            ],
            "A",
            "Mecânica dos fluidos e rugosidade hidráulica do leito maior: Quando um rio extravasa seu leito menor durante picos de cheia, a água invade a planície de inundação. Em leitos desprovidos de vegetação ou canalizados em concreto, o atrito hidráulico é quase nulo, permitindo que a enxurrada adquira velocidades ultra-altas com tremendo poder de choque mecânico e arraste de estruturas.",
            "Dissipação de energia e retenção de sedimentos: A complexa teia de caules, arbustos e raízes da mata ciliar eleva expressivamente o coeficiente de rugosidade de Manning da planície aluvial. O atrito desfaz vórtices violentos, espalha a lâmina d'água suavemente sobre o terreno, retém detritos e troncos soltos e desacelera o pico de inundação, protegendo estradas, pontes e populações urbanas situadas a jusante de destruições catastróficas."
        )
    ]
    
    # Processa as 20 questões básicas
    for i, (enunciado, alts, gab, exp) in enumerate(basicas, 1):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF05CI02 | dificuldade: basico | objeto: ciclo-hidrologico-mudancas-estado-equilibrio -->")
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
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF05CI02 | dificuldade: intermediario | objeto: ciclo-hidrologico-mudancas-estado-equilibrio -->")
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
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF05CI02 | dificuldade: dificil | objeto: ciclo-hidrologico-mudancas-estado-equilibrio -->")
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
    lines.append("- ALTHOFF, Donald; BARROWS, Charles. Ciências Ambientais e Recursos Hídricos: Fundamentos e Aplicações. São Paulo: Blucher, 2012.")
    lines.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC/SEB, 2018.")
    lines.append("- HEWITT, Paul G. Física Conceitual. 12. ed. Porto Alegre: Bookman, 2015.")
    lines.append("- REBOUÇAS, Aldo da Cunha. Águas Doces no Brasil: Capital Ecológico, Uso e Conservação. 3. ed. São Paulo: Escrituras, 2006.")
    lines.append("- TUNDISI, José Galizia. Recursos Hídricos no Século XXI: Desafios e Sustentabilidade. São Paulo: Oficina de Textos, 2014.")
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

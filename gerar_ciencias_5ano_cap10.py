# -*- coding: utf-8 -*-
"""
Script gerador da lista de 60 exercícios do Capítulo 10 de Ciências do 5º Ano.
Habilidade BNCC: EF05CI12
Objeto: Periodicidade e formas aparentes das fases da Lua
"""

import sys
import subprocess

def main():
    tmp = "temp_draft.md"
    dest = "content/fundamental-1/5-ano/ciencias/cap-10-fases-lua-ciclos-lunares/ebooks/ef05ci12-exercicios.md"

    lines = []
    # Frontmatter
    lines.append("---")
    lines.append('série: "5º Ano do Ensino Fundamental"')
    lines.append('disciplina: "Ciências"')
    lines.append('objeto_de_conhecimento: "Periodicidade e formas aparentes das fases da Lua"')
    lines.append('habilidades: "EF05CI12"')
    lines.append('ebook_fonte: "content/fundamental-1/5-ano/ciencias/cap-10-fases-lua-ciclos-lunares/ebooks/ef05ci12.md"')
    lines.append('total_exercicios: 60')
    lines.append('distribuicao:')
    lines.append('  basico: 20')
    lines.append('  intermediario: 20')
    lines.append('  dificil: 20')
    lines.append("---")
    lines.append("")
    lines.append("# Exercícios: Periodicidade e Formas Aparentes das Fases da Lua")
    lines.append("")
    lines.append("## Nível Básico (Questões 1-20)")
    lines.append("")

    basicas = [
        (
            "Qual é a causa astronômica real das mudanças nas formas aparentes da Lua ao longo de cada mês?",
            ["A variação contínua do ângulo Sol-Terra-Lua que altera a porção iluminada visível da Terra.", "A sombra que o planeta Terra projeta sobre a Lua todos os fins de semana.", "O fato de a Lua engordar e emagrecer fisicamente ao longo do mês.", "As nuvens da atmosfera terrestre que cobrem pedaços da Lua com chuva.", "O acendimento e apagamento de lâmpadas nucleares na superfície lunar."],
            "A",
            "As fases da Lua decorrem puramente da geometria de iluminação e do ângulo sob o qual enxergamos a face iluminada a partir da Terra."
        ),
        (
            "Em qualquer dia ou instante do tempo, qual porcentagem exata da esfera global da Lua encontra-se iluminada pelo Sol?",
            ["Exatamente metade (50%) de sua superfície.", "Cem por cento (100%) da superfície.", "Apenas dez por cento (10%) da rocha.", "Zero por cento porque a Lua é opaca.", "Varia de 0% a 100% a cada duas horas."],
            "A",
            "Sendo uma esfera opaca banhada por luz solar distante, exatamente 50% da Lua está sempre iluminada pelo Sol no espaço."
        ),
        (
            "Identifique a fase da Lua em que a face iluminada está totalmente voltada para a Terra, brilhando como um disco prateado completo durante a noite inteira:",
            ["Lua Cheia.", "Lua Nova.", "Quarto Crescente.", "Quarto Minguante.", "Lua Gibosa Minguante."],
            "A",
            "Na Lua Cheia, a Terra fica entre o Sol e a Lua, permitindo que toda a metade lunar iluminada fique visível no céu noturno."
        ),
        (
            "Como se chama a fase lunar em que a face iluminada pelo Sol está virada na direção oposta à Terra, tornando o satélite invisível à noite a olho nu?",
            ["Lua Nova.", "Lua Cheia.", "Superlua.", "Quarto Crescente.", "Lua Azul."],
            "A",
            "Na Lua Nova, o lado não iluminado está voltado para a Terra, e o astro nasce e se põe no céu durante o dia ao lado do Sol."
        ),
        (
            "Quanto tempo dura aproximadamente o ciclo completo de lunação (mês sinódico), de uma Lua Nova até a próxima Lua Nova?",
            ["Cerca de 29,5 dias.", "Exatamente 7 dias.", "Cerca de 365 dias.", "Exatamente 24 horas.", "Cerca de 12 meses."],
            "A",
            "O ciclo de lunação (mês sinódico) dura 29 dias, 12 horas e 44 minutos (aproximadamente 29,5 dias terrestres)."
        ),
        (
            "Por qual motivo astronômico a humanidade observa sempre a mesma face física da Lua voltada para a Terra (Face Visível)?",
            ["Porque o tempo de rotação da Lua em torno de si mesma é rigorosamente igual ao tempo de revolução ao redor da Terra.", "Porque a Lua não gira sobre seu próprio eixo imaginário de rotação.", "Porque a face oculta da Lua está colada no fundo do espaço cósmico.", "Porque a Terra segura a Lua com cabos magnéticos invisíveis pelos polos.", "Porque a face traseira da Lua é feita de gás invisível transparente."],
            "A",
            "O acoplamento de maré síncrono faz o período de rotação e de revolução da Lua durarem exatos 27,3 dias, mantendo a mesma face voltada para nós."
        ),
        (
            "Aponte em qual horário aproximado a Lua Cheia nasce no horizonte Leste em qualquer local da Terra:",
            ["Por volta das 18 horas (ao pôr do Sol).", "Exatamente ao meio-dia (12 horas).", "Às 6 horas da manhã (ao nascer do Sol).", "Exatamente às 3 horas da madrugada.", "Às 9 horas da manhã em ponto."],
            "A",
            "Estando em posição oposta ao Sol no céu, a Lua Cheia nasce no Leste no momento exato em que o Sol se põe no Oeste (por volta das 18h)."
        ),
        (
            "Qual é o formato geométrico aparente que a Lua exibe no céu durante a fase de Quarto Crescente?",
            ["Uma meia-lua iluminada cobrindo metade do disco visível.", "Um círculo perfeitamente completo e brilhante.", "Uma foice invisível que não reflete nenhuma luz.", "Um triângulo luminoso com três pontas afiadas.", "Uma linha reta horizontal cortando o zênite."],
            "A",
            "No Quarto Crescente observamos exatamente 50% do disco lunar visível iluminado, com aspecto semicircular de meia-lua."
        ),
        (
            "Em relação à 'Face Oculta da Lua', assinale a afirmação que expressa a verdade científica correta:",
            ["Ela recebe luz solar normal alternando dias e noites, sendo apenas oculta aos olhos dos observadores na Terra.", "É um lado permanentemente escuro e congelado onde a luz do Sol nunca bate.", "Não existe solo rochoso na face oculta sendo apenas um buraco no espaço.", "Foi destruída por meteoritos e desapareceu há milhões de anos.", "Fica permanentemente voltada para o Sol sem jamais experimentar a noite."],
            "A",
            "A face oculta recebe tanta radiação solar quanto a face visível (na Lua Nova, por exemplo, ela está 100% iluminada); ela só é oculta à Terra."
        ),
        (
            "Qual fenômeno oceânico terrestre periódico é provocado diretamente pela atração gravitacional combinada da Lua e do Sol sobre as águas marinhas?",
            ["As marés oceânicas.", "As correntes de vento alísios.", "A evaporação dos rios de água doce.", "As ondas provocadas por barcos a motor.", "O congelamento das praias tropicais."],
            "A",
            "A atração gravitacional diferencial da Lua e do Sol atrai e deforma a massa líquida dos oceanos, produzindo marés altas e baixas a cada 12 horas."
        ),
        (
            "Em quais duas fases da Lua ocorrem as 'Marés de Sizígia' (marés de grande amplitude com preamares recordes e baixamares muito baixas)?",
            ["Na Lua Nova e na Lua Cheia.", "No Quarto Crescente e no Quarto Minguante.", "Apenas durante a Lua Quarto Minguante.", "Exclusivamente no solstício de verão.", "Apenas quando a Lua fica azul."],
            "A",
            "Nas fases Nova e Cheia, o Sol, a Terra e a Lua alinham-se na mesma linha reta, somando construtivamente suas forças gravitacionais sobre as marés."
        ),
        (
            "Como são denominadas as marés de pequena amplitude que ocorrem quando a atração da Lua e a do Sol formam um ângulo de 90 graus entre si?",
            ["Marés de Quadratura (marés mortas).", "Tsunamis tectônicos.", "Ressacas marinhas de inverno.", "Pororocas fluviais.", "Marés de Sizígia."],
            "A",
            "No Quarto Crescente e Minguante, as forças gravitacionais do Sol e da Lua formam ângulo reto (quadratura), cancelando-se parcialmente."
        ),
        (
            "Aproximadamente quantos dias dura a transição contínua entre uma fase principal da Lua e a fase principal seguinte (por exemplo, de Quarto Crescente até Lua Cheia)?",
            ["Cerca de 7,4 dias (aproximadamente uma semana).", "Exatamente 24 horas (um dia).", "Cerca de 29,5 dias.", "Exatamente 15 dias inteiros.", "Cerca de 365 dias."],
            "A",
            "Dividindo o mês sinódico (29,5 dias) pelos quatro quartos orbitais principais, cada fase estende-se por cerca de 7,4 dias."
        ),
        (
            "Durante a fase de Quarto Minguante, em qual período do dia a Lua pode ser vista brilhando nitidamente no céu claro?",
            ["Durante a manhã inteira até por volta do meio-dia.", "Apenas durante a tarde a partir das 16 horas.", "Exclusivamente à meia-noite por dez minutos.", "Apenas antes do Sol nascer às 4 da madrugada.", "Em nenhum momento pois o Quarto Minguante é invisível."],
            "A",
            "A Lua Quarto Minguante nasce à meia-noite, atinge o zênite ao amanhecer e permanece visível no céu da manhã até se pôr a Oeste ao meio-dia."
        ),
        (
            "Qual é o único evento astronômico raro e temporário em que a sombra física da Terra é projetada sobre a superfície da Lua?",
            ["Eclipse Lunar.", "Eclipse Solar.", "Lua Nova normal.", "Equinócio de Outono.", "Solstício de Inverno."],
            "A",
            "A sombra da Terra atinge a Lua apenas durante os eclipses lunares (quando a Lua cruza o cone de umbra da Terra em fase Cheia)."
        ),
        (
            "Em relação à produção de luz pela Lua, assinale a classificação astronômica correta do nosso satélite natural:",
            ["Corpo iluminado (não produz luz própria, apenas reflete a luz solar).", "Estrela de nêutrons de fusão nuclear leve.", "Planeta rochoso incandescente em chamas.", "Cometa de gelo que emite radiação fluorescente.", "Satélite artificial metálico movido a baterias."],
            "A",
            "A Lua é um corpo rochoso opaco sem reações termonucleares que atua como um refletor passivo da radiação solar no vácuo."
        ),
        (
            "Qual o valor aproximado do albedo médio da Lua, ou seja, a porcentagem de luz solar que sua superfície basáltica reflete de volta ao espaço?",
            ["Cerca de 12% (0,12).", "Cerca de 90% (0,90).", "Cem por cento (1,00).", "Cinquenta por cento (0,50).", "Zero por cento (0,00)."],
            "A",
            "O regolito lunar reflete apenas cerca de 12% da radiação solar incidente, absorvendo os 88% restantes como calor."
        ),
        (
            "Na maquete escolar que simula as fases da Lua com uma lâmpada e uma bola de isopor, o que representa a cabeça do estudante que segura a bola?",
            ["O observador situado no planeta Terra.", "O centro de fusão do Sol.", "A órbita dos cometas do sistema solar.", "A constelação do Cruzeiro do Sul.", "Uma nave espacial alienígena em Marte."],
            "A",
            "Na maquete pedagógica, a cabeça do estudante representa a Terra e seus olhos representam a perspectiva do observador terrestre."
        ),
        (
            "Qual fase da Lua intermediária ocorre entre a Lua Nova e o Quarto Crescente, caracterizada por uma finíssima foice prateada visível ao pôr do Sol?",
            ["Lua Crescente Côncava.", "Lua Cheia Plena.", "Lua Gibosa Minguante.", "Lua Azul Sazonal.", "Superlua Vermelha."],
            "A",
            "Nos primeiros dias após o novilúnio, enxerga-se uma sutil foice iluminada no poente, denominada Lua Crescente Côncava."
        ),
        (
            "Como é denominada a fase intermediária que ocorre entre o Quarto Crescente e a Lua Cheia, quando mais da metade do disco visível já está brilhante?",
            ["Lua Gibosa Crescente (ou Convexa).", "Lua Nova Primordial.", "Lua Minguante Côncava.", "Eclipse Solar Anular.", "Lua Negra."],
            "A",
            "A fase em que a porção iluminada supera 50% até atingir a plenitude da Lua Cheia é classificada como Gibosa (ou Convexa) Crescente."
        )
    ]

    intermediarias = [
        (
            "Uma criança do 5º Ano olha pela janela às 8 horas da manhã em um dia ensolarado de aula e fica surpresa ao avistar a Lua brilhando nitidamente no céu azul. O professor de Ciências explica acertadamente que isso é perfeitamente normal na mecânica celeste porque:",
            [
                "A Lua não é um astro exclusivo da noite; nas fases de Quarto Minguante ela nasce à meia-noite e permanece no céu durante toda a manhã até o meio-dia.",
                "A Lua caiu da sua órbita durante a noite e ficou presa na atmosfera sobre a escola.",
                "O Sol parou de brilhar permitindo que a Lua tomasse o lugar do dia por algumas horas.",
                "Ocorreu um erro cósmico que os astrônomos do governo consertarão na próxima semana.",
                "A Lua visível durante o dia é um holograma de satélite projetado por operadoras de celular."
            ],
            "A",
            "Em metade de sua órbita (Nova, Crescente e Minguante), a Lua transita pelo céu durante o dia em horários perfeitamente previsíveis."
        ),
        (
            "Diferencie conceitualmente a duração do 'Mês Sideral' (27,3 dias) e do 'Mês Sinódico' ou Lunação (29,5 dias), explicando a causa astronômica dessa defasagem de cerca de 2,2 dias:",
            [
                "O mês sideral mede a revolução de 360° da Lua em relação às estrelas de fundo; como a Terra avança em sua órbita ao redor do Sol, a Lua precisa viajar 2,2 dias a mais para realinhar a mesma geometria de iluminação com o Sol.",
                "O mês sideral ocorre nos anos bissextos e o mês sinódico ocorre nos anos normais de 365 dias.",
                "A defasagem decorre do fato de a Lua girar mais rápido no inverno do que nos meses de verão.",
                "O mês sinódico é medido com calendários chineses e o mês sideral com calendários europeus.",
                "Não existe diferença de dias, sendo duas palavras idênticas para a mesma medida matemática."
            ],
            "A",
            "O avanço orbital da Terra ao redor do Sol em ~27 dias obriga a Lua a percorrer um arco adicional para restabelecer a mesma fase (Lunação = 29,5 dias)."
        ),
        (
            "Muitas pessoas confundem as fases regulares da Lua com os eclipses lunares, afirmando erroneamente que o Quarto Minguante é a sombra da Terra cortando a Lua. A prova geométrica e observacional que desmente categoricamente essa crença é:",
            [
                "No eclipse lunar a sombra da Terra é escura, curva e dura poucas horas em noite de Lua Cheia; as fases mensais duram semanas e decorrem unicamente do ângulo de visão da face lunar iluminada pelo Sol.",
                "A Terra é feita de vidro transparente que não é capaz de projetar nenhuma sombra no espaço.",
                "A Lua orbita o Sol do lado de fora do Sistema Solar sem nunca se aproximar da órbita da Terra.",
                "Os eclipses só acontecem durante o dia ao meio-dia e as fases da Lua só existem no outono.",
                "A sombra da Terra é quadrada e a Lua tem formato perfeitamente triangular no céu noturno."
            ],
            "A",
            "Eclipses lunares são bloqueios temporários de horas que ocorrem só na Lua Cheia; as fases mensais decorrem da órbita contínua de 29,5 dias."
        ),
        (
            "Em relação ao formato visual aparente da Lua em Quarto Crescente observada no céu noturno, existe uma curiosa inversão geométrica entre os hemisférios terrestres. No Hemisfério Sul a Lua Quarto Crescente parece uma letra 'C', enquanto no Hemisfério Norte ela se parece com a letra 'D'. A razão astronômica para essa diferença é:",
            [
                "Os observadores nos hemisférios Norte e Sul encontram-se em posições 'de cabeça para baixo' reciprocamente sobre o globo esférico, observando o mesmo disco lunar sob perspectivas espaciais invertidas.",
                "A Lua sofre uma torção física e deforma-se ao cruzar a Linha do Equador terrestre.",
                "O governo de cada país pinta a Lua com luzes coloridas diferentes para os cidadãos.",
                "No hemisfério norte a luz solar viaja em marcha a ré devido ao magnetismo do Ártico.",
                "A Lua gira em sentido horário no norte e no sentido anti-horário quando vista do sul."
            ],
            "A",
            "Como os observadores dos dois hemisférios estão orientados em direções opostas na Terra esférica, enxergam a mesma fase lunar sob perspectiva invertida."
        ),
        (
            "Ao planejar uma pescaria ou passeio náutico na praia, um pescador experiente consulta a tábua de marés e nota que na data de Lua Nova a maré alta subirá muito mais que o normal, e a maré baixa recuará extraordinariamente. A explicação física para essa maré de grande amplitude (Sizígia) é:",
            [
                "Na Lua Nova, os vetores de atração gravitacional da Lua e do Sol somam-se na mesma direção e sentido linear em relação aos oceanos terrestres, gerando preamares máximas.",
                "A Lua Nova atira meteoritos de gelo sobre a água do mar aumentando o volume líquido das praias.",
                "A escuridão da noite de Lua Nova esfria os oceanos fazendo a água ferver e transbordar na areia.",
                "Na Lua Nova os ventos da atmosfera param completamente permitindo que a água flutue sem gravidade.",
                "O Sol engole a Lua temporariamente dobrando a força nuclear de empuxo sobre as algas marinhas."
            ],
            "A",
            "O alinhamento Sol-Lua-Terra na Lua Nova soma os gradientes de maré lunar e solar, produzindo marés de sizígia com máxima amplitude."
        ),
        (
            "Por que os calendários lunares tradicionais (como o calendário islâmico Hejira, composto por 12 lunações de 29 ou 30 dias totalizando 354 dias por ano) sofrem uma defasagem contínua de cerca de 11 dias a cada ano em relação ao calendário solar gregoriano (365 dias)?",
            [
                "Porque doze ciclos sinódicos lunares totalizam cerca de 354 dias ($12 \times 29{,}53$), acumulando uma diferença de 11 dias em relação ao ano solar de 365,25 dias, fazendo os meses lunares migrarem pelas estações.",
                "Porque a Lua para de orbitar durante onze dias a cada virada de ano civil para descansar.",
                "Porque os astrônomos do passado erraram a conta e esqueceram de adicionar onze semanas aos relógios.",
                "Porque o calendário lunar foi construído para ser utilizado no planeta Marte e não na Terra.",
                "Porque o Sol brilha onze dias a mais no verão para compensar o frio da noite de inverno."
            ],
            "A",
            "O ano lunar de 12 meses sinódicos ($12 \times 29{,}53 = 354{,}36 \text{ dias}$) é 11 dias menor que o ano solar ($365{,}25 \text{ dias}$), defasando as estações."
        ),
        (
            "Em relação ao fenômeno astronômico conhecido popularmente como 'Superlua', assinale a explicação física correta:",
            [
                "Ocorre quando a fase de Lua Cheia coincide com a passagem da Lua pelo ponto de sua órbita elíptica mais próximo da Terra (o Perigeu), aparentando ser ligeiramente maior e mais brilhante no céu.",
                "Ocorre quando a Lua se transforma em uma estrela supergigante acendendo reações nucleares de hidrogênio.",
                "Ocorre quando dois satélites naturais colidem e fundem-se no céu formando uma lua com o dobro do peso.",
                "É uma ilusão gerada por lentes de telescópios espaciais sem qualquer base na mecânica orbital real.",
                "Ocorre quando a Lua Cheia passa dentro do cone de magma em erupção de um vulcão submarino."
            ],
            "A",
            "A órbita lunar é elíptica; no perigeu ($\approx 363.000 \text{ km}$), a Lua Cheia surge até 14% maior em diâmetro angular e 30% mais brilhante que no apogeu."
        ),
        (
            "Durante a fase de Lua Nova, se um astronauta estivesse de pé sobre a Face Visível da Lua olhando em direção ao planeta Terra no céu escuro, qual imagem magnífica ele contemplaria?",
            [
                "Ele veria uma espetacular 'Terra Cheia', com o disco do nosso planeta 100% iluminado pelo Sol, brilhando quatro vezes maior e cinquenta vezes mais brilhante que a Lua Cheia vista da Terra.",
                "Ele veria a Terra completamente preta e invisível porque o planeta Terra não reflete a luz solar.",
                "Ele veria a Terra pegando fogo com chamas vermelhas que iluminam o solo de crateras lunares.",
                "Ele não conseguiria ver a Terra porque a gravidade lunar bloqueia a visão de qualquer outro planeta.",
                "Ele veria o Sol orbitando ao redor de suas botas de astronauta em círculos perfeitamente fechados."
            ],
            "A",
            "As fases da Terra vistas da Lua são rigorosamente complementares: na Lua Nova terrestre, a face da Terra voltada para a Lua está 100% iluminada (Terra Cheia)."
        ),
        (
            "Em noites de Lua Crescente inicial (fina foice), é possível observar com clareza a parte escura restante do disco lunar brilhando com uma suave luminosidade acinzentada fosca. Esse fenômeno poético e astronômico denomina-se 'Luz Cinzenta' (ou Brilho da Terra na Lua). Sua causa física é:",
            [
                "A luz solar refletida pelos oceanos, nuvens e continentes brilhantes da Terra que atinge a face noturna da Lua e reflete-se de volta aos nossos olhos.",
                "A radioatividade natural das pedras de basalto das crateras que brilham no escuro como fósforo.",
                "O reflexo das luzes artificiais das cidades de São Paulo e Nova York que iluminam a Lua no espaço.",
                "O calor das fogueiras de acampamentos indígenas no interior da floresta amazônica refletido no céu.",
                "Uma camada de gelo transparente que envolve a Lua emitindo radiação térmica visível à noite."
            ],
            "A",
            "A 'Luz Cinzenta' é o 'Earthshine': a Terra atua como um gigantesco refletor de luz solar que ilumina a noite lunar, permitindo enxergar o relevo sombreado."
        ),
        (
            "Por que os eclipses solares e lunares não acontecem todos os meses nas fases de Lua Nova e Lua Cheia, respectivamente?",
            [
                "Porque o plano da órbita da Lua ao redor da Terra é inclinado em cerca de 5 graus em relação ao plano da órbita da Terra ao redor do Sol (Eclíptica), fazendo a sombra passar por cima ou por baixo na maioria dos meses.",
                "Porque o Sol se apaga nos meses pares impedindo que a sombra da Terra seja projetada no vácuo.",
                "Porque a Terra e a Lua possuem cargas magnéticas iguais que se repelem impedindo o alinhamento reto.",
                "Porque a legislação espacial internacional proíbe eclipses fora das férias escolares de julho.",
                "Porque os eclipses exigem que a Lua pare de girar durante quarenta e oito horas seguidas."
            ],
            "A",
            "A inclinação de ~5° da órbita lunar faz com que na maioria das Luas Novas e Cheias o satélite passe acima ou abaixo do plano da Eclíptica, sem eclipse."
        ),
        (
            "Em relação ao conceito de 'Mares Lunares' visíveis a olho nu como manchas escuras na superfície da face visível da Lua (como o Mar da Tranquilidade onde pousou a Apollo 11 em 1969), qual é a sua verdadeira constituição geológica?",
            [
                "São imensas planícies de basalto vulcânico escuro solidificado originadas pelo derramamento de lava antiga em bacias de impacto de grandes meteoritos há bilhões de anos.",
                "São oceanos profundos de água salgada líquida habitados por peixes e algas extraterrestres.",
                "São depósitos de petróleo líquido refinado que brotou das profundezas do manto lunar.",
                "São florestas fósseis de árvores gigantescas que morreram quando a atmosfera da Lua evaporou.",
                "São manchas de poeira de carvão queimado ejetadas pelas turbinas das naves espaciais da Nasa."
            ],
            "A",
            "Os 'mares' lunares não contêm água: são vastos derrames de magma basáltico rico em ferro que preencheram crateras primitivas, exibindo menor albedo."
        ),
        (
            "Como a ausência de uma atmosfera substancial na Lua afeta as condições térmicas e meteorológicas de sua superfície ao longo do dia e da noite lunares?",
            [
                "Provoca variações térmicas brutais, com temperaturas que saltam de mais de 120°C sob sol a pino para menos de -130°C na longa noite lunar de 14 dias, na ausência de ventos, chuva ou erosão atmosférica.",
                "Mantém a temperatura da Lua em rigorosos zero graus Celsius o ano inteiro sem calor nem frio.",
                "Gera furacões e tempestades de neve perpétuas que cobrem as crateras com gelo de água doce.",
                "Faz com que o ar da Lua pegue fogo espontaneamente sempre que o Sol desponta no horizonte.",
                "Permite que os astronautas caminhem na Lua sem trajes pressurizados ou tanques de oxigênio."
            ],
            "A",
            "Sem o efeito estufa de uma atmosfera e sem convecção gasosa, o solo lunar atinge extremos de +120°C no dia lunar e -130°C na noite lunar."
        ),
        (
            "Em uma noite límpida de observação com telescópio amador na escola, o professor aponta o instrumento para o 'Terminador Lunar'. O que é o terminador na Lua e por que ele é a melhor região para observar crateras e montanhas com riqueza de detalhes?",
            [
                "É a linha divisória entre a metade iluminada pelo Sol e a metade escura sombreada, onde a luz solar rasante projeta sombras longas que realçam o relevo topográfico tridimensional das crateras.",
                "É a cratera central onde os astronautas da missão Apollo instalaram uma antena de laser para a Terra.",
                "É a borda física do disco lunar onde a gravidade da Terra termina e começa o vácuo interestelar.",
                "É um canhão vulcânico que expele poeira lunar todas as madrugadas de Quarto Crescente.",
                "É a região onde a Lua se conecta com a Terra através de fios magnéticos invisíveis."
            ],
            "A",
            "O terminador é a fronteira claro-escuro; a iluminação oblíqua e rasante projeta sombras acentuadas que revelam a profundidade e escarpas das crateras."
        ),
        (
            "O que é o fenômeno astronômico conhecido como 'Libracão Lunar', que permite aos observadores na Terra enxergar acumulativamente cerca de 59% (e não apenas 50%) de toda a superfície da Lua ao longo do tempo?",
            [
                "Pequenas oscilações e balanceios aparentes na orientação da Lua decorrentes de sua órbita elíptica excêntrica e da inclinação de seu eixo, que deixam espiar pequenas fatias além das bordas.",
                "A rotação da Lua que dá uma volta completa a cada dez anos revelando a face oculta inteira.",
                "A colisão periódica de asteroides que faz a Lua tombar noventa graus para os lados no céu.",
                "Um terremoto contínuo no manto lunar que faz o satélite tremer como uma gelatina no vácuo.",
                "Uma ilusão de óptica provocada pela refração da luz nas gotas de orvalho dos telescópios."
            ],
            "A",
            "A libração óptica (em longitude e latitude) decorre da velocidade orbital variável em órbita elíptica versus rotação constante, expondo 59% do relevo total."
        ),
        (
            "Qual é a relação empírica e científica correta entre as fases da Lua e o crescimento de plantas e colheitas agrícolas segundo a botânica e a agronomia moderna?",
            [
                "Embora a tradição popular associe fases lunares a plantios, estudos agronômicos controlados demonstram que a germinação e o vigor vegetal dependem de água, nutrientes no solo, temperatura e fotoperíodo solar diário, com efeitos lunares desprezíveis em lavouras comerciais.",
                "A seiva de todas as plantas sobe para as folhas na Lua Cheia por causa de forças gravitacionais que superam as raízes.",
                "O plantio de qualquer semente na Lua Minguante provoca o apodrecimento instantâneo dos frutos.",
                "A Lua Cheia emite raios laser ultravioleta que substituem a necessidade de irrigar as plantações com água.",
                "As plantas realizam fotossíntese exclusivamente sob a luz prateada da Lua durante a madrugada."
            ],
            "A",
            "A fisiologia vegetal comprova que a água, fertilidade do solo e radiação solar regem o metabolismo; a atração lunar sobre a seiva vegetal microscópica é desprezível."
        ),
        (
            "Em relação à conservação do momento angular e à evolução do sistema Terra-Lua, qual é o impacto recíproco gerado pelo atrito das marés sobre a rotação da Terra e sobre a distância orbital da Lua?",
            [
                "A rotação da Terra sofre uma frenagem secular contínua estendendo a duração do dia em frações de milissegundo, enquanto a Lua ganha momento angular e afasta-se da Terra cerca de 3,8 cm por ano.",
                "A Terra acelera sua rotação para completar o dia em 10 horas e a Lua aproxima-se 10 metros por ano.",
                "O sistema Terra-Lua não sofre nenhuma alteração permanecendo congelado desde o Big Bang.",
                "A água dos oceanos é ejetada para o espaço caindo nas crateras da Lua como chuva líquida.",
                "A gravidade da Lua desliga os vulcões da Terra e congela o núcleo de ferro do nosso planeta."
            ],
            "A",
            "O torque de maré dissipa energia e transfere momento angular da rotação da Terra para a órbita lunar, afastando o satélite a uma taxa medida de 3,8 cm/ano."
        ),
        (
            "Durante uma atividade prática de campo, estudantes registram o horário do nascer da Lua ao longo de cinco dias consecutivos. Eles constatam que a cada dia consecutivo a Lua nasce aproximadamente 50 minutos mais tarde no horizonte. A causa dessa defasagem diária de cerca de 50 minutos é:",
            [
                "Enquanto a Terra roda em 24 horas, a Lua avançou cerca de 13 graus em sua órbita ao redor da Terra; a Terra precisa girar 50 minutos a mais para colocar o observador alinhado com a Lua novamente.",
                "A Lua para de andar no céu durante o dia para esperar o Sol se pôr no horizonte Oeste.",
                "A atmosfera terrestre incha cinquenta minutos a cada madrugada empurrando a luz da Lua para trás.",
                "O relógio dos estudantes atrasa cinquenta minutos todas as noites devido ao frio do sereno.",
                "Os satélites de telecomunicações bloqueiam a visão da Lua por cinquenta minutos em cada cidade."
            ],
            "A",
            r"A Lua move-se para o Leste em sua órbita a cerca de $13^\circ/\text{dia}$; a rotação da Terra ($15^\circ/\text{h} = 1^\circ/\text{4 min}$) leva $\approx 50$ minutos extras para reencontrá-la."
        ),
        (
            "Em relação ao termo popular 'Lua Azul', qual é o seu significado astronômico contemporâneo mais consagrado na mídia e divulgação científica?",
            [
                "A ocorrência de uma segunda Lua Cheia dentro de um mesmo mês civil do calendário solar.",
                "O momento em que a Lua é coberta por cristais de safira pura brilhando na cor azul.",
                "Uma noite em que a atmosfera da Terra congela mudando o reflexo da Lua para anil.",
                "A fase da Lua em que a temperatura do satélite despenca para zero absoluto.",
                "Um fenômeno mágico que ocorre a cada mil anos transformando a Lua em um oceano."
            ],
            "A",
            "A definição popular moderna de 'Lua Azul' é a ocorrência de duas luas cheias em um mesmo mês civil (possível porque a luação é de 29,5 dias e o mês tem 30 ou 31 dias)."
        ),
        (
            "Como os povos originários brasileiros utilizavam o ciclo das fases da Lua em suas atividades cotidianas tradicionais de subsistência?",
            [
                "Utilizavam a luminosidade natural das noites de Lua Cheia para caçadas noturnas e deslocamentos pelos rios, e sincronizavam rituais comunitários e coletas de frutos pelos ciclos de luação.",
                "Proibiam as crianças de olhar para a Lua para evitar que a pele ficasse prateada.",
                "Acreditavam que a Lua era uma nave espacial pilotada por astrônomos incas.",
                "Usavam a Lua para prever o resultado de jogos de futebol na televisão das aldeias.",
                "Não observavam a Lua porque dormiam às 18h e só acordavam após o meio-dia solar."
            ],
            "A",
            "A claridade da Lua Cheia facilitava a navegação fluvial e caça de animais noturnos; o ciclo sinódico estruturava o calendário social indígena."
        ),
        (
            "Se a órbita da Lua ao redor da Terra fosse perfeitamente circular e estivesse exatamente no mesmo plano da órbita da Terra ao redor do Sol (inclinação zero grau), o que aconteceria infalivelmente todos os meses?",
            [
                "Haveria um Eclipse Solar total a cada Lua Nova e um Eclipse Lunar total a cada Lua Cheia sem exceção.",
                "A Lua deixaria de ter fases mantendo-se como Lua Cheia fixa para sempre no céu.",
                "O Sol pararia de nascer no leste e o dia passaria a durar 48 horas ininterruptas.",
                "A Terra perderia todos os oceanos atraídos pela gravidade permanente da Lua.",
                "As quatro estações do ano desapareceriam transformando o planeta em uma geleira."
            ],
            "A",
            "Sem a inclinação de 5°, o alinhamento reto seria perfeito a cada novilúnio e plenilúnio, deflagrando dois eclipses a cada ciclo de 29,5 dias."
        )
    ]

    dificeis = [
        (
            r"A geometria do ângulo de fase lunar ($\Phi$, o ângulo Sol-Lua-Terra medido no vértice da Lua) e a elongação angular ($\psi$, o ângulo Sol-Terra-Lua medido no observador terrestre) determinam a fração iluminada visível do disco lunar ($k$, onde $k = 0$ na Lua Nova e $k = 1$ na Lua Cheia). Pela ótica geométrica da projeção de uma esfera tridimensional iluminada em um plano bidimensional perpendicular à linha de visada, a fração iluminada é expressa rigorosamente por: $k = \frac{1 + \cos(\Phi)}{2}$. Como a distância Terra-Sol ($1 \text{ UA} \approx 149{,}6 \times 10^6 \text{ km}$) é cerca de 390 vezes maior que a distância Terra-Lua ($d_{\text{TL}} \approx 384.400 \text{ km}$), a aproximação de raios solares paralelos impõe que $\Phi \approx 180^\circ - \psi$, resultando em $k \approx \frac{1 - \cos(\psi)}{2}$. Calcule analiticamente a fração iluminada do disco lunar para: 1) a Lua Nova ($\psi = 0^\circ$); 2) o Quarto Crescente ($\psi = 90^\circ$); 3) a Lua Cheia ($\psi = 180^\circ$); e 4) uma fase intermediária em que a elongação é $\psi = 60^\circ$ (Lua Crescente Côncava).",
            [
                r"Na Lua Nova ($\psi = 0^\circ$), $k = \frac{1 - \cos 0^\circ}{2} = 0$ (disco 0% visível); no Quarto Crescente ($\psi = 90^\circ$), $k = \frac{1 - 0}{2} = 0{,}50$ (exatamente 50% iluminado); na Lua Cheia ($\psi = 180^\circ$), $k = \frac{1 - (-1)}{2} = 1{,}00$ (disco 100% iluminado); e para $\psi = 60^\circ$, $k = \frac{1 - 0{,}5}{2} = 0{,}25$ (exatamente 25% do disco aparente iluminado).",
                "A fração iluminada é sempre de 50% em qualquer elongação angular de acordo com a lei de Kepler.",
                "Na Lua Cheia a fração é zero porque a Terra bloqueia toda a luz do Sol nos fins de semana.",
                "Para 60 graus a fração iluminada é de 99% configurando uma Superlua Gigante no zênite.",
                "A fórmula geométrica de projeção esférica foi anulada pela teoria quântica da luz de Einstein."
            ],
            "A",
            r"Geometria esférica da iluminação e projeção ortogonal: O Sol ilumina exatamente um hemisfério da Lua delimitado pelo grande círculo terminador perpendicular ao vetor Sol-Lua. O observador na Terra enxerga outro hemisfério delimitado pelo plano perpendicular à linha de visada Terra-Lua. A interseção dessas duas calotas esféricas projetadas ortogonalmente no plano do céu forma um fuso iluminado limitado por um semicírculo de raio $R$ (o limbo lunar) e por uma semi-elipse de semieixo menor $R \cos(\Phi)$ (a linha do terminador). A área aparente projetada da região iluminada é dada por $A = \frac{\pi R^2}{2} + \frac{\pi R^2 \cos(\Phi)}{2} = \pi R^2 \left( \frac{1 + \cos\Phi}{2} \right)$. Dividindo pela área total do disco ($\pi R^2$), obtém-se a fração de iluminação: $k = \frac{1 + \cos\Phi}{2}$.",
            r"Resolução quantitativa para os quatro ângulos de elongação: Adotando a aproximação heliocêntrica de raios paralelos ($\Phi \approx 180^\circ - \psi \implies \cos\Phi = -\cos\psi$), a equação reduz-se à forma expressa na elongação: $k = \frac{1 - \cos\psi}{2}$. 1) Para a Lua Nova ($\psi = 0^\circ$): $\cos(0^\circ) = 1 \implies k = \frac{1 - 1}{2} = 0{,}00$ (disco totalmente escuro a olho nu). 2) Para o Quarto Crescente ($\psi = 90^\circ$): $\cos(90^\circ) = 0 \implies k = \frac{1 - 0}{2} = 0{,}50$ (exatamente 50% da área do disco aparente brilha no céu). 3) Para a Lua Cheia ($\psi = 180^\circ$): $\cos(180^\circ) = -1 \implies k = \frac{1 - (-1)}{2} = \frac{2}{2} = 1{,}00$ (plenitude total com 100% da área visível iluminada). 4) Para a fase Crescente Côncava em $\psi = 60^\circ$: $\cos(60^\circ) = 0{,}50 \implies k = \frac{1 - 0{,}50}{2} = \frac{0{,}50}{2} = 0{,}25$ (exatamente um quarto ou 25% da área do disco lunar emite luz aos nossos olhos), demonstrando a perfeita elegância analítica da trigonometria esférica na modelagem das fases lunares."
        ),
        (
            r"A relação matemática fundamental entre a frequência angular orbital média da Lua em torno da Terra ($\omega_{\text{Lua}} = \frac{2\pi}{T_{\text{sid}}}$) e a frequência angular orbital média da Terra em torno do Sol ($\omega_{\text{Terra}} = \frac{2\pi}{T_{\text{ano}}}$) dita a duração rigorosa do Mês Sinódico ($T_{\text{sin}}$). Pelo conceito de velocidade angular relativa, a frequência do ciclo de fases é a diferença entre as velocidades angulares: $\omega_{\text{sin}} = \omega_{\text{Lua}} - \omega_{\text{Terra}} \implies \frac{1}{T_{\text{sin}}} = \frac{1}{T_{\text{sid}}} - \frac{1}{T_{\text{ano}}}$. Sabendo que o Mês Sideral tem $T_{\text{sid}} \approx 27{,}32166 \text{ dias}$ e o Ano Tropical da Terra tem $T_{\text{ano}} \approx 365{,}2422 \text{ dias}$, deduza analiticamente o valor exato do Mês Sinódico ($T_{\text{sin}}$, em dias, horas e minutos) e interprete por que essa sincronização cinemática impõe uma lunação de aproximadamente 29,5 dias.",
            [
                r"Aplicando a equação harmônica: $\frac{1}{T_{\text{sin}}} = \frac{1}{27{,}32166} - \frac{1}{365{,}2422} \approx 0{,}036601 - 0{,}002738 = 0{,}033863 \text{ dias}^{-1}$; invertendo o valor obtém-se $T_{\text{sin}} = \frac{1}{0{,}033863} \approx 29{,}53059 \text{ dias} \approx 29 \text{ dias, } 12 \text{ horas, } 44 \text{ minutos e } 3 \text{ segundos}$, demonstrando com precisão absoluta os 2,2 dias suplementares exigidos para vencer o avanço orbital da Terra ao redor do Sol.",
                "O mês sinódico calculado é de 365 dias porque a Lua e a Terra orbitam na mesma velocidade da luz.",
                "A equação resulta em zero dias provando que as fases da Lua não se repetem no calendário.",
                "O cálculo resulta em dez dias porque a velocidade angular da Terra é nula segundo Aristóteles.",
                "A relação de velocidades angulares é uma fórmula empírica medieval sem rigor astrofísico."
            ],
            "A",
            r"Dedução da equação de batimento das frequências orbitais: Imagine a linha imaginária que conecta o centro do Sol ao centro da Terra. Para um observador posicionado no centro da Terra, essa linha de referência Sol-Terra gira no espaço inercial com velocidade angular $\omega_{\text{Terra}} = 2\pi / T_{\text{ano}}$. Simultaneamente, a Lua orbita a Terra com velocidade angular mais rápida no mesmo sentido progradual (anti-horário visto do polo norte): $\omega_{\text{Lua}} = 2\pi / T_{\text{sid}}$. Uma fase lunar (como a Lua Nova) define-se como o instante em que a Lua cruza essa linha móvel Sol-Terra. O tempo entre dois cruzamentos consecutivos é o período sinódico ($T_{\text{sin}}$). A velocidade angular com que a Lua 'alcança e ultrapassa' a linha Sol-Terra é a velocidade angular relativa: $\omega_{\text{rel}} = \omega_{\text{sin}} = \omega_{\text{Lua}} - \omega_{\text{Terra}}$. Substituindo as definições de frequência angular ($\omega = 2\pi / T$): $\frac{2\pi}{T_{\text{sin}}} = \frac{2\pi}{T_{\text{sid}}} - \frac{2\pi}{T_{\text{ano}}} \implies \frac{1}{T_{\text{sin}}} = \frac{1}{T_{\text{sid}}} - \frac{1}{T_{\text{ano}}}$.",
            r"Cálculo numérico fracionário e conversão de unidades: Substituindo os valores geodésicos aceitos: $T_{\text{sid}} = 27{,}321661 \text{ dias}$ e $T_{\text{ano}} = 365{,}242190 \text{ dias}$. Calculando as frequências diárias: $\frac{1}{T_{\text{sid}}} \approx 0{,}0366010 \text{ rev/dia}$ e $\frac{1}{T_{\text{ano}}} \approx 0{,}0027379 \text{ rev/dia}$. Subtraindo as taxas: $\frac{1}{T_{\text{sin}}} = 0{,}0366010 - 0{,}0027379 = 0{,}0338631 \text{ rev/dia}$. Invertendo a fração: $T_{\text{sin}} = \frac{1}{0{,}0338631} \approx 29{,}530588 \text{ dias}$. Convertendo a fração decimal para unidades de relógio: 1) Parte inteira: $29 \text{ dias}$; 2) Fração de dia restante: $0{,}530588 \times 24 \text{ horas} \approx 12{,}7341 \text{ horas} \implies 12 \text{ horas}$; 3) Fração de hora restante: $0{,}7341 \times 60 \text{ minutos} \approx 44{,}05 \text{ minutos} \implies 44 \text{ minutos}$; 4) Fração de minuto restante: $0{,}05 \times 60 \text{ segundos} \approx 3 \text{ segundos}$. O resultado final rigoroso é: $T_{\text{sin}} = 29 \text{ dias, } 12 \text{ horas, } 44 \text{ minutos e } 3 \text{ segundos}$ ($29{,}53 \text{ dias}$). Essa dedução matemática pura confirma a mecânica celeste newtoniana e fundamenta a razão pela qual nossos meses civis possuem 30 ou 31 dias."
        ),
        (
            r"A teoria das Marés de Equilíbrio newtoniana formula a aceleração de maré diferencial gerada por um corpo perturbador de massa $M$ situado a uma distância $d$ do centro de uma esfera planetária de raio $R$ através da derivada espacial da força gravitacional: $a_{\text{maré}} \approx \frac{2 G M R}{d^3}$. Embora o Sol possua uma massa incomparavelmente colossal ($M_{\text{Sol}} \approx 333.000 \text{ massas terrestres}$) comparada à modesta massa da Lua ($M_{\text{Lua}} \approx 0{,}0123 \text{ massas terrestres}$), a Lua exerce uma força geradora de marés sobre os oceanos da Terra mais de duas vezes superior à do Sol ($a_{\text{maré, Lua}} \approx 2{,}18 \cdot a_{\text{maré, Sol}}$). Deduza analiticamente a razão entre a aceleração de maré lunar e solar ($\frac{a_{\text{Lua}}}{a_{\text{Sol}}}$) utilizando as razões de massa e de distância ($d_{\text{Sol}} \approx 389 \cdot d_{\text{Lua}}$) e explique a sensibilidade extrema da força de maré ao cubo da distância ($1/d^3$).",
            [
                r"Aplicando a equação diferencial: $\frac{a_{\text{Lua}}}{a_{\text{Sol}}} = \left(\frac{M_{\text{Lua}}}{M_{\text{Sol}}}\right) \cdot \left(\frac{d_{\text{Sol}}}{d_{\text{Lua}}}\right)^3 \approx \left(\frac{1}{27.000.000}\right) \cdot (389)^3 \approx \frac{58.850.000}{27.000.000} \approx 2{,}18$; como a força de maré mede o gradiente da gravidade ao longo do diâmetro terrestre, ela decai com o cubo da distância ($1/d^3$), fazendo com que a imensa proximidade da Lua compense e supere a colossal massa distante do Sol.",
                "A razão é igual a 100 vezes a favor do Sol porque o Sol queima a água dos oceanos com calor atômico.",
                "A aceleração de maré da Lua é zero porque a gravidade da Lua só atua nas pedras das montanhas.",
                "O gradiente de maré decai linearmente com a distância de acordo com a primeira lei de Newton.",
                "A força de maré depende exclusivamente do vento dos tufões e não guarda relação com a distância dos astros."
            ],
            "A",
            r"Dedução da aceleração diferencial de maré pelo gradiente gravitacional: A força de maré não mede a atração gravitacional total que atrai a Terra como um todo ($F \propto 1/d^2$), mas sim a *diferença de atração* entre a superfície mais próxima do astro perturbador e o centro de massa sólido da Terra. A aceleração gravitacional no centro da Terra é $g_0 = G M / d^2$. No ponto sublunar (superfície a uma distância $d - R$): $g_1 = G M / (d - R)^2 = \frac{GM}{d^2} (1 - R/d)^{-2}$. Como o raio da Terra é muito menor que a distância cósmica ($R/d \ll 1$), expandindo em série de Taylor de primeira ordem: $(1 - R/d)^{-2} \approx 1 + 2R/d$. A aceleração diferencial de maré líquida que deforma os oceanos é: $a_{\text{maré}} = g_1 - g_0 = \frac{GM}{d^2} (1 + 2R/d) - \frac{GM}{d^2} = \frac{2 G M R}{d^3}$. Essa dependência com o inverso do cubo da distância ($1/d^3$) é o elemento físico decisivo.",
            r"Comparação quantitativa entre a força de maré da Lua e do Sol: Escrevendo a razão analítica entre os efeitos lunar e solar: $\frac{a_{\text{maré, Lua}}}{a_{\text{maré, Sol}}} = \frac{2 G M_{\text{Lua}} R / d_{\text{Lua}}^3}{2 G M_{\text{Sol}} R / d_{\text{Sol}}^3} = \left(\frac{M_{\text{Lua}}}{M_{\text{Sol}}}\right) \cdot \left(\frac{d_{\text{Sol}}}{d_{\text{Lua}}}\right)^3$. Inserindo as constantes astronômicas da mecânica celeste: A razão de massas é $\frac{M_{\text{Lua}}}{M_{\text{Sol}}} = \frac{7{,}348 \times 10^{22} \text{ kg}}{1{,}989 \times 10^{30} \text{ kg}} \approx 3{,}694 \times 10^{-8} \approx \frac{1}{27.068.000}$. A razão de distâncias orbitais é $\frac{d_{\text{Sol}}}{d_{\text{Lua}}} = \frac{149{,}6 \times 10^6 \text{ km}}{384.400 \text{ km}} \approx 389{,}18$. Elevando essa razão de distâncias ao cubo: $(389{,}18)^3 \approx 58.946.000$. Multiplicando os dois termos: $\frac{a_{\text{maré, Lua}}}{a_{\text{maré, Sol}}} \approx (3{,}694 \times 10^{-8}) \times (5{,}895 \times 10^7) \approx 2{,}178 \approx 2{,}18$. O efeito de maré gerado pela Lua é aproximadamente 2,18 vezes mais potente (cerca de 69% do total) que o efeito gerado pelo Sol (cerca de 31% do total). Embora a atração gravitacional direta de Newton do Sol sobre a Terra seja cerca de 178 vezes maior que a da Lua ($F \propto 1/d^2$), na força de maré o fator de distância ao cubo ($389^3 \approx 59 \text{ milhões}$) supera com folga o fator de massa de 27 milhões, coroando a Lua como a rainha soberana das marés oceânicas da Terra."
        ),
        (
            r"O acoplamento de maré que mantém a rotação da Lua síncrona com sua revolução em torno da Terra é um dos processos mais inexoráveis da evolução dinâmica de satélites no Sistema Solar. Quando a Lua formou-se há cerca de 4,5 bilhões de anos pelo impacto gigante de Theia, ela girava muito mais depressa (período de rotação de poucas horas) e orbitava muito mais perto da Terra ($\sim 25.000 \text{ km}$). A Terra primitiva exercia forças diferenciais de maré monumentais sobre a rocha lunar em deformação viscoelástica, induzindo um torque dissipativo de frenagem rotacional: $\frac{d\omega_{\text{Lua}}}{dt} \approx -k_2 \frac{G M_{\text{Terra}}^2 R_{\text{Lua}}^3}{C_{\text{Lua}} d^6 Q}$, onde $k_2$ é o número de Love da Lua, $C_{\text{Lua}}$ é o momento de inércia e $Q$ é o fator de dissipação de maré de qualidade. Como essa dependência avassaladora com a sexta potência do inverso da distância ($1/d^6$) freou a rotação da Lua até o travamento síncrono definitivo em uma escala de tempo geológico extremamente rápida (poucos milhões de anos)?",
            [
                r"Porque a taxa de torque de frenagem de maré é proporcional ao inverso da sexta potência da distância ($1/d^6$); como a Lua primordial orbitava a apenas cerca de 25.000 km da Terra (mais de 15 vezes mais perto que hoje), o torque de frenagem era centenas de milhares de vezes mais violento ($15^6 \approx 11{,}4 \times 10^6$), dissipando a energia cinética de rotação em calor interno rapidamente e travando a Lua em rotação síncrona perpétua.",
                "A rotação foi freada porque a Lua colidiu com uma nuvem de gelo que congelou o seu eixo polar.",
                "A dependência com a sexta potência é um erro de cálculo que viola a primeira lei da termodinâmica.",
                "A sincronia ocorreu porque os astronautas da Apollo instalaram ímãs de neodímio na face oculta.",
                "O travamento de maré não existe sendo comprovado que a face oculta da Lua gira a cada 24 horas."
            ],
            "A",
            r"Física do torque de maré sobre um corpo deformável: Quando a Lua primitiva girava com velocidade angular $\omega_{\text{Lua}}$ superior à sua frequência orbital média $n = \sqrt{GM/d^3}$, a atração gravitacional da Terra deformava a crosta e manto lunares em um esferoide prolato (bulbo de maré sólida com altura de centenas de metros). Devido à histerese mecânica e ao atrito viscoso na rocha quente lunar, o bulbo de maré não respondia instantaneamente, sofrendo um atraso de fase temporal $\Delta t$. Esse atraso angular $\delta = (\omega - n)\Delta t$ desalinhava o eixo do bojo de maré lunar em relação ao vetor Terra-Lua. A atração gravitacional exercida pela massa da Terra sobre o bulbo saliente dianteiro exercia um torque restaurador de frenagem retardador: $\tau_{\text{frenagem}} = \vec{r} \times \vec{F}_g < 0$.",
            r"A escala de tempo de dessensibilização com dependência $1/d^6$: A amplitude do bulbo de maré da Terra na Lua escala com $1/d^3$ (gradiente gravitacional). A atração diferencial exercida pela Terra sobre esse bulbo para gerar torque escala com outro fator de $1/d^3$. Consequentemente, o torque líquido de frenagem rotacional decai com o produto dos dois gradientes: $\tau \propto \frac{1}{d^3} \cdot \frac{1}{d^3} = \frac{1}{d^6}$. A equação diferencial que rege a desaceleração da velocidade angular lunar expressa a escala de tempo de travamento síncrono (*tidal locking timescale*): $\tau_{\text{sync}} \approx \frac{C_{\text{Lua}} \omega_0}{\tau_{\text{frenagem}}} \propto \frac{Q}{k_2} \cdot \frac{\omega_0 d^6}{G M_{\text{Terra}}^2 R_{\text{Lua}}^3}$. Na distância atual de $384.400 \text{ km}$, o tempo necessário para travar um corpo seria de centenas de bilhões de anos. Contudo, nas primeiras centenas de milhares de anos após a coalescência no disco pós-impacto, a Lua encontrava-se a uma distância inicial de apenas $d_0 \approx 25.000 \text{ a } 30.000 \text{ km}$ (cerca de 15 vezes mais próxima que a órbita contemporânea). Como $15^6 \approx 11.390.625$, o torque de frenagem era mais de onze milhões de vezes mais implacável. A energia cinética de rotação excedente da Lua foi convertida em calor friccional dissipado no manto interno em uma escala temporal fulminante de apenas cerca de 10 a 100 milhões de anos. Uma vez igualada a rotação à revolução ($\omega = n$), o ângulo de atraso zerou-se ($\delta = 0$), o torque cessou e o estado de equilíbrio rotacional síncrono travou-se para todo o sempre, congelando a face visível em direção ao nosso planeta."
        ),
        (
            r"O ciclo de 'Saros' é um período astronômico ancestral de recorrência harmônica de eclipses descoberto empiricamente pelos astrônomos caldeus da Babilônia no primeiro milênio a.C. Ele fundamenta-se na comensurabilidade quase miraculosa entre três períodos orbitais independentes e incomensuráveis do sistema Terra-Lua: o Mês Sinódico ($S \approx 29{,}53059 \text{ dias}$), o Mês Draconítico ($D \approx 27{,}21222 \text{ dias}$, tempo para a Lua retornar ao mesmo nó orbital da eclíptica onde ocorrem eclipses) e o Mês Anomalístico ($A \approx 27{,}55455 \text{ dias}$, tempo de retorno ao perigeu orbital). O ciclo de Saros dura exatamente 223 Meses Sinódicos. Calcule analiticamente a duração total de um Saros em dias e mostre como essa duração equivale quase perfeitamente a 242 Meses Draconíticos e 239 Meses Anomalísticos, explicando por que um eclipse solar ou lunar se repete com geometria quase idêntica após esse período, sofrendo apenas uma rotação de 120° em longitude na Terra devido ao terço de dia residual ($1/3 \text{ dia} \approx 8 \text{ horas}$).",
            [
                r"O ciclo dura $223 \times 29{,}53059 \approx 6.585{,}32 \text{ dias}$ (18 anos, 11 dias e 8 horas); isso equivale a $242 \times 27{,}21222 \approx 6.585{,}36 \text{ dias}$ draconíticos (mesmo nó) e $239 \times 27{,}55455 \approx 6.585{,}54 \text{ dias}$ anomalísticos (mesmo diâmetro aparente e distância); as 8 horas residuais ($1/3$ de dia) fazem a Terra girar $120^\circ$ a mais, deslocando o próximo eclipse em um terço de volta do globo para o Oeste.",
                "O ciclo de Saros dura dez mil anos e foi inventado pelos sacerdotes maias para prever erupções solares.",
                "O período de Saros repete os eclipses exatamente no mesmo quintal e na mesma cidade a cada 24 horas.",
                "Os três meses lunares são idênticos durando exatamente 30 dias de acordo com o calendário gregoriano.",
                "O ciclo de Saros só funciona na Lua Nova sendo impossível prever eclipses lunares na Lua Cheia."
            ],
            "A",
            r"A aritmética celeste dos três meses fundamentais do sistema Terra-Lua: Para que um eclipse solar ou lunar se repita com características geométricas, duração de totalidade e diâmetro aparente idênticos, a mecânica celeste exige a coincidência simultânea de três condições independentes: 1) *Mesma fase lunar (alinhamento Sol-Terra-Lua):* requer múltiplos inteiros do Mês Sinódico ($S \approx 29{,}530588 \text{ dias}$); 2) *Mesma proximidade com o nó orbital da Eclíptica:* a órbita lunar inclina-se $5^\circ$ e a linha dos nós precessiona; o retorno ao nó requer múltiplos do Mês Draconítico ($D \approx 27{,}212220 \text{ dias}$); 3) *Mesma distância Terra-Lua (mesmo tamanho angular e tipo de eclipse total/anular):* a elipse lunar precessiona; o retorno ao perigeu requer múltiplos do Mês Anomalístico ($A \approx 27{,}554550 \text{ dias}$).",
            r"Resolução quantitativa do Saros e o deslocamento de 120° do Exeligmos: Os astrônomos babilônios descobriram a fantástica comensurabilidade harmônica: $223 \text{ Meses Sinódicos} = 223 \times 29{,}530588 \text{ dias} = 6.585{,}321 \text{ dias}$. Comparando com os outros meses: $242 \text{ Meses Draconíticos} = 242 \times 27{,}212220 \text{ dias} = 6.585{,}357 \text{ dias}$ (diferença de apenas 52 minutos!). $239 \text{ Meses Anomalísticos} = 239 \times 27{,}554550 \text{ dias} = 6.585{,}537 \text{ dias}$ (diferença de apenas 5 horas!). A duração total de $6.585{,}321 \text{ dias}$ equivale a exatamente 18 anos civis, 11 dias (ou 10 dias se houver 5 anos bissextos no intervalo) e aproximadamente 8 horas ($0{,}321 \text{ dia} \times 24\text{h} \approx 7{,}7 \text{ horas} \approx 8\text{h}$). Decorrido um Saros, um novo eclipse com geometria de sombra, magnitude e duração de totalidade quase idênticas ocorrerá no mesmo nó e com o mesmo diâmetro aparente da Lua. Contudo, devido a essa fração residual de aproximadamente $1/3$ de dia (8 horas), a Terra terá girado mais $120^\circ$ em torno de seu próprio eixo ($8\text{h} \times 15^\circ/\text{h} = 120^\circ$) antes do instante exato do alinhamento. Consequentemente, a faixa de totalidade da sombra do eclipse não atinge a mesma região geográfica da Terra: ela é deslocada em um terço de volta do globo terrestre para o Oeste (cerca de $120^\circ$ de longitude). Apenas após três ciclos de Saros consecutivos (um ciclo de *Exeligmos* de 54 anos e 33 dias, $3 \times 8\text{h} = 24\text{h}$), o eclipse retorna aproximadamente ao mesmo meridiano geográfico de longitude da Terra, demonstrando o requinte matemático supremo da cartografia e previsão astronômica antiga."
        ),
        (
            r"O fenômeno de 'Libração Lunar em Longitude' decorre diretamente da 2ª Lei de Kepler (Lei das Áreas) aplicada à órbita elíptica da Lua em torno da Terra (com excentricidade $e \approx 0{,}0549$). Enquanto a rotação da Lua em torno de seu próprio eixo ocorre com velocidade angular estritamente constante e uniforme ($\omega_{\text{rot}} = \text{constante}$), a velocidade angular de sua translação orbital varia continuamente ao longo da elipse, acelerando no perigeu e desacelerando no apogeu ($\omega_{\text{orb}}(t) \neq \text{constante}$). Pela teoria das órbitas keplerianas, a equação do centro expressa a defasagem angular entre a anomalia verdadeira e a anomalia média como $\Delta \theta(t) \approx 2e \sin(M)$. Calcule analiticamente a amplitude máxima angular dessa libração em longitude ($\theta_{\text{máx}} \approx 2e \text{ radianos}$) em graus de arco e explique por que esse balanço nos permite espiar cerca de 8° além da borda oriental e ocidental da face visível da Lua.",
            [
                r"A amplitude máxima é $\theta_{\text{máx}} \approx 2 \times 0{,}0549 \approx 0{,}1098 \text{ radianos} \approx 6{,}3^\circ$ (podendo atingir até cerca de $7{,}9^\circ$ com perturbações solares); no perigeu a revolução ultrapassa a rotação deixando ver a borda leste e no apogeu a rotação ultrapassa a revolução deixando ver a borda oeste, expandindo a área observada.",
                "A libração em longitude atinge noventa graus permitindo que a face oculta seja vista toda semana.",
                "A amplitude angular é nula porque a órbita da Lua é um círculo de raio perfeitamente rígido.",
                "A libração decorre da atração magnética das montanhas de ferro do Polo Norte da Terra.",
                "O cálculo comprova que a velocidade de rotação da Lua varia de zero a cem mil km/h todos os dias."
            ],
            "A",
            r"Dedução da Equação do Centro e a discrepância cinemática de Kepler: Pela mecânica rotacional de um corpo rígido livre no espaço, o momento de inércia e a conservação do momento angular axial impõem que a rotação da Lua em torno de seu eixo de figura ocorra com velocidade angular uniforme e constante: $\theta_{\text{rot}}(t) = \omega_0 t$. Em contrapartida, a órbita da Lua ao redor do centro de massa do sistema Terra-Lua é uma elipse com semieixo maior $a \approx 384.400 \text{ km}$ e excentricidade média $e \approx 0{,}0549$. Pela 2ª Lei de Kepler da conservação do momento angular orbital ($r^2 \dot{\theta} = h = \text{constante}$), a velocidade angular de revolução $\dot{\theta}$ é máxima no perigeu ($r = a(1-e)$) e mínima no apogeu ($r = a(1+e)$). Na expansão da Equação do Centro em série de Fourier de potências da excentricidade, a diferença entre a posição angular real da Lua na órbita (Anomalia Verdadeira $\nu$) e a posição teórica de movimento médio circular uniforme (Anomalia Média $M$) é dada em primeira ordem por: $\Delta \theta(t) = \nu(t) - M(t) \approx 2e \sin(M) + \frac{5}{4}e^2 \sin(2M) + \dots$.",
            r"Cálculo da amplitude máxima de libração óptica e o 'balanceio' visual: A função $\sin(M)$ oscila entre $-1$ e $+1$, atingindo o desvio máximo quando a Lua cruza as posições a $90^\circ$ do perigeu ($M \approx 90^\circ$ ou $270^\circ$). A amplitude teórica máxima de primeira ordem é: $\theta_{\text{máx}} \approx 2e = 2 \times 0{,}0549 \approx 0{,}1098 \text{ radianos}$. Convertendo para graus sexagesimais ($1 \text{ rad} = \frac{180^\circ}{\pi} \approx 57{,}2958^\circ$): $\theta_{\text{máx}} \approx 0{,}1098 \times 57{,}2958^\circ \approx 6{,}29^\circ \approx 6^\circ 17'$. Incorporando as perturbações orbitais contínuas exercidas pela gravidade do Sol (evacuação e variação da excentricidade), a amplitude real atinge picos de até $\pm 7{,}9^\circ$ (quase 8 graus inteiros). Quando a Lua transita do perigeu em direção ao apogeu, sua velocidade orbital angular é maior que a velocidade de rotação axial ($\omega_{\text{orb}} > \omega_{\text{rot}}$); a translação 'passa na frente' do giro, permitindo que os observadores na Terra espiem até $8^\circ$ além da borda oriental (leste) do disco lunar. Dias depois, ao transitar do apogeu para o perigeu, a velocidade orbital desacelera e fica menor que a rotação ($\omega_{\text{orb}} < \omega_{\text{rot}}$); a rotação 'ultrapassa' a translação, revelando até $8^\circ$ além da borda ocidental (oeste). Esse sutil movimento de 'acenar a cabeça' leste-oeste (somado à libração em latitude de $\approx 6{,}7^\circ$ devida à inclinação do eixo polar lunar) transforma o disco lunar estático em um espetáculo cinemático tridimensional que expande a área total cartografável da superfície da Lua da Terra para impressionantes 59%."
        ),
        (
            r"A fotometria lunar e o 'Efeito de Oposição' (*Opposition Surge*) descrevem o comportamento óptico não linear extraordinário da curva de brilho da Lua conforme ela se aproxima da fase de Lua Cheia exata. A magnitude visual aparente da Lua não cresce de forma linear suave com a fração iluminada do disco ($k$): a Lua Cheia ($k = 1{,}00$) é cerca de doze vezes mais brilhante que a Lua em Quarto Crescente ($k = 0{,}50$, onde o brilho deveria ser a metade pela área geométrica simples), e nas últimas 24 a 48 horas antes da oposição astronômica exata (ângulo de fase $\Phi < 5^\circ$), o brilho lunar dispara abruptamente em mais de 40% a 50%. Quais são os dois mecanismos físicos microestruturais e ópticos quânticos que ocorrem no regolito lunar (o 'Ocultamento de Sombras Coerente' e o 'Espalhamento Retrorefletivo Coerente' de ondas) que geram essa explosão não lambertiana de brilho na Lua Cheia?",
            [
                r"O primeiro mecanismo é o desaparecimento abrupto de todas as micro-sombras projetadas pelos grãos pontiagudos de poeira do regolito na linha de visada direta; o segundo mecanismo é o retroespalhamento coerente interferométrico construtivo de fótons de luz espalhados por partículas submicrométricas de vidro vulcânico, duplicando a intensidade luminosa retrorefletida diretamente de volta à Terra.",
                "A Lua Cheia é doze vezes mais brilhante porque o Sol explode uma supernova dentro de sua coroa na fase cheia.",
                "O regolito lunar é feito de espelhos planos instalados pelos astronautas que refletem a luz com lasers.",
                "A Lua acende suas luzes elétricas subterrâneas quando atinge a posição oposta à Terra.",
                "O aumento de brilho é uma ilusão da atmosfera da Terra que dilata as pupilas humanas no plenilúnio."
            ],
            "A",
            r"Física do regolito lunar como refletor não lambertiano: Uma superfície fosca ideal obedece à Lei de Lambert da reflexão difusa, na qual a radiância independe do ângulo de observação e o fluxo refletido cresce linearmente com a área projetada iluminada. Se a Lua fosse uma esfera lambertiana lisa, a Lua Cheia seria exatamente o dobro da Lua em Quarto ($F_{\text{Cheia}} / F_{\text{Quarto}} = 2$). Contudo, medições fotométricas de alta precisão revelam uma discrepância colossal: $F_{\text{Cheia}} / F_{\text{Quarto}} \approx 12$. A superfície lunar é coberta por um regolito altamente poroso, áspero e irregular com estrutura em 'castelo de cartas' (*fairy-castle structure*), formado por bilhões de anos de bombardeio contínuo de micrometeoritos que pulverizaram e vitrificaram o basalto e anortosito em partículas microscópicas com bordas angulares cortantes e esférulas de vidro.",
            r"Os dois mecanismos físicos fundamentais do Efeito de Oposição: 1) *Ocultamento de Sombras Mútuas (*Shadow Hiding Opposition Effect* - SHOE):* Em qualquer ângulo de fase intermediário ($\Phi > 10^\circ$), cada microgrão de poeira e saliência rochosa do solo lunar projeta uma sombra microscópica sobre as partículas adjacentes ao seu lado. Embora cada grão individual reflita cerca de 12% da luz, o campo de micro-sombras obscurece a maior parte da superfície microscópica, diminuindo a densidade média de fluxo refletido. Conforme a Lua atinge a oposição exata ($\Phi \to 0^\circ$), a fonte de iluminação (Sol) e o observador (Terra) alinham-se perfeitamente na mesma linha de visada. Todas as micro-sombras ficam ocultadas atrás das próprias partículas que as projetam. O observador enxerga exclusivamente as facetas 100% iluminadas de todos os grãos simultaneamente, gerando um salto vertiginoso de radiância. 2) *Retroespalhamento Coerente (*Coherent Backscatter Opposition Effect* - CBOE):* Trata-se de um fenômeno puramente ondulatório e quântico da óptica moderna. Quando ondas eletromagnéticas penetram em um meio fracamente absorvente densamente povoado por partículas de tamanho comparável ao comprimento de onda da luz ($\sim 0{,}5 \, \mu\text{m}$), fótons sofrem trajetórias de espalhamento múltiplo. Para caminhos ópticos inversos simétricos que retornam exatamente na direção retrorefletida de $180^\circ$ (vetor $\vec{k}_{\text{saída}} = -\vec{k}_{\text{entrada}}$), a diferença de fase entre as ondas que percorrem caminhos idênticos em sentidos opostos é rigorosamente zero. Ocorre interferência quântica construtiva perfeita de frentes de onda, elevando a intensidade do pico de retroespalhamento por um fator de até duas vezes em uma estreita abertura angular de menos de $1^\circ$ em torno da oposição exata, coroando a Lua Cheia como um monumental farol retrorefletor natural do céu noturno."
        ),
        (
            r"A data da Páscoa no calendário civil cristão ocidental é um exemplo histórico monumental de computação mista lunissolar (o *Computus* eclesiástico formalizado pelo Concílio de Niceia em 325 d.C. e reformado pelo Papa Gregório XIII em 1582). A regra canônica oficial estipula: *A Páscoa é celebrada no primeiro domingo imediatamente após a primeira Lua Cheia eclesiástica (a Lua Pascal) que ocorre no ou após o Equinócio da Primavera do Hemisfério Norte (fixado por convenção em 21 de março)*. Sob a aritmética modular e a mecânica das fases da Lua, determine: 1) qual é a data limite teórica mais precoce e a data mais tardia possível para o Domingo de Páscoa no calendário gregoriano; e 2) por que a celebração da Páscoa nunca pode ocorrer antes de 22 de março nem depois de 25 de abril.",
            [
                r"A data mais precoce possível é 22 de março (se a Lua Cheia ocorrer no dia 21 de março e este for um sábado, o domingo seguinte será dia 22); a data mais tardia possível é 25 de abril (se a Lua Cheia ocorrer em 20 de março, a próxima Lua Cheia ocorrerá 29 dias depois em 18 de abril e, se este for um domingo, a Páscoa cai no domingo seguinte em 25 de abril).",
                "A Páscoa cai sempre no dia 1º de abril de acordo com a tradição dos calendários romanos.",
                "A data limite é 31 de dezembro porque a Páscoa celebra a chegada do ano novo solar.",
                "A celebração da Páscoa pode ocorrer em qualquer mês do ano dependendo das marés oceânicas.",
                "O cálculo da Páscoa é uma fórmula astrológica secreta mantida trancada na biblioteca do Vaticano."
            ],
            "A",
            r"A regra de Niceia e a geometria da Lua Pascal Eclesiástica: O Concílio de Niceia (325 d.C.) deliberou que a festa da Ressurreição deveria ser comemorada no dia da semana consagrado ao Sol (o Domingo), mas mantendo a conexão histórica com a Páscoa judaica (*Pessach*), que se celebra no 14º dia do mês lunar de Nisã (fase de Lua Cheia primaveril). Para harmonizar os ciclos e desvencilhar a Igreja das observações locais empíricas, fixou-se convencionalmente que o Equinócio Vernal ocorre no dia 21 de março. A 'Lua Cheia Eclesiástica' (tabelada pelo ciclo de epactas e números áureos do ciclo metônico de 19 anos) determina o 14º dia da lua pascal. A Páscoa cai obrigatoriamente no primeiro Domingo subsequente a essa Lua Cheia.",
            r"Dedução dos limites extremos do calendário gregoriano: 1) *Cenário Limite Mínimo (22 de Março):* Suponha que a Lua Cheia eclesiástica ocorra no dia exato do equinócio convencional: dia 21 de março. Se esse dia 21 de março calhar de ser rigorosamente um Sábado, o dia imediatamente seguinte — Domingo, 22 de março — preenche todos os requisitos canônicos, sendo o domingo mais precoce matematicamente possível. 2) *Cenário Limite Máximo (25 de Abril):* Suponha que uma Lua Cheia eclesiástica tenha ocorrido no dia 20 de março (um dia antes do equinócio). Como ela ocorreu antes do dia 21, ela é descartada como Lua Pascal. Deve-se aguardar uma luação inteira ($~29 \text{ a } 30 \text{ dias}$) até o próximo plenilúnio, que ocorrerá em 18 de abril. Se o dia 18 de abril calhar de ser exatamente um Domingo, a regra canônica proíbe celebrar a Páscoa no mesmo dia da lua pascal, exigindo transferi-la para o Domingo seguinte. Somando 7 dias a 18 de abril: $18 + 7 = 25 \text{ de abril}$. Logo, o Domingo de Páscoa oscila forçosamente dentro de uma janela móvel de 35 dias possíveis (entre 22 de março e 25 de abril), demonstrando como um algoritmo do século IV d.C. acoplou a mecânica orbital da Terra e da Lua ao cotidiano da civilização ocidental."
        ),
        (
            r"O efeito fotobiológico da luminosidade da Lua Cheia sobre os ritmos de reprodução e sincronização comportamental na biosfera marinha atinge seu clímax ecológico espetacular na 'Grande Barreira de Recifes da Austrália'. Em noites límpidas de Lua Cheia na primavera austral (novembro/dezembro), centenas de espécies de corais escleractíneos e antozoários disparam a 'Desova em Massa Sincronizada' (*Synchronized Mass Coral Spawning*), liberando simultaneamente no oceano trilhões de gametas (ovos e espermatozoides) em uma janela temporal de poucas horas. Sob a fisiologia sensorial e a biologia marinha, quais fotorreceptores celulares e proteínas sensoras de luz presentes nos pólipos de corais (como as criptocromos e opsinas ancestrais) detectam o pico sutil de irradiância noturna lunar e qual é a vantagem evolutiva adaptativa dessa fertilização coletiva simultânea sob as marés de sizígia?",
            [
                r"Células epiteliais dos corais expressam criptocromos (sensores de fótons azuis da luz lunar) que disparam cascatas de sinalização hormonal induzindo a exocitose de gametas; a sincronia extrema satura os predadores aquáticos com alimento excedente garantindo alta sobrevivência larval, e as fortes correntes das marés de sizígia dispersam as larvas planctônicas por centenas de quilômetros de recifes.",
                "Os corais desovam na Lua Cheia porque a água do mar ferve com o calor do reflexo da luz lunar.",
                "A reprodução é ativada por peixes que mordem os tentáculos dos corais durante a maré baixa.",
                "Os pólipos de coral são animais sem células que reagem exclusivamente a sinais de satélites de GPS.",
                "A desova em massa ocorre na Lua Nova no escuro absoluto para fugir da luz dos barcos de pesca."
            ],
            "A",
            r"Mecanismos fotorreceptores moleculares em invertebrados marinhos basais: Embora desprovidos de olhos ou sistema nervoso centralizado, os corais formadores de recifes (*Acropora*, *Montipora*) expressam genes ancestrais de fotorrecepção que antecederam a evolução da visão animal. Suas células ectodérmicas abrigam pigmentos fotossensíveis da família dos *criptocromos* (como o Cry1 e Cry2, que utilizam o cofator flavina adenina dinucleotídeo - FAD) e *opsinas não visuais*. Esses fotorreceptores possuem pico de sensibilidade quântica na faixa da luz azul e verde-azulada ($\lambda \approx 450 \text{ a } 480 \text{ nm}$), exatamente os comprimentos de onda da radiação solar refletida pela Lua que melhor penetram na coluna de água marinha sem sofrer extinção rápida. A transição da escuridão do Quarto Crescente para a irradiância noturna máxima e contínua do plenilúnio ($\sim 0{,}05 \text{ a } 0{,}2 \text{ lux}$) estimula a fotorredução do FAD, deflagrando uma cascata intracelular que eleva o cálcio livre citoplasmático e estimula neurônios da rede difusa a secretarem neuropeptídeos indutores da maturação e ruptura folicular.",
            r"Vantagens adaptativas ecológicas e o papel das marés de sizígia: A precisão temporal da desova coletiva confere duas vantagens seletivas primordiais: 1) *Saciedade de Predadores (*Predator Satiation*):* Se colônias isoladas liberassem gametas em noites aleatórias, cardumes de peixes e crustáceos planctívoros devorariam 100% dos ovos em minutos. Ao ejetar trilhões de feixes de gametas simultaneamente em uma área de milhares de quilômetros quadrados em uma única noite, a biomassa ofertada ultrapassa em centenas de vezes a capacidade digestiva dos predadores locais (saturação trófica imediata). Os predadores empanturram-se rapidamente e milhões de larvas sobrevivem incólumes. 2) *Hidrodinâmica das Marés de Sizígia:* Como a Lua Cheia impõe o alinhamento gravitacional Sol-Terra-Lua, o evento coincide com as maiores amplitudes de maré e as mais vigorosas correntes marítimas de preamar e baixamar do mês. Essas correntes turbulentas misturam rapidamente o esperma e os óvulos na superfície do mar, maximizando as taxas de fertilização cruzada heterozigótica e arrastando as larvas ciliadas (*plânulas*) para longe dos predadores bentônicos dos recifes de origem, colonizando novas montanhas submarinas por dispersão pelágica a centenas de quilômetros de distância."
        ),
        (
            r"Na física do regolito e mecânica de impactos cósmicos, o estudo geocronológico das crateras da Lua revelou que o nosso satélite natural preserva um arquivo fóssil intacto dos primeiros bilhões de anos do Sistema Solar, destacando-se o período cataclísmico do 'Bombardeio Pesado Tardio' (LHB, *Late Heavy Bombardment*, há cerca de 3,9 bilhões de anos). Por que a Lua exibe milhares de crateras de impacto perfeitamente nítidas e preservadas por bilhões de anos enquanto o planeta Terra (que possui uma área superficial dezesseis vezes maior e atração gravitacional muito mais poderosa) preserva menos de 200 crateras de impacto antigas identificáveis em sua crosta?",
            [
                r"Porque a Terra possui intensa atividade geológica interna e externa com tectônica de placas contínua, vulcanismo, intemperismo químico e erosão hídrica/eólica por atmosfera e oceanos que reciclam e apagam cicatrizes de crateras em milhões de anos; a Lua é um corpo geologicamente morto sem placas tectônicas, sem vulcanismo ativo há bilhões de anos e sem atmosfera ou água para produzir erosão.",
                "Porque os meteoritos são atraídos pela Lua e desviam da Terra devido ao campo magnético do Equador.",
                "Porque as crateras da Terra foram aterradas e niveladas com cimento armado pelas civilizações antigas.",
                "Porque a Terra foi formada há apenas dez mil anos e não existia durante a época do bombardeio de meteoros.",
                "Porque o regolito da Terra é imune a impactos cósmicos comportando-se como borracha de pneu elástica."
            ],
            "A",
            r"Diferenciação geodinâmica interna e a reciclagem da litosfera terrestre: O planeta Terra é um mundo geologicamente hiperativo acionado por calor interno primordial e radiogênico (decaimento de urânio, tório e potássio no manto). Esse calor sustenta a convecção do manto e a dinâmica contínua da *Tectônica de Placas*. Crostas oceânicas inteiras são recicladas e destruídas por subducção a cada 180 a 200 milhões de anos nas fossas marinhas, e as crostas continentais sofrem orogênese, metamorfismo e soerguimento de montanhas. Simultaneamente, a hidrosfera e atmosfera terrestres operam um intemperismo físico e químico impiedoso: chuva ácida, escoamento de rios, ação de geleiras e ventos erodem quilômetros de rochas da superfície, preenchendo depressões de crateras com sedimentos e apagando vestígios topográficos de colisões cósmicas em escalas de tempo de poucas centenas de milhares a milhões de anos.",
            r"O museu cósmico da Lua como corpo de uma única placa estática: Em contrapartida, a Lua é um corpo celeste de pequenas dimensões planetárias ($R_{\text{Lua}} \approx 1.737 \text{ km}$, massa $\sim 1/81$ da Terra). Devido à sua menor razão volume/área, o satélite irradiou seu calor interno muito mais depressa para o vácuo espacial. A litosfera lunar espessou-se em uma placa rochosa única rígida e imóvel (*one-plate planet*), cessando qualquer tectonismo de placas há mais de 4 bilhões de anos. A atividade vulcânica efusiva dos mares basálticos encerrou-se quase por completo há cerca de 3 a 3,2 bilhões de anos. Desprovida de massa gravitacional suficiente para reter uma atmosfera significativa e sem água líquida superficial, a Lua não experimenta chuva, vento, gelo, oxidação ou intemperismo biológico. A única forma de alteração geológica da superfície lunar é a erosão por micrometeoritos (*space weathering*), cuja taxa de desgaste microscópico é tão lenta que uma pegada deixada pelos astronautas da Apollo na poeira lunar em 1969 permanecerá legível e preservada por mais de um milhão de anos. A Lua funciona como uma máquina do tempo geológica imaculada que testemunha a violência primordial do Sistema Solar."
        ),
        (
            r"Considerando a conservação do momento angular total do sistema Terra-Lua ($L_{\text{total}} = L_{\text{rot, Terra}} + L_{\text{rot, Lua}} + L_{\text{orb}} = \text{constante}$), o atrito gerado pelo deslocamento das marés oceânicas desacelera continuamente o giro axial da Terra ($\dot{\Omega}_{\text{Terra}} < 0$). Pela terceira lei de Kepler combinada à mecânica orbital ($L_{\text{orb}} = \mu \sqrt{G M_{\text{total}} a (1-e^2)}$), para onde é transferido esse momento angular perdido pelo nosso planeta e qual é o valor medido por lasers retrorefletores na taxa secular de afastamento da órbita lunar?",
            [
                r"O momento angular é transferido diretamente para a órbita da Lua, forçando o aumento de seu semieixo maior e afastando o satélite a uma taxa anual comprovada por lasers de cerca de 3,8 centímetros por ano, estendendo a duração do dia terrestre em cerca de 2,3 milissegundos por século.",
                "O momento angular dissipa-se inteiramente no vácuo transformando-se em neutrinos sem alterar a distância lunar.",
                "A perda de rotação faz a Lua cair continuamente em espiral aproximando-se 10 metros por ano da Terra.",
                "A energia é absorvida pelas placas tectônicas fazendo o planeta Terra encolher 5% a cada milênio.",
                "O momento angular transfere-se para o Sol sem afetar a distância ou a dinâmica do sistema Terra-Lua."
            ],
            "A",
            r"Dedução da conservação do momento angular e torque de maré: A rotação da Terra gira mais rápido (1 revolução a cada 24 horas) do que a Lua translada em sua órbita (1 revolução a cada 27,3 dias). Por causa do atrito viscoso nos fundos oceânicos e bacias rasas, as marés terrestres são arrastadas para a frente da linha que conecta os centros da Terra e da Lua, formando um ângulo de avanço de fase. A gravidade da Lua puxa esse bojo saliente adiantado para trás, freando a rotação da Terra (torque negativo $\tau < 0$). Pela 3ª Lei de Newton de ação e reação, esse mesmo bojo aquático dianteiro exerce uma atração gravitacional sobre a Lua puxando-a para a frente no sentido de seu movimento orbital (torque positivo $\tau_{\text{orb}} > 0$).",
            r"Resolução quantitativa do afastamento e aumento do dia: Esse torque positivo acelera a Lua em sua órbita tangencialmente, injetando momento angular no movimento orbital ($L_{\text{orb}} \propto \sqrt{a}$). Como consequência da mecânica celeste, o aumento de momento angular eleva o semieixo maior da órbita ($da/dt > 0$). Experimentos de telemetria laser lunar (LLR) com os refletores deixados pelas missões Apollo e Lunokhod registram um recuo medido com precisão milimétrica de $3{,}82 \pm 0{,}07 \text{ cm/ano}$. Como contrapartida estrita da conservação de momento angular, a perda rotacional da Terra amplia a duração do dia sideral em cerca de $+2{,}3 \text{ ms/século}$ (exigindo a inserção de segundos bissextos nos relógios atômicos UTC)."
        ),
        (
            r"Para um astronauta situado na cratera Shackleton ou na Base Tranquilidade na superfície voltada para a Terra, nosso planeta nunca se põe nem nasce no céu, mas exibe fases contínuas ao longo de um mês sinódico. Qual é a relação matemática estrita entre a fase da Terra vista da Lua e a fase da Lua vista da Terra, e como esse fenômeno fundamenta o chamado 'Brilho da Terra' (ou Luz Cinzenta) que ilumina a porção escura do disco lunar?",
            [
                r"As fases são rigorosamente complementares e opostas ($k_{\text{Terra}} = 1 - k_{\text{Lua}}$): quando a Terra vê a Lua Nova, o astronauta na Lua contempla uma majestosa 'Terra Cheia'; o albedo da Terra (três vezes maior que o lunar) reflete abundante luz solar que atinge o lado noturno da Lua e retorna fracamente aos nossos olhos como a Luz Cinzenta.",
                "As fases são idênticas e sincrônicas: quando na Terra é Lua Cheia, o astronauta na Lua vê uma 'Terra Cheia' ao mesmo tempo.",
                "A Terra não possui fases para um observador na Lua parecendo um ponto negro imóvel em todas as épocas do ano.",
                "O brilho da Terra decorre da iluminação artificial de lâmpadas de LED de todas as cidades acesas simultaneamente.",
                "A luz cinzenta é radiação gama radioativa gerada pelo decaimento espontâneo de anortosito no manto lunar."
            ],
            "A",
            r"Geometria óptica de fases complementares Terra-Lua: Considere o sistema tridimensional Sol-Terra-Lua. A elongação angular da Terra vista da Lua ($\psi_{\text{Terra}}$) e a elongação da Lua vista da Terra ($\psi_{\text{Lua}}$) estão ligadas pela geometria de reflexão de raios paralelos: $\psi_{\text{Terra}} = 180^\circ - \psi_{\text{Lua}}$. Aplicando a fórmula trigonométrica da fração iluminada: $k_{\text{Terra}} = \frac{1 - \cos\psi_{\text{Terra}}}{2} = \frac{1 - \cos(180^\circ - \psi_{\text{Lua}})}{2} = \frac{1 - (-\cos\psi_{\text{Lua}})}{2} = \frac{1 + \cos\psi_{\text{Lua}}}{2}$. Como $k_{\text{Lua}} = \frac{1 - \cos\psi_{\text{Lua}}}{2}$, a soma das frações é constante: $k_{\text{Terra}} + k_{\text{Lua}} = 1 \implies k_{\text{Terra}} = 1 - k_{\text{Lua}}$. Na Lua Nova ($k_{\text{Lua}} = 0$), a Terra exibe plenitude absoluta ($k_{\text{Terra}} = 1$, 'Terra Cheia').",
            r"Fotometria comparativa do albedo e a Luz Cinzenta: O disco da Terra no céu lunar tem um diâmetro aparente quase quatro vezes maior que o da Lua no céu terrestre ($\sim 2^\circ$ contra $\sim 0{,}5^\circ$, resultando em uma área projetada quase 14 vezes maior). Além disso, o albedo de Bond médio da Terra com suas nuvens brancas, calotas polares e oceanos é $\approx 0{,}30$, enquanto o albedo médio do escuro regolito lunar basáltico é de apenas $\approx 0{,}11$. Uma 'Terra Cheia' brilha no céu lunar com uma irradiância dezenas de vezes mais intensa do que a nossa Lua Cheia. Essa intensa luz solar duplamente refletida (Sol $\to$ nuvens e oceanos da Terra $\to$ rochas escuras da Lua $\to$ olhos de Galileu na Terra) ilumina suavemente o hemisfério noturno lunar, revelando a silhueta completa do satélite no fenômeno poético e físico da Luz Cinzenta (*Earthshine*)."
        ),
        (
            r"No contexto da mecânica orbital dos pontos de libração de Euler e Lagrange para o sistema restrito de três corpos Terra-Lua, qual é a importância estratégica do ponto colinear de Lagrange $L_2$ (situado a cerca de 65.000 km além da face oculta da Lua) e por que satélites de retransmissão de dados (como o Queqiao da missão Chang'e 4) precisam operar em órbitas do tipo Halo ou Lissajous em torno de $L_2$?",
            [
                r"Como a Lua está em rotação síncrona travada, a face oculta nunca vê a Terra diretamente bloqueando ondas de rádio lineares; uma sonda em órbita de halo tridimensional ao redor de $L_2$ permanece sempre visível simultaneamente tanto para as antenas terrestres quanto para o jipe-robô na face oculta, permitindo telemetria e comando ininterruptos.",
                "O ponto L2 possui gravidade infinita que suga poeira cósmica impedindo que a Lua sofra colisões de asteroides.",
                "A órbita de halo serve para coletar hélio-3 do vento solar e transportá-lo por cabo de aço até a atmosfera terrestre.",
                "Satélites em L2 viajam no tempo acelerando os sinais de rádio para velocidades maiores que a luz no vácuo.",
                "O ponto L2 foi criado artificialmente por explosões nucleares subterrâneas para ancorar telescópios ópticos."
            ],
            "A",
            r"Geometria de telecomunicações na face oculta da Lua: Em razão do acoplamento de maré que mantém a rotação síncrona, a face oculta da Lua jamais aponta para o planeta Terra. Ondas de rádio na faixa de micro-ondas propagam-se em linha de visada direta (*line-of-sight*). Consequentemente, qualquer espaçonave ou rover pousado na bacia do Polo Sul-Aitken ou cratera Von Kármán na face oculta tem a Terra permanentemente ocultada por 3.474 km de rocha maciça lunar, impossibilitando qualquer comunicação direta com as estações da Terra.",
            r"Dinâmica orbital no ponto de Lagrange L2 e órbitas de Halo: No sistema Terra-Lua em rotação mútua, os pontos de Lagrange são soluções estacionárias do potencial efetivo resultante da gravidade dos dois corpos mais a aceleração centrífuga. O ponto colinear $L_2$ localiza-se na reta que une Terra e Lua, a aproximadamente 65.000 km atrás da Lua. Uma espaçonave posicionada exatamente no ponto geométrico $L_2$ estaria eclipsada pela própria Lua, impedindo a visão da Terra. Para contornar essa barreira, engenheiros astronáuticos utilizam órbitas periódicas quasi-estáveis tridimensionais (órbitas de Halo ou Lissajous) que circundam o ponto $L_2$ com grande amplitude perpendicular ao plano orbital lunar ($\sim 10.000 \text{ a } 20.000 \text{ km}$). A partir dessa posição elevada 'acima do ombro' da Lua, a espaçonave Queqiao mantém uma linha de visada desimpedida e simultânea com as bacias da face oculta e com as antenas parabólicas da Terra, estabelecendo uma ponte ininterrupta de rádio telecomunicações que tornou viável a exploração robótica pioneira daquele hemisfério inexplorado."
        ),
        (
            r"O 'Limite de Roche' define a distância orbital crítica dentro da qual a força de maré diferencial exercida por um corpo massivo primário (Terra) supera a força de atração gravitacional própria que mantém unidas as partículas de um satélite natural secundário (Lua), provocando sua ruptura e desintegração catastrófica em um sistema de anéis. Pela formulação clássica de Édouard Roche para um satélite fluido homogêneo, a distância crítica é dada por: $d_{\text{Roche}} \approx 2{,}44 \cdot R_{\text{Terra}} \left(\frac{\rho_{\text{Terra}}}{\rho_{\text{Lua}}}\right)^{1/3}$. Sabendo que o raio médio da Terra é $R_{\text{Terra}} \approx 6.371 \text{ km}$, a densidade média da Terra é $\rho_{\text{Terra}} \approx 5{,}51 \text{ g/cm}^3$ e a da Lua é $\rho_{\text{Lua}} \approx 3{,}34 \text{ g/cm}^3$, calcule analiticamente o Limite de Roche fluido do sistema Terra-Lua e compare-o com a distância orbital real da Lua ($d \approx 384.400 \text{ km}$).",
            [
                r"Calculando a razão de densidades: $\left(\frac{5{,}51}{3{,}34}\right)^{1/3} \approx (1{,}65)^{1/3} \approx 1{,}18$; multiplicando pelos fatores: $d_{\text{Roche}} \approx 2{,}44 \times 6.371 \text{ km} \times 1{,}18 \approx 18.350 \text{ km}$; como a distância orbital real da Lua ($384.400 \text{ km}$) é mais de vinte vezes superior a esse limite, o satélite encontra-se em regime gravitacional perfeitamente seguro e estável contra o estraçalhamento de maré.",
                "O limite de Roche calculado é de 500.000 km demonstrando que a Lua está se desintegrando e formando anéis agora.",
                "O limite de Roche é de zero quilômetros provando que a gravidade da Terra não afeta satélites rochosos.",
                "O cálculo resulta em dez milhões de quilômetros invalidando a existência de satélites no Sistema Solar.",
                "O limite de Roche só se aplica a cometas de gelo não tendo qualquer validade física para rochas basálticas."
            ],
            "A",
            r"Formulação e física da ruptura de maré pelo Limite de Roche: Considere uma pequena partícula de massa teste $m$ repousando na superfície de um satélite de raio $r$ e densidade $\rho_s$, orbitando a uma distância $d$ de um planeta primário de raio $R$ e densidade $\rho_p$. A partícula está sujeita a duas forças competitivas: 1) A atração gravitacional própria do satélite que a puxa para dentro: $F_{\text{int}} \approx \frac{G m_s m}{r^2} = \frac{4}{3}\pi G \rho_s r m$; 2) A força diferencial de maré do planeta que a estica para fora: $F_{\text{maré}} \approx \frac{2 G M_p r m}{d^3} = \frac{8}{3}\pi G \rho_p R^3 \frac{r m}{d^3}$. O equilíbrio no limiar de desintegração ocorre quando $F_{\text{maré}} = F_{\text{int}}$, definindo o limite rígido. Incorporando a deformação hidrostática e alongamento do corpo em um elipsoide prolato pelo gradiente (satélite fluido), Roche deduziu o coeficiente analítico rigoroso: $d_{\text{Roche}} = 2{,}44 \cdot R \left(\frac{\rho_p}{\rho_s}\right)^{1/3}$.",
            r"Resolução quantitativa para o par Terra-Lua: Substituindo os parâmetros geofísicos: Raio da Terra: $R_{\text{Terra}} = 6.371 \text{ km}$. Densidade média da Terra: $\rho_{\text{Terra}} = 5{,}515 \text{ g/cm}^3$. Densidade média da Lua: $\rho_{\text{Lua}} = 3{,}344 \text{ g/cm}^3$. Calculando a razão das massas específicas: $\frac{\rho_{\text{Terra}}}{\rho_{\text{Lua}}} = \frac{5{,}515}{3{,}344} \approx 1{,}6492$. Extraindo a raiz cúbica: $(1{,}6492)^{1/3} \approx 1{,}1815$. Multiplicando pelo termo dimensional: $2{,}44 \times 6.371 \text{ km} \approx 15.545 \text{ km}$. Multiplicando pelo fator cúbico de densidade: $d_{\text{Roche, fluido}} \approx 15.545 \times 1{,}1815 \approx 18.366 \text{ km}$ (para um corpo rochoso rígido coeso com tensão de cisalhamento, o limite é ainda menor: $d_{\text{Roche, rígido}} \approx 1{,}26 \cdot R \approx 9.500 \text{ km}$). A distância média contemporânea da Lua é $d_{\text{atual}} \approx 384.400 \text{ km}$, o que corresponde a quase 21 vezes o limite de Roche fluido e 40 vezes o limite rígido. Esse cálculo demonstra matematicamente por que a Lua permanece estável como uma esfera sólida em vez de se romper em um cinturão de detritos e anéis semelhante aos de Saturno."
        ),
        (
            r"A termodinâmica da superfície lunar é caracterizada por uma das oscilações de temperatura mais violentas e implacáveis do Sistema Solar interior. Durante o dia lunar contínuo de cerca de 14 dias terrestres, a temperatura no equador atinge picos escaldantes de $+120^\circ\text{C}$ ($~393 \text{ K}$), enquanto na noite lunar de igual duração o termômetro despenca para congelantes $-180^\circ\text{C}$ ($~93 \text{ K}$), configurando uma amplitude térmica de aproximadamente 300°C. Quais são as duas causas fundamentais da física planetária que explicam essa amplitude de temperatura brutal?",
            [
                r"A ausência quase total de atmosfera para reter calor por efeito estufa ou dissipá-lo por convecção de ventos e a altíssima lentidão da rotação lunar com um ciclo dia-noite de 29,5 dias, permitindo 14 dias contínuos de aquecimento solar ininterrupto seguidos de 14 dias de irradiação livre para o zero térmico do espaço.",
                "A órbita da Lua viaja até Plutão durante a noite e retorna para dentro do Sol durante a tarde a cada duas semanas.",
                "O regolito lunar queima combustão fóssil durante o dia e converte-se em nitrogênio líquido borbulhante à meia-noite.",
                "A oscilação é causada pelo acendimento de vulcões de magma no equador que apagam na fase de Quarto Minguante.",
                "A temperatura na Lua é constante em 25°C e os dados astronômicos de calor extremo são equívocos de radar."
            ],
            "A",
            r"Física do equilíbrio radiativo sem envelope atmosférico: A Terra possui uma atmosfera densa com pressão de $1 \text{ atm}$ rica em nitrogênio, oxigênio, vapor d'água e dióxido de carbono. Essa coluna gasosa produz dois efeitos termoestabilizadores vitais: 1) Convecção e ventos globais que transportam e homogeneízam calor do equador para os polos e do dia para a noite; 2) Efeito estufa infravermelho que aprisiona calor na baixa troposfera. A Lua possui apenas uma exosfera extremamente tênue e rarefeita com pressão residual de $\sim 10^{-12} \text{ bar}$ (equivalente a ultra-alto vácuo). Sem ar, o calor na Lua não pode ser conduzido nem convecionado: a transferência de energia ocorre com exclusividade absoluta por radiação térmica eletromagnética segundo a Lei de Stefan-Boltzmann ($F = \epsilon \sigma T^4$).",
            r"Inércia térmica do regolito e o período sinódico ultralongo: O segundo fator determinante é a cinética rotacional. Como o dia sinódico dura $29{,}53 \text{ dias}$, qualquer ponto equatorial da Lua é exposto a 354 horas ininterruptas (quase 15 dias inteiros) de insolação solar direta perpendicular sob vácuo sem nenhuma nuvem. A energia solar absorvida ($S_0 (1-A) \approx 1361 \times (1-0{,}11) \approx 1.210 \text{ W/m}^2$) eleva a temperatura superficial até o equilíbrio radiativo: $T_{\text{dia}} = \left(\frac{1210}{1 \times 5{,}67 \times 10^{-8}}\right)^{1/4} \approx 382 \text{ K} \approx +110 \text{ a } +120^\circ\text{C}$. Em contrapartida, quando o Sol se põe, o solo entra em uma noite de outras 354 horas ininterruptas. O regolito superior é um pó poroso de condutividade térmica extraordinariamente baixa ($k \approx 0{,}001 \text{ a } 0{,}003 \text{ W/(m}\cdot\text{K)}$), comportando-se como um isolante térmico quase perfeito que impede o calor das rochas profundas de fluir para a superfície. O estrato superficial emite sua radiação infravermelha diretamente para o vazio do espaço cósmico ($T_{\text{fundo}} \approx 2{,}7 \text{ K}$) sem nenhuma manta atmosférica para reter o calor, despencando livremente até atingir cerca de $93 \text{ K} \approx -180^\circ\text{C}$, originando o gradiente térmico mais desafiador da engenharia espacial."
        ),
        (
            r"Durante a fase de totalidade de um eclipse lunar total (quando a Lua Cheia ingressa integralmente no cone geométrico da umbra da Terra), o satélite não desaparece totalmente na escuridão negra, mas adquire uma coloração avermelhada ou acobreada profunda, conhecida popularmente como 'Lua de Sangue'. Pela física óptica das ondas eletromagnéticas, qual é a combinação de fenômenos atmosféricos da Terra responsável por refratar e avermelhar a luz solar para o interior do cone de sombra umbral?",
            [
                r"A Refração atmosférica curvature os raios solares que tangenciam a Terra para dentro do cone de umbra, enquanto a Dispersão de Rayleigh espalha os comprimentos de onda azuis e verdes para fora da atmosfera, permitindo que apenas os comprimentos de onda vermelhos de menor energia passem e iluminem a Lua com a luz somada de todos os pores e nasceres de Sol do planeta.",
                "A cor vermelha provém de gases venenosos que vazam do manto lunar quando a Lua sofre o impacto da sombra sólida da Terra.",
                "A Lua de Sangue reflete a luz dos vulcões do Havaí que entram em erupção coletiva obrigatória em todos os eclipses.",
                "O vermelho é provocado pelo aquecimento atômico do regolito que se torna incandescente como carvão em brasa.",
                "A atmosfera lunar queima oxigênio puro quando o Sol é bloqueado gerando chamas vermelhas visíveis a olho nu."
            ],
            "A",
            r"Óptica da dispersão de Rayleigh e refração barométrica: Quando os raios paralelos da luz branca do Sol atingem a atmosfera ao longo do terminador da Terra (a linha que separa o dia e a noite ao redor de todo o disco terrestre), eles encontram um gradiente vertical de densidade de ar. Pela Lei de Snell da refração, como o índice de refração $n(z)$ aumenta em direção à superfície terrestre ($n \approx 1{,}00029$), os raios que tangenciam o horizonte sofrem um desvio angular cumulativo em direção ao centro de curvatura da Terra de cerca de $1^\circ$ (aproximadamente $34'$ de refração horizontal em cada lado do bordo terrestre). Esse desvio óptico dobra a trajetória da luz para dentro do cone geométrico de sombra umbral profunda da Terra, impedindo que a umbra seja 100% escura.",
            r"A Dispersão de Rayleigh e o somatório global dos crepúsculos: Conforme a radiação atravessa centenas de quilômetros de ar estratosférico e troposférico denso na trajetória tangente, as moléculas diatômicas de nitrogênio e oxigênio ($N_2$ e $O_2$) espalham a radiação eletromagnética. Pela Lei de Dispersão de Rayleigh, a seção de choque de espalhamento é inversamente proporcional à quarta potência do comprimento de onda: $\sigma_{\text{espalhamento}} \propto \frac{1}{\lambda^4}$. A luz de pequeno comprimento de onda (azul e violeta, $\lambda \sim 400 \text{ nm}$) é espalhada para os lados dezenas de vezes mais intensamente que a luz de grande comprimento de onda (vermelho profundo, $\lambda \sim 700 \text{ nm}$). Toda a fração azul, verde e amarela do feixe solar é extinta e dispersa no caminho óptico. Apenas os feixes na faixa espectral vermelha conseguem atravessar a barreira atmosférica intactos. Essa luz avermelhada e refratada projeta-se sobre a superfície lunar: se um observador estivesse na Lua durante a totalidade do eclipse e olhasse para a Terra, veria o disco do nosso planeta escuro contornado por um espetacular anel de fogo brilhante com a luminosidade combinada de todos os nasceres e pores do Sol que estão acontecendo simultaneamente ao redor de toda a borda da Terra."
        ),
        (
            r"Na história da ciência e astronomia helenística, Aristarco de Samos (século III a.C.) utilizou a geometria da observação de eclipses lunares para determinar a razão entre o raio da Terra ($R_{\text{Terra}}$) e o raio da Lua ($R_{\text{Lua}}$). Sabendo que a duração do trânsito da Lua pelo centro da sombra da Terra em um eclipse lunar total é de aproximadamente duas vezes o tempo que a Lua leva para percorrer uma distância igual ao seu próprio diâmetro, e assumindo como primeira aproximação que os raios solares são paralelos (o que faz a sombra cilíndrica), deduza a estimativa preliminar de Aristarco para a razão dos diâmetros e explique como Hiparco refinou essa medição considerando o afunilamento cônico da umbra terrestre.",
            [
                r"Aristarco estimou que o diâmetro da sombra da Terra na órbita lunar é o dobro do diâmetro da Lua ($D_{\text{umbra}} \approx 2 D_{\text{Lua}}$); Hiparco refinou o cálculo considerando que a sombra converge em um cone devido ao tamanho angular do Sol ($0{,}5^\circ$), demonstrando que a Terra é cerca de 3,7 vezes maior que a Lua em diâmetro linear ($R_{\text{Terra}} / R_{\text{Lua}} \approx 3{,}7$), valor extraordinariamente próximo do número real moderno de 3,67.",
                "Aristarco calculou que a Lua é dez vezes maior que a Terra porque o satélite viaja mais rápido que o vento.",
                "A geometria de Aristarco provava que a sombra da Terra era quadrada gerada por uma Terra plana cúbica.",
                "Hiparco descartou a trigonometria grega afirmando que os eclipses eram causados por um monstro mitológico.",
                "A estimativa de Hiparco indicava que a Terra e a Lua possuem rigorosamente o mesmo raio linear em quilômetros."
            ],
            "A",
            r"A dedução trigonométrica helenística de Aristarco: Aristarco observou a cinemática de um eclipse lunar total central. Quando a Lua toca a borda da umbra (primeiro contato) até entrar totalmente (segundo contato), o satélite percorre uma distância igual ao seu próprio diâmetro $2 R_{\text{Lua}}$ em um tempo $t_1$. Durante a fase de totalidade, o centro da Lua viaja pelo interior da sombra da Terra do segundo ao terceiro contato em um tempo $t_2$. Medições empíricas com relógios de água (clepsidras) revelaram que $t_2 \approx 2 t_1 \implies \text{Diâmetro da Sombra} \approx 2 \cdot (2 R_{\text{Lua}})$. Sob a hipótese preliminar simplificada de que o Sol está a uma distância infinita, os raios solares seriam rigorosamente paralelos e a sombra da Terra formaria um cilindro perfeito de diâmetro idêntico ao da Terra ($D_{\text{sombra}} = 2 R_{\text{Terra}}$). Assim, Aristarco obteve a primeira estimativa histórica: $2 R_{\text{Terra}} \approx 2 \cdot (2 R_{\text{Lua}}) \implies R_{\text{Terra}} \approx 2 R_{\text{Lua}}$.",
            r"O refinamento geométrico cônico de Hiparco: No século II a.C., Hiparco de Niceia aperfeiçoou o modelo reconhecendo que o Sol não está no infinito: o Sol possui dimensões finitas e um diâmetro aparente angular mensurável no céu de $\theta \approx 0{,}5^\circ \approx 1/115 \text{ rad}$. Devido a isso, a umbra da Terra não é cilíndrica, mas sim um cone convergente que se afunila com a distância orbital. Na distância média da órbita lunar ($\approx 60 R_{\text{Terra}}$), o cone de sombra já perdeu parte de sua largura: $D_{\text{umbra}} = 2 R_{\text{Terra}} - 2 d_{\text{TL}} \tan(\theta/2) \approx 2 R_{\text{Terra}} - \theta d_{\text{TL}}$. Hiparco mediu a largura angular da sombra como sendo de cerca de $2{,}6$ a $2{,}7$ vezes o diâmetro angular da Lua ($\approx 1{,}35^\circ$). Equacionando os triângulos semelhantes e combinando com a medida do raio da Terra realizada por Eratóstenes, Hiparco determinou: $R_{\text{Terra}} \approx \left(\frac{2{,}6 + 1}{1}\right) R_{\text{Lua}} \approx 3{,}6 \text{ a } 3{,}7 R_{\text{Lua}}$. Como os valores geodésicos modernos são $R_{\text{Terra}} \approx 6.371 \text{ km}$ e $R_{\text{Lua}} \approx 1.737 \text{ km} \implies \frac{6371}{1737} \approx 3{,}668$, o raciocínio geométrico clássico alcançou uma exatidão estarrecedora há mais de dois mil anos sem qualquer telescópio."
        ),
        (
            r"A 'Precessão Apsidal' da órbita lunar (ou avanço da linha dos apsides) é uma perturbação orbital periódica gravitacional exercida primordialmente pela atração diferencial do Sol sobre a elipse da Lua. Em virtude desse torque heliocêntrico, o semieixo maior da órbita lunar não permanece fixo no espaço inercial, mas gira lentamente no mesmo sentido progradual do movimento orbital da Lua, completando uma rotação completa de 360° em um ciclo de aproximadamente 8,85 anos terrestres ($\approx 3.232 \text{ dias}$). Como essa precessão apsidal faz com que o Mês Anomalístico ($A \approx 27{,}55455 \text{ dias}$, tempo entre dois perigeus sucessivos) seja ligeiramente mais longo que o Mês Sideral ($T_{\text{sid}} \approx 27{,}32166 \text{ dias}$) e qual é a consequência prática desse fenômeno sobre o ciclo de recorrência das chamadas 'Superluas' no nosso calendário?",
            [
                r"Porque a linha do perigeu avança na mesma direção da Lua, exigindo que o satélite percorra um arco angular extra além dos 360° siderais para alcançar o novo perigeu; o batimento harmônico entre o Mês Sinódico (29,53 dias) e o Mês Anomalístico (27,55 dias) faz a coincidência de Superlua (Lua Cheia no perigeu) recorrer a cada ciclo de cerca de 413 dias (14 meses sinódicos).",
                "A precessão apsidal encurta o mês lunar para 10 dias transformando todas as luas cheias em eclipses solares.",
                "A linha do perigeu gira no sentido retrógrado fazendo a Lua colidir com a Terra a cada oito anos e meio.",
                "A superlua ocorre toda semana porque o perigeu é fixo no espaço celeste de acordo com Galileu Galilei.",
                "O avanço apsidal é causado pelo peso dos oceanos e independe da gravidade exercida pelo Sol."
            ],
            "A",
            r"Física e cinemática do avanço apsidal induzido pelo Sol: Em um campo gravitacional newtoniano puramente kepleriano de dois corpos pontuais ($1/r^2$), as órbitas fechadas são elipses estáticas com vetor de Runge-Lenz rigorosamente conservado. Contudo, o sistema Terra-Lua é continuamente perturbado pela imensa gravidade do Sol. A componente perturbadora radial da gravidade solar enfraquece a atração líquida efetiva da Terra quando a Lua está em conjunção ou oposição, fazendo com que a força gravitacional resultante decaia ligeiramente mais devagar que $1/r^2$. Por conseguinte, a órbita não se fecha exatamente em $360^\circ$: a cada revolução sideral ($27{,}32 \text{ dias}$), o perigeu da elipse desloca-se progradualmente cerca de $+3^\circ$ para a frente no espaço inercial. Para a elipse completar uma revolução completa de $360^\circ$ ($\Delta \theta_{\text{aps}} = 2\pi$), decorre um período de $T_{\text{aps}} = \frac{360^\circ}{3^\circ/\text{mês}} \approx 8{,}85 \text{ anos}$ ($3.232 \text{ dias}$).",
            r"Dedução do Mês Anomalístico e do ciclo de Superluas: 1) *O acréscimo temporal no Mês Anomalístico:* Como o perigeu move-se para a frente, quando a Lua completa uma volta inercial de $360^\circ$ em relação às estrelas fixas (Mês Sideral $= 27{,}32166 \text{ dias}$), o ponto do perigeu já avançou alguns graus. A Lua precisa viajar mais tempo ($\Delta t \approx 0{,}23 \text{ dia} \approx 5{,}5 \text{ horas}$) para reencontrar o perigeu móvel. Logo, o Mês Anomalístico é $T_{\text{anom}} \approx 27{,}32166 + 0{,}23289 = 27{,}55455 \text{ dias}$. 2) *O ciclo de batimento da Superlua:* Uma 'Superlua' define-se astronomicamente como a coincidência entre a fase de Lua Cheia e a passagem da Lua pelo perigeu orbital (máximo diâmetro angular e máximo brilho aparente). A frequência com que esses dois eventos independentes entram em fase de batimento é dada pela diferença das frequências: $f_{\text{bat}} = \frac{1}{T_{\text{anom}}} - \frac{1}{T_{\text{sin}}} = \frac{1}{27{,}55455} - \frac{1}{29{,}53059} \approx 0{,}036292 - 0{,}033863 = 0{,}002429 \text{ dias}^{-1}$. O período de recorrência da Superlua é o inverso dessa frequência: $T_{\text{Superlua}} = \frac{1}{0{,}002429} \approx 411{,}7 \text{ a } 413 \text{ dias} \approx 1 \text{ ano civil e } 1{,}5 \text{ mês}$. Em termos de ciclos sinódicos inteiros: $14 \text{ Meses Sinódicos} = 14 \times 29{,}53059 \approx 413{,}4 \text{ dias}$ e $15 \text{ Meses Anomalísticos} = 15 \times 27{,}55455 \approx 413{,}3 \text{ dias}$. A cada 14 lunações (cerca de 1 ano e 48 dias), a Lua Cheia reencontra o perigeu com precisão matemática, gerando as maiores luas cheias aparentes do ano."
        ),
        (
            r"O 'Ciclo Metônico' de 19 anos solares é a fundação matemática de quase todos os grandes calendários lunissolares da humanidade (como o calendário hebraico, o calendário ático ateniense e o cômputo da Páscoa). Ele baseia-se na constatação empírica de que 19 Anos Trópicos solares equivalem a quase perfeitamente um número inteiro de Meses Sinódicos ($235 \text{ Meses Sinódicos}$). Calcule analiticamente a diferença temporal acumulada (em horas e minutos) entre 19 Anos Trópicos ($19 \times 365{,}2422 \text{ dias}$) e 235 Meses Sinódicos ($235 \times 29{,}53059 \text{ dias}$), explicando como esse ciclo permitiu criar calendários lunissolares estáveis mediante a inserção sistemática de 7 meses embolísmicos (intercalares) distribuídos estrategicamente ao longo dos 19 anos.",
            [
                r"A duração de 19 anos trópicos é de $6.939{,}60 \text{ dias}$ e 235 meses sinódicos totalizam $6.939{,}69 \text{ dias}$, com discrepância de apenas cerca de 2 horas e 10 minutos após quase duas décadas; essa harmonia permite sincronizar as fases da Lua com as estações do ano solares inserindo 7 anos com 13 meses intercalares no período de 19 anos.",
                "A discrepância é de cem dias por ano tornando o ciclo metônico inútil para fins de agricultura.",
                "O ciclo metônico foi inventado para prever terremotos submarinos no mar Mediterrâneo.",
                "Os 19 anos solares equivalem a exatamente 100 meses lunares no calendário juliano.",
                "A introdução de meses intercalares foi banida da matemática por violar a teoria da relatividade."
            ],
            "A",
            r"A aritmética do Ciclo Metônico de 19 anos: Descoberto pelo astrônomo ateniense Méton de Atenas em 432 a.C. (e já conhecido previamente pelos astrônomos da Babilônia), o ciclo busca solucionar o dilema primordial da cronologia: o Ano Solar (que rege as quatro estações da agricultura) e o Mês Lunar (que rege as festividades e contagem visual dos dias) são incomensuráveis. Um ano de 12 meses lunares possui apenas $12 \times 29{,}53059 \approx 354{,}37 \text{ dias}$, acumulando um déficit sazonal crônico de cerca de 11 dias em relação ao ano solar de 365,24 dias. Sem compensação, o calendário lunar puro (como o islâmico) recua cerca de 11 dias a cada ano em relação às estações climáticas.",
            r"Cálculo numérico da comensurabilidade e a inserção dos 7 meses embolísmicos: Calculando os dois períodos cósmicos com alta precisão astronômica: 1) $19 \text{ Anos Trópicos} = 19 \times 365{,}242190 \text{ dias} = 6.939{,}6016 \text{ dias}$; 2) $235 \text{ Meses Sinódicos} = 235 \times 29{,}530588 \text{ dias} = 6.939{,}6882 \text{ dias}$. Subtraindo os dois valores: $\Delta t = 6.939{,}6882 - 6.939{,}6016 = 0{,}0866 \text{ dia}$. Convertendo a fração para horas e minutos: $0{,}0866 \times 24 \text{ horas} \approx 2{,}08 \text{ horas} \approx 2 \text{ horas e } 5 \text{ minutos}$. Após 19 anos solares inteiros, as fases da Lua retornam para exatamente as mesmas datas do calendário civil solar com um desvio cumulativo de apenas cerca de duas horas (o ciclo leva mais de 219 anos para acumular o erro de um único dia inteiro!). Para acomodar esses 235 meses dentro de 19 anos civis: como $19 \times 12 = 228 \text{ meses normais}$, sobram exatamente $235 - 228 = 7 \text{ meses adicionais}$. Os astrônomos metônicos intercalaram esses 7 'meses embolísmicos' (como o mês de Adar II no calendário hebraico) nos anos 3, 6, 8, 11, 14, 17 e 19 do ciclo. Essa genial engenharia matemática manteve as fases da Lua perfeitamente ancoradas às colheitas de primavera e equinócios solares por milênios de civilização humana."
        ),
        (
            r"Os chamados 'Eclipses Solares Híbridos' (ou anulares-totais) constituem uma das manifestações geométricas mais espetaculares da mecânica celeste no novilúnio. Durante a passagem da sombra da Lua pela Terra ao longo da faixa de centralidade, o eclipse inicia-se como anular no nascer do Sol, transiciona suavemente para um eclipse total ao meio-dia e retorna para a fase anular no pôr do Sol. Pela ótica geométrica dos cones de umbra e antumbra combinada à esfericidade do globo terrestre, qual é a explicação física precisa para essa transição híbrida ao longo do caminho da sombra?",
            [
                r"O comprimento do cone de umbra da Lua é quase exatamente igual à distância Terra-Lua naquele instante; a curvatura esférica da Terra faz a superfície subir ao encontro da Lua ao meio-dia alcançando o vértice da umbra (eclipse total), enquanto no início e fim da faixa a superfície terrestre recua no espaço ficando além da umbra, onde o observador é atingido pela antumbra (eclipse anular).",
                "O Sol reduz seu tamanho físico pela metade ao meio-dia voltando a expandir-se no pôr do sol.",
                "A Lua para de girar e divide-se em dois discos transparentes durante os eclipses híbridos equatoriais.",
                "A atmosfera terrestre absorve toda a luz solar ao meio-dia transformando qualquer anel em escuridão total.",
                "O eclipse híbrido decorre de ilusões ópticas causadas por miragens no deserto do Saara."
            ],
            "A",
            r"Geometria comparativa dos cones de umbra e antumbra: O comprimento do cone de sombra umbral projetado pela Lua no espaço é dado pela semelhança de triângulos solares: $L_{\text{umbra}} = d_{\text{TL}} \cdot \frac{R_{\text{Lua}}}{R_{\text{Sol}} - R_{\text{Lua}}}$. Como o diâmetro aparente da Lua ($~31'$) e o do Sol ($~32'$) são quase rigorosamente idênticos no céu terrestre, o comprimento da umbra oscila em torno de $373.000 \text{ km}$ a $380.000 \text{ km}$. Nos eclipses híbridos, a distância da Lua ao centro da Terra coincide de forma quase milimétrica com o ápice do cone de umbra ($d_{\text{TL}} \approx L_{\text{umbra}}$). Além do vértice do cone convergente de umbra, os raios solares divergem formando o cone de *antumbra*, no qual o disco da Lua é ligeiramente menor que o disco solar, projetando o anel de fogo característico do eclipse anular.",
            r"O efeito da curvatura da geosfera na transição anular-total: O planeta Terra não é um anteparo plano, mas sim uma esfera de raio $R_{\text{Terra}} \approx 6.371 \text{ km}$. No início da faixa de totalidade (no amanhecer local) e no término da faixa (no crepúsculo vespertino), o feixe de sombra atinge a Terra de forma altamente oblíqua e tangencial. Devido à curvatura esférica do planeta, a superfície nesses pontos extremos está mais afastada do centro da Lua por uma distância de até $6.371 \text{ km}$ em relação ao ponto subsolar equatorial. Nesses trechos extremos, a superfície da Terra fica além do vértice da umbra: o solo é varrido pela *antumbra*, e os observadores contemplam um eclipse anular. Conforme o movimento orbital projeta a sombra em direção ao zênite central ao meio-dia solar, o ponto da superfície 'ergue-se' em direção à Lua no espaço tridimensional. Essa aproximação de alguns milhares de quilômetros é suficiente para interceptar o cone de sombra antes que ele termine no vértice: o ponto é mergulhado na ponta da *umbra verdadeira*, e os observadores desfrutam de um breve e majestoso eclipse total com visão da coroa solar, antes que a curvatura volte a recuar no horizonte poente, retornando à antumbra."
        )
    ]

    # Processa as 20 questões básicas
    for i, (enunciado, alts, gab, exp) in enumerate(basicas, 1):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF05CI12 | dificuldade: basico | objeto: periodicidade-formas-aparentes-fases-lua -->")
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
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF05CI12 | dificuldade: intermediario | objeto: periodicidade-formas-aparentes-fases-lua -->")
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
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF05CI12 | dificuldade: dificil | objeto: periodicidade-formas-aparentes-fases-lua -->")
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
    lines.append("- BOCZKO, Roberto. Conceitos de Astronomia. São Paulo: Edgard Blücher, 1984.")
    lines.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC/SEB, 2018.")
    lines.append("- FRAKNOI, Andrew; MORRISON, David; WOLFF, Sidney C. Astronomy. Houston: OpenStax - Rice University, 2016.")
    lines.append("- HORVATH, Jorge Ernesto. O ABC da Astronomia e Astrofísica. São Paulo: Livraria da Física, 2008.")
    lines.append("- OLIVEIRA FILHO, Kepler de Souza; SARAIVA, Maria de Fátima Oliveira. Astronomia e Astrofísica. 3. ed. São Paulo: Livraria da Física, 2014.")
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

# -*- coding: utf-8 -*-
"""
Script gerador da lista de 60 exercícios do Capítulo 09 de Ciências do 5º Ano.
Habilidade BNCC: EF05CI11
Objeto: Movimento de rotação da Terra e movimento aparente dos astros
"""

import sys
import subprocess

def main():
    tmp = "temp_draft.md"
    dest = "content/fundamental-1/5-ano/ciencias/cap-09-rotacao-terra-movimento-aparente/ebooks/ef05ci11-exercicios.md"

    lines = []
    # Frontmatter
    lines.append("---")
    lines.append('série: "5º Ano do Ensino Fundamental"')
    lines.append('disciplina: "Ciências"')
    lines.append('objeto_de_conhecimento: "Movimento de rotação da Terra e movimento aparente dos astros"')
    lines.append('habilidades: "EF05CI11"')
    lines.append('ebook_fonte: "content/fundamental-1/5-ano/ciencias/cap-09-rotacao-terra-movimento-aparente/ebooks/ef05ci11.md"')
    lines.append('total_exercicios: 60')
    lines.append('distribuicao:')
    lines.append('  basico: 20')
    lines.append('  intermediario: 20')
    lines.append('  dificil: 20')
    lines.append("---")
    lines.append("")
    lines.append("# Exercícios: Rotação da Terra e Movimento Aparente dos Astros")
    lines.append("")
    lines.append("## Nível Básico (Questões 1-20)")
    lines.append("")

    basicas = [
        (
            "Em qual sentido o planeta Terra gira em torno de seu próprio eixo imaginário de rotação?",
            ["De Oeste para Leste.", "De Leste para Oeste.", "Do Polo Norte para o Polo Sul.", "Do Polo Sul para o Polo Norte.", "De cima para baixo em linha reta."],
            "A",
            "A Terra executa sua rotação axial de Oeste para Leste, o que produz a ilusão de movimento dos astros de Leste para Oeste."
        ),
        (
            "Qual fenômeno astronômico cotidiano essencial é provocado diretamente pelo movimento de rotação da Terra?",
            ["A sucessão alternada dos dias e das noites.", "A ocorrência das quatro estações do ano.", "A mudança das fases da Lua a cada sete dias.", "O surgimento de eclipses solares anuais.", "O aquecimento global dos oceanos."],
            "A",
            "A rotação expõe sucessivamente diferentes faces do globo terrestre à luz solar a cada 24 horas, gerando o dia e a noite."
        ),
        (
            "Identifique a direção cardinal no horizonte em que o Sol aparenta nascer no início de todas as manhãs:",
            ["Leste (Oriente).", "Oeste (Ocidente).", "Norte geográfico.", "Sul geográfico.", "Zênite absoluto."],
            "A",
            "Devido à rotação terrestre de Oeste para Leste, todos os astros celestes aparentam despontar no horizonte Leste."
        ),
        (
            "Como é chamado o antigo instrumento astronômico formado por uma haste vertical fixada no solo cuja sombra varia ao longo do dia?",
            ["Gnômon.", "Telescópio refrator.", "Bússola magnética.", "Termômetro a laser.", "Higrômetro digital."],
            "A",
            "O gnômon é a mais ancestral ferramenta astronômica humana, permitindo medir o tempo solar pela posição e tamanho de sua sombra."
        ),
        (
            "Em que momento do dia a sombra projetada pelo gnômon atinge seu menor comprimento em qualquer local ensolarado?",
            ["No meio-dia solar local.", "Ao nascer do Sol às seis da manhã.", "No meio da tarde por volta das quinze horas.", "Exatamente à meia-noite.", "No crepúsculo logo após o pôr do Sol."],
            "A",
            "No meio-dia solar, o Sol atinge sua altitude máxima diária no céu (culminação), projetando a sombra mais curta do dia."
        ),
        (
            "Quanto tempo dura aproximadamente um ciclo completo de rotação da Terra em relação ao Sol (um Dia Solar Médio)?",
            ["24 horas.", "12 horas.", "365 dias.", "30 dias.", "48 horas."],
            "A",
            "O dia solar civil médio, regulado pelos relógios cotidianos, tem a duração padronizada de exatamente 24 horas."
        ),
        (
            "Por qual motivo prático as pessoas que vivem na superfície da Terra não sentem o planeta girar a mais de 1.600 km/h no Equador?",
            ["Porque a atmosfera, os edifícios e os próprios seres humanos movem-se juntos na mesma velocidade sem solavancos ou atrito externo.", "Porque o planeta Terra é completamente plano e está ancorado no fundo do mar.", "Porque a rotação da Terra é interrompida durante todas as horas do dia.", "Porque o ar do espaço cósmico empurra o solo para mantê-lo totalmente estático.", "Porque a força dos ventos sopra em sentido contrário cancelando a velocidade."],
            "A",
            "Como nos deslocamos solidários à Terra em velocidade praticamente constante e sem acelerações bruscas, não sentimos a inércia do movimento."
        ),
        (
            "Qual experimento histórico célebre realizado em Paris em 1851 comprovou pela primeira vez a rotação da Terra usando um pêndulo gigante?",
            ["O Pêndulo de Foucault.", "A Balança de Cavendish.", "O Tubo de Newton.", "A Luneta de Galileu.", "O Prisma de Newton."],
            "A",
            "Léon Foucault demonstrou a rotação terrestre no Panteão de Paris pela rotação aparente do plano de oscilação de um pêndulo livre."
        ),
        (
            "Na astrofotografia de longa exposição noturna apontada para o polo celeste, por que as estrelas aparecem como arcos circulares luminosos concêntricos?",
            ["Porque a câmera fotográfica gira junto com a crosta da Terra enquanto o obturador capta a luz das estrelas ao longo das horas.", "Porque as estrelas giram em círculos no espaço cósmico presas por cordas de plasma.", "Porque a lente do telescópio entorta a luz em círculos devido ao calor do tripé.", "Porque a Lua puxa todas as estrelas com gravidade forçando-as a dançar em círculos.", "Porque os satélites de telecomunicações desenham círculos de laser no céu noturno."],
            "A",
            "As trilhas estelares (*star trails*) registram o rastro do movimento de rotação do solo terrestre em que a câmera fotográfica está apoiada."
        ),
        (
            "Em relação ao movimento diurno do Sol no céu, aponte a afirmação cientificamente correta:",
            ["O Sol está aproximadamente em repouso no centro do Sistema Solar e seu movimento no céu é apenas aparente.", "O Sol voa pelo céu batendo asas atômicas da direção leste para a direção oeste.", "O Sol gira em volta da Terra uma vez a cada 12 horas porque é muito mais leve que o nosso planeta.", "O Sol apaga sua chama nuclear ao meio-dia e acende uma nova chama na manhã seguinte.", "O Sol viaja puxado por cometas invisíveis que cruzam a atmosfera superior todos os dias."],
            "A",
            "O movimento diurno do astro-rei é uma ilusão de óptica cinemática decorrente da rotação axial real do globo terrestre."
        ),
        (
            "A divisão do globo terrestre em 24 faixas horárias longitudinais mundiais é denominada pelo termo:",
            ["Fusos horários.", "Paralelos térmicos.", "Trópicos de rotação.", "Equador celeste.", "Zênites locais."],
            "A",
            "Como a circunferência da Terra tem 360 graus e o dia tem 24 horas, cada fuso horário abrange 15 graus de longitude ($360^\circ / 24 = 15^\circ$)."
        ),
        (
            "Quando é exatamente meio-dia ensolarado na cidade de Brasília, no Brasil, o que está acontecendo no Japão, que fica no lado oposto do globo?",
            ["É meia-noite e o Japão encontra-se no período da escuridão noturna.", "É exatamente meio-dia com o Sol a pino brilhando em Tóquio.", "É inverno com neve caindo sem parar em todas as cidades japonesas.", "O Japão para de girar até que o Brasil termine seu dia ensolarado.", "O céu do Japão fica roxo devido à ausência total de atmosfera."],
            "A",
            "Por ser uma esfera iluminada de um lado pelo Sol, o lado diametralmente oposto da Terra encontra-se na sombra noturna (meia-noite)."
        ),
        (
            "Qual cientista e astrônomo polonês do século XVI propôs formalmente o modelo heliocêntrico, no qual a Terra gira sobre si mesma e orbita o Sol?",
            ["Nicolau Copérnico.", "Aristóteles.", "Cláudio Ptolomeu.", "Albert Einstein.", "Alexander Fleming."],
            "A",
            "Nicolau Copérnico publicou em 1543 a teoria heliocêntrica, desafiando o geocentrismo ao postular a rotação e translação da Terra."
        ),
        (
            "Como se chama a força inercial gerada pela rotação da Terra que desvia massas de ar e correntes marinhas para a esquerda no Hemisfério Sul?",
            ["Efeito Coriolis.", "Força gravitacional de maré.", "Empuxo hidrostático de Arquimedes.", "Pressão atmosférica de Torricelli.", "Atrito de rolamento mecânico."],
            "A",
            "O Efeito Coriolis é uma aceleração inercial aparente em referenciais em rotação que desvia os ventos e ciclones na Terra."
        ),
        (
            "Ao amanhecer, para qual direção cardinal a sombra de uma pessoa ou de um poste aponta no solo?",
            ["Para o Oeste.", "Para o Leste.", "Para o Norte.", "Para o Sul.", "Para cima em direção às nuvens."],
            "A",
            "Como a luz do Sol que nasce vem do Leste, a sombra oposta projeta-se invariavelmente em direção ao Oeste."
        ),
        (
            "No período da tarde, conforme o Sol declina rumo ao poente no Oeste, o que ocorre com o tamanho da sombra do gnômon?",
            ["A sombra alonga-se progressivamente apontando em direção ao Leste.", "A sombra encolhe até sumir completamente do chão da escola.", "A sombra transforma-se em um círculo perfeito parado embaixo da haste.", "A sombra sobe pelas paredes flutuando no ar quente.", "A sombra inverte de cor tornando-se branca fosforescente."],
            "A",
            "Conforme a altitude solar diminui à tarde, a geometria dos raios faz a sombra crescer em comprimento, apontando para o Leste."
        ),
        (
            "Qual é a inclinação aproximada do eixo imaginário de rotação da Terra em relação à perpendicular ao plano de sua órbita?",
            ["Cerca de 23,5 graus.", "Exatamente zero graus.", "Noventa graus perpendiculares.", "Cento e oitenta graus invertidos.", "Quarenta e cinco graus exatos."],
            "A",
            "O eixo terrestre apresenta inclinação média de 23,5 graus, fundamental para a dinâmica das estações e variação do fotoperíodo."
        ),
        (
            "Como é chamado o antigo modelo cosmológico que afirmava erroneamente que a Terra estava fixa e que todos os astros giravam ao seu redor?",
            ["Modelo Geocêntrico.", "Modelo Heliocêntrico.", "Teoria da Relatividade.", "Mecânica Quântica.", "Teoria Celular."],
            "A",
            "O geocentrismo defendido por Ptolomeu e Aristóteles colocava a Terra imóvel no centro do cosmo, superado pela ciência moderna."
        ),
        (
            "Considerando a velocidade angular de rotação do globo terrestre, qual fração de ângulo a superfície do planeta percorre a cada 60 minutos de tempo civil?",
            ["15 graus por hora.", "360 graus por hora.", "1 grau por hora.", "90 graus por hora.", "180 graus por hora."],
            "A",
            "Dividindo 360 graus por 24 horas, obtém-se a velocidade angular média de rotação planetária de exatamente 15 graus a cada hora."
        ),
        (
            "Qual o papel biológico desempenhado pelo ciclo diário de rotação sobre os seres vivos, conhecido como ritmo circadiano?",
            ["Regula os ciclos de vigília, sono, metabolismo celular e secreção hormonal a cada 24 horas.", "Impede que os animais envelheçam com o passar dos anos.", "Faz com que os vegetais realizem fotossíntese exclusivamente durante a noite escura.", "Faz os ossos dos mamíferos diminuírem de tamanho todas as tardes.", "Congela o sangue dos répteis durante as horas de sol quente."],
            "A",
            "O ritmo circadiano sincroniza a fisiologia de plantas e animais com o ciclo natural de claro e escuro estabelecido pela rotação."
        )
    ]

    intermediarias = [
        (
            "Ao observar o movimento das sombras de um gnômon durante um dia inteiro de céu aberto em uma cidade no sul do Brasil (ao sul do Trópico de Capricórnio), nota-se que a ponta da sombra descreve uma curva suave e nunca desaparece ao meio-dia. A razão física para a sombra nunca sumir por completo nessa região geográfica é:",
            [
                "Nessa latitude extratropical, o Sol nunca atinge o zênite absoluto (90° de altitude), culminando sempre ligeiramente inclinado ao Norte e mantendo uma sombra mínima voltada para o Sul.",
                "O gnômon foi fincado de forma inclinada por erro dos estudantes durante a medição.",
                "A atmosfera da Terra absorve toda a luz solar impedindo que os raios toquem o solo ao meio-dia.",
                "A rotação da Terra desacelera ao meio-dia fazendo com que a luz solar faça uma curva no ar.",
                "A sombra só desaparece em cidades que possuem mais de dez milhões de habitantes."
            ],
            "A",
            "O Sol atinge o Zênite (90°) apenas na faixa intertropical; ao sul do Trópico de Capricórnio, o Sol culmina ao Norte e a sombra sempre aponta para o Sul."
        ),
        (
            "Em relação à velocidade linear tangencial de rotação da Terra, um ponto localizado sobre a linha do Equador desloca-se a cerca de $1.670 \text{ km/h}$, enquanto uma base científica instalada exatamente sobre o Polo Sul geográfico possui velocidade linear tangencial praticamente nula ($0 \text{ km/h}$). Essa grande discrepância de velocidades lineares explica-se porque:",
            [
                "O raio da circunferência descrita pela rotação diária é máximo no Equador ($R \approx 6.378 \text{ km}$) e diminui com o cosseno da latitude até convergir para zero no ponto sobre o eixo polar.",
                "A Terra é feita de borracha elástica que estica no equador e encolhe nos polos durante o dia.",
                "O Polo Sul não faz parte do planeta Terra, sendo um pedaço da Lua que caiu no oceano antártico.",
                "A gravidade no equador é dez vezes menor permitindo que as cidades voem mais rápido.",
                "Os ventos equatoriais empurram a terra sólida para fazê-la rodar mais velozmente."
            ],
            "A",
            "A velocidade linear é $v = \omega \cdot R \cos(\phi)$; no equador o raio de giro é máximo e no polo o observador apenas gira sobre o próprio eixo."
        ),
        (
            "Um passageiro em um vagão de trem que se desloca em linha reta a uma velocidade constante de 100 km/h joga uma maçã verticalmente para cima dentro do vagão fechado. A maçã sobe e cai exatamente de volta na palma de sua mão. Como esse experimento cotidiano de mecânica ilustra por que não sentimos a velocidade da rotação da Terra?",
            [
                "A maçã compartilha a mesma velocidade horizontal inercial do trem e do passageiro; da mesma forma, todos os objetos e a atmosfera na Terra compartilham a velocidade inercial de rotação planetária.",
                "O trem para de andar no ar no milissegundo exato em que a maçã sai da mão do passageiro.",
                "A maçã é atraída pela pele do passageiro através de forças de eletricidade estática pura.",
                "O ar de dentro do trem possui gravidade zero fazendo os objetos flutuarem sem peso.",
                "Esse fenômeno só ocorre se o trem estiver andando em marcha a ré sobre trilhos de madeira."
            ],
            "A",
            "Pelo princípio da inércia galileana, objetos em movimento uniforme retilíneo compartilham a velocidade do referencial, mantendo sua trajetória interna."
        ),
        (
            "No experimento do Pêndulo de Foucault montado no Panteão de Paris (Latitude cerca de $48{,}8^\circ \text{ Norte}$), os espectadores observaram que o plano de oscilação do pêndulo parecia girar no sentido horário cerca de 11 graus a cada hora. Se esse mesmo experimento fosse montado exatamente sobre o Polo Norte geográfico da Terra (Latitude $90^\circ \text{ Norte}$), qual seria a velocidade de rotação do plano aparente do pêndulo?",
            [
                "Completaria uma rotação inteira de 360 graus em exatamente 24 horas siderais, girando a uma taxa de 15 graus por hora.",
                "Permaneceria completamente imóvel sem girar nenhum grau ao longo de todo o ano civil.",
                "Giraria dez vezes mais rápido completando uma volta a cada trinta minutos de relógio.",
                "Oscilaria em zigue-zague aleatório porque a gravidade no polo norte não tem direção fixa.",
                "O pêndulo pararia de balançar instantaneamente devido ao congelamento do fio de aço."
            ],
            "A",
            "No polo ($\phi = 90^\circ$), o plano oscilatório inercial fica fixo no espaço e a Terra gira por baixo dele a $15^\circ/\text{h}$, completando $360^\circ$ em 24h."
        ),
        (
            "Por que os ciclones tropicais, furacões e tufões giram em sentido anti-horário no Hemisfério Norte, mas giram sistematicamente em sentido horário no Hemisfério Sul?",
            [
                "Devido à deflexão inercial do Efeito Coriolis, que desvia os ventos que convergem para o centro de baixa pressão para a direita no norte e para a esquerda no sul.",
                "Porque os oceanos do norte são mais salgados e forçam as correntes marítimas a girar para trás.",
                "Porque a Lua gira ao redor da Terra no sentido horário apenas sobre a América do Sul.",
                "Porque o campo magnético da Terra inverte de polaridade a cada troca de hemisfério geográfico.",
                "Porque os furacões são empurrados pelos aviões comerciais que decolam dos aeroportos boreais."
            ],
            "A",
            "O gradiente de pressão atrai o ar para o centro da tempestade; a aceleração de Coriolis desvia os ventos, organizando a rotação em sentidos opostos por hemisfério."
        ),
        (
            "Dois amigos decidem conversar por videoconferência: Marcelo está em Manaus (Fuso horário UTC-4) e Beatriz está em Londres, na Inglaterra (Fuso horário UTC 0). Se em Londres o relógio de Beatriz marcar exatamente 15 horas da tarde, que horas marcará o relógio de Marcelo em Manaus no mesmo instante?",
            [
                "11 horas da manhã do mesmo dia.",
                "19 horas da noite do mesmo dia.",
                "15 horas da tarde do dia seguinte.",
                "7 horas da manhã da madrugada anterior.",
                "Meia-noite em ponto."
            ],
            "A",
            "Como Manaus está 4 horas a oeste de Londres ($UTC-4$), subtraem-se 4 horas do horário de Londres: $15\text{h} - 4\text{h} = 11\text{h}$ da manhã."
        ),
        (
            "Ao analisar um relógio de sol vertical fixado na parede de uma igreja antiga voltada para o Norte na Europa, um estudante aprende que o relógio funciona perfeitamente há séculos sem engrenagens, pilhas ou motores elétricos. O 'motor' físico invisível que move a sombra desse relógio com precisão ininterrupta é:",
            [
                "O momento angular e a conservação da rotação contínua da massa do planeta Terra em torno de seu próprio eixo no vácuo espacial.",
                "O calor gerado pelas pedras da parede que empurra a sombra com correntes de convecção térmica.",
                "A passagem das nuvens que puxam o gnômon com eletricidade estática acumulada.",
                "A maré dos oceanos que balança as paredes da igreja para os lados a cada hora cheia.",
                "A queima de oxigênio na atmosfera que produz raios magnéticos invisíveis no pátio."
            ],
            "A",
            "A conservação do momento angular de rotação da Terra assegura a velocidade angular uniforme que move as sombras solares de maneira ininterrupta."
        ),
        (
            "Por que os lançamentos de foguetes espaciais com satélites que entrarão em órbita equatorial (como os lançamentos da base de Alcântara no Maranhão ou de Cabo Canaveral nos EUA) são realizados preferencialmente no sentido para o Leste (direção oriental)?",
            [
                "Para aproveitar a velocidade linear de rotação da própria Terra como impulso adicional gratuito, economizando milhares de litros de combustível do foguete.",
                "Porque o Leste é a direção onde a gravidade da Terra não existe permitindo flutuar no vácuo.",
                "Porque os motores dos foguetes precisam da luz do Sol nascente para ligar as turbinas químicas.",
                "Porque as leis da aviação espacial proíbem decolar contra as nuvens de chuva ocidentais.",
                "Para evitar que o foguete colida contra a Lua que fica sempre estacionada no horizonte Oeste."
            ],
            "A",
            "Lançar para o Leste aproveita a velocidade tangencial de rotação da Terra ($\sim 1.670 \text{ km/h}$ no equador), injetando velocidade inicial gratuita na órbita."
        ),
        (
            "Em relação à 'Linha Internacional de Mudança de Data', situada aproximadamente sobre o meridiano de 180 graus no meio do Oceano Pacífico, o que ocorre com o calendário civil de um viajante a bordo de um navio que cruza essa linha navegando do Leste para o Oeste?",
            [
                "Ele deve adiantar a folha do seu calendário em exatamente um dia inteiro (avança 24 horas no tempo civil).",
                "Ele deve atrasar o calendário em um dia inteiro voltando para o dia de ontem.",
                "Ele deve quebrar seu relógio porque o tempo deixa de correr no meio do oceano Pacífico.",
                "Ele viaja no tempo voltando para o ano de nascimento de seus bisavós.",
                "Ele não sofre nenhuma alteração mantendo exatamente o mesmo dia e mês sem alterações."
            ],
            "A",
            "Ao cruzar a Linha de Data de Leste para Oeste, cruza-se do fuso mais atrasado para o mais adiantado, adiantando o calendário em 24 horas (um dia civil)."
        ),
        (
            "Qual é a diferença fundamental entre o 'Dia Sideral' (23h 56min 04s) e o 'Dia Solar Médio' (24h 00min 00s) e qual movimento orbital da Terra é responsável por essa defasagem de cerca de 4 minutos diários?",
            [
                "O dia sideral mede o giro de 360° em relação às estrelas distantes; a translação da Terra ao redor do Sol força o planeta a girar cerca de 1 grau a mais para completar o dia solar.",
                "O dia sideral ocorre apenas no inverno e o dia solar ocorre exclusivamente nos meses de verão.",
                "O dia solar é medido com relógios de pilha e o dia sideral é medido com ampulhetas de areia fina.",
                "A defasagem de 4 minutos é provocada pelo atrito das marés da Lua com as montanhas continentais.",
                "Não existe diferença entre eles sendo apenas um erro de digitação dos astrônomos antigos."
            ],
            "A",
            "O avanço de ~1° da Terra em sua órbita ao redor do Sol durante o dia exige cerca de 4 minutos de rotação adicional para realinhar o observador com o Sol."
        ),
        (
            "Em um experimento escolar com uma lanterna fixa representando o Sol e uma bola de isopor com um palito espetado girando de Oeste para Leste representando a Terra, um alfinete fincado na bola entra na parte iluminada e depois passa para a sombra. Esse modelo concreto demonstra visualmente:",
            [
                "Como a rotação de uma esfera opaca sob iluminação direcional gera continuamente a transição entre o dia claro e a noite escura.",
                "Como as estrelas explodem no espaço quando a temperatura da Terra atinge cem graus Celsius.",
                "Como a Lua se transforma em queijo quando cruza a órbita do planeta Marte.",
                "Como o calor da lanterna derrete o isopor demonstrando o derretimento do Polo Norte.",
                "Que a Terra é uma placa plana sustentada por quatro elefantes cósmicos gigantescos."
            ],
            "A",
            "A simulação com fonte luminosa e esfera opaca em rotação ilustra com clareza intuitiva a geometria do fotoperíodo e da sombra noturna."
        ),
        (
            "Por que os astrônomos que operam grandes observatórios astronômicos no solo precisam equipar as montagens de seus telescópios com motores de rastreamento sideral (motores de passo sincronizados)?",
            [
                "Para girar o telescópio no sentido oposto à rotação da Terra a uma taxa de 15 graus por hora, mantendo o astro centralizado no campo de visão durante longas exposições.",
                "Para resfriar o espelho do telescópio com ventiladores elétricos para evitar queimaduras na retina.",
                "Para limpar a poeira que cai das estrelas sobre a lente do instrumento durante a noite.",
                "Para enviar sinais de rádio para as constelações informando que o telescópio está ligado.",
                "Para impedir que a gravidade da Terra puxe o telescópio para dentro do chão da montanha."
            ],
            "A",
            "Como a Terra gira a $15^\circ/\text{h}$, qualquer astro sairia do campo visual em segundos; a montagem motorizada anula a rotação terrestre com precisão."
        ),
        (
            "Durante a Era Medieval europeia, um dos principais argumentos dos defensores do geocentrismo contra a rotação da Terra era: 'Se a Terra girasse a velocidades tão altas, uma pedra solta do alto de uma torre cairia muito atrás da torre, e não em sua base'. A falha lógica e física desse argumento geocêntrico foi desmascarada por Galileu Galilei demonstrando que:",
            [
                "A pedra no alto da torre já possui a mesma velocidade horizontal inercial de rotação da torre e do solo, caindo perfeitamente rente à sua base.",
                "A gravidade da torre atrai a pedra com fios magnéticos invisíveis puxando-a para a parede.",
                "As pedras medievais eram mais pesadas que o ar e não sofriam a rotação do solo terrestre.",
                "A Terra para de girar sempre que alguém solta uma pedra de uma janela alta.",
                "O ar atmosférico empurra a pedra para frente com a força exata de um ventilador mecânico."
            ],
            "A",
            "A inércia mantém a componente de velocidade tangencial da pedra idêntica à da torre durante a queda livre, caindo na vertical do referencial terrestre."
        ),
        (
            "Em relação ao chamado 'Sol da Meia-Noite', fenômeno no qual o Sol permanece acima da linha do horizonte durante 24 horas ininterruptas no verão polar, a explicação astronômica rigorosa envolve:",
            [
                "A inclinação de 23,5° do eixo de rotação da Terra que mantém a calota polar permanentemente voltada para os raios solares durante a estação estival.",
                "O fato de o Sol esquecer de se pôr devido ao calor excessivo acumulado nas geleiras polares.",
                "A presença de espelhos gigantes instalados no Polo Norte que refletem a luz da Lua.",
                "O desligamento do movimento de rotação do planeta durante os seis meses de verão.",
                "A colisão da Terra com uma nuvem de gás brilhante que ilumina o Polo Norte por mágica."
            ],
            "A",
            "A inclinação axial combinada à órbita faz com que regiões dentro dos círculos polares fiquem inteiramente na metade iluminada do globo no verão local."
        ),
        (
            "Como o estudo da rotação da Terra conecta-se diretamente com a Cronobiologia e a saúde mental de estudantes e trabalhadores modernos?",
            [
                "A alternância biológica natural de claro e escuro sincroniza a secreção de melatonina no cérebro; a exposição à iluminação artificial de telas durante a noite desregula esse ritmo biológico, provocando distúrbios de sono e fadiga crônica.",
                "A rotação do planeta produz ondas sonoras que acalmam as células cerebrais durante o sono.",
                "Dormir durante o dia impede que o corpo humano absorva a gravidade dos ossos da coluna.",
                "A luz do Sol durante a noite é necessária para que as crianças aprendam matemática dormindo.",
                "A Cronobiologia é uma crença astrológica que não possui qualquer vínculo com as células do corpo."
            ],
            "A",
            "O ciclo de rotação moldou a evolução do relógio molecular circadiano humano; desregulá-lo com poluição luminosa noturna afeta imunidade, humor e sono."
        ),
        (
            "Em relação ao conceito físico de 'Referencial Não Inercial', por que a superfície da Terra, a rigor, não é um referencial inercial estritamente perfeito para medições de altíssima precisão física?",
            [
                "Porque o movimento de rotação impõe uma aceleração centrípeta contínua sobre todos os corpos na superfície, gerando forças inerciais aparentes (centrífuga e Coriolis).",
                "Porque a Terra é oco por dentro e balança como um barco nas ondas do oceano cósmico.",
                "Porque a velocidade da Terra varia de zero a cem mil quilômetros por hora a cada dez minutos.",
                "Porque as montanhas deformam o tempo e o espaço de acordo com a teoria da relatividade geral.",
                "Porque a gravidade só funciona quando as pessoas estão deitadas no chão de costas."
            ],
            "A",
            "Sistemas em rotação sofrem aceleração centrípeta permanente, manifestando acelerações inerciais fictícias mensuráveis em dinâmica de fluidos e pêndulos."
        ),
        (
            "Se um astronauta a bordo da Estação Espacial Internacional (ISS), que orbita a Terra a cada 90 minutos a cerca de 400 km de altitude, olhar para o nosso planeta, ele testemunhará:",
            [
                "Cerca de 16 nasceres e pores do Sol a cada 24 horas terrestres, devido à rápida translação orbital da estação combinada à rotação da Terra sob ela.",
                "A Terra completamente estática e congelada no espaço sem nenhum movimento observável.",
                "O Sol girando em círculos apertados ao redor dos painéis solares da nave espacial.",
                "As cidades da Terra mudando de lugar no mapa a cada dez segundos de observação.",
                "A noite durando apenas dois segundos e o dia durando quarenta e oito horas seguidas."
            ],
            "A",
            "A órbita veloz da ISS ($\approx 27.600 \text{ km/h}$) cruza a fronteira dia/noite da Terra 16 vezes ao dia, gerando 16 alvoradas e crepúsculos a cada 24 horas."
        ),
        (
            "Como o movimento de rotação da Terra influenciou decisivamente a forma geométrica do nosso planeta ao longo de bilhões de anos desde a sua formação a partir de magma fluido?",
            [
                "A força centrífuga associada à rotação deformou o planeta em um esferoide oblato, gerando um alargamento na região equatorial e um achatamento nos polos.",
                "A rotação transformou a Terra em um cubo perfeito com seis faces quadradas idênticas.",
                "O giro contínuo afinou o planeta como uma panqueca plana sem espessura no centro.",
                "A rotação não produziu nenhuma deformação mecânica, mantendo a Terra como uma esfera lisa perfeita.",
                "A força da rotação empurrou todos os oceanos para a atmosfera formando as nuvens de chuva."
            ],
            "A",
            "A rotação induz uma protuberância equatorial centrífuga no manto e crosta, fazendo o raio equatorial superar o polar em cerca de 21 quilômetros."
        ),
        (
            "Em relação ao funcionamento de um 'Relógio de Sol Equatorial', como o seu mostrador deve ser posicionado no espaço para que a sombra do estilete gire a uma velocidade angular rigorosamente uniforme de 15 graus por hora ao longo de todo o dia?",
            [
                "O plano do mostrador deve ser montado paralelo ao plano do Equador da Terra e o estilete central deve apontar diretamente para o Polo Celeste.",
                "O mostrador deve ser colado na horizontal sobre o chão apontando para o pôr do Sol.",
                "A haste deve ser pendurada em uma corda elástica para que o vento a faça girar.",
                "O mostrador deve ser instalado dentro de uma sala fechada e iluminado com lâmpada LED.",
                "A placa do relógio deve ser inclinada em noventa graus na direção do planeta Marte."
            ],
            "A",
            "No relógio de sol equatorial, o gnômon é paralelo ao eixo de rotação da Terra e o mostrador é paralelo ao equador, garantindo graduação angular perfeitamente uniforme."
        ),
        (
            "Qual método prático e seguro pode ser utilizado por estudantes em uma escola para observar indiretamente o movimento aparente do Sol sem arriscar lesões irreversíveis na retina ocular?",
            [
                "Projetar a imagem do Sol através de uma câmara escura com orifício (orifício estenopeico) ou observar o deslocamento da sombra do gnômon sobre o solo.",
                "Olhar fixamente para o Sol ao meio-dia a olho nu sem piscar durante dez minutos.",
                "Usar óculos de sol convencionais de praia para encarar diretamente o disco solar.",
                "Olhar para o Sol através de um telescópio comum sem filtros solares profissionais certificados.",
                "Observar o reflexo do Sol em um espelho plano apontado diretamente para os olhos dos colegas."
            ],
            "A",
            "A projeção estenopeica em câmara escura ou o rastreamento da sombra do gnômon são métodos 100% seguros que evitam queimaduras e cegueira retiniana."
        )
    ]

    dificeis = [
        (
            r"A cinemática vetorial da rotação de um corpo rígido esferoidal como a Terra expressa a velocidade linear tangencial de qualquer ponto na superfície através do produto vetorial: $\vec{v} = \vec{\omega} \times \vec{r}$, cujo módulo escalar simplifica-se em $v(\phi) = \omega \cdot R_{\text{Terra}} \cdot \cos(\phi)$, onde $\omega$ é a velocidade angular de rotação do planeta, $R_{\text{Terra}} \approx 6.378 \text{ km}$ é o raio equatorial e $\phi$ é a latitude geográfica local. Sabendo que o período de rotação sideral é $T_{\text{sid}} \approx 86.164 \text{ s}$ ($23\text{h } 56\text{m } 04\text{s}$), calcule com rigor analítico: 1) a velocidade angular $\omega$ em radianos por segundo; 2) a velocidade linear tangencial de um observador na linha do Equador ($\phi = 0^\circ$); e 3) a velocidade linear de um observador na cidade de Curitiba ($\phi \approx -25{,}4^\circ$, sabendo que $\cos(25{,}4^\circ) \approx 0{,}903$).",
            [
                r"A velocidade angular é $\omega = \frac{2\pi}{86.164} \approx 7{,}292 \times 10^{-5} \text{ rad/s}$; no Equador a velocidade tangencial é $v(0^\circ) \approx 465 \text{ m/s} \approx 1.674 \text{ km/h}$; em Curitiba a velocidade tangencial reduz-se para $v(25{,}4^\circ) \approx 1.674 \times 0{,}903 \approx 1.512 \text{ km/h}$ (ou $\sim 420 \text{ m/s}$).",
                "A velocidade angular é de 100 rad/s e a velocidade tangencial em Curitiba é de zero quilômetros por hora porque a cidade é fria.",
                "No equador a velocidade é de 10 km/h e em Curitiba o solo se move para trás a uma velocidade de 500 metros por minuto.",
                "A velocidade da Terra é igual à velocidade da luz em todas as latitudes de acordo com a relatividade restrita.",
                "O cálculo resulta em velocidade nula demonstrando que a rotação da Terra é uma ilusão matemática sem base empírica."
            ],
            "A",
            r"Dedução da velocidade angular de rotação planetária: A Terra completa uma rotação axial de $2\pi \text{ radianos}$ ($360^\circ$) durante um Dia Sideral ($T_{\text{sid}} = 86.164{,}1 \text{ segundos}$). A velocidade angular média $\omega$ é constante para qualquer partícula do corpo rígido planetário: $\omega = \frac{2\pi}{T_{\text{sid}}} = \frac{6{,}2831853}{86.164{,}1 \text{ s}} \approx 7{,}292115 \times 10^{-5} \text{ radianos por segundo}$.",
            r"Cálculo das velocidades lineares no Equador e em Curitiba: 1) Na linha do Equador ($\phi = 0^\circ \implies \cos(0^\circ) = 1$): o raio da trajetória circular coincide com o raio equatorial da Terra ($R = 6.378 \text{ km} = 6{,}378 \times 10^6 \text{ m}$). A velocidade tangencial linear é: $v(0^\circ) = \omega \cdot R = (7{,}292 \times 10^{-5} \text{ rad/s}) \times (6{,}378 \times 10^6 \text{ m}) \approx 465{,}08 \text{ m/s}$. Convertendo para quilômetros por hora ($1 \text{ m/s} = 3{,}6 \text{ km/h}$): $v(0^\circ) \approx 465{,}08 \times 3{,}6 \approx 1.674{,}3 \text{ km/h}$. 2) Na cidade de Curitiba ($\phi = -25{,}4^\circ$): o raio da trajetória circular descrita pelo paralelo de latitude reduz-se pela projeção cilíndrica $r_\phi = R \cdot \cos(\phi) = 6.378 \times \cos(25{,}4^\circ) \approx 6.378 \times 0{,}90333 \approx 5.761{,}4 \text{ km}$. Multiplicando pela velocidade angular $\omega$: $v(25{,}4^\circ) = \omega \cdot r_\phi = (7{,}292 \times 10^{-5}) \times (5{,}7614 \times 10^6 \text{ m}) \approx 420{,}12 \text{ m/s}$. Em quilômetros por hora: $v(25{,}4^\circ) \approx 420{,}12 \times 3{,}6 \approx 1.512{,}4 \text{ km/h}$. Essa diminuição de mais de $160 \text{ km/h}$ demonstra quantitativamente o gradiente de velocidade tangencial que fundamenta a dinâmica de Coriolis na atmosfera."
        ),
        (
            r"A dinâmica dos corpos em movimento na superfície da Terra requer a aplicação de leis de mecânica em um referencial acelerado não inercial em rotação. A equação fundamental da dinâmica expressa a força efetiva como $\vec{F}_{\text{efetiva}} = m\vec{a}_{\text{inercial}} - m\vec{a}_{\text{arrasto}} - 2m(\vec{\omega} \times \vec{v}_r)$, onde a última parcela representa a 'Força Inercial de Coriolis': $\vec{F}_{\text{Cor}} = -2m(\vec{\omega} \times \vec{v}_r)$. Analise vetorialmente a direção e o sentido do desvio de Coriolis para um projétil de artilharia ou massa de ar que se desloca horizontalmente em direção ao Sul a partir de Brasília no Hemisfério Sul ($\vec{\omega}$ apontando para o norte ao longo do eixo polar, latitude $\phi < 0$) e explique como a conservação do momento angular fundamenta intuitivamente esse desvio para a esquerda.",
            [
                r"Pela regra da mão direita no produto vetorial com o sinal negativo, a aceleração de Coriolis $\vec{a}_{\text{Cor}} = -2(\vec{\omega} \times \vec{v}_r)$ deflete a trajetória sistematicamente para o Leste (para a esquerda do vetor velocidade no Hemisfério Sul); intuitivamente, como o projétil viaja para latitudes mais austrais onde o raio de giro da Terra é menor e a superfície roda mais lentamente para o leste, a velocidade inercial para o leste que ele já possuía ultrapassa o solo abaixo dele, projetando-o à frente da rotação (para o leste/esquerda).",
                "A força de Coriolis empurra o projétil verticalmente para o espaço cósmico fazendo-o entrar em órbita de Júpiter.",
                "O projétil desvia para o oeste porque o vento da velocidade empurra a pólvora para trás.",
                "No hemisfério sul a força de Coriolis não existe porque a gravidade é invertida nos trópicos.",
                "O desvio ocorre porque a pólvora do canhão reage magneticamente com os minérios de ferro de Brasília."
            ],
            "A",
            r"Análise algébrica e vetorial da Força de Coriolis: Adote um sistema de coordenadas local no Hemisfério Sul onde $\hat{i}$ aponta para o Leste, $\hat{j}$ para o Norte e $\hat{k}$ para o Zênite local. O vetor de velocidade angular da Terra projeta-se na base local como: $\vec{\omega} = \omega \cos(\phi)\hat{j} + \omega \sin(\phi)\hat{k}$. Como estamos no Hemisfério Sul, a latitude $\phi$ é negativa ($\sin\phi < 0$). Para um projétil que se desloca para o Sul, seu vetor velocidade relativa é $\vec{v}_r = -v\hat{j}$ ($v_x = 0, v_y = -v, v_z = 0$). Calculando o produto vetorial: $\vec{\omega} \times \vec{v}_r = [\omega \cos\phi \hat{j} + \omega \sin\phi \hat{k}] \times [-v \hat{j}] = -\omega v \sin\phi (\hat{k} \times \hat{j}) = +\omega v \sin\phi \hat{i}$. Aplicando o termo $-2m$: $\vec{F}_{\text{Cor}} = -2m(+\omega v \sin\phi \hat{i}) = -2m\omega v \sin(\phi)\hat{i}$. Como $\phi < 0$, $\sin(\phi)$ é negativo, tornando o produto $(-2) \times (-|\sin\phi|) > 0$. Logo, a força aponta no sentido $+\hat{i}$ (direção Leste). Em relação a quem olha na direção do movimento (olhando para o Sul), o Leste fica à sua esquerda, demonstrando a deflexão para a esquerda.",
            r"Interpretação mecânica pela conservação do momento angular inercial: Considere a massa de ar ou projétil em Brasília (latitude $-15{,}8^\circ$). Ao ser disparado, ele já possui a velocidade tangencial de rotação daquele paralelo ($v_1 = \omega R \cos(15{,}8^\circ) \approx 1.611 \text{ km/h}$ para o Leste). Ao viajar rumo ao Sul em direção a Porto Alegre (latitude $-30{,}0^\circ$), o solo terrestre abaixo dele descreve uma trajetória de raio menor, girando a apenas $v_2 = \omega R \cos(30^\circ) \approx 1.450 \text{ km/h}$ para o Leste. Pela conservação inercial da quantidade de movimento no espaço, o projétil preserva sua maior velocidade horizontal para o Leste ($1.611 \text{ km/h}$). Enquanto ele voa, o projétil avança para o Leste mais depressa do que o solo sob ele ($1.611 - 1.450 = +161 \text{ km/h}$ de avanço relativo). Do ponto de vista de um observador no solo de Porto Alegre, o projétil parece ser puxado para o Leste (desvio para a esquerda da trajetória original), provando a dinâmica inercial de Coriolis sem ambiguidades."
        ),
        (
            r"O comportamento matemático do Pêndulo de Foucault em uma latitude intermediária arbitrária $\phi$ decorre da projeção da componente vertical da velocidade angular da Terra perpendicular ao plano do horizonte local: $\omega_z = \omega \cdot \sin(\phi)$. A velocidade de precessão do plano de oscilação do pêndulo em relação ao solo terrestre é expressa pela célebre Equação de Foucault: $\Omega_{\text{pêndulo}} = 15^\circ/\text{h} \cdot \sin(\phi)$, e o período de tempo necessário para que o pêndulo execute uma revolução angular completa de 360° em relação ao edifício é dado por $T = \frac{24 \text{ horas}}{|\sin(\phi)|}$. Calcule analiticamente a velocidade de rotação do plano do pêndulo (em graus por hora) e o tempo para uma rotação de 360° para um pêndulo instalado no Panteão de Paris ($\phi = 48{,}8^\circ \text{ Norte}$, $\sin(48{,}8^\circ) \approx 0{,}752$) e descreva o que aconteceria se o pêndulo fosse montado em uma escola na cidade de Macapá, situada exatamente sobre a Linha do Equador ($\phi = 0^\circ$).",
            [
                r"Em Paris, o plano gira a $\Omega = 15^\circ/\text{h} \times 0{,}752 \approx 11{,}28^\circ/\text{h}$ no sentido horário, completando $360^\circ$ em $T = \frac{24}{0{,}752} \approx 31{,}9 \text{ horas}$; na Linha do Equador em Macapá ($\phi = 0^\circ \implies \sin(0^\circ) = 0$), a velocidade de rotação é rigorosamente nula ($\Omega = 0^\circ/\text{h}$ e $T = \infty$), de modo que o plano do pêndulo nunca precessiona em relação ao piso do edifício.",
                "Em Paris o pêndulo completa uma volta em 24 horas e no Equador ele gira a 360 graus por segundo.",
                "Na Linha do Equador o pêndulo gira no sentido anti-horário a uma taxa de noventa graus por minuto.",
                "O plano do pêndulo no Equador quebra o cabo de sustentação imediatamente pela ausência de gravidade.",
                "A equação de Foucault só funciona para pêndulos feitos de ouro maciço operados no vácuo."
            ],
            "A",
            r"Dedução da Equação de Precessão de Foucault em latitude arbitrária: O vetor de rotação da Terra $\vec{\omega}$ forma um ângulo de $90^\circ - \phi$ com o plano do horizonte do observador. Projetando esse vetor no eixo vertical local $\hat{z}$ (perpendicular ao piso do Panteão): $\vec{\omega}_z = (\vec{\omega} \cdot \hat{z})\hat{z} = (\omega \sin\phi)\hat{z}$. Pela mecânica inercial newtoniana, um pêndulo esférico com liberdade total de oscilação mantém seu plano de vibração fixo em relação ao referencial das estrelas inerciais. O solo sob o pêndulo está girando em torno do eixo vertical local com velocidade angular exatamente igual à componente $\omega_z = \omega \sin\phi$. No referencial do observador no solo, o plano do pêndulo aparenta girar no sentido inverso com velocidade angular $\Omega = \omega \sin\phi$.",
            r"Resolução quantitativa para Paris e Macapá: 1) No Panteão de Paris ($\phi = +48{,}8^\circ$): $\sin(48{,}8^\circ) \approx 0{,}7524$. A velocidade angular de rotação aparente é: $\Omega_{\text{Paris}} = 15^\circ/\text{h} \times 0{,}7524 \approx 11{,}286^\circ \text{ por hora}$ (no sentido horário, pois $\sin\phi > 0$). Para completar uma rotação inteira de $360^\circ$: $T_{\text{Paris}} = \frac{360^\circ}{11{,}286^\circ/\text{h}} = \frac{24 \text{ h}}{0{,}7524} \approx 31{,}9 \text{ horas}$ (aproximadamente 31 horas e 54 minutos). 2) Na Linha do Equador em Macapá ($\phi = 0^\circ$): o eixo vertical local é rigorosamente perpendicular ao vetor de rotação da Terra ($\vec{\omega} \cdot \hat{z} = 0 \implies \sin(0^\circ) = 0$). A componente vertical de rotação anula-se completamente ($\omega_z = 0$). O piso do edifício gira com o planeta no plano vertical leste-oeste sem qualquer componente de rotação horizontal em torno do fio do pêndulo. Consequentemente, $\Omega_{\text{Equador}} = 0^\circ/\text{h}$ e $T \to \infty$. O pêndulo oscilará eternamente no mesmo traço na areia, demonstrando a perfeita sintonia entre a trigonometria esférica e a mecânica vetorial de Newton."
        ),
        (
            r"O meio-dia solar verdadeiro (o instante astronômico exato em que o centro do disco solar cruza o meridiano celeste local na sua altitude máxima) raramente coincide com as 12h00min cravadas nos relógios de tempo civil médio, podendo antecipar-se ou atrasar-se em até 16 minutos ao longo do ano civil. Essa diferença temporal acumulada é expressa matematicamente pela 'Equação do Tempo' ($EdT = \text{Tempo Solar Verdadeiro} - \text{Tempo Solar Médio}$). Sob a mecânica orbital e a cinemática celeste, deduza as duas causas físicas e geométricas fundamentais que geram a Equação do Tempo e explique como o analema solar (a figura em forma de '8' desenhada pelo Sol no céu ao ser fotografado na mesma hora civil ao longo do ano) materializa visualmente essa equação.",
            [
                r"A primeira causa é a excentricidade da órbita terrestre ($e \approx 0{,}0167$), descrita pela 2ª Lei de Kepler que faz a Terra acelerar no periélio e desacelerar no afélio; a segunda causa é a obliqüidade da eclíptica ($23{,}5^\circ$), que projeta o movimento do Sol de forma não uniforme sobre o equador celeste; o analema em forma de 8 resulta da oscilação este-oeste (Equação do Tempo) combinada à oscilação norte-sul sazonal da declinação solar.",
                "A equação do tempo ocorre porque os relógios mecânicos perdem corda no inverno e ganham velocidade no verão.",
                "O analema é uma constelação de satélites artificiais lançada em forma de oito para comemorar o ano bissexto.",
                "A diferença decorre do atrito da atmosfera com a cauda de cometas que empurram o Sol para trás.",
                "A órbita da Terra é perfeitamente circular e a inclinação axial é nula segundo a relatividade newtoniana."
            ],
            "A",
            r"As duas componentes físicas fundamentais da Equação do Tempo: O Tempo Solar Médio baseia-se em um 'Sol Médio fictício' que se deslocaria ao longo do Equador Celeste a uma velocidade angular rigorosamente uniforme de $15^\circ/\text{h}$ ($360^\circ / 24\text{h}$). Contudo, o Sol Verdadeiro diverge desse comportamento idealizado por dois fatores físicos invioláveis: 1) *A Não Uniformidade Orbital (2ª Lei de Kepler):* A órbita da Terra ao redor do Sol é uma elipse com excentricidade $e \approx 0{,}0167$. Pela Lei das Áreas de Kepler ($dA/dt = \text{constante}$), a velocidade orbital angular da Terra não é constante: ela atinge velocidade máxima no periélio (início de janeiro, $\approx 30{,}3 \text{ km/s}$) e mínima no afélio (início de julho, $\approx 29{,}3 \text{ km/s}$). Quando a Terra move-se mais rápido no periélio, o Sol parece avançar mais rápido na eclíptica, exigindo que a Terra gire um ângulo maior que a média para que o Sol alcance o meridiano, atrasando o meio-dia solar. Essa componente kepleriana gera uma oscilação senoidal com período de 1 ano e amplitude de $\pm 7{,}6$ minutos. 2) *A Obliqüidade da Eclíptica:* O Sol real move-se no plano da Eclíptica, inclinado em $\epsilon \approx 23{,}44^\circ$ em relação ao Equador Celeste. Mesmo que o Sol se movesse a velocidade constante na eclíptica, ao projetar esse movimento sobre o Equador Celeste (onde se mede a Ascensão Reta e o tempo dos relógios), o avanço em ascensão reta sofre distorção geométrica: é mais rápido nos solstícios e mais lento nos equinócios. Essa componente geométrica gera uma onda com período de meio ano e amplitude de $\pm 9{,}8$ minutos.",
            r"Superposição harmônica e a curva do Analema Solar: A superposição aditiva dessas duas funções periódicas ($EdT = \Delta t_{\text{excentricidade}} + \Delta t_{\text{obliquidade}}$) gera a clássica curva composta da Equação do Tempo, que se anula quatro vezes ao ano (em meados de abril, junho, setembro e dezembro) e atinge extremos notáveis: o meio-dia solar atrasa cerca de $+14$ minutos em fevereiro e adianta cerca de $-16$ minutos no início de novembro. Se um astrofotógrafo registrar o Sol rigorosamente no mesmo minuto civil todos os dias ao longo do ano a partir de uma câmera fixa, as posições solares sucessivas desenham no céu uma figura em forma de '8' distorcido assimétrico denominada *Analema*. A largura leste-oeste do 8 reflete diretamente a discrepância em minutos da Equação do Tempo, enquanto o comprimento vertical norte-sul expressa a variação sazonal da declinação solar entre $-23{,}5^\circ$ e $+23{,}5^\circ$, demonstrando empiricamente a perfeita comunhão entre rotação e translação planetária."
        ),
        (
            r"O cálculo clássico do raio da Terra realizado pelo matemático e astrônomo grego Eratóstenes de Cirene em aproximadamente 240 a.C. representa um dos maiores triunfos do método científico da humanidade, combinando o movimento aparente do Sol com a trigonometria do gnômon. No solstício de verão ao meio-dia solar na cidade de Siena (atual Assuã, no sul do Egito, próxima ao Trópico de Câncer), o Sol incidia verticalmente no fundo de um poço profundo sem projetar nenhuma sombra ($\theta_1 = 0^\circ$). No mesmo instante solar em Alexandria, localizada ao norte sobre o mesmo meridiano, a sombra de um gnômon vertical formava um ângulo com a vertical de $\theta_2 \approx 7{,}2^\circ$ ($\approx \frac{1}{50}$ de uma circunferência completa de 360°). Sabendo que a distância medida por caravanas entre as duas cidades era de aproximadamente $5.000 \text{ estádios}$ (onde $1 \text{ estádio egípcio} \approx 157{,}5 \text{ metros}$): 1) reproduza analiticamente a dedução de Eratóstenes para o comprimento da circunferência da Terra em quilômetros; e 2) calcule o raio médio terrestre obtido e compare o resultado com o valor aceito pela geodésia moderna ($R_{\text{médio}} \approx 6.371 \text{ km}$).",
            [
                r"A circunferência deduzida é $C = 50 \times 5.000 \text{ estádios} = 250.000 \text{ estádios} \times 0{,}1575 \text{ km} = 39.375 \text{ km}$; o raio obtido é $R = \frac{C}{2\pi} = \frac{39.375}{6{,}283} \approx 6.267 \text{ km}$, exibindo um erro percentual inferior a 2% em relação ao valor geodésico moderno de 6.371 km, obtido há mais de 2.200 anos com uma simples haste e lógica geométrica pura.",
                "Eratóstenes calculou que a Terra media cem quilômetros de largura sendo sustentada por uma coluna de mármore.",
                "O cálculo resultou em uma circunferência infinita provando que a Terra não tem formato esférico.",
                "O raio obtido foi de vinte metros porque os estádios gregos eram menores que uma folha de papel.",
                "O método falhou completamente porque os raios solares não viajam em linha reta na atmosfera da Terra."
            ],
            "A",
            r"Hipóteses geométricas e dedução da circunferência por Eratóstenes: Eratóstenes assumiu três premissas fundamentais brilhantes: 1) A Terra possui formato esférico; 2) Como o Sol está a uma distância colossal da Terra, os raios solares que atingem Alexandria e Siena chegam como feixes de retas paralelas entre si; 3) Alexandria e Siena encontram-se situadas aproximadamente no mesmo meridiano geográfico de longitude. Quando o Sol culminava no zênite em Siena, o prolongamento do raio solar passava pelo centro da Terra. Em Alexandria, o raio solar formava com o gnômon vertical um ângulo alterno interno $\theta = 7{,}2^\circ$. Pelo Teorema das Retas Paralelas cortadas por uma transversal de Euclides, o ângulo central subtendido pelo arco de circunferência entre Siena e Alexandria no centro da Terra é identicamente $\theta = 7{,}2^\circ$.",
            r"Resolução quantitativa e análise de precisão geodésica: Como uma circunferência completa mede $360^\circ$, a fração do arco é: $\frac{\theta}{360^\circ} = \frac{7{,}2^\circ}{360^\circ} = \frac{1}{50}$. Portanto, a distância terrestre entre as cidades ($S \approx 5.000 \text{ estádios}$) representa exatamente a quinquagésima parte da circunferência total da Terra ($C$): $C = 50 \times S = 50 \times 5.000 = 250.000 \text{ estádios}$. Convertendo para o Sistema Internacional (adotando o estádio egípcio padrão de $157{,}5 \text{ metros} = 0{,}1575 \text{ km}$): $C = 250.000 \times 0{,}1575 \text{ km} = 39.375 \text{ km}$. Calculando o raio médio terrestre ($C = 2\pi R \implies R = C / 2\pi$): $R = \frac{39.375 \text{ km}}{2 \times 3{,}14159} \approx 6.266{,}7 \text{ km}$. Comparando com o raio esférico volumétrico moderno adotado pela União Geodésica e Geofísica Internacional ($R_{\text{IUGG}} \approx 6.371{,}0 \text{ km}$): $\text{Erro} = \frac{|6.267 - 6.371|}{6.371} \times 100\% \approx 1{,}63\%$. Um desvio de apenas 1,6%, alcançado no século III a.C. mediante o raciocínio hipotético-dedutivo puro e a medição das sombras, sepultando o mito obscurantista de que os povos antigos acreditavam em uma Terra plana."
        ),
        (
            r"A aberração da luz em instrumentos astrométricos combinada à paralaxe estelar de alta precisão permite desmembrar o movimento aparente das estrelas em duas componentes harmônicas ortogonais na esfera celeste. Enquanto a paralaxe estelar heliocêntrica reflete o vetor de posição da Terra na órbita ($\vec{r}(t)$), a aberração estelar de Bradley reflete o vetor velocidade orbital instantâneo ($\vec{v}(t) = d\vec{r}/dt$). Sob o cálculo vetorial e a geometria orbital, qual é a diferença de fase temporal (defasagem em dias e em graus angulares) entre o ponto de deslocamento angular máximo provocado pela paralaxe e o ponto de deslocamento angular máximo provocado pela aberração estelar para uma estrela situada no polo da eclíptica?",
            [
                r"Como a velocidade orbital é a derivada temporal da posição ($\vec{v} = d\vec{r}/dt$), o vetor velocidade está adiantado em exatamente $\pi/2 \text{ radianos}$ ($90^\circ$ de ângulo de fase ou cerca de 91,3 dias de tempo) em relação ao vetor posição; portanto, a elipse de aberração estelar atinge seu deslocamento máximo precisamente um quarto de ano (três meses) antes do deslocamento máximo paraláctico.",
                "Não existe nenhuma defasagem porque a velocidade e a posição de um corpo coincidem sempre no mesmo ponto.",
                "A aberração está atrasada em dez anos em relação à paralaxe devido à dilatação temporal de Lorentz.",
                "A diferença de fase é de 180 graus fazendo a aberração anular completamente a paralaxe no telescópio.",
                "A paralaxe e a aberração são o mesmo fenômeno óptico batizado com nomes diferentes por astrônomos rivais."
            ],
            "A",
            r"Formalismo vetorial orbital e relação de fase entre posição e velocidade: Considere a órbita da Terra circularizada com raio $R = 1 \text{ UA}$ no plano da eclíptica ($xy$). A posição da Terra em função do tempo é dada parametricamente por: $\vec{r}(t) = R\cos(\omega t)\hat{i} + R\sin(\omega t)\hat{j}$, onde $\omega = 2\pi / 1 \text{ ano}$ é a frequência orbital média. Derivando a posição no tempo, obtém-se o vetor velocidade orbital instantâneo: $\vec{v}(t) = \frac{d\vec{r}}{dt} = -\omega R \sin(\omega t)\hat{i} + \omega R \cos(\omega t)\hat{j}$. Pela trigonometria elementar, $-\sin(\theta) = \cos(\theta + \pi/2)$ e $\cos(\theta) = \sin(\theta + \pi/2)$. Reescrevendo o vetor velocidade: $\vec{v}(t) = v_{\text{orb}} [ \cos(\omega t + \pi/2)\hat{i} + \sin(\omega t + \pi/2)\hat{j} ]$. Isso demonstra matematicamente que o vetor velocidade tangencial $\vec{v}(t)$ está rigorosamente adiantado em $\Delta \Phi = \pi/2 \text{ radianos} = 90^\circ$ de fase em relação ao vetor posição $\vec{r}(t)$.",
            r"Impacto astrométrico na esfera celeste e quadratura observacional: Para uma estrela situada no Polo da Eclíptica ($\beta = 90^\circ$): o vetor de deslocamento paraláctico observado no plano do céu é diretamente oposto ao vetor posição da Terra ($\Delta \vec{\theta}_{\text{par}} \propto -\vec{r}(t)$), desenhando um círculo aparente de raio $p$ na esfera celeste. Por outro lado, a aberração estelar de Bradley é paralela ao vetor velocidade orbital ($\Delta \vec{\theta}_{\text{ab}} \propto +\vec{v}(t)$), desenhando um círculo de raio $\theta_{\text{ab}} \approx 20{,}5''$. Devido ao avanço de fase de $90^\circ$ da derivada de velocidade, quando a Terra atinge o ponto de afastamento máximo numa direção (máxima paralaxe em um eixo), o vetor velocidade aponta perpendicularmente com valor nulo naquele eixo. Consequentemente, os máximos de deslocamento aparente da aberração ocorrem com uma defasagem temporal de um quarto de período orbital: $\Delta t = \frac{T}{4} = \frac{365{,}25 \text{ dias}}{4} \approx 91{,}3 \text{ dias}$ (exatamente três meses) em relação aos extremos da paralaxe. Essa defasagem de $90^\circ$ foi a assinatura inequívoca que permitiu a James Bradley em 1728 discernir que as oscilações observadas em Gamma Draconis eram causadas pela velocidade orbital da Terra e não pela paralaxe de distância."
        ),
        (
            r"O conceito geodésico de 'Linha de Prumo' e a definição da gravidade aparente na superfície da Terra dependem da superposição vetorial entre a aceleração gravitacional pura newtoniana de atração de massa ($\vec{g}_0 = -\frac{GM}{r^2}\hat{r}$) e a aceleração centrífuga inercial gerada pela rotação do planeta ($\vec{a}_{\text{cf}} = \omega^2 R \cos(\phi) \hat{\rho}$). O vetor gravidade efetivo aparente mensurado por balanças e pêndulos é $\vec{g}_{\text{efetivo}} = \vec{g}_0 + \omega^2 R \cos(\phi) \hat{\rho}$. Essa aceleração centrífuga produz duas consequências biofísicas e geodésicas cruciais: uma redução no módulo do peso aparente e um desvio angular na direção do fio de prumo em relação ao centro geométrico da Terra (o 'Desvio da Vertical'). Calcule a redução centrífuga percentual do peso de um corpo na Linha do Equador ($\phi = 0^\circ$, onde $a_{\text{cf}} = \omega^2 R$) comparado aos polos e determine em qual latitude geográfica o desvio angular da vertical atinge o seu valor máximo teórico.",
            [
                r"A aceleração centrífuga máxima no Equador é $a_{\text{cf}} = (7{,}292 \times 10^{-5})^2 \times 6{,}378 \times 10^6 \approx 0{,}0339 \text{ m/s}^2$, reduzindo o peso efetivo no equador em cerca de $0{,}35\%$ em relação aos polos; o desvio angular entre o fio de prumo e a linha do centro da Terra atinge o seu máximo teórico na latitude média de $45^\circ$ (onde $\sin(2\phi) = 1$), alcançando cerca de $0{,}1^\circ$ (ou $\sim 6'$ de arco).",
                "No Equador o peso de qualquer pessoa reduz-se a zero gramas fazendo todo mundo flutuar no ar.",
                "A aceleração centrífuga nos polos é de dez mil m/s² esmagando os ursos polares contra o gelo.",
                "O desvio da vertical ocorre exclusivamente na água dos oceanos sem atingir as pedras sólidas.",
                "A gravidade aparente é uma força magnética criada pelas antenas de televisão do Equador."
            ],
            "A",
            r"Dedução da aceleração centrífuga equatorial e variação do peso: Na linha do Equador ($\phi = 0^\circ$), o raio da trajetória circular coincide com o raio equatorial terrestre ($R \approx 6.378 \text{ km}$). A aceleração centrífuga atua na direção radial puramente para fora, opondo-se frontalmente à atração gravitacional newtoniana ($\vec{g}_0 \approx 9{,}81 \text{ m/s}^2$): $a_{\text{cf}} = \omega^2 R = (7{,}2921 \times 10^{-5} \text{ rad/s})^2 \times (6{,}378 \times 10^6 \text{ m}) \approx 0{,}03391 \text{ m/s}^2$. O módulo da gravidade efetiva aparente no Equador é: $g_{\text{eq}} = g_0 - \omega^2 R \approx 9{,}81 - 0{,}0339 = 9{,}776 \text{ m/s}^2$. A redução relativa do peso de qualquer massa é: $\frac{\Delta g}{g_0} = \frac{0{,}0339}{9{,}81} \times 100\% \approx 0{,}346\%$. Um indivíduo com massa de 100 kg pesa cerca de 350 gramas-força a menos no Equador do que nos polos unicamente por efeito da rotação centrífuga terrestre (somado ao achatamento geoidal, a diferença total atinge cerca de 0,5%).",
            r"Dedução do Desvio Angular da Vertical em função da latitude: Em latitudes intermediárias ($0^\circ < \phi < 90^\circ$), a aceleração centrífuga $\vec{a}_{\text{cf}}$ atua perpendicularmente ao eixo de rotação polar, formando um ângulo oblíquo $\phi$ com o horizonte local. Decompondo a aceleração centrífuga na componente tangencial horizontal ($a_{\text{tang}} = \omega^2 R \cos\phi \sin\phi$) e na componente vertical ($a_{\text{vert}} = \omega^2 R \cos^2\phi$), a componente tangencial puxa a linha de prumo ligeiramente em direção ao Equador. O ângulo de deflexão $\theta$ entre a gravidade efetiva real (a vertical do prumo) e a gravidade central teórica (voltada para o centro de massa da Terra) é dado por: $\tan(\theta) \approx \frac{a_{\text{tang}}}{g_0} = \frac{\omega^2 R \cos\phi \sin\phi}{g_0} = \frac{\omega^2 R}{2 g_0} \sin(2\phi)$. A função $\sin(2\phi)$ atinge seu valor máximo exatamente quando $2\phi = 90^\circ \implies \phi = 45^\circ$. Na latitude de $45^\circ$, temos $\sin(90^\circ) = 1$: $\tan(\theta_{\text{máx}}) = \frac{0{,}03391}{2 \times 9{,}81} \approx 1{,}728 \times 10^{-3} \text{ radianos}$. Convertendo para minutos de arco: $\theta_{\text{máx}} \approx 1{,}728 \times 10^{-3} \times \frac{180 \times 60}{\pi} \approx 5{,}94' \approx 6 \text{ minutos de arco}$ (ou cerca de $0{,}1^\circ$). Esse desvio físico faz com que a vertical de um fio de prumo em latitudes médias aponte a cerca de 11 quilômetros de distância do centro geométrico exato da Terra."
        ),
        (
            r"A rotação da Terra não possui uma velocidade perfeitamente imutável, sofrendo uma desaceleração secular cumulativa decorrente da 'Fricção de Maré' gerada pela atração gravitacional diferencial da Lua e do Sol sobre as bacias oceânicas terrestres. As marés oceânicas geram duas protuberâncias de água líquida que, devido ao atrito viscoso com o leito marinho e à rotação rápida da Terra, são arrastadas ligeiramente à frente do eixo de alinhamento com a Lua. Esse descompasso gera um torque gravitacional desacelerador sobre a rotação terrestre, estendendo a duração do dia civil em cerca de $1{,}7 \text{ a } 2{,}3 \text{ milissegundos por século}$. Como a conservação do Momento Angular total do sistema Terra-Lua impõe o afastamento progressivo contínuo da órbita lunar ($\approx 3{,}8 \text{ cm/ano}$, medido por refletores laser na Lua) e o que os registros fósseis de corais do período Devoniano (há 400 milhões de anos) revelam sobre a duração do dia e o número de dias no ano naquela era geológica?",
            [
                r"O torque freia a rotação da Terra e transfere momento angular para a órbita da Lua, afastando-a em cerca de 3,8 cm/ano; os anéis fósseis de crescimento diário de corais devonianos comprovam que há 400 milhões de anos o ano tinha cerca de 400 a 410 dias e o dia durava apenas cerca de 21 a 22 horas, comprovando a desaceleração rotacional ao longo do tempo geológico.",
                "A fricção de maré acelerou a Terra fazendo o dia encurtar para duas horas na época medieval.",
                "A Lua está caindo em direção à Terra a uma velocidade de dez metros por dia até colidir em 2050.",
                "Os fósseis de corais não registram dias porque os corais só crescem em noites de tempestade sem luz.",
                "A conservação do momento angular impede qualquer afastamento orbital no Sistema Solar."
            ],
            "A",
            r"Mecânica do torque gravitacional de maré e transferência de momento angular: A Terra gira em seu eixo a uma velocidade angular ($\omega_{\text{Terra}} = 1 \text{ rev/24h}$) muito superior à velocidade angular da órbita da Lua ($\omega_{\text{Lua}} = 1 \text{ rev/27{,}3 dias}$). O atrito viscoso da massa d'água oceânica contra o assoalho dos oceanos arrasta as cristas da maré ligeiramente adiante da linha Terra-Lua por um ângulo de avanço $\theta \approx 3^\circ$. A atração gravitacional da Lua sobre a protuberância mais próxima e avançada puxa essa massa de volta, gerando um torque de frenagem contínuo sobre a Terra: $\tau = dL_{\text{Terra}}/dt < 0$, desacelerando o giro da rotação planetária. Como o sistema Terra-Lua é isolado de forças externas no espaço, o momento angular total do sistema deve ser conservado ($L_{\text{total}} = L_{\text{rot, Terra}} + L_{\text{orb, Lua}} = \text{constante}$). A perda de momento angular de rotação da Terra é transferida para o momento angular orbital da Lua: $\Delta L_{\text{orb, Lua}} = -\Delta L_{\text{rot, Terra}} > 0$. Como $L_{\text{orb}} = M_{\text{Lua}} \sqrt{G M_{\text{Terra}} r_{\text{Lua}}}$, o ganho de momento angular força a distância orbital da Lua ($r_{\text{Lua}}$) a expandir-se a uma taxa mensurada via satélites e laser lunar (LURE) de exatamente $3{,}82 \pm 0{,}07 \text{ cm por ano}$.",
            r"Evidências paleoclimáticas e paleontológicas nos corais devonianos: A desaceleração de $\sim 2 \text{ ms/século}$ parece ínfima na escala de tempo humana, mas torna-se colossal ao longo de centenas de milhões de anos geológicos. No Período Devoniano (Paleozoico, há cerca de 400 milhões de anos), a rotação da Terra era significativamente mais veloz. Certas espécies de corais fósseis marinhos aragoníticos (como *Rugosa* e corais tabulados) secretam linhas de crescimento diárias microscópicas moduladas pelo ciclo claro/escuro de fotoperíodo, envelopadas em anéis de crescimento anuais modulados pelas estações do ano. A contagem meticulosa ao microscópio petrográfico revelou que cada banda anual dos corais devonianos contém entre 400 e 410 linhas diárias de crescimento (contra as 365 atuais). Como o período de translação orbital da Terra ao redor do Sol é governado pela massa solar e permaneceu estável em $\sim 8.766 \text{ horas/ano}$, a divisão simples expressa: $\text{Duração do dia devoniano} = \frac{8.766 \text{ horas}}{405 \text{ dias}} \approx 21{,}6 \text{ horas}$. O dia na Terra primitiva durava menos de 22 horas, e o Sol nascia e se punha mais rápido no céu, consolidando uma das mais belas confirmações interdisciplinares entre a astrodinâmica newtoniana e a paleontologia marinha."
        ),
        (
            r"O conceito de 'Velocidade Angular de Rotação Instantânea' da Terra é monitorado diariamente pelo Serviço Internacional de Rotação da Terra e Sistemas de Referência (IERS) através da técnica geodésica de Interferometria de Longa Linha de Base (VLBI) e pelo sistema de satélites GNSS. Esse monitoramento detectou flutuações sazonais e decenais milimétricas na duração do dia civil ($\Delta LOD$, *Length of Day*), causadas pela redistribuição de massa na atmosfera, calotas polares e manto fluido terrestre. Em invernos no Hemisfério Norte, quando massas gigantescas de ar atmosférico e neve acumulam-se em altas latitudes e correntes de jato da troposfera ganham velocidade de oeste para leste, como a conservação do momento angular do sistema Terra-Atmosfera induz uma variação mensurável na duração do dia civil em frações de milissegundo?",
            [
                r"Pela conservação do momento angular total ($L_{\text{sólido}} + L_{\text{atmosfera}} = \text{constante}$), quando os ventos zonais da atmosfera aceleram seu momento angular para o leste, a parte sólida da Terra desacelera proporcionalmente, aumentando a duração do dia civil em frações de milissegundo; adicionalmente, o acúmulo de neve e gelo em latitudes mais próximas do eixo reduz o momento de inércia, demonstrando a sensibilidade geofísica da rotação.",
                "A atmosfera desliga os motores de rotação do núcleo da Terra exigindo que os satélites puxem o planeta com cabos.",
                "A neve faz a Terra parar de girar por congelamento mecânico do eixo polar.",
                "A duração do dia varia em vinte horas entre o inverno e o verão em todas as cidades da Terra.",
                "As flutuações ocorrem porque os computadores do IERS sofrem interferência do calor do Sol."
            ],
            "A",
            r"Princípio da Conservação do Momento Angular no sistema acoplado Terra-Atmosfera: O planeta Terra e sua camada fluida envolvente (troposfera, estratosfera e oceanos) formam um sistema dinâmico fechado isolado de torques externos substanciais em escalas temporais curtas de semanas e meses. O momento angular total do sistema decompõe-se na soma do momento angular do corpo sólido terrestre ($L_{\text{sólido}} = I_{\text{Terra}} \cdot \omega$) e o momento angular angular relativo da circulação atmosférica global ($L_{\text{atm}} = \int [\vec{r} \times \vec{v}_{\text{vento}}] \rho \, dV$): $L_{\text{total}} = L_{\text{sólido}} + L_{\text{atm}} = \text{constante}$. Consequentemente, qualquer variação no momento angular da massa de ar atmosférica ($\Delta L_{\text{atm}}$) exige uma variação rigorosamente igual e oposta no momento angular do corpo sólido da Terra: $\Delta L_{\text{sólido}} = -\Delta L_{\text{atm}}$.",
            r"Intercâmbio de momento angular e flutuações no $\Delta LOD$: Durante os meses de inverno do Hemisfério Norte, a acentuada diferença de temperatura entre os polos congelados e as regiões tropicais intensifica brutalmente os gradientes baroclinicos na média e alta troposfera. Os ventos zonais de oeste da Corrente de Jato subtropical (*jet stream*) aceleram vigorosamente de oeste para leste, elevando o momento angular da atmosfera ($\Delta L_{\text{atm}} > 0$). Por reação de conservação inercial, a Terra sólida sofre um torque de atrito e pressão orográfica que desacelera sutilmente a sua velocidade angular de rotação ($\Delta \omega < 0$). Essa desaceleração estende a duração do dia civil: $\Delta LOD = -\frac{LOD}{\omega} \Delta \omega \approx +1 \text{ a } +2 \text{ milissegundos}$. No verão boreal, o padrão inverte-se e a Terra gira ligeiramente mais depressa. Esse intercâmbio mecânico contínuo entre ventos, marés e rotação sólida obriga o IERS a introduzir periodicamente os 'Segundos Intercalares' (*leap seconds*) nos relógios atômicos mundiais de UTC para manter o tempo civil sincronizado com o movimento real da Terra no espaço."
        ),
        (
            r"A sincronização do tempo civil global apoia-se no Tempo Universal Coordenado (UTC), mantido por mais de 400 relógios atômicos de césio-133 ultraprecisos distribuídos pelo mundo, e no Tempo Universal UT1, que é o tempo astronômico baseado rigorosamente no ângulo real de rotação da Terra medido por quasares distantes. Quando a diferença entre o tempo atômico uniforme (UTC) e a rotação real da Terra (UT1) atinge o limite de tolerância internacional de $|UT1 - UTC| \ge 0{,}9 \text{ segundos}$, o IERS ordena a inserção de um 'Segundo Intercalar' (*Leap Second*) positivo no último minuto do dia 30 de junho ou 31 de dezembro (fazendo o relógio marcar $23\text{h } 59\text{m } 60\text{s}$). Qual é a razão astronômica fundamental pela qual a definição moderna de 'segundo atômico' do Sistema Internacional de Unidades (baseada em $9.192.631.770$ oscilações da transição hiperfina do césio-133) é ligeiramente mais curta que a fração média de rotação da Terra no século XXI, forçando a introdução regular desses segundos intercalares?",
            [
                r"Porque o segundo atômico do SI foi calibrado em 1958 com base na rotação média da Terra do século XIX (especificamente o ano tropical de 1900); como a rotação da Terra sofre desaceleração secular por marés oceânicas, o dia solar real atual é cerca de 1 a 2 milissegundos mais longo que 86.400 segundos atômicos padrão, acumulando quase 1 segundo de defasagem a cada 500 a 800 dias.",
                "Porque os relógios atômicos esquentam durante a noite atrasando dez minutos a cada ano bissexto.",
                "O segundo intercalar serve para acertar os fusos horários das naves espaciais que pousam em Marte.",
                "A rotação da Terra acelerou cem vezes nos últimos dez anos forçando a humanidade a pular dias inteiros.",
                "O césio-133 é um mineral magnético que é atraído pela Lua durante as noites de eclipse solar total."
            ],
            "A",
            r"História da calibração metrológica do segundo atômico no SI: Até a metade do século XX, a unidade fundamental de tempo — o segundo — era definida astronomicamente como a fração de $1/86.400$ do Dia Solar Médio. Com o advento dos relógios atômicos de quartzo e feixe de césio nos anos 1950, os metrologistas constataram que a rotação da Terra era irregular demais para servir como padrão primário estável. Em 1967, a 13ª Conferência Geral de Pesos e Medidas (CGPM) redefiniu oficialmente o segundo do Sistema Internacional (SI) como a duração de exatamente $9.192.631.770$ períodos da radiação correspondente à transição entre os dois níveis hiperfinos do estado fundamental do átomo de césio-133 em repouso absoluto. Essa frequência foi escolhida para que o segundo atômico equivalesse com extrema fidelidade ao segundo de efemérides derivado das observações do movimento lunar e planetário entre 1750 e 1892 (centrado na época astronômica de Newcomb para o ano de 1900).",
            r"Descompasso secular entre Tempo Atômico e Rotação Terrestre: No ano padrão de 1900, o dia solar médio correspondia com excelente aproximação a 86.400 segundos atômicos do SI. Contudo, devido à frenagem contínua de maré gerada pela Lua sobre os oceanos ($\sim 2 \text{ ms/século}$), decorrido mais de um século desde aquela época de referência, o período atual de rotação da Terra em relação ao Sol (o Dia Solar Médio de hoje) tem uma duração média de aproximadamente $86.400{,}001 \text{ a } 86.400{,}002$ segundos atômicos. A cada ciclo diário de 24 horas, o planeta acumula um atraso de cerca de 1 a 2 milissegundos em relação a um relógio atômico perfeitamente uniforme. Ao longo de cerca de 500 a 800 dias (aproximadamente um ano e meio a dois anos), a soma desses milissegundos diários acumulados atinge 1 segundo inteiro ($1.000 \text{ ms}$). Para evitar que o meio-dia astronômico do Sol se descole do meio-dia civil dos relógios mundiais de computadores, redes financeiras e sistemas de navegação por satélite, o IERS emite o boletim oficial inserindo o segundo intercalar positivo ($23\text{h } 59\text{m } 60\text{s}$), ilustrando o eterno desafio metrológico de conciliar a perfeição atômica quântica com a mecânica orbital viva do nosso planeta em rotação."
        ),
        (
            r"Na cinemática da queda livre em um referencial não inercial girante, um corpo abandonado do repouso a partir do alto de uma torre de grande altura ($h$) sofre uma sutil deflexão horizontal aparente em relação à linha vertical do fio de prumo denominada 'Desvio para o Leste'. Esse desvio decorre da atuação contínua da aceleração de Coriolis ($\vec{a}_{\text{Cor}} = -2\vec{\omega} \times \vec{v}$) durante o tempo de queda ($t_{\text{queda}} = \sqrt{2h/g}$). Integrando duplamente a equação diferencial do movimento para uma latitude $\phi$, obtém-se o desvio horizontal para o leste: $d_{\text{Leste}} = \frac{1}{3} \omega \cos(\phi) \sqrt{\frac{8h^3}{g}}$. Calcule analiticamente o desvio para o leste (em centímetros) de uma esfera de chumbo solta do topo de uma torre com altura $h = 100 \text{ metros}$ na Linha do Equador ($\phi = 0^\circ$, onde $\cos\phi = 1$, adotando $g = 9{,}8 \text{ m/s}^2$ e $\omega = 7{,}292 \times 10^{-5} \text{ rad/s}$) e explique a intuição física desse fenômeno com base na velocidade tangencial no topo da torre versus na base.",
            [
                r"O desvio calculado é $d_{\text{Leste}} = \frac{1}{3} \times (7{,}292 \times 10^{-5}) \times 1 \times \sqrt{\frac{8 \times 100^3}{9{,}8}} \approx 2{,}19 \times 10^{-2} \text{ metros} \approx 2{,}2 \text{ centímetros}$; intuitivamente, como o topo da torre está a um raio maior do centro da Terra do que a base ($R + h > R$), a esfera inicia a queda com uma velocidade tangencial para o leste ligeiramente superior à velocidade do solo na base, ultrapassando a torre durante a queda e pousando 2,2 cm à frente (para o Leste).",
                "A esfera desvia cem metros para o oeste porque o vento da atmosfera empurra o chumbo para trás com força de tufão.",
                "O desvio é de zero milímetros porque a gravidade apaga qualquer efeito de rotação durante a queda livre.",
                "A esfera sobe para o espaço cósmico em vez de cair devido à força de empuxo da rotação centrífuga da Terra.",
                "O cálculo comprova que a torre cai junto com a esfera quebrando as paredes do laboratório de física."
            ],
            "A",
            r"Dedução da equação do desvio de Coriolis na queda vertical: Escolha o referencial local com $\hat{k}$ no zênite, $\hat{j}$ no norte e $\hat{i}$ no leste. Na aproximação de ordem zero, o corpo cai sob a gravidade efetiva com velocidade vertical $v_z(t) = -gt$, de modo que $\vec{v}(t) \approx -gt\hat{k}$. O vetor velocidade angular projeta-se como $\vec{\omega} = \omega \cos\phi \hat{j} + \omega \sin\phi \hat{k}$. A aceleração de Coriolis instantânea é: $\vec{a}_{\text{Cor}} = -2(\vec{\omega} \times \vec{v}) = -2 [(\omega \cos\phi \hat{j} + \omega \sin\phi \hat{k}) \times (-gt \hat{k})] = -2 [\omega \cos\phi (-gt) (\hat{j} \times \hat{k})] = +2\omega gt \cos(\phi)\hat{i}$. Como o vetor aponta no sentido $+\hat{i}$, a aceleração é orientada estritamente para o Leste em ambos os hemisférios terrestres. Integrando a aceleração no tempo para achar a velocidade horizontal: $v_x(t) = \int_0^t 2\omega g t' \cos\phi \, dt' = \omega g t^2 \cos\phi$. Integrando novamente para obter o deslocamento linear: $x(t) = \int_0^t \omega g t'^2 \cos\phi \, dt' = \frac{1}{3} \omega g t^3 \cos\phi$.",
            r"Cálculo quantitativo e fundamentação inercial: O tempo de queda a partir da altura $h$ é $t_{\text{queda}} = \sqrt{2h/g}$. Substituindo $t_{\text{queda}}$ na equação do deslocamento: $x(t_{\text{queda}}) = \frac{1}{3} \omega g \left(\frac{2h}{g}\right)^{3/2} \cos\phi = \frac{1}{3} \omega \cos\phi \sqrt{\frac{8h^3}{g}}$. Substituindo os valores para $h = 100 \text{ m}$ e $\phi = 0^\circ$: $x = \frac{1}{3} \times (7{,}292 \times 10^{-5}) \times 1 \times \sqrt{\frac{8 \times 10^6}{9{,}8}} = 2{,}43 \times 10^{-5} \times \sqrt{816.326{,}5} \approx 2{,}43 \times 10^{-5} \times 903{,}5 \approx 0{,}02196 \text{ m} \approx 2{,}20 \text{ cm}$ para o Leste. A explicação intuitiva é deslumbrante: no topo da torre de 100 m, o ponto está a um raio $R+h$ do eixo de rotação, girando para o leste com velocidade linear $v_{\text{topo}} = \omega(R+h) = \omega R + \omega h$. A base da torre no solo gira a apenas $v_{\text{base}} = \omega R$. Ao ser abandonada, a esfera preserva inercialmente sua maior velocidade horizontal para o leste ($v_{\text{topo}} > v_{\text{base}}$). Enquanto a gravidade puxa a esfera para o solo em $\sim 4{,}5$ segundos, o excesso de velocidade tangencial $\omega h$ faz a esfera avançar horizontalmente mais rápido do que a base da torre, colidindo com o chão $2{,}2$ cm à frente da base (para o Leste), fato verificado experimentalmente por cientistas como Guglielmini e Hall."
        ),
        (
            r"Em medições gravimétricas geodésicas de alta precisão realizadas a bordo de navios oceanográficos ou aeronaves em movimento na superfície da Terra, os gravímetros registram o célebre 'Efeito Eötvös'. Esse efeito decorre do fato de que um veículo que se desloca com velocidade horizontal relativa $v_x$ em relação ao solo no sentido leste-oeste altera a velocidade angular total de rotação do corpo em relação ao centro inercial da Terra ($\omega_{\text{total}} = \omega_{\text{Terra}} \pm \frac{v_x}{R \cos\phi}$). A aceleração vertical de Eötvös é expressa por $a_E = 2\omega v_x \cos(\phi) + \frac{v_x^2}{R}$. O que ocorre com o peso aparente medido de um navio quando ele navega a 20 nós no sentido Leste versus quando ele inverte seu curso e navega a 20 nós no sentido Oeste?",
            [
                r"Ao navegar para o Leste, a velocidade do navio soma-se à rotação da Terra aumentando a força centrífuga e reduzindo o peso aparente mensurado; ao navegar para o Oeste, o movimento opõe-se à rotação reduzindo a força centrífuga efetiva e aumentando o peso aparente do navio no gravímetro.",
                "O navio perde metade de seu peso afundando na água quando navega para o polo norte.",
                "A velocidade do navio não altera a gravidade porque a água do mar absorve toda a inércia.",
                "Ao navegar para o leste o navio vira um submarino devido à pressão do ar atmosférico.",
                "O efeito Eötvös só funciona em aviões supersônicos que ultrapassam a velocidade do som."
            ],
            "A",
            r"Mecânica inercial da aceleração centrífuga em movimento relativo: Considere um navio com massa $m$ navegando com velocidade relativa $v_x$ ao longo de um paralelo de latitude $\phi$. Em repouso em relação à Terra, a aceleração centrífuga inercial para fora no referencial inercial do centro da Terra é $a_{\text{cf, 0}} = \omega^2 r$, onde $r = R \cos\phi$. Quando o navio navega para o Leste (mesmo sentido da rotação terrestre), sua velocidade linear inercial total salta de $v_0 = \omega r$ para $v_{\text{total}} = \omega r + v_x$. A aceleração centrífuga total experimentada pelo navio no espaço inercial torna-se: $a_{\text{cf, total}} = \frac{v_{\text{total}}^2}{r} = \frac{(\omega r + v_x)^2}{r} = \frac{\omega^2 r^2 + 2\omega r v_x + v_x^2}{r} = \omega^2 r + 2\omega v_x + \frac{v_x^2}{r}$.",
            r"O Efeito Eötvös e a variação simétrica da gravidade: Subtraindo a aceleração centrífuga basal de repouso terrestre ($a_{\text{cf, 0}} = \omega^2 r$), a aceleração suplementar vertical para cima (que reduz a gravidade) é: $a_E = 2\omega v_x + \frac{v_x^2}{r} = 2\omega v_x \cos\phi + \frac{v_x^2}{R \cos\phi}$. 1) Para navegação rumo ao Leste ($v_x > 0$): o navio gira mais rápido que o planeta, a força centrífuga expande-se e a gravidade efetiva aparente cai ($g_{\text{aparente}} = g - a_E$), fazendo o navio pesar menos e flutuar ligeiramente mais alto na água. 2) Para navegação rumo ao Oeste ($v_x < 0$): a velocidade do navio desconta da velocidade de rotação da Terra ($\omega_{\text{total}} < \omega$). A força centrífuga para fora desaba ($a_E < 0$). O termo $2\omega v_x$ torna-se negativo, superando o termo quadrático, resultando em um aumento líquido na gravidade aparente ($g_{\text{aparente}} = g + |a_E|$). O navio pesa mais na balança gravimétrica. Em levantamentos gravimétricos marinhos, essa correção de Eötvös de dezenas de miligais é rigorosamente mandatória para que o mapa do relevo e densidade do assoalho submarino não seja falsificado pelo movimento do próprio navio."
        ),
        (
            r"A navegação marítima e aeronáutica moderna e o apontamento militar autônomo dependem da 'Girobússola' (ou Bússola Giroscópica), um instrumento eletromecânico baseado em um rotor giroscópico girando a altíssima rotação ($> 10.000 \text{ rpm}$) suspenso em uma montagem cardan com graus de liberdade e sujeito a um torque gravitacional restaurador. Ao contrário das bússolas magnéticas convencionais (que apontam para o Polo Norte Magnético e sofrem interferência de declinação magnética e blindagens de aço de navios de guerra), a girobússola alinha seu eixo de rotação espontânea e continuamente com o 'Norte Geográfico Verdadeiro'. Sob a mecânica giroscópica e a cinemática de rotação da Terra, qual é o princípio físico que força o eixo da girobússola a buscar o meridiano terrestre?",
            [
                r"A rotação da Terra impõe um torque inercial de precessão contínuo sobre o momento angular ($\vec{L}$) do rotor giroscópico; qualquer desvio angular em relação ao eixo polar da Terra gera uma precessão ortogonal que, amortecida mecanicamente, força o eixo do giroscópio a estacionar paralelamente à componente horizontal do eixo de rotação planetário, apontando infalivelmente para o Norte Geográfico real.",
                "A girobússola atua captando sinais de rádio emitidos pelo Polo Norte geográfico através de uma antena de cobre.",
                "O instrumento é feito de um ímã gigante que atrai os gelos da Groenlândia com força molecular.",
                "O eixo do giroscópio aponta para a Lua cheia e vira para o norte apenas quando a maré sobe nos portos.",
                "A girobússola não possui partes móveis sendo apenas um aplicativo de smartphone conectado ao Wi-Fi."
            ],
            "A",
            r"Princípios da conservação do momento angular e rigidez no espaço: Um rotor giroscópico pesado girando a alta velocidade angular $\vec{\omega}_g$ possui um enorme momento angular intrínseco $\vec{L} = I \vec{\omega}_g$. Pela Segunda Lei de Newton para rotações ($\vec{\tau} = d\vec{L}/dt$), na ausência de torques externos, o vetor $\vec{L}$ mantém sua orientação perfeitamente fixa no espaço inercial das estrelas distantes (rigidez giroscópica no espaço). Se um giroscópio livre fosse colocado na Terra, conforme o planeta gira a $15^\circ/\text{h}$, o eixo do giroscópio aparentaria inclinar-se e girar em relação ao horizonte local, acompanhando a rotação da esfera celeste.",
            r"Mecanismo de busca do meridiano e amortecimento meridiano: Para converter esse giroscópio livre em uma girobússola norteadora, introduz-se um controle pendular de gravidade (um lastro de mercúrio ou peso excêntrico que detecta a inclinação em relação ao horizonte local). Quando a rotação da Terra tenta inclinar o eixo do rotor para fora do plano horizontal, o peso pendular gera um torque gravitacional restaurador $\vec{\tau}$ perpendicular ao plano horizontal. Pela física da precessão giroscópica, o momento angular $\vec{L}$ move-se na direção do torque: $d\vec{L} = \vec{\tau} dt$. Essa precessão força o eixo do giroscópio a girar no plano horizontal em direção ao meridiano norte-sul local. Introduzindo-se um mecanismo de amortecimento viscoso secundário, as oscilações elípticas em torno do meridiano são suprimidas. O sistema atinge o equilíbrio mecânico estável único e exclusivo quando o eixo de rotação do rotor encontra-se perfeitamente alinhado com o meridiano geográfico local (paralelo à projeção horizontal da velocidade angular terrestre $\omega \cos\phi$). O instrumento trava no Norte Geográfico Verdadeiro (eixo de rotação da Terra) sem qualquer dependência do campo magnético, operando no interior de cascos blindados de submarinos nucleares imersos a centenas de metros de profundidade."
        ),
        (
            r"A circulação geral da atmosfera terrestre não se organiza como uma célula convectiva única gigante por hemisfério (como propôs George Hadley em 1735), mas fragmenta-se na clássica 'Estrutura Tricelular': Célula de Hadley (tropical), Célula de Ferrel (latitudes médias) e Célula Polar. Sob a dinâmica dos fluidos geofísicos em uma esfera em rápida rotação, explique por que a alta velocidade angular de rotação da Terra e o Efeito Coriolis quebram a circulação convectiva equatorial e forçam o ar aquecido dos trópicos a subsidiar nas latitudes de 30° Norte e Sul, gerando os grandes desertos da Terra (como o Saara e o Kalahari) e os ventos alísios de superfície.",
            [
                r"O ar aquecido ascende no Equador e viaja em altitude em direção aos polos; contudo, a intensa deflexão de Coriolis para o leste acelera os ventos zonais formando a corrente de jato subtropical e acumulando massa de ar, que perde calor e é forçada a subsidiar adiabaticamente nas latitudes de 30°, criando cinturões de alta pressão estáveis e hiperáridos (desertos) que alimentam os ventos alísios em direção ao Equador.",
                "A circulação em três células é provocada por motores a vapor instalados nas montanhas do Himalaia.",
                "O ar dos trópicos desce nas latitudes de 30 graus porque encontra uma barreira de gelo sólido no céu.",
                "A rotação da Terra empurra todo o oxigênio para os polos transformando os trópicos em vácuo espacial absoluto.",
                "Os desertos formam-se exclusivamente onde os meteoritos caíram durante a extinção dos dinossauros."
            ],
            "A",
            r"Instabilidade de Hadley e barreira dinâmica da conservação do momento angular: No Equador, o intenso aquecimento da radiação solar direta promove convecção profunda úmida na Zona de Convergência Intertropical (ZCIT). Massas de ar ascendem à alta troposfera e divergem em direção aos polos. Conforme a massa de ar desloca-se do Equador ($\phi = 0^\circ$, raio $R$) em direção a latitudes maiores ($\phi$, raio $r = R\cos\phi$), seu raio de giro em relação ao eixo polar da Terra diminui. Pela conservação inercial do momento angular absoluto da parcela de ar ($L = [u + \omega R \cos\phi] R \cos\phi = \text{constante}$), a velocidade zonal para o Leste ($u$) deve aumentar exponencialmente: $u(\phi) = \omega R \frac{\sin^2\phi}{\cos\phi}$. Ao atingir as latitudes de $25^\circ \text{ a } 30^\circ$, o vento do oeste atinge velocidades baroclínicas colossais ($> 130 \text{ km/h}$), formando a Corrente de Jato Subtropical (*Subtropical Jet*). O vento torna-se quase puramente zonal (oeste-leste), agindo como uma 'barreira dinâmica de Coriolis' intransponível que impede que a massa de ar continue sua viagem rumo aos polos na mesma célula.",
            r"Subsidência adiabática, gênese dos desertos e os ventos alísios: Esse bloqueio dinâmico na alta troposfera força a convergência e o acúmulo contínuo de massa de ar. Sem conseguir avançar para o norte/sul e perdendo calor por radiação infravermelha para o espaço, a massa de ar frio e desidratado é forçada a descer em direção ao solo (subsidência em larga escala). Durante a descida das camadas altas para a superfície, o ar sobreaquecido por compressão adiabática seca (esquentando cerca de $10^\circ\text{C}$ a cada quilômetro de descida), reduzindo sua umidade relativa a valores inferiores a 10%. Essa subsidência perene gera os Cinturões Globais de Alta Pressão Subtropical (Anticiclones Semi-permanentes), onde a formação de nuvens de chuva é impossibilitada, consolidando na faixa de $25^\circ \text{ a } 35^\circ$ em ambos os hemisférios os maiores desertos áridos da Terra (Saara, Arábia, Kalahari, Atacama e os desertos australianos). No solo, esse ar diverge: a porção que retorna ao Equador é defletida pela força de Coriolis para o Oeste, soprando de forma constante como os célebres Ventos Alísios (*Trade Winds* - alísios de nordeste no HN e de sudeste no HS), demonstrando como a rotação planetária dita o mapa ecológico da biosfera terrestre."
        ),
        (
            r"Na oceanografia física, a 'Espiral de Ekman' e o 'Transporte de Ekman' descrevem a resposta hidrodinâmica da coluna de água superficial dos oceanos ao atrito contínuo do vento em uma Terra em rotação. Descoberta pelo oceanógrafo sueco Vagn Walfrid Ekman em 1905 para explicar por que os icebergs no Ártico navegavam sistematicamente em um ângulo oblíquo à direção do vento, a teoria balanceia a tensão de cisalhamento do vento ($\vec{\tau}$), a viscosidade turbulenta vertical e a Força de Coriolis. De acordo com a solução matemática de Ekman para um oceano infinitamente profundo, qual é o ângulo de deflexão da correnteza superficial exata da água em relação à direção do vento e qual é a direção do transporte de massa de água integrado de toda a coluna de Ekman no Hemisfério Sul?",
            [
                r"A camada superficial de água deflete a exatamente 45° em relação ao vento (para a direita no Hemisfério Norte e para a esquerda no Hemisfério Sul); o transporte de massa líquido integrado em toda a profundidade da camada de Ekman desloca-se a exatamente 90° para a esquerda da direção do vento no Hemisfério Sul, deflagrando a ressurgência costeira de águas profundas frias e ricas em nutrientes.",
                "A água do mar move-se a 180 graus em sentido oposto ao vento fervendo em contato com a areia da praia.",
                "O ângulo de Ekman é nulo fazendo toda a água do oceano viajar em linha reta colidindo contra os continentes.",
                "O transporte de Ekman empurra a água para baixo dissolvendo o fundo do oceano em ácido clorídrico.",
                "A espiral de Ekman é um redemoinho gigante que engole navios no Triângulo das Bermudas."
            ],
            "A",
            r"Equações hidrodinâmicas de Ekman e equilíbrio de forças: Considere o vento soprando uniformemente na superfície do mar aberto ao longo do eixo $y$ com tensão de cisalhamento constante $\tau_y$. As equações hidrodinâmicas lineares estacionárias para a velocidade horizontal da água ($u$ no eixo $x$, $v$ no eixo $y$) em função da profundidade $z$ (onde $z \le 0$ para baixo) balanceiam a Força de Coriolis e a viscosidade turbulenta vertical $A_z$: $-f v = A_z \frac{d^2u}{dz^2}$ e $+f u = A_z \frac{d^2v}{dz^2}$, onde $f = 2\omega \sin(\phi)$ é o Parâmetro de Coriolis. A solução analítica expressa um perfil de velocidades helicoidal no qual o módulo da velocidade decai exponencialmente com a profundidade enquanto a direção angular gira continuamente: $u(z) = V_0 \cos(\pi/4 + z/D_E) e^{z/D_E}$ e $v(z) = V_0 \sin(\pi/4 + z/D_E) e^{z/D_E}$, onde $D_E = \pi \sqrt{2A_z / |f|}$ é a Profundidade de Ekman.",
            r"Deflexão superficial e o Transporte Líquido integrado na ressurgência costeira: Na superfície exata do mar ($z = 0$), a solução impõe que a corrente superficial flui a um ângulo de $\pi/4 = 45^\circ$ em relação ao vetor do vento (defletida para a direita do vento no Hemisfério Norte, onde $f > 0$, e para a esquerda do vento no Hemisfério Sul, onde $f < 0$). Conforme a profundidade $z$ aumenta, cada lâmina d'água subjacente sofre o atrito da lâmina superior e a Força de Coriolis adicional, girando progressivamente seu vetor velocidade para a esquerda (no HS) e diminuindo de intensidade até extinguir-se na profundidade $D_E$, desenhando a clássica *Espiral de Ekman*. Ao integrar o vetor de fluxo de massa $\vec{M}_E = \int_{-D_E}^0 \rho \vec{v}(z) \, dz$ em toda a espessura da camada, os componentes perpendiculares somam-se construtivamente enquanto os paralelos sofrem cancelamento destrutivo. O Transporte Líquido de Ekman ($\vec{M}_E$) move-se a um ângulo rigorosamente perpendicular de $90^\circ$ para a esquerda da direção do vento no Hemisfério Sul. Essa mecânica é a chave das riquezas pesqueiras marinhas: quando ventos sopram paralelos à costa (como na corrente de Humboldt no Peru/Chile ou em Cabo Frio no Rio de Janeiro), o Transporte de Ekman empurra a água superficial quente para longe da costa (offshore). Para repor o volume perdido, águas polares profundas da camada abissal (termoclina) ricas em nitratos e fosfatos sobem à superfície (*Ressurgência Costeira* ou *Upwelling*), alimentando floramentos maciços de fitoplâncton que sustentam os ecossistemas marinhos mais produtivos do planeta Terra."
        ),
        (
            r"O eixo de rotação instantâneo da Terra não intersecta a crosta sólida em pontos geograficamente imóveis, executando uma oscilação contínua complexa de pequena amplitude denominada 'Movimento do Polo' (*Polar Motion*). O componente periódico mais proeminente desse movimento foi descoberto pelo astrônomo americano Seth Carlo Chandler em 1891: a 'Oscilação de Chandler' (*Chandler Wobble*). Enquanto a mecânica clássica do corpo rígido indeformável de Euler previa que a rotação livre de um elipsoide achatado com a geometria da Terra deveria precessar com um período de cerca de 305 dias (o período de Euler: $\tau_E = \frac{A}{C - A} \frac{2\pi}{\omega}$), Chandler mediu empiricamente que o período real da oscilação da Terra é de aproximadamente 433 a 435 dias, com uma amplitude de deslocamento de cerca de 9 a 15 metros na superfície dos polos. Por que o período real de Chandler é quase 40% mais longo que o período teórico previsto por Euler e quais são os mecanismos geofísicos que atuam continuamente para excitar e manter essa oscilação sem que ela seja amortecida?",
            [
                r"O período estende-se de 305 para 433 dias porque a Terra não é um corpo perfeitamente rígido, mas um esferoide viscoelástico deformável dotado de oceanos fluidos que cedem centrifugamente ajustando o bulbo equatorial em resposta ao movimento; a oscilação é mantida contra o amortecimento viscoso pela redistribuição contínua de massa e pressão no fundo dos oceanos e na atmosfera impulsionada por grandes tempestades e terremotos.",
                "A oscilação de Chandler ocorre porque o núcleo da Terra é quadrado e bate nas paredes do manto a cada 433 dias.",
                "O período de Euler falhou porque os astrônomos esqueceram de incluir a gravidade do planeta Plutão nas equações.",
                "A Terra desloca-se quinze metros por dia para a esquerda devido à colisão diária de asteroides gigantes.",
                "O movimento do polo é uma ilusão causada pela dilatação térmica das lentes dos telescópios de vidro."
            ],
            "A",
            r"O modelo de Euler do corpo rígido versus a teoria da elasticidade de Newcomb: Leonhard Euler deduziu analiticamente no século XVIII que qualquer corpo rígido em rotação livre cujo tensor de inércia apresente simetria axial ($A = B \neq C$, onde $C$ é o momento de inércia polar e $A$ é o equatorial) deve apresentar uma oscilação harmônica livre (*nutação livre*) do eixo de rotação em relação ao eixo de figura se os dois eixos não coincidirem perfeitamente. Pela equação de Euler: $\tau_E = \frac{A}{C - A} \frac{1}{\omega}$. Utilizando o achatamento dinâmico da Terra derivado da precessão dos equinócios ($(C - A)/A \approx 1/305$), o período de Euler resultava em: $\tau_E \approx 305 \text{ dias siderais}$. Durante mais de um século, astrônomos procuraram uma oscilação de 10 meses e nada encontraram. Em 1891, Seth Chandler analisou dados observacionais de latitude e detectou uma oscilação real inequívoca com período de $\sim 433 \text{ dias}$. O astrônomo Simon Newcomb desvendou o mistério: a Terra não é uma rocha indeformável infinita; o manto terrestre possui elasticidade finita (comportando-se como um sólido viscoelástico governado pelos Números de Love geodésicos) e a superfície é coberta por oceanos de água líquida livre. Conforme o eixo de rotação oscila, o bulbo centrífugo de deformação equatorial deforma elasticamente a massa sólida e os oceanos acompanham o fluxo, amortecendo a restauração elástica do torque interno e reduzindo a frequência angular da oscilação, o que dilata o período em cerca de 40%: $\tau_{\text{real}} \approx 433 \text{ a } 435 \text{ dias}$.",
            r"Fontes de excitação geofísica e manutenção contra o amortecimento: Devido à fricção inelástica do manto e à dissipação viscosa de maré nos mares rasos, a oscilação livre de Chandler deveria ser completamente amortecida e extinguir-se em uma escala de tempo de 50 a 100 anos se não houvesse fontes contínuas de reexcitação mecânica. Estudos geodésicos espaciais modernos (VLBI, GPS e satélites gravimétricos GRACE) comprovaram que a Oscilação de Chandler é alimentada continuamente por processos dinâmicos turbulentos de redistribuição de massa na superfície do planeta: flutuações sazonais de pressão barométrica na atmosfera associadas à circulação eólica e, primordialmente, variações na pressão hidrostática no fundo oceânico causadas por correntes marinhas e ventos de tempestades profundas, com contribuições secundárias de grandes terremotos de subducção tectônica (como o sismo de Sumatra de 2004 e do Japão de 2011, que alteraram sutilmente o tensor de inércia $I_{ij}$). Essa dança contínua do eixo instantâneo em uma espiral de 9 metros no chão polar comprova que a rotação da Terra é um sistema dinâmico vivo em permanente acoplamento geofísico."
        ),
        (
            r"O célebre experimento histórico conduzido pelo físico húngaro Loránd Eötvös no final do século XIX (e refinado por Robert Dicke na década de 1960) forneceu a base empírica fundacional para o 'Princípio da Equivalência Fraco' de Albert Einstein, pedra angular da Teoria da Relatividade Geral. Eötvös utilizou uma sofisticadíssima Balança de Torção em um laboratório subterrâneo para testar se a 'Massa Inercial' ($m_i$, que resiste à aceleração de acordo com a Segunda Lei de Newton: $\vec{F} = m_i \vec{a}$) é rigorosamente equivalente à 'Massa Gravitacional' ($m_g$, que gera e responde ao campo gravitacional newtoniano: $\vec{F}_g = m_g \vec{g}_0$). Como Eötvös utilizou o equilíbrio sutil entre a atração gravitacional da Terra ($\propto m_g$) e a aceleração centrífuga da rotação terrestre ($\propto m_i$) atuando simultaneamente sobre materiais com composições químicas profundamente distintas (como platina, madeira, cobre e água) para testar a universalidade da queda livre com uma precisão monumental de 1 parte em $10^9$?",
            [
                r"Em latitudes médias, a gravidade newtoniana atrai a massa gravitacional para o centro da Terra enquanto a força centrífuga da rotação empurra a massa inercial perpendicularmente ao eixo polar; se materiais diferentes tivessem razões $m_g/m_i$ distintas, a força resultante efetiva sofreria torques assimétricos no braço da balança de torção, cuja ausência experimental provou que a aceleração gravitacional independe estritamente da composição química do corpo.",
                "Eötvös mediu a gravidade aquecendo blocos de platina até o ponto de fusão nuclear em um forno elétrico.",
                "A balança de torção funcionava atraindo o campo magnético da Lua durante o eclipse lunar total.",
                "O experimento de Eötvös foi refutado provando que a madeira cai duas vezes mais rápido que o chumbo no vácuo.",
                "A rotação da Terra impedia o funcionamento da balança que foi transferida para uma nave espacial em órbita."
            ],
            "A",
            r"Arquitetura vetorial do balanço de forças no experimento de Eötvös: Em uma latitude intermediária de Budapeste ($\phi \approx 47{,}5^\circ \text{ N}$), qualquer objeto na superfície terrestre está submetido a duas forças vetoriais de origens físicas categoricamente distintas: 1) A atração gravitacional newtoniana mútua em direção ao centro de massa da Terra: $\vec{F}_g = m_g \vec{g}_0$, onde $m_g$ é a massa gravitacional; 2) A força inercial centrífuga decorrente da rotação da Terra em torno de seu eixo polar: $\vec{F}_{\text{cf}} = m_i \omega^2 R \cos(\phi) \hat{\rho}$, onde $m_i$ é a massa inercial e $\hat{\rho}$ é o vetor unitário horizontal perpendicular ao eixo polar. Crucialmente, essas duas forças NÃO são paralelas: $\vec{F}_g$ aponta aproximadamente para o centro da Terra e $\vec{F}_{\text{cf}}$ atua perpendicularmente ao eixo de rotação da Terra, formando um ângulo oblíquo $\phi$ com o horizonte local.",
            r"O teste de torque na balança de torção e a universalidade de Einstein: Eötvös suspendeu uma haste horizontal rígida e leve equilibrada por um fio ultrafino de quartzo de torção. Em uma extremidade da haste, fixou uma amostra do material A (como platina) e, na outra extremidade, uma amostra do material B (como madeira ou cobre). A gravidade aparente efetiva que atua em cada massa é a resultante vetorial: $\vec{F}_{\text{efetivo}} = m_g \vec{g}_0 + m_i \vec{a}_{\text{cf}}$. Se a razão entre massa inercial e gravitacional dependesse da composição atômica, densidade nuclear ou energia de ligação eletrostática dos materiais ($\frac{m_{g, A}}{m_{i, A}} \neq \frac{m_{g, B}}{m_{i, B}}$), a componente horizontal centrífuga puxaria os dois pesos com ângulos sutis distintos em relação à vertical. Isso deflagraria um torque líquido não nulo sobre a haste no plano horizontal: $\tau_z \propto \left( \frac{m_g}{m_i}_A - \frac{m_g}{m_i}_B \right) \omega^2 R \sin\phi \cos\phi$. Eötvös monitorou o reflexo de feixes de luz em um espelho acoplado ao fio de quartzo com telescópios ópticos, girando a balança em $180^\circ$ sucessivamente. Nenhum torque residual de rotação foi detectado dentro da sensibilidade instrumental extrema de $\eta = \frac{2|a_A - a_B|}{a_A + a_B} < 10^{-9}$. A rotação da Terra serviu como uma gigantesca centrífuga planetária inercial natural que permitiu comprovar a identidade $m_i = m_g$, inspirando Albert Einstein a postular que a gravidade não é uma força newtoniana convencional, mas uma manifestação geométrica da curvatura do espaço-tempo."
        ),
        (
            r"A engenharia espacial de telecomunicações explora a rotação da Terra para posicionar satélites artificiais em 'Órbitas Geoestacionárias' (GEO). Um satélite geoestacionário descreve uma órbita circular direta no plano equatorial da Terra com um período orbital rigorosamente idêntico ao Período Sideral de rotação da Terra ($T_{\text{orb}} = T_{\text{sid}} = 86.164 \text{ s}$), de modo que o satélite parece pairar eternamente estacionário sobre o mesmo meridiano e latitude zero do globo terrestre, permitindo que antenas parabólicas no solo fiquem permanentemente fixas sem sistemas de rastreamento. Pela 3ª Lei de Kepler e pela Lei da Gravitação Universal ($G \frac{M_{\text{Terra}} m}{r^2} = m \omega^2 r$), deduza o raio orbital exato ($r$) do satélite a partir do centro da Terra e calcule sua altitude nominal ($h = r - R_{\text{Terra}}$) acima do nível do mar (adotando $G M_{\text{Terra}} \approx 3{,}986 \times 10^{14} \text{ m}^3/\text{s}^2$, $R_{\text{Terra}} = 6.378 \text{ km}$ e $\omega = 7{,}292 \times 10^{-5} \text{ rad/s}$).",
            [
                r"O raio orbital calculado é $r = \sqrt[3]{\frac{G M}{\omega^2}} = \sqrt[3]{\frac{3{,}986 \times 10^{14}}{(7{,}292 \times 10^{-5})^2}} \approx 42.164 \text{ km}$; subtraindo o raio equatorial da Terra ($R = 6.378 \text{ km}$), obtém-se a célebre altitude geoestacionária de $h \approx 35.786 \text{ km}$ acima do nível do mar.",
                "O raio orbital é de 500 quilômetros permitindo que os astronautas pulem do satélite diretamente nas cidades.",
                "A altitude de um satélite geoestacionário é de dez metros voando logo acima dos edifícios urbanos.",
                "O satélite fica ancorado ao Polo Sul por cabos de aço submarinos de alta resistência mecânica.",
                "A terceira lei de Kepler só se aplica aos anéis do planeta Saturno sendo proibida para satélites da Terra."
            ],
            "A",
            r"Dedução da mecânica orbital newtoniana para a órbita geoestacionária: Para que um satélite artificial mantenha-se em órbita circular estável sob a atração gravitacional central de um corpo primário de massa $M_{\text{Terra}}$, a força gravitacional newtoniana deve fornecer exatamente a força centrípeta necessária para manter a trajetória com velocidade angular orbital $\omega_{\text{orb}}$: $F_g = F_c \implies G \frac{M_{\text{Terra}} m}{r^2} = m \omega_{\text{orb}}^2 r$. Simplificando a massa do satélite $m$ e isolando o raio orbital $r$: $r^3 = \frac{G M_{\text{Terra}}}{\omega_{\text{orb}}^2} \implies r = \sqrt[3]{\frac{G M_{\text{Terra}}}{\omega_{\text{orb}}^2}}$.",
            r"Condição geoestacionária e cálculo da altitude de Clarke: A condição de sincronismo estrito que define o satélite geoestacionário (idealizado pioneiramente pelo autor e cientista Arthur C. Clarke em 1945) exige que a velocidade angular orbital do satélite seja rigorosamente igual à velocidade angular de rotação axial da Terra em relação ao referencial inercial sideral: $\omega_{\text{orb}} = \omega_{\text{Terra}} = 7{,}292115 \times 10^{-5} \text{ rad/s}$ ($T = 86.164{,}1 \text{ s}$). Substituindo a constante gravitacional geocêntrica padrão ($G M_{\text{Terra}} = 3{,}986004418 \times 10^{14} \text{ m}^3/\text{s}^2$): $r^3 = \frac{3{,}9860044 \times 10^{14}}{(7{,}292115 \times 10^{-5})^2} = \frac{3{,}9860044 \times 10^{14}}{5{,}31749 \times 10^{-9}} \approx 7{,}496025 \times 10^{22} \text{ m}^3$. Extraindo a raiz cúbica: $r = \sqrt[3]{7{,}496025 \times 10^{22}} \approx 4{,}216417 \times 10^7 \text{ metros} \approx 42.164 \text{ quilômetros}$. Esse é o raio orbital a partir do centro da Terra. Para calcular a altitude nominal ($h$) acima do nível médio dos oceanos na Linha do Equador ($R_{\text{eq}} \approx 6.378 \text{ km}$): $h = r - R_{\text{eq}} = 42.164 \text{ km} - 6.378 \text{ km} = 35.786 \text{ quilômetros}$ (a clássica órbita do 'Cinturão de Clarke'). Se o satélite estivesse mais baixo, orbitaria mais rápido que a rotação da Terra (viajando de oeste para leste no céu); se estivesse mais alto, orbitaria mais lento (parecendo retroceder de leste para oeste). A exatos 35.786 km no plano do Equador, o satélite e a rotação da Terra movem-se em perfeita sincronia angular, tornando-o o satélite imóvel aparente que viabiliza a televisão, meteorologia e comunicações globais da sociedade moderna."
        ),
        (
            r"A Relatividade Geral de Albert Einstein prevê um efeito gravitomagnético sutil e extraordinário decorrente da rotação da Terra sobre a geometria do espaço-tempo quadridimensional circundante: o 'Efeito Lense-Thirring' ou 'Arrasto de Referenciais' (*Frame-Dragging*). De acordo com as equações de campo de Einstein, um corpo massivo em rotação (com momento angular $\vec{J}$) não apenas curva o espaço-tempo estaticamente com sua massa, mas 'arrasta' e torce a própria métrica do espaço-tempo em torno de seu eixo polar como se fosse um fluido viscoso giratório. Em 2004, a NASA lançou a missão espacial de física fundamental 'Gravity Probe B', equipada com os quatro giroscópios mecânicos de quartzo mais perfeitamente esféricos já fabricados pela humanidade mantidos a $1{,}8 \text{ Kelvin}$ em órbita polar a 642 km de altitude. Qual foi a taxa de precessão secular por arrasto de referenciais de Lense-Thirring prevista pela Relatividade Geral e confirmada pelos giroscópios da Gravity Probe B?",
            [
                r"A Relatividade Geral previu uma taxa de precessão por arrasto de referenciais de Lense-Thirring de cerca de $\Omega_{\text{LT}} \approx -39{,}2 \text{ milissegundos de arco por ano}$ ($-0{,}0392''/\text{ano}$) no plano equatorial; a sonda Gravity Probe B mediu experimentalmente $-37{,}2 \pm 7{,}2 \text{ mas/ano}$, confirmando de forma direta e espetacular que a rotação da Terra torce o próprio tecido do espaço-tempo do Universo.",
                "A sonda mediu que a Terra não possui rotação comprovando que todos os satélites orbitam em volta do Sol.",
                "O efeito Lense-Thirring faz o tempo correr para trás no polo sul a uma taxa de dez horas por século.",
                "Os giroscópios da Gravity Probe B derreteram no vácuo espacial devido ao atrito com a cauda de cometas.",
                "A relatividade geral falhou demonstrando que o espaço-tempo é uma substância sólida rígida feita de éter."
            ],
            "A",
            r"O formalismo gravitomagnético de Lense-Thirring na Relatividade Geral: Na teoria da gravitação de Einstein, em regimes de campo fraco e velocidades lentas comparadas à luz ($v \ll c$), as equações de campo linearizadas assemelham-se formalmente às equações de Maxwell do eletromagnetismo (o Gravitoeletromagnetismo - GEM). A densidade de massa atua como carga gravitoelétrica (gerando a aceleração gravitacional estática de Newton), enquanto a densidade de corrente de massa gerada pelo fluxo de matéria em rotação atua como corrente gravitomagnética, induzindo um campo gravitomagnético dipolar axial: $\vec{B}_g = \frac{G}{c^2 r^3} [ 3(\vec{J} \cdot \hat{r})\hat{r} - \vec{J} ]$, onde $\vec{J} = \frac{2}{5} M R^2 \vec{\omega}$ é o momento angular intrínseco de rotação da Terra ($J \approx 7{,}05 \times 10^{33} \text{ kg}\cdot\text{m}^2/\text{s}$).",
            r"Precessão giroscópica relativisticamente acoplada e os resultados da Gravity Probe B: Um giroscópio com momento angular próprio $\vec{S}$ orbitando em um campo gravitomagnético $\vec{B}_g$ sofre um torque relativístico de precessão por acoplamento dipolar: $\frac{d\vec{S}}{dt} = \vec{\Omega}_{\text{LT}} \times \vec{S}$, onde $\vec{\Omega}_{\text{LT}} = \frac{G}{2c^2 r^3} [ \frac{3(\vec{J} \cdot \vec{r})\vec{r}}{r^2} - \vec{J} ]$ é a velocidade angular de precessão de Lense-Thirring. Na órbita polar circular da Gravity Probe B ($r = 6.378 + 642 = 7.020 \text{ km}$), a integração analítica ao longo de uma órbita completa produz duas precessões ortogonais: 1) A precessão geodésica (decorrente da curvatura estática do espaço-tempo de Schwarzschild): $\Omega_{\text{geod}} = -6.606 \text{ milissegundos de arco/ano}$ no plano orbital norte-sul; 2) A precessão de arrasto de referenciais de Lense-Thirring (induzida puramente pela rotação da Terra): $\Omega_{\text{LT}} = -39{,}2 \text{ milissegundos de arco/ano}$ ($-39{,}2 \text{ mas/ano}$) na direção leste-oeste perpendicular à órbita. Após anos de filtragem rigorosa de ruídos eletrostáticos, o relatório final da NASA e da Universidade de Stanford publicado em 2011 registrou a medição experimental: $\Omega_{\text{LT, medido}} = -37{,}2 \pm 7{,}2 \text{ mas/ano}$, em perfeito acordo estatístico com a teoria de Einstein, consolidando que o movimento de rotação da Terra não apenas rege os dias e as noites, mas molda ativamente a trama geométrica do espaço-tempo cósmico."
        ),
        (
            r"No sensoriamento remoto espacial e monitoramento ambiental por satélites de observação da Terra (como os satélites Landsat, Sentinel e CBERS), utiliza-se amplamente a 'Órbita Heliossíncrona' (SSO, *Sun-Synchronous Orbit*). Essa órbita polar ligeiramente retrógrada (com inclinação orbital típica de $i \approx 98^\circ$) é projetada com extrema precisão orbital para que a precessão nodal dos planos orbitais — induzida pelo torque gravitacional do achatamento equatorial da Terra (o harmônico esférico $J_2 \approx 1{,}0826 \times 10^{-3}$) — avance em longitude na taxa de $\dot{\Omega} \approx 0{,}9856^\circ \text{ por dia}$ ($360^\circ / 365{,}25 \text{ dias}$), exatamente igual à velocidade média de translação da Terra ao redor do Sol. Qual é a imensa vantagem prática e cartográfica dessa sincronia para a fotografia de satélite e qual a conexão direta dessa órbita com a estabilidade do movimento aparente da sombra do gnômon?",
            [
                r"A precessão nodal sincronizada com a translação faz com que o plano da órbita do satélite mantenha um ângulo angular rigorosamente constante com a linha Terra-Sol, de modo que o satélite cruza qualquer latitude sempre na mesma hora solar local e com o mesmo ângulo de iluminação e sombra do solo, permitindo comparações temporais consistentes de desmatamento e safras agrícolas sem distorções de sombras.",
                "A órbita heliossíncrona faz o satélite voar dentro da coroa solar para recarregar as baterias de lítio.",
                "O satélite heliossíncrono viaja à velocidade da luz para fotografar a Terra no escuro sem precisar de câmeras.",
                "A inclinação de 98 graus foi adotada para desviar das constelações perigosas do zodíaco babilônico.",
                "Essa órbita paralisa a rotação da Terra durante os segundos em que as fotos são enviadas aos computadores."
            ],
            "A",
            r"Mecânica da perturbação gravitacional do achatamento $J_2$: A Terra não é uma esfera newtoniana homogênea, mas um geoide oblato cujo raio equatorial excede o polar em $\approx 21{,}4 \text{ km}$. Na expansão do potencial gravitacional em harmônicos esféricos e polinômios de Legendre: $V(r, \phi) = -\frac{GM}{r} [ 1 - J_2 \left(\frac{R}{r}\right)^2 \frac{3\sin^2\phi - 1}{2} + \dots ]$, o termo de segunda ordem $J_2 \approx 1{,}08263 \times 10^{-3}$ representa a atração anômala da protuberância de massa equatorial. Para um satélite artificial em órbita inclinada $i$, essa assimetria de massa exerce um torque gravitacional restaurador que puxa o satélite em direção ao equador, forçando a linha dos nós orbitais (a interseção do plano da órbita com o plano equatorial) a precessionar continuamente no espaço com taxa angular dada pela teoria clássica de perturbações orbitais de Gauss: $\dot{\Omega} = -\frac{3}{2} J_2 \left(\frac{R}{p}\right)^2 n \cos(i)$, onde $n = \sqrt{GM/a^3}$ é o movimento médio e $p = a(1-e^2)$ é o parâmetro orbital.",
            r"Sincronização angular e estabilidade da iluminação solar: Em uma órbita convencional, o plano orbital ficaria fixo no espaço inercial enquanto a Terra orbitava o Sol; ao longo dos meses, a iluminação do solo abaixo do satélite mudaria drasticamente de sol pleno ao meio-dia para escuridão total da meia-noite, arruinando qualquer série temporal de imagens. Na Órbita Heliossíncrona, ajusta-se a altitude orbital ($a \approx 7.000 \text{ km}$, $h \approx 600 \text{ a } 800 \text{ km}$) e adota-se uma órbita ligeiramente retrógrada ($i > 90^\circ \implies \cos(i) < 0$). O sinal negativo de $\cos(i)$ cancela o sinal negativo da equação, fazendo a precessão nodal avançar para o Leste: $\dot{\Omega} > 0$. Calibra-se a inclinação (ex: $i = 98{,}2^\circ$) para que a taxa de precessão coincida exatamente com a velocidade de rotação da Terra ao redor do Sol: $\dot{\Omega} = \frac{360^\circ}{365{,}2422 \text{ dias}} \approx 0{,}9856^\circ \text{ por dia} \approx 1{,}991 \times 10^{-7} \text{ rad/s}$. O plano orbital gira no espaço em perfeita sincronia com o avanço das estações. Consequentemente, o satélite cruza a Linha do Equador e qualquer paralelo sempre na exata mesma hora solar local (ex: sempre às 10h30min da manhã local). Sob a ótica do gnômon, como a hora solar e a altitude solar são mantidas rigorosamente estáveis a cada passagem orbital, o comprimento e a orientação das sombras dos edifícios, árvores e relevo no solo são idênticos em passagens de janeiro ou de julho. Isso permite que algoritmos computacionais de inteligência artificial comparem imagens de satélite tiradas com anos de intervalo e detectem desmatamentos na Amazônia, expansão urbana ou quebras de safra sem que as variações no ângulo da sombra do Sol mascarem os dados biofísicos reais da superfície da Terra."
        )
    ]

    # Processa as 20 questões básicas
    for i, (enunciado, alts, gab, exp) in enumerate(basicas, 1):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF05CI11 | dificuldade: basico | objeto: movimento-rotacao-terra-movimento-aparente-astros -->")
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
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF05CI11 | dificuldade: intermediario | objeto: movimento-rotacao-terra-movimento-aparente-astros -->")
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
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF05CI11 | dificuldade: dificil | objeto: movimento-rotacao-terra-movimento-aparente-astros -->")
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
    lines.append("- HEWITT, Paul G. Física Conceitual. 12. ed. Porto Alegre: Bookman, 2015.")
    lines.append("- NUSSENZVEIG, H. Moysés. Curso de Física Básica: 1 - Mecânica. 5. ed. São Paulo: Blucher, 2013.")
    lines.append("- OLIVEIRA FILHO, Kepler de Souza; SARAIVA, Maria de Fátima Oliveira. Astronomia e Astrofísica. 3. ed. São Paulo: Livraria da Física, 2014.")
    lines.append("- TIPLER, Paul A.; MOSCA, Gene. Física para Cientistas e Engenheiros: Volume 1. 6. ed. Rio de Janeiro: LTC, 2009.")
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

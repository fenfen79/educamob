# -*- coding: utf-8 -*-
"""
Gerador de Lista de Exercícios - Ciências 8º Ano
Capítulo 12: Fases da Lua e Eclipses
Código BNCC: EF08CI12
Total: 60 questões (20 básicas, 20 intermediárias, 20 difíceis)
"""

import os
import random
import re
import subprocess

questoes_basicas = [
    (
        "Por que observamos diferentes fases da Lua ao longo de um ciclo lunar de aproximadamente 29,5 dias?",
        [
            "Porque a Lua orbita a Terra e, dependendo de suas posições relativas em relação ao Sol, vemos frações variáveis de sua metade iluminada.",
            "Porque a sombra da Terra cobre a Lua todas as semanas mudando seu formato.",
            "Porque a Lua é um corpo luminoso que acende e apaga suas próprias lâmpadas internas.",
            "Porque as nuvens da atmosfera terrestre cobrem metade da Lua a cada sete dias.",
            "Porque a Lua encolhe e cresce fisicamente de tamanho a cada ciclo mensal."
        ],
        "A",
        "Causa das fases da Lua: A Lua é um corpo iluminado pelo Sol (50% de sua superfície está sempre iluminada); conforme ela translada ao redor da Terra, a porção visível dessa metade iluminada a partir da Terra varia ciclicamente."
    ),
    (
        "Qual é a fase da Lua em que sua face voltada para a Terra não recebe luz solar direta, tornando-a invisível no céu noturno?",
        [
            "Lua Nova.",
            "Lua Cheia.",
            "Quarto Crescente.",
            "Quarto Minguante.",
            "Lua Gibosa Iluminada."
        ],
        "A",
        "Lua Nova: Ocorre quando a Lua se encontra entre a Terra e o Sol (em conjunção); a face voltada para a Terra é a face não iluminada pelo Sol, nascendo e se pondo aproximadamente junto com o Sol."
    ),
    (
        "Em qual fase lunar a Terra encontra-se posicionada entre o Sol e a Lua, permitindo que toda a face lunar voltada para nós fique 100% iluminada?",
        [
            "Lua Cheia.",
            "Lua Nova.",
            "Quarto Crescente.",
            "Quarto Minguante.",
            "Lua Invisível."
        ],
        "A",
        "Lua Cheia: Na oposição, a face voltada para a Terra está totalmente iluminada pela luz solar direta, nascendo no horizonte leste ao pôr do sol e se pondo no oeste ao amanhecer."
    ),
    (
        "Por que vemos sempre a mesma face da Lua voltada para a Terra (existindo uma chamada 'face oculta' da Lua)?",
        [
            "Porque o período de rotação da Lua em torno do seu próprio eixo é rigorosamente igual ao seu período de translação (revolução) ao redor da Terra.",
            "Porque a Lua não gira em torno de seu próprio eixo, permanecendo imóvel no espaço.",
            "Porque a gravidade do Sol impede que a Lua realize qualquer movimento giratório.",
            "Porque a outra metade da Lua é feita de vidro transparente invisível aos olhos.",
            "Porque a Terra gira cem vezes mais rápido que todos os planetas do Sistema Solar."
        ],
        "A",
        "Rotação síncrona: O acoplamento de maré gravitacional entre a Terra e a Lua sincronizou o período de rotação lunar com o de sua translação orbital (~27,3 dias), fazendo com que o satélite mantenha sempre o mesmo hemisfério voltado para nós."
    ),
    (
        "Qual é o alinhamento astronômico espacial dos três corpos celestes durante a ocorrência de um Eclipse Solar?",
        [
            "Sol - Lua - Terra (a Lua interpõe-se exatamente entre o Sol e a Terra).",
            "Sol - Terra - Lua (a Terra interpõe-se exatamente entre o Sol e a Lua).",
            "Terra - Sol - Lua (o Sol fica posicionado entre a Terra e a Lua).",
            "Lua - Sol - Terra (o Sol é eclipsado por Júpiter e Marte).",
            "Lua - Terra - Sol (a Terra emite luz própria sobre a Lua)."
        ],
        "A",
        "Geometria do eclipse solar: Ocorre quando a Lua Nova passa pela linha dos nós e projeta sua sombra (cone de umbra e penumbra) sobre uma estreita faixa da superfície da Terra."
    ),
    (
        "Em qual fase da Lua pode ocorrer um Eclipse Lunar?",
        [
            "Exclusivamente na fase de Lua Cheia.",
            "Exclusivamente na fase de Lua Nova.",
            "Apenas durante o Quarto Crescente.",
            "Apenas durante o Quarto Minguante.",
            "Em qualquer dia do mês, independentemente da fase."
        ],
        "A",
        "Eclipse lunar e Lua Cheia: Só pode ocorrer quando a Terra se interpõe entre o Sol e a Lua, o que corresponde geometricamente à posição de oposição (Lua Cheia)."
    ),
    (
        "Por que NÃO ocorrem eclipses lunares a cada Lua Cheia e eclipses solares a cada Lua Nova?",
        [
            "Porque a órbita da Lua ao redor da Terra está inclinada em cerca de 5 graus em relação ao plano da órbita da Terra ao redor do Sol (eclíptica).",
            "Porque a Lua perde sua sombra quando o céu está limpo e sem nuvens.",
            "Porque o Sol se apaga durante a noite impedindo a formação de sombras espaciais.",
            "Porque a Terra muda de formato geométrico a cada quinze dias no espaço.",
            "Porque os eclipses são fenômenos produzidos artificialmente por telescópios astronômicos."
        ],
        "A",
        "Inclinação orbital lunar: A inclinação de aproximadamente 5,14° faz com que, na maioria das luas novas e cheias, a Lua passe acima ou abaixo do plano orbital terrestre; eclipses só ocorrem quando a Lua cruza os pontos de intersecção chamados 'nós lunares'."
    ),
    (
        "O que é a 'umbra' e a 'penumbra' na formação de sombras durante os eclipses?",
        [
            "A umbra é a região de sombra total onde toda a luz da fonte é bloqueada; a penumbra é a região de sombra parcial onde apenas uma fração da fonte de luz é ocultada.",
            "A umbra é uma nuvem de chuva e a penumbra é uma tempestade de areia lunar.",
            "A umbra ocorre apenas de dia e a penumbra ocorre exclusivamente à meia-noite.",
            "A umbra é a cor azul do céu e a penumbra é a cor vermelha do pôr do sol.",
            "A umbra é formada por espelhos de vidro e a penumbra por lentes de aumento."
        ],
        "A",
        "Conceitos ópticos de umbra e penumbra: Como o Sol é uma fonte de luz extensa, corpos opacos como a Terra e a Lua projetam um cone central escuro de sombra completa (umbra) circundado por uma zona periférica de transição iluminada parcialmente (penumbra)."
    ),
    (
        "Qual tipo de eclipse solar é observado por um observador terrestre que se encontra situado exatamente na região da Terra coberta pela 'umbra' lunar?",
        [
            "Eclipse Solar Total.",
            "Eclipse Solar Parcial.",
            "Eclipse Solar Penumbral.",
            "Eclipse Lunar Total.",
            "Eclipse Anular Invisível."
        ],
        "A",
        "Eclipse solar total: Ocorre quando o disco da Lua cobre 100% do disco solar para observadores localizados na trajetória da umbra, permitindo a observação da coroa solar (atmosfera externa do Sol)."
    ),
    (
        "Durante um eclipse lunar total, a Lua não fica completamente invisível, mas adquire uma coloração avermelhada característica (conhecida popularmente como 'Lua de Sangue'). Por que isso acontece?",
        [
            "Porque a atmosfera da Terra filtra e refrata os raios solares, espalhando a luz azul e desviando os comprimentos de onda vermelhos para dentro do cone de sombra da Terra.",
            "Porque a poeira de ferrugem do solo marciano é soprada pelo vento solar até a Lua.",
            "Porque a superfície da Lua aquece até entrar em combustão e queimar como brasa viva.",
            "Porque os oceanos da Terra refletem sua água avermelhada diretamente sobre a Lua.",
            "Porque o Sol explode temporariamente e emite apenas luz vermelha por duas horas."
        ],
        "A",
        "Espalhamento de Rayleigh e refração atmosférica: A luz solar atravessa a borda da atmosfera terrestre; os gases atmosféricos espalham a luz azul (menor comprimento de onda) e refratam os raios vermelhos (maior comprimento de onda) em direção à sombra projetada sobre a Lua."
    ),
    (
        "O que caracteriza um Eclipse Solar Anular?",
        [
            "A Lua passa exatamente na frente do Sol, mas, por estar mais distante da Terra (próxima ao apogeu), seu diâmetro aparente é menor que o do Sol, deixando visível um 'anel de fogo' brilhante ao redor.",
            "A Lua se parte em dois pedaços que giram em direções opostas ao redor da Terra.",
            "O Sol se transforma em um quadrado geométrico perfeito durante dez minutos.",
            "A Terra é coberta por uma camada de gelo em menos de cinco minutos.",
            "A Lua reflete apenas a luz das estrelas sem nenhuma interferência solar."
        ],
        "A",
        "Eclipse solar anular: Ocorre quando a Lua está no apogeu (ponto mais distante de sua órbita elíptica); seu tamanho angular não é suficiente para cobrir todo o disco solar, resultando no anel luminoso (antumbra)."
    ),
    (
        "Qual é o tempo aproximado de duração de um ciclo completo das quatro fases da Lua (mês sinódico ou lunação)?",
        [
            "Aproximadamente 29,5 dias.",
            "Exatamente 365 dias.",
            "Cerca de 24 horas.",
            "Exatamente 7 dias.",
            "Cerca de 10 anos."
        ],
        "A",
        "Mês sinódico (lunação): Período de ~29,53 dias necessário para a Lua passar por todas as suas fases e retornar à mesma posição angular em relação ao Sol vista da Terra."
    ),
    (
        "Ao observar a Lua crescente no hemisfério Sul, qual é o formato visual característico que sua porção iluminada assume no céu?",
        [
            "Formato semelhante à letra 'C' invertida (ou letra 'C' no hemisfério Sul: no hemisfério sul a Lua crescente tem a curva voltada para o leste, parecendo um 'C').",
            "Formato de uma estrela de cinco pontas brilhantes.",
            "Formato de um círculo com um triângulo preto no meio.",
            "Formato de uma linha reta horizontal que divide o céu.",
            "Formato de um quadrado amarelo com bordas vermelhas."
        ],
        "A",
        "Morfologia das fases nos hemisférios: No hemisfério Sul, a Lua Crescente é iluminada do lado esquerdo (oeste/leste), assemelhando-se à letra 'C', enquanto a Minguante assemelha-se à letra 'D' (regra mnemônica do hemisfério Sul)."
    ),
    (
        "O que são os 'nós lunares' na mecânica celeste do sistema Terra-Lua?",
        [
            "Os dois pontos de intersecção geométrica entre o plano da órbita lunar e o plano da órbita da Terra (plano da eclíptica).",
            "Cordas gravitacionais físicas que amarram a Lua aos polos norte e sul da Terra.",
            "Crateras vulcânicas gigantes localizadas no centro do satélite natural.",
            "Satélites artificiais lançados pelo ser humano para monitorar o clima da Terra.",
            "Cadeias de montanhas rochosas que dividem o lado visível do lado oculto da Lua."
        ],
        "A",
        "Nós lunares: Ponto de intersecção orbital (Nó Ascendente e Nó Descendente); eclipses só ocorrem quando a Lua Nova ou Cheia se encontra próxima a esses nós alinhados ao Sol."
    ),
    (
        "Por que é PERIGOSO olhar diretamente para o Sol durante um eclipse solar a olho nu ou com óculos escuros comuns?",
        [
            "Porque a radiação ultravioleta e infravermelha concentrada queima a retina de forma irreversível e indolor, podendo causar cegueira permanente.",
            "Porque o Sol emite gases tóxicos que sufocam os pulmões do observador na Terra.",
            "Porque a gravidade do eclipse solar puxa os olhos para fora da cavidade ocular.",
            "Porque a Lua reflete raios laser artificiais em direção à cabeça das pessoas.",
            "Porque a luz do eclipse solar transforma a água do corpo humano em chumbo líquido."
        ],
        "A",
        "Segurança na observação solar: O Sol nunca deve ser observado sem filtros astronômicos certificados (como vidro de soldador tonalidade 14 ou filtros de Mylar específicos); óculos escuros, filmes de raio-X e vidros fumê não barram radiação térmica destrutiva."
    ),
    (
        "Em relação à visibilidade geográfica, por que um eclipse lunar total pode ser visto por muito mais pessoas no mundo do que um eclipse solar total?",
        [
            "Porque o eclipse lunar pode ser observado por qualquer pessoa em todo o hemisfério da Terra onde é noite, enquanto o eclipse solar total é visível apenas em uma faixa terrestre estreita de poucos quilômetros percorrida pela umbra da Lua.",
            "Porque o eclipse lunar dura dez anos ininterruptos e o eclipse solar dura um segundo.",
            "Porque o eclipse solar só pode ser visto por pessoas que viajam em aviões a jato supersônicos.",
            "Porque a Lua é dez vezes maior que o planeta Terra e cobre todo o céu diurno.",
            "Porque o governo proíbe a população de olhar para o céu durante os eclipses solares."
        ],
        "A",
        "Abrangência dos eclipses: A sombra da Terra é imensa comparada à Lua, cobrindo todo o satélite durante a noite; já a sombra da Lua projetada na Terra tem um ápice estreito (faixa de totalidade de ~100 a 250 km de largura)."
    ),
    (
        "Como as fases da Lua influenciam a amplitude das marés oceânicas na Terra?",
        [
            "Nas luas Nova e Cheia, as forças gravitacionais do Sol e da Lua somam-se, provocando marés de máxima amplitude (marés de sizígia ou vivas); nos quartos crescente e minguante, atuam em ângulo reto, gerando marés de menor amplitude (marés de quadratura ou mortas).",
            "A Lua não exerce nenhuma atração gravitacional sobre as águas da Terra em nenhuma fase.",
            "As marés só sobem quando a Lua cai no oceano durante a madrugada.",
            "A água do mar evapora completamente durante a Lua Nova voltando na Lua Cheia.",
            "O vento solar empurra os navios para a praia apenas durante o Quarto Minguante."
        ],
        "A",
        "Marés de sizígia e quadratura: O alinhamento Sol-Terra-Lua maximiza o gradiente gravitacional sobre a hidrosfera na sizígia (marés altas mais altas e baixas mais baixas); em quadratura (90°), as forças parcialmente se cancelam."
    ),
    (
        "Qual é a fase da Lua que se segue imediatamente à fase de Quarto Crescente?",
        [
            "Lua Gibosa Crescente (caminhando em direção à Lua Cheia).",
            "Lua Nova.",
            "Quarto Minguante.",
            "Eclipse Solar Anular.",
            "Lua Invisível Total."
        ],
        "A",
        "Sequência das fases: Lua Nova -> Crescente -> Quarto Crescente -> Gibosa Crescente -> Lua Cheia -> Gibosa Minguante -> Quarto Minguante -> Minguante -> Lua Nova."
    ),
    (
        "O que é a 'luz cinérea' que às vezes observamos na parte escura da Lua nos primeiros dias após a Lua Nova?",
        [
            "A iluminação fraca da face escura da Lua causada pela luz solar refletida pela própria Terra em direção à Lua.",
            "A queima de florestas e matas na superfície lunar observada por telescópios.",
            "A luz gerada por usinas nucleares instaladas por astronautas no lado oculto.",
            "O reflexo da luz das estrelas cadentes que colidem com a poeira espacial.",
            "Um defeito óptico que ocorre exclusivamente nos olhos de pessoas que usam óculos."
        ],
        "A",
        "Luz cinérea (brilho da Terra): Leonardo da Vinci foi um dos primeiros a explicar que a porção escura da Lua Nova/Crescente é suavemente visível devido ao reflexo da luz solar pela Terra (Terra Cheia vista da Lua)."
    ),
    (
        "Qual é a duração máxima típica da fase de totalidade de um eclipse solar na superfície da Terra?",
        [
            "Geralmente dura de 2 a 7 minutos em um ponto geográfico fixo.",
            "Dura aproximadamente quarenta e oito horas seguidas.",
            "Dura exatamente trinta dias consecutivos.",
            "Dura menos de um milésimo de segundo.",
            "Dura seis meses durante o inverno e seis meses no verão."
        ],
        "A",
        "Duração do eclipse solar total: Devido à velocidade da órbita lunar (~1 km/s) e à rotação da Terra, a sombra da umbra desloca-se rapidamente pela superfície, proporcionando escuridão total máxima de cerca de 7,5 minutos no ponto de maior duração."
    )
]

questoes_intermediarias = [
    (
        "A coincidência cósmica que viabiliza a ocorrência de eclipses solares totais espetaculares na Terra decorre de uma relação geométrica extraordinária entre os tamanhos e as distâncias do Sol e da Lua. Qual é essa relação proporcional?",
        [
            "O Sol é cerca de 400 vezes maior em diâmetro linear que a Lua, mas encontra-se aproximadamente 400 vezes mais distante da Terra do que a Lua, fazendo com que ambos apresentem praticamente o mesmo diâmetro angular no céu (cerca de 0,5 grau).",
            "O Sol e a Lua possuem rigorosamente o mesmo tamanho físico de dez mil quilômetros de largura.",
            "A Lua é dez vezes maior que o Sol e fica localizada a apenas cem metros acima das nuvens.",
            "O Sol é feito de gelo e a Lua é feita de fogo com massas e densidades idênticas.",
            "A distância da Terra à Lua é exatamente igual à distância da Terra até o planeta Netuno."
        ],
        "A",
        "Diâmetros angulares do Sol e da Lua: O diâmetro do Sol (~1.392.000 km) é ~400 vezes o lunar (~3.474 km); como a distância Sol-Terra (~150 milhões de km) é ~400 vezes a distância Terra-Lua (~384.000 km), ambos subtendem ~0,5° no céu da Terra."
    ),
    (
        "Qual é a diferença fundamental entre o 'mês sideral' e o 'mês sinódico' da Lua?",
        [
            "O mês sideral (27,3 dias) é o tempo que a Lua leva para completar uma órbita de 360 graus em relação às estrelas fixas; o mês sinódico (29,5 dias) é o tempo necessário para completar um ciclo de fases em relação ao Sol, sendo mais longo porque a Terra também se moveu ao redor do Sol durante esse período.",
            "O mês sideral é o mês de trinta dias do calendário civil e o mês sinódico ocorre apenas em anos bissextos.",
            "O mês sideral é calculado pela respiração dos astronautas e o sinódico pelo movimento dos cometas.",
            "Não existe diferença, sendo dois nomes antigos criados por astrólogos medievais para o mesmo fenômeno.",
            "O mês sinódico dura exatamente vinte e quatro horas e o sideral dura cem anos inteiros."
        ],
        "A",
        "Diferença entre mês sideral e sinódico: Enquanto a Lua orbita a Terra em 27,3 dias, a Terra avança cerca de 27° em sua órbita ao redor do Sol; para que a Lua realinhe suas fases em relação ao Sol, ela precisa percorrer mais ~2,2 dias de órbita, totalizando 29,5 dias."
    ),
    (
        "O famoso experimento astronômico realizado na cidade de Sobral, no Ceará, durante o eclipse solar total de 29 de maio de 1919, entrou para a história da ciência mundial. Qual previsão teórica de qual cientista célebre foi comprovada por meio desse evento astronômico?",
        [
            "A Teoria da Relatividade Geral de Albert Einstein, comprovando que a massa do Sol curva o espaço-tempo ao seu redor e desvia a trajetória da luz de estrelas que passavam rente à borda solar.",
            "A teoria geocêntrica de Cláudio Ptolomeu, provando que todos os astros giravam em torno de Sobral.",
            "A teoria das quatro estações de Aristóteles, provando que o calor vem de pedras vulcânicas do sertão.",
            "A lei de gravitação de Isaac Newton corrigida para afirmar que a gravidade atrai apenas objetos de madeira.",
            "A teoria da geração espontânea de microrganismos vivos a partir da luz solar eclipseada."
        ],
        "A",
        "Eclipse de Sobral e a Relatividade Geral (1919): A deflexão da luz estelar medida durante o eclipse em Sobral confirmou a predição de Einstein (1,75 segundo de arco), desbancando o valor puramente corpuscular newtoniano e revolucionando a física moderna."
    ),
    (
        "Durante um eclipse lunar, ocorrem diferentes fases de contato óptico entre a Lua e os cones de sombra da Terra. Qual é a sequência cronológica dos eventos em um eclipse lunar total completo?",
        [
            "Início do eclipse penumbral -> início do eclipse parcial (entrada na umbra) -> início da totalidade (toda a Lua imersa na umbra) -> máximo da totalidade -> fim da totalidade -> fim do eclipse parcial -> fim do eclipse penumbral.",
            "Início da totalidade -> eclipse solar anular -> formação de anéis de gelo -> explosão da penumbra.",
            "A Lua desaparece instantaneamente e reaparece como uma estrela com cauda luminosa.",
            "Fim do eclipse parcial -> início da totalidade -> eclipse da Terra pelo planeta Marte.",
            "Início da umbra -> a Lua cai no mar -> a Lua sobe ao céu -> término da órbita terrestre."
        ],
        "A",
        "Etapas do eclipse lunar: A Lua penetra primeiramente na penumbra tênue da Terra (quase imperceptível a olho nu), depois toca a umbra escura (fase parcial), mergulha totalmente na umbra (fase total avermelhada) e faz o caminho inverso de saída."
    ),
    (
        "Por que os eclipses solares totais se repetem em ciclos regulares e previsíveis conhecidos como 'Ciclo de Saros'?",
        [
            "Porque o ciclo de Saros representa um período de aproximadamente 18 anos, 11 dias e 8 horas após o qual a Lua, a Terra e o Sol retornam quase exatamente à mesma geometria relativa e à mesma distância orbital.",
            "Porque os governos de todo o mundo programam os eclipses através de relógios atômicos espaciais.",
            "Porque o Sol se apaga para manutenção de seus combustíveis a cada dezoito anos exatos.",
            "Porque as órbitas dos planetas são circulares perfeitas e nunca sofrem nenhuma variação de velocidade.",
            "Porque as marés dos oceanos empurram a Lua de volta para o ponto de partida a cada década."
        ],
        "A",
        "Ciclo de Saros: Período de 223 meses sinódicos (6.585,32 dias), que coincide harmonicamente com 242 meses draconíticos (passagens pelos nós) e 239 meses anomalísticos (passagens pelo perigeu), repetindo eclipses com geometria e características análogas."
    ),
    (
        "Um observador situado no Polo Norte geográfico da Terra durante o equinócio de primavera observa a Lua no céu. Considerando que a órbita lunar está inclinada em relação à eclíptica e ao equador terrestre, como se comporta a visibilidade das fases da Lua nas regiões polares?",
        [
            "A Lua permanece acima do horizonte continuamente durante cerca de duas semanas seguidas (Lua circumpolar) e depois permanece abaixo do horizonte pelas duas semanas seguintes, de forma análoga ao Sol da meia-noite.",
            "A Lua nasce e se põe a cada dez minutos devido à velocidade extrema do vento polar.",
            "A Lua nunca pode ser vista dos polos da Terra porque o gelo reflete todas as sombras espaciais.",
            "A Lua gira em círculos verticais perfeitos passando pelo centro da Terra de polo a polo.",
            "A Lua fica visível apenas durante três segundos a cada início de ano bissexto."
        ],
        "A",
        "Geometria lunar nos polos terrestres: Como a inclinação da órbita lunar projeta o satélite acima e abaixo do plano do equador celeste ao longo do mês sideral, a Lua exibe um ciclo de aproximadamente duas semanas de visibilidade ininterrupta alternado com duas semanas sob o horizonte."
    ),
    (
        "O fenômeno da 'Superlua' ocorre com relativa frequência e desperta grande interesse público. Qual é a configuração astronômica que caracteriza uma Superlua?",
        [
            "A ocorrência simultânea da fase de Lua Cheia (ou Lua Nova) com a passagem da Lua pelo ponto de sua órbita elíptica mais próximo da Terra (perigeu), aparentando ser até 14% maior em diâmetro e 30% mais brilhante.",
            "A colisão da Lua com asteroides gigantes que inflam temporariamente a massa do satélite.",
            "O momento em que a Lua passa por dentro da atmosfera gasosa da Terra.",
            "A duplicação da quantidade de crateras lunares provocada por calor vulcânico.",
            "O alinhamento da Lua com o centro da Via Láctea que acende suas rochas com luz ultravioleta."
        ],
        "A",
        "Mecanismo da Superlua (perigeu-sizígia): A órbita lunar é uma elipse com excentricidade de ~0,055; no perigeu a distância média é de ~356.000 km (contra ~406.000 km no apogeu), gerando maior tamanho e brilho aparentes quando coincide com a sizígia."
    ),
    (
        "Em qual condição geométrica ocorre um 'Eclipse Solar Híbrido' (ou anular-total)?",
        [
            "Quando a curvatura da Terra faz com que o ápice da umbra da Lua toque a superfície terrestre em certas regiões centrais da trajetória (eclipse total), enquanto em outros pontos mais distantes o ápice da umbra não atinge o solo (eclipse anular).",
            "Quando metade do Sol sofre eclipse por Vênus e a outra metade sofre eclipse pela Lua.",
            "Quando o eclipse solar é visível apenas através de câmeras de smartphones conectados à internet.",
            "Quando a Lua gira ao contrário e produz uma sombra em formato de triângulo equilátero.",
            "Quando o Sol e a Lua colidem fisicamente no espaço liberando fagulhas incandescentes."
        ],
        "A",
        "Geometria do eclipse solar híbrido: Fenômeno raro decorrente da sutil variação da distância geocêntrica causada pela convexidade da Terra; o cone de umbra alcança a superfície no centro da trajetória (totalidade), mas fica aquém nas extremidades (antumbra / anularidade)."
    ),
    (
        "Qual é a causa astronômica das 'libracões lunares', que permitem a observadores terrestres enxergar aproximadamente 59% da superfície total da Lua ao longo do tempo, em vez de exatamente 50%?",
        [
            "Oscilações aparentes decorrentes da órbita elíptica da Lua (velocidade orbital variável segundo a Segunda Lei de Kepler versus velocidade de rotação constante) e da inclinação do eixo de rotação lunar em relação ao plano orbital.",
            "O fato de a Lua ser oca por dentro e balançar como um sino ao vento solar.",
            "Tremores de terra gigantescos no solo lunar que giram o satélite de cabeça para baixo.",
            "A força magnética dos polos terrestres que atrai os oceanos lunares para os lados.",
            "Reflexos ópticos provocados pelas janelas de estações espaciais internacionais em órbita."
        ],
        "A",
        "Libracões em longitude e latitude: A rotação uniforme combinada à velocidade orbital variável (mais rápida no perigeu, mais lenta no apogeu) permite espiar além das bordas leste-oeste (libração em longitude); a inclinação axial de ~1,5° permite espiar além dos polos lunares (libração em latitude)."
    ),
    (
        "Durante um eclipse solar total, instantes imediatamente antes da totalidade e logo após seu término, pontos brilhantes de luz solar atravessam vales profundos entre montanhas na borda do relevo lunar. Como é denominado esse fenômeno óptico astronômico?",
        [
            "Pérolas de Baily (ou Grânulos de Baily) e o 'anel de diamante'.",
            "Chuva de meteoros incandescentes de Halley.",
            "Cintilação estelar atmosférica de Betelgeuse.",
            "Reflexo prismático de Isaac Newton.",
            "Espelhamento polar de aurora boreal."
        ],
        "A",
        "Pérolas de Baily: Descobertas por Francis Baily em 1836, ocorrem porque o limbo lunar não é perfeitamente liso, mas rugoso; os últimos raios de sol brilham através de cânions e vales lunares formando contas luminosas, culminando no espetacular 'anel de diamante'."
    ),
    (
        "A chamada 'linha dos nós' na mecânica celeste do sistema Terra-Lua não é fixa no espaço tridimensional. O que acontece com a linha dos nós ao longo dos anos?",
        [
            "Ela sofre uma precessão retrógrada contínua, completando uma volta completa de 360 graus a cada 18,6 anos sob influência do torque gravitacional diferencial exercido pelo Sol.",
            "Ela permanece congelada no espaço desde a criação do universo sem nenhuma variação.",
            "Ela se rompe e se reconstitui a cada passagem de um cometa periódico.",
            "Ela gira dez vezes por segundo devido à corrente elétrica dos cinturões de Van Allen.",
            "Ela se desloca apenas quando ocorrem terremotos de alta magnitude na Terra."
        ],
        "A",
        "Precessão dos nós lunares: O plano orbital da Lua precessa no sentido horário (retrógrado) completando uma rotação completa a cada 18,61 anos (ciclo nodal); isso faz com que a temporada de eclipses ocorra cerca de 19 dias mais cedo a cada ano solar."
    ),
    (
        "Por que as fases da Lua observadas por um astrônomo no hemisfério Norte parecem 'invertidas' horizontalmente quando comparadas às observadas por alguém no hemisfério Sul?",
        [
            "Porque os observadores nos dois hemisférios estão em posições corporais opostas em relação ao plano do equador terrestre (um de cabeça para cima em relação ao outro), visualizando o disco lunar sob perspectivas espaciais invertidas.",
            "Porque a Lua gira em sentido horário no hemisfério norte e em sentido anti-horário no sul.",
            "Porque o campo magnético do hemisfério norte repele a luz do Sol para o espaço exterior.",
            "Porque a atmosfera do hemisfério sul é mais densa e curva os raios de luz para a direita.",
            "Porque os telescópios do hemisfério norte são fabricados com lentes que invertem cores."
        ],
        "A",
        "Perspectiva hemisférica das fases: Um observador no hemisfério Norte olha para o sul para avistar a Lua no meridiano; um no hemisfério Sul olha para o norte. Essa inversão geométrica faz o crescente parecer um 'D' no norte e um 'C' no sul."
    ),
    (
        "Qual é a diferença visual e geométrica entre um 'Eclipse Lunar Penumbral' e um 'Eclipse Lunar Parcial'?",
        [
            "No penumbral, a Lua penetra apenas na zona de penumbra da Terra, sofrendo apenas uma sutil e discreta diminuição de seu brilho; no parcial, uma porção da Lua entra diretamente no cone escuro da umbra, criando uma 'mordida' nítida de sombra escura.",
            "No penumbral a Lua fica vermelha brilhante e no parcial a Lua se apaga totalmente por três dias.",
            "No penumbral a Lua colide com a Terra e no parcial a Terra é empurrada para fora do Sistema Solar.",
            "No parcial o Sol é eclipsado e no penumbral as estrelas deixam de emitir luz no céu.",
            "Não existe diferença perceptível, sendo ambos fenômenos de escuridão total absoluta."
        ],
        "A",
        "Tipos de eclipse lunar: A penumbra atenua suavemente a irradiância solar sem ocultação direta; quando a borda da umbra terrestre projeta-se sobre o disco lunar, o contraste é marcante, evidenciando a curvatura esférica da Terra."
    ),
    (
        "Como o filósofo grego Aristóteles utilizou a observação dos eclipses lunares para demonstrar empiricamente a esfericidade da Terra no século IV a.C.?",
        [
            "Observando que a sombra projetada pela Terra sobre o disco lunar durante os eclipses é invariavelmente curva e circular em todos os eclipses e orientações temporais, o que só um corpo esférico pode produzir.",
            "Afirmando que a Terra era um disco plano sustentado por quatro elefantes e uma tartaruga gigante.",
            "Medindo a velocidade com que os cavalos corriam durante a escuridão do eclipse.",
            "Comprovando que o reflexo da Lua na água do mar tinha formato estritamente quadrado.",
            "Argumentando que os deuses pintavam a Lua de vermelho usando tintas extraídas de romãs."
        ],
        "A",
        "Evidência aristotélica da esfericidade terrestre: Se a Terra fosse um disco plano, sua sombra projetada na Lua durante eclipses em diferentes altitudes e horários exibiria formatos elípticos delgados ou retos; a projeção sempre circular atesta a tridimensionalidade esférica do planeta."
    ),
    (
        "O que determina a ocorrência de uma 'Temporada de Eclipses' (Eclipse Season) e com qual frequência média ela ocorre ao longo do ano terrestre?",
        [
            "Ocorre quando a linha dos nós lunares aponta diretamente para o Sol, abrindo uma janela de cerca de 34 a 37 dias propícia a eclipses; acontece aproximadamente a cada seis meses (cerca de duas temporadas por ano).",
            "Ocorre a cada cem anos quando o planeta Terra passa pelo interior dos anéis de Saturno.",
            "Ocorre todas as sextas-feiras de lua cheia de acordo com o calendário astrológico babilônico.",
            "Ocorre exclusivamente no verão quando a temperatura do ar ultrapassa quarenta graus Celsius.",
            "É um evento que depende exclusivamente da passagem de cometas gigantes perto do Sol."
        ],
        "A",
        "Temporadas de eclipses: Devido à precessão dos nós, o Sol cruza os nós ascendente e descendente a cada 173,3 dias (ano dos eclipses de 346,6 dias); em cada janela ocorrem obrigatoriamente de dois a três eclipses (solariedades e lunaridades associadas)."
    ),
    (
        "Culturas antigas e contemporâneas desenvolveram calendários baseados nos ciclos da Lua (calendários estritamente lunares ou lunissolares, como o calendário islâmico e o calendário hebraico). Qual característica astronômica quantitativa diferencia um calendário puramente lunar de um calendário solar civil convencional como o gregoriano?",
        [
            "Um ano lunar composto por 12 lunações completas possui cerca de 354 dias (aproximadamente 11 dias a menos que o ano solar trópico de 365 dias), fazendo com que suas datas e meses recuem ciclicamente em relação às estações do ano.",
            "O calendário lunar possui exatamente 500 dias por ano divididos em semanas de vinte dias úteis.",
            "Os calendários lunares utilizam as fases da Lua exclusivamente durante o horário de verão nos polos.",
            "No calendário lunar a contagem de anos é feita de trás para frente até atingir o ano zero.",
            "O calendário lunar só pode ser utilizado por populações que vivem no litoral à beira-mar."
        ],
        "A",
        "Ano lunar versus ano trópico: Doze meses sinódicos (12 x 29,53 dias) somam ~354,36 dias; essa discrepância de ~11 dias em relação ao ciclo sazonal das quatro estações (365,24 dias) faz com que meses como o Ramadã percorram todas as estações ao longo de um ciclo de cerca de 33 anos."
    ),
    (
        "Por que a Lua nasce em média cerca de 50 minutos mais tarde a cada dia no horizonte terrestre?",
        [
            "Porque, enquanto a Terra completa uma rotação de 24 horas, a Lua avança cerca de 13 graus para leste em sua órbita ao redor da Terra, exigindo que a Terra gire cerca de 50 minutos adicionais para que o observador alcance a mesma linha de visão do satélite.",
            "Porque a Lua para de se mover no espaço durante a madrugada para economizar energia cinética.",
            "Porque o atrito da atmosfera da Terra desacelera os olhos dos observadores a cada noite.",
            "Porque a gravidade do planeta Júpiter puxa a Lua para trás a cada pôr do sol.",
            "Porque o horário oficial dos relógios é alterado em cinquenta minutos todos os dias pela manhã."
        ],
        "A",
        "Atraso diário do nascer da Lua: A órbita lunar completa 360° em ~27,3 dias (~13,2°/dia); como a rotação da Terra progride a 360°/24h = 15°/hora (1° a cada 4 min), cobrir os 13,2° defasados exige ~52 minutos adicionais diários."
    ),
    (
        "Em um modelo escala do sistema Terra-Lua, se representarmos o diâmetro da Terra por uma esfera de 12 centímetros (tamanho de uma laranja média), qual deve ser, aproximadamente, o tamanho da Lua e a distância física entre as duas esferas?",
        [
            "A Lua terá cerca de 3,3 centímetros (tamanho de uma noz ou bola de gude grande) e estará posicionada a cerca de 3,6 metros de distância da esfera terrestre.",
            "A Lua terá o tamanho de um prédio de dez andares e ficará colada na superfície da laranja.",
            "A Lua terá um milímetro de tamanho e estará localizada a quinhentos quilômetros de distância.",
            "A Lua terá o mesmo tamanho da Terra e estará a dois centímetros de distância da laranja.",
            "A Lua terá dez metros de largura e ficará girando dentro da própria laranja."
        ],
        "A",
        "Modelagem em escala do sistema Terra-Lua: O diâmetro lunar é ~27% do terrestre (12 cm x 0,27 ≈ 3,3 cm); a distância Terra-Lua é de cerca de 30 diâmetros terrestres (12 cm x 30 = 360 cm = 3,6 metros), desmistificando desenhos de livros que mostram a Lua artificialmente colada na Terra."
    ),
    (
        "Como a velocidade orbital da Lua varia entre o perigeu e o apogeu de acordo com a Segunda Lei de Kepler (Lei das Áreas)?",
        [
            "A Lua move-se mais rapidamente em sua órbita quando passa pelo perigeu (ponto mais próximo da Terra) e mais lentamente quando passa pelo apogeu (ponto mais distante da Terra).",
            "A Lua move-se com velocidade estritamente constante e uniforme em todos os pontos de sua trajetória.",
            "A Lua para completamente no perigeu e atinge a velocidade da luz ao passar pelo apogeu.",
            "A velocidade da Lua é controlada pelo número de manchas solares observadas na atmosfera solar.",
            "A Lua desloca-se mais rápido apenas durante os dias úteis da semana escolar na Terra."
        ],
        "A",
        "Segunda Lei de Kepler e conservação do momento angular: O raio vetor Terra-Lua varre áreas iguais em tempos iguais; para conservar o momento angular, a velocidade tangencial orbital atinge seu máximo no perigeu (~1,08 km/s) e seu mínimo no apogeu (~0,97 km/s)."
    ),
    (
        "Durante a ocorrência de um eclipse solar total, qual camada tênue e filamentosa da atmosfera do Sol, invisível em dias normais devido ao ofuscamento da fotosfera, torna-se espetacularmente visível a olho nu?",
        [
            "A Coroa Solar (corona).",
            "O Núcleo Central de fusão nuclear.",
            "A Zona Radiativa interna.",
            "O Manto basáltico solar.",
            "A Crosta sólida de rochas magmáticas."
        ],
        "A",
        "Visualização da coroa solar na totalidade: A fotosfera (disco visível brilhante) é ocultada pela Lua escura, revelando a coroa solar — plasma ionizado de altíssima temperatura (> 1 milhão de Kelvin) que se expande pelo espaço interplanetário em belas plumas magnéticas prateadas."
    )
]

questoes_dificeis = [
    (
        "A equação fundamental da geometria das sombras nos eclipses baseia-se no teorema de Tales para cones de sombra no espaço tridimensional. Considerando o raio do Sol (R_sol ≈ 696.000 km), o raio da Terra (R_terra ≈ 6.371 km) e a distância média Terra-Sol (D_sol ≈ 149.600.000 km), qual é o comprimento médio aproximado (L) do cone de umbra projetado pela Terra no espaço e qual é a consequência dessa extensão geométrica para os eclipses lunares na órbita da Lua (distância média d_lua ≈ 384.400 km)?",
        [
            "L ≈ 1.380.000 km; como o comprimento do cone de umbra da Terra é mais de três vezes superior à distância média Terra-Lua, a umbra terrestre intercepta com folga a órbita lunar, mantendo uma largura transversal de cerca de 2,6 vezes o diâmetro da própria Lua, permitindo eclipses lunares totais prolongados.",
            "L ≈ 50.000 km; a umbra da Terra é curta demais para atingir a Lua, tornando os eclipses lunares totalmente impossíveis no universo.",
            "L ≈ 150.000.000 km; a umbra atinge o planeta Marte e apaga a luz de todos os planetas exteriores do Sistema Solar.",
            "L ≈ 3.844 km; a sombra da Terra tem exatamente o tamanho de uma bola de futebol e queima o solo lunar.",
            "L ≈ 0 km; a Terra não projeta sombra no vácuo porque o espaço não possui moléculas de ar para sustentar a escuridão."
        ],
        "A",
        "Geometria do cone de umbra terrestre: Por semelhança de triângulos, L / R_terra = (D_sol + L) / R_sol => L(R_sol - R_terra) = D_sol * R_terra => L = (149,6 x 10⁶ * 6371) / (696000 - 6371) ≈ 953 x 10⁹ / 689629 ≈ 1.382.000 km.",
        "Largura da umbra na distância lunar: Na distância de 384.400 km, o raio da umbra é r_u = R_terra * (1 - d_lua / L) ≈ 6371 * (1 - 384400 / 1382000) ≈ 6371 * 0,722 ≈ 4.600 km; como o raio da Lua é de ~1.737 km (diâmetro ~3.474 km), o diâmetro da umbra na órbita (~9.200 km) é cerca de 2,6 vezes o diâmetro lunar, justificando totalidades que ultrapassam 100 minutos."
    ),
    (
        "A dinâmica orbital do sistema Terra-Lua não é um sistema estático de dois corpos perfeitos, mas um problema perturbado gravitacionalmente pelo Sol e pelo achatamento oblato da Terra. Essa dinâmica impõe uma evolução secular na distância orbital do satélite. Qual é a taxa anual média documentada pelo experimento Lunar Laser Ranging (com retrorefletores deixados pelas missões Apollo) de afastamento da Lua e qual é o mecanismo geofísico causal desse afastamento?",
        [
            "Aproximadamente 3,8 centímetros por ano; decorrente da dissipação de energia por atrito das marés oceânicas na Terra, que transfere momento angular da rotação terrestre (que desacelera) para a órbita da Lua (que ganha energia e se afasta).",
            "Cerca de 10 quilômetros por ano; causado pela expulsão de poeira vulcânica pelo núcleo da Terra.",
            "Aproximadamente 50 metros por segundo; decorrente da repulsão magnética entre o ferro do núcleo e o solo lunar.",
            "Exatamente zero centímetros; a órbita da Lua é rigidamente fixa e imutável pelas leis de Newton.",
            "A Lua está caindo em direção à Terra a uma taxa de 2 metros por ano devido à resistência do vento solar."
        ],
        "A",
        "Atrito de maré e transferência de momento angular: O bojo de maré oceânica terrestre é carregado à frente do alinhamento Terra-Lua pela rotação diária rápida da Terra (24h vs 27,3d da órbita); a atração gravitacional desse bojo avançado puxa a Lua para a frente, acelerando-a em sua órbita.",
        "Evolução secular e futuro dos eclipses: Esse ganho de momento angular expande o semieixo maior da órbita lunar em ~3,8 cm/ano, enquanto o dia terrestre alonga-se em ~1,7 milissegundo por século; em aproximadamente 600 milhões de anos, a Lua estará distante demais para que seu diâmetro angular cubra o Sol, extinguindo os eclipses solares totais na Terra."
    ),
    (
        "No cálculo analítico de predição de eclipses solares e lunares, o astrônomo Friedrich Bessel introduziu no século XIX o engenhoso sistema das 'Coordenadas Fundamentais de Bessel'. Qual é a base geométrica do Plano Fundamental de Bessel e como ele simplifica a modelagem matemática das trajetórias dos eclipses na Terra?",
        [
            "O Plano Fundamental passa pelo centro de massa da Terra e é perpendicular ao eixo do cone de sombra da Lua (ou da Terra); a projeção da sombra no plano fundamental é sempre circular, transferindo toda a complexidade geométrica para a projeção oblíqua subsequente sobre a superfície esferoidal rotacional da Terra.",
            "O plano passa pela órbita do planeta Marte e mede a velocidade da luz através de espelhos atômicos giratórios.",
            "O plano é uma linha reta desenhada no equador terrestre que divide a atmosfera entre gases quentes e frios.",
            "O método baseia-se em considerar a Terra como um disco bidimensional plano estacionário no centro do vácuo.",
            "O plano fundamental mede apenas o tempo de digestão de alimentos pelos astronautas durante o eclipse."
        ],
        "A",
        "Geometria dos Elementos Besselianos: Definir um plano ortogonal ao eixo do cone de sombra reduz a interseção da sombra a um círculo perfeito com raio variável de forma linear e previsível; o vetor do eixo de sombra possui coordenadas (x, y) parametrizadas no plano fundamental.",
        "Mapeamento geográfico da totalidade: A transformação trigonométrica das coordenadas de Bessel para coordenadas geodésicas de latitude, longitude e altitude na superfície do elipsoide terrestre determina com precisão milimétrica as curvas de início, meio, fim e limites norte-sul da faixa de totalidade."
    ),
    (
        "A determinação precisa das 'Zonas Limite de Eclipse' (Eclipse Limits) estipula a distância angular máxima que a Lua Nova ou Cheia pode estar de um nó orbital para que um eclipse ocorra necessariamente. Em relação ao nó lunar no plano da eclíptica, quais são os limites angulares aproximados para a ocorrência de eclipses solares e lunares?",
        [
            "Para eclipses solares, o limite nodal é mais amplo (cerca de 15,5° a 18,5° do nó), tornando eclipses solares mais frequentes no cômputo global do que os eclipses lunares (cujo limite nodal é mais estreito, cerca de 9,5° a 12,2° do nó).",
            "Para eclipses lunares o limite é de 180° e para solares é de 0,001°, tornando os eclipses solares eventos únicos a cada milênio.",
            "Ambos os limites são rigidamente iguais a 90° exatos em qualquer época geológica da Terra.",
            "O limite do eclipse solar ocorre apenas quando a Lua está a zero graus do polo norte celeste.",
            "Não existem limites nodais porque a órbita da Lua não possui nós geométricos mensuráveis."
        ],
        "A",
        "Critérios nodais e amplitude angular: Como a sombra da Terra projeta-se sobre a Lua e a sombra da Lua projeta-se sobre a Terra, a soma dos diâmetros angulares e da paralaxe horizontal lunar e solar resulta em uma janela de encontro maior na sizígia solar (18,5° contra 12,2° na lunar).",
        "Paradoxo da frequência aparente: Globalmente ocorrem mais eclipses solares (mínimo de 2 e máximo de 5 por ano) do que lunares (0 a 3 por ano); contudo, como o eclipse lunar é visível em um hemisfério inteiro e o solar apenas em uma faixa geográfica diminuta, indivíduos em um ponto fixo da Terra presenciam muito mais eclipses lunares ao longo da vida."
    ),
    (
        "No fenômeno da refração atmosférica durante o pôr do sol e o nascer da Lua, a atmosfera atua como uma lente cilíndrica de índice de refração gradiente. Qual é o efeito astronômico desse gradiente de refração sobre a forma visual do disco lunar no horizonte e sobre o momento em que vemos a Lua nascer?",
        [
            "A refração atmosférica desvia a luz para cima, fazendo com que a Lua seja vista no horizonte quando geometricamente seu disco ainda se encontra totalmente abaixo do horizonte real, além de achatar verticalmente o disco lunar devido à refração diferencial entre a borda inferior e superior.",
            "A atmosfera transforma o disco da Lua em um triângulo verde e atrasa sua subida em dez horas consecutivas.",
            "A refração apaga completamente a luz da Lua tornando impossível enxergá-la no horizonte.",
            "O ar empurra a Lua fisicamente para o espaço impedindo que ela complete sua órbita elíptica.",
            "A refração duplica o tamanho físico das crateras e faz a Lua girar em torno de si mesma cem vezes mais rápido."
        ],
        "A",
        "Efeito do gradiente barométrico e óptico: No horizonte astronômico, a refração padrão eleva os astros em cerca de 34 minutos de arco (mais que o diâmetro angular do próprio disco lunar de 31'); assim, ao ver a borda inferior tocar o horizonte, o astro já está geometricamente abaixo do horizonte topocêntrico.",
        "Achatamento vertical do disco: Como o gradiente de densidade do ar decresce com a altitude, a borda inferior sofre ~35' de refração enquanto a borda superior sofre ~29'; essa diferença de ~6' de arco comprime verticalmente a imagem lunar, conferindo-lhe uma morfologia elipsoidal achatada característica."
    ),
    (
        "A teoria mecânica do bloqueio de maré (Tidal Locking) explica a rotação síncrona da Lua. Considere a conservação da energia e do momento angular e a distribuição heterogênea de massa da crosta lunar documentada pela missão espacial GRAIL (Gravity Recovery and Interior Laboratory). Qual peculiaridade estrutural interna da Lua mantém seu eixo de menor inércia travado permanentemente apontando em direção à Terra?",
        [
            "O centro de massa da Lua está deslocado cerca de 2 quilômetros em direção à Terra em relação ao seu centro geométrico, associado a anomalias de gravidade positiva (mascons - mass concentrations) nos mares de basalto da face visível, criando um torque restaurador gravitacional dipolo-estável.",
            "O núcleo da Lua é feito de chumbo líquido com temperatura de cem milhões de graus que funciona como uma hélice de barco.",
            "A face oculta da Lua é totalmente oca e preenchida por gás hélio comprimido que flutua no espaço.",
            "Existe uma haste de ferro sólido que atravessa a Lua de lado a lado e se prende aos polos terrestres.",
            "A crosta da face visível é dez vezes mais espessa que a da face oculta devido ao bombardeio de meteoros solares."
        ],
        "A",
        "Assimetria crustal e deslocamento do centro de massa: A crosta da face oculta é significativamente mais espessa (~60 km) do que a da face visível (~30-40 km); o deslocamento resultante entre o centro de figura e o centro de massa da Lua atua em conjunto com os mascons densos nos mares de impacto.",
        "Estabilidade do poço gravitacional: O gradiente de maré da Terra exerce torque diferencial nos eixos triaxiais de inércia do satélite; qualquer perturbação angular gera uma força restauradora que estabiliza o eixo principal de menor momento de inércia alinhado com a Terra, perpetuando o travamento síncrono."
    ),
    (
        "Durante um eclipse lunar total, a irradiância e o espectro da luz residual que atinge a Lua sofrem fortes modificações dependendo do estado meteorológico e de aerossóis na atmosfera da Terra. Qual escala semiquantitativa de 5 pontos é utilizada pelos astrônomos para classificar a escuridão e a coloração de um eclipse lunar total e qual evento ambiental terrestre causa eclipses extremamente escuros (L = 0)?",
        [
            "A Escala de Danjon (de L = 0 a L = 4); erupções vulcânicas catastróficas recentes que injetam milhões de toneladas de aerossóis de dióxido de enxofre (SO₂) e cinzas na estratosfera (como o Monte Pinatubo em 1991) bloqueiam a passagem da luz solar refratada, gerando eclipses L = 0 (Lua quase invisível).",
            "A Escala Richter de magnitude sísmica; terremotos submarinos que agitam a água do mar evaporando os raios de luz.",
            "A Escala de Beaufort de ventos marinhos; furacões tropicais que resfriam o vácuo espacial entre a Terra e a Lua.",
            "A Escala de Mohs de dureza mineral; o atrito de diamantes espaciais que riscam a superfície da Lua.",
            "A Escala Kelvin de temperatura; o congelamento do oxigênio atmosférico durante invernos rigorosos na Antártica."
        ],
        "A",
        "A Escala de Luminosidade de Danjon: Proposta por André-Louis Danjon em 1921: L=0 (eclipse muito escuro, Lua quase invisível), L=1 (cinza escuro ou marrom), L=2 (vermelho escuro com sombra central densa), L=3 (vermelho tijolo com borda brilhante) e L=4 (cobre brilhante ou laranja claro).",
        "Impacto de aerossóis estratosféricos vulcânicos: Os aerossóis sulfatados formam uma camada ópticamente espessa na baixa estratosfera que extingue intensamente a radiação por espalhamento de Mie e absorção; com a refração solar bloqueada ao longo do terminador terrestre, a umbra torna-se extraordinariamente opaca e o eclipse aproxima-se do breu absoluto."
    ),
    (
        "A determinação precisa das fases lunares baseia-se no cálculo do ângulo de fase lunar (g), definido como o ângulo formado entre o Sol e a Terra com vértice no centro da Lua. Qual é o valor matemático rigoroso do ângulo de fase (g) no momento exato em que a fração iluminada do disco lunar vista da Terra é exatamente igual a 0,50 (50% da área visível iluminada, caracterizando o Quarto Crescente ou Minguante teórico)?",
        [
            "O ângulo de fase lunar g é de exatamente 90 graus (o triângulo Sol-Lua-Terra é retângulo na Lua), o que difere ligeiramente de uma elongação geocêntrica Sol-Terra-Lua de 90° devido à distância finita do Sol.",
            "O ângulo de fase deve ser de 0 grau absoluto com o Sol colado fisicamente na superfície da Lua.",
            "O ângulo de fase deve ser de 180 graus com os três corpos formando uma linha reta sem desvio.",
            "O ângulo de fase deve ser de 360 graus representando uma volta completa no plano da eclíptica.",
            "O ângulo de fase não possui valor matemático fixo, variando de forma aleatória a cada segundo."
        ],
        "A",
        "Fração iluminada e ângulo de fase: A fórmula analítica da fração iluminada é k = (1 + cos g) / 2; para que k = 0,50, é necessário que cos g = 0, ou seja, g = 90° (ângulo Sol-Lua-Terra reto).",
        "Histórico da medição da distância solar por Aristarco de Samos: No século III a.C., Aristarco percebeu que no quarto de fase o triângulo Terra-Lua-Sol possui ângulo reto no vértice lunar; ao medir o ângulo Terra-Sol-Lua (alongamento geocêntrico), tentou calcular trigonometricamente a razão entre a distância da Terra à Lua e da Terra ao Sol, pioneirismo genial da astronomia geométrica."
    ),
    (
        "Na análise da mecânica celeste do movimento lunar, a 'Precessão Apsidal' (avanço do perigeu) e a 'Precessão Nodal' (regressão dos nós) são perturbações orbitais causadas pela atração solar diferencial. Qual é o período de rotação completa da linha dos ápsides (eixo maior da elipse orbital da Lua) em torno da Terra e em qual direção ela se move?",
        [
            "Completa uma rotação direta (prógrada / no mesmo sentido da órbita) a cada 8,85 anos terrestres (cerca de 3.232 dias).",
            "Completa uma volta retrógrada a cada vinte e quatro horas acompanhando o ciclo do dia terrestre.",
            "Permanece absolutamente imóvel apontando sempre para a constelação de Órion sem nunca precessar.",
            "Completa uma rotação a cada 365 dias exatamente coincidindo com as estações do ano.",
            "Gira para trás e para frente a cada cinco minutos de acordo com a pressão das marés oceânicas."
        ],
        "A",
        "Perturbação solar e precessão apsidal: A atração gravitacional do Sol enfraquece a força central efetiva na órbita da Lua, fazendo com que a elipse não se feche em 360° exatos, mas avance cerca de 3° por revolução no sentido prógrado.",
        "Distinção com a precessão nodal: Enquanto a linha dos nós regride (sentido horário / retrógrado) a cada 18,61 anos, a linha dos ápsides (perigeu-apogeu) avança no sentido direto (anti-horário / prógrado) a cada 8,85 anos, modulando ciclicamente as distâncias de perigeu e a ocorrência de superluas e eclipses anulares."
    ),
    (
        "O fenômeno da deflexão gravitacional da luz estelar observado no eclipse solar total de 1919 em Sobral fundamenta-se na equação da Relatividade Geral para o ângulo de deflexão (θ). Qual é a fórmula exata einsteiniana para a deflexão de um raio de luz rasante à superfície solar de massa M e raio R e por que ela é o dobro do valor derivado da teoria gravitacional puramente newtoniana?",
        [
            "θ = 4GM / (R c²); o valor einsteiniano é exatamente o dobro do newtoniano (2GM / R c²) porque a Relatividade Geral incorpora tanto o efeito da curvatura temporal quanto o efeito da curvatura geométrica espacial na trajetória geodésica nula da luz no espaço-tempo de Schwarzschild.",
            "θ = GM c² / R; o valor é idêntico ao cálculo newtoniano porque a luz não sofre atração gravitacional no vácuo.",
            "θ = 2R / (G M c); a fórmula calcula o atrito da luz contra as moléculas de hidrogênio da coroa solar.",
            "θ = 0 graus; a luz estelar viaja sempre em linha reta euclidiana sem nenhuma possibilidade de desvio.",
            "θ = 4π R / M; a equação depende exclusivamente da temperatura da fotosfera solar durante a noite."
        ],
        "A",
        "Dedução da deflexão relativística na métrica de Schwarzschild: Na aproximação de campo fraco, o termo g₀₀ (potencial gravitacional / dilatação temporal) contribui com 2GM / Rc², enquanto os termos espaciais diagonais g_rr (deformação do espaço radial) contribuem com mais 2GM / Rc².",
        "Confirmação empírica de 1919: O cálculo corpuscular newtoniano simples previa θ ≈ 0,875 segundo de arco; os dados obtidos pelas placas fotográficas dos astrônomos britânicos em Sobral (Ceará) registraram θ ≈ 1,98 ± 0,12 segundo de arco, corroborando gloriosamente a previsão da Relatividade Geral de 1,75 segundo de arco."
    ),
    (
        "Em um eclipse lunar, a Terra projeta no espaço uma sombra cônica. Considere a refração dos raios solares na atmosfera terrestre: os raios tangentes que passam pela estratosfera sofrem uma curvatura óptica de cerca de 1 grau para dentro do cone de sombra. Como essa refração atmosférica altera o tamanho geométrico aparente da umbra terrestre em relação ao cálculo puramente astronômico sem atmosfera?",
        [
            "A presença da atmosfera absorvente e com aerossóis na troposfera e estratosfera expande o diâmetro efetivo da umbra terrestre em cerca de 2% (a chamada 'ampliação da sombra' clássica na astronomia observacional), retardando os tempos de contato calculados puramente pela geometria sólida.",
            "A atmosfera reduz o tamanho da umbra a zero, transformando todos os eclipses em eclipses solares diurnos.",
            "A atmosfera faz com que a sombra da Terra seja desviada para fora do plano do Sistema Solar.",
            "A refração atmosférica divide a umbra em dez cones de sombra independentes que giram em espiral.",
            "A ampliação da sombra é um mito refutado que não produz nenhuma discrepância nos tempos de contato."
        ],
        "A",
        "Fenômeno da ampliação da umbra terrestre: Desde o século XVIII (Philippe de La Hire), astrônomos registraram que a umbra observada na Lua é cerca de 1/50 (ou 2%) maior do que o cone geométrico traçado a partir do raio sólido da Terra.",
        "Causa física da ampliação: Uma camada atmosférica de cerca de 80 a 90 km de altitude contendo ozônio e aerossóis atua como um anel opaco à luz solar tangencial, bloqueando raios que geometricamente deveriam passar, resultando em um raio de umbra estendido que atrasa a entrada e antecipa a saída da Lua."
    ),
    (
        "A rotação da Terra e a translação da Lua geram forças de maré diferenciais na crosta e oceanos. Como o potencial gravitacional de maré varia com a distância (r) entre a Terra e o corpo perturbador (Lua ou Sol)?",
        [
            "O potencial de força de maré (gradiente diferencial de gravidade) varia com o inverso do cubo da distância (1 / r³), diferindo da força gravitacional direta de Newton que varia com o inverso do quadrado (1 / r²).",
            "Varia diretamente proporcional ao quadrado da distância multiplicada pela velocidade do vento.",
            "Permanece estritamente constante independentemente da distância entre os astros.",
            "Varia com a raiz quadrada da temperatura da água do mar multiplicada pelo raio lunar.",
            "A força de maré varia com o inverso da quinta potência da massa do planeta Júpiter."
        ],
        "A",
        "Dedução da força diferencial de maré: A força de maré decorre da diferença entre a gravidade no ponto sub-lunar e no centro de massa: dF/dr = d(-GM/r²)/dr = 2GM/r³.",
        "Por que o efeito lunar supera o solar nas marés: Embora a massa do Sol seja 27 milhões de vezes maior que a da Lua, o Sol está ~390 vezes mais distante; como (1/390)³ ≈ 1 / 59.000.000, o efeito diferencial solar sobre as marés é de apenas ~46% do efeito lunar, tornando a Lua o astro predominante na hidrodinâmica oceânica terrestre."
    ),
    (
        "O 'Mês Draconítico' (ou mês nodal) é o intervalo de tempo necessário para que a Lua cruze o mesmo nó orbital (por exemplo, de nó ascendente a nó ascendente). Qual é a duração precisa do mês draconítico e por que ele é mais curto do que o mês sideral (27,32 dias)?",
        [
            "Dura aproximadamente 27,21 dias; é mais curto porque os nós orbitais sofrem precessão retrógrada (movem-se no sentido oposto ao movimento orbital da Lua), fazendo com que a Lua encontre o nó ligeiramente antes de completar uma volta de 360 graus em relação às estrelas.",
            "Dura quarenta dias exatos porque a Lua se afasta da Terra a cada passagem pelo nó.",
            "Dura exatamente doze horas correspondendo à metade do período de rotação da Terra.",
            "Dura trezentos e sessenta dias coincidindo rigorosamente com o ano civil romano.",
            "O mês draconítico é mais longo que o mês sinódico devido à gravidade dos planetas vizinhos."
        ],
        "A",
        "Regressão nodal e mês draconítico: Como a linha dos nós regride cerca de 19,3° por ano no sentido horário, a cada revolução lunar o nó avança ao encontro da Lua por ~1,4°; a Lua precisa percorrer apenas ~358,6° para reencontrar o mesmo nó, consumindo 27,2122 dias.",
        "Importância para a periodicidade dos eclipses: O casamento matemático exato entre 223 meses sinódicos e 242 meses draconíticos (ambos totalizando 6.585,3 dias) fundamenta o Ciclo de Saros, garantindo que a geometria da sizígia e a proximidade do nó se repitam com espantosa precisão periódica."
    ),
    (
        "A observação da polarização da luz durante os eclipses solares e nas diferentes fases lunares constitui uma ferramenta astrofísica avançada. No caso da superfície da Lua, como o efeito Umov (relação inversa entre albedo e grau de polarização máxima da luz refletida) atua na reflexão do regolito lunar?",
        [
            "Regiões de regolito lunar com menor albedo (como os mares basálticos escuros) exibem maior grau de polarização linear máxima da luz solar refletida, enquanto os planaltos anortosíticos brilhantes exibem menor polarização.",
            "A luz refletida pela Lua é 100% polarizada circularmente em qualquer direção e ângulo de fase.",
            "O regolito lunar neutraliza a polarização transformando a luz em ondas sonoras audíveis na Terra.",
            "Mares escuros não refletem luz e planaltos claros emitem luz laser de cor ultravioleta pura.",
            "O efeito Umov é uma teoria exclusiva da física atômica de gases que não se aplica a rochas sólidas."
        ],
        "A",
        "Efeito Umov na polarimetria planetária: Formulado pelo físico russo Nikolay Umov em 1905, demonstra que em meios rugosos particulados a dispersão múltipla despolariza a luz em superfícies de alto albedo, enquanto em superfícies escuras a reflexão simples domina, preservando alta polarização linear.",
        "Mapeamento do regolito por sensoriamento remoto: O monitoramento polarimétrico das fases lunares permite inferir a granulometria das partículas de poeira (submicrométricas a milimétricas) e a concentração de óxidos de titânio (TiO₂) e ferro (FeO) nos mares lunares a partir de telescópios terrestres."
    ),
    (
        "Durante um eclipse solar total, as variações microclimáticas locais na atmosfera terrestre ao longo da trajetória da umbra são imediatas e mensuráveis. Quais são as respostas físicas diretas da camada limite atmosférica terrestre à súbita ocultação da radiação solar durante a totalidade?",
        [
            "Queda rápida da temperatura do ar (de 3 °C a mais de 8 °C), aumento da umidade relativa, queda do fluxo turbulento de calor sensível à superfície e desaceleração ou mudança de direção dos ventos locais (o chamado 'vento do eclipse') provocada pela contração térmica da coluna de ar.",
            "Elevação instantânea da temperatura do ar para cinquenta graus Celsius e evaporação de rios inteiros.",
            "Aumento da pressão atmosférica para níveis que impedem os seres humanos de respirar oxigênio.",
            "Formação instantânea de furacões de categoria cinco ao longo de toda a extensão do equador.",
            "Cessação definitiva da gravidade terrestre fazendo com que as árvores flutuem no ar."
        ],
        "A",
        "Termodinâmica da camada limite no eclipse solar: O corte abrupto da radiação solar direta desliga a forçante radiativa da superfície; a perda radiativa por infravermelho resfria o solo em minutos, gerando inversão térmica superficial estável.",
        "O fenômeno do vento do eclipse: O gradiente de pressão mesoescala induzido pela bolsa fria da umbra desvia e enfraquece as brisas convectivas locais, simulando um rápido início de noite com estabilização do gradiente vertical e queda do ponto de orvalho."
    ),
    (
        "O ponto da órbita lunar em que o diâmetro angular aparente da Lua é rigorosamente igual ao diâmetro angular aparente do Sol em determinado instante da órbita terrestre é denominado de 'condição crítica de anularidade-totalidade'. Considerando a órbita elíptica da Terra (com periélio em janeiro e afélio em julho), em qual época do ano a probabilidade de ocorrer um eclipse solar TOTAL (em vez de anular) é ligeiramente MAIOR e por qual razão geométrica?",
        [
            "Em julho (próximo ao afélio da Terra), porque a Terra está no ponto mais distante do Sol, fazendo com que o disco solar apresente seu MENOR diâmetro angular aparente no céu (cerca de 31,5 minutos de arco), facilitando que o disco da Lua o cubra totalmente.",
            "Em janeiro (no periélio), porque o Sol está mais próximo da Terra e parece três vezes maior no céu.",
            "Em dezembro, porque o frio do inverno no hemisfério norte congela a órbita lunar aproximando a Lua da Terra.",
            "A probabilidade é absolutamente idêntica em todos os segundos do ano porque as distâncias nunca variam.",
            "Em março, porque os equinócios anulam a refração atmosférica de todos os corpos celestes."
        ],
        "A",
        "Geometria do diâmetro aparente no afélio: No afélio terrestre (~152,1 milhões de km), o diâmetro angular solar diminui para seu mínimo (~31,46'); como o tamanho angular da Lua varia de 29,3' (apogeu) a 33,5' (perigeu), um Sol aparente menor amplia a faixa de distâncias lunares em que a Lua é capaz de cobri-lo 100%.",
        "Favorecimento de totalidades prolongadas: Os eclipses solares totais mais longos da história ocorrem invariavelmente no início de julho, associando a Terra no afélio (Sol menor) com a Lua no perigeu (Lua maior), maximizando a largura da umbra e o tempo de escuridão total."
    ),
    (
        "A cronologia histórica antiga utilizou amplamente o registro de eclipses solares e lunares em textos cuneiformes babilônicos, chineses e gregos para calibrar a escala temporal da história humana e detectar alterações na velocidade de rotação da Terra. Qual anomalia temporal acumulada (denominada Delta T - ΔT) é revelada ao se comparar os horários teóricos calculados por modelos newtonianos com os horários históricos reais dos eclipses antigos?",
        [
            "Um avanço secular no horário das sombras correspondendo a uma defasagem de várias horas acumuladas ao longo dos milênios (ΔT = Tempo Terrestre Dinâmico - Tempo Universal), comprovando que o dia terrestre está ficando gradualmente mais longo devido à desaceleração rotacional por atrito de maré.",
            "A confirmação de que a Terra girava no sentido horário durante o Império Romano e inverteu a rotação na Idade Média.",
            "A evidência de que os anos duravam apenas dez dias durante o período babilônico antigo.",
            "A demonstração de que o Sol se apagava semanalmente por motivos religiosos nas civilizações antigas.",
            "A prova de que os astrônomos antigos não sabiam contar as horas e inventavam todos os eclipses registrados."
        ],
        "A",
        "A grandeza astronômica e geofísica Delta T (ΔT): ΔT = TT - UT representa a diferença entre o tempo uniforme atômico/gravitacional (TT) e o tempo baseado na rotação imperfeita e desacelerada da Terra (UT).",
        "Evidência empírica nos eclipses históricos: Como a Terra desacelera ~1,7 ms/dia/século, o efeito integrado acumula milhares de segundos em dois milênios; se não compensássemos ΔT, os eclipses da Babilônia ou Grécia antiga calculados retroativamente cairiam centenas de quilômetros a oeste ou leste no oceano Atlântico em vez dos locais de registro documentados."
    ),
    (
        "O fenômeno do 'falso amanhecer' e do 'falso crepúsculo' observado em eclipses solares totais deve-se à dispersão óptica nas bordas da umbra. Por que, durante a fase de totalidade de um eclipse solar, o horizonte ao redor do observador exibe uma coloração alaranjada ou avermelhada em um anel completo de 360 graus?",
        [
            "Porque áreas da atmosfera fora da umbra (a 50 a 100 km de distância do observador) continuam recebendo luz solar direta e espalham essa luz de volta para o observador dentro da umbra; essa luz percorre trajetos ópticos horizontais longos e sofre extinção do azul, conferindo uma tonalidade crepuscular avermelhada em todas as direções do horizonte.",
            "Porque os vulcões de todo o planeta entram em erupção coordenada durante o pico da totalidade.",
            "Porque o oxigênio do ar queima espontaneamente na ausência de luz solar direta.",
            "Porque a Lua é revestida de espelhos dourados que refletem o calor do magma terrestre.",
            "Porque o olho humano sofre cegueira temporária para a cor azul na presença de sombras lunares."
        ],
        "A",
        "Causa do crepúsculo de 360 graus no eclipse solar total: A umbra é uma ilha escura delimitada; a poucas dezenas de quilômetros de distância, a atmosfera adjacente permanece na penumbra e banhada por luz solar rasante.",
        "Dispersão cromática no horizonte: Essa radiação é transmitida horizontalmente pela troposfera até o centro da totalidade; o longo caminho óptico filtra os comprimentos de onda curtos pelo espalhamento de Rayleigh, iluminando a linha do horizonte em um crepúsculo panorâmico completo e circular."
    ),
    (
        "A teoria eletrodinâmica e gravitacional de Einstein prevê que massas em aceleração emitem ondas gravitacionais. No sistema binário Terra-Lua, a órbita secular emite ondas gravitacionais que teoricamente drenam energia orbital. Por que essa perda de energia por ondas gravitacionais é completamente desprezível na evolução atual da órbita lunar quando comparada aos efeitos de maré oceânica?",
        [
            "Porque a velocidade orbital da Lua (~1 km/s) é minúscula comparada à velocidade da luz (c) e as massas são pequenas em escala astrofísica; a potência irradiada por ondas gravitacionais no sistema Terra-Lua é de frações de microwatt (perda de raio da ordem de 10⁻³⁰ m/ano), sendo esmagada pelo efeito de maré que afasta a Lua em 3,8 cm/ano.",
            "Porque a gravidade não se propaga em forma de ondas no sistema solar interior.",
            "Porque a Lua não possui massa suficiente para ter atração gravitacional no espaço.",
            "Porque a atmosfera da Terra bloqueia a emissão de ondas gravitacionais impedindo sua propagação.",
            "Porque as ondas gravitacionais empurram a Lua para a frente com a mesma força dos fótons solares."
        ],
        "A",
        "Fórmula da potência quadrupolar de ondas gravitacionais: P = (32/5) * (G⁴/c⁵) * (m₁m₂)²(m₁+m₂) / a⁵; para o sistema Terra-Lua, a potência calculada é da ordem de apenas ~10⁻⁵ Watts (ou menos de 10⁻²⁶ J/s de dissipação).",
        "Contraste ordens de magnitude: Enquanto sistemas relativísticos compactos (como binárias de estrelas de nêutrons Hulse-Taylor ou buracos negros coalescentes) sofrem decaimento orbital dramático, sistemas clássicos lentos têm sua dinâmica dominada puramente pela física newtoniana e pela hidrodinâmica de marés viscosas."
    ),
    (
        "Em um experimento didático avançado com modelo heliomóvel, estudantes constroem uma maquete tridimensional para simular o ângulo de inclinação de 5,14 graus da órbita da Lua e calcular as coordenadas esféricas dos nós. Qual demonstração experimental simples comprova de forma inequívoca que a inclinação da órbita lunar é condição estritamente necessária e suficiente para que não ocorram dois eclipses a cada mês?",
        [
            "Ao zerar a inclinação orbital no modelo (colocando o plano da órbita lunar estritamente coincidente com o plano da eclíptica), a Lua necessariamente intercepta o cone de sombra da Terra a cada Lua Cheia (eclipse lunar) e projeta sua sombra sobre a Terra a cada Lua Nova (eclipse solar), comprovando que a inclinação de ~5° é a responsável direta pela não ocorrência mensal de eclipses.",
            "Ao girar a Lua em alta velocidade, o calor gerado funde as lâmpadas do modelo.",
            "Ao colocar a Lua no modelo, o campo elétrico do plástico atrai poeira da sala de aula.",
            "Ao pintar a Terra de azul, o comprimento de onda da luz solar muda de amarelo para vermelho.",
            "Ao desligar a luz do quarto, o modelo prova que os eclipses ocorrem apenas no escuro."
        ],
        "A",
        "Modelagem experimental do plano orbital: Com inclinação zero (i = 0°), o vetor de posição da Lua conteria sempre z = 0 no referencial heliocêntrico eclíptico; como a soma dos raios angulares é sempre maior que zero, o alinhamento da sizígia seria perfeito a cada 14,75 dias.",
        "O papel geométrico da inclinação de 5,14°: Com a inclinação real, a distância vertical z da Lua ao plano da eclíptica atinge até d_lua * sen(5,14°) ≈ 384.400 km * 0,0896 ≈ 34.400 km acima ou abaixo do plano; como o diâmetro da Terra é de apenas ~12.742 km e a umbra lunar é estreita, a sombra erra o alvo na esmagadora maioria das luas novas e cheias."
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
        
        if etapa2:
            questoes_embaralhadas.append((enunciado, alternativas, nova_letra, explicacao, etapa2))
        else:
            questoes_embaralhadas.append((enunciado, alternativas, nova_letra, explicacao))
            
    return questoes_embaralhadas

def gerar_lista():
    random.seed(42) # reprodutibilidade
    q_basicas = embaralhar_alternativas(questoes_basicas)
    q_intermediarias = embaralhar_alternativas(questoes_intermediarias)
    q_dificeis = embaralhar_alternativas(questoes_dificeis)

    caminho_final = "content/fundamental-2/8-ano/ciencias/cap-12-fases-lua-eclipses/ebooks/ef08ci12-exercicios.md"
    arquivo_temporario = "temp_draft.md"

    linhas = []
    linhas.append("---")
    linhas.append('série: "8º Ano"')
    linhas.append('disciplina: "Ciências"')
    linhas.append('unidade_temática: "Terra e Universo"')
    linhas.append('objeto_de_conhecimento: "Fases da Lua e eclipses"')
    linhas.append("habilidades:")
    linhas.append('  - "EF08CI12"')
    linhas.append('ebook_fonte: "content/fundamental-2/8-ano/ciencias/cap-12-fases-lua-eclipses/ebooks/ef08ci12.md"')
    linhas.append("total_exercicios: 60")
    linhas.append('distribuicao: "20 básicos, 20 intermediários, 20 difíceis"')
    linhas.append('nivel_dificuldade: "Gradual (Básico ao Difícil)"')
    linhas.append('tempo_estimado_resolucao: "120 minutos"')
    linhas.append('status_de_revisao: "Homologado"')
    linhas.append("palavras_chave:")
    linhas.append('  - "fases da Lua"')
    linhas.append('  - "eclipses"')
    linhas.append('  - "eclipse solar"')
    linhas.append('  - "eclipse lunar"')
    linhas.append('  - "umbra e penumbra"')
    linhas.append('  - "nós lunares"')
    linhas.append('  - "geometria espacial"')
    linhas.append('  - "Sobral 1919"')
    linhas.append('fonte_bibliografica: "Base Nacional Comum Curricular (BNCC), Kepler e Einstein"')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios: Fases da Lua e Eclipses: Geometria Espacial, Órbitas e Fenômenos Celestes\n")

    # Básicas (1 a 20)
    linhas.append("## Nível Básico (Questões 01 a 20)\n")
    for idx, q in enumerate(q_basicas, start=1):
        i = idx
        enunciado, alts, gab, resolucao = q
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF08CI12 | dificuldade: basico | objeto: Fases da Lua e eclipses -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        for letra, alt in zip(["A", "B", "C", "D", "E"], alts):
            linhas.append(f"- ({letra}) {alt}")
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}). {resolucao}\n")

    # Intermediárias (21 a 40)
    linhas.append("## Nível Intermediário (Questões 21 a 40)\n")
    for idx, q in enumerate(q_intermediarias, start=21):
        i = idx
        enunciado, alts, gab, resolucao = q
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF08CI12 | dificuldade: intermediario | objeto: Fases da Lua e eclipses -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        for letra, alt in zip(["A", "B", "C", "D", "E"], alts):
            linhas.append(f"- ({letra}) {alt}")
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}). {resolucao}\n")

    # Difíceis (41 a 60)
    linhas.append("## Nível Difícil (Questões 41 a 60)\n")
    for idx, q in enumerate(q_dificeis, start=41):
        i = idx
        enunciado, alts, gab, etapa1, etapa2 = q
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF08CI12 | dificuldade: dificil | objeto: Fases da Lua e eclipses -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        for letra, alt in zip(["A", "B", "C", "D", "E"], alts):
            linhas.append(f"- ({letra}) {alt}")
        
        etapa1_fmt = re.sub(r'^\*{0,2}Etapa 1:?\*{0,2}\s*', '', etapa1).strip()
        etapa2_fmt = re.sub(r'^\*{0,2}Etapa 2:?\*{0,2}\s*', '', etapa2).strip()
        
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}).\n>\n> - **Etapa 1:** {etapa1_fmt}\n>\n> - **Etapa 2:** {etapa2_fmt}\n")

    linhas.append("## Referências\n")
    linhas.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018.")
    linhas.append("- BÍGOLO, L. O. Astronomia e Astrofísica. São Paulo: Livraria da Física, 2017.")
    linhas.append("- CARROLL, Bradley W.; OSTLIE, Dale A. An Introduction to Modern Astrophysics. 2. ed. Cambridge: Cambridge University Press, 2017.")
    linhas.append("- OLIVEIRA FILHO, Kepler de Souza; SARAIVA, Maria de Fátima Oliveira. Astronomia e Astrofísica. 4. ed. São Paulo: LF Editorial, 2017.")
    linhas.append("- ZEILIK, Michael. Astronomy: The Evolving Universe. 9. ed. Cambridge: Cambridge University Press, 2002.\n")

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

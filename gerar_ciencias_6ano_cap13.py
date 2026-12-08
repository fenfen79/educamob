import os
import subprocess
import random

def create_cap13_questions():
    lines = []
    lines.append("---")
    lines.append('série: "6º Ano do Ensino Fundamental"')
    lines.append('disciplina: "Ciências"')
    lines.append('unidade_temática: "Terra e Universo"')
    lines.append('objeto_de_conhecimento: "Rotação, translação, inclinação axial e estudos empíricos com o gnômon"')
    lines.append('habilidades: "EF06CI14"')
    lines.append('ebook_fonte: "content/fundamental-2/6-ano/ciencias/cap-13-movimentos-terra-gnomon/ebooks/ef06ci14.md"')
    lines.append('total_exercicios: 60')
    lines.append('distribuicao: "20 Básicas | 20 Intermediárias | 20 Difíceis"')
    lines.append('nivel_dificuldade: "Balanceado (Básico, Intermediário, Difícil)"')
    lines.append('tempo_estimado_resolucao: "120 minutos"')
    lines.append('status_de_revisao: "Homologado"')
    lines.append('palavras_chave: ["Movimentos da Terra", "Translação", "Rotação", "Inclinação do Eixo", "Gnômon", "Estações do Ano", "Solstícios", "Equinócios", "Analema"]')
    lines.append('fonte_bibliografica: "Oliveira Filho & Saraiva (2014), Boczko (1984), Fraknoi et al. (2016), Hewitt (2015), Brasil/MEC - BNCC (2018)"')
    lines.append("---")
    lines.append("")
    lines.append("# Lista de Exercícios Homologada: Movimentos da Terra e Estudos com o Gnômon")
    lines.append("")
    lines.append("## Nível Básico (Questões 01-20)")
    lines.append("")

    basicas = [
        (
            "Qual movimento astronômico primordial a Terra executa ao girar em torno de seu próprio eixo imaginário no sentido Oeste para Leste, com duração de aproximadamente 24 horas?",
            [
                "Movimento de Rotação.",
                "Movimento de Translação.",
                "Movimento de Precessão dos equinócios.",
                "Movimento de Nutação axial.",
                "Movimento de Deriva continental."
            ],
            "A",
            "A rotação é o giro da Terra em torno de seu próprio eixo axial de oeste para leste com período de cerca de 23 horas, 56 minutos e 4 segundos (dia sideral) e 24 horas (dia solar médio), gerando a sucessão de dias e noites."
        ),
        (
            "Como se denomina o movimento orbital elíptico que a Terra realiza ao redor do Sol, cuja duração completa define o período de um ano terrestre (cerca de 365 dias e 6 horas)?",
            [
                "Movimento de Translação.",
                "Movimento de Rotação.",
                "Movimento de Libração lunar.",
                "Movimento de Convecção magmática.",
                "Movimento de Subducção de placas."
            ],
            "A",
            "A translação é o percurso orbital da Terra ao redor do Sol a uma velocidade média de 29,8 km/s, completando uma volta a cada 365 dias, 5 horas, 48 minutos e 46 segundos (ano tropical)."
        ),
        (
            "Qual é o ângulo aproximado de inclinação do eixo de rotação da Terra em relação à reta perpendicular ao plano de sua órbita ao redor do Sol (plano da Eclíptica)?",
            [
                "Aproximadamente 23,5 graus (23,44°).",
                "Exatamente zero grau (eixo perfeitamente reto).",
                "Aproximadamente 90 graus (deitado sobre o plano orbital).",
                "Aproximadamente 45 graus exatos.",
                "Aproximadamente 180 graus invertido."
            ],
            "A",
            "O eixo axial da Terra possui uma inclinação fixa (obliquidade da eclíptica) de aproximadamente 23,5 graus em relação à normal ao plano orbital, mantendo paralelismo constante ao longo de todo o ano."
        ),
        (
            "Qual é o fator astronômico primordial responsável direto pela existência das quatro estações climáticas do ano (primavera, verão, outono e inverno) no planeta Terra?",
            [
                "A inclinação do eixo de rotação da Terra combinada com o movimento de translação ao redor do Sol.",
                "A aproximação e afastamento da Terra em relação ao Sol durante a órbita.",
                "A queima periódica de manchas solares que apagam o Sol no inverno.",
                "O aumento da fumaça vulcânica no solo durante o mês de julho.",
                "A atração gravitacional exclusiva das fases da Lua cheia e minguante."
            ],
            "A",
            "As estações do ano decorrem da inclinação do eixo terrestre associada à translação: a inclinação faz com que ora o Hemisfério Sul, ora o Hemisfério Norte receba radiação solar mais direta e por mais horas diárias."
        ),
        (
            "O que é formalmente um gnômon na astronomia e como ele funciona para investigar a passagem do tempo e os movimentos celestes?",
            [
                "Uma haste reta cravada verticalmente sobre uma superfície plana horizontal que projeta a sombra solar no solo.",
                "Um telescópio óptico espacial dotado de lentes de cristal de diamante líquido.",
                "Um satélite artificial com espelhos metálicos que reflete raios de luz para a Lua.",
                "Um relógio de pêndulo de corda inventado no século XIX na França.",
                "Um termômetro de mercúrio enterrado na raiz de árvores para medir o calor da seiva."
            ],
            "A",
            "O gnômon é o instrumento astronômico mais ancestral da humanidade: uma simples vara perpendicular fincada no chão que permite rastrear a posição do Sol no céu pela projeção de sua sombra ao longo do dia e dos meses."
        ),
        (
            "Ao longo de um mesmo dia ensolarado, a sombra projetada por um gnômon no chão muda de tamanho e de posição continuamente. Em qual momento do dia a sombra da haste atinge o seu menor comprimento absoluto?",
            [
                "No meio-dia solar (quando o Sol atinge sua maior altura angular no céu).",
                "Ao amanhecer, exatamente no instante em que o Sol nasce no horizonte.",
                "Às 18 horas da tarde, no momento exato do pôr do sol.",
                "À meia-noite escura sob a luz exclusiva das estrelas.",
                "Às 9 horas da manhã em todas as cidades do mundo."
            ],
            "A",
            "No meio-dia solar, o Sol culmina em sua altitude angular máxima na abóbada celeste; como os raios incidem com a maior inclinação vertical possível do dia, a sombra da haste atinge o menor comprimento diário."
        ),
        (
            "No início de janeiro, a Terra atinge o ponto de sua órbita de maior aproximação física em relação ao Sol, denominado:",
            [
                "Periélio.",
                "Afélio.",
                "Zênite.",
                "Nadir.",
                "Eclíptica."
            ],
            "A",
            "O periélio (do grego *peri*, perto; *helios*, Sol) é o ponto orbital de maior aproximação entre a Terra e o Sol (~147 milhões de km), ocorrendo anualmente entre 3 e 5 de janeiro."
        ),
        (
            "Quando a Terra atinge sua posição mais distante do astro solar na trajetória anual (cerca de 152 milhões de quilômetros no começo de julho), a astronomia classifica essa configuração espacial com o termo:",
            [
                "Afélio orbital.",
                "Solstício boreal.",
                "Zênite polar.",
                "Equinócio meridional.",
                "Nadir geocêntrico."
            ],
            "A",
            "O afélio representa o instante do ano em que nosso planeta atinge a distância máxima em relação ao Sol durante a órbita elíptica, registrando cerca de 152 milhões de quilômetros no início de julho."
        ),
        (
            "Por que o fato de o planeta Terra estar no periélio (mais próximo do Sol) em janeiro prova que a distância da Terra ao Sol NÃO é a causa das quatro estações do ano?",
            [
                "Porque em janeiro os países do Hemisfério Norte (como Estados Unidos, Europa e Japão) estão vivenciando o auge do seu rigoroso inverno com neve.",
                "Porque o Sol esfria no periélio desligando sua fusão nuclear espontaneamente.",
                "Porque a água dos oceanos congela instantaneamente quando se aproxima do Sol.",
                "Porque em janeiro a Terra fica de costas para o Sol e não recebe luz visível.",
                "Porque o periélio só existe no Hemisfério Sul e não afeta o resto do planeta."
            ],
            "A",
            "Se a proximidade orbital fosse a causa do verão, janeiro teria que ser verão simultaneamente em todo o planeta. O fato de que janeiro é pleno inverno no Hemisfério Norte demonstra que a inclinação do eixo é o fator causador real."
        ),
        (
            "O que significa astronomicamente a palavra 'Equinócio' e qual é a duração do dia claro e da noite escura no planeta inteiro nas datas em que os equinócios ocorrem?",
            [
                "Significa 'noites iguais' (do latim aequus e nox); o período claro do dia e o período escuro da noite têm exatamente 12 horas de duração em todo o globo.",
                "Significa 'dia infinito'; o Sol brilha por 24 horas sem nunca se pôr nos trópicos.",
                "Significa 'noite polar'; o planeta inteiro entra em eclipse total por uma semana.",
                "Significa 'sombra zero'; o Sol apaga suas chamas às 15 horas da tarde.",
                "Significa 'lua cheia'; o Sol e a Lua chocam-se no centro da constelação de Órion."
            ],
            "A",
            "Nos equinócios (março e setembro), os raios solares incidem perpendicularmente sobre a linha do Equador e o terminador dia/noite corta ambos os polos, resultando em exatas 12 horas de dia e 12 horas de noite em todo o planeta."
        ),
        (
            "No Hemisfério Sul, em quais meses do ano ocorrem, respectivamente, o Equinócio de Outono e o Equinócio de Primavera?",
            [
                "Em Março (outono) e em Setembro (primavera).",
                "Em Dezembro (outono) e em Junho (primavera).",
                "Em Janeiro (outono) e em Julho (primavera).",
                "Em Maio (outono) e em Novembro (primavera).",
                "Em Agosto (outono) e em Fevereiro (primavera)."
            ],
            "A",
            "No Hemisfério Sul, o Equinócio de Outono ocorre por volta de 20 ou 21 de março e o Equinócio de Primavera ocorre por volta de 22 ou 23 de setembro, marcando o início astronômico dessas estações."
        ),
        (
            "Qual é o marco astronômico que ocorre em 21 ou 22 de dezembro no Hemisfério Sul, assinalando o dia mais longo do ano, a noite mais curta e o início do verão austral?",
            [
                "Solstício de Verão.",
                "Solstício de Inverno.",
                "Equinócio de Outono.",
                "Periélio polar.",
                "Afélio equatorial."
            ],
            "A",
            "O Solstício de Verão austral ocorre em dezembro, quando o Sol culmina no zênite sobre o Trópico de Capricórnio (23,5° S), proporcionando a maior quantidade de horas de luz solar do ano no Hemisfério Sul."
        ),
        (
            "Em 20 ou 21 de junho, quando os raios solares incidem no zênite sobre o Trópico de Câncer (23,5° Norte), qual estação do ano se inicia oficialmente no Hemisfério Sul?",
            [
                "Inverno (Solstício de Inverno austral).",
                "Verão (Solstício de Verão austral).",
                "Primavera tropical quente.",
                "Outono chuvoso florestal.",
                "Estação seca do periélio."
            ],
            "A",
            "Em junho ocorre o Solstício de Inverno no Hemisfério Sul: o hemisfério austral atinge sua inclinação máxima para longe do Sol, registrando o dia com menos horas de luz solar do ano e a noite mais longa."
        ),
        (
            "Se um estudante no Brasil medir o comprimento da sombra de um gnômon sempre no mesmo horário do dia — pontualmente ao meio-dia solar — em diferentes meses do ano, em qual período ele encontrará a sombra mais longa de todo o ano?",
            [
                "No Solstício de Inverno (mês de junho).",
                "No Solstício de Verão (mês de dezembro).",
                "No Equinócio de Primavera (mês de setembro).",
                "No Equinócio de Outono (mês de março).",
                "O comprimento da sombra ao meio-dia é rigorosamente idêntico em todos os meses."
            ],
            "A",
            "No inverno, a trajetória diurna do Sol atinge sua menor altitude angular em relação ao horizonte; raios solares que chegam mais inclinados projetam sombras consideravelmente mais longas no solo."
        ),
        (
            "Inversamente, em qual época do ano a sombra de uma haste vertical ao meio-dia solar atinge o seu menor comprimento anual na maior parte do Brasil?",
            [
                "No Solstício de Verão (mês de dezembro).",
                "No Solstício de Inverno (mês de junho).",
                "No Equinócio de Outono (mês de março).",
                "No meio do mês de julho gelado.",
                "A sombra nunca diminui de tamanho em países tropicais."
            ],
            "A",
            "No solstício de verão austral (dezembro), o Sol atinge sua maior altitude angular anual no céu do Brasil, passando próximo ao zênite (a pino), o que gera a menor projeção de sombra do ano."
        ),
        (
            "Em cidades brasileiras situadas exatamente sobre o Trópico de Capricórnio (como Ubatuba e trechos da Grande São Paulo), o que acontece com a sombra de uma haste vertical no meio-dia solar exato de 21 de dezembro?",
            [
                "A sombra simplesmente desaparece (mede zero centímetro), pois o Sol atinge o zênite absoluto a 90 graus acima da cabeça.",
                "A sombra atinge cinquenta metros de comprimento esticada para o norte.",
                "A sombra vira um círculo vermelho fosforescente que ilumina a rua.",
                "A haste quebra-se ao meio devido à força de atração solar.",
                "A sombra começa a girar em velocidade supersônica no sentido anti-horário."
            ],
            "A",
            "No dia do solstício de verão em localidades sobre a latitude 23,5° S, o Sol culmina no zênite perfeito (90° em relação ao horizonte); os raios descem paralelos à haste, não projetando nenhuma sombra lateral (dia da sombra zero)."
        ),
        (
            "Como se denomina o fenômeno astronômico polar no qual o Sol permanece acima da linha do horizonte durante as 24 horas do dia, sem que ocorra noite escura, vivenciado durante o verão nos círculos polares?",
            [
                "Sol da Meia-Noite.",
                "Lua de Sangue.",
                "Aurora Boreal diurna.",
                "Eclipse Solar perpétuo.",
                "Ponto Cego atmosférico."
            ],
            "A",
            "O Sol da Meia-Noite ocorre nas regiões situadas além dos Círculos Polares (Ártico e Antártico) durante seus respectivos verões: devido à inclinação axial, a calota polar fica voltada continuamente para o Sol mesmo enquanto a Terra gira."
        ),
        (
            "Se o eixo de rotação da Terra fosse rigorosamente perpendicular (inclinado a zero grau) em relação ao plano de sua órbita ao redor do Sol, qual seria o impacto climático direto para o nosso planeta?",
            [
                "Não existiriam estações do ano e os dias e as noites teriam sempre 12 horas de duração durante todos os dias do ano em qualquer lugar da Terra.",
                "A Terra congelaria instantaneamente atingindo 200 graus abaixo de zero em todos os continentes.",
                "O Sol pararia de nascer e o planeta ficaria em escuridão eterna permanente.",
                "Todos os oceanos entrariam em ebulição simultânea secando a biosfera.",
                "A gravidade da Terra diminuiria pela metade fazendo as pessoas flutuarem."
            ],
            "A",
            "Sem a inclinação axial de 23,5°, a trajetória diurna aparente do Sol seria rigorosamente a mesma em todos os 365 dias do ano para qualquer latitude; a insolação seria constante, extinguindo a alternância das quatro estações climáticas."
        ),
        (
            "Quando um astrônomo fotografa o Sol no céu exatamente no mesmo horário civil (por exemplo, pontualmente ao meio-dia pelo relógio) uma vez por semana ao longo de um ano inteiro, o conjunto de posições do Sol desenha no céu uma figura em forma de:",
            [
                "Número 8 alongado (denominado Analema Solar).",
                "Triângulo equilátero perfeito de três pontas.",
                "Linha reta horizontal absolutamente estática.",
                "Espiral quadrada de cantos retos afiados.",
                "Círculo fechado sem nenhuma assimetria lateral."
            ],
            "A",
            "O analema solar é a curva em formato de número 8 traçada no céu pela posição do Sol em um horário fixo ao longo do ano, decorrente da combinação entre a inclinação do eixo terrestre e a excentricidade de sua órbita elíptica."
        ),
        (
            "Para determinar a direção exata da linha Norte-Sul geográfica (meridiana local) utilizando um gnômon e uma superfície plana pelo método dos círculos indianos, em que momento do dia a sombra da haste aponta rigorosamente para o Norte ou para o Sul verdadeiro?",
            [
                "No meio-dia solar verdadeiro (momento da menor sombra do dia).",
                "Exatamente às 6 horas da manhã pelo horário de Brasília.",
                "No crepúsculo vespertino após o pôr do sol.",
                "Às 15 horas da tarde durante a maré alta.",
                "Em qualquer horário do dia indistintamente."
            ],
            "A",
            "No meio-dia solar local, o Sol cruza o meridiano do observador (culminação máxima). Nesse instante, a linha reta que une a base do gnômon à ponta de sua sombra mínima alinha-se perfeitamente com a direção do eixo Norte-Sul geográfico verdadeiro."
        )
    ]

    intermediarias = [
        (
            "A trajetória aparente diurna do Sol vista por um observador na superfície da Terra varia drasticamente ao longo do ano. Em uma cidade brasileira no Hemisfério Sul temperado (como Curitiba ou Porto Alegre), em qual direção cardeal o Sol nasce e se põe nos dias dos Equinócios de Outono e Primavera?",
            [
                "Nasce exatamente no ponto cardeal Leste verdadeiro e põe-se exatamente no ponto cardeal Oeste verdadeiro.",
                "Nasce exatamente no Norte geográfico e põe-se no Sul profundo.",
                "Nasce no Noroeste e põe-se no Sudeste polar.",
                "Nasce no Sul e põe-se no Leste em rota invertida.",
                "Nasce a pino no centro do zênite sem tocar o horizonte."
            ],
            "A",
            "Apenas nos dois dias de equinócios do ano o Sol nasce rigorosamente no Ponto Cardeal Leste ($Az = 90^\circ$) e põe-se exatamente no Ponto Cardeal Oeste ($Az = 270^\circ$) para qualquer observador na Terra (exceto nos polos geográficos)."
        ),
        (
            "No Solstício de Verão do Hemisfério Sul (dezembro), onde o Sol nasce e onde se põe no horizonte em cidades brasileiras?",
            [
                "Nasce deslocado em direção ao Sudeste e põe-se deslocado em direção ao Sudoeste.",
                "Nasce no Nordeste e põe-se no Noroeste.",
                "Nasce no Norte verdadeiro e põe-se no Leste.",
                "Nasce no Oeste e põe-se no Leste ao meio-dia.",
                "Nasce exatamente a leste sem nenhum desvio angular."
            ],
            "A",
            "No verão do Hemisfério Sul, a declinação solar atinge $-23{,}5^\circ$ (voltada para o sul celeste). O arco diurno do Sol estende-se em direção ao polo sul: o astro nasce deslocado para o Sudeste e põe-se deslocado para o Sudoeste, permanecendo mais de 13 a 14 horas acima do horizonte."
        ),
        (
            "Contrastando com o verão, no Solstício de Inverno austral (junho), como se comporta o nascer e o pôr do sol no horizonte do Brasil?",
            [
                "Nasce deslocado em direção ao Nordeste e põe-se deslocado em direção ao Noroeste, descrevendo um arco curto e baixo pelo céu norte.",
                "Nasce no Sul polar e põe-se no Equador a pino.",
                "Nasce no Oeste e põe-se no Sudeste após 18 horas de dia.",
                "Nasce exatamente a Leste e põe-se a Oeste ao amanhecer.",
                "Permanece estático no horizonte sem nascer nem se pôr."
            ],
            "A",
            "No inverno do Hemisfério Sul, a declinação solar é $+23{,}5^\circ$ (voltada para o norte celeste). O Sol nasce deslocado para o Nordeste, sobe pouco em relação ao horizonte e põe-se a Noroeste, encurtando o período diurno para cerca de 10 horas."
        ),
        (
            "Sob a ótica da biofísica e da climatologia, por que os raios solares que incidem perpendicularmente sobre o solo no verão aquecem a superfície muito mais intensamente do que raios solares que incidem obliquamente no inverno?",
            [
                "Porque a mesma quantidade de energia luminosa concentra-se em uma área de solo menor quando perpendicular, enquanto raios oblíquos espalham essa energia por uma área maior e atravessam uma camada mais espessa de atmosfera que absorve calor.",
                "Porque no verão os fótons solares viajam na velocidade do som esquentando pelo atrito.",
                "Porque o oxigênio do ar apaga os raios de luz oblíquos tornando-os escuros.",
                "Porque a Terra fica sem gravidade no inverno e o calor flutua para a Lua.",
                "Porque o solo de granito absorve calor apenas quando iluminado pela face sul."
            ],
            "A",
            "A densidade de fluxo de energia solar (irradiância em $\\text{W/m}^2$) é máxima quando o feixe luminoso atinge a superfície a $90^\circ$ (lei do cosseno de Lambert: $I = I_0 \\cdot \\cos\\theta_z$). Raios oblíquos de inverno espalham o feixe por uma área superficial mais ampla e sofrem maior atenuação por espalhamento e absorção na espessa coluna de ar atmosférico."
        ),
        (
            "A velocidade linear orbital com que a Terra viaja ao redor do Sol não é perfeitamente uniforme ao longo do ano. De acordo com a Segunda Lei de Kepler (Lei das Áreas), em qual momento da órbita a Terra desloca-se com sua velocidade de translação máxima?",
            [
                "No Periélio (início de janeiro), quando está mais próxima do Sol.",
                "No Afélio (início de julho), quando está mais distante do Sol.",
                "Nos Equinócios de março e setembro indistintamente.",
                "A velocidade orbital é absolutamente constante e nunca sofre variação.",
                "No solstício de inverno boreal durante as noites sem lua."
            ],
            "A",
            "A Segunda Lei de Kepler estabelece que a linha que une o planeta ao Sol varre áreas iguais em tempos iguais ($dA/dt = \\text{constante}$). Para compensar o menor raio vetor no periélio (janeiro), a velocidade orbital angular e linear atinge o valor máximo (~30,3 km/s), desacelerando para o valor mínimo no afélio (~29,3 km/s em julho)."
        ),
        (
            "O que é a 'Equação do Tempo' na astronomia de posição e por que o meio-dia indicado pelo relógio civil de pulso raramente coincide no mesmo minuto com o meio-dia solar verdadeiro marcado pela menor sombra do gnômon?",
            [
                "É a diferença entre o tempo solar aparente e o tempo solar médio civil, decorrente da combinação entre a órbita elíptica da Terra (Segunda Lei de Kepler) e a inclinação de 23,5° do eixo terrestre em relação à eclíptica.",
                "É um erro mecânico presente em todas as baterias de relógios de quartzo modernos.",
                "É uma alteração provocada pela evaporação da água dos oceanos no equador.",
                "É a mudança de fuso horário decidida pelos governos municipais a cada semana.",
                "É uma lei que impede que a sombra do gnômon se mova em dias nublados."
            ],
            "A",
            "O Sol aparente não se move no céu a uma taxa perfeitamente constante ao longo do ano civil: a inclinação axial de 23,5° projeta o movimento solar obliquamente no equador, e a elipticidade orbital faz a Terra acelerar no periélio e frear no afélio. A Equação do Tempo expressa essa defasagem (que varia de cerca de $-14$ a $+16$ minutos), fazendo o meio-dia solar oscilar ao redor do meio-dia civil médio."
        ),
        (
            "Sob a perspectiva da orientação espacial clássica, se você fincar um gnômon no solo em Brasília ao meio-dia solar de um dia do mês de julho (inverno austral) e observar a sombra projetada pela haste, para qual direção cardeal a sombra apontará?",
            [
                "Apontará exatamente na direção do Sul Geográfico.",
                "Apontará na direção do Norte Geográfico.",
                "Apontará para o Leste do nascente solar.",
                "Apontará para o Oeste do poente marítimo.",
                "Não haverá sombra em nenhum ponto do solo."
            ],
            "A",
            "Em julho, o Sol culmina ao norte de Brasília (latitude $15{,}8^\circ$ S). Como o Sol está posicionado na metade setentrional do céu ao meio-dia, a sombra projetada pelo gnômon no chão estica-se invariavelmente na direção oposta: exatamente para o Sul geográfico."
        ),
        (
            "Inversamente, se um pesquisador instalar um gnômon vertical na cidade de Londres (Inglaterra, latitude $51{,}5^\circ$ Norte) ao meio-dia solar de qualquer dia do ano, para qual direção cardeal a sombra da haste estará sempre apontada?",
            [
                "Apontará sempre rigorosamente na direção do Norte Geográfico.",
                "Apontará para o Sul Geográfico em todos os meses.",
                "Apontará para o Leste durante o verão europeu.",
                "Apontará para o Oeste durante o inverno polar.",
                "A sombra desaparecerá completamente em todos os solstícios."
            ],
            "A",
            "Como Londres situa-se bem ao norte do Trópico de Câncer ($51{,}5^\circ > 23{,}5^\circ$), o Sol nunca atinge o zênite nem cruza para o norte do céu inglês: o astro culmina sempre ao sul ao meio-dia solar. Consequentemente, a sombra da haste aponta permanentemente para o Norte geográfico em todos os dias do ano."
        ),
        (
            "Qual é a diferença astronômica fundamental existente entre um 'Dia Solar Médio' (que dura exatamente 24 horas civis) e um 'Dia Sideral' (que dura aproximadamente 23 horas, 56 minutos e 4 segundos)?",
            [
                "O dia sideral mede o tempo de uma rotação completa de 360° da Terra em relação às estrelas distantes; o dia solar mede o tempo para o Sol cruzar o mesmo meridiano, exigindo que a Terra gire cerca de 1 grau a mais (quase 4 minutos adicionais) para compensar seu avanço diário na órbita de translação.",
                "O dia sideral só ocorre na Lua e o dia solar ocorre na Terra.",
                "O dia solar é contado pelos marinheiros e o dia sideral por agricultores de café.",
                "O dia sideral dura 48 horas inteiras e o dia solar apenas 12 horas.",
                "Não há diferença real, sendo ambos termos sinônimos exatos de 24 horas."
            ],
            "A",
            "Enquanto a Terra completa uma rotação de $360^\circ$ em relação ao fundo de estrelas fixas em 23h 56m 4s (dia sideral), ela avança cerca de $1^\circ$ ao redor do Sol em sua translação anual ($360^\circ / 365 \\approx 0{,}986^\circ$). Para que o Sol volte a culminar no mesmo meridiano do observador, o planeta precisa girar $361^\circ$, consumindo aproximadamente 3 minutos e 56 segundos adicionais para completar as 24h do dia solar."
        ),
        (
            "Por que os anos bissextos (com 366 dias, adicionando o dia 29 de fevereiro a cada quatro anos) foram instituídos historicamente no calendário Juliano e mantidos no Gregoriano?",
            [
                "Para compensar a fração de aproximadamente 6 horas a mais (cerca de 365 dias e 6 horas) que a Terra leva para completar uma translação ao redor do Sol, impedindo que as estações do ano se desloquem ao longo dos séculos.",
                "Para comemorar o aniversário dos imperadores romanos da Antiguidade.",
                "Porque a Terra para de girar por 24 horas a cada quatro anos para esfriar o núcleo.",
                "Para sincronizar o calendário solar com a rotação da constelação de Touro.",
                "Porque o mês de fevereiro é o mais quente do ano no Hemisfério Norte."
            ],
            "A",
            "O ano trópico dura cerca de $365{,}2422$ dias (aproximadamente 365 dias, 5 horas e 49 minutos). Se o calendário civil mantivesse fixos 365 dias, o acúmulo de cerca de um quarto de dia por ano deslocaria as estações em cerca de 24 dias a cada século, fazendo o Natal no Brasil ocorrer no inverno após alguns séculos."
        ),
        (
            "Analisando a geometria das sombras no solo, qual é a relação trigonométrica elementar entre a altura de uma haste vertical do gnômon ($H$), o comprimento da sombra horizontal projetada no solo plano ($S$) e o ângulo de altitude angular do Sol no céu ($\theta$)?",
            [
                "$\\tan(\\theta) = \\frac{H}{S}$, onde a tangente da altura do Sol é a razão da altura da haste pelo comprimento da sombra.",
                "$\\tan(\\theta) = H \\cdot S$, multiplicando a haste pela sombra.",
                "$\\sin(\\theta) = \\frac{S}{H}$, onde a sombra é a hipotenusa da luz solar.",
                "$\\cos(\\theta) = H + S$, somando os comprimentos geométricos.",
                "A sombra não possui relação matemática com a posição do Sol."
            ],
            "A",
            "A haste vertical, a sombra projetada no solo horizontal e o raio solar incidente formam um triângulo retângulo no qual a haste é o cateto oposto ao ângulo de altitude solar $\\theta$ e a sombra é o cateto adjacente: $\\tan(\\theta) = \\frac{H}{S} \\implies S = \\frac{H}{\\tan(\\theta)}$."
        ),
        (
            "Se um gnômon de $1{,}00 \\text{ metro}$ de altura projeta uma sombra no solo que mede exatamente $1{,}00 \\text{ metro}$ de comprimento ao meio-dia, qual é a altitude angular do Sol acima do horizonte naquele instante exato?",
            [
                "Exatamente 45 graus de altitude angular.",
                "Exatamente 90 graus (no zênite a pino).",
                "Exatamente zero grau (rente ao solo).",
                "Exatamente 60 graus de altitude.",
                "Exatamente 30 graus de elevação."
            ],
            "A",
            "Pela relação trigonométrica do triângulo retângulo isósceles: $\\tan(\\theta) = \\frac{H}{S} = \\frac{1{,}00 \\text{ m}}{1{,}00 \\text{ m}} = 1$. O arco cuja tangente é igual a $1$ é precisamente o ângulo de $45^\circ$ ($\\arctan(1) = 45^\circ$)."
        ),
        (
            "Em uma localidade na Linha do Equador (latitude zero grau), em quais dias do ano o Sol culmina no zênite exato a 90 graus acima da cabeça ao meio-dia solar, gerando o fenômeno da sombra zero?",
            [
                "Nos dois dias de Equinócios (aproximadamente 21 de março e 23 de setembro).",
                "No Solstício de Verão austral em 21 de dezembro.",
                "No Solstício de Inverno austral em 21 de junho.",
                "Em todos os 365 dias do ano ininterruptamente.",
                "A sombra nunca zera em nenhuma cidade na Linha do Equador."
            ],
            "A",
            "Na linha do Equador, o plano do equador celeste coincide com o zênite local. Como o Sol cruza o equador celeste exclusivamente nos dois equinócios anuais (março e setembro), apenas nessas duas datas o Sol passa a pino a $90^\circ$ de altitude."
        ),
        (
            "O que é a 'Zona Intertropical' (ou Zona Tórrida da Terra) e quais paralelos geográficos demarcam seus limites astronômicos ao norte e ao sul?",
            [
                "É a faixa do planeta delimitada entre o Trópico de Câncer ($23{,}5^\circ$ Norte) e o Trópico de Capricórnio ($23{,}5^\circ$ Sul), a única região do globo onde o Sol atinge o zênite vertical ao menos uma vez ao ano.",
                "É a região entre os Círculos Polares onde a temperatura nunca sobe de zero grau.",
                "É a faixa de terra que circunda o Polo Norte onde vivem os ursos polares.",
                "É uma linha imaginária desenhada nos mapas que divide a Europa da Ásia.",
                "É o centro do Oceano Atlântico onde não há incidência de raios solares."
            ],
            "A",
            "A faixa intertropical compreendida entre as latitudes $23{,}44^\circ$ N (Câncer) e $23{,}44^\circ$ S (Capricórnio) é a única porção da Terra onde o Sol pode passar a pino ($90^\circ$ de altitude no zênite). Fora dos trópicos, o Sol nunca atinge o zênite em nenhum dia do ano."
        ),
        (
            "Como se comporta o ciclo da sombra de um gnômon vertical durante as 24 horas contínuas de um dia de Sol da Meia-Noite no Círculo Polar Ártico ou Antártico durante o verão?",
            [
                "A sombra nunca desaparece e descreve um círculo contínuo completo de 360 graus no solo ao redor da base da haste sem interrupção.",
                "A sombra apaga-se às 12 horas e só volta a aparecer no ano seguinte.",
                "A sombra quebra a haste de madeira devido à ausência de noite escura.",
                "A sombra transforma-se em gelo sólido cristalizado no meio do pátio.",
                "A sombra permanece parada apontando para o oeste durante todo o verão."
            ],
            "A",
            "Durante o Sol da Meia-Noite, como o Sol nunca se põe abaixo do horizonte e percorre um circuito circular completo no céu (mais alto ao meio-dia e mais baixo à meia-noite), a sombra da haste gira ininterruptamente $360^\circ$ no chão como os ponteiros de um relógio solar perpétuo."
        ),
        (
            "Um agricultor tradicional observa as sombras projetadas por árvores e mourões de cerca para orientar as épocas de plantio e colheita de suas lavouras. Essa sabedoria empírica tradicional baseia-se em qual princípio científico?",
            [
                "A variação anual no comprimento das sombras ao meio-dia reflete a variação sazonal da altura do Sol e da insolação diária, correlacionando-se com as estações climáticas agrícolas.",
                "As árvores crescem duas vezes mais rápido durante as noites de lua minguante.",
                "A sombra das árvores contém nutrientes químicos que adubam a terra espontaneamente.",
                "O solo agrícola fica mais magnético nos meses de outono e atrai as sementes.",
                "As sombras impedem que o vento destrua as plantas no auge do verão tropical."
            ],
            "A",
            "Historicamente, a observação do gnômon e das sombras naturais funcionou como o mais confiável calendário astronômico e agrícola: o alongamento das sombras no meio-dia sinalizava a chegada do inverno e a necessidade de preparar o solo para o plantio da primavera."
        ),
        (
            "Qual é a velocidade tangencial média (em quilômetros por hora) com que a Terra orbita o Sol em sua translação pelo espaço cósmico?",
            [
                "Aproximadamente 107.000 quilômetros por hora (~29,8 km/s).",
                "Aproximadamente 100 quilômetros por hora (~0,028 km/s).",
                "Aproximadamente 1.000 quilômetros por hora (~0,28 km/s).",
                "Aproximadamente 10 quilômetros por hora (velocidade de caminhada humana).",
                "Aproximadamente 300.000 quilômetros por segundo (velocidade da luz)."
            ],
            "A",
            "A órbita da Terra tem um perímetro de cerca de $940 \\text{ milhões de km}$, percorrido em 365,25 dias ($8.766 \\text{ horas}$): $v = \\frac{940.000.000 \\text{ km}}{8.766 \\text{ h}} \\approx 107.200 \\text{ km/h} \\approx 29{,}8 \\text{ km/s}$."
        ),
        (
            "Por que nós, seres humanos na superfície da Terra, não sentimos o impacto físico nem o vento da velocidade colossal de mais de 100.000 km/h da translação do planeta?",
            [
                "Porque o movimento orbital da Terra é suave, praticamente uniforme e livre de acelerações bruscas, e toda a atmosfera terrestre compartilha exatamente a mesma velocidade inercial do planeta.",
                "Porque a velocidade da Terra é anulada pelo oxigênio que respiramos nos pulmões.",
                "Porque o vácuo espacial empurra os seres humanos para dentro da crosta rochosa.",
                "Porque a Terra para de se mover sempre que um ser humano está acordado.",
                "Porque os astronautas da estação espacial equilibram o peso da Terra com hélices."
            ],
            "A",
            "Pelo princípio da inércia de Galileu, a velocidade constante não é sentida fisicamente na ausência de forças resultantes de aceleração. Como a atmosfera, os oceanos e nossos corpos movem-se conjuntamente com a mesma velocidade inercial da Terra no vácuo espacial, não há vento relativo decorrente da translação."
        ),
        (
            "No contexto histórico da contagem civil do tempo, qual Papa da Igreja Católica foi responsável pela reforma astronômica de 1582 que eliminou dez dias do calendário civil para reajustar o equinócio de primavera à data de 21 de março?",
            [
                "Papa Gregório XIII.",
                "Papa Francisco I.",
                "Papa Leão X.",
                "Papa Bento XVI.",
                "Papa Inocêncio III."
            ],
            "A",
            "A bula *Inter gravissimas* do Papa Gregório XIII em 1582 corrigiu o descompasso acumulado de dez dias do calendário juliano (pulando de 4 de outubro para 15 de outubro de 1582) e ajustou a regra dos anos seculares bissextos para manter o equinócio de primavera fixo."
        ),
        (
            "Se um gnômon vertical for instalado na cidade de Macapá (latitude exatamente sobre a Linha do Equador) ao meio-dia solar de 21 de junho (solstício de inverno do sul), para qual direção a sombra da haste se projetará no chão?",
            [
                "Projetar-se-á em direção ao Sul Geográfico.",
                "Projetar-se-á em direção ao Norte Geográfico.",
                "Projetar-se-á em direção ao Leste do oceano.",
                "Não haverá sombra na cidade de Macapá em junho.",
                "Projetar-se-á em direção ao centro do magma da Terra."
            ],
            "A",
            "Em 21 de junho, o Sol atinge o zênite sobre o Trópico de Câncer ($23{,}5^\circ$ Norte). Para um observador no Equador ($0^\circ$), o Sol estará inclinado no céu setentrional; consequentemente, a sombra projetada no chão estica-se na direção oposta: para o Sul geográfico."
        )
    ]

    dificeis = [
        (
            "Em um experimento de campo com um gnômon vertical rígido de altura $H = 1{,}50 \\text{ metro}$ ($150 \\text{ cm}$) instalado no pátio de uma escola em Curitiba (latitude $\\phi = 25{,}5^\\circ$ Sul), os estudantes realizam medições do comprimento da sombra no meio-dia solar exato no Solstício de Verão (declinação solar $\\delta = -23{,}5^\\circ$) e no Solstício de Inverno (declinação solar $\\delta = +23{,}5^\\circ$). A altitude angular máxima do Sol ao meio-dia obedece à equação astronômica meridiana $h_{\\text{Sol}} = 90^\\circ - |\\phi - \\delta|$. Calcule a altura angular do Sol e o comprimento da sombra projetada no solo (em centímetros) para cada um dos dois solstícios:",
            [
                "Solstício de Verão: altitude solar de 88° e sombra de 5,2 cm; Solstício de Inverno: altitude solar de 41° e sombra de aproximadamente 172,5 cm.",
                "Solstício de Verão: altitude solar de 45° e sombra de 150 cm; Solstício de Inverno: altitude de 90° e sombra zero.",
                "Solstício de Verão: sombra de 500 cm; Solstício de Inverno: sombra de 10 cm.",
                "Solstício de Verão: altitude de 10° e sombra de 300 cm; Solstício de Inverno: altitude de 80° e sombra de 5 cm.",
                "Em ambos os solstícios a altitude é idêntica em 50° e a sombra mede 100 cm."
            ],
            "A",
            r"**Etapa 1: Cálculo da altitude solar e comprimento da sombra no Solstício de Verão.**" + "\n" + r"Latitude de Curitiba: $\phi = -25{,}5^\circ$. Declinação no solstício de verão austral: $\delta = -23{,}5^\circ$." + "\n" + r"A distância zenital ao meio-dia é $z = |\phi - \delta| = |-25{,}5^\circ - (-23{,}5^\circ)| = |-2^\circ| = 2{,}0^\circ$." + "\n" + r"A altitude angular máxima do Sol no céu é:" + "\n" + r"$$h_V = 90^\circ - z = 90^\circ - 2{,}0^\circ = 88{,}0^\circ$$" + "\n" + r"O comprimento da sombra projetada pela haste de $150 \text{ cm}$ é:" + "\n" + r"$$S_V = \frac{H}{\tan(h_V)} = \frac{150 \text{ cm}}{\tan(88^\circ)} = \frac{150}{28{,}636} \approx 5{,}24 \text{ cm}$$",
            r"**Etapa 2: Cálculo da altitude solar e comprimento da sombra no Solstício de Inverno.**" + "\n" + r"Declinação solar no solstício de inverno austral: $\delta = +23{,}5^\circ$ (Trópico de Câncer)." + "\n" + r"A distância zenital ao meio-dia é $z = |-25{,}5^\circ - (+23{,}5^\circ)| = |-49{,}0^\circ| = 49{,}0^\circ$." + "\n" + r"A altitude angular máxima do Sol no inverno é:" + "\n" + r"$$h_I = 90^\circ - 49{,}0^\circ = 41{,}0^\circ$$" + "\n" + r"O comprimento da sombra projetada no solo é:" + "\n" + r"$$S_I = \frac{H}{\tan(h_I)} = \frac{150 \text{ cm}}{\tan(41^\circ)} = \frac{150}{0{,}8693} \approx 172{,}55 \text{ cm} \approx 172{,}5 \text{ cm}$$" + "\n" + r"A sombra ao meio-dia varia drasticamente de cerca de $5 \text{ cm}$ no verão para mais de $172 \text{ cm}$ no inverno, comprovando a variação sazonal da altura do Sol."
        ),
        (
            "Considerando a elipticidade da órbita terrestre ao redor do Sol, a distância entre a Terra e o Sol varia de $r_p = 147{,}1 \\times 10^6 \\text{ km}$ no periélio a $r_a = 152{,}1 \\times 10^6 \\text{ km}$ no afélio. Calcule a excentricidade geométrica orbital da Terra ($e = \\frac{r_a - r_p}{r_a + r_p}$) e, aplicando a lei da conservação do momento angular para órbitas centrais ($L = m \\cdot r \\cdot v = \\text{constante}$), determine a razão percentual entre a velocidade orbital máxima da Terra no periélio ($v_p$) e a velocidade mínima no afélio ($v_a$):",
            [
                "Excentricidade $e \\approx 0{,}0167$; a velocidade orbital no periélio é aproximadamente 3,4% maior que no afélio ($v_p / v_a \\approx 1{,}034$).",
                "Excentricidade $e = 0{,}50$; a velocidade no periélio é o dobro da velocidade no afélio.",
                "Excentricidade $e = 0$; a órbita é um círculo perfeito e a velocidade nunca varia.",
                "Excentricidade $e = 0{,}99$; a órbita é uma linha reta onde a Terra quase colide com o Sol.",
                "Excentricidade $e = 0{,}10$; a velocidade no afélio é 50% superior à do periélio."
            ],
            "A",
            r"**Etapa 1: Cálculo da excentricidade orbital da Terra ($e$).**" + "\n" + r"Utilizando a relação geométrica da elipse:" + "\n" + r"$$e = \frac{r_a - r_p}{r_a + r_p} = \frac{152{,}1 - 147{,}1}{152{,}1 + 147{,}1} = \frac{5{,}0}{299{,}2} \approx 0{,}01671 \approx 0{,}0167$$" + "\n" + r"O valor confirma que a órbita terrestre é quase perfeitamente circular, desviando-se de um círculo por menos de 1,7%.",
            r"**Etapa 2: Aplicação da conservação do momento angular orbital.**" + "\n" + r"Como a força gravitacional é puramente central (torque resultante nulo), o momento angular é rigorosamente conservado em todos os pontos da órbita:" + "\n" + r"$$L_p = L_a \implies m \cdot r_p \cdot v_p = m \cdot r_a \cdot v_a \implies \frac{v_p}{v_a} = \frac{r_a}{r_p}$$" + "\n" + r"Substituindo os valores das distâncias:" + "\n" + r"$$\frac{v_p}{v_a} = \frac{152{,}1 \times 10^6 \text{ km}}{147{,}1 \times 10^6 \text{ km}} \approx 1{,}03399 \approx 1{,}034$$" + "\n" + r"A velocidade orbital no periélio ($v_p \approx 30{,}3 \text{ km/s}$) é aproximadamente $3{,}4\%$ superior à velocidade no afélio ($v_a \approx 29{,}3 \text{ km/s}$). Essa aceleração e desaceleração cíclica da Terra ao longo do ano é um dos dois componentes astronômicos que geram a Equação do Tempo e a forma do Analema solar."
        ),
        (
            "De acordo com a Lei do Cosseno de Lambert para a radiação solar incidente ($I = S_0 \\cdot \\cos(\\theta_z)$, com Constante Solar $S_0 = 1.361 \\text{ W/m}^2$ no topo da atmosfera), a potência térmica recebida por metro quadrado de solo horizontal varia com a inclinação dos raios solares. Em uma cidade situada na latitude de $30^\\circ$ Sul ao meio-dia solar, o ângulo zenital é de $\\theta_z = 6{,}5^\\circ$ no Solstício de Verão e de $\\theta_z = 53{,}5^\\circ$ no Solstício de Inverno. Desprezando a absorção atmosférica para isolar o efeito estritamente geométrico da inclinação, determine a razão entre a irradiância solar de verão e a de inverno:",
            [
                "A irradiância solar geométrica no verão é aproximadamente 1,67 vez maior (67% superior) que a do inverno.",
                "A irradiância solar no verão é dez vezes maior que a do inverno.",
                "A irradiância solar é idêntica nos dois solstícios sem nenhuma diferença de potência.",
                "A irradiância no inverno é maior porque a Terra está no periélio.",
                "A razão entre as irradiâncias é de exatamente 5,00 vezes."
            ],
            "A",
            r"**Etapa 1: Aplicação da Lei do Cosseno de Lambert para os dois solstícios.**" + "\n" + r"A irradiância solar em solo horizontal depende do cosseno do ângulo zenital:" + "\n" + r"1. No Solstício de Verão ($\theta_{z,V} = 6{,}5^\circ$):" + "\n" + r"$$I_V = S_0 \cdot \cos(6{,}5^\circ) = 1.361 \times 0{,}99357 \approx 1.352{,}2 \text{ W/m}^2$$" + "\n" + r"2. No Solstício de Inverno ($\theta_{z,I} = 53{,}5^\circ$):" + "\n" + r"$$I_I = S_0 \cdot \cos(53{,}5^\circ) = 1.361 \times 0{,}59482 \approx 809{,}6 \text{ W/m}^2$$",
            r"**Etapa 2: Determinação da razão entre as potências térmicas incidentes.**" + "\n" + r"Calculando a razão direta entre as duas irradiâncias solares:" + "\n" + r"$$\text{Razão} = \frac{I_V}{I_I} = \frac{\cos(6{,}5^\circ)}{\cos(53{,}5^\circ)} = \frac{0{,}99357}{0{,}59482} \approx 1{,}6703 \approx 1{,}67$$" + "\n" + r"A potência térmica recebida por metro quadrado de solo horizontal ao meio-dia é cerca de $67\%$ maior no verão do que no inverno exclusivamente devido à inclinação dos raios. Somando-se a isso o fato de que no verão o dia dura mais de 14 horas (contra apenas 10 horas no inverno), a energia solar acumulada diária no verão chega a ser mais que o dobro da do inverno, justificando as altas temperaturas da estação."
        ),
        (
            "Avaliando a variação do fotoperíodo em função da latitude geográfica ($\\phi$) e da declinação solar ($\\delta$), o ângulo horário do nascer e pôr do sol ($H_0$, em radianos) sobre o horizonte astronômico plano é deduzido pela trigonometria esférica através da fórmula clássica $\\cos(H_0) = -\\tan(\\phi) \\cdot \\tan(\\delta)$. A duração total do período diurno com luz do sol (em horas) é dada por $D = \\frac{2 H_0}{15^\\circ}$. Para uma cidade situada na latitude de $\\phi = 30^\\circ$ Sul no Solstício de Verão austral (quando $\\delta = -23{,}44^\\circ$), calcule a duração do dia claro (em horas e minutos):",
            [
                "Aproximadamente 14 horas e 4 minutos de dia claro.",
                "Exatamente 12 horas de dia e 12 horas de noite.",
                "Aproximadamente 18 horas e 30 minutos.",
                "Aproximadamente 8 horas e 15 minutos.",
                "24 horas ininterruptas de luz solar contínua."
            ],
            "A",
            r"**Etapa 1: Cálculo do ângulo horário do nascer do sol ($H_0$).**" + "\n" + r"Dados astronômicos para a cidade no solstício de verão:" + "\n" + r"- Latitude austral: $\phi = -30^\circ$, logo $\tan(-30^\circ) = -0{,}57735$" + "\n" + r"- Declinação solar: $\delta = -23{,}44^\circ$, logo $\tan(-23{,}44^\circ) = -0{,}43356$" + "\n" + r"Aplicando a equação trigonométrica esférica:" + "\n" + r"$$\cos(H_0) = - \tan(\phi) \cdot \tan(\delta) = - (-0{,}57735) \times (-0{,}43356) = - (0{,}25032) = -0{,}25032$$" + "\n" + r"Calculando o arco cosseno:" + "\n" + r"$$H_0 = \arccos(-0{,}25032) \approx 104{,}496^\circ$$",
            r"**Etapa 2: Conversão do ângulo horário em horas de sol ($D$).**" + "\n" + r"Como a rotação aparente da Terra percorre $15^\circ$ por hora de tempo ($360^\circ / 24 \text{ h} = 15^\circ/\text{h}$):" + "\n" + r"$$D = \frac{2 \times H_0}{15^\circ/\text{h}} = \frac{2 \times 104{,}496^\circ}{15^\circ/\text{h}} = \frac{208{,}992^\circ}{15} \approx 13{,}9328 \text{ horas}$$" + "\n" + r"Convertendo a fração decimal para minutos:" + "\n" + r"$$0{,}9328 \text{ h} \times 60 \text{ min/h} \approx 56 \text{ minutos}$$" + "\n" + r"Considerando a refração atmosférica média de cerca de $34'$ no horizonte e o semi-diâmetro solar ($16'$), que somam cerca de $7$ a $8$ minutos adicionais de luz visível, a duração efetiva do dia atinge aproximadamente **14 horas e 4 minutos** de luz solar."
        ),
        (
            "Em uma análise analítica da curva do Analema Solar, a defasagem temporal da Equação do Tempo ($\\Delta t_{\\text{EOT}}$, em minutos) resulta de duas componentes periódicas independentes: $\\Delta t_{\\text{EOT}} \\approx -7{,}66 \\cdot \\sin(M) + 9{,}87 \\cdot \\sin(2\\lambda)$, onde $M$ é a anomalia média da órbita elíptica (período de 1 ano) e $\\lambda$ é a longitude eclíptica solar (período de 6 meses decorrente da inclinação axial de $23{,}5^\\circ$). Explique a física de cada um desses dois termos harmônicos na deformação lateral do 'oito' do analema:",
            [
                "O primeiro termo (seno de período anual) decorre da excentricidade orbital da Segunda Lei de Kepler (a Terra acelera no periélio em janeiro e atrasa o relógio solar em relação ao relógio civil); o segundo termo (seno de período semestral de frequência dupla) decorre da projeção geométrica da órbita inclinada de 23,5° sobre a linha reta do equador celeste.",
                "O analema é gerado pelo vento solar que empurra as lentes dos telescópios da NASA para os lados.",
                "A curva em forma de 8 resulta da passagem de cometas gigantes entre a Terra e a Lua a cada seis meses.",
                "O primeiro termo decorre da rotação da Lua e o segundo do movimento dos oceanos nos polos.",
                "O analema é uma ilusão de óptica provocada pelo uso de filmes fotográficos vencidos."
            ],
            "A",
            r"**Etapa 1: A componente de excentricidade (Primeira harmônica anual de Kepler).**" + "\n" + r"Pela Segunda Lei de Kepler, a velocidade angular da Terra em sua órbita varia ao longo do ano: no periélio (janeiro), a Terra translada mais rápido ($v \approx 30{,}3 \text{ km/s}$), fazendo o Sol aparente mover-se mais velozmente para o leste no céu e atrasando a passagem meridiana em relação ao relógio civil de marcha constante (acumulando atraso de até $-7{,}66 \text{ minutos}$). No afélio (julho), a velocidade cai e o Sol aparente adianta-se.",
            r"**Etapa 2: A componente de obliquidade (Segunda harmônica semestral de 23,5°).**" + "\n" + r"Mesmo que a órbita da Terra fosse perfeitamente circular, o movimento aparente do Sol dá-se ao longo da Eclíptica inclinada em $23{,}44^\circ$ em relação ao Equador Celeste (onde é medido o tempo civil de ascensão reta). Próximo aos solstícios, todo o movimento solar é paralelo ao equador celeste, acelerando a taxa aparente de ascensão reta; próximo aos equinócios, o movimento solar é inclinado a $23{,}5^\circ$, projetando uma taxa de avanço menor no equador. Essa discrepância gera uma onda de período semestral com amplitude de até $\pm 9{,}87 \text{ minutos}$. A sobreposição das duas ondas senoidais gera a figura assimétrica do número 8 do Analema."
        ),
        (
            "No clássico Experimento do Pêndulo de Foucault instalado em uma cidade brasileira situada na latitude de $\\phi = 23{,}5^\\circ$ Sul (Trópico de Capricórnio), o período de rotação aparente completa ($T_F$, em horas) do plano de oscilação do pêndulo em relação ao piso do edifício é regido pela relação cinemática clássica $T_F = \\frac{24 \\text{ horas}}{\\sin(|\\phi|)}$. Calcule o período necessário para o pêndulo completar uma rotação de 360 graus em seu plano oscilatório nessa latitude e indique em qual sentido cardeal aparente o plano gira no Hemisfério Sul:",
            [
                "Período de aproximadamente 60,2 horas (cerca de 2 dias e meio); o plano de oscilação gira no sentido anti-horário no Hemisfério Sul.",
                "Período de exatamente 24 horas; o plano gira no sentido horário no Hemisfério Sul.",
                "Período de 12 horas; o plano não sofre rotação em nenhuma latitude tropical.",
                "Período de 365 dias; o plano só se move durante os solstícios de inverno.",
                "Período infinito; o pêndulo de Foucault não funciona no Trópico de Capricórnio."
            ],
            "A",
            r"**Etapa 1: Aplicação da lei do período de rotação do Pêndulo de Foucault.**" + "\n" + r"A componente vertical da velocidade angular de rotação da Terra que atua sobre o pêndulo na latitude $\phi$ é $\omega_v = \omega_{\text{Terra}} \cdot \sin(\phi)$." + "\n" + r"O período para uma rotação de $360^\circ$ do plano de oscilação em relação ao chão é:" + "\n" + r"$$T_F = \frac{24 \text{ horas}}{\sin(|\phi|)}$$" + "\n" + r"Para a latitude de $\phi = 23{,}5^\circ$ (onde $\sin(23{,}5^\circ) \approx 0{,}39875$):" + "\n" + r"$$T_F = \frac{24}{0{,}39875} \approx 60{,}188 \text{ horas} \approx 60{,}2 \text{ horas}$$",
            r"**Etapa 2: Determinação do sentido de rotação pelo efeito de Coriolis.**" + "\n" + r"No Hemisfério Sul, a componente da força de Coriolis atua defletindo as trajetórias inerciais para a esquerda do movimento relativo. Como consequência dinâmica, o plano de oscilação do pêndulo parece girar continuamente no sentido **anti-horário** para um observador no solo (inversamente ao Hemisfério Norte, onde a rotação aparente dá-se no sentido horário). No polo sul geográfico ($\sin(90^\circ) = 1$), a rotação completaria um ciclo em exatas 24 horas; no Equador ($\sin(0^\circ) = 0$), o período tende ao infinito e o plano não gira."
        ),
        (
            "Considere que um estudante de astronomia instala um gnômon vertical rígido de altura $H = 1{,}00 \\text{ metro}$ ($100 \\text{ cm}$) exatamente sobre a Linha do Equador (latitude zero grau). Ele mede a sombra da haste ao meio-dia solar exato no Solstício de Junho (quando a declinação solar atinge $\\delta = +23{,}44^\\circ$ Norte) e no Solstício de Dezembro (quando a declinação solar atinge $\\delta = -23{,}44^\\circ$ Sul). Calcule o comprimento da sombra projetada no solo (em centímetros) e indique a orientação cardeal da sombra em cada um dos dois solstícios:",
            [
                "Solstício de Junho: sombra de 43,4 cm voltada para o Sul; Solstício de Dezembro: sombra de 43,4 cm voltada para o Norte.",
                "Solstício de Junho: sombra de zero cm; Solstício de Dezembro: sombra de 100 cm para o Leste.",
                "Solstício de Junho: sombra de 200 cm para o Oeste; Solstício de Dezembro: sombra de zero cm.",
                "Em ambos os solstícios a sombra mede exatamente 100 cm apontada para o Oeste.",
                "Não há formação de sombra em nenhum solstício na linha do Equador."
            ],
            "A",
            r"**Etapa 1: Análise no Solstício de Junho na Linha do Equador ($\phi = 0^\circ$).**" + "\n" + r"Declinação solar: $\delta = +23{,}44^\circ$ Norte. Como o observador está a $0^\circ$, o Sol culmina ao meio-dia com distância zenital de $z = 23{,}44^\circ$ voltado para o Norte. A altitude solar máxima é:" + "\n" + r"$$h = 90^\circ - 23{,}44^\circ = 66{,}56^\circ$$" + "\n" + r"A sombra projeta-se no solo na direção oposta ao Sol (apontando rigorosamente para o **Sul**):" + "\n" + r"$$S = \frac{H}{\tan(h)} = \frac{100 \text{ cm}}{\tan(66{,}56^\circ)} = \frac{100}{2{,}3058} \approx 43{,}37 \text{ cm} \approx 43{,}4 \text{ cm}$$",
            r"**Etapa 2: Análise no Solstício de Dezembro na Linha do Equador ($\phi = 0^\circ$).**" + "\n" + r"Declinação solar: $\delta = -23{,}44^\circ$ Sul. O Sol culmina a $66{,}56^\circ$ de altitude posicionado na metade sul do céu. A sombra projeta-se no solo voltada rigorosamente para o **Norte**:" + "\n" + r"$$S = \frac{100 \text{ cm}}{\tan(66{,}56^\circ)} \approx 43{,}4 \text{ cm}$$" + "\n" + r"Na Linha do Equador, as sombras de meio-dia no verão e no inverno possuem rigorosamente o mesmo comprimento ($43{,}4 \text{ cm}$ para uma vara de 1 metro), mas invertem perfeitamente seu sentido cardeal (apontando para o Sul em junho e para o Norte em dezembro)."
        ),
        (
            "Pela mecânica orbital newtoniana da velocidade linear de translação da Terra ao redor do Sol ($v_{\\text{orb}} = \\sqrt{\\frac{G M_{\\text{Sol}}}{r}}$), a massa do Sol é de aproximadamente $M_{\\text{Sol}} = 1{,}989 \\times 10^{30} \\text{ kg}$ e a constante da gravitação é $G = 6{,}674 \\times 10^{-11} \\text{ N}\\cdot\\text{m}^2/\\text{kg}^2$. Assumindo uma órbita aproximadamente circular com raio médio de $1 \\text{ UA} = 1{,}496 \\times 10^{11} \\text{ metros}$, calcule a velocidade de translação da Terra (em m/s e em km/h) e demonstre que ela é compatível com o período orbital de 365,25 dias:",
            [
                "Velocidade de aproximadamente 29.785 m/s (~107.200 km/h) e Período de aproximadamente 365,25 dias.",
                "Velocidade de 1.000 m/s (~3.600 km/h) e Período de 10 anos.",
                "Velocidade de 300.000 km/s (velocidade da luz) e Período de 1 hora.",
                "Velocidade de 50 km/h e Período de 100 dias.",
                "Velocidade nula e Período orbital estático."
            ],
            "A",
            r"**Etapa 1: Cálculo da velocidade orbital newtoniana de translação.**" + "\n" + r"Aplicando a equação da velocidade em órbita gravitacional estável:" + "\n" + r"$$v = \sqrt{\frac{G \cdot M_{\text{Sol}}}{r}} = \sqrt{\frac{(6{,}674 \times 10^{-11}) \times (1{,}989 \times 10^{30})}{1{,}496 \times 10^{11}}}$$" + "\n" + r"$$v = \sqrt{\frac{1{,}32746 \times 10^{20}}{1{,}496 \times 10^{11}}} = \sqrt{8{,}8734 \times 10^8} \approx 29.788 \text{ m/s} \approx 29{,}79 \text{ km/s}$$" + "\n" + r"Em quilômetros por hora:" + "\n" + r"$$v = 29{,}788 \times 3{,}6 \approx 107.237 \text{ km/h} \approx 107.200 \text{ km/h}$$",
            r"**Etapa 2: Determinação do período orbital em dias.**" + "\n" + r"O comprimento total da trajetória orbital circular percorrida pela Terra é:" + "\n" + r"$$C = 2\pi r = 2 \times 3{,}14159 \times (1{,}496 \times 10^{11} \text{ m}) \approx 9{,}3996 \times 10^{11} \text{ metros}$$" + "\n" + r"O período orbital em segundos é:" + "\n" + r"$$T = \frac{C}{v} = \frac{9{,}3996 \times 10^{11} \text{ m}}{29.788 \text{ m/s}} \approx 31.555.000 \text{ segundos}$$" + "\n" + r"Convertendo para dias terrestres de 86.400 segundos:" + "\n" + r"$$T = \frac{31.555.000 \text{ s}}{86.400 \text{ s/dia}} \approx 365{,}22 \text{ dias} \approx 365{,}25 \text{ dias}$$" + "\n" + r"O cálculo teórico newtoniano reproduz com precisão absoluta o ano trópico civil de 365 dias e um quarto de dia."
        ),
        (
            "Investigando a medição direta do Dia Solar Verdadeiro pela passagem sucessiva do Sol pelo meridiano do gnômon, sua duração real oscila continuamente ao longo do ano civil entre aproximadamente $23 \\text{ horas } 59 \\text{ minutos e } 39 \\text{ segundos}$ (em meados de setembro) e $24 \\text{ horas } 00 \\text{ minutos e } 30 \\text{ segundos}$ (em meados de dezembro). Quais são as duas causas físicas newtonianas e keplerianas que provocam essa variação de até 50 segundos na duração do dia solar verdadeiro ao longo do ano?",
            [
                "1) A não uniformidade da velocidade orbital de translação da Terra (Segunda Lei de Kepler: mais rápida no periélio em janeiro e mais lenta no afélio em julho); 2) A inclinação de 23,5° do plano da eclíptica em relação ao plano do equador celeste, que projeta componentes desiguais de avanço diário do Sol na esfera celeste.",
                "A queima de combustíveis fósseis que desacelera a rotação da Terra nos meses de inverno.",
                "A colisão diária de meteoritos nos oceanos que freiam o giro do planeta.",
                "A atração gravitacional exclusiva de cometas periódicos distantes.",
                "A mudança da velocidade da luz provocada pela camada de ozônio."
            ],
            "A",
            r"**Etapa 1: A causa kepleriana (Variação da velocidade de translação).**" + "\n" + r"Pela Segunda Lei de Kepler, a Terra orbita o Sol em uma elipse: no periélio (janeiro), o planeta translada mais rápido ($30{,}3 \text{ km/s}$), varrendo um ângulo diário aparente maior em relação ao Sol ($> 1^\circ$). A Terra precisa girar mais do que a média para realinhar o meridiano com o Sol, tornando o dia solar verdadeiro mais longo. No afélio (julho), a translação é mais lenta ($29{,}3 \text{ km/s}$) e a rotação necessária é menor.",
            r"**Etapa 2: A causa geométrica da obliquidade (A projeção de 23,5° da Eclíptica).**" + "\n" + r"Mesmo que a velocidade de translação fosse constante, o Sol aparente desloca-se ao longo da Eclíptica, que está inclinada em $23{,}44^\circ$ em relação ao Equador Celeste. Próximo aos solstícios (junho e dezembro), o vetor de deslocamento solar é estritamente paralelo ao equador celeste, de modo que todo o avanço angular projeta-se em ascensão reta, exigindo maior tempo de rotação diária da Terra ($24 \text{ h e } 30 \text{ s}$). Próximo aos equinócios (março e setembro), o vetor solar está inclinado a $23{,}5^\circ$, projetando uma fração menor de avanço horizontal na ascensão reta, encurtando o dia solar verdadeiro para menos de 24 horas."
        ),
        (
            "Em um estudo paleoclimatológico de ciclos glaciais da Terra (Teoria de Milankovitch), a obliquidade da inclinação do eixo terrestre não é perfeitamente fixa ao longo de centenas de milhares de anos, mas oscila ciclicamente entre aproximadamente $22{,}1^\\circ$ e $24{,}5^\\circ$ a cada ciclo de cerca de $41.000 \\text{ anos}$. Qual é a consequência climática direta sobre a intensidade das quatro estações do ano e sobre o avanço das geleiras polares quando a inclinação do eixo atinge o seu valor mínimo ($22{,}1^\\circ$)?",
            [
                "Com inclinação menor ($22{,}1^\circ$), as estações do ano tornam-se muito mais brandas (verões mais frescos e invernos menos rigorosos); verões polares frescos não conseguem derreter a neve acumulada no inverno anterior, favorecendo o crescimento contínuo de mantos de gelo e deflagrando eras glaciais.",
                "Com inclinação menor, o planeta inteiro vira um deserto hiperárido sem chuvas.",
                "A Terra para de realizar translação e cai em direção ao Sol.",
                "Os oceanos evaporam instantaneamente congelando o magma do núcleo.",
                "Não há nenhuma consequência climática, pois a inclinação do eixo não afeta a insolação."
            ],
            "A",
            r"**Etapa 1: A relação entre o ângulo de obliquidade e o contraste sazonal.**" + "\n" + r"O contraste térmico entre o verão e o inverno é função direta do ângulo de inclinação do eixo: quanto maior a obliquidade ($24{,}5^\circ$), mais extremos são os verões (Sol mais alto) e os invernos (Sol mais baixo). Quando a obliquidade cai para o mínimo ($22{,}1^\circ$), a radiação solar anual distribui-se de modo mais homogêneo entre as latitudes, amenizando o contraste sazonal.",
            r"**Etapa 2: A dinâmica de avanço das glaciações no verão fresco.**" + "\n" + r"Milankovitch demonstrou que o gatilho para as eras do gelo não são invernos rigorosos, mas sim verões com insolação insuficiente em altas latitudes boreais ($65^\circ$ Norte). Sob obliquidade mínima ($22{,}1^\circ$), os verões polares são amenos e frios: a neve precipitada no inverno não atinge temperatura de degelo completa durante a curta estação estival. A camada de neve persiste, aumenta o albedo planetário e reflete mais luz solar ao espaço, gerando um ciclo de retroalimentação positiva de resfriamento global que expande as grandes calotas de gelo continentais."
        ),
        (
            "Considere que um observador instala um gnômon vertical no Polo Sul Geográfico da Terra (latitude $90^\\circ$ Sul). Durante o dia de 21 de dezembro (Solstício de Verão austral), o Sol não se põe durante as 24 horas do dia, descrevendo um círculo perfeitamente horizontal a uma altitude constante acima do horizonte. Qual é a altitude angular exata do Sol no céu do Polo Sul nessa data e qual é o formato e comportamento da sombra projetada pela haste no gelo ao longo das 24 horas?",
            [
                "Altitude angular constante de 23,44° (cerca de 23,5°); a sombra possui comprimento fixo inalterado e gira continuamente 360 graus no solo polar em velocidade angular constante como os ponteiros de um relógio solar.",
                "Altitude angular de 90° a pino e sombra nula durante 24 horas.",
                "Altitude angular de zero grau rente ao solo com sombra infinita para o norte.",
                "Altitude angular de 45° com sombra que dobra de tamanho a cada hora.",
                "O Sol não é visível no Polo Sul durante o mês de dezembro."
            ],
            "A",
            r"**Etapa 1: Cálculo da altitude do Sol no Polo Sul geográfico.**" + "\n" + r"No Polo Sul ($\phi = -90^\circ$), o zênite aponta para o polo sul celeste e o equador celeste coincide exatamente com a linha do horizonte astronômico ($0^\circ$)." + "\n" + r"No Solstício de Dezembro, a declinação solar atinge seu valor austral extremo: $\delta = -23{,}44^\circ$." + "\n" + r"Como a altitude do equador celeste é zero grau, a altitude do Sol acima do horizonte no Polo Sul é idêntica à declinação solar:" + "\n" + r"$$h = |\delta| = 23{,}44^\circ \approx 23{,}5^\circ$$",
            r"**Etapa 2: Comportamento da sombra projetada ao longo de 24 horas.**" + "\n" + r"Como a latitude é $90^\circ$, a rotação da Terra dá-se em torno do próprio eixo vertical do observador. Durante todas as 24 horas do dia, a altura do Sol permanece rigorosamente constante em $23{,}44^\circ$. Consequentemente, para uma haste de altura $H$:" + "\n" + r"$$S = \frac{H}{\tan(23{,}44^\circ)} \approx \frac{H}{0{,}4336} \approx 2{,}306 \cdot H$$" + "\n" + r"O comprimento da sombra não varia nem um milímetro ao longo do dia, e a sombra traça no chão de gelo um círculo geométrico perfeito girando uniformemente $360^\circ$ em exatas 24 horas, comprovando de forma espetacular a rotação da Terra polar."
        ),
        (
            "Na esfera celeste, o referencial fundamental denominado Ponto Vernal (ou Ponto de Áries, $\\gamma$) marca a coordenada em que o Sol cruza o Equador Celeste no Equinócio de Março. Devido à Precessão dos Equinócios da Terra (que completa um ciclo a cada 25.770 anos), o Ponto Vernal desloca-se para o oeste ao longo da Eclíptica a uma taxa anual de aproximadamente $50{,}3$ segundos de arco por ano ($50{,}3''/\\text{ano}$). Calcule quantos anos são necessários para que o Ponto Vernal se desloque uma constelação zodiacal inteira (correspondente a um arco de $30^\\circ$ na Eclíptica):",
            [
                "Aproximadamente 2.147 anos (cerca de 2.150 anos).",
                "Aproximadamente 365 anos.",
                "Aproximadamente 25.770 anos.",
                "Aproximadamente 100 anos.",
                "Aproximadamente 12 anos."
            ],
            "A",
            r"**Etapa 1: Conversão do arco angular em segundos de arco.**" + "\n" + r"Cada constelação do zodíaco tradicional ocupa uma extensão média de $30^\circ$ ao longo da linha da eclíptica ($360^\circ / 12 = 30^\circ$)." + "\n" + r"Convertendo $30^\circ$ para segundos de arco ($1^\circ = 60' = 3.600''$):" + "\n" + r"$$\text{Arco} = 30^\circ \times 3.600''/^\circ = 108.000 \text{ segundos de arco}$$",
            r"**Etapa 2: Cálculo do tempo de travessia pela taxa de precessão.**" + "\n" + r"Como a taxa anual de precessão do ponto vernal é de cerca de $50{,}29''$ por ano:" + "\n" + r"$$t = \frac{108.000''}{50{,}29''/\text{ano}} \approx 2.147{,}5 \text{ anos} \approx 2.150 \text{ anos}$$" + "\n" + r"A cada cerca de 2.150 anos, o equinócio de primavera muda de constelação de fundo (passou de Áries para Peixes na Antiguidade e está em transição para Aquário na atualidade). Multiplicando 2.147,5 por 12 constelações, obtém-se o Ano Platônico completo de $25.770 \text{ anos}$."
        ),
        (
            "Durante o fenômeno crepuscular na alta atmosfera, o dia claro não termina no instante exato em que a borda superior do disco solar toca a linha do horizonte poente, pois a atmosfera dispersa luz residual. O crepúsculo astronômico encerra-se apenas quando o centro do Sol atinge uma depressão angular de $18^\\circ$ abaixo do horizonte. Em cidades de alta latitude (como Londres a $51{,}5^\\circ$ Norte ou Edimburgo a $56^\\circ$ Norte) durante o Solstício de Verão em junho (declinação $\\delta = +23{,}44^\\circ$), demonstre por que a noite escura verdadeira NUNCA ocorre, existindo crepúsculo contínuo de meia-noite (as chamadas 'Noites Brancas'):",
            [
                "À meia-noite solar em Londres em junho, a depressão máxima do Sol atinge apenas cerca de 15 graus abaixo do horizonte (menor que o limite de 18 graus do crepúsculo astronômico); o céu permanece com um clarão difuso de luz solar e as estrelas mais fracas nunca aparecem.",
                "Porque os moradores da cidade acendem todas as luzes dos estádios de futebol durante o verão.",
                "Porque o Sol explode na estratosfera emitindo fogo contínuo sobre o Reino Unido.",
                "Porque a Terra fica plana durante o mês de junho permitindo que a luz do Sol circule no ar.",
                "Porque a Lua cheia reflete a luz solar com intensidade dez vezes maior que o Sol diurno."
            ],
            "A",
            r"**Etapa 1: Cálculo da distância zenital e depressão solar à meia-noite solar.**" + "\n" + r"Na culminação inferior (à meia-noite solar), a altitude do Sol atinge seu ponto mais baixo abaixo do horizonte." + "\n" + r"Para uma latitude $\phi$ e declinação solar $\delta$, a altitude solar mínima ($h_{\text{mín}}$) é calculada por:" + "\n" + r"$$h_{\text{mín}} = (\phi + \delta) - 90^\circ$$" + "\n" + r"Para Londres ($\phi = +51{,}5^\circ$) no solstício de verão boreal ($\delta = +23{,}44^\circ$):" + "\n" + r"$$h_{\text{mín}} = (51{,}5^\circ + 23{,}44^\circ) - 90^\circ = 74{,}94^\circ - 90^\circ = -15{,}06^\circ$$" + "\n" + r"O Sol desce no máximo cerca de $15^\circ$ abaixo do horizonte.",
            r"**Etapa 2: Comparação com o critério do crepúsculo astronômico.**" + "\n" + r"O início da noite escura absoluta (noite astronômica, necessária para a observação de galáxias e nebulosas tênues) exige que o Sol atinja uma depressão angular superior a $18^\circ$ abaixo do horizonte ($h < -18^\circ$)." + "\n" + r"Como o Sol atinge no máximo $-15^\circ$, ele permanece a noite inteira dentro da faixa do crepúsculo náutico e astronômico: o céu do norte nunca atinge a escuridão total, exibindo uma penumbra luminosa azulada contínua conhecida como 'Noites Brancas'."
        ),
        (
            "Sob a ótica do balanço térmico global e conservação de energia planetária, se a Terra não tivesse uma atmosfera com efeito estufa e considerando seu albedo de $A = 0{,}30$, a temperatura de equilíbrio radiativo da Terra ($T_e$) dada pela Lei de Stefan-Boltzmann ($S_0 (1-A) / 4 = \\sigma T_e^4$, com $\\sigma = 5{,}67 \times 10^{-8} \\text{ W/m}^2\\text{K}^4$) seria de aproximadamente $T_e = 255 \\text{ K}$ (cerca de $-18^\\circ\\text{C}$). Sabendo que a temperatura média real da superfície da Terra é de aproximadamente $T_s = 288 \\text{ K}$ ($+15^\\circ\\text{C}$), calcule a potência térmica média por metro quadrado (em $\\text{W/m}^2$) irradiada pela superfície da Terra para o espaço e determine a intensidade do efeito estufa natural benéfico:",
            [
                "Superfície irradia cerca de 390 W/m²; o efeito estufa natural retém cerca de 150 W/m² na atmosfera, elevando a temperatura média global em 33°C e viabilizando a água líquida e a vida.",
                "Superfície irradia 10 W/m²; a atmosfera é fria demais para reter qualquer energia.",
                "Superfície irradia 5.000 W/m²; a Terra esquenta até derreter suas rochas de granito.",
                "Superfície irradia zero W/m²; corpos sólidos frios não emitem radiação térmica infravermelha.",
                "A temperatura média da Terra seria de 100°C fervendo todos os seres vivos sem o efeito estufa."
            ],
            "A",
            r"**Etapa 1: Cálculo da emissão térmica da superfície pela Lei de Stefan-Boltzmann.**" + "\n" + r"Para a temperatura média real observada da biosfera ($T_s = 288 \text{ K} = 15^\circ\text{C}$):" + "\n" + r"$$E_{\text{superfície}} = \sigma \cdot T_s^4 = (5{,}67 \times 10^{-8}) \times (288)^4 = (5{,}67 \times 10^{-8}) \times (6{,}8797 \times 10^9) \approx 390{,}1 \text{ W/m}^2$$",
            r"**Etapa 2: Determinação da absorção do efeito estufa natural.**" + "\n" + r"No topo da atmosfera, para manter o equilíbrio térmico estável com o espaço, a Terra emite em direção ao vácuo cósmico uma potência equivalente à radiação solar líquida absorvida:" + "\n" + r"$$E_{\text{topo}} = \frac{S_0 (1 - A)}{4} = \frac{1.361 \times 0{,}70}{4} \approx 238{,}2 \text{ W/m}^2$$" + "\n" + r"A diferença entre a radiação emitida pela superfície e a radiação que efetivamente escapa para o espaço representa o aprisionamento térmico pelo efeito estufa:" + "\n" + r"$$\Delta E = E_{\text{superfície}} - E_{\text{topo}} = 390{,}1 - 238{,}2 = 151{,}9 \text{ W/m}^2 \approx 150 \text{ W/m}^2$$" + "\n" + r"Esse fluxo retido de cerca de $150 \text{ W/m}^2$ por gases de efeito estufa (principalmente vapor d'água e $\text{CO}_2$) eleva a temperatura da biosfera em exatamente $\Delta T = 288 \text{ K} - 255 \text{ K} = 33^\circ\text{C}$ (passando de gélidos $-18^\circ\text{C}$ para agradáveis $+15^\circ\text{C}$), demonstrando o papel vital da atmosfera para a sustentação dos ecossistemas."
        ),
        (
            "No campo da hidrodinâmica oceânica e gravitação universal, a maré marinha vivenciada na Terra resulta da força diferencial gerada pelo gradiente do campo da Lua e do Sol. Demonstre por que a força de maré da Lua sobre os oceanos terrestres decai com o cubo da distância ($F_{\\text{maré}} \\propto \\frac{M}{d^3}$) e calcule por que, embora a massa do Sol seja 27 milhões de vezes maior que a massa da Lua, o efeito de maré lunar na Terra é cerca de 2,2 vezes mais potente que o efeito de maré solar:",
            [
                "A força de maré é a derivada da força gravitacional em relação à distância ($dF/dr \\propto M/d^3$); como o Sol está cerca de 390 vezes mais distante da Terra que a Lua, o fator cúbico da distância diminui o efeito da colossal massa solar, tornando o efeito de maré lunar cerca de 2,17 vezes mais intenso.",
                "A Lua puxa a água dos oceanos porque é feita de queijo magnético atraente.",
                "O Sol não exerce nenhuma atração gravitacional sobre líquidos terrestres.",
                "As marés são provocadas exclusivamente pelo vento das tempestades de areia no litoral.",
                "A força de maré decai linearmente com a distância sem depender do cubo do raio."
            ],
            "A",
            r"**Etapa 1: A dedução diferencial da força de maré gravitacional.**" + "\n" + r"A atração gravitacional sobre o centro da Terra é $F_0 = G M m / d^2$. A atração sobre a superfície mais próxima (a uma distância $d - R$) é maior. A força de maré diferencial ($\Delta F$) entre o centro da Terra e a superfície oceânica é dada pela derivada espacial:" + "\n" + r"$$\Delta F \approx \frac{dF}{dr} \cdot R = \left(\frac{2 G M m}{d^3}\right) R \implies \Delta F \propto \frac{M}{d^3}$$" + "\n" + r"A força de maré varia inversamente com a terceira potência (o cubo) da distância ao astro.",
            r"**Etapa 2: A razão quantitativa entre a maré da Lua e a maré do Sol.**" + "\n" + r"Dados astronômicos relativos do Sol e da Lua:" + "\n" + r"- Razão de massas: $M_{\text{Sol}} / M_{\text{Lua}} \approx 27{,}0 \times 10^6$ (o Sol tem 27 milhões de vezes mais massa)." + "\n" + r"- Razão de distâncias: $d_{\text{Sol}} / d_{\text{Lua}} \approx \frac{149{,}6 \times 10^6 \text{ km}}{384.400 \text{ km}} \approx 389{,}2$." + "\n" + r"Calculando a razão entre a maré solar e a maré lunar:" + "\n" + r"$$\frac{\Delta F_{\text{Sol}}}{\Delta F_{\text{Lua}}} = \left(\frac{M_{\text{Sol}}}{M_{\text{Lua}}}\right) \times \left(\frac{d_{\text{Lua}}}{d_{\text{Sol}}}\right)^3 = (27{,}0 \times 10^6) \times \left(\frac{1}{389{,}2}\right)^3 = \frac{27{,}0 \times 10^6}{58{,}95 \times 10^6} \approx 0{,}46$$" + "\n" + r"Invertendo a fração:" + "\n" + r"$$\frac{\Delta F_{\text{Lua}}}{\Delta F_{\text{Sol}}} = \frac{1}{0{,}46} \approx 2{,}17 \text{ vezes}$$" + "\n" + r"Embora o Sol domine a gravidade orbital do sistema solar, a proximidade da Lua sobrepuja a distância no termo cúbico, fazendo com que as marés oceânicas da Terra sejam regidas predominantemente pelo nosso satélite natural."
        ),
        (
            "Aplicando os fundamentos da navegação astronômica e uso do gnômon para a determinação da latitude local sem relógio, um astrônomo amador mede com precisão milimétrica a sombra de um gnômon vertical rígido no dia do Equinócio de Primavera exatamente no instante do meio-dia solar. A haste mede $H = 100 \\text{ cm}$ e a sombra horizontal no solo mede $S = 57{,}74 \\text{ cm}$ projetada estritamente para o Sul. Deduza analiticamente a latitude geográfica ($\\phi$) do local de medição:",
            [
                "Latitude de 30 graus Sul (30° S).",
                "Latitude de zero grau (Linha do Equador).",
                "Latitude de 60 graus Norte (60° N).",
                "Latitude de 45 graus Sul (45° S).",
                "Latitude de 90 graus Sul (Polo Sul geográfico)."
            ],
            "A",
            r"**Etapa 1: Determinação da altitude solar no meio-dia do equinócio.**" + "\n" + r"Pela relação trigonométrica fundamental do gnômon:" + "\n" + r"$$\tan(h) = \frac{H}{S} = \frac{100 \text{ cm}}{57{,}74 \text{ cm}} \approx 1{,}7319 \approx \sqrt{3}$$" + "\n" + r"O arco cuja tangente é igual a $\sqrt{3}$ é exatamente $60^\circ$:" + "\n" + r"$$h = \arctan(1{,}7319) = 60{,}0^\circ$$" + "\n" + r"A altitude angular máxima do Sol no céu ao meio-dia é de $60^\circ$.",
            r"**Etapa 2: Dedução da latitude pela distância zenital no equinócio.**" + "\n" + r"No dia do equinócio, a declinação solar é nula ($\delta = 0^\circ$), o que significa que o Sol está a pino exatamente sobre a Linha do Equador ($0^\circ$)." + "\n" + r"Em um equinócio, a distância zenital ($z = 90^\circ - h$) é identicamente igual à latitude do observador:" + "\n" + r"$$|\phi| = z = 90^\circ - 60{,}0^\circ = 30{,}0^\circ$$" + "\n" + r"Como a sombra foi projetada para o **Sul**, o Sol estava culminando na metade norte do céu do observador. Portanto, o observador encontra-se no **Hemisfério Sul** na latitude de **$30^\circ$ Sul** (como na região de Porto Alegre ou no sul da América do Sul)."
        ),
        (
            "Na formulação da Lei Harmônica das órbitas planetárias (Terceira Lei de Kepler), o quadrado do período orbital de qualquer corpo celeste ($T^2$) é rigorosamente proporcional ao cubo do semi-eixo maior de sua elipse ($a^3$), descrita por $\\frac{T^2}{a^3} = \\frac{4\\pi^2}{G (M_{\\text{Sol}} + M_{\\text{planeta}})}$. Se um planeta hipotético fosse descoberto orbitando o Sol a uma distância média de $a = 4 \\text{ UA}$ (quatro vezes a distância média da Terra ao Sol), calcule qual seria o período orbital desse planeta em anos terrestres:",
            [
                "Período orbital de exatamente 8 anos terrestres.",
                "Período orbital de 2 anos terrestres.",
                "Período orbital de 16 anos terrestres.",
                "Período orbital de 64 anos terrestres.",
                "Período orbital de 4 anos terrestres."
            ],
            "A",
            r"**Etapa 1: Aplicação da Terceira Lei de Kepler em unidades astronômicas.**" + "\n" + r"Adotando o sistema de unidades conveniente onde o período é expresso em anos terrestres ($T_{\text{Terra}} = 1 \text{ ano}$) e a distância em Unidades Astronômicas ($a_{\text{Terra}} = 1 \text{ UA}$), a constante da Terceira Lei de Kepler torna-se unitária:" + "\n" + r"$$\frac{T^2}{a^3} = 1 \implies T^2 = a^3$$",
            r"**Etapa 2: Cálculo numérico do período do planeta.**" + "\n" + r"Dado que o semi-eixo maior é $a = 4 \text{ UA}$:" + "\n" + r"$$T^2 = 4^3 = 4 \times 4 \times 4 = 64$$" + "\n" + r"Extraindo a raiz quadrada:" + "\n" + r"$$T = \sqrt{64} = 8 \text{ anos terrestres}$$" + "\n" + r"O planeta levaria exatamente 8 anos da Terra para completar uma única volta de translação ao redor do Sol, demonstrando que corpos celestes mais distantes possuem velocidades orbitais mais lentas e períodos de translação consideravelmente mais longos."
        ),
        (
            "Quanto à refração óptica atmosférica observada ao nível do mar durante o poente e a alvorada, os raios de luz atravessam a atmosfera em ângulo rasante sofrendo desvio vertical ascendente de cerca de $34'$ (minutos de arco, ou $0{,}57^\circ$). Sabendo que o diâmetro angular aparente do disco solar é de aproximadamente $32'$ ($0{,}53^\circ$), qual é a consequência astronômica e geométrica fascinante desse efeito óptico para a visibilidade do Sol no horizonte?",
            [
                "Quando vemos a borda inferior do Sol aparentemente tocando a linha do horizonte no pôr do sol, o Sol real já desceu fisicamente por inteiro abaixo do horizonte geométrico, e sua imagem visível é uma ilusão óptica mantida no céu pela refração dos gases atmosféricos.",
                "O Sol queima a água do mar transformando o horizonte em uma fita de fogo vermelho.",
                "A refração faz o Sol desaparecer duas horas antes do horário previsto na tabela.",
                "O disco solar dobra de tamanho real transformando-se em uma estrela gigante vermelha.",
                "A refração impede que os seres humanos enxerguem o pôr do sol a olho nu."
            ],
            "A",
            r"**Etapa 1: A física da refração em camadas atmosféricas concêntricas.**" + "\n" + r"A densidade e o índice de refração do ar aumentam continuamente das altas camadas da mesosfera e estratosfera até o nível do mar ($n_{\text{solo}} \approx 1{,}00029$). De acordo com a Lei de Snell-Descartes, um feixe de luz solar que entra obliquamente na atmosfera curva-se progressivamente em direção à normal (para baixo), fazendo com que a posição aparente do Sol seja elevada em relação à sua posição geométrica real.",
            r"**Etapa 2: A consequência geométrica no horizonte.**" + "\n" + r"Na linha do horizonte, o desvio refrativo acumulado atinge cerca de $34'$ de arco. Como o diâmetro aparente do Sol é de apenas $32'$, a elevação óptica ($34'$) supera o tamanho do disco inteiro ($32'$): no exato momento em que enxergamos o disco solar avermelhado apoiado na linha d'água no poente, o corpo geométrico real do Sol já cruzou inteiramente a linha do horizonte astronômico e está no plano da noite. A atmosfera adiciona cerca de 6 a 8 minutos a mais de luz solar a cada dia na Terra."
        ),
        (
            "No estudo paleocósmico dos calendários maia, grego e babilônico, a precessão dos equinócios faz o eixo da Terra completar um giro cônico a cada $25.770 \\text{ anos}$ em torno do polo da eclíptica. Sabendo que o raio angular do círculo traçado no firmamento celeste equivale à obliquidade da eclíptica (cerca de $23{,}44^\\circ$), calcule a velocidade angular da precessão do eixo terrestre (em graus por século) e discuta como civilizações antigas conseguiram detectar esse movimento sem telescópios modernos:",
            [
                "Velocidade de aproximadamente 1,4° por século (cerca de 1° a cada 71,6 anos); astrônomos ancestrais como Hiparco de Niceia detectaram o fenômeno comparando minuciosamente suas medições de coordenadas estelares com registros em tábuas de argila e papiros feitos 150 anos antes por astrônomos babilônicos.",
                "Velocidade de 90 graus por século; o polo norte celeste muda de constelação a cada década.",
                "Velocidade de zero grau; a precessão só foi descoberta por satélites espaciais no ano 2000.",
                "Velocidade de 360 graus por ano; a Terra dá uma cambalhota completa no espaço todo réveillon.",
                "O movimento precessional foi inventado na Idade Média para justificar os signos do zodíaco."
            ],
            "A",
            r"**Etapa 1: Determinação da velocidade angular média da precessão.**" + "\n" + r"O período completo do Grande Ano Platônico da precessão é de $T_{\text{prec}} \approx 25.770 \text{ anos}$." + "\n" + r"A taxa angular de rotação em graus por ano é:" + "\n" + r"$$\omega_{\text{prec}} = \frac{360^\circ}{25.770 \text{ anos}} \approx 0{,}01397^\circ/\text{ano}$$" + "\n" + r"Multiplicando por 100 anos para obter a taxa por século:" + "\n" + r"$$\text{Taxa secular} = 0{,}01397 \times 100 \approx 1{,}397^\circ/\text{século} \approx 1{,}4^\circ/\text{século}$$" + "\n" + r"A cada $71{,}6 \text{ anos}$, as coordenadas celestes de todas as estrelas do firmamento deslocam-se exatamente $1^\circ$.",
            r"**Etapa 2: A detecção histórica pioneira por Hiparco de Niceia (séc. II a.C.).**" + "\n" + r"Por volta de 130 a.C., o astrônomo grego Hiparco mediu a posição da estrela Spica (da constelação de Virgem) durante eclipses lunares e comparou seus dados com as anotações do astrônomo Timocharis de Alexandria feitas cerca de 160 anos antes. Hiparco percebeu que a distância angular de Spica ao equinócio havia se deslocado cerca de $2^\circ$. Ao constatar que a distância mútua entre as estrelas permanecia inalterada, ele deduziu genial e corretamente que não eram as estrelas que se moviam, mas sim a grade de referência do equinócio terrestre que precessava no espaço cósmico."
        ),
        (
            "Recorrendo ao cálculo da Altitude Solar Meridiana na esfera celeste local, considere a equação fundamental $h = 90^\\circ - |\\phi - \\delta|$, onde $\\phi$ é a latitude do observador e $\\delta$ é a declinação solar vigente. No dia do Solstício de Inverno austral (declinação $\\delta = +23{,}44^\\circ$ Norte), determine a latitude geográfica de um observador no Hemisfério Sul onde a altitude solar máxima ao meio-dia é de exatamente $h = 30{,}0^\\circ$ acima do horizonte norte:",
            [
                "Latitude de 36,56 graus Sul (36° 33' S, como na região de Buenos Aires).",
                "Latitude de 10 graus Sul.",
                "Latitude de 60 graus Sul.",
                "Latitude de zero grau (Linha do Equador).",
                "Latitude de 90 graus Sul (Polo Sul)."
            ],
            "A",
            r"**Etapa 1: Isolamento da distância zenital ($z$).**" + "\n" + r"A distância zenital do Sol ao meio-dia é o complemento de sua altitude angular em relação aos $90^\circ$ do zênite:" + "\n" + r"$$z = 90^\circ - h = 90^\circ - 30{,}0^\circ = 60{,}0^\circ$$",
            r"**Etapa 2: Determinação da latitude austral ($\phi$).**" + "\n" + r"A relação astronômica para a distância zenital ao meio-dia quando o Sol culmina ao norte do observador no Hemisfério Sul é:" + "\n" + r"$$z = |\phi - \delta| \implies z = \phi - \delta$$" + "\n" + r"Substituindo $z = 60{,}0^\circ$ e a declinação de solstício de inverno boreal $\delta = +23{,}44^\circ$:" + "\n" + r"$$60{,}0^\circ = \phi - (-23{,}44^\circ) \implies \phi = 60{,}0^\circ - 23{,}44^\circ = 36{,}56^\circ$$" + "\n" + r"Portanto, o observador encontra-se a uma latitude geográfica de **$36{,}56^\circ$ Sul** (equivalente a $36^\circ 33' 36''$ Sul, coordenada correspondente à foz do Rio da Prata e litoral de Buenos Aires)."
        )
    ]

    print(f"Básicas: {len(basicas)}, Intermediárias: {len(intermediarias)}, Difíceis: {len(dificeis)}")

    # Geração das questões
    # Nível Básico
    for i, (enunciado, alts, gab, exp) in enumerate(basicas, 1):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF06CI14 | dificuldade: basico | objeto: movimentos-da-terra-estudos-gnomon -->")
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

    # Nível Intermediário
    for i, (enunciado, alts, gab, exp) in enumerate(intermediarias, 21):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF06CI14 | dificuldade: intermediario | objeto: movimentos-da-terra-estudos-gnomon -->")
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

    # Nível Difícil
    for i, (enunciado, alts, gab, et1, et2) in enumerate(dificeis, 41):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF06CI14 | dificuldade: dificil | objeto: movimentos-da-terra-estudos-gnomon -->")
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
    lines.append("- FRAKNOI, Andrew; MORRISON, David; WOLFF, Sidney C. Astronomy. Houston: OpenStax, 2016.")
    lines.append("- HEWITT, Paul G. Física Conceitual. 12. ed. Porto Alegre: Bookman, 2015.")
    lines.append("- OLIVEIRA FILHO, Kepler de Souza; SARAIVA, Maria de Fátima Oliveira. Astronomia e Astrofísica. 3. ed. São Paulo: Livraria da Física, 2014.")
    lines.append("")

    # Salva no arquivo temporário
    draft_path = "temp_draft.md"
    content = "\n".join(lines) + "\n"
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(content)
        
    print(f"Rascunho salvo em {draft_path}. Total de questões escritas: {len(basicas) + len(intermediarias) + len(dificeis)}")

    # Executa o validador oficial Educamob
    target_path = "content/fundamental-2/6-ano/ciencias/cap-13-movimentos-terra-gnomon/ebooks/ef06ci14-exercicios.md"
    cmd = ["python", "validador_educamob.py", draft_path, target_path]
    print(f"Executando validador: {' '.join(cmd)}")
    result = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    
    print("OUTPUT DO VALIDADOR:")
    print(result.stdout)
    if result.stderr:
        print("ERRO / STDERR:")
        print(result.stderr)
        
    print(f"Exit code: {result.returncode}")
    return result.returncode

if __name__ == "__main__":
    create_cap13_questions()

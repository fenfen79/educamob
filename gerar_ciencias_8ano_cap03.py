# -*- coding: utf-8 -*-
"""
Script gerador da lista de exercícios de Ciências - 8º Ano - Capítulo 03
Habilidade: EF08CI03
Objeto: Transformações de energia elétrica
Destino: content/fundamental-2/8-ano/ciencias/cap-03-transformacoes-energia-eletrica/ebooks/ef08ci03-exercicios.md
"""

import os
import subprocess
import re
import random

questoes_basicas = [
    (
        "Como a física classifica os equipamentos elétricos que recebem energia elétrica da rede e a convertem em outras formas úteis de energia?",
        [
            "Receptores elétricos.",
            "Geradores térmicos puros.",
            "Transformadores nucleares.",
            "Isoladores eletrostáticos.",
            "Acumuladores gravitacionais."
        ],
        "A",
        "Aparelhos como motores, lâmpadas, aquecedores e alto-falantes são receptores elétricos, pois transformam energia elétrica recebida em energia mecânica, luminosa, térmica ou sonora."
    ),
    (
        "Qual é o nome do fenômeno físico que descreve a conversão direta de energia elétrica em energia térmica devido às colisões de elétrons em um condutor?",
        [
            "Efeito Joule.",
            "Efeito Doppler.",
            "Efeito Fotoelétrico.",
            "Efeito Estufa.",
            "Efeito Magnus."
        ],
        "A",
        "O Efeito Joule é a liberação de calor decorrente das colisões inelásticas entre os elétrons livres em trânsito e os átomos da rede cristalina do condutor."
    ),
    (
        "Dentre os seguintes aparelhos residenciais, qual deles opera convertendo energia elétrica quase exclusivamente em energia térmica útil?",
        [
            "O ferro elétrico de passar roupas.",
            "O ventilador de teto.",
            "O computador portátil.",
            "O alto-falante bluetooth.",
            "A furadeira de impacto."
        ],
        "A",
        "O ferro elétrico de passar é um aparelho puramente eletrotérmico (resistivo), cujo objetivo é dissipar calor por Efeito Joule para desamassar tecidos."
    ),
    (
        "Qual transformação de energia prioritária ocorre no funcionamento de um liquidificador ou de um ventilador doméstico?",
        [
            "Conversão de energia elétrica em energia mecânica de rotação (cinética).",
            "Conversão de energia química em energia nuclear de fusão.",
            "Conversão de energia luminosa em energia gravitacional estática.",
            "Conversão de energia sonora em ondas eletromagnéticas de rádio.",
            "Conversão de energia térmica em eletricidade estática pura."
        ],
        "A",
        "Liquidificadores e ventiladores utilizam motores elétricos cuja finalidade é converter a energia elétrica consumida da tomada em energia mecânica de rotação de suas pás ou lâminas."
    ),
    (
        "Como se denomina o dispositivo eletromagnético responsável por transformar energia elétrica em energia mecânica de rotação?",
        [
            "O motor elétrico.",
            "O capacitor cerâmico.",
            "O fusível bimetálico.",
            "O voltímetro digital.",
            "O reostato de porcelana."
        ],
        "A",
        "Motores elétricos operam com base na força magnética que atua sobre condutores percorridos por corrente imersos em um campo magnético, produzindo torque e movimento mecânico."
    ),
    (
        "Qual das seguintes tecnologias de iluminação artificial apresenta a maior eficiência energética, convertendo a maior fração de eletricidade em luz visível?",
        [
            "As lâmpadas de tecnologia LED (Diodos Emissores de Luz).",
            "As lâmpadas incandescentes tradicionais com filamento de tungstênio.",
            "Os lampiões a querosene líquido com pavio de algodão.",
            "As velas de parafina com chama de combustão direta.",
            "As lâmpadas a arco voltaico de carvão mineral aberto."
        ],
        "A",
        "As lâmpadas LED utilizam semicondutores para gerar luz por eletroluminescência direta, atingindo rendimentos de 40% a 50% ou mais com mínimo aquecimento parasita, superando de longe as incandescentes (<5%)."
    ),
    (
        "Por que as lâmpadas incandescentes antigas de filamento de tungstênio foram banidas do mercado na maioria dos países?",
        [
            "Porque eram extremamente ineficientes, dissipando mais de 90% a 95% da energia consumida na forma de calor indesejado e menos de 5% a 10% em luz visível.",
            "Porque explodiam como bombas atômicas quando conectadas em tomadas de 110 volts.",
            "Porque emitiam gases venenosos de enxofre que sufocavam os moradores das residências.",
            "Porque consumiam toda a água potável dos canos da casa para resfriar o bulbo de vidro.",
            "Porque funcionavam apenas durante as noites de lua cheia de acordo com a atração lunar."
        ],
        "A",
        "A lâmpada incandescente produz luz através do superaquecimento de um filamento a 2.500°C; como consequência, a imensa maioria da energia elétrica vira calor infravermelho desperdiçado, tornando-a altamente antieconômica."
    ),
    (
        "Qual componente de um alto-falante ou fone de ouvido é responsável por empurrar o ar e gerar ondas sonoras mecânicas audíveis a partir de sinais elétricos?",
        [
            "O diafragma (ou cone cônico) acoplado a uma bobina móvel imersa no campo de um ímã permanente.",
            "O vidro transparente que encapa os fios de cobre externos.",
            "A resistência de aquecimento que ferve o ar circundante.",
            "O disjuntor de segurança embutido no plugue de som.",
            "A hélice giratória de alumínio que sopra vento na orelha."
        ],
        "A",
        "A corrente elétrica variável da música passa pela bobina móvel, que sofre forças magnéticas oscilantes na presença do ímã; a bobina vibra para frente e para trás, movimentando o diafragma que comprime e descomprime o ar criando o som."
    ),
    (
        "Qual processo eletroquímico ocorre no interior de uma bateria de smartphone conectada ao carregador de tomada?",
        [
            "A conversão de energia elétrica em energia química potencial acumulada por meio de reações redox forçadas.",
            "A transformação de energia atômica em combustível fóssil líquido inflamável.",
            "A evaporação completa do eletrólito para resfriar a tela de vidro do aparelho.",
            "A criação espontânea de novos elétrons a partir do calor da carcaça plástica.",
            "O congelamento das moléculas de silício do processador central do telefone."
        ],
        "A",
        "Durante a recarga da bateria de íons de lítio, a corrente contínua fornecida pelo carregador força a ocorrência de reações químicas não espontâneas (eletrólise), migrando íons e elétrons para os eletrodos e armazenando energia química."
    ),
    (
        "O que representa o conceito de 'Potência Útil' na análise do balanço de energia de um aparelho elétrico residencial?",
        [
            "A fração da potência total consumida que é efetivamente transformada na finalidade primária para a qual o equipamento foi projetado.",
            "A quantidade total de calor que queima os dedos do usuário ao tocar no motor em funcionamento.",
            "O valor em dinheiro cobrado pela distribuidora na fatura mensal do consumidor.",
            "O peso físico total do aparelho em quilogramas medido sobre uma balança mecânica.",
            "A voltagem máxima suportada pelo cabo de alimentação antes de sofrer curto-circuito."
        ],
        "A",
        "Potência útil (P_util) é a energia por unidade de tempo convertida com sucesso na função do aparelho (exemplo: vento gerado pelo ventilador, luz emitida pela lâmpada ou trabalho mecânico da batedeira)."
    ),
    (
        "O que estabelece a expressão matemática do balanço de potência em um receptor elétrico real: P_total = P_útil + P_dissipada?",
        [
            "Toda a potência elétrica consumida divide-se rigorosamente entre a parcela que realiza o trabalho desejado e a parcela perdida como calor por atrito e resistências parasitas.",
            "A potência total é sempre o dobro da potência útil multiplicada pelo tempo de uso do aparelho.",
            "A potência dissipada é sempre zero em qualquer eletrodoméstico fabricado no século XXI.",
            "A energia elétrica pode ser destruída no interior de motores elétricos modernos.",
            "Os aparelhos elétricos produzem energia do nada caso sejam ligados em redes de 220 V."
        ],
        "A",
        "Pelo Princípio da Conservação da Energia, a taxa de energia fornecida pela rede (P_total) é a soma estrita da taxa de trabalho útil entregue (P_util) com a taxa de energia inevitavelmente degradada em calor residual (P_dissipada)."
    ),
    (
        "Como se calcula o 'Rendimento Elétrico' (η) de um motor ou dispositivo elétrico a partir de suas potências?",
        [
            "Pela razão adimensional entre a potência útil gerada e a potência total consumida: η = P_útil / P_total.",
            "Pela soma aritmética simples da voltagem com a resistência elétrica do motor.",
            "Pela multiplicação da potência total pela temperatura ambiente em graus Celsius.",
            "Pela divisão da resistência interna pelo comprimento total dos cabos de alimentação.",
            "Pela subtração da amperagem máxima do disjuntor pelo número de tomadas ativas."
        ],
        "A",
        "O rendimento η mede a fração aproveitada de energia: η = P_util / P_total. Expressando em porcentagem, multiplica-se o resultado por 100% (exemplo: se consome 100 W e entrega 80 W úteis, η = 80%)."
    ),
    (
        "Por que é fisicamente impossível construir um motor elétrico comercial com rendimento de 100% (η = 1,0)?",
        [
            "Porque sempre ocorrem perdas inevitáveis por atrito mecânico nos mancais e rolamentos, resistência ôhmica dos enrolamentos de cobre e histerese magnética no núcleo de ferro.",
            "Porque as leis municipais de zoneamento urbano proíbem motores com alta eficiência energética.",
            "Porque a gravidade da Terra freia os elétrons livres quando eles tentam ultrapassar a velocidade do som.",
            "Porque o cobre perde todas as suas propriedades condutoras sempre que atinge temperaturas amenas.",
            "Porque a energia elétrica é uma força puramente imaginária que desaparece após alguns segundos de rotação."
        ],
        "A",
        "Pela Segunda Lei da Termodinâmica e pelas perdas mecânicas e eletromagnéticas reais, parte da energia sempre se degrada irreversivelmente em calor (efeito Joule nos fios, atrito viscoso e no ar, correntes de Foucault no ferro), impedindo η = 100%."
    ),
    (
        "Qual liga metálica de alta resistividade e elevado ponto de fusão é universalmente utilizada na fabricação das resistências de chuveiros elétricos, secadores de cabelo e torradeiras?",
        [
            "O Nicromo (liga metálica formada por níquel e cromo).",
            "O Mercúrio líquido puro de termômetros.",
            "O Alumínio aeronáutico de baixa densidade.",
            "O Chumbo maciço de proteção radiológica.",
            "O Ouro dezoito quilates de alta maleabilidade."
        ],
        "A",
        "O nicromo (tipicamente 80% níquel e 20% cromo) combina alta resistividade elétrica com extraordinária resistência à oxidação em temperaturas incandescentes (>1.000°C), sendo ideal para resistências de aquecimento elétrico."
    ),
    (
        "Qual é o papel da força magnética que atua sobre os condutores do rotor no interior de um motor elétrico de corrente contínua?",
        [
            "Criar um binário de forças (torque) que faz o eixo central girar continuamente em torno de seus apoios.",
            "Transformar os fios de cobre em imãs permanentes de atração gravitacional estática.",
            "Resfriar o motor jogando água destilada sobre as escovas de carvão ativado.",
            "Anular a corrente elétrica da tomada para economizar o consumo de energia da rede.",
            "Emitir luz ultravioleta para iluminar o interior do compartimento mecânico da máquina."
        ],
        "A",
        "Quando a corrente elétrica percorre as espiras do rotor imersas no campo magnético do estator, a Força de Lorentz (F = B·I·L·senθ) atua em lados opostos com sentidos contrários, gerando o torque mecânico que aciona o giro do eixo do motor."
    ),
    (
        "Como as lâmpadas fluorescentes tubulares produzem luz visível em seu interior?",
        [
            "Uma descarga elétrica excita átomos de vapor de mercúrio que emitem radiação ultravioleta invisível; essa radiação é absorvida por uma camada de pó fosfórico na parede interna do tubo que reemite luz visível por fluorescência.",
            "Um pequeno motor elétrico no interior do soquete gira pás de plástico que acendem faíscas de carvão.",
            "O gás hélio armazenado no tubo entra em fusão nuclear espontânea emitindo luz branca pura.",
            "O vidro do tubo é aquecido por uma chama de gás fóssil até ficar incandescente como lava vulcânica.",
            "A corrente elétrica atrai raios solares que ficaram acumulados no telhado durante o período da tarde."
        ],
        "A",
        "O mecanismo envolve excitação atômica: elétrons colidem com átomos de Hg, promovendo transições eletrônicas com emissão de fótons UV. O revestimento de fósforo (material luminescente) absorve o UV e decai emitindo luz no espectro visível (fluorescência)."
    ),
    (
        "Qual é a principal transformação de energia realizada por uma campainha elétrica residencial eletromecânica clássica?",
        [
            "Transformação de energia elétrica em energia magnética e, subsequentemente, em energia sonora de impacto mecânico.",
            "Conversão direta de energia solar em ondas gravitacionais de baixa frequência.",
            "Transformação de calor residual da parede em eletricidade de alta voltagem.",
            "Conversão de ondas sonoras de rádio em luz infravermelha de advertência.",
            "Transformação de energia nuclear em trabalho mecânico de perfuração de paredes."
        ],
        "A",
        "Ao pressionar o botão, a corrente elétrica alimenta um eletroímã; o campo magnético atrai um martelo de ferro que atinge a campânula metálica, convertendo energia elétrica em energia mecânica de impacto e ondas sonoras audíveis no ar."
    ),
    (
        "Em um ferro elétrico de passar roupas com termostato bimetálico, qual é a função desse mecanismo regulador de temperatura?",
        [
            "Desligar automaticamente a resistência quando a temperatura atinge o nível desejado e religá-la quando o ferro esfria, economizando energia e evitando queimaduras no tecido.",
            "Multiplicar a corrente elétrica por dez para acelerar a queima das fibras de algodão.",
            "Transformar a corrente alternada em corrente contínua para carregar baterias externas.",
            "Emitir sinais sonoros de alarme toda vez que a voltagem da tomada cair abaixo de zero.",
            "Impedir a passagem de calor para a base metálica mantendo o ferro permanentemente frio."
        ],
        "A",
        "O termostato bimetálico é formado por duas lâminas de metais com coeficientes de dilatação térmica diferentes soldadas juntas. Ao esquentar, a lâmina curva-se e abre os contatos elétricos, interrompendo a corrente; ao esfriar, ela retorna à posição e fecha o circuito novamente, mantendo a temperatura estável."
    ),
    (
        "Qual é a finalidade do ventilador interno (ventoinha) acoplado na parte traseira de fornos elétricos, computadores ou secadores de cabelo?",
        [
            "Promover a convecção forçada do ar aquecido, transferindo calor com maior velocidade e eficiência para o ambiente ou retirando calor de peças sensíveis.",
            "Girar o eixo do motor para fabricar nova eletricidade para a rede da distribuidora pública.",
            "Emitir luz ultravioleta para desinfetar o interior dos gabinetes plásticos dos equipamentos.",
            "Bloquear o fluxo de elétrons livres para evitar que a tomada da parede tome choque elétrico.",
            "Transformar o ar atmosférico em oxigênio líquido estocado para respiração hospitalar."
        ],
        "A",
        "A ventoinha acionada por um pequeno motor elétrico força a circulação de massas de ar (convecção forçada): em secadores e fornos ela transporta o calor gerado pela resistência para a carga; em computadores e inversores ela remove calor de semicondutores, evitando o superaquecimento do sistema."
    ),
    (
        "O que estabelece a Lei de Joule em relação à quantidade de calor gerada por um condutor percorrido por corrente durante determinado tempo?",
        [
            "O calor gerado é diretamente proporcional à resistência do condutor, ao quadrado da corrente elétrica e ao tempo de circulação (Q = R · I² · Δt).",
            "O calor depende exclusivamente da temperatura da água da chuva no telhado da residência.",
            "A quantidade de calor diminui à medida que o tempo passa, cessando após alguns minutos.",
            "O calor independe da corrente elétrica e varia com o volume de ar presente na tomada.",
            "A energia térmica gerada em um fio é sempre inversamente proporcional à voltagem da fonte."
        ],
        "A",
        "A Lei de Joule formaliza quantitativamente o aquecimento ôhmico: a taxa de calor (potência térmica P = R·I²) multiplicada pelo tempo Δt resulta na energia térmica transferida: Q = R · I² · Δt (em Joules)."
    )
]

questoes_intermediarias = [
    (
        "Um motor elétrico de uma máquina de lavar consome da tomada uma potência elétrica total de P_total = 800 W. Durante o ciclo de centrifugação, o motor desenvolve uma potência mecânica útil no cesto de P_útil = 640 W. Qual é o rendimento elétrico desse motor e qual é a potência térmica dissipada por ele?",
        [
            "O rendimento é de 80% (η = 0,80) e a potência dissipada na forma de calor e ruído é de 160 W.",
            "O rendimento é de 125% e a potência dissipada é de 1.440 W.",
            "O rendimento é de 50% e a potência dissipada é de 400 W.",
            "O rendimento é de 95% e a potência dissipada é de 40 W.",
            "O motor não dissipa calor porque toda a energia elétrica vira energia magnética pura."
        ],
        "A",
        "Cálculo do rendimento elétrico: η = P_util / P_total = 640 W / 800 W = 0,80 (ou 80%). Pelo balanço de potência (P_total = P_util + P_dissipada): P_dissipada = P_total - P_util = 800 W - 640 W = 160 W."
    ),
    (
        "Considere as seguintes afirmativas sobre as transformações de energia elétrica em dispositivos residenciais:\nI. Em um chuveiro elétrico, a potência elétrica é convertida integralmente em calor útil por efeito Joule com rendimento térmico próximo a 100% em relação à água que escoa.\nII. Os motores elétricos transformam energia mecânica em energia elétrica por indução eletrostática contínua.\nIII. Em alto-falantes acústicos, uma fração da energia elétrica transforma-se em calor na resistência ôhmica da bobina móvel.\nEstá correto o que se afirma em:",
        [
            "I e III, apenas.",
            "I, II e III.",
            "II, apenas.",
            "II e III, apenas.",
            "Nenhuma das afirmativas."
        ],
        "A",
        "A afirmativa II está incorreta porque os motores transformam energia elétrica em energia mecânica (e não o inverso; quem converte mecânica em elétrica são os geradores). A afirmativa I é correta (o resistor do chuveiro é imerso na água, transferindo praticamente 100% do calor gerado para ela) e a III é verdadeira (a bobina aquece por efeito Joule parasita). Logo, I e III estão corretas."
    ),
    (
        "Um resistor de chuveiro de resistência R = 11 Ω opera conectado a uma rede elétrica de 220 V. Qual é a potência térmica de aquecimento gerada por esse chuveiro por Efeito Joule?",
        [
            "4.400 W (calculada por P = U² / R = (220)² / 11 = 48.400 / 11 = 4.400 W).",
            "20 W (calculada por 220 dividido por 11).",
            "2.420 W (calculada por 220 multiplicado por 11).",
            "484 W (calculada por 220 ao quadrado dividido por 100).",
            "44.000 W (calculada multiplicando 4.400 por dez)."
        ],
        "A",
        "Pela combinação da Lei de Ohm e Lei de Joule: P = U² / R = (220 V)² / 11 Ω = 48.400 / 11 = 4.400 Watts (4,4 kW), potência padrão da posição 'verão' em muitos chuveiros elétricos."
    ),
    (
        "Uma lâmpada LED de 10 W produz a mesma quantidade de fluxo luminoso útil (em lúmens) do que uma antiga lâmpada incandescente de 60 W. Qual é a economia percentual no consumo de energia elétrica obtida ao substituir a lâmpada incandescente pela lâmpada LED?",
        [
            "Aproximadamente 83,3% de economia na energia elétrica consumida para a mesma iluminação.",
            "Exatamente 16,7% de economia no consumo de eletricidade.",
            "50% de redução na conta de energia da residência.",
            "600% de economia energética por efeito multiplicador quântico.",
            "Zero por cento, pois a quantidade de luz emitida por ambas é rigorosamente a mesma."
        ],
        "A",
        "Cálculo da fração de energia economizada: Economia = (P_incandescente - P_LED) / P_incandescente = (60 W - 10 W) / 60 W = 50 / 60 ≈ 0,8333 = 83,3%, ilustrando o salto brutal de eficiência que tornou o LED o padrão global de sustentabilidade na iluminação."
    ),
    (
        "Por que as ferramentas elétricas portáteis acionadas por motores de indução ou de escovas (como furadeiras e esmerilhadeiras) aquecem a sua carcaça metálica durante o uso continuado sob carga pesada?",
        [
            "Porque além do atrito mecânico nos eixos, a alta corrente que circula pelos enrolamentos de cobre dissipa calor por efeito Joule (R·I²) e o campo magnético alternado dissipa calor por histerese e correntes parasitas no núcleo de ferro.",
            "Porque os motores elétricos produzem chamas de fogo internas para empurrar o mandril de perfuração.",
            "Porque a carcaça de alumínio absorve a luz solar através da poeira das obras e ferve os cabos internos.",
            "Porque a corrente elétrica queima o oxigênio do ar dentro do motor gerando vapor de água quente.",
            "Porque o interruptor do gatilho transfere calor do corpo do operador diretamente para o motor."
        ],
        "A",
        "Em motores sob carga pesada, a corrente I aumenta para produzir maior torque contra a resistência mecânica. Como o aquecimento ôhmico nos enrolamentos de cobre varia com o quadrado da corrente (P_perda = R·I²), a dissipação térmica sobe rapidamente, aquecendo o motor e exigindo aletas e ventoinha de refrigeração."
    ),
    (
        "O que ocorre quando se altera a chave seletora de um chuveiro elétrico comum da posição 'Verão' (morna) para a posição 'Inverno' (quente)?",
        [
            "O seletor reduz o comprimento útil do resistor interno, diminuindo a resistência elétrica total e fazendo a corrente e a potência de aquecimento aumentarem (P = U² / R_menor).",
            "O seletor adiciona baterias químicas extras que dobram a voltagem da tomada de 220 V para 440 V.",
            "O seletor fecha a saída de água fazendo o vapor d'água aquecer por compressão hidrostática.",
            "O seletor acende uma vela de parafina interna que queima o plástico da carcaça do chuveiro.",
            "O seletor aumenta a resistência elétrica total para forçar a passagem de mais elétrons livres."
        ],
        "A",
        "Como a d.d.p. da rede é constante (ex: 220 V), a potência térmica varia inversamente com a resistência: P = U² / R. Na posição 'Inverno', o contato conecta-se a uma derivação intermediária que utiliza uma fração mais curta do filamento de nicromo; com R menor, a corrente I e a potência P aumentam, aquecendo a água mais intensamente."
    ),
    (
        "Qual é o princípio físico que permite a um transformador elétrico estático de corrente alternada modificar os valores de tensão e corrente entre seu enrolamento primário e secundário sem que haja peças móveis girando?",
        [
            "O Princípio da Indução Eletromagnética de Faraday acoplado por fluxo magnético mútuo variável em um núcleo de ferro ferromagnético laminado fechado.",
            "A conversão de calor em trabalho mecânico de acordo com o Teorema de Carnot.",
            "A atração eletrostática estática entre cargas positivas e negativas em vácuo puro.",
            "A queima de óleo mineral isolante que movimenta elétrons por convecção térmica ascendente.",
            "A dilatação temporal de Einstein que duplica a voltagem a cada ciclo de sessenta Hertz."
        ],
        "A",
        "A corrente alternada no enrolamento primário cria um fluxo magnético oscilante no núcleo de ferro (Φ(t)). Esse fluxo magnético variável atravessa as espiras do secundário e, pela Lei de Faraday-Lenz (E = -N·dΦ/dt), induz uma força eletromotriz proporcional ao número de espiras: U₁ / U₂ = N₁ / N₂."
    ),
    (
        "Em um veículo elétrico a bateria, qual dispositivo eletrônico de potência é responsável por controlar a velocidade e o torque do motor elétrico trifásico a partir da corrente contínua fornecida pelo banco de baterias de alta voltagem?",
        [
            "O Inversor de Tração (controlador eletrônico com transistores IGBT/SiC).",
            "O Carburador mecânico de sucção de combustível líquido.",
            "O Radiador de cobre com ventoinha acionada por correia dentada.",
            "O Tanque de expansão de água desmineralizada de arrefecimento.",
            "O Escapamento catalítico de redução de gases de monóxido de carbono."
        ],
        "A",
        "O inversor de tração converte a corrente contínua (CC) das baterias em correntes alternadas trifásicas (CA) com frequência e amplitude perfeitamente controladas por modulação por largura de pulso (PWM) através de chaves semicondutoras de alta velocidade (IGBTs ou MOSFETs de carbeto de silício), modulando o torque e a velocidade do motor com altíssima eficiência (>95%)."
    ),
    (
        "Um secador de cabelo de 1.800 W possui um motor elétrico de ventoinha que consome 200 W de potência mecânica/elétrica e um resistor de aquecimento em espiral que consome os 1.600 W restantes. Se o secador for operado durante 30 minutos (0,5 hora), qual é a quantidade de energia elétrica total consumida expressa em quilowatt-hora (kWh)?",
        [
            "0,90 kWh (calculada por E = P × Δt = 1,8 kW × 0,5 h = 0,90 kWh).",
            "900 kWh (calculada multiplicando 1.800 W por 0,5 sem converter para quilowatts).",
            "54 kWh (calculada multiplicando a voltagem da rede pelo tempo em minutos).",
            "0,10 kWh (calculada considerando apenas a potência da ventoinha).",
            "3.600 kWh (calculada dobrando a potência do resistor)."
        ],
        "A",
        "A energia elétrica consumida em kWh é obtida pelo produto da potência em quilowatts (kW) pelo tempo em horas (h): P_total = 1.800 W = 1,8 kW; Δt = 30 min = 0,5 h. Logo: E = P × Δt = 1,8 kW × 0,5 h = 0,90 kWh."
    ),
    (
        "Qual é a função do filamento de semicondutores e do fósforo de conversão de comprimento de onda nas lâmpadas LED 'branco quente' ou 'branco frio' utilizadas em residências?",
        [
            "O chip de LED emite primariamente luz azul pura de alta energia; uma camada de fósforo absorve parte dessa luz azul e a reemite em comprimentos de onda amarelo e vermelho, resultando na síntese aditiva de luz branca agradável ao olho humano.",
            "O fósforo queima lentamente com o ar para emitir fumaça aromática dentro da sala.",
            "O chip de silício esquenta até ficar incandescente a três mil graus Celsius.",
            "A camada de fósforo serve para transformar a luz solar em energia atômica de fusão.",
            "O LED funciona como um espelho retrovisor que reflete a luz das janelas da casa."
        ],
        "A",
        "A forma mais comum de produzir LED branco comercial é acoplar um emissor semicondutor azul de nitreto de gálio e índio (InGaN) a um fósforo de granada de ítrio e alumínio dopado com cério (YAG:Ce). A combinação da luz azul residual não absorvida com a fluorescência amarela emitida pelo fósforo estimula os três tipos de cones da retina humana, gerando a percepção visual de luz branca."
    ),
    (
        "O que caracteriza a conversão eletroquímica reversível que ocorre em uma 'Célula a Combustível' (Fuel Cell) a hidrogênio?",
        [
            "A conversão direta da energia química da reação de oxidação do gás hidrogênio com o oxigênio em energia elétrica contínua e calor, gerando exclusivamente água pura (H₂O) como subproduto de exaustão sem queima térmica direta.",
            "A queima de carvão mineral dentro de uma caldeira a vapor para mover pistões mecânicos.",
            "A fusão nuclear de átomos de urânio enriquecido no escapamento dos automóveis urbanos.",
            "A transformação de energia sonora do trânsito em eletricidade para acender os faróis.",
            "O congelamento do oxigênio atmosférico transformando os gases em óleo lubrificante sintético."
        ],
        "A",
        "Diferente dos motores de combustão interna (que queimam combustível gerando calor para mover pistões com rendimento limitado por Carnot a ~30%), a célula a combustível converte energia livre de Gibbs diretamente em corrente elétrica através de reações eletroquímicas redox no ânodo e cátodo separados por uma membrana condutora de prótons (PEM), alcançando rendimentos de 50% a 60% e emitindo apenas vapor de água potável."
    ),
    (
        "Em um alto-falante de bobina móvel, o que determina o volume (intensidade sonora) e a frequência (agudo versus grave) do som produzido?",
        [
            "A amplitude da corrente elétrica alternada determina a intensidade da vibração mecânica (volume), e a frequência de oscilação da corrente determina o tom acústico (frequência) do som emitido.",
            "O volume depende apenas do peso do ímã de neodímio e a frequência depende do tamanho da caixa de madeira.",
            "O som agudo é produzido por cargas positivas e o som grave exclusivamente por elétrons livres.",
            "O volume é regulado pela temperatura ambiente da sala e a frequência pela voltagem da bateria.",
            "A frequência é fixada em sessenta Hertz pela distribuidora pública e não pode ser modificada por músicas."
        ],
        "A",
        "Pela Força de Lorentz (F = B·I·L), a força sobre a bobina é diretamente proporcional à intensidade instantânea da corrente I; logo, correntes com maiores amplitudes geram maiores excursões do diafragma, comprimindo o ar com mais energia (maior volume/pressão sonora). A taxa temporal com que a corrente inverte seu sentido (frequência em Hz do sinal elétrico) dita a frequência com que o cone vibra, definindo a altura do som (graves de 20 Hz a agudos de 20.000 Hz)."
    ),
    (
        "Qual é o impacto prático do fenômeno de 'histerese magnética' e das 'correntes de Foucault' (correntes parasitas induzidas) no núcleo de ferro de transformadores e motores elétricos?",
        [
            "Eles provocam perdas energéticas contínuas por dissipação de calor indesejado no ferro, exigindo a fabricação do núcleo com lâminas delgadas de aço-silício isoladas entre si por verniz para reduzir a circulação das correntes parasitas.",
            "Eles aumentam a voltagem do secundário do transformador multiplicando a energia elétrica por cem.",
            "Eles congelam o óleo mineral de resfriamento impedindo o funcionamento de qualquer motor elétrico.",
            "Eles transformam o aço do núcleo em carvão vegetal mineral que se desgasta em poucos minutos de uso.",
            "Eles aceleram o motor elétrico até a velocidade do som eliminando qualquer atrito com o ar."
        ],
        "A",
        "A contínua reversão do campo magnético a 60 Hz provoca atrito interno entre os domínios magnéticos no ferro (perda por histerese, proporcional à área do laço B-H). Simultaneamente, a variação do fluxo magnético induz tensões parasitas na massa metálica que geram correntes circulares de turbilhão (correntes de Foucault), que aquecem o núcleo por efeito Joule (perdas no ferro). A laminação do núcleo com chapas finas de aço com silício corta as trajetórias dessas correntes, diminuindo drasticamente essas perdas térmicas."
    ),
    (
        "Em um refrigerador doméstico convencional, qual é a sequência de transformações energéticas envolvida no ciclo de compressão a vapor que mantém o interior da geladeira frio?",
        [
            "Energia elétrica consome potência no motor do compressor → Energia mecânica comprime o fluido refrigerante aquecendo-o → O fluido cede calor para a cozinha na serpentina condensadora traseira → Expansão adiabática resfria o fluido que absorve calor dos alimentos no evaporador interno.",
            "Energia elétrica cria pedras de gelo seco instantâneas que são sopradas por ventiladores nos alimentos.",
            "Energia magnética congela o ar da cozinha transformando as paredes da geladeira em isolantes térmicos.",
            "Energia luminosa da lâmpada interna absorve o calor dos alimentos convertendo o ar em nitrogênio líquido.",
            "O motor da geladeira queima gás natural de botijão para gerar frio de acordo com a Lei de Boyle."
        ],
        "A",
        "O refrigerador é uma máquina térmica reversa que consome trabalho mecânico (gerado pelo motor elétrico acoplado ao compressor) para transferir calor de um reservatório em temperatura mais baixa (interior da geladeira a 4°C) para um reservatório em temperatura mais alta (ar da cozinha a 25°C), operando por mudanças cíclicas de fase (líquido-vapor) de um fluido refrigerante em circuito fechado hermético."
    ),
    (
        "Por que os condutores elétricos de bobinas em equipamentos eletromagnéticos de ressonância magnética hospitalar e aceleradores de partículas de ponta são resfriados com hélio líquido a cerca de 4 Kelvin (-269°C)?",
        [
            "Para que as ligas metálicas especiais atinjam o estado quântico de Supercondutividade, no qual a resistência elétrica cai rigorosamente para zero absoluto (R = 0), permitindo a circulação de correntes elétricas colossais sem nenhuma perda de energia por Efeito Joule.",
            "Para evitar que o magnetismo do aparelho atue sobre os ossos dos pacientes durante os exames médicos.",
            "Para congelar a água do sangue do paciente para que as imagens fiquem mais nítidas e brilhantes.",
            "Para transformar o cobre em um gás transparente que permite aos médicos enxergarem através das máquinas.",
            "Porque os geradores elétricos hospitalares só conseguem produzir eletricidade em temperaturas polares."
        ],
        "A",
        "Abaixo da temperatura crítica de transição (T_c), materiais supercondutores (como ligas de nióbio-titânio, NbTi) entram em um estado onde os elétrons formam pares de Cooper que se deslocam pela rede sem sofrer espalhamento inelástico. A resistência elétrica torna-se rigorosamente nula (R = 0,000 Ω), viabilizando eletroímãs supercondutores com campos magnéticos intensos e estáveis de vários Teslas sem dissipar calor ôhmico e sem consumir potência contínua para manter a corrente circulando."
    ),
    (
        "Em uma furadeira elétrica industrial reversível de velocidade variável, o controle de velocidade do mandril de perfuração é realizado por um circuito eletrônico com potenciômetro no gatilho associado a um componente semicondutor denominado TRIAC. Como esse circuito modula a potência entregue ao motor universal?",
        [
            "Pelo controle de ângulo de disparo da onda senoidal de corrente alternada (controle de fase por corte de onda), variando o valor eficaz da tensão e da corrente aplicada ao motor a cada semiciclo da rede.",
            "Pela adição manual de óleo lubrificante nos rolamentos de ferro para diminuir a rotação por atrito viscoso.",
            "Pelo aquecimento da tomada da parede que desvia elétrons para a tubulação de água sanitária do galpão.",
            "Pela queima progressiva de pequenos fusíveis de vidro embutidos no cabo de força do equipamento.",
            "Pela rotação mecânica do rotor no sentido contrário à gravidade terrestre que freia o giro do mandril."
        ],
        "A",
        "O TRIAC é um tiristor bidirecional para corrente alternada. Ao pressionar o gatilho, o circuito de disparo comuta o TRIAC em diferentes ângulos da senoide de 60 Hz: quanto mais o gatilho é pressionado, menor o ângulo de disparo e maior a fração de cada semiciclo que é conduzida, elevando a tensão eficaz (V_rms) entregue aos enrolamentos do motor e aumentando sua velocidade e torque."
    ),
    (
        "Qual é a diferença fundamental no mecanismo de produção de luz entre uma lâmpada fluorescente compacta e uma lâmpada incandescente halógena?",
        [
            "A lâmpada halógena gera luz por incandescência térmica convencional de filamento metálico com ciclo químico de halogênio regenerativo, enquanto a fluorescente produz luz por descarga elétrica em gás e fotoexcitação luminescente a frio sem necessidade de incandescência sólida.",
            "A halógena funciona por fusão de átomos de hidrogênio e a fluorescente por atrito de pedras de quartzo.",
            "A fluorescente consome dez vezes mais energia elétrica do que a halógena para produzir o mesmo brilho.",
            "A halógena é feita de plástico transparente e a fluorescente de chumbo opaco à prova de radiação.",
            "Não há diferença física, ambas operam por aquecimento de carvão vegetal moído suspenso no ar."
        ],
        "A",
        "A lâmpada halógena baseia-se em radiação térmica de corpo negro (filamento de tungstênio envolto por gás inerte e traços de iodo/bromo que redepositam o tungstênio evaporado de volta ao filamento, operando a temperatura mais alta). A fluorescente é uma lâmpada de descarga luminescente fria, onde a luz visível resulta da conversão óptica da radiação UV emitida pelo mercúrio por fósforo cristalino, sem incandescência de filamento."
    ),
    (
        "Em um chuveiro elétrico moderno dotado de controle eletrônico gradual de temperatura com potenciômetro (sem os tradicionais estágios fixos verão/inverno), como a eletrônica de potência substitui o chaveamento mecânico de resistores?",
        [
            "Um circuito eletrônico baseado em tiristores ou TRIAC modula eletronicamente a potência média entregue à mesma resistência ôhmica por chaveamento rápido da forma de onda de tensão, permitindo ajuste fino e contínuo da temperatura sem queimar a chave mecânica.",
            "O potenciômetro gira uma válvula de cano de PVC que diminui o volume de água que entra na caixa d'água.",
            "O chuveiro eletrônico altera a voltagem da rede pública municipal de 220 V para 12 V de forma remota.",
            "O sistema dispara cargas de pólvora seca para aquecer a água do banho em segundos de acionamento.",
            "A resistência do chuveiro é substituída por lâmpadas LED que iluminam a água até que ela fique quente."
        ],
        "A",
        "O chuveiro eletrônico utiliza um único resistor fixo. Um circuito de controle por ângulo de fase com TRIAC corta fatias das senoides de tensão de acordo com a posição do potenciômetro giratório: variando a potência eficaz média de 0% a 100% de forma suave e contínua, o usuário regula a temperatura milimetricamente sem faíscas de contatos mecânicos e com maior durabilidade e conforto térmico."
    ),
    (
        "Qual é a razão pela qual os alto-falantes e caixas de som profissionais necessitam de dissipadores de calor de alumínio aletados e ventoinhas acopladas na parte traseira de seus módulos de amplificação de potência de áudio?",
        [
            "Porque os amplificadores de áudio lineares e circuitos de potência apresentam rendimento elétrico-acústico limitado, dissipando uma parcela expressiva da potência consumida como calor residual em transistores de saída por efeito Joule.",
            "Porque as ondas sonoras graves esquentam a madeira da caixa acústica até queimar a pintura externa.",
            "Porque a música em alta velocidade atrai calor do ar da sala concentrando a energia dentro do amplificador.",
            "Porque o ímã de neodímio perde todo o seu magnetismo se a temperatura do ar ambiente não estiver acima de cem graus.",
            "Porque os dissipadores servem exclusivamente para sintonizar as frequências de rádio FM comerciais."
        ],
        "A",
        "A conversão de energia elétrica em acústica é energeticamente ineficiente: alto-falantes eletrodinâmicos convertem apenas cerca de 1% a 5% da potência elétrica em energia acústica útil nas ondas de pressão do ar; os outros 95% a 99% viram calor na resistência da bobina e nas junções dos transistores de potência do amplificador (especialmente em amplificadores classe A e AB), exigindo dissipadores robustos para evitar a queima dos componentes por sobreaquecimento térmico."
    ),
    (
        "Como a etiqueta de eficiência energética do Programa Brasileiro de Etiquetagem (PBE/Inmetro) orienta o consumidor na escolha de aparelhos eletrodomésticos com foco nas transformações eficientes de energia?",
        [
            "Classificando os aparelhos em faixas de eficiência energética (de 'A' - mais eficiente, a 'G' - menos eficiente) com base na relação entre o serviço útil entregue e a energia elétrica consumida no ciclo de teste normalizado.",
            "Medindo o valor financeiro das peças de plástico utilizadas na carcaça externa do eletrodoméstico.",
            "Proibindo a comercialização de aparelhos que funcionem em voltagens residenciais de 127 volts.",
            "Calculando o peso em quilogramas de lixo que o aparelho produzirá após dez anos de descarte.",
            "Garantindo que aparelhos com selo 'A' funcionem sem necessidade de conexão com a tomada de eletricidade."
        ],
        "A",
        "As etiquetas PBE do Inmetro fornecem métricas de consumo padronizadas e índices de eficiência (ex: litros refrigerados por kWh consumido em geladeiras, litros de água centrifugados por ciclo em lavadoras, lúmens gerados por Watt em lâmpadas). Aparelhos com classificação 'A' entregam o mesmo serviço útil consumindo substancialmente menos eletricidade (maior rendimento η), reduzindo a conta de luz do consumidor e aliviando a demanda sobre a matriz energética nacional."
    )
]

questoes_dificeis = [
    (
        "Um chuveiro elétrico monofásico opera conectado a uma rede de 220 V em sua posição de potência máxima nominal P = 7.700 W. Uma vazão de água de Q = 5,0 litros por minuto (0,0833 kg/s, com densidade da água ρ = 1,0 kg/L e calor específico sensível c = 4.180 J/(kg·°C)) atravessa a câmara do chuveiro em regime permanente. Desprezando perdas térmicas para o ambiente externo e para a carcaça de plástico (rendimento de transferência térmica para a água de 100%), qual é a elevação de temperatura (Δθ) sofrida pela água entre a entrada e a saída do chuveiro?",
        [
            "A elevação de temperatura é de aproximadamente 22,1 °C (se a água entrar a 20 °C, sairá a agradáveis 42,1 °C).",
            "A elevação de temperatura é de 2,2 °C, sendo imperceptível à pele humana.",
            "A água atinge a temperatura de fusão do ferro evaporando instantaneamente a 1.500 °C.",
            "A elevação é de exatamente 100 °C em qualquer vazão de água nos meses de inverno.",
            "A temperatura da água não varia porque a resistência elétrica apenas purifica as bactérias."
        ],
        "A",
        "Aplicação da conservação de energia e balanço térmico de fluxo contínuo: Potência elétrica transferida P = ΔE / Δt = (m · c · Δθ) / Δt = (ρ · Q_v · c · Δθ). Conversão de vazão para o SI: Q_v = 5,0 L/min = (5,0 × 10⁻³ m³) / (60 s) ≈ 8,333 × 10⁻⁵ m³/s, correspondendo a uma vazão mássica de ṁ = 0,08333 kg/s.",
        "Cálculo analítico do salto térmico: Δθ = P / (ṁ · c) = 7.700 W / (0,08333 kg/s × 4.180 J/(kg·°C)) = 7.700 / 348,33 ≈ 22,1 °C. Isso demonstra com exatidão quantitativa a termodinâmica do chuveiro elétrico: para uma água de torneira a 20 °C, a temperatura final de saída do banho atinge 42,1 °C."
    ),
    (
        "Em um motor elétrico de indução trifásico industrial de 4 polos, 60 Hz, que aciona uma bomba d'água centrífuga, a placa de identificação indica os seguintes parâmetros nominais de trabalho:\nPotência mecânica no eixo: P_eixo = 15 kW (aproximadamente 20 cv);\nTensão de linha: 380 V;\nCorrente nominal de linha: I = 29 A;\nFator de Potência: cos φ = 0,85.\nCom base nos princípios de eletrotécnica de máquinas de corrente alternada e balanço de rendimento, qual é o rendimento elétrico global (η) desse motor em regime nominal?",
        [
            "Aproximadamente 92,4% (a potência elétrica ativa absorvida da rede trifásica é de cerca de 16,23 kW e o rendimento é η = 15 kW / 16,23 kW ≈ 0,924).",
            "Exatamente 50,0% porque metade da energia elétrica perde-se no campo magnético.",
            "Cerca de 125,0% violando a conservação de energia para gerar trabalho perpétuo.",
            "Apenas 15,0% devido às elevadas perdas de calor no enrolamento do estator.",
            "O rendimento de motores trifásicos é sempre igual ao fator de potência (0,85)."
        ],
        "A",
        "Cálculo da potência elétrica ativa trifásica total consumida da rede: P_total = √3 · U_linha · I_linha · cos φ = 1,73205 × 380 V × 29 A × 0,85 = 16.230 W = 16,23 kW.",
        "Determinação do rendimento elétrico da máquina: a potência útil mecânica entregue ao eixo da bomba é P_util = 15 kW. O rendimento é dado pela razão: η = P_util / P_total = 15.000 W / 16.230 W ≈ 0,9242 = 92,4%, enquadrando o equipamento na classe de motores de alto rendimento energético (IE3/Premium)."
    ),
    (
        "Um galpão logístico opera 100 luminárias com lâmpadas a vapor de sódio de alta pressão de P₁ = 250 W cada (mais 25 W de perda no reator eletromagnético, totalizando 275 W por luminária). A empresa decide substituir todo o parque de iluminação por luminárias industriais de tecnologia LED de alto fluxo com potência nominal de P₂ = 90 W cada (incluindo o driver eletrônico de alta eficiência). O galpão funciona 16 horas por dia durante 300 dias no ano. Qual é a economia anual de energia elétrica obtida com o retrofit e qual é a redução percentual no consumo de iluminação?",
        [
            "Economia anual de 88.800 kWh (88,8 MWh/ano) de energia elétrica, correspondendo a uma redução percentual de aproximadamente 67,3% no consumo de eletricidade da iluminação.",
            "Economia anual de 100 kWh com redução percentual de 5% na conta de luz.",
            "Economia anual de 5.000.000 kWh com aumento da voltagem das tomadas do galpão.",
            "A economia é nula porque lâmpadas LED consomem o dobro de energia do vapor de sódio.",
            "Economia de 275 kWh por dia sem alteração na demanda máxima de potência."
        ],
        "A",
        "Cálculo da redução de potência instantânea do parque de iluminação: Potência instalada inicial: P_antiga = 100 × 275 W = 27.500 W = 27,5 kW. Nova potência com tecnologia LED: P_LED = 100 × 90 W = 9.000 W = 9,0 kW. Redução de potência demandada: ΔP = 27,5 kW - 9,0 kW = 18,5 kW.",
        "Cálculo do consumo anual acumulado e da fração economizada: Tempo de operação anual: Δt = 16 h/dia × 300 dias = 4.800 horas/ano. Energia elétrica economizada: ΔE = ΔP × Δt = 18,5 kW × 4.800 h = 88.800 kWh/ano (88,8 MWh/ano). Redução percentual: % = ΔP / P_antiga = 18,5 / 27,5 ≈ 0,6727 = 67,3% de economia direta contínua."
    ),
    (
        "Em um ensaio de calorimetria de precisão para determinar o rendimento eletroacústico de um alto-falante profissional de subgrave, o transdutor é montado no interior de uma câmara anecóica isolada. Injeta-se uma potência elétrica senoidal contínua de P_elétrica = 500 W na bobina móvel durante 10 minutos. O monitoramento térmico por termopares de platina e câmeras infravermelhas registra que a bobina dissipa uma taxa de calor por Efeito Joule de P_térmica = 485 W, sendo o restante da potência irradiado como ondas sonoras de compressão mecânica do ar. Qual é a eficiência eletroacústica real desse alto-falante e o que isso elucida sobre a física dos transdutores acústicos?",
        [
            "A eficiência eletroacústica real é de apenas 3,0% (15 W úteis de som em 500 W elétricos consumidos), comprovando que alto-falantes eletrodinâmicos convencionais operam predominantemente como aquecedores elétricos por efeito Joule, nos quais mais de 97% da energia vira calor parasita.",
            "A eficiência é de 97,0% porque o som é a forma mais pura e concentrada de energia mecânica existente.",
            "O rendimento é de exatamente 100% violando a Segunda Lei da Termodinâmica em salas anecóicas.",
            "A eficiência é nula porque o som não possui energia física nem realiza trabalho mecânico.",
            "O transdutor gerou 500 W de eletricidade sem consumir nenhuma energia da fonte amplificadora."
        ],
        "A",
        "Balanço de conservação de energia no transdutor acústico: P_total = P_acústica + P_térmica ⇒ 500 W = P_acústica + 485 W ⇒ P_acústica útil = 15 W.",
        "Cálculo e interpretação da eficiência eletroacústica: η = P_acústica / P_total = 15 W / 500 W = 0,030 = 3,0%. Isso elucida um dos paradoxos mais fascinantes da engenharia acústica: devido ao péssimo casamento de impedância mecânica entre a massa pesada do cone/bobina e a baixíssima impedância acústica característica do ar (Z_ar = ρ·c ≈ 415 Pa·s/m), transdutores de radiação direta dissipam quase a totalidade da potência como calor ôhmico na bobina móvel."
    ),
    (
        "Um sistema solar fotovoltaico isolado (off-grid) de bombeamento de água utiliza uma bomba submersa acionada por motor elétrico de corrente contínua sem escovas (BLDC). O conjunto de painéis solares entrega uma potência elétrica de P_painel = 1.200 W ao controlador MPPT. O controlador e o motor operam com rendimento combinado de η_motor = 80%. A bomba hidráulica possui rendimento mecânico-hidráulico de η_bomba = 65%. Se o sistema deve elevar água a uma altura manométrica total de H = 40 metros (g = 9,8 m/s² e densidade da água ρ = 1.000 kg/m³), qual é a vazão horária de água bombeada sob essas condições de máxima insolação?",
        [
            "Aproximadamente 5,73 m³ de água por hora (ou cerca de 5.730 litros por hora), calculada pela potência hidráulica líquida útil entregue à coluna de água.",
            "Exatamente 120.000 m³ por hora suprindo a irrigação de todo o vale fértil.",
            "Cerca de 0,01 litros por dia devido às perdas de atrito nas conexões de plástico.",
            "A vazão é nula porque painéis solares não conseguem bombear líquidos em desníveis superiores a 5 metros.",
            "A água bombeada transforma-se em vapor de água destilada que sai pelo topo da tubulação."
        ],
        "A",
        "Cálculo do rendimento global em cascata da cadeia de conversão de energia: η_global = η_motor × η_bomba = 0,80 × 0,65 = 0,52 (52%). Potência hidráulica líquida útil entregue à água: P_hidráulica = P_painel × η_global = 1.200 W × 0,52 = 624 W.",
        "Determinação da vazão volumétrica a partir da energia potencial gravitacional: Potência hidráulica P_hid = ρ · g · Q · H ⇒ 624 W = 1.000 kg/m³ × 9,8 m/s² × Q × 40 m ⇒ 624 = 392.000 · Q ⇒ Q = 624 / 392.000 ≈ 1,5918 × 10⁻³ m³/s. Convertendo para vazão horária (multiplicando por 3.600 s/h): Q_horária = 1,5918 × 10⁻³ × 3.600 ≈ 5,73 m³/h (5.730 L/h)."
    ),
    (
        "Em um veículo elétrico moderno com bateria de 400 V, o trem de força inclui um sistema de tração com motor síncrono de ímãs permanentes e frenagem regenerativa. Durante uma descida de serra com duração de Δt = 5 minutos (300 segundos), a frenagem regenerativa aplica uma força frenante no veículo recuperando uma potência mecânica média de P_mec = 30 kW no eixo do gerador. A eficiência de conversão mecânica-para-elétrica do inversor/gerador é de η₁ = 90% e a eficiência de aceitação de carga eletroquímica da bateria é de η₂ = 95%. Quanta energia elétrica líquida (expressa em kWh e em Megajoules) é efetivamente reintegrada e armazenada no banco de baterias ao final da descida?",
        [
            "Aproximadamente 2,14 kWh (ou cerca de 7,70 MJ de energia útil estocada), demonstrando a eficácia da conservação de energia cinética e potencial gravitacional em frotas veiculares descarbonizadas.",
            "Exatamente 300 kWh de energia elétrica pura acumulada nas baterias de chumbo.",
            "Zero Joules, pois os freios regenerativos dissipam 100% da energia mecânica em calor nas pastilhas.",
            "Mais de 5.000 Megajoules, quantidade suficiente para alimentar a cidade de São Paulo por um mês.",
            "A bateria perde carga na descida devido à dilatação dos elétrons sob gravidade inclinada."
        ],
        "A",
        "Determinação do rendimento global da cadeia de regeneração: η_regen = η₁ × η₂ = 0,90 × 0,95 = 0,855 (85,5%). Potência líquida de carregamento contínuo da bateria: P_bateria = P_mec × η_regen = 30 kW × 0,855 = 25,65 kW.",
        "Cálculo da energia acumulada no intervalo temporal: Tempo de frenagem: Δt = 5 min = 5/60 h = 1/12 h (ou 300 s). Energia elétrica estocada em kWh: E = P_bateria × Δt = 25,65 kW × (1/12 h) ≈ 2,1375 kWh ≈ 2,14 kWh. Convertendo para Megajoules (1 kWh = 3,6 MJ): E = 2,1375 × 3,6 ≈ 7,695 MJ ≈ 7,70 MJ, confirmando que a regeneração devolve energia preciosa à bateria que em veículos a combustão seria integralmente dissipada em atrito e calor nas pastilhas de freio."
    ),
    (
        "Um forno elétrico de indução magnética sem contato utilizado em metalurgia avançada funde uma barra de titânio metálico posicionada no centro de uma bobina de cobre resfriada a água. A bobina é percorrida por uma corrente de alta frequência (f = 100 kHz). Por qual mecanismo físico e termodinâmico o titânio atinge a fusão a 1.668 °C sem que haja qualquer chama de fogo ou contato físico direto entre a bobina e o metal?",
        [
            "O campo magnético de alta frequência gerado pela bobina penetra no bloco de titânio e induz intensas correntes parasitas de Foucault em sua camada superficial (Efeito Pelicular/Skin Effect); essas correntes circulam contra a resistência interna do metal, dissipando monumental calor por Efeito Joule concentrado até fundir o titânio.",
            "A bobina emite raios laser ultravioleta invisíveis que perfuram os átomos de titânio por fusão nuclear.",
            "O titânio queima na presença de oxigênio gasoso alimentado por tubulações de ar comprimido externas.",
            "A gravidade da Terra é concentrada no centro da bobina criando um buraco negro em miniatura que atinge calor cósmico.",
            "O campo magnético atrai partículas de carvão mineral presentes no ar ambiente que entram em combustão espontânea."
        ],
        "A",
        "Fundamentação eletromagnética da indução eletrotérmica (Leis de Faraday-Lenz e Maxwell-Ampère): a corrente de radiofrequência na bobina indutora gera um campo magnético B(t) oscilante de altíssima taxa temporal (dB/dt). Pela Lei de Faraday, esse campo variável induz intensos campos elétricos rotacionais no metal condutor.",
        "Concentração térmica por efeito pelicular (Skin Effect) e dissipação por Joule: como a frequência é elevada (100 kHz), as correntes de Foucault induzidas confinam-se em uma espessura delgada superficial (profundidade de penetração δ = √(ρ / (π·f·μ))). A altíssima densidade de corrente nessa casca dissipa potências de centenas de quilowatts por Efeito Joule volumétrico (q = J²·ρ), elevando a temperatura acima do ponto de fusão do titânio (1.668 °C) com extrema pureza e ausência de contaminação por gases ou cadinhos."
    ),
    (
        "Em um sistema de cogeração por turbina a vapor acoplada a gerador elétrico, vapor superaquecido a 400 °C e 40 bar entra na turbina com entalpia específica de h₁ = 3.214 kJ/kg e sai no escape despressurizado a 1,5 bar com entalpia de h₂ = 2.680 kJ/kg. A vazão mássica de vapor é de ṁ = 10 kg/s. O gerador elétrico acoplado ao eixo da turbina possui rendimento eletromecânico de η = 94%. Qual é a potência elétrica líquida gerada e injetada no sistema industrial por esse turbogerador?",
        [
            "Aproximadamente 5.019 kW (cerca de 5,02 MW de potência elétrica gerada continuamente a partir da entalpia do vapor de processo).",
            "Exatamente 500 W, correspondente à energia de uma lâmpada halógena de estúdio.",
            "Cerca de 100.000 MW, superando a capacidade de três usinas de Itaipu juntas.",
            "Zero kW porque o vapor de água não possui energia mecânica ou termodinâmica.",
            "A potência gerada varia apenas de acordo com a pressão atmosférica lunar."
        ],
        "A",
        "Aplicação da Primeira Lei da Termodinâmica para volumes de controle em regime permanente (turbina adiabática de fluxo contínuo): Potência mecânica no eixo da turbina: P_mec = ṁ · (h₁ - h₂) = 10 kg/s × (3.214 kJ/kg - 2.680 kJ/kg) = 10 × 534 kJ/s = 5.340 kW (5,34 MW).",
        "Determinação da potência elétrica líquida no gerador: P_elétrica = P_mec × η = 5.340 kW × 0,94 = 5.019,6 kW ≈ 5,02 MW, demonstrando o monumental aproveitamento energético da cogeração que extrai megawatt-horas de eletricidade a partir da expansão de vapor antes de seu uso térmico final nas serpentinas industriais."
    ),
    (
        "Considere a 'Peltier Cell' (módulo termoelétrico de efeito Seebeck-Peltier), um dispositivo semicondutor de estado sólido formado por pares de pastilhas de telureto de bismuto (Bi₂Te₃) do tipo p e n ligadas eletricamente em série e termicamente em paralelo. Ao aplicar uma corrente contínua nos terminais do módulo, uma das faces esfria intensamente enquanto a face oposta aquece. Qual é o fundamento termodinâmico e quântico do Efeito Peltier?",
        [
            "O fluxo de corrente contínua transporta portadores de carga (elétrons e lacunas) através de junções entre materiais com diferentes coeficientes de Seebeck; ao cruzarem a junção, os portadores absorvem energia térmica da rede cristalina em uma das faces (resfriando-a) e liberam essa energia térmica na face oposta ao retornarem a estados de menor energia potencial.",
            "O módulo de Peltier queima pequenas quantidades de gás metano comprimido em suas pastilhas cerâmicas.",
            "A corrente elétrica empurra os átomos de cobre para fora da placa resfriando o ar por vácuo absoluto.",
            "O efeito decorre exclusivamente do atrito mecânico das pastilhas de silício que giram em alta velocidade.",
            "O dispositivo cria gelo seco a partir da luz solar noturna sem consumir qualquer eletricidade da fonte."
        ],
        "A",
        "Fundamentação microscópica do Efeito Peltier: quando uma corrente elétrica atravessa a junção de dois condutores/semicondutores distintos com diferentes energias médias de Fermi e coeficientes termoelétricos (Π = S·T), os portadores de carga precisam variar sua energia média de transporte.",
        "Mecanismo de transferência de calor de estado sólido: em uma das junções, os portadores absorvem calor vibracional (fônons) da rede para vencer a barreira de energia, provocando resfriamento localizado (bomba térmica de estado sólido sem partes móveis nem fluidos refrigerantes); na junção oposta, os elétrons/lacunas decaem liberando calor de recombinação somado ao aquecimento ôhmico Joule (Q_liberado = Π·I + R·I²)."
    ),
    (
        "Analise criticamente as duas asserções a seguir e a relação proposta entre elas:\nI. A substituição em larga escala de lâmpadas incandescentes por lâmpadas LED e de motores convencionais por motores de alta eficiência com inversores de frequência constitui uma das estratégias mais eficazes de mitigação climática e segurança energética.\nPORQUE\nII. Em sistemas eletroenergéticos, aumentar a eficiência de transformação nos receptores finais (menor consumo de energia para o mesmo serviço útil entregue) reduz diretamente a necessidade de acionamento de usinas termelétricas de combustíveis fósseis poluentes e caras para suprir a ponta de carga da rede.\nA respeito dessas asserções, assinale a alternativa correta:",
        [
            "As asserções I e II são proposições verdadeiras, e a II é uma justificativa correta da I.",
            "A asserção I é uma proposição verdadeira, e a II é uma proposição falsa.",
            "A asserção I é uma proposição falsa, e a II é uma proposição verdadeira.",
            "As asserções I e II são proposições falsas sem fundamentação na engenharia energética.",
            "As asserções I e II são proposições verdadeiras, mas a II não é uma justificativa correta da I."
        ],
        "A",
        "Compreensão do conceito de 'Eficiência Energética como o Primeiro Combustível' (Energy Efficiency First principle da Agência Internacional de Energia - IEA): a forma mais limpa, rápida e econômica de energia é aquela que não precisa ser gerada, transmitida nem consumida.",
        "Validação da justificativa causal: como os sistemas elétricos despacham usinas térmicas fósseis (gás, óleo, carvão) na margem para atender aos aumentos de demanda e aos horários de pico, cada megawatt-hora poupado por eficiência nos receptores reduz imediatamente a queima de combustíveis fósseis na margem de despacho do operador, tornando a asserção II a justificativa teórica e econômica exata da asserção I."
    ),
    (
        "Um aspirador de pó industrial é acionado por um 'Motor Universal' (motor série monofásico com escovas e comutador) que consome P_eletrica = 1.400 W em 220 V. O motor gira a estonteantes 24.000 rpm, acionando uma turbina centrífuga que gera potência pneumática de sucção (AirWatts) de P_util = 420 W. Qual é o rendimento aerodinâmico-elétrico global do aspirador e onde se dissipa a potência restante de 980 W?",
        [
            "O rendimento é de 30% (420 W / 1.400 W), e os 980 W restantes dissipam-se em calor por atrito das escovas de carvão no comutador, perdas Joule nos enrolamentos e turbulência viscosa do ar no interior do duto.",
            "O rendimento é de 98% e a potência perdida é de apenas 20 W.",
            "O rendimento é de 100% porque aspiradores modernos utilizam filtros HEPA sem atrito.",
            "A potência dissipada transforma-se em gravidade que cola o bocal do aspirador no tapete.",
            "O motor consome energia para criar vácuo atômico permanente que resfria a poeira."
        ],
        "A",
        "Cálculo do rendimento eletropneumático: η = P_util / P_total = 420 W / 1.400 W = 0,30 = 30%.",
        "Análise dos mecanismos dissipativos em motores de altíssima rotação: a fricção mecânica das escovas de carvão no comutador, as perdas ôhmicas no cobre (I²·R), as perdas magnéticas no ferro e o arrasto turbulento do fluxo de ar na turbina e no filtro dissipam 980 W como calor sensível e ruído acústico."
    ),
    (
        "Em iluminação pública viária, lâmpadas de vapor de sódio de alta pressão produzem luz predominantemente monocromática amarelada com eficácia de 100 lm/W e péssimo Índice de Reprodução de Cor (IRC ≈ 25). Luminárias LED modernas atingem eficácia superior a 150 lm/W com IRC > 70. Qual vantagem fotométrica e fisiológica da tecnologia LED melhora a segurança no tráfego noturno além da economia de kWh?",
        [
            "O maior IRC e o espectro contínuo do LED permitem aos motoristas e pedestres distinguir com precisão as cores reais de placas de trânsito, veículos e obstáculos, melhorando o tempo de reação visual no tráfego noturno sob iluminação mesópica.",
            "O LED cega temporariamente os motoristas impedindo que eles ultrapassem a velocidade máxima permitida.",
            "A luz amarela do vapor de sódio atrai pássaros noturnos que colidem contra os para-brisas dos carros.",
            "As luminárias LED aquecem o asfalto das avenidas impedindo o congelamento da pista em capitais tropicais.",
            "O vapor de sódio absorve o som dos motores de automóveis impedindo pedestres de ouvirem buzinas."
        ],
        "A",
        "Compreensão do conceito de Índice de Reprodução de Cor (IRC) e visão mesópica: a visão humana noturna opera na faixa mesópica (conduzida por cones e bastonetes da retina).",
        "Superioridade fotométrica do LED: lâmpadas de sódio emitem quase exclusivamente no dupleto D (589 nm), distorcendo todas as cores do ambiente; o LED fornece distribuição espectral equilibrada, permitindo a identificação fidedigna de contrastes e cores com 50% menos potência elétrica consumida."
    ),
    (
        "Em um forno de micro-ondas doméstico, uma fonte de rádio de alta potência (o magnétron) consome 1.200 W elétricos da tomada e emite 800 W de radiação eletromagnética na frequência de 2,45 GHz. Como essa radiação aquece a comida de forma volumétrica e por que esse mecanismo difere radicalmente do aquecimento por Efeito Joule de um forno elétrico resistivo?",
        [
            "A onda eletromagnética de 2,45 GHz penetra nos alimentos e força a rotação oscilatória contínua de moléculas polares de água (aquecimento dielétrico por fricção molecular intermolecular), gerando calor diretamente no interior da comida sem depender de condução térmica lenta da superfície.",
            "O magnétron sopra ar fervente a mil graus através de pequenos canos de chumbo furados.",
            "A radiação de micro-ondas queima o prato de vidro que transfere calor para o alimento por contato.",
            "O forno elétrico quebra os núcleos dos átomos de carbono dos alimentos por fissão nuclear atômica.",
            "As micro-ondas são partículas de carvão ativado que entram em combustão espontânea em contato com o ar."
        ],
        "A",
        "Física do aquecimento dielétrico por micro-ondas: a molécula de água (H₂O) possui momento de dipolo elétrico permanente assimétrico. Sob o campo elétrico alternado de 2,45 bilhões de ciclos por segundo (2,45 GHz), as moléculas de água tentam se alinhar continuamente com o vetor de campo elétrico oscilante.",
        "Diferenciação com fornos resistivos convencionais: a fricção molecular e o atraso de fase na rotação dissipam energia na forma de calor volumétrico no seio do alimento; fornos elétricos comuns utilizam resistências de nicromo que emitem calor radiante e convecção na casca externa, dependendo da lenta difusão térmica condutiva para o centro."
    ),
    (
        "Na soldagem a arco elétrico (processo SMAW com eletrodo revestido), uma fonte de corrente contínua estabelece uma corrente de I = 150 A sob uma tensão de arco de U = 24 V entre o eletrodo metálico e a chapa de aço a ser unida. Qual é a potência elétrica dissipada no arco e qual é a temperatura atingida pela coluna de plasma formada pelo ar ionizado?",
        [
            "A potência dissipada no arco voltaico é de 3.600 W (3,6 kW) e o plasma ionizado atinge temperaturas extremas entre 5.000 °C e 6.000 °C, suficientes para fundir instantaneamente o aço e o eletrodo.",
            "A potência é de 24 W e a temperatura atinge apenas 100 °C como água fervente.",
            "A potência é de 360.000 W e a temperatura atinge o zero absoluto congelando o metal.",
            "O arco elétrico não gera calor, funcionando puramente por colagem eletrostática magnética fria.",
            "A potência é nula porque a corrente elétrica desaparece ao atravessar o ar livre."
        ],
        "A",
        "Cálculo da potência térmica do arco voltaico pela Lei de Joule instantânea: P = U · I = 24 V × 150 A = 3.600 W (3,6 kW).",
        "Física do arco de plasma: a quebra dielétrica do ar associada à emissão termoiônica de elétrons cria uma coluna de plasma condutor de altíssima densidade energética com temperaturas que superam 5.000 °C a 6.000 °C (superando a temperatura da superfície do Sol), fundindo as bordas das peças de aço (ponto de fusão do ferro ~1.538 °C) e a ponta do eletrodo de deposição em frações de segundo."
    ),
    (
        "Em trens de levitação magnética de alta velocidade do tipo Maglev (como o Maglev de Xangai que opera a 430 km/h), qual é o papel dos motores lineares síncronos instalados ao longo da linha trilhada?",
        [
            "Os eletroímãs da via e do trem atuam como o estator e o rotor de um motor elétrico convencional 'desenrolado' em linha reta, onde a onda móvel de campo magnético atrai e repele o trem para frente, gerando propulsão e frenagem sem atrito de rodas.",
            "Os motores lineares servem apenas para girar hélices gigantes instaladas no teto dos vagões de passageiros.",
            "O sistema queima óleo diesel dentro dos trilhos de concreto para aquecer o asfalto por onde o trem corre.",
            "A via magnética puxa o trem utilizando a gravidade da Lua quando ela se alinha com o equador.",
            "Os motores utilizam ar comprimido frio para empurrar o trem como um projétil pneumático de canhão."
        ],
        "A",
        "Conceito de motor linear síncrono (LSM): ao esticar imaginariamente o estator cilíndrico de um motor síncrono ao longo dos trilhos de concreto e posicionar os ímãs no chassi do veículo (rotor), a alimentação com corrente alternada trifásica de frequência variável gera uma onda magnética que viaja linearmente pela via.",
        "Eliminação total do atrito mecânico de rolamento: o trem é puxado pela onda magnética em sincronismo absoluto; combinando levitação magnética (EMS ou EDS) com propulsão linear, elimina-se o atrito roda-trilho, permitindo altíssimas velocidades com baixo ruído, menor desgaste mecânico e rendimento energético superior ao de trens convencionais."
    ),
    (
        "Por que as grandes linhas de transmissão que transportam a eletricidade de usinas distantes (como Itaipu ou Belo Monte) para os centros de consumo operam em tensões elevadíssimas de 500 kV a 800 kV em vez dos 127 V ou 220 V residenciais?",
        [
            "Para uma mesma potência elétrica transmitida (P = U · I), elevar a tensão por um fator de milhares reduz a corrente na mesma proporção, diminuindo as perdas térmicas por Efeito Joule nos cabos em uma proporção quadrática (perdas variam com I²).",
            "Porque cabos de 127 V atraem tempestades de raios cósmicos que rasgam a fiação metálica.",
            "Porque os elétrons só conseguem viajar a distâncias superiores a dez quilômetros se a tensão for de 500 kV.",
            "Porque a alta voltagem congela a fiação de cobre impedindo que os pássaros pousem sobre os fios.",
            "Porque em tensões baixas a eletricidade se transforma em gás hidrogênio e escapa para a estratosfera."
        ],
        "A",
        "Demonstração matemática das perdas por transmissão: a potência transmitida é P = U·I (logo I = P/U). A perda por Efeito Joule na linha de resistência R é: P_perda = R·I² = R·(P / U)² = R·P² / U².",
        "Conclusão de engenharia elétrica: a potência perdida é inversamente proporcional ao quadrado da tensão de transmissão (P_perda ∝ 1/U²). Ao elevar a tensão de 220 V para 500.000 V (um aumento de ~2.270 vezes), a corrente I cai 2.270 vezes e as perdas ôhmicas de calor nos cabos de transmissão são reduzidas por um fator monumental de mais de 5.000.000 de vezes, viabilizando o transporte de gigawatts por milhares de quilômetros com perdas inferiores a 3% a 5%."
    ),
    (
        "No processo industrial de galvanoplastia (eletrodeposição de cromo ou níquel em peças metálicas), uma corrente contínua de I = 20 A atravessa uma cuba eletrolítica contendo uma solução aquosa de sulfato de níquel (NiSO₄, onde o íon é Ni²⁺ com massa molar M = 58,7 g/mol) durante um tempo de t = 965 segundos. Sabendo que a Constante de Faraday é F = 96.500 C/mol de elétrons, qual é a massa de níquel metálico depositada sobre a peça conectada ao cátodo de acordo com a Primeira e Segunda Leis de Faraday?",
        [
            "5,87 gramas de níquel metálico puro depositado.",
            "58,7 quilogramas de metal sólido.",
            "0,0587 miligramas de pó inerte.",
            "1.200 gramas de sais de enxofre.",
            "A massa depositada é nula porque a eletrólise consome apenas água destilada."
        ],
        "A",
        "Cálculo da carga elétrica total que atravessou a célula eletrolítica: Q = I · t = 20 A × 965 s = 19.300 Coulombs.",
        "Aplicação quantitativa das Leis da Eletrólise de Faraday: a reação catódica de redução é Ni²⁺ + 2 e⁻ → Ni⁰ (requer 2 mols de elétrons por mol de níquel reduzido: z = 2). A massa depositada é: m = (M · Q) / (z · F) = (58,7 g/mol × 19.300 C) / (2 × 96.500 C/mol) = (58,7 × 19.300) / 193.000 = 58,7 / 10 = 5,87 gramas."
    ),
    (
        "Uma bomba de calor residencial moderna (como um aparelho de ar-condicionado tipo inverter operando no ciclo reverso de aquecimento no inverno) consome P_eletrica = 1.000 W da tomada e entrega uma potência térmica de aquecimento de P_quente = 3.500 W para o interior do ambiente residencial. Qual é o Coeficiente de Performance (COP) dessa bomba de calor e por que esse valor aparentemente 'maior que 100%' NÃO viola a Primeira Lei da Termodinâmica?",
        [
            "O COP é de 3,5 (350%); isso não viola a conservação de energia porque o aparelho não cria energia do nada, mas consome 1.000 W de trabalho elétrico para 'bombear' 2.500 W de calor gratuito retirado do ar externo frio para o interior aquecido da casa (Q_quente = W_elétrico + Q_frio).",
            "O COP é de 100% e o aparelho fabrica energia mágica violando todas as leis da física clássica.",
            "O valor de 3,5 significa que a casa queima gás fóssil escondido nas paredes para gerar calor.",
            "O aparelho opera com rendimento de 35% e dissipa o restante em ondas de rádio moduladas.",
            "A bomba de calor só funciona quando a temperatura externa for superior a duzentos graus Celsius."
        ],
        "A",
        "Definição termodinâmica do Coeficiente de Performance (COP) para ciclos de aquecimento térmico: COP = Q_quente / W_eletrico = 3.500 W / 1.000 W = 3,5.",
        "Compreensão do balanço de energia da Primeira Lei da Termodinâmica: bombas de calor não são aquecedores resistivos (onde calor gerado = eletricidade consumida, COP max = 1,0). Elas operam como refrigeradores invertidos: o compressor gasta 1.000 W elétricos para comprimir o fluido refrigerante que absorve 2.500 W de calor do ar externo frio (Q_frio = 2.500 W) e transfere a soma total (3.500 W = 2.500 W + 1.000 W) para o interior da sala, entregando 3,5 vezes mais calor útil por Joule elétrico pago na conta de luz."
    ),
    (
        "Sondas espaciais de exploração profunda que viajam para os confins do Sistema Solar (como a Voyager 1 e 2, New Horizons em Plutão e o rover Curiosity em Marte), onde a luz solar é fraca demais para alimentar painéis fotovoltaicos, utilizam Geradores Termoelétricos de Radioisótopos (RTGs). Como esses geradores convertem calor em eletricidade e qual efeito físico de estado sólido governa essa transformação?",
        [
            "O decaimento radioativo espontâneo de pastilhas de Plutônio-238 libera calor contínuo por emissão alfa; esse calor estabelece um gradiente de temperatura extremo através de pares de semicondutores termoelétricos que convertem diretamente o calor em eletricidade contínua pelo Efeito Seebeck.",
            "O plutônio gira pequenas turbinas a vapor de água doce dentro de tanques de ferro fundido herméticos.",
            "As sondas espaciais utilizam cabos de extensão de borracha ligados diretamente a tomadas na Terra.",
            "O reator queima gasolina pura no vácuo espacial para movimentar pistões mecânicos automotivos.",
            "A eletricidade é extraída do atrito das asas da sonda contra as nuvens de poeira cósmica interestelar."
        ],
        "A",
        "Física do Efeito Seebeck (geração termoelétrica direta): o calor liberado pelo decaimento radiogênico do ²³⁸Pu (meia-vida de 87,7 anos) mantém a extremidade quente dos termopares semicondutores a cerca de 500 °C a 600 °C, enquanto a extremidade fria dissipa calor para o espaço sideral a -270 °C (3 K) via aletas radiadoras.",
        "Geração de d.d.p. contínua sem peças móveis: a diferença de temperatura (ΔT) induz uma difusão térmica de portadores de carga (elétrons e lacunas) da ponta quente para a ponta fria, estabelecendo uma tensão de Seebeck proporcional (V = S·ΔT). Como o RTG não possui nenhuma peça móvel ou líquido circulante, ele opera com confiabilidade quase perfeita por mais de 45 a 50 anos ininterruptos no vácuo espacial profundo."
    ),
    (
        "Em motores de indução trifásicos industriais, a curva de rendimento em função da carga mecânica revela que o rendimento (η) é muito baixo quando o motor opera em vazio ou com carga muito leve (<25% da potência nominal), atinge um pico ótimo de eficiência quando opera entre 75% e 90% da carga nominal, e cai suavemente em sobrecarga (>110%). Qual análise das perdas fixas versus perdas variáveis governa essa curva de rendimento?",
        [
            "As perdas no ferro por histerese e correntes de Foucault e o atrito mecânico são praticamente constantes (perdas fixas), pesando desproporcionalmente sob baixas cargas; já as perdas ôhmicas no cobre crescem com o quadrado da corrente de carga (perdas variáveis I²·R), de modo que o rendimento é maximizado exatamente quando as perdas variáveis igualam as perdas fixas.",
            "O motor atinge rendimento máximo quando a carga é nula porque o atrito com o ar é cancelado.",
            "As perdas no cobre diminuem quando o motor opera com peso excessivo no eixo central de rotação.",
            "O rendimento independe da carga e é rigorosamente idêntico em qualquer condição de torque.",
            "Os motores trifásicos quebram instantaneamente se forem operados com cargas superiores a 10% da potência."
        ],
        "A",
        "Decomposição analítica das perdas em máquinas elétricas: Perdas totais P_perda = P_fixas + P_variaveis. As perdas no núcleo de ferro (histerese e Foucault) e atrito/ventilação dependem da tensão e frequência e permanecem praticamente constantes em qualquer regime de carga.",
        "Condição matemática de máximo rendimento: as perdas no cobre dependem da corrente de carga (P_Cu = R_eq · I² ∝ Carga²). O rendimento η = P_util / (P_util + P_fixas + k·Carga²) atinge seu valor máximo teórico exatamente no ponto de casamento de perdas onde P_fixas = P_variaveis (tipicamente entre 75% e 85% da potência nominal de projeto), evidenciando o perigo econômico e energético do superdimensionamento de motores que operam subutilizados na indústria."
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

    caminho_final = "content/fundamental-2/8-ano/ciencias/cap-03-transformacoes-energia-eletrica/ebooks/ef08ci03-exercicios.md"
    arquivo_temporario = "temp_draft.md"

    linhas = []
    linhas.append("---")
    linhas.append('série: "8º Ano"')
    linhas.append('disciplina: "Ciências"')
    linhas.append('unidade_temática: "Matéria e energia"')
    linhas.append('objeto_de_conhecimento: "Transformações de energia elétrica"')
    linhas.append("habilidades:")
    linhas.append('  - "EF08CI03"')
    linhas.append('ebook_fonte: "content/fundamental-2/8-ano/ciencias/cap-03-transformacoes-energia-eletrica/ebooks/ef08ci03.md"')
    linhas.append("total_exercicios: 60")
    linhas.append('distribuicao: "20 básicos, 20 intermediários, 20 difíceis"')
    linhas.append('nivel_dificuldade: "Gradual (Básico ao Difícil)"')
    linhas.append('tempo_estimado_resolucao: "120 minutos"')
    linhas.append('status_de_revisao: "Homologado"')
    linhas.append("palavras_chave:")
    linhas.append('  - "transformações de energia"')
    linhas.append('  - "efeito Joule"')
    linhas.append('  - "motores elétricos"')
    linhas.append('  - "iluminação e som"')
    linhas.append('  - "rendimento elétrico"')
    linhas.append('fonte_bibliografica: "Base Nacional Comum Curricular (MEC, 2018); NBR 5410: Instalações elétricas de baixa tensão (ABNT, 2004); Fundamentos de Física (Halliday et al., 2016); Física Conceitual (Hewitt, 2015); Física para Cientistas e Engenheiros (Tipler & Mosca, 2019)."')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios: Transformações de Energia Elétrica (EF08CI03)\n")

    # Seção 1: Básicas
    linhas.append("## Nível Básico (Questões 01 a 20)\n")
    for i, (enunciado, alts, gab, resolucao) in enumerate(q_basicas, start=1):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF08CI03 | dificuldade: basico | objeto: Transformações de energia elétrica -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for letra, alt in zip(letras, alts):
            linhas.append(f"- ({letra}) {alt}")
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}). {resolucao}\n")

    # Seção 2: Intermediárias
    linhas.append("## Nível Intermediário (Questões 21 a 40)\n")
    for i, (enunciado, alts, gab, resolucao) in enumerate(q_intermediarias, start=21):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF08CI03 | dificuldade: intermediario | objeto: Transformações de energia elétrica -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for letra, alt in zip(letras, alts):
            linhas.append(f"- ({letra}) {alt}")
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}). {resolucao}\n")

    # Seção 3: Difíceis
    linhas.append("## Nível Difícil (Questões 41 a 60)\n")
    for i, (enunciado, alts, gab, etapa1, etapa2) in enumerate(q_dificeis, start=41):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF08CI03 | dificuldade: dificil | objeto: Transformações de energia elétrica -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for letra, alt in zip(letras, alts):
            linhas.append(f"- ({letra}) {alt}")
        
        etapa1_fmt = re.sub(r'^\*{0,2}Etapa 1:?\*{0,2}\s*', '', etapa1).strip()
        etapa2_fmt = re.sub(r'^\*{0,2}Etapa 2:?\*{0,2}\s*', '', etapa2).strip()
        
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}).\n>\n> - **Etapa 1:** {etapa1_fmt}\n>\n> - **Etapa 2:** {etapa2_fmt}\n")

    linhas.append("## Referências\n")
    linhas.append("- ABNT. NBR 5410: Instalações elétricas de baixa tensão. Rio de Janeiro: ABNT, 2004.")
    linhas.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018.")
    linhas.append("- HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. Fundamentos de Física: Eletromagnetismo. 10. ed. Rio de Janeiro: LTC, 2016. v. 3.")
    linhas.append("- HEWITT, Paul G. Física Conceitual. 12. ed. Porto Alegre: Bookman, 2015.")
    linhas.append("- TIPLER, Paul A.; MOSCA, Gene. Física para Cientistas e Engenheiros: Eletricidade e Magnetismo, Luz. 6. ed. Rio de Janeiro: LTC, 2019. v. 2.\n")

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

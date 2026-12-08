# -*- coding: utf-8 -*-
"""
Script gerador da lista de exercícios de Ciências - 8º Ano - Capítulo 02
Habilidade: EF08CI02
Objeto: Circuitos elétricos
Destino: content/fundamental-2/8-ano/ciencias/cap-02-circuitos-eletricos/ebooks/ef08ci02-exercicios.md
"""

import os
import subprocess
import re
import random

questoes_basicas = [
    (
        "Como a física define formalmente o fenômeno denominado 'corrente elétrica' em um fio condutor metálico?",
        [
            "O fluxo líquido ordenado de cargas elétricas livres impulsionadas por uma diferença de potencial elétrico.",
            "O acúmulo estático permanente de prótons imóveis no interior de uma barra isolante de borracha.",
            "A velocidade de rotação do núcleo de ferro fundido no centro geológico do planeta Terra.",
            "A temperatura máxima atingida pelas lâmpadas de filamento após dez horas consecutivas acesas.",
            "O campo magnético de atração pura gerado exclusivamente por pedras naturais de magnetita mineral."
        ],
        "A",
        "Corrente elétrica é a taxa temporal de transferência ordenada de portadores de carga (elétrons livres em condutores metálicos) sob a ação de um campo elétrico interno: I = ΔQ/Δt."
    ),
    (
        "Qual é a unidade padrão do Sistema Internacional de Unidades (SI) adotada para quantificar a intensidade da corrente elétrica?",
        [
            "O Ampère (A), equivalente a um Coulomb por segundo (1 C/s).",
            "O Volt por centímetro cúbico (V/cm³).",
            "O Quilowatt-hora por mês (kWh/mês).",
            "O Newton por metro quadrado (N/m²).",
            "O Ohm por metro linear (Ω/m)."
        ],
        "A",
        "No SI, a corrente elétrica é medida em Ampères (A). Uma corrente de 1 A corresponde à passagem de 1 Coulomb de carga elétrica por segundo através da seção transversal do condutor."
    ),
    (
        "Em relação ao sentido do movimento de cargas em condutores sólidos metálicos, qual é a distinção entre sentido real e sentido convencional da corrente?",
        [
            "O sentido real é o deslocamento dos elétrons livres do polo negativo para o polo positivo, enquanto o sentido convencional adota o fluxo hipotético do polo positivo para o polo negativo.",
            "O sentido real é horário e o sentido convencional é anti-horário em todas as tomadas residenciais.",
            "O sentido convencional é válido apenas em baterias de automóveis e o sentido real nas usinas nucleares.",
            "Não existe diferença, pois prótons e elétrons movem-se sempre na mesma direção e sentido nos fios de cobre.",
            "O sentido real foi abolido pela engenharia elétrica moderna por não possuir comprovação em laboratório."
        ],
        "A",
        "Fisicamente, elétrons livres (cargas negativas) são repelidos pelo polo negativo e atraídos pelo polo positivo (sentido real). Historicamente, convencionou-se adotar o fluxo do polo positivo para o polo negativo (sentido convencional), padrão mantido em todas as equações de circuitos."
    ),
    (
        "Como se conceitua fisicamente a grandeza 'tensão elétrica' (diferença de potencial elétrico ou d.d.p.) entre dois pontos de um circuito?",
        [
            "A energia potencial elétrica ou trabalho realizado por unidade de carga para deslocar portadores entre esses dois pontos.",
            "O peso mecânico dos fios de cobre suportado pelos postes de iluminação pública urbana.",
            "O número absoluto de nêutrons aprisionados no núcleo dos átomos que compõem o gerador elétrico.",
            "A velocidade linear das ondas sonoras emitidas pelo zumbido dos transformadores elétricos.",
            "A espessura da camada de plástico isolante que encapa os cabos flexíveis das tomadas."
        ],
        "A",
        "Tensão elétrica (expressa em Volts, V) mensura a energia fornecida por unidade de carga (1 V = 1 J/C) para impulsionar o fluxo de elétrons livres no circuito condutor fechado."
    ),
    (
        "O que caracteriza os materiais classificados como 'condutores elétricos' e como sua estrutura atômica viabiliza a corrente elétrica?",
        [
            "Possuem uma grande abundância de elétrons de valência deslocalizados e fracamente ligados (mar de elétrons livres), que se movem com facilidade sob a ação de um campo elétrico.",
            "Apresentam átomos desprovidos de elétrons e prótons, permitindo o fluxo livre de ondas sonoras no vácuo.",
            "São substâncias puramente gasosas que entram em combustão espontânea em contato com campos magnéticos.",
            "Contêm elétrons fortemente presos em ligações covalentes rígidas que impedem qualquer mobilidade de carga.",
            "São compostos minerais radioativos que emitem nêutrons térmicos para refrigerar os aparelhos elétricos."
        ],
        "A",
        "Nos metais condutores (como cobre e alumínio), a ligação metálica cria uma nuvem de elétrons livres com alta mobilidade entre os íons positivos da rede cristalina, viabilizando o transporte de corrente sob baixa resistência."
    ),
    (
        "O que estabelece a Primeira Lei de Ohm para condutores ôhmicos lineares mantidos a temperatura constante?",
        [
            "A diferença de potencial aplicada é diretamente proporcional à intensidade da corrente elétrica resultante (U = R · I).",
            "A corrente elétrica independe da resistência e depende apenas da cor do isolamento plástico do cabo.",
            "A resistência elétrica de um metal cai para zero absoluto sempre que a voltagem é multiplicada por dez.",
            "A energia total de um circuito dissipa-se exclusivamente na forma de ondas de rádio moduladas.",
            "A tensão em um resistor é inversamente proporcional ao quadrado da quantidade de calor liberado."
        ],
        "A",
        "Para resistores ôhmicos mantidos a temperatura constante, a razão entre a d.d.p. aplicada e a corrente elétrica é constante e define a resistência elétrica do componente: U = R·I (ou R = U/I = constante)."
    ),
    (
        "Qual é a função básica de um resistor em um circuito elétrico e como se dá a dissipação térmica por Efeito Joule?",
        [
            "Ele oferece oposição deliberada ao fluxo de corrente elétrica, convertendo energia elétrica em energia térmica devido às colisões dos elétrons livres contra os íons da rede condutora.",
            "Ele gera elétrons adicionais a partir do vácuo atuando como um multiplicador perpétuo de energia elétrica.",
            "Ele resfria ativamente os condutores metálicos impedindo que a temperatura do aparelho suba acima de zero grau.",
            "Ele converte toda a energia elétrica recebida exclusivamente em ondas sonoras inaudíveis de alta frequência.",
            "Ele inverte a polaridade da bateria a cada fração de segundo para anular o consumo de eletricidade da residência."
        ],
        "A",
        "Resistores controlam ou limitam a intensidade da corrente elétrica em ramos de circuito; a dissipação por Efeito Joule ocorre quando a energia cinética dos elétrons em trânsito é transferida para a rede atômica sob a forma de calor."
    ),
    (
        "Como a resistência elétrica de um condutor cilíndrico homogêneo varia em função de seu comprimento, de acordo com a Segunda Lei de Ohm?",
        [
            "A resistência elétrica é diretamente proporcional ao comprimento do condutor (quanto mais longo o fio, maior sua resistência).",
            "A resistência diminui à medida que o fio se torna mais comprido, chegando a zero em fios quilométricos.",
            "O comprimento do condutor não afeta sua resistência elétrica, que depende exclusivamente de sua massa total.",
            "A resistência é inversamente proporcional à raiz quadrada da distância entre as pontas do cabo.",
            "O comprimento do fio só altera a resistência se o metal for banhado a ouro e resfriado no gelo."
        ],
        "A",
        "Pela Segunda Lei de Ohm (R = ρ·L/A), a resistência R é diretamente proporcional ao comprimento L do condutor; condutores mais longos oferecem maior probabilidade de colisões para os elétrons livres, aumentando a oposição ao fluxo."
    ),
    (
        "Como a área de seção transversal (bitola ou espessura) de um fio condutor afeta o valor de sua resistência elétrica?",
        [
            "A resistência é inversamente proporcional à área da seção transversal (fios mais grossos oferecem menor resistência ao fluxo de elétrons).",
            "Fios mais grossos possuem resistência elétrica infinita impedindo qualquer condução de corrente.",
            "A espessura do fio duplica a resistência a cada milímetro adicional de diâmetro de cobre.",
            "A área transversal só altera a velocidade dos prótons que se movem na parte externa do condutor.",
            "A bitola do fio afeta apenas a cor da chama em caso de curto-circuito na instalação."
        ],
        "A",
        "Pela relação R = ρ·L/A, a resistência elétrica é inversamente proporcional à área da seção reta A. Quanto maior a área, maior o espaço livre para a passagem da nuvem eletrônica, reduzindo a resistência elétrica."
    ),
    (
        "Qual componente de um circuito elétrico é responsável por fornecer a energia necessária para criar e manter a diferença de potencial elétrico?",
        [
            "O gerador elétrico (como pilhas, baterias e dínamos).",
            "O interruptor liga-desliga de plástico.",
            "O fusível de vidro descartável.",
            "O resistor de aquecimento em espiral.",
            "O voltímetro de bobina móvel."
        ],
        "A",
        "O gerador elétrico transforma outras modalidades de energia (química em pilhas, mecânica em hidrelétricas, luminosa em painéis solares) em energia potencial elétrica, mantendo a d.d.p. entre seus terminais."
    ),
    (
        "O que caracteriza a ligação de receptores elétricos (como lâmpadas ou resistores) em uma 'associação em série'?",
        [
            "Todos os componentes são percorridos rigorosamente pela mesma corrente elétrica, e a tensão total aplicada divide-se entre eles.",
            "Cada componente recebe uma corrente elétrica diferente enquanto a tensão permanece nula em todo o percurso.",
            "Se um componente for desconectado, os demais continuam funcionando normalmente sem qualquer alteração de brilho.",
            "A resistência equivalente da associação é sempre menor do que a menor das resistências individuais conectadas.",
            "A associação em série é o padrão exclusivo obrigatório de tomadas residenciais na norma NBR 5410."
        ],
        "A",
        "Em um circuito em série, há apenas um caminho físico contínuo para o fluxo de cargas; logo, a corrente I é idêntica em todos os elementos, e a d.d.p. total é a soma das quedas de tensão individuais (U_total = U₁ + U₂ + ...)."
    ),
    (
        "Por que as instalações elétricas das residências (tomadas e lâmpadas de cômodos distintos) são obrigatoriamente ligadas em associação em paralelo?",
        [
            "Porque em paralelo todos os aparelhos recebem a mesma tensão nominal padronizada da rede (ex: 127 V ou 220 V) e operam de forma independente uns dos outros.",
            "Porque a ligação em paralelo faz com que a conta de energia seja rateada automaticamente entre todos os vizinhos do bairro.",
            "Porque em paralelo a corrente elétrica diminui até zero, impedindo que os moradores sofram qualquer choque elétrico.",
            "Porque essa ligação impede que as lâmpadas esquentem, eliminando completamente a produção de calor nas casas.",
            "Porque os disjuntores só conseguem desligar fios que estejam conectados em linha reta contínua sem derivações."
        ],
        "A",
        "Na associação em paralelo, todos os ramos compartilham os mesmos nós elétricos, recebendo a mesma d.d.p. nominal (127 V ou 220 V). Além disso, cada aparelho pode ser ligado ou desligado individualmente sem interromper os demais circuitos da casa."
    ),
    (
        "O que ocorre fisicamente em um circuito elétrico quando se fecha acidentalmente um 'curto-circuito'?",
        [
            "A resistência elétrica do trecho cai para valores próximos de zero, provocando uma elevação colossal da corrente elétrica com intenso aquecimento por efeito Joule e risco de incêndio.",
            "A corrente elétrica é anulada instantaneamente congelando os fios condutores com temperaturas abaixo de zero.",
            "A voltagem da rede municipal sobe para um bilhão de volts transformando o ar ambiente em vácuo absoluto.",
            "Os aparelhos domésticos aumentam sua eficiência mecânica passando a consumir zero energia elétrica.",
            "A bateria inverte sua polaridade magnética e passa a atrair apenas partículas de plástico do ambiente."
        ],
        "A",
        "Um curto-circuito ocorre quando os terminais de uma fonte são conectados por um condutor de resistência desprezível (R ≈ 0). Pela Lei de Ohm (I = U/R), a corrente atinge valores extremos em milissegundos, gerando calor violento e centelhamento perigoso."
    ),
    (
        "Qual é a função primordial de um 'fusível' ou de um 'disjuntor termomagnético' no quadro de distribuição de uma residência?",
        [
            "Interromper automaticamente a passagem de corrente elétrica caso ela ultrapasse um limite seguro pré-estabelecido, protegendo a fiação contra sobrecargas e curtos-circuitos.",
            "Armazenar energia elétrica para abastecer a residência durante apagões noturnos na rede pública.",
            "Aumentar a voltagem das tomadas residenciais de 127 V para 220 V sempre que um chuveiro for ligado.",
            "Transformar a corrente alternada da distribuidora em corrente contínua para carregar pilhas alcalinas.",
            "Medir o volume de água consumido pelos moradores nos banhos quentes durante o inverno."
        ],
        "A",
        "Fusíveis (por fusão térmica de um elo metálico calibrado) e disjuntores (por disparo térmico bimetálico e magnético) são dispositivos de proteção destinados a seccionar o circuito em situações de sobrecorrente, prevenindo o derretimento de cabos e incêndios."
    ),
    (
        "Em instalações elétricas seguras normatizadas (NBR 5410), qual é o objetivo do chamado 'Fio Terra' (condutor de proteção PE) conectado às carcaças metálicas de eletrodomésticos?",
        [
            "Desviar correntes de fuga acidentais diretamente para o solo através de uma haste metálica de aterramento, evitando que um usuário tome choque fatal ao tocar na carcaça do aparelho.",
            "Atrair relâmpagos solares para carregar a bateria do automóvel elétrico estacionado na garagem.",
            "Aumentar a velocidade de rotação do motor da geladeira durante os meses mais quentes do ano.",
            "Resfriar o motor da máquina de lavar roupas com umidade mineral vinda do lençol freático.",
            "Substituir o fornecimento de eletricidade da distribuidora pública por energia telúrica gratuita do solo."
        ],
        "A",
        "Se houver falha de isolação interna e um condutor fase encostar na carcaça metálica (ex: geladeira, máquina de lavar, micro-ondas), o fio terra cria uma rota de baixíssima resistência para a corrente de fuga em direção ao solo, provocando o desarme imediato do disjuntor e protegendo o usuário de choques perigosos."
    ),
    (
        "Qual dispositivo de segurança moderno obrigatório pela NBR 5410 detecta pequenas fugas de corrente elétrica (da ordem de 30 miliampères) provocadas por contato humano e desarma o circuito em milissegundos?",
        [
            "O Interruptor Diferencial Residual (Dispositivo DR).",
            "O Voltímetro analógico de ferro móvel.",
            "O Reostato mecânico de cerâmica.",
            "O Transformador elevador de alta tensão.",
            "O Amperímetro shunt de derivação rápida."
        ],
        "A",
        "O Dispositivo DR (Diferencial Residual) compara a corrente que entra pelo condutor fase com a que retorna pelo neutro; se houver diferença superior a 30 mA (como alguém tocando em um fio desencapado e desviando corrente pelo corpo para a terra), o DR desliga em milissegundos, salvando vidas contra fibrilação ventricular."
    ),
    (
        "Se duas lâmpadas idênticas de 60 Ω cada estão conectadas em série a uma bateria de 12 V, qual é a resistência equivalente total desse circuito?",
        [
            "120 Ω (a soma das resistências individuais: R_eq = 60 + 60).",
            "30 Ω (a divisão das resistências por dois).",
            "3.600 Ω (a multiplicação direta das resistências).",
            "0 Ω (pois as lâmpadas se anulam mutuamente).",
            "60 Ω (pois o valor não se altera na ligação em série)."
        ],
        "A",
        "Em associações em série, a resistência equivalente é a soma aritmética simples de todas as resistências do circuito: R_eq = R₁ + R₂ = 60 Ω + 60 Ω = 120 Ω."
    ),
    (
        "O que caracteriza os materiais classificados como 'isolantes elétricos' (ou dielétricos) e qual é seu uso típico em instalações prediais?",
        [
            "Possuem elétrons fortemente ligados aos núcleos atômicos e altíssima resistividade, impedindo o fluxo de corrente e servindo para revestir condutores (como a capa de PVC dos cabos).",
            "Apresentam elétrons livres que se movem na velocidade da luz sem oferecer qualquer oposição.",
            "São metais nobres líquidos como mercúrio utilizados para transportar eletricidade de alta voltagem.",
            "Trata-se de gases inflamáveis que explodem em contato com tomadas residenciais de 127 V.",
            "São pós minerais magnéticos colocados dentro dos disjuntores para atrair faíscas de curto-circuito."
        ],
        "A",
        "Isolantes elétricos (como borracha, PVC, vidro e porcelana) possuem banda de valência completamente preenchida e grande hiato de energia (bandgap), impedindo a movimentação de elétrons e garantindo proteção contra choques e curtos."
    ),
    (
        "O que acontece com as demais lâmpadas de um pisca-pisca natalino tradicional ligado em série quando uma única lâmpada queima e rompe o seu filamento metálico?",
        [
            "Todas as outras lâmpadas do circuito apagam-se instantaneamente, pois o circuito elétrico torna-se aberto, interrompendo a passagem de corrente.",
            "As outras lâmpadas continuam acesas com o dobro do brilho original até queimarem por excesso de luz.",
            "A lâmpada queimada transforma-se em um gerador de eletricidade sem fio que mantém o circuito funcionando.",
            "O pisca-pisca passa a emitir luz verde fosforescente sem necessidade de conexão com a tomada.",
            "As lâmpadas restantes passam a piscar em código Morse transmitindo dados para a rede de internet."
        ],
        "A",
        "Como há apenas um caminho fechado para a corrente na associação em série, a interrupção física em qualquer ponto (filamento rompido) abre o circuito inteiro, cessando a circulação de corrente e apagando todas as lâmpadas conectadas naquele ramo."
    ),
    (
        "Qual instrumento de medição elétrica deve ser ligado obrigatoriamente em série com o componente cuja corrente elétrica se deseja aferir?",
        [
            "O Amperímetro.",
            "O Voltímetro de alta impedância.",
            "O Barômetro de mercúrio líquido.",
            "O Termômetro bimetálico industrial.",
            "O Anemômetro de pás rotativas."
        ],
        "A",
        "Para medir a corrente que atravessa um ramo de circuito, o amperímetro deve ser inserido em série para que toda a corrente passe por ele; por essa razão, amperímetros ideais possuem resistência interna praticamente nula (R_int ≈ 0) para não alterar o circuito."
    )
]

questoes_intermediarias = [
    (
        "Um resistor ôhmico de resistência constante R = 20 Ω é submetido a uma d.d.p. de 60 V. De acordo com a Primeira Lei de Ohm, qual é a intensidade da corrente elétrica que o atravessa e qual será a nova corrente se a d.d.p. for duplicada para 120 V?",
        [
            "A corrente inicial é de 3 A e a nova corrente será de 6 A, demonstrando a relação linear de proporcionalidade direta entre tensão e corrente.",
            "A corrente inicial é de 1.200 A e a nova corrente será de 2.400 A.",
            "A corrente inicial é de 0,33 A e a nova corrente cairá para zero.",
            "A corrente inicial é de 40 A e a nova corrente permanecerá em 40 A inalterada.",
            "A corrente inicial é de 3 A e a nova corrente diminuirá para 1,5 A."
        ],
        "A",
        "Pela Primeira Lei de Ohm: I = U/R = 60 V / 20 Ω = 3 A. Como o resistor é ôhmico (R constante), duplicando a tensão aplicada para 120 V, a corrente também duplica proporcionalmente: I' = 120 V / 20 Ω = 6 A."
    ),
    (
        "Considere as seguintes afirmativas sobre a Segunda Lei de Ohm (R = ρ · L / A):\nI. A resistividade elétrica (ρ) é uma propriedade característica intrínseca do material que compõe o condutor e depende de sua temperatura.\nII. Se duplicarmos simultaneamente o comprimento (L) e a área de seção reta (A) de um fio metálico, a sua resistência elétrica permanecerá inalterada.\nIII. Fios de cobre possuem resistividade substancialmente mais alta do que fios de borracha ou vidro.\nEstá correto o que se afirma em:",
        [
            "I e II, apenas.",
            "I, II e III.",
            "II, apenas.",
            "II e III, apenas.",
            "Nenhuma das afirmativas."
        ],
        "A",
        "A afirmativa III está incorreta porque o cobre é um excelente condutor elétrico e possui baixíssima resistividade (ρ ≈ 1,7 × 10⁻⁸ Ω·m), enquanto a borracha e o vidro são isolantes com resistividades colossais (>10¹² Ω·m). I e II são perfeitamente exatas."
    ),
    (
        "Em um laboratório de física, um estudante dispõe de três resistores idênticos de resistência R = 30 Ω cada. Ele precisa obter uma resistência equivalente exatamente igual a 45 Ω utilizando os três componentes. Como ele deve associá-los?",
        [
            "Conectar dois resistores em paralelo entre si e ligar esse conjunto em série com o terceiro resistor.",
            "Ligar os três resistores em série contínua em uma única linha reta.",
            "Conectar os três resistores em paralelo simultâneo entre dois mesmos nós.",
            "Ligar dois resistores em série e deixar o terceiro desconectado do circuito.",
            "É fisicamente impossível obter 45 Ω com resistores de 30 Ω sob qualquer configuração geométrica."
        ],
        "A",
        "Dois resistores de 30 Ω em paralelo resultam em R_paralelo = 30/2 = 15 Ω. Ao associar esse bloco em série com o terceiro resistor de 30 Ω, a resistência equivalente final será: R_eq = 15 Ω + 30 Ω = 45 Ω."
    ),
    (
        "Três lâmpadas com resistências R₁ = 10 Ω, R₂ = 20 Ω e R₃ = 30 Ω são conectadas em série a uma bateria de 120 V. Qual é a queda de tensão individual sobre o resistor R₂?",
        [
            "40 V.",
            "120 V.",
            "20 V.",
            "60 V.",
            "10 V."
        ],
        "A",
        "Na associação em série, R_eq = 10 + 20 + 30 = 60 Ω. A corrente que percorre o circuito é: I = U/R_eq = 120 V / 60 Ω = 2 A. A queda de tensão sobre o resistor R₂ é dada por: U₂ = R₂ · I = 20 Ω × 2 A = 40 V."
    ),
    (
        "Três resistores de resistências R₁ = 10 Ω, R₂ = 20 Ω e R₃ = 30 Ω são conectados agora em paralelo a uma mesma fonte de tensão de 60 V. Qual é a corrente elétrica total fornecida pela fonte ao conjunto?",
        [
            "11 A.",
            "1 A.",
            "6 A.",
            "60 A.",
            "180 A."
        ],
        "A",
        "Em paralelo, cada ramo recebe os 60 V integrais. As correntes individuais são: I₁ = 60/10 = 6 A; I₂ = 60/20 = 3 A; I₃ = 60/30 = 2 A. Pela Lei dos Nós de Kirchhoff, a corrente total fornecida pela fonte é a soma das correntes dos ramos: I_total = 6 + 3 + 2 = 11 A."
    ),
    (
        "Por que um voltímetro ideal deve possuir uma resistência interna teoricamente infinita (R_int → ∞) e ser conectado em paralelo com o trecho de circuito a ser medido?",
        [
            "Para desviar uma corrente praticamente nula do circuito original, medindo a diferença de potencial entre os dois nós sem alterar o estado elétrico de funcionamento do sistema.",
            "Para queimar os resistores vizinhos e evitar que o técnico tome choque durante o procedimento.",
            "Para transformar toda a corrente do circuito em calor que aquece a carcaça plástica do aparelho.",
            "Para descarregar a bateria em milissegundos e comprovar que ela continha energia química ativa.",
            "Porque os voltímetros funcionam exclusivamente quando submetidos a curtos-circuitos intencionais."
        ],
        "A",
        "O voltímetro mede a d.d.p. entre dois pontos; ao ser conectado em paralelo, ele cria um caminho alternativo. Se sua resistência fosse baixa, ele drenaria corrente apreciável do circuito, diminuindo a tensão medida. Com resistência interna muito alta (quase infinita), a corrente drenada é desprezível, garantindo medição fidedigna."
    ),
    (
        "Qual é o risco eletrotécnico de substituir um disjuntor de 20 A que desarma com frequência por um disjuntor de 50 A, sem substituir a fiação de 2,5 mm² existente na parede?",
        [
            "A fiação continuará suportando com segurança apenas cerca de 21 A a 24 A; sob corrente de 30 A a 40 A o novo disjuntor não desarmará, superaquecendo os fios embutidos por efeito Joule, derretendo o isolamento de PVC e podendo deflagrar um incêndio na residência.",
            "A geladeira e a televisão passarão a consumir 50 vezes menos energia elétrica no final do mês.",
            "O novo disjuntor transformará a fiação de cobre em prata metálica de alta condutividade térmica.",
            "A voltagem de todas as tomadas cairá para 12 V impedindo o funcionamento de qualquer eletrodoméstico.",
            "Não há risco algum, pois disjuntores maiores sempre aumentam a segurança das casas antigas."
        ],
        "A",
        "O disjuntor existe para proteger o cabo contra correntes superiores à sua capacidade de condução de corrente (ampacidade). Trocar por um disjuntor de maior calibre sem trocar a fiação retira a proteção térmica do cabo: o fio superaquece e pega fogo antes que o disjuntor desarme."
    ),
    (
        "Como a temperatura de um condutor metálico típico (como o filamento de tungstênio de uma lâmpada incandescente) influencia sua resistência elétrica à medida que ele se aquece intensamente?",
        [
            "O aumento da temperatura intensifica a amplitude de vibração dos íons na rede cristalina do metal, aumentando a probabilidade de colisões com os elétrons livres e elevando a sua resistência elétrica.",
            "O aumento da temperatura faz a resistência do metal cair para zero instantaneamente como um supercondutor.",
            "A temperatura altera apenas a cor do vidro da lâmpada sem qualquer influência no comportamento elétrico.",
            "O calor evapora os elétrons do tungstênio transformando o filamento em um isolante elétrico permanente.",
            "A resistência elétrica diminui pela metade a cada dez graus de elevação térmica em metais puros."
        ],
        "A",
        "Para a maioria dos metais, o coeficiente de temperatura da resistividade (α) é positivo. Com o aumento da temperatura, o aumento da agitação térmica dos nós cristalinos amplia o espalhamento dos elétrons de condução, elevando a resistência (o filamento de tungstênio a 2.500°C chega a ter resistência 10 a 15 vezes maior do que a frio)."
    ),
    (
        "Em uma instalação elétrica residencial padronizada pela NBR 5410, quais são as cores regulamentares preferenciais utilizadas para a identificação visual dos condutores de proteção (terra), neutro e fase?",
        [
            "Verde (ou verde-amarelo) para o condutor de proteção (terra), azul-claro para o neutro, e qualquer outra cor (como preto, vermelho ou marrom) para a fase.",
            "Azul-claro para a fase, verde para o neutro e preto para o fio terra.",
            "Vermelho para o neutro, amarelo para a fase e azul para o aterramento predial.",
            "Todas as cores são livres e o instalador pode utilizar cabos pretos para todos os circuitos sem distinção.",
            "Branco para a fase de alta tensão e roxo para o retorno de iluminação externa."
        ],
        "A",
        "A NBR 5410 padroniza rigorosamente as cores para evitar acidentes e manutenções errôneas: condutor neutro deve ser obrigatoriamente azul-claro; condutor de proteção (terra) deve ser verde ou verde com listras amarelas; condutores fase podem ser vermelho, preto, marrom ou cinza (nunca azul ou verde)."
    ),
    (
        "Um chuveiro elétrico opera conectado a uma rede de 220 V consumindo uma corrente de 25 A. De acordo com a Primeira Lei de Ohm, qual é a resistência elétrica do resistor interno do chuveiro sob essas condições nominais?",
        [
            "8,8 Ω.",
            "5.500 Ω.",
            "0,11 Ω.",
            "195 Ω.",
            "245 Ω."
        ],
        "A",
        "Pela Lei de Ohm: R = U / I = 220 V / 25 A = 8,8 Ω. Esse valor relativamente baixo de resistência em 220 V permite a circulação de uma corrente expressiva (25 A), gerando a potência de aquecimento de 5.500 W necessária para aquecer a água do banho."
    ),
    (
        "Por que as aves conseguem pousar tranquilamente com as duas patas sobre um cabo de transmissão de alta tensão desencapado (com milhares de volts) sem sofrerem choque elétrico fatal?",
        [
            "Porque ambas as patas da ave estão apoiadas sobre o mesmo cabo a uma distância ínfima, de modo que a diferença de potencial elétrico (d.d.p.) entre as patas é praticamente nula, não estabelecendo corrente apreciável através de seu corpo.",
            "Porque as penas das aves são feitas de chumbo isolante que repele qualquer campo eletromagnético.",
            "Porque o sangue das aves não possui sais minerais nem água sendo imune à passagem de eletricidade.",
            "Porque as linhas de alta tensão só transmitem eletricidade quando aviões passam por cima dos cabos.",
            "Porque as aves possuem baterias biológicas internas que equilibram a corrente da usina hidrelétrica."
        ],
        "A",
        "Para haver choque elétrico, é indispensável que haja uma diferença de potencial (d.d.p.) entre dois pontos do corpo do organismo. Como as patas do pássaro estão a poucos centímetros de distância sobre o mesmo condutor de resistência desprezível, a d.d.p. entre suas patas é infinitesimal (U ≈ 0), de modo que a corrente que desvia pelo corpo do animal é desprezível. Se a ave tocar simultaneamente em dois cabos diferentes ou em um cabo e na torre aterrada, o choque será fatal."
    ),
    (
        "Qual é a consequência fisiológica mais grave que pode ocorrer no organismo humano caso uma corrente elétrica alternada de 60 Hz na faixa de 50 mA a 100 mA atravesse a região torácica durante um choque elétrico?",
        [
            "Fibrilação ventricular cardíaca, na qual as fibras musculares do coração contraem-se de forma descoordenada e caótica, interrompendo o bombeamento efetivo de sangue e levando à morte em minutos se não houver desfibrilação rápida.",
            "Transformação do sangue humano em álcool etílico puro com perda imediata de memória recente.",
            "Aumento da capacidade de oxigenação pulmonar transformando a vítima em atleta de maratona.",
            "Solidificação instantânea de todos os ossos do tórax com impossibilidade de flexão muscular.",
            "Crescimento acelerado de unhas e cabelos por estímulo elétrico das células epiteliais."
        ],
        "A",
        "Correntes elétricas alternadas de 60 Hz entre 50 e 100 mA interferem no ritmo eletrofisiológico intrínseco do nó sinoatrial cardíaco. O miocárdio entra em fibrilação ventricular (tremor ineficaz sem ejeção sistólica de sangue), causando parada cardiorrespiratória em poucos segundos."
    ),
    (
        "Dois fios condutores X e Y são feitos do mesmo metal homogêneo de cobre. O fio X possui comprimento L e raio de seção transversal r. O fio Y possui o mesmo comprimento L, mas o dobro do raio (2r). Qual é a relação matemática entre a resistência elétrica do fio Y (R_Y) e a do fio X (R_X)?",
        [
            "R_Y = R_X / 4 (a resistência do fio Y é quatro vezes menor que a do fio X, pois a área da seção transversal quadruplica ao duplicar o raio).",
            "R_Y = 2 · R_X (a resistência do fio Y é o dobro da do fio X).",
            "R_Y = R_X / 2 (a resistência cai exatamente pela metade).",
            "R_Y = R_X (ambos os fios têm rigorosamente a mesma resistência).",
            "R_Y = 16 · R_X (a resistência cresce exponencialmente com o raio)."
        ],
        "A",
        "A área de um círculo é dada por A = π·r². Ao duplicar o raio (r' = 2r), a nova área será A' = π·(2r)² = 4·π·r² = 4A. Pela Segunda Lei de Ohm (R = ρ·L/A), como a resistência é inversamente proporcional à área, a nova resistência será quatro vezes menor: R_Y = R_X / 4."
    ),
    (
        "Um resistor de aquecimento ôhmico com resistência R = 10 Ω dissipa energia térmica por Efeito Joule quando conectado a uma tomada de 120 V. Qual é a potência elétrica dissipada por esse resistor?",
        [
            "1.440 W (calculada por P = U² / R = (120)² / 10 = 14.400 / 10).",
            "12 W (calculada pela divisão direta de 120 por 10).",
            "120 W (calculada pela multiplicação simples de voltagem por tempo).",
            "1.200 W (calculada por 120 multiplicado por 10).",
            "24.000 W (calculada por 120 ao quadrado multiplicado por 10)."
        ],
        "A",
        "A potência dissipada em um resistor ôhmico pode ser calculada combinando a Lei de Joule (P = U·I) com a Lei de Ohm (I = U/R), resultando em P = U² / R. Assim: P = (120 V)² / 10 Ω = 14.400 / 10 = 1.440 Watts."
    ),
    (
        "Em um circuito que contém uma chave interruptora aberta, qual é a intensidade da corrente elétrica que circula através das lâmpadas e componentes do circuito?",
        [
            "Zero Ampères, pois o circuito elétrico está interrompido fisicamente, não havendo caminho condutor contínuo para o fluxo de elétrons livres.",
            "Corrente infinita com risco de queima imediata de todos os fios do circuito.",
            "Exatamente a metade da corrente nominal que circularia com a chave fechada.",
            "Um valor constante de 10 A gerado pela capacitância do ar atmosférico da chave.",
            "A corrente inverte o seu sentido e retorna para o interior da tomada de força."
        ],
        "A",
        "Circuito aberto significa resistência infinita entre os contatos da chave interruptora (o ar atua como isolante sob tensões baixas residenciais). Sem caminho condutivo contínuo fechado, a corrente elétrica é estritamente nula (I = 0)."
    ),
    (
        "Qual é a diferença funcional entre um disjuntor termomagnético convencional e um fusível descartável tipo rolha ou cartucho?",
        [
            "O disjuntor é um dispositivo mecânico e eletromagnético rearmável que pode ser religado manualmente após o desarme; o fusível é um elemento de sacrifício que queima e se destrói fisicamente ao romper o elo interno, exigindo substituição por uma peça nova.",
            "O disjuntor funciona apenas em corrente contínua e o fusível apenas em corrente alternada de alta frequência.",
            "O fusível consome energia elétrica para gerar luz visível e o disjuntor funciona como um termômetro de ambiente.",
            "O disjuntor protege apenas contra choques elétricos humanos e o fusível contra quedas de granizo.",
            "Não há diferença funcional, ambos exigem descarte no lixo e substituição após qualquer oscilação de luz."
        ],
        "A",
        "O fusível opera pela fusão térmica de um filamento calibrado quando percorrido por corrente excessiva; uma vez rompido, a peça inutiliza-se. O disjuntor utiliza uma lâmina bimetálica (para sobrecargas lentas) e uma bobina eletromagnética (para curtos-circuitos rápidos) para desarmar uma trava mecânica que pode ser prontamente rearmada por alavanca após sanado o problema."
    ),
    (
        "Por que não se deve utilizar água líquida comum de torneira para extinguir princípios de incêndio em equipamentos elétricos energizados (como painéis e quadros de disjuntores)?",
        [
            "Porque a água de torneira contém sais minerais dissolvidos que a tornam condutora de eletricidade, expondo o operador a choque elétrico fatal através do jato de água contínuo.",
            "Porque a água comum congela instantaneamente em contato com a fiação elétrica de alta voltagem.",
            "Porque a água reage com o cobre produzindo gás hidrogênio que explode com a luz solar.",
            "Porque os disjuntores são feitos de açúcar solúvel que se dissolve na presença de qualquer umidade.",
            "Porque a água apaga o fogo e impede que os bombeiros identifiquem a causa da queima dos fios."
        ],
        "A",
        "A água pura (destilada desionizada) é má condutora, mas a água de abastecimento público contém íons minerais livres (Cl⁻, Na⁺, Ca²⁺, Mg²⁺) que conferem alta condutividade eletrolítica. O jato d'água cria uma ponte condutora direta entre o equipamento de alta voltagem e a pessoa que segura a mangueira, provocando choque violento. Em incêndios elétricos energizados (Classe C), usam-se extintores de CO₂ ou pó químico seco (PQS)."
    ),
    (
        "Se uma residência possui três aparelhos elétricos ligados em paralelo em tomadas de 127 V que consomem correntes de 2 A, 5 A e 8 A simultaneamente, qual é a corrente total que atravessa o disjuntor principal desse circuito?",
        [
            "15 A (a soma direta das correntes dos três ramos paralelos: 2 + 5 + 8 = 15 A).",
            "5 A (a média aritmética simples das correntes).",
            "80 A (o produto das correntes dividido por dez).",
            "1 A (pois em paralelo a corrente resultante diminui).",
            "127 A (o mesmo valor numérico da tensão da rede)."
        ],
        "A",
        "Pela Primeira Lei de Kirchhoff (Lei dos Nós), a corrente total que entra em um nó principal distribui-se entre os ramos paralelos e se recombina na saída: I_total = I₁ + I₂ + I₃ = 2 A + 5 A + 8 A = 15 A. O disjuntor do circuito precisa ser dimensionado para tolerar pelo menos essa corrente total sem desarmar indevidamente."
    ),
    (
        "O que estabelece a Lei dos Nós de Kirchhoff para qualquer junção ou bifurcação em um circuito elétrico ramificado?",
        [
            "A soma de todas as correntes elétricas que entram em um nó é rigorosamente igual à soma de todas as correntes que saem desse mesmo nó (Princípio da Conservação da Carga Elétrica).",
            "A voltagem em um nó é sempre o dobro da voltagem da bateria mais próxima.",
            "O número de nós de um circuito deve ser sempre um número ímpar para garantir a circulação de elétrons.",
            "A resistência elétrica em um nó anula-se permitindo a criação espontânea de novas cargas elétricas.",
            "A corrente elétrica em um nó divide-se sempre em partes rigorosamente iguais independentemente das resistências dos fios."
        ],
        "A",
        "A Lei dos Nós de Kirchhoff é a expressão física direta da Conservação da Carga Elétrica: como cargas não se acumulam nem desaparecem em um ponto infinitesimal do circuito condutor em regime estacionário, a taxa de carga que chega a um nó por segundo (correntes de entrada) deve ser idêntica à taxa de carga que o abandona (correntes de saída): Σ I_entra = Σ I_sai."
    ),
    (
        "Qual é o comportamento da d.d.p. (tensão elétrica) ao longo de uma malha fechada de circuito de acordo com a Lei das Malhas de Kirchhoff?",
        [
            "A soma algébrica das diferenças de potencial elétrico (ganhos e quedas de tensão) ao longo de qualquer percurso fechado (malha) é rigorosamente igual a zero (Princípio da Conservação da Energia).",
            "A tensão total ao longo de uma malha duplica a cada resistor atravessado pela corrente.",
            "A soma das tensões em uma malha é infinita e depende exclusivamente do comprimento total dos cabos.",
            "A diferença de potencial entre o início e o fim de uma malha depende da fase da Lua durante o ensaio.",
            "A tensão em uma malha dissipa-se como som tornando os circuitos elétricos completamente mudos."
        ],
        "A",
        "A Lei das Malhas de Kirchhoff baseia-se na Conservação da Energia: ao percorrer uma malha fechada e retornar ao ponto de partida inicial, a variação líquida do potencial eletrostático deve ser nula (Σ U = 0), pois o campo eletrostático é uma força conservativa com potencial bem definido em cada nó."
    )
]

questoes_dificeis = [
    (
        "Um circuito elétrico misto é alimentado por uma fonte de tensão contínua ideal de U = 72 V. O circuito é constituído por um resistor R₁ = 12 Ω conectado em série com uma associação em paralelo formada pelos resistores R₂ = 20 Ω e R₃ = 30 Ω. Com base na análise analítica de circuitos por etapas de redução e leis de Ohm e Kirchhoff, qual é a corrente que atravessa o resistor R₃ e qual é a potência dissipada exclusivamente por ele?",
        [
            "A corrente no resistor R₃ é de 1,2 A e a potência dissipada por ele é de 43,2 W.",
            "A corrente no resistor R₃ é de 6,0 A e a potência dissipada é de 720 W.",
            "A corrente no resistor R₃ é de 2,4 A e a potência dissipada é de 172,8 W.",
            "A corrente no resistor R₃ é de 0,5 A e a potência dissipada é de 15 W.",
            "A corrente no resistor R₃ é de 3,0 A e a potência dissipada é de 270 W."
        ],
        "A",
        "Cálculo da resistência equivalente total do circuito misto por etapas: primeiramente calcula-se o paralelo de R₂ e R₃: R_par = (20 × 30) / (20 + 30) = 600 / 50 = 12 Ω. Em seguida, soma-se com o resistor em série R₁: R_total = R₁ + R_par = 12 + 12 = 24 Ω.",
        "Determinação das grandezas no ramo R₃: a corrente total fornecida pela fonte é I_total = U / R_total = 72 V / 24 Ω = 3,0 A. A tensão sobre o bloco paralelo é U_par = R_par × I_total = 12 Ω × 3,0 A = 36 V. A corrente em R₃ é I₃ = U_par / R₃ = 36 V / 30 Ω = 1,2 A. A potência dissipada em R₃ é P₃ = U_par × I₃ = 36 V × 1,2 A = 43,2 W (ou P₃ = R₃ · I₃² = 30 × 1,44 = 43,2 W)."
    ),
    (
        "Considere a 'Ponte de Wheatstone' clássica, um circuito em losango amplamente utilizado na metrologia elétrica para medir resistências desconhecidas com altíssima exatidão. O circuito é formado por quatro resistores (R₁, R₂, R₃ e R_x) alimentados por uma fonte de tensão contínua, com um galvanômetro sensível conectado entre os dois nós centrais diagonais. O circuito atinge a condição de equilíbrio ('ponte balanceada') quando a corrente no galvanômetro é estritamente nula (I_G = 0). Qual dedução matemática e física governa a condição de equilíbrio da Ponte de Wheatstone?",
        [
            "O potencial eletrostático nos dois nós centrais torna-se perfeitamente idêntico (V_B = V_D, resultando em d.d.p. nula sobre o galvanômetro), o que estabelece a igualdade rigorosa entre o produto cruzado das resistências dos braços opostos: R₁ · R_x = R₂ · R₃.",
            "A resistência equivalente de todo o circuito losangular cai para zero ohms gerando um curto-circuito na fonte de alimentação.",
            "A corrente da bateria divide-se em partes proporcionais à temperatura ambiente em graus Fahrenheit.",
            "O galvanômetro queima o seu filamento metálico interrompendo a circulação de corrente por fusão térmica.",
            "A ponte balanceada funciona exclusivamente quando todos os quatro resistores possuem resistências negativas."
        ],
        "A",
        "Análise dos potenciais elétricos de nó na condição de equilíbrio: quando o galvanômetro não registra corrente (I_G = 0), não há fluxo de cargas entre os nós intermediários B e D, o que exige V_B = V_D e, consequentemente, que as quedas de tensão nos ramos superiores sejam idênticas (U₁ = U₂).",
        "Dedução estequiométrica da razão das resistências: como U₁ = U₂ implica R₁·I₁ = R₂·I₂, e no ramo inferior U₃ = U_x implica R₃·I₁ = R_x·I₂ (pois a corrente não se desvia pelo galvanômetro), dividindo uma equação pela outra obtém-se: R₁ / R₃ = R₂ / R_x, que ao multiplicar cruzado resulta em R₁ · R_x = R₂ · R₃, permitindo determinar R_x com precisão micrométrica."
    ),
    (
        "Um cabo de transmissão subterrâneo de cobre com comprimento L = 500 metros e área de seção reta A = 10 mm² (10 × 10⁻⁶ m²) conecta um gerador industrial a um motor elétrico. A resistividade elétrica do cobre é ρ = 1,7 × 10⁻⁸ Ω·m. O motor consome uma corrente contínua estável de I = 40 A. Considerando que o circuito utiliza dois condutores idênticos (ida e volta, totalizando 1.000 metros de fio de cobre), qual é a queda de tensão ôhmica total na linha de transmissão e qual é a potência dissipada como calor nos cabos?",
        [
            "A resistência total dos cabos é de 1,7 Ω, a queda de tensão total na linha é de 68 V e a potência dissipada por efeito Joule nos condutores é de 2.720 W.",
            "A resistência total é de 0,017 Ω, a queda de tensão é de 0,68 V e a potência dissipada é de 27,2 W.",
            "A resistência total é de 170 Ω, a queda de tensão é de 6.800 V e a potência dissipada é de 272.000 W.",
            "A resistência dos cabos é nula e a perda de energia por calor é de zero watts em condutores de cobre puro.",
            "A queda de tensão é de 127 V e a potência consumida é de 500 W independentemente da corrente que circula."
        ],
        "A",
        "Aplicação da Segunda Lei de Ohm para o comprimento total do circuito de ida e volta: Comprimento total L_total = 2 × 500 m = 1.000 m. Área A = 10 × 10⁻⁶ m². Resistência da linha: R_linha = ρ · L_total / A = (1,7 × 10⁻⁸ Ω·m × 1.000 m) / (10 × 10⁻⁶ m²) = 1,7 × 10⁻⁵ / 10⁻⁵ = 1,7 Ω.",
        "Cálculo da queda de tensão e perdas térmicas por Efeito Joule: Queda de tensão ôhmica na linha: ΔU_linha = R_linha · I = 1,7 Ω × 40 A = 68 V. Potência dissipada em calor ao longo dos cabos: P_dissipada = R_linha · I² = 1,7 Ω × (40 A)² = 1,7 × 1.600 = 2.720 W (ou P = ΔU · I = 68 V × 40 A = 2.720 W), ressaltando a relevância do dimensionamento da bitola para minimizar perdas energéticas severas."
    ),
    (
        "Um gerador elétrico real (como uma bateria química ou pilha alcalina) possui uma Força Eletromotriz E = 12,0 V e uma resistência interna não desprezível de r = 0,5 Ω. Esse gerador é conectado a um circuito externo com um resistor de carga variável R_L. De acordo com o Teorema da Máxima Transferência de Potência da teoria dos circuitos elétricos, qual deve ser o valor da resistência de carga R_L para que a potência útil entregue a ela seja máxima, e qual é o valor dessa potência máxima?",
        [
            "A resistência de carga deve ser igual à resistência interna do gerador (R_L = r = 0,5 Ω), e a potência máxima transferida à carga sob essa condição é de 72,0 W.",
            "A resistência de carga deve ser infinita (circuito aberto), resultando em uma potência máxima de 144,0 W.",
            "A resistência de carga deve ser nula (curto-circuito), transferindo uma potência útil de 288,0 W para a carga.",
            "O valor de R_L deve ser de 10 Ω e a potência máxima transferida será de 12,0 W.",
            "A potência máxima independe de R_L e vale sempre o produto direto da voltagem pela resistência interna."
        ],
        "A",
        "Dedução do Teorema da Máxima Transferência de Potência: a corrente no circuito é dada pela Lei de Pouillet: I = E / (R_L + r). A potência útil entregue à carga é P_L = R_L · I² = R_L · E² / (R_L + r)². Derivando P_L em relação a R_L e igualando a zero (dP_L / dR_L = 0), obtém-se a condição de casamento de impedâncias: R_L = r = 0,5 Ω.",
        "Cálculo quantitativo da potência máxima transferida: com R_L = 0,5 Ω, a corrente atinge I = 12 V / (0,5 + 0,5) Ω = 12 / 1 = 12 A. A potência máxima dissipada na carga será P_max = R_L · I² = 0,5 Ω × (12 A)² = 0,5 × 144 = 72,0 W (sob essa condição, o rendimento do gerador é de exatamente 50%, pois metade da potência gerada é perdida internamente no resistor r)."
    ),
    (
        "Em uma instalação elétrica residencial com tensão de fase-neutro de 127 V, um usuário toca acidentalmente a mão em um condutor fase desencapado enquanto está descalço sobre um piso úmido conectado ao solo. A resistência elétrica do corpo humano sob essas condições de pele molhada e contato com piso úmido é de aproximadamente R_corpo = 1.270 Ω. Qual é a intensidade da corrente de choque que atravessará o corpo da pessoa e qual dispositivo de proteção normalizado salvará sua vida desarmando em milissegundos?",
        [
            "A corrente de choque será de 100 mA (0,1 A), patamar suficiente para causar fibrilação ventricular fatal em segundos; o Dispositivo Diferencial Residual (DR de 30 mA) detectará a fuga em milissegundos e interromperá o circuito antes que ocorra a parada cardíaca.",
            "A corrente será de apenas 0,001 mA, sendo totalmente inofensiva e imperceptível ao sistema nervoso humano.",
            "A corrente atingirá 1.000 A e explodirá o corpo da vítima transformando as células em vapor instantaneamente.",
            "O disjuntor termomagnético de 40 A desarmará imediatamente, pois ele foi projetado para proteger pessoas contra choques leves.",
            "O fio fase perderá sua voltagem automaticamente assim que encostar na pele humana por indução térmica."
        ],
        "A",
        "Cálculo da corrente de choque elétrico pela Lei de Ohm: I_choque = U / R_corpo = 127 V / 1.270 Ω = 0,10 A = 100 mA. A literatura médica e eletrotécnica confirma que correntes acima de 50 mA através do tórax induzem fibrilação ventricular e asfixia mecânica em menos de 1 a 2 segundos.",
        "Atuação do dispositivo salvaguarda: um disjuntor convencional de 20 A ou 40 A é cego a essa corrente de 0,1 A (pois foi projetado para correntes industriais de sobrecarga na fiação). Apenas o Dispositivo DR (Diferencial Residual de alta sensibilidade, I_Δn = 30 mA) identifica o desequilíbrio entre a corrente que sai pela fase e a que retorna pelo neutro, acionando seu mecanismo eletromecânico e abrindo o circuito em menos de 20 a 40 milissegundos, impedindo a eletrocussão fatal."
    ),
    (
        "Dois resistores cilíndricos de mesmo comprimento L são feitos de materiais distintos:\nResistor A: feito de cobre, com resistividade ρ_A = 1,7 × 10⁻⁸ Ω·m e raio r_A = 1,0 mm;\nResistor B: feito de alumínio, com resistividade ρ_B = 2,8 × 10⁻⁸ Ω·m e raio r_B.\nPara que ambos os resistores apresentem rigorosamente a mesma resistência elétrica (R_A = R_B), qual deve ser o raio r_B do resistor de alumínio em relação a r_A?",
        [
            "r_B deve ser aproximadamente 1,28 mm (o raio precisa ser maior para compensar a maior resistividade do alumínio: r_B = r_A · √(ρ_B / ρ_A)).",
            "r_B deve ser exatamente 0,5 mm (a metade do raio do cobre).",
            "r_B deve ser igual a 2,8 mm (o mesmo valor numérico da resistividade).",
            "r_B deve ser menor que 0,1 mm para aumentar a velocidade dos elétrons livres.",
            "O raio não interfere na resistência elétrica de condutores de alumínio."
        ],
        "A",
        "Igualação analítica das equações da Segunda Lei de Ohm: R_A = ρ_A · L / (π · r_A²) e R_B = ρ_B · L / (π · r_B²). Como os comprimentos L são idênticos e as resistências devem ser iguais: ρ_A / r_A² = ρ_B / r_B².",
        "Resolução algébrica para o raio r_B: r_B² = r_A² · (ρ_B / ρ_A) ⇒ r_B = r_A · √(ρ_B / ρ_A) = 1,0 mm × √(2,8 × 10⁻⁸ / 1,7 × 10⁻⁸) = 1,0 × √(1,647) ≈ 1,283 mm, comprovando fisicamente que materiais com maior resistividade demandam maior área de seção reta (maior espessura) para manter a mesma condutância elétrica."
    ),
    (
        "Um circuito em malha fechada simples contém três geradores conectados em série com resistores. Os dados do circuito são:\nFonte 1: E₁ = 30 V, r₁ = 1 Ω;\nFonte 2 (em oposição, atuando como receptor): E₂ = 12 V, r₂ = 1 Ω;\nResistor externo de carga: R = 4 Ω.\nDe acordo com a Lei de Pouillet para circuitos de malha única com geradores e receptores, qual é a intensidade da corrente no circuito e a d.d.p. terminal nos bornes da Fonte 2?",
        [
            "A corrente que circula no circuito é de 3,0 A e a tensão terminal nos bornes da Fonte 2 (receptor) é de 15,0 V (U₂ = E₂ + r₂ · I).",
            "A corrente é de 7,0 A e a tensão terminal na Fonte 2 é de 12,0 V.",
            "A corrente é de 0,5 A e a tensão na Fonte 2 é de zero volts.",
            "A corrente é de 10,0 A e a tensão terminal na Fonte 2 é de 42,0 V.",
            "O circuito não opera porque duas fontes em série anulam completamente o campo elétrico."
        ],
        "A",
        "Determinação da corrente pela Lei de Pouillet: I = (Σ E_geradores - Σ E'_receptores) / (Σ R_externos + Σ r_internos). Como a Fonte 1 tem fem maior (30 V > 12 V), ela atua como gerador determinando o sentido da corrente (horário), e a Fonte 2 atua como receptor (recarregando): I = (30 - 12) / (4 + 1 + 1) = 18 / 6 = 3,0 A.",
        "Cálculo da equação do receptor elétrico para a Fonte 2: em um receptor que consome energia elétrica, a d.d.p. terminal entre seus bornes é a soma da força contraeletromotriz com a queda interna ôhmica: U₂ = E₂ + r₂ · I = 12 V + (1 Ω × 3 A) = 12 + 3 = 15,0 V."
    ),
    (
        "Em um circuito de medição com galvanômetro de bobina móvel, o instrumento possui resistência interna R_G = 50 Ω e atinge deflexão de fundo de escala com uma corrente de I_G = 2 mA (0,002 A). Um engenheiro deseja transformar esse galvanômetro sensível em um voltímetro capaz de medir tensões de até 100 V em fundo de escala. Qual resistor multiplicador (resistor em série R_m) deve ser associado ao galvanômetro?",
        [
            "Um resistor de 49.950 Ω em série com o galvanômetro.",
            "Um resistor de 50 Ω em paralelo com o galvanômetro.",
            "Um resistor de 0,002 Ω em série com a fonte.",
            "Um resistor de 200 Ω em paralelo com a carcaça metálica.",
            "Nenhum resistor é necessário, pois galvanômetros medem 100 V nativamente."
        ],
        "A",
        "Compreensão do princípio de ampliação de escala de voltímetros: para medir uma tensão U_max = 100 V com corrente de fundo de escala de apenas I_G = 0,002 A, a resistência equivalente total do voltímetro deve ser: R_total = U_max / I_G = 100 V / 0,002 A = 50.000 Ω.",
        "Determinação do resistor multiplicador em série: como o galvanômetro já possui R_G = 50 Ω, associa-se em série um resistor multiplicador R_m tal que: R_total = R_G + R_m ⇒ 50.000 Ω = 50 Ω + R_m ⇒ R_m = 50.000 - 50 = 49.950 Ω."
    ),
    (
        "Utilizando o mesmo galvanômetro da questão anterior (R_G = 50 Ω, corrente de fundo de escala I_G = 2 mA), deseja-se agora convertê-lo em um amperímetro capaz de medir correntes de até 10 A. Qual deve ser o valor da resistência do 'resistor shunt' (R_s) conectado em paralelo com o galvanômetro?",
        [
            "Aproximadamente 0,010002 Ω (um resistor shunt de valor extraordinariamente baixo conectado em paralelo para desviar 9,998 A da corrente total).",
            "Um resistor de 10.000 Ω conectado em série com a entrada do circuito.",
            "Um resistor de 50 Ω conectado em paralelo com a chave geral de energia.",
            "Exatamente 10 Ω conectado em série para limitar o aquecimento por efeito Joule.",
            "Não é possível converter galvanômetros em amperímetros sem utilizar baterias nucleares."
        ],
        "A",
        "Compreensão do princípio de ampliação de escala de amperímetros por resistor shunt: ao medir uma corrente de I_total = 10 A, apenas I_G = 0,002 A pode passar pelo galvanômetro; a corrente excedente que deve desviar pelo shunt é: I_s = I_total - I_G = 10 A - 0,002 A = 9,998 A.",
        "Cálculo pela igualdade de potencial nos ramos paralelos: como o galvanômetro e o shunt estão em paralelo, U_G = U_s ⇒ R_G · I_G = R_s · I_s ⇒ 50 Ω × 0,002 A = R_s × 9,998 A ⇒ 0,10 = 9,998 · R_s ⇒ R_s = 0,10 / 9,998 ≈ 0,010002 Ω, demonstrando que o shunt precisa ter resistência extremamente diminuta para drenar quase a totalidade da corrente."
    ),
    (
        "Em um circuito de distribuição trifásico balanceado de corrente alternada (frequência 60 Hz) ligado em estrela (Y) com neutro aterrado, a tensão eficaz de linha (tensão medida entre duas fases distintas) é de U_linha = 220 V. Qual é a tensão eficaz de fase (tensão medida entre qualquer uma das fases e o condutor neutro) recebida pelas cargas monofásicas conectadas a esse sistema?",
        [
            "Aproximadamente 127 V (calculada pela relação trigonométrica da defasagem de 120° entre fases: U_fase = U_linha / √3 = 220 / 1,732 ≈ 127 V).",
            "Exatamente 110 V (a metade matemática da voltagem de linha).",
            "440 V (o dobro da voltagem de linha por ressonância harmônica).",
            "Zero V (pois o neutro anula todas as tensões das fases).",
            "380 V (pois sistemas em estrela multiplicam a tensão por dois)."
        ],
        "A",
        "Compreensão da geometria fasorial dos sistemas polifásicos senoidais: em um gerador trifásico balanceado ligado em estrela, as três tensões de fase estão defasadas no tempo por 120° elétricos (2π/3 radianos).",
        "Demonstração matemática da relação entre linha e fase: a diferença vetorial entre dois fasores de mesma amplitude U_fase defasados de 120° resulta em: U_linha = 2 · U_fase · sen(60°) = √3 · U_fase. Portanto: U_fase = 220 V / √3 ≈ 220 / 1,73205 ≈ 127,02 V, explicando por que redes trifásicas industriais e residenciais fornecem simultaneamente 127 V (fase-neutro) e 220 V (fase-fase)."
    ),
    (
        "Considere um circuito que contém um resistor de R = 10 Ω e um capacitor descarregado de capacitância C = 100 μF (100 × 10⁻⁶ F) conectados em série com uma bateria ideal de E = 12 V e uma chave inicialmente aberta. No instante exato t = 0 em que a chave é fechada, qual é a corrente inicial no circuito e qual será a corrente após um longo tempo de transição (t → ∞)?",
        [
            "No instante t = 0 a corrente inicial é de 1,2 A (o capacitor descarregado atua como um curto-circuito temporário); após longo tempo (t → ∞), a corrente torna-se estritamente nula (o capacitor carregado atua como um circuito aberto com d.d.p. de 12 V).",
            "No instante t = 0 a corrente é zero e após longo tempo ela atinge 120 A.",
            "A corrente é constante e igual a 12 A durante todo o tempo de funcionamento do circuito.",
            "O capacitor explode no instante t = 0 destruindo o resistor de 10 Ω por calor estático.",
            "A corrente inverte o seu sentido a cada segundo gerando luz visível no interior das placas do capacitor."
        ],
        "A",
        "Análise do regime transitório de carga de um circuito RC série: a equação diferencial de malha é E = R·i(t) + q(t)/C. No instante t = 0⁺, como o capacitor está inicialmente descarregado (q(0) = 0), a d.d.p. sobre ele é nula (U_C = 0). Pela Lei das Malhas: E = R·i(0) + 0 ⇒ i(0) = E / R = 12 V / 10 Ω = 1,2 A.",
        "Comportamento assintótico em regime permanente de corrente contínua: conforme o capacitor acumula carga eletrostática, a d.d.p. entre suas placas cresce exponencialmente (U_C(t) = E·(1 - e^(-t/RC))). Quando atinge o regime estacionário (t >> 5RC = 5 ms), U_C = E = 12 V; logo, a d.d.p. sobre o resistor é nula e a corrente cessa por completo (i(∞) = 0), atuando o capacitor carregado como uma barreira que bloqueia corrente contínua."
    ),
    (
        "Um chuveiro elétrico monofásico de potência nominal P = 6.600 W opera em tensão de 220 V. O circuito exclusivo desse chuveiro possui comprimento de L = 20 metros (cabo de cobre com ida e volta de 40 metros no total). Para garantir que a queda de tensão na fiação não ultrapasse o limite regulamentar estrito de 2% estipulado pela NBR 5410, qual deve ser a seção transversal mínima (bitola) do condutor de cobre a ser especificada no projeto (adotar resistividade do cobre ρ = 1,72 × 10⁻⁸ Ω·m)?",
        [
            "A bitola mínima teórica é de aproximadamente 4,7 mm² (exigindo a especificação comercial padronizada de 6,0 mm² para atender rigorosamente à norma e evitar sobreaquecimento).",
            "Um fio de bitola fina de 0,5 mm² é plenamente suficiente para transportar os 30 A sem aquecer.",
            "A bitola do cabo deve ser de 50 mm² para suportar a pressão mecânica da água do chuveiro.",
            "A seção transversal não afeta a queda de tensão quando a voltagem é de 220 V.",
            "O condutor pode ser de plástico flexível de 1,0 mm² desde que o disjuntor seja de 100 A."
        ],
        "A",
        "Cálculo da corrente nominal do circuito: I = P / U = 6.600 W / 220 V = 30 A. Limite de queda de tensão estipulado pela norma: ΔU_max = 2% de 220 V = 0,02 × 220 V = 4,4 V.",
        "Dimensionamento pela Segunda Lei de Ohm: ΔU = R_cabo · I = (ρ · L_total / A) · I. Isolando a área da seção transversal A: A_min = (ρ · L_total · I) / ΔU_max = (1,72 × 10⁻⁸ Ω·m × 40 m × 30 A) / 4,4 V = 2,064 × 10⁻⁵ / 4,4 ≈ 4,69 × 10⁻⁶ m² = 4,69 mm². Como o calibre comercial imediatamente superior padronizado pela ABNT é de 6,0 mm² (e o cabo de 4,0 mm² violaria o limite de 2%), especifica-se o condutor de 6,0 mm²."
    ),
    (
        "A Lei de Joule expressa matematicamente a conversão irreversível de energia elétrica em energia térmica quando portadores de carga colidem contra os átomos da rede cristalina de um condutor: Q = R · I² · Δt. Em um aquecedor resistivo imerso em água, a corrente elétrica que o atravessa é triplicada (I' = 3·I), mantendo-se a resistência R e o intervalo de tempo Δt constantes. Como varia a quantidade de calor dissipada por esse aquecedor?",
        [
            "O calor dissipado multiplica-se por 9 (aumenta nove vezes, pois o efeito Joule varia com o quadrado da intensidade da corrente elétrica: Q' = R · (3I)² · Δt = 9 · Q).",
            "O calor dissipado triplica proporcionalmente à corrente elétrica (Q' = 3 · Q).",
            "O calor dissipado diminui para um terço do valor original devido ao resfriamento da água.",
            "O calor gerado cai para zero porque a corrente excessiva paralisa as colisões atômicas.",
            "O calor multiplica-se por 27 de acordo com a expansão cúbica dos elétrons livres."
        ],
        "A",
        "Demonstração analítica da dependência quadrática da dissipação térmica na Lei de Joule: a potência térmica é P = R·I². Ao multiplicar a corrente por um fator k = 3, a nova potência será P' = R·(3I)² = 9·R·I² = 9·P.",
        "Consequência prática em sistemas de potência: multiplicando a potência por 9 para o mesmo tempo Δt, a energia térmica total dissipada multiplica-se por 9 (Q' = 9Q), o que elucida por que sobrecorrentes acidentais moderadas provocam elevações térmicas brutais e catastróficas em condutores elétricos subdimensionados."
    ),
    (
        "Em um circuito em ponte assimétrico alimentado por uma bateria de 24 V, as correntes nos ramos são determinadas pelo Método das Correntes de Malha de Maxwell (análise nodal e matricial). O sistema de equações lineares obtido a partir da Lei das Malhas de Kirchhoff é:\nEquação 1: 8·I_A - 3·I_B = 24\nEquação 2: -3·I_A + 7·I_B = 0\nQuais são os valores numéricos exatos das correntes de malha I_A e I_B que satisfazem o equilíbrio desse circuito?",
        [
            "I_A = 3,55 A e I_B = 1,52 A (aproximadamente, resolvendo o sistema linear por determinantes ou substituição: I_A = 168/47 A e I_B = 72/47 A).",
            "I_A = 1,0 A e I_B = 2,0 A.",
            "I_A = 8,0 A e I_B = 7,0 A.",
            "I_A = 0,5 A e I_B = 0,5 A.",
            "I_A = 24,0 A e I_B = 0 A."
        ],
        "A",
        "Resolução algébrica do sistema linear 2x2 pela Regra de Cramer: Matriz dos coeficientes M = [[8, -3], [-3, 7]]. Determinante principal det(M) = (8 × 7) - (-3 × -3) = 56 - 9 = 47.",
        "Cálculo das correntes de malha: det(M_A) = (24 × 7) - (0 × -3) = 168 ⇒ I_A = 168 / 47 ≈ 3,574 A. det(M_B) = (8 × 0) - (-3 × 24) = 72 ⇒ I_B = 72 / 47 ≈ 1,532 A, validando o rigor matemático da aplicação das leis fundamentais de Kirchhoff em topologias planares de circuitos elétricos."
    ),
    (
        "Um resistor não ôhmico semicondutor (como um varistor de óxido metálico - MOV, utilizado em dispositivos de proteção contra surtos elétricos DPS) apresenta um comportamento de resistência fortemente não linear: para tensões nominais da rede (< 175 V) sua resistência elétrica é gigantesca (> 10 MΩ), mas sob picos transitórios de sobretensão causados por raios (> 275 V) sua resistência colapsa em nanossegundos para frações de ohm (R < 1 Ω). Qual é a função desse comportamento não linear no desvio de surtos de tensão?",
        [
            "Em condições normais de operação ele permanece inativo sem drenar corrente da rede; ao ocorrer uma sobretensão transitória provocada por descarga atmosférica, ele conduz imediatamente a onda de corrente de surto para o aterramento, limitando a voltagem sobre os eletrodomésticos sensíveis conectados à instalação.",
            "Ele armazena a eletricidade do raio para acender as lâmpadas da casa durante o mês inteiro.",
            "Ele converte o raio em água doce destilada que enche a caixa d'água da residência.",
            "Ele desliga a usina hidrelétrica municipal antes que o raio atinja o solo do bairro.",
            "Ele transforma a fiação da casa em fibra óptica imune a qualquer tipo de eletricidade."
        ],
        "A",
        "Caracterização físico-química dos varistores não lineares (efeito de tunelamento quântico em contornos de grãos de ZnO): sob regime de tensão nominal contínua ou alternada de trabalho, as barreiras de potencial nos contornos de grão impedem a condução de portadores, conferindo resistência elevadíssima (estado de alta impedância, corrente de fuga < 1 μA).",
        "Atuação como grampeador de tensão (clamping voltage): quando uma onda de surto induzida por descarga atmosférica (pulso 8/20 μs de alta energia) ultrapassa a tensão de disparo do varistor, as barreiras de potencial colapsam por efeito de campo elétrico intenso; a resistência cai para centésimos de ohm, derivando milhares de ampères para o fio terra em nanossegundos e mantendo a d.d.p. residual sobre a carga abaixo do nível de suportabilidade dielétrica dos aparelhos eletrônicos."
    ),
    (
        "Em um circuito que opera sob corrente alternada senoidal, conecta-se uma carga com impedância complexa Z = R + j·X_L, onde R = 4 Ω é a resistência ôhmica pura e X_L = 3 Ω é a reatância indutiva devida à bobina de um motor elétrico. Qual é o módulo da impedância total (|Z|) desse circuito e qual é o Fator de Potência (cos φ) da carga?",
        [
            "O módulo da impedância total é |Z| = 5 Ω e o Fator de Potência é cos φ = 0,8 (indutivo).",
            "O módulo da impedância é |Z| = 7 Ω e o Fator de Potência é cos φ = 1,0.",
            "O módulo da impedância é |Z| = 1 Ω e o Fator de Potência é cos φ = 0,5.",
            "O módulo da impedância é |Z| = 12 Ω e o Fator de Potência é cos φ = 0,2.",
            "A impedância é puramente nula porque resistores e indutores se anulam no plano complexo."
        ],
        "A",
        "Cálculo fasorial no plano complexo da impedância: em circuitos RL em série, a tensão na resistência está em fase com a corrente e a tensão no indutor está adiantada em 90° elétricos (+j). O módulo da impedância é dado pelo Teorema de Pitágoras: |Z| = √(R² + X_L²) = √(4² + 3²) = √(16 + 9) = √25 = 5 Ω.",
        "Determinação do Fator de Potência: o fator de potência expressa a razão entre a resistência ativa e o módulo da impedância total: cos φ = R / |Z| = 4 / 5 = 0,8. Como a reatância é indutiva (corrente atrasada em relação à tensão), o fator de potência é 0,8 indutivo, indicando que 80% da potência aparente entregue pela fonte é convertida em trabalho útil mecânico/térmico (potência ativa em Watts) e 20% é potência reativa (VAr) oscilante de magnetização."
    ),
    (
        "Por que a NBR 5410 proíbe terminantemente a instalação de interruptores monopolares no condutor neutro de um circuito de iluminação, exigindo que o seccionamento da chave ocorra obrigatoriamente no condutor fase?",
        [
            "Porque se o interruptor seccionar o neutro, a lâmpada apagará, mas o soquete continuará permanentemente energizado com o potencial de 127 V da fase; se uma pessoa for trocar a lâmpada apagada e tocar no casquilho metálico, tomará um choque elétrico grave contra o solo.",
            "Porque o neutro conduz corrente contínua e a fase conduz ondas sonoras de rádio.",
            "Porque os elétrons do neutro explodem quando entram em contato com interruptores de plástico.",
            "Porque cortar o neutro aumenta a conta de luz da residência em quinhentos por cento.",
            "Porque o condutor neutro não possui fios de cobre no seu interior, sendo apenas um tubo de ar."
        ],
        "A",
        "Fundamentação de segurança intrínseca em instalações elétricas: o neutro é aterrado na entrada de serviço da distribuidora e possui potencial eletrostático próximo de zero em relação à terra (V_neutro ≈ 0 V), enquanto o condutor fase oscila em alta voltagem (V_fase = 127 V ou 220 V).",
        "Análise do risco de choque na manutenção: ao abrir o circuito no condutor fase, toda a fiação à jusante do interruptor e o bocal da lâmpada ficam com potencial nulo (desenergizados), permitindo a troca segura da lâmpada. Se a chave cortasse o neutro, o circuito ficaria aberto e a lâmpada não acenderia, mas o potencial de 127 V continuaria presente no bocal, criando uma armadilha invisível e letal para o usuário desavisado."
    ),
    (
        "Um técnico de bancada analisa o funcionamento de um divisor de tensão formado por dois resistores em série, R₁ = 8 kΩ (8.000 Ω) e R₂ = 4 kΩ (4.000 Ω), alimentados por uma fonte de U = 24 V. Deseja-se extrair a tensão sobre o resistor R₂. Contudo, ao conectar um voltímetro real de resistência interna finita R_v = 12 kΩ em paralelo com R₂, qual será a leitura real exibida pelo instrumento e por que ela difere da tensão teórica sem o instrumento?",
        [
            "A tensão teórica sem o voltímetro é de 8,0 V; com o voltímetro conectado, o paralelo entre R₂ e R_v resulta em 3 kΩ, fazendo a tensão medida cair para 6,55 V devido ao efeito de carga (loading effect) introduzido pelo instrumento.",
            "A leitura será de 24 V porque o voltímetro anula a resistência de R₁.",
            "A leitura será de zero volts porque o resistor R₂ queima na presença do medidor.",
            "A tensão lida será de 12 V porque voltímetros dividem a voltagem da fonte ao meio.",
            "O instrumento exibirá 16 V porque a resistência interna atrai cargas positivas adicionais."
        ],
        "A",
        "Cálculo da tensão teórica a vazio (circuito aberto sem o medidor): pelo divisor de tensão ideal: U_teorica = U · R₂ / (R₁ + R₂) = 24 V × 4 kΩ / (8 kΩ + 4 kΩ) = 24 × 4 / 12 = 8,0 V.",
        "Cálculo do efeito de carga real com voltímetro: ao ligar o voltímetro de 12 kΩ em paralelo com R₂ de 4 kΩ, a resistência do bloco inferior cai para: R_par = (4 × 12) / (4 + 12) = 48 / 16 = 3,0 kΩ. A nova resistência total do circuito passa a ser: R_total = 8 kΩ + 3 kΩ = 11 kΩ. A corrente no circuito torna-se: I = 24 V / 11 kΩ ≈ 2,182 mA. A tensão medida sobre o bloco pelo voltímetro será: U_lida = R_par × I = 3,0 kΩ × 2,1818 mA ≈ 6,55 V, demonstrando quantitativamente a perturbação sistemática que instrumentos de medição com impedância finita provocam sobre circuitos de alta impedância."
    ),
    (
        "Analise criticamente as duas asserções a seguir e a relação proposta entre elas:\nI. Em um circuito elétrico residencial contendo dez lâmpadas idênticas ligadas em paralelo, o ato de ligar ou desligar cinco dessas lâmpadas não altera o brilho ou a potência individual dissipada pelas lâmpadas que permanecem acesas.\nPORQUE\nII. Na associação em paralelo pura alimentada por uma fonte de tensão ideal, a diferença de potencial elétrico em cada ramo independente permanece constante e idêntica à tensão da fonte, de modo que a corrente em cada ramo depende exclusivamente da resistência do seu próprio receptor (I_k = U / R_k).\nA respeito dessas asserções, assinale a alternativa correta:",
        [
            "As asserções I e II são proposições verdadeiras, e a II é uma justificativa correta da I.",
            "A asserção I é uma proposição verdadeira, e a II é uma proposição falsa.",
            "A asserção I é uma proposição falsa, e a II é uma proposição verdadeira.",
            "As asserções I e II são proposições falsas sem comprovação na teoria de circuitos.",
            "As asserções I e II são proposições verdadeiras, mas a II não é uma justificativa correta da I."
        ],
        "A",
        "Avaliação do princípio da independência dos ramos paralelos: cada ramo paralelo conecta-se diretamente aos mesmos nós de alimentação da rede (barramentos de fase e neutro).",
        "Validação da justificativa causal: como a d.d.p. (U) é fixa nos terminais de cada lâmpada e sua resistência (R) é constante, a potência dissipada por cada lâmpada ativa (P = U² / R) permanece rigorosamente inalterada, independentemente de haver 1 ou 10 lâmpadas em paralelo no restante da residência, tornando a asserção II a justificativa teórica exata da asserção I."
    ),
    (
        "Em instalações elétricas industriais e comerciais de grande porte com transformadores próprios, a concessionária de energia exige a instalação de bancos de capacitores automáticos para a 'Correção do Fator de Potência', penalizando instalações que operem com fator de potência inferior a 0,92 (indutivo). Qual fundamentação eletrotécnica e econômica justifica essa exigência regulatória?",
        [
            "Cargas com baixo fator de potência demandam elevada corrente reativa que não realiza trabalho mecânico útil, sobrecarregando desnecessariamente geradores, transformadores e linhas de transmissão por perdas ôhmicas Joule (I²·R) e provocando quedas de tensão na rede de distribuição.",
            "O banco de capacitores queima o excesso de eletricidade transformando a corrente em vapor de água potável.",
            "A concessionária exige capacitores porque eles diminuem a rotação do eixo da Terra durante o verão.",
            "O baixo fator de potência faz com que a fiação de cobre se transforme em ferro magnético pesado.",
            "Capacitores são instalados exclusivamente para permitir a transmissão de programas de rádio comercial pelos postes."
        ],
        "A",
        "Diferenciação entre potência ativa (P em kW, que realiza trabalho mecânico e térmico útil) e potência reativa (Q em kVAr, necessária para criar os campos magnéticos oscilantes em motores de indução e reatores).",
        "Justificativa sistêmica da correção: quando o fator de potência é baixo, a potência aparente (S = √(P² + Q²)) cresce para entregar a mesma potência útil, obrigando a circulação de correntes mais elevadas nos cabos da concessionária. A instalação de bancos de capacitores em paralelo fornece a potência reativa capacitiva localmente no próprio cliente (anulando o efeito indutivo), reduzindo a corrente total drenada da rede, aliviando transformadores e minimizando perdas térmicas na rede pública."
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

    caminho_final = "content/fundamental-2/8-ano/ciencias/cap-02-circuitos-eletricos/ebooks/ef08ci02-exercicios.md"
    arquivo_temporario = "temp_draft.md"

    linhas = []
    linhas.append("---")
    linhas.append('série: "8º Ano"')
    linhas.append('disciplina: "Ciências"')
    linhas.append('unidade_temática: "Matéria e energia"')
    linhas.append('objeto_de_conhecimento: "Circuitos elétricos"')
    linhas.append("habilidades:")
    linhas.append('  - "EF08CI02"')
    linhas.append('ebook_fonte: "content/fundamental-2/8-ano/ciencias/cap-02-circuitos-eletricos/ebooks/ef08ci02.md"')
    linhas.append("total_exercicios: 60")
    linhas.append('distribuicao: "20 básicos, 20 intermediários, 20 difíceis"')
    linhas.append('nivel_dificuldade: "Gradual (Básico ao Difícil)"')
    linhas.append('tempo_estimado_resolucao: "120 minutos"')
    linhas.append('status_de_revisao: "Homologado"')
    linhas.append("palavras_chave:")
    linhas.append('  - "circuitos elétricos"')
    linhas.append('  - "corrente e tensão"')
    linhas.append('  - "leis de Ohm"')
    linhas.append('  - "associação em série e paralelo"')
    linhas.append('  - "instalações residenciais"')
    linhas.append('fonte_bibliografica: "Base Nacional Comum Curricular (MEC, 2018); NBR 5410: Instalações elétricas de baixa tensão (ABNT, 2004); Fundamentos de Física (Halliday et al., 2016); Física Conceitual (Hewitt, 2015); Física para Cientistas e Engenheiros (Tipler & Mosca, 2019)."')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios: Circuitos Elétricos (EF08CI02)\n")

    # Seção 1: Básicas
    linhas.append("## Nível Básico (Questões 01 a 20)\n")
    for i, (enunciado, alts, gab, resolucao) in enumerate(q_basicas, start=1):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF08CI02 | dificuldade: basico | objeto: Circuitos elétricos -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for letra, alt in zip(letras, alts):
            linhas.append(f"- ({letra}) {alt}")
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}). {resolucao}\n")

    # Seção 2: Intermediárias
    linhas.append("## Nível Intermediário (Questões 21 a 40)\n")
    for i, (enunciado, alts, gab, resolucao) in enumerate(q_intermediarias, start=21):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF08CI02 | dificuldade: intermediario | objeto: Circuitos elétricos -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for letra, alt in zip(letras, alts):
            linhas.append(f"- ({letra}) {alt}")
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}). {resolucao}\n")

    # Seção 3: Difíceis
    linhas.append("## Nível Difícil (Questões 41 a 60)\n")
    for i, (enunciado, alts, gab, etapa1, etapa2) in enumerate(q_dificeis, start=41):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF08CI02 | dificuldade: dificil | objeto: Circuitos elétricos -->")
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

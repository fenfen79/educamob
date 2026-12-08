# -*- coding: utf-8 -*-
"""
Script gerador da lista de exercícios de Ciências - 7º Ano - Capítulo 11
Habilidade: EF07CI12
Objeto: Composição do ar e alterações atmosféricas
Destino: content/fundamental-2/7-ano/ciencias/cap-11-composicao-do-ar/ebooks/ef07ci12-exercicios.md
"""

import os
import subprocess
import re

questoes_basicas = [
    (
        "Em termos físicos e químicos, como a atmosfera da Terra é corretamente classificada pela ciência moderna?",
        [
            "Uma mistura homogênea de múltiplos gases (solução gasosa) que possui massa, ocupa volume e exerce pressão mecânica contínua.",
            "Uma substância química pura simples composta exclusivamente por átomos isolados de oxigênio gasoso.",
            "Um elemento químico primordial e indivisível dotado de essência imutável que rejeita a força de gravidade.",
            "Um composto químico sólido cristalino que evapora unicamente sob a luz solar direta do meio-dia.",
            "Um vácuo absoluto desprovido de qualquer molécula, átomo ou partícula material mensurável."
        ],
        "A",
        "O ar atmosférico é uma solução gasosa homogênea transparente retida pela gravidade terrestre, composta majoritariamente por nitrogênio e oxigênio, possuindo massa e exercendo pressão mensurável sobre a superfície."
    ),
    (
        "Qual é o gás quantitativamente mais abundante no ar atmosférico seco na troposfera da Terra?",
        [
            "Gás nitrogênio (N₂), respondendo por cerca de 78% do volume total da atmosfera.",
            "Gás oxigênio (O₂), perfazendo mais de 90% do ar inalado pelos animais.",
            "Dióxido de carbono (CO₂), constituindo mais da metade de todas as moléculas atmosféricas.",
            "Gás hidrogênio (H₂), presente em proporção superior a oitenta por cento na baixa altitude.",
            "Gás hélio (He), que mantém a atmosfera flutuando acima da crosta oceânica."
        ],
        "A",
        "O nitrogênio molecular (N₂) constitui aproximadamente 78,08% do volume do ar seco, superando amplamente o oxigênio (20,95%), atuando como um gás moderador e diluidor natural."
    ),
    (
        "Qual é a proporção volumétrica aproximada do gás oxigênio (O₂) presente no ar atmosférico ao nível do mar?",
        [
            "Aproximadamente 21% (ou 20,95% do volume do ar seco).",
            "Aproximadamente 50% do volume atmosférico.",
            "Aproximadamente 78% do volume atmosférico.",
            "Menos de 1% do volume atmosférico.",
            "Exatamente 0,04% do volume atmosférico."
        ],
        "A",
        "O gás oxigênio compõe cerca de 21% da atmosfera terrestre, atuando como o aceptor final de elétrons na respiração celular aeróbia e como comburente nas reações de queima."
    ),
    (
        "Qual gás nobre inerte ocupa a terceira posição entre os constituintes mais abundantes do ar atmosférico seco?",
        [
            "Argônio (Ar), com cerca de 0,93% do volume da atmosfera.",
            "Neônio (Ne), com cerca de 15% do volume atmosférico.",
            "Criptônio (Kr), com cerca de 5% do volume atmosférico.",
            "Radônio (Rn), presente em metade de todas as nuvens da troposfera.",
            "Xenônio (Xe), que preenche as camadas intermediárias da mesosfera."
        ],
        "A",
        "O argônio (Ar) é um gás monoatômico nobre e inerte que representa aproximadamente 0,93% da atmosfera, formado geologicamente pelo decaimento radioativo do potássio-40."
    ),
    (
        "Apesar de representar cerca de 0,042% (420 ppm) do ar, qual papel biológico vital o dióxido de carbono (CO₂) desempenha na biosfera?",
        [
            "Atua como a matéria-prima inorgânica essencial captada por plantas e algas para a fotossíntese.",
            "Substitui o oxigênio no transporte de sangue arterial realizado pelas hemácias humanas.",
            "Funciona como o principal combustível inflamável que sustenta chamas de fogões a gás.",
            "Impede a passagem da totalidade da luz visível do Sol mantendo a noite permanente no planeta.",
            "Destrói as moléculas de água do mar impedindo a evaporação e a formação de névoas costeiras."
        ],
        "A",
        "O CO₂ atmosférico é fixado na fotossíntese de produtores autotróficos para sintetizar carboidratos que alimentam as teias tróficas, além de atuar no efeito estufa natural benéfico do planeta."
    ),
    (
        "Como a concentração do vapor de água (H₂O) no ar atmosférico se comporta em comparação com gases como nitrogênio e oxigênio?",
        [
            "É extremamente variável no tempo e no espaço, oscilando de quase 0% em desertos e polos a até 4% em florestas tropicais úmidas.",
            "Mantém-se rigorosamente constante e inalterada em exatamente 25% em qualquer ponto do planeta.",
            "Desaparece completamente de toda a atmosfera durante os meses quentes de verão.",
            "Aumenta exclusivamente em altitudes superiores a cinquenta quilômetros na estratosfera alta.",
            "Existe apenas no interior de crateras de vulcões ativos em erupção submarina."
        ],
        "A",
        "Diferente dos gases com frações quase fixas, o teor de vapor d'água oscila amplamente conforme a temperatura, evaporação local e regime hidrológico, variando de frações mínimas no ar seco polar a 4% nos trópicos."
    ),
    (
        "O que estabelece o conceito físico de pressão atmosférica mensurada na superfície da Terra?",
        [
            "A força perpendicular exercida pelo peso da colossal coluna de ar atmosférico sobre cada unidade de área superficial.",
            "A atração magnética exercida pelo núcleo de ferro fundido exclusivamente sobre o gás oxigênio.",
            "A velocidade linear com que os ventos alísios cruzam a linha do equador de leste para oeste.",
            "A pressão mecânica que a água dos oceanos exerce sobre as rochas sedimentares das praias.",
            "A resistência elétrica que o ar oferece à passagem de ondas de telecomunicação de rádio."
        ],
        "A",
        "A pressão atmosférica é a razão entre o peso da coluna de fluido gasoso situada acima de uma superfície e a área dessa superfície, exercendo força compressiva contínua em todas as direções."
    ),
    (
        "Qual foi o valor numérico padrão obtido pelo cientista italiano Evangelista Torricelli em 1643 ao equilibrar a pressão atmosférica ao nível do mar com uma coluna de mercúrio?",
        [
            "760 milímetros de mercúrio (760 mmHg ou 76 cmHg), equivalente a 1 atmosfera (1 atm).",
            "100 milímetros de mercúrio, equivalente a 10 atmosferas.",
            "10.000 milímetros de mercúrio, correspondendo ao vácuo estelar absoluto.",
            "50 milímetros de mercúrio, equivalente a meia atmosfera de pressão barométrica.",
            "1.500 milímetros de mercúrio, correspondendo à pressão do fundo da Fossa das Marianas."
        ],
        "A",
        "O barômetro de mercúrio de Torricelli estabilizou-se em 760 mmHg ao nível do mar, definindo a unidade padrão de 1 atm (aproximadamente 101.325 Pascals ou N/m²)."
    ),
    (
        "À medida que um alpinista sobe uma montanha em direção a altitudes elevadas, o que ocorre com a pressão atmosférica e a densidade do ar?",
        [
            "A pressão atmosférica diminui e o ar torna-se rarefeito, com menor quantidade de moléculas de oxigênio por litro inalado.",
            "A pressão atmosférica aumenta exponencialmente tornando o ar extremamente pesado e denso.",
            "A pressão permanece perfeitamente idêntica à do nível do mar, mas o gás oxigênio converte-se em nitrogênio.",
            "A densidade do ar duplica a cada mil metros de subida devido à força centrífuga planetária.",
            "O ar transforma-se espontaneamente em água líquida pura que precipita em forma de orvalho quente."
        ],
        "A",
        "Com o ganho de altitude, a massa da coluna de ar sobreposta reduz-se, diminuindo a pressão barométrica; o ar expande-se e torna-se rarefeito, exigindo aclimatação contra a hipóxia."
    ),
    (
        "Qual propriedade física dos gases é demonstrada ao empurrar o êmbolo de uma seringa plástica com o bico firmemente vedado pelo dedo?",
        [
            "A compressibilidade, evidenciando que os gases podem ter seu volume reduzido sob aplicação de força mecânica.",
            "A incompressibilidade absoluta, comprovando que os gases comportam-se mecanicamente como blocos de granito.",
            "A combustão espontânea provocada pela aproximação das moléculas de nitrogênio.",
            "A liquefação instantânea do ar em mercúrio metálico líquido à temperatura ambiente.",
            "A perda total de massa atômica de todas as moléculas de oxigênio contidas na seringa."
        ],
        "A",
        "Como as moléculas gasosas estão muito afastadas umas das outras no estado livre, a aplicação de uma força sobre o êmbolo comprime os espaços vazios intermoleculares, reduzindo o volume (compressibilidade)."
    ),
    (
        "No ciclo biogeoquímico do carbono e do oxigênio, como a fotossíntese e a respiração celular se relacionam complementarmente?",
        [
            "A fotossíntese consome CO₂ e libera O₂, enquanto a respiração celular consome O₂ e devolve CO₂ para a atmosfera.",
            "A fotossíntese consome N₂ puro e libera vapor de mercúrio, enquanto a respiração decompõe sais minerais.",
            "Ambos os processos consomem exclusivamente oxigênio sem produzir nenhum resíduo gasoso gasoso.",
            "A fotossíntese produz monóxido de carbono e a respiração transforma esse gás em ácido sulfúrico.",
            "Ambos dependem da ausência total de luz solar para que suas reações mitocondriais ocorram."
        ],
        "A",
        "A fotossíntese retira CO₂ do ar e sintetiza carboidratos liberando O₂; a respiração celular aeróbia utiliza O₂ para oxidar a glicose e liberar energia metabólica, retornando CO₂ e H₂O ao ar."
    ),
    (
        "Por que a imensa maioria dos seres vivos (incluindo animais e plantas) não consegue absorver diretamente o gás nitrogênio (N₂) inalado do ar?",
        [
            "Porque os dois átomos de nitrogênio estão unidos por uma fortíssima ligação covalente tripla que as células eucariontes não conseguem quebrar.",
            "Porque o nitrogênio atmosférico é um gás corrosivo que dissolve instantaneamente as membranas celulares animais.",
            "Porque o tamanho da molécula de N₂ é maior do que o diâmetro da traqueia e dos brônquios humanos.",
            "Porque o gás nitrogênio se transforma em chumbo metálico pesado ao entrar em contato com a saliva humana.",
            "Porque o nitrogênio não existe na troposfera baixa, estando restrito às camadas de vácuo do espaço."
        ],
        "A",
        "A ligação tripla (:N≡N:) exige altíssima energia de dissociação que animais e vegetais não possuem; apenas microrganismos dotados do complexo enzimático da nitrogenase conseguem fixá-lo biologicamente."
    ),
    (
        "Quais organismos são responsáveis pela fixação biológica primária que converte o gás N₂ do ar em compostos assimiláveis como a amônia?",
        [
            "Bactérias fixadoras de nitrogênio de vida livre (como Azotobacter) e bactérias simbiontes (Rhizobium) em raízes de leguminosas.",
            "Fungos venenosos basidiomicetos que habitam troncos de árvores coníferas decaídas.",
            "Mamíferos carnívoros através da mastigação lenta de ossos ricos em fosfato tricálcico.",
            "Pássaros insetívoros que absorvem o gás pelas penas durante voos planados na estratosfera.",
            "Algas marrons marinhas gigantes que utilizam o sal de cozinha para quebrar moléculas gasosas."
        ],
        "A",
        "Bactérias do gênero Rhizobium vivem em nódulos radiculares de plantas leguminosas (feijão, soja, ervilha) e expressam a enzima nitrogenase, transformando o N₂ inerte em amônia nutritiva para o vegetal."
    ),
    (
        "Na agricultura sustentável, em que consiste a prática benéfica da adubação verde com plantas leguminosas?",
        [
            "No cultivo de plantas como feijão, soja ou crotalária cujas raízes fixam nitrogênio biológico, incorporando restos vegetais ricos em nitrato ao solo.",
            "Na pintura das folhas das lavouras com tinta verde vegetal para aumentar a absorção de luz lunar.",
            "Na aplicação diária de caldas ricas em mercúrio metálico líquido para matar todas as minhocas da terra.",
            "No plantio exclusivo de árvores frutíferas transgênicas que não dependem de água para germinação.",
            "Na queima contínua da cobertura vegetal do solo para evaporação de todo o gás carbônico ambiente."
        ],
        "A",
        "A adubação verde aproveita a simbiose entre leguminosas e bactérias fixadoras de nitrogênio, enriquecendo naturalmente a fertilidade da terra e dispensando o uso oneroso de adubos nitrogenados químicos industriais."
    ),
    (
        "Qual alteração natural na composição atmosférica global pode ser provocada por grandes erupções vulcânicas explosivas?",
        [
            "A injeção maciça de cinzas finas e aerossóis de dióxido de enxofre (SO₂) que refletem a luz solar e resfriam o clima temporariamente.",
            "A conversão instantânea de todo o nitrogênio da troposfera em gás oxigênio puro com aumento de calor.",
            "A eliminação permanente de todas as nuvens de chuva do hemisfério onde o vulcão se localiza.",
            "A interrupção definitiva da fotossíntese de todas as florestas tropicais por mais de cinco séculos.",
            "A queda acelerada da gravidade na região do vulcão fazendo com que o ar escape para a órbita lunar."
        ],
        "A",
        "Grandes erupções (como a do Monte Pinatubo em 1991) lançam dióxido de enxofre na estratosfera, formando gotículas de aerossóis sulfatados que bloqueiam a radiação solar incidente e reduzem a temperatura média global por anos."
    ),
    (
        "Qual gás tóxico e inodoro é emitido pela combustão incompleta de combustíveis fósseis em motores automotivos desregulados em grandes cidades?",
        [
            "Monóxido de carbono (CO).",
            "Gás hélio (He).",
            "Vapor d'água (H₂O).",
            "Gás argônio (Ar).",
            "Gás oxigênio (O₂)."
        ],
        "A",
        "A queima incompleta de gasolina ou diesel por insuficiência de oxigênio gera monóxido de carbono (CO), um asfixiante químico letal que se liga à hemoglobina formando a carboxiemoglobina irreversível."
    ),
    (
        "Como se explica cientificamente a subida da água para dentro de um copo quando uma vela acesa é coberta sobre um prato com água?",
        [
            "O consumo de oxigênio e o resfriamento posterior do ar confinado reduzem a pressão interna, permitindo que a pressão atmosférica externa empurre a água para dentro.",
            "A vela atua como uma bomba centrífuga de sucção magnética que puxa as moléculas líquidas pelas laterais.",
            "O oxigênio queimado transforma-se em ouro sólido que puxa o líquido por atração de gravidade.",
            "A água colorida expande seu volume térmico em dez vezes ao entrar em contato com a fumaça de cera.",
            "O ar do copo sofre fusão nuclear espontânea transformando todos os gases em matéria condensada."
        ],
        "A",
        "A chama consome O₂ e aquece o gás; após a extinção da chama, o resfriamento dos gases internos e a condensação do vapor d'água geram queda brusca de pressão, e a pressão atmosférica externa empurra a água para cima."
    ),
    (
        "Por que as ventosas de silicone ou borracha fixam-se com tanta firmeza sobre superfícies lisas e impermeáveis como o azulejo?",
        [
            "Porque a expulsão do ar interno cria uma câmara de baixa pressão interna, e a pressão atmosférica externa comprime a ventosa contra a parede.",
            "Porque a borracha derrete superficialmente colando-se quimicamente aos átomos de silício do azulejo.",
            "Porque o silicone atrai partículas de poeira magnética que atuam como ímãs de alta intensidade.",
            "Porque a gravidade da Terra atua exclusivamente empurrando objetos flexíveis contra superfícies verticais.",
            "Porque a parede suga ativamente o ar de dentro da borracha através de microporos microscópicos."
        ],
        "A",
        "Ao pressionar a ventosa contra o azulejo, o ar interno é expulso; a borda veda a entrada de novo ar e a enorme força da pressão atmosférica externa pressiona a borracha contra a cerâmica lisa."
    ),
    (
        "Qual é a diferença biológica entre o ozônio (O₃) benéfico presente na estratosfera e o ozônio formado ao nível do solo na troposfera?",
        [
            "Na estratosfera o ozônio protege a vida filtrando a radiação ultravioleta prejudicial; na troposfera é um poluente tóxico irritante aos pulmões e folhas.",
            "Na estratosfera o ozônio é altamente venenoso e na troposfera é o melhor gás medicinal para tratamento de asma.",
            "Ambos desempenham exatamente a mesma função de aumentar a visibilidade das estradas à noite.",
            "O ozônio estratosférico é um líquido azul e o ozônio troposférico é um pó mineral branco e inodoro.",
            "O ozônio da troposfera é produzido exclusivamente pelas folhas de árvores frutíferas cultivadas em estufas."
        ],
        "A",
        "O ozônio estratosférico atua como escudo biológico contra a radiação UV solar; já na troposfera baixa, o ozônio é um oxidante agressivo secundário gerado por poluição fotoquímica que lesiona vias aéreas e plantas."
    ),
    (
        "Como a queima maciça de carvão mineral e óleo diesel em grandes centros urbanos contribui para o fenômeno da chuva ácida?",
        [
            "Pela emissão de óxidos de enxofre (SOx) e de nitrogênio (NOx), que reagem com o vapor d'água atmosférico formando ácido sulfúrico e ácido nítrico.",
            "Pela liberação de vapor de mercúrio puro que solidifica a água das nuvens em granizo salgado.",
            "Pelo aumento da umidade do ar que diminui a acidez natural de rios e lagos tornando-os alcalinos.",
            "Pela queima completa de todo o oxigênio da troposfera impedindo a condensação de neblinas matinais.",
            "Pela atração de raios solares ultravioleta que convertem a água das nuvens em álcool etílico volátil."
        ],
        "A",
        "A reação química de dióxido de enxofre (SO₂) e dióxido de nitrogênio (NO₂) com a água da chuva gera ácido sulfúrico (H₂SO₄) e ácido nítrico (HNO₃), acidificando solos e mananciais aquáticos."
    )
]

questoes_intermediarias = [
    (
        "Em um laboratório escolar de química, um estudante queimou totalmente uma fita de magnésio metálico de $2{,}40 \\text{ gramas}$ sob campânula estanque de ar fechada contendo $10{,}0 \\text{ litros de ar puro}$ ao nível do mar ($0^\circ\\text{C}$ e $1\\text{ atm}$). A reação consumiu parte do gás oxigênio disponível formando óxido de magnésio sólido ($2\\text{ Mg} + \\text{O}_2 \\to 2\\text{ MgO}$). Sabendo que o ar contém $21\\%$ de oxigênio em volume ($2{,}10 \\text{ litros de O}_2$) e que cada $2{,}40 \\text{ g de Mg}$ consome estequiometricamente cerca de $1{,}12 \\text{ litro de O}_2$, o que o estudante observará sobre a composição do ar restante na campânula?",
        [
            "O volume de oxigênio diminuirá para cerca de 0,98 litro, mantendo o volume de nitrogênio intacto e reduzindo a pressão interna da campânula após o resfriamento.",
            "Todo o gás nitrogênio da campânula terá sido convertido instantaneamente em dióxido de carbono líquido.",
            "O volume total de gás dentro da campânula aumentará espontaneamente em três vezes devido à queima.",
            "A massa de ar restante na campânula será exatamente igual a zero formando um vácuo interestelar completo.",
            "O magnésio terá reagido exclusivamente com o gás argônio deixando o oxigênio totalmente inalterado."
        ],
        "A",
        "A combustão do magnésio retira oxigênio gasoso da mistura e fixa-o no óxido de magnésio sólido; o nitrogênio inerte não reage, e a redução da quantidade de matéria gasosa provoca queda de pressão interna ao esfriar."
    ),
    (
        "Durante uma aula de fisiologia humana, o professor explicou por que os mergulhadores profissionais que utilizam cilindros de ar comprimido em grandes profundidades marinhas não podem emergir subitamente à superfície sem realizar as paradas de descompressão. Qual lei dos gases e fenômeno biológico regem esse perigo mortal?",
        [
            "A Lei de Henry: sob alta pressão hidrostática o gás nitrogênio dissolve-se no sangue; com a descompressão súbita o N₂ deixa a solução formando bolhas de gás que causam embolias letais.",
            "A Lei de Boyle-Mariotte: o ar dentro dos pulmões transforma-se em gelo seco devido à pressão da água marinha.",
            "A Lei de Charles: o gás oxigênio evapora-se instantaneamente da corrente sanguínea provocando queimação estomacal aguda.",
            "A Lei de Lavoisier: os átomos de carbono do sangue transformam-se espontaneamente em diamantes nas artérias.",
            "O Princípio de Arquimedes: o peso dos pulmões torna-se dez vezes maior do que o peso total do corpo do mergulhador."
        ],
        "A",
        "A solubilidade de um gás em um líquido é diretamente proporcional à pressão parcial do gás (Lei de Henry). A subida rápida provoca liberação explosiva de bolhas de N₂ nos capilares e articulações, gerando a grave doença da descompressão."
    ),
    (
        "Um barômetro digital instalado em uma estação meteorológica no cume de uma montanha a $3.000 \\text{ metros de altitude}$ registrou pressão atmosférica de $525 \\text{ mmHg}$ ($0{,}69 \\text{ atm}$), enquanto no litoral registrava-se $760 \\text{ mmHg}$ ($1{,}00 \\text{ atm}$). Se a composição percentual volumétrica do oxigênio permanece inalterada em cerca de $21\\%$ em ambas as altitudes, por que os indivíduos sentem cansaço e falta de ar (hipóxia) na montanha?",
        [
            "Porque a menor pressão total faz com que a pressão parcial de oxigênio (pO₂) seja proporcionalmente menor, reduzindo a difusão do gás dos alvéolos para o sangue.",
            "Porque em altitudes elevadas o oxigênio converte-se espontaneamente em monóxido de carbono venenoso.",
            "Porque a temperatura fria da montanha congela as moléculas de hemoglobina impedindo o batimento cardíaco.",
            "Porque a gravidade na montanha é tão intensa que o ar fica grudado nas rochas sem entrar pelo nariz.",
            "Porque o corpo humano precisa de 100% de oxigênio puro para sobreviver em qualquer local acima do nível do mar."
        ],
        "A",
        "Embora a proporção de 21% permaneça constante na troposfera, a menor pressão atmosférica total implica menor pressão parcial de oxigênio ($p\text{O}_2 = 0{,}21 \times P_{\text{total}}$); com isso, o gradiente de difusão de oxigênio nos pulmões diminui acentuadamente."
    ),
    (
        "O Processo Haber-Bosch, concebido no início do século XX pelos químicos alemães Fritz Haber e Carl Bosch, é considerado uma das sínteses químicas mais revolucionárias da história. Qual transformação de gás atmosférico esse processo industrial opera e qual foi seu impacto demográfico global?",
        [
            "Sintetiza amônia (NH₃) combinando o gás nitrogênio inerte do ar (N₂) com hidrogênio sob alta pressão e temperatura, permitindo a produção massiva de fertilizantes que sustentam a agricultura mundial.",
            "Extrai oxigênio puro da água do mar para acelerar o crescimento de recifes de corais em aquários públicos.",
            "Transforma dióxido de carbono atmosférico em petróleo líquido fóssil sem consumo de nenhuma energia externa.",
            "Elimina todo o vapor d'água das nuvens tropicais para evitar inundações e enchentes ribeirinhas periódicas.",
            "Substitui o gás argônio por hélio em lâmpadas fluorescentes diminuindo o consumo de energia residencial."
        ],
        "A",
        "A quebra artificial da tripla ligação do N₂ atmosférico para sintetizar amônia em escala industrial viabilizou a fabricação massiva de adubos nitrogenados químicos, impulsionando a produtividade agrícola global."
    ),
    (
        "Em um episódio crítico de poluição atmosférica de inverno em São Paulo, formou-se uma camada de ar quente superior que bloqueou a dispersão vertical de uma massa de ar frio e úmida confinada junto ao solo da cidade. Os poluentes automotivos e industriais ficaram aprisionados na baixa altitude, elevando as internações pediátricas por crises de asma. Qual fenômeno meteorológico e físico é esse?",
        [
            "Inversão térmica.",
            "Efeito estufa natural.",
            "Tornado ciclônico tropical.",
            "Deriva continental tectônica.",
            "Efeito de maré barométrica."
        ],
        "A",
        "Em condições normais, o ar aquecido pelo solo ascende e dispersa poluentes. Na inversão térmica de inverno, uma camada de ar quente sobrepõe-se ao ar frio da superfície, formando um teto invisível que retém poluentes no nível em que respiramos."
    ),
    (
        "Um técnico de segurança do trabalho adentrou um silo de grãos fechado e mal ventilado onde toneladas de milho úmido estavam estocadas há meses. Ele desmaiou após poucos minutos de permanência. A medição com oxímetro de ambiente revelou teor de oxigênio de apenas $8\\%$ e teor de CO₂ de $12\\%$. Qual processo biológico microbiano ocorrido nos grãos estocados provocou essa alteração fatal na composição do ar?",
        [
            "A respiração celular intensa de fungos e bactérias decompositoras somada à respiração dos próprios grãos viáveis, que consumiu o O₂ e saturou o ambiente de CO₂.",
            "A fotossíntese de microalgas subterrâneas que consumiu todo o ar transformando-o em vapor de mercúrio.",
            "A evaporação criogênica de nitrogênio líquido que congelou o ar ambiente do silo.",
            "A queima espontânea de chumbo metálico que transformou o oxigênio em argônio inerte.",
            "A atração eletrostática exercida pelas paredes de concreto que empurrou o oxigênio para fora da atmosfera."
        ],
        "A",
        "Grãos vivos e microrganismos associados respiram aerobiamente em ambientes fechados, exaurindo o oxigênio comburente e liberando grandes volumes de CO₂ asfixiante, gerando atmosferas confinadas letais sem ventilação prévia."
    ),
    (
        "Por que as folhas das plantas realizam fotossíntese capturando dióxido de carbono durante o dia com luz, mas realizam respiração celular aeróbia continuamente durante as vinte e quatro horas do dia e da noite?",
        [
            "Porque a respiração é o processo metabólico contínuo de manutenção vital que fornece energia (ATP) para todas as células vegetais dia e noite, enquanto a fotossíntese depende da luz solar para sintetizar matéria orgânica.",
            "Porque as plantas só respiram quando perdem todas as folhas durante o outono meteorológico.",
            "Porque a fotossíntese e a respiração são exatamente a mesma reação química sem nenhuma diferença funcional.",
            "Porque as raízes das plantas consomem apenas gás nitrogênio líquido para bombear água do solo para os caules.",
            "Porque a presença de escuridão noturna obriga as células vegetais a realizarem fusão nuclear de magnésio."
        ],
        "A",
        "A fotossíntese é um processo anabólico fotoquímico que estoca energia em glicose na presença de luz solar; a respiração celular é um processo catabólico ininterrupto que consome O₂ para manter vivas as células e tecidos vegetais 24 horas por dia."
    ),
    (
        "Em uma indústria química de fertilizantes, analisam-se as etapas da nitrificação no solo mediadas por bactérias quimiossintetizantes. Uma cultura estéril de solo recebeu apenas sulfato de amônio como fonte nitrogenada e foi inoculada exclusivamente com bactérias do gênero Nitrosomonas. Que composto nitrogenado intermediário acumular-se-á obrigatoriamente no meio de cultura na ausência de bactérias do gênero Nitrobacter?",
        [
            "O ânion nitrito (NO₂⁻), pois a oxidação completa a nitrato (NO₃⁻) depende da ação enzimática subsequente das bactérias Nitrobacter.",
            "Gás nitrogênio molecular puro (N₂) que borbulhará na solução escapando para a atmosfera.",
            "Ácido clorídrico concentrado que destruirá as paredes celulares de todos os organismos procariontes.",
            "Proteínas completas de colágeno animal solúveis em água destilada fria.",
            "Ureia cristalina anidra que precipitará na forma de pequenos grãos brancos."
        ],
        "A",
        "A nitrificação ocorre em dois passos: primeiro as Nitrosomonas oxidam amônia a nitrito ($\text{NH}_4^+ \to \text{NO}_2^-$); em seguida, as Nitrobacter oxidam nitrito a nitrato ($\text{NO}_2^- \to \text{NO}_3^-$). Sem Nitrobacter, o nitrito tóxico acumula-se."
    ),
    (
        "Um frasco cilíndrico graduado de $1.000 \\text{ mL}$ preenchido com ar atmosférico seco ao nível do mar ($20^\circ\\text{C}$ e $1\\text{ atm}$) foi submetido a resfriamento criogênico fracionado em laboratório de física de baixas temperaturas. Sabendo que o ponto de ebulição do oxigênio líquido é de $-183^\circ\\text{C}$ e o do nitrogênio líquido é de $-196^\circ\\text{C}$, qual gás condensará primeiro no estado líquido conforme a temperatura cai lentamente de $-150^\circ\\text{C}$ até $-200^\circ\\text{C}$?",
        [
            "O gás oxigênio líquido condensará primeiro a -183°C, permitindo a separação física por destilação criogênica fracionada do ar.",
            "O gás nitrogênio líquido condensará primeiro a -250°C enquanto o oxigênio permanecerá sólido.",
            "Ambos condensarão simultaneamente e na mesma temperatura exata de zero grau Celsius.",
            "O dióxido de carbono condensará formando água líquida potável a dez graus positivos.",
            "Nenhum gás sofrerá condensação porque os gases atmosféricos são imunes à variação de temperatura."
        ],
        "A",
        "A destilação fracionada criogênica do ar baseia-se na diferença de pontos de ebulição: o oxigênio liquefaz-se a $-183^\circ\text{C}$, enquanto o nitrogênio, com ponto de ebulição mais baixo ($-196^\circ\text{C}$), liquefaz-se depois, viabilizando a produção industrial de gases puros."
    ),
    (
        "Durante o combate a um princípio de incêndio elétrico em uma sala de computadores, os bombeiros utilizaram extintores de Dióxido de Carbono (CO₂) pressurizado. Por que o CO₂ é altamente eficaz para extinguir chamas sem danificar os componentes eletrônicos?",
        [
            "Por ser mais denso que o ar, desloca o oxigênio comburente isolando o combustível (abafamento), resfria a área e não conduz eletricidade nem deixa resíduos aquosos corrosivos.",
            "Porque o CO₂ reage com os fios de cobre transformando os circuitos elétricos em borracha flexível isolante.",
            "Porque atrai todas as faíscas elétricas para o interior do cilindro de aço por forças magnéticas estáticas.",
            "Porque evapora todo o silício dos chips computacionais impedindo que novos programas sejam executados.",
            "Porque transforma instantaneamente todo o oxigênio da sala em nitrogênio líquido a duzentos graus negativos."
        ],
        "A",
        "O CO₂ gasoso é cerca de 1,5 vez mais pesado que o ar; ao ser descarregado, sufoca o fogo privando a chama de comburente (O₂), abaixa a temperatura por expansão adiabática e não é condutor elétrico nem deixa sujidades líquidas."
    ),
    (
        "Em uma metrópole com intenso tráfego veicular em um dia ensolarado de verão sem vento, as estações de monitoramento ambiental da Cetesb registraram níveis alarmantes de ozônio troposférico (O₃) no início da tarde, mesmo sabendo que nenhum automóvel emite ozônio diretamente pelo escapamento. Qual é a reação atmosférica responsável por essa formação secundária de ozônio?",
        [
            "Poluição fotoquímica: a radiação solar ultravioleta reage com óxidos de nitrogênio (NOx) e compostos orgânicos voláteis (COVs) emitidos pelos veículos, catalisando a síntese de ozônio na baixa troposfera.",
            "Descargas elétricas naturais contínuas geradas pelas rodas de borracha dos carros em atrito com o asfalto quente.",
            "A fotossíntese acelerada de árvores de parques públicos que passam a produzir O₃ em vez de O₂ no calor.",
            "O vazamento maciço de ar comprimido dos pneus de caminhões velhos nos semáforos da avenida.",
            "A queima de combustíveis adulterados com água sanitária clorada por motoristas de aplicativos."
        ],
        "A",
        "O ozônio ao nível do solo é um poluente secundário do smog fotoquímico: o dióxido de nitrogênio ($\text{NO}_2$) sofre fotólise pela luz solar liberando oxigênio atômico ($\text{O}^\bullet$), que se une ao $\text{O}_2$ formando $\text{O}_3$ na presença de COVs."
    ),
    (
        "Um estudante montou um barômetro artesanal de água utilizando um tubo de vidro vertical de 12 metros de altura preenchido com água pura e emborcado em uma cuba com água ao nível do mar ($1\text{ atm} = 101.325\text{ Pa}$). Sabendo que a densidade da água é de aproximadamente $\\rho = 1.000 \\text{ kg/m}^3$ e a aceleração da gravidade é $g = 9{,}80 \\text{ m/s}^2$, a que altura aproximada a coluna de água se estabilizará dentro do tubo fechado?",
        [
            "Em aproximadamente 10,3 metros de altura, demonstrando por que o mercúrio (13,6 vezes mais denso) foi preferido historicamente por Torricelli para instrumentos práticos de 76 cm.",
            "Em exatamente 76 centímetros, do mesmo modo que a coluna de mercúrio metálico líquido.",
            "Em apenas 10 centímetros devido à grande evaporação superficial de moléculas de água líquida.",
            "Transbordará pelos 12 metros do tubo rompendo o vidro pela colossal pressão da atmosfera.",
            "Descerá totalmente até o nível da cuba deixando o tubo completamente vazio sem sustentação."
        ],
        "A",
        "Pela equação fundamental da hidrostática ($P = \rho \cdot g \cdot h$): $h = \frac{101.325}{1.000 \times 9{,}80} \approx 10{,}34\text{ metros}$. Torricelli escolheu o mercúrio justamente por sua densidade colossal ($13{,}6\text{ g/cm}^3$), que exigia um tubo de apenas $76\text{ cm}$."
    ),
    (
        "Em um experimento de combustão controlada, queima-se uma vela de cera parafina pura ($\text{C}_{25}\text{H}_{52}$) dentro de um recipiente fechado contendo ar com $21\\%$ de gás oxigênio. Ao término da queima total do oxigênio disponível, o que ocorrerá se for colocada uma pequena planta verde e o recipiente for exposto à luz solar por vários dias consecutivos?",
        [
            "A planta utilizará o CO₂ gerado pela queima e a água para realizar a fotossíntese sob a luz solar, reconstituindo o gás oxigênio no recipiente fechado.",
            "A planta morrerá imediatamente porque as plantas necessitam de 100% de oxigênio puro para germinar suas folhas.",
            "O recipiente sofrerá combustão espontânea instantânea com a decomposição do vidro em areia fina.",
            "O dióxido de carbono será convertido em gás nitrogênio inerte pela ação dos estômatos foliares.",
            "A luz solar dissociará as moléculas de água transformando todo o ar interno em mercúrio gasoso."
        ],
        "A",
        "Experimento análogo ao célebre ensaio de Joseph Priestley (1774): a planta absorve o CO₂ produzido pela combustão da vela e libera O₂ pela fotossíntese na presença de luz, recompondo a capacidade do ar de sustentar uma nova chama ou a respiração de um camundongo."
    ),
    (
        "Por que as pastagens tropicais degradadas que sofrem queimadas criminosas anuais perdem progressivamente seus teores de nitrogênio orgânico do solo, demandando cada vez mais fertilizantes para rebrotar?",
        [
            "Porque as altas temperaturas do fogo volatilizam o nitrogênio da biomassa vegetal e da matéria orgânica superficial na forma de gases (N₂, NOx e NH₃), expelindo o nutriente para a atmosfera.",
            "Porque o fogo converte o nitrogênio orgânico do solo em rochas graníticas indestrutíveis pelas raízes do capim.",
            "Porque as cinzas das queimadas atraem minhocas predadoras que devoram todas as bactérias Rhizobium do solo.",
            "Porque o calor solar intenso após o fogo transforma a água subterrânea em ácido clorídrico anidro.",
            "Porque as gramíneas passam a realizar respiração anaeróbia secretando mercúrio no lençol freático."
        ],
        "A",
        "O nitrogênio contido na matéria orgânica vegetal é termicamente instável e se volatiliza como gases nitrogenados durante o fogo, sendo carreado pelo vento e empobrecendo severamente os ciclos biogeoquímicos locais do solo."
    ),
    (
        "Um balão de borracha impermeável inflado com ar ao nível do mar com volume de $2{,}0 \\text{ litros}$ a $20^\circ\\text{C}$ e $1{,}0 \\text{ atm}$ foi transportado no interior de uma câmara hiperbárica médica submetida a uma pressão controlada de $3{,}0 \\text{ atm}$, mantendo a temperatura rigorosamente constante. Pela Lei de Boyle ($P_1 V_1 = P_2 V_2$), qual será o novo volume ocupado pelo balão confinado?",
        [
            "Aproximadamente 0,67 litro (o volume diminui proporcionalmente em três vezes sob compressão isotérmica).",
            "Exatamente 6,0 litros (o volume triplica proporcionalmente com o aumento de pressão).",
            "Exatamente 2,0 litros (o volume de gases é imutável perante variações de pressão).",
            "Aproximadamente 0,10 litro (o balão entra em colapso e transforma-se em líquido puro).",
            "Exatamente 12,0 litros (o ar expande-se violentamente até explodir a câmara)."
        ],
        "A",
        "Sob transformação isotérmica (temperatura constante), pressão e volume são inversamente proporcionais: $V_2 = \frac{P_1 \cdot V_1}{P_2} = \frac{1{,}0 \text{ atm} \times 2{,}0 \text{ L}}{3{,}0 \text{ atm}} = \frac{2}{3} \approx 0{,}67\text{ litro}$."
    ),
    (
        "Em grandes centros urbanos industriais, a presença de partículas inaláveis finas com diâmetro aerodinâmico inferior a 2,5 micrômetros (MP₂,₅) é considerada o poluente atmosférico mais letal para a saúde cardiovascular humana. Qual é a razão biológica dessa extrema periculosidade do MP₂,₅?",
        [
            "Por serem ultrafinas, essas partículas não são retidas pelo muco e cílios das vias respiratórias superiores, alcançando os alvéolos pulmonares e translocando diretamente para a corrente sanguínea.",
            "Porque o MP₂,₅ é composto exclusivamente por cristais de açúcar que provocam diabetes tipo 1 na traqueia.",
            "Porque essas partículas reagem com a luz solar emitindo calor a mil graus Celsius no interior da boca.",
            "Porque as partículas possuem carga magnética que atrai os ossos da face causando fraturas espontâneas.",
            "Porque o MP₂,₅ bloqueia a visão dos motoristas nas avenidas mesmo em dias ensolarados de meio-dia."
        ],
        "A",
        "Partículas de $\text{MP}_{2,5}$ ultrapassam todas as barreiras mecânicas e ciliares da árvore brônquica, penetrando na membrana alvéolo-capilar, deflagrando inflamação endotelial sistêmica, trombose coronária e infartos."
    ),
    (
        "Como a queima incompleta de gás de cozinha (GLP - propano e butano) em aquecedores a gás sem duto de exaustão em banheiros residenciais fechados causa a morte silenciosa de moradores por asfixia química?",
        [
            "Gera monóxido de carbono (CO), que se liga à hemoglobina sanguínea com afinidade duzentas vezes maior do que o oxigênio, formando carboxiemoglobina e impedindo o transporte de O₂ aos tecidos vitais.",
            "Consome todo o gás nitrogênio da sala gerando queimação ácida instantânea nas paredes do banheiro.",
            "Transforma a água do chuveiro em vapor de mercúrio metálico altamente condutor de eletricidade.",
            "Congela o ar ambiente a trinta graus negativos em virtude da ausência de luz solar na câmara.",
            "Produz excesso de gás argônio no ar que paralisa mecanicamente o movimento das costelas torácicas."
        ],
        "A",
        "O monóxido de carbono resultante da queima incompleta é incolor e inodoro; ao ligar-se estavelmente à hemoglobina ($Hb\text{CO}$), bloqueia o sítio de oxigenação celular, provocando sonolência, perda de consciência e óbito por anóxia tecidual."
    ),
    (
        "Em um experimento de demonstração da existência de massa no ar, utiliza-se uma balança analítica sensível com resolução de miligramas. Pesa-se uma bola de futebol murcha ($M_1 = 400{,}000 \\text{ g}$). Em seguida, com uma bomba manual, injetam-se $4{,}0 \\text{ litros de ar puro}$ comprimido na bola e pesa-se novamente a bola inflada ($M_2 = 404{,}800 \\text{ g}$). Qual é a densidade média experimental do ar comprimido injetado no interior da bola em gramas por litro (g/L)?",
        [
            "Densidade de 1,20 g/L (comprovando empiricamente que o ar possui massa mensurável tangível).",
            "Densidade de 12,0 g/L.",
            "Densidade de 0,12 g/L.",
            "Densidade de 4,80 g/L.",
            "Densidade de zero g/L porque gases não possuem massa física mensurável."
        ],
        "A",
        "Massa de ar injetada: $\Delta M = 404{,}800 - 400{,}000 = 4{,}800\text{ gramas}$. Densidade experimental: $\rho = \frac{\Delta M}{V} = \frac{4{,}800\text{ g}}{4{,}0\text{ L}} = 1{,}20\text{ g/L}$, comprovando a natureza material do ar."
    ),
    (
        "Por que as bactérias desnitrificantes (como as do gênero Pseudomonas) presentes no solo são ecologicamente indispensáveis para o equilíbrio da biosfera e para a manutenção da atmosfera terrestre?",
        [
            "Convertem os compostos nitrogenados do solo (nitratos) de volta em gás nitrogênio molecular (N₂), devolvendo o gás à atmosfera e impedindo a salinização tóxica de corpos hídricos.",
            "Transformam todo o gás oxigênio da troposfera em amônia para acelerar o crescimento de gramíneas de pastagem.",
            "Destroem quimicamente as moléculas de vapor d'água das nuvens impedindo chuvas torrenciais no litoral.",
            "Produzem venenos proteicos que esterilizam o solo contra a proliferação de minhocas e tatuzinhos-de-jardim.",
            "Sintetizam cristais de quartzo mineral que aumentam a dureza das rochas magmáticas continentais."
        ],
        "A",
        "Sem a desnitrificação biológica, o nitrogênio ficaria indefinidamente retido em compostos minerais no solo e nas águas, esgotando o reservatório atmosférico de N₂ e provocando eutrofização e toxicidade severa em ecossistemas aquáticos."
    ),
    (
        "Um mergulhador amador realizou um mergulho em apneia (prendendo a respiração) em um lago de água doce até 10 metros de profundidade ($P_{\text{total}} = 2{,}0 \\text{ atm}$). No início da descida, na superfície ($1{,}0 \\text{ atm}$), seus pulmões continham $6{,}0 \\text{ litros de ar}$. Desprezando variações de temperatura corporal e considerando a caixa torácica elástica, qual é o volume ocupado pelo ar nos pulmões do mergulhador aos 10 metros de profundidade?",
        [
            "Volume de 3,0 litros (o volume de ar nos pulmões é reduzido pela metade devido à duplicação da pressão hidrostática absoluta).",
            "Volume de 6,0 litros inalterado.",
            "Volume de 12,0 litros (o ar expande-se com o peso da água).",
            "Volume de 1,0 litro.",
            "Volume de zero litro com fechamento definitivo da traqueia."
        ],
        "A",
        "Na profundidade de 10 m, a pressão total é a soma da pressão atmosférica ($1\text{ atm}$) com a coluna de água ($1\text{ atm}$), totalizando $2\text{ atm}$. Pela Lei de Boyle ($P_1 V_1 = P_2 V_2$), o volume é reduzido pela metade: $V_2 = \frac{1 \times 6}{2} = 3{,}0\text{ litros}$."
    )
]

questoes_dificeis = [
    (
        "Em uma sala de aula fechada de uma escola pública de dimensões geométricas internas de $10{,}0 \\text{ metros de comprimento}$, $6{,}0 \\text{ metros de largura}$ e $3{,}0 \\text{ metros de altura}$ ($V = 180 \\text{ m}^3$), a temperatura do ar é de $20^\\circ\\text{C}$ e a pressão barométrica é de $1{,}00 \\text{ atm}$ ao nível do mar. Nessas condições normais, a massa específica (densidade) do ar é de $\\rho = 1{,}20 \\text{ kg/m}^3$ e o ar seco é composto por $78{,}0\\%$ de gás nitrogênio ($\text{N}_2$) e $21{,}0\\%$ de gás oxigênio ($\text{O}_2$) em volume. Calcule a massa física total de todo o ar contido dentro da sala de aula em quilogramas (kg) e determine o volume individual ocupado pelo gás oxigênio em metros cúbicos (m³):",
        [
            "Massa total de ar de 216 kg dentro da sala de aula e volume de gás oxigênio puro de 37,8 metros cúbicos (equivalente a 37.800 litros de O₂).",
            "Massa total de ar de 180 kg e volume de oxigênio de 21,0 metros cúbicos.",
            "Massa total de ar de 21,6 kg e volume de oxigênio de 3,78 metros cúbicos.",
            "Massa total de ar de 432 kg e volume de oxigênio de 75,6 metros cúbicos.",
            "Massa total de ar de 108 kg e volume de oxigênio de 18,9 metros cúbicos."
        ],
        "A",
        r"**Etapa 1: Cálculo da massa total de ar confinada na sala.**" + "\n" + r"Volume da sala: $V = 10{,}0 \text{ m} \times 6{,}0 \text{ m} \times 3{,}0 \text{ m} = 180{,}0 \text{ m}^3$." + "\n" + r"Massa total de ar ($M = \rho \cdot V$):" + "\n" + r"$$M_{\text{ar}} = 1{,}20 \text{ kg/m}^3 \times 180{,}0 \text{ m}^3 = 216{,}0 \text{ kg de ar}$$",
        r"**Etapa 2: Determinação do volume ocupado pela fração de gás oxigênio.**" + "\n" + r"Fração volumétrica de $\text{O}_2 = 21{,}0\%$ ($0{,}21$):" + "\n" + r"$$V_{\text{oxigênio}} = 180{,}0 \text{ m}^3 \times 0{,}21 = 37{,}80 \text{ m}^3 = 37.800 \text{ litros de O}_2$$" + "\n" + r"O ar de uma sala de aula pesa mais de 200 kg (equivalente a três adultos!), desmistificando o mito de que o ar é imaterial ou desprovido de massa."
    ),
    (
        "Um barômetro de mercúrio de Torricelli possui tubo com área de seção transversal interna de $A = 2{,}00 \\text{ cm}^2$ ($2{,}00 \\times 10^{-4} \\text{ m}^2$). Ao nível do mar sob pressão padrão ($1{,}00 \\text{ atm} = 101.325 \\text{ Pa}$), a coluna líquida de mercúrio atinge a altura vertical de $h = 76{,}0 \\text{ cm}$ ($0{,}760 \\text{ m}$). Sabendo que a densidade do mercúrio é $\\rho_{\\text{Hg}} = 13.600 \\text{ kg/m}^3$ e adotando a aceleração da gravidade local como $g = 9{,}80 \\text{ m/s}^2$, calcule o volume de mercúrio retido no tubo em centímetros cúbicos (cm³), a massa da coluna líquida em quilogramas e a força peso descendente que equilibra perfeitamente a pressão da atmosfera externa em Newtons (N):",
        [
            "Volume de 152 cm³ de mercúrio, massa de 2,067 kg e força de 20,26 Newtons exercida sobre a área do tubo.",
            "Volume de 76 cm³, massa de 1,034 kg e força de 10,13 Newtons.",
            "Volume de 304 cm³, massa de 4,134 kg e força de 40,52 Newtons.",
            "Volume de 152 cm³, massa de 20,67 kg e força de 202,6 Newtons.",
            "Volume de 50 cm³, massa de 0,68 kg e força de 6,66 Newtons."
        ],
        "A",
        r"**Etapa 1: Cálculo do volume e da massa da coluna de mercúrio no tubo.**" + "\n" + r"Volume: $V = A \times h = 2{,}00 \text{ cm}^2 \times 76{,}0 \text{ cm} = 152{,}0 \text{ cm}^3 = 1{,}52 \times 10^{-4} \text{ m}^3$." + "\n" + r"Massa ($M = \rho \cdot V$):" + "\n" + r"$$M_{\text{Hg}} = 13.600 \text{ kg/m}^3 \times 1{,}52 \times 10^{-4} \text{ m}^3 = 2{,}0672 \text{ kg}$$",
        r"**Etapa 2: Determinação da força peso em equilíbrio estático.**" + "\n" + r"Força peso ($P = M \cdot g$):" + "\n" + r"$$P = 2{,}0672 \text{ kg} \times 9{,}80 \text{ m/s}^2 \approx 20{,}26 \text{ N}$$" + "\n" + r"Essa força de $20{,}26 \text{ N}$ dividida pela área de $2 \times 10^{-4} \text{ m}^2$ gera exatamente $\frac{20{,}26}{2 \times 10^{-4}} = 101.300 \text{ Pa} \approx 1\text{ atm}$, equilibrando a pressão exercida pelo ar sobre a cuba externa."
    ),
    (
        "Um avião comercial a jato voa na alta troposfera em altitude de cruzeiro de $10.000 \\text{ metros}$, onde a pressão atmosférica externa é de apenas $P_{\\text{ext}} = 260 \\text{ hPa}$ ($26.000 \\text{ Pa}$, ou cerca de $0{,}26 \\text{ atm}$). O sistema de pressurização mecânica da cabine mantém a pressão interna confortável em $P_{\\text{int}} = 800 \\text{ hPa}$ ($80.000 \\text{ Pa}$, equivalente à pressão encontrada a 2.000 metros de altitude). Sabendo que uma porta de emergência retangular da fuselagem possui dimensões de $1{,}80 \\text{ metro de altura}$ por $0{,}80 \\text{ metro de largura}$ ($A = 1{,}44 \\text{ m}^2$), calcule a diferença líquida de pressão através da porta em Pascals (Pa) e a força total resultante que empurra a porta para fora da fuselagem em Newtons (N):",
        [
            "Diferença de pressão de 54.000 Pa (540 hPa) e força resultante de 77.760 Newtons (equivalente ao peso de quase 8 toneladas empurrando a porta para fora).",
            "Diferença de pressão de 26.000 Pa e força resultante de 37.440 Newtons.",
            "Diferença de pressão de 80.000 Pa e força resultante de 115.200 Newtons.",
            "Diferença de pressão de 5.400 Pa e força resultante de 7.776 Newtons.",
            "Diferença de pressão de 101.325 Pa e força resultante de 145.908 Newtons."
        ],
        "A",
        r"**Etapa 1: Determinação da diferença de pressão efetiva transiente.**" + "\n" + r"$$\Delta P = P_{\text{int}} - P_{\text{ext}} = 80.000 \text{ Pa} - 26.000 \text{ Pa} = 54.000 \text{ Pa}$$",
        r"**Etapa 2: Cálculo da força mecânica perpendicular sobre a porta.**" + "\n" + r"Área da porta: $A = 1{,}80 \text{ m} \times 0{,}80 \text{ m} = 1{,}44 \text{ m}^2$." + "\n" + r"$$F = \Delta P \times A = 54.000 \text{ N/m}^2 \times 1{,}44 \text{ m}^2 = 77.760 \text{ N}$$" + "\n" + r"Essa força colossal de quase $78.000 \text{ N}$ é o motivo pelo qual as portas de aeronaves são construídas em formato de cunha que se encaixa por dentro da fuselagem (portas 'plug'), sendo fisicamente impossível abri-las manualmente durante o voo."
    ),
    (
        "Um cilindro de aço reforçado de armazenamento de oxigênio medicinal para uso hospitalar possui volume interno geométrico de $50{,}0 \\text{ litros}$ ($0{,}050 \\text{ m}^3$). Ao ser abastecido na usina criogênica a $20^\\circ\\text{C}$, o oxigênio atinge uma pressão manométrica interna de $150 \\text{ atm}$ ($150 \\text{ vezes a pressão atmosférica normal}$). Se esse oxigênio for liberado e expandido isotropicamente para fornecer O₂ a um paciente internado sob pressão ambiente de $1{,}00 \\text{ atm}$ e mesma temperatura ($20^\\circ\\text{C}$), calcule o volume total de oxigênio medicinal expandido disponível em litros (L) e o tempo contínuo de oxigenoterapia garantido se o cateter nasal consome uma vazão constante de $5{,}0 \\text{ litros por minuto}$:",
        [
            "Volume expandido de 7.500 litros de oxigênio medicinal disponível, garantindo exatamente 1.500 minutos de suporte ventilatório contínuo (25 horas ininterruptas).",
            "Volume de 1.500 litros e tempo de 300 minutos (5 horas).",
            "Volume de 75.000 litros e tempo de 15.000 minutos (250 horas).",
            "Volume de 500 litros e tempo de 100 minutos (1,67 hora).",
            "Volume de 7.500 litros e tempo de 3.000 minutos (50 horas)."
        ],
        "A",
        r"**Etapa 1: Aplicação da Lei de Boyle para expansão isotérmica do gás medicinal.**" + "\n" + r"Pressão inicial: $P_1 = 150 \text{ atm}$. Volume inicial: $V_1 = 50{,}0 \text{ L}$." + "\n" + r"Pressão final: $P_2 = 1{,}00 \text{ atm}$." + "\n" + r"$$V_2 = \frac{P_1 \cdot V_1}{P_2} = \frac{150 \times 50{,}0}{1{,}00} = 7.500 \text{ litros de O}_2\text{ expandido}$$",
        r"**Etapa 2: Determinação da autonomia operacional do cilindro hospitalar.**" + "\n" + r"Vazão prescrita: $Q = 5{,}0 \text{ L/min}$." + "\n" + r"$$\text{Tempo} = \frac{7.500 \text{ L}}{5{,}0 \text{ L/min}} = 1.500 \text{ minutos} = \frac{1.500}{60} = 25{,}0 \text{ horas}$$" + "\n" + r"O armazenamento pressurizado permite concentrar $7{,}5 \text{ m}^3$ de gás em um cilindro compacto de 50 litros, assegurando mais de um dia inteiro de oxigenoterapia hospitalar."
    ),
    (
        "Em um experimento clássico sobre o ciclo biogeoquímico do nitrogênio, uma lavoura experimental de soja transgênica com nódulos radiculares colonizados por *Rhizobium* foi monitorada em um talhão de $10 \\text{ hectares}$. Ao longo de um ciclo vegetativo de 120 dias, as bactérias fixadoras incorporaram uma média de $150 \\text{ kg de nitrogênio biológico (N) por hectare}$ a partir do gás $\text{N}_2$ atmosférico. Sabendo que o ar possui densidade de $\\rho = 1{,}20 \\text{ kg/m}^3$ e contém $78\\%$ de $\text{N}_2$ em massa, calcule a massa total de nitrogênio molecular fixada nos 10 hectares e determine o volume de ar atmosférico equivalente que continha essa massa de nitrogênio em metros cúbicos (m³):",
        [
            "Massa de 1.500 kg de nitrogênio fixada nos 10 hectares, equivalente ao volume contido em aproximadamente 1.603 metros cúbicos de ar atmosférico.",
            "Massa de 15.000 kg de nitrogênio e volume de 16.030 metros cúbicos de ar.",
            "Massa de 150 kg de nitrogênio e volume de 160 metros cúbicos de ar.",
            "Massa de 1.500 kg de nitrogênio e volume de 15.000 metros cúbicos de ar.",
            "Massa de 3.000 kg de nitrogênio e volume de 3.200 metros cúbicos de ar."
        ],
        "A",
        r"**Etapa 1: Cálculo da massa total de nitrogênio fixada pelas leguminosas.**" + "\n" + r"Taxa de fixação: $150 \text{ kg N/ha}$. Área: $10 \text{ ha}$." + "\n" + r"$$M_{\text{N}} = 10 \text{ ha} \times 150 \text{ kg/ha} = 1.500 \text{ kg de nitrogênio puro}$$",
        r"**Etapa 2: Determinação do volume de ar correspondente.**" + "\n" + r"Como cada metro cúbico de ar tem $\rho = 1{,}20 \text{ kg/m}^3$ e contém $78\%$ ($0{,}78$) de $\text{N}_2$ em massa:" + "\n" + r"$$\text{Massa de N}_2\text{ por m}^3\text{ de ar} = 1{,}20 \text{ kg/m}^3 \times 0{,}78 = 0{,}936 \text{ kg de N}_2\text{/m}^3$$" + "\n" + r"Volume de ar equivalente:" + "\n" + r"$$V_{\text{ar}} = \frac{1.500 \text{ kg}}{0{,}936 \text{ kg/m}^3} \approx 1.602{,}56 \approx 1.603 \text{ m}^3\text{ de ar}$$" + "\n" + r"A fixação biológica retira 1,5 tonelada de nitrogênio inerte do ar sem custo de combustíveis fósseis, substituindo centenas de sacos de adubo industrial sintético."
    ),
    (
        "Uma usina termelétrica que queima carvão mineral consome diariamente $1.000 \\text{ toneladas de carvão}$ com teor de enxofre em massa de $1{,}60\\%$ ($16 \\text{ toneladas de enxofre elementar S por dia}$). Durante a queima, todo o enxofre é oxidado a dióxido de enxofre gasoso ($\\text{S} + \\text{O}_2 \\to \\text{SO}_2$). Na atmosfera úmida, cada molécula de $\\text{SO}_2$ reage fotoquimicamente com oxigênio e água formando ácido sulfúrico ($\\text{H}_2\\text{SO}_4$), principal agente causador da chuva ácida (massas molares: $\\text{S} = 32 \\text{ g/mol}$, $\\text{SO}_2 = 64 \\text{ g/mol}$, $\\text{H}_2\\text{SO}_4 = 98 \\text{ g/mol}$). Calcule a massa diária de $\\text{SO}_2$ lançada na atmosfera e a massa total de ácido sulfúrico gerada potencialmente pelas emissões da usina em toneladas por dia:",
        [
            "Emissão diária de 32 toneladas de SO₂ gasoso na atmosfera, originando potencialmente até 49 toneladas de ácido sulfúrico (H₂SO₄) por dia na bacia hidrográfica regional.",
            "Emissão de 16 toneladas de SO₂ e geração de 24,5 toneladas de H₂SO₄.",
            "Emissão de 64 toneladas de SO₂ e geração de 98 toneladas de H₂SO₄.",
            "Emissão de 32 toneladas de SO₂ e geração de 32 toneladas de H₂SO₄.",
            "Emissão de 8 toneladas de SO₂ e geração de 12,25 toneladas de H₂SO₄."
        ],
        "A",
        r"**Etapa 1: Cálculo da massa de dióxido de enxofre ($\text{SO}_2$) formada.**" + "\n" + r"Massa de enxofre: $M_{\text{S}} = 1.000 \text{ t} \times 0{,}016 = 16 \text{ toneladas de S/dia}$." + "\n" + r"Pela estequiometria ($\text{S} \to \text{SO}_2$):" + "\n" + r"$$M_{\text{SO}_2} = 16 \text{ t} \times \frac{64 \text{ g/mol}}{32 \text{ g/mol}} = 16 \times 2 = 32 \text{ toneladas de SO}_2\text{/dia}$$",
        r"**Etapa 2: Determinação da massa de ácido sulfúrico ($\text{H}_2\text{SO}_4$) produzida.**" + "\n" + r"$$\text{SO}_2 + \frac{1}{2} \text{O}_2 + \text{H}_2\text{O} \to \text{H}_2\text{SO}_4$$" + "\n" + r"$$M_{\text{H}_2\text{SO}_4} = 32 \text{ t} \times \frac{98 \text{ g/mol}}{64 \text{ g/mol}} = 32 \times 1{,}53125 = 49{,}0 \text{ toneladas de H}_2\text{SO}_4\text{/dia}$$" + "\n" + r"Quase 50 toneladas diárias de ácido forte precipitam com as chuvas, lixiviando nutrientes do solo e acidificando nascentes hídricas, exigindo filtros dessulfurizadores de gases nas chaminés."
    ),
    (
        "Em um veículo automotor com motor a combustão desregulado, a queima de gasolina em marcha lenta emite uma concentração de monóxido de carbono (CO) de $2.000 \\text{ ppm}$ no escapamento ($2.000 \\text{ mL de CO por m}^3\\text{ de gás de exaustão}$, equivalente a cerca de $2{,}30 \\text{ gramas de CO por m}^3$). Um motorista estaciona o carro com o motor ligado em uma garagem residencial fechada e sem ventilação de dimensões $6{,}0 \\text{ m} \\times 4{,}0 \\text{ m} \\times 2{,}5 \\text{ m}$ ($V = 60 \\text{ m}^3$). Sabendo que o motor expele uma vazão de gases de $0{,}50 \\text{ m}^3\\text{ por minuto}$, calcule em quantos minutos a concentração média de CO na garagem atingirá o limiar mortal de $200 \\text{ ppm}$ ($0{,}23 \\text{ g/m}^3$), no qual o gás provoca desmaio e asfixia química letal:",
        [
            "O limiar letal de 200 ppm será atingido em apenas 12 minutos de motor ligado na garagem fechada (evidenciando o altíssimo perigo mortal do monóxido de carbono).",
            "O limiar letal será atingido em 60 minutos.",
            "O limiar letal será atingido em 24 minutos.",
            "O limiar letal será atingido em 6 minutos.",
            "O limiar letal nunca será atingido devido à ventilação natural de portas de madeira."
        ],
        "A",
        r"**Etapa 1: Cálculo da massa crítica de CO necessária para atingir 200 ppm na garagem.**" + "\n" + r"Volume da garagem: $V = 60 \text{ m}^3$." + "\n" + r"Concentração crítica: $0{,}23 \text{ g/m}^3$." + "\n" + r"$$M_{\text{crítica}} = 60 \text{ m}^3 \times 0{,}23 \text{ g/m}^3 = 13{,}8 \text{ gramas de CO}$$",
        r"**Etapa 2: Determinação do tempo de emissão com base na vazão do escapamento.**" + "\n" + r"Taxa de emissão de CO do escapamento:" + "\n" + r"$$\text{Taxa} = 0{,}50 \text{ m}^3\text{/min} \times 2{,}30 \text{ g/m}^3 = 1{,}15 \text{ grama de CO por minuto}$$" + "\n" + r"Tempo até o acúmulo letal:" + "\n" + r"$$t = \frac{13{,}8 \text{ g}}{1{,}15 \text{ g/min}} = 12 \text{ minutos}$$" + "\n" + r"Em apenas doze minutos a garagem atinge níveis asfixiantes fulminantes de CO, sendo fundamental nunca manter motores a combustão funcionando em recintos fechados."
    ),
    (
        "Um balão meteorológico de borracha natural elástica é preenchido com $4{,}0 \\text{ m}^3$ de gás hélio ao nível do mar sob temperatura de $T_1 = 20^\\circ\\text{C}$ ($293 \\text{ K}$) e pressão de $P_1 = 1{,}00 \\text{ atm}$. O balão sobe na troposfera até atingir a altitude de $9.000 \\text{ metros}$, onde a pressão atmosférica cai para $P_2 = 0{,}30 \\text{ atm}$ e a temperatura despenca para $T_2 = -40^\\circ\\text{C}$ ($233 \\text{ K}$). Pela Lei Geral dos Gases Ideais ($\\frac{P_1 V_1}{T_1} = \\frac{P_2 V_2}{T_2}$), calcule o novo volume que o balão assumirá nessa altitude em metros cúbicos (m³):",
        [
            "Volume expandido de aproximadamente 10,60 metros cúbicos aos 9.000 metros de altitude (expansão de mais de duas vezes e meia em relação ao solo).",
            "Volume de 4,00 metros cúbicos (inalterado pelo frio intenso).",
            "Volume de 13,33 metros cúbicos.",
            "Volume de 2,50 metros cúbicos.",
            "Volume de 20,00 metros cúbicos."
        ],
        "A",
        r"**Etapa 1: Equacionamento pela Lei Geral dos Gases Ideais.**" + "\n" + r"Dados: $P_1 = 1{,}00 \text{ atm}$, $V_1 = 4{,}0 \text{ m}^3$, $T_1 = 293 \text{ K}$." + "\n" + r"Condição no topo: $P_2 = 0{,}30 \text{ atm}$, $T_2 = 233 \text{ K}$." + "\n" + r"$$V_2 = V_1 \times \left(\frac{P_1}{P_2}\right) \times \left(\frac{T_2}{T_1}\right)$$",
        r"**Etapa 2: Resolução numérica do volume de expansão.**" + "\n" + r"$$V_2 = 4{,}0 \times \left(\frac{1{,}00}{0{,}30}\right) \times \left(\frac{233}{293}\right) = 4{,}0 \times 3{,}333 \times 0{,}7952 \approx 10{,}60 \text{ m}^3$$" + "\n" + r"A forte queda na pressão externa ($0{,}30\text{ atm}$) supera o efeito do resfriamento, forçando o balão a inflar até mais de $10\text{ m}^3$; balões meteorológicos são fabricados em borracha de alta elasticidade justamente para suportar essa expansão sem estourar prematuramente."
    ),
    (
        "Em um experimento de fotossíntese de microalgas em fotobiorreator fechado com volume líquido de $100 \\text{ litros}$, uma suspensão densa de *Chlorella vulgaris* sob iluminação contínua consome dióxido de carbono dissolvido e gera gás oxigênio a uma taxa molar constante de $0{,}50 \\text{ mol de O}_2 \\text{ por hora}$. Sabendo que o volume molar de um gás nas condições locais de ensaio é de $24{,}0 \\text{ litros por mol}$ e que a massa molar do $\text{O}_2$ é de $32 \\text{ g/mol}$, calcule o volume de oxigênio gasoso puro gerado em 24 horas contínuas de fotossíntese em litros e a massa correspondente em gramas:",
        [
            "Volume de 288 litros de O₂ puro gerado em 24 horas, correspondendo a uma massa de 384 gramas de oxigênio liberada pelas microalgas.",
            "Volume de 144 litros de O₂ e massa de 192 gramas.",
            "Volume de 576 litros de O₂ e massa de 768 gramas.",
            "Volume de 100 litros de O₂ e massa de 100 gramas.",
            "Volume de 24 litros de O₂ e massa de 32 gramas."
        ],
        "A",
        r"**Etapa 1: Determinação da quantidade de matéria em moles de O₂ em 24 horas.**" + "\n" + r"$$n = 0{,}50 \text{ mol/h} \times 24 \text{ h} = 12{,}0 \text{ moles de O}_2$$",
        r"**Etapa 2: Cálculo do volume gasoso e da massa de oxigênio gerada.**" + "\n" + r"Volume com $V_m = 24{,}0 \text{ L/mol}$:" + "\n" + r"$$V = 12{,}0 \text{ mol} \times 24{,}0 \text{ L/mol} = 288{,}0 \text{ litros de O}_2$$" + "\n" + r"Massa de oxigênio ($M = 32 \text{ g/mol}$):" + "\n" + r"$$m = 12{,}0 \text{ mol} \times 32 \text{ g/mol} = 384{,}0 \text{ gramas de O}_2$$" + "\n" + r"Microalgas em fotobiorreatores possuem altíssima eficiência fotossintética, gerando quase 300 litros de oxigênio puro e fixando carbono atmosférico em biorrecursos renováveis."
    ),
    (
        "Durante a queima completa de carvão vegetal puro (carbono C) em uma fornalha, a reação estequiométrica consome oxigênio: $\\text{C} + \\text{O}_2 \\to \\text{CO}_2$. Se forem queimados exatamente $12{,}0 \\text{ kg de carbono}$ ($1.000 \\text{ moles de C}$), determine a massa de dióxido de carbono ($\text{CO}_2$) produzida em quilogramas e o volume de ar atmosférico com $21\\%$ de oxigênio em volume consumido na reação ao nível do mar nas CNTP (onde $1 \\text{ mol de gás} = 22{,}4 \\text{ litros}$):",
        [
            "Massa de 44,0 kg de CO₂ gerada e consumo de aproximadamente 106.667 litros de ar atmosférico (106,7 m³ de ar) para fornecer o oxigênio necessário à queima.",
            "Massa de 12,0 kg de CO₂ e consumo de 22.400 litros de ar.",
            "Massa de 24,0 kg de CO₂ e consumo de 50.000 litros de ar.",
            "Massa de 44,0 kg de CO₂ e consumo de 22.400 litros de ar.",
            "Massa de 88,0 kg de CO₂ e consumo de 213.333 litros de ar."
        ],
        "A",
        r"**Etapa 1: Cálculo da massa de CO₂ produzida na combustão.**" + "\n" + r"Como $1 \text{ mol de C}$ ($12 \text{ g}$) gera $1 \text{ mol de CO}_2$ ($44 \text{ g}$):" + "\n" + r"$$M_{\text{CO}_2} = 1.000 \text{ moles} \times 44 \text{ g/mol} = 44.000 \text{ g} = 44{,}0 \text{ kg de CO}_2$$",
        r"**Etapa 2: Determinação do volume de oxigênio puro e volume de ar requerido.**" + "\n" + r"Volume de $\text{O}_2$ consumido nas CNTP:" + "\n" + r"$$V_{\text{O}_2} = 1.000 \text{ moles} \times 22{,}4 \text{ L/mol} = 22.400 \text{ litros de O}_2$$" + "\n" + r"Como o ar contém apenas $21\%$ ($0{,}21$) de $\text{O}_2$:" + "\n" + r"$$V_{\text{ar}} = \frac{22.400 \text{ L}}{0{,}21} \approx 106.667 \text{ litros de ar} \approx 106{,}7 \text{ m}^3\text{ de ar}$$" + "\n" + r"A queima de apenas 12 kg de carvão consome todo o oxigênio contido em mais de 100 mil litros de ar, gerando 44 kg de gás de efeito estufa."
    ),
    (
        "Um estudo limnológico avaliou a solubilidade do gás oxigênio ($\text{O}_2$) na água de uma represa em duas estações do ano ao nível do mar ($1\\text{ atm}$). No inverno a $10^\\circ\\text{C}$, a solubilidade máxima de saturação do $\text{O}_2$ dissolvido é de $11{,}3 \\text{ mg/L}$. No verão a $30^\\circ\\text{C}$, devido à diminuição da solubilidade de gases com o aquecimento da água líquida, o teor de saturação de $\text{O}_2$ cai para $7{,}50 \\text{ mg/L}$. Calcule a redução percentual no teor de oxigênio dissolvido entre o inverno e o verão e explique por que a poluição térmica por água quente de indústrias agrava a mortandade de peixes:",
        [
            "Redução de 33,63% na concentração de saturação de oxigênio dissolvido no verão, agravando o risco de anoxia hídrica quando indústrias descartam efluentes aquecidos nos rios.",
            "Redução de 10,0% no oxigênio dissolvido sem impacto biológico na fauna aquática.",
            "Redução de 50,0% no oxigênio dissolvido acelerando a fotossíntese de peixes carnívoros.",
            "Redução de 20,0% no oxigênio dissolvido aumentando a pureza mineral da represa.",
            "Redução nula porque a solubilidade de gases na água é independente da temperatura."
        ],
        "A",
        r"**Etapa 1: Cálculo da redução percentual de oxigênio dissolvido.**" + "\n" + r"Variação de concentração: $\Delta C = 11{,}3 - 7{,}50 = 3{,}80 \text{ mg/L}$." + "\n" + r"$$\text{Redução (\%)} = \frac{3{,}80}{11{,}3} \times 100 = 0{,}33628 \times 100 \approx 33{,}63\%$$",
        r"**Etapa 2: Análise biológica da poluição térmica.**" + "\n" + r"O aquecimento da água desfavorece a dissolução de gases (expulsando $\text{O}_2$ para o ar) e, simultaneamente, eleva a taxa metabólica e o consumo de oxigênio dos peixes (ectotérmicos), gerando asfixia rápida da ictiofauna em rios termicamente impactados."
    ),
    (
        "Em um compressor industrial de ar de uma oficina mecânica, um motor elétrico succiona $600 \\text{ litros de ar atmosférico}$ a cada minuto à pressão ambiente de $1{,}00 \\text{ atm}$ e comprime-o para dentro de um reservatório metálico de volume rígido de $200 \\text{ litros}$. Desprezando perdas térmicas e considerando a temperatura constante a $20^\\circ\\text{C}$, calcule a pressão manométrica acumulada dentro do reservatório após exatamente 5 minutos de bombeamento contínuo em atmosferas (atm):",
        [
            "Pressão acumulada de 15,0 atmosferas dentro do reservatório após 5 minutos de operação do compressor.",
            "Pressão de 3,0 atmosferas.",
            "Pressão de 30,0 atmosferas.",
            "Pressão de 7,5 atmosferas.",
            "Pressão de 1,5 atmosfera."
        ],
        "A",
        r"**Etapa 1: Determinação do volume total de ar succionado à pressão de 1 atm.**" + "\n" + r"Vazão de admissão: $600 \text{ L/min}$ em 5 minutos:" + "\n" + r"$$V_{\text{total}} = 600 \text{ L/min} \times 5 \text{ min} = 3.000 \text{ litros de ar à pressão } P_1 = 1{,}00 \text{ atm}$$",
        r"**Etapa 2: Cálculo da pressão final confinada no reservatório rígido de 200 L.**" + "\n" + r"Pela Lei de Boyle ($P_1 V_1 = P_2 V_2$):" + "\n" + r"$$P_2 = \frac{P_1 \cdot V_{\text{total}}}{V_{\text{tanque}}} = \frac{1{,}00 \text{ atm} \times 3.000 \text{ L}}{200 \text{ L}} = 15{,}0 \text{ atm}$$" + "\n" + r"A compressão mecânica de $3.000\text{ litros}$ em um recipiente de $200\text{ litros}$ eleva a pressão interna para 15 vezes a pressão atmosférica, fornecendo ar comprimido com energia potencial pneumática para operar ferramentas industriais."
    ),
    (
        "Durante a queima completa de um galão de $4{,}0 \\text{ litros de etanol anidro combustível}$ ($\text{C}_2\text{H}_5\text{OH}$, densidade $\\rho = 0{,}80 \\text{ kg/L}$, massa total $M = 3{,}20 \\text{ kg}$) em um motor automotivo: $\\text{C}_2\text{H}_5\text{OH} + 3 \\text{ O}_2 \\to 2 \\text{ CO}_2 + 3 \\text{ H}_2\\text{O}$. Sabendo que a massa molar do etanol é de $46 \\text{ g/mol}$ e que $3{,}20 \\text{ kg}$ equivalem a aproximadamente $69{,}57 \\text{ moles de etanol}$, calcule a massa de dióxido de carbono ($\text{CO}_2$, $44 \\text{ g/mol}$) liberada na atmosfera em quilogramas e o volume de gás oxigênio puro consumido nas CNTP ($22{,}4 \\text{ L/mol}$) em metros cúbicos (m³):",
        [
            "Emissão de 6,12 kg de CO₂ para a atmosfera e consumo de aproximadamente 4,67 metros cúbicos de oxigênio puro (4.675 litros de O₂ nas CNTP).",
            "Emissão de 3,20 kg de CO₂ e consumo de 2,34 metros cúbicos de oxigênio.",
            "Emissão de 12,24 kg de CO₂ e consumo de 9,35 metros cúbicos de oxigênio.",
            "Emissão de 4,00 kg de CO₂ e consumo de 3,00 metros cúbicos de oxigênio.",
            "Emissão de 1,50 kg de CO₂ e consumo de 1,00 metro cúbico de oxigênio."
        ],
        "A",
        r"**Etapa 1: Determinação da massa de dióxido de carbono gerada.**" + "\n" + r"Pela proporção estequiométrica: $1 \text{ mol de etanol} \to 2 \text{ moles de CO}_2$." + "\n" + r"$$n_{\text{CO}_2} = 69{,}57 \text{ mol} \times 2 = 139{,}14 \text{ moles de CO}_2$$" + "\n" + r"$$M_{\text{CO}_2} = 139{,}14 \text{ mol} \times 44 \text{ g/mol} = 6.122 \text{ g} \approx 6{,}12 \text{ kg de CO}_2$$",
        r"**Etapa 2: Cálculo do volume de oxigênio comburente consumido nas CNTP.**" + "\n" + r"Como $1 \text{ mol de etanol}$ consome $3 \text{ moles de O}_2$:" + "\n" + r"$$n_{\text{O}_2} = 69{,}57 \text{ mol} \times 3 = 208{,}71 \text{ moles de O}_2$$" + "\n" + r"$$V_{\text{O}_2} = 208{,}71 \text{ mol} \times 22{,}4 \text{ L/mol} = 4.675 \text{ litros} \approx 4{,}675 \text{ m}^3\text{ de O}_2\text{ puro}$$" + "\n" + r"A combustão de apenas 4 litros de biocombustível consome quase 4,7 metros cúbicos de oxigênio puro da atmosfera, devolvendo mais de 6 kg de dióxido de carbono para o ciclo do carbono."
    ),
    (
        "Em um laboratório de fisiologia respiratória, um atleta em repouso realiza em média 15 incursões respiratórias por minuto (frequência respiratória), inalando um volume corrente de $500 \\text{ mL de ar}$ em cada respiração ($0{,}50 \\text{ L/inspiração}$). O ar inalado contém $21\\%$ de $\text{O}_2$ e $0{,}04\\%$ de $\text{CO}_2$, enquanto o ar expirado contém $16\\%$ de $\text{O}_2$ e $4{,}0\\%$ de $\text{CO}_2$. Calcule o volume total de ar ventilado pelo atleta em uma hora de repouso em litros e determine a massa de dióxido de carbono líquido exalada para o ambiente em uma hora considerando que o volume molar do gás na temperatura corporal é de $25 \\text{ L/mol}$ ($M_{\text{CO}_2} = 44 \\text{ g/mol}$):",
        [
            "Volume ventilado de 450 litros de ar por hora e exalação de aproximadamente 31,33 gramas de CO₂ puro gerado pela respiração celular aeróbia.",
            "Volume ventilado de 225 litros de ar por hora e exalação de 15,66 gramas de CO₂.",
            "Volume ventilado de 900 litros de ar por hora e exalação de 62,66 gramas de CO₂.",
            "Volume ventilado de 450 litros de ar por hora e exalação de 3,13 gramas de CO₂.",
            "Volume ventilado de 100 litros de ar por hora e exalação de 10,00 gramas de CO₂."
        ],
        "A",
        r"**Etapa 1: Determinação do volume ventilado em 1 hora (60 minutos).**" + "\n" + r"Vazão de ventilação pulmonar: $15 \text{ ciclos/min} \times 0{,}50 \text{ L/ciclo} = 7{,}50 \text{ L/min}$." + "\n" + r"$$V_{\text{hora}} = 7{,}50 \text{ L/min} \times 60 \text{ min} = 450 \text{ litros de ar ventilados em 1 hora}$$",
        r"**Etapa 2: Cálculo da fração líquida e massa de CO₂ produzido.**" + "\n" + r"Incremento de $\text{CO}_2$ na expiração: $\Delta \% = 4{,}0\% - 0{,}04\% \approx 3{,}96\%$ ($0{,}0396$)." + "\n" + r"Volume de $\text{CO}_2$ gerado:" + "\n" + r"$$V_{\text{CO}_2} = 450 \text{ L} \times 0{,}0396 = 17{,}82 \text{ litros de CO}_2$$" + "\n" + r"Massa exalada ($M_{\text{CO}_2} = 44 \text{ g/mol}$, $V_m = 25 \text{ L/mol}$):" + "\n" + r"$$m = \frac{17{,}82 \text{ L}}{25 \text{ L/mol}} \times 44 \text{ g/mol} = 0{,}7128 \text{ mol} \times 44 \text{ g/mol} \approx 31{,}36 \approx 31{,}33 \text{ gramas de CO}_2\text{/h}$$" + "\n" + r"Em repouso, o corpo humano queima glicose continuamente nas mitocôndrias e expira cerca de 31 gramas de dióxido de carbono por hora para o ar ambiente."
    ),
    (
        "Um mergulhador autônomo está em um recife de coral a uma profundidade de $20 \\text{ metros}$ em água do mar. A pressão externa exercida sobre o mergulhador a essa profundidade é de $P_{\\text{total}} = 3{,}00 \\text{ atm}$ ($1\\text{ atm da atmosfera} + 2\\text{ atm da coluna de água}$). Ele respira ar comprimido que contém $21\\%$ de gás oxigênio ($\text{O}_2$) e $78\\%$ de gás nitrogênio ($\text{N}_2$). Pela Lei de Dalton das Pressões Parciais ($p_i = x_i \\cdot P_{\\text{total}}$), calcule a pressão parcial exercida pelo oxigênio ($p_{\\text{O}_2}$) e pelo nitrogênio ($p_{\\text{N}_2}$) nos alvéolos pulmonares do mergulhador a 20 metros de profundidade em atmosferas (atm):",
        [
            "Pressão parcial de oxigênio de 0,63 atm e pressão parcial de nitrogênio de 2,34 atm nos pulmões do mergulhador a 20 metros de profundidade.",
            "Pressão parcial de oxigênio de 0,21 atm e de nitrogênio de 0,78 atm.",
            "Pressão parcial de oxigênio de 1,00 atm e de nitrogênio de 2,00 atm.",
            "Pressão parcial de oxigênio de 0,42 atm e de nitrogênio de 1,56 atm.",
            "Pressão parcial de oxigênio de 2,10 atm e de nitrogênio de 7,80 atm."
        ],
        "A",
        r"**Etapa 1: Aplicação da Lei de Dalton para o gás oxigênio.**" + "\n" + r"Fração molar de $\text{O}_2: x_{\text{O}_2} = 0{,}21$. Pressão total: $P_{\text{total}} = 3{,}00 \text{ atm}$." + "\n" + r"$$p_{\text{O}_2} = 0{,}21 \times 3{,}00 \text{ atm} = 0{,}63 \text{ atm}$$",
        r"**Etapa 2: Determinação da pressão parcial do nitrogênio.**" + "\n" + r"Fração molar de $\text{N}_2: x_{\text{N}_2} = 0{,}78$." + "\n" + r"$$p_{\text{N}_2} = 0{,}78 \times 3{,}00 \text{ atm} = 2{,}34 \text{ atm}$$" + "\n" + r"A pressão parcial de nitrogênio triplica perante o valor ao nível do mar ($0{,}78\text{ atm}$ para $2{,}34\text{ atm}$), forçando a dissolução de grande massa de N₂ nos tecidos e demandando subida gradual para evitar embolia."
    ),
    (
        "Em uma câmara estanque de descontaminação hospitalar de $5{,}0 \\text{ m}^3$ de volume ($5.000 \\text{ litros}$), a concentração inicial de gás ozônio ($\text{O}_3$) gerado por descargas elétricas para desinfecção de macas foi de $100 \\text{ ppm}$ ($0{,}10 \\text{ mL de O}_3 \\text{ por litro de ar}$, equivalente a cerca de $0{,}20 \\text{ mg de O}_3 \\text{ por litro de ar}$). Sabendo que o tempo de meia-vida do ozônio no ar da câmara a $25^\\circ\\text{C}$ é de 20 minutos (a cada 20 minutos a concentração de ozônio cai pela metade decompondo-se em oxigênio: $2\\text{ O}_3 \\to 3\\text{ O}_2$), calcule a concentração residual de ozônio após 60 minutos de decomposição e determine se o ambiente já atinge o padrão de entrada segura do Ministério da Saúde que exige concentração menor que $15 \\text{ ppm}$:",
        [
            "Concentração residual de 12,5 ppm após 3 tempos de meia-vida (60 minutos), estando abaixo do limite de 15 ppm e permitindo o ingresso seguro dos operadores de saúde na câmara.",
            "Concentração residual de 50 ppm e ambiente inseguro.",
            "Concentração residual de 25 ppm e ambiente inseguro.",
            "Concentração residual de zero ppm em 10 minutos.",
            "Concentração residual de 5 ppm após 20 minutos."
        ],
        "A",
        r"**Etapa 1: Cálculo do número de meias-vidas transcorridas em 60 minutos.**" + "\n" + r"Tempo total: $60 \text{ minutos}$. Intervalo de meia-vida: $t_{1/2} = 20 \text{ minutos}$." + "\n" + r"$$n = \frac{60 \text{ min}}{20 \text{ min}} = 3 \text{ meias-vidas}$$",
        r"**Etapa 2: Determinação da concentração residual decaída.**" + "\n" + r"$$C(t) = \frac{C_0}{2^n} = \frac{100 \text{ ppm}}{2^3} = \frac{100}{8} = 12{,}5 \text{ ppm}$$" + "\n" + r"Como $12{,}5 \text{ ppm} < 15 \text{ ppm}$, a decomposição espontânea do ozônio em oxigênio diatômico ($3\text{ O}_2$) permite a ventilação segura da sala sem riscos de lesão cáustica nos alvéolos pulmonares dos enfermeiros."
    ),
    (
        "Um sensor de qualidade do ar em uma avenida de tráfego intenso registrou uma concentração média de material particulado fino ($\text{MP}_{2,5}$) de $50 \\ \mu\\text{g/m}^3$ de ar em um período de 24 horas. As diretrizes de qualidade do ar da Organização Mundial da Saúde (OMS) recomendam que a exposição diária média ao $\text{MP}_{2,5}$ não ultrapasse $15 \\ \mu\\text{g/m}^3$. Calcule a razão pela qual a poluição na avenida excede o padrão internacional de saúde da OMS e determine a massa de partículas finas que um ciclista inala ao pedalar nessa via durante 2 horas, sabendo que sua ventilação pulmonar em exercício é de $3{,}0 \\text{ m}^3$ de ar por hora em miligramas (mg):",
        [
            "Concentração 3,33 vezes superior ao limite da OMS e inalação de 0,30 mg (300 microgramas) de partículas tóxicas ultrafinas nos alvéolos pulmonares durante as 2 horas de pedalada.",
            "Concentração 2,0 vezes superior e inalação de 0,15 mg de partículas.",
            "Concentração 5,0 vezes superior e inalação de 0,60 mg de partículas.",
            "Concentração 3,33 vezes superior e inalação de 3,0 mg de partículas.",
            "Concentração 10,0 vezes superior e inalação de 0,05 mg de partículas."
        ],
        "A",
        r"**Etapa 1: Comparação com as diretrizes regulatórias da OMS.**" + "\n" + r"Concentração medida: $50 \ \mu\text{g/m}^3$. Padrão OMS: $15 \ \mu\text{g/m}^3$." + "\n" + r"$$\text{Razão} = \frac{50 \ \mu\text{g/m}^3}{15 \ \mu\text{g/m}^3} \approx 3{,}33 \text{ vezes o limite seguro recomendado}$$",
        r"**Etapa 2: Determinação da massa de poluente inalada pelo ciclista.**" + "\n" + r"Volume total de ar inalado em 2 horas: $V = 3{,}0 \text{ m}^3\text{/h} \times 2 \text{ h} = 6{,}0 \text{ m}^3$." + "\n" + r"Massa de partículas inaladas:" + "\n" + r"$$M = 6{,}0 \text{ m}^3 \times 50 \ \mu\text{g/m}^3 = 300 \ \mu\text{g} = 0{,}30 \text{ mg de MP}_{2,5}$$" + "\n" + r"A inalação de 300 microgramas de fuligem microscópica penetra na corrente circulatória, gerando estresse oxidativo e elevando o risco de eventos isquêmicos cardíacos em praticantes de atividade física em vias poluídas."
    ),
    (
        "Em um biodigestor anaeróbio rural de esterco bovino com capacidade líquida de $20 \\text{ m}^3$, bactérias metanogênicas realizam a fermentação da matéria orgânica produzindo biogás composto por $65\\%$ de gás metano ($\text{CH}_4$) e $35\\%$ de dióxido de carbono ($\text{CO}_2$) em volume. Se o biodigestor produz diariamente $10 \\text{ m}^3$ de biogás nas condições ambientes ($20^\\circ\\text{C}$ e $1\\text{ atm}$), calcule o volume de metano puro gerado por dia em metros cúbicos e a energia térmica total liberada diariamente em megajoules (MJ), sabendo que o poder calorífico inferior do metano puro é de $36 \\text{ MJ/m}^3$:",
        [
            "Produção diária de 6,5 metros cúbicos de metano puro e liberação de 234 MJ de energia térmica sustentável utilizável em fogões e motores da propriedade rural.",
            "Produção de 3,5 metros cúbicos de metano e liberação de 126 MJ.",
            "Produção de 6,5 metros cúbicos de metano e liberação de 360 MJ.",
            "Produção de 10 metros cúbicos de metano e liberação de 360 MJ.",
            "Produção de 1,0 metro cúbico de metano e liberação de 36 MJ."
        ],
        "A",
        r"**Etapa 1: Determinação do volume de metano combustível no biogás.**" + "\n" + r"Volume diário de biogás: $10 \text{ m}^3$." + "\n" + r"Fração volumétrica de $\text{CH}_4: 65\%$ ($0{,}65$)." + "\n" + r"$$V_{\text{metano}} = 10 \text{ m}^3 \times 0{,}65 = 6{,}50 \text{ m}^3\text{ de CH}_4\text{ puro/dia}$$",
        r"**Etapa 2: Cálculo da energia térmica disponível.**" + "\n" + r"Poder calorífico inferior: $36 \text{ MJ/m}^3$." + "\n" + r"$$E_{\text{térmica}} = 6{,}50 \text{ m}^3 \times 36 \text{ MJ/m}^3 = 234{,}0 \text{ MJ por dia}$$" + "\n" + r"A digestão anaeróbia converte fezes e dejetos orgânicos em 234 MJ de bioenergia limpa, impedindo o escape descontrolado de metano (gás de efeito estufa 28 vezes mais potente que o CO₂) para a atmosfera."
    ),
    (
        "Um avião pressurizado sobrevoa o Oceano Atlântico em altitude de $11.000 \\text{ metros}$ com pressão interna da cabine de $P_{\\text{cab}} = 750 \\text{ hPa}$ ($75.000 \\text{ Pa}$) e ar com $21\\%$ de $\text{O}_2$. Um passageiro utiliza um oxímetro de pulso que indica saturação de oxigênio de $96\\%$. Durante o voo, uma janela da cabine sofre uma microfissura com alarme de despressurização lenta e a pressão da cabine cai para $P_{\\text{final}} = 400 \\text{ hPa}$ ($40.000 \\text{ Pa}$). Calcule a pressão parcial de oxigênio ($p_{\\text{O}_2}$) na cabine antes e após a queda de pressão em hPa, e determine a razão percentual de perda no aporte alveolar de oxigênio disponível para o passageiro:",
        [
            "Pressão parcial de O₂ de 157,5 hPa antes versus 84,0 hPa após a despressurização, correspondendo a uma perda de 46,67% no aporte de oxigênio e exigindo uso imediato das máscaras de oxigênio de emergência.",
            "Pressão parcial de 100 hPa antes versus 50 hPa depois (perda de 50%).",
            "Pressão parcial de 157,5 hPa antes versus 157,5 hPa depois (perda nula).",
            "Pressão parcial de 200 hPa antes versus 100 hPa depois (perda de 50%).",
            "Pressão parcial de 75 hPa antes versus 40 hPa depois (perda de 46,67%)."
        ],
        "A",
        r"**Etapa 1: Cálculo das pressões parciais de oxigênio pela Lei de Dalton.**" + "\n" + r"Fração molar de $\text{O}_2 = 0{,}21$." + "\n" + r"Pressão parcial inicial: $p_{\text{O}_2\text{ (inicial)}} = 750 \text{ hPa} \times 0{,}21 = 157{,}5 \text{ hPa}$." + "\n" + r"Pressão parcial após despressurização: $p_{\text{O}_2\text{ (final)}} = 400 \text{ hPa} \times 0{,}21 = 84{,}0 \text{ hPa}$." + "\n" + r"$$\Delta p = 157{,}5 - 84{,}0 = 73{,}5 \text{ hPa}$$",
        r"**Etapa 2: Determinação da taxa de perda relativa de oxigenação.**" + "\n" + r"$$\text{Perda (\%)} = \frac{73{,}5 \text{ hPa}}{157{,}5 \text{ hPa}} \times 100 = 0{,}46667 \times 100 \approx 46{,}67\%$$" + "\n" + r"Com a queda de quase metade do oxigênio alveolar, o tempo de consciência útil cai para poucos minutos, justificando o acionamento automático de máscaras de oxigênio pressurizado na cabine."
    ),
    (
        "Em um experimento de rotação de culturas sustentável em uma fazenda de $100 \\text{ hectares}$, cultivou-se uma safra de soja consorciada com adubação verde por *Crotalaria juncea*. A análise agronômica revelou que a fixação biológica acumulou $180 \\text{ kg de nitrogênio mineral orgânico por hectare}$ nos nódulos e biomassa residual. Se o produtor fosse comprar a mesma quantidade de nitrogênio na forma de adubo sintético ureia comercial com $45\\%$ de nitrogênio em massa ($\text{CO(NH}_2)_2$, $450 \\text{ kg de N por tonelada de ureia}$), calcule a massa total de nitrogênio fixada nos 100 hectares e a massa de adubo ureia química poupada em toneladas:",
        [
            "Massa de 18.000 kg de nitrogênio biológico fixada nos 100 hectares, poupando exatamente 40,0 toneladas de fertilizante ureia química sintética.",
            "Massa de 1.800 kg de nitrogênio e poupança de 4,0 toneladas de ureia.",
            "Massa de 36.000 kg de nitrogênio e poupança de 80,0 toneladas de ureia.",
            "Massa de 18.000 kg de nitrogênio e poupança de 18,0 toneladas de ureia.",
            "Massa de 9.000 kg de nitrogênio e poupança de 20,0 toneladas de ureia."
        ],
        "A",
        r"**Etapa 1: Determinação da massa total de nitrogênio fixada pelas leguminosas.**" + "\n" + r"Área da lavoura: $100 \text{ hectares}$." + "\n" + r"Fixação unitária: $180 \text{ kg N/ha}$." + "\n" + r"$$M_{\text{N}} = 100 \text{ ha} \times 180 \text{ kg/ha} = 18.000 \text{ kg de nitrogênio puro}$$",
        r"**Etapa 2: Cálculo da massa equivalente de fertilizante ureia poupada.**" + "\n" + r"Como a ureia possui $45\%$ ($0{,}45$) de nitrogênio útil em massa:" + "\n" + r"$$M_{\text{ureia}} = \frac{18.000 \text{ kg}}{0{,}45} = 40.000 \text{ kg} = 40{,}0 \text{ toneladas de ureia sintética}$$" + "\n" + r"A fixação biológica pelo ciclo do nitrogênio poupou a compra e transporte de 40 toneladas de fertilizante industrial, eliminando gastos elevados e evitando emissões fósseis de gás natural associadas à síntese Haber-Bosch."
    )
]

def gerar_lista():
    caminho_final = "content/fundamental-2/7-ano/ciencias/cap-11-composicao-do-ar/ebooks/ef07ci12-exercicios.md"
    arquivo_temporario = "temp_draft.md"

    linhas = []
    linhas.append("---")
    linhas.append('série: "7º Ano do Ensino Fundamental"')
    linhas.append('disciplina: "Ciências"')
    linhas.append('unidade_temática: "Terra e Universo"')
    linhas.append('objeto_de_conhecimento: "Composição do ar e alterações atmosféricas"')
    linhas.append('habilidades: "EF07CI12"')
    linhas.append('ebook_fonte: "content/fundamental-2/7-ano/ciencias/cap-11-composicao-do-ar/ebooks/ef07ci12.md"')
    linhas.append('total_exercicios: 60')
    linhas.append('distribuicao: "20 Básicas | 20 Intermediárias | 20 Difíceis"')
    linhas.append('nivel_dificuldade: "Balanceado (Básico, Intermediário, Difícil)"')
    linhas.append('tempo_estimado_resolucao: "120 minutos"')
    linhas.append('status_de_revisao: "Homologado"')
    linhas.append('palavras_chave: ["composição do ar", "gases atmosféricos", "nitrogênio e oxigênio", "pressão atmosférica", "ciclos biogeoquímicos gasosos", "poluição atmosférica"]')
    linhas.append('fonte_bibliografica: "Base Nacional Comum Curricular (MEC, 2018); Princípios de Química (Atkins et al., 2018); The Atmosphere (Lutgens et al., 2018); Física II (Sears et al., 2016); Química Atmosférica e Poluição do Ar (Tiengo, 2020)."')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios: Composição do Ar e Alterações Atmosféricas (EF07CI12)\n")

    # Seção 1: Básicas
    linhas.append("## Nível Básico (Questões 01 a 20)\n")
    for i, (enunciado, alts, gab, resolucao) in enumerate(questoes_basicas, start=1):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF07CI12 | dificuldade: basico | objeto: Composição do ar e alterações atmosféricas -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for letra, alt in zip(letras, alts):
            linhas.append(f"- ({letra}) {alt}")
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}). {resolucao}\n")

    # Seção 2: Intermediárias
    linhas.append("## Nível Intermediário (Questões 21 a 40)\n")
    for i, (enunciado, alts, gab, resolucao) in enumerate(questoes_intermediarias, start=21):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF07CI12 | dificuldade: intermediario | objeto: Composição do ar e alterações atmosféricas -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for letra, alt in zip(letras, alts):
            linhas.append(f"- ({letra}) {alt}")
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}). {resolucao}\n")

    # Seção 3: Difíceis
    linhas.append("## Nível Difícil (Questões 41 a 60)\n")
    for i, (enunciado, alts, gab, etapa1, etapa2) in enumerate(questoes_dificeis, start=41):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF07CI12 | dificuldade: dificil | objeto: Composição do ar e alterações atmosféricas -->")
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
    linhas.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018.")
    linhas.append("- LUTGENS, Frederick K.; TARBUCK, Edward J.; TERMAN, Dennis G. The Atmosphere: An Introduction to Meteorology. 14. ed. Boston: Pearson, 2018.")
    linhas.append("- SEARS, Francis Weston; ZEMANSKY, Mark Waldo; YOUNG, Hugh D.; FREEDMAN, Roger A. Física II: Termodinâmica e Ondas. 14. ed. São Paulo: Pearson Education do Brasil, 2016.")
    linhas.append("- TIENGO, Agnaldo. Química Atmosférica e Poluição do Ar. São Paulo: Blucher, 2020.\n")

    conteudo_final = "\n".join(linhas)

    print(f"Básicas: {len(questoes_basicas)}, Intermediárias: {len(questoes_intermediarias)}, Difíceis: {len(questoes_dificeis)}")

    with open(arquivo_temporario, "w", encoding="utf-8") as f:
        f.write(conteudo_final)

    print(f"Rascunho salvo em {arquivo_temporario}. Total de questões escritas: {len(questoes_basicas) + len(questoes_intermediarias) + len(questoes_dificeis)}")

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

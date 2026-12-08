# -*- coding: utf-8 -*-
"""
Script de geração da Lista de Exercícios para Ciências - 9º Ano - Cap 16:
Evolução estelar (EF09CI16)
60 questões atômicas (20 Básicas, 20 Intermediárias, 20 Difíceis em duas etapas)
"""

hab = "EF09CI16"
obj = "Evolução estelar"
ebook_rel = "content/fundamental-2/9-ano/ciencias/cap-16-evolucao-estelar-ciclo-vida-estrelas/ebooks/ef09ci16.md"

basicas = [
    (
        "A astrofísica moderna investiga as imensas nuvens interestelares compostas primordialmente por hidrogênio molecular e grãos microscópicos de poeira cósmica. Em quais estruturas do meio interestelar ocorrem os processos de colapso gravitacional que dão origem a novas estrelas?",
        "Em buracos negros primordiais supermassivos.",
        "Em nebulosas moleculares densas e frias.",
        "Nos cinturões de asteroides telúricos.",
        "Nas caudas de plasma ionizado dos cometas periódicos.",
        "B",
        "As estrelas nascem em densas e gélidas nuvens moleculares gigantes (nebulosas), onde a gravidade supera a pressão térmica do gás e colapsa parcelas de matéria para formar protoestrelas."
    ),
    (
        "Durante a maior parte de sua existência, uma estrela que reside na sequência principal mantém-se brilhante e estável. Qual reação físico-nuclear ocorre em seu núcleo central para gerar essa colossal quantidade de energia radiante?",
        "Fissão nuclear controlada de átomos de urânio enriquecido.",
        "Fusão termonuclear de núcleos de hidrogênio gerando núcleos de hélio.",
        "Combustão de vapor de enxofre em presença de oxigênio gasoso.",
        "Decaimento alfa espontâneo de isótopos de chumbo e ferro.",
        "B",
        "Na sequência principal, as estrelas fundem continuamente hidrogênio em hélio sob temperaturas e pressões descomunais em seus núcleos (via cadeia próton-próton ou ciclo CNO)."
    ),
    (
        "Ao longo de bilhões de anos na sequência principal, a estrutura de uma estrela não implode nem se dissipa para o vácuo espacial. Qual estado de balanço mecânico entre a gravidade e a pressão interna assegura essa estabilidade permanente?",
        "Ressonância magnética polar.",
        "Equilíbrio hidrostático.",
        "Condensação de Bose-Einstein estelar.",
        "Inércia centrífuga relativística.",
        "B",
        "O equilíbrio hidrostático é a perfeita compensação entre a força de atração gravitacional (que puxa a massa para o centro) e a pressão térmica e de radiação gerada pela fusão nuclear (que empurra para fora)."
    ),
    (
        "No célebre Diagrama de Hertzsprung-Russell (H-R), ferramenta gráfica basilar da astrofísica, quais são as duas principais grandezas físicas correlacionadas nos eixos horizontal e vertical?",
        "Velocidade angular de rotação e densidade da crosta rochosa.",
        "Temperatura superficial (ou tipo espectral) e luminosidade intrínseca (ou magnitude absoluta).",
        "Quantidade de luas em órbita e espessura do campo geomagnético.",
        "Distância em anos-luz até a Terra e diâmetro dos anéis equatoriais.",
        "B",
        "O Diagrama H-R traça a temperatura superficial da fotosfera (eixo horizontal, tradicionalmente decrescente da esquerda para a direita) contra a luminosidade ou magnitude absoluta da estrela (eixo vertical)."
    ),
    (
        "Após consumir a maior parte das reservas de hidrogênio em seu caroço central, uma estrela de massa intermediária semelhante ao Sol expande drasticamente suas camadas externas. Em qual estágio evolutivo ela ingressa nessa fase?",
        "Anã marrom.",
        "Gigante Vermelha.",
        "Pulsar de raios gama.",
        "Buraco negro primordial.",
        "B",
        "Com o fim do hidrogênio no núcleo, o caroço colapsa e aquece a casca vizinha, expandindo enormemente as camadas externas da estrela até diâmetros centenas de vezes maiores, tornando-a uma Gigante Vermelha."
    ),
    (
        "Nas fases finais de uma estrela de baixa ou média massa como o Sol, as camadas de gás externas desprendem-se suavemente e iluminam-se no espaço, enquanto o núcleo remanescente fica exposto. Como se chama essa bela estrutura brilhante de gás ejetado?",
        "Supernova termonuclear de choque.",
        "Nebulosa Planetária.",
        "Horizonte de eventos de Kerr.",
        "Disco de acreção quasar.",
        "B",
        "Nebulosa planetária é o envelope gasoso brilhante ejetado pelas pulsações térmicas de uma gigante vermelha moribunda, não guardando relação física direta com planetas (nome histórico conferido por William Herschel)."
    ),
    (
        "O núcleo hiperdenso, esgotado de combustível nuclear e composto essencialmente por carbono e oxigênio que resta no centro de uma nebulosa planetária é classificado como uma:",
        "Supergigante azul de classe O.",
        "Anã Branca.",
        "Estrela de nêutrons magnética.",
        "Protoestrela pré-sequência principal.",
        "B",
        "A anã branca é o cadáver estelar compacto de estrelas de até ~8 massas solares; possui dimensões similares às da Terra, mas concentra cerca de metade a um terço da massa do Sol, sem novas reações de fusão ativas."
    ),
    (
        "Ao contrário das estrelas moderadas, as estrelas muito massivas (com mais de 8 a 10 vezes a massa do Sol) terminam suas existências em um cataclismo cósmico estupendo. Qual é a denominação dessa gigantesca explosão estelar?",
        "Nebulosa de reflexão fria.",
        "Supernova de colapso de núcleo.",
        "Aurora boreal interestelar.",
        "Erupção vulcânica basáltica.",
        "B",
        "Estrelas supermassivas encerram suas vidas em explosões de supernova, emitindo em poucos dias uma energia radiante comparável à luz de uma galáxia inteira e dispersando elementos pesados pelo cosmos."
    ),
    (
        "No interior de uma estrela supermassiva na fase pré-supernova, a fusão de elementos químicos ocorre em cascas concêntricas sucessivas. Qual elemento químico se acumula no núcleo final, encerrando a produção de energia por fusão?",
        "Hélio-3.",
        "Ferro (especialmente Ferro-56).",
        "Hidrogênio molecular.",
        "Lítio puro.",
        "B",
        "O núcleo atômico de ferro possui a maior energia de ligação nuclear por núcleon da natureza; fundir ferro é um processo endotérmico (consome energia em vez de liberar), precipitando o colapso gravitacional instantâneo."
    ),
    (
        "Quando o núcleo de uma estrela supermassiva colapsa durante a explosão de supernova e a massa remanescente do caroço situa-se entre aproximadamente 1,4 e 2,5 massas solares, forma-se um objeto ultradenso denominado:",
        "Anã marrom gélida.",
        "Estrela de Nêutrons.",
        "Planeta errante telúrico.",
        "Agregado de asteroides troianos.",
        "B",
        "Nas estrelas de nêutrons, a gravidade esmagadora comprime elétrons e prótons em nêutrons degenerados, gerando uma esfera de apenas 20 km de diâmetro com densidade de centenas de milhões de toneladas por centímetro cúbico."
    ),
    (
        "Se o caroço colapsado que resta após uma violenta explosão de supernova possuir massa remanescente que ultrapassa o limite máximo suportado pelos nêutrons degenerados, qual entidade cósmica definitiva é formada?",
        "Uma anã branca de hélio puro.",
        "Um Buraco Negro de massa estelar.",
        "Uma nebulosa planetária quadrupolar.",
        "Uma estrela da sequência principal rejuvenescida.",
        "B",
        "Quando a massa remanescente supera o Limite de Tolman-Oppenheimer-Volkoff (~2,2 a 3 massas solares), nenhuma força física conhecida impede o colapso total da matéria até uma singularidade: forma-se um buraco negro."
    ),
    (
        "Objetos celestes conhecidos como 'pulsares' são identificados por radiotelescópios terrestres devido à emissão rítmica e extraordinariamente precisa de feixes de radiação. O que é fisicamente um pulsar?",
        "Um satélite artificial soviético abandonado em órbita heliocêntrica.",
        "Uma estrela de nêutrons em rotação ultrarrápida dotada de poderoso campo magnético que emite feixes de radiação eletromagnética pelos polos magnéticos.",
        "Um planeta gasoso com tempestades periódicas de amônia líquida.",
        "Uma nave interestelar dotada de faróis direcionais giratórios.",
        "B",
        "Pulsares são estrelas de nêutrons altamente magnetizadas que giram até centenas de vezes por segundo; como o eixo magnético não coincide com o eixo de rotação, seus feixes varrem o espaço como um farol cósmico."
    ),
    (
        "Corpos celestes que não atingem massa suficiente (menos de aproximadamente 8% da massa solar ou ~80 massas de Júpiter) para acender a fusão sustentada de hidrogênio em seus núcleos são chamados de:",
        "Supernovas fracassadas.",
        "Anãs Marrons (ou 'estrelas falhadas').",
        "Gigantes azuis de Wolf-Rayet.",
        "Magnetosferas de van Allen.",
        "B",
        "Anãs marrons são objetos intermediários entre planetas gigantes gasosos e estrelas; embora alcancem breve fusão de deutério, sua temperatura central nunca atinge os ~10 milhões de K necessários para fundir hidrogênio comum."
    ),
    (
        "Na famosa frase do astrônomo Carl Sagan, 'somos todos poeira de estrelas'. Qual processo astrofísico fundamenta cientificamente essa afirmação poética sobre a origem dos átomos do corpo humano?",
        "A fotossíntese realizada pelas árvores nos períodos geológicos primitivos.",
        "A nucleossíntese estelar que forja elementos como carbono, oxigênio, cálcio e ferro no interior das estrelas e os dispersa por supernovas e ventos estelares.",
        "A condensação de cristais de quartzo durante tempestades de raios na atmosfera terrestre.",
        "A fragmentação de cometas artificiais disparados contra oceanos terrestres primitivos.",
        "B",
        "Com exceção do hidrogênio e de frações de hélio criados no Big Bang, todos os elementos químicos que compõem nossos ossos, sangue e tecidos (cálcio, ferro, carbono, nitrogênio) foram sintetizados no coração de estrelas extintas."
    ),
    (
        "Qual é a expectativa de tempo de vida total na sequência principal estimada pela astrofísica para uma estrela com a massa do nosso Sol?",
        "Cerca de 100 milhões de anos.",
        "Aproximadamente 10 bilhões de anos.",
        "Exatamente 1 trilhão de anos.",
        "Menos de dez mil anos terrestres.",
        "B",
        "Estrelas com 1 massa solar possuem combustível nuclear no núcleo para manter o equilíbrio hidrostático na sequência principal por cerca de 10 bilhões de anos (o Sol já viveu ~4,6 bilhões de anos desse período)."
    ),
    (
        "Ao comparar o tempo de vida na sequência principal de estrelas supermassivas (ex: 20 massas solares) com o tempo de vida de estrelas de baixa massa (ex: anãs vermelhas com 0,2 massa solar), constata-se que:",
        "As estrelas supermassivas vivem trilhões de anos porque acumularam muito mais hidrogênio.",
        "As estrelas supermassivas esgotam seu combustível em poucas dezenas de milhões de anos, enquanto as anãs vermelhas podem brilhar por centenas de bilhões ou trilhões de anos.",
        "Todas as estrelas possuem rigorosamente o mesmo tempo de vida independentemente de sua massa inicial.",
        "As anãs vermelhas explodem como supernovas antes mesmo de completarem um milhão de anos.",
        "B",
        "Embora tenham mais combustível, estrelas massivas consom hidrogênio a taxas monstruosamente superiores devido à imensa pressão e temperatura centrais (a luminosidade cresce com M^3,5), vivendo vidas efêmeras e brilhantes."
    ),
    (
        "Qual grandeza física fundamental é o fator primário preponderante que determina absolutamente todo o ciclo evolutivo, brilho, destino final e longevidade de uma estrela?",
        "A sua distância em relação ao buraco negro central da galáxia.",
        "A sua massa inicial no momento do nascimento na nebulosa.",
        "A quantidade de cometas que colidiram com sua coroa nos primeiros séculos.",
        "A velocidade com que seu campo magnético gera eclipses lunares.",
        "B",
        "A massa inicial da estrela governa a intensidade do campo gravitacional, a pressão central, a taxa de fusão nuclear, a temperatura superficial e o tipo de remanescente que restará após sua morte."
    ),
    (
        "A fronteira teórica em torno de um buraco negro da qual nem mesmo a partícula mais rápida do Universo — o fóton de luz — consegue escapar da atração gravitacional chama-se:",
        "Fotosfera de convecção profunda.",
        "Horizonte de Eventos.",
        "Zona de exclusão radiativa.",
        "Cinturão de Van de Graaff estelar.",
        "B",
        "O Horizonte de Eventos é o limite causal e espacial que delimita o buraco negro; dentro dessa superfície esférica, a velocidade de escape necessária para vencer a gravidade supera a própria velocidade da luz."
    ),
    (
        "O que impede uma estrela Anã Branca de colapsar ainda mais sob a ação esmagadora de seu próprio campo gravitacional, mantendo seu volume estável por bilhões de anos?",
        "O calor de fusão contínua de blocos maciços de ferro em seu manto.",
        "A pressão de degenerescência quântica dos elétrons, decorrente do Princípio de Exclusão de Pauli.",
        "A força centrífuga decorrente de sua rotação hiperbólica diária.",
        "A casca sólida de silicato de titânio que reveste sua superfície fotosférica.",
        "B",
        "Como a anã branca não possui fusão nuclear térmica, sua sustentação contra o colapso gravítico provém da pressão de degenerescência dos elétrons, que não podem ocupar os mesmos estados quânticos fundamentais."
    ),
    (
        "Na nucleossíntese explosiva ocorrida durante eventos energéticos extremos como supernovas e fusões de estrelas de nêutrons (quilonovas), são forjados os elementos químicos mais pesados que o ferro, tais como:",
        "Hidrogênio e hélio gasosos exclusivamente.",
        "Ouro, platina e urânio.",
        "Oxigênio molecular e carbono amorfo.",
        "Lítio puro e berílio radioativo.",
        "B",
        "Elementos mais pesados que o ferro não são sintetizados por fusão estelar quiescente; eles requerem captura rápida de nêutrons (processo r) em ambientes de energia avassaladora como supernovas e colisões de estrelas de nêutrons."
    )
]

intermediarios = [
    (
        "O físico indiano Subrahmanyan Chandrasekhar calculou em 1930 a massa máxima que a pressão de degenerescência eletrônica é capaz de sustentar em uma anã branca estável. Qual é o valor aproximado desse limite crítico (Limite de Chandrasekhar) e o que ocorre se ele for superado?",
        "O limite é de 0,08 massas solares; superado esse valor, a estrela vira uma anã marrom.",
        "O limite é de cerca de 1,44 massas solares; se uma anã branca ultrapassar essa massa por acreção, ela colapsa inevitavelmente, podendo detonar como uma supernova Tipo Ia.",
        "O limite é de exatamente 50 massas solares; superado esse valor, ela se expande em gigante vermelha.",
        "O limite é de 10 massas terrestres; superado esse valor, a estrela gera anéis semelhantes aos de Saturno.",
        "B",
        "O Limite de Chandrasekhar (~1,44 M_Sol) representa a massa máxima para um objeto sustentado pela pressão quântica de elétrons degenerados relativísticos; além dessa massa, a anã branca implode em estrela de nêutrons ou explode inteira."
    ),
    (
        "No interior de estrelas com massas consideravelmente superiores à do Sol (M > 1,5 M_Sol), a temperatura central ultrapassa os 16 milhões de Kelvin, alterando a rota predominante da queima de hidrogênio. Qual ciclo de fusão nuclear passa a dominar a produção energética dessas estrelas massivas?",
        "A cadeia próton-próton I clássica.",
        "O ciclo CNO (Carbono-Nitrogênio-Oxigênio), onde esses núcleos atuam como catalisadores nucleares.",
        "A reação endotérmica do ferro com núcleos de chumbo radioativo.",
        "A queima piezelétrica do quartzo estelar em plasma frio.",
        "B",
        "Em núcleos mais quentes de estrelas massivas, o ciclo CNO é ordens de grandeza mais eficiente que a cadeia próton-próton; o carbono, nitrogênio e oxigênio facilitam a fusão de quatro prótons em um núcleo de hélio sem serem consumidos globalmente."
    ),
    (
        "Quando o núcleo de uma estrela semelhante ao Sol esgota todo o hidrogênio central e passa a ser composto por cinzas de hélio inerte, a gravidade comprime esse caroço até temperaturas de cerca de 100 milhões de Kelvin. Nesse momento, qual reação nuclear é disparada bruscamente?",
        "A fusão direta de elétrons em pósitrons livres.",
        "O processo triplo-alfa, no qual três núcleos de hélio fundem-se para formar um núcleo de carbono-12 (acompanhado do flash do hélio).",
        "A fissão nuclear espontânea de todos os átomos de oxigênio em hidrogênio gasoso.",
        "A queima termonuclear instantânea do campo magnético externo.",
        "B",
        "Ao atingir ~100 milhões de K, a barreira de repulsão coulombiana do hélio é superada, deflagrando o processo triplo-alfa (3 He-4 -> C-12); em núcleos degenerados de gigantes vermelhas, isso ocorre quase explosivamente no 'flash do hélio'."
    ),
    (
        "Ao mapear as diferentes regiões do Diagrama de Hertzsprung-Russell, onde se localizam as estrelas conhecidas como Supergigantes Vermelhas (como Betelgeuse e Antares)?",
        "No canto inferior esquerdo, caracterizado por altas temperaturas e brilho microscópico.",
        "No canto superior direito, caracterizado por temperaturas superficiais relativamente baixas (~3.500 K) e luminosidades colossais decorrentes de seus raios monumentais.",
        "Exatamente sobre a linha diagonal principal onde o Sol se encontra.",
        "Espalhadas aleatoriamente fora do plano cartesiano por falta de dados observacionais.",
        "B",
        "Supergigantes vermelhas possuem superfícies frias (cor avermelhada, ~3.000 a 4.000 K), mas em virtude de seus raios monumentais (centenas ou milhares de raios solares), sua área de emissão superficial é tão vasta que geram luminosidades dezenas de milhares de vezes maiores que a do Sol."
    ),
    (
        "A teoria da relatividade geral de Albert Einstein prediz que a luz sofre alterações físicas marcantes ao escapar da proximidade de corpos extremamente compactos. Qual fenômeno óptico-gravitacional é observado na radiação emitida perto da superfície de anãs brancas e estrelas de nêutrons?",
        "Desvio para o azul ultra-acelerado por refração acústica.",
        "Desvio gravitacional para o vermelho (redshift gravitacional), no qual os fótons perdem energia e aumentam seu comprimento de onda ao subir no poço potencial de gravidade.",
        "Inversão do vetor de rotação dos campos magnéticos terrestres.",
        "Conversão instantânea de fótons ópticos em fragmentos de antimatéria pesada.",
        "B",
        "Para escapar de um intenso poço gravitacional gerado por uma massa supercompacta, o fóton gasta energia; como sua velocidade c é constante, a perda de energia manifesta-se pela redução da frequência e consequente aumento do comprimento de onda (redshift gravitacional)."
    ),
    (
        "Diferente dos gases ideais comuns que diminuem de volume quando perdem calor, os núcleos compactos de estrelas extintas mantêm suas dimensões inalteradas. Por que as anãs brancas não continuam encolhendo gradualmente ao longo dos bilhões de anos à medida que resfriam e perdem calor para o vácuo interestelar?",
        "Porque o calor residual impede qualquer ação da força da gravidade.",
        "Porque a pressão de degenerescência eletrônica que as sustenta é de natureza puramente quântica e independente da temperatura térmica da matéria estelar.",
        "Porque a casca externa de diamante cristalizado é mecanicamente indestrutível.",
        "Em virtude de campos elétricos repulsivos gerados pelas marés da Lua e dos planetas vizinhos.",
        "B",
        "Diferente de um gás térmico clássico cuja pressão cai com a temperatura (P proportional to T), a pressão de degenerescência quântica depende unicamente da densidade de empacotamento dos elétrons confinados segundo o Princípio de Pauli, permanecendo invariante mesmo após a estrela esfriar totalmente."
    ),
    (
        "Considerando o ponto em que a pressão quântica exercida por partículas subatômicas atinge seu teto intransponível na física nuclear estelar, qual é a definição teórica precisa do 'Limite de Tolman-Oppenheimer-Volkoff' (TOV)?",
        "A distância mínima na qual um planeta telúrico suporta oceanos líquidos em sua crosta.",
        "A massa máxima teórica que uma estrela de nêutrons consegue suportar contra o colapso gravitacional (estimada entre ~2,1 e 2,3 massas solares).",
        "O tempo máximo que um fóton de luz leva para sair do núcleo solar até a fotosfera.",
        "A velocidade de rotação além da qual um planeta gigante gasoso perde seus anéis equatoriais.",
        "B",
        "O limite TOV é o análogo do limite de Chandrasekhar, porém aplicado a nêutrons degenerados sob forças nucleares repulsivas de curto alcance; caroços remanescentes mais massivos que o limite TOV colapsam sem barreira física em buracos negros."
    ),
    (
        "Durante os estágios terminais de uma estrela de 25 massas solares, a queima de silício no núcleo forma ferro e dura apenas cerca de um dia terrestre. Por que os combustíveis nucleares avançados (carbono, neônio, oxigênio, silício) queimam em intervalos de tempo vertiginosamente mais curtos que o hidrogênio?",
        "Porque o ferro age como veneno radioativo que desacelera a velocidade da luz no plasma estelar.",
        "Porque a luminosidade e a perda de energia por emissão massiva de neutrinos crescem exponencialmente com a temperatura central, exigindo consumo frenético de combustível para sustentar o núcleo contra a gravidade colossal.",
        "Porque os átomos mais pesados possuem menos nêutrons que o hidrogênio comum.",
        "Em razão de as camadas externas da estrela congelarem instantaneamente sob o zero absoluto.",
        "B",
        "Em temperaturas de bilhões de Kelvin nas fases avançadas, a taxa de queima nuclear precisa ser titânica para balancear a compressão de um caroço pesadíssimo; ademais, a altíssima temperatura produz copiosos pares de neutrinos que escapam livremente sem interagir, resfriando o núcleo e acelerando sua queima."
    ),
    (
        "A nebulosa do Caranguejo (M1), remanescente de supernova observado no ano de 1054 por astrônomos chineses e árabes, abriga em seu centro um pulsar que gira trinta vezes por segundo. Como esse remanescente emite energia de forma contínua em múltiplos comprimentos de onda?",
        "Pela combustão contínua de blocos de carvão vegetal ejetados da crosta estelar.",
        "Pela perda gradual de energia cinética de rotação do pulsar, cujo colossal campo magnético acelera elétrons relativísticos gerando radiação síncrotron na nebulosa.",
        "Pela fusão nuclear na superfície de cometas que colidem com a atmosfera de hidrogênio.",
        "Por reflexão passiva da luz da Lua terrestre concentrada por lentes gravitacionais.",
        "B",
        "O pulsar desacelera suavemente sua rotação milissegundo por século, convertendo sua imensa energia mecânica rotacional em campos eletromagnéticos ultradensos e vento de partículas relativísticas que energizam toda a nebulosa do Caranguejo via radiação síncrotron."
    ),
    (
        "Em sistemas estelares binários onde uma anã branca orbita próxima a uma estrela gigante companheira, pode ocorrer a transferência constante de hidrogênio da gigante para a anã branca. Esse fenômeno pode resultar em dois eventos distintos: Novas e Supernovas Tipo Ia. O que diferencia fundamentalmente uma Nova clássica de uma Supernova Tipo Ia?",
        "A Nova destrói a galáxia inteira, enquanto a Supernova Tipo Ia queima apenas a atmosfera da Terra.",
        "A Nova é uma detonação termonuclear superficial transitória na camada de hidrogênio acretado que preserva a anã branca; a Supernova Tipo Ia destrói e desintegra completamente a anã branca após ultrapassar o Limite de Chandrasekhar.",
        "A Supernova Tipo Ia deixa uma estrela de nêutrons no centro, enquanto a Nova gera um buraco negro supermassivo.",
        "Ambas são idênticas em todos os parâmetros, diferindo apenas pelo nome comercial adotado por telescópios.",
        "B",
        "Na Nova, o gás acretado na superfície atinge temperatura crítica e queima explosivamente em uma labareda superficial, mantendo a anã branca intacta para novos ciclos; na Supernova Tipo Ia, a anã atinge 1,44 massas solares, sofrendo queima termonuclear total incontrolada de carbono-oxigênio sem deixar remanescente estelar."
    ),
    (
        "O raio de Schwarzschild (R_s = 2GM / c²) define o raio teórico da esfera do horizonte de eventos de um buraco negro estelar não rotativo (Schwarzschild). Se o nosso Sol (M ≈ 2,0 x 10^30 kg) fosse milagrosamente comprimido até se tornar um buraco negro, qual seria o seu raio de Schwarzschild aproximado?",
        "Cerca de 150 milhões de quilômetros (1 UA).",
        "Aproximadamente 3 quilômetros de raio.",
        "Cerca de 700.000 quilômetros.",
        "Menos de um milímetro de comprimento de onda.",
        "B",
        "Substituindo G = 6,67 x 10^-11, M = 2,0 x 10^30 kg e c = 3,0 x 10^8 m/s na equação R_s = 2GM/c², obtém-se R_s ≈ 2.964 metros, ou seja, aproximadamente 3 km de raio para concentrar toda a massa solar."
    ),
    (
        "Como a nucleossíntese estelar primordial e tardia explica a abundância cósmica de elementos químicos, onde o ferro e elementos leves vizinhos são muito mais abundantes no Universo do que metais pesados como a platina e o ouro?",
        "Porque o ouro e a platina foram consumidos por extraterrestres na construção de naves.",
        "Porque elementos até o pico do ferro são forjados em abundância ao longo de milhões de anos durante a vida de milhões de estrelas, enquanto elementos pós-ferro dependem de eventos comparativamente raros de choque extremo e fusão de estrelas de nêutrons.",
        "Porque o ferro possui menor número atômico que o hélio primordial do Big Bang.",
        "Em razão de leis termodinâmicas proibirem a síntese de ouro em galáxias espirais.",
        "B",
        "A fusão exotérmica de elementos até o ferro ocorre em vastas populações estelares por longas eras; já a síntese via processo r (como ouro e urânio) depende de colisões violentas de estrelas de nêutrons ou supernovas energéticas raras, tornando tais metais preciosos cosmologicamente escassos."
    ),
    (
        "O mecanismo de colapso de núcleo em supernovas de Tipo II envolve a emissão avassaladora de neutrinos. Qual porcentagem aproximada da colossal energia gravitacional liberada no colapso do núcleo estelar é transportada para fora sob a forma de neutrinos quase imperceptíveis?",
        "Menos de 0,1% da energia total.",
        "Aproximadamente 99% de toda a energia liberada no colapso gravitacional.",
        "Exatamente 50% dividida igualmente com a radiação gama.",
        "Zero porcento, pois neutrinos não transportam energia cinética.",
        "B",
        "Quando prótons e elétrons colapsam em nêutrons no núcleo (neutronização), mais de 99% da colossal energia potencial gravitacional liberada (~10^46 Joules) é carreada por uma torrente trilionária de neutrinos em poucos segundos (como detectado na supernova SN 1987A)."
    ),
    (
        "Uma estrela nasce com massa inicial de 0,5 massa solar. Segundo os modelos padronizados de evolução estelar adotados pela astrofísica, qual será o destino final dessa estrela quando ela encerrar suas fases evolutivas?",
        "Ela explodirá violentamente como uma supernova deixando um buraco negro de Kerr.",
        "Ela nunca atingirá a temperatura central necessária para fundir carbono, encerrando sua evolução diretamente como uma anã branca rica em hélio ou carbono-oxigênio que esfriará por eras.",
        "Ela se transformará instantaneamente em um planeta rochoso telúrico coberto por florestas.",
        "Ela será capturada pelo campo gravitacional de Plutão tornando-se seu satélite secundário.",
        "B",
        "Estrelas de baixa massa (< 0,8 M_Sol) não acumulam calor e gravidade suficientes em seus núcleos para inflamar a queima do carbono após a saída da sequência principal, terminando serenamente como anãs brancas que resfriam lentamente no cosmos."
    ),
    (
        "Nas equações termodinâmicas que descrevem as condições físicas para o nascimento de uma nova geração de estrelas no meio interestelar, como os astrofísicos definem formalmente a 'instabilidade de Jeans'?",
        "A velocidade em que a luz se curva ao redor de asteroides metálicos.",
        "A condição crítica na qual a energia potencial gravitacional de uma nuvem gasosa supera a sua energia cinética térmica interna, iniciando o colapso gravitacional espontâneo.",
        "O atrito mecânico de grãos de gelo contra a magnetosfera de cometas interestelares.",
        "A temperatura abaixo da qual o hidrogênio líquido se transforma em plasma condutor.",
        "B",
        "A massa de Jeans define o limiar mínimo de massa para que as forças de atração gravitacional superem as forças de expansão causadas pela pressão térmica e turbulência do gás na nuvem interestelar, precipitando o nascimento estelar."
    ),
    (
        "No final da vida do Sol, daqui a cerca de 5 bilhões de anos, como a sua transformação em Gigante Vermelha afetará diretamente a estrutura física e as condições orbitais dos planetas do Sistema Solar interior?",
        "O Sol esfriará instantaneamente virando um bloco de gelo seco sem afetar as órbitas.",
        "As camadas externas solares inflarão até atingir a órbita da Terra, evaporando a atmosfera terrestre, derretendo a crosta e engolindo definitivamente Mercúrio e Vênus.",
        "Todos os planetas serão arremessados em direção ao buraco negro de Andrômeda na mesma velocidade.",
        "A Terra ganhará três novas luas compostas por vapor de água oxigenada.",
        "B",
        "Ao se tornar gigante vermelha, o raio solar aumentará em mais de 200 vezes, engolfando Mercúrio e Vênus e submetendo a Terra a uma radiação calcinante que vaporizará oceanos e esterilizará qualquer forma de vida na superfície."
    ),
    (
        "A detecção de ondas gravitacionais pelo observatório LIGO/Virgo em 2017 (evento GW170817) associada a uma contrapartida de radiação eletromagnética em raios gama, óptica e infravermelho marcou a era da astronomia multimensageira. Qual evento astrofísico de evolução estelar extrema gerou esse sinal duplo?",
        "O nascimento de uma estrela de tipo espectral M na Nebulosa de Órion.",
        "A colisão e fusão catastrófica de duas estrelas de nêutrons (quilonova), confirmando a síntese de elementos superpesados por processo r.",
        "A explosão do núcleo de um cometa no Cinturão de Kuiper.",
        "O trânsito da sombra da Lua sobre a superfície basáltica de Marte.",
        "B",
        "O evento GW170817 foi a primeira observação simultânea em ondas gravitacionais e luz de uma quilonova (fusão de duas estrelas de nêutrons), provando que essas colisões titanicamente violentas são as principais forjas cósmicas de ouro, platina e terras raras do Universo."
    ),
    (
        "Como a teoria quântica e o Princípio de Exclusão de Pauli explicam a estrutura interna de uma Estrela de Nêutrons em equilíbrio hidrostático?",
        "Pela atração eletrostática entre prótons que se fundiram em fótons sem carga.",
        "Pela pressão de degenerescência neutrônica, na qual dois nêutrons (férmions de spin semi-inteiro) não podem ocupar o mesmo estado quântico simultaneamente no mesmo volume elementar.",
        "Pelo congelamento da luz dentro de campos magnéticos permanentes de silício.",
        "Pela conversão contínua de massa estelar em gravidade holográfica superficial.",
        "B",
        "Nêutrons são férmions e obedecem à estatística de Fermi-Dirac e ao Princípio de Pauli; quando comprimidos a densidades nucleares (~10^17 kg/m³), seu confinamento espacial gera momento e pressão quântica extrema que sustenta a estrela contra o colapso."
    ),
    (
        "Ao analisar a evolução temporal de aglomerados estelares abertos no Diagrama H-R, os astrônomos utilizam o ponto de inflexão em relação à linha teórica inicial de formação. O que representa com rigor a demarcação denominada 'Sequência Principal de Idade Zero' (ZAMS)?",
        "O momento exato em que a estrela esgota todo o seu combustível e explode.",
        "O estágio em que a protoestrela atinge o equilíbrio hidrostático inicial estável e inicia a queima termonuclear sustentada de hidrogênio em seu caroço central.",
        "A fase em que a anã branca atinge o zero absoluto termodinâmico.",
        "O ponto de maior aproximação da estrela com o centro supermassivo da galáxia.",
        "B",
        "A ZAMS é a linha no diagrama H-R onde as estrelas recém-nascidas assentam-se logo após concluírem a contração gravitacional pré-estelar e estabilizarem a fusão nuclear contínua de hidrogênio em seus núcleos."
    ),
    (
        "A cartografia do Universo extragaláctico dependeu historicamente da relação empírica descoberta por Henrietta Leavitt entre a taxa de variação de brilho e a potência estelar. Por qual razão física as chamadas variáveis Cefeidas tornaram-se ferramentas indispensáveis para a determinação de distâncias cosmológicas?",
        "São cometas gigantescos que sofrem alterações em suas órbitas a cada década.",
        "São estrelas gigantes que pulsam radialmente com períodos diretamente proporcionais à sua luminosidade intrínseca absoluta, servindo como 'velas-padrão' para medir distâncias galácticas precisas.",
        "São buracos negros de massa intermediária que emitem flashes de luz visível a cada segundo.",
        "São anãs marrons que refletem as fases da lua terrestre com precisão astronômica.",
        "B",
        "Ao descobrir que o período de pulsação de uma Cefeida revela exatamente sua luminosidade intrínseca real (L), os astrônomos puderam comparar seu brilho real com o brilho aparente e calcular sua distância com rigor, permitindo a Hubble descobrir a expansão do Universo."
    )
]

dificeis = [
    (
        "Uma estrela na sequência principal possui luminosidade L diretamente proporcional à quarta potência de sua massa (L proportional to M^4) e o combustível nuclear disponível é proporcional à sua massa (E proportional to M). Sabendo que o tempo de vida na sequência principal pode ser estimado por t proportional to E / L, calcule a razão entre o tempo de vida do Sol (1 M_Sol, t ≈ 10 bilhões de anos) e o de uma estrela massiva de 10 M_Sol, interpretando a dinâmica de consumo de combustível.",
        "A estrela de 10 M_Sol viverá 10 vezes mais que o Sol, totalizando 100 bilhões de anos.",
        "A estrela de 10 M_Sol viverá aproximadamente 10 milhões de anos (cerca de 1.000 vezes menos que o Sol), pois seu consumo de hidrogênio cresce com a terceira potência da massa (t proportional to M^-3).",
        "Ambas as estrelas viverão exatamente 10 bilhões de anos, pois a física nuclear é invariante.",
        "A estrela de 10 M_Sol colapsará em menos de 24 horas terrestres devido à instabilidade do ferro.",
        "B",
        "Deduzir a equação da longevidade estelar: combinando t proportional to E / L com E proportional to M e L proportional to M^4, obtém-se t proportional to M / M^4 = M^-3 = 1 / M^3.",
        "Calcular a razão numérica: para M = 10 M_Sol, t_estrela = t_Sol / 10^3 = (10 x 10^9 anos) / 1.000 = 10 x 10^6 anos (10 milhões de anos). Essa vertiginosa redução ilustra que estrelas dez vezes mais massivas queimam suas reservas com voracidade incomparavelmente superior."
    ),
    (
        "Calcule a densidade média de uma Estrela de Nêutrons típica que concentra 1,4 massas solares (M ≈ 2,8 x 10^30 kg) em uma esfera compacta de apenas 10 km de raio (R = 1,0 x 10^4 m). Compare esse resultado com a densidade nuclear e interprete o estado físico da matéria no interior desse corpo extremo.",
        "Densidade média de cerca de 1.000 kg/m³, idêntica à densidade da água à temperatura ambiente.",
        "Densidade média da ordem de 6,7 x 10^17 kg/m³, comparável à densidade dos próprios núcleos atômicos e evidenciando que uma colher de chá dessa matéria pesaria bilhões de toneladas na Terra.",
        "Densidade média de 1,4 x 10^6 kg/m³, similar à de um pedaço maciço de ferro puro.",
        "Densidade nula em virtude do vácuo quântico gerado pelo Horizonte de Eventos.",
        "B",
        "Calcular o volume esférico da estrela de nêutrons: V = (4/3) * pi * R³ = (4/3) * 3,1416 * (1,0 x 10^4 m)³ ≈ 4,19 x 10^12 m³.",
        "Calcular a densidade volumétrica e contextualizar: densidade rho = M / V = (2,8 x 10^30 kg) / (4,19 x 10^12 m³) ≈ 6,68 x 10^17 kg/m³. Essa densidade titânica corresponde à ordem de grandeza da matéria nuclear indistinta, onde prótons e elétrons fundiram-se em uma sopa contínua de nêutrons degenerados."
    ),
    (
        "Considere a Lei de Stefan-Boltzmann para a radiação de corpo negro estelar: L = 4.pi.R².sigma.T^4. Uma estrela Gigante Vermelha possui temperatura fotosférica superficial de apenas T = 3.000 K (metade da temperatura superficial do Sol, T_Sol ≈ 6.000 K), mas sua luminosidade total é L = 10.000 L_Sol. Determine o raio dessa estrela em relação ao raio do Sol (R / R_Sol) e analise a escala dessa expansão.",
        "O raio da gigante vermelha é exatamente 10 vezes maior que o raio solar.",
        "O raio da gigante vermelha é 400 vezes maior que o raio do Sol (R ≈ 400 R_Sol), demonstrando que suas camadas externas engoliriam com folga as órbitas dos planetas rochosos interiores.",
        "O raio é 2 vezes menor que o raio do Sol devido à contração gravitacional do núcleo.",
        "O raio é idêntico ao raio solar, pois a queda térmica compensa o aumento da luminosidade.",
        "B",
        "Organizar a razão de Stefan-Boltzmann: L / L_Sol = (R / R_Sol)² * (T / T_Sol)^4. Substituindo os valores: 10.000 = (R / R_Sol)² * (3.000 / 6.000)^4 = (R / R_Sol)² * (1/2)^4 = (R / R_Sol)² * (1/16).",
        "Isolar e calcular a razão dos raios: (R / R_Sol)² = 10.000 * 16 = 160.000, logo R / R_Sol = raiz de 160.000 = 400. Um raio 400 vezes maior que o do Sol equivale a quase 2 UA de extensão, engolfando as órbitas de Mercúrio, Vênus e da Terra."
    ),
    (
        "A astrofísica nuclear calcula que na fusão de quatro prótons para formar um núcleo de hélio-4 (massa de 4 prótons = 4,0313 u; massa do He-4 = 4,0015 u), uma fração de massa Delta m / m ≈ 0,007 (0,7%) é convertida diretamente em energia pura segundo a equação de Einstein E = Delta m . c². Se o Sol queima cerca de 600 milhões de toneladas de hidrogênio por segundo, quanta massa é convertida em energia pura a cada segundo para sustentar sua luminosidade?",
        "Cerca de 600 milhões de toneladas de massa desmaterializada por segundo.",
        "Aproximadamente 4,2 milhões de toneladas de massa convertidas integralmente em energia pura por segundo (emitindo cerca de 3,8 x 10^26 Watts de luminosidade).",
        "Exatamente zero gramas, pois a massa é estritamente conservada segundo Antoine Lavoisier.",
        "Cerca de 100 gramas de hidrogênio radioativo ejetados em direção a Júpiter.",
        "B",
        "Calcular a perda de massa por defeito de ligação nuclear: massa de hidrogênio consumida por segundo = 6,0 x 10^11 kg (600 milhões de toneladas). Como a eficiência é de 0,7%: Delta m = (6,0 x 10^11 kg) * 0,007 = 4,2 x 10^9 kg/s (4,2 milhões de toneladas por segundo).",
        "Calcular a potência radiada correspondente: aplicando E = Delta m . c²: Potência L = (4,2 x 10^9 kg/s) * (3,0 x 10^8 m/s)² = 3,78 x 10^26 Joules/s (Watts), correspondendo com admirável exatidão à luminosidade total medida do Sol."
    ),
    (
        "Avalie a estabilidade mecânica e termodinâmica no ciclo de queima estelar. O que é o fenômeno da 'capacidade térmica negativa' dos núcleos estelares autogravitantes (efeito virial) e como ele governa o aquecimento paradoxal do caroço após o esgotamento do combustível nuclear?",
        "O núcleo esfria quando encolhe e esquenta quando se expande devido a reações exotérmicas de nêutrons.",
        "Ao perder energia radiativa ou por neutrinos, o núcleo autogravitante contrai-se sob sua própria gravidade; pela relação do Teorema do Virial (2K + U = 0), metade da energia potencial gravitacional liberada aquece o gás, elevando sua temperatura conforme ele perde energia.",
        "O núcleo absorve o calor de planetas vizinhos para manter a fusão de chumbo líquido.",
        "A capacidade térmica é nula porque a física quântica proíbe variações de temperatura no plasma estelar.",
        "B",
        "Compreender o Teorema do Virial aplicado a gases estelares: para um sistema autogravitante em equilíbrio, a energia térmica cinética total K e a energia potencial gravitacional U satisfazem 2K + U = 0, ou seja, K = -U/2.",
        "Interpretar o aquecimento por contração: quando o combustível acaba e o núcleo perde energia (Delta E < 0), ele contrai (U torna-se mais negativo); como resultado, a energia cinética térmica K obrigatoriamente aumenta. Logo, núcleos estelares aquecem ao perder calor, permitindo alcançar a temperatura necessária para inflamar o próximo elemento mais pesado."
    ),
    (
        "A supernova SN 1987A, ocorrida na Grande Nuvem de Magalhães a 168.000 anos-luz de distância, marcou a história da ciência porque detectores subterrâneos (Kamiokande II e IMB) registraram a chegada de 24 neutrinos cerca de 2 a 3 horas ANTES dos primeiros telescópios ópticos captarem o brilho da explosão na luz visível. Qual é a explicação física para essa discrepância temporal?",
        "Os neutrinos viajaram a uma velocidade taquiônica superior à velocidade da luz no vácuo cósmico.",
        "Os neutrinos escaparam quase instantaneamente do núcleo colapsado por terem interação fraca mínima com a matéria, enquanto a onda de choque de plasma e fótons levou horas para atravessar e romper as gigantescas camadas externas da estrela.",
        "A luz foi absorvida por buracos negros situados entre a Terra e a Grande Nuvem de Magalhães.",
        "Os detectores de neutrinos apresentavam erros sistemáticos de calibração em seus relógios atômicos.",
        "B",
        "Analisar a opacidade da matéria a diferentes partículas: no colapso do núcleo de ferro em estrela de nêutrons, os neutrinos são produzidos e escapam em poucos segundos atravessando o envelope estelar sem sofrer dispersão significativa.",
        "Compreender a travessia mecânica do choque óptico: a onda de choque hidrodinâmica desloca-se a frações da velocidade da luz (~10.000 a 30.000 km/s); para cruzar os dezenas de milhões de quilômetros do corpo da supergigante azul Sanduleak -69° 202 até a superfície fotosférica, a explosão levou cerca de 3 horas, atrasando a emissão de luz."
    ),
    (
        "Um buraco negro estelar possui 10 massas solares (M ≈ 2,0 x 10^31 kg). Calcule o raio de seu horizonte de eventos (Raio de Schwarzschild) e avalie o que ocorreria com o efeito das forças de maré gravitacionais (espaguetificação) sobre um astronauta que se aproximasse desse horizonte em comparação com um buraco negro supermassivo de 1 bilhão de massas solares.",
        "R_s ≈ 30 km; as forças de maré no horizonte do buraco negro estelar são incrivelmente devastadoras e dilacerariam o astronauta antes mesmo de ele cruzar o horizonte.",
        "R_s ≈ 300.000 km; as forças de maré em buracos negros estelares são suaves e imperceptíveis.",
        "R_s ≈ 1 metro; o astronauta ricochetearia em sua superfície de aço sólido.",
        "R_s ≈ 100 UA; o astronauta entraria em órbita estacionária sem experimentar qualquer aceleração.",
        "B",
        "Calcular o raio de Schwarzschild: R_s = 2GM / c² = 2 * (6,67 x 10^-11) * (2,0 x 10^31) / (3,0 x 10^8)² ≈ 29.644 metros ≈ 30 km.",
        "Analisar as forças de maré diferenciais: a aceleração de maré varia com dF/dr proportional to M / r³. No horizonte de um buraco negro estelar (onde R_s é de apenas 30 km), o gradiente gravitacional entre os pés e a cabeça do astronauta é de milhões de 'g', dilacerando-o mecanicamente (espaguetificação); em buracos negros supermassivos, R_s é tão vasto que o gradiente no horizonte é tolerável."
    ),
    (
        "No interior de anãs brancas, elétrons degenerados sob altíssimas densidades tornam-se relativísticos (suas velocidades aproximam-se da velocidade da luz, v -> c). Como essa transição relativística altera a equação de estado da matéria degenerada e precipita o surgimento do Limite de Chandrasekhar?",
        "A pressão passa a crescer mais rápido que a gravidade, permitindo anãs brancas de massa infinita.",
        "A dependência da pressão com a densidade amolece (passa de P proportional to rho^(5/3) no regime não-relativístico para P proportional to rho^(4/3) no relativístico), tornando a estrela incapaz de resistir ao aumento de massa sem colapso catastrófico.",
        "A velocidade da luz cai para zero no interior da anã branca, eliminando a gravidade.",
        "Os elétrons transformam-se espontaneamente em táons pesados que repelem o campo magnético.",
        "B",
        "Analisar o índice adiabático da matéria degenerada: quando a velocidade dos elétrons torna-se relativística (p ≈ m_e . c), a relação pressão-densidade transita de P proportional to rho^(5/3) para P proportional to rho^(4/3).",
        "Concluir sobre a instabilidade de colapso: para um índice adiabático gamma = 4/3, a força gerada pela pressão de degenerescência cresce na mesma proporção matemática que a força da gravidade autocompressora; qualquer pequeno acréscimo de massa acima de 1,44 M_Sol rompe o equilíbrio, tornando o colapso inevitável."
    ),
    (
        "Durante a queima de hélio em carbono pelo processo triplo-alfa em estrelas gigantes, a reação intermediária fundamental é a formação altamente instável do Berílio-8 (He-4 + He-4 <-> Be-8), que decai em 10^-16 segundos. Qual coincidência da física nuclear quântica — apontada pelo astrofísico Fred Hoyle — viabiliza a síntese de Carbono-12 antes que o berílio se desintegre?",
        "A existência de uma carga magnética nula no núcleo de berílio.",
        "A existência de um nível de energia ressonante no núcleo de Carbono-12 a 7,65 MeV, que coincide precisamente com a soma das energias do Be-8 e do He-4 em temperaturas estelares, acelerando a taxa da reação em milhões de vezes.",
        "A intervenção de forças eletrofracas que invertem o spin de todos os nêutrons da estrela.",
        "A fissão induzida por neutrinos espaciais que condensam os núcleos em temperatura ambiente.",
        "B",
        "Compreender a ressonância de Hoyle: a meia-vida do Be-8 é infinitesimal (10^-16 s), de modo que uma terceira partícula alfa raramente colidiria a tempo para formar carbono a menos que a seção de choque fosse astronomicamente alta.",
        "Identificar a previsão teórica genial: Hoyle postulou e físicos em laboratório confirmaram a existência de um estado excitado no C-12 exatamente a 7,654 MeV; essa ressonância quântica permite a síntese eficiente de carbono no cosmos, viabilizando a base de toda a vida orgânica existente."
    ),
    (
        "A evolução química da nossa galáxia é dividida no estudo de populações estelares: Estrelas de População I (estrelas jovens e ricas em metais, como o Sol) e Estrelas de População II (estrelas velhas e pobres em metais pesados, encontradas no halo galáctico e em aglomerados globulares). O que essa distinção cronológica e de composição química revela sobre o ciclo de vida galáctico?",
        "Que as estrelas de População II foram criadas por civilizações alienígenas artificiais.",
        "Que o meio interestelar primitivo continha apenas hidrogênio e hélio; gerações sucessivas de estrelas de vida curta forjaram e dispersaram elementos pesados via supernovas, enriquecendo progressivamente as nuvens que formaram as estrelas mais jovens.",
        "Que todas as estrelas do Universo foram formadas exatamente no mesmo instante há 4,6 bilhões de anos.",
        "Que as estrelas ricas em metais perdem sua massa para o vácuo interestelar em menos de um século.",
        "B",
        "Analisar o conceito de metalicidade na astronomia: em astrofísica, 'metais' são todos os elementos mais pesados que o hélio. Estrelas antigas (População II) condensaram-se a partir de gás primordial pouco contaminado por supernovas antigas.",
        "Compreender a reciclagem de matéria cósmica: supernovas e nebulosas planetárias enriquecem ciclicamente o gás galáctico; o Sol (População I) é uma estrela de terceira geração que nasceu em uma nebulosa enriquecida com ferro, silício e oxigênio, permitindo a formação de planetas rochosos ao seu redor."
    ),
    (
        "Estrelas supergigantes com massas iniciais entre 10 e 20 massas solares ejetam grandes volumes de matéria em intensos ventos estelares antes de colapsarem. Se uma estrela dessa faixa tiver sua camada externa rica em hidrogênio completamente arrancada por ventos antes de explodir, sua supernova será espectroscopicamente classificada como:",
        "Supernova Tipo Ia (sem linhas de hidrogênio e com forte silício absorvente).",
        "Supernova Tipo Ib (desprovida de linhas espectrais de hidrogênio, mas rica em hélio).",
        "Supernova Tipo II-P com patamar estendido de hidrogênio recombinante.",
        "Supernova hipertermonuclear de antimatéria pura.",
        "B",
        "Compreender a taxonomia espectral das supernovas de colapso de núcleo: se a estrela progenitora preserva seu envelope de hidrogênio, exibe linhas de Balmer e classifica-se como Tipo II.",
        "Diferenciar Tipo Ib e Ic: estrelas decepadas por ventos intensos (como estrelas Wolf-Rayet) que perderam o hidrogênio explodem como Tipo Ib (com hélio); se também tiverem perdido o hélio, explodem como Tipo Ic."
    ),
    (
        "A aceleração da rotação em estrelas de nêutrons durante o colapso estelar é um dos exemplos mais espetaculares de aplicação das leis da mecânica clássica no cosmos. Se o núcleo de ferro de uma estrela com raio inicial de 10.000 km e período de rotação de 30 dias colapsa para uma estrela de nêutrons de 10 km de raio, qual princípio físico explica sua rotação milissegúndica?",
        "A Lei da Inércia Quântica de Coulomb.",
        "A Conservação do Momento Angular (L = I . omega = constante), onde a colossal redução do momento de inércia (I proportional to R²) força um aumento estonteante na velocidade angular de rotação.",
        "A atração eletrostática exercida pelos anéis de Saturno sobre o núcleo de nêutrons.",
        "O resfriamento térmico instantâneo que congela o tempo segundo a relatividade restrita.",
        "B",
        "Aplicar a conservação do momento angular em sistemas isolados: L = I_1 * omega_1 = I_2 * omega_2. Como o momento de inércia da esfera é I = (2/5) M R², ao reduzir o raio R por um fator de 1.000 (de 10.000 km para 10 km), I é reduzido por um fator de (1.000)² = 10^6.",
        "Deduzir a frequência de rotação resultante: para compensar a queda de 1 milhão de vezes em I, a velocidade angular omega aumenta em 1 milhão de vezes, transformando um giro lento de 30 dias em dezenas de rotações completas por segundo (característica dos pulsares jovens)."
    ),
    (
        "Considere o destino do Universo à medida que todas as estrelas conhecidas completarem seus ciclos evolutivos. Segundo o modelo padrão da astrofísica para a 'Era da Degenerescência' (daqui a ~10^14 anos cósmicos), qual será a população estelar remanescente no cosmos?",
        "Apenas estrelas azuis gigantescas de sequência principal em fusão acelerada.",
        "Apenas cadáveres estelares frios: anãs brancas resfriadas (anãs negras), estrelas de nêutrons desmagnetizadas, buracos negros e anãs marrons que nunca acenderam.",
        "Planetas gigantes gasosos que se fundirão em uma única estrela infinita de hidrogênio.",
        "O Universo voltará instantaneamente às condições de plasma do Big Bang em temperatura de Planck.",
        "B",
        "Compreender a cronologia cosmológica de longo prazo de Adams e Laughlin: quando as reservas de gás interestelar se esgotarem e as anãs vermelhas mais longevas morrerem em ~10^13 anos, a formação estelar cessará definitivamente.",
        "Identificar a composição da Era Degenerada: o cosmos será povoado exclusivamente por remanescentes compactos inertes (anãs brancas virando anãs negras, estrelas de nêutrons, anãs marrons e buracos negros) que lentamente interagem gravitacionalmente em escalas de tempo de eons."
    ),
    (
        "No interior de estrelas da sequência principal, o transporte de calor entre o núcleo e a superfície fotosférica ocorre por radiação (fótons) ou por convecção mecânica de fluidos de plasma. Como se estruturam essas zonas de transporte no Sol versus em estrelas supermassivas?",
        "O Sol é 100% convectivo do núcleo à fotosfera, enquanto estrelas massivas não possuem calor interno.",
        "O Sol possui núcleo radiativo circundado por uma zona convectiva externa; estrelas massivas possuem exatamente a configuração oposta (núcleo convectivo turbulento e zona radiativa externa).",
        "Ambas as classes transportam calor exclusivamente por condução metálica direta.",
        "O transporte de energia no Sol é feito unicamente por evaporação de hidrogênio líquido.",
        "B",
        "Analisar o gradiente térmico no Sol: com produção moderada de calor via cadeia p-p, a opacidade permite transporte por radiação do núcleo até cerca de 0,7 R_Sol, onde o resfriamento torna o plasma instável à convecção até a superfície.",
        "Comparar com estrelas massivas: a queima CNO hiperconcentrada gera um fluxo térmico monstruoso no centro, excedendo o gradiente adiabático e gerando um violento núcleo convectivo, cercado por um envelope estável que transporta energia por radiação."
    ),
    (
        "Em buracos negros em rotação (solução de Kerr da relatividade geral), existe uma região situada entre o Horizonte de Eventos e o limite de estaticidade chamada 'Ergosfera'. Qual fenômeno astrofísico notável ocorre no interior da Ergosfera que viabiliza o Processo Penrose de extração de energia?",
        "O tempo corre em sentido contrário permitindo viagens ao passado sem conservação de energia.",
        "O arrasto do referencial espaço-temporal (efeito Lense-Thirring) é tão violento que é fisicamente impossível para qualquer corpo permanecer parado em relação a um observador distante, permitindo extrair energia rotacional do buraco negro.",
        "A matéria transforma-se em fótons que escapam para outras dimensões por tunelamento térmico.",
        "As órbitas de todos os planetas tornam-se retangulares e hipercondensadas em silício.",
        "B",
        "Compreender o arrasto de referenciais em relatividade geral: a rotação do buraco negro de Kerr arrasta o próprio tecido do espaço-tempo ao seu redor (frame dragging).",
        "Analisar o Processo Penrose: na ergosfera, partículas podem adquirir energia orbital negativa em relação ao infinito; se uma partícula se cindir na ergosfera e uma fração cair no buraco negro enquanto a outra escapar, a fração ejetada pode carregar mais energia que a partícula original, drenando momento angular e energia mecânica do buraco negro."
    ),
    (
        "A detecção de lítio em atmosferas estelares é utilizada na astrofísica como um termômetro confiável para diagnosticar anãs marrons versus estrelas anãs vermelhas comuns (o 'Teste do Lítio'). Qual é o fundamento termonuclear desse teste observacional?",
        "O lítio é produzido em quantidades imensas apenas quando a estrela explode como supernova.",
        "O lítio nuclear é facilmente destruído por fusão com prótons a temperaturas modestas (~2,5 milhões de K); como as estrelas misturam seu material por convecção e atingem essas temperaturas, destroem o lítio rapidamente, enquanto as anãs marrons de baixa massa nunca o destroem, preservando-o intacto.",
        "O lítio repele campos eletromagnéticos, tornando anãs marrons invisíveis ao infravermelho.",
        "As estrelas da sequência principal utilizam lítio como combustível principal por trilhões de anos.",
        "B",
        "Compreender a destruição do lítio: o núcleo de Li-7 funde-se com um próton a temperaturas de apenas 2,5 x 10^6 K, sendo o primeiro elemento a ser incinerado.",
        "Aplicar ao diagnóstico de corpos subestelares: em anãs vermelhas totalmente convectivas, todo o lítio da estrela é ciclicamente levado ao centro e destruído nos primeiros 100 milhões de anos; se um objeto de baixa luminosidade ainda exibe linhas espectrais de lítio após essa idade, sua massa é insuficiente para fusão estável (< 0,06 M_Sol), confirmando sua identidade como anã marrom."
    ),
    (
        "O colapso gravitacional de uma protoestrela é temporariamente freado ao longo de sua trajetória no diagrama H-R (Trilhas de Hayashi e Henyey). O que marca o término da fase protoestelar e o início definitivo da fase de estrela adulta na Sequência Principal?",
        "A colisão da protoestrela com um planeta gigante gasoso vizinho.",
        "O alcance de temperatura central suficiente (~10 a 15 milhões de K) para que a taxa de geração de energia nuclear compense integralmente as perdas radiativas da superfície, estancando a contração gravitacional e estabelecendo o equilíbrio hidrostático duradouro.",
        "O congelamento total da fotosfera com formação de calotas polares de gelo de metano.",
        "A emissão de feixes contínuos de raios gama em rotação sincrônica com a Terra.",
        "B",
        "Compreender a fase de contração pré-sequência principal: na trilha de Hayashi, a protoestrela brilha convertendo energia potencial gravitacional em calor enquanto contrai.",
        "Identificar o marco da ZAMS: quando a temperatura e pressão no núcleo detonam a fusão estável do hidrogênio, a energia nuclear gerada iguala a luminosidade superficial radiada; a contração cessa e a estrela atinge o equilíbrio hidrostático na sequência principal."
    ),
    (
        "Estrelas extremamente massivas (M > 130 a 250 massas solares) podem sofrer um tipo único de cataclismo cósmico denominado 'Supernova por Instabilidade de Pares' (Pair-Instability Supernova). Qual fenômeno da física quântica no núcleo da estrela desencadeia essa aniquilação total sem deixar nenhum buraco negro remanescente?",
        "A desintegração de todos os átomos de ferro por decaimento beta reverso em plasma frio.",
        "A conversão de fótons gama térmicos de altíssima energia em pares de elétron-pósitron (gama + gama -> e⁻ + e⁺), provocando uma súbita queda na pressão de radiação e levando a um colapso que incendeia o oxigênio de forma termonuclearmente incontrolável, desintegrando a estrela inteira.",
        "A atração gravitacional quântica gerada por condensados de bósons de Higgs microscópicos.",
        "A queima supersônica de cristais de diamante no vácuo fotosférico.",
        "B",
        "Analisar o equilíbrio em estrelas hipermassivas: com núcleos extremamente quentes (> 10^9 K), a pressão de radiação dos fótons gama sustenta o núcleo contra a gravidade monumental.",
        "Identificar a perda catastrófica de suporte: quando os fótons gama ganham energia suficiente para produzir pares elétron-pósitron (produção de pares), a pressão de radiação desaba repentinamente; o núcleo colapsa bruscamente, superaquecendo a fusão de oxigênio de modo tão violento que a energia liberada supera a energia de ligação gravitacional de toda a estrela, pulverizando-a sem deixar nenhum resíduo compacto."
    ),
    (
        "Um astrônomo analisa a evolução de duas anãs brancas de massas diferentes: Anã Branca Alpha (0,6 M_Sol) e Anã Branca Beta (1,2 M_Sol). Em relação ao raio geométrico e à densidade média desses dois objetos degenerados, o que a mecânica quântica prediz com absoluta clareza?",
        "Alpha tem raio menor e densidade maior que Beta, pois estrelas menos massivas são mais compactas.",
        "Beta tem raio significativamente menor e densidade média consideravelmente maior que Alpha, pois em matéria degenerada o raio é inversamente proporcional à raiz cúbica da massa (R proportional to M^-1/3).",
        "Ambas possuem exatamente o mesmo raio e a mesma densidade, pois são formadas por carbono puro.",
        "Beta é mil vezes mais volumosa que Alpha em virtude da expansão térmica provocada pela massa maior.",
        "B",
        "Compreender a relação massa-raio em matéria degenerada não-relativística: ao contrário de corpos macroscópicos comuns (onde mais massa resulta em maior volume), na degenerescência eletrônica uma massa maior exerce atração gravitacional mais potente, exigindo maior densidade para que a pressão quântica equilibre o peso (R proportional to M^-1/3).",
        "Concluir comparativamente: a anã branca Beta (1,2 M_Sol), por ser duas vezes mais massiva, é consideravelmente menor em tamanho físico e muito mais densa que a anã branca Alpha (0,6 M_Sol), aproximando-se assintoticamente do raio zero ao atingir o Limite de Chandrasekhar."
    ),
    (
        "Qual é o papel fundamental das pulsações térmicas e do 'terceiro dragado' (third dredge-up) na fase de Ramo Gigante Assintótico (AGB) de estrelas de massa intermediária para a química cósmica e a disseminação de poeira interestelar?",
        "Eles transportam todo o hidrogênio da Terra para a fotosfera de Saturno.",
        "Eles trazem materiais sintetizados no núcleo profundo (carbono recém-fundido e elementos pesados formados por captura lenta de nêutrons - processo s, como bário e zircônio) até a superfície convectiva, onde são soprados por ventos estelares para enriquecer o meio interestelar.",
        "Eles impedem que a estrela esfrie, forçando-a a retornar indefinidamente à sequência principal como anã amarela.",
        "Eles transformam o núcleo de carbono em ouro puro que se cristaliza em cometas gigantes.",
        "B",
        "Compreender a dinâmica da fase AGB: estrelas gigantes avançadas sofrem pulsos térmicos periódicos na queima de hélio em casca, gerando convecção profunda (dragados) que conecta o envelope fotosférico com as zonas de queima nuclear.",
        "Avaliar o impacto químico no meio interestelar: esse mecanismo transporta carbono, oxigênio e elementos sintetizados pelo processo s (como bário, tecnécio e ítrio) para as camadas superficiais, que são ejetadas na nebulosa planetária, semeando as futuras nebulosas moleculares com carbono e poeira refratária essencial para novos sistemas solares."
    )
]

with open("temp_draft.md", "w", encoding="utf-8") as f:
    f.write(f"""---
série: "9º Ano"
disciplina: "Ciências"
unidade_temática: "Terra e Universo"
objeto_de_conhecimento: "{obj}"
habilidades:
  - "{hab}"
ebook_fonte: "{ebook_rel}"
total_exercicios: 60
distribuicao: "20 básicos, 20 intermediários, 20 difíceis"
nivel_dificuldade: "Gradual (Básico ao Difícil)"
tempo_estimado_resolucao: "120 minutos"
status_de_revisao: "Homologado"
palavras_chave:
  - "evolução estelar"
  - "nebulosas e protoestrelas"
  - "fusão nuclear"
  - "sequência principal"
  - "gigantes vermelhas e anãs brancas"
  - "supernovas e estrelas de nêutrons"
  - "buracos negros"
fonte_bibliografica:
  - "BOCZKO, Roberto. Conceitos de Astronomia. São Paulo: Edgard Blücher, 1984."
  - "BRASIL. Ministério da Educação. Base Nacional Comum Curricular: Educação é a Base. Brasília: MEC, 2018."
  - "CANALLE, João Batista Garcia. Olimpíada Brasileira de Astronomia e Astronáutica (OBA): Manual do Professor. Rio de Janeiro: UERJ/OBA, 2021."
  - "CHAISSON, Eric; MCMILLAN, Steve. Astronomy Today. 9. ed. Boston: Pearson, 2018."
  - "OLIVEIRA FILHO, Kepler de Souza; SARAIVA, Maria de Fátima Oliveira. Astronomia e Astrofísica. 4. ed. São Paulo: Livraria da Física, 2017."
---

# Lista de Exercícios: {obj}

## Nível Básico (Questões 01 a 20)

""")

    for i, q in enumerate(basicas, 1):
        enunc, a, b, c, d, gab, exp = q
        f.write(f"""### Questão {i:02d}
<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: basico | objeto: {obj} -->
{enunc}

- (A) {a}
- (B) {b}
- (C) {c}
- (D) {d}

> **Gabarito:** Alternativa ({gab}).
> - **Justificativa:** {exp}

---

""")

    f.write("## Nível Intermediário (Questões 21 a 40)\n\n")

    for i, q in enumerate(intermediarios, 21):
        enunc, a, b, c, d, gab, exp = q
        f.write(f"""### Questão {i:02d}
<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: intermediario | objeto: {obj} -->
{enunc}

- (A) {a}
- (B) {b}
- (C) {c}
- (D) {d}

> **Gabarito:** Alternativa ({gab}).
> - **Justificativa:** {exp}

---

""")

    f.write("## Nível Difícil (Questões 41 a 60)\n\n")

    for i, q in enumerate(dificeis, 41):
        enunc, a, b, c, d, gab, et1, et2 = q
        f.write(f"""### Questão {i:02d}
<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: dificil | objeto: {obj} -->
{enunc}

- (A) {a}
- (B) {b}
- (C) {c}
- (D) {d}

> **Gabarito:** Alternativa ({gab}).
> - **Etapa 1:** {et1}
> - **Etapa 2:** {et2}

---

""")

    f.write("""## Referências

- BOCZKO, Roberto. Conceitos de Astronomia. São Paulo: Edgard Blücher, 1984.
- BRASIL. Ministério da Educação. Base Nacional Comum Curricular: Educação é a Base. Brasília: MEC, 2018.
- CANALLE, João Batista Garcia. Olimpíada Brasileira de Astronomia e Astronáutica (OBA): Manual do Professor. Rio de Janeiro: UERJ/OBA, 2021.
- CHAISSON, Eric; MCMILLAN, Steve. Astronomy Today. 9. ed. Boston: Pearson, 2018.
- OLIVEIRA FILHO, Kepler de Souza; SARAIVA, Maria de Fátima Oliveira. Astronomia e Astrofísica. 4. ed. São Paulo: Livraria da Física, 2017.
""")

print("temp_draft.md gerado com sucesso para o Cap 16!")

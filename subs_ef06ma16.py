# -*- coding: utf-8 -*-
subs_16 = [
    # Q40
    (
        "Durante a correção de uma prova de matemática, o professor notou que um aluno, ao invés de começar a desenhar a partir da origem $(0, 0)$, começou a marcar o ponto inicial $(1, 1)$ como se fosse o zero dos eixos. O aluno queria desenhar um quadrado com os seguintes vértices intencionais: $A(2, 2)$, $B(5, 2)$, $C(5, 5)$ e $D(2, 5)$. Devido ao seu erro de deslocamento na malha quadriculada (considerando $(1, 1)$ como origem em vez de $(0, 0)$), em quais coordenadas reais o professor encontrou o desenho?",
        "Um aluno desenhou um quadrado que deveria ter vértices $A(2, 2)$, $B(5, 2)$, $C(5, 5)$ e $D(2, 5)$. Porém, tomou o ponto $(1, 1)$ como origem em vez de $(0, 0)$, somando 1 a cada coordenada. Em quais coordenadas reais o desenho foi marcado?"
    ),
    # Q41
    (
        "Uma equipe de arquitetos está desenhando a planta de uma nova praça retangular em um software que utiliza o plano cartesiano. Eles já definiram três vértices dessa praça: o primeiro vértice é o ponto A(2, 3), o segundo vértice é o ponto B(10, 3) e o terceiro vértice é o ponto C(10, 8). Sabendo que os lados da praça são paralelos aos eixos coordenados, qual deve ser o par ordenado do quarto vértice D e qual é o perímetro total dessa praça (considerando cada unidade do plano como 1 metro)?",
        "Três vértices de uma praça retangular com lados paralelos aos eixos são A(2, 3), B(10, 3) e C(10, 8). Qual é o par ordenado do quarto vértice D e qual é o perímetro total da praça?"
    ),
    # Q42
    (
        "No desenvolvimento de um jogo de videogame, o programador posiciona os quatro vértices de um obstáculo quadrangular no cenário 2D. As coordenadas informadas no sistema são: P(1, 4), Q(5, 7), R(5, 4) e S(1, 7). O personagem do jogador parte da origem (0, 0) e precisa contornar completamente esse obstáculo caminhando ao longo de suas arestas. Para calcular a energia gasta, o sistema verifica a ordem em que os pontos formam um polígono simples, sem cruzamentos. Qual é a sequência correta de vértices que traça o perímetro do obstáculo adequadamente e qual figura geométrica exata ele forma?",
        "Os vértices de um obstáculo são P(1, 4), Q(5, 7), R(5, 4) e S(1, 7). Qual sequência de vértices percorre o perímetro sem cruzamento de lados e qual figura geométrica plana é formada?"
    ),
    # Q43
    (
        "Um sistema de entregas utiliza drones que se deslocam seguindo rotas plotadas em um plano cartesiano. Um drone inicia sua jornada no ponto central de distribuição, que fica na origem (0, 0). O drone realiza as seguintes movimentações, nesta ordem: avança 6 km para o Norte (direção positiva do eixo y), depois vira à direita e voa 8 km para o Leste (direção positiva do eixo x), desce 3 km para o Sul (direção negativa do eixo y) e finalmente recua 4 km para o Oeste (direção negativa do eixo x), entregando sua encomenda neste ponto final. Após entregar o pacote, se conectarmos a origem, o ponto de virada mais a nordeste, e o ponto de entrega final, que tipo de triângulo formaremos no mapa cartográfico?",
        "Partindo de (0, 0), um drone vai 6 km ao Norte (0, 6), 8 km a Leste (8, 6), desce 3 km ao Sul (8, 3) e recua 4 km a Oeste (4, 3). Conectando a origem (0, 0), o ponto mais a nordeste (8, 6) e o ponto final (4, 3), que tipo de triângulo é formado?"
    ),
    # Q44
    (
        "Mariana está decorando a parede de seu quarto com adesivos em formato de estrelas e desenhou um plano cartesiano na parede para guiar a aplicação. Ela quer colar quatro estrelas de modo que elas formem os vértices de um paralelogramo (quadrilátero com lados opostos paralelos). Ela colou a primeira estrela no ponto M(3, 2), a segunda em N(8, 2) e a terceira em O(10, 6). Para que a figura formada seja perfeitamente um paralelogramo, em qual par ordenado Mariana deverá colar a quarta e última estrela (P)?",
        "Mariana decora seu quarto colando adesivos nas coordenadas M(3, 2), N(8, 2) e O(10, 6). Para fechar um paralelogramo MNOP onde MN é paralelo e congruente ao segmento superior PO, em qual par ordenado ela deve fixar o adesivo P?"
    ),
    # Q45
    (
        "Um engenheiro de trânsito está planejando o desvio de uma avenida e marca as coordenadas de quatro semáforos no mapa digital da cidade, gerando o polígono ABCD. As coordenadas são A(1, 1), B(4, 1), C(4, 5) e D(1, 5). Por razões de segurança viária, toda a área da intersecção, representada por esse polígono, será expandida simetricamente. Cada vértice será transladado (movido) 3 unidades para a direita (sentido positivo do eixo x) e 2 unidades para baixo (sentido negativo do eixo y). Após essa modificação, qual será o par ordenado que representará o novo vértice C e qual será a forma geométrica da área de intersecção?",
        "O polígono ABCD tem vértices A(1, 1), B(4, 1), C(4, 5) e D(1, 5). Se todos os vértices forem transladados 3 unidades para a direita e 2 para baixo, quais serão as novas coordenadas de C e qual a forma geométrica resultante?"
    ),
    # Q46
    (
        "Na aula de robótica educacional, os alunos programaram um robô desenhista. Eles inseriram um código para que o robô, equipado com uma caneta, marcasse os pontos de um polígono no papel quadriculado. As instruções fornecidas ao processador do robô foram: \"Iniciar no ponto (2, 2); mover para a coordenada com abscissa 9 e mesma ordenada; mover para a coordenada com ordenada 6 e mesma abscissa atual; mover para o ponto com abscissa 5 e mesma ordenada atual; por fim, retornar em linha reta para o ponto inicial\". Ao final da execução, quantos vértices o polígono desenhado possuirá e qual forma específica foi esboçada?",
        "Um robô traça os pontos (2, 2) -> (9, 2) -> (9, 6) -> (5, 6) -> e retorna a (2, 2). Quantos vértices esse polígono possui e qual é a sua classificação geométrica?"
    ),
    # Q47
    (
        "Um grupo de escoteiros participa de uma caça ao tesouro em um acampamento. O mapa foi divido por um enorme plano cartesiano pintado no solo. A primeira pista diz que um fragmento do mapa está localizado no ponto exato que corresponde à interseção das diagonais de um terreno quadrangular reservado. Os quatro cantos desse terreno têm as marcações: Canto A(1, 2), Canto B(7, 2), Canto C(7, 8) e Canto D(1, 8). Com base no estudo cartesiano de polígonos simétricos, qual deve ser o par ordenado que representa o ponto central onde os escoteiros encontrarão o fragmento e qual o comprimento da lateral direita do terreno?",
        "Um terreno quadrado tem vértices A(1, 2), B(7, 2), C(7, 8) e D(1, 8). Qual é o ponto de interseção de suas diagonais (ponto central) e qual é o comprimento de seu lado direito (segmento BC)?"
    ),
    # Q48
    (
        "Uma empresa de logística rural monitora suas plantações de milho utilizando satélites que dividem o território em um grid cartesiano rigoroso. Uma praga foi identificada em uma zona delimitada por três torres de vigia. A Torre T1 está em (2, 2), a Torre T2 está em (14, 2) e a Torre T3 está em (8, 10). O sistema aciona automaticamente a pulverização de defensivos agrícolas dentro da área triangular formada por essas torres. Para garantir eficiência, o agrônomo precisa calcular a área de cobertura desse triângulo. Sabendo que cada unidade do mapa equivale a 1 quilômetro no mundo real, qual a área total coberta pela ação do sistema e qual é a altura desse triângulo em relação à base horizontal?",
        "Três torres formam um triângulo nos pontos T1(2, 2), T2(14, 2) e T3(8, 10). Considerando a base horizontal T1T2, qual é a altura do triângulo e qual é a sua área total em unidades quadradas?"
    ),
    # Q49
    (
        "Durante a elaboração do projeto de uma piscina olímpica, a arquiteta esboçou o formato da piscina, o solário e o pátio de máquinas em um software CAD. Para a piscina, que tem formato retangular, ela informou as coordenadas de apenas dois vértices que representam os cantos de uma de suas diagonais: o ponto inferior esquerdo A(3, 4) e o ponto superior direito C(11, 8). Sabendo que todos os lados da piscina devem ser rigidamente paralelos aos eixos x e y do projeto, determine as coordenadas dos dois vértices faltantes (B e D) e identifique o número de unidades de comprimento do perímetro da piscina para encomendar as bordas antiderrapantes.",
        "Uma arquiteta projeta uma piscina retangular cujos cantos opostos de uma diagonal são A(3, 4) e C(11, 8). Sabendo que as bordas seguem os eixos cartesianos, determine os outros dois cantos (B e D) e a medida do perímetro total da piscina."
    ),
    # Q50
    (
        "Uma exposição de arte digital projetará uma imagem na parede do museu. O sistema mapeia os cantos da imagem na parede usando um plano cartesiano. Inicialmente, a imagem formaria o retângulo dado por P(2, 2), Q(6, 2), R(6, 5) e S(2, 5). O curador achou a imagem pequena e ordenou uma \"ampliação\" no painel de controle. O novo comando pede para multiplicar todas as abscissas e todas as ordenadas dos vértices iniciais pelo número 2. Após a aplicação desse comando de multiplicação, qual será a nova área ocupada pela projeção em comparação com a área ocupada inicialmente?",
        "Um retângulo tem vértices P(2, 2), Q(6, 2), R(6, 5) e S(2, 5). Se multiplicarmos todas as coordenadas por 2, qual será a nova área da figura comparada à área inicial?"
    ),
    # Q51
    (
        "Em uma fazenda automatizada, um trator robótico precisa demarcar um terreno poligonal hexagonal. O computador de bordo recebe seis coordenadas ordenadas que devem ser interligadas: H1(1, 4), H2(3, 7), H3(7, 7), H4(9, 4), H5(7, 1) e H6(3, 1). Um estudante de agronomia analisou o mapa e notou a presença de propriedades simétricas impressionantes neste polígono. Avaliando exclusivamente as características cartesianas dos vértices, qual é a distância entre as retas paralelas superior e inferior que compõem este hexágono, e qual a largura máxima extrema da figura ao longo do eixo horizontal?",
        "Um hexágono possui vértices H1(1, 4), H2(3, 7), H3(7, 7), H4(9, 4), H5(7, 1) e H6(3, 1). Qual é a distância vertical entre o topo (y=7) e a base (y=1), e qual a largura máxima horizontal (entre x=1 e x=9)?"
    ),
    # Q52
    (
        "Um aluno decidiu usar o plano cartesiano para desenhar a primeira letra de seu nome, a letra 'C', preenchendo as arestas externas. Para compor essa forma peculiar, ele utilizou um polígono não convexo traçado com 8 vértices precisos, na seguinte ordem de ligação: (2, 2) → (6, 2) → (6, 3) → (3, 3) → (3, 6) → (6, 6) → (6, 7) → (2, 7) → retornando a (2, 2). Ao calcular o perímetro completo da borda que compõe essa letra 'C', considerando a grade métrica como base, qual o valor linear que o aluno encontrou?",
        "Um polígono tem vértices ordenados: (2, 2) -> (6, 2) -> (6, 3) -> (3, 3) -> (3, 6) -> (6, 6) -> (6, 7) -> (2, 7) -> (2, 2). Somando os comprimentos de todos os seus lados na malha, qual é o seu perímetro?"
    ),
    # Q53
    (
        "Durante um projeto escolar sobre navegação marítima, Carlos plotou as localizações de quatro faróis iluminadores em um quadrante cartesiano. Farol Alpha: (3, 10). Farol Bravo: (3, 4). Farol Charlie: (9, 4). O professor propôs um desafio: posicionar o Farol Delta de maneira que a área cercada por eles forme exatamente um trapézio retângulo, sabendo que as bases paralelas do trapézio devem estar no sentido vertical (paralelas ao eixo y) e a base menor deve ter metade do comprimento da base maior. Além disso, a altura do trapézio deve ser suportada no eixo horizontal inferior. Qual par ordenado atende a todos esses rigorosos critérios arquitetônicos para o Farol Delta?",
        "Três vértices de um trapézio retângulo são A(3, 10), B(3, 4) e C(9, 4). A base vertical maior AB mede 6 unidades. Para que a base menor vertical a partir de C meça metade de AB (3 unidades para cima), qual deve ser o vértice Delta?"
    ),
    # Q54
    (
        "Uma artesã projeta vitrais coloridos sobrepondo formas geométricas. Em seu molde quadriculado, ela primeiramente corta um vidro em formato de quadrado cujos vértices são (1, 1), (5, 1), (5, 5) e (1, 5). Posteriormente, para criar um efeito estético de estrela no centro, ela desenha um losango no interior desse quadrado usando, rigorosamente, os pontos médios de cada um dos quatro lados do quadrado como vértices do losango. Para encomendar a tinta exata, ela precisa catalogar as coordenadas desses quatro novos vértices do losango interior. Quais são, precisamente, as coordenadas de todos os vértices da forma de vidro interna recortada pela artesã?",
        "Um quadrado tem vértices (1, 1), (5, 1), (5, 5) e (1, 5). Quais são as coordenadas dos pontos médios de seus quatro lados, que formam os vértices de um losango inscrito?"
    ),
    # Q55
    (
        "Um torneiro mecânico vai programar uma máquina de corte a laser que opera em um ambiente cartesiano CNC (Comando Numérico Computadorizado). O projeto exige o corte de uma placa de metal que tenha, inicialmente, a forma de uma letra L grossa (polígono não convexo de seis lados). Os pontos fornecidos pela engenharia são: A(0, 0); B(6, 0); C(6, 2); D(2, 2); E(2, 8); F(0, 8). Antes de iniciar o corte, o torneiro detecta que houve um erro nas medidas, e a peça precisa ser \"esticada\" uniformemente na sua altura, somando-se 4 unidades adicionais a todas as ordenadas de pontos que possuam coordenada y superior a 0, sem modificar a largura. Com as coordenadas corrigidas e operantes, qual será o valor do novo perímetro recortado pelo feixe de laser da máquina?",
        "Uma chapa tem vértices A(0, 0), B(6, 0), C(6, 2), D(2, 2), E(2, 8) e F(0, 8). Aumentando em 4 unidades as ordenadas de todos os pontos com y > 0 (C, D, E e F), qual será o novo perímetro da figura?"
    ),
    # Q56
    (
        "O síndico de um condomínio deseja pintar uma faixa de segurança especial na quadra poliesportiva, cuja geometria é registrada em um diagrama cartesiano arquivado. A zona de segurança será delimitada pelo encontro de duas formas geométricas que ele marcou separadamente. A Forma 1 é um retângulo de vértices (2, 2), (8, 2), (8, 5) e (2, 5). A Forma 2 é outro retângulo de vértices (6, 1), (10, 1), (10, 4) e (6, 4). O pintor cobrou um orçamento de 10 reais para cada unidade de quadrado (área) resultante estritamente da *sobreposição* (intersecção) entre as duas formas. Qual será o custo total, em reais, pago pelo condomínio pela pintura da zona sobreposta?",
        "Dois retângulos se intersectam: R1 de vértices (2, 2) a (8, 5) e R2 de vértices (6, 1) a (10, 4). Qual é a área da região de sobreposição (interseção) entre os dois retângulos e quanto custará pintá-la a 10 reais por unidade de área?"
    ),
    # Q57
    (
        "Em uma gincana de matemática avançada, o mediador fornece as coordenadas de três vértices de um quadrilátero qualquer: A(-2, 1), B(4, 1) e C(2, 6). Os participantes são desafiados a localizar uma coordenada misteriosa para o vértice D, impondo que a figura final não precisa possuir paralelismo, mas deve ser estritamente convexa e sua borda externa (perímetro), desenhada na ordem A-B-C-D-A, não pode, em hipótese alguma, possuir linhas que se cruzem gerando laços (como uma ampulheta ou borboleta). Dentre as opções ofertadas no painel eletrônico, qual coordenada de D atende ao desafio formando um polígono simples?",
        "Três vértices de um quadrilátero convexo simples são A(-2, 1), B(4, 1) e C(2, 6). Qual coordenada para D completa o quadrilátero ABCD mantendo-o convexo e sem cruzamento de lados?"
    ),
    # Q58
    (
        "Na confecção de uma colcha de retalhos inspirada em grafismos, um tecelão digitalizou o padrão de costura usando uma malha quadriculada no computador. O molde de um painel de tecido amarelo é determinado pelos vértices A(2, 3), B(2, 10), C(8, 10) e D(8, 7). O tecelão percebe que a máquina agulheira falhou ao fechar o polígono ligando diretamente o vértice D ao vértice A de forma diagonal. Isso resultou em uma sobra triangular que não será preenchida pela cor amarela. Sabendo que o quadrado original que originou esse retalho teria os vértices indo de (2, 3) até (8, 10) gerando ângulos retos constantes, qual a área, em unidades, desse pedaço trapezoidal amarelo de tecido desenhado na máquina?",
        "Um trapézio retângulo tem vértices A(2, 3), B(2, 10), C(8, 10) e D(8, 7). O lado vertical AB mede 7 unidades, o lado horizontal BC mede 6 unidades e o lado vertical CD mede 4 unidades. Qual é a área desse trapézio?"
    ),
    # Q59
    (
        "No laboratório de computação gráfica, um estudante tenta desenhar um octógono estelar gerando espelhamentos em torno da origem. Ele desenha um primeiro retângulo de base fina e comprida definindo os vértices R1(1, 1), R2(7, 1), R3(7, 2) e R4(1, 2). O professor pede que ele rotacione toda essa forma perfeitamente em 90 graus no sentido anti-horário em torno da origem (0,0) para cruzar a forma original. Considerando as regras de rotação cartesiana (em que um ponto de coordenadas (x, y) rotacionado 90 graus anti-horário se transforma matematicamente no ponto (-y, x)), quais serão as coordenadas da nova imagem do vértice R2 e do vértice R3, respectivamente, após a ordem de rotação?",
        "Ao rotacionar os pontos R2(7, 1) e R3(7, 2) em 90 graus no sentido anti-horário em torno da origem (0, 0), aplicando a transformação (x, y) -> (-y, x), quais serão as novas coordenadas obtidas?"
    ),
    # Q60
    (
        "A guarda florestal deseja construir um mirante no ponto médio absoluto da fronteira sul de um imenso parque nacional de formato triangular. A representação cartográfica virtual indica que as fronteiras demarcadas do parque conectam os seguintes marcos geodésicos: Marco Central C(12, 16), Marco Leste L(18, 4) e Marco Oeste O(6, 4). Considerando que o segmento de linha que liga o Marco Oeste ao Marco Leste é delimitado como sendo a rigorosa \"Fronteira Sul\" do parque, qual será a coordenada cartesiana perfeita para a construção deste novo mirante e qual é a extensão quilométrica total dessa referida fronteira?",
        "Em um parque triangular com vértices C(12, 16), L(18, 4) e O(6, 4), a fronteira sul é o segmento horizontal OL. Qual é o ponto médio dessa fronteira e qual é a sua extensão total em unidades?"
    )
]

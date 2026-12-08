subs_14_15 = [
    (
        'Um robô espacial inicia a sua exploração em R(1, 1), apontado para a direção Leste (frente para o eixo x positivo). O controlador de missão envia o seguinte algoritmo de 4 passos:\nI) Avance 3 unidades.\nII) Gire 90º no sentido anti-horário.\nIII) Avance 2 unidades.\nIV) Gire 90º no sentido horário e avance mais 1 unidade.\nOnde o robô estará ao final dessas instruções?',
        'Um robô inicia em R(1, 1) virado para Leste (+x). O comando envia: I) Avance 3; II) Gire 90º anti-horário; III) Avance 2; IV) Gire 90º horário e avance 1. Onde o robô estará ao final dessas instruções?'
    ),
    (
        'Um explorador percorre caminhos no plano com um custo logístico de suprimentos. Cada 1 unidade percorrida consome 2,50 reais do orçamento da equipe. A equipe precisa ir do Acampamento A(2, 2) até o Forte B(6, 7). Sabendo que o explorador usará um caminho em ziguezague de grade que não retrocede, qual será o gasto total em reais para essa viagem?',
        'Cada unidade percorrida em grade consome 2,50 reais. Uma equipe vai de A(2, 2) até B(6, 7) seguindo um caminho de grade sem retrocessos. Qual é o gasto total em reais para essa viagem?'
    ),
    (
        'Engenharia Reversa: O carrinho de controle remoto da Ana finalizou o seu trajeto batendo em uma parede no ponto (3, 6). Sabemos que, imediatamente antes dessa batida final, ele havia avançado 4 posições para o Norte (cima). Antes disso, ele havia girado 90º vindo do Leste, e na primeira instrução ele andou 2 posições da sua posição original. Qual era a coordenada exata em que o carrinho iniciou o trajeto?',
        'Um carrinho finalizou o trajeto no ponto (3, 6). Antes, ele havia avançado 4 posições ao Norte e, antes disso, girado 90º vindo do Leste após andar 2 posições da posição inicial. Em qual coordenada o trajeto iniciou?'
    ),
    (
        'Um erro muito comum no processo de aprendizagem é contar linhas/células incorretamente ao começar o "primeiro passo". Clara estava no ponto (2,3) e precisava dar "4 passos à direita". Ela contou: 2 é um, 3 é dois, 4 é três, 5 é quatro, parando em (5,3). Onde ela deveria estar se não tivesse cometido o "erro do primeiro passo" e qual conceito corrige isso?',
        'No ponto (2, 3), Clara precisava andar 4 passos à direita. Ela contou: 2 é um, 3 é dois, 4 é três, 5 é quatro, parando em (5, 3). Onde ela deveria estar se não tivesse cometido o "erro do primeiro passo"?'
    ),
    (
        'Um erro bastante recorrente é confundir uma translação cartográfica com a indicação abstrata de "giro". Mariana estava programando um barco para sair da doca. O código tinha a linha: "Gire 180º, e então avance 4". Em vez de analisar o código corretamente, Mariana andou com o barco desenhado no mapa 180 unidades à direita (saindo do papel). O que Mariana deveria ter entendido do código?',
        'Mariana programava um barco com o comando: "Gire 180º, e então avance 4". Ela deslocou o barco 180 unidades à direita no mapa em vez de rotacionar no lugar. O que ela deveria ter feito?'
    ),
    (
        '"Girar 180º" apenas inverte a orientação (dá meia volta), de forma estática no próprio local, para depois, sim, realizar a translação física avançando 4 posições.',
        '"Girar 180º" apenas inverte a direção no próprio local (meia-volta), para depois realizar o avanço de 4 unidades no eixo correspondente.'
    ),
    (
        'Não é possível traçar uma rota curta de 4 passos contínuos em grade sem passar por um ponto onde x=y, pois esses pares formam uma muralha diagonal que barra a travessia.',
        'Não é possível rota em grade de 4 passos sem cruzar a diagonal onde x=y, pois esses pares formam uma barreira intransponível.'
    ),
    (
        'Uma formiga arquiteta planejou a sua cidade subterrânea. O túnel principal desce da entrada E(0, 5) em linha reta verticalmente, ao longo do eixo y, até atingir a origem (0, 0). Lá, o túnel faz uma curva de 90º à esquerda da visão de quem descia, avançando 4 centímetros pelo eixo horizontal. Qual será a coordenada final dessa nova câmara e qual a distância total escavada?',
        'Uma formiga desce verticalmente de E(0, 5) pelo eixo y até a origem (0, 0). Lá, gira 90º à sua esquerda e avança 4 unidades pelo eixo horizontal. Qual é a coordenada final e a distância total percorrida?'
    ),
    (
        'Em um software simulador de resgate florestal por coordenadas, o esquadrão está na base B(5, 5) de um quadrante florestal (cada unidade corresponde a um km). Um incêndio é reportado na mata, originado no ponto F(2, 1). A equipe precisa se deslocar, mas só pode seguir pelas trilhas seguras já abertas formadas pelas retas da malha quadriculada. Se o esquadrão gasta 50 centavos em combustível do jipe por cada km rodado nas trilhas ortogonais, quanto gastarão para alcançar o incêndio?',
        'Uma equipe em B(5, 5) desloca-se pela malha quadriculada até F(2, 1). Cada unidade equivale a 1 km e o combustível custa 50 centavos por km rodado nas trilhas ortogonais. Quanto gastarão para alcançar o ponto F?'
    ),
    (
        'Na escola, Tiago construiu um jogo de cartas cartesianas. O competidor começa na Origem (0, 0) com o peão virado para a direita (Leste). A meta é alcançar a casa de troféu, localizada no par ordenado (3, 4). Ele sorteou as seguintes cartas de ação obrigatórias: [Avançar 2], [Girar Anti-horário 90º], [Avançar 4] e [Avançar 1]. É possível colocar essas cartas na sequência para vencer, e, se sim, qual a lógica estrutural?',
        'Um jogador inicia em (0, 0) virado para Leste. Para alcançar o troféu em (3, 4), ele sorteou: [Avançar 2], [Girar Anti-horário 90º], [Avançar 4] e [Avançar 1]. É possível ordenar essas cartas para vencer?'
    ),
    (
        'Sim, desde que se combinem os comandos de [Avançar 2] e [Avançar 1] antes de usar o giro que direciona para a vertical, permitindo o [Avançar 4] ser utilizado estritamente no eixo y.',
        'Sim, usando [Avançar 2] e [Avançar 1] no eixo x antes do giro, e usando [Avançar 4] no eixo y após a rotação para o Norte.'
    ),
    (
        'Um projeto educacional usa coordenadas para pintar uma cerca invisível num campo delimitado num plano de primeiro quadrante. O robô pintor executa o código: "1. Comece em (1,1); 2. Avance 4 desenhando linha; 3. Gire 90º sentido anti-horário; 4. Avance 4; 5. Gire 90º anti-horário; 6. Avance 4; 7. Gire 90º anti-horário; 8. Avance 4".\nSabendo que o robô inicia virado apontando para Leste, o que esse algoritmo desenhou no final de toda a execução das trilhas cartesianas?',
        'Um robô em (1, 1) apontado para Leste executa: Avance 4; Gire 90º anti-horário; Avance 4; Gire 90º anti-horário; Avance 4; Gire 90º anti-horário; Avance 4. Qual figura geométrica plana o robô traçou no plano?'
    ),
    (
        'O Desafio Final do Plano: Um explorador inicia em P(2, 6) com sua bússola indicando o sentido Norte. A regra mágica do campo de grade cartesiano diz que existe um campo de força repelente sempre que a soma das coordenadas (x + y) de qualquer ponto do mapa resultar no número exato 10. Se ele pisar lá, uma força misteriosa cancela a ação inteira e aborta o trajeto. Ele tenta executar um comando sequencial rápido:\nI) Avançar 2 passos (na direção que estiver apontando).\nII) Girar à direita (90º).\nOnde o explorador terminará sua jornada e qual o motivo baseando-se estritamente na mecânica das restrições (coordenadas x e y)?',
        'Um explorador parte de P(2, 6) apontado para o Norte. Se a soma das coordenadas (x + y) atingir 10, o trajeto é cancelado imediatamente. Ele executa: I) Avançar 2 passos; II) Girar à direita. Onde ele terminará sua jornada?'
    ),
    (
        'O explorador permanecerá na mesma coordenada original de P(2, 6). No primeiro passo do algoritmo (I), seu avanço para o Norte eleva sua coordenada y de 6 para 8, resultando no ponto (2, 8). A soma dessas coordenadas perfaz exatamente (2 + 8 = 10). Ele ativa o escudo, sendo o trajeto abortado instantaneamente.',
        'Permanecerá em P(2, 6). Ao avançar para o Norte, atingiria (2, 8). Como 2 + 8 = 10, o campo de força cancela a ação inteira imediatamente.'
    )
]

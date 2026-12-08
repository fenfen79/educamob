---
série: "Ensino Médio (Volume Único)"
disciplina: "Matemática"
unidade_tematica: "Álgebra e Geometria Combinatória"
objeto_de_conhecimento: "Teoria dos Grafos: Estruturas, Circuitos e Otimização"
habilidades: ["EM13MAT407"]
ebook_fonte: "teoria-dos-grafos.md"
nivel_dificuldade: "misto"
total_exercicios: 60
distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"
status_revisao: "pendente"
---

# Exercícios - Teoria dos Grafos: Estruturas, Circuitos e Otimização

## Nível Básico (Questões 1 a 20)

<!-- id: q01 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: basico | objeto: teoria-dos-grafos -->
### Questão 1
Durante uma aula introdutória de estruturas discretas, um professor apresenta a definição formal de um grafo como um par ordenado $G = (V, E)$, em que $V$ representa o conjunto de vértices e $E$ representa o conjunto de arestas. Ele escreve na lousa o conjunto de vértices $V = \{A, B, C, D, E\}$ e o conjunto de arestas não orientadas $E = \{\{A, B\}, \{A, C\}, \{B, C\}, \{C, D\}, \{D, E\}\}$. Com base nessas informações, quais são as cardinalidades $|V|$ e $|E|$ deste grafo?

a) $|V| = 4$ e $|E| = 5$
b) $|V| = 5$ e $|E| = 5$
c) $|V| = 5$ e $|E| = 4$
d) $|V| = 6$ e $|E| = 5$
e) $|V| = 5$ e $|E| = 6$

<!-- id: q02 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: basico | objeto: teoria-dos-grafos -->
### Questão 2
Ao analisar o mapa de conexões diretas entre cinco servidores de um datacenter, rotulados como $S_1, S_2, S_3, S_4$ e $S_5$, um administrador de infraestrutura lista os canais bidirecionais ativos. O servidor $S_1$ conecta-se diretamente a $S_2, S_3$ e $S_4$; o servidor $S_2$ conecta-se a $S_1$ e $S_3$; o servidor $S_3$ conecta-se a $S_1, S_2, S_4$ e $S_5$; o servidor $S_4$ conecta-se a $S_1$ e $S_3$; e o servidor $S_5$ conecta-se exclusivamente a $S_3$. Considerando a definição de grau de um vértice $d(v)$ como a quantidade de arestas que nele incidem, qual é o grau do vértice correspondente ao servidor $S_3$?

a) 1
b) 2
c) 3
d) 5
e) 4

<!-- id: q03 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: basico | objeto: teoria-dos-grafos -->
### Questão 3
Um analista de sistemas verifica que os graus dos vértices de um grafo não orientado com 6 nós formam a sequência ordenada $(3, 3, 2, 2, 1, 1)$. Utilizando o Lema dos Apertos de Mão (Teorema Fundamental da Teoria dos Grafos), que estabelece a relação $\sum_{v \in V} d(v) = 2|E|$, quantas arestas possui esse grafo?

a) 6 arestas
b) 4 arestas
c) 8 arestas
d) 12 arestas
e) 14 arestas

<!-- id: q04 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: basico | objeto: teoria-dos-grafos -->
### Questão 4
Na verificação teórica sobre a viabilidade de montagem de malhas elétricas, um engenheiro analisa sequências que poderiam representar os graus dos vértices de um grafo não direcionado com 5 nós. Com base no corolário do Lema dos Apertos de Mão, que exige que em todo grafo a quantidade de vértices com grau ímpar seja necessariamente um número par, qual das sequências a seguir é matematicamente possível de ser realizada?

a) $(4, 3, 3, 2, 1)$
b) $(3, 3, 1, 1, 1)$
c) $(2, 2, 1, 0, 0)$
d) $(3, 2, 2, 1, 0)$
e) $(5, 1, 1, 0, 0)$

<!-- id: q05 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: basico | objeto: teoria-dos-grafos -->
### Questão 5
Diferentes representações visuais de conexões exigem distinções formais na ciência da computação. Em Teoria dos Grafos, a definição rigorosa de um grafo simples estabelece que a estrutura:

a) divide-se compulsoriamente em dois subgrafos isolados e sem comunicação entre suas partes.
b) apresenta obrigatoriamente todos os vértices com o mesmo grau e totalmente interligados entre si.
c) é constituída exclusivamente por arestas orientadas com sentido único de propagação em cada conexão.
d) deve conter pelo menos um laço fechado em cada vértice para assegurar a consistência do sistema.
e) não possui laços (arestas conectando um vértice a si mesmo) nem arestas paralelas (múltiplas arestas entre o mesmo par de vértices).

<!-- id: q06 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: basico | objeto: teoria-dos-grafos -->
### Questão 6
O célebre problema proposto por Leonhard Euler em 1736 envolvia as quatro regiões de terra firme da cidade de Königsberg, banhadas pelo rio Pregel e interligadas por sete pontes. Ao modelar as regiões como vértices e as pontes como arestas, obteve-se um multígrafo em que os graus dos vértices eram 3, 3, 3 e 5. A razão teórica que tornou impossível cruzar cada ponte exatamente uma vez e retornar ao ponto de partida foi:

a) a assimetria na extensão física das pontes ao longo do curso do rio Pregel.
b) a presença de laços ligando uma mesma região territorial diretamente a si mesma.
c) o fato de todos os quatro vértices possuírem grau ímpar, violando a exigência de que todos os vértices tenham grau par para formar um circuito euleriano.
d) a falta de conectividade entre as margens territoriais que dividiam o rio.
e) a formação de circuitos hamiltonianos que bloqueavam o tráfego contínuo nas vias fluviais.

<!-- id: q07 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: basico | objeto: teoria-dos-grafos -->
### Questão 7
Um projeto de telecomunicações avalia a robustez do tráfego de dados entre diversas cidades interligadas por cabos submarinos. No modelo matemático adotado, o grafo que representa a infraestrutura é classificado formalmente como conexo quando:

a) cada par de nós possui uma conexão direta exclusiva sem intermediários.
b) o número total de conexões coincide exatamente com o quadrado da quantidade de estações.
c) o custo financeiro de todas as conexões é rigorosamente homogêneo e invariável.
d) existe pelo menos um caminho ligando qualquer par de vértices da estrutura.
e) inexiste qualquer possibilidade de retorno cíclico entre as rotas existentes.

<!-- id: q08 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: basico | objeto: teoria-dos-grafos -->
### Questão 8
Em um torneio comemorativo de xadrez disputado por 8 participantes, o regulamento estipula que cada enxadrista jogue exatamente uma partida contra cada um dos demais participantes. Modelando os competidores como vértices e as partidas como arestas de um grafo completo $K_8$, o número total de partidas disputadas nessa competição é:

a) 16 partidas
b) 21 partidas
c) 56 partidas
d) 64 partidas
e) 28 partidas

<!-- id: q09 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: basico | objeto: teoria-dos-grafos -->
### Questão 9
Ao descrever formalmente o deslocamento de um pacote de dados em uma rota fechada, analistas utilizam conceitos topológicos fundamentais. Em um grafo simples, uma sequência de vértices $v_1, v_2, \dots, v_k$ representa um ciclo simples quando:

a) todos os vértices e arestas são percorridos exatamente duas vezes consecutivas ao longo do fluxo.
b) o vértice inicial coincide com o final ($v_1 = v_k$), com $k \ge 4$, e todos os vértices intermediários são distintos entre si.
c) as arestas do percurso possuem orientação estrita em sentidos opostos simultaneamente.
d) o percurso passa por todas as arestas do grafo sem retornar ao ponto de origem.
e) o grau de todos os vértices da sequência é igual a 1, impossibilitando ramificações.

<!-- id: q10 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: basico | objeto: teoria-dos-grafos -->
### Questão 10
Para um grupo de estudo formado por 7 estudantes, constrói-se um grafo simples no qual cada vértice representa um integrante e cada aresta representa uma amizade mútua. Sabendo que em um grafo simples não são permitidos laços (amizade de alguém consigo mesmo) nem arestas paralelas (mais de uma ligação entre os mesmos colegas), qual é o grau máximo que qualquer vértice individual pode atingir nessa estrutura?

a) 7
b) 5
c) 6
d) 14
e) 21

<!-- id: q11 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: basico | objeto: teoria-dos-grafos -->
### Questão 11
Uma empresa de limpeza urbana planeja uma rota para um caminhão varredor que deve percorrer cada rua de um bairro exatamente uma vez, iniciando o trajeto na garagem central e finalizando no aterro municipal (dois locais distintos). Representando o mapa do bairro como um grafo conexo em que as vias são as arestas, o Teorema de Euler garante a viabilidade dessa trilha euleriana aberta se, e somente se, o grafo possuir:

a) exatamente dois vértices de grau ímpar, correspondentes aos pontos de partida e de chegada.
b) nenhum vértice de grau ímpar e pelo menos três ciclos hamiltonianos.
c) todos os seus vértices com grau estritamente ímpar para facilitar o fluxo.
d) exatamente quatro vértices de grau ímpar distribuídos pelas extremidades do perímetro.
e) uma quantidade de arestas igual ao dobro do número total de cruzamentos.

<!-- id: q12 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: basico | objeto: teoria-dos-grafos -->
### Questão 12
Um desenhista deseja traçar uma figura geométrica fechada sem tirar o lápis do papel e sem repassar nenhuma linha, iniciando e finalizando o traçado exatamente no mesmo vértice. Modelando as linhas como arestas e os pontos de interseção como vértices de um grafo conexo, a condição necessária e suficiente para que exista esse circuito euleriano é que:

a) exista pelo menos um vértice terminal com grau 1 para iniciar a trajetória.
b) o número de arestas seja estritamente inferior à quantidade de vértices da figura.
c) exatamente dois vértices possuam grau ímpar e todos os demais possuam grau par.
d) todos os vértices da figura possuam grau ímpar e formem um polígono convexo.
e) todos os vértices do grafo possuam grau par.

<!-- id: q13 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: basico | objeto: teoria-dos-grafos -->
### Questão 13
Estudantes de computação debatem as diferenças essenciais entre problemas clássicos de roteamento. A distinção teórica fundamental entre um circuito euleriano e um circuito hamiltoniano em um grafo reside no fato de que:

a) o circuito euleriano só existe em grafos direcionados, ao passo que o circuito hamiltoniano exige grafos não direcionados.
b) o circuito euleriano visita todas as arestas exatamente uma vez, enquanto o circuito hamiltoniano visita todos os vértices exatamente uma vez (retornando à origem).
c) o circuito euleriano exige algoritmos de complexidade NP-completa, enquanto o circuito hamiltoniano é sempre resolvido em tempo linear.
d) o circuito euleriano percorre exclusivamente vértices de grau ímpar, enquanto o hamiltoniano restringe-se a vértices de grau par.
e) o circuito euleriano não admite repetição de vértices, enquanto o hamiltoniano admite repetições ilimitadas de arestas.

<!-- id: q14 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: basico | objeto: teoria-dos-grafos -->
### Questão 14
Na estruturação lógica de um diretório de arquivos em um sistema operacional, pastas e subpastas organizam-se de forma hierárquica sem loops de atalhos, configurando uma árvore matemática conexa. Se esse sistema de diretórios contém exatamente 15 pastas (vértices), a quantidade total de conexões hierárquicas diretas (arestas) que compõem essa estrutura é:

a) 15 conexões
b) 16 conexões
c) 30 conexões
d) 14 conexões
e) 105 conexões

<!-- id: q15 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: basico | objeto: teoria-dos-grafos -->
### Questão 15
A topologia de barramento de uma rede local é modelada como uma árvore para evitar loops de broadcast que poderiam congestionar os switches. De acordo com as definições formais da Teoria dos Grafos, uma árvore é caracterizada como um grafo que é obrigatoriamente:

a) regular e com número de arestas superior ao número de vértices.
b) completo e com todos os vértices de grau ímpar.
c) conexo e acíclico (livre de ciclos).
d) direcionado e contendo múltiplos ciclos fechados.
e) desconexo e dotado de laços em todos os nós.

<!-- id: q16 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: basico | objeto: teoria-dos-grafos -->
### Questão 16
Uma plataforma de entrega conecta um conjunto de entregadores a um conjunto de pedidos a serem transportados. Cada aresta representa a alocação de um pedido a um entregador, inexistindo conexões diretas entre dois entregadores ou entre dois pedidos. Essa estrutura, na qual o conjunto total de vértices $V$ pode ser dividido em dois subconjuntos disjuntos $V_1$ e $V_2$ tais que todas as arestas ligam um elemento de $V_1$ a um elemento de $V_2$, é classificada como:

a) multígrafo com laços.
b) grafo completo.
c) árvore estrita ternária.
d) grafo bipartido.
e) grafo desconexo acíclico.

<!-- id: q17 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: basico | objeto: teoria-dos-grafos -->
### Questão 17
Durante uma análise modular de circuitos eletrônicos integrados, os técnicos isolam uma parte dos componentes para testes funcionais independentes. Seja um grafo original $G = (V, E)$. Um grafo $H = (V', E')$ é formalmente classificado como um subgrafo de $G$ se:

a) $V'$ for um subconjunto de $V$ ($V' \subseteq V$) e $E'$ for um subconjunto de $E$ ($E' \subseteq E$), onde cada aresta de $E'$ possui seus extremos pertencentes a $V'$.
b) o número de vértices de $H$ for estritamente superior ao número de vértices de $G$.
c) todas as arestas de $G$ estiverem presentes em $H$, mesmo que faltem vértices.
d) o grafo $H$ contiver obrigatoriamente mais ciclos que o grafo original $G$.
e) os conjuntos de vértices $V'$ e $V$ forem totalmente disjuntos ($V' \cap V = \emptyset$).

<!-- id: q18 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: basico | objeto: teoria-dos-grafos -->
### Questão 18
Um levantamento cadastral de uma malha viária municipal registrou um grafo conexo de 10 cruzamentos (vértices) e exatamente 13 vias de mão dupla (arestas). Constatou-se que 6 cruzamentos possuem grau 2 e 2 cruzamentos possuem grau 4. Sabendo que os 2 cruzamentos restantes possuem exatamente o mesmo grau $d$, o valor numérico desse grau $d$ é igual a:

a) 2
b) 4
c) 3
d) 5
e) 1

<!-- id: q19 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: basico | objeto: teoria-dos-grafos -->
### Questão 19
Na modelagem de moléculas e redes de comunicação com alta simetria, utilizam-se grafos regulares. Um grafo é dito 3-regular (ou cúbico) quando todos os seus vértices possuem grau igual a 3. Se um grafo simples 3-regular possui exatamente 8 vértices, o número total de arestas que o compõem é:

a) 8 arestas
b) 16 arestas
c) 24 arestas
d) 12 arestas
e) 6 arestas

<!-- id: q20 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: basico | objeto: teoria-dos-grafos -->
### Questão 20
Engenheiros de tráfego analisam uma malha com 6 cruzamentos inicialmente isolados para implantar canaletas de comunicação física. Para garantir que a rede resultante seja conexa (ou seja, que seja possível transitar entre qualquer par de cruzamentos por meio das canaletas), o número mínimo de conexões bidirecionais (arestas) que devem ser instaladas é:

a) 3 conexões
b) 6 conexões
c) 4 conexões
d) 5 conexões
e) 15 conexões

## Gabaritos e Resoluções (Básico)

**Questão 1**
**Gabarito:** B
**Resolução:** A cardinalidade de um conjunto corresponde ao número de elementos que ele contém. O conjunto de vértices é $V = \{A, B, C, D, E\}$, que possui 5 elementos, logo $|V| = 5$. O conjunto de arestas é $E = \{\{A, B\}, \{A, C\}, \{B, C\}, \{C, D\}, \{D, E\}\}$, que possui 5 pares de conexões não ordenadas, logo $|E| = 5$. Portanto, $|V| = 5$ e $|E| = 5$.

**Questão 2**
**Gabarito:** E
**Resolução:** O grau de um vértice $v$, denotado por $d(v)$, é o número de arestas incidentes nele em um grafo simples. Analisando as conexões do servidor $S_3$, ele conecta-se diretamente a $S_1, S_2, S_4$ e $S_5$. Como são 4 conexões ativas distintas, o grau do vértice $S_3$ é exatamente $d(S_3) = 4$.

**Questão 3**
**Gabarito:** A
**Resolução:** Pelo Lema dos Apertos de Mão (Teorema Fundamental da Teoria dos Grafos), a soma dos graus de todos os vértices de um grafo é igual ao dobro do número de arestas: $\sum_{v \in V} d(v) = 2|E|$. Somando os graus dados na sequência: $3 + 3 + 2 + 2 + 1 + 1 = 12$. Logo, temos $2|E| = 12$, de onde se conclui que $|E| = \frac{12}{2} = 6$ arestas.

**Questão 4**
**Gabarito:** D
**Resolução:** Um corolário fundamental do Lema dos Apertos de Mão estabelece que a soma dos graus de todos os vértices é $2|E|$ (um número par). Para que a soma total seja par, a quantidade de vértices com grau ímpar deve ser obrigatoriamente um número par (zero, dois, quatro, etc.). Analisando as opções:
- Na alternativa a: $(4, 3, 3, 2, 1)$ possui 3 graus ímpares (3, 3, 1), cuja soma dá 13 (impossível).
- Na alternativa b: $(3, 3, 1, 1, 1)$ possui 5 graus ímpares, cuja soma dá 9 (impossível).
- Na alternativa c: $(2, 2, 1, 0, 0)$ possui 1 grau ímpar (1), cuja soma dá 5 (impossível).
- Na alternativa d: $(3, 2, 2, 1, 0)$ possui exatamente 2 graus ímpares (3 e 1), totalizando uma soma de 8 (par), o que é perfeitamente viável.
- Na alternativa e: $(5, 1, 1, 0, 0)$ possui 3 graus ímpares, cuja soma dá 7 (impossível).
Logo, a única sequência matematicamente possível é a da alternativa D.

**Questão 5**
**Gabarito:** E
**Resolução:** Por definição formal, um grafo é denominado simples quando é não direcionado e não contém laços (arestas que conectam um vértice a si mesmo, isto é, da forma $\{u, u\}$) nem arestas paralelas ou múltiplas (duas ou mais arestas distintas conectando exatamente o mesmo par de vértices $\{u, v\}$). Grafos que admitem arestas paralelas ou laços são classificados como multigrafos ou pseudografos.

**Questão 6**
**Gabarito:** C
**Resolução:** Leonhard Euler demonstrou que um grafo conexo admite um circuito euleriano (um trajeto fechado que cruza cada aresta exatamente uma vez e retorna ao ponto de partida) se, e somente se, todos os seus vértices tiverem grau par. No problema das Sete Pontes de Königsberg, os quatro vértices representativos das massas de terra possuíam graus 3, 3, 3 e 5. Como todos os quatro vértices possuíam graus ímpares, a existência de um circuito euleriano era topologicamente impossível. Além disso, mesmo para uma trilha euleriana aberta (com início e fim em pontos distintos), o grafo poderia ter no máximo dois vértices de grau ímpar, o que também não ocorria.

**Questão 7**
**Gabarito:** D
**Resolução:** Um grafo é dito conexo quando, para quaisquer dois vértices distintos $u$ e $v$, existe pelo menos um caminho que os conecta através de uma sequência contígua de arestas. Caso existam vértices isolados ou subconjuntos de vértices entre os quais não haja nenhuma rota possível, o grafo é classificado como desconexo e subdivide-se em componentes conexas.

**Questão 8**
**Gabarito:** E
**Resolução:** Um grafo completo com $n$ vértices, denotado por $K_n$, possui uma aresta ligando cada par de vértices distintos. O número total de arestas em $K_n$ é dado pela combinação de $n$ tomados 2 a 2: $|E| = \frac{n(n - 1)}{2}$. Para $n = 8$ participantes: $|E| = \frac{8 \times (8 - 1)}{2} = \frac{8 \times 7}{2} = \frac{56}{2} = 28$ partidas.

**Questão 9**
**Gabarito:** B
**Resolução:** Um ciclo simples é um caminho fechado em que o primeiro vértice coincide com o último ($v_1 = v_k$), com comprimento mínimo de 3 arestas ($k \ge 4$ vértices na representação de sequência com extremos repetidos), e em que todos os vértices intermediários $v_1, v_2, \dots, v_{k-1}$ são distintos entre si, não ocorrendo repetição de nenhuma aresta nem vértice interno.

**Questão 10**
**Gabarito:** C
**Resolução:** Em um grafo simples com $n$ vértices, um determinado vértice não pode conectar-se a si mesmo (ausência de laços) nem possuir conexões duplicadas com um mesmo vizinho (ausência de arestas paralelas). Assim, o número máximo de conexões que um vértice pode estabelecer é com todos os outros $n - 1$ vértices do grafo. Para $n = 7$ estudantes, o grau máximo possível para qualquer vértice individual é $7 - 1 = 6$.

**Questão 11**
**Gabarito:** A
**Resolução:** De acordo com o Teorema de Euler, um grafo conexo admite uma trilha euleriana aberta (um percurso que percorre todas as arestas sem repetições, começando em um vértice e terminando em outro diferente) se, e somente se, contiver exatamente dois vértices de grau ímpar. O trajeto obrigatoriamente se inicia em um desses vértices de grau ímpar e se encerra no outro vértice de grau ímpar, enquanto todos os vértices intermediários devem possuir grau par para garantir que cada entrada no vértice possua uma saída correspondente.

**Questão 12**
**Gabarito:** E
**Resolução:** Um circuito euleriano é uma trilha euleriana fechada, ou seja, inicia e finaliza no mesmo vértice, percorrendo todas as arestas do grafo sem repetições. Pelo Teorema de Euler, um grafo conexo admite um circuito euleriano se, e somente se, todos os seus vértices tiverem grau par. Cada vez que o percurso passa por um vértice, consome duas arestas (uma de entrada e uma de saída); portanto, a paridade par em todos os nós é uma condição necessária e suficiente.

**Questão 13**
**Gabarito:** B
**Resolução:** A distinção central entre os dois conceitos está no objeto de exaustão: o circuito euleriano busca percorrer todas as arestas do grafo exatamente uma vez, podendo revisitar vértices se necessário. Já o circuito hamiltoniano busca visitar todos os vértices do grafo exatamente uma vez (retornando ao vértice de partida), sem a necessidade nem a obrigação de percorrer todas as arestas existentes. Enquanto a existência de circuito euleriano é verificada em tempo linear observando apenas a paridade dos graus, o problema de encontrar um circuito hamiltoniano pertence à classe NP-completo.

**Questão 14**
**Gabarito:** D
**Resolução:** Uma propriedade matemática invariante de qualquer árvore com $V$ vértices é que ela possui exatamente $|E| = |V| - 1$ arestas. Trata-se da quantidade mínima de arestas necessária para manter todos os vértices conectados sem formar ciclos. Como o sistema de diretórios possui 15 pastas ($|V| = 15$), a quantidade de conexões é dada por $|E| = 15 - 1 = 14$ arestas.

**Questão 15**
**Gabarito:** C
**Resolução:** Na Teoria dos Grafos, a definição formal e rigorosa de uma árvore é a de um grafo conexo e acíclico. A conectividade garante que exista um caminho entre qualquer par de nós, e a condição acíclica assegura a inexistência de ciclos (loops fechados), resultando em um caminho único e bem definido entre quaisquer dois vértices da árvore.

**Questão 16**
**Gabarito:** D
**Resolução:** Um grafo é denominado bipartido quando o conjunto de vértices $V$ pode ser particionado em dois subconjuntos disjuntos e independentes $V_1$ e $V_2$ ($V_1 \cup V_2 = V$ e $V_1 \cap V_2 = \emptyset$), de tal modo que cada aresta do grafo conecte um vértice pertencente a $V_1$ a um vértice pertencente a $V_2$. Não existem arestas ligando dois vértices que estejam dentro do mesmo subconjunto.

**Questão 17**
**Gabarito:** A
**Resolução:** Por definição formal, dado um grafo $G = (V, E)$, um grafo $H = (V', E')$ é dito subgrafo de $G$ se e somente se o conjunto de vértices de $H$ for subconjunto dos vértices de $G$ ($V' \subseteq V$) e o conjunto de arestas de $H$ for subconjunto das arestas de $G$ ($E' \subseteq E$), garantindo-se que toda aresta em $E'$ tenha suas duas extremidades contidas em $V'$.

**Questão 18**
**Gabarito:** C
**Resolução:** O grafo possui 10 vértices e 13 arestas. Pelo Lema dos Apertos de Mão, a soma de todos os graus é o dobro do número de arestas: $\sum d(v) = 2 \times |E| = 2 \times 13 = 26$. Temos 6 vértices com grau 2, 2 vértices com grau 4 e 2 vértices com grau desconhecido $d$. Montando a equação da soma dos graus:
$6 \times 2 + 2 \times 4 + 2 \times d = 26$
$12 + 8 + 2d = 26$
$20 + 2d = 26 \implies 2d = 26 - 20 = 6 \implies d = 3$.
Portanto, os dois cruzamentos restantes possuem grau 3.

**Questão 19**
**Gabarito:** D
**Resolução:** Um grafo é regular de grau $k$ (ou $k$-regular) quando todos os seus vértices possuem exatamente grau $k$. Para um grafo 3-regular com $n = 8$ vértices, a soma de todos os graus é: $\sum d(v) = 8 \times 3 = 24$. Aplicando o Lema dos Apertos de Mão: $\sum d(v) = 2|E| \implies 24 = 2|E| \implies |E| = \frac{24}{2} = 12$ arestas.

**Questão 20**
**Gabarito:** D
**Resolução:** Para que um grafo com $n$ vértices seja conexo, a configuração que utiliza a menor quantidade possível de arestas é uma árvore geradora, que conecta todos os vértices de forma acíclica e minimal. Qualquer árvore com $n$ vértices possui exatamente $n - 1$ arestas. Portanto, para $n = 6$ cruzamentos, o número mínimo de arestas necessárias para garantir a conectividade de toda a malha é $6 - 1 = 5$ conexões.

## Nível Intermediário (Questões 21-40)<!-- id: q21 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: intermediario | objeto: teoria-dos-grafos -->
### Questão 21
Um drone autônomo de inspeção linear foi programado para monitorar as vias de manutenção de uma subestação de energia elétrica. A malha de vias forma um grafo conexo com 8 interseções (vértices de $V_1$ a $V_8$). O operador verifica os graus das interseções: seis delas têm grau 4 e duas têm grau 3. Para economizar bateria, o drone deve percorrer cada via de manutenção exatamente uma vez, sem repetir nenhum trecho. Com base no Teorema de Euler sobre percursos eulerianos, é correto afirmar que o drone:

a) Não conseguirá cobrir todas as vias sem repetições, pois percursos eulerianos exigem que todos os vértices sejam ímpares.
b) Conseguirá realizar o percurso completo se, e somente se, iniciar em um dos vértices de grau 3 e terminar no outro de grau 3.
c) Conseguirá realizar um circuito fechado saindo de qualquer vértice e retornando obrigatoriamente a ele.
d) Poderá realizar a inspeção completa iniciando e terminando em qualquer um dos seis vértices que possuem grau 4.
e) Precisará duplicar o trajeto em pelo menos quatro vias para viabilizar a cobertura total da malha da subestação.

<!-- id: q22 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: intermediario | objeto: teoria-dos-grafos -->
### Questão 22
A malha de tubulações de escoamento de um polo petroquímico é modelada por um grafo conexo regular de grau $k = 4$, composto por 10 estações de processamento (vértices). Para efetuar a limpeza preventiva de todas as tubulações sem desperdício de tempo operacional, a gerência enviará um dispositivo de desobstrução que deve passar por cada tubulação exatamente uma vez. Sabe-se que o custo fixo de manutenção preventiva é de 450 reais por tubulação inspecionada. Analisando as propriedades topológicas e operacionais dessa rede, conclui-se que o dispositivo poderá:

a) Concluir a rota sem repetições apenas se iniciar e terminar em estações distintas, com custo total de 4.500 reais.
b) Percorrer todas as tubulações exatamente uma vez retornando à estação de origem, totalizando 20 tubulações com custo de 9.000 reais.
c) Percorrer no máximo 19 tubulações sem repetições, exigindo a instalação de uma tubulação adicional de retorno.
d) Percorrer todas as tubulações exatamente uma vez retornando à origem, totalizando 40 tubulações com custo de 18.000 reais.
e) Realizar a inspeção completa de 10 tubulações com início e fim no mesmo ponto, totalizando um custo de 4.500 reais.

<!-- id: q23 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: intermediario | objeto: teoria-dos-grafos -->
### Questão 23
Uma rede de comunicação crítica entre 7 bases de monitoramento ambiental costeiro foi inicialmente estruturada como um grafo completo $K_7$, de modo que cada base mantinha um enlace de rádio direto e dedicado com todas as demais. Contudo, em virtude de contingenciamentos de energia, a equipe técnica desativou 6 enlaces de transmissão, assegurando que o sistema permanecesse conexo. O número de enlaces ativos remanescentes e a quantidade de enlaces excedentes em relação ao número mínimo indispensável para manter a conectividade entre todas as 7 bases são, respectivamente:

a) 14 enlaces ativos e 7 enlaces excedentes.
b) 21 enlaces ativos e 15 enlaces excedentes.
c) 15 enlaces ativos e 9 enlaces excedentes.
d) 15 enlaces ativos e 8 enlaces excedentes.
e) 12 enlaces ativos e 6 enlaces excedentes.

<!-- id: q24 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: intermediario | objeto: teoria-dos-grafos -->
### Questão 24
Na modelagem de um sistema de balanceamento de tráfego entre 4 servidores locais ($S_1, S_2, S_3, S_4$), as conexões diretas bidirecionais são descritas pela matriz de adjacência binária $A$:
$$A = \begin{pmatrix} 0 & 1 & 1 & 0 \\ 1 & 0 & 1 & 1 \\ 1 & 1 & 0 & 1 \\ 0 & 1 & 1 & 0 \end{pmatrix}$$
Um analista de infraestrutura precisa determinar a quantidade de caminhos de comprimento exatamente 2 (isto é, rotas compostas por dois saltos intermediados por exatamente um servidor) partindo de $S_1$ e chegando até $S_4$. O número total dessas rotas é igual a:

a) 2
b) 1
c) 3
d) 4
e) 0

<!-- id: q25 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: intermediario | objeto: teoria-dos-grafos -->
### Questão 25
Um arquiteto de hardware projeta a interconexão de dados entre uma camada de 5 registradores de entrada ($X$) e uma camada de 4 unidades lógicas de execução ($Y$). Cada registrador de $X$ conecta-se diretamente a todas as unidades de $Y$, mas não há enlaces entre registradores de uma mesma camada nem entre unidades de execução entre si. Essa configuração modela formalmente o grafo bipartido completo $K_{5, 4}$. A respeito das propriedades estruturais desse grafo, assinale a afirmação correta:

a) O grafo possui 9 arestas e contém ciclos de comprimento 3 resultantes do cruzamento mútuo entre as camadas.
b) O grafo possui 20 arestas e não contém nenhum ciclo de comprimento ímpar (como triângulos ou pentágonos).
c) O grafo possui 20 arestas e seu menor ciclo fechado possui comprimento estritamente igual a 3 arestas.
d) O grafo possui 9 vértices e admite um circuito euleriano fechado, pois a soma total dos vértices é ímpar.
e) O grafo possui 40 arestas, pois a comunicação bidirecional duplica a contagem das arestas na representação simples.

<!-- id: q26 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: intermediario | objeto: teoria-dos-grafos -->
### Questão 26
Uma concessionária de telecomunicações implantou uma rede de fibra óptica em topologia de árvore para conectar 12 subestações regionais sem ciclos redundantes. Levantamentos técnicos constataram que 7 dessas subestações são terminais da rede (folhas da árvore, portanto com grau 1). Entre as 5 subestações restantes, quatro apresentam grau exatamente igual a 3. O grau da quinta subestação restante nessa topologia é igual a:

a) 1
b) 2
c) 3
d) 4
e) 5

<!-- id: q27 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: intermediario | objeto: teoria-dos-grafos -->
### Questão 27
O comitê organizador de um simpósio acadêmico internacional deseja estruturar um percurso contínuo de visitação técnica para 6 centros de pesquisa ($C_1, C_2, C_3, C_4, C_5, C_6$). O objetivo é estabelecer um circuito hamiltoniano, isto é, uma rota fechada que visite cada um dos 6 centros exatamente uma vez e retorne ao ponto de partida. Sabe-se que a malha de traslados diretos é um grafo simples com 6 vértices. De acordo com o Teorema de Dirac, qual é o grau mínimo $k$ que cada um dos vértices deve possuir para garantir teoricamente a existência desse circuito hamiltoniano?

a) $k = 2$
b) $k = 3$
c) $k = 4$
d) $k = 5$
e) $k = 6$

<!-- id: q28 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: intermediario | objeto: teoria-dos-grafos -->
### Questão 28
Para interligar 6 ilhas marítimas ($A, B, C, D, E, F$), uma empresa de energia instalará cabos elétricos submarinos. As distâncias em quilômetros entre os pares de ilhas com viabilidade de conexão direta são representadas pelos pesos das seguintes arestas: $(A, B) = 3$, $(A, C) = 5$, $(B, C) = 2$, $(B, D) = 6$, $(C, D) = 4$, $(C, E) = 7$, $(D, E) = 3$, $(D, F) = 8$ e $(E, F) = 5$. A equipe aplicará o Algoritmo de Kruskal para obter uma Árvore Geradora Mínima (MST). Ao executar ordenadamente o algoritmo, qual aresta de peso 5 deve ser obrigatoriamente rejeitada por formar um ciclo fechado e qual é o comprimento total da rede obtida?

a) Rejeita-se a aresta $(E, F)$; comprimento total = 17 km.
b) Rejeita-se a aresta $(B, D)$; comprimento total = 19 km.
c) Rejeita-se a aresta $(A, C)$; comprimento total = 22 km.
d) Rejeita-se a aresta $(A, C)$; comprimento total = 17 km.
e) Rejeita-se a aresta $(C, E)$; comprimento total = 15 km.

<!-- id: q29 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: intermediario | objeto: teoria-dos-grafos -->
### Questão 29
Em um centro logístico de triagem de cargas, as esteiras rolantes interligam um setor $A$ composto por 6 plataformas de descarregamento a um setor $B$ com $n$ plataformas de despacho rodoviário. Cada plataforma de $A$ conecta-se a todas as plataformas de $B$, inexistindo conexões internas entre plataformas de um mesmo setor, o que caracteriza um grafo bipartido completo $K_{6, n}$. Para que um sensor óptico móvel consiga realizar um circuito euleriano fechado (percorrendo todas as esteiras exatamente uma vez e regressando à plataforma inicial), a condição matemática necessária e suficiente sobre o valor de $n$ é que ele seja:

a) Um número par positivo.
b) Um número ímpar estritamente maior que 3.
c) Exatamente igual a 6 ($n = 6$).
d) Um múltiplo de 6 maior ou igual a 12.
e) Qualquer número natural maior ou igual a 1, visto que o setor $A$ já possui 6 plataformas.

<!-- id: q30 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: intermediario | objeto: teoria-dos-grafos -->
### Questão 30
Uma rede de sensores industriais com 5 estações ($N_1, N_2, N_3, N_4, N_5$) opera de acordo com a seguinte matriz de adjacência simétrica $M$:
$$M = \begin{pmatrix} 0 & 1 & 0 & 1 & 1 \\ 1 & 0 & 1 & 0 & 0 \\ 0 & 1 & 0 & 1 & 0 \\ 1 & 0 & 1 & 0 & 1 \\ 1 & 0 & 0 & 1 & 0 \end{pmatrix}$$
O engenheiro de automação encarregado do diagnóstico precisa determinar o número total de enlaces de comunicação ativos, os nós de maior conectividade e a existência de trilhas ou circuitos eulerianos. A análise rigorosa da matriz revela que o sistema possui:

a) 6 enlaces ativos, todos os nós com grau par e admite um circuito euleriano fechado.
b) 12 enlaces ativos, um único nó de grau 4 ($N_1$) e admite um circuito euleriano fechado.
c) 6 enlaces ativos, dois nós de grau máximo 3 ($N_1$ e $N_4$) e admite uma trilha euleriana aberta entre eles.
d) 5 enlaces ativos, dois nós de grau máximo 4 ($N_2$ e $N_3$) e não admite nenhum tipo de percurso euleriano.
e) 12 enlaces ativos, nós com graus estritamente pares e admite exclusivamente ciclos hamiltonianos.

<!-- id: q31 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: intermediario | objeto: teoria-dos-grafos -->
### Questão 31
Inspirada pelo clássico problema das Sete Pontes de Königsberg, uma equipe de urbanismo planejou um parque temático com 4 ilhotas artificiais ($P, Q, R, S$) conectadas entre si por 7 pontes. Ao tabular a topologia inicial, apurou-se que os graus das ilhotas são: $d(P) = 5$, $d(Q) = 3$, $d(R) = 3$ e $d(S) = 3$. Para viabilizar uma corrida de orientação que cruze todas as pontes do parque exatamente uma vez e retorne à mesma ilhota de largada, o comitê autorizou a construção de novas pontes entre as ilhotas. O número mínimo de novas pontes necessárias para tornar possível esse circuito euleriano fechado é:

a) 4 pontes
b) 2 pontes
c) 3 pontes
d) 1 ponte
e) 5 pontes

<!-- id: q32 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: intermediario | objeto: teoria-dos-grafos -->
### Questão 32
Em uma auditoria de cibersegurança, examina-se a topologia de um cluster com 6 servidores ($A, B, C, D, E, F$) interligados por 7 canais diretos: $(A, B), (B, C), (C, D), (D, E), (E, F), (F, A)$ e $(A, D)$. O auditor precisa classificar essa rede quanto à propriedade de bipartição (isto é, verificar se é possível dividir os servidores em dois grupos disjuntos $V_1$ e $V_2$ de modo que não existam conexões internas entre servidores do mesmo grupo). Com base nos critérios de bipartição em grafos, conclui-se corretamente que a rede:

a) É bipartida, pois admite a partição $V_1 = \{A, C, E\}$ e $V_2 = \{B, D, F\}$ e é livre de ciclos de comprimento ímpar.
b) Não é bipartida, pois a aresta diagonal $(A, D)$ induz a formação de dois triângulos com choque de adjacência.
c) Não é bipartida, pois qualquer grafo conexo com 6 vértices e 7 arestas abriga obrigatoriamente um ciclo de comprimento 5.
d) É bipartida se, e somente se, a aresta $(A, D)$ for removida, pois diagonais internas impedem a 2-coloração dos vértices.
e) É bipartida completa $K_{3, 3}$, pois possui duas partições de tamanho 3 com todos os 9 enlaces possíveis ativados.

<!-- id: q33 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: intermediario | objeto: teoria-dos-grafos -->
### Questão 33
Um condomínio logístico instalou uma malha de distribuição de água potável conectando 8 reservatórios setoriais ($R_1$ a $R_8$) por meio de 7 tubulações principais, estruturada rigorosamente como uma árvore. Durante a elaboração do manual técnico de operação hidráulica, o engenheiro sanitário deve descrever as propriedades de fluxo entre os reservatórios. A respeito da conectividade entre quaisquer dois reservatórios distintos $R_i$ e $R_j$ nessa rede, é correto afirmar que:

a) Podem existir múltiplos caminhos alternativos ligando-os, desde que o número total de tubulações não exceda 8.
b) Sempre existirá um circuito fechado permitindo que a água retorne à origem sem passar pelo mesmo tubo.
c) O fluxo só é viável se houver pelo menos 14 tubulações interligadas, caracterizando uma malha hiperconexa.
d) A rede pode ser seccionada em duas componentes desconexas sem a necessidade de cortar nenhuma tubulação.
e) Existe um único caminho simples que os interliga, pois a existência de dois caminhos distintos geraria um ciclo fechado.

<!-- id: q34 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: intermediario | objeto: teoria-dos-grafos -->
### Questão 34
Em uma competição esportiva individual de xadrez com $n$ participantes, a tabela determinou que cada enxadrista disputaria exatamente uma partida contra todos os demais concorrentes, modelando a estrutura de um grafo completo $K_n$. Ao término de todas as rodadas, os árbitros registraram um total acumulado de 45 confrontos realizados. Sabe-se ainda que a organização custeou uma taxa de arbitragem fixada em 800 reais por partida disputada. O número $n$ de enxadristas inscritos e o montante total gasto em taxas de arbitragem foram, respectivamente:

a) 10 participantes e 36.000 reais.
b) 9 participantes e 36.000 reais.
c) 10 participantes e 45.000 reais.
d) 11 participantes e 39.600 reais.
e) 15 participantes e 36.000 reais.

<!-- id: q35 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: intermediario | objeto: teoria-dos-grafos -->
### Questão 35
O roteiro de coleta de um caminhão de lixo reciclável atende a um bairro planejado cujas vias formam um grafo conexo com 5 esquinas ($V_1, V_2, V_3, V_4, V_5$) e 8 trechos de rua (arestas). Os graus das esquinas apurados pelo setor de tráfego são: $d(V_1) = 4$, $d(V_2) = 4$, $d(V_3) = 4$, $d(V_4) = 2$ e $d(V_5) = 2$. Além disso, as ruas incluem o ciclo contínuo $V_1 - V_2 - V_3 - V_4 - V_5 - V_1$. Analisando a viabilidade topológica das rotas, a equipe de logística conclui corretamente que esse traçado:

a) Admite percurso hamiltoniano, mas impede circuito euleriano pelo fato de os vértices terem graus desiguais.
b) Não admite circuito euleriano nem circuito hamiltoniano, pois a soma dos graus é inferior a vinte.
c) Admite tanto um circuito euleriano (graus todos pares) quanto um circuito hamiltoniano (ciclo que visita todos os vértices).
d) Admite apenas uma trilha euleriana aberta, forçando o caminhão a iniciar em $V_4$ e terminar em $V_5$.
e) Admite circuito euleriano, mas é impossível traçar circuito hamiltoniano em grafos que contêm vértices de grau 2.

<!-- id: q36 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: intermediario | objeto: teoria-dos-grafos -->
### Questão 36
Um técnico de manutenção corporativa sediado na central $C_1$ precisa visitar quatro filiais ($C_2, C_3, C_4, C_5$) e retornar à base $C_1$ ao final do expediente. O deslocamento entre quaisquer duas localidades é sempre possível em ambos os sentidos com custos conhecidos, configurando um grafo completo ponderado não direcionado e simétrico $K_5$. No contexto do Problema do Caixeiro Viajante (PCV), quantas rotas fechadas (circuitos hamiltonianos) geometricamente distintas devem ser comparadas para identificar a trajetória de custo mínimo por exaustão (força bruta)?

a) 6 rotas
b) 24 rotas
c) 12 rotas
d) 60 rotas
e) 120 rotas

<!-- id: q37 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: intermediario | objeto: teoria-dos-grafos -->
### Questão 37
Durante uma pesquisa de conectividade ambiental entre 6 fragmentos florestais ($F_1$ a $F_6$), pesquisadores registraram os corredores de vegetação nativa existentes por meio da seguinte matriz de adjacência simétrica $A$:
$$A = \begin{pmatrix}
0 & 1 & 1 & 0 & 0 & 0 \\
1 & 0 & 1 & 1 & 0 & 0 \\
1 & 1 & 0 & 1 & 1 & 0 \\
0 & 1 & 1 & 0 & 1 & 1 \\
0 & 0 & 1 & 1 & 0 & 1 \\
0 & 0 & 0 & 1 & 1 & 0
\end{pmatrix}$$
Os analistas precisam determinar a quantidade total de corredores de vegetação em atividade e o grau médio de conectividade dos fragmentos florestais. Esses valores são, respectivamente:

a) 18 corredores e grau médio 3,0.
b) 9 corredores e grau médio 2,5.
c) 12 corredores e grau médio 3,5.
d) 8 corredores e grau médio 2,0.
e) 9 corredores e grau médio 3,0.

<!-- id: q38 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: intermediario | objeto: teoria-dos-grafos -->
### Questão 38
Dois laboratórios de semicondutores projetaram redes internas de interconexão entre 6 núcleos de processamento:
- O Laboratório Alpha desenvolveu um grafo simples 3-regular, no qual cada um dos 6 processadores conecta-se diretamente a exatamente 3 outros processadores.
- O Laboratório Beta desenvolveu um grafo simples 4-regular, no qual cada um dos 6 processadores conecta-se diretamente a exatamente 4 outros processadores.
O número total de conexões físicas estabelecidas nos chips do Laboratório Alpha e do Laboratório Beta são, respectivamente:

a) 18 conexões e 24 conexões.
b) 9 conexões e 15 conexões.
c) 12 conexões e 15 conexões.
d) 6 conexões e 12 conexões.
e) 9 conexões e 12 conexões.

<!-- id: q39 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: intermediario | objeto: teoria-dos-grafos -->
### Questão 39
A malha de transmissão de dados de uma universidade é composta por uma árvore conexa que interliga 20 prédios de laboratórios através de 19 canais principais de fibra óptica. Durante obras de pavimentação no campus, uma máquina perfuratriz rompeu acidentalmente e em instantes sucessivos 3 canais de fibra óptica distintos. Sabendo que nenhuma conexão secundária ou redundante havia sido instalada, em quantas componentes conexas isoladas (sub-redes desconexas) a malha de dados universitária ficou fragmentada?

a) 4 componentes
b) 3 componentes
c) 2 componentes
d) 5 componentes
e) 6 componentes

<!-- id: q40 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: intermediario | objeto: teoria-dos-grafos -->
### Questão 40
Uma concessionária de energia elétrica projeta a interligação de 5 cidades ($M, N, O, P, Q$) por linhas de transmissão de alta tensão. As rotas viáveis e os respectivos custos estimados em milhares de reais são:
- Linha $(M, N)$: 120 mil reais
- Linha $(M, P)$: 180 mil reais
- Linha $(N, O)$: 90 mil reais
- Linha $(N, P)$: 140 mil reais
- Linha $(O, P)$: 110 mil reais
- Linha $(O, Q)$: 160 mil reais
- Linha $(P, Q)$: 130 mil reais
A engenharia de planejamento executará o Algoritmo de Prim iniciando pela cidade $M$ para obter a Árvore Geradora Mínima (MST) que atenda todas as cidades ao menor custo global. A ordem de seleção das linhas de transmissão por esse algoritmo e o custo total mínimo da obra são, respectivamente:

a) $(M, N)$, $(N, P)$, $(P, Q)$ e $(Q, O)$; custo total de 550 mil reais.
b) $(N, O)$, $(O, P)$, $(P, Q)$ e $(M, P)$; custo total de 510 mil reais.
c) $(M, N)$, $(N, O)$, $(O, P)$ e $(P, Q)$; custo total de 450 mil reais.
d) $(M, N)$, $(N, O)$, $(O, Q)$ e $(Q, P)$; custo total de 500 mil reais.
e) $(M, P)$, $(P, O)$, $(O, N)$ e $(N, Q)$; custo total de 540 mil reais.

## Gabaritos e Resoluções (Intermediário)

**Questão 21**
**Gabarito:** B
**Resolução:** Pelo Teorema de Euler, um grafo conexo admite uma trilha euleriana aberta (que percorre todas as arestas exatamente uma vez) se, e somente se, possuir exatamente dois vértices de grau ímpar. No grafo da subestação, há 6 vértices com grau 4 (par) e 2 vértices com grau 3 (ímpar). Portanto, a trilha euleriana aberta é perfeitamente viável, mas deve obrigatoriamente começar em um dos vértices de grau 3 e finalizar no outro vértice de grau 3. Como há vértices ímpares, é impossível formar um circuito euleriano fechado com retorno ao ponto de origem sem repetir arestas.

**Questão 22**
**Gabarito:** b
**Resolução:** 
1. Pelo Lema dos Apertos de Mão, a soma dos graus de todos os vértices é igual ao dobro do número de arestas: $\sum d(v) = 2|E|$. Como o grafo é 4-regular com 10 vértices, temos $10 \times 4 = 40 = 2|E| \Rightarrow |E| = 20$ tubulações.
2. Como o grafo é conexo e todos os 10 vértices possuem grau par ($k = 4$), o Teorema de Euler assegura a existência de um circuito euleriano fechado. Assim, o dispositivo pode iniciar em qualquer estação, percorrer cada uma das 20 tubulações exatamente uma vez e regressar à estação inicial.
3. O custo total da operação é de $20 \times 450\text{ reais} = 9.000\text{ reais}$.

**Questão 23**
**Gabarito:** c
**Resolução:** 
1. No grafo completo $K_n$, o número de arestas é dado por $|E| = \binom{n}{2} = \frac{n(n-1)}{2}$. Para $n = 7$:
$|E| = \frac{7 \times 6}{2} = 21$ enlaces originais.
2. Com a desativação de 6 enlaces, restam $21 - 6 = 15$ enlaces ativos.
3. O número mínimo de enlaces (arestas) estritamente necessário para manter um conjunto de 7 vértices conexo corresponde à quantidade de arestas de uma árvore geradora: $|V| - 1 = 7 - 1 = 6$ enlaces.
4. Dessa forma, a quantidade de enlaces excedentes (redundâncias que conferem tolerância a falhas) é $15 - 6 = 9$ enlaces.

**Questão 24**
**Gabarito:** a
**Resolução:** Pela teoria espectral e algébrica dos grafos, o elemento $(i, j)$ da potência de matriz $A^k$ representa o número de passeios de comprimento $k$ entre o vértice $v_i$ e o vértice $v_j$. Para caminhos de comprimento 2 entre $S_1$ e $S_4$, calcula-se o elemento $(A^2)_{1, 4}$:
$(A^2)_{1, 4} = \sum_{m=1}^4 A_{1, m} \cdot A_{m, 4} = (0 \cdot 0) + (1 \cdot 1) + (1 \cdot 1) + (0 \cdot 0) = 0 + 1 + 1 + 0 = 2$.
As duas rotas com exatamente dois saltos são explicitamente $S_1 \to S_2 \to S_4$ e $S_1 \to S_3 \to S_4$.

**Questão 25**
**Gabarito:** b
**Resolução:** 
1. No grafo bipartido completo $K_{m, n}$, o número total de vértices é $|V| = m + n = 5 + 4 = 9$ e o número de arestas é $|E| = m \times n = 5 \times 4 = 20$.
2. Pelo Teorema de König, um grafo é bipartido se, e somente se, não possui ciclos de comprimento ímpar. Qualquer ciclo em um grafo bipartido precisa alternar obrigatoriamente entre vértices da partição $X$ e da partição $Y$. Para fechar um ciclo retornando à partição original, é necessário percorrer um número par de arestas. Logo, o menor ciclo possível em $K_{5, 4}$ possui comprimento 4, sendo impossível a existência de ciclos de comprimento ímpar (3, 5, etc.).

**Questão 26**
**Gabarito:** c
**Resolução:** 
1. Toda árvore com $|V|$ vértices possui exatamente $|E| = |V| - 1$ arestas. Para $|V| = 12$, a árvore possui $|E| = 12 - 1 = 11$ arestas.
2. Pelo Lema dos Apertos de Mão, a soma dos graus de todos os vértices de um grafo é igual ao dobro do número de arestas: $\sum d(v) = 2|E| = 2 \times 11 = 22$.
3. Somando os graus das subestações conhecidas:
- 7 folhas com grau 1: $7 \times 1 = 7$.
- 4 subestações com grau 3: $4 \times 3 = 12$.
- Subtotal: $7 + 12 = 19$.
4. Indicando por $d(v_5)$ o grau da última subestação: $19 + d(v_5) = 22 \Rightarrow d(v_5) = 22 - 19 = 3$.

**Questão 27**
**Gabarito:** b
**Resolução:** 
1. O Teorema de Dirac (1952) é uma célebre condição suficiente para a existência de circuitos hamiltonianos em grafos simples: se um grafo simples $G$ com $n \ge 3$ vértices possui grau mínimo $\delta(G) \ge \frac{n}{2}$ (ou seja, todo vértice $v$ possui $d(v) \ge \frac{n}{2}$), então $G$ admite obrigatoriamente um circuito hamiltoniano.
2. Como a rede possui $n = 6$ centros de pesquisa, temos $\frac{n}{2} = \frac{6}{2} = 3$.
3. Portanto, se cada centro de pesquisa estiver conectado diretamente a pelo menos $k = 3$ outros centros, a existência do circuito hamiltoniano é matematicamente garantida.

**Questão 28**
**Gabarito:** d
**Resolução:** 
1. O Algoritmo de Kruskal ordena todas as arestas em ordem crescente de peso e as incorpora iterativamente à solução, desde que não fechem ciclos com as arestas já selecionadas. Para 6 vértices, uma árvore geradora requer exatamente $6 - 1 = 5$ arestas.
2. Análise passo a passo da ordenação:
- Aresta $(B, C)$ [peso 2]: aceita.
- Aresta $(A, B)$ [peso 3]: aceita (conecta $A$ ao grupo $\{B, C\}$).
- Aresta $(D, E)$ [peso 3]: aceita (cria o componente $\{D, E\}$).
- Aresta $(C, D)$ [peso 4]: aceita (une os componentes $\{A, B, C\}$ e $\{D, E\}$).
- Chegando às arestas de peso 5:
  - Aresta $(A, C)$ [peso 5]: os vértices $A$ e $C$ já estão mutuamente conectados pelas arestas $(A, B)$ e $(B, C)$. A adição de $(A, C)$ fecharia o ciclo $A - B - C - A$. Logo, $(A, C)$ é sumariamente rejeitada!
  - Aresta $(E, F)$ [peso 5]: conecta o vértice isolado $F$ à árvore, sendo aceita.
3. Total de arestas selecionadas: 5 arestas com soma dos pesos igual a $2 + 3 + 3 + 4 + 5 = 17\text{ km}$.

**Questão 29**
**Gabarito:** a
**Resolução:** 
1. Pelo Teorema de Euler, um grafo conexo admite um circuito euleriano fechado se, e somente se, todos os seus vértices possuírem grau par.
2. Na estrutura do grafo bipartido completo $K_{m, n}$, cada um dos $m$ vértices da primeira partição possui grau $n$, e cada um dos $n$ vértices da segunda partição possui grau $m$.
3. Aqui, temos $m = 6$. Logo, todas as $n$ plataformas do setor $B$ têm grau 6, que é um valor par.
4. Por sua vez, todas as 6 plataformas do setor $A$ têm grau $n$. Para que os vértices do setor $A$ também possuam grau par, é mandatório que $n$ seja um número par positivo ($n \in \{2, 4, 6, 8, \dots\}$).

**Questão 30**
**Gabarito:** c
**Resolução:** 
1. Em um grafo simples não direcionado, o grau de um vértice é a soma dos elementos de sua linha na matriz de adjacência:
$d(N_1) = 0+1+0+1+1 = 3$
$d(N_2) = 1+0+1+0+0 = 2$
$d(N_3) = 0+1+0+1+0 = 2$
$d(N_4) = 1+0+1+0+1 = 3$
$d(N_5) = 1+0+0+1+0 = 2$
2. Os nós de conectividade máxima são $N_1$ e $N_4$, ambos com grau 3.
3. A soma de todos os graus é $3 + 2 + 2 + 3 + 2 = 12$. Pelo Lema dos Apertos de Mão ($\sum d(v) = 2|E|$), o número de enlaces ativos é $|E| = \frac{12}{2} = 6$.
4. Como há exatamente dois vértices de grau ímpar ($N_1$ e $N_4$) e a rede é conexa, o Teorema de Euler assegura a existência de uma trilha euleriana aberta iniciando em um deles e terminando no outro, sem admitir circuito euleriano fechado.

**Questão 31**
**Gabarito:** b
**Resolução:** 
1. Pelo Teorema de Euler, um grafo conexo admite um circuito euleriano fechado se, e somente se, todos os seus vértices tiverem grau par.
2. Na configuração atual, todos os 4 vértices possuem grau ímpar ($P: 5, Q: 3, R: 3, S: 3$).
3. A inserção de uma nova ponte (aresta) entre duas ilhotas distintas incrementa o grau de cada um desses dois vértices em 1 unidade. Dessa forma, cada nova ponte altera a paridade de exatamente 2 vértices (transformando dois graus ímpares em graus pares).
4. Como é preciso converter 4 vértices de grau ímpar em vértices de grau par, são necessárias no mínimo $\frac{4}{2} = 2$ novas pontes (por exemplo, adicionando uma ponte entre $P$ e $Q$ e outra entre $R$ e $S$).

**Questão 32**
**Gabarito:** a
**Resolução:** 
1. Pelo Teorema de König, um grafo é bipartido se, e somente se, não possuir ciclos de comprimento ímpar.
2. Analisando os ciclos formados pelas arestas: o perímetro externo é o ciclo $A - B - C - D - E - F - A$, que possui comprimento 6 (par). A aresta diagonal $(A, D)$ divide o anel em dois subciclos: $A - B - C - D - A$ (comprimento 4, par) e $A - D - E - F - A$ (comprimento 4, par). Não há ciclos de comprimento ímpar (3 ou 5).
3. Testando a 2-coloração: colorindo $A$ com a cor 1, seus vizinhos $\{B, D, F\}$ recebem a cor 2. Os vizinhos de $B$ e $D$ incluem $C$ (que recebe a cor 1), e os vizinhos de $D$ e $F$ incluem $E$ (que recebe a cor 1).
4. Assim, obtemos as partições independentes $V_1 = \{A, C, E\}$ e $V_2 = \{B, D, F\}$. Cada um dos 7 canais conecta estritamente um nó de $V_1$ a um nó de $V_2$, confirmando que a rede é bipartida.

**Questão 33**
**Gabarito:** e
**Resolução:** 
1. Por definição matemática, uma árvore é um grafo conexo e acíclico.
2. Uma propriedade fundamental equivalente que caracteriza as árvores é a unicidade de caminhos: entre quaisquer dois vértices distintos de uma árvore, existe exatamente um único caminho simples que os conecta.
3. Se houvesse dois ou mais caminhos simples distintos ligando $R_i$ e $R_j$, a união desses caminhos formaria inevitavelmente um ciclo fechado, violando frontalmente a definição de árvore (ausência de ciclos).

**Questão 34**
**Gabarito:** a
**Resolução:** 
1. Em um torneio todos-contra-todos de turno único, o número total de partidas corresponde à quantidade de arestas de um grafo completo $K_n$:
$|E| = \binom{n}{2} = \frac{n(n - 1)}{2}$.
2. Sabendo que foram realizadas 45 partidas:
$\frac{n(n - 1)}{2} = 45 \Rightarrow n(n - 1) = 90$.
3. Fatorando 90 no produto de dois inteiros positivos consecutivos, tem-se $10 \times 9 = 90$, o que define $n = 10$ participantes.
4. O montante despendido com arbitragem é:
$45 \times 800\text{ reais} = 36.000\text{ reais}$.

**Questão 35**
**Gabarito:** c
**Resolução:** 
1. Para o Circuito Euleriano: um grafo conexo admite circuito euleriano se, e somente se, todos os seus vértices tiverem grau par. A lista de graus das esquinas é $\{4, 4, 4, 2, 2\}$, todos números pares. Portanto, existe um percurso que percorre todas as 8 ruas exatamente uma vez e retorna à esquina inicial.
2. Para o Circuito Hamiltoniano: um circuito hamiltoniano é um ciclo simples que visita cada vértice do grafo exatamente uma vez e regressa ao início. O percurso fechado $V_1 - V_2 - V_3 - V_4 - V_5 - V_1$ engloba todas as 5 esquinas do bairro uma única vez, constituindo formalmente um circuito hamiltoniano.
3. Conclui-se que o grafo abriga simultaneamente circuito euleriano e circuito hamiltoniano.

**Questão 36**
**Gabarito:** c
**Resolução:** 
1. No Problema do Caixeiro Viajante simétrico em um grafo completo não direcionado com $N$ vértices, busca-se o circuito hamiltoniano de menor custo total.
2. Fixando o vértice inicial de partida e retorno ($C_1$), restam $N - 1 = 4$ vértices intermediários, os quais podem ser permutados de $(N - 1)! = 4! = 24$ maneiras distintas.
3. Como as distâncias são simétricas entre as cidades, percorrer um trajeto em determinado sentido ou no sentido estritamente inverso resulta no mesmo custo acumulado total (por exemplo, a rota $C_1 - C_2 - C_3 - C_4 - C_5 - C_1$ possui a mesma extensão de $C_1 - C_5 - C_4 - C_3 - C_2 - C_1$).
4. Para evitar a contagem duplicada de itinerários reversos idênticos em custo, divide-se por 2:
$\frac{(N - 1)!}{2} = \frac{4!}{2} = \frac{24}{2} = 12$ circuitos hamiltonianos distintos.

**Questão 37**
**Gabarito:** e
**Resolução:** 
1. O grau de cada fragmento florestal é determinado pela soma dos elementos da respectiva linha da matriz de adjacência:
$d(F_1) = 0+1+1+0+0+0 = 2$
$d(F_2) = 1+0+1+1+0+0 = 3$
$d(F_3) = 1+1+0+1+1+0 = 4$
$d(F_4) = 0+1+1+0+1+1 = 4$
$d(F_5) = 0+0+1+1+0+1 = 3$
$d(F_6) = 0+0+0+1+1+0 = 2$
2. A soma dos graus de todos os 6 vértices é $\sum d(v) = 2 + 3 + 4 + 4 + 3 + 2 = 18$.
3. Pelo Lema dos Apertos de Mão ($\sum d(v) = 2|E|$), o número de arestas (corredores ecológicos) é:
$|E| = \frac{18}{2} = 9$ corredores.
4. O grau médio dos fragmentos ($\bar{d}$) é obtido dividindo a soma dos graus pelo número total de vértices:
$\bar{d} = \frac{18}{6} = 3,0$.

**Questão 38**
**Gabarito:** e
**Resolução:** 
1. Em um grafo $k$-regular com $n$ vértices, todos os vértices possuem o mesmo grau $k$. Pelo Lema dos Apertos de Mão:
$\sum d(v) = n \times k = 2|E| \Rightarrow |E| = \frac{n \times k}{2}$.
2. Para o projeto do Laboratório Alpha ($n = 6$ e $k = 3$):
$|E_\alpha| = \frac{6 \times 3}{2} = \frac{18}{2} = 9$ conexões.
3. Para o projeto do Laboratório Beta ($n = 6$ e $k = 4$):
$|E_\beta| = \frac{6 \times 4}{2} = \frac{24}{2} = 12$ conexões.
4. Logo, os projetos contam com 9 e 12 conexões, respectivamente.

**Questão 39**
**Gabarito:** a
**Resolução:** 
1. Uma árvore é um grafo conexo que não possui ciclos. Por consequência direta dessa propriedade, toda aresta pertencente a uma árvore é uma aresta de corte (ponte).
2. A remoção de uma ponte qualquer de um grafo conexo divide-o rigorosamente em duas componentes conexas.
3. De modo geral, ao se remover $k$ arestas distintas de uma árvore que possuía inicialmente 1 componente conexa, o grafo resultante forma uma floresta constituída por exatamente $k + 1$ componentes conexas independentes.
4. Tendo sido rompidos $k = 3$ canais de transmissão, a malha de dados universitária fragmentou-se em $1 + 3 = 4$ componentes conexas isoladas.

**Questão 40**
**Gabarito:** C
**Resolução:** 
1. O Algoritmo de Prim constrói a Árvore Geradora Mínima expandindo uma fronteira contígua a partir de um vértice semente (neste caso, $M$). Em cada iteração, incorpora-se a aresta de menor peso incidente entre a árvore em formação e os vértices ainda não alcançados.
2. Execução detalhada a partir de $M$:
- Vértices na árvore: $\{M\}$. Arestas incidentes para fora: $(M, N)$ com custo 120 e $(M, P)$ com custo 180. Seleciona-se $(M, N)$ [120 mil reais].
- Vértices na árvore: $\{M, N\}$. Arestas para fora: $(M, P) = 180$, $(N, O) = 90$ e $(N, P) = 140$. Seleciona-se $(N, O)$ [90 mil reais].
- Vértices na árvore: $\{M, N, O\}$. Arestas para fora: $(M, P) = 180$, $(N, P) = 140$, $(O, P) = 110$ e $(O, Q) = 160$. Seleciona-se $(O, P)$ [110 mil reais].
- Vértices na árvore: $\{M, N, O, P\}$. Arestas incidentes no vértice restante $Q$: $(O, Q) = 160$ e $(P, Q) = 130$. Seleciona-se $(P, Q)$ [130 mil reais].
3. Todos os 5 municípios estão agora interligados sem ciclos por $5 - 1 = 4$ linhas na sequência $(M, N)$, $(N, O)$, $(O, P)$ e $(P, Q)$.
4. O custo total acumulado é $120 + 90 + 110 + 130 = 450$ mil reais.

## Nível Difícil<!-- id: q41 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: dificil | objeto: teoria-dos-grafos -->
### Questão 41
Um consórcio de telecomunicações planeja interligar seis polos tecnológicos regionais, denotados por $A, B, C, D, E$ e $F$, por meio de uma malha subterrânea de fibra óptica de altíssima velocidade. O custo de cabeamento entre dois polos é determinado pela distância geográfica e pelas dificuldades do relevo rochoso, resultando nas seguintes conexões viáveis com custos expressos em centenas de milhares de reais: $A - B: 7$; $A - C: 9$; $B - C: 10$; $B - D: 15$; $C - D: 11$; $C - E: 12$; $D - E: 6$; $D - F: 8$; $E - F: 9$; e $B - E: 14$. Para garantir que todos os 6 polos fiquem integrados ao menor custo global possível e sem nenhuma redundância de circuito fechado (ciclos), a equipe de engenharia aplica o Algoritmo de Kruskal. A soma dos custos de cabeamento das conexões selecionadas para compor a Árvore Geradora Mínima (MST) e a conexão de maior custo efetivamente incorporada a essa infraestrutura são, respectivamente:
a) 45 e conexão $B - D$.
b) 41 e conexão $C - D$.
c) 43 e conexão $C - E$.
d) 39 e conexão $E - F$.
e) 48 e conexão $B - E$.

<!-- id: q42 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: dificil | objeto: teoria-dos-grafos -->
### Questão 42
Uma corporação de computação em nuvem opera um cluster tolerante a falhas composto por $n = 12$ servidores dedicados idênticos. Para assegurar que exista um anel de sincronização contínuo e determinístico que visite cada servidor exatamente uma vez e retorne ao ponto de partida (um circuito hamiltoniano), os engenheiros de redes decidem projetar as interconexões de modo que o Teorema de Dirac seja estritamente satisfeito. O Teorema de Dirac estabelece que, em um grafo simples com $n \ge 3$ vértices, se o grau de cada vértice satisfaz $d(v) \ge \frac{n}{2}$, então o grafo possui garantidamente um circuito hamiltoniano. Sabendo que cada cabo de fibra óptica dedicado entre dois servidores custa 4.000 reais, o número mínimo de cabos adicionais que precisam ser instalados a partir de uma topologia simétrica inicial em que cada um dos 12 servidores possui exatamente 4 conexões é igual a:
a) 6 cabos.
b) 18 cabos.
c) 12 cabos.
d) 24 cabos.
e) 36 cabos.

<!-- id: q43 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: dificil | objeto: teoria-dos-grafos -->
### Questão 43
Uma distribuidora farmacêutica precisa entregar vacinas termolábeis partindo da base central $C_0$ e visitando outras 5 cidades polos $(C_1, C_2, C_3, C_4, C_5)$ exatamente uma vez antes de retornar à base $C_0$, minimizando o desgaste da frota refrigerada. O problema é modelado como um grafo completo ponderado e simétrico $K_6$, em que as distâncias rodoviárias em quilômetros são dadas por: $C_0 - C_1: 20$; $C_0 - C_2: 42$; $C_0 - C_3: 35$; $C_0 - C_4: 15$; $C_0 - C_5: 30$; $C_1 - C_2: 25$; $C_1 - C_3: 30$; $C_1 - C_4: 34$; $C_1 - C_5: 40$; $C_2 - C_3: 18$; $C_2 - C_4: 45$; $C_2 - C_5: 50$; $C_3 - C_4: 28$; $C_3 - C_5: 22$; e $C_4 - C_5: 32$. O número total de circuitos hamiltonianos distintos passíveis de análise por força bruta em um grafo não direcionado com 6 vértices e o comprimento da rota ótima global são, respectivamente:
a) 360 circuitos e $128\text{ km}$.
b) 60 circuitos e $144\text{ km}$.
c) 120 circuitos e $132\text{ km}$.
d) 120 circuitos e $156\text{ km}$.
e) 60 circuitos e $132\text{ km}$.

<!-- id: q44 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: dificil | objeto: teoria-dos-grafos -->
### Questão 44
Na microeletrônica, a deposição de trilhas condutoras em circuitos integrados de camada única de silício exige que as conexões metálicas não se cruzem, o que equivale a mapear o circuito como um grafo planar conexo. Pela Fórmula de Euler para grafos planares conexos, tem-se $V - E + F = 2$, em que $V$ é o número de terminais (vértices), $E$ é o número de trilhas (arestas) e $F$ é o número de regiões delimitadas (faces, incluindo a região externa). Considere um protótipo de circuito com 10 terminais ($V = 10$) em que cada face é delimitada por no mínimo 3 trilhas condutoras. Se o layout divide o plano em exatamente 8 faces, o número de trilhas condutoras ($E$) e a possibilidade de interconectar todos os pares de um subconjunto de 5 terminais ($K_5$) em camada única sem cruzamentos são, respectivamente:
a) $E = 18$ trilhas; e é possível conectar $K_5$, caso a frequência de clock seja constante.
b) $E = 16$ trilhas; e é possível conectar $K_5$, pois satisfaz $V - E + F = 2$.
c) $E = 14$ trilhas; e é impossível conectar $K_5$, pois viola a desigualdade planar $E \le 2V - 4$.
d) $E = 16$ trilhas; e é impossível conectar $K_5$, pois viola a desigualdade planar $E \le 3V - 6$.
e) $E = 20$ trilhas; e é impossível conectar $K_5$, por violar o Teorema das Quatro Cores.

<!-- id: q45 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: dificil | objeto: teoria-dos-grafos -->
### Questão 45
Uma agência reguladora de telecomunicações precisa designar faixas de frequência (canais) para um conjunto de 8 estações rádio-base $(T_1, T_2, \dots, T_8)$ em um grande centro urbano. Estações cujas coberturas se sobrepõem não podem operar no mesmo canal sob risco de interferência mútua, configurando um problema de coloração de vértices. O grafo de interferências $G$ é simples e possui as seguintes adjacências: as estações $T_1, T_2, T_3, T_4$ formam um subgrafo completo $K_4$; a estação $T_5$ interfere apenas com $T_1$ e $T_2$; e as estações $T_6, T_7, T_8$ formam um ciclo ímpar $C_3$, com $T_6$ interferindo adicionalmente com $T_3$ e $T_4$. O número cromático $\chi(G)$ dessa malha de antenas e o número máximo de canais que qualquer mapa geográfico de coberturas planares demandaria pelo Teorema das Quatro Cores são, respectivamente:
a) $\chi(G) = 3$ canais; e no máximo 3 canais pelo Teorema das Quatro Cores.
b) $\chi(G) = 4$ canais; e no máximo 5 canais pelo Teorema das Quatro Cores.
c) $\chi(G) = 5$ canais; e no máximo 4 canais pelo Teorema das Quatro Cores.
d) $\chi(G) = 4$ canais; e no máximo 4 canais pelo Teorema das Quatro Cores.
e) $\chi(G) = 6$ canais; e no máximo 6 canais pelo Teorema das Quatro Cores.

<!-- id: q46 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: dificil | objeto: teoria-dos-grafos -->
### Questão 46
Uma companhia de saneamento básico projeta a expansão da rede adutora para abastecer 6 distritos $(D_1, D_2, D_3, D_4, D_5, D_6)$ a partir da Estação Central de Tratamento ($E_0$). Para evitar refluxos e minimizar as perdas de carga, a rede deve assumir a configuração de uma Árvore Geradora Mínima. Os dutos possíveis e suas extensões em quilômetros são: $E_0 - D_1: 4$; $E_0 - D_2: 8$; $D_1 - D_2: 3$; $D_1 - D_3: 6$; $D_2 - D_4: 7$; $D_2 - D_5: 9$; $D_3 - D_4: 5$; $D_3 - D_6: 8$; $D_4 - D_5: 2$; $D_4 - D_6: 4$; e $D_5 - D_6: 6$. Iniciando a execução do Algoritmo de Prim a partir da estação $E_0$, a ordem exata de incorporação dos dutos à árvore e a extensão total mínima da tubulação implantada são, respectivamente:
a) $(E_0, D_1), (D_1, D_2), (D_1, D_3), (D_3, D_4), (D_4, D_5), (D_4, D_6)$; extensão total de $24\text{ km}$.
b) $(D_4, D_5), (D_1, D_2), (E_0, D_1), (D_4, D_6), (D_3, D_4), (D_1, D_3)$; extensão total de $24\text{ km}$.
c) $(E_0, D_1), (D_1, D_2), (D_2, D_4), (D_4, D_5), (D_5, D_6), (D_3, D_6)$; extensão total de $29\text{ km}$.
d) $(E_0, D_1), (D_1, D_3), (D_3, D_4), (D_4, D_5), (D_5, D_6), (D_1, D_2)$; extensão total de $26\text{ km}$.
e) $(E_0, D_2), (D_2, D_1), (D_1, D_3), (D_3, D_4), (D_4, D_5), (D_4, D_6)$; extensão total de $28\text{ km}$.

<!-- id: q47 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: dificil | objeto: teoria-dos-grafos -->
### Questão 47
Uma constelação de $n = 8$ microssatélites em órbita baixa precisa trocar pacotes de telemetria em um ciclo fechado que percorra cada satélite exatamente uma vez e retorne ao ponto de partida (circuito hamiltoniano). A equipe de controle orbital aplica o Teorema de Ore, segundo o qual, em qualquer grafo simples com $n \ge 3$ vértices, se para todo par de vértices não adjacentes $u$ e $v$ a soma dos seus graus satisfaz $d(u) + d(v) \ge n$, a existência de um circuito hamiltoniano é garantida. Em uma configuração em que exatamente 6 satélites possuem grau 5 e 2 satélites possuem grau 3, para que o Teorema de Ore assegure incondicionalmente a existência de um circuito hamiltoniano, a relação topológica direta entre esses dois satélites de grau 3 deve ser:
a) torna-se matematicamente impossível aplicar o Teorema de Ore em grafos com vértices de grau 3 quando $n = 8$.
b) eles não podem possuir enlace direto entre si, devendo ser estritamente não adjacentes.
c) eles devem estar conectados exclusivamente aos satélites que possuam graus ímpares na rede.
d) eles devem formar um subgrafo bipartido completo isolado do restante da constelação.
e) eles devem ser obrigatoriamente adjacentes (conectados diretamente por um enlace de rádio).

<!-- id: q48 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: dificil | objeto: teoria-dos-grafos -->
### Questão 48
Um servidor em nuvem gerencia o agendamento de 5 processos concorrentes $T = \{t_1, t_2, t_3, t_4, t_5\}$ em 5 processadores dedicados $P = \{p_1, p_2, p_3, p_4, p_5\}$. As compatibilidades de execução formam um grafo bipartido com as seguintes vizinhanças: $N(t_1) = \{p_1, p_2\}$; $N(t_2) = \{p_1, p_3\}$; $N(t_3) = \{p_2, p_3\}$; $N(t_4) = \{p_1, p_2, p_3\}$; e $N(t_5) = \{p_4, p_5\}$. Pelo Teorema do Casamento de Hall, um grafo bipartido $G = (X \cup Y, E)$ admite um emparelhamento completo que cobre todo o conjunto $X$ se, e somente se, para qualquer subconjunto $S \subseteq X$, o conjunto de vizinhos satisfaz $|N(S)| \ge |S|$. O subconjunto de processos que atesta a impossibilidade de alocação simultânea perfeita violando a condição de Hall e o tamanho de sua vizinhança são:
a) $S = \{t_1, t_2, t_3, t_4\}$ com $|N(S)| = 3$.
b) $S = \{t_1, t_2, t_3\}$ com $|N(S)| = 2$.
c) $S = \{t_4, t_5\}$ com $|N(S)| = 4$.
d) $S = \{t_1, t_5\}$ com $|N(S)| = 3$.
e) $S = \{t_2, t_3, t_5\}$ com $|N(S)| = 5$.

<!-- id: q49 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: dificil | objeto: teoria-dos-grafos -->
### Questão 49
Um plano diretor urbano projeta a malha viária de um novo distrito residencial como um grafo planar conexo, em que cada cruzamento possui exatamente 3 avenidas convergentes (grafo 3-regular). O traçado das vias delimita no plano exatamente 14 bairros fechados além da área rural externa contígua, totalizando $F = 15$ faces. Para estruturar o sistema de videomonitoramento, a prefeitura orça a instalação de câmeras inteligentes a um custo de 800 reais por cruzamento. O número de cruzamentos ($V$), o número de avenidas de pista dupla ($E$) e o investimento total na instalação das câmeras são, respectivamente:
a) $V = 24$ cruzamentos, $E = 36$ avenidas e investimento de 19.200 reais.
b) $V = 26$ cruzamentos, $E = 39$ avenidas e investimento de 20.800 reais.
c) $V = 28$ cruzamentos, $E = 42$ avenidas e investimento de 22.400 reais.
d) $V = 30$ cruzamentos, $E = 45$ avenidas e investimento de 24.000 reais.
e) $V = 26$ cruzamentos, $E = 36$ avenidas e investimento de 20.800 reais.

<!-- id: q50 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: dificil | objeto: teoria-dos-grafos -->
### Questão 50
Na logística de entregas expressas, a Heurística do Vizinho Mais Próximo é uma estratégia gulosa comumente empregada para obter soluções rápidas para o Problema do Caixeiro Viajante: parte-se de um vértice inicial e, a cada etapa, visita-se a cidade ainda não percorrida cuja distância seja mínima, retornando à origem após esgotar todos os nós. Considere 5 centros logísticos $\{A, B, C, D, E\}$ com as seguintes distâncias simétricas em quilômetros: $A - B: 12$; $A - C: 10$; $A - D: 19$; $A - E: 8$; $B - C: 3$; $B - D: 7$; $B - E: 20$; $C - D: 6$; $C - E: 18$; e $D - E: 4$. Partindo do centro $A$, o comprimento total do circuito gerado pela aplicação rigorosa da Heurística do Vizinho Mais Próximo e a diferença (gap) em relação ao circuito ótimo global são, respectivamente:
a) Heurística: $31\text{ km}$; diferença de $2\text{ km}$ em relação ao ótimo ($29\text{ km}$).
b) Heurística: $35\text{ km}$; diferença de $3\text{ km}$ em relação ao ótimo ($32\text{ km}$).
c) Heurística: $33\text{ km}$; diferença de $0\text{ km}$ (a heurística encontrou o ótimo global).
d) Heurística: $37\text{ km}$; diferença de $5\text{ km}$ em relação ao ótimo ($32\text{ km}$).
e) Heurística: $33\text{ km}$; diferença de $1\text{ km}$ em relação ao ótimo ($32\text{ km}$).

<!-- id: q51 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: dificil | objeto: teoria-dos-grafos -->
### Questão 51
Um consórcio de infraestrutura energética projeta a interligação de 5 plataformas offshore de exploração de gás $(P_1, P_2, P_3, P_4, P_5)$ por meio de dutos submarinos. Em grafos ponderados em que todos os pesos são distintos, a Árvore Geradora Mínima (MST) é estritamente única; contudo, a presença de arestas de mesmo peso pode gerar multiplicidade de árvores mínimas equivalentes. As conexões viáveis e seus custos em milhões de reais são dados por: $P_1 - P_2: 10$; $P_1 - P_3: 10$; $P_2 - P_3: 10$; $P_2 - P_4: 20$; $P_3 - P_4: 20$; $P_4 - P_5: 15$; e $P_3 - P_5: 25$. O número de Árvores Geradoras Mínimas distintas que podem ser formadas e o custo de instalação de qualquer uma dessas árvores mínimas são, respectivamente:
a) 3 árvores distintas e custo de 55 milhões de reais.
b) 9 árvores distintas e custo de 55 milhões de reais.
c) 6 árvores distintas e custo de 60 milhões de reais.
d) 6 árvores distintas e custo de 55 milhões de reais.
e) 12 árvores distintas e custo de 70 milhões de reais.

<!-- id: q52 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: dificil | objeto: teoria-dos-grafos -->
### Questão 52
No projeto de circuitos impressos, a planaridade assegura que trilhas elétricas não entrem em curto-circuito em placas sem isolamento multicamada. Para grafos planares gerais, a desigualdade $E \le 3V - 6$ baseia-se no fato de que todo ciclo possui no mínimo 3 arestas. No entanto, em grafos bipartidos (como o clássico problema das Três Casas e Três Serviços de Utilidade Pública, modelado por $K_{3,3}$), não existem ciclos ímpares, de modo que cada face no plano é delimitada por no mínimo 4 conexões. A relação que expressa a cota superior de arestas para grafos planares conexos bipartidos com $V \ge 3$ e a demonstração da não planaridade de $K_{3,3}$ (com 6 vértices e 9 arestas) são dadas por:
a) $E \le 3V - 6$; logo $K_{3,3}$ seria planar pois $9 \le 3(6) - 6 = 12$.
b) $E \le 2V - 4$; logo $K_{3,3}$ é não planar pois $9 > 2(6) - 4 = 8$.
c) $E \le 2V - 2$; logo $K_{3,3}$ é não planar pois $9 > 2(6) - 2 = 10$.
d) $E \le \frac{3}{2} V$; logo $K_{3,3}$ é planar pois $9 = \frac{3}{2}(6)$.
e) $E \le V + F$; logo $K_{3,3}$ viola o Teorema de Kuratowski por conter um ciclo euleriano.

<!-- id: q53 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: dificil | objeto: teoria-dos-grafos -->
### Questão 53
O Algoritmo de Gale-Shapley soluciona o problema do emparelhamento estável em grafos bipartidos com preferências estritas, impedindo a ocorrência de pares bloqueadores (combinações mútuas que prefeririam abandonar seus pares atribuídos para ficarem juntos). Considere a alocação de três médicos residentes $(M_1, M_2, M_3)$ a três hospitais universitários $(H_1, H_2, H_3)$, cada um dispondo de uma vaga. As ordens de preferência decrescentes são:
- Médicos: $M_1: H_1 > H_2 > H_3$; $M_2: H_2 > H_1 > H_3$; $M_3: H_1 > H_2 > H_3$.
- Hospitais: $H_1: M_2 > M_1 > M_3$; $H_2: M_1 > M_2 > M_3$; $H_3: M_1 > M_2 > M_3$.
Executando o algoritmo de Gale-Shapley em que os médicos realizam as propostas aos hospitais (proposer-optimal para os médicos), a configuração de pares estáveis resultante $(M_1 - H_x, M_2 - H_y, M_3 - H_z)$ é:
a) $(M_1 - H_2), (M_2 - H_1), (M_3 - H_3)$.
b) $(M_1 - H_1), (M_2 - H_2), (M_3 - H_3)$.
c) $(M_1 - H_1), (M_2 - H_3), (M_3 - H_2)$.
d) $(M_1 - H_3), (M_2 - H_2), (M_3 - H_1)$.
e) $(M_1 - H_2), (M_2 - H_3), (M_3 - H_1)$.

<!-- id: q54 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: dificil | objeto: teoria-dos-grafos -->
### Questão 54
Na análise de robustez de redes elétricas, determinar a quantidade exata de Árvores Geradoras que um grafo conexo admite permite quantificar os caminhos alternativos de reconfiguração do fluxo em caso de avarias em linhas de transmissão. Pelo Teorema de Kirchhoff (contagem de árvores geradoras Theorem), o número de árvores geradoras de um grafo rotulado é igual ao determinante de qualquer cofator de sua Matriz Laplaciana $L = D - A$, em que $D$ é a matriz diagonal dos graus e $A$ é a matriz de adjacência. Considere uma rede com 4 subestações rotuladas $\{1, 2, 3, 4\}$ interligadas por 5 linhas: as 4 linhas que formam o anel perimetral $(1,2), (2,3), (3,4), (4,1)$ e uma linha diagonal transversal $(1,3)$. O número total de Árvores Geradoras distintas passíveis de serem selecionadas nessa rede é:
a) 8 árvores geradoras.
b) 7 árvores geradoras.
c) 6 árvores geradoras.
d) 10 árvores geradoras.
e) 16 árvores geradoras.

<!-- id: q55 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: dificil | objeto: teoria-dos-grafos -->
### Questão 55
O Problema do Caixeiro Viajante Métrico pressupõe que as distâncias entre cidades satisfazem a Desigualdade Triangular ($c(u, w) \le c(u, v) + c(v, w)$ para quaisquer nós $u, v, w$). Quando a busca exata por força bruta torna-se impraticável pelo crescimento fatorial das permutações, aplica-se o consagrado Algoritmo de 2-Aproximação:
1. Constrói-se uma Árvore Geradora Mínima (MST) da malha viária, com custo total $W_{\text{MST}}$.
2. Duplica-se cada aresta da MST, gerando um multigrafo conexo euleriano de custo $2 \cdot W_{\text{MST}}$.
3. Constrói-se um circuito euleriano nesse multigrafo e aplicam-se "atalhos" (shortcuts), ignorando vértices já visitados para derivar um circuito hamiltoniano.
Pela desigualdade triangular, o custo do circuito hamiltoniano gerado nunca supera $2 \cdot W_{\text{MST}}$, enquanto o circuito ótimo global $C_{\text{ótimo}}$ é estritamente maior que $W_{\text{MST}}$. Se em uma rede de 15 cidades a Árvore Geradora Mínima possui extensão total de $480\text{ km}$, o limite superior teórico garantido para o trajeto obtido por essa aproximação e a cota inferior para a rota ótima global são:
a) Limite superior de $720\text{ km}$ e cota inferior de $360\text{ km}$.
b) Limite superior de $960\text{ km}$ e cota inferior de $480\text{ km}$.
c) Limite superior de $1440\text{ km}$ e cota inferior de $480\text{ km}$.
d) Limite superior de $960\text{ km}$ e cota inferior de $240\text{ km}$.
e) Limite superior de $1920\text{ km}$ e cota inferior de $960\text{ km}$.

<!-- id: q56 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: dificil | objeto: teoria-dos-grafos -->
### Questão 56
A comissão organizadora de um concurso vestibular precisa agendar as provas finais de 7 disciplinas especializadas $(D_1, D_2, \dots, D_7)$ no menor número possível de turnos de aplicação, de modo que nenhum candidato inscrito em duas disciplinas com interseção de inscrições realize exames no mesmo turno. O grafo de conflitos $G$ é simples, conexo e possui grau máximo $\Delta(G) = 3$. O Teorema de Brooks assevera que, para todo grafo conexo simples, o número cromático satisfaz $\chi(G) \le \Delta(G)$, com exceção exclusiva de grafos completos $K_n$ e ciclos de comprimento ímpar $C_{2k+1}$ (casos em que $\chi(G) = \Delta(G) + 1$). Sabendo que o grafo $G$ não é isomorfo ao ciclo $C_7$ e não é completo, e que as disciplinas $\{D_1, D_2, D_3\}$ possuem conflitos simultâneos entre si formando um subgrafo $K_3$, o número mínimo exato de turnos necessários ($\chi(G)$) é igual a:
a) 2 turnos.
b) 5 turnos.
c) 4 turnos.
d) 3 turnos.
e) 7 turnos.

<!-- id: q57 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: dificil | objeto: teoria-dos-grafos -->
### Questão 57
Em uma rede de distribuição de combustível modelada como um dígrafo ponderado, o Teorema do Fluxo Máximo e Corte Mínimo (fluxo máximo em rede) estabelece que a capacidade máxima de escoamento de um fluido da fonte $s$ até o terminal receptor $t$ é numericamente idêntica à capacidade do corte que separa $s$ de $t$ com menor soma de capacidades das arestas de travessia. Considere as capacidades dos trechos expressas em metros cúbicos por hora $(\text{m}^3/\text{h})$: $s \to A: 10$; $s \to B: 12$; $A \to B: 2$; $A \to C: 8$; $B \to C: 5$; $B \to t: 7$; e $C \to t: 11$. A vazão volumétrica máxima que pode ser escoada em regime permanente da fonte $s$ para o receptor $t$ e as arestas que compõem o corte mínimo limitante são, respectivamente:
a) Vazão de $25\text{ m}^3/\text{h}$ e corte composto por $(A, B)$ e $(C, t)$.
b) Vazão de $20\text{ m}^3/\text{h}$ e corte composto por $(A, C)$, $(B, C)$ e $(B, t)$.
c) Vazão de $22\text{ m}^3/\text{h}$ e corte composto por $(s, A)$ e $(s, B)$.
d) Vazão de $15\text{ m}^3/\text{h}$ e corte composto por $(s, A)$ e $(B, t)$.
e) Vazão de $18\text{ m}^3/\text{h}$ e corte composto por $(B, t)$ e $(C, t)$.

<!-- id: q58 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: dificil | objeto: teoria-dos-grafos -->
### Questão 58
O Teorema de Menger (1927) estabelece que, para quaisquer dois vértices não adjacentes $u$ e $v$ de um grafo conexo, o número mínimo de vértices cuja remoção desconecta $u$ de $v$ é exatamente igual ao número máximo de caminhos internamente disjuntos entre $u$ e $v$. A conectividade de vértices de um grafo, denotada por $\kappa(G)$, representa o número mínimo de nós cuja remoção desconecta o grafo ou o reduz a um único vértice. Considere um anel redundante de 6 roteadores estruturado como um grafo 3-regular: os vértices são $\{1, 2, 3, 4, 5, 6\}$, com conexões no ciclo perimetral $(1-2-3-4-5-6-1)$ e três conexões diametrais cruzadas $(1-4)$, $(2-5)$ e $(3-6)$. A conectividade de vértices $\kappa(G)$ dessa rede de comunicação e o número máximo de caminhos internamente disjuntos entre os roteadores antipodais 1 e 4 são, respectivamente:
a) $\kappa(G) = 2$ e 2 caminhos internamente disjuntos.
b) $\kappa(G) = 1$ e 2 caminhos internamente disjuntos.
c) $\kappa(G) = 3$ e 4 caminhos internamente disjuntos.
d) $\kappa(G) = 4$ e 3 caminhos internamente disjuntos.
e) $\kappa(G) = 3$ e 3 caminhos internamente disjuntos.

<!-- id: q59 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: dificil | objeto: teoria-dos-grafos -->
### Questão 59
Uma brigada de engenharia militar precisa inspecionar galerias subterrâneas de uma fortificação. A estrutura é modelada como um grafo conexo com 6 cruzamentos $\{A, B, C, D, E, F\}$ e galerias com os seguintes comprimentos em metros: $A - B: 100$; $B - C: 120$; $C - D: 110$; $D - E: 90$; $E - F: 130$; $F - A: 140$; $B - E: 150$; e $C - F: 160$. O comando analisa dois planos táticos:
Plano I: Visitar cada cruzamento exatamente uma vez e retornar à base inicial (Circuito Hamiltoniano).
Plano II: Percorrer cada galeria pelo menos uma vez e retornar à base, minimizando a repetição de trechos (Problema do Carteiro Chinês / Eulerização de grafos).
Analisando a estrutura dos graus dos cruzamentos e as distâncias, a viabilidade de execução do Plano I e o trajeto mínimo absoluto percorrido para cumprir o Plano II são:
a) O Plano I é inviável; e o trajeto mínimo no Plano II totaliza 1250 metros.
b) O Plano I é viável; e o trajeto mínimo no Plano II totaliza 1250 metros.
c) O Plano I é viável; e o trajeto mínimo no Plano II totaliza 1310 metros.
d) O Plano I é inviável; e o trajeto mínimo no Plano II totaliza 1000 metros.
e) O Plano I é viável; e o trajeto mínimo no Plano II totaliza 1440 metros.

<!-- id: q60 | tipo: multipla-escolha | habilidade: EM13MAT407 | dificuldade: dificil | objeto: teoria-dos-grafos -->
### Questão 60
Uma empresa de eletrificação rural foi contratada para implantar redes de energia interligando 6 comunidades isoladas $(V_1, V_2, V_3, V_4, V_5, V_6)$ ao menor custo possível e sem fechamento de ciclos. Cada quilômetro de linha implantada possui um custo fixo de 50.000 reais. As extensões viáveis em quilômetros são dadas por: $V_1 - V_2: 12$; $V_1 - V_3: 8$; $V_2 - V_3: 9$; $V_2 - V_4: 14$; $V_3 - V_4: 11$; $V_3 - V_5: 7$; $V_4 - V_5: 10$; $V_4 - V_6: 6$; e $V_5 - V_6: 15$. Pela Propriedade do Corte, em qualquer particionamento dos vértices em dois subconjuntos disjuntos $S$ e $V \setminus S$, a conexão de menor peso que atravessa a fronteira do corte pertence compulsoriamente a qualquer Árvore Geradora Mínima. Considerando o corte definido por $S = \{V_4, V_6\}$ e $V \setminus S = \{V_1, V_2, V_3, V_5\}$, o valor total do investimento para eletrificar todas as comunidades e a aresta de peso mínimo que cruza esse corte são, respectivamente:
a) Investimento de 2.000.000 reais e aresta $(V_4, V_5)$.
b) Investimento de 1.800.000 reais e aresta $(V_3, V_4)$.
c) Investimento de 2.000.000 reais e aresta $(V_4, V_6)$.
d) Investimento de 2.250.000 reais e aresta $(V_2, V_4)$.
e) Investimento de 2.500.000 reais e aresta $(V_5, V_6)$.

---

## Gabaritos e Resoluções (Difícil)

**Questão 41**
**Gabarito:** B
- **Etapa 1:** Identificação do modelo de grafos e formulação pelo Algoritmo de Kruskal. Em um grafo conexo com $V = 6$ vértices, a Árvore Geradora Mínima (MST) é composta por exatamente $V - 1 = 5$ arestas acíclicas que minimizam o somatório dos pesos. O algoritmo de Kruskal ordena todas as arestas em ordem crescente de peso e as incorpora sucessivamente, descartando aquelas cujos extremos já pertençam à mesma componente conexa (evitando a criação de ciclos).
- **Etapa 2:** Execução sistemática da ordenação e seleção das conexões:
  1. Aresta $(D, E)$ de peso 6: aceita. Componente: $\{D, E\}$.
  2. Aresta $(A, B)$ de peso 7: aceita. Componentes: $\{A, B\}, \{D, E\}$.
  3. Aresta $(D, F)$ de peso 8: aceita. Componentes: $\{A, B\}, \{D, E, F\}$.
  4. Aresta $(E, F)$ de peso 9: conecta vértices que já estão no mesmo componente $\{D, E, F\}$, fechando o ciclo triangular $(D - E - F - D)$. Portanto, é rejeitada.
  5. Aresta $(A, C)$ de peso 9: aceita. Componentes: $\{A, B, C\}, \{D, E, F\}$.
  6. Aresta $(B, C)$ de peso 10: conecta vértices já unidos em $\{A, B, C\}$, fechando ciclo. Rejeitada.
  7. Aresta $(C, D)$ de peso 11: conecta as duas componentes $\{A, B, C\}$ e $\{D, E, F\}$ sem formar ciclos. Aceita.
  Com 5 arestas incorporadas, todos os 6 polos estão conectados. Custo total da MST: $6 + 7 + 8 + 9 + 11 = 41$ (centenas de milhares de reais). A conexão de maior peso inserida é $C - D$ com peso 11.

**Questão 42**
**Gabarito:** C
- **Etapa 1:** Formulação pelo Teorema de Dirac para existência de circuitos hamiltonianos. Para um grafo simples com $n = 12$ servidores, o Teorema de Dirac estipula como condição suficiente que o grau de cada vértice satisfaça $d(v) \ge \frac{n}{2} = \frac{12}{2} = 6$. Pelo Lema dos Apertos de Mão ($\sum d(v) = 2|E|$), o número de arestas em um grafo é a metade da soma dos graus de seus vértices.
- **Etapa 2:** Cálculo da variação de arestas necessárias e determinação dos cabos adicionais.
  Na configuração inicial 4-regular, cada um dos 12 servidores tem grau 4:
  $$|E_{\text{inicial}}| = \frac{12 \times 4}{2} = 24\text{ cabos}$$
  Para atingir o limiar de Dirac de forma econômica (grafo 6-regular, com $d(v) = 6$ para todos os servidores):
  $$|E_{\text{final}}| = \frac{12 \times 6}{2} = 36\text{ cabos}$$
  Portanto, o número mínimo de cabos adicionais a instalar é $36 - 24 = 12$ cabos.

**Questão 43**
**Gabarito:** E
- **Etapa 1:** Modelagem da complexidade fatorial do Problema do Caixeiro Viajante (PCV) simétrico e formulação por ramificação de rotas. Em um grafo completo ponderado não direcionado com $n$ vértices, a quantidade de circuitos hamiltonianos distintos (desconsiderando sentido horário/anti-horário e rotações de ponto de partida) é dada por:
  $$\text{Total de circuitos} = \frac{(n-1)!}{2}$$
  Para $n = 6$ cidades, temos $\frac{(6-1)!}{2} = \frac{5!}{2} = \frac{120}{2} = 60$ circuitos.
- **Etapa 2:** Resolução passo a passo e determinação da rota ótima. Analisando as arestas de menor extensão incidentes em cada polo: a menor conexão a partir de $C_0$ é $(C_0, C_4) = 15$; partindo de $C_4$, a menor aresta para cidades não visitadas é $(C_4, C_5) = 32$ ou $(C_4, C_3) = 28$. Avaliando o circuito $C_0 \to C_1 \to C_2 \to C_3 \to C_5 \to C_4 \to C_0$:
  $$\text{Distância} = c(C_0, C_1) + c(C_1, C_2) + c(C_2, C_3) + c(C_3, C_5) + c(C_5, C_4) + c(C_4, C_0)$$
  $$\text{Distância} = 20 + 25 + 18 + 22 + 32 + 15 = 132\text{ km}$$
  Qualquer outra permutação força o uso de arestas mais longas (como $C_1 - C_5 = 40$, $C_0 - C_2 = 42$, $C_2 - C_4 = 45$ ou $C_2 - C_5 = 50$), elevando a soma acima de $144\text{ km}$. Logo, o comprimento mínimo é $132\text{ km}$.

**Questão 44**
**Gabarito:** D
- **Etapa 1:** Aplicação da Fórmula de Euler para grafos planares conexos ($V - E + F = 2$) e dedução da desigualdade fundamental de planaridade. Dados $V = 10$ e $F = 8$, o número de conexões condutoras $E$ é:
  $$10 - E + 8 = 2 \implies 18 - E = 2 \implies E = 16\text{ trilhas}$$
- **Etapa 2:** Análise de planaridade do subgrafo completo $K_5$. Em qualquer grafo planar simples com $V \ge 3$, cada face é delimitada por no mínimo 3 arestas ($2E \ge 3F$). Substituindo $F = E - V + 2$ na inequação, obtém-se $2E \ge 3(E - V + 2) \implies E \le 3V - 6$.
  Para o grafo completo de 5 vértices $K_5$, temos $V = 5$ e $E = \frac{5 \times 4}{2} = 10$ arestas. Aplicando o limitante superior:
  $$E \le 3(5) - 6 = 15 - 6 = 9$$
  Como $K_5$ possui 10 arestas e $10 \le 9$ é uma contradição matemática, $K_5$ é intrinsecamente não planar e não pode ser implementado em camada única sem cruzamento de trilhas.

**Questão 45**
**Gabarito:** D
- **Etapa 1:** Modelagem por coloração de grafos, identificação de número de clique $\omega(G)$ e Teorema das Quatro Cores. O número cromático $\chi(G)$ é limitado inferiormente pelo tamanho do maior subgrafo completo contido em $G$, isto é, $\chi(G) \ge \omega(G)$. Como o subgrafo induzido por $\{T_1, T_2, T_3, T_4\}$ é $K_4$, temos $\chi(G) \ge 4$.
- **Etapa 2:** Construção de uma 4-coloração própria válida e aplicação do Teorema das Quatro Cores.
  Atribuindo as cores $\{1, 2, 3, 4\}$ aos vértices de $K_4$: $c(T_1) = 1$, $c(T_2) = 2$, $c(T_3) = 3$ e $c(T_4) = 4$.
  - A estação $T_5$ é vizinha de $T_1$ e $T_2$; pode receber $c(T_5) = 3$ sem conflito.
  - A estação $T_6$ é vizinha de $T_3$ e $T_4$; pode receber $c(T_6) = 1$.
  - As estações $T_7$ e $T_8$ formam triângulo com $T_6$ e não possuem arestas com $\{T_1, T_2, T_3, T_4, T_5\}$; assim, com $c(T_6) = 1$, podemos atribuir $c(T_7) = 2$ e $c(T_8) = 3$.
  Como todos os vértices adjacentes possuem cores distintas, 4 cores são suficientes, logo $\chi(G) = 4$. Ademais, pelo célebre Teorema das Quatro Cores (provado por Appel e Haken em 1976), qualquer grafo planar necessita de no máximo 4 cores para garantir coloração própria de vértices.

**Questão 46**
**Gabarito:** A
- **Etapa 1:** Formulação pelo Algoritmo de Prim a partir da raiz $E_0$. O algoritmo de Prim expande iterativamente uma única componente conexa $S$, selecionando a cada passo a aresta de menor peso que conecta um vértice já pertencente a $S$ a um vértice exterior $V \setminus S$.
- **Etapa 2:** Execução ordenada passo a passo da fronteira de corte:
  1. Inicialização: $S = \{E_0\}$. Arestas disponíveis: $(E_0, D_1)=4$ e $(E_0, D_2)=8$. Seleciona-se $(E_0, D_1)$ de peso 4. $S = \{E_0, D_1\}$.
  2. Fronteira: $(E_0, D_2)=8$, $(D_1, D_2)=3$, $(D_1, D_3)=6$. Seleciona-se $(D_1, D_2)$ de peso 3. $S = \{E_0, D_1, D_2\}$.
  3. Fronteira: $(D_1, D_3)=6$, $(D_2, D_4)=7$, $(D_2, D_5)=9$. Seleciona-se $(D_1, D_3)$ de peso 6. $S = \{E_0, D_1, D_2, D_3\}$.
  4. Fronteira: $(D_3, D_4)=5$, $(D_3, D_6)=8$, $(D_2, D_4)=7$, $(D_2, D_5)=9$. Seleciona-se $(D_3, D_4)$ de peso 5. $S = \{E_0, D_1, D_2, D_3, D_4\}$.
  5. Fronteira: $(D_4, D_5)=2$, $(D_4, D_6)=4$, $(D_3, D_6)=8$. Seleciona-se $(D_4, D_5)$ de peso 2. $S = \{E_0, D_1, D_2, D_3, D_4, D_5\}$.
  6. Fronteira para conectar o último vértice $D_6$: $(D_4, D_6)=4$, $(D_5, D_6)=6$, $(D_3, D_6)=8$. Seleciona-se $(D_4, D_6)$ de peso 4.
  Extensão total: $4 + 3 + 6 + 5 + 2 + 4 = 24\text{ km}$. A ordem de incorporação é $(E_0, D_1), (D_1, D_2), (D_1, D_3), (D_3, D_4), (D_4, D_5), (D_4, D_6)$.

**Questão 47**
**Gabarito:** E
- **Etapa 1:** Identificação da hipótese do Teorema de Ore. Para um grafo simples com $n = 8$ vértices, o Teorema de Ore estabelece que, se para **todo** par de vértices não adjacentes $\{u, v\}$ a soma dos graus cumpre $d(u) + d(v) \ge 8$, o grafo é garantidamente hamiltoniano.
- **Etapa 2:** Análise de paridades e adjacência dos vértices de grau 3.
  Sejam $A$ e $B$ os dois satélites com grau 3, e $v_1, \dots, v_6$ os seis satélites com grau 5.
  - Para qualquer par entre um satélite de grau 5 e outro de grau 5: $5 + 5 = 10 \ge 8$.
  - Para qualquer par entre um satélite de grau 3 e outro de grau 5: $3 + 5 = 8 \ge 8$.
  - Para o par $\{A, B\}$ formado pelos dois satélites de grau 3: $d(A) + d(B) = 3 + 3 = 6 < 8$.
  A condição $d(u) + d(v) \ge 8$ só se aplica a vértices **não adjacentes**. Logo, para que nenhuma violação da hipótese de Ore ocorra no grafo, $A$ e $B$ não podem ser não adjacentes; isto é, $A$ e $B$ devem ser compulsoriamente adjacentes (conectados diretamente por um enlace).

**Questão 48**
**Gabarito:** A
- **Etapa 1:** Enunciado e critério do Teorema do Casamento de Hall. Em um grafo bipartido $G = (T \cup P, E)$, existe um emparelhamento que cobre todos os elementos de $T$ se, e somente se, para todo subconjunto não vazio $S \subseteq T$, a cardinalidade do conjunto de vizinhos satisfizer $|N(S)| \ge |S|$. Caso exista algum subconjunto com $|N(S)| < |S|$, o emparelhamento perfeito é matematicamente impossível.
- **Etapa 2:** Identificação do subconjunto crítico que viola a condição de Hall.
  Considere o subconjunto de 4 tarefas $S = \{t_1, t_2, t_3, t_4\}$.
  A união de suas vizinhanças é:
  $$N(S) = N(t_1) \cup N(t_2) \cup N(t_3) \cup N(t_4) = \{p_1, p_2\} \cup \{p_1, p_3\} \cup \{p_2, p_3\} \cup \{p_1, p_2, p_3\} = \{p_1, p_2, p_3\}$$
  Verifica-se que $|S| = 4$ e $|N(S)| = 3$. Como $|N(S)| = 3 < 4 = |S|$, 4 tarefas concorrem por apenas 3 processadores compatíveis, violando a condição de Hall e impedindo a alocação completa.

**Questão 49**
**Gabarito:** B
- **Etapa 1:** Montagem das equações estruturais pelo Lema dos Apertos de Mão e Fórmula de Euler. Como o grafo viário é 3-regular, temos $d(v) = 3$ para todo vértice. Pelo Lema dos Apertos de Mão:
  $$\sum_{v \in V} d(v) = 2E \implies 3V = 2E \implies E = \frac{3}{2} V$$
  O número total de faces é $F = 15$. Pela Fórmula de Euler para grafos planares conexos:
  $$V - E + F = 2$$
- **Etapa 2:** Resolução do sistema algébrico e cálculo do orçamento total:
  $$V - \frac{3}{2} V + 15 = 2 \implies -\frac{1}{2} V = 2 - 15 \implies -\frac{1}{2} V = -13 \implies V = 26\text{ cruzamentos}$$
  $$E = \frac{3}{2} \times 26 = 39\text{ avenidas}$$
  O custo total de videomonitoramento é dado pelo produto do número de cruzamentos pelo custo unitário:
  $$\text{Investimento} = 26 \times 800\text{ reais} = 20.800\text{ reais}$$

**Questão 50**
**Gabarito:** E
- **Etapa 1:** Execução sistemática da Heurística do Vizinho Mais Próximo a partir do vértice $A$.
  1. De $A$, os vértices não visitados são $\{B(12), C(10), D(19), E(8)\}$. A menor distância é até $E$ (peso 8). Caminho: $A \to E$ (custo 8).
  2. De $E$, os não visitados são $\{B(20), C(18), D(4)\}$. O mais próximo é $D$ (peso 4). Caminho: $A \to E \to D$ (custo $8 + 4 = 12$).
  3. De $D$, os não visitados são $\{B(7), C(6)\}$. O mais próximo é $C$ (peso 6). Caminho: $A \to E \to D \to C$ (custo $12 + 6 = 18$).
  4. De $C$, o único não visitado é $B$ com $c(C, B) = 3$. Caminho: $A \to E \to D \to C \to B$ (custo $18 + 3 = 21$).
  5. Retorno de $B$ à origem $A$: $c(B, A) = 12$. Custo do circuito guloso: $21 + 12 = 33\text{ km}$.
- **Etapa 2:** Determinação do circuito ótimo global e cálculo do gap de otimização.
  Analisando rotas concorrentes, o circuito $A \to C \to B \to D \to E \to A$ possui custo:
  $$\text{Custo} = c(A, C) + c(C, B) + c(B, D) + c(D, E) + c(E, A) = 10 + 3 + 7 + 4 + 8 = 32\text{ km}$$
  Nenhum circuito hamiltoniano pode ter custo inferior a 32 km, pois exigiria conexões inexistentes ou mais curtas que as mínimas locais. O gap entre a heurística e o ótimo é $33 - 32 = 1\text{ km}$.

**Questão 51**
**Gabarito:** D
- **Etapa 1:** Análise de pesos iguais no Algoritmo de Kruskal e análise combinatória de árvores geradoras. O grafo possui $V = 5$ vértices, exigindo $V - 1 = 4$ arestas para formar a MST. As arestas ordenadas por peso são:
  - Peso 10: $(P_1, P_2), (P_1, P_3), (P_2, P_3)$ (triângulo entre $\{P_1, P_2, P_3\}$).
  - Peso 15: $(P_4, P_5)$.
  - Peso 20: $(P_2, P_4), (P_3, P_4)$.
  - Peso 25: $(P_3, P_5)$.
- **Etapa 2:** Contagem das configurações de menor peso e cálculo do custo:
  1. Para conectar o subconjunto $\{P_1, P_2, P_3\}$ sem formar ciclo, devemos escolher exatamente 2 das 3 arestas de peso 10. O número de maneiras é $\binom{3}{2} = 3$ opções (custo $10 + 10 = 20$).
  2. A aresta $(P_4, P_5)$ de peso 15 conecta a componente externa sem formar ciclo; sua escolha é obrigatória em qualquer MST (1 opção, custo 15).
  3. Para unir a componente $\{P_1, P_2, P_3\}$ à componente $\{P_4, P_5\}$, as opções mais baratas são as arestas de peso 20: $(P_2, P_4)$ ou $(P_3, P_4)$. Qualquer uma das duas conecta as componentes perfeitamente sem gerar ciclo (2 opções, custo 20). A aresta de peso 25 é descartada pela minimalidade.
  Total de MSTs distintas: $3 \times 1 \times 2 = 6$ árvores distintas.
  Custo total de qualquer uma delas: $10 + 10 + 15 + 20 = 55\text{ milhões de reais}$.

**Questão 52**
**Gabarito:** B
- **Etapa 1:** Dedução da cota de arestas em grafos planares bipartidos. Em um grafo bipartido, todos os ciclos têm comprimento par, logo o menor ciclo possível tem comprimento no mínimo 4 (cintura $g \ge 4$). Assim, cada face é delimitada por no mínimo 4 arestas, gerando a desigualdade $2E \ge 4F \implies F \le \frac{E}{2}$.
- **Etapa 2:** Combinação com a Fórmula de Euler e prova de não planaridade de $K_{3,3}$. Substituindo $F = E - V + 2$ na inequação:
  $$E - V + 2 \le \frac{E}{2} \implies \frac{E}{2} \le V - 2 \implies E \le 2V - 4$$
  Para o grafo bipartido completo $K_{3,3}$, temos $V = 3 + 3 = 6$ vértices e $E = 3 \times 3 = 9$ arestas. Aplicando o limite superior:
  $$E \le 2(6) - 4 = 12 - 4 = 8$$
  Como $K_{3,3}$ possui 9 arestas e $9 \le 8$ é falso, o grafo viola compulsoriamente a condição de planaridade, configurando-se como não planar (um dos grafos fundamentais do Teorema de Kuratowski).

**Questão 53**
**Gabarito:** B
- **Etapa 1:** Execução do Algoritmo de Gale-Shapley com médicos propondo aos hospitais (versão proposer-optimal).
  - **Rodada 1:**
    - $M_1$ propõe para $H_1$ (sua 1ª opção).
    - $M_2$ propõe para $H_2$ (sua 1ª opção).
    - $M_3$ propõe para $H_1$ (sua 1ª opção).
    - $H_1$ avalia $M_1$ e $M_3$. Na lista de $H_1$ ($M_2 > M_1 > M_3$), $M_1$ é preferido a $M_3$. $H_1$ retém $M_1$ e rejeita $M_3$.
    - $H_2$ retém $M_2$.
- **Etapa 2:** Resolução das rodadas subsequentes e verificação de estabilidade:
  - **Rodada 2:**
    - $M_3$ (rejeitado) propõe para sua 2ª opção: $H_2$.
    - $H_2$ avalia o pretendente retido $M_2$ e o novo proponente $M_3$. Na lista de $H_2$ ($M_1 > M_2 > M_3$), $M_2$ é preferido a $M_3$. $H_2$ mantém $M_2$ e rejeita $M_3$.
  - **Rodada 3:**
    - $M_3$ propõe para sua 3ª opção: $H_3$.
    - Como $H_3$ está vago, aceita $M_3$.
  Pares finais formados: $(M_1 - H_1), (M_2 - H_2), (M_3 - H_3)$. Ambos os médicos $M_1$ e $M_2$ obtiveram suas primeiras escolhas, impossibilitando a formação de pares bloqueadores.

**Questão 54**
**Gabarito:** A
- **Etapa 1:** Formulação pelo Teorema de Kirchhoff (contagem de árvores geradoras Theorem) e análise combinatória de árvores. O grafo possui $V = 4$ vértices e $E = 5$ arestas: as 4 arestas do ciclo perimetral $\{(1,2), (2,3), (3,4), (4,1)\}$ mais a corda transversal $(1,3)$. Qualquer árvore geradora deve conter exatamente $V - 1 = 3$ arestas.
- **Etapa 2:** Cálculo pelo determinante do cofator da Matriz Laplaciana $L = D - A$.
  Os graus dos vértices são $d(1)=3$, $d(2)=2$, $d(3)=3$ e $d(4)=2$.
  A matriz Laplaciana $L$ é:
  $$L = \begin{bmatrix} 3 & -1 & -1 & -1 \\ -1 & 2 & -1 & 0 \\ -1 & -1 & 3 & -1 \\ -1 & 0 & -1 & 2 \end{bmatrix}$$
  Eliminando a linha 4 e a coluna 4 para extrair o cofator $C_{4,4}$:
  $$\det(L_{4,4}) = \det \begin{bmatrix} 3 & -1 & -1 \\ -1 & 2 & -1 \\ -1 & -1 & 3 \end{bmatrix}$$
  Calculando o determinante $3 \times 3$ pela regra de Sarrus:
  $$\det = 3(2 \cdot 3 - (-1)(-1)) - (-1)((-1) \cdot 3 - (-1)(-1)) + (-1)((-1)(-1) - 2(-1))$$
  $$\det = 3(6 - 1) + 1(-3 - 1) - 1(1 + 2) = 15 - 4 - 3 = 8$$
  Logo, o grafo admite exatamente 8 árvores geradoras distintas (o que corresponde a todos os $\binom{5}{3} = 10$ subconjuntos de 3 arestas exceto os 2 triângulos formados pelas faces internas).

**Questão 55**
**Gabarito:** B
- **Etapa 1:** Fundamentação teórica do Algoritmo de 2-Aproximação para o PCV Métrico. A remoção de qualquer aresta de um circuito hamiltoniano produz um caminho gerador, o qual constitui uma árvore geradora. Como a Árvore Geradora Mínima (MST) possui peso mínimo entre todas as árvores geradoras possíveis da rede, temos necessariamente $C_{\text{ótimo}} > C_{\text{caminho}} \ge W_{\text{MST}} = 480\text{ km}$. Assim, $480\text{ km}$ é a cota inferior para a rota ótima.
- **Etapa 2:** Determinação do limite superior via duplicação da MST e atalhos triangulares. Ao duplicar todas as arestas da MST, o custo do multigrafo gerado é exatamente $2 \cdot W_{\text{MST}} = 2 \times 480 = 960\text{ km}$.
  Como todo vértice no multigrafo duplicado passa a ter grau par, existe nele um circuito euleriano fechado de comprimento exato $960\text{ km}$.
  Ao converter o circuito euleriano em circuito hamiltoniano utilizando "atalhos" (pulando nós intermediários já visitados), a Desigualdade Triangular garante que cada atalho direto possui comprimento menor ou igual à soma dos trechos contornados:
  $$C_{\text{aprox}} \le 2 \cdot W_{\text{MST}} = 960\text{ km}$$
  Portanto, o algoritmo garante um limite superior de $960\text{ km}$ e cota inferior para o ótimo de $480\text{ km}$.

**Questão 56**
**Gabarito:** D
- **Etapa 1:** Enunciado do Teorema de Brooks e limites inferior e superior do número cromático $\chi(G)$.
  1. Limite inferior: O grafo de conflitos contém um triângulo $\{D_1, D_2, D_3\}$, que é um subgrafo completo $K_3$. Como três disciplinas com conflito mútuo demandam no mínimo 3 turnos distintos, temos $\chi(G) \ge \chi(K_3) = 3$.
  2. Limite superior: O Teorema de Brooks estabelece que para todo grafo conexo simples com grau máximo $\Delta$, vale $\chi(G) \le \Delta$, exceto se $G$ for completo ou ciclo ímpar.
- **Etapa 2:** Aplicação do teorema e determinação do número cromático:
  O grafo tem $\Delta(G) = 3$. Como $G$ possui 7 vértices e $\Delta = 3 < 6$, $G$ não é completo. Além disso, $G$ não é um ciclo ímpar $C_7$ e contém vértices de grau 3 (ciclos são estritamente 2-regulares). Pelo Teorema de Brooks, temos:
  $$\chi(G) \le \Delta(G) = 3$$
  Cruzando as desigualdades $3 \le \chi(G) \le 3$, conclui-se que $\chi(G) = 3$. São necessários exatamente 3 turnos de aplicação.

**Questão 57**
**Gabarito:** E
- **Etapa 1:** Formulação pelo Teorema de fluxo máximo em rede (fluxo máximo Min-Cut). Em uma rede de fluxo, a vazão máxima que transita da fonte $s$ ao sumidouro $t$ é igual à capacidade do corte mínimo $(S, T)$, onde $s \in S$, $t \in T$, e a capacidade é a soma das capacidades das arestas que partem de $S$ em direção a $T$.
- **Etapa 2:** Determinação dos caminhos aumentantes e identificação do corte saturado:
  - Caminho 1: $s \to A \to C \to t$ com capacidade residual $\min(10, 8, 11) = 8\text{ m}^3/\text{h}$.
  - Caminho 2: $s \to B \to t$ com capacidade residual $\min(12, 7) = 7\text{ m}^3/\text{h}$.
  - Caminho 3: $s \to B \to C \to t$ com capacidade residual $\min(12 - 7, 5, 11 - 8) = \min(5, 5, 3) = 3\text{ m}^3/\text{h}$.
  Fluxo acumulado total: $8 + 7 + 3 = 18\text{ m}^3/\text{h}$.
  Após essas saturações, a aresta $(B, t)$ está com fluxo $7/7$ e $(C, t)$ está com fluxo $11/11$. Ambas as arestas incidentes em $t$ estão saturadas, impedindo novos caminhos aumentantes. O corte $S = \{s, A, B, C\}$ e $T = \{t\}$ tem capacidade $c(B, t) + c(C, t) = 7 + 11 = 18\text{ m}^3/\text{h}$, comprovando que o fluxo máximo é $18\text{ m}^3/\text{h}$.

**Questão 58**
**Gabarito:** E
- **Etapa 1:** Aplicação do Teorema de Menger e análise da conectividade de vértices $\kappa(G)$. O Teorema de Menger assegura que o número máximo de caminhos internamente disjuntos entre dois nós não adjacentes é igual ao menor número de vértices cuja remoção os desconecta. Para qualquer grafo simples, tem-se $\kappa(G) \le \lambda(G) \le \delta(G)$, onde $\delta(G) = 3$ é o grau mínimo da rede 3-regular.
- **Etapa 2:** Construção dos caminhos internamente disjuntos entre os nós antipodais 1 e 4:
  - Caminho 1: aresta direta $1 - 4$ (sem vértices internos).
  - Caminho 2 (pelo ramo superior): $1 - 2 - 5 - 4$ (usando a corda $2-5$). Vértices internos: $\{2, 5\}$.
  - Caminho 3 (pelo ramo inferior): $1 - 6 - 3 - 4$ (usando a corda $3-6$). Vértices internos: $\{3, 6\}$.
  Os conjuntos de vértices internos $\{2, 5\}$ e $\{3, 6\}$ são disjuntos entre si. Portanto, existem exatamente 3 caminhos internamente disjuntos. Além disso, a remoção de quaisquer 2 vértices arbitrários jamais desconecta o grafo, confirmando que a conectividade de vértices é $\kappa(G) = 3$.

**Questão 59**
**Gabarito:** B
- **Etapa 1:** Avaliação da existência de Circuito Hamiltoniano (Plano I). Mapeando os graus dos cruzamentos:
  - $d(A) = 2$ (arestas com $B, F$);
  - $d(B) = 3$ (arestas com $A, C, E$);
  - $d(C) = 3$ (arestas com $B, D, F$);
  - $d(D) = 2$ (arestas com $C, E$);
  - $d(E) = 3$ (arestas com $D, F, B$);
  - $d(F) = 3$ (arestas com $E, A, C$).
  O circuito fechado $A \to B \to C \to D \to E \to F \to A$ percorre todas as 6 estações exatamente uma vez e retorna a $A$ usando apenas conexões existentes na malha. Logo, o Plano I é viável.
- **Etapa 2:** Resolução do Problema do Carteiro Chinês por emparelhamento de vértices de grau ímpar (Plano II).
  Os vértices de grau ímpar são $\{B, C, E, F\}$ (4 vértices). Pelo Teorema de Euler, o grafo requer a duplicação de caminhos entre esses vértices para que todos os graus fiquem pares. Avaliando os emparelhamentos possíveis:
  - Emparelhar $(B, C)$ e $(E, F)$: custo adicional $= c(B, C) + c(E, F) = 120 + 130 = 250\text{ m}$.
  - Emparelhar $(B, E)$ e $(C, F)$: custo adicional $= c(B, E) + c(C, F) = 150 + 160 = 310\text{ m}$.
  - Emparelhar $(B, F)$ e $(C, E)$: caminho mais curto de $B$ a $F$ via $A$ custa $100 + 140 = 240\text{ m}$; de $C$ a $E$ via $D$ custa $110 + 90 = 200\text{ m}$. Custo adicional $= 240 + 200 = 440\text{ m}$.
  O emparelhamento ótimo adiciona $250\text{ m}$ duplicando as galerias $B - C$ e $E - F$.
  A soma das extensões de todas as 8 galerias originais é:
  $$100 + 120 + 110 + 90 + 130 + 140 + 150 + 160 = 1000\text{ metros}$$
  Distância mínima total no Plano II: $1000 + 250 = 1250\text{ metros}$.

**Questão 60**
**Gabarito:** A
- **Etapa 1:** Execução do Algoritmo de Kruskal para determinação da Árvore Geradora Mínima.
  Ordenando as conexões em ordem crescente de extensão:
  1. $(V_4, V_6) = 6\text{ km}$: aceita. Componente: $\{V_4, V_6\}$.
  2. $(V_3, V_5) = 7\text{ km}$: aceita. Componente: $\{V_3, V_5\}$.
  3. $(V_1, V_3) = 8\text{ km}$: aceita. Componente: $\{V_1, V_3, V_5\}$.
  4. $(V_2, V_3) = 9\text{ km}$: aceita. Componente: $\{V_1, V_2, V_3, V_5\}$.
  5. $(V_4, V_5) = 10\text{ km}$: conecta as duas componentes $\{V_4, V_6\}$ e $\{V_1, V_2, V_3, V_5\}$ sem formar ciclo. Aceita.
  Com 5 conexões incorporadas, todas as 6 comunidades estão integradas.
  Extensão total da MST: $6 + 7 + 8 + 9 + 10 = 40\text{ km}$.
  Investimento total: $40\text{ km} \times 50.000\text{ reais/km} = 2.000.000\text{ reais}$.
- **Etapa 2:** Aplicação da Propriedade do Corte para a partição $S = \{V_4, V_6\}$ e $V \setminus S = \{V_1, V_2, V_3, V_5\}$.
  As conexões que atravessam a fronteira desse corte são:
  - $(V_4, V_2) = 14\text{ km}$;
  - $(V_4, V_3) = 11\text{ km}$;
  - $(V_4, V_5) = 10\text{ km}$;
  - $(V_6, V_5) = 15\text{ km}$.
  A aresta de menor extensão que cruza a fronteira do corte é $(V_4, V_5)$ com $10\text{ km}$. Pela Propriedade do Corte, essa aresta compõe obrigatoriamente a Árvore Geradora Mínima.

## Referências
- BRASIL. Ministério da Educação. Base Nacional Comum Curricular. Brasília: MEC, 2018.
- DIESTEL, Reinhard. Graph Theory. Graduate Texts in Mathematics. Springer, 2017.
- DANTE, Luiz Roberto. Matemática: Contexto e Aplicações - Volume Único. São Paulo: Ática, 2018.
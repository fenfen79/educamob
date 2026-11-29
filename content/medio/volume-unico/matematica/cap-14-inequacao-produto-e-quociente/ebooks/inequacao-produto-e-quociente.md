---
série: "Ensino Médio (Volume Único)"
disciplina: "Matemática"
unidade_temática: "Álgebra"
objeto_de_conhecimento: "Inequação Produto e Quociente"
habilidades: "EM13MAT302"
pré-requisitos: "Estudo do sinal de funções polinomiais do 1º e 2º grau; Conjuntos Numéricos; Intervalos Reais"
nível_dificuldade: "Intermediário"
tempo_estimado_de_leitura: "45 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Inequação Produto", "Inequação Quociente", "Estudo de Sinais", "Quadro de Sinais", "Função Afim", "Função Quadrática", "Álgebra"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC); Fundamentos de Matemática Elementar"
---

# Inequação Produto e Quociente

## Conceitos

O estudo das inequações produto e quociente constitui um pilar fundamental da álgebra elementar no Ensino Médio, estabelecendo as bases necessárias para a compreensão profunda do comportamento de funções reais e de suas interações. Ao longo deste material, mergulharemos em uma exploração rigorosa, detalhada e estritamente teórica sobre a natureza destas desigualdades, suas propriedades inerentes e as metodologias formais para a determinação de seus conjuntos solução, com ênfase particular no método do quadro de sinais (ou varal de sinais).

Em matemática, uma inequação é uma sentença matemática aberta expressa por uma desigualdade, a qual relaciona expressões algébricas e que é satisfeita apenas para determinados valores das variáveis envolvidas. O universo de soluções de uma inequação no campo dos números reais, denotado por $\mathbb{R}$, geralmente assume a forma de intervalos reais ou uniões de intervalos reais. Quando lidamos com o produto ou o quociente de duas ou mais funções, as inequações adquirem uma camada adicional de complexidade estrutural, exigindo não apenas a resolução individual de expressões, mas a análise combinada de seus comportamentos no que diz respeito à positividade, negatividade e nulidade.

### Fundamentos Algébricos das Desigualdades

Antes de prosseguirmos para as definições específicas de inequações produto e quociente, é imperativo formalizar os princípios operatórios dos números reais que governam as desigualdades. Consideremos dois números reais arbitrários, digamos $a$ e $b$, pertencentes ao conjunto $\mathbb{R}$. A regra dos sinais para a multiplicação e divisão de números reais dita que:

1. Se $a > 0$ e $b > 0$, então o produto $a \cdot b > 0$ e o quociente $\frac{a}{b} > 0$.
2. Se $a < 0$ e $b < 0$, então o produto $a \cdot b > 0$ e o quociente $\frac{a}{b} > 0$.
3. Se $a > 0$ e $b < 0$, então o produto $a \cdot b < 0$ e o quociente $\frac{a}{b} < 0$.
4. Se $a < 0$ e $b > 0$, então o produto $a \cdot b < 0$ e o quociente $\frac{a}{b} < 0$.

De forma análoga e compactada, podemos afirmar que o produto ou o quociente de dois números reais não nulos será estritamente positivo se, e somente se, os fatores possuírem o mesmo sinal. Contrariamente, o produto ou o quociente será estritamente negativo se, e somente se, os fatores exibirem sinais opostos. Tais princípios aritméticos triviais formam o alicerce absoluto do método analítico para resolver inequações produto e quociente, pois transporemos essa lógica numérica para o domínio das funções de variável real.

### Definição Formal de Inequação Produto

Sejam $f(x)$ e $g(x)$ funções reais de variável real, isto é, funções cujos domínios e contradomínios estão contidos no conjunto dos números reais $\mathbb{R}$. Uma inequação produto é caracterizada por qualquer desigualdade que assuma uma das seguintes formas canônicas:

- $f(x) \cdot g(x) > 0$ (o produto deve ser estritamente positivo)
- $f(x) \cdot g(x) < 0$ (o produto deve ser estritamente negativo)
- $f(x) \cdot g(x) \geq 0$ (o produto deve ser positivo ou nulo)
- $f(x) \cdot g(x) \leq 0$ (o produto deve ser negativo ou nulo)

A resolução matemática de uma inequação produto consiste em determinar, com precisão absoluta, o conjunto de todos os valores de $x$ no domínio interseção das funções envolvidas (isto é, $x \in Dom(f) \cap Dom(g)$) que tornem a proposição verdadeira. Para alcançar tal objetivo, evitamos sistematicamente o desenvolvimento algébrico do produto. Em outras palavras, não aplicamos a propriedade distributiva para expandir a expressão, pois isso, frequentemente, resultaria em um polinômio de grau superior, cuja fatoração ou determinação de raízes poderia ser consideravelmente mais árdua, como a obtenção de raízes de um polinômio de grau três ou quatro a partir de fatores lineares e quadráticos. 

Em vez de efetuar a multiplicação algébrica, adotamos uma abordagem analítica fragmentada: procedemos ao estudo do sinal de cada função componente, $f(x)$ e $g(x)$, individualmente. Uma vez mapeado o comportamento do sinal de cada função ao longo da reta real, sintetizamos essas informações utilizando o princípio fundamental da multiplicação de sinais previamente discutido, determinando assim o sinal do produto para qualquer subintervalo da reta numérica. 

### Definição Formal de Inequação Quociente

Analogamente à estrutura do produto, consideramos as mesmas funções $f(x)$ e $g(x)$. Uma inequação quociente é, por definição, uma desigualdade que se apresenta sob uma das seguintes matrizes estruturais:

- $\frac{f(x)}{g(x)} > 0$
- $\frac{f(x)}{g(x)} < 0$
- $\frac{f(x)}{g(x)} \geq 0$
- $\frac{f(x)}{g(x)} \leq 0$

O processo de resolução de uma inequação quociente é, do ponto de vista do estudo de sinais, praticamente idêntico ao processo empregado para as inequações produto. A regra dos sinais na divisão de números reais é equivalente à regra operatória na multiplicação. Contudo, surge aqui uma restrição de domínio vital e inegociável, oriunda dos fundamentos da aritmética: a divisão por zero não é definida no corpo dos números reais.

Por conseguinte, ao lidarmos com qualquer expressão fracionária, e em particular com inequações quociente, devemos estabelecer liminarmente a **condição de existência** (ou restrição do domínio): a função que atua como denominador jamais poderá assumir o valor nulo. Ou seja, devemos garantir explicitamente que $g(x) \neq 0$. Isso implica que os valores de $x$ que anulam o denominador, denominados raízes de $g(x)$, devem ser obrigatoriamente excluídos do conjunto solução final, independentemente de o símbolo da desigualdade ser "maior ou igual" ($\geq$) ou "menor ou igual" ($\leq$). Nas representações gráficas sobre a reta real, as raízes do denominador são invariavelmente sinalizadas por "bolinhas abertas" (círculos não preenchidos).

### O Estudo do Sinal de Funções Básicas

Como o cerne metodológico para a resolução dessas inequações repousa no estudo do sinal das funções envolvidas, torna-se crucial revisar exaustivamente como tal análise é conduzida para as funções mais recorrentes no Ensino Médio: a função polinomial do 1º grau (função afim) e a função polinomial do 2º grau (função quadrática).

#### Estudo do Sinal da Função Polinomial do 1º Grau

Uma função polinomial do 1º grau é definida pela lei de formação $f(x) = ax + b$, com coeficientes reais $a$ e $b$, e $a \neq 0$. A raiz desta função, ou seja, o valor de $x$ que anula a expressão (onde $f(x) = 0$), é obtida resolvendo a equação $ax + b = 0$, resultando em $x = -\frac{b}{a}$. A representação gráfica desta função no plano cartesiano é uma reta oblíqua que cruza o eixo das abscissas exatamente na raiz.

O comportamento do sinal da função afim é totalmente ditado pelo coeficiente angular $a$. Temos duas ramificações teóricas principais:

**Primeiro caso: Função Crescente ($a > 0$)**
Quando o coeficiente de $x$ é estritamente positivo, a reta possui inclinação ascendente (da esquerda para a direita). Como a reta cruza o eixo $x$ em $x = -\frac{b}{a}$:
- Para valores de $x$ à esquerda da raiz ($x < -\frac{b}{a}$), o gráfico está abaixo do eixo das abscissas. Consequentemente, a função assume valores estritamente negativos ($f(x) < 0$).
- No ponto exato da raiz ($x = -\frac{b}{a}$), o gráfico intercepta o eixo. Consequentemente, a função é nula ($f(x) = 0$).
- Para valores de $x$ à direita da raiz ($x > -\frac{b}{a}$), o gráfico está acima do eixo das abscissas. Consequentemente, a função assume valores estritamente positivos ($f(x) > 0$).
Este padrão é frequentemente memorizado pela regra mnemônica onde, à direita da raiz, a função tem o **M**esmo **A** sinal de $a$ ("MA"), e à esquerda tem o **C**ontrário **A** sinal de $a$ ("CA").

**Segundo caso: Função Decrescente ($a < 0$)**
Quando o coeficiente de $x$ é estritamente negativo, a reta possui inclinação descendente. Neste cenário, ocorre uma inversão em relação ao caso anterior:
- Para valores de $x$ à esquerda da raiz ($x < -\frac{b}{a}$), o gráfico está acima do eixo horizontal, logo, $f(x) > 0$.
- No ponto $x = -\frac{b}{a}$, a função é nula, logo, $f(x) = 0$.
- Para valores de $x$ à direita da raiz ($x > -\frac{b}{a}$), o gráfico está abaixo do eixo horizontal, logo, $f(x) < 0$.
A regra mnemônica "MA/CA" (Mesmo sinal de $a$ / Contrário sinal de $a$) permanece perfeitamente válida e universal para as funções lineares.

#### Estudo do Sinal da Função Polinomial do 2º Grau

A função polinomial do 2º grau é regida pela forma padrão $f(x) = ax^2 + bx + c$, com os parâmetros $a$, $b$, e $c$ sendo números reais e, imperativamente, $a \neq 0$. A curva que descreve essa função geometricamente é uma parábola, cuja concavidade aponta para cima se $a > 0$, ou para baixo se $a < 0$. O número de interseções reais da parábola com o eixo das abscissas depende integralmente do discriminante, designado pela letra grega delta e calculado pela expressão $\Delta = b^2 - 4ac$. A complexidade do estudo de sinal, portanto, desdobra-se em seis configurações distintas (três para $\Delta > 0, \Delta = 0, \Delta < 0$ combinadas com $a > 0, a < 0$).

**Caso I: Discriminante estritamente positivo ($\Delta > 0$)**
A equação quadrática associada, $ax^2 + bx + c = 0$, admite duas raízes reais e distintas, nomeadamente $x_1$ e $x_2$, assumindo sem perda de generalidade que $x_1 < x_2$.
- Subcaso I.A: Parábola com concavidade voltada para cima ($a > 0$). A função será negativa ($f(x) < 0$) no intervalo aberto situado entre as duas raízes, ou seja, para $x_1 < x < x_2$. Por outro lado, a função assumirá valores positivos ($f(x) > 0$) nos intervalos externos às raízes, para $x < x_1$ ou $x > x_2$.
- Subcaso I.B: Parábola com concavidade voltada para baixo ($a < 0$). Invertem-se os sinais. A função será positiva ($f(x) > 0$) no intervalo compreendido entre as raízes ($x_1 < x < x_2$) e assumirá valores estritamente negativos ($f(x) < 0$) na região exterior ($x < x_1$ ou $x > x_2$).
Em ambos os subcasos, podemos enunciar a regra geral: entre as raízes, o sinal da função é o **C**ontrário ao sinal de $a$; fora das raízes, o sinal da função é o **M**esmo sinal de $a$.

**Caso II: Discriminante nulo ($\Delta = 0$)**
A equação quadrática admite uma única raiz real, com multiplicidade algébrica dois, denominada raiz dupla $x_1 = x_2 = -\frac{b}{2a}$. Geometricamente, a parábola tangencia o eixo das abscissas em um único ponto, sem cruzá-lo para o quadrante oposto.
- Subcaso II.A: Parábola com concavidade para cima ($a > 0$). A função será estritamente positiva para todo $x$ real que seja diferente da raiz ($f(x) > 0$ se $x \neq x_1$). No ponto da raiz, a função é zero. Não existem valores de $x$ para os quais a função assuma valor negativo.
- Subcaso II.B: Parábola com concavidade para baixo ($a < 0$). A função será estritamente negativa para todo e qualquer $x \in \mathbb{R}$ distinto da raiz ($f(x) < 0$ se $x \neq x_1$). No ponto da raiz, a função é nula. Jamais a função será positiva.
Concluindo: quando $\Delta = 0$, a função nunca assume o sinal contrário ao do coeficiente $a$. O sinal dominante preserva-se inalterado em todo o domínio, com exceção do instante em que a função se anula na raiz.

**Caso III: Discriminante estritamente negativo ($\Delta < 0$)**
A equação não possui raízes no conjunto dos números reais. O gráfico da parábola encontra-se, por conseguinte, completamente desvinculado do eixo das abscissas; ele não toca e não cruza o eixo em nenhum momento, permanecendo integralmente na região superior ou inferior do plano.
- Subcaso III.A: Parábola voltada para cima ($a > 0$). Como não há raízes, a parábola flutua inteiramente acima do eixo horizontal. Portanto, $f(x) > 0$ para todo $x \in \mathbb{R}$. A função nunca será negativa, e nunca será nula.
- Subcaso III.B: Parábola voltada para baixo ($a < 0$). A parábola está totalmente submersa abaixo do eixo $x$. Assim, a expressão $ax^2 + bx + c$ será perpetuamente negativa, resultando em $f(x) < 0$ para todo $x$ pertencente aos reais. A função jamais será positiva e jamais tocará o zero.
Em síntese, para $\Delta < 0$, a função adquire rigorosamente e exclusivamente o mesmo sinal exibido pelo coeficiente principal $a$, para todo e qualquer número real $x$.

### O Método do Quadro de Sinais (Varal de Sinais)

A compilação e a articulação harmoniosa de todos os estudos parciais de sinal em uma estrutura lógica e visualmente coesa formam o método de resolução definitivo: o quadro de sinais. Trata-se de uma matriz esquemática onde a interseção das informações produz um delineamento claro do sinal da expressão composta (produto ou quociente). O procedimento formal engloba sequencialmente as seguintes diretrizes operacionais:

1. **Decomposição Algébrica**: Identificamos todas as funções constituintes do produto ou do quociente, desmembrando a inequação composta em suas parcelas fundamentais. É imperativo nomear, de preferência, cada função componente, como $f(x)$, $g(x)$, $h(x)$, para garantir rigor e organização estrutural.
2. **Determinação das Raízes**: Solucionamos a equação $y = 0$ para cada função componente individualmente, com a finalidade de mapear rigorosamente todas as raízes, marcando os pontos exatos onde o sinal de cada parcela pode sofrer uma inversão em sua polaridade ao longo da reta horizontal.
3. **Estudo Fragmentado do Sinal**: Analisamos, separadamente e sem considerações conjuntas no primeiro momento, a distribuição de sinais positivos e negativos para cada função componente, evocando os métodos específicos descritos para funções lineares e quadráticas.
4. **Construção Gráfica do Varal**: Traçamos retas horizontais superpostas. Empregamos uma reta horizontal distinta para representar a variação de sinal de cada função individual. Posicionamos as raízes previamente determinadas sobre cada reta, operando com total respeito à ordenação crescente (do menor para o maior, da esquerda para a direita). Garantimos o alinhamento vertical rigoroso e impecável para os mesmos valores nas diversas retas, para evitar erros de interseção espacial.
5. **Aplicação Visual da Regra dos Sinais**: Introduzimos uma reta derradeira, disposta na base do esquema, destinada ao resultado final do produto ou do quociente. Em seguida, dividimos o plano em seções verticais, balizadas pelas raízes listadas. Dentro de cada coluna ou faixa vertical gerada, multiplicamos os sinais apurados (mais com mais, menos com mais, etc.) seguindo os preceitos aritméticos inquestionáveis que regem as operações em $\mathbb{R}$.
6. **Avaliação Crítica das Extremidades (Bolas)**: Deliberamos, fundamentados exclusivamente no tipo de desigualdade original (maior que, menor que, maior ou igual a, menor ou igual a) e nas restrições axiomáticas de domínio, se as raízes apuradas farão parte ou não do conjunto solução.
   - Em inequações envolvendo "$\leq$" ou "$\geq$", as raízes originárias das funções dispostas no numerador são incluídas na solução (grafadas como bolinha fechada).
   - As raízes provenientes de funções localizadas no denominador representam indefinições matemáticas intransponíveis. Logo, tais raízes serão, sem qualquer hesitação ou exceção, excluídas do escopo das soluções (marcadas como bolinha aberta), sob a pena de incidir em um erro crasso e incontornável de divisão por zero.
   - Nas inequações cujos símbolos denotem exclusividade estrita ("$<$" ou "$>$"), todas e quaisquer raízes, indistintamente, sejam elas do numerador ou do denominador, assumem a forma de bolinha aberta, estando categoricamente vetadas de integrar o conjunto final.
7. **Extração e Notação do Conjunto Solução**: Finalmente, consultamos a reta final do varal, onde consolidamos o sinal resultante. Selecionamos os intervalos que atendem peremptoriamente à proposição original (áreas onde incidem sinais de "mais" para os casos em que a inequação demande valores maiores que zero, e áreas detentoras de sinais "menos" quando o problema exigir valores estritamente ou menores ou iguais a zero). Transcrevemos a resposta matematicamente com notação de conjuntos ou através de nomenclatura de intervalos reais com colchetes e parênteses.

Este arcabouço lógico dispõe de escalabilidade ímpar, permitindo que lidemos com produtos envolvendo um número ilimitado de fatores e quocientes estruturalmente monstruosos. Desde que sigamos os preceitos ordenados do varal, cada complexidade superior se converte meramente na inserção de novas retas constituintes no esquema de avaliação. A profundidade da teoria das inequações produto e quociente serve de ponte entre a aritmética básica e a antecipação qualitativa do comportamento gráfico das funções racionais que o aluno estudará nas abordagens introdutórias ao cálculo infinitesimal (estudo do comportamento assintótico e transições em pontos de singularidade e interseção).

## Exemplos (Na Prática)

O domínio pleno e imaculado desta temática exige a verificação dos paradigmas abstratos por meio da análise pormenorizada de cenários operacionais. A seguir, dissecaremos resoluções, expondo sem ocultações todas as facetas do raciocínio analítico estrutural, do primeiro ao último passo lógico.

### Exemplo Teórico 1: Análise de uma Inequação Produto com Fatores Lineares

Objetivo: Determinar o conjunto solução $S \subset \mathbb{R}$ que satisfaz rigorosamente à proposição matemática expressa pela inequação:
$$(2x - 6) \cdot (-x + 5) \geq 0$$

**Passo 1: Identificação e Isolamento Estrutural das Componentes**
Nossa expressão repousa na interação de duas funções, ambas polinomiais do primeiro grau, configurando uma clássica inequação produto. Definimos com precisão e clareza os nossos entes primários:
Função componente A: $f(x) = 2x - 6$
Função componente B: $g(x) = -x + 5$

**Passo 2: Investigação Analítica das Raízes (Zeros das Funções)**
Buscamos os valores singulares de $x$ nos quais as funções interceptam o eixo das abscissas.
Para $f(x) = 2x - 6$:
$2x - 6 = 0$
$2x = 6$
$x = 3$. Portanto, a raiz elementar da primeira função localiza-se em $x = 3$.

Para $g(x) = -x + 5$:
$-x + 5 = 0$
$-x = -5$
$x = 5$. Destarte, a raiz fundacional da segunda função encontra-se estacionada em $x = 5$.

**Passo 3: Mapeamento Individual e Independente dos Sinais**
Procederemos com a inferência lógica do comportamento do sinal de cada ente algébrico pautando-nos exclusivamente pelo coeficiente que acompanha a incógnita.
Análise detalhada de $f(x) = 2x - 6$:
O coeficiente que caracteriza a inclinação da reta, $a$, equivale a $2$. Como $2$ é um algarismo estritamente positivo ($2 > 0$), ratificamos inequivocamente que nos deparamos com uma função afim de característica **crescente**. Ao percorrermos a reta horizontal, a função desponta negativa das profundezas à esquerda de $x=3$, passa por sua raiz transmutando-se, e emerge positivamente à direita. 
Sintetizando:
- $f(x) < 0$ para $x < 3$ (comportamento CA: Contrário ao sinal de $a$, portanto negativo).
- $f(x) > 0$ para $x > 3$ (comportamento MA: Mesmo sinal de $a$, logo positivo).

Análise minuciosa de $g(x) = -x + 5$:
Aqui, o parâmetro diretivo da taxa de variação linear, $a$, é atrelado a $-1$. A constatação de que $-1 < 0$ solidifica a natureza intrinsecamente **decrescente** da reta correspondente a esta função. Em termos do estudo posicional, a função transita de uma região onde sustenta valores positivos, atravessa o ponto de corte transversal $x = 5$, sucumbindo subsequentemente para o campo dos numerais negativos.
Esquematizando:
- $g(x) > 0$ para $x < 5$ (comportamento CA: Sinal divergente de $a$, portanto positivo).
- $g(x) < 0$ para $x > 5$ (comportamento MA: Sinal convergente com $a$, logo negativo).

**Passo 4: Estruturação Visual do Varal de Sinais e Delimitação das Bolinhas**
Invocamos a representação esquemática do quadro de sinais. Organizando as raízes obtidas em ordem estritamente ascendente ao longo dos eixos referenciais, colocamos primeiro o marco $3$, sucedido pelo marco $5$. 
Avaliação da natureza geométrica das bolinhas: A inequação primária, no limiar da formulação, demandava um produto "maior ou igual a zero" ($\geq$). A contemplação explícita do vetor de igualdade permite que as raízes integrem o escopo aceitável de respostas. Desta forma, marcaremos incondicionalmente todos os vértices de zero ($x = 3$ e $x = 5$) utilizando grafia de preenchimento pleno, vulgarmente conhecida como **bolinha fechada**.

Operacionalizamos as três faixas cruciais resultantes (os intervalos em $x$): a região subalterna a 3, a vizinhança intermédia confinada entre 3 e 5, e a planície infinita posterior a 5.

- Para o subdomínio onde $x < 3$: A primeira parcela do produto, $f(x)$, revela-se submersa, com carga negativa ($-$). A segunda parcela, $g(x)$, flutua gloriosamente portando sinal positivo ($+$). Efetuando a amálgama multiplicativa, ($-$) vezes ($+$) precipita invariavelmente em um agregado negativo ($-$).
- Para o subdomínio demarcado entre $3 < x < 5$: Analisando detidamente esta franja populacional de valores para $x$, constatamos que a função primeva $f(x)$ já emergiu e ostenta carga positiva ($+$). A função secundária $g(x)$, em sua jornada decrescente, ainda milita nos territórios positivos, exibindo igualmente sinal mais ($+$). O axioma operatório consagra que a multiplicação de entes de polaridade convergente e positiva deságua em um resultado inabalavelmente positivo: ($+$) multiplicado por ($+$) é idêntico a ($+$).
- Para o subdomínio posicionado em $x > 5$: Ultrapassada a raiz derradeira, a função $f(x)$ prossegue em sua trajetória positiva com sinal ($+$). Contudo, a função $g(x)$ completou sua transição descensional para a obscuridade, assumindo postura negativa ($-$). A colisão operatória impõe: ($+$) vezes ($-$) converte-se inapelavelmente em resultado adverso, o sinal ($-$).

**Passo 5: Conclusão Lógica e Extração Final**
O escopo analítico demandava que apontássemos os redutos onde a confluência das funções propicia um resultado maior ou igual a zero. Nosso varal atesta irrefutavelmente que a região abençoada pela positividade (aquela assinalada com o emblema mais) repousa confortavelmente no hiato interposto entre os marcos de $3$ e $5$. Considerando a presença das bolinhas inteiramente preenchidas, delineamos que o intervalo comporta os extremos e todo o percurso contínuo encastelado entre ambos.
Logo, o formalismo matemático exige que o Conjunto Solução seja sacramentado como:
$S = \{ x \in \mathbb{R} \mid 3 \leq x \leq 5 \}$
Alternativamente, em notação axiomática de intervalos: $S = [3, 5]$.

### Exemplo Teórico 2: Raciocínio Intrincado sobre Inequação Quociente envolvendo Quadráticas

Desafio Proposto: Encontrar e demonstrar rigorosamente a totalidade das resoluções possíveis para a formulação que se segue:
$$\frac{x^2 - 4x + 3}{-2x + 8} < 0$$

**Fase Estrutural Inicial: Desmembramento Axiomático**
Neste arranjo formal, lidamos com uma expressão racional de disparidade de graus. O numerador constitui uma parábola (função quadrática) enquanto o denominador subjaz à retilinearidade de uma função afim. O símbolo central dita uma restrição de estrita negatividade ($<$), rechaçando peremptoriamente qualquer pretensão de valores nulos no resultado integral.
As entidades sob holofotes:
Denominaremos o numerador como a majestosa função $h(x) = x^2 - 4x + 3$.
Subsequentemente, batizaremos o denominador de $p(x) = -2x + 8$.

**Fase Operacional 1: O Imperativo da Condição de Existência**
Antes que nos aventuremos nos cálculos corriqueiros, um mandamento absoluto da álgebra grita por deferência: o alicerce divisório não pode e não deve sucumbir ao nada. A premissa magna de inequações com divisões obriga que impetremos $p(x) \neq 0$. Por conseguinte:
$-2x + 8 \neq 0$
$8 \neq 2x \rightarrow x \neq 4$
Cravamos a estaca do axioma: o numeral $4$ está excomungado liminarmente do panteão de respostas elegíveis, fato inegociável em qualquer universo contíguo. Ele será chumbado no gráfico ostentando eternamente uma **bolinha vazada**.

**Fase Operacional 2: Exumação das Raízes Individuais**
Estudando a parábola disposta no plano superior, $h(x) = x^2 - 4x + 3$:
Busca incansável pelos ceros da função. Acionando a artilharia da fórmula de Bhaskara ou inferindo por intermédio das relações de soma e produto das raízes de Girard.
Determinante Delta ($\Delta$) = $b^2 - 4ac$ = $(-4)^2 - 4 \cdot 1 \cdot 3 = 16 - 12 = 4$.
A observação de $\Delta > 0$ denuncia a coabitação de duas raízes de real e distinta natureza.
Extrapolando raízes: $x = \frac{-b \pm \sqrt{\Delta}}{2a} = \frac{-(-4) \pm \sqrt{4}}{2 \cdot 1} = \frac{4 \pm 2}{2}$.
A vertente somatória: $x_1 = \frac{4 + 2}{2} = \frac{6}{2} = 3$.
A vertente subtrativa: $x_2 = \frac{4 - 2}{2} = \frac{2}{2} = 1$.
Portanto, a função supraterrestre possui intersecções nos valores $1$ e $3$.

Análise perfunctória da reta alocada no denominador, $p(x) = -2x + 8$:
Encontrar a raiz (já antevista na restrição prévia) decorre da resolução inócua de $-2x + 8 = 0$, que projeta impreterivelmente à culminância de $x = 4$.

**Fase Operacional 3: Sondagem Vetorial dos Respectivos Sinais**
Delineando o comportamento de $h(x) = x^2 - 4x + 3$:
A concavidade parabólica aponta descaradamente aos céus, fruto imutável do valor primário afixado no termo $x^2$, isto é, o parâmetro $a$ equaciona a $1$, sendo manifestamente positivo. Com embasamento nas regras pretéritas sobre funções dispostas com intercepções emparelhadas, declaramos que em sua vastidão interior (entre $1$ e $3$) habita a negatividade ($h(x) < 0$), ostentando comportamento reverso à positividade inerente do parâmetro diretor. Fora destes grilhões, nos vales que se estendem aquém de $1$ ($x < 1$) e no platô que se descortina após o $3$ ($x > 3$), vigora a exuberante dominância positiva, alinhando-se aos ditames de $a$ para perpetrar $h(x) > 0$.

Estudando detidamente $p(x) = -2x + 8$:
Sua faceta é pautada por decréscimos sistemáticos em função da inclinação negativa inerente ($-2$). Dessa configuração extraímos que nos limiares anteriores à barreira limítrofe do $4$ (ou seja, para $x < 4$), as altíssimas cotas traduzem-se em positividade incontestável ($p(x) > 0$). Adentrando o continente à direita (para as hordas que assumem valores $x > 4$), a linha mergulha profundamente aos abismos gelados propiciando total negatividade ($p(x) < 0$).

**Fase Operacional 4: Convergência Total e Decifração do Grande Varal**
A arena horizontal recebe todos os combatentes elencados cronologicamente: as ordenadas $1$, $3$ e $4$. 
Natureza representativa geométrica dos pontos críticos (Bolinhas): O apelo central clama por resultados "estritamente diminutos em comparação a zero" ($<$). Não há espaço para conivências com o nulo. Todas as raízes mapeadas, quer oriundas dos altos picos de $h(x)$, quer pertencentes à fundação decrescente de $p(x)$, deverão, de forma draconiana, receber o selo de exclusão universal: serão registradas imperiosamente através do grafismo de **bolinha inteiramente desprovida de preenchimento (bolinha aberta)**.

Esquadrinhando os múltiplos intervalos compartimentados pela linha temporal:
- Setor inaugural: Região de $x < 1$. Numerador exalta positividade esplendorosa ($+$). O Denominador compartilha do sentimento e resplandece seu otimismo em ($+$). Na encruzilhada da divisão, valores análogos engajam e perpetuam o positivo final, culminando num vigoroso resultado ($+$).
- Zona de transição secundária: Interstício acomodado estritamente em $1 < x < 3$. O viés do Numerador afunda, mergulhando no lodo negativo ($-$). Contudo, o Denominador perene continua a irradiar altivez sob bandeira positiva ($+$). A contenda entre antagonismos ($-$) rateado por ($+$) consagra o perecimento absoluto rumo ao abismo do negativo. Retrato consolidado: ($-$).
- Estância penúltima: Fenda compreendida exatamente em $3 < x < 4$. A quadrática, renascida das próprias cinzas, ascende novamente ao terreno elevado, portando com ela o estandarte positivo ($+$). O afim persistente e inflexível sob $x=4$, prossegue na positividade do outro polo, emanando ($+$). Um congraçamento auspicioso emerge: ($+$) fragmentado sob ($+$) consolida, com vigor inequívoco, mais um epítome da positividade. Resultado setorial: ($+$).
- Trilha Derradeira ao infinito: Subdomínio infindável atrelado ao $x > 4$. A cúpula prossegue na abundância positiva indissociável das asas de sua parábola dilatada ($+$). Em flagrante contraste trágico, o substrato divisivo cruza sua raiz elementar e desponta inextrincavelmente aos domínios sinistros amarrados pelo sinal ($-$). A desarmonia da fratura entre ($+$) e ($-$) impinge fatalmente que o saldo resolutivo mergulhe em profuso decaimento negativo. Resumo analítico deste flanco: ($-$).

**Fase Operacional 5: O Verbo Matemático e o Epílogo Resignado**
Recordemos ao crivo exaustivo que o problema instava os bravos estudiosos a garimparem exclusivamente os trechos nos quais a conglomeração racional perfazia uma métrica estritamente inferior ao referencial zero ($<$). Ao fixarmos detidamente a visão sobre a fita síntese originária do escrutínio varal, localizamos duas enclaves desvinculados que abrigam os almejados sinais de menos. O bolsão primordial aninha-se aprisionado entre o $1$ e o $3$. O vasto oceano subsequente desponta ilimitadamente após a obliteração perpetrada na raiz $4$.
Por conseguinte, coroamos este calvário exegético estipulando formalmente o conjunto resolutivo que encapsula a integridade dos valores válidos:
$S = \{ x \in \mathbb{R} \mid 1 < x < 3 \text{ ou } x > 4 \}$
Transportando aos domínios da linguagem moderna de enclausuramentos estendidos:
$S = \,\, ]1, 3[\, \cup \,]4, +\infty[$ (sendo lícita também a formulação canônica com esquadros abaulados: $S = (1, 3) \cup (4, +\infty)$).

## Erros Comuns

| Padrão de Erro | Explicação | Raciocínio Corretivo |
|----------------|------------|----------------------|
| Cortar ou ignorar o denominador | Ocorre ao multiplicar ambos os lados pela expressão do denominador acreditando poder "cancelá-la", prática válida em equações pontuais, mas fatal em inequações pois o sinal do denominador é incerto e dita se o sinal da inequação deve inverter-se ou manter-se. | Jamais descarte o denominador de uma inequação. Submeta a expressão inteira à análise segmentada de sinais do varal e lembre-se irrevogavelmente de extrair a raiz do denominador da CE (Condição de Existência). |
| Multiplicação distributiva prévia em produtos | Disseminar fatores de um produto ($f(x) \cdot g(x)$) multiplicando cada termo gera polinômios de grau superior. Este procedimento é absolutamente contraproducente na prospecção dos sinais analíticos. | O varal de sinais foi desenvolvido precipuamente para agir sobre fatores já delineados de grau mínimo e elementar. Preserve a forma fatorada do produto para estudar cada porção analiticamente antes do choque de sinais. |
| Negligência na Bolinha do Denominador | Nas inequações marcadas com "maior ou igual" ou "menor ou igual", o ímpeto de preencher integralmente todas as raízes gera o abismo semântico de promover um $x$ que resulta num denominador zerado, causando uma indefinição existencial da fração. | Independentemente do indicativo da desigualdade, todas as raízes oriundas, exclusivamente, dos denominadores precisam exibir categoricamente o formato da bolinha vazada (aberta). O zero fracionário não existe. |
| Inversão das Regras MA e CA na Função Afim | Assumir o senso estático de que valores "à esquerda" das raízes de $1º$ grau são eternamente negativos. Este dogma é sumariamente destituído perante funções em que $a < 0$, pois os intervalos de positividade encontram-se à esquerda nesse recorte. | O mantra perene é a avaliação do coeficiente $a$. Para $x > raiz$, vigora o Mesmo Sinal (MA); enquanto para $x < raiz$, a ordem evoca o Contrário Sinal (CA). Essa é a garantia inconteste perante funções decrescentes. |

## Conexões Interdisciplinares

A sofisticação intrincada envolvendo a verificação meticulosa do comportamento e natureza de inequações fracionárias e compostas revela sua aplicabilidade não limitando-se às redomas do rigor numérico. No compêndio magistral da Física Teórica Clássica, notadamente nos preceitos de cinemática e hidrodinâmica, lidamos amplamente com inequações de quociente no momento de delimitar domínios lógicos que viabilizem a estabilidade operacional de pressões, caudais de fluxo ou posições passíveis de verificação empírica, nas quais frações representativas de modelos sistêmicos não podem atingir zonas nulas no divisor ou gerar instabilidades destrutivas e cavitações iminentes (variáveis negativas em contextos inviáveis materialmente). 

Paralelamente, observamos sua intrusão analítica no fulcro da Química Cinética Avançada, onde os vetores representativos da velocidade temporal das transições reativas são balizados por coeficientes de atividade molecular modelados sistematicamente por taxas fracionárias relativas, de onde as concentrações interativas dos reagentes e produtos são invariavelmente mapeadas num domínio onde o modelo matemático que avalia se a velocidade transcenderá patamares nulos para a ocorrência plausível de eventos estequiométricos demanda equações de balanço representadas exaustivamente através da formulação racional de desigualdades (inequações).

Por fim, o espetro epistemológico ramifica para as vastidões da Economia Quantitativa. Onde equacionam-se modelos complexos da predição predatorial microeconômica das firmas e indústrias mediante cálculos limiares que ditam funções contábeis de custo e faturamento marginal. Funções marginais relativas do dispêndio sobre volumes são expostas como razões polinomiais que descrevem limiares de produção limpos da estagnação, indicando explicitamente às corporações o vetor resolutivo da viabilidade ao operar com inequações que mapeiam o retorno real maior a zero, fugindo assim dos buracos negros dimensionais (raízes defasadas) nos orçamentos estipulados e controlados na escala dos milhões de reais na contabilidade oficial do estado e das corporações multinacionais.

## Resumo para Revisão

- Inequações Produto e Quociente são compostas pela interligação multiplicativa ou racional de distintas funções algorítmicas autônomas.
- É peremptoriamente repudiada a distribuição ou anulação de denominadores, devendo o foco permanecer na pureza e preservação rigorosa da decomposição fatorada da expressão total no plano linear.
- Estudo metódico de referências polares das Funções Lineares (1º Grau): Raiz em $x = -b/a$; aplicação da conduta "MA/CA" espelhada diretamente na característica ascendente (positiva) ou descensional (negativa) comandada pelo coeficiente angular, $a$.
- Estudo sistemático analítico de Funções Parabólicas (2º Grau): Mapeamento através da inspeção das intersecções proporcionadas através da avaliação do Delta ($\Delta$) da equação. Para duas raízes, adota-se o esquema perene "Mesmo-Contrário-Mesmo" relativamente ao sinal formador do coeficiente dominante $a$, perpassando, para isso, internamente e externamente aos balizamentos destas fundações numéricas.
- Construção lógica absoluta do Varal de Sinais (Quadro): Alinhamento estratificado perfeitamente vertical de todos os comportamentos polares de cada função para a determinação final e inequívoca do choque algorítmico, guiando a leitura final do segmento almejado pela inequação principal.
- Análise semântica da Condição de Existência (CE): Obrigatoriedade premente de assunção de exclusão restrita por bolinha aberta de todas as raízes provenientes da parcela localizacional no denominador das formulações quocientes.

---
## Referências

- BRASIL. Ministério da Educação. Base Nacional Comum Curricular. Brasília: MEC, 2018.
- IEZZI, Gelson; MURAKAMI, Carlos. Fundamentos de Matemática Elementar, Volume 1: Conjuntos, Funções. 9. ed. São Paulo: Atual, 2013.
- DANTE, Luiz Roberto. Matemática: Contexto & Aplicações, Volume Único. 3. ed. São Paulo: Ática, 2016.
- PAIVA, Manoel. Matemática - Paiva, Volume 1. 2. ed. São Paulo: Moderna, 2015.
- LIMA, Elon Lages; CARVALHO, Paulo Cezar Pinto; WAGNER, Eduardo; MORGADO, Augusto César. A Matemática do Ensino Médio, Volume 1. 6. ed. Rio de Janeiro: SBM, 2006.

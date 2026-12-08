---
série: "Ensino Médio (Volume Único)"
disciplina: "Matemática"
unidade_temática: "Álgebra e Funções"
objeto_de_conhecimento: "O conceito de módulo e Função Modular"
habilidades: "EM13MAT301"
pré-requisitos: "Funções Polinomiais do 1º Grau, Geometria Analítica Básica"
nível_dificuldade: "Intermediário"
tempo_estimado_de_leitura: "35 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Módulo", "Valor Absoluto", "Função Modular", "Distância", "Desigualdade Triangular"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC); Fundamentos de Matemática Elementar (Iezzi)"
---
# O conceito de módulo e Função Modular

## Conceitos

O conceito de módulo, também conhecido como valor absoluto, é uma das noções mais elementares e, ao mesmo tempo, mais poderosas da matemática. Sua essência reside na quantificação de magnitude, ou seja, no "tamanho" de um número, desconsiderando completamente o seu sinal ou direção. A compreensão rigorosa do módulo é indispensável para o estudo de funções, limites, continuidade, equações diferenciais e aplicações em física e engenharia, onde o conceito de magnitude e distância é onipresente.

### 1. Definição Formal de Módulo (Valor Absoluto)

Dado um número real $x$, o módulo de $x$, denotado por $|x|$, é definido pela seguinte função definida por partes:

- $|x| = x$, se $x \ge 0$
- $|x| = -x$, se $x < 0$

Esta definição pode parecer contra-intuitiva à primeira vista, especialmente a parte que estabelece $|x| = -x$ para valores negativos. Contudo, é fundamental compreender que, se $x$ é um número negativo (por exemplo, $x = -5$), então $-x$ representa o oposto de um número negativo, que resultará em um valor positivo ($-(-5) = 5$). Assim, o módulo de qualquer número real é sempre uma quantidade não negativa (maior ou igual a zero). 

Outra forma equivalente e muito útil de definir o módulo de um número real $x$ é através da raiz quadrada do seu quadrado:
$|x| = \sqrt{x^2}$

Muitos estudantes cometem o erro de assumir que $\sqrt{x^2} = x$. Esta igualdade só é verdadeira se $x \ge 0$. Para um $x$ qualquer pertencente aos reais, a simplificação rigorosa exige o uso do módulo.

### 2. Interpretação Geométrica do Módulo

Geometricamente, na reta real (eixo unidimensional), o módulo de um número $x$ representa a distância euclidiana exata entre o ponto de coordenada $x$ e a origem (ponto $0$). Como distâncias não podem ser negativas, o módulo é estritamente não negativo.

Mais amplamente, a distância entre dois pontos quaisquer $a$ e $b$ na reta real é dada pelo módulo de sua diferença:
$d(a, b) = |a - b| = |b - a|$

Se tivermos a expressão $|x - 3|$, estamos descrevendo geometricamente a distância entre um ponto genérico $x$ e o ponto $3$. Assim, a equação $|x - 3| = 5$ busca encontrar todos os pontos $x$ cuja distância ao ponto $3$ seja exatamente igual a $5$ unidades. É evidente que existem dois pontos que satisfazem essa condição: $3 + 5 = 8$ e $3 - 5 = -2$.

### 3. Propriedades Algébricas do Módulo

O módulo possui diversas propriedades estruturais que permitem a manipulação de equações e inequações complexas. Para quaisquer números reais $x$ e $y$, e para qualquer número real positivo $a$, as seguintes propriedades são sempre válidas:

1. **Não-negatividade:** $|x| \ge 0$. O valor absoluto nunca é estritamente negativo.
2. **Nulidade:** $|x| = 0$ se e somente se $x = 0$.
3. **Simetria:** $|x| = |-x|$.
4. **Produto:** $|x \cdot y| = |x| \cdot |y|$. O módulo do produto é o produto dos módulos.
5. **Quociente:** $|x / y| = |x| / |y|$, desde que $y \neq 0$.
6. **Potência:** $|x^n| = |x|^n = x^n$ (se $n$ for um número par).
7. **Desigualdade Triangular:** $|x + y| \le |x| + |y|$. Esta é uma das propriedades mais cruciais em toda a análise matemática. Ela afirma que a distância direta de um ponto a outro nunca é maior que a soma das distâncias de percursos indiretos.
8. **Diferença:** $||x| - |y|| \le |x - y|$. Uma variação da desigualdade triangular, muito útil para demonstrações de continuidade.

### 4. A Função Modular

A função modular é uma função real $f: \mathbb{R} \rightarrow \mathbb{R}$ definida pela lei de formação $f(x) = |x|$. 
O domínio da função modular é o conjunto dos números reais ($\mathbb{R}$), pois é possível calcular o módulo de qualquer número. No entanto, o contradomínio e a imagem são restritos ao conjunto dos números reais não negativos ($\mathbb{R}_+$), visto que a função nunca retorna valores negativos.

O gráfico de $f(x) = |x|$ é amplamente reconhecido por sua forma de "V". Ele é construído através da união das bissetrizes de dois quadrantes:
- Para $x \ge 0$, $f(x) = x$, o que corresponde à reta bissetriz do primeiro quadrante.
- Para $x < 0$, $f(x) = -x$, o que corresponde à reta bissetriz do segundo quadrante.

O vértice desse "V" ocorre na origem $(0, 0)$. A função é contínua em toda a reta real, mas possui um "bico" na origem, o que significa que não é derivável (ou diferenciável) no ponto $x = 0$.

### 5. Transformações do Gráfico da Função Modular

O comportamento da função modular composta com translações e reflexões pode ser analisado geometricamente:

- **Translação Vertical:** $f(x) = |x| + k$. Desloca o gráfico de $|x|$ para cima se $k > 0$ e para baixo se $k < 0$. Note que se houver deslocamento para baixo, o vértice ficará abaixo do eixo $x$, o que significa que a função interceptará o eixo $x$ em dois pontos, chamados de raízes da função.
- **Translação Horizontal:** $f(x) = |x - h|$. Desloca o gráfico horizontalmente. Se tivermos $|x - 3|$, o vértice, que originalmente estava em $x=0$, passa para $x=3$. O deslocamento é para a direita quando subtraímos uma constante positiva, e para a esquerda quando somamos ($|x + h|$).
- **Dilatação e Contração:** $f(x) = a|x|$. Se $a > 1$, o "V" se estreita, aproximando-se do eixo $y$ (dilatação vertical). Se $0 < a < 1$, o "V" se alarga (contração vertical).
- **Reflexão:** $f(x) = -|x|$. O sinal negativo exterior reflete o gráfico inteiro em relação ao eixo $x$, resultando em um "V" invertido, como uma tenda. O vértice será um ponto de máximo global, e a imagem da função passará a ser $(-\infty, 0]$.

### 6. Reflexão Geométrica de Funções Quaisquer

Um dos usos mais interessantes do módulo em funções é a transformação $f(x) \rightarrow |f(x)|$. Quando aplicamos o módulo a toda uma função, estamos geometricamente garantindo que nenhuma parte do gráfico permaneça abaixo do eixo $x$. 
O processo de construção do gráfico de $y = |f(x)|$ consiste em manter intacta toda a porção do gráfico de $f(x)$ que já está acima (ou sobre) o eixo das abscissas e refletir especularmente para cima toda a porção que está abaixo do eixo das abscissas. O eixo $x$ funciona como um espelho para a parte negativa.

Se, por outro lado, tivermos a transformação $f(x) \rightarrow f(|x|)$, o efeito é completamente diferente. Neste caso, o módulo é aplicado apenas à variável independente antes da função agir. O gráfico resultante mantém a parte original onde $x \ge 0$ e reflete essa mesma parte para o lado esquerdo do eixo $y$, substituindo o que havia lá. O resultado é sempre um gráfico simétrico em relação ao eixo das ordenadas (uma função par).

### 7. Equações Modulares

Equações modulares são aquelas em que a incógnita se encontra no interior de um ou mais módulos. A resolução dessas equações depende diretamente da definição fundamental do valor absoluto.

O caso mais fundamental é $|x| = a$:
- Se $a < 0$: A equação não possui solução real (conjunto solução é vazio), pois o módulo nunca resulta em um valor negativo.
- Se $a = 0$: A única solução é $x = 0$.
- Se $a > 0$: A equação se ramifica em duas possibilidades, gerando duas soluções: $x = a$ ou $x = -a$.

Ao expandirmos para equações da forma $|f(x)| = k$, se $k > 0$, resolvemos a união de dois casos:
1. $f(x) = k$
2. $f(x) = -k$

Quando lidamos com igualdade entre dois módulos, como $|f(x)| = |g(x)|$, o princípio se mantém. Dois números reais têm o mesmo módulo se forem iguais ou se forem opostos. Portanto, resolvemos:
$f(x) = g(x)$ ou $f(x) = -g(x)$.
Não é necessário estipular condições de existência adicionais se ambos os lados são módulos.

Uma situação mais complexa surge quando temos um módulo igualado a uma expressão algébrica, como $|f(x)| = g(x)$. Neste cenário, é obrigatório impor uma **condição de existência**: como o lado esquerdo é um módulo (não negativo), o lado direito também deve ser. Portanto, devemos impor $g(x) \ge 0$ ANTES de resolver. Se as soluções obtidas ao abrir o módulo ($f(x) = g(x)$ ou $f(x) = -g(x)$) não satisfizerem $g(x) \ge 0$, elas devem ser descartadas (são soluções espúrias).

### 8. Inequações Modulares

Inequações modulares seguem uma lógica interpretativa geométrica que facilita muito a resolução analítica.

**Caso 1: $|x| < a$ (com $a > 0$)**
Geometricamente, procuramos todos os pontos $x$ cuja distância até a origem seja menor que $a$. Esses pontos encontram-se estritamente entre $-a$ e $a$.
Portanto, a inequação se desdobra em: $-a < x < a$.
Esta é uma intersecção de condições (um "E" lógico): $x > -a$ E $x < a$. A solução é o intervalo $(-a, a)$.

**Caso 2: $|x| > a$ (com $a > 0$)**
Aqui, procuramos todos os pontos $x$ cuja distância até a origem seja maior que $a$. Esses pontos encontram-se além de $a$ à direita, ou antes de $-a$ à esquerda.
Portanto, a inequação se desdobra em: $x < -a$ OU $x > a$.
A solução é a união dos intervalos $(-\infty, -a) \cup (a, +\infty)$.

Essas mesmas regras aplicam-se a expressões mais complexas, como $|f(x)| \le k$, que se transforma em $-k \le f(x) \le k$. Resolver isso equivale a encontrar a interseção das soluções de duas inequações simultâneas.

Para resolver inequações do tipo $|f(x)| > |g(x)|$, um método muito eficiente para contornar a análise exaustiva de sinais é elevar ambos os membros ao quadrado. Como os dois lados são não negativos, a ordem da desigualdade é preservada, e a operação de elevar ao quadrado cancela os módulos automaticamente ($|x|^2 = x^2$). Assim, o problema reduz-se a resolver $[f(x)]^2 > [g(x)]^2$.

## Exemplos (Na Prática)

A densidade teórica dos conceitos de módulo exige uma demonstração rigorosa e analítica por meio de exemplos diversificados. Nesta seção, aplicaremos os fundamentos para resolver problemas clássicos, demonstrando o raciocínio dedutivo etapa por etapa.

### Exemplo Prático 1: Equação Modular com Condição de Existência

**Enunciado:** Determine o conjunto solução real da equação modular $|2x - 3| = x + 1$.

**Resolução Analítica:**
Esta é uma equação do tipo $|f(x)| = g(x)$. Como o primeiro membro é um módulo, o segundo membro deve, obrigatoriamente, ser não negativo para que a igualdade seja possível no conjunto dos números reais.

**Passo 1: Estabelecer a Condição de Existência (C.E.)**
$x + 1 \ge 0 \Rightarrow x \ge -1$.
Qualquer solução encontrada posteriormente que não satisfaça $x \ge -1$ deverá ser rejeitada.

**Passo 2: Desdobrar a equação baseada na definição de módulo**
Pela definição de módulo, temos duas possibilidades que satisfazem a igualdade, contanto que a C.E. seja respeitada:

*Possibilidade A (O interior do módulo é igual ao termo da direita):*
$2x - 3 = x + 1$
Subtraindo $x$ de ambos os lados e somando $3$:
$2x - x = 1 + 3 \Rightarrow x = 4$.

*Possibilidade B (O interior do módulo é igual ao oposto do termo da direita):*
$2x - 3 = -(x + 1)$
$2x - 3 = -x - 1$
Somando $x$ de ambos os lados e somando $3$:
$3x = 2 \Rightarrow x = \frac{2}{3}$.

**Passo 3: Verificação com a Condição de Existência**
Analisando as raízes obtidas em confronto com a restrição $x \ge -1$:
- Para $x = 4$: $4 \ge -1$ (Verdadeiro). Portanto, $x = 4$ é raiz.
- Para $x = \frac{2}{3}$: $\frac{2}{3} \ge -1$ (Verdadeiro). Portanto, $x = \frac{2}{3}$ também é raiz.

**Conclusão:** O conjunto solução é $S = \{\frac{2}{3}, 4\}$.
Para ilustrar a relevância da Condição de Existência, imagine se a equação fosse $|2x - 3| = -x - 1$. A restrição seria $-x - 1 \ge 0 \Rightarrow x \le -1$. Se resolvêssemos sem a restrição, encontraríamos as mesmas "respostas" algébricas, mas nenhuma delas seria menor ou igual a $-1$, resultando em um conjunto solução vazio.

### Exemplo Prático 2: Inequação Modular Simultânea

**Enunciado:** Resolva a inequação modular no conjunto dos números reais: $|x^2 - 5x + 6| < 2$.

**Resolução Analítica:**
Esta é uma inequação do tipo $|f(x)| < k$. A propriedade geométrica nos dita que o argumento do módulo deve estar delimitado entre $-k$ e $k$.

**Passo 1: Traduzir o problema para um sistema de inequações**
$-2 < x^2 - 5x + 6 < 2$.
Esta desigualdade simultânea requer que duas condições sejam satisfeitas simultaneamente (interseção):
1) $x^2 - 5x + 6 > -2$ (I)
2) $x^2 - 5x + 6 < 2$ (II)

**Passo 2: Resolver a inequação (I)**
$x^2 - 5x + 6 > -2$
Somando $2$ de ambos os lados:
$x^2 - 5x + 8 > 0$
Esta é uma parábola de concavidade voltada para cima. Precisamos encontrar as raízes pela fórmula resolutiva de Bhaskara.
$\Delta = (-5)^2 - 4(1)(8) = 25 - 32 = -7$.
Como o discriminante ($\Delta$) é negativo, a equação quadrática não possui raízes reais. Como o coeficiente angular ($a=1$) é positivo, a parábola está inteiramente acima do eixo $x$.
Portanto, a inequação $x^2 - 5x + 8 > 0$ é verdadeira para **todo** número real $x$.
Solução Parcial 1 ($S_1$) = $\mathbb{R}$.

**Passo 3: Resolver a inequação (II)**
$x^2 - 5x + 6 < 2$
Subtraindo $2$ de ambos os lados:
$x^2 - 5x + 4 < 0$
Novamente, uma parábola côncava para cima. Vamos determinar as raízes da equação associada $x^2 - 5x + 4 = 0$.
A soma das raízes é $5$ e o produto é $4$. As raízes são $x_1 = 1$ e $x_2 = 4$.
A inequação pede os valores para os quais a parábola é estritamente menor que zero (abaixo do eixo $x$).
Isto ocorre no intervalo entre as raízes.
Solução Parcial 2 ($S_2$) = $\{x \in \mathbb{R} \mid 1 < x < 4\}$, ou, em notação de intervalo, $(1, 4)$.

**Passo 4: Interseção das soluções**
A solução final do sistema simultâneo é a interseção entre $S_1$ e $S_2$:
$S = S_1 \cap S_2 = \mathbb{R} \cap (1, 4) = (1, 4)$.

**Conclusão:** Os valores que satisfazem a inequação são todos os números estritamente maiores que $1$ e menores que $4$.

### Exemplo Prático 3: Gráfico da Função Modular Composta

**Enunciado:** Construa e analise detalhadamente o gráfico da função real $f(x) = |x - 2| - 3$. Determine domínio, imagem, raízes e os pontos onde a função intercepta o eixo das ordenadas.

**Resolução Analítica Geométrica:**

**Passo 1: Entender as transformações a partir da função base**
A função base é $y = |x|$, cujo gráfico é um "V" com vértice na origem $(0,0)$.
1. O termo $(x - 2)$ indica uma **translação horizontal** de $2$ unidades para a direita. O gráfico passa a ser $y_1 = |x - 2|$, com vértice agora em $(2, 0)$.
2. O termo $-3$ na extremidade indica uma **translação vertical** de $3$ unidades para baixo. O gráfico final, $f(x) = |x - 2| - 3$, assume seu novo vértice no ponto $(2, -3)$.

**Passo 2: Determinar o Domínio e a Imagem**
- **Domínio:** Como não existem restrições de divisão por zero nem raízes de índice par, o domínio é o conjunto de todos os reais: $D(f) = \mathbb{R}$.
- **Imagem:** A função base $|x|$ possui imagem $[0, +\infty)$. Como todo o gráfico desceu 3 unidades, o valor mínimo que a função atinge (ordenada do vértice) é $y = -3$. Portanto, o conjunto Imagem é $Im(f) = [-3, +\infty)$.

**Passo 3: Encontrar o intercepto y (onde cruza o eixo vertical)**
O gráfico corta o eixo das ordenadas quando $x = 0$.
Calculando $f(0)$:
$f(0) = |0 - 2| - 3 = |-2| - 3 = 2 - 3 = -1$.
O intercepto ocorre no ponto $(0, -1)$.

**Passo 4: Encontrar as raízes (interceptos do eixo x)**
Para encontrar as raízes, fazemos $f(x) = 0$.
$|x - 2| - 3 = 0$
$|x - 2| = 3$
Pela definição de módulo, o interior deve ser igual a $3$ ou $-3$:
1. $x - 2 = 3 \Rightarrow x = 5$
2. $x - 2 = -3 \Rightarrow x = -1$
Os pontos de interseção com o eixo horizontal são $(-1, 0)$ e $(5, 0)$.

A construção do gráfico se consolida marcando o vértice em $(2, -3)$, desenhando duas semirretas simétricas de coeficiente angular $+1$ e $-1$, passando obrigatoriamente pelos pontos encontrados $(-1,0)$, $(0, -1)$ e $(5, 0)$.

### Exemplo Prático 4: Aplicação em Tolerância de Engenharia

**Enunciado:** Em uma indústria metalúrgica, uma haste de aço deve ser fabricada com um comprimento ideal de $50$ cm. As normas de qualidade toleram um erro absoluto máximo de $0.2$ cm, para mais ou para menos, na etapa de usinagem. Modele matematicamente esta situação através de uma inequação modular e encontre a faixa de comprimentos aceitáveis para as hastes.

**Resolução Analítica Aplicada:**
O módulo é a ferramenta matemática perfeita para modelar conceitos de erro absoluto, desvio e margens de tolerância, pois estas métricas se importam com a magnitude da discrepância em relação ao valor nominal, e não com o sentido (se a peça ficou maior ou menor).

**Passo 1: Modelagem Matemática**
Seja $L$ o comprimento real da haste usinada (em centímetros).
O valor nominal (alvo) é $50$ cm.
A diferença entre o comprimento real e o alvo é $(L - 50)$. Esta diferença pode ser positiva ou negativa.
O erro absoluto é definido pelo módulo da diferença: $E = |L - 50|$.
A restrição de qualidade determina que este erro não pode ultrapassar a tolerância máxima, ou seja, deve ser inferior ou igual a $0.2$.
A inequação que modela a situação de conformidade da peça é:
$|L - 50| \le 0.2$.

**Passo 2: Resolução da Inequação**
Pela propriedade da inequação modular para $|x| \le a$, expandimos para uma desigualdade simultânea:
$-0.2 \le L - 50 \le 0.2$.

**Passo 3: Isolamento da Variável**
Somamos $50$ em todos os termos da inequação para isolar o $L$:
$-0.2 + 50 \le L \le 0.2 + 50$
$49.8 \le L \le 50.2$

**Conclusão:** O conjunto solução é o intervalo fechado $[49.8, 50.2]$. Em termos práticos de engenharia e controle de qualidade, qualquer haste que for produzida com um comprimento entre $49.8$ centímetros e $50.2$ centímetros será aprovada pela inspeção de qualidade, pois se enquadra na margem restrita de tolerância de erro absoluto definida pelo modelo modular.

## Erros Comuns

| Padrão de Erro | Explicação | Raciocínio Corretivo |
|----------------|------------|----------------------|
| **Simplificar $\sqrt{x^2}$ para $x$ sempre** | Muitos alunos supõem que a raiz cancela o quadrado diretamente, esquecendo-se do caso onde a base $x$ é negativa. Por exemplo, se assumirmos $\sqrt{(-3)^2} = -3$, criaremos um paradoxo onde uma raiz quadrada de índice par gera um número negativo. | A relação correta e universal é $\sqrt{x^2} = \|x\|$. O quadrado elimina o sinal da base, e a extração da raiz retorna o valor puramente positivo da magnitude, correspondendo exatamente à definição fundamental de módulo. |
| **Ignorar a Condição de Existência (C.E.)** | Ao resolver $|f(x)| = g(x)$, alguns equacionam $f(x) = g(x)$ e $f(x) = -g(x)$ cegamente, aceitando todas as raízes resultantes, mesmo aquelas que tornam $g(x)$ negativo. | Um módulo, por natureza, jamais resulta em um número negativo. Logo, se ele está igualado a uma expressão algébrica, esta expressão obrigatoriamente deve ser $\ge 0$. A C.E. deve ser verificada no final de cada processo resolutivo. |
| **Distribuir o módulo na soma** | Erro algébrico gravíssimo: achar que $\|a + b\| = \|a\| + \|b\|$. Isso é falso se $a$ e $b$ tiverem sinais opostos. Ex: $\|-3 + 5\| = \|2\| = 2$. Contudo, $\|-3\| + \|5\| = 3 + 5 = 8$. | O módulo de uma soma deve ser tratado por meio da Desigualdade Triangular: $\|a + b\| \le \|a\| + \|b\|$. A igualdade só será verdadeira se os números tiverem o mesmo sinal ou se pelo menos um deles for zero. |
| **Confundir a solução de $|x| > a$ e $|x| < a$** | Na inequação com "maior", o aluno forma a interseção $-a < x < a$. Na inequação com "menor", o aluno forma a união. Esta troca de paradigmas inverte o conjunto solução. | Utilize a interpretação de distância: $|x| < a$ significa "pontos próximos da origem", gerando um intervalo único interno: $(-a, a)$. $|x| > a$ significa "pontos distantes da origem", gerando intervalos separados nas pontas: $(-\infty, -a) \cup (a, +\infty)$. |

## Conexões Interdisciplinares

A flexibilidade analítica do conceito de módulo proporciona conexões com disciplinas de espectros exatos e tecnológicos variados.

Na **Física**, o módulo é o alicerce no estudo da cinemática vetorial e da dinâmica. A velocidade de uma partícula é um vetor que aponta uma direção e um sentido de deslocamento. O "módulo" deste vetor de velocidade é o que chamamos popularmente de "rapidez" escalar (o número que lemos no velocímetro de um carro). Igualmente, ao quantificar erros de medições de instrumentos experimentais, a Física Experimental utiliza exaustivamente as equações modulares para determinar a propagação de erros, o desvio padrão absoluto de uma amostra e a avaliação de precisão, não importando se a medição ficou levemente acima ou abaixo da média estipulada, apenas a distância para o centro real.

Na **Engenharia e Arquitetura**, o desenho de peças estruturais envolve especificações rigorosas chamadas de 'tolerância', assim como explorado nos exemplos práticos. As fábricas operam dentro de espectros de falha aceitável (folga) modelados unicamente pela distância modular entre a norma padronizada e o produto usinado. Se a estrutura apresentar um abalo fora da margem estipulada por $ |E_{real} - E_{ideal}| \le T$, a construção pode não ser segura ou a peça de maquinário engrenada pode travar o motor, levando a desgastes mecânicos catastróficos. 

Na **Ciência da Computação e Algoritmos**, a função 'absolute' (geralmente invocada como `abs()`) é uma sub-rotina indispensável. Em processamento de imagens e visão computacional, o contraste entre dois pixels vizinhos é frequentemente avaliado através do módulo da diferença de suas intensidades luminosas em escalas de cinza. Diferenças bruscas de gradiente modular sugerem aos algoritmos de Inteligência Artificial que as bordas daquele objeto ou figura se encontram ali, sendo uma métrica insubstituível em detecção de padrões, compressão de imagens (como JPEG) e aprendizado de máquina.

## Resumo para Revisão

- O módulo, ou valor absoluto, $|x|$, representa a magnitude escalar de um número, ignorando seu sinal, correspondendo geometricamente à distância do número $x$ até a origem ($0$) na reta real. É sempre uma quantidade não negativa.
- A equivalência algébrica $\sqrt{x^2} = |x|$ é mandatória. Extrapolar essa raiz como apenas $x$ sem garantias de positividade é um erro matemático crítico.
- O gráfico da função $f(x) = |x|$ tem formato de "V" contínuo, com vértice na origem, domínio $\mathbb{R}$ e contradomínio restrito a $[0, +\infty)$.
- Para resolver uma equação algébrica com módulo $|f(x)| = g(x)$, é necessário primeiro condicionar que o termo igualado seja não-negativo ($g(x) \ge 0$), sob o risco de admitir soluções que geram absurdos matemáticos, e posteriormente dividi-la em duas ramificações baseadas em sinal.
- As inequações obedecem a uma premissa espacial de limites: $|x| < a$ (com $a > 0$) significa estar compreendido na zona central $-a < x < a$ (Interseção Lógica). $|x| > a$ obriga que o conjunto de pontos se situe longe, ultrapassando os limites laterais, resultando em $x < -a$ ou $x > a$ (União de Conjuntos).

---
## Referências
- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**. Brasília: MEC, 2018.
- IEZZI, Gelson; MURAKAMI, Carlos. **Fundamentos de Matemática Elementar, 1: Conjuntos, Funções**. 9. ed. São Paulo: Atual, 2013.
- DANTE, Luiz Roberto. **Matemática: Contexto & Aplicações**. 2. ed. São Paulo: Ática, 2010.
- GUIDORIZZI, Hamilton Luiz. **Um Curso de Cálculo - Volume 1**. 5. ed. Rio de Janeiro: LTC, 2001.
- STEWART, James. **Cálculo - Volume 1**. 7. ed. São Paulo: Cengage Learning, 2013.

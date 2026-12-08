---
série: "Ensino Médio (Volume Único)"
disciplina: "Matemática"
unidade_temática: "Álgebra"
objeto_de_conhecimento: "Matrizes, Determinantes e Sistemas Lineares"
habilidades: "EM13MAT301, EM13MAT302"
pré-requisitos: "N/A"
nível_dificuldade: "Avançado"
tempo_estimado_de_leitura: "60 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Matrizes", "Determinantes", "Sistemas Lineares", "Matriz Inversa", "Regra de Cramer"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC); Fundamentos de Matemática Elementar; Álgebra Linear com Aplicações."
---

# Matrizes, Determinantes e Sistemas Lineares

## Conceitos

### 36.1 Matrizes

Uma matriz é uma tabela retangular de números dispostos em linhas e colunas. Matematicamente, uma matriz $A$ do tipo $m \times n$ (lê-se $m$ por $n$) é uma estrutura que possui $m$ linhas e $n$ colunas. Os elementos de uma matriz são representados por uma letra minúscula seguida de dois índices que indicam sua posição exata: $a_{ij}$, onde o índice $i$ representa a linha (variando de $1$ a $m$) e o índice $j$ representa a coluna (variando de $1$ a $n$).

A representação genérica de uma matriz $A_{m \times n}$ é dada por:

$A = \begin{pmatrix} a_{11} & a_{12} & \cdots & a_{1n} \\ a_{21} & a_{22} & \cdots & a_{2n} \\ \vdots & \vdots & \ddots & \vdots \\ a_{m1} & a_{m2} & \cdots & a_{mn} \end{pmatrix}$

Podemos definir formalmente o conjunto das matrizes $m \times n$ sobre os números reais como $M_{m \times n}(\mathbb{R})$.

Existem classificações fundamentais para matrizes baseadas em sua ordem e disposição dos elementos:
1. Matriz Linha: Possui uma única linha ($m = 1$). Exemplo: $A = \begin{pmatrix} a_{11} & a_{12} & \dots & a_{1n} \end{pmatrix}$.
2. Matriz Coluna: Possui uma única coluna ($n = 1$).
3. Matriz Nula: Todos os seus elementos são iguais a zero. Representada por $0_{m \times n}$.
4. Matriz Quadrada: O número de linhas é igual ao número de colunas ($m = n$). A ordem da matriz quadrada é simplesmente $n$. Em uma matriz quadrada, definimos a diagonal principal como o conjunto de elementos $a_{ij}$ tais que $i = j$. A diagonal secundária contém os elementos onde $i + j = n + 1$.
5. Matriz Diagonal: É uma matriz quadrada na qual todos os elementos que não pertencem à diagonal principal são nulos ($a_{ij} = 0$ para $i \neq j$).
6. Matriz Identidade: É uma matriz diagonal especial onde todos os elementos da diagonal principal são iguais a 1. Representada por $I_n$. Tem a propriedade fundamental de ser o elemento neutro da multiplicação de matrizes: $A \cdot I = I \cdot A = A$.
7. Matriz Transposta: Dada uma matriz $A_{m \times n}$, sua transposta $A^t$ é uma matriz $n \times m$ obtida trocando-se ordenadamente as linhas pelas colunas. Formalmente, o elemento $c_{ij}$ de $A^t$ é igual ao elemento $a_{ji}$ de $A$.
8. Matriz Simétrica: Uma matriz quadrada $A$ é simétrica se, e somente se, ela é igual à sua transposta ($A = A^t$). Isso implica que $a_{ij} = a_{ji}$ para todo $i, j$.
9. Matriz Antissimétrica: Uma matriz quadrada $A$ é antissimétrica se $A = -A^t$, o que implica que $a_{ij} = -a_{ji}$ e, consequentemente, os elementos da diagonal principal são obrigatoriamente nulos.

As operações com matrizes seguem axiomas rigorosos:
- Adição de Matrizes: Somente é definida para matrizes de mesma ordem. Sejam $A = (a_{ij})_{m \times n}$ e $B = (b_{ij})_{m \times n}$. A soma $C = A + B$ é uma matriz onde $c_{ij} = a_{ij} + b_{ij}$. A adição é comutativa e associativa.
- Multiplicação por Escalar: Dado um número real $k$ e uma matriz $A = (a_{ij})_{m \times n}$, o produto $k \cdot A$ é uma matriz cujos elementos são $k \cdot a_{ij}$.
- Multiplicação de Matrizes: O produto matricial $AB$ só existe se o número de colunas de $A$ for igual ao número de linhas de $B$. Se $A$ é do tipo $m \times p$ e $B$ é do tipo $p \times n$, então $C = AB$ é uma matriz do tipo $m \times n$. O elemento $c_{ij}$ é obtido multiplicando-se os elementos da $i$-ésima linha de $A$ pelos elementos correspondentes da $j$-ésima coluna de $B$ e somando os resultados: $c_{ij} = \sum_{k=1}^{p} a_{ik}b_{kj}$. 
A multiplicação de matrizes NÃO é comutativa ($AB \neq BA$ em geral). Ela é associativa ($(AB)C = A(BC)$) e distributiva em relação à adição matricial.

### 36.2 O conceito de determinante e sua aplicação

O determinante é uma função que associa a cada matriz quadrada $A$ um número real único, denotado por $\det(A)$ ou $|A|$. Ele possui profundas implicações no estudo da invertibilidade de matrizes e no cálculo de volumes em transformações lineares.

O cálculo do determinante varia conforme a ordem $n$ da matriz:
- Ordem 1: Para $A = [a_{11}]$, $\det(A) = a_{11}$.
- Ordem 2: Para $A = \begin{pmatrix} a_{11} & a_{12} \\ a_{21} & a_{22} \end{pmatrix}$, o determinante é a diferença entre os produtos dos elementos da diagonal principal e da secundária: $\det(A) = a_{11}a_{22} - a_{12}a_{21}$.
- Ordem 3 (Regra de Sarrus): Repetem-se as duas primeiras colunas à direita da matriz e somam-se os produtos das três diagonais principais, subtraindo os produtos das três diagonais secundárias.

Para matrizes de ordem $n \geq 2$, utilizamos o Teorema de Laplace. Antes de enunciá-lo, definimos o cofator de um elemento $a_{ij}$, denotado por $A_{ij}$ (ou $C_{ij}$), como:
$A_{ij} = (-1)^{i+j} \cdot D_{ij}$
onde $D_{ij}$ é o menor complementar, ou seja, o determinante da submatriz obtida eliminando-se a $i$-ésima linha e a $j$-ésima coluna da matriz original.

O Teorema de Laplace afirma que o determinante de uma matriz quadrada $A$ de ordem $n$ é igual à soma dos produtos dos elementos de qualquer fila (linha ou coluna) pelos seus respectivos cofatores. Escolhendo a $i$-ésima linha, temos:
$\det(A) = \sum_{j=1}^{n} a_{ij} A_{ij}$

As propriedades dos determinantes são fundamentais para simplificar cálculos:
1. Fila nula: Se todos os elementos de uma linha ou coluna são nulos, o determinante é zero.
2. Filas iguais ou proporcionais: Se uma matriz possui duas linhas ou duas colunas iguais ou proporcionais, seu determinante é nulo.
3. Troca de filas independentes: Trocar a posição de duas linhas (ou colunas) paralelas inverte o sinal do determinante.
4. Multiplicação de fila por escalar: Se multiplicarmos todos os elementos de uma fila por um número real $k$, o determinante fica multiplicado por $k$. Consequentemente, para uma matriz de ordem $n$, $\det(k \cdot A) = k^n \cdot \det(A)$.
5. Teorema de Binet: O determinante do produto de duas matrizes quadradas de mesma ordem é o produto de seus determinantes: $\det(AB) = \det(A) \cdot \det(B)$.
6. Teorema de Jacobi: O determinante de uma matriz não se altera se somarmos a uma fila uma combinação linear de outras filas paralelas. Esta propriedade é a base para o escalonamento aplicado a determinantes.
7. Determinante da inversa: Se uma matriz $A$ é inversível, então $\det(A^{-1}) = \frac{1}{\det(A)}$.
8. Determinante da transposta: O determinante de uma matriz é igual ao determinante de sua transposta: $\det(A) = \det(A^t)$.

### 36.3 Determinantes e matrizes inversas

Uma matriz quadrada $A$ de ordem $n$ é dita inversível (ou não-singular) se existe uma matriz $B$ de ordem $n$ tal que $A \cdot B = B \cdot A = I_n$, onde $I_n$ é a matriz identidade. A matriz $B$ é chamada de matriz inversa de $A$ e denotada por $A^{-1}$.

A condição necessária e suficiente para que uma matriz admita inversa é que seu determinante seja não-nulo, ou seja, $\det(A) \neq 0$. Matrizes com determinante nulo são chamadas de matrizes singulares e não possuem inversa.

O cálculo da matriz inversa pode ser feito através da matriz adjunta. A matriz cofatora de $A$, denotada por $\bar{A}$, é a matriz formada pelos cofatores de cada elemento de $A$. A matriz adjunta, denotada por $\text{adj}(A)$, é a transposta da matriz cofatora: $\text{adj}(A) = (\bar{A})^t$.

O Teorema da Matriz Inversa demonstra que:
$A^{-1} = \frac{1}{\det(A)} \cdot \text{adj}(A)$

Isso evidencia analiticamente a razão pela qual o determinante não pode ser zero (evitando divisão por zero) para que a matriz seja inversível. Além disso, mostra que a inversão de matrizes é uma operação matricial que demanda o cálculo de vários determinantes de menor ordem (os cofatores) juntamente com a divisão pelo determinante da matriz inteira.

Outro método prático para determinar a inversa de uma matriz é a utilização de sistemas de equações lineares gerados pelo equacionamento direto $A \cdot A^{-1} = I_n$. Para matrizes de grande porte, métodos numéricos como a eliminação de Gauss-Jordan aplicados à matriz aumentada $[A | I_n]$ são preferíveis, produzindo $[I_n | A^{-1}]$ ao final das operações elementares sobre linhas.

### 36.4 Sistemas lineares

Um sistema de equações lineares com $m$ equações e $n$ incógnitas é um conjunto de equações da forma:
$a_{11}x_1 + a_{12}x_2 + \cdots + a_{1n}x_n = b_1$
$a_{21}x_1 + a_{22}x_2 + \cdots + a_{2n}x_n = b_2$
$\vdots$
$a_{m1}x_1 + a_{m2}x_2 + \cdots + a_{mn}x_n = b_m$

Onde os coeficientes $a_{ij}$ e os termos independentes $b_i$ são constantes reais conhecidas. Todo sistema linear pode ser reescrito na forma de uma equação matricial:
$A \cdot X = B$
Onde $A$ é a matriz dos coeficientes (ordem $m \times n$), $X$ é a matriz coluna das incógnitas (ordem $n \times 1$) e $B$ é a matriz coluna dos termos independentes (ordem $m \times 1$).

Quando a matriz $A$ é quadrada ($m = n$) e inversível ($\det(A) \neq 0$), o sistema admite solução única e pode ser resolvido manipulando a equação matricial. Multiplicando ambos os lados, à esquerda, por $A^{-1}$:
$A^{-1} \cdot A \cdot X = A^{-1} \cdot B \implies I \cdot X = A^{-1} \cdot B \implies X = A^{-1} \cdot B$

A Regra de Cramer é um teorema que aplica determinantes para resolver sistemas lineares quadrados onde $\det(A) \neq 0$. Se denominarmos $D = \det(A)$, e definirmos $D_i$ como o determinante da matriz obtida substituindo a $i$-ésima coluna de $A$ pela matriz coluna dos termos independentes $B$, a solução para a $i$-ésima incógnita será:
$x_i = \frac{D_i}{D}$

A classificação e discussão de sistemas lineares analisa o número de soluções que um sistema admite. Um sistema pode ser:
1. Sistema Possível e Determinado (SPD): Possui uma única solução. Ocorre em sistemas quadrados quando o determinante da matriz dos coeficientes é não-nulo ($D \neq 0$).
2. Sistema Possível e Indeterminado (SPI): Possui infinitas soluções. Ocorre quando o sistema é consistente, mas as equações não são linearmente independentes suficientes para determinar um ponto único no espaço.
3. Sistema Impossível (SI): Não possui solução. Ocorre quando as equações entram em contradição (linhas paralelas distintas).

A análise avançada de sistemas requer o Teorema de Rouché-Capelli. Este teorema utiliza o conceito de característica (ou posto) de uma matriz, que é a ordem do maior determinante não-nulo que se pode extrair da matriz, ou alternativamente, o número de linhas não-nulas após o escalonamento.
Seja a matriz incompleta $A$ e a matriz completa (ou aumentada) $M_c$ obtida anexando-se a coluna $B$ à matriz $A$. O Teorema estabelece que:
- O sistema é possível (compatível) se, e somente se, a característica da matriz $A$ é igual à característica da matriz completa $M_c$.
- Se o sistema é possível e a característica comum for igual ao número de incógnitas $n$, o sistema é SPD.
- Se a característica comum for menor que o número de incógnitas $n$, o sistema é SPI, possuindo um grau de liberdade dado por $n - p$, onde $p$ é a característica.

O escalonamento (Método de Eliminação de Gauss) é o procedimento algorítmico mais robusto para classificar e resolver sistemas lineares de qualquer dimensão. Consiste em aplicar transformações elementares nas linhas da matriz completa do sistema para convertê-la em uma matriz triangular superior. As operações permitidas são:
- Trocar duas linhas de posição.
- Multiplicar uma linha por um escalar não-nulo.
- Substituir uma linha pela sua soma com um múltiplo de outra linha.

A forma escalonada permite visualizar de imediato a característica das matrizes $A$ e $M_c$, conduzindo rapidamente à classificação segundo Rouché-Capelli e à obtenção das soluções mediante retrossubstituição algébrica rigorosa.

## Exemplos (Na Prática)

**Exemplo 1: Multiplicação de Matrizes Analítica**
Dadas as matrizes:
$A = \begin{pmatrix} 2 & -1 \\ 3 & 4 \end{pmatrix}$ e $B = \begin{pmatrix} 1 & 5 \\ 0 & -2 \end{pmatrix}$
Para encontrar a matriz produto $C = AB$, aplicamos a definição do produto linha por coluna:
- Elemento $c_{11}$: (Linha 1 de $A$) $\cdot$ (Coluna 1 de $B$) $= 2(1) + (-1)(0) = 2 + 0 = 2$.
- Elemento $c_{12}$: (Linha 1 de $A$) $\cdot$ (Coluna 2 de $B$) $= 2(5) + (-1)(-2) = 10 + 2 = 12$.
- Elemento $c_{21}$: (Linha 2 de $A$) $\cdot$ (Coluna 1 de $B$) $= 3(1) + 4(0) = 3 + 0 = 3$.
- Elemento $c_{22}$: (Linha 2 de $A$) $\cdot$ (Coluna 2 de $B$) $= 3(5) + 4(-2) = 15 - 8 = 7$.
Portanto, a matriz $C$ resultante é:
$C = \begin{pmatrix} 2 & 12 \\ 3 & 7 \end{pmatrix}$

**Exemplo 2: Cálculo de Determinante por Sarrus**
Seja a matriz de ordem 3:
$M = \begin{pmatrix} 1 & 2 & 3 \\ 0 & 4 & 5 \\ -1 & 0 & 2 \end{pmatrix}$
Aplicando a regra de Sarrus:
Produtos das diagonais principais: $(1 \cdot 4 \cdot 2) + (2 \cdot 5 \cdot -1) + (3 \cdot 0 \cdot 0) = 8 - 10 + 0 = -2$
Produtos das diagonais secundárias: $(3 \cdot 4 \cdot -1) + (1 \cdot 5 \cdot 0) + (2 \cdot 0 \cdot 2) = -12 + 0 + 0 = -12$
O determinante é a soma das principais menos a soma das secundárias:
$\det(M) = -2 - (-12) = -2 + 12 = 10$

**Exemplo 3: Matriz Inversa por Matriz Adjunta**
Seja a matriz $A = \begin{pmatrix} 2 & 3 \\ 1 & 4 \end{pmatrix}$.
Primeiro, calculamos o determinante: $\det(A) = (2 \cdot 4) - (3 \cdot 1) = 8 - 3 = 5$.
Como $\det(A) \neq 0$, a matriz é inversível.
Calculamos os cofatores $A_{ij} = (-1)^{i+j} D_{ij}$:
- $A_{11} = (-1)^2 \cdot 4 = 4$
- $A_{12} = (-1)^3 \cdot 1 = -1$
- $A_{21} = (-1)^3 \cdot 3 = -3$
- $A_{22} = (-1)^4 \cdot 2 = 2$
A matriz dos cofatores é $\bar{A} = \begin{pmatrix} 4 & -1 \\ -3 & 2 \end{pmatrix}$.
A matriz adjunta é a transposta de $\bar{A}$: $\text{adj}(A) = \begin{pmatrix} 4 & -3 \\ -1 & 2 \end{pmatrix}$.
A matriz inversa é:
$A^{-1} = \frac{1}{5} \begin{pmatrix} 4 & -3 \\ -1 & 2 \end{pmatrix} = \begin{pmatrix} 4/5 & -3/5 \\ -1/5 & 2/5 \end{pmatrix}$

**Exemplo 4: Sistema Linear por Regra de Cramer**
Considere o sistema:
$2x + 3y = 8$
$x - 4y = -7$
Matriz dos coeficientes $A$:
$A = \begin{pmatrix} 2 & 3 \\ 1 & -4 \end{pmatrix}$
Determinante $D = (2 \cdot -4) - (3 \cdot 1) = -8 - 3 = -11$. Como $D \neq 0$, o sistema é SPD.
Determinante $D_x$ (substituindo a primeira coluna pelos termos independentes):
$D_x = \det \begin{pmatrix} 8 & 3 \\ -7 & -4 \end{pmatrix} = (8 \cdot -4) - (3 \cdot -7) = -32 - (-21) = -32 + 21 = -11$.
Determinante $D_y$ (substituindo a segunda coluna):
$D_y = \det \begin{pmatrix} 2 & 8 \\ 1 & -7 \end{pmatrix} = (2 \cdot -7) - (8 \cdot 1) = -14 - 8 = -22$.
Pela Regra de Cramer:
$x = \frac{D_x}{D} = \frac{-11}{-11} = 1$
$y = \frac{D_y}{D} = \frac{-22}{-11} = 2$
O conjunto solução é $S = \{(1, 2)\}$.

## Erros Comuns

| Padrão de Erro | Explicação | Raciocínio Corretivo |
|----------------|------------|----------------------|
| Comutatividade do Produto | Assumir que $AB = BA$. A multiplicação matricial depende intrinsecamente da ordem e das dimensões para alinhar as linhas e colunas. | Aplicar e respeitar que $AB$ e $BA$ não geram matrizes idênticas. Sempre preserve a ordem de fatores em deduções. |
| Inversão de Sinal em Laplace | Omitir a potência do fator de sinal $(-1)^{i+j}$ no cálculo do cofator da matriz. | Sempre registrar as matrizes de sinais ou garantir que a soma dos índices determinará estritamente se o determinante da submatriz terá o sinal preservado ou oposto. |
| Soma Linear em Produto | Realizar a multiplicação de matrizes somando, subtraindo ou multiplicando os elementos correspondentes de mesma posição ($a_{ij} \cdot b_{ij}$). | Revisar rigorosamente a definição: elemento final vem da soma dos produtos iterativos de linha contra coluna. |
| Divisão de Matrizes | Tentar dividir uma matriz $A$ por outra matriz $B$. Não existe tal operação. | Em vez de dividir, multiplicar pela matriz inversa. A notação formal é $A \cdot B^{-1}$, considerando sempre o lado no qual a multiplicação está operando. |

## Conexões Interdisciplinares

A teoria das matrizes e determinantes é o pilar estrutural sobre o qual a álgebra linear se desenvolve, e possui ramificações determinantes por toda a ciência aplicada. Na Física moderna e clássica, o uso de sistemas matriciais é imprescindível. As Leis de Kirchhoff para circuitos elétricos de múltiplas malhas geram densos sistemas de equações lineares cujas correntes só podem ser mapeadas computacionalmente via escalonamento. Além disso, no ramo da Mecânica Quântica, as grandezas observáveis, como o spin de partículas, são tratadas puramente em formulações matriciais elaboradas originalmente por Werner Heisenberg. 

Na Computação Gráfica, todo modelo tridimensional depende de transformações lineares no espaço euclidiano (rotações, translações, mudanças de escala) que são operadas exclusivamente por multiplicações matriciais entre os vértices das malhas poligonais e matrizes de transformação geométrica. Além disso, os algoritmos base de inteligência artificial operam primordialmente através de vastos tensores e matrizes, realizando multiplicações imensas e cálculo de determinantes para otimização de pesos neurais e regressões de base.

## Resumo para Revisão

- Matriz: Organização retangular de dados, classificada por ordem e propriedades de disposição interna (simetria, nulidade, identidade).
- Produto Matricial: Operação não-comutativa que obedece ao princípio de sobreposição de vetores-linha com vetores-coluna.
- Determinante: Assinatura escalar de matrizes quadradas que expõe o volume da transformação e dita a sua inversibilidade.
- Laplace e Sarrus: Métodos algorítmicos essenciais para expansão e resolução de determinantes de altas ordens.
- Matriz Inversa: Matriz cujo produto pela original gera a identidade. Necessita de $\det(A) \neq 0$. Pode ser deduzida pela adjunta.
- Sistemas Lineares: Equacionamento algébrico com variáveis em primeiro grau; mapeável em matrizes $AX = B$.
- Cramer e Gauss: Ferramentas resolutivas. Cramer atua apenas em SPD quadrados; a Eliminação de Gauss (escalonamento) processa e classifica com eficiência qualquer sistema, sendo universal na averiguação analítica, balizado pelo Teorema de Rouché-Capelli.

---
## Referências

- IEZZI, Gelson et al. Fundamentos de Matemática Elementar: Sequências, Matrizes, Determinantes, Sistemas. 7. ed. São Paulo: Atual, 2013.
- DANTE, Luiz Roberto. Matemática: Contexto e Aplicações. 3. ed. São Paulo: Ática, 2016.
- ANTON, Howard; RORRES, Chris. Álgebra Linear com Aplicações. 10. ed. Porto Alegre: Bookman, 2012.
- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018.
- LIMA, Elon Lages. Geometria Analítica e Álgebra Linear. 2. ed. Rio de Janeiro: IMPA, 2014.

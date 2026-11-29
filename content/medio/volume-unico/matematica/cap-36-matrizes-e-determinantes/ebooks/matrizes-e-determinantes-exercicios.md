---
série: "Ensino Médio (Volume Único)"
disciplina: "Matemática"
unidade_tematica: "Álgebra"
objeto_de_conhecimento: "Matrizes, Determinantes e Sistemas Lineares"
habilidades: ["EM13MAT301", "EM13MAT302"]
ebook_fonte: "matrizes-e-determinantes.md"
nivel_dificuldade: "misto"
total_exercicios: 60
distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"
status_revisao: "pendente"
---

# Exercícios - Matrizes, Determinantes e Sistemas Lineares

# Exercícios — Matrizes, Determinantes e Sistemas Lineares

## Nível Básico (Questões 1-20)

<!-- id: q01 | tipo: multipla-escolha | habilidade: EM13MAT301 | dificuldade: basico | objeto: matrizes-e-determinantes -->
### Questão 1
Um programador de jogos precisa armazenar a pontuação de 4 jogadores ao longo de 5 rodadas em uma estrutura bidimensional na memória. Para representar essa tabela com $4$ linhas e $5$ colunas, ele declarou uma matriz $P$. A ordem dessa matriz e a quantidade total de elementos armazenados são, respectivamente:

a) $5 \times 4$ e $20$ elementos.
b) $5 \times 4$ e $9$ elementos.
c) $4 \times 5$ e $9$ elementos.
d) $4 \times 5$ e $20$ elementos.
e) $4 \times 4$ e $16$ elementos.

<!-- id: q02 | tipo: multipla-escolha | habilidade: EM13MAT301 | dificuldade: basico | objeto: matrizes-e-determinantes -->
### Questão 2
Ao analisar uma planilha automatizada, um técnico observou que os elementos de uma matriz $A = (a_{ij})_{3 \times 3}$ são gerados pela lei de formação $a_{ij} = 2i - j$. Com base nessa regra algébrica, o valor numérico do elemento posicionado na segunda linha e terceira coluna ($a_{23}$) é igual a:

a) $7$
b) $-1$
c) $4$
d) $1$
e) $3$

<!-- id: q03 | tipo: multipla-escolha | habilidade: EM13MAT301 | dificuldade: basico | objeto: matrizes-e-determinantes -->
### Questão 3
Uma tabela de dados contendo apenas uma linha horizontal com as temperaturas registradas em 6 horários de um dia foi formatada como uma matriz $T = \begin{pmatrix} 21 & 23 & 28 & 30 & 26 & 22 \end{pmatrix}$. Essa matriz é classificada formalmente na álgebra linear como:

a) Matriz linha, de ordem $1 \times 6$.
b) Matriz nula, de ordem $1 \times 6$.
c) Matriz coluna, de ordem $6 \times 1$.
d) Matriz quadrada, de ordem $6$.
e) Matriz diagonal, de ordem $1 \times 6$.

<!-- id: q04 | tipo: multipla-escolha | habilidade: EM13MAT301 | dificuldade: basico | objeto: matrizes-e-determinantes -->
### Questão 4
Em um sistema de computação gráfica, as coordenadas tridimensionais de um ponto no espaço $(x, y, z)$ são estruturadas em uma matriz $V = \begin{pmatrix} x \\ y \\ z \end{pmatrix}$. Pela sua disposição geométrica e dimensional, $V$ é classificada como:

a) Matriz coluna de ordem $3 \times 1$.
b) Matriz quadrada de ordem $3$.
c) Matriz identidade de ordem $3$.
d) Matriz linha de ordem $1 \times 3$.
e) Matriz nula de ordem $3 \times 1$.

<!-- id: q05 | tipo: multipla-escolha | habilidade: EM13MAT301 | dificuldade: basico | objeto: matrizes-e-determinantes -->
### Questão 5
Na física quântica e no estudo das estruturas algébricas, a matriz nula desempenha o papel de elemento neutro da adição matricial. Para que a matriz $O = \begin{pmatrix} x - 5 & y + 2 \\ z & w - 1 \end{pmatrix}$ seja a matriz nula de ordem $2 \times 2$, os valores das variáveis $x$, $y$, $z$ e $w$ devem ser, respectivamente:

a) $x = 5$, $y = -2$, $z = 1$ e $w = 0$.
b) $x = -5$, $y = 2$, $z = 1$ e $w = -1$.
c) $x = 5$, $y = 2$, $z = 0$ e $w = 1$.
d) $x = 0$, $y = 0$, $z = 0$ e $w = 0$.
e) $x = 5$, $y = -2$, $z = 0$ e $w = 1$.

<!-- id: q06 | tipo: multipla-escolha | habilidade: EM13MAT301 | dificuldade: basico | objeto: matrizes-e-determinantes -->
### Questão 6
Analise a estrutura quadrada de ordem 3 representada pela matriz $M = \begin{pmatrix} 4 & -1 & 3 \\ 2 & 7 & 0 \\ -5 & 6 & 1 \end{pmatrix}$. A soma de todos os elementos que compõem a diagonal principal dessa matriz resulta em:

a) $4$
b) $8$
c) $10$
d) $12$
e) $5$

<!-- id: q07 | tipo: multipla-escolha | habilidade: EM13MAT301 | dificuldade: basico | objeto: matrizes-e-determinantes -->
### Questão 7
Dada a matriz quadrada de ordem 3 definida por $B = \begin{pmatrix} 1 & 0 & 6 \\ -2 & 4 & 5 \\ 3 & 8 & -1 \end{pmatrix}$, deseja-se identificar os números que formam a sua diagonal secundária. Os elementos pertencentes à diagonal secundária de $B$ são, ordenadamente:

a) $1$, $4$ e $-1$.
b) $0$, $4$ e $8$.
c) $6$, $4$ e $3$.
d) $-2$, $4$ e $5$.
e) $6$, $5$ e $-1$.

<!-- id: q08 | tipo: multipla-escolha | habilidade: EM13MAT301 | dificuldade: basico | objeto: matrizes-e-determinantes -->
### Questão 8
Observa-se que em determinada matriz quadrada $D$, todos os elementos localizados fora da diagonal principal são estritamente iguais a zero ($a_{ij} = 0$ para todo $i \neq j$). Dentre as matrizes a seguir, a única que se enquadra nessa definição de matriz diagonal é:

a) $\begin{pmatrix} 0 & 2 \\ 2 & 0 \end{pmatrix}$
b) $\begin{pmatrix} 3 & 0 \\ 1 & 5 \end{pmatrix}$
c) $\begin{pmatrix} 4 & 7 \\ 7 & 4 \end{pmatrix}$
d) $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$
e) $\begin{pmatrix} 5 & 0 \\ 0 & -2 \end{pmatrix}$

<!-- id: q09 | tipo: multipla-escolha | habilidade: EM13MAT301 | dificuldade: basico | objeto: matrizes-e-determinantes -->
### Questão 9
Considere a matriz identidade $I_3$, que atua como o elemento neutro da multiplicação no conjunto das matrizes quadradas de ordem 3. A representação matricial correta de $I_3$ é dada por:

a) $\begin{pmatrix} 1 & 1 & 1 \\ 1 & 1 & 1 \\ 1 & 1 & 1 \end{pmatrix}$
b) $\begin{pmatrix} 0 & 0 & 1 \\ 0 & 1 & 0 \\ 1 & 0 & 0 \end{pmatrix}$
c) $\begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix}$
d) $\begin{pmatrix} 0 & 1 & 0 \\ 1 & 0 & 1 \\ 0 & 1 & 0 \end{pmatrix}$
e) $\begin{pmatrix} 3 & 0 & 0 \\ 0 & 3 & 0 \\ 0 & 0 & 3 \end{pmatrix}$

<!-- id: q10 | tipo: multipla-escolha | habilidade: EM13MAT301 | dificuldade: basico | objeto: matrizes-e-determinantes -->
### Questão 10
A transposição de dados em um banco relacional transformou a matriz de estoque $A = \begin{pmatrix} 2 & 5 & 8 \\ 3 & 0 & 7 \end{pmatrix}$, de ordem $2 \times 3$, em sua respectiva matriz transposta $A^t$. A ordem da matriz $A^t$ e o seu elemento localizado na segunda linha e primeira coluna são, respectivamente:

a) Ordem $2 \times 3$ e elemento $3$.
b) Ordem $3 \times 2$ e elemento $5$.
c) Ordem $3 \times 2$ e elemento $3$.
d) Ordem $3 \times 3$ e elemento $0$.
e) Ordem $2 \times 2$ e elemento $2$.

<!-- id: q11 | tipo: multipla-escolha | habilidade: EM13MAT301 | dificuldade: basico | objeto: matrizes-e-determinantes -->
### Questão 11
Verifica-se que uma matriz quadrada $M$ satisfaz a condição de simetria $M = M^t$, implicando que $m_{ij} = m_{ji}$ para quaisquer índices $i$ e $j$. Se a matriz é dada por $M = \begin{pmatrix} 2 & x + 3 \\ 7 & 4 \end{pmatrix}$, o valor da constante real $x$ deve ser:

a) $10$
b) $-4$
c) $4$
d) $7$
e) $1$

<!-- id: q12 | tipo: multipla-escolha | habilidade: EM13MAT301 | dificuldade: basico | objeto: matrizes-e-determinantes -->
### Questão 12
Uma matriz quadrada $K$ é classificada como antissimétrica quando coincide com a oposta de sua transposta, ou seja, $K = -K^t$. Sabendo que $K = \begin{pmatrix} a & 6 \\ b & 0 \end{pmatrix}$, os valores de $a$ e $b$ para que essa condição seja satisfeita são:

a) $a = 0$ e $b = 6$.
b) $a = 1$ e $b = -6$.
c) $a = -6$ e $b = 6$.
d) $a = 0$ e $b = -6$.
e) $a = 0$ e $b = 0$.

<!-- id: q13 | tipo: multipla-escolha | habilidade: EM13MAT301 | dificuldade: basico | objeto: matrizes-e-determinantes -->
### Questão 13
Duas fábricas registraram suas produções mensais de duas peças em dois turnos por meio das matrizes $A = \begin{pmatrix} 120 & 80 \\ 95 & 110 \end{pmatrix}$ e $B = \begin{pmatrix} 60 & 70 \\ 45 & 50 \end{pmatrix}$. A matriz resultante da soma $S = A + B$, que representa a produção combinada dessas fábricas, é:

a) $\begin{pmatrix} 200 & 150 \\ 140 & 150 \end{pmatrix}$
b) $\begin{pmatrix} 60 & 10 \\ 50 & 60 \end{pmatrix}$
c) $\begin{pmatrix} 180 & 150 \\ 140 & 160 \end{pmatrix}$
d) $\begin{pmatrix} 180 & 150 \\ 130 & 160 \end{pmatrix}$
e) $\begin{pmatrix} 190 & 160 \\ 140 & 170 \end{pmatrix}$

<!-- id: q14 | tipo: multipla-escolha | habilidade: EM13MAT301 | dificuldade: basico | objeto: matrizes-e-determinantes -->
### Questão 14
Durante um balanço contábil, calculou-se a diferença entre as matrizes de faturamento bruto $F$ e de despesas operacionais $D$ de uma rede de lojas, dadas por $F = \begin{pmatrix} 50 & 85 \\ 40 & 90 \end{pmatrix}$ e $D = \begin{pmatrix} 20 & 35 \\ 15 & 40 \end{pmatrix}$ (com valores expressos em milhares de reais). O resultado da operação de subtração matricial $L = F - D$ é igual a:

a) $\begin{pmatrix} 30 & 50 \\ 25 & 50 \end{pmatrix}$
b) $\begin{pmatrix} 70 & 120 \\ 55 & 130 \end{pmatrix}$
c) $\begin{pmatrix} 30 & 45 \\ 25 & 60 \end{pmatrix}$
d) $\begin{pmatrix} 25 & 50 \\ 30 & 50 \end{pmatrix}$
e) $\begin{pmatrix} 30 & 50 \\ 35 & 50 \end{pmatrix}$

<!-- id: q15 | tipo: multipla-escolha | habilidade: EM13MAT301 | dificuldade: basico | objeto: matrizes-e-determinantes -->
### Questão 15
Multiplicando-se todos os elementos de uma matriz $M = \begin{pmatrix} 4 & -2 & 0 \\ -1 & 3 & 5 \end{pmatrix}$ pelo número real escalar $k = -3$, obtém-se a matriz resultante:

a) $\begin{pmatrix} -12 & -6 & 0 \\ 3 & -9 & -15 \end{pmatrix}$
b) $\begin{pmatrix} 1 & -5 & -3 \\ -4 & 0 & 2 \end{pmatrix}$
c) $\begin{pmatrix} -12 & 6 & -3 \\ 3 & -9 & -15 \end{pmatrix}$
d) $\begin{pmatrix} 12 & -6 & 0 \\ -3 & 9 & 15 \end{pmatrix}$
e) $\begin{pmatrix} -12 & 6 & 0 \\ 3 & -9 & -15 \end{pmatrix}$

<!-- id: q16 | tipo: multipla-escolha | habilidade: EM13MAT301 | dificuldade: basico | objeto: matrizes-e-determinantes -->
### Questão 16
Em uma análise escalar imediata, o determinante de uma matriz quadrada de ordem 1, representada por $A = [-17]$, expressa diretamente o próprio elemento que a constitui. Portanto, o valor de $\det(A)$ é exatamente igual a:

a) $17$
b) $0$
c) $1$
d) $-17$
e) $-1$

<!-- id: q17 | tipo: multipla-escolha | habilidade: EM13MAT301 | dificuldade: basico | objeto: matrizes-e-determinantes -->
### Questão 17
Em computação gráfica e modelagem espacial bidimensional, o fator de distorção de área gerado por uma transformação linear representada pela base canônica pode ser calculado pelo módulo do determinante da matriz de transformação. Considere a transformação linear associada à matriz quadrada $A = \begin{pmatrix} 5 & 2 \\ 3 & 4 \end{pmatrix}$. Ao calcular o determinante dessa matriz para aferir o fator de escala superficial, encontra-se o valor numérico de:

a) $26$
b) $7$
c) $14$
d) $-14$
e) $20$

<!-- id: q18 | tipo: multipla-escolha | habilidade: EM13MAT301 | dificuldade: basico | objeto: matrizes-e-determinantes -->
### Questão 18
Calcule o determinante da matriz quadrada $M = \begin{pmatrix} 3 & -2 \\ 4 & 5 \end{pmatrix}$, atentando rigorosamente para as regras de sinais na subtração entre o produto da diagonal principal e o produto da diagonal secundária. O resultado obtido é:

a) $23$
b) $7$
c) $-23$
d) $15$
e) $-7$

<!-- id: q19 | tipo: multipla-escolha | habilidade: EM13MAT301 | dificuldade: basico | objeto: matrizes-e-determinantes -->
### Questão 19
Aplicando diretamente a Regra de Sarrus, o valor do determinante da matriz $3 \times 3$ dada por $T = \begin{pmatrix} 1 & 2 & 0 \\ 0 & 3 & 1 \\ 2 & 0 & 4 \end{pmatrix}$ é igual a:

a) $14$
b) $8$
c) $12$
d) $10$
e) $16$

<!-- id: q20 | tipo: multipla-escolha | habilidade: EM13MAT301 | dificuldade: basico | objeto: matrizes-e-determinantes -->
### Questão 20
Um sistema linear de duas equações e duas incógnitas é apresentado a seguir:
$\begin{cases} 3x + 5y = 11 \\ 2x - 4y = 8 \end{cases}$
A representação desse sistema na forma de equação matricial $A \cdot X = B$, em que $A$ é a matriz dos coeficientes, $X$ é a matriz coluna das incógnitas e $B$ é a matriz coluna dos termos independentes, corresponde a:

a) $\begin{pmatrix} 3 & 2 \\ 5 & -4 \end{pmatrix} \begin{pmatrix} x \\ y \end{pmatrix} = \begin{pmatrix} 11 \\ 8 \end{pmatrix}$
b) $\begin{pmatrix} 3 & 5 \\ 2 & -4 \end{pmatrix} \begin{pmatrix} x \\ y \end{pmatrix} = \begin{pmatrix} 11 \\ 8 \end{pmatrix}$
c) $\begin{pmatrix} 3 & 5 \\ 2 & -4 \end{pmatrix} \begin{pmatrix} 11 \\ 8 \end{pmatrix} = \begin{pmatrix} x \\ y \end{pmatrix}$
d) $\begin{pmatrix} 3 & -4 \\ 2 & 5 \end{pmatrix} \begin{pmatrix} x \\ y \end{pmatrix} = \begin{pmatrix} 11 \\ 8 \end{pmatrix}$
e) $\begin{pmatrix} 11 & 5 \\ 8 & -4 \end{pmatrix} \begin{pmatrix} x \\ y \end{pmatrix} = \begin{pmatrix} 3 \\ 2 \end{pmatrix}$

---

## Gabaritos e Resoluções (Básico)

**Questão 1**
**Gabarito:** d
**Resolução:** A notação formal para a ordem de uma matriz é $m \times n$, onde $m$ representa o número de linhas horizontais e $n$ o número de colunas verticais. Como a matriz possui $4$ linhas e $5$ colunas, sua ordem é $4 \times 5$. A quantidade total de elementos é obtida pelo produto das dimensões: $4 \times 5 = 20$ elementos.

**Questão 2**
**Gabarito:** d
**Resolução:** O elemento $a_{23}$ está localizado na linha $i = 2$ e na coluna $j = 3$. Substituindo esses valores na lei de formação dada ($a_{ij} = 2i - j$):
$a_{23} = 2(2) - 3 = 4 - 3 = 1$.

**Questão 3**
**Gabarito:** a
**Resolução:** Toda matriz que possui uma única linha ($m = 1$) e $n$ colunas é definida como uma matriz linha. A matriz $T$ é composta por $1$ linha e $6$ colunas, sendo portanto uma matriz linha de ordem $1 \times 6$.

**Questão 4**
**Gabarito:** a
**Resolução:** Uma matriz que apresenta $m$ linhas e exatamente uma única coluna ($n = 1$) recebe a denominação de matriz coluna. Como $V$ possui $3$ linhas e $1$ coluna, classifica-se como matriz coluna de ordem $3 \times 1$.

**Questão 5**
**Gabarito:** e
**Resolução:** A matriz nula de ordem $2 \times 2$ possui todos os seus elementos iguais a zero: $0_{2 \times 2} = \begin{pmatrix} 0 & 0 \\ 0 & 0 \end{pmatrix}$. Igualando cada termo correspondente a zero:
- $x - 5 = 0 \implies x = 5$
- $y + 2 = 0 \implies y = -2$
- $z = 0$
- $w - 1 = 0 \implies w = 1$
Portanto, os valores são $x = 5$, $y = -2$, $z = 0$ e $w = 1$.

**Questão 6**
**Gabarito:** d
**Resolução:** A diagonal principal de uma matriz quadrada é formada pelos elementos $a_{ij}$ em que os índices de linha e coluna são coincidentes ($i = j$). Na matriz $M$, esses elementos são $a_{11} = 4$, $a_{22} = 7$ e $a_{33} = 1$. A soma desses termos resulta em $4 + 7 + 1 = 12$.

**Questão 7**
**Gabarito:** c
**Resolução:** Em uma matriz quadrada de ordem $n$, a diagonal secundária é composta pelos elementos $b_{ij}$ que satisfazem a relação $i + j = n + 1$. Para ordem $n = 3$, temos:
- Linha 1, coluna 3 ($1 + 3 = 4$): $b_{13} = 6$
- Linha 2, coluna 2 ($2 + 2 = 4$): $b_{22} = 4$
- Linha 3, coluna 1 ($3 + 1 = 4$): $b_{31} = 3$
Assim, os elementos são ordenadamente $6$, $4$ e $3$.

**Questão 8**
**Gabarito:** e
**Resolução:** Uma matriz quadrada é denominada diagonal quando todos os elementos situados fora da diagonal principal são estritamente nulos, ou seja, $a_{ij} = 0$ sempre que $i \neq j$. Na matriz $\begin{pmatrix} 5 & 0 \\ 0 & -2 \end{pmatrix}$, os elementos fora da diagonal são $a_{12} = 0$ e $a_{21} = 0$, enquanto a diagonal principal é formada por $5$ e $-2$.

**Questão 9**
**Gabarito:** c
**Resolução:** A matriz identidade $I_n$ é uma matriz diagonal particular em que todos os elementos pertencentes à diagonal principal são iguais a 1 ($a_{ii} = 1$) e todos os elementos fora dela são iguais a zero ($a_{ij} = 0$ para $i \neq j$). Para a ordem 3, temos a matriz $I_3 = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix}$.

**Questão 10**
**Gabarito:** b
**Resolução:** A transposta de uma matriz $A_{m \times n}$ é uma matriz $A^t_{n \times m}$ obtida convertendo ordenadamente linhas em colunas. Se $A$ possui ordem $2 \times 3$, sua transposta $A^t$ possui ordem $3 \times 2$. Além disso, pela definição de transposição, $(A^t)_{ij} = A_{ji}$. Logo, o elemento na segunda linha e primeira coluna de $A^t$ é $(A^t)_{21} = A_{12} = 5$.

**Questão 11**
**Gabarito:** c
**Resolução:** Uma matriz quadrada é simétrica se $M = M^t$, o que exige que elementos simétricos em relação à diagonal principal sejam idênticos ($m_{ij} = m_{ji}$). Igualando os elementos das posições $(1, 2)$ e $(2, 1)$, temos:
$x + 3 = 7 \implies x = 7 - 3 = 4$.

**Questão 12**
**Gabarito:** d
**Resolução:** Em uma matriz antissimétrica ($K = -K^t$), duas condições devem ser atendidas:
1. Os elementos da diagonal principal são obrigatoriamente nulos ($a_{ii} = 0$), logo $a = 0$.
2. Os elementos simétricos são opostos ($a_{ij} = -a_{ji}$), logo $K_{21} = -K_{12} \implies b = -6$.
Portanto, temos $a = 0$ e $b = -6$.

**Questão 13**
**Gabarito:** c
**Resolução:** A adição de matrizes é realizada somando-se os elementos correspondentes que ocupam a mesma posição em ambas as matrizes:
$S = \begin{pmatrix} 120 + 60 & 80 + 70 \\ 95 + 45 & 110 + 50 \end{pmatrix} = \begin{pmatrix} 180 & 150 \\ 140 & 160 \end{pmatrix}$.

**Questão 14**
**Gabarito:** a
**Resolução:** A subtração matricial $L = F - D$ é efetuada subtraindo-se os elementos correspondentes:
$L = \begin{pmatrix} 50 - 20 & 85 - 35 \\ 40 - 15 & 90 - 40 \end{pmatrix} = \begin{pmatrix} 30 & 50 \\ 25 & 50 \end{pmatrix}$.

**Questão 15**
**Gabarito:** e
**Resolução:** A multiplicação de uma matriz por um escalar real consiste em multiplicar cada elemento individual da matriz por esse escalar:
$(-3) \cdot M = \begin{pmatrix} -3(4) & -3(-2) & -3(0) \\ -3(-1) & -3(3) & -3(5) \end{pmatrix} = \begin{pmatrix} -12 & 6 & 0 \\ 3 & -9 & -15 \end{pmatrix}$.

**Questão 16**
**Gabarito:** d
**Resolução:** Por definição, o determinante de uma matriz de ordem 1 contendo um único elemento $A = [a_{11}]$ é igual ao próprio elemento escalar: $\det(A) = a_{11}$. Portanto, $\det([-17]) = -17$.

**Questão 17**
**Gabarito:** c
**Resolução:** O determinante de uma matriz quadrada de ordem 2 é calculado pela diferença entre o produto dos elementos da diagonal principal e o produto dos elementos da diagonal secundária:
$\det(A) = (a_{11} \cdot a_{22}) - (a_{12} \cdot a_{21}) = (5 \cdot 4) - (2 \cdot 3) = 20 - 6 = 14$.

**Questão 18**
**Gabarito:** a
**Resolução:** Aplicando a fórmula do determinante de ordem 2 para $M$:
$\det(M) = (3 \cdot 5) - (-2 \cdot 4) = 15 - (-8) = 15 + 8 = 23$.

**Questão 19**
**Gabarito:** e
**Resolução:** Aplicando a Regra de Sarrus para a matriz $T$:
Repetindo as duas primeiras colunas à direita:
$\begin{pmatrix} 1 & 2 & 0 \\ 0 & 3 & 1 \\ 2 & 0 & 4 \end{pmatrix} \begin{matrix} 1 & 2 \\ 0 & 3 \\ 2 & 0 \end{matrix}$
- Soma dos produtos das diagonais principais:
$(1 \cdot 3 \cdot 4) + (2 \cdot 1 \cdot 2) + (0 \cdot 0 \cdot 0) = 12 + 4 + 0 = 16$.
- Soma dos produtos das diagonais secundárias:
$(0 \cdot 3 \cdot 2) + (1 \cdot 1 \cdot 0) + (2 \cdot 0 \cdot 4) = 0 + 0 + 0 = 0$.
Determinante: $16 - 0 = 16$.

**Questão 20**
**Gabarito:** b
**Resolução:** Na forma matricial $A \cdot X = B$:
- $A$ é formada pelos coeficientes das incógnitas organizados em linhas: linha 1 contém $(3, 5)$ e linha 2 contém $(2, -4)$.
- $X$ é a matriz coluna contendo as incógnitas na mesma ordem: $\begin{pmatrix} x \\ y \end{pmatrix}$.
- $B$ é a matriz coluna dos termos independentes (segundo membro das equações): $\begin{pmatrix} 11 \\ 8 \end{pmatrix}$.
Multiplicando $A \cdot X$, recuperamos exatamente as equações $3x + 5y$ e $2x - 4y$, confirmando que a igualdade é $\begin{pmatrix} 3 & 5 \\ 2 & -4 \end{pmatrix} \begin{pmatrix} x \\ y \end{pmatrix} = \begin{pmatrix} 11 \\ 8 \end{pmatrix}$.

## Nível Intermediário (Questões 21-40)

<!-- id: q21 | tipo: multipla-escolha | habilidade: EM13MAT301 | dificuldade: intermediario | objeto: matrizes-e-determinantes -->
### Questão 21
Um polo industrial de tecnologia avançada gerencia a distribuição de componentes através de 3 fábricas ($F_1, F_2, F_3$) que produzem 4 tipos de módulos eletrônicos ($M_1, M_2, M_3, M_4$). A produção semanal é sintetizada na matriz $A$ de ordem $3 \times 4$:
$$A = \begin{pmatrix} 10 & 20 & 0 & 30 \\ 5 & 15 & 10 & 20 \\ 20 & 0 & 30 & 10 \end{pmatrix}$$
Cada módulo requer quantidades prefixadas de 2 insumos raros ($P_1, P_2$), descritas pela matriz de consumo $B$ de ordem $4 \times 2$:
$$B = \begin{pmatrix} 2 & 1 \\ 1 & 3 \\ 4 & 0 \\ 0 & 2 \end{pmatrix}$$
Para quantificar o consumo semanal desses insumos por fábrica, efetua-se a multiplicação matricial $C = A \cdot B$. Além disso, caso o custo de aquisição unitário desses insumos seja expresso por uma matriz coluna $V_{2 \times 1}$, obtém-se o custo total por fábrica calculando $C \cdot V$.
A quantidade do insumo $P_2$ consumida pela fábrica $F_1$ (elemento $c_{12}$ da matriz $C$) e a dimensão da matriz resultante $C \cdot V$ são, respectivamente:

a) 130 unidades e dimensão $3 \times 1$.
b) 130 unidades e dimensão $4 \times 1$.
c) 110 unidades e dimensão $3 \times 2$.
d) 140 unidades e dimensão $3 \times 1$.
e) 90 unidades e dimensão $2 \times 3$.

<!-- id: q22 | tipo: multipla-escolha | habilidade: EM13MAT301 | dificuldade: intermediario | objeto: matrizes-e-determinantes -->
### Questão 22
Em um software de modelagem tridimensional e computação gráfica, a execução sucessiva de duas transformações lineares no plano é representada pelo produto de matrizes. Sabe-se que a multiplicação de matrizes não é, em geral, comutativa ($AB \neq BA$). O operador comutador entre duas matrizes $A$ e $B$ é definido por $[A, B] = AB - BA$. Se $[A, B] = 0_{2 \times 2}$, as transformações comutam e a ordem de renderização não altera o resultado visual final. Considere as transformações descritas pelas matrizes:
$$A = \begin{pmatrix} 1 & 2 \\ 0 & 3 \end{pmatrix} \quad \text{e} \quad B = \begin{pmatrix} 2 & -1 \\ 1 & 4 \end{pmatrix}$$
A matriz comutadora $[A, B] = AB - BA$ dessa operação gráfica é dada por:

a) $\begin{pmatrix} -2 & -6 \\ -2 & 2 \end{pmatrix}$
b) $\begin{pmatrix} 0 & 0 \\ 0 & 0 \end{pmatrix}$
c) $\begin{pmatrix} 6 & 8 \\ 4 & 26 \end{pmatrix}$
d) $\begin{pmatrix} 2 & -6 \\ -2 & -2 \end{pmatrix}$
e) $\begin{pmatrix} 2 & 6 \\ 2 & -2 \end{pmatrix}$

<!-- id: q23 | tipo: multipla-escolha | habilidade: EM13MAT301 | dificuldade: intermediario | objeto: matrizes-e-determinantes -->
### Questão 23
Durante a análise estrutural dos esforços solicitantes em vigas de sustentação de um viaduto, o tensor de tensões é representado por uma matriz simétrica $S$ de ordem $3 \times 3$. Por definição de simetria matricial, $S = S^t$, o que impõe a igualdade $s_{ij} = s_{ji}$ para todos os pares de índices. A matriz que descreve as tensões superficiais do projeto é:
$$S = \begin{pmatrix} 10 & 2x - y & 8 \\ 5 & -3 & x + 3y \\ z + 2 & 13 & 7 \end{pmatrix}$$
Para que a matriz $S$ seja perfeitamente simétrica, os valores das incógnitas $x, y$ e $z$ devem ser determinados. A soma $x + y + z$ dessas três grandezas estruturais é igual a:

a) 11
b) 13
c) 15
d) 9
e) 17

<!-- id: q24 | tipo: multipla-escolha | habilidade: EM13MAT301 | dificuldade: intermediario | objeto: matrizes-e-determinantes -->
### Questão 24
No estudo de dinâmica dos fluidos aplicada à aerodinâmica automotiva, a rotação angular instantânea de um vórtice de ar é descrita pelo tensor de vorticidade, expresso por uma matriz antissimétrica $W$ de ordem $3 \times 3$. Uma matriz quadrada é dita antissimétrica quando $W = -W^t$, acarretando obrigatoriamente que $w_{ij} = -w_{ji}$ para todo $i \neq j$ e que todos os elementos da diagonal principal sejam nulos ($w_{ii} = 0$). Considere a matriz:
$$W = \begin{pmatrix} a - 2 & 3 & 2b + 4 \\ -3 & 0 & -5 \\ 8 & c - 1 & 0 \end{pmatrix}$$
Para que $W$ seja genuinamente antissimétrica, os valores dos coeficientes $a, b, c$ e o valor de seu determinante $\det(W)$ são, respectivamente:

a) $a = -2, b = -2, c = 5$ e $\det(W) = 1$.
b) $a = 0, b = -6, c = 4$ e $\det(W) = 12$.
c) $a = 2, b = 6, c = -6$ e $\det(W) = 0$.
d) $a = 2, b = -6, c = 6$ e $\det(W) = -30$.
e) $a = 2, b = -6, c = 6$ e $\det(W) = 0$.

<!-- id: q25 | tipo: multipla-escolha | habilidade: EM13MAT301 | dificuldade: intermediario | objeto: matrizes-e-determinantes -->
### Questão 25
Na modelagem de controle automático e estabilidade de um servomecanismo industrial, o estado discreto do equipamento evolui segundo a matriz de transição $A = \begin{pmatrix} 2 & 1 \\ 0 & 3 \end{pmatrix}$. Pelo propriedade matricial em que toda matriz anula seu polinômio característico, toda matriz quadrada satisfaz a sua própria equação característica $P(\lambda) = \det(\lambda I_2 - A) = 0$. Sabendo que o polinômio característico de $A$ é dado por $P(\lambda) = \lambda^2 - 5\lambda + 6$, o engenheiro precisa avaliar a expressão matricial $M = A^2 - 5A + 7I_2$, onde $I_2$ denota a matriz identidade de ordem 2.
A matriz resultante $M$ corresponde a:

a) $\begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}$
b) $\begin{pmatrix} 0 & 0 \\ 0 & 0 \end{pmatrix}$
c) $\begin{pmatrix} 2 & 1 \\ 0 & 3 \end{pmatrix}$
d) $\begin{pmatrix} 7 & 0 \\ 0 & 7 \end{pmatrix}$
e) $\begin{pmatrix} -1 & 0 \\ 0 & -1 \end{pmatrix}$

<!-- id: q26 | tipo: multipla-escolha | habilidade: EM13MAT301 | dificuldade: intermediario | objeto: matrizes-e-determinantes -->
### Questão 26
Durante o levantamento topográfico para demarcação de um loteamento rural, um agrimensor posiciona marcos georreferenciados nos pontos $P_1(1, 2)$, $P_2(4, 8)$ e $P_3(7, k)$ no plano cartesiano. Sabe-se da geometria analítica que esses três pontos estarão alinhados sobre uma mesma reta de divisa se, e somente se, o determinante da matriz de coordenadas $M$ for nulo:
$$M = \begin{pmatrix} 1 & 2 & 1 \\ 4 & 8 & 1 \\ 7 & k & 1 \end{pmatrix}$$
Calculando $\det(M)$ pela Regra de Sarrus, o valor da ordenada $k$ que garante o perfeito alinhamento dos três marcos topográficos é:

a) $k = 12$
b) $k = 14$
c) $k = 16$
d) $k = 10$
e) $k = 18$

<!-- id: q27 | tipo: multipla-escolha | habilidade: EM13MAT301 | dificuldade: intermediario | objeto: matrizes-e-determinantes -->
### Questão 27
Um analista de telecomunicações avalia a matriz de conectividade e atenuação de sinal $T$ de uma rede de satélites de ordem 4:
$$T = \begin{pmatrix} 2 & 0 & -1 & 3 \\ 1 & 4 & 0 & 2 \\ 0 & 5 & 0 & 0 \\ -2 & 3 & 1 & 4 \end{pmatrix}$$
Para otimizar o tempo computacional de cálculo do determinante dessa matriz, o analista aplica o Teorema de Laplace, selecionando a linha ou coluna com maior quantidade de elementos nulos. Sabendo que o cofator de um elemento $a_{ij}$ é definido por $A_{ij} = (-1)^{i+j} D_{ij}$, onde $D_{ij}$ é o menor complementar, o determinante $\det(T)$ vale:

a) $-35$
b) $35$
c) $-70$
d) $0$
e) $45$

<!-- id: q28 | tipo: multipla-escolha | habilidade: EM13MAT301 | dificuldade: intermediario | objeto: matrizes-e-determinantes -->
### Questão 28
Em uma aplicação de sensoriamento remoto por satélite e renderização digital tridimensional, a transformação espacial de uma nuvem de pontos no espaço $\mathbb{R}^3$ é parametrizada por uma matriz quadrada $A$ de ordem $n = 3$, cujo determinante representa o fator de deformação volumétrica, com $\det(A) = 4$. Concomitantemente, um filtro de compressão bidimensional no plano $\mathbb{R}^2$ atua mediante uma matriz $M$ de ordem $n = 2$, com $\det(M) = 5$.
Se a matriz tridimensional for multiplicada globalmente pela constante escalar $k = 3$ e a matriz bidimensional for multiplicada pelo escalar $c = -2$, os respectivos determinantes $\det(3A)$ e $\det(-2M)$ passam a ser:

a) 108 e -20.
b) 12 e -10.
c) 36 e 20.
d) 108 e 20.
e) 27 e 10.

<!-- id: q29 | tipo: multipla-escolha | habilidade: EM13MAT301 | dificuldade: intermediario | objeto: matrizes-e-determinantes -->
### Questão 29
Em um sistema de comunicação sem fio de múltiplas antenas (MIMO) $3 \times 3$, a matriz de canal que modela o ganho de propagação entre três antenas transmissoras e três receptoras é dada por:
$$H = \begin{pmatrix} 2 & 1 & 4 \\ 3 & -1 & 1 \\ 7 & 1 & k \end{pmatrix}$$
O canal sofre de desvanecimento correlacionado e perda severa de capacidade (tornando-se singular, ou seja, $\det(H) = 0$) caso uma de suas linhas seja uma combinação linear das demais paralelas. Para que o determinante da matriz $H$ seja nulo, o parâmetro real $k$ deve assumir o valor de:

a) 11
b) 7
c) 5
d) -9
e) 9

<!-- id: q30 | tipo: multipla-escolha | habilidade: EM13MAT301 | dificuldade: intermediario | objeto: matrizes-e-determinantes -->
### Questão 30
Na implementação de um algoritmo de criptografia matricial de alta segurança, utilizam-se duas matrizes inversíveis $A$ e $B$, ambas quadradas de ordem 3. Testes preliminares de integridade acusaram que $\det(A) = 3$ e $\det(B) = -2$. No procedimento de derivação da chave simétrica mestra, o processador criptográfico necessita calcular o determinante da matriz composta:
$$M = 2A \cdot B^2 \cdot (A^t)^{-1}$$
Aplicando o Teorema de Binet ($\det(XY) = \det(X) \cdot \det(Y)$) e as propriedades formais de determinantes para matrizes de ordem 3 ($\det(kA) = k^3 \det(A)$, $\det(A^t) = \det(A)$ e $\det(A^{-1}) = \frac{1}{\det(A)}$), o determinante de $M$ é igual a:

a) 8
b) 16
c) -32
d) 24
e) 32

<!-- id: q31 | tipo: multipla-escolha | habilidade: EM13MAT301 | dificuldade: intermediario | objeto: matrizes-e-determinantes -->
### Questão 31
Um cientista de dados inspeciona a propagação de operações elementares sobre matrizes no treinamento de redes neurais. Uma matriz inicial $A$ de ordem 3 possui determinante conhecido $\det(A) = -5$. Sobre essa matriz $A$, são aplicadas sequencialmente as seguintes transformações:
1. Permutação entre a primeira e a terceira linhas, gerando a matriz $A_1$.
2. Multiplicação de todos os elementos da segunda linha pelo escalar 4, originando a matriz $A_2$.
3. Transposição da matriz resultante, obtendo-se $A_3 = (A_2)^t$.
4. Multiplicação de toda a matriz $A_3$ pelo escalar $-1$, resultando na matriz final $F = -A_3$.
Considerando rigorosamente as propriedades dos determinantes, o valor de $\det(F)$ é:

a) $60$
b) $20$
c) $-60$
d) $-20$
e) $-5$

<!-- id: q32 | tipo: multipla-escolha | habilidade: EM13MAT301 | dificuldade: intermediario | objeto: matrizes-e-determinantes -->
### Questão 32
Para garantir o sigilo em transmissões táticas de dados militares, pares de coordenadas $(x_1, x_2)$ de um alvo são codificados no vetor coluna $X = \begin{pmatrix} x_1 \\ x_2 \end{pmatrix}$ e cifrados através da multiplicação por uma matriz-chave inversível $K$:
$$Y = K \cdot X, \quad \text{onde} \quad K = \begin{pmatrix} 3 & 5 \\ 1 & 2 \end{pmatrix}$$
Na base de operações, o computador receptor intercepta o vetor cifrado $Y = \begin{pmatrix} 27 \\ 10 \end{pmatrix}$. Para decodificar as coordenadas originais do alvo, o sistema deve computar a matriz inversa $K^{-1} = \frac{1}{\det(K)} \text{adj}(K)$ e efetuar $X = K^{-1} \cdot Y$. A matriz inversa $K^{-1}$ e as coordenadas originais $X$ são dadas por:

a) $K^{-1} = \begin{pmatrix} 2 & 5 \\ 1 & 3 \end{pmatrix}$ e $X = \begin{pmatrix} 3 \\ 4 \end{pmatrix}$.
b) $K^{-1} = \begin{pmatrix} 2 & -5 \\ -1 & 3 \end{pmatrix}$ e $X = \begin{pmatrix} 4 \\ 3 \end{pmatrix}$.
c) $K^{-1} = \begin{pmatrix} -2 & 5 \\ 1 & -3 \end{pmatrix}$ e $X = \begin{pmatrix} 4 \\ 3 \end{pmatrix}$.
d) $K^{-1} = \begin{pmatrix} 3 & -5 \\ -1 & 2 \end{pmatrix}$ e $X = \begin{pmatrix} 2 \\ 5 \end{pmatrix}$.
e) $K^{-1} = \begin{pmatrix} 2 & -5 \\ -1 & 3 \end{pmatrix}$ e $X = \begin{pmatrix} 5 \\ 2 \end{pmatrix}$.

<!-- id: q33 | tipo: multipla-escolha | habilidade: EM13MAT301 | dificuldade: intermediario | objeto: matrizes-e-determinantes -->
### Questão 33
A gerência de logística de uma transportadora multimodal planeja o despacho de cargas em contêineres utilizando duas frotas de caminhões. A quantidade de centenas de viagens realizadas pelas frotas ($x_1, x_2$) relaciona-se ao volume de grãos e de minério movimentados através da equação matricial:
$$A \cdot X = B, \quad \text{onde} \quad A = \begin{pmatrix} 4 & 3 \\ 2 & 2 \end{pmatrix}, \quad X = \begin{pmatrix} x_1 \\ x_2 \end{pmatrix} \quad \text{e} \quad B = \begin{pmatrix} 38 \\ 22 \end{pmatrix}$$
Para isolar o vetor de viagens $X$, utiliza-se a matriz inversa $A^{-1}$, tal que $X = A^{-1} \cdot B$.
O vetor solução $X$ e o determinante da matriz inversa $\det(A^{-1})$ correspondem a:

a) $X = \begin{pmatrix} 10 \\ 12 \end{pmatrix}$ e $\det(A^{-1}) = 1$.
b) $X = \begin{pmatrix} 6 \\ 5 \end{pmatrix}$ e $\det(A^{-1}) = 2$.
c) $X = \begin{pmatrix} 4 \\ 7 \end{pmatrix}$ e $\det(A^{-1}) = 0,5$.
d) $X = \begin{pmatrix} 5 \\ 6 \end{pmatrix}$ e $\det(A^{-1}) = -2$.
e) $X = \begin{pmatrix} 5 \\ 6 \end{pmatrix}$ e $\det(A^{-1}) = 0,5$.

<!-- id: q34 | tipo: multipla-escolha | habilidade: EM13MAT301 | dificuldade: intermediario | objeto: matrizes-e-determinantes -->
### Questão 34
Em um sistema robótico industrial de soldagem de alta precisão, a translação e orientação da garra manipuladora no espaço tridimensional é descrita pela matriz Jacobiana $J$, que é quadrada de ordem 3. Sabe-se que o manipulador está operando longe de configurações singulares e que o determinante da Jacobiana vale $\det(J) = \frac{1}{4}$.
Para sincronizar o controlador em malha fechada que recalcula as velocidades das juntas motoras, o processador executa a inversão matricial e escala o ganho multiplicando por 2, criando a matriz $M = 2 \cdot J^{-1}$.
Com base na teoria de determinantes para matrizes de ordem 3, o determinante $\det(M)$ é exatamente igual a:

a) 16
b) 8
c) 2
d) 32
e) 0,5

<!-- id: q35 | tipo: multipla-escolha | habilidade: EM13MAT301 | dificuldade: intermediario | objeto: matrizes-e-determinantes -->
### Questão 35
Um zootecnista responsável pela formulação nutricional de um plantel agropecuário adquire três insumos proteicos concentrados ($S_1, S_2, S_3$). O preço do quilo de cada insumo em reais é dado, respectivamente, por $x, y$ e $z$. Foram emitidas três notas fiscais relativas a compras de lotes combinados:
- Lote 1: $1\text{ kg de } S_1, 2\text{ kg de } S_2 \text{ e } 1\text{ kg de } S_3$, totalizando 23 reais.
- Lote 2: $2\text{ kg de } S_1, 1\text{ kg de } S_2 \text{ e } 3\text{ kg de } S_3$, totalizando 32 reais.
- Lote 3: $1\text{ kg de } S_1, 3\text{ kg de } S_2 \text{ e } 2\text{ kg de } S_3$, totalizando 37 reais.
Modelando a aquisição pelo sistema linear:
$$\begin{cases} x + 2y + z = 23 \\ 2x + y + 3z = 32 \\ x + 3y + 2z = 37 \end{cases}$$
Resolvendo o sistema por meio da Regra de Cramer, o determinante da matriz principal dos coeficientes ($D$) e o preço por quilo do insumo $S_1$ ($x$) são, respectivamente:

a) $D = 4$ e $x = 3\text{ reais}$.
b) $D = -4$ e $x = 2\text{ reais}$.
c) $D = -4$ e $x = 5\text{ reais}$.
d) $D = -8$ e $x = 2\text{ reais}$.
e) $D = 2$ e $x = 4\text{ reais}$.

<!-- id: q36 | tipo: multipla-escolha | habilidade: EM13MAT301 | dificuldade: intermediario | objeto: matrizes-e-determinantes -->
### Questão 36
Na análise de transitórios em uma malha de circuitos elétricos acoplados com três malhas independentes, as correntes elétricas $i_1, i_2$ e $i_3$ (em ampères) são descritas pelo sistema de equações lineares:
$$\begin{cases} i_1 + 2i_2 - i_3 = 4 \\ 2i_1 + k i_2 + 2i_3 = 6 \\ 3i_1 + 4i_2 + i_3 = 10 \end{cases}$$
Onde $k$ representa a resistência ôhmica ajustável de um reostato. Para que o circuito apresente um regime estacionário estável com correntes elétricas perfeitamente determinadas e exclusivas (isto é, para que o sistema linear seja Possível e Determinado - SPD), a condição matemática necessária e suficiente sobre o parâmetro $k$ é:

a) $k = 2$
b) $k \neq 2$
c) $k \neq -2$
d) $k > 4$
e) $k \neq 8$

<!-- id: q37 | tipo: multipla-escolha | habilidade: EM13MAT301 | dificuldade: intermediario | objeto: matrizes-e-determinantes -->
### Questão 37
Durante a síntese de compostos químicos em um reator industrial contínuo, a dosagem estequiométrica de duas soluções catalisadoras com concentrações $x$ e $y$ (em mol/L) é governada pelo sistema linear de duas equações:
$$\begin{cases} 2x + 6y = 10 \\ 3x + m y = p \end{cases}$$
Onde $m$ e $p$ são constantes operacionais ajustadas pelo operador. Para calibrar o reator, o operador deve conhecer as condições que tornam o sistema Possível e Indeterminado (SPI - infinitas opções de dosagem sem desestabilizar a reação) ou Impossível (SI - parâmetros conflitantes que travam o processo químico).
O sistema será classificado como SPI e SI quando os parâmetros satisfizerem, respectivamente:

a) $m = 6 \text{ e } p = 10$ (para SPI); $m = 6 \text{ e } p \neq 10$ (para SI).
b) $m \neq 9 \text{ e } p = 15$ (para SPI); $m = 9 \text{ e } p = 15$ (para SI).
c) $m = 9 \text{ e } p = 15$ (para SPI); $m = 9 \text{ e } p \neq 15$ (para SI).
d) $m = 9 \text{ e } p = 0$ (para SPI); $m \neq 9 \text{ e } p = 15$ (para SI).
e) $m = 3 \text{ e } p = 5$ (para SPI); $m = 3 \text{ e } p \neq 5$ (para SI).

<!-- id: q38 | tipo: multipla-escolha | habilidade: EM13MAT301 | dificuldade: intermediario | objeto: matrizes-e-determinantes -->
### Questão 38
Uma metalúrgica programa a fabricação balanceada de três eixos usinados ($E_1, E_2, E_3$). O tempo consumido em horas em três tornos de precisão e a capacidade diária instalada de cada torno resultam no sistema linear:
$$\begin{cases} x + y + z = 9 \\ 2x + 3y + z = 20 \\ 3x + y + 4z = 21 \end{cases}$$
Onde $x, y$ e $z$ representam, respectivamente, as quantidades diárias produzidas dos eixos $E_1, E_2$ e $E_3$.
Ao aplicar o método de escalonamento (eliminação gaussiana) sobre a matriz completa do sistema para obter a forma triangular superior escalonada, a produção diária de cada tipo de eixo usinado $(x, y, z)$ é:

a) $x = 2, y = 5, z = 2$.
b) $x = 3, y = 4, z = 2$.
c) $x = 4, y = 3, z = 2$.
d) $x = 1, y = 6, z = 2$.
e) $x = 3, y = 3, z = 3$.

<!-- id: q39 | tipo: multipla-escolha | habilidade: EM13MAT301 | dificuldade: intermediario | objeto: matrizes-e-determinantes -->
### Questão 39
No gerenciamento da distribuição de água em uma cidade inteligente, o fluxo entre reservatórios interligados é descrito pela equação matricial $A X = B$, em que $A$ é uma matriz quadrada $3 \times 3$. Após aplicar operações elementares sobre as linhas da matriz ampliada $M_c = [A | B]$, a equipe de saneamento obteve a matriz escalonada:
$$M_c' = \begin{pmatrix} 1 & 2 & -1 & 5 \\ 0 & 3 & 4 & 1 \\ 0 & 0 & k - 3 & p + 2 \end{pmatrix}$$
Com base no critério de compatibilidade de sistemas lineares por postos de matrizes, que compara a característica (posto) da matriz incompleta $\text{car}(A)$ com a característica da matriz ampliada $\text{car}(M_c)$, assinale a alternativa analiticamente correta:

a) Para quaisquer valores de $k$ e $p$, o sistema é sempre Possível e Determinado (SPD), visto que a matriz já se encontra na forma triangular escalonada.
b) Se $k = 3$ e $p = -2$, o sistema é Impossível (SI), pois a terceira linha se anula completamente, impedindo a determinação das vazões.
c) Se $k \neq 3$, o sistema é Impossível (SI) independentemente do valor de $p$, pois a característica da matriz incompleta diverge da matriz completa.
d) Se $k = 3$ e $p \neq -2$, o sistema é Possível e Determinado (SPD), pois o termo independente assegura solução única para a terceira variável.
e) Se $k = 3$ e $p = -2$, o sistema é Possível e Indeterminado (SPI), pois $\text{car}(A) = \text{car}(M_c) = 2$, sendo menor que o número de incógnitas $n = 3$.

<!-- id: q40 | tipo: multipla-escolha | habilidade: EM13MAT301 | dificuldade: intermediario | objeto: matrizes-e-determinantes -->
### Questão 40
No planejamento macroeconômico regional de um polo de desenvolvimento, a demanda externa e o equilíbrio de produção de dois setores produtivos (Indústria e Serviços) são interligados pelo modelo aberto de Leontief:
$$(I_2 - A) \cdot X = D$$
Onde $I_2$ é a matriz identidade de ordem 2, $A = \begin{pmatrix} 0,2 & 0,4 \\ 0,1 & 0,3 \end{pmatrix}$ é a matriz de consumo intermediário intersetorial, $X = \begin{pmatrix} x_1 \\ x_2 \end{pmatrix}$ é o vetor de produção bruta setorial e $D = \begin{pmatrix} 44 \\ 53 \end{pmatrix}$ é a matriz de demanda final líquida (ambos expressos em milhões de reais).
Para que o equilíbrio setorial seja atingido, calcula-se a matriz de Leontief $M = I_2 - A$, seu determinante e sua inversa $M^{-1}$, isolando-se a produção $X = M^{-1} \cdot D$.
O determinante da matriz de Leontief $\det(I_2 - A)$ e os volumes de produção bruta $x_1$ e $x_2$ (em milhões de reais) são, respectivamente:

a) $\det(I_2 - A) = 0,48$; $x_1 = 90\text{ milhões de reais}$ e $x_2 = 100\text{ milhões de reais}$.
b) $\det(I_2 - A) = 0,60$; $x_1 = 120\text{ milhões de reais}$ e $x_2 = 80\text{ milhões de reais}$.
c) $\det(I_2 - A) = 0,52$; $x_1 = 100\text{ milhões de reais}$ e $x_2 = 90\text{ milhões de reais}$.
d) $\det(I_2 - A) = 0,52$; $x_1 = 80\text{ milhões de reais}$ e $x_2 = 110\text{ milhões de reais}$.
e) $\det(I_2 - A) = 0,56$; $x_1 = 100\text{ milhões de reais}$ e $x_2 = 90\text{ milhões de reais}$.

## Gabaritos e Resoluções (Intermediário)

**Questão 21**
**Gabarito:** b
**Resolução:** 
1. Condição de existência da multiplicação de matrizes: O produto $C = A \cdot B$ é possível porque o número de colunas de $A$ ($4$) coincide exatamente com o número de linhas de $B$ ($4$). Como $A$ possui dimensão $3 \times 4$ e $B$ possui dimensão $4 \times 2$, a matriz produto $C$ possui dimensão $3 \times 2$.
2. Cálculo do elemento $c_{12}$ de $C$: Multiplica-se a primeira linha de $A$ pela segunda coluna de $B$:
$$c_{12} = a_{11}b_{12} + a_{12}b_{22} + a_{13}b_{32} + a_{14}b_{42}$$
$$c_{12} = 10 \cdot 1 + 20 \cdot 3 + 0 \cdot 0 + 30 \cdot 2 = 10 + 60 + 0 + 60 = 130\text{ unidades}.$$
3. Dimensão do produto $C \cdot V$: Sendo $C$ uma matriz de dimensão $3 \times 2$ e $V$ uma matriz coluna de dimensão $2 \times 1$, o número de colunas de $C$ coincide com o número de linhas de $V$. A matriz resultante $C \cdot V$ tem dimensão $(3 \times 2) \cdot (2 \times 1) = 3 \times 1$.

**Questão 22**
**Gabarito:** e
**Resolução:** 
1. Cálculo do produto $AB$:
$$AB = \begin{pmatrix} 1 & 2 \\ 0 & 3 \end{pmatrix} \begin{pmatrix} 2 & -1 \\ 1 & 4 \end{pmatrix} = \begin{pmatrix} 1(2) + 2(1) & 1(-1) + 2(4) \\ 0(2) + 3(1) & 0(-1) + 3(4) \end{pmatrix} = \begin{pmatrix} 2 + 2 & -1 + 8 \\ 0 + 3 & 0 + 12 \end{pmatrix} = \begin{pmatrix} 4 & 7 \\ 3 & 12 \end{pmatrix}$$
2. Cálculo do produto $BA$:
$$BA = \begin{pmatrix} 2 & -1 \\ 1 & 4 \end{pmatrix} \begin{pmatrix} 1 & 2 \\ 0 & 3 \end{pmatrix} = \begin{pmatrix} 2(1) + (-1)(0) & 2(2) + (-1)(3) \\ 1(1) + 4(0) & 1(2) + 4(3) \end{pmatrix} = \begin{pmatrix} 2 + 0 & 4 - 3 \\ 1 + 0 & 2 + 12 \end{pmatrix} = \begin{pmatrix} 2 & 1 \\ 1 & 14 \end{pmatrix}$$
3. Cálculo do comutador $[A, B] = AB - BA$:
$$[A, B] = \begin{pmatrix} 4 & 7 \\ 3 & 12 \end{pmatrix} - \begin{pmatrix} 2 & 1 \\ 1 & 14 \end{pmatrix} = \begin{pmatrix} 4 - 2 & 7 - 1 \\ 3 - 1 & 12 - 14 \end{pmatrix} = \begin{pmatrix} 2 & 6 \\ 2 & -2 \end{pmatrix}$$
Como $[A, B] \neq 0_{2 \times 2}$, confirma-se a não-comutatividade das matrizes.

**Questão 23**
**Gabarito:** b
**Resolução:** 
1. Uma matriz é simétrica se, e somente se, coincide com a sua transposta ($S = S^t$), o que implica $s_{ij} = s_{ji}$ para todos os pares de índices:
- Para a posição $(1, 2)$ e $(2, 1)$: $2x - y = 5$ (Equação 1).
- Para a posição $(1, 3)$ e $(3, 1)$: $8 = z + 2 \implies z = 8 - 2 = 6$.
- Para a posição $(2, 3)$ e $(3, 2)$: $x + 3y = 13$ (Equação 2).
2. Resolvendo o sistema linear entre as Equações 1 e 2:
Da Equação 1, isolamos $y$: $y = 2x - 5$.
Substituindo na Equação 2:
$$x + 3(2x - 5) = 13 \implies x + 6x - 15 = 13 \implies 7x = 28 \implies x = 4.$$
Substituindo $x = 4$ na expressão de $y$:
$$y = 2(4) - 5 = 8 - 5 = 3.$$
3. A soma das grandezas é:
$$x + y + z = 4 + 3 + 6 = 13.$$

**Questão 24**
**Gabarito:** e
**Resolução:** 
1. Por definição de matriz antissimétrica ($W = -W^t$), temos $w_{ij} = -w_{ji}$ e, especificamente na diagonal principal, $w_{ii} = -w_{ii} \implies 2w_{ii} = 0 \implies w_{ii} = 0$.
2. Determinando os coeficientes:
- Elemento $w_{11}$: $a - 2 = 0 \implies a = 2$.
- Elementos $w_{13}$ e $w_{31}$: $w_{13} = -w_{31} \implies 2b + 4 = -8 \implies 2b = -12 \implies b = -6$.
- Elementos $w_{23}$ e $w_{32}$: $w_{23} = -w_{32} \implies -5 = -(c - 1) \implies c - 1 = 5 \implies c = 6$.
3. Propriedade do determinante de matriz antissimétrica de ordem ímpar: Para qualquer matriz quadrada antissimétrica de ordem $n$, temos $\det(W) = \det(-W^t) = (-1)^n \det(W^t) = (-1)^n \det(W)$. Sendo $n = 3$ (ímpar), temos $\det(W) = -\det(W) \implies 2\det(W) = 0 \implies \det(W) = 0$.

**Questão 25**
**Gabarito:** a
**Resolução:** 
1. Pelo propriedade matricial em que toda matriz anula seu polinômio característico, toda matriz quadrada anula seu próprio polinômio característico: $P(A) = A^2 - 5A + 6I_2 = 0_{2 \times 2}$.
2. Reescrevendo a expressão $M = A^2 - 5A + 7I_2$:
$$M = (A^2 - 5A + 6I_2) + I_2 = 0_{2 \times 2} + I_2 = I_2 = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}$$
3. Verificação por cálculo matricial direto:
$$A^2 = \begin{pmatrix} 2 & 1 \\ 0 & 3 \end{pmatrix} \begin{pmatrix} 2 & 1 \\ 0 & 3 \end{pmatrix} = \begin{pmatrix} 4 & 2 + 3 \\ 0 & 9 \end{pmatrix} = \begin{pmatrix} 4 & 5 \\ 0 & 9 \end{pmatrix}$$
$$5A = \begin{pmatrix} 10 & 5 \\ 0 & 15 \end{pmatrix} \quad \text{e} \quad 7I_2 = \begin{pmatrix} 7 & 0 \\ 0 & 7 \end{pmatrix}$$
$$M = \begin{pmatrix} 4 & 5 \\ 0 & 9 \end{pmatrix} - \begin{pmatrix} 10 & 5 \\ 0 & 15 \end{pmatrix} + \begin{pmatrix} 7 & 0 \\ 0 & 7 \end{pmatrix} = \begin{pmatrix} 4 - 10 + 7 & 5 - 5 + 0 \\ 0 - 0 + 0 & 9 - 15 + 7 \end{pmatrix} = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}.$$

**Questão 26**
**Gabarito:** b
**Resolução:** 
1. Três pontos $P_1(1, 2)$, $P_2(4, 8)$ e $P_3(7, k)$ são colineares se, e somente se, o determinante da matriz de suas coordenadas homogêneas for igual a zero: $\det(M) = 0$.
2. Aplicando a Regra de Sarrus para o cálculo de $\det(M)$:
$$\det(M) = \begin{vmatrix} 1 & 2 & 1 \\ 4 & 8 & 1 \\ 7 & k & 1 \end{vmatrix}$$
Soma dos produtos das diagonais principais:
$$1 \cdot 8 \cdot 1 + 2 \cdot 1 \cdot 7 + 1 \cdot 4 \cdot k = 8 + 14 + 4k = 22 + 4k$$
Soma dos produtos das diagonais secundárias:
$$1 \cdot 8 \cdot 7 + 1 \cdot 1 \cdot k + 2 \cdot 4 \cdot 1 = 56 + k + 8 = 64 + k$$
3. Calculando a diferença entre as diagonais:
$$\det(M) = (22 + 4k) - (64 + k) = 3k - 42$$
4. Igualando a zero para obter o alinhamento:
$$3k - 42 = 0 \implies 3k = 42 \implies k = 14.$$

**Questão 27**
**Gabarito:** a
**Resolução:** 
1. Escolhe-se a terceira linha de $T$, pois ela contém três elementos nulos: $a_{31} = 0, a_{32} = 5, a_{33} = 0, a_{34} = 0$.
2. Pelo Teorema de Laplace, o determinante é a soma dos produtos dos elementos dessa linha pelos seus respectivos cofatores:
$$\det(T) = a_{31}A_{31} + a_{32}A_{32} + a_{33}A_{33} + a_{34}A_{34} = 5 \cdot A_{32}$$
3. O cofator $A_{32}$ é dado por:
$$A_{32} = (-1)^{3+2} D_{32} = (-1)^5 D_{32} = -D_{32}$$
Onde $D_{32}$ é o determinante da submatriz obtida ao remover a 3ª linha e a 2ª coluna de $T$:
$$D_{32} = \begin{vmatrix} 2 & -1 & 3 \\ 1 & 0 & 2 \\ -2 & 1 & 4 \end{vmatrix}$$
4. Calculando $D_{32}$ pela Regra de Sarrus:
Diagonais principais: $2 \cdot 0 \cdot 4 + (-1) \cdot 2 \cdot (-2) + 3 \cdot 1 \cdot 1 = 0 + 4 + 3 = 7$.
Diagonais secundárias: $3 \cdot 0 \cdot (-2) + 2 \cdot 2 \cdot 1 + (-1) \cdot 1 \cdot 4 = 0 + 4 - 4 = 0$.
Portanto, $D_{32} = 7 - 0 = 7$.
5. Substituindo no determinante de $T$:
$$\det(T) = 5 \cdot (-D_{32}) = 5 \cdot (-7) = -35.$$

**Questão 28**
**Gabarito:** d
**Resolução:** 
1. Propriedade da multiplicação de uma matriz quadrada por um escalar: Para uma matriz $X$ de ordem $n$ e uma constante real $k$, tem-se $\det(kX) = k^n \det(X)$, pois a constante $k$ multiplica todas as $n$ filas da matriz.
2. Para a matriz tridimensional $A$ de ordem $n = 3$, com $\det(A) = 4$ e escalar $k = 3$:
$$\det(3A) = 3^3 \cdot \det(A) = 27 \cdot 4 = 108.$$
3. Para a matriz bidimensional $M$ de ordem $n = 2$, com $\det(M) = 5$ e escalar $c = -2$:
$$\det(-2M) = (-2)^2 \cdot \det(M) = 4 \cdot 5 = 20.$$

**Questão 29**
**Gabarito:** e
**Resolução:** 
1. Uma matriz quadrada tem determinante nulo se, e somente se, uma de suas linhas puder ser expressa como combinação linear de outras linhas paralelas.
2. Seja $L_3 = \alpha L_1 + \beta L_2$:
Para a coluna 1: $2\alpha + 3\beta = 7$.
Para a coluna 2: $\alpha - \beta = 1 \implies \alpha = \beta + 1$.
Substituindo na primeira equação:
$$2(\beta + 1) + 3\beta = 7 \implies 5\beta + 2 = 7 \implies 5\beta = 5 \implies \beta = 1.$$
Logo, $\alpha = 1 + 1 = 2$.
Para a coluna 3: $k = 2(4) + 1(1) = 8 + 1 = 9$.
3. Verificação pelo determinante direto via Regra de Sarrus:
$$\det(H) = 2(-k - 1) - 1(3k - 7) + 4(3 - (-7)) = -2k - 2 - 3k + 7 + 40 = -5k + 45$$
Fazendo $\det(H) = 0$:
$$-5k + 45 = 0 \implies 5k = 45 \implies k = 9.$$

**Questão 30**
**Gabarito:** e
**Resolução:** 
1. Pelo Teorema de Binet, o determinante do produto é o produto dos determinantes:
$$\det(M) = \det(2A \cdot B^2 \cdot (A^t)^{-1}) = \det(2A) \cdot \det(B^2) \cdot \det((A^t)^{-1})$$
2. Avaliando cada fator para a ordem $n = 3$:
- $\det(2A) = 2^3 \det(A) = 8 \cdot 3 = 24$.
- $\det(B^2) = (\det(B))^2 = (-2)^2 = 4$.
- $\det((A^t)^{-1}) = \frac{1}{\det(A^t)} = \frac{1}{\det(A)} = \frac{1}{3}$.
3. Efetuando o produto dos termos:
$$\det(M) = 24 \cdot 4 \cdot \frac{1}{3} = \frac{96}{3} = 32.$$

**Questão 31**
**Gabarito:** d
**Resolução:** 
1. Efeito da troca de duas linhas: Permutar a 1ª e a 3ª linhas inverte o sinal do determinante:
$$\det(A_1) = -\det(A) = -(-5) = 5.$$
2. Efeito da multiplicação de UMA única linha por escalar: Multiplicar a 2ª linha por 4 multiplica o determinante por 4:
$$\det(A_2) = 4 \cdot \det(A_1) = 4 \cdot 5 = 20.$$
3. Efeito da transposição: A transposta de uma matriz preserva integralmente seu determinante:
$$\det(A_3) = \det((A_2)^t) = \det(A_2) = 20.$$
4. Efeito da multiplicação de TODA a matriz pelo escalar $-1$: Como $A_3$ tem ordem $n = 3$, multiplicar a matriz inteira por $-1$ eleva o escalar à 3ª potência:
$$\det(F) = \det(-A_3) = (-1)^3 \det(A_3) = -1 \cdot 20 = -20.$$

**Questão 32**
**Gabarito:** b
**Resolução:** 
1. Cálculo do determinante de $K$:
$$\det(K) = (3)(2) - (5)(1) = 6 - 5 = 1 \neq 0$$
Como $\det(K) \neq 0$, a matriz admite inversa.
2. Matriz dos cofatores $\bar{K}$ e matriz adjunta $\text{adj}(K)$:
$$C_{11} = 2, \quad C_{12} = -1, \quad C_{21} = -5, \quad C_{22} = 3$$
$$\bar{K} = \begin{pmatrix} 2 & -1 \\ -5 & 3 \end{pmatrix} \implies \text{adj}(K) = (\bar{K})^t = \begin{pmatrix} 2 & -5 \\ -1 & 3 \end{pmatrix}$$
Logo, a matriz inversa é:
$$K^{-1} = \frac{1}{\det(K)} \text{adj}(K) = \frac{1}{1} \begin{pmatrix} 2 & -5 \\ -1 & 3 \end{pmatrix} = \begin{pmatrix} 2 & -5 \\ -1 & 3 \end{pmatrix}$$
3. Decodificação do vetor original $X = K^{-1} \cdot Y$:
$$X = \begin{pmatrix} 2 & -5 \\ -1 & 3 \end{pmatrix} \begin{pmatrix} 27 \\ 10 \end{pmatrix} = \begin{pmatrix} 2(27) - 5(10) \\ -1(27) + 3(10) \end{pmatrix} = \begin{pmatrix} 54 - 50 \\ -27 + 30 \end{pmatrix} = \begin{pmatrix} 4 \\ 3 \end{pmatrix}.$$

**Questão 33**
**Gabarito:** e
**Resolução:** 
1. Cálculo do determinante de $A$:
$$\det(A) = (4)(2) - (3)(2) = 8 - 6 = 2$$
2. Determinante da matriz inversa:
$$\det(A^{-1}) = \frac{1}{\det(A)} = \frac{1}{2} = 0,5.$$
3. Determinação da matriz inversa $A^{-1}$:
$$\text{adj}(A) = \begin{pmatrix} 2 & -3 \\ -2 & 4 \end{pmatrix} \implies A^{-1} = \frac{1}{2} \begin{pmatrix} 2 & -3 \\ -2 & 4 \end{pmatrix}$$
4. Cálculo do vetor de viagens $X = A^{-1} \cdot B$:
$$X = \frac{1}{2} \begin{pmatrix} 2 & -3 \\ -2 & 4 \end{pmatrix} \begin{pmatrix} 38 \\ 22 \end{pmatrix} = \frac{1}{2} \begin{pmatrix} 2(38) - 3(22) \\ -2(38) + 4(22) \end{pmatrix} = \frac{1}{2} \begin{pmatrix} 76 - 66 \\ -76 + 88 \end{pmatrix} = \frac{1}{2} \begin{pmatrix} 10 \\ 12 \end{pmatrix} = \begin{pmatrix} 5 \\ 6 \end{pmatrix}.$$

**Questão 34**
**Gabarito:** d
**Resolução:** 
1. Pela propriedade do determinante da matriz inversa, temos:
$$\det(J^{-1}) = \frac{1}{\det(J)} = \frac{1}{1/4} = 4.$$
2. A matriz $M$ é obtida multiplicando todos os elementos da matriz $J^{-1}$ pelo escalar $2$. Sendo $J$ (e consequentemente $J^{-1}$) de ordem $n = 3$, aplicamos a propriedade de multiplicação por escalar:
$$\det(M) = \det(2 \cdot J^{-1}) = 2^3 \cdot \det(J^{-1}) = 8 \cdot 4 = 32.$$

**Questão 35**
**Gabarito:** b
**Resolução:** 
1. Montagem da matriz dos coeficientes e cálculo do determinante principal $D$ por Sarrus:
$$D = \begin{vmatrix} 1 & 2 & 1 \\ 2 & 1 & 3 \\ 1 & 3 & 2 \end{vmatrix}$$
Diagonais principais: $1(1)(2) + 2(3)(1) + 1(2)(3) = 2 + 6 + 6 = 14$.
Diagonais secundárias: $1(1)(1) + 2(2)(2) + 1(3)(3) = 1 + 8 + 9 = 18$.
$$D = 14 - 18 = -4 \neq 0$$
Como $D \neq 0$, o sistema é Possível e Determinado (SPD).
2. Cálculo de $D_x$ substituindo a primeira coluna pela coluna dos termos independentes:
$$D_x = \begin{vmatrix} 23 & 2 & 1 \\ 32 & 1 & 3 \\ 37 & 3 & 2 \end{vmatrix}$$
Diagonais principais: $23(1)(2) + 2(3)(37) + 1(32)(3) = 46 + 222 + 96 = 364$.
Diagonais secundárias: $1(1)(37) + 23(3)(3) + 2(32)(2) = 37 + 207 + 128 = 372$.
$$D_x = 364 - 372 = -8.$$
3. Pela Regra de Cramer:
$$x = \frac{D_x}{D} = \frac{-8}{-4} = 2\text{ reais}.$$

**Questão 36**
**Gabarito:** b
**Resolução:** 
1. Um sistema linear quadrado admite solução única (é Possível e Determinado - SPD) se, e somente se, o determinante de sua matriz de coeficientes for não-nulo ($D \neq 0$).
2. Matriz dos coeficientes e cálculo de $D$ via Regra de Sarrus:
$$D = \begin{vmatrix} 1 & 2 & -1 \\ 2 & k & 2 \\ 3 & 4 & 1 \end{vmatrix}$$
Diagonais principais: $1(k)(1) + 2(2)(3) + (-1)(2)(4) = k + 12 - 8 = k + 4$.
Diagonais secundárias: $(-1)(k)(3) + 1(2)(4) + 2(2)(1) = -3k + 8 + 4 = -3k + 12$.
3. Subtraindo os termos:
$$D = (k + 4) - (-3k + 12) = k + 4 + 3k - 12 = 4k - 8$$
4. Impondo a condição de determinante não-nulo:
$$4k - 8 \neq 0 \implies 4k \neq 8 \implies k \neq 2.$$

**Questão 37**
**Gabarito:** c
**Resolução:** 
1. Comparação entre os coeficientes das equações do sistema:
$$\begin{cases} 2x + 6y = 10 \\ 3x + m y = p \end{cases}$$
2. Razão entre os coeficientes das variáveis $x$ e $y$:
Para que as equações sejam paralelas ou coincidentes, devemos ter:
$$\frac{2}{3} = \frac{6}{m} \implies 2m = 18 \implies m = 9.$$
3. Análise dos termos independentes:
- Caso SPI (Sistema Possível e Indeterminado): As equações devem ser proporcionais (retas coincidentes). Assim:
$$\frac{2}{3} = \frac{10}{p} \implies 2p = 30 \implies p = 15.$$
Portanto, para $m = 9$ e $p = 15$, o sistema é SPI.
- Caso SI (Sistema Impossível): As retas devem ser paralelas distintas (coeficientes proporcionais e termos independentes não-proporcionais):
$$m = 9 \quad \text{e} \quad p \neq 15.$$

**Questão 38**
**Gabarito:** b
**Resolução:** 
1. Montagem da matriz aumentada do sistema:
$$\left(\begin{array}{ccc|c} 1 & 1 & 1 & 9 \\ 2 & 3 & 1 & 20 \\ 3 & 1 & 4 & 21 \end{array}\right)$$
2. Eliminação dos coeficientes abaixo do pivô da primeira coluna:
- $L_2 \leftarrow L_2 - 2L_1$:
$$L_2 = (2 - 2, \; 3 - 2, \; 1 - 2 \;|\; 20 - 18) = (0, \; 1, \; -1 \;|\; 2)$$
- $L_3 \leftarrow L_3 - 3L_1$:
$$L_3 = (3 - 3, \; 1 - 3, \; 4 - 3 \;|\; 21 - 27) = (0, \; -2, \; 1 \;|\; -6)$$
3. Eliminação na segunda coluna:
- $L_3 \leftarrow L_3 + 2L_2$:
$$L_3 = (0 + 0, \; -2 + 2, \; 1 - 2 \;|\; -6 + 4) = (0, \; 0, \; -1 \;|\; -2)$$
4. Retrossubstituição:
- Da linha 3: $-z = -2 \implies z = 2$.
- Da linha 2: $y - z = 2 \implies y - 2 = 2 \implies y = 4$.
- Da linha 1: $x + y + z = 9 \implies x + 4 + 2 = 9 \implies x = 3$.
Portanto, o conjunto solução é $x = 3, y = 4, z = 2$.

**Questão 39**
**Gabarito:** e
**Resolução:** 
1. De acordo com o critério de compatibilidade de sistemas lineares por postos de matrizes, a solubilidade de um sistema linear depende do posto ou característica da matriz incompleta $\text{car}(A)$ e da matriz ampliada $\text{car}(M_c)$, que correspondem ao número de linhas não-nulas após o escalonamento.
2. Analisando a última linha da matriz escalonada:
$$(0, \; 0, \; k - 3 \;|\; p + 2)$$
- Se $k = 3$ e $p = -2$, a linha torna-se $(0, 0, 0 \mid 0)$. Dessa forma, temos $\text{car}(A) = 2$ e $\text{car}(M_c) = 2$. Como $\text{car}(A) = \text{car}(M_c) = 2 < 3$ (número de incógnitas), o sistema é compatível, porém indeterminado (SPI), apresentando grau de liberdade $3 - 2 = 1$.
- Se $k = 3$ e $p \neq -2$, a linha torna-se $(0, 0, 0 \mid \neq 0)$, gerando $\text{car}(A) = 2 \neq \text{car}(M_c) = 3$, o que configura um sistema impossível (SI).
- Se $k \neq 3$, $\text{car}(A) = \text{car}(M_c) = 3 = n$, tornando o sistema SPD.

**Questão 40**
**Gabarito:** d
**Resolução:** 
1. Cálculo da matriz de Leontief $M = I_2 - A$:
$$M = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix} - \begin{pmatrix} 0,2 & 0,4 \\ 0,1 & 0,3 \end{pmatrix} = \begin{pmatrix} 0,8 & -0,4 \\ -0,1 & 0,7 \end{pmatrix}$$
2. Cálculo do determinante de $M$:
$$\det(M) = (0,8)(0,7) - (-0,4)(-0,1) = 0,56 - 0,04 = 0,52$$
3. Determinação da matriz inversa $M^{-1}$:
$$\text{adj}(M) = \begin{pmatrix} 0,7 & 0,4 \\ 0,1 & 0,8 \end{pmatrix}$$
$$M^{-1} = \frac{1}{0,52} \begin{pmatrix} 0,7 & 0,4 \\ 0,1 & 0,8 \end{pmatrix} = \frac{1}{52} \begin{pmatrix} 70 & 40 \\ 10 & 80 \end{pmatrix}$$
4. Cálculo da produção bruta setorial $X = M^{-1} \cdot D$:
$$X = \frac{1}{52} \begin{pmatrix} 70 & 40 \\ 10 & 80 \end{pmatrix} \begin{pmatrix} 44 \\ 53 \end{pmatrix}$$
- Para a primeira linha:
$$x_1 = \frac{70(44) + 40(53)}{52} = \frac{3080 + 2120}{52} = \frac{5200}{52} = 100\text{ milhões de reais}.$$
- Para a segunda linha:
$$x_2 = \frac{10(44) + 80(53)}{52} = \frac{440 + 4240}{52} = \frac{4680}{52} = 90\text{ milhões de reais}.$$
Portanto, $\det(I_2 - A) = 0,52$, com produções de $100\text{ milhões de reais}$ e $90\text{ milhões de reais}$.

## Nível Difícil<!-- id: q41 | tipo: multipla-escolha | habilidade: EM13MAT302 | dificuldade: dificil | objeto: matrizes-e-determinantes -->
### Questão 41
Um laboratório de robótica modela a cinemática inversa de um atuador tridimensional cuja matriz de acoplamento linear $M$ é dada por:
$$M = \begin{pmatrix} 1 & 2 & 0 \\ 0 & 1 & 1 \\ 2 & 0 & 1 \end{pmatrix}$$
Para determinar o controle de torque das juntas, os engenheiros calculam a matriz inversa $M^{-1}$ por meio da matriz adjunta $\text{adj}(M)$, sabendo que $M^{-1} = \frac{1}{\det(M)} \cdot \text{adj}(M)$. O elemento situado na 3ª linha e 2ª coluna da matriz inversa $M^{-1}$ é igual a:

a) $-\frac{4}{5}$
b) $\frac{4}{5}$
c) $\frac{2}{5}$
d) $-\frac{2}{5}$
e) $\frac{1}{5}$

<!-- id: q42 | tipo: multipla-escolha | habilidade: EM13MAT302 | dificuldade: dificil | objeto: matrizes-e-determinantes -->
### Questão 42
No processamento digital de sinais em arranjos de sensores acústicos, opera-se com uma matriz real quadrada $A$ de ordem $3 \times 3$ com determinante $\det(A) = -3$. Sabendo que a matriz adjunta satisfaz à identidade fundamental $A \cdot \text{adj}(A) = \det(A) \cdot I_3$, os engenheiros necessitam calcular o determinante da matriz escalonada $B = 2 \cdot \text{adj}(A)$. O valor numérico de $\det(B)$ é igual a:

a) $18$
b) $72$
c) $54$
d) $-72$
e) $-24$

<!-- id: q43 | tipo: multipla-escolha | habilidade: EM13MAT302 | dificuldade: dificil | objeto: matrizes-e-determinantes -->
### Questão 43
Um sistema computacional de dinâmica de fluidos gera a matriz de sensibilidade $D$ de ordem $4 \times 4$:
$$D = \begin{pmatrix} 1 & 2 & 1 & 3 \\ 2 & 5 & 3 & 7 \\ 1 & 2 & 4 & 5 \\ 3 & 6 & 3 & 11 \end{pmatrix}$$
Para verificar a estabilidade do fluxo turbulento, utiliza-se o Teorema de Jacobi realizando operações elementares sobre as linhas para anular todos os coeficientes abaixo do pivô da primeira coluna e triangularizar a matriz. O valor de $\det(D)$ é igual a:

a) $6$
b) $4$
c) $8$
d) $12$
e) $0$

<!-- id: q44 | tipo: multipla-escolha | habilidade: EM13MAT302 | dificuldade: dificil | objeto: matrizes-e-determinantes -->
### Questão 44
Em um estudo de epidemiologia matemática, a propagação de uma variante viral em quatro instantes temporais distintos $t_1 = 1$, $t_2 = 2$, $t_3 = 3$ e $t_4 = 5$ é sintetizada na matriz de Vandermonde $V$ de ordem $4 \times 4$:
$$V = \begin{pmatrix} 1 & 1 & 1 & 1 \\ 1 & 2 & 3 & 5 \\ 1^2 & 2^2 & 3^2 & 5^2 \\ 1^3 & 2^3 & 3^3 & 5^3 \end{pmatrix}$$
Sabendo que o determinante da matriz de Vandermonde gerada pelos termos $(a_1, a_2, a_3, a_4)$ é dado pelo produto de todas as diferenças $(a_j - a_i)$ com $1 \le i < j \le 4$, o valor de $\det(V)$ é:

a) $24$
b) $36$
c) $72$
d) $60$
e) $48$

<!-- id: q45 | tipo: multipla-escolha | habilidade: EM13MAT302 | dificuldade: dificil | objeto: matrizes-e-determinantes -->
### Questão 45
Um polinômio cúbico $P(t) = c_3 t^3 + c_2 t^2 + c_1 t + c_0$ descreve a altitude de um foguete experimental. Para determinar unicamente seus coeficientes conhecendo as altitudes em quatro instantes $t_1 = 1$, $t_2 = 2$, $t_3 = 3$ e $t_4 > 3$, formula-se o sistema matricial com matriz de coeficientes $V_4$ de ordem $4 \times 4$ do tipo Vandermonde. Se o determinante $\det(V_4)$ é igual a $120$, o instante temporal $t_4$, em segundos, deve ser igual a:

a) $4$ s
b) $5$ s
c) $6$ s
d) $7$ s
e) $8$ s

<!-- id: q46 | tipo: multipla-escolha | habilidade: EM13MAT302 | dificuldade: dificil | objeto: matrizes-e-determinantes -->
### Questão 46
Em uma refinaria sustentável, três unidades produtivas geram vazões diárias de etanol ($x$), biodiesel ($y$) e biogás ($z$), em milhares de metros cúbicos, governadas pelo sistema linear de conservação mássica:
$$\begin{cases} x + 2y - z = 2 \\ 2x - y + z = 3 \\ 3x + y + 2z = 11 \end{cases}$$
Resolvendo o sistema por meio da Regra de Cramer, onde $D$ é o determinante da matriz dos coeficientes e $D_z$ é o determinante da matriz com a coluna dos termos independentes na terceira coluna, o valor da vazão de biogás $z$ é:

a) $1$
b) $3$
c) $2$
d) $4$
e) $5$

<!-- id: q47 | tipo: multipla-escolha | habilidade: EM13MAT302 | dificuldade: dificil | objeto: matrizes-e-determinantes -->
### Questão 47
Na análise modal de vibrações de uma estrutura metálica, os deslocamentos nodais $\mathbf{u} = (x, y, z)^t$ sob frequência crítica satisfazem ao sistema linear homogêneo:
$$\begin{cases} kx + y + 2z = 0 \\ -x + ky - z = 0 \\ x + y + z = 0 \end{cases}$$
Para que a estrutura entre em ressonância mecânica, o sistema deve admitir soluções não triviais (isto é, distintas de $(0,0,0)$). A soma de todos os valores reais de $k$ que garantem essa condição é:

a) $-1$
b) $0$
c) $2$
d) $1$
e) $3$

<!-- id: q48 | tipo: multipla-escolha | habilidade: EM13MAT302 | dificuldade: dificil | objeto: matrizes-e-determinantes -->
### Questão 48
Pesquisadores de um laboratório farmacêutico planejam a síntese de um composto ativo misturando três reagentes cujos volumes $x, y, z$, em mililitros, satisfazem ao sistema linear com parâmetro real $m$:
$$\begin{cases} x + y + z = 4 \\ 2x + 3y + mz = 11 \\ x + 2y + 3z = 7 \end{cases}$$
Para que o processo admita infinitas combinações possíveis dos reagentes (sistema possível e indeterminado - SPI), o parâmetro $m$ deve ser estritamente igual a:

a) $1$
b) $2$
c) $4$
d) $3$
e) $5$

<!-- id: q49 | tipo: multipla-escolha | habilidade: EM13MAT302 | dificuldade: dificil | objeto: matrizes-e-determinantes -->
### Questão 49
Uma rede de telecomunicações com 3 enlaces de transmissão e 4 fluxos de dados multiplexados ($x_1, x_2, x_3, x_4$) é representada pelo sistema linear de conservação de capacidade:
$$\begin{cases} x_1 + 2x_2 - x_3 + 3x_4 = 4 \\ 2x_1 + 4x_2 - x_3 + 5x_4 = 7 \\ 3x_1 + 6x_2 - 2x_3 + 8x_4 = 11 \end{cases}$$
Sejam $p(A)$ a característica (posto) da matriz incompleta dos coeficientes, $p(M_c)$ o posto da matriz completa aumentada e $g = n - p(A)$ o grau de liberdade. De acordo com o critério de compatibilidade de sistemas lineares por postos de matrizes, é correto afirmar que:

a) $p(A) = 3$, $p(M_c) = 3$ e o sistema é SPD com solução única.
b) $p(A) = 2$, $p(M_c) = 3$ e o sistema é impossível (SI).
c) $p(A) = 2$, $p(M_c) = 2$ e o sistema é SPI com 2 graus de liberdade.
d) $p(A) = 3$, $p(M_c) = 4$ e o sistema é impossível (SI).
e) $p(A) = 1$, $p(M_c) = 1$ e o sistema é SPI com 3 graus de liberdade.

<!-- id: q50 | tipo: multipla-escolha | habilidade: EM13MAT302 | dificuldade: dificil | objeto: matrizes-e-determinantes -->
### Questão 50
Um modelo microeconômico de equilíbrio geral intersetorial envolvendo três mercados interligados conduz ao seguinte sistema linear nas variáveis $x, y, z$:
$$\begin{cases} x + 2y - z = 3 \\ 2x + 5y + z = 8 \\ 3x + 7y + az = b \end{cases}$$
Para que a economia alcance infinitos estados de equilíbrio simultâneo (sistema possível e indeterminado - SPI), os parâmetros reais $a$ e $b$ devem satisfazer simultaneamente à condição:

a) $a = 0$ e $b = 11$
b) $a = 0$ e $b \neq 11$
c) $a \neq 0$ e $b = 11$
d) $a = 2$ e $b = 8$
e) $a = -3$ e $b = 9$

<!-- id: q51 | tipo: multipla-escolha | habilidade: EM13MAT302 | dificuldade: dificil | objeto: matrizes-e-determinantes -->
### Questão 51
Na renderização gráfica em tempo real de uma simulação computacional, o vetor bidimensional $P = (2, -1)^t$ de um ponto é transformado sucessivamente por duas rotações planas centradas na origem: a primeira por um ângulo $\theta = \frac{\pi}{3}$ radianos e a segunda por um ângulo $\phi = \frac{\pi}{6}$ radianos. Sabendo que a matriz canônica de rotação de ângulo $\alpha$ é $R(\alpha) = \begin{pmatrix} \cos\alpha & -\sin\alpha \\ \sin\alpha & \cos\alpha \end{pmatrix}$, as novas coordenadas $(x', y')^t$ do ponto após as duas rotações consecutivas são:

a) $(1, 2)$
b) $(-1, 2)$
c) $(2, 1)$
d) $(-2, 1)$
e) $(1, -2)$

<!-- id: q52 | tipo: multipla-escolha | habilidade: EM13MAT302 | dificuldade: dificil | objeto: matrizes-e-determinantes -->
### Questão 52
No método criptográfico de Hill, pares de letras são mapeados nos inteiros de $0$ a $25$ e cifrados via multiplicação matricial modular $\mathbf{C} \equiv K \cdot \mathbf{P} \pmod{26}$. Para decifrar o criptograma, calcula-se a matriz inversa modular $K^{-1} \equiv (\det K)^{-1} \cdot \text{adj}(K) \pmod{26}$. Dada a chave de cifragem:
$$K = \begin{pmatrix} 3 & 5 \\ 1 & 2 \end{pmatrix}$$
A matriz de decodificação $K^{-1}$ com todos os seus elementos estritamente representados no conjunto $\{0, 1, 2, \dots, 25\}$ é igual a:

a) $\begin{pmatrix} 3 & 21 \\ 25 & 2 \end{pmatrix}$
b) $\begin{pmatrix} 2 & -5 \\ -1 & 3 \end{pmatrix}$
c) $\begin{pmatrix} 2 & 21 \\ 25 & 3 \end{pmatrix}$
d) $\begin{pmatrix} 25 & 21 \\ 2 & 3 \end{pmatrix}$
e) $\begin{pmatrix} 2 & 5 \\ 1 & 3 \end{pmatrix}$

<!-- id: q53 | tipo: multipla-escolha | habilidade: EM13MAT302 | dificuldade: dificil | objeto: matrizes-e-determinantes -->
### Questão 53
Na mecânica estatística quântica, operadores de projeção são formulados por matrizes reais idempotentes, as quais satisfazem à relação $A^2 = A$. Seja $A$ uma matriz de dimensão $3 \times 3$ com $A \neq I_3$ e $A \neq 0_3$. A respeito dessa matriz e da matriz auxiliar $M = 2I_3 - A$, analise as seguintes afirmativas:
I. O determinante da matriz $A$ é estritamente igual a zero.
II. A matriz $M = 2I_3 - A$ é inversível.
III. O determinante da transposta $A^t$ é igual a 1.
Está correto o que se afirma em:

a) apenas I.
b) apenas II.
c) I, II e III.
d) apenas I e III.
e) apenas I e II.

<!-- id: q54 | tipo: multipla-escolha | habilidade: EM13MAT302 | dificuldade: dificil | objeto: matrizes-e-determinantes -->
### Questão 54
Cientistas de dados modelam redes complexas usando uma matriz de adjacência particionada em blocos triangulares superiores $M$ de dimensão $4 \times 4$:
$$M = \begin{pmatrix} 2 & 3 & 5 & -1 \\ 1 & 4 & 2 & 8 \\ 0 & 0 & 3 & 1 \\ 0 & 0 & 2 & 4 \end{pmatrix}$$
Sabendo que para qualquer matriz particionada da forma $\begin{pmatrix} A & B \\ 0_{2 \times 2} & C \end{pmatrix}$ o determinante é dado pelo produto dos determinantes dos blocos principais $\det(M) = \det(A) \cdot \det(C)$, o valor de $\det(M)$ é:

a) $30$
b) $40$
c) $50$
d) $60$
e) $70$

<!-- id: q55 | tipo: multipla-escolha | habilidade: EM13MAT302 | dificuldade: dificil | objeto: matrizes-e-determinantes -->
### Questão 55
Em um circuito elétrico industrial em corrente contínua constituído por três malhas fechadas, as correntes de malha $i_1, i_2, i_3$, medidas em amperes, satisfazem ao sistema matricial derivado das Leis das Malhas de Kirchhoff:
$$\begin{pmatrix} 5 & -2 & 0 \\ -2 & 6 & -1 \\ 0 & -1 & 4 \end{pmatrix} \begin{pmatrix} i_1 \\ i_2 \\ i_3 \end{pmatrix} = \begin{pmatrix} 6 \\ 5 \\ 10 \end{pmatrix}$$
Aplicando a Regra de Cramer, o valor da corrente elétrica $i_2$ da malha intermediária, em amperes, é igual a:

a) $2\text{ A}$
b) $1\text{ A}$
c) $3\text{ A}$
d) $4\text{ A}$
e) $5\text{ A}$

<!-- id: q56 | tipo: multipla-escolha | habilidade: EM13MAT302 | dificuldade: dificil | objeto: matrizes-e-determinantes -->
### Questão 56
Em engenharia civil, a estabilidade estática de um pilar de sustentação submetido a quatro esforços coplanares requer que os planos associados às equações lineares nas coordenadas espaciais $(x, y, z)$:
$$\begin{cases} x + y + z = 6 \\ 2x - y + z = 3 \\ x + 2y - z = 2 \\ 3x + y + 2z = k \end{cases}$$
concorram em um único ponto geométrico do espaço $\mathbb{R}^3$. Pelo critério de compatibilidade de sistemas lineares por postos de matrizes, para que o sistema de 4 equações e 3 incógnitas seja compatível e determinado, a constante real $k$ deve valer:

a) $11$
b) $9$
c) $10$
d) $8$
e) $12$

<!-- id: q57 | tipo: multipla-escolha | habilidade: EM13MAT302 | dificuldade: dificil | objeto: matrizes-e-determinantes -->
### Questão 57
Um sensor inercial de navegação de um veículo espacial não tripulado opera com a matriz ortogonal de atitude $A$ de ordem $3 \times 3$ dada por:
$$A = \begin{pmatrix} 0 & 1 & 0 \\ 0 & 0 & 1 \\ 1 & 0 & 0 \end{pmatrix}$$
Lembrando que para matrizes ortogonais tem-se $A^{-1} = A^t$. Devido a uma calibração eletrônica de ganho de sinal, define-se a matriz amplificada $M = 2A$. A soma de todos os elementos da matriz inversa $M^{-1}$ é igual a:

a) $0{,}5$
b) $1{,}0$
c) $3{,}0$
d) $1{,}5$
e) $6{,}0$

<!-- id: q58 | tipo: multipla-escolha | habilidade: EM13MAT302 | dificuldade: dificil | objeto: matrizes-e-determinantes -->
### Questão 58
Durante a transmissão segura de dados usando a Cifra de Hill no alfabeto de 26 caracteres ($\mathbb{Z}_{26}$), a garantia de decodificação sem ambiguidades exige que a matriz chave quadrada $K$ possua determinante coprimo com 26, ou seja, $\text{mdc}(\det K, 26) = 1$. Considere a matriz candidata:
$$K = \begin{pmatrix} 5 & x \\ 3 & 4 \end{pmatrix}, \quad x \in \{1, 2, 3, \dots, 25\}$$
Assinale a alternativa que indica um valor ímpar de $x$ para o qual a matriz $K$ NÃO é invertível módulo 26, impossibilitando a decifração da mensagem:

a) $x = 11$
b) $x = 5$
c) $x = 7$
d) $x = 3$
e) $x = 15$

<!-- id: q59 | tipo: multipla-escolha | habilidade: EM13MAT302 | dificuldade: dificil | objeto: matrizes-e-determinantes -->
### Questão 59
Em visão computacional e reconstrução geométrica tridimensional, a projeção ortogonal de coordenadas sobre uma reta diretora orientada pelo vetor unitário $\mathbf{u} = (\cos\alpha, \sin\alpha)^t$ no plano $\mathbb{R}^2$ é realizada pela matriz de projeção $P = \begin{pmatrix} \cos^2\alpha & \cos\alpha\sin\alpha \\ \cos\alpha\sin\alpha & \sin^2\alpha \end{pmatrix}$. Para o ângulo $\alpha = \frac{\pi}{4}$ radianos ($45^\circ$), o traço $\text{tr}(P)$ (soma dos elementos da diagonal principal) e o determinante $\det(P)$ dessa matriz são, respectivamente:

a) $\text{tr}(P) = 2$ e $\det(P) = 0$
b) $\text{tr}(P) = 0$ e $\det(P) = 1$
c) $\text{tr}(P) = 1$ e $\det(P) = 1$
d) $\text{tr}(P) = 1$ e $\det(P) = 0$
e) $\text{tr}(P) = 0$ e $\det(P) = 0$

<!-- id: q60 | tipo: multipla-escolha | habilidade: EM13MAT302 | dificuldade: dificil | objeto: matrizes-e-determinantes -->
### Questão 60
O departamento de trânsito metropolitano monitora o fluxo de veículos em quatro cruzamentos interligados $N_1, N_2, N_3, N_4$. A conservação de fluxo em cada nó (o total que entra é igual ao total que sai) origina o sistema linear nas variáveis de fluxo $(x_1, x_2, x_3, x_4)$, medidas em veículos por minuto:
$$\begin{cases} x_1 - x_2 = 20 \\ x_2 - x_3 = -10 \\ x_3 - x_4 = 15 \\ x_1 - x_4 = 25 \end{cases}$$
Analisando a consistência desse sistema por escalonamento e constatando que ele é Possível e Indeterminado (SPI) com 1 grau de liberdade, se o fluxo do trecho $x_4$ for regulado por semáforos inteligentes em $30$ veículos por minuto, o fluxo resultante no trecho $x_1$ será de:

a) $40$
b) $45$
c) $55$
d) $50$
e) $60$

## Gabaritos e Resoluções (Difícil)

**Questão 41**
**Gabarito:** b
- **Etapa 1:** Pela teoria das matrizes inversas, o elemento da linha 3 e coluna 2 de $M^{-1}$ corresponde a $(M^{-1})_{32} = \frac{1}{\det(M)} \cdot (\text{adj}(M))_{32}$. Como a matriz adjunta é a transposta da matriz dos cofatores, temos $(\text{adj}(M))_{32} = C_{23}$, onde $C_{23} = (-1)^{2+3} \cdot D_{23} = -D_{23}$.
- **Etapa 2:** Calculamos o determinante de $M$ por Sarrus: $\det(M) = (1\cdot 1\cdot 1 + 2\cdot 1\cdot 2 + 0) - (0 + 0 + 0) = 1 + 4 = 5$. O menor complementar $D_{23}$ é o determinante da submatriz obtida removendo a linha 2 e a coluna 3 de $M$: $D_{23} = \det\begin{pmatrix} 1 & 2 \\ 2 & 0 \end{pmatrix} = 1\cdot 0 - 2\cdot 2 = -4$. Logo, o cofator é $C_{23} = -(-4) = 4$. Conclui-se que $(M^{-1})_{32} = \frac{4}{5}$.

**Questão 42**
**Gabarito:** b
- **Etapa 1:** Aplicando o Teorema de Binet à relação $A \cdot \text{adj}(A) = \det(A) \cdot I_n$, temos $\det(A) \cdot \det(\text{adj}(A)) = (\det(A))^n$. Para uma matriz de ordem $n = 3$ com $\det(A) \neq 0$, segue que $\det(\text{adj}(A)) = (\det(A))^{n-1} = (-3)^{3-1} = (-3)^2 = 9$.
- **Etapa 2:** Pela propriedade da multiplicação de uma matriz de ordem $n = 3$ por um escalar real $k = 2$, temos $\det(k \cdot M) = k^n \cdot \det(M)$. Aplicando essa propriedade à matriz $B = 2 \cdot \text{adj}(A)$, obtemos $\det(B) = 2^3 \cdot \det(\text{adj}(A)) = 8 \cdot 9 = 72$.

**Questão 43**
**Gabarito:** a
- **Etapa 1:** Pelo Teorema de Jacobi, o determinante não se altera ao substituirmos uma linha pela soma dela com uma combinação linear de outras linhas paralelas. Aplicamos as transformações elementares sobre as linhas $L_2, L_3, L_4$ usando o pivô $a_{11} = 1$: $L_2 \leftarrow L_2 - 2L_1$, $L_3 \leftarrow L_3 - L_1$ e $L_4 \leftarrow L_4 - 3L_1$.
- **Etapa 2:** Executando as operações: $L_2$ torna-se $(0, 1, 1, 1)$; $L_3$ torna-se $(0, 0, 3, 2)$; e $L_4$ torna-se $(0, 0, 0, 2)$. A matriz resultante é triangular superior com diagonal principal formada pelos elementos $1, 1, 3, 2$. O determinante de uma matriz triangular é o produto dos elementos da diagonal principal: $\det(D) = 1 \cdot 1 \cdot 3 \cdot 2 = 6$.

**Questão 44**
**Gabarito:** e
- **Etapa 1:** A matriz apresentada é a transposta da forma padrão de Vandermonde com geradores $a_1 = 1, a_2 = 2, a_3 = 3, a_4 = 5$. Como $\det(V) = \det(V^t)$, aplica-se a fórmula canônica: $\det(V) = \prod_{1 \le i < j \le 4} (a_j - a_i)$.
- **Etapa 2:** Expandindo o produtório ordenadamente: para $j=2$: $(2 - 1) = 1$; para $j=3$: $(3 - 1)(3 - 2) = 2 \cdot 1 = 2$; para $j=4$: $(5 - 1)(5 - 2)(5 - 3) = 4 \cdot 3 \cdot 2 = 24$. Multiplicando todos os fatores parciais, obtém-se $\det(V) = 1 \cdot 2 \cdot 24 = 48$.

**Questão 45**
**Gabarito:** c
- **Etapa 1:** Pela propriedade das matrizes de Vandermonde com nós $t_1, t_2, t_3, t_4$, temos $\det(V_4) = \det(V_3) \cdot (t_4 - t_1)(t_4 - t_2)(t_4 - t_3)$, onde $V_3$ é a submatriz de Vandermonde associada a $t_1 = 1, t_2 = 2, t_3 = 3$.
- **Etapa 2:** Calculamos $\det(V_3) = (2 - 1)(3 - 1)(3 - 2) = 1 \cdot 2 \cdot 1 = 2$. Da condição fornecida, $\det(V_4) = 2 \cdot (t_4 - 1)(t_4 - 2)(t_4 - 3) = 120 \implies (t_4 - 1)(t_4 - 2)(t_4 - 3) = 60$. Sendo $t_4$ inteiro e testando os fatores consecutivos de $60 = 5 \cdot 4 \cdot 3$, temos $(t_4 - 1) = 5$, o que nos dá $t_4 = 6$ segundos.

**Questão 46**
**Gabarito:** b
- **Etapa 1:** Pela Regra de Cramer, a incógnita $z$ é determinada pela razão $z = \frac{D_z}{D}$, onde $D = \det\begin{pmatrix} 1 & 2 & -1 \\ 2 & -1 & 1 \\ 3 & 1 & 2 \end{pmatrix}$ e $D_z = \det\begin{pmatrix} 1 & 2 & 2 \\ 2 & -1 & 3 \\ 3 & 1 & 11 \end{pmatrix}$.
- **Etapa 2:** Calculando $D$ por Sarrus: $D = (1(-1)2 + 2(1)3 + (-1)2(1)) - ((-1)(-1)3 + 1(1)1 + 2(2)2) = (-2 + 6 - 2) - (3 + 1 + 8) = 2 - 12 = -10$. Calculando $D_z$: $D_z = (1(-1)11 + 2(3)3 + 2(2)1) - (2(-1)3 + 1(3)1 + 2(2)11) = (-11 + 18 + 4) - (-6 + 3 + 44) = 11 - 41 = -30$. Portanto, $z = \frac{-30}{-10} = 3$ milhares de metros cúbicos.

**Questão 47**
**Gabarito:** d
- **Etapa 1:** Um sistema linear homogêneo quadrado admite soluções não triviais (sendo classificado como Possível e Indeterminado) se, e somente se, o determinante da sua matriz de coeficientes $D(k)$ for estritamente nulo ($D(k) = 0$).
- **Etapa 2:** Montamos o determinante da matriz dos coeficientes e aplicamos Sarrus: $D(k) = \det\begin{pmatrix} k & 1 & 2 \\ -1 & k & -1 \\ 1 & 1 & 1 \end{pmatrix} = (k^2 - 1 - 2) - (2k - k - 1) = (k^2 - 3) - (k - 1) = k^2 - k - 2$. Igualando a zero: $k^2 - k - 2 = 0 \implies (k - 2)(k + 1) = 0$, cujas raízes são $k_1 = 2$ e $k_2 = -1$. A soma das raízes é $2 + (-1) = 1$.

**Questão 48**
**Gabarito:** c
- **Etapa 1:** Para que um sistema linear $3 \times 3$ seja SPI, uma condição necessária inicial é que o determinante da matriz dos coeficientes seja nulo ($D = 0$). Em seguida, verifica-se a compatibilidade dos termos independentes por escalonamento.
- **Etapa 2:** Calculando $D = \det\begin{pmatrix} 1 & 1 & 1 \\ 2 & 3 & m \\ 1 & 2 & 3 \end{pmatrix}$ por expansão de Laplace na linha 1: $D = 1(9 - 2m) - 1(6 - m) + 1(4 - 3) = 9 - 2m - 6 + m + 1 = 4 - m$. Logo, $D = 0 \iff m = 4$. Substituindo $m = 4$ nas equações, observa-se que a segunda linha é a soma exata da primeira com a terceira: $(x + y + z) + (x + 2y + 3z) = 2x + 3y + 4z$ e $4 + 7 = 11$. Dessa forma, as equações são perfeitamente consistentes e o sistema possui posto 2 menor que o número de variáveis, sendo SPI para $m = 4$.

**Questão 49**
**Gabarito:** c
- **Etapa 1:** Pelo critério de compatibilidade de sistemas lineares por postos de matrizes, um sistema linear de $n$ variáveis é compatível se $p(A) = p(M_c)$. Se essa característica comum for menor que $n$, o sistema é Possível e Indeterminado (SPI), apresentando grau de liberdade $g = n - p(A)$.
- **Etapa 2:** Aplicando a eliminação gaussiana nas linhas da matriz completa: $L_2 \leftarrow L_2 - 2L_1$ resulta em $(0, 0, 1, -1 \mid -1)$; $L_3 \leftarrow L_3 - 3L_1$ resulta em $(0, 0, 1, -1 \mid -1)$. Fazendo $L_3 \leftarrow L_3 - L_2$, obtemos a linha nula $(0, 0, 0, 0 \mid 0)$. Como restam exatamente 2 linhas não-nulas tanto na matriz incompleta quanto na matriz aumentada, temos $p(A) = 2$ e $p(M_c) = 2$. O número de variáveis é $n = 4$, logo $g = 4 - 2 = 2$ graus de liberdade.

**Questão 50**
**Gabarito:** a
- **Etapa 1:** Realizamos o escalonamento gaussiano da matriz aumentada do sistema por meio de transformações elementares sobre as linhas para obter a forma triangular escalonada e analisar os coeficientes pivotais da última linha.
- **Etapa 2:** Mantemos $L_1: (1, 2, -1 \mid 3)$. Operamos $L_2 \leftarrow L_2 - 2L_1 = (0, 1, 3 \mid 2)$ e $L_3 \leftarrow L_3 - 3L_1 = (0, 1, a+3 \mid b-9)$. Em seguida, operamos $L_3 \leftarrow L_3 - L_2$, resultando em $(0, 0, a \mid b - 11)$. A última equação escalonada é $0x + 0y + az = b - 11$. Para que o sistema seja SPI, a última equação deve reduzir-se a uma identidade nula $0z = 0$, o que exige $a = 0$ e $b - 11 = 0 \implies b = 11$.

**Questão 51**
**Gabarito:** a
- **Etapa 1:** A composição de duas transformações lineares de rotação consecutivas no plano corresponde ao produto de suas matrizes: $R_{total} = R(\phi) \cdot R(\theta) = R(\theta + \phi)$. O ângulo total acumulado é $\alpha = \frac{\pi}{3} + \frac{\pi}{6} = \frac{\pi}{2}$ radianos.
- **Etapa 2:** A matriz de rotação para $\alpha = \frac{\pi}{2}$ é dada por $R(\pi/2) = \begin{pmatrix} \cos(\pi/2) & -\sin(\pi/2) \\ \sin(\pi/2) & \cos(\pi/2) \end{pmatrix} = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$. Multiplicando a matriz pelo vetor coluna $P = \begin{pmatrix} 2 \\ -1 \end{pmatrix}$, obtemos $P' = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix} \begin{pmatrix} 2 \\ -1 \end{pmatrix} = \begin{pmatrix} 0(2) + (-1)(-1) \\ 1(2) + 0(-1) \end{pmatrix} = \begin{pmatrix} 1 \\ 2 \end{pmatrix}$. Portanto, as coordenadas são $(1, 2)$.

**Questão 52**
**Gabarito:** c
- **Etapa 1:** Calculamos o determinante de $K$: $\det(K) = 3(2) - 5(1) = 6 - 5 = 1$. O inverso multiplicativo de 1 módulo 26 é 1, pois $1 \cdot 1 \equiv 1 \pmod{26}$. A matriz adjunta de $K = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$ é $\text{adj}(K) = \begin{pmatrix} d & -b \\ -c & a \end{pmatrix} = \begin{pmatrix} 2 & -5 \\ -1 & 3 \end{pmatrix}$.
- **Etapa 2:** Aplicamos a congruência modular positiva módulo 26 a cada entrada da matriz adjunta: $2 \equiv 2 \pmod{26}$; $-5 \equiv 26 - 5 = 21 \pmod{26}$; $-1 \equiv 26 - 1 = 25 \pmod{26}$; e $3 \equiv 3 \pmod{26}$. Logo, a matriz inversa modular é $K^{-1} = \begin{pmatrix} 2 & 21 \\ 25 & 3 \end{pmatrix}$.

**Questão 53**
**Gabarito:** e
- **Etapa 1:** Pelo Teorema de Binet, $\det(A^2) = (\det A)^2 = \det A \implies \det A(\det A - 1) = 0$. Se $\det A = 1$, a matriz $A$ seria inversível, o que multiplicando $A^2 = A$ por $A^{-1}$ daria $A = I_3$, contradizendo a premissa $A \neq I_3$. Logo, necessariamente $\det(A) = 0$, validando a afirmativa I e invalidando a III (pois $\det A^t = \det A = 0$).
- **Etapa 2:** Para a afirmativa II, suponha por absurdo que $M = 2I_3 - A$ não seja inversível. Existiria um vetor não-nulo $v$ tal que $(2I_3 - A)v = 0 \implies Av = 2v$. Multiplicando à esquerda por $A$: $A^2 v = A(2v) = 2(Av) = 4v$. Contudo, como $A^2 = A$, temos $A^2 v = Av = 2v$. Logo, $4v = 2v \implies 2v = 0 \implies v = 0$, uma contradição. Portanto, $M$ não admite autovalor nulo e é necessariamente inversível. Afirmativas I e II são corretas.

**Questão 54**
**Gabarito:** c
- **Etapa 1:** Identificamos os blocos diagonais de ordem $2 \times 2$: o bloco superior esquerdo é $A = \begin{pmatrix} 2 & 3 \\ 1 & 4 \end{pmatrix}$ e o bloco inferior direito é $C = \begin{pmatrix} 3 & 1 \\ 2 & 4 \end{pmatrix}$, com o bloco inferior esquerdo sendo a matriz nula $0_{2 \times 2}$.
- **Etapa 2:** Calculamos os determinantes individuais de cada bloco $2 \times 2$: $\det(A) = 2(4) - 3(1) = 8 - 3 = 5$ e $\det(C) = 3(4) - 1(2) = 12 - 2 = 10$. Aplicando o teorema para matrizes em blocos triangulares: $\det(M) = \det(A) \cdot \det(C) = 5 \cdot 10 = 50$.

**Questão 55**
**Gabarito:** a
- **Etapa 1:** Pela Regra de Cramer, a corrente da segunda malha é dada por $i_2 = \frac{D_{i_2}}{D}$, onde $D$ é o determinante da matriz dos coeficientes de resistências e $D_{i_2}$ é o determinante obtido substituindo a segunda coluna pelos termos independentes de tensão.
- **Etapa 2:** Calculamos $D$ por Laplace na primeira linha: $D = 5(6\cdot 4 - (-1)(-1)) - (-2)(-2\cdot 4 - 0) + 0 = 5(24 - 1) + 2(-8) = 5(23) - 16 = 115 - 16 = 99$. Para $D_{i_2} = \det\begin{pmatrix} 5 & 6 & 0 \\ -2 & 5 & -1 \\ 0 & 10 & 4 \end{pmatrix}$, expandindo na primeira linha: $5(5\cdot 4 - (-1)10) - 6(-2\cdot 4 - 0) = 5(20 + 10) - 6(-8) = 5(30) + 48 = 150 + 48 = 198$. Logo, $i_2 = \frac{198}{99} = 2\text{ A}$.

**Questão 56**
**Gabarito:** a
- **Etapa 1:** Para um sistema de 4 equações com 3 incógnitas possuir solução única, a matriz incompleta $A$ (dimensão $4 \times 3$) e a matriz completa $M_c$ (dimensão $4 \times 4$) devem ter características iguais a 3: $p(A) = p(M_c) = 3$. Como $M_c$ é quadrada de ordem 4, a condição $p(M_c) = 3 < 4$ requer obrigatoriamente que $\det(M_c) = 0$.
- **Etapa 2:** Resolvendo as três primeiras equações independentes: somando $L_1$ e $L_3$: $2x + 3y = 8$; de $L_2 - L_1$: $x - 2y = -3$. Daqui, $x = 2y - 3 \implies 2(2y - 3) + 3y = 8 \implies 7y = 14 \implies y = 2$, logo $x = 1$ e $z = 6 - (1 + 2) = 3$. O ponto único de interseção é $(1, 2, 3)$. Substituindo esse ponto na quarta equação: $3(1) + 1(2) + 2(3) = 3 + 2 + 6 = 11$. Logo, $k = 11$.

**Questão 57**
**Gabarito:** d
- **Etapa 1:** Pela propriedade da inversão de produto de escalar por matriz, se $M = 2A$, então sua inversa é $M^{-1} = (2A)^{-1} = \frac{1}{2} A^{-1}$. Sendo $A$ uma matriz de permutação cíclica (cujas linhas e colunas formam bases ortonormais), ela é ortogonal, de modo que $A^{-1} = A^t$.
- **Etapa 2:** Obtemos a transposta transpondo linhas em colunas: $A^t = \begin{pmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{pmatrix}$. Multiplicando pelo escalar $\frac{1}{2}$: $M^{-1} = \begin{pmatrix} 0 & 0 & 1/2 \\ 1/2 & 0 & 0 \\ 0 & 1/2 & 0 \end{pmatrix}$. A matriz possui exatamente três elementos iguais a $\frac{1}{2}$ e seis elementos nulos. Portanto, a soma de todos os seus elementos é $\frac{1}{2} + \frac{1}{2} + \frac{1}{2} = \frac{3}{2} = 1{,}5$.

**Questão 58**
**Gabarito:** a
- **Etapa 1:** O determinante da matriz $K$ é dado por $\det(K) = 5(4) - 3x = 20 - 3x$. Para que $K$ não seja invertível módulo 26, $\det(K)$ deve compartilhar um divisor comum maior que 1 com 26, ou seja, $\det(K)$ deve ser múltiplo de 2 ou múltiplo de 13.
- **Etapa 2:** Como todos os valores propostos nas alternativas são ímpares, $-3x$ é ímpar e $20 - 3x$ é ímpar, não podendo ser múltiplo de 2. Testamos a divisibilidade por 13: para $x = 11$, temos $\det(K) = 20 - 3(11) = 20 - 33 = -13$. Como $-13 = (-1) \cdot 13$, temos que $\det(K) \equiv 0 \pmod{13}$. Portanto, $\text{mdc}(-13, 26) = 13 \neq 1$, o que inviabiliza o cálculo do inverso modular e impede a inversão de $K$.

**Questão 59**
**Gabarito:** d
- **Etapa 1:** Substituindo $\alpha = \frac{\pi}{4}$, temos $\cos(\pi/4) = \sin(\pi/4) = \frac{\sqrt{2}}{2}$. As entradas da matriz tornam-se: $\cos^2(\pi/4) = 1/2$, $\sin^2(\pi/4) = 1/2$ e $\cos(\pi/4)\sin(\pi/4) = 1/2$. A matriz de projeção é $P = \begin{pmatrix} 1/2 & 1/2 \\ 1/2 & 1/2 \end{pmatrix}$.
- **Etapa 2:** O traço é a soma dos elementos da diagonal principal: $\text{tr}(P) = \frac{1}{2} + \frac{1}{2} = 1$. O determinante é calculado por $\det(P) = \left(\frac{1}{2}\right)\left(\frac{1}{2}\right) - \left(\frac{1}{2}\right)\left(\frac{1}{2}\right) = \frac{1}{4} - \frac{1}{4} = 0$. Esse resultado reflete geometricamente que a projeção preserva apenas a dimensão da reta (posto 1, traço 1) e colapsa a dimensão ortogonal (determinante nulo).

**Questão 60**
**Gabarito:** c
- **Etapa 1:** Analisando as equações do sistema por substituição retroativa: da terceira equação, expressamos $x_3$ em função de $x_4$: $x_3 = x_4 + 15$. Da segunda equação, $x_2 = x_3 - 10 = (x_4 + 15) - 10 = x_4 + 5$. Da primeira equação, $x_1 = x_2 + 20 = (x_4 + 5) + 20 = x_4 + 25$.
- **Etapa 2:** Verificamos a quarta equação: $x_1 - x_4 = (x_4 + 25) - x_4 = 25$, que é uma identidade idêntica a $25 = 25$, confirmando que a quarta equação é redundante e o sistema possui 1 grau de liberdade parametrizado por $x_4$. Com $x_4 = 30$ veículos por minuto, obtemos diretamente $x_1 = 30 + 25 = 55$ veículos por minuto.

## Referências
- BRASIL. Ministério da Educação. Base Nacional Comum Curricular. Brasília: MEC, 2018.
- IEZZI, Gelson; HAZZAN, Samuel. Fundamentos de Matemática Elementar - Volume 4: Sequências, Matrizes, Determinantes e Sistemas. São Paulo: Atual, 2013.
- DANTE, Luiz Roberto. Matemática: Contexto e Aplicações - Volume Único. São Paulo: Ática, 2018.

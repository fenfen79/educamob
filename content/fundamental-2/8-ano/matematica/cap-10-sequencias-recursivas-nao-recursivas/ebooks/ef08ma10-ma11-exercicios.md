---
série: "8º Ano"
disciplina: "Matemática"
unidade_tematica: "Números"
objeto_de_conhecimento: "cap-10-sequencias-recursivas-nao-recursivas"
habilidades: ["ef08ma10-ma11"]
ebook_fonte: "ef08ma10-ma11.md"
nivel_dificuldade: "misto"
total_exercicios: 60
distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"
status_revisao: "pendente"
---

## Nível Básico

<!-- id: q01 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: basico | objeto: cap-10-sequencias-recursivas-nao-recursivas -->
De acordo com o texto, o que é uma sequência numérica em termos formais?
A) Uma operação matemática que envolve apenas números ímpares.
B) Uma função cujo domínio é um subconjunto ordenado dos números naturais.
C) Uma equação do primeiro grau sem solução.
D) Um conjunto de números aleatórios sem nenhuma regra de formação.
E) Uma progressão que aceita apenas números negativos.
**Gabarito:** B

<!-- id: q02 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: basico | objeto: cap-10-sequencias-recursivas-nao-recursivas -->
Em uma sequência matemática representada por termos como $a_1, a_2, a_3$, o que indica o índice $n$?
A) O valor numérico final do termo.
B) A posição ou a ordem do termo dentro da progressão.
C) A soma de todos os termos da sequência.
D) A regra de formação da sequência.
E) A quantidade total de elementos infinitos.
**Gabarito:** B<!-- id: q03 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: basico | objeto: cap-10-sequencias-recursivas-nao-recursivas -->
Qual é a principal característica de uma sequência definida de forma recursiva?
A) Seus termos são calculados independentemente das posições anteriores.
B) O cálculo de qualquer termo dispensa o conhecimento de um termo inicial.
C) A sequência utiliza apenas operações de divisão.
D) Ela não possui regra de formação clara.
**Gabarito:** E
E) Um termo específico é definido em função dos termos que o precedem.<!-- id: q04 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: basico | objeto: cap-10-sequencias-recursivas-nao-recursivas -->
Para que uma sequência recursiva seja bem definida, além da regra de recorrência, o que mais deve ser obrigatoriamente fornecido?
A) Apenas a fórmula não recursiva.
B) A quantidade de termos ímpares da sequência.
C) O último termo da progressão infinita.
D) O valor do termo inicial (ou condições iniciais).
E) A fórmula de Bhaskara.
**Gabarito:** D<!-- id: q05 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: basico | objeto: cap-10-sequencias-recursivas-nao-recursivas -->
A Sequência de Fibonacci ($1, 1, 2, 3, 5, 8, \dots$) é um clássico exemplo de sequência recursiva. Como obtemos o terceiro termo dessa progressão?
A) Multiplicando os dois primeiros termos por dois.
B) Dividindo o segundo termo pelo primeiro.
**Gabarito:** E
C) Subtraindo o primeiro termo do segundo.
D) Elevando o primeiro termo ao quadrado.
E) Somando o primeiro termo com o segundo termo.<!-- id: q06 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: basico | objeto: cap-10-sequencias-recursivas-nao-recursivas -->
Como as sequências não recursivas são definidas?
A) Através da dependência exclusiva do termo anterior.
B) Por meio de regras que impedem o cálculo de posições distantes.
C) Apenas pelo valor do primeiro termo da sequência.
D) Por meio de uma fórmula do termo geral que atrela o valor estritamente ao seu índice $n$.
E) Pelo somatório de todos os termos até a posição anterior.
**Gabarito:** D

<!-- id: q07 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: basico | objeto: cap-10-sequencias-recursivas-nao-recursivas -->
Qual é a principal vantagem de utilizar uma fórmula não recursiva (explícita) para calcular um termo de uma sequência?
A) Requer calcular todos os termos anteriores para encontrar o resultado.
B) Garante que todos os resultados sejam números fracionários.
C) É a única forma de obter números ímpares positivos.
D) Permite a substituição direta do índice $n$, sem necessidade de conhecer a cascata de termos anteriores.
E) Dificulta o cálculo rápido de posições avançadas.
**Gabarito:** D<!-- id: q08 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: basico | objeto: cap-10-sequencias-recursivas-nao-recursivas -->
Se a fórmula do termo geral para os números ímpares positivos é $a_n = 2n - 1$, qual é o décimo termo dessa sequência?
A) 18
B) 22
**Gabarito:** E
C) 20
D) 21
E) 19<!-- id: q09 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: basico | objeto: cap-10-sequencias-recursivas-nao-recursivas -->
Considere a sequência recursiva onde $a_1 = 3$ e a regra é $a_n = a_{n-1} + 4$. Qual é o valor numérico do termo $a_2$?
A) 3
B) 7
C) 4
D) 11
E) 12
**Gabarito:** B<!-- id: q10 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: basico | objeto: cap-10-sequencias-recursivas-nao-recursivas -->
Dada uma sequência com a lei de formação explícita $a_n = 5n + 2$, calcule o valor correspondente ao terceiro termo ($a_3$).
A) 17
B) 15
C) 20
D) 25
E) 27
**Gabarito:** A<!-- id: q11 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: basico | objeto: cap-10-sequencias-recursivas-nao-recursivas -->
Uma sequência de figuras possui a regra não recursiva dada por $a_n = 3n + 1$, indicando a quantidade de palitos na posição $n$. Quantos palitos haverá na figura da posição 4?
A) 10
B) 12
C) 15
D) 13
E) 16
**Gabarito:** D<!-- id: q12 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: basico | objeto: cap-10-sequencias-recursivas-nao-recursivas -->
Uma sequência segue o modelo recursivo com $a_1 = 5$ e regra $a_n = a_{n-1} + 6$. Qual o valor do termo $a_3$?
A) 11
B) 17
C) 15
D) 21
E) 23
**Gabarito:** B<!-- id: q13 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: basico | objeto: cap-10-sequencias-recursivas-nao-recursivas -->
Considere a sequência cujo termo geral é dado por $a_n = 10 - n$. O termo que ocupa a quinta posição ($a_5$) é:
A) 3
B) 4
C) 5
D) 6
E) 7
**Gabarito:** C

<!-- id: q14 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: basico | objeto: cap-10-sequencias-recursivas-nao-recursivas -->
Em notações algébricas de sequências numéricas, o que representa explicitamente a notação $a_{n-1}$?
A) O primeiro termo da sequência.
B) O termo que está na posição imediatamente anterior ao termo $a_n$.
C) O último termo da sequência.
D) A diferença entre dois termos consecutivos.
E) O índice de crescimento da função linear.
**Gabarito:** B

<!-- id: q15 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: basico | objeto: cap-10-sequencias-recursivas-nao-recursivas -->
Na lei explícita de formação $a_n = 3n^2 - n$, apresentada no texto, para calcular o oitavo termo, por qual valor o índice $n$ deve ser substituído?
A) 3
B) 6
C) 7
D) 10
**Gabarito:** E
E) 8<!-- id: q16 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: basico | objeto: cap-10-sequencias-recursivas-nao-recursivas -->
Dada a sequência decrescente modelada pela fórmula explícita $a_n = 50 - 2n$, qual é o décimo termo?
A) 20
B) 30
C) 40
D) 45
E) 48
**Gabarito:** B

<!-- id: q17 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: basico | objeto: cap-10-sequencias-recursivas-nao-recursivas -->
Qual o erro frequente listado no texto quando se calcula termos em uma sequência numérica que utiliza índices como posições?
A) Aplicar as operações corretas de multiplicação e divisão.
B) Confundir o valor de posição (índice $n$) com o próprio valor calculado do termo.
C) Identificar corretamente as condições iniciais.
D) Compreender que uma sequência não precisa de referencial posicional.
E) Utilizar a regra do termo geral corretamente.
**Gabarito:** B

<!-- id: q18 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: basico | objeto: cap-10-sequencias-recursivas-nao-recursivas -->
Seja a sequência recursiva $a_n = (a_{n-1})^2 - 2$ com $a_1 = 3$. Como o texto indica o cálculo correto do segundo termo ($a_2$)?
A) Elevando o valor de $a_1$ ao quadrado e subtraindo dois, resultando em 7.
B) Substituindo $n$ por $3$ ao invés do valor de $a_1$.
C) Elevando o índice 2 ao quadrado e subtraindo dois, resultando em 2.
D) Somando $a_1$ com dois e elevando ao quadrado.
E) Ignorando a condição inicial e operando apenas com o índice da posição.
**Gabarito:** A<!-- id: q19 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: basico | objeto: cap-10-sequencias-recursivas-nao-recursivas -->
Uma sequência progride mantendo uma taxa de variação aditiva absolutamente constante. O que isso significa, de acordo com o texto?
A) Que sua estrutura de base é linear.
B) Que ela não tem padrão algébrico.
C) Que todos os seus termos serão negativos.
D) Que a sequência é uma recursão decrescente não linear.
E) Que a sequência não pode ser representada por um termo geral.
**Gabarito:** A<!-- id: q20 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: basico | objeto: cap-10-sequencias-recursivas-nao-recursivas -->
De acordo com o texto, a fórmula de recorrência atua metaforicamente como:
A) Uma roleta, onde cada número é aleatoriamente sorteado.
B) Um mecanismo de catraca, que processa a informação termo a termo sucessivamente.
C) Um espelho d'água, refletindo as propriedades geométricas indefinidamente.
D) Um funil numérico, que engole todas as variáveis de uma única vez.
E) Uma montanha-russa, oscilando os resultados sem nenhuma ordem prevista.
**Gabarito:** B

## Nível Intermediário<!-- id: q21 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: intermediario | objeto: cap-10-sequencias-recursivas-nao-recursivas -->
Considere a sequência cujo termo geral é dado pela fórmula não recursiva $a_n = 5n - 2$. Qual é o valor do décimo segundo termo ($a_{12}$) dessa sequência?
A) 52
B) 58
C) 60
D) 62
E) 70
**Gabarito:** B

<!-- id: q22 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: intermediario | objeto: cap-10-sequencias-recursivas-nao-recursivas -->
Uma sequência recursiva é definida por $a_1 = 4$ e $a_n = a_{n-1} + 7$ para $n > 1$. O valor do quinto termo ($a_5$) é:
A) 18
B) 25
C) 32
D) 39
E) 46
**Gabarito:** C

<!-- id: q23 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: intermediario | objeto: cap-10-sequencias-recursivas-nao-recursivas -->
Dada a sequência de Fibonacci, em que $a_1 = 1$, $a_2 = 1$ e $a_n = a_{n-1} + a_{n-2}$ para $n > 2$. Qual é a soma do sexto e do sétimo termos dessa sequência?
A) 21
B) 13
C) 34
D) 55
E) 89
**Gabarito:** A<!-- id: q24 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: intermediario | objeto: cap-10-sequencias-recursivas-nao-recursivas -->
Analise a sequência de números: 2, 5, 8, 11, 14... A fórmula do termo geral que melhor descreve essa sequência não recursiva, em função da posição $n$, é:
A) $a_n = n + 3$
B) $a_n = 2n + 1$
C) $a_n = 5n - 3$
**Gabarito:** E
D) $a_n = 4n - 2$
E) $a_n = 3n - 1$<!-- id: q25 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: intermediario | objeto: cap-10-sequencias-recursivas-nao-recursivas -->
Uma sequência recursiva tem $a_1 = 2$ e regra $a_n = (a_{n-1})^2 - 1$ para $n > 1$. Qual o valor do quarto termo ($a_4$)?
A) 8
B) 15
C) 63
D) 35
E) 64
**Gabarito:** C<!-- id: q26 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: intermediario | objeto: cap-10-sequencias-recursivas-nao-recursivas -->
Uma progressão figural é feita com palitos. A primeira figura tem 5 palitos, a segunda tem 9, a terceira tem 13, e assim por diante. Qual é a expressão algébrica para o termo geral da quantidade de palitos na posição $n$?
A) $a_n = 2n + 3$
B) $a_n = 5n$
C) $a_n = n + 4$
D) $a_n = 4n + 1$
E) $a_n = 3n + 2$
**Gabarito:** D<!-- id: q27 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: intermediario | objeto: cap-10-sequencias-recursivas-nao-recursivas -->
A fórmula do termo geral de uma sequência é $a_n = 2n^2 - 3n + 1$. O valor do quinto termo ($a_5$) corresponde a:
A) 24
B) 46
C) 41
D) 36
E) 51
**Gabarito:** D<!-- id: q28 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: intermediario | objeto: cap-10-sequencias-recursivas-nao-recursivas -->
Qual das alternativas abaixo descreve uma característica exclusiva das sequências não recursivas (ou explícitas)?
A) O cálculo direto de um termo dependendo estritamente do seu índice de posição.
B) O uso obrigatório de potenciações ou multiplicações.
C) A necessidade imperativa de conhecer as condições iniciais.
D) A dependência de pelo menos dois termos anteriores para qualquer cálculo.
E) A impossibilidade de gerar números negativos.
**Gabarito:** A<!-- id: q29 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: intermediario | objeto: cap-10-sequencias-recursivas-nao-recursivas -->
Para a sequência definida recursivamente por $a_1 = 10$ e $a_n = a_{n-1} - 3$, qual é a posição $n$ cujo termo possui o valor igual a -2?
A) 4
B) 5
C) 6
D) 7
E) 8
**Gabarito:** B

<!-- id: q30 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: intermediario | objeto: cap-10-sequencias-recursivas-nao-recursivas -->
Seja a sequência não recursiva dada por $a_n = \frac{n(n+1)}{2}$. Os números gerados por esta fórmula são conhecidos como números triangulares. Qual é o décimo número triangular?
A) 45
B) 50
C) 55
D) 60
E) 65
**Gabarito:** C

<!-- id: q31 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: intermediario | objeto: cap-10-sequencias-recursivas-nao-recursivas -->
Qual é a fórmula do termo geral para a sequência numérica: 7, 12, 17, 22, 27, ...?
A) $a_n = 5n - 2$
B) $a_n = 6n + 1$
**Gabarito:** E
C) $a_n = 7n$
D) $a_n = 4n + 3$
E) $a_n = 5n + 2$<!-- id: q32 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: intermediario | objeto: cap-10-sequencias-recursivas-nao-recursivas -->
Um estudante definiu uma sequência pela relação recursiva $a_1 = 3$ e $a_n = 2 \cdot a_{n-1} + 1$. O valor numérico de $a_4$ será:
A) 15
B) 23
C) 31
D) 27
E) 35
**Gabarito:** C<!-- id: q33 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: intermediario | objeto: cap-10-sequencias-recursivas-nao-recursivas -->
Ao analisar a sequência recursiva $a_1 = 1$, $a_n = a_{n-1} \cdot 3$, é possível modelá-la de forma não recursiva. A expressão explícita equivalente correta é:
A) $a_n = 3^{n-1}$
B) $a_n = 3n - 2$
C) $a_n = 3n$
D) $a_n = 3^n - 2$
E) $a_n = 3 \cdot n^2$
**Gabarito:** A<!-- id: q34 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: intermediario | objeto: cap-10-sequencias-recursivas-nao-recursivas -->
Em uma construção geométrica com palitos, o padrão revela que a quantidade total de palitos para a figura na posição $n$ é $P_n = 6n - 2$. Quantos palitos compõem a décima quinta figura?
A) 78
B) 82
C) 92
D) 88
E) 98
**Gabarito:** D<!-- id: q35 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: intermediario | objeto: cap-10-sequencias-recursivas-nao-recursivas -->
Se um determinado padrão de crescimento não recursivo atesta que cada elemento de índice $n$ decresce 4 unidades em relação ao seu antecessor, e o primeiro termo vale 20, a fórmula explícita que determina esse comportamento é:
A) $a_n = 4n - 24$
B) $a_n = 20 - 4n$
C) $a_n = 16 - 4n$
D) $a_n = 24 - 4n$
E) $a_n = -4n$
**Gabarito:** D<!-- id: q36 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: intermediario | objeto: cap-10-sequencias-recursivas-nao-recursivas -->
Considere a relação recursiva onde o termo seguinte é o dobro do índice atual mais o termo anterior: $a_n = a_{n-1} + 2n$, sabendo que $a_1 = 0$. Calcule $a_3$.
A) 10
B) 8
C) 6
D) 12
E) 14
**Gabarito:** A<!-- id: q37 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: intermediario | objeto: cap-10-sequencias-recursivas-nao-recursivas -->
Um erro frequente entre os estudantes, segundo o texto teórico, ao modelar progressões aritméticas simples consiste em:
A) Realizar somas antes das potenciações na forma recursiva.
B) Ignorar a hierarquia operatória e esquecer as condições iniciais.
C) Substituir indevidamente o índice $n$ por números negativos.
D) Focar somente na taxa de variação e esquecer a parcela fixa de ajuste na fórmula explícita.
E) Confundir o método explícito com o método figural indireto.
**Gabarito:** D<!-- id: q38 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: intermediario | objeto: cap-10-sequencias-recursivas-nao-recursivas -->
A sequência gerada pela expressão explícita $a_n = n^3 - n$ possui seu terceiro termo equivalente a:
A) 12
B) 18
C) 27
D) 24
E) 30
**Gabarito:** D<!-- id: q39 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: intermediario | objeto: cap-10-sequencias-recursivas-nao-recursivas -->
Se $a_n = a_{n-1} - 5$ para $n > 1$, e $a_1 = 15$, a sequência pode ser expressa em sua forma geral não recursiva como:
A) $a_n = 10 - 5n$
B) $a_n = 15 - 5n$
C) $a_n = 20 - 5n$
D) $a_n = 5n - 20$
E) $a_n = -5n + 25$
**Gabarito:** C<!-- id: q40 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: intermediario | objeto: cap-10-sequencias-recursivas-nao-recursivas -->
Para a sequência cujos valores são 1, 4, 9, 16, 25... qual equação recursiva é compatível com os valores dos termos da sequência, assumindo $a_1 = 1$?
A) $a_n = a_{n-1} + n$
B) $a_n = a_{n-1} + 3$
C) $a_n = a_{n-1} + 2n - 1$
D) $a_n = a_{n-1} \cdot n$
E) $a_n = a_{n-1} + 2n + 1$
**Gabarito:** C


## Nível Difícil<!-- id: q41 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: dificil | objeto: cap-10-sequencias-recursivas-nao-recursivas -->

Dada a sequência recursiva definida por $a_1 = 3$ e $a_n = 2 \cdot a_{n-1} - 2$ para $n > 1$, determine o valor do quarto termo ($a_4$).

A) 20
B) 6
C) 8
D) 10
E) 12

**Gabarito:** D

**Etapa 1:** Devemos calcular os termos passo a passo. Sabendo que $a_1 = 3$, calculamos $a_2 = 2(3) - 2 = 4$. Em seguida, $a_3 = 2(4) - 2 = 6$.
**Etapa 2:** Finalmente, para encontrar $a_4$, aplicamos a regra novamente usando $a_3$: $a_4 = 2(6) - 2 = 10$.

<!-- id: q42 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: dificil | objeto: cap-10-sequencias-recursivas-nao-recursivas -->

Uma sequência aritmética possui os primeiros termos dados por $(-1, 3, 7, \dots)$. Qual é a fórmula do termo geral (não recursiva) que define essa sequência?

A) $a_n = 4n - 5$
B) $a_n = 5n - 5$
C) $a_n = 3n - 5$
D) $a_n = 4n + 5$
E) $a_n = 5n - 4$

**Gabarito:** A

**Etapa 1:** Primeiro, identificamos a taxa de variação (razão) observando a diferença entre termos consecutivos: $a_2 - a_1 = 3 - -1 = 4$. A estrutura base é $4n$.
**Etapa 2:** Testamos a base para $n=1$: $4(1) = 4$. Como $a_1 = -1$, o ajuste necessário é subtrair 5 (ou seja, $4 - 5$). Logo, a fórmula é $a_n = 4n - 5$.

<!-- id: q43 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: dificil | objeto: cap-10-sequencias-recursivas-nao-recursivas -->

Considere a sequência recursiva não linear dada pela regra $a_n = (a_{n-1})^2 - 1$, com o termo inicial $a_1 = 2$. Determine o valor de $a_3$.

A) 9
B) 7
C) 3
D) 8 (dummy 0.2326608933907396)
E) 8

**Gabarito:** E

**Etapa 1:** A partir de $a_1 = 2$, calculamos o segundo termo substituindo na regra: $a_2 = (2)^2 - 1 = 4 - 1 = 3$.
**Etapa 2:** Agora, usamos $a_2$ para encontrar o terceiro termo: $a_3 = (3)^2 - 1 = 9 - 1 = 8$.

<!-- id: q44 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: dificil | objeto: cap-10-sequencias-recursivas-nao-recursivas -->

Considere uma sequência não recursiva cujo termo geral é dado por $a_n = n^2 + 5n + 4$. Qual é o valor do décimo termo ($a_{10}$) dessa sequência?

A) 144
B) 159
C) 164
D) 149
E) 154

**Gabarito:** E

**Etapa 1:** Para encontrar o décimo termo, precisamos substituir a variável $n$ pelo valor 10 na fórmula do termo geral $a_n = n^2 + 5n + 4$.
**Etapa 2:** Calculando: $a_{10} = (10)^2 + 5(10) + 4 = 100 + 50 + 4 = 154$.

<!-- id: q45 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: dificil | objeto: cap-10-sequencias-recursivas-nao-recursivas -->

Dada a sequência recursiva definida por $a_1 = 4$ e $a_n = 2 \cdot a_{n-1} - 2$ para $n > 1$, determine o valor do quarto termo ($a_4$).

A) 36
B) 16
C) 18
D) 10
E) 20

**Gabarito:** C

**Etapa 1:** Devemos calcular os termos passo a passo. Sabendo que $a_1 = 4$, calculamos $a_2 = 2(4) - 2 = 6$. Em seguida, $a_3 = 2(6) - 2 = 10$.
**Etapa 2:** Finalmente, para encontrar $a_4$, aplicamos a regra novamente usando $a_3$: $a_4 = 2(10) - 2 = 18$.

<!-- id: q46 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: dificil | objeto: cap-10-sequencias-recursivas-nao-recursivas -->

Uma sequência aritmética possui os primeiros termos dados por $(2, 7, 12, \dots)$. Qual é a fórmula do termo geral (não recursiva) que define essa sequência?

A) $a_n = 3n - 5$
B) $a_n = 6n - 3$
C) $a_n = 4n - 3$
D) $a_n = 5n + 3$
E) $a_n = 5n - 3$

**Gabarito:** E

**Etapa 1:** Primeiro, identificamos a taxa de variação (razão) observando a diferença entre termos consecutivos: $a_2 - a_1 = 7 - 2 = 5$. A estrutura base é $5n$.
**Etapa 2:** Testamos a base para $n=1$: $5(1) = 5$. Como $a_1 = 2$, o ajuste necessário é subtrair 3 (ou seja, $5 - 3$). Logo, a fórmula é $a_n = 5n - 3$.

<!-- id: q47 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: dificil | objeto: cap-10-sequencias-recursivas-nao-recursivas -->

Considere a sequência recursiva não linear dada pela regra $a_n = (a_{n-1})^2 - 2$, com o termo inicial $a_1 = 3$. Determine o valor de $a_3$.

A) 47
B) 48
C) 45
D) 49
E) 7

**Gabarito:** A

**Etapa 1:** A partir de $a_1 = 3$, calculamos o segundo termo substituindo na regra: $a_2 = (3)^2 - 2 = 9 - 2 = 7$.
**Etapa 2:** Agora, usamos $a_2$ para encontrar o terceiro termo: $a_3 = (7)^2 - 2 = 49 - 2 = 47$.

<!-- id: q48 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: dificil | objeto: cap-10-sequencias-recursivas-nao-recursivas -->

Considere uma sequência não recursiva cujo termo geral é dado por $a_n = n^2 + 5n + 1$. Qual é o valor do décimo termo ($a_{10}$) dessa sequência?

A) 141
B) 161
C) 151
D) 146
E) 156

**Gabarito:** C

**Etapa 1:** Para encontrar o décimo termo, precisamos substituir a variável $n$ pelo valor 10 na fórmula do termo geral $a_n = n^2 + 5n + 1$.
**Etapa 2:** Calculando: $a_{10} = (10)^2 + 5(10) + 1 = 100 + 50 + 1 = 151$.

<!-- id: q49 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: dificil | objeto: cap-10-sequencias-recursivas-nao-recursivas -->

Dada a sequência recursiva definida por $a_1 = 4$ e $a_n = 2 \cdot a_{n-1} - 4$ para $n > 1$, determine o valor do quarto termo ($a_4$).

A) 8
B) 4
C) 2
D) 6
E) 4

**Gabarito:** E

**Etapa 1:** Devemos calcular os termos passo a passo. Sabendo que $a_1 = 4$, calculamos $a_2 = 2(4) - 4 = 4$. Em seguida, $a_3 = 2(4) - 4 = 4$.
**Etapa 2:** Finalmente, para encontrar $a_4$, aplicamos a regra novamente usando $a_3$: $a_4 = 2(4) - 4 = 4$.

<!-- id: q50 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: dificil | objeto: cap-10-sequencias-recursivas-nao-recursivas -->

Uma sequência aritmética possui os primeiros termos dados por $(5, 11, 17, \dots)$. Qual é a fórmula do termo geral (não recursiva) que define essa sequência?

A) $a_n = 7n - 1$
B) $a_n = 6n - 1$
C) $a_n = 5n - 1$
D) $a_n = 1n - 6$
E) $a_n = 6n + 1$

**Gabarito:** B

**Etapa 1:** Primeiro, identificamos a taxa de variação (razão) observando a diferença entre termos consecutivos: $a_2 - a_1 = 11 - 5 = 6$. A estrutura base é $6n$.
**Etapa 2:** Testamos a base para $n=1$: $6(1) = 6$. Como $a_1 = 5$, o ajuste necessário é subtrair 1 (ou seja, $6 - 1$). Logo, a fórmula é $a_n = 6n - 1$.

<!-- id: q51 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: dificil | objeto: cap-10-sequencias-recursivas-nao-recursivas -->

Considere a sequência recursiva não linear dada pela regra $a_n = (a_{n-1})^2 - 3$, com o termo inicial $a_1 = 3$. Determine o valor de $a_3$.

A) 33
B) 30
C) 6
D) 34
E) 36

**Gabarito:** A

**Etapa 1:** A partir de $a_1 = 3$, calculamos o segundo termo substituindo na regra: $a_2 = (3)^2 - 3 = 9 - 3 = 6$.
**Etapa 2:** Agora, usamos $a_2$ para encontrar o terceiro termo: $a_3 = (6)^2 - 3 = 36 - 3 = 33$.

<!-- id: q52 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: dificil | objeto: cap-10-sequencias-recursivas-nao-recursivas -->

Considere uma sequência não recursiva cujo termo geral é dado por $a_n = n^2 + 2n + 3$. Qual é o valor do décimo termo ($a_{10}$) dessa sequência?

A) 133
B) 121
C) 123
D) 113
E) 125

**Gabarito:** C

**Etapa 1:** Para encontrar o décimo termo, precisamos substituir a variável $n$ pelo valor 10 na fórmula do termo geral $a_n = n^2 + 2n + 3$.
**Etapa 2:** Calculando: $a_{10} = (10)^2 + 2(10) + 3 = 100 + 20 + 3 = 123$.

<!-- id: q53 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: dificil | objeto: cap-10-sequencias-recursivas-nao-recursivas -->

Dada a sequência recursiva definida por $a_1 = 6$ e $a_n = 2 \cdot a_{n-1} - 3$ para $n > 1$, determine o valor do quarto termo ($a_4$).

A) 25
B) 54
C) 15
D) 29
E) 27

**Gabarito:** E

**Etapa 1:** Devemos calcular os termos passo a passo. Sabendo que $a_1 = 6$, calculamos $a_2 = 2(6) - 3 = 9$. Em seguida, $a_3 = 2(9) - 3 = 15$.
**Etapa 2:** Finalmente, para encontrar $a_4$, aplicamos a regra novamente usando $a_3$: $a_4 = 2(15) - 3 = 27$.

<!-- id: q54 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: dificil | objeto: cap-10-sequencias-recursivas-nao-recursivas -->

Uma sequência aritmética possui os primeiros termos dados por $(7, 12, 17, \dots)$. Qual é a fórmula do termo geral (não recursiva) que define essa sequência?

A) $a_n = 5n + 2$
B) $a_n = 5n - 6$
C) $a_n = 7n + 0$
D) $a_n = 6n - 1$
E) $a_n = 4n + 3$

**Gabarito:** A

**Explicação:**
**Etapa 1:** Primeiro, identificamos a taxa de variação (razão) observando a diferença entre termos consecutivos: $a_2 - a_1 = 12 - 7 = 5$. A estrutura base é $5n$.
**Etapa 2:** Testamos a base para $n=1$: $5(1) = 5$. Como $a_1 = 7$, o ajuste necessário é somar 2 (ou seja, $5 + 2$). Logo, a fórmula é $a_n = 5n + 2$.

<!-- id: q55 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: dificil | objeto: cap-10-sequencias-recursivas-nao-recursivas -->

Considere a sequência recursiva não linear dada pela regra $a_n = (a_{n-1})^2 - 1$, com o termo inicial $a_1 = 3$. Determine o valor de $a_3$.

A) 62
B) 8
C) 63
D) 64
E) 63 (dummy 0.21098284358632646)

**Gabarito:** C

**Etapa 1:** A partir de $a_1 = 3$, calculamos o segundo termo substituindo na regra: $a_2 = (3)^2 - 1 = 9 - 1 = 8$.
**Etapa 2:** Agora, usamos $a_2$ para encontrar o terceiro termo: $a_3 = (8)^2 - 1 = 64 - 1 = 63$.

<!-- id: q56 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: dificil | objeto: cap-10-sequencias-recursivas-nao-recursivas -->

Considere uma sequência não recursiva cujo termo geral é dado por $a_n = n^2 + 4n + 4$. Qual é o valor do décimo termo ($a_{10}$) dessa sequência?

A) 134
B) 140
C) 154
D) 144
E) 148

**Gabarito:** D

**Etapa 1:** Para encontrar o décimo termo, precisamos substituir a variável $n$ pelo valor 10 na fórmula do termo geral $a_n = n^2 + 4n + 4$.
**Etapa 2:** Calculando: $a_{10} = (10)^2 + 4(10) + 4 = 100 + 40 + 4 = 144$.

<!-- id: q57 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: dificil | objeto: cap-10-sequencias-recursivas-nao-recursivas -->

Dada a sequência recursiva definida por $a_1 = 6$ e $a_n = 2 \cdot a_{n-1} - 4$ para $n > 1$, determine o valor do quarto termo ($a_4$).

A) 18
B) 40
C) 20
D) 12
E) 22

**Gabarito:** C

**Etapa 1:** Devemos calcular os termos passo a passo. Sabendo que $a_1 = 6$, calculamos $a_2 = 2(6) - 4 = 8$. Em seguida, $a_3 = 2(8) - 4 = 12$.
**Etapa 2:** Finalmente, para encontrar $a_4$, aplicamos a regra novamente usando $a_3$: $a_4 = 2(12) - 4 = 20$.

<!-- id: q58 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: dificil | objeto: cap-10-sequencias-recursivas-nao-recursivas -->

Uma sequência aritmética possui os primeiros termos dados por $(0, 5, 10, \dots)$. Qual é a fórmula do termo geral (não recursiva) que define essa sequência?

A) $a_n = 4n - 5$
B) $a_n = 5n - 5$
C) $a_n = 5n + 5$
D) $a_n = 6n - 5$
E) $a_n = 5n - 5$

**Gabarito:** B

**Etapa 1:** Primeiro, identificamos a taxa de variação (razão) observando a diferença entre termos consecutivos: $a_2 - a_1 = 5 - 0 = 5$. A estrutura base é $5n$.
**Etapa 2:** Testamos a base para $n=1$: $5(1) = 5$. Como $a_1 = 0$, o ajuste necessário é subtrair 5 (ou seja, $5 - 5$). Logo, a fórmula é $a_n = 5n - 5$.

<!-- id: q59 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: dificil | objeto: cap-10-sequencias-recursivas-nao-recursivas -->

Considere a sequência recursiva não linear dada pela regra $a_n = (a_{n-1})^2 - 3$, com o termo inicial $a_1 = 2$. Determine o valor de $a_3$.

A) -2 (dummy 0.15998200172245025)
B) -5
C) 1
D) -1
E) -2

**Gabarito:** E

**Etapa 1:** A partir de $a_1 = 2$, calculamos o segundo termo substituindo na regra: $a_2 = (2)^2 - 3 = 4 - 3 = 1$.
**Etapa 2:** Agora, usamos $a_2$ para encontrar o terceiro termo: $a_3 = (1)^2 - 3 = 1 - 3 = -2$.

<!-- id: q60 | tipo: multipla-escolha | habilidade: ef08ma10-ma11 | dificuldade: dificil | objeto: cap-10-sequencias-recursivas-nao-recursivas -->

Considere uma sequência não recursiva cujo termo geral é dado por $a_n = n^2 + 6n + 4$. Qual é o valor do décimo termo ($a_{10}$) dessa sequência?

A) 164
B) 154
C) 149
D) 144
E) 159

**Gabarito:** A

**Explicação:**
**Etapa 1:** Para encontrar o décimo termo, precisamos substituir a variável $n$ pelo valor 10 na fórmula do termo geral $a_n = n^2 + 6n + 4$.
**Etapa 2:** Calculando: $a_{10} = (10)^2 + 6(10) + 4 = 100 + 60 + 4 = 164$.


## Referências
- BRASIL. Ministério da Educação. Base Nacional Comum Curricular. Brasília: MEC, 2018.

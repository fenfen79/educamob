---
série: "1ª Série do Ensino Médio"
disciplina: "Física"
unidade_temática: "Mecânica: Cinemática Escalar"
objeto_de_conhecimento: "Gráficos do MUV: s x t, v x t e a x t"
habilidades: "EM13CNT101, EM13CNT204"
pré-requisitos: "fis1-c06-obj1-equacoes-muv"
nível_dificuldade: "Intermediário"
tempo_estimado_de_leitura: "35 minutos"
status_de_revisao: "Homologado"
palavras_chave: ["MUV", "Gráficos", "Posição", "Velocidade", "Aceleração", "Parábola", "Vértice", "Área sob a curva"]
fonte_bibliografica: "BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC); HALLIDAY, D.; RESNICK, R.; WALKER, J. Fundamentos de Física; NUSSENZVEIG, H. M. Curso de Física Básica; RAMALHO, F.; FERRARO, N. G.; TOLEDO, P. A. Os Fundamentos da Física; SEARS, F.; ZEMANSKY, M. W.; YOUNG, H. D.; FREEDMAN, R. A. Física I; TIPLER, P. A.; MOSCA, G. Física para Cientistas e Engenheiros."
---

# Gráficos do MUV: s x t, v x t e a x t

## Conceitos

A compreensão dos fenômenos mecânicos atinge seu pleno potencial pedagógico e analítico quando os modelos algébricos são traduzidos em representações geométricas cartesianas. No âmbito do Ensino Médio, o estudo do Movimento Uniformemente Variado (MUV) exige a capacidade de relacionar equações horárias com diagramas visuais, permitindo a extração imediata do comportamento de um móvel ao longo do tempo (Brasil, 2018, p. 548). O MUV é definido fundamentalmente por apresentar uma aceleração escalar constante e não nula ($a = \text{constante} \neq 0$). A partir dessa característica essencial, as três grandezas fundamentais da cinemática unidimensional — aceleração, velocidade e posição — estruturam-se em três diagramas fundamentais: o gráfico da aceleração em função do tempo ($a \times t$), o gráfico da velocidade em função do tempo ($v \times t$) e o gráfico da posição em função do tempo ($s \times t$).

Cada um desses diagramas cartesianos possui propriedades geométricas particulares. Compreender tais propriedades permite calcular deslocamentos, determinar taxas de variação e prever inversões de marcha sem a dependência exclusiva da manipulação puramente algébrica de fórmulas decoradas (Ramalho; Ferraro; Toledo, 2014, p. 52).

---

### 1. Gráfico da Aceleração em Função do Tempo ($a \times t$)

No Movimento Uniformemente Variado, a aceleração escalar instantânea permanece invariável em qualquer instante de tempo considerado. A função horária da aceleração é, portanto, uma função constante:

$$a(t) = a \quad (\text{com } a \neq 0)$$

#### Representação Geométrica
No plano cartesiano, adotando-se o eixo horizontal para a variável independente tempo ($t$, geralmente em segundos) e o eixo vertical para a grandeza física aceleração ($a$, em metros por segundo ao quadrado), a representação gráfica dessa função é uma **reta horizontal paralela ao eixo dos tempos**:

- **Aceleração Positiva ($a > 0$):** O segmento de reta situa-se no semiplano superior, paralelamente ao eixo $t$, acima da origem das ordenadas.
- **Aceleração Negativa ($a < 0$):** O segmento de reta situa-se no semiplano inferior, paralelamente ao eixo $t$, abaixo da origem das ordenadas.

#### Propriedade da Área Geométrica ($\text{Área} \stackrel{N}{=} \Delta v$)
A principal ferramenta analítica fornecida pelo diagrama $a \times t$ é a propriedade de equivalência numérica da área. Ao delimitar a região compreendida entre a reta representativa da aceleração, o eixo horizontal dos tempos e dois instantes cronológicos $t_1$ e $t_2$, obtém-se uma figura geométrica retangular de base $\Delta t = t_2 - t_1$ e altura correspondente ao valor constante da aceleração $a$ (Halliday; Resnick; Walker, 2016, p. 34).

A área dessa figura retangular é dada pelo produto de suas dimensões:

$$\text{Área} = a \cdot \Delta t$$

Lembrando a definição da aceleração escalar média e constante no MUV:

$$a = \frac{\Delta v}{\Delta t} \implies \Delta v = a \cdot \Delta t$$

Conclui-se que a área sob o gráfico $a \times t$ é **numericamente igual** à variação da velocidade escalar ($\Delta v$) sofrida pelo móvel no intervalo considerado:

$$\text{Área} \stackrel{N}{=} \Delta v = v_2 - v_1$$

O símbolo $\stackrel{N}{=}$ enfatiza que se trata de uma igualdade numérica, pois uma área geométrica é medida em unidades de superfície (como metros quadrados no papel), enquanto a variação de velocidade é expressa em unidades de velocidade (metros por segundo no Sistema Internacional).

- Quando a aceleração é positiva ($a > 0$), a área localiza-se acima do eixo temporal, resultando em $\Delta v > 0$ (aumento algébrico da velocidade).
- Quando a aceleração é negativa ($a < 0$), a área delimitada situa-se abaixo do eixo temporal e, por convenção geométrica analítica, é tratada com sinal negativo, resultando em $\Delta v < 0$ (decréscimo algébrico da velocidade).

É crucial destacar que o gráfico $a \times t$ não informa o valor absoluto da velocidade inicial ($v_0$) nem a posição do móvel, mas apenas a magnitude e o sentido da variação de velocidade imposta ao corpo (Tipler; Mosca, 2009, p. 40).

---

### 2. Gráfico da Velocidade em Função do Tempo ($v \times t$)

O diagrama cartesiano da velocidade contra o tempo é considerado o gráfico mais versátil e informativo da cinemática elementar, pois concentra duas propriedades geométricas cruciais: a inclinação da reta (que determina a aceleração) e a área sob a curva (que determina o deslocamento escalar).

A evolução da velocidade escalar no MUV é regida pela função horária de primeiro grau:

$$v(t) = v_0 + a \cdot t$$

Onde:
- $v(t)$ é a velocidade escalar no instante $t$;
- $v_0$ é a velocidade escalar inicial no instante $t = 0$;
- $a$ é a aceleração escalar constante;
- $t$ é o tempo transcorrido.

#### Representação Geométrica
Por se tratar de uma função polinomial do primeiro grau (função afim), o gráfico correspondente no plano cartesiano $v \times t$ é obrigatoriamente uma **reta oblíqua (inclinada)**:

1. **Intercepto no Eixo Vertical ($v$):** O ponto em que a reta intercepta o eixo vertical ocorre em $t = 0$ e fornece diretamente o valor da velocidade escalar inicial ($v_0$).
2. **Intercepto no Eixo Horizontal ($t$):** O ponto em que a reta cruza o eixo temporal horizontal corresponde ao instante em que a velocidade do móvel se anula ($v = 0$). Esse instante de anulação, denominado instante de inversão de sentido do movimento (quando a aceleração é mantida), é obtido fazendo $v(t) = 0$:

   $$0 = v_0 + a \cdot t_{inv} \implies t_{inv} = -\frac{v_0}{a}$$

   Esse cruzamento com o eixo horizontal só ocorre fisicamente para $t \ge 0$ se a velocidade inicial e a aceleração possuírem sinais contrários.

#### Propriedade da Declividade ou Inclinação ($\text{Declividade} \stackrel{N}{=} a$)
A inclinação de uma reta em relação ao eixo horizontal é medida pelo seu coeficiente angular na geometria analítica ou pela tangente trigonométrica do ângulo de inclinação $\theta$ formado entre a reta e a direção horizontal positiva (Ramalho; Ferraro; Toledo, 2014, p. 52):

$$\tan \theta = \frac{\Delta v}{\Delta t}$$

Como a aceleração escalar constante é definida exatamente pela razão entre a variação de velocidade e o intervalo de tempo decorrido, estabelece-se a propriedade:

$$\text{Inclinação da reta} = \tan \theta \stackrel{N}{=} a$$

- **Reta Ascendente (Crescente, $0^\circ < \theta < 90^\circ$):** A tangente é estritamente positiva, indicando aceleração escalar positiva ($a > 0$). A velocidade escalar aumenta algebricamente com o tempo.
- **Reta Descendente (Decrescente, $90^\circ < \theta < 180^\circ$):** A tangente é negativa, indicando aceleração escalar negativa ($a < 0$). A velocidade escalar diminui algebricamente com o tempo.
- **Reta Perfeitamente Horizontal ($\theta = 0^\circ$):** A inclinação é nula, indicando $a = 0$. Esse caso particular degenera o MUV no Movimento Uniforme (MU).

#### Propriedade da Área Geométrica ($\text{Área} \stackrel{N}{=} \Delta s$)
A área delimitada entre o segmento da reta $v \times t$, o eixo horizontal dos tempos e as linhas verticais correspondentes a dois instantes $t_1$ e $t_2$ representa com exatidão numérica o **deslocamento escalar** ($\Delta s$) do móvel nesse intervalo (Tipler; Mosca, 2009, p. 40).

No intervalo genérico de $t = 0$ a um instante $t$, a região sob a reta inclinada possui a configuração geométrica de um **trapézio retângulo**:
- Base maior ($B$): o valor da velocidade final $v(t)$;
- Base menor ($b$): o valor da velocidade inicial $v_0$;
- Altura ($h$): a duração do intervalo de tempo $t$.

Calculando a área do trapézio:

$$\text{Área} = \frac{(B + b) \cdot h}{2} = \frac{(v + v_0) \cdot t}{2}$$

Substituindo a expressão $v = v_0 + a \cdot t$ na equação da área do trapézio:

$$\text{Área} = \frac{(v_0 + a \cdot t + v_0) \cdot t}{2} = \frac{(2 v_0 + a \cdot t) \cdot t}{2} = v_0 \cdot t + \frac{1}{2} a \cdot t^2$$

Essa expressão deduzida geometricamente coincide perfeitamente com a variação da posição $\Delta s = s(t) - s_0$ da função horária das posições do MUV. Fica assim demonstrado formalmente que:

$$\text{Área} \stackrel{N}{=} \Delta s$$

- **Áreas no Semiplano Superior ($v > 0$):** Indicam deslocamento no sentido positivo da trajetória ($\Delta s > 0$). O movimento é denominado **progressivo**.
- **Áreas no Semiplano Inferior ($v < 0$):** Por convenção cartesiana, áreas abaixo do eixo temporal são computadas com sinal negativo, indicando deslocamento no sentido contrário à orientação da trajetória ($\Delta s < 0$). O movimento é denominado **retrógrado**.
- **Distância Total Percorrida ($d$):** Caso o gráfico cruze o eixo temporal, invertendo o sentido do movimento, o deslocamento escalar total é a soma algébrica das áreas com seus respectivos sinais ($\Delta s = \text{Área}_1 - \text{Área}_2$). Por outro lado, a distância total efetivamente percorrida pelo móvel corresponde à soma dos módulos de cada área geométrica ($d = |\text{Área}_1| + |\text{Área}_2|$).

#### Classificação Físico-Cinemática dos Trechos no Gráfico $v \times t$
A leitura combinada do sinal da velocidade com a inclinação da reta permite classificar o movimento em quatro regimes fundamentais:

| Região no Gráfico $v \times t$ | Sinal de $v$ | Sinal de $a$ | Classificação do Movimento | Comportamento do Módulo $|v|$ |
| :--- | :--- | :--- | :--- | :--- |
| Acima do eixo $t$ e subindo | $v > 0$ | $a > 0$ | Progressivo e Acelerado | Aumenta (afasta-se do eixo $t$) |
| Acima do eixo $t$ e descendo | $v > 0$ | $a < 0$ | Progressivo e Retardado | Diminui (aproxima-se do eixo $t$) |
| Abaixo do eixo $t$ e descendo | $v < 0$ | $a < 0$ | Retrógrado e Acelerado | Aumenta em módulo (afasta-se do eixo $t$) |
| Abaixo do eixo $t$ e subindo | $v < 0$ | $a > 0$ | Retrógrado e Retardado | Diminui em módulo (aproxima-se do eixo $t$) |
| Ponto de cruzamento ($v = 0$) | $v = 0$ | $a \neq 0$ | Repouso Instantâneo | Inversão do sentido do movimento |

---

### 3. Gráfico da Posição em Função do Tempo ($s \times t$)

A posição de um ponto material em MUV varia em função do quadrado do tempo decorrido, de acordo com a função horária quadrática:

$$s(t) = s_0 + v_0 \cdot t + \frac{1}{2} a \cdot t^2$$

Onde $s_0$ é a posição inicial, $v_0$ a velocidade inicial e $a$ a aceleração escalar constante.

#### A Curva Parabólica
Na geometria analítica plana, qualquer função polinomial de segundo grau na forma $y = c + b x + A x^2$ é representada graficamente por uma **parábola** cujo eixo de simetria é paralelo ao eixo das ordenadas (Sears et al., 2016, p. 44). Portanto, no gráfico $s \times t$, a curva do movimento é um arco de parábola:

- O intercepto com o eixo vertical das posições ocorre no instante $t = 0$, identificando a posição inicial $s_0$.
- Os cruzamentos com o eixo horizontal dos tempos (raízes da equação $s(t) = 0$), caso existam, determinam os instantes em que o corpo passa pela origem das posições da trajetória ($s = 0$).

#### Concavidade da Parábola e o Sinal da Aceleração
O sentido da concavidade da parábola é regido exclusivamente pelo sinal do coeficiente do termo quadrático, que na função horária da cinemática é a constante $\frac{a}{2}$ (Sears et al., 2016, p. 44):

- **Aceleração Positiva ($a > 0$):** A concavidade da parábola é voltada para cima ($\cup$). A taxa de variação da posição está aumentando. Se o corpo possuir velocidade inicial negativa, ele primeiro reduz sua velocidade até parar e depois acelera para frente.
- **Aceleração Negativa ($a < 0$):** A concavidade da parábola é voltada para baixo ($\cap$). A taxa de variação da posição está diminuindo. Se o corpo possuir velocidade inicial positiva, ele sobe/avança perdendo velocidade até parar momentaneamente e depois recua acelerando no sentido retrógrado.

#### O Vértice da Parábola e a Inversão do Sentido do Movimento
O elemento geométrico mais relevante da parábola cinemática é o seu **vértice** ($V$). Em termos físicos, a inclinação de uma reta tangente à curva $s \times t$ em qualquer ponto representa a velocidade instantânea do corpo naquele instante (Nussenzveig, 2013, p. 27).

No ponto de vértice da parábola, a reta tangente é perfeitamente horizontal, possuindo declividade nula. Isso indica que, no instante correspondente ao vértice, a velocidade instantânea do móvel é exatamente nula:

$$v(t_v) = 0$$

Aplicando a função da velocidade $v(t) = v_0 + a \cdot t$ no vértice:

$$0 = v_0 + a \cdot t_v \implies t_v = -\frac{v_0}{a}$$

Essa relação mostra que o instante do vértice coincide matematicamente com a abscissa do vértice da parábola calculada na álgebra elementar ($x_v = -\frac{b}{2A}$, onde $b = v_0$ e $A = \frac{a}{2}$, de modo que $2A = a$).

A coordenada temporal do vértice define, portanto, o **instante exato de inversão do sentido do movimento** (Ramalho; Ferraro; Toledo, 2014, p. 56):
- Se $a > 0$ (concavidade para cima), o vértice é um **ponto de mínimo**. Ele representa a posição mais recuada atingida pelo móvel na trajetória. Antes de $t_v$, o movimento é retrógrado retardado ($s$ diminui e $v < 0$); após $t_v$, torna-se progressivo acelerado ($s$ aumenta e $v > 0$).
- Se $a < 0$ (concavidade para baixo), o vértice é um **ponto de máximo**. Ele representa a posição mais avançada atingida pelo móvel na trajetória (por exemplo, a altura máxima em um lançamento vertical). Antes de $t_v$, o movimento é progressivo retardado ($s$ aumenta e $v > 0$); após $t_v$, torna-se retrógrado acelerado ($s$ diminui e $v < 0$).

A posição escalar do móvel no vértice ($s_v$) pode ser calculada substituindo $t_v$ na função horária da posição ou utilizando a Equação de Torricelli para $v = 0$:

$$v^2 = v_0^2 + 2 a \Delta s \implies 0 = v_0^2 + 2 a (s_v - s_0) \implies s_v = s_0 - \frac{v_0^2}{2a}$$

---

### 4. Correlação Sistemática entre os Três Diagramas

A análise cinemática completa de um MUV requer a leitura integrada dos três gráficos. Para ilustrar a interconexão das três grandezas, considere a tabela comparativa a seguir (Halliday; Resnick; Walker, 2016, p. 38):

| Propriedade / Gráfico | $a \times t$ (Aceleração) | $v \times t$ (Velocidade) | $s \times t$ (Posição) |
| :--- | :--- | :--- | :--- |
| **Tipo de Curva** | Reta horizontal | Reta oblíqua inclinada | Arco de parábola |
| **Grau da Função** | Grau zero (constante) | Primeiro grau (linear/afim) | Segundo grau (quadrática) |
| **Significado da Inclinação** | Variação da aceleração (nula) | Aceleração escalar ($a = \tan \theta$) | Velocidade instantânea ($v$) |
| **Significado da Área** | Variação da velocidade ($\Delta v$) | Deslocamento escalar ($\Delta s$) | Sem significado físico elementar |
| **Ponto Notável** | Cruzamento com eixo vertical: $a$ | Cruzamento com eixo horizontal: $v = 0$ | Vértice: velocidade nula ($v = 0$) |

---

## Exemplos (Na Prática)

### Exemplo 1: Frenagem Controlada de um Veículo Rodoviário

Um automóvel trafega em uma avenida retilínea a uma velocidade constante de $20 \text{ m/s}$ (equivalente a $72 \text{ km/h}$). No instante $t = 0$, o condutor avista um obstáculo e aciona os freios, imprimindo ao veículo uma desaceleração constante de módulo igual a $4{,}0 \text{ m/s}^2$ até a parada completa. Adote a posição do início da frenagem como origem das posições ($s_0 = 0$).

Deseja-se construir as funções horárias, determinar o instante e a distância total de parada por análise geométrica das áreas, bem como analisar o comportamento dos três gráficos cinemáticos correspondentes.

#### Passo 1: Definição dos Parâmetros e Equações Horárias
Como o veículo avança no sentido positivo da trajetória e está freando, o vetor aceleração opõe-se ao sentido do movimento. Temos:
- Posição inicial: $s_0 = 0 \text{ m}$
- Velocidade inicial: $v_0 = +20 \text{ m/s}$
- Aceleração escalar constante: $a = -4{,}0 \text{ m/s}^2$

As funções horárias do movimento durante a frenagem são:
- Aceleração: $a(t) = -4{,}0 \text{ m/s}^2$
- Velocidade: $v(t) = 20 - 4{,}0 \cdot t$
- Posição: $s(t) = 0 + 20 \cdot t + \frac{1}{2}(-4{,}0) \cdot t^2 = 20 \cdot t - 2{,}0 \cdot t^2$

#### Passo 2: Determinação do Instante de Parada
O veículo atinge o repouso no instante em que sua velocidade escalar anula-se ($v = 0$):

$$0 = 20 - 4{,}0 \cdot t_{\text{parada}} \implies 4{,}0 \cdot t_{\text{parada}} = 20 \implies t_{\text{parada}} = 5{,}0 \text{ s}$$

#### Passo 3: Análise Geométrica dos Gráficos

##### 1. Gráfico $a \times t$:
O gráfico é um segmento de reta horizontal situado na ordenada $a = -4{,}0 \text{ m/s}^2$, compreendido entre $t = 0$ e $t = 5{,}0 \text{ s}$.
A área retangular delimitada entre a reta e o eixo temporal é:

$$\text{Área} = \text{base} \times \text{altura} = (5{,}0 \text{ s}) \times (-4{,}0 \text{ m/s}^2) = -20 \text{ m/s}$$

Essa área confirma com rigor que a variação de velocidade no intervalo foi $\Delta v = v_{\text{final}} - v_0 = 0 - 20 = -20 \text{ m/s}$.

##### 2. Gráfico $v \times t$:
A curva é uma reta oblíqua descendente que parte do ponto $(0, 20)$ no eixo vertical e intercepta o eixo horizontal no ponto $(5{,}0, 0)$.
A declividade da reta é calculada por:

$$\text{Declividade} = \frac{\Delta v}{\Delta t} = \frac{0 - 20}{5{,}0 - 0} = -4{,}0 \text{ m/s}^2$$

A região delimitada entre a reta da velocidade e o eixo dos tempos entre $t = 0$ e $t = 5{,}0 \text{ s}$ é um **triângulo retângulo**:
- Base: $\Delta t = 5{,}0 \text{ s}$
- Altura: $v_0 = 20 \text{ m/s}$

Calculando a área geométrica desse triângulo:

$$\text{Área} = \frac{\text{base} \times \text{altura}}{2} = \frac{5{,}0 \cdot 20}{2} = \frac{100}{2} = 50 \text{ m}$$

Pela propriedade da área, o deslocamento escalar durante a frenagem (distância de parada) é exatamente:

$$\Delta s = 50 \text{ m}$$

##### 3. Gráfico $s \times t$:
A curva da posição é um arco de parábola com concavidade voltada para baixo, uma vez que $a = -4{,}0 < 0$.
A curva parte da origem cartesiana $(0, 0)$ com inclinação acentuada positiva (já que $v_0 = +20 \text{ m/s}$). À medida que o tempo avança, a inclinação das retas tangentes à parábola diminui continuamente, tornando-se perfeitamente horizontal exatamente no instante $t_v = 5{,}0 \text{ s}$.
A posição do vértice é:

$$s_v = s(5{,}0) = 20 \cdot (5{,}0) - 2{,}0 \cdot (5{,}0)^2 = 100 - 2{,}0 \cdot 25 = 100 - 50 = 50 \text{ m}$$

O ponto $(5{,}0, 50)$ representa o ponto culminante da parábola. Como o veículo para e permanece parado a partir desse instante, a representação para $t > 5{,}0 \text{ s}$ transforma-se em uma reta horizontal na ordenada $s = 50 \text{ m}$.

---

### Exemplo 2: Lançamento Vertical para Cima no Vácuo

Uma pequena esfera metálica é lançada verticalmente para cima a partir do solo ($s_0 = 0$), com velocidade inicial de magnitude $30 \text{ m/s}$. Considere a aceleração da gravidade local constante de magnitude $g = 10 \text{ m/s}^2$ e despreze quaisquer forças dissipativas. Adote o eixo vertical apontado para cima como orientação positiva da trajetória.

Vamos realizar a modelagem matemática e geométrica da subida e descida completa da esfera até retornar ao solo.

#### Passo 1: Funções Horárias
Com o referencial orientado para cima:
- Posição inicial: $s_0 = 0 \text{ m}$
- Velocidade inicial: $v_0 = +30 \text{ m/s}$
- Aceleração escalar: $a = -g = -10 \text{ m/s}^2$

Equações do movimento:
- $a(t) = -10 \text{ m/s}^2$
- $v(t) = 30 - 10 \cdot t$
- $s(t) = 30 \cdot t - 5{,}0 \cdot t^2$

#### Passo 2: Instantes Notáveis
1. **Instante de Altura Máxima (Vértice):**
   No ponto mais alto da trajetória, a velocidade vertical anula-se instantaneamente ($v = 0$):

   $$0 = 30 - 10 \cdot t_{\text{sub}} \implies t_{\text{sub}} = 3{,}0 \text{ s}$$

2. **Instante de Retorno ao Solo:**
   O retorno ao ponto de partida ocorre quando a posição escalar volta a ser nula ($s = 0$):

   $$0 = 30 \cdot t - 5{,}0 \cdot t^2 \implies t \cdot (30 - 5{,}0 \cdot t) = 0$$

   As raízes são $t = 0$ (lançamento) e $t = 6{,}0 \text{ s}$ (retorno ao solo). Observa-se a simetria temporal rigorosa: o tempo de subida ($3{,}0 \text{ s}$) é rigorosamente igual ao tempo de descida ($3{,}0 \text{ s}$).

#### Passo 3: Construção e Interpretação dos Gráficos

##### Gráfico $a \times t$:
Uma reta horizontal contínua na ordenada $a = -10 \text{ m/s}^2$ de $t = 0$ a $t = 6{,}0 \text{ s}$. A aceleração não se altera em nenhum momento do voo, inclusive no ponto de altura máxima, onde a velocidade é zero mas a força gravitacional continua atuando com a mesma intensidade.

##### Gráfico $v \times t$:
Uma reta descendente contínua que cruza três pontos críticos:
- Início: $(0, +30)$
- Ponto de altura máxima: $(3{,}0, 0)$
- Chegada ao solo: $(6{,}0, -30)$

A análise geométrica das áreas revela:
- **Trecho de Subida ($0 \le t \le 3{,}0 \text{ s}$):**
  Triângulo no semiplano superior com base $3{,}0 \text{ s}$ e altura $+30 \text{ m/s}$:

  $$\text{Área}_1 = \frac{3{,}0 \cdot 30}{2} = +45 \text{ m}$$

  A altura máxima alcançada pela esfera é $\Delta s_{\text{subida}} = +45 \text{ m}$.

- **Trecho de Descida ($3{,}0 \le t \le 6{,}0 \text{ s}$):**
  Triângulo no semiplano inferior com base $3{,}0 \text{ s}$ e altura $-30 \text{ m/s}$:

  $$\text{Área}_2 = \frac{3{,}0 \cdot (-30)}{2} = -45 \text{ m}$$

  O deslocamento escalar na descida é $\Delta s_{\text{descida}} = -45 \text{ m}$.

- **Balanço Global:**
  O deslocamento total no intervalo de $0$ a $6{,}0 \text{ s}$ é a soma algébrica das áreas:

  $$\Delta s_{\text{total}} = \text{Área}_1 + \text{Área}_2 = (+45) + (-45) = 0 \text{ m}$$

  Isso reflete o fato de que a esfera retornou exatamente à posição inicial. Já a distância total percorrida no ar é:

  $$d = |\text{Área}_1| + |\text{Área}_2| = 45 + 45 = 90 \text{ m}$$

##### Gráfico $s \times t$:
A curva é uma parábola completa com concavidade voltada para baixo ($a = -10 < 0$).
- As raízes da parábola localizam-se em $t = 0$ e $t = 6{,}0 \text{ s}$.
- O eixo de simetria vertical passa exatamente pelo instante $t = 3{,}0 \text{ s}$.
- O vértice da parábola está localizado na coordenada $(3{,}0, 45)$, representando a altura máxima atingida.
- Para $0 \le t < 3{,}0 \text{ s}$, as retas tangentes à curva possuem inclinações positivas e decrescentes (movimento progressivo retardado). No vértice ($t = 3{,}0 \text{ s}$), a tangente é horizontal ($v = 0$). Para $3{,}0 < t \le 6{,}0 \text{ s}$, as retas tangentes inclinam-se negativamente com declividades cada vez mais íngremes para baixo (movimento retrógrado acelerado).

---

### Exemplo 3: Partícula com Inversão de Marcha em Pista Retilínea

Considere um protótipo sobre trilhos que, no instante $t = 0$, encontra-se na posição $s_0 = +16 \text{ m}$ movendo-se com velocidade inicial $v_0 = -12 \text{ m/s}$. O sistema de propulsão elétrica aplica continuamente uma aceleração constante positiva de $a = +3{,}0 \text{ m/s}^2$ durante um intervalo de $8{,}0$ segundos.

Determine o comportamento analítico do móvel, trace as características dos diagramas $a \times t$, $v \times t$ e $s \times t$, determine a menor posição atingida e calcule a distância total percorrida.

#### Passo 1: Formulação Algébrica
Parâmetros dados:
- $s_0 = +16 \text{ m}$
- $v_0 = -12 \text{ m/s}$
- $a = +3{,}0 \text{ m/s}^2$

Equações horárias:
- $a(t) = +3{,}0 \text{ m/s}^2$
- $v(t) = -12 + 3{,}0 \cdot t$
- $s(t) = 16 - 12 \cdot t + 1{,}5 \cdot t^2$

#### Passo 2: Instante de Parada e Inversão
A velocidade anula-se quando:

$$0 = -12 + 3{,}0 \cdot t_v \implies t_v = \frac{12}{3{,}0} = 4{,}0 \text{ s}$$

No intervalo de $0$ a $4{,}0 \text{ s}$, a velocidade é negativa ($v < 0$) e a aceleração é positiva ($a > 0$). Trata-se de um movimento retrógrado retardado: o protótipo desloca-se no sentido contrário à orientação da pista, freando progressivamente até parar no instante $t = 4{,}0 \text{ s}$.

No instante $t = 8{,}0 \text{ s}$ (final do intervalo):

$$v(8{,}0) = -12 + 3{,}0 \cdot (8{,}0) = -12 + 24 = +12 \text{ m/s}$$

No intervalo de $4{,}0$ a $8{,}0 \text{ s}$, tanto a velocidade quanto a aceleração são positivas ($v > 0$ e $a > 0$). Trata-se de um movimento progressivo acelerado: o protótipo acelera para a frente.

#### Passo 3: Posição do Vértice (Menor Posição Atingida)
Substituindo $t_v = 4{,}0 \text{ s}$ na função da posição:

$$s_v = s(4{,}0) = 16 - 12 \cdot (4{,}0) + 1{,}5 \cdot (4{,}0)^2 = 16 - 48 + 1{,}5 \cdot 16 = 16 - 48 + 24 = -8{,}0 \text{ m}$$

Portanto, a menor posição atingida na trajetória é $s = -8{,}0 \text{ m}$.

Na posição final ($t = 8{,}0 \text{ s}$):

$$s(8{,}0) = 16 - 12 \cdot (8{,}0) + 1{,}5 \cdot (8{,}0)^2 = 16 - 96 + 1{,}5 \cdot 64 = 16 - 96 + 96 = +16 \text{ m}$$

O móvel retorna exatamente à sua posição inicial de $+16 \text{ m}$.

#### Passo 4: Integração Geométrica pelas Áreas do Gráfico $v \times t$
A reta no gráfico $v \times t$ cruza o eixo do tempo em $t = 4{,}0 \text{ s}$. O gráfico delimita dois triângulos idênticos em dimensões geométricas:

1. **Primeiro Triângulo ($0$ a $4{,}0 \text{ s}$):**
   Localizado abaixo do eixo dos tempos (velocidade negativa):
   - Base: $4{,}0 \text{ s}$
   - Altura: $-12 \text{ m/s}$

   $$\text{Área}_1 = \frac{4{,}0 \cdot (-12)}{2} = -24 \text{ m}$$

   O deslocamento na fase de ré foi $\Delta s_1 = -24 \text{ m}$. O móvel partiu de $s_0 = 16 \text{ m}$ e recuou $24 \text{ m}$, atingindo $s = 16 - 24 = -8{,}0 \text{ m}$, o que corrobora a posição do vértice.

2. **Segundo Triângulo ($4{,}0$ a $8{,}0 \text{ s}$):**
   Localizado acima do eixo dos tempos (velocidade positiva):
   - Base: $8{,}0 - 4{,}0 = 4{,}0 \text{ s}$
   - Altura: $+12 \text{ m/s}$

   $$\text{Área}_2 = \frac{4{,}0 \cdot 12}{2} = +24 \text{ m}$$

   O deslocamento na fase de avanço foi $\Delta s_2 = +24 \text{ m}$.

- **Deslocamento Escalar Total ($\Delta s$):**

  $$\Delta s = \text{Área}_1 + \text{Área}_2 = (-24) + (+24) = 0 \text{ m}$$

- **Distância Total Percorrida ($d$):**

  $$d = |\text{Área}_1| + |\text{Área}_2| = 24 + 24 = 48 \text{ m}$$

O protótipo percorreu $24 \text{ m}$ para trás durante a frenagem e mais $24 \text{ m}$ para a frente durante a aceleração, totalizando $48 \text{ m}$ de extensão real de deslocamento sobre os trilhos.

---

## Erros Comuns

| Padrão de Erro | Explicação | Raciocínio Corretivo |
| :--- | :--- | :--- |
| Confundir o gráfico da posição ($s \times t$) com a trajetória física do corpo no espaço. | Alunos frequentemente supõem que, como o gráfico $s \times t$ é uma parábola, o corpo realizou uma curva parabólica tridimensional no espaço. | O gráfico cartesiano relaciona posição escalar e tempo decorrido para um movimento puramente retilíneo (unidimensional). A curva parabólica expressa a relação quadrática temporal da função de segundo grau, e não a forma geométrica da pista. |
| Supor que a aceleração é nula no instante em que o corpo inverte o sentido ($v = 0$). | No vértice do gráfico $s \times t$, ou no cruzamento do gráfico $v \times t$ com o eixo temporal, a velocidade é zero. Estudantes concluem erroneamente que a aceleração também se anulou. | No MUV, a aceleração escalar é ininterrupta e constante ($a \neq 0$). A anulação da velocidade em $t_v$ é instantânea. Se a aceleração também fosse nula, o corpo permaneceria indefinidamente em repouso estacionário. |
| Ignorar o sinal das áreas abaixo do eixo temporal no gráfico $v \times t$ ao calcular o deslocamento escalar. | Somar todas as áreas geometricamente como valores positivos ao calcular o deslocamento $\Delta s$. | A área abaixo do eixo temporal representa velocidade escalar negativa e, portanto, deslocamento retrógrado ($\Delta s < 0$). Para o deslocamento escalar, deve-se realizar a soma algébrica conservando os sinais. Apenas a distância percorrida utiliza a soma dos módulos das áreas. |
| Acreditar que a inclinação do gráfico $s \times t$ fornece a aceleração do corpo. | Confundir as propriedades geométricas do gráfico $v \times t$ com as do gráfico $s \times t$. | A inclinação da reta tangente ao gráfico $s \times t$ fornece a velocidade instantânea ($v$). A aceleração é informada pela concavidade da parábola (para cima $a > 0$, para baixo $a < 0$) e calculada numericamente apenas pela inclinação da reta no gráfico $v \times t$. |
| Interpretar qualquer reta inclinada no gráfico $s \times t$ como indicativo de MUV. | Não atentar para os eixos do gráfico e identificar uma reta oblíqua como movimento variado. | Uma reta oblíqua no gráfico $s \times t$ representa uma função afim de posição, correspondente a uma velocidade constante ($v = \text{constante}$) e aceleração nula, o que caracteriza o Movimento Uniforme (MU). O MUV em $s \times t$ é sempre um arco de parábola. |
| Calcular a área sob o gráfico $s \times t$ buscando grandezas cinemáticas. | Tentar calcular a área delimitada pela parábola de posição imaginando que ela represente trabalho ou velocidade. | No nível do Ensino Médio, a área sob a curva no diagrama $s \times t$ não possui significado físico elementar direto. As propriedades da área aplicam-se estritamente aos gráficos $a \times t$ (variação da velocidade) e $v \times t$ (deslocamento escalar). |

---

## Conexões Interdisciplinares

A interpretação e a construção dos gráficos da cinemática escalar conectam-se de forma direta com múltiplos ramos da ciência aplicada, tecnologia e engenharia contemporânea:

### Engenharia de Tráfego e Perícia de Acidentes
Em investigações periciais de sinistros rodoviários, os peritos analisam os dados gravados pelas unidades eletrônicas dos veículos (módulos de telemetria e caixas-pretas automotivas). A leitura do gráfico da velocidade contra o tempo permite determinar a velocidade exata no momento em que os freios foram acionados, a taxa de desaceleração média proporcionada pelos pneus sobre o pavimento e a distância efetiva de frenagem pela integração da área triangular sob a reta de desaceleração. Esses parâmetros confirmam se os limites regulamentares de velocidade foram violados ou se houve falha mecânica nos sistemas de freio ABS.

### Biomecânica e Fisiologia do Exercício
No esporte de alto rendimento, plataformas de força e sensores inerciais fixados no corpo de atletas produzem diagramas de aceleração e velocidade em tempo real. Na análise do salto vertical, o momento em que a curva de velocidade atinge zero identifica o ápice do salto (altura máxima correspondente ao vértice da parábola de posição). A simetria entre as áreas positivas (fase de impulsão e ascensão) e negativas (fase de queda livre) permite aos treinadores quantificar a potência muscular e a eficiência biomecânica do salto com precisão milimétrica.

### Automação, Robótica e Controle Mecânico
Em linhas de montagem industriais, servomotores que movimentam braços robóticos operam seguindo os chamados perfis de velocidade trapezoidais. Nesses perfis, a máquina acelera uniformemente até atingir a velocidade de regime, mantém essa velocidade constante por um intervalo de translação e desacelera uniformemente até o ponto exato de montagem. O planejamento da trajetória e o controle de parada dependem diretamente da decomposição da área trapezoidal do gráfico $v \times t$ para evitar choques mecânicos e desgastes nas engrenagens.

### Meteorologia e Engenharia Aeroespacial
No lançamento de balões meteorológicos estratosféricos e foguetes de sondagem de estágio único, a telemetria vertical gera leituras continuadas de aceleração. Durante a fase de queima do propelente sólido, o foguete experimenta uma ascensão acelerada cuja curva de altitude versus tempo projeta uma parábola com concavidade para cima. Após o término do combustível, o projétil ingressa em movimento sob ação gravitacional exclusiva, onde a parábola inverte sua concavidade para baixo até atingir o apogeu (vértice), permitindo às equipes de solo estimar as coordenadas exatas de resgate da carga útil instrumental.

---

## Resumo para Revisão

- **Gráfico $a \times t$ (Aceleração vs Tempo):**
  - Reta horizontal paralela ao eixo dos tempos, com ordenada constante $a \neq 0$.
  - Propriedade: $\text{Área} \stackrel{N}{=} \Delta v$ (variação da velocidade escalar). Áreas acima do eixo indicam ganho algébrico de velocidade; áreas abaixo indicam decréscimo.
- **Gráfico $v \times t$ (Velocidade vs Tempo):**
  - Reta oblíqua inclinada regida pela função $v(t) = v_0 + a \cdot t$.
  - Intercepto vertical em $t = 0$ fornece a velocidade inicial $v_0$.
  - Intercepto com o eixo horizontal em $v = 0$ indica o instante de inversão de sentido ($t_{inv} = -v_0 / a$).
  - Propriedade da Inclinação: $\tan \theta = \frac{\Delta v}{\Delta t} \stackrel{N}{=} a$ (aceleração escalar constante).
  - Propriedade da Área: $\text{Área} \stackrel{N}{=} \Delta s$ (deslocamento escalar).
  - A distância total percorrida é a soma dos módulos das áreas: $d = |\text{Área}_1| + |\text{Área}_2|$.
- **Gráfico $s \times t$ (Posição vs Tempo):**
  - Arco de parábola regido pela função quadrática $s(t) = s_0 + v_0 \cdot t + \frac{1}{2} a \cdot t^2$.
  - Concavidade para cima se $a > 0$; concavidade para baixo se $a < 0$.
  - A inclinação da reta tangente à curva em qualquer instante representa a velocidade instantânea ($v$).
  - O vértice da parábola ocorre em $t_v = -v_0 / a$, momento em que a tangente é horizontal e a velocidade anula-se ($v = 0$). O vértice corresponde ao ponto de retorno ou inversão do sentido de movimento.
- **Continuidade do Conteúdo:**
  - Para a transição ao próximo objeto de conhecimento deste capítulo, consulte [Queda Livre e Lançamento Vertical](fis1-c06-obj3-queda-livre.md).

---

## Referências

- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular: Educação é a Base**. Brasília: MEC/SEB, 2018.
- HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. **Fundamentos de Física: Mecânica**. v. 1. 10. ed. Rio de Janeiro: LTC, 2016.
- NUSSENZVEIG, Herch Moysés. **Curso de Física Básica: Mecânica**. v. 1. 5. ed. São Paulo: Blucher, 2013.
- RAMALHO, Francisco; FERRARO, Nicolau Gilberto; TOLEDO, Paulo Antônio de. **Os Fundamentos da Física: Mecânica**. v. 1. 11. ed. São Paulo: Moderna, 2014.
- SEARS, Francis; ZEMANSKY, Mark W.; YOUNG, Hugh D.; FREEDMAN, Roger A. **Física I: Mecânica**. 14. ed. São Paulo: Pearson Education do Brasil, 2016.
- TIPLER, Paul A.; MOSCA, Gene. **Física para Cientistas e Engenheiros: Mecânica, Oscilações e Ondas, Termodinâmica**. v. 1. 6. ed. Rio de Janeiro: LTC, 2009.

---
> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`fis1-c06-obj2-graficos-muv-exercicios.md`) utilizando a skill **Exercise Creator**.

---
série: "1ª Série"
disciplina: "Física"
unidade_temática: "Mecânica (Cinemática)"
objeto_de_conhecimento: "Funções Horárias da Velocidade e da Posição no MUV"
habilidades: "EM13CNT101, EM13CNT204"
pré-requisitos: "fis1-c04-obj1-aceleracao-escalar"
nível_dificuldade: "Intermediário"
tempo_estimado_de_leitura: "40 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["MUV", "Função Horária da Velocidade", "Função Horária da Posição", "Inversão de Sentido", "Propriedades Gráficas", "Aceleração Escalar Constante"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC); RAMALHO, FERRARO & TOLEDO; HALLIDAY, RESNICK & WALKER; NUSSENZVEIG; TIPLER & MOSCA; SEARS & ZEMANSKY"
---

# Funções Horárias da Velocidade e da Posição no MUV

## Conceitos

### 1. Contexto Epistemológico e a Modelagem do Movimento Uniformemente Variado

O desenvolvimento da cinemática clássica no século XVII representou uma das mais profundas transformações epistemológicas na história do pensamento científico. Sob a influência milenar da física aristotélica, o movimento era concebido como um processo que dependia da atuação ininterrupta de forças propulsoras externas para ser mantido, de modo que a velocidade de queda de um corpo seria diretamente proporcional à sua massa. Esse paradigma foi superado pelos trabalhos empíricos e matemáticos de Galileu Galilei, que recorreu a planos inclinados cuidadosamente polidos e a medições de tempo por escoamento de água para demonstrar que, desconsiderada a resistência dos fluidos, todos os corpos caem com uma taxa constante de variação temporal de velocidade (Nussenzveig, 2013, p. 21).

Na perspectiva contemporânea do Ensino Médio, estruturada pelas diretrizes da Base Nacional Comum Curricular (BNCC), a modelagem matemática de movimentos constitui competência basilar para que os estudantes desenvolvam a capacidade de prever trajetórias, estimar grandezas físicas e avaliar criticamente tecnologias e sistemas de transporte presentes no cotidiano (Brasil, 2018, p. 546).

O Movimento Uniformemente Variado (MUV) é definido estritamente como aquele em que uma partícula descreve uma trajetória qualquer mantendo sua aceleração escalar instantânea constante e não nula ($a = \text{constante} \neq 0$). Em virtude dessa invariância temporal, a aceleração escalar média calculada em qualquer intervalo de tempo coincide precisamente com a aceleração escalar instantânea do móvel (Ramalho; Ferraro; Toledo, 2014, p. 74):

$$a_m = a = \text{constante} \neq 0$$

Essa premissa fundamental implica que a velocidade escalar da partícula varia em quantias idênticas para intervalos de tempo iguais sucessivos. A descrição completa do estado cinemático desse sistema requer o estabelecimento de duas leis temporais determinísticas: a Função Horária da Velocidade, que estabelece como a velocidade escalar se modifica em função do tempo, e a Função Horária da Posição, que mapeia a localização espacial da partícula ao longo de sua trajetória orientada.

---

### 2. Dedução Analítica da Função Horária da Velocidade

A construção formal da Função Horária da Velocidade decorre diretamente da própria definição operacional de aceleração escalar. Considere uma partícula em movimento com aceleração constante $a$. Fixa-se um referencial temporal no qual a observação é deflagrada no instante inicial $t_0 = 0$, momento em que a partícula registra uma velocidade escalar inicial denotada por $v_0$.

Em um instante de tempo posterior genérico $t$, a partícula atinge uma velocidade escalar instantânea $v$. O intervalo de tempo transcorrido é dado por $\Delta t = t - t_0 = t - 0 = t$, e a variação correspondente na velocidade escalar é dada por $\Delta v = v - v_0$.

Aplicando a definição de aceleração escalar média, e reconhecendo que no MUV a aceleração é rigorosamente invariante ($a = a_m$):

$$a = \frac{\Delta v}{\Delta t} = \frac{v - v_0}{t - 0}$$

Multiplicando ambos os membros da igualdade pelo intervalo de tempo $t$, obtemos:

$$a \cdot t = v - v_0$$

Isolando a velocidade escalar final $v$ no primeiro membro, estabelece-se a célebre Função Horária da Velocidade no MUV (Halliday; Resnick; Walker, 2016, p. 28):

$$v(t) = v_0 + a \cdot t$$

#### 2.1 Estrutura Algébrica e Significado Físico dos Coeficientes

Do ponto de vista puramente algébrico, a relação $v(t) = v_0 + a \cdot t$ configura uma função polinomial do 1º grau (função afim) em relação à variável independente $t$. Na representação padrão da geometria analítica ($y = ax + b$), o papel das variáveis e dos coeficientes é mapeado com extrema precisão física:

1. **Variável Independente ($t$):** Representa o tempo transcorrido desde o marco inicial da contagem dos cronômetros ($t \geq 0$). Dimensionalmente expressa em segundos ($\text{s}$) no Sistema Internacional de Unidades (SI).
2. **Variável Dependente ($v$):** Representa a velocidade escalar instantânea da partícula no instante $t$, expressa em metros por segundo ($\text{m/s}$).
3. **Coeficiente Linear ($v_0$):** Corresponde à ordenada do ponto em que a reta intercepta o eixo vertical no instante $t = 0$. Traduz a condição inicial de rapidez e sentido da partícula no marco zero da observação.
4. **Coeficiente Angular ($a$):** Corresponde à taxa de variação temporal da velocidade (declividade da reta), cuja unidade é o metro por segundo ao quadrado ($\text{m/s}^2$). Se $a > 0$, a velocidade escalar é uma função estritamente crescente do tempo; se $a < 0$, a função é estritamente decrescente (Tipler; Mosca, 2009, p. 33).

---

### 3. Análise Geométrica e Propriedades do Gráfico Velocidade $\times$ Tempo ($v \times t$)

A representação cartesiana da Função Horária da Velocidade fornece ferramentas analíticas poderosas para a cinemática escalar. Ao construir o diagrama da velocidade escalar no eixo das ordenadas em função do tempo no eixo das abscissas ($v \times t$), o comportamento linear do MUV traduz-se invariavelmente em uma reta inclinada não paralela ao eixo temporal.

```
       v ^
         |         / Reta com a > 0
         |        /
      v0 +-------/ 
         |      /
         |     /
       0 +----+---------> t
         |   /
         |  /  Reta com a < 0
```

#### 3.1 O Coeficiente Angular como Medida da Aceleração

Em qualquer reta no plano cartesiano, a inclinação em relação ao eixo horizontal é medida trigonometricamente pela tangente do ângulo de inclinação $\alpha$. Tomando dois pontos distintos sobre a reta, $P_1 = (t_1, v_1)$ e $P_2 = (t_2, v_2)$:

$$\tan(\alpha) = \frac{\Delta v}{\Delta t} = \frac{v_2 - v_1}{t_2 - t_1}$$

Como a razão $\frac{\Delta v}{\Delta t}$ é idêntica à aceleração escalar $a$, enuncia-se a propriedade geométrica fundamental: em um gráfico $v \times t$, a declividade da reta é numericamente igual à aceleração escalar da partícula (Ramalho; Ferraro; Toledo, 2014, p. 76):

$$a \stackrel{N}{=} \tan(\alpha)$$

onde o símbolo $\stackrel{N}{=}$ denota igualdade numérica entre grandezas de naturezas físicas distintas (a tangente trigonométrica é adimensional, enquanto a aceleração possui dimensão $[L][T]^{-2}$).

#### 3.2 O Ponto de Inversão de Movimento no Gráfico $v \times t$

O ponto em que a reta corta o eixo das abscissas ($v = 0$) assinala um evento cinemático singular: o instante de inversão de sentido do movimento. Igualando a função horária a zero:

$$0 = v_0 + a \cdot t_{\text{inv}} \implies t_{\text{inv}} = -\frac{v_0}{a}$$

Para que esse instante ocorra no domínio físico dos tempos futuros ($t_{\text{inv}} > 0$), é indispensável que a velocidade inicial $v_0$ e a aceleração $a$ possuam sinais algébricos opostos ($v_0 \cdot a < 0$). Nesses casos, o móvel move-se inicialmente contra a tendência imposta pela aceleração, sofrendo uma desaceleração contínua (movimento retardado) até estagnar momentaneamente em repouso instantâneo no instante $t_{\text{inv}}$. Imediatamente após cruzar o eixo temporal, a velocidade inverte seu sinal e passa a ter o mesmo sinal da aceleração, configurando um movimento acelerado em sentido contrário (Sears et al., 2016, p. 52).

---

### 4. Dedução Analítica da Função Horária da Posição sem Cálculo Superior

Determinar a posição escalar $s$ de uma partícula no MUV em função do tempo exige superar uma dificuldade ausente no Movimento Uniforme: como a velocidade varia a cada fração de segundo, não é possível multiplicar diretamente uma velocidade fixa pelo tempo decorrido. No âmbito rigoroso do Ensino Médio, essa dedução é realizada com perfeição analítica por meio de duas abordagens complementares que prescindem integralmente do cálculo diferencial e integral: o Teorema da Velocidade Média e a Propriedade da Área no gráfico $v \times t$.

#### 4.1 O Teorema da Velocidade Média no MUV

No Movimento Uniformemente Variado, como a taxa de variação da velocidade é perfeitamente uniforme e linear, a velocidade escalar média ($v_m$) em qualquer intervalo de tempo $[0, t]$ equivale exatamente à média aritmética simples entre a velocidade inicial ($v_0$) e a velocidade final ($v$) naquele intervalo (Ramalho; Ferraro; Toledo, 2014, p. 78):

$$v_m = \frac{v_0 + v}{2}$$

Por definição geral de cinemática escalar, a velocidade média relaciona o deslocamento escalar total $\Delta s$ com o intervalo de tempo $\Delta t = t$:

$$v_m = \frac{\Delta s}{t} \implies \Delta s = v_m \cdot t$$

Igualando as duas expressões de velocidade média:

$$\Delta s = \left( \frac{v_0 + v}{2} \right) \cdot t$$

Substituindo a Função Horária da Velocidade ($v = v_0 + a \cdot t$) na expressão acima:

$$\Delta s = \left( \frac{v_0 + (v_0 + a \cdot t)}{2} \right) \cdot t$$

$$\Delta s = \left( \frac{2v_0 + a \cdot t}{2} \right) \cdot t = \left( v_0 + \frac{1}{2}a \cdot t \right) \cdot t$$

Distribuindo a multiplicação pela variável temporal $t$:

$$\Delta s = v_0 \cdot t + \frac{1}{2}a \cdot t^2$$

Lembrando que o deslocamento escalar corresponde à diferença entre a posição final $s$ e a posição inicial $s_0$ ($\Delta s = s - s_0$):

$$s - s_0 = v_0 \cdot t + \frac{1}{2}a \cdot t^2$$

Transpondo o termo $s_0$ para o segundo membro, consolida-se a Função Horária da Posição no MUV (Halliday; Resnick; Walker, 2016, p. 28):

$$s(t) = s_0 + v_0 \cdot t + \frac{1}{2}a \cdot t^2$$

#### 4.2 Dedução Geométrica pela Área do Gráfico $v \times t$

A dedução pode ser visualizada geometricamente por meio do Teorema da Área. Em um gráfico $v \times t$, a área delimitada pela curva da velocidade, pelo eixo dos tempos e pelas retas verticais correspondentes aos instantes $t_0 = 0$ e $t$ é numericamente igual ao deslocamento escalar $\Delta s$ sofrido pelo móvel (Tipler; Mosca, 2009, p. 34).

No MUV, a figura geométrica delimitada entre $0$ e $t$ é um trapézio retângulo cujas características são:
- Base menor: correspondente ao valor modular da velocidade inicial $|v_0|$;
- Base maior: correspondente ao valor modular da velocidade final instantânea $|v|$;
- Altura: correspondente ao intervalo de tempo $t$.

```
       v ^
         |        /|
       v +-------/ |
         |      /| |
         |     / | |
      v0 +----+  | | (Trapézio = Retângulo inferior + Triângulo superior)
         |    |  | |
       0 +----+--+-+-------> t
         0         t
```

A decomposição dessa região geométrica em duas figuras elementares — um retângulo inferior e um triângulo superior — revela a exata gênese de cada termo da função horária da posição:

1. **Área do Retângulo Inferior:**  
   Possui base $t$ e altura $v_0$:
   $$\text{Área}_{\text{retângulo}} = v_0 \cdot t$$
   Fisicamente, essa parcela representa o deslocamento que a partícula realizaria se tivesse mantido sua velocidade inicial inalterada ao longo de todo o intervalo (a contribuição inercial da velocidade de partida).

2. **Área do Triângulo Superior:**  
   Possui base $t$ e altura dada pela variação de velocidade $\Delta v = v - v_0 = a \cdot t$:
   $$\text{Área}_{\text{triângulo}} = \frac{\text{base} \cdot \text{altura}}{2} = \frac{t \cdot (a \cdot t)}{2} = \frac{1}{2}a \cdot t^2$$
   Fisicamente, essa parcela representa o acréscimo (ou decréscimo) de deslocamento proporcionado exclusivamente pela ação ininterrupta da aceleração ao longo do tempo.

Somando as áreas dessas duas figuras planas, obtém-se o deslocamento total:

$$\Delta s \stackrel{N}{=} \text{Área}_{\text{total}} = \text{Área}_{\text{retângulo}} + \text{Área}_{\text{triângulo}} = v_0 \cdot t + \frac{1}{2}a \cdot t^2$$

Somando a posição inicial $s_0$, recupera-se idêntica equação polinomial de segundo grau, provando a consistência lógica do modelo.

---

### 5. Análise da Parábola de Posição ($s \times t$) e o Papel dos Coeficientes

A Função Horária da Posição $s(t) = s_0 + v_0 \cdot t + \frac{1}{2}a \cdot t^2$ configura uma função quadrática padrão em relação à variável $t$:

$$s(t) = A \cdot t^2 + B \cdot t + C$$

onde os coeficientes geométricos da parábola relacionam-se diretamente com os parâmetros cinemáticos:
- $A = \frac{a}{2}$ (coeficiente de segunda ordem);
- $B = v_0$ (coeficiente de primeira ordem);
- $C = s_0$ (termo independente ou constante).

Essa correspondência dita as propriedades geométricas da curva no plano cartesiano $s \times t$ (Sears et al., 2016, p. 54):

#### 5.1 Concavidade e o Sinal da Aceleração

A concavidade do arco parabólico é governada exclusivamente pelo sinal do coeficiente de segunda ordem $A = \frac{a}{2}$:
- Se $a > 0$, a concavidade é voltada para cima ($\cup$). O móvel sofre uma aceleração orientada no sentido positivo da trajetória.
- Se $a < 0$, a concavidade é voltada para baixo ($\cap$). O móvel sofre uma aceleração orientada no sentido negativo da trajetória.

É fundamental reiterar que a curvatura parabólica do gráfico $s \times t$ retrata a posição em função do tempo, e **não** a trajetória espacial da partícula no espaço real. Uma partícula em movimento puramente retilíneo (como uma esfera em um tubo horizontal) apresentará um gráfico temporal perfeitamente parabólico se estiver sob aceleração constante (Nussenzveig, 2013, p. 23).

#### 5.2 O Significado da Posição Inicial ($s_0$) e da Velocidade Inicial ($v_0$)

- **Posição Inicial ($s_0$):** É a ordenada do ponto em que a curva intercepta o eixo vertical da posição no instante $t = 0$.
- **Velocidade Inicial ($v_0$):** Representa geometricamente a declividade da reta tangente à parábola no exato instante $t = 0$. Se $v_0 > 0$, a curva parte com inclinação ascendente; se $v_0 < 0$, a curva parte com inclinação descendente; se $v_0 = 0$ (partida do repouso), a reta tangente em $t = 0$ é perfeitamente horizontal, indicando que o vértice da parábola coincide com o instante inicial.

---

### 6. O Vértice da Parábola e a Inversão do Sentido do Movimento

Uma das questões centrais na análise cinemática consiste na determinação do ponto em que a partícula atinge o afastamento extremo em relação à origem e inverte o sentido de seu deslocamento ao longo da trajetória orientada.

#### 6.1 Condição Cinemática de Inversão

Em uma trajetória unidimensional contínua, para que um corpo passe de um movimento progressivo ($v > 0$) para um movimento retrógrado ($v < 0$), ou vice-versa, sua velocidade escalar instantânea deve necessariamente anular-se em um instante intermediário (Ramalho; Ferraro; Toledo, 2014, p. 80):

$$v(t_v) = 0$$

Esse estado momentâneo é denominado repouso instantâneo. Note-se que repouso instantâneo **não** significa ausência de aceleração: a aceleração continua agindo com valor constante $a \neq 0$, sendo ela a responsável por alterar a velocidade de valores positivos para negativos (ou o inverso).

#### 6.2 Determinação Algébrica do Instante do Vértice ($t_v$)

Substituindo a condição $v = 0$ na Função Horária da Velocidade:

$$0 = v_0 + a \cdot t_v \implies t_v = -\frac{v_0}{a}$$

Comparando com a expressão analítica do vértice de uma função quadrática geral $y = Ax^2 + Bx + C$, cuja abscissa é dada por $x_v = -\frac{B}{2A}$:

$$t_v = -\frac{B}{2A} = -\frac{v_0}{2 \cdot \left(\frac{a}{2}\right)} = -\frac{v_0}{a}$$

A concordância perfeita entre a cinemática física e a álgebra da função quadrática comprova que o instante de inversão de movimento corresponde rigorosamente à coordenada temporal do vértice da parábola no gráfico $s \times t$.

#### 6.3 Determinação da Posição de Inversão ($s_v$)

Para calcular a posição escalar ocupada pelo móvel no instante de inversão, substitui-se $t_v = -\frac{v_0}{a}$ na Função Horária da Posição:

$$s_v = s(t_v) = s_0 + v_0 \cdot \left( -\frac{v_0}{a} \right) + \frac{1}{2}a \cdot \left( -\frac{v_0}{a} \right)^2$$

Desenvolvendo os produtos algébricos:

$$s_v = s_0 - \frac{v_0^2}{a} + \frac{1}{2}a \cdot \frac{v_0^2}{a^2} = s_0 - \frac{v_0^2}{a} + \frac{v_0^2}{2a}$$

Reduzindo os termos fracionários ao mesmo denominador comum $2a$:

$$s_v = s_0 + \frac{-2v_0^2 + v_0^2}{2a} = s_0 - \frac{v_0^2}{2a}$$

A posição $s_v$ representa:
- Um ponto de **máximo** absoluto para a posição se $a < 0$ (a parábola tem concavidade para baixo e o corpo atinge o maior valor numérico de posição antes de retornar);
- Um ponto de **mínimo** absoluto para a posição se $a > 0$ (a parábola tem concavidade para cima e o corpo atinge a menor posição antes de avançar).

---

## Exemplos (Na Prática)

### Exemplo 1: Estudo Cinemático Completo e Determinação da Inversão

Um ponto material desloca-se sobre uma trajetória retilínea orientada em metros, tendo seu movimento monitorado por sensores de telemetria a partir do instante $t = 0\text{ s}$. A função horária da posição registrada no Sistema Internacional de Unidades é dada por:

$$s(t) = 32 - 12\cdot t + t^2 \quad (\text{SI})$$

Pede-se determinar:
a) A posição inicial ($s_0$), a velocidade inicial ($v_0$) e a aceleração escalar ($a$);  
b) A função horária da velocidade escalar $v(t)$;  
c) O instante e a posição em que ocorre a inversão de sentido do movimento;  
d) Os instantes em que o ponto material cruza a origem dos espaços ($s = 0$);  
e) A classificação detalhada do movimento nos intervalos $[0, t_v[$ e $]t_v, \infty[$.

#### Resolução Passo a Passo:

**Etapa 1: Identificação dos parâmetros fundamentais**  
Comparando a equação fornecida com a forma canônica da função quadrática da posição no MUV:

$$s(t) = s_0 + v_0 \cdot t + \frac{1}{2}a \cdot t^2$$

$$s(t) = 32 - 12\cdot t + 1\cdot t^2$$

Extraem-se os coeficientes termo a termo:
- Termo independente: $s_0 = 32\text{ m}$;
- Termo de primeiro grau: $v_0 = -12\text{ m/s}$;
- Termo de segundo grau: $\frac{1}{2}a = 1 \implies a = 2\cdot 1 = 2\text{ m/s}^2$.

**Etapa 2: Montagem da função horária da velocidade**  
Aplicando a equação geral da velocidade $v(t) = v_0 + a \cdot t$:

$$v(t) = -12 + 2\cdot t \quad (\text{SI})$$

**Etapa 3: Instante e posição de inversão**  
A inversão do sentido de deslocamento requer repouso instantâneo ($v = 0$):

$$0 = -12 + 2\cdot t_v \implies 2\cdot t_v = 12 \implies t_v = 6\text{ s}$$

Como $t_v = 6\text{ s} > 0$, a inversão efetivamente ocorre durante o transcurso temporal observado.  
Para encontrar a localização espacial desse evento, substitui-se $t = 6\text{ s}$ na função da posição:

$$s_v = s(6) = 32 - 12\cdot(6) + (6)^2$$

$$s_v = 32 - 72 + 36 = -4\text{ m}$$

Portanto, o móvel inverte o sentido de seu movimento exatamente aos $6\text{ segundos}$, quando atinge a posição extrema $s = -4\text{ metros}$.

**Etapa 4: Cruzamento da origem das posições ($s = 0$)**  
Igualando a equação da posição a zero:

$$t^2 - 12t + 32 = 0$$

Resolvendo a equação quadrática por fatoração ou discriminante de Bhaskara:

$$\Delta = (-12)^2 - 4\cdot 1\cdot 32 = 144 - 128 = 16$$

$$t = \frac{-(-12) \pm \sqrt{16}}{2\cdot 1} = \frac{12 \pm 4}{2}$$

$$t_1 = \frac{12 - 4}{2} = 4\text{ s}$$

$$t_2 = \frac{12 + 4}{2} = 8\text{ s}$$

O móvel passa pela origem em dois momentos distintos: no instante $t = 4\text{ s}$ (deslocando-se em sentido retrógrado, rumo a $-4\text{ m}$) e no instante $t = 8\text{ s}$ (deslocando-se em sentido progressivo, após ter invertido o sentido no instante $t = 6\text{ s}$).

**Etapa 5: Classificação dinâmica dos intervalos**  
- No intervalo $0 \leq t < 6\text{ s}$: a velocidade é negativa ($v < 0$) e a aceleração é positiva ($a = +2\text{ m/s}^2$). Como os sinais são contrários ($v \cdot a < 0$), o movimento é **retrógrado e retardado** (o corpo caminha no sentido negativo reduzindo sua rapidez até parar).
- No instante $t = 6\text{ s}$: repouso instantâneo ($v = 0$), invertendo o sentido de deslocamento.
- No intervalo $t > 6\text{ s}$: a velocidade é positiva ($v > 0$) e a aceleração continua positiva ($a = +2\text{ m/s}^2$). Com sinais coincidentes ($v \cdot a > 0$), o movimento é **progressivo e acelerado** (o corpo avança no sentido positivo ganhando rapidez contínua).

---

### Exemplo 2: O Problema do Encontro entre Dois Móveis (MU versus MUV)

Em uma rodovia retilínea monitorada, um caminhão de carga (Móvel A) trafega com velocidade escalar rigorosamente constante de $20\text{ m/s}$ (Movimento Uniforme). No instante $t = 0\text{ s}$, o caminhão cruza um posto rodoviário localizado na posição $s = 0\text{ m}$. Exatamente nesse mesmo instante, uma viatura da Polícia Rodoviária (Móvel B), que se encontrava estacionada em repouso no posto ($v_{0B} = 0$), inicia uma perseguição ao caminhão com uma aceleração escalar constante de $2,5\text{ m/s}^2$ (MUV).

Determinar:
a) As funções horárias da posição para ambos os veículos;  
b) O instante em que a viatura alcança o caminhão;  
c) A distância percorrida a partir do posto rodoviário até o ponto de ultrapassagem;  
d) A velocidade escalar da viatura no momento exato do encontro.

#### Resolução Passo a Passo:

**Etapa 1: Equacionamento das funções horárias de posição**  
- **Caminhão (Móvel A - Movimento Uniforme):**  
  Como a aceleração é nula, a lei do movimento segue a função horária do 1º grau:
  $$s_A(t) = s_{0A} + v_A \cdot t$$
  Com $s_{0A} = 0$ e $v_A = 20\text{ m/s}$:
  $$s_A(t) = 20\cdot t$$

- **Viatura (Móvel B - Movimento Uniformemente Variado):**  
  A viatura parte da mesma origem em repouso ($s_{0B} = 0$, $v_{0B} = 0$) sob aceleração constante $a_B = 2,5\text{ m/s}^2$:
  $$s_B(t) = s_{0B} + v_{0B} \cdot t + \frac{1}{2}a_B \cdot t^2$$
  $$s_B(t) = 0 + 0\cdot t + \frac{1}{2}\cdot(2,5)\cdot t^2 \implies s_B(t) = 1,25\cdot t^2$$

**Etapa 2: Aplicação da condição de encontro**  
Para que dois corpos se encontrem no espaço unidimensional, eles devem ocupar simultaneamente a mesma posição física em um determinado instante $t_{\text{enc}}$:

$$s_A(t_{\text{enc}}) = s_B(t_{\text{enc}})$$

Substituindo as funções:

$$20\cdot t_{\text{enc}} = 1,25\cdot t_{\text{enc}}^2$$

Reagrupando em uma equação do segundo grau incompleta:

$$1,25\cdot t_{\text{enc}}^2 - 20\cdot t_{\text{enc}} = 0$$

Colocando o termo temporal em evidência:

$$t_{\text{enc}} \cdot (1,25\cdot t_{\text{enc}} - 20) = 0$$

Essa equação fornece duas soluções matemáticas distintas:
1. $t_1 = 0\text{ s}$: corresponde ao instante inicial no posto rodoviário, quando ambos estavam emparelhados na origem;
2. $1,25\cdot t_{\text{enc}} - 20 = 0 \implies t_{\text{enc}} = \frac{20}{1,25} = 16\text{ s}$.

Portanto, o encontro decorrente da perseguição ocorre no instante $t = 16\text{ segundos}$.

**Etapa 3: Cálculo da posição de encontro**  
Substituindo $t_{\text{enc}} = 16\text{ s}$ na função horária de qualquer um dos veículos (utilizaremos a do caminhão por simplicidade operacional):

$$s_{\text{enc}} = s_A(16) = 20 \cdot 16 = 320\text{ metros}$$

Verificando com a equação da viatura:

$$s_B(16) = 1,25 \cdot (16)^2 = 1,25 \cdot 256 = 320\text{ metros}$$

A concordância absoluta confirma a exatidão algébrica da resolução. O encontro ocorre a $320\text{ metros}$ do posto policial.

**Etapa 4: Velocidade da viatura no momento do alcance**  
A velocidade escalar da viatura varia linearmente conforme a função $v_B(t) = v_{0B} + a_B \cdot t = 0 + 2,5\cdot t$. No instante do encontro:

$$v_B(16) = 2,5 \cdot 16 = 40\text{ m/s}$$

Convertendo para unidades usuais de rodovia multiplicando pelo fator $3,6$:

$$40 \cdot 3,6 = 144\text{ km/h}$$

Note um resultado cinemático clássico: como a viatura partiu do repouso e encontrou um móvel com velocidade constante partindo do mesmo ponto, a velocidade instantânea da viatura no instante do encontro é exatamente o dobro da velocidade constante do móvel perseguido ($40\text{ m/s} = 2 \times 20\text{ m/s}$). Isso ocorre porque a velocidade média da viatura no intervalo foi de $\frac{0 + 40}{2} = 20\text{ m/s}$, exatamente igual à velocidade do caminhão.

---

### Exemplo 3: Lançamento Vertical no Vácuo como Aplicação das Funções Horárias

Um projétil de pesquisa é disparado verticalmente para cima a partir da borda de uma plataforma elevada localizada a $25\text{ metros}$ acima do solo horizontal. A velocidade inicial de lançamento é de $30\text{ m/s}$. Desprezando todos os efeitos de resistência do ar e adotando a aceleração da gravidade local como $g = 10\text{ m/s}^2$, com eixo vertical orientado positivamente para cima a partir do solo, determinar:
a) As funções horárias da posição vertical $y(t)$ e da velocidade $v(t)$;  
b) O tempo necessário para o projétil atingir o ponto culminante (altura máxima);  
c) O valor da altura máxima alcançada em relação ao solo;  
d) O instante em que o projétil atinge o solo horizontal;  
e) A velocidade com que ocorre o impacto contra o solo.

#### Resolução Passo a Passo:

**Etapa 1: Definição do referencial e das funções horárias**  
Adotando a origem $y = 0$ no solo e sentido positivo apontando para cima:
- Posição inicial: $y_0 = +25\text{ m}$;
- Velocidade inicial: $v_0 = +30\text{ m/s}$ (aponta para cima);
- Aceleração escalar: como a gravidade atua para baixo, contra o sentido adotado como positivo, temos $a = -g = -10\text{ m/s}^2$.

As funções horárias do movimento assumem a forma:

$$v(t) = 30 - 10\cdot t \quad (\text{SI})$$

$$y(t) = 25 + 30\cdot t - \frac{1}{2}\cdot(10)\cdot t^2 \implies y(t) = 25 + 30\cdot t - 5\cdot t^2 \quad (\text{SI})$$

**Etapa 2: Tempo de subida até a altura máxima**  
No ponto culminante da trajetória vertical, o projétil atinge o repouso instantâneo antes de iniciar a descida, logo $v = 0$:

$$0 = 30 - 10\cdot t_{\text{sub}} \implies 10\cdot t_{\text{sub}} = 30 \implies t_{\text{sub}} = 3\text{ s}$$

O projétil leva $3\text{ segundos}$ para atingir o ápice de sua trajetória.

**Etapa 3: Altura máxima em relação ao solo**  
Avaliando a função horária da posição no instante do vértice $t = 3\text{ s}$:

$$y_{\text{máx}} = y(3) = 25 + 30\cdot(3) - 5\cdot(3)^2$$

$$y_{\text{máx}} = 25 + 90 - 5\cdot 9 = 25 + 90 - 45 = 70\text{ metros}$$

O projétil atinge a altitude máxima de $70\text{ metros}$ medida a partir do nível do solo (o que representa uma elevação de $45\text{ metros}$ em relação à plataforma de disparo).

**Etapa 4: Instante de impacto com o solo**  
O solo corresponde à posição de cota nula ($y = 0$). Substituindo na função horária da posição:

$$0 = 25 + 30t - 5t^2$$

Dividindo toda a equação pelo coeficiente comum $-5$ para facilitar a resolução:

$$t^2 - 6t - 5 = 0$$

Aplicando a fórmula de Bhaskara:

$$\Delta = (-6)^2 - 4\cdot 1\cdot(-5) = 36 + 20 = 56$$

$$\sqrt{56} = \sqrt{4\cdot 14} = 2\sqrt{14} \approx 2\cdot 3,7417 = 7,48\text{ s}$$

$$t = \frac{-(-6) \pm 7,48}{2} = \frac{6 \pm 7,48}{2}$$

Descartando a raiz negativa ($t \approx -0,74\text{ s}$), que carece de significado temporal no contexto posterior ao disparo:

$$t_{\text{solo}} = \frac{6 + 7,48}{2} = \frac{13,48}{2} = 6,74\text{ segundos}$$

O projétil atinge o solo após $6,74\text{ segundos}$ de voo ininterrupto.

**Etapa 5: Velocidade de impacto no solo**  
Substituindo o instante de impacto $t = 6,74\text{ s}$ na função horária da velocidade:

$$v_{\text{solo}} = 30 - 10\cdot(6,74) = 30 - 67,4 = -37,4\text{ m/s}$$

O sinal negativo confirma com precisão física que o projétil atinge o solo movendo-se no sentido retrógrado (para baixo), com módulo de rapidez igual a $37,4\text{ m/s}$.

---

### Exemplo 4: Distinção Rigorosa entre Deslocamento Escalar ($\Delta s$) e Distância Efetiva ($d$)

Considere uma partícula cuja função da velocidade é descrita por $v(t) = 16 - 4\cdot t$ (SI), partindo da origem dos espaços $s_0 = 0$ no instante $t = 0\text{ s}$. Deseja-se calcular, para o intervalo temporal compreendido entre $t = 0$ e $t = 6\text{ s}$:
a) O deslocamento escalar sofrido ($\Delta s$);  
b) A distância total efetivamente percorrida ($d$).

#### Resolução Passo a Passo:

**Etapa 1: Análise do instante de inversão de movimento**  
A velocidade anula-se quando:

$$0 = 16 - 4\cdot t_{\text{inv}} \implies 4\cdot t_{\text{inv}} = 16 \implies t_{\text{inv}} = 4\text{ s}$$

Como o instante $t = 4\text{ s}$ pertence ao intervalo de análise $[0, 6\text{ s}]$, a partícula inverte o sentido do movimento durante o percurso. Ela avança nos primeiros 4 segundos e recua nos 2 segundos subsequentes.

**Etapa 2: Montagem da função da posição**  
Sabendo que $s_0 = 0$, $v_0 = 16\text{ m/s}$ e $a = -4\text{ m/s}^2$:

$$s(t) = 0 + 16\cdot t + \frac{1}{2}\cdot(-4)\cdot t^2 \implies s(t) = 16\cdot t - 2\cdot t^2$$

**Etapa 3: Cálculo do deslocamento escalar ($\Delta s$)**  
O deslocamento escalar depende exclusivamente das posições nos instantes inicial ($t = 0$) e final ($t = 6\text{ s}$):

$$s(0) = 0\text{ m}$$

$$s(6) = 16\cdot(6) - 2\cdot(6)^2 = 96 - 2\cdot 36 = 96 - 72 = +24\text{ metros}$$

Portanto, o deslocamento escalar no intervalo é:

$$\Delta s = s(6) - s(0) = 24 - 0 = +24\text{ metros}$$

**Etapa 4: Cálculo da distância total percorrida ($d$)**  
A distância efetiva percorrida corresponde à soma dos módulos dos deslocamentos parciais em cada etapa de movimento unidirecional:

1. **Primeiro trecho (de $t = 0$ a $t = 4\text{ s}$ - movimento progressivo):**  
   $$s(4) = 16\cdot(4) - 2\cdot(4)^2 = 64 - 32 = +32\text{ metros}$$  
   $$d_1 = |s(4) - s(0)| = |32 - 0| = 32\text{ metros}$$

2. **Segundo trecho (de $t = 4\text{ s}$ a $t = 6\text{ s}$ - movimento retrógrado):**  
   $$s(6) = +24\text{ metros}$$  
   $$d_2 = |s(6) - s(4)| = |24 - 32| = |-8| = 8\text{ metros}$$

A distância total efetivamente percorrida pelo móvel foi de:

$$d = d_1 + d_2 = 32\text{ m} + 8\text{ m} = 40\text{ metros}$$

Constata-se que a distância efetivamente percorrida ($40\text{ m}$) difere substancialmente do deslocamento escalar líquido ($\Delta s = +24\text{ m}$). Essa divergência ilustra a razão pela qual sistemas computacionais de telemetria devem segmentar o cômputo da trajetória ao redor dos pontos de inversão ($v = 0$).

---

## Erros Comuns

A tabela a seguir consolida os principais desvios conceituais e operacionais cometidos na aplicação das funções horárias do MUV, acompanhados de seus respectivos diagnósticos e raciocínios corretivos.

| Padrão de Erro | Explicação | Raciocínio Corretivo |
|---|---|---|
| **Confundir a concavidade do gráfico $s \times t$ com a trajetória física** | Supor que uma concavidade voltada para baixo indica que o corpo está despencando no espaço tridimensional. | O gráfico $s \times t$ é uma abstração bidimensional da posição escalar versus o tempo. Um automóvel em pista retilínea horizontal possui gráfico $s \times t$ curvo quando sob aceleração, embora sua trajetória física seja uma linha reta rígida. |
| **Aplicar a equação do Movimento Uniforme ($s = s_0 + v\cdot t$) em movimentos com aceleração** | Omitir o termo de aceleração quadrática ($\frac{1}{2}a t^2$) ao tentar calcular a posição final de um corpo que varia de velocidade. | A expressão $s = s_0 + v\cdot t$ é válida com exclusividade quando a aceleração escalar é nula ($a = 0$). Na presença de aceleração constante não nula, a lei física exige obrigatoriamente a função quadrática completa. |
| **Esquecer o fator fracionário $1/2$ na função da posição** | Escrever a função horária na forma incorreta $s = s_0 + v_0 t + a t^2$, dobrando o efeito real da aceleração. | O fator $\frac{1}{2}$ decorre da geometria do triângulo no gráfico $v \times t$ ($\frac{\text{base}\cdot\text{altura}}{2}$) ou da velocidade média. Ao identificar a aceleração a partir de uma equação como $s = 5 + 4t + 3t^2$, deve-se lembrar que $\frac{a}{2} = 3 \implies a = 6\text{ m/s}^2$. |
| **Assumir que repouso instantâneo ($v = 0$) implica aceleração nula ($a = 0$)** | Concluir equivocadamente que, ao parar momentaneamente para inverter o sentido, o corpo deixou de acelerar. | Se a aceleração também fosse nula no ponto de repouso, o corpo permaneceria indefinidamente parado. A aceleração constante não nula é exatamente o agente que faz a velocidade mudar de sinal e continuar evoluindo no tempo. |
| **Equiparar deslocamento escalar ($\Delta s$) à distância percorrida ($d$) quando há inversão** | Utilizar diretamente a fórmula de $\Delta s$ para calcular o consumo de combustível ou o desgaste de pneus em trajetos de ida e volta. | O deslocamento mede apenas a separação líquida entre a posição final e inicial. Se o móvel inverte o sentido ($v=0$), deve-se particionar o trajeto no instante do vértice e somar os módulos dos deslocamentos individuais. |
| **Associar aceleração negativa invariavelmente a movimento retardado** | Assumir que todo movimento com $a < 0$ consiste em uma frenagem mecânica. | A frenagem (movimento retardado) depende dos sinais combinados: ocorre apenas quando velocidade e aceleração têm sinais discordantes ($v \cdot a < 0$). Se a velocidade já for negativa e a aceleração for negativa, o móvel está ganhando rapidez de ré (movimento acelerado retrógrado). |

---

## Conexões Interdisciplinares

A compreensão analítica das Funções Horárias do MUV conecta-se profundamente a diversos campos do saber científico, tecnológico e social:

### 1. Matemática Pura e Aplicada (Álgebra e Geometria Analítica)
O estudo das funções horárias do MUV constitui o exemplo mais concreto e tangível para a consolidação dos conceitos de funções polinomiais afins (1º grau) e quadráticas (2º grau). As noções de coeficiente angular, intercepto ordenado, coordenadas do vértice parabólico ($-\frac{b}{2a}, -\frac{\Delta}{4a}$) e raízes reais encontram na cinemática uma manifestação física imediata. Além disso, o Teorema da Velocidade Média pavimenta intuitivamente o caminho para o Teorema do Valor Médio, permitindo aos estudantes compreenderem como taxas de variação discretas convergem para modelos contínuos de modelagem matemática.

### 2. Engenharia de Tráfego e Mobilidade Urbana
O planejamento de redes viárias e a parametrização de equipamentos de segurança dependem umbilicalmente das funções horárias da velocidade e posição. A temporização da fase amarela nos semáforos metropolitanos é calibrada considerando a velocidade regulamentar da via ($v_0$) e a desaceleração média confortável dos veículos ($a$), definindo a chamada "zona de dilema": o intervalo espacial no qual o motorista nem consegue frear com segurança antes da faixa de pedestres, nem consegue cruzar o cruzamento antes do sinal vermelho sem manter aceleração constante.

### 3. Computação Gráfica e Motores de Física (Game Engines)
Em ambientes digitais de simulação, desenvolvimento de jogos eletrônicos e renderização tridimensional (como nos motores Unity e Unreal Engine), o cálculo da posição de personagens, veículos e projéteis é executado iterativamente quadro a quadro (frame rate). Embora algoritmos numéricos como o método de Verlet ou a integração de Euler sejam utilizados em tempo real, a base física que calibra a consistência dos movimentos sob gravidade constante apoia-se estritamente na função quadrática de posição $s(t) = s_0 + v_0 t + \frac{1}{2}at^2$.

### 4. Biomecânica do Esporte e Cinesiologia
Na análise de atletas de alto rendimento — como velocistas de 100 metros rasos ou saltadores em distância —, câmeras de alta velocidade acopladas a softwares de rastreamento óptico decompõem o movimento corporal em eixos ortogonais. A fase de impulsão contra o solo e a subsequente trajetória do centro de massa durante o voo são modeladas por funções horárias quadráticas, permitindo aos fisiologistas otimizar o ângulo de descolagem e o trabalho muscular desenvolvido pelos membros inferiores para maximizar o alcance horizontal e a altura máxima.

---

## Resumo para Revisão

- **Definição de MUV:** Movimento em que a aceleração escalar instantânea permanece constante e não nula ($a = \text{constante} \neq 0$). A aceleração instantânea coincide com a aceleração média em qualquer intervalo.
- **Função Horária da Velocidade:** Expressa por $v(t) = v_0 + a \cdot t$. É uma função afim do 1º grau. Seu gráfico $v \times t$ é uma reta inclinada cuja declividade fornece a aceleração ($a \stackrel{N}{=} \tan\alpha$).
- **Função Horária da Posição:** Expressa por $s(t) = s_0 + v_0 \cdot t + \frac{1}{2}a \cdot t^2$. É uma função quadrática do 2º grau. Seu gráfico $s \times t$ é uma parábola cuja concavidade é governada pelo sinal da aceleração ($a > 0 \implies \cup$, $a < 0 \implies \cap$).
- **Origem dos Termos da Posição:** Pelo gráfico $v \times t$, o deslocamento $\Delta s$ equivale à área de um trapézio retângulo, composto por um retângulo de contribuição da velocidade inicial ($v_0 t$) e um triângulo de contribuição da aceleração ($\frac{1}{2}at^2$).
- **Inversão de Movimento:** Ocorre quando a velocidade escalar anula-se momentaneamente ($v = 0$). O instante correspondente é a abscissa do vértice da parábola ($t_v = -\frac{v_0}{a}$). A posição de inversão é $s_v = s_0 - \frac{v_0^2}{2a}$.
- **Condição para Inversão Futura:** Exige que a velocidade inicial e a aceleração possuam sinais contrários ($v_0 \cdot a < 0$), caracterizando uma etapa inicial de movimento retardado.
- **Tópico Subsequente:** [Equação de Torricelli no MUV](fis1-c04-obj3-equacao-torricelli.md).

---
## Referências

- BRASIL. Ministério da Educação. Base Nacional Comum Curricular. Brasília: MEC, 2018.
- HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. Fundamentos de Física: Mecânica. 10. ed. Rio de Janeiro: LTC, 2016. v. 1.
- NUSSENZVEIG, Herch Moysés. Curso de Física Básica 1: Mecânica. 5. ed. São Paulo: Blucher, 2013.
- RAMALHO, Francisco Júnior; FERRARO, Nicolau Gilberto; TOLEDO, Paulo Antônio de Soares. Os Fundamentos da Física: Mecânica. 10. ed. São Paulo: Moderna, 2014. v. 1.
- SEARS, Francis Weston; ZEMANSKY, Mark Waldo; YOUNG, Hugh D.; FREEDMAN, Roger A. Física I: Mecânica. 14. ed. São Paulo: Pearson Education do Brasil, 2016.
- TIPLER, Paul A.; MOSCA, Gene. Física para Cientistas e Engenheiros: Mecânica, Oscilações e Ondas, Termodinâmica. 6. ed. Rio de Janeiro: LTC, 2009. v. 1.

---
> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`fis1-c04-obj2-funcoes-horarias-muv-exercicios.md`) utilizando a skill **Exercise Creator**.

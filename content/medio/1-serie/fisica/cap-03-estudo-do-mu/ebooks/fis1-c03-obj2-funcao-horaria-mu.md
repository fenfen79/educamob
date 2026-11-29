---
série: "1ª Série do Ensino Médio"
disciplina: "Física"
unidade_temática: "Matéria e Energia: Mecânica e Cinemática Escalar"
objeto_de_conhecimento: "Função Horária da Posição e Encontros no MU"
habilidades: "EM13CNT101"
pré-requisitos: "fis1-c03-obj1-conceito-mu-velocidade.md"
nível_dificuldade: "Intermediário"
tempo_estimado_de_leitura: "35 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Cinemática", "Movimento Uniforme", "Função Horária da Posição", "Velocidade Escalar Constante", "Problemas de Encontro", "Ultrapassagens", "Corpos Extensos"]
fonte_bibliografica: "Base Nacional Comum Curricular (Brasil, 2018); Fundamentos de Física (Halliday; Resnick; Walker, 2016); Os Fundamentos da Física (Ramalho et al., 2014); Física I (Sears et al., 2016); Física para Cientistas e Engenheiros (Tipler; Mosca, 2009); Curso de Física Básica (Nussenzveig, 2013)"
---

# Função Horária da Posição e Encontros no Movimento Uniforme

## Conceitos

O estudo sistemático da Cinemática Clássica concentra-se na descrição geométrica e temporal dos movimentos dos corpos sem se aprofundar, em um primeiro estágio analítico, nas causas dinâmicas que os produzem ou modificam (as forças). Dentro desse arcabouço descritivo, o modelo mais elementar e fundamental é o **Movimento Uniforme (MU)**. Embora constitua uma idealização física — visto que forças dissipativas como o atrito e a resistência do ar atuam continuamente no mundo real —, o modelo uniforme fornece a base estrutural indispensável para a compreensão de trajetórias lineares previsíveis, balística preliminar, engenharia de tráfego, navegação aeroespacial e telecomunicações (Halliday; Resnick; Walker, 2016, p. 22).

Como preconiza a Base Nacional Comum Curricular (Brasil, 2018, p. 546), a formalização dos modelos de movimento no Ensino Médio permite aos estudantes analisar fenômenos cotidianos por meio de funções matemáticas, desenvolvendo a capacidade preditiva de identificar parâmetros determinísticos no tempo e no espaço conforme delimitado pela habilidade EM13CNT101.

---

### 1. A Natureza do Movimento Uniforme

Diz-se que um ponto material realiza um **Movimento Uniforme** quando sua velocidade escalar instantânea ($v$) permanece rigorosamente invariável ao longo do tempo. Em outros termos, a taxa de variação da posição espacial em relação ao tempo é uma constante numérica não nula:

$$v(t) = v = \text{constante} \neq 0$$

Como a velocidade não sofre alteração em nenhum instante da trajetória, decorre uma consequência cinemática fundamental: a velocidade escalar média ($v_m$) calculada para qualquer intervalo de tempo arbitrário ($\Delta t$) é rigorosamente idêntica à velocidade escalar instantânea ($v$) em qualquer instante pertencente a esse intervalo (Ramalho et al., 2014, p. 62):

$$v_m = v$$

Do ponto de vista da mecânica newtoniana, a manutenção de uma velocidade constante e retilínea reflete o Princípio da Inércia (Primeira Lei de Newton). Para que a velocidade vetorial permaneça inalterada, tanto o seu módulo quanto sua direção e sentido devem ser conservados, o que exige trajetória retilínea — caracterizando o **Movimento Retilíneo e Uniforme (MRU)**. No regime do MU unidimensional, a aceleração escalar instantânea ($a$) é identicamente nula em todos os pontos do domínio temporal:

$$a(t) = 0$$

Em termos operacionais, o móvel percorre distâncias rigorosamente iguais em intervalos de tempo sucessivos e iguais, independentemente da duração infinitesimal ou macroscópica desses intervalos (Tipler; Mosca, 2009, p. 38).

---

### 2. Dedução Analítica da Função Horária da Posição

A meta fundamental da cinemática unidimensional consiste em estabelecer uma equação matemática que permita determinar com precisão a coordenada espacial de um corpo para qualquer instante de tempo desejado. Essa expressão algébrica recebe o nome canônico de **Função Horária da Posição** ou equação horária do espaço.

Para deduzi-la algebricamente no Ensino Médio sem recorrer ao cálculo diferencial e integral, partimos da definição clássica de velocidade escalar média ($v_m$):

$$v_m = \frac{\Delta s}{\Delta t}$$

Sendo o movimento uniforme, a velocidade escalar média coincide em magnitude e sinal com a velocidade escalar instantânea $v$:

$$v = \frac{\Delta s}{\Delta t}$$

Desdobrando as variações espaciais e temporais a partir do operador delta ($\Delta$), que denota a diferença entre o estado final e o estado inicial de uma grandeza física:

$$\Delta s = s - s_0$$
$$\Delta t = t - t_0$$

Nessas relações:
- $s$ representa a posição escalar final do móvel no instante genérico $t$;
- $s_0$ representa a posição escalar inicial (ou espaço inicial) ocupada pelo móvel no instante cronológico de referência $t_0$.

Por convenção axiomática adotada na física escolar e laboratorial, o cronômetro é disparado na origem temporal dos eventos, estabelecendo $t_0 = 0$. Com isso, a variação temporal simplifica-se diretamente para $\Delta t = t - 0 = t$. Substituindo esses elementos na razão da velocidade:

$$v = \frac{s - s_0}{t}$$

Multiplicando ambos os membros da igualdade pela variável temporal independente $t$ ($t > 0$):

$$v \cdot t = s - s_0$$

Isolando a coordenada da posição $s$ por transposição aditiva de $s_0$:

$$s = s_0 + v \cdot t$$

Essa é a **Função Horária da Posição do Movimento Uniforme**. Ela expressa a posição $s(t)$ como uma função afim (função polinomial do 1º grau) em relação à variável independente tempo $t$ (Sears et al., 2016, p. 48).

---

### 3. Significado Físico e Geométrico dos Coeficientes

A função $s(t) = s_0 + v \cdot t$ espelha a forma geral da função afim clássica da matemática elementar, $f(x) = ax + b$, permitindo correlacionar imediatamente seus coeficientes às entidades físicas do movimento:

1. **O Coeficiente Linear ($s_0$):**
   Representa a ordenada de partida no plano cartesiano, ou seja, o valor assumido pela coordenada de posição quando o tempo cronometrado é nulo ($t = 0$). Fisicamente, $s_0$ identifica o marco quilométrico ou ponto da trajetória no qual o corpo se situava no instante exato de início da observação. Trata-se de uma constante dimensional medida em metros ($\text{m}$) no Sistema Internacional de Unidades (SI).

2. **O Coeficiente Angular ($v$):**
   Representa a declividade ou inclinação da reta no gráfico da posição em função do tempo ($s \times t$). Na geometria analítica, o coeficiente angular expressa a taxa de variação da variável dependente em relação à independente:

   $$\text{declividade} = \frac{\Delta s}{\Delta t} = v$$

   Fisicamente, $v$ expressa a rapidez e o sentido com que o móvel altera sua coordenada espacial a cada unidade de tempo decorrida. No Sistema Internacional, sua unidade dimensional padrão é o metro por segundo ($\text{m/s}$).

Quanto maior for o módulo da velocidade $|v|$, mais pronunciada é a inclinação da reta em relação ao eixo horizontal do tempo, indicando que o móvel avança (ou recua) grandes distâncias em exíguos intervalos temporais (Nussenzveig, 2013, p. 18).

---

### 4. Orientação da Trajetória: Movimentos Progressivos e Retrógrados

Na cinemática escalar, o sinal algébrico da velocidade $v$ não indica "aceleração" ou "frenagem", mas sim a concordância ou discordância de sentido do movimento em relação à orientação positiva convencionada para a trajetória:

```
Sentido Retrógrado (<---)                  Sentido Progressivo (--->)
=====================[ Marco 0 ]=========================> Orientação (+)
                    Origem dos Espaços
```

- **Movimento Progressivo ($v > 0$):**
  Ocorre quando o móvel se desloca a favor do sentido positivo adotado para a trajetória orientada. À medida que o tempo cronológico transcorre ($\Delta t > 0$), os valores das coordenadas escalares aumentam continuamente ($\Delta s > 0$). Consequentemente, a função horária é estritamente crescente e a reta no gráfico $s \times t$ exibe inclinação positiva (ângulo agudo com o eixo horizontal do tempo).

- **Movimento Retrógrado ($v < 0$):**
  Ocorre quando o móvel caminha no sentido oposto ao fixado como positivo na trajetória orientada. Conforme o tempo avança ($\Delta t > 0$), as coordenadas escalares de posição decrescem progressivamente ($\Delta s < 0$). Dessa forma, a função horária é estritamente decrescente e a reta no gráfico $s \times t$ apresenta inclinação negativa (ângulo obtuso com o eixo horizontal do tempo).

É fundamental frisar que um veículo trafegando a $v = -25\text{ m/s}$ possui exatamente a mesma rapidez (módulo de $25\text{ m/s}$ ou $90\text{ km/h}$) que um veículo a $v = +25\text{ m/s}$; a única distinção reside no sentido de translação espacial ao longo da rodovia (Ramalho et al., 2014, p. 67).

---

### 5. Análise Gráfica e a Propriedade da Área sob a Curva

O comportamento do Movimento Uniforme manifesta-se através de dois diagramas cartesianos fundamentais:

#### A) O Gráfico Posição versus Tempo ($s \times t$)
Por ser uma função afim de 1º grau, a curva descrita em um plano cartesiano com o espaço no eixo das ordenadas (vertical) e o tempo no eixo das abscissas (horizontal) é obrigatoriamente um segmento retilíneo oblíquo:
- A reta intersecta o eixo vertical no ponto $(0, s_0)$.
- Se a reta cruzar o eixo horizontal das abscissas, esse ponto $(t_{origem}, 0)$ assinala a passagem do móvel pela **origem dos espaços** ($s = 0$). O instante de passagem é calculado algebricamente fazendo $s = 0$:

  $$0 = s_0 + v \cdot t_{origem} \implies t_{origem} = -\frac{s_0}{v}$$

  Esse evento somente possui significado físico se $t_{origem} \ge 0$.

#### B) O Gráfico Velocidade versus Tempo ($v \times t$) e a Propriedade da Área
Como a velocidade escalar é constante, sua representação gráfica em relação ao tempo é dada por uma reta perfeitamente horizontal, paralela ao eixo das abscissas.
- Para movimento progressivo ($v > 0$), a reta situa-se no semiplano superior ($v$ positivo).
- Para movimento retrógrado ($v < 0$), a reta situa-se no semiplano inferior ($v$ negativo).

A propriedade geométrica elementar mais poderosa da cinemática escalar estabelece que a área da região plana compreendida entre o traçado da velocidade e o eixo dos tempos, em um intervalo $\Delta t$, é **numericamente igual** ao deslocamento escalar $\Delta s$ do móvel (Halliday; Resnick; Walker, 2016, p. 25):

$$\text{Área} \stackrel{N}{=} \Delta s$$

No Movimento Uniforme, a figura geométrica delimitada é infalivelmente um retângulo de base $\Delta t$ e altura $v$. Pela fórmula da geometria euclidiana elementar:

$$\text{Área} = \text{base} \times \text{altura} = \Delta t \cdot v = v \cdot \Delta t$$

Como sabemos que $\Delta s = v \cdot \Delta t$, a correspondência geométrica é absoluta. Quando o gráfico situa-se abaixo do eixo horizontal ($v < 0$), a área considerada orientada fornece algebricamente o deslocamento escalar negativo correspondente.

---

### 6. Teoria Sistêmica dos Problemas de Encontro

Uma das aplicações analíticas mais ricas da função horária da posição reside na previsão rigorosa do instante e da posição de encontro entre dois corpos em movimento na mesma trajetória retilínea ou em pistas paralelas correlacionadas.

Considere dois corpos, denominados Móvel $A$ e Móvel $B$, que se deslocam segundo movimentos uniformes individuais. Cada um possui suas próprias condições iniciais e obedece à sua respectiva função horária:

$$s_A(t) = s_{0A} + v_A \cdot t$$
$$s_B(t) = s_{0B} + v_B \cdot t$$

O postulado cinemático do **encontro físico** estabelece que, para que dois corpos se encontrem no espaço unidimensional, eles devem ocupar rigorosamente a **mesma coordenada escalar de posição** em um **mesmo instante cronológico** compartilhado ($t_e$):

$$s_A(t_e) = s_B(t_e)$$

Substituindo as funções horárias na igualdade de encontro:

$$s_{0A} + v_A \cdot t_e = s_{0B} + v_B \cdot t_e$$

Agrupando os termos que contêm a incógnita temporal $t_e$ no primeiro membro e os termos constantes no segundo membro:

$$v_A \cdot t_e - v_B \cdot t_e = s_{0B} - s_{0A}$$
$$(v_A - v_B) \cdot t_e = s_{0B} - s_{0A}$$

Isolando o instante de encontro $t_e$:

$$t_e = \frac{s_{0B} - s_{0A}}{v_A - v_B}$$

Uma vez calculado o valor de $t_e$, determina-se a coordenada espacial de encontro ($s_e$) inserindo esse instante em qualquer uma das duas equações horárias originais:

$$s_e = s_A(t_e) = s_{0A} + v_A \cdot t_e$$

A igualdade $s_A(t_e) = s_B(t_e)$ serve como checagem analítica e prova real do resultado.

#### Interpretação Gráfica e Condições de Existência do Encontro
No diagrama $s \times t$, cada móvel é representado por uma reta de inclinação $v_A$ e $v_B$, respectivamente. O encontro corresponde ao ponto de interseção $(t_e, s_e)$ entre as retas concorrentes (Sears et al., 2016, p. 52):

1. **Retas Concorrentes ($v_A \neq v_B$):**
   Existe um único ponto de interseção. Se $t_e \ge 0$, o encontro físico ocorrerá no tempo futuro após o disparo do cronômetro. Se o cálculo matemático fornecer $t_e < 0$, o encontro não se concretizará no futuro; ele teria ocorrido em um instante hipotético pretérito se os móveis já executassem esse movimento antes de $t = 0$.

2. **Retas Paralelas Distintas ($v_A = v_B$ e $s_{0A} \neq s_{0B}$):**
   Como as velocidades são idênticas, a inclinação das retas é a mesma. A distância relativa entre eles permanece perenemente inalterada ($d = |s_{0B} - s_{0A}|$). O sistema linear não possui solução real; os móveis jamais se encontram.

3. **Retas Coincidentes ($v_A = v_B$ e $s_{0A} = s_{0B}$):**
   Os móveis partem da mesma posição com a mesma velocidade, sobrepondo-se em todos os instantes. O sistema linear é indeterminado (infinitas soluções de encontro).

---

### 7. O Método da Velocidade Relativa

Uma formulação alternativa de considerável elegância para a resolução de encontros e ultrapassagens apoia-se no conceito de **Velocidade Relativa** ($v_{rel}$). Em vez de observar os móveis a partir de um referencial inerte fixo na pista (referencial do solo), elegemos um dos móveis (por exemplo, o móvel $B$) como o referencial em relação ao qual o movimento do outro é avaliado (Tipler; Mosca, 2009, p. 41).

A velocidade escalar de $A$ em relação a $B$ é dada algebricamente por:

$$v_{rel} = v_A - v_B$$

Ao adotarmos esse referencial, o corpo $B$ é considerado estacionário em sua própria origem, e o corpo $A$ precisa percorrer uma distância relativa inicial $d_{inicial} = |s_{0B} - s_{0A}|$ para atingi-lo:

$$t_e = \frac{d_{inicial}}{|v_{rel}|}$$

A magnitude de $v_{rel}$ comporta-se conforme as orientações dos móveis:

- **Móveis em Sentidos Opostos (Aproximação Frontal):**
  Se $A$ tem movimento progressivo ($v_A > 0$) e $B$ tem movimento retrógrado ($v_B < 0$), a diferença algébrica torna-se uma soma dos módulos:

  $$|v_{rel}| = |v_A - (-|v_B|)| = |v_A| + |v_B|$$

  A rapidez de aproximação mútua é igual à soma das velocidades escalares absolutas dos dois veículos.

- **Móveis no Mesmo Sentido (Perseguição e Ultrapassagem):**
  Se ambos deslocam-se no sentido progressivo com $v_A > v_B > 0$, a velocidade relativa de aproximação é a diferença direta entre seus módulos:

  $$|v_{rel}| = v_A - v_B$$

  O tempo demandado para que $A$ alcance $B$ será $t = \frac{d_{inicial}}{v_A - v_B}$.

---

### 8. Dinâmica de Corpos Extensos: Travessias e Ultrapassagens

Até este momento, tratamos os corpos como **pontos materiais** (partículas geométricas ideais), premissa válida quando o comprimento longitudinal do móvel é insignificante diante da extensão da trajetória percorrida (por exemplo, um carro de $4\text{ metros}$ viajando entre duas cidades distantes $100\text{ quilômetros}$).

Entretanto, quando o comprimento do corpo é de ordem de grandeza comparável ao obstáculo ou aos outros veículos em cena (como composições ferroviárias de $300\text{ metros}$, bitrens rodoviários de $30\text{ metros}$ cruzando túneis ou pontes de extensão similar), o objeto passa a ser classificado como **corpo extenso**. Suas dimensões físicas não podem ser desprezadas (Ramalho et al., 2014, p. 62).

```
   Início da Travessia: Frente do trem toca o início da ponte
   [ ====== Trem (L_trem) ====== ] |======= Ponte (L_ponte) =======|
   
   Fim da Travessia: Traseira do trem abandona o fim da ponte
                                   |======= Ponte (L_ponte) =======| [ ====== Trem (L_trem) ====== ]
```

#### A) Travessia de Obstáculo Fixo (Ponte, Viaduto ou Túnel)
Para que um trem de comprimento $L_{trem}$ atravesse completamente uma ponte de comprimento $L_{ponte}$, não basta que a extremidade dianteira da locomotiva cruze a ponte. O evento "travessia completa" só é concluído quando o último vagão da composição abandona o término da ponte.

Fixando um ponto de referência qualquer do corpo extenso (por exemplo, a extremidade dianteira da locomotiva), observa-se que, para a travessia se consumar, essa dianteira deve percorrer o comprimento integral da ponte e, adicionalmente, uma distância idêntica ao próprio comprimento do trem sobre os trilhos:

$$\Delta s_{total} = L_{ponte} + L_{trem}$$

O tempo cronometrado para a travessia total à velocidade constante $v$ é dado por:

$$\Delta t_{travessia} = \frac{L_{ponte} + L_{trem}}{v}$$

#### B) Cruzamento de Dois Corpos Extensos em Sentidos Opostos
Quando dois trens de comprimentos $L_1$ e $L_2$ deslocam-se em sentidos contrários por trilhos paralelos com velocidades de módulos $v_1$ e $v_2$, o cruzamento inicia-se no instante em que suas respectivas locomotivas emparelham e finaliza-se quando suas caudas se desvencilham completamente:

$$\Delta s_{relativo} = L_1 + L_2$$
$$|v_{rel}| = v_1 + v_2$$
$$\Delta t_{cruzamento} = \frac{L_1 + L_2}{v_1 + v_2}$$

#### C) Ultrapassagem Completa de Corpos Extensos no Mesmo Sentido
Se um comboio mais rápido ($v_1$, comprimento $L_1$) ultrapassa outro mais lento ($v_2$, comprimento $L_2$) no mesmo sentido em vias paralelas:

$$\Delta s_{relativo} = L_1 + L_2$$
$$|v_{rel}| = v_1 - v_2 \quad (\text{com } v_1 > v_2)$$
$$\Delta t_{ultrapassagem} = \frac{L_1 + L_2}{v_1 - v_2}$$

---

## Exemplos (Na Prática)

A assimilação sólida dos conceitos axiomáticos exige a aplicação dedutiva e rigorosa em situações-problema modeladas. Apresentamos a seguir cinco modelos canônicos e aprofundados, solucionados passo a passo.

---

### Exemplo 1: Dedução da Função Horária e Conversão Paramétrica de Unidades

**Enunciado Teórico:**
Um veículo de testes automatizado trafega em uma pista de testes retilínea com velocidade rigorosamente constante. Sensores de telemetria registram que o móvel cruzou o marco espacial de $18\text{ km}$ no instante $t_0 = 0$, deslocando-se no sentido crescente da via. Após $20\text{ minutos}$ de trânsito ininterrupto, o veículo atinge a marcação espacial de $42\text{ km}$.
1. Determine a velocidade escalar média do veículo em $\text{km/h}$ e no Sistema Internacional ($\text{m/s}$).
2. Escreva a função horária da posição do movimento nas unidades do SI.
3. Calcule a coordenada espacial do veículo decorridos $45\text{ segundos}$ após a passagem pela posição inicial.
4. Determine o instante exato em que o veículo atinge a posição $s = 90\text{ km}$.

**Resolução Passo a Passo:**

- **Passo 1: Determinação da velocidade escalar:**
  A variação do espaço percorrido pelo veículo é dada por:
  $$\Delta s = s - s_0 = 42\text{ km} - 18\text{ km} = 24\text{ km}$$
  O intervalo de tempo fornecido é de $20\text{ minutos}$. Convertendo esse valor para horas:
  $$\Delta t = \frac{20}{60}\text{ h} = \frac{1}{3}\text{ h}$$
  Aplicando a definição de velocidade:
  $$v = \frac{\Delta s}{\Delta t} = \frac{24\text{ km}}{\frac{1}{3}\text{ h}} = 24 \cdot 3 = 72\text{ km/h}$$
  Para converter a velocidade de $\text{km/h}$ para $\text{m/s}$ (Sistema Internacional), dividimos pelo fator dimensional $3,6$ (decorrente de $1000\text{ m} / 3600\text{ s} = 1 / 3,6$):
  $$v = \frac{72}{3,6} = 20\text{ m/s}$$

- **Passo 2: Montagem da função horária no SI:**
  No Sistema Internacional, o espaço inicial $s_0$ deve ser expresso em metros:
  $$s_0 = 18\text{ km} = 18 \cdot 1000\text{ m} = 18000\text{ m}$$
  A velocidade no SI é $v = 20\text{ m/s}$. Substituindo na estrutura canônica $s = s_0 + v \cdot t$:
  $$s(t) = 18000 + 20 \cdot t \quad (\text{com } s \text{ em metros e } t \text{ em segundos})$$

- **Passo 3: Posição escalar para $t = 45\text{ s}$:**
  Substituindo $t = 45$ diretamente na função horária obtida:
  $$s(45) = 18000 + 20 \cdot (45)$$
  $$s(45) = 18000 + 900 = 18900\text{ m}$$
  Em quilômetros, a posição correspondente é $18,9\text{ km}$.

- **Passo 4: Instante para atingir a marca $s = 90\text{ km}$:**
  Expressando $90\text{ km}$ no SI, temos $s = 90000\text{ m}$. Inserindo na função horária:
  $$90000 = 18000 + 20 \cdot t$$
  $$90000 - 18000 = 20 \cdot t$$
  $$72000 = 20 \cdot t$$
  $$t = \frac{72000}{20} = 3600\text{ segundos}$$
  Convertendo para horas, $3600\text{ s} = 1\text{ hora}$. O móvel alcança o marco de $90\text{ km}$ exatamente uma hora após o início da cronometragem.

---

### Exemplo 2: Determinação Analítica e Gráfica do Encontro Frontal

**Enunciado Teórico:**
Duas composições de transporte, $A$ e $B$, circulam em uma ferrovia retilínea de via única em rota de colisão (ou em pistas paralelas perfeitamente alinhadas). No instante cronometrado $t = 0$, o trem $A$ cruza a estação situada no quilômetro $s_{0A} = 40\text{ km}$, deslocando-se no sentido progressivo da via com velocidade constante de módulo $60\text{ km/h}$. No mesmo instante $t = 0$, o trem $B$ cruza uma estação no quilômetro $s_{0B} = 220\text{ km}$, deslocando-se no sentido retrógrado (em direção a $A$) com velocidade de módulo constante de $30\text{ km/h}$.
1. Escreva as funções horárias da posição para ambos os móveis.
2. Determine o instante exato do encontro ($t_e$) em horas e minutos.
3. Calcule a posição quilométrica do encontro ($s_e$).
4. Confirme o resultado utilizando o método da velocidade relativa.

**Resolução Passo a Passo:**

- **Passo 1: Estabelecimento das funções horárias:**
  Adotando o referencial quilométrico crescente da ferrovia:
  - Móvel $A$: Movimento progressivo ($v_A > 0$).
    $$s_{0A} = 40\text{ km}$$
    $$v_A = +60\text{ km/h}$$
    $$s_A(t) = 40 + 60 \cdot t$$
  - Móvel $B$: Movimento retrógrado ($v_B < 0$).
    $$s_{0B} = 220\text{ km}$$
    $$v_B = -30\text{ km/h}$$
    $$s_B(t) = 220 - 30 \cdot t$$

- **Passo 2: Determinação algébrica do instante de encontro:**
  Pela condição canônica de simultaneidade espacial do encontro:
  $$s_A(t_e) = s_B(t_e)$$
  $$40 + 60 \cdot t_e = 220 - 30 \cdot t_e$$
  Transpondo os termos algébricos:
  $$60 \cdot t_e + 30 \cdot t_e = 220 - 40$$
  $$90 \cdot t_e = 180$$
  $$t_e = \frac{180}{90} = 2\text{ horas}$$
  O encontro ocorrerá exatamente após $2\text{ horas}$ ($120\text{ minutos}$) contadas a partir do disparo conjunto dos relógios.

- **Passo 3: Posição escalar do evento:**
  Substituindo $t_e = 2\text{ h}$ na equação de $A$:
  $$s_e = 40 + 60 \cdot (2) = 40 + 120 = 160\text{ km}$$
  Realizando a checagem cruzada na equação de $B$:
  $$s_e = 220 - 30 \cdot (2) = 220 - 60 = 160\text{ km}$$
  A perfeita igualdade confirma que o evento ocorre na coordenada quilométrica $160\text{ km}$.

- **Passo 4: Validação pela Velocidade Relativa:**
  A distância inicial entre os móveis é:
  $$d_{inicial} = |s_{0B} - s_{0A}| = |220 - 40| = 180\text{ km}$$
  Como trafegam em sentidos opostos, a velocidade relativa de aproximação é a soma direta dos módulos de suas velocidades:
  $$|v_{rel}| = |v_A| + |v_B| = 60 + 30 = 90\text{ km/h}$$
  O tempo decorrido até o impacto/encontro é:
  $$t_e = \frac{d_{inicial}}{|v_{rel}|} = \frac{180\text{ km}}{90\text{ km/h}} = 2\text{ horas}$$
  A concordância integral entre as formulações valida a robustez mútua dos dois caminhos conceituais.

---

### Exemplo 3: Perseguição no Mesmo Sentido com Partidas Defasadas no Tempo

**Enunciado Teórico:**
Em uma autoestrada retilínea, um caminhão de carga pesada ($C$) passa por um posto rodoviário no quilômetro zero ($s_0 = 0$) no instante $t = 0$, mantendo velocidade escalar constante de $72\text{ km/h}$ ($20\text{ m/s}$). Exatos $15\text{ minutos}$ após a passagem do caminhão, uma viatura policial ($V$) parte do mesmo posto rodoviário em perseguição ao caminhão, desenvolvendo uma velocidade escalar constante de $108\text{ km/h}$ ($30\text{ m/s}$).
1. Calcule a distância de vantagem que o caminhão acumulou antes do início do movimento da viatura.
2. Escreva as funções horárias de ambos os veículos adotando como instante referencial comum ($t' = 0$) o momento em que a viatura policial inicia sua perseguição.
3. Determine quanto tempo a viatura leva para alcançar o caminhão a partir do momento em que parte.
4. Calcule a que distância do posto rodoviário o alcance é consumado.

**Resolução Passo a Passo:**

- **Passo 1: Cálculo da vantagem inicial do caminhão:**
  O caminhão viaja durante $\Delta t = 15\text{ minutos} = \frac{15}{60}\text{ h} = 0,25\text{ h}$ antes da partida da viatura.
  À velocidade constante de $v_C = 72\text{ km/h}$:
  $$d_{vantagem} = v_C \cdot \Delta t = 72 \cdot 0,25 = 18\text{ km}$$
  Portanto, quando a viatura policial começa a acelerar e atinge seu regime de $108\text{ km/h}$, o caminhão já se encontra na posição $s = 18\text{ km}$.

- **Passo 2: Modelagem das funções horárias no novo referencial temporal ($t'$):**
  Definindo $t' = 0$ como o instante da partida da viatura policial:
  - Para o caminhão ($C$): sua posição inicial nesse novo instante é $s_{0C} = 18\text{ km}$ e sua velocidade é $v_C = 72\text{ km/h}$.
    $$s_C(t') = 18 + 72 \cdot t'$$
  - Para a viatura ($V$): sua posição inicial é $s_{0V} = 0$ e sua velocidade é $v_V = 108\text{ km/h}$.
    $$s_V(t') = 0 + 108 \cdot t' = 108 \cdot t'$$

- **Passo 3: Determinação do tempo de alcance ($t'_e$):**
  Igualando as posições no momento do alcance:
  $$s_V(t'_e) = s_C(t'_e)$$
  $$108 \cdot t'_e = 18 + 72 \cdot t'_e$$
  $$108 \cdot t'_e - 72 \cdot t'_e = 18$$
  $$36 \cdot t'_e = 18$$
  $$t'_e = \frac{18}{36} = 0,5\text{ h}$$
  A viatura policial leva exatamente $0,5\text{ hora}$ ($30\text{ minutos}$) após sua partida para alcançar o caminhão.

- **Passo 4: Coordenada quilométrica do alcance:**
  Substituindo $t'_e = 0,5\text{ h}$ na equação da viatura:
  $$s_e = 108 \cdot (0,5) = 54\text{ km}$$
  Verificando na equação do caminhão:
  $$s_e = 18 + 72 \cdot (0,5) = 18 + 36 = 54\text{ km}$$
  O alcance é consumado exatamente no quilômetro $54$ da autoestrada.

---

### Exemplo 4: Travessia Completa de Túnel por Comboio Ferroviário (Corpo Extenso)

**Enunciado Teórico:**
Uma composição ferroviária de passageiros constituída por uma locomotiva e doze vagões apresenta um comprimento estrutural total de $L_{trem} = 240\text{ metros}$. O comboio aproxima-se de um túnel retilíneo escavado em uma montanha, cuja extensão é de $L_{tunel} = 960\text{ metros}$. Sabendo que o trem mantém uma velocidade constante invariável de $54\text{ km/h}$ durante toda a manobra:
1. Converta a velocidade do trem para o Sistema Internacional de Unidades ($\text{m/s}$).
2. Determine o intervalo de tempo gasto para que a frente da locomotiva atravesse completamente o túnel.
3. Deduzir o intervalo de tempo necessário para que o trem efetue a travessia integral do túnel, desde o instante em que a ponta da locomotiva penetra no túnel até o instante em que o último engate do último vagão sai dele completamente.

**Resolução Passo a Passo:**

- **Passo 1: Conversão da velocidade:**
  Dividindo a velocidade por $3,6$:
  $$v = \frac{54}{3,6} = 15\text{ m/s}$$

- **Passo 2: Tempo para a frente da locomotiva transpor o túnel:**
  A dianteira da locomotiva atua como um ponto material. Para que ela atravesse o túnel, deve percorrer exclusivamente o comprimento longitudinal do próprio túnel:
  $$\Delta s_1 = L_{tunel} = 960\text{ m}$$
  Como a velocidade é constante:
  $$\Delta t_1 = \frac{\Delta s_1}{v} = \frac{960}{15} = 64\text{ segundos}$$
  A dianteira do trem alcança a saída do túnel decorridos $64\text{ segundos}$.

- **Passo 3: Tempo para a travessia total da composição:**
  Conforme deduzido na teoria de corpos extensos, a travessia completa requer que todo o volume longitudinal do trem passe para além da saída do túnel. Tomando a frente da locomotiva como referencial móvel, ela deverá percorrer a distância correspondente à soma do comprimento do túnel com o próprio comprimento do trem:
  $$\Delta s_{total} = L_{tunel} + L_{trem} = 960\text{ m} + 240\text{ m} = 1200\text{ metros}$$
  Aplicando a equação fundamental da velocidade uniforme:
  $$\Delta t_{total} = \frac{\Delta s_{total}}{v} = \frac{1200}{15} = 80\text{ segundos}$$
  O evento integral demanda precisamente $80\text{ segundos}$ (ou $1\text{ minuto e } 20\text{ segundos}$) para que a composição abandone completamente o túnel.

---

### Exemplo 5: Ultrapassagem Completa Entre Dois Corpos Extensos em Vias Paralelas

**Enunciado Teórico:**
Dois caminhões rodotrem trafegam no mesmo sentido em duas faixas paralelas de uma rodovia retilínea. O caminhão $A$, mais veloz, possui comprimento $L_A = 30\text{ metros}$ e mantém velocidade constante de $90\text{ km/h}$ ($25\text{ m/s}$). O caminhão $B$, mais lento, possui comprimento $L_B = 20\text{ metros}$ e trafega a uma velocidade constante de $72\text{ km/h}$ ($20\text{ m/s}$).
A manobra de ultrapassagem tem início no instante exato em que a frente do pára-choque de $A$ emparelha com a traseira de $B$, e encerra-se no instante em que a traseira do caminhão $A$ livra completamente a frente do caminhão $B$.
1. Determine a velocidade relativa entre os dois caminhões durante a ultrapassagem.
2. Calcule o deslocamento relativo que o caminhão $A$ deve realizar em relação ao caminhão $B$ para concluir a ultrapassagem.
3. Determine a duração temporal total da manobra de ultrapassagem.
4. Calcule a distância real percorrida pelo caminhão $A$ sobre o asfalto durante essa ultrapassagem.

**Resolução Passo a Passo:**

- **Passo 1: Velocidade relativa:**
  Como ambos os caminhões deslocam-se no mesmo sentido, a velocidade relativa entre eles é a diferença entre seus módulos:
  $$v_{rel} = v_A - v_B = 25\text{ m/s} - 20\text{ m/s} = 5\text{ m/s}$$
  O caminhão $A$ aproxima-se e ultrapassa o caminhão $B$ com uma rapidez relativa de $5\text{ metros a cada segundo}$.

- **Passo 2: Deslocamento relativo necessário:**
  Para que o caminhão $A$ ultrapasse integralmente o caminhão $B$, a frente de $A$ deve percorrer todo o comprimento do caminhão $B$ ($L_B = 20\text{ m}$) e, em seguida, avançar uma distância correspondente ao seu próprio comprimento ($L_A = 30\text{ m}$) para que sua traseira desvencilhe a dianteira de $B$:
  $$\Delta s_{rel} = L_A + L_B = 30\text{ m} + 20\text{ m} = 50\text{ metros}$$

- **Passo 3: Duração da ultrapassagem:**
  Utilizando a velocidade relativa:
  $$\Delta t_{ultrapassagem} = \frac{\Delta s_{rel}}{v_{rel}} = \frac{50\text{ m}}{5\text{ m/s}} = 10\text{ segundos}$$
  A manobra estende-se por exatos $10\text{ segundos}$.

- **Passo 4: Distância real percorrida sobre a rodovia pelo caminhão $A$:**
  Em relação ao solo (referencial inercial da pista), o caminhão $A$ desloca-se a $v_A = 25\text{ m/s}$ durante esses $10\text{ segundos}$:
  $$\Delta s_A = v_A \cdot \Delta t = 25\text{ m/s} \cdot 10\text{ s} = 250\text{ metros}$$
  Nesse mesmo intervalo, o caminhão $B$ percorreu sobre a pista:
  $$\Delta s_B = v_B \cdot \Delta t = 20\text{ m/s} \cdot 10\text{ s} = 200\text{ metros}$$
  Observe que $\Delta s_A - \Delta s_B = 250\text{ m} - 200\text{ m} = 50\text{ metros}$, exatamente a soma dos comprimentos dos dois veículos ($L_A + L_B$), demonstrando o fechamento perfeito da análise cinemática.

---

## Erros Comuns

| Padrão de Erro | Explicação Conceitual | Raciocínio Corretivo |
|---|---|---|
| **Omissão do Sinal Algébrico no Movimento Retrógrado** | Considerar as velocidades sempre como números positivos em problemas de encontro frontal, tratando $v_B$ em módulo ($+70\text{ km/h}$) na função horária de um móvel que retorna em direção à origem. | Se o corpo desloca-se em sentido contrário à orientação da trajetória, sua velocidade escalar na equação horária deve conter obrigatoriamente o sinal negativo ($s = s_0 - |v|t$). Na igualdade de posições, usar sinais incorretos transforma o problema de encontro em um falso problema de afastamento perpétuo. |
| **Incompatibilidade Paramétrica de Unidades** | Substituir o tempo medido em minutos ou segundos diretamente em funções horárias formuladas com velocidades em $\text{km/h}$, ou somar distâncias em metros com quilômetros. | Antes de qualquer resolução algébrica, padronize todas as grandezas em um único sistema coerente. Se a velocidade está em $\text{km/h}$ e o tempo em segundos, divida a velocidade por $3,6$ para convertê-la em $\text{m/s}$ no SI, ou converta o tempo dividindo por $3600$ para expressá-lo em horas. |
| **Desprezo do Tamanho do Móvel em Corpos Extensos** | Assumir que o deslocamento para cruzar uma ponte ou túnel é igual apenas à extensão do obstáculo, esquecendo que a cauda do veículo precisa livrar a estrutura. | Em problemas envolvendo composições ferroviárias, carretas ou navios, o deslocamento escalar necessário para a transposição completa é sempre a soma das dimensões do móvel e do obstáculo: $\Delta s_{total} = L_{movel} + L_{obstaculo}$. |
| **Confusão entre Espaço Inicial ($s_0$) e Distância Percorrida ($\Delta s$)** | Interpretar o termo $s_0$ como se fosse uma distância que o corpo "já percorreu" no passado, e não como a localização geográfica em que o cronômetro foi zerado. | A coordenada $s_0$ identifica uma posição relativa na reta orientada no instante $t = 0$. Ela pode ser positiva, nula ou até negativa (à esquerda da origem). A distância percorrida é o módulo do deslocamento $|\Delta s| = |s - s_0|$. |
| **Inclusão Incorreta de Partidas Defasadas no Tempo** | Assumir o mesmo valor para a variável $t$ em móveis que iniciaram o movimento em horários diferentes sem ajustar o marco temporal correspondente. | Se o móvel $B$ parte com atraso $\Delta t_0$ em relação ao móvel $A$, sua equação horária deve ser expressa por $s_B(t) = s_{0B} + v_B(t - \Delta t_0)$ para $t \ge \Delta t_0$, ou deve-se calcular previamente a posição ocupada pelo móvel $A$ no instante em que $B$ entra em movimento. |
| **Interpretação Equivocada da Inclinação no Gráfico $s \times t$** | Julgar que duas retas que se cruzam no diagrama $s \times t$ indicam que os móveis colidiram com as mesmas velocidades. | O ponto de cruzamento de retas no diagrama $s \times t$ indica apenas que os móveis ocuparam a mesma posição no mesmo instante (encontro). As inclinações das retas (velocidades) podem ser completamente distintas em magnitude e sentido. |

---

## Conexões Interdisciplinares

A formulação matemática da função horária da posição e os modelos analíticos de encontro e ultrapassagem extrapolam a física teórica, desdobrando-se em ramificações interdisciplinares essenciais:

### 1. Conexão com a Matemática (Geometria Analítica e Sistemas Lineares)
O estudo do Movimento Uniforme é a manifestação física direta do estudo das **funções afins** ($f(x) = ax + b$) e da **geometria analítica da reta** no plano cartesiano $\mathbb{R}^2$.
- O coeficiente linear $s_0$ é o intercepto com o eixo das ordenadas.
- O coeficiente angular $v$ corresponde à tangente trigonométrica do ângulo de inclinação da reta ($\tan \theta$).
- O problema cinemático de encontrar o instante e a posição de encontro traduz-se algebricamente na resolução de um **sistema de duas equações lineares com duas incógnitas** ($s$ e $t$):

$$\begin{cases} s - v_A \cdot t = s_{0A} \\ s - v_B \cdot t = s_{0B} \end{cases}$$

A classificação física de encontros possíveis, impossíveis ou contínuos corresponde rigorosamente à classificação dos sistemas lineares em *Possível e Determinado* (retas concorrentes), *Impossível* (retas paralelas disjuntas) e *Possível e Indeterminado* (retas coincidentes).

### 2. Engenharia de Tráfego, Logística e Infraestrutura Viária
Na engenharia de transportes, os modelos de ultrapassagem de corpos extensos são parâmetros regulatórios fundamentais adotados por órgãos governamentais (como o DNIT no Brasil e a AASHTO internacionalmente). O cálculo da distância mínima de visibilidade para ultrapassagem em rodovias de pista simples baseia-se diretamente nas equações de cinemática de ultrapassagem de bitrens por veículos de passeio. A determinação dos trechos de faixa contínua amarela (proibição de ultrapassagem) em curvas e aclives resulta da modelagem do tempo necessário para que um veículo complete a ultrapassagem de uma composição de $30\text{ metros}$ mantendo margem de segurança contra veículos em sentido oposto.

Na malha ferroviária, os sistemas modernos de sinalização automática de trens (como o CBTC — *Communications-Based Train Control*) empregam funções horárias dinâmicas para calcular em tempo real a separação temporal segura entre comboios, evitando o choque por alcance ou colisão frontal em cruzamentos de trilhos.

### 3. Computação, Inteligência Artificial e Sistemas de Posicionamento Global (GPS)
Em plataformas de mapas digitais e navegação por satélite, os algoritmos de estimativa de tempo de chegada (conhecido pela sigla ETA — *Estimated Time of Arrival*) utilizam funções horárias lineares segmentadas. Cada trecho de uma rota com velocidade média estimada constante tem seu tempo de travessia calculado por $\Delta t = \Delta s / v$. Em sistemas de radar de controle de tráfego aéreo, computadores projetam as posições futuras de aeronaves em velocidade de cruzeiro utilizando equações horárias vetoriais uniformes para antecipar qualquer risco de perda de separação mínima muito antes que as aeronaves ingressem na mesma zona de espaço aéreo.

---

## Resumo para Revisão

- **Definição de Movimento Uniforme (MU):** Movimento no qual a velocidade escalar instantânea permanece perfeitamente constante ao longo de todo o tempo ($v = \text{constante} \neq 0$). Em consequência inegociável, a aceleração escalar é identicamente nula ($a = 0$) e a velocidade média coincide com a velocidade instantânea em qualquer intervalo temporal.
- **Função Horária da Posição:** $s = s_0 + v \cdot t$. É uma função afim de 1º grau na variável tempo $t$. O espaço inicial $s_0$ atua como coeficiente linear e a velocidade $v$ como coeficiente angular.
- **Classificação de Sentido:**
  - *Progressivo:* $v > 0$ (espaços crescentes com o tempo, reta ascendente no gráfico $s \times t$).
  - *Retrógrado:* $v < 0$ (espaços decrescentes com o tempo, reta descendente no gráfico $s \times t$).
- **Propriedade da Área no Gráfico $v \times t$:** Em qualquer diagrama de velocidade em função do tempo, a área sob a reta no intervalo $\Delta t$ é numericamente igual ao deslocamento escalar ($\text{Área} \stackrel{N}{=} \Delta s$).
- **Problemas de Encontro:** O encontro entre dois móveis ocorre quando ambos coabitam a mesma coordenada de posição no mesmo instante: $s_A(t_e) = s_B(t_e)$. Graficamente, corresponde ao ponto de interseção $(t_e, s_e)$ de duas retas concorrentes.
- **Velocidade Relativa ($v_{rel}$):**
  - Móveis em sentidos opostos (aproximação frontal): $|v_{rel}| = |v_A| + |v_B|$.
  - Móveis no mesmo sentido (perseguição/ultrapassagem): $|v_{rel}| = |v_A| - |v_B|$ (com $v_A > v_B$).
  - Tempo de encontro: $t = \frac{d_{inicial}}{|v_{rel}|}$.
- **Dinâmica de Corpos Extensos:** Quando as dimensões dos veículos não são desprezíveis, o deslocamento escalar para travessia ou ultrapassagem deve somar os comprimentos estruturais: $\Delta s_{total} = L_{movel} + L_{obstaculo}$ ou $\Delta s_{rel} = L_1 + L_2$.
- Próximo tópico recomendado da sequência curricular: [Gráficos do Movimento Uniforme e Análise Vetorial](fis1-c03-obj3-graficos-mu.md).

---

## Referências

- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**: Educação é a Base. Brasília: MEC/SEB, 2018.
- HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. **Fundamentos de Física**: Volume 1 - Mecânica. 10. ed. Rio de Janeiro: LTC, 2016.
- NUSSENZVEIG, Herch Moysés. **Curso de Física Básica**: 1 - Mecânica. 5. ed. São Paulo: Blucher, 2013.
- RAMALHO JÚNIOR, Francisco; FERRARO, Nicolau Gilberto; TOLEDO, Paulo Antônio de. **Os Fundamentos da Física**: Volume 1 - Mecânica. 11. ed. São Paulo: Moderna, 2014.
- SEARS, Francis Weston; ZEMANSKY, Mark Waldo; YOUNG, Hugh D.; FREEDMAN, Roger A. **Física I**: Mecânica. 14. ed. São Paulo: Pearson Education do Brasil, 2016.
- TIPLER, Paul Allen; MOSCA, Gene. **Física para Cientistas e Engenheiros**: Volume 1 - Mecânica, Oscilações e Ondas, Termodinâmica. 6. ed. Rio de Janeiro: LTC, 2009.

---

> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`fis1-c03-obj2-funcao-horaria-mu-exercicios.md`) utilizando a skill **Exercise Creator**.

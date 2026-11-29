---
série: "1ª Série"
disciplina: "Física"
unidade_temática: "Matéria e Energia"
objeto_de_conhecimento: "Forças Conservativas e Energia Potencial"
habilidades: "[EM13CNT101, EM13CNT102]"
pré-requisitos: "[Trabalho Mecânico e Energia Cinética](fis1-c15-obj1-trabalho-energia-cinetica.md)"
nível_dificuldade: "Intermediário"
tempo_estimado_de_leitura: "30 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Forças Conservativas", "Energia Potencial", "Energia Gravitacional", "Energia Elástica", "Independência da Trajetória", "Trabalho Mecânico"]
fonte_bibliografica: "BNCC; Halliday, Resnick e Walker; Ramalho, Ferraro e Toledo; Tipler e Mosca; Sears, Zemansky, Young e Freedman; Nussenzveig"
---

# Forças Conservativas e Energia Potencial

## Conceitos

O estudo da Mecânica Clássica atinge um novo patamar de elegância e poder analítico quando transitamos do formalismo puramente vetorial das Leis de Newton para o formalismo escalar baseado em energia e trabalho. No âmbito do Ensino Médio e das diretrizes curriculares nacionais, a compreensão das transformações energéticas permite modelar desde o voo de um projétil até o funcionamento de usinas hidrelétricas e molas automotivas, conectando fenômenos aparentemente distintos sob princípios universais de conservação (Brasil, 2018, p. 550).

Enquanto a energia cinética ($E_c = \frac{1}{2} m v^2$) é uma grandeza escalar associada ao estado de movimento e à velocidade de uma partícula individual em relação a um referencial inercial, a energia potencial, classicamente simbolizada por $E_p$ ou $U$, possui uma natureza epistemológica inteiramente diferente. A energia potencial não é propriedade de um corpo isolado, mas sim uma propriedade inerente à **configuração espacial de um sistema interativo**, isto é, às posições relativas de duas ou mais entidades que interagem mutuamente por meio de campos de força específicos (Halliday; Resnick; Walker, 2016, p. 188). Ela representa uma capacidade latente ou armazenada de realizar trabalho mecânico quando a configuração do sistema é modificada.

Para que faça sentido físico atribuir uma função de energia potencial a uma determinada interação, a força que rege esse sistema deve pertencer a uma classe restrita e fundamental: a classe das **forças conservativas**.

### Definição e Propriedades das Forças Conservativas

Na Mecânica Newtoniana abordada no Ensino Médio, uma força atuante sobre um corpo é formalmente classificada como **conservativa** se satisfizer a duas propriedades equivalentes e complementares:

#### 1. Independência da Trajetória
O trabalho realizado por uma força conservativa sobre uma partícula que se desloca de uma posição inicial $A$ para uma posição final $B$ depende única e exclusivamente das coordenadas dos pontos $A$ e $B$, sendo rigorosamente independente da trajetória ou do caminho específico percorrido entre eles (Halliday; Resnick; Walker, 2016, p. 188). 

Sejam dois caminhos quaisquer, $\Gamma_1$ e $\Gamma_2$, conectando a posição $A$ à posição $B$. Se a força atuante $\vec{F}$ for conservativa, o trabalho realizado ao longo do caminho 1 é idêntico ao trabalho realizado ao longo do caminho 2:

$$W_{A \to B}^{(\Gamma_1)} = W_{A \to B}^{(\Gamma_2)}$$

Essa propriedade pode ser demonstrada conceitualmente no Ensino Médio analisando a força peso $\vec{P} = m \cdot \vec{g}$ em um campo gravitacional uniforme. Considere um corpo de massa $m$ que se desloca de um ponto $A$ a um ponto $B$ por uma trajetória curva arbitrária. Essa curva contínua pode ser aproximada, com precisão tão alta quanto se queira, por uma sucessão de degraus infinitesimais formados exclusivamente por segmentos horizontais ($\Delta x$) e verticais ($\Delta y$).

Ao longo de qualquer segmento horizontal, o vetor força peso aponta verticalmente para baixo e o vetor deslocamento é puramente horizontal. O ângulo entre a força e o deslocamento é de $90^\circ$. Como $\cos(90^\circ) = 0$, o trabalho da força peso em cada trecho horizontal é identicamente nulo:

$$W_{\text{horizontal}} = P \cdot \Delta x \cdot \cos(90^\circ) = 0$$

Por outro lado, ao longo de cada segmento vertical, o peso atua paralelamente ao deslocamento ($\theta = 0^\circ$ na descida ou $\theta = 180^\circ$ na subida). O trabalho acumulado em todos os trechos verticais é simplesmente a soma algébrica das variações de altura:

$$W_{\text{vertical}} = \sum m \cdot g \cdot \Delta y = m \cdot g \sum \Delta y = m \cdot g \cdot (y_A - y_B)$$

Como a soma de todos os trechos horizontais não contribui em nada para o trabalho e a soma dos trechos verticais depende exclusivamente das altitudes inicial $y_A$ e final $y_B$, o trabalho total realizado pela força peso é exatamente o mesmo para qualquer curva concebível que una os pontos $A$ e $B$ (Ramalho et al., 2014, p. 260).

#### 2. Trabalho Nulo em Trajetória Fechada (Circuito Fechado)
Uma definição inteiramente equivalente afirma que o trabalho total realizado por uma força conservativa sobre uma partícula ao longo de qualquer circuito fechado (onde o ponto de partida coincide com o ponto de chegada) é estritamente igual a zero (Tipler; Mosca, 2009, p. 192):

$$W_{\text{fechado}} = 0$$

A equivalência entre as duas propriedades é imediata. Suponha que um corpo parta do ponto $A$, vá até o ponto $B$ pelo caminho $\Gamma_1$, e retorne de $B$ para $A$ por um caminho diferente $\Gamma_2$. O trabalho total do circuito fechado é a soma do trabalho de ida com o trabalho de volta:

$$W_{\text{fechado}} = W_{A \to B}^{(\Gamma_1)} + W_{B \to A}^{(\Gamma_2)}$$

Se a força é independente da trajetória, o trabalho para ir de $B$ para $A$ pelo caminho $\Gamma_2$ é exatamente o oposto simétrico do trabalho para ir de $A$ para $B$ pelo mesmo caminho $\Gamma_2$, pois em cada ponto o vetor deslocamento inverte seu sentido em relação à força ($\cos(180^\circ - \theta) = -\cos\theta$):

$$W_{B \to A}^{(\Gamma_2)} = - W_{A \to B}^{(\Gamma_2)}$$

Como a força é independente do caminho, $W_{A \to B}^{(\Gamma_1)} = W_{A \to B}^{(\Gamma_2)}$. Substituindo na equação do circuito:

$$W_{\text{fechado}} = W_{A \to B}^{(\Gamma_1)} - W_{A \to B}^{(\Gamma_2)} = 0$$

### O Contraste com Forças Não Conservativas (Dissipativas)

Para consolidar o significado de força conservativa, é indispensável examinar o comportamento de uma força que não atende a esses critérios, como a força de atrito cinético ($f_{\text{at}}$). A força de atrito cinético atua sempre em sentido estritamente oposto ao vetor velocidade instantânea em cada elemento de deslocamento da partícula. Assim, o ângulo entre o atrito e o deslocamento é sempre $\theta = 180^\circ$, fazendo com que $\cos(180^\circ) = -1$ ao longo de todo o percurso.

O trabalho do atrito cinético é dado por:

$$W_{\text{at}} = - f_{\text{at}} \cdot d_{\text{total}}$$

onde $d_{\text{total}}$ é a distância total efetivamente percorrida sobre a superfície, e não o vetor deslocamento resultante entre os pontos inicial e final. Se escolhermos um caminho sinuoso ou mais longo entre $A$ e $B$, a distância $d_{\text{total}}$ aumenta e a quantidade de trabalho dissipado torna-se consideravelmente maior. Em um trajeto fechado de perímetro $D$, onde o corpo parte de $A$ e regressa a $A$, o trabalho da força de atrito não é zero:

$$W_{\text{at, fechado}} = - f_{\text{at}} \cdot D \neq 0$$

Como o trabalho do atrito depende diretamente do caminho percorrido e não se anula em percursos fechados, a força de atrito é **não conservativa** (ou dissipativa). Por conseguinte, é conceitualmente impossível definir uma "energia potencial de atrito" (Ramalho et al., 2014, p. 260).

### Relação Fundamental entre Trabalho Conservativo e Variação de Energia Potencial

A existência de forças conservativas permite associar a cada ponto do espaço um valor escalar de energia potencial $E_p$, dependente exclusivamente da posição. A relação fundamental que conecta o trabalho mecânico de uma força conservativa à energia potencial do sistema é definida pela equação:

$$W_{\text{conservativo}} = -\Delta E_p = -(E_{pf} - E_{pi}) = E_{pi} - E_{pf}$$

Essa relação possui uma profunda justificativa física (Sears et al., 2016, p. 202):
1. Quando a força conservativa atua a favor do movimento espontâneo do corpo (realizando trabalho positivo, $W > 0$), a energia potencial armazenada no sistema diminui ($\Delta E_p < 0$). Essa energia que deixa de ser potencial é transferida para a forma de energia cinética, acelerando a partícula.
2. Quando a partícula se move contra a força conservativa (o trabalho da força conservativa é resistente ou negativo, $W < 0$), um agente externo está forçando a partícula contra a tendência natural do campo. Nesse caso, a energia potencial do sistema aumenta ($\Delta E_p > 0$), estocando essa energia na configuração do sistema.

#### A Arbitrariedade do Nível de Referência
Uma consequência direta da definição $W_{\text{conservativo}} = -\Delta E_p$ é que o valor absoluto de $E_p$ em um ponto não possui significado físico mensurável. As equações da dinâmica, a aceleração das partículas e as trocas energéticas dependem exclusivamente da **diferença** de energia potencial ($\Delta E_p$) entre dois estados.

Podemos escolher arbitrariamente qualquer posição do espaço para convencionar que a energia potencial é nula ($E_p = 0$). Essa escolha é chamada de **nível de referência**. Mudar o nível de referência adiciona uma constante arbitrária $C$ a todos os valores de energia potencial, mas na hora de calcular a diferença $\Delta E_p = (E_{pf} + C) - (E_{pi} + C) = E_{pf} - E_{pi}$, a constante cancela-se rigorosamente (Nussenzveig, 2013, p. 145).

---

### Dedução Conceitual da Energia Potencial Gravitacional Uniforme ($E_{pg} = m \cdot g \cdot h$)

Nas imediações da superfície terrestre, para desníveis verticais modestos quando comparados ao raio do planeta ($R_T \approx 6.370\text{ km}$), o módulo da aceleração da gravidade $g$ pode ser considerado constante e as linhas de campo gravitacional são paralelas e verticais.

Considere um corpo de massa $m$ sujeito à sua força peso $\vec{P} = m \cdot \vec{g}$. Se esse corpo se desloca verticalmente de uma altitude inicial $y_i$ para uma altitude final $y_f$, o trabalho realizado pela força peso é:

$$W_P = P \cdot (y_i - y_f) = m \cdot g \cdot (y_i - y_f)$$

Aplicando a relação fundamental entre trabalho conservativo e energia potencial:

$$W_P = -\Delta E_{pg} = E_{pg,i} - E_{pg,f}$$

Comparando termo a termo:

$$E_{pg,i} - E_{pg,f} = m \cdot g \cdot y_i - m \cdot g \cdot y_f$$

Podemos, portanto, definir a energia potencial gravitacional em qualquer altura $y$ como:

$$E_{pg}(y) = m \cdot g \cdot y + C$$

Adotando convencionalmente o nível de referência de altura zero no solo ($y = 0$) como o ponto de potencial nulo ($E_{pg}(0) = 0$), a constante $C$ torna-se igual a zero. Denotando a coordenada vertical de elevação simplesmente por $h$, obtemos a expressão clássica do Ensino Médio:

$$E_{pg} = m \cdot g \cdot h$$

Onde:
- $m$ é a massa do corpo (em quilogramas, $\text{kg}$);
- $g$ é a aceleração da gravidade local (em metros por segundo ao quadrado, $\text{m/s}^2$);
- $h$ é a altura vertical medida em relação ao plano de referência adotado (em metros, $\text{m}$);
- $E_{pg}$ é a energia potencial gravitacional do sistema Terra-corpo (em joules, $\text{J}$).

Se o corpo estiver posicionado em uma cota abaixo do referencial adotado ($h < 0$), a sua energia potencial gravitacional será formalmente **negativa**. Isso é plenamente coerente: um valor negativo de energia potencial significa que o sistema está em um estado ligado e que seria necessário fornecer trabalho positivo externo para elevar o corpo até o nível de referência (Ramalho et al., 2014, p. 264).

---

### Dedução Conceitual da Energia Potencial Elástica ($E_{pel} = \frac{1}{2} k x^2$)

A energia potencial elástica é a energia armazenada em corpos deformáveis que possuem elasticidade, como molas ideais, elásticos e vigas estruturais, ao sofrerem tração ou compressão.

Uma mola helicoidal ideal de massa desprezível obedece, dentro de seu limite elástico, à **Lei de Hooke**. Quando a mola é esticada ou comprimida por um deslocamento linear $x$ a partir de sua posição de equilíbrio natural (comprimento relaxado, onde $x = 0$), ela reage exercendo uma força restauradora elástica dada por:

$$F_{\text{el}} = -k \cdot x$$

Onde:
- $k$ é a constante elástica da mola, medida em newtons por metro ($\text{N/m}$), que quantifica a rigidez da mola;
- $x$ é a deformação sofrida pela mola (elongação ou compressão), medida em metros ($\text{m}$);
- O sinal negativo expressa matematicamente o caráter estritamente restaurador da força: se a mola for puxada para a direita ($x > 0$), a força aponta para a esquerda ($F_{\text{el}} < 0$); se for comprimida para a esquerda ($x < 0$), a força aponta para a direita ($F_{\text{el}} > 0$).

#### Por que a fórmula elementar $W = F \cdot d$ não se aplica diretamente?
Na queda livre sob gravidade constante, a força peso mantém módulo imutável $P = m \cdot g$, permitindo calcular o trabalho diretamente pelo produto $P \cdot h$. No caso da mola, contudo, a intensidade da força varia linearmente com a deformação: no início da deformação ($x = 0$), a força é nula; ao final de uma deformação $x$, a força atinge a intensidade $k \cdot x$.

No Ensino Médio, o trabalho de uma força variável em magnitude linear é determinado rigorosamente por meio do **método da área no diagrama Força versus Deformação** ($F \times x$) ou pelo método da força média (Halliday; Resnick; Walker, 2016, p. 191).

Para deformar a mola lentamente, um agente externo deve aplicar uma força equilibrante de intensidade igual à da mola em cada instante:

$$F_{\text{ext}} = k \cdot x'$$

Ao construirmos o gráfico da intensidade dessa força externa $F_{\text{ext}}$ em função da deformação $x'$, obtemos uma reta que parte da origem $(0, 0)$ e atinge o ponto $(x, k \cdot x)$. 

A região sob essa reta entre $x' = 0$ e $x' = x$ possui a forma geométrica exata de um **triângulo retângulo**, cuja base mede $x$ e cuja altura vertical mede $k \cdot x$. A área desse triângulo fornece numericamente o trabalho realizado pelo agente externo para esticar ou comprimir a mola:

$$\text{Área} = \frac{\text{base} \cdot \text{altura}}{2} = \frac{x \cdot (k \cdot x)}{2} = \frac{1}{2} k x^2$$

Assim, o trabalho realizado pelo agente externo sobre a mola é:

$$W_{\text{ext}} = \frac{1}{2} k x^2$$

Pela Terceira Lei de Newton e pela conservação de energia do sistema, a força restauradora da própria mola realiza um trabalho resistente oposto durante a deformação:

$$W_{\text{el}} = - \frac{1}{2} k x^2$$

Aplicando a relação fundamental $W_{\text{conservativo}} = -\Delta E_{pel} = -(E_{pel,f} - E_{pel,i})$:

$$-\frac{1}{2} k x^2 = -(E_{pel,f} - E_{pel,i}) \implies \Delta E_{pel} = \frac{1}{2} k x^2$$

Convencionando que na posição natural e relaxada da mola ($x = 0$) a energia potencial elástica é zero ($E_{pel}(0) = 0$), a energia potencial elástica armazenada para qualquer deformação $x$ é dada pela consagrada expressão:

$$E_{pel} = \frac{1}{2} k x^2$$

#### Propriedades Notáveis da Energia Potencial Elástica:
1. **Natureza Sempre Não Negativa:** Devido ao termo quadrático $x^2$, para qualquer valor real de $x$ diferente de zero, seja ele positivo (elongação) ou negativo (compressão), o resultado $(-x)^2 = x^2$ é estritamente positivo. Logo, $E_{pel} \ge 0$ sempre.
2. **Não Linearidade Energética:** Como a energia potencial depende de $x^2$, dobrar a deformação de uma mola (de $x$ para $2x$) não duplica a energia armazenada, mas a multiplica por um fator de quatro: $\frac{1}{2} k (2x)^2 = 4 \left(\frac{1}{2} k x^2\right)$. Para triplicar a deformação ($3x$), a energia armazenada cresce por um fator de nove ($9 \times$).

---

### Gráficos de Energia Potencial e Estados de Equilíbrio Mecânico

A representação gráfica da energia potencial em função da posição ($E_p \times x$) fornece uma ferramenta visual extraordinária para compreender a estabilidade e a dinâmica de sistemas mecânicos no Ensino Médio, sem necessidade de ferramentas de cálculo superior (Sears et al., 2016, p. 205).

A natureza tende invariavelmente a direcionar os sistemas mecânicos para configurações onde a energia potencial seja minimizada. Em termos práticos, uma partícula livre tende a se mover no sentido "ladeira abaixo" na curva de energia potencial, pois as forças conservativas apontam na direção em que a energia potencial decresce.

Podemos classificar três tipos fundamentais de pontos de equilíbrio em um gráfico de $E_p(x)$:

```
           Ep                     Ep                     Ep
            |                      |      /\              |
            |   \      /           |     /  \             |
            |    \____/            |    /    \            |----------------
            |                      |                      |
            +------------> x       +------------> x       +------------> x
             Equilíbrio Estável     Equilíbrio Instável    Equilíbrio Indiferente
             (Mínimo local)         (Máximo local)         (Região plana)
```

1. **Equilíbrio Estável (Mínimo de Energia Potencial):**
   - Ocorre no fundo de um "poço de potencial", onde a curva atinge um valor mínimo local.
   - Exemplo físico: uma esfera posicionada no fundo de uma tigela esférica côncava, ou uma massa presa a uma mola na posição de repouso ($x = 0$).
   - Comportamento: se a partícula sofrer um pequeno deslocamento para qualquer um dos lados, a inclinação da curva induz uma força conservativa de restauração que empurra a partícula de volta para o ponto de mínimo. O sistema tende a oscilar em torno da posição de equilíbrio estável (Tipler; Mosca, 2009, p. 195).

2. **Equilíbrio Instável (Máximo de Energia Potencial):**
   - Ocorre no cume de uma elevação de potencial, onde a curva atinge um valor máximo local.
   - Exemplo físico: uma esfera equilibrada no ápice de uma cúpula semiesférica convexa.
   - Comportamento: na posição exata do topo, a força resultante é nula. Contudo, qualquer perturbação externa mínima, por menor que seja, desloca o corpo para uma região onde a força aponta no sentido de afastá-lo ainda mais do cume. O sistema diverge irreversivelmente da posição original.

3. **Equilíbrio Indiferente ou Neutro (Patamar Constante de Energia Potencial):**
   - Ocorre em regiões onde a curva de energia potencial é estritamente horizontal e constante ao longo de um intervalo de posições ($E_p = \text{constante}$).
   - Exemplo físico: uma esfera repousando sobre uma mesa perfeitamente plana e horizontal.
   - Comportamento: ao ser deslocada para qualquer ponto vizinho, a energia potencial do sistema não se altera ($\Delta E_p = 0$). Consequentemente, não surge nenhuma força restauradora nem repulsiva, e o corpo permanece em repouso na sua nova posição.

---

## Exemplos (Na Prática)

### Exemplo 1: Trabalho da Força Peso e Demonstração da Independência da Trajetória

**Situação-Problema:**
Um bloco de massa $m = 5,0\text{ kg}$ parte de uma plataforma elevada localizada a uma altura vertical $h = 4,0\text{ m}$ em relação ao solo e desce até a superfície. Considere a aceleração da gravidade local como $g = 9,8\text{ m/s}^2$. Vamos calcular e comparar o trabalho realizado pela força peso ao longo de três trajetórias completamente distintas:
1. Trajetória A: Queda livre vertical direta do topo até o solo.
2. Trajetória B: Descida por uma rampa reta inclinada de comprimento $L = 8,0\text{ m}$, que faz um ângulo $\theta = 30^\circ$ com a horizontal.
3. Trajetória C: Descida por uma escadaria de 4 degraus idênticos, em que cada degrau possui uma descida vertical de $1,0\text{ m}$ seguida de um avanço horizontal de $1,5\text{ m}$.

**Resolução Detalhada Passo a Passo:**

- **Análise da Trajetória A (Queda Livre Vertical):**
  - O vetor peso tem módulo $P = m \cdot g = 5,0 \cdot 9,8 = 49\text{ N}$ e aponta para baixo.
  - O deslocamento vertical aponta para baixo e tem magnitude $d_A = h = 4,0\text{ m}$.
  - O ângulo entre a força peso e o deslocamento é $\theta = 0^\circ$ ($\cos 0^\circ = 1$).
  - O trabalho realizado pela força peso é:
    $$W_{P, A} = P \cdot d_A \cdot \cos(0^\circ) = 49 \cdot 4,0 \cdot 1 = 196\text{ J}$$

- **Análise da Trajetória B (Rampa Inclinada com Ângulo $\theta = 30^\circ$):**
  - O comprimento da rampa é $L = 8,0\text{ m}$. Note que o desnível vertical é confirmado trigonometricamente: $h = L \cdot \sin(30^\circ) = 8,0 \cdot 0,5 = 4,0\text{ m}$.
  - O peso $\vec{P}$ atua verticalmente para baixo. O vetor deslocamento ao longo da rampa aponta para baixo ao longo do plano inclinado. O ângulo entre o vetor peso e a direção da rampa descendente é $\alpha = 90^\circ - \theta = 90^\circ - 30^\circ = 60^\circ$.
  - Calculando o trabalho pelo produto escalar formal:
    $$W_{P, B} = P \cdot L \cdot \cos(\alpha) = 49 \cdot 8,0 \cdot \cos(60^\circ) = 49 \cdot 8,0 \cdot 0,5 = 196\text{ J}$$
  - Alternativamente, decompondo o peso na direção paralela ao plano ($P_x = P \cdot \sin(30^\circ) = 49 \cdot 0,5 = 24,5\text{ N}$), o trabalho é:
    $$W_{P, B} = P_x \cdot L = 24,5 \cdot 8,0 = 196\text{ J}$$

- **Análise da Trajetória C (Escadaria em 4 Degraus):**
  - A escadaria possui 4 segmentos verticais de $1,0\text{ m}$ cada e 4 segmentos horizontais de $1,5\text{ m}$ cada.
  - Em cada segmento horizontal, a força peso é perpendicular ao movimento ($\theta = 90^\circ$), logo:
    $$W_{\text{horizontal}} = P \cdot 1,5 \cdot \cos(90^\circ) = 0\text{ J}$$
  - Em cada segmento vertical descendente, o peso é paralelo ao movimento ($\theta = 0^\circ$), logo:
    $$W_{\text{vertical}} = P \cdot 1,0 \cdot \cos(0^\circ) = 49 \cdot 1,0 = 49\text{ J}$$
  - O trabalho total ao longo de toda a escadaria é a soma dos trabalhos em todos os 8 trechos:
    $$W_{P, C} = 4 \cdot W_{\text{vertical}} + 4 \cdot W_{\text{horizontal}} = 4 \cdot (49) + 4 \cdot (0) = 196\text{ J}$$

**Conclusão Pedagógica:**
Nas três trajetórias, o trabalho realizado pela força peso resultou rigorosamente em $196\text{ J}$. Isso comprova de maneira cristalina a independência da trajetória e confirma que $W_P = m \cdot g \cdot h = 5,0 \cdot 9,8 \cdot 4,0 = 196\text{ J}$, independentemente da geometria do caminho percorrido.

---

### Exemplo 2: A Arbitrariedade do Nível de Referência e a Invariância Física de $\Delta E_{pg}$

**Situação-Problema:**
Um vaso ornamental de massa $m = 2,0\text{ kg}$ está apoiado sobre uma mesa no segundo andar de uma escola. A estrutura do edifício apresenta as seguintes cotas geométricas verticais:
- A calçada exterior situa-se no nível do chão da rua.
- O chão do segundo andar situa-se a $3,0\text{ m}$ acima da calçada exterior.
- O tampo da mesa situa-se a $0,80\text{ m}$ acima do piso do segundo andar (portanto, a $3,80\text{ m}$ da calçada).
- O fundo do subsolo da escola situa-se a $2,5\text{ m}$ abaixo da calçada exterior.

O vaso cai acidentalmente do tampo da mesa e atinge o piso do segundo andar. Adotando $g = 10\text{ m/s}^2$, determine:
1. A energia potencial gravitacional inicial ($E_{pg, i}$) e final ($E_{pg, f}$) do vaso em relação a três referenciais distintos:
   - Referencial 1: O piso do segundo andar ($y = 0$).
   - Referencial 2: A calçada exterior ($y = 0$).
   - Referencial 3: O fundo do subsolo ($y = 0$).
2. A variação da energia potencial gravitacional ($\Delta E_{pg} = E_{pg, f} - E_{pg, i}$) e o trabalho realizado pela gravidade em cada um dos três referenciais.

**Resolução Detalhada Passo a Passo:**

- **Cálculo sob o Referencial 1 (Piso do Segundo Andar como $y = 0$):**
  - Altura inicial do tampo da mesa: $h_i = +0,80\text{ m}$.
  - Altura final no chão do segundo andar: $h_f = 0,0\text{ m}$.
  - $E_{pg, i}^{(1)} = m \cdot g \cdot h_i = 2,0 \cdot 10 \cdot 0,80 = 16\text{ J}$.
  - $E_{pg, f}^{(1)} = m \cdot g \cdot h_f = 2,0 \cdot 10 \cdot 0,0 = 0\text{ J}$.
  - Variação: $\Delta E_{pg}^{(1)} = E_{pg, f}^{(1)} - E_{pg, i}^{(1)} = 0 - 16 = -16\text{ J}$.
  - Trabalho do peso: $W_P = -\Delta E_{pg}^{(1)} = -(-16) = +16\text{ J}$.

- **Cálculo sob o Referencial 2 (Calçada Exterior como $y = 0$):**
  - Altura inicial do tampo da mesa: $h_i = 3,0 + 0,80 = +3,80\text{ m}$.
  - Altura final no chão do segundo andar: $h_f = +3,0\text{ m}$.
  - $E_{pg, i}^{(2)} = m \cdot g \cdot h_i = 2,0 \cdot 10 \cdot 3,80 = 76\text{ J}$.
  - $E_{pg, f}^{(2)} = m \cdot g \cdot h_f = 2,0 \cdot 10 \cdot 3,0 = 60\text{ J}$.
  - Variação: $\Delta E_{pg}^{(2)} = E_{pg, f}^{(2)} - E_{pg, i}^{(2)} = 60 - 76 = -16\text{ J}$.
  - Trabalho do peso: $W_P = -\Delta E_{pg}^{(2)} = -(-16) = +16\text{ J}$.

- **Cálculo sob o Referencial 3 (Fundo do Subsolo como $y = 0$):**
  - Altura inicial do tampo da mesa: $h_i = 2,5 + 3,0 + 0,80 = +6,30\text{ m}$.
  - Altura final no chão do segundo andar: $h_f = 2,5 + 3,0 = +5,50\text{ m}$.
  - $E_{pg, i}^{(3)} = m \cdot g \cdot h_i = 2,0 \cdot 10 \cdot 6,30 = 126\text{ J}$.
  - $E_{pg, f}^{(3)} = m \cdot g \cdot h_f = 2,0 \cdot 10 \cdot 5,50 = 110\text{ J}$.
  - Variação: $\Delta E_{pg}^{(3)} = E_{pg, f}^{(3)} - E_{pg, i}^{(3)} = 110 - 126 = -16\text{ J}$.
  - Trabalho do peso: $W_P = -\Delta E_{pg}^{(3)} = -(-16) = +16\text{ J}$.

**Conclusão Pedagógica:**
Embora os valores absolutos da energia potencial tenham variado drasticamente de acordo com o referencial ($16\text{ J}$, $76\text{ J}$ e $126\text{ J}$ no estado inicial), a variação $\Delta E_{pg}$ foi exatamente idêntica em todos os três casos: $-16\text{ J}$. Consequentemente, o trabalho realizado pela gravidade e a velocidade final com que o vaso colide com o piso do segundo andar ($v = \sqrt{2 \cdot g \cdot \Delta h} = \sqrt{2 \cdot 10 \cdot 0,80} = 4,0\text{ m/s}$) são grandezas objetivas e completamente imunes à escolha humana do referencial.

---

### Exemplo 3: Energia Potencial Elástica e a Não Linearidade do Trabalho Acumulado

**Situação-Problema:**
Um sistema de amortecimento mecânico utiliza uma mola helicoidal de aço de constante elástica $k = 4.000\text{ N/m}$. A mola encontra-se inicialmente em seu estado natural relaxado ($x = 0$).
1. Calcule a força que deve ser exercida para comprimir a mola até uma deformação de $x_1 = 0,10\text{ m}$ ($10\text{ cm}$) e a energia potencial elástica acumulada nesse estado.
2. Calcule a força necessária e a energia potencial elástica acumulada quando a compressão é aumentada para $x_2 = 0,20\text{ m}$ ($20\text{ cm}$).
3. Determine o trabalho adicional que deve ser realizado pelo agente compressor para avançar a compressão de $x_1 = 0,10\text{ m}$ até $x_2 = 0,20\text{ m}$, comparando esse trabalho com a energia gasta no primeiro trecho de $0$ a $0,10\text{ m}$.

**Resolução Detalhada Passo a Passo:**

- **Etapa 1: Compressão de $x = 0$ até $x_1 = 0,10\text{ m}$:**
  - A intensidade da força da mola no ponto $x_1$ é:
    $$F_1 = k \cdot x_1 = 4.000 \cdot 0,10 = 400\text{ N}$$
  - A energia potencial elástica acumulada em $x_1$ é:
    $$E_{pel, 1} = \frac{1}{2} k x_1^2 = \frac{1}{2} \cdot 4.000 \cdot (0,10)^2 = 2.000 \cdot 0,01 = 20\text{ J}$$
  - O trabalho realizado pelo agente externo para comprimir os primeiros $10\text{ cm}$ foi de $W_{\text{ext}, 0 \to 1} = 20\text{ J}$.

- **Etapa 2: Compressão até $x_2 = 0,20\text{ m}$:**
  - A intensidade da força da mola no ponto $x_2$ é:
    $$F_2 = k \cdot x_2 = 4.000 \cdot 0,20 = 800\text{ N}$$
  - A energia potencial elástica total acumulada a partir do estado relaxado é:
    $$E_{pel, 2} = \frac{1}{2} k x_2^2 = \frac{1}{2} \cdot 4.000 \cdot (0,20)^2 = 2.000 \cdot 0,04 = 80\text{ J}$$
  - Observe que a deformação dobrou (passou de $0,10\text{ m}$ para $0,20\text{ m}$), mas a energia acumulada quadruplicou (passou de $20\text{ J}$ para $80\text{ J}$).

- **Etapa 3: Trabalho Adicional de $x_1 = 0,10\text{ m}$ até $x_2 = 0,20\text{ m}$:**
  - Pelo Teorema do Trabalho e da Variação de Energia Potencial, o trabalho adicional necessário é a diferença entre as energias potenciais dos estados final e inicial:
    $$W_{\text{adicional}} = E_{pel, 2} - E_{pel, 1} = 80 - 20 = 60\text{ J}$$
  - Podemos confirmar esse valor geometricamente calculando a área do **trapézio** sob a curva de força entre $x_1$ e $x_2$:
    - Base menor do trapézio: $F_1 = 400\text{ N}$.
    - Base maior do trapézio: $F_2 = 800\text{ N}$.
    - Altura do trapézio (largura da deformação adicional): $\Delta x = x_2 - x_1 = 0,20 - 0,10 = 0,10\text{ m}$.
    - Área do trapézio:
      $$\text{Área} = \frac{(B + b) \cdot \text{altura}}{2} = \frac{(800 + 400) \cdot 0,10}{2} = \frac{1.200 \cdot 0,10}{2} = 60\text{ J}$$

**Conclusão Pedagógica:**
Para comprimir os primeiros $10\text{ cm}$, foram necessários $20\text{ J}$ de energia. Para comprimir os $10\text{ cm}$ seguintes, foram necessários $60\text{ J}$ — exatamente três vezes mais energia para o mesmo acréscimo linear de deslocamento. Isso ocorre porque o agente compressivo teve de empurrar contra forças progressivamente maiores (entre $400\text{ N}$ e $800\text{ N}$), demonstrando na prática o impacto da dependência quadrática $x^2$.

---

### Exemplo 4: Sistema Acoplado Gravidade-Mola em um Lançador Vertical

**Situação-Problema:**
Um projétil de massa $m = 0,20\text{ kg}$ repousa sobre a placa de disparo de um lançador de mola vertical. A mola ideal tem constante elástica $k = 500\text{ N/m}$. A mola é inicialmente comprimida para baixo por uma distância de $d = 0,10\text{ m}$ ($10\text{ cm}$) a partir de sua posição relaxada. Adote a aceleração da gravidade como $g = 10\text{ m/s}^2$ e despreze quaisquer perdas por atrito ou resistência do ar.

1. Estabeleça um sistema de coordenadas vertical $y$ com origem ($y = 0$) na posição em que a mola encontra-se totalmente relaxada. Determine a energia potencial total inicial (elástica + gravitacional) do sistema no instante do disparo, em que o projétil parte do repouso na posição comprimida $y = -d = -0,10\text{ m}$.
2. Determine a energia potencial gravitacional do projétil ao atingir o ponto mais alto de sua trajetória vertical ($y = H$), onde sua velocidade volta a ser momentaneamente nula, e deduza a altura máxima $H$ atingida em relação à posição de relaxamento da mola.

**Resolução Detalhada Passo a Passo:**

- **Etapa 1: Análise do Estado Inicial (Posição Comprimida $y_1 = -0,10\text{ m}$):**
  - O projétil está em repouso ($v_1 = 0$), logo sua energia cinética é nula: $E_{c1} = 0$.
  - A deformação da mola é de compressão: $x_1 = 0,10\text{ m}$. A energia potencial elástica armazenada é:
    $$E_{pel, 1} = \frac{1}{2} k x_1^2 = \frac{1}{2} \cdot 500 \cdot (0,10)^2 = 250 \cdot 0,01 = 2,50\text{ J}$$
  - Em relação ao nível de referência da mola relaxada ($y = 0$), o projétil encontra-se abaixo do referencial ($y_1 = -0,10\text{ m}$). A energia potencial gravitacional é:
    $$E_{pg, 1} = m \cdot g \cdot y_1 = 0,20 \cdot 10 \cdot (-0,10) = -0,20\text{ J}$$
  - A energia potencial mecânica total do sistema no instante inicial é a soma das duas formas de energia potencial:
    $$E_{p, \text{total}, 1} = E_{pel, 1} + E_{pg, 1} = 2,50 + (-0,20) = 2,30\text{ J}$$

- **Etapa 2: Análise do Estado Final no Ponto Mais Alto ($y_2 = H$):**
  - No ponto de altura máxima, o projétil para instantaneamente antes de iniciar a descida ($v_2 = 0$). Logo, a energia cinética é zero: $E_{c2} = 0$.
  - Como o projétil já se desprendeu da mola e subiu acima da posição de relaxamento, a mola permanece parada em sua posição natural ($x_2 = 0$). Logo, a energia potencial elástica é nula:
    $$E_{pel, 2} = 0$$
  - A energia potencial gravitacional na altitude máxima $H$ é:
    $$E_{pg, 2} = m \cdot g \cdot H = 0,20 \cdot 10 \cdot H = 2,0 \cdot H$$
  - A energia potencial mecânica total no ponto mais alto é:
    $$E_{p, \text{total}, 2} = E_{pg, 2} = 2,0 \cdot H$$

- **Etapa 3: Balanço de Energia Potencial:**
  - Como não há forças dissipativas (atrito ou arrasto do ar) atuando no trajeto, a energia mecânica total conserva-se integralmente. Como as energias cinéticas inicial e final são nulas, toda a energia potencial inicial converteu-se em energia potencial gravitacional no ponto máximo:
    $$E_{p, \text{total}, 1} = E_{p, \text{total}, 2}$$
    $$2,30 = 2,0 \cdot H$$
    $$H = \frac{2,30}{2,0} = 1,15\text{ m}$$

**Conclusão Pedagógica:**
O projétil atinge uma altitude máxima de $1,15\text{ m}$ acima da posição natural da mola (ou $1,25\text{ m}$ acima do ponto de lançamento comprimido). Este exemplo evidencia como a energia potencial elástica acumulada nas ligações moleculares da mola comprimida converte-se fluidamente em trabalho mecânico e, em seguida, em energia potencial gravitacional no campo gravitacional terrestre.

---

### Exemplo 5: O Circuito Fechado e a Prova Experimental de Força Não Conservativa

**Situação-Problema:**
Um operário desloca uma caixa de ferramentas de massa $m = 10\text{ kg}$ sobre um piso horizontal rugoso, percorrendo um circuito fechado com o formato de um quadrado de lado $L = 3,0\text{ m}$. O coeficiente de atrito cinético entre a caixa e o piso é $\mu_c = 0,25$. Adote $g = 10\text{ m/s}^2$.
1. Calcule o trabalho total realizado pela força peso ao longo do circuito fechado de 4 lados.
2. Calcule o trabalho total realizado pela força de atrito cinético ao longo desse mesmo circuito fechado.
3. Interprete pedagogicamente os resultados à luz da definição de forças conservativas.

**Resolução Detalhada Passo a Passo:**

- **Etapa 1: Trabalho da Força Peso no Circuito Fechado:**
  - A caixa move-se sobre um piso perfeitamente horizontal. Em todos os 4 lados do quadrado, o deslocamento é puramente horizontal.
  - A força peso $\vec{P} = m \cdot \vec{g} = 10 \cdot 10 = 100\text{ N}$ aponta verticalmente para baixo.
  - O ângulo entre a força peso e o deslocamento em cada um dos 4 lados é $\theta = 90^\circ$.
  - Como $\cos(90^\circ) = 0$, o trabalho do peso em cada lado é zero:
    $$W_{P, \text{lado}} = 100 \cdot 3,0 \cdot \cos(90^\circ) = 0\text{ J}$$
  - O trabalho total do peso no circuito fechado é:
    $$W_{P, \text{fechado}} = 0 + 0 + 0 + 0 = 0\text{ J}$$
  - Mesmo que houvesse rampas subindo e descendo ao longo do percurso, ao retornar à mesma altitude inicial ($y_f = y_i$), teríamos:
    $$W_P = -m \cdot g \cdot (y_f - y_i) = -m \cdot g \cdot 0 = 0\text{ J}$$

- **Etapa 2: Trabalho da Força de Atrito Cinético no Circuito Fechado:**
  - A força normal sobre o piso horizontal equilibra o peso: $N = P = 100\text{ N}$.
  - A intensidade da força de atrito cinético é constante:
    $$f_{\text{at}} = \mu_c \cdot N = 0,25 \cdot 100 = 25\text{ N}$$
  - Em cada metro percorrido, o atrito aponta em sentido oposto ao movimento instantâneo ($\theta = 180^\circ$, $\cos 180^\circ = -1$).
  - O perímetro total percorrido no quadrado é:
    $$d_{\text{total}} = 4 \cdot L = 4 \cdot 3,0 = 12,0\text{ m}$$
  - O trabalho realizado pela força de atrito no circuito fechado é:
    $$W_{\text{at, fechado}} = - f_{\text{at}} \cdot d_{\text{total}} = - 25 \cdot 12,0 = -300\text{ J}$$

**Conclusão Pedagógica:**
O trabalho da força peso no circuito fechado foi nulo ($0\text{ J}$), satisfazendo a condição imperativa de força conservativa. Em contraste gritante, a força de atrito realizou um trabalho total de $-300\text{ J}$ no circuito fechado. Essa quantidade negativa de trabalho representou $300\text{ J}$ de energia mecânica macroscópica irreversivelmente degradada em energia térmica (calor dissipado no piso e na caixa). Esse resultado comprova que o atrito não é uma força conservativa e reafirma por que não existe uma função de energia potencial para o atrito.

---

## Erros Comuns

| Padrão de Erro | Explicação | Raciocínio Corretivo |
|---|---|---|
| Acreditar que a energia potencial pertence a um único corpo isolado. | Um objeto isolado no vácuo interestelar não possui energia potencial. A energia potencial é uma propriedade exclusiva da **interação mútua** entre dois ou mais corpos em um sistema físico (ex: o sistema Terra-corpo ou o sistema bloco-mola). | Pergunte-se sempre: "Qual é o sistema físico considerado e qual campo de forças interage?". A energia está armazenada na configuração espacial do sistema como um todo. |
| Esquecer o sinal negativo na relação entre trabalho e energia potencial ($W = +\Delta E_p$). | Se a gravidade realiza trabalho positivo puxando uma pedra em queda livre, a energia potencial gravitacional deve diminuir ($\Delta E_p < 0$). Escrever $W = +\Delta E_p$ violaria a conservação da energia mecânica. | Fixe a regra de ouro: $W_{\text{conservativo}} = -\Delta E_p = E_{p,i} - E_{p,f}$. O trabalho realizado por uma força conservativa consome o estoque de energia potencial do sistema. |
| Acreditar que o referencial $E_p = 0$ possui uma localização física absoluta. | O zero da escala de energia potencial é uma convenção matemática arbitrária. Escolher o chão, a mesa ou o teto como $E_p = 0$ não altera a física observada. | Toda a dinâmica e aceleração das partículas dependem exclusivamente da variação de energia potencial ($\Delta E_p$). Escolha o referencial que torne as equações mais simples e mantenha-o coerente até o fim. |
| Supor que duplicar a deformação de uma mola duplica sua energia potencial elástica. | A dependência da energia potencial elástica é quadrática ($E_{pel} = \frac{1}{2} k x^2$). Duplicar a deformação quadruplica a energia armazenada ($2^2 = 4$). | Lembre-se de que a força necessária cresce continuamente com a deformação. Multiplicar a deformação por $N$ multiplica a energia acumulada por $N^2$. |
| Tentar definir uma função de energia potencial para forças dissipativas (atrito ou resistência do ar). | O trabalho das forças dissipativas depende do caminho total percorrido e não se anula em percursos fechados ($W_{\text{fechado}} \neq 0$), convertendo energia mecânica em calor. | Apenas forças conservativas admitem funções de energia potencial. As forças de atrito devem ser contabilizadas no balanço de trabalho não conservativo ($W_{\text{nc}} = \Delta E_{\text{mec}}$). |
| Achar que subir por uma rampa suave "gasta menos energia gravitacional" do que subir verticalmente. | Como o campo gravitacional é conservativo, o trabalho da gravidade e a variação da energia potencial gravitacional dependem unicamente do desnível vertical $\Delta h$ ($\Delta E_{pg} = m \cdot g \cdot h$). | A rampa diminui a intensidade da força necessária para empurrar o bloco, mas exige um percurso proporcionalmente mais longo. A energia potencial gravitacional final acumulada é exatamente a mesma. |

---

## Conexões Interdisciplinares

A compreensão das forças conservativas e da energia potencial estende-se muito além da mecânica clássica escolar, servindo como uma das pontes conceituais mais sólidas entre a Física, a Química, a Biologia e as Ciências da Terra:

### 1. Química Geral e Termodinâmica Molecular
Em nível atômico e molecular, as reações químicas consistem fundamentalmente na quebra e reorganização de ligações químicas, que nada mais são do que estados de equilíbrio em campos de força eletrostáticos conservativos. A interação entre dois átomos vizinhos é descrita por curvas de energia potencial molecular (como o clássico potencial de Lennard-Jones ou o potencial de Morse). Quando átomos formam uma molécula estável, eles se acomodam no fundo de um "poço de potencial" estável. Para quebrar a ligação, é necessário fornecer trabalho externo equivalente à profundidade desse poço (energia de ligação). Em reações exotérmicas, os reagentes saem de configurações moleculares de maior energia potencial e decaem para produtos de menor energia potencial, liberando o excedente na forma de calor (entalpia de reação) e agitação térmica.

### 2. Biologia Celular e Fisiologia Humana
Nos seres vivos, a sobrevivência e a sinalização celular dependem da conversão de gradientes de concentração em energia potencial eletroquímica. Nas membranas biológicas dos neurônios, a bomba de sódio-potássio ($Na^+/K^+$ ATPase) consome energia metabólica do ATP para transportar íons contra seus gradientes de concentração, acumulando uma diferença de potencial elétrico de cerca de $-70\text{ mV}$ (o potencial de repouso). Essa diferença de potencial representa uma reserva crítica de energia potencial biológica. Quando um estímulo neural ocorre, canais iônicos abrem-se, permitindo o fluxo espontâneo dos íons "ladeira abaixo" no potencial eletroquímico, deflagrando os potenciais de ação que propagam pensamentos, comandos musculares e batimentos cardíacos. Da mesma forma, na respiração celular mitocondrial, a enzima ATP sintase atua como uma turbina microscópica movida pela liberação da energia potencial de um gradiente de prótons através da membrana interna mitocondrial.

### 3. Engenharia de Energia e Sustentabilidade
No campo da matriz energética moderna, a energia potencial gravitacional desempenha o papel de maior bateria de armazenamento em larga escala do planeta: as **Usinas Hidrelétricas Reversíveis** (armazenamento por bombeamento hidrelétrico). Em momentos de pico de produção por fontes renováveis intermitentes (solar e eólica) com baixo consumo na rede elétrica, o excedente de eletricidade é utilizado para bombear milhões de metros cúbicos de água de um reservatório inferior para um reservatório elevado, convertendo trabalho elétrico em energia potencial gravitacional ($E_{pg} = m \cdot g \cdot h$). Quando a demanda na rede atinge seu pico nas cidades, a água é liberada para descer pelas turbinas, reconvertendo essa energia potencial acumulada em energia elétrica limpa sob demanda, garantindo a estabilidade da infraestrutura energética.

### 4. Geociências e Tectônica de Placas
Na Geofísica, o acúmulo de energia potencial elástica nas rochas da crosta terrestre é a causa motriz dos terremotos e abalos sísmicos. As placas tectônicas movem-se lentamente impulsionadas pelas correntes de convecção do manto terrestre. Ao longo das falhas geológicas (como a Falha de San Andreas), o atrito entre as imensas massas rochosas trava o movimento relativo por décadas ou séculos. À medida que as forças tectônicas continuam a empurrar as bordas travadas, as rochas sofrem deformação elástica colossal, comportando-se macroscopicamente como gigantescas molas sob tensão que acumulam quantidades astronômicas de energia potencial elástica ($E_{pel} = \frac{1}{2} k x^2$). Quando a tensão acumulada ultrapassa o limite de resistência mecânica do atrito estático da falha, ocorre o rompimento repentino (a teoria do rebote elástico). Toda a energia potencial elástica acumulada é liberada em fração de segundos, transformando-se em ondas sísmicas de alta energia que se propagam pela crosta, provocando terremotos de magnitude devastadora.

---

## Resumo para Revisão

- **Energia Potencial ($E_p$):** É a energia associada à configuração espacial e às posições relativas das partes de um sistema físico governado por forças conservativas, representando a capacidade armazenada de realizar trabalho mecânico.
- **Forças Conservativas:** Forças cujo trabalho para deslocar um corpo entre dois pontos independe da trajetória percorrida e cujo trabalho ao longo de qualquer percurso fechado é identicamente nulo ($W_{\text{fechado}} = 0$). Exemplos fundamentais: força peso e força elástica.
- **Forças Não Conservativas (Dissipativas):** Forças cujo trabalho depende diretamente do comprimento da rota percorrida e não se anula em percursos fechados ($W_{\text{fechado}} \neq 0$). Exemplo: força de atrito cinético, que degrada energia mecânica em calor térmico.
- **Relação Fundamental do Trabalho Conservativo:** O trabalho realizado por uma força conservativa consome o estoque de energia potencial do sistema: $W_{\text{conservativo}} = -\Delta E_p = E_{pi} - E_{pf}$.
- **Energia Potencial Gravitacional:** No campo uniforme próximo à Terra, é dada por $E_{pg} = m \cdot g \cdot h$, onde $h$ é a altura vertical medida a partir do nível de referência arbitrário adotado.
- **Energia Potencial Elástica:** Para uma mola ideal que atende à Lei de Hooke ($F_{\text{el}} = -k \cdot x$), a energia armazenada para uma deformação linear $x$ é dada pela área triangular no gráfico de força: $E_{pel} = \frac{1}{2} k x^2$. É sempre não negativa e cresce com o quadrado da deformação.
- **Estabilidade do Equilíbrio:** Os mínimos de energia potencial correspondem a posições de equilíbrio estável (forças restauradoras); os máximos correspondem a posições de equilíbrio instável (forças repulsivas); regiões planas correspondem a equilíbrio indiferente.
- [Avançar para Conservação da Energia Mecânica](fis1-c15-obj3-conservacao-energia-mecanica.md)

---

## Referências

- BRASIL. Ministério da Educação. Base Nacional Comum Curricular: Educação é a Base. Brasília: MEC, 2018.
- HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. Fundamentos de Física: Mecânica. 10. ed. Rio de Janeiro: LTC, 2016. v. 1.
- NUSSENZVEIG, Herch Moysés. Curso de Física Básica: Mecânica. 5. ed. São Paulo: Blucher, 2013. v. 1.
- RAMALHO JÚNIOR, Francisco; FERRARO, Nicolau Gilberto; TOLEDO, Paulo Antônio de Soares. Os Fundamentos da Física: Mecânica. 11. ed. São Paulo: Moderna, 2014. v. 1.
- SEARS, Francis Weston; ZEMANSKY, Mark Waldo; YOUNG, Hugh D.; FREEDMAN, Roger A. Física I: Mecânica. 14. ed. São Paulo: Pearson Education do Brasil, 2016.
- TIPLER, Paul Allen; MOSCA, Gene. Física para Cientistas e Engenheiros: Mecânica, Oscilações e Ondas, Termodinâmica. 6. ed. Rio de Janeiro: LTC, 2009. v. 1.

---

> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`fis1-c15-obj2-energia-potencial-exercicios.md`) utilizando a skill **Exercise Creator**.

---
série: "1ª Série"
disciplina: "Física"
unidade_temática: "Mecânica (Estática do Corpo Extenso)"
objeto_de_conhecimento: "Condições de Equilíbrio do Corpo Extenso"
habilidades: "EM13CNT101, EM13CNT301"
pré-requisitos: "fis1-c19-obj1-momento-forca.md"
nível_dificuldade: "Intermediário"
tempo_estimado_de_leitura: "50 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Condições de Equilíbrio", "Equilíbrio Translacional", "Equilíbrio Rotacional", "Centro de Gravidade", "Centro de Massa", "Barras Apoiadas", "Pontes e Vigas", "Escada com Atrito"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC); HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. Fundamentos de Física, vol. 1: Mecânica; RAMALHO, Francisco; FERRARO, Nicolau; TOLEDO, Paulo. Os Fundamentos da Física, vol. 1; SEARS, Francis W.; ZEMANSKY, Mark W.; YOUNG, Hugh D.; FREEDMAN, Roger A. Física I: Mecânica; TIPLER, Paul A.; MOSCA, Gene. Física para Cientistas e Engenheiros, vol. 1; NUSSENZVEIG, H. Moysés. Curso de Física Básica, vol. 1."
---

# Condições de Equilíbrio do Corpo Extenso

## Conceitos

### 1. Da Partícula ao Corpo Extenso: Graus de Liberdade e Rigidez

Na introdução ao estudo da Dinâmica Newtoniana, a Mecânica Clássica adota com grande frequência a hipótese simplificadora do ponto material (ou partícula). Sob essa aproximação, assume-se que todas as dimensões espaciais do corpo são perfeitamente desprezíveis quando confrontadas com as distâncias percorridas ou com a escala geométrica do fenômeno investigado (RAMALHO et al., 2014, p. 358). Uma consequência direta desse modelo é a existência de apenas três graus de liberdade cinemáticos no espaço tridimensional: os movimentos de translação ao longo dos eixos cartesianos $x$, $y$ e $z$. Em um ponto material, todas as linhas de ação das forças aplicadas concorrem obrigatoriamente em um único ponto geométrico. Por essa razão, a anulação da força resultante ($\sum \vec{F} = \vec{0}$) constitui a condição necessária e suficiente para assegurar o seu equilíbrio estático ou dinâmico.

Contudo, os sistemas mecânicos do mundo real — tais como pontes rodoviárias, vigas estruturais, guindastes portuários, escadas apoiadas, ferramentas manuais e o próprio esqueleto humano — possuem volume, comprimento, largura e distribuição espacial de massa que não podem ser reduzidos a um ponto geométrico sem a perda completa de fidelidade física (BRASIL, 2018, p. 552). Na análise desses sistemas, define-se como **corpo extenso** qualquer porção contínua de matéria cujas dimensões geométricas e forma desempenham papel determinante na distribuição e no efeito das forças aplicadas.

Quando as deformações microscópicas provocadas pelas forças externas são suficientemente pequenas para que as distâncias relativas entre quaisquer pares de partículas do corpo permaneçam constantes ao longo do tempo, o sistema é denominado **corpo rígido** (SEARS et al., 2016, p. 348). Ao abandonar a hipótese pontual e considerar o corpo rígido extenso, surge uma nova possibilidade fundamental de movimento: a **rotação**. Um corpo extenso pode perfeitamente apresentar força resultante translacional nula e, ainda assim, sofrer rotações aceleradas em torno de um eixo fixo ou móvel. Um exemplo clássico é o binário de forças: duas forças paralelas de mesma intensidade e sentidos opostos, aplicadas em extremidades opostas de um volante, somam vetor nulo em termos de translação, mas produzem torque resultante não nulo, acelerando a rotação do volante. Portanto, a estática de corpos extensos exige duas condições de equilíbrio independentes e simultâneas.

---

### 2. Primeira Condição de Equilíbrio: Equilíbrio Translacional

A **Primeira Condição de Equilíbrio** estabelece que a resultante de todas as forças externas que atuam sobre o corpo rígido deve ser estritamente nula:

$$ \sum \vec{F}_{\text{ext}} = \vec{0} $$

Essa condição decorre diretamente da Segunda Lei de Newton aplicada ao movimento do centro de massa do sistema. Quando a resultante das forças externas é nula, a aceleração linear do centro de massa do corpo é rigorosamente igual a zero ($\vec{a}_{CM} = \vec{0}$). Se o corpo estiver inicialmente em repouso em relação a um referencial inercial, ele permanecerá em repouso translacional; se estiver em movimento com velocidade vetorial constante ($\vec{v}_{CM} = \text{constante}$), permanecerá em equilíbrio dinâmico de translação (HALLIDAY; RESNICK; WALKER, 2016, p. 285).

Em problemas bidimensionais (coplanares), onde todas as forças atuam no plano cartesiano $xy$, a equação vetorial decompõe-se em duas equações algébricas escalares independentes:

$$ \sum F_x = 0 $$

$$ \sum F_y = 0 $$

onde $\sum F_x$ representa o somatório das componentes horizontais das forças externas e $\sum F_y$ o somatório das componentes verticais. Para que o equilíbrio translacional seja plenamente satisfeito, ambas as equações escalares devem ser verificadas de forma simultânea.

---

### 3. Segunda Condição de Equilíbrio: Equilíbrio Rotacional

A ausência de aceleração translacional não impede que um corpo extenso sofra giros acelerados. Para assegurar que o corpo não apresente aceleração angular ($\vec{\alpha} = \vec{0}$), deve-se impor a **Segunda Condição de Equilíbrio**, também denominada condição de equilíbrio de momentos ou equilíbrio rotacional:

O momento resultante (torque resultante) de todas as forças externas atuantes sobre o corpo, calculado em relação a um polo de referência arbitrário $O$, deve ser nulo:

$$ \sum \vec{M}_{O} = \vec{0} \quad \text{ou} \quad \sum \vec{\tau}_{O} = \vec{0} $$

Na abordagem escalar adotada no Ensino Médio para forças contidas em um mesmo plano, as rotações possíveis ocorrem em torno de eixos perpendiculares ao plano das forças. O momento de cada força individual $\vec{F}$ em relação ao polo $O$ é expresso por:

$$ M_O = \pm F \cdot b $$

onde:
- $F$ é o módulo da força aplicada (em newtons);
- $b$ é o **braço de alavanca** da força em relação ao polo $O$ (em metros), definido como a menor distância perpendicular traçada do polo $O$ até a linha de ação da força ($b = d \cdot \sin\theta$, sendo $d$ a distância entre o polo e o ponto de aplicação e $\theta$ o ângulo entre o segmento de posição e a linha da força);
- o sinal algébrico estabelece o sentido da tendência de giro provocada pela força.

Por convenção usual em Física e Engenharia:
- Torques que tendem a girar o corpo no sentido anti-horário recebem sinal positivo ($+$);
- Torques que tendem a girar o corpo no sentido horário recebem sinal negativo ($-$).

Assim, a soma algébrica dos momentos de todas as forças em relação ao polo $O$ deve anular-se rigorosamente (TIPLER; MOSCA, 2009, p. 318):

$$ \sum M_O = M_1 + M_2 + M_3 + \dots + M_n = 0 $$

Se a velocidade angular inicial do corpo em relação ao referencial for nula ($\omega = 0$), o corpo permanecerá em repouso rotacional estático.

---

### 4. O Teorema da Independência da Escolha do Polo de Rotação

Uma das propriedades mais poderosas da Estática é a **independência da escolha do ponto de referência para o cálculo dos momentos**. Um estudante poderia indagar: em relação a qual ponto do espaço devemos calcular a soma dos momentos para verificar o equilíbrio? A resposta é dada pelo seguinte teorema fundamental:

*Quando a Primeira Condição de Equilíbrio é satisfeita ($\sum \vec{F}_{\text{ext}} = \vec{0}$), se a soma dos momentos de todas as forças for nula em relação a um determinado polo $O$, ela será obrigatoriamente nula em relação a qualquer outro polo $O'$ escolhido no universo.*

#### Demonstração Algébrica Escalar (Nível Ensino Médio)

Considere um sistema de forças coplanares paralelas ao eixo vertical $y$ atuando ao longo de uma barra horizontal disposta sobre o eixo $x$, com pontos de aplicação $x_1, x_2, \dots, x_n$ medidos a partir de uma origem $O$ ($x_O = 0$).

Pela Primeira Condição de Equilíbrio vertical:
$$ \sum F_{y,i} = F_{y,1} + F_{y,2} + \dots + F_{y,n} = 0 $$

O momento resultante em relação à origem $O$ é a soma dos produtos de cada força por sua respectiva coordenada:
$$ \sum M_O = \sum (x_i \cdot F_{y,i}) = 0 $$

Suponha agora a escolha de um novo polo de momentos $O'$ situado na coordenada $x_{O'} = a$ sobre o eixo horizontal. A nova distância de cada ponto de aplicação ao novo polo $O'$ é dada por $x'_i = x_i - a$. O momento resultante em relação a $O'$ vale:

$$ \sum M_{O'} = \sum [ (x_i - a) \cdot F_{y,i} ] $$

Aplicando a propriedade distributiva da multiplicação sobre a subtração:
$$ \sum M_{O'} = \sum (x_i \cdot F_{y,i}) - \sum (a \cdot F_{y,i}) $$

Como o deslocamento $a$ é uma constante comum a todos os termos da somatória, podemos colocá-lo em evidência:
$$ \sum M_{O'} = \sum (x_i \cdot F_{y,i}) - a \cdot \left( \sum F_{y,i} \right) $$

Substituindo os valores conhecidos das condições de equilíbrio:
- O primeiro termo é $\sum M_O$, que é nulo ($\sum M_O = 0$);
- O termo entre parênteses é a força resultante vertical, que também é nula ($\sum F_{y,i} = 0$).

Logo:
$$ \sum M_{O'} = 0 - a \cdot (0) = 0 $$

Essa demonstração comprova rigorosamente que o momento resultante em relação ao novo polo $O'$ é identicamente nulo (SEARS et al., 2016, p. 348). 

#### Utilidade Prática na Resolução de Problemas
Como a escolha do polo $O$ é matematicamente arbitrária, o analista deve selecionar estrategicamente um polo que coincida com o ponto de aplicação de uma força externa desconhecida (como a reação de um apoio, uma articulação ou uma força normal). Como a distância da linha de ação dessa força ao polo escolhido é zero, seu braço de alavanca é nulo ($b = 0$), fazendo com que o momento dessa força não apareça na equação de rotação. Isso permite isolar e calcular diretamente outra incógnita do problema sem a necessidade de resolver sistemas lineares complexos de equações acopladas.

---

### 5. Centro de Massa (CM) e Centro de Gravidade (CG)

Para analisar o efeito da gravidade sobre um corpo extenso, surge uma questão conceitual imediata: em qual ponto da estrutura atua a força peso total? Cada partícula que compõe o corpo possui massa própria e é atraída individualmente pela Terra. Para tratar o corpo como uma unidade estática, é indispensável compreender os conceitos de Centro de Massa e Centro de Gravidade.

#### Centro de Massa (CM)
O **Centro de Massa** é o ponto geométrico que representa a posição média ponderada de toda a massa distribuída em um sistema material (TIPLER; MOSCA, 2009, p. 318). Para um sistema formado por $N$ partículas pontuais de massas $m_1, m_2, \dots, m_N$, situadas respectivamente nas coordenadas cartesianas $(x_1, y_1), (x_2, y_2), \dots, (x_N, y_N)$, as coordenadas do Centro de Massa $(x_{CM}, y_{CM})$ são dadas pelas médias ponderadas:

$$ x_{CM} = \frac{m_1 x_1 + m_2 x_2 + \dots + m_N x_N}{m_1 + m_2 + \dots + m_N} = \frac{\sum m_i x_i}{M_{\text{total}}} $$

$$ y_{CM} = \frac{m_1 y_1 + m_2 y_2 + \dots + m_N y_N}{m_1 + m_2 + \dots + m_N} = \frac{\sum m_i y_i}{M_{\text{total}}} $$

sendo $M_{\text{total}} = \sum m_i$ a massa total do sistema. O Centro de Massa depende unicamente da geometria do corpo e da distribuição espacial de sua densidade material, sendo uma propriedade intrínseca do objeto que independe da presença de campos de força externos.

#### Centro de Gravidade (CG)
O **Centro de Gravidade** é o ponto de aplicação da força peso resultante que a Terra (ou outro corpo celeste) exerce sobre a totalidade do corpo extenso (NUSSENZVEIG, 2013, p. 242). O peso total $\vec{P}$ é o somatório vetorial de todos os pesos elementares das frações que compõem o corpo: $\vec{P} = \sum \vec{P}_i$.

O ponto de aplicação dessa resultante deve ser tal que o torque do peso total em relação a qualquer polo seja rigorosamente igual à soma dos torques produzidos pelos pesos individuais de cada fração de massa:

$$ x_{CG} \cdot P_{\text{total}} = \sum (x_i \cdot P_i) \implies x_{CG} = \frac{\sum (x_i \cdot m_i g_i)}{\sum (m_i g_i)} $$

#### Condição de Coincidência entre CM e CG
Se o corpo estiver inteiramente imerso em um **campo gravitacional uniforme** — onde a aceleração da gravidade $\vec{g}$ possui o mesmo módulo, direção e sentido em todos os pontos ocupados pela matéria —, a grandeza $g$ é uma constante idêntica para todas as partes ($g_i = g$). Colocando $g$ em evidência no numerador e no denominador da equação do CG, obtemos:

$$ x_{CG} = \frac{g \cdot \sum (m_i x_i)}{g \cdot \sum m_i} = \frac{\sum m_i x_i}{\sum m_i} = x_{CM} $$

Portanto, em qualquer região onde a gravidade é uniforme, **o Centro de Gravidade coincide perfeitamente com o Centro de Massa** (RAMALHO et al., 2014, p. 358). Essa é a situação exata de todas as estruturas comuns analisadas na engenharia civil, na mecânica cotidiana e nas questões do Ensino Médio.

*Nota Científica:* A não coincidência entre CM e CG só ocorre em corpos com dimensões astronômicas ou estruturas com quilômetros de extensão vertical (como cabos espaciais hipotéticos ou montanhas gigantescas), onde o campo gravitacional terrestre decresce sensivelmente com a altitude ($g \propto 1/r^2$). Nessas situações raras, as porções inferiores do corpo sofrem atração gravitacional por unidade de massa ligeiramente superior às porções superiores, fazendo com que o CG fique localizado milímetros ou centímetros abaixo do CM.

#### Centros de Massa Fora da Matéria Física
Um equívoco intuitivo muito frequente é presumir que o Centro de Massa precisa localizar-se obrigatoriamente no interior da substância sólida do objeto. Isso não é verdade: o CM é uma posição geométrica média ponderada. Em corpos ocos, curvos ou em anel — tais como uma aliança metálica, uma ferradura de cavalo, um copo vazio, uma casca esférica oca ou um bumerangue —, o Centro de Massa situa-se no espaço geométrico vazio ou no ar circundante, fora de qualquer partícula sólida.

#### Determinação Experimental do Centro de Gravidade
Para corpos planos de formato irregular e densidade desconhecida, o CG pode ser localizado experimentalmente por meio do método da **suspensão por fios de prumo**:
1. Suspende-se o corpo livremente a partir de um ponto arbitrário $A$ de sua borda. Sob a ação da gravidade e da tensão no ponto de suspensão, o corpo oscila e atinge o equilíbrio estático quando o torque do peso em relação ao ponto de suspensão se anula. Isso ocorre necessariamente quando o Centro de Gravidade se posiciona exatamente sobre a linha vertical que passa pelo ponto de apoio $A$. Traça-se essa primeira linha vertical sobre a superfície do corpo.
2. Em seguida, suspende-se o corpo por um segundo ponto de apoio distinto $B$, não colinear com o primeiro, e traça-se a nova linha vertical de equilíbrio.
3. Como o Centro de Gravidade deve pertencer simultaneamente a ambas as retas verticais de sustentação, o ponto exato de cruzamento dessas duas linhas corresponde à posição unívoca do Centro de Gravidade do objeto.

---

### 6. Estabilidade do Equilíbrio e o Polígono de Apoio

Estar em equilíbrio mecânico não significa que o repouso seja permanente diante de perturbações do ambiente. A depender do comportamento do sistema após receber um pequeno empurrão ou deslocamento angular, o equilíbrio de um corpo extenso classifica-se em três tipos fundamentais (HALLIDAY; RESNICK; WALKER, 2016, p. 285):

1. **Equilíbrio Estável:** Ao ser ligeiramente afastado de sua posição de repouso por uma pequena perturbação externa, o corpo gera forças ou torques restauradores que atuam no sentido de reconduzi-lo à configuração inicial. Fisicamente, a posição de repouso estável corresponde a uma cota mínima da altura do seu Centro de Gravidade em relação ao entorno imediato. Exemplo: um cone apoiado sobre sua base circular plana, ou uma régua suspensa pela extremidade superior.
2. **Equilíbrio Instável:** Uma perturbação infinitesimal induz o surgimento de forças ou torques perturbadores que amplificam o desvio inicial, afastando o corpo cada vez mais da configuração de repouso até provocar seu tombamento ou queda. A posição de equilíbrio instável corresponde a uma cota máxima da altura do Centro de Gravidade. Exemplo: um lápis equilibrado sobre a sua ponta fina, ou um cone apoiado precariamente sobre o seu vértice.
3. **Equilíbrio Indiferente (ou Neutro):** Ao ser deslocado ou girado, as forças continuam em equilíbrio perfeito e o Centro de Gravidade mantém rigorosamente a mesma cota vertical em relação ao plano de apoio. O corpo não tende nem a retornar nem a se afastar da nova posição assumida, permanecendo em repouso na nova configuração. Exemplo: uma esfera homogênea apoiada sobre uma mesa horizontal plana, ou um cilindro apoiado sobre sua superfície lateral curva.

#### O Polígono de Apoio e a Linha de Ação do Peso
Para corpos apoiados sobre superfícies horizontais, a estabilidade estática contra o tombamento depende da relação espacial entre o Centro de Gravidade e o **polígono de apoio** (também chamado de base de sustentação). O polígono de apoio é a região geométrica convexa delimitada pelas linhas perimetrais que conectam todos os pontos extremos de contato físico entre o corpo e o solo.

O critério fundamental de sustentação afirma:
*Um corpo rígido apoiado permanece em equilíbrio estático sem tombar enquanto a linha de ação vertical descendente da força peso, traçada a partir do seu Centro de Gravidade, interceptar a região interior do polígono de apoio.*

Quando o corpo é inclinado, seu Centro de Gravidade sofre uma rotação e sua projeção vertical se desloca em direção à aresta externa de contato. No instante em que a linha vertical do peso passa exatamente sobre a aresta extrema da base, o sistema atinge o estado de **equilíbrio crítico** (iminência de tombamento). Se o ângulo de inclinação for aumentado além desse limite, a linha de ação do peso cai fora do polígono de apoio. Nesse instante, o torque exercido pela força peso em relação à aresta de apoio passa a atuar a favor do giro de queda, tornando o tombamento inevitável. Por essa razão, veículos de corrida, guindastes e arranha-céus são projetados com centros de gravidade baixos e bases de sustentação amplas, maximizando a margem de segurança contra o tombamento acidental.

---

## Exemplos (Na Prática)

### Exemplo 1: Barra Homogênea com Apoios Simples e Trecho em Balanço

**Enunciado:**
Uma viga de aço homogênea de seção reta uniforme, comprimento total $L = 6{,}0\text{ m}$ e massa $M = 180\text{ kg}$ repousa horizontalmente sobre dois apoios verticais estreitos denominados $A$ e $B$. O apoio $A$ encontra-se na extremidade esquerda da viga ($x_A = 0$), enquanto o apoio $B$ está situado a $4{,}0\text{ m}$ de distância de $A$ ($x_B = 4{,}0\text{ m}$). A porção da viga compreendida entre $4{,}0\text{ m}$ e $6{,}0\text{ m}$ configura um trecho em balanço livre. Um operário de massa $m = 90\text{ kg}$ caminha sobre a viga no sentido de $A$ para a extremidade livre direita ($x = 6{,}0\text{ m}$). Considere a aceleração da gravidade local como $g = 10\text{ m/s}^2$.

a) Calcule as forças de reação normais exercidas pelos apoios $A$ e $B$ quando o operário está posicionado a $1{,}0\text{ m}$ da extremidade esquerda ($x = 1{,}0\text{ m}$).
b) Determine a posição máxima $x_{\text{lim}}$ que o operário pode atingir no trecho em balanço antes que a viga perca o contato com o apoio $A$ e inicie o tombamento em torno de $B$.

#### Resolução Passo a Passo

**Etapa 1: Determinação das Forças Atuantes e Pesos do Sistema**
- Como a viga é homogênea e uniforme, seu Centro de Gravidade localiza-se exatamente no ponto médio de seu comprimento total:
  $$ x_{CG} = \frac{L}{2} = \frac{6{,}0\text{ m}}{2} = 3{,}0\text{ m} $$
- O peso próprio da viga atua verticalmente para baixo em $x = 3{,}0\text{ m}$:
  $$ P_{\text{viga}} = M \cdot g = 180\text{ kg} \times 10\text{ m/s}^2 = 1.800\text{ N} $$
- O peso do operário atua verticalmente para baixo na coordenada genérica $x$:
  $$ P_{\text{op}} = m \cdot g = 90\text{ kg} \times 10\text{ m/s}^2 = 900\text{ N} $$
- Os apoios simples exercem forças de reação normais de sustentação verticais para cima, denominadas $N_A$ e $N_B$.

**Etapa 2: Resolução do Item (a) — Operário em $x = 1{,}0\text{ m}$**
Para calcular diretamente a reação normal $N_B$ sem a necessidade de um sistema acoplado, aplicamos a Segunda Condição de Equilíbrio adotando como polo de rotação o próprio apoio $A$ ($x = 0$). Com essa escolha estratégica, o braço de alavanca de $N_A$ é nulo ($b_A = 0$), eliminando $N_A$ da equação de momentos.

Adotando a convenção de torque positivo no sentido anti-horário e negativo no sentido horário:
- O peso do operário está a $1{,}0\text{ m}$ de $A$ e tende a girar a viga no sentido horário (torque negativo):
  $$ M_{P_{\text{op}}, A} = - P_{\text{op}} \cdot d_{\text{op}} = - 900\text{ N} \times 1{,}0\text{ m} = - 900\text{ N}\cdot\text{m} $$
- O peso da viga está a $3{,}0\text{ m}$ de $A$ e tende a girar a viga no sentido horário (torque negativo):
  $$ M_{P_{\text{viga}}, A} = - P_{\text{viga}} \cdot d_{CG} = - 1.800\text{ N} \times 3{,}0\text{ m} = - 5.400\text{ N}\cdot\text{m} $$
- A reação do apoio $B$ atua para cima a $4{,}0\text{ m}$ de $A$, tendendo a girar a viga no sentido anti-horário (torque positivo):
  $$ M_{N_B, A} = + N_B \cdot d_B = + N_B \times 4{,}0\text{ m} $$

Impondo $\sum M_A = 0$:
$$ - 900 - 5.400 + 4{,}0 \cdot N_B = 0 $$
$$ 4{,}0 \cdot N_B = 6.300 $$
$$ N_B = \frac{6.300}{4{,}0} = 1.575\text{ N} $$

Agora, aplicamos a Primeira Condição de Equilíbrio vertical ($\sum F_y = 0$):
$$ N_A + N_B - P_{\text{op}} - P_{\text{viga}} = 0 $$
$$ N_A + 1.575 - 900 - 1.800 = 0 $$
$$ N_A = 2.700 - 1.575 = 1.125\text{ N} $$

*Conclusão do item (a):* Quando o operário está em $x = 1{,}0\text{ m}$, as reações de sustentação nos apoios são $N_A = 1.125\text{ N}$ e $N_B = 1.575\text{ N}$.

**Etapa 3: Resolução do Item (b) — Condição Crítica de Tombamento**
À medida que o operário ultrapassa o apoio $B$ e avança pelo trecho em balanço ($x > 4{,}0\text{ m}$), seu peso passa a produzir um torque no sentido horário em relação ao apoio $B$, tendendo a erguer a extremidade esquerda da viga. Consequentemente, o esforço exigido do apoio $A$ diminui progressivamente.

No limiar de tombamento, a viga está na iminência de perder o contato físico com o suporte $A$. Portanto, a condição matemática de contorno é:
$$ N_A = 0 $$

Nessa situação, todo o suporte vertical passa a ser concentrado exclusivamente no apoio $B$. Para determinar a posição crítica $x_{\text{lim}}$, escolhemos o polo de rotação exatamente no apoio $B$ ($x = 4{,}0\text{ m}$):
- O Centro de Gravidade da viga está em $x = 3{,}0\text{ m}$, ou seja, $1{,}0\text{ m}$ à esquerda de $B$ ($d = 4{,}0 - 3{,}0 = 1{,}0\text{ m}$). Como o peso atua para baixo à esquerda do apoio, ele tende a girar a viga no sentido anti-horário, exercendo torque restaurador positivo:
  $$ M_{P_{\text{viga}}, B} = + P_{\text{viga}} \times (4{,}0 - 3{,}0) = + 1.800\text{ N} \times 1{,}0\text{ m} = + 1.800\text{ N}\cdot\text{m} $$
- O operário está localizado em $x_{\text{lim}} > 4{,}0\text{ m}$, à direita de $B$, com braço de alavanca dado por $(x_{\text{lim}} - 4{,}0)$. Seu peso atua para baixo à direita do apoio, tendendo a girar a viga no sentido horário (torque desestabilizador negativo):
  $$ M_{P_{\text{op}}, B} = - P_{\text{op}} \times (x_{\text{lim}} - 4{,}0) = - 900 \cdot (x_{\text{lim}} - 4{,}0) $$

Impondo o equilíbrio de momentos no limiar com $N_A = 0$ ($\sum M_B = 0$):
$$ + 1.800 - 900 \cdot (x_{\text{lim}} - 4{,}0) = 0 $$
$$ 900 \cdot (x_{\text{lim}} - 4{,}0) = 1.800 $$
$$ x_{\text{lim}} - 4{,}0 = \frac{1.800}{900} = 2{,}0\text{ m} $$
$$ x_{\text{lim}} = 4{,}0 + 2{,}0 = 6{,}0\text{ m} $$

*Interpretação Física:* O cálculo indica que o operário pode caminhar até exatamente $x_{\text{lim}} = 6{,}0\text{ m}$, que corresponde à ponta extrema da viga, sem que ela tombe. Ao alcançar a borda exata ($x = 6{,}0\text{ m}$), a força normal no apoio $A$ torna-se rigorosamente nula ($N_A = 0$), alcançando o equilíbrio estático crítico. Qualquer massa adicional além dos $90\text{ kg}$ na ponta romperia o equilíbrio e faria a viga tombar.

---

### Exemplo 2: Ponte Rodoviária Biapoiada com Veículo em Trânsito

**Enunciado:**
Uma ponte rodoviária retilínea é sustentada em suas extremidades por dois pilares rígidos de concreto denominados Pilar $A$ e Pilar $B$. A extensão total da viga da ponte entre os apoios é de $L = 30{,}0\text{ m}$, e sua massa é de $M = 60\text{ toneladas}$ ($60.000\text{ kg}$), distribuída de forma homogênea. Um caminhão carregado de massa total $m = 20\text{ toneladas}$ ($20.000\text{ kg}$) trafega sobre a ponte, deslocando-se do Pilar $A$ ($x = 0$) em direção ao Pilar $B$ ($x = 30{,}0\text{ m}$). Considere $g = 10\text{ m/s}^2$.

a) Deduza as equações que fornecem a força vertical de sustentação em cada um dos pilares, $N_A(x)$ e $N_B(x)$, em função da posição horizontal $x$ ocupada pelo caminhão ao longo do vão.
b) Calcule a força exercida sobre cada pilar quando o caminhão está a um terço do caminho ($x = 10{,}0\text{ m}$).
c) Identifique a sobrecarga máxima imposta a um único pilar e em qual posição do veículo ela se manifesta.

#### Resolução Passo a Passo

**Etapa 1: Pesos Totais dos Elementos**
Convertendo as massas para o Sistema Internacional e calculando os módulos dos pesos:
- Peso próprio da ponte:
  $$ P_{\text{ponte}} = 60.000\text{ kg} \times 10\text{ m/s}^2 = 600.000\text{ N} = 600\text{ kN} $$
  Por homogeneidade, o Centro de Gravidade da viga da ponte situa-se exatamente na metade do vão: $x_{CG} = L/2 = 15{,}0\text{ m}$.
- Peso do caminhão:
  $$ P_{\text{cam}} = 20.000\text{ kg} \times 10\text{ m/s}^2 = 200.000\text{ N} = 200\text{ kN} $$
  Esse peso atua na coordenada variável $x \in [0; 30{,}0\text{ m}]$.

**Etapa 2: Dedução das Equações $N_A(x)$ e $N_B(x)$ — Item (a)**
Para isolar a força normal $N_B$, calculamos os momentos de todas as forças em relação ao pilar $A$ ($x = 0$). Pelo Teorema da Independência do Polo, o torque de $N_A$ em relação a $A$ é zero:
- O peso da ponte atua a $L/2$ de $A$, gerando torque horário:
  $$ M_{P_{\text{ponte}}, A} = - P_{\text{ponte}} \cdot \left(\frac{L}{2}\right) $$
- O peso do caminhão atua na distância $x$ de $A$, gerando torque horário:
  $$ M_{P_{\text{cam}}, A} = - P_{\text{cam}} \cdot x $$
- A reação do pilar $B$ atua na distância $L$ de $A$, gerando torque anti-horário:
  $$ M_{N_B, A} = + N_B \cdot L $$

Impondo a condição de equilíbrio rotacional $\sum M_A = 0$:
$$ - P_{\text{ponte}} \cdot \left(\frac{L}{2}\right) - P_{\text{cam}} \cdot x + N_B \cdot L = 0 $$
$$ N_B \cdot L = P_{\text{ponte}} \cdot \frac{L}{2} + P_{\text{cam}} \cdot x $$
Dividindo toda a equação pelo comprimento do vão $L$:
$$ N_B(x) = \frac{P_{\text{ponte}}}{2} + P_{\text{cam}} \cdot \left(\frac{x}{L}\right) $$

Substituindo os valores numéricos $P_{\text{ponte}} = 600\text{ kN}$, $P_{\text{cam}} = 200\text{ kN}$ e $L = 30{,}0\text{ m}$:
$$ N_B(x) = 300 + 200 \cdot \left(\frac{x}{30{,}0}\right) = 300 + \frac{20}{3} \cdot x \quad (\text{em kN}) $$

Para determinar $N_A(x)$, aplicamos a Primeira Condição de Equilíbrio vertical ($\sum F_y = 0$):
$$ N_A(x) + N_B(x) - P_{\text{ponte}} - P_{\text{cam}} = 0 $$
$$ N_A(x) = (P_{\text{ponte}} + P_{\text{cam}}) - N_B(x) $$
$$ N_A(x) = (600 + 200) - \left[ \frac{P_{\text{ponte}}}{2} + P_{\text{cam}} \cdot \left(\frac{x}{L}\right) \right] $$
$$ N_A(x) = \frac{P_{\text{ponte}}}{2} + P_{\text{cam}} \cdot \left(1 - \frac{x}{L}\right) $$

Substituindo numericamente:
$$ N_A(x) = 300 + 200 \cdot \left(1 - \frac{x}{30{,}0}\right) = 500 - \frac{20}{3} \cdot x \quad (\text{em kN}) $$

Observe a notável elegância analítica dessas funções lineares: a parcela do peso próprio da ponte ($300\text{ kN}$) é dividida igualmente e de forma estática entre os dois pilares, enquanto o peso do caminhão é distribuído de forma inversamente proporcional à distância do veículo a cada pilar (RAMALHO et al., 2014, p. 362).

**Etapa 3: Resolução do Item (b) — Caminhão em $x = 10{,}0\text{ m}$**
Substituindo $x = 10{,}0\text{ m}$ nas fórmulas deduzidas:
$$ N_B(10) = 300 + \frac{20}{3} \times 10{,}0 = 300 + 66{,}67 = 366{,}67\text{ kN} = 366.670\text{ N} $$
$$ N_A(10) = 500 - \frac{20}{3} \times 10{,}0 = 500 - 66{,}67 = 433{,}33\text{ kN} = 433.330\text{ N} $$

A soma total confere perfeitamente: $366{,}67 + 433{,}33 = 800\text{ kN} = P_{\text{total}}$. Como o caminhão está mais próximo do pilar $A$, esse pilar suporta uma fração substancialmente maior da carga móvel.

**Etapa 4: Resolução do Item (c) — Carga Máxima Suportada**
Analisando as funções lineares de reação:
- O pilar $A$ atinge sua carga máxima quando o caminhão entra na ponte, exatamente sobre ele em $x = 0$:
  $$ N_{A,\text{máx}} = N_A(0) = 300 + 200 \cdot (1 - 0) = 500\text{ kN} $$
- O pilar $B$ atinge sua carga máxima quando o caminhão atinge a outra margem, posicionado sobre ele em $x = 30{,}0\text{ m}$:
  $$ N_{B,\text{máx}} = N_B(30) = 300 + 200 \cdot (1) = 500\text{ kN} $$

Portanto, a força máxima absoluta que cada pilar de fundação deve ser dimensionado para suportar é de $500\text{ kN}$ ($500.000\text{ N}$ ou $50\text{ toneladas-força}$).

---

### Exemplo 3: Viga Sustentada por Cabo Oblíquo e Articulada na Parede

**Enunciado:**
Uma haste metálica uniforme e homogênea de comprimento $L = 4{,}0\text{ m}$ e massa $M = 60\text{ kg}$ está articulada em sua extremidade esquerda $A$ a uma parede vertical por meio de um pino cilíndrico sem atrito. A haste é mantida rigorosamente na posição horizontal por um cabo de aço ideal inextensível fixado à sua extremidade direita $B$. A outra ponta do cabo está presa à parede em um ponto acima de $A$, de tal modo que o cabo forma um ângulo $\theta = 30^\circ$ com a haste horizontal. Além do peso próprio da haste, uma carga pontual de massa $m = 100\text{ kg}$ está suspensa por um fio curto preso na extremidade direita $B$. Adote $g = 10\text{ m/s}^2$, $\sin 30^\circ = 0{,}50$ e $\cos 30^\circ = 0{,}866$.

a) Calcule a força de tração $T$ desenvolvida no cabo de sustentação.
b) Determine as componentes horizontal ($H_A$) e vertical ($V_A$) da força exercida pela articulação da parede sobre a haste em $A$.
c) Calcule o módulo da força total de reação da articulação e o ângulo de sua linha de ação.

#### Resolução Passo a Passo

**Etapa 1: Diagrama de Corpo Livre e Levantamento das Forças**
Identificamos as quatro forças que atuam sobre a viga horizontal $AB$:
1. **Peso da viga ($\vec{P}_v$):** Atua no Centro de Gravidade da viga homogênea, que se localiza no seu ponto médio ($x = L/2 = 2{,}0\text{ m}$ de $A$):
   $$ P_v = M \cdot g = 60\text{ kg} \times 10\text{ m/s}^2 = 600\text{ N} \quad (\text{vertical para baixo}) $$
2. **Peso da carga suspensa ($\vec{P}_c$):** Atua na extremidade $B$ ($x = L = 4{,}0\text{ m}$):
   $$ P_c = m \cdot g = 100\text{ kg} \times 10\text{ m/s}^2 = 1.000\text{ N} \quad (\text{vertical para baixo}) $$
3. **Tração do cabo ($\vec{T}$):** Atua na extremidade $B$, puxando a viga para a esquerda e para cima, fazendo ângulo $\theta = 30^\circ$ com a viga horizontal. Decompondo a tração:
   - Componente horizontal: $T_x = T \cos 30^\circ$ (apontando para a esquerda, empurrando a viga contra a parede).
   - Componente vertical: $T_y = T \sin 30^\circ$ (apontando para cima, sustentando a viga).
4. **Reação da articulação no pino $A$ ($\vec{R}_A$):** Como a direção da força da articulação é a priori desconhecida, nós a representamos por suas componentes retangulares ortogonais:
   - Componente horizontal $H_A$ (adotada horizontalmente para a direita, para equilibrar a tração horizontal do cabo);
   - Componente vertical $V_A$ (adotada verticalmente para cima).

**Etapa 2: Determinação da Tração $T$ — Item (a)**
Aplicamos a Segunda Condição de Equilíbrio adotando a articulação $A$ como polo de momentos ($\sum M_A = 0$). Como as forças $H_A$ e $V_A$ passam exatamente pelo polo $A$, seus braços de alavanca são nulos e elas não geram torque em relação a $A$. Da mesma forma, a linha de ação da componente horizontal $T_x$ passa ao longo do eixo longitudinal da viga, cruzando o polo $A$, tendo braço nulo ($b = 0$).

Portanto, apenas as forças verticais ou componentes perpendiculares produzem torque em relação a $A$:
- O peso da viga gera torque horário (negativo):
  $$ M_{P_v, A} = - P_v \cdot \left(\frac{L}{2}\right) = - 600\text{ N} \times 2{,}0\text{ m} = - 1.200\text{ N}\cdot\text{m} $$
- O peso da carga suspensa gera torque horário (negativo):
  $$ M_{P_c, A} = - P_c \cdot L = - 1.000\text{ N} \times 4{,}0\text{ m} = - 4.000\text{ N}\cdot\text{m} $$
- A componente vertical da tração ($T_y = T \sin 30^\circ$) atua na extremidade $B$ a uma distância $L = 4{,}0\text{ m}$, gerando torque anti-horário (positivo):
  $$ M_{T, A} = + (T \sin 30^\circ) \cdot L = + T \cdot (0{,}50) \cdot 4{,}0\text{ m} = + 2{,}0 \cdot T $$

Impondo $\sum M_A = 0$:
$$ - 1.200 - 4.000 + 2{,}0 \cdot T = 0 $$
$$ 2{,}0 \cdot T = 5.200 $$
$$ T = \frac{5.200}{2{,}0} = 2.600\text{ N} $$

*Conclusão do item (a):* A tração que o cabo de aço deve suportar é de $2.600\text{ N}$.

**Etapa 3: Determinação das Componentes da Reação $H_A$ e $V_A$ — Item (b)**
Com o valor de $T = 2.600\text{ N}$ determinado, aplicamos a Primeira Condição de Equilíbrio em suas duas componentes cartesianas:

*Equilíbrio Translacional Horizontal ($\sum F_x = 0$):*
$$ H_A - T_x = 0 \implies H_A = T \cos 30^\circ $$
$$ H_A = 2.600\text{ N} \times 0{,}866 \approx 2.251{,}6\text{ N} $$
A parede empurra a viga horizontalmente para a direita com uma força normal de compressão de aproximadamente $2.251{,}6\text{ N}$.

*Equilíbrio Translacional Vertical ($\sum F_y = 0$):*
$$ V_A + T_y - P_v - P_c = 0 $$
$$ V_A + T \sin 30^\circ - 600 - 1.000 = 0 $$
$$ V_A + (2.600 \times 0{,}50) - 1.600 = 0 $$
$$ V_A + 1.300 - 1.600 = 0 $$
$$ V_A = 1.600 - 1.300 = 300\text{ N} $$

Como $V_A$ resultou em um valor positivo ($+300\text{ N}$), o sentido adotado (para cima) estava perfeitamente correto (SEARS et al., 2016, p. 352). O pino da articulação sustenta verticalmente $300\text{ N}$ da carga total, enquanto a componente vertical do cabo suporta os restantes $1.300\text{ N}$.

**Etapa 4: Módulo e Direção da Força Total na Articulação — Item (c)**
A força resultante exercida pelo pino sobre a haste é a soma vetorial de suas componentes ortogonais:
$$ R_A = \sqrt{H_A^2 + V_A^2} = \sqrt{(2.251{,}6)^2 + (300)^2} $$
$$ R_A = \sqrt{5.069.702 + 90.000} = \sqrt{5.159.702} \approx 2.271{,}5\text{ N} $$

A inclinação angular $\alpha$ dessa força em relação à horizontal é:
$$ \tan\alpha = \frac{V_A}{H_A} = \frac{300}{2.251{,}6} \approx 0{,}1332 \implies \alpha \approx 7{,}6^\circ $$
A reação da articulação tem intensidade de aproximadamente $2.271{,}5\text{ N}$, apontando para a direita e inclinada cerca de $7{,}6^\circ$ acima da viga horizontal.

---

### Exemplo 4: Escada Homogênea Apoiada na Parede com Atrito no Solo

**Enunciado:**
Uma escada homogênea de comprimento $L = 5{,}0\text{ m}$ e massa $M = 20\text{ kg}$ está apoiada com sua extremidade superior encostada em uma parede vertical perfeitamente lisa (atrito nulo) e com sua base apoiada sobre um piso horizontal rugoso, cujo coeficiente de atrito estático com a escada vale $\mu_e = 0{,}40$. A escada forma um ângulo $\theta$ com o piso horizontal. Adote $g = 10\text{ m/s}^2$.

a) Deduza a expressão analítica geral para o coeficiente de atrito estático mínimo $\mu_{e,\text{mín}}$ necessário para manter a escada descarregada em equilíbrio estático, em função exclusivamente do ângulo de inclinação $\theta$.
b) Calcule o ângulo mínimo de inclinação $\theta_{\text{mín}}$ para o qual a escada não desliza sob a ação de seu próprio peso quando $\mu_e = 0{,}40$.
c) Suponha que a escada esteja posicionada em um ângulo $\theta = 60^\circ$ ($\sin 60^\circ = 0{,}866$ e $\cos 60^\circ = 0{,}500$). Um pintor de massa $m = 80\text{ kg}$ sobe pela escada. Determine a que fração de distância $d/L$ ao longo da escada o pintor pode subir com segurança antes que a base comece a escorregar pelo chão.

#### Resolução Passo a Passo

**Etapa 1: Diagrama de Forças da Escada Apoiada**
Seja $A$ o ponto de contato da base com o piso horizontal e $B$ o ponto de contato do topo com a parede vertical:
1. **No ponto de apoio inferior $A$ (piso horizontal rugoso):**
   - Força normal vertical de sustentação do solo: $N_c$ (apontando verticalmente para cima).
   - Força de atrito estático horizontal do solo: $f_{at}$ (apontando horizontalmente para a direita, impedindo a base de escorregar para a esquerda).
2. **No Centro de Gravidade da escada (ponto médio, a $L/2$ de $A$):**
   - Peso próprio da escada: $P_e = M g = 20\text{ kg} \times 10\text{ m/s}^2 = 200\text{ N}$ (vertical para baixo).
3. **No ponto de apoio superior $B$ (parede vertical lisa):**
   - Força normal horizontal da parede: $N_p$ (apontando horizontalmente para a esquerda, perpendicular à parede). Como a parede é lisa, a componente de atrito na parede é zero ($f_{at,\text{parede}} = 0$).

**Etapa 2: Dedução Geral do Coeficiente Mínimo — Item (a)**
Aplicamos a Primeira Condição de Equilíbrio translacional:
- Equilíbrio horizontal ($\sum F_x = 0$):
  $$ f_{at} - N_p = 0 \implies f_{at} = N_p $$
- Equilíbrio vertical ($\sum F_y = 0$):
  $$ N_c - P_e = 0 \implies N_c = P_e = M g $$

Agora, aplicamos a Segunda Condição de Equilíbrio adotando como polo o ponto de contato com o chão $A$ ($\sum M_A = 0$). Essa escolha anula os torques de $N_c$ e de $f_{at}$:
- O peso $P_e$ atua no ponto médio da haste ($L/2$). O braço de alavanca perpendicular à linha vertical do peso é a projeção horizontal: $b_{P} = \frac{L}{2} \cos\theta$. Seu torque tende a girar a escada no sentido horário (negativo):
  $$ M_{P_e, A} = - P_e \cdot \left( \frac{L}{2} \cos\theta \right) $$
- A força da parede $N_p$ atua no topo $B$ (distância $L$ ao longo da haste). O braço de alavanca perpendicular à linha horizontal da força é a projeção vertical: $b_{N_p} = L \sin\theta$. Seu torque tende a girar a escada no sentido anti-horário (positivo):
  $$ M_{N_p, A} = + N_p \cdot (L \sin\theta) $$

Impondo $\sum M_A = 0$:
$$ N_p \cdot L \sin\theta - P_e \cdot \frac{L}{2} \cos\theta = 0 $$
Dividindo toda a equação pelo comprimento não nulo $L$:
$$ N_p \sin\theta = \frac{P_e}{2} \cos\theta \implies N_p = \frac{P_e}{2} \cdot \frac{\cos\theta}{\sin\theta} = \frac{P_e}{2 \tan\theta} $$

Pela lei do atrito estático de Coulomb-Amontons, a força de atrito solicitada não pode ultrapassar o valor máximo admissível:
$$ f_{at} \le f_{at,\text{máx}} = \mu_e N_c $$

Substituindo $f_{at} = N_p = \frac{P_e}{2 \tan\theta}$ e $N_c = P_e$:
$$ \frac{P_e}{2 \tan\theta} \le \mu_e P_e $$
Dividindo ambos os membros pela magnitude estritamente positiva do peso $P_e$:
$$ \mu_e \ge \frac{1}{2 \tan\theta} $$

Assim, o coeficiente de atrito estático mínimo exigido é:
$$ \mu_{e,\text{mín}} = \frac{1}{2 \tan\theta} $$

**Etapa 3: Cálculo do Ângulo Mínimo de Não Escorregamento — Item (b)**
Para $\mu_e = 0{,}40$, substituímos na inequação de fronteira:
$$ 0{,}40 \ge \frac{1}{2 \tan\theta_{\text{mín}}} \implies 2 \tan\theta_{\text{mín}} \ge \frac{1}{0{,}40} = 2{,}5 $$
$$ \tan\theta_{\text{mín}} = \frac{2{,}5}{2} = 1{,}25 $$
$$ \theta_{\text{mín}} = \arctan(1{,}25) \approx 51{,}34^\circ $$

*Interpretação Física:* Se a escada for posicionada com uma inclinação inferior a aproximadamente $51{,}34^\circ$ com a horizontal, ela escorregará espontaneamente sob a ação de seu próprio peso.

**Etapa 4: Trabalhador Subindo a Escada com $\theta = 60^\circ$ — Item (c)**
Considere agora a escada posicionada a $\theta = 60^\circ$. Para esse ângulo:
$\tan 60^\circ = \sqrt{3} \approx 1{,}732$.
O pintor de peso $P_{\text{pintor}} = m \cdot g = 80\text{ kg} \times 10\text{ m/s}^2 = 800\text{ N}$ sobe uma distância $d$ medida a partir da base $A$ ao longo da haste.

Recalculando as condições de equilíbrio com a presença do pintor:
1. *Equilíbrio vertical ($\sum F_y = 0$):*
   $$ N_c = P_e + P_{\text{pintor}} = 200\text{ N} + 800\text{ N} = 1.000\text{ N} $$
2. *Força máxima de atrito estático disponível no piso:*
   $$ f_{at,\text{máx}} = \mu_e N_c = 0{,}40 \times 1.000\text{ N} = 400\text{ N} $$
3. *Equilíbrio rotacional em relação ao polo $A$ ($\sum M_A = 0$):*
   O pintor acrescenta um torque horário de magnitude $P_{\text{pintor}} \cdot (d \cos\theta)$:
   $$ N_p \cdot L \sin\theta - P_e \cdot \left(\frac{L}{2}\right) \cos\theta - P_{\text{pintor}} \cdot (d \cos\theta) = 0 $$
   Dividindo todos os termos por $\cos\theta$:
   $$ N_p \cdot L \tan\theta - P_e \cdot \frac{L}{2} - P_{\text{pintor}} \cdot d = 0 $$
   $$ N_p = \frac{P_e \cdot \frac{L}{2} + P_{\text{pintor}} \cdot d}{L \tan\theta} $$
4. *Equilíbrio horizontal ($\sum F_x = 0$):*
   A força de atrito solicitada é $f_{at} = N_p$. Na iminência de escorregamento, $f_{at} = f_{at,\text{máx}} = 400\text{ N}$. Portanto:
   $$ 400 = \frac{200 \cdot \left(\frac{5{,}0}{2}\right) + 800 \cdot d}{5{,}0 \cdot \tan 60^\circ} $$
   $$ 400 = \frac{500 + 800 \cdot d}{5{,}0 \times 1{,}732} $$
   $$ 400 \times 8{,}66 = 500 + 800 \cdot d $$
   $$ 3.464 = 500 + 800 \cdot d $$
   $$ 800 \cdot d = 3.464 - 500 = 2.964 $$
   $$ d = \frac{2.964}{800} \approx 3{,}705\text{ m} $$

A fração de distância alcançada ao longo da escada de $5{,}0\text{ m}$ é:
$$ \frac{d}{L} = \frac{3{,}705\text{ m}}{5{,}0\text{ m}} \approx 0{,}741 \quad (74{,}1\% \text{ do comprimento}) $$

*Conclusão Prática:* O pintor pode subir até $3{,}705\text{ m}$ ao longo da escada (cerca de $74\%$ da extensão total). Caso ele suba além dessa marca em direção ao topo, o braço de alavanca de seu peso aumentará o torque exigido da parede, elevando a força horizontal normal $N_p$ acima dos $400\text{ N}$ que o piso é capaz de suportar por atrito, provocando o deslizamento repentino da base (HALLIDAY; RESNICK; WALKER, 2016, p. 288).

---

### Exemplo 5: Bloco Prismático Homogêneo: Deslizamento versus Tombamento

**Enunciado:**
Um bloco prismático homogêneo e maciço, de base retangular com largura $b = 0{,}50\text{ m}$, altura total $h = 1{,}20\text{ m}$ e massa $M = 40\text{ kg}$, repousa sobre uma superfície horizontal áspera cujo coeficiente de atrito estático com o bloco é $\mu_e = 0{,}50$. Uma força horizontal externa $\vec{F}$ de módulo gradualmente crescente é aplicada sobre o centro de uma das faces laterais a uma altura $y$ medida a partir do solo. Adote $g = 10\text{ m/s}^2$.

a) Calcule a intensidade da força necessária para iniciar o deslizamento do bloco ($F_{\text{desl}}$).
b) Deduza a expressão analítica da força mínima necessária para provocar o tombamento do bloco em torno da sua aresta dianteira ($F_{\text{tomb}}$) em função da altura de aplicação $y$.
c) Calcule a altura crítica de aplicação $y_{\text{crítico}}$ que demarca a transição exata entre o regime de deslizamento puro e o regime de tombamento.
d) Determine se o bloco irá deslizar primeiro ou tombar primeiro quando a força for aplicada nas alturas $y_1 = 0{,}30\text{ m}$ e $y_2 = 0{,}80\text{ m}$.

#### Resolução Passo a Passo

**Etapa 1: Força Limiar para Iniciar o Deslizamento ($F_{\text{desl}}$)**
Para que o bloco deslize horizontalmente, a força externa $F$ deve superar a força máxima de atrito estático que a superfície de apoio pode fornecer.
Pelo equilíbrio vertical ($\sum F_y = 0$):
$$ N = P = M \cdot g = 40\text{ kg} \times 10\text{ m/s}^2 = 400\text{ N} $$

Pela lei do atrito estático:
$$ F_{\text{desl}} = f_{at,\text{máx}} = \mu_e \cdot N = 0{,}50 \times 400\text{ N} = 200\text{ N} $$
Essa força crítica de escorregamento independe da altura $y$ em que a força é aplicada; ela decorre exclusivamente da massa e do atrito.

**Etapa 2: Força Limiar para Iniciar o Tombamento ($F_{\text{tomb}}$)**
Quando a força horizontal $F$ empurra o bloco para a direita, ela tende a girá-lo em torno da aresta inferior direita de apoio, que atua como pivô de tombamento (ponto $A$).
Na iminência de tombar, a base do bloco começa a se descolar do piso na extremidade traseira, de forma que toda a força normal de contato e o atrito concentram-se pontualmente sobre a aresta dianteira $A$.

Calculando os momentos em relação ao polo $A$:
- As forças de contato normal e atrito passam diretamente por $A$, tendo braços nulos ($b = 0$).
- A força horizontal externa $F$, atuando à altura $y$, tende a girar o bloco no sentido horário em torno de $A$ (torque tombador):
  $$ M_{\text{tomb}, A} = F \cdot y $$
- O peso próprio do bloco atua no seu Centro de Gravidade, que por simetria geométrica está no centro do bloco. A distância horizontal do CG até a aresta de apoio $A$ é a metade da largura da base: $b/2 = 0{,}50\text{ m} / 2 = 0{,}25\text{ m}$. O peso atua para baixo, exercendo um torque no sentido anti-horário que tenta manter o bloco assentado no chão (torque restaurador):
  $$ M_{\text{rest}, A} = P \cdot \left(\frac{b}{2}\right) $$

No limiar de tombamento ($\sum M_A = 0$):
$$ F_{\text{tomb}} \cdot y = P \cdot \left(\frac{b}{2}\right) \implies F_{\text{tomb}}(y) = \frac{P \cdot b}{2 y} $$

Substituindo $P = 400\text{ N}$ e $b = 0{,}50\text{ m}$:
$$ F_{\text{tomb}}(y) = \frac{400 \times 0{,}50}{2 y} = \frac{100}{y} \quad (\text{com } F \text{ em N e } y \text{ em metros}) $$

**Etapa 3: Cálculo da Altura Crítica ($y_{\text{crítico}}$)**
A transição exata entre o regime de deslizamento e o regime de tombamento ocorre quando a força necessária para deslizar é rigorosamente igual à força necessária para tombar:
$$ F_{\text{desl}} = F_{\text{tomb}} $$
$$ \mu_e \cdot P = \frac{P \cdot b}{2 y_{\text{crítico}}} $$
Dividindo ambos os membros pela força peso não nula $P$:
$$ \mu_e = \frac{b}{2 y_{\text{crítico}}} \implies y_{\text{crítico}} = \frac{b}{2 \mu_e} $$

Substituindo os valores numéricos:
$$ y_{\text{crítico}} = \frac{0{,}50\text{ m}}{2 \times 0{,}50} = \frac{0{,}50}{1{,}00} = 0{,}50\text{ m} $$

*Conclusão da análise crítica:* A altura crítica é exatamente $y_{\text{crítico}} = 0{,}50\text{ m}$.
- Se a força for aplicada em qualquer altura abaixo de $0{,}50\text{ m}$ ($y < 0{,}50\text{ m}$), a força de deslizamento será atingida antes da força de tombamento, fazendo o bloco deslizar.
- Se a força for aplicada em qualquer altura acima de $0{,}50\text{ m}$ ($y > 0{,}50\text{ m}$), a força de tombamento será atingida antes da força de atrito estático máximo, fazendo o bloco tombar (TIPLER; MOSCA, 2009, p. 322).

**Etapa 4: Resolução do Item (d) — Comparações Numéricas**
- Para $y_1 = 0{,}30\text{ m}$:
  $$ F_{\text{tomb}} = \frac{100}{0{,}30} \approx 333{,}33\text{ N} $$
  Comparando: $F_{\text{desl}} = 200\text{ N} < F_{\text{tomb}} \approx 333{,}33\text{ N}$.
  Como a intensidade de $200\text{ N}$ é alcançada primeiro à medida que aumentamos a força gradualmente, **o bloco deslizará pelo piso sem tombar**.
- Para $y_2 = 0{,}80\text{ m}$:
  $$ F_{\text{tomb}} = \frac{100}{0{,}80} = 125\text{ N} $$
  Comparando: $F_{\text{tomb}} = 125\text{ N} < F_{\text{desl}} = 200\text{ N}$.
  Como a força de tombamento é atingida com apenas $125\text{ N}$, **o bloco tombará em torno da sua aresta dianteira antes de ocorrer qualquer deslizamento**.

---

## Erros Comuns

| Padrão de Erro | Explicação Conceitual | Raciocínio Corretivo e Prevenção |
| :--- | :--- | :--- |
| **Ignorar a Segunda Condição de Equilíbrio ($\sum M = 0$) e aplicar apenas $\sum \vec{F} = \vec{0}$.** | Supor que a anulação das forças resultantes é suficiente para garantir o repouso absoluto de um corpo com dimensões finitas, esquecendo a possibilidade de rotação. | Um corpo rígido submetido a forças opostas com linhas de ação distintas (um binário de forças) possui força resultante nula, mas acelera angularmente. O equilíbrio de corpo extenso requer obrigatoriamente duas condições cumulativas: equilíbrio de translação ($\sum \vec{F} = \vec{0}$) e equilíbrio de rotação ($\sum M_O = 0$). |
| **Achar que o torque só pode ser calculado em torno de um pivô físico real de giro.** | Supor que o polo de momentos $O$ precisa ser obrigatoriamente uma dobradiça mecânica, um eixo giratório ou o Centro de Massa da peça. | Pelo Teorema da Independência do Polo, quando $\sum \vec{F} = \vec{0}$, o momento resultante é identicamente nulo em relação a qualquer ponto do espaço. Deve-se escolher estrategicamente polos sobre linhas de ação de forças desconhecidas para anular seus braços de alavanca e simplificar as equações. |
| **Confundir o braço de alavanca com o comprimento linear total da barra.** | Multiplicar o módulo da força pela distância direta $d$ entre o polo e o ponto de aplicação, mesmo quando a força é oblíqua. | O braço de alavanca $b$ é a menor distância perpendicular traçada do polo até a linha de ação da força ($b = d \sin\theta$). Multiplicar simplesmente pela distância $d$ superestima grosseiramente o torque quando a força atua inclinada. |
| **Acreditar que o Centro de Massa deve obrigatoriamente estar dentro da matéria sólida do objeto.** | Confundir a posição geométrica média com a existência física de átomos ou matéria tangível naquele ponto específico. | O Centro de Massa é uma coordenada de média ponderada da distribuição espacial de massa. Em corpos côncavos, furados ou em formato de anel (como ferraduras, anéis ou bumerangues), o Centro de Massa localiza-se no espaço geométrico vazio ou no ar. |
| **Inverter ou misturar a convenção de sinais de rotação na equação de momentos.** | Atribuir sinais algébricos arbitrários ou inconsistentes aos torques, somando termos que deveriam subtrair-se. | Fixe rigorosamente uma convenção antes de começar: por exemplo, positivo ($+$) para giros anti-horários e negativo ($-$) para giros horários. Avalie mentalmente cada força isoladamente para determinar o sentido de rotação que ela produziria em torno do polo escolhido. |
| **Assumir que a força de uma articulação/dobradiça tem sempre direção perpendicular ou paralela à barra.** | Presumir antecipadamente a direção da reação exercida por um pino ou dobradiça sem deduzir a resultante das forças do sistema. | Uma articulação cilíndrica sem atrito pode exercer força em qualquer direção no plano para impedir o movimento linear da extremidade. Sempre decomponha a reação da articulação em duas incógnitas ortogonais ($H_A$ e $V_A$) e determine cada uma pelas equações de equilíbrio translacional. |

---

## Conexões Interdisciplinares

### Biomecânica Humana e Ergonomia Médica
O esqueleto humano funciona como um sofisticado sistema mecânico de alavancas ósseas interligadas por articulações sinoviais e tracionadas por músculos esqueléticos. O equilíbrio postural bípede exige a manutenção contínua da projeção vertical do Centro de Gravidade do corpo humano (localizado aproximadamente no nível da segunda vértebra sacral, $S_2$) no interior do polígono de apoio estreito delimitado pelas solas dos pés. 

Na ergonomia laboral, a análise estática da coluna vertebral evidencia os riscos de sobrecarga mecânica. Quando uma pessoa levanta uma caixa pesada do chão curvando o tronco para a frente com os joelhos esticados, a linha de ação do peso do tronco e da carga afasta-se consideravelmente do polo de rotação da articulação lombo-sacra ($L_5-S_1$), gerando um braço de alavanca de aproximadamente $40\text{ cm}$ a $50\text{ cm}$. Para contrapor esse imenso torque horário flexor, os músculos eretores da espinha precisam produzir um torque anti-horário equivalente. Como esses músculos estão inseridos a apenas cerca de $5\text{ cm}$ do centro dos discos intervertebrais, seu braço de alavanca é diminuto. Consequentemente, para equilibrar o momento da carga, a musculatura dorsal desenvolve forças de tração da ordem de milhares de newtons. Essa tração gigantesca transmite uma força de compressão esmagadora sobre o disco intervertebral $L_5-S_1$, acelerando processos degenerativos, pinçamentos neurais e o surgimento de hérnias de disco. A recomendação ergonômica de dobrar os joelhos aproxima a carga do corpo, reduzindo drasticamente o braço de alavanca e protegendo a integridade da coluna.

### Engenharia Civil e Arquitetura de Grandes Vãos
Na concepção de edifícios, pontes e viadutos, o cálculo estático do equilíbrio do corpo extenso dita a distribuição de pilares e fundações. Um exemplo emblemático são os **guindastes de torre** (gruas) utilizados na construção de arranha-céus. A estrutura é composta por uma lança horizontal longa, por onde corre o carrinho que transporta as cargas, e uma contra-lança curta traseira, que sustenta pesados blocos maciços de concreto como contrapesos estáticos. O equilíbrio de momentos é cuidadosamente planejado para que, mesmo ao erguer as cargas mais pesadas na ponta extrema da lança, o Centro de Gravidade conjunto de todo o sistema permaneça rigorosamente contido dentro da seção transversal da torre de aço, evitando torques fletores catastróficos na base.

Em edifícios ultra-altos sujeitos a rajadas extremas de vento lateral ou tremores sísmicos, a estabilidade contra o tombamento é garantida por tecnologias ativas e passivas de controle de inércia. Um exemplo clássico é o arranha-céu Taipei 101, que possui um **amortecedor de massa sintonizada** constituído por uma esfera maciça de aço de $660\text{ toneladas}$ suspensa entre o 87º e o 92º andar. Quando ventos de tufões empurram o topo do prédio para uma direção, a inércia pendular da esfera gera momentos restauradores contrários que reduzem significativamente as amplitudes de oscilação do edifício, preservando o conforto dos ocupantes e a integridade estrutural das fundações.

### Engenharia Automotiva e Arquitetura Naval
A segurança veicular depende diretamente da relação entre a altura do Centro de Gravidade e a largura da bitola entre as rodas. Em curvas rodoviárias acentuadas percorridas em alta velocidade, a inércia centrífuga atua horizontalmente sobre o Centro de Gravidade do veículo, gerando um torque de tombamento em torno da linha dos pneus externos. O torque restaurador que impede o capotamento é produzido pela força peso atuando com braço de alavanca igual à metade da bitola do automóvel. Veículos utilitários esportivos (SUVs) e caminhões de carga possuem centros de gravidade elevados, tornando-os muito mais propensos ao capotamento em manobras evasivas bruscas do que automóveis de passeio comuns. Por essa razão, carros de Fórmula 1 são projetados com perfis extremamente rebaixados e eixos ultralargos, garantindo que o limite de aderência dos pneus (deslizamento lateral) seja alcançado muito antes de qualquer possibilidade geométrica de tombamento.

Na arquitetura naval, a flutuabilidade e a estabilidade estática de navios e submarinos dependem da interação mútua entre o Centro de Gravidade (onde atua o peso descendente) e o **Centro de Carena** (o centro geométrico do volume de água deslocado pelo casco, onde atua a força de empuxo ascendente). Quando uma embarcação aderna (inclina-se lateralmente devido a ondas ou vento), a forma da porção submersa se altera, deslocando o Centro de Carena. A linha vertical ascendente traçada a partir da nova posição do Centro de Carena cruza o plano mediano do navio em um ponto denominado **metacentro**. Enquanto o metacentro estiver situado geometricamente acima do Centro de Gravidade do navio, o par formado pelo empuxo e pelo peso gera um binário restaurador que faz a embarcação desadernar e retornar à posição ereta. Se o Centro de Gravidade for elevado excessivamente por excesso de carga nos conveses superiores, o metacentro pode cair abaixo do CG, transformando o torque em uma força tombadora que provoca o emborcamento e o naufrágio do navio.

---

## Resumo para Revisão

- **Diferença Fundamental:** Pontos materiais possuem apenas graus de liberdade translacionais ($\sum \vec{F} = \vec{0}$ garante o repouso). Corpos extensos rígidos possuem dimensões finitas e podem sofrer rotação acelerada mesmo quando a força resultante translacional for nula.
- **Primeira Condição de Equilíbrio (Translacional):** A resultante das forças externas deve ser nula ($\sum \vec{F} = \vec{0}$), assegurando que o centro de massa não tenha aceleração linear ($\vec{a}_{CM} = \vec{0}$). No plano cartesiano: $\sum F_x = 0$ e $\sum F_y = 0$.
- **Segunda Condição de Equilíbrio (Rotacional):** O torque resultante de todas as forças externas em relação a qualquer polo arbitrário $O$ deve ser nulo ($\sum M_O = 0$), assegurando que o corpo não tenha aceleração angular ($\vec{\alpha} = \vec{0}$).
- **Braço de Alavanca ($b$):** Menor distância perpendicular traçada do polo de referência até a linha de ação da força ($b = d \sin\theta$). O momento escalar é $M = \pm F \cdot b$.
- **Teorema da Independência do Polo:** Estando o corpo em equilíbrio translacional ($\sum \vec{F} = \vec{0}$), a soma dos momentos em relação a qualquer polo $O'$ é idêntica à soma dos momentos em relação ao polo $O$. Polos estratégicos devem ser escolhidos sobre linhas de ação de forças desconhecidas.
- **Centro de Massa (CM) vs Centro de Gravidade (CG):** O CM é a posição média ponderada da massa de um sistema ($x_{CM} = \frac{\sum m_i x_i}{\sum m_i}$). O CG é o ponto de aplicação da força peso resultante. Em campos gravitacionais uniformes, o CG e o CM coincidem rigorosamente. O CM pode localizar-se no espaço vazio fora da matéria do corpo.
- **Tipos de Equilíbrio:** Estável (perturbações criam torques restauradores, CG na posição de menor cota local), Instável (perturbações criam torques amplificadores, CG na posição de maior cota local) e Indiferente (perturbações não alteram a cota do CG nem geram torques).
- **Critério de Não Tombamento:** Um corpo rígido apoiado permanece em equilíbrio sem tombar enquanto a linha de ação vertical descendente do peso interceptar a área interior do polígono de apoio (base de sustentação).
- [Próximo Objeto de Conhecimento: Alavancas e Máquinas Simples na Estática](fis1-c19-obj3-maquinas-simples.md)

---

## Referências

- BRASIL. Ministério da Educação. Base Nacional Comum Curricular: Educação é a Base. Brasília: MEC/Secretaria de Educação Básica, 2018.
- HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. Fundamentos de Física: Mecânica. 10. ed. Rio de Janeiro: LTC, 2016. v. 1.
- NUSSENZVEIG, H. Moysés. Curso de Física Básica: Mecânica. 5. ed. São Paulo: Blucher, 2013. v. 1.
- RAMALHO, Francisco Júnior; FERRARO, Nicolau Gilberto; TOLEDO, Paulo Antônio de. Os Fundamentos da Física: Mecânica. 11. ed. São Paulo: Moderna, 2014. v. 1.
- SEARS, Francis W.; ZEMANSKY, Mark W.; YOUNG, Hugh D.; FREEDMAN, Roger A. Física I: Mecânica. 14. ed. São Paulo: Pearson Education do Brasil, 2016. v. 1.
- TIPLER, Paul A.; MOSCA, Gene. Física para Cientistas e Engenheiros: Mecânica, Oscilações e Ondas, Termodinâmica. 6. ed. Rio de Janeiro: LTC, 2009. v. 1.

---

> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`fis1-c19-obj2-equilibrio-corpo-extenso-exercicios.md`) utilizando a skill **Exercise Creator**.

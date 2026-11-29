---
série: "3ª Série - Ensino Médio"
disciplina: "Física"
unidade_temática: "Eletromagnetismo"
objeto_de_conhecimento: "Vetor Campo Elétrico de Cargas Puntiformes Discretas"
habilidades: "EM13CNT101, EM13CNT103, EM13CNT106"
pré-requisitos: "Lei de Coulomb, Álgebra e Trigonometria Vetorial, Geometria Analítica Básica"
nível_dificuldade: "Intermediário"
tempo_estimado_de_leitura: "25 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Vetor Campo Elétrico", "Carga Fonte e Carga de Prova", "Lei de Coulomb", "Princípio da Superposição", "Dipolo Elétrico"]
fonte_bibliografica: "BNCC (MEC, 2018); Alvarenga e Máximo (2018); Halliday, Resnick e Walker (2016); Tipler e Mosca (2009); Nussenzveig (2014); Sears e Zemansky (2016)"
---

# Vetor Campo Elétrico de Cargas Puntiformes Discretas

## Conceitos

### 1.1 A Transição Conceitual: Da Ação à Distância à Realidade Física do Campo

A formulação pioneira da Eletrostática no século XVIII, capitaneada pelos trabalhos quantitativos de Charles Augustin de Coulomb, descreveu a atração e a repulsão entre corpos eletrizados tomando por base o modelo newtoniano da gravitação universal. Nesse esquema analítico clássico, admitia-se que duas cargas elétricas pontuais exerciam forças mútuas instantâneas através do espaço vazio, sem que houvesse qualquer suporte material interveniente ou retardo temporal na transmissão da perturbação. Essa perspectiva fenomenológica ficou consagrada na história da mecânica como ação à distância (Alvarenga; Máximo, 2018, p. 278).

Entretanto, a hipótese da ação instantânea levantava impasses epistemológicos profundos: como um corpo situado em determinado ponto poderia "saber" da existência de outro corpo distante e responder a ele de maneira imediata? A ruptura definitiva com essa concepção mecanicista ocorreu no século XIX, graças aos experimentos intuitivos e às formulações conceituais introduzidas pelo físico e químico britânico Michael Faraday. Faraday propôs que uma carga elétrica modifica permanentemente as propriedades físicas do espaço que a circunda, estabelecendo um estado de tensão e modificação geométrica contínua. A essa perturbação espacial mensurável atribuiu-se o nome de campo elétrico (Nussenzveig, 2014, p. 22).

Sob o paradigma contemporâneo do Eletromagnetismo, o campo elétrico não é um mero artifício matemático conveniente para simplificar o cálculo das forças eletrostáticas; ele é uma entidade física real, dotada de energia própria, momento linear e capacidade de se propagar no vácuo com velocidade finita igual à velocidade da luz ($c \approx 3 \times 10^8\text{ m/s}$). Assim, a interação entre duas cargas discretas $Q_1$ e $Q_2$ deixa de ser compreendida como um efeito direto e instantâneo de uma sobre a outra: em vez disso, a carga fonte $Q_1$ modifica as propriedades do meio ao seu redor gerando um campo elétrico $\vec{E}_1$; subsequentemente, a carga $Q_2$ interage localmente com o campo $\vec{E}_1$ existente exatamente no ponto geométrico em que se encontra, experimentando uma força mecânica (Halliday; Resnick; Walker, 2016, p. 34).

### 1.2 Definição Operacional do Vetor Campo Elétrico

Para caracterizar quantitativamente o campo elétrico em qualquer ponto do espaço circundante a uma distribuição de cargas elétricas, adota-se um procedimento operacional de sondagem. Considere uma região do vácuo contendo uma ou mais cargas elétricas fixas, as quais denominamos cargas fontes. Para investigar a presença do campo elétrico em um ponto genérico $P$, posiciona-se em $P$ uma carga de teste (frequentemente designada como carga de prova), indicada pela grandeza escalar $q_0$.

A carga de prova $q_0$ deve ser pontual (dimensões desprezíveis frente às distâncias envolvidas) e possuir um valor absoluto suficientemente reduzido para que o campo elétrico por ela originado não altere nem perturbe a distribuição espacial das cargas fontes que estão sendo mapeadas. Ao ser inserida no ponto $P$, a carga de prova fica submetida a uma força eletrostática resultante $\vec{F}_e$ decorrente da interação com as cargas fontes (Sears et al., 2016, p. 730).

Define-se operacionalmente o vetor campo elétrico $\vec{E}$ no ponto $P$ como a razão entre a força eletrostática $\vec{F}_e$ que atua sobre a carga de prova e o valor escalar da própria carga de prova $q_0$:

$$\vec{E} = \frac{\vec{F}_e}{q_0}$$

Dessa relação fundamental, depreendem-se imediatamente consequências teóricas e práticas indispensáveis:

1. **Grandeza Vetorial:** O campo elétrico é intrinsecamente um campo vetorial, associando a cada ponto tridimensional do espaço um vetor perfeitamente definido por seu módulo (intensidade), sua direção e seu sentido.
2. **Unidade de Medida no Sistema Internacional (SI):** Como a força $\vec{F}_e$ é expressa em Newtons ($\text{N}$) e a carga elétrica $q_0$ em Coulombs ($\text{C}$), a unidade fundamental do campo elétrico no SI é o Newton por Coulomb ($\text{N/C}$). Posteriormente, na análise dos potenciais eletrostáticos, demonstra-se a perfeita equivalência dimensional entre o Newton por Coulomb e o Volt por metro ($1\text{ N/C} = 1\text{ V/m}$).
3. **Independência da Carga de Prova:** Muito embora o vetor $\vec{E}$ seja medido experimentalmente por meio de $q_0$, o valor do campo elétrico no ponto $P$ independe completamente da magnitude e do sinal de $q_0$. Se dobrarmos o valor de $q_0$, a força $\vec{F}_e$ duplicará proporcionalmente segundo a Lei de Coulomb, mantendo rigorosamente invariável o quociente $\frac{\vec{F}_e}{q_0}$. Portanto, o vetor $\vec{E}$ é uma propriedade exclusiva das cargas fontes e da posição geométrica do ponto $P$ (Tipler; Mosca, 2009, p. 701).

Ao isolar a força eletrostática na equação de definição operacional, obtém-se a relação direta entre campo e dinâmica mecânica:

$$\vec{F}_e = q_0 \cdot \vec{E}$$

A análise escalar e vetorial dessa igualdade governa o comportamento cinemático de qualquer partícula eletrizada imersa em uma região de campo elétrico pré-existente:
- **Carga de prova positiva ($q_0 > 0$):** O produto de um escalar positivo pelo vetor $\vec{E}$ resulta em um vetor $\vec{F}_e$ de mesmo sentido. Logo, quando a carga de prova é positiva, a força elétrica $\vec{F}_e$ possui rigorosamente a mesma direção e o mesmo sentido do vetor campo elétrico $\vec{E}$.
- **Carga de prova negativa ($q_0 < 0$):** O produto de um escalar negativo pelo vetor $\vec{E}$ inverte o sentido do vetor resultante. Portanto, quando a carga de prova é negativa, a força elétrica $\vec{F}_e$ possui a mesma direção, mas sentido contrário ao do vetor campo elétrico $\vec{E}$ presente naquele ponto (Alvarenga; Máximo, 2018, p. 280).

### 1.3 Vetor Campo Elétrico Produzido por uma Carga Puntiforme Isolada

Considere agora o caso elementar de uma única carga elétrica pontual $Q$ fixa no vácuo, atuando como carga fonte isolada. Desejamos determinar a expressão analítica do vetor campo elétrico $\vec{E}$ por ela estabelecido em um ponto $P$ localizado a uma distância linear $d$ de sua posição.

Para deduzir essa expressão a partir das leis básicas do Eletromagnetismo, colocamos no ponto $P$ uma carga de teste pontual positiva $q_0 > 0$. De acordo com a Lei de Coulomb formulada no vácuo, o módulo da força de interação eletrostática entre as cargas $Q$ e $q_0$ é dado por:

$$F_e = k_0 \cdot \frac{|Q| \cdot q_0}{d^2}$$

Em que $k_0$ representa a constante eletrostática do meio. No vácuo, essa constante é definida pela permissividade elétrica do vácuo $\varepsilon_0$ por meio da relação:

$$k_0 = \frac{1}{4\pi\varepsilon_0} \approx 8{,}99 \times 10^9\text{ N}\cdot\text{m}^2/\text{C}^2$$

Sendo a permissividade do vácuo equivalente a $\varepsilon_0 \approx 8{,}854 \times 10^{-12}\text{ C}^2/(\text{N}\cdot\text{m}^2)$. Aplicando a definição operacional do campo elétrico para o módulo de $\vec{E}$, temos:

$$E = \frac{F_e}{q_0} = \frac{k_0 \cdot \frac{|Q| \cdot q_0}{d^2}}{q_0} = k_0 \cdot \frac{|Q|}{d^2}$$

Essa dedução revela que o módulo do vetor campo elétrico produzido por uma carga puntiforme isolada é diretamente proporcional à magnitude da carga fonte $|Q|$ e inversamente proporcional ao quadrado da distância $d$ entre a carga e o ponto de observação (Sears et al., 2016, p. 732).

Para a caracterização vetorial completa, estabelece-se um vetor unitário radial $\hat{r}$ (versor radial), cuja origem coincide com a posição da carga fonte $Q$ e cujo sentido aponta para fora, direcionando-se ao ponto $P$. A direção do vetor campo elétrico é sempre radial, ou seja, coincide com a reta imaginária suporte que conecta o centro da carga fonte $Q$ ao ponto $P$. O sentido de $\vec{E}$, por sua vez, depende exclusivamente do sinal algébrico da carga geradora $Q$:
- **Carga Fonte Positiva ($Q > 0$):** O campo elétrico aponta radialmente para fora, afastando-se da carga. Denomina-se esse arranjo como campo de afastamento ou campo divergente.
- **Carga Fonte Negativa ($Q < 0$):** O campo elétrico aponta radialmente para dentro, aproximando-se da carga. Denomina-se esse arranjo como campo de aproximação ou campo convergente.

Expressando formalmente o campo na notação vetorial com versor unitário:

$$\vec{E} = k_0 \cdot \frac{Q}{d^2}\,\hat{r}$$

Note que, ao utilizarmos a carga $Q$ com seu respectivo sinal algébrico junto ao versor unitário de afastamento $\hat{r}$, a orientação física fica automaticamente satisfeita: se $Q > 0$, o vetor resultante aponta no sentido de $\hat{r}$ (para fora); se $Q < 0$, o sinal negativo inverte o sentido em relação a $\hat{r}$, fazendo com que $\vec{E}$ aponte para a carga (para dentro).

Em termos gráficos, a dependência funcional $E(d) \propto \frac{1}{d^2}$ descreve uma curva assintótica. Quando a distância $d$ tende a zero ($d \to 0$), a intensidade teórica do campo tende ao infinito ($E \to \infty$), evidenciando os limites de validade do modelo puramente pontual macroscópico. Por outro lado, à medida que a distância cresce indefinidamente ($d \to \infty$), o campo decai rapidamente em direção a zero, tornando a influência da carga imperceptível a distâncias suficientemente grandes (Halliday; Resnick; Walker, 2016, p. 36).

### 1.4 O Princípio da Superposição Linear para Cargas Puntiformes Discretas

No mundo físico real, os campos elétricos raramente são gerados por apenas uma carga isolada. Em geral, depara-se com distribuições formadas por múltiplos corpos eletrizados ou conjuntos discretos de partículas carregadas. Para determinar o campo elétrico conjunto originado por uma coleção finita de $N$ cargas puntiformes discretas $Q_1, Q_2, \dots, Q_N$ em um determinado ponto $P$, recorre-se ao Princípio da Superposição Linear (Nussenzveig, 2014, p. 25).

O Princípio da Superposição estabelece que o campo elétrico resultante $\vec{E}_R$ em qualquer ponto do espaço é igual à soma vetorial dos campos elétricos individuais produzidos por cada uma das cargas componentes da distribuição, calculados como se as outras cargas não estivessem presentes:

$$\vec{E}_R = \vec{E}_1 + \vec{E}_2 + \vec{E}_3 + \dots + \vec{E}_N = \sum_{i=1}^{N} \vec{E}_i$$

Onde cada vetor individual $\vec{E}_i$ é avaliado isoladamente pela expressão do campo de carga puntiforme:

$$\vec{E}_i = k_0 \cdot \frac{Q_i}{d_i^2}\,\hat{r}_i$$

Sendo $d_i$ a distância euclidiana da carga $Q_i$ até o ponto $P$, e $\hat{r}_i$ o versor unitário que parte da carga $Q_i$ em direção a $P$.

A validade irrestrita da superposição em regime eletrostático decorre da propriedade fundamental de linearidade das equações eletromagnéticas de Maxwell no vácuo. Do ponto de vista conceitual, isso significa que a presença de uma carga elétrica adjacente não altera, não atenua e não desvia o campo intrínseco gerado por outra carga; o efeito global percebido em qualquer ponto é a composição vetorial simultânea de todas as contribuições individuais (Tipler; Mosca, 2009, p. 703).

Para operar matematicamente essa soma vetorial no plano bidimensional cartesiano ($xy$) sem recorrer ao cálculo diferencial, projeta-se cada vetor campo em seus componentes ortogonais:

$$E_{Rx} = \sum_{i=1}^{N} E_{ix} = E_{1x} + E_{2x} + \dots + E_{Nx}$$

$$E_{Ry} = \sum_{i=1}^{N} E_{iy} = E_{1y} + E_{2y} + \dots + E_{Ny}$$

Em que as componentes de cada vetor $\vec{E}_i$ são obtidas pelas relações trigonométricas elementares:

$$E_{ix} = E_i \cdot \cos(\theta_i) \quad \text{e} \quad E_{iy} = E_i \cdot \operatorname{sen}(\theta_i)$$

Sendo $\theta_i$ o ângulo que o vetor $\vec{E}_i$ forma com o semieixo positivo das abscissas. Conhecidas as componentes resultantes ortogonais $E_{Rx}$ e $E_{Ry}$, o módulo do campo resultante é extraído pelo Teorema de Pitágoras:

$$E_R = \sqrt{E_{Rx}^2 + E_{Ry}^2}$$

E a direção do vetor resultante é obtida pelo ângulo diretor $\theta_R$:

$$\theta_R = \arctan\left(\frac{E_{Ry}}{E_{Rx}}\right)$$

Essa metodologia vetorial rigorosa permite resolver com absoluta exatidão o campo eletrostático resultante em qualquer configuração geométrica discreta, como vértices de polígonos regulares, alinhamentos lineares ou arranjos espaciais simétricos.

### 1.5 O Modelo do Dipolo Elétrico Discreto e Simetrias de Campo

Uma das configurações discretas mais relevantes em toda a Física e Química é o dipolo elétrico. Um dipolo elétrico elementar é constituído por um par de cargas elétricas puntiformes com magnitudes idênticas $Q$, porém de sinais opostos ($+Q$ e $-Q$), separadas por uma distância geométrica fixa que convencionamos denotar por $2a$ (ou $d$).

O estudo do campo gerado por um dipolo fornece subsídios fundamentais para compreender a polarização de materiais dielétricos, a geometria molecular de substâncias polares como a água e as interações intermoleculares biológicas. O campo resultante de um dipolo apresenta duas regiões clássicas de alta simetria: o eixo axial (linha longitudinal que passa pelas duas cargas) e o eixo equatorial (mediatriz perpendicular ao segmento que conecta as cargas).

#### Análise no Eixo Equatorial (Plano Mediatriz)
Considere um sistema de coordenadas no qual a carga positiva $+Q$ está localizada em $(x = +a, y = 0)$ e a carga negativa $-Q$ está posicionada em $(x = -a, y = 0)$. O ponto médio entre as cargas localiza-se na origem $(0, 0)$. Tomemos um ponto de teste $P$ situado sobre o eixo vertical $y$, a uma distância arbitrária $y$ do ponto médio, ou seja, com coordenadas $(0, y)$.

1. A distância euclidiana de $+Q$ até o ponto $P$ vale $r = \sqrt{y^2 + a^2}$.
2. A distância euclidiana de $-Q$ até o ponto $P$ é idêntica: $r = \sqrt{y^2 + a^2}$.
3. O módulo do campo elétrico gerado pela carga positiva vale:
   $$E_+ = k_0 \cdot \frac{Q}{y^2 + a^2}$$
   O vetor $\vec{E}_+$ possui sentido de afastamento em relação a $+Q$.
4. O módulo do campo elétrico gerado pela carga negativa vale:
   $$E_- = k_0 \cdot \frac{Q}{y^2 + a^2}$$
   O vetor $\vec{E}_-$ possui sentido de aproximação em relação a $-Q$.

Como as duas distâncias são iguais, os módulos dos campos parciais são idênticos: $E_+ = E_-$. Decompondo esses vetores ao longo das direções horizontal ($x$) e vertical ($y$), define-se o ângulo $\alpha$ entre a reta suporte de conexão e o eixo equatorial vertical. Pela geometria do triângulo retângulo formado pelas cargas e o ponto $P$:

$$\operatorname{sen}(\alpha) = \frac{a}{\sqrt{y^2 + a^2}} \quad \text{e} \quad \cos(\alpha) = \frac{y}{\sqrt{y^2 + a^2}}$$

Ao observar a orientação espacial dos vetores:
- O vetor $\vec{E}_+$ aponta para cima e para a esquerda em relação ao ponto $P$ (afastando-se de $+Q$), possuindo componente horizontal negativa e componente vertical positiva:
  $$E_{+x} = -E_+ \cdot \operatorname{sen}(\alpha), \quad E_{+y} = +E_+ \cdot \cos(\alpha)$$
- O vetor $\vec{E}_-$ aponta para baixo e para a esquerda em relação ao ponto $P$ (aproximando-se de $-Q$), possuindo componente horizontal negativa e componente vertical negativa:
  $$E_{-x} = -E_- \cdot \operatorname{sen}(\alpha), \quad E_{-y} = -E_- \cdot \cos(\alpha)$$

Aplicando a superposição linear para as duas direções ortogonais:
- Na direção vertical ($y$):
  $$E_{Ry} = E_{+y} + E_{-y} = E_+ \cdot \cos(\alpha) - E_- \cdot \cos(\alpha) = 0$$
  As componentes verticais anulam-se rigorosamente devido à simetria do sistema.
- Na direção horizontal ($x$):
  $$E_{Rx} = E_{+x} + E_{-x} = -E_+ \cdot \operatorname{sen}(\alpha) - E_- \cdot \operatorname{sen}(\alpha) = -2 \cdot E_+ \cdot \operatorname{sen}(\alpha)$$

Substituindo as expressões dos módulos e das relações geométricas:

$$E_{Rx} = -2 \cdot \left( k_0 \cdot \frac{Q}{y^2 + a^2} \right) \cdot \left( \frac{a}{\sqrt{y^2 + a^2}} \right) = -k_0 \cdot \frac{2 a Q}{(y^2 + a^2)^{3/2}}$$

O produto do módulo da carga $Q$ pela separação entre as cargas $2a$ constitui uma grandeza física fundamental denominada momento de dipolo elétrico, simbolizada por $p = 2aQ$ (com unidade $\text{C}\cdot\text{m}$ no SI). Assim, o módulo do campo resultante no eixo equatorial é expresso algebricamente por:

$$E_R = k_0 \cdot \frac{p}{(y^2 + a^2)^{3/2}}$$

Quando examinamos pontos situados a distâncias muito maiores do que o espaçamento interno do dipolo ($y \gg a$), podemos desprezar o termo $a^2$ no denominador frente a $y^2$. Com essa simplificação algébrica de aproximação distante, obtemos:

$$E_R \approx k_0 \cdot \frac{p}{y^3}$$

Esse resultado formal é notável: enquanto o campo elétrico de uma carga puntiforme isolada decai com o quadrado da distância ($1/d^2$), o campo de um dipolo elétrico decai mais velozmente, com o cubo da distância ($1/y^3$). A explicação física reside no fato de que, vistas de posições remotas, as duas cargas opostas parecem quase coincidentes no espaço, fazendo com que seus efeitos individuais de afastamento e aproximação se cancelem quase que integralmente (Halliday; Resnick; Walker, 2016, p. 38).

### 1.6 Linhas de Força: Representação Geométrica do Campo Elétrico

Para tornar visível a distribuição tridimensional contínua do vetor campo elétrico, Michael Faraday desenvolveu o conceito qualitativo e geométrico de linhas de força (frequentemente denominadas linhas de campo elétrico). As linhas de força constituem uma representação gráfica contínua do campo vetorial no espaço (Alvarenga; Máximo, 2018, p. 284).

As propriedades fundamentais que regem as linhas de força são as seguintes:
1. **Tangência Vetorial:** Em cada ponto geométrico do espaço por onde passa uma linha de força, o vetor campo elétrico $\vec{E}$ é rigorosamente tangente à linha, apontando no mesmo sentido indicado pela seta de orientação.
2. **Origem e Término:** As linhas de força sempre se originam (nascem) em regiões com excesso de cargas elétricas positivas e convergem (morrem) em regiões com cargas elétricas negativas. No caso de uma carga pontual isolada, as linhas estendem-se de ou para o infinito.
3. **Densidade Espacial e Intensidade:** A densidade superficial de linhas de força (número de linhas que atravessam perpendicularmente uma unidade de área) é diretamente proporcional ao módulo da intensidade do vetor campo elétrico naquela região. Quanto mais densas e próximas estiverem as linhas entre si, mais intenso é o campo elétrico; inversamente, regiões onde as linhas se distanciam exibem campos elétricos fracos.
4. **Impossibilidade de Cruzamento:** Duas linhas de força nunca se cruzam em ponto algum do espaço. Se existisse um cruzamento de linhas em determinado ponto $P$, haveria duas direções tangentes distintas no mesmo local, o que implicaria a existência simultânea de dois vetores campo elétrico resultantes diferentes em um único ponto, violando o princípio fundamental da unicidade vetorial estabelecido pela superposição linear (Sears et al., 2016, p. 735).

---

## Exemplos (Na Prática)

A consolidação do domínio conceitual do vetor campo elétrico de cargas discretas exige a execução de procedimentos analíticos dedutivos minuciosos. A seguir, apresentam-se situações-problema estruturadas com resolução analítica completa passo a passo.

### Exemplo 1: Determinação Operacional de Força e Orientação Dinâmica de Cargas de Prova
**Enunciado Teórico:**
Em uma região de vácuo, uma distribuição fixa de cargas estabelece em determinado ponto geométrico $A$ um vetor campo elétrico horizontal, direcionado para o sentido positivo do eixo $x$, de intensidade constante $E = 4{,}0 \times 10^4\text{ N/C}$. Uma partícula alfa (núcleo de hélio, contendo carga $q_1 = +2e = +3{,}2 \times 10^{-19}\text{ C}$) é posicionada momentaneamente em repouso no ponto $A$. Em seguida, essa partícula é substituída por um elétron (carga $q_2 = -e = -1{,}6 \times 10^{-19}\text{ C}$). Determine, com rigor analítico, o vetor força eletrostática atuante sobre cada uma das partículas, justificando magnitude, direção e sentido.

**Resolução Detalhada:**
- **Passo 1: Caracterização do vetor campo elétrico ambiente.**
  O vetor campo elétrico dado no enunciado pode ser expresso em notação vetorial utilizando o versor unitário horizontal $\hat{i}$:
  $$\vec{E} = 4{,}0 \times 10^4\,\hat{i}\text{ N/C}$$

- **Passo 2: Cálculo da força eletrostática sobre a partícula alfa ($q_1 > 0$).**
  Utiliza-se a relação fundamental da dinâmica eletrostática $\vec{F}_{e1} = q_1 \cdot \vec{E}$:
  $$\vec{F}_{e1} = (+3{,}2 \times 10^{-19}\text{ C}) \cdot (4{,}0 \times 10^4\,\hat{i}\text{ N/C})$$
  $$\vec{F}_{e1} = 1{,}28 \times 10^{-14}\,\hat{i}\text{ N}$$
  - **Módulo:** $F_{e1} = 1{,}28 \times 10^{-14}\text{ N}$.
  - **Direção:** Horizontal (eixo $x$).
  - **Sentido:** Para a direita (sentido positivo do eixo $x$, idêntico ao sentido de $\vec{E}$ por ser uma carga positiva).

- **Passo 3: Cálculo da força eletrostática sobre o elétron ($q_2 < 0$).**
  Aplicando a mesma relação operacional para a carga negativa:
  $$\vec{F}_{e2} = q_2 \cdot \vec{E} = (-1{,}6 \times 10^{-19}\text{ C}) \cdot (4{,}0 \times 10^4\,\hat{i}\text{ N/C})$$
  $$\vec{F}_{e2} = -6{,}4 \times 10^{-15}\,\hat{i}\text{ N}$$
  - **Módulo:** $F_{e2} = 6{,}4 \times 10^{-15}\text{ N}$.
  - **Direção:** Horizontal (eixo $x$).
  - **Sentido:** Para a esquerda (sentido negativo do eixo $x$, rigorosamente oposto ao sentido do campo elétrico $\vec{E}$).

- **Passo 4: Conclusão teórica.**
  O exemplo comprova a invariância do campo $\vec{E}$ como entidade pré-existente e demonstra que a força experimentada por portadores de carga oposta terá sempre sentidos antagônicos no mesmo ponto espacial.

---

### Exemplo 2: Determinação Analítica de Pontos de Campo Eletrostático Nulo em Sistemas Unidimensionais
**Enunciado Teórico:**
Duas cargas elétricas puntiformes discretas encontram-se fixas sobre o eixo retilíneo $x$: uma carga positiva $Q_1 = +9{,}0\ \mu\text{C} = +9{,}0 \times 10^{-6}\text{ C}$ localizada na origem das coordenadas ($x_1 = 0$) e uma carga positiva $Q_2 = +4{,}0\ \mu\text{C} = +4{,}0 \times 10^{-6}\text{ C}$ posicionada em $x_2 = 1{,}0\text{ m}$. Determine a posição exata da coordenada $x$ na qual o vetor campo elétrico resultante do sistema é estritamente nulo ($\vec{E}_R = \vec{0}$). Em seguida, analise o que ocorreria se a carga $Q_2$ fosse substituída por uma carga negativa de mesmo módulo ($Q_2 = -4{,}0\ \mu\text{C}$).

**Resolução Detalhada:**
- **Passo 1: Análise vetorial das regiões para duas cargas de mesmo sinal positivo.**
  O eixo linear fica subdividido em três regiões geométricas:
  - Região I ($x < 0$): O campo $\vec{E}_1$ aponta para a esquerda (afastamento de $Q_1$) e o campo $\vec{E}_2$ aponta para a esquerda (afastamento de $Q_2$). Como ambos possuem mesmo sentido, a soma nunca pode ser nula ($\vec{E}_R \neq \vec{0}$).
  - Região III ($x > 1{,}0\text{ m}$): Ambos os campos $\vec{E}_1$ e $\vec{E}_2$ apontam para a direita (afastamento de suas respectivas fontes). A soma também não pode se anular ($\vec{E}_R \neq \vec{0}$).
  - Região II ($0 < x < 1{,}0\text{ m}$): O campo $\vec{E}_1$ aponta para a direita (afastando-se de $Q_1$) e o campo $\vec{E}_2$ aponta para a esquerda (afastando-se de $Q_2$). Como possuem sentidos opostos, a anulação vetorial é geometricamente possível se, e somente se, seus módulos forem iguais.

- **Passo 2: Igualdade de módulos na Região II.**
  Seja $x$ a posição do ponto de equilíbrio, de modo que a distância até $Q_1$ seja $d_1 = x$ e a distância até $Q_2$ seja $d_2 = 1{,}0 - x$:
  $$E_1 = E_2 \implies k_0 \cdot \frac{Q_1}{x^2} = k_0 \cdot \frac{Q_2}{(1{,}0 - x)^2}$$

- **Passo 3: Resolução algébrica simplificada.**
  Cancelando a constante eletrostática $k_0$ em ambos os membros e substituindo os valores escalares:
  $$\frac{9{,}0 \times 10^{-6}}{x^2} = \frac{4{,}0 \times 10^{-6}}{(1{,}0 - x)^2}$$
  $$\frac{9}{x^2} = \frac{4}{(1{,}0 - x)^2}$$
  Extraindo a raiz quadrada em ambos os lados da equação (considerando que $0 < x < 1{,}0$, logo $x > 0$ e $1{,}0 - x > 0$):
  $$\frac{3}{x} = \frac{2}{1{,}0 - x}$$
  $$3 \cdot (1{,}0 - x) = 2x \implies 3{,}0 - 3x = 2x \implies 5x = 3{,}0 \implies x = 0{,}60\text{ m}$$
  Portanto, o campo elétrico resultante anula-se na posição $x = 0{,}60\text{ m}$ (a $60\text{ cm}$ da carga $Q_1$).

- **Passo 4: Análise para cargas de sinais contrários ($Q_1 = +9{,}0\ \mu\text{C}$ e $Q_2 = -4{,}0\ \mu\text{C}$).**
  Para sinais contrários:
  - Entre as cargas ($0 < x < 1{,}0\text{ m}$), $\vec{E}_1$ aponta para a direita (afastamento de $+Q_1$) e $\vec{E}_2$ também aponta para a direita (aproximação de $-Q_2$). Logo, nunca se anulam no segmento interno.
  - Para $x < 0$: o ponto estaria mais próximo da carga de maior módulo ($Q_1$), tornando impossível a igualdade de módulos, pois $E_1 > E_2$ em qualquer ponto dessa região.
  - Para $x > 1{,}0\text{ m}$: o ponto situa-se mais próximo da carga de menor módulo ($Q_2$), permitindo que a menor carga compense sua magnitude inferior através de uma distância menor.
  Fazendo $d_1 = x$ e $d_2 = x - 1{,}0$:
  $$\frac{9}{x^2} = \frac{4}{(x - 1{,}0)^2} \implies \frac{3}{x} = \frac{2}{x - 1{,}0}$$
  $$3 \cdot (x - 1{,}0) = 2x \implies 3x - 3{,}0 = 2x \implies x = 3{,}0\text{ m}$$
  Assim, o campo nulo ocorre em $x = 3{,}0\text{ m}$, à direita de $Q_2$.

---

### Exemplo 3: Campo Resultante em Arranjo Triangular Bidimensional
**Enunciado Teórico:**
Três cargas elétricas puntiformes estão dispostas nos vértices de um triângulo retângulo no plano $xy$. A carga $Q_A = +3{,}0\ \mu\text{C}$ situa-se na origem $(0, 0)$. A carga $Q_B = -4{,}0\ \mu\text{C}$ situa-se no eixo das ordenadas no ponto $(0, 3{,}0\text{ m})$. Deseja-se calcular com absoluta precisão o vetor campo elétrico resultante $\vec{E}_R$ gerado exclusivamente por essas duas cargas no vértice livre $P$ localizado sobre o eixo das abscissas no ponto $(4{,}0\text{ m}, 0)$. Adote a constante eletrostática no vácuo como $k_0 = 9{,}0 \times 10^9\text{ N}\cdot\text{m}^2/\text{C}^2$.

**Resolução Detalhada:**
- **Passo 1: Determinação geométrica das distâncias euclidianas.**
  - Distância de $Q_A(0, 0)$ ao ponto $P(4{,}0, 0)$:
    $$d_A = 4{,}0\text{ m}$$
  - Distância de $Q_B(0, 3{,}0)$ ao ponto $P(4{,}0, 0)$ (hipotenusa do triângulo retângulo $3-4-5$):
    $$d_B = \sqrt{(4{,}0 - 0)^2 + (0 - 3{,}0)^2} = \sqrt{16{,}0 + 9{,}0} = \sqrt{25{,}0} = 5{,}0\text{ m}$$

- **Passo 2: Módulo e orientação do vetor campo produzido por $Q_A$.**
  Como $Q_A > 0$, o vetor $\vec{E}_A$ é radial de afastamento em relação à origem:
  $$E_A = k_0 \cdot \frac{|Q_A|}{d_A^2} = (9{,}0 \times 10^9) \cdot \frac{3{,}0 \times 10^{-6}}{(4{,}0)^2} = \frac{27{,}0 \times 10^3}{16} = 1687{,}5\text{ N/C}$$
  O vetor $\vec{E}_A$ aponta ao longo do semieixo positivo $x$:
  $$\vec{E}_A = 1687{,}5\,\hat{i}\text{ N/C}$$
  Logo: $E_{Ax} = 1687{,}5\text{ N/C}$ e $E_{Ay} = 0\text{ N/C}$.

- **Passo 3: Módulo e orientação do vetor campo produzido por $Q_B$.**
  Como $Q_B < 0$, o vetor $\vec{E}_B$ possui sentido de aproximação em relação à carga $Q_B$, ou seja, aponta de $P(4{,}0, 0)$ em direção a $(0, 3{,}0)$:
  $$E_B = k_0 \cdot \frac{|Q_B|}{d_B^2} = (9{,}0 \times 10^9) \cdot \frac{4{,}0 \times 10^{-6}}{(5{,}0)^2} = \frac{36{,}0 \times 10^3}{25} = 1440{,}0\text{ N/C}$$
  Para decompor $\vec{E}_B$, avalia-se o triângulo retângulo de catetos $4{,}0\text{ m}$ (horizontal) e $3{,}0\text{ m}$ (vertical):
  - O vetor aponta para a esquerda (direção $-x$) e para cima (direção $+y$):
  $$\cos(\theta) = \frac{\text{cateto adjacente}}{\text{hipotenusa}} = \frac{4{,}0}{5{,}0} = 0{,}80$$
  $$\operatorname{sen}(\theta) = \frac{\text{cateto oposto}}{\text{hipotenusa}} = \frac{3{,}0}{5{,}0} = 0{,}60$$
  Componentes de $\vec{E}_B$:
  $$E_{Bx} = -E_B \cdot \cos(\theta) = -1440{,}0 \cdot 0{,}80 = -1152{,}0\text{ N/C}$$
  $$E_{By} = +E_B \cdot \operatorname{sen}(\theta) = +1440{,}0 \cdot 0{,}60 = +864{,}0\text{ N/C}$$

- **Passo 4: Superposição vetorial das componentes cartesianas.**
  Somam-se algebricamente as componentes correspondentes:
  $$E_{Rx} = E_{Ax} + E_{Bx} = 1687{,}5 - 1152{,}0 = 535{,}5\text{ N/C}$$
  $$E_{Ry} = E_{Ay} + E_{By} = 0 + 864{,}0 = 864{,}0\text{ N/C}$$
  Expressando na forma vetorial cartesiana:
  $$\vec{E}_R = 535{,}5\,\hat{i} + 864{,}0\,\hat{j}\text{ N/C}$$

- **Passo 5: Módulo e ângulo do vetor campo resultante.**
  Calculando a intensidade resultante pelo Teorema de Pitágoras:
  $$E_R = \sqrt{(535{,}5)^2 + (864{,}0)^2} = \sqrt{286760{,}25 + 746496{,}0} = \sqrt{1033256{,}25} \approx 1016{,}5\text{ N/C}$$
  Calculando a inclinação angular com o eixo positivo das abscissas:
  $$\theta_R = \arctan\left(\frac{864{,}0}{535{,}5}\right) \approx \arctan(1{,}6134) \approx 58{,}2^\circ$$
  O vetor resultante possui intensidade aproximada de $1{,}02 \times 10^3\text{ N/C}$ e forma um ângulo de $58{,}2^\circ$ acima do eixo horizontal positivo.

---

### Exemplo 4: Campo Eletrostático de Dipolo no Eixo Equatorial com Cálculo Numérico
**Enunciado Teórico:**
Um dipolo elétrico idealizado é composto por uma carga positiva $+q = +2{,}0\ \text{nC} = +2{,}0 \times 10^{-9}\text{ C}$ e uma carga negativa $-q = -2{,}0\ \text{nC} = -2{,}0 \times 10^{-9}\text{ C}$ separadas por uma distância total $2a = 6{,}0\text{ cm} = 0{,}060\text{ m}$ ao longo do eixo horizontal $x$, com o centro do dipolo na origem. Determine o vetor campo elétrico resultante em um ponto $P$ situado sobre o eixo mediatriz vertical $y$ a uma distância $y = 4{,}0\text{ cm} = 0{,}040\text{ m}$ do centro das cargas. Adote $k_0 = 9{,}0 \times 10^9\text{ N}\cdot\text{m}^2/\text{C}^2$.

**Resolução Detalhada:**
- **Passo 1: Parâmetros geométricos do arranjo.**
  - Semi-distância entre as cargas: $a = 3{,}0\text{ cm} = 0{,}030\text{ m}$.
  - Coordenada do ponto de interesse: $y = 4{,}0\text{ cm} = 0{,}040\text{ m}$.
  - Distância de cada carga ao ponto $P$:
    $$r = \sqrt{y^2 + a^2} = \sqrt{(0{,}040)^2 + (0{,}030)^2} = \sqrt{0{,}0016 + 0{,}0009} = \sqrt{0{,}0025} = 0{,}050\text{ m} = 5{,}0\text{ cm}$$

- **Passo 2: Módulo dos campos individuais.**
  Pela simetria do problema, ambas as cargas estão à mesma distância de $P$, gerando campos individuais de mesmo módulo:
  $$E_+ = E_- = k_0 \cdot \frac{q}{r^2} = (9{,}0 \times 10^9) \cdot \frac{2{,}0 \times 10^{-9}}{(0{,}050)^2} = \frac{18{,}0}{0{,}0025} = 7200\text{ N/C}$$

- **Passo 3: Cancelamento e soma das projeções.**
  Conforme demonstrado teoricamente na seção de conceitos para o eixo equatorial:
  - As componentes verticais anulam-se mutuamente ($E_{Ry} = 0$).
  - As componentes horizontais somam-se no sentido da carga negativa (para a esquerda, isto é, sentido $-\hat{i}$):
    $$\operatorname{sen}(\alpha) = \frac{a}{r} = \frac{0{,}030}{0{,}050} = 0{,}60$$
    $$E_{Rx} = -2 \cdot E_+ \cdot \operatorname{sen}(\alpha) = -2 \cdot (7200\text{ N/C}) \cdot 0{,}60 = -8640\text{ N/C}$$

- **Passo 4: Verificação pela fórmula consolidada do momento de dipolo.**
  O momento dipolar do sistema é:
  $$p = q \cdot (2a) = (2{,}0 \times 10^{-9}\text{ C}) \cdot (0{,}060\text{ m}) = 1{,}2 \times 10^{-10}\text{ C}\cdot\text{m}$$
  Aplicando a expressão exata do campo equatorial deduzida:
  $$E_R = k_0 \cdot \frac{p}{(y^2 + a^2)^{3/2}} = (9{,}0 \times 10^9) \cdot \frac{1{,}2 \times 10^{-10}}{(0{,}050)^3} = \frac{1{,}08}{0{,}000125} = 8640\text{ N/C}$$
  Os dois caminhos de cálculo convergem rigorosamente para a mesma intensidade de $8640\text{ N/C}$, com vetor resultante direcionado paralelamente ao eixo das cargas, apontando no sentido de $+q$ para $-q$.

---

### Exemplo 5: Equilíbrio Dinâmico e Gravitacional em Campo Eletrostático
**Enunciado Teórico:**
Uma pequena esfera condutora puntiforme de massa $m = 2{,}0 \times 10^{-5}\text{ kg}$ (20 miligramas) eletrizada com carga $q = +5{,}0 \times 10^{-8}\text{ C}$ encontra-se em equilíbrio mecânico estático no ar, suspensa sob a ação exclusiva da gravidade local ($g = 10\text{ m/s}^2$) e do campo elétrico gerado por uma carga puntiforme positiva $Q$ fixada no solo, verticalmente abaixo da esfera, a uma distância de separação $d = 30\text{ cm} = 0{,}30\text{ m}$. Calcule o valor da carga fonte $Q$ necessária para manter a esfera flutuando em repouso.

**Resolução Detalhada:**
- **Passo 1: Condição de equilíbrio estático na direção vertical.**
  Para que a esfera permaneça em repouso estático, a força resultante vertical deve ser nula de acordo com a Primeira Lei de Newton:
  $$\sum F_y = 0 \implies F_e - P = 0 \implies F_e = P$$
  Em que $P = m \cdot g$ representa a força peso e $F_e = q \cdot E$ representa a força eletrostática de repulsão vertical ascendente gerada pelo campo elétrico da carga fonte $Q$.

- **Passo 2: Cálculo da intensidade do peso.**
  $$P = (2{,}0 \times 10^{-5}\text{ kg}) \cdot (10\text{ m/s}^2) = 2{,}0 \times 10^{-4}\text{ N}$$

- **Passo 3: Determinação do campo elétrico exigido.**
  A intensidade do campo elétrico $\vec{E}$ na posição da esfera deve satisfazer:
  $$E = \frac{P}{q} = \frac{2{,}0 \times 10^{-4}\text{ N}}{5{,}0 \times 10^{-8}\text{ C}} = 4000\text{ N/C}$$
  Como a carga da esfera é positiva ($q > 0$), a força elétrica $\vec{F}_e$ possui o mesmo sentido do campo $\vec{E}$. Para sustentar o peso, a força elétrica deve apontar para cima; logo, o campo elétrico deve apontar verticalmente para cima (afastando-se do solo).

- **Passo 4: Cálculo da carga fonte $Q$.**
  Como a carga fonte $Q$ está no solo e gera um campo de afastamento (para cima), ela deve ser obrigatoriamente positiva ($Q > 0$). Expressando o campo de uma carga puntiforme:
  $$E = k_0 \cdot \frac{Q}{d^2} \implies Q = \frac{E \cdot d^2}{k_0}$$
  Substituindo os valores numéricos:
  $$Q = \frac{(4000\text{ N/C}) \cdot (0{,}30\text{ m})^2}{9{,}0 \times 10^9\text{ N}\cdot\text{m}^2/\text{C}^2} = \frac{4000 \cdot 0{,}090}{9{,}0 \times 10^9} = \frac{360}{9{,}0 \times 10^9} = 4{,}0 \times 10^{-8}\text{ C} = 40\text{ nC}$$
  A carga fonte fixada no solo deve ter valor de $+40\text{ nC}$ para equilibrar exatamente o peso da partícula a $30\text{ cm}$ de distância.

---

## Erros Comuns

A tabela a seguir consolida as principais falhas conceituais e equívocos de resolução identificados no aprendizado do vetor campo elétrico de cargas pontuais, fornecendo a justificativa física e a conduta lógica corretiva.

| Padrão de Erro | Explicação | Raciocínio Corretivo |
|---|---|---|
| Confundir o vetor campo elétrico com a força eletrostática | Tratar $\vec{E}$ e $\vec{F}_e$ como grandezas equivalentes, esquecendo que o campo é uma propriedade do espaço e a força depende da carga de prova. | O campo elétrico $\vec{E}$ mede a perturbação gerada pelas cargas fontes ($\text{N/C}$), existindo mesmo sem carga de teste. A força $\vec{F}_e = q \cdot \vec{E}$ depende do valor e sinal da carga de prova introduzida. |
| Somar campos elétricos algebricamente em vez de vetorialmente | Calcular o campo elétrico resultante somando apenas os módulos escalares $E_R = E_1 + E_2$, ignorando as orientações espaciais dos vetores. | O campo elétrico é rigorosamente um vetor. Deve-se decompor cada campo nas componentes cartesianas ($x$ e $y$) e aplicar o Teorema de Pitágoras: $E_R = \sqrt{E_{Rx}^2 + E_{Ry}^2}$. |
| Atribuir sentido fixo à força elétrica independente do sinal da carga | Supor erroneamente que a força elétrica sempre aponta na mesma direção e sentido do vetor campo elétrico. | Para cargas positivas ($q > 0$), a força elétrica tem o mesmo sentido de $\vec{E}$; para cargas negativas ($q < 0$), a força elétrica aponta rigorosamente em sentido oposto a $\vec{E}$. |
| Esquecer de elevar a distância ao quadrado na fórmula de Coulomb | Escrever a intensidade do campo como $E = \frac{k_0 Q}{d}$, confundindo o campo com o potencial eletrostático. | O campo elétrico decai com o quadrado da distância ($E \propto \frac{1}{d^2}$). O decaimento linear com a distância simples aplica-se ao potencial elétrico escalar, e não ao campo vetorial. |
| Supor que no ponto de campo elétrico nulo a força é finita | Imaginar que uma partícula carregada colocada em um ponto onde $\vec{E} = \vec{0}$ sofrerá aceleração por inércia de campo. | Se $\vec{E}_R = \vec{0}$, a força elétrica resultante sobre qualquer carga de teste é nula ($\vec{F}_e = q \cdot \vec{0} = \vec{0}$), caracterizando uma posição de equilíbrio eletrostático. |
| Cruzar linhas de força ao desenhar campos compostos | Desenhar linhas de campo elétrico se interceptando no espaço ao representar duas cargas próximas. | As linhas de campo nunca se cruzam. Se se cruzassem, haveria dois vetores campo resultantes diferentes no mesmo ponto, o que viola a unicidade da soma vetorial. |

*(Nota de Integração: Usado pelo Mob.me para corrigir proativamente e pelo SPA para gerar alternativas incorretas nos quizzes futuros)*

---

## Conexões Interdisciplinares

### Química: Polaridade Molecular, Ligações Químicas e Forças Intermoleculares
O entendimento rigoroso do vetor campo elétrico de dipolos é indispensável para explicar a estrutura molecular e a termodinâmica química. A molécula de água ($\text{H}_2\text{O}$), por exemplo, possui geometria angular com ângulo de aproximadamente $104{,}5^\circ$ entre as ligações hidrogênio-oxigênio. Devido à grande diferença de eletronegatividade entre o oxigênio e o hidrogênio, formam-se vetores de momento dipolar de ligação individuais direcionados para o oxigênio. Como os vetores não se anulam pela geometria angular, a molécula exibe um momento de dipolo elétrico permanente não nulo ($p \approx 6{,}2 \times 10^{-30}\text{ C}\cdot\text{m}$). Esse dipolo elétrico microscópico gera campos elétricos intensos em escala molecular, responsáveis pelas ligações de hidrogênio, pela alta constante dielétrica da água, pelo seu elevado calor específico e pela solvatação eficiente de sais iônicos (dissociação de redes cristalinas de $\text{NaCl}$).

### Biologia e Fisiologia: Eletrocardiografia e Comunicação Neural
Nos organismos biológicos, as contrações mecânicas coordenadas do miocárdio são precedidas por ondas de despolarização e repolarização iônica das membranas celulares de milhões de cardiomiócitos. Essa movimentação contínua de íons gera dipolos elétricos macroscópicos variáveis no tempo. O vetor momento dipolar cardíaco resultante $\vec{p}(t)$ projeta campos elétricos que se propagam por todo o tecido condutor intersticial do corpo humano até a superfície epidérmica. No eletrocardiograma (ECG), eletrodos fixados em posições padronizadas (como o triângulo de Einthoven) detectam as diferenças de potencial induzidas por esses campos vetoriais, permitindo aos médicos diagnosticar com alta precisão arritmias, isquemias e sobrecargas ventriculares sem qualquer intervenção invasiva.

### Engenharia Ambiental e Tecnologia: Precipitadores Eletrostáticos
Na mitigação da poluição industrial decorrente da queima de carvão mineral e biomassa em termoelétricas, utilizam-se precipitadores eletrostáticos tubulares. Nesses dispositivos industriais, gases carregados de cinzas e particulados sólidos finos passam através de dutos equipados com finos fios de alta tensão (cátodos) e placas metálicas coletoras aterradas (ânodos). O campo elétrico radial extremamente intenso estabelecido na vizinhança dos fios ioniza o gás circundante (descarga por efeito corona). Os elétrons livres e íons gasosos colidem com as partículas de cinza, carregando-as negativamente. Uma vez eletrizadas, essas partículas sofrem forças eletrostáticas perpendiculares intensas em direção às placas coletoras, onde ficam retidas e posteriormente recolhidas. A eficiência de retenção de poluentes atmosféricos nesse processo atinge rotineiramente índices superiores a 99%, evitando a contaminação da atmosfera com material particulado tóxico.

### Meteorologia e Geofísica: O Campo Eletrostático Atmosférico
A Terra e a camada inferior da ionosfera operam em conjunto como um imenso capacitor esférico natural. Sob condições de tempo bom e céu limpo, a superfície terrestre acumula uma densidade superficial de carga líquida predominantemente negativa, mantendo um campo elétrico atmosférico vertical estático de cerca de $100\text{ N/C}$ a $150\text{ N/C}$ apontando para baixo (em direção ao solo). Durante a formação de tempestades convectivas, as colisões turbulentas entre granizo mole e cristais de gelo no interior de nuvens Cumulonimbus provocam transferência massiva de carga por atrito (efeito triboelétrico). Cargas positivas concentram-se no topo da nuvem e cargas negativas na base, criando dipolos elétricos macroscópicos que geram campos locais superiores a $3 \times 10^6\text{ N/C}$, rompendo a rigidez dielétrica do ar atmosférico e deflagrando as descargas atmosféricas (raios).

---

## Resumo para Revisão

- **Conceito de Campo Elétrico:** Entidade física real criada por cargas elétricas no espaço circundante, dotada de energia e momento linear, mediando interações eletrostáticas com velocidade de propagação igual a $c$.
- **Definição Operacional:** $\vec{E} = \frac{\vec{F}_e}{q_0}$, expressa em $\text{N/C}$ no SI. O vetor campo elétrico é independente da intensidade e do sinal da carga de prova utilizada na medição.
- **Força sobre Carga Imersa:** $\vec{F}_e = q \cdot \vec{E}$. Cargas positivas ($q > 0$) movem-se no mesmo sentido do campo elétrico; cargas negativas ($q < 0$) sofrem força em sentido oposto ao campo.
- **Campo de Carga Puntiforme Isolada:** Módulo dado por $E = k_0 \cdot \frac{|Q|}{d^2}$, com decaimento proporcional ao inverso do quadrado da distância. O sentido é radial divergente (afastamento) para cargas positivas e radial convergente (aproximação) para cargas negativas.
- **Princípio da Superposição Linear:** O vetor campo elétrico resultante de um conjunto discreto de cargas é a soma vetorial dos campos parciais individuais: $\vec{E}_R = \sum_{i=1}^N \vec{E}_i$.
- **Dipolo Elétrico:** Sistema de duas cargas de mesmo módulo e sinais opostos separadas por distância $2a$. No eixo mediatriz equatorial, o campo resultante é antiparalelo ao momento dipolar $p = 2aQ$ e decai com o cubo da distância ($E \propto \frac{1}{y^3}$) para distâncias remotas.
- **Linhas de Força de Faraday:** Curvas contínuas tangentes ao vetor $\vec{E}$ em cada ponto, nascendo em cargas positivas e morrendo em negativas; nunca se cruzam e sua densidade é proporcional à intensidade do campo.
- [Aprofundamento no próximo tópico do currículo: Linhas de Força e Campo Elétrico Uniforme](fis3-c02-obj2-linhas-forca-campo-uniforme.md)

*(Nota de Integração: Usado para respostas curtas e futuras sessões de revisão no app)*

---

## Referências

- ALVARENGA, Beatriz; MÁXIMO, Antônio. **Física: Contexto & Aplicações**: Ensino Médio. 2. ed. São Paulo: Scipione, 2018. v. 3.
- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular**: Educação é a Base. Brasília: MEC/SEB, 2018.
- HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. **Fundamentos de Física**: Eletromagnetismo. 10. ed. Rio de Janeiro: LTC, 2016. v. 3.
- NUSSENZVEIG, Herch Moysés. **Curso de Física Básica**: Eletromagnetismo. 2. ed. São Paulo: Blucher, 2014. v. 3.
- SEARS, Francis Weston; ZEMANSKY, Mark Waldo; YOUNG, Hugh D.; FREEDMAN, Roger A. **Física III**: Eletromagnetismo. 14. ed. São Paulo: Pearson Education do Brasil, 2016.
- TIPLER, Paul A.; MOSCA, Gene. **Física para Cientistas e Engenheiros**: Eletricidade e Magnetismo, Óptica. 6. ed. Rio de Janeiro: LTC, 2009. v. 2.

---

> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`fis3-c02-obj1-vetor-campo-eletrico-exercicios.md`) utilizando a skill **Exercise Creator**.

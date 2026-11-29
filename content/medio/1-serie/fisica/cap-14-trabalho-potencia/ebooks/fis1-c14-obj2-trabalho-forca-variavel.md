---
série: "1ª Série"
disciplina: "Física"
unidade_temática: "Mecânica"
objeto_de_conhecimento: "Trabalho Mecânico de uma Força Variável"
habilidades: "EM13CNT101"
pré-requisitos: "Trabalho de uma Força Constante, Leis de Newton, Geometria Plana (Cálculo de Áreas)"
nível_dificuldade: "Intermediário"
tempo_estimado_de_leitura: "45 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Trabalho Mecânico", "Força Variável", "Propriedade Gráfica da Área", "Lei de Hooke", "Força Elástica", "Energia Potencial Elástica"]
fonte_bibliografica: "Halliday, Resnick e Walker (2016); Ramalho, Ferraro e Toledo (2014); Sears e Zemansky (2016); Tipler e Mosca (2009); Nussenzveig (2013); BNCC (2018)"
---

# Trabalho Mecânico de uma Força Variável

## Conceitos

O conceito de trabalho mecânico constitui um dos pilares mais elegantes da Física clássica, pois estabelece a ponte quantitativa direta entre as forças que atuam sobre um corpo e as variações em seu estado de movimento e energia. Ao iniciar o estudo da Dinâmica e da Energia, a abordagem pedagógica usual introduz o trabalho a partir do modelo simplificado de uma força constante em intensidade, direção e sentido ao longo de toda a trajetória retilínea. Sob essa condição ideal, o trabalho $W$ realizado por uma força $\vec{F}$ em um deslocamento retilíneo $\Delta x$ paralelo à linha de ação da força reduz-se ao produto escalar elementar $W = F \cdot \Delta x \cdot \cos(\theta)$, onde $\theta$ representa o ângulo entre o vetor força e o vetor deslocamento (Ramalho et al., 2014, p. 238).

Contudo, na esmagadora maioria dos fenômenos naturais e das aplicações tecnológicas da engenharia, as forças reais não permanecem constantes. Elas mudam continuamente à medida que o corpo se move no espaço. A força exercida para esticar ou comprimir uma mola espiral, a resistência viscosa exercida pelo ar sobre a fuselagem de um veículo, a força de tração desenvolvida pelos motores elétricos durante o arranque de um trem e a atração gravitacional entre corpos celestes são manifestações incontestáveis de forças que dependem da posição ocupada pelo objeto (Sears et al., 2016, p. 182). Quando a intensidade da força varia ponto a ponto ao longo da trajetória, a multiplicação direta do valor pontual da força pelo deslocamento total torna-se conceitualmente inválida. Caso tentássemos aplicar cegamente a fórmula de força constante, qual valor de força deveríamos escolher? O valor inicial? O valor intermediário? Ou o valor máximo atingido? Nenhuma dessas escolhas arbitrárias seria física ou matematicamente justificável.

Para solucionar essa aparente limitação sem recorrer a ferramentas matemáticas avançadas do ensino superior, a Física do Ensino Médio adota uma abordagem geométrica de notável poder analítico: o método gráfico da área e a decomposição em deslocamentos finitos elementares.

### A Partição do Deslocamento e a Construção do Método Gráfico

Imagine uma partícula deslocando-se em linha reta ao longo do eixo das posições $x$, partindo de uma posição inicial $x_i$ e atingindo uma posição final $x_f$. Ao longo desse percurso, atua sobre a partícula uma força orientada paralelamente ao eixo do movimento, cuja intensidade depende exclusivamente da posição $x$, denotada por $F(x)$.

Para determinar o trabalho total realizado por essa força variável, subdividimos o intervalo total de deslocamento em um número muito grande de pequenas etapas sucessivas, denominadas intervalos elementares de deslocamento: $\Delta x_1, \Delta x_2, \Delta x_3, \dots, \Delta x_n$. Se cada um desses intervalos $\Delta x_k$ for escolhido suficientemente pequeno, a variação da intensidade da força ao longo desse trecho diminuto torna-se insignificante. Em cada intervalo individual, a força pode ser tratada, com excelente aproximação, como se fosse localmente constante e igual ao seu valor médio $F_k$ naquele segmento (Halliday; Resnick; Walker, 2016, p. 170).

Com base nessa consideração, o trabalho mecânico realizado pela força exclusivamente durante a passagem pelo $k$-ésimo intervalo elementar pode ser estimado pela expressão da força constante:

$$ \Delta W_k \approx F_k \cdot \Delta x_k $$

O trabalho mecânico total realizado ao longo de todo o percurso entre a posição inicial $x_i$ e a posição final $x_f$ é a soma dos trabalhos parciais correspondentes a cada um dos intervalos elementares:

$$ W_{total} \approx \sum_{k=1}^{n} \Delta W_k = \sum_{k=1}^{n} F_k \cdot \Delta x_k $$

Ao representarmos esse processo em um plano cartesiano bidimensional, no qual o eixo horizontal (abscissa) registra as posições $x$ e o eixo vertical (ordenada) registra a componente da força $F$ paralela ao deslocamento, cada termo $F_k \cdot \Delta x_k$ adquire um significado visual imediato. Ele representa a área de uma faixa retangular vertical cuja largura sobre a base é o pequeno deslocamento $\Delta x_k$ e cuja altura vertical corresponde à intensidade média da força $F_k$ naquele trecho (Tipler; Mosca, 2009, p. 165).

A soma total de todos esses produtos corresponde, portanto, à área combinada de uma sucessão de colunas retangulares justapostas. Conforme aumentamos o número de partições e tornamos cada fatia de deslocamento progressivamente mais estreita, as bordas superiores desses retângulos acompanham com exatidão crescente o perfil da curva real descrita pela função $F(x)$. No limite desse processo de refinamento geométrico, a soma das áreas de todas as faixas coincide perfeitamente com a área total da figura plana delimitada pelo gráfico da força, pelo eixo das posições $x$ e pelas retas verticais que delimitam o início ($x = x_i$) e o término ($x = x_f$) do movimento.

### A Propriedade Geométrica da Área no Diagrama Força versus Posição

Consolida-se, desse modo, o Princípio Fundamental da Equivalência Gráfica:

Em um gráfico cartesiano da componente da força paralela ao movimento em função da posição ($F \times x$), o valor numérico do trabalho mecânico $W$ realizado pela força entre duas posições quaisquer é numericamente igual à área da região geométrica compreendida entre a linha do gráfico e o eixo horizontal das posições (Nussenzveig, 2013, p. 142).

Costuma-se indicar essa relação na literatura didática por meio do símbolo de igualdade numérica:

$$ W \stackrel{N}{=} \text{Área} $$

O uso do sobrescrito $N$ (numericamente igual) adverte que grandezas com naturezas dimensionais distintas estão sendo comparadas: no Sistema Internacional de Unidades (SI), a área geométrica é medida no produto das unidades dos eixos cartesianos, ou seja, Newtons multiplicados por metros ($\text{N} \cdot \text{m}$), o que resulta exatamente na unidade física de trabalho mecânico e energia, o Joule ($\text{J}$).

### O Caráter Algébrico do Trabalho e a Análise dos Sinais

A área calculada no diagrama $F \times x$ deve ser interpretada de forma estritamente algébrica, contemplando o sinal correspondente à orientação da força em relação ao sentido do deslocamento do corpo:

1. **Trabalho Motor ($W > 0$):** Quando a curva do gráfico se posiciona acima do eixo horizontal das posições, a força possui componente positiva ($F > 0$), indicando que atua no mesmo sentido do deslocamento progressivo da partícula. A área correspondente situa-se no semiplano superior e é contabilizada com sinal positivo. Esse trabalho transfere energia mecânica para o corpo, tendendo a aumentar o módulo de sua velocidade e sua energia cinética.

2. **Trabalho Resistente ($W < 0$):** Quando a curva do gráfico situa-se abaixo do eixo horizontal das posições, a força possui componente negativa ($F < 0$), indicando que atua em sentido oposto ao deslocamento do móvel. A área geométrica delimitada nesse semiplano inferior é contabilizada com sinal negativo. Esse trabalho drena ou dissipa energia mecânica do corpo, reduzindo o módulo de sua velocidade, como ocorre em ações de frenagem e amortecimento.

3. **Trabalho Nulo ($W = 0$):** Se ao longo de um percurso as áreas situadas acima do eixo horizontal apresentarem magnitude exatamente igual à soma das áreas situadas abaixo do eixo horizontal, o trabalho mecânico líquido resultante será nulo, significando que o saldo líquido de energia mecânica transferida pela força ao longo do intervalo global foi zero.

Essa convenção algébrica obedece com rigor às diretrizes pedagógicas da Base Nacional Comum Curricular (BNCC), assegurando a correta modelagem fenomenológica dos fluxos de conservação e dissipação de energia nos sistemas mecânicos (Brasil, 2018, p. 550).

### A Força Elástica: Paradigma da Força Variável Linear

O exemplo físico mais célebre e formativo de força variável no Ensino Médio é a força restauradora exercida por molas helicoidais ideais, governada pela Lei de Hooke. Formulado originalmente pelo polímata inglês Robert Hooke em 1676 sob o anagrama latino *ceiiinosssttuv* (*ut tensio, sic vis* — "como a extensão, assim é a força"), o princípio descreve com precisão experimental o comportamento de sólidos elásticos quando submetidos a deformações moderadas (Ramalho et al., 2014, p. 241).

Considere uma mola de massa desprezível disposta horizontalmente, com uma de suas extremidades fixada rigidamente a uma parede vertical e a outra conectada a um bloco móvel. Estabelecemos a origem do sistema de coordenadas cartesianas ($x = 0$) na posição onde a mola se encontra em seu comprimento natural ou relaxado, isto é, livre de qualquer compressão ou distensão.

Ao deslocarmos o bloco para uma posição genérica $x$, a mola sofre uma deformação linear de magnitude $x$. Experimentalmente, observa-se que a mola reage exercendo sobre o bloco uma força restauradora cuja intensidade é diretamente proporcional à deformação sofrida, mas cujo sentido aponta invariavelmente para a posição de equilíbrio central ($x = 0$):

$$ F_{el} = -k \cdot x $$

Nessa relação fundamental:
- $F_{el}$ é a componente escalar da força elástica ao longo do eixo de deformação;
- $k$ é a constante elástica da mola, grandeza escalar positiva que mede a rigidez estrutural da mola. Sua unidade no Sistema Internacional é o Newton por metro ($\text{N/m}$). Molas muito rígidas, como as lâminas de suspensão de caminhões pesados, possuem constantes elásticas de dezenas de milhares de Newtons por metro, enquanto molas suaves, como as encontradas no mecanismo de botões e canetas, possuem constantes de dezenas ou poucas centenas de Newtons por metro;
- $x$ é a deformação linear da mola (distensão quando $x > 0$ ou compressão quando $x < 0$), medida em metros ($\text{m}$). O sinal negativo na equação expressa matematicamente o caráter estritamente restaurador da força elástica: quando a mola é esticada ($x > 0$), a força aponta no sentido de encolhê-la ($F_{el} < 0$); quando a mola é comprimida ($x < 0$), a força aponta no sentido de expandi-la ($F_{el} > 0$).

### Dedução Geométrica do Trabalho da Força Elástica

Para calcular o trabalho realizado pela força restauradora elástica ao longo de uma deformação que parte do repouso na origem ($x = 0$) e alcança uma posição arbitrária $x$, analisamos o diagrama da intensidade da força em função da deformação.

Se um agente externo traciona lentamente o bloco, ele deve aplicar uma força externa $\vec{F}_{ext}$ que em cada instante equilibra a força elástica para garantir um deslocamento quase-estático. Portanto, a força aplicada pelo agente externo é $F_{ext}(x) = +k \cdot x$.

No plano cartesiano onde o eixo horizontal representa a deformação $x$ e o eixo vertical representa a força externa aplicada $F_{ext}$, a equação $F_{ext} = k \cdot x$ descreve uma reta oblíqua que passa pela origem das coordenadas $(0, 0)$ e atinge o ponto $(x, k \cdot x)$. 

A região delimitada entre essa reta, o eixo horizontal das deformações e a linha vertical que demarca a posição final $x$ forma uma figura geométrica elementar e indiscutível: um **triângulo retângulo** (Sears et al., 2016, p. 185).

Aplicando a geometria plana euclidiana, calculamos a área desse triângulo retângulo:
- A base do triângulo repousa sobre o eixo das posições e possui comprimento igual à deformação final: $\text{base} = x$;
- A altura do triângulo corresponde à intensidade máxima da força atingida no ponto final: $\text{altura} = F_{max} = k \cdot x$.

A área do triângulo retângulo é obtida pelo produto da base pela altura dividido por dois:

$$ \text{Área} = \frac{\text{base} \cdot \text{altura}}{2} = \frac{x \cdot (k \cdot x)}{2} = \frac{k \cdot x^2}{2} $$

Pela propriedade fundamental da área gráfica, o trabalho realizado pelo agente externo para distender a mola a partir do estado relaxado é positivo e dado por:

$$ W_{ext} = +\frac{k \cdot x^2}{2} $$

Em contrapartida, a força elástica exercida pela própria mola atuou em sentido contrário ao deslocamento imposto pelo agente externo durante todo o processo de esticamento. Por conseguinte, o trabalho realizado pela **força elástica restauradora** durante a distensão (ou durante a compressão a partir da origem) é resistente:

$$ W_{el} = -\frac{k \cdot x^2}{2} $$

Quando o bloco deformado é liberado e a mola retorna da posição deformada $x$ até o ponto de relaxamento $x = 0$, a força elástica atua no mesmo sentido do movimento do bloco. Nesse percurso restaurador, a força elástica realiza trabalho motor positivo:

$$ W_{el, \text{restauração}} = +\frac{k \cdot x^2}{2} $$

Esse trabalho motor transfere a energia previamente retida na mola para o bloco móvel, convertendo-a integralmente em energia cinética (na ausência de atritos e perdas mecânicas). A capacidade que uma mola deformada possui de armazenar essa energia mecânica em virtude de sua configuração espacial é formalizada pelo conceito de **Energia Potencial Elástica** ($E_{pel}$):

$$ E_{pel} = \frac{k \cdot x^2}{2} $$

### Trabalho Elástico entre Duas Posições Arbitrárias (Método Trapezoidal)

Se o corpo acoplado à mola sofrer um deslocamento que se inicia em uma posição já deformada $x_1$ e termina em uma posição mais deformada $x_2$ (com $x_2 > x_1 > 0$), a região geométrica delimitada sob o gráfico da força $F = k \cdot x$ deixa de ser um triângulo único apoiado na origem e passa a constituir um **trapézio retângulo**.

A geometria desse trapézio no diagrama $F \times x$ exibe as seguintes características:
- A base maior do trapézio corresponde à força final: $B = F_2 = k \cdot x_2$;
- A base menor do trapézio corresponde à força inicial: $b = F_1 = k \cdot x_1$;
- A altura geométrica do trapézio corresponde ao intervalo de deslocamento percorrido sobre o eixo horizontal: $h = x_2 - x_1$.

Calculando a área do trapézio pela fórmula geométrica canônica:

$$ \text{Área}_{\text{trapézio}} = \frac{(B + b) \cdot h}{2} = \frac{(k \cdot x_2 + k \cdot x_1) \cdot (x_2 - x_1)}{2} $$

Colocando a constante $k$ em evidência e reconhecendo no numerador o produto notável da soma pela diferença de dois termos, $(x_2 + x_1)(x_2 - x_1) = x_2^2 - x_1^2$, obtemos de imediato:

$$ \text{Área}_{\text{trapézio}} = \frac{k \cdot (x_2^2 - x_1^2)}{2} = \frac{k \cdot x_2^2}{2} - \frac{k \cdot x_1^2}{2} $$

Essa dedução puramente geométrica comprova de maneira translúcida que o trabalho envolvido na transição entre duas configurações de deformação elástica equivale exatamente à diferença entre os valores das áreas triangulares associadas a cada posição individual (Halliday; Resnick; Walker, 2016, p. 172).

### Decomposição Poligonal de Forças Arbitrárias

Nas situações práticas da física do Ensino Médio em que a força varia de maneira não linear uniforme, mas apresenta trechos lineares por partes, o cálculo do trabalho mecânico não depende de fórmulas prontas. O método universal consiste em segmentar a região sob a curva em figuras geométricas elementares da Geometria Plana euclidiana — retângulos, quadrados, triângulos e trapézios — cujas áreas são somadas algebricamente:

$$ W_{total} = \sum_{j=1}^{m} \text{Sinal}_j \cdot \text{Área}_j $$

Essa universalidade da propriedade geométrica confere ao estudante e ao analista de sistemas uma ferramenta de cálculo extraordinariamente robusta, aplicável tanto a testes controlados em bancadas laboratoriais quanto a ensaios dinâmicos em grande escala.

---

## Exemplos (Na Prática)

Para consolidar com máxima clareza e profundidade analítica as ferramentas deduzidas no estudo teórico, examinaremos detalhadamente quatro cenários físicos contextualizados. Cada cenário será resolvido passo a passo, evidenciando as escolhas de modelagem geométrica, as conversões de unidades no Sistema Internacional e o rastreamento dos sinais algébricos.

### Exemplo 1: Decomposição Poligonal em Catapulta Eletropneumática de Lançamento

**Cenário Físico:** Um protótipo de veículo de salvamento com massa de 500 kg é posicionado sobre um trilho horizontal retilíneo e perfeitamente polido. Para impulsionar o veículo até sua velocidade operacional de decolagem em uma extensão total de 12 metros, uma catapulta eletropneumática aplica sobre o chassi uma força horizontal $\vec{F}$ alinhada no sentido do movimento. A telemetria experimental registra que a intensidade da força varia de acordo com a posição $x$ da seguinte maneira:
- No primeiro trecho, de $x = 0$ até $x = 4\text{ m}$, a pressão no pistão cresce de forma perfeitamente linear, fazendo com que a força aumente de $0$ até alcançar o ápice de $12.000\text{ N}$;
- No segundo trecho, de $x = 4\text{ m}$ até $x = 8\text{ m}$, válvulas de alívio estabilizam o fluxo de ar e a força permanece estritamente constante no patamar de $12.000\text{ N}$;
- No terceiro trecho, de $x = 8\text{ m}$ até $x = 12\text{ m}$, o suprimento de ar é cortado e os cilindros despressurizam gradualmente, fazendo a força cair linearmente de $12.000\text{ N}$ até anular-se em $x = 12\text{ m}$.

Determine o trabalho mecânico total realizado pela catapulta sobre o veículo ao longo de todo o percurso de 12 metros, apresentando a resolução por meio de dois métodos geométricos equivalentes: a decomposição em figuras planas individuais e a resolução como figura poligonal única.

**Resolução Analítica Passo a Passo:**

*Método 1: Decomposição em três polígonos independentes.*

1. **Análise do Trecho 1 ($0 \le x \le 4\text{ m}$):**
   - O gráfico parte da coordenada $(0, 0)$ e sobe até $(4, 12.000)$. A figura plana delimitada entre a reta e o eixo horizontal é um triângulo retângulo.
   - Base do triângulo: $b_1 = 4\text{ m} - 0\text{ m} = 4\text{ m}$.
   - Altura do triângulo: $h_1 = 12.000\text{ N}$.
   - Cálculo da área do primeiro trecho:
     $$ W_1 = \frac{b_1 \cdot h_1}{2} = \frac{4\text{ m} \cdot 12.000\text{ N}}{2} = \frac{48.000}{2} = 24.000\text{ J} $$
   - Como a força é positiva e atua no sentido do movimento, o trabalho é motor: $W_1 = +24.000\text{ J}$.

2. **Análise do Trecho 2 ($4\text{ m} \le x \le 8\text{ m}$):**
   - A força permanece no valor constante de $12.000\text{ N}$. A figura delimitada é um retângulo.
   - Base do retângulo: $b_2 = 8\text{ m} - 4\text{ m} = 4\text{ m}$.
   - Altura do retângulo: $h_2 = 12.000\text{ N}$.
   - Cálculo da área do segundo trecho:
     $$ W_2 = b_2 \cdot h_2 = 4\text{ m} \cdot 12.000\text{ N} = 48.000\text{ J} $$
   - Sendo a força positiva a favor do movimento: $W_2 = +48.000\text{ J}$.

3. **Análise do Trecho 3 ($8\text{ m} \le x \le 12\text{ m}$):**
   - A força decai linearmente de $(8, 12.000)$ até $(12, 0)$. A figura delimitada é outro triângulo retângulo.
   - Base do triângulo: $b_3 = 12\text{ m} - 8\text{ m} = 4\text{ m}$.
   - Altura do triângulo: $h_3 = 12.000\text{ N}$.
   - Cálculo da área do terceiro trecho:
     $$ W_3 = \frac{b_3 \cdot h_3}{2} = \frac{4\text{ m} \cdot 12.000\text{ N}}{2} = 24.000\text{ J} $$
   - O trabalho é motor: $W_3 = +24.000\text{ J}$.

4. **Soma dos Trabalhos Parciais:**
   $$ W_{total} = W_1 + W_2 + W_3 = 24.000\text{ J} + 48.000\text{ J} + 24.000\text{ J} = 96.000\text{ J} = 96\text{ kJ} $$

*Método 2: Resolução direta como trapézio isósceles.*

1. A união contínua das três regiões forma um **trapézio isósceles** regular no semiplano superior:
   - A **base maior** ($B$) assenta-se sobre o eixo das posições de $0$ a $12\text{ m}$: $B = 12\text{ m}$.
   - A **base menor** ($b$) assenta-se sobre a linha de força máxima de $x = 4\text{ m}$ até $x = 8\text{ m}$: $b = 8\text{ m} - 4\text{ m} = 4\text{ m}$.
   - A **altura** ($h$) é a cota vertical da força máxima: $h = 12.000\text{ N}$.

2. Aplicando a fórmula clássica da área do trapézio:
   $$ W_{total} = \frac{(B + b) \cdot h}{2} = \frac{(12\text{ m} + 4\text{ m}) \cdot 12.000\text{ N}}{2} = \frac{16 \cdot 12.000}{2} = 8 \cdot 12.000 = 96.000\text{ J} $$

Ambos os caminhos convergem com total exatidão para o resultado de $96.000\text{ Joules}$ (ou $96\text{ kJ}$). Toda essa energia foi transferida ao veículo sob a forma de trabalho motor, impulsionando-o eficazmente ao longo dos 12 metros de trilho.

---

### Exemplo 2: Trabalho da Força Elástica em Distensão Sucessiva e Não Linearidade Energética

**Cenário Físico:** Uma equipe de engenharia biomecânica testa um exoesqueleto assistivo com molas helicoidais de aço carbono projetadas para absorver impactos articulares. Em bancada de testes, uma dessas molas é fixada na extremidade e possui comprimento natural de $0,40\text{ m}$ (correspondente à posição de repouso $x = 0$). Sabe-se que a constante elástica da mola é rigorosamente calibrada em $k = 500\text{ N/m}$. Um atuador robótico puxa a mola ao longo de duas etapas consecutivas em regime quase-estático:
- **Etapa A:** A mola é alongada a partir da posição de equilíbrio ($x = 0$) até atingir a posição $x_1 = 0,10\text{ m}$ ($10\text{ cm}$ de deformação);
- **Etapa B:** Em seguida, partindo da posição $x_1 = 0,10\text{ m}$, a mola é esticada por mais $0,10\text{ m}$, atingindo a posição final $x_2 = 0,20\text{ m}$ ($20\text{ cm}$ de deformação total acumulada).

Determine:
1. O trabalho realizado pela força restauradora da mola na Etapa A;
2. O trabalho realizado pela força restauradora da mola na Etapa B;
3. A comparação analítica entre os trabalhos obtidos nas duas etapas, explicando por que deslocamentos adicionais idênticos ($\Delta x = 0,10\text{ m}$) não demandam a mesma quantidade de energia mecânica.

**Resolução Analítica Passo a Passo:**

1. **Cálculo do Trabalho da Força Elástica na Etapa A ($0 \to x_1$):**
   - Na posição inicial $x = 0$, a mola está relaxada e sua força restauradora é nula: $F_0 = 0$.
   - Na posição $x_1 = 0,10\text{ m}$, o módulo da força restauradora atinge:
     $$ |F_1| = k \cdot x_1 = 500\text{ N/m} \cdot 0,10\text{ m} = 50\text{ N} $$
   - A região sob o gráfico da força da mola no intervalo de $0$ a $0,10\text{ m}$ é um triângulo de base $0,10\text{ m}$ e altura $50\text{ N}$.
   - Como a força elástica aponta para a origem enquanto o atuador desloca o bloco para a frente, o trabalho da mola é resistente:
     $$ W_{el, A} = -\frac{k \cdot x_1^2}{2} = -\frac{500 \cdot (0,10)^2}{2} = -\frac{500 \cdot 0,01}{2} = -\frac{5}{2} = -2,5\text{ J} $$
   - O trabalho realizado pela força restauradora na Etapa A é de $-2,5\text{ Joules}$ (o atuador externo realizou $+2,5\text{ J}$ de trabalho motor).

2. **Cálculo do Trabalho da Força Elástica na Etapa B ($x_1 \to x_2$):**
   - Na posição $x_1 = 0,10\text{ m}$, a força da mola já possuía magnitude de $50\text{ N}$.
   - Na posição final $x_2 = 0,20\text{ m}$, a magnitude da força elástica atinge:
     $$ |F_2| = k \cdot x_2 = 500\text{ N/m} \cdot 0,20\text{ m} = 100\text{ N} $$
   - A região geométrica compreendida entre $x_1 = 0,10\text{ m}$ e $x_2 = 0,20\text{ m}$ forma um trapézio cujas bases medem $50\text{ N}$ e $100\text{ N}$, com altura de deslocamento igual a $\Delta x = 0,20\text{ m} - 0,10\text{ m} = 0,10\text{ m}$.
   - Calculando a área desse trapézio:
     $$ \text{Área}_{\text{trapézio}} = \frac{(F_2 + F_1) \cdot \Delta x}{2} = \frac{(100\text{ N} + 50\text{ N}) \cdot 0,10\text{ m}}{2} = \frac{150 \cdot 0,10}{2} = \frac{15}{2} = 7,5\text{ J} $$
   - Como a mola continua resistindo ao esticamento, o trabalho restaurador é resistente:
     $$ W_{el, B} = -7,5\text{ J} $$
   - Alternativamente, pela diferença das energias potenciais elásticas:
     $$ W_{el, B} = -\left( \frac{k \cdot x_2^2}{2} - \frac{k \cdot x_1^2}{2} \right) = -\left( \frac{500 \cdot 0,04}{2} - \frac{500 \cdot 0,01}{2} \right) = -(10 - 2,5) = -7,5\text{ J} $$

3. **Interpretação Física da Desproporcionalidade Energética:**
   - Embora o deslocamento espacial tenha sido rigorosamente o mesmo em ambas as fases ($\Delta x = 0,10\text{ m}$), o trabalho despendido na Etapa B ($7,5\text{ J}$) foi exatamente três vezes maior do que o trabalho exigido na Etapa A ($2,5\text{ J}$).
   - Essa discrepância decorre da natureza variável da força. Na Etapa A, a mola resistiu com uma força que cresceu de $0$ a $50\text{ N}$ (força média de $25\text{ N}$). Na Etapa B, a mola já iniciou o trecho exercendo $50\text{ N}$ e terminou exercendo $100\text{ N}$ (força média de $75\text{ N}$). Como a força média foi três vezes maior, o trabalho mecânico exigido multiplicou-se por três.
   - O trabalho acumulado total para esticar a mola de $0$ a $0,20\text{ m}$ é $W_{total} = -2,5\text{ J} + (-7,5\text{ J}) = -10\text{ J}$. Ao dobrar a deformação de $0,10\text{ m}$ para $0,20\text{ m}$, o trabalho total quadruplicou ($10 = 4 \times 2,5$), espelhando a dependência quadrática fundamental da fórmula $W \propto x^2$.

---

### Exemplo 3: Balanço de Trabalho com Força Oscilante e Inversão de Sentido

**Cenário Físico:** Um vagão motorizado utilizado em transporte logístico industrial desloca-se em linha reta ao longo de um trilho horizontal de 16 metros de comprimento. Durante testes de calibração do sistema de frenagem regenerativa e aceleração, os sensores registram a atuação de uma força resultante horizontal $F(x)$ que varia com a posição conforme descrito abaixo:
- **Trecho 1 ($0 \le x \le 6\text{ m}$):** A força parte de $0$ na posição $x = 0$, cresce linearmente até atingir $+180\text{ N}$ na posição $x = 3\text{ m}$ e, em seguida, decresce linearmente até anular-se em $x = 6\text{ m}$;
- **Trecho 2 ($6\text{ m} \le x \le 12\text{ m}$):** Os motores elétricos entram em modo gerador reversor (frenagem). A força inverte seu sentido e passa a atuar contra o movimento: em $x = 6\text{ m}$ o valor é $0$, atinge um pico resistente de $-120\text{ N}$ na posição $x = 9\text{ m}$ e retorna linearmente a $0$ na posição $x = 12\text{ m}$;
- **Trecho 3 ($12\text{ m} \le x \le 16\text{ m}$):** Aplica-se uma sapata de atrito mecânico constante, que exerce uma força frenadora uniforme de intensidade fixa igual a $-50\text{ N}$ ao longo de todo o intervalo até $x = 16\text{ m}$.

Calcule:
1. O trabalho mecânico realizado pela força no Trecho 1 ($W_1$);
2. O trabalho mecânico realizado pela força no Trecho 2 ($W_2$);
3. O trabalho mecânico realizado pela força no Trecho 3 ($W_3$);
4. O trabalho mecânico total resultante ($W_{total}$) e o significado físico de seu sinal sobre a variação da energia cinética do vagão.

**Resolução Analítica Passo a Passo:**

1. **Cálculo de $W_1$ (Trecho de Aceleração, $0 \le x \le 6\text{ m}$):**
   - O gráfico traça uma figura triangular acima do eixo das posições, com vértices em $(0, 0)$, $(3, 180)$ e $(6, 0)$.
   - Base do triângulo: $b_1 = 6\text{ m} - 0\text{ m} = 6\text{ m}$.
   - Altura do triângulo: $h_1 = 180\text{ N}$.
   - Cálculo da área:
     $$ A_1 = \frac{b_1 \cdot h_1}{2} = \frac{6\text{ m} \cdot 180\text{ N}}{2} = 3 \cdot 180 = 540\text{ J} $$
   - Como a figura está no semiplano superior ($F > 0$), o trabalho é motor:
     $$ W_1 = +540\text{ J} $$

2. **Cálculo de $W_2$ (Trecho Regenerativo Invertido, $6\text{ m} \le x \le 12\text{ m}$):**
   - O gráfico forma um triângulo no semiplano inferior, com vértices em $(6, 0)$, $(9, -120)$ e $(12, 0)$.
   - Base do triângulo: $b_2 = 12\text{ m} - 6\text{ m} = 6\text{ m}$.
   - Magnitude da altura: $h_2 = 120\text{ N}$.
   - Cálculo da área geométrica:
     $$ A_2 = \frac{b_2 \cdot h_2}{2} = \frac{6\text{ m} \cdot 120\text{ N}}{2} = 3 \cdot 120 = 360\text{ J} $$
   - Por estar situada abaixo do eixo das posições ($F < 0$), a área recebe sinal negativo, configurando trabalho resistente:
     $$ W_2 = -360\text{ J} $$

3. **Cálculo de $W_3$ (Trecho de Frenagem por Atrito Constante, $12\text{ m} \le x \le 16\text{ m}$):**
   - A força é constante e igual a $-50\text{ N}$ ao longo de uma distância de $\Delta x_3 = 16\text{ m} - 12\text{ m} = 4\text{ m}$.
   - A região geométrica é um retângulo situado no semiplano inferior com base $4\text{ m}$ e altura $50\text{ N}$.
   - Cálculo da área:
     $$ A_3 = b_3 \cdot h_3 = 4\text{ m} \cdot 50\text{ N} = 200\text{ J} $$
   - Como a força é resistente:
     $$ W_3 = -200\text{ J} $$

4. **Trabalho Mecânico Total Resultante:**
   - Somamos algebricamente as três contribuições:
     $$ W_{total} = W_1 + W_2 + W_3 = (+540\text{ J}) + (-360\text{ J}) + (-200\text{ J}) $$
     $$ W_{total} = 540 - 560 = -20\text{ J} $$

**Interpretação Física Conclusiva:**
O saldo líquido do trabalho mecânico ao longo de todo o percurso de 16 metros foi de $-20\text{ Joules}$. De acordo com o Teorema da Energia Cinética ($\Delta E_c = W_{total}$), a energia cinética final do vagão na posição $x = 16\text{ m}$ é exatamente $20\text{ Joules}$ menor do que a sua energia cinética inicial na posição $x = 0$. Esse resultado ilustra de maneira cristalina como o cômputo algébrico das áreas nos permite determinar com rigor o impacto energético global de forças variáveis complexas sem necessidade de equacionamentos diferenciais.

---

### Exemplo 4: Aproximação Numérica Discreta (Regra dos Trapézios) para Curvas Empíricas Arbitrárias

**Cenário Físico:** Em testes laboratoriais de controle de qualidade, uma indústria automobilística analisa o comportamento de uma bucha de suspensão moldada em polímero elastomérico de alta densidade. Diferentemente de uma mola metálica ideal, o elastômero exibe rigidez progressiva: quanto mais é comprimido, mais difícil se torna comprimi-lo, de modo que o gráfico de força versus deformação é uma curva convexa suave e não linear.

Como a expressão algébrica exata da curva é desconhecida, a máquina universal de ensaios registra a força de compressão $F$ a cada incremento discreto de $0,02\text{ m}$ ($2\text{ cm}$) ao longo de um ensaio de compressão de $0$ a $0,08\text{ m}$. Os dados metrológicos obtidos são dispostos na tabela abaixo:

| Deformação $x$ ($\text{m}$) | Força Registrada $F$ ($\text{N}$) |
| :---: | :---: |
| $0,00$ | $0$ |
| $0,02$ | $120$ |
| $0,04$ | $320$ |
| $0,06$ | $640$ |
| $0,08$ | $1.100$ |

Utilizando o método gráfico da partição trapezoidal elementar (regra dos trapézios da geometria plana), estime o trabalho mecânico total realizado pela prensa mecânica para comprimir a bucha elastomérica de $x = 0$ até $x = 0,08\text{ m}$.

**Resolução Analítica Passo a Passo:**

1. **Estratégia de Modelagem Geométrica:**
   - A região sob a curva não linear é aproximada pela soma das áreas de 4 faixas verticais trapezoidais adjacentes, onde cada faixa possui largura constante de base horizontal:
     $$ \Delta x = 0,02\text{ m} $$
   - Em cada faixa entre dois pontos de medição consecutivos $x_{i}$ e $x_{i+1}$, as alturas do trapézio são dadas pelos valores da força medidos nas extremidades, $F_i$ e $F_{i+1}$.

2. **Cálculo da Área da Faixa 1 ($0,00\text{ m} \le x \le 0,02\text{ m}$):**
   - Bases: $F_0 = 0\text{ N}$ e $F_1 = 120\text{ N}$.
   - Largura: $\Delta x = 0,02\text{ m}$.
   - Área do trapézio (triângulo na origem):
     $$ W_{(1)} = \frac{(F_0 + F_1) \cdot \Delta x}{2} = \frac{(0 + 120) \cdot 0,02}{2} = \frac{120 \cdot 0,02}{2} = 1,20\text{ J} $$

3. **Cálculo da Área da Faixa 2 ($0,02\text{ m} \le x \le 0,04\text{ m}$):**
   - Bases: $F_1 = 120\text{ N}$ e $F_2 = 320\text{ N}$.
   - Largura: $\Delta x = 0,02\text{ m}$.
   - Área do trapézio:
     $$ W_{(2)} = \frac{(F_1 + F_2) \cdot \Delta x}{2} = \frac{(120 + 320) \cdot 0,02}{2} = \frac{440 \cdot 0,02}{2} = 4,40\text{ J} $$

4. **Cálculo da Área da Faixa 3 ($0,04\text{ m} \le x \le 0,06\text{ m}$):**
   - Bases: $F_2 = 320\text{ N}$ e $F_3 = 640\text{ N}$.
   - Largura: $\Delta x = 0,02\text{ m}$.
   - Área do trapézio:
     $$ W_{(3)} = \frac{(F_2 + F_3) \cdot \Delta x}{2} = \frac{(320 + 640) \cdot 0,02}{2} = \frac{960 \cdot 0,02}{2} = 9,60\text{ J} $$

5. **Cálculo da Área da Faixa 4 ($0,06\text{ m} \le x \le 0,08\text{ m}$):**
   - Bases: $F_3 = 640\text{ N}$ e $F_4 = 1.100\text{ N}$.
   - Largura: $\Delta x = 0,02\text{ m}$.
   - Área do trapézio:
     $$ W_{(4)} = \frac{(F_3 + F_4) \cdot \Delta x}{2} = \frac{(640 + 1.100) \cdot 0,02}{2} = \frac{1.740 \cdot 0,02}{2} = 17,40\text{ J} $$

6. **Trabalho Mecânico Total Estimado:**
   - Somamos as contribuições de todas as faixas trapezoidais:
     $$ W_{total} \approx W_{(1)} + W_{(2)} + W_{(3)} + W_{(4)} $$
     $$ W_{total} \approx 1,20\text{ J} + 4,40\text{ J} + 9,60\text{ J} + 17,40\text{ J} = 32,60\text{ J} $$

Esse exemplo ilustra como engenheiros e cientistas determinam o trabalho de sistemas físicos reais complexos utilizando exclusivamente ferramentas da geometria euclidiana elementar, provando a potência pedagógica e prática do método gráfico sem qualquer recurso a equações transcendentais.

---

## Erros Comuns

A tabela a seguir sistematiza os equívocos conceituais e operacionais mais frequentes cometidos na resolução de problemas envolvendo trabalho de forças variáveis, fornecendo o raciocínio corretivo para cada caso.

| Padrão de Erro | Explicação do Equívoco | Raciocínio Corretivo e Fundamentação |
| :--- | :--- | :--- |
| **Multiplicação Direta pela Força Final** | Multiplicar o valor máximo da força pelo deslocamento total ($W = F_{max} \cdot d$), tratando a força variável como se fosse constante. | Como a força varia continuamente, usar o valor máximo calcula a área de um retângulo imaginário que superestima drasticamente a energia real. Em forças lineares que partem do zero, o trabalho real é a área do triângulo ($\frac{F_{max} \cdot d}{2}$), exatamente metade do valor obtido pela multiplicação ingênua. |
| **Omissão do Sinal do Trabalho Elástico** | Atribuir sinal positivo ao trabalho da força restauradora enquanto a mola está sendo distendida ou comprimida por um agente externo. | A força elástica é por definição restauradora: ela se opõe à deformação imposta. Durante o alongamento, a força elástica aponta para trás enquanto o deslocamento ocorre para a frente ($\theta = 180^\circ$). Logo, o trabalho realizado pela mola é estritamente resistente ($W_{el} = -k x^2 / 2$). O trabalho só será positivo quando a mola estiver retornando à posição relaxada. |
| **Incompatibilidade de Unidades de Comprimento** | Inserir a deformação da mola em centímetros ($\text{cm}$) ou milímetros ($\text{mm}$) diretamente na fórmula sem converter previamente para metros ($\text{m}$). | No Sistema Internacional (SI), a constante elástica $k$ é expressa em Newtons por metro ($\text{N/m}$). Substituir a deformação em centímetros faz com que o termo $x^2$ fique distorcido por um fator de $10.000$ vezes ($100^2$), gerando erros catastróficos de ordem de grandeza no cômputo da energia em Joules. Converta sempre: $10\text{ cm} = 0,10\text{ m}$. |
| **Aplicação Universal da Área Triangular** | Supor que toda e qualquer força variável gera gráficos triangulares e tentar aplicar indiscriminadamente a fórmula $\frac{\text{base} \cdot \text{altura}}{2}$. | O gráfico só é triangular se a força for estritamente linear e partir da origem $(0, 0)$. Se o corpo já possui deformação inicial ($x_1 \to x_2$), a geometria é trapezoidal. Se a força varia em degraus ou seções mistas, o diagrama deve ser decomposto nas suas formas geométricas específicas (retângulos, trapézios ou polígonos irregulares). |
| **Ignorar o Sinal em Áreas Abaixo do Eixo** | Tratar todas as áreas geométricas do diagrama cartesiano como números positivos na soma final, esquecendo que áreas abaixo do eixo $x$ representam trabalho resistente. | No plano cartesiano $F \times x$, a força no semiplano inferior é negativa ($F < 0$). O trabalho líquido deve computar algebricamente as áreas: regiões acima do eixo são somadas ($+A$) e regiões abaixo do eixo são subtraídas ($-A$), refletindo a desaceleração do sistema mecânico. |
| **Confundir Gráfico Força versus Posição com Força versus Tempo** | Tentar calcular o trabalho mecânico achando a área de um diagrama de Força versus Tempo ($F \times t$). | A área sob a curva de um gráfico Força versus Tempo ($F \times t$) não representa trabalho, mas sim o **Impulso** da força ($\vec{I} = \Delta \vec{p}$), cuja unidade no SI é Newton-segundo ($\text{N} \cdot \text{s}$). O trabalho mecânico ($W$, em Joules) só corresponde à área se o eixo horizontal registrar a **Posição** ($x$, em metros). |

*(Nota de Integração: Usado pelo Mob.me para corrigir proativamente e pelo SPA para gerar alternativas incorretas nos quizzes futuros)*

---

## Conexões Interdisciplinares

A interpretação geométrica do trabalho mecânico transcende os limites da Mecânica Newtoniana e estabelece pontes conceituais fecundas com diversas áreas da ciência e da tecnologia:

### 1. Termodinâmica e Físico-Química (Diagramas de Clapeyron $p \times V$)
O equivalente termodinâmico direto do diagrama Força versus Posição é o diagrama Pressão versus Volume ($p \times V$), conhecido como diagrama de Clapeyron. Quando um gás ideal se expande no interior do cilindro de um pistão móvel, a pressão exercida pelo gás diminui conforme o volume ocupado aumenta. Como a força que o gás aplica sobre a cabeça do pistão é o produto da pressão pela área da seção reta ($F = p \cdot A$) e a variação de volume é dada pelo produto da área pelo deslocamento linear ($\Delta V = A \cdot \Delta x$), o trabalho exercido pelo gás na expansão volumétrica equivale exatamente à área sob a curva no gráfico $p \times V$. Esse mesmo princípio sustenta o cálculo do rendimento de motores térmicos reais, turbinas a gás e compressores industriais em ciclos de Carnot, Otto e Diesel (Tipler; Mosca, 2009, p. 170).

### 2. Biomecânica Humana e Fisiologia do Exercício
No corpo humano, os tendões e ligamentos comportam-se como molas biológicas de características viscoelásticas. O tendão de Aquiles (tendão calcâneo), por exemplo, atua como um extraordinário acumulador elástico de energia durante a marcha e a corrida: ao aterrissar o pé no solo, o tendão é tracionado e absorve energia mecânica na forma de trabalho elástico ($W = -k x^2 / 2$); durante a fase de propulsão, o tendão relaxa e devolve essa energia armazenada na forma de trabalho motor positivo, economizando até cinquenta por cento do gasto metabólico que os músculos das pernas teriam de fornecer ativamente. O estudo da deformação muscular por meio de gráficos de tração versus elongação permite a ortopedistas e bioengenheiros projetar próteses esportivas de fibra de carbono que imitam com perfeição a elasticidade tecidual.

### 3. Engenharia Automotiva e Sistemas de Segurança Passiva
Os testes de impacto veicular (*crash tests*) dependem fundamentalmente do trabalho de forças variáveis de desaceleração. A estrutura frontal dos automóveis modernos é intencionalmente projetada com "zonas de deformação programada". Em uma colisão frontal, a lataria se amassa progressivamente ao longo de um deslocamento controlado de aproximadamente um metro. O gráfico da força de impacto em função do esmagamento da estrutura revela como o trabalho de deformação plástica consome a imensa energia cinética do veículo antes que o habitáculo dos passageiros seja invadido, limitando as forças de desaceleração suportadas pelo corpo humano a patamares compatíveis com a sobrevivência.

### 4. História da Ciência e os Primórdios do Método da Exaustão
Do ponto de vista da história da Matemática e da Filosofia da Ciência, o método de decompor regiões curvilíneas em uma soma de retângulos e trapézios finitos remonta ao célebre **Método da Exaustão**, criado pelos matemáticos gregos Eudoxo de Cnido e Arquimedes de Siracusa no século III a.C. para demonstrar a área de círculos e segmentos de parábolas. Ao aplicarem a aproximação de polígonos inscritos e circunscritos, os sábios da Antiguidade lançaram as bases conceituais que séculos mais tarde fundamentariam a análise do trabalho mecânico de grandezas variáveis, evidenciando como o raciocínio geométrico intuitivo permanece moderno e essencial para a compreensão dos fenômenos físicos (Nussenzveig, 2013, p. 145).

---

## Resumo para Revisão

- **Inaplicabilidade da Fórmula Simples:** A relação elementar $W = F \cdot d \cdot \cos(\theta)$ só é válida para forças rigorosamente constantes. Quando a força se altera ao longo do percurso, a multiplicação direta por qualquer valor arbitrário da força conduz a erros conceituais e numéricos.
- **Princípio Fundamental da Equivalência Gráfica:** Em um gráfico da força paralela em função da posição ($F \times x$), o trabalho mecânico realizado pela força entre dois pontos é numericamente igual à área da região delimitada entre a linha do gráfico e o eixo das posições ($W \stackrel{N}{=} \text{Área}$).
- **Regra dos Sinais Algébricos:**
  - Áreas situadas **acima do eixo $x$** ($F > 0$ no sentido do movimento) representam **Trabalho Motor** ($W > 0$), fornecendo energia mecânica ao sistema.
  - Áreas situadas **abaixo do eixo $x$** ($F < 0$ oposto ao movimento) representam **Trabalho Resistente** ($W < 0$), retirando energia mecânica do sistema.
- **Lei de Hooke e Força Elástica:** Uma mola ideal submetida a uma deformação $x$ exerce uma força restauradora proporcional à deformação: $F_{el} = -k \cdot x$, onde $k$ é a constante elástica expressa em Newtons por metro ($\text{N/m}$).
- **Equação do Trabalho da Força Elástica:** O diagrama da força elástica em função da deformação a partir do repouso delineia um triângulo retângulo de base $x$ e altura $k \cdot x$. A área resultante consagra a equação fundamental:
  $$ W_{el} = \pm \frac{k \cdot x^2}{2} $$
  O trabalho é **resistente** ($W_{el} = -k x^2 / 2$) durante a deformação e **motor** ($W_{el} = +k x^2 / 2$) durante o retorno à posição relaxada de equilíbrio.
- **Energia Potencial Elástica:** A energia acumulada na configuração espacial da mola deformada é dada por $E_{pel} = \frac{k \cdot x^2}{2}$, expressa em Joules ($\text{J}$).
- **Decomposição Poligonal:** Para forças descritas por perfis lineares por partes, o trabalho total é calculado subdividindo o diagrama em retângulos, triângulos e trapézios e somando algebricamente suas respectivas áreas.
- **Próximo Tópico Relacionado:** Consulte o estudo sobre a conservação de energia e campos conservativos em [fis1-c14-obj3-teorema-trabalho-energia-cinetica.md](./fis1-c14-obj3-teorema-trabalho-energia-cinetica.md).

*(Nota de Integração: Usado para respostas curtas e futuras sessões de revisão no app)*

---

## Referências

- BRASIL. Ministério da Educação. Base Nacional Comum Curricular: Educação é a Base. Brasília: MEC, 2018.
- HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. Fundamentos de Física: Mecânica. 10. ed. Rio de Janeiro: LTC, 2016. v. 1.
- NUSSENZVEIG, Herch Moysés. Curso de Física Básica: Mecânica. 5. ed. São Paulo: Blucher, 2013. v. 1.
- RAMALHO JÚNIOR, Francisco; FERRARO, Nicolau Gilberto; TOLEDO, Paulo Antônio de. Os Fundamentos da Física: Mecânica. 10. ed. São Paulo: Moderna, 2014. v. 1.
- SEARS, Francis W.; ZEMANSKY, Mark W.; YOUNG, Hugh D.; FREEDMAN, Roger A. Física I: Mecânica. 14. ed. São Paulo: Pearson Education do Brasil, 2016. v. 1.
- TIPLER, Paul A.; MOSCA, Gene. Física para Cientistas e Engenheiros: Mecânica, Oscilações e Ondas, Termodinâmica. 6. ed. Rio de Janeiro: LTC, 2009. v. 1.

---
> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`fis1-c14-obj2-trabalho-forca-variavel-exercicios.md`) utilizando a skill **Exercise Creator**.

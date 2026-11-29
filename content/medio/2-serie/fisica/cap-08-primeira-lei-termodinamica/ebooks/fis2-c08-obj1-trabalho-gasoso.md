---
série: "2ª Série"
disciplina: "Física"
unidade_temática: "Termodinâmica"
objeto_de_conhecimento: "Trabalho em Transformações Gasosas"
habilidades: "EM13CNT101, EM13CNT102, EM13CNT106"
pré-requisitos: "Gases Perfeitos, Equação de Clapeyron e Transformações Gasosas"
nível_dificuldade: "Intermediário"
tempo_estimado_de_leitura: "35 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Trabalho Termodinâmico", "Transformação Gasosa", "Pressão e Volume", "Diagrama P-V", "Expansão Gasosa", "Compressão Gasosa", "Transformação Isobárica", "Transformação Cíclica"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC); HALLIDAY, D.; RESNICK, R.; WALKER, J. Fundamentos de Física, v. 2, 2016; SEARS, F. W.; ZEMANSKY, M. W.; YOUNG, H. D.; FREEDMAN, R. A. Física II: Termodinâmica e Ondas, 2016; RAMALHO, F.; FERRARO, N. G.; TOLEDO, P. A. Os Fundamentos da Física, v. 2, 2016."
---

# Trabalho em Transformações Gasosas

## Conceitos

### 1. Definição Mecânica e Termodinâmica de Trabalho em Fluidos
Na mecânica clássica newtoniana, o trabalho mecânico ($\tau$ ou $W$) é formalmente definido como a medida quantitativa da energia transferida a um corpo mediante a aplicação contínua de uma força resultante ao longo de um determinado deslocamento espacial (Halliday et al., 2016, p. 210). Para uma força constante $\vec{F}$ atuando paralelamente ao vetor deslocamento $\Delta \vec{x}$, a grandeza escalar trabalho expressa-se matematicamente pelo produto escalar elementar:
$$\tau = F \cdot \Delta x \cdot \cos\theta$$
onde $\theta$ representa o ângulo formado entre o vetor força e o vetor deslocamento linear. Quando a força e o deslocamento possuem a mesma direção e sentido ($\theta = 0^\circ$), obtém-se $\tau = F \cdot \Delta x$.

Ao transpor essa formulação essencial para o estudo dos sistemas termodinâmicos, particularmente no contexto dos gases ideais confinados em recipientes dotados de fronteiras móveis, a descrição mecanicista pontual cede lugar a uma modelagem contínua baseada em grandezas de estado macroscópicas: **pressão ($p$)** e **volume ($V$)** (Sears et al., 2016, p. 195). Os gases são compostos por um número colossal de partículas microscópicas (da ordem do número de Avogadro, $N_A \approx 6,022 \times 10^{23} \text{ mol}^{-1}$) em constante movimento caótico e desordenado, colidindo elasticamente entre si e contra as paredes internas do envoltório que as delimita. 

A ação coletiva dessas incontáveis colisões moleculares por unidade de tempo e de superfície manifesta-se macroscòpicamente como a pressão termodinâmica exercida pelo gás. Se uma das paredes do recipiente for constituída por um êmbolo (pistão) móvel de área transversal $A$, perfeitamente ajustado e capaz de deslizar sem atrito ao longo do eixo longitudinal do cilindro, o gás em expansão ou em compressão exercerá uma força mecânica macroscopicamente mensurável sobre essa fronteira móvel. A intensidade dessa força é obtida diretamente pela definição hidrostática fundamental da pressão:
$$p = \frac{F}{A} \implies F = p \cdot A$$

Portanto, o estudo do trabalho em transformações gasosas analisa precisamente como a energia associada à pressão interna e à variação volumétrica de um fluido é convertida em trabalho mecânico útil transferido para a vizinhança externa, ou, reciprocamente, como forças mecânicas externas realizam trabalho sobre o gás para comprimi-lo e alterar seu estado termodinâmico (Tipler e Mosca, 2009, p. 615).

### 2. Dedução Matemática do Trabalho em uma Transformação Isobárica
Considere um sistema termodinâmico fechado composto por uma massa fixa de gás ideal contida no interior de um cilindro rígido provido de um êmbolo móvel de seção transversal de área $A$. Suponha que o gás se encontre inicialmente em equilíbrio térmico e mecânico, ocupando um volume inicial $V_1$ sob uma pressão constante $p$.

Ao fornecer calor ao sistema de maneira controlada, o gás sofre uma expansão lenta, elevando o êmbolo por um deslocamento retilíneo $\Delta x = x_2 - x_1$, de tal modo que o sistema passe por estados sucessivos de quase-equilíbrio mecânico mantendo sua pressão inalterada ($p = \text{constante}$). Essa transformação sob pressão invariável é classificada como uma **transformação isobárica** (Ramalho et al., 2016, p. 142).

A força média exercida pelo gás contra a face interna do êmbolo atua perpendicularmente à superfície deste e aponta no mesmo sentido do deslocamento do êmbolo ($\theta = 0^\circ \implies \cos 0^\circ = 1$). Substituindo a expressão da força mecânica exercida pelo gás ($F = p \cdot A$) na definição de trabalho da mecânica clássica, obtém-se:
$$\tau = F \cdot \Delta x = (p \cdot A) \cdot \Delta x$$

Pela geometria espacial do cilindro, o produto entre a área transversal do êmbolo ($A$) e o deslocamento linear percorrido por ele ($\Delta x$) corresponde rigorosamente à variação do volume interno ocupado pelo gás durante a expansão:
$$\Delta V = V_2 - V_1 = A \cdot \Delta x$$

Substituindo $\Delta V = A \cdot \Delta x$ na expressão do trabalho mecânico, deduz-se a fórmula fundamental do trabalho em transformações isobáricas:
$$\tau = p \cdot \Delta V = p \cdot (V_2 - V_1)$$

Essa equação estabelece com nitidez que, em regime isobárico, o trabalho mecânico trocado depende exclusivamente do valor da pressão constante e da magnitude da alteração volumétrica do sistema gasoso (Nussenzveig, 2014, p. 205).

#### Unidades de Medida no Sistema Internacional (SI) e Fatores de Conversão
No Sistema Internacional de Unidades (SI):
- A **pressão ($p$)** é medida em Pascals ($\text{Pa}$), onde $1 \text{ Pa} = 1 \text{ N/m}^2$.
- O **volume ($V$)** é medido em metros cúbicos ($\text{m}^3$).
- O **trabalho ($\tau$)** resulta no produto de Pascals por metros cúbicos:
$$[\tau] = [\text{Pa}] \cdot [\text{m}^3] = \left(\frac{\text{N}}{\text{m}^2}\right) \cdot \text{m}^3 = \text{N} \cdot \text{m} = \text{Joule (J)}$$

Na prática laboratorial e em enunciados didáticos, é extremamente comum o emprego de unidades técnicas tradicionais, tais como atmosferas ($\text{atm}$) para pressão e litros ($\text{L}$) para volume. O estudante do Ensino Médio deve dominar com rigor as conversões para o SI (Brasil, 2018, p. 556):
- $1 \text{ atm} \approx 1,013 \times 10^5 \text{ Pa} \approx 10^5 \text{ Pa}$ (frequentemente aproximado como $1,0 \times 10^5 \text{ Pa}$ para simplificação algébrica).
- $1 \text{ bar} = 10^5 \text{ Pa} = 100 \text{ kPa}$.
- $1 \text{ L} = 1 \text{ dm}^3 = 10^{-3} \text{ m}^3$.
- $1 \text{ m}^3 = 1.000 \text{ L} = 10^6 \text{ cm}^3$.

Quando a pressão é informada em atmosferas e o volume em litros, o produto direto $p \cdot \Delta V$ resulta na unidade composta **atmosfera-litro ($\text{atm} \cdot \text{L}$)**. A conversão de atmosfera-litro para Joules efetua-se diretamente por:
$$1 \text{ atm} \cdot \text{L} = (1,013 \times 10^5 \text{ N/m}^2) \cdot (10^{-3} \text{ m}^3) = 101,3 \text{ J}$$
Adotando a aproximação $1 \text{ atm} \approx 10^5 \text{ Pa}$, tem-se:
$$1 \text{ atm} \cdot \text{L} \approx 100 \text{ J}$$

#### Formulação em Função da Temperatura (Equação de Clapeyron)
Para um gás que segue estritamente o modelo do gás ideal, o estado macroscópico obedece à equação de estado de Clapeyron:
$$p \cdot V = n \cdot R \cdot T$$
onde $n$ é a quantidade de matéria (em mols), $R$ é a constante universal dos gases perfeitos ($R \approx 8,314 \text{ J/(mol}\cdot\text{K)}$ ou $R \approx 0,082 \text{ atm}\cdot\text{L/(mol}\cdot\text{K)}$) e $T$ é a temperatura termodinâmica absoluta medida obrigatoriamente na escala Kelvin.

Em uma transformação isobárica ($p = \text{constante}$), aplicando a relação aos estados inicial e final, temos:
$$p \cdot V_1 = n \cdot R \cdot T_1 \quad \text{e} \quad p \cdot V_2 = n \cdot R \cdot T_2$$
Subtraindo a primeira equação da segunda:
$$p \cdot (V_2 - V_1) = n \cdot R \cdot (T_2 - T_1) \implies p \cdot \Delta V = n \cdot R \cdot \Delta T$$
Portanto, o trabalho mecânico em uma transformação isobárica pode ser expresso diretamente em termos da variação de temperatura do gás:
$$\tau = n \cdot R \cdot \Delta T$$
Essa formulação alternativa revela com elegância que o trabalho realizado por um gás ideal sob pressão constante é diretamente proporcional à elevação de sua temperatura termodinâmica (Hewitt, 2015, p. 320).

### 3. Convenção Universal de Sinais e Interpretação Física da Energia Transferida
O sinal algébrico atribuído à grandeza trabalho na termodinâmica clássica possui significado físico crucial, determinando o fluxo vetorial de energia mecânica trocada entre o sistema gasoso e o universo que o circunda (meio externo ou vizinhança).

Na convenção padrão da física adotada amplamente nos vestibulares e no Exame Nacional do Ensino Médio (ENEM), fundamentada na perspectiva do sistema gasoso:

```
                  +-------------------------+
                  |         SISTEMA         |
                  |          (GÁS)          |
                  +-------------------------+
                     /                   \
      Expansão:     /                     \     Compressão:
      O gás realiza/                       \    O meio externo realiza
      trabalho    /                         \   trabalho sobre o gás
                 v                           v
     [ τ > 0 (Trabalho Motor) ]     [ τ < 0 (Trabalho Resistente) ]
     O gás cede energia mecânica    O gás recebe energia mecânica
     para o meio externo            do meio externo
```

#### A. Expansão Gasosa ($V_2 > V_1 \implies \Delta V > 0 \implies \tau > 0$)
Quando o volume final ocupado pelo gás é estritamente superior ao volume inicial, o êmbolo desloca-se no sentido de afastamento em relação ao interior da câmara. As moléculas do gás colidem contra a superfície móvel que se afasta, transferindo parte de seu momento linear macroscópico para o pistão. Diz-se formalmente que **o gás realiza trabalho sobre o meio externo**. Esse trabalho é positivo ($\tau > 0$) e é denominado **trabalho motor**. A realização desse trabalho representa uma drenagem de energia do gás para as vizinhanças sob a forma mecânica.

#### B. Compressão Gasosa ($V_2 < V_1 \implies \Delta V < 0 \implies \tau < 0$)
Quando forças exercidas pelo meio exterior forçam o êmbolo para o interior do cilindro, diminuindo o espaço acessível às moléculas gasosas, o volume final torna-se inferior ao volume inicial. O deslocamento do êmbolo ocorre em sentido oposto ao da força de pressão interna que o gás exerce contra ele. Diz-se que **o meio externo realiza trabalho sobre o gás** (ou, equivalentemente, que o trabalho realizado pelo gás é negativo). Esse trabalho é denominado **trabalho resistente** ($\tau < 0$). Sob essa condição, o gás recebe energia mecânica externa, que é injetada no sistema através do deslocamento forçado de sua fronteira.

#### C. Transformação Isocórica ou Isométrica ($V_2 = V_1 \implies \Delta V = 0 \implies \tau = 0$)
Se as paredes do recipiente forem absolutamente rígidas e o êmbolo mantiver-se perfeitamente travado ou imóvel, o sistema gasoso não experimentará alteração em sua geometria volumétrica ($\Delta V = 0$). Embora a pressão e a temperatura possam sofrer variações intensas (como no aquecimento de uma panela de pressão lacrada), a fronteira do sistema não sofre deslocamento espacial macroscópico ($\Delta x = 0$). Consequentemente, o trabalho mecânico em qualquer transformação isovolumétrica é rigorosamente nulo:
$$\tau_{\text{isocórica}} = 0$$
Não há transferência de energia sob a forma de trabalho mecânico quando não há variação de volume (Halliday et al., 2016, p. 212).

### 4. Análise Gráfica e Interpretação Geométrica no Diagrama Pressão versus Volume (P x V)
Nas situações reais de interesse da engenharia e da termodinâmica, a pressão de um gás raramente permanece estritamente constante durante uma transformação. Quando a pressão varia continuamente à medida que o volume se altera, a expressão algébrica elementar $\tau = p \cdot \Delta V$ perde sua validade direta, visto que não existe um único valor escalar constante de $p$ para ser multiplicado pela variação de volume $\Delta V$.

Para superar essa limitação sem recorrer aos formalismos avançados do cálculo diferencial e integral universitário, a termodinâmica utiliza uma poderosa propriedade geométrica no **Diagrama de Clapeyron (gráfico Pressão versus Volume, $P \times V$)**.

#### O Princípio da Equivalência Numérica de Área
Imagine que dividimos uma transformação qualquer em uma sequência de centenas de variações volumétricas microscópicas $\Delta V_i$, tão diminutas que a pressão $p_i$ em cada intervalo possa ser considerada aproximadamente constante. O trabalho total seria a soma das áreas de incontáveis retângulos estreitos justapostos de altura $p_i$ e largura $\Delta V_i$. 

Ao estender esse raciocínio para o contínuo, estabelece-se a regra de ouro da termodinâmica geométrica: em qualquer diagrama cartesiano onde a **pressão ($p$)** é representada no eixo das ordenadas (eixo vertical) e o **volume ($V$)** no eixo das abscissas (eixo horizontal), o valor do trabalho termodinâmico trocado entre o estado inicial e o estado final é **numericamente igual à área plana ($\text{Área}$)** da região delimitada pela curva da transformação, pelo eixo horizontal dos volumes e pelas retas verticais correspondentes aos volumes inicial ($V_1$) e final ($V_2$) (Sears et al., 2016, p. 198):
$$\tau \stackrel{N}{=} \text{Área}_{P \times V}$$

O símbolo $\stackrel{N}{=}$ empregado na notação científica indica uma "igualdade numérica". Essa distinção é indispensável porque uma área geométrica desenhada no papel possui unidade de comprimento ao quadrado ($\text{cm}^2$ ou $\text{m}^2$), ao passo que a grandeza física trabalho possui dimensão física de energia, cuja unidade no SI é o Joule ($\text{J} = \text{Pa} \cdot \text{m}^3$). A equivalência é estritamente de magnitude numérica, desde que as grandezas nos eixos estejam expressas nas unidades coerentes do Sistema Internacional.

#### Sentido da Trajetória Gráfica e Atribuição do Sinal
A área sob uma curva em um plano bidimensional é intrinsecamente um valor geométrico positivo. O sinal físico do trabalho deve ser atribuído conscientemente pelo analista através da observação do **sentido da flecha** que indica a evolução temporal da transformação sobre a curva:
1. **Trajetória orientada para a direita (Expansão, $V_2 > V_1$):** O volume aumenta ao longo do processo. O trabalho realizado pelo gás é positivo:
$$\tau = + |\text{Área}|$$
2. **Trajetória orientada para a esquerda (Compressão, $V_2 < V_1$):** O volume diminui ao longo do processo. O trabalho realizado pelo gás é negativo (ou o meio externo realiza trabalho sobre o gás):
$$\tau = - |\text{Área}|$$

### 5. O Trabalho nas Principais Transformações Termodinâmicas Particulares

Para consolidar a aplicação teórica, analisa-se como o cálculo do trabalho se comporta geometricamente nas transformações fundamentais:

#### A. Transformação Isobárica ($p = \text{constante}$)
- **Forma Gráfica:** Reta horizontal paralela ao eixo dos volumes.
- **Área Geométrica:** Retângulo perfeito de base $\Delta V = |V_2 - V_1|$ e altura $p$.
- **Cálculo:** $\text{Área} = \text{base} \cdot \text{altura} = p \cdot |V_2 - V_1|$.
- **Resultado:** $\tau = p \cdot (V_2 - V_1)$.

#### B. Transformação Isocórica ($V = \text{constante}$)
- **Forma Gráfica:** Segmento de reta vertical perpendicular ao eixo dos volumes.
- **Área Geométrica:** Linha unidimensional sem espessura (largura da base nula, $\Delta V = 0$).
- **Resultado:** $\text{Área} = 0 \implies \tau = 0$.

#### C. Transformação com Variação Linear de Pressão (Curva Retilínea Inclinada)
- **Forma Gráfica:** Segmento retilíneo oblíquo conectando o estado $(p_1, V_1)$ ao estado $(p_2, V_2)$.
- **Área Geométrica:** Trapézio retângulo apoiado sobre o eixo dos volumes, com base menor $b = \min(p_1, p_2)$, base maior $B = \max(p_1, p_2)$ e altura $h = |V_2 - V_1|$.
- **Cálculo:** Pela fórmula da geometria euclidiana plana para a área do trapézio:
$$\text{Área} = \frac{(B + b) \cdot h}{2} = \frac{(p_1 + p_2) \cdot |V_2 - V_1|}{2}$$
- **Resultado:**
  - Se for expansão ($V_2 > V_1$): $\tau = +\frac{(p_1 + p_2) \cdot (V_2 - V_1)}{2}$.
  - Se for compressão ($V_2 < V_1$): $\tau = -\frac{(p_1 + p_2) \cdot (V_1 - V_2)}{2}$.
Essa relação equivale a multiplicar a variação volumétrica pela **pressão média aritmética** do processo: $p_{\text{méd}} = \frac{p_1 + p_2}{2}$.

#### D. Transformação Isotérmica ($T = \text{constante}$)
Em uma transformação em que a temperatura do gás ideal permanece rigorosamente constante, a lei de Boyle-Mariotte assegura que o produto da pressão pelo volume é invariável:
$$p \cdot V = \text{constante} \implies p = \frac{n \cdot R \cdot T}{V}$$
No plano $P \times V$, essa relação produz uma curva assintótica decrescente conhecida como **ramo de hipérbole equilátera** ou **isoterma**. Durante uma expansão isotérmica, a pressão decresce à medida que o volume se expande. A área sob essa hipérbole é menor do que a área de um retângulo isobárico que partisse da pressão inicial máxima, porém maior do que a de um retângulo que operasse na pressão final mínima. No Ensino Médio, o valor numérico dessa área curva é fornecido explicitamente nas questões ou determinado por aproximações gráficas de malha quadriculada.

#### E. Transformação Adiabática ($Q = 0$)
Em uma transformação adiabática, o sistema gasoso não troca nenhuma quantidade de calor com o meio externo ($Q = 0$), o que ocorre quando o cilindro possui isolamento térmico perfeito ou quando o processo se desenvolve com extrema rapidez (como na expansão abrupta de gases em motores de explosão).
No diagrama $P \times V$, a curva adiabática é também decrescente, contudo apresenta uma inclinação sensivelmente mais acentuada do que a isoterma que passa pelo mesmo ponto. Na expansão adiabática, o gás realiza trabalho positivo ($\tau > 0$) e, como não recebe calor, sua energia interna decresce, provocando um resfriamento da substância. Na compressão adiabática, o trabalho realizado sobre o gás ($\tau < 0$) converte-se integralmente em aumento de sua energia interna, provocando aquecimento acentuado.

### 6. Trabalho em Transformações Cíclicas (Ciclos Termodinâmicos)
Uma **transformação cíclica** (ou simplesmente **ciclo termodinâmico**) consiste em uma sequência fechada e encadeada de processos termodinâmicos que conduz o gás por diferentes estados intermediários de pressão, volume e temperatura, retornando-o ao término do ciclo exatamente ao seu estado termodinâmico primitivo (Ramalho et al., 2016, p. 150). 

Como as variáveis de estado inicial e final coincidem perfeitamente ao final de um ciclo completo ($p_f = p_i$, $V_f = V_i$ e $T_f = T_i$), a variação de qualquer função de estado ao longo de um ciclo é estritamente nula:
$$\Delta U_{\text{ciclo}} = 0 \quad \text{e} \quad \Delta T_{\text{ciclo}} = 0$$

No entanto, o **trabalho líquido total** trocado no ciclo ($\tau_{\text{ciclo}}$) **não é nulo**. 

#### O Teorema da Área Interna do Ciclo
No diagrama $P \times V$, uma transformação cíclica fecha uma figura geométrica fechada (delimitando uma área interior). O ciclo pode ser decomposto analiticamente em duas etapas principais:
1. Uma etapa de expansão (porção superior do ciclo ou trajeto com aumento de volume), onde o trabalho realizado pelo gás é positivo ($\tau_{\text{exp}} > 0$), correspondendo a toda a área situada abaixo da trajetória superior até o eixo horizontal.
2. Uma etapa de compressão (porção inferior do ciclo ou trajeto com redução de volume), onde o trabalho é negativo ($\tau_{\text{comp}} < 0$), correspondendo a toda a área situada abaixo da trajetória inferior até o eixo horizontal.

O trabalho líquido resultante em uma volta completa do ciclo é a soma algébrica dos trabalhos individuais:
$$\tau_{\text{ciclo}} = \tau_{\text{exp}} + \tau_{\text{comp}}$$

Geometricamente, a subtração dessas duas regiões resulta na conclusão teórica: **o trabalho líquido total realizado em uma transformação cíclica é numericamente igual à área plana interna delimitada pela curva fechada do ciclo no diagrama $P \times V$** (Tipler e Mosca, 2009, p. 620):
$$\tau_{\text{ciclo}} \stackrel{N}{=} \text{Área interna do ciclo}$$

#### O Critério do Sentido de Percurso do Ciclo
O sinal algébrico do trabalho líquido do ciclo depende unicamente do sentido em que o ciclo é percorrido no diagrama $P \times V$:

```
    CICLO HORÁRIO (MÁQUINA TÉRMICA)          CICLO ANTI-HORÁRIO (FRIGORÍFICO)
               P ^                                       P ^
                 |    ----->                               |    <-----
                 |   /      \                              |   /      \
                 |  |  τ > 0 |                             |  |  τ < 0 |
                 |   \      /                              |   \      /
                 |    <-----                               |    ----->
                 +-------------> V                         +-------------> V
         Trabalho líquido positivo                 Trabalho líquido negativo
         Gás produz trabalho útil                  Meio externo fornece trabalho
```

- **Sentido Horário (Ciclos Motores / Máquinas Térmicas):**
  A trajetória de expansão ocorre em patamares de pressão superiores aos da trajetória de compressão. Como a pressão média na ida é maior do que na volta, a área positiva da expansão supera em módulo a área negativa da compressão:
  $$|\tau_{\text{exp}}| > |\tau_{\text{comp}}| \implies \tau_{\text{ciclo}} > 0$$
  O ciclo opera como um **motor térmico**, convertendo calor recebido em trabalho mecânico líquido fornecido para as vizinhanças. É o princípio operacional dos motores automotivos, usinas termoelétricas e turbinas a vapor.

- **Sentido Anti-horário (Ciclos Frigoríficos / Bombas de Calor):**
  A trajetória de compressão é executada sob patamares de pressão mais elevados do que a trajetória de expansão. Consequentemente, o trabalho resistente necessário para comprimir o fluido é superior ao trabalho motor recuperado na expansão:
  $$|\tau_{\text{comp}}| > |\tau_{\text{exp}}| \implies \tau_{\text{ciclo}} < 0$$
  O ciclo opera consumindo trabalho mecânico líquido fornecido por uma fonte externa (como o motor elétrico de um compressor) para forçar o fluxo de calor de uma fonte fria para uma fonte quente. É o princípio dos refrigeradores domésticos e aparelhos de ar-condicionado.

### 7. Dependência do Caminho e a Natureza do Trabalho como Função de Linha
Uma das lições mais profundas da termodinâmica reside na distinção entre **funções de estado** e **funções de processo (ou de linha)**.

Grandezas como pressão ($p$), volume ($V$), temperatura ($T$) e energia interna ($U$) são funções de estado: dependem unicamente da configuração instantânea de equilíbrio em que o sistema se encontra. Se um gás passa de um estado inicial $A$ para um estado final $B$, a variação da energia interna $\Delta U = U_B - U_A$ é rigorosamente a mesma, independentemente do caminho percorrido entre $A$ e $B$ (Sears et al., 2016, p. 202).

O **trabalho ($\tau$)**, ao contrário, **não é uma função de estado**. O trabalho mecânico é uma energia em trânsito que depende intrinsecamente da trajetória termodinâmica percorrida no diagrama $P \times V$. 

Se levarmos um sistema de um mesmo ponto $A(p_A, V_A)$ até um mesmo ponto $B(p_B, V_B)$ por meio de três caminhos termodinâmicos distintos:
- **Caminho I:** Expansão isobárica em alta pressão seguida de despressurização isocórica. A área sob o gráfico é ampla, gerando elevado trabalho mecânico.
- **Caminho II:** Expansão com variação linear direta de pressão e volume. A área sob o gráfico é intermediária (formato de trapézio).
- **Caminho III:** Despressurização isocórica inicial até baixa pressão seguida de expansão isobárica. A área sob o gráfico é reduzida, produzindo diminuto trabalho mecânico.

Embora os estados inicial e final sejam perfeitamente idênticos nos três casos, as áreas planas projetadas sob cada curva são nitidamente desiguais:
$$\tau_{\text{Caminho I}} \neq \tau_{\text{Caminho II}} \neq \tau_{\text{Caminho III}}$$

Essa constatação conceitual impede categoricamente o uso de expressões como "trabalho inicial" ou "trabalho final" de um gás. Um corpo ou sistema termodinâmico **não possui trabalho armazenado**; o trabalho somente existe e se manifesta dinamicamente enquanto a transformação estiver em curso através da movimentação das fronteiras do sistema (Nussenzveig, 2014, p. 210).

---

## Exemplos (Na Prática)

Para fundamentar as habilidades de cálculo e resolução gráfica exigidas pelas matrizes do ENEM e vestibulares, apresentam-se a seguir situações-problema modeladas com riqueza de detalhes e resoluções completas passo a passo.

### Exemplo 1: Expansão Isobárica e Trabalho Mecânico com Êmbolo Ponderal
**Enunciado da Situação-Problema:**  
Um recipiente cilíndrico vertical perfeitamente isolado em suas laterais contém uma massa fixa de gás ideal confinada sob um êmbolo móvel sem atrito de área transversal $A = 200 \text{ cm}^2$ e massa $M = 40 \text{ kg}$. O sistema está exposto à pressão atmosférica local $p_{\text{atm}} = 1,0 \times 10^5 \text{ Pa}$. A aceleração da gravidade local vale $g = 10 \text{ m/s}^2$. 
Inicialmente, o gás ocupa um volume de $V_1 = 4,0 \text{ L}$ a uma temperatura $T_1 = 300 \text{ K}$. O gás recebe calor de uma fonte térmica externa de maneira lenta e controlada, expandindo-se sob pressão constante até que seu volume atinja $V_2 = 10,0 \text{ L}$.
Determine:
a) A pressão total $p$ exercida sobre o gás durante a transformação.  
b) A variação volumétrica $\Delta V$ expressa em unidades do Sistema Internacional ($\text{m}^3$).  
c) O trabalho mecânico $\tau$ realizado pelo gás durante a expansão isobárica.  
d) A nova temperatura de equilíbrio $T_2$ atingida pelo gás ao final da transformação.

**Resolução Detalhada Passo a Passo:**

- **Etapa 1: Determinação da pressão total atuante sobre o gás**  
  O êmbolo está em equilíbrio mecânico vertical. A pressão total interna exercida pelo gás para sustentar o êmbolo deve equilibrar a pressão atmosférica superior somada à pressão hidromecânica decorrente do próprio peso do êmbolo:
  $$p = p_{\text{atm}} + p_{\text{êmbolo}} = p_{\text{atm}} + \frac{P_{\text{peso}}}{A} = p_{\text{atm}} + \frac{M \cdot g}{A}$$
  Antes de operar numericamente, converte-se a área da seção transversal de centímetros quadrados para metros quadrados no SI:
  $$A = 200 \text{ cm}^2 = 200 \times 10^{-4} \text{ m}^2 = 2,0 \times 10^{-2} \text{ m}^2$$
  Calculando a pressão exercida pelo peso do êmbolo:
  $$p_{\text{êmbolo}} = \frac{40 \text{ kg} \cdot 10 \text{ m/s}^2}{2,0 \times 10^{-2} \text{ m}^2} = \frac{400 \text{ N}}{0,02 \text{ m}^2} = 20.000 \text{ Pa} = 0,2 \times 10^5 \text{ Pa}$$
  Somando à pressão atmosférica:
  $$p = 1,0 \times 10^5 \text{ Pa} + 0,2 \times 10^5 \text{ Pa} = 1,2 \times 10^5 \text{ Pa}$$
  Como o peso do êmbolo e a pressão atmosférica são constantes ao longo do movimento, a pressão total do gás permanece fixada em $p = 1,2 \times 10^5 \text{ Pa}$ durante toda a expansão.

- **Etapa 2: Conversão da variação de volume para o Sistema Internacional**  
  Os volumes inicial e final foram expressos em litros. Calculando a variação volumétrica:
  $$\Delta V = V_2 - V_1 = 10,0 \text{ L} - 4,0 \text{ L} = 6,0 \text{ L}$$
  Convertendo litros para metros cúbicos ($1 \text{ L} = 10^{-3} \text{ m}^3$):
  $$\Delta V = 6,0 \times 10^{-3} \text{ m}^3$$

- **Etapa 3: Cálculo do trabalho realizado pelo gás**  
  Tratando-se de uma transformação isobárica legítima, aplica-se a relação fundamental:
  $$\tau = p \cdot \Delta V$$
  Substituindo os valores em unidades do SI:
  $$\tau = (1,2 \times 10^5 \text{ Pa}) \cdot (6,0 \times 10^{-3} \text{ m}^3)$$
  $$\tau = 1,2 \times 6,0 \times 10^{5 - 3} = 7,2 \times 10^2 \text{ J} = 720 \text{ J}$$
  Como o volume expandiu ($\Delta V > 0$), o trabalho é motor e positivo: $\tau = +720 \text{ J}$. O gás transferiu $720 \text{ Joules}$ de energia mecânica para levantar o êmbolo e deslocar a atmosfera superior.

- **Etapa 4: Determinação da temperatura final ($T_2$)**  
  Em transformações isobáricas de uma massa fixa de gás ideal, a lei de Charles e Gay-Lussac estabelece que o volume é diretamente proporcional à temperatura termodinâmica absoluta:
  $$\frac{V_1}{T_1} = \frac{V_2}{T_2}$$
  Substituindo os valores conhecidos:
  $$\frac{4,0 \text{ L}}{300 \text{ K}} = \frac{10,0 \text{ L}}{T_2}$$
  Multiplicando em cruz:
  $$4,0 \cdot T_2 = 10,0 \cdot 300 \implies 4,0 \cdot T_2 = 3.000 \implies T_2 = \frac{3.000}{4,0} = 750 \text{ K}$$
  A temperatura do gás aumentou em $\Delta T = 750 - 300 = 450 \text{ K}$, justificando a expansão volumétrica sob pressão mantida constante.

---

### Exemplo 2: Variação Linear de Pressão e Volume (Cálculo Geométrico Trapezoidal)
**Enunciado da Situação-Problema:**  
Certa quantidade de gás hélio passa por uma transformação termodinâmica que leva o sistema de um estado de equilíbrio inicial $A$ para um estado final $B$. No diagrama $P \times V$, o processo é representado por um segmento de reta contínuo conectando os pontos:
- Estado $A$: $p_A = 5,0 \times 10^5 \text{ Pa}$ e $V_A = 2,0 \times 10^{-3} \text{ m}^3$ ($2,0 \text{ L}$).
- Estado $B$: $p_B = 1,0 \times 10^5 \text{ Pa}$ e $V_B = 8,0 \times 10^{-3} \text{ m}^3$ ($8,0 \text{ L}$).
Pede-se:
a) Classificar a transformação quanto à variação de volume (expansão ou compressão).  
b) Esboçar analiticamente a figura geométrica sob a curva no diagrama $P \times V$ e calcular o trabalho mecânico $\tau_{AB}$ realizado pelo gás.  
c) Supondo que o gás retornasse do estado $B$ para o estado $A$ exatamente pela mesma reta do gráfico, qual seria o novo valor do trabalho $\tau_{BA}$?

**Resolução Detalhada Passo a Passo:**

- **Etapa 1: Classificação do processo termodinâmico**  
  O volume inicial é $V_A = 2,0 \times 10^{-3} \text{ m}^3$ e o volume final é $V_B = 8,0 \times 10^{-3} \text{ m}^3$. Como $V_B > V_A$, a transformação é uma **expansão**. Logo, o gás realiza trabalho sobre a vizinhança e o trabalho mecânico será positivamente assinalado ($\tau_{AB} > 0$). Note que, simultaneamente, a pressão interna do gás diminui de $5,0 \times 10^5 \text{ Pa}$ para $1,0 \times 10^5 \text{ Pa}$.

- **Etapa 2: Identificação da figura geométrica e cálculo de área**  
  No diagrama onde o eixo vertical é a pressão e o horizontal é o volume, a região delimitada pela reta que liga $A$ a $B$, pelas retas verticais $V = V_A$ e $V = V_B$, e pelo eixo horizontal $p = 0$ constitui um **trapézio retângulo**:
  - As duas bases paralelas são os segmentos verticais correspondentes às pressões:
    - Base maior: $B = p_A = 5,0 \times 10^5 \text{ Pa}$
    - Base menor: $b = p_B = 1,0 \times 10^5 \text{ Pa}$
  - A altura do trapézio corresponde à variação de volume projetada sobre o eixo horizontal:
    - Altura: $h = \Delta V = V_B - V_A = 8,0 \times 10^{-3} \text{ m}^3 - 2,0 \times 10^{-3} \text{ m}^3 = 6,0 \times 10^{-3} \text{ m}^3$

  Aplicando a fórmula da área do trapézio:
  $$\text{Área} = \frac{(B + b) \cdot h}{2} = \frac{(5,0 \times 10^5 \text{ Pa} + 1,0 \times 10^5 \text{ Pa}) \cdot (6,0 \times 10^{-3} \text{ m}^3)}{2}$$
  $$\text{Área} = \frac{(6,0 \times 10^5 \text{ Pa}) \cdot (6,0 \times 10^{-3} \text{ m}^3)}{2} = \frac{36 \times 10^2}{2} = 18 \times 10^2 = 1.800 \text{ J}$$

  Pelo princípio da equivalência numérica de áreas:
  $$\tau_{AB} \stackrel{N}{=} +\text{Área} = +1.800 \text{ J}$$
  O gás realizou um trabalho motor de $1.800 \text{ Joules}$ durante a expansão linear de $A$ para $B$.

- **Etapa 3: Análise do processo inverso ($B \to A$)**  
  Se a transformação percorrer o sentido oposto, partindo do estado $B$ e retornando ao estado $A$ ao longo da mesma trajetória retilínea, a área geométrica sob a curva permanecerá rigorosamente idêntica em módulo ($\text{Área} = 1.800 \text{ J}$). Todavia, a evolução física caracterizará uma **compressão**, pois o volume final será menor que o volume inicial ($V_A < V_B \implies \Delta V = -6,0 \times 10^{-3} \text{ m}^3$).  
  Portanto, atribui-se o sinal negativo ao trabalho:
  $$\tau_{BA} = -1.800 \text{ J}$$
  Nesse retorno, o meio externo precisaria fornecer e realizar $1.800 \text{ Joules}$ de trabalho mecânico resistente sobre o gás para recolocá-lo em seu estado inicial.

---

### Exemplo 3: Análise Completa de um Ciclo Termodinâmico Triangular (Sentido Horário)
**Enunciado da Situação-Problema:**  
Um gás ideal é submetido a um ciclo termodinâmico fechado composto por três transformações sucessivas $A \to B \to C \to A$, descrito no diagrama $P \times V$:
1. $A \to B$: Expansão isobárica sob pressão $p_A = p_B = 4,0 \times 10^5 \text{ Pa}$, com o volume variando de $V_A = 1,0 \times 10^{-3} \text{ m}^3$ até $V_B = 5,0 \times 10^{-3} \text{ m}^3$.
2. $B \to C$: Resfriamento isocórico a volume constante $V_B = V_C = 5,0 \times 10^{-3} \text{ m}^3$, com a pressão caindo de $p_B = 4,0 \times 10^5 \text{ Pa}$ até $p_C = 1,0 \times 10^5 \text{ Pa}$.
3. $C \to A$: Compressão linear retornando diretamente do estado $C(1,0 \times 10^5 \text{ Pa}, 5,0 \times 10^{-3} \text{ m}^3)$ ao estado inicial $A(4,0 \times 10^5 \text{ Pa}, 1,0 \times 10^{-3} \text{ m}^3)$.

Calcule:
a) O trabalho realizado em cada uma das três etapas individuais ($\tau_{AB}$, $\tau_{BC}$ e $\tau_{CA}$).  
b) O trabalho líquido total do ciclo ($\tau_{\text{ciclo}}$) mediante a soma algébrica das etapas.  
c) O trabalho líquido do ciclo calculando diretamente a área geométrica interna do triângulo delimitado no diagrama $P \times V$.  
d) O sentido do ciclo e sua função termodinâmica.

**Resolução Detalhada Passo a Passo:**

- **Etapa 1: Cálculo do trabalho em cada etapa individual**  
  - **Etapa $A \to B$ (Transformação Isobárica):**  
    A pressão é constante ($p = 4,0 \times 10^5 \text{ Pa}$) e ocorre expansão de $1,0 \times 10^{-3} \text{ m}^3$ para $5,0 \times 10^{-3} \text{ m}^3$:
    $$\tau_{AB} = p \cdot (V_B - V_A) = (4,0 \times 10^5 \text{ Pa}) \cdot (5,0 \times 10^{-3} \text{ m}^3 - 1,0 \times 10^{-3} \text{ m}^3)$$
    $$\tau_{AB} = (4,0 \times 10^5) \cdot (4,0 \times 10^{-3}) = 16 \times 10^2 \text{ J} = +1.600 \text{ J}$$

  - **Etapa $B \to C$ (Transformação Isocórica):**  
    O volume do recipiente permanece fixado em $V = 5,0 \times 10^{-3} \text{ m}^3$ ($\Delta V = 0$). Como não há deslocamento de fronteiras móveis:
    $$\tau_{BC} = 0 \text{ J}$$

  - **Etapa $C \to A$ (Compressão Linear - Área de Trapézio):**  
    O sistema parte de $C$ e vai para $A$. A trajetória no diagrama é uma reta oblíqua inclinada. A área total sob essa reta forma um trapézio de bases $p_C = 1,0 \times 10^5 \text{ Pa}$ e $p_A = 4,0 \times 10^5 \text{ Pa}$, com variação de volume de $5,0 \times 10^{-3} \text{ m}^3$ para $1,0 \times 10^{-3} \text{ m}^3$ (redução de $4,0 \times 10^{-3} \text{ m}^3$).  
    Como é uma compressão ($V_A < V_C$), o trabalho é obrigatoriamente negativo:
    $$\tau_{CA} = -\frac{(p_C + p_A) \cdot |V_A - V_C|}{2} = -\frac{(1,0 \times 10^5 + 4,0 \times 10^5) \cdot (4,0 \times 10^{-3})}{2}$$
    $$\tau_{CA} = -\frac{(5,0 \times 10^5) \cdot (4,0 \times 10^{-3})}{2} = -\frac{20 \times 10^2}{2} = -1.000 \text{ J}$$

- **Etapa 2: Soma algébrica dos trabalhos individuais**  
  O trabalho total do ciclo corresponde à soma escalar dos trabalhos em cada etapa:
  $$\tau_{\text{ciclo}} = \tau_{AB} + \tau_{BC} + \tau_{CA}$$
  $$\tau_{\text{ciclo}} = (+1.600 \text{ J}) + (0 \text{ J}) + (-1.000 \text{ J}) = +600 \text{ J}$$

- **Etapa 3: Cálculo direto pela área interna do triângulo**  
  A figura geométrica delimitada pelo ciclo no diagrama $P \times V$ é um triângulo retângulo:
  - Base do triângulo ($\Delta V$ no eixo horizontal):  
    $$\text{base} = V_B - V_A = 5,0 \times 10^{-3} \text{ m}^3 - 1,0 \times 10^{-3} \text{ m}^3 = 4,0 \times 10^{-3} \text{ m}^3$$
  - Altura do triângulo ($\Delta p$ no eixo vertical):  
    $$\text{altura} = p_A - p_C = 4,0 \times 10^5 \text{ Pa} - 1,0 \times 10^5 \text{ Pa} = 3,0 \times 10^5 \text{ Pa}$$
  
  Calculando a área interna do triângulo:
  $$\text{Área}_{\text{interna}} = \frac{\text{base} \cdot \text{altura}}{2} = \frac{(4,0 \times 10^{-3} \text{ m}^3) \cdot (3,0 \times 10^5 \text{ Pa})}{2}$$
  $$\text{Área}_{\text{interna}} = \frac{12 \times 10^2}{2} = 6 \times 10^2 \text{ J} = 600 \text{ J}$$

- **Etapa 4: Análise do sentido do ciclo**  
  Ao percorrer os vértices $A \to B \to C \to A$, verifica-se que o ciclo avança no **sentido horário** no plano $P \times V$. Conforme previsto pela teoria, um ciclo horário possui trabalho líquido positivo ($\tau_{\text{ciclo}} = +600 \text{ J}$), operando como um **motor térmico** capaz de converter energia térmica em $600 \text{ Joules}$ de trabalho mecânico líquido a cada revolução completa. Os dois métodos de cálculo coincidem com rigor absoluto.

---

### Exemplo 4: Ciclo Termodinâmico Retangular em Sentido Anti-horário (Refrigeração)
**Enunciado da Situação-Problema:**  
O fluido de trabalho em um protótipo de compressor frigorífico percorre um ciclo retangular fechado no sentido anti-horário $1 \to 2 \to 3 \to 4 \to 1$ definido pelos seguintes estados de equilíbrio:
- Estado 1: $p_1 = 2,0 \times 10^5 \text{ Pa}$; $V_1 = 2,0 \times 10^{-3} \text{ m}^3$.
- Estado 2: $p_2 = 2,0 \times 10^5 \text{ Pa}$; $V_2 = 7,0 \times 10^{-3} \text{ m}^3$.
- Estado 3: $p_3 = 6,0 \times 10^5 \text{ Pa}$; $V_3 = 7,0 \times 10^{-3} \text{ m}^3$.
- Estado 4: $p_4 = 6,0 \times 10^5 \text{ Pa}$; $V_4 = 2,0 \times 10^{-3} \text{ m}^3$.

Analise o ciclo e determine:
a) A natureza das transformações em cada trecho ($1 \to 2$, $2 \to 3$, $3 \to 4$ e $4 \to 1$).  
b) O trabalho líquido total realizado pelo gás ao completar um ciclo.  
c) O significado físico do sinal obtido para o trabalho no contexto de uma máquina frigorífica.

**Resolução Detalhada Passo a Passo:**

- **Etapa 1: Caracterização dos trechos**  
  - Trecho $1 \to 2$: A pressão permanece em $2,0 \times 10^5 \text{ Pa}$ enquanto o volume sobe de $2,0 \times 10^{-3} \text{ m}^3$ para $7,0 \times 10^{-3} \text{ m}^3$. Trata-se de uma **expansão isobárica em baixa pressão**.  
    $$\tau_{12} = p_1 \cdot (V_2 - V_1) = (2,0 \times 10^5) \cdot (7,0 \times 10^{-3} - 2,0 \times 10^{-3}) = (2,0 \times 10^5) \cdot (5,0 \times 10^{-3}) = +1.000 \text{ J}$$
  - Trecho $2 \to 3$: O volume permanece constante em $7,0 \times 10^{-3} \text{ m}^3$ enquanto a pressão sobe de $2,0 \times 10^5 \text{ Pa}$ para $6,0 \times 10^5 \text{ Pa}$. Trata-se de um **aquecimento isocórico**.  
    $$\tau_{23} = 0 \text{ J}$$
  - Trecho $3 \to 4$: A pressão permanece constante no patamar elevado de $6,0 \times 10^5 \text{ Pa}$ enquanto o volume é reduzido de $7,0 \times 10^{-3} \text{ m}^3$ para $2,0 \times 10^{-3} \text{ m}^3$. Trata-se de uma **compressão isobárica em alta pressão**.  
    $$\tau_{34} = p_3 \cdot (V_4 - V_3) = (6,0 \times 10^5) \cdot (2,0 \times 10^{-3} - 7,0 \times 10^{-3}) = (6,0 \times 10^5) \cdot (-5,0 \times 10^{-3}) = -3.000 \text{ J}$$
  - Trecho $4 \to 1$: O volume permanece fixo em $2,0 \times 10^{-3} \text{ m}^3$ enquanto a pressão decai de $6,0 \times 10^5 \text{ Pa}$ para $2,0 \times 10^5 \text{ Pa}$. Trata-se de uma **despressurização isocórica**.  
    $$\tau_{41} = 0 \text{ J}$$

- **Etapa 2: Cálculo do trabalho líquido total**  
  Somando os quatro trechos:
  $$\tau_{\text{ciclo}} = \tau_{12} + \tau_{23} + \tau_{34} + \tau_{41} = (+1.000 \text{ J}) + 0 + (-3.000 \text{ J}) + 0 = -2.000 \text{ J}$$

  Alternativamente, calculando pela área retangular interna do ciclo:
  - Base: $\Delta V = 7,0 \times 10^{-3} \text{ m}^3 - 2,0 \times 10^{-3} \text{ m}^3 = 5,0 \times 10^{-3} \text{ m}^3$
  - Altura: $\Delta p = 6,0 \times 10^5 \text{ Pa} - 2,0 \times 10^5 \text{ Pa} = 4,0 \times 10^5 \text{ Pa}$
  $$\text{Área}_{\text{retângulo}} = \text{base} \cdot \text{altura} = (5,0 \times 10^{-3} \text{ m}^3) \cdot (4,0 \times 10^5 \text{ Pa}) = 2.000 \text{ J}$$
  Como o percurso $1 \to 2 \to 3 \to 4 \to 1$ dá-se no **sentido anti-horário**, atribui-se o sinal negativo:
  $$\tau_{\text{ciclo}} = -2.000 \text{ J}$$

- **Etapa 3: Significado físico no ciclo de refrigeração**  
  O trabalho líquido negativo ($\tau_{\text{ciclo}} = -2.000 \text{ J}$) indica que o sistema não gera trabalho útil; ao contrário, o gás requer a injeção contínua de $2.000 \text{ Joules}$ de trabalho mecânico externo a cada ciclo (fornecido, por exemplo, por um motor elétrico acoplado ao compressor mecânico). Esse aporte de trabalho é o preço físico mandatário imposto pela Segunda Lei da Termodinâmica para forçar o calor a fluir espontaneamente em sentido contrário ao seu gradiente natural, retirando energia térmica da câmara interna fria da geladeira e dissipando-a no ambiente externo aquecido.

---

### Exemplo 5: Demonstração da Dependência do Caminho entre Dois Estados de Equilíbrio
**Enunciado da Situação-Problema:**  
Um recipiente provido de êmbolo contém uma amostra gasosa ideal em um estado inicial de equilíbrio $A$, caracterizado por $p_A = 3,0 \times 10^5 \text{ Pa}$ e $V_A = 2,0 \times 10^{-3} \text{ m}^3$. Deseja-se levar o sistema até um estado final de equilíbrio $B$, cujas coordenadas termodinâmicas são $p_B = 1,0 \times 10^5 \text{ Pa}$ e $V_B = 6,0 \times 10^{-3} \text{ m}^3$. 
Considere dois caminhos termodinâmicos distintos conectando $A$ a $B$:
- **Caminho 1 ($A \to C \to B$):** O gás sofre primeiro uma expansão isobárica de $V_A = 2,0 \times 10^{-3} \text{ m}^3$ até $V_C = 6,0 \times 10^{-3} \text{ m}^3$ sob pressão constante $p_A = 3,0 \times 10^5 \text{ Pa}$ (atingindo o estado intermediário $C$), seguida de um resfriamento isocórico de $p_C = 3,0 \times 10^5 \text{ Pa}$ para $p_B = 1,0 \times 10^5 \text{ Pa}$ a volume constante $V = 6,0 \times 10^{-3} \text{ m}^3$.
- **Caminho 2 ($A \to D \to B$):** O gás sofre primeiro um resfriamento isocórico de $p_A = 3,0 \times 10^5 \text{ Pa}$ para $p_D = 1,0 \times 10^5 \text{ Pa}$ a volume constante $V = 2,0 \times 10^{-3} \text{ m}^3$ (atingindo o estado intermediário $D$), seguido de uma expansão isobárica sob pressão constante $p_B = 1,0 \times 10^5 \text{ Pa}$ de $V_D = 2,0 \times 10^{-3} \text{ m}^3$ até $V_B = 6,0 \times 10^{-3} \text{ m}^3$.

Calcule o trabalho total realizado pelo gás ao longo de cada um dos caminhos e discuta a implicação física do resultado para a teoria termodinâmica.

**Resolução Detalhada Passo a Passo:**

- **Etapa 1: Resolução para o Caminho 1 ($A \to C \to B$)**  
  O trabalho no Caminho 1 é a soma das duas etapas sucessivas:
  $$\tau_{\text{Caminho 1}} = \tau_{AC} + \tau_{CB}$$
  - Na etapa $A \to C$ (isobárica a alta pressão):
    $$\tau_{AC} = p_A \cdot (V_C - V_A) = (3,0 \times 10^5 \text{ Pa}) \cdot (6,0 \times 10^{-3} \text{ m}^3 - 2,0 \times 10^{-3} \text{ m}^3)$$
    $$\tau_{AC} = (3,0 \times 10^5) \cdot (4,0 \times 10^{-3}) = 12 \times 10^2 \text{ J} = +1.200 \text{ J}$$
  - Na etapa $C \to B$ (isocórica):
    $$\tau_{CB} = 0 \text{ J} \quad (\text{pois } \Delta V = 0)$$
  Somando os resultados parciais:
  $$\tau_{\text{Caminho 1}} = +1.200 \text{ J} + 0 \text{ J} = +1.200 \text{ J}$$

- **Etapa 2: Resolução para o Caminho 2 ($A \to D \to B$)**  
  O trabalho no Caminho 2 é a soma das duas etapas sucessivas:
  $$\tau_{\text{Caminho 2}} = \tau_{AD} + \tau_{DB}$$
  - Na etapa $A \to D$ (isocórica):
    $$\tau_{AD} = 0 \text{ J} \quad (\text{pois } \Delta V = 0)$$
  - Na etapa $D \to B$ (isobárica a baixa pressão):
    $$\tau_{DB} = p_B \cdot (V_B - V_D) = (1,0 \times 10^5 \text{ Pa}) \cdot (6,0 \times 10^{-3} \text{ m}^3 - 2,0 \times 10^{-3} \text{ m}^3)$$
    $$\tau_{DB} = (1,0 \times 10^5) \cdot (4,0 \times 10^{-3}) = 4,0 \times 10^2 \text{ J} = +400 \text{ J}$$
  Somando os resultados parciais:
  $$\tau_{\text{Caminho 2}} = 0 \text{ J} + 400 \text{ J} = +400 \text{ J}$$

- **Etapa 3: Discussão e Implicação Termodinâmica Fundamental**  
  Comparando os valores obtidos:
  $$\tau_{\text{Caminho 1}} = +1.200 \text{ J} \quad \text{versus} \quad \tau_{\text{Caminho 2}} = +400 \text{ J}$$
  Verifica-se de maneira inequívoca que o trabalho realizado ao longo do Caminho 1 é o triplo do trabalho realizado ao longo do Caminho 2 ($\tau_{\text{Caminho 1}} = 3 \cdot \tau_{\text{Caminho 2}}$), mesmo que o gás tenha partido do mesmo ponto inicial $A$ e chegado ao mesmo ponto final $B$.  
  Esse resultado prova formalmente que o trabalho mecânico **não é uma função de estado**. A quantidade de trabalho trocada é estritamente contingente à trajetória histórica (ao percurso gráfico no diagrama $P \times V$) pela qual a transformação foi conduzida. Portanto, o trabalho mede o processo de transferência energética durante a interação mecânica, e não uma propriedade intrínseca armazenável pela substância gasosa.

---

## Erros Comuns

| Padrão de Erro | Explicação | Raciocínio Corretivo |
|----------------|------------|----------------------|
| Multiplicar pressão em atmosferas por volume em litros e considerar o resultado em Joules. | Alunos frequentemente calculam $p \cdot \Delta V$ mantendo a pressão em $\text{atm}$ e o volume em $\text{L}$ e igualam a unidade final a Joules, gerando um erro de fator de escala superior a 100 vezes. O produto de $1 \text{ atm}$ por $1 \text{ L}$ resulta em $1 \text{ atm}\cdot\text{L}$, o que equivale a aproximadamente $101,3 \text{ J}$. | Converta sempre todos os dados para o Sistema Internacional antes de efetuar operações: multiplique a pressão em $\text{atm}$ por $1,013 \times 10^5$ para obter $\text{Pa}$ ($\text{N/m}^2$) e multiplique o volume em litros por $10^{-3}$ para obter $\text{m}^3$. Apenas Pascals vezes metros cúbicos resulta rigorosamente em Joules. |
| Afirmar que existe realização de trabalho em transformações isocóricas quando a pressão aumenta bruscamente. | Ocorre a confusão intuitiva de associar a existência de força microscópica à realização de trabalho. O estudante pensa: "se o gás esquentou e a pressão aumentou muito, o gás exerceu mais força contra as paredes, logo realizou muito trabalho". | Lembre-se da definição da mecânica: para haver realização de trabalho, é indispensável a existência de deslocamento macroscópico da fronteira ($\Delta x \neq 0$). Em recipientes rígidos de volume constante ($\Delta V = 0$), o deslocamento da fronteira é nulo. Portanto, por maior que seja a variação de pressão, o trabalho mecânico é estritamente nulo ($\tau = 0$). |
| Inverter os sinais do trabalho termodinâmico na expansão e na compressão. | Erro recorrente na aplicação da convenção de sinais: considerar que o gás "ganha trabalho" quando expande (atribuindo sinal incorreto) ou esquecer que na compressão o volume diminui ($V_f < V_i$), resultando em $\Delta V < 0$. | Memorize a regra pela variação volumétrica: se o volume aumenta ($\Delta V > 0$), o gás empurra as fronteiras e realiza trabalho útil sobre o meio externo ($\tau > 0$); se o volume diminui ($\Delta V < 0$), o meio externo esmaga o gás e realiza trabalho sobre ele, resultando em trabalho resistente para o gás ($\tau < 0$). |
| Tentar calcular o trabalho de uma transformação cíclica subtraindo as coordenadas de estado inicial e final. | Como no ciclo o estado final coincide com o estado inicial ($A \to \dots \to A$), alunos desatentos concluem equivocadamente que $\tau_{\text{ciclo}} = 0$, confundindo o trabalho (função de processo) com a variação da energia interna ($\Delta U_{\text{ciclo}} = 0$). | O trabalho não é função de estado. Embora a energia interna e a temperatura retornem aos mesmos valores originais ($\Delta U = 0$ e $\Delta T = 0$), o trabalho líquido em um ciclo fechado no plano $P \times V$ é medido pela área geométrica interna da figura. Se o ciclo tiver área interna não-nula, haverá trabalho líquido trocado ($\tau \neq 0$). |
| Associar o sentido horário de um ciclo no diagrama P x V a trabalho negativo. | Confundir a convenção de rotação gráfica, associando equivocadamente o sentido dos ponteiros do relógio a desvantagem energética ou perda líquida de energia mecânica. | Fixe a visualização mecânica: no sentido horário, a curva superior (expansão em alta pressão) tem maior área projetada do que a curva inferior (compressão em baixa pressão). Logo, a área positiva supera a negativa, resultando em $\tau_{\text{ciclo}} > 0$ (motor térmico que produz trabalho útil). No sentido anti-horário, o trabalho líquido é negativo ($\tau_{\text{ciclo}} < 0$, máquina frigorífica). |

---

## Conexões Interdisciplinares

### 1. Engenharia Automotiva e Termodinâmica de Motores de Combustão Interna
O estudo do trabalho termodinâmico é a base sobre a qual se ergue toda a indústria automobilística contemporânea. Motores a pistão presentes em veículos leves operam sob o denominado **Ciclo Otto** (em motores a gasolina e etanol) ou **Ciclo Diesel** (em caminhões e utilitários pesados). No interior de cada cilindro do motor, uma mistura de ar e combustível é comprimida pelo movimento ascendente do pistão (trabalho resistente realizado pelo virabrequim sobre a mistura, $\tau < 0$). 
Ao atingir a compressão máxima, uma centelha elétrica da vela de ignição deflagra uma combustão instantânea, elevando bruscamente a pressão e a temperatura dos gases residuais. Na fase seguinte (tempo de expansão ou combustão), a expansão violenta desses gases empurra o pistão para baixo com força descomunal, realizando um trabalho motor expressivo ($\tau > 0$). A diferença líquida entre o trabalho gerado na expansão e o trabalho consumido na compressão é transmitida pelo eixo virabrequim, convertendo energia térmica molecular em torque e trabalho mecânico rotacional que traciona as rodas do automóvel.

### 2. Climatologia e Dinâmica Atmosférica: Expansão e Compressão Adiabática
Na geografia física e meteorologia, o trabalho em transformações gasosas explica fenômenos atmosféricos de grande escala, como a formação de nuvens de chuva e o regime de ventos regionais. Grandes massas de ar atmosférico em convecção ascendente deslocam-se de regiões baixas de alta pressão para altitudes elevadas onde a pressão barométrica é significativamente menor. 
Como o ar atmosférico é um péssimo condutor térmico e a ascensão ocorre com relativa rapidez, essas parcelas de ar praticamente não trocam calor com o meio circundante ($Q \approx 0$), comportando-se como transformações adiabáticas. Ao subir, a bolha de ar expande-se contra a pressão externa, realizando trabalho mecânico sobre as camadas atmosféricas adjacentes ($\tau > 0$). Pela conservação da energia, a realização desse trabalho decorre de uma redução compulsória de sua própria energia interna, provocando o resfriamento espontâneo do ar (gradiente adiabático seco de aproximadamente $9,8^\circ\text{C}$ por quilômetro de altitude). Esse resfriamento atinge a temperatura de orvalho, condensando o vapor d'água em gotículas líquidas que formam nuvens densas e precipitação orográfica. Em contrapartida, quando o ar descende encostas montanhosas (efeito Foehn), sofre compressão mecânica adiabática ($\tau < 0$), aquecendo-se intensamente e originando ventos extremamente secos e cálidos nos vales.

### 3. Fisiologia e Biomecânica da Respiração Pulmonar Humana
A fisiologia do sistema respiratório humano opera rigorosamente de acordo com os princípios do trabalho termodinâmico de expansão e compressão fluida. Os pulmões humanos não possuem tecido muscular próprio capaz de efetuar contração ou expansão autônoma; dependem inteiramente da biomecânica da caixa torácica e do músculo diafragma.
Durante a inspiração voluntária, o diafragma contrai-se e desce em direção ao abdômen, simultaneamente à elevação das costelas pelos músculos intercostais externos. Essa ação muscular consome energia metabólica (ATP) para realizar trabalho mecânico sobre as fronteiras do tórax, expandindo o volume da cavidade torácica e dos alvéolos pulmonares ($\Delta V > 0$). Conforme predito pela lei de Boyle, a expansão volumétrica reduz a pressão intrapulmonar para cerca de $1 \text{ a } 3 \text{ mmHg}$ abaixo da pressão atmosférica circundante, gerando uma força de sucção que impulsiona o ar fresco rico em oxigênio para o interior dos pulmões. Na expiração passiva em repouso, os músculos relaxam e a retração elástica dos tecidos pulmonares comprime o volume alveolar ($\Delta V < 0$), elevando a pressão interna acima da atmosférica e realizando o trabalho de ejeção do dióxido de carbono para o exterior. Pacientes com patologias obstrutivas ou restritivas (como enfisema pulmonar ou fibrose) apresentam aumento drástico do "trabalho respiratório", demandando esforço muscular excessivo para deslocar volumes mínimos de gás.

### 4. História da Tecnologia e a Revolução Industrial: A Máquina a Vapor
Sob a perspectiva histórica e sociológica, a formalização teórica do trabalho mecânico realizado por fluidos em expansão esteve no centro da mais profunda transformação socioeconômica da humanidade: a Revolução Industrial (séculos XVIII e XIX). A invenção pioneira da máquina a vapor atmosférica por Thomas Newcomen (1712) e seus aperfeiçoamentos revolucionários introduzidos por James Watt (1769) — que incorporou o condensador separado e o mecanismo de dupla ação — permitiram, pela primeira vez na história, converter de modo contínuo o calor liberado pela combustão do carvão mineral em trabalho mecânico potente e ininterrupto.
Essa substituição da tração animal e dos moinhos hidráulicos por motores térmicos a vapor impulsionou teares mecânicos em larga escala, locomotivas ferroviárias e barcos a vapor, acelerando a urbanização, reconfigurando a divisão global do trabalho e inaugurando a era moderna do comércio transcontinental. A necessidade premente de aprimorar o rendimento dessas máquinas e quantificar o trabalho mecânico extraível do vapor motivou físicos e engenheiros pioneiros (como Sadi Carnot, Émile Clapeyron e James Joule) a formular as leis universais da Termodinâmica.

---

## Resumo para Revisão

- **Definição de Trabalho em Fluidos:** O trabalho mecânico trocado por um gás resulta da força de pressão exercida contra fronteiras móveis (como um êmbolo de área $A$) ao longo de um deslocamento macroscópico ($\Delta x$).
- **Transformação Isobárica ($p = \text{constante}$):** O trabalho é dado analiticamente por $\tau = p \cdot \Delta V = p \cdot (V_2 - V_1)$, ou em função da variação de temperatura absoluta pela equação de Clapeyron: $\tau = n \cdot R \cdot \Delta T$.
- **Unidades no Sistema Internacional:** A pressão deve estar em Pascals ($\text{Pa} = \text{N/m}^2$) e o volume em metros cúbicos ($\text{m}^3$) para que o trabalho resulte em Joules ($\text{J}$). Fatores de conversão: $1 \text{ atm} \approx 1,013 \times 10^5 \text{ Pa}$ e $1 \text{ L} = 10^{-3} \text{ m}^3$. O produto $1 \text{ atm}\cdot\text{L} \approx 101,3 \text{ J}$.
- **Convenção de Sinais:**
  - $\Delta V > 0 \implies \tau > 0$: **Expansão gasosa** (o gás realiza trabalho sobre a vizinhança; trabalho motor).
  - $\Delta V < 0 \implies \tau < 0$: **Compressão gasosa** (o meio externo realiza trabalho sobre o gás; trabalho resistente).
  - $\Delta V = 0 \implies \tau = 0$: **Transformação isocórica** (não há deslocamento de fronteiras; trabalho rigorosamente nulo).
- **Interpretação Geométrica no Diagrama $P \times V$:** O trabalho trocado é numericamente igual à área plana sob a curva da transformação delimitada em relação ao eixo horizontal dos volumes: $\tau \stackrel{N}{=} \text{Área}_{P \times V}$. O sentido da flecha define o sinal (+ para expansão à direita, - para compressão à esquerda).
- **Transformação com Variação Linear de Pressão:** A área sob a curva corresponde a um trapézio retângulo: $|\tau| = \frac{(p_1 + p_2) \cdot \Delta V}{2} = p_{\text{méd}} \cdot \Delta V$.
- **Transformações Cíclicas (Ciclos Fechados):** As variáveis de estado retornam ao ponto de partida ($\Delta U_{\text{ciclo}} = 0$), mas o trabalho líquido trocado é numericamente igual à área interna delimitada pelo ciclo: $\tau_{\text{ciclo}} \stackrel{N}{=} \text{Área interna}$.
  - **Sentido Horário:** $\tau_{\text{ciclo}} > 0$ (Ciclo motor / máquina térmica que gera trabalho útil).
  - **Sentido Anti-horário:** $\tau_{\text{ciclo}} < 0$ (Ciclo frigorífico / bomba de calor que consome trabalho externo).
- **Dependência do Caminho:** O trabalho termodinâmico é uma função de linha (de processo), não uma função de estado. O valor de $\tau$ depende da trajetória específica seguida no diagrama $P \times V$, sendo impossível associar "trabalho armazenado" a um estado de equilíbrio isolado.
- [Próximo Objeto do Currículo: Primeira Lei da Termodinâmica](fis2-c08-obj2-primeira-lei-termodinamica.md)

---

## Referências

- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (Ensino Médio)**: Área de Ciências da Natureza e suas Tecnologias. Brasília: MEC/SEB, 2018.
- HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. **Fundamentos de Física**: Gravitação, Ondas e Termodinâmica. v. 2. 10. ed. Rio de Janeiro: LTC, 2016.
- HEWITT, Paul G. **Física Conceitual**. 12. ed. Porto Alegre: Bookman, 2015.
- NUSSENZVEIG, Herch Moysés. **Curso de Física Básica**: Fluidos, Oscilações e Ondas, Calor. v. 2. 5. ed. São Paulo: Blucher, 2014.
- RAMALHO, Francisco; FERRARO, Nicolau Gilberto; TOLEDO, Paulo Antônio de. **Os Fundamentos da Física**: Termologia, Óptica e Ondas. v. 2. 11. ed. São Paulo: Moderna, 2016.
- SEARS, Francis Weston; ZEMANSKY, Mark Waldo; YOUNG, Hugh D.; FREEDMAN, Roger A. **Física II**: Termodinâmica e Ondas. 14. ed. São Paulo: Pearson Education do Brasil, 2016.
- TIPLER, Paul Allen; MOSCA, Gene. **Física para Cientistas e Engenheiros**: Mecânica, Oscilações e Ondas, Termodinâmica. v. 1. 6. ed. Rio de Janeiro: LTC, 2009.

---

> **Nota do Arquiteto:** Este e-book é 100% teórico e adota o protocolo de densificação acadêmica e microaprendizagem isolada para a modelagem RAG do LLM. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`fis2-c08-obj1-trabalho-gasoso-exercicios.md`) utilizando a arquitetura da inteligência **Exercise Creator**.

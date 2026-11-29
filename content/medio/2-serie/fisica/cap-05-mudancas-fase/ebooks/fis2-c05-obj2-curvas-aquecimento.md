---
série: "2ª Série"
disciplina: "Física"
unidade_temática: "Termologia e Termodinâmica"
objeto_de_conhecimento: "Curvas de Aquecimento e Resfriamento"
habilidades: "EM13CNT101, EM13CNT102"
pré-requisitos: "Calor Sensível, Calor Latente e Mudanças de Fase (fis2-c05-obj1-calor-latente.md)"
nível_dificuldade: "Intermediário"
tempo_estimado_de_leitura: "25 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Curvas de aquecimento", "Curvas de resfriamento", "Mudança de fase", "Patamares de transição", "Substâncias puras", "Misturas eutéticas", "Misturas azeotrópicas", "Sobrefusão", "Capacidade térmica"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC); HALLIDAY, D.; RESNICK, R.; WALKER, J. Fundamentos de Física, Volume 2: Gravitação, Ondas e Termodinâmica. 10. ed. Rio de Janeiro: LTC, 2016; TIPLER, P. A.; MOSCA, G. Física para Cientistas e Engenheiros, Volume 1: Mecânica, Oscilações e Ondas, Termodinâmica. 6. ed. Rio de Janeiro: LTC, 2009; SEARS, F. W.; ZEMANSKY, M. W.; YOUNG, H. D.; FREEDMAN, R. A. Física II: Termodinâmica e Ondas. 12. ed. São Paulo: Addison Wesley, 2008; NUSSENZVEIG, H. M. Curso de Física Básica, Volume 2: Fluidos, Oscilações e Ondas, Calor. 5. ed. São Paulo: Blucher, 2014; HEWITT, P. G. Física Conceitual. 12. ed. Porto Alegre: Bookman, 2015."
---

# Curvas de Aquecimento e Resfriamento

## Conceitos

### 1. Definição Fenomenológica e Modelagem Gráfica
No estudo da termologia e da termodinâmica, a compreensão das trocas térmicas atinge seu ápice de clareza analítica por meio da representação gráfica da evolução temporal da temperatura de um sistema físico (Halliday et al., 2016, p. 208). Denomina-se **curva de aquecimento** a representação gráfica da função termométrica $T(t)$, na qual a temperatura de uma amostra é registrada em função do tempo decorrido ($t$) enquanto ela absorve calor de uma fonte externa. De forma análoga, denomina-se **curva de resfriamento** a trajetória descrita por essa função quando o sistema cede energia térmica de maneira controlada para o meio circundante.

Na grande maioria dos ensaios laboratoriais e das modelagens do Ensino Médio, adota-se a hipótese operacional de que a fonte térmica fornece ou retira calor a uma taxa constante, expressa pela potência térmica útil ($Pot$):
$$Pot = \frac{Q}{\Delta t} = \text{constante}$$
onde $Q$ representa a quantidade total de calor transferida e $\Delta t$ é o intervalo de tempo correspondente. Sob essa premissa fundamental de fluxo uniforme de energia, a quantidade de calor absorvida ou liberada pelo corpo é estritamente proporcional ao tempo de operação do experimento ($Q = Pot \cdot \Delta t$). Consequentemente, o eixo horizontal das abscissas pode representar indistintamente o tempo transcorrido ($t$, em segundos ou minutos) ou a energia térmica acumulada ($Q$, em Joules ou calorias), guardando entre si uma conversão de escala direta por fator multiplicativo constante (Tipler e Mosca, 2009, p. 612).

O traçado gráfico de uma curva térmica não é uma reta contínua e monótona. Ele é constituído por uma sucessão de segmentos retilíneos inclinados intercalados por patamares horizontais ou regiões de inflexão. Cada uma dessas regiões reflete uma resposta termodinâmica e microscópica distinta da matéria perante a energia térmica injetada no sistema.

### 2. Morfologia das Curvas Térmicas para Substâncias Puras
Uma substância pura é aquela formada por uma única espécie química molecular ou atômica, exibindo propriedades físico-químicas constantes e reprodutíveis sob determinada pressão barométrica. Quando submetida a um fluxo contínuo e uniforme de calor sob pressão externa constante (comumente a pressão atmosférica padrão de $1\text{ atm}$), uma substância pura pura revela uma morfologia gráfica clássica dividida em cinco estágios perfeitamente distinguíveis:

```
Temperatura (T)
      ^
      |                                        / (Vapor)
      |                                       /
T_eb  |--------------------[ PATAMAR 2 ]-----/ (Ebulição: Líquido + Vapor)
      |                   / (Líquido)
      |                  /
T_fus |---[ PATAMAR 1 ]-/ (Fusão: Sólido + Líquido)
      |  / (Sólido)
      | /
  T_0 |/
      +----------------------------------------------------> Tempo (t) ou Calor (Q)
```

#### A. Segmentos Inclinados (Regimes de Fase Homogênea Monofásica)
Os intervalos gráficos que apresentam inclinação positiva durante o aquecimento correspondem aos estados nos quais a matéria se encontra em uma única fase de agregação: sólido puro, líquido puro ou vapor puro. Nesses intervalos, todo o calor absorvido atua como **calor sensível**, provocando a elevação da energia cinética média das partículas do corpo, o que se traduz diretamente no aumento da temperatura indicada pelo termômetro (Sears et al., 2008, p. 195). 

A evolução térmica nesse regime é governada pela Equação Fundamental da Calorimetria:
$$Q = m \cdot c \cdot \Delta T$$
onde $m$ é a massa da amostra, $c$ é o calor específico característico da substância naquela fase física específica e $\Delta T = T_f - T_i$ é a variação de temperatura observada. 

Como a taxa de fornecimento de calor é constante ($Pot = Q/\Delta t$), podemos relacionar a potência térmica com a taxa de aquecimento temporal ($\frac{\Delta T}{\Delta t}$):
$$Pot \cdot \Delta t = m \cdot c \cdot \Delta T \implies \frac{\Delta T}{\Delta t} = \frac{Pot}{m \cdot c} = \frac{Pot}{C}$$
onde $C = m \cdot c$ representa a **capacidade térmica** da amostra naquela determinada fase.

Essa dedução matemática revela uma propriedade geométrica de suma relevância diagnóstica: o coeficiente angular (a declividade ou inclinação) dos ramos lineares no gráfico $T(t)$ é **inversamente proporcional à capacidade térmica** da amostra. Em termos práticos:
- Quanto maior for o calor específico da fase, menor será a taxa de variação de temperatura no tempo e, portanto, menos inclinada (mais deitada) será a rampa no gráfico.
- Quanto menor for o calor específico, mais íngreme e verticalizada será a reta de aquecimento.

Um exemplo notável ocorre com a água pura sob $1\text{ atm}$. Os valores clássicos de calor específico para a água em seus três estados físicos são:
- Gelo (estado sólido): $c_{\text{gelo}} \approx 0{,}50\text{ cal/(g}\cdot^\circ\text{C)}$
- Água (estado líquido): $c_{\text{água}} \approx 1{,}00\text{ cal/(g}\cdot^\circ\text{C)}$
- Vapor d'água (estado gasoso): $c_{\text{vapor}} \approx 0{,}48\text{ cal/(g}\cdot^\circ\text{C)}$

Como o calor específico da água líquida é exatamente o dobro do calor específico do gelo, a capacidade térmica de uma mesma massa de água líquida é duas vezes maior do que a dessa mesma massa no estado sólido. Consequentemente, para uma mesma fonte de calor de potência uniforme, a taxa de elevação de temperatura do gelo é o dobro da taxa de elevação de temperatura da água líquida. No gráfico $T \times t$, a reta que representa o aquecimento do gelo possui uma declividade duas vezes mais acentuada do que o segmento representativo do aquecimento da água líquida (Nussenzveig, 2014, p. 218).

#### B. Segmentos Horizontais (Patamares de Mudança de Fase Bifásica)
A característica definidora e mais impressionante do gráfico de uma substância pura é a presença de **patamares rigorosamente horizontais**. Durante esses intervalos, o fluxo de energia térmica proveniente da fonte externa continua ativo e ininterrupto, mas a temperatura indicada pelo instrumento de medição estaciona de forma absoluta em um valor fixo.

Esses patamares assinalam a coexistência de dois estados físicos em equilíbrio termodinâmico dinâmico sob pressão constante:
1. **Patamar de Fusão/Solidificação:** Coexistência das fases sólida e líquida à temperatura de fusão ($T_{\text{fus}}$). Para a água a $1\text{ atm}$, esse patamar ocorre rigorosamente a $0\ ^\circ\text{C}$.
2. **Patamar de Ebulição/Condensação:** Coexistência das fases líquida e de vapor à temperatura de ebulição ($T_{\text{eb}}$). Para a água a $1\text{ atm}$, esse patamar ocorre rigorosamente a $100\ ^\circ\text{C}$.

Nesses patamares, a energia absorvida não se converte em energia cinética translacional das moléculas, mas sim em **energia potencial intermolecular**. O calor adicionado é o **calor latente** de transformação ($Q = m \cdot L$), consumido no trabalho de quebra das pontes e ligações que sustentam a rigidez do retículo cristalino (na fusão) ou no afastamento drástico das moléculas contra as forças atrativas intermoleculares de van der Waals (na vaporização) (Hewitt, 2015, p. 312).

A extensão temporal do patamar horizontal ($\Delta t_{\text{transição}}$) no gráfico relaciona-se diretamente com o calor latente e a potência da fonte:
$$Q_{\text{latente}} = Pot \cdot \Delta t_{\text{transição}} \implies \Delta t_{\text{transição}} = \frac{m \cdot L}{Pot}$$
Isso demonstra que a largura do patamar no eixo horizontal é estritamente proporcional ao valor do calor latente de transformação da substância. 

Para a água sob pressão normal de $1\text{ atm}$, o calor latente de fusão é $L_f = 80\text{ cal/g}$, enquanto o calor latente de vaporização atinge expressivos $L_v = 540\text{ cal/g}$. A razão entre essas grandezas revela que:
$$\frac{L_v}{L_f} = \frac{540}{80} = 6{,}75$$
Isso significa que, para uma mesma massa de água recebendo calor de uma fonte de potência invariável, o patamar de vaporização no gráfico deve ser graficamente $6{,}75$ vezes mais longo no eixo temporal do que o patamar de fusão. Essa assimetria pronunciada evidencia o custo energético monumental que o sistema molecular precisa absorver para vencer por completo as forças coesivas do estado condensado e conduzir o fluido ao estado disperso de vapor (Sears et al., 2008, p. 198).

### 3. Curvas de Resfriamento e o Fenômeno da Sobrefusão
A curva de resfriamento descreve o comportamento de uma amostra que cede calor de forma contínua para um meio mais frio. Em um modelo termodinâmico perfeitamente reversível e ideal, a curva de resfriamento seria o espelho exato da curva de aquecimento: o vapor se resfria até a temperatura de condensação ($100\ ^\circ\text{C}$ para a água pura a $1\text{ atm}$), forma-se um patamar de condensação de comprimento proporcional a $L_v$, segue-se o resfriamento da fase líquida até $0\ ^\circ\text{C}$, estabelece-se o patamar de solidificação ($L_f$), e finalmente observa-se a queda de temperatura do sólido até o equilíbrio térmico final com a vizinhança (Tipler e Mosca, 2009, p. 618).

Contudo, na experimentação física real, os processos de resfriamento frequentemente revelam um desvio intrigante em relação à simetria teórica: o fenômeno da **sobrefusão** (também denominado superresfriamento ou *supercooling*).

```
Temperatura (T)
      ^
      | \ (Líquido em resfriamento)
      |  \
T_sol |----\=============[ PATAMAR REAL DE SOLIDIFICAÇÃO ]======\
      |     \           ^                                        \
      |      \         / (Repique térmico exotérmico)             \ (Sólido)
      |       \_______/                                            \
      |      (Vale de Sobrefusão / Metaestabilidade)
      +------------------------------------------------------------> Tempo (t)
```

A sobrefusão ocorre quando um líquido extremamente puro e mantido em repouso mecânico rigoroso tem sua temperatura reduzida abaixo do seu ponto normal de solidificação sem que ocorra a transição para o estado sólido. Um exemplo clássico é a água líquida mantida em estado fluido a $-3\ ^\circ\text{C}$, $-5\ ^\circ\text{C}$ ou até temperaturas inferiores sob $1\text{ atm}$.

A explicação cinético-molecular desse comportamento repousa na necessidade de **energia de ativação para a nucleação cristalina**. Para que os cristais de gelo comecem a se agregar, é necessário que grupos de moléculas superem uma barreira energética para formar os primeiros núcleos cristalinos estáveis (centros de nucleação). Na ausência de impurezas particuladas em suspensão, paredes rugosas no recipiente ou vibrações mecânicas, o líquido permanece aprisionado em um estado **metaestável** (Nussenzveig, 2014, p. 224).

Ao menor distúrbio mecânico (uma leve agitação do recipiente, um choque térmico localizado ou a introdução de um minúsculo cristal germinativo), o equilíbrio metaestável rompe-se abruptamente. Uma rede massiva de cristais propaga-se de forma quase instantânea por todo o volume da amostra. Essa rápida solidificação libera subitamente o calor latente de fusão acumulado ($Q = m_{\text{congelada}} \cdot L_f$). 

Como o calor é liberado muito mais rapidamente do que a taxa com que o recipiente consegue transferir energia para o ambiente externo, essa energia liberada aquece o próprio sistema líquido-sólido. No gráfico de resfriamento, observa-se um "repique térmico" imediato: a curva atinge um ponto mínimo no vale de sobrefusão e sobe de volta de forma verticalizada até o patamar normal de solidificação ($0\ ^\circ\text{C}$ para a água), permanecendo ali estacionada até que a totalidade da massa restante complete sua transição para a fase sólida (Halliday et al., 2016, p. 212).

### 4. Distinção Diagnóstica: Substâncias Puras versus Misturas
A inspeção visual de uma curva térmica representa uma das ferramentas analíticas mais poderosas da físico-química e da física da matéria condensada para diagnosticar o grau de pureza de uma amostra (Brasil, 2018, p. 556).

```
   SUBSTÂNCIA PURA                   MISTURA COMUM
   T ^                               T ^
     |        /--- Patamar             |        /--- Faixa variável
     |       /                         |       /
     |      /                          |     /
     |  ---/ Patamar                   |   /--- Faixa variável
     | /                               | /
     +--------> t                      +--------> t

   MISTURA EUTÉTICA                  MISTURA AZEOTRÓPICA
   T ^                               T ^
     |        /--- Faixa variável      |        /--- Patamar constante
     |       /                         |       /
     |      /                          |     /
     |  ---/ Patamar constante         |   /--- Faixa variável
     | /                               | /
     +--------> t                      +--------> t
```

#### A. Substâncias Puras
Como explorado anteriormente, caracterizam-se pela existência de **dois patamares perfeitamente horizontais e paralelos ao eixo do tempo**. Tanto a temperatura de fusão quanto a temperatura de ebulição permanecem estritamente constantes do início ao término de cada respectiva transição de fase.

#### B. Misturas Comuns (Não-Especiais)
Quando duas ou mais substâncias que não formam composições críticas especiais são combinadas (como água e sal de cozinha, ou água e sacarose), o comportamento térmico altera-se profundamente. Uma mistura comum **não apresenta patamares constantes**.
- Em vez de uma temperatura de fusão constante, a mistura exibe uma **faixa de fusão** ($\Delta T_{\text{fusão}}$), na qual a temperatura sobe continuamente enquanto a fase sólida coexiste com a fase líquida.
- Da mesma forma, durante a vaporização, a mistura exibe uma **faixa de ebulição** ($\Delta T_{\text{ebulição}}$), com a temperatura subindo continuamente à medida que o componente mais volátil se desprende com maior rapidez, enriquecendo o líquido remanescente com o componente de maior ponto de ebulição.

#### C. Misturas Eutéticas
Uma mistura eutética (do grego *eútēktos*, que se funde facilmente) é uma combinação de proporções rigorosamente definidas de dois ou mais componentes que apresenta um comportamento termodinâmico anômalo na transição sólido-líquido:
- **Na fusão/solidificação:** comporta-se exatamente como se fosse uma substância pura, exibindo um **patamar perfeitamente horizontal e constante** de temperatura (ponto eutético).
- **Na ebulição:** comporta-se como uma mistura comum, sofrendo variação de temperatura ao longo de toda a transição de fase (faixa de ebulição inclinada).

O exemplo prático mais célebre é a **liga de solda branca para circuitos eletrônicos**, composta por $63\%$ de estanho ($\text{Sn}$) e $37\%$ de chumbo ($\text{Pb}$) em massa. Enquanto o estanho puro funde a $232\ ^\circ\text{C}$ e o chumbo puro funde a $327\ ^\circ\text{C}$, a mistura eutética dessa proporção funde de maneira nítida e isotérmica a apenas $183\ ^\circ\text{C}$. Essa temperatura constante e inferior à dos componentes isolados é ideal para soldagens industriais, pois evita o superaquecimento de microcomponentes de silício semicondutores (Tipler e Mosca, 2009, p. 622).

#### D. Misturas Azeotrópicas
Uma mistura azeotrópica (do grego *a-zeo-tropos*, que ferve sem alteração de composição) exibe o comportamento termodinâmico inverso ao da mistura eutética:
- **Na fusão:** comporta-se como uma mistura comum, apresentando uma **faixa de fusão com temperatura variável**.
- **Na ebulição:** comporta-se perfeitamente como uma substância pura, apresentando um **patamar perfeitamente horizontal e constante** de temperatura de ebulição.

O exemplo clássico é a mistura formada por $96\%$ de álcool etílico (etanol) e $4\%$ de água em volume (álcool $96^\circ\text{GL}$). Sob pressão atmosférica padrão de $1\text{ atm}$, essa composição ferve isotropicamente a $78{,}15\ ^\circ\text{C}$. Como a composição do vapor produzido é idêntica à composição do líquido em ebulição, é termodinamicamente impossível separar os dois componentes além dessa pureza por meio de métodos convencionais de destilação fracionada simples (Sears et al., 2008, p. 204).

### 5. Influência da Pressão Externa sobre a Morfologia da Curva
A posição dos patamares térmicos no eixo vertical das ordenadas não é imutável; ela depende de forma determinante da pressão hidrostática ou barométrica ($P$) exercida pelo meio externo sobre o sistema.

A equação de Clapeyron da termodinâmica estabelece que a taxa de variação da temperatura de equilíbrio de fase com a pressão depende da variação de volume específico ($\Delta V$) entre as fases:
$$\frac{dP}{dT} = \frac{L}{T \cdot \Delta V}$$

Para a transição líquido-vapor, como o volume específico do vapor é centenas de vezes superior ao do líquido ($\Delta V = V_{\text{vapor}} - V_{\text{líquido}} > 0$), o aumento da pressão externa sempre acarreta a elevação do ponto de ebulição da substância. Na prática:
- No topo de montanhas de grande altitude (como na cidade de La Paz ou no Monte Everest), a pressão atmosférica é inferior a $1\text{ atm}$, fazendo com que o patamar de ebulição da água ocorra a temperaturas substancialmente menores que $100\ ^\circ\text{C}$ (cerca de $87\ ^\circ\text{C}$ em La Paz). A curva de aquecimento registrada nessas altitudes apresentará seu segundo patamar deslocado para baixo.
- Em recipientes herméticos de volume constante, como em panelas de pressão e autoclaves hospitalares de esterilização, a sobrepressão interna atinge cerca de $2\text{ atm}$. Nessas condições, a curva de aquecimento exibe o patamar de ebulição deslocado para cima, estacionando em torno de $120\ ^\circ\text{C}$, o que acelera exponencialmente o cozimento dos alimentos ou a inativação de esporos bacterianos (Hewitt, 2015, p. 316).

Para a fusão da água, devido à sua célebre anomalia volumétrica ($\Delta V_{\text{fusão}} < 0$, pois o gelo é menos denso do que a água líquida), o aumento da pressão causa um rebaixamento infinitesimal do ponto de fusão, permitindo que o gelo sofra fusão sob pressões elevadas a temperaturas ligeiramente inferiores a $0\ ^\circ\text{C}$ (fenômeno do regelamento).

---

## Exemplos (Na Prática)

### Exemplo 1: Balanço Térmico e Construção Analítica da Curva de Aquecimento da Água
Um experimentador em um laboratório didático introduz um bloco maciço de gelo puro de massa $m = 250\text{ g}$ inicialmente a uma temperatura uniforme de $T_0 = -20\ ^\circ\text{C}$ no interior de um recipiente de capacidade térmica desprezível mantido sob pressão atmosférica constante de $1\text{ atm}$. O sistema é aquecido por uma resistência elétrica com isolamento adiabático que dissipa uma potência térmica útil rigorosamente constante de:
$$Pot = 500\text{ cal/s}$$
O fornecimento de energia mantém-se inalterado até que toda a massa da amostra se converta integralmente em vapor d'água a $100\ ^\circ\text{C}$.

Adotam-se os seguintes parâmetros termodinâmicos para a água pura:
- Calor específico do gelo: $c_{\text{gelo}} = 0{,}50\text{ cal/(g}\cdot^\circ\text{C)}$
- Calor latente de fusão do gelo: $L_f = 80\text{ cal/g}$
- Calor específico da água líquida: $c_{\text{água}} = 1{,}00\text{ cal/(g}\cdot^\circ\text{C)}$
- Calor latente de vaporização da água: $L_v = 540\text{ cal/g}$

Objetivos analíticos:
a) Determinar a energia térmica transferida e a duração temporal de cada um dos quatro estágios de aquecimento do sistema.
b) Calcular a quantidade total de calor absorvida e o tempo total cronometrado até a completa vaporização.
c) Deduzir e comparar os coeficientes angulares das rampas de aquecimento do gelo e da água líquida no gráfico $T(t)$.

#### Resolução Passo a Passo:

**Estágio 1: Aquecimento sensível do gelo sólido de $-20\ ^\circ\text{C}$ até o ponto de fusão ($0\ ^\circ\text{C}$)**
1. Aplicamos a Equação Fundamental da Calorimetria para a fase sólida:
   $$Q_1 = m \cdot c_{\text{gelo}} \cdot \Delta T_1$$
   $$Q_1 = 250\text{ g} \cdot 0{,}50\text{ cal/(g}\cdot^\circ\text{C)} \cdot [0 - (-20)]\ ^\circ\text{C}$$
   $$Q_1 = 250 \cdot 0{,}50 \cdot 20 = 2500\text{ cal}$$
2. Como a fonte opera a uma potência contínua de $500\text{ cal/s}$, o intervalo de tempo $\Delta t_1$ necessário para essa etapa é:
   $$\Delta t_1 = \frac{Q_1}{Pot} = \frac{2500\text{ cal}}{500\text{ cal/s}} = 5\text{ segundos}$$
*Conclusão do Estágio 1:* O gelo atinge $0\ ^\circ\text{C}$ após decorridos exatamente $5\text{ s}$ de aquecimento.

**Estágio 2: Fusão isotérmica do gelo a $0\ ^\circ\text{C}$ (Patamar 1 de mudança de fase)**
1. Aplicamos a equação do calor latente de fusão:
   $$Q_2 = m \cdot L_f$$
   $$Q_2 = 250\text{ g} \cdot 80\text{ cal/g} = 20000\text{ cal}$$
2. O intervalo de tempo $\Delta t_2$ correspondente à extensão do primeiro patamar horizontal é:
   $$\Delta t_2 = \frac{Q_2}{Pot} = \frac{20000\text{ cal}}{500\text{ cal/s}} = 40\text{ segundos}$$
3. O instante de término da fusão no cronômetro do laboratório será:
   $$t_{\text{fusão completa}} = t_1 + \Delta t_2 = 5\text{ s} + 40\text{ s} = 45\text{ segundos}$$
*Conclusão do Estágio 2:* A amostra permanece estacionada a $0\ ^\circ\text{C}$ entre os instantes $t = 5\text{ s}$ e $t = 45\text{ s}$, consumindo $40\text{ s}$ de operação estável.

**Estágio 3: Aquecimento sensível da água líquida de $0\ ^\circ\text{C}$ até o ponto de ebulição ($100\ ^\circ\text{C}$)**
1. Aplicamos a equação fundamental para a fase líquida:
   $$Q_3 = m \cdot c_{\text{água}} \cdot \Delta T_3$$
   $$Q_3 = 250\text{ g} \cdot 1{,}00\text{ cal/(g}\cdot^\circ\text{C)} \cdot (100 - 0)\ ^\circ\text{C}$$
   $$Q_3 = 250 \cdot 1{,}00 \cdot 100 = 25000\text{ cal}$$
2. O intervalo de tempo $\Delta t_3$ despendido para aquecer todo o líquido até a fervura é:
   $$\Delta t_3 = \frac{Q_3}{Pot} = \frac{25000\text{ cal}}{500\text{ cal/s}} = 50\text{ segundos}$$
3. O instante de início da ebulição ocorre em:
   $$t_{\text{início da ebulição}} = 45\text{ s} + 50\text{ s} = 95\text{ segundos}$$
*Conclusão do Estágio 3:* O aquecimento do líquido consome $50\text{ s}$, elevando a temperatura de $0\ ^\circ\text{C}$ a $100\ ^\circ\text{C}$ de forma linear.

**Estágio 4: Vaporização isotérmica da água a $100\ ^\circ\text{C}$ (Patamar 2 de mudança de fase)**
1. Aplicamos a equação do calor latente de vaporização:
   $$Q_4 = m \cdot L_v$$
   $$Q_4 = 250\text{ g} \cdot 540\text{ cal/g} = 135000\text{ cal}$$
2. O intervalo de tempo $\Delta t_4$ durante o qual a água ferve a $100\ ^\circ\text{C}$ constante é:
   $$\Delta t_4 = \frac{Q_4}{Pot} = \frac{135000\text{ cal}}{500\text{ cal/s}} = 270\text{ segundos}$$
3. O instante em que a última gota de água se vaporiza completamente é dado por:
   $$t_{\text{total}} = 95\text{ s} + 270\text{ s} = 365\text{ segundos}$$
   Convertendo para minutos: $365\text{ s} = 6\text{ minutos e } 5\text{ segundos}$.
*Conclusão do Estágio 4:* O patamar de ebulição perdura por longos $270\text{ s}$ ($4{,}5\text{ minutos}$), dominando a maior parte do gráfico temporal.

**Balanço Global (Item b):**
- Quantidade total de calor absorvida:
  $$Q_{\text{total}} = Q_1 + Q_2 + Q_3 + Q_4$$
  $$Q_{\text{total}} = 2500\text{ cal} + 20000\text{ cal} + 25000\text{ cal} + 135000\text{ cal} = 182500\text{ cal}$$
  Em Joules (adotando $1\text{ cal} = 4{,}184\text{ J}$): $Q_{\text{total}} \approx 763580\text{ J} \approx 763{,}6\text{ kJ}$.
- Tempo total de experimento:
  $$\Delta t_{\text{total}} = \frac{Q_{\text{total}}}{Pot} = \frac{182500}{500} = 365\text{ segundos}$$

**Comparação de Inclinações Gráficas (Item c):**
- A inclinação da rampa do sólido (gelo) no gráfico $T(t)$ é dada pela taxa de aquecimento:
  $$S_{\text{gelo}} = \frac{\Delta T_1}{\Delta t_1} = \frac{20\ ^\circ\text{C}}{5\text{ s}} = 4{,}00\ ^\circ\text{C/s}$$
- A inclinação da rampa do líquido (água) no gráfico $T(t)$ é:
  $$S_{\text{líquido}} = \frac{\Delta T_3}{\Delta t_3} = \frac{100\ ^\circ\text{C}}{50\text{ s}} = 2{,}00\ ^\circ\text{C/s}$$
- Razão entre as inclinações:
  $$\frac{S_{\text{gelo}}}{S_{\text{líquido}}} = \frac{4{,}00}{2{,}00} = 2{,}00$$
Como previsto rigorosamente pela teoria termodinâmica deduzida, como a capacidade térmica da água líquida é o dobro da capacidade térmica do gelo ($C_{\text{água}} / C_{\text{gelo}} = 1{,}0 / 0{,}5 = 2$), a inclinação da rampa do gelo é exatamente duas vezes superior à rampa da água líquida.

---

### Exemplo 2: Caracterização Termofísica de uma Substância Desconhecida a partir de Dados Gráficos
Em uma bancada de ensaios de materiais, um engenheiro químico investiga uma amostra sólida homogênea e desconhecida de massa $m = 200\text{ g}$. A amostra é aquecida a partir do repouso térmico sob pressão atmosférica padrão de $1\text{ atm}$ por uma fonte puramente resistiva cuja potência elétrica útil fornecida é $Pot = 120\text{ W}$ ($120\text{ J/s}$).

O registrador digital de dados monitora o ensaio e gera a seguinte tabela de pontos cronológicos:
- No instante $t = 0\text{ s}$, a temperatura da amostra sólida é $T = 20\ ^\circ\text{C}$.
- No instante $t = 250\text{ s}$, a amostra atinge $T = 70\ ^\circ\text{C}$ e tem início o primeiro patamar perfeitamente horizontal.
- No instante $t = 650\text{ s}$, o patamar horizontal se encerra, e a temperatura volta a se elevar linearmente.
- No instante $t = 1050\text{ s}$, a temperatura da amostra no estado líquido atinge $T = 150\ ^\circ\text{C}$.

Objetivos analíticos:
a) Identificar o ponto de fusão da substância e classificar sua pureza termodinâmica com base no traçado.
b) Calcular o calor específico da substância no estado sólido ($c_{\text{sólido}}$), em unidades do Sistema Internacional ($\text{J/(kg}\cdot\text{K)}$).
c) Determinar o calor latente de fusão da substância ($L_f$), em $\text{J/kg}$.
d) Determinar o calor específico da substância no estado líquido ($c_{\text{líquido}}$), em $\text{J/(kg}\cdot\text{K)}$.

#### Resolução Passo a Passo:

**Item a: Ponto de fusão e classificação da pureza**
- O patamar perfeitamente horizontal inicia-se e mantém-se estável exatamente à temperatura de $T = 70\ ^\circ\text{C}$. Logo, o **ponto de fusão** da substância desconhecida sob $1\text{ atm}$ é $T_{\text{fusão}} = 70\ ^\circ\text{C}$.
- Como a temperatura permanece perfeitamente estacionária durante toda a coexistência sólido-líquido entre $t = 250\text{ s}$ e $t = 650\text{ s}$, a amostra classifica-se termodinamicamente como uma **substância pura** (ou uma mistura eutética perfeita em sua proporção crítica).

**Item b: Calor específico do estado sólido ($c_{\text{sólido}}$)**
1. No intervalo de aquecimento do sólido ($t = 0$ até $t = 250\text{ s}$):
   - Intervalo de tempo: $\Delta t_s = 250 - 0 = 250\text{ s}$.
   - Variação de temperatura: $\Delta T_s = 70 - 20 = 50\ ^\circ\text{C} = 50\text{ K}$.
2. A energia térmica injetada nesse período pela fonte de $120\text{ W}$ é:
   $$Q_s = Pot \cdot \Delta t_s = 120\text{ W} \cdot 250\text{ s} = 30000\text{ J}$$
3. Convertendo a massa para a unidade do SI ($m = 200\text{ g} = 0{,}200\text{ kg}$) e aplicando a Equação Fundamental da Calorimetria:
   $$Q_s = m \cdot c_{\text{sólido}} \cdot \Delta T_s$$
   $$30000\text{ J} = 0{,}200\text{ kg} \cdot c_{\text{sólido}} \cdot 50\text{ K}$$
   $$30000 = 10 \cdot c_{\text{sólido}} \implies c_{\text{sólido}} = \frac{30000}{10} = 3000\text{ J/(kg}\cdot\text{K)}$$
*Conclusão do Item b:* O calor específico da fase sólida é $3000\text{ J/(kg}\cdot\text{K)}$ (equivalente a cerca de $0{,}717\text{ cal/(g}\cdot^\circ\text{C)}$).

**Item c: Calor latente de fusão ($L_f$)**
1. O patamar de fusão perdura do instante $t = 250\text{ s}$ até $t = 650\text{ s}$.
   - Duração da fusão: $\Delta t_{\text{fusão}} = 650 - 250 = 400\text{ s}$.
2. A energia térmica transferida exclusivamente para promover a mudança de fase é:
   $$Q_{\text{fusão}} = Pot \cdot \Delta t_{\text{fusão}} = 120\text{ W} \cdot 400\text{ s} = 48000\text{ J}$$
3. Aplicando a relação do calor latente ($Q = m \cdot L_f$):
   $$48000\text{ J} = 0{,}200\text{ kg} \cdot L_f$$
   $$L_f = \frac{48000\text{ J}}{0{,}200\text{ kg}} = 240000\text{ J/kg} = 2{,}40 \times 10^5\text{ J/kg}$$
*Conclusão do Item c:* O calor latente de fusão da substância é $240000\text{ J/kg}$ (equivalente a cerca de $57{,}4\text{ cal/g}$).

**Item d: Calor específico do estado líquido ($c_{\text{líquido}}$)**
1. No intervalo de aquecimento do líquido ($t = 650\text{ s}$ até $t = 1050\text{ s}$):
   - Intervalo de tempo: $\Delta t_l = 1050 - 650 = 400\text{ s}$.
   - Variação de temperatura: $\Delta T_l = 150 - 70 = 80\ ^\circ\text{C} = 80\text{ K}$.
2. A energia absorvida pelo líquido nesse período é:
   $$Q_l = Pot \cdot \Delta t_l = 120\text{ W} \cdot 400\text{ s} = 48000\text{ J}$$
3. Aplicando a calorimetria para a fase líquida:
   $$Q_l = m \cdot c_{\text{líquido}} \cdot \Delta T_l$$
   $$48000\text{ J} = 0{,}200\text{ kg} \cdot c_{\text{líquido}} \cdot 80\text{ K}$$
   $$48000 = 16 \cdot c_{\text{líquido}} \implies c_{\text{líquido}} = \frac{48000}{16} = 3000\text{ J/(kg}\cdot\text{K)}$$
*Conclusão do Item d:* O calor específico da fase líquida é de $3000\text{ J/(kg}\cdot\text{K)}$. Notavelmente, nessa substância em particular, os calores específicos das fases sólida e líquida coincidiram em magnitude sob essa pressão, o que se reflete em inclinações térmicas idênticas no gráfico.

---

### Exemplo 3: Análise Quantitativa da Sobrefusão com Repique Térmico
Um volume de água pura de massa $m = 100\text{ g}$ é resfriado em um refrigerador de laboratório mantido em repouso mecânico estrito. A amostra atinge a temperatura de $0\ ^\circ\text{C}$ sem se solidificar, prosseguindo no estado líquido sobrefundido até atingir $T_{\text{mín}} = -4\ ^\circ\text{C}$. Nesse instante, uma perturbação externa acidental desencadeia o processo de nucleação rápida, provocando um repique térmico instantâneo que reconduz o sistema de volta a $0\ ^\circ\text{C}$.

Considerando que a liberação de calor nesse processo de cristalização súbita ocorre de forma adiabaticamente quase instantânea (o calor liberado aquece a própria massa do sistema antes que haja perda apreciável para as paredes externas do refrigerador), determine a fração de massa de gelo que se formou durante o repique térmico.

Dados termodinâmicos:
- Calor específico da água líquida: $c_{\text{água}} = 1{,}00\text{ cal/(g}\cdot^\circ\text{C)}$
- Calor latente de fusão da água: $L_f = 80\text{ cal/g}$

#### Resolução Passo a Passo:
1. **Compreensão Física do Salto:**
   Toda a massa de água ($m = 100\text{ g}$) encontrava-se inicialmente a uma temperatura de $-4\ ^\circ\text{C}$. Para que a temperatura dessa massa de $100\text{ g}$ se eleve de $-4\ ^\circ\text{C}$ até $0\ ^\circ\text{C}$, é necessária uma quantidade de calor sensível de aquecimento ($Q_{\text{sensível}}$):
   $$Q_{\text{sensível}} = m \cdot c_{\text{água}} \cdot \Delta T$$
   $$Q_{\text{sensível}} = 100\text{ g} \cdot 1{,}00\text{ cal/(g}\cdot^\circ\text{C)} \cdot [0 - (-4)]\ ^\circ\text{C}$$
   $$Q_{\text{sensível}} = 100 \cdot 1{,}00 \cdot 4 = 400\text{ cal}$$
2. **Origem da Energia:**
   Essa energia térmica não veio do ambiente exterior (que é gélido e absorve calor). Ela proveio exclusivamente do **calor latente de solidificação liberado pela fração de massa de água ($m_{\text{gelo}}$) que se congelou repentinamente**:
   $$Q_{\text{liberado}} = m_{\text{gelo}} \cdot L_f$$
3. **Igualação do Balanço Adiabático Interno:**
   $$m_{\text{gelo}} \cdot L_f = Q_{\text{sensível}}$$
   $$m_{\text{gelo}} \cdot 80\text{ cal/g} = 400\text{ cal}$$
   $$m_{\text{gelo}} = \frac{400}{80} = 5\text{ g}$$
4. **Fração Congelada:**
   $$\text{Fração} = \frac{m_{\text{gelo}}}{m_{\text{total}}} = \frac{5\text{ g}}{100\text{ g}} = 0{,}05 = 5\%$$
*Conclusão do Exemplo 3:* Apenas $5\%$ da massa da água ($5\text{ g}$) precisou se solidificar instantaneamente para liberar calor suficiente para elevar toda a massa restante de volta ao patamar estável de $0\ ^\circ\text{C}$. A partir desse instante, a mistura pastosa de água e cristais de gelo permanece a $0\ ^\circ\text{C}$ no patamar horizontal convencional até que os $95\text{ g}$ restantes terminem de se congelar à taxa normal de perda de calor para o refrigerador.

---

## Erros Comuns

O estudo das curvas térmicas reúne conceitos de calorimetria e interpretação gráfica frequentemente cercados de equívocos conceituais:

| Padrão de Erro | Explicação | Raciocínio Corretivo |
|---|---|---|
| **Confundir inclinação do gráfico com calor específico direto:** Achar que quanto mais inclinada for a rampa de aquecimento, maior é o calor específico da substância. | O estudante associa intuitivamente "linha mais alta e empinada" com "maior grandeza térmica", invertendo a dependência algébrica. | A inclinação no gráfico $T(t)$ representa a taxa de variação de temperatura ($\Delta T/\Delta t = Pot / (m \cdot c)$). Logo, a inclinação é **inversamente proporcional** ao calor específico. Uma substância de alto calor específico (como a água líquida) aquece lentamente e exibe uma rampa pouco inclinada (quase deitada). Rampas íngremes indicam calor específico pequeno e aquecimento rápido. |
| **Achar que patamar horizontal significa ausência de troca de calor:** Supor que, como o termômetro estaciona durante a mudança de fase, a fonte térmica parou de transferir energia para o sistema. | Confusão conceitual clássica entre **temperatura** (grau de agitação térmica) e **calor** (energia térmica em trânsito). O estudante infere erroneamente que temperatura constante implica taxa de calor nula. | A fonte térmica continua transferindo calor ativamente na taxa invariável $Pot$. A energia absorvida durante o patamar não se traduz em energia cinética das partículas, mas sim em **energia potencial intermolecular** gasta na reestruturação do arranjo físico (rompimento ou flexibilização das ligações intermoleculares no calor latente). |
| **Classificar qualquer gráfico com patamar térmico como substância pura:** Assumir de forma precipitada que a existência de um único patamar horizontal em uma curva já comprova que a amostra é uma substância pura. | O estudante memoriza a regra "substância pura tem patamar" e assume a recíproca como verdadeira para qualquer transição isolada. | Misturas eutéticas apresentam patamar constante na fusão (variando na ebulição) e misturas azeotrópicas apresentam patamar constante na ebulição (variando na fusão). Para comprovar que uma amostra é uma substância pura pura através de curvas térmicas, é mandatório observar **dois patamares constantes e independentes** (tanto na fusão quanto na ebulição). |
| **Ignorar a natureza do eixo horizontal ($t$ versus $Q$):** Tratar curvas térmicas sem verificar se a abscissa expressa tempo em minutos ou calor acumulado em Joules/calorias. | Em gráficos onde o eixo horizontal representa o tempo, as inclinações e larguras de patamares só têm correspondência direta com as propriedades intrínsecas da matéria se a potência da fonte for comprovadamente constante. | Se a potência da fonte variar com o tempo, a escala temporal deforma-se. Além disso, quando o eixo horizontal é o calor acumulado $Q$, a largura do patamar de fusão expressa diretamente $m \cdot L_f$, independentemente de qualquer cronômetro ou potência de aquecimento utilizada. Sempre inspecione as unidades do eixo horizontal antes de efetuar cálculos. |
| **Supor simetria absoluta entre curvas de aquecimento e resfriamento na prática:** Acreditar que a curva de resfriamento real é sempre uma inversão linear geométrica perfeita da curva de aquecimento. | O estudante ignora fatores cinéticos de nucleação e a não-linearidade das perdas térmicas para o ambiente externo ditadas pela Lei do Resfriamento de Newton. | Na prática laboratorial, a curva de resfriamento é frequentemente perturbada pelo fenômeno da **sobrefusão** (mergulho térmico metaestável antes da nucleação). Além disso, a perda de calor para o ambiente ocorre a taxas proporcionais à diferença de temperatura com o meio ($Pot_{\text{diss}} \propto T - T_{\text{amb}}$), o que curva os ramos sensíveis em perfis assintóticos exponenciais em vez de retas perfeitas. |

*(Nota de Integração: Usado pelo Mob.me para corrigir proativamente e pelo SPA para gerar alternativas incorretas nos quizzes futuros)*

---

## Conexões Interdisciplinares

A compreensão analítica das curvas de aquecimento e resfriamento fundamenta avanços em múltiplas disciplinas científicas e setores industriais de alta tecnologia:

### 1. Metalurgia, Engenharia de Materiais e a Indústria de Fundição
O projeto de ligas metálicas com propriedades mecânicas avançadas depende diretamente do mapeamento de suas curvas de resfriamento (Tipler e Mosca, 2009, p. 625). Na metalurgia do aço, o controle da taxa de arrefecimento da liga ferro-carbono determina a formação de microestruturas cristalinas distintas (austenita, ferrita, perlita e martensita). 

Ao resfriar bruscamente o aço aquecido (processo de têmpera rápida), os átomos de carbono ficam aprisionados no retículo cúbico do ferro sem tempo hábil para a difusão atômica de equilíbrio, originando uma microestrutura martensítica extraordinariamente dura, porém quebradiça. Um reaquecimento posterior controlado (revenimento) alivia tensões internas e restabelece a ductilidade desejada para ferramentas de corte e eixos de motores. Além disso, a exploração do ponto eutético na solda de estanho-chumbo ($63\%\text{ Sn} + 37\%\text{ Pb}$, fusão isotérmica a $183\ ^\circ\text{C}$) viabilizou o surgimento de toda a manufatura moderna de placas de circuito impresso para dispositivos eletrônicos.

### 2. Gastronomia Molecular e a Física do Chocolate
Na ciência dos alimentos, o controle rigoroso da curva de resfriamento é o segredo de fabricação do chocolate fino de alta qualidade (Hewitt, 2015, p. 320). A manteiga de cacau é uma gordura polimórfica complexa capaz de cristalizar em seis formas estruturais distintas (fases I a VI), cada uma com uma temperatura de fusão diferente.

Apenas a forma cristalina V ($\beta_2$, com ponto de fusão em torno de $34\ ^\circ\text{C}$) confere ao produto sua textura sedosa, superfície brilhante e o estalo sonoro característico (*snap*) ao ser quebrado à temperatura ambiente, derretendo agradavelmente ao contato com a cavidade oral humana ($36\ ^\circ\text{C}$). O processo industrial de **temperagem do chocolate** consiste em seguir uma curva de resfriamento programada: o chocolate é fundido a $45\ ^\circ\text{C}$ para dissolver todos os cristais prévios, resfriado a $27\ ^\circ\text{C}$ para induzir a formação de cristais germinativos das formas IV e V, e reaquecido ligeiramente a $31\ ^\circ\text{C}$ para fundir seletivamente os cristais instáveis da forma IV, preservando exclusivamente a rede cristalina da forma V.

### 3. Meteorologia Sinótica e a Formação de Tempestades de Granizo
Na atmosfera terrestre, gotículas de água de extraordinária pureza presentes no interior de nuvens de grande desenvolvimento vertical (*cumulonimbus*) frequentemente encontram-se em estado de sobrefusão a temperaturas entre $-10\ ^\circ\text{C}$ e $-40\ ^\circ\text{C}$ sem congelar (Halliday et al., 2016, p. 215).

Quando uma dessas gotículas líquidas superresfriadas colide com uma partícula microscópica de poeira ou com um cristal de gelo em suspensão, a nucleação ocorre de forma instantânea. O calor latente liberado no congelamento repentino aquece localmente o cristal, permitindo que novas gotículas líquidas se agreguem à sua superfície antes de se solidificarem. As intensas correntes de ar ascendentes da tempestade fazem o cristal orbitar repetidamente por diferentes estratos térmicos da nuvem, acumulando sucessivas camadas de gelo opaco e transparente, em uma dinâmica idêntica aos ciclos térmicos de laboratório, até que o peso do granizo supere a sustentação das correntes e precipite violentamente em direção ao solo.

### 4. Engenharia Química e os Limites da Destilação de Biocombustíveis
Na produção de etanol a partir da cana-de-açúcar para abastecimento veicular no Brasil, a curva térmica de ebulição da mistura água-etanol define os limites físicos das colunas de destilação industrial (Brasil, 2018, p. 558).

À medida que o mosto fermentado é aquecido nas colunas de destilação fracionada, os vapores enriquecem-se progressivamente no componente de menor ponto de ebulição (etanol puro, $T_{\text{eb}} = 78{,}3\ ^\circ\text{C}$) em relação à água ($T_{\text{eb}} = 100\ ^\circ\text{C}$). No entanto, quando a fração molar atinge a proporção da **mistura azeotrópica** ($96\%$ de etanol em volume), a curva de ebulição forma um patamar constante e a composição do vapor torna-se idêntica à do líquido. Para produzir o etanol anidro ($99{,}5\%$ puro), exigido como aditivo na gasolina brasileira para evitar a separação de fases na presença de umidade, a indústria química precisa contornar a curva azeotrópica convencional por meio de destilação azeotrópica com solventes terciários (como o ciclohexano) ou por separação seletiva através de peneiras moleculares zeolíticas.

---

## Resumo para Revisão

- **Conceito de Curva Térmica:** É a representação gráfica da evolução da temperatura em função do tempo ($T \times t$) ou da energia térmica transferida ($T \times Q$). Sob taxa de calor constante ($Pot$), o eixo do tempo reflete diretamente a quantidade de calor absorvida ou liberada.
- **Rampas e Inclinação (Calor Sensível):** Nos intervalos de aquecimento ou resfriamento de uma única fase, o gráfico apresenta segmentos inclinados governados por $Q = m \cdot c \cdot \Delta T$. A inclinação da rampa é **inversamente proporcional à capacidade térmica** da fase ($\frac{\Delta T}{\Delta t} = \frac{Pot}{m \cdot c}$). Logo, quanto maior o calor específico, menos inclinada é a reta.
- **Patamares de Mudança de Fase (Calor Latente):** Em substâncias puras sob pressão fixa, a temperatura permanece perfeitamente constante durante as transições de fase ($Q = m \cdot L$). A largura temporal do patamar é proporcional ao calor latente de transformação ($\Delta t = \frac{m \cdot L}{Pot}$). Para a água sob $1\text{ atm}$, o patamar de vaporização é cerca de $6{,}75$ vezes mais extenso que o patamar de fusão.
- **Sobrefusão e Repique Térmico:** No resfriamento de líquidos de alta pureza em repouso, a temperatura pode cair abaixo do ponto de solidificação sem cristalização imediata (estado metaestável). Havendo perturbação mecânica, a nucleação rápida libera calor latente que reconduz a temperatura repentinamente ao patamar estável de solidificação.
- **Diagnóstico de Pureza em Gráficos:**
  - *Substâncias Puras:* Apresentam dois patamares perfeitamente horizontais (fusão e ebulição constantes).
  - *Misturas Comuns:* Apresentam faixas variáveis de temperatura tanto na fusão quanto na ebulição.
  - *Misturas Eutéticas:* Apresentam patamar horizontal na fusão e faixa variável na ebulição.
  - *Misturas Azeotrópicas:* Apresentam faixa variável na fusão e patamar horizontal na ebulição.
- **Influência da Pressão:** A elevação da pressão externa sempre desloca o patamar de ebulição para temperaturas superiores (como na panela de pressão). O ponto de fusão diminui com o aumento da pressão para a água líquida devido à sua anomalia de densidade.
- [Próximo Objeto do Currículo: Transmissão de Calor - Condução, Convecção e Irradiação](fis2-c05-obj3-propagacao-calor.md)

---

## Referências

- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (Ensino Médio): Área de Ciências da Natureza e suas Tecnologias. Brasília: MEC, 2018.
- HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. Fundamentos de Física, Volume 2: Gravitação, Ondas e Termodinâmica. 10. ed. Rio de Janeiro: LTC, 2016.
- HEWITT, Paul G. Física Conceitual. 12. ed. Porto Alegre: Bookman, 2015.
- NUSSENZVEIG, Herch Moysés. Curso de Física Básica, Volume 2: Fluidos, Oscilações e Ondas, Calor. 5. ed. São Paulo: Blucher, 2014.
- SEARS, Francis Weston; ZEMANSKY, Mark Waldo; YOUNG, Hugh D.; FREEDMAN, Roger A. Física II: Termodinâmica e Ondas. 12. ed. São Paulo: Addison Wesley, 2008.
- TIPLER, Paul Allen; MOSCA, Gene. Física para Cientistas e Engenheiros, Volume 1: Mecânica, Oscilações e Ondas, Termodinâmica. 6. ed. Rio de Janeiro: LTC, 2009.

---

> **Nota do Arquiteto:** Este e-book é 100% teórico e atua como Fonte da Verdade para a modelagem dos nós de aprendizado do Mob.me e do ecossistema RAG da Educamob. As questões de exercícios correspondentes inteiramente a este Objeto de Conhecimento deverão ser geradas posteriormente em um arquivo markdown independente (`fis2-c05-obj2-curvas-aquecimento-exercicios.md`) utilizando a arquitetura da inteligência **Exercise Creator**.

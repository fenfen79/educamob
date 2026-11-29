---
série: "2ª Série EM"
disciplina: "Física"
unidade_temática: "Ondulatória e Fenômenos Ondulatórios"
objeto_de_conhecimento: "Equação Fundamental da Ondulatória e Propagação de Pulsos"
habilidades: "EM13CNT301, EM13CNT302, EM13CNT303"
pré-requisitos: "Conceito de movimento periódico, frequência e período no movimento circular uniforme (MCU), cinemática escalar do movimento retilíneo uniforme (MRU), forças mecânicas (tração) e leis de Newton."
nível_dificuldade: "Intermediário"
tempo_estimado_de_leitura: "45 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["equação fundamental da ondulatória", "propagação de pulsos", "comprimento de onda", "frequência", "período", "fórmula de Taylor", "densidade linear", "cordas tensas", "reflexão de pulsos", "inversão de fase"]
fonte_bibliografica: "Base Nacional Comum Curricular (BRASIL, 2018); ALVARENGA, Beatriz; MÁXIMO, Antônio (2018); HALLIDAY, David; RESNICK, Robert; WALKER, Jearl (2016); HECHT, Eugene (2017); NUSSENZVEIG, Herch Moysés (2014); TIPLER, Paul Allen; MOSCA, Gene (2009)."
---

# Equação Fundamental da Ondulatória e Propagação de Pulsos

## Conceitos

### 1. Definição Epistemológica de Onda e Pulso

No estudo da Física Clássica, a matéria e a energia interagem e propagam-se no espaço por meio de dois mecanismos fundamentais: o transporte corpuscular (partículas dotadas de massa que se deslocam de uma região para outra) e o transporte ondulatório. Uma **onda** é definida conceitualmente como uma perturbação ou oscilação periódica que se propaga através de um meio material ou pelo vácuo, transportando **energia e quantidade de movimento**, mas **sem transportar matéria** (ALVARENGA; MÁXIMO, 2018, p. 240).

Para compreender a gênese desse fenômeno, deve-se inicialmente isolar a menor unidade estrutural de uma perturbação: o **pulso de onda**. Um pulso é uma perturbação mecânica ou eletromagnética solitária, transitória e de curta duração provocada em um meio por uma fonte externa. Quando uma mão agita rapidamente a extremidade esticada de uma corda verticalmente e retorna à posição de repouso, uma deformação localizada é criada e desloca-se ao longo do comprimento da corda. As partículas que constituem o meio material sofrem apenas oscilações em torno de suas posições de equilíbrio estático; nenhuma porção de matéria acompanha a perturbação em seu deslocamento longitudinal (HALLIDAY; RESNICK; WALKER, 2016, p. 112).

Quando a fonte excitadora não cessa após um único impulso, mas passa a realizar oscilações periódicas contínuas no tempo — tipicamente um Movimento Harmônico Simples (MHS) —, a perturbação gerada assume uma configuração espacial repetitiva e regular, denominada **trem de ondas** ou **onda periódica** (NUSSENZVEIG, 2014, p. 82). A Base Nacional Comum Curricular enfatiza a importância de compreender as relações dinâmicas e energéticas que caracterizam essas transmissões no universo físico (BRASIL, 2018, p. 556).

---

### 2. Classificação Geral das Ondas

A fenomenologia ondulatória é estruturada analiticamente de acordo com três critérios fundamentais:

#### A) Quanto à Natureza Física da Perturbação
1. **Ondas Mecânicas:** São perturbações que exigem a presença de um meio material deformável (sólido, líquido ou gasoso) dotado de elasticidade e inércia para se propagarem. O mecanismo de propagação reside na interação intermolecular: quando uma partícula do meio é afastada de sua posição de equilíbrio, as forças intermoleculares atuam como molas restauradoras, transmitindo gradativamente a perturbação às partículas adjacentes. Consequentemente, **ondas mecânicas jamais se propagam no vácuo**. Exemplos paradigmáticos incluem as ondas em cordas vibrantes, ondas sonoras, ondas sísmicas e as ondas geradas na superfície de um lago (TIPLER; MOSCA, 2009, p. 488).
2. **Ondas Eletromagnéticas:** São perturbações causadas por cargas elétricas aceleradas, constituídas pela oscilação mútua e sincronizada de um vetor campo elétrico ($\vec{E}$) e de um vetor campo magnético ($\vec{B}$) ortogonais entre si e simultaneamente perpendiculares à direção de propagação. Devido à sua natureza de autoconservação expressa pelo eletromagnetismo clássico, **as ondas eletromagnéticas não necessitam de suporte material** e propagam-se com máxima velocidade no vácuo, onde assumem o valor universal da velocidade da luz: $c \approx 3{,}0 \times 10^8\text{ m/s}$. Exemplos incluem a luz visível, ondas de rádio, micro-ondas, radiação infravermelha, radiação ultravioleta, raios X e raios gama (HECHT, 2017, p. 156).

#### B) Quanto à Direção de Oscilação em Relação à Propagação
1. **Ondas Transversais:** Caracterizam-se quando a direção do movimento de oscilação das partículas do meio é **perpendicular** à direção de propagação da energia da onda. É o caso clássico de uma corda esticada onde o operador agita a ponta para cima e para baixo no eixo vertical ($y$), enquanto o pulso propaga-se horizontalmente no eixo longitudinal ($x$). Todas as ondas eletromagnéticas são rigorosamente transversais no espaço livre (ALVARENGA; MÁXIMO, 2018, p. 241).
2. **Ondas Longitudinais:** Ocorrem quando a oscilação das partículas do meio se dá na **mesma direção** em que a perturbação se desloca. As partículas vibram para frente e para trás em torno de seus pontos de equilíbrio, gerando regiões sucessivas de compressão (alta densidade e pressão) e rarefação (baixa densidade e pressão). O som propagando-se em fluidos (como o ar e a água) e as ondas elásticas de compressão em molas helicoidais são exemplos de ondas puramente longitudinais (HALLIDAY; RESNICK; WALKER, 2016, p. 113).
3. **Ondas Mistas:** Apresentam oscilações mecânicas com componentes simultaneamente perpendiculares e paralelas à propagação. O exemplo mais notável ocorre nas ondas superficiais em líquidos: as moléculas de água executam trajetórias elípticas ou circulares fechadas à medida que a frente de onda avança (NUSSENZVEIG, 2014, p. 84).

#### C) Quanto ao Número de Dimensões Espaciais de Propagação
1. **Unidimensionais:** Propagam-se ao longo de uma única linha geométrica (espaço unidimensional), como os pulsos guiados em uma corda ou fio retilíneo.
2. **Bidimensionais:** Propagam-se sobre uma superfície plana ou curva (duas dimensões), como as perturbações circulares formadas na superfície tranquila da água após a queda de uma gota.
3. **Tridimensionais:** Propagam-se em todas as direções do espaço tridimensional, gerando superfícies esféricas de fase (frentes de onda), a exemplo do som emitido por uma fonte pontual isotrópica no ar atmosférico ou da luz irradiada por uma lâmpada estelar (HECHT, 2017, p. 158).

---

### 3. Grandezas Caracterizadoras de uma Onda Periódica

Para descrever quantitativamente o perfil espacial e temporal de uma onda harmônica contínua, definem-se os seguintes parâmetros físicos fundamentais:

```
    Eixo y (Elongação)
      ^
      |         Crista
    +A|           /\                  /\
      |          /  \                /  \
     0+---------/----\--------------/----\---------> Eixo x (Posição)
      |        /      \            /      \
    -A|       /        \          /        \
      |                 \/                  \/
      |                Vale
      |
      |<---------- Comprimento de Onda (lambda) ---------->|
```

1. **Cristas e Vales:** Em uma onda transversal, as cristas correspondem às regiões ou pontos que exibem a máxima elongação positiva em relação à posição de repouso (equilíbrio mecânico). Os vales (ou depressões) são os pontos correspondentes à máxima elongação negativa (ALVARENGA; MÁXIMO, 2018, p. 242). Em ondas longitudinais, equivalem, respectivamente, aos centros de compressão máxima e de rarefação máxima.
2. **Amplitude ($A$):** Corresponde ao módulo do deslocamento máximo de uma partícula do meio a partir da sua posição de equilíbrio estático até o topo de uma crista ou o fundo de um vale:
   $$A = |y_{\text{máx}}|$$
   No Sistema Internacional de Unidades (SI), a amplitude é medida em **metros** ($\text{m}$). A amplitude é a grandeza diretamente ligada à **intensidade** e à **energia** mecânica transportada pela onda: em sistemas elásticos lineares, a taxa de transferência de energia média por unidade de tempo é proporcional ao quadrado da amplitude ($E \propto A^2$).
3. **Período ($T$):** É o intervalo de tempo necessário para que um ponto qualquer do meio realize uma oscilação completa (um ciclo completo de ida e volta) em torno de sua posição média de equilíbrio. Representa também o tempo que a onda leva para avançar no espaço uma distância equivalente a um comprimento de onda. No SI, o período é mensurado em **segundos** ($\text{s}$) (TIPLER; MOSCA, 2009, p. 489).
4. **Frequência ($f$):** É o número de oscilações completas, ciclos ou vibrações efetuadas pela fonte emissora por unidade de tempo:
   $$f = \frac{N}{\Delta t}$$
   Como cada ciclo completo demanda o intervalo de tempo correspondente a um período ($T$), a relação matemática direta e invariável entre a frequência e o período é expressa pelo inverso temporal:
   $$f = \frac{1}{T} \iff T = \frac{1}{f}$$
   No SI, a unidade de frequência é o ciclo por segundo, denominada formalmente de **hertz** ($\text{Hz}$), em homenagem ao físico alemão Heinrich Hertz:
   $$1\text{ Hz} = 1\text{ s}^{-1}$$
5. **Comprimento de Onda ($\lambda$):** É a menor distância espacial ao longo da direção de propagação entre dois pontos consecutivos que se encontram rigorosamente no mesmo estado de vibração mecânica, isto é, em **concordância de fase**. Geometrizando, corresponde à distância em linha reta entre duas cristas sucessivas, entre dois vales sucessivos ou à extensão longitudinal de um ciclo senoidal completo. No SI, o comprimento de onda é medido em **metros** ($\text{m}$) (HALLIDAY; RESNICK; WALKER, 2016, p. 114).

---

### 4. Dedução Rigorosa da Equação Fundamental da Ondulatória

A velocidade de propagação ($v$) de uma perturbação ondulatória quantifica a rapidez com que a crista de uma onda, uma frente de fase ou um pulso de energia viaja através do espaço.

Em um meio físico homogêneo (cujas propriedades são idênticas em todos os pontos espaciais) e isótropo (cujas propriedades independem da orientação direcional considerada), cada fase da perturbação avança em linha reta com rapidez invariável no tempo. Dessa forma, podemos modelar o deslocamento da crista com base na definição cinemática escalar da **velocidade do movimento retilíneo uniforme (MRU)** (ALVARENGA; MÁXIMO, 2018, p. 245):

$$v = \frac{\Delta s}{\Delta t}$$

Consideremos agora a dinâmica temporal de geração da onda periódica:
- Quando a fonte osciladora executa exatamente **um ciclo completo**, o intervalo de tempo decorrido no cronômetro é igual a um período:
  $$\Delta t = T$$
- Durante esse mesmo intervalo de tempo de um ciclo completo, a perturbação viajou pelo meio material afastando-se da fonte por uma distância física igual a exatamente **um comprimento de onda**:
  $$\Delta s = \lambda$$

Substituindo esses termos físicos diretamente na equação da velocidade escalar média:

$$v = \frac{\lambda}{T}$$

Sabendo que a frequência ($f$) é analiticamente definida como o inverso do período temporal ($f = \frac{1}{T}$), podemos reescrever a relação multiplicativa isolando as grandezas de forma elegante:

$$v = \lambda \cdot \left(\frac{1}{T}\right)$$

Substituindo $\frac{1}{T}$ por $f$, obtém-se a consagrada **Equação Fundamental da Ondulatória**:

$$v = \lambda \cdot f$$

#### Implicações Conceituais Fundamentais da Equação:

1. **A Velocidade de Propagação é Propriedade do Meio:**
   A velocidade de uma onda ($v$) **não é determinada pela sua frequência nem pela sua amplitude**, mas unicamente pela constituição física, densidade, elasticidade, tensão interna e temperatura do meio em que se propaga (em meios não-dispersivos). Uma vez definido o meio físico de propagação, o valor da velocidade escalar $v$ torna-se rigorosamente fixo e constante (NUSSENZVEIG, 2014, p. 85).
2. **Proporcionalidade Inversa entre Comprimento de Onda e Frequência:**
   Se a onda continua a viajar dentro do mesmo meio material homogêneo, a velocidade $v$ permanece invariável. Consequentemente, o produto $\lambda \cdot f$ deve manter-se constante:
   $$\lambda = \frac{v}{f}$$
   Isso estabelece que, em um dado meio de propagação, o comprimento de onda ($\lambda$) e a frequência ($f$) são grandezas **inversamente proporcionais**. Fontes sonoras ou eletromagnéticas de frequência mais elevada produzem ondas com comprimentos espaciais mais curtos; inversamente, oscilações de baixa frequência produzem ondas espacialmente mais longas (TIPLER; MOSCA, 2009, p. 490).
3. **Invariância da Frequência na Mudança de Meio (Refração):**
   A frequência ($f$) é uma assinatura indelével da fonte osciladora original. Quando uma onda passa de um meio de propagação 1 para um meio 2 diferente (fenômeno da refração), a sua frequência permanece **rigorosamente inalterada** ($f_1 = f_2 = f$). Como o meio mudou, a velocidade de propagação é alterada de $v_1$ para $v_2$. Para compensar essa alteração na velocidade mantendo a frequência idêntica, o comprimento de onda ajusta-se proporcionalmente:
   $$\frac{v_1}{\lambda_1} = \frac{v_2}{\lambda_2} = f$$
   Portanto, se uma onda penetra em um meio no qual sua velocidade de propagação dobra, o seu comprimento de onda espacial sofrerá exatamente uma duplicação.

---

### 5. Propagação de Pulsos em Cordas Tensas: A Fórmula de Taylor

Para investigar a mecânica de propagação unidimensional em meios materiais deformáveis, considere uma corda flexível e inextensível, de seção reta constante, esticada horizontalmente sob a ação de uma força tensora de intensidade $F$.

#### A) Densidade Linear de Massa ($\mu$)
A inércia de um corpo unidimensional não é adequadamente descrita pela sua massa total isolada nem pela sua densidade volumétrica ordinária, mas sim pela distribuição de massa ao longo de sua extensão longitudinal. Define-se a **densidade linear de massa** ($\mu$) como a razão entre a massa total da corda ($m$) e o seu respectivo comprimento total ($L$) (ALVARENGA; MÁXIMO, 2018, p. 246):

$$\mu = \frac{m}{L}$$

No Sistema Internacional de Unidades (SI):
- A massa $m$ é expressa em **quilogramas** ($\text{kg}$).
- O comprimento $L$ é expresso em **metros** ($\text{m}$).
- Portanto, a unidade padrão de densidade linear é o **quilograma por metro** ($\text{kg/m}$).

Pode-se também expressar a densidade linear a partir da densidade volumétrica do material ($\rho$) e da área de sua seção transversal cilíndrica de raio $r$ ($A_{\text{seção}} = \pi r^2$):
Como $m = \rho \cdot V = \rho \cdot (A_{\text{seção}} \cdot L)$, temos:

$$\mu = \frac{\rho \cdot A_{\text{seção}} \cdot L}{L} = \rho \cdot A_{\text{seção}} = \rho \cdot \pi r^2$$

Dessa formulação deduz-se que cordas confeccionadas com o mesmo polímero ou metal, porém com maior calibre (maior raio $r$ ou maior diâmetro), possuem densidades lineares substancialmente mais elevadas.

#### B) A Formulação Matemática de Brook Taylor
No início do século XVIII, o matemático e filósofo natural britânico Brook Taylor (1685–1731) determinou analiticamente que a velocidade de propagação $v$ de um pulso transversal em uma corda homogênea sob tração depende exclusivamente da força de tração mecânica aplicada ($F$) e da inércia linear do meio ($\mu$), originando a chamada **Fórmula de Taylor** (HALLIDAY; RESNICK; WALKER, 2016, p. 116):

$$v = \sqrt{\frac{F}{\mu}}$$

Onde:
- $v$ é a velocidade de propagação do pulso transversal, medida em metros por segundo ($\text{m/s}$).
- $F$ é o módulo da força de tração estática que estica a corda, medido em newtons ($\text{N}$).
- $\mu$ é a densidade linear de massa da corda, medida em quilogramas por metro ($\text{kg/m}$).

#### C) Dedução Algébrica por Análise Dimensional (Ensino Médio)
É possível deduzir a estrutura funcional exata da Fórmula de Taylor aplicando os princípios fundamentais da Análise Dimensional formulada por John William Strutt (Lord Rayleigh), sem recorrer a cálculo diferencial universitário.

Assumimos como hipótese física que a velocidade de propagação $v$ é uma função puramente mecânica que depende de uma constante adimensional $k$, da intensidade da força de tração $F$ elevada a um expoente real $\alpha$, e da densidade linear de massa $\mu$ elevada a um expoente real $\beta$:

$$v = k \cdot F^\alpha \cdot \mu^\beta$$

As equações dimensionais das grandezas fundamentais no Sistema Internacional — Comprimento ($\text{L}$), Massa ($\text{M}$) e Tempo ($\text{T}$) — são dadas por:
1. Velocidade escalar:
   $$[v] = \text{L} \cdot \text{T}^{-1}$$
2. Força de tração (Segunda Lei de Newton: Força = Massa $\times$ Aceleração):
   $$[F] = \text{M} \cdot \text{L} \cdot \text{T}^{-2}$$
3. Densidade linear de massa (Massa / Comprimento):
   $$[\mu] = \text{M} \cdot \text{L}^{-1}$$

Substituindo essas fórmulas dimensionais na relação hipotética (e sabendo que $k$ é uma constante numérica pura, logo $[k] = 1$):

$$\text{L} \cdot \text{T}^{-1} = (\text{M} \cdot \text{L} \cdot \text{T}^{-2})^\alpha \cdot (\text{M} \cdot \text{L}^{-1})^\beta$$

Agrupando os termos das grandezas fundamentais nas bases correspondentes no membro direito da igualdade:

$$\text{M}^0 \cdot \text{L}^1 \cdot \text{T}^{-1} = \text{M}^{\alpha + \beta} \cdot \text{L}^{\alpha - \beta} \cdot \text{T}^{-2\alpha}$$

Para que a equação seja fisicamente homogênea e dimensionalmente válida, os expoentes de cada dimensão fundamental em ambos os lados da equação devem ser identicamente iguais. Estabelece-se o seguinte sistema linear de três equações algébricas:
- Para a dimensão de Massa ($\text{M}$):
  $$\alpha + \beta = 0 \implies \beta = -\alpha$$
- Para a dimensão de Tempo ($\text{T}$):
  $$-2\alpha = -1 \implies \alpha = \frac{1}{2}$$
- Substituindo $\alpha = \frac{1}{2}$ na relação da massa:
  $$\beta = -\frac{1}{2}$$
- Para a dimensão de Comprimento ($\text{L}$), verificamos a consistência:
  $$\alpha - \beta = \frac{1}{2} - \left(-\frac{1}{2}\right) = \frac{1}{2} + \frac{1}{2} = 1$$
  A equação satisfaz perfeitamente a consistência dimensional.

Substituindo os valores encontrados de $\alpha$ e $\beta$ na expressão original:

$$v = k \cdot F^{1/2} \cdot \mu^{-1/2} = k \cdot \frac{F^{1/2}}{\mu^{1/2}} = k \cdot \sqrt{\frac{F}{\mu}}$$

A mecânica newtoniana clássica demonstra rigorosamente, através da aplicação da Segunda Lei de Newton a um pequeno segmento curvilíneo de corda submetido a uma aceleração centrípeta em um referencial solidário ao pulso, que a constante adimensional $k$ é exatamente igual a $1$ ($k = 1$) (NUSSENZVEIG, 2014, p. 86). Com isso, consolida-se a expressão:

$$v = \sqrt{\frac{F}{\mu}}$$

#### D) Análise Física e Dinâmica do Resultado
A Fórmula de Taylor sintetiza de forma transparente a disputa microscópica entre duas propriedades mecânicas fundamentais do meio:
1. **Papel da Elasticidade Restauradora ($F$):** A força de tração $F$ atua como o agente mecânico responsável por puxar as partículas adjacentes de volta à linha de equilíbrio. Quanto mais tensa estiver a corda, maior será a componente vertical da força restauradora atuando sobre cada segmento oscilante, resultando em acelerações transversais maiores e, portanto, em uma transmissão muito mais célere da perturbação para o segmento seguinte ($v$ cresce com a raiz de $F$).
2. **Papel da Inércia do Meio ($\mu$):** A densidade linear $\mu$ quantifica a inércia, isto é, a oposição das partículas do meio à mudança de seu estado de repouso ou movimento. Segmentos de corda mais massivos (maior $\mu$) exigem forças maiores para acelerar e demoram mais tempo para responder à tração mecânica, retardando o processo de propagação ($v$ decresce com o inverso da raiz de $\mu$) (HECHT, 2017, p. 162).

---

### 6. Reflexão e Transmissão de Pulsos em Meios Unidimensionais

Ao se propagar por uma corda, um pulso pode encontrar uma descontinuidade física no meio, tal como uma extremidade ou uma emenda com outra corda de propriedades distintas. O comportamento do pulso diante dessas fronteiras é governado pelas Leis de Newton e pelo princípio de conservação da energia mecânica.

```
A) Extremidade Fixa (Inversão de Fase):
Pulso Incidente (para a direita):  ----/\--------[FIXO]
Pulso Refletido (para a esquerda): ----\/--------[FIXO]

B) Extremidade Livre (Concordância de Fase):
Pulso Incidente (para a direita):  ----/\--------o (haste)
Pulso Refletido (para a esquerda): ----/\--------o (haste)
```

#### A) Reflexão em Extremidade Fixa: Inversão de Fase
Considere uma corda cuja extremidade final está rigidamente presa a uma parede fixa e inamovível. Quando uma crista (pulso positivo orientado para cima) atinge o ponto de fixação:
1. A corda, ao se deslocar para cima, exerce uma força vertical ascendente sobre a parede ($\vec{F}_{\text{corda}\to\text{parede}}$).
2. Pela **Terceira Lei de Newton (Ação e Reação)**, a parede imóvel reage instantaneamente sobre a corda, exercendo sobre ela uma força de idêntica intensidade e direção, porém com **sentido oposto, isto é, dirigida para baixo** ($\vec{F}_{\text{parede}\to\text{corda}}$) (ALVARENGA; MÁXIMO, 2018, p. 248).
3. Essa força de reação puxa o segmento adjacente da corda bruscamente para baixo, criando um pulso refletido invertido (um vale).

**Conclusão Física:** Na reflexão de um pulso em extremidade rígida/fixa, há **inversão de fase** (uma defasagem angular de $\pi\text{ rad}$ ou $180^\circ$). Como o meio de retorno é a mesma corda sob a mesma tração, o módulo da velocidade ($v$), o comprimento do pulso e a sua forma geométrica permanecem rigorosamente os mesmos (em meio ideal sem perdas dissipativas).

#### B) Reflexão em Extremidade Livre: Concordância de Fase
Considere agora que a extremidade da corda termina em um anel leve, de massa desprezível, que desliza sem atrito ao longo de uma haste vertical lubrificada.
1. Ao chegar à haste, o pulso faz o anel subir. Como não há força de restrição rígida prendendo o anel na vertical, ele se move para cima por inércia até atingir uma altura máxima igual ao dobro da amplitude incidente ($2A$).
2. Ao atingir o ponto máximo, a tensão da corda puxa o anel de volta para a posição central. Como nenhuma força externa empurrou a ponta da corda para o semiplano inferior (abaixo da linha neutra), o pulso gerado de volta mantém a mesma concavidade original.

**Conclusão Física:** Na reflexão de um pulso em extremidade livre, o pulso reflete-se **em concordância de fase** (sem inversão de fase). Uma crista incidente retorna como uma crista refletida (TIPLER; MOSCA, 2009, p. 492).

#### C) Junção de Cordas de Densidades Distintas: Transmissão e Reflexão Parciais
Considere duas cordas longas, 1 e 2, emendadas firmemente e mantidas sob a mesma força de tração mecânica $F$. Um pulso incidente é gerado na corda 1 e viaja em direção à junção.

Ao atingir o ponto de transição, a energia do pulso incidente divide-se: uma fração é transmitida para a corda 2 e outra fração é refletida de volta pela corda 1.

**Regra Universal da Transmissão:** O pulso transmitido **NUNCA sofre inversão de fase**, independentemente das cordas envolvidas. Se o pulso incidente for uma crista, o pulso transmitido será sempre uma crista. Isso ocorre porque o ponto de junção é comum a ambas as cordas e se move simultaneamente no mesmo sentido sob a ação da continuidade física da matéria (HALLIDAY; RESNICK; WALKER, 2016, p. 118).

O pulso refletido, todavia, depende criticamente da relação de densidades lineares:

1. **Incidência da Corda Menos Densa para a Mais Densa ($\mu_1 < \mu_2$):**
   - A corda 2 é mais massiva e "pesada", oferecendo grande inércia à perturbação.
   - O ponto de emenda atua quase como uma **extremidade fixa** para a corda leve 1.
   - O pulso **refletido sofre inversão de fase** (crista retorna como vale).
   - O pulso **transmitido segue em fase** (crista).
   - Como $\mu_2 > \mu_1$ e $F$ é constante, a velocidade na corda 2 é menor: $v_2 = \sqrt{F/\mu_2} < v_1 = \sqrt{F/\mu_1}$. O pulso na corda 2 propaga-se mais lentamente e com perfil espacial mais estreito ($\lambda_2 < \lambda_1$).
2. **Incidência da Corda Mais Densa para a Menos Densa ($\mu_1 > \mu_2$):**
   - A corda 2 é mais leve e possui menor inércia.
   - O ponto de emenda atua quase como uma **extremidade livre** para a corda pesada 1.
   - O pulso **refletido retorna em concordância de fase** (sem inversão de fase; crista retorna como crista).
   - O pulso **transmitido segue em fase** (crista).
   - Como $\mu_2 < \mu_1$, a velocidade na corda 2 é maior: $v_2 > v_1$. O pulso transmitido ganha velocidade e torna-se espacialmente mais alargado ($\lambda_2 > \lambda_1$).

---

## Exemplos (Na Prática)

### Exemplo 1: Dedução Analítica da Propagação de uma Onda Harmônica e Análise da Refração Acústica

**Contexto Físico:** Uma fonte emissora de alta precisão situada na atmosfera emite uma onda mecânica sonora de frequência $f = 680\text{ Hz}$. Sabe-se que, nas condições de temperatura ambiente do ar ($20^\circ\text{C}$), a velocidade de propagação do som é $v_{\text{ar}} = 340\text{ m/s}$. Essa onda sonora atinge perpendicularmente a superfície de uma represa de água doce e penetra no meio líquido, onde a velocidade de propagação do som atinge $v_{\text{água}} = 1496\text{ m/s}$.

Deseja-se realizar o estudo analítico detalhado das seguintes grandezas:
1. O período temporal de oscilação da onda no ar.
2. O comprimento de onda do som no ar.
3. A frequência e o comprimento de onda do som no interior da água.
4. A razão comparativa entre os comprimentos de onda nos dois meios materiais.

**Resolução Passo a Passo:**

*Passo 1: Determinação do período de oscilação ($T$)*
A relação entre período e frequência é dada por:
$$T = \frac{1}{f}$$
Substituindo a frequência da fonte $f = 680\text{ Hz}$:
$$T = \frac{1}{680\text{ s}^{-1}} \approx 0{,}00147\text{ s} = 1{,}47\text{ ms}$$
O período é uma característica intrínseca do ciclo temporal e depende apenas da fonte de emissão.

*Passo 2: Determinação do comprimento de onda no ar ($\lambda_{\text{ar}}$)*
Utilizando a Equação Fundamental da Ondulatória:
$$v_{\text{ar}} = \lambda_{\text{ar}} \cdot f \implies \lambda_{\text{ar}} = \frac{v_{\text{ar}}}{f}$$
Substituindo os valores conhecidos:
$$\lambda_{\text{ar}} = \frac{340\text{ m/s}}{680\text{ s}^{-1}} = 0{,}50\text{ m} = 50\text{ cm}$$
Portanto, a distância física entre duas cristas consecutivas da onda sonora no ar é de exatamente $0{,}50$ metro.

*Passo 3: Determinação das grandezas no interior da água ($f_{\text{água}}$ e $\lambda_{\text{água}}$)*
Ao sofrer o fenômeno da refração (mudança de meio de propagação), a frequência da onda permanece **rigorosamente constante**, pois o ritmo temporal de oscilação das moléculas é ditado pela fonte geradora:
$$f_{\text{água}} = f = 680\text{ Hz}$$
Aplicando novamente a Equação Fundamental da Ondulatória para o meio aquático:
$$v_{\text{água}} = \lambda_{\text{água}} \cdot f \implies \lambda_{\text{água}} = \frac{v_{\text{água}}}{f}$$
Substituindo a velocidade do som na água e a frequência invariável:
$$\lambda_{\text{água}} = \frac{1496\text{ m/s}}{680\text{ s}^{-1}} = 2{,}20\text{ m}$$

*Passo 4: Razão analítica entre os comprimentos de onda*
Calculando a proporção direta entre os comprimentos de onda:
$$\frac{\lambda_{\text{água}}}{\lambda_{\text{ar}}} = \frac{2{,}20\text{ m}}{0{,}50\text{ m}} = 4{,}4$$
Comparando com a razão entre as velocidades de propagação:
$$\frac{v_{\text{água}}}{v_{\text{ar}}} = \frac{1496\text{ m/s}}{340\text{ m/s}} = 4{,}4$$
Constata-se matematicamente que $\frac{\lambda_{\text{água}}}{\lambda_{\text{ar}}} = \frac{v_{\text{água}}}{v_{\text{ar}}}$, demonstrando de forma irrefutável que a alteração da velocidade de propagação na refração acarreta uma variação estritamente proporcional no comprimento de onda espacial.

---

### Exemplo 2: Aplicação da Fórmula de Taylor e Efeito do Tensionamento Mecânico

**Contexto Físico:** Uma corda de violão confeccionada em náilon possui comprimento total $L = 65\text{ cm} = 0{,}65\text{ m}$ e massa total $m = 1{,}3\text{ g} = 1{,}3 \times 10^{-3}\text{ kg}$. A corda é montada no instrumento e esticada por uma tarraxa que aplica uma força de tração estática de módulo $F_1 = 80\text{ N}$. Posteriormente, o músico ajusta a afinação aumentando a força de tração para $F_2 = 125\text{ N}$.

Deseja-se determinar:
1. A densidade linear de massa ($\mu$) da corda de violão.
2. A velocidade inicial de propagação de um pulso transversal ($v_1$).
3. A nova velocidade de propagação ($v_2$) após o retensionamento da corda.
4. A variação percentual ocorrida na velocidade de propagação.

**Resolução Passo a Passo:**

*Passo 1: Cálculo da densidade linear de massa ($\mu$)*
A densidade linear é dada pela razão entre a massa da corda e o seu comprimento:
$$\mu = \frac{m}{L}$$
Substituindo os valores devidamente convertidos para o Sistema Internacional:
$$\mu = \frac{1{,}3 \times 10^{-3}\text{ kg}}{0{,}65\text{ m}} = 2{,}0 \times 10^{-3}\text{ kg/m}$$
Isso significa que cada metro dessa corda de náilon possui uma inércia de $2{,}0$ gramas.

*Passo 2: Cálculo da velocidade inicial de propagação ($v_1$)*
Aplicando a Fórmula de Taylor com a tração $F_1 = 80\text{ N}$:
$$v_1 = \sqrt{\frac{F_1}{\mu}} = \sqrt{\frac{80\text{ N}}{2{,}0 \times 10^{-3}\text{ kg/m}}}$$
Calculando a divisão no interior do radical:
$$\frac{80}{0{,}002} = 40000\text{ m}^2/\text{s}^2$$
Extraindo a raiz quadrada:
$$v_1 = \sqrt{40000} = 200\text{ m/s}$$
Portanto, sob uma tração de $80\text{ N}$, um pulso transversal viaja ao longo da corda com rapidez de $200\text{ m/s}$.

*Passo 3: Cálculo da nova velocidade de propagação ($v_2$)*
Com a nova tração $F_2 = 125\text{ N}$, a densidade linear permanece inalterada ($\mu = 2{,}0 \times 10^{-3}\text{ kg/m}$):
$$v_2 = \sqrt{\frac{F_2}{\mu}} = \sqrt{\frac{125\text{ N}}{2{,}0 \times 10^{-3}\text{ kg/m}}} = \sqrt{62500\text{ m}^2/\text{s}^2} = 250\text{ m/s}$$

*Passo 4: Análise da variação percentual*
A variação percentual da velocidade ($\Delta v\%$) é obtida pela relação:
$$\Delta v\% = \left(\frac{v_2 - v_1}{v_1}\right) \times 100\% = \left(\frac{250 - 200}{200}\right) \times 100\% = \left(\frac{50}{200}\right) \times 100\% = 25\%$$
Observe que a tração aumentou de $80\text{ N}$ para $125\text{ N}$, o que representa um aumento de:
$$\left(\frac{125}{80} - 1\right) \times 100\% = (1{,}5625 - 1) \times 100\% = 56{,}25\%$$
Como $v \propto \sqrt{F}$, a razão entre as velocidades é:
$$\frac{v_2}{v_1} = \sqrt{\frac{F_2}{F_1}} = \sqrt{1{,}5625} = 1{,}25$$
O que confirma analiticamente um incremento de exatamente $25\%$ na velocidade de propagação do pulso.

---

### Exemplo 3: Transmissão e Reflexão em Junção de Cordas com Frequência Contínua

**Contexto Físico:** Uma corda flexível $A$, com densidade linear $\mu_A = 0{,}04\text{ kg/m}$, é emendada na ponta de uma corda $B$, com densidade linear $\mu_B = 0{,}16\text{ kg/m}$. O conjunto encontra-se esticado horizontalmente sob uma tração uniforme de $F = 36\text{ N}$. Um gerador harmônico acoplado à extremidade livre da corda $A$ vibra com frequência fixa de $f = 15\text{ Hz}$, enviando trens de onda contínuos em direção à emenda.

Deseja-se determinar:
1. As velocidades de propagação das ondas nas cordas $A$ e $B$ ($v_A$ e $v_B$).
2. Os comprimentos de onda do trem senoidal em cada uma das cordas ($\lambda_A$ e $\lambda_B$).
3. O comportamento do pulso quanto à inversão de fase na reflexão da junção.
4. O tempo que um pulso leva para percorrer um trecho de $3\text{ m}$ na corda $A$ somado a um trecho de $3\text{ m}$ na corda $B$.

**Resolução Passo a Passo:**

*Passo 1: Cálculo das velocidades nas cordas $A$ e $B$*
Aplicando a Fórmula de Taylor para a corda $A$:
$$v_A = \sqrt{\frac{F}{\mu_A}} = \sqrt{\frac{36\text{ N}}{0{,}04\text{ kg/m}}} = \sqrt{900} = 30\text{ m/s}$$
Aplicando a Fórmula de Taylor para a corda $B$:
$$v_B = \sqrt{\frac{F}{\mu_B}} = \sqrt{\frac{36\text{ N}}{0{,}16\text{ kg/m}}} = \sqrt{225} = 15\text{ m/s}$$
Como a corda $B$ tem densidade linear quatro vezes maior que a corda $A$ ($\mu_B = 4\mu_A$), sua velocidade é reduzida à metade ($v_B = v_A / \sqrt{4} = v_A / 2$).

*Passo 2: Cálculo dos comprimentos de onda*
A frequência é invariante e imposta pela fonte ($f = 15\text{ Hz}$):
- Na corda $A$:
  $$\lambda_A = \frac{v_A}{f} = \frac{30\text{ m/s}}{15\text{ Hz}} = 2{,}0\text{ m}$$
- Na corda $B$:
  $$\lambda_B = \frac{v_B}{f} = \frac{15\text{ m/s}}{15\text{ Hz}} = 1{,}0\text{ m}$$
Constata-se que o comprimento de onda na corda mais densa ($B$) é exatamente a metade do comprimento de onda na corda mais leve ($A$).

*Passo 3: Análise das fases na reflexão e transmissão*
Como a perturbação propaga-se da corda menos densa para a corda mais densa ($\mu_A < \mu_B$), a corda $B$ oferece maior inércia, funcionando analogamente a um suporte semi-fixo:
- O pulso **refletido** que retorna para a corda $A$ sofre **inversão de fase** ($\Delta \varphi = \pi\text{ rad}$).
- O pulso **transmitido** para a corda $B$ propaga-se **em concordância de fase** (sem inversão).

*Passo 4: Cálculo do tempo total de trânsito mecânico*
O tempo necessário para percorrer $d_A = 3\text{ m}$ na corda $A$ é:
$$\Delta t_A = \frac{d_A}{v_A} = \frac{3\text{ m}}{30\text{ m/s}} = 0{,}10\text{ s}$$
O tempo para percorrer $d_B = 3\text{ m}$ na corda $B$ é:
$$\Delta t_B = \frac{d_B}{v_B} = \frac{3\text{ m}}{15\text{ m/s}} = 0{,}20\text{ s}$$
O tempo total decorrido na viagem ao longo dos dois segmentos é:
$$\Delta t_{\text{total}} = \Delta t_A + \Delta t_B = 0{,}10\text{ s} + 0{,}20\text{ s} = 0{,}30\text{ s}$$

---

### Exemplo 4: Propagação de Pulso em Corda Vertical Suspensa sob Gravidade

**Contexto Físico:** Uma corda homogênea e uniforme de massa total $M = 1{,}6\text{ kg}$ e comprimento $H = 4{,}0\text{ m}$ encontra-se pendurada verticalmente presa ao teto de um laboratório pela sua extremidade superior, sob a ação do campo gravitacional terrestre local ($g = 10\text{ m/s}^2$). A extremidade inferior da corda está totalmente livre e solta, sem massas acopladas. Um técnico de laboratório aplica um leve toque horizontal na ponta inferior da corda, gerando um pulso transversal que sobe em direção ao teto.

Deseja-se analisar:
1. A função analítica que descreve a tensão mecânica $F(y)$ e a velocidade do pulso $v(y)$ em função da altura $y$ medida a partir da extremidade inferior livre ($0 \le y \le H$).
2. A velocidade do pulso na base ($y = 0$), no ponto médio ($y = 2{,}0\text{ m}$) e no topo ($y = 4{,}0\text{ m}$).
3. A velocidade média escalar do pulso ao longo da subida e o tempo total de trânsito que o pulso leva para atingir o teto.

**Resolução Passo a Passo:**

*Passo 1: Determinação da força de tração $F(y)$ e velocidade $v(y)$*
A densidade linear da corda é constante e dada por:
$$\mu = \frac{M}{H} = \frac{1{,}6\text{ kg}}{4{,}0\text{ m}} = 0{,}40\text{ kg/m}$$
Considere um ponto da corda situado a uma distância vertical $y$ da extremidade inferior livre. A força de tração $F(y)$ nesse ponto sustenta unicamente o peso do segmento de corda localizado abaixo dele, cuja massa é $m(y) = \mu \cdot y$:
$$F(y) = m(y) \cdot g = (\mu \cdot y) \cdot g = \mu \cdot g \cdot y$$
Observe que na extremidade inferior ($y = 0$), a tração é nula ($F(0) = 0$), enquanto na extremidade presa ao teto ($y = H$), a tração é máxima e suporta todo o peso da corda ($F(H) = M \cdot g = 1{,}6 \times 10 = 16\text{ N}$).

Aplicando a Fórmula de Taylor no ponto de altura $y$:
$$v(y) = \sqrt{\frac{F(y)}{\mu}} = \sqrt{\frac{\mu \cdot g \cdot y}{\mu}} = \sqrt{g \cdot y}$$
Este resultado é notável: **a velocidade de propagação independe da densidade linear e da massa total da corda**, dependendo exclusivamente da aceleração gravitacional $g$ e da altura $y$ acima da base.

*Passo 2: Cálculo das velocidades em posições específicas*
- Na extremidade inferior ($y = 0$):
  $$v(0) = \sqrt{10 \times 0} = 0\text{ m/s}$$
  (o pulso inicia o movimento no limite estático onde a tensão se inicia).
- No ponto médio da corda ($y = 2{,}0\text{ m}$):
  $$v(2{,}0) = \sqrt{10 \times 2{,}0} = \sqrt{20} \approx 4{,}47\text{ m/s}$$
- No topo da corda ($y = 4{,}0\text{ m}$):
  $$v_{\text{topo}} = \sqrt{10 \times 4{,}0} = \sqrt{40} \approx 6{,}32\text{ m/s}$$

*Passo 3: Cálculo do tempo total de subida até o teto*
Na cinemática escalar elementar, uma partícula ou perturbação cuja velocidade varia com a raiz quadrada do espaço percorrido ($v = \sqrt{2 a_{\text{onda}} \cdot y}$) executa um movimento retilíneo uniformemente variado (MRUV) análogo ao inverso da queda livre, no qual a aceleração efetiva de propagação é constante e igual a:
$$v^2 = 2 \cdot a_{\text{onda}} \cdot y \iff g \cdot y = 2 \cdot a_{\text{onda}} \cdot y \implies a_{\text{onda}} = \frac{g}{2}$$
No MRUV, com velocidade inicial nula na base ($v_0 = 0$) e aceleração de subida $a_{\text{onda}} = \frac{g}{2} = 5\text{ m/s}^2$:
$$H = \frac{1}{2} a_{\text{onda}} \cdot (\Delta t)^2 \implies 4{,}0 = \frac{1}{2} \cdot 5 \cdot (\Delta t)^2 \implies 4{,}0 = 2{,}5 \cdot (\Delta t)^2$$
Isolando o intervalo de tempo $\Delta t$:
$$(\Delta t)^2 = \frac{4{,}0}{2{,}5} = 1{,}60 \implies \Delta t = \sqrt{1{,}60} \approx 1{,}265\text{ s}$$
De forma equivalente, a velocidade média escalar no MRUV entre a base ($0\text{ m/s}$) e o topo ($6{,}32\text{ m/s}$) é:
$$v_m = \frac{v_0 + v_{\text{topo}}}{2} = \frac{0 + 6{,}325}{2} \approx 3{,}162\text{ m/s}$$
O tempo total de subida confirma-se por:
$$\Delta t = \frac{H}{v_m} = \frac{4{,}0\text{ m}}{3{,}162\text{ m/s}} \approx 1{,}265\text{ s}$$
Assim, o pulso transversal alcança o ponto superior fixo no teto após aproximadamente $1{,}27$ segundo.

---

## Erros Comuns

| Padrão de Erro | Explicação | Raciocínio Corretivo |
|---|---|---|
| Achar que a velocidade de propagação depende da frequência da onda | Alunos frequentemente supõem que aumentar a frequência da fonte faz a onda viajar mais rapidamente pelo meio material. | A velocidade de propagação depende exclusivamente das propriedades físicas do meio (tensão e densidade linear na corda, temperatura e densidade no ar). Se a frequência for dobrada no mesmo meio, o comprimento de onda é automaticamente reduzido à metade, mantendo o produto $v = \lambda \cdot f$ inalterado. |
| Imaginar que a frequência muda durante a refração | Suposição equivocada de que ao passar do ar para a água o som muda seu ritmo temporal de oscilação. | A frequência é uma assinatura invariável da fonte osciladora. Na refração, a frequência permanece constante ($f_1 = f_2$); quem sofre alteração para acomodar a nova velocidade é o comprimento de onda ($\lambda = v / f$). |
| Confundir a velocidade da onda ($v$) com a velocidade transversal das partículas | Confundir o deslocamento da energia ao longo da corda com o movimento de oscilação vertical dos átomos da corda. | A velocidade da onda $v$ é a rapidez com que a perturbação viaja longitudinalmente. As partículas do meio apenas vibram transversalmente em torno de suas posições médias de equilíbrio em MHS. A velocidade da partícula varia de zero nos extremos a um máximo no centro, enquanto a velocidade da onda permanece constante. |
| Assumir que todo pulso refletido sofre inversão de fase | Generalizar indevidamente a regra da extremidade fixa para qualquer obstáculo. | A inversão de fase ocorre unicamente quando o pulso se reflete em extremidades fixas ou na junção de uma corda menos densa para uma corda mais densa. Em extremidades livres ou quando a onda viaja da corda pesada para a leve, o pulso refletido mantém a fase original. |
| Erro de conversão de unidades na Fórmula de Taylor | Inserir a densidade linear em $\text{g/cm}$ ou a massa em gramas diretamente na expressão $v = \sqrt{F/\mu}$. | Para obter a velocidade em metros por segundo ($\text{m/s}$), é rigorosamente obrigatório converter a força para newtons ($\text{N}$), a massa para quilogramas ($\text{kg}$), o comprimento para metros ($\text{m}$) e a densidade linear para $\text{kg/m}$. |
| Imaginar que o som pode se propagar no vácuo interestelar | Confusão comum provocada por efeitos sonoros fictícios em filmes de ficção científica ambientados no espaço cósmico. | O som é uma onda mecânica longitudinal que depende de colisões moleculares em um meio deformável para transmitir sua perturbação. No vácuo interestelar, na ausência de densidade material apreciável, não há propagação sonora mecânica. |

---

## Conexões Interdisciplinares

### 1. Música, Luthieria e Acústica de Instrumentos de Cordas
A confecção e a afinação de instrumentos como violão, violoncelo, harpa e piano são aplicações diretas e empíricas da Fórmula de Taylor. Para emitir notas mais graves (menor frequência de ressonância), seria teoricamente possível apenas afrouxar as cordas; no entanto, cordas com pouca tensão perdem sustentação sonora e pureza tímbrica. De modo semelhante, aumentar excessivamente o comprimento do braço tornaria o instrumento inviável ergonomicamente.

A solução da luthieria moderna reside na manipulação da **densidade linear de massa ($\mu$)**: as cordas graves (como os bordões mi, lá e ré do violão) são envolvidas por uma espiral contínua de fio metálico de cobre ou prata (cordas bordão ou encordoadas). Isso eleva drasticamente sua densidade linear ($\mu$), permitindo velocidades de propagação substancialmente menores para uma mesma tensão mecânica esteticamente confortável, alcançando frequências fundamentais graves com grande estabilidade mecânica (TIPLER; MOSCA, 2009, p. 504).

### 2. Geofísica e Sismologia: Sondagem do Interior da Terra
A propagação de pulsos e ondas elásticas geradas por abalos sísmicos e terremotos constitui a principal ferramenta geofísica para investigar as camadas internas inacessíveis do planeta Terra. Os sismos geram dois tipos primários de ondas mecânicas de corpo:
- **Ondas P (Primárias):** Ondas mecânicas longitudinais (compressão e descompressão) que conseguem se propagar tanto em rochas sólidas quanto em fluidos magmáticos fundidos.
- **Ondas S (Secundárias):** Ondas mecânicas puramente transversais que exigem resistência ao cisalhamento e forças elásticas de restauração lateral. Como os fluidos (líquidos e gases) não apresentam rigidez ao cisalhamento estático, **ondas transversais S não conseguem se propagar em meios líquidos**.

A constatação de que as ondas S cessam abruptamente ao atingir a profundidade de aproximadamente $2900\text{ km}$ e criam uma ampla zona de sombra na superfície permitiu ao geofísico Richard Dixon Oldham e à sismóloga Inge Lehmann deduzir que o **núcleo externo da Terra é composto por ferro e níquel em estado líquido fundido**, demonstrando a potência do modelo ondulatório na investigação planetária (HALLIDAY; RESNICK; WALKER, 2016, p. 124).

### 3. Engenharia de Telecomunicações e Medicina Diagnóstica
Em sistemas biomédicos de imagem por **Ultrassonografia**, pulsos de ondas mecânicas de alta frequência (acima de $2\text{ MHz}$) são emitidos por um transdutor piezoelétrico e penetram nos tecidos do corpo humano. Em cada fronteira anatômica entre tecidos com impedâncias acústicas distintas (por exemplo, entre músculo, líquido amniótico e tecido adiposo), uma parcela do pulso é transmitida e uma parcela é refletida em direção ao transdutor. Medindo o tempo de trânsito de ida e volta do pulso ($\Delta t$) e conhecendo a velocidade média do som nos tecidos moles ($v \approx 1540\text{ m/s}$), o computador reconstrói a profundidade anatômica com alta fidelidade diagnóstica através da relação cinemática:

$$d = \frac{v \cdot \Delta t}{2}$$

Essa mesma formulação governa a telemetria náutica de sonares submarinos e o sistema biológico de ecolocalização refinada utilizado por golfinhos, baleias e morcegos na caça noturna (HECHT, 2017, p. 170).

---

## Resumo para Revisão

- **Conceito de Onda:** Perturbação periódica que transporta exclusivamente energia e quantidade de movimento através do espaço, sem transporte líquido de matéria.
- **Classificação:**
  - *Mecânicas:* exigem meio material deformável e elástico; não se propagam no vácuo.
  - *Eletromagnéticas:* originadas por cargas aceleradas; oscilações transversais dos campos elétrico e magnético; propagam-se no vácuo com $c \approx 3 \times 10^8\text{ m/s}$.
  - *Transversais:* oscilação perpendicular à propagação.
  - *Longitudinais:* oscilação na mesma direção da propagação.
- **Grandezas Fundamentais:**
  - Amplitude ($A$): elongação máxima em metros ($\text{m}$); relacionada à energia da onda ($E \propto A^2$).
  - Período ($T$): tempo de um ciclo completo em segundos ($\text{s}$).
  - Frequência ($f$): número de ciclos por segundo, em hertz ($\text{Hz}$), com $f = 1/T$.
  - Comprimento de Onda ($\lambda$): distância física entre dois pontos consecutivos em concordância de fase (em metros).
- **Equação Fundamental da Ondulatória:**
  $$v = \lambda \cdot f$$
  - A velocidade de propagação $v$ depende exclusivamente das características físicas do meio.
  - No mesmo meio, $\lambda$ e $f$ são grandezas inversamente proporcionais.
  - Na refração, a frequência $f$ é conservada inalterada ($f_1 = f_2$), variando concomitantemente a velocidade e o comprimento de onda ($v_1/\lambda_1 = v_2/\lambda_2$).
- **Fórmula de Taylor (Cordas Esticadas):**
  $$v = \sqrt{\frac{F}{\mu}}$$
  - Depende da força de tração restauradora ($F$) em newtons e da densidade linear inercial ($\mu = m/L$) em $\text{kg/m}$.
- **Comportamento em Fronteiras e Extremidades:**
  - *Extremidade fixa:* reflexão com inversão de fase ($180^\circ$ ou $\pi\text{ rad}$) por ação e reação.
  - *Extremidade livre:* reflexão em concordância de fase (sem inversão).
  - *Transmissão:* sempre em concordância de fase, independente das cordas.
  - *Reflexão na junção:* inverte fase ao incidir de corda mais leve para mais pesada ($\mu_1 < \mu_2$); preserva fase ao incidir de corda mais pesada para mais leve ($\mu_1 > \mu_2$).
- [Ir para Fenômenos Ondulatórios: Reflexão, Refração, Difração e Polarização (Capítulo 17 - Objeto 3)](../fis2-c17-obj3-fenomenos-ondulatorios.md)

---

## Referências

- ALVARENGA, Beatriz; MÁXIMO, Antônio. *Física: Ensino Médio*. 2. ed. São Paulo: Scipione, 2018. v. 2.
- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular: Educação é a Base*. Brasília: MEC/SEB, 2018.
- HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. *Fundamentos de Física: Gravitação, Ondas e Termodinâmica*. 10. ed. Rio de Janeiro: LTC, 2016. v. 2.
- HECHT, Eugene. *Óptica*. 2. ed. Lisboa: Fundação Calouste Gulbenkian, 2017.
- NUSSENZVEIG, Herch Moysés. *Curso de Física Básica: Fluidos, Oscilações e Ondas, Calor*. 5. ed. São Paulo: Blucher, 2014. v. 2.
- TIPLER, Paul Allen; MOSCA, Gene. *Física para Cientistas e Engenheiros: Mecânica, Oscilações e Ondas, Termodinâmica*. 6. ed. Rio de Janeiro: LTC, 2009. v. 1.

---
> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`fis2-c17-obj2-equacao-fundamental-ondulatoria-exercicios.md`) utilizando a skill **Exercise Creator**.

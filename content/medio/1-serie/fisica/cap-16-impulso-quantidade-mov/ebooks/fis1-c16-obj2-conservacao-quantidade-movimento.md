---
série: "1ª Série do Ensino Médio"
disciplina: "Física"
unidade_temática: "Mecânica"
objeto_de_conhecimento: "Conservação da Quantidade de Movimento"
habilidades: "EM13CNT101, EM13CNT301"
pré-requisitos: "fis1-c16-obj1-teorema-impulso"
nível_dificuldade: "Avançado"
tempo_estimado_de_leitura: "45 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Conservação da Quantidade de Movimento", "Momento Linear", "Sistemas Mecânicos Isolados", "Forças Internas e Externas", "Recuo", "Propulsão de Foguetes", "Explosões"]
fonte_bibliografica: "BNCC; Halliday, Resnick & Walker; Ramalho, Ferraro & Soares; Tipler & Mosca; Sears & Zemansky; Nussenzveig"
---

# Conservação da Quantidade de Movimento

## Conceitos

O Princípio da Conservação da Quantidade de Movimento, historicamente denominado na literatura científica como Conservação do Momento Linear, constitui um dos pilares mais basilares, elegantes e universais de toda a ciência física. Formulado classicamente no âmbito da mecânica newtoniana a partir das leis de movimento de Isaac Newton, esse princípio ultrapassa as fronteiras da mecânica tradicional: ele permanece estritamente válido nos domínios da relatividade einsteiniana e na física das partículas subatômicas. 

Enquanto grandezas como a energia mecânica podem sofrer degradação em formas térmicas desorganizadas devido ao atrito e a deformações plásticas, a quantidade de movimento vetorial total de um sistema físico mecanicamente isolado é rigorosamente constante. Conforme estabelecem as diretrizes curriculares nacionais, a compreensão desses fenômenos fornece aos estudantes as ferramentas conceituais necessárias para modelar interações mecânicas cotidianas, processos tecnológicos de propulsão e análises de segurança em transportes (Brasil, 2018, p. 551).

---

### 1. Definição Vetorial da Quantidade de Movimento

A quantidade de movimento de um corpo ou partícula pontual de massa constante $m$, movendo-se com velocidade vetorial instantânea $\vec{v}$ em relação a um referencial inercial adotado, é definida pelo produto entre sua massa escalar e seu vetor velocidade:

$$\vec{Q} = m \cdot \vec{v}$$

Na literatura didática e acadêmica, é frequente o emprego do símbolo $\vec{p}$ para indicar o momento linear (termo derivado do latim *petere*). No âmbito dos programas de Ensino Médio no Brasil, adota-se predominantemente o símbolo $\vec{Q}$. 

Sendo a massa $m$ uma grandeza estritamente escalar e positiva ($m > 0$), o vetor quantidade de movimento $\vec{Q}$ possui, por definição geométrica, as seguintes características:
- **Mesma direção:** É paralela à linha de ação do vetor velocidade $\vec{v}$.
- **Mesmo sentido:** Aponta no mesmo sentido para o qual o corpo está se deslocando instantaneamente.
- **Módulo:** É diretamente proporcional à massa do corpo e à intensidade da sua velocidade escalar: $Q = m \cdot v$.

No Sistema Internacional de Unidades (SI), a unidade de medida da quantidade de movimento é o quilograma-metro por segundo:

$$[Q] = \text{kg} \cdot \text{m/s}$$

Dimensionalmente, essa unidade é idêntica ao newton-segundo ($\text{N} \cdot \text{s}$), que é a unidade padrão de impulso:

$$1 \text{ N} \cdot \text{s} = (1 \text{ kg} \cdot \text{m/s}^2) \cdot \text{s} = 1 \text{ kg} \cdot \text{m/s}$$

O significado físico da quantidade de movimento reside na quantificação da "inércia de movimento" de um corpo em translação (Ramalho et al., 2014, p. 288). Dois corpos com a mesma velocidade escalar podem exigir ações dinâmicas completamente diferentes para serem freados caso tenham massas distintas. De forma recíproca, um projétil de pequena massa disparado em altíssima velocidade e um navio cargueiro de milhares de toneladas movendo-se lentamente podem carregar quantidades de movimento comparáveis, exigindo impulsos dinâmicos equivalentes para serem imobilizados.

---

### 2. Sistemas Mecânicos: Forças Internas e Forças Externas

Para compreender a conservação da quantidade de movimento, é indispensável delimitar com clareza as fronteiras do sistema físico analisado. Um **sistema mecânico** é qualquer conjunto selecionado de dois ou mais corpos materiais cujas interações mútuas e relações com a vizinhança são investigadas.

Ao traçarmos uma superfície imaginária que envolve os corpos constituintes do sistema, todas as forças atuantes subdividem-se obrigatoriamente em duas classes fundamentais:

1. **Forças Internas ($\vec{F}_{int}$):** São as forças de interação recíproca exercidas entre os corpos que pertencem ao próprio sistema. Exemplos típicos incluem a força de atração ou repulsão entre dois blocos conectados por uma mola, a compressão mútua entre duas esferas durante um choque, ou as forças geradas pela queima da pólvora entre a bala e a culatra de uma arma.
2. **Forças Externas ($\vec{F}_{ext}$):** São as forças exercidas sobre os corpos do sistema por agentes ou corpos situados fora das fronteiras estipuladas. Exemplos clássicos são a atração gravitacional exercida pelo planeta Terra (força peso), as forças de sustentação normais do solo, o atrito com superfícies de apoio externas e a resistência do ar.

A distinção entre forças internas e externas decorre diretamente da aplicação da Terceira Lei de Newton (Princípio da Ação e Reação). Se o corpo $A$ e o corpo $B$ pertencem ao mesmo sistema mecânico, a força $\vec{F}_{AB}$ que o corpo $A$ exerce sobre o corpo $B$ e a força $\vec{F}_{BA}$ que o corpo $B$ exerce sobre o corpo $A$ formam um par de ação e reação (Sears et al., 2016, p. 248).

Essas duas forças atuam simultaneamente, possuem exatamente a mesma intensidade, atuam ao longo da mesma reta suporte e têm sentidos rigorosamente opostos:

$$\vec{F}_{BA} = -\vec{F}_{AB} \implies \vec{F}_{AB} + \vec{F}_{BA} = \vec{0}$$

Ao somarmos vetorialmente todas as forças internas atuantes sobre todas as partículas de um sistema, os termos agrupam-se em pares de ação e reação que se anulam dois a dois:

$$\sum \vec{F}_{int} = \vec{0}$$

Essa conclusão conceitual é decisiva: **as forças internas entre os constituintes de um sistema, por mais violentas ou intensas que sejam, jamais são capazes de alterar a quantidade de movimento vetorial total do sistema como um todo.** Elas podem redistribuir o movimento entre as partes do conjunto, acelerando uma porção às custas da desaceleração de outra, mas a soma vetorial global permanece imutável perante ações internas.

---

### 3. Dedução do Princípio da Conservação da Quantidade de Movimento

A dedução formal do Princípio da Conservação da Quantidade de Movimento no escopo do Ensino Médio é construída de maneira rigorosa a partir do Teorema do Impulso e da Terceira Lei de Newton, sem a necessidade de recorrer ao cálculo diferencial ou integral.

Considere um sistema formado por dois corpos, $A$ e $B$, de massas constantes $m_A$ e $m_B$, que interagem mutuamente ao longo de um intervalo de tempo finito $\Delta t = t_f - t_i$. Durante essa interação, admita que também atuem forças externas médias sobre cada um dos corpos, designadas por $\vec{F}_{ext, A}$ e $\vec{F}_{ext, B}$.

Pelo Teorema do Impulso, a variação da quantidade de movimento de um corpo é igual ao impulso da força resultante média aplicada sobre ele no intervalo de tempo considerado:

$$\vec{I}_{res, A} = \Delta \vec{Q}_A = \vec{Q}_{A, final} - \vec{Q}_{A, inicial}$$
$$\vec{I}_{res, B} = \Delta \vec{Q}_B = \vec{Q}_{B, final} - \vec{Q}_{B, inicial}$$

A força resultante atuante no corpo $A$ é a soma vetorial da força externa $\vec{F}_{ext, A}$ e da força interna $\vec{F}_{BA}$ exercida pelo corpo $B$:

$$\vec{F}_{res, A} = \vec{F}_{ext, A} + \vec{F}_{BA}$$

Analogamente, para o corpo $B$:

$$\vec{F}_{res, B} = \vec{F}_{ext, B} + \vec{F}_{AB}$$

Expressando os impulsos correspondentes no intervalo $\Delta t$:

$$\Delta \vec{Q}_A = (\vec{F}_{ext, A} + \vec{F}_{BA}) \cdot \Delta t$$
$$\Delta \vec{Q}_B = (\vec{F}_{ext, B} + \vec{F}_{AB}) \cdot \Delta t$$

A variação da quantidade de movimento total do sistema ($\Delta \vec{Q}_{total}$) é a soma vetorial das variações individuais de cada constituinte:

$$\Delta \vec{Q}_{total} = \Delta \vec{Q}_A + \Delta \vec{Q}_B$$

Substituindo as expressões dos impulsos:

$$\Delta \vec{Q}_{total} = (\vec{F}_{ext, A} + \vec{F}_{BA}) \cdot \Delta t + (\vec{F}_{ext, B} + \vec{F}_{AB}) \cdot \Delta t$$

Agrupando os termos de forças externas e de forças internas:

$$\Delta \vec{Q}_{total} = (\vec{F}_{ext, A} + \vec{F}_{ext, B}) \cdot \Delta t + (\vec{F}_{BA} + \vec{F}_{AB}) \cdot \Delta t$$

Como $\vec{F}_{BA} + \vec{F}_{AB} = \vec{0}$ pela Terceira Lei de Newton, a parcela das forças internas anula-se rigorosamente:

$$\Delta \vec{Q}_{total} = (\vec{F}_{ext, A} + \vec{F}_{ext, B}) \cdot \Delta t = \vec{F}_{ext, res} \cdot \Delta t$$

Onde $\vec{F}_{ext, res}$ é a resultante de todas as forças externas que atuam sobre o sistema.

Definimos formalmente um **Sistema Mecanicamente Isolado** como aquele sobre o qual a resultante das forças externas é nula:

$$\vec{F}_{ext, res} = \vec{0}$$

Quando essa condição é satisfeita, decorre imediatamente que:

$$\Delta \vec{Q}_{total} = \vec{0} \cdot \Delta t = \vec{0}$$

$$\vec{Q}_{total, final} - \vec{Q}_{total, inicial} = \vec{0}$$

$$\vec{Q}_{total, final} = \vec{Q}_{total, inicial}$$

Essa equação expressa a lei fundamental: em todo sistema mecânico isolado de forças externas, a quantidade de movimento total vetorial é rigorosamente constante no tempo (Halliday; Resnick; Walker, 2016, p. 220).

Para um sistema genérico composto por $N$ corpos, a igualdade expande-se na forma:

$$m_1 \cdot \vec{v}_{1, inicial} + m_2 \cdot \vec{v}_{2, inicial} + \dots + m_N \cdot \vec{v}_{N, inicial} = m_1 \cdot \vec{v}_{1, final} + m_2 \cdot \vec{v}_{2, final} + \dots + m_N \cdot \vec{v}_{N, final}$$

---

### 4. Conservação Uniaxial e Decomposição Vetorial

A conservação da quantidade de movimento é uma relação estritamente vetorial. Consequentemente, ela se desdobra de maneira independente ao longo de cada um dos eixos de um sistema de coordenadas cartesianas ortogonais:

$$\begin{cases} Q_{x, inicial} = Q_{x, final} & \iff \sum F_{ext, x} = 0 \\ Q_{y, inicial} = Q_{y, final} & \iff \sum F_{ext, y} = 0 \end{cases}$$

Essa independência ortogonal possui consequências práticas essenciais para a resolução de problemas mecânicos: **um sistema mecânico não precisa ser isolado em todas as direções espaciais para que a quantidade de movimento se conserve em uma direção específica.**

Basta que a resultante das forças externas seja nula em um determinado eixo para que a componente da quantidade de movimento ao longo desse eixo permaneça inalterada:

- **Eixo horizontal ($x$):** Em uma pista plana e horizontal perfeitamente polida ou em uma superfície de gelo, não há atrito tangencial ($F_{ext, x} = 0$). Embora a gravidade atue na vertical, a quantidade de movimento total no eixo horizontal é rigorosamente conservada.
- **Movimento balístico de projéteis:** Um projétil disparado no ar sofre a ação constante da força peso na vertical ($F_{ext, y} \neq 0$), o que altera sua velocidade vertical ao longo do tempo. No entanto, se os efeitos da resistência do ar forem desprezíveis, a força externa resultante no eixo horizontal é nula ($F_{ext, x} = 0$). Se o projétil se fragmentar no ar, a soma das quantidades de movimento horizontais de todos os fragmentos permanece igual à quantidade de movimento horizontal do projétil original imediatamente antes da explosão.

---

### 5. A Aproximação do Choque e as Forças Impulsivas

Em inúmeros acontecimentos de grande interesse na física e na engenharia — tais como disparos balísticos, tacadas de bilhar, colisões entre veículos, explosões e golpes em esportes —, a interação entre os corpos desenvolve-se ao longo de um intervalo de tempo extremamente reduzido, denominado duração do impacto ($\Delta t \approx 10^{-4} \text{ s}$ a $10^{-2} \text{ s}$).

Durante essa fração de segundo, as forças internas de compressão, contato ou queima pirotécnica atingem magnitudes colossais, frequentemente da ordem de dezenas de milhares de newtons. Essas forças são denominadas **Forças Impulsivas**.

Em contrapartida, forças externas corriqueiras do ambiente — como a força peso ($P = m \cdot g$), forças de suporte ou atritos moderados de escorregamento — mantêm valores finitos e moderados. O impulso produzido por essas forças externas ordinárias durante um intervalo de tempo quase nulo é desprezível quando comparado com a magnitude das forças impulsivas internas:

$$\vec{I}_{ext} = \vec{F}_{ext} \cdot \Delta t \approx \vec{0}$$

Isso estabelece o princípio operacional denominado **Aproximação do Choque**: *Durante o brevíssimo intervalo em que uma colisão, explosão ou disparo acontece, qualquer sistema físico real pode ser tratado com excelente precisão analítica como um sistema mecanicamente isolado, porque o impulso das forças externas não impulsivas é desprezível diante da intensidade das forças impulsivas internas* (Tipler; Mosca, 2009, p. 232).

Graças a essa aproximação, é plenamente legítimo igualar a quantidade de movimento imediatamente anterior ao evento com a quantidade de movimento imediatamente posterior:

$$\vec{Q}_{imediatamente\_antes} = \vec{Q}_{imediatamente\_apos}$$

---

### 6. O Mecanismo do Recuo em Armas de Fogo e Canhões

Uma das aplicações clássicas mais emblemáticas da conservação do momento linear reside no fenômeno do recuo verificado no disparo de armas de fogo, canhões e peças de artilharia (Ramalho et al., 2014, p. 292).

Considere um canhão de massa $M$ municiado com um projétil de massa $m$, inicialmente em repouso sobre uma plataforma horizontal lisa. O conjunto canhão mais projétil forma o sistema mecânico em análise.

Antes da detonação da carga de propelente, a velocidade de todos os corpos é zero, de modo que a quantidade de movimento inicial do sistema é nula:

$$\vec{Q}_{inicial} = (M + m) \cdot \vec{0} = \vec{0}$$

No instante da deflagração, a queima rápida do propelente gera uma massa de gases em altíssima temperatura e pressão. Esses gases expandem-se vigorosamente no interior do tubo, exercendo uma força colossal de pressão para a frente sobre o projétil e uma força de mesma magnitude e sentido oposto sobre o fundo da culatra do canhão. Essas forças de pressão são estritamente internas ao sistema.

Pela aproximação do choque, ignorando atritos externos durante o disparo, o sistema é isolado na direção horizontal:

$$\vec{Q}_{final} = \vec{Q}_{inicial} = \vec{0}$$

Sendo $\vec{v}_p$ a velocidade com que o projétil abandona a boca do canhão e $\vec{v}_R$ a velocidade de recuo adquirida pelo canhão:

$$M \cdot \vec{v}_R + m \cdot \vec{v}_p = \vec{0}$$

Isolando a velocidade de recuo do canhão:

$$\vec{v}_R = - \left(\frac{m}{M}\right) \cdot \vec{v}_p$$

O sinal negativo demonstra que a velocidade de recuo $\vec{v}_R$ possui sentido estritamente oposto ao sentido de lançamento do projétil $\vec{v}_p$. Em termos de módulos:

$$v_R = \frac{m}{M} \cdot v_p$$

Essa equação revela que a velocidade de recuo é inversamente proporcional à massa da arma. Por esse motivo, peças de artilharia e fuzis são construídos com massas substancialmente maiores do que as dos projéteis disparados ($M \gg m$). Se um fuzil de $4 \text{ kg}$ dispara uma bala de $20 \text{ g}$ ($0,020 \text{ kg}$), a razão de massas vale:

$$\frac{m}{M} = \frac{0,020}{4} = \frac{1}{200}$$

Assim, a velocidade com que o fuzil recua contra o ombro do atirador é duzentas vezes menor do que a velocidade de saída da bala.

#### Distribuição da Energia Cinética no Disparo

Embora o módulo da quantidade de movimento adquirida pelo fuzil seja idêntico ao do projétil ($Q_R = Q_p = m \cdot v_p$), a partilha da energia cinética entre os dois corpos é totalmente assimétrica.

A energia cinética pode ser expressa em função da quantidade de movimento $Q$:

$$E_c = \frac{m \cdot v^2}{2} = \frac{(m \cdot v)^2}{2m} = \frac{Q^2}{2m}$$

Aplicando essa relação para o projétil e para a arma:

$$E_{c, projétil} = \frac{Q^2}{2m}$$
$$E_{c, recuo} = \frac{Q^2}{2M}$$

Calculando a razão entre as duas energias cinéticas:

$$\frac{E_{c, projétil}}{E_{c, recuo}} = \frac{\frac{Q^2}{2m}}{\frac{Q^2}{2M}} = \frac{M}{m}$$

Como a massa do canhão ou fuzil é centenas de vezes maior do que a massa do projétil ($M \gg m$), a imensa maioria da energia mecânica liberada pela queima química é transmitida ao projétil. O canhão absorve uma fração ínfima de energia mecânica, o que viabiliza o controle do recuo por mecanismos de amortecimento hidráulico ou pelo corpo do atirador sem colapso estrutural.

---

### 7. Interações sobre Superfícies Livres: O Caso dos Patinadores

Outro modelo didático indispensável envolve corpos de massas distintas que interagem mutuamente apoiados sobre superfícies horizontais sem atrito, como patinadores sobre gelo polido ou pessoas sobre pequenos botes em águas calmas (Sears et al., 2016, p. 252).

Considere dois patinadores, $1$ e $2$, de massas $m_1$ e $m_2$, inicialmente em repouso e de mãos dadas sobre uma pista de gelo horizontal perfeitamente lisa. No plano vertical, a força peso de cada patinador é exatamente equilibrada pela força normal exercida pelo solo ($N_1 = P_1$ e $N_2 = P_2$), de modo que a força vertical resultante é nula. No plano horizontal, não existem forças de atrito ($F_{ext, horizontal} = 0$). O sistema composto pelos dois patinadores é mecanicamente isolado.

Ao empurrarem-se mutuamente com as mãos, cada patinador exerce sobre o outro uma força horizontal de contato. Pela Terceira Lei de Newton, essas forças formam um par de ação e reação interno ao sistema ($\vec{F}_{12} = -\vec{F}_{21}$).

Como o momento linear inicial do sistema é zero:

$$\vec{Q}_{inicial} = \vec{0}$$

Após o empurrão mútuo, a soma das quantidades de movimento deve permanecer nula:

$$\vec{Q}_{final} = m_1 \cdot \vec{v}_1 + m_2 \cdot \vec{v}_2 = \vec{0}$$

Adotando um eixo horizontal $x$ orientado na direção do movimento:

$$m_1 \cdot v_{1x} + m_2 \cdot v_{2x} = 0 \implies v_{2x} = -\frac{m_1}{m_2} \cdot v_{1x}$$

Dessa dedução decorrem três constatações fundamentais:
1. **Sentidos opostos:** Os patinadores obrigatoriamente movem-se em sentidos contrários após a separação.
2. **Inversão de velocidades:** O patinador de menor massa adquire a maior velocidade escalar, na proporção inversa de suas massas.
3. **Origem da energia cinética:** A energia cinética mecânica final não surgiu espontaneamente do nada; ela proveio do trabalho realizado pelas forças internas geradas pela contração das fibras musculares dos patinadores, convertendo energia química dos alimentos em energia mecânica de movimento.

---

### 8. Propulsão de Foguetes no Vácuo (Modelo Algébrico Discreto)

A locomoção de foguetes, sondas espaciais e mísseis balísticos no vácuo interestelar constitui uma das aplicações tecnológicas mais extraordinárias da conservação da quantidade de movimento.

Existe uma concepção errônea amplamente difundida no senso comum segundo a qual um foguete necessitaria do ar atmosférico para "apoiar" ou "empurrar" os gases expelidos e conseguir acelerar. Na realidade, a presença de uma atmosfera atua como um obstáculo mecânico devido à resistência aerodinâmica. O foguete opera com máxima eficiência no vácuo absoluto, onde não há atrito externo e o princípio da conservação da quantidade de movimento manifesta-se em sua forma mais pura (Nussenzveig, 2013, p. 185).

#### Dedução Algébrica no Nível do Ensino Médio

Para descrever a propulsão de foguetes sem recorrer ao cálculo diferencial, a física do Ensino Médio adota o **modelo discreto de ejeção em pacotes de massa**.

Considere um foguete espacial navegando em uma região do espaço sideral distante da atração gravitacional de qualquer planeta ou estrela, de modo que a resultante das forças externas é rigorosamente nula ($\vec{F}_{ext} = \vec{0}$).

Seja $M$ a massa total do foguete em um determinado instante, movendo-se com velocidade $\vec{v}$ em relação a uma estação espacial fixa tomada como referencial inercial. O momento linear do foguete nesse instante é:

$$\vec{Q}_{inicial} = M \cdot \vec{v}$$

Ao longo de um intervalo de tempo $\Delta t$, o motor queima e expele para trás uma pequena porção de combustível gasoso de massa $\Delta m$ com velocidade de exaustão relativa constante $\vec{v}_{ex}$ em relação ao próprio foguete.

Devido a essa ejeção, a massa restante do foguete passa a ser $(M - \Delta m)$, e sua velocidade em relação ao referencial inercial aumenta para $(\vec{v} + \Delta \vec{v})$.

A velocidade dos gases expelidos em relação à estação de referência inercial ($\vec{v}_{gases}$) é dada pela composição vetorial entre a velocidade do foguete e a velocidade relativa dos gases:

$$\vec{v}_{gases} = \vec{v} - \vec{v}_{ex}$$

Onde o sinal negativo reflete o fato de que os gases são arremessados no sentido oposto ao do deslocamento do foguete.

A quantidade de movimento total do sistema (foguete restante mais gases expelidos) imediatamente após o intervalo $\Delta t$ é:

$$\vec{Q}_{final} = (M - \Delta m) \cdot (\vec{v} + \Delta \vec{v}) + \Delta m \cdot \vec{v}_{gases}$$

Substituindo a velocidade dos gases:

$$\vec{Q}_{final} = (M - \Delta m) \cdot (\vec{v} + \Delta \vec{v}) + \Delta m \cdot (\vec{v} - \vec{v}_{ex})$$

Expandindo algebricamente os produtos:

$$\vec{Q}_{final} = M \cdot \vec{v} + M \cdot \Delta \vec{v} - \Delta m \cdot \vec{v} - \Delta m \cdot \Delta \vec{v} + \Delta m \cdot \vec{v} - \Delta m \cdot \vec{v}_{ex}$$

Cancelando os termos simétricos $-\Delta m \cdot \vec{v}$ e $+\Delta m \cdot \vec{v}$:

$$\vec{Q}_{final} = M \cdot \vec{v} + M \cdot \Delta \vec{v} - \Delta m \cdot \Delta \vec{v} - \Delta m \cdot \vec{v}_{ex}$$

Como o pacote de massa $\Delta m$ e o acréscimo de velocidade $\Delta \vec{v}$ são grandezas muito pequenas quando comparadas com a massa total $M$ e com a velocidade de exaustão $\vec{v}_{ex}$, o termo de segunda ordem $\Delta m \cdot \Delta \vec{v}$ é desprezível diante das demais parcelas:

$$\vec{Q}_{final} \approx M \cdot \vec{v} + M \cdot \Delta \vec{v} - \Delta m \cdot \vec{v}_{ex}$$

Aplicando o princípio da conservação da quantidade de movimento ($\vec{Q}_{final} = \vec{Q}_{inicial}$):

$$M \cdot \vec{v} + M \cdot \Delta \vec{v} - \Delta m \cdot \vec{v}_{ex} = M \cdot \vec{v}$$

Subtraindo $M \cdot \vec{v}$ de ambos os membros da igualdade:

$$M \cdot \Delta \vec{v} - \Delta m \cdot \vec{v}_{ex} = \vec{0}$$

$$M \cdot \Delta \vec{v} = \Delta m \cdot \vec{v}_{ex}$$

Essa relação fundamental mostra que o ganho de quantidade de movimento do veículo espacial é exatamente igual em módulo à quantidade de movimento transportada pelos gases expelidos.

Isolando o incremento de velocidade escalar do foguete:

$$\Delta v = \left(\frac{\Delta m}{M}\right) \cdot v_{ex}$$

#### O Conceito de Força de Empuxo Médio (Thrust)

Dividindo ambos os membros da equação anterior pelo intervalo de tempo decorrido $\Delta t$:

$$M \cdot \frac{\Delta v}{\Delta t} = \frac{\Delta m}{\Delta t} \cdot v_{ex}$$

O termo $M \cdot \frac{\Delta v}{\Delta t} = M \cdot a_{m}$ representa, pela Segunda Lei de Newton, a força propulsiva média exercida sobre a carcaça do foguete pelos gases em expansão. Essa força é denominada **Empuxo** (ou *thrust*, na terminologia aeroespacial):

$$F_{empuxo} = \left(\frac{\Delta m}{\Delta t}\right) \cdot v_{ex}$$

Nessa expressão:
- $\frac{\Delta m}{\Delta t}$ é a **taxa média de queima** (ou taxa de consumo de propelente), expressa no Sistema Internacional em quilogramas por segundo ($\text{kg/s}$).
- $v_{ex}$ é a **velocidade relativa de escape dos gases**, expressa em metros por segundo ($\text{m/s}$).

A análise dimensional confirma a coerência da formulação para a força:

$$[F_{empuxo}] = \left(\frac{\text{kg}}{\text{s}}\right) \cdot \left(\frac{\text{m}}{\text{s}}\right) = \frac{\text{kg} \cdot \text{m}}{\text{s}^2} = \text{N (newton)}$$

Essa dedução evidencia os dois caminhos tecnológicos disponíveis para maximizar o empuxo de um motor de foguete: aumentar a velocidade com que os gases são ejetados da tubeira ($v_{ex}$) ou aumentar a vazão de combustível ejetada por unidade de tempo ($\frac{\Delta m}{\Delta t}$).

---

### 9. Explosões Mecânicas e Fragmentação de Projéteis

Denomina-se explosão mecânica o processo no qual um corpo coeso parte-se subitamente em múltiplos fragmentos devido à rápida liberação de energia interna (normalmente de origem química pirotécnica ou decorrente da descompressão violenta de molas e gases comprimidos).

Durante o evento explosivo, forças de separação internas gigantescas atuam ao longo de um intervalo de tempo minúsculo ($\Delta t \to 0$). Pela aproximação do choque, todas as forças externas ordinárias que porventura atuem no ambiente podem ser desprezadas durante a detonação (Halliday; Resnick; Walker, 2016, p. 224).

#### Fragmentação de Corpos Inicialmente em Repouso

Se um objeto de massa $M$ estiver em repouso no instante da explosão, sua quantidade de movimento inicial é nula:

$$\vec{Q}_{inicial} = \vec{0}$$

Após a detonação, se o corpo se dividir em $n$ fragmentos de massas $m_1, m_2, \dots, m_n$, animados de velocidades vetoriais $\vec{v}_1, \vec{v}_2, \dots, \vec{v}_n$, a quantidade de movimento final do conjunto deve satisfazer:

$$\vec{Q}_{final} = \sum_{k=1}^{n} m_k \cdot \vec{v}_k = \vec{0}$$

- **Caso de 2 fragmentos:**  
  $$m_1 \cdot \vec{v}_1 + m_2 \cdot \vec{v}_2 = \vec{0} \implies m_1 \cdot \vec{v}_1 = -m_2 \cdot \vec{v}_2$$  
  Os dois pedaços são arremessados rigorosamente ao longo da mesma linha reta, em sentidos opostos, com velocidades cujos módulos são inversamente proporcionais às suas massas.
- **Caso de 3 fragmentos coplanares:**  
  $$m_1 \cdot \vec{v}_1 + m_2 \cdot \vec{v}_2 + m_3 \cdot \vec{v}_3 = \vec{0}$$  
  A soma vetorial de quaisquer dois momentos deve ser exatamente igual e oposta ao momento do terceiro fragmento:  
  $$\vec{Q}_3 = - (\vec{Q}_1 + \vec{Q}_2)$$

#### Fragmentação em Movimento Balístico

Quando um projétil viaja descrevendo uma parábola no ar sob ação exclusiva da gravidade e explode no ápice ou durante o voo, a resultante das forças externas horizontais é nula ($F_{ext, x} = 0$).

Portanto, a quantidade de movimento horizontal total de todos os fragmentos combinados imediatamente após a detonação é estritamente igual à quantidade de movimento horizontal do projétil imediatamente antes de explodir:

$$Q_{x, inicial} = Q_{x, final}$$

Além disso, a posição média ponderada pelas massas (o centro de massa do sistema) continuará descrevendo rigorosamente a mesma trajetória parabólica que o projétil original percorreria caso nenhuma explosão tivesse ocorrido (Ramalho et al., 2014, p. 295).

---

## Exemplos (Na Prática)

Para consolidar as diretrizes teóricas apresentadas, desenvolvemos a seguir uma seleção de exemplos representativos resolvidos com rigor algébrico, detalhamento passo a passo e total fundamentação nos princípios de conservação.

---

### Exemplo 1: O Recuo de um Canhão de Artilharia

Uma peça de artilharia de campanha possui massa total $M = 1.200 \text{ kg}$ e repousa sobre um terreno plano e horizontal. O canhão dispara horizontalmente um projétil de massa $m = 6,0 \text{ kg}$ com velocidade de boca $v_p = 400 \text{ m/s}$ em relação ao solo.

O sistema de freio de recuo hidráulico montado na base da peça atua sobre o canhão imediatamente após o tiro, imobilizando-o completamente em um intervalo de tempo de $\Delta t = 0,50 \text{ s}$.

Determine:
1. A velocidade de recuo inicial $v_R$ com que o canhão começa a se mover imediatamente após o disparo.
2. A força média horizontal $F_m$ que o sistema de freio hidráulico deve exercer para imobilizar o canhão.
3. A energia cinética adquirida pelo projétil e a energia cinética recebida pelo canhão no recuo, verificando a assimetria na distribuição energética.

#### Resolução Passo a Passo:

**Parte 1: Cálculo da velocidade de recuo**  
Adotamos como sistema mecânico o conjunto canhão mais projétil. Na direção horizontal ($x$), as forças geradas pela queima do propelente no interior do cano são forças internas de altíssima intensidade (forças impulsivas). Durante a fração de segundo em que o projétil percorre o tubo, forças de atrito externo no solo são desprezíveis perante a pressão dos gases.

Portanto, aplica-se a conservação da quantidade de movimento no eixo horizontal:

$$Q_{x, inicial} = Q_{x, final}$$

Antes da detonação, o sistema estava estático:

$$Q_{x, inicial} = 0$$

Imediatamente após a saída do projétil:

$$Q_{x, final} = M \cdot v_R + m \cdot v_p = 0$$

Adotando o sentido de lançamento do projétil como positivo ($+x$):

$$1.200 \cdot v_R + 6,0 \cdot (+400) = 0$$

$$1.200 \cdot v_R + 2.400 = 0$$

$$1.200 \cdot v_R = -2.400$$

$$v_R = -\frac{2.400}{1.200} = -2,0 \text{ m/s}$$

O sinal negativo indica que o canhão recua no sentido oposto ao movimento do projétil, com velocidade escalar inicial de $2,0 \text{ m/s}$.

**Parte 2: Determinação da força média de frenagem**  
Após o término do disparo, o canhão possui uma quantidade de movimento de recuo de módulo $Q_R = M \cdot |v_R| = 1.200 \cdot 2,0 = 2.400 \text{ kg} \cdot \text{m/s}$.

O sistema de freio hidráulico é agora um agente externo que atua para levar a velocidade do canhão de $2,0 \text{ m/s}$ a zero em um tempo $\Delta t = 0,50 \text{ s}$.

Pelo Teorema do Impulso aplicado ao canhão durante a frenagem:

$$I_{freio} = \Delta Q_{canhão} = Q_{canhão, final} - Q_{canhão, inicial}$$

$$F_m \cdot \Delta t = 0 - (-2.400) = 2.400 \text{ N} \cdot \text{s}$$

$$F_m \cdot 0,50 = 2.400$$

$$F_m = \frac{2.400}{0,50} = 4.800 \text{ N}$$

O sistema de freio de recuo exerce uma força média de $4.800 \text{ newtons}$ no sentido oposto ao recuo para desacelerar com segurança a peça de artilharia.

**Parte 3: Análise comparativa da energia cinética**  
Calculamos a energia cinética do projétil:

$$E_{c, projétil} = \frac{m \cdot v_p^2}{2} = \frac{6,0 \cdot (400)^2}{2} = 3,0 \cdot 160.000 = 480.000 \text{ J} = 480 \text{ kJ}$$

Calculamos a energia cinética transmitida ao canhão no recuo:

$$E_{c, canhão} = \frac{M \cdot v_R^2}{2} = \frac{1.200 \cdot (2,0)^2}{2} = 600 \cdot 4 = 2.400 \text{ J} = 2,4 \text{ kJ}$$

Comparando as duas grandezas:

$$\frac{E_{c, projétil}}{E_{c, canhão}} = \frac{480.000}{2.400} = 200$$

A energia mecânica concentrada no projétil é exatamente $200$ vezes maior do que a energia mecânica de recuo do canhão. Isso coincide com a razão entre as massas dos corpos ($\frac{M}{m} = \frac{1.200}{6} = 200$), comprovando a dedução analítica realizada na teoria.

---

### Exemplo 2: Interação Mútua entre Patinadores no Gelo

Dois patinadores amadores, Bruno de massa $m_B = 60 \text{ kg}$ e Carlos de massa $m_C = 90 \text{ kg}$, encontram-se em repouso absoluto, frente a frente, calçando patins com lâminas polidas sobre uma pista de gelo horizontal sem atrito.

Em dado momento, Bruno empurra firmemente o peito de Carlos com as mãos durante uma fração de segundo, fazendo com que ambos se separem deslizando em linha reta sobre o gelo. Imediatamente após a separação, um sensor eletrônico registra que Bruno desloca-se com velocidade escalar de $v_B = 3,0 \text{ m/s}$.

Determine:
1. O sentido e o módulo da velocidade $v_C$ com que Carlos desliza após a interação.
2. A distância total que separa os dois patinadores após um intervalo de $t = 4,0 \text{ s}$ contado a partir do momento da separação.
3. A energia mecânica total gerada pela ação muscular de Bruno durante a manobra de empurrão.

#### Resolução Passo a Passo:

**Parte 1: Cálculo da velocidade de Carlos**  
O sistema mecânico é composto por Bruno e Carlos ($m_B + m_C$).  
No plano horizontal, o atrito com o gelo é considerado desprezível, garantindo que a resultante das forças externas seja nula ($F_{ext, horizontal} = 0$). O sistema é mecanicamente isolado na direção horizontal.

Aplicando a Conservação da Quantidade de Movimento:

$$Q_{inicial} = Q_{final}$$

Como ambos estavam inicialmente em repouso:

$$Q_{inicial} = 0$$

Após o empurrão mútuo:

$$m_B \cdot v_B + m_C \cdot v_C = 0$$

Orientando o eixo de coordenadas horizontal com o sentido do movimento de Bruno como sendo positivo ($v_B = +3,0 \text{ m/s}$):

$$60 \cdot (+3,0) + 90 \cdot v_C = 0$$

$$180 + 90 \cdot v_C = 0$$

$$90 \cdot v_C = -180 \implies v_C = -\frac{180}{90} = -2,0 \text{ m/s}$$

Carlos desliza em sentido rigorosamente oposto ao de Bruno, com velocidade escalar de $2,0 \text{ m/s}$. Observe que o patinador mais massivo ($90 \text{ kg}$) adquiriu menor velocidade ($2,0 \text{ m/s}$) em relação ao patinador mais leve ($60 \text{ kg}$, que atingiu $3,0 \text{ m/s}$).

**Parte 2: Distância de separação após 4,0 segundos**  
Como não há forças tangenciais desacelerando os patinadores na pista de gelo ideal, ambos mantêm velocidades constantes ao longo do tempo (movimento retilíneo uniforme).

A velocidade relativa de afastamento entre os patinadores é a soma dos módulos de suas velocidades:

$$v_{rel} = |v_B| + |v_C| = 3,0 + 2,0 = 5,0 \text{ m/s}$$

A distância de separação $d$ após $t = 4,0 \text{ s}$ é obtida diretamente por:

$$d = v_{rel} \cdot t = 5,0 \cdot 4,0 = 20 \text{ m}$$

Após $4,0$ segundos, os patinadores encontram-se a uma distância de $20$ metros um do outro.

**Parte 3: Energia mecânica gerada pela musculatura**  
Antes do empurrão, a energia cinética do sistema era nula, pois os patinadores estavam parados:

$$E_{c, inicial} = 0$$

Após o empurrão, a energia cinética total do sistema é a soma das energias cinéticas individuais:

$$E_{c, Bruno} = \frac{m_B \cdot v_B^2}{2} = \frac{60 \cdot (3,0)^2}{2} = 30 \cdot 9,0 = 270 \text{ J}$$

$$E_{c, Carlos} = \frac{m_C \cdot v_C^2}{2} = \frac{90 \cdot (2,0)^2}{2} = 45 \cdot 4,0 = 180 \text{ J}$$

A energia cinética mecânica total final é:

$$E_{c, final} = E_{c, Bruno} + E_{c, Carlos} = 270 + 180 = 450 \text{ J}$$

O trabalho realizado pelas forças musculares internas converteu $450 \text{ joules}$ de energia química metabólica em energia cinética de translação dos patinadores.

---

### Exemplo 3: Astronauta à Deriva em Atividade Extraveicular

Durante uma missão de manutenção do lado externo da Estação Espacial Internacional (ISS), um astronauta de massa $M = 80 \text{ kg}$ (já incluindo todo o seu traje pressurizado e sistemas de suporte à vida) encontra-se acidentalmente desatracado e em repouso relativo a uma distância $D = 12 \text{ m}$ da escotilha principal da nave. O astronauta não possui propulsor pessoal de nitrogênio ativado, mas carrega em mãos uma chave dinamométrica de precisão de massa $m = 4,0 \text{ kg}$.

Para conseguir retornar em segurança à escotilha, o astronauta arremessa a ferramenta diretamente na linha de visada que se afasta da estação, imprimindo à ferramenta uma velocidade escalar de $v_{ferr} = 15 \text{ m/s}$ em relação à estação.

Determine:
1. A velocidade escalar de recuo $v_{ast}$ com que o astronauta passa a se mover em direção à escotilha.
2. O intervalo de tempo necessário para que ele alcance a escotilha da estação espacial.

#### Resolução Passo a Passo:

**Parte 1: Cálculo da velocidade do astronauta**  
No ambiente de microgravidade em órbita baixa, desprezando qualquer interação com a atmosfera rarefeita externa, o sistema formado por astronauta mais ferramenta é mecanicamente isolado:

$$\vec{Q}_{inicial} = \vec{Q}_{final}$$

Antes do arremesso, o astronauta e a ferramenta estavam em repouso em relação à estação:

$$\vec{Q}_{inicial} = \vec{0}$$

Após o arremesso da chave dinamométrica:

$$M \cdot \vec{v}_{ast} + m \cdot \vec{v}_{ferr} = \vec{0}$$

Adotando um eixo unidimensional onde o sentido que se afasta da escotilha é positivo ($+x$) e o sentido que se aproxima da escotilha é negativo ($-x$):

Como a ferramenta foi arremessada afastando-se da estação: $v_{ferr} = +15 \text{ m/s}$.

Substituindo os valores numéricos:

$$80 \cdot v_{ast} + 4,0 \cdot (+15) = 0$$

$$80 \cdot v_{ast} + 60 = 0$$

$$80 \cdot v_{ast} = -60 \implies v_{ast} = -\frac{60}{80} = -0,75 \text{ m/s}$$

O astronauta adquire uma velocidade escalar de $0,75 \text{ m/s}$ no sentido negativo, ou seja, movendo-se exatamente em direção à escotilha da nave.

**Parte 2: Tempo de percurso até a escotilha**  
Como não existem forças resistivas no vácuo espacial, o astronauta executará um movimento retilíneo e uniforme (MRU) com velocidade constante de módulo $v_{ast} = 0,75 \text{ m/s}$.

O tempo necessário para percorrer a distância $D = 12 \text{ m}$ até a escotilha é:

$$\Delta t = \frac{D}{v_{ast}} = \frac{12}{0,75} = 16 \text{ s}$$

O astronauta alcançará a escotilha de entrada da estação espacial em exatamente $16$ segundos.

---

### Exemplo 4: Propulsão de uma Sonda Espacial (Modelo Discreto)

Uma sonda interplanetária de massa total inicial $M_0 = 2.000 \text{ kg}$ navega em uma trajetória de cruzeiro no espaço profundo longe de campos gravitacionais relevantes. Para efetuar uma correção de curso e aumentar sua velocidade heliocêntrica, os computadores de bordo acionam um propulsor de combustível químico durante um intervalo contínuo de $\Delta t = 20 \text{ s}$.

O motor funciona queimando propelente a uma taxa média constante de consumo de $\mu = 10 \text{ kg/s}$, expelindo os gases pela tubeira com uma velocidade relativa de escape constante de $v_{ex} = 2.500 \text{ m/s}$.

Determine:
1. A força de empuxo média $F_{empuxo}$ desenvolvida pelo motor propulsor durante a queima.
2. A massa total de combustível expelida e a massa final da sonda ao término dos $20$ segundos.
3. O incremento aproximado de velocidade $\Delta v$ adquirido pela sonda durante essa queima, utilizando a massa média da sonda ao longo do processo.

#### Resolução Passo a Passo:

**Parte 1: Cálculo do empuxo propulsivo**  
A força de empuxo média exercida pelos gases de exaustão sobre a estrutura da sonda é calculada diretamente pela relação do momento linear:

$$F_{empuxo} = \left(\frac{\Delta m}{\Delta t}\right) \cdot v_{ex}$$

Dado que a taxa de consumo é $\frac{\Delta m}{\Delta t} = \mu = 10 \text{ kg/s}$ e a velocidade de escape é $v_{ex} = 2.500 \text{ m/s}$:

$$F_{empuxo} = 10 \cdot 2.500 = 25.000 \text{ N} = 25 \text{ kN}$$

O motor propulsor gera uma força propulsiva constante de $25.000 \text{ newtons}$ ($25 \text{ kN}$).

**Parte 2: Massa consumida e massa final**  
A massa total de propelente consumida e ejetada durante o intervalo $\Delta t = 20 \text{ s}$ é:

$$\Delta m_{total} = \mu \cdot \Delta t = 10 \cdot 20 = 200 \text{ kg}$$

A massa final restante da sonda ao término do acionamento dos motores é:

$$M_{final} = M_0 - \Delta m_{total} = 2.000 - 200 = 1.800 \text{ kg}$$

**Parte 3: Incremento aproximado de velocidade**  
Pelo modelo discreto da conservação da quantidade de movimento, o impulso fornecido pelo empuxo ao longo do intervalo de queima produz uma variação na quantidade de movimento da nave:

$$I_{empuxo} = F_{empuxo} \cdot \Delta t = 25.000 \cdot 20 = 500.000 \text{ N} \cdot \text{s}$$

Como a massa da nave varia de $2.000 \text{ kg}$ para $1.800 \text{ kg}$ de forma linear, a massa média da nave durante a manobra foi de:

$$M_m = \frac{M_0 + M_{final}}{2} = \frac{2.000 + 1.800}{2} = 1.900 \text{ kg}$$

O ganho aproximado de velocidade $\Delta v$ é obtido por:

$$\Delta v \approx \frac{I_{empuxo}}{M_m} = \frac{500.000}{1.900} \approx 263,16 \text{ m/s}$$

A sonda espacial registra um incremento expressivo de aproximadamente $263 \text{ m/s}$ em sua velocidade de cruzeiro.

---

### Exemplo 5: Fragmentação de uma Granada Estática em Três Pedaços

Uma cápsula de treinamento pirotécnico de massa total $M = 1,80 \text{ kg}$ repousa sobre uma chapa de aço horizontal e plana. Em decorrência da detonação de sua carga interna, o artefato parte-se instantaneamente em exatamente três fragmentos que se deslocam no mesmo plano horizontal (bidimensional):
- O fragmento 1, de massa $m_1 = 0,40 \text{ kg}$, é expelido no sentido do semi-eixo positivo das ordenadas (Norte) com velocidade $v_1 = 30 \text{ m/s}$.
- O fragmento 2, de massa $m_2 = 0,60 \text{ kg}$, é expelido no sentido do semi-eixo positivo das abscissas (Leste) com velocidade $v_2 = 16 \text{ m/s}$.
- O fragmento 3, de massa $m_3$, é arremessado no terceiro quadrante com velocidade vetorial $\vec{v}_3$.

Determine:
1. A massa $m_3$ do terceiro fragmento.
2. As componentes cartesianas da velocidade vetorial $\vec{v}_3$ e o módulo de sua velocidade escalar.

#### Resolução Passo a Passo:

**Parte 1: Determinação da massa do terceiro pedaço**  
A conservação da massa total do sistema exige que a soma das massas dos pedaços seja igual à massa original da cápsula:

$$M = m_1 + m_2 + m_3$$

$$1,80 = 0,40 + 0,60 + m_3$$

$$1,80 = 1,00 + m_3 \implies m_3 = 1,80 - 1,00 = 0,80 \text{ kg}$$

O terceiro fragmento possui massa $m_3 = 0,80 \text{ kg}$.

**Parte 2: Determinação da velocidade vetorial do terceiro pedaço**  
Durante a detonação pirotécnica, forças químicas internas de expansão aceleram violentamente os fragmentos ao longo de uma fração de milissegundo. Desprezando qualquer atrito no plano durante esse curtíssimo evento, o sistema é isolado no plano bidimensional ($xy$).

A quantidade de movimento inicial do artefato em repouso era nula:

$$\vec{Q}_{inicial} = \vec{0}$$

Pela Conservação da Quantidade de Movimento:

$$\vec{Q}_{final} = \vec{Q}_1 + \vec{Q}_2 + \vec{Q}_3 = \vec{0}$$

$$\vec{Q}_3 = - (\vec{Q}_1 + \vec{Q}_2)$$

Analisamos o problema decompondo os vetores nos eixos cartesianos ortogonais $x$ (Leste-Oeste) e $y$ (Norte-Sul):

**No eixo horizontal $x$:**  
O fragmento 1 move-se puramente no eixo $y$, de modo que $Q_{1x} = 0$.  
O fragmento 2 move-se no sentido positivo de $x$:

$$Q_{2x} = m_2 \cdot v_2 = 0,60 \cdot (+16) = +9,6 \text{ kg} \cdot \text{m/s}$$

Para que a quantidade de movimento total no eixo $x$ seja nula:

$$Q_{1x} + Q_{2x} + Q_{3x} = 0 \implies 0 + 9,6 + Q_{3x} = 0 \implies Q_{3x} = -9,6 \text{ kg} \cdot \text{m/s}$$

Como $Q_{3x} = m_3 \cdot v_{3x}$:

$$0,80 \cdot v_{3x} = -9,6 \implies v_{3x} = -\frac{9,6}{0,80} = -12 \text{ m/s}$$

**No eixo vertical $y$:**  
O fragmento 2 move-se puramente no eixo $x$, de modo que $Q_{2y} = 0$.  
O fragmento 1 move-se no sentido positivo de $y$:

$$Q_{1y} = m_1 \cdot v_1 = 0,40 \cdot (+30) = +12 \text{ kg} \cdot \text{m/s}$$

Para que a quantidade de movimento total no eixo $y$ seja nula:

$$Q_{1y} + Q_{2y} + Q_{3y} = 0 \implies +12 + 0 + Q_{3y} = 0 \implies Q_{3y} = -12 \text{ kg} \cdot \text{m/s}$$

Como $Q_{3y} = m_3 \cdot v_{3y}$:

$$0,80 \cdot v_{3y} = -12 \implies v_{3y} = -\frac{12}{0,80} = -15 \text{ m/s}$$

**Cálculo do módulo da velocidade do fragmento 3:**  
Conhecendo as componentes ortogonais $v_{3x} = -12 \text{ m/s}$ e $v_{3y} = -15 \text{ m/s}$, aplicamos o Teorema de Pitágoras:

$$v_3 = \sqrt{(v_{3x})^2 + (v_{3y})^2} = \sqrt{(-12)^2 + (-15)^2} = \sqrt{144 + 225} = \sqrt{369} \approx 19,21 \text{ m/s}$$

O terceiro fragmento é projetado com velocidade escalar de aproximadamente $19,2 \text{ m/s}$, movendo-se na direção Sudoeste com componentes de $12 \text{ m/s}$ para o Oeste e $15 \text{ m/s}$ para o Sul.

---

### Exemplo 6: Explosão de um Projétil Balístico no Ápice da Trajetória

Um projétil balístico de massa total $M = 10 \text{ kg}$ é lançado obliquamente a partir do solo plano e descreve uma trajetória parabólica ideal no vácuo (despreze a resistência do ar). No ponto mais alto de sua trajetória, situado a uma altura vertical de $H = 45 \text{ m}$ acima do solo, sua velocidade é estritamente horizontal e vale $v_x = 40 \text{ m/s}$.

Exatamente nesse ápice, uma carga interna explode instantaneamente, partindo o projétil em dois fragmentos de massas iguais: $m_1 = 5,0 \text{ kg}$ e $m_2 = 5,0 \text{ kg}$. A explosão ocorre de forma puramente horizontal. Imediatamente após a explosão, o fragmento 1 tem sua velocidade horizontal completamente anulada ($v_{1x} = 0$) e passa a cair verticalmente em queda livre a partir do repouso. Adote a aceleração da gravidade como sendo $g = 10 \text{ m/s}^2$.

Determine:
1. A velocidade horizontal $v_{2x}$ adquirida pelo fragmento 2 imediatamente após a detonação.
2. O tempo de queda dos dois fragmentos até atingirem o solo.
3. As posições horizontais de impacto de cada fragmento em relação ao ponto de disparo original, demonstrando que a posição média ponderada do centro de massa corresponde ao alcance que o projétil teria se não tivesse explodido.

#### Resolução Passo a Passo:

**Parte 1: Conservação do momento no eixo horizontal durante a explosão**  
No instante da explosão no zênite, as forças geradas pela detonação atuam internamente entre os dois fragmentos na direção horizontal. Na horizontal, a força externa resultante é nula ($F_{ext, x} = 0$), pois a gravidade atua estritamente na vertical.

Portanto, a quantidade de movimento horizontal total conserva-se rigorosamente:

$$Q_{x, imediatamente\_antes} = Q_{x, imediatamente\_apos}$$

Antes da detonação, o projétil inteiro viajava com velocidade horizontal $v_x = 40 \text{ m/s}$:

$$Q_{x, antes} = M \cdot v_x = 10 \cdot 40 = 400 \text{ kg} \cdot \text{m/s}$$

Após a detonação:

$$Q_{x, após} = m_1 \cdot v_{1x} + m_2 \cdot v_{2x}$$

Como o fragmento 1 tem velocidade horizontal nula ($v_{1x} = 0$):

$$400 = 5,0 \cdot 0 + 5,0 \cdot v_{2x}$$

$$400 = 5,0 \cdot v_{2x} \implies v_{2x} = \frac{400}{5,0} = 80 \text{ m/s}$$

O fragmento 2 é arremessado para a frente com velocidade horizontal duplicada, atingindo $80 \text{ m/s}$.

**Parte 2: Tempo de queda a partir da altura máxima**  
Como a explosão foi puramente horizontal, nenhum dos fragmentos adquiriu velocidade vertical inicial no instante da detonação ($v_{1y} = 0$ e $v_{2y} = 0$). Ambos iniciam o movimento de descida a partir da mesma altura $H = 45 \text{ m}$ sujeitos exclusivamente à aceleração da gravidade $g = 10 \text{ m/s}^2$.

Pela função horária da posição na queda livre vertical:

$$H = \frac{g \cdot t_{queda}^2}{2}$$

$$45 = \frac{10 \cdot t_{queda}^2}{2} = 5 \cdot t_{queda}^2$$

$$t_{queda}^2 = \frac{45}{5} = 9 \implies t_{queda} = 3,0 \text{ s}$$

Ambos os fragmentos atingem o solo simultaneamente após decorridos exatamente $3,0$ segundos da explosão.

**Parte 3: Posições no solo e conservação da trajetória do centro de massa**  
Seja $X_{ápice}$ a coordenada horizontal do ponto culminante onde ocorreu a explosão. Suponha que o projétil tenha levado $t_{subida} = 3,0 \text{ s}$ para atingir o ápice. A distância percorrida pelo projétil desde a origem até o ápice foi:

$$X_{ápice} = v_x \cdot t_{subida} = 40 \cdot 3,0 = 120 \text{ m}$$

Se o projétil não tivesse explodido, ele continuaria voando a $40 \text{ m/s}$ por mais $3,0 \text{ s}$ durante a descida, atingindo o solo no alcance normal $X_{normal}$:

$$X_{normal} = X_{ápice} + v_x \cdot t_{queda} = 120 + 40 \cdot 3,0 = 120 + 120 = 240 \text{ m}$$

Agora, analisamos os pontos de pouso reais dos fragmentos:
- **Fragmento 1 ($m_1 = 5,0 \text{ kg}$):** Possuindo velocidade horizontal nula ($v_{1x} = 0$), ele cai em linha reta vertical a partir do ponto de explosão, atingindo o solo na posição:
  $$X_1 = X_{ápice} = 120 \text{ m}$$
- **Fragmento 2 ($m_2 = 5,0 \text{ kg}$):** Possuindo velocidade horizontal $v_{2x} = 80 \text{ m/s}$, ele se desloca horizontalmente durante a descida pela distância:
  $$\Delta X_2 = v_{2x} \cdot t_{queda} = 80 \cdot 3,0 = 240 \text{ m}$$
  Portanto, sua posição final no solo é:
  $$X_2 = X_{ápice} + \Delta X_2 = 120 + 240 = 360 \text{ m}$$

Calculando a posição do Centro de Massa ($X_{CM}$) do conjunto de fragmentos no instante do impacto no solo:

$$X_{CM} = \frac{m_1 \cdot X_1 + m_2 \cdot X_2}{m_1 + m_2} = \frac{5,0 \cdot 120 + 5,0 \cdot 360}{5,0 + 5,0} = \frac{600 + 1.800}{10} = \frac{2.400}{10} = 240 \text{ m}$$

O centro de massa atinge o solo rigorosamente na coordenada $240 \text{ m}$, exatamente a mesma posição onde o projétil intacto aterrissaria! Isso ilustra de maneira magnífica que as forças internas da explosão não conseguiram alterar a trajetória do centro de massa do sistema.

---

## Erros Comuns

A tabela a seguir sistematiza os equívocos mais recorrentes cometidos no estudo e na resolução de problemas sobre a conservação da quantidade de movimento, apontando os diagnósticos e os raciocínios corretivos adequados.

| Padrão de Erro | Explicação | Raciocínio Corretivo |
|---|---|---|
| **Tratamento Escalar de Grandeza Vetorial** | Somar simplesmente os valores absolutos das quantidades de movimento sem considerar os sentidos opostos (ex.: achar que dois corpos iguais movendo-se um contra o outro têm momento total $2mv$ em vez de zero). | A quantidade de movimento é estritamente vetorial ($\vec{Q} = m \cdot \vec{v}$). Em problemas unidimensionais, defina sempre um eixo de referência e atribua sinais algébricos positivos e negativos aos sentidos de deslocamento. Corpos em sentidos opostos possuem sinais contrários e subtraem-se. |
| **Confundir Conservação de Momento com Conservação de Energia** | Acreditar que a conservação da quantidade de movimento implica obrigatoriamente a conservação da energia mecânica total do sistema. | A quantidade de movimento total conserva-se em **qualquer sistema isolado de forças externas**, independentemente das transformações de energia. Em explosões e disparos, a energia mecânica aumenta drasticamente devido à conversão de energia química potencial em cinética. Em deformações plásticas, a energia cinética diminui. |
| **Tentativa de Autopropulsão por Forças Internas** | Acreditar que é possível acelerar um veículo aplicando forças em suas partes internas (ex.: tentar empurrar um automóvel para a frente empurrando o painel a partir do banco do motorista). | Pela Terceira Lei de Newton, forças internas atuam em pares de ação e reação que se anulam mutuamente no sistema global ($\sum \vec{F}_{int} = \vec{0}$). Forças internas jamais alteram a quantidade de movimento do centro de massa. Para alterar o movimento global, é obrigatório haver interação com o meio externo (atrito dos pneus com o solo). |
| **O Mito do Apoio Atmosférico para Foguetes** | Supor que o foguete só consegue acelerar se houver ar externo contra o qual os gases expelidos possam "empurrar" ou "apoiar-se". | O foguete acelera pela expulsão direta de massa de combustível gasoso para trás. Pela conservação da quantidade de movimento, ao arremessar massa em alta velocidade para um lado, o corpo restante é impulsionado para o lado oposto. O vácuo absoluto é o ambiente ideal para foguetes, pois não oferece resistência aerodinâmica. |
| **Ignorar o Isolamento Uniaxial em Sistemas Balísticos** | Abandonar a conservação da quantidade de movimento em lançamentos com explosões pelo fato de a gravidade atuar sobre o sistema. | A conservação do momento pode ocorrer de forma unidimensional independente. A força peso atua apenas no eixo vertical ($y$). Se a resistência do ar for desprezada, não atuam forças externas no eixo horizontal ($x$). Portanto, a componente horizontal da quantidade de movimento ($Q_x$) permanece rigorosamente conservada antes, durante e após qualquer explosão. |
| **Confundir Força Externa Nula com Velocidade Nula dos Corpos** | Supor que a ausência de forças externas significa que nenhum corpo individual do sistema pode sofrer acelerações ou alterar sua velocidade. | A condição $\sum \vec{F}_{ext} = \vec{0}$ garante apenas que a quantidade de movimento vetorial total do conjunto é constante. Forças internas intensas podem acelerar drasticamente corpos individuais do sistema, contanto que as variações dos momentos individuais somem exatamente zero. |

---

## Conexões Interdisciplinares

O Princípio da Conservação da Quantidade de Movimento articula-se de maneira profunda e estruturante com múltiplos ramos do conhecimento científico e tecnológico:

- **Engenharia Aeroespacial e Conquista Espacial:** O projeto e a operação de lançadores espaciais (como o Saturn V, os ônibus espaciais e os foguetes Falcon 9 da SpaceX) baseiam-se integralmente na física da conservação da quantidade de movimento. Os engenheiros utilizam a equação de propulsão para dimensionar a fração de massa de propelente necessária para colocar cargas úteis em órbita terrestre ou enviá-las a Marte. Além disso, sistemas modernos de propulsão iônica aceleram átomos de gás xenônio por meio de campos eletrostáticos a velocidades superiores a $30.000 \text{ m/s}$. Embora a vazão de massa seja minúscula, a altíssima velocidade de exaustão gera empuxo contínuo com eficiência incomparável em missões de longa duração no espaço profundo.
- **Biologia e Zoologia Marinha (Retropropulsão em Cefalópodes):** Na natureza marinha, animais invertebrados da classe dos cefalópodes — como polvos, lulas e sépias — utilizam a locomoção por propulsão a jato d'água há mais de quatrocentos milhões de anos. O animal suga água lentamente para o interior de sua cavidade do manto e, ao contrair subitamente sua musculatura radial e circular, expele um jato de água em alta pressão através de um sifão tubular articulado. Pela conservação da quantidade de movimento do sistema isolado (lula mais água), a ejeção do fluido para a retaguarda arremessa o animal em sentido oposto em uma fração de segundo, permitindo escapadas fulminantes contra predadores nos recifes de corais.
- **Segurança Veicular e Medicina Forense:** Na investigação de acidentes de trânsito e na engenharia forense, peritos utilizam a conservação da quantidade de movimento vetorial bidimensional para reconstruir a dinâmica de colisões entre automóveis, caminhões e motocicletas. A partir das massas dos veículos, da localização do ponto de impacto, das trajetórias de deslizamento pós-colisão e das marcas de frenagem gravadas no asfalto, os analistas determinam com exatidão as velocidades vetoriais instantâneas dos veículos momentos antes do acidente, identificando excessos de velocidade e violações de sinalização viária.
- **História e Filosofia da Ciência:** A formulação da quantidade de movimento marca a transição da física qualitativa aristotélica para a ciência moderna mecanicista no século XVII. Filósofos naturais como René Descartes tentaram conceituar uma "quantidade de movimento" invariante no universo (*quantitas motus*), calculando-a de forma escalar pelo produto da massa pela velocidade. Foi Isaac Newton quem refinou decisivamente o conceito ao reconhecer sua natureza estritamente vetorial, unificando a dinâmica das forças de contato com as leis celestes. Posteriormente, no início do século XX, a matemática alemã Emmy Noether demonstrou que a conservação da quantidade de movimento é a manifestação da homogeneidade do espaço físico (invariância das leis naturais sob translações espaciais).

---

## Resumo para Revisão

- **Definição da Quantidade de Movimento:** Vetor $\vec{Q} = m \cdot \vec{v}$, possuindo rigorosamente a mesma direção e o mesmo sentido do vetor velocidade. No SI, mede-se em $\text{kg} \cdot \text{m/s}$ (equivalente a $\text{N} \cdot \text{s}$).
- **Forças Internas vs. Forças Externas:** Pela Terceira Lei de Newton, todas as forças internas de um sistema somam-se identicamente a zero ($\sum \vec{F}_{int} = \vec{0}$). As forças internas não são capazes de alterar o momento linear global do sistema.
- **Condição de Conservação:** Um sistema é mecanicamente isolado quando a resultante de todas as forças externas que atuam sobre ele é nula ($\sum \vec{F}_{ext} = \vec{0}$). Sob essa condição, a quantidade de movimento total é estritamente constante: $\vec{Q}_{inicial} = \vec{Q}_{final}$.
- **Conservação Uniaxial:** A lei aplica-se independentemente a cada eixo de coordenadas ortogonais. Se a resultante das forças externas em um eixo específico for nula ($\sum F_{ext, x} = 0$), a componente $Q_x$ do momento total é conservada, mesmo que atuem forças em outras direções (como a gravidade no eixo vertical).
- **Aproximação do Choque:** Durante acontecimentos de curtíssima duração temporal (como colisões, disparos e explosões), as forças impulsivas internas são colossais, tornando o impulso de forças externas não impulsivas totalmente desprezível. O sistema pode ser considerado isolado durante o evento percussivo.
- **Recuo em Armas e Canhões:** Em um disparo a partir do repouso, a conservação do momento linear impõe $M \cdot \vec{v}_R + m \cdot \vec{v}_p = \vec{0}$. O canhão adquire velocidade no sentido oposto ao projétil, com módulo inversamente proporcional à sua massa ($v_R = \frac{m}{M} v_p$). A maior parte da energia cinética fica retida no projétil ($E_{cp} / E_{cR} = M / m$).
- **Propulsão de Foguetes no Vácuo:** Foguetes aceleram pela ejeção de massa gasosa a alta velocidade para trás, dispensando qualquer apoio na atmosfera. A força média de empuxo desenvolvida é dada por $F_{empuxo} = \left(\frac{\Delta m}{\Delta t}\right) \cdot v_{ex}$.
- **Explosões e Fragmentações:** Em explosões de corpos estáticos, a soma vetorial dos momentos de todos os fragmentos é nula ($\sum \vec{Q}_k = \vec{0}$). Em corpos em movimento parabólico, o centro de massa do conjunto continua descrevendo a mesma trajetória parabólica inalterada após a fragmentação.
- [Avançar para: Choques Mecânicos e Coeficiente de Restituição (fis1-c16-obj3-choques-mecanicos.md)](fis1-c16-obj3-choques-mecanicos.md)

---

## Referências

- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**: Educação é a Base. Brasília, DF: MEC/SEB, 2018.
- HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. **Fundamentos de Física**: Mecânica. 10. ed. Rio de Janeiro: LTC, 2016. v. 1.
- NUSSENZVEIG, Herch Moysés. **Curso de Física Básica**: Mecânica. 5. ed. São Paulo: Blucher, 2013. v. 1.
- RAMALHO JÚNIOR, Francisco; FERRARO, Nicolau Gilberto; SOARES, Paulo Antônio de Toledo. **Os Fundamentos da Física**: Mecânica. 11. ed. São Paulo: Moderna, 2014. v. 1.
- SEARS, Francis W.; ZEMANSKY, Mark W.; YOUNG, Hugh D.; FREEDMAN, Roger A. **Física I**: Mecânica. 14. ed. São Paulo: Pearson Education do Brasil, 2016.
- TIPLER, Paul A.; MOSCA, Gene. **Física para Cientistas e Engenheiros**: Mecânica, Oscilações e Ondas, Termodinâmica. 6. ed. Rio de Janeiro: LTC, 2009. v. 1.

---

> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`fis1-c16-obj2-conservacao-quantidade-movimento-exercicios.md`) utilizando a skill **Exercise Creator**.

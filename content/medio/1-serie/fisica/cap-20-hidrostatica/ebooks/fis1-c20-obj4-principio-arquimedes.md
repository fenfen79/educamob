---
série: "1ª Série"
disciplina: "Física"
unidade_temática: "Mecânica (Hidrostática)"
objeto_de_conhecimento: "Princípio de Arquimedes e Empuxo"
habilidades: "EM13CNT101, EM13CNT301, EM13CNT303"
pré-requisitos: "Teorema de Stevin, Pressão Hidrostática e Equilíbrio de Corpos Rígidos"
nível_dificuldade: "Avançado"
tempo_estimado_de_leitura: "45 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Princípio de Arquimedes", "Empuxo", "Flutuação", "Peso Aparente", "Centro de Carena", "Massa Específica", "Estabilidade Hidrostática", "Líquidos Imiscíveis"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC); HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. Fundamentos de Física, vol. 2; RAMALHO, Francisco; FERRARO, Nicolau; TOLEDO, Paulo. Os Fundamentos da Física, vol. 1; NUSSENZVEIG, Herch Moysés. Curso de Física Básica, vol. 2; TIPLER, Paul A.; MOSCA, Gene. Física para Cientistas e Engenheiros, vol. 1; SEARS, Francis W.; ZEMANSKY, Mark W.; YOUNG, Hugh D.; FREEDMAN, Roger A. Física II."
---

# Princípio de Arquimedes e Empuxo

## Conceitos

A Hidrostática atinge seu ápice fenomenológico e prático na análise da interação mecânica global entre fluidos em repouso e corpos sólidos neles imersos (Nussenzveig, 2014, p. 248). O fenômeno cotidiano da flutuação de navios cargueiros construídos em aço pesado, a ascensão vertiginosa de balões meteorológicos na atmosfera e a perceptível sensação de leveza que experimentamos ao mergulhar em uma piscina encontram explicação rigorosa no conceito de **Empuxo** e na lei que governa a sua gênese: o **Princípio de Arquimedes**.

Historicamente, o princípio remonta ao terceiro século antes de Cristo, formulado pelo matemático, físico e inventor grego Arquimedes de Siracusa (c. 287 a.C. – c. 212 a.C.) em seu tratado fundamental *Sobre os Corpos Flutuantes* (*De Corporibus Fluitantibus*). De acordo com a tradição clássica preservada pelos escritos do arquiteto romano Vitrúvio na obra *De Architectura*, o rei Hierão II de Siracusa encomendou uma coroa votiva aos deuses feita inteiramente em ouro e suspeitou que os artesãos tivessem retido parte do metal nobre, substituindo-o por prata de menor valor. Arquimedes recebeu a incumbência de desvendar a suspeita de fraude sem danificar a peça sagrada. Ao entrar em uma banheira pública completamente cheia e constatar o transbordamento da água à medida que seu corpo submergia, Arquimedes compreendeu que sólidos de massas rigorosamente idênticas, porém compostos de materiais com densidades distintas, deslocam volumes desiguais de água. Essa percepção permitiu comparar o volume deslocado pela coroa com o volume de uma massa de ouro puro de mesmo peso, confirmando a fraude e inaugurando os alicerces da mecânica dos fluidos experimental (Tipler e Mosca, 2009, p. 415).

Na Base Nacional Comum Curricular (BNCC), o domínio da hidrostática e das forças de empuxo mobiliza as competências fundamentais da área de Ciências da Natureza e suas Tecnologias no Ensino Médio, capacitando os estudantes a analisar quantitativamente o equilíbrio hidrostático, projetar embarcações e estruturas flutuantes, e interpretar fenômenos térmicos e dinâmicos nos oceanos e na atmosfera terrestre (Brasil, 2018, p. 556).

### 1. Definição Física e Origem Mecânica do Empuxo

Quando um corpo se encontra imerso — total ou parcialmente — em um fluido em equilíbrio sob ação de um campo gravitacional uniforme, o líquido ou gás circunvizinho exerce forças de compressão normais em toda a extensão superficial externa do objeto (Halliday et al., 2016, p. 385). Como a pressão hidrostática em um líquido homogêneo cresce linearmente com a profundidade vertical por força direta do Teorema de Stevin ($P = P_0 + \rho_f g h$), os pontos situados na porção inferior do corpo acham-se submetidos a pressões invariavelmente superiores àquelas atuantes nos pontos de menor profundidade da porção superior.

A resultante vetorial de todas as forças de pressão distribuídas exercidas pelo fluido ao longo de toda a superfície externa fechada do objeto denomina-se **Empuxo** ($\vec{E}$). Por decorrência direta da simetria horizontal do campo de pressão hidrostática, as forças de compressão atuantes nas paredes laterais anulam-se mutuamente em cada cota de profundidade, restando uma resultante vertical líquida orientada de baixo para cima (Sears et al., 2008, p. 388).

#### Dedução Algébrica Formal da Força de Empuxo para um Bloco Submerso
Para demonstrar algebricamente a origem mecânica do empuxo com clareza no Ensino Médio, consideremos um corpo sólido homogêneo com geometria de um paralelepípedo reto (ou um cilindro reto) de área da base constante $A$ e altura vertical $H$, totalmente imerso na vertical no interior de um fluido incompressível e homogêneo de massa específica $\rho_f$. O local possui aceleração da gravidade de módulo $g$.

Seja a base superior do bloco posicionada a uma profundidade horizontal $h_1$ abaixo da superfície livre do fluido, e a base inferior posicionada a uma profundidade horizontal $h_2 = h_1 + H$.

1. **Forças nas faces laterais:**
   Em qualquer profundidade intermediária $y$, a pressão atua perpendicularmente à superfície lateral do bloco. Para qualquer elemento de área na parede lateral direita, existe um elemento simétrico correspondente na parede lateral esquerda à mesmíssima profundidade. Como a profundidade é idêntica, a pressão hidrostática é a mesma, gerando forças opostas de mesmo módulo. Portanto, as forças horizontais anulam-se rigorosamente duas a duas em todas as direções:
   $$\vec{F}_{\text{lateral, resultante}} = \vec{0}$$

2. **Força na base superior:**
   A base superior do bloco está contida em um plano horizontal de profundidade constante $h_1$. A pressão hidrostática atuante nessa face é dada pelo Teorema de Stevin por $P_1 = P_0 + \rho_f g h_1$, onde $P_0$ representa a pressão atuante na superfície livre do líquido (pressão atmosférica). A força hidrostática resultante exercida pelo fluido sobre a face superior do bloco atua perpendicularmente para baixo:
   $$F_{\text{sup}} = P_1 \cdot A = (P_0 + \rho_f g h_1) \cdot A$$

3. **Força na base inferior:**
   A base inferior do bloco está contida no plano horizontal de profundidade constante $h_2$. A pressão hidrostática atuante nessa face mais profunda vale $P_2 = P_0 + \rho_f g h_2$. A força exercida pelo líquido sobre a face inferior atua perpendicularmente para cima:
   $$F_{\text{inf}} = P_2 \cdot A = (P_0 + \rho_f g h_2) \cdot A$$

4. **Resultante das forças de pressão do fluido (Empuxo $E$):**
   Como $h_2 > h_1$, a pressão na base inferior é estritamente maior do que a pressão no topo ($P_2 > P_1$). Consequentemente, a força ascendente que empurra a base para cima supera a força descendente que empurra o topo para baixo ($F_{\text{inf}} > F_{\text{sup}}$). A força resultante vertical que o fluido exerce sobre o bloco é o empuxo:
   $$E = F_{\text{inf}} - F_{\text{sup}}$$
   Substituindo as expressões das forças de pressão:
   $$E = (P_2 \cdot A) - (P_1 \cdot A) = (P_2 - P_1) \cdot A$$
   $$E = \left[ (P_0 + \rho_f g h_2) - (P_0 + \rho_f g h_1) \right] \cdot A$$
   $$E = \rho_f g (h_2 - h_1) \cdot A$$

Como a diferença entre as cotas verticais corresponde exatamente à altura do corpo ($h_2 - h_1 = H$) e o produto da área da base pela altura representa o volume total do bloco ($V = A \cdot H$), e considerando que todo o corpo está submerso ($V_{\text{sub}} = V$):
$$E = \rho_f \cdot g \cdot (A \cdot H) = \rho_f \cdot g \cdot V_{\text{sub}}$$

O produto entre a massa específica do fluido ($\rho_f$) e o volume submerso do corpo ($V_{\text{sub}}$) representa com precisão matemática a massa $m_f$ do volume de fluido que ocuparia aquela mesma porção de espaço caso o corpo não estivesse ali (a massa do fluido deslocado):
$$m_f = \rho_f \cdot V_{\text{sub}}$$

Multiplicando essa massa pela gravidade $g$, obtemos exatamente o peso da quantidade de fluido deslocada pelo corpo:
$$E = m_f \cdot g = P_{\text{deslocado}}$$

Dessa dedução direta decorre o resultado central da hidrostática: o módulo do empuxo equivale rigorosamente ao módulo do peso do fluido deslocado pelo volume submerso do corpo (Ramalho et al., 2012, p. 335).

#### Generalização Conceitual para Corpos de Geometria Arbitrária (O Argumento do Fluido Substituído)
A validade do Princípio de Arquimedes não depende de o corpo possuir faces planas ou formato regular de cilindro ou paralelepípedo. Ele aplica-se com exatidão a corpos com qualquer geometria tridimensional, regular ou irregular, como esferas, elipsoides, rochas rugosas ou cascos complexos de navios.

Para compreender esse fato no Ensino Médio com absoluto rigor físico e sem recorrer ao cálculo avançado, recorre-se ao célebre **Argumento do Fluido Substituído em Repouso**, formulado como um experimento mental:

1. **A porção imaginária de fluido em equilíbrio:**
   Considere um recipiente preenchido com um fluido homogêneo em repouso estático. Isole mentalmente no interior desse líquido uma região de volume $V$ delimitada por uma superfície imaginária fechada arbitrária, exatamente com o formato do corpo sólido que se deseja analisar.
   Como todo o líquido do recipiente encontra-se em repouso mecânico, essa porção delimitada de fluido está em perfeito equilíbrio estático.
   Quais forças atuam sobre ela?
   - A força gravitacional de atração terrestre sobre aquela quantidade de fluido, isto é, o peso da porção de fluido: $\vec{P}_f = m_f \cdot \vec{g} = \rho_f \cdot V \cdot \vec{g}$, atuando verticalmente para baixo.
   - O conjunto de todas as forças de pressão exercidas pelo fluido externo sobre o contorno fechado imaginário dessa porção.
   Para que a porção isolada de fluido permaneça estática em repouso, a resultante de todas as forças de pressão externas (o Empuxo $\vec{E}$) deve anular exatamente o seu peso:
   $$\vec{E} + \vec{P}_f = \vec{0} \implies \vec{E} = - \vec{P}_f$$
   Portanto, a intensidade do empuxo exercido pelo fluido externo sobre aquela fronteira equivale numericamente ao peso da porção de fluido contida no interior:
   $$E = m_f \cdot g = \rho_f \cdot V \cdot g$$

2. **A substituição da porção pelo corpo sólido:**
   Agora, imagine que retiramos aquela porção de fluido e posicionamos, no mesmo exato lugar, um sólido rígido com o mesmíssimo formato e volume exterior.
   O fluido circundante não possui nenhuma alteração em seu estado de repouso ou em suas profundidades: a pressão em cada ponto do líquido ao redor continua sendo a mesma dada pelo Teorema de Stevin. As forças de contato que o fluido externo exerce sobre as paredes do sólido são rigorosamente as mesmas forças que ele exercia anteriormente sobre as paredes da porção imaginária de fluido, pois o fluido ao redor não é influenciado pelo material que compõe o interior do objeto (seja ele chumbo, madeira, plástico ou ar).
   Logo, a resultante de todas as forças de pressão exercidas pelo fluido sobre o corpo sólido continua sendo exatamente igual ao empuxo original:
   $$E = P_{\text{fluido deslocado}} = \rho_f \cdot V_{\text{sub}} \cdot g$$

3. **Decomposição em prismas verticais finos:**
   Alternativamente, podemos visualizar qualquer sólido tridimensional irregular como sendo construído pela justaposição de inúmeras colunas prismáticas verticais delgadas contíguas. Cada prisma individual possui base horizontal de pequena área $\Delta A_i$ e altura vertical $\Delta h_i$. Para cada um desses prismas elementares, aplica-se a dedução do bloco reto: as faces laterais anulam-se e a diferença de pressão entre a base e o topo gera uma força ascendente parcial $\Delta E_i = \rho_f g \Delta h_i \Delta A_i = \rho_f g \Delta V_i$. Somando as forças de todas as colunas que compõem o sólido, obtemos:
   $$E = \sum \Delta E_i = \rho_f g \sum \Delta V_i = \rho_f g V_{\text{sub}}$$
   Essa demonstração confirma que o empuxo depende única e exclusivamente do volume imerso e da densidade do líquido circundante, sendo absolutamente independente do formato geométrico e da composição material interna do corpo (Nussenzveig, 2014, p. 250).

### 2. O Enunciado Formal do Princípio de Arquimedes

O **Princípio de Arquimedes** é formalmente enunciado nos seguintes termos canônicos:

> *Todo corpo total ou parcialmente submerso em um fluido em repouso mecânico sofre a ação de uma força vertical orientada para cima, denominada empuxo ($\vec{E}$), cuja intensidade é numericamente igual ao módulo do peso do fluido deslocado pelo volume imerso do corpo.*

Em termos escalares:
$$E = \rho_f \cdot V_{\text{sub}} \cdot g$$

Onde:
- $E$ é o módulo da força de empuxo, expresso em newtons ($\text{N}$);
- $\rho_f$ é a massa específica (ou densidade absoluta) do fluido, expressa em quilogramas por metro cúbico ($\text{kg/m}^3$);
- $V_{\text{sub}}$ é o volume da porção do corpo que se encontra efetivamente submersa no interior do fluido, expresso em metros cúbicos ($\text{m}^3$);
- $g$ é o módulo da aceleração da gravidade local, expresso em metros por segundo ao quadrado ($\text{m/s}^2$).

### 3. Ponto de Aplicação do Empuxo: Centro de Carena e Estabilidade Hidrostática

Toda força mecânica distribuída ao longo de um corpo contínuo possui uma linha de ação e um ponto equivalente de aplicação no espaço. Para a força gravitacional peso ($\vec{P}$), esse ponto de aplicação é o **Centro de Gravidade** ($G$) do corpo, que corresponde ao baricentro da distribuição de sua própria massa sólida.

Para a força hidrostática de empuxo ($\vec{E}$), o ponto de aplicação não coincide necessariamente com o centro de gravidade do objeto. O empuxo aplica-se no centro de gravidade da quantidade de fluido que foi deslocada, ponto denominado na arquitetura naval e na engenharia mecânica como **Centro de Empuxo** ou **Centro de Carena** ($C$) (Tipler e Mosca, 2009, p. 417).

- Se o corpo estiver inteiramente submerso e for perfeitamente homogêneo em sua composição de massa, o Centro de Gravidade ($G$) coincide perfeitamente com o Centro de Carena ($C$).
- Se o corpo possuir distribuição heterogênea de massa (por exemplo, um cilindro com chumbo na base e cortiça no topo), ou se estiver apenas parcialmente submerso, $G$ e $C$ ocupam posições geométricas distintas no espaço tridimensional.

#### Estabilidade de Corpos Flutuantes e o Metacentro
A distância e o alinhamento espacial entre o centro de gravidade $G$ e o centro de carena $C$ ditam o comportamento de estabilidade rotacional de corpos imersos ou flutuantes (embarcações marinhas, submarinos, icebergs e boias de sinalização):

1. **Corpos Totalmente Submersos (ex: Submarinos e Balões Aerostáticos):**
   - **Equilíbrio Estável:** O centro de gravidade $G$ localiza-se verticalmente abaixo do centro de carena $C$. Quando o objeto sofre uma inclinação angular acidental ($\theta$), a força peso $\vec{P}$ e o empuxo $\vec{E}$ passam a ter linhas de ação desalinhadas, produzindo um torque restaurador (binário de forças) que faz o corpo retornar imediatamente à posição de aprumo ereto original.
   - **Equilíbrio Instável:** O centro de gravidade $G$ localiza-se acima do centro de carena $C$. Qualquer leve perturbação angular gera um torque desestabilizador que afasta o corpo ainda mais de sua posição de equilíbrio, culminando no capotamento ou emborcamento do objeto.
   - **Equilíbrio Indiferente:** $G$ e $C$ coincidem no mesmo ponto. Em qualquer orientação em que o corpo seja girado, as forças permanecem colineares e o torque resultante é nulo.

2. **Corpos Parcialmente Flutuantes (ex: Cascos de Navios e Barcos):**
   Em uma embarcação flutuando na linha d'água, o centro de gravidade $G$ pode situar-se acima do centro de carena $C$ sem que ocorra emborcamento imediato. Quando o casco aderna (inclina lateralmente por um ângulo $\theta$), a geometria do volume submerso altera-se assimetricamente: uma das bordas penetra mais fundo na água e a outra borda emerge. Consequentemente, o centro de carena desloca-se lateralmente da posição original $C$ para uma nova posição geométrica $C'$.
   
   A reta vertical que passa pela nova posição $C'$ intercepta o eixo longitudinal de simetria da embarcação em um ponto fundamental denominado **Metacentro** ($M$).
   - Se o metacentro $M$ estiver posicionado acima do centro de gravidade $G$ (altura metacêntrica $\overline{GM} > 0$), a linha de ação do empuxo produz um torque de endireitamento que reconduz o navio à postura ereta estável.
   - Se o metacentro $M$ estiver localizado abaixo do centro de gravidade $G$ ($\overline{GM} < 0$), o torque originado pelo empuxo atua acelerando a rotação de inclinação, provocando o naufrágio e o tombamento irreversível da embarcação.

### 4. Condições Fundamentais de Flutuação e Equilíbrio Hidrostático

Considere um corpo maciço ou oco com volume total $V_c$, massa total $m_c$ e densidade média volumétrica $\rho_c = m_c / V_c$, abandonado em repouso no interior de um fluido homogêneo de massa específica $\rho_f$. Sobre o corpo atuam na direção vertical duas forças principais: a força peso $\vec{P}$ orientada para baixo (módulo $P = m_c g = \rho_c V_c g$) e o empuxo máximo alcançado quando todo o corpo estiver imerso $\vec{E}_{\text{máx}}$ orientado para cima (módulo $E_{\text{máx}} = \rho_f V_c g$).

A aplicação da Segunda Lei de Newton ao corpo fornece a força resultante vertical:
$$F_{\text{res}} = E_{\text{máx}} - P = (\rho_f - \rho_c) V_c g$$

A aceleração vertical instantânea ao ser liberado do repouso é obtida dividindo a força resultante pela massa total do objeto ($m_c = \rho_c V_c$):
$$a = \frac{F_{\text{res}}}{m_c} = \frac{(\rho_f - \rho_c) V_c g}{\rho_c V_c} = g \left( \frac{\rho_f}{\rho_c} - 1 \right)$$

Essa formulação dedutiva estabelece com clareza os três regimes fundamentais de movimento e equilíbrio (Ramalho et al., 2012, p. 336):

#### Caso A: $\rho_c > \rho_f$ (O Corpo Afunda)
Quando a densidade média do corpo supera a massa específica do fluido, a força peso é estritamente maior do que o empuxo máximo possível ($P > E_{\text{máx}}$). A força resultante aponta para baixo, imprimindo ao corpo uma aceleração descendente (desprezando as forças viscosas de resistência hidrodinâmica):
$$a_{\text{desc}} = g \left( 1 - \frac{\rho_f}{\rho_c} \right)$$
O corpo desce continuamente até atingir o fundo do reservatório. No fundo, a base do corpo entra em contato mecânico com a estrutura sólida, surgindo uma força normal de suporte ($\vec{N}$) que estabelece o equilíbrio estático final:
$$P = E + N \implies N = P - E$$
A força normal que o chão do recipiente aplica sobre o corpo é numericamente igual à diferença entre o peso real e o empuxo sofrido.

#### Caso B: $\rho_c = \rho_f$ (Equilíbrio Indiferente em Imersão Completa)
Quando a densidade média do corpo é idêntica à do fluido, o peso do objeto iguala perfeitamente o empuxo máximo com o corpo totalmente submerso ($P = E_{\text{máx}}$). A força resultante sobre o corpo é nula em qualquer profundidade em que ele seja posicionado no seio do fluido. O objeto permanece em repouso estático onde for deixado, em flutuação neutra (princípio utilizado por submarinos em patrulha e por peixes regulando sua bexiga natatória).

#### Caso C: $\rho_c < \rho_f$ (O Corpo Emerge e Flutua Parcialmente na Superfície)
Quando a densidade média do corpo é menor do que a massa específica do líquido, o empuxo máximo com o corpo submerso supera a força peso ($E_{\text{máx}} > P$). A força resultante aponta verticalmente para cima, acelerando o corpo em direção à superfície livre do líquido. Ao atravessar a superfície, parte do corpo projeta-se para fora do líquido, de modo que o volume submerso $V_{\text{sub}}$ passa a diminuir. Com a diminuição de $V_{\text{sub}}$, a intensidade do empuxo $E = \rho_f V_{\text{sub}} g$ decresce continuamente até igualar com exatidão o valor do peso do corpo.

Na condição final de repouso estático na superfície livre (flutuação permanente):
$$E = P$$
$$\rho_f \cdot V_{\text{sub}} \cdot g = \rho_c \cdot V_c \cdot g$$

Dividindo ambos os membros da igualdade pela gravidade $g$:
$$\rho_f \cdot V_{\text{sub}} = \rho_c \cdot V_c$$
$$\frac{V_{\text{sub}}}{V_c} = \frac{\rho_c}{\rho_f}$$

Essa relação algébrica fundamental expressa que:
- **A fração do volume total que permanece submersa em um corpo flutuante é igual à razão direta entre a massa específica média do corpo e a massa específica do líquido** (Halliday et al., 2016, p. 387).
- A fração do volume total que permanece emersa (fora do líquido, visível acima da linha d'água) é dada por:
  $$\frac{V_{\text{emerso}}}{V_c} = 1 - \frac{V_{\text{sub}}}{V_c} = 1 - \frac{\rho_c}{\rho_f} = \frac{\rho_f - \rho_c}{\rho_f}$$

### 5. O Conceito Físico de Peso Aparente

Quando sustentamos um bloco de pedra maciço no ar com o auxílio de um dinamômetro e, em seguida, mergulhamos completamente o bloco em um balde com água, observamos imediatamente que a leitura da escala do dinamômetro diminui de forma expressiva. Essa medida indicada pelo instrumento enquanto o corpo está imerso recebe o nome de **Peso Aparente** ($P_{\text{ap}}$) (Sears et al., 2008, p. 389).

É indispensável compreender que a atração gravitacional exercida pelo planeta Terra sobre o corpo e a sua massa total de matéria permanecem absolutamente inalteradas. A diminuição observada na tração do instrumento decorre do auxílio mecânico exercido pela força hidrostática de empuxo ascendente produzida pelas forças de pressão do líquido.

Analisando o equilíbrio estático de translação vertical do corpo suspenso por um fio no interior do fluido:
$$\sum \vec{F} = \vec{0} \implies \vec{T} + \vec{E} + \vec{P} = \vec{0}$$

Orientando o eixo vertical no sentido ascendente:
$$T + E - P = 0 \implies T = P - E$$

Como a tensão $T$ suportada pelo fio é a própria força medida pelo dinamômetro:
$$P_{\text{ap}} = P - E$$

Substituindo as definições analíticas de peso ($P = \rho_c V_c g$) e empuxo com imersão total ($E = \rho_f V_c g$):
$$P_{\text{ap}} = \rho_c V_c g - \rho_f V_c g = (\rho_c - \rho_f) V_c g$$
$$P_{\text{ap}} = P \left( 1 - \frac{\rho_f}{\rho_c} \right)$$

Dessa formulação decorrem conclusões fundamentais:
1. No ar atmosférico comum à pressão normal, a densidade do ar é muito baixa ($\rho_{\text{ar}} \approx 1{,}2\text{ kg/m}^3$) comparada com a densidade dos sólidos usuais ($\rho > 2000\text{ kg/m}^3$), de modo que o termo $\rho_f / \rho_c \approx 0$ e a leitura do peso no ar confunde-se praticamente com o peso gravitacional real.
2. Em líquidos densos, o empuxo cresce e o peso aparente diminui. Se a densidade do líquido igualar a densidade do corpo, o peso aparente torna-se nulo e o corpo flutua em equilíbrio indiferente sem tracionar o cabo de sustentação.

### 6. Empuxo em Sistemas Estratificados com Fluidos Imiscíveis

Em diversas situações da engenharia química, oceanografia e processos industriais, um corpo sólido interage simultaneamente com duas ou mais camadas de líquidos que não se misturam (imiscíveis), organizadas em estratos de densidades crescentes da superfície em direção ao fundo (por exemplo, uma balsa de madeira posicionada na interface entre óleo vegetal e água).

Considere um arranjo com $N$ líquidos imiscíveis superpostos com densidades $\rho_1 < \rho_2 < \dots < \rho_N$. Um corpo sólido de volume total $V_c$ e densidade intermediária atinge o equilíbrio hidrostático interceptando múltiplos estratos, de forma que parcelas de seu volume, designadas por $V_1, V_2, \dots, V_N$, ocupam individualmente cada camada líquida, satisfazendo:
$$\sum_{i=1}^{N} V_i = V_{\text{sub, total}} \le V_c$$

Pelo princípio da superposição das forças de pressão hidrostática e aplicando o raciocínio do fluido substituído a cada porção de volume contida em cada camada, cada estrato líquido exerce forças de pressão que resultam em uma força vertical ascendente parcial equivalente ao peso daquele líquido que foi deslocado: $E_i = \rho_i \cdot V_i \cdot g$.

O empuxo total resultante que atua sobre o corpo equivale à soma algébrica dos empuxos parciais exercidos pelas camadas líquidas individuais (Nussenzveig, 2014, p. 253):
$$E_{\text{total}} = \sum_{i=1}^{N} E_i = \sum_{i=1}^{N} \rho_i \cdot V_i \cdot g$$

Na condição de repouso flutuante estável ($E_{\text{total}} = P$):
$$\sum_{i=1}^{N} \rho_i \cdot V_i \cdot g = \rho_c \cdot V_c \cdot g \implies \sum_{i=1}^{N} \rho_i \cdot V_i = \rho_c \cdot V_c$$

Para o caso clássico de um corpo interceptando a fronteira de contato entre dois líquidos imiscíveis 1 e 2 (com o corpo inteiramente contido no conjunto das duas camadas, $V_1 + V_2 = V_c$):
$$\rho_1 V_1 + \rho_2 V_2 = \rho_c V_c$$

Substituindo $V_2 = V_c - V_1$:
$$\rho_1 V_1 + \rho_2 (V_c - V_1) = \rho_c V_c$$
$$V_1 (\rho_1 - \rho_2) = V_c (\rho_c - \rho_2)$$
$$\frac{V_1}{V_c} = \frac{\rho_2 - \rho_c}{\rho_2 - \rho_1}$$

De maneira análoga, a fração de volume que fica imersa na camada inferior mais densa (líquido 2) é expressa por:
$$\frac{V_2}{V_c} = \frac{\rho_c - \rho_1}{\rho_2 - \rho_1}$$

Essa relação demonstra algebricamente que a posição de equilíbrio do sólido entre as duas fases líquidas depende exclusivamente da proporção de sua massa específica em relação às massas específicas de cada um dos fluidos.

### 7. Princípio de Arquimedes em Referenciais Acelerados (Não Inerciais)

O Princípio de Arquimedes formulado para um sistema inercial sob aceleração da gravidade natural $\vec{g}$ pode ser ampliado para referenciais em movimento acelerado (referenciais não inerciais) mediante a introdução do vetor **aceleração da gravidade efetiva** ($\vec{g}_{\text{ef}}$) (Tipler e Mosca, 2009, p. 421).

Se um reservatório fechado contendo um fluido e corpos imersos encontrar-se montado em uma estrutura que se desloca com aceleração uniforme $\vec{a}$ em relação ao solo terrestre, qualquer corpo ou porção de líquido analisado a partir do referencial interno acelerado experimenta a força inercial de arrasto $-m\vec{a}$. Consequentemente, o campo gravitacional aparente dentro do reservatório passa a ser a soma vetorial:
$$\vec{g}_{\text{ef}} = \vec{g} - \vec{a}$$

A distribuição de pressão no interior do fluido organiza-se de modo que as superfícies isobáricas (planos de mesma pressão) mantêm-se rigorosamente perpendiculares à direção do vetor gravidade efetiva $\vec{g}_{\text{ef}}$. A diferença de pressão entre dois pontos separados por uma distância efetiva $h_{\text{ef}}$ ao longo dessa direção é dada pela forma adaptada do Teorema de Stevin:
$$\Delta P = \rho_f \cdot g_{\text{ef}} \cdot h_{\text{ef}}$$

Por decorrência direta das novas orientações das forças de pressão sobre o corpo, a força de empuxo hidrostático passa a atuar na direção oposta ao vetor gravidade efetiva:
$$\vec{E} = - \rho_f \cdot V_{\text{sub}} \cdot \vec{g}_{\text{ef}}$$

#### Fenômenos em Sistemas Acelerados:
- **Elevador com Aceleração Vertical:**
  Se um elevador sobe com aceleração vertical dirigida para cima ($\vec{a} = +a \hat{j}$), a gravidade efetiva percebida no interior da cabine tem módulo ampliado: $g_{\text{ef}} = g + a$. O empuxo sofrido por um bloco imerso em um recipiente dentro do elevador cresce para $E = \rho_f V (g + a)$. Como a força peso aparente do corpo também cresce na mesmíssima proporção ($P_{\text{ef}} = \rho_c V (g + a)$), a razão que dita a fração de volume submerso de um corpo flutuante permanece invariante:
  $$\frac{V_{\text{sub}}}{V_c} = \frac{\rho_c (g + a)}{\rho_f (g + a)} = \frac{\rho_c}{\rho_f}$$
- **Veículo com Aceleração Horizontal (O Fenômeno do Balão de Hélio):**
  Considere um automóvel ou vagão de trem fechado acelerando para a frente com aceleração horizontal $\vec{a} = a \hat{i}$. O vetor gravidade efetiva no interior do veículo inclina-se para trás e para baixo: $\vec{g}_{\text{ef}} = -a \hat{i} - g \hat{j}$. O ar atmosférico contido no vagão, possuindo massa e inércia mecânica, é impulsionado para a região traseira, gerando um gradiente de pressão horizontal: o ar fica mais comprimido e atinge maior pressão no fundo do veículo do que na cabine dianteira.
  
  Um balão de festa comum inflado com ar (que possui densidade média superior à do ar circundante devido à tensão da borracha elástica) sofre a inércia e é projetado para trás. Por outro lado, um balão inflado com gás hélio ($\rho_{\text{hélio}} \ll \rho_{\text{ar}}$) é dominado pela força de empuxo, que atua na direção oposta a $\vec{g}_{\text{ef}}$. Como a pressão atmosférica é mais alta na traseira do veículo, o empuxo resultante empurra o balão de hélio **para a frente**, na direção da aceleração do carro. Esse comportamento singular ilustra de forma marcante a natureza puramente pressórica do empuxo em fluidos (Ramalho et al., 2012, p. 340).

---

## Exemplos (Na Prática)

### Exemplo 1: Determinação da Fração Mássica de uma Liga Metálica (O Problema Histórico de Arquimedes)
Uma peça escultural de coroa possui massa total de $m_{\text{ar}} = 2{,}100\text{ kg}$ aferida no ar. Quando a coroa é totalmente submersa em água pura de massa específica $\rho_{\text{água}} = 1000\text{ kg/m}^3$, suspensa por uma balança hidrostática ideal, o equipamento acusa uma massa aparente de $m_{\text{ap}} = 1{,}950\text{ kg}$ (correspondendo a um peso aparente $P_{\text{ap}} = m_{\text{ap}} g$). Sabendo que a liga metálica é composta exclusivamente por uma mistura homogênea de ouro puro ($\rho_{\text{ouro}} = 19300\text{ kg/m}^3$) e prata pura ($\rho_{\text{prata}} = 10500\text{ kg/m}^3$), determine o volume total da peça, a densidade média da liga e a massa exata de ouro e prata presentes na obra. Considere $g = 9{,}80\text{ m/s}^2$.

#### Resolução Passo a Passo:

**Etapa 1: Determinação da força de empuxo e do volume total da coroa.**
A leitura com o objeto no ar fornece a força peso gravitacional real (desprezando a densidade diminuta do ar atmosférico diante da alta densidade dos metais):
$$P = m_{\text{ar}} \cdot g = 2{,}100 \cdot 9{,}80 = 20{,}58\text{ N}$$

A leitura com o objeto imerso na água fornece a força de peso aparente:
$$P_{\text{ap}} = m_{\text{ap}} \cdot g = 1{,}950 \cdot 9{,}80 = 19{,}11\text{ N}$$

A força de empuxo hidrostático exercida pela água sobre a peça imersa é a diferença entre o peso real e o peso aparente:
$$E = P - P_{\text{ap}} = 20{,}58 - 19{,}11 = 1{,}47\text{ N}$$

Pelo Princípio de Arquimedes, o empuxo relaciona-se ao volume de água deslocado pelo corpo inteiramente submerso ($V_{\text{coroa}} = V_{\text{sub}}$):
$$E = \rho_{\text{água}} \cdot V_{\text{coroa}} \cdot g$$
$$1{,}47 = 1000 \cdot V_{\text{coroa}} \cdot 9{,}80 = 9800 \cdot V_{\text{coroa}}$$
$$V_{\text{coroa}} = \frac{1{,}47}{9800} = 0{,}000150\text{ m}^3 = 1{,}50 \cdot 10^{-4}\text{ m}^3 = 150\text{ cm}^3$$

**Etapa 2: Determinação da densidade média da peça.**
A massa específica média da liga metálica que compõe a coroa é obtida dividindo sua massa total pelo seu volume geométrico:
$$\rho_{\text{méd}} = \frac{m_{\text{ar}}}{V_{\text{coroa}}} = \frac{2{,}100\text{ kg}}{1{,}50 \cdot 10^{-4}\text{ m}^3} = 14000\text{ kg/m}^3$$
Como a densidade do ouro maciço é de $19300\text{ kg/m}^3$ e a coroa apresentou uma densidade de apenas $14000\text{ kg/m}^3$, confirma-se com certeza física a hipótese de adulteração: a coroa não era feita de ouro puro.

**Etapa 3: Equacionamento do sistema de massas e volumes da liga.**
Considerando que o volume total da liga metálica corresponda à soma dos volumes ocupados pelo ouro ($V_{\text{Au}}$) e pela prata ($V_{\text{Ag}}$):
$$V_{\text{coroa}} = V_{\text{Au}} + V_{\text{Ag}}$$

Escrevendo cada volume como a razão entre a massa e a densidade respectiva ($V = m / \rho$):
$$\frac{m_{\text{Au}}}{\rho_{\text{Au}}} + \frac{m_{\text{Ag}}}{\rho_{\text{Ag}}} = V_{\text{coroa}}$$

A massa total da coroa é a soma das massas individuais de cada metal:
$$m_{\text{Au}} + m_{\text{Ag}} = m_{\text{ar}} = 2{,}100\text{ kg} \implies m_{\text{Ag}} = 2{,}100 - m_{\text{Au}}$$

Substituindo essa relação na equação dos volumes:
$$\frac{m_{\text{Au}}}{19300} + \frac{2{,}100 - m_{\text{Au}}}{10500} = 1{,}50 \cdot 10^{-4}$$

Multiplicando todos os termos pelo produto das densidades ($19300 \cdot 10500 = 202650000$):
$$10500 \cdot m_{\text{Au}} + 19300 \cdot (2{,}100 - m_{\text{Au}}) = 1{,}50 \cdot 10^{-4} \cdot 202650000$$
$$10500 \cdot m_{\text{Au}} + 40530 - 19300 \cdot m_{\text{Au}} = 30397{,}5$$
$$- 8800 \cdot m_{\text{Au}} = 30397{,}5 - 40530$$
$$- 8800 \cdot m_{\text{Au}} = - 10132{,}5$$
$$m_{\text{Au}} = \frac{10132{,}5}{8800} \approx 1{,}1514\text{ kg} \approx 1151{,}4\text{ g}$$

A massa de prata utilizada na falsificação é:
$$m_{\text{Ag}} = 2{,}100 - 1{,}1514 = 0{,}9486\text{ kg} \approx 948{,}6\text{ g}$$

Portanto, a liga contém aproximadamente $54{,}8\%$ de ouro e $45{,}2\%$ de prata em massa.

---

### Exemplo 2: Fração Imersa e Altura Emersa de um Iceberg em Água Salgada
Um bloco gigantesco de gelo polar (iceberg), modelado geometricamente como um prisma vertical reto de altura total $H = 40\text{ metros}$ e área de base uniforme $A$, flutua em equilíbrio estável no oceano. A massa específica do gelo polar é $\rho_{\text{gelo}} = 917\text{ kg/m}^3$ e a massa específica da água marinha é $\rho_{\text{mar}} = 1028\text{ kg/m}^3$. Calcule:
a) A fração percentual do volume total do iceberg que permanece submersa sob as águas;
b) A altura da coluna de gelo visível acima da superfície da água ($h_{\text{emersa}}$);
c) A variação na altura emersa caso o iceberg se desloque para uma baía de água doce com densidade $\rho_{\text{doce}} = 1000\text{ kg/m}^3$.

#### Resolução Passo a Passo:

**Etapa 1: Fração de volume imerso em equilíbrio flutuante.**
Para que o bloco flutue em equilíbrio hidrostático estático, a intensidade da força de empuxo deve equilibrar a força peso total do iceberg:
$$E = P$$
$$\rho_{\text{mar}} \cdot V_{\text{sub}} \cdot g = \rho_{\text{gelo}} \cdot V_{\text{total}} \cdot g$$

Dividindo a igualdade por $g \cdot V_{\text{total}}$:
$$\frac{V_{\text{sub}}}{V_{\text{total}}} = \frac{\rho_{\text{gelo}}}{\rho_{\text{mar}}}$$

Substituindo os valores das massas específicas:
$$\frac{V_{\text{sub}}}{V_{\text{total}}} = \frac{917}{1028} \approx 0{,}8920 \implies 89{,}20\%$$
Esse resultado quantifica a famosa constatação de que cerca de $89{,}2\%$ do volume de um iceberg encontra-se invisível abaixo da linha da água, projetando-se apenas $10{,}8\%$ para fora.

**Etapa 2: Determinação da altura visível da coluna de gelo.**
Como o modelo possui área de seção transversal constante $A$, o volume total é $V_{\text{total}} = A \cdot H$ e o volume submerso é $V_{\text{sub}} = A \cdot h_{\text{sub}}$, onde $h_{\text{sub}}$ representa a profundidade da base inferior do gelo.
Assim:
$$\frac{h_{\text{sub}}}{H} = \frac{V_{\text{sub}}}{V_{\text{total}}} = 0{,}8920$$
$$h_{\text{sub}} = 0{,}8920 \cdot 40\text{ m} \approx 35{,}68\text{ m}$$

A altura da coluna de gelo que se projeta acima da linha d'água vale:
$$h_{\text{emersa}} = H - h_{\text{sub}} = 40\text{ m} - 35{,}68\text{ m} = 4{,}32\text{ metros}$$

**Etapa 3: Análise do deslocamento para água doce.**
Ao navegar para águas fluviais doces com $\rho_{\text{doce}} = 1000\text{ kg/m}^3$:
$$\frac{h_{\text{sub, doce}}}{H} = \frac{\rho_{\text{gelo}}}{\rho_{\text{doce}}} = \frac{917}{1000} = 0{,}9170$$
A profundidade submersa na água doce será:
$$h_{\text{sub, doce}} = 0{,}9170 \cdot 40\text{ m} = 36{,}68\text{ metros}$$

A nova altura que se projeta acima da água será:
$$h_{\text{emersa, doce}} = 40\text{ m} - 36{,}68\text{ m} = 3{,}32\text{ metros}$$

A variação de altura visível ao transitar da água do mar para a água doce é:
$$\Delta h = h_{\text{emersa, doce}} - h_{\text{emersa, mar}} = 3{,}32 - 4{,}32 = - 1{,}00\text{ metro}$$
O iceberg afunda exatamente $1\text{ metro}$ a mais em água doce, pois, sendo o líquido menos denso, requer o deslocamento de um volume maior de água para gerar o empuxo capaz de sustentar seu peso inalterado.

---

### Exemplo 3: Equilíbrio de um Corpo na Interface entre Dois Líquidos Imiscíveis
Um cilindro rígido de madeira homogênea possui altura total $L = 50\text{ cm} = 0{,}50\text{ m}$, base de área $A = 100\text{ cm}^2$ e massa específica $\rho_c = 850\text{ kg/m}^3$. O bloco é colocado no interior de um tanque contendo duas camadas sobrepostas de líquidos imiscíveis: óleo vegetal com massa específica $\rho_1 = 800\text{ kg/m}^3$ na camada superior e água líquida com massa específica $\rho_2 = 1000\text{ kg/m}^3$ na camada inferior.
O cilindro estabiliza-se na posição vertical em repouso mecânico, interceptando a linha de fronteira entre os dois fluidos. Calcule:
a) A altura do cilindro que fica imersa na água ($L_2$) e a altura que fica imersa no óleo ($L_1$);
b) A intensidade da força total de empuxo que equilibra o cilindro, adotando $g = 10\text{ m/s}^2$.

#### Resolução Passo a Passo:

**Etapa 1: Equacionamento geométrico do sistema.**
Como a densidade do corpo ($\rho_c = 850\text{ kg/m}^3$) situa-se entre a densidade do óleo ($\rho_1 = 800\text{ kg/m}^3$) e a densidade da água ($\rho_2 = 1000\text{ kg/m}^3$), ele não afunda na água nem flutua livremente na superfície do óleo. O bloco posiciona-se em repouso atravessando a interface entre as duas camadas.
Como todo o cilindro está imerso no conjunto dos dois líquidos:
$$L_1 + L_2 = L = 0{,}50\text{ m}$$
Onde $L_1$ é a extensão do cilindro submersa no óleo e $L_2$ é a extensão submersa na água.
Multiplicando pela área uniforme $A$:
$$V_1 = A \cdot L_1 \quad \text{e} \quad V_2 = A \cdot L_2$$
$$V_1 + V_2 = V_c = A \cdot L$$

**Etapa 2: Aplicação do balanço de forças de empuxo.**
O empuxo total exercido conjuntamente pelas duas camadas de fluido deve equilibrar o peso do cilindro:
$$E_1 + E_2 = P$$
$$(\rho_1 \cdot V_1 \cdot g) + (\rho_2 \cdot V_2 \cdot g) = \rho_c \cdot V_c \cdot g$$

Cancelando a gravidade $g$ e a área comum $A$:
$$\rho_1 L_1 + \rho_2 L_2 = \rho_c L$$

Substituindo $L_1 = L - L_2$:
$$\rho_1 (L - L_2) + \rho_2 L_2 = \rho_c L$$
$$\rho_1 L - \rho_1 L_2 + \rho_2 L_2 = \rho_c L$$
$$L_2 (\rho_2 - \rho_1) = L (\rho_c - \rho_1)$$
$$L_2 = L \left( \frac{\rho_c - \rho_1}{\rho_2 - \rho_1} \right)$$

Substituindo os valores numéricos:
$$L_2 = 0{,}50 \cdot \left( \frac{850 - 800}{1000 - 800} \right) = 0{,}50 \cdot \left( \frac{50}{200} \right) = 0{,}50 \cdot 0{,}25 = 0{,}125\text{ m} = 12{,}5\text{ cm}$$

A extensão imersa na camada de óleo é:
$$L_1 = L - L_2 = 50\text{ cm} - 12{,}5\text{ cm} = 37{,}5\text{ cm} = 0{,}375\text{ m}$$
Portanto, exatamente $25\%$ do comprimento do cilindro situa-se na camada de água e $75\%$ na camada de óleo.

**Etapa 3: Determinação do empuxo total.**
Como o corpo flutua em equilíbrio mecânico estático, o empuxo total é idêntico à sua força peso:
$$V_c = A \cdot L = (100 \cdot 10^{-4}\text{ m}^2) \cdot 0{,}50\text{ m} = 0{,}0050\text{ m}^3 = 5{,}0 \cdot 10^{-3}\text{ m}^3$$
$$P = \rho_c \cdot V_c \cdot g = 850 \cdot (5{,}0 \cdot 10^{-3}) \cdot 10 = 42{,}5\text{ N}$$
Portanto:
$$E_{\text{total}} = 42{,}5\text{ N}$$

Podemos conferir a soma individual dos empuxos parciais:
$$E_1 = \rho_1 (A L_1) g = 800 \cdot (0{,}01 \cdot 0{,}375) \cdot 10 = 30{,}0\text{ N}$$
$$E_2 = \rho_2 (A L_2) g = 1000 \cdot (0{,}01 \cdot 0{,}125) \cdot 10 = 12{,}5\text{ N}$$
$$E_{\text{total}} = E_1 + E_2 = 30{,}0 + 12{,}5 = 42{,}5\text{ N}$$
A concordância exata comprova a integridade física da solução.

---

### Exemplo 4: Esfera Oca de Ferro Flutuando em Água (Condição Crítica de Flutuabilidade)
Uma esfera oca de ferro fundido com massa específica $\rho_{\text{Fe}} = 7800\text{ kg/m}^3$ possui raio exterior $R = 10{,}0\text{ cm} = 0{,}10\text{ m}$ e uma cavidade oca esférica interna concêntrica de raio $r$. O interior da cavidade é preenchido com ar de massa desprezível. Deseja-se que essa esfera oca flutue na água pura ($\rho_{\text{água}} = 1000\text{ kg/m}^3$) com exatamente a metade de seu volume externo submersa.
Determine o raio interno $r$ que a cavidade deve possuir e a espessura da parede de ferro $\Delta R = R - r$. Adote $\pi \approx 3{,}14$.

#### Resolução Passo a Passo:

**Etapa 1: Equacionamento geométrico dos volumes.**
O volume externo total da esfera delimitado pelo contorno de raio $R$ é:
$$V_{\text{ext}} = \frac{4}{3} \pi R^3 = \frac{4}{3} \pi (0{,}10)^3 = \frac{4}{3} \pi \cdot 10^{-3}\text{ m}^3$$

O volume da cavidade oca interna de raio $r$ é:
$$V_{\text{oco}} = \frac{4}{3} \pi r^3$$

O volume de metal ferroso efetivo presente na casca sólida é a diferença entre o volume externo e o volume da cavidade:
$$V_{\text{Fe}} = V_{\text{ext}} - V_{\text{oco}} = \frac{4}{3} \pi (R^3 - r^3)$$

A força peso total da esfera depende exclusivamente da massa de ferro sólido:
$$P = m_{\text{Fe}} \cdot g = \rho_{\text{Fe}} \cdot V_{\text{Fe}} \cdot g = \rho_{\text{Fe}} \cdot \frac{4}{3} \pi (R^3 - r^3) \cdot g$$

**Etapa 2: Determinação da força de empuxo na condição de projeto.**
A condição estabelece que a esfera flutue com exatamente a metade de seu volume exterior imerso na água:
$$V_{\text{sub}} = \frac{1}{2} V_{\text{ext}} = \frac{1}{2} \cdot \frac{4}{3} \pi R^3$$

O empuxo hidrostático exercido pela água sobre esse volume é dado por:
$$E = \rho_{\text{água}} \cdot V_{\text{sub}} \cdot g = \rho_{\text{água}} \cdot \left( \frac{1}{2} \frac{4}{3} \pi R^3 \right) \cdot g$$

**Etapa 3: Aplicação do equilíbrio estático.**
Para que ocorra flutuação em equilíbrio permanente:
$$P = E$$
$$\rho_{\text{Fe}} \cdot \frac{4}{3} \pi (R^3 - r^3) \cdot g = \frac{1}{2} \rho_{\text{água}} \cdot \frac{4}{3} \pi R^3 \cdot g$$

Cancelando os fatores geométricos comuns $\frac{4}{3} \pi g$:
$$\rho_{\text{Fe}} (R^3 - r^3) = \frac{1}{2} \rho_{\text{água}} R^3$$
$$R^3 - r^3 = \frac{\rho_{\text{água}}}{2 \rho_{\text{Fe}}} R^3$$
$$r^3 = R^3 \left( 1 - \frac{\rho_{\text{água}}}{2 \rho_{\text{Fe}}} \right)$$

Substituindo os valores das massas específicas:
$$\frac{\rho_{\text{água}}}{2 \rho_{\text{Fe}}} = \frac{1000}{2 \cdot 7800} = \frac{1000}{15600} = \frac{1}{15{,}6} \approx 0{,}0641$$
$$r^3 = R^3 (1 - 0{,}0641) = 0{,}9359 \cdot R^3$$

Extraindo a raiz cúbica:
$$r = R \cdot \sqrt[3]{0{,}9359} \approx 0{,}10 \cdot 0{,}9781\text{ m} \approx 0{,}0978\text{ m} = 9{,}78\text{ cm}$$

A espessura da parede metálica da casca de ferro é:
$$\Delta R = R - r = 10{,}00\text{ cm} - 9{,}78\text{ cm} = 0{,}22\text{ cm} = 2{,}2\text{ mm}$$

Esse resultado ilustra com clareza o princípio fundamental da construção naval: estruturas construídas a partir de materiais muito mais densos do que a água (como aço e ferro fundido) podem flutuar com segurança se apresentarem grandes cavidades internas vazadas, garantindo que a densidade média global do sistema ($m_{\text{total}} / V_{\text{total}}$) seja inferior à densidade da água.

---

### Exemplo 5: Dinâmica de um Corpo Abandonado no Fundo de um Líquido
Uma pequena esfera de cortiça compacta com massa $m = 0{,}050\text{ kg}$ e volume total $V = 2{,}5 \cdot 10^{-4}\text{ m}^3$ (densidade média $\rho_c = 200\text{ kg/m}^3$) é mantida presa por um grampo mecânico no fundo de um grande tanque de água pura ($\rho_{\text{água}} = 1000\text{ kg/m}^3$) a uma profundidade de $h = 4{,}0\text{ metros}$ abaixo da superfície. No instante $t = 0$, o grampo é solto e a esfera ascende acelerada. Desprezando os efeitos viscosos do atrito hidrodinâmico com a água e com o ar, determine:
a) A força de empuxo e a aceleração vertical da esfera durante a subida pelo líquido;
b) O intervalo de tempo gasto para atingir a superfície livre da água;
c) A velocidade com que a esfera alcança a superfície e a altura máxima atingida no ar acima do nível da água. Adote $g = 10\text{ m/s}^2$.

#### Resolução Passo a Passo:

**Etapa 1: Forças e aceleração ascensional no interior da água.**
Durante toda a trajetória submersa, a esfera permanece inteiramente sob a água ($V_{\text{sub}} = V$).
A força peso da esfera vale:
$$P = m \cdot g = 0{,}050 \cdot 10 = 0{,}50\text{ N}$$

A força constante de empuxo hidrostático produzida pela água é:
$$E = \rho_{\text{água}} \cdot V \cdot g = 1000 \cdot (2{,}5 \cdot 10^{-4}) \cdot 10 = 2{,}50\text{ N}$$

A força resultante vertical orientada para cima é:
$$F_{\text{res}} = E - P = 2{,}50 - 0{,}50 = 2{,}00\text{ N}$$

Pela Segunda Lei de Newton, a aceleração vertical constante do corpo na água é:
$$a = \frac{F_{\text{res}}}{m} = \frac{2{,}00\text{ N}}{0{,}050\text{ kg}} = 40\text{ m/s}^2$$

Observe que essa aceleração obedece à dedução teórica:
$$a = g \left( \frac{\rho_{\text{água}}}{\rho_c} - 1 \right) = 10 \cdot \left( \frac{1000}{200} - 1 \right) = 10 \cdot (5 - 1) = 40\text{ m/s}^2$$

**Etapa 2: Tempo de percurso no interior do líquido.**
Como o movimento vertical da esfera na água parte do repouso ($v_0 = 0$) com aceleração uniforme, usamos a função horária do Movimento Retilíneo Uniformemente Variado (MRUV):
$$\Delta y = \frac{1}{2} a t^2$$
$$4{,}0 = \frac{1}{2} \cdot 40 \cdot t^2 \implies 4{,}0 = 20 \cdot t^2$$
$$t^2 = \frac{4{,}0}{20} = 0{,}20 \implies t = \sqrt{0{,}20} \approx 0{,}447\text{ s}$$
A esfera leva aproximadamente $0{,}45\text{ segundo}$ para percorrer os 4 metros de profundidade.

**Etapa 3: Velocidade na interface e altura do lançamento no ar.**
A velocidade com que a esfera atinge a superfície da água é calculada pela Equação de Torricelli:
$$v^2 = v_0^2 + 2 a \Delta y = 0 + 2 \cdot 40 \cdot 4{,}0 = 320\text{ m}^2/\text{s}^2$$
$$v = \sqrt{320} \approx 17{,}89\text{ m/s}$$

Ao emergir completamente da água para o ar atmosférico, a força de empuxo da água cessa. Desprezando a resistência do ar e o empuxo desprezível do ar sobre a cortiça, a esfera fica submetida exclusivamente à gravidade, sofrendo uma desaceleração vertical $a_{\text{ar}} = -g = -10\text{ m/s}^2$.
No ponto de altura máxima atingido no ar ($v_{\text{topo}} = 0$):
$$v_{\text{topo}}^2 = v^2 - 2 g H_{\text{ar}}$$
$$0 = 320 - 2 \cdot 10 \cdot H_{\text{ar}} \implies 20 \cdot H_{\text{ar}} = 320$$
$$H_{\text{ar}} = \frac{320}{20} = 16{,}0\text{ metros}$$
A esfera é projetada para fora da água atingindo uma altura máxima de $16\text{ metros}$ acima da superfície do tanque.

---

### Exemplo 6: Aerostática e Balões Meteorológicos na Atmosfera
Um balão meteorológico esférico de pesquisa atmosférica é inflado ao nível do mar com gás hélio de massa específica $\rho_{\text{He}} = 0{,}18\text{ kg/m}^3$. A massa da estrutura material vazia do balão (envelope de látex flexível, cabos de retenção e caixa de instrumentos eletrônicos/radiossonda) totaliza $M = 12{,}0\text{ kg}$. O ar atmosférico circundante ao nível do mar possui massa específica de $\rho_{\text{ar}} = 1{,}22\text{ kg/m}^3$.
a) Determine o volume mínimo ($V_{\text{mín}}$) que o balão deve ser inflado para iniciar a subida com aceleração nula (limiar de ascensão vertical);
b) Supondo que o balão seja inflado com um volume total de $V = 20{,}0\text{ m}^3$, calcule a aceleração ascensional com que ele decola a partir do repouso. Considere $g = 9{,}80\text{ m/s}^2$.

#### Resolução Passo a Passo:

**Etapa 1: Equilíbrio aerostático no limiar de decolagem.**
O empuxo aerostático produzido sobre o envelope corresponde ao peso do ar deslocado por seu volume exterior:
$$E = \rho_{\text{ar}} \cdot V \cdot g$$

A força peso total do sistema é composta pelo peso da estrutura e dos instrumentos ($M g$) somado ao peso do próprio gás hélio injetado no interior do balão ($m_{\text{He}} g = \rho_{\text{He}} V g$):
$$P_{\text{total}} = (M + \rho_{\text{He}} V) \cdot g$$

No limiar de decolagem, o empuxo vertical iguala o peso total ($E = P_{\text{total}}$):
$$\rho_{\text{ar}} \cdot V_{\text{mín}} \cdot g = (M + \rho_{\text{He}} \cdot V_{\text{mín}}) \cdot g$$

Cancelando a aceleração da gravidade $g$:
$$\rho_{\text{ar}} \cdot V_{\text{mín}} - \rho_{\text{He}} \cdot V_{\text{mín}} = M$$
$$V_{\text{mín}} (\rho_{\text{ar}} - \rho_{\text{He}}) = M$$
$$V_{\text{mín}} = \frac{M}{\rho_{\text{ar}} - \rho_{\text{He}}}$$

Substituindo os valores numéricos:
$$V_{\text{mín}} = \frac{12{,}0\text{ kg}}{1{,}22\text{ kg/m}^3 - 0{,}18\text{ kg/m}^3} = \frac{12{,}0}{1{,}04} \approx 11{,}54\text{ m}^3$$
Portanto, o balão necessita de pelo menos $11{,}54\text{ m}^3$ de gás para equilibrar o seu peso e iniciar a subida.

**Etapa 2: Aceleração inicial de lançamento para um volume de $20{,}0\text{ m}^3$.**
Se o envelope for inflado até $V = 20{,}0\text{ m}^3$:
- A massa de hélio contida no interior é:
  $$m_{\text{He}} = \rho_{\text{He}} \cdot V = 0{,}18 \cdot 20{,}0 = 3{,}60\text{ kg}$$
- A massa total de matéria acelerada é:
  $$m_{\text{total}} = M + m_{\text{He}} = 12{,}0 + 3{,}60 = 15{,}60\text{ kg}$$
- O peso total do conjunto é:
  $$P_{\text{total}} = m_{\text{total}} \cdot g = 15{,}60 \cdot 9{,}80 = 152{,}88\text{ N}$$
- O empuxo produzido pelo ar atmosférico ao redor é:
  $$E = \rho_{\text{ar}} \cdot V \cdot g = 1{,}22 \cdot 20{,}0 \cdot 9{,}80 = 239{,}12\text{ N}$$

A força resultante orientada verticalmente para cima vale:
$$F_{\text{res}} = E - P_{\text{total}} = 239{,}12 - 152{,}88 = 86{,}24\text{ N}$$

Pela Segunda Lei de Newton, a aceleração inicial de subida é:
$$a = \frac{F_{\text{res}}}{m_{\text{total}}} = \frac{86{,}24\text{ N}}{15{,}60\text{ kg}} \approx 5{,}53\text{ m/s}^2$$
O balão inicia seu voo com aceleração de aproximadamente $5{,}53\text{ m/s}^2$.

---

## Erros Comuns

| Padrão de Erro | Explicação | Raciocínio Corretivo |
|---|---|---|
| Confundir Densidade do Fluido com Densidade do Corpo na Equação do Empuxo | O estudante escreve $E = \rho_{\text{corpo}} V g$ em vez de $E = \rho_{\text{fluido}} V_{\text{sub}} g$, distorcendo a natureza física da força. | O empuxo é uma força exercida **pelo fluido** sobre o corpo. Portanto, sua intensidade depende unicamente da densidade do meio fluido circundante ($\rho_f$) e do volume de fluido que foi deslocado ($V_{\text{sub}}$). A densidade do corpo entra apenas no cálculo de sua própria força peso ($P = \rho_c V_c g$). |
| Supor que o Empuxo Aumenta Conforme o Corpo Submerge Mais Fundo | Imaginar que, como a pressão hidrostática cresce com a profundidade, um submarino ou pedra totalmente submersa sofre empuxo maior a 100 metros do que a 10 metros de profundidade. | A pressão absoluta aumenta em ambas as faces (superior e inferior). Contudo, a diferença de pressão $\Delta P = \rho_f g H$ entre o topo e a base do corpo depende apenas da altura do objeto ($H$) e permanece perfeitamente constante. Desde que o fluido seja incompressível ($\rho_f = \text{constante}$) e o corpo esteja totalmente submerso, o empuxo é independente da profundidade. |
| Utilizar o Volume Total do Corpo em Casos de Flutuação Parcial | Ao calcular o empuxo sobre um navio ou pedaço de madeira flutuando, aplicar o volume total do corpo ($V_c$) na fórmula do empuxo em vez de utilizar apenas o volume que está submerso ($V_{\text{sub}}$). | O empuxo corresponde ao peso do fluido efetivamente deslocado. Se apenas uma fração do corpo penetra o fluido, o volume a ser inserido na expressão $E = \rho_f V_{\text{sub}} g$ é rigorosamente a porção imersa abaixo da linha d'água ($V_{\text{sub}} < V_c$). |
| Acreditar que Corpos com Maior Massa Sempre Afundam | Pensar que um navio de 50.000 toneladas deveria afundar porque sua massa é imensa, enquanto uma pedrinha de 5 gramas flutuaria. | A flutuabilidade não depende da massa isolada nem do volume isolado, mas sim da **densidade volumétrica média** da estrutura ($\rho_{\text{méd}} = m_{\text{total}} / V_{\text{total}}$). Um navio de aço possui casco oco repleto de ar, tornando sua densidade média global significativamente menor que a densidade da água ($1000\text{ kg/m}^3$). |
| Confundir Peso Aparente com Perda Real de Massa Material | Julgar que a matéria do objeto foi alterada ou destruída pelo líquido, fazendo o corpo perder massa real quando colocado na água. | A massa ($m$) e a atração gravitacional ($P = mg$) são grandezas intrínsecas e invariantes. O peso aparente ($P_{\text{ap}} = P - E$) é simplesmente a leitura de força em um dinamômetro resultante da subtração vetorial entre o peso real e a força hidrostática de empuxo fornecida pelo fluido. |
| Supor que a Força Normal do Fundo é Nula para Corpos que Afundam | Ao analisar um bloco de concreto repousando no fundo de uma piscina, presumir que a força normal de contato com o chão da piscina seja igual ao peso total ($N = P$) ou que o empuxo tenha deixado de atuar. | Quando um corpo afunda e assenta no fundo, o empuxo continua atuando com toda a sua intensidade ($E = \rho_f V g$). O contato com o fundo fornece a força normal complementar para garantir o equilíbrio estático: $N = P - E = P_{\text{ap}}$. Portanto, $N < P$. |

---

## Conexões Interdisciplinares

### 1. Engenharia Naval, Arquitetura Marítima e a Linha de Plimsoll
A aplicação prática de maior impacto econômico do Princípio de Arquimedes na sociedade moderna reside no comércio e no transporte marítimo global. Navios porta-contêineres, cargueiros de minério e petroleiros pesando centenas de milhares de toneladas são construídos em aço laminado de alta resistência mecânica, cuja massa específica é de cerca de $\rho_{\text{aço}} \approx 7850\text{ kg/m}^3$. A flutuação estável dessas estruturas é assegurada pelo formato oco do casco, que aprisiona volumes colossais de ar atmosférico ($\rho_{\text{ar}} \approx 1{,}2\text{ kg/m}^3$), fazendo com que a massa específica média de toda a embarcação seja consideravelmente inferior a $800\text{ kg/m}^3$.

Além disso, a densidade da água nos oceanos não é constante: ela varia de acordo com a salinidade e a temperatura da região. A água fria e salina do Atlântico Norte é mais densa do que a água morna tropical ou a água doce dos grandes estuários e rios navegáveis (como a Bacia Amazônica). Ao navegar de um ambiente salino frio para um rio de água doce, a densidade do fluido diminui e o navio afunda mais na água para deslocar a massa necessária de líquido. Para evitar que navios fossem sobrecarregados e naufragassem ao mudar de ambiente aquático, instituiu-se a **Marca de Bordo Livre de Plimsoll**, gravada nos costados de todas as embarcações mercantes internacionais. Essa escala indica a profundidade máxima segura que o casco pode submergir em diferentes tipos de água: água doce tropical (TF), água doce (F), água salgada tropical (T), água salgada de verão (S) e água de inverno no Atlântico Norte (WNA) (Ramalho et al., 2012, p. 338).

### 2. Biologia Marinha, Zoologia e Adaptações de Flutuabilidade
No ecossistema aquático marinho e dulcícola, regular a flutuabilidade sem despender esforço muscular permanente é essencial para a preservação de energia e a sobrevivência:
- **Peixes Ósseos (Teleósteos):** Desenvolveram a **bexiga natatória**, um órgão hidrostático localizado na cavidade visceral. Ao liberar gás dos capilares sanguíneos para o interior da bexiga natatória, o peixe aumenta seu volume corporal total sem alterar significativamente sua massa, diminuindo sua densidade média para subir na coluna d'água. Ao reabsorver gás para o sangue, o volume corporal diminui, aumentando a densidade média e facilitando a descida suave (Nussenzveig, 2014, p. 255).
- **Tubarões e Raias (Condríctes):** Não possuem bexiga natatória. Para atenuar a tendência de afundamento originada por sua massa muscular densa, desenvolveram um fígado de proporções avantajadas rico em **esqualeno**, um óleo lipídico com densidade de apenas $860\text{ kg/m}^3$. O fígado funciona como um flutuador interno contínuo, complementado pela sustentação dinâmica produzida pelas nadadeiras peitorais durante o nado.
- **Mergulho Humano (Fisiologia e Equipamento SCUBA):** O corpo humano possui densidade média muito próxima à da água doce ($\approx 1020\text{ a }1060\text{ kg/m}^3$). Mergulhadores autônomos utilizam o **Colete Equilibrador** (BCD - *Buoyancy Compensator Device*), uma jaqueta que recebe ar pressurizado do cilindro. Ao inflar ou desinflar o colete sob demanda, o mergulhador modula o seu volume submerso, mantendo flutuabilidade neutra na profundidade de trabalho e prevenindo descidas perigosas em fossas oceânicas ou subidas abruptas que causariam acidentes de descompressão gasosa no sangue.

### 3. Meteorologia, Climatologia e Dinâmica Atmosférica
O Princípio de Arquimedes atua igualmente em fluidos gasosos, constituindo o motor primário dos processos convectivos térmicos planetários:
- **Convecção Térmica e Formação de Tempestades:** A energia solar aquece a superfície do solo, aquecendo por condução a camada inferior de ar atmosférico. Ao ser aquecido, o ar dilata-se volumetricamente e tem sua densidade diminuída. O ar circundante, mais frio e denso, exerce uma força resultante de empuxo sobre essa massa quente, forçando-a a ascender. Essa corrente ascendente transporta umidade para camadas mais altas e frias da troposfera, gerando a condensação do vapor e originando imensas nuvens do tipo cúmulo-nimbo, associadas a chuvas e tempestades severas (Tipler e Mosca, 2009, p. 423).
- **Fenômeno da Inversão Térmica Urbana:** Em madrugadas frias de inverno, o solo perde calor rapidamente por irradiação térmica, resfriando intensamente a camada de ar em contato direto com o chão. Estabelece-se uma camada de ar frio e denso estacionada junto à superfície, sob uma camada superior de ar mais quente. Como o ar frio da base é mais denso que o ar superior, o empuxo térmico torna-se nulo, cessando as correntes verticais de dispersão atmosférica e aprisionando partículas poluentes de automóveis e fábricas junto às cidades habitadas.

### 4. Química Instrumental e Metrologia: Densímetros e Areômetros
Nas indústrias química, farmacêutica, sucroalcooleira e de bebidas, medir com rapidez e segurança a densidade de líquidos é essencial para garantir conformidade de qualidade. O equipamento padrão para essa aferição é o **Densímetro de Flutuação** (areômetro):
- Consiste em um tubo de vidro fechado contendo um lastro de chumbo no bulbo inferior (que garante que o centro de gravidade $G$ fique bem abaixo do centro de carena $C$, mantendo o instrumento na vertical) e uma haste cilíndrica delgada com marcações graduadas.
- Ao ser mergulhado no líquido em ensaio, o instrumento atinge o equilíbrio hidrostático flutuando livremente ($E = P$).
- Como o peso total do instrumento é rigorosamente constante, em líquidos de maior densidade ele precisa afundar menos para deslocar a massa de fluido equivalente ao seu peso, projetando uma extensão maior de sua haste acima da superfície. Em líquidos menos densos, o instrumento afunda mais profundamente. A escala milimetrada gravada na haste permite a leitura direta da massa específica na linha de interface com o líquido.
- Essa tecnologia está presente nos densímetros acoplados às bombas de etanol combustível nos postos automotivos (utilizados para fiscalizar se o combustível não foi fraudado com água excedente) e nos sacarímetros usados em vinícolas e cervejarias para acompanhar a fermentação de açúcares.

---

## Resumo para Revisão

- **Definição de Empuxo ($\vec{E}$):** Resultante vetorial de todas as forças de pressão distribuídas exercidas por um fluido em repouso sobre a superfície externa de um corpo imerso, apontando sempre verticalmente para cima.
- **Origem Física no Teorema de Stevin:** O empuxo decorre diretamente da diferença de profundidade e pressão entre a face inferior mais funda (sujeita a maior pressão) e a face superior de um objeto imerso: $E = F_{\text{inf}} - F_{\text{sup}} = (P_{\text{inf}} - P_{\text{sup}}) \cdot A = \rho_f g \Delta h A$.
- **Princípio de Arquimedes:** Todo corpo total ou parcialmente submerso em um fluido em repouso sofre a ação de um empuxo com módulo igual ao peso do volume de fluido deslocado: $E = \rho_f \cdot V_{\text{sub}} \cdot g$.
- **Centro de Carena ($C$):** Ponto geométrico de aplicação do empuxo, coincidente com o centro de gravidade do volume de fluido deslocado. A posição relativa de $C$ em relação ao Centro de Gravidade ($G$) e ao Metacentro ($M$) dita a estabilidade mecânica contra tombamento em navios e submarinos.
- **Critérios Fundamentais de Flutuação Estática:**
  - $\rho_c > \rho_f \implies P > E_{\text{máx}}$: o corpo afunda com aceleração $a = g (1 - \rho_f / \rho_c)$ até repousar no fundo, onde $N = P - E$.
  - $\rho_c = \rho_f \implies P = E_{\text{máx}}$: o corpo flutua em equilíbrio indiferente totalmente submerso em qualquer cota.
  - $\rho_c < \rho_f \implies E_{\text{máx}} > P$: o corpo sobe e flutua na superfície, onde a fração imersa é dada por $V_{\text{sub}} / V_c = \rho_c / \rho_f$.
- **Fração Emersa:** A proporção do corpo que permanece acima da linha da água em flutuação estática é dada por $V_{\text{emerso}} / V_c = 1 - \rho_c / \rho_f$.
- **Peso Aparente ($P_{\text{ap}}$):** Tração líquida exercida por um corpo submerso sobre uma balança ou dinamômetro: $P_{\text{ap}} = P - E = (\rho_c - \rho_f) V g = P (1 - \rho_f / \rho_c)$.
- **Fluidos Múltiplos Imiscíveis:** O empuxo total equivale à soma algébrica dos empuxos parciais exercidos pelas camadas líquidas individuais deslocadas: $E_{\text{total}} = \sum \rho_i V_i g$.
- **Referenciais Acelerados:** Em sistemas com aceleração uniforme $\vec{a}$, o empuxo atua em sentido contrário ao vetor da aceleração da gravidade efetiva $\vec{g}_{\text{ef}} = \vec{g} - \vec{a}$, o que faz com que balões de gás hélio se desloquem para a frente no interior de veículos acelerando horizontalmente.
- [Próximo Objeto de Conhecimento: Hidrodinâmica e Equação da Continuidade (../../cap-21-hidrodinamica/ebooks/fis1-c21-obj1-vazao-continuidade.md)](../../cap-21-hidrodinamica/ebooks/fis1-c21-obj1-vazao-continuidade.md)

---

## Referências

- ARQUIMEDES DE SIRACUSA. Sobre os Corpos Flutuantes. Tradução e notas críticas. In: HEATH, Thomas Little (Ed.). The Works of Archimedes. Cambridge: Cambridge University Press, 1897.
- BRASIL. Ministério da Educação. Base Nacional Comum Curricular: Educação é a Base. Brasília: MEC/SEB, 2018.
- HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. Fundamentos de Física, Volume 2: Gravitação, Ondas e Termodinâmica. 10. ed. Rio de Janeiro: LTC, 2016.
- NUSSENZVEIG, Herch Moysés. Curso de Física Básica, Volume 2: Fluidos, Oscilações e Ondas, Calor. 5. ed. São Paulo: Blucher, 2014.
- RAMALHO, Francisco; FERRARO, Nicolau Gilberto; TOLEDO, Paulo Antônio de. Os Fundamentos da Física, Volume 1: Mecânica. 10. ed. São Paulo: Moderna, 2012.
- SEARS, Francis Weston; ZEMANSKY, Mark Waldo; YOUNG, Hugh D.; FREEDMAN, Roger A. Física II: Termodinâmica e Ondas. 12. ed. São Paulo: Addison Wesley, 2008.
- TIPLER, Paul Allen; MOSCA, Gene. Física para Cientistas e Engenheiros, Volume 1: Mecânica, Oscilações e Ondas, Termodinâmica. 6. ed. Rio de Janeiro: LTC, 2009.

---

> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`fis1-c20-obj4-principio-arquimedes-exercicios.md`) utilizando a skill **Exercise Creator**.

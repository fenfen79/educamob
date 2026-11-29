---
série: "3ª Série - Ensino Médio"
disciplina: "Física"
unidade_temática: "Eletromagnetismo"
objeto_de_conhecimento: "Segunda Lei de Ohm, Resistividade e Variação com a Temperatura"
habilidades: "EM13CNT103, EM13CNT106, EM13CNT308"
pré-requisitos: "Primeira Lei de Ohm, Conceito de Corrente Elétrica, Tensão Elétrica e Resistência Elétrica"
nível_dificuldade: "Intermediário"
tempo_estimado_de_leitura: "30 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Segunda Lei de Ohm", "Resistividade Elétrica", "Condutividade Elétrica", "Geometria do Condutor", "Coeficiente Térmico de Resistividade", "Semicondutores", "Supercondutores"]
fonte_bibliografica: "BNCC (Brasil, 2018); Halliday, Resnick e Walker (2016); Nussenzveig (2014); Tipler e Mosca (2009); Sears e Zemansky (2016)"
---

# Segunda Lei de Ohm, Resistividade e Variação com a Temperatura

## Conceitos

### 1. Da Primeira à Segunda Lei de Ohm: Propriedade Circuital versus Propriedade Material

Na análise elementar dos circuitos elétricos em corrente contínua, a Primeira Lei de Ohm estabelece uma relação macroscópica operacional entre a diferença de potencial elétrico aplicada $U$ (expressa em volts), a intensidade da corrente elétrica resultante $I$ (expressa em ampères) e a resistência elétrica $R$ do elemento condutor (expressa em ohms):
$$U = R \cdot I$$

Sob essa perspectiva operacional, a grandeza resistência elétrica $R$ atua como uma constante de proporcionalidade circuital para condutores denominados ôhmicos mantidos sob temperatura rigorosamente constante (Tipler e Mosca, 2009, p. 746). Contudo, a Primeira Lei de Ohm não esclarece as razões físicas subjacentes pelas quais determinados condutores oferecem maior ou menor oposição à passagem dos portadores de carga elétrica, nem estabelece como os fatores geométricos de fabricação e a composição atômica da substância determinam o valor numérico de $R$.

Para responder a essas indagações de caráter estrutural e microscópico, entra em cena a **Segunda Lei de Ohm**, historicamente formulada e consolidada pelos trabalhos experimentais de Georg Simon Ohm e do físico francês Claude Pouillet. Enquanto a Primeira Lei descreve a resposta elétrica de um componente já construído e inserido em uma malha de circuito, a Segunda Lei de Ohm é uma lei de dimensionamento e especificação de materiais, permitindo calcular o valor ôhmico prévio de um condutor a partir de sua geometria tridimensional (comprimento e área da seção transversal) e de sua propriedade eletromecânica intrínseca, denominada **resistividade elétrica** (Halliday, Resnick e Walker, 2016, p. 138).

Essa diferenciação conceitual entre o comportamento global do componente (resistência) e a propriedade atômica intrínseca da matéria (resistividade) é um dos alicerces mais vitais do eletromagnetismo clássico e da ciência dos materiais, integrando o estudo das propriedades macroscópicas da matéria às exigências da tecnologia contemporânea (Brasil, 2018, p. 553).

---

### 2. A Formulação Matemática da Segunda Lei de Ohm e a Geometria do Condutor

Consideremos um condutor cilíndrico e homogêneo de comprimento longitudinal $L$, dotado de uma seção reta transversal constante e uniforme de área $A$, confeccionado com um material isotopicamente uniforme sob temperatura fixada. A Segunda Lei de Ohm estabelece que a resistência elétrica $R$ do condutor é diretamente proporcional ao seu comprimento longitudinal $L$, inversamente proporcional à área de sua seção transversal $A$, e diretamente dependente da resistividade intrínseca $\rho$ do material:
$$R = \rho \cdot \frac{L}{A}$$

Analisemos minuciosamente cada um dos componentes geométricos dessa equação fundamental e o mecanismo físico microscópico associado a cada dependência:

#### Proporcionalidade Direta com o Comprimento ($R \propto L$)
Microscopicamente, a passagem de corrente elétrica através de um sólido metálico ocorre pela deriva coordenada de elétrons livres submetidos à força exercida por um campo elétrico interno estabelecido pela diferença de potencial. Em sua trajetória ao longo do corpo do condutor, esses elétrons não se deslocam em linha reta livre de obstáculos; pelo contrário, eles sofrem frequentes e incessantes colisões inelásticas com os íons da rede cristalina que se encontram em agitação térmica contínua (Nussenzveig, 2014, p. 73). 

A distância média percorrida por um elétron entre duas colisões sucessivas é denominada "caminho livre médio". Quanto maior for o comprimento físico $L$ que os portadores de carga precisam atravessar para migrar de um terminal ao outro, maior será o número total de colisões dissipativas experimentadas ao longo do percurso. Como cada colisão dissipa energia mecânica dos elétrons sob a forma de calor (agitação da rede cristalina por Efeito Joule), a oposição líquida ao fluxo de carga cresce de maneira estritamente linear com o comprimento do condutor. Consequentemente, se duplicarmos o comprimento de um fio mantendo inalteradas as suas demais características, a sua resistência elétrica dobrará ($R' = 2R$).

#### Proporcionalidade Inversa com a Área da Seção Transversal ($R \propto \frac{1}{A}$)
A área da seção transversal $A$ quantifica a extensão superficial disponível para que a densidade de elétrons de condução flua simultaneamente por unidade de tempo através de um plano perpendicular à direção do transporte. Imagine o fluxo de automóveis em uma via de tráfego: uma avenida com múltiplas faixas de rolamento permite que um número substancialmente superior de veículos transite simultaneamente sem congestionamentos, reduzindo o atrito médio por veículo.

No condutor metálico, aumentar a área de seção transversal $A$ equivale microscopicamente a colocar múltiplos caminhos condutores paralelos em contato íntimo. Em um elemento transversal mais largo, os elétrons livres distribuem-se por uma frente de onda espacial mais ampla, o que reduz o número de colisões por unidade de volume transversal e eleva o fluxo global de carga para uma dada diferença de potencial aplicada. Por essa razão, a resistência elétrica varia de maneira inversamente proporcional à área transversal $A$. Se duplicarmos a seção transversal de um condutor cilíndrico, sua resistência elétrica cairá para a metade do valor original ($R' = \frac{R}{2}$).

Para condutores de seção transversal circular, comum na maioria dos cabos e fios de transmissão, a área $A$ é expressa em função do raio $r$ da circunferência ou de seu diâmetro $D$:
$$A = \pi \cdot r^2 = \pi \cdot \left(\frac{D}{2}\right)^2 = \frac{\pi \cdot D^2}{4}$$

Substituindo essa relação geométrica na Segunda Lei de Ohm, obtemos:
$$R = \rho \cdot \frac{L}{\frac{\pi \cdot D^2}{4}} = \frac{4 \cdot \rho \cdot L}{\pi \cdot D^2}$$

Essa dedução revela uma dependência funcional quadrática inversa com o diâmetro do condutor:
$$R \propto \frac{1}{D^2}$$
Isto significa que, se o diâmetro de um condutor cilíndrico for duplicado ($D' = 2D$), sua área transversal quadruplicará ($A' = 4A$), provocando uma redução da resistência elétrica para apenas um quarto do valor inicial ($R' = \frac{R}{4}$). Inversamente, se o diâmetro for reduzido à metade por um processo de desgaste ou estiramento mecânico, a resistência elétrica aumentará quatro vezes.

#### Unidades de Medida no Sistema Internacional (SI) e Unidades Práticas de Engenharia
No Sistema Internacional de Unidades (SI):
- A resistência elétrica $R$ é medida em ohms ($\Omega$);
- O comprimento longitudinal $L$ é medido em metros ($\text{m}$);
- A área da seção transversal $A$ é medida em metros quadrados ($\text{m}^2$).

Isolando a grandeza resistividade elétrica $\rho$ a partir da Segunda Lei de Ohm, determinamos sua dimensão física e sua unidade no SI:
$$\rho = R \cdot \frac{A}{L} \implies [\rho] = \frac{\Omega \cdot \text{m}^2}{\text{m}} = \Omega \cdot \text{m}$$
Portanto, a unidade padrão da resistividade no SI é o **ohm-metro** ($\Omega \cdot \text{m}$).

No cotidiano da engenharia elétrica e nas tabelas industriais de cabos condutores para instalações prediais, é frequente o uso de uma unidade prática mista, devido ao fato de os comprimentos de fiação serem ordinariamente medidos em metros ($\text{m}$), enquanto as espessuras (bitolas) dos fios comerciais são padronizadas em milímetros quadrados ($\text{mm}^2$). Nessa convenção prática, a resistividade é expressa em:
$$\frac{\Omega \cdot \text{mm}^2}{\text{m}}$$

Para converter essa unidade prática na unidade oficial do SI, aplicamos a relação métrica fundamental de conversão de área ($1\text{ mm} = 10^{-3}\text{ m} \implies 1\text{ mm}^2 = (10^{-3}\text{ m})^2 = 10^{-6}\text{ m}^2$):
$$1 \ \frac{\Omega \cdot \text{mm}^2}{\text{m}} = 1 \ \frac{\Omega \cdot 10^{-6}\text{ m}^2}{\text{m}} = 10^{-6} \ \Omega \cdot \text{m}$$
Assim, a resistividade do cobre eletrolítico puro à temperatura ambiente, comumente catalogada na engenharia como aproximadamente $0,017 \ \frac{\Omega \cdot \text{mm}^2}{\text{m}}$, corresponde no SI a $1,7 \times 10^{-8} \ \Omega \cdot \text{m}$ (Sears e Zemansky, 2016, p. 819).

---

### 3. A Resistividade Elétrica ($\rho$) e a Condutividade Elétrica ($\sigma$)

Enquanto a resistência elétrica $R$ é uma propriedade extrínseca que depende conjuntamente da substância e das dimensões geométricas do objeto fabricado, a **resistividade elétrica** ($\rho$) é uma propriedade intrínseca, que quantifica a oposição específica que a estrutura atômica e molecular de uma determinada substância impõe à movimentação dos portadores de carga, independentemente de sua forma ou de seu tamanho (Halliday, Resnick e Walker, 2016, p. 139). Um fio de cobre fino de 10 centímetros de comprimento e um bloco maciço de cobre de 1 metro cúbico possuem resistências elétricas drasticamente distintas, mas compartilham rigorosamente o mesmo valor de resistividade elétrica à mesma temperatura.

Intrinsecamente conjugada à resistividade, define-se a **condutividade elétrica** ($\sigma$) de um meio material como o inverso algébrico da sua resistividade:
$$\sigma = \frac{1}{\rho}$$

No Sistema Internacional de Unidades, a unidade de condutividade elétrica é expressa em:
$$[\sigma] = \frac{1}{\Omega \cdot \text{m}} = \Omega^{-1} \cdot \text{m}^{-1} = \text{S} \cdot \text{m}^{-1}$$
onde a unidade inversa do ohm ($\Omega^{-1}$) recebe a denominação oficial de **Siemens** ($\text{S}$). Portanto, a condutividade é expressa em siemens por metro ($\text{S/m}$). Materiais com elevada resistividade possuem baixa condutividade elétrica, enquanto materiais altamente condutores possuem ínfima resistividade.

#### Classificação dos Materiais segundo a Resistividade Elétrica
A matéria sólida apresenta uma das mais vastas faixas de variação quantitativa de propriedades físicas conhecidas na natureza em relação à resistividade elétrica, estendendo-se por mais de vinte e quatro ordens de grandeza entre excelentes condutores e isolantes de alta rigidez dielétrica:

1. **Condutores Metálicos:** Caracterizam-se por resistividades extraordinariamente baixas, tipicamente situadas na faixa de $10^{-8} \ \Omega \cdot \text{m}$ a $10^{-6} \ \Omega \cdot \text{m}$ a $20 \ ^{\circ}\text{C}$. Exemplos destacados:
   - Prata pura: $\rho \approx 1,59 \times 10^{-8} \ \Omega \cdot \text{m}$ (o melhor condutor metálico conhecido, amplamente empregado em contatos elétricos de alta precisão);
   - Cobre puro: $\rho \approx 1,68 \times 10^{-8} \ \Omega \cdot \text{m}$ (padrão mundial da indústria eletroeletrônica devido à excelente condutividade aliada à maleabilidade e custo viável);
   - Ouro: $\rho \approx 2,44 \times 10^{-8} \ \Omega \cdot \text{m}$ (altamente resistente à oxidação e corrosão, essencial em microprocessadores e conectores de placas-mãe);
   - Alumínio: $\rho \approx 2,82 \times 10^{-8} \ \Omega \cdot \text{m}$ (possui resistividade superior à do cobre, mas densidade mássica cerca de três vezes menor, sendo o material hegemônico em cabos aéreos de linhas de transmissão de alta tensão onde o peso mecânico é crítico);
   - Tungstênio: $\rho \approx 5,6 \times 10^{-8} \ \Omega \cdot \text{m}$ (altíssimo ponto de fusão, historicamente utilizado em filamentos de lâmpadas incandescentes);
   - Nicromo (liga de 80% Níquel e 20% Cromo): $\rho \approx 1,0 \times 10^{-6} \ \Omega \cdot \text{m}$ (resistividade cerca de 60 vezes maior que a do cobre, ideal para resistores de aquecimento em chuveiros elétricos, ferros de passar e fornos, pois dissipa calor intensamente sem fundir facilmente).

2. **Semicondutores Intrínsecos e Extrínsecos:** Apresentam valores intermediários de resistividade, compreendidos entre $10^{-5} \ \Omega \cdot \text{m}$ e $10^{4} \ \Omega \cdot \text{m}$ à temperatura ambiente. O silício puro ($\rho \approx 2,3 \times 10^{3} \ \Omega \cdot \text{m}$) e o germânio puro ($\rho \approx 0,46 \ \Omega \cdot \text{m}$) têm sua resistividade drasticamente alterada pela introdução controlada de impurezas atômicas (dopagem) ou pela excitação térmica e luminosa, permitindo a construção de transistores, diodos, circuitos integrados e painéis solares fotovoltaicos (Tipler e Mosca, 2009, p. 751).

3. **Materiais Isolantes (Dielétricos):** Apresentam resistividades colossais, variando tipicamente de $10^{10} \ \Omega \cdot \text{m}$ até $10^{16} \ \Omega \cdot \text{m}$ ou mais. Exemplos emblemáticos incluem o vidro comum ($\rho \approx 10^{10}$ a $10^{14} \ \Omega \cdot \text{m}$), a borracha natural ($\rho \approx 10^{13} \ \Omega \cdot \text{m}$) e o teflon ($\rho > 10^{16} \ \Omega \cdot \text{m}$). Nos isolantes, os elétrons estão fortemente aprisionados em ligações químicas covalentes ou iônicas locais, de modo que a densidade volumétrica de portadores livres é virtualmente nula, impossibilitando a circulação de corrente elétrica sob tensões operacionais usuais (Sears e Zemansky, 2016, p. 820).

---

### 4. A Variação da Resistividade e da Resistência com a Temperatura

A resistividade elétrica de um material não é uma constante imutável; ela varia sensivelmente com a temperatura do condutor. Para a imensa maioria dos metais puros e das ligas condutoras em intervalos moderados de temperatura (por exemplo, entre $0 \ ^{\circ}\text{C}$ e $100 \ ^{\circ}\text{C}$), a resistividade elétrica exibe uma dependência funcional linear com a variação de temperatura (Nussenzveig, 2014, p. 74):
$$\rho(T) = \rho_0 \cdot [1 + \alpha \cdot (T - T_0)]$$
ou, de forma simplificada:
$$\Delta \rho = \rho_0 \cdot \alpha \cdot \Delta T$$
onde:
- $\rho(T)$ é a resistividade do condutor na temperatura final $T$;
- $\rho_0$ é a resistividade de referência aferida na temperatura inicial de referência $T_0$ (frequentemente adotada como $20 \ ^{\circ}\text{C}$ ou $0 \ ^{\circ}\text{C}$);
- $\Delta T = T - T_0$ é a variação de temperatura sofrida pelo material (em $^{\circ}\text{C}$ ou em Kelvin $\text{K}$, visto que a variação de temperatura em graus Celsius é numericamente idêntica à variação em Kelvin);
- $\alpha$ é o **coeficiente térmico de resistividade** do material, medido na unidade $^{\circ}\text{C}^{-1}$ ou $\text{K}^{-1}$.

Como a resistência elétrica $R$ de um resistor de dimensões lineares aproximadamente estáveis relaciona-se diretamente com $\rho$ por meio da Segunda Lei de Ohm ($R = \rho \frac{L}{A}$), e dado que a dilatação térmica volumétrica dos sólidos metálicos comuns é ordens de grandeza inferior à taxa de variação da resistividade, podemos desprezar com excelente precisão as alterações geométricas em $L$ e $A$. Assim, a resistência elétrica macroscópica obedece à mesma lei de variação térmica linear:
$$R(T) = R_0 \cdot [1 + \alpha \cdot (T - T_0)]$$
ou:
$$\Delta R = R_0 \cdot \alpha \cdot \Delta T$$
onde $R_0$ é a resistência elétrica do condutor medida à temperatura inicial $T_0$.

#### O Mecanismo Físico nos Metais Condutores ($\alpha > 0$)
Na estrutura de uma rede cristalina metálica sólida, os átomos constituintes encontram-se ionizados e posicionados em sítios espaciais regulares fixos, oscilando continuamente em torno de suas posições médias de equilíbrio em virtude de sua energia de agitação térmica. 

À medida que a temperatura do condutor metálico é elevada, a energia cinética média dos núcleos e de seus elétrons orbitais internos aumenta proporcionalmente, fazendo com que a amplitude de oscilação dos íons da rede cristalina cresça de maneira acentuada. Essa maior oscilação térmica expande a seção de choque eficaz que a rede atômica impõe à passagem dos elétrons livres de condução. Como consequência direta, o tempo médio entre colisões sucessivas ($\tau$) diminui drasticamente, e os elétrons de condução experimentam colisões dissipativas muito mais frequentes com os íons em vibração acelerada.

Essa maior taxa de colisões microscópicas freia com maior intensidade o movimento de deriva dos portadores de carga, o que se traduz macroscopicamente em uma elevação da resistividade e da resistência elétrica do condutor (Halliday, Resnick e Walker, 2016, p. 141). Portanto, para metais puros (como cobre, prata, ferro e tungstênio), o coeficiente de temperatura é positivo ($\alpha > 0$), expressando que **o aquecimento de um metal eleva sua resistência elétrica**. 

Para a maioria dos metais comerciais, o valor de $\alpha$ gira em torno de $3,5 \times 10^{-3} \ ^{\circ}\text{C}^{-1}$ a $5,0 \times 10^{-3} \ ^{\circ}\text{C}^{-1}$ à temperatura de $20 \ ^{\circ}\text{C}$. No caso do tungstênio ($\alpha \approx 4,5 \times 10^{-3} \ ^{\circ}\text{C}^{-1}$), um filamento aquecido a cerca de $2000 \ ^{\circ}\text{C}$ no interior de uma lâmpada atinge uma resistência elétrica cerca de 10 a 12 vezes superior ao valor aferido quando a lâmpada está desligada e fria à temperatura ambiente.

---

### 5. Comportamentos Térmicos Especiais: Semicondutores e Supercondutividade

A relação linear positiva descrita acima não é uma regra universal da física para todas as classes de substâncias. Materiais semicondutores e supercondutores exibem comportamentos singulares que revolucionaram a eletrônica de estado sólido e a física contemporânea:

#### Semicondutores e o Coeficiente Térmico Negativo (NTC)
Diferentemente dos metais condutores puros, nos quais a concentração volumétrica de elétrons livres ($n$) é fixa, abundante e praticamente independente da temperatura ordinária, em materiais semicondutores intrínsecos (como o silício e o germânio) os elétrons de valência acham-se aprisionados em ligações covalentes estáveis a temperaturas muito baixas.

Quando a temperatura de um semicondutor é elevada, a energia térmica transferida para o cristal é suficiente para romper milhões de ligações químicas covalentes, promovendo elétrons da banda de valência para a banda de condução e criando simultaneamente lacunas (espaços vacantes com comportamento de carga positiva efetiva). Esse processo gera um crescimento explosivo e exponencial na densidade volumétrica de portadores de carga livres disponíveis para condução.

Embora o aumento da temperatura também aumente a agitação da rede cristalina e a frequência de colisões, o efeito esmagador do surgimento massivo de novos portadores de carga prepondera amplamente. Como resultado prático, a resistividade elétrica dos semicondutores cai de forma expressiva e exponencial à medida que a temperatura se eleva. Nesses materiais, o coeficiente de temperatura de resistividade é negativo ($\alpha < 0$), sendo essa propriedade aproveitada industrialmente na fabricação de **termistores do tipo NTC** (*Negative Temperature Coefficient*), amplamente empregados como sensores eletrônicos de temperatura em automóveis, computadores e equipamentos hospitalares (Sears e Zemansky, 2016, p. 822).

#### O Fenômeno da Supercondutividade
Em 1911, ao liquefazer o gás hélio e alcançar temperaturas extremamente próximas do zero absoluto, o físico holandês Heike Kamerlingh Onnes realizou um dos experimentos mais notáveis da física moderna: ao medir a resistência elétrica de uma amostra de mercúrio purificado imersa em hélio líquido, observou que, exatamente à temperatura de $4,2\text{ K}$ ($-268,95 \ ^{\circ}\text{C}$), a resistência elétrica da amostra não apenas decresceu linearmente, mas sofreu uma descontinuidade abrupta, caindo instantaneamente para **rigorosamente zero** (Tipler e Mosca, 2009, p. 752).

Esse estado físico singular da matéria é denominado **supercondutividade**, e a temperatura precisa na qual a transição de fase ocorre é chamada de **temperatura crítica** ($T_c$). Abaixo dessa temperatura ($T < T_c$), o material comporta-se como um supercondutor perfeito:
$$\rho = 0 \implies R = 0$$

As consequências físicas e operacionais da supercondutividade são extraordinárias:
1. **Ausência Absoluta de Perdas por Efeito Joule:** Como a dissipação de potência elétrica sob forma de calor em um elemento condutor é dada por $P = R \cdot I^2$, se $R = 0$, então $P = 0$. Uma corrente elétrica estabelecida em um anel fechado supercondutor circula perpetuamente por anos sem qualquer diminuição de sua intensidade e sem requerer fonte de alimentação externa contínua;
2. **O Efeito Meissner-Ochsenfeld:** Além de apresentar resistência elétrica nula, os supercondutores operam como diamagnetos perfeitos, expulsando rigorosamente qualquer campo magnético de seu interior quando resfriados abaixo de $T_c$, o que permite a levitação magnética estável de ímãs pesados sobre o material supercondutor;
3. **Supercondutores de Alta Temperatura Crítica (HTS):** Por muitas décadas, a supercondutividade esteve restrita a metais e ligas com $T_c$ inferior a $23\text{ K}$, exigindo hélio líquido dispendioso. Na década de 1980, foram desenvolvidas cerâmicas complexas de óxidos de cobre (como o YBCO, óxido de ítrio, bário e cobre) com temperaturas críticas superiores a $90\text{ K}$, possibilitando a supercondutividade com resfriamento por nitrogênio líquido a $77\text{ K}$ ($-196 \ ^{\circ}\text{C}$), um insumo industrial amplamente abundante e financeiramente acessível (Brasil, 2018, p. 556).

---

## Exemplos (Na Prática)

### Exemplo 1: Dimensionamento de Instalação Elétrica Residencial e Queda de Tensão
Um eletricista precisa instalar a fiação condutora de cobre para alimentar um chuveiro elétrico de alta potência localizado a $25\text{ metros}$ de distância do quadro geral de distribuição de uma residência. A instalação é alimentada por uma tensão alternada eficaz de $220\text{ volts}$ e consome uma corrente elétrica de regime de $30\text{ ampères}$. O eletricista está em dúvida entre utilizar fios de cobre com seção transversal $A_1 = 2,5\text{ mm}^2$ ou fios de bitola mais espessa com $A_2 = 6,0\text{ mm}^2$. Considere que o circuito completo é composto por dois condutores (fase e neutro ou duas fases), totalizando um comprimento longitudinal de fio de $L_{\text{total}} = 2 \times 25\text{ m} = 50\text{ metros}$. A resistividade elétrica do cobre adotada é $\rho = 1,7 \times 10^{-8} \ \Omega \cdot \text{m}$.

**Resolução Passo a Passo:**

*Etapa 1: Conversão das unidades de área para o Sistema Internacional.*
Como $1\text{ mm} = 10^{-3}\text{ m}$, temos $1\text{ mm}^2 = (10^{-3}\text{ m})^2 = 10^{-6}\text{ m}^2$:
$$A_1 = 2,5\text{ mm}^2 = 2,5 \times 10^{-6}\text{ m}^2$$
$$A_2 = 6,0\text{ mm}^2 = 6,0 \times 10^{-6}\text{ m}^2$$

*Etapa 2: Cálculo da resistência elétrica da fiação completa para cada opção via Segunda Lei de Ohm.*
Para a bitola de $2,5\text{ mm}^2$:
$$R_1 = \rho \cdot \frac{L_{\text{total}}}{A_1} = 1,7 \times 10^{-8} \ \Omega \cdot \text{m} \cdot \frac{50\text{ m}}{2,5 \times 10^{-6}\text{ m}^2} = \frac{85 \times 10^{-8}}{2,5 \times 10^{-6}} = 0,34 \ \Omega$$

Para a bitola de $6,0\text{ mm}^2$:
$$R_2 = \rho \cdot \frac{L_{\text{total}}}{A_2} = 1,7 \times 10^{-8} \ \Omega \cdot \text{m} \cdot \frac{50\text{ m}}{6,0 \times 10^{-6}\text{ m}^2} = \frac{85 \times 10^{-8}}{6,0 \times 10^{-6}} \approx 0,1417 \ \Omega$$

*Etapa 3: Análise da queda de potencial elétrico ($\Delta U$) e da potência dissipada em calor ($P_{\text{perda}}$).*
A queda de tensão na fiação quando percorrida pela corrente de $I = 30\text{ A}$ é dada por $U_{\text{queda}} = R \cdot I$:
- Para o fio de $2,5\text{ mm}^2$:
  $$U_{\text{queda},1} = 0,34 \ \Omega \cdot 30\text{ A} = 10,2\text{ V}$$
  Isso representa uma perda de tensão de $\frac{10,2}{220} \approx 4,64\%$ da tensão da rede.
  A potência dissipada na parede sob forma de calor nos fios é:
  $$P_{\text{perda},1} = R_1 \cdot I^2 = 0,34 \ \Omega \cdot (30\text{ A})^2 = 0,34 \cdot 900 = 306\text{ watts}$$
  Uma dissipação contínua de mais de 300 watts na tubulação plástica residencial acarreta severo risco de superaquecimento e incêndio.

- Para o fio de $6,0\text{ mm}^2$:
  $$U_{\text{queda},2} = 0,1417 \ \Omega \cdot 30\text{ A} \approx 4,25\text{ V}$$
  Isso representa uma perda de apenas $\frac{4,25}{220} \approx 1,93\%$ da tensão da rede.
  A potência dissipada por Efeito Joule na fiação é:
  $$P_{\text{perda},2} = R_2 \cdot I^2 = 0,1417 \ \Omega \cdot (30\text{ A})^2 = 0,1417 \cdot 900 \approx 127,5\text{ watts}$$

*Conclusão Técnica:*
O fio de $6,0\text{ mm}^2$ cumpre plenamente o limite máximo de queda de tensão de 4% estipulado pela norma ABNT NBR 5410 para instalações de baixa tensão, reduzindo o desperdício de energia em mais de 58% em relação ao fio mais fino e evitando o colapso térmico dos conduítes.

---

### Exemplo 2: Deformação Mecânica por Estiramento e Conservação de Volume
Um fio condutor cilíndrico de cobre homogêneo possui comprimento inicial $L_0$, área de seção reta transversal inicial $A_0$ e resistência elétrica original $R_0$. O fio é submetido a um processo industrial de trefilação mecânica no qual é esticado plasticamente ao longo de seu eixo longitudinal, de modo que seu novo comprimento atinge o dobro do valor original ($L = 2 \cdot L_0$). Sabendo que o volume total de cobre do fio permanece estritamente constante durante a deformação plástica e que o processo transcorre a temperatura constante, determine analiticamente a nova resistência elétrica final $R$ em função da resistência inicial $R_0$.

**Resolução Passo a Passo:**

*Etapa 1: Aplicação da lei de conservação de volume.*
O volume de um cilindro homogêneo é dado pelo produto de sua área de seção reta pelo seu comprimento. Se o volume antes da deformação é $V_0$ e o volume após o estiramento é $V$, a conservação de matéria impõe:
$$V = V_0 \implies A \cdot L = A_0 \cdot L_0$$

*Etapa 2: Determinação da nova área transversal $A$.*
Como o comprimento final foi duplicado ($L = 2 \cdot L_0$), substituímos essa informação na igualdade de volumes:
$$A \cdot (2 \cdot L_0) = A_0 \cdot L_0 \implies A \cdot 2 = A_0 \implies A = \frac{A_0}{2}$$
Portanto, para conservar o volume, o estiramento que duplica o comprimento do fio afina a sua seção transversal pela metade.

*Etapa 3: Cálculo da nova resistência elétrica via Segunda Lei de Ohm.*
A resistência inicial era:
$$R_0 = \rho \cdot \frac{L_0}{A_0}$$

A resistência elétrica final após a trefilação será:
$$R = \rho \cdot \frac{L}{A} = \rho \cdot \frac{2 \cdot L_0}{\frac{A_0}{2}} = \rho \cdot \left(2 \cdot L_0 \cdot \frac{2}{A_0}\right) = 4 \cdot \left(\rho \cdot \frac{L_0}{A_0}\right) = 4 \cdot R_0$$

*Conclusão e Generalização Analítica:*
A nova resistência do fio será quatro vezes maior que a resistência original ($R = 4 \cdot R_0$). 
Generalizando o raciocínio: se um fio cilíndrico de volume fixo for esticado de modo que seu comprimento seja multiplicado por um fator $n$ ($L = n \cdot L_0$), sua área diminuirá pelo mesmo fator ($A = \frac{A_0}{n}$), e sua resistência final aumentará pelo quadrado do fator de estiramento:
$$R = n^2 \cdot R_0$$
Esse princípio físico da variação quadrática da resistência com a deformação geométrica longitudinal constitui o fundamento de funcionamento dos *strain gauges* (extensômetros elétricos), sensores industriais de precisão utilizados para monitorar deformações mecânicas em pontes, asas de aeronaves e edifícios (Halliday, Resnick e Walker, 2016, p. 144).

---

### Exemplo 3: Determinação da Temperatura Operacional de um Filamento de Tungstênio
O filamento de tungstênio de uma lâmpada incandescente possui uma resistência elétrica a frio de $R_0 = 24 \ \Omega$ quando medido à temperatura ambiente de $T_0 = 20 \ ^{\circ}\text{C}$. Ao ser ligada a uma rede elétrica de $120\text{ volts}$, a lâmpada atinge seu brilho máximo e estabiliza em regime operacional com uma corrente elétrica medida de $0,50\text{ ampère}$. Sabendo que o coeficiente térmico linear de resistividade do tungstênio nessa faixa é $\alpha = 4,5 \times 10^{-3} \ ^{\circ}\text{C}^{-1}$, calcule a temperatura de operação atingida pelo filamento no interior do bulbo de vidro.

**Resolução Passo a Passo:**

*Etapa 1: Determinação da resistência operacional a quente ($R$) pela Primeira Lei de Ohm.*
Em funcionamento contínuo, a tensão aplicada e a corrente medida são $U = 120\text{ V}$ e $I = 0,50\text{ A}$. A resistência no regime quente é:
$$R = \frac{U}{I} = \frac{120\text{ V}}{0,50\text{ A}} = 240 \ \Omega$$

*Etapa 2: Aplicação da equação de variação térmica da resistência.*
A resistência a uma temperatura $T$ qualquer relaciona-se com a resistência a frio $R_0$ pela expressão:
$$R = R_0 \cdot [1 + \alpha \cdot (T - T_0)]$$

Substituindo os valores numéricos conhecidos:
$$240 = 24 \cdot [1 + 4,5 \times 10^{-3} \cdot (T - 20)]$$

*Etapa 3: Resolução algébrica para isolar a temperatura $T$.*
Dividindo ambos os membros por 24:
$$\frac{240}{24} = 1 + 4,5 \times 10^{-3} \cdot (T - 20)$$
$$10 = 1 + 4,5 \times 10^{-3} \cdot (T - 20)$$
$$10 - 1 = 4,5 \times 10^{-3} \cdot (T - 20)$$
$$9 = 4,5 \times 10^{-3} \cdot (T - 20)$$

Isolando a variação de temperatura $\Delta T = T - 20$:
$$\Delta T = T - 20 = \frac{9}{4,5 \times 10^{-3}} = \frac{9}{0,0045} = 2000 \ ^{\circ}\text{C}$$

Calculando a temperatura final $T$:
$$T = 20 + 2000 = 2020 \ ^{\circ}\text{C}$$

*Conclusão:*
O filamento incandescente atinge a elevada temperatura de $2020 \ ^{\circ}\text{C}$ durante a emissão de luz, o que justifica plenamente o uso do tungstênio (cujo ponto de fusão é de aproximadamente $3422 \ ^{\circ}\text{C}$) e demonstra de forma evidente que a resistência elétrica de condutores metálicos se eleva substancialmente com a temperatura (aqui multiplicando-se por dez).

---

## Erros Comuns

| Padrão de Erro | Explicação | Raciocínio Corretivo |
|---|---|---|
| Confundir Resistência Elétrica ($R$) com Resistividade Elétrica ($\rho$). | A resistência elétrica $R$ é uma grandeza extrínseca e circuital, que varia conforme o formato geométrico e as dimensões do corpo (comprimento e área). A resistividade $\rho$ é uma propriedade intrínseca da substância da qual o corpo é feito, dependendo unicamente da estrutura atômica do material e da temperatura. | Lembre-se da analogia com a massa e a densidade: a massa de um bloco de chumbo depende do seu tamanho, mas a densidade do chumbo é sempre a mesma. Da mesma forma, dois fios de cobre de comprimentos diferentes têm resistências distintas, mas rigorosamente a mesma resistividade. |
| Supor que duplicar o diâmetro de um fio apenas dobra a sua área e reduz a resistência à metade. | A área da seção reta circular de um condutor varia com o quadrado do raio ou do diâmetro ($A = \frac{\pi D^2}{4}$). Duplicar o diâmetro multiplica a área da seção transversal por quatro ($2^2 = 4$). | Aplique a relação funcional quadrática: como a resistência é inversamente proporcional à área transversal, duplicar o diâmetro reduz a resistência a um quarto do valor original ($R' = \frac{R}{4}$). |
| Esquecer da conservação de volume em problemas de estiramento ou trefilação de fios condutores. | Ao esticar um fio metálico maleável para aumentar seu comprimento, o volume total do metal permanece inalterado. O aumento do comprimento acarreta necessariamente um afinamento simultâneo na área da sua seção reta transversal. | Sempre aplique a equação de volume constante ($V = A \cdot L = \text{constante}$). Se o comprimento for multiplicado por $n$, a área é dividida por $n$, e a resistência elétrica final cresce com o quadrado do fator de estiramento ($R' = n^2 \cdot R$). |
| Acreditar que a resistividade de todos os materiais sempre aumenta com o aumento da temperatura. | Essa regra linear positiva ($\alpha > 0$) aplica-se primordialmente aos metais condutores puros. Em materiais semicondutores (como silício e germânio) e em termistores NTC, o aquecimento promove massivamente elétrons para a banda de condução, reduzindo drasticamente a resistividade ($\alpha < 0$). | Reconheça a natureza atômica do material em estudo: nos metais, o calor aumenta as colisões com a rede cristalina; nos semicondutores, o calor quebra ligações e gera milhões de novos portadores livres, fazendo a resistência despencar. |
| Tratar supercondutores como meros condutores comuns dotados de uma resistência extremamente baixa. | Em condutores comuns de alta condutividade (como prata ou cobre super-resfriados), a resistência é muito pequena, mas sempre finita e não nula. Em supercondutores abaixo da temperatura crítica $T_c$, a resistência elétrica é rigorosamente e matematicamente zero. | Em um supercondutor ($R = 0$), a dissipação de potência térmica por Efeito Joule é absolutamente nula ($P = R \cdot I^2 = 0$), permitindo que correntes elétricas circulem indefinidamente sem enfraquecer e sem requerer baterias contínuas. |
| Errar a conversão da unidade de área de milímetros quadrados para metros quadrados na fórmula da Segunda Lei de Ohm. | Como $1\text{ metro} = 1000\text{ milímetros} = 10^3\text{ mm}$, muitos estudantes utilizam incorretamente o fator $10^{-3}$ para a conversão de área. No entanto, a relação é bidimensional. | Lembre-se de elevar o fator linear ao quadrado: $1\text{ mm}^2 = (10^{-3}\text{ m})^2 = 10^{-6}\text{ m}^2$. Portanto, para converter uma área de $\text{mm}^2$ para $\text{m}^2$ no SI, deve-se sempre multiplicar por $10^{-6}$. |

*(Nota de Integração: Usado pelo Mob.me para corrigir proativamente e pelo SPA para gerar alternativas incorretas nos quizzes futuros)*

---

## Conexões Interdisciplinares

### Engenharia Elétrica, Eficiência Energética e Normatização Predial (ABNT NBR 5410)
A Segunda Lei de Ohm rege diretamente todas as diretrizes de projeto e segurança das instalações elétricas industriais e prediais no Brasil, normatizadas pela ABNT NBR 5410. Ao projetar circuitos residenciais, a escolha da "bitola" (área nominal da seção transversal dos fios de cobre) é governada pela equação de Pouillet. Se um engenheiro ou técnico selecionar condutores com área insuficiente para economizar no custo inicial dos cabos, a resistência longitudinal do circuito será expressivamente mais alta do que o permitido pelas normas técnicas.

Consequentemente, sob as elevadas correntes exigidas por aparelhos térmicos (como chuveiros elétricos, fornos elétricos e aparelhos de ar-condicionado), haverá intensa dissipação de energia térmica nas tubulações das paredes pelo Efeito Joule ($P = R \cdot I^2$), além de expressiva queda de potencial elétrico antes que a corrente atinja a carga final. Esse aquecimento contínuo degrada o isolamento polimérico de PVC dos fios, endurecendo-o e provocando trincas que culminam em curtos-circuitos catastróficos e incêndios prediais. O dimensionamento correto da bitola assegura que a fiação funcione fria, com perdas de tensão inferiores a 4% e máxima eficiência energética (Brasil, 2018, p. 554).

### Transmissão de Energia Elétrica em Alta Tensão e Engenharia de Materiais
Na transmissão em larga escala de eletricidade gerada em usinas hidrelétricas e eólicas até os grandes centros consumidores urbanos, os cabos elétricos percorrem milhares de quilômetros ao longo do território brasileiro. Aplicando a Segunda Lei de Ohm, fica evidente que um comprimento $L$ de milhares de quilômetros gera uma resistência elétrica total apreciável, mesmo com materiais de altíssima condutividade.

Para contornar esse desafio sem inviabilizar o custo e o peso estrutural das torres de transmissão, a engenharia de materiais emprega cabos aéreos de alumínio com alma de aço galvanizado (cabos CAA). O alumínio possui densidade cerca de um terço da densidade do cobre, o que permite produzir cabos com diâmetros transversais muito maiores sem sobrecarregar mecanicamente a tração das torres de alta tensão. Além disso, as concessionárias elevam a tensão das linhas para patamares extraordinários (como $230\text{ kV}$, $500\text{ kV}$ ou $750\text{ kV}$), o que minimiza a corrente elétrica $I$ necessária para transportar a mesma potência ($P = U \cdot I$), reduzindo drasticamente as perdas ôhmicas por Efeito Joule ao longo das linhas (Nussenzveig, 2014, p. 76).

### Microeletrônica, Nanotecnologia e Indústria dos Semicondutores
Na escala nanométrica dos circuitos integrados modernos que compõem processadores de smartphones e computadores quânticos, os princípios da resistividade e da variação com a temperatura adquirem contornos ultraprecisos. No interior de um microchip contendo mais de dez bilhões de transistores em poucos milímetros quadrados, a resistividade dos canais condutores de silício dopado é manipulada átomo por átomo por meio da introdução calculada de impurezas de fósforo ou boro (dopagem semicondutora).

Entretanto, as minúsculas trilhas de interconexão metálica entre os transistores (feitas de cobre ou tungstênio com espessuras de poucos nanômetros) sofrem severamente com o aumento da resistência causado pelo espalhamento de elétrons nas fronteiras das trilhas e com a elevação de temperatura do processador. O calor acumulado aumenta a resistividade das trilhas metálicas, elevando a resistência e desacelerando o tempo de propagação dos pulsos digitais de clock. Esse fenômeno é o principal obstáculo físico que limita o aumento de frequência dos processadores contemporâneos, exigindo avançados sistemas de refrigeração por dissipadores de calor de cobre e refrigeração líquida (*water coolers*).

---

## Resumo para Revisão

- **Diferenciação Fundamental:** A resistência elétrica $R$ é uma grandeza extrínseca circuital do condutor ($U = R \cdot I$), dependente da forma e do tamanho; a resistividade elétrica $\rho$ é uma propriedade intrínseca do material e de sua temperatura ($\rho = \frac{R \cdot A}{L}$).
- **Segunda Lei de Ohm (Lei de Pouillet):** $R = \rho \cdot \frac{L}{A}$. A resistência é diretamente proporcional ao comprimento $L$ e inversamente proporcional à área transversal $A$.
- **Dependência com o Diâmetro:** Para seções circulares ($A = \frac{\pi D^2}{4}$), temos $R = \frac{4 \rho L}{\pi D^2} \propto \frac{1}{D^2}$. Duplicar o diâmetro reduz a resistência a um quarto do valor inicial.
- **Unidades no SI e Conversão:** A unidade oficial de resistividade no SI é o $\Omega \cdot \text{m}$ (ohm-metro). A unidade mista comum na engenharia é $\frac{\Omega \cdot \text{mm}^2}{\text{m}}$, valendo $1 \ \frac{\Omega \cdot \text{mm}^2}{\text{m}} = 10^{-6} \ \Omega \cdot \text{m}$. Na conversão de área, lembre-se de que $1\text{ mm}^2 = 10^{-6}\text{ m}^2$.
- **Condutividade Elétrica ($\sigma$):** É o inverso da resistividade: $\sigma = \frac{1}{\rho}$, medida em $\text{S/m}$ (siemens por metro) ou $\Omega^{-1} \cdot \text{m}^{-1}$.
- **Variação Térmica nos Metais:** Para intervalos normais, a resistividade e a resistência variam linearmente com a temperatura: $\rho(T) = \rho_0 [1 + \alpha \Delta T]$ e $R(T) = R_0 [1 + \alpha \Delta T]$. Nos metais puros, $\alpha > 0$ (o aquecimento aumenta a amplitude de vibração dos íons na rede cristalina, intensificando as colisões com os elétrons e elevando a resistência).
- **Comportamento em Semicondutores (NTC):** Em semicondutores, o coeficiente térmico é negativo ($\alpha < 0$). O aquecimento rompe ligações covalentes e promove elétrons para a condução, fazendo a resistividade diminuir substancialmente.
- **Supercondutividade:** Abaixo de uma temperatura crítica $T_c$, a resistividade de determinados materiais cai abruptamente para zero ($\rho = 0$, $R = 0$). Não há dissipação térmica por Efeito Joule ($P = 0$), permitindo correntes persistentes perpétuas e levitação magnética (Efeito Meissner).
- - [Aprofundamento no próximo capítulo: Associação de Resistores em Série e Paralelo](fis3-c06-obj3-associacao-resistores.md)

*(Nota de Integração: Usado para respostas curtas e futuras sessões de revisão no app)*

---

## Referências

- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular**: Educação é a Base. Brasília: MEC/SEB, 2018.
- HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. **Fundamentos de Física**: Eletromagnetismo. 10. ed. Rio de Janeiro: LTC, 2016. v. 3.
- NUSSENZVEIG, Herch Moysés. **Curso de Física Básica**: Eletromagnetismo. 2. ed. São Paulo: Blucher, 2014. v. 3.
- SEARS, Francis Weston; ZEMANSKY, Mark Waldo; YOUNG, Hugh D.; FREEDMAN, Roger A. **Física III**: Eletromagnetismo. 14. ed. São Paulo: Pearson Education do Brasil, 2016.
- TIPLER, Paul A.; MOSCA, Gene. **Física para Cientistas e Engenheiros**: Eletricidade e Magnetismo, Óptica. 6. ed. Rio de Janeiro: LTC, 2009. v. 2.

---

> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`fis3-c06-obj2-segunda-lei-ohm-exercicios.md`) utilizando a skill **Exercise Creator**.

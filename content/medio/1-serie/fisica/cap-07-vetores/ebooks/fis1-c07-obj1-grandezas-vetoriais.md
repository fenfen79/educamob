---
série: "1ª Série"
disciplina: "Física"
unidade_temática: "Mecânica"
objeto_de_conhecimento: "Grandezas Vetoriais e Operações Básicas com Vetores"
habilidades: "EM13CNT101"
pré-requisitos: "N/A"
nível_dificuldade: "Básico"
tempo_estimado_de_leitura: "45 minutos"
status_de_revisao: "Homologado"
palavras_chave: ["Grandezas Vetoriais", "Módulo", "Direção", "Sentido", "Adição Vetorial", "Regra do Paralelogramo", "Lei dos Cossenos", "Subtração Vetorial"]
fonte_bibliografica: "Halliday, Resnick e Walker (2016); Ramalho, Ferraro e Toledo (2014); Tipler e Mosca (2009); Sears e Zemansky (2016); Brasil. Ministério da Educação (2018)."
---

# Grandezas Vetoriais e Operações Básicas com Vetores

## Conceitos

### 1. Fundamentação Epistemológica e Contexto Curricular

A descrição formal dos fenômenos da natureza exige a construção de modelos matemáticos capazes de traduzir grandezas físicas com precisão, consistência lógica e poder preditivo. No âmbito da formação científica do Ensino Médio, a Base Nacional Comum Curricular enfatiza a importância de analisar e representar fenômenos naturais e processos tecnológicos por meio de relações quantitativas e modelos conceituais estruturados (Brasil, 2018, p. 548). No cerne da mecânica clássica, o primeiro grande desafio conceitual consiste em estabelecer uma distinção rigorosa entre grandezas puramente numéricas e grandezas cuja caracterização depende intrinsecamente de uma orientação geométrica no espaço.

Historicamente, o desenvolvimento do formalismo vetorial decorreu da necessidade de libertar a física dos métodos geométricos sintéticos excessivamente trabalhosos herdados da Antiguidade Clássica. Embora matemáticos como René Descartes tenham introduzido a geometria analítica no século XVII e William Rowan Hamilton tenha proposto os quaternions no século XIX, foi somente no final do século XIX, graças aos trabalhos independentes do físico norte-americano Josiah Willard Gibbs e do engenheiro britânico Oliver Heaviside, que a moderna álgebra vetorial foi consolidada. Gibbs e Heaviside depuraram o formalismo tridimensional, fornecendo à ciência a notação operacional de vetores que hoje alicerça a mecânica newtoniana, a hidrodinâmica e o eletromagnetismo. Essa contextualização histórica, que corresponde a uma fração modesta de nossa análise, elucida que os vetores não são artifícios abstratos desvinculados da realidade, mas instrumentos indispensáveis para a compreensão do espaço físico.

### 2. A Dicotomia Fundamental: Grandezas Escalares versus Grandezas Vetoriais

Na física, uma grandeza é qualquer atributo de um corpo, substância ou fenômeno passível de mensuração direta ou indireta. Para categorizar tais grandezas, a teoria clássica divide os entes mensuráveis em duas classes fundamentais: escalares e vetoriais.

As **grandezas escalares** são aquelas que ficam completa e univocamente determinadas quando se especifica apenas um valor numérico (positivo, nulo ou negativo) acompanhado de sua correspondente unidade de medida (Ramalho et al., 2014, p. 75). Em tais entidades, nenhuma informação adicional sobre orientação espacial é necessária ou física mente pertinente. Exemplos notáveis de grandezas escalares incluem:
- **Tempo ($t$):** A especificação de um intervalo temporal de $12\text{ s}$ define perfeitamente o fenômeno em mecânica clássica. Não possui significado físico indagar a direção ou o sentido do escoamento temporal.
- **Massa ($m$):** A inércia translacional de um corpo caracterizada por $5\text{ kg}$ é uma propriedade intrínseca da matéria, independente de qualquer referencial direcional.
- **Temperatura ($T$):** O estado de agitação térmica molecular de um gás medido em $300\text{ K}$ é uma propriedade macroscópica puramente escalar.
- **Comprimento de Trajetória ou Distância Percorrida ($d$):** O valor métrico escalar associado à soma dos elementos de percurso ao longo de uma trajetória curvilínea.
- **Energia, Trabalho e Potência:** Entidades que quantificam a capacidade de realização de transformações no sistema, expressas em joules ou watts, sem vínculo com uma linha de ação espacial única.

As **grandezas vetoriais**, em contrapartida, exigem uma estrutura descritiva mais complexa e refinada. O mero fornecimento de uma quantidade numérica acompanhada de unidade revela-se insuficiente e incompleto para prever os efeitos dinâmicos do fenômeno (Halliday; Resnick; Walker, 2016, p. 42). Uma grandeza vetorial requer obrigatoriamente a especificação simultânea de três parâmetros fundamentais:
1. **Módulo (também denominado Magnitude ou Intensidade):** Trata-se do valor numérico da grandeza associado à sua unidade de medida. Por definição matemática e geométrica, o módulo é sempre um número real não negativo.
2. **Direção:** É a reta suporte sobre a qual a grandeza atua no espaço tridimensional. A direção expressa o alinhamento geométrico no qual o fenômeno ocorre, tal como a reta horizontal, a reta vertical, o eixo Norte-Sul, ou uma reta que forma um ângulo bem determinado em relação a um eixo coordenado de referência.
3. **Sentido:** É a orientação específica ao longo da reta suporte estabelecida. Toda reta suporte admite exatamente dois sentidos possíveis de percurso. Enquanto a direção horizontal define a linha de ação, o sentido estipula se o vetor aponta para a direita ou para a esquerda. De forma análoga, para a direção vertical, os sentidos possíveis são para cima ou para baixo.

Constituem exemplos fundamentais de grandezas vetoriais na mecânica:
- **Deslocamento ($\vec{d}$ ou $\Delta\vec{r}$):** A variação da posição de uma partícula entre dois instantes no espaço. Indicar que um móvel se deslocou $10\text{ m}$ não determina sua localização final; é imprescindível informar que o deslocamento ocorreu ao longo da direção horizontal, no sentido para o Leste.
- **Velocidade Vetorial ($\vec{v}$):** Enquanto a rapidez escalar informa a taxa de variação da distância por unidade de tempo (por exemplo, $20\text{ m/s}$), a velocidade vetorial especifica para onde o móvel se propaga no espaço naquele exato instante.
- **Aceleração ($\vec{a}$):** A taxa temporal de variação do vetor velocidade. A aceleração pode atuar paralelamente à velocidade (alterando o módulo da velocidade) ou perpendicularmente a ela (alterando a direção do movimento, como ocorre na aceleração centrípeta).
- **Força ($\vec{F}$):** A ação mecânica exercida sobre um corpo capaz de alterar seu estado de repouso ou de movimento retilíneo uniforme, ou de produzir deformações. O efeito de uma força de $50\text{ N}$ depende criticamente de seu ponto de aplicação, de sua linha de ação e de seu sentido.

### 3. Representação Geométrica e Notação Algébrica

No plano e no espaço euclidiano, uma grandeza vetorial é representada visualmente por um segmento de reta orientado, comumente denominado vetor ou seta. 

A anatomia dessa representação comporta elementos essenciais:
- A **origem** (ou cauda) do segmento indica o ponto de partida ou o ponto de aplicação do vetor.
- A **extremidade** (ou ponta dotada de flecha) assinala para onde o vetor aponta.
- O **comprimento métrico** do segmento no desenho é estritamente proporcional ao módulo da grandeza física representada, de acordo com uma escala arbitrária previamente fixada (por exemplo, $1\text{ cm}$ representando $10\text{ N}$).
- A **reta suporte** que contém o segmento determina a direção do vetor.
- A ponta da flecha na extremidade estabelece o sentido ao longo da referida reta suporte.

Do ponto de vista notacional, um vetor é formalmente simbolizado por uma letra encimada por uma pequena seta, tal como $\vec{v}$, $\vec{F}$, $\vec{a}$ ou $\vec{A}$. O módulo de um vetor $\vec{A}$ é representado formalmente pelo uso de barras verticais de valor absoluto: $|\vec{A}|$. De modo simplificado, na ausência de ambiguidades operacionais, a literatura acadêmica permite escrever apenas a letra correspondente em formato padrão sem a seta superior ($A$), de sorte que $A = |\vec{A}|$ (Sears et al., 2016, p. 52).

### 4. Propriedades Estruturais: Igualdade, Vetor Nulo e Vetor Oposto

Para operar com consistência na álgebra vetorial, é fundamental definir os critérios de equivalência e os elementos especiais do espaço vetorial:

#### A. Igualdade de Vetores
Dois vetores $\vec{A}$ e $\vec{B}$ são considerados estritamente iguais ($\vec{A} = \vec{B}$) se, e somente se, satisfizerem simultaneamente a três condições axiomáticas:
1. Possuírem o mesmo módulo: $|\vec{A}| = |\vec{B}|$;
2. Compartilharem a mesma direção (retas suportes coincidentes ou paralelas);
3. Apontarem para o mesmo sentido.

Essa definição estabelece o conceito de **vetor livre** na mecânica translacional. A posição do ponto de aplicação não altera a identidade do vetor enquanto ente matemático. Consequentemente, um vetor pode ser transladado paralelamente a si mesmo para qualquer posição do espaço sem sofrer qualquer modificação em suas propriedades físicas intrínsecas. Essa propriedade de invariância translacional viabiliza as regras geométricas de adição e composição vetorial.

#### B. Vetor Nulo
O **vetor nulo**, denotado matematicamente por $\vec{0}$, é o vetor cujo módulo é rigorosamente igual a zero ($|\vec{0}| = 0$). Como seu comprimento geométrico é nulo, o vetor nulo coincide com um ponto geométrico singular. Por essa razão, o vetor nulo não possui direção nem sentido fisicamente definidos, atuando como o elemento neutro da operação de adição vetorial para qualquer vetor genérico $\vec{A}$:
$$\vec{A} + \vec{0} = \vec{A}$$

#### C. Vetor Oposto
Dado um vetor arbitrário $\vec{A}$, define-se como seu **vetor oposto** o vetor indicado por $-\vec{A}$. As propriedades do vetor oposto em relação ao vetor original são rigorosas (Tipler; Mosca, 2009, p. 62):
- Apresenta o mesmo módulo que o vetor original: $|-\vec{A}| = |\vec{A}|$;
- Possui a mesma direção (mesma reta suporte ou reta estritamente paralela);
- Possui **sentido oposto** (invertido em $180^\circ$).

A soma de qualquer vetor com o seu respectivo vetor oposto resulta necessariamente no vetor nulo:
$$\vec{A} + (-\vec{A}) = \vec{0}$$

### 5. Multiplicação de um Vetor por um Escalar Real

A operação de multiplicação de um vetor $\vec{A}$ por um número real puro $k \in \mathbb{R}$ gera como resultado um novo vetor $\vec{B} = k\vec{A}$. O comportamento anatômico do novo vetor $\vec{B}$ decorre diretamente do valor e do sinal algébrico do escalar $k$:

1. **Módulo de $\vec{B}$:** É igual ao produto do valor absoluto do escalar $k$ pelo módulo do vetor original:
$$|\vec{B}| = |k| \cdot |\vec{A}|$$
Se $|k| > 1$, o vetor resultante sofre uma dilatação (ampliação de magnitude). Se $0 < |k| < 1$, o vetor resultante experimenta uma contração (redução de magnitude). Se $k = 0$, a operação anula a grandeza, resultando em $\vec{B} = \vec{0}$.
2. **Direção de $\vec{B}$:** Permanece rigorosamente inalterada. A reta suporte do vetor resultante $\vec{B}$ é paralela à reta suporte do vetor primitivo $\vec{A}$. Um escalar real carece de propriedades rotacionais.
3. **Sentido de $\vec{B}$:** É governado de modo exclusivo pelo sinal algébrico do número real $k$:
- Se $k > 0$ (escalar positivo), $\vec{B}$ preserva exatamente o mesmo sentido de $\vec{A}$.
- Se $k < 0$ (escalar negativo), $\vec{B}$ assume sentido oposto ao de $\vec{A}$, sofrendo uma inversão de $180^\circ$.

Essa operação manifesta sua relevância central em leis físicas estruturantes da mecânica. O exemplo mais emblemático reside na Segunda Lei de Newton para um ponto material de massa constante (Ramalho et al., 2014, p. 78):
$$\vec{F}_{\text{res}} = m\vec{a}$$
Como a massa inercial $m$ é uma grandeza física escalar estritamente positiva no domínio da física clássica ($m > 0$), deduz-se que o vetor força resultante $\vec{F}_{\text{res}}$ possui obrigatoriamente a mesma direção e o mesmo sentido do vetor aceleração $\vec{a}$ adquirido pelo corpo. O escalar $m$ atua apenas como fator de calibração dimensional e quantitativa entre a aceleração e a força.

### 6. Adição Vetorial Geométrica

A superposição de grandezas vetoriais não pode ser resolvida pela simples adição aritmética comum dos módulos, a menos que os vetores se encontrem perfeitamente alinhados na mesma reta e no mesmo sentido. Se uma pessoa caminha $4\text{ m}$ e, em seguida, caminha mais $3\text{ m}$, o módulo de seu deslocamento final em relação ao ponto de partida dependerá exclusivamente da orientação relativa entre as duas etapas. O deslocamento final será de $7\text{ m}$ apenas se ambas as etapas compartilharem a mesma direção e o mesmo sentido; será de $1\text{ m}$ se os sentidos forem opostos; e será de $5\text{ m}$ se os deslocamentos ocorrerem em direções perpendiculares entre si.

Para determinar geometricamente a resultante da adição de dois ou mais vetores, utilizam-se dois métodos fundamentais equivalentes: a Regra do Polígono e a Regra do Paralelogramo.

#### A. Regra do Polígono (Encadeamento Sequencial)
A Regra do Polígono é especialmente útil para somar dois ou mais vetores em cadeia sucessiva ($\vec{R} = \vec{A} + \vec{B} + \vec{C} + \dots$). O procedimento geométrico fundamenta-se nas seguintes etapas sequenciais:
1. Mantém-se o vetor $\vec{A}$ em sua posição inicial;
2. Translada-se paralelamente o vetor $\vec{B}$ de modo que a sua origem coincida exatamente com a extremidade (ponta da seta) do vetor $\vec{A}$;
3. Caso existam outros vetores, o processo repete-se sucessivamente: a origem de cada novo vetor é acoplada à extremidade do vetor imediatamente anterior;
4. O **vetor soma resultante** $\vec{R}$ é obtido traçando-se um segmento orientado cuja origem coincide com a origem livre do primeiro vetor da cadeia ($\vec{A}$) e cuja extremidade coincide com a extremidade do último vetor conectado.

A adição vetorial obedece à propriedade comutativa ($\vec{A} + \vec{B} = \vec{B} + \vec{A}$) e à propriedade associativa ($(\vec{A} + \vec{B}) + \vec{C} = \vec{A} + (\vec{B} + \vec{C})$). Além disso, quando a cadeia de vetores fecha uma figura poligonal sobre si mesma (isto é, a extremidade do último vetor coincide com a origem do primeiro), o vetor resultante é identicamente nulo ($\vec{R} = \vec{0}$), o que caracteriza a condição primordial de equilíbrio translacional na estática.

#### B. Regra do Paralelogramo (Origem Concorrente)
Quando dois vetores atuam simultaneamente a partir de um mesmo ponto material no espaço, a Regra do Paralelogramo oferece uma visualização física imediata da composição das ações concorrentes (Halliday; Resnick; Walker, 2016, p. 45):
1. Fazem-se coincidir as origens dos dois vetores $\vec{A}$ e $\vec{B}$ em um mesmo ponto de aplicação comum;
2. A partir da extremidade de $\vec{A}$, desenha-se uma reta imaginária paralela ao vetor $\vec{B}$;
3. A partir da extremidade de $\vec{B}$, desenha-se uma reta imaginária paralela ao vetor $\vec{A}$;
4. As retas auxiliares traçadas interceptam-se, delimitando um paralelogramo regular;
5. O **vetor soma resultante** $\vec{R} = \vec{A} + \vec{B}$ é o segmento orientado que se inicia na origem comum dos dois vetores e termina no ponto de intersecção das retas paralelas traçadas, correspondendo à diagonal principal do paralelogramo formado.

#### C. Dedução Analítica da Resultante pela Lei dos Cossenos Adaptada
Para calcular o módulo exato do vetor resultante $\vec{R}$ a partir dos módulos $A = |\vec{A}|$ e $B = |\vec{B}|$ e do ângulo $\theta$ formado entre as direções de $\vec{A}$ e $\vec{B}$ quando concorrentes em uma mesma origem ($0^\circ \le \theta \le 180^\circ$), recorre-se à geometria euclidiana e à trigonometria plana.

Ao trasladar o vetor $\vec{B}$ para a extremidade de $\vec{A}$ na Regra do Polígono, forma-se um triângulo cujos lados medem $A$, $B$ e $R$. É essencial atentar para o ângulo interno desse triângulo oposto ao lado $R$, que denominaremos $\beta$. Como o ângulo entre os vetores em sua origem concorrente mede $\theta$, o ângulo interno adjacente no triângulo formado corresponde ao seu suplementar:
$$\beta = 180^\circ - \theta$$

Aplicando a Lei dos Cossenos trigonométrica usual ao referido triângulo plano, tem-se a relação geométrica clássica (Sears et al., 2016, p. 55):
$$R^2 = A^2 + B^2 - 2AB\cos(\beta)$$

Substituindo a expressão do ângulo suplementar $\beta = 180^\circ - \theta$ na equação trigonométrica:
$$R^2 = A^2 + B^2 - 2AB\cos(180^\circ - \theta)$$

Pelas identidades fundamentais da trigonometria circular, sabe-se que o cosseno do ângulo suplementar satisfaz rigorosamente à relação:
$$\cos(180^\circ - \theta) = -\cos(\theta)$$

Substituindo essa identidade na equação do triângulo, obtém-se o cancelamento do sinal negativo:
$$R^2 = A^2 + B^2 - 2AB(-\cos(\theta))$$
$$R^2 = A^2 + B^2 + 2AB\cos(\theta)$$

Extraindo a raiz quadrada aritmética em ambos os membros da igualdade, deduz-se a fórmula fundamental para o módulo do vetor resultante da adição vetorial:
$$R = \sqrt{A^2 + B^2 + 2AB\cos(\theta)}$$

Essa dedução elucida com clareza cristalina a razão pela qual a fórmula da resultante vetorial na física apresenta o sinal positivo antes do termo misto $2AB\cos(\theta)$: o ângulo $\theta$ empregado na física mede a abertura direta entre os dois vetores a partir de uma origem concorrente comum, e não o ângulo interno oposto ao lado no triângulo fechado.

#### D. Casos Particulares Notáveis
A análise analítica da fórmula da resultante permite identificar configurações angulares fundamentais da mecânica:

1. **Mesma Direção e Mesmo Sentido ($\theta = 0^\circ$):**
Como $\cos(0^\circ) = 1$, a expressão simplifica-se para um trinômio quadrado perfeito:
$$R^2 = A^2 + B^2 + 2AB = (A + B)^2 \implies R = A + B$$
Nesta configuração, o módulo da resultante atinge seu valor máximo absoluto possível para dois vetores dados.

2. **Mesma Direção e Sentidos Opostos ($\theta = 180^\circ$):**
Como $\cos(180^\circ) = -1$, a expressão torna-se:
$$R^2 = A^2 + B^2 - 2AB = (A - B)^2 \implies R = |A - B|$$
Nesta configuração, o módulo da resultante atinge seu valor mínimo absoluto possível. Consequentemente, para quaisquer dois vetores $\vec{A}$ e $\vec{B}$, a magnitude da resultante satisfaz sempre à desigualdade triangular métrica:
$$|A - B| \le R \le A + B$$

3. **Direções Perpendiculares entre Si ($\theta = 90^\circ$):**
Como $\cos(90^\circ) = 0$, o termo de acoplamento anula-se completamente:
$$R^2 = A^2 + B^2 + 2AB(0) \implies R^2 = A^2 + B^2 \implies R = \sqrt{A^2 + B^2}$$
O paralelogramo degenera em um retângulo plano, e o módulo da resultante coincide diretamente com a hipotenusa deduzida pelo célebre Teorema de Pitágoras.

4. **Ângulo de Sessenta Graus ($\theta = 60^\circ$):**
Como $\cos(60^\circ) = 0,5$, o termo misto reduz-se:
$$R^2 = A^2 + B^2 + 2AB(0,5) = A^2 + B^2 + AB$$
Em particular, caso os vetores possuam módulos idênticos ($A = B$), obtém-se $R^2 = 3A^2$, resultando em $R = A\sqrt{3}$.

5. **Ângulo de Cento e Vinte Graus ($\theta = 120^\circ$):**
Como $\cos(120^\circ) = -0,5$, o termo misto torna-se negativo:
$$R^2 = A^2 + B^2 + 2AB(-0,5) = A^2 + B^2 - AB$$
Caso os dois vetores possuam o mesmo módulo ($A = B$), surge um resultado geométrico notável:
$$R^2 = A^2 + A^2 - A^2 = A^2 \implies R = A$$
A resultante possui exatamente o mesmo módulo de cada um dos vetores componentes primitivos, atuando ao longo da bissetriz do ângulo de $120^\circ$.

### 7. Subtração Vetorial: Concepção como Adição do Oposto

A operação de subtração entre dois vetores $\vec{A}$ e $\vec{B}$, simbolizada por $\vec{D} = \vec{A} - \vec{B}$ (em que $\vec{D}$ é comumente denominado vetor diferença), não constitui uma operação independente na álgebra de vetores. Trata-se, com rigor conceitual, da adição do vetor minuendo $\vec{A}$ com o vetor oposto do subtraendo ($-\vec{B}$):
$$\vec{D} = \vec{A} + (-\vec{B})$$

Do ponto de vista geométrico e operacional:
1. Determina-se primeiramente o vetor oposto $-\vec{B}$, invertendo-se em $180^\circ$ o sentido de $\vec{B}$, mantendo seu módulo e sua direção;
2. Aplica-se a Regra do Paralelogramo ou a Regra do Polígono para somar o vetor $\vec{A}$ com o vetor $-\vec{B}$.

Uma interpretação geométrica direta de extrema utilidade prática no paralelogramo traçado com origens concorrentes em comum reside no fato de que:
- A **diagonal principal** que parte da origem comum dos vetores $\vec{A}$ e $\vec{B}$ representa o vetor soma $\vec{S} = \vec{A} + \vec{B}$;
- A **segunda diagonal** do paralelogramo (o segmento que une as extremidades dos dois vetores) representa o vetor diferença $\vec{D} = \vec{A} - \vec{B}$, apontando a extremidade da flecha para o vetor positivo minuendo $\vec{A}$.

Para o cálculo analítico do módulo da diferença $|\vec{D}|$, considera-se que o ângulo entre os vetores $\vec{A}$ e $-\vec{B}$ é o suplementar $(180^\circ - \theta)$. Aplicando a fórmula geral da adição para esses dois vetores, obtém-se (Tipler; Mosca, 2009, p. 65):
$$D = \sqrt{A^2 + B^2 + 2AB\cos(180^\circ - \theta)} = \sqrt{A^2 + B^2 - 2AB\cos(\theta)}$$

Na física mecânica, a subtração vetorial desempenha um papel fulcral na definição de taxas de variação temporal de grandezas vetoriais. Por exemplo, a aceleração vetorial média $\vec{a}_m$ em um intervalo de tempo $\Delta t$ é definida por:
$$\vec{a}_m = \frac{\Delta\vec{v}}{\Delta t} = \frac{\vec{v}_2 - \vec{v}_1}{\Delta t}$$
Mesmo quando o módulo da velocidade escalar permanece rigorosamente constante ao longo de uma curva (como ocorre no Movimento Circular Uniforme), a velocidade vetorial sofre constante alteração de direção. Portanto, a diferença vetorial $\Delta\vec{v} = \vec{v}_2 - \vec{v}_1$ é estritamente não nula, garantindo a existência de uma aceleração vetorial centrípeta orientada para o centro da trajetória curva.

## Exemplos (Na Prática)

Para sedimentar com solidez a aplicação das grandezas vetoriais e de suas operações fundamentais, apresentamos a seguir quatro situações-problema modeladas com demonstração analítica detalhada e passo a passo.

### Situação Prática 1: Navegação Fluvial e Composição Perpendicular de Velocidades

**Contextualização e Modelagem Física:**
Um barco a motor precisa atravessar um rio de margens retilíneas e paralelas cuja largura constante mede $120\text{ m}$. O motor da embarcação é calibrado para conferir ao barco uma velocidade constante de módulo $v_{\text{barco}} = 4,0\text{ m/s}$ sempre em relação às águas do rio. O timoneiro posiciona a proa da embarcação perpendicularmente às margens, apontando-a em linha reta em direção à margem oposta. Contudo, as águas do rio possuem uma correnteza uniforme paralela às margens cujo módulo da velocidade em relação à terra firme é $v_{\text{rio}} = 3,0\text{ m/s}$. Pretende-se determinar:
1. O módulo da velocidade resultante da embarcação percebida por um observador fixo na margem;
2. A orientação angular da trajetória do barco em relação à linha da margem;
3. O tempo despendido para efetuar a travessia completa;
4. O deslocamento sofrido rio abaixo (deriva horizontal) até o instante da chegada à margem oposta.

**Demonstração e Resolução Analítica Passo a Passo:**

1. **Composição Vetorial das Velocidades:**
De acordo com o princípio clássico da relatividade do movimento formulado por Galileu Galilei, o vetor velocidade do barco em relação à terra firme ($\vec{v}_{\text{res}}$) é a soma vetorial entre a velocidade do barco em relação à água ($\vec{v}_{\text{barco}}$) e a velocidade da correnteza em relação à margem ($\vec{v}_{\text{rio}}$):
$$\vec{v}_{\text{res}} = \vec{v}_{\text{barco}} + \vec{v}_{\text{rio}}$$
Como a proa aponta perpendicularmente à margem e a correnteza flui paralelamente a ela, o ângulo formado entre os dois vetores concorrentes é de exatos $\theta = 90^\circ$.

2. **Cálculo do Módulo da Velocidade Resultante:**
Aplicando a equação analítica para vetores perpendiculares ($\cos(90^\circ) = 0$):
$$v_{\text{res}} = \sqrt{(v_{\text{barco}})^2 + (v_{\text{rio}})^2}$$
$$v_{\text{res}} = \sqrt{(4,0)^2 + (3,0)^2} = \sqrt{16,0 + 9,0} = \sqrt{25,0} = 5,0\text{ m/s}$$
O módulo da velocidade com que o barco se desloca em relação à terra é de $5,0\text{ m/s}$.

3. **Determinação da Direção e Orientação Angular:**
Considere o ângulo $\alpha$ formado pela velocidade resultante $\vec{v}_{\text{res}}$ em relação à linha perpendicular que une as margens. Pela trigonometria do triângulo retângulo formado pelas componentes:
$$\tan(\alpha) = \frac{v_{\text{rio}}}{v_{\text{barco}}} = \frac{3,0}{4,0} = 0,75$$
Consultando as tabelas trigonométricas usuais, conclui-se que $\alpha \approx 36,87^\circ$. O barco, portanto, afasta-se da rota pretendida segundo uma trajetória retilínea oblíqua inclinada a aproximadamente $36,87^\circ$ em relação à perpendicular às margens.

4. **Tempo de Travessia e Princípio da Independência dos Movimentos:**
O Princípio de Galileu estabelece que o movimento em uma direção ortogonal é completamente independente do movimento na direção perpendicular. Como a largura do rio ($L = 120\text{ m}$) localiza-se integralmente ao longo da direção perpendicular às margens, a única velocidade responsável por vencer essa distância é a velocidade própria do barco perpendicular à margem ($v_{\text{barco}} = 4,0\text{ m/s}$):
$$\Delta t = \frac{L}{v_{\text{barco}}} = \frac{120\text{ m}}{4,0\text{ m/s}} = 30\text{ s}$$
A travessia completa é concluída em exatamente $30$ segundos, independentemente da intensidade da correnteza do rio.

5. **Cálculo da Deriva Rio Abaixo:**
Durante o intervalo de tempo de $30\text{ s}$ em que o barco cruza o rio, a correnteza arrasta a embarcação paralelamente à margem. O deslocamento longitudinal sofrido ($\Delta x_{\text{deriva}}$) é determinado por:
$$\Delta x_{\text{deriva}} = v_{\text{rio}} \cdot \Delta t = 3,0\text{ m/s} \cdot 30\text{ s} = 90\text{ m}$$
A embarcação atinge a margem oposta em um ponto situado a $90\text{ m}$ a jusante do ponto inicialmente almejado.

---

### Situação Prática 2: Forças Concorrentes em Cabos e Equilíbrio com Ângulo de $120^\circ$

**Contextualização e Modelagem Física:**
Em uma montagem cenográfica de iluminação teatral, um anel metálico central de massa desprezível é mantido sob sustentação mecânica coplanar por meio de dois cabos de aço tracionados. O primeiro cabo exerce uma força de tração $\vec{T}_1$ de módulo $500\text{ N}$. O segundo cabo exerce uma força de tração $\vec{T}_2$ de mesmo módulo ($500\text{ N}$). As linhas de ação dos dois cabos concorrem exatamente no anel e formam entre si uma abertura angular de $\theta = 120^\circ$. Pretende-se:
1. Determinar o módulo e a direção do vetor força resultante $\vec{F}_{\text{res}}$ produzido pela ação combinada dos dois cabos;
2. Identificar a força equilibrante $\vec{E}$ necessária para manter o anel em repouso estático absoluto.

**Demonstração e Resolução Analítica Passo a Passo:**

1. **Aplicação da Lei dos Cossenos Adaptada para Vetores:**
As duas forças concorrem em um ponto comum sob um ângulo $\theta = 120^\circ$. A resultante vetorial $\vec{F}_{\text{res}} = \vec{T}_1 + \vec{T}_2$ tem seu módulo governado pela fórmula:
$$F_{\text{res}} = \sqrt{(T_1)^2 + (T_2)^2 + 2 T_1 T_2 \cos(120^\circ)}$$

2. **Substituição dos Valores Numéricos:**
Sabe-se que $\cos(120^\circ) = -0,50$. Inserindo as intensidades de tração de $500\text{ N}$:
$$F_{\text{res}} = \sqrt{(500)^2 + (500)^2 + 2 \cdot (500) \cdot (500) \cdot (-0,50)}$$
$$F_{\text{res}} = \sqrt{250000 + 250000 - 250000}$$
$$F_{\text{res}} = \sqrt{250000} = 500\text{ N}$$
O módulo da força resultante gerada pelos dois cabos de $500\text{ N}$ é de exatamente $500\text{ N}$.

3. **Análise de Simetria e Orientação Direcional:**
Dado que os módulos de $\vec{T}_1$ e $\vec{T}_2$ são perfeitamente idênticos, o paralelogramo de forças gerado configura um losango equilátero. Nos losangos, a diagonal principal divide o ângulo entre os lados em duas metades congruentes. Logo, a reta suporte da força resultante atua rigorosamente na bissetriz do ângulo de $120^\circ$, formando um ângulo de $60^\circ$ com a linha de ação de cada um dos cabos de tração.

4. **Determinação do Vetor Força Equilibrante:**
Pela Primeira Lei de Newton, a condição fundamental para que o anel metálico permaneça em equilíbrio estático translacional é que a força resultante global que atua sobre ele seja nula:
$$\vec{F}_{\text{total}} = \vec{F}_{\text{res}} + \vec{E} = \vec{0} \implies \vec{E} = -\vec{F}_{\text{res}}$$
A força equilibrante $\vec{E}$ que deve ser fornecida por um terceiro elemento de fixação é o vetor oposto à resultante dos cabos. Portanto, $\vec{E}$ possui:
- Módulo: $E = |\vec{F}_{\text{res}}| = 500\text{ N}$;
- Direção: a mesma reta suporte da bissetriz de $\vec{F}_{\text{res}}$;
- Sentido: oposto em $180^\circ$ ao sentido da resultante $\vec{F}_{\text{res}}$.

---

### Situação Prática 3: Encadeamento de Deslocamentos Sucessivos (Regra do Polígono)

**Contextualização e Modelagem Física:**
Um veículo de exploração geológica parte da estação de controle (origem $O$) e realiza uma trajetória em três etapas retilíneas sucessivas em um plano horizontal:
- Etapa 1: Deslocamento $\vec{d}_1$ de módulo $120\text{ km}$ apontando diretamente no sentido Leste;
- Etapa 2: Deslocamento $\vec{d}_2$ de módulo $80\text{ km}$ apontando diretamente no sentido Norte;
- Etapa 3: Deslocamento $\vec{d}_3$ de módulo $120\text{ km}$ apontando diretamente no sentido Oeste.

Pretende-se contrastar a distância escalar total percorrida pelo veículo com o módulo, direção e sentido do vetor deslocamento resultante final ($\vec{d}_{\text{res}}$).

**Demonstração e Resolução Analítica Passo a Passo:**

1. **Cálculo da Distância Escalar Percorrida ($s$):**
A distância percorrida é uma grandeza puramente escalar, computada pela soma aritmética simples dos comprimentos dos trajetos medidos pelo hodômetro do veículo:
$$s = d_1 + d_2 + d_3 = 120\text{ km} + 80\text{ km} + 120\text{ km} = 320\text{ km}$$
O hodômetro registrará um percurso de $320\text{ km}$.

2. **Aplicação da Regra do Polígono para o Deslocamento Vetorial:**
O vetor deslocamento total é a soma vetorial das três etapas encadeadas sucessivamente:
$$\vec{d}_{\text{res}} = \vec{d}_1 + \vec{d}_2 + \vec{d}_3$$
Analisando as componentes horizontais (eixo Leste-Oeste):
- O deslocamento $\vec{d}_1$ aponta para o Leste com magnitude de $120\text{ km}$;
- O deslocamento $\vec{d}_3$ aponta para o Oeste com magnitude de $120\text{ km}$.
Como Leste e Oeste constituem sentidos opostos sobre a mesma reta suporte horizontal, os vetores $\vec{d}_1$ e $\vec{d}_3$ são vetores opostos entre si:
$$\vec{d}_3 = -\vec{d}_1 \implies \vec{d}_1 + \vec{d}_3 = \vec{0}$$

3. **Síntese da Resultante Final:**
Substituindo essa relação na equação do deslocamento resultante:
$$\vec{d}_{\text{res}} = (\vec{d}_1 + \vec{d}_3) + \vec{d}_2 = \vec{0} + \vec{d}_2 = \vec{d}_2$$
O vetor deslocamento resultante final coincide identicamente com a etapa intermediária $\vec{d}_2$. Logo:
- Módulo: $|\vec{d}_{\text{res}}| = 80\text{ km}$;
- Direção: Vertical no plano cartográfico (eixo Norte-Sul);
- Sentido: Para o Norte.

**Conclusão Física:** Embora o veículo tenha rodado $320\text{ km}$ de distância escalar, seu afastamento geométrico real em relação à base de controle é de apenas $80\text{ km}$ na direção Norte. O exemplo ilustra de forma categórica a distinção conceitual indispensável entre distância escalar percorrida e módulo do vetor deslocamento.

---

### Situação Prática 4: Subtração Vetorial e Variação de Velocidade em Curva Circular

**Contextualização e Modelagem Física:**
Um automóvel de testes desloca-se em uma pista de testes plana e circular efetuando uma curva de raio constante com rapidez escalar invariável de $v = 20\text{ m/s}$. Ao descrever um quarto de volta na circunferência (arco correspondente a $90^\circ$ de deslocamento angular), a orientação do vetor velocidade altera-se substancialmente:
- No instante inicial $t_1$, o vetor velocidade $\vec{v}_1$ possui módulo de $20\text{ m/s}$ e aponta horizontalmente para a direita (Leste);
- No instante final $t_2$, decorrido um quarto de volta, o vetor velocidade $\vec{v}_2$ possui o mesmo módulo de $20\text{ m/s}$, mas aponta verticalmente para cima (Norte).

Pretende-se demonstrar analítica e geometricamente o vetor variação de velocidade $\Delta\vec{v} = \vec{v}_2 - \vec{v}_1$, calculando seu módulo, sua direção e seu sentido.

**Demonstração e Resolução Analítica Passo a Passo:**

1. **Definição Operacional da Variação Vetorial:**
Por definição cinemática, a variação vetorial de qualquer grandeza é a diferença entre o estado vetorial final e o estado vetorial inicial:
$$\Delta\vec{v} = \vec{v}_2 - \vec{v}_1$$
Convertendo a operação de subtração na adição com o vetor oposto correspondente:
$$\Delta\vec{v} = \vec{v}_2 + (-\vec{v}_1)$$

2. **Caracterização do Vetor Oposto ($-\vec{v}_1$):**
Como $\vec{v}_1$ aponta para a direita (Leste) com módulo de $20\text{ m/s}$, seu oposto $-\vec{v}_1$ mantém a mesma reta horizontal e o mesmo módulo de $20\text{ m/s}$, mas possui sentido orientado estritamente para a esquerda (Oeste).

3. **Composição dos Vetores Concorrentes:**
Agora, somamos o vetor $\vec{v}_2$ (que aponta para o Norte com $20\text{ m/s}$) com o vetor $-\vec{v}_1$ (que aponta para o Oeste com $20\text{ m/s}$). Como Norte e Oeste formam um ângulo de $\theta = 90^\circ$, aplicamos o Teorema de Pitágoras para obter o módulo da variação vetorial:
$$|\Delta\vec{v}| = \sqrt{(v_2)^2 + (|-\vec{v}_1|)^2}$$
$$|\Delta\vec{v}| = \sqrt{(20)^2 + (20)^2} = \sqrt{400 + 400} = \sqrt{800} = 20\sqrt{2}\text{ m/s}$$
Aproximando numericamente com $\sqrt{2} \approx 1,414$:
$$|\Delta\vec{v}| \approx 28,28\text{ m/s}$$

4. **Direção e Sentido de $\Delta\vec{v}$:**
Como os módulos das componentes perpendiculares são idênticos ($20\text{ m/s}$ tanto para o Norte quanto para o Oeste), o vetor resultante $\Delta\vec{v}$ aponta exatamente na bissetriz do quadrante superior esquerdo, orientando-se no sentido Noroeste (a $45^\circ$ em relação à direção Norte e à direção Oeste).

**Conclusão Física Fundamental:** Embora a velocidade escalar do automóvel não tenha variado em nenhum momento durante o teste ($\Delta v_{\text{escalar}} = 20 - 20 = 0$), a variação vetorial da velocidade é notável ($|\Delta\vec{v}| \approx 28,28\text{ m/s}$). Como a aceleração vetorial média é dada pelo quociente $\Delta\vec{v} / \Delta t$, essa variação vetorial não nula comprova a existência de uma aceleração real que aponta para o interior da curva (aceleração centrípeta), fundamentando a necessidade da atuação de uma força resultante centrípeta (atrito entre pneus e asfalto) para curvar a trajetória do veículo.

## Erros Comuns

| Padrão de Erro | Explicação Conceitual | Raciocínio Corretivo e Prevenção |
|---|---|---|
| **Soma direta de módulos algébricos** | Supor equivocadamente que a resultante de duas forças de $3\text{ N}$ e $4\text{ N}$ é invariavelmente igual a $7\text{ N}$, desconsiderando a orientação espacial das linhas de ação. | A soma algébrica pura $A + B$ só é válida se os vetores atuarem na mesma reta suporte e no mesmo sentido ($\theta = 0^\circ$). Em qualquer outra disposição geométrica, o módulo da resultante deve ser obtido pela Lei dos Cossenos adaptada para vetores ou pela decomposição ortogonal de componentes. |
| **Confusão sistemática entre direção e sentido** | Tratar os termos "direção" e "sentido" como sinônimos intercambiáveis, afirmando por exemplo que "a direção da força é para a esquerda". | A direção refere-se exclusivamente à reta suporte (horizontal, vertical, oblíqua a determinado ângulo). O sentido define para qual lado da reta suporte o vetor aponta (para a direita, para a esquerda, para cima, para baixo). Cada direção possui sempre dois sentidos opostos possíveis. |
| **Confusão de sinais na Lei dos Cossenos** | Utilizar o sinal negativo na equação do módulo resultante da adição vetorial por mimetismo com a Lei dos Cossenos usual da geometria plana dos triângulos. | Na geometria pura do triângulo, emprega-se o sinal negativo porque o ângulo utilizado é o ângulo interno oposto ao lado resultante ($\beta = 180^\circ - \theta$). Na física de vetores concorrentes, o ângulo medido é $\theta$ (abertura entre as caudas dos vetores na mesma origem). Como $\cos(180^\circ - \theta) = -\cos(\theta)$, o sinal inverte-se, resultando na equação $R^2 = A^2 + B^2 + 2AB\cos(\theta)$. |
| **Inversão de sentido na subtração de vetores** | Ao calcular o vetor diferença $\vec{D} = \vec{A} - \vec{B}$, desenhar a flecha da resultante apontando para o vetor subtraendo $\vec{B}$. | Lembre-se sempre de que $\vec{D} = \vec{A} + (-\vec{B})$. Ao utilizar a diagonal secundária que conecta as extremidades concorrentes de $\vec{B}$ e $\vec{A}$, a flecha do vetor diferença deve apontar impreterivelmente para o vetor positivo minuendo $\vec{A}$. Caso aponte para $\vec{B}$, obtém-se o vetor oposto $\vec{B} - \vec{A}$. |
| **Ignorar a natureza vetorial em trajetórias curvas** | Afirmar que um corpo que percorre uma curva com rapidez escalar constante não possui aceleração, por confundir velocidade vetorial com módulo de velocidade. | A velocidade é um vetor. Mesmo que seu módulo permaneça inalterado em uma curva, sua direção muda a cada instante infinitesimal. Qualquer modificação de direção acarreta uma variação vetorial de velocidade ($\Delta\vec{v} \neq \vec{0}$), o que exige a presença de aceleração vetorial centrípeta orientada para o centro de curvatura. |

## Conexões Interdisciplinares

A teoria das grandezas vetoriais e de suas operações geométricas ultrapassa as fronteiras da mecânica teórica pura, constituindo a espinha dorsal analítica de diversas áreas do conhecimento técnico e científico:

1. **Navegação Aérea, Marítima e Cartografia Espacial (Geografia e Engenharia de Transportes):** Na aviação civil e militar, o planejamento de rotas exige o cálculo contínuo da velocidade em relação ao solo por meio da soma vetorial entre a velocidade da aeronave em relação ao ar e o vetor vento em altitude (correntes de jato). O ângulo de deriva formado pela composição vetorial define a correção angular necessária (ângulo de proa) que o piloto ou o piloto automático deve adotar para manter o avião na aerovia correta, evitando desvios de rota de centenas de quilômetros.
2. **Engenharia Civil e Arquitetura Estrutural (Estática e Resistência dos Materiais):** O dimensionamento de treliças de pontes metálicas, cabos de sustentação em pontes estaiadas e pilares de sustentação predial fundamenta-se na condição de força vetorial resultante nula ($\sum \vec{F} = \vec{0}$). As forças de tração e compressão que atuam em cada nó da estrutura convergem angularmente, exigindo a resolução de sistemas vetoriais para garantir que os materiais trabalhem dentro de suas margens seguras de elasticidade e tensão máxima sem risco de flambagem ou colapso estrutural.
3. **Biomecânica e Fisiologia do Aparelho Locomotor (Biologia e Educação Física):** A força motriz exercida pelos músculos esqueléticos é puramente vetorial. Quando os músculos agonistas e sinergistas tracionam tendões ligados aos ossos articulados, as forças geradas somam-se vetorialmente. O ângulo de inserção do tendão no osso define as componentes vetoriais que produzem rotação articular útil (torque) e as componentes que exercem estabilização compressiva na cápsula articular, permitindo otimizar o rendimento esportivo e prevenir lesões ligamentares.
4. **Computação Gráfica e Motores de Física para Simulação Digital (Ciência da Computação):** No desenvolvimento de jogos eletrônicos, animações tridimensionais e simuladores de realidade virtual, cada vértice, malha geométrica, fonte de iluminação e interação de contato é computado por meio de vetores no espaço euclidiano tridimensional. Operações como o produto escalar (para calcular a intensidade da reflexão luminosa segundo o vetor normal à superfície) e adições de vetores de aceleração para renderizar gravidade e colisões ocorrem aos bilhões de vezes por segundo nas placas de processamento gráfico (GPUs).

## Resumo para Revisão

- **Grandezas Escalares:** Ficam plenamente determinadas por um valor numérico (módulo) e respectiva unidade de medida (exemplos: massa, tempo, temperatura, distância percorrida).
- **Grandezas Vetoriais:** Exigem a definição conjunta de módulo (magnitude numérica não negativa acompanhada de unidade), direção (reta suporte no espaço) e sentido (orientação ao longo da reta suporte). Exemplos: deslocamento, velocidade vetorial, aceleração, força.
- **Igualdade de Vetores:** Dois vetores são rigorosamente iguais se possuírem o mesmo módulo, a mesma direção e o mesmo sentido, independentemente de seus pontos de aplicação no espaço (vetores livres translacionais).
- **Vetor Oposto ($-\vec{A}$):** Apresenta o mesmo módulo e a mesma direção de $\vec{A}$, mas sentido invertido em $180^\circ$. A soma $\vec{A} + (-\vec{A})$ resulta no vetor nulo $\vec{0}$.
- **Multiplicação por Escalar ($k\vec{A}$):** Altera o módulo proporcionalmente ($|k| \cdot |\vec{A}|$), preserva a direção e define o sentido pelo sinal de $k$ (mesmo sentido para $k > 0$; sentido oposto para $k < 0$). Exemplo: $\vec{F}_{\text{res}} = m\vec{a}$.
- **Regra do Polígono:** Soma de vetores por conexão da origem do vetor seguinte com a extremidade do vetor anterior. O vetor resultante liga a origem do primeiro à extremidade do último. Polígono fechado indica resultante nula.
- **Regra do Paralelogramo e Lei dos Cossenos:** Para dois vetores concorrentes de mesma origem formando ângulo $\theta$, a diagonal principal do paralelogramo define a resultante, cujo módulo é dado por:
$$R = \sqrt{A^2 + B^2 + 2AB\cos(\theta)}$$
- **Casos Notáveis:**
  - Mesmo sentido ($\theta = 0^\circ$): $R_{\text{máx}} = A + B$;
  - Sentidos opostos ($\theta = 180^\circ$): $R_{\text{mín}} = |A - B|$;
  - Perpendiculares ($\theta = 90^\circ$): $R = \sqrt{A^2 + B^2}$ (Teorema de Pitágoras);
  - Ângulo de $120^\circ$ com módulos iguais ($A = B$): $R = A$.
- **Subtração Vetorial:** Definida como $\vec{D} = \vec{A} - \vec{B} = \vec{A} + (-\vec{B})$, com módulo $D = \sqrt{A^2 + B^2 - 2AB\cos(\theta)}$. Essencial para definir a variação de velocidade vetorial $\Delta\vec{v} = \vec{v}_2 - \vec{v}_1$.
- [Aprofundamento seguinte: Decomposição Vetorial em Componentes Ortogonais e Aplicação de Versores](cap-07-vetores/ebooks/fis1-c07-obj2-decomposicao-vetorial.md)

---
## Referências
- BRASIL. Ministério da Educação. Base Nacional Comum Curricular: Educação é a Base. Brasília: MEC, 2018.
- HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. Fundamentos de Física: Mecânica. 10. ed. Rio de Janeiro: LTC, 2016. v. 1.
- RAMALHO JÚNIOR, Francisco; FERRARO, Nicolau Gilberto; TOLEDO, Paulo Antônio de Soares. Os Fundamentos da Física: Mecânica. 11. ed. São Paulo: Moderna, 2014. v. 1.
- SEARS, Francis Weston; ZEMANSKY, Mark Waldo; YOUNG, Hugh D.; FREEDMAN, Roger A. Física I: Mecânica. 14. ed. São Paulo: Pearson Education do Brasil, 2016.
- TIPLER, Paul Allen; MOSCA, Gene. Física para Cientistas e Engenheiros: Mecânica, Oscilações e Ondas, Termodinâmica. 6. ed. Rio de Janeiro: LTC, 2009. v. 1.

---
> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`fis1-c07-obj1-grandezas-vetoriais-exercicios.md`) utilizando a skill **Exercise Creator**.

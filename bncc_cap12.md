---
série: "Ensino Médio (Volume Único)"
disciplina: "Matemática"
unidade_temática: "Álgebra e Funções"
objeto_de_conhecimento: "Função afim ou do 1º grau"
habilidades: "EM13MAT302, EM13MAT401"
pré-requisitos: "Proporcionalidade, Equações do 1º grau, Plano Cartesiano"
nível_dificuldade: "Intermediário"
tempo_estimado_de_leitura: "45 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Função Afim", "Coeficiente Angular", "Coeficiente Linear", "Taxa de Variação Constante", "Gráfico de Reta", "Estudo do Sinal"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC), IEZZI, G. et al., DANTE, L. R."
---

# Função Afim ou do 1º Grau

## Conceitos

A compreensão das funções é um dos pilares centrais da Matemática no Ensino Médio, permitindo modelar e analisar matematicamente fenômenos em que uma grandeza depende de outra. Dentre as funções elementares, a função polinomial do 1º grau, frequentemente denominada função afim, destaca-se por sua simplicidade estrutural e vasta aplicabilidade em diversos campos do conhecimento humano. Este documento apresenta um estudo rigoroso e exaustivo sobre a função afim, suas propriedades analíticas e geométricas, os elementos que a compõem e os processos de modelagem que dela se utilizam.

### Definição Formal e Estrutura Algébrica

Uma função $f: \mathbb{R} \rightarrow \mathbb{R}$ é denominada função afim, ou função polinomial do 1º grau, quando existem constantes reais $a$ e $b$, com $a \neq 0$, tais que, para todo número real $x$, a lei de formação da função seja dada por:

$f(x) = ax + b$

Nesta expressão, a variável independente é denotada por $x$, ao passo que $f(x)$ ou $y$ representa a variável dependente. A constante $a$ recebe o nome de coeficiente angular (ou taxa de variação), e a constante $b$ é chamada de coeficiente linear (ou valor inicial). A restrição $a \neq 0$ é fundamental; caso $a = 0$, a função degenera em $f(x) = b$, que é uma função constante, cuja taxa de variação é nula e não apresenta dependência linear em relação à variável $x$. Assim, para que a função seja caracterizada como do 1º grau, o termo em $x$ deve estar necessariamente presente.

### O Papel dos Coeficientes $a$ e $b$

A estrutura da função afim é intimamente ligada ao comportamento de seus coeficientes. Cada um desempenha uma função específica na determinação das propriedades da função e do seu gráfico no plano cartesiano. É fundamental observar que, na ausência de conhecimentos sólidos acerca do papel desempenhado por cada um desses coeficientes, o analista estaria inevitavelmente desprovido da capacidade elementar de transpor o modelo algébrico para a sua equivalente e indispensável representação cartesiana, ou vice-versa, comprometendo, destarte, não apenas a compreensão teórica do assunto, mas, de igual modo, a sua profícua aplicação prática nos mais variados e plurais contextos da vivência cotidiana e acadêmica.

#### O Coeficiente Linear ($b$)

O parâmetro $b$ é o coeficiente linear da função. Matematicamente, ele representa a imagem da função quando a variável independente $x$ é nula, isto é, $f(0) = a \cdot 0 + b = b$. No contexto da representação gráfica no plano cartesiano ortogonal, o coeficiente $b$ corresponde à ordenada do ponto em que a reta intercepta o eixo vertical, conhecido como eixo das ordenadas ou eixo $y$. O ponto de interseção é, portanto, $(0, b)$. Este ponto assume uma singularidade inquestionável, vez que ele demarca, no referencial cartesiano, o instante inicial ou o valor basal sob o qual as variações subsequentes ditadas pelo coeficiente angular atuarão. 

Do ponto de vista da modelagem de problemas empíricos e fenomenológicos do mundo real, o coeficiente linear frequentemente representa um valor fixo inicial inegociável, um custo fixo inarredável de produção fabril, uma posição inicial irrevogável em um referencial inercial de movimento, ou uma taxa fixa inalterável de prestação contínua de um serviço padronizado. Em certos casos particulares notáveis e de profunda repercussão matemática e física, se ocorre de se ter $b = 0$, a função afim adota a forma canônica simplificada e elementar $f(x) = ax$. Neste cenário específico, cujos desdobramentos práticos são infindáveis, a função é rigorosamente denominada função linear, e seu gráfico obrigatoriamente e invariavelmente cruza a origem primária do sistema de coordenadas cartesianas, isto é, o ponto universal de coordenadas $(0, 0)$. A função linear expressa, de modo inexorável e transparente, uma relação de proporcionalidade direta pura, desprovida de quaisquer intermitências ou defasagens lineares, entre as variáveis em escrutínio, um pressuposto frequentemente adotado, embora por vezes utópico, para a facilitação e dinamização dos cálculos atinentes aos rudimentos das ciências exatas, naturais e econômicas.

#### O Coeficiente Angular ($a$) e a Taxa de Variação

O parâmetro $a$, soberanamente apelidado de coeficiente angular, dita de forma irrepreensível o ritmo de crescimento ou decrescimento imposto sobre as valorações da função em correspondência aos domínios estipulados. Ele é canonicamente definido, de forma pacífica na literatura especializada, como a taxa de variação média da função e, no caso em questão da função afim que presentemente esquadrinhamos, essa taxa de variação resguarda-se num paradigma rigorosamente constante, invariável e engessado, não importando a amplitude ou a minúcia do intervalo referencial que venha a ser considerado para fins de análise ou inspeção gráfica e algébrica. 

Para demonstrar este fato fundamental, com o rigor axiomático que a matemática postula e exige de seus praticantes, considere de antemão dois pontos arbitrários quaisquer, referenciados aqui como $x_1$ e $x_2$, e que pertençam de modo inconteste ao domínio real da função estabelecida, salvaguardando-se, imperiosamente, que tais pontos não sejam coincidentes e, por tal motivo, satisfaçam de maneira clara e inquestionável a desigualdade primária da análise, a saber, $x_1 \neq x_2$. As imagens correspondentes emanadas dessa escolha arbitrária são dadas pelas leis irrevogáveis da formação, e expressas através da notação $y_1 = f(x_1) = ax_1 + b$ e $y_2 = f(x_2) = ax_2 + b$. A taxa de variação média operante e constatável entre esses dois pontos definidos é algebricamente expressa de forma unívoca pela razão entre a variação contabilizada da variável dependente, genericamente denominada de $\Delta y$, e a variação da variável indepentente atrelada, convencionalmente chamada $\Delta x$:

$\frac{\Delta y}{\Delta x} = \frac{f(x_2) - f(x_1)}{x_2 - x_1} = \frac{(ax_2 + b) - (ax_1 + b)}{x_2 - x_1} = \frac{a(x_2 - x_1)}{x_2 - x_1} = a$

Essa dedução irretocável demonstra de maneira translúcida, cristalina e indelével que a taxa de variação imanente da função afim é invariavelmente constante, assumindo eternamente e para todo o decurso de seu domínio o exato valor do coeficiente real $a$. Geometricamente, o coeficiente angular está umbilicalmente e visceralmente associado à inclinação angular estipulada pela conformação da reta orientada em relação ao eixo basilar das abscissas (o eixo das horizontalidades ou eixo $x$). Sendo designado por $\theta$ o ângulo contido e formado de forma precisa entre a referida reta e o prolongamento infinito do semi-eixo de ordenação positiva das abscissas, medido e quantificado obedecendo aos ditames das normativas da trigonometria plana de orientação no sentido anti-horário e progressivo das fases angulares, tem-se a relação fundamental e irrenunciável da trigonometria analítica que estipula formalmente e categoricamente que $a = \tan(\theta)$. 

Esta propriedade majestosa, corolário da constante e invariável taxa de variação interposta aos limites funcionais do binômio e dependente intrinsecamente do coeficiente da parte linear embutido na essência da equação algébrica original e primária do polinômio, permite aos especialistas e discentes categorizar e classificar com precisão militar e assombrosa a função afim no que concerne à sua natureza estritamente relacionada com a monotonia direcional e evolutiva na apresentação dos valores formadores de seu irredutível contra-domínio funcional correspondente a intervalos crescentes pertencentes à dimensão primária definidora de seu domínio absoluto:
- **Função Crescente:** Ocorre de maneira obrigatória, indefectível e natural, de tal modo previsível para quem se aprofunda nos liames destas relações cartesianas, quando o parâmetro da taxa adquire valor puramente e estritamente positivo, resguardado na condição formal matemática que prescreve rigorosamente que o parâmetro numérico será $a > 0$. Para todo e qualquer par de componentes arbitrários onde a restrição basilar do crescimento impuser inexoravelmente a relação de ordenação natural na qual invariavelmente impere a exigência irrenunciável de que os respectivos parâmetros originais acatem a subordinação elementar estipulando formalmente a condição sine qua non que descreve precisamente que $x_1 < x_2$, teremos impositivamente e de maneira lógica desdobrada e confirmada algebricamente e de antemão a preservação inalterada do mesmo critério direcional ao compararmos de modo análogo as resultantes finais destas equações operadas, e assim contemplaremos passivamente, mas com fundamentada e alicerçada confiança epistemológica, que o mandamento superior da análise imperará determinando por conseguinte que forçosamente e peremptoriamente deverá ocorrer $f(x_1) < f(x_2)$. A conformação geométrica da reta representativa do lugar geométrico dos pontos no espaço bi-dimensional do plano que cumpre de maneira integral todos e cada um dos pré-requisitos outorgados pela referida lei de formação singular possui, para esse conjunto rigoroso e incontestável de condições e limitações teóricas recém-abordadas e exaustivamente discorridas em amplitude plena, uma inclinação aparente tal que o seu próprio coeficiente representativo do arco contido pelas suas retas orientadas deve recair compulsoriamente no interregno correspondente primário do primeiro quadrante cartesiano das coordenadas estipulado pela relação angular fechada $0^{\circ} < \theta < 90^{\circ}$.
- **Função Decrescente:** Ocorre com os idênticos e previsíveis indícios contrários nas observações gráficas pertinentes ao domínio estabelecido de maneira estrita, inelutavelmente e inexoravelmente, quando a dotação escalar do parâmetro assume por imposição da natureza do problema referencial um valor caracterizado pela sua conformação puramente e estritamente atrelada e ancorada num universo negativado da linha irrestrita da numeração real, condição formalizada na inequação restritiva elementar que dita a máxima soberana orientadora estipulando e postulando de modo indubitável e sem apelo que o parâmetro numérico $a < 0$. Para a mesmíssima condição previamente abordada na qual seja estabelecido todo e qualquer par de componentes independentes arbitrários e hipotéticos onde vigore sem nenhum constrangimento prévio a observância inalienável da condição formal $x_1 < x_2$, teremos invariavelmente, por força de lei matemática incontornável e imperiosa oriunda da multiplicação elementar por valores negativos que revertem logicamente as polarizações axiais inerentes das sentenças formadas no âmbito inequacional, a necessária alteração da desigualdade nas análises oriundas dos processamentos destes valores de domínio referencial e passaremos doravante a inferir com absoluta certeza, por dedução direta desta análise inconteste sobre o campo algorítmico da representação de imagens pertencentes ao contradomínio oriundo do mapeamento funcional imposto, que teremos inequivocamente consumado de fato, ao cabo da aferição analítica das ordenadas envolvidas e da correta atribuição valorativa nos domínios do contra-domínio atinente à imagem restrita associada à variação inerente da grandeza independente, que resultará peremptoriamente e categoricamente num imperativo absoluto consubstanciado no ditame incontestável de que $f(x_1) > f(x_2)$. A representação pictórica e bidimensional oriunda do grafismo do lugar geométrico formado no arranjo ortogonal constituído pelos planos apresentará e ostentará uma declividade obliquoa reversa com caimento e percalço em declínio inquestionável ao transitar no sentido progressivo das marcações cartesianas relativas às contagens axiais referentes ao direcionamento horizontal das medidas elementares formadoras da totalidade abscissal, fato e constatação inarredável esta que apresentará por conta disso para fins da devida catalogação angular trigonométrica exigível destas conformações cartesianas um reflexo de obediência incontornável de maneira inexorável a uma limitação e direcionamento para os domínios do segundo quadrante normativo do arranjo plano das abscissas e coordenadas imponto sobre a disposição inata daquela estrutura uma inclinação tal qual possa perfeitamente caber e estar inteiramente compreendida no interregno angular limítrofe entre os arcos representados rigorosamente por $90^{\circ} < \theta < 180^{\circ}$.

### Zero da Função (Raiz)

O zero, ou raiz, de uma função é o valor pertencente ao seu domínio que anula a função, isto é, o valor de $x$ para o qual $f(x) = 0$. Na representação gráfica, a raiz corresponde à abscissa do ponto de interseção da reta com o eixo horizontal (eixo $x$).

Para encontrar o zero de uma função afim $f(x) = ax + b$, basta igualar a lei de formação a zero e resolver a equação algébrica do 1º grau resultante:

$ax + b = 0 \implies ax = -b \implies x = -\frac{b}{a}$

Como por definição $a \neq 0$, toda função afim admite uma, e apenas uma, raiz real. O ponto de interseção da reta com o eixo $x$ é caracterizado pelas coordenadas $(-\frac{b}{a}, 0)$. A determinação analítica da raiz é um passo crucial, pois ela divide o domínio da função em dois subintervalos fundamentais para o estudo de sinais.

### Estudo do Sinal da Função Afim

O estudo do sinal de uma função afim consiste em determinar em quais intervalos do domínio a função assume valores estritamente positivos, valores estritamente negativos e onde ela se anula. Este procedimento apoia-se firmemente no zero da função e na classificação ditada pelo coeficiente angular $a$. O ponto de abscissa $x = -\frac{b}{a}$ marca a transição entre os valores positivos e negativos.

**Caso 1: Função Crescente ($a > 0$)**
Quando $a$ é um número estritamente positivo, a reta correspondente eleva-se da esquerda para a direita. O estudo do sinal configura-se da seguinte forma:
- Para valores de $x$ à direita da raiz ($x > -\frac{b}{a}$), os correspondentes valores de $f(x)$ encontram-se acima do eixo horizontal. Logo, $f(x) > 0$.
- Na raiz ($x = -\frac{b}{a}$), a função é nula: $f(x) = 0$.
- Para valores de $x$ à esquerda da raiz ($x < -\frac{b}{a}$), os valores de $f(x)$ localizam-se abaixo do eixo horizontal. Portanto, $f(x) < 0$.

De maneira mnemônica, para uma função crescente, o sinal da função acompanha o sinal da desigualdade em relação à raiz: se $x$ é maior que a raiz, $y$ é positivo; se $x$ é menor, $y$ é negativo.

**Caso 2: Função Decrescente ($a < 0$)**
Quando $a$ é um número estritamente negativo, a reta inclina-se para baixo, observando da esquerda para a direita no plano cartesiano. O estudo do sinal altera a ordem das transições:
- Para valores de $x$ à direita da raiz ($x > -\frac{b}{a}$), os gráficos encontram-se abaixo do eixo horizontal. Sendo assim, $f(x) < 0$.
- Na raiz ($x = -\frac{b}{a}$), a função assume valor nulo: $f(x) = 0$.
- Para valores de $x$ à esquerda da raiz ($x < -\frac{b}{a}$), a função projeta-se acima do eixo horizontal. Então, $f(x) > 0$.

A sistematização analítica e gráfica do estudo dos sinais da função polinomial do primeiro grau é um alicerce inestimável para a resolução subsequente de inequações do primeiro grau, bem como para o tratamento de inequações-produto e inequações-quociente.

## Exemplos (Na Prática)

A teoria das funções afins adquire contornos vívidos quando aplicada à modelagem de situações reais. O fato de a taxa de variação ser constante a torna o modelo matemático natural para fenômenos que crescem ou decrescem de maneira uniforme ao longo do tempo ou de alguma outra grandeza independente.

### Exemplo 1: Economia - Custos, Receitas e Lucros

Em microeconomia e administração de empresas, funções afins são rotineiramente empregadas para projetar custos industriais e calcular margens de lucro. Considere o cenário de uma fábrica que produz e comercializa um tipo específico de componente eletrônico. A análise do processo fabril revela que existe um custo fixo mensal de 15.000 reais, destinado ao pagamento de salários base, aluguel das instalações, impostos regulares e depreciação dos equipamentos. Além disso, existe um custo variável associado à produção de cada peça individualmente, estipulado em 12 reais por componente fabricado, referente aos gastos com matéria-prima e energia elétrica. A empresa estipulou o preço de venda de cada componente ao consumidor final em 25 reais.

A partir destas premissas, podemos modelar as funções de Custo Total, Receita Total e Lucro. Seja $x$ o número de componentes eletrônicos produzidos e integralmente vendidos durante o período de um mês. Como não é possível fabricar uma quantidade negativa de produtos, o domínio dessas funções, estritamente falando do ponto de vista econômico, é restrito aos números naturais, $x \in \mathbb{N}$, embora para análises de tendências frequentemente ampliemos o domínio para os reais não-negativos.

**Função Custo Total ($C(x)$):**
O custo total resulta da soma inexorável do custo fixo com o custo variável. O custo variável é o produto do custo por unidade pela quantidade de unidades produzidas, perfazendo $12x$. Assim, a lei de formação da função custo é uma função afim:
$C(x) = 12x + 15000$
Nesta função, o coeficiente angular é $a = 12$ (taxa de variação do custo, em reais por unidade) e o coeficiente linear é $b = 15000$ (custo fixo, em reais). A função custo é crescente, pois $12 > 0$.

**Função Receita Total ($R(x)$):**
A receita provém unicamente das vendas dos componentes. É calculada multiplicando-se o preço unitário de venda pela quantidade de produtos vendidos. Portanto, a função receita é moldada como:
$R(x) = 25x$
Trata-se de uma função linear (uma função afim onde $b = 0$). O coeficiente angular é $a = 25$ reais por unidade vendida. Naturalmente, se nenhuma unidade é vendida ($x=0$), a receita é nula. A função receita é mais inclinada que a função custo, pois $25 > 12$.

**Função Lucro ($L(x)$):**
O lucro contábil auferido pela corporação é definido matematicamente pela diferença entre a Receita Total e o Custo Total. Subtraindo a função $C(x)$ da função $R(x)$, obtemos a lei de formação do lucro:
$L(x) = R(x) - C(x)$
$L(x) = 25x - (12x + 15000)$
$L(x) = 25x - 12x - 15000$
$L(x) = 13x - 15000$
A função lucro é uma nova função afim, onde o coeficiente angular é $a = 13$ (lucro marginal, indicando que cada peça adicional vendida contribui com 13 reais para o lucro) e o coeficiente linear é $b = -15000$. O valor negativo de $b$ significa que, caso não ocorra nenhuma venda ($x=0$), a empresa amargará um prejuízo de 15.000 reais, equivalente aos seus custos fixos que deverão ser suportados.

Para determinar o "Ponto de Nivelamento" ou *Break-even Point*, que corresponde ao volume exato de vendas necessário para que a empresa não tenha lucro nem prejuízo, devemos encontrar o zero da função lucro:
$L(x) = 0 \implies 13x - 15000 = 0 \implies 13x = 15000 \implies x = \frac{15000}{13} \approx 1153,8$
A fábrica precisa produzir e vender pelo menos 1154 componentes eletrônicos por mês para começar a acumular resultados positivos (lucro). O estudo de sinal da função $L(x)$ demonstra isso de maneira inequívoca: para $x < 1153,8$, $L(x)$ é negativo (prejuízo). Para $x > 1153,8$, $L(x)$ é positivo (lucro efetivo).

### Exemplo 2: Cinemática - Movimento Retilíneo Uniforme (MRU)

A Física clássica lança mão das propriedades da função afim exaustivamente para descrever o Movimento Retilíneo Uniforme (MRU), um modelo fundamental onde um objeto se desloca ao longo de uma trajetória em linha reta com uma velocidade escalar constante e não nula. Ao manter uma velocidade invariável, o móvel percorre distâncias rigorosamente iguais em intervalos de tempo sucessivos e iguais, o que consubstancia uma taxa de variação constante para a sua posição.

A função horária do espaço, que fornece a posição do objeto ($S$) em função do tempo decorrido ($t$), é derivada diretamente da premissa da velocidade média ($v$) constante. Pela definição física:
$v = \frac{\Delta S}{\Delta t} = \frac{S - S_0}{t - t_0}$
Assumindo o instante inicial do cronômetro como zero, ou seja, $t_0 = 0$, a expressão torna-se:
$v = \frac{S - S_0}{t} \implies v \cdot t = S - S_0 \implies S(t) = S_0 + vt$

Rearranjando os termos para adotar a ordem algébrica convencional da função afim, chegamos a:
$S(t) = vt + S_0$
Esta é, inquestionavelmente, uma função afim do tipo $f(x) = ax + b$, guardando as seguintes equivalências estruturais diretas:
- A variável independente $x$ é o tempo $t$ (em segundos ou horas, tipicamente). O domínio é, em regra, $t \ge 0$.
- A variável dependente $f(x)$ ou $y$ é a posição espacial $S(t)$ (em metros ou quilômetros).
- O coeficiente angular $a$ corresponde à velocidade escalar $v$. A velocidade dita a inclinação da reta no gráfico de Posição versus Tempo: se a velocidade for positiva ($v > 0$), o movimento é qualificado como progressivo e a reta correspondente será ascendente (função crescente). Caso a velocidade seja negativa ($v < 0$), o movimento passa a ser denominado retrógrado, denotando que o objeto se aproxima da origem do referencial espacial e o respectivo gráfico decrescerá paulatinamente com o tempo.
- O coeficiente linear $b$ encarna o papel da posição inicial $S_0$. Trata-se da exata localização do objeto no sistema de referência quando o cronômetro é disparado, instante $t=0$. No gráfico $S \times t$, é a ordenada em que a reta corta o eixo vertical das posições.

Por exemplo, um trem de carga inicia sua viagem em um marco quilométrico inicial de 50 quilômetros (isto é, $S_0 = 50$ km) de uma extensa rodovia retilínea. Ele viaja a uma velocidade de cruzeiro constante e moderada de 60 quilômetros por hora ($v = 60$ km/h). A função horária modeladora da sua trajetória é, de imediato, formulada como:
$S(t) = 60t + 50$
Para indagar, mediante esta lei matemática de formação, em qual instante de tempo o trem atingirá o marco quilométrico de 350 km da ferrovia, basta substituir $S(t)$ por 350 e prosseguir com a resolução da equação resultante em ordem à variável temporal:
$350 = 60t + 50 \implies 300 = 60t \implies t = \frac{300}{60} \implies t = 5$ horas.
A simplicidade inata da função polinomial do primeiro grau propicia inferências e predições extremamente precisas sobre a evolução do fenômeno ao longo do tempo.

## Erros Comuns

O estudo da função afim, não obstante a sua clareza estrutural, frequentemente impõe obstáculos conceituais significativos aos estudantes. Abaixo estão catalogadas as falácias analíticas recorrentes, acompanhadas das correspondentes explanações lógicas retificadoras.

| Padrão de Erro | Explicação | Raciocínio Corretivo |
|----------------|------------|----------------------|
| Confundir o coeficiente angular com a abscissa da raiz | Muitos estudantes acreditam erroneamente que o valor de $a$ sinaliza a interseção do gráfico com o eixo $x$, possivelmente por ser o "primeiro" coeficiente mencionado na equação $f(x) = ax+b$. | Deve-se cimentar o entendimento de que $a$ representa estritamente a taxa de variação (inclinação da reta). A interseção com o eixo horizontal não é um coeficiente direto, mas sim um valor derivado, obtido mediante o cálculo $-\frac{b}{a}$, decorrente da exigência de se anular a função para encontrar a raiz. |
| Associar equivocadamente o coeficiente linear ao eixo $x$ | Outro engano formidável é posicionar o valor de $b$ no eixo das abscissas no momento do desenho do gráfico. | O coeficiente linear $b$ é, por definição intrínseca, o valor numérico que a função assume quando a entrada $x$ é zero. Geometricamente, o ponto $(0, b)$ reside incontestavelmente sobre o eixo vertical $y$, consubstanciando a ordenada na origem. |
| Omitir a obrigatoriedade da restrição $a \neq 0$ | O descuido com as condições de existência acarreta a assunção de que equações da forma $f(x) = 5$ também sejam categorizadas como funções do primeiro grau. | É imperioso enfatizar que uma função afim requer um termo linear para existir. Se $a = 0$, o termo em $x$ é extirpado, transmutando a lei em $f(x) = b$. Uma função constante carece da característica definidora da função afim: a inclinação não nula. Logo, não possui grau 1 algébrico. |
| Erro grotesco no estudo dos sinais | Cometer deslizes na determinação de quais intervalos contêm imagens positivas ou negativas da função, frequentemente invertendo o resultado esperado para retas de inclinação decrescente. | O protocolo para o estudo do sinal exige analisar a desigualdade considerando o zero da função e, invariavelmente, a orientação da inclinação $a$. Sugere-se fortemente traçar um pequeno esboço gráfico apenas com o eixo $x$ e uma reta ascendente ($a > 0$) ou descendente ($a < 0$) passando pela raiz encontrada, observando de que lado da raiz a reta fica acima do eixo. |

## Conexões Interdisciplinares

A envergadura da função afim transcende amplamente as divisas teóricas da álgebra elementar, estendendo seus tentáculos modeladores sobre uma pletora de ciências adjacentes e aplicadas, o que ratifica seu status fundamental no currículo da Educação Básica e além.

- **Física (Termologia e Cinemática):** O escopo do Movimento Retilíneo Uniforme é a interface clássica. Não obstante, as transformações de escalas termométricas também gravitam em torno da proporcionalidade afim. A conversão de temperaturas medidas em graus Celsius ($C$) para a escala termodinâmica Fahrenheit ($F$) obedece rigorosamente a uma lei afim, ditada pela fórmula de interpolação: $F = \frac{9}{5}C + 32$. Constata-se que a temperatura em Fahrenheit é uma função do primeiro grau em relação à temperatura em Celsius, onde $1,8$ (ou $9/5$) funciona como a inclinação (coeficiente angular) e o termostato basal $32$ atua como a interseção no eixo das ordenadas.
- **Ciências Econômicas, Contábeis e Atuariais:** O ferramental da função polinomial do primeiro grau sustenta o tecido basal de modelagens em microeconomia, fornecendo as lentes analíticas para o estudo das equações primárias de depreciação contábil em linha reta de ativos fixos e maquinário industrial. No âmbito atuarial elementar e matemático financeiro (juros simples), o montante acumulado ao longo de um determinado prazo sob um regime simples é estritamente proporcional ao tempo decorrido acrescido do capital inicial, comportando-se analogamente a uma função afim do modelo $M(t) = (C \cdot i) \cdot t + C$, com inclinação equivalente aos juros e capital como termo independente.
- **Biologia (Dinâmica de Populações e Fisiologia):** Em ecossistemas rigidamente controlados com recursos abundantes e ausência completa de competição interespecífica predatória, projeções de crescimento de biomassa sob intervalos estritos, esporadicamente assumem contornos de taxas constantes em cenários idealizados de curto prazo, demandando equações afins para estimativas pontuais preliminares. Da mesma sorte, na biofísica, o decréscimo linear do fluxo sanguíneo em determinados capilares periféricos ao abrigo de hipotermia basal responde a aproximações matemáticas análogas em modelagens computadorizadas primárias.

## Resumo para Revisão

- A estrutura analítica canônica da função polinomial do primeiro grau, ou função afim, é rigorosamente configurada como $f(x) = ax + b$, com a restrição pétrea de que $a \neq 0$.
- O coeficiente $a$, cunhado como coeficiente angular, quantifica a taxa de variação intrínseca e determina a declividade da reta cartesiana. Um $a > 0$ prescreve uma função crescente e monotônica, enquanto $a < 0$ decreta o decréscimo global da função.
- O termo independente $b$, cognominado coeficiente linear, informa categoricamente a ordenada do ponto em que o contorno gráfico se cruza de forma inequívoca com o eixo $y$, no local exato $(0, b)$.
- O zero analítico da função afim é o ponto exclusivo onde a curva intercepta a horizontal cartesiana (eixo das abscissas), sendo determinado invariavelmente pelo cociente negativo $-\frac{b}{a}$.
- O estudo de sinal reparte a reta numérica real em duas porções contíguas com o ponto de corte no zero, balizando os interregnos temporais ou lineares onde as imagens assumem feições majoritariamente de valia positiva ou preminentemente valores de feições restritamente negativas, variando em concorrência com o sinal primordial adotado pelo valor basilar da constante $a$.
- Em se tratando do emprego contumaz do construto nas searas da economia para calcular funções de lucro $L(x) = R(x) - C(x)$, os valores associados à função devem se processar na moeda corrente referenciada no enunciado, tal como reais. Da mesma sorte, a modelagem física do MRU pela equação horária repousa na formatação elementar deste arquétipo matemático infalível.

---
## Referências

- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular* (BNCC). Brasília: MEC, 2018.
- IEZZI, Gelson; MURAKAMI, Carlos. *Fundamentos de Matemática Elementar: Conjuntos e Funções*. 9. ed. São Paulo: Atual, 2013.
- DANTE, Luiz Roberto. *Matemática: Contexto & Aplicações - Ensino Médio*. 3. ed. São Paulo: Ática, 2016.
- PAIVA, Manoel. *Matemática - Paiva*. 2. ed. São Paulo: Moderna, 2013.
- LIMA, Elon Lages et al. *A Matemática do Ensino Médio - Volume 1*. 10. ed. Rio de Janeiro: SBM, 2016.

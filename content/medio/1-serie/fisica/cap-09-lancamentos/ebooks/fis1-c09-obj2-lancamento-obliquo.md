---
série: "1ª Série do Ensino Médio"
disciplina: "Física"
unidade_temática: "Mecânica: Cinemática Vetorial e Bidimensional"
objeto_de_conhecimento: "Lançamento Oblíquo no Vácuo: Altura Máxima e Alcance"
habilidades: "EM13CNT101, EM13CNT301"
pré-requisitos: "fis1-c09-obj1-lancamento-horizontal.md, decomposição vetorial, trigonometria básica no triângulo retângulo"
nível_dificuldade: "Avançado"
tempo_estimado_de_leitura: "60 minutos"
status_de_revisao: "Homologado"
palavras_chave: ["lançamento oblíquo", "altura máxima", "alcance horizontal", "tempo de voo", "trajetória parabólica", "ângulos complementares", "cinemática bidimensional"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); Halliday, Resnick e Walker (2016); Ramalho, Ferraro e Soares (2014); Sears e Zemansky (2016); Tipler e Mosca (2009); Nussenzveig (2013)."
---

# Lançamento Oblíquo no Vácuo: Altura Máxima e Alcance

## Conceitos

O lançamento oblíquo no vácuo constitui a manifestação paradigmática da cinemática bidimensional na formação científica do Ensino Médio. Este fenômeno físico congrega, em um único arcabouço analítico, a geometria euclidiana, a decomposição vetorial ortogonal, o Movimento Retilíneo Uniforme (MRU) e o Movimento Retilíneo Uniformemente Variado (MUV). A investigação sistemática deste movimento permite superar a concepção intuitiva pré-galileana da dinâmica e capacita o estudante a compreender como forças conservativas modulam trajetórias curvas no plano cartesiano. Conforme estabelece a Base Nacional Comum Curricular (BNCC), o desenvolvimento dessa competência visa a capacitar o estudante a construir previsões quantitativas e modelos explicativos robustos sobre o movimento de corpos sob a ação da gravidade em contextos científicos, tecnológicos e cotidianos (Brasil, 2018, p. 548).

### 1. Evolução Histórica e o Princípio de Galileu

Antes da gênese da física moderna no século XVII, a compreensão sobre o disparo de projéteis era dominada pela mecânica aristotélica e pela posterior teoria do ímpeto, formulada na Idade Média por pensadores como João Filopono e Jean Buridan. Sob tal paradigma, supunha-se que um objeto lançado obliquamente no espaço era impelido em linha reta por uma virtude motriz impressa no ato do arremesso até que essa força intrínseca se esgotasse repentinamente, momento no qual o corpo sofreria uma transição descontínua e despencaria na vertical em direção ao centro da Terra.

Essa representação fragmentada foi refutada experimental e matematicamente por Galileu Galilei (1564-1642). Em sua obra *Discursos e Demonstrações Matemáticas em Torno de Duas Novas Ciências* (1638), Galileu postulou o **Princípio da Independência dos Movimentos Simultâneos**: quando um corpo executa um movimento composto no plano ou no espaço, cada um dos movimentos constituintes ocorre de maneira estritamente autônoma ao longo de sua respectiva coordenada ortogonal, exatamente como se os outros movimentos paralelos ou perpendiculares não existissem no mesmo intervalo temporal (Nussenzveig, 2013, p. 55).

A fundamentação física desse princípio repousa na ortogonalidade vetorial. No espaço bidimensional cartesiano ($xy$), uma grandeza vetorial (força resultante ou aceleração) que atua exclusivamente ao longo do eixo vertical não possui projeção sobre o eixo horizontal adjacente, dado que o produto escalar entre vetores ortogonais é nulo:

$$\vec{u} \cdot \vec{v} = |\vec{u}| |\vec{v}| \cos(90^\circ) = 0$$

Dessa forma, a atração gravitacional não possui faculdade mecânica de alterar a velocidade na componente horizontal, permitindo a separação analítica do movimento oblíquo em dois movimentos unidimensionais simultâneos acoplados unicamente pela variável escalar do tempo (Ramalho et al., 2014, p. 122).

### 2. Hipóteses Fundamentais e Condições de Contorno

Para formalizar o modelo clássico do lançamento oblíquo no Ensino Médio, adotam-se premissas ideais de contorno:

1. **Vácuo Físico (Ausência de Resistência do Ar):** Desprezam-se todas as forças dissipativas e aerodinâmicas, tais como o arrasto proporcional à velocidade e as forças de sustentação originadas pelo efeito Magnus decorrente de rotação.
2. **Campo Gravitacional Uniforme:** O vetor aceleração da gravidade $\vec{g}$ é tratado como rigorosamente constante em magnitude, direção e sentido ao longo de toda a extensão espacial do evento balístico. Convencionalmente, adota-se $\vec{g} = -g \hat{j}$, apontando sempre na vertical descendente.
3. **Referencial Inercial Plano:** A curvatura da superfície terrestre e os efeitos inerciais não inerciais da rotação do planeta (como a aceleração de Coriolis) são desconsiderados, premissa plenamente válida para escalas balísticas métricas e quilométricas de curto alcance.

Fixamos a origem do sistema cartesiano no ponto de lançamento: $(x_0, y_0) = (0, 0)$ no instante temporal inicial $t = 0$. O eixo horizontal $x$ é orientado no sentido do avanço do projétil (positivo para a direita), enquanto o eixo vertical $y$ é orientado com sentido positivo para cima.

### 3. Decomposição Vetorial da Velocidade Inicial

O projétil é arremessado a partir da origem com uma velocidade inicial representada pelo vetor $\vec{v}_0$, cujo módulo é $v_0$, formando um ângulo de elevação $\theta$ em relação à reta horizontal, pertencente ao intervalo aberto $0^\circ < \theta < 90^\circ$.

A decomposição trigonométrica desse vetor no triângulo retângulo de velocidades define as condições iniciais cinemáticas em cada eixo cartesiano:

$$v_{0x} = v_0 \cos\theta$$

$$v_{0y} = v_0 \operatorname{sen}\theta$$

Essas projeções estabelecem a partilha escalar da magnitude inicial: enquanto a componente $v_{0x}$ é responsável pelo deslocamento horizontal continuado, a componente $v_{0y}$ dita a ascensão vertical contra o campo gravitacional (Halliday; Resnick; Walker, 2016, p. 78).

### 4. Dinâmica e Cinemática do Eixo Horizontal: Movimento Retilíneo Uniforme (MRU)

Ao analisar as forças atuantes no projétil durante o seu voo no vácuo, constata-se a ausência completa de solicitações mecânicas na direção horizontal:

$$\sum F_x = 0$$

Conforme preconizado pela Primeira Lei de Newton (Princípio da Inércia), na ausência de força resultante na direção horizontal, a aceleração ao longo do eixo das abscissas é estritamente nula:

$$a_x = 0$$

Em consequência da nulidade da aceleração, a componente horizontal da velocidade permanece rigorosamente invariante durante todo o percurso temporal do projétil:

$$v_x(t) = v_{0x} = v_0 \cos\theta = \text{constante}$$

Integrando temporalmente a velocidade constante com a condição de contorno inicial $x(0) = 0$, obtemos a função horária da posição horizontal do projétil, característica do Movimento Retilíneo Uniforme:

$$x(t) = v_{0x} \cdot t = (v_0 \cos\theta) \cdot t$$

O deslocamento horizontal é, por conseguinte, estritamente proporcional ao tempo de voo decorrido (Sears et al., 2016, p. 86).

### 5. Dinâmica e Cinemática do Eixo Vertical: Movimento Retilíneo Uniformemente Variado (MUV)

Na direção vertical, a única interação mecânica existente durante o voo é a força peso exercida pelo campo gravitacional terrestre:

$$\sum F_y = - P = - m \cdot g$$

Pela Segunda Lei de Newton, a aceleração vetorial vertical experimentada pelo corpo de massa $m$ é independente de sua massa:

$$a_y = -g$$

O sinal negativo expressa a oposição vetorial entre a aceleração gravitacional (vertical descendente) e o sentido adotado como positivo para o eixo $y$ (vertical ascendente). O movimento na vertical configura, portanto, um Movimento Retilíneo Uniformemente Variado (MUV), subdividido em duas etapas cinemáticas consecutivas:

1. **Fase Ascendente (Subida):** A velocidade vertical possui sentido positivo ($v_y > 0$) e aceleração negativa ($a_y = -g$). Trata-se de um movimento retilíneo uniformemente retardado, no qual a magnitude da velocidade vertical diminui linearmente à taxa de $g$ metros por segundo a cada segundo transcorrido.
2. **Fase Descendente (Descida):** Após atingir o ápice, a velocidade vertical inverte seu sentido ($v_y < 0$), apontando na mesma orientação da aceleração gravitacional. Trata-se de um movimento retilíneo uniformemente acelerado.

A função horária da velocidade vertical é expressa por:

$$v_y(t) = v_{0y} - g \cdot t = (v_0 \operatorname{sen}\theta) - g \cdot t$$

A função horária da posição vertical (altitude) do projétil, considerando $y_0 = 0$, decorre da integração da velocidade:

$$y(t) = v_{0y} \cdot t - \frac{1}{2} g t^2 = (v_0 \operatorname{sen}\theta) \cdot t - \frac{1}{2} g t^2$$

Aplicando a relação cinemática de Torricelli para o eixo vertical, eliminamos o parâmetro temporal para relacionar a velocidade vertical instantânea com a variação de altitude $\Delta y = y - y_0$:

$$v_y^2 = v_{0y}^2 - 2 g \Delta y = (v_0 \operatorname{sen}\theta)^2 - 2 g y$$

Essa formulação permite calcular a componente vertical da velocidade em qualquer cota de elevação sem a necessidade de calcular previamente o instante de tempo (Tipler; Mosca, 2009, p. 92).

### 6. O Ápice da Trajetória e a Altura Máxima ($H_{\text{máx}}$)

O ápice da parábola corresponde ao ponto de máxima elevação vertical atingido pelo projétil durante o seu voo. O critério cinemático definidor desse ponto reside exclusivamente na componente vertical da velocidade: o projétil cessa sua ascensão vertical e prepara-se para iniciar a descida. Logo, a velocidade vertical no ápice anula-se momentaneamente:

$$v_y = 0$$

É vital ressaltar que a velocidade vetorial total do projétil **não é nula** no ponto mais alto. Como a componente horizontal $v_x$ é contínua e imutável no vácuo, o vetor velocidade total no ponto culminante é puramente horizontal:

$$\vec{v}_{\text{ápice}} = v_{0x} \hat{i} + 0 \hat{j} \implies |\vec{v}_{\text{ápice}}| = v_{0x} = v_0 \cos\theta$$

A velocidade escalar atinge, no ápice da trajetória, o seu valor mínimo absoluto em todo o voo balístico (Ramalho et al., 2014, p. 125).

#### 6.1. Tempo de Subida ($t_{\text{subida}}$)

O intervalo temporal necessário para que o projétil parta da origem e alcance o ápice é deduzido igualando a função horária da velocidade vertical a zero:

$$v_y(t_{\text{subida}}) = 0 \implies (v_0 \operatorname{sen}\theta) - g \cdot t_{\text{subida}} = 0$$

Isolando o termo temporal, obtemos a expressão matemática formal do tempo de subida:

$$t_{\text{subida}} = \frac{v_0 \operatorname{sen}\theta}{g} = \frac{v_{0y}}{g}$$

Observa-se que o tempo de subida depende estritamente da componente vertical da velocidade de lançamento e da intensidade do campo gravitacional, sendo totalmente independente da velocidade horizontal $v_{0x}$.

#### 6.2. Dedução da Altura Máxima ($H_{\text{máx}}$)

Podemos deduzir a altura máxima por dois caminhos algébricos complementares:

**Método 1: Substituição do tempo de subida na equação da posição vertical**

Substituindo $t = t_{\text{subida}} = \frac{v_0 \operatorname{sen}\theta}{g}$ na função horária da altitude $y(t)$:

$$H_{\text{máx}} = y(t_{\text{subida}}) = (v_0 \operatorname{sen}\theta) \cdot \left(\frac{v_0 \operatorname{sen}\theta}{g}\right) - \frac{1}{2} g \cdot \left(\frac{v_0 \operatorname{sen}\theta}{g}\right)^2$$

Multiplicando os termos:

$$H_{\text{máx}} = \frac{v_0^2 \operatorname{sen}^2\theta}{g} - \frac{1}{2} \frac{v_0^2 \operatorname{sen}^2\theta}{g}$$

Subtraindo as frações com denominador comum:

$$H_{\text{máx}} = \frac{v_0^2 \operatorname{sen}^2\theta}{2g} = \frac{v_{0y}^2}{2g}$$

**Método 2: Aplicação da Equação de Torricelli**

No ápice, fazendo $v_y = 0$ e $y = H_{\text{máx}}$ na equação de Torricelli:

$$0^2 = v_{0y}^2 - 2 g H_{\text{máx}} \implies 2 g H_{\text{máx}} = v_{0y}^2$$

Isolando $H_{\text{máx}}$:

$$H_{\text{máx}} = \frac{(v_0 \operatorname{sen}\theta)^2}{2g} = \frac{v_0^2 \operatorname{sen}^2\theta}{2g}$$

Ambos os métodos convergem rigorosamente para a mesma expressão clássica (Halliday; Resnick; Walker, 2016, p. 79).

### 7. Simetria Temporal e o Tempo Total de Voo ($t_{\text{voo}}$)

Para lançamentos balísticos em terreno horizontal plano, nos quais o corpo é disparado do solo ($y_0 = 0$) e retorna à mesma cota altimétrica de lançamento ($y_f = 0$), opera uma perfeita simetria temporal entre as etapas de subida e descida.

Impondo a condição de retorno ao solo na função horária da altitude:

$$y(t) = 0 \implies (v_0 \operatorname{sen}\theta) t - \frac{1}{2} g t^2 = 0$$

Fatorando o parâmetro temporal $t$:

$$t \cdot \left( v_0 \operatorname{sen}\theta - \frac{1}{2} g t \right) = 0$$

Essa equação quadrática fornece duas raízes físicas reais:
1. $t_1 = 0$: instante inicial do disparo a partir da origem do solo.
2. $t_2 = t_{\text{voo}}$: instante final em que o projétil atinge novamente o solo ao término de sua parábola.

Resolvendo o termo dentro dos parênteses para a raiz não nula:

$$v_0 \operatorname{sen}\theta - \frac{1}{2} g t_{\text{voo}} = 0 \implies \frac{1}{2} g t_{\text{voo}} = v_0 \operatorname{sen}\theta$$

$$t_{\text{voo}} = \frac{2 v_0 \operatorname{sen}\theta}{g} = 2 \cdot t_{\text{subida}}$$

Essa relação demonstra algebricamente que o tempo total de permanência do projétil no ar é exatamente o dobro do tempo despendido para alcançar o ápice. Em virtude da conservação da energia e da linearidade da aceleração no vácuo, o tempo de descida ($t_{\text{descida}}$) é rigorosamente idêntico ao tempo de subida ($t_{\text{subida}}$):

$$t_{\text{descida}} = t_{\text{voo}} - t_{\text{subida}} = \frac{v_0 \operatorname{sen}\theta}{g} = t_{\text{subida}}$$

### 8. Dedução Analítica do Alcance Horizontal ($A$)

O alcance horizontal ($A$) é definido como a distância escalar total percorrida pelo projétil ao longo do eixo $x$ desde o instante do lançamento até o momento do impacto na superfície horizontal de mesmo nível ($y = 0$).

Como o movimento horizontal desenvolve-se em regime de Movimento Retilíneo Uniforme com velocidade constante $v_{0x}$, o alcance é dado pelo produto da velocidade horizontal pelo tempo total de voo:

$$A = x(t_{\text{voo}}) = v_{0x} \cdot t_{\text{voo}}$$

Substituindo as expressões de $v_{0x} = v_0 \cos\theta$ e $t_{\text{voo}} = \frac{2 v_0 \operatorname{sen}\theta}{g}$:

$$A = (v_0 \cos\theta) \cdot \left( \frac{2 v_0 \operatorname{sen}\theta}{g} \right)$$

Reorganizando os termos multiplicativos no numerador:

$$A = \frac{v_0^2 \cdot (2 \operatorname{sen}\theta \cos\theta)}{g}$$

Recorremos agora à célebre identidade trigonométrica do arco duplo, que estabelece que o dobro do produto do seno pelo cosseno de um arco equivale ao seno do dobro desse arco:

$$2 \operatorname{sen}\theta \cos\theta = \operatorname{sen}(2\theta)$$

Substituindo essa identidade na fórmula do alcance horizontal, chegamos à equação fundamental do alcance balístico no vácuo:

$$A = \frac{v_0^2 \operatorname{sen}(2\theta)}{g}$$

Essa fórmula sintetiza de maneira notável o acoplamento dinâmico: o alcance depende quadraticamente da velocidade de lançamento $v_0$, inversamente da intensidade da gravidade local $g$ e senoidalmente do dobro do ângulo de elevação $\theta$ (Tipler; Mosca, 2009, p. 92).

### 9. Otimização do Alcance e Propriedade dos Ângulos Complementares

A relação funcional $A(\theta) = \frac{v_0^2 \operatorname{sen}(2\theta)}{g}$ encerra duas propriedades fundamentais da balística ideal:

#### 9.1. Alcance Horizontal Máximo ($A_{\text{máx}}$)

Para um projétil disparado com velocidade inicial de módulo fixo $v_0$ em um campo gravitacional $g$, o alcance varia unicamente em função do fator angular $\operatorname{sen}(2\theta)$. Como a função seno atinge seu valor máximo absoluto igual a $1$:

$$\operatorname{sen}(2\theta)_{\text{máx}} = 1$$

O argumento do seno que satisfaz esse máximo no primeiro quadrante é $90^\circ$:

$$2\theta = 90^\circ \implies \theta = 45^\circ$$

Conclui-se, portanto, que no vácuo e sobre terreno plano, o ângulo de lançamento que propicia o maior alcance horizontal possível é $\theta = 45^\circ$. O valor desse alcance máximo é dado por:

$$A_{\text{máx}} = \frac{v_0^2 \cdot 1}{g} = \frac{v_0^2}{g}$$

Podemos agora calcular a altura máxima correspondente a esse lançamento otimizado a $45^\circ$. Substituindo $\theta = 45^\circ$ na fórmula da altura máxima, sabendo que $\operatorname{sen}(45^\circ) = \frac{\sqrt{2}}{2}$ e $\operatorname{sen}^2(45^\circ) = \left(\frac{\sqrt{2}}{2}\right)^2 = \frac{2}{4} = \frac{1}{2}$:

$$H_{\text{máx}}(45^\circ) = \frac{v_0^2 \cdot \left(\frac{1}{2}\right)}{2g} = \frac{v_0^2}{4g}$$

Comparando a altura máxima obtida em $45^\circ$ com o alcance máximo $A_{\text{máx}} = \frac{v_0^2}{g}$, deduzimos uma célebre proporção geométrica da cinemática clássica:

$$H_{\text{máx}}(45^\circ) = \frac{1}{4} A_{\text{máx}} \iff A_{\text{máx}} = 4 \cdot H_{\text{máx}}(45^\circ)$$

Quando um projétil é lançado no ângulo ótimo de $45^\circ$ no vácuo, o alcance atingido é exatamente quatro vezes superior à altura máxima alcançada pelo objeto (Ramalho et al., 2014, p. 126).

#### 9.2. Alcance Idêntico para Ângulos Complementares

Dois ângulos são denominados complementares quando a sua soma totaliza $90^\circ$. Sejam dois ângulos de lançamento distintos $\theta_1$ e $\theta_2$ tais que:

$$\theta_2 = 90^\circ - \theta_1$$

Ao calcular o alcance para o primeiro ângulo $\theta_1$, temos:

$$A(\theta_1) = \frac{v_0^2 \operatorname{sen}(2\theta_1)}{g}$$

Calculando o alcance para o ângulo complementar $\theta_2$:

$$A(\theta_2) = \frac{v_0^2 \operatorname{sen}(2\theta_2)}{g} = \frac{v_0^2 \operatorname{sen}(2(90^\circ - \theta_1))}{g} = \frac{v_0^2 \operatorname{sen}(180^\circ - 2\theta_1)}{g}$$

Pelas identidades fundamentais da trigonometria da redução ao primeiro quadrante, o seno de arcos suplementares é rigorosamente idêntico:

$$\operatorname{sen}(180^\circ - \alpha) = \operatorname{sen}(\alpha)$$

Fazendo $\alpha = 2\theta_1$:

$$\operatorname{sen}(180^\circ - 2\theta_1) = \operatorname{sen}(2\theta_1)$$

Substituindo de volta na expressão do alcance de $\theta_2$:

$$A(\theta_2) = \frac{v_0^2 \operatorname{sen}(2\theta_1)}{g} = A(\theta_1)$$

Essa dedução demonstra que **dois lançamentos realizados com a mesma velocidade inicial $v_0$ atingem rigorosamente o mesmo alcance horizontal se os seus ângulos de elevação forem complementares** (por exemplo, disparos efetuados a $30^\circ$ e $60^\circ$, $15^\circ$ e $75^\circ$, ou $20^\circ$ e $70^\circ$).

Entretanto, as trajetórias associadas a esses ângulos complementares são nitidamente distintas:
- O lançamento com o ângulo superior ($\theta > 45^\circ$, como $60^\circ$) desenvolve uma trajetória verticalmente pronunciada (trajetória de tiro curvo), caracterizada por maior tempo de voo e altitude máxima mais elevada.
- O lançamento com o ângulo inferior ($\theta < 45^\circ$, como $30^\circ$) configura uma trajetória rasa e veloz (tiro tenso), que atinge o solo no mesmo ponto mas em um intervalo de tempo consideravelmente menor (Sears et al., 2016, p. 88).

### 10. A Equação da Trajetória Cartesiana: Parábola no Vácuo

Para determinar a geometria da curva descrita pelo projétil no plano $xy$, é necessário eliminar a variável temporal $t$ entre as duas equações paramétricas horárias.

A partir da função horária da posição horizontal:

$$x = (v_0 \cos\theta) t \implies t = \frac{x}{v_0 \cos\theta}$$

Substituindo essa expressão temporal na função horária da altitude vertical $y(t)$:

$$y = (v_0 \operatorname{sen}\theta) \cdot \left( \frac{x}{v_0 \cos\theta} \right) - \frac{1}{2} g \cdot \left( \frac{x}{v_0 \cos\theta} \right)^2$$

Simplificando o primeiro termo pela razão trigonométrica $\frac{\operatorname{sen}\theta}{\cos\theta} = \tan\theta$:

$$y(x) = (\tan\theta) \cdot x - \left( \frac{g}{2 v_0^2 \cos^2\theta} \right) \cdot x^2$$

Essa equação apresenta a estrutura clássica de uma função polinomial do 2º grau da forma:

$$y(x) = \alpha x - \beta x^2$$

Onde os coeficientes constantes são:

$$\alpha = \tan\theta \quad \text{e} \quad \beta = \frac{g}{2 v_0^2 \cos^2\theta} > 0$$

Como o coeficiente do termo quadrático ($-\beta$) é estritamente negativo, a equação descreve geometricamente uma **parábola com a concavidade voltada para baixo**, cujo vértice está localizado nas coordenadas cartesianas do ápice:

$$(x_v, y_v) = \left( \frac{A}{2}, H_{\text{máx}} \right)$$

Existe ainda uma elegante formulação fatorada da trajetória cartesiana expressa diretamente em termos do alcance horizontal $A$. Sabendo que $A = \frac{2 v_0^2 \operatorname{sen}\theta \cos\theta}{g}$, podemos colocar o termo $(\tan\theta) x$ em evidência na equação da trajetória:

$$y(x) = x \tan\theta \left( 1 - \frac{g x}{2 v_0^2 \cos^2\theta \tan\theta} \right)$$

Notando que $\cos^2\theta \tan\theta = \cos^2\theta \cdot \frac{\operatorname{sen}\theta}{\cos\theta} = \operatorname{sen}\theta \cos\theta$:

$$\frac{g}{2 v_0^2 \operatorname{sen}\theta \cos\theta} = \frac{1}{A}$$

Portanto, a trajetória pode ser escrita em sua forma compacta:

$$y(x) = x \tan\theta \left( 1 - \frac{x}{A} \right)$$

Essa formulação permite obter a altura $y$ em qualquer coordenada $x$ conhecendo-se apenas o ângulo inicial $\theta$ e o alcance total $A$ (Nussenzveig, 2013, p. 57).

### 11. O Vetor Velocidade Resultante e a Conservação da Energia Mecânica

Em qualquer instante de tempo $t$, o vetor velocidade instantânea $\vec{v}(t)$ é composto pela soma vetorial de suas componentes cartesianas ortogonais:

$$\vec{v}(t) = v_x(t) \hat{i} + v_y(t) \hat{j} = (v_0 \cos\theta) \hat{i} + (v_0 \operatorname{sen}\theta - gt) \hat{j}$$

O módulo do vetor velocidade em cada instante é calculado pelo Teorema de Pitágoras:

$$v(t) = |\vec{v}(t)| = \sqrt{v_x(t)^2 + v_y(t)^2} = \sqrt{(v_0 \cos\theta)^2 + (v_0 \operatorname{sen}\theta - gt)^2}$$

O ângulo instantâneo $\phi(t)$ que o vetor velocidade forma com a horizontal é dado pela função arco-tangente:

$$\tan\phi(t) = \frac{v_y(t)}{v_x(t)} = \frac{v_0 \operatorname{sen}\theta - gt}{v_0 \cos\theta}$$

Durante a subida, $\phi(t) > 0$; no ápice, $\phi = 0^\circ$ (vetor horizontal); durante a descida, $\phi(t) < 0$ (vetor inclinado para baixo).

No instante final de chegada ao solo nivelado ($t = t_{\text{voo}} = \frac{2 v_0 \operatorname{sen}\theta}{g}$):

$$v_x(t_{\text{voo}}) = v_0 \cos\theta$$

$$v_y(t_{\text{voo}}) = v_0 \operatorname{sen}\theta - g \left(\frac{2 v_0 \operatorname{sen}\theta}{g}\right) = - v_0 \operatorname{sen}\theta$$

O módulo da velocidade de aterrissagem no solo é dado por:

$$v_{\text{solo}} = \sqrt{(v_0 \cos\theta)^2 + (-v_0 \operatorname{sen}\theta)^2} = \sqrt{v_0^2 (\cos^2\theta + \operatorname{sen}^2\theta)} = v_0$$

A inclinação angular no impacto é $\tan\phi = \frac{-v_0 \operatorname{sen}\theta}{v_0 \cos\theta} = -\tan\theta \implies \phi = -\theta$. O projétil atinge o solo com a mesma velocidade escalar do lançamento e com o mesmo ângulo de inclinação em relação ao solo, porém apontando abaixo da horizontal.

Esse resultado é corroborado pelo Princípio da Conservação da Energia Mecânica. No vácuo, a única força que atua sobre a partícula é o peso, que é uma força estritamente conservativa. Assim, a energia mecânica total do sistema é constante:

$$E_m = E_c + E_p = \frac{1}{2} m v^2 + m g y = \text{constante}$$

No solo ($y = 0$), a energia potencial gravitacional é nula, de modo que toda a energia mecânica reside na energia cinética. Como a altitude inicial e a final são idênticas ($y_0 = y_f = 0$), a energia cinética final deve ser exatamente igual à inicial:

$$\frac{1}{2} m v_{\text{solo}}^2 = \frac{1}{2} m v_0^2 \implies v_{\text{solo}} = v_0$$

No ponto de altura máxima ($y = H_{\text{máx}}$), parte da energia cinética foi convertida em energia potencial gravitacional. Contudo, como $v_{\text{ápice}} = v_0 \cos\theta \ne 0$, a energia cinética no ápice não se anula, valendo $E_{c,\text{ápice}} = \frac{1}{2} m (v_0 \cos\theta)^2$ (Halliday; Resnick; Walker, 2016, p. 81).

---

## Exemplos (Na Prática)

### Exemplo 1: Estudo Balístico Completo de um Chute Esportivo

Um jogador de futebol desfere um chute contra uma bola no solo ($x_0 = 0, y_0 = 0$), imprimindo-lhe uma velocidade inicial de módulo $v_0 = 20\text{ m/s}$ sob um ângulo de elevação $\theta = 30^\circ$ em relação ao gramado horizontal. Adotando a aceleração da gravidade como $g = 10\text{ m/s}^2$ e desprezando o atrito com o ar, calcule:
a) As componentes horizontal e vertical da velocidade inicial;
b) O tempo de subida até o ápice e o tempo total de voo;
c) A altura máxima atingida pela bola;
d) O alcance horizontal do chute;
e) A velocidade vetorial e o módulo da velocidade da bola no ponto de altura máxima.

**Resolução Passo a Passo:**

**Passo 1: Decomposição vetorial trigonométrica da velocidade inicial**
Sabendo que para o ângulo de $30^\circ$ temos $\cos(30^\circ) = \frac{\sqrt{3}}{2} \approx 0,866$ e $\operatorname{sen}(30^\circ) = \frac{1}{2} = 0,5$:

$$v_{0x} = v_0 \cos(30^\circ) = 20 \cdot \frac{\sqrt{3}}{2} = 10\sqrt{3}\text{ m/s} \approx 17,32\text{ m/s}$$

$$v_{0y} = v_0 \operatorname{sen}(30^\circ) = 20 \cdot \frac{1}{2} = 10\text{ m/s}$$

**Passo 2: Determinação dos tempos de movimento**
O tempo despendido para alcançar o ápice ocorre quando a componente vertical da velocidade anula-se ($v_y = 0$):

$$t_{\text{subida}} = \frac{v_{0y}}{g} = \frac{10\text{ m/s}}{10\text{ m/s}^2} = 1,0\text{ s}$$

Como o gramado é perfeitamente plano e o ponto de aterrissagem situa-se no mesmo nível altimétrico de lançamento, o tempo total de permanência no ar é o dobro do tempo de ascensão:

$$t_{\text{voo}} = 2 \cdot t_{\text{subida}} = 2 \cdot 1,0\text{ s} = 2,0\text{ s}$$

**Passo 3: Cálculo da altura máxima ($H_{\text{máx}}$)**
Aplicando a equação deduzida para a altura máxima:

$$H_{\text{máx}} = \frac{v_{0y}^2}{2g} = \frac{(10\text{ m/s})^2}{2 \cdot 10\text{ m/s}^2} = \frac{100}{20} = 5,0\text{ metros}$$

Alternativamente, aplicando a equação horária da altitude no instante $t = 1,0\text{ s}$:

$$y(1,0) = v_{0y} \cdot (1,0) - \frac{1}{2} g (1,0)^2 = 10 \cdot 1,0 - 5 \cdot (1,0)^2 = 10 - 5 = 5,0\text{ metros}$$

**Passo 4: Cálculo do alcance horizontal ($A$)**
O alcance representa o deslocamento sobre o eixo $x$ percorrido no intervalo total de $2,0\text{ s}$:

$$A = v_{0x} \cdot t_{\text{voo}} = (10\sqrt{3}\text{ m/s}) \cdot 2,0\text{ s} = 20\sqrt{3}\text{ metros} \approx 34,64\text{ metros}$$

Verificando pela fórmula do arco duplo:

$$A = \frac{v_0^2 \operatorname{sen}(2 \cdot 30^\circ)}{g} = \frac{20^2 \cdot \operatorname{sen}(60^\circ)}{10} = \frac{400 \cdot \frac{\sqrt{3}}{2}}{10} = 40 \cdot \frac{\sqrt{3}}{2} = 20\sqrt{3}\text{ metros}$$

Os resultados coincidem com absoluta precisão.

**Passo 5: Análise cinemática no ponto mais alto**
No ápice da trajetória, a velocidade vertical é instantaneamente nula ($v_y = 0$). Contudo, o movimento na horizontal não cessa:

$$\vec{v}_{\text{ápice}} = v_{0x} \hat{i} = 10\sqrt{3} \hat{i}\text{ m/s}$$

$$|\vec{v}_{\text{ápice}}| = 10\sqrt{3}\text{ m/s} \approx 17,32\text{ m/s}$$

A bola atravessa o ponto de altitude culminante movendo-se horizontalmente a uma velocidade de $17,32\text{ m/s}$.

---

### Exemplo 2: Confronto Balístico de Disparos em Ângulos Complementares ($30^\circ$ e $60^\circ$)

Considere duas baterias de artilharia disparando projéteis idênticos a partir de um terreno plano no vácuo com uma mesma velocidade de saída $v_0 = 30\text{ m/s}$. A Bateria A dispara com ângulo de elevação $\theta_A = 30^\circ$, enquanto a Bateria B dispara com ângulo $\theta_B = 60^\circ$. Adote $g = 10\text{ m/s}^2$. Faça a comparação detalhada entre os alcances, tempos de voo e alturas máximas das duas trajetórias.

**Resolução Passo a Passo:**

**Passo 1: Propriedades trigonométricas fundamentais**
Para $\theta_A = 30^\circ$:
- $\cos(30^\circ) = \frac{\sqrt{3}}{2} \approx 0,866$; $\operatorname{sen}(30^\circ) = \frac{1}{2} = 0,5$.

Para $\theta_B = 60^\circ$:
- $\cos(60^\circ) = \frac{1}{2} = 0,5$; $\operatorname{sen}(60^\circ) = \frac{\sqrt{3}}{2} \approx 0,866$.

Notamos de imediato que $\theta_A + \theta_B = 30^\circ + 60^\circ = 90^\circ$, caracterizando dois ângulos estritamente complementares.

**Passo 2: Comparação dos alcances horizontais**
Aplicando a fórmula do alcance para a Bateria A:

$$A_A = \frac{v_0^2 \operatorname{sen}(2 \cdot 30^\circ)}{g} = \frac{30^2 \cdot \operatorname{sen}(60^\circ)}{10} = \frac{900 \cdot \frac{\sqrt{3}}{2}}{10} = 90 \cdot \frac{\sqrt{3}}{2} = 45\sqrt{3}\text{ m} \approx 77,94\text{ m}$$

Aplicando a fórmula do alcance para a Bateria B:

$$A_B = \frac{v_0^2 \operatorname{sen}(2 \cdot 60^\circ)}{g} = \frac{30^2 \cdot \operatorname{sen}(120^\circ)}{10}$$

Como $\operatorname{sen}(120^\circ) = \operatorname{sen}(180^\circ - 60^\circ) = \operatorname{sen}(60^\circ) = \frac{\sqrt{3}}{2}$:

$$A_B = \frac{900 \cdot \frac{\sqrt{3}}{2}}{10} = 45\sqrt{3}\text{ m} \approx 77,94\text{ m}$$

Constata-se matematicamente que $A_A = A_B = 45\sqrt{3}\text{ metros}$. Ambos os projéteis atingem rigorosamente o mesmo ponto no solo.

**Passo 3: Comparação dos tempos de voo**
Para o projétil da Bateria A:

$$t_{\text{voo}, A} = \frac{2 v_0 \operatorname{sen}(30^\circ)}{g} = \frac{2 \cdot 30 \cdot 0,5}{10} = \frac{30}{10} = 3,0\text{ segundos}$$

Para o projétil da Bateria B:

$$t_{\text{voo}, B} = \frac{2 v_0 \operatorname{sen}(60^\circ)}{g} = \frac{2 \cdot 30 \cdot \frac{\sqrt{3}}{2}}{10} = \frac{30\sqrt{3}}{10} = 3\sqrt{3}\text{ s} \approx 5,20\text{ segundos}$$

A razão entre os tempos de voo é:

$$\frac{t_{\text{voo}, B}}{t_{\text{voo}, A}} = \frac{3\sqrt{3}}{3} = \sqrt{3} \approx 1,732$$

O projétil disparado a $60^\circ$ permanece no ar durante um tempo cerca de $73\%$ superior ao projétil disparado a $30^\circ$.

**Passo 4: Comparação das alturas máximas**
Para a Bateria A:

$$H_{\text{máx}, A} = \frac{v_0^2 \operatorname{sen}^2(30^\circ)}{2g} = \frac{30^2 \cdot (0,5)^2}{2 \cdot 10} = \frac{900 \cdot 0,25}{20} = \frac{225}{20} = 11,25\text{ metros}$$

Para a Bateria B:

$$H_{\text{máx}, B} = \frac{v_0^2 \operatorname{sen}^2(60^\circ)}{2g} = \frac{30^2 \cdot \left(\frac{\sqrt{3}}{2}\right)^2}{2 \cdot 10} = \frac{900 \cdot \frac{3}{4}}{20} = \frac{675}{20} = 33,75\text{ metros}$$

A razão entre as alturas máximas atingidas é:

$$\frac{H_{\text{máx}, B}}{H_{\text{máx}, A}} = \frac{33,75}{11,25} = 3,0$$

O projétil de $60^\circ$ atinge uma altitude exatamente três vezes maior do que o projétil de $30^\circ$, revelando que ângulos complementares possuem o mesmo alcance, porém perfis geométricos e temporais de voo amplamente discrepantes.

---

### Exemplo 3: Lançamento em Ângulo Ótimo ($45^\circ$) e Validação da Relação $A = 4 H_{\text{máx}}$

Um canhão balístico de teste em laboratório dispara uma esfera a partir do piso com uma velocidade $v_0 = 40\text{ m/s}$ regulado no ângulo ótimo de elevação $\theta = 45^\circ$. Considere $g = 10\text{ m/s}^2$ e ausência de resistência do ar. Demonstre analítica e numericamente a relação geométrica entre o alcance horizontal obtido e a altura máxima atingida.

**Resolução Passo a Passo:**

**Passo 1: Valores trigonométricos para o ângulo de $45^\circ$**

$$\operatorname{sen}(45^\circ) = \frac{\sqrt{2}}{2} \quad \text{e} \quad \cos(45^\circ) = \frac{\sqrt{2}}{2}$$

$$\operatorname{sen}^2(45^\circ) = \left(\frac{\sqrt{2}}{2}\right)^2 = \frac{2}{4} = \frac{1}{2}$$

**Passo 2: Cálculo numérico do alcance máximo**

$$A = \frac{v_0^2 \operatorname{sen}(2 \cdot 45^\circ)}{g} = \frac{v_0^2 \operatorname{sen}(90^\circ)}{g} = \frac{v_0^2}{g}$$

Substituindo os valores numéricos:

$$A = \frac{40^2}{10} = \frac{1600}{10} = 160\text{ metros}$$

**Passo 3: Cálculo numérico da altura máxima atingida**

$$H_{\text{máx}} = \frac{v_0^2 \operatorname{sen}^2(45^\circ)}{2g} = \frac{40^2 \cdot \frac{1}{2}}{2 \cdot 10} = \frac{1600 \cdot 0,5}{20} = \frac{800}{20} = 40\text{ metros}$$

**Passo 4: Comparação das magnitudes**
Calculando a razão entre o alcance obtido e a altura máxima:

$$\frac{A}{H_{\text{máx}}} = \frac{160\text{ m}}{40\text{ m}} = 4$$

$$A = 4 \cdot H_{\text{máx}}$$

O alcance horizontal no ângulo ótimo de $45^\circ$ equivale exatamente ao quádruplo da altura máxima atingida. Esse princípio geométrico é invariante para qualquer velocidade $v_0$ e qualquer gravidade local $g$, desde que o movimento ocorra no vácuo entre cotas altimétricas niveladas.

---

### Exemplo 4: Reconstrução dos Parâmetros Iniciais a Partir de Medições de Radar

Durante um teste de balística forense em ambiente controlado, um sistema óptico de rastreamento registrou que um projétil disparado a partir do solo nivelado atingiu uma altura máxima $H_{\text{máx}} = 45\text{ metros}$ e um alcance horizontal total $A = 180\text{ metros}$. Supondo que a resistência do ar é desprezível e considerando a gravidade local como $g = 10\text{ m/s}^2$, determine:
a) O ângulo de disparo $\theta$ em relação ao solo;
b) O módulo da velocidade inicial de lançamento $v_0$.

**Resolução Passo a Passo:**

**Passo 1: Dedução da relação geral entre ângulo, altura máxima e alcance**
Partimos das expressões teóricas gerais de $H_{\text{máx}}$ e $A$:

$$H_{\text{máx}} = \frac{v_0^2 \operatorname{sen}^2\theta}{2g}$$

$$A = \frac{2 v_0^2 \operatorname{sen}\theta \cos\theta}{g}$$

Dividindo membro a membro a equação da altura máxima pela equação do alcance horizontal:

$$\frac{H_{\text{máx}}}{A} = \frac{\frac{v_0^2 \operatorname{sen}^2\theta}{2g}}{\frac{2 v_0^2 \operatorname{sen}\theta \cos\theta}{g}}$$

Simplificando os termos comuns $v_0^2$ e $g$:

$$\frac{H_{\text{máx}}}{A} = \frac{\operatorname{sen}^2\theta}{2} \cdot \frac{1}{2 \operatorname{sen}\theta \cos\theta} = \frac{\operatorname{sen}\theta}{4 \cos\theta} = \frac{\tan\theta}{4}$$

Multiplicando ambos os membros por $4$, deduzimos a notável relação direta:

$$\tan\theta = \frac{4 H_{\text{máx}}}{A}$$

Essa poderosa relação cinemática conecta o ângulo de inclinação de lançamento exclusivamente à razão entre a altura culminante e o alcance horizontal, independentemente da intensidade do campo gravitacional ou da massa do projétil.

**Passo 2: Determinação numérica do ângulo de lançamento $\theta$**
Substituindo os valores fornecidos pelas medições ($H_{\text{máx}} = 45\text{ m}$ e $A = 180\text{ m}$):

$$\tan\theta = \frac{4 \cdot 45}{180} = \frac{180}{180} = 1$$

Como $\tan\theta = 1$ no intervalo balístico $0^\circ < \theta < 90^\circ$:

$$\theta = \arctan(1) = 45^\circ$$

O disparo foi realizado exatamente no ângulo ótimo de $45^\circ$.

**Passo 3: Determinação do módulo da velocidade inicial $v_0$**
Sabendo que $\theta = 45^\circ$, podemos utilizar a expressão do alcance máximo:

$$A = \frac{v_0^2}{g} \implies v_0^2 = A \cdot g$$

Substituindo os dados:

$$v_0^2 = 180\text{ m} \cdot 10\text{ m/s}^2 = 1800\text{ m}^2/\text{s}^2$$

Extraindo a raiz quadrada:

$$v_0 = \sqrt{1800} = \sqrt{900 \cdot 2} = 30\sqrt{2}\text{ m/s} \approx 30 \cdot 1,414 = 42,42\text{ m/s}$$

O projétil foi disparado com velocidade inicial de aproximadamente $42,42\text{ m/s}$.

---

### Exemplo 5: Projétil Lançado em Direção a um Platô Elevado

Um dispositivo experimental posicionado no solo ($x_0 = 0, y_0 = 0$) arremessa um projétil com velocidade $v_0 = 25\text{ m/s}$ e ângulo de inclinação $\theta = 53^\circ$ (adote $\operatorname{sen}(53^\circ) = 0,8$ e $\cos(53^\circ) = 0,6$). A uma distância horizontal de $x = 30\text{ metros}$ da origem, localiza-se o início de um platô elevado cuja superfície horizontal situa-se a uma altura $h = 10\text{ metros}$ em relação ao solo. Adotando $g = 10\text{ m/s}^2$, determine:
a) A coordenada vertical $y$ do projétil no exato instante em que ele atinge a posição horizontal do platô ($x = 30\text{ m}$);
b) Se o projétil colide contra a parede vertical do platô ou se atinge o topo de sua superfície superior;
c) O vetor velocidade do projétil no instante em que sua coordenada horizontal é $x = 30\text{ m}$.

**Resolução Passo a Passo:**

**Passo 1: Decomposição das componentes da velocidade inicial**

$$v_{0x} = v_0 \cos(53^\circ) = 25 \cdot 0,6 = 15\text{ m/s}$$

$$v_{0y} = v_0 \operatorname{sen}(53^\circ) = 25 \cdot 0,8 = 20\text{ m/s}$$

**Passo 2: Cálculo do instante de tempo no qual $x = 30\text{ metros}$**
Como o movimento horizontal é uniforme:

$$x(t) = v_{0x} \cdot t \implies 30 = 15 \cdot t \implies t = \frac{30}{15} = 2,0\text{ segundos}$$

O projétil leva exatamente $2,0$ segundos para alcançar a linha horizontal de $30$ metros.

**Passo 3: Determinação da altitude vertical $y$ em $t = 2,0\text{ segundos}$**
Substituindo $t = 2,0\text{ s}$ na função horária da posição vertical:

$$y(2,0) = v_{0y} \cdot t - \frac{1}{2} g t^2 = 20 \cdot 2,0 - 5 \cdot (2,0)^2 = 40 - 5 \cdot 4 = 40 - 20 = 20\text{ metros}$$

Podemos corroborar essa cota vertical utilizando a equação da trajetória cartesiana:

$$y(x) = (\tan\theta) x - \frac{g}{2 v_0^2 \cos^2\theta} x^2$$

Com $\tan(53^\circ) = \frac{0,8}{0,6} = \frac{4}{3}$ e $2 v_0^2 \cos^2\theta = 2 \cdot (15)^2 = 450$:

$$y(30) = \frac{4}{3} \cdot 30 - \frac{10}{450} \cdot (30)^2 = 40 - \frac{1}{45} \cdot 900 = 40 - 20 = 20\text{ metros}$$

**Passo 4: Verificação da dinâmica de impacto**
A parede frontal do platô possui altura de $10$ metros. Como a coordenada vertical do projétil ao atingir a distância horizontal de $30$ metros é $y = 20$ metros, concluímos que $y > h$ ($20\text{ m} > 10\text{ m}$).
Portanto, o projétil sobrevoa livremente a borda frontal do platô com uma folga de $10$ metros acima da parede, aterrissando na superfície superior do relevo.

**Passo 5: Determinação do vetor velocidade em $x = 30\text{ metros}$**
No instante $t = 2,0\text{ s}$:
- A componente horizontal permanece invariante: $v_x(2,0) = 15\text{ m/s}$.
- A componente vertical é dada por:

$$v_y(2,0) = v_{0y} - g \cdot t = 20 - 10 \cdot 2,0 = 20 - 20 = 0\text{ m/s}$$

Esse resultado indica que o projétil atinge a borda de $x = 30\text{ metros}$ no ápice de sua trajetória ($v_y = 0$). O vetor velocidade no local é estritamente horizontal:

$$\vec{v} = 15 \hat{i}\text{ m/s}$$

$$|\vec{v}| = 15\text{ m/s}$$

---

## Erros Comuns

A tabela a seguir consolida os principais equívocos conceituais e operacionais identificados na aprendizagem do lançamento oblíquo, acompanhados da análise física corretiva:

| Padrão de Erro | Explicação | Raciocínio Corretivo |
|---|---|---|
| Afirmar que a velocidade do projétil é nula no ponto mais alto ($v = 0$). | Confundir o lançamento oblíquo com o lançamento vertical unidimensional puro. | No ápice da trajetória, apenas a componente vertical da velocidade anula-se ($v_y = 0$). A componente horizontal permanece ativa e constante ($v_x = v_0 \cos\theta$). Logo, a velocidade total é $v = v_x \ne 0$. |
| Assumir que a aceleração gravitacional é nula no topo da parábola. | Acreditar que a ausência momentânea de velocidade vertical implica ausência de aceleração. | A aceleração depende exclusivamente da força resultante aplicada. Como a força peso continua atuando de modo ininterrupto para baixo, a aceleração no topo permanece inalterada e igual a $\vec{g} = -g \hat{j}$. |
| Misturar grandezas horizontais e verticais em uma mesma equação escalar. | Tentar utilizar a velocidade horizontal $v_{0x}$ na equação horária vertical de Torricelli ou $v_{0y}$ no cálculo do alcance horizontal. | Pelo Princípio da Independência dos Movimentos de Galileu, o eixo $x$ é regido por MRU ($v_{0x}$, $a_x = 0$) e o eixo $y$ por MUV ($v_{0y}$, $a_y = -g$). As equações de cada eixo operam de forma isolada, acopladas apenas pelo tempo $t$. |
| Julgar que o ângulo de alcance máximo é sempre $45^\circ$, mesmo com desnível de terreno. | Generalizar indevidamente a condição de otimização derivada para solo perfeitamente nivelado ($y_0 = y_f$). | O ângulo de $45^\circ$ proporciona o alcance máximo exclusivamente quando o ponto de lançamento e o ponto de impacto encontram-se na mesma cota altimétrica. Se o alvo estiver abaixo do ponto de disparo ($y_f < y_0$), o ângulo ótimo torna-se inferior a $45^\circ$; se estiver acima ($y_f > y_0$), o ângulo ótimo supera $45^\circ$. |
| Acreditar que ângulos complementares possuem trajetórias idênticas com o mesmo tempo de voo e mesma altura. | Observar que ângulos complementares geram o mesmo alcance e extrapolar essa igualdade para as demais grandezas cinemáticas. | Ângulos complementares (como $30^\circ$ e $60^\circ$) geram o mesmo alcance horizontal em solo nivelado, mas suas curvas são distintas: o ângulo maior gera um tempo de voo muito mais longo e uma altura máxima consideravelmente superior (tiro curvo), enquanto o ângulo menor descreve uma trajetória rasa e veloz (tiro tenso). |
| Esquecer de converter o ângulo para radianos ao utilizar calculadoras ou errar o sinal da aceleração $g$. | Definir o eixo vertical positivo para cima e somar $+gt$ na velocidade vertical, gerando aceleração contínua para o alto. | Como o eixo $y$ foi orientado para cima e o vetor peso atrai o projétil para baixo, a aceleração é rigorosamente negativa ($a_y = -g$). As equações devem ser escritas com o sinal de subtração: $v_y = v_{0y} - gt$ e $y = v_{0y}t - \frac{1}{2}gt^2$. |

---

## Conexões Interdisciplinares

### 1. Balística Histórica, Fortificações e Revolução Científica
O estudo quantitativo das trajetórias balísticas operou como uma das forças motrizes mais contundentes para o colapso da física escolástica medieval e o nascimento da Revolução Científica moderna. Durante a Renascença, a artilharia com canhões de pólvora transformou os cercos militares na Europa. Engenheiros de guerra e mestres artilheiros dependiam de tabelas empíricas rudimentares para calcular a elevação das bombardas. Quando Galileu demonstrou matematicamente que o trajeto de uma bala de canhão no vácuo obedece a uma parábola exata governada pela independência de eixos perpendiculares, ele forneceu aos Estados modernos a capacidade de prever impactos com rigor geométrico. Essa conexão direta entre a formulação teórica de leis da natureza e suas aplicações bélicas catalisou a criação das primeiras academias científicas na Europa, como a *Royal Society* em Londres e a *Académie des Sciences* em Paris, reconfigurando os rumos geopolíticos mundiais.

### 2. Biomecânica dos Esportes e Aerodinâmica Real
Nas modalidades de atletismo, como o salto em distância, arremesso de peso, lançamento de dardo e lançamento de martelo, os atletas buscam maximizar o alcance horizontal de seus corpos ou implementos. Teoricamente, a cinemática elementar preconiza o ângulo de $45^\circ$ para o alcance máximo. Contudo, em competições reais, arremessadores de peso profissionais efetuam seus lançamentos em ângulos que variam tipicamente entre $34^\circ$ e $38^\circ$. Essa discrepância deve-se a dois fatores biomecânicos e físicos fundamentais: primeiro, o implemento é abandonado a partir da altura do ombro do atleta (cerca de $2,0$ metros acima do solo), de modo que $y_0 > 0$, o que desloca o ângulo matemático ótimo para valores abaixo de $45^\circ$; segundo, a anatomia dos músculos peitorais e deltoides da cintura escapular humana consegue gerar forças explosivas muito mais intensas ao empurrar na horizontal do que na vertical. Além disso, em esportes como futebol e beisebol, a rotação das bolas em contato com o ar gera o Efeito Magnus, produzindo forças de sustentação que alteram a trajetória parabólica e desviam o objeto das curvas puramente newtonianas do vácuo.

### 3. Geometria Analítica e o Foco das Seções Cônicas
A equação cartesiana do lançamento oblíquo conecta a física diretamente ao estudo das seções cônicas na Matemática. A parábola obtida ao eliminar o tempo das equações horárias possui propriedades geométricas notáveis exploradas na óptica e nas telecomunicações. Em uma curva parabólica ideal, qualquer raio incidente paralelo ao eixo de simetria é refletido diretamente em direção ao foco geométrico da figura. No estudo da balística, o conjunto de todas as trajetórias possíveis disparadas com uma mesma velocidade inicial $v_0$ em todas as direções angulares possíveis gera uma fronteira envoltória conhecida na matemática como a "parábola de segurança" de Torricelli. Essa curva delimitadora indica com precisão o espaço geométrico máximo que uma bateria antiaérea consegue cobrir com seus disparos, demonstrando como ferramentas algébricas do Ensino Médio fundamentam sistemas avançados de cálculo de área e defesa territorial.

### 4. Astronáutica e Gravitação em Outros Mundos
A dependência inversa do alcance balístico e da altura máxima em relação à gravidade ($A \propto \frac{1}{g}$ e $H_{\text{máx}} \propto \frac{1}{g}$) adquire relevância extraordinária na era da exploração espacial e da colonização interplanetária. Na Lua, onde a aceleração gravitacional local é de aproximadamente $g_{\text{Lua}} \approx 1,62\text{ m/s}^2$ (cerca de um sexto da gravidade terrestre), e onde há vácuo quase perfeito por ausência de atmosfera apreciável, um objeto lançado com a mesma velocidade e ângulo atinge uma altura máxima seis vezes maior e percorre um alcance seis vezes mais longo do que na Terra. Esse comportamento foi presenciado historicamente em 1971 durante a missão Apollo 14, quando o astronauta Alan Shepard golpeou uma bola de golfe na superfície lunar, observando-a voar em uma trajetória parabólica impecável e de comprimento incomensurável. Já em escalas globais na Terra, quando a velocidade inicial do projétil cresce a ponto de aproximar-se da velocidade orbital circular mínima (aproximadamente $7,9\text{ km/s}$), a curvatura da superfície terrestre não pode mais ser desprezada, e a trajetória parabólica do lançamento oblíquo converte-se em uma órbita elíptica fechada de Kepler em torno do planeta, interligando a cinemática básica à mecânica celeste.

---

## Resumo para Revisão

- **Princípio da Independência dos Movimentos de Galileu:** Os movimentos ao longo de eixos ortogonais perpendiculares ($x$ e $y$) desenvolvem-se de forma simultânea e mutuamente independente, acoplados exclusivamente pela variável temporal comum $t$.
- **Decomposição da Velocidade Inicial:**
  - Componente horizontal: $v_{0x} = v_0 \cos\theta$.
  - Componente vertical: $v_{0y} = v_0 \operatorname{sen}\theta$.
- **Cinemática no Eixo Horizontal ($x$):**
  - Resultante nula ($\sum F_x = 0$), logo aceleração nula ($a_x = 0$).
  - Movimento Retilíneo Uniforme (MRU): $v_x(t) = v_{0x} = v_0 \cos\theta = \text{constante}$.
  - Função horária da posição: $x(t) = (v_0 \cos\theta) \cdot t$.
- **Cinemática no Eixo Vertical ($y$, positivo para cima):**
  - Força resultante igual à força peso, logo aceleração vertical constante $a_y = -g$.
  - Movimento Retilíneo Uniformemente Variado (MUV).
  - Função horária da velocidade: $v_y(t) = v_0 \operatorname{sen}\theta - gt$.
  - Função horária da altitude: $y(t) = (v_0 \operatorname{sen}\theta) t - \frac{1}{2}gt^2$.
  - Equação de Torricelli: $v_y^2 = (v_0 \operatorname{sen}\theta)^2 - 2gy$.
- **Ponto de Altura Máxima (Ápice):**
  - Condição cinemática: velocidade vertical nula ($v_y = 0$).
  - Velocidade total do projétil no ápice **não é nula**: $\vec{v} = v_{0x} \hat{i} = v_0 \cos\theta \hat{i}$.
  - Tempo de subida: $t_{\text{subida}} = \frac{v_0 \operatorname{sen}\theta}{g}$.
  - Altura máxima: $H_{\text{máx}} = \frac{v_0^2 \operatorname{sen}^2\theta}{2g}$.
- **Simetria Temporal e Tempo Total de Voo:**
  - Em terreno plano nivelado ($y_0 = y_f = 0$): $t_{\text{descida}} = t_{\text{subida}}$.
  - Tempo total de voo: $t_{\text{voo}} = 2 \cdot t_{\text{subida}} = \frac{2 v_0 \operatorname{sen}\theta}{g}$.
- **Alcance Horizontal ($A$):**
  - Distância percorrida no tempo total de voo: $A = v_{0x} \cdot t_{\text{voo}} = \frac{v_0^2 (2 \operatorname{sen}\theta \cos\theta)}{g}$.
  - Pela identidade do arco duplo ($2 \operatorname{sen}\theta \cos\theta = \operatorname{sen}(2\theta)$): $A = \frac{v_0^2 \operatorname{sen}(2\theta)}{g}$.
- **Propriedades Notáveis do Alcance:**
  - **Alcance Máximo:** obtido para o ângulo $\theta = 45^\circ$, valendo $A_{\text{máx}} = \frac{v_0^2}{g}$.
  - **Proporção em $45^\circ$:** $A_{\text{máx}} = 4 \cdot H_{\text{máx}}(45^\circ)$.
  - **Ângulos Complementares:** dois ângulos que somam $90^\circ$ ($\theta$ e $90^\circ - \theta$) geram rigorosamente o mesmo alcance horizontal para uma mesma velocidade inicial $v_0$.
- **Equação da Trajetória:**
  - Forma canônica: $y(x) = (\tan\theta) x - \left(\frac{g}{2 v_0^2 \cos^2\theta}\right) x^2$ (parábola com concavidade voltada para baixo).
  - Forma fatorada: $y(x) = x \tan\theta \left(1 - \frac{x}{A}\right)$.
- **Próximo tópico do escopo curricular:**
  - [fis1-c10-obj1-movimento-circular-uniforme.md]

---

## Referências

- BRASIL. Ministério da Educação. Base Nacional Comum Curricular: Educação é a Base. Brasília: MEC/SEB, 2018.
- HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. Fundamentos de Física: Mecânica. v. 1. 10. ed. Rio de Janeiro: LTC, 2016.
- NUSSENZVEIG, Herch Moysés. Curso de Física Básica: 1 - Mecânica. 5. ed. São Paulo: Edgard Blücher, 2013.
- RAMALHO, Francisco Júnior; FERRARO, Nicolau Gilberto; SOARES, Paulo Antônio de Toledo. Os Fundamentos da Física: Mecânica. v. 1. 10. ed. São Paulo: Moderna, 2014.
- SEARS, Francis Weston; ZEMANSKY, Mark Waldo; YOUNG, Hugh D.; FREEDMAN, Roger A. Física I: Mecânica. 14. ed. São Paulo: Pearson Education do Brasil, 2016.
- TIPLER, Paul Allen; MOSCA, Gene. Física para Cientistas e Engenheiros: Mecânica, Oscilações e Ondas, Termodinâmica. v. 1. 6. ed. Rio de Janeiro: LTC, 2009.

---

> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`[objeto-de-conhecimento]-exercicios.md`) utilizando a skill **Exercise Creator**.

---
série: "1ª Série do Ensino Médio"
disciplina: "Física"
unidade_temática: "Mecânica: Cinemática Vetorial e Bidimensional"
objeto_de_conhecimento: "Lançamento Horizontal no Vácuo: Princípio de Galileu"
habilidades: "EM13CNT101"
pré-requisitos: "fis1-c08-obj1-mru, fis1-c08-obj2-mruv, vetores básicos"
nível_dificuldade: "Intermediário"
tempo_estimado_de_leitura: "50 minutos"
status_de_revisao: "Homologado"
palavras_chave: ["lançamento horizontal", "cinemática bidimensional", "princípio de galileu", "independência dos movimentos", "tempo de queda", "alcance horizontal", "trajetória parabólica"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); Halliday, Resnick e Walker (2016); Ramalho, Ferraro e Soares (2014); Sears e Zemansky (2016); Tipler e Mosca (2009); Nussenzveig (2013)."
---

# Lançamento Horizontal no Vácuo: Princípio de Galileu

## Conceitos

O lançamento horizontal no vácuo representa o modelo canônico da cinemática bidimensional no Ensino Médio, constituindo a porta de entrada para a compreensão de movimentos compostos no plano cartesiano. Esse estudo transcende o mero algebrismo escolar: ele marca a transição epistemológica fundamental entre a física intuitiva de matriz aristotélica e a física experimental e quantitativa moderna inaugurada por Galileu Galilei (1564-1642). Em conformidade com as diretrizes da Base Nacional Comum Curricular para as Ciências da Natureza, o domínio deste tópico capacita o estudante a analisar e prever transformações do movimento e a construir modelos descritivos robustos para fenômenos do mundo natural e tecnológico (Brasil, 2018, p. 548).

### 1. O Princípio da Independência dos Movimentos Simultâneos de Galileu

Durante quase dois milênios, o pensamento ocidental esteve sob a influência da teoria do ímpeto e da física de Aristóteles, segundo a qual um projétil necessitaria de uma força motriz contínua para manter seu movimento e não poderia vivenciar duas tendências motrizes divergentes sem que uma interferisse na outra. Acreditava-se, por exemplo, que um corpo disparado horizontalmente viajaria em linha reta até esgotar seu impulso intrínseco, momento em que despencaria verticalmente em direção ao centro da Terra.

Galileu desmantelou essa concepção em sua obra seminal *Discursos e Demonstrações Matemáticas em Torno de Duas Novas Ciências* (1638). Ele estabeleceu o que a literatura contemporânea denomina **Princípio da Independência dos Movimentos Simultâneos**: quando um corpo executa um movimento composto no espaço tridimensional ou bidimensional, cada um dos movimentos componentes desenvolve-se de maneira estritamente autônoma, transcorrendo em cada eixo ortogonal como se os demais movimentos coexistentes não existissem no mesmo referencial temporal (Nussenzveig, 2013, p. 52).

A chave analítica desse princípio repousa na geometria vetorial ortogonal. Ao escolhermos um sistema de eixos perpendiculares entre si (o plano $xy$), uma grandeza vetorial (força, aceleração ou velocidade) que atua exclusivamente ao longo de uma direção não possui nenhuma projeção ou componente na direção ortogonal contígua, visto que o produto escalar entre vetores ortogonais é nulo:

$$\vec{u} \cdot \vec{v} = |\vec{u}| |\vec{v}| \cos(90^\circ) = 0$$

Dessa forma, qualquer ação física restrita à direção vertical não tem a faculdade de acelerar, retardar ou alterar de qualquer maneira o deslocamento que se processa na direção horizontal, e vice-versa.

### 2. Condições de Contorno e Hipóteses do Modelo Ideal

Para que a formulação analítica seja desenvolvida com rigor sem recorrer a equações diferenciais dissipativas de cálculo avançado, adotam-se as seguintes hipóteses físicas fundamentais:

1. **Ausência de Resistência do Ar (Movimento no Vácuo):** Desprezam-se quaisquer forças de arrasto hidrodinâmico ou empuxo atmosférico exercidas pelo fluido gasoso sobre o corpo em trânsito.
2. **Campo Gravitacional Uniforme:** Considera-se que a aceleração da gravidade local, representada pelo vetor $\vec{g}$, é perfeitamente homogênea e constante em magnitude, direção e sentido em todos os pontos do percurso analisado. O vetor $\vec{g}$ aponta sempre verticalmente para baixo.
3. **Referencial Inercial Plano:** A curvatura do globo terrestre e a rotação planetária (efeitos de Coriolis) são desprezadas, premissa inteiramente válida para trajetórias balísticas de alcance curto ou intermediário.

Fixamos a origem do sistema de coordenadas cartesianas $(x_0, y_0) = (0, 0)$ no ponto exato onde o objeto abandona o suporte de sustentação e inicia seu voo livre. O eixo horizontal $x$ é orientado no sentido do lançamento inicial (positivo para a direita), enquanto o eixo vertical $y$ é convencionado como positivo voltado para baixo. Essa convenção simplifica a notação algébrica, pois o movimento vertical é exclusivamente descendente, fazendo com que tanto o deslocamento vertical quanto a aceleração gravitacional assumam sinais positivos.

No instante inicial $t = 0$:
- Posições iniciais: $x_0 = 0$ e $y_0 = 0$;
- Vetor velocidade inicial: $\vec{v}_0 = v_{0x} \hat{i} + v_{0y} \hat{j}$.

Dado que o lançamento é rigorosamente horizontal, a componente de velocidade vertical inicial é estritamente nula:

$$v_{0x} = v_0 \quad \text{e} \quad v_{0y} = 0$$

### 3. Análise do Eixo Horizontal: Movimento Retilíneo Uniforme (MRU)

Ao analisar a projeção do projétil sobre o eixo das abscissas (direção horizontal), constata-se a ausência absoluta de forças atuantes sob a premissa do vácuo:

$$\sum F_x = 0$$

De acordo com a Primeira Lei de Newton (Princípio da Inércia), na ausência de forças resultantes, a aceleração na direção horizontal é nula:

$$a_x = 0$$

Isso implica que a velocidade horizontal não sofre qualquer variação com o passar do tempo. A velocidade horizontal instantânea $v_x(t)$ permanece idêntica à velocidade de lançamento $v_0$ durante toda a duração da trajetória (Ramalho et al., 2014, p. 115):

$$v_x(t) = v_0 = \text{constante}$$

A integração cinemática elementar dessa velocidade constante fornece a função horária da posição horizontal:

$$x(t) = x_0 + v_x \cdot t$$

Como $x_0 = 0$ e $v_x = v_0$, temos:

$$x(t) = v_0 \cdot t$$

Portanto, a distância horizontal percorrida cresce de maneira estritamente linear com o tempo de voo. A cada segundo transcorrido, o objeto avança exatamente $v_0$ metros para a frente, independentemente da altura em que se encontre.

### 4. Análise do Eixo Vertical: Queda Livre em Movimento Uniformemente Variado (MUV)

No eixo das ordenadas (direção vertical), a única força em atuação é a força gravitacional (força peso):

$$\sum F_y = P = m \cdot g$$

Aplicando a Segunda Lei de Newton ($F_y = m \cdot a_y$), a massa inercial simplifica-se com a massa gravitacional:

$$m \cdot a_y = m \cdot g \implies a_y = g$$

Assim, o objeto experimenta uma aceleração vertical constante e positiva, orientada para baixo. Uma vez que o lançamento é puramente horizontal, a velocidade inicial vertical é nula ($v_{0y} = 0$). O comportamento cinemático ao longo do eixo vertical é, portanto, indistinguível daquele apresentado por um corpo abandonado a partir do repouso em queda livre pura (Sears et al., 2016, p. 82).

A função horária da velocidade vertical instantânea no MUV é dada por:

$$v_y(t) = v_{0y} + a_y \cdot t$$

Substituindo $v_{0y} = 0$ e $a_y = g$:

$$v_y(t) = g \cdot t$$

A velocidade vertical cresce proporcionalmente ao tempo transcorrido, adquirindo magnitudes crescentes para baixo. A função horária da posição vertical (distância vertical percorrida a partir do ponto de lançamento) assume a forma:

$$y(t) = y_0 + v_{0y} \cdot t + \frac{1}{2} a_y \cdot t^2$$

Substituindo $y_0 = 0$, $v_{0y} = 0$ e $a_y = g$:

$$y(t) = \frac{1}{2} g t^2$$

Quando o tempo de percurso não é explicitamente fornecido no problema, pode-se relacionar a velocidade vertical diretamente ao desnível percorrido $y$ aplicando a clássica Equação de Torricelli:

$$v_y^2 = v_{0y}^2 + 2 g y$$

Como $v_{0y} = 0$, obtém-se:

$$v_y = \sqrt{2 g y}$$

Essa relação demonstra que a velocidade de queda vertical em um dado nível depende unicamente da aceleração da gravidade e da distância vertical que o corpo já despencou, permanecendo imune ao valor da velocidade horizontal inicial $v_0$.

### 5. Tempo de Queda e o Notável Isocronismo Galileano

Considere que o projétil seja lançado de uma altura $h$ em relação ao solo horizontal. O instante de término do movimento ocorre no momento exato em que a coordenada vertical do corpo atinge a cota do chão, ou seja, quando $y(t) = h$.

Substituindo $y = h$ na função horária da posição vertical:

$$h = \frac{1}{2} g t_{\text{queda}}^2$$

Isolando algebricamente a grandeza $t_{\text{queda}}$:

$$t_{\text{queda}}^2 = \frac{2h}{g} \implies t_{\text{queda}} = \sqrt{\frac{2h}{g}}$$

Essa dedução revela uma das conclusões mais célebres e contraintuitivas da física clássica: **o tempo de queda de um corpo em lançamento horizontal no vácuo depende estritamente da altura $h$ de lançamento e da aceleração da gravidade $g$, sendo inteiramente independente da velocidade horizontal $v_0$ e da massa $m$ do objeto** (Halliday; Resnick; Walker, 2016, p. 74).

Esse fenômeno é denominado isocronismo da queda livre. Se dispararmos horizontalmente um projétil a $1000\text{ m/s}$ do topo de um rochedo e, simultaneamente, abandonarmos do repouso uma pequena pedra da mesma altura, ambos os corpos atingirão o solo no mesmo instante exato. Embora o projétil atinja o solo a quilômetros de distância e a pedra caia verticalmente ao pé do penhasco, ambos cruzam a superfície no mesmo intervalo de tempo $\sqrt{2h/g}$. O movimento horizontal não atrasa, não antecipa e não altera em nenhum milésimo de segundo a aceleração vertical da gravidade.

### 6. Alcance Horizontal ($A$)

O alcance horizontal, representado pela letra $A$, corresponde à distância horizontal total percorrida pelo projétil desde a coordenada de disparo ($x = 0$) até o ponto de impacto com o solo ($x = A$), medido na projeção do plano do piso.

Como o movimento no eixo $x$ é uniforme, o alcance é obtido avaliando a função horária horizontal no instante final $t = t_{\text{queda}}$:

$$A = x(t_{\text{queda}}) = v_0 \cdot t_{\text{queda}}$$

Substituindo a expressão analítica do tempo de queda deduzida anteriormente:

$$A = v_0 \cdot \sqrt{\frac{2h}{g}}$$

A partir dessa expressão, deduzem-se relações de proporcionalidade fundamentais:
- O alcance horizontal é diretamente proporcional à velocidade inicial de lançamento $v_0$. Se a velocidade horizontal for duplicada mantendo-se a altura inalterada, o alcance também dobrará: $A' = 2 A$.
- O alcance horizontal é proporcional à raiz quadrada da altura de lançamento $\sqrt{h}$. Portanto, para duplicar o alcance mantendo $v_0$ fixo, é imperativo quadruplicar a altura de lançamento ($h' = 4h$), uma vez que $\sqrt{4h} = 2\sqrt{h}$. Duplicar apenas a altura resultará em um acréscimo de alcance por um fator de $\sqrt{2} \approx 1,414$ (aumento de aproximadamente 41,4%).

### 7. Dedução da Equação da Trajetória Parabólica

A trajetória de uma partícula no espaço é a curva geométrica traçada por suas posições sucessivas. Para demonstrar algebricamente que o lançamento no vácuo gera uma parábola, deve-se expressar a coordenada vertical $y$ como uma função explícita da coordenada horizontal $x$, eliminando o parâmetro tempo $t$ das equações horárias (Tipler; Mosca, 2009, p. 88).

Partindo da função horária da posição horizontal:

$$x = v_0 \cdot t \implies t = \frac{x}{v_0}$$

Substituindo essa expressão temporal na função horária da posição vertical $y(t) = \frac{1}{2} g t^2$:

$$y = \frac{1}{2} g \left(\frac{x}{v_0}\right)^2$$

Expandindo o termo quadrático:

$$y(x) = \left(\frac{g}{2 v_0^2}\right) \cdot x^2$$

Definindo a constante geométrica positiva $k = \frac{g}{2 v_0^2}$, a equação assume a forma canônica:

$$y = k \cdot x^2$$

Essa é inequivocamente a equação analítica de uma parábola com vértice localizado na origem $(0,0)$ e eixo de simetria coincidente com o eixo vertical das ordenadas. No nosso sistema de coordenadas com $y$ orientado para baixo, os ramos da parábola desenvolvem-se para baixo conforme $x$ avança.

A magnitude da constante $k$ determina a abertura da curva parabólica:
- Quanto maior for a velocidade inicial $v_0$, menor será o valor de $k$, resultando em uma parábola mais "aberta" ou achatada, na qual o corpo percorre grandes extensões horizontais antes de sofrer quedas verticais acentuadas.
- Inversamente, quanto menor for $v_0$, maior será $k$, tornando a parábola estreita e fazendo com que a trajetória se curve abruptamente em direção ao chão.

### 8. Vetor Velocidade Instantânea e Ângulo de Impacto

Em qualquer instante $t$ do voo, a velocidade vetorial da partícula $\vec{v}(t)$ é dada pela soma vetorial de suas componentes ortogonais:

$$\vec{v}(t) = \vec{v}_x(t) + \vec{v}_y(t) = v_0 \hat{i} + (g t) \hat{j}$$

O vetor velocidade instantânea é sempre tangente à curva parabólica descrita pela trajetória. Por constituírem vetores perpendiculares entre si, o módulo (intensidade) da velocidade resultante em qualquer instante é calculado mediante o Teorema de Pitágoras:

$$v(t) = |\vec{v}(t)| = \sqrt{v_x^2 + v_y(t)^2} = \sqrt{v_0^2 + (g t)^2}$$

A orientação do vetor velocidade em relação à linha horizontal é caracterizada pelo ângulo $\theta(t)$. Analisando o triângulo retângulo formado pelas componentes de velocidade, temos:

$$\tan(\theta) = \frac{v_y(t)}{v_x} = \frac{g t}{v_0}$$

No ponto inicial ($t = 0$), $v_y = 0$, o que resulta em $\tan(\theta) = 0 \implies \theta = 0^\circ$, confirmando que a velocidade é perfeitamente horizontal. À medida que o tempo avança, a componente vertical $v_y = g t$ cresce continuamente, enquanto $v_x = v_0$ permanece estática. Em consequência, a razão $\frac{v_y}{v_x}$ cresce sem cessar, fazendo o vetor velocidade inclinar-se cada vez mais acentuadamente em direção ao solo, aproximando-se assintoticamente de $90^\circ$.

No momento do impacto com o solo ($t = t_{\text{queda}}$ e $y = h$), a componente vertical é dada por $v_y = \sqrt{2gh}$. O módulo da velocidade final de impacto $v_{\text{impacto}}$ é expresso por:

$$v_{\text{impacto}} = \sqrt{v_0^2 + (\sqrt{2gh})^2} = \sqrt{v_0^2 + 2gh}$$

O ângulo final de impacto $\theta_{\text{impacto}}$ é determinado por:

$$\theta_{\text{impacto}} = \arctan\left(\frac{\sqrt{2gh}}{v_0}\right)$$

### 9. Perspectiva Energética Complementar: Conservação da Energia Mecânica

Uma abordagem analítica paralela de notável elegância decorre do Princípio da Conservação da Energia Mecânica. No modelo de movimento no vácuo, a única força que realiza trabalho sobre o projétil é a força peso, a qual constitui uma força conservativa. As forças dissipativas (como atrito e resistência do ar) são nulas por premissa. Por conseguinte, a energia mecânica total $E_m$ do sistema projétil-Terra permanece rigorosamente constante ao longo de toda a trajetória parabólica (Halliday; Resnick; Walker, 2016, p. 162).

A energia mecânica em qualquer ponto é a soma da energia cinética $E_c$ com a energia potencial gravitacional $E_p$:

$$E_m = E_c + E_p = \frac{1}{2} m v^2 + m g H_{\text{ref}}$$

Adotando o solo horizontal como plano de referência para o qual a energia potencial gravitacional é convencionada como nula ($H_{\text{ref}} = 0$):

1. **No Ponto de Lançamento (topo, altura $h$):**
   O objeto possui velocidade escalar inicial $v_0$ e encontra-se à altitude $h$. A energia mecânica inicial é:
   $$E_{m, \text{inicial}} = \frac{1}{2} m v_0^2 + m g h$$

2. **No Ponto de Impacto (solo, altura zero):**
   Ao atingir o chão, toda a energia potencial gravitacional foi convertida em energia cinética. Sendo $v$ a velocidade final de impacto:
   $$E_{m, \text{final}} = \frac{1}{2} m v^2 + 0$$

Igualando a energia mecânica inicial à final:

$$\frac{1}{2} m v_0^2 + m g h = \frac{1}{2} m v^2$$

Cancelando a massa $m$ em ambos os membros da igualdade e multiplicando a equação por 2:

$$v_0^2 + 2 g h = v^2 \implies v = \sqrt{v_0^2 + 2 g h}$$

Essa dedução escalar fornece exatamente a mesma velocidade de impacto calculada pela composição vetorial cinemática de Galileu. O método energético evidencia que a velocidade final depende única e exclusivamente da velocidade inicial e da altura total percorrida, reafirmando que o caminho geométrico percorrido não altera a energia cinética final em sistemas conservativos.

---

## Exemplos (Na Prática)

### Exemplo 1: Esfera Abandonando uma Bancada de Laboratório

Uma esfera de aço rola sobre uma bancada horizontal perfeitamente plana e polida com velocidade constante de $3,0\text{ m/s}$. Ao atingir a borda da bancada, a esfera descola-se do móvel e cai livremente no ar até atingir o piso do laboratório, situado a uma altura vertical de $1,25\text{ m}$ abaixo do tampo. Considerando a aceleração da gravidade local como $g = 10\text{ m/s}^2$ e desprezando os efeitos de resistência do ar:
a) Determine o tempo de queda da esfera até atingir o solo.
b) Calcule o alcance horizontal, medido a partir da projeção vertical da borda da mesa.
c) Determine as componentes horizontal e vertical da velocidade no instante do impacto.
d) Calcule o módulo do vetor velocidade final da esfera ao colidir com o chão.

**Resolução Passo a Passo:**

- **Passo 1: Identificação dos dados fornecidos e condições iniciais.**
  - Velocidade inicial horizontal: $v_0 = v_{0x} = 3,0\text{ m/s}$;
  - Velocidade inicial vertical: $v_{0y} = 0$;
  - Altura da queda: $h = 1,25\text{ m}$;
  - Aceleração da gravidade: $g = 10\text{ m/s}^2$.

- **Passo 2: Cálculo do tempo de queda (item a).**
  No eixo vertical, o movimento é uma queda livre a partir do repouso regida por $h = \frac{1}{2} g t^2$.
  Substituindo os valores numéricos:
  $$1,25 = \frac{1}{2} \cdot 10 \cdot t_{\text{queda}}^2$$
  $$1,25 = 5 \cdot t_{\text{queda}}^2 \implies t_{\text{queda}}^2 = \frac{1,25}{5} = 0,25$$
  $$t_{\text{queda}} = \sqrt{0,25} = 0,5\text{ s}$$
  A esfera permanece no ar por exatamente meio segundo.

- **Passo 3: Cálculo do alcance horizontal (item b).**
  No eixo horizontal, a esfera executa um movimento uniforme com $x(t) = v_0 \cdot t$.
  Substituindo o tempo de queda encontrado:
  $$A = v_0 \cdot t_{\text{queda}} = 3,0 \cdot 0,5 = 1,5\text{ m}$$
  A esfera atinge o piso a uma distância horizontal de $1,5\text{ metro}$ da linha de prumo da borda da mesa.

- **Passo 4: Cálculo das componentes da velocidade de impacto (item c).**
  - Componente horizontal: permanece inalterada em relação ao lançamento:
    $$v_x = v_0 = 3,0\text{ m/s}$$
  - Componente vertical: aumenta linearmente com a aceleração da gravidade:
    $$v_y = g \cdot t_{\text{queda}} = 10 \cdot 0,5 = 5,0\text{ m/s}$$
    *(Verificação via Torricelli: $v_y = \sqrt{2 g h} = \sqrt{2 \cdot 10 \cdot 1,25} = \sqrt{25} = 5,0\text{ m/s}$).*

- **Passo 5: Cálculo do módulo da velocidade final (item d).**
  Aplicando o Teorema de Pitágoras sobre as componentes ortogonais:
  $$v = \sqrt{v_x^2 + v_y^2} = \sqrt{(3,0)^2 + (5,0)^2} = \sqrt{9 + 25} = \sqrt{34} \approx 5,83\text{ m/s}$$
  A esfera colide com o solo com uma velocidade resultante de intensidade aproximada de $5,83\text{ m/s}$.

---

### Exemplo 2: Lançamento de Carga Humanitária por Aeronave em Voo Rasante

Um avião cargueiro de ajuda humanitária realiza um voo retilíneo perfeitamente horizontal a uma altitude constante de $720\text{ m}$ em relação a uma planície desértica, deslocando-se com uma velocidade contínua de $80\text{ m/s}$ (cerca de $288\text{ km/h}$). A tripulação precisa lançar um pacote de medicamentos e suprimentos para que ele atinja com precisão um acampamento médico estabelecido em solo. Adote $g = 10\text{ m/s}^2$ e ignore as forças de atrito do ar.
a) Determine quanto tempo a caixa de suprimentos leva para chegar ao solo após ser desprendida da aeronave.
b) Calcule a que distância horizontal do acampamento o avião deve desengatar a carga para que ela atinja o alvo com exatidão.
c) Determine a velocidade resultante (módulo e ângulo com o solo) com que o pacote toca o chão.

**Resolução Passo a Passo:**

- **Passo 1: Identificação das variáveis físicas.**
  Por inércia, no instante em que o pacote é desacoplado do compartimento de carga do avião, ele herda a velocidade vetorial da aeronave. Logo:
  - $v_{0x} = 80\text{ m/s}$;
  - $v_{0y} = 0$;
  - $h = 720\text{ m}$;
  - $g = 10\text{ m/s}^2$.

- **Passo 2: Determinação do tempo total de descida (item a).**
  Aplicando a equação horária da posição vertical:
  $$h = \frac{1}{2} g t_{\text{queda}}^2$$
  $$720 = \frac{1}{2} \cdot 10 \cdot t_{\text{queda}}^2 \implies 720 = 5 \cdot t_{\text{queda}}^2$$
  $$t_{\text{queda}}^2 = \frac{720}{5} = 144$$
  $$t_{\text{queda}} = \sqrt{144} = 12\text{ s}$$
  A caixa de mantimentos demora exatamente $12\text{ segundos}$ para atingir o solo.

- **Passo 3: Cálculo do alcance horizontal para acionamento do gatilho (item b).**
  O avanço horizontal do pacote durante a queda é determinado pelo MRU:
  $$A = v_0 \cdot t_{\text{queda}} = 80 \cdot 12 = 960\text{ m}$$
  Portanto, o operador de bordo deve acionar o desengate da carga quando a aeronave estiver a exatamente $960\text{ metros}$ de distância horizontal antes da vertical que passa sobre o acampamento. Se soltasse o fardo diretamente sobre o acampamento, a carga passaria do alvo e colidiria a quase um quilômetro adiante.

- **Passo 4: Cálculo da velocidade e inclinação final (item c).**
  - Componente horizontal: $v_x = 80\text{ m/s}$;
  - Componente vertical: $v_y = g \cdot t = 10 \cdot 12 = 120\text{ m/s}$;
  - Módulo da velocidade resultante:
    $$v = \sqrt{v_x^2 + v_y^2} = \sqrt{(80)^2 + (120)^2} = \sqrt{6400 + 14400} = \sqrt{20800} \approx 144,22\text{ m/s}$$
  - Ângulo de impacto com a horizontal:
    $$\tan(\theta) = \frac{v_y}{v_x} = \frac{120}{80} = 1,5$$
    $$\theta = \arctan(1,5) \approx 56,3^\circ$$
  O pacote atinge o solo a uma velocidade de aproximadamente $144,22\text{ m/s}$ sob uma inclinação de $56,3^\circ$ em relação à linha horizontal da planície.

---

### Exemplo 3: Balística de Projétil Disparado de um Platô Costeiro

Em uma bateria costeira de artilharia, um canhão está instalado no topo de uma falésia a uma altura de $45\text{ m}$ acima do nível do mar. A peça dispara um projétil na direção estritamente horizontal, almejando uma embarcação desativada ancorada a uma distância horizontal de $600\text{ m}$ medida a partir da linha de base do penhasco. Desprezando a resistência do ar e adotando $g = 10\text{ m/s}^2$:
a) Determine o tempo decorrido entre o disparo e o impacto do projétil na água.
b) Calcule a velocidade de boca mínima ($v_0$) com que o projétil deve deixar o cano da arma para atingir a embarcação.
c) Determine a equação analítica da trajetória desse projétil no plano cartesiano.

**Resolução Passo a Passo:**

- **Passo 1: Cálculo do tempo de voo pela coordenada vertical (item a).**
  Como a altura da falésia é de $45\text{ m}$ e a velocidade inicial vertical é nula:
  $$h = \frac{1}{2} g t_{\text{voo}}^2$$
  $$45 = \frac{1}{2} \cdot 10 \cdot t_{\text{voo}}^2 \implies 45 = 5 \cdot t_{\text{voo}}^2$$
  $$t_{\text{voo}}^2 = \frac{45}{5} = 9 \implies t_{\text{voo}} = 3\text{ s}$$
  O projétil permanece no ar por exatamente $3\text{ segundos}$, independentemente da potência do propelente do disparo.

- **Passo 2: Determinação da velocidade horizontal de saída (item b).**
  O alcance exigido para atingir o navio é $A = 600\text{ m}$. Como o tempo disponível até o toque na água é de $3\text{ s}$:
  $$A = v_0 \cdot t_{\text{voo}}$$
  $$600 = v_0 \cdot 3 \implies v_0 = \frac{600}{3} = 200\text{ m/s}$$
  A velocidade inicial de disparo deve ser de exatamente $200\text{ m/s}$ (o equivalente a $720\text{ km/h}$).

- **Passo 3: Construção da equação da trajetória parabólica (item c).**
  A forma geral da trajetória parabólica com origem no canhão e $y$ orientado para baixo é:
  $$y(x) = \left(\frac{g}{2 v_0^2}\right) \cdot x^2$$
  Substituindo $g = 10\text{ m/s}^2$ e $v_0 = 200\text{ m/s}$:
  $$y(x) = \left(\frac{10}{2 \cdot (200)^2}\right) \cdot x^2 = \left(\frac{10}{2 \cdot 40000}\right) \cdot x^2 = \left(\frac{10}{80000}\right) \cdot x^2$$
  $$y(x) = \frac{1}{8000} \cdot x^2 = 1,25 \times 10^{-4} \cdot x^2$$
  *(Verificação: para $x = 600\text{ m}$, temos $y = \frac{(600)^2}{8000} = \frac{360000}{8000} = 45\text{ m}$, o que coincide perfeitamente com a altura total da queda).*

---

### Exemplo 4: Trajetória Parabólica e Ultrapassagem de Muro Intermediário

Durante um treinamento de brigadistas, uma mangueira de alta pressão posicionada sobre um patamar a $5,0\text{ m}$ de altura expele um jato de água contínuo na direção horizontal com velocidade constante de saída de $12\text{ m/s}$. A uma distância horizontal de $7,2\text{ m}$ do ponto de saída da mangueira ergue-se um muro de alvenaria com altura total de $2,8\text{ m}$ em relação ao solo. Adotando $g = 10\text{ m/s}^2$ e desprezando efeitos de atrito do fluido com o ar atmosférico:
a) Determine o tempo necessário para que uma gota de água expelida atinja a linha vertical do muro.
b) Calcule a que altura do solo essa gota estará no instante em que cruza a posição do muro.
c) Conclua se o jato d'água conseguirá passar por cima do muro sem colidir com ele e, em caso afirmativo, qual será a folga vertical da passagem.

**Resolução Passo a Passo:**

- **Passo 1: Tempo para percorrer a distância horizontal até o obstáculo (item a).**
  A posição horizontal do muro é $x_{\text{muro}} = 7,2\text{ m}$. Como o movimento na horizontal é uniforme:
  $$x = v_0 \cdot t \implies 7,2 = 12 \cdot t_{\text{muro}}$$
  $$t_{\text{muro}} = \frac{7,2}{12} = 0,6\text{ s}$$
  A água leva $0,6\text{ segundo}$ para alcançar a posição horizontal do muro.

- **Passo 2: Deslocamento vertical de queda acumulado nesse intervalo (item b).**
  A distância vertical descendente percorrida pela água a partir do bocal da mangueira durante $0,6\text{ s}$ é calculada pela equação da queda livre:
  $$y(t) = \frac{1}{2} g t^2$$
  $$y(0,6) = \frac{1}{2} \cdot 10 \cdot (0,6)^2 = 5 \cdot 0,36 = 1,8\text{ m}$$
  A água despencou uma cota vertical de $1,8\text{ metro}$ em relação à altura de saída.

- **Passo 3: Altura real da água em relação ao piso e avaliação do obstáculo (item c).**
  Como a mangueira estava a $5,0\text{ m}$ do solo, a altura $H_{\text{gota}}$ da água em relação ao solo na linha do muro é:
  $$H_{\text{gota}} = H_{\text{mangueira}} - y(0,6) = 5,0 - 1,8 = 3,2\text{ m}$$
  O muro possui uma altura de $2,8\text{ m}$. Como a água atinge a posição horizontal do obstáculo a uma cota de $3,2\text{ m}$ acima do piso, o jato passa com sucesso por cima do muro.
  A folga vertical entre o jato de água e a crista do muro é de:
  $$\Delta H = 3,2 - 2,8 = 0,4\text{ m (ou } 40\text{ cm)}$$

---

### Exemplo 5: O Paradoxo Experimental das Esferas de Galileu

Para elucidar experimentalmente a independência dos movimentos simultâneos a uma turma de física, um professor monta um aparato disparador no topo de uma torre didática de $20\text{ m}$ de altura. No mesmo instante exato ($t = 0$), o dispositivo libera duas esferas metálicas idênticas em volume:
- A **Esfera A** (massa $m_A = 0,5\text{ kg}$) é simplesmente abandonada em queda livre pura a partir do repouso ($v_{0A} = 0$).
- A **Esfera B** (massa $m_B = 2,0\text{ kg}$) é disparada com uma velocidade perfeitamente horizontal de $v_{0B} = 15\text{ m/s}$.

Adotando $g = 10\text{ m/s}^2$ e desprezando a resistência do ar:
a) Determine o tempo de queda de cada uma das esferas até o chão.
b) Calcule o alcance horizontal de cada uma das esferas.
c) Determine as componentes de velocidade e o módulo da velocidade final de impacto de cada uma com o solo.

**Resolução Passo a Passo:**

- **Passo 1: Análise comparativa do tempo de queda (item a).**
  - **Esfera A:** Cai em linha reta vertical a partir do repouso:
    $$h = \frac{1}{2} g t_A^2 \implies 20 = 5 t_A^2 \implies t_A^2 = 4 \implies t_A = 2,0\text{ s}$$
  - **Esfera B:** Executa lançamento horizontal. Como $v_{0y} = 0$, a equação vertical é exatamente a mesma:
    $$h = \frac{1}{2} g t_B^2 \implies 20 = 5 t_B^2 \implies t_B^2 = 4 \implies t_B = 2,0\text{ s}$$
  - **Conclusão:** Ambas as esferas atingem o piso exatamente ao mesmo tempo ($t_A = t_B = 2,0\text{ s}$). A diferença quadruplicada de massa ($0,5\text{ kg}$ vs $2,0\text{ kg}$) e a velocidade horizontal impressa à esfera B não exercem absolutamente nenhuma influência no tempo de descida vertical (Ramalho et al., 2014, p. 118).

- **Passo 2: Análise comparativa do alcance horizontal (item b).**
  - Para a Esfera A: Como $v_{0xA} = 0$, o alcance é nulo ($A_A = 0\text{ m}$). A esfera atinge o chão diretamente na base da torre.
  - Para a Esfera B: O movimento horizontal prossegue em MRU durante os $2,0\text{ s}$ de descida:
    $$A_B = v_{0B} \cdot t_B = 15 \cdot 2,0 = 30\text{ m}$$
    A esfera B colide com o solo a uma distância de $30\text{ metros}$ da base da torre.

- **Passo 3: Análise das velocidades de impacto (item c).**
  - **Esfera A:**
    - $v_{xA} = 0$;
    - $v_{yA} = g \cdot t_A = 10 \cdot 2,0 = 20\text{ m/s}$;
    - Velocidade final: $v_A = \sqrt{0^2 + 20^2} = 20\text{ m/s}$, direcionada exclusivamente para baixo.
  - **Esfera B:**
    - $v_{xB} = 15\text{ m/s}$ (constante);
    - $v_{yB} = g \cdot t_B = 10 \cdot 2,0 = 20\text{ m/s}$;
    - Velocidade final resultante:
      $$v_B = \sqrt{v_{xB}^2 + v_{yB}^2} = \sqrt{(15)^2 + (20)^2} = \sqrt{225 + 400} = \sqrt{625} = 25\text{ m/s}$$
  - **Conclusão:** Ambas as esferas chegam ao chão com rigorosamente a mesma componente de velocidade vertical ($20\text{ m/s}$). Contudo, a velocidade resultante da esfera B é maior ($25\text{ m/s}$) e oblíqua, pois ela carrega a componente horizontal preservada por inércia.

---

### Exemplo 6: Análise Pericial de Trânsito em Despencamento de Ponte

Em uma investigação forense de trânsito, peritos analisam as circunstâncias em que um automóvel de passeio perdeu o contato com a pista ao final de uma ponte reta e desabou sobre o leito plano e arenoso de um rio seco situado abaixo. A pista da ponte é perfeitamente horizontal e está a uma altitude de $11,25\text{ m}$ em relação ao leito do rio. As medições topográficas da perícia localizaram o ponto de primeiro impacto do chassi no solo a uma distância horizontal de $30\text{ m}$ da linha de prumo correspondente à cabeceira da ponte. O limite de velocidade estabelecido por lei para aquela rodovia era de $60\text{ km/h}$. Adotando $g = 10\text{ m/s}^2$ e descartando o atrito aerodinâmico durante a breve queda:
a) Determine a duração temporal da queda livre do veículo.
b) Calcule a velocidade horizontal com que o automóvel abandonou a ponte (em $\text{m/s}$ e em $\text{km/h}$).
c) Emita a conclusão técnica pericial informando se o condutor estava ou não trafegando acima do limite legal permitido no instante do sinistro.

**Resolução Passo a Passo:**

- **Passo 1: Determinação do tempo de queda livre (item a).**
  A altura do desnível é $h = 11,25\text{ m}$. Como o veículo desgarrou da ponte em trajetória horizontal, sua velocidade vertical inicial era zero ($v_{0y} = 0$).
  $$h = \frac{1}{2} g t^2$$
  $$11,25 = \frac{1}{2} \cdot 10 \cdot t_{\text{queda}}^2 \implies 11,25 = 5 \cdot t_{\text{queda}}^2$$
  $$t_{\text{queda}}^2 = \frac{11,25}{5} = 2,25$$
  $$t_{\text{queda}} = \sqrt{2,25} = 1,5\text{ s}$$
  O automóvel permaneceu no ar por um intervalo de $1,5\text{ segundo}$.

- **Passo 2: Cálculo da velocidade de escape na cabeceira da ponte (item b).**
  O alcance horizontal do carro até o primeiro ponto de impacto no solo foi de $A = 30\text{ m}$. Como o movimento na direção horizontal é uniforme durante a queda:
  $$A = v_0 \cdot t_{\text{queda}}$$
  $$30 = v_0 \cdot 1,5 \implies v_0 = \frac{30}{1,5} = 20\text{ m/s}$$
  Para converter a velocidade para quilômetros por hora ($\text{km/h}$), multiplica-se pelo fator $3,6$:
  $$v_0 = 20 \times 3,6 = 72\text{ km/h}$$

- **Passo 3: Conclusão do laudo pericial técnico (item c).**
  O limite de velocidade regulamentar da via era de $60\text{ km/h}$ (equivalente a aproximadamente $16,67\text{ m/s}$). Como a velocidade calculada pelas marcas balísticas de impacto foi de $72\text{ km/h}$, conclui-se formalmente que o condutor trafegava com excesso de velocidade de $12\text{ km/h}$ (20% acima do limite máximo regulamentar da via) no momento exato em que perdeu o controle e projetou-se para fora da estrutura viária.

---

## Erros Comuns

| Padrão de Erro | Explicação | Raciocínio Corretivo |
|---|---|---|
| Acreditar que uma velocidade horizontal maior retarda a queda do objeto. | É comum o estudante supor intuitivamente que projéteis muito rápidos "flutuam" mais tempo no ar ou demoram mais para tocar o chão. | O eixo vertical é estritamente regido pela gravidade ($g$), que atua de forma idêntica e independente da velocidade lateral. O tempo de queda depende exclusivamente da altura $h$ e de $g$, conforme demonstrado em $t_{\text{queda}} = \sqrt{2h/g}$. Dois corpos lançados da mesma altura tocam o solo simultaneamente, mesmo que um seja cem vezes mais veloz na horizontal. |
| Incluir a aceleração da gravidade nas equações do movimento horizontal. | Confundir as componentes e aplicar equações do MUV (como $x = v_0 t + \frac{1}{2} g t^2$) no eixo horizontal. | No eixo horizontal $x$, a resultante de forças no vácuo é nula ($\sum F_x = 0$), implicando aceleração horizontal nula ($a_x = 0$). O movimento horizontal é rigorosamente um Movimento Uniforme (MU), governado pela fórmula $x = v_0 \cdot t$. A gravidade atua unicamente ao longo da direção vertical perpendicular. |
| Supor que dobrar a altura do lançamento duplica o alcance horizontal. | Assumir uma relação de proporcionalidade linear direta simples entre a altura $h$ e o alcance $A$. | A relação entre alcance e altura não é linear, mas proporcional à raiz quadrada da altura, como expresso em $A = v_0 \sqrt{\frac{2h}{g}}$. Para dobrar o alcance mantendo a velocidade inicial constante, é necessário quadruplicar a altura ($4h$), pois $\sqrt{4} = 2$. Ao dobrar a altura, o alcance aumenta apenas por um fator de $\sqrt{2} \approx 1,414$. |
| Tratar a velocidade final de impacto como se fosse apenas a velocidade vertical. | Calcular a velocidade de impacto usando unicamente a fórmula $v = \sqrt{2gh}$ ou apenas $v_y = gt$, desconsiderando a velocidade horizontal mantida pelo corpo. | A velocidade de impacto é uma grandeza vetorial resultante composta por duas componentes ortogonais simultâneas. Deve-se calcular obrigatoriamente a soma vetorial por Pitágoras: $v = \sqrt{v_x^2 + v_y^2} = \sqrt{v_0^2 + 2gh}$. Desprezar a componente horizontal subestima a energia e a magnitude real da colisão. |
| Acreditar que a massa do projétil afeta o tempo de voo ou o alcance no vácuo. | Imaginar que corpos mais pesados caem mais rápido em lançamento horizontal, confundindo inércia com efeitos de arrasto do ar. | No vácuo, a Segunda Lei de Newton cancela a massa inercial com a massa gravitacional ($m a = m g \implies a = g$). O tempo de queda e o alcance dependem unicamente das variáveis cinemáticas $h$, $v_0$ e da aceleração $g$. Esferas de $10\text{ g}$ e de $1000\text{ kg}$ percorrem trajetórias parabólicas perfeitamente idênticas sob as mesmas condições iniciais. |

---

## Conexões Interdisciplinares

O lançamento horizontal no vácuo estabelece pontes cognitivas profundas com diversas áreas do conhecimento técnico, científico e social:

- **Perícia Forense e Engenharia de Tráfego:**
  Conforme demonstrado nas análises periciais de trânsito, a cinemática bidimensional de lançamentos é o pilar analítico para a reconstituição técnica de acidentes rodoviários e quedas de veículos em pontes, viadutos ou desfiladeiros. Peritos utilizam o alcance das marcas de atrito e a geometria da colisão no solo para deduzir retroativamente a velocidade de escape no instante da perda de aderência, produzindo provas materiais incontestáveis para investigações judiciais e laudos periciais.

- **Aviação, Logística e Ajuda Humanitária:**
  O cálculo do alcance de antecipação em lançamentos horizontais é fundamental na aviação militar e civil para o fornecimento de suprimentos de emergência em zonas de desastre natural inacessíveis por via terrestre. Pilotos e sistemas de mira balística computadorizados de aeronaves devem computar o tempo de queda das cargas e o avanço inercial horizontal da velocidade do avião para determinar o ponto exato de ejeção dos fardos, garantindo que os suprimentos atinjam o perímetro delimitado de resgate.

- **Biomecânica e Análise do Rendimento Esportivo:**
  Em diversas modalidades olímpicas, o corpo dos atletas ou os instrumentos esportivos descrevem trajetórias parabólicas governadas pelos princípios de Galileu. No salto em comprimento, no skate (execução de manobras aéreas saindo de rampas horizontais) e no ciclismo BMX, a velocidade horizontal acumulada na corrida transforma-se em alcance de voo após o desprendimento do solo, enquanto o tempo no ar é limitado estritamente pela altura máxima atingida pelo centro de massa sob a ação da gravidade.

- **História e Filosofia da Ciência:**
  A formulação do Princípio da Independência dos Movimentos por Galileu é um dos marcos inaugurais da Revolução Científica do século XVII. Ao decompor um movimento complexo e curvo em dois movimentos simples, retilíneos e independentes, Galileu inaugurou o método analítico moderno de matematização da natureza, refutando a física qualitativa aristotélica que imperava desde a Antiguidade clássica e abrindo caminho para a posterior síntese newtoniana da gravitação universal.

---

## Resumo para Revisão

- **Princípio da Independência de Galileu:** Em um movimento composto plano, os movimentos componentes ao longo de eixos perpendiculares ocorrem de maneira mutuamente independente e simultânea.
- **Eixo Horizontal ($x$):**
  - Resultante de forças nula ($\sum F_x = 0$), logo aceleração nula ($a_x = 0$).
  - Movimento Retilíneo Uniforme (MRU).
  - Velocidade constante: $v_x(t) = v_0$.
  - Posição horizontal: $x(t) = v_0 \cdot t$.
- **Eixo Vertical ($y$, com sentido positivo para baixo):**
  - Resultante igual à força peso ($\sum F_y = m \cdot g$), logo aceleração constante ($a_y = g$).
  - Movimento Retilíneo Uniformemente Variado (MUV) — Queda Livre a partir do repouso ($v_{0y} = 0$).
  - Velocidade vertical: $v_y(t) = g \cdot t$ ou $v_y = \sqrt{2gy}$ (Torricelli).
  - Posição vertical: $y(t) = \frac{1}{2} g t^2$.
- **Tempo de Queda ($t_{\text{queda}}$):**
  - Deduzido por $h = \frac{1}{2} g t^2 \implies t_{\text{queda}} = \sqrt{\frac{2h}{g}}$.
  - Independe completamente da velocidade horizontal de lançamento $v_0$ e da massa do corpo.
- **Alcance Horizontal ($A$):**
  - Distância percorrida no tempo de queda: $A = v_0 \cdot t_{\text{queda}} = v_0 \sqrt{\frac{2h}{g}}$.
  - Proporcional a $v_0$ e a $\sqrt{h}$.
- **Equação da Trajetória:**
  - Obtida eliminando o tempo: $y(x) = \left(\frac{g}{2v_0^2}\right) x^2$.
  - Trata-se de uma parábola com vértice na origem e abertura controlada pelo termo $\frac{g}{2v_0^2}$.
- **Vetor Velocidade Resultante:**
  - Intensidade dada por Pitágoras: $v(t) = \sqrt{v_x^2 + v_y^2} = \sqrt{v_0^2 + (gt)^2}$.
  - Velocidade no solo: $v_{\text{impacto}} = \sqrt{v_0^2 + 2gh}$.
  - Direção angular com a horizontal: $\tan(\theta) = \frac{v_y}{v_x} = \frac{gt}{v_0}$.
- **Próximo tópico do escopo:**
  - [fis1-c09-obj2-lancamento-obliquo.md]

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

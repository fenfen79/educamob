---
série: "1ª Série"
disciplina: "Física"
unidade_temática: "Mecânica (Cinemática)"
objeto_de_conhecimento: "Lançamento Vertical para Cima"
habilidades: "EM13CNT101"
pré-requisitos: "Queda Livre no Vácuo e Movimento Uniformemente Variado (MUV)"
nível_dificuldade: "Intermediário"
tempo_estimado_de_leitura: "35 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Lançamento Vertical", "Altura Máxima", "Tempo de Subida", "Simetria do Movimento", "Equação de Torricelli", "MRUV"]
fonte_bibliografica: "Halliday, Resnick e Walker (2016); Ramalho, Ferraro e Toledo (2014); Sears e Zemansky (2016); Tipler e Mosca (2009); Nussenzveig (2013); Brasil (2018)"
---

# Lançamento Vertical para Cima

## Conceitos

### Definição e Natureza Cinemática do Movimento

O **Lançamento Vertical para Cima** é o movimento unidimensional de um corpo projetado verticalmente no sentido ascendente a partir de uma posição inicial, com velocidade inicial não nula ($v_0 > 0$), sujeito exclusivamente à aceleração gravitacional gerada pelo planeta Terra (Halliday; Resnick; Walker, 2016, p. 30). Quando desconsideramos a resistência aerodinâmica do ar atmosférico e as forças de empuxo hidrostático, o corpo encontra-se em regime de queda livre ideal durante a totalidade de sua trajetória no ar, desde o instante em que perde contato com o agente propulsor até o momento em que retorna à superfície ou colide com um obstáculo.

A característica determinante do lançamento vertical para cima reside no fato de que o vetor velocidade inicial $\vec{v}_0$ e o vetor aceleração da gravidade $\vec{g}$ possuem a **mesma direção** (vertical), porém **sentidos opostos**:
- A velocidade inicial aponta para cima (afastando-se do centro da Terra);
- A aceleração gravitacional aponta permanentemente para baixo (atraída em direção ao centro da Terra).

Em virtude dessa oposição vetorial, o movimento divide-se naturalmente em duas etapas cinemáticas consecutivas e perfeitamente integradas:
1. **Fase de Subida:** O módulo da velocidade diminui de forma contínua a uma taxa constante igual a $g$. Como o vetor aceleração atua em sentido contrário ao vetor velocidade, a subida caracteriza-se formalmente como um **Movimento Retilíneo Uniformemente Retardado** (ou desacelerado).
2. **Ponto de Inversão (Ápice ou Altura Máxima):** À medida que a velocidade decresce, atinge-se um instante singular em que o corpo para momentaneamente ($v = 0$) para inverter o sentido de seu deslocamento.
3. **Fase de Descida:** A partir do ápice, o corpo passa a se deslocar no mesmo sentido da aceleração gravitacional (para baixo). O módulo de sua velocidade aumenta linearmente a uma taxa constante $g$, caracterizando-se como um **Movimento Retilíneo Uniformemente Acelerado**, idêntico em todos os aspectos à queda livre a partir do repouso (Ramalho; Ferraro; Toledo, 2014, p. 101).

Dessa forma, o lançamento vertical para cima não é um movimento composto por leis distintas na subida e na descida; trata-se de um **único Movimento Retilíneo Uniformemente Variado (MRUV)** ininterrupto, governado do início ao fim pela mesmíssima aceleração constante $\vec{g}$.

### Orientação do Sistema de Coordenadas e Convenção de Sinais

Na cinemática vetorial unidimensional, a escolha do sistema de referência é a etapa analítica primordial para evitar contradições operacionais. Como as grandezas físicas posição ($y$), velocidade ($v$) e aceleração ($a$) são vetoriais, seus valores algébricos escalares dependem estritamente da orientação atribuída ao eixo coordenado (Sears et al., 2016, p. 58).

A convenção universalmente mais didática e consagrada nos livros-texto para o lançamento vertical consiste em adotar um eixo vertical $y$ orientado positivamente para cima:
- **Origem das posições ($y = 0$):** comumente fixada no solo térreo ou na cota em que o projétil é disparado;
- **Sentido positivo do eixo:** apontando verticalmente para cima;
- **Posição inicial ($y_0$):** cota geométrica de lançamento em relação à origem adotada;
- **Velocidade inicial ($v_0$):** como o disparo é realizado para cima, seu valor escalar é estritamente positivo ($v_0 > 0$);
- **Aceleração escalar ($a$):** como a aceleração da gravidade aponta invariavelmente para o centro da Terra (para baixo), opondo-se ao sentido positivo do eixo $y$, seu valor algébrico nas funções horárias é obrigatoriamente negativo:

$$a = -g$$

Essa convenção de sinal negativo para a aceleração ($a = -g$) é uma consequência direta da escolha do sentido positivo do eixo orientado para cima (Tipler; Mosca, 2009, p. 52). Se um estudante optasse arbitrariamente por orientar o eixo $y$ positivo para baixo, a velocidade inicial seria negativa ($v_0 < 0$) e a gravidade seria positiva ($a = +g$). As previsões físicas do fenômeno permaneceriam rigorosamente idênticas em ambos os referenciais, comprovando que as leis da natureza são invariantes perante a escolha do referencial de coordenadas. Contudo, adotar o sentido vertical para cima é amplamente recomendável por alinhar o crescimento numérico da posição com o conceito intuitivo de "altura".

### Equações Horárias e Equação de Torricelli para o Lançamento Vertical

Aplicando a aceleração $a = -g$ às equações fundamentais do Movimento Retilíneo Uniformemente Variado (MRUV), estruturamos o arcabouço analítico do lançamento vertical para o Ensino Médio:

#### 1. Função Horária da Velocidade
A equação geral da velocidade no MRUV é dada por $v(t) = v_0 + a \cdot t$. Com $a = -g$:

$$v(t) = v_0 - g \cdot t$$

Essa função de 1º grau descreve a evolução da velocidade escalar em função do tempo. Como o coeficiente angular é negativo ($-g$), a velocidade decresce linearmente com o passar dos segundos:
- Enquanto $t < \frac{v_0}{g}$, a velocidade é positiva ($v > 0$), indicando que o corpo está em ascensão vertical;
- Quando $t = \frac{v_0}{g}$, a velocidade torna-se nula ($v = 0$), marcando o cume da trajetória;
- Quando $t > \frac{v_0}{g}$, a velocidade torna-se negativa ($v < 0$), indicando que o corpo inverteu o movimento e está em descida vertiginosa (Ramalho et al., 2014, p. 103).

#### 2. Função Horária da Posição (Altura em Função do Tempo)
A função horária geral da posição no MRUV é expressa por $y(t) = y_0 + v_0 \cdot t + \frac{1}{2} a \cdot t^2$. Substituindo $a = -g$:

$$y(t) = y_0 + v_0 \cdot t - \frac{1}{2} g \cdot t^2$$

Trata-se de uma função polinomial do 2º grau na variável tempo $t$. O termo linear $v_0 \cdot t$ representa a contribuição da inércia da velocidade de lançamento, impulsionando a cota para cima, enquanto o termo quadrático $-\frac{1}{2} g \cdot t^2$ quantifica o efeito acumulativo retardador da aceleração gravitacional puxando a partícula em direção à Terra (Nussenzveig, 2013, p. 38).

#### 3. Equação de Torricelli
Para correlacionar diretamente a velocidade com a altura percorrida sem depender explicitamente da variável temporal, utilizamos a Equação de Torricelli:

$$v^2 = v_0^2 + 2 \cdot a \cdot \Delta y$$

Substituindo $a = -g$ e denotando a variação de altura por $\Delta y = y - y_0$:

$$v^2 = v_0^2 - 2 \cdot g \cdot \Delta y$$

Essa formulação escalar é de extrema utilidade quando conhecemos as cotas espaciais e desejamos descobrir as velocidades instantâneas sem a necessidade de calcular previamente os tempos de percurso.

### O Ponto Mais Alto da Trajetória: Altura Máxima ($H_{máx}$) e Tempo de Subida ($t_s$)

O ponto culminante do lançamento vertical é denominado **ápice** ou **altura máxima** ($H_{máx}$). No contexto da cinemática unidimensional, o evento físico que define a chegada ao ponto mais alto é a **inversão de sentido** do movimento. Para que uma grandeza contínua como a velocidade mude de positiva (subindo) para negativa (descendo), ela deve necessariamente transitar pelo valor zero em um instante isolado. Portanto, na altura máxima, a velocidade instantânea é rigorosamente nula:

$$v = 0$$

#### A Falsa Premissa da Aceleração Nula no Vértice
Um dos equívocos mais arraigados entre estudantes é supor que, no instante em que o corpo atinge o cume e sua velocidade se anula ($v = 0$), a aceleração da gravidade também cessaria momentaneamente. Essa concepção é fisicamente insustentável. Pela Segunda Lei de Newton, a aceleração de um corpo é governada pela força resultante atuante sobre ele. Durante todo o voo no vácuo, a Terra continua exercendo incessantemente a atração gravitacional sobre o corpo ($\vec{F}_R = \vec{P} = m \cdot \vec{g}$). Portanto, no ponto mais alto, a aceleração permanece inalterada:

$$a = -g \neq 0$$

Se a aceleração fosse nula no ápice, a força resultante seria zero e, pela Primeira Lei de Newton (Lei da Inércia), um corpo em repouso com força resultante nula permaneceria em repouso para sempre, levitando indefinidamente no ar (Halliday; Resnick; Walker, 2016, p. 32). A velocidade instantânea nula indica apenas uma parada infinitesimal de transição; a aceleração constante de $-g$ é o agente dinâmico que força a velocidade a continuar decrescendo, tornando-se negativa no instante imediatamente subsequente.

#### Dedução da Altura Máxima ($H_{máx}$)
Podemos deduzir a expressão analítica da altura máxima utilizando a Equação de Torricelli entre o ponto de lançamento ($y_0 = 0$, velocidade $v_0$) e a cota máxima ($y = H_{máx}$, velocidade $v = 0$):

$$0^2 = v_0^2 - 2 \cdot g \cdot (H_{máx} - 0)$$
$$0 = v_0^2 - 2 \cdot g \cdot H_{máx}$$
$$2 \cdot g \cdot H_{máx} = v_0^2$$

Isolando $H_{máx}$:

$$H_{máx} = \frac{v_0^2}{2g}$$

Essa equação deduzida revela uma relação matemática de importância capital: a altura máxima é diretamente proporcional ao **quadrado da velocidade inicial** ($H_{máx} \propto v_0^2$). Em decorrência dessa dependência quadrática:
- Se dobrarmos a velocidade de disparo ($2v_0$), a altura máxima atingida será quadruplicada: $(2v_0)^2 / (2g) = 4 \cdot H_{máx}$;
- Se triplicarmos a velocidade inicial ($3v_0$), a altura máxima será multiplicada por nove: $(3v_0)^2 / (2g) = 9 \cdot H_{máx}$.

Note também que a massa do corpo não figura na equação da altura máxima. No vácuo, um canhão que dispare um projétil de aço de cinquenta quilogramas e uma minúscula semente de algodão com a mesmíssima velocidade inicial $v_0$ verá ambos alcançarem rigorosamente a mesma altura máxima (Brasil, 2018, p. 548).

#### Dedução do Tempo de Subida ($t_s$)
O tempo necessário para que o projétil atinja a altura máxima a partir do instante do lançamento é chamado de **tempo de subida** ($t_s$). Aplicando a função horária da velocidade com a condição de velocidade nula no topo ($v = 0$):

$$v(t_s) = v_0 - g \cdot t_s$$
$$0 = v_0 - g \cdot t_s$$
$$g \cdot t_s = v_0$$

Isolando o tempo de subida $t_s$:

$$t_s = \frac{v_0}{g}$$

O tempo de subida é diretamente proporcional à velocidade inicial de lançamento e inversamente proporcional à aceleração gravitacional local.

### A Simetria do Movimento Vertical

O lançamento vertical para cima sob a ação exclusiva da gravidade (no vácuo ideal) é notável pela sua perfeita **simetria temporal e cinemática** quando o projétil retorna ao mesmo nível horizontal de onde partiu (Sears et al., 2016, p. 60). Essa simetria manifesta-se em três propriedades fundamentais:

#### 1. Simetria Temporal (Tempo de Subida Igual ao Tempo de Descida)
Considere um projétil lançado a partir de uma cota $y_0 = 0$ que retorna ao solo ($y = 0$). Fazendo $y(t) = 0$ na função horária da posição:

$$0 = 0 + v_0 \cdot t - \frac{1}{2} g \cdot t^2$$
$$0 = t \cdot \left(v_0 - \frac{1}{2} g \cdot t\right)$$

Essa equação produto admite duas raízes reais:
- A primeira raiz, $t_1 = 0$, corresponde ao instante inaugural do lançamento;
- A segunda raiz, obtida igualando o termo entre parênteses a zero:
  $$v_0 - \frac{1}{2} g \cdot t_{voo} = 0 \implies \frac{1}{2} g \cdot t_{voo} = v_0 \implies t_{voo} = \frac{2v_0}{g}$$

Como já demonstramos que o tempo de subida é $t_s = \frac{v_0}{g}$, concluímos que o tempo total de voo ($t_{voo}$) é o dobro do tempo de subida:

$$t_{voo} = 2 \cdot t_s$$

O tempo gasto na descida ($t_d$), desde o ápice até o ponto de partida, é dado pela diferença entre o tempo total e o tempo de subida:

$$t_d = t_{voo} - t_s = 2 \cdot t_s - t_s = t_s = \frac{v_0}{g}$$

Portanto, em um percurso com cotas inicial e final coincidentes:

$$t_{subida} = t_{descida}$$

#### 2. Simetria de Velocidades em Cotas de Mesma Altura
Considere uma cota vertical intermediária qualquer $y$. Pela Equação de Torricelli:

$$v^2 = v_0^2 - 2 \cdot g \cdot y$$
$$v = \pm \sqrt{v_0^2 - 2 \cdot g \cdot y}$$

A extração da raiz quadrada fornece duas soluções reais com sinais opostos:
- Na passagem ascendente pela altura $y$, o corpo está subindo, logo sua velocidade é positiva: $v_{subida} = +\sqrt{v_0^2 - 2gy}$;
- Na passagem descendente pela mesmíssima altura $y$, o corpo está caindo, logo sua velocidade é negativa: $v_{descida} = -\sqrt{v_0^2 - 2gy}$.

Os módulos das velocidades são rigorosamente idênticos:

$$|v_{subida}| = |v_{descida}|$$

Em particular, quando o projétil atinge o solo de volta ($y = 0$):

$$v_{impacto} = -\sqrt{v_0^2 - 0} = -v_0$$

O corpo retorna ao solo com a mesmíssima rapidez (módulo da velocidade) com que foi lançado, diferindo apenas pelo sinal vetorial indicativo de descida (Tipler; Mosca, 2009, p. 53).

#### Fundamentação Dinâmica e Conservação da Energia Mecânica
Por que essa simetria ocorre com tanta perfeição? A explicação repousa no **Princípio da Conservação da Energia Mecânica**. No vácuo, a única força que atua sobre o corpo é a força gravitacional (peso), que é uma **força conservativa**. Não há forças dissipativas (como o atrito do ar) realizando trabalho negativo para degradar a energia mecânica em energia térmica.

Em qualquer ponto da trajetória, a energia mecânica total ($E_m$) é a soma da energia cinética ($E_c = \frac{1}{2} m v^2$) com a energia potencial gravitacional ($E_p = m \cdot g \cdot y$):

$$E_m = \frac{1}{2} m v^2 + m \cdot g \cdot y = \text{constante}$$

No lançamento no solo ($y = 0$), toda a energia é cinética: $E_m = \frac{1}{2} m v_0^2$. Na altura máxima ($y = H_{máx}$, $v = 0$), toda a energia cinética foi convertida integralmente em energia potencial gravitacional: $E_m = m \cdot g \cdot H_{máx}$. Ao retornar a uma dada cota $y$, a energia potencial associada àquela posição é fixa ($m g y$); logo, a energia cinética restante deve ser obrigatoriamente a mesma, garantindo que o módulo da velocidade seja idêntico tanto na subida quanto na descida (Nussenzveig, 2013, p. 40).

### Comportamento Gráfico do Lançamento Vertical

A visualização gráfica das grandezas cinemáticas permite consolidar a compreensão analítica do movimento:

#### 1. Gráfico da Posição versus Tempo ($y \times t$)
A função $y(t) = y_0 + v_0 t - \frac{1}{2} g t^2$ é uma parábola de concavidade voltada para baixo, uma vez que o coeficiente do termo quadrático ($-\frac{1}{2} g$) é negativo.
- **Vértice da parábola:** localiza-se exatamente no instante do tempo de subida ($t = t_s = v_0 / g$), e a ordenada do vértice corresponde à altura máxima atingida ($y = H_{máx}$);
- **Eixo de simetria:** a reta vertical $t = t_s$ divide a parábola em duas metades perfeitamente espelhadas;
- **Inclinação da reta tangente:** no início ($t = 0$), a reta tangente é inclinada para cima com coeficiente angular $+v_0$; no vértice ($t = t_s$), a reta tangente é perfeitamente horizontal (coeficiente angular nulo, $v = 0$); na descida, a inclinação torna-se negativa, atingindo $-v_0$ ao tocar a cota original de lançamento.

#### 2. Gráfico da Velocidade versus Tempo ($v \times t$)
A função $v(t) = v_0 - g \cdot t$ é uma linha reta oblíqua decrescente com declividade constante igual a $-g$.
- **Intercepto vertical ($t = 0$):** a reta corta o eixo das ordenadas na velocidade inicial $+v_0$;
- **Raiz da função ($v = 0$):** a reta cruza o eixo dos tempos no instante do tempo de subida $t = t_s$;
- **Significado geométrico da área:** a área entre a reta e o eixo dos tempos representa o deslocamento vertical $\Delta y$:
  - A área do triângulo superior (de $t = 0$ a $t = t_s$) é positiva e mede $+H_{máx}$ (deslocamento ascendente);
  - A área do triângulo inferior (de $t = t_s$ a $t = t_{voo}$) é negativa e mede $-H_{máx}$ (deslocamento descendente);
  - A soma algébrica das duas áreas ao final do voo completo é $+H_{máx} + (-H_{máx}) = 0$, comprovando que o deslocamento líquido total é nulo (o corpo voltou à posição de origem).

#### 3. Gráfico da Aceleração versus Tempo ($a \times t$)
Como a aceleração da gravidade é tratada como uniforme e invariável, o gráfico de $a \times t$ é uma reta horizontal localizada no semiplano inferior, mantendo o valor constante $a = -g$ durante todo o intervalo de tempo do voo (Halliday; Resnick; Walker, 2016, p. 33).

---

## Exemplos (Na Prática)

### Exemplo 1: Lançamento Ascendente Simétrico a Partir do Solo

Um projétil esportivo é lançado verticalmente para cima a partir do solo com velocidade inicial de módulo $v_0 = 30 \text{ m/s}$. Considere as condições de vácuo ideal (resistência do ar desprezível) e adote a aceleração da gravidade como $g = 10 \text{ m/s}^2$.

Determine passo a passo:
a) O tempo necessário para o projétil atingir a altura máxima ($t_s$);
b) O valor da altura máxima alcançada ($H_{máx}$);
c) Os instantes de tempo em que o projétil se encontra a uma altura de $40 \text{ metros}$ do solo, bem como as respectivas velocidades escalares nesses instantes;
d) O tempo total de voo e a velocidade do projétil imediatamente antes de atingir o solo.

#### Resolução Detalhada Passo a Passo:

**Item (a): Cálculo do tempo de subida**
1. *Definição do referencial:* Origem no solo ($y_0 = 0$), eixo orientado para cima. Logo, $v_0 = +30 \text{ m/s}$ e $a = -g = -10 \text{ m/s}^2$.
2. *Condição no ápice:* A velocidade instantânea anula-se: $v = 0$.
3. *Aplicação da função horária da velocidade:*
   $$v(t) = v_0 - g \cdot t$$
   $$0 = 30 - 10 \cdot t_s$$
   $$10 \cdot t_s = 30 \implies t_s = 3,0 \text{ segundos}$$
*Conclusão do item (a):* O projétil ascende durante $3,0 \text{ segundos}$ até alcançar o repouso momentâneo no ponto mais alto.

**Item (b): Cálculo da altura máxima**
- *Via Equação de Torricelli:*
  $$v^2 = v_0^2 - 2 \cdot g \cdot H_{máx}$$
  $$0^2 = 30^2 - 2 \cdot 10 \cdot H_{máx}$$
  $$0 = 900 - 20 \cdot H_{máx} \implies 20 \cdot H_{máx} = 900 \implies H_{máx} = \frac{900}{20} = 45 \text{ metros}$$
- *Via Função Horária da Posição:*
  $$y(t_s) = v_0 \cdot t_s - \frac{1}{2} g \cdot t_s^2$$
  $$y(3) = 30 \cdot (3) - 5 \cdot (3)^2 = 90 - 5 \cdot 9 = 90 - 45 = 45 \text{ metros}$$
*Conclusão do item (b):* O projétil atinge uma altura máxima de $45 \text{ metros}$ em relação ao solo.

**Item (c): Instantes e velocidades na cota de $40 \text{ metros}$**
1. *Montagem da equação horária para $y = 40 \text{ m}$:*
   $$y(t) = 30t - 5t^2$$
   $$40 = 30t - 5t^2$$
2. *Reorganização na forma padrão da equação do 2º grau:*
   $$5t^2 - 30t + 40 = 0$$
   Dividindo todos os termos por 5 para simplificar:
   $$t^2 - 6t + 8 = 0$$
3. *Resolução por Bhaskara:*
   $$\Delta = (-6)^2 - 4(1)(8) = 36 - 32 = 4$$
   $$t = \frac{-(-6) \pm \sqrt{4}}{2(1)} = \frac{6 \pm 2}{2}$$
   - Primeira raiz: $t_1 = \frac{6 - 2}{2} = \frac{4}{2} = 2,0 \text{ segundos}$ (instante de passagem durante a **subida**);
   - Segunda raiz: $t_2 = \frac{6 + 2}{2} = \frac{8}{2} = 4,0 \text{ segundos}$ (instante de passagem durante a **descida**).
4. *Cálculo das velocidades escalares associadas:*
   - No instante $t_1 = 2,0 \text{ s}$ (subida):
     $$v(2) = 30 - 10 \cdot (2) = 30 - 20 = +10 \text{ m/s}$$
   - No instante $t_2 = 4,0 \text{ s}$ (descida):
     $$v(4) = 30 - 10 \cdot (4) = 30 - 40 = -10 \text{ m/s}$$
*Análise de Simetria:* Observe que os dois instantes são simétricos em relação ao tempo de subida ($t_s = 3,0 \text{ s}$): $2,0 \text{ s}$ está $1 \text{ segundo}$ antes do topo e $4,0 \text{ s}$ está $1 \text{ segundo}$ após o topo. Além disso, as velocidades possuem exatamente o mesmo módulo ($10 \text{ m/s}$), diferindo unicamente pelo sinal vetorial, confirmando a simetria de velocidades.

**Item (d): Tempo total de voo e velocidade de impacto no solo**
- Pela simetria do movimento com retorno à cota original de lançamento ($y_0 = y = 0$):
  $$t_{voo} = 2 \cdot t_s = 2 \times 3,0 = 6,0 \text{ segundos}$$
- A velocidade de retorno ao solo:
  $$v(6) = 30 - 10 \cdot (6) = 30 - 60 = -30 \text{ m/s}$$
O projétil atinge o solo com módulo de $30 \text{ m/s}$ ($108 \text{ km/h}$) apontando verticalmente para baixo.

---

### Exemplo 2: Lançamento a Partir do Topo de um Edifício (Quebra da Simetria de Retorno)

Do terraço de um edifício corporativo situado a uma altura de $60 \text{ metros}$ acima da calçada, um pesquisador dispara verticalmente para cima uma pequena esfera densa com velocidade inicial $v_0 = 20 \text{ m/s}$. Considere o movimento no vácuo e adote $g = 10 \text{ m/s}^2$.

Determine:
a) A altura máxima alcançada pela esfera em relação à calçada (nível do solo);
b) O intervalo de tempo total decorrido desde o lançamento até o instante do choque da esfera contra a calçada;
c) O módulo da velocidade da esfera imediatamente antes do impacto com a calçada, calculado por dois métodos independentes.

#### Resolução Detalhada Passo a Passo:

**Item (a): Altura máxima em relação à calçada**
1. *Definição do referencial:* Adotaremos a origem $y = 0$ na calçada (chão). O terraço de onde a esfera parte encontra-se em $y_0 = 60 \text{ metros}$. O eixo aponta para cima, de modo que $v_0 = +20 \text{ m/s}$ e $a = -10 \text{ m/s}^2$.
2. *Cálculo da elevação adicional acima do terraço ($\Delta y_{subida}$):*
   No ápice do movimento, a velocidade anula-se ($v = 0$). Pela Equação de Torricelli:
   $$v^2 = v_0^2 - 2 \cdot g \cdot \Delta y_{subida}$$
   $$0 = (20)^2 - 2 \cdot 10 \cdot \Delta y_{subida} \implies 20 \cdot \Delta y_{subida} = 400 \implies \Delta y_{subida} = 20 \text{ metros}$$
3. *Altura máxima em relação à calçada ($H_{total}$):*
   $$H_{total} = y_0 + \Delta y_{subida} = 60 + 20 = 80 \text{ metros}$$
*Conclusão do item (a):* A esfera eleva-se $20 \text{ metros}$ acima do terraço, alcançando uma cota de $80 \text{ metros}$ em relação ao solo térreo.

**Item (b): Tempo total até o choque com a calçada**
1. *Condição física de impacto:* O choque com a calçada ocorre quando a posição atinge a cota zero: $y(t) = 0$.
2. *Montagem da função horária da posição:*
   $$y(t) = y_0 + v_0 \cdot t - \frac{1}{2} g \cdot t^2$$
   $$0 = 60 + 20t - 5t^2$$
3. *Organização e simplificação algébrica:*
   Multiplicando todos os termos por $-1$ e dividindo por $5$:
   $$t^2 - 4t - 12 = 0$$
4. *Cálculo das raízes por fatoração ou Bhaskara:*
   Buscamos dois números cuja soma seja $4$ e cujo produto seja $-12$. Esses números são $6$ e $-2$:
   $$(t - 6)(t + 2) = 0$$
   As soluções matemáticas são:
   - $t_1 = 6,0 \text{ segundos}$;
   - $t_2 = -2,0 \text{ segundos}$.
5. *Interpretação física das raízes:*
   A raiz negativa ($t = -2,0 \text{ s}$) representa uma extrapolação puramente matemática da parábola para instantes anteriores ao lançamento: corresponderia ao instante em que a esfera deveria ter sido lançada do solo com velocidade adequada para passar pela sacada no instante $t = 0$ com $v = 20 \text{ m/s}$. Como o fenômeno físico real iniciou-se no instante $t = 0$ no terraço, descartamos a raiz negativa e adotamos a raiz fisicamente válida:
   $$t_{impacto} = 6,0 \text{ segundos}$$

*Verificação em etapas separadas:*
- Tempo de subida do terraço ao topo: $t_s = v_0 / g = 20 / 10 = 2,0 \text{ segundos}$;
- Tempo para cair do ápice ($80 \text{ m}$) até a calçada ($0 \text{ m}$): a partir do repouso no ápice, a esfera cai em queda livre por uma altura de $80 \text{ metros}$:
  $$H = \frac{1}{2} g \cdot t_{queda}^2 \implies 80 = 5 \cdot t_{queda}^2 \implies t_{queda}^2 = 16 \implies t_{queda} = 4,0 \text{ segundos}$$
- Tempo total de voo: $t_{total} = t_s + t_{queda} = 2,0 + 4,0 = 6,0 \text{ segundos}$.
A perfeita convergência das duas abordagens comprova a exatidão da resolução.

**Item (c): Módulo da velocidade de impacto na calçada**
- *Método 1: Pela função horária da velocidade linear:*
  $$v(t) = v_0 - g \cdot t$$
  Para $t = 6,0 \text{ segundos}$:
  $$v(6) = 20 - 10 \cdot (6) = 20 - 60 = -40 \text{ m/s}$$
  O módulo da velocidade de impacto é de $40 \text{ m/s}$ ($144 \text{ km/h}$).

- *Método 2: Pela Equação de Torricelli direta do terraço até a calçada:*
  Deslocamento vetorial: $\Delta y = y_{final} - y_{inicial} = 0 - 60 = -60 \text{ metros}$.
  $$v^2 = v_0^2 - 2 \cdot g \cdot \Delta y$$
  $$v^2 = (20)^2 - 2 \cdot (10) \cdot (-60) = 400 + 1200 = 1600$$
  $$v = -\sqrt{1600} = -40 \text{ m/s}$$
  Módulo: $|v| = 40 \text{ m/s}$.
*Conclusão do item (c):* A esfera choca-se contra a calçada com velocidade de magnitude $40 \text{ m/s}$. Observe que a simetria de velocidades não se aplica ao impacto com o solo porque o ponto de aterrissagem está $60 \text{ metros}$ abaixo do ponto de lançamento.

---

### Exemplo 3: Encontro em Voo de Dois Corpos na Mesma Reta Vertical

Em uma torre de lançamento vertical de $100 \text{ metros}$ de altura, realizam-se dois experimentos cinemáticos rigorosamente sincronizados no instante $t = 0$:
- O **Corpo A** é lançado verticalmente para cima a partir da base térrea ($y = 0$) com velocidade inicial de módulo $v_{0A} = 50 \text{ m/s}$;
- O **Corpo B** é abandonado a partir do repouso do alto da torre ($y_{0B} = 100 \text{ metros}$) na mesma vertical de ação.

Desprezando a resistência do ar e adotando $g = 10 \text{ m/s}^2$:
a) Determine o instante em que os dois corpos se cruzam no espaço;
b) Calcule a coordenada de altura do ponto de encontro em relação ao solo;
c) Determine as velocidades escalares de ambos os corpos no instante do cruzamento e descreva seus respectivos estados de movimento.

#### Resolução Detalhada Passo a Passo:

**Item (a): Instante de cruzamento dos corpos**
1. *Modelagem das funções horárias de posição:*
   Adotando o referencial vertical com origem no solo ($y = 0$) e sentido positivo para cima:
   - Para o Corpo A (lançado para cima da base):
     $y_{0A} = 0$, $v_{0A} = +50 \text{ m/s}$, $a = -10 \text{ m/s}^2$
     $$y_A(t) = 0 + 50t - \frac{1}{2}(10)t^2 = 50t - 5t^2$$
   - Para o Corpo B (abandonado do topo):
     $y_{0B} = 100 \text{ m}$, $v_{0B} = 0$, $a = -10 \text{ m/s}^2$
     $$y_B(t) = 100 + 0 \cdot t - \frac{1}{2}(10)t^2 = 100 - 5t^2$$
2. *Condição analítica de encontro:* No instante de cruzamento $t_{enc}$, as posições ocupadas no espaço devem ser rigorosamente idênticas:
   $$y_A(t_{enc}) = y_B(t_{enc})$$
   $$50t_{enc} - 5t_{enc}^2 = 100 - 5t_{enc}^2$$
3. *Resolução algébrica:*
   Note que o termo quadrático $-5t_{enc}^2$, decorrente da aceleração gravitacional, aparece de forma idêntica em ambos os membros da igualdade e se cancela algebricamente:
   $$50t_{enc} = 100 \implies t_{enc} = \frac{100}{50} = 2,0 \text{ segundos}$$
*Interpretação Física Notável:* O cancelamento dos termos acelerativos decorre do fato de que ambos os corpos estão submetidos à mesmíssima aceleração da gravidade. Do ponto de vista do movimento relativo entre A e B, a aceleração relativa é nula ($\vec{a}_{rel} = \vec{a}_A - \vec{a}_B = \vec{g} - \vec{g} = \vec{0}$). Portanto, o movimento de um corpo visto pelo outro é um **Movimento Retilíneo e Uniforme (MRU)** puramente linear, com velocidade relativa constante de $v_{rel} = 50 \text{ m/s}$. A distância inicial de $100 \text{ metros}$ é percorrida em $100 / 50 = 2,0 \text{ segundos}$.

**Item (b): Coordenada de altura do encontro**
Substituindo $t = 2,0 \text{ s}$ na equação de qualquer um dos corpos:
- Usando a função do Corpo A:
  $$y_A(2) = 50(2) - 5(2)^2 = 100 - 5(4) = 100 - 20 = 80 \text{ metros}$$
- Usando a função do Corpo B (verificação):
  $$y_B(2) = 100 - 5(2)^2 = 100 - 20 = 80 \text{ metros}$$
*Conclusão do item (b):* O encontro ocorre a $80 \text{ metros}$ de altura acima do solo.

**Item (c): Velocidades no cruzamento e estados de movimento**
1. *Velocidade do Corpo A:*
   $$v_A(t) = v_{0A} - g \cdot t \implies v_A(2) = 50 - 10(2) = 50 - 20 = +30 \text{ m/s}$$
   Como $v_A > 0$, o Corpo A está em movimento ascendente (subindo). O tempo de subida total de A seria $t_s = 50 / 10 = 5 \text{ segundos}$; logo, aos $2 \text{ segundos}$, ele ainda se encontra em plena fase de subida.
2. *Velocidade do Corpo B:*
   $$v_B(t) = v_{0B} - g \cdot t \implies v_B(2) = 0 - 10(2) = -20 \text{ m/s}$$
   Como $v_B < 0$, o Corpo B está em movimento descendente (caindo), descendo com rapidez de $20 \text{ m/s}$.

---

### Exemplo 4: Foguete de Sondagem em Duas Fases Cinemáticas (Propulsão Ativa + Voo Balístico Livre)

Em uma base aeroespacial de pesquisas meteorológicas, um minifoguete de sondagem de massa compacta é disparado verticalmente para cima a partir do solo ($y = 0$), partindo do repouso ($v_0 = 0$). Durante os primeiros $4,0 \text{ segundos}$ de voo, seus motores a propelente sólido permanecem acesos, fornecendo uma aceleração vertical líquida ascendente constante de $a_{prop} = 5,0 \text{ m/s}^2$. No instante exato $t = 4,0 \text{ segundos}$, todo o propelente se esgota e os motores apagam. A partir desse momento, o foguete passa a se mover exclusivamente sob a influência da aceleração gravitacional local ($g = 10 \text{ m/s}^2$). Desconsidere o atrito com o ar.

Determine com todo o rigor cinemático:
a) A cota de altitude e a velocidade escalar do foguete no instante em que os motores apagam;
b) A altura máxima total alcançada pelo foguete em relação ao solo;
c) O tempo total decorrido desde o lançamento no solo até o instante em que o foguete atinge a altura máxima.

#### Resolução Detalhada Passo a Passo:

**Item (a): Fase 1 - Movimento Propelido ($0 \le t \le 4,0 \text{ s}$)**
Nesta primeira fase, o foguete parte do repouso e acelera para cima com $a_1 = +5,0 \text{ m/s}^2$.
1. *Velocidade ao final da queima ($v_1$):*
   $$v_1 = v_0 + a_1 \cdot t_1 = 0 + 5,0 \cdot (4,0) = 20 \text{ m/s}$$
2. *Altitude ao final da queima ($y_1$):*
   $$y_1 = y_0 + v_0 \cdot t_1 + \frac{1}{2} a_1 \cdot t_1^2 = 0 + 0 + \frac{1}{2}(5,0)(4,0)^2 = 2,5 \cdot 16 = 40 \text{ metros}$$
*Conclusão do item (a):* No momento em que os motores apagam, o minifoguete encontra-se a $40 \text{ metros}$ de altitude e possui velocidade ascendente de $20 \text{ m/s}$ ($72 \text{ km/h}$).

**Item (b): Fase 2 - Voo Balístico Livre até a Altura Máxima**
Com os motores desligados, a única aceleração presente é a gravidade ($a_2 = -g = -10 \text{ m/s}^2$). As condições iniciais desta segunda fase são:
- Posição inicial: $y_{02} = y_1 = 40 \text{ metros}$;
- Velocidade inicial da fase: $v_{02} = v_1 = +20 \text{ m/s}$.
1. *Elevação vertical adicional até o repouso no ápice ($\Delta y_2$):*
   No ponto mais alto, a velocidade do foguete se anula ($v_{topo} = 0$).
   Aplicando a Equação de Torricelli para a Fase 2:
   $$v_{topo}^2 = v_{02}^2 - 2 \cdot g \cdot \Delta y_2$$
   $$0 = (20)^2 - 2 \cdot (10) \cdot \Delta y_2$$
   $$0 = 400 - 20 \cdot \Delta y_2 \implies 20 \cdot \Delta y_2 = 400 \implies \Delta y_2 = 20 \text{ metros}$$
2. *Altura máxima total em relação ao solo ($H_{máx}$):*
   $$H_{máx} = y_1 + \Delta y_2 = 40 + 20 = 60 \text{ metros}$$
*Conclusão do item (b):* O minifoguete atinge uma altura máxima total de $60 \text{ metros}$ em relação ao solo térreo.

**Item (c): Tempo total até atingir a altura máxima**
1. *Tempo da Fase 1 (propelida):* $t_1 = 4,0 \text{ segundos}$;
2. *Tempo da Fase 2 (balística até o ápice, $t_2$):*
   Na Fase 2, a velocidade cai de $20 \text{ m/s}$ a $0$ sob aceleração de $-10 \text{ m/s}^2$:
   $$v(t_2) = v_{02} - g \cdot t_2 \implies 0 = 20 - 10 \cdot t_2 \implies 10 \cdot t_2 = 20 \implies t_2 = 2,0 \text{ segundos}$$
3. *Tempo total acumulado:*
   $$t_{total} = t_1 + t_2 = 4,0 + 2,0 = 6,0 \text{ segundos}$$
*Conclusão do item (c):* O foguete leva $6,0 \text{ segundos}$ desde o disparo inicial no solo até atingir o ápice de sua trajetória a $60 \text{ metros}$ de altitude.

---

## Erros Comuns

A tabela a seguir consolida os principais erros conceituais e operacionais identificados em problemas de lançamento vertical para cima, acompanhados da respectiva análise teórica e do procedimento correto:

| Padrão de Erro | Explicação | Raciocínio Corretivo |
|---|---|---|
| **Crença de Aceleração Nula no Ponto Mais Alto** | Achar que, como a velocidade escalar é nula no ápice ($v = 0$), a aceleração da gravidade também deve ser nula naquele instante. | A aceleração é a taxa de variação da velocidade no tempo. A força peso da gravidade continua agindo sem interrupção sobre a massa do projétil, mantendo $a = -g \neq 0$. A parada instantânea é apenas o ponto de inversão de sentido entre subida e descida; se a aceleração fosse zero, o corpo ficaria paralisado no ar. |
| **Aplicação Cega da Simetria em Trajetórias Assimétricas** | Considerar que o tempo de descida é sempre igual ao tempo de subida ($t_{subida} = t_{descida}$) mesmo quando o corpo cai em um despenhadeiro ou piso abaixo da cota de partida. | A simetria temporal só é válida entre pontos situados exatamente na mesma cota horizontal de altitude. Quando a queda se estende abaixo do ponto de disparo, o tempo de descida é estritamente maior que o de subida, exigindo o cálculo via equação horária completa do 2º grau ($y(t) = 0$). |
| **Inconsistência de Sinais na Equação de Torricelli** | Utilizar aceleração positiva ($+g$) juntamente com velocidades positivas na subida, obtendo radicais de números negativos ou resultados fisicamente absurdos. | No referencial orientado para cima, a aceleração gravitacional aponta na contramão do eixo, devendo obrigatoriamente entrar como $-g$. Na subida com cota crescente ($\Delta y > 0$), a equação deve ser $v^2 = v_0^2 - 2g\Delta y$. Disciplina formal na convenção vetorial de sinais é mandatória. |
| **Confundir Altura em Relação ao Solo com Deslocamento a Partir da Sacada** | Em lançamentos do alto de edifícios, somar ou igualar indevidamente a elevação da subida com a altura total, esquecendo a cota inicial $y_0$. | Sempre identifique a posição inicial $y_0$ no referencial. A altura máxima em relação ao solo é dada por $H_{total} = y_0 + \frac{v_0^2}{2g}$. O termo $\frac{v_0^2}{2g}$ representa apenas a distância percorrida acima do ponto de lançamento, e não em relação à base da edificação. |
| **Supor que Corpos de Massas Diferentes Atingem Alturas Diferentes no Vácuo** | Acreditar que uma esfera mais pesada lançada com a mesma velocidade que uma esfera leve subirá menos por ser "mais puxada" pela gravidade. | Pela conservação da energia mecânica ($mgh = \frac{1}{2}mv_0^2$) e pela Segunda Lei de Newton, a massa é cancelada algebricamente em ambos os membros. No vácuo, a altura máxima depende exclusivamente de $v_0^2 / (2g)$, sendo perfeitamente independente da massa do corpo arremessado. |

---

## Conexões Interdisciplinares

### 1. Engenharia Balística e Exploração Espacial (Foguetes Suborbitais)
O modelo de lançamento vertical constitui a base analítica preliminar da engenharia de foguetes de sondagem suborbitais (como os veículos brasileiros da família Sonda e VSB-30). Esses artefatos são lançados verticalmente para transportar cargas úteis científicas até a mesosfera e termosfera (altitudes entre $80 \text{ km}$ e $250 \text{ km}$) visando realizar experimentos biológicos e de cristalografia em regime de microgravidade temporária. O trajeto desses foguetes reproduz perfeitamente o problema em duas etapas cinemáticas: uma fase ativa propelida até o esgotamento do combustível, seguida por um lançamento vertical puramente balístico e simétrico até o ápice, onde a carga útil experimenta vários minutos de queda livre antes da reentrada atmosférica.

### 2. Biologia do Esporte e Fisiologia do Movimento (O Salto Vertical Humano)
No basquetebol, voleibol e salto em altura, o desempenho atlético depende criticamente da impulsão vertical. No momento em que os pés do esportista perdem o contato com o tablado da quadra, seu centro de massa passa a se mover estritamente em lançamento vertical livre sob a aceleração $g$. Um fenômeno perceptivo clássico é o chamado "efeito de suspensão no ar" (*hang time*) exibido por atletas de elite: o observador tem a vívida ilusão de que o jogador flutua no topo do salto. A cinemática explica esse fenômeno pela simetria da parábola $y \times t$: como a velocidade é mínima nas proximidades da altura máxima, o atleta passa mais da metade de todo o tempo de voo na faixa correspondente aos últimos 25% da altura superior de seu salto, propiciando a ilusão óptica de suspensão prolongada no ápice.

### 3. Termodinâmica e Conservação da Energia Mecânica
A reversibilidade e a simetria observadas no lançamento vertical no vácuo constituem a expressão mecânica da primeira lei da termodinâmica em sistemas conservativos: a energia não é criada nem destruída, apenas interconvertida entre cinética e potencial. Na realidade com atmosfera, contudo, a resistência do ar introduz forças dissipativas não conservativas: o trabalho do arrasto aerodinâmico converte energia mecânica em energia térmica de agitação molecular. Em consequência, no mundo atmosférico real, a simetria é rompida: o tempo de descida torna-se estritamente maior que o tempo de subida ($t_{descida} > t_{subida}$) e a velocidade de retorno ao solo é invariavelmente menor do que a velocidade de lançamento ($|v_{final}| < v_0$), evidenciando o papel da entropia em sistemas macroscópicos reais.

### 4. Astrofísica Comparada: Lançamentos em Outros Corpos Celestes
A formulação $H_{máx} = \frac{v_0^2}{2g}$ permite contrastar a dinâmica do movimento em diferentes mundos do Sistema Solar. Na Lua, onde a aceleração gravitacional é cerca de seis vezes menor que a terrestre ($g_{Lua} \approx 1,62 \text{ m/s}^2$) e inexiste atmosfera, um astronauta que realize um salto vertical com a mesma velocidade de desprendimento $v_0$ atingirá uma altura máxima seis vezes maior e permanecerá no ar durante um intervalo de tempo seis vezes mais longo do que na Terra. Em Marte, com $g_{Marte} \approx 3,72 \text{ m/s}^2$, o mesmo salto resultará em uma altura aproximadamente 2,6 vezes superior à terrestre, ilustrando a dependência inversamente proporcional da cinemática em relação ao campo atrator local.

---

## Resumo para Revisão

- **Definição:** Movimento vertical retilíneo de um corpo lançado para cima com velocidade inicial $v_0 > 0$, sob a ação exclusiva da aceleração gravitacional constante $\vec{g}$.
- **Fases do Movimento:**
  - *Subida:* Movimento Retilíneo Uniformemente Retardado com vetor velocidade apontando para cima e aceleração para baixo ($a = -g$).
  - *Ápice:* Inversão instantânea do movimento onde a velocidade escalar é nula ($v = 0$), mas a aceleração permanece constante ($a = -g$).
  - *Descida:* Movimento Retilíneo Uniformemente Acelerado com velocidade e aceleração apontando para baixo.
- **Equações Cinemáticas Fundamentais (Referencial para Cima):**
  - Função Horária da Velocidade: $v(t) = v_0 - g \cdot t$;
  - Função Horária da Posição: $y(t) = y_0 + v_0 \cdot t - \frac{1}{2} g \cdot t^2$;
  - Equação de Torricelli: $v^2 = v_0^2 - 2 \cdot g \cdot \Delta y$.
- **Fórmulas de Cúpula:**
  - Tempo de Subida: $t_s = \frac{v_0}{g}$;
  - Altura Máxima: $H_{máx} = \frac{v_0^2}{2g}$ (dependência estritamente quadrática com a velocidade inicial e independente da massa).
- **Propriedades da Simetria (Retorno ao Mesmo Nível):**
  - Tempo de subida igual ao tempo de descida: $t_{subida} = t_{descida} \implies t_{voo} = 2 \cdot t_s = \frac{2v_0}{g}$;
  - Módulos das velocidades iguais em mesma cota de altura: $|v_{subida}| = |v_{descida}|$;
  - Velocidade de retorno à base de lançamento: $v_{final} = -v_0$.
- **Assinaturas Gráficas:**
  - Posição versus tempo ($y \times t$): parábola côncava para baixo com vértice em $(t_s, H_{máx})$;
  - Velocidade versus tempo ($v \times t$): reta decrescente que cruza o eixo temporal em $t = t_s$;
  - Aceleração versus tempo ($a \times t$): reta horizontal constante na cota $-g$.
- [Próximo Objeto do Conhecimento: Lançamento Oblíquo no Vácuo e Decomposição Vetorial de Galileu](content/ensino-medio/1-serie/fisica/cap-06-lancamentos-bidimensionais/ebooks/fis1-c06-obj1-lancamento-obliquo.md)

---

## Referências

- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular: Educação é a Base**. Brasília: MEC, 2018.
- HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. **Fundamentos de Física, Volume 1: Mecânica**. 10. ed. Rio de Janeiro: LTC, 2016.
- NUSSENZVEIG, Herch Moysés. **Curso de Física Básica, Volume 1: Mecânica**. 5. ed. São Paulo: Blucher, 2013.
- RAMALHO JÚNIOR, Francisco; FERRARO, Nicolau Gilberto; TOLEDO, Paulo Antônio de Soares. **Os Fundamentos da Física, Volume 1: Mecânica**. 11. ed. São Paulo: Moderna, 2014.
- SEARS, Francis W.; ZEMANSKY, Mark W.; YOUNG, Hugh D.; FREEDMAN, Roger A. **Física I: Mecânica**. 14. ed. São Paulo: Pearson Education do Brasil, 2016.
- TIPLER, Paul A.; MOSCA, Gene. **Física para Cientistas e Engenheiros, Volume 1: Mecânica, Oscilações e Ondas, Termodinâmica**. 6. ed. Rio de Janeiro: LTC, 2009.

---

> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`fis1-c05-obj2-lancamento-vertical-exercicios.md`) utilizando a skill **Exercise Creator**.

---
série: "3ª Série - Ensino Médio"
disciplina: "Física"
unidade_temática: "Eletromagnetismo"
objeto_de_conhecimento: "Potencial Elétrico e Energia Potencial Eletrostática"
habilidades: "EM13CNT101, EM13CNT103, EM13CNT106"
pré-requisitos: "Vetor Campo Elétrico, Lei de Coulomb, Trabalho Mecânico e Energia Cinética"
nível_dificuldade: "Intermediário"
tempo_estimado_de_leitura: "25 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Potencial Elétrico", "Energia Potencial Eletrostática", "Volt", "Superfícies Equipotenciais", "Superposição Escalar"]
fonte_bibliografica: "BNCC (MEC, 2018); Alvarenga e Máximo (2018); Halliday, Resnick e Walker (2016); Tipler e Mosca (2009); Nussenzveig (2014); Sears e Zemansky (2016)"
---

# Potencial Elétrico e Energia Potencial Eletrostática

## Conceitos

### 1.1 A Transição da Mecânica Vetorial para a Abordagem Energética Escalar

O estudo inicial da Eletrostática apoia-se predominantemente em descrições de natureza vetorial: a força eletrostática entre corpos eletrizados, regida quantitativamente pela Lei de Coulomb, e o vetor campo elétrico, concebido por Michael Faraday como a modificação das propriedades físicas do espaço circundante às cargas fontes. Muito embora tais grandezas permitam uma análise determinística completa das interações entre partículas carregadas, sua aplicação prática exige manipulações trigonométricas complexas, decomposições cartesianas e álgebra vetorial contínua em duas ou três dimensões espaciais (Alvarenga; Máximo, 2018, p. 290).

Em configurações eletrostáticas que envolvem arranjos de múltiplas cargas elétricas ou trajetórias não retilíneas, o tratamento estritamente vetorial torna-se operacionalmente laborioso. Nesse cenário, o desenvolvimento conceitual da Física introduz uma formulação alternativa de excepcional elegância e poder preditivo: a abordagem energética baseada em grandezas escalares. Substituem-se os vetores força e campo pelas grandezas escalares Energia Potencial Eletrostática e Potencial Elétrico (Halliday; Resnick; Walker, 2016, p. 58).

Essa transição epistemológica espelha com rigor a evolução histórica da Mecânica Clássica. No domínio newtoniano, a introdução das grandezas escalares de trabalho mecânico, energia cinética e energia potencial gravitacional permitiu a elucidação de problemas de dinâmica sem a necessidade de integrar equações diferenciais vetoriais de força ao longo de cada ponto infinitesimal da trajetória. No eletromagnetismo, o princípio subjacente é análogo: a força eletrostática é uma força estritamente conservativa, o que assegura a existência de uma função de energia potencial bem definida para cada configuração geométrica de cargas (Nussenzveig, 2014, p. 44).

### 1.2 Natureza Conservativa da Força Eletrostática e Definição de Energia Potencial

Uma força mecânica é formalmente classificada como conservativa quando o trabalho realizado por ela sobre uma partícula que se desloca entre dois pontos quaisquer do espaço independe integralmente da trajetória percorrida pela partícula, dependendo unicamente das posições ocupadas no estado inicial e no estado final. De forma equivalente, o trabalho total realizado por uma força conservativa ao longo de qualquer circuito ou trajetória fechada que retorne à posição de partida é rigorosamente nulo (Sears et al., 2016, p. 750).

Como a Lei de Coulomb possui dependência funcional inversamente proporcional ao quadrado da distância entre os centros das cargas, com simetria estritamente central, a força elétrica pertence à classe das forças centrais newtonianas. Em qualquer campo de força dessa natureza, o trabalho mecânico $W_{AB}$ exercido pela força eletrostática ao transladar uma carga de teste entre duas coordenadas espaciais $A$ e $B$ pode ser expresso diretamente como a redução da energia potencial do sistema eletrostático:

$$W_{AB} = E_{pA} - E_{pB} = -\Delta E_p$$

Essa relação matemática expressa que, quando a força eletrostática atua a favor do movimento natural da carga realizando trabalho mecânico positivo ($W_{AB} > 0$), a energia potencial eletrostática armazenada na configuração espacial diminui proporcionalmente ($E_{pB} < E_{pA}$). Por outro lado, caso um operador ou agente externo desloque a carga contra as forças repulsivas ou atrativas do campo, realizando trabalho mecânico contra a força elétrica, a energia potencial do sistema se eleva, acumulando capacidade de realizar trabalho futuro (Tipler; Mosca, 2009, p. 728).

Para estabelecer valores numéricos absolutos para a energia potencial eletrostática de um sistema, a Física adota uma convenção universal de nível de referência nulo. Define-se que a energia potencial eletrostática entre partículas carregadas é convencionalmente igual a zero quando a distância mútua de separação entre elas tende ao infinito geométrico ($d \to \infty$):

$$E_p(\infty) = 0$$

Sob essa premissa fundamental, a energia potencial eletrostática $E_p$ de uma configuração de cargas em uma separação finita $d$ é operacionalmente definida como o trabalho que um agente mecânico externo deve executar, a velocidade escalar constante (sem variação de energia cinética), para transportar as cargas a partir de uma distância infinita até suas respectivas posições relativas definitivas (Halliday; Resnick; Walker, 2016, p. 60).

### 1.3 Energia Potencial Eletrostática de um Par de Cargas Puntiformes

Considere duas cargas elétricas puntiformes, $Q$ e $q$, localizadas no vácuo e inicialmente separadas por uma distância infinita. Mantendo a carga fonte $Q$ fixa em uma dada posição, aproxima-se gradualmente a carga de prova $q$ até que a distância mútua entre seus centros seja fixada no valor escalar $d$. No regime algébrico adotado para a educação básica e nos vestibulares nacionais, a expressão analítica que quantifica a energia potencial eletrostática $E_p$ armazenada nesse sistema de dois corpos pontuais é dada por:

$$E_p = \frac{k_0 \cdot Q \cdot q}{d}$$

Em que:
- $E_p$ representa a energia potencial eletrostática acumulada, expressa em Joules ($\text{J}$) no Sistema Internacional de Unidades (SI);
- $k_0$ é a constante eletrostática fundamental do meio, valendo no vácuo $k_0 \approx 9{,}0 \times 10^9\text{ N}\cdot\text{m}^2/\text{C}^2$;
- $Q$ e $q$ são os valores algébricos das cargas elétricas participantes, expressos em Coulombs ($\text{C}$), incluindo obrigatoriamente seus respectivos sinais matemáticos (positivo ou negativo);
- $d$ é a distância métrica de separação entre as cargas pontuais, expressa em metros ($\text{m}$).

A preservação dos sinais algébricos das cargas no cálculo de $E_p$ é indispensável para a correta interpretação física da estabilidade energética do sistema eletrostático (Alvarenga; Máximo, 2018, p. 292):

1. **Cargas de Mesmo Sinal ($Q \cdot q > 0$):** Caso ambas as cargas sejam simultaneamente positivas ($Q > 0$ e $q > 0$) ou simultaneamente negativas ($Q < 0$ e $q < 0$), o produto algébrico $Q \cdot q$ é estritamente positivo, resultando em uma energia potencial eletrostática positiva ($E_p > 0$). Fisicamente, duas cargas de mesmo sinal exercem repulsão mútua espontânea. Para reuni-las a partir de uma separação infinita até a distância finita $d$, uma força externa aplicada deve empurrá-las ativamente contra a repulsão eletrostática, injetando energia líquida no sistema. Se essas cargas forem liberadas do repouso, elas acelerarão espontaneamente em direções opostas, convertendo essa energia potencial positiva acumulada em energia cinética de movimento.
2. **Cargas de Sinais Opostos ($Q \cdot q < 0$):** Caso uma carga seja positiva e a outra negativa ($Q > 0$ e $q < 0$, ou vice-versa), o produto $Q \cdot q$ é estritamente negativo, gerando uma energia potencial eletrostática negativa ($E_p < 0$). Entre cargas de sinais contrários opera a atração coulombiana mútua. À medida que as cargas se aproximam do infinito para $d$, o próprio campo eletrostático realiza trabalho positivo acelerando a atração. Logo, para deter as cargas na distância de equilíbrio $d$ sem que ganhem velocidade descontrolada, o agente externo precisa exercer uma força de retenção que remove energia mecânica. Consequentemente, a configuração atrativa constitui um estado ligado (análogo ao potencial gravitacional de planetas e satélites), exigindo que se forneça trabalho externo positivo de fora para conseguir desmembrar o sistema e afastar as cargas novamente até o infinito (Sears et al., 2016, p. 753).

### 1.4 Energia Potencial Total de um Sistema com Múltiplas Cargas Puntiformes

Quando o sistema físico em análise é composto por mais de duas cargas pontuais discretas, digamos uma coleção de $N$ partículas eletrizadas $q_1, q_2, q_3, \dots, q_N$, a energia potencial eletrostática total $E_{p,\text{total}}$ é determinada pela aplicação do Princípio da Superposição Escalar. Como a energia é uma grandeza puramente escalar, a energia total da configuração equivale à soma aritmética simples das energias potenciais associadas a todos os pares independentes e não repetidos de cargas existentes na distribuição geométrica (Nussenzveig, 2014, p. 46):

$$E_{p,\text{total}} = \sum_{i < j} \frac{k_0 \cdot q_i \cdot q_j}{d_{ij}}$$

Para exemplificar, em um sistema constituído por exatamente três cargas puntiformes ($q_1, q_2$ e $q_3$) cujas distâncias mútuas relativas sejam $d_{12}, d_{13}$ e $d_{23}$, a energia potencial eletrostática armazenada na estrutura espacial é obtida avaliando-se os três pares possíveis de interação:

$$E_{p,\text{total}} = \frac{k_0 \cdot q_1 \cdot q_2}{d_{12}} + \frac{k_0 \cdot q_1 \cdot q_3}{d_{13}} + \frac{k_0 \cdot q_2 \cdot q_3}{d_{23}}$$

Essa grandeza escalar representa o trabalho mecânico líquido total que precisaria ser exercido por agentes externos para reunir todo o conjunto de partículas a partir de posições infinitamente remotas até suas posições relativas definitivas no espaço, montando a estrutura eletrostática partícula por partícula (Tipler; Mosca, 2009, p. 731).

### 1.5 O Potencial Elétrico ($V$): Conceito e Definição Operacional

Embora a energia potencial eletrostática seja uma ferramenta valiosa, ela expressa uma propriedade conjunta inerente a um par ou a um sistema coletivo de corpos eletrizados; ela não caracteriza isoladamente o estado físico de um ponto específico do espaço vazio. Para descrever a capacidade que uma dada região espacial possui de atribuir energia potencial a qualquer corpo carregado que nela seja posicionado, define-se o Potencial Elétrico (frequentemente simbolizado pela letra $V$) (Alvarenga; Máximo, 2018, p. 293).

De maneira conceitualmente idêntica à definição do vetor campo elétrico $\vec{E}$ como a força por unidade de carga ($\vec{E} = \frac{\vec{F}_e}{q}$), define-se operacionalmente o potencial elétrico $V$ em um ponto $P$ do espaço como a razão escalar entre a energia potencial eletrostática $E_p$ que uma partícula de teste adquire ao ser posicionada em $P$ e o próprio valor algébrico dessa carga de teste $q$:

$$V = \frac{E_p}{q}$$

O potencial elétrico é uma grandeza física estritamente escalar. Isso significa que, a cada ponto geométrico do espaço ao redor de corpos eletrizados, não associamos um vetor orientado por setas e componentes angulares, mas sim um único valor numérico escalar, dotado de módulo e sinal algébrico.

No Sistema Internacional de Unidades (SI), a unidade fundamental de potencial elétrico é obtida dividindo-se a unidade de energia (Joule) pela unidade de carga (Coulomb). Em homenagem ao físico italiano Alessandro Volta, inventor da pilha elétrica, essa razão recebe a denominação especial de Volt ($\text{V}$):

$$1\text{ Volt} = 1\text{ Joule por Coulomb} \quad \left(1\text{ V} = 1\text{ J/C}\right)$$

A interpretação física do Volt é direta e intuitiva: afirmar que determinado ponto do espaço possui um potencial elétrico de $12\text{ V}$ significa afirmar que qualquer carga de prova positiva de $1\text{ C}$ nele depositada adquirirá uma energia potencial eletrostática de $12\text{ Joules}$; se a carga de teste for de $2\text{ C}$, sua energia potencial será de $24\text{ Joules}$; e se nela for posicionada uma carga negativa de $-1\text{ C}$, a energia potencial do sistema será de $-12\text{ Joules}$ (Halliday; Resnick; Walker, 2016, p. 61).

### 1.6 Potencial Elétrico Gerado por uma Carga Puntiforme Isolada

Considere uma única carga elétrica pontual $Q$ fixa no vácuo, atuando como carga fonte isolada. Desejamos encontrar o valor do potencial elétrico $V$ produzido por essa carga em um ponto $P$ situado a uma distância escalar $d$. Substituindo a expressão da energia potencial eletrostática de duas cargas na definição operacional de potencial elétrico, temos:

$$V = \frac{E_p}{q} = \frac{\frac{k_0 \cdot Q \cdot q}{d}}{q}$$

Cancelando algebricamente a carga de prova $q$ presente no numerador e no denominador da fração, obtém-se a equação fundamental para o potencial elétrico de uma carga puntiforme no vácuo:

$$V = \frac{k_0 \cdot Q}{d}$$

A análise atenta dessa dedução matemática revela conclusões teóricas de relevância central para a Eletrostática escolar e universitária:

1. **Independência da Carga de Teste:** O potencial elétrico $V$ em determinado ponto depende com exclusividade da magnitude da carga geradora $Q$, do meio físico circundante (representado pela constante $k_0$) e da distância geométrica $d$ até o ponto considerado. Ele existe no ponto do espaço independentemente de haver ou não uma partícula de teste ali posicionada (Sears et al., 2016, p. 755).
2. **Dependência Hiperbólica com a Distância:** Enquanto o módulo do vetor campo elétrico varia inversamente com o quadrado da distância ($E \propto \frac{1}{d^2}$), o potencial elétrico diminui de modo bem mais suave, sendo inversamente proporcional à primeira potência da distância ($V \propto \frac{1}{d}$).
3. **Comportamento Algébrico dos Sinais:** O sinal algébrico da carga fonte $Q$ deve ser rigorosamente mantido na equação:
   - Carga fonte positiva ($Q > 0$): estabelece potenciais elétricos positivos ($V > 0$) em todos os pontos do espaço circundante. À medida que nos afastamos da carga positiva ($d$ aumenta), o potencial elétrico decresce continuamente em direção a zero.
   - Carga fonte negativa ($Q < 0$): estabelece potenciais elétricos negativos ($V < 0$) ao seu redor. À medida que a distância $d$ cresce, o valor de $V$ torna-se numericamente menos negativo, o que significa que o potencial elétrico se eleva algebricamente em direção a zero.

### 1.7 O Princípio da Superposição Escalar para o Potencial Elétrico

Em sistemas físicos constituídos por uma distribuição discreta de várias cargas pontuais $Q_1, Q_2, Q_3, \dots, Q_N$, a determinação do potencial elétrico total resultante $V_R$ em qualquer ponto $P$ do espaço circundante é consideravelmente mais simples do que o cálculo do campo elétrico vetorial resultante $\vec{E}_R$. 

Pelo Princípio da Superposição Escalar, o potencial elétrico resultante em $P$ é simplesmente a soma algébrica direta dos potenciais elétricos individuais gerados por cada uma das cargas componentes da distribuição, calculados como se as demais cargas não existissem (Nussenzveig, 2014, p. 48):

$$V_R = V_1 + V_2 + V_3 + \dots + V_N = \sum_{i=1}^{N} \frac{k_0 \cdot Q_i}{d_i}$$

Nessa formulação, cada distância $d_i$ representa a distância em linha reta da carga individual $Q_i$ até o ponto de teste $P$. Destaca-se enfaticamente que não há nenhuma necessidade de decompor grandezas em componentes ortogonais $x$ e $y$, nem de aplicar a lei dos cossenos ou identidades trigonométricas. Cada termo entra na conta acompanhado de seu respectivo sinal aritmético: cargas positivas somam valores positivos, ao passo que cargas negativas somam valores negativos (Alvarenga; Máximo, 2018, p. 295).

Dessa propriedade fundamental decorre um fenômeno de profundo impacto conceitual: a anulação do potencial elétrico em um ponto não acarreta a anulação do campo elétrico naquele mesmo ponto, e reciprocamente, a anulação do campo elétrico não implica potencial nulo (Tipler; Mosca, 2009, p. 733):
- **Exemplo de Potencial Nulo com Campo Não Nulo:** No ponto médio do segmento retilíneo que conecta duas cargas de mesmo módulo e sinais opostos (um dipolo elétrico $+Q$ e $-Q$), o potencial elétrico resultante é estritamente zero ($V_R = \frac{k_0 Q}{d} + \frac{k_0 (-Q)}{d} = 0$). Contudo, os vetores campo elétrico gerados por ambas as cargas apontam no mesmo sentido (da carga positiva em direção à carga negativa), somando-se construtivamente e gerando um vetor campo elétrico resultante não nulo e intenso no ponto médio.
- **Exemplo de Campo Nulo com Potencial Não Nulo:** No centro geométrico entre duas cargas idênticas de mesmo sinal ($+Q$ e $+Q$), os vetores campo elétrico possuem mesma intensidade, mesma direção e sentidos opostos, anulando-se mutuamente ($\vec{E}_R = \vec{0}$). No entanto, os potenciais elétricos são ambos positivos e somam-se algebricamente, resultando em um potencial eletrostático líquido elevado ($V_R = \frac{2 k_0 Q}{d} \neq 0$).

### 1.8 Relação entre Trabalho Mecânico e Diferença de Potencial (D.D.P.)

Quando uma carga puntiforme $q$ é deslocada entre dois pontos $A$ e $B$ imersos em um campo eletrostático, a variação da energia potencial eletrostática do sistema pode ser expressa em função dos potenciais elétricos de cada ponto:

$$E_{pA} = q \cdot V_A \quad \text{e} \quad E_{pB} = q \cdot V_B$$

Substituindo essas igualdades na definição de trabalho de uma força conservativa ($W_{AB} = E_{pA} - E_{pB}$), deduz-se a relação fundamental que conecta a dinâmica do movimento à diferença de potencial elétrico:

$$W_{AB} = q \cdot (V_A - V_B)$$

Define-se a diferença de potencial elétrico (frequentemente abreviada como d.d.p. ou tensão elétrica, indicada por $U$) entre os pontos $A$ e $B$ como:

$$U_{AB} = V_A - V_B$$

Logo:

$$W_{AB} = q \cdot U_{AB}$$

Essa equação evidencia a enorme utilidade do potencial elétrico na engenharia e na física aplicada: para determinar a quantidade de trabalho que a força elétrica realiza sobre uma partícula carregada ao longo de qualquer percurso entre dois pontos, basta conhecer a carga da partícula e os potenciais dos pontos inicial e final, tornando inteiramente prescindível o detalhamento minucioso da rota geométrica percorrida (Halliday; Resnick; Walker, 2016, p. 63).

### 1.9 Superfícies Equipotenciais e Topografia do Campo Elétrico

Denomina-se Superfície Equipotencial o lugar geométrico constituído por todos os pontos contíguos do espaço tridimensional que apresentam rigorosamente o mesmo valor de potencial elétrico ($V = \text{constante}$). Em representações gráficas bidimensionais, essas superfícies são delineadas por curvas ou linhas equipotenciais (Sears et al., 2016, p. 758).

As superfícies equipotenciais obedecem a propriedades geométricas e físicas universais:

1. **Trabalho Nulo ao Longo da Equipotencial:** Ao deslocar uma partícula eletrizada entre dois pontos quaisquer $A$ e $B$ pertencentes à mesma superfície equipotencial, o trabalho mecânico executado pela força eletrostática é identicamente zero:
   $$W_{AB} = q \cdot (V_A - V_B) = q \cdot (V - V) = 0$$
2. **Ortogonalidade entre Linhas de Força e Equipotenciais:** Em qualquer ponto do espaço, as linhas de força do vetor campo elétrico $\vec{E}$ cruzam as superfícies equipotenciais perpendicularmente, formando um ângulo de $90^\circ$ ($\pi/2\text{ rad}$). Se o vetor campo elétrico não fosse estritamente perpendicular à superfície equipotencial, ele possuiria uma componente tangencial diferente de zero paralela à superfície. Essa componente tangencial realizaria trabalho sobre qualquer carga deslocada tangencialmente ao longo da superfície, o que violaria a demonstração física de que o trabalho sobre a equipotencial é nulo. Logo, linhas de força e superfícies equipotenciais são rigorosamente ortogonais em todo o espaço (Nussenzveig, 2014, p. 50).
3. **Sentido das Linhas de Campo e Gradiente de Decaimento:** As linhas de força do campo elétrico apontam invariavelmente no sentido em que o potencial elétrico decresce, ou seja, partem de regiões com potenciais elétricos mais elevados em direção a regiões com potenciais elétricos progressivamente menores.
4. **Geometrias Característica dos Campos Elementares:**
   - Para uma carga puntiforme isolada $Q$, as superfícies equipotenciais configuram cascas esféricas concêntricas cujo centro geométrico coincide com a localização da carga. Em cortes planos, manifestam-se como círculos concêntricos. Conforme a distância radial aumenta, o afastamento entre as equipotenciais desenhadas em intervalos regulares de voltagem cresce progressivamente, refletindo a atenuação da intensidade do campo elétrico com a distância.
   - Em um Campo Elétrico Uniforme (CEU), caracterizado por linhas de força retilíneas, paralelas e equidistantes, as superfícies equipotenciais são planos geométricos paralelos e equidistantes entre si, situados em planos normais à direção do vetor campo elétrico.

### 1.10 Movimento Espontâneo de Cargas Livres no Campo Eletrostático

Quando partículas carregadas são abandonadas em repouso no interior de um campo eletrostático e ficam sujeitas exclusivamente à ação das forças elétricas, o Teorema da Conservação da Energia Mecânica assegura que os corpos tendem a evoluir espontaneamente para estados de menor energia potencial eletrostática, convertendo essa energia armazenada em energia cinética de movimento ($\Delta E_c > 0$ quando $\Delta E_p < 0$).

A análise analítica das variações energéticas estabelece regras universais para o sentido do movimento espontâneo (Alvarenga; Máximo, 2018, p. 297):
- **Partículas com Carga Positiva ($q > 0$):** Como a energia potencial é dada por $E_p = q \cdot V$ com $q$ positivo, a diminuição de $E_p$ exige que a carga se desloque para pontos onde o potencial elétrico seja menor. Portanto, sob ação exclusiva da força eletrostática, as cargas positivas abandonadas em repouso deslocam-se espontaneamente no sentido das linhas de força do campo elétrico, partindo de potenciais mais altos para potenciais mais baixos ($V_{\text{inicial}} > V_{\text{final}}$).
- **Partículas com Carga Negativa ($q < 0$):** Com $q$ negativo, a equação $E_p = q \cdot V$ inverte a proporcionalidade: para tornar a energia potencial eletrostática $E_p$ menor (mais negativa), o valor de $V$ deve aumentar. Dessa forma, as cargas elétricas negativas abandonadas em repouso deslocam-se espontaneamente no sentido contrário ao das linhas de força do campo elétrico, migrando de regiões de menor potencial para regiões de maior potencial elétrico ($V_{\text{inicial}} < V_{\text{final}}$).

Em ambos os casos, a energia potencial do sistema diminui espontaneamente e a energia cinética dos corpos aumenta, em perfeita consonância com os postulados gerais da termodinâmica e da mecânica clássica.

## Exemplos (Na Prática)

### Exemplo 1: Potencial e Energia Potencial no Campo de uma Carga Pontual Isolada

**Cenário Físico:** Uma partícula eletrizada puntiforme com carga elétrica positiva $Q = +6{,}0\ \mu\text{C}$ ($+6{,}0 \times 10^{-6}\text{ C}$) encontra-se fixada no vácuo, onde a constante eletrostática vale $k_0 = 9{,}0 \times 10^9\text{ N}\cdot\text{m}^2/\text{C}^2$. Dois pontos no espaço circundante, designados como ponto $A$ e ponto $B$, situam-se sobre uma mesma linha radial de afastamento, distanciados da carga fonte por $d_A = 0{,}20\text{ m}$ e $d_B = 0{,}60\text{ m}$, respectivamente.

Deseja-se determinar:
1. O potencial elétrico nos pontos $A$ e $B$;
2. A diferença de potencial elétrico $U_{AB} = V_A - V_B$ entre esses dois pontos;
3. A energia potencial eletrostática adquirida por uma carga de prova negativa $q = -2{,}0\ \text{nC}$ ($-2{,}0 \times 10^{-9}\text{ C}$) ao ser posicionada sucessivamente nos pontos $A$ e $B$;
4. O trabalho mecânico realizado pela força eletrostática durante o transporte dessa carga $q$ desde o ponto $A$ até o ponto $B$.

**Resolução Passo a Passo:**

*Etapa 1: Cálculo dos potenciais elétricos $V_A$ e $V_B$*
Aplicando a equação analítica do potencial de uma carga pontual para o ponto $A$:
$$V_A = \frac{k_0 \cdot Q}{d_A} = \frac{9{,}0 \times 10^9 \cdot 6{,}0 \times 10^{-6}}{0{,}20}$$
$$V_A = \frac{54 \times 10^3}{0{,}20} = 270 \times 10^3\text{ V} = 2{,}70 \times 10^5\text{ V}$$

Procedendo de forma análoga para o ponto $B$:
$$V_B = \frac{k_0 \cdot Q}{d_B} = \frac{9{,}0 \times 10^9 \cdot 6{,}0 \times 10^{-6}}{0{,}60}$$
$$V_B = \frac{54 \times 10^3}{0{,}60} = 90 \times 10^3\text{ V} = 9{,}0 \times 10^4\text{ V}$$

Observa-se que, como a carga fonte é positiva, o potencial decresce à medida que a distância radial aumenta ($V_A > V_B$).

*Etapa 2: Determinação da diferença de potencial $U_{AB}$*
$$U_{AB} = V_A - V_B = 270 \times 10^3\text{ V} - 90 \times 10^3\text{ V} = 180 \times 10^3\text{ V} = 1{,}80 \times 10^5\text{ V}$$

*Etapa 3: Cálculo das energias potenciais nos pontos $A$ e $B$*
Multiplicando o potencial elétrico de cada ponto pelo valor da carga de teste $q = -2{,}0 \times 10^{-9}\text{ C}$:
$$E_{pA} = q \cdot V_A = (-2{,}0 \times 10^{-9}\text{ C}) \cdot (2{,}70 \times 10^5\text{ V}) = -5{,}40 \times 10^{-4}\text{ J}$$
$$E_{pB} = q \cdot V_B = (-2{,}0 \times 10^{-9}\text{ C}) \cdot (9{,}0 \times 10^4\text{ V}) = -1{,}80 \times 10^{-4}\text{ J}$$

Análise teórica dos valores obtidos: Como a carga de teste é negativa e a carga fonte é positiva, as energias potenciais são negativas (sistema atrativo ligado). Note que $-5{,}40 \times 10^{-4}\text{ J}$ é algebricamente menor do que $-1{,}80 \times 10^{-4}\text{ J}$. Logo, a energia potencial em $A$ é menor do que em $B$ ($E_{pA} < E_{pB}$).

*Etapa 4: Trabalho mecânico da força eletrostática de $A$ para $B$*
Utilizando a relação fundamental de trabalho em função da d.d.p.:
$$W_{AB} = q \cdot (V_A - V_B) = (-2{,}0 \times 10^{-9}\text{ C}) \cdot (1{,}80 \times 10^5\text{ V}) = -3{,}60 \times 10^{-4}\text{ J}$$

Ou, pela variação direta da energia potencial:
$$W_{AB} = E_{pA} - E_{pB} = (-5{,}40 \times 10^{-4}\text{ J}) - (-1{,}80 \times 10^{-4}\text{ J}) = -3{,}60 \times 10^{-4}\text{ J}$$

Interpretação mecânica do sinal negativo: O trabalho realizado pela força elétrica sobre a carga negativa ao se afastar da carga positiva é resistente ($W_{AB} < 0$). Isso decorre do fato de a força eletrostática puxar a carga para dentro (atração), enquanto o deslocamento ocorre para fora. Consequentemente, para realizar esse deslocamento de $A$ até $B$, um operador externo precisa aplicar uma força direcionada para fora realizando trabalho positivo de $+3{,}60 \times 10^{-4}\text{ J}$ para superar a atração mútua.

---

### Exemplo 2: Superposição Escalar no Dipolo Elétrico e Linhas Equipotenciais

**Cenário Físico:** Duas partículas eletrizadas puntiformes de cargas opostas, $Q_1 = +4{,}0\ \mu\text{C}$ ($+4{,}0 \times 10^{-6}\text{ C}$) e $Q_2 = -4{,}0\ \mu\text{C}$ ($-4{,}0 \times 10^{-6}\text{ C}$), encontram-se fixas no vácuo ($k_0 = 9{,}0 \times 10^9\text{ N}\cdot\text{m}^2/\text{C}^2$), separadas por uma distância métrica $2a = 0{,}40\text{ m}$. Esse arranjo clássico constitui um dipolo elétrico ideal. 

Deseja-se determinar:
1. O potencial elétrico resultante no ponto médio $M$ do segmento retilíneo que conecta as duas cargas;
2. O potencial elétrico resultante em um ponto genérico $P$ situado sobre o plano mediatriz que divide o segmento das cargas a uma distância $h = 0{,}30\text{ m}$ acima do ponto $M$;
3. O potencial elétrico resultante em um ponto $C$ posicionado sobre a reta de alinhamento das cargas, localizado a uma distância de $0{,}10\text{ m}$ à direita da carga negativa $Q_2$.

**Resolução Passo a Passo:**

*Etapa 1: Análise do ponto médio $M$*
Como $M$ situa-se exatamente na metade da distância entre as cargas, as distâncias valem:
$$d_{1M} = 0{,}20\text{ m} \quad \text{e} \quad d_{2M} = 0{,}20\text{ m}$$
Aplicando o Princípio da Superposição Escalar para o potencial no ponto $M$:
$$V_M = V_{1M} + V_{2M} = \frac{k_0 \cdot Q_1}{d_{1M}} + \frac{k_0 \cdot Q_2}{d_{2M}}$$
$$V_M = \frac{9{,}0 \times 10^9 \cdot (+4{,}0 \times 10^{-6})}{0{,}20} + \frac{9{,}0 \times 10^9 \cdot (-4{,}0 \times 10^{-6})}{0{,}20}$$
$$V_M = (+1{,}80 \times 10^5\text{ V}) + (-1{,}80 \times 10^5\text{ V}) = 0\text{ V}$$

O potencial eletrostático resultante no ponto médio $M$ é rigorosamente nulo.

*Etapa 2: Análise do ponto $P$ no plano mediatriz*
Pelo Teorema de Pitágoras no triângulo retângulo formado pela metade da distância ($0{,}20\text{ m}$) e a altura perpendicular ($0{,}30\text{ m}$), a distância de cada uma das cargas até o ponto $P$ é idêntica:
$$d_{1P} = d_{2P} = \sqrt{(0{,}20)^2 + (0{,}30)^2} = \sqrt{0{,}04 + 0{,}09} = \sqrt{0{,}13}\text{ m}$$
Como as distâncias são estritamente iguais ($d_{1P} = d_{2P} = d$) e as cargas são simétricas em módulo e contrárias em sinal ($Q_1 = -Q_2$), a superposição resulta em:
$$V_P = \frac{k_0 \cdot Q_1}{d} + \frac{k_0 \cdot Q_2}{d} = \frac{k_0}{d} \cdot (Q_1 + Q_2) = \frac{k_0}{d} \cdot (4{,}0 \times 10^{-6} - 4{,}0 \times 10^{-6}) = 0\text{ V}$$

Essa dedução demonstra formalmente que todo o plano mediatriz perpendicular ao eixo de um dipolo elétrico simétrico constitui uma superfície equipotencial plana com potencial constante igual a zero ($V = 0\text{ V}$). Qualquer carga deslocada sobre esse plano mediatriz não experimentará variação de energia potencial nem exigirá trabalho eletrostático líquido.

*Etapa 3: Análise do ponto colinear $C$ à direita de $Q_2$*
O ponto $C$ encontra-se a uma distância $d_{2C} = 0{,}10\text{ m}$ da carga $Q_2$. Sua distância até a carga $Q_1$ corresponde à soma da distância interatômica com a distância externa:
$$d_{1C} = 0{,}40\text{ m} + 0{,}10\text{ m} = 0{,}50\text{ m}$$
Calculando a contribuição escalar de cada carga:
$$V_{1C} = \frac{9{,}0 \times 10^9 \cdot (+4{,}0 \times 10^{-6})}{0{,}50} = \frac{36 \times 10^3}{0{,}50} = +7{,}20 \times 10^4\text{ V}$$
$$V_{2C} = \frac{9{,}0 \times 10^9 \cdot (-4{,}0 \times 10^{-6})}{0{,}10} = \frac{-36 \times 10^3}{0{,}10} = -36 \times 10^4\text{ V} = -3{,}60 \times 10^5\text{ V}$$
Somando algebricamente as duas parcelas:
$$V_C = V_{1C} + V_{2C} = (+7{,}20 \times 10^4\text{ V}) + (-36{,}0 \times 10^4\text{ V}) = -28{,}8 \times 10^4\text{ V} = -2{,}88 \times 10^5\text{ V}$$

O potencial resultante no ponto $C$ é acentuadamente negativo, refletindo a proximidade espacial imediata da carga fonte negativa $Q_2$.

---

### Exemplo 3: Energia Total de Montagem de uma Estrutura Triangular de Cargas

**Cenário Físico:** Três pequenas esferas condutoras pontuais, denominadas $q_1, q_2$ e $q_3$, são posicionadas nos vértices de um triângulo equilátero rígido com lados medindo $L = 0{,}30\text{ m}$ no vácuo ($k_0 = 9{,}0 \times 10^9\text{ N}\cdot\text{m}^2/\text{C}^2$). Os valores das cargas são dados por:
- $q_1 = +2{,}0\ \mu\text{C} = +2{,}0 \times 10^{-6}\text{ C}$
- $q_2 = +5{,}0\ \mu\text{C} = +5{,}0 \times 10^{-6}\text{ C}$
- $q_3 = -4{,}0\ \mu\text{C} = -4{,}0 \times 10^{-6}\text{ C}$

Deseja-se determinar:
1. A energia potencial eletrostática associada a cada um dos três pares independentes de partículas;
2. A energia potencial eletrostática total $E_{p,\text{total}}$ armazenada nessa configuração espacial;
3. O trabalho que um agente mecânico externo precisou realizar para reunir e fixar essas cargas nos vértices do triângulo a partir do repouso no infinito.

**Resolução Passo a Passo:**

*Etapa 1: Cálculo da energia de cada par de interação*
Como todos os vértices distam igualmente por $L = 0{,}30\text{ m}$, calculamos:

- Par $(q_1, q_2)$:
$$E_{p12} = \frac{k_0 \cdot q_1 \cdot q_2}{L} = \frac{9{,}0 \times 10^9 \cdot (+2{,}0 \times 10^{-6}) \cdot (+5{,}0 \times 10^{-6})}{0{,}30}$$
$$E_{p12} = \frac{9{,}0 \times 10^9 \cdot 10{,}0 \times 10^{-12}}{0{,}30} = \frac{9{,}0 \times 10^{-2}}{0{,}30} = +0{,}30\text{ J}$$

- Par $(q_1, q_3)$:
$$E_{p13} = \frac{k_0 \cdot q_1 \cdot q_3}{L} = \frac{9{,}0 \times 10^9 \cdot (+2{,}0 \times 10^{-6}) \cdot (-4{,}0 \times 10^{-6})}{0{,}30}$$
$$E_{p13} = \frac{9{,}0 \times 10^9 \cdot (-8{,}0 \times 10^{-12})}{0{,}30} = \frac{-7{,}2 \times 10^{-2}}{0{,}30} = -0{,}24\text{ J}$$

- Par $(q_2, q_3)$:
$$E_{p23} = \frac{k_0 \cdot q_2 \cdot q_3}{L} = \frac{9{,}0 \times 10^9 \cdot (+5{,}0 \times 10^{-6}) \cdot (-4{,}0 \times 10^{-6})}{0{,}30}$$
$$E_{p23} = \frac{9{,}0 \times 10^9 \cdot (-20{,}0 \times 10^{-12})}{0{,}30} = \frac{-18{,}0 \times 10^{-2}}{0{,}30} = -0{,}60\text{ J}$$

*Etapa 2: Soma da energia potencial total da configuração*
$$E_{p,\text{total}} = E_{p12} + E_{p13} + E_{p23}$$
$$E_{p,\text{total}} = (+0{,}30\text{ J}) + (-0{,}24\text{ J}) + (-0{,}60\text{ J}) = +0{,}30\text{ J} - 0{,}84\text{ J} = -0{,}54\text{ J}$$

*Etapa 3: Interpretação mecânica do trabalho de montagem*
Como o referencial de energia potencial no infinito é adotado como zero ($E_{p,\text{inicial}} = 0$), o trabalho executado pelo agente externo ($W_{\text{ext}}$) para aproximar as cargas com velocidade praticamente nula equivale à variação de energia potencial:
$$W_{\text{ext}} = \Delta E_p = E_{p,\text{total}} - 0 = -0{,}54\text{ J}$$
O sinal negativo indica que a montagem dessa distribuição específica é dominada por termos de atração líquida. Ao se aproximarem, as atrações exercidas pela carga negativa $q_3$ superaram a repulsão entre $q_1$ e $q_2$, de modo que o campo elétrico realizou trabalho positivo durante o processo de acomodação. Consequentemente, para desmontar completamente o sistema e afastar todas as três cargas de volta ao infinito, agentes mecânicos externos deverão obrigatoriamente fornecer $+0{,}54\text{ Joules}$ de energia positiva à estrutura.

---

### Exemplo 4: Trabalho Eletrostático entre Equipotenciais e Conservação da Energia Mecânica

**Cenário Físico:** Uma região do espaço apresenta um conjunto de superfícies equipotenciais esféricas concêntricas geradas por uma blindagem condutora. As superfícies são identificadas pelos seguintes valores de potencial elétrico:
- Superfície $S_1$: $V_1 = +250\text{ V}$
- Superfície $S_2$: $V_2 = +180\text{ V}$
- Superfície $S_3$: $V_3 = +100\text{ V}$

Uma partícula puntiforme portando carga elétrica positiva $q = +5{,}0\ \mu\text{C}$ ($+5{,}0 \times 10^{-6}\text{ C}$) e massa inercial $m = 2{,}5 \times 10^{-5}\text{ kg}$ é abandonada do repouso ($v_A = 0$) em um ponto $A$ situado sobre a superfície equipotencial $S_1$. Desprezando qualquer efeito gravitacional ou dissipativo, a partícula move-se sob ação exclusiva do campo eletrostático até atingir um ponto $B$ localizado sobre a superfície $S_3$.

Deseja-se determinar:
1. O trabalho mecânico realizado pela força elétrica sobre a partícula ao longo da trajetória de $A$ até $B$;
2. A velocidade escalar final $v_B$ da partícula ao cruzar a superfície equipotencial $S_3$;
3. Se o trabalho seria diferente caso a partícula tivesse seguido uma rota sinuosa ou espiralada entre os mesmos pontos $A$ e $B$.

**Resolução Passo a Passo:**

*Etapa 1: Cálculo do trabalho da força eletrostática*
Aplicando a equação fundamental que relaciona trabalho e potenciais elétricos:
$$W_{AB} = q \cdot (V_A - V_B)$$
Identificando os potenciais das superfícies correspondentes: $V_A = V_1 = +250\text{ V}$ e $V_B = V_3 = +100\text{ V}$.
$$W_{AB} = (5{,}0 \times 10^{-6}\text{ C}) \cdot (250\text{ V} - 100\text{ V})$$
$$W_{AB} = (5{,}0 \times 10^{-6}\text{ C}) \cdot (150\text{ V}) = 7{,}5 \times 10^{-4}\text{ J}$$

Como a carga é positiva e deslocou-se espontaneamente para um potencial mais baixo, o trabalho da força eletrostática é positivo (trabalho motor), indicando que o campo elétrico acelerou a partícula.

*Etapa 2: Determinação da velocidade final pela conservação da energia*
Pelo Teorema da Energia Cinética, o trabalho de todas as forças que atuam sobre a partícula iguala-se à variação de sua energia cinética:
$$W_{AB} = \Delta E_c = E_{cB} - E_{cA}$$
Como a partícula partiu do repouso no ponto $A$, temos $E_{cA} = 0$:
$$W_{AB} = \frac{1}{2} m v_B^2$$
Substituindo os valores conhecidos de massa e trabalho:
$$7{,}5 \times 10^{-4}\text{ J} = \frac{1}{2} \cdot (2{,}5 \times 10^{-5}\text{ kg}) \cdot v_B^2$$
Multiplicando ambos os membros por 2 e dividindo pela massa $m$:
$$v_B^2 = \frac{2 \cdot (7{,}5 \times 10^{-4})}{2{,}5 \times 10^{-5}} = \frac{1{,}50 \times 10^{-3}}{2{,}5 \times 10^{-5}} = \frac{150 \times 10^{-5}}{2{,}5 \times 10^{-5}} = 60$$
Extraindo a raiz quadrada:
$$v_B = \sqrt{60} \approx 7{,}75\text{ m/s}$$

A partícula atinge a terceira superfície equipotencial com velocidade escalar de aproximadamente $7{,}75\text{ m/s}$.

*Etapa 3: Análise da influência da rota percorrida*
A força eletrostática é rigorosamente conservativa. Consequentemente, o trabalho realizado sobre a carga depende única e exclusivamente do potencial elétrico da superfície equipotencial de partida ($V_A$) e do potencial elétrico da superfície equipotencial de chegada ($V_B$). Seja a trajetória retilínea, parabólica, espiralada ou curvilínea arbitrária, o trabalho total computado entre $A$ e $B$ permanecerá invariável e estritamente igual a $7{,}5 \times 10^{-4}\text{ J}$.

## Erros Comuns

| Padrão de Erro | Explicação | Raciocínio Corretivo |
|---|---|---|
| Tratar o Potencial Elétrico como Vetor | Tentar decompor o potencial em eixos cartesianos ($V_x, V_y$) ou aplicar a regra do paralelogramo e trigonometria vetorial para somar potenciais de múltiplas cargas. | O potencial elétrico é uma grandeza puramente escalar. O cálculo do potencial resultante exige apenas a soma aritmética dos termos, preservando os sinais positivo e negativo de cada carga ($V_R = \sum V_i$), sem necessidade de vetores ou ângulos. |
| Omitir os Sinais das Cargas na Fórmula do Potencial | Utilizar o módulo da carga $|Q|$ na equação $V = \frac{k_0 Q}{d}$, calculando valores de potencial sempre positivos mesmo para cargas fontes negativas. | O potencial elétrico de cargas pontuais não utiliza módulo. Cargas positivas geram potenciais positivos ($V > 0$), enquanto cargas negativas produzem potenciais negativos ($V < 0$). O sinal matemático reflete se a região atrai ou repele cargas de teste. |
| Confundir Potencial Elétrico ($V$) com Energia Potencial Eletrostática ($E_p$) | Tratar $V$ e $E_p$ como sinônimos intercambiáveis, expressando ambos em Joules ou ambos em Volts. | A energia potencial eletrostática ($E_p$) é uma propriedade de um conjunto de cargas e mede-se em Joules ($\text{J}$). O potencial elétrico ($V$) é uma propriedade local de um ponto do espaço por unidade de carga e mede-se em Volts ($1\text{ V} = 1\text{ J/C}$), relacionando-se por $E_p = q \cdot V$. |
| Assumir que Campo Nulo Implica Potencial Nulo (e vice-versa) | Concluir precipitadamente que em pontos onde o vetor campo elétrico é zero ($\vec{E} = \vec{0}$), o potencial elétrico deve ser zero ($V = 0$), ou que onde $V = 0$ o campo deve se anular. | O campo elétrico depende do equilíbrio vetorial das forças por unidade de carga, enquanto o potencial é a soma escalar das energias por unidade de carga. No centro entre duas cargas idênticas positivas, $\vec{E} = \vec{0}$, mas $V > 0$. No ponto médio de um dipolo elétrico, $V = 0$, mas $\vec{E} \neq \vec{0}$. |
| Imaginar que o Trabalho Eletrostático Depende do Comprimento da Trajetória | Supor que percorrer um caminho mais longo ou sinuoso entre duas superfícies equipotenciais consome mais trabalho da força elétrica do que uma trajetória retilínea direta. | O campo eletrostático é rigorosamente conservativo. O trabalho depende exclusivamente da diferença de potencial entre os pontos inicial e final ($W = q \cdot \Delta V$). O comprimento ou a forma da trajetória percorrida não alteram a quantidade de trabalho mecânico realizado pelo campo. |

## Conexões Interdisciplinares

### Biofísica e Neurofisiologia: O Potencial de Ação e a Membrana Celular

No corpo humano e em todos os organismos vertebrados, os conceitos de potencial elétrico e energia potencial eletrostática são os pilares de sustentação da transmissão de informações pelo sistema nervoso. Todas as células vivas, em especial neurônios e fibras musculares cardíacas, mantêm uma diferença de potencial elétrico contínua através de sua membrana plasmática lipídica semipermeável. Esse fenômeno é conhecido como potencial de repouso da membrana (Alvarenga; Máximo, 2018, p. 299).

Por meio da ação bioquímica de proteínas transportadoras ativas denominadas bombas de sódio-potássio ($\text{Na}^+/\text{K}^+$-ATPase), a célula expulsa ativamente três íons de sódio ($\text{Na}^+$) para cada dois íons de potássio ($\text{K}^+$) que internaliza, consumindo moléculas de adenosina trifosfato (ATP). Esse desbalanço contínuo de cargas iônicas gera um acúmulo de cargas positivas na face externa da membrana e uma predominância de cargas negativas relativas na face interna citoplasmática. A diferença de potencial eletrostático resultante através da membrana celular atinge tipicamente $-70\text{ mV}$ ($-0{,}070\text{ V}$).

Quando o neurônio recebe um estímulo elétrico ou químico que ultrapassa o limiar de despolarização, canais iônicos de sódio controlados por voltagem abrem-se subitamente. Íons $\text{Na}^+$ positivos fluem espontaneamente para o interior celular, movidos tanto pela diferença de concentração quanto pelo gradiente de potencial elétrico, despolarizando a membrana e elevando o potencial local transitoriamente para cerca de $+30\text{ mV}$. Esse pulso eletroquímico autopropagado, denominado potencial de ação, percorre o axônio a velocidades de até $120\text{ m/s}$, constituindo o suporte físico de todo pensamento, sensação sensorial e comando motor (Halliday; Resnick; Walker, 2016, p. 65).

### Eletroquímica: Potenciais de Eletrodo e a Força Eletromotriz de Pilhas

Na Química Geral e na Eletroquímica, as reações espontâneas de oxirredução dependem intrinsecamente da variação de energia potencial eletrostática dos elétrons transferidos entre espécies químicas de diferentes eletronegatividades. Em uma célula galvânica ou pilha eletroquímica comercial, a capacidade de gerar corrente elétrica em um circuito externo decorre diretamente da diferença de potencial eletroquímico existente entre o ânodo (polo de oxidação) e o cátodo (polo de redução) (Sears et al., 2016, p. 762).

A IUPAC padroniza a Tabela de Potenciais Padrão de Redução ($E^\circ$), medida em Volts a $25^\circ\text{C}$ e sob pressão de $1\text{ atm}$, adotando como referencial nulo arbitrário o Eletrodo Padrão de Hidrogênio ($E^\circ_{\text{H}^+/\text{H}_2} = 0{,}00\text{ V}$). Espécies com potencial padrão mais elevado (como o cátion cobre $\text{Cu}^{2+}$, com $E^\circ = +0{,}34\text{ V}$) possuem afinidade energética espontânea para capturar elétrons em relação a espécies com menor potencial de redução (como o zinco metálico $\text{Zn}$, cujo potencial é $-0{,}76\text{ V}$). A diferença de potencial da pilha de Daniell resulta em uma voltagem nominal de $U = +0{,}34 - (-0{,}76) = 1{,}10\text{ V}$, evidenciando que cada Coulomb de carga eletrônica que flui pelo circuito transporta $1{,}10\text{ Joules}$ de energia química convertida em energia eletrostática disponível para realização de trabalho útil.

### Diagnóstico Clínico: Eletrocardiograma (ECG) e Mapeamento de Superfícies Equipotenciais

Na medicina contemporânea, técnicas de monitoramento eletrofisiológico como o Eletrocardiograma (ECG) e o Eletroencefalograma (EEG) representam aplicações diretas da detecção de diferenças de potencial elétrico na superfície cutânea humana. Durante o ciclo cardíaco mecânico, a despolarização e repolarização rítmicas das células do miocárdio produzem variações na distribuição espacial de cargas iônicas nos tecidos corporais condutores.

O coração atua como um dipolo elétrico tridimensional dinâmico, cujo vetor momento dipolar muda continuamente de orientação e magnitude ao longo de cada batimento. Esse dipolo móvel estabelece superfícies equipotenciais que se propagam por todo o volume condutor do tórax, atingindo a pele. Ao posicionar eletrodos metálicos em pontos anatômicos estratégicos do tórax e membros do paciente, os aparelhos medem as diferenças de potencial elétrico instantâneas (da ordem de milivolts) entre pares de eletrodos. As curvas registradas (ondas P, complexo QRS e onda T) fornecem aos médicos dados diagnósticos sobre arritmias, bloqueios atrioventriculares e isquemias miocárdicas sem necessidade de intervenção cirúrgica (Nussenzveig, 2014, p. 52).

### Engenharia Ambiental e Industrial: Precipitadores Eletrostáticos

Na indústria pesada, termoelétricas e fábricas de cimento, a dispersão atmosférica de fuligem, cinzas tóxicas e micropartículas sólidas é mitigada pelo uso de precipitadores eletrostáticos industriais. Esses dispositivos utilizam fortes gradientes de potencial elétrico para capturar partículas poluentes antes de sua liberação pelas chaminés.

No interior dos precipitadores, fios metálicos finos são mantidos a potenciais elétricos negativos extremamente elevados (geralmente entre $-40\text{ kV}$ e $-100\text{ kV}$) em relação a placas coletoras metálicas aterradas ($V = 0\text{ V}$). O campo elétrico intenso nas proximidades dos fios ioniza as moléculas do ar circundante, gerando uma descarga de corona. Elétrons livres aderem às partículas sólidas de poeira e fumaça que ascendem pela chaminé, conferindo-lhes carga elétrica líquida negativa. Sob a ação da força eletrostática, essas partículas carregadas aceleram espontaneamente em direção aos potenciais elétricos maiores das placas coletoras aterradas, aderindo a elas e atingindo eficiências de retenção de particulados superiores a $99\%$, o que previne danos respiratórios em populações urbanas adjacentes (Tipler; Mosca, 2009, p. 738).

## Resumo para Revisão

- **Energia Potencial Eletrostática ($E_p$):** Grandeza física escalar expressa em Joules ($\text{J}$), que quantifica a energia armazenada na interação coulombiana entre cargas pontuais. Para duas cargas pontuais no vácuo, é dada por $E_p = \frac{k_0 Q q}{d}$, adotando o infinito como nível de referência nulo ($E_p(\infty) = 0$). É positiva para cargas de mesmo sinal (repulsão) e negativa para cargas de sinais contrários (atração).
- **Potencial Elétrico ($V$):** Grandeza escalar intrínseca a cada ponto do campo elétrico, definida operacionalmente por $V = \frac{E_p}{q}$. Para uma carga puntiforme isolada no vácuo, expressa-se por $V = \frac{k_0 Q}{d}$, medida em Volts ($1\text{ V} = 1\text{ J/C}$). Cargas positivas estabelecem potenciais positivos ($V > 0$); cargas negativas geram potenciais negativos ($V < 0$).
- **Princípio da Superposição Escalar:** O potencial resultante de um conjunto de cargas pontuais discretas é obtido pela soma aritmética direta dos potenciais gerados por cada carga individual ($V_R = \sum V_i$), preservando rigorosamente os sinais algébricos das cargas sem qualquer necessidade de decomposição vetorial.
- **Diferença de Potencial (D.D.P.) e Trabalho:** O trabalho exercido pela força elétrica conservativa ao transportar uma carga $q$ entre dois pontos $A$ e $B$ é dado por $W_{AB} = q \cdot (V_A - V_B) = q \cdot U_{AB}$, sendo rigorosamente independente da forma geométrica da trajetória percorrida.
- **Superfícies Equipotenciais:** Regiões tridimensionais constituídas por pontos com idêntico potencial elétrico ($V = \text{constante}$). As linhas de força do campo elétrico cruzam as superfícies equipotenciais ortogonalmente em todos os pontos e apontam invariavelmente no sentido do potencial decrescente.
- **Movimento Espontâneo:** Cargas elétricas positivas abandonadas do repouso deslocam-se espontaneamente no sentido das linhas de campo em direção a potenciais menores ($V$ decrescente). Cargas elétricas negativas abandonadas do repouso deslocam-se espontaneamente no sentido contrário às linhas de campo em direção a potenciais maiores ($V$ crescente). Em ambos os casos, a energia potencial do sistema é minimizada.
- [Capítulo 03 - Objeto 02: Trabalho da Força Elétrica em Campo Elétrico Uniforme e Relação U = E·d](fis3-c03-obj2-trabalho-campo-uniforme.md)

---
## Referências

- ALVARENGA, Beatriz; MÁXIMO, Antônio. Física: Ensino Médio. 2. ed. São Paulo: Scipione, 2018. v. 3.
- BRASIL. Ministério da Educação. Base Nacional Comum Curricular: Educação é a Base. Brasília: MEC/SEB, 2018.
- HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. Fundamentos de Física: Eletromagnetismo. 10. ed. Rio de Janeiro: LTC, 2016. v. 3.
- NUSSENZVEIG, H. Moysés. Curso de Física Básica: Eletromagnetismo. 2. ed. São Paulo: Blucher, 2014. v. 3.
- SEARS, Francis W.; ZEMANSKY, Mark W.; YOUNG, Hugh D.; FREEDMAN, Roger A. Física III: Eletromagnetismo. 14. ed. São Paulo: Pearson Education do Brasil, 2016.
- TIPLER, Paul A.; MOSCA, Gene. Física para Cientistas e Engenheiros: Eletricidade e Magnetismo, Óptica. 6. ed. Rio de Janeiro: LTC, 2009. v. 2.

---
> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`fis3-c03-obj1-potencial-energia-eletrica-exercicios.md`) utilizando a skill **Exercise Creator**.

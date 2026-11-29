---
série: "1ª Série do Ensino Médio"
disciplina: "Física"
unidade_temática: "Cinemática e Dinâmica"
objeto_de_conhecimento: "MCU e MCUV: Funções Horárias e Transmissão de Movimento"
habilidades: "EM13CNT101, EM13CNT204"
pré-requisitos: "Grandezas Angulares, Movimento Uniforme e Movimento Uniformemente Variado"
nível_dificuldade: "Intermediário"
tempo_estimado_de_leitura: "35 minutos"
status_de_revisao: "Homologado"
palavras_chave: ["Movimento Circular Uniforme", "Movimento Circular Uniformemente Variado", "Função Horária Angular", "Aceleração Centrípeta", "Aceleração Tangencial", "Transmissão de Movimento", "Engrenagens"]
fonte_bibliografica: "BNCC (2018); Halliday, Resnick & Walker (2016); Ramalho, Ferraro & Soares (2014); Sears & Zemansky (2016); Tipler & Mosca (2009)"
---

# MCU e MCUV: Funções Horárias e Transmissão de Movimento

## Conceitos

### 1. Introdução aos Movimentos Curvilíneos e Contextualização Curricular
Na cinemática escalar elementar, os primeiros modelos teóricos apresentados aos estudantes concentram-se em trajetórias retilíneas unidimensionais. Todavia, a observação do mundo real e a análise das aplicações tecnológicas revelam que a imensa maioria dos movimentos ocorre ao longo de trajetórias curvilíneas, dentre as quais as trajetórias circulares ocupam papel de destaque absoluto. Desde o funcionamento de motores elétricos, turbinas hidráulicas, rodas-gigantes e sistemas de transmissão por correntes e engrenagens, até a dinâmica orbital de satélites e planetas, a descrição precisa de corpos em rotação é indispensável para a formação científica no Ensino Médio.

De acordo com as diretrizes da Base Nacional Comum Curricular (Brasil, 2018, p. 548), o estudo da física deve capacitar o educando a construir modelos explicativos consistentes, quantificar variáveis físicas essenciais e prever o comportamento de sistemas mecânicos do cotidiano e do setor produtivo. Para cumprir essa meta pedagógica, este e-book estabelece a transição formal da cinemática linear para a cinemática angular, investigando em detalhes o Movimento Circular Uniforme (MCU), o Movimento Circular Uniformemente Variado (MCUV) e os métodos de transmissão mecânica de rotações por meio de álgebra acessível ao Ensino Médio, sem recorrer ao cálculo infinitesimal superior.

---

### 2. Movimento Circular Uniforme (MCU)

#### 2.1. Definição Física e Grandezas Fundamentais
O Movimento Circular Uniforme (MCU) é definido como aquele em que um ponto material percorre uma trajetória circular mantendo constante o módulo de sua velocidade escalar linear, isto é, $v = \text{constante} \neq 0$. Consequentemente, o módulo de sua velocidade angular $\omega$ também permanece rigorosamente constante ao longo do tempo (Ramalho et al., 2014, p. 142).

Por se tratar de um movimento com repetição regular de posições em intervalos de tempos iguais, o MCU é classificado como um movimento periódico. Duas grandezas físicas de extrema relevância descrevem essa periodicidade:
- **Período ($T$):** é o menor intervalo de tempo necessário para que o móvel complete uma volta inteira (uma revolução completa). Sua unidade no Sistema Internacional (SI) é o segundo ($s$).
- **Frequência ($f$):** representa o número de voltas completas efetuadas pelo móvel por unidade de tempo. Sua unidade no SI é o hertz ($Hz$), equivalente a voltas por segundo ($s^{-1}$). No contexto técnico e industrial, é bastante comum expressar a frequência em rotações por minuto ($rpm$), exigindo a conversão imediata para o SI: $1\text{ Hz} = 60\text{ rpm}$, ou equivalentemente, $f(\text{Hz}) = \frac{f(\text{rpm})}{60}$.

A conexão matemática entre período e frequência decorre diretamente de suas definições:
$$f = \frac{1}{T} \quad \Longleftrightarrow \quad T = \frac{1}{f}$$

#### 2.2. Velocidade Angular e Relação com a Velocidade Linear
Em uma revolução completa, a partícula percorre um deslocamento angular de $\Delta\theta = 2\pi\text{ rad}$ no intervalo de tempo de um período ($\Delta t = T$). Assim, a velocidade angular $\omega$ é dada por:
$$\omega = \frac{\Delta\theta}{\Delta t} = \frac{2\pi}{T} = 2\pi f$$
A unidade de $\omega$ no SI é o radiano por segundo ($rad/s$).

Sabendo que o comprimento total percorrido em uma volta é o perímetro da circunferência de raio $R$, dado por $\Delta s = 2\pi R$, a velocidade escalar linear $v$ relaciona-se com o período e a frequência através da expressão:
$$v = \frac{2\pi R}{T} = 2\pi f R$$
Substituindo a definição de $\omega$ nessa equação linear, obtém-se a relação fundamental entre a velocidade linear periférica e a velocidade angular:
$$v = \omega \cdot R$$
Essa equação evidencia que, para uma mesma velocidade angular $\omega$, pontos mais distantes do centro de rotação (com maior raio $R$) desenvolvem velocidades lineares tangenciais proporcionalmente maiores.

#### 2.3. Aceleração Centrípeta: Variação Vetorial da Velocidade
Um dos equívocos conceituais mais frequentes entre os estudantes é supor que, no MCU, a aceleração total do corpo é nula pelo fato de a velocidade escalar ser constante ($v = \text{constante}$). Embora a componente tangencial da aceleração seja de fato nula ($a_t = 0$), o vetor velocidade $\vec{v}$ muda continuamente de direção e de sentido a cada instante ao contornar a curva (Halliday; Resnick; Walker, 2016, p. 90).

Toda alteração na direção de um vetor velocidade exige a existência de uma aceleração não nula. No MCU, essa aceleração é perpendicular ao vetor velocidade em todos os pontos da trajetória, apontando invariavelmente para o centro da curvatura da circunferência. Por esse motivo geométrico, ela é denominada **aceleração centrípeta** ($\vec{a}_{cp}$).

O módulo da aceleração centrípeta é obtido pela clássica dedução geométrica baseada na semelhança de triângulos formados pelas posições e pelos vetores de velocidade ao longo de um arco infinitesimal, resultando em:
$$a_{cp} = \frac{v^2}{R}$$
Substituindo a relação $v = \omega R$, podemos expressar $a_{cp}$ em função direta da velocidade angular:
$$a_{cp} = \frac{(\omega R)^2}{R} = \omega^2 \cdot R$$
No MCU, como tanto $\omega$ quanto $R$ são grandezas constantes, o módulo da aceleração centrípeta permanece rigorosamente constante ao longo do tempo. Contudo, seu vetor $\vec{a}_{cp}$ não é constante, pois sua direção aponta continuamente para o centro, girando juntamente com o móvel.

#### 2.4. Dedução da Função Horária da Posição Angular no MCU
Para determinar a posição angular instantânea $\theta(t)$ de um móvel em MCU, recorre-se à definição de velocidade angular média. Como a velocidade angular é constante em todo o percurso, a velocidade angular instantânea é idêntica à velocidade angular média:
$$\omega = \frac{\Delta\theta}{\Delta t} = \frac{\theta(t) - \theta_0}{t - t_0}$$
Adotando a contagem do tempo a partir de $t_0 = 0$, em que o móvel ocupa a posição angular inicial $\theta_0$, temos:
$$\omega = \frac{\theta(t) - \theta_0}{t}$$
Multiplicando ambos os membros da equação pelo intervalo de tempo $t$ e isolando a posição angular final $\theta(t)$, estabelece-se a **função horária da posição angular no MCU**:
$$\theta(t) = \theta_0 + \omega \cdot t$$
Multiplicando todos os termos dessa equação pelo raio da trajetória $R$, e aplicando as relações lineares fundamentais $s(t) = \theta(t) \cdot R$, $s_0 = \theta_0 \cdot R$ e $v = \omega \cdot R$, recupera-se com perfeita consistência a função horária do espaço linear do Movimento Retilíneo Uniforme:
$$s(t) = s_0 + v \cdot t$$
Essa correspondência confirma que o MCU é a contrapartida angular direta do movimento uniforme linear (Tipler; Mosca, 2009, p. 108).

---

### 3. Movimento Circular Uniformemente Variado (MCUV)

#### 3.1. Conceito e Definição da Aceleração Angular Escalar
Quando um corpo em rotação altera sua velocidade angular de maneira uniforme ao longo do tempo, o movimento é denominado Movimento Circular Uniformemente Variado (MCUV). Exemplos práticos incluem um disco de serra elétrica sendo ligado a partir do repouso até sua rotação de trabalho, ou uma centrífuga médica desacelerando gradativamente sob a ação de um freio eletromagnético constante.

A grandeza que quantifica a rapidez com que a velocidade angular varia no tempo é a **aceleração angular escalar média** ($\alpha_m$), dada pela razão entre a variação da velocidade angular e o intervalo de tempo correspondente:
$$\alpha = \frac{\Delta\omega}{\Delta t} = \frac{\omega - \omega_0}{t - t_0}$$
No MCUV, a aceleração angular instantânea $\alpha$ é constante e diferente de zero ($\alpha = \text{constante} \neq 0$). A unidade de $\alpha$ no Sistema Internacional é o radiano por segundo ao quadrado ($rad/s^2$).

#### 3.2. Relações entre Grandezas Lineares e Angulares de Aceleração
No MCUV, o movimento na trajetória circular apresenta duas causas distintas de aceleração linear:
1. **Aceleração Tangencial ($a_t$):** é a componente responsável pela alteração do módulo da velocidade linear escalar ($v$). Ela atua tangencialmente à trajetória, na mesma linha de ação do vetor velocidade $\vec{v}$. Relaciona-se com a aceleração angular $\alpha$ pela equação:
   $$a_t = \alpha \cdot R$$
   Como $\alpha$ e $R$ são constantes no MCUV, o módulo da aceleração tangencial $a_t$ também permanece rigorosamente constante ao longo de todo o movimento.
2. **Aceleração Centrípeta Instantânea ($a_{cp}(t)$):** é a componente responsável pela alteração contínua da direção do vetor velocidade linear $\vec{v}$. Ela aponta radialmente para o centro da trajetória circular. No MCUV, como a velocidade angular $\omega(t)$ varia com o tempo, o módulo da aceleração centrípeta **não é constante**, variando instante a instante:
   $$a_{cp}(t) = \frac{[v(t)]^2}{R} = [\omega(t)]^2 \cdot R$$
   Consequentemente, se o móvel acelera rotacionalmente, o módulo da aceleração centrípeta cresce quadraticamente com o tempo; se o móvel desacelera até o repouso, a aceleração centrípeta decresce continuamente até se anular quando $\omega = 0$.

#### 3.3. Aceleração Vetorial Total Resultante no MCUV
Em qualquer instante $t$, o vetor aceleração linear resultante $\vec{a}$ de uma partícula em MCUV é a soma vetorial de suas duas componentes ortogonais: a aceleração tangencial e a aceleração centrípeta (Sears et al., 2016, p. 100):
$$\vec{a} = \vec{a}_t + \vec{a}_{cp}$$
Como o vetor tangencial $\vec{a}_t$ e o vetor centrípeto $\vec{a}_{cp}$ são perpendiculares entre si em todos os instantes (formando um ângulo reto de $90^\circ$), o módulo da aceleração vetorial total resultante ($a$) é obtido diretamente pela aplicação do Teorema de Pitágoras:
$$a = \sqrt{a_t^2 + a_{cp}^2}$$
Substituindo as expressões angulares correspondentes, temos:
$$a(t) = \sqrt{(\alpha R)^2 + ([\omega(t)]^2 R)^2} = R \cdot \sqrt{\alpha^2 + [\omega(t)]^4}$$
Essa formulação demonstra de maneira cabal que, mesmo que a aceleração angular $\alpha$ seja constante no MCUV, a aceleração vetorial total do corpo varia com o tempo devido ao termo dinâmico da componente centrípeta.

#### 3.4. Dedução das Funções Horárias do MCUV
Assim como no Movimento Uniformemente Variado linear (MUV), onde a constância da aceleração permite construir equações horárias a partir de médias aritméticas simples de velocidade, podemos formular as equações horárias angulares do MCUV através da correspondência direta com o MUV:

**1. Função Horária da Velocidade Angular:**
Partindo da definição de aceleração angular constante $\alpha = \frac{\omega(t) - \omega_0}{t}$ (adotando $t_0 = 0$):
$$\omega(t) = \omega_0 + \alpha \cdot t$$
Multiplicando todos os termos pelo raio $R$, obtém-se a conhecida função horária da velocidade escalar do MUV linear: $v(t) = v_0 + a_t \cdot t$.

**2. Função Horária da Posição Angular:**
No MCUV, a velocidade angular média entre o instante inicial $t=0$ e um instante qualquer $t$ é dada pela média aritmética dos valores inicial e final da velocidade angular:
$$\omega_m = \frac{\omega_0 + \omega(t)}{2}$$
Substituindo a função horária da velocidade angular $\omega(t) = \omega_0 + \alpha t$ nessa média:
$$\omega_m = \frac{\omega_0 + (\omega_0 + \alpha t)}{2} = \frac{2\omega_0 + \alpha t}{2} = \omega_0 + \frac{1}{2}\alpha t$$
Como o deslocamento angular é dado por $\Delta\theta = \omega_m \cdot t$, temos:
$$\theta(t) - \theta_0 = \left(\omega_0 + \frac{1}{2}\alpha t\right) \cdot t = \omega_0 \cdot t + \frac{1}{2}\alpha \cdot t^2$$
Isolando a posição angular final $\theta(t)$, deduz-se a **função horária da posição angular no MCUV**:
$$\theta(t) = \theta_0 + \omega_0 \cdot t + \frac{1}{2}\alpha \cdot t^2$$
Multiplicando cada membro dessa equação pelo raio $R$, recupera-se a equação linear de Torricelli e de posição horária do MUV: $s(t) = s_0 + v_0 t + \frac{1}{2}a_t t^2$.

#### 3.5. Equação de Torricelli Angular e Contagem de Voltas
Quando o intervalo de tempo $\Delta t$ não é informado em um problema e não há interesse em determiná-lo, a equação de Torricelli angular torna-se a ferramenta de resolução mais eficiente. Sua dedução é puramente algébrica: isola-se o tempo $t$ na função horária da velocidade angular e substitui-se na expressão do deslocamento angular.
Da função horária da velocidade:
$$t = \frac{\omega - \omega_0}{\alpha}$$
Substituindo no deslocamento angular $\Delta\theta = \left(\frac{\omega_0 + \omega}{2}\right) \cdot t$:
$$\Delta\theta = \left(\frac{\omega + \omega_0}{2}\right) \cdot \left(\frac{\omega - \omega_0}{\alpha}\right) = \frac{\omega^2 - \omega_0^2}{2\alpha}$$
Multiplicando ambos os membros por $2\alpha$ e isolando $\omega^2$, obtém-se a **Equação de Torricelli Angular** (Ramalho et al., 2014, p. 148):
$$\omega^2 = \omega_0^2 + 2\alpha \cdot \Delta\theta$$
Onde $\Delta\theta = \theta - \theta_0$ representa o deslocamento angular total expresso em radianos.

Para converter o deslocamento angular $\Delta\theta$ no número total de voltas ou revoluções ($n$) executadas pelo corpo rígido, recorda-se que cada volta completa equivale rigorosamente a um ângulo central de $2\pi\text{ rad}$. Logo:
$$n = \frac{\Delta\theta}{2\pi}$$

#### 3.6. Classificação do MCUV: Movimento Acelerado e Retardado
A classificação do MCUV baseia-se na comparação dos sinais da velocidade angular $\omega$ e da aceleração angular $\alpha$:
- **Movimento Acelerado:** ocorre quando o módulo da velocidade angular aumenta com o passar do tempo ($|\omega|$ cresce). Matematicamente, a velocidade angular $\omega$ e a aceleração angular $\alpha$ apresentam o mesmo sinal algébrico:
  $$\omega \cdot \alpha > 0$$
- **Movimento Retardado:** ocorre quando o módulo da velocidade angular diminui com o passar do tempo ($|\omega|$ decresce), caracterizando uma frenagem ou desaceleração rotacional. Matematicamente, a velocidade angular $\omega$ e a aceleração angular $\alpha$ apresentam sinais contrários:
  $$\omega \cdot \alpha < 0$$

---

### 4. Transmissão e Acoplamento de Movimentos Circulares

Nos projetos de máquinas, veículos e sistemas industriais, raramente a rotação de um motor é aplicada diretamente no atuador final sem antes passar por um conjunto de transmissão mecânica. A transmissão permite modificar a frequência de rotação, inverter o sentido do movimento e multiplicar ou reduzir a força de rotação disponível (torque). O estudo dos acoplamentos mecânicos divide-se fundamentalmente em três configurações clássicas:

#### 4.1. Caso 1: Acoplamento Periférico por Correia ou Corrente
Neste modelo, duas rodas ou polias $A$ e $B$ de raios $R_A$ e $R_B$ encontram-se separadas espacialmente e são conectadas por uma correia inextensível ou por uma corrente dentada metálica que não desliza, como ocorre no sistema clássico coroa-corrente-catraca das bicicletas.

Como a correia ou corrente é inextensível e não há escorregamento sobre a superfície das polias, todos os pontos da correia e todos os pontos da borda externa (periferia) de ambas as polias devem deslocar-se rigorosamente com a mesma velocidade escalar linear (Halliday; Resnick; Walker, 2016, p. 94):
$$v_A = v_B$$
Substituindo a relação fundamental entre velocidade linear e velocidade angular ($v = \omega R$):
$$\omega_A \cdot R_A = \omega_B \cdot R_B$$
Expandindo a velocidade angular em termos de frequência ($\omega = 2\pi f$):
$$2\pi f_A \cdot R_A = 2\pi f_B \cdot R_B \quad \Longrightarrow \quad f_A \cdot R_A = f_B \cdot R_B$$
Reorganizando na forma de razão de transmissão:
$$\frac{f_B}{f_A} = \frac{R_A}{R_B} = \frac{D_A}{D_B}$$
onde $D_A$ e $D_B$ representam os respectivos diâmetros das polias.

**Propriedades fundamentais do acoplamento por correia/corrente:**
1. **Relação inversa de frequências:** a polia de menor raio gira com maior frequência (mais voltas por segundo) do que a polia de maior raio.
2. **Sentido de rotação:** em uma correia aberta padrão ou corrente comum, ambas as polias giram no mesmo sentido (ambas no sentido horário ou ambas no sentido anti-horário). Se a correia for montada cruzada (em forma de oito), os sentidos de rotação serão invertidos.

#### 4.2. Caso 2: Acoplamento por Engrenagens Dentadas em Contato Direto
No acoplamento direto por engrenagens, duas rodas dentadas $A$ e $B$ tocam-se tangencialmente, transmitindo movimento por meio do encaixe direto dente a dente sem escorregamento.

No ponto de contato entre os dentes, a velocidade escalar linear de ambas as engrenagens deve ser idêntica para que não haja cisalhamento ou quebra dos dentes:
$$v_A = v_B \quad \Longrightarrow \quad \omega_A \cdot R_A = \omega_B \cdot R_B \quad \Longrightarrow \quad f_A \cdot R_A = f_B \cdot R_B$$
Para que duas engrenagens consigam engrenar suavemente sem travar, a distância entre dentes sucessivos medida sobre a circunferência primitiva (chamada tecnicamente de passo circular $p$) deve ser exatamente igual em ambas as rodas. O perímetro da engrenagem $C = 2\pi R$ é igual ao número de dentes ($N$) multiplicado pelo passo ($p$):
$$2\pi R = N \cdot p \quad \Longrightarrow \quad R = \frac{N \cdot p}{2\pi}$$
Portanto, o raio de uma engrenagem é diretamente proporcional ao seu número de dentes: $\frac{R_A}{R_B} = \frac{N_A}{N_B}$. Substituindo essa proporcionalidade na equação de frequências:
$$f_A \cdot N_A = f_B \cdot N_B \quad \Longrightarrow \quad \frac{f_B}{f_A} = \frac{N_A}{N_B}$$
onde $N_A$ e $N_B$ denotam o número de dentes das engrenagens $A$ e $B$.

**Propriedades fundamentais do acoplamento direto por dentes:**
1. **Inversão obrigatória do sentido de rotação:** se a engrenagem motora $A$ gira no sentido horário, a engrenagem movida $B$ gira obrigatoriamente no sentido anti-horário (Tipler; Mosca, 2009, p. 112).
2. **Relação inversa com o número de dentes:** a engrenagem com menor número de dentes gira mais rápido (maior frequência) do que a engrenagem com mais dentes.

#### 4.3. Caso 3: Acoplamento Coaxial (Mesmo Eixo Rígido)
Ocorre quando dois ou mais discos, rodas ou engrenagens estão fixados rigidamente a um mesmo eixo metálico central, de modo a girarem solidariamente como uma peça única. Um exemplo notável é a montagem da catraca traseira e da roda traseira de uma bicicleta, ou os ponteiros de segundos, minutos e horas acoplados concentricamente no maquinário de um relógio analógico.

Nesta configuração, como as peças giram solidárias no mesmo eixo, qualquer ponto do sistema completa uma volta exatamente no mesmo intervalo de tempo de qualquer outro ponto. Portanto, o período, a frequência e a velocidade angular são idênticos para todos os discos acoplados (Sears et al., 2016, p. 104):
$$T_A = T_B, \quad f_A = f_B \quad \text{e} \quad \omega_A = \omega_B$$
Por outro lado, as velocidades lineares escalares dos pontos situados nas periferias dos discos dependem diretamente de seus respectivos raios:
$$v_A = \omega \cdot R_A \quad \text{e} \quad v_B = \omega \cdot R_B$$
Dividindo as duas equações:
$$\frac{v_A}{R_A} = \frac{v_B}{R_B} \quad \Longrightarrow \quad v_B = v_A \cdot \frac{R_B}{R_A}$$
**Propriedades fundamentais do acoplamento coaxial:**
1. **Identidade angular:** a velocidade angular e a frequência são rigorosamente iguais para todos os componentes.
2. **Mesmo sentido de giro:** todos os componentes giram exatamente no mesmo sentido.
3. **Velocidade linear proporcional ao raio:** pontos em bordas mais distantes do eixo possuem velocidade linear tangencial proporcionalmente maior.

---

## Exemplos (Na Prática)

### Exemplo 1: Cinemática Completa do Sistema de Transmissão de uma Bicicleta
Um ciclista treina em uma pista plana com uma bicicleta de alto rendimento. A bicicleta possui uma coroa dianteira conectada aos pedais com raio $R_1 = 12\text{ cm}$ (contendo $48\text{ dentes}$) e uma catraca traseira conectada à roda traseira com raio $R_2 = 4\text{ cm}$ (contendo $16\text{ dentes}$). A corrente metálica transmite o movimento entre a coroa e a catraca sem folgas e sem deslizamento. A catraca é montada no mesmo eixo rígido da roda traseira, cujo raio externo (incluindo o pneu calibrado) é $R_3 = 35\text{ cm} = 0,35\text{ m}$. O ciclista mantém uma cadência de pedalada constante de $60\text{ rpm}$. Para fins didáticos de simplificação nos cálculos manuais, considere $\pi = 3,14$.

Determine, passo a passo:
a) A frequência e a velocidade angular da coroa dianteira (pedais) em unidades do Sistema Internacional.
b) A frequência e a velocidade angular da catraca traseira.
c) A velocidade angular e a velocidade linear periférica da roda traseira (velocidade de avanço da bicicleta em relação ao solo em $m/s$ e em $km/h$).

---

**Resolução Detalhada Passo a Passo:**

**Etapa 1: Análise da coroa dianteira (pedal)**
A frequência de pedalada fornecida é $f_1 = 60\text{ rpm}$. Convertendo para hertz (divisão por 60):
$$f_1 = \frac{60\text{ rpm}}{60} = 1,0\text{ Hz}$$
O ciclista completa exatamente 1 volta completa com os pedais a cada segundo.
Calculando a velocidade angular da coroa ($\omega_1$):
$$\omega_1 = 2\pi f_1 = 2 \cdot 3,14 \cdot 1,0 = 6,28\text{ rad/s}$$
Calculando a velocidade linear da corrente que passa pela borda da coroa ($v_{\text{corrente}}$), com $R_1 = 0,12\text{ m}$:
$$v_{\text{corrente}} = \omega_1 \cdot R_1 = 6,28 \cdot 0,12 = 0,7536\text{ m/s}$$

**Etapa 2: Análise da catraca traseira (acoplamento por corrente)**
Como a corrente acopla perifericamente a coroa dianteira (1) à catraca traseira (2), todos os pontos da corrente se movem com a mesma velocidade linear escalar:
$$v_1 = v_2 \quad \Longrightarrow \quad f_1 \cdot R_1 = f_2 \cdot R_2$$
Isolando a frequência da catraca $f_2$:
$$f_2 = f_1 \cdot \frac{R_1}{R_2} = 1,0\text{ Hz} \cdot \frac{12\text{ cm}}{4\text{ cm}} = 1,0 \cdot 3 = 3,0\text{ Hz}$$
Alternativamente, poderíamos utilizar a razão entre os números de dentes:
$$f_2 = f_1 \cdot \frac{N_1}{N_2} = 1,0 \cdot \frac{48}{16} = 3,0\text{ Hz}$$
Calculando a velocidade angular da catraca ($\omega_2$):
$$\omega_2 = 2\pi f_2 = 2 \cdot 3,14 \cdot 3,0 = 18,84\text{ rad/s}$$
Observe que $\omega_2 = 3 \cdot \omega_1$. O conjunto coroa-catraca funciona como um multiplicador de rotação: a cada 1 volta do pedal, a catraca completa 3 voltas.

**Etapa 3: Análise da roda traseira (acoplamento coaxial)**
A catraca traseira (2) e a roda traseira da bicicleta (3) estão montadas rigidamente sobre o mesmo eixo metálico. Logo, compartilham a mesma velocidade angular e a mesma frequência:
$$\omega_3 = \omega_2 = 18,84\text{ rad/s} \quad \text{e} \quad f_3 = f_2 = 3,0\text{ Hz}$$

**Etapa 4: Velocidade linear de avanço da bicicleta**
Supondo que a roda traseira role perfeitamente sobre o solo sem derrapagem, a velocidade linear de translação da bicicleta coincide exatamente com a velocidade linear periférica do pneu:
$$v_{\text{bike}} = v_3 = \omega_3 \cdot R_3$$
Substituindo $\omega_3 = 18,84\text{ rad/s}$ e $R_3 = 0,35\text{ m}$:
$$v_{\text{bike}} = 18,84 \cdot 0,35 = 6,594\text{ m/s}$$
Para converter a velocidade de metros por segundo ($m/s$) para quilômetros por hora ($km/h$), multiplica-se por $3,6$:
$$v_{\text{bike}} = 6,594 \cdot 3,6 \approx 23,74\text{ km/h}$$
Assim, pedalando a uma cadência tranquila de $60\text{ rpm}$, o ciclista desloca-se a aproximadamente $23,74\text{ km/h}$, comprovando a imensa eficácia do sistema de multiplicação mecânica de marcha.

---

### Exemplo 2: Rotor de Ultracentrífuga em MCUV (Partida, Aceleração e Frenagem com Torricelli Angular)
Um rotor de uma centrífuga clínica de laboratório bioquímico é acionado a partir do repouso ($\omega_0 = 0$) sob aceleração angular constante. O aparelho atinge sua rotação de trabalho de $f_1 = 3600\text{ rpm}$ em um intervalo de tempo de $\Delta t_1 = 12\text{ segundos}$. Após horas de centrifugação contínua nesse regime uniforme, o operador desliga o aparelho e aciona um freio eletromagnético que desacelera o rotor de maneira uniforme com aceleração angular constante até a parada completa, percorrendo exatamente um deslocamento angular de $\Delta\theta_2 = 900\text{ rad}$ durante o processo de frenagem. Um tubo de ensaio encontra-se posicionado a uma distância radial $R = 0,10\text{ m}$ ($10\text{ cm}$) do eixo de rotação. Considere para os cálculos $\pi = 3,14$.

Determine:
a) A aceleração angular do rotor durante a fase inicial de aceleração e as funções horárias $\omega(t)$ e $\theta(t)$ dessa fase.
b) No instante $t = 6\text{ s}$ da fase de aceleração, determine os módulos da aceleração tangencial ($a_t$), da aceleração centrípeta ($a_{cp}$) e da aceleração linear vetorial resultante ($a$) que atua sobre o tubo de ensaio.
c) O módulo da aceleração angular de desaceleração durante a frenagem (utilizando a Equação de Torricelli Angular) e o número total de voltas executadas pelo rotor até parar completamente.

---

**Resolução Detalhada Passo a Passo:**

**Etapa 1: Fase de aceleração - Determinação da aceleração angular**
Primeiramente, convertemos a frequência final de rotação da centrífuga para hertz:
$$f_1 = \frac{3600\text{ rpm}}{60} = 60\text{ Hz}$$
A velocidade angular correspondente a essa frequência de trabalho é:
$$\omega_1 = 2\pi f_1 = 2 \cdot 3,14 \cdot 60 = 376,8\text{ rad/s}$$
Como o rotor partiu do repouso ($\omega_0 = 0$) e atingiu $\omega_1 = 376,8\text{ rad/s}$ em $\Delta t_1 = 12\text{ s}$, a aceleração angular constante $\alpha_1$ é calculada por:
$$\alpha_1 = \frac{\Delta\omega}{\Delta t_1} = \frac{376,8 - 0}{12} = 31,4\text{ rad/s}^2$$
Montando as funções horárias para a fase de aceleração (adotando $\theta_0 = 0$):
- Função horária da velocidade angular:
  $$\omega(t) = \omega_0 + \alpha_1 t = 0 + 31,4 \cdot t = 31,4 \cdot t \quad (\text{em rad/s})$$
- Função horária da posição angular:
  $$\theta(t) = \theta_0 + \omega_0 t + \frac{1}{2}\alpha_1 t^2 = 0 + 0 + \frac{1}{2}(31,4) t^2 = 15,7 \cdot t^2 \quad (\text{em rad})$$

**Etapa 2: Acelerações atuantes sobre o tubo no instante $t = 6\text{ s}$**
No instante $t = 6\text{ s}$, a velocidade angular instantânea do rotor vale:
$$\omega(6) = 31,4 \cdot 6 = 188,4\text{ rad/s}$$
Calculando as componentes de aceleração com o raio $R = 0,10\text{ m}$:
1. **Aceleração tangencial ($a_t$):**
   $$a_t = \alpha_1 \cdot R = 31,4 \cdot 0,10 = 3,14\text{ m/s}^2$$
2. **Aceleração centrípeta ($a_{cp}$):**
   $$a_{cp} = [\omega(6)]^2 \cdot R = (188,4)^2 \cdot 0,10 = 35494,56 \cdot 0,10 \approx 3549,46\text{ m/s}^2$$
3. **Aceleração vetorial total resultante ($a$):**
   Como $\vec{a}_t$ e $\vec{a}_{cp}$ são ortogonais entre si:
   $$a = \sqrt{a_t^2 + a_{cp}^2} = \sqrt{(3,14)^2 + (3549,46)^2} = \sqrt{9,86 + 12598666,29} \approx \sqrt{12598676,15} \approx 3549,46\text{ m/s}^2$$
*Nota de interpretação física:* O valor da aceleração centrípeta ($3549,46\text{ m/s}^2$, equivalente a mais de $360\text{ vezes a gravidade terrestre } g$) é tão colossal em comparação com a modesta aceleração tangencial ($3,14\text{ m/s}^2$) que a aceleração total do tubo é praticamente dominada pela componente centrípeta, princípio fundamental que viabiliza a rápida decantação de macromoléculas biológicas em centrífugas.

**Etapa 3: Fase de frenagem - Equação de Torricelli Angular e contagem de voltas**
Na frenagem, a velocidade angular inicial é a velocidade de trabalho $\omega_i = 376,8\text{ rad/s}$, a velocidade final é a parada completa $\omega_f = 0$, e o deslocamento angular percorrido é $\Delta\theta_2 = 900\text{ rad}$.
Aplicando a Equação de Torricelli Angular:
$$\omega_f^2 = \omega_i^2 + 2\alpha_2 \cdot \Delta\theta_2$$
$$0^2 = (376,8)^2 + 2 \cdot \alpha_2 \cdot 900$$
$$0 = 141978,24 + 1800 \cdot \alpha_2$$
$$-1800 \cdot \alpha_2 = 141978,24 \quad \Longrightarrow \quad \alpha_2 = -\frac{141978,24}{1800} \approx -78,88\text{ rad/s}^2$$
O sinal negativo confirma que o movimento é retardado (desaceleração angular). O módulo da aceleração angular de frenagem é $|\alpha_2| \approx 78,88\text{ rad/s}^2$.

Para calcular o número de voltas ($n$) completadas pelo rotor durante essa frenagem:
$$n = \frac{\Delta\theta_2}{2\pi} = \frac{900}{2 \cdot 3,14} = \frac{900}{6,28} \approx 143,31\text{ voltas}$$
O rotor executou aproximadamente 143 voltas completas e uma fração de volta antes de atingir o repouso absoluto.

---

### Exemplo 3: Análise Cinemática de um Trem de Três Engrenagens Industriais
Uma máquina operatriz de precisão utiliza um redutor composto por um trem de três engrenagens cilíndricas de dentes retos em contato direto coplanar:
- A engrenagem motora $A$ possui $N_A = 20\text{ dentes}$ e gira com uma rotação contínua de $f_A = 1200\text{ rpm}$ no sentido horário.
- A engrenagem $A$ engrena diretamente com a engrenagem intermediária $B$, que possui $N_B = 60\text{ dentes}$.
- A engrenagem $B$ engrena simultaneamente com a engrenagem movida final $C$, que possui $N_C = 100\text{ dentes}$ e aciona o eixo de trabalho da máquina.

Determine:
a) O sentido de rotação da engrenagem intermediária $B$ e da engrenagem de saída $C$.
b) A frequência de rotação da engrenagem intermediária $B$ e da engrenagem de saída $C$ em rotações por minuto ($rpm$) e em hertz ($Hz$).
c) Mostre algebricamente que a presença da engrenagem intermediária $B$ (comumente chamada de "engrenagem louca" ou "engrenagem parasita") não altera a razão global de transmissão entre o eixo motor de entrada e o eixo movido de saída, explicando qual é a sua utilidade prática no projeto mecânico.

---

**Resolução Detalhada Passo a Passo:**

**Etapa 1: Análise dos sentidos de rotação**
No acoplamento por contato direto de dentes, o sentido de rotação inverte-se a cada ponto de contato:
- Como $A$ gira no sentido **horário**, a engrenagem $B$ que é acionada por $A$ gira obrigatoriamente no sentido **anti-horário**.
- Como $B$ gira no sentido anti-horário, a engrenagem $C$ que é acionada por $B$ gira obrigatoriamente no sentido **horário**.
Assim, a engrenagem de saída $C$ gira no mesmo sentido da engrenagem motora $A$.

**Etapa 2: Cálculo das frequências de rotação**
Aplicando a relação de dentes e frequências entre as engrenagens $A$ e $B$:
$$f_A \cdot N_A = f_B \cdot N_B \quad \Longrightarrow \quad f_B = f_A \cdot \frac{N_A}{N_B}$$
Substituindo $f_A = 1200\text{ rpm}$, $N_A = 20$ e $N_B = 60$:
$$f_B = 1200 \cdot \frac{20}{60} = 1200 \cdot \frac{1}{3} = 400\text{ rpm}$$
Convertendo para hertz:
$$f_B(\text{Hz}) = \frac{400\text{ rpm}}{60} = \frac{20}{3}\text{ Hz} \approx 6,67\text{ Hz}$$
Agora, aplicando a relação entre a engrenagem $B$ e a engrenagem $C$:
$$f_B \cdot N_B = f_C \cdot N_C \quad \Longrightarrow \quad f_C = f_B \cdot \frac{N_B}{N_C}$$
Substituindo $f_B = 400\text{ rpm}$, $N_B = 60$ e $N_C = 100$:
$$f_C = 400 \cdot \frac{60}{100} = 400 \cdot 0,6 = 240\text{ rpm}$$
Convertendo para hertz:
$$f_C(\text{Hz}) = \frac{240\text{ rpm}}{60} = 4,0\text{ Hz}$$

**Etapa 3: Demonstração algébrica da neutralidade da engrenagem intermediária**
Substituindo a expressão de $f_B$ obtida no primeiro contato diretamente na equação do segundo contato:
$$f_C = \left(f_A \cdot \frac{N_A}{N_B}\right) \cdot \frac{N_B}{N_C}$$
Simplificando o termo comum $N_B$ no numerador e no denominador:
$$f_C = f_A \cdot \frac{N_A}{N_C}$$
Calculando a razão global de transmissão entre o eixo final $C$ e o eixo inicial $A$:
$$\frac{f_C}{f_A} = \frac{N_A}{N_C} = \frac{20}{100} = \frac{1}{5} = 0,2$$
Essa simplificação matemática prova formalmente que a engrenagem intermediária $B$ não afeta em nada a relação de transmissão final entre $A$ e $C$. O resultado seria exatamente o mesmo se $A$ engrenasse diretamente com $C$ (com $f_C = 1200 / 5 = 240\text{ rpm}$).
*Utilidade prática:* Se a engrenagem $B$ não altera a razão de transmissão, por que os engenheiros a incluem nos projetos? Há duas razões cruciais:
1. **Ajuste de sentido de giro:** permite que o eixo de saída $C$ gire no mesmo sentido do motor de entrada $A$ (pois com duas engrenagens os sentidos seriam opostos).
2. **Espaçamento mecânico entre eixos:** permite conectar eixos distantes fisicamente sem a necessidade de fabricar engrenagens de diâmetro gigantesco, reduzindo massa e custo de material.

---

## Erros Comuns

A tabela a seguir sistematiza os erros conceituais e operacionais mais frequentes cometidos em exames e resoluções de problemas sobre MCU, MCUV e transmissão mecânica, apresentando o diagnóstico do equívoco e o raciocínio físico correto:

| Padrão de Erro | Explicação | Raciocínio Corretivo |
|----------------|------------|----------------------|
| Afirmar que a aceleração total no MCU é nula porque o módulo da velocidade escalar é constante | O estudante confunde aceleração escalar linear ($a_t = 0$) com a aceleração vetorial resultante. Conclui erroneamente que, por não haver variação no valor numérico de $v$, não haveria aceleração alguma. | Em qualquer movimento curvilíneo, a direção do vetor velocidade $\vec{v}$ muda a cada instante. No MCU, existe obrigatoriamente a aceleração centrípeta ($a_{cp} = v^2/R = \omega^2 R$), perpendicular à velocidade e orientada para o centro da circunferência. Aceleração nula só ocorre no movimento retilíneo uniforme (MRU). |
| Tratar a aceleração centrípeta como constante ao longo do tempo no MCUV | Ao calcular forças ou acelerações no MCUV, o estudante calcula $a_{cp}$ no início e assume que esse valor se mantém inalterado em todos os instantes posteriores. | No MCUV, a velocidade angular varia continuamente no tempo de acordo com $\omega(t) = \omega_0 + \alpha t$. Como $a_{cp}(t) = [\omega(t)]^2 R$, a aceleração centrípeta cresce ou decresce no decorrer do movimento, devendo ser calculada individualmente para o instante específico de interesse. |
| Supor que discos montados no mesmo eixo rígido (coaxiais) possuem a mesma velocidade linear | O estudante aplica a igualdade de velocidades lineares ($v_A = v_B$) indiscriminadamente a qualquer sistema acoplado, ignorando as restrições geométricas do eixo rígido. | Discos acoplados ao mesmo eixo rígido completam uma volta no mesmo tempo, possuindo a mesma velocidade angular e mesma frequência ($\omega_A = \omega_B$). Como $v = \omega R$, pontos periféricos do disco de maior raio percorrem uma circunferência maior e, portanto, possuem velocidade linear estritamente maior ($v_B = v_A \cdot R_B / R_A$). |
| Esquecer que duas engrenagens dentadas em contato direto giram em sentidos opostos | Ao analisar trens de engrenagens, o estudante desenha ou supõe que todas as engrenagens adjacentes giram no mesmo sentido de rotação. | O ponto de contato entre duas engrenagens dentadas exerce forças de empuxo mútuas: quando uma engrenagem gira no sentido horário, seus dentes empurram os dentes da outra engrenagem no sentido anti-horário. O sentido de rotação inverte-se a cada novo engrenamento direto. |
| Inserir frequências em rotações por minuto (rpm) diretamente nas equações com grandezas do SI | O aluno multiplica valores em rpm por raios em metros sem converter a frequência para rotações por segundo (Hz) ou radianos por segundo (rad/s), obtendo resultados com erro de um fator 60. | As equações da cinemática angular no SI exigem comprimentos em metros ($m$), intervalos em segundos ($s$) e frequências em hertz ($Hz = s^{-1}$). Antes de qualquer cálculo analítico com $\omega$ ou $v$, converta a rotação dividindo por 60: $f(\text{Hz}) = f(\text{rpm})/60$ e $\omega = 2\pi f$. |
| Confundir a aceleração angular ($\alpha$) com a aceleração tangencial ($a_t$) | O estudante utiliza $\alpha$ no lugar de $a_t$ em fórmulas lineares como $v = v_0 + a t$, gerando incompatibilidade de unidades entre $m/s^2$ e $rad/s^2$. | A aceleração angular $\alpha$ mede a taxa de rotação em $rad/s^2$, enquanto a aceleração tangencial $a_t$ mede o ganho de velocidade linear métrica em $m/s^2$ sobre a trajetória. A conversão de uma para a outra exige a multiplicação pelo raio da trajetória: $a_t = \alpha \cdot R$. |

---

## Conexões Interdisciplinares

O domínio dos movimentos circulares e de suas leis de transmissão mecânica estabelece pontes conceituais profundas com diversas áreas da ciência aplicada, tecnologia e engenharia contemporânea:

### 1. Engenharia Mecânica e Indústria Automotiva
Nas transmissões mecânicas de automóveis, tratores e motocicletas, o motor a combustão ou elétrico opera com curvas de potência e torque ideais em faixas estreitas de rotação angular (RPM). A caixa de câmbio é essencialmente um conjunto sofisticado de trens de engrenagens dentadas que altera dinamicamente as relações de transmissão ($N_{\text{motora}}/N_{\text{movida}}$). Em marcha baixa (1ª marcha), uma engrenagem motora menor aciona uma engrenagem movida muito maior: a velocidade linear e a rotação caem drasticamente, mas o torque de tração nas rodas é multiplicado, permitindo ao veículo arrancar a partir do repouso ou subir ladeiras íngremes. Em marcha alta, a relação inverte-se para manter altas velocidades de cruzeiro com baixo consumo de combustível e menor rotação do motor. Do mesmo modo, nas turbinas de usinas eólicas (aerogeradores), as pás gigantescas giram a cerca de $15\text{ rpm}$ para preservar a integridade estrutural, e uma caixa multiplicadora de engrenagens eleva essa rotação para aproximadamente $1800\text{ rpm}$ no eixo do gerador elétrico para produzir energia na frequência de rede da rede pública.

### 2. Biomecânica Humana e Ciclismo de Alta Performance
No ciclismo profissional de estrada e pista, a compreensão da transmissão de movimento por corrente entre a coroa dianteira e a catraca traseira é crucial para a gestão do rendimento fisiológico. Atletas de elite não buscam pedalar com coroas gigantescas de maneira indiscriminada, pois isso exigiria torques musculares excessivos, acelerando a fadiga por acúmulo de lactato. Estudos em biomecânica demonstram que a potência mecânica muscular é o produto direto do torque pelo ritmo angular: $P = \tau \cdot \omega$. Ao calibrar a relação de transmissão (por exemplo, alternando entre uma relação pesada de $53/11$ dentes e uma relação leve de $39/28$ dentes em subidas de montanha), o atleta busca manter uma cadência ótima de pedalada constante entre $85\text{ rpm}$ e $95\text{ rpm}$, maximizando a oxigenação muscular e a velocidade de avanço da bicicleta ao longo de provas extensas.

### 3. Robótica, Automação e Tecnologia de Precisão
Na robótica industrial, braços articulados e impressoras 3D utilizam motores de passo ou servomotores acoplados a eixos de transmissão por correias dentadas sincronizadoras (correias com alma de aço e perfil dentado que eliminam escorregamentos). Para controlar com precisão milimétrica a posição espacial do cabeçote ou da garra robótica, sensores chamados codificadores ópticos rotativos (*encoders*) medem o deslocamento angular $\Delta\theta$ em tempo real. A partir das funções horárias do MCUV integradas nos microcontroladores, o robô calcula as rampas de aceleração e desaceleração angular, garantindo movimentos suaves que evitam vibrações mecânicas danosas e preservam a vida útil das articulações.

### 4. Astronomia e Dinâmica Planetária
Em escala cósmica, a cinemática de rotação fundamenta a compreensão do movimento de corpos celestes. Planetas telúricos como a Terra comportam-se como corpos rígidos em rotação coaxial: todos os pontos na crosta terrestre compartilham rigorosamente a mesma velocidade angular ($\omega_{\text{Terra}} \approx 7,29 \times 10^{-5}\text{ rad/s}$), mas a velocidade linear tangencial de um habitante na linha do Equador ($R \approx 6370\text{ km}$) atinge impressionantes $1670\text{ km/h}$, enquanto nos polos geográficos essa velocidade linear é nula. Em contrapartida, corpos cósmicos fluidos como o Sol e os gigantes gasosos (Júpiter e Saturno) não apresentam ligação de corpo rígido, exibindo a chamada rotação diferencial, na qual regiões equatoriais giram com velocidade angular diferente das regiões polares, gerando campos magnéticos colossais e violentas tempestades atmosféricas.

---

## Resumo para Revisão

Para consolidar o aprendizado e facilitar revisões rápidas, o quadro a seguir reúne a correspondência direta e inequívoca entre as grandezas e equações da cinemática linear e da cinemática angular:

| Conceito / Modelo | Cinemática Linear (Translacional) | Cinemática Angular (Rotacional) | Relação de Conversão ($R$) |
|-------------------|-----------------------------------|---------------------------------|-----------------------------|
| **Posição** | Espaço linear: $s$ (em $m$) | Posição angular: $\theta$ (em $rad$) | $s = \theta \cdot R$ |
| **Deslocamento** | $\Delta s$ (em $m$) | $\Delta\theta$ (em $rad$) | $\Delta s = \Delta\theta \cdot R$ |
| **Velocidade** | $v$ (em $m/s$) | $\omega$ (em $rad/s$) | $v = \omega \cdot R$ |
| **Aceleração Tangencial** | $a_t$ (em $m/s^2$) | $\alpha$ (em $rad/s^2$) | $a_t = \alpha \cdot R$ |
| **Aceleração Centrípeta** | $a_{cp} = \frac{v^2}{R}$ (em $m/s^2$) | $a_{cp} = \omega^2 \cdot R$ (em $m/s^2$) | Idênticas via $v = \omega R$ |
| **Movimento Uniforme** | $s(t) = s_0 + v \cdot t$ | $\theta(t) = \theta_0 + \omega \cdot t$ | Multiplicação por $R$ |
| **Velocidade no MUV** | $v(t) = v_0 + a_t \cdot t$ | $\omega(t) = \omega_0 + \alpha \cdot t$ | Multiplicação por $R$ |
| **Posição no MUV** | $s(t) = s_0 + v_0 t + \frac{1}{2}a_t t^2$ | $\theta(t) = \theta_0 + \omega_0 t + \frac{1}{2}\alpha t^2$ | Multiplicação por $R$ |
| **Equação de Torricelli** | $v^2 = v_0^2 + 2 a_t \cdot \Delta s$ | $\omega^2 = \omega_0^2 + 2\alpha \cdot \Delta\theta$ | Multiplicação por $R^2$ |

### Síntese Prática das Relações de Transmissão Mecânica:
1. **Acoplamento por Correia ou Corrente (Periférico):**
   - Mesma velocidade linear periférica: $v_A = v_B$.
   - Relação de frequências e raios: $f_A \cdot R_A = f_B \cdot R_B \iff \omega_A \cdot R_A = \omega_B \cdot R_B$.
   - Sentido de rotação: idêntico em correias convencionais.
2. **Acoplamento por Engrenagens Dentadas (Contato Direto):**
   - Mesma velocidade linear nos dentes: $v_A = v_B$.
   - Relação de frequências e número de dentes: $f_A \cdot N_A = f_B \cdot N_B$.
   - Sentido de rotação: obrigatoriamente invertido entre rodas adjacentes.
3. **Acoplamento Coaxial (Mesmo Eixo Rígido):**
   - Mesma velocidade angular e frequência: $\omega_A = \omega_B \iff f_A = f_B \iff T_A = T_B$.
   - Velocidade linear proporcional ao raio: $\frac{v_A}{R_A} = \frac{v_B}{R_B}$.
   - Sentido de rotação: idêntico.

### Próximos Passos:
- [Avançar para o próximo tópico: Dinâmica do Movimento Circular e Força Centrípeta](fis1-c10-obj3-dinamica-circular.md)

---

## Referências

- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular**: Educação é a Base. Brasília: MEC/SEB, 2018.
- HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. **Fundamentos de Física**: Mecânica. 10. ed. Rio de Janeiro: LTC, 2016. v. 1.
- RAMALHO, Francisco; FERRARO, Nicolau Gilberto; SOARES, Paulo Antônio de Toledo. **Os Fundamentos da Física**: Mecânica. 10. ed. São Paulo: Moderna, 2014. v. 1.
- SEARS, Francis Weston; ZEMANSKY, Mark Waldo; YOUNG, Hugh D.; FREEDMAN, Roger A. **Física I**: Mecânica. 14. ed. São Paulo: Pearson Education do Brasil, 2016.
- TIPLER, Paul Allen; MOSCA, Gene. **Física para Cientistas e Engenheiros**: Mecânica, Oscilações e Ondas, Termodinâmica. 6. ed. Rio de Janeiro: LTC, 2009. v. 1.

---
> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`fis1-c10-obj2-mcu-mcuv-exercicios.md`) utilizando a skill **Exercise Creator**.

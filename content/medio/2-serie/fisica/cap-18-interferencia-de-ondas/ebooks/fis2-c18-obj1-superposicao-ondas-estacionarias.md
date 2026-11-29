---
série: "2ª Série"
disciplina: "Física"
unidade_temática: "Ondulatória"
objeto_de_conhecimento: "Superposição, Interferência de Ondas, Experiência de Young e Ondas Estacionárias"
habilidades: "EM13CNT301, EM13CNT302"
pré-requisitos: "Características fundamentais do movimento ondulatório (comprimento de onda, frequência, amplitude, período e velocidade de propagação $v = \lambda f$), reflexão e refração de ondas."
nível_dificuldade: "Intermediário"
tempo_estimado_de_leitura: "50 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Princípio da Superposição", "Interferência Construtiva", "Interferência Destrutiva", "Diferença de Caminho", "Experiência de Young", "Fenda Dupla", "Ondas Estacionárias", "Nós e Ventres", "Harmônicos"]
fonte_bibliografica: "HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. Fundamentos de Física, Volume 2: Gravitação, Ondas e Termodinâmica. 10. ed. Rio de Janeiro: LTC, 2016; HECHT, Eugene. Óptica. 5. ed. São Paulo: Pearson Education do Brasil, 2017; SEARS, Francis W.; ZEMANSKY, Mark W.; YOUNG, Hugh D.; FREEDMAN, Roger A. Física II: Termodinâmica e Ondas. 14. ed. São Paulo: Pearson Education do Brasil, 2016; TIPLER, Paul A.; MOSCA, Gene. Física para Cientistas e Engenheiros, Volume 1: Mecânica, Oscilações e Ondas, Termodinâmica. 6. ed. Rio de Janeiro: LTC, 2009; BRASIL. Ministério da Educação. Base Nacional Comum Curricular: Educação é a Base. Brasília: MEC, 2018; NUSSENZVEIG, Herch Moysés. Curso de Física Básica, Volume 2: Fluidos, Oscilações e Ondas, Calor. 5. ed. São Paulo: Blucher, 2014."
---

# Superposição, Interferência de Ondas, Experiência de Young e Ondas Estacionárias

## Conceitos

### 1. Introdução ao Comportamento Ondulatório e o Princípio da Superposição Linear
O estudo dos fenômenos ondulatórios constitui um dos pilares mais elegantes da Física clássica e contemporânea. Enquanto partículas materiais dotadas de massa colidem, ricocheteiam ou alteram suas trajetórias quando se encontram no espaço, as ondas exibem uma propriedade radicalmente distinta: duas ou mais perturbações ondulatórias podem ocupar simultaneamente a mesma região espacial sem que uma destrua ou altere permanentemente a identidade da outra (HALLIDAY; RESNICK; WALKER, 2016, p. 120). Após o cruzamento, cada onda prossegue sua propagação preservando sua forma de pulso, sua frequência, seu comprimento de onda, sua amplitude e sua velocidade originais, exatamente como se a outra jamais houvesse existido.

Essa característica fundamental decorre do **Princípio da Superposição Linear**. No regime em que os meios de propagação comportam-se de forma estritamente linear — o que ocorre quando a perturbação mecânica ou eletromagnética não deforma o meio além de seu limite elástico ou de sua resposta linear —, a equação matemática diferencial que rege o movimento ondulatório admite a propriedade da linearidade aditiva (NUSSENZVEIG, 2014, p. 182).

Formalmente, se $y_1(x,t)$ e $y_2(x,t)$ são duas soluções independentes que descrevem perturbações ondulatórias em um meio, a elongação resultante $y_{\text{res}}(x,t)$ em qualquer ponto $x$ e em qualquer instante $t$ é dada rigorosamente pela soma algébrica vetorial ou escalar das elongações individuais:

$$y_{\text{res}}(x,t) = y_1(x,t) + y_2(x,t)$$

Para o caso tridimensional com $N$ perturbações simultâneas, generaliza-se:

$$y_{\text{res}}(\vec{r},t) = \sum_{i=1}^{N} y_i(\vec{r},t)$$

Conforme destacam Sears et al. (2016, p. 115), é fundamental notar que a superposição opera sobre as elongações (deslocamentos em relação à posição de equilíbrio), e não sobre as intensidades energéticas. Durante a superposição de dois pulsos em uma corda esticada:
1. Se ambos os pulsos apresentarem elongações de mesmo sinal (ambos para cima, denominados cristas), a elongação resultante no ponto de cruzamento máximo alcança o valor absoluto $y_{\text{res}} = A_1 + A_2$. Esse fenômeno é denominado reforço ou superposição construtiva.
2. Se os pulsos apresentarem elongações de sinais contrários (uma crista e um vale), a elongação instantânea resultante é dada pela diferença $|A_1 - A_2|$. Se os pulsos forem perfeitamente idênticos em módulo e simetria ($A_1 = A_2 = A$), haverá um instante no qual a corda se torna totalmente retilínea ($y_{\text{res}} = 0$).

Nesse instante de anulação visual, a energia total não desaparece. A energia potencial elástica da corda encontra-se momentaneamente zerada, porém toda a energia do sistema é convertida integralmente em energia cinética transversal máxima dos pontos da corda, garantindo o princípio irrestrito de conservação da energia mecânica (TIPLER; MOSCA, 2009, p. 450). Passado o instante de coincidência, os pulsos emergem inalterados e continuam suas viagens em sentidos opostos.

---

### 2. Interferência de Ondas: Condições de Coerência e Diferença de Caminho
Quando a superposição ocorre entre trens de ondas contínuos, periódicos e de mesma frequência, o fenômeno resultante recebe o nome específico de **interferência** (HECHT, 2017, p. 240). Para que padrões estacionários de interferência estáveis e mensuráveis possam ser observados em um meio, duas condições essenciais precisam ser satisfeitas pelas fontes emissoras:
1. **Monocromaticidade (ou mesma frequência):** As fontes devem emitir ondas com rigorosamente o mesmo comprimento de onda $\lambda$ e frequência $f$, o que assegura velocidades de fase coincidentes no mesmo meio homogêneo.
2. **Coerência temporal e espacial:** As fontes devem manter uma diferença de fase inicial $\Delta \phi_0$ estritamente constante ao longo do tempo. Se a diferença de fase flutuar aleatoriamente com o tempo — como ocorre com duas lâmpadas incandescentes comuns —, o padrão de interferência varia milhões de vezes por segundo, resultando apenas em uma média temporal uniforme detectável pelos sentidos humanos.

Considere duas fontes pontuais coerentes e em fase ($\Delta \phi_0 = 0$), designadas por $F_1$ e $F_2$, imersas em um meio homogêneo e emitindo ondas esféricas ou circulares de comprimento de onda $\lambda$. Seja $P$ um ponto qualquer de observação no espaço, situado a uma distância $d_1$ da fonte $F_1$ e a uma distância $d_2$ da fonte $F_2$.

A diferença de distâncias percorridas pelas duas ondas até o ponto de encontro $P$ é denominada **diferença de caminho** ($\Delta d$):

$$\Delta d = |d_1 - d_2|$$

Como a fase de uma onda propaga-se no espaço à taxa de $2\pi$ radianos para cada comprimento de onda $\lambda$ percorrido, a diferença de caminho físico traduz-se diretamente em uma diferença de fase geométrica $\Delta \phi$ entre as duas perturbações ao chegarem a $P$:

$$\Delta \phi = \frac{2\pi}{\lambda} \Delta d = k \cdot \Delta d$$

Onde $k = \frac{2\pi}{\lambda}$ é o número de onda angular (HALLIDAY; RESNICK; WALKER, 2016, p. 122).

#### A) Critério para Interferência Construtiva Máxima (Fontes em Fase)
A interferência será plenamente construtiva no ponto $P$ quando as duas ondas chegarem rigorosamente em concordância de fase, ou seja, crista encontrando crista e vale encontrando vale. Para que isso ocorra, a diferença de fase deve ser um múltiplo inteiro par de $\pi$ radianos ($\Delta \phi = 2m\pi$, com $m \in \{0, 1, 2, 3, \dots\}$).

Igualando as relações:

$$\frac{2\pi}{\lambda} \Delta d = 2m\pi \implies \Delta d = m \lambda \quad (m = 0, 1, 2, 3, \dots)$$

Podemos também escrever este critério em termos de meios comprimentos de onda ($\frac{\lambda}{2}$):

$$\Delta d = 2m \cdot \frac{\lambda}{2} = p \cdot \frac{\lambda}{2} \quad (p \text{ é um número par})$$

Nos pontos em que essa condição é satisfeita, a amplitude resultante atinge o dobro da amplitude individual ($A_{\text{res}} = 2A_0$), e a intensidade da onda (que é proporcional ao quadrado da amplitude) atinge quatro vezes a intensidade de uma fonte isolada ($I_{\text{res}} = 4I_0$).

#### B) Critério para Interferência Destrutiva Total (Fontes em Fase)
A interferência será totalmente destrutiva no ponto $P$ quando as ondas chegarem em oposição de fase, ou seja, uma crista coincidindo exatamente com um vale. Isso ocorre quando a diferença de fase é um múltiplo ímpar de $\pi$ radianos ($\Delta \phi = (2m + 1)\pi$, com $m \in \{0, 1, 2, 3, \dots\}$).

Relacionando com a diferença de caminho:

$$\frac{2\pi}{\lambda} \Delta d = (2m + 1)\pi \implies \Delta d = \left(m + \frac{1}{2}\right)\lambda = (2m + 1)\frac{\lambda}{2} \quad (m = 0, 1, 2, 3, \dots)$$

Aqui, a diferença de distâncias é um número ímpar de semi-comprimentos de onda:

$$\Delta d = i \cdot \frac{\lambda}{2} \quad (i \text{ é um número ímpar})$$

Se as fontes possuem a mesma amplitude original ($A_1 = A_2 = A_0$), a superposição gera amplitude nula ($A_{\text{res}} = 0$) e intensidade zero. Em ondas mecânicas na água, a superfície permanece em repouso estático nesses pontos; em acústica, tem-se uma zona de silêncio; em ondas luminosas, observa-se uma linha escura de interferência (HECHT, 2017, p. 242).

> **Atenção à Fase Inicial:** Caso as duas fontes estejam oscilando em oposição de fase ($\Delta \phi_0 = \pi$), os critérios se invertem: $\Delta d = m\lambda$ torna-se condição de interferência destrutiva, e $\Delta d = (2m + 1)\frac{\lambda}{2}$ torna-se condição de interferência construtiva (SEARS et al., 2016, p. 118).

---

### 3. A Experiência da Fenda Dupla de Thomas Young (1801)
No início do século XIX, a física encontrava-se dominada pela visão corpuscular da luz formulada por Sir Isaac Newton em sua obra *Opticks*. Newton sustentava que feixes de luz eram feixes de partículas materiais ("corpúsculos"). No entanto, em 1801, o médico e polímata britânico Thomas Young concebeu e executou um experimento crucial que forneceu a primeira comprovação experimental irrefutável da natureza ondulatória da luz (HECHT, 2017, p. 244).

Young compreendeu que tentar produzir interferência luminosa usando duas velas ou fontes térmicas independentes era impossível devido à ausência de coerência entre emissões atômicas aleatórias. Para superar esse obstáculo, Young desenhou uma montagem engenhosa:
1. Uma fonte pontual de luz solar iluminava uma primeira fenda estreita simples $S_0$, que por difração criava uma frente de onda coerente e esférica.
2. Essa frente de onda atingia simultaneamente duas fendas muito estreitas e paralelas, $S_1$ e $S_2$, separadas por uma distância milimétrica $d$.
3. Pelo Princípio de Huygens, $S_1$ e $S_2$ atuavam como duas fontes secundárias síncronas, perfeitamente em fase e coerentes entre si.
4. As ondas difratadas por $S_1$ e $S_2$ propagavam-se e superpunham-se sobre um anteparo opaco posicionado a uma distância macroscópica $D$ ($D \gg d$).

Em vez de projetar na tela duas faixas brilhantes correspondentes às sombras geométricas das fendas (como previa o modelo corpuscular), Young observou uma série alternada de faixas claras (franjas brilhantes) e faixas escuras (franjas de sombra), dispostas simetricamente em torno de um máximo central brilhante.

#### Dedução Geométrica do Padrão de Franjas
Para modelar quantitativamente o experimento no escopo do Ensino Médio, analisamos a geometria dos raios de luz emitidos por $S_1$ e $S_2$ até um ponto genérico $P$ no anteparo, localizado a uma coordenada vertical $y$ medida a partir do centro óptico da tela ($y = 0$).

A distância entre as fendas é $d$, e a distância das fendas ao anteparo é $D$. Como a distância $D$ é ordinariamente da ordem de metros ($1\text{ m}$ a $3\text{ m}$) e a separação $d$ é da ordem de décimos de milímetro ($0,1\text{ mm}$ a $0,5\text{ mm}$), temos a condição geométrica de campo distante (aproximação de Fraunhofer):

$$D \gg d \quad \text{e} \quad D \gg y$$

Sob essa condição, os dois raios luminosos traçados de $S_1$ e $S_2$ até o ponto distante $P$ formam segmentos de reta que são praticamente paralelos entre si, fazendo um ângulo angular $\theta$ com o eixo de simetria horizontal do sistema.

Traçando uma perpendicular a partir de $S_1$ sobre o raio proveniente de $S_2$, forma-se um triângulo retângulo infinitesimal de hipotenusa igual a $d$. A diferença geométrica de caminho óptico $\Delta d$ entre os dois percursos corresponde ao cateto oposto desse triângulo:

$$\Delta d = d \sin \theta$$

No triângulo macroscópico formado pelo centro das fendas, a origem do anteparo e o ponto $P$, a tangente do ângulo de deflexão $\theta$ é dada por:

$$\tan \theta = \frac{y}{D}$$

Como as franjas de interesse localizam-se em ângulos extremamente pequenos ($\theta \ll 1\text{ rad}$, tipicamente frações de grau), podemos empregar com rigor a **aproximação paraxial de pequenos ângulos**:

$$\sin \theta \approx \tan \theta \approx \frac{y}{D}$$

Substituindo a aproximação na expressão da diferença de caminho:

$$\Delta d = d \cdot \frac{y}{D}$$

#### Posição dos Máximos de Interferência (Franjas Claras)
Aplicando o critério de interferência construtiva ($\Delta d = m \lambda$, onde $m \in \{0, \pm 1, \pm 2, \dots\}$ representa a ordem da franja):

$$d \cdot \frac{y_m}{D} = m \lambda \implies y_m = m \frac{\lambda D}{d}$$

- Para $m = 0$, temos $y_0 = 0$, que define o **máximo central brilhante**.
- Para $m = \pm 1$, temos os **máximos de 1ª ordem**, localizados simetricamente em $y = \pm \frac{\lambda D}{d}$.
- Para $m = \pm 2$, temos os **máximos de 2ª ordem**, em $y = \pm \frac{2\lambda D}{d}$.

#### Posição dos Mínimos de Interferência (Franjas Escuras)
Aplicando a condição de interferência destrutiva ($\Delta d = \left(m + \frac{1}{2}\right)\lambda$):

$$d \cdot \frac{y_m'}{D} = \left(m + \frac{1}{2}\right)\lambda \implies y_m' = \left(m + \frac{1}{2}\right)\frac{\lambda D}{d} \quad (m = 0, \pm 1, \pm 2, \dots)$$

- Para $m = 0$ e $m = -1$, obtemos os primeiros mínimos escuros situados em $y = \pm \frac{1}{2}\frac{\lambda D}{d}$.

#### A Largura da Interfranja ($\Delta y$)
A distância linear constante entre dois máximos de interferência sucessivos (ou entre dois mínimos sucessivos) no anteparo é denominada largura da interfranja ou espaçamento entre franjas ($\Delta y$):

$$\Delta y = y_{m+1} - y_m = (m+1)\frac{\lambda D}{d} - m\frac{\lambda D}{d} = \frac{\lambda D}{d}$$

Essa equação estabelece relações funcionais diretas vitais para a instrumentação óptica:
1. O espaçamento $\Delta y$ é diretamente proporcional ao comprimento de onda da luz ($\lambda$). Luz vermelha ($\lambda \approx 700\text{ nm}$) produz franjas mais espaçadas do que luz azul ($\lambda \approx 450\text{ nm}$).
2. O espaçamento $\Delta y$ é diretamente proporcional à distância até a tela ($D$). Afastar o anteparo amplia o padrão projetado.
3. O espaçamento $\Delta y$ é inversamente proporcional à distância entre as fendas ($d$). Fendas mais próximas alargam as franjas, facilitando a resolução óptica a olho nu.

---

### 4. Ondas Estacionárias: Mecanismo de Formação e Topologia
Quando uma perturbação periódica incide sobre uma fronteira rígida ou elástica, ela sofre reflexão e passa a se propagar no sentido oposto pelo mesmo meio. A superposição contínua entre a onda incidente e a onda refletida origina uma estrutura vibratória com características singulares denominada **onda estacionária** (TIPLER; MOSCA, 2009, p. 452).

Ao contrário das ondas progressivas comuns, que transportam perturbações e transferem energia líquida através do espaço, as ondas estacionárias **não viajam**. Seus perfis de cristas e vales oscilam estritamente no mesmo lugar geográfico, motivo pelo qual recebem a designação de "estacionárias".

#### Dedução Analítica da Função da Onda Estacionária
Considere duas ondas transversais senoidais idênticas propagando-se em sentidos opostos ao longo de uma corda sob tensão mecânica. Suas funções de onda podem ser representadas por:

$$y_1(x,t) = A_0 \sin(kx - \omega t) \quad (\text{onda propagando-se para a direita})$$

$$y_2(x,t) = A_0 \sin(kx + \omega t) \quad (\text{onda propagando-se para a esquerda})$$

Onde $A_0$ é a amplitude individual, $k = \frac{2\pi}{\lambda}$ é o número de onda angular e $\omega = 2\pi f$ é a frequência angular de oscilação.

Pelo Princípio da Superposição Linear, a onda resultante é:

$$y_{\text{res}}(x,t) = y_1(x,t) + y_2(x,t) = A_0 [\sin(kx - \omega t) + \sin(kx + \omega t)]$$

Utilizando a identidade trigonométrica clássica de prostaférese (soma de senos):

$$\sin(A) + \sin(B) = 2 \sin\left(\frac{A + B}{2}\right) \cos\left(\frac{A - B}{2}\right)$$

Fazendo $A = kx + \omega t$ e $B = kx - \omega t$:

$$\frac{A+B}{2} = kx \quad \text{e} \quad \frac{A-B}{2} = \omega t$$

Substituindo diretamente na expressão da onda resultante:

$$y_{\text{res}}(x,t) = [2A_0 \sin(kx)] \cos(\omega t)$$

Essa expressão algébrica revela o desdobramento físico mais relevante das ondas estacionárias:
1. O termo temporal $\cos(\omega t)$ indica que cada elemento infinitesimal do meio executa um Movimento Harmônico Simples (MHS) puro no tempo com a mesma frequência angular $\omega$ das ondas originais.
2. O termo espacial $[2A_0 \sin(kx)]$ representa a **amplitude local** $A(x)$ desse MHS, que agora não é mais constante, mas depende fortemente da posição espacial $x$:

$$A(x) = |2A_0 \sin(kx)|$$

#### Nós e Ventres de uma Onda Estacionária
Devido à dependência espacial senoidal da amplitude, estabelecem-se no meio dois tipos fundamentais de pontos topológicos (NUSSENZVEIG, 2014, p. 185):

1. **Nós (ou Pontos Nodais):** São os pontos do meio que permanecem permanentemente em repouso estático absoluto. Sua amplitude é zero ($A(x) = 0$). Isso ocorre nos valores de $x$ em que $\sin(kx) = 0$:

$$kx = n\pi \implies \frac{2\pi}{\lambda} x = n\pi \implies x_n = n \frac{\lambda}{2} \quad (n = 0, 1, 2, 3, \dots)$$

A distância física entre dois nós consecutivos é exatamente igual a meio comprimento de onda:

$$\Delta x_{\text{nó-nó}} = \frac{\lambda}{2}$$

2. **Ventres (ou Antinós / Pontos Antinodais):** São os pontos do meio que oscilam com a elongação máxima possível, atingindo o dobro da amplitude das ondas originais ($A(x) = 2A_0$). Isso ocorre quando $|\sin(kx)| = 1$:

$$kx = \left(n + \frac{1}{2}\right)\pi \implies \frac{2\pi}{\lambda} x = \left(n + \frac{1}{2}\right)\pi \implies x_n' = (2n + 1)\frac{\lambda}{4} \quad (n = 0, 1, 2, 3, \dots)$$

A distância física entre dois ventres consecutivos também vale meio comprimento de onda:

$$\Delta x_{\text{ventre-ventre}} = \frac{\lambda}{2}$$

Já a distância entre um nó e o ventre imediatamente vizinho é dada por um quarto de comprimento de onda:

$$\Delta x_{\text{nó-ventre}} = \frac{\lambda}{4}$$

Como os nós estão continuamente parados, a energia mecânica não pode fluir através deles. Em uma onda estacionária, a energia fica "confinada" ou armazenada entre os nós sucessivos, oscilando continuamente entre energia cinética máxima (quando a corda cruza a posição reta de equilíbrio) e energia potencial máxima (quando a corda atinge a deformação máxima nos ventres).

---

### 5. Modos Normais de Vibração e Harmônicos em Sistemas Confinados
Quando uma onda propaga-se em um sistema finito delimitado por fronteiras físicas — como uma corda de violão presa nas duas extremidades ou uma coluna de ar confinada em um tubo sonoro —, as condições de contorno impõem que apenas comprimentos de onda discretos e específicos possam estabelecer ondas estacionárias estáveis. Esses padrões vibratórios discretos são denominados **modos normais de vibração** ou **harmônicos** (SEARS et al., 2016, p. 122).

#### A) Cordas Vibrantes com Extremidades Fixas
Se uma corda de comprimento $L$ está presa rigidamente nas posições $x = 0$ e $x = L$, os pontos extremos não podem oscilar, atuando compulsoriamente como **nós**:

$$y(0,t) = 0 \quad \text{e} \quad y(L,t) = 0$$

Para que a extremidade $x = L$ seja um nó, o comprimento total da corda deve acomodar um número inteiro $n$ de ventres, ou seja, um número inteiro de semi-comprimentos de onda:

$$L = n \cdot \frac{\lambda_n}{2} \quad \implies \quad \lambda_n = \frac{2L}{n} \quad (n = 1, 2, 3, \dots)$$

Utilizando a equação fundamental da ondulatória $v = \lambda_n f_n$, onde $v$ é a velocidade de propagação da onda na corda — determinada pela fórmula de Taylor a partir da força de tração $T$ e da densidade linear de massa $\mu = \frac{m}{L}$, $v = \sqrt{\frac{T}{\mu}}$ —, obtemos o espectro de frequências discretas permitidas:

$$f_n = \frac{v}{\lambda_n} = n \cdot \frac{v}{2L} \quad (n = 1, 2, 3, \dots)$$

- **Para $n = 1$:** Obtemos o **Modo Fundamental** (ou **1º Harmônico**), com frequência $f_1 = \frac{v}{2L}$. A corda vibra com um único ventre central e dois nós nas extremidades ($L = \frac{\lambda_1}{2}$).
- **Para $n = 2$:** Temos o **2º Harmônico**, com $f_2 = 2 \cdot \frac{v}{2L} = 2f_1$. A corda possui dois ventres e três nós ($L = \lambda_2$).
- **Para $n$ genérico:** A frequência do $n$-ésimo harmônico é simplesmente um múltiplo inteiro da frequência fundamental:

$$f_n = n \cdot f_1$$

#### B) Tubos Sonoros
O mesmo princípio de ressonância estacionária aplica-se às ondas longitudinais de pressão e deslocamento em colunas gasosas no interior de tubos sonoros:
1. **Tubos Abertos nas Duas Extremidades:** As duas extremidades abertas estão em contato com a atmosfera externa e movimentam-se livremente, formando compulsoriamente **ventres de deslocamento**. O comprimento $L$ deve conter um número inteiro de semi-comprimentos de onda:

$$L = n \frac{\lambda_n}{2} \implies f_n = n \frac{v_{\text{som}}}{2L} \quad (n = 1, 2, 3, \dots)$$

Todos os harmônicos (pares e ímpares: $f_1, 2f_1, 3f_1, \dots$) estão presentes na série harmônica.
2. **Tubos Fechados em uma Extremidade:** A extremidade fechada impede a movimentação do ar, formando um **nó de deslocamento**, enquanto a extremidade aberta forma um **ventre de deslocamento**. A distância entre um nó e um ventre é de um número ímpar de quartos de comprimento de onda:

$$L = (2n - 1)\frac{\lambda_n}{4} \implies f_n = (2n - 1)\frac{v_{\text{som}}}{4L} \quad (n = 1, 2, 3, \dots)$$

Nesse caso, a frequência fundamental é $f_1 = \frac{v_{\text{som}}}{4L}$, e o sistema só é capaz de ressoar nos **harmônicos ímpares** ($f_1, 3f_1, 5f_1, \dots$), sendo completamente excluídos os harmônicos pares.

---

## Exemplos (Na Prática)

### Exemplo 1: Interferência Acústica com Duas Caixas de Som em Linha
Dois alto-falantes idênticos, $A$ e $B$, estão separados por uma distância de $3,00\text{ m}$ sobre o palco de um auditório. Os alto-falantes são excitados pelo mesmo gerador de áudio e emitem ondas sonoras senoidais perfeitamente em fase com uma frequência constante de $680\text{ Hz}$. A velocidade de propagação do som no ar ambiente é de $340\text{ m/s}$. Um ouvinte parte do ponto médio exato entre os dois alto-falantes e caminha em linha reta diretamente em direção ao alto-falante $B$. 

Deseja-se determinar:
1. O comprimento de onda $\lambda$ do sinal sonoro emitido.
2. A distância que o ouvinte deve percorrer a partir do ponto central até encontrar a primeira zona de interferência destrutiva (mínimo de intensidade sonora).
3. A posição do primeiro ponto onde o som volta a atingir uma intensidade máxima reforçada (interferência construtiva).

#### Resolução Passo a Passo:

**Etapa 1: Cálculo do comprimento de onda:**
Aplicando a equação fundamental da ondulatória:

$$v = \lambda \cdot f \implies \lambda = \frac{v}{f}$$

Substituindo os valores conhecidos:

$$\lambda = \frac{340\text{ m/s}}{680\text{ Hz}} = 0,50\text{ m}$$

**Etapa 2: Localização da primeira zona de interferência destrutiva:**
Seja $O$ a posição central entre as caixas. A caixa $A$ está localizada em $x_A = -1,50\text{ m}$ e a caixa $B$ em $x_B = +1,50\text{ m}$.
Quando o ouvinte caminha uma distância $x$ em direção a $B$, sua nova coordenada é $x$ ($0 \le x < 1,50\text{ m}$).
A distância do ouvinte até a caixa $A$ torna-se $d_A = 1,50 + x$, e a distância até a caixa $B$ torna-se $d_B = 1,50 - x$.
A diferença de caminhos percorridos pelo som é:

$$\Delta d = d_A - d_B = (1,50 + x) - (1,50 - x) = 2x$$

Para haver interferência destrutiva de primeira ordem ($m = 0$) entre fontes que oscilam em fase, a diferença de caminho deve ser igual a meio comprimento de onda:

$$\Delta d = 1 \cdot \frac{\lambda}{2}$$

Substituindo $\Delta d = 2x$ e $\lambda = 0,50\text{ m}$:

$$2x = \frac{0,50}{2} = 0,25\text{ m} \implies x = \frac{0,25}{2} = 0,125\text{ m} = 12,5\text{ cm}$$

Portanto, ao caminhar apenas $12,5\text{ cm}$ para a direita do centro, o ouvinte experimenta uma queda drástica na intensidade sonora devido à anulação quase completa das pressões sonoras das duas fontes.

**Etapa 3: Localização do próximo ponto de intensidade máxima:**
O próximo máximo de interferência construtiva ocorre quando a diferença de caminho atinge um comprimento de onda completo ($\Delta d = 1 \cdot \lambda$):

$$2x = \lambda \implies 2x = 0,50\text{ m} \implies x = 0,25\text{ m} = 25,0\text{ cm}$$

A $25,0\text{ cm}$ do centro, as ondas voltam a se somar em fase com amplitude duplicada ($2A_0$) e intensidade quadruplicada.

---

### Exemplo 2: O Experimento da Fenda Dupla de Young com Laser Óptico
Em um laboratório escolar de Física, um professor projeta um feixe de laser de hélio-neônio com comprimento de onda de $\lambda = 632,8\text{ nm}$ ($632,8 \times 10^{-9}\text{ m}$) sobre uma lâmina opaca contendo duas fendas paralelas separadas por uma distância $d = 0,20\text{ mm}$ ($2,0 \times 10^{-4}\text{ m}$). O padrão de interferência é observado em um anteparo branco posicionado a $D = 2,50\text{ m}$ das fendas.

Pede-se determinar:
1. A largura da interfranja $\Delta y$ (espaçamento entre o centro de duas franjas claras consecutivas).
2. A distância linear entre o máximo central brilhante ($m = 0$) e a terceira franja escura lateral.
3. Se o dispositivo fosse submerso em um tanque transparente contendo água pura (cujo índice de refração é $n = 1,33$), o que ocorreria com o espaçamento entre as franjas de interferência?

#### Resolução Passo a Passo:

**Etapa 1: Cálculo da interfranja $\Delta y$:**
Utilizando a fórmula deduzida para a largura da interfranja na aproximação paraxial de Young:

$$\Delta y = \frac{\lambda D}{d}$$

Substituindo os dados nas unidades padrão do Sistema Internacional (SI):

$$\Delta y = \frac{(632,8 \times 10^{-9}\text{ m}) \times 2,50\text{ m}}{2,0 \times 10^{-4}\text{ m}}$$

$$\Delta y = \frac{1,582 \times 10^{-6}}{2,0 \times 10^{-4}} = 7,91 \times 10^{-3}\text{ m} = 7,91\text{ mm}$$

Cada par de franjas brilhantes está separado por aproximadamente $7,91\text{ milímetros}$, um valor perfeitamente mensurável a olho nu com uma régua milimetrada comum.

**Etapa 2: Posição da terceira franja escura:**
A posição das franjas escuras é regida pela condição:

$$y_m' = \left(m + \frac{1}{2}\right)\frac{\lambda D}{d} = \left(m + \frac{1}{2}\right)\Delta y$$

As ordens das franjas escuras são:
- 1ª franja escura: $m = 0 \implies y_1' = 0,5 \cdot \Delta y$
- 2ª franja escura: $m = 1 \implies y_2' = 1,5 \cdot \Delta y$
- 3ª franja escura: $m = 2 \implies y_3' = 2,5 \cdot \Delta y$

Calculando o valor numérico:

$$y_3' = 2,5 \times 7,91\text{ mm} = 19,775\text{ mm} \approx 1,98\text{ cm}$$

A terceira franja escura encontra-se a cerca de $1,98\text{ cm}$ do centro da figura de interferência.

**Etapa 3: Efeito da imersão em água ($n = 1,33$):**
Ao penetrar na água, a frequência da luz permanece invariável ($f = \text{constante}$), pois a frequência é uma assinatura determinada exclusivamente pela fonte emissora. Entretanto, a velocidade de propagação da luz diminui segundo o índice de refração do meio: $v = \frac{c}{n}$.
Consequentemente, o comprimento de onda no meio aquoso torna-se menor:

$$\lambda' = \frac{\lambda}{n} = \frac{632,8\text{ nm}}{1,33} \approx 475,8\text{ nm}$$

Como o espaçamento entre as franjas é diretamente proporcional a $\lambda$ ($\Delta y' = \frac{\lambda' D}{d}$), o novo espaçamento será:

$$\Delta y' = \frac{\Delta y}{n} = \frac{7,91\text{ mm}}{1,33} \approx 5,95\text{ mm}$$

Conclui-se que todo o padrão de interferência sofre uma contração espacial, tornando as franjas mais apertadas e próximas entre si.

---

### Exemplo 3: Análise de Ondas Estacionárias na Corda de um Instrumento Musical
A corda mais aguda (corda Mi alta) de um violão clássico tem um comprimento vibratório útil de $L = 65,0\text{ cm}$ ($0,65\text{ m}$) entre os pontos de apoio rígidos da pestana e do cavalete. A massa total desse segmento de corda é de $0,325\text{ g}$ ($3,25 \times 10^{-4}\text{ kg}$). Ao ser afinada no modo fundamental para soar a nota Mi4 ($f_1 = 330\text{ Hz}$), a corda é tensionada mecanicamente pelas cravelhas.

Determinar:
1. A densidade linear de massa $\mu$ da corda e a velocidade $v$ de propagação da onda transversal na corda.
2. A força de tração mecânica $T$ aplicada pelas cravelhas à corda.
3. A frequência do terceiro harmônico emitido pela corda e o comprimento de onda associado a essa vibração estacionária na própria corda.
4. O novo valor da frequência fundamental caso o músico pressione o dedo firmemente sobre o 12º traste do violão, reduzindo o comprimento vibrante da corda exatamente à metade ($L' = \frac{L}{2}$).

#### Resolução Passo a Passo:

**Etapa 1: Cálculo da densidade linear e velocidade de propagação:**
A densidade linear de massa $\mu$ é a razão entre a massa do segmento e seu comprimento:

$$\mu = \frac{m}{L} = \frac{3,25 \times 10^{-4}\text{ kg}}{0,65\text{ m}} = 5,0 \times 10^{-4}\text{ kg/m}$$

Para o modo fundamental ($n = 1$) com extremidades fixas, o comprimento da corda acomoda meio comprimento de onda:

$$L = \frac{\lambda_1}{2} \implies \lambda_1 = 2L = 2 \times 0,65\text{ m} = 1,30\text{ m}$$

A velocidade de propagação é dada por:

$$v = \lambda_1 \cdot f_1 = 1,30\text{ m} \times 330\text{ Hz} = 429\text{ m/s}$$

**Etapa 2: Determinação da tração mecânica $T$:**
Pela fórmula de Taylor para ondas transversais em cordas:

$$v = \sqrt{\frac{T}{\mu}} \implies v^2 = \frac{T}{\mu} \implies T = \mu \cdot v^2$$

Substituindo os valores encontrados:

$$T = (5,0 \times 10^{-4}\text{ kg/m}) \times (429\text{ m/s})^2$$

$$T = (5,0 \times 10^{-4}) \times 184041 = 92,02\text{ N}$$

A força de tração exercida sobre a corda é de aproximadamente $92\text{ Newtons}$ (equivalente à sustentação de uma massa de cerca de $9,4\text{ kg}$ no campo gravitacional terrestre).

**Etapa 3: Frequência e comprimento de onda do terceiro harmônico ($n = 3$):**
A frequência do terceiro harmônico é exatamente o triplo da fundamental:

$$f_3 = 3 \cdot f_1 = 3 \times 330\text{ Hz} = 990\text{ Hz}$$

O comprimento de onda correspondente $\lambda_3$ na corda é:

$$\lambda_3 = \frac{2L}{3} = \frac{2 \times 0,65\text{ m}}{3} = \frac{1,30\text{ m}}{3} \approx 0,433\text{ m} = 43,3\text{ cm}$$

A corda vibrará formando 3 ventres e 4 nós (incluindo as extremidades fixas).

**Etapa 4: Frequência com a corda encurtada pela metade ($L' = 0,325\text{ m}$):**
A tração $T$ e a densidade $\mu$ mantêm-se as mesmas, logo a velocidade $v$ de onda na corda não se altera ($v = 429\text{ m/s}$).
A nova frequência fundamental é:

$$f_1' = \frac{v}{2L'} = \frac{v}{2(L/2)} = 2 \cdot \left(\frac{v}{2L}\right) = 2 \cdot f_1$$

$$f_1' = 2 \times 330\text{ Hz} = 660\text{ Hz}$$

A frequência dobra, elevando o tom musical exatamente em uma oitava completa (nota Mi5).

---

### Exemplo 4: Medição da Velocidade da Luz por Ondas Estacionárias em um Forno de Micro-ondas
Um experimento clássico de laboratório doméstico consiste em utilizar um forno de micro-ondas para medir a velocidade da luz no vácuo ($c$). As micro-ondas eletromagnéticas no interior da cavidade metálica do forno sofrem reflexões sucessivas nas paredes condutoras, estabelecendo um padrão tridimensional de ondas estacionárias. O aparelho opera em uma frequência nominal de $f = 2,45\text{ GHz}$ ($2,45 \times 10^9\text{ Hz}$).

Para visualizar o padrão nodal e antinodal, um estudante desativa o mecanismo de rotação do prato giratório e insere uma travessa plana coberta por uma camada uniforme de queijo ralado. Após ligar o aparelho por $25\text{ segundos}$, observa-se que o queijo derrete apenas em pontos específicos concentrados (onde a oscilação do campo elétrico é máxima, correspondente aos ventres), permanecendo frio e sólido nas regiões intermediárias (onde a oscilação do campo elétrico é nula, correspondente aos nós).
A distância medida entre dois pontos sucessivos de queijo derretido ao longo de uma linha reta é de $d_{\text{ventres}} = 6,12\text{ cm}$.

Pede-se:
1. Calcular o comprimento de onda $\lambda$ das micro-ondas dentro do aparelho.
2. Determinar o valor experimental da velocidade de propagação $c$ da onda eletromagnética e comparar com o valor aceito na literatura ($c \approx 3,00 \times 10^8\text{ m/s}$).

#### Resolução Passo a Passo:

**Etapa 1: Cálculo do comprimento de onda:**
Na teoria das ondas estacionárias, os pontos onde o aquecimento é mais intenso correspondem aos ventres do campo elétrico estacionário. A distância entre dois ventres consecutivos é exatamente igual a meio comprimento de onda:

$$d_{\text{ventres}} = \frac{\lambda}{2} \implies \lambda = 2 \cdot d_{\text{ventres}}$$

Convertendo para metros:

$$\lambda = 2 \times 0,0612\text{ m} = 0,1224\text{ m} = 12,24\text{ cm}$$

**Etapa 2: Determinação da velocidade da onda:**
Aplicando a relação fundamental de onda:

$$c = \lambda \cdot f$$

Substituindo $\lambda = 0,1224\text{ m}$ e $f = 2,45 \times 10^9\text{ Hz}$:

$$c = 0,1224\text{ m} \times (2,45 \times 10^9\text{ s}^{-1}) = 2,9988 \times 10^8\text{ m/s}$$

Arredondando para três algarismos significativos:

$$c \approx 3,00 \times 10^8\text{ m/s}$$

O resultado coincide com extraordinária exatidão com o valor tabelado da velocidade da luz no ar/vácuo, demonstrando que a teoria ondulatória da interferência e ondas estacionárias aplica-se tanto a ondas sonoras e cordas mecânicas quanto a ondas eletromagnéticas de alta frequência.

---

## Erros Comuns

| Padrão de Erro | Explicação | Raciocínio Corretivo |
|---|---|---|
| Acreditar que a interferência destrutiva "aniquila" a energia da onda para sempre. | O estudante observa que a amplitude resultante torna-se nula em um ponto e conclui erroneamente que a energia foi destruída, violando a termodinâmica. | A energia nunca é destruída. Na superposição, ocorre uma redistribuição espacial e temporal da energia. Se em uma região há silêncio ou escuridão (interferência destrutiva), a energia correspondente foi canalizada para as regiões vizinhas de reforço (máximos brilhantes ou sonoros), onde a intensidade atinge quatro vezes a de uma fonte isolada ($I = 4I_0$). |
| Tratar fontes luminosas independentes (ex: dois faróis de carro) como capazes de gerar franjas de interferência estáveis. | O estudante assume que qualquer par de fontes com a mesma cor produzirá padrões visíveis de interferência. | Fontes independentes comuns emitem fótons por emissão espontânea desordenada, com alterações aleatórias de fase a cada nanossegundo. A diferença de fase varia caoticamente, borrando o padrão. É indispensável haver coerência mútua de fase constante, obtida dividindo-se o feixe de uma mesma fonte por difração (fenda de Young) ou usando lasers. |
| Supor que a fórmula de fenda dupla $\Delta y = \frac{\lambda D}{d}$ é válida para qualquer ângulo de observação. | Aplicação cega da expressão quando o ponto no anteparo está muito distante do eixo ou quando $D$ é comparável a $d$. | A expressão $\Delta y = \frac{\lambda D}{d}$ depende estritamente da aproximação paraxial de pequenos ângulos ($\sin \theta \approx \tan \theta \approx \frac{y}{D}$). Para ângulos maiores que $10^\circ$, deve-se usar a relação trigonométrica rigorosa $d \sin \theta = m\lambda$. |
| Confundir a velocidade de propagação de uma onda estacionária com a velocidade de suas ondas progressivas constituintes. | Imaginar que a onda estacionária "viaja" pelo meio com velocidade $v$. | Uma onda estacionária possui velocidade de propagação nula; não há avanço espacial de cristas ou vales. A velocidade $v$ que aparece nas equações ($v = \sqrt{T/\mu}$ ou $v = \lambda f$) é a velocidade das ondas progressivas que, ao colidirem em sentidos opostos, originam o padrão estacionário. |
| Presumir que tubos sonoros fechados em uma extremidade admitem harmônicos de ordens pares. | O estudante tenta calcular a frequência do 2º harmônico em um tubo fechado fazendo $f_2 = 2f_1$. | Tubos com uma extremidade aberta e outra fechada impõem uma condição de contorno assimétrica (nó na extremidade fechada e ventre na aberta), o que restringe as ressonâncias exclusivamente aos harmônicos ímpares ($n = 1, 3, 5, \dots$). Não existem 2º, 4º ou 6º harmônicos em tubos fechados. |
| Esquecer de inverter o critério de interferência caso as fontes estejam em oposição de fase inicial. | Aplicar a regra $\Delta d = m\lambda$ para máximos mesmo quando as fontes emissoras oscilam com defasagem inicial de $180^\circ$ ($\pi\text{ rad}$). | Se as fontes estão em oposição de fase inicial, uma diferença de caminho $\Delta d = 0$ resulta em encontro de crista com vale (mínimo destrutivo). Nesse caso, a condição para interferência construtiva passa a ser $\Delta d = (2m+1)\frac{\lambda}{2}$, e a de destrutiva torna-se $\Delta d = m\lambda$. |

---

## Conexões Interdisciplinares

### 1. Engenharia de Áudio e Acústica: O Fone de Ouvido com Cancelamento Ativo de Ruído (ANC)
O conceito de interferência destrutiva encontra uma de suas aplicações tecnológicas de maior sucesso cotidiano nos fones de ouvido dotados de Cancelamento Ativo de Ruído (*Active Noise Cancelling* - ANC). O dispositivo possui microfones ultra-rápidos voltados para o ambiente externo que captam o ruído sonoro ambiente indesejado (como o zumbido contínuo das turbinas de um avião ou o motor de um ônibus). Um circuito integrado de processamento digital de sinais analisa a forma de onda do ruído e gera instantaneamente, nos alto-falantes internos do fone, uma onda sonora de idêntica frequência e amplitude, porém com fase invertida em exatos $180^\circ$ ($\pi\text{ radianos}$). Quando o ruído externo e o sinal artificial chegam simultaneamente ao canal auditivo do usuário, a superposição das duas pressões acústicas produz interferência destrutiva quase perfeita, resultando em um silêncio acústico perceptível sem a necessidade de aumentar o volume da música.

### 2. Medicina Diagnóstica: Ultrassonografia com Transdutores de Arranjo de Fase (*Phased Array*)
Nos equipamentos modernos de ultrassom médico, a imagem bidimensional do interior do corpo humano não é obtida girando mecanicamente o transdutor, mas sim por meio de interferência controlada de ondas sonoras de alta frequência. Uma fileira de dezenas de pequenos cristais piezoelétricos emite pulsos ultrassônicos com micropulsos de atraso temporal calculados por software. Esses atrasos introduzem diferenças de fase precisas entre os cristais vizinhos, fazendo com que a interferência construtiva das ondas ocorra preferencialmente ao longo de um feixe focalizado em uma direção angular específica (*beamforming*). Ao alterar dinamicamente esses atrasos de fase, o aparelho varre todo o órgão do paciente e mapeia variações de tecidos em tempo real sem qualquer peça mecânica móvel.

### 3. Astrofísica e Radioastronomia: Interferometria de Longa Linha de Base (VLBI)
Para obter imagens com resolução angular suficiente para fotografar a sombra do horizonte de eventos de buracos negros supermassivos — como foi realizado pelo consórcio internacional *Event Horizon Telescope* (EHT) —, um telescópio óptico ou de rádio precisaria ter um diâmetro comparável ao diâmetro do próprio planeta Terra. Como construir uma antena desse porte é fisicamente inviável, os astrônomos utilizam a interferometria. Diversos radiotelescópios espalhados pelo globo (no Chile, no Polo Sul, nos Estados Unidos e na Europa) registram sinais de ondas de rádio do mesmo objeto celeste sincronizados por relógios atômicos de hidrogênio. Ao superpor e correlacionar os sinais computacionalmente, explorando as diferenças de caminho óptico causadas pela curvatura terrestre, os cientistas recriam o padrão de interferência equivalente ao de uma única antena gigante do tamanho da Terra.

### 4. Biologia Evolutiva: Cores Estruturais por Interferência em Seres Vivos
No reino animal, nem todas as cores vibrantes decorrem de pigmentos químicos. Em muitos animais — como nas asas azul-metálicas da borboleta *Morpho peleides*, nas penas iridescentes do pavão e na carapaça brilhante de besouros —, as cores são geradas por **coloração estrutural**. As escamas desses animais são compostas por microestruturas de queratina ou quitina dispostas em camadas periódicas espaçadas por distâncias da ordem de poucas centenas de nanômetros. Quando a luz solar branca atinge essas camadas, as ondas refletidas pelas interfaces sucessivas sofrem interferência. Para comprimentos de onda correspondentes ao azul ($\approx 450\text{ nm}$), a diferença de caminho satisfaz a condição de interferência construtiva máxima ($\Delta d = m\lambda$), refletindo um azul puro e cintilante, enquanto os demais comprimentos de onda sofrem interferência destrutiva e são atenuados.

---

## Resumo para Revisão

- **Princípio da Superposição Linear:** Em meios lineares, a elongação resultante é a soma algébrica direta das elongações de cada onda individual ($y_{\text{res}} = y_1 + y_2$). As ondas mantêm suas propriedades originais após se cruzarem.
- **Conservação de Energia:** Na superposição, a energia não se dissipa nem se aniquila; ela é redistribuída espacialmente entre nós e ventres, oscilando continuamente entre energia cinética e potencial.
- **Critérios de Interferência (Fontes em Fase):**
  - **Construtiva:** $\Delta d = m \lambda = 2m \frac{\lambda}{2}$, onde $m \in \{0, 1, 2, \dots\}$. A amplitude duplica ($A = 2A_0$) e a intensidade quadruplica ($I = 4I_0$).
  - **Destrutiva:** $\Delta d = \left(m + \frac{1}{2}\right)\lambda = (2m + 1)\frac{\lambda}{2}$, onde $m \in \{0, 1, 2, \dots\}$. A amplitude e a intensidade tornam-se nulas ($A = 0$).
- **Experiência da Fenda Dupla de Young (1801):** Provou conclusivamente a natureza ondulatória da luz ao gerar franjas de interferência estáveis a partir de duas fendas coerentes separadas por $d$, projetadas em um anteparo a uma distância $D$.
- **Equações de Young:** Posição das franjas claras: $y_m = m \frac{\lambda D}{d}$; largura constante da interfranja: $\Delta y = \frac{\lambda D}{d}$.
- **Ondas Estacionárias:** Formadas pela superposição de duas ondas progressivas harmônicas de mesma amplitude e frequência propagando-se em sentidos opostos. Sua equação é $y(x,t) = [2A_0 \sin(kx)] \cos(\omega t)$. Não transportam energia ao longo do meio.
- **Nós e Ventres:**
  - **Nós:** Pontos fixos com amplitude estritamente nula ($A = 0$), separados consecutivamente por $\Delta x = \frac{\lambda}{2}$.
  - **Ventres:** Pontos com amplitude máxima de oscilação ($A = 2A_0$), separados consecutivamente por $\Delta x = \frac{\lambda}{2}$.
  - A distância entre um nó e o ventre vizinho é $\Delta x = \frac{\lambda}{4}$.
- **Modos Normais em Cordas Fixas e Tubos Abertos:** Harmônicos múltiplos inteiros da frequência fundamental: $f_n = n \frac{v}{2L} = n f_1$ ($n = 1, 2, 3, \dots$).
- **Tubos Sonoros Fechados em uma Extremidade:** Harmônicos exclusivamente ímpares: $f_n = (2n - 1)\frac{v}{4L}$ ($n = 1, 2, 3, \dots$).
- [Capítulo 19: Difração, Polarização e Óptica Física](../cap-19-difracao-polarizacao/ebooks/fis2-c19-obj1-difracao-e-polarizacao.md)

---

## Referências

- BRASIL. Ministério da Educação. Base Nacional Comum Curricular: Educação é a Base. Brasília: MEC/SEB, 2018.
- HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. Fundamentos de Física, Volume 2: Gravitação, Ondas e Termodinâmica. 10. ed. Rio de Janeiro: LTC, 2016.
- HECHT, Eugene. Óptica. 5. ed. São Paulo: Pearson Education do Brasil, 2017.
- NUSSENZVEIG, Herch Moysés. Curso de Física Básica, Volume 2: Fluidos, Oscilações e Ondas, Calor. 5. ed. São Paulo: Blucher, 2014.
- SEARS, Francis W.; ZEMANSKY, Mark W.; YOUNG, Hugh D.; FREEDMAN, Roger A. Física II: Termodinâmica e Ondas. 14. ed. São Paulo: Pearson Education do Brasil, 2016.
- TIPLER, Paul A.; MOSCA, Gene. Física para Cientistas e Engenheiros, Volume 1: Mecânica, Oscilações e Ondas, Termodinâmica. 6. ed. Rio de Janeiro: LTC, 2009.

---
> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`fis2-c18-obj1-superposicao-ondas-estacionarias-exercicios.md`) utilizando a skill **Exercise Creator**.

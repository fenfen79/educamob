---
série: "2ª Série EM"
disciplina: "Física"
unidade_temática: "Ondulatória e Acústica"
objeto_de_conhecimento: "Acústica Musical: Cordas Vibrantes, Tubos Sonoros Abertos e Fechados"
habilidades: "EM13CNT106, EM13CNT301, EM13CNT302"
pré-requisitos: "Equação fundamental da ondulatória (v = lambda * f), natureza mecânica e longitudinal das ondas sonoras, reflexão com e sem inversão de fase, princípio de superposição e formação de ondas estacionárias."
nível_dificuldade: "Intermediário"
tempo_estimado_de_leitura: "45 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["acústica musical", "cordas vibrantes", "tubos sonoros abertos", "tubos sonoros fechados", "frequência fundamental", "série harmônica", "fórmula de Taylor", "ondas estacionárias", "nó de deslocamento", "ventre de pressão"]
fonte_bibliografica: "Base Nacional Comum Curricular (BRASIL, 2018); HALLIDAY, David; RESNICK, Robert; WALKER, Jearl (2016); NUSSENZVEIG, Herch Moysés (2014); SEARS, Francis W.; ZEMANSKY, Mark W.; YOUNG, Hugh D.; FREEDMAN, Roger A. (2016); TIPLER, Paul Allen; MOSCA, Gene (2009); HEWITT, Paul G. (2015)."
---

# Acústica Musical: Cordas Vibrantes, Tubos Sonoros Abertos e Fechados

## Conceitos

### 1. Ondas Estacionárias e Condições de Contorno na Acústica
A acústica musical estuda a produção, a propagação e a percepção dos sons gerados por sistemas osciladores periódicos, como cordas esticadas, colunas de ar confinadas em tubos e membranas elásticas (HALLIDAY; RESNICK; WALKER, 2016, p. 88). Diferente dos ruídos, que se caracterizam por perturbações desordenadas e espectro contínuo de frequências, os sons musicais organizam-se em torno de frequências discretas bem determinadas, chamadas de frequências de ressonância ou modos normais de vibração (HEWITT, 2015, p. 405).

O alicerce da geração de notas musicais reside no fenômeno da **onda estacionária**. Quando uma onda senoidal progressiva propaga-se por um meio limitado e sofre reflexões consecutivas em suas extremidades, as ondas incidentes e refletidas combinam-se segundo o **Princípio da Superposição Linear** (NUSSENZVEIG, 2014, p. 132). 

Considere duas ondas senoidais unidimensionais de mesma amplitude $A$, mesma pulsação $\omega$, mesmo comprimento de onda $\lambda$ e, portanto, mesmo número de onda $k = rac{2\pi}{\lambda}$, propagando-se em sentidos opostos ao longo de uma direção $x$:
$$y_1(x, t) = A \operatorname{sen}(k x - \omega t)$$
$$y_2(x, t) = A \operatorname{sen}(k x + \omega t)$$

Aplicando a identidade trigonométrica da transformação da soma de senos em produto ($\operatorname{sen}(a) + \operatorname{sen}(b) = 2 \operatorname{sen}\left(rac{a+b}{2}ight) \cos\left(rac{a-b}{2}ight)$), a perturbação resultante $y(x, t) = y_1(x, t) + y_2(x, t)$ assume a forma:
$$y(x, t) = \left[ 2A \operatorname{sen}(k x) ight] \cos(\omega t)$$

Essa expressão matemática revela as propriedades essenciais da onda estacionária:
1. **Separação Espaço-Temporal:** O termo temporal $\cos(\omega t)$ indica que cada partícula do meio executa um Movimento Harmônico Simples (MHS) com a mesma frequência angular $\omega$ da onda original. Contudo, o termo espacial $2A \operatorname{sen}(k x)$ determina que a amplitude de oscilação não é uniforme, dependendo exclusivamente da posição $x$ ocupada pela partícula.
2. **Nós (ou Nodos):** São os pontos do meio que permanecem estritamente em repouso em qualquer instante de tempo. Ocorrem nas coordenadas espaciais onde a amplitude resultante se anula, isto é, onde $\operatorname{sen}(k x) = 0$:
$$k x = m \pi \implies rac{2\pi}{\lambda} x = m \pi \implies x = m rac{\lambda}{2}, \quad 	ext{com } m \in \{0, 1, 2, 3, \dots\}$$
A distância entre dois nós consecutivos é rigorosamente igual a meio comprimento de onda ($rac{\lambda}{2}$).
3. **Ventres (ou Antinós):** São os pontos que oscilam com a elongação máxima possível, atingindo amplitude $2A$. Ocorrem onde $|\operatorname{sen}(k x)| = 1$:
$$k x = \left(m + rac{1}{2}ight) \pi \implies x = \left(m + rac{1}{2}ight) rac{\lambda}{2}, \quad 	ext{com } m \in \{0, 1, 2, 3, \dots\}$$
A distância entre dois ventres consecutivos é igual a $rac{\lambda}{2}$, e a distância entre um nó e o ventre adjacente equivale a um quarto de comprimento de onda ($rac{\lambda}{4}$).
4. **Confinamento de Energia:** Em uma onda progressiva (viajante), a energia mecânica flui continuamente através do espaço. Na onda estacionária, como os nós são pontos imóveis ($v = 0$ em todos os instantes), o fluxo de potência líquida através de qualquer nó é estritamente nulo. A energia mecânica fica aprisionada entre os nós adjacentes, transformando-se ciclicamente de energia cinética em energia potencial elástica (SEARS et al., 2016, p. 94).

Em instrumentos musicais reais, o comprimento físico $L$ do corpo ressonante impõe **condições de contorno** nas extremidades. Essas restrições geométricas selecionam apenas um conjunto discreto de comprimentos de onda possíveis, estabelecendo a chamada **série harmônica** (TIPLER; MOSCA, 2009, p. 488).

---

### 2. Cordas Vibrantes: Dedução dos Modos Normais e Leis de Mersenne
Instrumentos de corda — como o violão, o violino, o piano e a harpa — utilizam fios flexíveis tensionados e fixados em ambas as extremidades (cavalete e pestana).

#### A) Dedução dos Modos Normais de Vibração
Seja uma corda homogênea de comprimento $L$ mantida sob tração constante. Como as duas extremidades da corda estão rigidamente presas a suportes fixos, elas são incapazes de sofrer deslocamento transversal. Portanto, as condições de contorno impõem:
$$y(0, t) = 0 \quad 	ext{e} \quad y(L, t) = 0$$

Para que a extremidade em $x = L$ seja um nó em todos os instantes, o comprimento $L$ deve acomodar exatamente um número inteiro $n$ de "gomos" (regiões entre dois nós consecutivos, cada qual medindo $rac{\lambda}{2}$):
$$L = n rac{\lambda_n}{2}, \quad 	ext{com } n \in \{1, 2, 3, 4, \dots\}$$

Isolando o comprimento de onda do $n$-ésimo modo normal de vibração ($\lambda_n$):
$$\lambda_n = rac{2L}{n}$$

Pela equação fundamental da ondulatória, que relaciona a velocidade de propagação $v$, o comprimento de onda $\lambda_n$ e a frequência de oscilação $f_n$ ($v = \lambda_n \cdot f_n$), obtemos o espectro de frequências discretas permitidas:
$$f_n = rac{v}{\lambda_n} = n rac{v}{2L} = n f_1$$

Analisando a estrutura dos modos:
- **Modo Fundamental ou Primeiro Harmônico ($n = 1$):** A corda vibra com um único ventre central e dois nós nas pontas. O comprimento de onda é $\lambda_1 = 2L$ e a frequência fundamental emitida é:
$$f_1 = rac{v}{2L}$$
Esta é a menor frequência com que a corda pode vibrar de modo estacionário e define a altura nominal (o tom percebido) da nota musical.
- **Segundo Harmônico ($n = 2$):** A corda vibra com dois ventres e um nó intermediário no centro ($x = rac{L}{2}$). O comprimento de onda é $\lambda_2 = L$ e a frequência é $f_2 = 2 rac{v}{2L} = 2f_1$ (uma oitava acima da fundamental).
- **Harmônico Geral de Ordem $n$:** A frequência $f_n$ é exatamente $n$ vezes a frequência fundamental $f_1$. A corda fixa em ambas as extremidades produz **todos os múltiplos inteiros** da frequência fundamental (harmônicos pares e ímpares).

#### B) Velocidade de Propagação na Corda: Fórmula de Taylor
A velocidade $v$ com que uma perturbação transversal viaja ao longo da corda depende do equilíbrio entre a força restauradora elástica e a inércia do fio. No século XVIII, o matemático inglês Brook Taylor deduziu a relação fundamental para ondas transversais em cordas perfeitamente flexíveis:
$$v = \sqrt{rac{T}{\mu}}$$
onde:
- $T$ é a intensidade da força tensora (tração) aplicada na corda, medida em newtons ($	ext{N}$);
- $\mu$ é a densidade linear de massa da corda, expressa em quilogramas por metro ($	ext{kg/m}$), definida pela razão entre a massa total $m$ e o comprimento esticado $L$:
$$\mu = rac{m}{L}$$

Se a corda tiver seção transversal cilíndrica de raio $r$ (ou diâmetro $d = 2r$) e for feita de um material de densidade volumétrica $ho$, o volume da corda é $V = A \cdot L = (\pi r^2) L$. A massa da corda é $m = ho \cdot V = ho \pi r^2 L$. Logo, a densidade linear pode ser expressa em função da geometria e do material:
$$\mu = rac{ho \pi r^2 L}{L} = ho \pi r^2 = rac{ho \pi d^2}{4}$$

Substituindo a Fórmula de Taylor na equação das frequências de ressonância da corda, chega-se à síntese formulada pelo físico e monge Marin Mersenne em 1636, conhecida como a **Equação de Mersenne**:
$$f_n = rac{n}{2L} \sqrt{rac{T}{\mu}} = rac{n}{2L} \sqrt{rac{T}{ho \pi r^2}} = rac{n}{2 L r} \sqrt{rac{T}{\pi ho}}$$

#### C) As Leis Práticas de Afinação de Mersenne
A expressão de Mersenne governa a construção e a técnica de execução de todos os instrumentos de corda:
1. **Lei dos Comprimentos ($f \propto rac{1}{L}$):** Sob tração e densidade linear constantes, a frequência fundamental é inversamente proporcional ao comprimento vibrante. Quando o violinista ou violonista pressiona a corda contra o espelho ou traste do instrumento, ele diminui o comprimento livre $L$, aumentando a frequência e produzindo uma nota mais aguda.
2. **Lei das Tensões ($f \propto \sqrt{T}$):** Sob comprimento e densidade constantes, a frequência é diretamente proporcional à raiz quadrada da tração. Ao girar as tarraxas do violão para esticar a corda, o músico aumenta $T$, elevando a afinação da corda.
3. **Lei das Massas Lineares ($f \propto rac{1}{\sqrt{\mu}}$ ou $f \propto rac{1}{r}$):** Cordas com maior densidade linear vibram com frequências fundamentais menores. Por essa razão, as cordas graves de instrumentos musicais (como as cordas Mi e Lá de um contrabaixo ou violão) são notavelmente mais grossas e encordoadas com espirais de metal denso (fio entrançado), permitindo alcançar notas muito graves sem a necessidade de comprimentos inviáveis ou tensões perigosamente frouxas (HALLIDAY; RESNICK; WALKER, 2016, p. 95).

---

### 3. Tubos Sonoros: Mecânica dos Fluidos e a Dualidade Deslocamento-Pressão
Nos instrumentos de sopro (família das madeiras, dos metais e órgãos de tubos), o elemento vibrante primário não é um sólido tensionado, mas sim uma **coluna de ar confinada** no interior de uma cavidade tubular (SEARS et al., 2016, p. 101).

Diferentemente das cordas, nas quais as ondas estacionárias são transversais, no ar as ondas sonoras são rigorosamente **longitudinais**: as moléculas do fluido oscilam paralelamente ao eixo geométrico do tubo, gerando zonas alternadas de compressão (alta densidade e sobrepressão) e rarefação (baixa densidade e subpressão) (BRASIL, 2018, p. 556).

Para compreender as condições de contorno em tubos acústicos, é indispensável dominar a **Dualidade Deslocamento versus Pressão**:
1. **Extremidade Fechada (Fundo Rígido):**
   - Na parede terminal fechada, as moléculas de ar encontram um obstáculo material intransponível. A componente de velocidade perpendicular à parede é identicamente nula, impedindo qualquer deslocamento longitudinal: **o fundo fechado é obrigatoriamente um nó de deslocamento ($s = 0$)**.
   - Concomitantemente, as moléculas de ar colidem e acumulam-se de encontro à barreira imóvel durante a compressão e são repelidas durante a expansão. Essa restrição mecânica maximiza as flutuações de pressão acústica: **o fundo fechado é obrigatoriamente um ventre de pressão ($\Delta p$ máximo)**.
2. **Extremidade Aberta (Boca ou Extremidade Livre):**
   - Na boca aberta do tubo, o ar interno entra em contato direto e contínuo com a vasta atmosfera exterior, mantida na pressão estática $p_0$. Como a atmosfera acomoda facilmente pequenas perturbações sem variar sua pressão média, a pressão na abertura permanece constante e igual à atmosférica: $\Delta p = 0$. Portanto, **a extremidade aberta é obrigatoriamente um nó de pressão**.
   - Em contrapartida, com a pressão mantida fixa e sem anteparos limitantes, as moléculas de ar na borda desfrutam de máxima liberdade de movimento longitudinal para oscilar para dentro e para fora do tubo: **a extremidade aberta é obrigatoriamente um ventre de deslocamento ($s$ máximo)**.

Em resumo, existe uma defasagem espacial de exatamente um quarto de comprimento de onda ($rac{\lambda}{4}$ ou $90^\circ$) entre a onda estacionária de deslocamento longitudinal e a onda estacionária de pressão acústica (NUSSENZVEIG, 2014, p. 140). Na análise geométrica do Ensino Médio, convenciona-se desenhar e analisar a onda estacionária pela perspectiva do **deslocamento das partículas de ar**.

---

### 4. Tubos Sonoros Abertos: Dedução e Análise Espectral
Um tubo sonoro é classificado como **aberto** quando ambas as suas extremidades estão livres e em comunicação direta com o meio externo (exemplo: flauta transversal aberta, tubos abertos de órgãos).

#### A) Condições de Contorno de Deslocamento
Em ambas as extremidades ($x = 0$ e $x = L$), o ar está livre. Portanto, o padrão de onda estacionária deve apresentar **ventres de deslocamento nas duas pontas**.

#### B) Dedução Geométrica dos Modos Normais
Sabendo que a distância entre dois ventres consecutivos de deslocamento equivale a meio comprimento de onda ($rac{\lambda}{2}$):
- **Primeiro Harmônico ou Modo Fundamental ($n = 1$):** O padrão mais simples contém um ventre em cada extremidade e um único nó de deslocamento posicionado no centro do tubo ($x = rac{L}{2}$). A distância entre os dois ventres extremos corresponde a meio comprimento de onda:
$$L = 1 \cdot rac{\lambda_1}{2} \implies \lambda_1 = 2L$$
A frequência fundamental do tubo sonoro aberto é:
$$f_1 = rac{v_{	ext{som}}}{\lambda_1} = rac{v_{	ext{som}}}{2L}$$
onde $v_{	ext{som}}$ representa a velocidade de propagação do som no ar no interior do tubo (aproximadamente $340	ext{ m/s}$ a $20^\circ	ext{C}$).

- **Segundo Harmônico ($n = 2$):** O tubo acomoda dois ventres nas extremidades, um ventre no centro e dois nós intermediários de deslocamento (situados a $rac{L}{4}$ e $rac{3L}{4}$). O comprimento do tubo acomoda dois meios comprimentos de onda:
$$L = 2 \cdot rac{\lambda_2}{2} = \lambda_2 \implies f_2 = rac{v_{	ext{som}}}{\lambda_2} = rac{v_{	ext{som}}}{L} = 2 \left( rac{v_{	ext{som}}}{2L} ight) = 2f_1$$

- **Harmônico Geral de Ordem $n$:** Para um inteiro positivo qualquer $n$, o comprimento $L$ do tubo aberto abriga exatamente $n$ metades de comprimento de onda:
$$L = n rac{\lambda_n}{2} \implies \lambda_n = rac{2L}{n}, \quad 	ext{com } n \in \{1, 2, 3, 4, \dots\}$$
A frequência de vibração do $n$-ésimo modo em um tubo aberto é:
$$f_n = n rac{v_{	ext{som}}}{2L} = n f_1$$

Os tubos sonoros abertos geram uma **série harmônica completa**, contendo todos os múltiplos naturais da frequência fundamental ($f_1, 2f_1, 3f_1, 4f_1, \dots$). Observe que a expressão algébrica para as frequências permitidas em um tubo aberto é formalmente idêntica à das cordas vibrantes com extremidades presas, embora a natureza física das ondas e as condições de contorno (ventres em vez de nós nas pontas) sejam distintas (TIPLER; MOSCA, 2009, p. 492).

---

### 5. Tubos Sonoros Fechados: Dedução e o Monopólio dos Harmônicos Ímpares
Um tubo sonoro é denominado **fechado** quando possui uma extremidade aberta para o ambiente e a extremidade oposta rigidamente vedada por uma parede sólida (exemplo: clarinete, flauta de pan fechada na base, tubos fechados de órgãos).

#### A) Condições de Contorno de Deslocamento
- Extremidade fechada ($x = 0$): barreira rígida $\implies$ **nó de deslocamento obrigatório**.
- Extremidade aberta ($x = L$): ar em equilíbrio atmosférico $\implies$ **ventre de deslocamento obrigatório**.

#### B) Dedução Geométrica dos Modos Normais
A menor porção fundamental de uma onda estacionária que une um nó e um ventre adjacente tem comprimento igual a um quarto de comprimento de onda ($rac{\lambda}{4}$).
- **Modo Fundamental ($i = 1$):** A configuração fundamental possui um nó de deslocamento na base fechada e um ventre na abertura superior, sem nenhum nó ou ventre intermediário. O comprimento do tubo abriga exatamente um quarto de onda:
$$L = 1 \cdot rac{\lambda_1}{4} \implies \lambda_1 = 4L$$
A frequência fundamental do tubo sonoro fechado é dada por:
$$f_1 = rac{v_{	ext{som}}}{\lambda_1} = rac{v_{	ext{som}}}{4L}$$

- **Segundo Modo Permitido ($i = 3$):** Para preservar a condição de contorno (nó na base e ventre na boca), o próximo modo necessita acrescentar mais um nó e um ventre internos. Assim, o tubo acomoda três quartos de onda (um nó no fundo, um ventre interno, um nó intermediário e o ventre na boca):
$$L = 3 \cdot rac{\lambda_3}{4} \implies \lambda_3 = rac{4L}{3}$$
A frequência deste modo ressonante é:
$$f_3 = rac{v_{	ext{som}}}{\lambda_3} = rac{v_{	ext{som}}}{rac{4L}{3}} = 3 \left( rac{v_{	ext{som}}}{4L} ight) = 3f_1$$
Este segundo modo de oscilação do tubo fechado possui frequência três vezes superior à frequência fundamental, correspondendo ao **terceiro harmônico** da série.

- **Terceiro Modo Permitido ($i = 5$):** O modo subsequente abriga cinco quartos de comprimento de onda no interior do tubo:
$$L = 5 \cdot rac{\lambda_5}{4} \implies \lambda_5 = rac{4L}{5} \implies f_5 = 5 \left( rac{v_{	ext{som}}}{4L} ight) = 5f_1$$
Este modo corresponde ao **quinto harmônico**.

- **Expressão Geral para o Tubo Fechado:** O comprimento do tubo deve conter um número ímpar $i$ de quartos de onda:
$$L = i rac{\lambda_i}{4} \implies \lambda_i = rac{4L}{i}, \quad 	ext{onde } i \in \{1, 3, 5, 7, \dots\}$$
Podendo ser parametrizado pelo índice $k \in \{1, 2, 3, \dots\}$ tal que $i = 2k - 1$.
A equação das frequências ressonantes de um tubo fechado é:
$$f_i = i rac{v_{	ext{som}}}{4L} = i f_1, \quad 	ext{com } i \in \{1, 3, 5, 7, \dots\}$$

#### C) Consequências Físicas e Acústicas Singulares do Tubo Fechado
1. **Inexistência de Harmônicos Pares:** Em um tubo sonoro fechado, é geometricamente impossível estabelecer nós nas duas pontas ou ventres nas duas pontas simultaneamente. Por essa razão, **não existem o segundo harmônico ($2f_1$), o quarto harmônico ($4f_1$) ou qualquer harmônico par**. A série harmônica do tubo fechado é constituída exclusivamente por harmônicos de ordem ímpar.
2. **Comparação entre Tubo Aberto e Tubo Fechado de Mesmo Comprimento ($L$):**
   - Tubo aberto: $f_{1,	ext{aberto}} = rac{v_{	ext{som}}}{2L}$.
   - Tubo fechado: $f_{1,	ext{fechado}} = rac{v_{	ext{som}}}{4L} = rac{1}{2} f_{1,	ext{aberto}}$.
   Um tubo sonoro fechado produz uma nota fundamental que está exatamente **uma oitava abaixo** (metade da frequência) da nota emitida por um tubo aberto de mesmo comprimento físico. Essa característica permite a instrumentos fechados atingir notas graves profundas com tubos de comprimento muito menor (SEARS et al., 2016, p. 104).

---

### 6. Timbre, Síntese Espectral e o Teorema de Fourier
Uma das questões mais fascinantes da acústica é: se um piano, um violino, uma flauta transversal e um clarinete executam rigorosamente a mesma nota musical — por exemplo, a nota Lá 4 ($440	ext{ Hz}$) com a mesma intensidade sonora —, por que o ouvido humano é capaz de identificar com clareza qual instrumento está tocando?

A resposta reside no **timbre**, a qualidade fisiológica do som determinada pela forma da onda e pela sua composição espectral (HEWITT, 2015, p. 410).

Quando uma corda é dedilhada ou uma coluna de ar é soprada, o sistema não vibra exclusivamente em seu modo fundamental. O impacto inicial ou a turbulência excita simultaneamente uma multiplicidade de modos normais de vibração. A onda que se propaga no ar ambiente é a soma algébrica instantânea da fundamental e de uma série de harmônicos superiores (NUSSENZVEIG, 2014, p. 145).

O matemático e físico francês Jean-Baptiste Joseph Fourier estabeleceu, no início do século XIX, o célebre **Teorema de Fourier**: qualquer função de onda periódica complexa $F(t)$ de frequência fundamental $f_1 = rac{1}{T}$ pode ser decomposta de forma unívoca em uma soma infinita de ondas senoidais puras compostas pela fundamental e por seus harmônicos inteiros, cada qual dotado de amplitude própria e fase específica:
$$F(t) = A_1 \operatorname{sen}(2\pi f_1 t + \phi_1) + A_2 \operatorname{sen}(2\pi (2f_1) t + \phi_2) + A_3 \operatorname{sen}(2\pi (3f_1) t + \phi_3) + \dots$$

Na acústica musical:
- A **frequência fundamental ($f_1$)** determina a **altura** da nota (o tom percebido pelo cérebro: Lá, Dó, Sol, etc.).
- A amplitude da onda resultante determina a **intensidade** (o volume sonoro).
- A distribuição relativa de energias e amplitudes dos harmônicos superiores ($\{A_1, A_2, A_3, \dots\}$) define o **espectro harmônico** e molda o **timbre** do instrumento.

Um tubo sonoro aberto (como a flauta) possui um espectro rico contendo harmônicos pares e ímpares, gerando um timbre límpido e brilhante. Já um tubo cilíndrico fechado (como o clarinete) é desprovido de harmônicos pares; seu espectro salta de $f_1$ diretamente para $3f_1$, depois para $5f_1$, conferindo-lhe uma coloração tonal aveludada, encorpada e tipicamente "oca", com características únicas entre os sopros (HALLIDAY; RESNICK; WALKER, 2016, p. 98).

---

## Exemplos (Na Prática)

### Exemplo 1: Corda de Violão, Fórmula de Taylor e Efeito do Traste
Uma corda de violão de aço possui comprimento total esticado entre a pestana e o cavalete de $L = 0,64	ext{ m}$ e massa total $m = 3,2	ext{ g} = 3,2 	imes 10^{-3}	ext{ kg}$. A corda é afinada por uma tarraxa sob uma força de tração constante $T = 125	ext{ N}$.

**Etapa 1: Cálculo da densidade linear de massa ($\mu$)**
A densidade linear da corda é dada pela razão entre sua massa e seu comprimento:
$$\mu = rac{m}{L} = rac{3,2 	imes 10^{-3}	ext{ kg}}{0,64	ext{ m}} = 5,0 	imes 10^{-3}	ext{ kg/m}$$

**Etapa 2: Determinação da velocidade de propagação ($v$) pela Fórmula de Taylor**
Aplicando a Fórmula de Taylor para a velocidade das ondas transversais na corda:
$$v = \sqrt{rac{T}{\mu}} = \sqrt{rac{125	ext{ N}}{5,0 	imes 10^{-3}	ext{ kg/m}}} = \sqrt{25000	ext{ m}^2/	ext{s}^2} pprox 158,11	ext{ m/s}$$

**Etapa 3: Cálculo da frequência fundamental ($f_1$) e do comprimento de onda ($\lambda_1$)**
No modo fundamental, a corda vibra com um único ventre entre as pontas fixas:
$$\lambda_1 = 2L = 2 \cdot (0,64	ext{ m}) = 1,28	ext{ m}$$
A frequência fundamental de oscilação da corda é:
$$f_1 = rac{v}{\lambda_1} = rac{158,11	ext{ m/s}}{1,28	ext{ m}} pprox 123,52	ext{ Hz}$$
(Esta nota corresponde aproximadamente ao Si 2 da escala temperada).

**Etapa 4: Frequência do terceiro harmônico ($f_3$)**
Como a corda com extremidades fixas admite todos os harmônicos inteiros:
$$f_3 = 3 \cdot f_1 = 3 \cdot 123,52	ext{ Hz} = 370,56	ext{ Hz}$$
O comprimento de onda correspondente a esse harmônico na corda é:
$$\lambda_3 = rac{2L}{3} = rac{2 \cdot 0,64	ext{ m}}{3} pprox 0,427	ext{ m}$$

**Etapa 5: Efeito de prender a corda no quinto traste**
Suponha que o músico pressione a corda no braço do violão, encurtando o comprimento livre de vibração para $L' = 0,48	ext{ m}$, mantendo inalterada a tração $T = 125	ext{ N}$. Como o material e a tração da corda não mudaram, a velocidade $v$ permanece rigorosamente igual a $158,11	ext{ m/s}$.
A nova frequência fundamental emitida ($f'_1$) passa a ser:
$$f'_1 = rac{v}{2L'} = rac{158,11	ext{ m/s}}{2 \cdot 0,48	ext{ m}} = rac{158,11	ext{ m/s}}{0,96	ext{ m}} pprox 164,70	ext{ Hz}$$
A frequência elevou-se de $123,52	ext{ Hz}$ para $164,70	ext{ Hz}$, tornando o som sensivelmente mais agudo. A razão de frequências é $rac{f'_1}{f_1} = rac{L}{L'} = rac{0,64}{0,48} = rac{4}{3} pprox 1,333$, o que corresponde no universo da teoria musical a um intervalo exato de quarta justa!

---

### Exemplo 2: Comparação Acústica entre Tubo Aberto e Tubo Fechado de Mesmo Comprimento
Dois tubos sonoros cilíndricos de um órgão, um aberto em ambas as pontas ($T_A$) e outro fechado em uma das pontas ($T_F$), possuem rigorosamente o mesmo comprimento geométrico $L = 0,85	ext{ m}$. Considere que a velocidade de propagação do som no ar no interior do recinto é $v_{	ext{som}} = 340	ext{ m/s}$.

**Etapa 1: Análise do Tubo Aberto ($T_A$)**
- Condição de contorno: Ventres de deslocamento nas duas extremidades.
- Comprimento de onda fundamental: $\lambda_{1,A} = 2L = 2 \cdot (0,85	ext{ m}) = 1,70	ext{ m}$.
- Frequência fundamental ($f_{1,A}$):
$$f_{1,A} = rac{v_{	ext{som}}}{2L} = rac{340	ext{ m/s}}{1,70	ext{ m}} = 200	ext{ Hz}$$
- Três primeiros modos possíveis de vibração em $T_A$:
  1. Primeiro harmônico ($n=1$): $f_{1,A} = 200	ext{ Hz}$.
  2. Segundo harmônico ($n=2$): $f_{2,A} = 2 \cdot f_{1,A} = 400	ext{ Hz}$.
  3. Terceiro harmônico ($n=3$): $f_{3,A} = 3 \cdot f_{1,A} = 600	ext{ Hz}$.

**Etapa 2: Análise do Tubo Fechado ($T_F$)**
- Condição de contorno: Nó de deslocamento na base e ventre na abertura.
- Comprimento de onda fundamental: $\lambda_{1,F} = 4L = 4 \cdot (0,85	ext{ m}) = 3,40	ext{ m}$.
- Frequência fundamental ($f_{1,F}$):
$$f_{1,F} = rac{v_{	ext{som}}}{4L} = rac{340	ext{ m/s}}{3,40	ext{ m}} = 100	ext{ Hz}$$
- Três primeiros modos possíveis de vibração em $T_F$:
  1. Primeiro harmônico ($i=1$): $f_{1,F} = 100	ext{ Hz}$.
  2. Terceiro harmônico ($i=3$): $f_{3,F} = 3 \cdot f_{1,F} = 300	ext{ Hz}$.
  3. Quinto harmônico ($i=5$): $f_{5,F} = 5 \cdot f_{1,F} = 500	ext{ Hz}$.

**Etapa 3: Comparação Musical e Espectral**
1. Comparando as notas fundamentais: $rac{f_{1,A}}{f_{1,F}} = rac{200	ext{ Hz}}{100	ext{ Hz}} = 2$. A fundamental do tubo aberto está exatamente uma oitava acima da do tubo fechado. Alternativamente, para emitir uma nota grave de $100	ext{ Hz}$, um tubo aberto precisaria ter o dobro do comprimento ($L = 1,70	ext{ m}$), enquanto o tubo fechado necessita de apenas $0,85	ext{ m}$.
2. Comparando os harmônicos: o tubo aberto gera a série contínua $200	ext{ Hz}, 400	ext{ Hz}, 600	ext{ Hz}, 800	ext{ Hz}, \dots$; o tubo fechado gera apenas os ímpares $100	ext{ Hz}, 300	ext{ Hz}, 500	ext{ Hz}, 700	ext{ Hz}, \dots$.

---

### Exemplo 3: O Experimento da Coluna de Água Ressonante
Em um laboratório de Física, um estudante posiciona um diapasão com frequência constante de $f = 680	ext{ Hz}$ sobre a abertura superior de um tubo cilíndrico longo, inicialmente cheio de água até a borda. Pela base inferior, uma torneira permite escoar a água lentamente, aumentando a altura $L$ da coluna de ar no interior do tubo. A velocidade de propagação do som no ar ambiente é $v = 340	ext{ m/s}$.

**Etapa 1: Determinação do comprimento de onda da onda sonora no ar**
Como o diapasão vibra com frequência de $680	ext{ Hz}$, o comprimento de onda da onda sonora no ar é determinado imediatamente pela equação fundamental da ondulatória:
$$\lambda = rac{v}{f} = rac{340	ext{ m/s}}{680	ext{ Hz}} = 0,50	ext{ m} = 50	ext{ cm}$$

**Etapa 2: Identificação do modelo físico de ressonância**
A superfície livre da água atua acusticamente como uma barreira rígida para a onda sonora, impondo um **nó de deslocamento** (ventre de pressão). A abertura superior do tubo comunica-se com a atmosfera, impondo um **ventre de deslocamento**. O sistema comporta-se, portanto, como um **tubo sonoro fechado** de comprimento variável $L$.

**Etapa 3: Cálculo das posições de ressonância sucessivas**
O fenômeno de ressonância ocorre quando a coluna de ar abriga um modo estacionário com as condições de contorno satisfeitas:
1. **Primeira ressonância ($i = 1$):**
$$L_1 = 1 \cdot rac{\lambda}{4} = rac{50	ext{ cm}}{4} = 12,5	ext{ cm}$$
Quando o nível da água desce $12,5	ext{ cm}$ da borda, ouve-se um nítido aumento de intensidade sonora.
2. **Segunda ressonância ($i = 3$):**
$$L_2 = 3 \cdot rac{\lambda}{4} = 3 \cdot 12,5	ext{ cm} = 37,5	ext{ cm}$$
3. **Terceira ressonância ($i = 5$):**
$$L_4 	ext{ ou } L_3 = 5 \cdot rac{\lambda}{4} = 5 \cdot 12,5	ext{ cm} = 62,5	ext{ cm}$$

**Etapa 4: Distância entre ressonâncias consecutivas**
Observe a diferença entre dois comprimentos de ressonância sucessivos:
$$\Delta L = L_2 - L_1 = 37,5	ext{ cm} - 12,5	ext{ cm} = 25,0	ext{ cm}$$
$$\Delta L = L_3 - L_2 = 62,5	ext{ cm} - 37,5	ext{ cm} = 25,0	ext{ cm}$$
A distância entre duas posições sucessivas de ressonância é rigorosamente igual a meio comprimento de onda:
$$\Delta L = rac{\lambda}{2} = rac{50	ext{ cm}}{2} = 25	ext{ cm}$$
Esse resultado é fundamental na prática experimental, pois a determinação da velocidade do som a partir de $\Delta L$ independe do chamado efeito de ponta (pequeno desvio em que o ventre se forma ligeiramente fora da borda do tubo), pois o erro sistemático da extremidade aberta é cancelado na subtração $\Delta L = L_2 - L_1$.

---

### Exemplo 4: Influência Térmica na Afinação de um Instrumento de Sopro
Uma flauta transversal comporta-se como um tubo sonoro aberto com comprimento acústico efetivo $L = 0,60	ext{ m}$. Em um dia frio de inverno, no início de um ensaio orquestral, a temperatura na sala de música é de $	heta_1 = 15^\circ	ext{C}$, na qual a velocidade do som no ar é $v_1 pprox 340,0	ext{ m/s}$. Durante a apresentação noturna, com o calor das luzes e a respiração contínua do instrumentista aquecendo a coluna de ar, a temperatura no interior do tubo atinge $	heta_2 = 30^\circ	ext{C}$, elevando a velocidade do som para $v_2 pprox 349,0	ext{ m/s}$. Despreze a dilatação térmica do metal do instrumento.

**Etapa 1: Frequência fundamental a $15^\circ	ext{C}$**
Para o tubo aberto de comprimento $L = 0,60	ext{ m}$:
$$f_{1}(	heta_1) = rac{v_1}{2L} = rac{340,0	ext{ m/s}}{2 \cdot 0,60	ext{ m}} = rac{340,0	ext{ m/s}}{1,20	ext{ m}} pprox 283,33	ext{ Hz}$$

**Etapa 2: Frequência fundamental a $30^\circ	ext{C}$**
Com o aumento da temperatura do ar e consequente elevação de sua velocidade de propagação:
$$f_{1}(	heta_2) = rac{v_2}{2L} = rac{349,0	ext{ m/s}}{2 \cdot 0,60	ext{ m}} = rac{349,0	ext{ m/s}}{1,20	ext{ m}} pprox 290,83	ext{ Hz}$$

**Etapa 3: Análise do desvio musical**
A variação absoluta de frequência foi:
$$\Delta f = 290,83	ext{ Hz} - 283,33	ext{ Hz} = 7,50	ext{ Hz}$$
A variação percentual é:
$$rac{\Delta f}{f_1} = rac{7,50}{283,33} pprox +2,65\%$$
Um aumento de mais de $2,6\%$ na frequência é perfeitamente audível e corresponde a quase meio semitom de elevação (desafinação para o agudo). Isso elucida por que músicos de sopro necessitam "aquecer" o instrumento antes da afinação e dispõem de ajustes telescópicos (corrediças de afinação ou junções de bocal) para aumentar ligeiramente o comprimento $L$, compensando o aumento de velocidade do som gerado pela elevação térmica.

---

### Exemplo 5: Projeto de Cordas de Instrumento Musical: Núcleo Maciço versus Encordoamento Espiralado
Um fabricante de cordas para instrumentos graves projeta duas cordas para um violoncelo, ambas com o mesmo comprimento vibrante $L = 0,70	ext{ m}$ e operando sob a mesma força de tração $T = 180	ext{ N}$.
- A **Corda 1** é fabricada inteiramente em fio de aço maciço homogêneo de densidade volumétrica $ho = 7800	ext{ kg/m}^3$ e raio $r_1 = 0,35	ext{ mm} = 3,5 	imes 10^{-4}	ext{ m}$.
- A **Corda 2** é projetada para emitir uma nota exatamente duas oitavas abaixo da Corda 1 ($f_{1,	ext{corda } 2} = rac{1}{4} f_{1,	ext{corda } 1}$).

**Etapa 1: Determinação das características da Corda 1**
Área da seção circular da Corda 1:
$$A_1 = \pi r_1^2 = \pi \cdot (3,5 	imes 10^{-4}	ext{ m})^2 pprox 3,848 	imes 10^{-7}	ext{ m}^2$$
Densidade linear de massa da Corda 1:
$$\mu_1 = ho A_1 = (7800	ext{ kg/m}^3) \cdot (3,848 	imes 10^{-7}	ext{ m}^2) pprox 3,00 	imes 10^{-3}	ext{ kg/m}$$
Velocidade da onda transversal na Corda 1 pela Fórmula de Taylor:
$$v_1 = \sqrt{rac{T}{\mu_1}} = \sqrt{rac{180	ext{ N}}{3,00 	imes 10^{-3}	ext{ kg/m}}} = \sqrt{60000} pprox 244,95	ext{ m/s}$$
Frequência fundamental da Corda 1:
$$f_{1,	ext{corda } 1} = rac{v_1}{2L} = rac{244,95	ext{ m/s}}{2 \cdot 0,70	ext{ m}} = rac{244,95	ext{ m/s}}{1,40	ext{ m}} pprox 174,96	ext{ Hz}$$

**Etapa 2: Determinação da densidade linear necessária para a Corda 2**
Como a frequência da Corda 2 deve ser quatro vezes menor mantendo o mesmo comprimento $L$ e a mesma tração $T$:
$$f_{1,	ext{corda } 2} = rac{f_{1,	ext{corda } 1}}{4} = rac{1}{2L}\sqrt{rac{T}{\mu_2}}$$
Dividindo as expressões:
$$rac{f_{1,	ext{corda } 1}}{f_{1,	ext{corda } 2}} = 4 = \sqrt{rac{\mu_2}{\mu_1}} \implies 4^2 = rac{\mu_2}{\mu_1} \implies \mu_2 = 16 \mu_1$$
A densidade linear da Corda 2 precisa ser $16$ vezes maior do que a da Corda 1:
$$\mu_2 = 16 \cdot (3,00 	imes 10^{-3}	ext{ kg/m}) = 4,80 	imes 10^{-2}	ext{ kg/m}$$

**Etapa 3: Análise organológica — Por que não apenas engrossar o fio de aço?**
Se o fabricante tentasse obter $\mu_2$ simplesmente aumentando o raio de um fio de aço maciço, o novo raio deveria ser $r_2 = 4 r_1 = 4 \cdot 0,35	ext{ mm} = 1,40	ext{ mm}$ (diâmetro de quase $3	ext{ mm}$ de puro aço maciço!). Uma barra de aço dessa espessura perde quase toda a sua flexibilidade mecânica, comportando-se como uma viga rígida em vez de uma corda elástica flexível, o que causaria amortecimento abrupto e desarmonicidade acústica intolerável.
A solução de engenharia adotada na lutheria consiste em manter um núcleo central de aço fino e flexível e envolvê-lo helicoidalmente com filamentos densos de cobre, prata ou tungstênio. Esse encordoamento espiralado adiciona massa sem comprometer a flexibilidade da corda, viabilizando cordas graves com excelente ressonância e afinação precisa.

---

## Erros Comuns

| Padrão de Erro | Explicação | Raciocínio Corretivo |
|---|---|---|
| Supor que tubos sonoros fechados admitem harmônicos pares ($f_2 = 2f_1, f_4 = 4f_1$). | Confundir a numeração sequencial dos modos possíveis com a série harmônica integral. Como o segundo modo ressonante ocorre em $3 rac{\lambda}{4}$, sua frequência é $3f_1$. | Tubos fechados possuem condições assimétricas (nó no fundo e ventre na boca), o que impede matematicamente comprimentos de onda múltiplos de $rac{\lambda}{2}$. Portanto, produzem unicamente harmônicos de ordem ímpar ($f_1, 3f_1, 5f_1, \dots$). |
| Confundir nós de deslocamento com nós de pressão em colunas de ar. | Tratar a onda sonora como se deslocamento das partículas e variação de pressão variassem em fase e no mesmo ponto espacial. | Existe uma defasagem espacial de $rac{\lambda}{4}$ ($90^\circ$) entre deslocamento e pressão. Na extremidade aberta, o deslocamento é livre (ventre de deslocamento), mas a pressão iguala a atmosférica (nó de pressão). Na extremidade fechada, o deslocamento é impedido (nó de deslocamento), ocorrendo máxima compressão (ventre de pressão). |
| Achar que ondas estacionárias transportam energia líquida de um extremo ao outro. | Assumir que o padrão vibratório se comporta da mesma forma que um pulso progressivo viajante. | Em uma onda estacionária, os nós são pontos permanentemente imóveis ($v = 0$), agindo como barreiras rígidas para o fluxo energético. Não há transporte líquido de energia através dos nós; a energia fica confinada oscilando entre energia cinética e potencial em cada segmento. |
| Supor que alterar a tensão ou o comprimento da corda modifica a frequência sem alterar a velocidade da onda na corda. | Confundir o comportamento de ondas em cordas com a propagação do som no ar ambiente. | A velocidade de propagação na corda depende diretamente da tração ($v = \sqrt{T/\mu}$). Alterar a tensão altera a velocidade na corda; já alterar o comprimento altera o comprimento de onda estacionário ($\lambda = 2L/n$). Ambos afetam a frequência resultante ($f = v/\lambda$). |
| Confundir a velocidade da onda na corda com a velocidade do som no ar circundante. | Achar que a onda na corda viaja a $340	ext{ m/s}$ ou que o som emitido viaja com a velocidade calculada pela fórmula de Taylor. | A onda mecânica transversal viaja na corda com velocidade $v_{	ext{corda}} = \sqrt{T/\mu}$ (que pode ser $150	ext{ m/s}$ ou $400	ext{ m/s}$). Ao vibrar, a corda empurra o ar externo com a mesma frequência $f$, mas a perturbação gerada viaja no ar como onda longitudinal tridimensional com velocidade acústica $v_{	ext{som}} pprox 340	ext{ m/s}$. Logo, $\lambda_{	ext{corda}} 
eq \lambda_{	ext{ar}}$. |
| Acreditar que instrumentos tocando a mesma nota fundamental e mesmo volume soam iguais. | Desconsiderar a existência de múltiplos harmônicos excitados concomitantemente com diferentes amplitudes relativas. | De acordo com o Teorema de Fourier, instrumentos reais geram espectros harmônicos complexos. A fundamental define a altura da nota, mas a intensidade relativa dos harmônicos superiores determina o formato da onda resultante e confere o timbre específico de cada instrumento. |

---

## Conexões Interdisciplinares

### 1. Música, Organologia e Teoria Musical
A divisão harmônica de cordas e tubos fundamenta a história e a teoria musical ocidental desde a Antiguidade (HEWITT, 2015, p. 415). Quando o filósofo e matemático grego Pitágoras experimentou com o monocórdio (uma corda com cavalete móvel), constatou que divisões em frações inteiras simples produziam consonâncias sonoras perfeitas:
- Reduzir o comprimento da corda à metade ($rac{1}{2}$) dobra a frequência ($2:1$), definindo o intervalo de **oitava**.
- Reduzir a corda a dois terços ($rac{2}{3}$) multiplica a frequência por $rac{3}{2}$, gerando a **quinta justa** (ex: Dó para Sol).
- A razão $rac{3}{4}$ produz a **quarta justa** (ex: Dó para Fá).

Na construção de órgãos de tubos e flautas, a organologia utiliza rigorosamente as fórmulas acústicas para dimensionar cada tubo sonoro, compensando o diâmetro da boca pelo "efeito de extremidade" acústico (no qual o ventre de deslocamento forma-se ligeiramente fora da borda geométrica do tubo, a uma distância aproximada de $0,61$ vezes o raio interno).

### 2. Biologia e Anatomia Humana: O Trato Vocal como Tubo Ressonante
O aparelho fonador humano é um sistema biomecânico que combina osciladores elásticos tensionados e colunas de ar ressonantes (SEARS et al., 2016, p. 106):
- **Fonte sonora (Cordas Vocais / Pregas Vocais):** Localizadas na laringe, as pregas vocais atuam como osciladores controlados por ação muscular. A tensão e a aproximação das pregas regulam a frequência fundamental da voz humana (homens: cerca de $85	ext{ Hz}$ a $180	ext{ Hz}$; mulheres: cerca de $165	ext{ Hz}$ a $255	ext{ Hz}$).
- **Filtro acústico (Trato Vocal):** A faringe, a cavidade oral e a cavidade nasal funcionam como um tubo sonoro aberto-fechado de aproximadamente $17	ext{ cm}$ de comprimento, fechado na glote e aberto nos lábios.
- **Formantes vocálicos:** Ao movimentar a língua, os lábios e a mandíbula, o ser humano altera a geometria interna desse tubo, deslocando os picos de ressonância acústica do trato vocal (denominados formantes $F_1, F_2, F_3$). As diferentes vogais (/a/, /e/, /i/, /o/, /u/) nada mais são do que modificações dos modos normais de ressonância do tubo vocal humano, demonstrando a aplicação biológica direta da acústica de tubos no processamento da fala.

### 3. Medicina e Diagnóstico Clínico
Na prática médica, os princípios da acústica de tubos e ressonância são aplicados rotineiramente:
- **Estetoscópio Acústico:** A campânula e o diafragma do estetoscópio captam vibrações cardíacas e pulmonares de baixa e alta frequência. O tubo de borracha flexível funciona como uma linha de transmissão acústica guiada, preservando a pressão das ondas sonoras e evitando a atenuação por dispersão geométrica até os olivares auriculares.
- **Percussão Torácica e Abdominal:** Ao percutir o tórax ou o abdômen do paciente com os dedos, o médico escuta a ressonância gerada. Tecidos saudáveis cheios de ar (como pulmões normais) produzem um som ressonante claro (timpânico/atrito sonoro de cavidade). Se o espaço alveolar estiver preenchido por fluido inflamatório (pneumonia) ou sangue, a condição de contorno acústica se altera dramaticamente, produzindo um som maciço e abafado, permitindo o diagnóstico precoce à beira do leito.

### 4. Engenharia e Arquitetura Acústica: Modos de Sala (*Room Modes*)
Em salas de aula, estúdios de gravação e teatros, o confinamento das ondas sonoras entre paredes paralelas rígidas cria ondas estacionárias tridimensionais, conhecidas na engenharia acústica como **modos próprios de sala** ou *room modes* (TIPLER; MOSCA, 2009, p. 500).
Em frequências baixas (graves), quando as dimensões da sala coincidem com múltiplos inteiros de $rac{\lambda}{2}$, surgem ventres de pressão junto às paredes e nós no interior do ambiente. Um ouvinte que caminhe pela sala perceberá graves estrondosos e desproporcionais nos cantos e cancelamento quase total do som em determinadas posições centrais. Para mitigar esse efeito, engenheiros projetam difusores acústicos, paredes não paralelas e armadilhas de graves (*bass traps*), garantindo fidelidade sonora e inteligibilidade da fala.

---

## Resumo para Revisão

- **Ondas Estacionárias:** Formadas pela interferência de duas ondas senoidais idênticas que viajam em sentidos opostos. Caracterizam-se por nós (amplitude nula, distância de $rac{\lambda}{2}$ entre nós consecutivos) e ventres (amplitude máxima, distância de $rac{\lambda}{4}$ entre um nó e um ventre vizinho). Não há propagação líquida de energia ao longo do meio.
- **Cordas Vibrantes (Extremidades Fixas):**
  - Condições de contorno: Nós de deslocamento em ambas as extremidades fixas.
  - Comprimento e comprimento de onda: $L = n rac{\lambda_n}{2} \implies \lambda_n = rac{2L}{n}$, com $n \in \{1, 2, 3, \dots\}$.
  - Frequências de ressonância: $f_n = n rac{v}{2L} = n f_1$ (série harmônica completa com todos os múltiplos inteiros).
  - Velocidade transversal (Fórmula de Taylor): $v = \sqrt{rac{T}{\mu}}$, onde $\mu = rac{m}{L} = ho \pi r^2$.
  - Síntese de Mersenne: $f_n = rac{n}{2L} \sqrt{rac{T}{\mu}}$.
- **Dualidade Deslocamento-Pressão em Tubos:**
  - Extremidade aberta: Ventre de deslocamento $\iff$ Nó de pressão ($\Delta p = 0$).
  - Extremidade fechada: Nó de deslocamento ($s = 0$) $\iff$ Ventre de pressão ($\Delta p$ máximo).
- **Tubos Sonoros Abertos (Duas Extremidades Abertas):**
  - Condições de contorno: Ventres de deslocamento nas duas pontas.
  - Comprimento e comprimento de onda: $L = n rac{\lambda_n}{2} \implies \lambda_n = rac{2L}{n}$, com $n \in \{1, 2, 3, \dots\}$.
  - Frequências de ressonância: $f_n = n rac{v_{	ext{som}}}{2L} = n f_1$ (todos os harmônicos pares e ímpares).
- **Tubos Sonoros Fechados (Uma Aberta e Uma Fechada):**
  - Condições de contorno: Nó de deslocamento no fundo fechado e ventre de deslocamento na abertura.
  - Comprimento e comprimento de onda: $L = i rac{\lambda_i}{4} \implies \lambda_i = rac{4L}{i}$, com $i \in \{1, 3, 5, 7, \dots\}$.
  - Frequências de ressonância: $f_i = i rac{v_{	ext{som}}}{4L} = i f_1$ (**apenas harmônicos ímpares**).
  - Relação de oitava: Para o mesmo comprimento $L$, $f_{1,	ext{fechado}} = rac{1}{2} f_{1,	ext{aberto}}$.
- **Timbre e Teorema de Fourier:** Qualquer onda sonora periódica pode ser decomposta na soma de sua frequência fundamental e de harmônicos superiores. A frequência fundamental determina a altura da nota musical, enquanto a presença e a intensidade relativa de cada harmônico determinam o formato da onda e caracterizam o timbre do instrumento.
- [Capítulo 20 - Fenômenos Sonoros: Efeito Doppler e Nível Sonoro](../cap-20-doppler-nivel/ebooks/fis2-c20-obj1-efeito-doppler.md)

---

## Referências

- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC): Educação é a Base. Brasília, DF: MEC/SEB, 2018. Disponível em: http://basenacionalcomum.mec.gov.br/. Acesso em: 07 out. 2026.
- HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. Fundamentos de Física: Volume 2 - Gravitação, Ondas e Termodinâmica. 10. ed. Rio de Janeiro: LTC, 2016.
- HEWITT, Paul G. Física Conceitual. 12. ed. Porto Alegre: Bookman, 2015.
- NUSSENZVEIG, Herch Moysés. Curso de Física Básica: Volume 2 - Fluidos, Oscilações e Ondas, Calor. 5. ed. São Paulo: Blucher, 2014.
- SEARS, Francis Weston; ZEMANSKY, Mark Waldo; YOUNG, Hugh D.; FREEDMAN, Roger A. Física II: Termodinâmica e Ondas. 14. ed. São Paulo: Pearson Education do Brasil, 2016.
- TIPLER, Paul Allen; MOSCA, Gene. Física para Cientistas e Engenheiros: Volume 1 - Mecânica, Oscilações e Ondas, Termodinâmica. 6. ed. Rio de Janeiro: LTC, 2009.

---

> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`fis2-c19-obj2-fenomenos-sonoros-tubos-exercicios.md`) utilizando a skill **Exercise Creator**.

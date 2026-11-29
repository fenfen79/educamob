---
série: "3ª Série - Ensino Médio"
disciplina: "Física"
unidade_temática: "Eletromagnetismo"
objeto_de_conhecimento: "Força Magnética sobre Condutores Retilíneos: Lei de Laplace e Motores Elétricos"
habilidades: "EM13CNT103, EM13CNT106, EM13CNT301, EM13CNT308"
pré-requisitos: "Força Magnética sobre Cargas Puntiformes em Movimento (Força de Lorentz), Corrente Elétrica e Velocidade de Deriva, Campo Magnético Gerado por Correntes Retilíneas (Lei de Biot-Savart e Ampère), Torque e Equilíbrio de Rotação da Mecânica Clássica"
nível_dificuldade: "Avançado"
tempo_estimado_de_leitura: "40 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Força Magnética em Condutores", "Lei de Laplace", "Condutor Retilíneo", "Força de Lorentz Microscópica", "Interação entre Correntes Paralelas", "Definição do Ampère", "Torque Magnético em Espiras", "Motor de Corrente Contínua", "Galvanômetro de Bobina Móvel", "Comutador e Escovas"]
fonte_bibliografica: "BNCC (MEC, 2018); Ramalho, Ferraro e Toledo (2014); Halliday, Resnick e Walker (2016); Sears, Zemansky, Young e Freedman (2016); Tipler e Mosca (2019); Nussenzveig (2015); Alvarenga e Máximo (2018)"
---

# Força Magnética sobre Condutores Retilíneos: Lei de Laplace e Motores Elétricos

## Conceitos

### 1. Da Força de Lorentz Microscópica à Força Macroscópica sobre um Fio Condutor: Dedução Algébrica da Lei de Laplace

No estudo da interação entre campos magnéticos e partículas eletricamente carregadas, estabelece-se fundamentalmente que uma carga puntiforme $q$, movendo-se com velocidade vetorial $\vec{v}$ em uma região onde atua um campo de indução magnética uniforme $\vec{B}$, experimenta a ação da **força magnética de Lorentz** (Halliday et al., 2016, p. 212). O módulo dessa força microscópica é dado pela relação:
$$F_m = |q| \cdot v \cdot B \cdot \sin(\theta)$$
onde $\theta$ representa o menor ângulo geométrico estabelecido entre o vetor velocidade $\vec{v}$ da partícula e o vetor campo magnético $\vec{B}$.

Quando se examina um condutor metálico macroscópico percorrido por uma corrente elétrica estacionária, não se observa uma carga elétrica isolada, mas sim um fluxo coletivo e ordenado de bilhões de elétrons livres que se deslocam através da rede cristalina dos átomos metálicos fixos (Ramalho et al., 2014, p. 218). Surge, portanto, a questão central: de que maneira as forças magnéticas microscópicas que atuam individualmente sobre cada portador de carga em movimento somam-se para constituir uma força mecânica mensurável atuante sobre o corpo físico do condutor?

Considere um segmento retilíneo de fio condutor metálico de comprimento $L$ e área de seção transversal constante $A$, imerso em uma região de campo magnético uniforme $\vec{B}$. Seja $n$ a densidade volumétrica de portadores livres de carga do metal (isto é, o número de elétrons livres por unidade de volume do material, expresso em elétrons por metro cúbico) e $q$ a carga elétrica fundamental de cada portador (em módulo, $|q| = e \approx 1,60 \times 10^{-19} \ \text{C}$).

O volume total $V$ do segmento de condutor retilíneo cilíndrico considerado é dado pelo produto da área da sua seção transversal pelo seu comprimento:
$$V = A \cdot L$$

Consequentemente, o número total $N$ de portadores livres de carga contidos simultaneamente dentro desse trecho condutor em condução é:
$$N = n \cdot V = n \cdot A \cdot L$$

Quando uma diferença de potencial elétrico é aplicada às extremidades do condutor, estabelece-se um campo elétrico interno que impõe aos elétrons livres uma velocidade média de arraste ou deriva, convencionalmente designada por $v_d$ (*drift velocity*). Em metais condutores típicos como o cobre ou o alumínio sob correntes usuais, a velocidade de deriva $v_d$ possui uma magnitude muito modesta, da ordem de frações de milímetro por segundo ($10^{-4} \ \text{m/s}$ a $10^{-3} \ \text{m/s}$) (Tipler; Mosca, 2019, p. 770).

A força magnética microscópica que atua individualmente sobre cada um desses portadores livres no interior do condutor é expressa por:
$$f_{\text{micro}} = |q| \cdot v_d \cdot B \cdot \sin(\theta)$$
onde $\theta$ é o ângulo formado entre a direção do movimento de deriva dos portadores (o eixo longitudinal do fio) e as linhas de indução do campo magnético $\vec{B}$.

Como todos os portadores livres deslocam-se microscopicamente ao longo da mesma direção média imposta pela geometria do fio e encontram-se imersos no mesmo campo magnético uniforme $\vec{B}$, todas as forças microscópicas $f_{\text{micro}}$ possuem rigorosamente a mesma intensidade, mesma direção e mesmo sentido. Portanto, a força magnética macroscópica total $F$ exercida sobre o conjunto de todas as cargas livres é a soma direta dessas $N$ forças elementares:
$$F = N \cdot f_{\text{micro}} = (n \cdot A \cdot L) \cdot \left(|q| \cdot v_d \cdot B \cdot \sin(\theta)\right)$$

Reagrupando convenientemente os fatores algébricos dessa igualdade, obtém-se:
$$F = (n \cdot |q| \cdot A \cdot v_d) \cdot B \cdot L \cdot \sin(\theta)$$

Recordando os fundamentos da eletrodinâmica clássica, a intensidade da corrente elétrica macroscópica $i$ que atravessa qualquer seção reta transversal do fio condutor por unidade de tempo é definida pelo produto da densidade de portadores pela carga elementar, pela área da seção e pela velocidade de deriva:
$$i = \frac{\Delta q}{\Delta t} = n \cdot |q| \cdot A \cdot v_d$$

Substituindo essa expressão macroscópica da corrente elétrica $i$ na relação da força total, obtém-se de forma direta e elegante a célebre expressão da força magnética sobre um condutor retilíneo, historicamente consagrada como a **Lei de Laplace** ou **Fórmula de Laplace** (Sears et al., 2016, p. 235):
$$F = B \cdot i \cdot L \cdot \sin(\theta)$$

Nessa relação fundamental do Sistema Internacional de Unidades (SI):
- $F$ é a intensidade da força magnética, medida em newtons ($\text{N}$);
- $B$ é o módulo do vetor indução magnética, medido em teslas ($\text{T}$);
- $i$ é a intensidade da corrente elétrica contínua que percorre o fio, medida em ampères ($\text{A}$);
- $L$ é o comprimento do trecho retilíneo de fio condutor imerso no campo magnético, medido em metros ($\text{m}$);
- $\theta$ é o ângulo formado entre o sentido convencional da corrente elétrica (direção longitudinal do condutor) e o vetor campo magnético $\vec{B}$.

#### Como a Força Microscópica é Transmitida à Rede Cristalina do Fio?
Um aspecto conceitual de suma relevância física reside em compreender como uma força magnética, que atua exclusivamente sobre cargas elétricas em movimento (os elétrons de condução), manifesta-se mecanicamente puxando ou empurrando o fio metálico macroscópico como um todo.

À medida que os elétrons livres sofrem a deflexão lateral imposta pela força de Lorentz, eles são deslocados transversalmente em direção a uma das superfícies laterais do fio condutor. Esse acúmulo superficial de elétrons deixa uma deficiência correspondente de cargas negativas (isto é, um excesso de íons positivos da rede cristalina desemparelhados) na superfície lateral oposta. Cria-se, dessa forma, uma separação transversal de cargas elétricas no interior do condutor, estabelecendo uma diferença de potencial transversal denominada **tensão de Hall** e um intenso campo elétrico interno transversal denominado campo elétrico de Hall $\vec{E}_H$ (Halliday et al., 2016, p. 218).

Esse campo elétrico de Hall exerce uma atração eletrostática fortíssima sobre os íons positivos que constituem a rede cristalina do metal sólido. Em uma fração de microssegundo, estabelece-se um regime estacionário em que a força magnética sobre os elétrons é equilibrada internamente pela força eletrostática de Hall, a qual é transmitida integralmente aos íons fixos da estrutura metálica. É essa interação eletrostática interna de confinamento que transfere rigidamente a força magnética atuante sobre as cargas móveis para a massa do condutor, impulsionando o fio mecanicamente pelo espaço (Nussenzveig, 2015, p. 142).

#### Análise dos Casos Notáveis
A dependência do fator angular $\sin(\theta)$ impõe comportamentos operacionais distintos:
1. **Condutor Perpendicular às Linhas de Campo ($\theta = 90^\circ$):**
   Como $\sin(90^\circ) = 1$, a força magnética atinge o seu valor máximo possível:
   $$F_{\max} = B \cdot i \cdot L$$
   Essa é a configuração padrão de máxima eficiência adotada em máquinas e atuadores eletromecânicos.
2. **Condutor Paralelo às Linhas de Campo ($\theta = 0^\circ$ ou $\theta = 180^\circ$):**
   Como $\sin(0^\circ) = \sin(180^\circ) = 0$, a força magnética sobre o condutor é rigorosamente nula:
   $$F = 0$$
   Portanto, mesmo que uma corrente elétrica de altíssima intensidade percorra um condutor dentro de um campo magnético extremamente intenso, nenhuma força magnética será exercida sobre ele se a corrente fluir paralela ou antiparalela às linhas de indução (Alvarenga; Máximo, 2018, p. 435).
3. **Orientação Oblíqua Qualquer ($0^\circ < \theta < 90^\circ$):**
   A força é proporcional à componente do campo magnético que é perpendicular ao fio ($B_{\perp} = B \cdot \sin(\theta)$). A componente paralela do campo ($B_{\parallel} = B \cdot \cos(\theta)$) não produz nenhuma força lateral sobre os portadores de carga.

---

### 2. Orientação Espacial e Regras Práticas: Regra da Mão Esquerda e Regra da Mão Direita Espalmada

A direção da força magnética $\vec{F}$ que atua sobre um condutor retilíneo é sempre simultaneamente perpendicular ao comprimento do condutor (direção da corrente $i$) e ao vetor indução magnética $\vec{B}$. Trata-se de uma entidade puramente tridimensional descrita na física pelo produto vetorial formal $\vec{F} = i \cdot (\vec{L} \times \vec{B})$, onde o vetor $\vec{L}$ tem módulo igual ao comprimento do fio e sentido idêntico ao sentido convencional da corrente elétrica (Sears et al., 2016, p. 236).

Para a determinação rápida e precisa da orientação vetorial sem recorrer ao formalismo de tensores ou determinantes tridimensionais, a didática da física consolidou duas regras mnemônicas universais:

```
          [REGRAS DE ORIENTAÇÃO ESPACIAL DA FORÇA MAGNÉTICA]

  REGRA DA MÃO ESQUERDA (F-B-I):
     Polegar  ---> Força Magnética (F)
     Indicador ---> Campo Magnético (B)
     Médio    ---> Corrente Elétrica (i convencional)

  REGRA DA MÃO DIREITA ESPALMADA:
     Polegar     ---> Corrente Elétrica (i convencional)
     Quatro Dedos ---> Campo Magnético (B)
     Palma da Mão ---> Empurrão da Força Magnética (F saindo da palma)
```

#### A Regra da Mão Esquerda de Fleming (Mnemônico FBI)
Formulada originalmente pelo engenheiro elétrico britânico John Ambrose Fleming, essa regra utiliza os três primeiros dedos da mão esquerda mantidos mutuamente ortogonais entre si:
1. **Polegar:** Aponta no sentido da **Força Magnética** ($\vec{F}$).
2. **Indicador:** Aponta no sentido do vetor indução de **Campo Magnético** ($\vec{B}$).
3. **Médio:** Aponta no sentido da **Corrente Elétrica** convencional ($i$).

A sequência das letras iniciais dos dedos — **F**orça (Polegar), **B** (Indicador) e **I** (Médio) — forma a sigla internacional **FBI**, o que facilita a memorização segura por estudantes e engenheiros (Ramalho et al., 2014, p. 220).

#### A Regra da Mão Direita Espalmada
Alternativamente, a regra da mão direita aberta ou espalmada é amplamente difundida pela sua intuitividade geométrica:
1. Posicione o **polegar estendido da mão direita** apontando ao longo do fio, no sentido convencional da corrente elétrica $i$.
2. Estenda os **quatro dedos unidos da mão direita** ao longo da direção e sentido das linhas do campo magnético $\vec{B}$.
3. O vetor força magnética $\vec{F}$ terá a direção perpendicular à mão e apontará no sentido para fora da **palma da mão** (o sentido em que a mão daria um "empurrão").

*Atenção Metodológica Inegociável:* Ambas as regras consideram estritamente o **sentido convencional da corrente elétrica** (isto é, o sentido fictício do movimento de portadores positivos de carga, do potencial mais alto para o potencial mais baixo). Jamais aplique essas regras utilizando o sentido do movimento real dos elétrons livres sem inverter o sentido do vetor resultante, sob pena de obter um resultado com sentido diametralmente oposto ao verificado fisicamente (Alvarenga; Máximo, 2018, p. 437).

---

### 3. Interação Magnética entre Condutores Paralelos e a Definição Operacional do Ampère

Uma das mais profundas manifestações do eletromagnetismo ocorre quando dois fios condutores retilíneos, longos e paralelos entre si, são dispostos a uma distância finita $d$ e percorridos por correntes elétricas contínuas. Esse fenômeno, investigado minuciosamente por André-Marie Ampère na década de 1820, sintetiza simultaneamente a geração de campo magnético por corrente (descoberta de Oersted e formulada por Biot e Savart) e a ação da força magnética sobre correntes (Lei de Laplace) (Tipler; Mosca, 2019, p. 812).

Considere dois fios condutores retilíneos e infinitamente longos, denominados Fio 1 e Fio 2, dispostos paralelamente no vácuo (permeabilidade magnética $\mu_0 = 4\pi \times 10^{-7} \ \text{T}\cdot\text{m/A}$), separados por uma distância $d$ e transportando correntes elétricas estacionárias $i_1$ e $i_2$, respectivamente.

```
                  CORRENTES NO MESMO SENTIDO (ATRAÇÃO)
            Fio 1 (i1)                         Fio 2 (i2)
               ▲                                  ▲
               │                                  │
               │   B1 (entrando no papel ⊗)       │
               │ ----------------------------->   │
               │                                  │
               │        F21             F12       │
               │         ───►         ◄───        │
               │     (atração)       (atração)    │
               │                                  │
               └─────────────── d ────────────────┘

                  CORRENTES EM SENTIDOS OPOSTOS (REPULSÃO)
            Fio 1 (i1)                         Fio 2 (i2)
               ▲                                  │
               │                                  ▼
               │   B1 (entrando no papel ⊗)       │
               │ ----------------------------->   │
               │                                  │
               │        F21                 F12   │
               │       ◄───                 ───►  │
               │     (repulsão)          (repulsão)
               │                                  │
               └─────────────── d ────────────────┘
```

#### Dedução Algébrica da Força entre os Fios
1. O Fio 1, ao ser percorrido pela corrente $i_1$, estabelece em todo o espaço ao seu redor linhas circulares de indução magnética concêntricas ao condutor. Pela lei do campo magnético gerado por fio retilíneo longo, a intensidade do campo $\vec{B}_1$ produzido na posição exata onde se encontra o Fio 2 (distância radial $d$) é dada por:
$$B_1 = \frac{\mu_0 \cdot i_1}{2\pi \cdot d}$$
2. Pela regra da mão direita envolvente para o condutor retilíneo, o vetor $\vec{B}_1$ atua no plano que contém o Fio 2 de maneira rigorosamente perpendicular a este condutor ($\theta = 90^\circ$).
3. O Fio 2, percorrido pela corrente $i_2$, encontra-se portanto imerso no campo magnético uniforme $B_1$. Pela Lei de Laplace, a força magnética $F_{12}$ exercida sobre um trecho de comprimento $L$ do Fio 2 é:
$$F_{12} = B_1 \cdot i_2 \cdot L \cdot \sin(90^\circ) = \left(\frac{\mu_0 \cdot i_1}{2\pi \cdot d}\right) \cdot i_2 \cdot L$$
4. De forma perfeitamente análoga, o Fio 2 estabelece na posição do Fio 1 um campo magnético de módulo $B_2 = \frac{\mu_0 \cdot i_2}{2\pi \cdot d}$, o qual exerce sobre o trecho de comprimento $L$ do Fio 1 uma força $F_{21}$ de intensidade idêntica.
5. Em conformidade absoluta com o Princípio da Ação e Reação de Newton (Terceira Lei da Mecânica Clássica), as forças mútuas constituem um par de ação e reação: possuem a mesma intensidade, a mesma linha de ação (direção da reta perpendicular a ambos os fios) e sentidos diametralmente opostos ($\vec{F}_{12} = -\vec{F}_{21}$) (Ramalho et al., 2014, p. 224):
$$F = \frac{\mu_0 \cdot i_1 \cdot i_2 \cdot L}{2\pi \cdot d}$$

Dividindo ambos os membros pelo comprimento $L$, obtém-se a força magnética por unidade de comprimento ($\text{N/m}$):
$$\frac{F}{L} = \frac{\mu_0 \cdot i_1 \cdot i_2}{2\pi \cdot d}$$

#### Demonstração da Atração e Repulsão
A análise vetorial da orientação dessas forças revela uma regra mnemônica fundamental:
- **Correntes de mesmo sentido (paralelas):** Suponha ambas as correntes apontando verticalmente para cima. Pela regra da mão direita, o campo $\vec{B}_1$ gerado pelo Fio 1 penetra no plano da página (símbolo $\otimes$) na região do Fio 2. Aplicando a regra da mão esquerda ao Fio 2 (indicador penetrando no papel, dedo médio para cima), o polegar aponta para a esquerda, ou seja, em direção ao Fio 1. O campo $\vec{B}_2$ gerado pelo Fio 2 sai do plano da página (símbolo $\odot$) na região do Fio 1; aplicando a regra da mão esquerda ao Fio 1, a força sobre ele aponta para a direita, em direção ao Fio 2. Conclusão: **Fios paralelos percorridos por correntes de mesmo sentido sofrem atração mútua.**
- **Correntes de sentidos contrários (antiparalelas):** Se a corrente no Fio 2 for invertida para baixo, a regra da mão esquerda indica que a força sobre o Fio 2 aponta para a direita (afastando-se do Fio 1), e a força sobre o Fio 1 aponta para a esquerda (afastando-se do Fio 2). Conclusão: **Fios paralelos percorridos por correntes de sentidos contrários sofrem repulsão mútua.**

*Contraste Crítico com a Eletrostática:* Este é um dos pontos conceituais de maior confusão entre os estudantes. Na eletrostática, cargas de mesmo sinal repelem-se mutuamente e cargas de sinais opostos atraem-se. No magnetismo entre condutores paralelos, ocorre precisamente o inverso: correntes de mesmo sentido atraem-se, enquanto correntes de sentidos opostos repelem-se (Sears et al., 2016, p. 240).

#### A Definição Histórica e Operacional do Ampère
A equação da força entre condutores paralelos teve um papel de extrema importância histórica na metrologia internacional. Em 1948, a 9ª Conferência Geral de Pesos e Medidas (CGPM) adotou formalmente a seguinte definição operacional para a unidade fundamental de corrente elétrica do Sistema Internacional:
> *"O ampère é a intensidade de uma corrente constante que, se mantida em dois condutores retilíneos, paralelos, de comprimento infinito, de seção circular desprezível e colocados a um metro de distância um do outro no vácuo, produziria entre esses condutores uma força igual a $2 \times 10^{-7}$ newtons por metro de comprimento."* (Ramalho et al., 2014, p. 225).

A consistência matemática dessa definição histórica é evidente quando se substitui $i_1 = 1 \ \text{A}$, $i_2 = 1 \ \text{A}$, $d = 1 \ \text{m}$ e $\mu_0 = 4\pi \times 10^{-7} \ \text{T}\cdot\text{m/A}$ na fórmula:
$$\frac{F}{L} = \frac{(4\pi \times 10^{-7} \ \text{T}\cdot\text{m/A}) \cdot (1 \ \text{A}) \cdot (1 \ \text{A})}{2\pi \cdot (1 \ \text{m})} = 2 \times 10^{-7} \ \frac{\text{N}}{\text{m}}$$
Dessa forma, durante décadas, a permeabilidade magnética do vácuo $\mu_0$ teve um valor numérico exato por definição de $4\pi \times 10^{-7} \ \text{N/A}^2$.

*Atualização Metrológica (CGPM 2018/2019):* Na 26ª CGPM (novembro de 2018, em vigor desde 20 de maio de 2019), o Sistema Internacional de Unidades passou por uma reformulação conceitual profunda. O ampère deixou de ser definido a partir de um experimento mecânico idealizado com fios infinitos e passou a ser definido a partir da fixação exata da **carga elementar** ($e = 1,602176634 \times 10^{-19} \ \text{C}$). Assim, $1 \ \text{A}$ é rigorosamente o fluxo de $1 \ \text{C/s}$, equivalente à passagem de exatamente $\approx 6,241509 \times 10^{18}$ cargas elementares por segundo. Como consequência, a permeabilidade magnética do vácuo $\mu_0$ passou a ser uma constante determinada experimentalmente, embora seu valor numérico coincida com $4\pi \times 10^{-7} \ \text{T}\cdot\text{m/A}$ com precisão de mais de nove dígitos decimais (Tipler; Mosca, 2019, p. 814). O experimento da balança de corrente de Ampère permanece, contudo, a referência didática e operacional mais límpida para compreender a relação direta entre força mecânica e fluxo de corrente.

---

### 4. Torque Magnético sobre Espiras Condutoras Planas: Demonstração e Dipolo Magnético

Quando um condutor elétrico não é um segmento retilíneo isolado, mas sim um circuito fechado (uma espira condutora) imerso em um campo magnético uniforme, a resultante das forças magnéticas sobre a espira completa pode ser nula, mas o **torque magnético** resultante (momento de rotação) em geral não é nulo. Essa tendência de rotação mecânica induzida por correntes elétricas constitui a pedra fundamental de toda a tecnologia de motores elétricos e instrumentos de medição de precisão (Halliday et al., 2016, p. 222).

Considere uma espira condutora retangular rígida de lados com comprimentos $a$ e $b$, percorrida por uma corrente elétrica estacionária $i$. A área da superfície plana delimitada pela espira é:
$$A = a \cdot b$$
A espira encontra-se imersa em uma região de campo magnético uniforme $\vec{B}$, e está montada sobre um eixo longitudinal central de rotação livre, paralelo aos lados de comprimento $a$.

```
               TORQUE MAGNÉTICO EM ESPIRA RETANGULAR
                  
                     B (Campo Magnético Uniforme)
                  ──────────────────────────────────►
                  ──────────────────────────────────►
                  ──────────────────────────────────►

                     F3 (para cima)
                     ▲
          ┌──────────┴──────────┐   lado b
          │                     │
          │                     │
      F1  │                     │  F2
    (para ʘ                     X (entrando
    fora) │                     │ no papel)
          │                     │   lado a
          └──────────┬──────────┘
                     ▼
                     F4 (para baixo)

    - As forças F3 e F4 nos lados horizontais têm módulos iguais, sentidos
      opostos e atuam sobre a mesma linha de ação: anulam-se mutuamente.
    - As forças F1 e F2 nos lados verticais têm módulos iguais (F = B·i·a),
      sentidos opostos, mas linhas de ação distintas separadas pelo braço:
      constituem um binário de forças que produz rotação pura (torque τ).
```

#### Dedução Algébrica do Torque
Vamos analisar rigorosamente a força magnética de Laplace atuante em cada um dos quatro segmentos lineares da espira:
1. **Lados Horizontais (comprimento $b$):** As forças magnéticas $\vec{F}_3$ e $\vec{F}_4$ que atuam sobre as bordas superior e inferior da espira possuem intensidades iguais, sentidos opostos e atuam rigorosamente sobre a mesma linha de ação paralela ao plano do circuito. Portanto, essas forças anulam-se mutuamente sem produzir qualquer tendência de rotação em relação ao eixo central ($\vec{F}_3 + \vec{F}_4 = \vec{0}$ e $\tau_{3,4} = 0$).
2. **Lados Verticais (comprimento $a$):** Em ambos os ramos verticais, a corrente elétrica flui em direções perpendiculares às linhas do campo magnético $\vec{B}$ ($\theta = 90^\circ$). Portanto, a intensidade da força magnética em cada um desses dois lados é:
$$F_1 = F_2 = B \cdot i \cdot a$$
Pela regra da mão esquerda, se a corrente sobe no lado esquerdo e desce no lado direito, a força $\vec{F}_1$ no ramo esquerdo aponta perpendicularmente para fora da página, enquanto a força $\vec{F}_2$ no ramo direito aponta perpendicularmente para dentro da página.
3. **Formação de um Binário de Forças:** Como as forças $\vec{F}_1$ e $\vec{F}_2$ possuem módulos rigorosamente iguais e sentidos opostos, a força resultante vetorial total sobre a espira imersa no campo magnético uniforme é absolutamente nula:
$$\vec{F}_{\text{total}} = \vec{F}_1 + \vec{F}_2 + \vec{F}_3 + \vec{F}_4 = \vec{0}$$
Contudo, como $\vec{F}_1$ e $\vec{F}_2$ atuam ao longo de linhas de ação diferentes separadas por uma distância perpendicular, elas formam um **binário de forças** (conjugado), gerando um torque de rotação líquido em torno do eixo central.

Seja $\phi$ o ângulo formado entre o vetor normal unitário $\vec{n}$ (perpendicular ao plano da espira) e o vetor campo magnético $\vec{B}$. A distância perpendicular entre as linhas de ação de $\vec{F}_1$ e $\vec{F}_2$ (o braço do binário) é dada por $d_{\text{braço}} = b \cdot \sin(\phi)$.

O torque resultante $\tau$ gerado por esse par de forças em relação ao eixo de simetria é o produto da força pelo braço do binário:
$$\tau = F_1 \cdot d_{\text{braço}} = (B \cdot i \cdot a) \cdot (b \cdot \sin(\phi))$$

Como $a \cdot b = A$ (área geométrica plana da espira), reescreve-se:
$$\tau = i \cdot A \cdot B \cdot \sin(\phi)$$

Se a espira for substituída por uma bobina compacta composta por $N$ espiras condutoras superpostas e enroladas no mesmo circuito, o torque magnético total é multiplicado pelo número $N$ de voltas:
$$\tau = N \cdot i \cdot A \cdot B \cdot \sin(\phi)$$

#### O Vetor Momento de Dipolo Magnético ($\vec{m}$)
Na física teórica, a quantidade $N \cdot i \cdot A$ caracteriza as propriedades magnéticas intrínsecas da bobina e é definida como o módulo do **momento de dipolo magnético** (ou simplesmente momento magnético) $\vec{m}$ da espira (Sears et al., 2016, p. 242):
$$m = N \cdot i \cdot A$$
A unidade de momento magnético no SI é o ampère-metro quadrado ($\text{A}\cdot\text{m}^2$) ou joule por tesla ($\text{J/T}$).

A direção de $\vec{m}$ é perpendicular ao plano da espira, e o seu sentido é dado pela **regra da mão direita dos enrolamentos**: fecham-se os quatro dedos da mão direita acompanhando o sentido de circulação da corrente elétrica $i$ ao longo da espira; o polegar estendido aponta na direção e sentido do vetor momento de dipolo magnético $\vec{m}$.

Com essa definição, a intensidade do torque mecânico pode ser expressa de forma concisa por:
$$\tau = m \cdot B \cdot \sin(\phi)$$
que corresponde ao módulo do produto vetorial $\vec{\tau} = \vec{m} \times \vec{B}$.

#### Posições de Equilíbrio e Ângulos de Referência
O torque magnético tende sempre a alinhar o vetor momento magnético $\vec{m}$ paralelamente ao vetor campo magnético externo $\vec{B}$:
1. **Torque Máximo ($\phi = 90^\circ$):** Ocorre quando o plano da espira está paralelo às linhas de campo magnético ($\sin(90^\circ) = 1$). O braço de alavanca é máximo e:
   $$\tau_{\max} = N \cdot i \cdot A \cdot B$$
2. **Equilíbrio Estável ($\phi = 0^\circ$):** O vetor $\vec{m}$ encontra-se perfeitamente alinhado com $\vec{B}$ (o plano da espira está perpendicular ao campo). O braço de alavanca é zero e $\sin(0^\circ) = 0$, resultando em $\tau = 0$. Se a espira for ligeiramente deslocada dessa posição, o torque magnético atuará restaurando o alinhamento original.
3. **Equilíbrio Instável ($\phi = 180^\circ$):** O vetor $\vec{m}$ aponta no sentido oposto a $\vec{B}$. O torque também é nulo ($\sin(180^\circ) = 0$), mas qualquer perturbação angular microscópica gerará um torque que girará a espira em $180^\circ$ para alinhá-la com o campo.

*Cuidado Didático com a Definição de Ângulos:* Muitos problemas escolares definem o ângulo $\alpha$ entre o **plano físico da espira** e o vetor $\vec{B}$. Como a normal à espira faz $90^\circ$ com o plano da espira, tem-se a relação geométrica elementar $\phi + \alpha = 90^\circ$, implicando que $\sin(\phi) = \cos(\alpha)$. Se o ângulo for medido em relação ao plano da espira, a equação do torque assume a forma equivalente $\tau = N \cdot i \cdot A \cdot B \cdot \cos(\alpha)$ (Ramalho et al., 2014, p. 228). A identificação atenta do vetor de referência adotado no enunciado é essencial para evitar equívocos trigonométricos.

---

### 5. Aplicações Tecnológicas: Galvanômetros de Bobina Móvel e Motores Elétricos de Corrente Contínua

A transformação direta de energia eletromagnética em movimento mecânico de rotação fundamenta dois dispositivos cruciais da história da tecnologia: o galvanômetro de bobina móvel e o motor elétrico de corrente contínua (CC).

#### O Galvanômetro de Bobina Móvel (Princípio de D'Arsonval e Weston)
O galvanômetro é um instrumento de alta precisão concebido para detectar e medir correntes elétricas de pequena intensidade (microampères ou miliampères). Sua estrutura interna é constituída por:
1. Uma bobina retangular de fio fino de cobre com $N$ espiras enrolada sobre uma armação metálica leve;
2. Um ímã permanente com polos côncavos dotados de peças polares curvas;
3. Um núcleo cilíndrico de ferro doce posicionado no centro da bobina, sem tocar nela;
4. Molas espirais de torção de bronze fosforoso conectadas ao eixo do ponteiro indicador.

A presença conjunta dos polos cilíndricos côncavos e do núcleo de ferro doce cria um **campo magnético radial**. Isso significa que, independentemente da rotação da bobina ao longo da sua escala de deflexão, as linhas de indução magnética incidem sempre paralelamente ao plano da espira. Consequentemente, o ângulo entre a normal da espira e o campo magnético é mantido permanente e idealmente em $\phi = 90^\circ$ ($\sin(\phi) = 1$) ao longo de todo o percurso (Sears et al., 2016, p. 245).

Assim, o torque magnético defletor que atua sobre a bobina depende unicamente da corrente elétrica:
$$\tau_{\text{mag}} = N \cdot i \cdot A \cdot B$$

À medida que a bobina gira impulsionada pelo torque magnético, a mola helicoidal de torção é deformada elasticamente, exercendo um torque mecânico restaurador (antagônico) regido pela Lei de Hooke angular:
$$\tau_{\text{mola}} = k \cdot \theta_{\text{deflexão}}$$
onde $k$ é a constante elástica de torção da mola ($\text{N}\cdot\text{m/rad}$) e $\theta_{\text{deflexão}}$ é o ângulo de deflexão sofrido pelo ponteiro.

O ponteiro estabiliza-se sobre a escala graduada exatamente quando o torque magnético defletor iguala-se em módulo ao torque restaurador elástico ($\tau_{\text{mag}} = \tau_{\text{mola}}$):
$$N \cdot i \cdot A \cdot B = k \cdot \theta_{\text{deflexão}}$$

Isolando a deflexão angular $\theta_{\text{deflexão}}$:
$$\theta_{\text{deflexão}} = \left(\frac{N \cdot A \cdot B}{k}\right) \cdot i$$

Essa equação revela a beleza do projeto: a deflexão angular do ponteiro é **rigorosamente proporcional à intensidade da corrente elétrica** $i$. Essa linearidade perfeita viabiliza a construção de escalas uniformes e equidistantes no mostrador. A partir do galvanômetro de bobina móvel, associando resistores calibrados em derivação (*shunt*) ou em série (*multiplicador*), constroem-se amperímetros e voltímetros de painel analógicos convencionais (Ramalho et al., 2014, p. 140).

#### O Motor Elétrico de Corrente Contínua (CC)
Enquanto no galvanômetro o movimento da bobina é intencionalmente restringido por molas para medir corrente, no motor elétrico de corrente contínua busca-se produzir **rotação mecânica contínua e unidirecional**, convertendo trabalho elétrico fornecido por uma fonte em trabalho mecânico útil no eixo de rotação.

Se uma espira retangular percorrida por corrente constante for simplesmente imersa em um campo magnético uniforme fixo, ela acelerará até cruzar a posição de equilíbrio estável ($\phi = 0^\circ$). Devido à sua inércia de rotação, ela ultrapassará ligeiramente essa posição. No entanto, assim que $\phi$ supera $0^\circ$, o torque magnético inverte o seu sentido geométrico, atuando como um torque de frenagem que desacelera a espira e a faz oscilar como um pêndulo ao redor de $\phi = 0^\circ$, até parar completamente devido ao atrito nos mancais.

Para solucionar esse dilema e assegurar que a espira gire indefinidamente no mesmo sentido, a engenharia desenvolveu uma engenhosa invenção mecânica: o conjunto formado pelo **comutador de anel bipartido** (*split-ring commutator*) e as **escovas coletoras de grafite** (Alvarenga; Máximo, 2018, p. 442).

```
               ESQUEMA DO MOTOR DE CORRENTE CONTÍNUA (CC)
                  
                  Polo Norte [N]                     Polo Sul [S]
                  ┌─────────┐                       ┌─────────┐
                  │         │  L  I  N  H  A  S     │         │
                  │         │  ───────►───────►     │         │
                  │         │      B  (Campo)       │         │
                  └─────────┘                       └─────────┘
                                     ┌─────┐ (Bobina/Rotor)
                                     │     │
                                     │     │
                                     └─┬─┬─┘
                                       │ │
                            Escova 1  [▓] [▓] Escova 2
                             (fixa)    │   │  (fixa)
                                       ▼   ▲
                                      (+) (-)
                                  Fonte CC de Tensão

    - O anel bipartido (comutador) gira solidário ao eixo da bobina.
    - As escovas de grafite fixas mantêm contato deslizante com o anel.
    - A cada meia volta (180°), o contato elétrico se inverte: a corrente
      muda de sentido na espira, mantendo o torque SEMPRE no mesmo sentido!
```

O funcionamento do motor CC obedece aos seguintes passos:
1. **Inversão Periódica da Corrente:** O comutador é formado por dois semicilindros metálicos isolados entre si, cada um soldado a uma das extremidades da bobina rotativa (o **rotor**). As escovas de carvão fixas conectadas aos polos positivo e negativo de uma bateria externa pressionam suavemente o comutador giratório.
2. **Manutenção do Torque Unidirecional:** A cada meia volta ($180^\circ$ de rotação angular), precisamente no instante em que a espira cruza o plano neutro (posição de torque nulo, $\phi = 0^\circ$), cada semicilindro do comutador desliga-se de uma escova e entra em contato com a escova oposta.
3. **Continuidade do Movimento:** Essa troca física inverte instantaneamente o sentido da corrente que circula pelos lados da espira. Consequentemente, as forças magnéticas $\vec{F}_1$ e $\vec{F}_2$ nos condutores invertem simultaneamente de sentido, mantendo o torque mecânico sempre voltado para a mesma direção de rotação angular.
4. **Superação do Ponto Neutro pela Inércia:** A travessia pelo exato ponto neutro ($\tau = 0$) é garantida pela quantidade de movimento angular (inércia do rotor e do volante acoplado). Em motores industriais reais, utilizam-se múltiplos conjuntos de espiras dispostos em ângulos defasados e comutadores com dezenas de segmentos lamelados, assegurando um torque suave, potente e contínuo durante toda a operação (Tipler; Mosca, 2019, p. 818).

---

## Exemplos (Na Prática)

### Exemplo 1: Balança Magnética de Laplace e Determinação Experimental da Intensidade do Campo Magnético
Uma haste metálica retilínea e homogênea de comprimento $L = 20 \ \text{cm}$ ($0,20 \ \text{m}$) e massa $m = 40 \ \text{g}$ ($0,040 \ \text{kg}$) é mantida em equilíbrio mecânico estático na posição horizontal em uma região onde atua um campo de indução magnética uniforme e horizontal de módulo $B$, perpendicular à haste ($\theta = 90^\circ$). A haste é sustentada nas suas extremidades por dois fios metálicos condutores flexíveis verticais de massas desprezíveis, conectados a uma fonte de tensão contínua ajustável. Adote a aceleração da gravidade local como $g = 10 \ \text{m/s}^2$.
a) Determine a intensidade, a direção e o sentido da força magnética necessária para que a tração nos fios de sustentação seja rigorosamente nula.
b) Calcule a intensidade da corrente elétrica $i$ que deve percorrer a haste para anular a tração nos fios de suspensão, sabendo que a intensidade do campo magnético uniforme é $B = 0,50 \ \text{T}$.
c) Esboce a orientação vetorial necessária para o sentido da corrente elétrica $i$ caso o campo magnético aponte horizontalmente para o norte e o peso atue verticalmente para baixo.

#### Resolução Passo a Passo:
1. **Análise das Forças que Atuam sobre a Haste:**
   Sobre a haste condutora atuam três forças mecânicas no plano vertical:
   - A força peso $\vec{P}$, vertical e dirigida para baixo:
     $$P = m \cdot g = (0,040 \ \text{kg}) \cdot (10 \ \text{m/s}^2) = 0,40 \ \text{N}$$
   - A força de tração vertical total $\vec{T}_{\text{total}} = 2\vec{T}$ exercida pelos dois fios de sustentação, dirigida para cima.
   - A força magnética $\vec{F}_m$ gerada pela interação da corrente elétrica na haste com o campo magnético externo.
2. **Condição de Tração Nula:**
   Para que os fios de suspensão não suportem nenhum esforço mecânico ($T = 0$), a força magnética deve assumir a função integral de sustentação da barra. Logo, a força magnética $\vec{F}_m$ deve ser vertical, apontar para cima e ter módulo exatamente igual ao peso da haste:
   $$F_m = P = 0,40 \ \text{N}$$
3. **Cálculo da Corrente Elétrica:**
   Aplicando a Lei de Laplace para condutores retilíneos com $\theta = 90^\circ$ ($\sin(90^\circ) = 1$):
   $$F_m = B \cdot i \cdot L$$
   Substituindo os valores numéricos conhecidos:
   $$0,40 \ \text{N} = (0,50 \ \text{T}) \cdot i \cdot (0,20 \ \text{m})$$
   $$0,40 = 0,10 \cdot i \implies i = \frac{0,40}{0,10} = 4,0 \ \text{A}$$
   A corrente elétrica que deve circular pela barra é de $4,0 \ \text{ampères}$.
4. **Determinação do Sentido da Corrente pela Regra da Mão Esquerda:**
   - O campo magnético $\vec{B}$ aponta horizontalmente para o Norte (indicador da mão esquerda apontando para o Norte).
   - A força magnética $\vec{F}_m$ deve apontar verticalmente para cima (polegar da mão esquerda apontando para cima).
   - O dedo médio, que indica o sentido convencional da corrente $i$, apontará necessariamente no sentido horizontal para o **Oeste**.
   Logo, a corrente elétrica deve fluir de Leste para Oeste ao longo da haste para que a força magnética empurre a barra para cima, vencendo perfeitamente a gravidade.

---

### Exemplo 2: Levitação Magnética e Distância de Equilíbrio entre Dois Fios Paralelos
Em uma montagem experimental de levitação magnética no vácuo, um fio condutor retilíneo fixo $1$ horizontal e muito longo conduz uma corrente elétrica estacionária $i_1 = 50 \ \text{A}$ horizontal para a direita. Diretamente acima do fio $1$, a uma distância vertical $d$, é posicionado paralelamente um segundo fio condutor retilíneo e horizontal $2$ de comprimento $L = 1,5 \ \text{m}$ e massa total $m = 15 \ \text{g}$ ($0,015 \ \text{kg}$). O fio $2$ pode deslocar-se verticalmente guiado por trilhos laterais lisos de atrito desprezível. Considere a aceleração da gravidade $g = 10 \ \text{m/s}^2$ e a permeabilidade magnética do vácuo $\mu_0 = 4\pi \times 10^{-7} \ \text{T}\cdot\text{m/A}$.
a) Identifique se a corrente $i_2$ no fio suspenso deve fluir no mesmo sentido ou em sentido oposto ao da corrente $i_1$ para possibilitar a levitação contra o peso. Justifique fisicamente.
b) Calcule a distância vertical de equilíbrio $d$ entre os eixos dos fios quando o fio $2$ transporta uma corrente $i_2 = 30 \ \text{A}$.

#### Resolução Passo a Passo:
1. **Determinação do Sentido da Corrente $i_2$:**
   - O peso do fio superior $2$ atua verticalmente para baixo. Para equilibrar esse peso e permitir a levitação estática, a força magnética mútua exercida pelo fio fixo $1$ sobre o fio $2$ deve ser obrigatoriamente **repulsiva**, empurrando o fio $2$ verticalmente para cima.
   - De acordo com os princípios do eletromagnetismo, dois fios condutores paralelos repelem-se mutuamente quando e somente quando são percorridos por correntes de **sentidos contrários** (antiparalelas).
   - Portanto, como a corrente no fio $1$ flui para a direita, a corrente $i_2$ no fio suspenso $2$ deve fluir necessariamente para a **esquerda**.
2. **Cálculo da Força Peso do Fio Suspenso:**
   $$P_2 = m \cdot g = (0,015 \ \text{kg}) \cdot (10 \ \text{m/s}^2) = 0,15 \ \text{N}$$
3. **Igualdade entre a Força Magnética e o Peso no Ponto de Equilíbrio:**
   No equilíbrio estático, a força magnética de repulsão deve igualar o peso:
   $$F_m = P_2 \implies \frac{\mu_0 \cdot i_1 \cdot i_2 \cdot L}{2\pi \cdot d} = P_2$$
4. **Isolando a Distância $d$ e Substituindo os Dados:**
   $$d = \frac{\mu_0 \cdot i_1 \cdot i_2 \cdot L}{2\pi \cdot P_2}$$
   Sabendo que $\frac{\mu_0}{2\pi} = \frac{4\pi \times 10^{-7}}{2\pi} = 2 \times 10^{-7} \ \text{T}\cdot\text{m/A}$:
   $$d = \frac{(2 \times 10^{-7}) \cdot (50) \cdot (30) \cdot (1,5)}{0,15}$$
   Multiplicando ordenadamente os fatores do numerador:
   $$(50) \cdot (30) = 1500$$
   $$1500 \cdot 1,5 = 2250$$
   $$2 \times 10^{-7} \cdot 2250 = 4500 \times 10^{-7} = 4,5 \times 10^{-4} \ \text{N}\cdot\text{m}$$
   Dividindo agora pelo peso $0,15 \ \text{N}$:
   $$d = \frac{4,5 \times 10^{-4}}{0,15} = \frac{4,5}{0,15} \times 10^{-4} = 30 \times 10^{-4} \ \text{m} = 3,0 \times 10^{-3} \ \text{m} = 3,0 \ \text{mm}$$
   A distância de levitação em equilíbrio mecânico estável é de exatamente $3,0 \ \text{milímetros}$.

---

### Exemplo 3: Balanço Vetorial de Forças Magnéticas em Três Fios Coplanares Paralelos
Três condutores retilíneos, longos, rígidos e paralelos ($A$, $B$ e $C$) encontram-se dispostos sobre um mesmo plano horizontal no vácuo, conforme indicado na geometria: o fio $B$ localiza-se exatamente entre os fios $A$ e $C$. A distância entre o condutor $A$ e o condutor $B$ é $d_1 = 10 \ \text{cm}$ ($0,10 \ \text{m}$), e a distância entre o condutor $B$ e o condutor $C$ é $d_2 = 20 \ \text{cm}$ ($0,20 \ \text{m}$). As correntes elétricas contínuas que percorrem os condutores são:
- $i_A = 20 \ \text{A}$, apontando para o Norte;
- $i_B = 10 \ \text{A}$, apontando para o Norte;
- $i_C = 30 \ \text{A}$, apontando para o Sul.
Considere $\mu_0 = 4\pi \times 10^{-7} \ \text{T}\cdot\text{m/A}$.
Calcule o módulo, a direção e o sentido da força magnética resultante que atua por unidade de comprimento ($\frac{F_{\text{res}}}{L}$) sobre o condutor central $B$.

#### Resolução Passo a Passo:
1. **Análise da Interação entre o Condutor $A$ e o Condutor $B$:**
   - As correntes $i_A$ e $i_B$ possuem o **mesmo sentido** (ambas para o Norte).
   - Portanto, a força mútua entre $A$ e $B$ é de **atração**.
   - Como o fio $A$ está à esquerda de $B$, a força exercida por $A$ sobre $B$ ($\vec{f}_{AB}$) aponta horizontalmente para a **esquerda** (em direção ao fio $A$).
   - O módulo dessa força por metro de condutor é:
     $$\left(\frac{F}{L}\right)_{AB} = \frac{\mu_0 \cdot i_A \cdot i_B}{2\pi \cdot d_1} = \frac{(2 \times 10^{-7}) \cdot (20) \cdot (10)}{0,10}$$
     $$\left(\frac{F}{L}\right)_{AB} = \frac{(2 \times 10^{-7}) \cdot (200)}{0,10} = \frac{4 \times 10^{-5}}{0,10} = 4,0 \times 10^{-4} \ \text{N/m}$$
2. **Análise da Interação entre o Condutor $C$ e o Condutor $B$:**
   - As correntes $i_B$ (Norte) e $i_C$ (Sul) possuem **sentidos opostos**.
   - Portanto, a força mútua entre $B$ e $C$ é de **repulsão**.
   - Como o fio $C$ está posicionado à direita de $B$, a força de repulsão exercida por $C$ sobre $B$ ($\vec{f}_{CB}$) empurra o fio $B$ horizontalmente para a **esquerda** (afastando-se de $C$).
   - O módulo dessa força por metro de condutor é:
     $$\left(\frac{F}{L}\right)_{CB} = \frac{\mu_0 \cdot i_B \cdot i_C}{2\pi \cdot d_2} = \frac{(2 \times 10^{-7}) \cdot (10) \cdot (30)}{0,20}$$
     $$\left(\frac{F}{L}\right)_{CB} = \frac{(2 \times 10^{-7}) \cdot (300)}{0,20} = \frac{6 \times 10^{-5}}{0,20} = 3,0 \times 10^{-4} \ \text{N/m}$$
3. **Composição Vetorial das Forças no Condutor $B$:**
   - Observa-se que tanto a força de atração exercida por $A$ quanto a força de repulsão exercida por $C$ atuam sobre o fio $B$ na **mesma direção e no mesmo sentido horizontal (para a esquerda)**.
   - Logo, a intensidade da força resultante por unidade de comprimento é a soma direta dos módulos individuais:
     $$\left(\frac{F_{\text{res}}}{L}\right) = \left(\frac{F}{L}\right)_{AB} + \left(\frac{F}{L}\right)_{CB} = (4,0 \times 10^{-4}) + (3,0 \times 10^{-4}) = 7,0 \times 10^{-4} \ \text{N/m}$$
   A força magnética resultante sobre o condutor $B$ possui intensidade de $7,0 \times 10^{-4} \ \text{N/m}$, direção perpendicular ao comprimento dos fios (no plano horizontal) e sentido direcionado para a **esquerda** (em direção ao condutor $A$).

---

### Exemplo 4: Torque Máximo em Bobina Retangular e Potência Mecânica
Uma bobina retangular plana de um motor de corrente contínua é constituída por $N = 300$ espiras justapostas de fio de cobre esmaltado. A bobina possui dimensões de largura $a = 10 \ \text{cm}$ ($0,10 \ \text{m}$) e altura $b = 15 \ \text{cm}$ ($0,15 \ \text{m}$). A bobina encontra-se imersa em um campo magnético uniforme gerado por polos magnéticos estatóricos de módulo $B = 0,40 \ \text{T}$, e é percorrida por uma corrente elétrica contínua $i = 2,0 \ \text{A}$.
a) Calcule a área da seção da espira e a intensidade do momento de dipolo magnético $m$ da bobina.
b) Determine o torque magnético máximo $\tau_{\max}$ exercido sobre a bobina.
c) Determine o torque magnético quando a normal ao plano da bobina fizer um ângulo de $\phi = 30^\circ$ com a direção do campo magnético.
d) Suponha que o motor gire a uma velocidade angular constante de regime de $\omega = 120 \ \text{rad/s}$ desenvolvendo um torque médio efetivo de $\tau_{\text{méd}} = 2,5 \ \text{N}\cdot\text{m}$. Calcule a potência mecânica de saída do motor expressa em watts.

#### Resolução Passo a Passo:
1. **Cálculo da Área e do Momento Dipolar Magnético:**
   - A área geométrica de uma espira retangular é:
     $$A = a \cdot b = (0,10 \ \text{m}) \cdot (0,15 \ \text{m}) = 0,015 \ \text{m}^2 = 1,5 \times 10^{-2} \ \text{m}^2$$
   - O momento de dipolo magnético $m$ do conjunto de $N$ espiras é:
     $$m = N \cdot i \cdot A = 300 \cdot (2,0 \ \text{A}) \cdot (0,015 \ \text{m}^2) = 600 \cdot 0,015 = 9,0 \ \text{A}\cdot\text{m}^2$$
2. **Cálculo do Torque Máximo:**
   - O torque máximo ocorre quando o plano da espira é paralelo ao campo magnético, correspondendo a um ângulo $\phi = 90^\circ$ entre a normal e o campo ($\sin(90^\circ) = 1$):
     $$\tau_{\max} = m \cdot B \cdot \sin(90^\circ) = (9,0 \ \text{A}\cdot\text{m}^2) \cdot (0,40 \ \text{T}) \cdot 1 = 3,6 \ \text{N}\cdot\text{m}$$
3. **Cálculo do Torque com $\phi = 30^\circ$:**
   - Aplicando a relação com $\sin(30^\circ) = 0,50$:
     $$\tau = \tau_{\max} \cdot \sin(30^\circ) = (3,6 \ \text{N}\cdot\text{m}) \cdot 0,50 = 1,8 \ \text{N}\cdot\text{m}$$
4. **Cálculo da Potência Mecânica do Motor:**
   - Pela mecânica rotacional clássica, a potência mecânica útil $P_{\text{mec}}$ desenvolvida por um torque de rotação $\tau$ operando a uma velocidade angular $\omega$ é dada pelo produto escalar escalar direto:
     $$P_{\text{mec}} = \tau_{\text{méd}} \cdot \omega$$
   - Substituindo os dados fornecidos:
     $$P_{\text{mec}} = (2,5 \ \text{N}\cdot\text{m}) \cdot (120 \ \text{rad/s}) = 300 \ \text{W}$$
   A potência mecânica desenvolvida pelo motor na velocidade de regime especificada é de $300 \ \text{watts}$.

---

### Exemplo 5: Calibração e Sensibilidade de um Galvanômetro de Bobina Móvel com Campo Radial
O sistema móvel de um galvanômetro de laboratório é formado por uma bobina retangular de $N = 100$ voltas, com largura $w = 2,0 \ \text{cm}$ ($0,020 \ \text{m}$) e altura $h = 3,0 \ \text{cm}$ ($0,030 \ \text{m}$). A bobina gira imersa no campo magnético radial uniforme de intensidade $B = 0,20 \ \text{T}$ estabelecido por peças polares cilíndricas e um núcleo de ferro doce. A mola espiral helicoidal acoplada ao eixo de torção possui uma constante de rigidez à torção de $k = 2,4 \times 10^{-6} \ \text{N}\cdot\text{m/rad}$.
a) Calcule a sensibilidade em corrente do galvanômetro ($S_i = \frac{\theta}{i}$), expressa em radianos por ampère ($\text{rad/A}$).
b) Sabendo que a escala angular máxima do instrumento permite uma deflexão de fundo de escala de $\theta_{\max} = 0,50 \ \text{rad}$ (aproximadamente $28,6^\circ$), calcule a corrente máxima suportada diretamente pelo instrumento (corrente de fundo de escala $i_{\text{fs}}$).

#### Resolução Passo a Passo:
1. **Cálculo da Área da Bobina:**
   $$A = w \cdot h = (0,020 \ \text{m}) \cdot (0,030 \ \text{m}) = 6,0 \times 10^{-4} \ \text{m}^2$$
2. **Equilíbrio Eletromecânico no Campo Radial:**
   Como o campo é radial, as linhas de indução mantêm-se paralelas ao plano da bobina em toda a faixa de deflexão ($\phi = 90^\circ$ constante, $\sin(\phi) = 1$). No equilíbrio estacionário entre o torque magnético e o torque da mola:
   $$\tau_{\text{mag}} = \tau_{\text{mola}} \implies N \cdot i \cdot A \cdot B = k \cdot \theta$$
3. **Cálculo da Sensibilidade em Corrente ($S_i$):**
   A sensibilidade em corrente $S_i$ é a taxa de deflexão angular por unidade de corrente aplicada:
   $$S_i = \frac{\theta}{i} = \frac{N \cdot A \cdot B}{k}$$
   Substituindo os valores numéricos:
   $$N \cdot A \cdot B = 100 \cdot (6,0 \times 10^{-4} \ \text{m}^2) \cdot (0,20 \ \text{T}) = 1,2 \times 10^{-2} \ \text{N}\cdot\text{m/A}$$
   Dividindo pela constante elástica da mola:
   $$S_i = \frac{1,2 \times 10^{-2}}{2,4 \times 10^{-6}} = \frac{1,2}{2,4} \times 10^4 = 0,5 \times 10^4 = 5000 \ \text{rad/A}$$
   A sensibilidade do instrumento é de $5000 \ \text{radianos por ampère}$.
4. **Cálculo da Corrente de Fundo de Escala ($i_{\text{fs}}$):**
   Com a deflexão limite de fundo de escala de $\theta_{\max} = 0,50 \ \text{rad}$:
   $$i_{\text{fs}} = \frac{\theta_{\max}}{S_i} = \frac{0,50 \ \text{rad}}{5000 \ \text{rad/A}} = 1,0 \times 10^{-4} \ \text{A} = 0,10 \ \text{mA} = 100 \ \mu\text{A}$$
   O galvanômetro atinge deflexão total com uma corrente diminuta de $100 \ \text{microampères}$, comprovando a altíssima precisão e extrema sensibilidade das bobinas móveis imersas em campos magnéticos radiais.

---

## Erros Comuns

| Padrão de Erro | Explicação | Raciocínio Corretivo |
|---|---|---|
| Confundir atração/repulsão de fios paralelos com a eletrostática clássica | O estudante supõe erroneamente que "correntes de mesmo sentido se repelem" por analogia incorreta com cargas elétricas de mesmo sinal na Lei de Coulomb. | Na eletrostática, cargas de mesmo sinal repelem-se. No magnetismo entre correntes paralelas, é o inverso: correntes no **mesmo sentido atraem-se** mutuamente, enquanto correntes em **sentidos opostos repelem-se**. A aplicação combinada da regra do campo (mão direita) e da força (mão esquerda) comprova formalmente essa orientação. |
| Erro na identificação do ângulo na fórmula do torque da espira | Utilizar cegamente $\sin(\theta)$ com o ângulo medido em relação ao plano físico da espira em vez do ângulo com o vetor normal perpendicular à espira. | A expressão canônica $\tau = N \cdot i \cdot A \cdot B \cdot \sin(\phi)$ adota $\phi$ como o ângulo entre o **vetor normal à espira** e o campo $\vec{B}$. Se a questão fornecer o ângulo $\alpha$ entre o **plano da espira** e as linhas de indução, deve-se usar $\sin(90^\circ - \alpha) = \cos(\alpha)$, ou converter o ângulo antes do cálculo. Na posição em que o plano da espira é paralelo ao campo ($\alpha = 0^\circ$), o torque é máximo ($\phi = 90^\circ$). |
| Supor existência de força magnética em fio paralelo às linhas de campo | Acreditar que a simples presença de corrente elétrica e campo magnético garante a existência de força mecânica sobre o fio, esquecendo a dependência angular. | Se o condutor for posicionado paralelamente às linhas de campo ($\theta = 0^\circ$ ou $\theta = 180^\circ$), tem-se $\sin(\theta) = 0$, resultando em **força magnética estritamente nula** ($F = 0$). Somente a componente do campo perpendicular ao comprimento do fio gera força magnética lateral sobre as cargas. |
| Confundir torque magnético sobre espira fechada com força resultante líquida | Afirmar que a espira retangular imersa em campo magnético uniforme é transladada pelo espaço em virtude das forças de Laplace nos ramos. | Em um campo magnético uniforme, as forças que atuam nos lados opostos de uma espira fechada possuem módulos iguais e sentidos opostos. A **força resultante total de translação é rigorosamente nula** ($\vec{F}_{\text{total}} = \vec{0}$). O que existe é um binário de forças com linhas de ação distintas, gerando exclusivamente **torque de rotação pura**. |
| Desconsiderar o papel do comutador no motor de corrente contínua | Imaginar que um motor elétrico de corrente contínua continuaria a girar indefinidamente se a bobina fosse alimentada por anéis coletores contínuos sem bipartição. | Sem o comutador bipartido, ao ultrapassar a posição neutra ($\phi = 0^\circ$), o torque inverteria de sentido, freando a bobina e fazendo-a oscilar harmonicamente até parar. O comutador é obrigatório para **inverter o sentido da corrente a cada meia volta**, mantendo o torque sempre no mesmo sentido de rotação. |
| Aplicar a regra da mão esquerda utilizando a velocidade dos elétrons reais | Utilizar o sentido real do deslocamento microscópico dos elétrons como orientação para o dedo médio na regra da mão esquerda, obtendo sentido oposto da força. | Todas as regras mnemônicas da engenharia e da física escolar utilizam estritamente o **sentido convencional da corrente elétrica** (sentido do fluxo fictício de cargas positivas, oposto ao movimento dos elétrons). Utilizar o sentido eletrônico real inverte o sinal do vetor força, invalidando o gabarito. |

---

## Conexões Interdisciplinares

### 1. Engenharia Eletromecânica e a Mobilidade Sustentável (Carros Elétricos e Trens Maglev)
O princípio fundamental demonstrado pela Lei de Laplace e pelo torque sobre espiras constitui a base motriz de toda a transição energética do século XXI. Em veículos elétricos modernos (como automóveis de tração 100% elétrica e trens urbanos), motores síncronos de ímãs permanentes e motores de indução convertem energia armazenada em baterias eletroquímicas em rotação mecânica nos eixos de tração com rendimentos energéticos superiores a $90\%$ (em contraste gritante com os motores a combustão interna, cuja eficiência térmica raramente atinge $35\%$).

Nos trens de levitação magnética de altíssima velocidade (trens *Maglev* operando na Ásia e na Europa), a repulsão magnética e a atração controlada entre correntes elétricas paralelas em trilhos supercondutores eliminam completamente o contato físico com os trilhos. Ao suprimir o atrito de rolamento mecânico, esses comboios deslocam-se levitando a mais de $450 \ \text{km/h}$, sendo limitados quase que exclusivamente pelo arrasto aerodinâmico da atmosfera (Tipler; Mosca, 2019, p. 825).

### 2. Medicina, Cardiologia e o Galvanômetro de Einthoven
Na interface entre a física e a fisiologia médica, o desenvolvimento do galvanômetro de bobina e de corda pelo fisiologista holandês Willem Einthoven em 1901 possibilitou o nascimento da eletrocardiografia moderna (ECG), feito que lhe rendeu o Prêmio Nobel de Fisiologia e Medicina em 1924.

O dispositivo utilizava um fio prateado microscópico de quartzo condutor estendido sob forte tração mecânica entre as peças polares de um eletroímã potente. Quando as minúsculas correntes iônicas geradas pela despolarização do músculo cardíaco atravessavam o filamento, a força magnética de Laplace defletia lateralmente a corda. Essa deflexão, projetada opticamente com lentes de aumento sobre papel fotossensível em movimento contínuo, produzia os primeiros registros visuais do traçado eletrocardiográfico (as ondas P, complexo QRS e onda T), salvando milhões de vidas ao permitir o diagnóstico precoce de infartos do miocárdio e arritmias ventriculares (Halliday et al., 2016, p. 226).

### 3. Geofísica, Astrofísica e as Correntes de Birkeland
Em escala cósmica, a interação de forças entre feixes paralelos de correntes elétricas rege a dinâmica dos plasmas espaciais. No início do século XX, o físico norueguês Kristian Birkeland propôs que as auroras boreais e austrais eram originadas por intensos feixes de elétrons e íons carregados que desciam do vento solar em direção à alta atmosfera polar ao longo das linhas do campo geomagnético terrestre.

Esses fluxos massivos de partículas condutoras constituem verdadeiros filamentos de corrente elétrica paralelos, conhecidos na astrofísica contemporânea como **Correntes de Birkeland**. Devido à força magnética atrativa de Laplace descrita entre correntes de mesmo sentido, esses filamentos de plasma sofrem um fenômeno de compressão mútua autoinduzida denominado efeito de estrangulamento magnético (*z-pinch*). Esse mecanismo não apenas canaliza a energia das tempestades geomagnéticas polares, mas também desempenha papel crucial nos reatores experimentais de fusão termonuclear controlada (como os reatores do tipo Tokamak), onde correntes colossais em plasma são confinadas magneticamente para reproduzir de forma segura a energia das estrelas na Terra (Sears et al., 2016, p. 250).

### 4. Metrologia e a Filosofia da Ciência: A Evolução Histórica das Unidades
A transição da definição do ampère de uma formulação puramente mecânica (baseada na força entre fios condutores paralelos em 1948) para uma constante quântica universal inalterável (a carga do elétron fixada em 2018) reflete a própria evolução epistemológica das ciências exatas.

A definição histórica dependia de parâmetros físicos inviáveis de serem perfeitamente isolados na prática (como fios infinitamente finos, perfeitamente retilíneos e sem reflexões no vácuo). A metrologia quântica moderna ancorou as sete unidades fundamentais do Sistema Internacional (metro, segundo, quilograma, ampère, kelvin, mol e candela) em invariantes da natureza, libertando os padrões métricos de protótipos materiais artificiais e aproximando a física escolar da vanguarda da pesquisa científica contemporânea (Brasil, 2018, p. 552).

---

## Resumo para Revisão

- **Força sobre Condutor Retilíneo (Lei de Laplace):** Um fio de comprimento $L$ percorrido por corrente $i$ em um campo magnético uniforme $\vec{B}$ experimenta uma força dada por $F = B \cdot i \cdot L \cdot \sin(\theta)$, originada pela soma das forças de Lorentz sobre as cargas livres e transmitida à rede cristalina pelo campo elétrico transversal de Hall.
- **Valores Extremos:** A força é nula quando o fio é paralelo às linhas de campo ($\theta = 0^\circ$ ou $180^\circ$) e máxima quando o fio é perpendicular ao campo ($\theta = 90^\circ$, $F_{\max} = B \cdot i \cdot L$).
- **Regras Práticas de Orientação:**
  - *Regra da Mão Esquerda (FBI):* Polegar = Força ($\vec{F}$), Indicador = Campo ($\vec{B}$), Médio = Corrente convencional ($i$).
  - *Regra da Mão Direita Espalmada:* Polegar no sentido de $i$, dedos estendidos no sentido de $\vec{B}$, força saindo da palma.
- **Interação entre Fios Paralelos:**
  - Fios separados por distância $d$ exercem força mútua de módulo $\frac{F}{L} = \frac{\mu_0 \cdot i_1 \cdot i_2}{2\pi \cdot d}$, constituindo um par de ação e reação mecânica.
  - *Correntes no mesmo sentido:* Força mútua de **atração**.
  - *Correntes em sentidos contrários:* Força mútua de **repulsão**.
- **Definição do Ampère:** Historicamente fundamentado na força de $2 \times 10^{-7} \ \text{N/m}$ entre dois fios paralelos separados por $1 \ \text{m}$ no vácuo; redefinido em 2019 pela fixação da carga elementar $e = 1,602176634 \times 10^{-19} \ \text{C}$.
- **Torque em Espiras Planas:** Uma espira de área $A$ com $N$ voltas percorrida por corrente $i$ experimenta torque $\tau = N \cdot i \cdot A \cdot B \cdot \sin(\phi)$, onde $\phi$ é o ângulo entre a normal da espira e o campo $\vec{B}$. O momento de dipolo magnético é $m = N \cdot i \cdot A$.
- **Galvanômetro de Bobina Móvel:** Utiliza campo magnético radial ($\phi = 90^\circ$ constante) e mola de torção para obter deflexão angular linearmente proporcional à corrente ($\theta \propto i$).
- **Motor de Corrente Contínua:** Utiliza o comutador de anel bipartido e escovas de carvão para inverter o sentido da corrente a cada meia volta ($180^\circ$), mantendo o torque sempre no mesmo sentido e produzindo rotação contínua.
- [Avançar para Cap. 15: Indução Eletromagnética e Lei de Faraday-Lenz](../cap-15-inducao-eletromagnetica/ebooks/fis3-c15-obj1-fluxo-inducao-faraday.md)

---

## Referências

- ALVARENGA, Beatriz; MÁXIMO, Antônio. **Física: Ensino Médio**. 2. ed. São Paulo: Scipione, 2018. v. 3.
- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular: Educação é a Base**. Brasília: MEC/SEB, 2018.
- HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. **Fundamentos de Física: Eletromagnetismo**. 10. ed. Rio de Janeiro: LTC, 2016. v. 3.
- NUSSENZVEIG, Herch Moysés. **Curso de Física Básica: Eletromagnetismo**. 2. ed. São Paulo: Blucher, 2015. v. 3.
- RAMALHO, Francisco; FERRARO, Nicolau Gilberto; TOLEDO, Paulo Antônio de. **Os Fundamentos da Física: Eletricidade e Física Moderna**. 11. ed. São Paulo: Moderna, 2014. v. 3.
- SEARS, Francis Weston; ZEMANSKY, Mark Waldo; YOUNG, Hugh D.; FREEDMAN, Roger A. **Física III: Eletromagnetismo**. 14. ed. São Paulo: Pearson Education do Brasil, 2016.
- TIPLER, Paul Allen; MOSCA, Gene. **Física para Cientistas e Engenheiros: Eletricidade e Magnetismo, Óptica**. 6. ed. Rio de Janeiro: LTC, 2019. v. 2.

---

> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`fis3-c14-obj2-forca-condutor-reto-exercicios.md`) utilizando a skill **Exercise Creator**.

---
série: "3ª Série - Ensino Médio"
disciplina: "Física"
unidade_temática: "Eletromagnetismo"
objeto_de_conhecimento: "Força Magnética sobre Cargas Elétricas Móveis: Força de Lorentz e Trajetórias"
habilidades: "EM13CNT106, EM13CNT107, EM13CNT301, EM13CNT308"
pré-requisitos: "Conceito de Campo Magnético, Vetores e Operações Vetoriais, Movimento Circular Uniforme (MCU), Dinâmica do Movimento Curvilíneo, Trabalho e Teorema da Energia Cinética"
nível_dificuldade: "Avançado"
tempo_estimado_de_leitura: "35 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Força Magnética", "Força de Lorentz", "Regra da Mão Direita", "Regra do Tapa", "Movimento Circular Uniforme", "Raio Ciclotrônico", "Frequência Ciclotrônica", "Movimento Helicoidal Uniforme", "Espectrômetro de Massa", "Ciclotron"]
fonte_bibliografica: "BNCC (MEC, 2018); Halliday, Resnick e Walker (2016); Tipler e Mosca (2019); Sears, Zemansky, Young e Freedman (2016); Ramalho, Ferraro e Toledo (2014); Nussenzveig (2015)"
---

# Força Magnética sobre Cargas Elétricas Móveis: Força de Lorentz e Trajetórias

## Conceitos

### 1. A Natureza da Interação Magnética sobre Cargas Elétricas

Na eletrostática clássica, uma partícula eletrizada puntiforme com carga elétrica $q$ imersa em uma região de campo elétrico uniforme $\vec{E}$ experimenta uma força elétrica dada por $\vec{F}_e = q \vec{E}$. Essa força atua independentemente do estado de movimento da partícula; mesmo que ela esteja em repouso absoluto em relação ao referencial do laboratório, o campo elétrico exercerá força aceleradora ou desaceleradora colinear às linhas de força (Alvarenga; Máximo, 2018, p. 415).

No domínio do magnetismo, entretanto, a fenomenologia física exibe características substancialmente distintas. Quando uma partícula dotada de carga elétrica $q$ é colocada em repouso no interior de um campo magnético constante e uniforme $\vec{B}$, observa-se experimentalmente que nenhuma força magnética atua sobre ela. Para que uma interação magnética mensurável se manifeste sobre uma carga puntiforme, duas condições físicas simultâneas são estritamente necessárias (Halliday et al., 2016, p. 240):
1. A partícula deve possuir carga elétrica líquida não nula ($q \neq 0$). Partículas eletricamente neutras, como o nêutron, atravessam campos magnéticos sem sofrer qualquer deflexão de origem magnética.
2. A partícula deve estar em movimento relativo ao campo magnético com velocidade $\vec{v}$ não nula ($v > 0$), e o vetor velocidade não pode ser paralelo ou antiparalelo às linhas do vetor indução magnética $\vec{B}$.

Quando essas condições são satisfeitas, manifesta-se sobre a partícula a denominada **força magnética** ($\vec{F}_m$). No caso geral em que uma região do espaço contém simultaneamente um campo elétrico $\vec{E}$ e um campo magnético $\vec{B}$, a força eletromagnética total resultante sobre a carga em movimento é formalizada pela célebre **Equação da Força de Lorentz** (Tipler; Mosca, 2019, p. 828):

$$\vec{F}_{\text{total}} = \vec{F}_e + \vec{F}_m = q\vec{E} + q(\vec{v} \times \vec{B})$$

No escopo da Física do Ensino Médio, o produto vetorial $(\vec{v} \times \vec{B})$ é pedagogicamente desmembrado em três aspectos analíticos fundamentais: o cálculo da sua intensidade escalar (módulo), a determinação de sua direção geométrica e a identificação de seu sentido espacial através de regras operacionais diretas (Ramalho et al., 2014, p. 194).

---

### 2. Módulo, Direção e Sentido da Força Magnética

#### A) Módulo da Força Magnética
A intensidade escalar da força magnética que atua sobre uma carga puntiforme é dada pela relação:

$$F_m = |q| \cdot v \cdot B \cdot \sin(\theta)$$

Nessa formulação física:
- $F_m$ representa o módulo da força magnética, expresso em Newtons ($\text{N}$) no Sistema Internacional de Unidades (SI);
- $|q|$ representa o módulo da carga elétrica da partícula, medido em Coulombs ($\text{C}$);
- $v$ denota o módulo da velocidade instantânea da partícula, medido em metros por segundo ($\text{m/s}$);
- $B$ é o módulo do vetor indução magnética, medido em Teslas ($\text{T}$);
- $\theta$ representa o menor ângulo geométrico formado entre a direção do vetor velocidade $\vec{v}$ e a direção do vetor campo magnético $\vec{B}$, com o intervalo angular restrito a $0^\circ \le \theta \le 180^\circ$.

A partir dessa expressão, compreende-se a definição operacional da unidade de campo magnético no SI (Sears et al., 2016, p. 218): um Tesla ($1\text{ T}$) é a intensidade de um campo magnético uniforme que exerce uma força de um Newton ($1\text{ N}$) sobre uma carga pontual de um Coulomb ($1\text{ C}$) deslocando-se com velocidade de um metro por segundo ($1\text{ m/s}$) perpendicularmente às linhas de campo ($\theta = 90^\circ$):

$$1\text{ T} = 1\text{ }\frac{\text{N}}{\text{C} \cdot (\text{m/s})} = 1\text{ }\frac{\text{N}}{\text{A} \cdot \text{m}}$$

#### B) Direção da Força Magnética
A direção da força magnética $\vec{F}_m$ é, por definição do produto vetorial, **simultaneamente perpendicular ao vetor velocidade $\vec{v}$ e ao vetor campo magnético $\vec{B}$**. Isso significa geometricamente que $\vec{F}_m$ é sempre ortogonal ao plano bidimensional determinado pelos vetores $\vec{v}$ e $\vec{B}$:

$$\vec{F}_m \perp \vec{v} \quad \text{e} \quad \vec{F}_m \perp \vec{B}$$

#### C) Sentido da Força Magnética: Regra da Mão Direita e Regra do Tapa
Para determinar o sentido do vetor força magnética no espaço tridimensional, utiliza-se a clássica **Regra da Mão Direita Espalmada** (também consagrada no ensino brasileiro como **Regra do Tapa**) (Ramalho et al., 2014, p. 195):
- Estende-se a mão direita de maneira plana e espalmada;
- O polegar esticado aponta no sentido do vetor velocidade $\vec{v}$ da partícula;
- Os quatro dedos restantes alinhados apontam no sentido das linhas de indução do vetor campo magnético $\vec{B}$;
- O sentido da força magnética dependerá criticamente do sinal algébrico da carga elétrica $q$:
  1. **Para carga positiva ($q > 0$):** A força magnética aponta no sentido para onde a palma da mão direita "empurraria" ou daria um tapa (sentido que sai da palma da mão).
  2. **Para carga negativa ($q < 0$, como um elétron):** A força magnética aponta no sentido oposto ao da palma, ou seja, emergindo das costas da mão direita (sentido do dorso). Alternativamente, o operador pode utilizar a mão esquerda espalmada com a mesma configuração para obter diretamente o sentido correto de cargas negativas.

A inversão do sentido para partículas negativas decorre do fator algébrico $(-1)$ embutido na carga do elétron ou ânion, que inverte a orientação do vetor resultante (Nussenzveig, 2015, p. 125).

---

### 3. O Trabalho Nulo da Força Magnética e a Conservação da Velocidade Escalar

Uma das propriedades físicas mais extraordinárias e fundamentais do eletromagnetismo reside no comportamento energético da força magnética. Pela definição mecânica clássica de trabalho realizado por uma força constante ou infinitesimalmente deslocada ao longo de uma trajetória, o trabalho mecânico $\tau$ (ou $W$) é proporcional ao cosseno do ângulo $\alpha$ entre a força aplicada e o vetor deslocamento instantâneo $\Delta \vec{r}$:

$$W = F \cdot \Delta r \cdot \cos(\alpha)$$

Como o vetor deslocamento elementar $\Delta \vec{r}$ é estritamente paralelo ao vetor velocidade instantânea $\vec{v}$, e demonstrou-se que a força magnética é a todo momento rigorosamente perpendicular à velocidade instantânea ($\vec{F}_m \perp \vec{v}$), temos invariavelmente $\alpha = 90^\circ$ (Tipler; Mosca, 2019, p. 830). Dado que $\cos(90^\circ) = 0$, conclui-se de modo taxativo que:

$$W_{\text{mag}} = 0$$

O trabalho realizado pela força magnética sobre qualquer carga pontual em movimento é **identicamente nulo em qualquer circunstância**. Aplicando o Teorema da Energia Cinética ($\tau_{\text{resultante}} = \Delta E_c$), quando a partícula se move sob a ação exclusiva do campo magnético, temos:

$$W_{\text{mag}} = E_{c,\text{final}} - E_{c,\text{inicial}} = 0 \implies E_{c,\text{final}} = E_{c,\text{inicial}}$$

Lembrando que a energia cinética escalar de uma partícula de massa $m$ é $E_c = \frac{1}{2} m v^2$, deduz-se que:

$$\frac{1}{2} m v_{\text{final}}^2 = \frac{1}{2} m v_{\text{inicial}}^2 \implies v_{\text{final}} = v_{\text{inicial}}$$

Essa demonstração revela duas conclusões inegociáveis para a dinâmica eletromagnética (Halliday et al., 2016, p. 242):
1. **A força magnética nunca altera o módulo da velocidade (a rapidez ou velocidade escalar) de uma partícula carregada.** Um campo magnético estático é incapaz de fornecer ou drenar energia cinética de uma carga puntiforme.
2. **A força magnética atua exclusivamente como uma força centrípeta pura.** Sua única função mecânica é defletir a trajetória da partícula, modificando continuamente a direção e o sentido do vetor velocidade no espaço tridimensional sem jamais alterar seu módulo.

---

### 4. Estudo dos Três Casos Clássicos de Trajetória em Campo Magnético Uniforme

A morfologia geométrica da trajetória descrita por uma carga puntiforme imersa em um campo magnético uniforme depende exclusivamente do ângulo de lançamento $\theta$ entre a velocidade inicial $\vec{v}_0$ e as linhas de campo $\vec{B}$. Três regimes cinemáticos distintos se estabelecem na natureza (Sears et al., 2016, p. 220):

```
                     +---------------------------------------+
                     | Ângulo de Lançamento da Partícula (θ) |
                     +---------------------------------------+
                                         |
         +-------------------------------+-------------------------------+
         |                               |                               |
         v                               v                               v
+------------------+           +-------------------+           +-------------------+
|  θ = 0° ou 180°  |           |      θ = 90°      |           |     θ Oblíquo     |
| (v paralelo a B) |           | (v ortogonal a B) |           |  (0° < θ < 90°)   |
+------------------+           +-------------------+           +-------------------+
         |                               |                               |
         v                               v                               v
+------------------+           +-------------------+           +-------------------+
| Trajetória: Reta |           | Trajetória: MCU   |           | Trajetória: MHU   |
|     (M.R.U.)     |           | Raio: R = mv/(qB) |           |  (Hélice Cilínd.) |
+------------------+           +-------------------+           +-------------------+
```

#### Caso 1: Lançamento Paralelo ou Antiparalelo ($\theta = 0^\circ$ ou $\theta = 180^\circ$)
Se a partícula for injetada na mesma direção das linhas do campo magnético, temos $\sin(0^\circ) = 0$ ou $\sin(180^\circ) = 0$. Substituindo na fórmula escalar:

$$F_m = |q| \cdot v \cdot B \cdot \sin(0^\circ) = 0$$

A força magnética sobre a partícula é rigorosamente nula. Pela Primeira Lei de Newton (Princípio da Inércia), na ausência de forças resultantes externas, a partícula mantém seu vetor velocidade perfeitamente constante no tempo ($\vec{v} = \text{constante}$).
- **Tipo de Trajetória:** Linha reta paralela ou antiparalela às linhas de campo.
- **Classificação do Movimento:** Movimento Retilíneo Uniforme (MRU).

#### Caso 2: Lançamento Perpendicular ($\theta = 90^\circ$)
Quando a velocidade inicial da partícula é ortogonal às linhas do campo magnético ($\vec{v} \perp \vec{B}$), temos $\sin(90^\circ) = 1$. A força magnética assume seu valor máximo absoluto:

$$F_m = |q| \cdot v \cdot B$$

Como $\vec{F}_m$ permanece a todo instante perpendicular ao vetor velocidade no plano perpendicular a $\vec{B}$, ela desempenha exatamente o papel de resultante centrípeta da dinâmica newtoniana:

$$F_{\text{cp}} = F_m \implies \frac{m \cdot v^2}{R} = |q| \cdot v \cdot B$$

Simplificando o fator de velocidade $v$ em ambos os membros da igualdade, obtém-se o **Raio da Órbita Circular** (frequentemente chamado de **Raio Ciclotrônico** ou Raio de Larmor) (Ramalho et al., 2014, p. 196):

$$R = \frac{m \cdot v}{|q| \cdot B}$$

Analisando a equação do raio de curvatura:
- O raio $R$ é diretamente proporcional à massa $m$ e à velocidade escalar $v$ da partícula (ou seja, diretamente proporcional à sua quantidade de movimento linear $p = m \cdot v$);
- O raio $R$ é inversamente proporcional à carga elétrica $|q|$ e à intensidade do campo magnético $B$.

O tempo necessário para que a carga complete uma volta completa de comprimento $2\pi R$ com velocidade escalar constante $v$ define o **Período do Movimento Circular** ($T$):

$$T = \frac{2\pi R}{v} = \frac{2\pi}{v} \left( \frac{m \cdot v}{|q| \cdot B} \right) = \frac{2\pi m}{|q| \cdot B}$$

A **Frequência Ciclotrônica** ($f$) e a **Velocidade Angular** ($\omega$) correspondentes são expressas por:

$$f = \frac{1}{T} = \frac{|q| \cdot B}{2\pi m} \quad \text{e} \quad \omega = 2\pi f = \frac{|q| \cdot B}{m}$$

**A Descoberta Notável da Frequência Ciclotrônica:** O período orbital $T$ e a frequência ciclotrônica $f$ são **completamente independentes da velocidade escalar $v$ da partícula e do raio $R$ da trajetória**. Se uma partícula for acelerada e dobrar sua velocidade, seu raio de curvatura dobrará proporcionalmente, fazendo com que ela percorra uma circunferência duas vezes mais longa exatamente no mesmo intervalo de tempo (Halliday et al., 2016, p. 244). Essa independência fundamental é o pilar operacional de aceleradores de partículas cíclicos como o ciclotron.
- **Tipo de Trajetória:** Circunferência contida em um plano ortogonal ao vetor $\vec{B}$.
- **Classificação do Movimento:** Movimento Circular Uniforme (MCU).

#### Caso 3: Lançamento com Ângulo Oblíquo ($0^\circ < \theta < 90^\circ$ ou $90^\circ < \theta < 180^\circ$)
Se a partícula for injetada formando um ângulo agudo ou obtuso $\theta$ com as linhas de indução, podemos decompor seu vetor velocidade inicial $\vec{v}$ em duas componentes ortogonais fundamentais em relação à direção do campo $\vec{B}$ (Tipler; Mosca, 2019, p. 832):
- **Componente Paralela ao Campo ($\vec{v}_\parallel$):** 
  $$v_\parallel = v \cdot \cos(\theta)$$
  Ao longo da direção paralela a $\vec{B}$, o ângulo entre o movimento e o campo é zero. Consequentemente, não há força magnética nessa direção ($F_{m,\parallel} = 0$). Pela inércia, a partícula realiza um **Movimento Retilíneo Uniforme (MRU)** ao longo do eixo das linhas de campo com velocidade $v_\parallel$ constante.
- **Componente Perpendicular ao Campo ($\vec{v}_\perp$):**
  $$v_\perp = v \cdot \sin(\theta)$$
  No plano ortogonal às linhas de campo, a velocidade $v_\perp$ interage plenamente com o campo magnético sob um ângulo efetivo de $90^\circ$, gerando uma força magnética de módulo $F_m = |q| \cdot v_\perp \cdot B$. Essa força atua como resultante centrípeta pura, obrigando a partícula a executar um **Movimento Circular Uniforme (MCU)** cujo raio é determinado unicamente pela componente perpendicular da velocidade:

  $$R = \frac{m \cdot v_\perp}{|q| \cdot B} = \frac{m \cdot v \cdot \sin(\theta)}{|q| \cdot B}$$

A composição física simultânea de um MRU uniforme ao longo do eixo das linhas de campo magnético com um MCU uniforme no plano ortogonal resulta em uma trajetória tridimensional elegante denominada **Movimento Helicoidal Uniforme (MHU)**, descrevendo uma curva helicoidal no espaço (semelhante a uma mola esticada enrolada em torno de um cilindro imaginário cujas geratrizes são paralelas às linhas de campo).

O período de cada volta completa da hélice é idêntico ao do MCU perpendicular:

$$T = \frac{2\pi m}{|q| \cdot B}$$

Define-se o **Passo da Hélice** ($p$) como a distância linear percorrida pela partícula ao longo da direção paralela às linhas de campo durante o intervalo de tempo de um período completo de rotação ($T$):

$$p = v_\parallel \cdot T = (v \cdot \cos(\theta)) \cdot \left(\frac{2\pi m}{|q| \cdot B}\right) = \frac{2\pi m v \cos(\theta)}{|q| \cdot B}$$

---

### 5. Dispositivos Tecnológicos Fundamentados na Dinâmica de Lorentz

A dinâmica microscópica das partículas carregadas submetidas a forças magnéticas e elétricas constitui a base teórica de instrumentos essenciais para a ciência atômica e a medicina diagnóstica moderna (Brasil, 2018, p. 556). Três arranjos eletromagnéticos clássicos merecem destaque no currículo do Ensino Médio:

#### A) O Seletor de Velocidades de Wien
O seletor de velocidades concebido por Wilhelm Wien consiste em uma câmara na qual se estabelecem simultaneamente um campo elétrico uniforme $\vec{E}$ e um campo magnético uniforme $\vec{B}$ dispostos perpendicularmente entre si ($\vec{E} \perp \vec{B}$), constituindo a configuração conhecida como **campos cruzados** (Sears et al., 2016, p. 224).

Um feixe heterogêneo de partículas com diferentes massas, cargas e velocidades é injetado na câmara perpendicularmente a ambos os campos. Para uma partícula positiva que entra horizontalmente:
- O campo elétrico vertical exerce uma força elétrica vertical $\vec{F}_e = q \vec{E}$;
- O campo magnético exerce uma força magnética vertical em sentido oposto $\vec{F}_m$, cujo módulo é $F_m = q v B$.

Para que uma partícula atravesse a câmara em linha reta e emerja por uma fenda estreita no extremo oposto sem colidir com as paredes coletoras, a força resultante sobre ela deve ser estritamente nula:

$$F_e = F_m \implies |q| \cdot E = |q| \cdot v \cdot B$$

Simplificando a carga elétrica $|q|$ em ambos os lados, obtemos a **Velocidade de Seleção**:

$$v = \frac{E}{B}$$

**Propriedade Notável:** A condição de passagem sem desvio é absolutamente **independente da massa e da carga elétrica da partícula**. Somente as partículas cuja velocidade escalar seja rigorosamente igual à razão $E/B$ emergirão em linha reta pela fenda. Partículas mais lentas ($v < E/B$) serão desviadas no sentido da força elétrica, enquanto partículas mais rápidas ($v > E/B$) sofrerão deflexão dominante no sentido da força magnética (Tipler; Mosca, 2019, p. 833).

#### B) O Espectrômetro de Massa (Arranjo de Bainbridge)
O espectrômetro de massa é um dos instrumentos analíticos mais precisos da física experimental e da química moderna, projetado para separar isótopos atômicos e determinar massas nucleares com extrema acurácia (Halliday et al., 2016, p. 245). O dispositivo acopla em série duas regiões funcionais:
1. **Primeiro Estágio (Seletor de Velocidades):** Filtra um feixe iônico de modo que todos os íons que entram no segundo estágio possuam exatamente a mesma velocidade escalar $v = E/B$.
2. **Segundo Estágio (Câmara de Deflexão Magnética):** Os íons monoionizados entram no vácuo de uma câmara submetida a um segundo campo magnético uniforme $\vec{B}'$, ortogonal à velocidade de entrada.

Livre da ação de campos elétricos na câmara de deflexão, cada íon executa uma trajetória semicircular ($180^\circ$) sob a ação centrípeta da força magnética, colidindo contra uma placa detectora a uma distância linear $d$ da fenda de entrada correspondente ao diâmetro da trajetória ($d = 2R$):

$$R = \frac{m \cdot v}{|q| \cdot B'} = \frac{m \cdot (E/B)}{|q| \cdot B'}$$

Isolando a massa $m$ da partícula em função das grandezas macroscópicas controladas no laboratório:

$$m = \frac{|q| \cdot B \cdot B' \cdot R}{E} = \frac{|q| \cdot B \cdot B' \cdot d}{2E}$$

Como todos os íons de um mesmo elemento químico compartilham a mesma carga elétrica $q$ (por exemplo, cátions monovalentes com $q = +e$) e possuem a mesma velocidade $v$, o raio de deflexão $R$ torna-se estritamente proporcional à massa atômica $m$ de cada espécie. Isótopos mais massivos (como o Urânio-238 ou o Carbono-14) descrevem semicírculos de raio maior do que isótopos mais leves (como o Urânio-235 ou o Carbono-12), atingindo pontos fisicamente separados no detector (Tipler; Mosca, 2019, p. 834).

#### C) O Ciclotron de Ernest Lawrence
Inventado em 1932 pelo físico norte-americano Ernest Lawrence (feito que lhe rendeu o Prêmio Nobel de Física em 1939), o ciclotron foi o primeiro acelerador circular de partículas de grande sucesso histórico (Nussenzveig, 2015, p. 130).

Antes do ciclotron, a aceleração de partículas dependia de aceleradores eletrostáticos lineares, que exigiam tensões elétricas gigantescas de milhões de volts para conferir alta energia cinética às partículas, esbarrando em severos limites de isolamento elétrico. O ciclotron superou essa barreira através do reaproveitamento cíclico de tensões elétricas moderadas:
- O dispositivo é composto por duas câmaras ocas metálicas semicilíndricas em formato de letra 'D', comumente chamadas de **"Dês"** ($D_1$ e $D_2$), mantidas sob vácuo e imersas em um campo magnético uniforme $\vec{B}$ perpendicular às suas bases planas.
- Entre as faces retilíneas dos dois Dês existe uma pequena fenda onde atua um campo elétrico oscilante $\vec{E}$, gerado por uma fonte de radiofrequência de corrente alternada.
- No interior oco de cada "Dê", o campo elétrico é nulo por blindagem eletrostática (comportamento de Gaiola de Faraday). Assim, quando os íons estão dentro de um Dê, atuam apenas as linhas do campo magnético $\vec{B}$, encurvando a trajetória em um semicírculo perfeito em Movimento Circular Uniforme.
- O tempo necessário para percorrer o semicírculo de raio $R$ no interior de um Dê é exatamente meio período ciclotrônico:
  $$\Delta t = \frac{T}{2} = \frac{\pi m}{|q| \cdot B}$$
- Como deduzido anteriormente, esse intervalo de tempo $\Delta t$ é rigorosamente constante, independente do raio da órbita e da velocidade da partícula!
- Dessa forma, sincroniza-se a frequência de oscilação da tensão elétrica alternada na fenda com a frequência de ressonância do ciclotron:
  $$f_{\text{ciclotron}} = \frac{|q| \cdot B}{2\pi m}$$
- Cada vez que a partícula emerge na fenda entre os Dês, a polaridade da tensão elétrica inverte-se precisamente no instante exato, acelerando a carga através da diferença de potencial $U$ e aumentando sua energia cinética em $\Delta E_c = |q| \cdot U$.
- Com a nova velocidade superior $v'$, a partícula penetra no Dê oposto descrevendo um semicírculo de raio ligeiramente maior ($R' = mv'/(qB)$), completando-o no mesmo intervalo de tempo $\Delta t$ e retornando à fenda para receber outro impulso acelerador. A partícula espirala do centro para a borda em raios crescentes até ser ejetada tangencialmente com elevadíssima energia cinética final (Sears et al., 2016, p. 226).

---

## Exemplos (Na Prática)

Para consolidar as deduções algébricas e compreender como a teoria de Lorentz se manifesta na resolução de problemas físicos reais, apresentamos três situações-problema detalhadas e resolvidas passo a passo.

### Exemplo 1: Análise Cinemática, Dinâmica e Energética de um Próton em MCU

**Enunciado do Problema:**  
Um próton ($q = +1,6 \times 10^{-19}\text{ C}$, $m = 1,67 \times 10^{-27}\text{ kg}$) é acelerado a partir do repouso por uma diferença de potencial elétrico até atingir a velocidade escalar de $v = 4,0 \times 10^6\text{ m/s}$. Em seguida, o próton penetra horizontalmente em uma câmara de vácuo onde atua um campo magnético uniforme de intensidade $B = 0,50\text{ T}$, cujas linhas de indução apontam perpendicularmente para dentro do plano do papel ($\theta = 90^\circ$). Desprezando efeitos gravitacionais e relativísticos, determine:
1. O módulo da força magnética que atua sobre o próton no interior do campo;
2. A aceleração centrípeta desenvolvida pela partícula;
3. O raio da trajetória circular descrita pelo próton;
4. O período do movimento e a frequência ciclotrônica da órbita;
5. O trabalho mecânico total realizado pela força magnética após o próton completar três voltas completas na câmara e a variação da sua energia cinética.

**Resolução Passo a Passo:**

**Etapa 1: Cálculo da Força Magnética ($F_m$)**  
Como o vetor velocidade é perpendicular ao campo magnético, temos $\theta = 90^\circ$ e $\sin(90^\circ) = 1$. Aplicando a expressão escalar da força magnética:
$$F_m = |q| \cdot v \cdot B \cdot \sin(\theta)$$
Substituindo os valores numéricos fornecidos:
$$F_m = (1,6 \times 10^{-19}\text{ C}) \times (4,0 \times 10^6\text{ m/s}) \times (0,50\text{ T}) \times 1$$
$$F_m = 3,2 \times 10^{-13}\text{ N}$$
Pela Regra da Mão Direita (polegar para a direita acompanhando a velocidade, quatro dedos apontando para dentro do plano acompanhando o campo), a palma da mão direita empurra para cima. Como a carga do próton é positiva ($q > 0$), a força magnética aponta verticalmente para cima no instante de entrada.

**Etapa 2: Determinação da Aceleração Centrípeta ($a_{\text{cp}}$)**  
A força magnética atua como força resultante perpendicular à velocidade, gerando uma aceleração estritamente centrípeta. Pela Segunda Lei de Newton:
$$F_m = m \cdot a_{\text{cp}} \implies a_{\text{cp}} = \frac{F_m}{m}$$
Substituindo os dados:
$$a_{\text{cp}} = \frac{3,2 \times 10^{-13}\text{ N}}{1,67 \times 10^{-27}\text{ kg}} \approx 1,916 \times 10^{14}\text{ m/s}^2$$
A aceleração centrípeta é de aproximadamente $1,92 \times 10^{14}\text{ m/s}^2$.

**Etapa 3: Determinação do Raio da Órbita Circular ($R$)**  
Utilizando a relação entre aceleração centrípeta e velocidade ($a_{\text{cp}} = v^2 / R$) ou a expressão direta do raio ciclotrônico:
$$R = \frac{m \cdot v}{|q| \cdot B}$$
$$R = \frac{(1,67 \times 10^{-27}\text{ kg}) \times (4,0 \times 10^6\text{ m/s})}{(1,6 \times 10^{-19}\text{ C}) \times (0,50\text{ T})}$$
$$R = \frac{6,68 \times 10^{-21}}{8,0 \times 10^{-20}} = 0,0835\text{ m} = 8,35\text{ cm}$$
O raio da trajetória circular descrita pelo próton no campo é de $8,35\text{ cm}$.

**Etapa 4: Cálculo do Período ($T$) e da Frequência ($f$)**  
O período do movimento circular é dado por:
$$T = \frac{2\pi m}{|q| \cdot B}$$
Substituindo $\pi \approx 3,1416$:
$$T = \frac{2 \times 3,1416 \times (1,67 \times 10^{-27}\text{ kg})}{(1,6 \times 10^{-19}\text{ C}) \times (0,50\text{ T})} = \frac{1,0493 \times 10^{-26}}{8,0 \times 10^{-20}} \approx 1,31 \times 10^{-7}\text{ s}$$
A frequência de rotação ciclotrônica ($f$) é o inverso do período:
$$f = \frac{1}{T} = \frac{1}{1,31 \times 10^{-7}\text{ s}} \approx 7,63 \times 10^6\text{ Hz} = 7,63\text{ MHz}$$
O próton executa mais de 7,6 milhões de rotações a cada segundo.

**Etapa 5: Análise Energética e Trabalho Mecânico**  
Em qualquer ponto da trajetória curvilínea, o vetor força magnética $\vec{F}_m$ é estritamente perpendicular ao vetor deslocamento elementar tangencial $\Delta \vec{r}$ ($\cos(90^\circ) = 0$). Consequentemente:
$$W_{\text{mag}} = 0\text{ J}$$
O trabalho mecânico realizado pela força magnética ao longo de qualquer número de voltas (incluindo três voltas completas) é rigorosamente zero. Pelo Teorema da Energia Cinética, $\Delta E_c = W_{\text{mag}} = 0\text{ J}$. A velocidade escalar permanece exatamente $4,0 \times 10^6\text{ m/s}$ e a energia cinética permanece rigorosamente conservada.

---

### Exemplo 2: Separação Isotópica de Lítio em Espectrômetro de Massa

**Enunciado do Problema:**  
Um feixe contendo uma mistura ionizada dos isótopos de Lítio-6 ($^{6}\text{Li}^+$) e Lítio-7 ($^{7}\text{Li}^+$), ambos com carga elementar $q = +1,6 \times 10^{-19}\text{ C}$, é introduzido em um seletor de velocidades de Wien onde o campo elétrico mede $E = 1,2 \times 10^5\text{ V/m}$ e o campo magnético mede $B = 0,30\text{ T}$.  
As massas atômicas dos isótopos são dadas por:
- Massa do $^{6}\text{Li}^+$: $m_6 = 6,0 \times 1,66 \times 10^{-27}\text{ kg} = 9,96 \times 10^{-27}\text{ kg}$;
- Massa do $^{7}\text{Li}^+$: $m_7 = 7,0 \times 1,66 \times 10^{-27}\text{ kg} = 1,162 \times 10^{-26}\text{ kg}$.  
Ao saírem da fenda do seletor, os íons entram perpendicularmente em uma câmara de deflexão mantida sob campo magnético uniforme $B' = 0,40\text{ T}$. Determine:
1. A velocidade dos íons que conseguem emergir da fenda do seletor de velocidades;
2. O raio da trajetória semicircular descrita por cada isótopo na câmara de deflexão;
3. A distância linear $\Delta x$ que separará os dois picos de impacto na placa detectora posicionada no diâmetro das trajetórias.

**Resolução Passo a Passo:**

**Etapa 1: Velocidade de Seleção no Filtro de Wien**  
Para que os íons atravessem o seletor em linha reta, a força elétrica deve equilibrar a força magnética ($|q| E = |q| v B$). Portanto:
$$v = \frac{E}{B} = \frac{1,2 \times 10^5\text{ V/m}}{0,30\text{ T}} = 4,0 \times 10^5\text{ m/s}$$
Todos os íons que penetram na câmara de deflexão possuem rigorosamente a mesma velocidade escalar de $4,0 \times 10^5\text{ m/s}$.

**Etapa 2: Cálculo dos Raios das Trajetórias Semicirculares**  
Na câmara de deflexão com campo $B' = 0,40\text{ T}$, aplicamos a equação do raio ciclotrônico $R = \frac{m v}{q B'}$ para cada espécie isotópica:
- Para o isótopo de Lítio-6 ($^{6}\text{Li}^+$):
$$R_6 = \frac{m_6 \cdot v}{q \cdot B'} = \frac{(9,96 \times 10^{-27}\text{ kg}) \times (4,0 \times 10^5\text{ m/s})}{(1,6 \times 10^{-19}\text{ C}) \times (0,40\text{ T})}$$
$$R_6 = \frac{3,984 \times 10^{-21}}{6,4 \times 10^{-20}} = 0,06225\text{ m} = 6,225\text{ cm}$$

- Para o isótopo de Lítio-7 ($^{7}\text{Li}^+$):
$$R_7 = \frac{m_7 \cdot v}{q \cdot B'} = \frac{(1,162 \times 10^{-26}\text{ kg}) \times (4,0 \times 10^5\text{ m/s})}{(1,6 \times 10^{-19}\text{ C}) \times (0,40\text{ T})}$$
$$R_7 = \frac{4,648 \times 10^{-21}}{6,4 \times 10^{-20}} = 0,072625\text{ m} = 7,2625\text{ cm}$$

**Etapa 3: Cálculo da Separação Espacial na Placa ($\Delta x$)**  
Os íons executam meia-volta ($180^\circ$) e colidem com o plano detector. A posição de colisão a partir da fenda de entrada é igual ao diâmetro de cada órbita circular ($x = 2R$). A distância linear entre as marcas deixadas pelos dois isótopos é dada pela diferença entre seus diâmetros:
$$\Delta x = 2R_7 - 2R_6 = 2(R_7 - R_6)$$
$$\Delta x = 2 \times (7,2625\text{ cm} - 6,225\text{ cm}) = 2 \times (1,0375\text{ cm}) = 2,075\text{ cm}$$
Os dois isótopos colidem na placa detectora separados por uma distância nítida de aproximadamente $2,08\text{ cm}$, permitindo sua quantificação analítica e separação física com precisão absoluta.

---

### Exemplo 3: Movimento Helicoidal Uniforme de um Elétron em Ângulo Oblíquo

**Enunciado do Problema:**  
Um elétron ($q = -1,6 \times 10^{-19}\text{ C}$, $m = 9,11 \times 10^{-31}\text{ kg}$) é injetado com velocidade de módulo $v = 2,0 \times 10^6\text{ m/s}$ em uma região de campo magnético uniforme de módulo $B = 5,0 \times 10^{-4}\text{ T}$ orientado ao longo do eixo horizontal positivo $+x$. O vetor velocidade inicial do elétron forma um ângulo de $\theta = 60^\circ$ com a direção do eixo $+x$. Adotando $\cos(60^\circ) = 0,50$ e $\sin(60^\circ) \approx 0,866$, determine:
1. As componentes paralela ($v_\parallel$) e perpendicular ($v_\perp$) da velocidade do elétron em relação ao campo magnético;
2. O raio da trajetória helicoidal descrita pela partícula;
3. O período de rotação do movimento;
4. O passo da hélice cilíndrica percorrida pelo elétron ao longo do eixo $+x$;
5. O sentido do desvio inicial sofrido pelo elétron segundo a Regra da Mão Direita.

**Resolução Passo a Passo:**

**Etapa 1: Decomposição das Componentes da Velocidade**  
Decompomos trigonometricamente a velocidade vetorial nas direções axial (paralela a $\vec{B}$) e transversal (perpendicular a $\vec{B}$):
$$v_\parallel = v \cdot \cos(60^\circ) = (2,0 \times 10^6\text{ m/s}) \times 0,50 = 1,0 \times 10^6\text{ m/s}$$
$$v_\perp = v \cdot \sin(60^\circ) = (2,0 \times 10^6\text{ m/s}) \times 0,866 = 1,732 \times 10^6\text{ m/s}$$

**Etapa 2: Cálculo do Raio da Hélice ($R$)**  
O raio do círculo transversal é determinado exclusivamente pela componente de velocidade perpendicular $v_\perp$:
$$R = \frac{m \cdot v_\perp}{|q| \cdot B}$$
$$R = \frac{(9,11 \times 10^{-31}\text{ kg}) \times (1,732 \times 10^6\text{ m/s})}{(1,6 \times 10^{-19}\text{ C}) \times (5,0 \times 10^{-4}\text{ T})}$$
$$R = \frac{1,5778 \times 10^{-24}}{8,0 \times 10^{-23}} \approx 0,01972\text{ m} \approx 1,97\text{ cm}$$
O raio da espiral helicoidal é de aproximadamente $1,97\text{ cm}$.

**Etapa 3: Cálculo do Período de Rotação ($T$)**  
O tempo para executar uma revolução angular completa de $360^\circ$ em torno da linha de indução é:
$$T = \frac{2\pi m}{|q| \cdot B} = \frac{2 \times 3,1416 \times (9,11 \times 10^{-31}\text{ kg})}{(1,6 \times 10^{-19}\text{ C}) \times (5,0 \times 10^{-4}\text{ T})}$$
$$T = \frac{5,724 \times 10^{-30}}{8,0 \times 10^{-23}} \approx 7,155 \times 10^{-8}\text{ s}$$
O período de rotação é de aproximadamente $7,16 \times 10^{-8}\text{ segundos}$ ($71,6\text{ nanossegundos}$).

**Etapa 4: Determinação do Passo da Hélice ($p$)**  
O passo da hélice corresponde ao deslocamento linear longitudinal efetuado ao longo do eixo $+x$ (em regime de MRU com velocidade $v_\parallel$) durante o intervalo de um período completo ($T$):
$$p = v_\parallel \cdot T$$
$$p = (1,0 \times 10^6\text{ m/s}) \times (7,155 \times 10^{-8}\text{ s}) \approx 7,155 \times 10^{-2}\text{ m} \approx 7,16\text{ cm}$$
A cada volta que o elétron completa ao redor da linha de campo magnético, ele avança longitudinalmente $7,16\text{ centímetros}$ para a frente ao longo do eixo do campo.

**Etapa 5: Análise do Sentido pela Regra da Mão Direita**  
Se o elétron fosse uma carga positiva, ao orientar o polegar da mão direita com a componente transversal de $\vec{v}$ e os quatro dedos na direção do campo $\vec{B}$, a força apontaria no sentido que sai da palma da mão. Contudo, como o elétron possui carga negativa ($q < 0$), a força magnética atua no sentido oposto, emergindo pelas costas (dorso) da mão direita. Essa deflexão força o elétron a orbitar a linha de indução em sentido anti-horário quando observado ao longo do vetor campo magnético.

---

## Erros Comuns

| Padrão de Erro | Explicação | Raciocínio Corretivo |
|---|---|---|
| Esquecer de inverter o sentido da força para cargas com sinal negativo na Regra da Mão Direita. | Muitos estudantes aplicam a regra da mão direita perfeitamente, mas usam a palma da mão para elétrons e íons negativos, obtendo sentido oposto ao real. | Para cargas positivas ($q > 0$), a força sai da palma da mão direita; para cargas negativas ($q < 0$), a força sai obrigatoriamente do dorso (costas) da mão direita, invertendo o sentido vetorial. |
| Supor que a força magnética realiza trabalho e altera o módulo da velocidade da partícula. | A analogia apressada com o campo elétrico (onde a força realiza trabalho $\tau = qU$ e acelera a partícula) leva o estudante a achar que o campo magnético também aumenta a velocidade escalar. | A força magnética é a todo instante perpendicular ao vetor velocidade instantânea ($\vec{F}_m \perp \vec{v}$). Sendo o ângulo entre força e deslocamento de $90^\circ$, o trabalho é rigorosamente nulo ($W_{\text{mag}} = 0$) e a velocidade escalar permanece constante. |
| Acreditar que a frequência ciclotrônica e o período dependem da velocidade ou do raio da órbita. | A intuição mecânica do cotidiano sugere que órbitas maiores demorariam mais tempo para serem percorridas pelo corpo em movimento. | No MCU magnético, o raio cresce de forma diretamente proporcional à velocidade ($R \propto v$). Logo, ao dobrar a velocidade, o comprimento da volta dobra na mesma proporção, mantendo o período $T = \frac{2\pi m}{|q|B}$ rigorosamente constante. |
| Confundir a trajetória circular magnética com a trajetória parabólica eletrostática. | Estudantes costumam misturar o lançamento oblíquo em campo elétrico uniforme com o lançamento em campo magnético uniforme, desenhando parábolas no magnetismo. | Em um campo elétrico uniforme $\vec{E}$, a força elétrica é constante em módulo, direção e sentido, gerando uma trajetória parabólica (análoga ao lançamento de projéteis gravitacional). Em um campo magnético uniforme $\vec{B}$, a força muda de direção a cada instante acompanhando a velocidade, gerando uma circunferência (se $\theta = 90^\circ$) ou uma hélice cilíndrica (se $\theta$ for oblíquo). |

---

## Conexões Interdisciplinares

A compreensão da força magnética sobre cargas elétricas móveis transcende os limites formais da mecânica física pura e fundamenta avanços cruciais em múltiplas áreas da ciência contemporânea e da tecnologia aplicada:

### Medicina Nuclear e Oncologia: Diagnóstico por PET-Scan
Na medicina diagnóstica avançada, o exame de Tomografia por Emissão de Pósitrons (PET/CT) baseia-se diretamente na síntese de radiofármacos de meia-vida ultracurta, com destaque para a Fluorodesoxiglicose marcada com Flúor-18 ($^{18}\text{F}$-FDG), cuja meia-vida radioativa é de apenas 110 minutos. Devido ao decaimento rápido do isótopo, ele não pode ser transportado por longas distâncias interestaduais e deve ser sintetizado *in loco* em ciclotrons hospitalares compactos. O ciclotron utiliza o princípio de Lawrence para acelerar feixes de prótons até energias da ordem de $18\text{ MeV}$, bombardeando um alvo enriquecido de Água-18 ($^{18}\text{O}$) para induzir a reação nuclear transmutativa $^{18}\text{O}(p,n)^{18}\text{F}$. O radiofármaco é então administrado ao paciente; células com metabolismo glicolítico acelerado (como tumores oncológicos malignos) absorvem vorazmente a molécula marcada, permitindo sua localização tomográfica tridimensional de alta resolução espacial.

### Astrofísica e Geofísica Espacial: Cinturões de Van Allen e Auroras Polares
A interação do vento solar — um fluxo contínuo de plasma composto por elétrons e prótons ejetados em alta velocidade pela coroa solar — com o campo geomagnético dipolar da Terra exemplifica em escala planetária o Movimento Helicoidal Uniforme e o fenômeno de confinamento magnético. Ao penetrarem na magnetosfera terrestre formando um ângulo oblíquo com as linhas de indução magnética, as partículas eletrizadas realizam trajetórias helicoidais que se enrolam em torno das linhas de campo. Como a intensidade do campo magnético da Terra aumenta drasticamente nas proximidades dos polos geomagnéticos (onde as linhas convergem), o gradiente de campo exerce uma força restauradora longitudinal que desacelera a componente paralela da velocidade até invertê-la, originando o fenômeno conhecido como **espelhamento magnético**. Esse mecanismo aprisiona bilhões de partículas de alta energia em regiões toroidais ao redor do planeta denominadas **Cinturões de Radiação de Van Allen**. Quando tempestades solares intensas injetam partículas com energias suficientes para vencer o ponto de espelhamento, essas partículas precipitam-se pelas cúspides polares na alta atmosfera terrestre, colidindo contra átomos de oxigênio e moléculas de nitrogênio. A excitação e subsequente desexcitação desses gases emite fótons luminosos que colorem o céu noturno setentrional e meridional, originando as fascinantes **Auroras Boreais e Austrais**.

### Engenharia Nuclear e Energia Sustentável: Confinamento em Reatores Tokamak
A busca pela fusão nuclear termonuclear controlada — o processo estelar que gera a energia do Sol fundindo isótopos de hidrogênio (deutério e trítio) para gerar hélio e liberar energia limpa em larga escala — exige manter um plasma a temperaturas superiores a 150 milhões de graus Celsius. Nenhum material sólido na Terra suportaria o contato térmico direto com essa matéria superaquecida. A solução da engenharia de ponta repousa na geometria da Força de Lorentz: através de reatores toroidais do tipo **Tokamak**, campos magnéticos helicoidais gigantescos gerados por bobinas supercondutoras forçam os íons e elétrons do plasma a descreverem trajetórias helicoidais confinadas em um anel magnético no vácuo ("garrafa magnética"), mantendo o plasma em levitação sem tocar as paredes da câmara de confinamento.

### Química Analítica e Geocronologia: Espectrometria de Massa
Na química ambiental, na toxicologia forense e na datação geológica, a espectrometria de massa por razão isotópica acoplada a plasma induzido (ICP-MS) permite detectar traços infinitesimais de poluentes ou medir razões isotópicas fundamentais (como a razão Carbono-14/Carbono-12 para datação de fósseis arqueológicos ou a razão Chumbo/Urânio para determinar a idade de formação de rochas magmáticas na Terra). A separação física baseia-se diretamente na sensibilidade do raio ciclotrônico $R = \frac{mv}{|q|B}$ à massa atômica de cada elemento, separando isótopos que diferem por uma única unidade de massa atômica.

---

## Resumo para Revisão

- **Condições para Existência de Força Magnética:** Uma carga elétrica puntiforme só experimenta força magnética se possuir carga líquida não nula ($q \neq 0$), velocidade não nula ($v > 0$) e direção de lançamento não paralela às linhas de indução ($\theta \neq 0^\circ$ e $\theta \neq 180^\circ$).
- **Equação Fundamental da Força Magnética:** $F_m = |q| \cdot v \cdot B \cdot \sin(\theta)$, expressa em Newtons ($\text{N}$) no SI, onde $1\text{ T} = 1\text{ N}/(\text{C} \cdot \text{m/s}) = 1\text{ N}/(\text{A} \cdot \text{m})$.
- **Direção e Sentido (Regra do Tapa):** O vetor $\vec{F}_m$ é simultaneamente ortogonal a $\vec{v}$ e a $\vec{B}$. Com o polegar da mão direita em $\vec{v}$ e os quatro dedos em $\vec{B}$, a força sai da palma da mão para cargas positivas ($q > 0$) e sai do dorso (costas) da mão para cargas negativas ($q < 0$).
- **Trabalho Nulo e Conservação da Velocidade Escalar:** Sendo $\vec{F}_m \perp \vec{v}$ a todo instante, temos $\alpha = 90^\circ$ e $W_{\text{mag}} = 0\text{ J}$. A força magnética nunca altera o módulo da velocidade (rapidez) nem a energia cinética da partícula; ela atua como força centrípeta pura alterando apenas a direção do vetor velocidade.
- **Caso 1 ($\theta = 0^\circ$ ou $180^\circ$):** $F_m = 0$. A partícula executa Movimento Retilíneo Uniforme (MRU) paralelo ou antiparalelo às linhas de campo.
- **Caso 2 ($\theta = 90^\circ$):** Força máxima $F_m = |q|vB$. A partícula executa Movimento Circular Uniforme (MCU) com:
  - Raio ciclotrônico: $R = \frac{m \cdot v}{|q| \cdot B}$
  - Período orbital: $T = \frac{2\pi m}{|q| \cdot B}$ (independente da velocidade $v$ e do raio $R$)
  - Frequência ciclotrônica: $f = \frac{|q| \cdot B}{2\pi m}$
- **Caso 3 ($\theta$ oblíquo):** Decomposição em $v_\parallel = v \cos(\theta)$ e $v_\perp = v \sin(\theta)$. A partícula executa Movimento Helicoidal Uniforme (MHU), combinando MRU axial com MCU transversal:
  - Raio da hélice: $R = \frac{m \cdot v \cdot \sin(\theta)}{|q| \cdot B}$
  - Passo da hélice: $p = v_\parallel \cdot T = \frac{2\pi m v \cos(\theta)}{|q| \cdot B}$
- **Aplicações Tecnológicas:**
  - *Seletor de velocidades de Wien:* Campos cruzados ($\vec{E} \perp \vec{B}$) filtram partículas que satisfazem $v = E/B$, independente da massa e da carga.
  - *Espectrômetro de massa:* Câmara de deflexão magnética curva íons em semicírculos com $R = \frac{mv}{|q|B'}$, separando isótopos de acordo com a massa atômica.
  - *Ciclotron:* Acelerador circular de partículas com eletrodos em formato de "D", onde a tensão elétrica oscila com a frequência ciclotrônica constante $f = \frac{|q|B}{2\pi m}$, acelerando íons a cada passagem pela fenda.
- [Próximo Objeto do Currículo: Força Magnética sobre Condutores Retilíneos e Espiras: Lei de Laplace](fis3-c14-obj2-forca-condutores.md)

*(Nota de Integração: Usado para respostas curtas e futuras sessões de revisão no app)*

---

## Referências

- ALVARENGA, Beatriz; MÁXIMO, Antônio. **Física: Volume 3 - Eletromagnetismo e Física Moderna**. 2. ed. São Paulo: Scipione, 2018.
- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular**: Educação é a Base. Brasília: MEC/SEB, 2018.
- HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. **Fundamentos de Física: Eletromagnetismo**. 10. ed. Rio de Janeiro: LTC, 2016. v. 3.
- NUSSENZVEIG, Herch Moysés. **Curso de Física Básica: Eletromagnetismo**. 2. ed. São Paulo: Edgard Blücher, 2015. v. 3.
- RAMALHO JÚNIOR, Francisco; FERRARO, Nicolau Gilberto; TOLEDO, Paulo Antônio de. **Os Fundamentos da Física: Eletricidade e Física Moderna**. 11. ed. São Paulo: Moderna, 2014. v. 3.
- SEARS, Francis Weston; ZEMANSKY, Mark Waldo; YOUNG, Hugh D.; FREEDMAN, Roger A. **Física III: Eletromagnetismo**. 14. ed. São Paulo: Pearson Education do Brasil, 2016.
- TIPLER, Paul A.; MOSCA, Gene. **Física para Cientistas e Engenheiros: Eletricidade e Magnetismo, Óptica**. 6. ed. Rio de Janeiro: LTC, 2019. v. 2.

---

> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`fis3-c14-obj1-forca-cargas-moveis-exercicios.md`) utilizando a skill **Exercise Creator**.

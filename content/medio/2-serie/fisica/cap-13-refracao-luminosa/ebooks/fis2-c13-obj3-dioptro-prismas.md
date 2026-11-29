---
série: "2ª Série EM"
disciplina: "Física"
unidade_temática: "Óptica Geométrica"
objeto_de_conhecimento: "Dioptro Plano, Lâminas de Faces Paralelas e Prismas Ópticos"
habilidades: "EM13CNT301, EM13CNT302"
pré-requisitos: "Leis da refração luminosa (Lei de Snell-Descartes), índice de refração absoluto e relativo, reflexão total e ângulo limite, geometria euclidiana elementar e trigonometria no triângulo retângulo (aproximações de pequenos ângulos)."
nível_dificuldade: "Avançado"
tempo_estimado_de_leitura: "45 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["dioptro plano", "profundidade aparente", "aproximação paraxial", "lâmina de faces paralelas", "desvio lateral", "prisma óptico", "ângulo de refringência", "desvio angular", "desvio mínimo", "dispersão cromática"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC); Tratados clássicos de Física Geral e Ensino Médio (Halliday, Resnick & Walker; Tipler & Mosca; Nussenzveig; Young & Freedman; Hecht; Alvarenga & Máximo)."
---

# Dioptro Plano, Lâminas de Faces Paralelas e Prismas Ópticos

## Conceitos

A propagação da luz através de fronteiras que separam meios homogêneos, isotrópicos e transparentes com diferentes propriedades eletromagnéticas constitui um dos temas mais férteis e aplicados da Óptica Geométrica (HECHT, 2017, p. 175). Quando uma onda luminosa atinge a interface entre dois meios dielétricos, a descontinuidade na velocidade de fase da onda provoca a alteração na direção de propagação dos raios luminosos, fenômeno governado rigorosamente pela Lei de Snell-Descartes (YOUNG; FREEDMAN, 2016, p. 138).

Conforme preconizado nas diretrizes da Base Nacional Comum Curricular para a área de Ciências da Natureza no Ensino Médio (BRASIL, 2018, p. 553), o estudante deve ser capaz de analisar, modelar e prever fenômenos ópticos a partir de princípios fundamentais de conservação e geometria espacial, aplicando modelos científicos à compreensão de instrumentos ópticos modernos e fenômenos cotidianos.

Neste e-book, expandimos a análise pontual da refração isolada para três sistemas geométricos essenciais: o dioptro plano, a lâmina de faces paralelas e os prismas ópticos. A modelagem analítica desses sistemas exige o domínio das leis da refração, da geometria euclidiana e da trigonometria plana elementar, sem a necessidade de cálculo diferencial, utilizando aproximações paraxiais fundamentadas em pequenos ângulos para deduzir equações de altíssimo valor preditivo.

---

### 1. O Dioptro Plano e a Natureza da Imagem Aparente

Define-se como dioptro qualquer conjunto formado por dois meios homogêneos e transparentes separados por uma superfície geométrica regular (ALVARENGA; MÁXIMO, 2018, p. 235). Quando essa superfície separadora é perfeitamente plana, o sistema recebe a denominação de dioptro plano. Exemplos corriqueiros incluem a superfície livre da água em uma piscina em repouso em contato com a atmosfera ou a fronteira plana de um bloco maciço de vidro exposto ao ar circundante.

Considere um ponto material luminoso ou iluminado $P$, situado no interior de um meio 1 cujo índice de refração absoluto é $n_1$. Um observador encontra-se posicionado em um meio 2 de índice de refração absoluto $n_2$. Deseja-se determinar a posição espacial da imagem conjugada $P'$ desse objeto pelo dioptro plano.

#### 1.1 O Caráter Não-Estigmático Rigoroso do Dioptro Plano

Um sistema óptico diz-se rigorosamente estigmático quando a todos os raios luminosos divergentes que partem de um único ponto objeto corresponde um feixe de raios refratados (ou seus prolongamentos retilíneos) que convergem exatamente para um único ponto imagem (NUSSENZVEIG, 2014, p. 95).

Para o dioptro plano genérico, essa propriedade não é estritamente satisfeita. Analisemos geometricamente o traçado de raios:

1. Um raio que parte de $P$ incidindo perpendicularmente à interface plana atinge a superfície sob ângulo de incidência $i = 0^\circ$. Pela Lei de Snell-Descartes, $n_1 \operatorname{sen}(0^\circ) = n_2 \operatorname{sen}(r)$, donde resulta $r = 0^\circ$. Este raio atravessa a fronteira sem sofrer desvio em sua direção original, propagando-se sobre a reta normal à superfície que passa pelo ponto $P$.
2. Um segundo raio emitido por $P$ atinge a interface a uma distância transversal $x$ do pé da normal sob um ângulo de incidência $i_a > 0^\circ$. Ao passar para o meio 2, ele refrata sob um ângulo $r_a$, tal que:
   $$n_1 \operatorname{sen} i_a = n_2 \operatorname{sen} r_a$$
   O prolongamento retilíneo desse raio refratado intercepta a reta normal original em um ponto $P'_a$.
3. Um terceiro raio emitido por $P$, atingindo a interface a uma distância maior com ângulo de incidência $i_b > i_a$, refrata com ângulo $r_b > r_a$. O prolongamento deste terceiro raio intercepta a reta normal em outro ponto $P'_b \ne P'_a$.

Como os prolongamentos dos raios refratados interceptam a reta normal em pontos distintos conforme o ângulo de incidência varia, o dioptro plano não produz uma imagem pontual perfeita para feixes de abertura ampla (TIPLER; MOSCA, 2019, p. 348). O envelope contínuo das interseções de raios vizinhos refratados forma uma superfície curva no espaço denominada cáustica de refração.

#### 1.2 A Aproximação Paraxial (Condições de Gauss para o Dioptro Plano)

A despeito da ausência de estigmatismo rigoroso, a visão humana ou os instrumentos ópticos operam recebendo feixes cônicos de abertura extremamente estreita, limitados pelo diâmetro diminuto da pupila do olho humano (cerca de $2\text{ mm}$ a $4\text{ mm}$ sob boa iluminação) ou pelas aberturas de diafragma de câmeras (HECHT, 2017, p. 177).

Quando o observador visualiza o objeto sob incidência quase normal, os raios luminosos que penetram no olho incidem sob ângulos infinitesimais em relação à normal da superfície. Esse regime de observação é denominado regime paraxial.

Sob pequenos ângulos de incidência e refração expressos em radianos ($i \ll 1\text{ rad}$ e $r \ll 1\text{ rad}$, tipicamente menores que $10^\circ \approx 0{,}175\text{ rad}$), a trigonometria elementar estabelece que:
$$\operatorname{sen} \theta \approx \operatorname{tg} \theta \approx \theta$$
$$\cos \theta \approx 1$$

Nessas condições, todos os raios luminosos captados pelo sistema óptico parecem convergir para uma mesma posição virtual com desvio insignificante, garantindo o estigmatismo prático ou estigmatismo de Gauss (HALLIDAY; RESNICK; WALKER, 2016, p. 132).

---

### 2. Dedução Geométrica da Equação Fundamental do Dioptro Plano

Deduza-se agora a relação matemática que correlaciona a posição real do objeto à posição aparente da sua imagem sob a aproximação paraxial.

Seja a interface plana horizontal separando o meio do objeto (índice $n_{\text{objeto}}$) do meio do observador (índice $n_{\text{observador}}$).
- Seja $O$ o ponto da interface situado no pé da perpendicular traçada a partir do ponto objeto $P$. A distância real do objeto à superfície dióptrica é $p = OP$.
- Considere um raio que parte de $P$ e atinge a interface no ponto $I$, a uma distância linear $x = OI$ do pé da normal.
- O ângulo formado pelo raio incidente $PI$ com a reta normal à interface no ponto $I$ é o ângulo de incidência $i$.
- Pela geometria de retas paralelas cortadas por uma secante, no triângulo retângulo $\Delta POI$, o ângulo agudo no vértice $P$ é exatamente $i$. Portanto:
  $$\operatorname{tg} i = \frac{OI}{OP} = \frac{x}{p}$$
- O raio refratado emerge no meio do observador formando com a normal no ponto $I$ o ângulo de refração $r$.
- O prolongamento retilíneo do raio refratado penetra de volta no meio do objeto e intercepta a reta normal vertical no ponto imagem aparente $P'$.
- A distância aparente da imagem à superfície dióptrica é $p' = OP'$.
- No triângulo retângulo $\Delta P'OI$, o ângulo agudo no vértice $P'$ é igual ao ângulo de refração $r$. Logo:
  $$\operatorname{tg} r = \frac{OI}{OP'} = \frac{x}{p'}$$

Isolando a distância transversal de incidência $x$ em ambas as expressões trigonométricas:
$$x = p \cdot \operatorname{tg} i$$
$$x = p' \cdot \operatorname{tg} r$$

Igualando as duas relações:
$$p' \cdot \operatorname{tg} r = p \cdot \operatorname{tg} i \implies \frac{p'}{p} = \frac{\operatorname{tg} i}{\operatorname{tg} r}$$

Esta é a relação trigonométrica exata válida para qualquer ângulo. Aplicando agora a hipótese física paraxial de incidência quase normal ($i \to 0$ e $r \to 0$), as tangentes dos ângulos coincidem com seus respectivos senos:
$$\operatorname{tg} i \approx \operatorname{sen} i \quad \text{e} \quad \operatorname{tg} r \approx \operatorname{sen} r$$

Substituindo essa equivalência na razão entre as distâncias:
$$\frac{p'}{p} \approx \frac{\operatorname{sen} i}{\operatorname{sen} r}$$

Recorremos à Segunda Lei da Refração (Lei de Snell-Descartes) aplicada na interface:
$$n_{\text{objeto}} \cdot \operatorname{sen} i = n_{\text{observador}} \cdot \operatorname{sen} r \implies \frac{\operatorname{sen} i}{\operatorname{sen} r} = \frac{n_{\text{observador}}}{n_{\text{objeto}}}$$

Substituindo a razão dos senos pela razão dos índices de refração absolutos, obtém-se a Equação Fundamental do Dioptro Plano Paraxial (NUSSENZVEIG, 2014, p. 98):

$$\frac{p'}{p} = \frac{n_{\text{observador}}}{n_{\text{objeto}}} \iff p' = p \cdot \frac{n_{\text{observador}}}{n_{\text{objeto}}}$$

#### 2.1 Análise Fenomenológica dos Casos Físicos

A equação paraxial evidencia de forma cristalina as duas situações práticas de observação:

**Caso A: Objeto em meio mais refringente e observador em meio menos refringente ($n_{\text{objeto}} > n_{\text{observador}}$)**
- É a situação clássica de uma pessoa no ar ($n_{\text{observador}} \approx 1{,}00$) observando uma moeda, peixe ou pedra no fundo de um recipiente com água ($n_{\text{objeto}} \approx 1{,}33$).
- Como $\frac{n_{\text{observador}}}{n_{\text{objeto}}} < 1$, temos:
  $$p' < p$$
- Conclusão física: o objeto aparenta estar mais próximo da superfície do que realmente está. A sensação visual é de uma elevação aparente do fundo.
- A elevação aparente linear longitudinal ($\Delta y$) sofrida pela imagem é dada por:
  $$\Delta y = p - p' = p - p \cdot \frac{n_{\text{observador}}}{n_{\text{objeto}}} = p \left(1 - \frac{n_{\text{observador}}}{n_{\text{objeto}}}\right)$$

**Caso B: Objeto em meio menos refringente e observador em meio mais refringente ($n_{\text{objeto}} < n_{\text{observador}}$)**
- Corresponde a um mergulhador ou peixe sob a água ($n_{\text{observador}} \approx 1{,}33$) observando um pássaro, um helicóptero ou uma pessoa no ar ($n_{\text{objeto}} \approx 1{,}00$).
- Como $\frac{n_{\text{observador}}}{n_{\text{objeto}}} > 1$, temos:
  $$p' > p$$
- Conclusão física: o objeto aparenta estar mais afastado da superfície do que a sua posição física real.
- O afastamento aparente linear longitudinal ($\Delta y$) sofrido pela imagem é dado por:
  $$\Delta y = p' - p = p \cdot \frac{n_{\text{observador}}}{n_{\text{objeto}}} - p = p \left(\frac{n_{\text{observador}}}{n_{\text{objeto}}} - 1\right)$$

É fundamental destacar que a imagem conjugada por um dioptro plano para um objeto real é sempre **virtual** (formada pelos prolongamentos geométricos dos raios luminosos refratados divergentes) e possui a mesma orientação (é **direita**). Além disso, sob a aproximação paraxial, as dimensões transversais perpendiculares à linha de visada não sofrem alteração de escala: o aumento linear transversal é rigorosamente unitário ($A = 1$). A deformação visual percebida em corpos tridimensionais (como um bastão inclinado que parece quebrado ao ser imerso na água) decorre exclusivamente da elevação diferencial em profundidade de cada ponto ao longo do comprimento do objeto.

---

### 3. A Lâmina de Faces Paralelas

Uma lâmina de faces paralelas consiste em um meio transparente, homogêneo e isotrópico de espessura constante $e$ e índice de refração absoluto $n_2$, delimitado por duas superfícies planas rigorosamente paralelas entre si, imerso em um meio circunvizinho de índice de refração $n_1$ (comumente o ar, onde $n_1 = 1{,}00$) (ALVARENGA; MÁXIMO, 2018, p. 238).

Considere um raio de luz monocromático propagando-se no meio 1 que incide sobre a primeira face plana da lâmina (face de entrada) sob um ângulo de incidência $i_1$.

```
                       Normal 1               Normal 2
                          |                      |
      Raio Incidente      |                      |
            \             |                      |
             \ i_1        |                      |
--------------\-----------+----------------------+-------------- Face 1
               \ r_1      |                      |
                \         |                      |    Espessura
       Meio 2    \        |                      |        e
      (Lâmina)    \       |                      |
                   \      |                      |
--------------------\-----+----------------------+-------------- Face 2
                     \ i_2|                      |
                      \   |                      |
                       \  |                  r_2 \   Raio Emergente
                        \ |                       \  (Paralelo ao Incidente)
```

#### 3.1 Conservação Angular da Direção de Propagação

A característica primordial de uma lâmina de faces paralelas imersa em meio simétrico é a ausência total de desvio angular global no raio transmitido. Demonstremos analiticamente esta propriedade:

1. **Primeira Refração (Face 1):** O raio incide com ângulo $i_1$ e penetra na lâmina sob ângulo de refração $r_1$. Pela Lei de Snell-Descartes:
   $$n_1 \operatorname{sen} i_1 = n_2 \operatorname{sen} r_1$$
2. **Propagação Interna e Geometria das Normais:** Como as duas faces da lâmina são geometricamente paralelas, as retas normais $N_1$ e $N_2$ erguidas respectivamente em cada face são necessariamente retas paralelas no espaço. O raio de luz refratado no interior da lâmina funciona como uma linha secante que cruza essas duas normais paralelas. Pelo teorema dos ângulos alternos internos da geometria euclidiana, o ângulo com o qual o raio atinge a segunda face (ângulo de incidência $i_2$) é rigorosamente congruente ao primeiro ângulo de refração:
   $$i_2 = r_1$$
3. **Segunda Refração (Face 2):** Ao emergir de volta para o meio 1, o raio incide sob ângulo $i_2$ e refrata no ângulo de emergência $r_2$. Aplicando a Lei de Snell-Descartes na segunda face:
   $$n_2 \operatorname{sen} i_2 = n_1 \operatorname{sen} r_2$$
4. **Igualdade Angular Global:** Substituindo a identidade geométrica $i_2 = r_1$ na equação da segunda face:
   $$n_2 \operatorname{sen} r_1 = n_1 \operatorname{sen} r_2$$
   Comparando diretamente esta relação com a equação da primeira refração ($n_1 \operatorname{sen} i_1 = n_2 \operatorname{sen} r_1$), temos:
   $$n_1 \operatorname{sen} r_2 = n_1 \operatorname{sen} i_1 \implies \operatorname{sen} r_2 = \operatorname{sen} i_1$$
   Como os ângulos físicos situam-se no primeiro quadrante ($0 \le i_1, r_2 < 90^\circ$):
   $$r_2 = i_1$$

O desvio angular sofrido na primeira refração é $\delta_1 = i_1 - r_1$. O desvio sofrido na segunda refração ao passar para o meio menos refringente é $\delta_2 = r_2 - i_2 = i_1 - r_1$, porém em sentido rotacional oposto ao primeiro desvio. Logo, o desvio angular líquido total sofrido pelo raio é nulo:
$$\delta_{\text{total}} = \delta_1 - \delta_2 = 0$$

Conclui-se que o raio luminoso emergente propaga-se em uma direção rigorosamente paralela à direção do raio incidente original (HECHT, 2017, p. 182).

---

### 4. Dedução Analítica do Desvio Lateral na Lâmina

Embora o raio emergente mantenha o paralelismo com a direção incidente, ele sofre uma translação espacial. O trajeto retilíneo do raio que emerge é deslocado paralelamente em relação ao prolongamento retilíneo ideal do raio incidente que não sofresse refração. Essa distância perpendicular entre as duas trajetórias retilíneas paralelas é denominada desvio lateral ($d$).

Deduza-se algebricamente a expressão do desvio lateral $d$ em função da espessura $e$ da lâmina, do ângulo de incidência $i_1$ e do ângulo de refração interno $r_1$, utilizando unicamente geometria euclidiana elementar e trigonometria plana.

Seja:
- $A$ o ponto de incidência do raio sobre a primeira face;
- $B$ o ponto de emergência do raio na segunda face;
- O segmento retilíneo $AB$ de comprimento $L$ representa a trajetória física percorrida pela luz dentro da lâmina;
- Seja $A'$ a projeção ortogonal do ponto $A$ sobre a segunda face. O segmento $AA'$ é perpendicular a ambas as faces e seu comprimento coincide exatamente com a espessura da lâmina: $AA' = e$;
- No triângulo retângulo $\Delta AA'B$, o ângulo no vértice $A$ é o ângulo de refração interno $r_1$. O cosseno de $r_1$ relaciona o cateto adjacente $e$ à hipotenusa $L$:
  $$\cos r_1 = \frac{AA'}{AB} = \frac{e}{L} \implies L = \frac{e}{\cos r_1}$$

Trace-se agora o prolongamento retilíneo da reta que contém o raio incidente original a partir do ponto $A$. 
- O raio incidente prolongado faz com a normal no ponto $A$ o ângulo $i_1$.
- O raio refratado $AB$ faz com essa mesma normal o ângulo $r_1$.
- Portanto, o ângulo formado entre o prolongamento do raio incidente e o raio refratado $AB$ é a diferença angular $(\alpha = i_1 - r_1)$.
- A partir do ponto de emergência $B$, baixa-se um segmento perpendicular ao prolongamento do raio incidente, interceptando-o no ponto $C$.
- Por definição geométrica, o comprimento do segmento $BC$ é a distância perpendicular entre as duas retas paralelas, ou seja, o desvio lateral $d$.
- No triângulo retângulo $\Delta ACB$, o ângulo no vértice $A$ é $(i_1 - r_1)$, e a hipotenusa é o segmento $AB = L$. O seno deste ângulo expressa o desvio lateral:
  $$\operatorname{sen}(i_1 - r_1) = \frac{BC}{AB} = \frac{d}{L} \implies d = L \cdot \operatorname{sen}(i_1 - r_1)$$

Substituindo a expressão encontrada para o comprimento interno $L = \frac{e}{\cos r_1}$ na equação de $d$, obtém-se a Equação Clássica do Desvio Lateral (TIPLER; MOSCA, 2019, p. 352):

$$d = \frac{e \cdot \operatorname{sen}(i_1 - r_1)}{\cos r_1}$$

Podemos ainda expandir a expressão utilizando a identidade trigonométrica do seno da diferença de dois arcos:
$$\operatorname{sen}(i_1 - r_1) = \operatorname{sen} i_1 \cos r_1 - \cos i_1 \operatorname{sen} r_1$$

Dividindo termo a termo pelo cosseno $\cos r_1$:
$$d = e \left[ \frac{\operatorname{sen} i_1 \cos r_1 - \cos i_1 \operatorname{sen} r_1}{\cos r_1} \right] = e \cdot \operatorname{sen} i_1 \left[ 1 - \frac{\cos i_1 \operatorname{sen} r_1}{\operatorname{sen} i_1 \cos r_1} \right]$$

Pela Lei de Snell ($n_1 \operatorname{sen} i_1 = n_2 \operatorname{sen} r_1$), com o meio externo sendo o ar ($n_1 = 1$ e $n_2 = n$), temos $\frac{\operatorname{sen} r_1}{\operatorname{sen} i_1} = \frac{1}{n}$. Logo:
$$d = e \cdot \operatorname{sen} i_1 \left( 1 - \frac{\cos i_1}{n \cos r_1} \right)$$

#### 4.1 Comportamento nos Casos Limites
1. **Incidência Normal ($i_1 = 0^\circ$):**
   Quando a luz atinge a lâmina perpendicularmente às faces, $r_1 = 0^\circ$. Temos $\operatorname{sen}(0^\circ - 0^\circ) = 0$, resultando em desvio lateral estritamente nulo ($d = 0$). O raio atravessa a lâmina em linha reta contínua.
2. **Incidência Quase Rasante ($i_1 \to 90^\circ$):**
   Conforme o ângulo de incidência aproxima-se do paralelismo com a face, $\operatorname{sen}(90^\circ - r_1) = \cos r_1$. Substituindo na fórmula:
   $$d_{\text{máx}} = \frac{e \cdot \cos r_1}{\cos r_1} = e$$
   O desvio lateral máximo teórico alcançável em uma lâmina de faces paralelas é igual à própria espessura $e$ da lâmina.
3. **Aproximação Paraxial para Pequenos Ângulos ($i_1 \ll 1\text{ rad}$):**
   Para pequenos ângulos, $\cos r_1 \approx 1$, $\operatorname{sen}(i_1 - r_1) \approx i_1 - r_1$, e pela Lei de Snell $r_1 \approx i_1 / n$. O desvio lateral aproxima-se de uma relação linear com o ângulo de incidência:
   $$d \approx e \left(i_1 - \frac{i_1}{n}\right) = e \cdot i_1 \left(1 - \frac{1}{n}\right)$$

---

### 5. Deslocamento Longitudinal Aparente em Lâminas

Quando um observador posicionado no ar contempla um objeto pontual situado atrás de uma lâmina de faces paralelas de espessura $e$ e índice de refração $n$, a lâmina comporta-se opticamente como a associação em série de dois dioptros planos reversos (YOUNG; FREEDMAN, 2016, p. 141).

Na primeira face, o objeto parece afastar-se sob a ótica interna da lâmina; na segunda face, ao passar de volta ao ar, os raios sofrem refração para o meio menos refringente. A conjugação final sob regime paraxial demonstra que o objeto sofre um deslocamento longitudinal aparente ($\Delta x$) na direção da linha de visada em direção ao observador.

A posição aparente final aproxima-se da interface de saída por uma distância dada por:
$$\Delta x = e \left( 1 - \frac{1}{n} \right)$$

Uma placa de vidro espessa colocada sobre o texto de um livro faz com que as letras impressas pareçam flutuar ligeiramente acima da folha de papel. Esse deslocamento depende unicamente da espessura física $e$ e do índice de refração relativo $n$, sendo totalmente independente da distância em que o livro ou o observador se encontram da lâmina.

---

### 6. Prismas Ópticos: Geometria e Elementos Anatômicos

Em Óptica Geométrica, define-se prisma óptico como qualquer bloco sólido transparente e homogêneo delimitado por duas superfícies planas não paralelas que se interceptam ao longo de uma linha reta imaginária denominada aresta do prisma (HECHT, 2017, p. 188). 

Ao contrário da lâmina de faces paralelas, onde as superfícies planas são paralelas entre si e o raio emergente preserva a direção original, o prisma óptico introduz uma deflexão angular líquida sobre a trajetória dos raios luminosos, atuando como o elemento dispersor e desviador por excelência.

```
                         Vértice (Aresta)
                               /\
                              /  \
                             / A  \  Ângulo de Refringência
         Face de Incidência /      \ Face de Emergência
                           /        \
       Raio Incidente     /          \     Raio Emergente
             ------>     /            \     ------->
                        /              \
                       /________________\
                              Base
```

#### 6.1 Anatomia Geométrica do Prisma
- **Faces Refringentes:** As duas superfícies planas polidas através das quais a radiação luminosa penetra e emerge sucessivamente do prisma.
- **Aresta do Prisma:** A reta de interseção geométrica entre os planos definidos pelas duas faces refringentes.
- **Ângulo de Refringência ou Ângulo Apical ($A$):** O ângulo diedro formado entre as duas faces refringentes. É o parâmetro construtivo angular mais importante do dispositivo.
- **Base do Prisma:** A face plana oposta à aresta, habitualmente despolida ou fosca em prismas dispersivos para evitar reflexões parasitas indesejadas.
- **Seção Principal do Prisma:** O plano geométrico perpendicular à aresta do prisma. Na imensa maioria das análises de óptica geométrica, considera-se a incidência contida inteiramente na seção principal, o que garante a coplanaridade de todos os raios incidentes, normais e refratados ao longo de todo o percurso.

---

### 7. Dedução das Leis Angulares Fundamentais do Prisma

Considere um prisma óptico de seção principal triangular de índice de refração absoluto $n_p$, imerso em um meio circundante de índice $n_m$ (sendo convencionalmente o ar, $n_m = 1{,}00$). Suponha $n_p > n_m$.

Um raio de luz monocromático incide sobre a primeira face sob um ângulo de incidência $i_1$ (medido em relação à normal $N_1$ da face 1).

1. **Primeira Refração (Face 1):**
   Ao penetrar no prisma, o raio aproxima-se da normal $N_1$, refratando sob o ângulo $r_1$. Pela Lei de Snell-Descartes:
   $$n_m \operatorname{sen} i_1 = n_p \operatorname{sen} r_1$$
2. **Geometria Interna e a Relação do Ângulo de Refringência ($A$):**
   O raio propaga-se no interior do prisma e atinge a segunda face no ponto $I_2$, formando com a reta normal $N_2$ dessa segunda face um ângulo de incidência interno $i_2$.
   
   Deduza-se a relação fundamental entre o ângulo de refringência $A$ e os ângulos internos $r_1$ e $i_2$ utilizando geometria plana elementar:
   - Considere o quadrilátero formado pelo vértice do prisma $V$, pelo ponto de primeira refração $I_1$, pelo ponto de interseção das duas normais $N$ e pelo ponto de segunda refração $I_2$ (quadrilátero $V I_1 N I_2$).
   - As retas normais $N_1$ e $N_2$ são, por definição, perpendiculares às respectivas faces do prisma. Logo, os ângulos internos desse quadrilátero nos vértices $I_1$ e $I_2$ são retos:
     $$\angle V I_1 N = 90^\circ \quad \text{e} \quad \angle V I_2 N = 90^\circ$$
   - A soma dos ângulos internos de qualquer quadrilátero convexo é igual a $360^\circ$:
     $$\angle I_1 V I_2 + \angle V I_1 N + \angle I_1 N I_2 + \angle V I_2 N = 360^\circ$$
     $$A + 90^\circ + \angle I_1 N I_2 + 90^\circ = 360^\circ \implies A + \angle I_1 N I_2 = 180^\circ$$
   - Considere agora o triângulo formado pelos pontos $I_1$, $N$ e $I_2$ ($\Delta I_1 N I_2$):
     Os ângulos internos da base deste triângulo são precisamente os ângulos formados pelos raios com as normais, isto é, $r_1$ e $i_2$.
     A soma dos ângulos internos de um triângulo euclidiano é $180^\circ$:
     $$r_1 + i_2 + \angle I_1 N I_2 = 180^\circ \implies \angle I_1 N I_2 = 180^\circ - (r_1 + i_2)$$
   - Igualando as duas expressões encontradas para $\angle I_1 N I_2$:
     $$180^\circ - A = 180^\circ - (r_1 + i_2)$$
     Isolando $A$, obtemos a Primeira Lei do Prisma Óptico (NUSSENZVEIG, 2014, p. 102):
     $$A = r_1 + i_2$$

Esta elegante equação estabelece que a soma do ângulo de refração na primeira face com o ângulo de incidência na segunda face depende unicamente da abertura geométrica do prisma, sendo invariante em relação aos índices de refração dos materiais envolvidos.

3. **Segunda Refração (Face 2):**
   Ao atingir a segunda face com ângulo $i_2$, o raio emerge para o meio externo menos refringente afastando-se da normal $N_2$ sob um ângulo de emergência $r_2$ (frequentemente denotado por $i'$). Pela Lei de Snell-Descartes:
   $$n_p \operatorname{sen} i_2 = n_m \operatorname{sen} r_2$$

4. **Dedução do Desvio Angular Total ($\Delta$):**
   O desvio angular total ($\Delta$) sofrido pelo raio luminoso ao atravessar o prisma é o ângulo suplementar formado entre a reta suporte do raio incidente inicial e a reta suporte do raio emergente final.
   - Na primeira refração, o raio desvia-se de sua direção retilínea por um ângulo $\delta_1 = i_1 - r_1$ (inclinando-se em direção à base do prisma).
   - Na segunda refração, ao passar para o meio menos refringente, o raio sofre uma deflexão adicional $\delta_2 = r_2 - i_2$, também orientada no sentido de aproximação da base mais larga do prisma.
   - Pelo teorema do ângulo externo aplicado ao triângulo de interseção dos raios prolongados, o desvio angular total $\Delta$ é a soma dos desvios angulares parciais ocorridos em cada face:
     $$\Delta = \delta_1 + \delta_2 = (i_1 - r_1) + (r_2 - i_2)$$
   - Reagrupando os termos algebricamente:
     $$\Delta = (i_1 + r_2) - (r_1 + i_2)$$
   - Substituindo a Primeira Lei do Prisma ($A = r_1 + i_2$), atinge-se a Segunda Lei do Prisma Óptico:
     $$\Delta = i_1 + r_2 - A$$

---

### 8. Condições de Emergência e Prismas de Reflexão Total

Para que um raio de luz consiga atravessar completamente o prisma e emergir pela segunda face, é imprescindível que não ocorra o fenômeno da reflexão total interna na face 2 (HALLIDAY; RESNICK; WALKER, 2016, p. 134).

Pela teoria da reflexão total, quando a luz tenta passar de um meio mais refringente ($n_p$) para um meio menos refringente ($n_m$), existe um ângulo crítico ou ângulo limite $L$ dado por:
$$\operatorname{sen} L = \frac{n_m}{n_p}$$

Se o raio atinge a segunda face com um ângulo de incidência $i_2$ superior ao ângulo limite ($i_2 > L$), a luz não é refratada: ela sofre reflexão interna total com $100\%$ de rendimento energético na interface de vidro, sendo devolvida para o interior do prisma.

Portanto, a condição matemática necessária e suficiente para que ocorra refração e emergência na segunda face é:
$$i_2 \le L$$

Como $i_2 = A - r_1$, essa condição impõe restrições severas ao ângulo de refringência $A$ do prisma:
- Se um prisma possui um ângulo de refringência $A > 2L$, nenhum raio luminoso, qualquer que seja o seu ângulo de incidência $i_1$ na primeira face, é capaz de emergir pela segunda face. O prisma torna-se opaco por transmissão através das faces diedrais conjugadas.

#### 8.1 Prismas de Reflexão Total (Aplicações em Engenharia)

A reflexão interna total em prismas é explorada com grande vantagem tecnológica na engenharia de instrumentos ópticos de precisão, substituindo espelhos metálicos convencionais (HECHT, 2017, p. 184). Enquanto espelhos de prata ou alumínio oxidam com o tempo e absorvem tipicamente de $4\%$ a $10\%$ da radiação incidente, a reflexão interna total é estritamente isenta de perdas por absorção superficial ($R = 100\%$).

Um dos exemplos mais proeminentes é o **Prisma de Porro** ou prisma isósceles reto ($A = 90^\circ$, com faces perpendiculares de $45^\circ$). Construído com vidro crown comum ($n \approx 1{,}50$ no ar), seu ângulo limite é:
$$L = \operatorname{arcsen}\left(\frac{1}{1{,}50}\right) \approx 41{,}8^\circ$$

Quando a luz incide normalmente sobre a face hipotenusa ($i_1 = 0^\circ$), penetra sem sofrer desvio e atinge as faces laterais com ângulo de incidência de $45^\circ$. Como $45^\circ > 41{,}8^\circ$, a luz sofre reflexão total nas duas faces catetos consecutivas, retornando paralelamente à direção incidente com uma deflexão exata de $180^\circ$. Em binóculos prismáticos modernos, a combinação ortogonal de dois prismas de Porro desinverte a imagem (tornando-a direita e preservando o enantiomorfismo original) e encurta fisicamente o comprimento longitudinal do instrumento por dobrar o caminho óptico da luz.

---

### 9. A Condição de Desvio Mínimo e a Goniometria de Fraunhofer

Se medirmos experimentalmente o desvio angular total $\Delta$ em função do ângulo de incidência $i_1$ para um dado prisma e uma luz de comprimento de onda fixo, constata-se uma curva contínua em formato côncavo que exibe um ponto de mínimo estrito, denominado desvio mínimo ($\Delta_{\text{mín}}$) (TIPLER; MOSCA, 2019, p. 350).

#### 9.1 Dedução da Simetria pelo Princípio de Reversibilidade da Luz

A dedução rigorosa da condição sob a qual o desvio mínimo ocorre prescinde de cálculo diferencial quando recorremos ao Princípio da Reversibilidade dos Raios Luminosos:

1. O Princípio de Reversibilidade dita que a trajetória geométrica percorrida pela luz é rigorosamente independente do sentido de propagação ao longo da linha de fluxo óptico.
2. Suponha que um raio incida na face 1 com ângulo $i_1$ e emerja na face 2 com ângulo $r_2$, sofrendo um determinado desvio angular total $\Delta(i_1)$.
3. Se invertermos o sentido de propagação da luz, fazendo o raio incidir na face 2 com ângulo de incidência igual a $r_2$, ele emergirá obrigatoriamente pela face 1 com ângulo de emergência igual a $i_1$, sofrendo rigorosamente o mesmo desvio angular total $\Delta$.
4. Isso demonstra que a função de desvio $\Delta$ possui sempre dois ângulos de incidência conjugados ($i_1$ e $r_2$) que produzem rigorosamente o mesmo valor de desvio $\Delta$, exceto no ponto extremo de mínimo da curva.
5. Para que o ponto de desvio mínimo $\Delta_{\text{mín}}$ seja único no espaço de configurações físicas, os dois ângulos conjugados de incidência e emergência devem necessariamente coincidir:
   $$i_1 = r_2 = i$$
6. Pela Lei de Snell-Descartes aplicada em ambas as faces simétricas, se os ângulos externos são idênticos ($i_1 = r_2$), os ângulos internos de refração devem ser igualmente congruentes:
   $$r_1 = i_2 = r$$

Sob a condição de desvio mínimo, a trajetória do raio luminoso no interior do prisma é rigorosamente simétrica em relação ao plano bissetor do ângulo de refringência $A$. Para prismas isósceles ou equiláteros, o raio refratado interno propaga-se perfeitamente paralelo à base geométrica do prisma.

#### 9.2 Expressão Analítica do Desvio Mínimo

Aplicando a condição de simetria ($r_1 = i_2 = r$ e $i_1 = r_2 = i$) nas equações fundamentais do prisma:
- Da Primeira Lei do Prisma:
  $$A = r + r = 2r \implies r = \frac{A}{2}$$
- Da Segunda Lei do Prisma:
  $$\Delta_{\text{mín}} = i + i - A = 2i - A \implies 2i = A + \Delta_{\text{mín}} \implies i = \frac{A + \Delta_{\text{mín}}}{2}$$

Substituindo os valores de $i$ e $r$ na Lei de Snell-Descartes para o prisma imerso no ar ($n_{\text{ar}} = 1{,}00$):
$$\operatorname{sen} i = n_p \operatorname{sen} r$$
$$\operatorname{sen}\left(\frac{A + \Delta_{\text{mín}}}{2}\right) = n_p \cdot \operatorname{sen}\left(\frac{A}{2}\right)$$

Isolando o índice de refração $n_p$ do material do prisma, obtém-se a célebre Fórmula do Espectrômetro de Fraunhofer (NUSSENZVEIG, 2014, p. 104):

$$n_p = \frac{\operatorname{sen}\left(\frac{A + \Delta_{\text{mín}}}{2}\right)}{\operatorname{sen}\left(\frac{A}{2}\right)}$$

Esta relação matemática possui valor experimental inestimável em metrologia física e óptica aplicada. Para determinar com precisão de até cinco casas decimais o índice de refração de um vidro, cristal ou líquido transparente confinado em célula prismática, basta medir o ângulo de refringência $A$ e o desvio angular mínimo $\Delta_{\text{mín}}$ utilizando um goniômetro de bancada graduado, sem a necessidade de medir distâncias microscópicas ou tempos de trânsito ultracurtos da luz.

---

### 10. Prismas Delgados (Pequeno Ângulo de Refringência)

Denomina-se prisma delgado ou prisma de pequeno ângulo aquele cujo ângulo de refringência $A$ é diminuto, tipicamente satisfazendo $A \le 10^\circ$ (ALVARENGA; MÁXIMO, 2018, p. 240).

Quando a radiação incide sobre um prisma delgado sob pequenos ângulos de incidência ($i_1 \le 10^\circ$), todos os ângulos envolvidos no fenômeno ($i_1, r_1, i_2, r_2$) são pequenos em relação à unidade em radianos.

Aplicando as aproximações trigonométricas elementares de pequenos ângulos:
$$\operatorname{sen} i_1 \approx i_1, \quad \operatorname{sen} r_1 \approx r_1, \quad \operatorname{sen} i_2 \approx i_2, \quad \operatorname{sen} r_2 \approx r_2$$

As leis da refração simplificam-se em formas lineares:
$$i_1 \approx n \cdot r_1$$
$$r_2 \approx n \cdot i_2$$

Substituindo essas aproximações lineares na equação do desvio angular total:
$$\Delta = i_1 + r_2 - A \approx n \cdot r_1 + n \cdot i_2 - A$$
$$\Delta \approx n (r_1 + i_2) - A$$

Lembrando que pela Primeira Lei do Prisma temos rigorosamente $r_1 + i_2 = A$, substituímos diretamente:
$$\Delta \approx n \cdot A - A$$
$$\Delta \approx (n - 1) A$$

A equação $\Delta \approx (n - 1) A$ expressa o desvio angular em prismas delgados. Para pequenos ângulos de incidência, o desvio angular produzido pelo prisma independe do ângulo de incidência do raio, sendo proporcional exclusivamente ao ângulo de refringência geométrico $A$ e à refringência relativa $(n - 1)$ do material. Esta fórmula é a base dedutiva direta utilizada no estudo de lentes esféricas delgadas na aproximação paraxial de Gauss.

---

### 11. Dispersão Cromática da Luz Branca

Até este ponto, tratamos o índice de refração $n$ como uma constante invariável para um dado material. No entanto, no mundo físico real, o índice de refração absoluto de qualquer meio material transparente varia em função da frequência $f$ (ou comprimento de onda no vácuo $\lambda$) da radiação luminosa que o atravessa (YOUNG; FREEDMAN, 2016, p. 143). Este fenômeno é denominado dispersão cromática.

Para a maioria dos materiais transparentes na região do espectro visível (como água, vidro comum crown e vidro flint), o comportamento óptico é classificado como dispersão normal, modelada satisfatoriamente pela Equação Empírica de Cauchy:
$$n(\lambda) \approx B + \frac{C}{\lambda^2}$$
onde $B$ e $C$ são constantes características positivas do material.

Como o comprimento de onda no vácuo da luz violeta ($\lambda_{\text{violeta}} \approx 400\text{ nm}$) é menor que o comprimento de onda da luz vermelha ($\lambda_{\text{vermelho}} \approx 700\text{ nm}$), a relação de Cauchy dita que:
$$\lambda_{\text{violeta}} < \lambda_{\text{vermelho}} \implies n_{\text{violeta}} > n_{\text{vermelho}}$$

A luz viaja mais lentamente no vidro quanto maior for a sua frequência eletromagnética. Ao incidir um feixe colimado de luz branca policromática sobre a face de um prisma óptico:
1. Todas as cores compartilham o mesmo ângulo de incidência inicial $i_1$.
2. Como $n_{\text{violeta}} > n_{\text{vermelho}}$, pela Lei de Snell temos que o raio violeta refrata aproximando-se mais da normal que o raio vermelho na primeira face ($r_{\text{1, violeta}} < r_{\text{1, vermelho}}$).
3. Na equação do desvio (especialmente evidente na aproximação do prisma delgado $\Delta \approx (n - 1)A$):
   $$\Delta_{\text{violeta}} \approx (n_{\text{violeta}} - 1)A > \Delta_{\text{vermelho}} \approx (n_{\text{vermelho}} - 1)A$$

O componente espectral violeta sofre o maior desvio angular total em direção à base do prisma, ao passo que a componente vermelha sofre o menor desvio angular. O feixe policromático decompõe-se espacialmente em um leque contínuo de cores (vermelho, alaranjado, amarelo, verde, azul, anil e violeta), comprovando que a luz branca natural é um composto heterogêneo de ondas luminosas de diferentes frequências, conforme historicamente demonstrado por Isaac Newton em 1666 com o célebre *Experimentum Crucis* (HECHT, 2017, p. 192).

---

## Exemplos (Na Prática)

### Exemplo 1: Dioptro Plano — A Visão Recíproca Pescador-Peixe e a Elevação Aparente

**Situação-Problema:**
Um observador em pé na margem de um lago de águas límpidas e calmas contempla uma pequena truta que nada imóvel a uma profundidade real $h = 1{,}60\text{ m}$ abaixo da superfície da água. A linha de visada do observador é praticamente vertical (regime paraxial). Considere o índice de refração absoluto da água como $n_{\text{água}} = \frac{4}{3} \approx 1{,}333$ e o índice do ar como $n_{\text{ar}} = 1{,}000$.
(a) Determine a que profundidade aparente $h'$ o observador enxerga a truta e calcule a elevação aparente sofrida pelo peixe.
(b) Simultaneamente, a truta olha verticalmente para cima em direção aos olhos do pescador, que se encontram a uma altura real $H = 1{,}80\text{ m}$ acima da superfície da água. Calcule a que altura aparente $H'$ a truta enxerga os olhos do pescador e o correspondente afastamento aparente.

**Resolução Passo a Passo:**

*(a) Visão do observador no ar (objeto na água):*
Identificamos os parâmetros do dioptro plano:
- Índice do meio do objeto (truta): $n_{\text{objeto}} = n_{\text{água}} = \frac{4}{3}$;
- Índice do meio do observador (olhos no ar): $n_{\text{observador}} = n_{\text{ar}} = 1{,}000$;
- Profundidade real do objeto em relação à superfície plana: $p = h = 1{,}60\text{ m}$.

Aplicando a Equação Fundamental do Dioptro Plano sob regime paraxial:
$$h' = h \cdot \frac{n_{\text{observador}}}{n_{\text{objeto}}}$$
$$h' = 1{,}60\text{ m} \cdot \frac{1{,}000}{4/3} = 1{,}60 \cdot \frac{3}{4} = 1{,}20\text{ m}$$

A truta é vista pelo observador como se estivesse localizada a apenas $1{,}20\text{ m}$ de profundidade abaixo da superfície.
A elevação aparente linear longitudinal $\Delta y_1$ é dada pela diferença entre a posição real e a aparente:
$$\Delta y_1 = h - h' = 1{,}60\text{ m} - 1{,}20\text{ m} = 0{,}40\text{ m} = 40\text{ cm}$$
O peixe aparenta estar $40\text{ cm}$ mais próximo da superfície do que sua posição real.

*(b) Visão da truta na água (objeto no ar):*
Agora, os papéis físicos dos meios invertem-se completamente:
- Meio do objeto (olhos do pescador): $n_{\text{objeto}} = n_{\text{ar}} = 1{,}000$;
- Meio do observador (olho da truta): $n_{\text{observador}} = n_{\text{água}} = \frac{4}{3}$;
- Altura real do objeto em relação à superfície plana da água: $p = H = 1{,}80\text{ m}$.

Aplicando a Equação Fundamental do Dioptro Plano sob regime paraxial:
$$H' = H \cdot \frac{n_{\text{observador}}}{n_{\text{objeto}}}$$
$$H' = 1{,}80\text{ m} \cdot \frac{4/3}{1{,}000} = 1{,}80 \cdot \frac{4}{3} = 2{,}40\text{ m}$$

A truta enxerga os olhos do pescador a uma altura aparente de $2{,}40\text{ m}$ acima da água.
O afastamento aparente linear longitudinal $\Delta y_2$ é dado por:
$$\Delta y_2 = H' - H = 2{,}40\text{ m} - 1{,}80\text{ m} = 0{,}60\text{ m} = 60\text{ cm}$$

*Interpretação Física:* A assimetria perceptiva decorre diretamente da razão dos índices de refração. Ao olhar de um meio menos refringente para um mais refringente, os raios luminosos convergem mais intensamente para a normal ao entrar no olho, fazendo o cérebro projetar a origem aparente dos feixes em posições mais profundas ou mais altas no espaço.

---

### Exemplo 2: Lâmina de Faces Paralelas — Desvio Lateral Exato e Deslocamento Longitudinal

**Situação-Problema:**
Um feixe colimado de laser incide sobre uma lâmina de vidro homogêneo de faces paralelas de espessura $e = 6{,}00\text{ cm}$ e índice de refração absoluto $n_2 = \sqrt{3} \approx 1{,}732$. A lâmina está imersa no ar ($n_1 = 1{,}000$). O ângulo de incidência do laser na primeira face é $i_1 = 60{,}0^\circ$.
(a) Determine o ângulo de refração $r_1$ no interior da lâmina e o ângulo de emergência $r_2$ na segunda face.
(b) Calcule o desvio lateral linear $d$ experimentado pelo feixe de laser ao atravessar a lâmina.
(c) Se um objeto pontual for colocado encostado na face posterior da lâmina e observado paraxialmente através dela pelo lado anterior, determine o deslocamento aparente longitudinal $\Delta x$ do objeto.

**Resolução Passo a Passo:**

*(a) Determinação dos ângulos de refração e emergência:*
Aplicando a Lei de Snell-Descartes na interface de entrada (face 1):
$$n_1 \operatorname{sen} i_1 = n_2 \operatorname{sen} r_1$$
$$1{,}000 \cdot \operatorname{sen}(60{,}0^\circ) = \sqrt{3} \cdot \operatorname{sen} r_1$$
Sabendo que $\operatorname{sen}(60^\circ) = \frac{\sqrt{3}}{2}$:
$$\frac{\sqrt{3}}{2} = \sqrt{3} \cdot \operatorname{sen} r_1 \implies \operatorname{sen} r_1 = \frac{1}{2}$$
Portanto, o ângulo de refração no interior do vidro é:
$$r_1 = 30{,}0^\circ$$

Pelo paralelismo estrito das faces da lâmina e a simetria do meio externo, o raio atinge a segunda face com $i_2 = r_1 = 30{,}0^\circ$ e emerge sob o ângulo:
$$r_2 = i_1 = 60{,}0^\circ$$
O raio emergente propaga-se paralelamente à direção do raio incidente original ($\delta_{\text{total}} = 0^\circ$).

*(b) Cálculo do desvio lateral linear $d$:*
A fórmula deduzida para o desvio lateral é:
$$d = \frac{e \cdot \operatorname{sen}(i_1 - r_1)}{\cos r_1}$$

Calculamos a diferença angular:
$$i_1 - r_1 = 60{,}0^\circ - 30{,}0^\circ = 30{,}0^\circ$$
Valores trigonométricos necessários:
$$\operatorname{sen}(30{,}0^\circ) = \frac{1}{2} = 0{,}500$$
$$\cos r_1 = \cos(30{,}0^\circ) = \frac{\sqrt{3}}{2} \approx 0{,}866$$

Substituindo na expressão do desvio lateral com $e = 6{,}00\text{ cm}$:
$$d = \frac{6{,}00\text{ cm} \cdot 0{,}500}{\sqrt{3}/2} = \frac{3{,}00}{\sqrt{3}/2} = \frac{6{,}00}{\sqrt{3}} = 2\sqrt{3}\text{ cm} \approx 3{,}46\text{ cm}$$

O feixe laser emerge deslocado lateralmente de sua linha de propagação inicial por uma distância perpendicular de $3{,}46\text{ cm}$.

*(c) Cálculo do deslocamento longitudinal aparente $\Delta x$:*
Para observação paraxial através da lâmina de espessura $e = 6{,}00\text{ cm}$ e índice $n = \sqrt{3}$:
$$\Delta x = e \left(1 - \frac{1}{n}\right)$$
$$\Delta x = 6{,}00\text{ cm} \cdot \left(1 - \frac{1}{\sqrt{3}}\right) = 6{,}00 \cdot \left(1 - \frac{\sqrt{3}}{3}\right) = 6{,}00 - 2\sqrt{3} \approx 6{,}00 - 3{,}464 = 2{,}54\text{ cm}$$

A face posterior do bloco de vidro aparenta estar deslocada $2{,}54\text{ cm}$ em direção aos olhos do observador.

---

### Exemplo 3: Prisma Equilátero em Condição de Desvio Mínimo

**Situação-Problema:**
Um prisma óptico feito de um cristal transparente especial possui uma seção principal em forma de triângulo equilátero ($A = 60{,}0^\circ$). O prisma encontra-se imerso no ar ($n_{\text{ar}} = 1{,}000$). Um feixe de luz monocromática incide sobre a primeira face do prisma sob condições de desvio angular mínimo ($\Delta = \Delta_{\text{mín}}$). O índice de refração absoluto do cristal para esta radiação é $n_p = \sqrt{2} \approx 1{,}414$.
(a) Determine o ângulo de refração interno $r$ na primeira face.
(b) Calcule o ângulo de incidência $i$ correspondente na primeira face e o ângulo de emergência $r_2$.
(c) Calcule o valor exato do desvio angular mínimo $\Delta_{\text{mín}}$ proporcionado pelo prisma.
(d) Mostre que a trajetória do feixe luminoso no interior do prisma é perfeitamente paralela à sua base.

**Resolução Passo a Passo:**

*(a) Determinação do ângulo de refração interno sob desvio mínimo:*
Na condição de desvio mínimo, a trajetória é simétrica ($r_1 = i_2 = r$). Pela Primeira Lei do Prisma:
$$A = 2r \implies r = \frac{A}{2}$$
Com $A = 60{,}0^\circ$:
$$r = \frac{60{,}0^\circ}{2} = 30{,}0^\circ$$

*(b) Determinação do ângulo de incidência $i$ e emergência $r_2$:*
Aplicando a Lei de Snell-Descartes na primeira face:
$$n_{\text{ar}} \cdot \operatorname{sen} i = n_p \cdot \operatorname{sen} r$$
$$1{,}000 \cdot \operatorname{sen} i = \sqrt{2} \cdot \operatorname{sen}(30{,}0^\circ)$$
Como $\operatorname{sen}(30{,}0^\circ) = 0{,}500$:
$$\operatorname{sen} i = \sqrt{2} \cdot \frac{1}{2} = \frac{\sqrt{2}}{2}$$
Portanto, o ângulo de incidência na primeira face é:
$$i = 45{,}0^\circ$$
Pela condição de simetria do desvio mínimo, o ângulo de emergência na segunda face é:
$$r_2 = i = 45{,}0^\circ$$

*(c) Cálculo do desvio angular mínimo $\Delta_{\text{mín}}$:*
Pela Segunda Lei do Prisma:
$$\Delta_{\text{mín}} = i_1 + r_2 - A = 2i - A$$
$$\Delta_{\text{mín}} = 2 \cdot (45{,}0^\circ) - 60{,}0^\circ = 90{,}0^\circ - 60{,}0^\circ = 30{,}0^\circ$$
O feixe emergente desvia-se de $30{,}0^\circ$ em relação à direção retilínea original do feixe incidente.

*(d) Demonstração geométrica do paralelismo do trajeto interno com a base:*
Consideremos o triângulo formado pelo vértice superior $V$ e os pontos de refração $I_1$ e $I_2$ sobre as faces:
- A face 1 é inclinada de $60^\circ$ em relação à base horizontal.
- A normal $N_1$ à face 1 forma um ângulo de $30^\circ$ com a horizontal e $90^\circ$ com a face.
- O raio refratado interno faz um ângulo de refração $r = 30{,}0^\circ$ com a normal $N_1$.
- No triângulo $\Delta V I_1 I_2$, como o ângulo no vértice $V$ é $A = 60^\circ$ e os ângulos das normais garantem que $\angle V I_1 I_2 = 90^\circ - r_1 = 90^\circ - 30^\circ = 60^\circ$ e $\angle V I_2 I_1 = 90^\circ - i_2 = 90^\circ - 30^\circ = 60^\circ$, o triângulo $\Delta V I_1 I_2$ é equilátero e semelhante ao triângulo do prisma todo.
- Como os ângulos correspondentes são idênticos, o segmento retilíneo $I_1 I_2$ é estritamente paralelo à base do prisma.

---

### Exemplo 4: Prisma de Porro — Reflexão Interna Total e Inversão de Imagens

**Situação-Problema:**
Um prisma de Porro de vidro crown ($n = 1{,}520$) possui uma seção principal triangular isósceles retangular, com ângulo no vértice $A = 90{,}0^\circ$ e dois ângulos de base de $45{,}0^\circ$. O prisma encontra-se no ar ($n_{\text{ar}} = 1{,}000$). Um raio de luz proveniente de uma cena distante atinge a face hipotenusa sob incidência estritamente normal ($i_1 = 0^\circ$).
(a) Calcule o ângulo limite $L$ para a interface vidro-ar.
(b) Descreva a trajetória do raio de luz no interior do prisma e comprove que ele sofre reflexão interna total nas faces que formam o cateto do triângulo.
(c) Calcule o desvio angular global sofrido pelo feixe após emergir de volta pela hipotenusa.

**Resolução Passo a Passo:**

*(a) Cálculo do ângulo limite $L$:*
O ângulo limite na interface do vidro crown com o ar é determinado pela relação:
$$\operatorname{sen} L = \frac{n_{\text{ar}}}{n} = \frac{1{,}000}{1{,}520} \approx 0{,}6579$$
Calculando o arco seno deste valor:
$$L = \operatorname{arcsen}(0{,}6579) \approx 41{,}1^\circ$$

*(b) Análise geométrica e verificação da reflexão total:*
1. **Entrada pela Hipotenusa:** Como o raio incide normalmente sobre a face hipotenusa ($i_1 = 0^\circ$), o ângulo de refração é $r_1 = 0^\circ$. O raio penetra no vidro sem sofrer nenhum desvio em linha reta em direção ao primeiro cateto.
2. **Primeira Incidência Interna (Cateto 1):** O raio atinge a primeira face cateto. Como a hipotenusa forma um ângulo de $45^\circ$ com o cateto e o raio incidiu perpendicularmente à hipotenusa, a reta do raio e a reta da normal à face cateto formam um ângulo de:
   $$\theta_1 = 45{,}0^\circ$$
3. **Julgamento de Reflexão Total:** Comparando o ângulo de incidência interno com o ângulo limite:
   $$\theta_1 = 45{,}0^\circ > L = 41{,}1^\circ$$
   Como o ângulo de incidência supera o ângulo limite, a luz não pode refratar para o ar. Ocorre reflexão interna total com $100\%$ de rendimento fotométrico.
4. **Segunda Incidência Interna (Cateto 2):** Pela lei da reflexão ($i = r = 45^\circ$), o raio refletido ruma em direção ao segundo cateto perpendicular, atingindo-o novamente sob um ângulo de incidência de:
   $$\theta_2 = 45{,}0^\circ$$
   Novamente, como $\theta_2 = 45{,}0^\circ > L = 41{,}1^\circ$, ocorre uma segunda reflexão interna total com eficiência de $100\%$.
5. **Emergência pela Hipotenusa:** Após as duas reflexões em ângulo reto, o raio direciona-se de volta para a face hipotenusa, incidindo sobre ela sob ângulo normal ($i = 0^\circ$). Ele emerge para o ar sem sofrer desvio de refração.

*(c) Cálculo do desvio angular total:*
Cada reflexão interna total introduz uma deflexão de $90{,}0^\circ$ na trajetória da luz:
$$\Delta_{\text{total}} = 90{,}0^\circ + 90{,}0^\circ = 180{,}0^\circ$$
O raio emerge em sentido exatamente oposto ao incidente, conservando o paralelismo espacial com a linha original. Essa configuração reverte a orientação da imagem sem exigir camadas de espelhos refletores que estariam sujeitas à perda de brilho por absorção ou deterioração química.

---

### Exemplo 5: Prisma Delgado e Dispersão Cromática da Luz

**Situação-Problema:**
Um prisma óptico delgado de vidro flint possui um ângulo de refringência $A = 5{,}00^\circ$. Um feixe colimado de luz branca incide quase perpendicularmente sobre a primeira face do prisma. Sabe-se que o índice de refração do vidro flint para a luz vermelha ($\lambda_{\text{verm}} = 656\text{ nm}$) é $n_{\text{verm}} = 1{,}612$, e para a luz violeta ($\lambda_{\text{viol}} = 405\text{ nm}$) é $n_{\text{viol}} = 1{,}662$.
(a) Calcule o desvio angular sofrido pelo componente vermelho ($\Delta_{\text{verm}}$).
(b) Calcule o desvio angular sofrido pelo componente violeta ($\Delta_{\text{viol}}$).
(c) Calcule o desvio cromático angular relativo ($\delta_{\text{cromático}} = \Delta_{\text{viol}} - \Delta_{\text{verm}}$) que quantifica a dispersão angular do prisma.
(d) Se um anteparo for posicionado a uma distância $D = 2{,}00\text{ m}$ do prisma, perpendicularmente à direção média do feixe emergente, determine a separação linear $s$ entre a mancha de luz vermelha e a mancha de luz violeta projetadas no anteparo.

**Resolução Passo a Passo:**

*(a) Cálculo do desvio angular da luz vermelha:*
Como o prisma é delgado ($A = 5{,}00^\circ \le 10^\circ$) e a incidência é quase normal, utilizamos a fórmula do prisma delgado:
$$\Delta_{\text{verm}} \approx (n_{\text{verm}} - 1) A$$
$$\Delta_{\text{verm}} \approx (1{,}612 - 1) \cdot 5{,}00^\circ = 0{,}612 \cdot 5{,}00^\circ = 3{,}060^\circ$$

*(b) Cálculo do desvio angular da luz violeta:*
Aplicando a mesma aproximação para a radiação violeta:
$$\Delta_{\text{viol}} \approx (n_{\text{viol}} - 1) A$$
$$\Delta_{\text{viol}} \approx (1{,}662 - 1) \cdot 5{,}00^\circ = 0{,}662 \cdot 5{,}00^\circ = 3{,}310^\circ$$

*(c) Cálculo da dispersão cromática angular ($\delta_{\text{cromático}}$):*
$$\delta_{\text{cromático}} = \Delta_{\text{viol}} - \Delta_{\text{verm}} = 3{,}310^\circ - 3{,}060^\circ = 0{,}250^\circ$$
Convertendo essa abertura angular para radianos para permitir o cálculo métrico linear:
$$\delta_{\text{cromático (rad)}} = 0{,}250^\circ \cdot \frac{\pi}{180^\circ} \approx 0{,}250 \cdot \frac{3{,}1416}{180} \approx 4{,}363 \times 10^{-3}\text{ rad}$$

*(d) Cálculo da separação linear $s$ no anteparo:*
Para um feixe com pequena divergência angular $\delta$ projetado em um anteparo plano a uma distância $D = 2{,}00\text{ m} = 2000\text{ mm}$:
$$s \approx D \cdot \operatorname{tg}(\delta_{\text{cromático}}) \approx D \cdot \delta_{\text{cromático (rad)}}$$
$$s \approx 2{,}00\text{ m} \cdot (4{,}363 \times 10^{-3}\text{ rad}) = 8{,}73 \times 10^{-3}\text{ m} = 8{,}73\text{ mm}$$

A faixa espectral dispersa atinge uma largura linear de $8{,}73\text{ mm}$ no anteparo posicionado a dois metros do prisma, permitindo a separação e quantificação fotométrica nítida dos componentes monocromáticos.

---

## Erros Comuns

| Padrão de Erro | Explicação | Raciocínio Corretivo |
|---|---|---|
| Afirmar que a equação do dioptro plano $p'/p = n_{\text{obs}}/n_{\text{obj}}$ é uma lei física exata universal para qualquer ângulo de visão. | O estudante ignora o caráter não-estigmático do dioptro plano, aplicando a fórmula paraxial para observadores que olham sob ângulos rasantes ou oblíquos em relação à superfície. | A fórmula $p'/p = n_{\text{obs}}/n_{\text{obj}}$ é válida estritamente sob as Condições de Gauss (regime paraxial, onde $\operatorname{tg} \theta \approx \operatorname{sen} \theta \approx \theta$). Para ângulos elevados, a profundidade aparente varia continuamente com o ângulo de incidência devido à cáustica de refração. |
| Supor que a lâmina de faces paralelas introduz um desvio angular permanente na direção de propagação do raio emergente. | O aluno confunde a deflexão espacial lateral ($d$) com a inclinação angular ($\delta$), acreditando que a luz sai torta da lâmina. | Como as faces são rigorosamente paralelas e o meio externo é simétrico, o ângulo de refração na primeira face é igual ao de incidência na segunda ($r_1 = i_2$). A Lei de Snell garante que $r_2 = i_1$, resultando em desvio angular estritamente nulo ($\delta = 0$). O raio emergente é rigorosamente paralelo ao incidente. |
| Medir os ângulos do prisma em relação às superfícies das faces ou à base, e não em relação às retas normais. | Confusão comum em geometria de prismas, onde o aluno substitui os ângulos de incidência e refração pelos ângulos complementares com a face de vidro. | Todas as equações da refração (Snell) e as relações internas de prismas ($A = r_1 + i_2$, $\Delta = i_1 + r_2 - A$) são formuladas unicamente em relação às retas normais $N_1$ e $N_2$ erguidas perpendicularmente às respectivas faces refringentes. |
| Acreditar que na condição de desvio mínimo o desvio angular é zero ($\Delta_{\text{mín}} = 0$). | O estudante associa a palavra "mínimo" à nulidade absoluta do desvio da luz. | O desvio mínimo é o menor valor assumido pela função contínua $\Delta(i_1)$, ocorrendo na configuração de simetria geométrica ($i_1 = r_2$). O valor de $\Delta_{\text{mín}}$ é sempre estritamente positivo em prismas de faces convergentes, dependendo de $A$ e do índice $n_p$. |
| Esquecer de verificar a condição de reflexão total interna na segunda face do prisma óptico. | O aluno calcula matematicamente o ângulo de emergência $r_2$ aplicando a Lei de Snell mecanicamente, sem notar que o argumento do seno supera a unidade ($\operatorname{sen} r_2 > 1$). | Antes de calcular a refração de saída, deve-se sempre verificar se o ângulo de incidência na face 2 supera o ângulo limite ($i_2 > L$). Se $i_2 > L$, a luz sofre reflexão total interna e não emerge por refração através daquela face. |
| Achar que a luz vermelha sofre maior desvio angular que a luz violeta ao atravessar um prisma dispersivo. | Troca da ordem espectral na dispersão cromática, confundindo comprimento de onda com índice de refração. | Pela relação de Cauchy na dispersão normal, comprimentos de onda menores (violeta) sofrem maior redução de velocidade e encontram maior índice de refração ($n_{\text{viol}} > n_{\text{verm}}$). Logo, a luz violeta é a que mais se desvia em direção à base do prisma ($\Delta_{\text{viol}} > \Delta_{\text{verm}}$). |
| Supor que a imagem de um objeto real conjugada por um dioptro plano pode ser projetada sobre um anteparo físico. | O estudante confunde imagem visível a olho nu com imagem real projetável em telas. | A imagem conjugada por um dioptro plano para um objeto real é virtual, sendo formada pelos prolongamentos geométricos divergentes dos raios refratados. Imagens virtuais não podem ser capturadas fisicamente sobre telas ou anteparos; são vistas apenas através do sistema óptico. |

---

## Conexões Interdisciplinares

### 1. Biologia Evolutiva e Etologia: O Peixe-Arqueiro e a Compensação Neural da Refração
O peixe-arqueiro (*Toxotes jaculatrix*), nativo de manguezais do Sudeste Asiático e Oceania, caça insetos pousados em ramos e folhas suspensos a mais de um metro acima da superfície da água (HECHT, 2017, p. 178). Para derrubar suas presas, o peixe dispara um jato balístico pressurizado de água com precisão milimétrica. Do ponto de vista óptico, como os olhos do peixe encontram-se imersos na água ($n \approx 1{,}33$) e a presa está no ar ($n \approx 1{,}00$), o dioptro plano produz uma imagem aparente que faz o inseto parecer mais elevado e angularmente deslocado em relação à sua posição mecânica real. Estudos neurobiológicos revelam que o peixe-arqueiro desenvolveu circuitos neurais sofisticados no tecto óptico capazes de compensar instantaneamente a refração no dioptro plano: quando ataca sob ângulos oblíquos, seu cérebro calcula geometricamente o desvio refrativo e corrige a trajetória do jato d'água para atingir a posição física real do inseto, e não a imagem aparente projetada na retina. Além disso, o animal frequentemente posiciona-se em linha de visada quase perpendicular à superfície da água, minimizando ativamente o desvio lateral da refração paraxial.

### 2. Engenharia Militar e Instrumentação Óptica: Binóculos Prismáticos e Telêmetros
Em equipamentos ópticos de campo, como binóculos táticos e lunetas de observação terrestre, o sistema formador de imagem composto pelas lentes objetivas produz uma imagem real, porém invertida e revertida lateralmente (enantiomorfa) (HALLIDAY; RESNICK; WALKER, 2016, p. 136). O uso de lentes erectoras adicionais aumentaria excessivamente o comprimento mecânico e o peso do instrumento. A solução de engenharia adotada desde o século XIX pelo físico italiano Ignazio Porro consiste na inserção de dois prismas de reflexão total de $45^\circ-90^\circ-45^\circ$ montados ortogonalmente entre si (o clássico sistema Porro-Prism). Cada prisma utiliza duas reflexões internas totais livres de perdas para rebater o feixe luminoso em $180^\circ$. A ação combinada dos dois prismas restaura a orientação ereta e natural da imagem e dobra o percurso da luz em ziguezague no interior do corpo do aparelho, permitindo construir binóculos ultracompactos com distâncias focais longas e excepcional fidelidade de brilho.

### 3. Química Analítica e Astrofísica: Espectrografia de Prisms e Composição Estelar
A decomposição cromática da luz por prismas ópticos inaugurou a era da espectroquímica e da astrofísica observacional com os trabalhos de Joseph von Fraunhofer e Gustav Kirchhoff (TIPLER; MOSCA, 2019, p. 354). Ao direcionar a luz emitida por gases incandescentes através de um prisma em um goniômetro de desvio mínimo, químicos descobriram que cada elemento químico da tabela periódica emite e absorve fótons em comprimentos de onda rigorosamente discretos, produzindo um padrão de linhas espectrais único como uma impressão digital atômica. Na astrofísica, ao decompor a luz solar e estelar com espectrômetros de prisma de altíssima precisão goniométrica, Fraunhofer identificou as linhas escuras de absorção solar, permitindo descobrir a existência de elementos como o hélio no Sol décadas antes de seu isolamento na Terra, estabelecendo que a matéria que compõe o cosmos obedece às mesmíssimas leis da física atômica conhecidas em laboratório.

### 4. Meteorologia e Ciências Atmosféricas: Halos Solares e Prismas Hexagonais de Gelo
Na alta troposfera, nuvens do tipo cirrostratus a temperaturas inferiores a $-20\text{ }^\circ\text{C}$ são constituídas por miríades de microcristais de gelo com formato prismático hexagonal perfeito (YOUNG; FREEDMAN, 2016, p. 145). Quando a luz solar incide sobre esses cristais de gelo, cada cristal funciona como um prisma óptico em miniatura com faces refringentes que formam ângulos diedrais de $60^\circ$ entre faces alternadas. Para o gelo de água com índice de refração $n \approx 1{,}31$, a aplicação direta da fórmula de desvio mínimo de Fraunhofer revela que o ângulo de desvio mínimo para a passagem da luz através de duas faces de $60^\circ$ é precisamente $\Delta_{\text{mín}} \approx 22^\circ$. Como a probabilidade estatística de deflexão de raios luminosos atinge seu pico na condição de desvio mínimo, a luz solar sofre um acúmulo de intensidade angular, originando no céu o espetacular fenômeno óptico do Halo Solar de $22^\circ$, um anel luminoso colorido circundando o Sol cuja borda interna é avermelhada e a externa azulada, reflexo direto da dispersão cromática em prismas naturais de gelo atmosférico.

---

## Resumo para Revisão

- **Dioptro Plano:** Sistema formado por dois meios homogêneos e transparentes separados por uma fronteira plana.
- **Não-Estigmatismo do Dioptro Plano:** Para feixes de grande abertura angular, o dioptro plano forma uma superfície cáustica (não converge para um único ponto). Sob regime paraxial (pequenos ângulos de incidência, $i \approx 0$), o estigmatismo é garantido com excelente nitidez.
- **Relação Paraxial do Dioptro Plano:**
  $$\frac{p'}{p} = \frac{n_{\text{observador}}}{n_{\text{objeto}}} \iff p' = p \cdot \frac{n_{\text{observador}}}{n_{\text{objeto}}}$$
  - Se $n_{\text{objeto}} > n_{\text{obs}}$ (observador no ar olhando para a água): $p' < p$ (elevação aparente).
  - Se $n_{\text{objeto}} < n_{\text{obs}}$ (observador na água olhando para o ar): $p' > p$ (afastamento aparente).
  - A imagem é sempre **virtual**, **direita** e com ampliação lateral unitária ($A = 1$).
- **Lâmina de Faces Paralelas:**
  - Meio transparente limitado por duas faces planas paralelas de espessura $e$ imerso em meio homogêneo simétrico.
  - O ângulo de refração na face 1 é igual ao de incidência na face 2 ($i_2 = r_1$).
  - O raio emergente é **rigorosamente paralelo** ao raio incidente ($r_2 = i_1$), com desvio angular líquido nulo ($\delta_{\text{total}} = 0$).
  - **Desvio Lateral ($d$):** Translação transversal sofrida pelo raio ao atravessar a lâmina:
    $$d = \frac{e \cdot \operatorname{sen}(i_1 - r_1)}{\cos r_1}$$
  - **Deslocamento Longitudinal Aparente:** $\Delta x = e\left(1 - \frac{1}{n}\right)$.
- **Prismas Ópticos:**
  - Corpo transparente limitado por duas faces planas não paralelas que formam um diedro de ângulo de refringência $A$.
  - **Primeira Lei do Prisma:** $A = r_1 + i_2$.
  - **Segunda Lei do Prisma (Desvio Angular Total):** $\Delta = i_1 + r_2 - A$.
  - **Condição de Emergência:** $i_2 \le L$, onde $\operatorname{sen} L = n_m / n_p$. Se $A > 2L$, não há emergência por refração.
  - **Prismas de Reflexão Total:** Operam com $i > L$, desviando a luz com $100\%$ de rendimento fotométrico (ex: Prismas de Porro desviando em $180^\circ$ em binóculos).
  - **Condição de Desvio Mínimo ($\Delta_{\text{mín}}$):**
    - Ocorre quando a trajetória é perfeitamente simétrica: $i_1 = r_2 = i$ e $r_1 = i_2 = r = A/2$.
    - Relação de Fraunhofer para espectrometria:
      $$n_p = \frac{\operatorname{sen}\left(\frac{A + \Delta_{\text{mín}}}{2}\right)}{\operatorname{sen}\left(\frac{A}{2}\right)}$$
  - **Prismas Delgados ($A \le 10^\circ$ sob incidência quase normal):**
    $$\Delta \approx (n - 1)A$$
- **Dispersão Cromática da Luz:**
  - O índice de refração diminui com o aumento do comprimento de onda ($n_{\text{violeta}} > n_{\text{vermelho}}$).
  - A luz violeta sofre o maior desvio angular ($\Delta_{\text{viol}} > \Delta_{\text{verm}}$), separando espacialmente as cores da luz branca.
- Próximo tópico: [Lentes Esféricas Delgadas e Equação dos Fabricantes](../cap-14-lentes-esfericas/ebooks/fis2-c14-obj1-elementos-lentes.md).

---

## Referências

- ALVARENGA, Beatriz; MÁXIMO, Antônio. **Física**: Contexto & Aplicações. v. 2. 2. ed. São Paulo: Scipione, 2018.
- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular**: Educação é a Base. Brasília: MEC/CONSED/UNDIME, 2018. Disponível em: http://basenacionalcomum.mec.gov.br. Acesso em: 10 mar. 2026.
- HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. **Fundamentos de Física**: Óptica e Física Moderna. v. 4. 10. ed. Rio de Janeiro: LTC, 2016.
- HECHT, Eugene. **Optics**. 5. ed. Boston: Pearson Education, 2017.
- NUSSENZVEIG, Herch Moysés. **Curso de Física Básica**: Ótica, Relatividade e Física Quântica. v. 4. 2. ed. São Paulo: Blucher, 2014.
- TIPLER, Paul A.; MOSCA, Gene. **Física para Cientistas e Engenheiros**: Eletricidade e Magnetismo, Luz. v. 2. 6. ed. Rio de Janeiro: LTC, 2019.
- YOUNG, Hugh D.; FREEDMAN, Roger A. **Física IV**: Óptica e Física Moderna. 14. ed. São Paulo: Pearson Education do Brasil, 2016.

---

> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`fis2-c13-obj3-dioptro-prismas-exercicios.md`) utilizando a skill **Exercise Creator**.

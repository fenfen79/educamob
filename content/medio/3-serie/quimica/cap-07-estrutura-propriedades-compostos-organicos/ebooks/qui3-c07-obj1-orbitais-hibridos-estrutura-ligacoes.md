---
série: "3ª Série"
disciplina: "Química"
unidade_temática: "Estrutura Eletrônica e Propriedades Físicas"
objeto_de_conhecimento: "Orbitais Híbridos, Geometria Molecular, Ligações Carbono-Carbono e Ressonância"
habilidades: "EM13CNT101, EM13CNT307"
pré-requisitos: "Hibridização e Postulados de Kekulé (qui3-c01-obj1-historico-postulados-kekule-carbono.md)"
nível_dificuldade: "Avançado"
tempo_estimado_de_leitura: "35 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Orbitais Híbridos", "Hibridização sp3 sp2 sp", "Comprimento de Ligação", "Energia de Dissociação", "Tensões de Anel de Baeyer", "Conformação Cadeira e Barco", "Ressonância do Benzeno"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); FELTRE, Ricardo. Química: Química Orgânica (Volume 3). Moderna, 2004; ATKINS, Peter; JONES, Loretta. Princípios de Química. Bookman, 2018; SOLOMONS, T. W. Graham; FRYHLE, Craig B. Química Orgânica. LTC, 2012; VOLLHARDT, K. Peter C.; SCHORE, Neil E. Química Orgânica: Estrutura e Função. Bookman, 2013."
---

# Orbitais Híbridos, Geometria Molecular, Ligações Carbono-Carbono e Ressonância

## Conceitos

### 1. Mecânica Quântica dos Orbitais Híbridos do Carbono
Na teoria da ligação de valência (TLV), a formação de ligações covalentes equivalentes e direcionadas no espaço pelo átomo de carbono é explicada pelo fenômeno da **hibridização de orbitais**. O carbono em seu estado fundamental possui configuração eletrônica $1s^2\,2s^2\,2p_x^1\,2p_y^1\,2p_z^0$, apresentando apenas dois elétrons desemparelhados. A promoção de um elétron do orbital $2s$ para o orbital vazio $2p_z$ mediante absorção de energia gera o estado ativado ($2s^1\,2p_x^1\,2p_y^1\,2p_z^1$), que sofre combinação linear matemática de suas funções de onda para gerar orbitais híbridos isoenergéticos degenerados.

#### Os Três Estados Fundamentais de Hibridização
1. **Hibridização $sp^3$ (Tetraédrica):**
   * Combinação de um orbital $s$ com três orbitais $p$ ($s + p + p + p \to 4\text{ orbitais híbridos } sp^3$).
   * Proporção de caráter quântico: 25% caráter $s$ e 75% caráter $p$.
   * Geometria tridimensional: **tetraédrica perfeita**, com os quatro lobos apontando para os vértices de um tetraedro regular, definindo ângulos interorbitais rigorosos de **$109^\circ 28'$**.
   * Ligações formadas: 4 ligações simples axiais do tipo **sigma ($\sigma$)**.
   * Mobilidade: Faculta **rotação livre** contínua dos grupos em torno do eixo da ligação simples $\sigma_{\text{C}-\text{C}}$ em temperatura ambiente.
2. **Hibridização $sp^2$ (Trigonal Plana):**
   * Combinação de um orbital $s$ com dois orbitais $p$ ($s + p + p \to 3\text{ orbitais híbridos } sp^2$). Um orbital atômico $2p$ puro não hibridizado permanece perpendicular ao plano dos orbitais híbridos.
   * Proporção de caráter quântico: 33,3% caráter $s$ e 66,7% caráter $p$.
   * Geometria espacial: **trigonal plana**, com os três orbitais híbridos coplanares direcionados aos vértices de um triângulo equilátero, com ângulos de ligação de **$120^\circ$**.
   * Ligações formadas: 3 ligações sigma ($\sigma$) e 1 ligação lateral **pi ($\pi$)** formada pela sobreposição dos orbitais $p$ paralelos remanescentes.
   * Mobilidade: A sobreposição paralela da ligação $\pi$ **impede a rotação livre** dos átomos em torno do eixo $\text{C}=\text{C}$, conferindo rigidez coplanar à ligação dupla.
3. **Hibridização $sp$ (Linear):**
   * Combinação de um orbital $s$ com um orbital $p$ ($s + p \to 2\text{ orbitais híbridos } sp$). Dois orbitais $p$ puros ($p_y$ e $p_z$) permanecem perpendiculares entre si e em relação ao eixo dos híbridos.
   * Proporção de caráter quântico: 50% caráter $s$ e 50% caráter $p$.
   * Geometria espacial: **linear**, com os dois híbridos $sp$ dispostos em sentidos diametralmente opostos ao longo de uma reta, com ângulo de ligação de **$180^\circ$**.
   * Ligações formadas: 2 ligações sigma ($\sigma$) axiais e 2 ligações **pi ($\pi$)** mutuamente ortogonais (perpendiculares).

---

### 2. Parâmetros Físicos das Ligações Carbono-Carbono
A densidade eletrônica entre os núcleos atômicos governa a força e o distanciamento das ligações químicas. Quanto maior o caráter $s$ do orbital híbrido envolvido na ligação sigma, mais próximos do núcleo atômico os elétrons compartilhados se encontram, resultando em ligações progressivamente mais curtas, densas e termodinamicamente mais fortes (maior energia de dissociação homolítica):

| Tipo de Ligação | Hibridização dos Carbonos | Comprimento Médio da Ligação ($\text{Å}$) | Energia Média de Ligação ($\text{kJ/mol}$) | Ordem de Ligação |
| :---: | :---: | :---: | :---: | :---: |
| $\text{C}-\text{C}$ (simples) | $sp^3-sp^3$ | $1,54\,\text{Å}$ ($154\,\text{pm}$) | $\approx 348\,\text{kJ/mol}$ | 1 ($\sigma$) |
| $\text{C}=\text{C}$ (dupla) | $sp^2-sp^2$ | $1,34\,\text{Å}$ ($134\,\text{pm}$) | $\approx 614\,\text{kJ/mol}$ | 2 ($\sigma + \pi$) |
| $\text{C}\equiv\text{C}$ (tripla) | $sp-sp$ | $1,20\,\text{Å}$ ($120\,\text{pm}$) | $\approx 839\,\text{kJ/mol}$ | 3 ($\sigma + 2\pi$) |
| $\text{C}-\text{C}$ (aromática no benzeno) | $sp^2-sp^2$ | $1,39\,\text{Å}$ ($139\,\text{pm}$) | $\approx 518\,\text{kJ/mol}$ | 1,5 (ressonância) |

*Análise Energética Crucial:* A energia da ligação dupla ($614\,\text{kJ/mol}$) não é o dobro da ligação simples ($2 \times 348 = 696\,\text{kJ/mol}$). A energia líquida da ligação $\pi$ isolada é calculada pela diferença:
$$E_\pi = 614 - 348 = 266\,\text{kJ/mol}$$
Como $266\,\text{kJ/mol} < 348\,\text{kJ/mol}$, a ligação $\pi$ lateral é sensivelmente **mais fraca e mais reativa** que a ligação $\sigma$ axial, explicando a facilidade com que alcenos sofrem reações de adição rompendo a ligação pi com preservação do arcabouço sigma.

---

### 3. A Teoria das Tensões de Anel de Baeyer e a Conformação dos Ciclos
Em 1885, o químico alemão Adolf von Baeyer formulou a **Teoria das Tensões dos Anéis (Tensão Angular de Baeyer)**, baseando-se no pressuposto de que os anéis carbônicos alicíclicos seriam polígonos regulares estritamente planos:
* Carbonos saturados exigem idealmente ângulos de valência tetraédricos de $109^\circ 28'$.
* Para formar um anel plano triangular de **ciclopropano ($\text{C}_3\text{H}_6$)**, os ângulos internos geométricos são comprimidos a **$60^\circ$**. O desvio angular sofrido por cada valência vale:
$$\text{Desvio} = \frac{109^\circ 28' - 60^\circ}{2} \approx 24^\circ 44'$$
Essa severa compressão força os orbitais $sp^3$ a uma sobreposição oblíqua curva ("ligações banana" ou orbitais flexionados), gerando imensa **tensão angular** interna e repulsão eletrônica estérica (tensão torsional por eclipse permanente de hidrogênios). Por esse motivo, o ciclopropano e o ciclobutano (ângulo de $90^\circ$, desvio de $9^\circ 44'$) são termodinamicamente instáveis e altamente reativos, sofrendo facilmente **reações de adição com ruptura e abertura do anel**.

#### A Não-Planaridade do Ciclo-hexano: Conformações em Cadeira e Barco
Baeyer supôs equivocadamente que o anel de 6 carbonos (ciclo-hexano) sofreria tensão expansiva por ter ângulo planar de $120^\circ$. Na década de 1890, Hermann Sachse e Ernst Mohr demonstraram que **o ciclo-hexano não é plano**; o anel distorce-se no espaço tridimensional adotando conformações dobradas livres de tensão angular:
1. **Conformação em Cadeira (*Chair*):** É a conformação termodinamicamente mais estável do ciclo-hexano. Todos os seis átomos de carbono mantêm seus ângulos tetraédricos ideais de **$109^\circ 28'$** e todos os doze átomos de hidrogênio encontram-se rigorosamente desencontrados (escalonados), anulando a tensão torsional. Os hidrogênios distribuem-se em duas orientações espaciais distintas:
   * **Seis Hidrogênios Axiais:** Paralelos ao eixo central imaginário vertical perpendicular ao anel (três apontando estritamente para cima e três para baixo).
   * **Seis Hidrogênios Equatoriais:** Dispostos em torno do "equador" periférico do anel, quase no plano médio da molécula.
   * Substituintes volumosos (como radicais *terc*-butila ou metila) posicionam-se preferencialmente na orientação **equatorial** para escapar de repulsões estéricas desestabilizadoras (interações 1,3-diaxiais).
2. **Conformação em Barco (*Boat*):** Conformação de mais alta energia ($29\,\text{kJ/mol}$ acima da cadeira), provocada pelo eclipse mútuo de hidrogênios nas bases do barco e pela repulsão estérica frontal direta entre os hidrogênios terminais das proas ("hidrogênios de mastro de bandeira" ou *flagpole*).

---

### 4. A Teoria da Ressonância e Orbitais Moleculares Deslocalizados
Quando uma molécula com ligações $\pi$ ou pares de elétrons não ligantes pode ser descrita por duas ou mais estruturas de Lewis válidas que diferem unicamente na disposição dos elétrons, a molécula real não oscila fisicamente entre essas formas: ela é um **híbrido de ressonância** permanente.

#### Estabilidade e Energia de Ressonância do Benzeno
No benzeno ($\text{C}_6\text{H}_6$), a energia real da molécula é consideravelmente inferior à energia teórica calculada para um hidrocarboneto hipotético contendo três ligações duplas isoladas (1,3,5-ciclo-hexatrieno). Essa diferença de energia é denominada **energia de estabilização de ressonância (energia aromática)**:
* A hidrogenação catalítica do ciclo-hexeno (1 dupla ligação) libera $\Delta H^\circ = -120\,\text{kJ/mol}$.
* Se o benzeno contivesse 3 duplas isoladas sem interação quântica, a entalpia esperada de hidrogenação seria:
$$\Delta H_{\text{teórico}}^\circ = 3 \times (-120) = -360\,\text{kJ/mol}$$
* A hidrogenação experimental real do benzeno a ciclo-hexano libera apenas $\Delta H_{\text{real}}^\circ = -208\,\text{kJ/mol}$.
* A estabilização por ressonância aromática vale:
$$E_{\text{ressonância}} = |-360 - (-208)| = \mathbf{152\,\text{kJ/mol}}\text{ (aproximadamente } 36\,\text{kcal/mol)}$$
Essa blindagem termodinâmica de $152\,\text{kJ/mol}$ explica por que o anel aromático resiste a reações de adição que quebrariam a ressonância, preservando o anel benzênico intacto através de substituições eletrofílicas.

---

## Exemplos (Na Prática)

### Exemplo 1: Determinação da Hibridização, Geometria e Contagem de Ligações $\sigma$ e $\pi$
Para a molécula de propenonitrila (acrilonitrila, $\text{CH}_2=\text{CH}-\text{C}\equiv\text{N}$), determine:
a) O número total de ligações sigma ($\sigma$) e pi ($\pi$).
b) O estado de hibridização e geometria molecular de cada átomo de carbono e do nitrogênio.

*Resolução Passo a Passo:*
1. **Fórmula Estrutural Aberta:**
   * Carbono 1 ($\text{CH}_2$): ligado a dois $\text{H}$ por ligações simples e ao carbono 2 por dupla ligação ($\text{H}_2\text{C}=\text{CH}-\dots$).
   * Carbono 2 ($\text{CH}$): ligado ao carbono 1 por dupla, a um $\text{H}$ por simples e ao carbono 3 por simples.
   * Carbono 3 ($\text{C}$): ligado ao carbono 2 por simples e ao nitrogênio por tripla ligação ($\text{C}\equiv\text{N}$).
2. **Contagem de Ligações Sigma ($\sigma$) e Pi ($\pi$):**
   * Ligações simples $\text{C}-\text{H}$: 3 ligações $\sigma$.
   * Ligação dupla $\text{C}=\text{C}$: 1 ligação $\sigma$ e 1 ligação $\pi$.
   * Ligação simples $\text{C}-\text{C}$: 1 ligação $\sigma$.
   * Ligação tripla $\text{C}\equiv\text{N}$: 1 ligação $\sigma$ e 2 ligações $\pi$.
   * **Total de ligações sigma ($\sigma$):** $3 + 1 + 1 + 1 = \mathbf{6\text{ ligações }\sigma}$.
   * **Total de ligações pi ($\pi$):** $1 + 2 = \mathbf{3\text{ ligações }\pi}$.
3. **Hibridização e Geometrias:**
   * Carbono 1: 3 regiões eletrônicas $\to$ **$sp^2$ (trigonal plana, $120^\circ$)**.
   * Carbono 2: 3 regiões eletrônicas $\to$ **$sp^2$ (trigonal plana, $120^\circ$)**.
   * Carbono 3: 2 regiões eletrônicas $\to$ **$sp$ (linear, $180^\circ$)**.
   * Nitrogênio: 2 regiões eletrônicas (a ligação $\sigma$ tripla e 1 par de elétrons livres) $\to$ **$sp$ (linear)**.

### Exemplo 2: Análise Termodinâmica da Tensão de Anel entre Cicloalcanos
Por que o ciclopropano reage com bromo molecular ($\text{Br}_2$) sofrendo quebra de anel e formando 1,3-dibromopropano no escuro, enquanto o ciclopentano não sofre adição e requer luz para substituição por radicais livres?

*Resolução Passo a Passo:*
1. O ciclopropano possui anel triangular plano forçado a ângulos de $60^\circ$. Apresenta desvio angular extremo de cerca de $24^\circ 44'$ em relação ao ângulo ideal $sp^3$ de $109^\circ 28'$.
2. Essa colossal energia de tensão angular de Baeyer confere ao ciclopropano um comportamento pseudoinstável análogo ao de um alceno insaturado. O ataque de $\text{Br}_2$ promove a quebra da ligação $\text{C}-\text{C}$ tensionada, aliviando a tensão interna e gerando um derivado acíclico saturado estável (reação de adição por abertura de ciclo).
3. O ciclopentano, por sua vez, possui ângulos internos de aproximadamente $108^\circ$ (em conformação torcida tipo envelope), muito próximos do ângulo ideal de $109^\circ 28'$, com tensão angular praticamente nula. Logo, não tem força motriz termodinâmica para abrir o anel, reagindo exclusivamente por substituição radicalar com preservação do anel fechado.

---

## Erros Comuns

| Erro Frequente | Causa do Erro | Como Evitar Corretamente |
| :--- | :--- | :--- |
| Supor que a energia de uma ligação dupla $\text{C}=\text{C}$ é o dobro da energia de uma simples $\text{C}-\text{C}$. | Tratar ligações covalentes como grandezas lineares aditivas simples. | A ligação dupla é constituída por uma ligação $\sigma$ forte e uma ligação $\pi$ lateral mais fraca. A energia total é menor que o dobro de uma simples, justificando a reatividade da ligação $\pi$. |
| Achar que o ciclo-hexano é plano porque é desenhado como um hexágono regular no papel. | Confundir convenção gráfica bidimensional com a realidade espacial tridimensional. | O ciclo-hexano distorce-se tridimensionalmente na **conformação em cadeira** para garantir ângulos perfeitos de $109^\circ 28'$ em todos os carbonos. |
| Posicionar substituintes volumosos em posições axiais no ciclo-hexano. | Desconhecer o impedimento estérico espacial 1,3-diaxial. | Substituintes grandes (como metila e terc-butila) são termodinamicamente mais estáveis em posições **equatoriais**, onde sofrem mínima repulsão estérica. |
| Dizer que as ligações do benzeno alternam continuamente de lugar em alta frequência. | Confundir híbrido de ressonância quântico com oscilação física de equilíbrio mecânico. | O benzeno **não oscila** entre duas formas. Ele existe como uma espécie única, onde todas as seis ligações $\text{C}-\text{C}$ são simultaneamente equivalentes com comprimento intermediário de $1,39\,\text{Å}$. |

---

## Conexões Interdisciplinares

### Bioquímica Estrutural: A Rigidez da Ligação Peptídica
Nas proteínas celulares, a ligação peptídica que une os aminoácidos ($-\text{CO}-\text{NH}-$) possui cerca de 40% de caráter de dupla ligação decorrente da ressonância com a carbonila ($-\text{C}(\text{O}^-)=\text{N}^+\text{H}-$). Essa deslocalização impede a rotação livre em torno do eixo $\text{C}-\text{N}$, mantendo os seis átomos do grupo peptídico em um plano rígido. Essa restrição angular geométrica (estudada no Gráfico de Ramachandran) é a responsável por direcionar o enovelamento espontâneo de cadeias polipeptídicas nas estruturas secundárias fundamentais da vida: as $\alpha$-hélices e as folhas $\beta$-pregueadas.

### Ciência dos Materiais e Nanotecnologia: Grafeno e Nanotubos de Carbono
O grafeno é uma monocamada bidimensional de átomos de carbono com hibridização $sp^2$ dispostos em uma rede hexagonal tipo colmeia. A sobreposição ininterrupta de orbitais $p$ deslocalizados ao longo de todo o cristal bidimensional resulta em elétrons deslocalizados que se comportam quanticamente como férmions de Dirac sem massa de repouso, conferindo ao grafeno condutividade elétrica e térmica superiores às do cobre e resistência mecânica duzentas vezes maior que a do aço estrutural, revolucionando transistores quânticos e baterias de carregamento ultrarrápido.

### Farmacologia e Química Medicinal: O Efeito da Tensão de Anel em Antibióticos Beta-Lactâmicos
A família dos antibióticos $\beta$-lactâmicos (penicilinas e cefalosporinas) fundamenta seu mecanismo bactericida na presença de um anel azetidin-2-ona de quatro membros altamente tensionado fundido a outro anel. A severa tensão angular e torsional do anel de 4 membros faz com que o carbono carbonílico seja extraordinariamente reativo. Ao penetrar na parede bacteriana, o anel sofre ataque nucleofílico facilitado por abertura de anel por um resíduo de serina da enzima transpeptidase bacteriana, inativando permanentemente a síntese da parede celular e provocando a lise osmótica fatal das bactérias invasoras.

---

## Resumo para Revisão
* **Hibridização do Carbono:**
  * $sp^3$: Tetraédrico ($109^\circ 28'$), 4 ligações $\sigma$, rotação livre permitida.
  * $sp^2$: Trigonal plano ($120^\circ$), 3 ligações $\sigma + 1\text{ ligação }\pi$, rigidez coplanar.
  * $sp$: Linear ($180^\circ$), 2 ligações $\sigma + 2\text{ ligações }\pi$, arranjo cilíndrico ortogonal.
* **Comprimento e Energia das Ligações:** Quanto maior o caráter $s$ ($sp^3 < sp^2 < sp$), mais curta e forte é a ligação sigma:
  $$\text{Comprimento: } \text{C}-\text{C} (1,54\,\text{Å}) > \text{Benzeno} (1,39\,\text{Å}) > \text{C}=\text{C} (1,34\,\text{Å}) > \text{C}\equiv\text{C} (1,20\,\text{Å})$$
* **Teoria das Tensões de Baeyer:** Anéis pequenos planos (ciclopropano a $60^\circ$ e ciclobutano a $90^\circ$) sofrem forte tensão angular e torsional, reagindo por abertura de ciclo.
* **Ciclo-hexano:** Não é plano; adota a **conformação em cadeira** livre de tensões angulares e torsionais. Grupos volumosos preferem posições equatoriais.
* **Ressonância Aromática:** No benzeno, a deslocalização contínua de 6 elétrons $\pi$ confere estabilização termodinâmica extraordinária de $152\,\text{kJ/mol}$, favorecendo reações de substituição frente a reações de adição.

---

## Referências
* BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**. Área de Ciências da Natureza e suas Tecnologias no Ensino Médio: Habilidades EM13CNT101 e EM13CNT307. Brasília: MEC, 2018.
* FELTRE, Ricardo. **Química: Química Orgânica**. 6. ed. São Paulo: Moderna, 2004. v. 3.
* ATKINS, Peter; JONES, Loretta; LAVERMAN, Leroy. **Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente**. 7. ed. Porto Alegre: Bookman, 2018.
* SOLOMONS, T. W. Graham; FRYHLE, Craig B.; SNYDER, Scott A. **Química Orgânica**. 12. ed. Rio de Janeiro: LTC, 2018. v. 1.
* VOLLHARDT, K. Peter C.; SCHORE, Neil E. **Química Orgânica: Estrutura e Função**. 6. ed. Porto Alegre: Bookman, 2013.

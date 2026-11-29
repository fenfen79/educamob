---
série: "2ª Série"
disciplina: "Química"
unidade_temática: "Reações Nucleares e Radioatividade"
objeto_de_conhecimento: "Cinética do Decaimento Radioativo, Meia-Vida e Datação por Carbono-14"
habilidades: "EM13CNT101, EM13CNT301, EM13CNT302"
pré-requisitos: "Natureza da Radioatividade e Leis da Desintegração (qui2-c16-obj1-natureza-radioatividade-leis-radiacao.md) e Cinética Química (qui2-c07-obj1-velocidade-media-instantanea-reacoes.md)"
nível_dificuldade: "Avançado"
tempo_estimado_de_leitura: "35 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Cinética Nuclear", "Período de Meia-Vida", "Constante de Desintegração Lambda", "Decaimento Exponencial", "Atividade Radioativa", "Curva de Decaimento", "Datação por Carbono-14", "Geocronologia Urânio-Chumbo"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); FELTRE, Ricardo. Química: Físico-Química (Volume 2). Moderna, 2004; ATKINS, Peter; JONES, Loretta. Princípios de Química. Bookman, 2018; BROWN, Theodore L. et al. Química: A Ciência Central. Pearson, 2016; RUSSELL, John B. Química Geral. McGraw-Hill, 1994."
---

# Cinética do Decaimento Radioativo, Meia-Vida e Datação por Carbono-14

## Conceitos

### 1. O Caráter Estatístico e Cinético do Decaimento Nuclear
O decaimento radioativo de um núcleo atômico individual é um evento quântico intrinsecamente espontâneo e imprevisível: é teoricamente impossível determinar o instante exato em que um átomo específico sofrerá desintegração. Todavia, quando analisamos uma amostra macroscópica contendo trilhões de átomos radioativos ($N \gg 10^{15}$), o comportamento coletivo passa a obedecer com rigor matemático absoluto às **leis estatísticas da probabilidade e da cinética química de primeira ordem estrita** (Feltre, 2004, p. 448).

A taxa ou velocidade de desintegração radioativa ($v_{\text{des}}$) — expressa pelo número de desintegrações nucleares por unidade de tempo ($-\frac{dN}{dt}$) — é diretamente proporcional à quantidade de núcleos radioativos não desintegrados ($N$) presentes na amostra em um dado instante $t$:
$$v_{\text{des}} = -\frac{dN}{dt} = \lambda \cdot N$$
- $N$: número de núcleos radioativos intactos no instante $t$.
- $\lambda$ (lambda): **constante de desintegração radioativa** ou constante radioativa, característica exclusiva de cada radioisótopo, expressa em unidades de tempo inverso ($\text{s}^{-1}$, $\text{min}^{-1}$, $\text{h}^{-1}$, $\text{ano}^{-1}$).
- Sinal negativo ($-$) indica que o número de núcleos intactos decresce monotonicamente com o transcorrer do tempo.

### 2. A Lei do Decaimento Exponencial
Integrando a equação diferencial cinética de primeira ordem entre os limites inicial ($t = 0, N = N_0$) e um tempo arbitrário qualquer ($t, N$):
$$\int_{N_0}^{N} \frac{dN}{N} = -\lambda \int_{0}^{t} dt \implies \ln\left(\frac{N}{N_0}\right) = -\lambda \cdot t$$

Aplicando a função exponencial a ambos os membros:
$$\mathbf{N(t) = N_0 \cdot e^{-\lambda t}}$$

Como a massa macroscópica da substância ($m$) e a taxa de atividade radioativa ($A$) são diretamente proporcionais ao número de átomos presentes ($m \propto N$ e $A \propto N$), a lei exponencial pode ser expressa identicamente em termos de massa ou de atividade:
$$m(t) = m_0 \cdot e^{-\lambda t}$$
$$A(t) = A_0 \cdot e^{-\lambda t}$$

### 3. O Período de Semidesintegração ou Meia-Vida ($t_{1/2}$ ou $P$)
O **período de semidesintegração**, universalmente consagrado pelo termo **meia-vida ($t_{1/2}$ ou $P$)**, é o **intervalo de tempo necessário para que metade ($50\%$) dos átomos radioativos inicialmente presentes em uma amostra sofra desintegração nuclear** (Brown et al., 2016, p. 910).

#### A. Dedução Matemática da Relação entre $t_{1/2}$ e a Constante $\lambda$:
Substituindo a condição definidora $N = \frac{N_0}{2}$ no instante $t = t_{1/2}$ na equação integrada:
$$\frac{N_0}{2} = N_0 \cdot e^{-\lambda \cdot t_{1/2}} \implies \frac{1}{2} = e^{-\lambda \cdot t_{1/2}}$$
Invertendo os termos e aplicando o logaritmo neperiano:
$$\ln(2) = \lambda \cdot t_{1/2}$$
Isolando a meia-vida:
$$\mathbf{t_{1/2} = \frac{\ln(2)}{\lambda} \approx \frac{0{,}69315}{\lambda}}$$

**Propriedades Fundamentais da Meia-Vida:**
1. A meia-vida é uma **propriedade intensiva e constante** para cada radioisótopo específico, sendo totalmente imune a quaisquer interferências externas do meio físico ou químico (temperatura, pressão atmosférica, campo magnético, estado físico ou tipo de composto químico).
2. As meias-vidas conhecidas na natureza variam em escalas colossais: desde frações de microssegundos (como o Polônio-214, com $t_{1/2} \approx 1{,}6 \times 10^{-4}\,\text{s}$) até dezenas de bilhões de anos (como o Tório-232, com $t_{1/2} \approx 14\,\text{bilhões de anos}$).

#### B. A Equação Prática das Potências de Dois:
Para cálculos didáticos onde o tempo total decorrido ($t$) corresponde a um número inteiro ou fracionário exato de meias-vidas ($x = t / t_{1/2}$):
- Após $1$ meia-vida ($x = 1$): resta $\frac{m_0}{2} = \frac{m_0}{2^1}$.
- Após $2$ meias-vidas ($x = 2$): resta $\frac{m_0}{4} = \frac{m_0}{2^2}$.
- Após $3$ meias-vidas ($x = 3$): resta $\frac{m_0}{8} = \frac{m_0}{2^3}$.
- Após $x$ meias-vidas sucessivas:
$$\mathbf{m = \frac{m_0}{2^x} \quad \text{onde} \quad x = \frac{t}{t_{1/2}}}$$

### 4. Atividade Radioativa e Unidades de Medida
A **atividade ($A$)** de uma fonte radioativa quantifica o número de desintegrações nucleares que se processam por segundo:
$$\mathbf{A = \lambda \cdot N}$$
- **Becquerel ($\text{Bq}$):** Unidade oficial do Sistema Internacional (SI). Corresponde exatamente a **1 desintegração nuclear por segundo** ($\text{1 Bq = 1 desintegração/s}$).
- **Curie ($\text{Ci}$):** Unidade histórica estabelecida em homenagem a Marie Curie. Originalmente definida como a atividade de $1{,}0\,\text{g}$ de Rádio-226 puro:
  $$\mathbf{1\,\text{Ci} = 3{,}7 \times 10^{10}\,\text{Bq} = 37\,\text{GBq}}$$

### 5. O Método de Datação por Carbono-14 ($^{14}\text{C}$)
Desenvolvido em 1949 pelo físico-químico norte-americano Willard Libby (Prêmio Nobel de Química de 1960), o método de datação por radiocarbono revolucionou a arqueologia, a paleontologia e a antropologia forense.

#### A. A Gênese e o Equilíbrio Atmosférico do Carbono-14:
1. **Formação Cósmica Contínua:** Raios cósmicos de alta energia colidem com átomos na alta estratosfera, liberando nêutrons térmicos ($^1_0 n$). Esses nêutrons bombardeiam núcleos estáveis de Nitrogênio-14 abundante no ar, sintetizando continuamente o radioisótopo Carbono-14:
   $$^{14}_7\text{N} + \,^1_0 n \to \,^{14}_6\text{C} + \,^1_1 p$$
2. **Incorporação Biogeoquímica:** O Carbono-14 gerado oxida-se rapidamente a dióxido de carbono ($^{14}\text{CO}_2$), que se dispersa homogeneamente pela troposfera e é fixado pelas plantas através da fotossíntese. Herbívoros e carnívoros incorporam o radiocarbono ao longo das cadeias tróficas alimentares.
3. **Equilíbrio no Ser Vivo:** Enquanto um organismo biológico permanece vivo, ele troca matéria ininterruptamente com o ambiente através da respiração e nutrição. Assim, a razão isotópica entre o Carbono-14 instável e o Carbono-12 estável no tecido vivo mantém-se rigorosamente constante e em equilíbrio com a atmosfera terrestre:
   $$\left(\frac{^{14}\text{C}}{^{12}\text{C}}\right)_{\text{vivo}} \approx 1{,}0 \times 10^{-12} \implies \text{Atividade} \approx 15{,}3\,\text{desintegrações por minuto por grama de carbono}$$

#### B. A Morte Biológica e a Contagem do Relógio Atômico:
- No momento da **morte do organismo**, as trocas metabólicas com o meio ambiente cessam de forma definitiva. O organismo para de ingerir novos átomos de $^{14}\text{C}$.
- A partir desse instante zero ($t = 0$), os átomos de Carbono-14 presentes nos tecidos biológicos mortos (madeira, ossos, tecidos, sementes) decaem espontaneamente por emissão beta, transmutando-se de volta em Nitrogênio-14 estável:
  $$^{14}_6\text{C} \to \,^{14}_7\text{N} + \,^0_{-1}\beta \quad (\mathbf{t_{1/2} = 5.730\,\text{anos}})$$
- Medindo-se a atividade residual de $^{14}\text{C}$ remanescente no fóssil arqueológico por espectrometria de massas com aceleradores (AMS) e comparando-a com a atividade de um tecido vivo de referência ($A_0$), calcula-se a idade exata da morte da amostra através da lei exponencial de decaimento:
  $$t = \frac{t_{1/2}}{0{,}693} \cdot \ln\left(\frac{A_0}{A}\right)$$
- **Limite Técnico de Aplicação:** Devido à meia-vida de $5.730\,\text{anos}$, após aproximadamente $50.000\text{ a }60.000\,\text{anos}$ (cerca de $10$ meias-vidas), a quantidade residual de $^{14}\text{C}$ torna-se menor que $0{,}1\%$ da quantidade original, atingindo o limite de ruído analítico dos detectores. O Carbono-14 **não pode ser utilizado para datar rochas antigas ou fósseis de dinossauros** (que possuem milhões de anos).

#### C. Geocronologia para Eras Geológicas Antigas:
Para datar a idade da Terra e de rochas que datam de centenas de milhões a bilhões de anos, os geocientistas utilizam radioisótopos de meia-vida astronômica:
- **Método Urânio-Chumbo ($^{238}\text{U} \to \,^{206}\text{Pb}$):** $t_{1/2} = 4{,}5\,\text{bilhões de anos}$. Utilizado em cristais milimétricos de zircão para datar as rochas mais antigas da crosta terrestre e meteoritos primordiais ($4{,}56\,\text{bilhões de anos}$).
- **Método Potássio-Argônio ($^{40}\text{K} \to \,^{40}\text{Ar}$):** $t_{1/2} = 1{,}25\,\text{bilhão de anos}$. Crucial para datar camadas vulcânicas associadas a fósseis de hominídeos ancestrais na África.

## Exemplos (Na Prática)

### Exemplo 1: Cálculo da Massa Residual de Iodo-131 na Medicina Nuclear
O Iodo-131 ($^{131}_{53}\text{I}$) é um radioisótopo largamente empregado no diagnóstico e tratamento do câncer de tireoide e tireotoxicoses, possuindo uma meia-vida de exatamente $8{,}0\,\text{dias}$. Um laboratório farmacêutico prepara uma dose inicial contendo $40{,}0\,\text{mg}$ de Iodo-131. Que massa desse radioisótopo ainda restará ativa na amostra após exatamente $32\,\text{dias}$ de estocagem?

**Passo 1: Determinar o número de meias-vidas decorridas ($x$):**
$$x = \frac{t}{t_{1/2}} = \frac{32\,\text{dias}}{8{,}0\,\text{dias}} = \mathbf{4\text{ meias-vidas}}$$

**Passo 2: Calcular a massa residual pela fórmula prática das potências de dois:**
$$m = \frac{m_0}{2^x} = \frac{40{,}0\,\text{mg}}{2^4} = \frac{40{,}0\,\text{mg}}{16} = \mathbf{2{,}50\,\text{mg}}$$

**Passo 3: Determinar a porcentagem e massa desintegrada:**
- Massa remanescente: $2{,}50\,\text{mg}$ ($6{,}25\%$ da dose inicial).
- Massa que sofreu desintegração e foi convertida em Xenônio-131 estável:
$$m_{\text{desintegrada}} = 40{,}0\,\text{mg} - 2{,}50\,\text{mg} = 37{,}5\,\text{mg}\text{ (ou } 93{,}75\%)$$

### Exemplo 2: Datação Arqueológica de Fragmento de Carvão Pré-Histórico
Um fragmento de carvão vegetal retirado do sítio arqueológico da Serra da Capivara (Piauí, Brasil) foi analisado por espectrometria de massas. A análise instrumental detectou que o carvão apresentava uma atividade residual de emissões de Carbono-14 igual a $25\%$ da atividade registrada em uma árvore viva recém-cortada. Sabendo que a meia-vida do $^{14}\text{C}$ é de $5.730\,\text{anos}$, estimar a idade cronológica da fogueira acesa pelos primeiros habitantes pré-históricos.

**Passo 1: Determinar o número de meias-vidas decorridas ($x$):**
Se a atividade residual é de $25\%$:
$$\frac{A}{A_0} = 25\% = \frac{25}{100} = \frac{1}{4} = \frac{1}{2^2} \implies x = \mathbf{2\text{ meias-vidas}}$$

**Passo 2: Calcular o tempo cronológico decorrido ($t$):**
$$t = x \times t_{1/2} = 2 \times 5.730\,\text{anos} = \mathbf{11.460\,\text{anos}}$$
A fogueira pré-histórica foi acesa há aproximadamente $11.460$ anos antes do presente.

## Erros Comuns

| Concepção Incorreta | Realidade Físico-Química e Justificativa Teórica |
| :--- | :--- |
| Supor que após 2 meias-vidas a quantidade de material radioativo se extinga completamente ($50\% + 50\% = 100\%$). | A meia-vida opera de forma estritamente exponencial, e não linear. Após 1 meia-vida resta $50\%$; após 2 meias-vidas resta metade da metade, ou seja, $25\%$; após 3 meias-vidas restam $12{,}5\%$, e assim por diante. |
| Tentar utilizar o método do Carbono-14 para determinar a idade de fósseis de dinossauros. | Os dinossauros foram extintos há 66 milhões de anos. O Carbono-14 possui meia-vida de apenas $5.730\,\text{anos}$, tornando-se indetectável após $60.000\,\text{anos}$. Fósseis tão antigos devem ser datados indiretamente por Urânio-Chumbo ou Potássio-Argônio das rochas vulcânicas circunvizinhas. |
| Imaginar que a queima ou combustão química do material radioativo elimine sua radioatividade. | A combustão é um fenômeno eletrônico superficial que apenas altera as moléculas químicas (ex: $\text{C} + \text{O}_2 \to \text{CO}_2$). O núcleo atômico instável permanece intocado, e o gás $\text{CO}_2$ gerado continuará emitindo radiação exatamente com a mesma meia-vida. |
| Esquecer de converter as unidades de tempo ao utilizar a constante de desintegração ($\lambda$). | Se a constante de desintegração é fornecida em $\text{s}^{-1}$, o tempo deve ser obrigatoriamente medido em segundos para que a equação exponencial feche dimensionalmente. |
| Acreditar que a massa do frasco se torne zero após o decaimento total. | A matéria não desaparece no decaimento. Os átomos-pais radioativos apenas se transmutam em átomos-filhos estáveis (por exemplo, Urânio transmutando-se em Chumbo), mantendo a massa quase integral da amostra. |

## Conexões Interdisciplinares

### 1. Arqueologia Forense: A Autenticação do Santo Sudário de Turim
Em 1988, o Vaticano autorizou a retirada de pequenas amostras de linho do Sudário de Turim para datação por radiocarbono em três laboratórios independentes e cegos (Oxford, Zurique e Tucson). As análises por espectrometria de massas com aceleradores (AMS) determinaram que a concentração residual de $^{14}\text{C}$ nas fibras têxteis situava-se entre $91\text{ e }92\%$ do padrão vivo, calibrando a idade da colheita do linho entre os anos de 1260 e 1390 d.C. O teste físico-químico demonstrou conclusivamente que o artefato é de origem medieval, e não contemporâneo ao século I.

### 2. Geocronologia e Astrobiologia: A Idade da Terra e do Sistema Solar
Como a Terra é um planeta geologicamente ativo com vulcanismo e tectônica de placas incessantes que reciclam e refundem rochas continuamente, as rochas primitivas da superfície foram destruídas. Para determinar a idade do nosso planeta, o geoquímico Clair Patterson analisou em 1953 as razões isotópicas dos produtos de decaimento do urânio ($^{206}\text{Pb}/^{204}\text{Pb}$ e $^{207}\text{Pb}/^{204}\text{Pb}$) no meteorito ferroso Canyon Diablo (fragmento de um asteroide não diferenciado formado simultaneamente à nebulosa solar primitiva). O cálculo geocronológico pioneiro cravou a idade da Terra e do Sistema Solar em **$4{,}55 \pm 0{,}07\,\text{bilhões de anos}$**, número aceito até a atualidade pela ciência mundial.

### 3. Gestão e Armazenamento de Rejeitos Nucleares de Alta Atividade
Nas usinas termonucleares, as varetas de combustível de dióxido de urânio enriquecido ($^{235}\text{U}$) sofrem fissão e transmutam-se em uma gama complexa de actinídeos menores e produtos de fissão de meia-vida extremamente longa (como o Plutônio-239, com $t_{1/2} = 24.100\,\text{anos}$, e o Iodo-129, com $t_{1/2} = 15{,}7\,\text{milhões de anos}$). A engenharia de segurança nuclear projeta **repositórios geológicos profundos** (como o projeto Onkalo, escavado a 450 metros de profundidade em rochas de granito estáveis na Finlândia), encapsulando os rejeitos em cápsulas de ferro fundido e cobre seladas com argila bentonita para garantir o isolamento ambiental seguro por centenas de milhares de anos até que a cinética de decaimento reduza a radioatividade aos níveis da radiação de fundo natural.

## Resumo para Revisão

- **Cinética de Decaimento:** Processo estatístico de primeira ordem estrita. A taxa de desintegração é proporcional ao número de átomos intactos: $v = \lambda \cdot N$.
- **Lei do Decaimento Exponencial:** $N(t) = N_0 \cdot e^{-\lambda t}$ ou $m(t) = m_0 \cdot e^{-\lambda t}$.
- **Período de Meia-Vida ($t_{1/2}$):** Tempo necessário para que $50\%$ dos átomos radioativos de uma amostra sofram desintegração.
  - Relação matemática com $\lambda$: $t_{1/2} = \frac{\ln 2}{\lambda} \approx \frac{0{,}693}{\lambda}$.
- **Fórmula Prática:** $m = \frac{m_0}{2^x}$, onde $x = \frac{t}{t_{1/2}}$ (número de meias-vidas decorridas).
- **Atividade Radioativa ($A$):** $A = \lambda N$. Unidades: Becquerel ($\text{1 Bq = 1 desintegração/s}$) e Curie ($\text{1 Ci} = 3{,}7 \times 10^{10}\,\text{Bq}$).
- **Datação por Carbono-14 ($^{14}\text{C}$):**
  - Formado na atmosfera por raios cósmicos ($^{14}\text{N} + n \to \,^{14}\text{C} + p$).
  - Mantido em equilíbrio na biosfera pela fotossíntese e alimentação.
  - A morte interrompe o suprimento; o $^{14}\text{C}$ decai com $t_{1/2} = 5.730\,\text{anos}$.
  - Limite útil: amostras de matéria orgânica de até $50.000\text{ a }60.000\,\text{anos}$.
- **Geocronologia:** Métodos Urânio-Chumbo e Potássio-Argônio são utilizados para rochas e fósseis de milhões a bilhões de anos.

## Referências

- ATKINS, Peter; JONES, Loretta; LAVERMAN, Leroy. **Princípios de Química**: Questionando a vida moderna e o meio ambiente. 7. ed. Porto Alegre: Bookman, 2018.
- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**: Ensino Médio — Área de Ciências da Natureza e suas Tecnologias. Brasília: MEC, 2018.
- BROWN, Theodore L. et al. **Química**: A Ciência Central. 13. ed. São Paulo: Pearson Education do Brasil, 2016.
- CHANG, Raymond; GOLDSBY, Kenneth A. **Química**. 11. ed. Porto Alegre: AMGH, 2013.
- FELTRE, Ricardo. **Química**: Físico-Química. v. 2. 6. ed. São Paulo: Moderna, 2004.
- RUSSELL, John B. **Química Geral**. 2. ed. São Paulo: Makron Books, 1994. v. 2.

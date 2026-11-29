---
série: "2ª Série"
disciplina: "Física"
unidade_temática: "Termologia"
objeto_de_conhecimento: "Trocas de Calor e Calorimetria"
habilidades: "EM13CNT102, EM13CNT301"
pré-requisitos: "Termometria, Escalas Termométricas e Dilatação Térmica"
nível_dificuldade: "Intermediário"
tempo_estimado_de_leitura: "35 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Calorimetria", "Trocas de Calor", "Calor Sensível", "Calor Latente", "Equilíbrio Térmico", "Capacidade Térmica", "Calor Específico", "Calorímetro"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC); HALLIDAY, D.; RESNICK, R.; WALKER, J. Fundamentos de Física, v. 2, 2016; RAMALHO, F.; FERRARO, N. G.; TOLEDO, P. A. Os Fundamentos da Física, v. 2, 2016."
---

# Trocas de Calor e Calorimetria

## Conceitos

### A Natureza do Calor: De Fluido a Energia em Trânsito

Durante o século XVIII e início do século XIX, a ciência acreditava que o calor era um fluido invisível, sem peso e indestrutível, chamado de "calórico". Segundo esse modelo antigo, quando dois corpos entravam em contato térmico, o calórico simplesmente escorria do corpo mais quente para o mais frio, até que as quantidades se igualassem.

Com os avanços da Termodinâmica clássica e da teoria cinética da matéria, essa hipótese do fluido foi completamente abandonada. Ficou demonstrado que o calor não é uma substância material e nem algo que um corpo possa acumular ou guardar dentro de si.

Na Física moderna, o conceito é direto e objetivo: **calor é energia térmica em trânsito**. Essa transferência de energia ocorre de forma espontânea motivada unicamente pela diferença de temperatura entre dois ou mais sistemas, ou entre um sistema e a sua vizinhança.

Quando essa energia atravessa a fronteira de um corpo e passa a fazer parte da sua estrutura microscópica, ela deixa de se chamar calor e passa a integrar a **energia interna** daquele corpo.

---

### Temperatura, Energia Térmica e Calor: Três Conceitos Distintos

Para compreender a Calorimetria sem cometer equívocos conceituais, é essencial distinguir com clareza três termos que muitas vezes são confundidos no dia a dia:

- **Temperatura ($T$):** É uma medida do grau médio de agitação das partículas (átomos e moléculas) que formam uma substância. Trata-se de uma propriedade intensiva, o que significa que ela não depende da quantidade total de matéria. Uma gota de água fervente e uma panela cheia de água fervente estão à mesma temperatura de $100^\circ\text{C}$.

- **Energia Térmica ou Energia Interna ($U$):** É a soma de todas as formas de energia microscópica presentes em um corpo. Ela inclui a energia cinética de translação, rotação e vibração de todas as moléculas, além da energia potencial associada às forças de atração intermolecular. É uma propriedade extensiva, pois depende diretamente da massa total da amostra. Uma banheira cheia de água a $40^\circ\text{C}$ contém muito mais energia térmica do que um copo de água a $90^\circ\text{C}$.

- **Calor ($Q$):** É o processo de transferência de energia térmica que ocorre entre corpos devido exclusivamente a uma diferença de temperatura entre eles. O calor nunca é algo estático; ele existe apenas enquanto houver fluxo de energia entre regiões com temperaturas desiguais.

---

### Lei Zero da Termodinâmica e o Equilíbrio Térmico

O fluxo espontâneo de calor segue sempre uma orientação fixa: ele parte do corpo que apresenta maior temperatura em direção ao corpo que apresenta menor temperatura. Esse processo continua até que ambos atinjam o **equilíbrio térmico**, estado no qual as temperaturas se igualam.

O equilíbrio térmico é formalizado pela **Lei Zero da Termodinâmica**. Esse princípio afirma que, se dois corpos $A$ e $B$ estão separadamente em equilíbrio térmico com um terceiro corpo $C$, então $A$ e $B$ estão necessariamente em equilíbrio térmico entre si.

Isso significa que corpos em equilíbrio térmico compartilham o mesmo valor numérico de uma grandeza física fundamental, que é exatamente a temperatura:

$$T_A = T_B = T_C$$

Quando a diferença de temperatura entre os sistemas se anula ($\Delta T = 0$), o fluxo líquido de calor cessa completamente. É nesse princípio que se baseia o funcionamento de qualquer termômetro: ele atinge o equilíbrio térmico com o paciente ou amostra para que possamos ler a temperatura compartilhada.

---

### O Princípio Fundamental das Trocas de Calor em Sistemas Isolados

A Calorimetria é o ramo da Física dedicado a medir e calcular as trocas de calor que ocorrem durante transformações térmicas, mudanças de fase ou reações químicas. O alicerce de todo esse estudo é o **Princípio da Conservação da Energia**.

Considere um conjunto de corpos colocados dentro de um recipiente termicamente isolado do meio externo, com paredes adiabáticas. Em um sistema isolado, não há troca de calor com o ambiente ($Q_{\text{externo}} = 0$) e também não há realização de trabalho mecânico útil sobre as vizinhanças ($W = 0$).

Nessas condições fechadas, toda a energia térmica cedida pelos corpos que se resfriam deve ser integralmente absorvida pelos corpos que se aquecem. Algebricamente, o somatório de todas as quantidades de calor trocadas no sistema até atingir a temperatura final de equilíbrio ($T_{eq}$) é rigorosamente igual a zero:

$$\sum_{i=1}^n Q_i = Q_1 + Q_2 + Q_3 + \dots + Q_n = 0$$

Para utilizar essa relação sem confusão, adota-se a convenção de sinais padrão da termodinâmica:

- **Calor Recebido ou Absorvido ($Q > 0$):** Ocorre quando um corpo tem sua temperatura elevada ou absorve energia para mudar de estado físico (como fusão ou vaporização). O calor entra no corpo.

- **Calor Cedido ou Liberado ($Q < 0$):** Ocorre quando um corpo é resfriado ou libera energia para mudar de estado físico (como solidificação ou condensação). O calor sai do corpo.

Em termos práticos e intuitivos, a conservação de energia pode ser expressa igualando os módulos das quantidades trocadas:

$$|Q_{\text{cedido}}| = |Q_{\text{recebido}}|$$

Isso garante que a quantidade de joules ou calorias que sai dos corpos mais quentes é exatamente a mesma que entra nos corpos mais frios.

---

### Calor Sensível e a Equação Fundamental da Calorimetria

Damos o nome de **Calor Sensível** à quantidade de energia térmica trocada por um corpo que provoca exclusivamente a variação de sua temperatura, sem alterar o seu estado físico de agregação (sem passar por fusão, solidificação ou ebulição).

O termo "sensível" foi adotado historicamente porque essa variação de energia pode ser detectada e sentida pelos nossos sentidos ou registrada diretamente pela variação da coluna de um termômetro.

Experimentos demonstram que a quantidade de calor sensível ($Q$) necessária para aquecer ou resfriar um corpo depende diretamente de três fatores:

1. Da **massa** ($m$) da amostra sob estudo;
2. Do **material** do qual a amostra é constituída;
3. Da **variação de temperatura** ($\Delta T$) sofrida.

Essa relação é expressa pela **Equação Fundamental da Calorimetria**:

$$Q = m \cdot c \cdot \Delta T$$

Onde cada grandeza representa:
- $Q$ é a quantidade de calor sensível trocada (medida em calorias, $\text{cal}$, ou em joules, $\text{J}$);
- $m$ é a massa da amostra (em gramas, $\text{g}$, ou quilogramas, $\text{kg}$);
- $c$ é o calor específico do material;
- $\Delta T = T_f - T_i$ é a variação de temperatura (em $^\circ\text{C}$ ou em $\text{K}$).

Se o corpo recebe calor, a temperatura final é maior que a inicial ($T_f > T_i$), resultando em $\Delta T > 0$ e $Q > 0$. Se o corpo cede calor, a temperatura final é menor que a inicial ($T_f < T_i$), resultando em $\Delta T < 0$ e $Q < 0$.

---

### Capacidade Térmica e Calor Específico

A partir da equação fundamental, definem-se duas grandezas essenciais para analisar o comportamento térmico dos materiais:

#### 1. Capacidade Térmica ($C$)

A Capacidade Térmica mede a quantidade de calor que um corpo inteiro precisa receber ou perder para que a sua temperatura varie em exatamente 1 unidade ($1^\circ\text{C}$ ou $1\text{ K}$).

Trata-se de uma propriedade extensiva, pois depende tanto do material quanto da quantidade de matéria existente no objeto:

$$C = \frac{Q}{\Delta T} = m \cdot c$$

No Sistema Internacional (SI), a capacidade térmica é expressa em joules por kelvin ($\text{J/K}$) ou joules por grau Celsius ($\text{J/}^\circ\text{C}$). No dia a dia escolar, é muito comum a unidade caloria por grau Celsius ($\text{cal/}^\circ\text{C}$).

Um bloco de ferro de 10 kg tem capacidade térmica dez vezes maior do que um prego de ferro de 1 kg. O bloco precisa absorver muito mais calor para aquecer os mesmos $5^\circ\text{C}$.

#### 2. Calor Específico ($c$)

O Calor Específico representa a capacidade térmica por unidade de massa de um determinado material. É uma propriedade intensiva, que depende exclusivamente da substância e da fase em que ela se encontra:

$$c = \frac{C}{m} = \frac{Q}{m \cdot \Delta T}$$

No SI, o calor específico é medido em joules por quilograma-kelvin ($\text{J}/(\text{kg}\cdot\text{K})$). Na prática escolar, a unidade mais usada é a caloria por grama-grau Celsius ($\text{cal}/(\text{g}\cdot^\circ\text{C})$).

O calor específico funciona como uma espécie de "inércia térmica". Substâncias com calor específico elevado demoram mais para aquecer e também demoram mais para esfriar, pois necessitam de grandes trocas de calor para pequenas variações de temperatura.

Substâncias com calor específico baixo, como a maioria dos metais, aquecem e esfriam com muita rapidez quando recebem ou perdem pequenas quantidades de energia.

#### O Comportamento Térmico Singular da Água

A água líquida possui um calor específico excepcionalmente alto em comparação com quase todos os outros materiais da natureza:

$$c_{\text{água}} \approx 1{,}00 \text{ cal}/(\text{g}\cdot^\circ\text{C}) \approx 4186 \text{ J}/(\text{kg}\cdot\text{K})$$

Para efeito de comparação, veja os valores aproximados de alguns materiais comuns:
- Areia / Sílica: $c \approx 0{,}20\text{ cal}/(\text{g}\cdot^\circ\text{C})$;
- Ferro: $c \approx 0{,}11\text{ cal}/(\text{g}\cdot^\circ\text{C})$;
- Cobre: $c \approx 0{,}09\text{ cal}/(\text{g}\cdot^\circ\text{C})$;
- Ouro: $c \approx 0{,}03\text{ cal}/(\text{g}\cdot^\circ\text{C})$.

Esse valor elevado da água deve-se às ligações de hidrogênio entre as suas moléculas. Grande parte da energia fornecida é usada primeiro para agitar e flexionar essas pontes de hidrogênio antes de aumentar diretamente a velocidade média de translação molecular.

Por causa dessa propriedade, grandes massas de água funcionam como excelentes moderadores climáticos no planeta, absorvendo calor durante o dia e liberando-o suavemente durante a noite.

#### O Equivalente Mecânico do Calor

Historicamente, a caloria foi criada antes de se compreender que calor é uma forma de energia mecânica. Definiu-se 1 caloria como a quantidade de calor necessária para elevar a temperatura de 1 grama de água de $14{,}5^\circ\text{C}$ para $15{,}5^\circ\text{C}$ sob pressão de 1 atmosfera.

Em 1843, James Prescott Joule realizou um experimento histórico demonstrando que o trabalho mecânico de pesos em queda que giravam pás dentro da água gerava aquecimento direto no líquido. Com isso, determinou-se a equivalência fundamental entre calor e energia mecânica:

$$1 \text{ cal} \approx 4{,}186 \text{ J}$$

---

### Calor Latente e as Mudanças de Estado Físico

Quando a energia térmica fornecida a um corpo puro sob pressão constante é utilizada para mudar o seu estado físico (como transformar gelo em água líquida ou água em vapor), a sua temperatura não varia ($\Delta T = 0$).

Essa energia envolvida nas mudanças de estado físico é denominada **Calor Latente**. A palavra *latente* vem do latim e significa "escondido", justamente porque essa troca energética não altera a leitura do termômetro enquanto a transição estiver acontecendo.

Em nível microscópico, o calor fornecido na fusão ou na ebulição não aumenta a velocidade média das moléculas. Em vez disso, essa energia é totalmente consumida para romper as ligações e atrações intermoleculares que mantêm as partículas na estrutura da fase anterior, alterando a energia potencial de configuração entre elas.

A quantidade de calor latente ($Q$) necessária para mudar de fase uma massa $m$ de uma substância pura é dada pela relação:

$$Q = m \cdot L$$

Onde $L$ é o calor latente específico da transformação, medido em $\text{cal/g}$ ou no SI em $\text{J/kg}$.

As mudanças de estado físico dividem-se em dois tipos de processos térmicos:

1. **Processos Endotérmicos ($L > 0$):** O sistema absorve calor do meio externo para afastar as partículas e vencer atrações mútuas:
   - **Fusão ($L_f$):** Passagem do sólido para o líquido. Para a água a $0^\circ\text{C}$ sob 1 atm, temos $L_f = +80\text{ cal/g} \approx +3{,}34 \times 10^5\text{ J/kg}$.
   - **Vaporização ou Ebulição ($L_v$):** Passagem do líquido para o gasoso. Para a água a $100^\circ\text{C}$ sob 1 atm, temos $L_v = +540\text{ cal/g} \approx +2{,}26 \times 10^6\text{ J/kg}$.
   - **Sublimação direta:** Passagem direta do sólido para o gasoso.

2. **Processos Exotérmicos ($L < 0$):** O sistema cede calor para o meio externo para que as atrações intermoleculares reorganizem a fase mais densa:
   - **Solidificação ($L_s$):** Passagem do líquido para o sólido. Pelo princípio da conservação da energia em processos reversíveis, $L_s = -L_f$. Para a água, $L_s = -80\text{ cal/g}$.
   - **Condensação ou Liquefação ($L_c$):** Passagem do gasoso para o líquido. Tem-se $L_c = -L_v$. Para o vapor de água, $L_c = -540\text{ cal/g}$.
   - **Sublimação inversa ou Deposição:** Passagem direta do gasoso para o sólido.

Note que o valor de $L_v$ da água ($540\text{ cal/g}$) é quase sete vezes maior que o valor de $L_f$ ($80\text{ cal/g}$). Isso ocorre porque na fusão o arranjo rígido do gelo apenas se desfaz parcialmente, mantendo as moléculas ainda próximas no estado líquido. Já na vaporização, as moléculas precisam romper praticamente todas as suas ligações de hidrogênio e se afastar consideravelmente, exigindo uma quantidade de energia muito maior.

---

### Curvas de Aquecimento e Resfriamento

Uma forma clara de visualizar o comportamento térmico completo de uma substância é por meio das **Curvas de Aquecimento e Resfriamento**. Esses gráficos mostram a temperatura ($T$) da substância em função do calor recebido ($Q$) ou do tempo decorrido ($t$), considerando uma taxa constante de aquecimento.

Em um gráfico típico de aquecimento de uma substância pura sob pressão constante, observa-se a alternância entre dois tipos de trechos:

#### 1. Rampas Inclinadas (Fases Homogêneas)
Representam as etapas em que a substância está em um único estado físico (sólido, líquido ou gás) e está sofrendo variação de temperatura. Nesses trechos atua o **Calor Sensível** ($Q = m \cdot c \cdot \Delta T$).

A inclinação da reta no gráfico representa a taxa de variação da temperatura em relação ao calor recebido:

$$\text{Inclinação} = \frac{\Delta T}{Q} = \frac{1}{m \cdot c} = \frac{1}{C}$$

Essa relação revela uma regra visual direta: quanto maior for o calor específico da substância em determinada fase, menor será a inclinação da reta correspondente.

Como o calor específico do gelo ($c_{gelo} \approx 0{,}50\text{ cal}/(\text{g}\cdot^\circ\text{C})$) e o do vapor ($c_{vapor} \approx 0{,}48\text{ cal}/(\text{g}\cdot^\circ\text{C})$) são aproximadamente metade do calor específico da água líquida ($c_{água} \approx 1{,}00\text{ cal}/(\text{g}\cdot^\circ\text{C})$), as rampas do gelo e do vapor sobem com o dobro da inclinação em comparação com a rampa da água líquida.

#### 2. Patamares Horizontais (Mudanças de Estado Físico)
Representam os intervalos em que duas fases coexistem em equilíbrio (sólido com líquido na fusão, ou líquido com vapor na ebulição). Nesses trechos atua o **Calor Latente** ($Q = m \cdot L$).

Durante toda a mudança de fase de uma substância pura sob pressão constante, a temperatura permanece perfeitamente estável ($\Delta T = 0$). Por isso, o gráfico apresenta uma linha totalmente horizontal (inclinação nula).

O comprimento horizontal desse patamar indica a quantidade total de calor necessária para completar a transição de toda a massa presente no recipiente ($Q_{\text{patamar}} = m \cdot L$).

---

### Calorimetria Experimental: Calorímetros Ideais e Reais

Em laboratório, os experimentos de trocas térmicas são realizados dentro de recipientes térmicos projetados para minimizar as perdas de calor com o ambiente externo, chamados de **calorímetros**.

Um calorímetro típico utiliza paredes duplas, isolamento térmico (como isopor ou câmaras de ar/vácuo) e tampa bem vedada, além de acomodar um termômetro e uma haste para agitar e homogeneizar a mistura líquida.

Na análise dos problemas de Física, os calorímetros são classificados em duas categorias:

#### 1. Calorímetro Ideal
É uma aproximação teórica na qual o recipiente é considerado perfeitamente isolado e possui **capacidade térmica desprezível** ($C_{\text{cal}} \approx 0$).

Nessa situação simplificada, o próprio recipiente e seus acessórios não absorvem nem cedem calor significativo para as substâncias nele colocadas. Apenas os corpos misturados em seu interior participam da conta:

$$\sum Q_{\text{corpos}} = 0$$

#### 2. Calorímetro Real
Na prática real de laboratório, as paredes internas do recipiente, a ponta do termômetro e a haste agitadora são feitos de matéria e, portanto, trocam calor ativamente com os líquidos e corpos adicionados até que todo o conjunto chegue à mesma temperatura final.

Um calorímetro real possui **capacidade térmica mensurável** ($C_{\text{cal}} > 0$). Por isso, ele deve ser incluído obrigatoriamente como um participante ativo da troca térmica, com temperatura inicial igual à do líquido que já estava nele antes da introdução dos novos corpos:

$$\sum Q = Q_1 + Q_2 + \dots + Q_n + Q_{\text{cal}} = 0$$

O calor trocado pelo calorímetro é calculado por:

$$Q_{\text{cal}} = C_{\text{cal}} \cdot \Delta T_{\text{cal}} = C_{\text{cal}} \cdot (T_{eq} - T_{\text{inicial, cal}})$$

#### O Conceito de Equivalente em Água ($m_e$)

Para simplificar a resolução de exercícios experimentais, utiliza-se com frequência o artifício do **Equivalente em Água do Calorímetro ($m_e$)**.

O equivalente em água é a massa hipotética de água pura que absorveria ou cederia exatamente a mesma quantidade de calor que o calorímetro para sofrer a mesma variação de temperatura:

$$C_{\text{cal}} = m_e \cdot c_{\text{água}} \implies m_e = \frac{C_{\text{cal}}}{c_{\text{água}}}$$

Por exemplo, se um calorímetro possui capacidade térmica $C_{\text{cal}} = 30\text{ cal/}^\circ\text{C}$ e adotamos $c_{\text{água}} = 1{,}00\text{ cal}/(\text{g}\cdot^\circ\text{C})$, o seu equivalente em água é de $m_e = 30\text{ g}$.

Isso significa que, nos cálculos matemáticos, basta somar $30\text{ g}$ fictícios de água líquida à massa real de água que já estava no recipiente, tratando o calorímetro como se fosse apenas mais uma porção de água fria ou quente.

---

## Exemplos (Na Prática)

A seguir, apresentamos quatro situações-problema resolvidas em detalhes, mostrando como aplicar os conceitos de conservação da energia e calorimetria com método e organização.

---

### Exemplo 1: Determinação do Calor Específico de um Metal em Calorímetro Real

Um estudante de Ensino Médio realiza um experimento no laboratório de Física para descobrir o calor específico de uma peça metálica de massa $m_{\text{met}} = 250\text{ g}$. 

A peça é colocada em um recipiente com água fervente a $100{,}0^\circ\text{C}$ até que sua temperatura se estabilize totalmente nesse valor ($T_{\text{met}} = 100{,}0^\circ\text{C}$).

Em seguida, o estudante prepara um calorímetro real com capacidade térmica calibrada de $C_{\text{cal}} = 24{,}0\text{ cal/}^\circ\text{C}$, contendo $m_{\text{água}} = 180{,}0\text{ g}$ de água à temperatura inicial de $T_0 = 20{,}0^\circ\text{C}$. A peça aquecida é rapidamente transferida para dentro do calorímetro e a tampa é fechada.

Após agitar suavemente a mistura para distribuir o calor de modo uniforme, o termômetro registra a estabilização do conjunto na temperatura final de equilíbrio $T_{eq} = 28{,}0^\circ\text{C}$.

Adotando $c_{\text{água}} = 1{,}00\text{ cal}/(\text{g}\cdot^\circ\text{C})$ e considerando as perdas externas desprezíveis durante a transferência rápida:
1. Monte a equação de balanço térmico do sistema.
2. Calcule o calor específico da peça metálica em $\text{cal}/(\text{g}\cdot^\circ\text{C})$ e em unidades do SI ($\text{J}/(\text{kg}\cdot\text{K})$).

#### Resolução Passo a Passo:

**Passo 1: Organizar os dados conhecidos:**
- Metal: $m_{\text{met}} = 250\text{ g}$, $T_{\text{inicial, met}} = 100{,}0^\circ\text{C}$, $c_{\text{met}} = ?$
- Água: $m_{\text{água}} = 180{,}0\text{ g}$, $T_{\text{inicial, água}} = 20{,}0^\circ\text{C}$, $c_{\text{água}} = 1{,}00\text{ cal}/(\text{g}\cdot^\circ\text{C})$
- Calorímetro real: $C_{\text{cal}} = 24{,}0\text{ cal/}^\circ\text{C}$, $T_{\text{inicial, cal}} = 20{,}0^\circ\text{C}$
- Temperatura final de equilíbrio de todos os componentes: $T_{eq} = 28{,}0^\circ\text{C}$.

**Passo 2: Escrever a equação de conservação da energia:**
Como o sistema é isolado, a soma das quantidades de calor trocadas deve ser nula:
$$Q_{\text{met}} + Q_{\text{água}} + Q_{\text{cal}} = 0$$

**Passo 3: Calcular cada parcela de calor individualmente:**
- Calor cedido pela peça de metal ao resfriar de $100{,}0^\circ\text{C}$ para $28{,}0^\circ\text{C}$:
  $$Q_{\text{met}} = m_{\text{met}} \cdot c_{\text{met}} \cdot (T_{eq} - T_{\text{inicial, met}})$$
  $$Q_{\text{met}} = 250 \cdot c_{\text{met}} \cdot (28{,}0 - 100{,}0) = 250 \cdot c_{\text{met}} \cdot (-72{,}0) = -18000 \cdot c_{\text{met}}$$

- Calor recebido pela água líquida ao aquecer de $20{,}0^\circ\text{C}$ para $28{,}0^\circ\text{C}$:
  $$Q_{\text{água}} = m_{\text{água}} \cdot c_{\text{água}} \cdot (T_{eq} - T_{\text{inicial, água}})$$
  $$Q_{\text{água}} = 180{,}0 \cdot 1{,}00 \cdot (28{,}0 - 20{,}0) = 180{,}0 \cdot 8{,}0 = +1440{,}0\text{ cal}$$

- Calor recebido pelo calorímetro ao aquecer de $20{,}0^\circ\text{C}$ para $28{,}0^\circ\text{C}$:
  $$Q_{\text{cal}} = C_{\text{cal}} \cdot (T_{eq} - T_{\text{inicial, cal}})$$
  $$Q_{\text{cal}} = 24{,}0 \cdot (28{,}0 - 20{,}0) = 24{,}0 \cdot 8{,}0 = +192{,}0\text{ cal}$$

**Passo 4: Substituir na equação geral e isolar o calor específico:**
$$-18000 \cdot c_{\text{met}} + 1440{,}0 + 192{,}0 = 0$$
$$-18000 \cdot c_{\text{met}} + 1632{,}0 = 0$$
$$18000 \cdot c_{\text{met}} = 1632{,}0$$
$$c_{\text{met}} = \frac{1632{,}0}{18000} \approx 0{,}0907\text{ cal}/(\text{g}\cdot^\circ\text{C})$$

**Passo 5: Converter para o Sistema Internacional (SI):**
Sabemos que $1\text{ cal} \approx 4{,}186\text{ J}$, $1\text{ g} = 10^{-3}\text{ kg}$ e que o intervalo de $1^\circ\text{C}$ equivale a $1\text{ K}$:
$$c_{\text{met}} = 0{,}09067 \times 4186 \approx 379{,}5\text{ J}/(\text{kg}\cdot\text{K})$$

**Comentário Físico:** O resultado obtido ($c \approx 0{,}091\text{ cal}/(\text{g}\cdot^\circ\text{C})$) é muito próximo do valor tabelado para o latão e o cobre ($c \approx 0{,}092\text{ cal}/(\text{g}\cdot^\circ\text{C})$), indicando que a peça é provavelmente feita de latão. Se o aluno tivesse esquecido de incluir o calorímetro no cálculo, acharia erroneamente $c_{\text{met}} = \frac{1440}{18000} = 0{,}080\text{ cal}/(\text{g}\cdot^\circ\text{C})$, cometendo um erro experimental de quase 12%.

---

### Exemplo 2: Troca Térmica com Mudança Parcial de Fase (Diagnóstico de Equilíbrio)

Em um recipiente de capacidade térmica desprezível e termicamente isolado, misturam-se $m_{\text{gelo}} = 200{,}0\text{ g}$ de gelo a $T_{\text{gelo}} = -15{,}0^\circ\text{C}$ com $m_{\text{água}} = 300{,}0\text{ g}$ de água líquida a $T_{\text{água}} = 25{,}0^\circ\text{C}$.

Dados físicos:
- Calor específico do gelo: $c_{\text{gelo}} = 0{,}50\text{ cal}/(\text{g}\cdot^\circ\text{C})$
- Calor específico da água: $c_{\text{água}} = 1{,}00\text{ cal}/(\text{g}\cdot^\circ\text{C})$
- Calor latente de fusão do gelo: $L_f = 80{,}0\text{ cal/g}$

Determine o estado final do sistema: qual é a temperatura final de equilíbrio ($T_{eq}$) e quais são as massas finais de gelo e de água líquida?

#### Resolução Passo a Passo:

**Passo 1: Análise Prévia das Trocas de Calor (Diagnóstico Energético):**
Em problemas com gelo e água, nunca se deve supor logo de início que a temperatura final é maior que zero ou que todo o gelo vai derreter. É indispensável calcular se a água quente tem calor suficiente para provocar a fusão total do gelo.

Para isso, fazemos uma checagem de referência na temperatura crítica de fusão ($0{,}0^\circ\text{C}$).

**Passo 2: Calor para aquecer todo o gelo de $-15{,}0^\circ\text{C}$ até $0{,}0^\circ\text{C}$:**
$$Q_1 = m_{\text{gelo}} \cdot c_{\text{gelo}} \cdot (0{,}0 - T_{\text{gelo}})$$
$$Q_1 = 200{,}0 \cdot 0{,}50 \cdot (0{,}0 - (-15{,}0)) = 200{,}0 \cdot 0{,}50 \cdot 15{,}0 = +1500{,}0\text{ cal}$$

**Passo 3: Calor máximo que a água líquida pode liberar ao resfriar até $0{,}0^\circ\text{C}$:**
$$Q_2 = m_{\text{água}} \cdot c_{\text{água}} \cdot (0{,}0 - T_{\text{água}})$$
$$Q_2 = 300{,}0 \cdot 1{,}00 \cdot (0{,}0 - 25{,}0) = 300{,}0 \cdot 1{,}00 \cdot (-25{,}0) = -7500{,}0\text{ cal}$$
Ou seja, a água líquida consegue ceder no máximo $7500{,}0\text{ cal}$ em módulo.

**Passo 4: Verificar quanto calor sobra para a fusão:**
A água cede $7500{,}0\text{ cal}$ e o gelo consome $1500{,}0\text{ cal}$ para aquecer até $0{,}0^\circ\text{C}$. A energia que resta exclusivamente para derreter gelo é:
$$Q_{\text{disponível}} = 7500{,}0 - 1500{,}0 = 6000{,}0\text{ cal}$$

Como sobrou calor ($6000{,}0\text{ cal} > 0$), sabemos com certeza que todo o gelo atingiu $0{,}0^\circ\text{C}$ e que pelo menos uma parte dele vai derreter.

**Passo 5: Calcular o calor necessário para fundir TODO o bloco de gelo:**
$$Q_{\text{fusão total}} = m_{\text{gelo}} \cdot L_f = 200{,}0 \cdot 80{,}0 = 16000{,}0\text{ cal}$$

**Passo 6: Diagnóstico da situação física:**
Comparamos a energia que sobrou com a energia necessária para derreter todo o gelo:
$$Q_{\text{disponível}} = 6000{,}0\text{ cal} < Q_{\text{fusão total}} = 16000{,}0\text{ cal}$$

Como a energia disponível ($6000{,}0\text{ cal}$) é menor do que a energia necessária para fundir todo o gelo ($16000{,}0\text{ cal}$), o calor fornecido pela água líquida acaba antes que todo o bloco derreta.

Portanto:
- O processo para no meio da fusão;
- Gelo e água líquida permanecem coexistindo no equilíbrio;
- Em presença simultânea de gelo fundente e água sob 1 atm, a temperatura de equilíbrio é obrigatoriamente:
  $$T_{eq} = 0{,}0^\circ\text{C}$$

**Passo 7: Calcular a massa de gelo que efetivamente derreteu ($m_{\text{derretida}}$):**
$$Q_{\text{disponível}} = m_{\text{derretida}} \cdot L_f$$
$$6000{,}0 = m_{\text{derretida}} \cdot 80{,}0$$
$$m_{\text{derretida}} = \frac{6000{,}0}{80{,}0} = 75{,}0\text{ g}$$

**Passo 8: Determinar as massas finais de cada componente:**
- Massa de gelo restante:
  $$m_{\text{gelo final}} = 200{,}0\text{ g} - 75{,}0\text{ g} = 125{,}0\text{ g}$$

- Massa total de água líquida final (água que já existia + gelo que derreteu):
  $$m_{\text{água final}} = 300{,}0\text{ g} + 75{,}0\text{ g} = 375{,}0\text{ g}$$

**Conclusão:** O sistema atinge o equilíbrio térmico exatamente a $0{,}0^\circ\text{C}$, restando uma mistura de $125{,}0\text{ g}$ de gelo e $375{,}0\text{ g}$ de água líquida.

---

### Exemplo 3: Balanço Térmico com Injeção de Vapor de Água a $100^\circ\text{C}$

Dentro de um calorímetro ideal e termicamente isolado, encontra-se uma mistura em equilíbrio térmico a $0{,}0^\circ\text{C}$ constituída por $m_{g0} = 100{,}0\text{ g}$ de gelo e $m_{a0} = 400{,}0\text{ g}$ de água líquida.

Deseja-se transformar toda essa mistura em água líquida pura aquecida a uma temperatura de equilíbrio de $T_{eq} = 50{,}0^\circ\text{C}$. Para isso, injeta-se vapor de água a $T_v = 100{,}0^\circ\text{C}$.

Calcule a massa $m_v$ de vapor de água que deve se condensar na mistura para que essa meta seja atingida.

Constantes térmicas:
- Calor latente de fusão do gelo: $L_f = 80{,}0\text{ cal/g}$
- Calor latente de condensação do vapor: $L_c = -540{,}0\text{ cal/g}$
- Calor específico da água líquida: $c_{\text{água}} = 1{,}00\text{ cal}/(\text{g}\cdot^\circ\text{C})$

#### Resolução Passo a Passo:

**Passo 1: Identificar os fluxos de calor envolvidos:**

*Processos que recebem calor (absorvem energia para aquecer e derreter):*
1. Fusão total dos $100{,}0\text{ g}$ de gelo a $0{,}0^\circ\text{C}$ ($Q_{\text{fusão}}$);
2. Aquecimento da água proveniente dessa fusão de $0{,}0^\circ\text{C}$ até $50{,}0^\circ\text{C}$;
3. Aquecimento dos $400{,}0\text{ g}$ de água que já estavam no recipiente de $0{,}0^\circ\text{C}$ até $50{,}0^\circ\text{C}$.

Podemos somar as massas de água líquida ($100\text{ g} + 400\text{ g} = 500{,}0\text{ g}$) em uma única conta de aquecimento.

*Processos que cedem calor (liberam energia ao condensar e esfriar):*
1. Condensação completa da massa $m_v$ de vapor a $100{,}0^\circ\text{C}$ ($Q_{\text{cond}}$);
2. Resfriamento dessa nova água líquida de $100{,}0^\circ\text{C}$ até $50{,}0^\circ\text{C}$ ($Q_{\text{resf}}$).

**Passo 2: Calcular a energia total que a mistura inicial precisa absorver:**
- Calor para fundir o gelo:
  $$Q_{\text{fusão}} = m_{g0} \cdot L_f = 100{,}0 \cdot 80{,}0 = +8000{,}0\text{ cal}$$

- Calor para aquecer toda a água resultante ($500{,}0\text{ g}$) de $0{,}0^\circ\text{C}$ a $50{,}0^\circ\text{C}$:
  $$Q_{\text{aquecimento}} = (m_{g0} + m_{a0}) \cdot c_{\text{água}} \cdot (50{,}0 - 0{,}0)$$
  $$Q_{\text{aquecimento}} = 500{,}0 \cdot 1{,}00 \cdot 50{,}0 = +25000{,}0\text{ cal}$$

- Total de calor necessário:
  $$Q_{\text{absorvido}} = 8000{,}0 + 25000{,}0 = +33000{,}0\text{ cal}$$

**Passo 3: Escrever o calor cedido pelo vapor em função de sua massa $m_v$:**
- Calor liberado na condensação do vapor a $100{,}0^\circ\text{C}$:
  $$Q_{\text{cond}} = m_v \cdot L_c = m_v \cdot (-540{,}0) = -540{,}0 \cdot m_v$$

- Calor liberado pela água formada ao resfriar de $100{,}0^\circ\text{C}$ para $50{,}0^\circ\text{C}$:
  $$Q_{\text{resf}} = m_v \cdot c_{\text{água}} \cdot (50{,}0 - 100{,}0) = m_v \cdot 1{,}00 \cdot (-50{,}0) = -50{,}0 \cdot m_v$$

- Total de calor cedido pelo vapor:
  $$Q_{\text{cedido}} = -540{,}0 \cdot m_v + (-50{,}0 \cdot m_v) = -590{,}0 \cdot m_v$$

**Passo 4: Aplicar o princípio de conservação da energia ($\sum Q = 0$):**
$$Q_{\text{absorvido}} + Q_{\text{cedido}} = 0$$
$$33000{,}0 + (-590{,}0 \cdot m_v) = 0$$
$$590{,}0 \cdot m_v = 33000{,}0$$
$$m_v = \frac{33000{,}0}{590{,}0} \approx 55{,}93\text{ g}$$

Arredondando para três algarismos significativos:
$$m_v \approx 55{,}9\text{ g}$$

**Comentário Físico:** Note a grande quantidade de calor fornecida pelo vapor: apenas $55{,}9\text{ g}$ de vapor conseguem derreter $100\text{ g}$ de gelo e aquecer meio quilo de água em $50^\circ\text{C}$. A maior parte dessa energia vem do calor latente de condensação ($540\text{ cal/g}$), o que explica por que queimaduras provocadas por vapor de água a $100^\circ\text{C}$ são muito mais graves do que queimaduras por água líquida fervente na mesma temperatura.

---

### Exemplo 4: Modelagem Energética de um Coletor Solar Residencial

Um sistema de aquecimento solar é montado no telhado de uma residência para aquecer água de banho. Os painéis solares têm uma área total de captação de $A = 4{,}00\text{ m}^2$. A intensidade da radiação solar que atinge os coletores é de $I = 750\text{ W/m}^2$, e o rendimento térmico do sistema na conversão dessa luz em calor útil para a água é $\eta = 70{,}0\%$.

A água fria entra na base dos coletores à temperatura contínua de $T_{\text{entrada}} = 18{,}0^\circ\text{C}$ e deve sair na parte superior à temperatura de $T_{\text{saída}} = 43{,}0^\circ\text{C}$.

Considerando a densidade da água como $\rho_{\text{água}} = 1{,}00\text{ kg/L}$ e seu calor específico como $c_{\text{água}} = 4186\text{ J}/(\text{kg}\cdot^\circ\text{C})$, determine:
1. A potência térmica útil entregue à água em watts ($\text{W}$).
2. A vazão contínua de água em litros por minuto ($\text{L/min}$) sob regime de funcionamento estável.

#### Resolução Passo a Passo:

**Passo 1: Calcular a potência solar total que atinge as placas ($P_{\text{solar}}$):**
A potência total incidente é calculada pela intensidade solar multiplicada pela área coletora:
$$P_{\text{solar}} = I \cdot A = 750\text{ W/m}^2 \times 4{,}00\text{ m}^2 = 3000\text{ W}$$

**Passo 2: Calcular a potência térmica útil transferida à água ($P_{\text{útil}}$):**
Aplicando a eficiência do painel ($\eta = 70{,}0\%$):
$$P_{\text{útil}} = \eta \cdot P_{\text{solar}} = 0{,}700 \times 3000\text{ W} = 2100\text{ W} = 2100\text{ J/s}$$

Isso significa que o sistema entrega $2100\text{ J}$ de calor a cada segundo para a água em circulação.

**Passo 3: Relacionar a potência térmica com a vazão de massa:**
Potência térmica é a razão entre a quantidade de calor e o tempo decorrido:
$$P_{\text{útil}} = \frac{Q}{\Delta t}$$

Substituindo a equação do calor sensível ($Q = m \cdot c_{\text{água}} \cdot \Delta T$):
$$P_{\text{útil}} = \left(\frac{m}{\Delta t}\right) \cdot c_{\text{água}} \cdot (T_{\text{saída}} - T_{\text{entrada}})$$

A razão $\frac{m}{\Delta t} = Z_m$ é a vazão em massa (em quilogramas por segundo, $\text{kg/s}$).

**Passo 4: Calcular a variação de temperatura desejada ($\Delta T$):**
$$\Delta T = 43{,}0^\circ\text{C} - 18{,}0^\circ\text{C} = 25{,}0^\circ\text{C} = 25{,}0\text{ K}$$

**Passo 5: Calcular a vazão em massa ($Z_m$):**
$$2100 = Z_m \cdot 4186 \cdot 25{,}0$$
$$2100 = Z_m \cdot 104650$$
$$Z_m = \frac{2100}{104650} \approx 0{,}02007\text{ kg/s}$$

**Passo 6: Converter para litros por minuto ($\text{L/min}$):**
Como 1 kg de água corresponde a 1 litro, a vazão em volume é de aproximadamente $0{,}02007\text{ L/s}$.
Multiplicando por 60 segundos:
$$\Phi = 0{,}02007\text{ L/s} \times 60\text{ s/min} \approx 1{,}204\text{ L/min}$$

Arredondando para três algarismos significativos:
$$\Phi \approx 1{,}20\text{ L/min}$$

**Comentário Físico:** Se a bomba de circulação for regulada para bombear mais de $1{,}20\text{ L/min}$, a água passará mais rápido e sairá menos aquecida (abaixo de $43^\circ\text{C}$). Se o fluxo for reduzido, a água passará mais tempo em contato com o painel e atingirá temperaturas mais elevadas.

---

## Erros Comuns

A tabela abaixo sintetiza as principais confusões conceituais e operacionais cometidas no estudo da Calorimetria, juntamente com o raciocínio correto para evitá-las:

| Padrão de Erro | Explicação | Raciocínio Corretivo |
|---|---|---|
| Confundir Calor com Temperatura ou achar que corpos "possuem calor". | Dizer que "o casaco é quente" ou que "a água guardou muito calor", tratando o calor como uma propriedade estática de um corpo. | Corpos possuem energia interna e apresentam temperatura, mas nunca possuem calor. Calor é exclusivamente energia térmica em movimento de um corpo mais quente para outro mais frio. Casacos não produzem calor; funcionam como isolantes térmicos que reduzem o fluxo de calor do nosso corpo para o ambiente. |
| Tentar usar a fórmula $Q = m \cdot c \cdot \Delta T$ durante mudanças de estado físico. | Aplicar a fórmula de calor sensível na fusão ou na ebulição, multiplicando por uma variação de temperatura inexistente ($\Delta T = 0$), o que resultaria falsamente em zero. | Durante a fusão ou ebulição de uma substância pura sob pressão constante, a temperatura não varia ($\Delta T = 0$). Nessas etapas, deve-se usar obrigatoriamente a equação do calor latente: $Q = m \cdot L$. |
| Esquecer de incluir o calorímetro real nas contas de equilíbrio térmico. | Resolver problemas práticos considerando que o calorímetro é ideal, ignorando o calor absorvido pelas paredes internas e acessórios do aparelho. | Em calorímetros reais, as paredes internas e o termômetro trocam calor ativamente com os líquidos. É obrigatório somar o termo $Q_{\text{cal}} = C_{\text{cal}} \cdot \Delta T_{\text{cal}}$ ao balanço ou somar a massa do equivalente em água ($m_e$) à massa de água do recipiente. |
| Inverter sinais algébricos na equação $\sum Q = 0$. | Tentar colocar sinais negativos manuais antes da expressão de calor e ao mesmo tempo calcular a variação de temperatura como $T_{\text{maior}} - T_{\text{menor}}$, gerando inversões duplas de sinal. | Defina sempre a variação de temperatura como a temperatura final menos a inicial: $\Delta T = T_{eq} - T_i$. A própria matemática se encarrega dos sinais: quem esfria gera naturalmente $\Delta T < 0$ e $Q < 0$, garantindo que a soma algébrica funcione perfeitamente. |
| Supor que todo o gelo sempre derrete em misturas com água morna. | Montar as equações assumindo que a temperatura final é positiva sem antes conferir se a água tem calor suficiente para derreter o gelo. | Faça sempre uma checagem prévia com referência a $0^\circ\text{C}$: calcule o calor máximo que a água líquida pode liberar até $0^\circ\text{C}$ e compare com o calor necessário para aquecer e derreter o gelo. Se o calor for insuficiente, o equilíbrio estabiliza-se em $0^\circ\text{C}$ com gelo e água juntos. |

---

## Conexões Interdisciplinares

O estudo das trocas de calor conecta-se diretamente com temas de outras disciplinas e aplicações do cotidiano, de acordo com as competências da BNCC (BRASIL, 2018):

### Biologia e Saúde Humana (Termorregulação e Homeostase)

O corpo humano precisa manter a temperatura dos seus órgãos vitais em uma faixa muito estreita, entre $36{,}5^\circ\text{C}$ e $37{,}0^\circ\text{C}$, para que as enzimas celulares funcionem corretamente.

Durante a prática de exercícios físicos ou em dias de calor intenso, o organismo produz suor para se resfriar. A eficiência desse resfriamento baseia-se diretamente no alto valor do calor latente de vaporização da água corporal ($L_v \approx 580\text{ cal/g}$ à temperatura corporal).

Ao evaporar na superfície da pele, cada grama de suor retira centenas de calorias diretamente da corrente sanguínea superficial, resfriando o corpo.

Em ambientes com umidade relativa do ar muito próxima de 100%, o suor não consegue evaporar com facilidade porque o ar já está saturado de vapor de água. O suor apenas escorre pela pele sem evaporar, reduzindo drasticamente o resfriamento e aumentando o risco de hipertermia (elevação perigosa da temperatura corporal).

### Geografia e Climatologia (Brisa Marítima e Efeito Moderador da Água)

A grande diferença entre o calor específico da água ($1{,}00\text{ cal}/(\text{g}\cdot^\circ\text{C})$) e o do solo e rochas ($0{,}19\text{ cal}/(\text{g}\cdot^\circ\text{C})$) explica os principais fenômenos climáticos do nosso planeta:

- **Maritimidade:** Em cidades litorâneas, o oceano atua como um regulador térmico. A água absorve grandes quantidades de calor solar durante o dia sem esquentar muito e libera esse calor lentamente durante a noite. Como resultado, a diferença entre a temperatura máxima do dia e a mínima da noite (amplitude térmica) é pequena.

- **Continentalidade:** No interior dos continentes e em regiões desérticas, a terra esquenta muito rápido durante o dia e esfria igualmente rápido durante a noite, gerando variações extremas de temperatura no mesmo dia.

Essa diferença gera também as **brisas litorâneas**:
- De dia, a terra aquece mais rápido que o mar. O ar sobre a terra esquenta, torna-se menos denso e sobe, criando uma região de baixa pressão que atrai o ar fresco vindo do mar (brisa marítima).
- À noite, a terra resfria mais rápido do que o mar, que ainda retém calor. O ar sobre o mar fica mais aquecido e sobe, invertendo o fluxo de vento, que passa a soprar da terra em direção ao oceano (brisa terrestre).

### Química e Termoquímica (Entalpia e Forças Intermoleculares)

A calorimetria é a ferramenta experimental fundamental da Química para medir o calor de reações químicas ($\Delta H$), como o calor liberado na queima de alimentos e combustíveis (calor de combustão), por meio de aparelhos como a bomba calorimétrica.

Além disso, os valores do calor latente de substâncias puras revelam a intensidade das forças que mantêm as moléculas unidas:
- Substâncias formadas por moléculas com atrações fracas (como gases nobres e derivados do petróleo como metano e propano) vaporizam em temperaturas muito baixas e exigem pouco calor latente.
- Substâncias que possuem fortes pontes de hidrogênio (como a água e o álcool) necessitam de muito mais calor para romper essas ligações e passar do estado líquido para o gasoso.

### Engenharia e Sustentabilidade (Trocadores de Calor e Refrigeração)

Na engenharia industrial e na geração de energia sustentável, o controle das trocas de calor é decisivo para a eficiência de usinas solares térmicas, usinas termelétricas e sistemas de ar-condicionado.

Nos aparelhos de refrigeração modernos (geladeiras e condicionadores de ar), fluidos refrigerantes circulam continuamente em um ciclo fechado. No evaporador interno, o fluido passa por vaporização absorvendo calor do ambiente que se quer resfriar. No condensador externo (aquela serpentina quente atrás da geladeira ou a unidade externa do ar-condicionado), o fluido condensa e libera esse calor para o ar externo.

A escolha de substâncias com calor latente adequado permite que o equipamento transporte grandes quantidades de energia térmica com baixo consumo de energia elétrica pelo compressor.

---

## Resumo para Revisão

- **Definição de Calor:** Calor não é algo que os corpos guardam, mas energia térmica em movimento através das fronteiras de um sistema, causada exclusivamente por uma diferença de temperatura ($\Delta T$). O fluxo espontâneo sempre vai do corpo mais quente para o mais frio até atingir o equilíbrio térmico.
- **Princípio das Trocas de Calor:** Em sistemas termicamente isolados do ambiente, a energia total se conserva. A soma de todas as quantidades de calor trocadas é igual a zero: $\sum Q = Q_1 + Q_2 + \dots + Q_n = 0$, o que equivale a $|Q_{\text{cedido}}| = |Q_{\text{recebido}}|$.
- **Calor Sensível ($Q = m \cdot c \cdot \Delta T$):** É a energia que provoca exclusivamente variação de temperatura, sem mudar o estado físico. A capacidade térmica do corpo é $C = \frac{Q}{\Delta T} = m \cdot c$ e o calor específico do material é $c$. A água possui calor específico muito alto ($1{,}00\text{ cal}/(\text{g}\cdot^\circ\text{C})$), funcionando como regulador térmico natural.
- **Calor Latente ($Q = m \cdot L$):** É a energia trocada durante a mudança de estado físico de substâncias puras sob pressão constante, ocorrendo sem alteração de temperatura ($\Delta T = 0$). O calor latente é positivo em mudanças endotérmicas (fusão e vaporização) e negativo em mudanças exotérmicas (solidificação e condensação).
- **Calorímetros e Diagnóstico:** Em calorímetros reais, deve-se incluir a troca térmica do recipiente ($Q_{\text{cal}} = C_{\text{cal}} \cdot \Delta T_{\text{cal}}$) ou o seu equivalente em água ($m_e$). Em problemas envolvendo misturas com gelo e água, nunca suponha a temperatura final sem antes calcular se a energia disponível é suficiente para completar a mudança de fase.
- [Próximo Objeto do Currículo: Propagação de Calor e Mecanismos de Transferência Térmica](fis2-c04-obj3-propagacao-calor.md)

---

## Referências

- BRASIL. Ministério da Educação. Base Nacional Comum Curricular: Educação é a Base (Ensino Médio). Brasília: MEC/SEB, 2018.
- HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. Fundamentos de Física: Gravitação, Ondas e Termodinâmica. v. 2. 10. ed. Rio de Janeiro: LTC, 2016.
- HEWITT, Paul G. Física Conceitual. 12. ed. Porto Alegre: Bookman, 2015.
- RAMALHO, Francisco; FERRARO, Nicolau Gilberto; TOLEDO, Paulo Antônio de. Os Fundamentos da Física: Termologia, Óptica e Ondas. v. 2. 11. ed. São Paulo: Moderna, 2016.
- SEARS, Francis Weston; ZEMANSKY, Mark Waldo; YOUNG, Hugh D.; FREEDMAN, Roger A. Física II: Termodinâmica e Ondas. 14. ed. São Paulo: Pearson Education do Brasil, 2016.
- TIPLER, Paul Allen; MOSCA, Gene. Física para Cientistas e Engenheiros: Mecânica, Oscilações e Ondas, Termodinâmica. v. 1. 6. ed. Rio de Janeiro: LTC, 2009.

---

> **Nota do Arquiteto:** Este e-book é 100% teórico e adota o protocolo de densificação acadêmica e microaprendizagem isolada para a modelagem RAG do LLM. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`fis2-c04-obj2-trocas-de-calor-exercicios.md`) utilizando a skill **Exercise Creator**.

---
série: "2ª Série"
disciplina: "Física"
unidade_temática: "Termologia"
objeto_de_conhecimento: "Calor Sensível e Capacidade Térmica"
habilidades: "EM13CNT101, EM13CNT102, EM13CNT301"
pré-requisitos: "Temperatura, Equilíbrio Térmico e Escalas Termométricas"
nível_dificuldade: "Intermediário"
tempo_estimado_de_leitura: "35 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Calor Sensível", "Capacidade Térmica", "Calor Específico", "Equação Fundamental da Calorimetria", "Caloria", "Joule", "Equivalente Mecânico do Calor"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC); HALLIDAY, D.; RESNICK, R.; WALKER, J. Fundamentos de Física, v. 2, 2016; TIPLER, P. A.; MOSCA, G. Física para Cientistas e Engenheiros, v. 1, 2009; SEARS, F. W.; ZEMANSKY, M. W.; YOUNG, H. D.; FREEDMAN, R. A. Física II: Termodinâmica e Ondas, 2016; RAMALHO, F.; FERRARO, N. G.; TOLEDO, P. A. Os Fundamentos da Física, v. 2, 2016."
---

# Calor Sensível e Capacidade Térmica

## Conceitos

### 1. Evolução Epistemológica e Natureza Ontológica do Calor
A compreensão científica a respeito da natureza do calor percorreu um longo caminho histórico antes de atingir a formulação termodinâmica contemporânea. Durante o século XVIII e os primeiros decênios do século XIX, prevaleceu na comunidade científica a denominada teoria do calórico (Sears et al., 2016, p. 176). Sob essa perspectiva mecanicista clássica, idealizada inclusive por químicos eminentes da época, o calor era concebido como uma substância material fluida, sutil, invisível, sem massa mensurável e indestrutível. Supunha-se que esse fluido impregnava os interstícios atômicos dos corpos materiais e fluía espontaneamente dos corpos mais quentes para os corpos mais frios, em virtude de uma repulsão mútua entre as partículas do próprio calórico.

A superação gradual da teoria do calórico teve início com as observações empíricas conduzidas por Benjamin Thompson, conhecido como Conde Rumford, em 1798. Ao supervisionar o processo de usinagem e perfuração de canhões de bronze nos arsenais de Munique, Rumford observou que o atrito constante entre a broca perfuradora de aço e o canhão de bronze liberava quantidades virtualmente inesgotáveis de calor. Se o calor fosse uma substância material contida no interior do metal, o suprimento desse fluido deveria se esgotar após perfurações contínuas, o que não ocorria. Thompson demonstrou experimentalmente que a quantidade de calor gerada dependia exclusivamente do trabalho mecânico realizado pela broca contra o atrito, postulando que o calor não era uma substância material, mas uma forma dinâmica de movimento microscópico (Halliday et al., 2016, p. 195).

A consolidação definitiva dessa nova interpretação termodinâmica ocorreu na década de 1840 através das investigações experimentais quantitativas de James Prescott Joule. Joule projetou um engenhoso aparato calorimétrico provido de pás giratórias imersas em água, acionadas pela queda controlada de contrapesos mecânicos sujeitos à aceleração da gravidade. Ao mensurar a perda de energia potencial gravitacional dos contrapesos e a subsequente elevação de temperatura da água líquida contida no calorímetro, Joule estabeleceu com rigor o denominado Equivalente Mecânico do Calor (Nussenzveig, 2014, p. 192). Esse experimento comprovou que a energia mecânica pode ser integralmente convertida em energia térmica, sepultando em definitivo o conceito de calórico e estabelecendo o calor como uma modalidade energética.

Modernamente, a Termologia define o calor não como uma entidade estática armazenável, mas estritamente como **energia térmica em trânsito**. O calor flui espontaneamente através das fronteiras de um sistema termodinâmico exclusivamente motivado por uma diferença de temperatura entre os corpos interagentes ou entre um sistema e sua vizinhança imediata (Tipler e Mosca, 2009, p. 602). Corpos materiais não "possuem calor" nem "armazenam calor"; os corpos materiais possuem massa e energia interna.

Para consolidar uma base teórica rigorosa, faz-se indispensável diferenciar três grandezas físicas que o senso comum frequentemente confunde:
1. **Energia Interna ($U$):** Representa a soma total de todas as energias cinéticas microscópicas (movimentos translacionais, rotacionais e vibracionais de átomos e moléculas) somadas às energias potenciais de interação intramolecular e intermolecular presentes no sistema. É uma função de estado, de caráter termodinâmico extensivo.
2. **Temperatura ($T$):** Grandeza macroscópica intensiva que mede estatisticamente o grau de agitação molecular médio por partícula de um sistema. Em um gás monoatômico ideal, por exemplo, a energia cinética média translacional de uma partícula relaciona-se diretamente com a temperatura termodinâmica absoluta por meio da expressão $\langle E_c 
angle = rac{3}{2} k_B T$, sendo $k_B$ a constante de Boltzmann.
3. **Calor ($Q$):** Energia térmica transitória que se propaga através das fronteiras de um sistema quando este se encontra em desequilíbrio térmico com seu meio externo ou com outro corpo, cessando assim que o equilíbrio térmico é alcançado.

### 2. Unidades de Medida e o Equivalente Mecânico do Calor
No Sistema Internacional de Unidades (SI), a unidade padrão de energia, trabalho e calor é o **Joule ($	ext{J}$)**. Não obstante a padronização do SI, a história da calorimetria legou à física e à química uma unidade tradicional amplamente utilizada: a **caloria ($	ext{cal}$)**.

Historicamente, a caloria foi definida como a quantidade de energia térmica necessária para elevar a temperatura de exatamente $1	ext{ g}$ de água destilada de $14,5^\circ	ext{C}$ para $15,5^\circ	ext{C}$ sob pressão atmosférica normal de $1	ext{ atm}$ (Ramalho et al., 2016, p. 78). Essa faixa específica de temperatura foi adotada em convenções internacionais porque o calor específico da água varia sutilmente com a temperatura, e o intervalo centrado em $15^\circ	ext{C}$ representa uma média representativa de suas propriedades térmicas.

A relação de equivalência quantitativa entre a caloria e o Joule, determinada contemporaneamente com altíssima exatidão metrológica, é dada por:
$$1	ext{ cal} pprox 4,186	ext{ J}$$
Nos cálculos teóricos do Ensino Médio e em avaliações de larga escala como o ENEM, adota-se com frequência as aproximações operacionais $1	ext{ cal} pprox 4,18	ext{ J}$ ou $1	ext{ cal} pprox 4,2	ext{ J}$, conforme indicado explicitamente no enunciado de cada problema (Brasil, 2018, p. 556).

Adicionalmente, utiliza-se o múltiplo quilocaloria ($1	ext{ kcal} = 1.000	ext{ cal} pprox 4.186	ext{ J}$). No domínio da Nutrição e da Fisiologia humana, o termo "Caloria" escrito com letra maiúscula (denominado Caloria alimentar ou grande caloria) equivale numericamente a uma quilocaloria:
$$1	ext{ Cal (alimentar)} = 1	ext{ kcal} = 1.000	ext{ cal} pprox 4,186 	imes 10^3	ext{ J}$$

### 3. Diferenciação Fenomenológica: Calor Sensível versus Calor Latente
Quando um corpo material absorve ou cede uma determinada quantidade de energia térmica através de trocas de calor com a sua vizinhança, o sistema físico responde macroscòpicamente através de duas manifestações fenomênicas distintas:
1. **Calor Sensível ($Q$ ou $Q_s$):** É a quantidade de energia térmica transferida cuja consequência exclusiva é a alteração da temperatura do corpo, sem que ocorra qualquer mudança no seu estado de agregação da matéria (estado físico sólido, líquido ou gasoso). O termo "sensível" advém da capacidade dos termômetros de "sentirem" e registrarem a variação da agitação térmica das partículas constituintes.
2. **Calor Latente ($Q_L$):** É a quantidade de energia térmica transferida durante uma transição de fase (como fusão, solidificação, vaporização ou condensação), processo no qual a temperatura do sistema permanece estritamente constante em substâncias puras sob pressão fixada. Nesse regime, a energia transferida atua na ruptura ou na formação de ligações intermoleculares, variando a energia potencial microscópica do sistema sem alterar a energia cinética média das moléculas.

O presente documento concentra-se especificamente na modelagem, deduções e propriedades do **Calor Sensível** e nos parâmetros físicos que governam a sua absorção e liberação pela matéria.

### 4. Capacidade Térmica ($C$): A Inércia Térmica do Corpo
A experiência cotidiana evidencia que corpos diferentes, mesmo quando submetidos a fontes idênticas de fornecimento térmico por intervalos de tempo equivalentes, sofrem elevações de temperatura substancialmente desiguais. Uma colher de metal esquenta com muito maior rapidez do que uma panela de cerâmica repleta de água quando ambas são submetidas a uma mesma chama. Para quantificar essa inércia térmica que um corpo macroscópico específico apresenta contra alterações em sua temperatura, define-se a grandeza **Capacidade Térmica ($C$)**.

A capacidade térmica de um corpo representa a razão quantitativa entre a quantidade de calor sensível ($Q$) transferida ao corpo e a variação de temperatura ($\Delta T$) resultante dessa transferência:
$$C = rac{Q}{\Delta T}$$
onde:
- $Q$ é a quantidade de calor absorvida ($Q > 0$) ou cedida ($Q < 0$) pelo corpo;
- $\Delta T = T_f - T_i$ é a variação de temperatura experimentada pelo corpo, expressa pela diferença entre a temperatura final ($T_f$) e a temperatura inicial ($T_i$).

A Capacidade Térmica é uma **grandeza física extensiva**. Isso significa que o seu valor depende não apenas da substância que constitui o objeto, mas também da sua quantidade de matéria, isto é, da sua massa total ($C \propto m$). Uma xícara de porcelana contendo $100	ext{ g}$ de água destilada possui uma capacidade térmica consideravelmente menor do que uma piscina contendo $50.000	ext{ litros}$ de água, embora a substância constituinte seja exatamente a mesma.

As unidades de medida da capacidade térmica são:
- No Sistema Internacional (SI): **Joule por Kelvin ($	ext{J/K}$)** ou **Joule por grau Celsius ($	ext{J/}^\circ	ext{C}$)**.
- Na Calorimetria tradicional: **caloria por grau Celsius ($	ext{cal/}^\circ	ext{C}$)**.

É de suma relevância salientar que, dado que a variação unitária na escala Celsius é rigorosamente idêntica à variação unitária na escala absoluta de Kelvin ($\Delta T(	ext{K}) = \Delta T(^\circ	ext{C})$), o valor numérico da capacidade térmica expresso em $	ext{J/K}$ coincide exatamente com o seu valor numérico em $	ext{J/}^\circ	ext{C}$:
$$1	ext{ J/K} = 1	ext{ J/}^\circ	ext{C}$$

Do ponto de vista físico, um corpo dotado de elevada capacidade térmica comporta-se como um verdadeiro "reservatório" ou amortecedor térmico: ele necessita absorver ou perder vultosas quantidades de energia térmica para exibir variações perceptíveis em sua temperatura. Reciprocamente, corpos de baixa capacidade térmica aquecem e resfriam com acentuada facilidade diante de pequenos influxos energéticos.

### 5. Calor Específico ($c$): A Propriedade Intrínseca da Substância
Enquanto a capacidade térmica ($C$) caracteriza um objeto particular em sua integridade anatômica e volumétrica, o **Calor Específico ($c$)** é uma **grandeza física intensiva** que caracteriza intrinsecamente a substância material da qual o corpo é feito, sendo totalmente independente da massa ou do formato da amostra analisada (Halliday et al., 2016, p. 198).

O calor específico define-se matematicamente como a capacidade térmica por unidade de massa da substância:
$$c = rac{C}{m} = rac{Q}{m \cdot \Delta T}$$
onde:
- $c$ é o calor específico do material;
- $C$ é a capacidade térmica do corpo constituído exclusivamente por esse material;
- $m$ é a massa total do corpo;
- $Q$ é a quantidade de calor sensível absorvida ou cedida;
- $\Delta T$ é a variação de temperatura associada.

Em termos conceituais, o calor específico expressa a quantidade de energia térmica necessária para variar a temperatura de uma unidade de massa da substância em exatamente uma unidade de temperatura.

As unidades de medida do calor específico nos diferentes sistemas são:
- No Sistema Internacional (SI): **Joule por quilograma-kelvin ($	ext{J/(kg}\cdot	ext{K)}$)** ou **Joule por quilograma-grau Celsius ($	ext{J/(kg}\cdot^\circ	ext{C)}$)**.
- No sistema prático usual: **caloria por grama-grau Celsius ($	ext{cal/(g}\cdot^\circ	ext{C)}$)**.

A conversão entre essas unidades efetua-se diretamente através das relações fundamentais de equivalência de massa e energia:
$$1	ext{ cal/(g}\cdot^\circ	ext{C)} = rac{4,186	ext{ J}}{(10^{-3}	ext{ kg}) \cdot (1	ext{ K})} = 4.186	ext{ J/(kg}\cdot	ext{K)}$$

Para substâncias fluidas (líquidos e gases), a termodinâmica teórica distingue o calor específico sob condições de pressão constante ($c_p$) e o calor específico sob condições de volume constante ($c_v$). Em gases ideais, essa diferenciação é pronunciada devido ao trabalho mecânico de expansão associado às variações volumétricas ($c_p - c_v = R/M$, pela relação de Mayer). Todavia, para sólidos e líquidos nas faixas usuais de pressão e temperatura do Ensino Médio, o coeficiente de dilatação volumétrica é extremamente reduzido, tornando o trabalho de expansão térmica desprezível perante as trocas energéticas internas. Em consequência, adota-se com plena validade a aproximação $c_p pprox c_v pprox c$ para fases condensadas (Nussenzveig, 2014, p. 196).

A tabela a seguir apresenta os calores específicos médios aproximados de diversas substâncias de grande relevância em problemas físicos e aplicações tecnológicas, mensurados sob pressão de $1	ext{ atm}$ e temperatura ambiente ($20^\circ	ext{C}$):

| Substância | Calor Específico em $	ext{cal/(g}\cdot^\circ	ext{C)}$ | Calor Específico em $	ext{J/(kg}\cdot	ext{K)}$ |
|---|---|---|
| **Água (líquida a $15^\circ	ext{C}$)** | $1,000$ | $4.186$ |
| **Álcool Etílico (líquido)** | $0,580$ | $2.428$ |
| **Gelo (a $-10^\circ	ext{C}$)** | $0,500$ | $2.090$ |
| **Vapor de Água (a $100^\circ	ext{C}$)** | $0,480$ | $2.010$ |
| **Alumínio** | $0,215$ | $900$ |
| **Vidro Comum** | $0,200$ | $837$ |
| **Ferro** | $0,110$ | $460$ |
| **Cobre** | $0,092$ | $385$ |
| **Prata** | $0,056$ | $234$ |
| **Mercúrio** | $0,033$ | $138$ |
| **Chumbo** | $0,031$ | $130$ |
| **Ouro** | $0,031$ | $129$ |

A análise comparativa da tabela revela o caráter notável da água líquida. Seu calor específico ($1,000	ext{ cal/(g}\cdot^\circ	ext{C)}$) é mais de quatro vezes superior ao do alumínio e quase trinta e duas vezes superior ao do chumbo. Essa propriedade singular decorre da rede tridimensional de ligações de hidrogênio entre as moléculas polares de $	ext{H}_2	ext{O}$, que absorve grandes frações de energia térmica na excitação de modos vibracionais e quebra parcial de pontes antes que a energia cinética translacional média das moléculas possa se elevar significativamente (Hewitt, 2015, p. 296).

### 6. A Equação Fundamental da Calorimetria
Isolando a quantidade de calor $Q$ na definição de calor específico, obtém-se a relação analítica central de todo o estudo do calor sensível, universalmente denominada **Equação Fundamental da Calorimetria**:
$$Q = m \cdot c \cdot \Delta T$$
ou, de forma inteiramente equivalente, expressa em função da capacidade térmica $C = m \cdot c$:
$$Q = C \cdot \Delta T$$
Expandindo o termo da variação de temperatura $\Delta T$:
$$Q = m \cdot c \cdot (T_f - T_i)$$

A interpretação algébrica dessa equação obedece a uma convenção termodinâmica estrita de sinais:
- **Calor Absorvido ($Q > 0$):** Ocorre quando a temperatura final do corpo é superior à sua temperatura inicial ($T_f > T_i \implies \Delta T > 0$). O processo representa um ganho líquido de energia térmica pelo sistema em relação ao ambiente (processo endotérmico).
- **Calor Cedido ($Q < 0$):** Ocorre quando a temperatura final do corpo é inferior à sua temperatura inicial ($T_f < T_i \implies \Delta T < 0$). O processo representa uma perda líquida de energia térmica pelo sistema para o ambiente (processo exotérmico).

#### Análise Gráfica dos Processos de Aquecimento e Resfriamento
A representação da temperatura em função da quantidade de calor sensível absorvida ou cedida fornece ferramentas diagnósticas cruciais:
1. **Gráfico Temperatura versus Calor ($T 	imes Q$):**
   Reescrevendo a equação fundamental na forma de uma função afim com variável independente $Q$:
   $$T_f = T_i + rac{1}{C} \cdot Q = T_i + \left(rac{1}{m \cdot c}
ight) Q$$
   A curva resultante é uma reta cujo intercepto no eixo vertical é a temperatura inicial $T_i$, e cuja inclinação (coeficiente angular $lpha$) é inversamente proporcional à capacidade térmica do corpo:
   $$	ext{coeficiente angular} = rac{\Delta T}{Q} = rac{1}{C} = rac{1}{m \cdot c}$$
   Assim, quanto mais inclinada for a reta no gráfico $T 	imes Q$, menor será a capacidade térmica do corpo (isto é, ele aquece muito rapidamente com pouca energia absorvida). Reciprocamente, retas com inclinações suaves caracterizam corpos com grande inércia térmica (elevada capacidade térmica).
2. **Gráfico Calor versus Temperatura ($Q 	imes T$):**
   Nessa parametrização alternativa, o coeficiente angular da reta expressa diretamente a capacidade térmica do sistema:
   $$	ext{coeficiente angular} = rac{\Delta Q}{\Delta T} = C = m \cdot c$$

### 7. Capacidade Térmica Molar e a Lei de Dulong-Petit
Em aplicações da Físico-Química e no estudo microscópico da matéria sólida, expressa-se frequentemente a quantidade de substância em número de mols ($n$), em vez de massa em quilogramas ou gramas. Define-se a **Capacidade Térmica Molar ($C_m$)** como a capacidade térmica por mol de substância:
$$C_m = rac{C}{n} = M \cdot c$$
onde $M$ é a massa molar da substância expressa em $	ext{g/mol}$ ou $	ext{kg/mol}$. A Equação Fundamental da Calorimetria assume a forma correspondente:
$$Q = n \cdot C_m \cdot \Delta T$$

Em 1819, os físicos e químicos franceses Pierre Louis Dulong e Alexis Thérèse Petit constataram experimentalmente um princípio notável: em temperaturas ambientes moderadas, a capacidade térmica molar de praticamente todos os elementos químicos sólidos (em particular os metais simples, como ferro, cobre, alumínio, ouro e chumbo) converge para um valor aproximadamente constante:
$$C_m pprox 3R pprox 3 \cdot (8,314	ext{ J/(mol}\cdot	ext{K)}) pprox 24,9	ext{ J/(mol}\cdot	ext{K)} pprox 6,0	ext{ cal/(mol}\cdot^\circ	ext{C)}$$
sendo $R$ a constante universal dos gases perfeitos (Tipler e Mosca, 2009, p. 610).

Essa constância empírica, conhecida como **Lei de Dulong-Petit**, encontra sua justificativa teórica na mecânica estatística clássica através do teorema da equipartição de energia. Em uma rede cristalina tridimensional de um sólido, cada átomo oscila harmonicamente em torno de sua posição de equilíbrio em três eixos espaciais independentes. Cada grau de liberdade vibracional contribui com $k_B T$ para a energia interna média ($k_B T/2$ de energia cinética e $k_B T/2$ de energia potencial elástica), resultando em uma energia interna total por átomo de $3 k_B T$, ou $3 R T$ por mol de átomos.

A Lei de Dulong-Petit forneceu historicamente aos químicos do século XIX uma metodologia confiável para determinar massas atômicas desconhecidas: medindo o calor específico $c$ do metal, estimava-se a sua massa molar através da relação $M pprox rac{6,0	ext{ cal/(mol}\cdot^\circ	ext{C)}}{c}$.

### 8. Taxa de Transferência Térmica e Potência
Em cenários práticos cotidianos e industriais, o fornecimento ou a retirada de calor sensível de um corpo não ocorre instantaneamente, mas ao longo de um determinado intervalo de tempo ($\Delta t$). Define-se a **Potência Térmica ($	ext{Pot}$ ou $P$)** como a taxa temporal na qual a energia térmica é transferida para o sistema ou dele extraída:
$$P = rac{|Q|}{\Delta t}$$
Substituindo a expressão do calor sensível na definição de potência:
$$P = rac{m \cdot c \cdot \Delta T}{\Delta t}$$

As unidades usuais de potência térmica são:
- No Sistema Internacional: **Watt ($	ext{W}$)**, onde $1	ext{ W} = 1	ext{ J/s}$.
- Em unidades tradicionais: **caloria por segundo ($	ext{cal/s}$)** ou **quilocaloria por hora ($	ext{kcal/h}$)**.
A conversão entre essas taxas dá-se pela relação:
$$1	ext{ cal/s} = 4,186	ext{ J/s} = 4,186	ext{ W}$$

Quando a fonte térmica é um dispositivo elétrico (como um resistor de chuveiro ou ebulidor térmico) ou um queimador a gás com potência nominal total $P_{	ext{total}}$, nem toda a energia consumida é transmitida integralmente para o fluido aquecido devido a perdas parasitas por condução, convecção e irradiação para as paredes do recipiente e o ar circundante. Define-se o **Rendimento Térmico ($\eta$)** do processo como a razão entre a potência térmica útil efetivamente absorvida pelo corpo e a potência total fornecida pela fonte:
$$\eta = rac{P_{	ext{útil}}}{P_{	ext{total}}} = rac{Q_{	ext{absorvido}}}{E_{	ext{total fornecida}}}$$
com $0 < \eta \le 1$ (ou expresso em porcentagem, $\eta\% = \eta \cdot 100\%$). A quantidade de calor sensível efetivamente aproveitada para aquecimento passa a ser expressa por:
$$Q_{	ext{útil}} = \eta \cdot P_{	ext{total}} \cdot \Delta t = m \cdot c \cdot \Delta T$$

---

## Exemplos (Na Prática)

Para instrumentalizar o ecossistema Mob.me RAG e fornecer ao estudante uma compreensão analítica sólida, examinamos a seguir situações-problema resolvidas passo a passo, articulando as deduções conceituais com modelagens matemáticas precisas.

---

### Exemplo 1: Comparação de Inércia Térmica entre Água e Cobre sob Influxo Térmico Idêntico

**Situação-Problema:**  
Dois recipientes contêm massas idênticas de substâncias distintas mantidas à temperatura inicial de $T_i = 20^\circ	ext{C}$:
- O recipiente $A$ contém uma massa $m_A = 500	ext{ g}$ de água pura no estado líquido ($c_{	ext{água}} = 1,00	ext{ cal/(g}\cdot^\circ	ext{C)}$).
- O recipiente $B$ contém um bloco metálico sólido de cobre de massa $m_B = 500	ext{ g}$ ($c_{	ext{cobre}} = 0,092	ext{ cal/(g}\cdot^\circ	ext{C)}$).

Ambos os corpos absorvem exatamente a mesma quantidade de energia térmica $Q = 2.300	ext{ cal}$. Desprezando perdas para o ambiente, pede-se:
1. Calcular a capacidade térmica do corpo $A$ e do corpo $B$.
2. Determinar a variação de temperatura ($\Delta T$) e a temperatura final ($T_f$) de cada substância.
3. Analisar comparativamente as grandezas obtidas em função do conceito de inércia térmica.

**Resolução Passo a Passo:**

**Passo 1: Determinação das capacidades térmicas ($C_A$ e $C_B$)**  
A capacidade térmica de cada corpo decorre diretamente do produto de sua massa pelo seu calor específico:
$$C_A = m_A \cdot c_{	ext{água}} = 500	ext{ g} \cdot 1,00	ext{ cal/(g}\cdot^\circ	ext{C)} = 500	ext{ cal/}^\circ	ext{C}$$
$$C_B = m_B \cdot c_{	ext{cobre}} = 500	ext{ g} \cdot 0,092	ext{ cal/(g}\cdot^\circ	ext{C)} = 46	ext{ cal/}^\circ	ext{C}$$

Calculando a razão entre as capacidades térmicas:
$$rac{C_A}{C_B} = rac{500}{46} pprox 10,87$$
A amostra de água possui uma capacidade térmica quase 11 vezes superior à do bloco de cobre de igual massa.

**Passo 2: Cálculo da variação de temperatura e da temperatura final**  
Aplicando a equação fundamental na forma $\Delta T = rac{Q}{C}$:
- Para a água (Recipiente $A$):
$$\Delta T_A = rac{Q}{C_A} = rac{2.300	ext{ cal}}{500	ext{ cal/}^\circ	ext{C}} = 4,6^\circ	ext{C}$$
$$T_{f,A} = T_i + \Delta T_A = 20^\circ	ext{C} + 4,6^\circ	ext{C} = 24,6^\circ	ext{C}$$

- Para o bloco de cobre (Recipiente $B$):
$$\Delta T_B = rac{Q}{C_B} = rac{2.300	ext{ cal}}{46	ext{ cal/}^\circ	ext{C}} = 50,0^\circ	ext{C}$$
$$T_{f,B} = T_i + \Delta T_B = 20^\circ	ext{C} + 50,0^\circ	ext{C} = 70,0^\circ	ext{C}$$

**Passo 3: Conclusão física comparativa**  
A absorção de uma quantia energética idêntica provocou na água uma elevação modesta de apenas $4,6^\circ	ext{C}$, ao passo que o cobre sofreu um aumento brusco de $50,0^\circ	ext{C}$. Esse resultado evidencia matematicamente a inércia térmica: substâncias dotadas de elevado calor específico exigem enorme acúmulo de energia térmica para sofrer variações térmicas mínimas, justificando a eficácia da água como fluido refrigerante em sistemas industriais.

---

### Exemplo 2: Determinação de Parâmetros Físicos a partir de Gráfico Térmico

**Situação-Problema:**  
O gráfico a seguir representa o aquecimento de duas amostras sólidas homogêneas, $1$ e $2$, submetidas individualmente a processos de aquecimento por fontes térmicas idênticas que transferem energia sob pressão constante. Sabe-se que a massa da amostra $1$ é $m_1 = 300	ext{ g}$ e a massa da amostra $2$ é $m_2 = 600	ext{ g}$.

A análise da curva experimental revela os seguintes pares ordenados no gráfico de Temperatura ($T$ em $^\circ	ext{C}$) em função do Calor absorvido ($Q$ em $	ext{cal}$):
- Amostra $1$: parte de $T_{i,1} = 10^\circ	ext{C}$ em $Q = 0	ext{ cal}$ e atinge $T_{f,1} = 70^\circ	ext{C}$ ao absorver $Q_1 = 1.800	ext{ cal}$.
- Amostra $2$: parte de $T_{i,2} = 10^\circ	ext{C}$ em $Q = 0	ext{ cal}$ e atinge $T_{f,2} = 40^\circ	ext{C}$ ao absorver $Q_2 = 3.600	ext{ cal}$.

Pede-se:
1. Determinar o coeficiente angular das retas que descrevem o comportamento térmico das amostras $1$ e $2$ no gráfico $T 	imes Q$.
2. Calcular a capacidade térmica ($C_1$ e $C_2$) de cada uma das amostras.
3. Determinar o calor específico ($c_1$ e $c_2$) dos materiais constituintes.

**Resolução Passo a Passo:**

**Passo 1: Determinação dos coeficientes angulares das curvas**  
No plano cartesiano $T 	imes Q$, a inclinação da reta representa a taxa de variação da temperatura em relação ao calor recebido:
$$	ext{coeficiente angular } lpha_1 = rac{\Delta T_1}{Q_1} = rac{70 - 10}{1.800} = rac{60}{1.800} = rac{1}{30}\ ^\circ	ext{C/cal} pprox 0,0333\ ^\circ	ext{C/cal}$$
$$	ext{coeficiente angular } lpha_2 = rac{\Delta T_2}{Q_2} = rac{40 - 10}{3.600} = rac{30}{3.600} = rac{1}{120}\ ^\circ	ext{C/cal} pprox 0,00833\ ^\circ	ext{C/cal}$$

**Passo 2: Determinação da capacidade térmica ($C_1$ e $C_2$)**  
Como demonstrado na fundamentação teórica, a inclinação no gráfico $T 	imes Q$ é o inverso da capacidade térmica ($lpha = 1/C \implies C = 1/lpha$):
$$C_1 = rac{1}{lpha_1} = rac{Q_1}{\Delta T_1} = rac{1.800	ext{ cal}}{60^\circ	ext{C}} = 30	ext{ cal/}^\circ	ext{C}$$
$$C_2 = rac{1}{lpha_2} = rac{Q_2}{\Delta T_2} = rac{3.600	ext{ cal}}{30^\circ	ext{C}} = 120	ext{ cal/}^\circ	ext{C}$$
Portanto, a amostra $2$ possui capacidade térmica quatro vezes maior que a amostra $1$ ($C_2 = 4 \cdot C_1$).

**Passo 3: Cálculo do calor específico dos materiais ($c_1$ e $c_2$)**  
Aplicando a relação $c = rac{C}{m}$:
$$c_1 = rac{C_1}{m_1} = rac{30	ext{ cal/}^\circ	ext{C}}{300	ext{ g}} = 0,10	ext{ cal/(g}\cdot^\circ	ext{C)}$$
$$c_2 = rac{C_2}{m_2} = rac{120	ext{ cal/}^\circ	ext{C}}{600	ext{ g}} = 0,20	ext{ cal/(g}\cdot^\circ	ext{C)}$$
Conclui-se que o material constituinte da amostra $2$ possui calor específico duas vezes maior que o material da amostra $1$, independentemente das diferenças de massa entre elas.

---

### Exemplo 3: Aquecedor Elétrico Resistivo com Perdas Térmicas (Rendimento Energético)

**Situação-Problema:**  
Um ebulidor elétrico resistivo opera sob potência elétrica nominal constante $P_{	ext{total}} = 1.400	ext{ W}$. Esse dispositivo é utilizado para aquecer um volume $V = 1,5	ext{ litro}$ de água pura (massa $m = 1,5	ext{ kg} = 1.500	ext{ g}$) contido em um recipiente de capacidade térmica desprezível. A temperatura inicial da água é $T_i = 22^\circ	ext{C}$, e deseja-se atingir a temperatura final $T_f = 92^\circ	ext{C}$.

Sabe-se que o sistema não é ideal: durante o processo, $20\%$ da potência elétrica total gerada dissipa-se para o meio ambiente circundante, de modo que o rendimento térmico do dispositivo é de $\eta = 80\% = 0,80$.

Dados físicos:
- Calor específico da água: $c_{	ext{água}} = 1,00	ext{ cal/(g}\cdot^\circ	ext{C)}$;
- Equivalente mecânico do calor: adote $1	ext{ cal} = 4,2	ext{ J}$.

Pede-se:
1. Calcular a quantidade de calor útil ($Q_{	ext{útil}}$) necessária para realizar o aquecimento da água em calorias e em Joules.
2. Determinar a potência térmica útil ($P_{	ext{útil}}$) transferida efetivamente para o fluido.
3. Calcular o intervalo de tempo ($\Delta t$) de funcionamento do ebulidor necessário para completar o aquecimento.

**Resolução Passo a Passo:**

**Passo 1: Quantidade de calor útil necessária ($Q_{	ext{útil}}$)**  
A variação de temperatura desejada é:
$$\Delta T = T_f - T_i = 92^\circ	ext{C} - 22^\circ	ext{C} = 70^\circ	ext{C}$$
Aplicando a equação fundamental da calorimetria:
$$Q_{	ext{útil}} = m \cdot c \cdot \Delta T = 1.500	ext{ g} \cdot 1,00	ext{ cal/(g}\cdot^\circ	ext{C)} \cdot 70^\circ	ext{C} = 105.000	ext{ cal}$$
Convertendo a quantidade de calor para o Sistema Internacional (Joules):
$$Q_{	ext{útil}} = 105.000	ext{ cal} \cdot 4,2	ext{ J/cal} = 441.000	ext{ J} = 4,41 	imes 10^5	ext{ J}$$

**Passo 2: Determinação da potência útil de aquecimento**  
Com rendimento térmico de $\eta = 80\%$, a potência efetivamente transmitida para a água é:
$$P_{	ext{útil}} = \eta \cdot P_{	ext{total}} = 0,80 \cdot 1.400	ext{ W} = 1.120	ext{ W} = 1.120	ext{ J/s}$$

**Passo 3: Cálculo do tempo de aquecimento ($\Delta t$)**  
Utilizando a definição de potência térmica:
$$P_{	ext{útil}} = rac{Q_{	ext{útil}}}{\Delta t} \implies \Delta t = rac{Q_{	ext{útil}}}{P_{	ext{útil}}}$$
Substituindo os valores calculados:
$$\Delta t = rac{441.000	ext{ J}}{1.120	ext{ J/s}} = 393,75	ext{ segundos}$$
Convertendo para minutos e segundos:
$$393,75	ext{ s} = 6	ext{ minutos e } 33,75	ext{ segundos}$$
O ebulidor deverá operar durante aproximadamente $6,56	ext{ minutos}$ para que a água atinja a temperatura estabelecida.

---

### Exemplo 4: Conversão de Energia Mecânica em Calor Sensível (Equivalente Mecânico)

**Situação-Problema:**  
Um projétil de chumbo de massa $m = 50	ext{ g} = 0,050	ext{ kg}$, disparado horizontalmente, atinge um bloco de aço indeformável e maciço com velocidade de impacto $v = 240	ext{ m/s}$, fixando-se e parando completamente.

Suponha que $75\%$ de toda a energia cinética mecânica perdida pelo projétil seja convertida em energia térmica absorvida exclusivamente pelo próprio projétil (os $25\%$ restantes dissipam-se na deformação plástica do alvo e em ondas sonoras).

Dados físicos:
- Calor específico do chumbo: $c_{	ext{chumbo}} = 130	ext{ J/(kg}\cdot	ext{K)} = 130	ext{ J/(kg}\cdot^\circ	ext{C)}$;
- Ponto de fusão do chumbo: $327^\circ	ext{C}$;
- Temperatura do projétil imediatamente antes do impacto: $T_i = 27^\circ	ext{C}$.

Pede-se:
1. Calcular a energia cinética total do projétil imediatamente antes da colisão.
2. Calcular a quantidade de calor sensível absorvida pelo projétil.
3. Determinar a elevação teórica de sua temperatura ($\Delta T$) e verificar se o projétil atinge o seu ponto de fusão.

**Resolução Passo a Passo:**

**Passo 1: Energia cinética mecânica inicial ($E_c$)**  
A energia cinética do projétil em movimento translacional é dada por:
$$E_c = rac{1}{2} m v^2$$
Substituindo os dados no Sistema Internacional:
$$E_c = rac{1}{2} \cdot 0,050	ext{ kg} \cdot (240	ext{ m/s})^2 = 0,025 \cdot 57.600 = 1.440	ext{ J}$$

**Passo 2: Calor sensível absorvido pelo projétil ($Q$)**  
Como $75\%$ dessa energia mecânica é absorvida pelo projétil sob a forma de calor sensível:
$$Q = 0,75 \cdot E_c = 0,75 \cdot 1.440	ext{ J} = 1.080	ext{ J}$$

**Passo 3: Cálculo da variação de temperatura ($\Delta T$) e verificação da fusão**  
Aplicando a equação fundamental no SI:
$$Q = m \cdot c_{	ext{chumbo}} \cdot \Delta T \implies \Delta T = rac{Q}{m \cdot c_{	ext{chumbo}}}$$
Substituindo os valores numéricos:
$$\Delta T = rac{1.080	ext{ J}}{0,050	ext{ kg} \cdot 130	ext{ J/(kg}\cdot^\circ	ext{C)}} = rac{1.080}{6,5} pprox 166,15^\circ	ext{C}$$

A temperatura final teórica alcançada pelo projétil de chumbo é:
$$T_f = T_i + \Delta T = 27^\circ	ext{C} + 166,15^\circ	ext{C} = 193,15^\circ	ext{C}$$
Como $T_f = 193,15^\circ	ext{C}$ permanece substancialmente inferior ao ponto de fusão do chumbo ($327^\circ	ext{C}$), o projétil permanece integralmente na fase sólida, confirmando a validade da hipótese de transferência estrita de calor sensível sem ocorrência de calor latente de fusão.

---

### Exemplo 5: Capacidade Térmica de um Sistema Composto (Corpo Heterogêneo)

**Situação-Problema:**  
Em procedimentos experimentais laboratoriais de calorimetria, utiliza-se frequentemente recipientes metálicos que contêm líquidos em seu interior. Um conjunto calorimétrico é composto por uma cuba interna de alumínio de massa $m_{	ext{Al}} = 150	ext{ g}$ preenchida com $m_{	ext{água}} = 350	ext{ g}$ de água destilada. O conjunto encontra-se em equilíbrio térmico à temperatura de $T_i = 18^\circ	ext{C}$.

Dados físicos:
- Calor específico do alumínio: $c_{	ext{Al}} = 0,22	ext{ cal/(g}\cdot^\circ	ext{C)}$;
- Calor específico da água: $c_{	ext{água}} = 1,00	ext{ cal/(g}\cdot^\circ	ext{C)}$.

Pede-se:
1. Calcular a capacidade térmica individual da cuba de alumínio ($C_{	ext{Al}}$) e da água ($C_{	ext{água}}$).
2. Determinar a capacidade térmica total equivalente ($C_{	ext{total}}$) do sistema composto.
3. Determinar a quantidade total de calor que o conjunto deve absorver para que a sua temperatura atinja $T_f = 68^\circ	ext{C}$.

**Resolução Passo a Passo:**

**Passo 1: Cálculo das capacidades térmicas individuais**  
$$C_{	ext{Al}} = m_{	ext{Al}} \cdot c_{	ext{Al}} = 150	ext{ g} \cdot 0,22	ext{ cal/(g}\cdot^\circ	ext{C)} = 33	ext{ cal/}^\circ	ext{C}$$
$$C_{	ext{água}} = m_{	ext{água}} \cdot c_{	ext{água}} = 350	ext{ g} \cdot 1,00	ext{ cal/(g}\cdot^\circ	ext{C)} = 350	ext{ cal/}^\circ	ext{C}$$

**Passo 2: Capacidade térmica total do sistema heterogêneo**  
A capacidade térmica de um corpo ou sistema heterogêneo composto por subsistemas acoplados que variam juntos de temperatura é a soma direta das capacidades térmicas de suas partes constituintes:
$$C_{	ext{total}} = C_{	ext{Al}} + C_{	ext{água}} = 33	ext{ cal/}^\circ	ext{C} + 350	ext{ cal/}^\circ	ext{C} = 383	ext{ cal/}^\circ	ext{C}$$

**Passo 3: Quantidade total de calor necessária**  
A variação de temperatura desejada para o conjunto é:
$$\Delta T = T_f - T_i = 68^\circ	ext{C} - 18^\circ	ext{C} = 50^\circ	ext{C}$$
Aplicando a equação fundamental para o sistema consolidado:
$$Q_{	ext{total}} = C_{	ext{total}} \cdot \Delta T = 383	ext{ cal/}^\circ	ext{C} \cdot 50^\circ	ext{C} = 19.150	ext{ cal}$$
Desse montante global de $19.150	ext{ cal}$, $1.650	ext{ cal}$ são absorvidas pela estrutura de alumínio e $17.500	ext{ cal}$ pela massa de água líquida.

---

## Erros Comuns

A investigação do calor sensível e da capacidade térmica envolve conceitos termodinâmicos rigorosos que frequentemente entram em conflito com a intuição cotidiana e a linguagem leiga. A tabela a seguir categoriza os principais erros conceituais e operacionais, fornecendo análises corretivas para subsidiar os módulos de correção inteligente do Mob.me e a formulação de distratores de alta precisão pedagógica:

| Padrão de Erro | Explicação | Raciocínio Corretivo |
|---|---|---|
| **Confundir Calor Específico com Capacidade Térmica** | Tratar os dois termos como sinônimos ou assumir que corpos de mesmo material possuem capacidades térmicas idênticas. | O calor específico ($c$) é uma propriedade **intensiva** intrínseca da substância ($	ext{cal/(g}\cdot^\circ	ext{C)}$ ou $	ext{J/(kg}\cdot	ext{K)}$). A capacidade térmica ($C = m \cdot c$) é uma propriedade **extensiva** que depende da massa total do objeto. Uma gota de água e um oceano possuem rigorosamente o mesmo calor específico, mas capacidades térmicas que diferem por ordens monumentais de grandeza. |
| **Confundir Temperatura com Calor** | Julgar que corpos em temperaturas muito altas "têm muito calor" ou que calor é uma propriedade contida nos corpos. | Temperatura é uma grandeza de estado estatística relacionada à agitação molecular média das partículas ($	ext{K}$ ou $^\circ	ext{C}$). Calor é estritamente energia térmica **em fluxo** através de uma fronteira devido a um desnível de temperatura ($	ext{J}$ ou $	ext{cal}$). Dizer que um corpo "tem calor" é fisicamente incorreto; o corpo possui massa e energia interna. |
| **Inversão Algébrica na Variação de Temperatura ($\Delta T$)** | Subtrair inadvertidamente a temperatura final da temperatura inicial ($\Delta T = T_i - T_f$), invertendo a convenção de sinais do calor. | A variação em física é invariavelmente definida como o estado final menos o estado inicial ($\Delta T = T_f - T_i$). Em processos de aquecimento ($T_f > T_i$), $\Delta T > 0$ e $Q > 0$ (calor recebido). Em processos de resfriamento ($T_f < T_i$), $\Delta T < 0$ e $Q < 0$ (calor cedido). A conservação rigorosa dos sinais é indispensável para a resolução consistente de equações de trocas de calor. |
| **Incompatibilidade Dimensional de Unidades na Equação Fundamental** | Misturar unidades de massa em quilogramas ($	ext{kg}$) com calor específico em $	ext{cal/(g}\cdot^\circ	ext{C)}$ sem conversão prévia, gerando erros por fatores de $1.000$. | É compulsório manter a homogeneidade dimensional das unidades na equação $Q = m \cdot c \cdot \Delta T$. Se a massa estiver em gramas ($	ext{g}$), use $c$ em $	ext{cal/(g}\cdot^\circ	ext{C)}$ para obter $Q$ em calorias ($	ext{cal}$). Se a massa estiver em quilogramas ($	ext{kg}$), converta a massa para gramas ou utilize o calor específico no SI ($	ext{J/(kg}\cdot	ext{K)}$) para obter a energia em Joules ($	ext{J}$). |
| **Supor que o Corpo mais Quente Sempre Cede mais Energia Térmica** | Acreditar que a quantidade de energia térmica total disponível ou transferida depende apenas do valor nominal da temperatura inicial. | A quantidade de calor sensível cedida depende do produto da massa pelo calor específico e pela amplitude térmica ($Q = m \cdot c \cdot \Delta T$). Um pequeno grampo de ferro aquecido a $400^\circ	ext{C}$ possui energia térmica armazenada infinitamente inferior à de uma piscina inteira mantida a $30^\circ	ext{C}$, devido à discrepância monumental entre suas massas. |
| **Assumir que o Calor Específico é Incondicionalmente Constante** | Tratar o calor específico como constante absoluta imutável em qualquer temperatura ou durante mudanças de fase. | O calor específico de qualquer substância varia com a temperatura e depende fortemente do estado de agregação da matéria. A água líquida possui $c pprox 1,00	ext{ cal/(g}\cdot^\circ	ext{C)}$, mas no estado sólido (gelo) seu calor específico reduz-se para $c pprox 0,50	ext{ cal/(g}\cdot^\circ	ext{C)}$, e no estado de vapor vale aproximadamente $0,48	ext{ cal/(g}\cdot^\circ	ext{C)}$. Durante uma mudança de fase pura, o calor sensível não se aplica, regendo-se o processo pelo calor latente. |

---

## Conexões Interdisciplinares

O estudo do calor sensível e da capacidade térmica transcende as fronteiras da Física Pura, ramificando-se profundamente em múltiplas áreas do conhecimento científico, biológico e tecnológico:

### 1. Conexão com a Química: Termoquímica e Calorimetria Reacional
Na Química, a compreensão do calor sensível é basilar para a condução de ensaios em calorímetros de bomba de oxigênio a volume constante ou calorímetros isobáricos a pressão constante. Ao deflagrar reações de combustão, dissolução salina ou neutralização ácido-base, a quantidade de calor liberada ou absorvida pela reação química altera a temperatura da massa de água que circunda o vaso reacional. A aplicação da equação $Q_{	ext{reação}} = -(m_{	ext{água}} \cdot c_{	ext{água}} \cdot \Delta T + C_{	ext{calorímetro}} \cdot \Delta T)$ viabiliza o cálculo empírico das entalpias molares de reação ($\Delta H$), balizando tabelas termoquímicas fundamentais para a síntese molecular e a indústria química.

### 2. Conexão com a Biologia e Fisiologia Humana: Homeotermia e Tampão Biológico
O corpo humano de um adulto é constituído por aproximadamente $65\%$ a $70\%$ de água em sua composição de massa. O elevado calor específico da água atua como um excepcional "tampão térmico biológico", protegendo as células contra choques térmicos letais. Durante atividades físicas intensas, os processos metabólicos de respiração celular geram expressivas quantidades de energia térmica; caso o organismo fosse composto por fluidos de baixo calor específico (semelhantes ao etanol ou a óleos minerais), a temperatura corporal se elevaria rapidamente a níveis críticos de desnaturação proteica e colapso enzimático. Ademais, os mecanismos fisiológicos de termorregulação (como a vasodilatação periférica e a sudorese) operam articulando calor sensível transportado pela circulação sanguínea com o calor latente de evaporação da água sobre a epiderme.

### 3. Conexão com a Geografia e Climatologia: Maritimidade, Continentalidade e Brisas
Os contrastes marcantes entre os calores específicos da água líquida ($c pprox 1,00	ext{ cal/(g}\cdot^\circ	ext{C)}$) e dos solos, rochas e areia ($c pprox 0,18	ext{ a }0,22	ext{ cal/(g}\cdot^\circ	ext{C)}$) moldam a climatologia global:
- **Maritimidade e Amplitude Térmica:** Cidades litorâneas situadas à beira de grandes massas oceânicas apresentam amplitudes térmicas diárias e sazonais extremamente suaves. Durante o dia ou o verão, o oceano absorve copiosas quantias de radiação solar sem apresentar elevações bruscas de temperatura; à noite ou no inverno, resfria-se lentamente, aquecendo o ar costeiro. Em contraste, regiões de forte **continentalidade** (como desertos ou planaltos interiores distantes do mar) apresentam amplitudes térmicas diárias brutais: a areia e as rochas aquecem intensamente sob o sol e perdem temperatura de forma vertiginosa logo após o crepúsculo.
- **Mecanismo das Brisas Marítimas e Terrestres:** Durante o dia, a terra aquece mais rapidamente do que o mar, gerando uma massa de ar quente ascendente de baixa pressão sobre o continente que atrai o ar fresco e denso proveniente do oceano (brisa marítima). À noite, a terra resfria-se muito mais depressa do que a água do mar; as águas oceânicas encontram-se comparativamente mais aquecidas, originando uma coluna de baixa pressão sobre o mar que puxa o ar continental (brisa terrestre).

### 4. Conexão com a Engenharia de Materiais e Arquitetura Bioclimática
Na Engenharia Mecânica e Automotiva, a água é o fluido de arrefecimento por excelência em radiadores de motores a combustão interna e circuitos primários de usinas termonucleares, justamente devido à sua capacidade de extrair elevadas potências térmicas dos blocos metálicos com modesto aumento volumétrico e térmico. Na Engenharia de Edificações e Arquitetura Bioclimática, utiliza-se o conceito de **massa térmica**: materiais construtivos densos com alta capacidade térmica volumétrica (como adobe, concreto aparente, tijolos maciços de cerâmica e pedras naturais) são estrategicamente posicionados nas paredes e lajes para absorver o calor solar durante o dia e liberá-lo lentamente para o interior da residência durante a noite fria, reduzindo drasticamente o consumo elétrico com sistemas de climatização artificial.

---

## Resumo para Revisão

- **Natureza do Calor:** O calor não é substância fluida armazenável, mas estritamente energia térmica transitória em fluxo através de uma fronteira motivada exclusivamente por uma diferença de temperatura ($T_{	ext{quente}} 	o T_{	ext{frio}}$).
- **Calor Sensível ($Q$):** Energia térmica transferida cuja única consequência macroscópica é a variação da temperatura do corpo ($\Delta T$), preservando inalterado seu estado físico de agregação.
- **Equação Fundamental da Calorimetria:** $Q = m \cdot c \cdot \Delta T = C \cdot \Delta T$, onde calor recebido é algebricamente positivo ($Q > 0$) e calor cedido é algebricamente negativo ($Q < 0$).
- **Capacidade Térmica ($C$):** Propriedade extensiva que quantifica a inércia térmica do corpo inteiro ($C = rac{Q}{\Delta T} = m \cdot c$). Depende da substância constituinte e da massa total. Unidades: $	ext{J/K}$, $	ext{J/}^\circ	ext{C}$ ou $	ext{cal/}^\circ	ext{C}$.
- **Calor Específico ($c$):** Propriedade intensiva que quantifica a energia necessária para variar em $1^\circ	ext{C}$ a temperatura de $1	ext{ g}$ (ou $1	ext{ kg}$) da substância ($c = rac{C}{m}$). Unidades: $	ext{cal/(g}\cdot^\circ	ext{C)}$ ou $	ext{J/(kg}\cdot	ext{K)}$.
- **Singularidade Térmica da Água:** Apresenta calor específico anomalamente elevado ($1,00	ext{ cal/(g}\cdot^\circ	ext{C)} pprox 4.186	ext{ J/(kg}\cdot	ext{K)}$), constituindo um excepcional amortecedor térmico natural para a homeotermia biológica e a moderação climática do planeta.
- **Equivalente Mecânico do Calor:** Estabelecido experimentalmente por James Prescott Joule: $1	ext{ cal} pprox 4,186	ext{ J}$ (frequentemente aproximado como $4,18	ext{ J}$ ou $4,2	ext{ J}$).
- **Lei de Dulong-Petit:** Em sólidos elementares metálicos em temperatura ambiente, a capacidade térmica molar converge para aproximadamente $C_m pprox 3R pprox 6,0	ext{ cal/(mol}\cdot^\circ	ext{C)} pprox 25	ext{ J/(mol}\cdot	ext{K)}$.
- **Potência Térmica e Rendimento:** $P = rac{|Q|}{\Delta t}$; em aparelhos com rendimento $\eta$, a potência útil efetiva é $P_{	ext{útil}} = \eta \cdot P_{	ext{total}}$.
- [Próximo Objeto do Currículo: Trocas de Calor e Calorimetria](fis2-c04-obj2-trocas-de-calor.md)

---

## Referências

- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (Ensino Médio)**: Área de Ciências da Natureza e suas Tecnologias. Brasília: MEC/SEB, 2018.
- HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. **Fundamentos de Física**: Gravitação, Ondas e Termodinâmica. v. 2. 10. ed. Rio de Janeiro: LTC, 2016.
- HEWITT, Paul G. **Física Conceitual**. 12. ed. Porto Alegre: Bookman, 2015.
- NUSSENZVEIG, Herch Moysés. **Curso de Física Básica**: Fluidos, Oscilações e Ondas, Calor. v. 2. 5. ed. São Paulo: Blucher, 2014.
- RAMALHO, Francisco; FERRARO, Nicolau Gilberto; TOLEDO, Paulo Antônio de. **Os Fundamentos da Física**: Termologia, Óptica e Ondas. v. 2. 11. ed. São Paulo: Moderna, 2016.
- SEARS, Francis Weston; ZEMANSKY, Mark Waldo; YOUNG, Hugh D.; FREEDMAN, Roger A. **Física II**: Termodinâmica e Ondas. 14. ed. São Paulo: Pearson Education do Brasil, 2016.
- TIPLER, Paul Allen; MOSCA, Gene. **Física para Cientistas e Engenheiros**: Mecânica, Oscilações e Ondas, Termodinâmica. v. 1. 6. ed. Rio de Janeiro: LTC, 2009.

---

> **Nota do Arquiteto:** Este e-book é 100% teórico e adota o protocolo de densificação acadêmica e microaprendizagem isolada para a modelagem RAG do LLM. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`fis2-c04-obj1-calor-sensivel-capacidade-exercicios.md`) utilizando a arquitetura da inteligência **Exercise Creator**.

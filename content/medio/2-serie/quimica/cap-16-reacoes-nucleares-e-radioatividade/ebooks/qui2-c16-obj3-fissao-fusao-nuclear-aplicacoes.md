---
série: "2ª Série"
disciplina: "Química"
unidade_temática: "Reações Nucleares e Radioatividade"
objeto_de_conhecimento: "Fissão e Fusão Nuclear, Equivalência Massa-Energia e Aplicações"
habilidades: "EM13CNT101, EM13CNT301, EM13CNT302"
pré-requisitos: "Natureza da Radioatividade e Cinética Nuclear (qui2-c16-obj2-cinetica-nuclear-meia-vida-datacao.md)"
nível_dificuldade: "Avançado"
tempo_estimado_de_leitura: "35 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Fissão Nuclear", "Fusão Nuclear", "Equação de Einstein E=mc2", "Defeito de Massa", "Energia de Ligação Nuclear", "Reatores PWR", "Massa Crítica", "Medicina Nuclear", "Irradiação de Alimentos"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); FELTRE, Ricardo. Química: Físico-Química (Volume 2). Moderna, 2004; ATKINS, Peter; JONES, Loretta. Princípios de Química. Bookman, 2018; BROWN, Theodore L. et al. Química: A Ciência Central. Pearson, 2016; RUSSELL, John B. Química Geral. McGraw-Hill, 1994."
---

# Fissão e Fusão Nuclear, Equivalência Massa-Energia e Aplicações

## Conceitos

### 1. Transmutações Artificiais e a Origem da Energia Nuclear
Nas desintegrações radioativas naturais, certos núcleos atômicos instáveis decaem espontaneamente emitindo radiação. No início do século XX, os cientistas descobriram que núcleos estáveis também podiam ser artificialmente rompidos e transmutados ao serem bombardeados por partículas nucleares aceleradas de alta energia (Feltre, 2004, p. 462).

Em 1919, Ernest Rutherford realizou a **primeira transmutação artificial induzida pelo ser humano**, bombardeando gás nitrogênio-14 com partículas alfa emanadas do polônio, obtendo oxigênio-17 e liberando um próton:
$$^{14}_7\text{N} + \,^4_2\alpha \to \,^{17}_8\text{O} + \,^1_1 p$$

Em 1932, James Chadwick descobriu o **nêutron** ao bombardear placas de berílio com partículas alfa ($^9_4\text{Be} + \,^4_2\alpha \to \,^{12}_6\text{C} + \,^1_0 n$). O nêutron revelou-se a sonda ideal para penetrar no coração do núcleo: sendo eletricamente neutro, ele não sofre repulsão coulombiana pela carga positiva dos prótons nucleares, podendo adentrar facilmente mesmo em núcleos pesadíssimos.

### 2. A Fissão Nuclear
Em dezembro de 1938, os químicos alemães Otto Hahn e Fritz Strassmann, ao bombardearem urânio natural com nêutrons lentos (térmicos), identificaram a formação inesperada de bário ($Z = 56$), um elemento com quase a metade da massa atômica do urânio. Coube à física austríaca Lise Meitner e ao seu sobrinho Otto Frisch formular a interpretação teórica correta do fenômeno, cunhando o termo **fissão nuclear**:

> *"A fissão nuclear é a quebra forçada de um núcleo atômico pesado e instável (como o $^{235}\text{U}$ ou o $^{239}\text{Pu}$) provocada pela captura de um nêutron térmico, fragmentando-se em dois núcleos menores de massas intermediárias, acompanhada pela liberação simultânea de novos nêutrons rápidos e de uma quantidade monumental de energia térmica e radiante."*

Uma das reações de fissão mais emblemáticas do Urânio-235 é:
$$\mathbf{^{235}_{92}\text{U} + \,^1_0 n \to \,[^{236}_{92}\text{U}]^* \to \,^{141}_{56}\text{Ba} + \,^{92}_{36}\text{Kr} + 3\,^1_0 n + \text{Energia}}$$

#### A Reação em Cadeia e a Massa Crítica:
Observe que a reação consome **1 nêutron**, mas libera **3 novos nêutrons** de alta velocidade. Se esses nêutrons secundários colidirem com núcleos vizinhos de Urânio-235 circunvizinhos, provocarão três novas fissões, gerando nove nêutrons, que por sua vez induzirão vinte e sete fissões, e assim sucessivamente em uma progressão geométrica exponencial de milionésimos de segundo: a **reação nuclear em cadeia**.
- **Massa Subcrítica:** A quantidade de material físsil é pequena demais; a maioria dos nêutrons escapa pelas bordas da amostra sem colidir com outros núcleos. A reação cessa espontaneamente.
- **Massa Crítica:** É a quantidade mínima de matéria físsil necessária para sustentar uma reação em cadeia estável com taxa constante de produção de nêutrons ($k = 1$).
- **Massa Supercrítica:** A densidade e a massa de material físsil são tão concentradas que quase todos os nêutrons gerados provocam novas fissões instantâneas ($k > 1$), culminando em uma explosão termodinâmica devastadora (princípio das bombas atômicas de fissão).

#### O Funcionamento dos Reatores Nucleares de Potência (PWR):
Nas usinas termonucleares geradoras de eletricidade (como a Central Nuclear de Angra dos Reis no Brasil), a reação de fissão é mantida sob controle estrito no interior de reatores de água pressurizada (PWR):
1. **Combustível Nuclear:** Dióxido de urânio enriquecido ($^{235}\text{U}$ a cerca de $3\%\text{ a }5\%$, enquanto o urânio natural possui apenas $0{,}7\%$ de $^{235}\text{U}$ e $99{,}3\%$ de $^{238}\text{U}$ não físsil por nêutrons térmicos).
2. **Moderador de Nêutrons:** A água pura ou água pesada ($\text{D}_2\text{O}$) que envolve as varetas de combustível desacelera os nêutrons rápidos liberados na fissão para velocidades térmicas, onde a probabilidade de captura pelo $^{235}\text{U}$ é máxima.
3. **Barras de Controle:** Feitas de elementos químicos com extraordinária capacidade de absorver nêutrons sem sofrer fissão (como boro ou cádmio). Ao serem inseridas mecanicamente no núcleo do reator, as barras capturam nêutrons excedentes, reduzindo ou desligando imediatamente a reação em cadeia se necessário.
4. **Circuito de Refrigeração e Turbogeradores:** O calor gigantesco gerado pela fissão aquece a água sob altíssima pressão ($150\,\text{atm}$ a mais de $300\,^\circ\text{C}$). Essa água transfere calor a um gerador de vapor secundário; o vapor sob alta pressão gira as pás de uma turbina mecânica acoplada a um alternador que gera eletricidade para a rede nacional.

### 3. A Fusão Nuclear
A **fusão nuclear** é o processo diametralmente oposto à fissão: trata-se da **junção forçada de dois núcleos atômicos leves (tipicamente isótopos do hidrogênio) para formar um único núcleo mais pesado e estável**, acompanhada pela liberação de uma quantidade de energia específica por unidade de massa ordens de grandeza superior à da própria fissão (Atkins; Jones, 2018, p. 815).

A fusão nuclear é o motor termodinâmico primário do Universo: ela alimenta o brilho e o calor de todas as estrelas através do ciclo próton-próton e do ciclo CNO.

#### A Reação Termonuclear Deutério-Trítio (D-T):
A reação de fusão mais promissora para a geração civil de energia em reatores terrestres utiliza os isótopos deutério ($^2_1\text{H}$) e trítio ($^3_1\text{H}$):
$$\mathbf{^2_1\text{H} + \,^3_1\text{H} \to \,^4_2\text{He} + \,^1_0 n + 17{,}6\,\text{MeV} \quad (1{,}70 \times 10^9\,\text{kJ/mol})}$$

#### O Desafio Tecnológico da Fusão: A Barreira de Coulomb
Para que dois núcleos de hidrogênio se fundam, eles devem aproximar-se a distâncias infinitesimais ($10^{-15}\,\text{m}$) onde a Força Nuclear Forte atrativa possa superar a repulsão eletrostática mútua entre as cargas positivas dos prótons (a **Barreira de Coulomb**).

Para vencer essa barreira, a matéria deve ser aquecida a temperaturas inimagináveis, superiores a **100 a 150 milhões de graus Celsius** (dez vezes mais quente que o centro do Sol). Sob essas condições extremas, os átomos perdem completamente seus elétrons, formando o quarto estado fundamental da matéria: o **plasma termonuclear**.

Como nenhum material sólido terrestre suportaria o contato com um plasma a 150 milhões de graus sem vaporizar-se instantaneamente, os cientistas utilizam **reatores de confinamento magnético do tipo Tokamak** (como o megaprojeto internacional ITER, em construção na França), onde campos magnéticos toroidais supercondutores colossais mantêm o plasma levitando no vácuo sem tocar nas paredes da câmara reacional.

**Vantagens da Fusão sobre a Fissão:**
1. O combustível básico (deutério) é extraído em abundância inesgotável da água dos oceanos, e o trítio é gerado a partir do lítio.
2. Não gera produtos de fissão radioativos de vida longa (lixo atômico de alta intensidade); o produto principal é o inerte gás hélio.
3. Risco zero de colapso ou derretimento descontrolado: qualquer interrupção nas condições de confinamento magnético apaga o plasma em milissegundos.

### 4. A Equivalência Massa-Energia de Albert Einstein
De onde provém a monumental quantidade de energia liberada nas reações nucleares?
A resposta foi deduzida em 1905 por Albert Einstein em sua Teoria da Relatividade Restrita: **massa e energia são formas intercambiáveis da mesma entidade cósmica fundamental**:
$$\mathbf{E = \Delta m \cdot c^2}$$
- $E$: energia liberada ou absorvida em Joules ($\text{J}$).
- $\Delta m$: variação da massa (defeito de massa) em quilogramas ($\text{kg}$).
- $c$: velocidade da luz no vácuo ($c \approx 3{,}0 \times 10^8\,\text{m/s} \implies c^2 \approx 9{,}0 \times 10^{16}\,\text{m}^2/\text{s}^2$).

Devido ao fator multiplicativo gigantesco de $c^2$ ($9 \times 10^{16}$), a conversão de uma quantidade minúscula de matéria gera uma quantidade colossal de energia: a aniquilação completa de apenas **1,0 grama de matéria** libera:
$$E = (1{,}0 \times 10^{-3}\,\text{kg}) \times (3{,}0 \times 10^8\,\text{m/s})^2 = 9{,}0 \times 10^{13}\,\text{Joules} \approx 25\,\text{milhões de quilowatts-hora (kWh)}$$
Energia suficiente para abastecer milhares de residências por vários anos.

#### O Defeito de Massa e a Energia de Ligação Nuclear:
Medições espectrométricas de altíssima precisão mostram que a **massa de qualquer núcleo atômico formado é sempre ligeiramente menor do que a soma das massas individuais de seus prótons e nêutrons isolados**.
Essa diferença de massa é o **defeito de massa ($\Delta m$)**:
$$\Delta m = (Z \cdot m_p + N \cdot m_n) - m_{\text{núcleo}}$$
A massa "desaparecida" durante a união dos núcleons foi convertida em **Energia de Ligação Nuclear ($E_b$)**, a energia necessária para manter os prótons e nêutrons coesos contra a repulsão eletrostática. O gráfico da energia de ligação por núcleon atinge seu ápice absoluto no isótopo de Ferro-56 ($^{56}\text{Fe}$), o núcleo mais energeticamente estável da natureza. Elementos mais pesados que o ferro liberam energia quando sofrem **fissão**; elementos mais leves que o ferro liberam energia quando sofrem **fusão**.

### 5. Aplicações Benéficas da Radioatividade e Tecnologia Nuclear

#### A. Medicina Nuclear Diagnóstica e Terapêutica
1. **Cintilografia com Tecnécio-99m ($^{99m}\text{Tc}$):** É o carro-chefe da medicina diagnóstica moderna, utilizado em mais de $80\%$ de todos os procedimentos de imagem nuclear. O isômero metaestável possui meia-vida curta de apenas $6{,}0\,\text{horas}$ e emite exclusivamente raios gama puros de baixa energia ($140\,\text{keV}$), que atravessam o corpo sem causar danos teciduais excessivos, sendo captados por câmaras de cintilação para mapear o fluxo cardíaco, metástases ósseas e perfusão cerebral.
2. **Tomografia por Emissão de Pósitrons (PET-Scan) com Flúor-18 ($^{18}\text{F}$):** O radioisótopo é acoplado a moléculas de glicose fluorodesoxiglicose (FDG). Células tumorais cancerígenas, devido ao seu metabolismo hiperativo (efeito Warburg), absorvem avassaladoramente mais glicose que as células saudáveis. O decaimento por emissão de pósitron ($\beta^+$) do $^{18}\text{F}$ colide com elétrons dos tecidos e sofre aniquilação par, emitindo dois fótons gama coincidentes em sentidos opostos ($180^\circ$), gerando imagens tomográficas tridimensionais que localizam micrometástases milimétricas com precisão ímpar.
3. **Radioterapia e Braquiterapia com Iodo-131 ($^{131}\text{I}$) e Cobalto-60 ($^{60}\text{Co}$):** A tireoide capta seletivamente o iodo. O $^{131}\text{I}$ emite partículas beta que destroem especificamente as células neoplásicas da glândula tireoidiana sem atingir outros órgãos. Fontes de Cobalto-60 geram feixes externos de alta intensidade gama para radioterapia profunda de tumores sólidos inoperáveis.

#### B. Conservação de Alimentos e Esterilização Industrial
A irradiação controlada de alimentos com feixes gama de Cobalto-60 ou Césio-137 esteriliza frutos, grãos, carnes e condimentos sem aplicar calor e sem deixar nenhum vestígio de radioatividade no alimento. A radiação rompe o DNA de bactérias nocivas (*Salmonella*, *Escherichia coli*), fungos e ovos de insetos, além de inibir o brotamento precoce de batatas e cebolas, prolongando o tempo de prateleira comercial de semanas para meses. Da mesma forma, instrumentos cirúrgicos descartáveis, seringas plásticas e próteses são esterilizados dentro de suas próprias embalagens herméticas seladas por irradiação gama.

## Exemplos (Na Prática)

### Exemplo 1: Cálculo da Energia Liberada em uma Reação de Fusão Nuclear
Calcular a energia liberada na fusão de $1{,}0\,\text{mol}$ de núcleos de deutério com $1{,}0\,\text{mol}$ de núcleos de trítio pela reação:
$$^2_1\text{H} + \,^3_1\text{H} \to \,^4_2\text{He} + \,^1_0 n$$
Dados das massas atômicas precisas:
- Massa do Deutério ($^2_1\text{H}$): $2{,}014102\,\text{u}$
- Massa do Trítio ($^3_1\text{H}$): $3{,}016049\,\text{u}$
- Massa do Hélio ($^4_2\text{He}$): $4{,}002603\,\text{u}$
- Massa do Nêutron ($^1_0 n$): $1{,}008665\,\text{u}$
- $1\,\text{u} \approx 1{,}66054 \times 10^{-27}\,\text{kg}$; $c = 3{,}00 \times 10^8\,\text{m/s}$; Constante de Avogadro $N_A = 6{,}02 \times 10^{23}\,\text{mol}^{-1}$.

**Passo 1: Somar as massas dos reagentes:**
$$m_{\text{reagentes}} = 2{,}014102 + 3{,}016049 = 5{,}030151\,\text{u}$$

**Passo 2: Somar as massas dos produtos:**
$$m_{\text{produtos}} = 4{,}002603 + 1{,}008665 = 5{,}011268\,\text{u}$$

**Passo 3: Calcular o defeito de massa ($\Delta m$) por átomo:**
$$\Delta m = m_{\text{reagentes}} - m_{\text{produtos}} = 5{,}030151 - 5{,}011268 = 0{,}018883\,\text{u}$$
Convertendo para quilogramas por evento individual:
$$\Delta m = 0{,}018883 \times (1{,}66054 \times 10^{-27}\,\text{kg}) \approx 3{,}1356 \times 10^{-29}\,\text{kg}$$

**Passo 4: Aplicar a equação de Einstein ($E = \Delta m \cdot c^2$):**
$$E_{\text{átomo}} = (3{,}1356 \times 10^{-29}\,\text{kg}) \times (3{,}00 \times 10^8\,\text{m/s})^2 \approx 2{,}822 \times 10^{-12}\,\text{J}$$

**Passo 5: Multiplicar por um mol de núcleos ($N_A$):**
$$E_{\text{molar}} = (2{,}822 \times 10^{-12}\,\text{J}) \times (6{,}02 \times 10^{23}\,\text{mol}^{-1}) \approx \mathbf{1{,}70 \times 10^{12}\,\text{J/mol} = 1{,}70 \times 10^9\,\text{kJ/mol}}$$
A fusão de meros 5 gramas de reagentes libera a assombrosa energia de **1,7 bilhão de quilojoules** — o equivalente energético da combustão de cerca de 40 toneladas de gasolina de alta octanagem.

### Exemplo 2: O Fator de Balanço de Nêutrons na Fissão
Na fissão nuclear induzida do Plutônio-239:
$$^{239}_{94}\text{Pu} + \,^1_0 n \to \,^{134}_{54}\text{Xe} + \,^{103}_{40}\text{Zr} + k\,^1_0 n$$
Determinar o número $k$ de nêutrons secundários liberados para alimentar a reação em cadeia.

**Passo 1: Conservação do Número de Massa ($A$):**
$$239 + 1 = 134 + 103 + (k \times 1)$$
$$240 = 237 + k \implies k = 240 - 237 = \mathbf{3\text{ nêutrons}}$$
Verificação de carga: $94 + 0 = 54 + 40 + 0 = 94$ (perfeitamente balanceado).
A reação libera 3 nêutrons por fissão, sustentando a criticidade do processo.

## Erros Comuns

| Concepção Incorreta | Realidade Físico-Química e Justificativa Teórica |
| :--- | :--- |
| Supor que alimentos submetidos à irradiação industrial de conservação se tornem radioativos. | A irradiação com fótons gama destrói microrganismos patogênicos sem tocar nos núcleos atômicos do alimento. A energia dos fótons é insuficiente para induzir transmutação nuclear; o alimento não se torna radioativo de modo algum. |
| Confundir o urânio enriquecido de usinas nucleares com o urânio de bombas atômicas. | Usinas elétricas operam com urânio enriquecido a cerca de $3\%\text{ a }5\%$ de $^{235}\text{U}$, sendo fisicamente impossível que o reator sofra uma explosão atômica nuclear. Artefatos bélicos exigem enriquecimento extremo superior a $90\%$ de $^{235}\text{U}$. |
| Acreditar que a fissão nuclear seja um processo sem geração de energia limpa porque gera poluição atmosférica. | Usinas nucleares em operação normal emitem **zero vapor de gases estufa ($\text{CO}_2$, $\text{SO}_2$)**; as nuvens brancas expelidas pelas grandes torres de refrigeração são exclusivamente vapor de água pura condensada. O desafio exclusivo da energia nuclear é o gerenciamento do lixo atômico sólido e a segurança contra acidentes. |
| Imaginar que a fusão nuclear gere rejeitos de alta radioatividade com meias-vidas de milênios como a fissão. | O produto primário da fusão D-T é o gás hélio ($^4\text{He}$), completamente inerte, seguro e atóxico. Apenas as paredes estruturais do reator sofrem ativação neutrônica moderada, com meias-vidas de dezenas de anos, facilmente gerenciáveis. |
| Supor que a quebra de um núcleo na fissão resulte sempre nos mesmos elementos químicos bário e criptônio. | A fissão nuclear é assimétrica e probabilística: um núcleo de $^{235}\text{U}$ pode cindir-se em mais de quarenta pares diferentes de fragmentos físsil (como estrôncio e xenônio, césio e rubídio, etc.). |

## Conexões Interdisciplinares

### 1. Relações Internacionais e Não Proliferação Nuclear
O controle do ciclo do combustível nuclear e o enriquecimento isotópico do urânio por ultracentrífugas a gás constituem o cerne dos tratados geopolíticos globais de segurança. A Agência Internacional de Energia Atômica (AIEA, órgão da ONU com sede em Viena) realiza auditorias e inspeções rotineiras permanentes com sensores em usinas de todo o planeta sob a égide do Tratado de Não Proliferação Nuclear (TNP), garantindo que as tecnologias de enriquecimento de urânio e reprocessamento de plutônio sejam utilizadas exclusivamente para matrizes elétricas pacíficas e medicina, prevenindo o desvio clandestino para a proliferação de arsenais atômicos bélicos.

### 2. Astrofísica Estelar e a Nucleossíntese dos Elementos Químicos
Todos os elementos químicos presentes no universo mais pesados que o hidrogênio e o hélio foram "forjados" por reações de fusão termonuclear no coração de estrelas massivas ao longo de bilhões de anos. Estrelas adultas fundem hidrogênio em hélio; supergigantes fundem hélio em carbono e oxigênio, e subsequentemente em silício até colapsarem no ferro. Elementos mais pesados que o ferro (como ouro, platina e urânio) exigem quantidades astronômicas de energia, sendo sintetizados exclusivamente em eventos cósmicos cataclísmicos de explosão de supernovas ou colisões de estrelas de nêutrons (quilonovas). Cada átomo de ferro da hemoglobina do sangue humano e cada átomo de ouro de uma joia foram forjados na fornalha nuclear de estrelas que explodiram antes do nascimento do nosso Sistema Solar.

### 3. Engenharia de Materiais Extremos: A Primeira Parede dos Tokamaks
Projetar o interior de um reator de fusão nuclear como o ITER exige o desenvolvimento dos materiais mais resistentes já concebidos pela ciência. Os blocos do desviador (*divertor*) do reator devem suportar fluxos contínuos de calor de mais de $20\,\text{MW/m}^2$ (equivalente ao fluxo térmico na superfície do Sol) sob bombardeamento ininterrupto de nêutrons energéticos de $14\,\text{MeV}$. Os engenheiros utilizam compósitos de tungstênio de ultra-alta pureza resfriados criogenicamente por canais de hélio supercrítico, demonstrando a fronteira de integração entre física nuclear, mecânica quântica e ciência dos materiais.

## Resumo para Revisão

- **Transmutação Artificial:** Conversão forçada de um núcleo estável em outro elemento por bombardeamento de partículas aceleradas ($p, \alpha, n$).
- **Fissão Nuclear:** Quebra de um núcleo pesado ($^{235}\text{U}$, $^{239}\text{Pu}$) induzida por nêutrons térmicos, originando dois núcleos médios, novos nêutrons e imensa energia.
- **Reação em Cadeia:** Nêutrons liberados na fissão induzem novas fissões em núcleos vizinhos. Requer **massa crítica**.
- **Reator Nuclear de Fissão (PWR):** Controla a reação em cadeia através de barras de controle (absorvedores de nêutrons como cádmio/boro) e moderadores (água que desacelera nêutrons).
- **Fusão Nuclear:** União forçada de núcleos leves ($^2\text{H} + \,^3\text{H} \to \,^4\text{He} + n$) sob temperaturas colossais ($> 100\text{ milhões de }^\circ\text{C}$), vencendo a repulsão de Coulomb e formando plasma confinado magneticamente (Tokamak).
- **Equivalência de Einstein:** $E = \Delta m \cdot c^2$. O defeito de massa ($\Delta m$) converte-se em energia de ligação nuclear ($E_b$).
- **Medicina Nuclear:**
  - Diagnóstico: $^{99m}\text{Tc}$ (cintilografia óssea/cardíaca), $^{18}\text{F}$ (PET-Scan oncológico).
  - Terapia: $^{131}\text{I}$ (tireoide), $^{60}\text{Co}$ (radioterapia profunda).
- **Irradiação de Alimentos:** Elimina bactérias e pragas sem tornar os alimentos radioativos.

## Referências

- ATKINS, Peter; JONES, Loretta; LAVERMAN, Leroy. **Princípios de Química**: Questionando a vida moderna e o meio ambiente. 7. ed. Porto Alegre: Bookman, 2018.
- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**: Ensino Médio — Área de Ciências da Natureza e suas Tecnologias. Brasília: MEC, 2018.
- BROWN, Theodore L. et al. **Química**: A Ciência Central. 13. ed. São Paulo: Pearson Education do Brasil, 2016.
- CHANG, Raymond; GOLDSBY, Kenneth A. **Química**. 11. ed. Porto Alegre: AMGH, 2013.
- FELTRE, Ricardo. **Química**: Físico-Química. v. 2. 6. ed. São Paulo: Moderna, 2004.
- RUSSELL, John B. **Química Geral**. 2. ed. São Paulo: Makron Books, 1994. v. 2.

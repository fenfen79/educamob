---
série: "2ª Série"
disciplina: "Química"
unidade_temática: "Eletroquímica III — Eletrólise e Leis de Faraday"
objeto_de_conhecimento: "Estequiometria da Eletrólise, Leis de Faraday, Galvanoplastia e Eletrorefino"
habilidades: "EM13CNT101, EM13CNT301, EM13CNT302"
pré-requisitos: "Eletrólise Ígnea e Aquosa (qui2-c15-obj1-eletrolise-ignea-aquosa-criterios-descarga.md)"
nível_dificuldade: "Avançado"
tempo_estimado_de_leitura: "35 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Leis de Faraday", "Constante de Faraday", "Carga Elétrica Q", "Corrente Elétrica", "Massa Eletrodepositada", "Galvanoplastia", "Eletrorefino de Metais", "Rendimento Faradaico"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); FELTRE, Ricardo. Química: Físico-Química (Volume 2). Moderna, 2004; ATKINS, Peter; JONES, Loretta. Princípios de Química. Bookman, 2018; BROWN, Theodore L. et al. Química: A Ciência Central. Pearson, 2016; SKOOG, Douglas A. et al. Fundamentos de Química Analítica. Cengage, 2014."
---

# Estequiometria da Eletrólise, Leis de Faraday, Galvanoplastia e Eletrorefino

## Conceitos

### 1. A Natureza Quantitativa da Eletrólise
Enquanto o estudo qualitativo da eletrólise se dedica a identificar quais espécies químicas sofrem oxidação e redução nos eletrodos, a **estequiometria eletroquímica** quantifica a relação matemática exata entre a **quantidade de carga elétrica** que atravessa a cuba eletrolítica e a **massa de substância transformada ou o volume de gás desprendido** (Feltre, 2004, p. 412).

Em 1834, o cientista britânico Michael Faraday enunciou experimentalmente as duas leis fundamentais que regem esses fenômenos quantitativos, décadas antes que o elétron fosse descoberto e conceituado como partícula fundamental por J. J. Thomson.

### 2. A Carga Elétrica e a Corrente Contínua
Na física clássica, a corrente elétrica ($i$) é a taxa temporal com que a carga elétrica líquida ($Q$) atravessa a secção transversal de um condutor metálico:
$$i = \frac{Q}{\Delta t} \implies \mathbf{Q = i \cdot \Delta t}$$
- $Q$: quantidade de carga elétrica, expressa na unidade SI de **Coulombs ($\text{C}$)**.
- $i$: intensidade da corrente elétrica contínua, expressa em **Ampères ($\text{A}$)** ($\text{1 A = 1 C/s}$).
- $\Delta t$: intervalo de tempo decorrido, expresso obrigatoriamente na unidade SI de **segundos ($\text{s}$)**.

### 3. A Constante Fundamental de Faraday ($F$)
Cada elétron individual carrega consigo a carga elementar fundamental de magnitude negativa:
$$e = 1{,}6021766 \times 10^{-19}\,\text{C}$$

Na química, calculamos quantidades de matéria com base na unidade macroscópica de mol ($N_A = 6{,}02214 \times 10^{23}\,\text{entidades/mol}$). Multiplicando a carga de um único elétron pela constante de Avogadro, obtém-se a carga elétrica total transportada por **um mol de elétrons**, grandeza físico-química denominada **Constante de Faraday ($F$)**:
$$F = e \cdot N_A = (1{,}6021766 \times 10^{-19}\,\text{C/elétron}) \times (6{,}02214 \times 10^{23}\,\text{elétrons/mol})$$
$$F = 96.485{,}3\,\text{C/mol de elétrons} \approx \mathbf{96.500\,\text{C/mol de } e^-}$$

A constante de Faraday estabelece a ponte estequiométrica definitiva entre o mundo microscópico das partículas subatômicas e as medidas elétricas macroscópicas de bancada: **sempre que $96.500\,\text{Coulombs}$ de carga atravessam o circuito, exatamente $1{,}0\,\text{mol}$ de elétrons foi transferido nos eletrodos**.

### 4. As Leis Quantitativas de Michael Faraday

#### A. Primeira Lei de Faraday:
> *"A massa de uma substância depositada, consumida ou liberada em um eletrodo durante a eletrólise é diretamente proporcional à quantidade de carga elétrica total ($Q$) que atravessou a solução eletrolítica."*
$$m \propto Q \implies m \propto (i \cdot \Delta t)$$

#### B. Segunda Lei de Faraday:
> *"Para uma mesma quantidade fixa de carga elétrica que atravessa cubas eletrolíticas contendo diferentes eletrólitos, as massas das diferentes substâncias transformadas são diretamente proporcionais aos seus respectivos equivalentes-grama químicos ($E_q = M / n$)."*
$$m \propto \frac{M}{n}$$
- $M$: massa molar da substância química em $\text{g/mol}$.
- $n$: número de mols de elétrons envolvidos na semirreação redox correspondente (valência eletroquímica).

#### C. Dedução da Equação Geral Unificada da Eletrólise:
Considere a semirreação geral de redução catódica de um cátion metálico:
$$\text{M}^{n+}_{(aq)} + n\,e^- \to \text{M}_{(s)}$$

Pela estequiometria molar fundamental da semirreação:
- Para depositar $1\,\text{mol}$ do metal $\text{M}$ (massa molar $M$ em gramas), são necessários $n\,\text{mols}$ de elétrons.
- Como $1\,\text{mol de }e^-$ corresponde à carga $F = 96.500\,\text{C}$, a deposição de $M$ gramas requer uma carga de $n \times F$ Coulombs.

Montando a proporção estequiométrica direta:
$$\begin{array}{ccc}
\text{Massa Depositada} & \longleftrightarrow & \text{Carga Elétrica} \\
M\,\text{gramas} & \longleftrightarrow & n \cdot F\,\text{Coulombs} \\
m & \longleftrightarrow & Q = i \cdot \Delta t
\end{array}$$

Multiplicando cruzado:
$$m \cdot (n \cdot F) = M \cdot (i \cdot \Delta t)$$
Isolando a massa $m$:
$$\mathbf{m = \frac{M \cdot i \cdot \Delta t}{n \cdot F}}$$

Essa é a **fórmula unificada da eletrólise quantitativa**.
- $m$: massa em gramas ($\text{g}$).
- $M$: massa molar da substância ($\text{g/mol}$).
- $i$: corrente elétrica em ampères ($\text{A}$).
- $\Delta t$: tempo em segundos ($\text{s}$).
- $n$: número de elétrons trocados na semirreação de interesse.
- $F$: $96.500\,\text{C/mol de }e^-$.

### 5. Cálculo Estequiométrico de Volumes Gasosos e Rendimento Faradaico

#### A. Volume de Gases Desprendidos:
Quando o produto da eletrólise é uma espécie gasosa (como $\text{H}_2$, $\text{O}_2$ ou $\text{Cl}_2$):
1. Determina-se a quantidade de matéria de elétrons transferida: $n_{e^-} = \frac{i \cdot \Delta t}{F}$.
2. Utiliza-se a proporção estequiométrica da semirreação para achar os mols de gás formado ($n_{\text{gás}}$):
   - Para $\text{H}_2$: $2\text{H}^+ + 2e^- \to \text{H}_2 \implies 2\,\text{mols de }e^- : 1\,\text{mol de }\text{H}_2$.
   - Para $\text{Cl}_2$: $2\text{Cl}^- \to \text{Cl}_2 + 2e^- \implies 2\,\text{mols de }e^- : 1\,\text{mol de }\text{Cl}_2$.
   - Para $\text{O}_2$: $2\text{H}_2\text{O} \to \text{O}_2 + 4\text{H}^+ + 4e^- \implies 4\,\text{mols de }e^- : 1\,\text{mol de }\text{O}_2$.
3. Converte-se para volume aplicando o volume molar nas CNTP ($22{,}4\,\text{L/mol}$ ou $22{,}7\,\text{L/mol}$) ou a Equação dos Gases Ideais ($P V = n R T$) para quaisquer condições arbitrárias de temperatura e pressão.

#### B. Rendimento de Corrente (Eficiência Faradaica, $\eta$):
Nos processos industriais reais, parte da corrente elétrica pode ser dissipada por efeito Joule resistivo na solução ou consumida por reações paralelas indesejadas (como a eletrólise parasita da água). A **eficiência faradaica ($\eta$)** é a razão percentual entre a massa real obtida experimentalmente e a massa teórica calculada pela Lei de Faraday:
$$\eta = \frac{m_{\text{real}}}{m_{\text{teórica}}} \times 100$$

### 6. Aplicações Tecnológicas: Galvanoplastia e Eletrodeposição
A **galvanoplastia** é a técnica industrial de revestir a superfície de uma peça condutora barata com uma camada ultrafina, esteticamente perfeita e resistente de um metal nobre ou anticorrosivo através de eletrodeposição catódica controlada (Skoog et al., 2014, p. 550).
- **Montagem Eletrolítica Clássica:**
  - A peça metálica a ser revestida (um anel de latão, um talher de ferro, um para-choque automotivo) deve atuar compulsoriamente como o **Cátodo (Polo $-$)**.
  - O metal nobre que formará o revestimento atua como o **Ânodo (Polo $+$)** de sacrifício, regenerando continuamente os íons em solução.
  - O eletrólito contém um sal solúvel do metal que se deseja depositar.
- **Processos Mais Frequentes:**
  - **Douramento (Eletrodeposição de Ouro):** Banho de cianeto de ouro, $\text{Au(CN)}_2^-$. Ouro deposita-se em joias e contatos de placas de circuito impresso de computadores.
  - **Cromagem:** Banho de ácido crômico ($\text{CrO}_3 / \text{H}_2\text{SO}_4$) depositando cromo brilhante e extremamente duro sobre ligas automotivas e ferramentas mecânicas.
  - **Niquelagem e Prateação:** Confere brilho, acabamento estético e proteção contra corrosão por contato.

## Exemplos (Na Prática)

### Exemplo 1: Cálculo da Massa de Cobre Eletrodepositada
Uma corrente contínua constante de $5{,}0\,\text{A}$ atravessa uma célula eletrolítica contendo solução aquosa de sulfato de cobre(II) ($\text{CuSO}_4$) durante exatamente $32\,\text{minutos e }10\,\text{segundos}$. Sabendo que a massa molar do cobre é $63{,}5\,\text{g/mol}$ e que $1\,F = 96.500\,\text{C/mol}$, calcular a massa de cobre metálico puríssimo depositada sobre o cátodo.

**Passo 1: Converter o tempo para a unidade SI fundamental (segundos):**
$$\Delta t = (32 \times 60\,\text{s}) + 10\,\text{s} = 1920\,\text{s} + 10\,\text{s} = 1930\,\text{s}$$

**Passo 2: Calcular a carga elétrica total transportada ($Q$):**
$$Q = i \cdot \Delta t = 5{,}0\,\text{A} \times 1930\,\text{s} = 9650\,\text{Coulombs}$$

**Passo 3: Determinar a quantidade de matéria de elétrons ($n_{e^-}$):**
$$n_{e^-} = \frac{Q}{F} = \frac{9650\,\text{C}}{96.500\,\text{C/mol}} = 0{,}10\,\text{mol de elétrons}$$

**Passo 4: Analisar a semirreação catódica do cobre:**
$$\text{Cu}^{2+}_{(aq)} + 2\,e^- \to \text{Cu}_{(s)}$$
A proporção estequiométrica indica:
$$2\,\text{mols de }e^- \longleftrightarrow 1\,\text{mol de }\text{Cu} \longleftrightarrow 63{,}5\,\text{g}$$

Montando a regra estequiométrica:
$$m = \frac{0{,}10\,\text{mol de }e^- \times 63{,}5\,\text{g}}{2\,\text{mols de }e^-} = \frac{6{,}35\,\text{g}}{2} = \mathbf{3{,}175\,\text{g}}$$
A massa de cobre depositada com precisão no cátodo é de $3{,}175$ gramas.

### Exemplo 2: Determinação do Volume de Gás Cloro Desprendido nas CNTP
Na eletrólise de salmoura saturada de $\text{NaCl}$ operando em uma fábrica de soda cáustica, faz-se passar uma corrente de $100\,\text{A}$ durante $965\,\text{segundos}$. Qual o volume de gás cloro molecular ($\text{Cl}_2$) recolhido no ânodo, medido nas Condições Normais de Temperatura e Pressão (CNTP, volume molar $= 22{,}4\,\text{L/mol}$)?

**Passo 1: Calcular a carga total ($Q$) e os mols de elétrons:**
$$Q = 100\,\text{A} \times 965\,\text{s} = 96.500\,\text{C}$$
$$n_{e^-} = \frac{96.500\,\text{C}}{96.500\,\text{C/mol}} = 1{,}0\,\text{mol de elétrons}$$

**Passo 2: Estequiometria da semirreação anódica:**
$$2\,\text{Cl}^-_{(aq)} \to \text{Cl}_{2(g)} + 2\,e^-$$
A proporção mostra que $2\,\text{mols de }e^-$ liberam $1\,\text{mol de }\text{Cl}_2$ ($22{,}4\,\text{L}$ nas CNTP).

**Passo 3: Calcular o volume de gás desprendido:**
$$V_{\text{Cl}_2} = \frac{1{,}0\,\text{mol de }e^- \times 22{,}4\,\text{L}}{2\,\text{mols de }e^-} = \mathbf{11{,}2\,\text{L}}$$
Desprendem-se exatamente $11{,}2$ litros de gás cloro na indústria.

## Erros Comuns

| Concepção Incorreta | Realidade Físico-Química e Justificativa Teórica |
| :--- | :--- |
| Utilizar o tempo em minutos ou horas na fórmula $Q = i \cdot t$. | O Ampère é dimensionalmente igual a Coulomb por segundo ($\text{C/s}$). O tempo de eletrólise deve ser **obrigatoriamente convertido em segundos** para que as grandezas físicas fechem dimensionalmente. |
| Esquecer de dividir a quantidade de matéria pelo número de elétrons ($n$) da semirreação. | A deposição de cátions monovalentes ($\text{Ag}^+$) requer $1\,F$ por mol; cátions bivalentes ($\text{Cu}^{2+}$) requerem $2\,F$ por mol; trivalentes ($\text{Al}^{3+}$) requerem $3\,F$ por mol. Não ajustar o valor de $n$ gera erros de 2 a 3 vezes no resultado final. |
| Conectar a peça que se deseja pratear ou dourar no ânodo da cuba eletrolítica de galvanoplastia. | Se a peça for colocada no ânodo (polo positivo), ela sofrerá oxidação destrutiva, correndo o risco de dissolver-se no banho em vez de ser revestida. A peça a ser recoberta deve atuar estritamente como o **Cátodo (Polo $-$)**. |
| Supor que a Constante de Faraday varie de acordo com o elemento químico eletrolisado. | A Constante de Faraday ($F \approx 96.500\,\text{C/mol}$) é uma constante física universal correspondente à carga de um mol de elétrons puros, sendo invariável para qualquer reação da química. |
| Acreditar que todo volume de gás liberado ocupe 22,4 L mesmo fora das condições normais (CNTP). | O volume de $22{,}4\,\text{L/mol}$ só é estritamente válido nas CNTP ($0\,^\circ\text{C}$ e $1\,\text{atm}$). Sob outras temperaturas e pressões, deve-se usar a equação de Clapeyron $V = nRT/P$. |

## Conexões Interdisciplinares

### 1. Nanotecnologia e Microeletrônica: A Fabricação de Microprocessadores
Na fabricação de chips de silício de última geração com litografia de $3\,\text{nanômetros}$ (utilizados em smartphones e servidores de inteligência artificial), bilhões de transistores microscópicos são interconectados por trilhas condutoras ultrafinas de cobre. A deposição dessas trilhas não é feita por evaporação física, mas sim por **eletrodeposição eletroquímica em escala atômica (ECD - Electrochemical Deposition)**. Controlando pulsos ultracurtos de corrente em milissegundos com precisão faradaica, os robôs depositam átomos de cobre monocristalino sem vacâncias no fundo de trincheiras de escala nanométrica, garantindo o tráfego veloz de dados sem sobreaquecimento térmico.

### 2. Medicina Cirúrgica: Implantes de Titânio e Anodização Eletroquímica
Próteses ósseas ortopédicas e implantes dentários de titânio passam por um processo eletroquímico controlado denominado **anodização**. O implante de titânio é posicionado como o ânodo em uma cuba eletrolítica com ácido fosfórico ou sulfúrico. A corrente elétrica impressa força a oxidação da superfície metálica, crescendo uma camada controlada de dióxido de titânio ($\text{TiO}_2$) nanoporoso com espessura de centenas de nanômetros. Essa camada eletroquímica nanoporosa acelera a **osteointegração**: osteoblastos (células ósseas humanas) proliferam nos poros microscópicos do óxido, unindo o implante ao osso em metade do tempo clínico convencional.

### 3. História da Moeda e Ourivesaria: A Invenção da Galvanoplastia
Em 1838, o físico e engenheiro prussiano Moritz von Jacobi (irmão do famoso matemático Carl Jacobi) descobriu que podia replicar medalhas, esculturas e tipos gráficos reproduzindo relevos com perfeição atômica por eletrodeposição galvânica, técnica batizada de *galvanotipia*. A técnica revolucionou a história da impressão de notas de papel-moeda à prova de falsificação pelos Bancos Centrais e permitiu que a ourivesaria clássica democratizasse o acesso a talheres e adornos de prata fina para toda a sociedade do século XIX.

## Resumo para Revisão

- **Carga Elétrica:** $Q = i \cdot \Delta t$ ($Q$ em Coulombs, $i$ em Ampères, $t$ obrigatoriamente em **segundos**).
- **Constante de Faraday ($F$):** Carga de $1\,\text{mol de elétrons} = 96.485\,\text{C} \approx \mathbf{96.500\,\text{C/mol de } e^-}$.
- **Fórmula Geral da Eletrólise:** $\mathbf{m = \frac{M \cdot i \cdot \Delta t}{n \cdot F}}$
  - $M$: Massa molar ($\text{g/mol}$).
  - $n$: Mols de elétrons trocados na semirreação balanceada.
- **Leis de Faraday:**
  - 1ª Lei: A massa transformada é proporcional à carga elétrica ($m \propto Q$).
  - 2ª Lei: Massas transformadas por uma mesma carga são proporcionais aos equivalentes-grama ($m \propto M/n$).
- **Volume Gasoso:** Determina-se a quantidade de mols de elétrons ($Q/F$), calcula-se os mols de gás via estequiometria redox e multiplica-se pelo volume molar ($22{,}4\,\text{L/mol}$ nas CNTP).
- **Galvanoplastia:** A peça a ser recoberta deve ser conectada compulsoriamente como **Cátodo (Polo $-$)**; o metal de revestimento atua como **Ânodo (Polo $+$)** de reposição.
- **Eficiência Faradaica ($\eta$):** $\eta = (m_{\text{real}} / m_{\text{teórica}}) \times 100$.

## Referências

- ATKINS, Peter; JONES, Loretta; LAVERMAN, Leroy. **Princípios de Química**: Questionando a vida moderna e o meio ambiente. 7. ed. Porto Alegre: Bookman, 2018.
- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**: Ensino Médio — Área de Ciências da Natureza e suas Tecnologias. Brasília: MEC, 2018.
- BROWN, Theodore L. et al. **Química**: A Ciência Central. 13. ed. São Paulo: Pearson Education do Brasil, 2016.
- CHANG, Raymond; GOLDSBY, Kenneth A. **Química**. 11. ed. Porto Alegre: AMGH, 2013.
- FELTRE, Ricardo. **Química**: Físico-Química. v. 2. 6. ed. São Paulo: Moderna, 2004.
- SKOOG, Douglas A. et al. **Fundamentos de Química Analítica**. 9. ed. São Paulo: Cengage Learning, 2014.

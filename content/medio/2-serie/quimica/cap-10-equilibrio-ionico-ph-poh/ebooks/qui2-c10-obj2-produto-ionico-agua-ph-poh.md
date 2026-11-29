---
série: "2ª Série"
disciplina: "Química"
unidade_temática: "Equilíbrio Iônico da Água, pH e pOH"
objeto_de_conhecimento: "Autoionização da Água, Produto Iônico Kw, Escalas de pH e pOH e Indicadores"
habilidades: "EM13CNT101, EM13CNT301, EM13CNT302"
pré-requisitos: "Equilíbrio Iônico Ácido-Base e Constantes Ka e Kb (qui2-c10-obj1-equilibrio-acido-base-lei-ostwald.md)"
nível_dificuldade: "Intermediário"
tempo_estimado_de_leitura: "35 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Autoionização da Água", "Produto Iônico Kw", "Escala de pH", "Escala de pOH", "Indicadores Ácido-Base", "Faixa de Viragem", "Potenciometria", "pHmetro"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); FELTRE, Ricardo. Química: Físico-Química (Volume 2). Moderna, 2004; ATKINS, Peter; JONES, Loretta. Princípios de Química. Bookman, 2018; BROWN, Theodore L. et al. Química: A Ciência Central. Pearson, 2016; SKOOG, Douglas A. et al. Fundamentos de Química Analítica. Cengage, 2014."
---

# Autoionização da Água, Produto Iônico Kw, Escalas de pH e pOH e Indicadores

## Conceitos

### 1. A Autoionização da Água e a Constante de Auto-protólise ($K_w$)
Mesmo após sofrer os mais rigorosos e sucessivos processos de purificação por desionização, osmose reversa e destilações fracionadas múltiplas, a água pura exibe uma condutividade elétrica mensurável, embora extremamente diminuta ($\approx 0{,}055\\text{ }\\mu\\text{S/cm}$ a $25\\text{ }^\\circ\\text{C}$). Esse fenômeno físico decorre de sua capacidade de atuar concomitantemente como doador e receptor de prótons (comportamento anfótero ou anfifrótico), sofrendo autoionização reversível através de um processo de transferência protônica bimolecular:
$$\\text{H}_2\\text{O}_{(l)} + \\text{H}_2\\text{O}_{(l)} \\rightleftharpoons \\text{H}_3\\text{O}^+_{(aq)} + \\text{OH}^-_{(aq)}$$

Na notação condensada amplamente consagrada na literatura pedagógica e acadêmica internacional:
$$\\text{H}_2\\text{O}_{(l)} \\rightleftharpoons \\text{H}^+_{(aq)} + \\text{OH}^-_{(aq)}$$

Como a densidade da água a $25\\text{ }^\\circ\\text{C}$ é de aproximadamente $0{,}997\\text{ g/mL}$ e sua massa molar é $18{,}015\\text{ g/mol}$, a concentração da água pura líquida é praticamente constante e igual a:
$$[\\text{H}_2\\text{O}] = \\frac{997\\text{ g/L}}{18{,}015\\text{ g/mol}} \\approx 55{,}35\\text{ mol/L}$$

Sendo a fração que sofre autoionização infinitesimalmente pequena frente à massa total de solvente, a atividade termodinâmica da água líquida é considerada unitária e incorporada à constante de equilíbrio, originando o **produto iônico da água ($K_w$)**:
$$K_w = [\\text{H}^+] [\\text{OH}^-]$$

Medições condutimétricas e potenciométricas de altíssima exatidão mostram que na água pura, a $25\\text{ }^\\circ\\text{C}$, as concentrações de íons hidrogênio e hidróxido são estritamente estequiométricas:
$$[\\text{H}^+] = [\\text{OH}^-] = 1{,}0 \\times 10^{-7}\\text{ mol/L}$$

Substituindo esses valores numéricos na expressão da constante:
$$K_w = (1{,}0 \\times 10^{-7}) \\times (1{,}0 \\times 10^{-7}) = 1{,}0 \\times 10^{-14} \\quad (\\text{a } 25\\text{ }^\\circ\\text{C})$$

#### Termodinâmica e Efeito da Temperatura em $K_w$
A quebra heterolítica de ligações covalentes $\text{O}-\text{H}$ para separar cargas elétricas opostas ($\text{H}^+$ e $\text{OH}^-$) contra a atração eletrostática é um processo estritamente endotérmico ($\Delta H > 0$). De acordo com o Princípio de Le Chatelier, ao elevar a temperatura do sistema aquoso:
- O equilíbrio da autoionização é impulsionado no sentido direto ($\to$).
- O valor numérico de $K_w$ **aumenta**.

Variação experimental de $K_w$ com a temperatura:
- A $0\\text{ }^\\circ\\text{C}$: $K_w = 1{,}14 \\times 10^{-15} \\implies [\\text{H}^+] = 3{,}38 \\times 10^{-8}\\text{ mol/L}$ (ponto de neutralidade: $pH = 7{,}47$).
- A $25\\text{ }^\\circ\\text{C}$: $K_w = 1{,}00 \\times 10^{-14} \\implies [\\text{H}^+] = 1{,}00 \\times 10^{-7}\\text{ mol/L}$ (ponto de neutralidade: $pH = 7{,}00$).
- A $60\\text{ }^\\circ\\text{C}$: $K_w = 9{,}61 \\times 10^{-14} \\implies [\\text{H}^+] = 3{,}10 \\times 10^{-7}\\text{ mol/L}$ (ponto de neutralidade: $pH = 6{,}51$).
- A $100\\text{ }^\\circ\\text{C}$: $K_w \\approx 5{,}13 \\times 10^{-13} \\implies [\\text{H}^+] = 7{,}16 \\times 10^{-7}\\text{ mol/L}$ (ponto de neutralidade: $pH = 6{,}14$).

*Princípio Fundamental de Neutralidade:* Uma solução é quimicamente neutra se, e somente se, $[\\text{H}^+] = [\\text{OH}^-]$. A neutralidade não é definida rigidamente pelo valor numérico absoluto $pH = 7{,}00$, pois $pH = 7{,}00$ só corresponde à neutralidade a $25\\text{ }^\\circ\\text{C}$. A $100\\text{ }^\\circ\\text{C}$, uma água com $pH = 6{,}14$ é perfeitamente neutra.

### 2. Definição Logarítmica das Escalas de pH e pOH
Trabalhar rotineiramente no laboratório ou na indústria com concentrações exponenciais diminutas variando entre $10^{-1}$ e $10^{-14}\\text{ mol/L}$ é matematicamente inconveniente e suscetível a erros de notação. Para contornar essa barreira operacional, o bioquímico dinamarquês Peter Lauritz Sørensen propôs em 1909 a transformação dessas grandezas em uma escala logarítmica de base 10, denominada **potencial hidrogeniônico (pH)** e **potencial hidroxiliônico (pOH)**:
$$pH = -\\log_{10}[\\text{H}^+] = \\log_{10}\\left(\\frac{1}{[\\text{H}^+]}\\right)$$
$$pOH = -\\log_{10}[\\text{OH}^-] = \\log_{10}\\left(\\frac{1}{[\\text{OH}^-]}\\right)$$

Para recuperar a concentração molar a partir dos potenciais:
$$[\\text{H}^+] = 10^{-pH}$$
$$[\\text{OH}^-] = 10^{-pOH}$$

Aplicando o operador matemático $p$ ($-\\log$) a ambos os membros da relação do produto iônico $K_w = [\\text{H}^+][\\text{OH}^-]$:
$$-\\log(K_w) = -\\log([\\text{H}^+] [\\text{OH}^-]) = -\\log[\\text{H}^+] - \\log[\\text{OH}^-]$$
$$pK_w = pH + pOH$$

À temperatura padrão de $25\\text{ }^\\circ\\text{C}$, onde $K_w = 1{,}0 \\times 10^{-14}$:
$$pK_w = -\\log(10^{-14}) = 14{,}00$$
Portanto, a $25\\text{ }^\\circ\\text{C}$:
$$pH + pOH = 14{,}00$$

### 3. A Escala Clássica de Acidez a $25\\text{ }^\\circ\\text{C}$
Com base na interdependência estrita imposta pela constante $K_w$, temos a $25\\text{ }^\\circ\\text{C}$:
1. **Meio Ácido:** Ocorre quando adicionamos solutos que introduzem íons $\text{H}^+$ em excesso (ácidos):
   $$[\\text{H}^+] > 10^{-7}\\text{ mol/L} \\iff [\\text{OH}^-] < 10^{-7}\\text{ mol/L} \\implies pH < 7{,}00 \\quad (\\text{e } pOH > 7{,}00)$$
2. **Meio Neutro:** Concentrações iônicas rigorosamente idênticas:
   $$[\\text{H}^+] = [\\text{OH}^-] = 10^{-7}\\text{ mol/L} \\implies pH = 7{,}00 \\quad (\\text{e } pOH = 7{,}00)$$
3. **Meio Básico (Alcalino):** Ocorre quando adicionamos bases que fornecem $\text{OH}^-$ ou consomem $\text{H}^+$:
   $$[\\text{H}^+] < 10^{-7}\\text{ mol/L} \\iff [\\text{OH}^-] > 10^{-7}\\text{ mol/L} \\implies pH > 7{,}00 \\quad (\\text{e } pOH < 7{,}00)$$

*Nota Conceitual sobre a Amplitude da Escala:* É incorreto afirmar que a escala de pH é confinada aos limites estritos de 0 a 14. Em soluções extremamente concentradas de ácidos fortes (por exemplo, $\text{HCl}$ a $2{,}0\\text{ mol/L}$), temos $[\\text{H}^+] = 2{,}0\\text{ mol/L}$, resultando em $pH = -\\log(2{,}0) = -0{,}30$ (pH negativo). De modo idêntico, para $\text{NaOH}$ a $2{,}0\\text{ mol/L}$, $[\\text{OH}^-] = 2{,}0\\text{ mol/L}$, originando $pOH = -0{,}30$ e $pH = 14{,}30$. Os limites de 0 a 14 refletem apenas a faixa em que o solvente água pura não tem suas propriedades ideais perturbadas por concentrações molares extremas.

### 4. Metodologias de Medição: Indicadores Ácido-Base e o pHmetro
A quantificação do pH de um meio aquoso é realizada rotineiramente por dois métodos complementares:

#### A. Indicadores Visuais Ácido-Base
Indicadores visuais são ácidos orgânicos fracos (representados por $\text{HIn}$) ou bases orgânicas fracas de grande complexidade estrutural que exibem colorações intensamente diferentes em suas formas conjugadas protonada e desprotonada:
$$\\text{HIn}_{(aq)}\\text{ [Cor A]} + \\text{H}_2\\text{O}_{(l)} \\rightleftharpoons \\text{In}^-_{(aq)}\\text{ [Cor B]} + \\text{H}_3\\text{O}^+_{(aq)}$$

A constante de equilíbrio do indicador ($K_{In}$) é definida por:
$$K_{In} = \\frac{[\\text{H}_3\\text{O}^+] [\\text{In}^-]}{[\\text{HIn}]}$$

Reescrevendo em termos logarítmicos através da equação de Henderson-Hasselbalch:
$$pH = pK_{In} + \\log\\left(\\frac{[\\text{In}^-]}{[\\text{HIn}]}\\right)$$

O olho humano só consegue discernir nitidamente a cor pura de uma espécie sobre a outra quando a concentração dessa espécie supera a outra em pelo menos dez vezes:
- Se $[\\text{HIn}] \\ge 10 [\\text{In}^-]$: enxerga-se exclusivamente a **Cor A** ($pH \\le pK_{In} - 1$).
- Se $[\\text{In}^-] \\ge 10 [\\text{HIn}]$: enxerga-se exclusivamente a **Cor B** ($pH \\ge pK_{In} + 1$).
- Na faixa intermediária onde $\\frac{1}{10} < \\frac{[\\text{In}^-]}{[\\text{HIn}]} < 10$, observa-se uma mistura gradativa de cores. Essa região é denominada **faixa ou intervalo de viragem**:
$$\\Delta pH_{\\text{viragem}} = pK_{In} \\pm 1$$

Principais Indicadores do Laboratório Didático e Analítico:
- **Fenolftaleína ($pK_{In} \\approx 9{,}4$):** Incolor em meio ácido e neutro ($pH < 8{,}2$); adquire coloração rosa intensa/carmesim em meio francamente alcalino ($pH > 10{,}0$).
- **Azul de Bromotimol ($pK_{In} \\approx 7{,}1$):** Amarelo em meio ácido ($pH < 6{,}0$), verde na neutralidade fisiológica ($pH \\approx 6{,}8 - 7{,}2$) e azul em meio alcalino ($pH > 7{,}6$).
- **Alaranjado de Metila ($pK_{In} \\approx 3{,}7$):** Vermelho em meio muito ácido ($pH < 3{,}1$) e amarelo em meios com $pH > 4{,}4$.
- **Tornassol:** Vermelho em meio ácido ($pH < 4{,}5$) e azul em meio básico ($pH > 8{,}3$).

#### B. Método Potenciométrico (O pHmetro)
Para determinações instrumentais exatas, utiliza-se o **pHmetro**, um potenciômetro eletrônico de alta impedância acoplado a um eletrodo combinado de vidro. O eletrodo de vidro possui uma membrana ultrafina de silicato hidratado sensível especificamente à atividade dos íons $\text{H}^+$. A diferença de potencial elétrico ($\Delta E$) que se desenvolve entre a face externa da membrana (em contato com a solução teste) e o eletrodo de referência interno de $\text{Ag/AgCl}$ em $\text{KCl}$ saturado varia linearmente com o pH segundo a clássica **Equação de Nernst**:
$$\\Delta E = E^\\circ - \\frac{2{,}303 R T}{F} \\times pH$$
A $25\\text{ }^\\circ\\text{C}$, cada variação unitária de uma unidade de pH gera uma resposta potenciométrica precisa de aproximadamente $59{,}16\\text{ mV}$, permitindo medições contínuas com exatidão de até duas a três casas decimais.

## Exemplos (Na Prática)

### Exemplo 1: Determinação de pH e pOH em Solução de Eletrólito Forte Monoprótico
Calcular o pH, o pOH e a concentração molar de $[\\text{OH}^-]$ de uma solução aquosa de ácido clorídrico ($\text{HCl}$) preparada na concentração de $0{,}0050\\text{ mol/L}$ ($5{,}0 \\times 10^{-3}\\text{ mol/L}$) a $25\\text{ }^\\circ\\text{C}$. Dado: $\\log(5{,}0) = 0{,}70$.

**Passo 1: Ionização completa do ácido forte:**
O $\text{HCl}$ é um ácido forte ($\alpha \\approx 100\\%$). Logo, a ionização em água gera estequiometricamente:
$$\\text{HCl}_{(aq)} \\to \\text{H}^+_{(aq)} + \\text{Cl}^-_{(aq)}$$
$$[\\text{H}^+] = [\\text{HCl}]_{inicial} = 5{,}0 \\times 10^{-3}\\text{ mol/L}$$

**Passo 2: Cálculo do pH:**
$$pH = -\\log[\\text{H}^+] = -\\log(5{,}0 \\times 10^{-3}) = -(\\log 5{,}0 + \\log 10^{-3}) = -(0{,}70 - 3) = 3 - 0{,}70 = 2{,}30$$

**Passo 3: Cálculo do pOH e da concentração $[\\text{OH}^-]$:**
A $25\\text{ }^\\circ\\text{C}$, $pH + pOH = 14{,}00$:
$$pOH = 14{,}00 - 2{,}30 = 11{,}70$$
Para determinar $[\\text{OH}^-]$ via produto iônico $K_w$:
$$[\\text{OH}^-] = \\frac{K_w}{[\\text{H}^+]} = \\frac{1{,}0 \\times 10^{-14}}{5{,}0 \\times 10^{-3}} = 2{,}0 \\times 10^{-12}\\text{ mol/L}$$
Verificação logarítmica: $-\\log(2{,}0 \\times 10^{-12}) = 12 - 0{,}30 = 11{,}70$, confirmando a exatidão.

### Exemplo 2: Determinação de pH em Solução de Base Fraca
Calcular o pH de uma solução aquosa de amônia comercial ($\text{NH}_3$) $0{,}20\\text{ mol/L}$ a $25\\text{ }^\\circ\\text{C}$, sabendo que $K_b = 1{,}8 \\times 10^{-5}$ e $\\log(1{,}9) = 0{,}28$.

**Passo 1: Equilíbrio de ionização básica:**
$$\\text{NH}_{3(aq)} + \\text{H}_2\\text{O}_{(l)} \\rightleftharpoons \\text{NH}^+_{4(aq)} + \\text{OH}^-_{(aq)}$$

Como $K_b$ é diminuto ($10^{-5}$), admitimos $[\\text{OH}^-] = [\\text{NH}_4^+] = x$ e $[\\text{NH}_3]_{eq} \\approx 0{,}20\\text{ mol/L}$:
$$K_b = \\frac{[\\text{NH}^+_4][\\text{OH}^-]}{[\\text{NH}_3]} \\implies 1{,}8 \\times 10^{-5} = \\frac{x^2}{0{,}20}$$
$$x^2 = 1{,}8 \\times 10^{-5} \\times 0{,}20 = 3{,}6 \\times 10^{-6}$$
$$x = [\\text{OH}^-] = \\sqrt{3{,}6 \\times 10^{-6}} = 1{,}90 \\times 10^{-3}\\text{ mol/L}$$

**Passo 2: Cálculo de pOH e pH:**
$$pOH = -\\log[\\text{OH}^-] = -\\log(1{,}90 \\times 10^{-3}) = 3 - \\log(1{,}90) = 3 - 0{,}28 = 2{,}72$$
A $25\\text{ }^\\circ\\text{C}$:
$$pH = 14{,}00 - pOH = 14{,}00 - 2{,}72 = 11{,}28$$
A solução é fortemente alcalina, como esperado para uma base em concentração moderada.

## Erros Comuns

| Concepção Incorreta | Realidade Físico-Química e Justificativa Teórica |
| :--- | :--- |
| Supor que toda solução de pH igual a 7,00 seja neutra independentemente da temperatura. | O valor $pH = 7{,}00$ só corresponde à neutralidade a $25\\text{ }^\\circ\\text{C}$, temperatura na qual $K_w = 10^{-14}$. A neutralidade independe de números fixos: uma solução é neutra quando $[\\text{H}^+] = [\\text{OH}^-]$. A $100\\text{ }^\\circ\\text{C}$, a água pura é neutra com $pH \\approx 6{,}14$. |
| Acreditar que diluições extremas de ácidos fortes possam resultar em soluções de pH básico ($pH > 7$). | Ao calcular o pH de uma solução de $\text{HCl}$ $10^{-8}\\text{ mol/L}$, não se pode fazer $-\\log(10^{-8}) = 8$. A autoionização da água ($10^{-7}\\text{ mol/L}$) não pode ser ignorada: $[\\text{H}^+]_{total} = [\\text{H}^+]_{ácido} + [\\text{H}^+]_{água} \\approx 1{,}05 \\times 10^{-7}\\text{ mol/L}$, resultando em $pH \\approx 6{,}98$, jamais básico. |
| Considerar que a escala de pH só admite valores restritos entre 0 e 14. | A escala de 0 a 14 é meramente uma conveniência prática para soluções aquosas diluídas comuns. Soluções altamente concentradas de ácidos ou bases fortes exibem perfeitamente valores negativos de pH ou valores superiores a 14. |
| Achar que o ponto de viragem de um indicador visual ocorre sempre na neutralidade absoluta ($pH = 7{,}00$). | Cada indicador visual possui seu próprio valor de $pK_{In}$, mudando de coloração na sua faixa específica de viragem ($\Delta pH = pK_{In} \\pm 1$). A fenolftaleína, por exemplo, muda de cor na faixa de pH entre 8,2 e 10,0. |
| Esquecer que a escala de pH é logarítmica ao analisar variações numéricas. | Uma variação de uma única unidade de pH (por exemplo, de pH 6 para pH 5) não representa um aumento linear, mas sim uma multiplicação de dez vezes ($10^1 = 10\\times$) na concentração de íons $\\text{H}^+$. Uma queda de duas unidades representa acidez cem vezes maior ($10^2 = 100\\times$). |

## Conexões Interdisciplinares

### 1. Bioquímica Médica: O Controle do pH Plasmático Humano
No organismo humano, o sangue arterial normal é mantido estritamente em uma faixa estreita de pH entre $7{,}35$ e $7{,}45$. Pequenas variações fora desse limiar causam transtornos fisiológicos graves: se o pH sanguíneo cai abaixo de $7{,}35$, instala-se um quadro de **acidose metabólica ou respiratória**; se o pH ultrapassa $7{,}45$, tem-se **alcalose**. Valores de pH inferiores a $6{,}8$ ou superiores a $7{,}8$ resultam em desnaturação irreversível de proteínas plasmáticas e enzimas metabólicas essenciais, colapso do sistema nervoso central e morte celular. A manutenção rigorosa dessa concentração hidrogeniônica é garantida em tempo real pela ação combinada do sistema tampão bicarbonato/ácido carbônico acoplado à regulação respiratória pulmonar da expiração de $\text{CO}_2$ e à excreção renal seletiva de íons $\text{H}^+$ e $\text{HCO}_3^-$.

### 2. Piscicultura e Tratamento de Efluentes: Toxicidade da Amônia
Em sistemas de aquicultura e fazendas de piscicultura intensiva, o monitoramento do pH da água dos tanques é crítico para a sobrevivência dos peixes devido ao equilíbrio da amônia:
$$\\text{NH}^+_{4(aq)}\\text{ [íon amônio]} + \\text{H}_2\\text{O}_{(l)} \\rightleftharpoons \\text{NH}_{3(aq)}\\text{ [amônia livre]} + \\text{H}_3\\text{O}^+_{(aq)}$$

O íon amônio ($\text{NH}_4^+$) é praticamente atóxico para os tecidos branquiais dos peixes. Contudo, a amônia livre gasosa não ionizada ($\text{NH}_3$) atravessa livremente as membranas branquiais e é altamente neurotóxica. Se o pH da água sobe acima de 8,5 (alcalinização comum decorrente da fotossíntese excessiva de algas ao meio-dia), o equilíbrio é fortemente deslocado para a direita, convertendo o inofensivo $\text{NH}_4^+$ na letal molécula neutra de $\text{NH}_3$, causando mortalidade súbita em massa nos viveiros.

### 3. Ciência dos Alimentos: Acidez e Conservação Microbiológica
Na tecnologia de alimentos e conservas industriais, o pH de $4{,}5$ atua como o "divisor microbiológico crítico mundial". A bactéria anaeróbia formadora de esporos *Clostridium botulinum*, produtora da toxina botulínica (uma das neurotoxinas mais potentes conhecidas pela ciência), é incapaz de germinar, proliferar e sintetizar sua toxina em meios cujo pH seja estritamente inferior a 4,5. Por esse motivo, produtos alimentícios com pH naturalmente inferior a 4,5 (como molhos de tomate, polpas de frutas cítricas e vinagres) requerem pasteurização simples, enquanto alimentos com pH superior a 4,5 (conservas de palmito, milho, ervilha e carnes) exigem autoclavação térmica sob alta pressão e temperaturas de $121\\text{ }^\\circ\\text{C}$ para garantir esterilização biológica comercial.

## Resumo para Revisão

- **Autoionização da Água:** Equilíbrio químico endotérmico: $\\text{H}_2\\text{O} + \\text{H}_2\\text{O} \\rightleftharpoons \\text{H}_3\\text{O}^+ + \\text{OH}^-$.
- **Produto Iônico ($K_w$):** $K_w = [\\text{H}^+][\\text{OH}^-] = 1{,}0 \\times 10^{-14}$ a $25\\text{ }^\\circ\\text{C}$. Seu valor numérico aumenta com a elevação da temperatura.
- **Conceito Real de Neutralidade:** Meio neutro é aquele em que $[\\text{H}^+] = [\\text{OH}^-]$. Apenas a $25\\text{ }^\\circ\\text{C}$ o pH neutro é numericamente igual a 7,00.
- **Definição de pH e pOH:**
  - $pH = -\\log[\\text{H}^+]$ e $[\\text{H}^+] = 10^{-pH}$.
  - $pOH = -\\log[\\text{OH}^-]$ e $[\\text{OH}^-] = 10^{-pOH}$.
  - $pH + pOH = pK_w = 14{,}00$ (a $25\\text{ }^\\circ\\text{C}$).
- **Escala de pH a $25\\text{ }^\\circ\\text{C}$:**
  - Ácido: $pH < 7{,}00$ ($[\\text{H}^+] > 10^{-7}\\text{ mol/L}$).
  - Neutro: $pH = 7{,}00$ ($[\\text{H}^+] = 10^{-7}\\text{ mol/L}$).
  - Básico: $pH > 7{,}00$ ($[\\text{H}^+] < 10^{-7}\\text{ mol/L}$).
- **Natureza Logarítmica:** A alteração de 1 unidade de pH equivale a uma variação de 10 vezes na concentração molar de $[\\text{H}^+]$.
- **Indicadores Ácido-Base:** Ácidos ou bases fracas que mudam de cor em um intervalo definido de viragem ($\Delta pH = pK_{In} \\pm 1$). O pHmetro fornece medidas analíticas de alta exatidão via eletrodos potenciométricos de vidro.

## Referências

- ATKINS, Peter; JONES, Loretta; LAVERMAN, Leroy. **Princípios de Química**: Questionando a vida moderna e o meio ambiente. 7. ed. Porto Alegre: Bookman, 2018.
- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**: Ensino Médio — Área de Ciências da Natureza e suas Tecnologias. Brasília: MEC, 2018.
- BROWN, Theodore L. et al. **Química**: A Ciência Central. 13. ed. São Paulo: Pearson Education do Brasil, 2016.
- CHANG, Raymond; GOLDSBY, Kenneth A. **Química**. 11. ed. Porto Alegre: AMGH, 2013.
- FELTRE, Ricardo. **Química**: Físico-Química. v. 2. 6. ed. São Paulo: Moderna, 2004.
- SKOOG, Douglas A. et al. **Fundamentos de Química Analítica**. 9. ed. São Paulo: Cengage Learning, 2014.

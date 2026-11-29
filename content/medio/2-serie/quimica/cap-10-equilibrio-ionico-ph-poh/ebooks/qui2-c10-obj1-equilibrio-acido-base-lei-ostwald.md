---
série: "2ª Série"
disciplina: "Química"
unidade_temática: "Equilíbrio Iônico da Água, pH e pOH"
objeto_de_conhecimento: "Equilíbrio Iônico Ácido-Base, Constantes Ka e Kb e Lei da Diluição de Ostwald"
habilidades: "EM13CNT101, EM13CNT301, EM13CNT302"
pré-requisitos: "Princípio de Le Chatelier (qui2-c09-obj2-principio-le-chatelier-deslocamento.md)"
nível_dificuldade: "Intermediário"
tempo_estimado_de_leitura: "35 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Equilíbrio Iônico", "Constante de Ionização Ka", "Constante de Basicidade Kb", "Grau de Ionização Alfa", "Lei da Diluição de Ostwald", "Ácidos Polipróticos", "Eletrólitos Fortes e Fracos", "Força Ácido-Base"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); FELTRE, Ricardo. Química: Físico-Química (Volume 2). Moderna, 2004; ATKINS, Peter; JONES, Loretta. Princípios de Química. Bookman, 2018; BROWN, Theodore L. et al. Química: A Ciência Central. Pearson, 2016; SKOOG, Douglas A. et al. Fundamentos de Química Analítica. Cengage, 2014."
---

# Equilíbrio Iônico Ácido-Base, Constantes Ka e Kb e Lei da Diluição de Ostwald

## Conceitos

### 1. Ionização e Dissociação Iônica em Meio Aquoso
O comportamento eletrolítico de substâncias dissolvidas em água divide-se fundamentalmente em duas classes de processos físico-químicos:
1. **Dissociação Iônica:** Ocorre tipicamente em compostos iônicos pré-formados (como o cloreto de sódio, $\text{NaCl}$, ou o hidróxido de sódio, $\text{NaOH}$). Ao interagirem com as moléculas polares de água, o retículo cristalino é desfeito pelas forças de atração íon-dipolo, liberando íons que já existiam previamente na rede cristalina:
   $$\\text{NaOH}_{(s)} \\xrightarrow{\\text{H}_2\\text{O}} \\text{Na}^+_{(aq)} + \\text{OH}^-_{(aq)}$$
2. **Ionização:** Ocorre em compostos moleculares predominantemente covalentes (como o cloreto de hidrogênio, $\text{HCl}$, ou o ácido acético, $\text{CH}_3\\text{COOH}$). A reação de solvatação com as moléculas de água polariza e rompe heteroliticamente ligações covalentes polares, gerando íons que inexistiam na molécula original isolada:
   $$\\text{CH}_3\\text{COOH}_{(l)} + \\text{H}_2\\text{O}_{(l)} \\rightleftharpoons \\text{CH}_3\\text{COO}^-_{(aq)} + \\text{H}_3\\text{O}^+_{(aq)}$$

Quando o eletrólito sofre ionização ou dissociação em extensão praticamente quantitativa ($\approx 100\\%$), temos um **eletrólito forte** (como $\text{HCl}$, $\text{HNO}_3$, $\text{H}_2\text{SO}_4$, $\text{NaOH}$, $\text{KOH}$). O processo é tratado como uma transformação irreversível. Contudo, quando a quebra ou separação ocorre apenas em uma fração diminuta das moléculas em solução, temos um **eletrólito fraco**. Estabelece-se, então, um **equilíbrio iônico homogêneo**, governado estritamente pelas leis da termodinâmica do equilíbrio químico.

### 2. O Grau de Ionização ($\alpha$) e Força Eletrolítica
O grau de ionização ou dissociação, simbolizado pela letra grega $\\alpha$, é o parâmetro adimensional que quantifica a fração de moléculas do soluto que efetivamente geraram íons na solução:
$$\\alpha = \\frac{\\text{número de mols ou moléculas ionizadas (ou dissociadas)}}{\\text{número total de mols ou moléculas inicialmente dissolvidas}}$$

Multiplicado por 100, obtém-se a porcentagem de ionização ($\\%\\alpha$). A classificação clássica de eletrólitos com base em $\\alpha$ estabelece:
- **Eletrólitos Fortes:** $\\alpha \\ge 50\\%$ (comumente $> 95\\%$ em diluições usuais).
- **Eletrólitos Moderados:** $5\\% \\le \\alpha < 50\\%$.
- **Eletrólitos Fracos:** $\\alpha < 5\\%$.

### 3. A Constante de Ionização Ácida ($K_a$) e Básica ($K_b$)
Considere a ionização em solução aquosa diluída de um monoácido fraco genérico $\text{HA}$:
$$\\text{HA}_{(aq)} + \\text{H}_2\\text{O}_{(l)} \\rightleftharpoons \\text{H}_3\\text{O}^+_{(aq)} + \\text{A}^-_{(aq)}$$

Adotando a notação simplificada de Arrhenius/Brønsted-Lowry, onde $\\text{H}_3\\text{O}^+$ é representado por $\\text{H}^+$:
$$\\text{HA}_{(aq)} \\rightleftharpoons \\text{H}^+_{(aq)} + \\text{A}^-_{(aq)}$$

Sendo o solvente água líquida pura em excesso maciço, sua atividade química é unitária e constante, sendo incorporada ao valor da constante de equilíbrio. A expressão analítica da **constante de ionização ácida ($K_a$)** é dada por:
$$K_a = \\frac{[\\text{H}^+] [\\text{A}^-]}{[\\text{HA}]}$$

Analogamente, para uma base fraca molecular ou iônica monobásica $\text{B}$ ou $\text{BOH}$:
$$\\text{B}_{(aq)} + \\text{H}_2\\text{O}_{(l)} \\rightleftharpoons \\text{BH}^+_{(aq)} + \\text{OH}^-_{(aq)}$$
A expressão da **constante de ionização básica ($K_b$)** formula-se como:
$$K_b = \\frac{[\\text{BH}^+] [\\text{OH}^-]}{[\\text{B}]}$$

#### Relação com $pK_a$ e $pK_b$
Devido à grande variação nas ordens de grandeza das constantes de ionização (de $10^{-1}$ até $10^{-14}$ ou menores), adota-se comumente a notação de escala logarítmica negativa proposta por Peter Lauritz Sørensen:
$$pK_a = -\\log_{10}(K_a) \\iff K_a = 10^{-pK_a}$$
$$pK_b = -\\log_{10}(K_b) \\iff K_b = 10^{-pK_b}$$

A interpretação da força relativa indica:
- Quanto **maior o valor de $K_a$** (ou quanto **menor o valor de $pK_a$**), mais ionizado encontra-se o ácido no equilíbrio e, portanto, **mais forte** ele é.
- Quanto **maior o valor de $K_b$** (ou quanto **menor o valor de $pK_b$**), mais deslocada para os produtos está a hidratação da base e, portanto, **mais forte** é a espécie básica.

Para qualquer par ácido-base conjugado segundo a teoria protônica de Brønsted-Lowry em meio aquoso, o produto das constantes de ionização é rigorosamente igual ao produto iônico da água ($K_w$):
$$K_a \\times K_b = K_w = 10^{-14} \\quad (\\text{a } 25\\text{ }^\\circ\\text{C})$$
$$pK_a + pK_b = pK_w = 14{,}00 \\quad (\\text{a } 25\\text{ }^\\circ\\text{C})$$
Disso decorre a máxima termodinâmica: *quanto mais forte for um ácido, mais fraca será a sua base conjugada correspondente*, e vice-versa.

### 4. A Lei da Diluição de Wilhelm Ostwald
O químico germano-báltico Wilhelm Ostwald correlacionou matematicamente o grau de ionização ($\alpha$), a concentração molar analítica inicial do eletrólito ($M$ ou $c$) e a constante de ionização ($K_a$).

Considere uma solução de ácido fraco monocarboxílico $\text{HA}$ com concentração analítica inicial igual a $M\\text{ mol/L}$ e grau de ionização $\alpha$:
1. Quantidade inicial: $[\\text{HA}]_{inicial} = M$, $[\\text{H}^+]_{inicial} = 0$, $[\\text{A}^-]_{inicial} = 0$.
2. Quantidade que ioniza: $M \\times \\alpha$.
3. Quantidade formada de íons: $[\\text{H}^+] = M \\alpha$, $[\\text{A}^-] = M \\alpha$.
4. Quantidade de ácido intacto no equilíbrio: $[\\text{HA}]_{eq} = M - M \\alpha = M(1 - \\alpha)$.

Substituindo essas concentrações na definição analítica de $K_a$:
$$K_a = \\frac{(M \\alpha) (M \\alpha)}{M (1 - \\alpha)} = \\frac{M^2 \\alpha^2}{M (1 - \\alpha)} = \\frac{M \\alpha^2}{1 - \\alpha}$$

Essa é a formulação formal e exata da **Lei da Diluição de Ostwald**:
$$K_a = \\frac{M \\alpha^2}{1 - \\alpha}$$

#### Aproximação para Eletrólitos Fracos
Para eletrólitos fracos usuais, onde o grau de ionização é diminuto ($\alpha \\le 0{,}05$ ou $5\\%$), a fração residual não ionizada é praticamente igual a 1 ($1 - \\alpha \\approx 1$). Sob essa premissa perfeitamente respaldada experimentalmente, a expressão simplifica-se para:
$$K_a \\approx M \\alpha^2 \\implies \\alpha \\approx \\sqrt{\\frac{K_a}{M}}$$

E a concentração de íons hidrogênio em equilíbrio é calculada por:
$$[\\text{H}^+] = M \\alpha = M \\sqrt{\\frac{K_a}{M}} = \\sqrt{K_a \\times M}$$

**Conclusão Física da Lei de Ostwald:**
Como a constante $K_a$ é termodinamicamente invariável a uma dada temperatura, caso a concentração molar inicial $M$ do eletrólito seja reduzida (ou seja, à medida que a solução é progressivamente diluída adicionando-se mais solvente):
$$\\alpha \\propto \\frac{1}{\\sqrt{M}}$$
O grau de ionização $\\alpha$ **aumenta**. No limite assintótico da diluição infinita ($M \\to 0$), qualquer eletrólito fraco tende a um grau de ionização de $100\\%$ ($\alpha \\to 1$). Isso ocorre porque a diluição afasta espacialmente os íons hidratados, tornando a probabilidade estatística de colisão efetiva e recombinação inversa infinitesimal frente à solvatação.

### 5. Ácidos Polipróticos e Ionizações Sucessivas
Ácidos que dispõem de dois ou mais hidrogênios ionizáveis em sua estrutura molecular (tais como o ácido sulfúrico $\text{H}_2\text{SO}_4$, o ácido carbônico $\text{H}_2\text{CO}_3$ e o ácido fosfórico $\text{H}_3\text{PO}_4$) não liberam seus prótons simultaneamente em uma única etapa, mas sim através de etapas sucessivas de ionização, cada qual caracterizada por sua respectiva constante termodinâmica:

Para o ácido fosfórico ($\text{H}_3\text{PO}_4$):
1. **Primeira ionização:**
   $$\\text{H}_3\\text{PO}_{4(aq)} \\rightleftharpoons \\text{H}^+_{(aq)} + \\text{H}_2\\text{PO}^-_{4(aq)} \\quad (K_{a1} = 7{,}5 \\times 10^{-3})$$
2. **Segunda ionização:**
   $$\\text{H}_2\\text{PO}^-_{4(aq)} \\rightleftharpoons \\text{H}^+_{(aq)} + \\text{HPO}^{2-}_{4(aq)} \\quad (K_{a2} = 6{,}2 \\times 10^{-8})$$
3. **Terceira ionização:**
   $$\\text{HPO}^{2-}_{4(aq)} \\rightleftharpoons \\text{H}^+_{(aq)} + \\text{PO}^{3-}_{4(aq)} \\quad (K_{a3} = 4{,}8 \\times 10^{-13})$$

Constata-se invariavelmente a relação de hierarquia:
$$K_{a1} \\gg K_{a2} \\gg K_{a3}$$

A explicação microscópica reside na eletrostática fundamental de Coulomb:
- O primeiro próton ($\text{H}^+$) é removido de uma molécula globalmente neutra ($\text{H}_3\text{PO}_4$).
- O segundo próton deve ser extraído de uma espécie química que já possui carga elétrica líquida negativa ($\text{H}_2\text{PO}_4^-$), enfrentando intensa atração atrativa íon-próton que desfavorece o rompimento da ligação.
- O terceiro próton precisa ser arrancado de um ânion bivalente altamente carregado ($\text{HPO}_4^{2-}$), exigindo uma barreira de energia potencial eletrostática monumental.
Em decorrência dessa disparidade de ordens de grandeza ($K_{a1} \\approx 10^5 \\times K_{a2}$), a concentração de íons $\\text{H}^+$ livres em solução e o pH de uma solução aquosa de ácido poliprótico são determinados em quase $99{,}9\\%$ exclusivamente pela primeira etapa de ionização.

## Exemplos (Na Prática)

### Exemplo 1: Aplicação da Lei de Ostwald ao Ácido Acético
O vinagre comercial consiste essencialmente em uma solução aquosa de ácido acético ($\text{CH}_3\text{COOH}$, massa molar $\approx 60\\text{ g/mol}$) cuja concentração é de aproximadamente $0{,}10\\text{ mol/L}$. A constante de ionização ácida a $25\\text{ }^\\circ\\text{C}$ é $K_a = 1{,}8 \\times 10^{-5}$.

**Passo 1: Determinar o grau de ionização ($\alpha$):**
Como o ácido é sabidamente fraco, aplicamos a aproximação da Lei de Ostwald:
$$\\alpha \\approx \\sqrt{\\frac{K_a}{M}} = \\sqrt{\\frac{1{,}8 \\times 10^{-5}}{0{,}10}} = \\sqrt{1{,}8 \\times 10^{-4}} = 1{,}34 \\times 10^{-2} = 0{,}0134\\text{ (ou } 1{,}34\\%)$$

Como $\alpha = 1{,}34\\% < 5\\%$, a aproximação $1 - \\alpha \\approx 1$ é plenamente válida e justificada com rigor físico.

**Passo 2: Calcular a concentração de íons hidrogênio e o pH:**
$$[\\text{H}^+] = M \\alpha = 0{,}10 \\times 0{,}0134 = 1{,}34 \\times 10^{-3}\\text{ mol/L}$$
$$pH = -\\log[\\text{H}^+] = -\\log(1{,}34 \\times 10^{-3}) = 3 - \\log(1{,}34) \\approx 3 - 0{,}13 = 2{,}87$$

**Passo 3: Efeito de uma diluição decimal decuplicada:**
Se diluirmos essa mesma solução adicionando água destilada até que a nova concentração molar seja $M' = 0{,}0010\\text{ mol/L}$ ($10^{-3}\\text{ mol/L}$):
$$\\alpha' = \\sqrt{\\frac{1{,}8 \\times 10^{-5}}{10^{-3}}} = \\sqrt{1{,}8 \\times 10^{-2}} \\approx 0{,}134\\text{ (ou } 13{,}4\\%)$$
Nota-se com extrema clareza a validação do teorema de Ostwald: ao diluir a solução em cem vezes, o grau de ionização saltou de $1{,}34\\%$ para $13{,}4\\%$.

### Exemplo 2: Concentração de Espécies em Ácido Diprótico (Ácido Carbônico)
O ácido carbônico ($\text{H}_2\text{CO}_3$) em água exibe as seguintes constantes a $25\\text{ }^\\circ\\text{C}$:
- $K_{a1} = 4{,}3 \\times 10^{-7}$
- $K_{a2} = 5{,}6 \\times 10^{-11}$

Para uma água mineral gaseificada saturada com $[\\text{H}_2\\text{CO}_3] = 0{,}040\\text{ mol/L}$:
1. Pela primeira ionização:
   $$[\\text{H}^+] \\approx \\sqrt{K_{a1} \\times [\\text{H}_2\\text{CO}_3]} = \\sqrt{4{,}3 \\times 10^{-7} \\times 4{,}0 \\times 10^{-2}} = \\sqrt{1{,}72 \\times 10^{-8}} \\approx 1{,}31 \\times 10^{-4}\\text{ mol/L}$$
   $$[\\text{HCO}^-_3] \\approx [\\text{H}^+] = 1{,}31 \\times 10^{-4}\\text{ mol/L}$$
2. Pela segunda ionização:
   $$K_{a2} = \\frac{[\\text{H}^+][\\text{CO}^{2-}_3]}{[\\text{HCO}^-_3]}$$
   Como a contribuição de $\\text{H}^+$ da segunda ionização é desprezível e $[\\text{H}^+] \\approx [\\text{HCO}^-_3]$, esses dois termos cancelam-se algebricamente na expressão:
   $$[\\text{CO}^{2-}_3] \\approx K_{a2} = 5{,}6 \\times 10^{-11}\\text{ mol/L}$$
Isso demonstra matematicamente que em qualquer solução de ácido diprótico fraco em que a autoionização da água é desprezível, a concentração do ânion bivalente desprotonado é numericamente igual à própria constante $K_{a2}$.

## Erros Comuns

| Concepção Incorreta | Realidade Físico-Química e Justificativa Teórica |
| :--- | :--- |
| Supor que quanto mais concentrada for a solução de um ácido fraco, maior será o seu grau de ionização ($\alpha$). | Ocorre o exato oposto. Pela Lei da Diluição de Ostwald, a diluição (diminuição da concentração molar) favorece e aumenta o grau de ionização ($\alpha \\propto 1/\\sqrt{M}$). |
| Utilizar a aproximação $K_a \\approx M\\alpha^2$ quando o grau de ionização supera $5\\%$ ($\alpha > 0{,}05$). | Quando $\alpha > 0{,}05$, o termo $(1 - \\alpha)$ no denominador não pode ser aproximado por 1 sem introduzir erro substancial. Deve-se resolver a equação de 2º grau completa: $M\\alpha^2 + K_a\\alpha - K_a = 0$. |
| Acreditar que um ácido fraco que possui muitos hidrogênios (ex: $\text{H}_3\text{BO}_3$ ou $\text{H}_3\\text{PO}_4$) seja necessariamente mais forte que um monoácido. | A força ácida depende exclusivamente do valor de $K_a$ (capacidade termodinâmica de liberar o próton), e não da quantidade estequiométrica total de hidrogênios presentes na fórmula molecular. |
| Considerar que todas as etapas de ionização de um ácido poliprótico ocorrem com a mesma intensidade. | As constantes de ionizações sucessivas decrescem vertiginosamente ($K_{a1} \\gg K_{a2} \\gg K_{a3}$) devido à força atrativa eletrostática cumulativa exercida pelo ânion residual sobre o próton restante. |
| Confundir o significado de $K_a$ e $pK_a$. | $pK_a$ é o logaritmo negativo da constante. Portanto, quanto maior for o valor numérico de $pK_a$, menor é a constante $K_a$ e, consequentemente, mais fraco é o ácido. |

## Conexões Interdisciplinares

### 1. Fisiologia e Farmacologia: Absorção de Fármacos pelo Trato Gastrointestinal
A imensa maioria dos medicamentos orais comerciais consiste em ácidos fracos (como o ácido acetilsalicílico, aspirina, $pK_a = 3{,}5$) ou bases fracas (como a morfina e muitos anestésicos locais). De acordo com o princípio farmacológico de Brodie e a Lei de Ostwald:
- As membranas celulares epiteliais do estômago e intestino são compostas por uma bicamada lipídica hidrofóbica, sendo praticamente impermeáveis a espécies iônicas carregadas ($A^-$ ou $BH^+$), mas facilmente permeáveis a moléculas neutras lipofílicas não ionizadas ($HA$ ou $B$).
- No fluido gástrico do estômago, onde o meio é fortemente ácido ($pH \\approx 1{,}5$), a presença massiva de íons $\text{H}^+$ desloca o equilíbrio de ionização do ácido acetilsalicílico para a esquerda:
  $$\\text{AAS-H}_{(aq)} \\rightleftharpoons \\text{AAS}^-_{(aq)} + \\text{H}^+_{(aq)}$$
- Sob $pH = 1{,}5$, mais de $99\\%$ do ácido acetilsalicílico permanece na forma neutra não ionizada ($\text{AAS-H}$), permitindo que ele seja absorvido de forma eficiente diretamente pela mucosa gástrica estomacal. No intestino delgado ($pH \\approx 7{,}0\\text{ a }8{,}0$), o equilíbrio inverte-se completamente, predominando a espécie ionizada.

### 2. Agronomia: Acidez do Solo e Disponibilidade de Nutrientes
A capacidade de troca catiônica (CTC) e o equilíbrio de dissociação dos grupamentos carboxílicos e fenólicos da matéria orgânica humificada do solo regulam a fertilidade agrícola. Em solos muito ácidos (frequentes nos latossolos do cerrado brasileiro), os sítios de troca estão saturados por íons hidrogênio e alumínio trocável ($\text{Al}^{3+}$), deslocando os equilíbrios de dissociação dos fosfatos para espécies protonadas insolúveis com ferro e alumínio, indisponibilizando o fósforo para as raízes das culturas. A calagem (adição controlada de calcário dolomítico $\text{CaCO}_3 / \text{MgCO}_3$) introduz ânions básicos que consomem $\text{H}^+$, elevando o pH e deslocando os equilíbrios ácido-base para as formas iônicas que liberam macro e micronutrientes essenciais à absorção radicular.

### 3. Indústria Alimentícia e Biotecnologia: Produção de Queijos e Iogurtes
No processamento de laticínios, bactérias lácticas (como *Lactobacillus bulgaricus*) fermentam a lactose em ácido lático ($\text{CH}_3\\text{CH(OH)COOH}$, $pK_a = 3{,}86$). À medida que a concentração do ácido lático aumenta no meio aquoso, seu equilíbrio iônico libera continuamente prótons $\text{H}^+$, reduzindo o pH do leite. Quando o pH atinge o ponto isoelétrico da caseína micelar ($pH \\approx 4{,}6$), os grupamentos básicos e ácidos das cadeias peptídicas equilibram rigorosamente suas cargas líquidas para zero. Sem repulsão eletrostática líquida entre as micelas, a caseína precipita espontaneamente, gerando o coágulo característico do iogurte e das massas de queijo.

## Resumo para Revisão

- **Ionização vs. Dissociação:** Dissociação iônica separa íons pré-existentes de redes cristalinas iônicas; ionização rompe ligações covalentes com a água para gerar novos íons livres.
- **Grau de Ionização ($\alpha$):** Razão entre o número de moléculas ionizadas e o número total de moléculas inicialmente adicionadas. Varia de 0 a 1 (ou $0\\%$ a $100\\%$).
- **Constantes $K_a$ e $K_b$:** Constantes de equilíbrio que medem intrinsecamente a força de ácidos e bases. Quanto maior o $K$, mais forte o eletrólito e mais baixo o respectivo $pK$ ($pK = -\\log K$).
- **Par Ácido-Base Conjugado:** $K_a \\times K_b = K_w = 10^{-14}$ a $25\\text{ }^\\circ\\text{C}$. Ácidos fortes originam bases conjugadas de força desprezível.
- **Lei da Diluição de Ostwald:** $K_a = \\frac{M \\alpha^2}{1 - \\alpha}$. Para eletrólitos fracos ($\alpha \\le 0{,}05$), simplifica-se para $K_a \\approx M \\alpha^2 \\iff \\alpha \\approx \\sqrt{K_a / M}$.
- **Efeito da Diluição:** Quanto mais diluída for a solução aquosa de um eletrólito fraco, maior será seu grau de ionização $\alpha$.
- **Ácidos Polipróticos:** Ionizam em etapas sequenciais com constantes decrescentes ($K_{a1} \\gg K_{a2} \\gg K_{a3}$). A acidez global da solução é governada predominantemente pela primeira ionização.

## Referências

- ATKINS, Peter; JONES, Loretta; LAVERMAN, Leroy. **Princípios de Química**: Questionando a vida moderna e o meio ambiente. 7. ed. Porto Alegre: Bookman, 2018.
- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**: Ensino Médio — Área de Ciências da Natureza e suas Tecnologias. Brasília: MEC, 2018.
- BROWN, Theodore L. et al. **Química**: A Ciência Central. 13. ed. São Paulo: Pearson Education do Brasil, 2016.
- CHANG, Raymond; GOLDSBY, Kenneth A. **Química**. 11. ed. Porto Alegre: AMGH, 2013.
- FELTRE, Ricardo. **Química**: Físico-Química. v. 2. 6. ed. São Paulo: Moderna, 2004.
- SKOOG, Douglas A. et al. **Fundamentos de Química Analítica**. 9. ed. São Paulo: Cengage Learning, 2014.

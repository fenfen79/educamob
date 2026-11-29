---
série: "2ª Série"
disciplina: "Química"
unidade_temática: "Equilíbrios Heterogêneos e Produto de Solubilidade"
objeto_de_conhecimento: "Solubilidade, Produto de Solubilidade Kps e Relações Estequiométricas"
habilidades: "EM13CNT101, EM13CNT301, EM13CNT302"
pré-requisitos: "Dispersões e Solubilidade (qui2-c01-obj2-solucoes-curvas-solubilidade-gases.md) e Equilíbrio Químico (qui2-c09-obj1-reversibilidade-constantes-kc-kp.md)"
nível_dificuldade: "Avançado"
tempo_estimado_de_leitura: "35 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Produto de Solubilidade Kps", "Solubilidade Molar", "Equilíbrios Heterogêneos", "Eletrólitos Pouco Solúveis", "Solução Saturada com Corpo de Fundo", "Constante de Dissolução", "Estequiometria de Dissociação"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); FELTRE, Ricardo. Química: Físico-Química (Volume 2). Moderna, 2004; ATKINS, Peter; JONES, Loretta. Princípios de Química. Bookman, 2018; BROWN, Theodore L. et al. Química: A Ciência Central. Pearson, 2016; SKOOG, Douglas A. et al. Fundamentos de Química Analítica. Cengage, 2014."
---

# Solubilidade, Produto de Solubilidade Kps e Relações Estequiométricas

## Conceitos

### 1. Equilíbrios Químicos Heterogêneos de Dissolução
Na química de soluções, nenhuma substância iônica é absolutamente ou infinitamente insolúvel. Compostos classificados tradicionalmente pelas regras empíricas como "insolúveis" (como o cloreto de prata, $\text{AgCl}$, ou o sulfato de bário, $\text{BaSO}_4$) possuem, na verdade, uma dissolução em água muito reduzida, mas rigorosamente mensurável. Por essa razão, a literatura físico-química e analítica moderna classifica esses compostos como **eletrólitos pouco solúveis** ou de baixa solubilidade (Atkins; Jones, 2018, p. 520).

Quando adicionamos uma quantidade de sal pouco solúvel que excede seu limite de saturação em água pura a uma temperatura fixa, estabelece-se um **equilíbrio químico dinâmico heterogêneo** entre a fase sólida não dissolvida (precipitado ou corpo de fundo) e os íons hidratados dispersos na fase líquida sobrenadante saturada:
$$\text{AgCl}_{(s)}\text{ [corpo de fundo]} \rightleftharpoons \text{Ag}^+_{(aq)} + \text{Cl}^-_{(aq)}$$

Nessa condição termodinâmica de saturação:
- A velocidade com que íons abandonam o retículo cristalino sólido e passam para a solução hidratada (velocidade de dissolução, $v_d$) iguala-se com precisão à velocidade com que os íons solvatados colidem com a superfície cristalina e recombinam-se na fase sólida (velocidade de precipitação ou cristalização, $v_p$):
$$v_d = v_p$$
- O sólido remanescente é uma substância pura em estado condensado. Conforme os postulados da termodinâmica de equilíbrios heterogêneos da IUPAC, sólidos puros possuem atividade química unitária e invariável ($a_{\text{sólido}} = 1$). Por essa razão estrita, a concentração do sólido não figura na expressão matemática da constante de equilíbrio.

### 2. A Constante do Produto de Solubilidade ($K_{ps}$)
Aplicando a Lei de Ação das Massas ao equilíbrio de dissolução heterogêneo do cloreto de prata:
$$K = \frac{[\text{Ag}^+][\text{Cl}^-]}{[\text{AgCl}_{(s)}]}$$

Incorporando a concentração invariável do sólido à constante de equilíbrio, obtém-se a constante termodinâmica específica denominada **Produto de Solubilidade ($K_{ps}$)**:
$$K_{ps} = [\text{Ag}^+] [\text{Cl}^-]$$

Para o caso geral de um eletrólito iônico pouco solúvel de fórmula estequiométrica genérica $A_x B_y$:
$$A_x B_{y(s)} \rightleftharpoons x\,A^{y+}_{(aq)} + y\,B^{x-}_{(aq)}$$

A expressão analítica universal do Produto de Solubilidade expressa-se como:
$$\mathbf{K_{ps} = [A^{y+}]^x \cdot [B^{x-}]^y}$$

**Propriedades Termodinâmicas do $K_{ps}$:**
1. O $K_{ps}$ é uma constante termodinâmica cujo valor numérico **depende exclusivamente da natureza do soluto, do solvente e da temperatura**.
2. Na imensa maioria dos sais pouco solúveis, a quebra do retículo cristalino é um processo endotérmico ($\Delta H_{diss} > 0$). Consequentemente, o valor numérico de $K_{ps}$ e a solubilidade aumentam com a elevação da temperatura.
3. O $K_{ps}$ só é atingido e válido quando o sistema atinge o estado de saturação em contato com a fase sólida em equilíbrio.

### 3. A Solubilidade Molar ($S$) e sua Relação com o $K_{ps}$
A **solubilidade molar ($S$)** é a quantidade máxima de matéria do soluto (em mols) que se dissolve completamente por unidade de volume de solvente (em litros) até originar uma solução saturada a uma dada temperatura fixa, expressa na unidade $\text{mol/L}$.

A dedução matemática da correlação entre a solubilidade molar ($S$) e o produto de solubilidade ($K_{ps}$) depende rigorosamente dos coeficientes estequiométricos da fórmula molecular do eletrólito:

#### A. Eletrólitos do Tipo 1:1 ($AB$) (ex: $\text{AgCl}$, $\text{BaSO}_4$, $\text{CaCO}_3$)
Equação de dissolução:
$$AB_{(s)} \rightleftharpoons A^+_{(aq)} + B^-_{(aq)}$$
Para cada $S\,\text{mol/L}$ de $AB$ dissolvido:
$$[A^+] = S \quad \text{e} \quad [B^-] = S$$
Substituindo na expressão de $K_{ps}$:
$$K_{ps} = [A^+][B^-] = S \cdot S = S^2$$
$$\mathbf{S = \sqrt{K_{ps}}}$$

#### B. Eletrólitos do Tipo 1:2 ou 2:1 ($AB_2$ ou $A_2B$) (ex: $\text{CaF}_2$, $\text{Ag}_2\text{CrO}_4$, $\text{Mg(OH)}_2$)
Equação de dissolução:
$$AB_{2(s)} \rightleftharpoons A^{2+}_{(aq)} + 2\,B^-_{(aq)}$$
Para cada $S\,\text{mol/L}$ que se dissolve:
$$[A^{2+}] = S \quad \text{e} \quad [B^-] = 2S$$
Substituindo na expressão analítica:
$$K_{ps} = [A^{2+}][B^-]^2 = (S) \cdot (2S)^2 = S \cdot 4S^2 = 4S^3$$
$$\mathbf{S = \sqrt[3]{\frac{K_{ps}}{4}}}$$

#### C. Eletrólitos do Tipo 1:3 ou 3:1 ($AB_3$ ou $A_3B$) (ex: $\text{Fe(OH)}_3$, $\text{Al(OH)}_3$, $\text{Ag}_3\text{PO}_4$)
Equação de dissolução:
$$AB_{3(s)} \rightleftharpoons A^{3+}_{(aq)} + 3\,B^-_{(aq)}$$
Concentrações no equilíbrio:
$$[A^{3+}] = S \quad \text{e} \quad [B^-] = 3S$$
Substituindo no $K_{ps}$:
$$K_{ps} = [A^{3+}][B^-]^3 = (S) \cdot (3S)^3 = S \cdot 27S^3 = 27S^4$$
$$\mathbf{S = \sqrt[4]{\frac{K_{ps}}{27}}}$$

#### D. Eletrólitos do Tipo 2:3 ($A_2B_3$) (ex: $\text{Bi}_2\text{S}_3$, $\text{As}_2\text{S}_3$, $\text{Ca}_3(\text{PO}_4)_2$)
Equação de dissolução:
$$A_2B_{3(s)} \rightleftharpoons 2\,A^{3+}_{(aq)} + 3\,B^{2-}_{(aq)}$$
Concentrações no equilíbrio:
$$[A^{3+}] = 2S \quad \text{e} \quad [B^{2-}] = 3S$$
Substituindo na expressão:
$$K_{ps} = [A^{3+}]^2 [B^{2-}]^3 = (2S)^2 \cdot (3S)^3 = (4S^2) \cdot (27S^3) = 108S^5$$
$$\mathbf{S = \sqrt[5]{\frac{K_{ps}}{108}}}$$

### 4. Comparação Criteriosa de Solubilidade entre Diferentes Sais
Uma armadilha matemática clássica consiste em comparar diretamente os valores numéricos de $K_{ps}$ de compostos distintos para afirmar qual é o mais solúvel:
- **Sais de mesma estequiometria (mesma proporção catiônica/aniônica):** A comparação direta de $K_{ps}$ é plenamente válida. Por exemplo, comparando $\text{AgCl}$ ($K_{ps} = 1{,}8 \times 10^{-10} \implies S \approx 1{,}34 \times 10^{-5}\,\text{mol/L}$) e $\text{AgBr}$ ($K_{ps} = 5{,}0 \times 10^{-13} \implies S \approx 7{,}07 \times 10^{-7}\,\text{mol/L}$), ambos 1:1, aquele que possui o menor $K_{ps}$ ($\text{AgBr}$) é inquestionavelmente o menos solúvel.
- **Sais de estequiometrias diferentes:** **A comparação direta de $K_{ps}$ é estritamente proibida e incorreta!** Deve-se obrigatoriamente calcular o valor da solubilidade molar $S$ de cada composto.
  - Considere o cromato de prata, $\text{Ag}_2\text{CrO}_4$ (tipo 2:1), cujo $K_{ps} = 1{,}1 \times 10^{-12}$.
  - À primeira vista desatenta, $1{,}1 \times 10^{-12} < 1{,}8 \times 10^{-10}$, o que sugeriria que o $\text{Ag}_2\text{CrO}_4$ seria menos solúvel que o $\text{AgCl}$.
  - Calculando a solubilidade real do $\text{Ag}_2\text{CrO}_4$:
  $$S = \sqrt[3]{\frac{1{,}1 \times 10^{-12}}{4}} = \sqrt[3]{2{,}75 \times 10^{-13}} \approx 6{,}5 \times 10^{-5}\,\text{mol/L}$$
  - Como $6{,}5 \times 10^{-5}\,\text{mol/L} > 1{,}34 \times 10^{-5}\,\text{mol/L}$, o cromato de prata é aproximadamente cinco vezes **mais solúvel** que o cloreto de prata, a despeito de seu $K_{ps}$ numérico ser cem vezes menor!

## Exemplos (Na Prática)

### Exemplo 1: Determinação de $K_{ps}$ a partir da Solubilidade Experimental em Massa
A análise química laboratorial revelou que a solubilidade do fluoreto de magnésio ($\text{MgF}_2$, massa molar $\approx 62{,}3\,\text{g/mol}$) em água pura a $25\,^\circ\text{C}$ é de $7{,}48 \times 10^{-3}\,\text{g/L}$. Calcular o produto de solubilidade ($K_{ps}$) do sal nessa temperatura.

**Passo 1: Converter a solubilidade em massa ($g/L$) para solubilidade molar ($S$ em $\text{mol/L}$):**
$$S = \frac{\text{solubilidade em g/L}}{Massa\,Molar} = \frac{7{,}48 \times 10^{-3}\,\text{g/L}}{62{,}3\,\text{g/mol}} \approx 1{,}20 \times 10^{-4}\,\text{mol/L}$$

**Passo 2: Escrever a equação de dissociação e as concentrações iônicas:**
$$\text{MgF}_{2(s)} \rightleftharpoons \text{Mg}^{2+}_{(aq)} + 2\,\text{F}^-_{(aq)}$$
- $[\text{Mg}^{2+}] = S = 1{,}20 \times 10^{-4}\,\text{mol/L}$
- $[\text{F}^-] = 2S = 2 \times (1{,}20 \times 10^{-4}) = 2{,}40 \times 10^{-4}\,\text{mol/L}$

**Passo 3: Calcular o produto de solubilidade ($K_{ps}$):**
$$K_{ps} = [\text{Mg}^{2+}][\text{F}^-]^2 = 4S^3$$
$$K_{ps} = 4 \times (1{,}20 \times 10^{-4})^3 = 4 \times (1{,}728 \times 10^{-12}) \approx 6{,}91 \times 10^{-12}$$

### Exemplo 2: Cálculo da Massa Dissolvida de Sulfato de Bário
O sulfato de bário ($\text{BaSO}_4$, massa molar $\approx 233{,}4\,\text{g/mol}$) é empregado como contraste radiológico oral em exames digestivos. Seu $K_{ps}$ a $25\,^\circ\text{C}$ é $1{,}1 \times 10^{-10}$. Determinar a massa máxima de $\text{BaSO}_4$ dissolvida em $500\,\text{mL}$ de água pura nessa temperatura.

**Passo 1: Calcular a solubilidade molar ($S$):**
Como o $\text{BaSO}_4$ é um sal do tipo 1:1:
$$S = \sqrt{K_{ps}} = \sqrt{1{,}1 \times 10^{-10}} \approx 1{,}05 \times 10^{-5}\,\text{mol/L}$$

**Passo 2: Calcular a quantidade de matéria ($n$) em $500\,\text{mL}$ ($0{,}50\,\text{L}$):**
$$n = S \times V = (1{,}05 \times 10^{-5}\,\text{mol/L}) \times 0{,}50\,\text{L} = 5{,}25 \times 10^{-6}\,\text{mol}$$

**Passo 3: Calcular a massa dissolvida em gramas:**
$$m = n \times MM = (5{,}25 \times 10^{-6}\,\text{mol}) \times 233{,}4\,\text{g/mol} \approx 1{,}23 \times 10^{-3}\,\text{g} = 1{,}23\,\text{mg}$$
Em meio litro de água dissolvem-se apenas $1{,}23$ miligramas de sal, atestando a extrema insolubilidade do composto e a segurança toxicológica do cátion $\text{Ba}^{2+}$.

## Erros Comuns

| Concepção Incorreta | Realidade Físico-Química e Justificativa Teórica |
| :--- | :--- |
| Comparar diretamente os valores de $K_{ps}$ de sais com estequiometrias diferentes para determinar qual é mais solúvel. | É mandatório calcular a solubilidade molar ($S$) de cada composto. Sais com expressões de potências distintas ($S^2$ vs. $4S^3$) não podem ter suas solubilidades comparadas apenas pelo número do $K_{ps}$. |
| Esquecer de elevar a concentração do íon ao expoente estequiométrico após multiplicar por seu coeficiente. | Para um sal $AB_2$, onde $[\text{B}^-] = 2S$, a expressão é $K_{ps} = (S) \cdot (2S)^2 = 4S^3$. Um erro comum é escrever $(S) \cdot (2S) = 2S^2$ ou $(S) \cdot (S)^2 = S^3$. |
| Incluir a concentração da espécie sólida na expressão analítica do $K_{ps}$. | Sólidos puros possuem atividade química constante e unitária ($a = 1$). Por definição de equilíbrio heterogêneo, o sólido não participa da expressão do $K_{ps}$. |
| Confundir solubilidade em massa ($g/L$) com solubilidade molar ($mol/L$). | As expressões de $K_{ps}$ operam exclusivamente com concentrações molares ($\text{mol/L}$). Valores dados em $\text{g/L}$ ou $\text{mg/mL}$ devem ser convertidos dividindo pela massa molar antes do cálculo de $K_{ps}$. |
| Acreditar que a adição de mais sólido no fundo aumente a concentração de íons em uma solução saturada. | A solução saturada já atingiu o equilíbrio dinâmico ($v_d = v_p$). A adição de mais corpo de fundo apenas aumenta a massa de sólido inerte sedimentado, sem alterar as concentrações iônicas na solução. |

## Conexões Interdisciplinares

### 1. Medicina Diagnóstica: O Contraste Radiológico de Sulfato de Bário
O íon bário ($\text{Ba}^{2+}$) livre é extremamente neurotóxico e cardiotóxico em doses milimétricas no organismo humano, bloqueando canais de potássio das membranas musculares. Não obstante, o sulfato de bário ($\text{BaSO}_4$) é ingerido em suspensões de centenas de gramas por pacientes para contrastar o trato digestivo em exames de raio-X. O bário absorve fortemente os feixes de raios-X devido ao seu elevado número atômico ($Z = 56$). A segurança biológica do exame reside integralmente no valor infinitesimal de seu produto de solubilidade ($K_{ps} = 1{,}1 \times 10^{-10}$): a quantidade de íons bário livres absorvidos pela mucosa gastrointestinal é centenas de vezes inferior ao limiar de toxicidade humana. Caso ocorra contaminação com carbonato de bário ($\text{BaCO}_3$), o ácido clorídrico estomacal solubilizaria o sal, provocando envenenamento fatal.

### 2. Odontologia e Saúde Pública: A Fluoretação das Águas e a Fluorapatita
O esmalte dos dentes humanos é constituído predominantemente por hidroxiapatita, de fórmula empírica $\text{Ca}_5(\text{PO}_4)_3\text{OH}$ ($K_{ps} \approx 6{,}8 \times 10^{-37}$). Bactérias da microbiota bucal fermentam carboidratos da dieta liberando ácidos orgânicos ($\text{H}^+$), os quais neutralizam o grupamento hidróxido ($\text{OH}^-$), deslocando o equilíbrio de dissolução heterogêneo para a direita e desmineralizando o esmalte (cárie dentária). A fluoretação das águas de abastecimento público introduz íons fluoreto ($\text{F}^-$) na saliva, promovendo a substituição do grupo $\text{OH}^-$ por $\text{F}^-$, originando a **fluorapatita**, $\text{Ca}_5(\text{PO}_4)_3\text{F}$, cujo produto de solubilidade é substancialmente menor ($K_{ps} \approx 1{,}0 \times 10^{-60}$). O novo retículo cristalino é ordens de grandeza mais resistente ao ataque de ácidos, prevenindo as cáries em toda a população.

### 3. Geologia Marinha: A Profundidade de Compensação dos Carbonatos (CCD)
Nos oceanos globais, sedimentos calcários pelágicos ($\text{CaCO}_3$, sob as formas de calcita e aragonita) recobrem extensas bacias oceânicas. Conforme a profundidade marinha aumenta, a temperatura da água diminui e a pressão hidrostática atinge centenas de atmosferas, elevando a solubilidade do $\text{CO}_2$ gasoso dissolvido. Essa combinação acidifica a água do mar profunda e altera o $K_{ps}$ aparente do calcário. Em profundidades superiores a aproximadamente $4.500\,\text{metros}$, atinge-se a **Profundidade de Compensação dos Carbonatos (CCD)**: a taxa de dissolução do $\text{CaCO}_3$ excede a taxa de deposição biogênica de conchas superficiais, tornando o fundo abissal completamente desprovido de sedimentos calcários, onde predominam exclusivamente argilas vermelhas e nódulos polimetálicos.

## Resumo para Revisão

- **Equilíbrio Heterogêneo de Dissolução:** Equilíbrio dinâmico entre o sólido não dissolvido e os íons hidratados em solução saturada: $\text{corpo de fundo} \rightleftharpoons \text{íons livres}$.
- **Produto de Solubilidade ($K_{ps}$):** Constante de equilíbrio que expressa o produto das concentrações molares dos íons no equilíbrio de saturação, elevadas a seus coeficientes estequiométricos. O sólido puro não entra na expressão.
- **Relações Matemáticas entre $K_{ps}$ e Solubilidade Molar ($S$):**
  - Tipo $AB$ (1:1): $K_{ps} = S^2 \iff S = \sqrt{K_{ps}}$.
  - Tipo $AB_2$ ou $A_2B$ (1:2): $K_{ps} = 4S^3 \iff S = \sqrt[3]{K_{ps} / 4}$.
  - Tipo $AB_3$ ou $A_3B$ (1:3): $K_{ps} = 27S^4 \iff S = \sqrt[4]{K_{ps} / 27}$.
  - Tipo $A_2B_3$ (2:3): $K_{ps} = 108S^5 \iff S = \sqrt[5]{K_{ps} / 108}$.
- **Comparação de Solubilidades:** Sais de mesma estequiometria podem ter suas solubilidades comparadas diretamente por $K_{ps}$. Para sais de estequiometrias diferentes, é mandatório calcular os valores de $S$ antes de concluir.
- **Dependência Térmica:** Na maioria dos sais, o processo de dissolução é endotérmico; logo, o aquecimento aumenta o valor de $K_{ps}$ e a solubilidade $S$.

## Referências

- ATKINS, Peter; JONES, Loretta; LAVERMAN, Leroy. **Princípios de Química**: Questionando a vida moderna e o meio ambiente. 7. ed. Porto Alegre: Bookman, 2018.
- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**: Ensino Médio — Área de Ciências da Natureza e suas Tecnologias. Brasília: MEC, 2018.
- BROWN, Theodore L. et al. **Química**: A Ciência Central. 13. ed. São Paulo: Pearson Education do Brasil, 2016.
- CHANG, Raymond; GOLDSBY, Kenneth A. **Química**. 11. ed. Porto Alegre: AMGH, 2013.
- FELTRE, Ricardo. **Química**: Físico-Química. v. 2. 6. ed. São Paulo: Moderna, 2004.
- SKOOG, Douglas A. et al. **Fundamentos de Química Analítica**. 9. ed. São Paulo: Cengage Learning, 2014.

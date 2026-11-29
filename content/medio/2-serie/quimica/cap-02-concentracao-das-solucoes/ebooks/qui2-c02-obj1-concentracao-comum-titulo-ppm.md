---
série: "2ª Série"
disciplina: "Química"
unidade_temática: "Soluções e Dispersões"
objeto_de_conhecimento: "Concentração Comum, Densidade, Título e Partes por Milhão (ppm)"
habilidades: "EM13CNT101, EM13CNT104, EM13CNT302"
pré-requisitos: "Soluções, Saturação e Curvas de Solubilidade (qui2-c01-obj2-solucoes-curvas-solubilidade-gases.md)"
nível_dificuldade: "Básico"
tempo_estimado_de_leitura: "35 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Concentração Comum", "Densidade de Soluções", "Título em Massa", "Porcentagem em Massa", "Título em Volume", "Grau INPM", "Grau Gay-Lussac", "Partes por Milhão (ppm)", "Partes por Bilhão (ppb)"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); FELTRE, Ricardo. Química: Físico-Química (Volume 2). Moderna, 2004; ATKINS, Peter; JONES, Loretta. Princípios de Química. Bookman, 2018; BROWN, Theodore L. et al. Química: A Ciência Central. Pearson, 2016; RUSSELL, John B. Química Geral. McGraw-Hill, 1994."
---

# Concentração Comum, Densidade, Título e Partes por Milhão (ppm)

## Conceitos

### 1. A Importância Metrológica da Quantificação das Soluções
No estudo qualitativo das soluções, termos como "diluída" ou "concentrada" transmitem apenas noções relativas e imprecisas sobre a abundância de soluto em relação ao solvente. Contudo, na prática profissional do químico, do farmacêutico, do médico e do engenheiro, a quantificação rigorosa é vital: uma variação de poucos miligramas de soluto em um soro fisiológico ou medicamento injetável pode determinar a cura ou o óbito de um paciente (Atkins; Jones, 2018, p. 524).

Para expressar matematicamente as proporções relativas entre os constituintes de uma solução, a físico-química desenvolveu um conjunto padronizado de **Unidades de Concentração**.

#### Convenção Internacional de Índices em Físico-Química:
Nos cálculos analíticos de soluções, adota-se universalmente a seguinte convenção para subíndices:
- **Índice $1$:** Refere-se estritamente ao **SOLUTO** (ex: $m_1$ é a massa do soluto, $n_1$ é a quantidade de matéria do soluto).
- **Índice $2$:** Refere-se estritamente ao **SOLVENTE** (ex: $m_2$ é a massa do solvente, $V_2$ é o volume do solvente).
- **Sem índice:** Refere-se à **SOLUÇÃO TOTAL** resultante da mistura (ex: $m = m_1 + m_2$ é a massa total da solução, $V$ é o volume final da solução).

---

### 2. Concentração Comum ($C$)
A **Concentração Comum** (ou simplesmente concentração em massa, simbolizada formalmente por $C$) expressa a razão entre a **massa de soluto ($m_1$)** expressa em gramas e o **volume total da solução ($V$)** expresso em litros (Feltre, 2004, p. 38):

$$\mathbf{C = \frac{m_1}{V}}\quad\left[\text{Unidade SI didática: }\frac{\text{g}}{\text{L}}\text{ ou }\text{g}\cdot\text{L}^{-1}\right]$$

- Dizer que uma solução aquosa de glicose apresenta concentração comum $C = 20\,\text{g/L}$ significa que cada $1\,\text{litro}$ ($1.000\,\text{mL}$) dessa solução contém exatamente $20\,\text{gramas}$ de glicose dissolvida. Se retirarmos uma alíquota de $100\,\text{mL}$ dessa mesma garrafa, a concentração continuará sendo rigorosamente $20\,\text{g/L}$ (pois a concentração é uma propriedade intensiva), contendo $2\,\text{g}$ de soluto.

---

### 3. A Diferença Fundamental entre Concentração Comum ($C$) e Densidade ($d$)
Este é um dos pontos mais críticos e propensos a confusão em toda a físico-química. Embora ambas as grandezas possam ser expressas matematicamente nas mesmas unidades aparentes (como $\text{g/L}$ ou $\text{g/cm}^3$), seus significados físicos são completamente distintos (Brown et al., 2016, p. 538):

$$\mathbf{C = \frac{m_1}{V}}\quad\text{versus}\quad\mathbf{d = \frac{m}{V} = \frac{m_1 + m_2}{V}}$$

| Propriedade | Concentração Comum ($C$) | Densidade da Solução ($d$ ou $\rho$) |
|---|---|---|
| **Definição Física** | Mede a quantidade de **soluto dissolvido por unidade de volume** da solução. | Mede a **massa total da solução inteira por unidade de volume** da solução. |
| **Numerador da Fórmula** | Apenas a massa do soluto ($m_1$). | A massa do soluto somada à massa do solvente ($m = m_1 + m_2$). |
| **Unidades Usuais** | Habitualmente expressa em $\text{g/L}$. | Habitualmente expressa em $\text{g/mL}, \text{g/cm}^3\text{ ou }\text{kg/L}$. |
| **Propriedade Caracterizada** | Avalia o teor de substância química dissolvida. | Avalia a compactação de matéria total do fluido (flutuação/densimetria). |

*Exemplo Ilustrativo:* Uma salmoura concentrada pode conter $200\,\text{g}$ de sal dissolvidos em água suficiente para formar $1\,\text{L}$ de solução com massa total de $1.150\,\text{g}$.
- Sua Concentração Comum é: $C = \frac{200\,\text{g}}{1\,\text{L}} = \mathbf{200\,g/L}$.
- Sua Densidade absoluta é: $d = \frac{1.150\,\text{g}}{1.000\,\text{mL}} = \mathbf{1,15\,g/mL} = \mathbf{1.150\,g/L}$.

---

### 4. Título em Massa ($\tau$) e Porcentagem em Massa ($\%\,\text{m/m}$)

#### A) Título em Massa ($\tau$)
O **Título em Massa** ($\tau$, letra grega *tau*) é a fração adimensional que expressa a razão entre a massa do soluto ($m_1$) e a massa total da solução ($m$):
$$\mathbf{\tau = \frac{m_1}{m} = \frac{m_1}{m_1 + m_2}}\quad(0 \le \tau \le 1)$$
Como $m_1$ e $m$ devem estar expressas rigorosamente na **mesma unidade de massa** (ambas em gramas ou ambas em quilogramas), as unidades cancelam-se, tornando o título um **número puro adimensional**.

#### B) Porcentagem em Massa ($\%\,\text{m/m}$ ou $P\%$)
É o Título em massa multiplicado por $100\%$:
$$\mathbf{\%_{\text{m/m}} = \tau \times 100\% = \frac{m_1}{m} \times 100\%}$$
Expressa a quantidade em gramas de soluto presente em exatamente **$100\,\text{gramas}$ de solução**.
- *Exemplo do Soro Fisiológico:* O soro fisiológico é uma solução aquosa a $0,9\%\,\text{m/m}$ de $\text{NaCl}$. Isso significa que em cada $100\,\text{g}$ de soro, temos $0,9\,\text{g}$ de sal puro e $99,1\,\text{g}$ de água destilada. Seu título é $\tau = 0,009$.

---

### 5. Título em Volume e Graus Alcoólicos (INPM vs Gay-Lussac)
Em misturas homogêneas de dois líquidos (como soluções hidroalcoólicas de água e etanol), a concentração é frequentemente expressa em base volumétrica:
- **Título em Volume ($\tau_V$) e Porcentagem em Volume ($\%\,\text{V/V}$):**
  $$\mathbf{\%_{\text{V/V}} = \frac{V_1}{V} \times 100\%}$$
- **Grau Gay-Lussac ($^\circ\text{GL}$):** Expressa a porcentagem em **volume** de álcool puro presente em $100\,\text{volumes}$ da solução a $20\,^\circ\text{C}$. Um vinho de $12^\circ\text{GL}$ contém $12\,\text{mL}$ de etanol em cada $100\,\text{mL}$ de vinho.
- **Grau INPM ($^\circ\text{INPM}$):** Padronizado pelo Instituto Nacional de Metrologia, Qualidade e Tecnologia (Inmetro), expressa a porcentagem em **massa** ($\%\,\text{m/m}$) de etanol puro na mistura.
  - *Diferença Crítica:* Como o etanol possui densidade ($d \approx 0,789\,\text{g/mL}$) substancialmente menor que a da água ($d = 1,00\,\text{g/mL}$), o valor em $^\circ\text{GL}$ é sempre numericamente superior ao valor em $^\circ\text{INPM}$.
  - O álcool antisséptico hospitalar consagrado é o **$70^\circ\text{INPM}$** (que equivale a cerca de $77^\circ\text{GL}$), concentração ideal na qual a água retarda a evaporação do álcool e permite que ele desnature a membrana fosfolipídica e as proteínas de vírus e bactérias.

---

### 6. Concentrações em Traços: Partes por Milhão (ppm) e Partes por Bilhão (ppb)
Na análise toxicológica, monitoramento de poluentes atmosféricos e controle de pureza de insumos eletrônicos, as concentrações de contaminantes são tão infinitesimais que expressá-las em $\text{g/L}$ ou porcentagem exigiria o uso constante de números decimais impraticáveis (como $0,000015\%$). 

Para contornar esse obstáculo, utilizam-se escalas fracionárias expandidas:

#### A) Partes por Milhão ($\text{ppm}$)
Expressa o número de partes de soluto presentes em **$1.000.000$ ($10^6$) partes de solução**:
$$\mathbf{1\,\text{ppm} = \frac{1\,\text{parte de soluto}}{10^6\,\text{partes de solu\c{c}\tilde{a}o}}}$$
- Em soluções aquosas muito diluídas, onde a densidade da solução é praticamente igual à da água pura ($d \approx 1,0\,\text{g/mL} = 1.000\,\text{g/L} = 10^6\,\text{mg/L}$):
  $$\mathbf{1\,\text{ppm} \iff 1\,\text{mg de soluto por litro de solu\c{c}\tilde{a}o}\quad\left(1\,\frac{\text{mg}}{\text{L}}\right) \iff 1\,\frac{\text{g}}{10^6\,\text{g}} \iff 1\,\frac{\text{mg}}{\text{kg}}}$$
- *Exemplo:* A legislação da ANVISA estabelece que o teor de chumbo ($\text{Pb}^{2+}$) na água potável encanada não pode ultrapassar $0,01\,\text{ppm}$ ($0,01\,\text{mg/L}$ ou $10\,\mu\text{g/L}$).

#### B) Partes por Bilhão ($\text{ppb}$)
Expressa o número de partes de soluto presentes em **$1.000.000.000$ ($10^9$) partes de solução**:
$$\mathbf{1\,\text{ppb} = \frac{1\,\text{parte de soluto}}{10^9\,\text{partes de solu\c{c}\tilde{a}o}} \iff 1\,\frac{\mu\text{g}}{\text{L}}\quad(\text{em solu\c{c}\~ao aquosa dilu\'ida})}$$

---

## Exemplos (Na Prática)

### Exemplo 1: Cálculo Completo de Concentração Comum, Título e Densidade
Um operador de laboratório dissolveu exatamente $40,0\,\text{g}$ de hidróxido de sódio puro ($\text{NaOH}$) em $160,0\,\text{g}$ de água destilada, obtendo uma solução homogênea cujo volume final aferido em balão volumétrico calibrado foi de $180,0\,\text{mL}$.
Determine:
a) A massa total da solução obtida.
b) O título em massa ($\tau$) e a porcentagem em massa ($\%\,\text{m/m}$) da soda cáustica.
c) A densidade absoluta ($d$) da solução em $\text{g/mL}$.
d) A concentração comum ($C$) da solução em $\text{g/L}$.

**Resolução Passo a Passo:**

**Parte a) Massa total da solução ($m$):**
Pela conservação das massas:
$$m = m_1 + m_2 = 40,0\,\text{g de NaOH} + 160,0\,\text{g de H}_2\text{O} = \mathbf{200,0\,g de solução}$$

**Parte b) Título ($\tau$) e Porcentagem em massa ($\%\,\text{m/m}$):**
$$\tau = \frac{m_1}{m} = \frac{40,0\,\text{g}}{200,0\,\text{g}} = \mathbf{0,20}$$
$$\%_{\text{m/m}} = \tau \times 100\% = 0,20 \times 100\% = \mathbf{20,0\%\,m/m}$$

**Parte c) Densidade absoluta ($d$):**
A densidade relaciona a **massa total da solução** com o **volume total**:
$$d = \frac{m}{V} = \frac{200,0\,\text{g}}{180,0\,\text{mL}} \approx \mathbf{1,111\,g/mL}$$

**Parte d) Concentração Comum ($C$):**
Primeiro, converte-se o volume para litros:
$$V = 180,0\,\text{mL} = 0,180\,\text{L}$$
Aplica-se a fórmula de $C$ utilizando **apenas a massa do soluto ($m_1$)**:
$$C = \frac{m_1}{V} = \frac{40,0\,\text{g}}{0,180\,\text{L}} \approx \mathbf{222,2\,g/L}$$
- **Comparação Crítica:** Observe a disparidade profunda entre os valores: a densidade da solução é de $1.111\,\text{g/L}$ (massa total/volume), enquanto a concentração comum é de apenas $222,2\,\text{g/L}$ (massa de soluto/volume).

---

### Exemplo 2: Monitoramento Ambiental e Cálculo de Partes por Milhão (ppm)
Em uma vistoria ambiental em uma lagoa próxima a um polo siderúrgico, os técnicos coletaram uma amostra de $500\,\text{mL}$ de água. A análise analítica por espectrofotometria de absorção atômica detectou a presença de $1,5\,\text{mg}$ de íons cádmio ($\text{Cd}^{2+}$, metal pesado altamente bioacumulativo e carcinogênico).
Sabendo que a densidade da água da lagoa é de $1,0\,\text{g/mL}$, determine a concentração de cádmio em partes por milhão ($\text{ppm}$) e verifique se a água atende ao padrão do Conselho Nacional do Meio Ambiente (CONAMA), cujo limite máximo permissível para corpos de água de Classe 2 é de $0,001\,\text{ppm}$ ($0,001\,\text{mg/L}$).

**Resolução Passo a Passo:**
1. **Determinação da massa total da amostra:**
   Como $d = 1,0\,\text{g/mL}$, a massa de $500\,\text{mL}$ de água é de:
   $$m = 500\,\text{mL} \times 1,0\,\text{g/mL} = 500\,\text{g} = 500.000\,\text{mg} = 0,5\,\text{kg}$$
2. **Cálculo da concentração em $\text{ppm}$ ($\text{mg/kg}$ ou $\text{mg/L}$):**
   - Em $500\,\text{mL}$ ($0,5\,\text{L}$), temos $1,5\,\text{mg}$ de soluto.
   - Normalizando para $1\,\text{litro}$ ($1.000\,\text{mL} = 10^6\,\text{mg}$ de solução):
     $$\begin{array}{ccc}
     0,5\,\text{L de solução} & \longrightarrow & 1,5\,\text{mg de Cd}^{2+} \\
     1,0\,\text{L de solução} & \longrightarrow & x
     \end{array}$$
     $$x = \frac{1,0 \times 1,5}{0,5} = \mathbf{3,0\,mg/L} = \mathbf{3,0\,ppm}$$
3. **Avaliação Regulatória Ambiental:**
   - Limite CONAMA permitido: $0,001\,\text{ppm}$.
   - Valor encontrado na amostra: $3,0\,\text{ppm}$.
   - **Diagnóstico Pericial:** A água da lagoa encontra-se gravemente contaminada, apresentando um teor de cádmio **$3.000\text{ vezes}$ superior** ao teto legal estabelecido, exigindo interdição imediata do manancial e autuação ambiental das indústrias emissoras.

---

## Erros Comuns

| Padrão de Erro | Explicação Conceitual | Raciocínio Corretivo |
|---|---|---|
| Confundir Concentração Comum ($C = m_1 / V$) com Densidade ($d = m / V$). | O estudante coloca a massa total da solução na fórmula de concentração comum. | Lembre-se sempre: $C$ utiliza **apenas a massa do soluto** ($m_1$). Já $d$ utiliza a **massa total da solução** ($m_1 + m_2$). |
| Esquecer de converter o volume de mililitros para litros no cálculo de $C$. | Ao calcular $C$ com $40\,\text{g}$ em $200\,\text{mL}$, o aluno divide $40$ por $200$ e diz que $C = 0,2\,\text{g/L}$. | O volume deve ser obrigatoriamente convertido para litros: $200\,\text{mL} = 0,2\,\text{L} \implies C = 40 / 0,2 = 200\,\text{g/L}$. |
| Somar volumes de soluto e solvente achando que o volume final é aditivo. | O aluno mistura $50\,\text{mL}$ de água com $50\,\text{mL}$ de álcool e assume que o volume final é $100\,\text{mL}$. | Ocorre **contração de volume** por empacotamento intermolecular (formação de ligações de hidrogênio). O volume final real é cerca de $96\,\text{mL}$. A densidade deve ser medida no volume final real. |
| Supor que $1\,\text{ppm}$ é $1\,\text{g}$ por litro. | O estudante erra a potência decimal por um fator de $1.000$. | $1\,\text{ppm}$ em água equivale a **$1\,\text{mg}$ por litro** ($10^{-3}\,\text{g/L}$), pois $1\,\text{litro}$ de água tem $1.000.000\,\text{mg}$. |

---

## Conexões Interdisciplinares

- **Farmacologia e Toxicologia Clínica:** A dosagem de xaropes e medicamentos pediátricos expressa-se em $\text{mg/mL}$ ou $\%$. O cálculo de dose por quilograma de peso corporal ($D = \text{dose} \times m_{\text{paciente}}$) apoia-se diretamente na conversão entre título mássico e concentração de princípio ativo.
- **Engenharia de Alimentos e Fiscalização Agropecuária:** No controle de qualidade de vinhos, cervejas e destilados pelo Ministério da Agricultura e Pecuária (MAPA), o teor alcoólico é fiscalizado por densímetros e refratômetros digitais que correlacionam a densidade da mistura à escala de graus Gay-Lussac e INPM.
- **Geoquímica e Hidrologia:** A salinidade média dos oceanos terrestres é de aproximadamente $35\,\text{g/L}$ (ou $3,5\%\,\text{m/m}$), composta majoritariamente por íons $\text{Na}^+, \text{Cl}^-, \text{SO}_4^{2-}$ e $\text{Mg}^{2+}$. Pequenas variações de salinidade e temperatura ditam as densidades das massas de água que alimentam a circulação termohalina global (as grandes correntes marinhas que regulam o clima do planeta).
- **Tratamento de Água e Fluoretação:** A adição de compostos fluoretados (como o fluossilicato de sódio) nas estações de tratamento de água urbanas é mantida na faixa estrita de $0,7$ a $1,0\,\text{ppm}$ ($\text{mg/L}$), patamar otimizado para conferir resistência biológica ao esmalte dentário contra a cárie sem causar fluorose óssea ou manchas dentárias.

---

## Resumo para Revisão

- **Convenção de Índices:** Índice $1$ = Soluto; Índice $2$ = Solvente; Sem índice = Solução Total ($m = m_1 + m_2$).
- **Concentração Comum ($C$):** Massa de soluto dividida pelo volume total da solução em litros ($C = \frac{m_1}{V}$, em $\text{g/L}$).
- **Densidade ($d$):** Massa total da solução dividida pelo volume total ($d = \frac{m_1 + m_2}{V}$, em $\text{g/mL}$ ou $\text{g/cm}^3$).
- **Título em Massa ($\tau$):** Fração pura $\tau = \frac{m_1}{m}$. Porcentagem em massa: $\%_{\text{m/m}} = \tau \times 100\%$.
- **Álcool $70^\circ\text{INPM}$ vs $77^\circ\text{GL}$:** INPM avalia porcentagem em massa; Gay-Lussac avalia porcentagem em volume.
- **Partes por Milhão ($\text{ppm}$):** $1\,\text{ppm} = \frac{1\,\text{parte}}{10^6\,\text{partes}} \iff 1\,\text{mg/L}$ (em soluções aquosas diluídas).
- Próximo tópico recomendado na sequência curricular: [Molaridade, Fração Molar e Molalidade](qui2-c02-obj2-molaridade-fracao-molar-molalidade.md).

---

## Referências

- ATKINS, Peter; JONES, Loretta. *Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente*. 7. ed. Porto Alegre: Bookman, 2018.
- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*. Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.
- BROWN, Theodore L.; LEMAY, H. Eugene; BURSTEN, Bruce E.; MURPHY, Catherine J.; WOODWARD, Patrick M.; STOLTZFUS, Matthew W. *Química: A Ciência Central*. 13. ed. São Paulo: Pearson Education do Brasil, 2016.
- FELTRE, Ricardo. *Química: Físico-Química (Volume 2)*. 6. ed. São Paulo: Moderna, 2004.
- RUSSELL, John B. *Química Geral (Volume 2)*. 2. ed. São Paulo: Makron Books, 1994.

---
> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`qui2-c02-obj1-concentracao-comum-titulo-ppm-exercicios.md`) utilizando a skill **Exercise Creator**.
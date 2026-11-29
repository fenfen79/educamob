---
série: "1ª Série"
disciplina: "Química"
unidade_temática: "Estudo dos Gases"
objeto_de_conhecimento: "Misturas Gasosas, Densidade e Difusão/Efusão (Lei de Graham)"
habilidades: "EM13CNT101, EM13CNT301"
pré-requisitos: "Leis Volumétricas, Volume Molar e Equação de Clapeyron (qui1-c16-obj2-equacao-clapeyron-volume-molar.md)"
nível_dificuldade: "Avançado"
tempo_estimado_de_leitura: "30 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Misturas Gasosas", "Pressão Parcial", "Lei de Dalton", "Volume Parcial", "Lei de Amagat", "Fração Molar", "Densidade dos Gases", "Difusão e Efusão", "Lei de Graham"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); FELTRE, Ricardo. Química: Química Geral. Moderna, 2004; ATKINS, Peter; JONES, Loretta. Princípios de Química. Bookman, 2018; BROWN, Theodore L. et al. Química: A Ciência Central. Pearson, 2016; RUSSELL, John B. Química Geral. McGraw-Hill, 1994."
---

# Misturas Gasosas, Densidade e Difusão/Efusão (Lei de Graham)

## Conceitos

### 1. Misturas Gasosas sem Reação Química
Na natureza e nas aplicações industriais práticas, os gases raramente ocorrem como espécies puras isoladas. O ar atmosférico que respiramos é o exemplo mais clássico: uma mistura homogênea gasosa contendo cerca de $78\%$ de gás nitrogênio ($\text{N}_2$), $21\%$ de gás oxigênio ($\text{O}_2$), $0,9\%$ de argônio ($\text{Ar}$) e $0,04\%$ de dióxido de carbono ($\text{CO}_2$), além de frações variáveis de vapor d'água (Atkins; Jones, 2018, p. 156).

Quando dois ou mais gases ideais que **não reagem quimicamente entre si** são reunidos em um mesmo recipiente de volume $V$ sob temperatura $T$, as moléculas de cada espécie movem-se de maneira perfeitamente independente, como se as outras espécies simplesmente não estivessem presentes no recipiente (Feltre, 2004, p. 248).

---

### 2. Parâmetros Fundamentais de uma Mistura Gasosa

#### A) Quantidade Total de Matéria ($n_{\text{total}}$) e Fração Molar ($x_i$)
Seja uma mistura gasosa contendo os componentes $A, B, C...$:
- O número total de mols na mistura é a soma direta dos mols individuais:
  $$\mathbf{n_{\text{total}} = n_A + n_B + n_C + \dots = \sum n_i}$$
- A **Fração Molar** ($x_i$) do componente $i$ é a razão adimensional entre o número de mols desse componente específico e o número total de mols da mistura:
  $$\mathbf{x_i = \frac{n_i}{n_{\text{total}}}}$$
  - Propriedade matemática mandatória: a soma de todas as frações molares em uma mistura é invariavelmente igual a $1$:
    $$\sum x_i = x_A + x_B + \dots = \mathbf{1,0}\quad\text{e}\quad \%_{\text{molar}} = x_i \times 100$$

#### B) Pressão Parcial e a Lei de Dalton das Pressões Parciais (1801)
Define-se a **Pressão Parcial** ($P_i$) de um gás em uma mistura como a pressão que esse gás exerceria caso **ocupasse sozinho a totalidade do volume $V$ do recipiente, na mesma temperatura $T$ da mistura**:
$$P_i = \frac{n_i \cdot R \cdot T}{V}$$
O químico inglês John Dalton formulou sua lei clássica:
> *"A pressão total exercida por uma mistura de gases que não reagem quimicamente entre si é igual à soma das pressões parciais de todos os gases componentes da mistura."*

$$\mathbf{P_{\text{total}} = P_A + P_B + P_C + \dots = \sum P_i}$$

Correlacionando a pressão parcial com a fração molar:
$$\frac{P_i}{P_{\text{total}}} = \frac{\frac{n_i R T}{V}}{\frac{n_{\text{total}} R T}{V}} = \frac{n_i}{n_{\text{total}}} = x_i$$
Chega-se à relação operacional direta mais empregada na prática:
$$\mathbf{P_i = x_i \cdot P_{\text{total}}}$$
A pressão parcial de cada gás equivale exatamente à sua fração molar multiplicada pela pressão total da mistura.

#### C) Volume Parcial e a Lei de Amagat dos Volumes Parciais
O físico francês Émile Amagat definiu o **Volume Parcial** ($V_i$) como o volume que determinado gás ocuparia se estivesse **sozinho submetido à pressão total $P_{\text{total}}$ e à mesma temperatura $T$**:
$$\mathbf{V_{\text{total}} = V_A + V_B + \dots = \sum V_i\quad\text{e}\quad V_i = x_i \cdot V_{\text{total}}}$$
Nos gases ideais, a porcentagem em volume ($\%\text{ vol}$) coincide rigorosamente com a porcentagem molar ($\%\text{ mol}$).

#### D) Massa Molar Aparente de uma Mistura Gasosa ($\overline{M}$)
Uma mistura gasosa comporta-se macroscópica e dinamicamente como se fosse um gás único fictício dotado de uma **Massa Molar Média Ponderada** ($\overline{M}$):
$$\mathbf{\overline{M} = (x_A \cdot M_A) + (x_B \cdot M_B) + \dots = \sum (x_i \cdot M_i)}$$
- *Exemplo do Ar Seco Atmosférico:*
  Composto aproximadamente por $80\%$ de $\text{N}_2$ ($M = 28\,\text{g/mol}$) e $20\%$ de $\text{O}_2$ ($M = 32\,\text{g/mol}$) em volume/mols:
  $$\overline{M}_{\text{ar}} = (0,80 \times 28) + (0,20 \times 32) = 22,4 + 6,4 = \mathbf{28,8\,g/mol} \approx \mathbf{28,96\,g/mol}$$
  Qualquer gás com massa molar superior a $29\,\text{g/mol}$ (como $\text{CO}_2, M = 44$) é mais denso que o ar atmosférico e tende a se acumular no fundo de ambientes confinados; qualquer gás com massa molar inferior a $29\,\text{g/mol}$ (como $\text{CH}_4, M = 16$; $\text{He}, M = 4$) é menos denso que o ar e sobe para o teto.

---

### 3. A Densidade dos Gases

#### A) Densidade Absoluta ou Massa Específica ($d$)
A densidade absoluta de uma substância é a razão direta entre sua massa e seu volume ($d = m / V$).
A partir da Equação de Clapeyron:
$$P \cdot V = \frac{m}{M} \cdot R \cdot T \implies \frac{m}{V} = \frac{P \cdot M}{R \cdot T}$$
Chega-se à expressão da **Densidade Absoluta de um Gás Ideal**:
$$\mathbf{d = \frac{P \cdot M}{R \cdot T}}$$
- *Análise das Dependências Físicas:*
  1. A densidade de um gás é diretamente proporcional à sua **pressão ($P$)** e à sua **massa molar ($M$)**.
  2. A densidade é inversamente proporcional à **temperatura absoluta ($T$)**: quanto mais aquecido o gás, mais ele se expande e menor se torna sua densidade (princípio de ascensão dos balões de ar quente).
- *Nas CNPT ($P = 1\,\text{atm}$ e $T = 273\,\text{K}$):*
  Como $1\,\text{mol}$ ocupa $22,4\,\text{L}$, a densidade nas CNPT simplifica-se para:
  $$\mathbf{d_{\text{CNPT}} = \frac{M}{22,4}\quad\left[\frac{g}{L}\right]}$$

#### B) Densidade Relativa ($d_{A/B}$)
A densidade relativa entre dois gases $A$ e $B$ submetidos às mesmíssimas condições de pressão e temperatura é a razão entre suas densidades absolutas:
$$d_{A/B} = \frac{d_A}{d_B} = \frac{\frac{P M_A}{R T}}{\frac{P M_B}{R T}} \implies \mathbf{d_{A/B} = \frac{M_A}{M_B}}$$
A densidade relativa é uma grandeza pura e adimensional que depende exclusivamente da razão direta entre as massas molares dos dois gases.

---

### 4. Difusão e Efusão Gasosa: A Lei de Graham (1829)
Na física molecular dos gases, dois fenômenos de transporte cinético merecem discriminação precisa (Brown et al., 2016, p. 408):
1. **Difusão Gasosa:** É o processo espontâneo pelo qual um gás se espalha e se dispersa através de outro gás ou meio poroso, impulsionado pela agitação térmica molecular ao longo de um gradiente de concentração, até atingir perfeita homogeneidade (ex: o perfume borrifado em um canto do quarto que se espalha por todo o cômodo).
2. **Efusão Gasosa:** É o processo pelo qual um gás sob pressão escapa e vaza do interior de um recipiente para o vácuo ou meio externo através de um **orifício microscópico** com diâmetro menor do que o livre caminho médio molecular (ex: o murchamento gradual de uma bexiga de aniversário de borracha pela saída de gás através dos microporos da parede elástica).

#### A) A Formulação Matemática da Lei de Graham
O químico escocês Thomas Graham determinou empiricamente em 1829 que:
> *"Sob as mesmas condições de temperatura e pressão, as velocidades de difusão ou de efusão ($v$) de dois gases são inversamente proporcionais às raízes quadradas de suas massas molares (ou de suas densidades absolutas)."*

$$\mathbf{\frac{v_A}{v_B} = \sqrt{\frac{M_B}{M_A}} = \sqrt{\frac{d_B}{d_A}}}$$

Como a velocidade de escoamento é inversamente proporcional ao tempo gasto para escoar um determinado volume ($v = \Delta V / t$):
$$\mathbf{\frac{t_A}{t_B} = \frac{v_B}{v_A} = \sqrt{\frac{M_A}{M_B}}}$$
- **Significado Físico Fundamental:** **Gases mais leves (menor massa molar) movem-se, difundem-se e escapam muito mais rapidamente do que gases pesados!**
- Um balão inflado com gás hélio ($\text{He}, M = 4\,\text{g/mol}$) esvazia-se e murcha muito mais depressa através dos microporos do látex do que um balão inflado com ar atmosférico ($\text{N}_2/\text{O}_2, \overline{M} \approx 29\,\text{g/mol}$).
- O gás hidrogênio ($\text{H}_2, M = 2\,\text{g/mol}$) difunde-se quatro vezes mais rápido do que o gás oxigênio ($\text{O}_2, M = 32\,\text{g/mol}$):
  $$\frac{v_{\text{H}_2}}{v_{\text{O}_2}} = \sqrt{\frac{32}{2}} = \sqrt{16} = 4$$

---

## Exemplos (Na Prática)

### Exemplo 1: Cálculo das Pressões Parciais e Pressão Total em um Cilindro de Mergulho
Um cilindro de respiração para mergulho técnico profundo de volume $10,0\,\text{litros}$ a $27\,^\circ\text{C}$ foi carregado com uma mistura especial denominada *Heliox*, composta por $16,0\,\text{g}$ de gás oxigênio ($\text{O}_2$) e $24,0\,\text{g}$ de gás hélio ($\text{He}$). Dados: $\text{O} = 16\,\text{g/mol}$; $\text{He} = 4,0\,\text{g/mol}$; $R = 0,082\,\text{atm}\cdot\text{L}/(\text{mol}\cdot\text{K})$. Determine:
1. A quantidade em mols de cada gás e o total de mols da mistura.
2. A fração molar de cada gás.
3. A pressão parcial do oxigênio e a pressão total interna do cilindro.

**Resolução Passo a Passo:**
1. **Cálculo dos Mols:**
   - Mols de $\text{O}_2$: $n_{\text{O}_2} = \frac{16,0\,\text{g}}{32,0\,\text{g/mol}} = \mathbf{0,50\,mol}$.
   - Mols de $\text{He}$: $n_{\text{He}} = \frac{24,0\,\text{g}}{4,0\,\text{g/mol}} = \mathbf{6,00\,mols}$.
   - Mols totais: $n_{\text{total}} = 0,50 + 6,00 = \mathbf{6,50\,mols}$.
2. **Cálculo das Frações Molares:**
   - $x_{\text{O}_2} = \frac{0,50}{6,50} = \frac{1}{13} \approx \mathbf{0,0769}$ ($7,69\%$).
   - $x_{\text{He}} = \frac{6,00}{6,50} = \frac{12}{13} \approx \mathbf{0,9231}$ ($92,31\%$).
3. **Cálculo da Pressão Total pela Equação de Clapeyron:**
   - $T = 27 + 273 = 300\,\text{K}$; $V = 10,0\,\text{L}$.
   $$P_{\text{total}} = \frac{n_{\text{total}} \cdot R \cdot T}{V} = \frac{6,50 \times 0,082 \times 300}{10,0} = \frac{159,9}{10,0} = \mathbf{15,99\,atm} \approx \mathbf{16,0\,atm}$$
4. **Cálculo da Pressão Parcial do Oxigênio ($P_{\text{O}_2}$):**
   $$P_{\text{O}_2} = x_{\text{O}_2} \cdot P_{\text{total}} = \frac{1}{13} \times 15,99\,\text{atm} \approx \mathbf{1,23\,atm}$$

---

### Exemplo 2: O Experimento do Tubo de Difusão de $\text{NH}_3$ e $\text{HCl}$
Em um clássico experimento de demonstração da Lei de Graham, um tubo de vidro retilíneo transparente de $100\,\text{cm}$ de comprimento é apoiado horizontalmente em um suporte de bancada. Simultaneamente, introduzem-se em suas extremidades opostas dois chumaços de algodão embebidos:
- Na extremidade esquerda: embebido em amônia aquosa concentrada, liberando gás amônia ($\text{NH}_3$, $M = 17\,\text{g/mol}$).
- Na extremidade direita: embebido em ácido clorídrico concentrado, liberando cloreto de hidrogênio gasoso ($\text{HCl}$, $M = 36,5\,\text{g/mol}$).
Os dois gases incolores difundem-se pelo ar em direção ao centro do tubo até se encontrarem e reagirem instantaneamente, formando um anel de fumaça branca densa de cloreto de amônio sólido ($\text{NH}_3 + \text{HCl} \to \text{NH}_4\text{Cl}_{(s)}\downarrow$). Calcule a distância aproximada da extremidade esquerda em que o anel branco se formará.

**Resolução Passo a Passo:**
1. Pela Lei de Graham, a razão entre as velocidades de difusão é:
   $$\frac{v_{\text{NH}_3}}{v_{\text{HCl}}} = \sqrt{\frac{M_{\text{HCl}}}{M_{\text{NH}_3}}} = \sqrt{\frac{36,5}{17}} \approx \sqrt{2,147} \approx \mathbf{1,465}$$
2. Isso demonstra que as moléculas leves de amônia viajam cerca de $1,465$ vezes mais rápido do que as moléculas pesadas de $\text{HCl}$.
3. Como o tempo de percurso até a colisão é idêntico para ambos ($t$ constante), as distâncias percorridas guardam a mesma relação:
   $$\frac{d_{\text{NH}_3}}{d_{\text{HCl}}} = 1,465 \implies d_{\text{NH}_3} = 1,465 \cdot d_{\text{HCl}}$$
4. Como o tubo mede $100\,\text{cm}$ de comprimento total:
   $$d_{\text{NH}_3} + d_{\text{HCl}} = 100$$
   $$1,465 \cdot d_{\text{HCl}} + d_{\text{HCl}} = 100 \implies 2,465 \cdot d_{\text{HCl}} = 100$$
   $$d_{\text{HCl}} = \frac{100}{2,465} \approx \mathbf{40,6\,cm}\quad\text{(a partir da direita)}$$
   $$d_{\text{NH}_3} = 100 - 40,6 = \mathbf{59,4\,cm}\quad\text{(a partir da esquerda)}$$
- **Conclusão:** O anel branco de fumaça precipita a cerca de **$59,4\,\text{cm}$ da extremidade da amônia**, comprovando experimentalmente que o gás mais leve viaja mais longe no mesmo intervalo de tempo.

---

## Erros Comuns

| Padrão de Erro | Explicação Conceitual | Raciocínio Corretivo |
|---|---|---|
| Achar que o gás de maior massa molar é o que se difunde mais rápido. | O estudante inverte a raiz quadrada na Lei de Graham. | A velocidade de difusão é **inversamente proporcional à raiz da massa molar**. Quanto **mais leve** o gás, **mais rápido** ele se move ($\frac{v_A}{v_B} = \sqrt{\frac{M_B}{M_A}}$). |
| Somar as pressões parciais sem que os gases estejam sob o mesmo volume. | O aluno soma pressões de frascos que ainda não foram conectados. | A Lei de Dalton aplica-se a gases contidos **simultaneamente no mesmo volume e temperatura** da mistura final. |
| Supor que a fração molar pode ser superior a $1,0$. | Erro aritmético na soma de porcentagens. | A fração molar é uma razão decimal adimensional. A soma de todas as frações molares de uma mistura é **obrigatoriamente igual a $1,0$**. |
| Achar que o gás oxigênio ($\text{O}_2$) sobe no ar porque nós o respiramos. | O aluno supõe que gases vitais são mais leves que o ar. | A massa molar do $\text{O}_2$ é de $32\,\text{g/mol}$, enquanto a massa média do ar atmosférico é de $\approx 29\,\text{g/mol}$. O oxigênio é **ligeiramente mais denso que o ar**. |

---

## Conexões Interdisciplinares

- **Engenharia Nuclear e Enriquecimento de Urânio:** O enriquecimento isotópico de urânio para combustíveis de usinas nucleares e ogivas apoia-se diretamente na **Lei de Graham de Difusão Gasosa**. O mineral de urânio é convertido em gás hexafluoreto de urânio ($\text{UF}_6$). O isótopo físsil $^{235}\text{UF}_6$ ($M = 349\,\text{g/mol}$) difunde-se através de milhares de membranas porosas com velocidade microscópica apenas $0,43\%$ superior ao isótopo fértil $^{238}\text{UF}_6$ ($M = 352\,\text{g/mol}$), permitindo a separação isotópica em cascatas de difusão gasosa.
- **Segurança de Trabalho em Espaços Confinados (NR-33):** Em galerias subterrâneas de esgoto e silos de grãos, a densidade dos gases é vital: o gás carbônico ($\text{CO}_2, M = 44$) e o gás sulfídrico asfixiante ($\text{H}_2\text{S}, M = 34$) acumulam-se no fundo de valas; já o gás metano explosivo ($\text{CH}_4, M = 16$) acumula-se no teto, exigindo amostragem atmosférica em múltiplos níveis verticais antes da entrada de trabalhadores.
- **Anestesiologia e Efeito Segundo Gás:** Em cirurgias com anestesia geral inalatória, administra-se óxido nitroso ($\text{N}_2\text{O}$) em alta concentração junto a vapores halogenados (como sevoflurano); a rápida difusão e absorção do $\text{N}_2\text{O}$ pelo sangue acelera a indução anestésica nos alvéolos pulmonares.
- **Fisiologia de Balões Intragástricos:** Balões de silicone preenchidos com gás utilizados para tratamento de obesidade são preenchidos com misturas de nitrogênio e gases pesados fluorados para minimizar a efusão lenta através da membrana polimérica para o estômago.

---

## Resumo para Revisão

- **Misturas Gasosas:** Não há reação; cada componente comporta-se de forma independente.
- **Fração Molar ($x_i$):** $x_i = n_i / n_{\text{total}}$, onde $\sum x_i = 1,0$.
- **Lei de Dalton das Pressões Parciais:** $P_{\text{total}} = \sum P_i$, e para cada gás: $\mathbf{P_i = x_i \cdot P_{\text{total}}}$.
- **Lei de Amagat:** $V_i = x_i \cdot V_{\text{total}}$. A fração molar é igual à fração volumétrica.
- **Massa Molar Aparente:** $\overline{M} = \sum (x_i \cdot M_i)$. Para o ar atmosférico: $\overline{M}_{\text{ar}} \approx 28,96\,\text{g/mol}$.
- **Densidade dos Gases:**
  - Absoluta: $\mathbf{d = \frac{P \cdot M}{R \cdot T}}$ (nas CNPT: $d = M / 22,4\,\text{g/L}$).
  - Relativa: $d_{A/B} = M_A / M_B$.
- **Lei de Graham de Difusão e Efusão:**
  $$\mathbf{\frac{v_A}{v_B} = \sqrt{\frac{M_B}{M_A}} = \frac{t_B}{t_A}}$$
  Gases com menor massa molar difundem-se e efundem mais rapidamente.
- Próximo tópico recomendado na sequência curricular: [Fórmula Centesimal, Fórmula Mínima e Fórmula Molecular](qui1-c17-obj1-formulas-centesimal-minima-molecular.md).

---

## Referências

- ATKINS, Peter; JONES, Loretta. *Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente*. 7. ed. Porto Alegre: Bookman, 2018.
- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*. Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.
- BROWN, Theodore L.; LEMAY, H. Eugene; BURSTEN, Bruce E.; MURPHY, Catherine J.; WOODWARD, Patrick M.; STOLTZFUS, Matthew W. *Química: A Ciência Central*. 13. ed. São Paulo: Pearson Education do Brasil, 2016.
- FELTRE, Ricardo. *Química: Química Geral (Volume 1)*. 6. ed. São Paulo: Moderna, 2004.
- RUSSELL, John B. *Química Geral (Volume 1)*. 2. ed. São Paulo: Makron Books, 1994.

---
> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`qui1-c16-obj3-misturas-gasosas-densidade-difusao-exercicios.md`) utilizando a skill **Exercise Creator**.

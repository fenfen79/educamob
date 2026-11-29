---
série: "2ª Série"
disciplina: "Química"
unidade_temática: "Soluções e Dispersões"
objeto_de_conhecimento: "Molaridade, Concentração Iônica, Fração Molar e Molalidade"
habilidades: "EM13CNT101, EM13CNT301, EM13CNT302"
pré-requisitos: "Concentração Comum, Densidade, Título e ppm (qui2-c02-obj1-concentracao-comum-titulo-ppm.md)"
nível_dificuldade: "Intermediário"
tempo_estimado_de_leitura: "35 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Molaridade", "Concentração em Quantidade de Matéria", "Concentração Molar de Íons", "Fração Molar", "Molalidade", "Relações entre Unidades de Concentração", "Estequiometria em Solução"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); FELTRE, Ricardo. Química: Físico-Química (Volume 2). Moderna, 2004; ATKINS, Peter; JONES, Loretta. Princípios de Química. Bookman, 2018; BROWN, Theodore L. et al. Química: A Ciência Central. Pearson, 2016; RUSSELL, John B. Química Geral. McGraw-Hill, 1994."
---

# Molaridade, Concentração Iônica, Fração Molar e Molalidade

## Conceitos

### 1. A Necessidade da Abordagem Molar no Estudo das Soluções
Embora a concentração comum ($\text{g/L}$) e a porcentagem em massa ($\%\,\text{m/m}$) sejam amplamente utilizadas no comércio e na rotulagem cotidiana, elas falham em fornecer aos químicos uma informação crucial: o **número de partículas reagentes presentes no sistema**. As transformações químicas não ocorrem entre gramas de substâncias, mas sim entre átomos, moléculas e íons em proporções estritas de números inteiros de partículas governadas pelos coeficientes estequiométricos (Atkins; Jones, 2018, p. 528).

Dois béqueres contendo, respectivamente, $40\,\text{g/L}$ de hidróxido de sódio ($\text{NaOH}$, massa molar $= 40\,\text{g/mol}$) e $40\,\text{g/L}$ de ácido sulfúrico ($\text{H}_2\text{SO}_4$, massa molar $= 98\,\text{g/mol}$) possuem a mesmíssima concentração comum em massa. No entanto, o primeiro frasco contém exatamente $1,0\,\text{mol}$ de partículas por litro, enquanto o segundo contém menos de metade dessa quantidade ($0,41\,\text{mol/L}$).

Para alinhar as medições em bancada à estequiometria atômico-molecular, a grandeza soberana adotada pela IUPAC é a **Concentração em Quantidade de Matéria**, historicamente consagrada pela denominação de **Molaridade**.

---

### 2. Molaridade ou Concentração em Quantidade de Matéria ($\mathcal{M}$ ou $c$)
A **Molaridade** ($\mathcal{M}$ ou $c$) expressa a razão entre a **quantidade de matéria do soluto em mols ($n_1$)** e o **volume total da solução em litros ($V$)** (Feltre, 2004, p. 48):

$$\mathbf{\mathcal{M} = \frac{n_1}{V}}$$

Como a quantidade de matéria em mols é deduzida pela razão entre a massa de soluto em gramas ($m_1$) e sua massa molar ($M_1$, em $\text{g/mol}$):
$$n_1 = \frac{m_1}{M_1}$$
Substituindo na equação fundamental, obtém-se a consagrada fórmula expandida da Molaridade:

$$\mathbf{\mathcal{M} = \frac{m_1}{M_1 \cdot V}}\quad\left[\text{Unidade oficial IUPAC: }\frac{\text{mol}}{\text{L}}\text{ ou }\text{mol}\cdot\text{L}^{-1}\text{, historicamente simbolizada por }\text{M}\right]$$

- *Interpretação:* Uma solução aquosa de ácido clorídrico com concentração $\mathcal{M} = 2,5\,\text{mol/L}$ (ou $2,5\,\text{M}$) encerra exatamente dois mols e meio de moléculas de $\text{HCl}$ ($2,5 \times 6,02 \times 10^{23} \approx 1,5 \times 10^{24}$ moléculas) dissolvidas em cada litro de solução preparada.

---

### 3. Concentração Molar de Íons em Solução Aquosa
Quando o soluto dissolvido é um composto iônico que sofre dissociação completa ($\alpha = 100\%$) ou um ácido forte que ioniza integralmente, o número de partículas carregadas livres no solvente é governado pela **proporção estequiométrica da fórmula unitária** (Brown et al., 2016, p. 542).

*Considere a dissolução do Sulfato de Alumínio $[\text{Al}_2(\text{SO}_4)_3]$:*
$$\text{Al}_2(\text{SO}_4)_{3(s)} \xrightarrow{\text{H}_2\text{O}} 2\,\text{Al}^{3+}_{(aq)} + 3\,\text{SO}_4^{2-}_{(aq)}$$
- Proporção estequiométrica: **$1\,\text{mol de sal} \longrightarrow 2\,\text{mols de }\text{Al}^{3+} + 3\,\text{mols de }\text{SO}_4^{2-}$**.
- Se prepararmos uma solução com concentração do sal $\mathcal{M} = 0,10\,\text{mol/L}$:
  - A concentração molar de cátions alumínio é: $[\text{Al}^{3+}] = 2 \times 0,10 = \mathbf{0,20\,mol/L}$.
  - A concentração molar de ânions sulfato é: $[\text{SO}_4^{2-}] = 3 \times 0,10 = \mathbf{0,30\,mol/L}$.
  - A concentração molar total de íons livres na solução é: $[\text{Íons totais}] = 0,20 + 0,30 = \mathbf{0,50\,mol/L}$.
Esta distinção é vital para calcular as propriedades coligativas, a condutividade eletrolítica e a força iônica do meio.

---

### 4. Fração Molar ou Fração em Mols ($x$)
A **Fração Molar** (simbolizada pela letra $x$) expressa a razão entre a quantidade de matéria em mols de um componente específico e a quantidade total de mols de todos os componentes presentes na mistura homogênea.

Para uma solução binária formada por soluto ($1$) e solvente ($2$):
- Quantidade de mols de soluto: $n_1 = \frac{m_1}{M_1}$
- Quantidade de mols de solvente: $n_2 = \frac{m_2}{M_2}$
- Quantidade total de matéria: $n_{\text{total}} = n_1 + n_2$

Define-se:
$$\mathbf{x_1 = \frac{n_1}{n_1 + n_2} = \frac{n_1}{n_{\text{total}}}}\quad\text{(Fração Molar do Soluto)}$$
$$\mathbf{x_2 = \frac{n_2}{n_1 + n_2} = \frac{n_2}{n_{\text{total}}}}\quad\text{(Fração Molar do Solvente)}$$

#### Propriedade Algébrica Inviolável:
A soma de todas as frações molares dos componentes de qualquer mistura é invariavelmente igual a **$1$ (um)**:
$$\mathbf{x_1 + x_2 = 1 \iff x_2 = 1 - x_1}$$
- Sendo uma razão entre grandezas com a mesma unidade ($\text{mol}/\text{mol}$), a fração molar é um **número puro adimensional**.
- É a grandeza padrão utilizada para calcular o abaixamento da pressão de vapor pela Lei de Raoult nas propriedades coligativas.

---

### 5. Molalidade ou Concentração Molal ($W$ ou $b$)
A **Molalidade** (simbolizada por $W$ ou $b$) expressa a razão entre a **quantidade de matéria do soluto em mols ($n_1$)** e a **massa de SOLVENTE PURO expressa estritamente em quilogramas ($m_2$)**:

$$\mathbf{W = \frac{n_1}{m_2(\text{kg})} = \frac{m_1}{M_1 \cdot m_2(\text{kg})}}\quad\left[\text{Unidade: }\frac{\text{mol}}{\text{kg}}\text{ ou }\text{mol}\cdot\text{kg}^{-1}\right]$$

#### Por que a Molalidade é Indispensável na Físico-Química Avançada?
A Molaridade ($\mathcal{M}$) depende do volume final da solução ($V$). Como quase todos os líquidos sofrem dilatação térmica apreciável com a oscilação de temperatura, o volume de uma solução varia conforme o termômetro sobe ou desce. Consequentemente, **a Molaridade altera-se ligeiramente com a temperatura**, mesmo sem adição ou perda de matéria!
- Por outro lado, a **Molalidade ($W$) apoia-se exclusivamente em massas ($m_1$ e $m_2$)**, e a massa é uma grandeza invariante e imune a variações térmicas.
- Por esta razão soberana, todas as equações matemáticas de Ebulioscopia e Crioscopia nas Propriedades Coligativas utilizam obrigatoriamente a **Molalidade** ($\Delta t_e = K_e \cdot W$).

---

### 6. A Fórmula Mágica de Unificação das Unidades de Concentração
Na resolução prática de questões e exames de alto nível, frequentemente é necessário converter instantaneamente dados de densidade ($d$, em $\text{g/mL}$), título em massa ($\tau$), massa molar ($M_1$, em $\text{g/mol}$), concentração comum ($C$, em $\text{g/L}$) e molaridade ($\mathcal{M}$, em $\text{mol/L}$).

Existe uma relação matemática canônica que unifica perfeitamente todas essas variáveis em uma única linha contínua:

$$\mathbf{C = \mathcal{M} \cdot M_1 = 1.000 \cdot d \cdot \tau}$$

Onde:
- $C$ é expresso em $\text{g/L}$.
- $\mathcal{M}$ é expresso em $\text{mol/L}$.
- $M_1$ é a massa molar do soluto em $\text{g/mol}$.
- $d$ é a densidade da solução em $\text{g/mL}$ (ou $\text{g/cm}^3$).
- $\tau$ é o título em massa adimensional ($\tau = \frac{\%}{100}$).

*Dedução Rápida:*
1. $C = \frac{m_1}{V} = \frac{n_1 \cdot M_1}{V} = \left(\frac{n_1}{V}\right) \cdot M_1 = \mathbf{\mathcal{M} \cdot M_1}$.
2. A densidade da solução em $\text{g/L}$ é $d_{\text{g/L}} = 1.000 \cdot d_{\text{g/mL}} = \frac{m}{V}$.
3. Como $\tau = \frac{m_1}{m} \implies m_1 = \tau \cdot m$.
4. Logo: $C = \frac{m_1}{V} = \frac{\tau \cdot m}{V} = \tau \cdot \left(\frac{m}{V}\right) = \mathbf{1.000 \cdot d \cdot \tau}$.

---

## Exemplos (Na Prática)

### Exemplo 1: Cálculo da Molaridade do Ácido Sulfúrico Comercial Concentrado
Um frasco de ácido sulfúrico comercial ($\text{H}_2\text{SO}_4$, massa molar $= 98,0\,\text{g/mol}$) contém um rótulo com as seguintes especificações analíticas fornecidas pelo fabricante:
- Título em massa: $98\%\,\text{m/m}$ de $\text{H}_2\text{SO}_4$.
- Densidade da solução: $d = 1,84\,\text{g/mL}$.

Calcule:
a) A concentração comum ($C$) do ácido em $\text{g/L}$.
b) A Molaridade ($\mathcal{M}$) da solução concentrada em $\text{mol/L}$.
c) A concentração molar de íons hidrônio $[\text{H}^+]$ gerados na ionização completa.

**Resolução Passo a Passo:**

**Método Direto pela Fórmula Unificada:**
1. Dados tabulados:
   - $M_1 = 98,0\,\text{g/mol}$
   - $d = 1,84\,\text{g/mL}$
   - $\tau = \frac{98}{100} = 0,98$

**Parte a) Concentração Comum ($C$):**
$$C = 1.000 \cdot d \cdot \tau$$
$$C = 1.000 \times 1,84 \times 0,98 = 1.840 \times 0,98 = \mathbf{1.803,2\,g/L}$$
*(Significa que cada litro do ácido comercial líquido encerra mais de $1,8\,\text{kg}$ de ácido puro dissolvido).*

**Parte b) Molaridade ($\mathcal{M}$):**
Utilizando a relação $C = \mathcal{M} \cdot M_1 \implies \mathcal{M} = \frac{C}{M_1}$:
$$\mathcal{M} = \frac{1.803,2\,\text{g/L}}{98,0\,\text{g/mol}} \approx \mathbf{18,4\,mol/L}$$
*(O ácido sulfúrico concentrado de laboratório é uma solução extremamente densa de cerca de $18,4\,\text{M}$).*

**Parte c) Concentração Molar de Íons $[\text{H}^+]$:**
A ionização total do ácido sulfúrico diprótico produz:
$$\text{H}_2\text{SO}_{4(aq)} \to 2\,\text{H}^+_{(aq)} + \text{SO}_{4(aq)}^{2-}$$
$$[\text{H}^+] = 2 \times \mathcal{M} = 2 \times 18,4\,\text{mol/L} = \mathbf{36,8\,mol/L de íons H^+}$$

---

### Exemplo 2: Determinação de Fração Molar e Molalidade em Aditivo Anticongelante
Para proteger o motor de um veículo contra o congelamento em regiões de inverno rigoroso, adicionou-se etilenoglicol ($\text{C}_2\text{H}_6\text{O}_2$, massa molar $= 62,0\,\text{g/mol}$) à água do radiador ($\text{H}_2\text{O}$, massa molar $= 18,0\,\text{g/mol}$). A mistura foi preparada dissolvendo-se $620\,\text{g}$ de etilenoglicol em $1.800\,\text{g}$ de água pura.
Determine:
a) A quantidade de matéria em mols do soluto ($n_1$) e do solvente ($n_2$).
b) A fração molar do etilenoglicol ($x_1$) e da água ($x_2$).
c) A molalidade ($W$) da solução no radiador.

**Resolução Passo a Passo:**

**Parte a) Mols de soluto e solvente:**
- Etilenoglicol: $n_1 = \frac{m_1}{M_1} = \frac{620\,\text{g}}{62,0\,\text{g/mol}} = \mathbf{10,0\,mol}$
- Água: $n_2 = \frac{m_2}{M_2} = \frac{1.800\,\text{g}}{18,0\,\text{g/mol}} = \mathbf{100,0\,mol}$
- Quantidade total de matéria: $n_{\text{total}} = 10,0 + 100,0 = 110,0\,\text{mol}$

**Parte b) Frações Molares ($x_1$ e $x_2$):**
$$x_1 = \frac{n_1}{n_{\text{total}}} = \frac{10,0\,\text{mol}}{110,0\,\text{mol}} \approx \mathbf{0,0909}\quad(\approx 0,091)$$
$$x_2 = \frac{n_2}{n_{\text{total}}} = \frac{100,0\,\text{mol}}{110,0\,\text{mol}} \approx \mathbf{0,9091}\quad(\approx 0,909)$$
- *Verificação:* $x_1 + x_2 = 0,0909 + 0,9091 = 1,000$ (perfeito!).

**Parte c) Molalidade ($W$):**
A massa do solvente em quilogramas é: $m_2 = 1.800\,\text{g} = 1,80\,\text{kg}$.
$$W = \frac{n_1}{m_2(\text{kg})} = \frac{10,0\,\text{mol}}{1,80\,\text{kg}} \approx \mathbf{5,56\,mol/kg}$$

---

## Erros Comuns

| Padrão de Erro | Explicação Conceitual | Raciocínio Corretivo |
|---|---|---|
| Esquecer de converter a massa de solvente para quilogramas na Molalidade. | O aluno divide $n_1$ por $1.800\,\text{g}$ em vez de $1,8\,\text{kg}$, errando por um fator de $1.000$. | A Molalidade é definida estritamente por **quilograma de solvente** ($W = n_1 / m_2(\text{kg})$). Nunca use gramas no denominador. |
| Supor que a fração molar pode ser superior a $1$ ou negativa. | Ao errar as contas de divisão, o aluno encontra $x_1 = 1,4$. | A fração molar é uma proporção de um todo unitário ($0 < x < 1$) e a soma de todos os componentes deve totalizar rigorosamente **$1$**. |
| Confundir concentração do sal com concentração dos íons dissociados. | O aluno acha que uma solução $1\,\text{M}$ de $\text{CaCl}_2$ tem $1\,\text{M}$ de cloreto. | Multiplique a concentração do sal pelo subíndice estequiométrico do íon: para $\text{CaCl}_2$, $[\text{Cl}^-] = 2 \times 1 = 2\,\text{mol/L}$. |
| Esquecer o fator $1.000$ na fórmula unificada $C = 1.000 \cdot d \cdot \tau$. | O aluno calcula $C = d \cdot \tau$ com $d$ em $\text{g/mL}$ e encontra o resultado em $\text{g/mL}$ em vez de $\text{g/L}$. | Se $d$ estiver em $\text{g/mL}$, o fator $1.000$ é mandatório para compatibilizar $\text{mL}$ com $\text{L}$ ($1\,\text{L} = 1.000\,\text{mL}$). |

---

## Conexões Interdisciplinares

- **Bioquímica e Osmorregulação Celular:** A osmolaridade do plasma humano é rigorosamente mantida pelo hipotálamo em aproximadamente $290\,\text{mOsm/L}$ ($\approx 0,29\,\text{mol/L}$ de partículas ativas). Variações na concentração molar de sódio plasmático ($\text{Na}^+$) acima de $145\,\text{mmol/L}$ (hipernatremia) provocam desidratação osmótica de neurônios cerebrais com risco de coma.
- **Oceanografia Química:** A composição de íons na água do mar é calculada por molalidade devido às oscilações térmicas abissais das profundezas oceânicas (de $-1\,^\circ\text{C}$ nas fossas polares a $30\,^\circ\text{C}$ na superfície equatorial), assegurando dados invariantes para modelagem climática.
- **Engenharia de Processos Químicos e Síntese Contínua:** No controle de reatores CSTR em petroquímica, a estequiometria dos reagentes em fase líquida é dosada por sensores ópticos de infravermelho calibrados em molaridade, garantindo alimentação na razão molar exata sem perdas de matéria-prima.
- **Metalurgia Extrativa e Hidrometalurgia:** A lixiviação ácida do cobre a partir de minérios de calcopirita exige controle estrito da molaridade do ácido sulfúrico em pilhas de lixiviação para maximizar a extração do metal sem dissolver minerais de ganga indesejados.

---

## Resumo para Revisão

- **Molaridade ($\mathcal{M}$):** Quantidade de matéria de soluto por litro de solução ($\mathcal{M} = \frac{n_1}{V} = \frac{m_1}{M_1 \cdot V}$, em $\text{mol/L}$).
- **Concentração Iônica:** Multiplica-se a molaridade do sal pela atomicidade do íon na fórmula ($\text{A}_x\text{B}_y \to x\,\text{A}^{y+} + y\,\text{B}^{x-}$).
- **Fração Molar ($x$):** Razão entre mols do componente e mols totais ($x_1 = \frac{n_1}{n_1 + n_2}$ e $x_1 + x_2 = 1$). Adimensional.
- **Molalidade ($W$):** Mols de soluto por quilograma de solvente puro ($W = \frac{n_1}{m_2(\text{kg})}$, em $\text{mol/kg}$). Independente da temperatura.
- **Fórmula Unificada:** $\mathbf{C = \mathcal{M} \cdot M_1 = 1.000 \cdot d \cdot \tau}$.
- Próximo tópico recomendado na sequência curricular: [Diluição e Misturas de Soluções Sem Reação Química](qui2-c03-obj1-diluicao-mistura-solucoes-sem-reacao.md).

---

## Referências

- ATKINS, Peter; JONES, Loretta. *Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente*. 7. ed. Porto Alegre: Bookman, 2018.
- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*. Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.
- BROWN, Theodore L.; LEMAY, H. Eugene; BURSTEN, Bruce E.; MURPHY, Catherine J.; WOODWARD, Patrick M.; STOLTZFUS, Matthew W. *Química: A Ciência Central*. 13. ed. São Paulo: Pearson Education do Brasil, 2016.
- FELTRE, Ricardo. *Química: Físico-Química (Volume 2)*. 6. ed. São Paulo: Moderna, 2004.
- RUSSELL, John B. *Química Geral (Volume 2)*. 2. ed. São Paulo: Makron Books, 1994.

---
> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`qui2-c02-obj2-molaridade-fracao-molar-molalidade-exercicios.md`) utilizando a skill **Exercise Creator**.
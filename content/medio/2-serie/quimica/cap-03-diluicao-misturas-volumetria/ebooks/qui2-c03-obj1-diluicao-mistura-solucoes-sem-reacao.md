---
série: "2ª Série"
disciplina: "Química"
unidade_temática: "Soluções e Dispersões"
objeto_de_conhecimento: "Diluição e Misturas de Soluções Sem Reação Química"
habilidades: "EM13CNT101, EM13CNT301"
pré-requisitos: "Molaridade, Concentração Iônica, Fração Molar e Molalidade (qui2-c02-obj2-molaridade-fracao-molar-molalidade.md)"
nível_dificuldade: "Intermediário"
tempo_estimado_de_leitura: "35 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Diluição de Soluções", "Evaporação de Solvente", "Fator de Diluição", "Mistura de Soluções de Mesmo Soluto", "Mistura de Soluções de Solutos Diferentes", "Conservação da Quantidade de Matéria", "Balanço Molar de Íons"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); FELTRE, Ricardo. Química: Físico-Química (Volume 2). Moderna, 2004; ATKINS, Peter; JONES, Loretta. Princípios de Química. Bookman, 2018; BROWN, Theodore L. et al. Química: A Ciência Central. Pearson, 2016; RUSSELL, John B. Química Geral. McGraw-Hill, 1994."
---

# Diluição e Misturas de Soluções Sem Reação Química

## Conceitos

### 1. O Cotidiano e a Operação Laboratorial da Diluição
No laboratório químico de bancada, nas indústrias farmacêutica e alimentícia e até mesmo no preparo de bebidas e desinfetantes domésticos, é extremamente raro preparar uma solução de uso final dissolvendo soluto sólido do zero todas as vezes. Por razões de segurança, padronização e economia de espaço, adquirem-se ou preparam-se **soluções-estoque concentradas** (soluções-mãe), que são subsequentemente submetidas a procedimentos sistemáticos de adição de solvente puro (Atkins; Jones, 2018, p. 532).

Define-se formalmente **Diluição** como a operação físico-química que consiste na **adição de solvente puro** a uma solução pré-existente, sem alterar a quantidade de soluto.
- Como o volume total da solução aumenta ($V_f > V_i$) enquanto a quantidade de soluto permanece invariável, as partículas de soluto passam a ocupar um espaço maior, diminuindo a densidade de partículas por unidade de volume.
- Consequentemente, **a concentração final da solução torna-se sempre menor que a concentração inicial ($C_f < C_i$ e $\mathcal{M}_f < \mathcal{M}_i$)**.
- O processo inverso (no qual se retira solvente por evaporação ou destilação a quente) denomina-se **Concentração da Solução** ($V_f < V_i \implies C_f > C_i$).

---

### 2. O Princípio da Conservação da Quantidade de Soluto na Diluição
A dedução algébrica de todas as fórmulas de diluição apoia-se em um único axioma físico inviolável:
> *"Na diluição por adição de solvente puro, a massa de soluto inicial ($m_{1i}$) e a quantidade de matéria em mols de soluto inicial ($n_{1i}$) são rigorosamente iguais à massa de soluto final ($m_{1f}$) e à quantidade de matéria final ($n_{1f}$)."*

$$\mathbf{m_{1i} = m_{1f}}\quad\text{e}\quad\mathbf{n_{1i} = n_{1f}}$$

#### A) Equação da Diluição em Termos de Concentração Comum ($C$):
Como $C = \frac{m_1}{V} \implies m_1 = C \cdot V$:
$$\mathbf{C_i \cdot V_i = C_f \cdot V_f}$$
Onde:
- $C_i$ e $V_i$ representam a concentração comum e o volume da solução concentrada inicial.
- $C_f$ e $V_f$ representam a concentração comum e o volume da solução diluída final.
- O volume de solvente puro adicionado ($\Delta V_2$) é dado por:
  $$\mathbf{V_{\text{adicionado}} = V_f - V_i}$$

#### B) Equação da Diluição em Termos de Molaridade ($\mathcal{M}$):
Como $\mathcal{M} = \frac{n_1}{V} \implies n_1 = \mathcal{M} \cdot V$:
$$\mathbf{\mathcal{M}_i \cdot V_i = \mathcal{M}_f \cdot V_f}$$

#### C) O Fator de Diluição ($f$):
Define-se o **Fator de Diluição** ($f$) como a razão adimensional entre o volume final e o volume inicial, que é numericamente igual à razão inversa das concentrações:
$$\mathbf{f = \frac{V_f}{V_i} = \frac{C_i}{C_f} = \frac{\mathcal{M}_i}{\mathcal{M}_f}}$$
- Uma "diluição $1 : 10$" (ou fator $10$) significa pegar $1\,\text{mL}$ da solução concentrada e adicionar solvente até completar $10\,\text{mL}$, reduzindo a concentração a um décimo ($\frac{1}{10}$) do valor original.

---

### 3. Mistura de Duas ou Mais Soluções de um Mesmo Soluto
Quando se misturam duas ou mais soluções contendo o **mesmo soluto** (por exemplo, misturar duas garrafas de salmoura de concentrações diferentes), não ocorre nenhuma transformação química entre os solutos (Feltre, 2004, p. 58).

Ocorre apenas uma **redistribuição volumétrica aditiva**:
1. A massa final de soluto é a soma das massas de soluto presentes em cada frasco:
   $$m_{1f} = m_{1A} + m_{1B} + \dots$$
2. O volume final da mistura líquida é a soma dos volumes parciais misturados:
   $$V_f = V_A + V_B + \dots$$

Substituindo $m_1 = C \cdot V$:
$$\mathbf{C_f \cdot V_f = C_A \cdot V_A + C_B \cdot V_B} \iff \mathbf{C_f = \frac{C_A V_A + C_B V_B}{V_A + V_B}}$$

Analogamente, para a Molaridade:
$$\mathbf{\mathcal{M}_f \cdot V_f = \mathcal{M}_A \cdot V_A + \mathcal{M}_B \cdot V_B} \iff \mathbf{\mathcal{M}_f = \frac{\mathcal{M}_A V_A + \mathcal{M}_B V_B}{V_A + V_B}}$$

#### Propriedade da Média Ponderada:
A concentração final resultante ($C_f$) será sempre um valor intermediário situado estritamente entre a menor e a maior concentração das soluções iniciais:
$$\mathbf{C_{\text{menor}} < C_f < C_{\text{maior}}}$$
Se o resultado calculado estiver fora desse intervalo, você cometeu um erro matemático de álgebra.

---

### 4. Mistura de Soluções de Solutos Diferentes Sem Reação Química
Considere o caso em que misturamos soluções aquosas de dois sais que não reagem entre si, como cloreto de sódio ($\text{NaCl}$) e nitrato de potássio ($\text{KNO}_3$).
- Todos os quatro íons ($\text{Na}^+, \text{Cl}^-, \text{K}^+, \text{NO}_3^-$) possuem elevada solubilidade em água e nenhum par iônico forma precipitado insolúvel ou gás.
- Portanto, **não há reação química**.

O que acontece fisicamente com cada soluto?
> *"Cada soluto sofre uma **diluição recíproca independente**, como se o outro soluto não existisse, dispersando-se no novo volume total somado da mistura ($V_f = V_A + V_B$)!"*

#### Roteiro de Resolução:
1. **Para o Soluto A:**
   $$\mathcal{M}_{A(\text{final})} \cdot V_f = \mathcal{M}_{A(\text{inicial})} \cdot V_A \implies \mathbf{\mathcal{M}_{A(\text{final})} = \mathcal{M}_A \cdot \frac{V_A}{V_f}}$$
2. **Para o Soluto B:**
   $$\mathcal{M}_{B(\text{final})} \cdot V_f = \mathcal{M}_{B(\text{inicial})} \cdot V_B \implies \mathbf{\mathcal{M}_{B(\text{final})} = \mathcal{M}_B \cdot \frac{V_B}{V_f}}$$

#### Balanço Molar de Íons Comuns:
Se as duas soluções compartilharem um mesmo íon (por exemplo, misturar $\text{NaCl}$ com $\text{CaCl}_2$, ambos fornecendo íons cloreto $\text{Cl}^-$):
- O cátion sódio ($\text{Na}^+$) sofre diluição vindo exclusivamente do $\text{NaCl}$.
- O cátion cálcio ($\text{Ca}^{2+}$) sofre diluição vindo exclusivamente do $\text{CaCl}_2$.
- A concentração do ânion comum cloreto ($[\text{Cl}^-]_{\text{final}}$) é obtida somando a quantidade total de mols de $\text{Cl}^-$ proveniente das duas fontes e dividindo pelo volume final:
  $$\mathbf{[\text{Cl}^-]_{\text{final}} = \frac{n_{\text{Cl}^-}(\text{do NaCl}) + n_{\text{Cl}^-}(\text{do CaCl}_2)}{V_f}}$$

---

## Exemplos (Na Prática)

### Exemplo 1: Preparo de Solução Injetável por Diluição em Farmácia Hospitalar
Em uma Unidade de Terapia Intensiva (UTI), o farmacêutico dispõe de ampolas de cloreto de potássio concentrado ($\text{KCl}$) com concentração $\mathcal{M}_i = 2,0\,\text{mol/L}$. A prescrição médica solicita que sejam infundidos no paciente $500\,\text{mL}$ de uma solução diluída com concentração exatamente $\mathcal{M}_f = 0,08\,\text{mol/L}$ de $\text{KCl}$.
Determine:
a) O volume da solução concentrada ($V_i$) que deve ser aspirado da ampola.
b) O volume de água destilada estéril que deve ser adicionado para completar a diluição.
c) O fator de diluição ($f$) da preparação.

**Resolução Passo a Passo:**

**Parte a) Volume aspirado da ampola ($V_i$):**
Dados do problema:
- $\mathcal{M}_i = 2,0\,\text{mol/L}$
- $\mathcal{M}_f = 0,08\,\text{mol/L}$
- $V_f = 500\,\text{mL} = 0,50\,\text{L}$

Aplicando a equação da conservação de mols na diluição:
$$\mathcal{M}_i \cdot V_i = \mathcal{M}_f \cdot V_f$$
$$2,0 \cdot V_i = 0,08 \times 500\,\text{mL}$$
$$2,0 \cdot V_i = 40,0\,\text{mL}$$
$$V_i = \frac{40,0}{2,0} = \mathbf{20,0\,mL de solução concentrada}$$

**Parte b) Volume de solvente puro adicionado:**
$$V_{\text{adicionado}} = V_f - V_i = 500,0\,\text{mL} - 20,0\,\text{mL} = \mathbf{480,0\,mL de água estéril}$$

**Parte c) Fator de diluição ($f$):**
$$f = \frac{V_f}{V_i} = \frac{500\,\text{mL}}{20\,\text{mL}} = \mathbf{25}$$
*(A solução-mãe foi diluída $25\text{ vezes}$, reduzindo a concentração de $2,0\,\text{M}$ para $0,08\,\text{M}$).*

---

### Exemplo 2: Mistura de Soluções com Íon Comum
Em um béquer misturaram-se:
- Solução A: $300\,\text{mL}$ de $\text{NaCl}_{(aq)}$ $0,20\,\text{mol/L}$.
- Solução B: $200\,\text{mL}$ de $\text{CaCl}_{2(aq)}$ $0,30\,\text{mol/L}$.
Considerando que a dissociação de ambos os sais é de $100\%$ e que os volumes são perfeitamente aditivos, determine as concentrações molares finais de todos os íons livres na solução resultante: $[\text{Na}^+]$, $[\text{Ca}^{2+}]$ e $[\text{Cl}^-]$.

**Resolução Passo a Passo:**

**Passo 1 — Volume total da mistura ($V_f$):**
$$V_f = V_A + V_B = 300\,\text{mL} + 200\,\text{mL} = 500\,\text{mL} = 0,50\,\text{L}$$

**Passo 2 — Quantidades de matéria provenientes da Solução A ($\text{NaCl}$):**
- Mols de $\text{NaCl}$: $n = \mathcal{M} \cdot V = 0,20\,\text{mol/L} \times 0,30\,\text{L} = 0,06\,\text{mol}$.
- Como $\text{NaCl} \to \text{Na}^+ + \text{Cl}^-$:
  - $n(\text{Na}^+) = \mathbf{0,06\,mol}$
  - $n(\text{Cl}^-)_{\text{origem A}} = \mathbf{0,06\,mol}$

**Passo 3 — Quantidades de matéria provenientes da Solução B ($\text{CaCl}_2$):**
- Mols de $\text{CaCl}_2$: $n = \mathcal{M} \cdot V = 0,30\,\text{mol/L} \times 0,20\,\text{L} = 0,06\,\text{mol}$.
- Como $\text{CaCl}_2 \to \text{Ca}^{2+} + 2\,\text{Cl}^-$:
  - $n(\text{Ca}^{2+}) = \mathbf{0,06\,mol}$
  - $n(\text{Cl}^-)_{\text{origem B}} = 2 \times 0,06\,\text{mol} = \mathbf{0,12\,mol}$

**Passo 4 — Cálculo das concentrações molares finais no volume de $0,50\,\text{L}$:**
- **Concentração de Sódio:**
  $$[\text{Na}^+] = \frac{n(\text{Na}^+)}{V_f} = \frac{0,06\,\text{mol}}{0,50\,\text{L}} = \mathbf{0,12\,mol/L}$$
- **Concentração de Cálcio:**
  $$[\text{Ca}^{2+}] = \frac{n(\text{Ca}^{2+})}{V_f} = \frac{0,06\,\text{mol}}{0,50\,\text{L}} = \mathbf{0,12\,mol/L}$$
- **Concentração de Cloreto (Íon Comum):**
  $$n_{\text{total}}(\text{Cl}^-) = 0,06\,\text{mol} + 0,12\,\text{mol} = 0,18\,\text{mol}$$
  $$[\text{Cl}^-] = \frac{0,18\,\text{mol}}{0,50\,\text{L}} = \mathbf{0,36\,mol/L}$$
- *Verificação de Eletroneutralidade da Solução:*
  - Cargas positivas totais: $(1 \times [\text{Na}^+]) + (2 \times [\text{Ca}^{2+}]) = 0,12 + (2 \times 0,12) = 0,36\,\text{mol de cargas positivas/L}$.
  - Cargas negativas totais: $1 \times [\text{Cl}^-] = 0,36\,\text{mol de cargas negativas/L}$. A neutralidade elétrica é perfeitamente preservada!

---

## Erros Comuns

| Padrão de Erro | Explicação Conceitual | Raciocínio Corretivo |
|---|---|---|
| Confundir o volume final da solução com o volume de solvente adicionado. | Ao calcular $V_f = 500\,\text{mL}$ a partir de $100\,\text{mL}$, o aluno diz que foram adicionados $500\,\text{mL}$ de água. | O volume adicionado é a **diferença**: $V_{\text{adicionado}} = V_f - V_i = 500 - 100 = 400\,\text{mL}$. Preste atenção ao enunciado se ele pede o volume final ou o volume que se deve adicionar. |
| Esquecer de multiplicar pelo subíndice do íon no sal em misturas com íon comum. | Ao calcular os íons de $\text{CaCl}_2$, o aluno esquece que cada fórmula unitária libera **dois** cloretos. | Observe a estequiometria de dissociação: $1\,\text{CaCl}_2 \to 1\,\text{Ca}^{2+} + 2\,\text{Cl}^-$. O número de mols de $\text{Cl}^-$ é o dobro dos mols do sal. |
| Somar as concentrações molares diretamente na mistura de duas soluções. | O aluno mistura $100\,\text{mL}$ de $\text{NaCl}$ $1\,\text{M}$ com $100\,\text{mL}$ de $\text{NaCl}$ $2\,\text{M}$ e diz que a concentração final é $1 + 2 = 3\,\text{M}$. | As concentrações **nunca se somam**. Ocorre uma média ponderada: a concentração final será $\frac{(1 \times 100) + (2 \times 100)}{200} = 1,5\,\text{mol/L}$. |
| Achar que a quantidade de soluto diminui quando a solução é diluída. | O estudante confunde diminuição de concentração com desaparecimento de matéria. | Na diluição, a quantidade de soluto ($m_1$ ou $n_1$) permanece **rigorosamente constante**. O que diminui é apenas a concentração (soluto por unidade de volume). |

---

## Conexões Interdisciplinares

- **Química Clínica e Sorologia:** No diagnóstico sorológico de anticorpos contra dengue, COVID-19 ou sífilis (ensaio ELISA e VDRL), realizam-se diluições seriadas geométricas ($1:2, 1:4, 1:8, 1:16 \dots$) do soro do paciente para determinar o "título de anticorpos" (a maior diluição na qual ainda se observa reação positiva antígeno-anticorpo).
- **Agricultura de Precisão e Calda de Agrotóxicos:** No manejo integrado de defensivos agrícolas, agrônomos calculam a diluição rigorosa de inseticidas concentrados emulsionáveis em tanques de pulverizadores tratorizados, garantindo dosagem letal contra pragas sem causar fitotoxicidade nas folhas ou contaminação residual de cursos de água.
- **Tratamento de Água e Dosagem de Cloro:** Em estações de tratamento de água de condomínios e municípios, o hipoclorito de sódio comercial ($12\%\,\text{m/m}$) é injetado por bombas dosadoras em linha de diluição proporcional contínua para manter a concentração de cloro residual livre em exatos $0,2$ a $2,0\,\text{mg/L}$ em toda a rede de distribuição.
- **Engenharia de Perfuração Petrolífera:** No controle dos poços submarinos do pré-sal, misturas de lamas de perfuração de diferentes densidades e composições iônicas são bombeadas para equalizar as pressões hidrostáticas das rochas sedimentares e evitar erupções descontroladas (*blowouts*).

---

## Resumo para Revisão

- **Diluição:** Adição de solvente puro à solução. Conserva a massa e os mols de soluto ($m_{1i} = m_{1f}$ e $n_{1i} = n_{1f}$).
- **Fórmulas Canônicas:**
  $$\mathbf{C_i \cdot V_i = C_f \cdot V_f}\quad\text{e}\quad\mathbf{\mathcal{M}_i \cdot V_i = \mathcal{M}_f \cdot V_f}$$
- **Volume Adicionado:** $V_{\text{adicionado}} = V_f - V_i$.
- **Mistura de Mesmo Soluto:** Média ponderada volumétrica:
  $$\mathbf{\mathcal{M}_f = \frac{\mathcal{M}_A V_A + \mathcal{M}_B V_B}{V_A + V_B}}$$
- **Mistura de Solutos Diferentes Sem Reação:** Diluição mútua independente no volume total somado ($V_f = V_A + V_B$). Para íons comuns, soma-se os mols de cada fonte e divide-se por $V_f$.
- Próximo tópico recomendado na sequência curricular: [Misturas de Soluções Com Reação Química e Titulação](qui2-c03-obj2-mistura-com-reacao-titulacao-volumetria.md).

---

## Referências

- ATKINS, Peter; JONES, Loretta. *Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente*. 7. ed. Porto Alegre: Bookman, 2018.
- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*. Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.
- BROWN, Theodore L.; LEMAY, H. Eugene; BURSTEN, Bruce E.; MURPHY, Catherine J.; WOODWARD, Patrick M.; STOLTZFUS, Matthew W. *Química: A Ciência Central*. 13. ed. São Paulo: Pearson Education do Brasil, 2016.
- FELTRE, Ricardo. *Química: Físico-Química (Volume 2)*. 6. ed. São Paulo: Moderna, 2004.
- RUSSELL, John B. *Química Geral (Volume 2)*. 2. ed. São Paulo: Makron Books, 1994.

---
> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`qui2-c03-obj1-diluicao-mistura-solucoes-sem-reacao-exercicios.md`) utilizando a skill **Exercise Creator**.
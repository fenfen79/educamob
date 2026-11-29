---
série: "2ª Série"
disciplina: "Química"
unidade_temática: "Cinética Química"
objeto_de_conhecimento: "Lei Cinética da Velocidade, Ordem de Reação e Mecanismo"
habilidades: "EM13CNT101, EM13CNT301, EM13CNT302"
pré-requisitos: "Teoria das Colisões, Energia de Ativação e Fatores Cinéticos (qui2-c07-obj2-teoria-colisoes-energia-ativacao-fatores.md)"
nível_dificuldade: "Avançado"
tempo_estimado_de_leitura: "40 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Lei Cinética de Velocidade", "Lei de Guldberg-Waage", "Ação das Massas", "Constante de Velocidade", "Ordem de Reação", "Ordem Global", "Tabelas de Velocidades Iniciais", "Reações Elementares", "Mecanismo de Reação em Etapas", "Etapa Lenta", "Molecularidade"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); FELTRE, Ricardo. Química: Físico-Química (Volume 2). Moderna, 2004; ATKINS, Peter; JONES, Loretta. Princípios de Química. Bookman, 2018; BROWN, Theodore L. et al. Química: A Ciência Central. Pearson, 2016; RUSSELL, John B. Química Geral. McGraw-Hill, 1994."
---

# Lei Cinética da Velocidade, Ordem de Reação e Mecanismo

## Conceitos

### 1. A Dependência Quantitativa entre Velocidade e Concentração
No estudo dos fatores cinéticos, constatou-se qualitativamente que quanto mais concentrados estiverem os reagentes, mais rápida será a reação, pois maior será o número de choques intermoleculares por segundo. Contudo, em engenharia de reatores e na farmacologia, a engenharia química exige saber com rigor matemático: **se duplicarmos a concentração do reagente A, a velocidade dobrará, quadruplicará, ou permanecerá inalterada?** (Feltre, 2004, p. 214).

Em 1867, os químicos noruegueses Cato Maximilian Guldberg e Peter Waage formularam a célebre **Lei de Ação das Massas**, estabelecendo a primeira expressão matemática formal que relaciona a velocidade instantânea de uma reação às concentrações molares dos reagentes.

---

### 2. A Equação da Lei Cinética de Velocidade
Para uma reação química genérica que ocorre em temperatura constante:
$$\mathbf{a\,\text{A} + b\,\text{B} \to \text{Produtos}}$$

A **Lei da Velocidade** (ou Equação Cinética de Velocidade) assume a expressão canônica:

$$\mathbf{v = k \cdot [\text{A}]^\alpha \cdot [\text{B}]^\beta}$$

Onde:
- $v$ é a velocidade instantânea da reação.
- $[\text{A}]$ e $[\text{B}]$ são as concentrações molares em $\text{mol/L}$ dos **REAGENTES** em fase gasosa ou em solução aquosa (substâncias sólidas puras e solventes líquidos puros não entram na equação da velocidade, pois suas densidades atômicas superficiais permanecem constantes).
- $k$ é a **Constante de Velocidade (ou Constante Cinética)**:
  - $k$ é específica para cada reação química e varia **exclusivamente com a Temperatura** (ou na presença de um catalisador).
  - Suas unidades dimensionais variam conforme a ordem global da reação, de modo que a velocidade final sempre resulte em $\text{mol}\cdot\text{L}^{-1}\cdot\text{tempo}^{-1}$.
- Os expoentes $\alpha$ e $\beta$ são denominados **Ordens Parciais de Reação**:
  - $\alpha$ é a ordem da reação em relação ao reagente A.
  - $\beta$ é a ordem da reação em relação ao reagente B.
  - A **Ordem Global da Reação ($n$)** é dada pela soma aritmética dos expoentes:
    $$\mathbf{\text{Ordem Global} = \alpha + \beta}$$

---

### 3. Reações Elementares versus Reações Não Elementares

#### A) Reações Elementares (Ocorrem em uma Única Etapa)
Uma reação é classificada como **Elementar** quando se processa em **um único ato de colisão microscópica direta** entre as moléculas reagentes.
- Para reações elementares comprovadas, os expoentes da lei da velocidade ($\alpha$ e $\beta$) são **rigorosamente iguais aos próprios coeficientes estequiométricos ($a$ e $b$)** da equação química balanceada!
- *Exemplo Elementar:* $2\,\text{NO}_{2(g)} \to 2\,\text{NO}_{(g)} + \text{O}_{2(g)} \implies \mathbf{v = k \cdot [\text{NO}_2]^2}$ (reação bimolecular de 2ª ordem).

#### B) Reações Não Elementares (Mecanismo em Múltiplas Etapas)
A esmagadora maioria das reações químicas conhecidas **NÃO ocorre em uma única colisão**. A probabilidade estatística de três ou quatro moléculas colidirem simultaneamente no mesmo ponto do espaço com orientação geométrica favorável e energia suficiente é praticamente nula (Brown et al., 2016, p. 590).
- Reações com coeficientes estequiométricos elevados (como $2\,\text{A} + 3\,\text{B} \to \text{Produtos}$) processam-se através de uma sequência ordenada de duas, três ou mais reações elementares intermediárias sucessivas, denominada **Mecanismo de Reação**.
- Para reações não elementares, **os expoentes $\alpha$ e $\beta$ NÃO coincidem com os coeficientes estequiométricos da reação global**! Os expoentes devem ser determinados **compulsoriamente por via experimental em laboratório**.

---

### 4. O Gargalo Cinético: A Etapa Lenta do Mecanismo
Em qualquer processo sequencial em etapas (seja uma linha de montagem fabril, uma fila de banco ou um mecanismo químico), a velocidade com que o produto final sai da linha é governada pelo posto de trabalho mais vagaroso.

Considere um mecanismo químico em duas etapas consecutivas:
- **Etapa 1:** $\text{A} + \text{B} \to \text{Intermediário}\quad(\mathbf{LENTA},\ \text{alta } E_a)$
- **Etapa 2:** $\text{Intermediário} + \text{B} \to \text{Produtos}\quad(\mathbf{RÁPIDA},\ \text{baixa } E_a)$

> *"A velocidade global de uma reação que ocorre em múltiplas etapas é governada, determinada e limitada **exclusivamente pela ETAPA LENTA do mecanismo**!"*

#### A Regra de Ouro do Mecanismo:
> *"A Lei Cinética da Velocidade de uma reação não elementar é obtida escrevendo-se a equação elementar da **ETAPA LENTA**!"*

Para o mecanismo acima, a Lei de Velocidade é dada pela Etapa 1:
$$\mathbf{v = k \cdot [\text{A}]^1 \cdot [\text{B}]^1}$$
- O participante que entra apenas na etapa rápida não interfere na equação da velocidade global!

---

### 5. Determinação Experimental da Lei da Velocidade por Tabelas Iniciais
Como descobrir os expoentes $\alpha$ e $\beta$ em laboratório quando o mecanismo da reação é desconhecido?
Utiliza-se o **Método das Velocidades Iniciais**:
1. Conduzem-se múltiplos experimentos nos quais se **altera a concentração de um dos reagentes mantendo todos os outros rigorosamente constantes**, medindo-se a velocidade inicial ($v_0$) em cada ensaio.
2. Compara-se a variação da concentração com a variação correspondente da velocidade:
   - Se duplicar a concentração ($2\times$) mantiver a velocidade inalterada ($2^0 = 1\times$) $\implies$ **Ordem Zero ($\alpha = 0$)**: a velocidade independe desse reagente.
   - Se duplicar a concentração ($2\times$) fizer a velocidade também dobrar ($2^1 = 2\times$) $\implies$ **Primeira Ordem ($\alpha = 1$)**: dependência linear direta.
   - Se duplicar a concentração ($2\times$) fizer a velocidade quadruplicar ($2^2 = 4\times$) $\implies$ **Segunda Ordem ($\alpha = 2$)**: dependência quadrática parabólica.
   - Se duplicar a concentração ($2\times$) fizer a velocidade aumentar oito vezes ($2^3 = 8\times$) $\implies$ **Terceira Ordem ($\alpha = 3$)**: dependência cúbica.

---

## Exemplos (Na Prática)

### Exemplo 1: Dedução Experimental da Lei da Velocidade a partir de Tabela
A reação de oxidação do monóxido de nitrogênio por gás hidrogênio ocorre conforme a equação global:
$$2\,\text{NO}_{(g)} + 2\,\text{H}_{2(g)} \to \text{N}_{2(g)} + 2\,\text{H}_2\text{O}_{(g)}$$

Para determinar a lei da velocidade dessa reação a $800\,^\circ\text{C}$, foram realizados quatro experimentos em reator fechado:

| Experimento | $[\text{NO}]$ inicial ($\text{mol/L}$) | $[\text{H}_2]$ inicial ($\text{mol/L}$) | Velocidade Inicial ($v_0$, $\text{mol}\cdot\text{L}^{-1}\cdot\text{s}^{-1}$) |
|---|---|---|---|
| **1** | $0,10$ | $0,10$ | $1,2 \times 10^{-3}$ |
| **2** | $0,20$ | $0,10$ | $4,8 \times 10^{-3}$ |
| **3** | $0,10$ | $0,20$ | $2,4 \times 10^{-3}$ |
| **4** | $0,20$ | $0,30$ | $1,44 \times 10^{-2}$ |

Determine:
a) A ordem de reação em relação ao $\text{NO}$ ($\alpha$).
b) A ordem de reação em relação ao $\text{H}_2$ ($\beta$).
c) A Lei Cinética de Velocidade e a Ordem Global da reação.
d) O valor numérico e as unidades da constante de velocidade ($k$).
e) A velocidade da reação quando $[\text{NO}] = 0,30\,\text{mol/L}$ e $[\text{H}_2] = 0,40\,\text{mol/L}$.

**Resolução Passo a Passo:**

**Parte a) Determinação da ordem de $\text{NO}$ ($\alpha$):**
- Comparamos os **Experimentos 1 e 2**, onde $[\text{H}_2]$ foi mantida perfeitamente constante em $0,10\,\text{mol/L}$:
  - A concentração de $\text{NO}$ foi duplicada: $\frac{0,20}{0,10} = \mathbf{2\times}$.
  - A velocidade variou de: $\frac{4,8 \times 10^{-3}}{1,2 \times 10^{-3}} = \mathbf{4\times}$.
  - Relação: $2^\alpha = 4 = 2^2 \implies \mathbf{\alpha = 2}$ (Segunda ordem em relação a $\text{NO}$).

**Parte b) Determinação da ordem de $\text{H}_2$ ($\beta$):**
- Comparamos os **Experimentos 1 e 3**, onde $[\text{NO}]$ foi mantida constante em $0,10\,\text{mol/L}$:
  - A concentração de $\text{H}_2$ foi duplicada: $\frac{0,20}{0,10} = \mathbf{2\times}$.
  - A velocidade variou de: $\frac{2,4 \times 10^{-3}}{1,2 \times 10^{-3}} = \mathbf{2\times}$.
  - Relação: $2^\beta = 2 = 2^1 \implies \mathbf{\beta = 1}$ (Primeira ordem em relação a $\text{H}_2$).

**Parte c) Lei de Velocidade e Ordem Global:**
$$\mathbf{v = k \cdot [\text{NO}]^2 \cdot [\text{H}_2]}$$
- Ordem Global: $n = \alpha + \beta = 2 + 1 = \mathbf{3}$ (Reação de 3ª Ordem Global).
- *Nota epistemológica:* Observe que os expoentes ($2$ e $1$) não coincidem com os coeficientes estequiométricos da reação global ($2$ e $2$), provando que se trata de uma reação não elementar em etapas.

**Parte d) Cálculo da constante de velocidade ($k$):**
Utilizando os dados do Experimento 1:
$$v = k \cdot [\text{NO}]^2 \cdot [\text{H}_2]$$
$$1,2 \times 10^{-3} = k \cdot (0,10)^2 \cdot (0,10)$$
$$1,2 \times 10^{-3} = k \cdot (0,01) \cdot (0,10) = k \cdot (1,0 \times 10^{-3})$$
$$\mathbf{k = \frac{1,2 \times 10^{-3}}{1,0 \times 10^{-3}} = 1,2\,L^2\cdot mol^{-2}\cdot s^{-1}}$$

**Parte e) Velocidade nas novas concentrações:**
$$v = 1,2 \times (0,30)^2 \times (0,40) = 1,2 \times 0,09 \times 0,40 = \mathbf{4,32 \times 10^{-2}\,mol\cdot L^{-1}\cdot s^{-1}}$$

---

### Exemplo 2: Dedução da Lei da Velocidade a partir de Mecanismo em Etapas
Considere o seguinte mecanismo proposto para a reação de destruição do monóxido de nitrogênio com cloro:
- **Etapa 1:** $\text{NO}_{(g)} + \text{Cl}_{2(g)} \rightleftharpoons \text{NOCl}_{2(g)}\quad(\text{rápida})$
- **Etapa 2:** $\text{NOCl}_{2(g)} + \text{NO}_{(g)} \to 2\,\text{NOCl}_{(g)}\quad(\mathbf{LENTA})$

a) Determine a equação global da reação balanceada e identifique a espécie intermediária.
b) Escreva a lei da velocidade teórica correspondente ao mecanismo.

**Resolução:**
1. **Equação Global e Intermediário:**
   Somando as duas etapas:
   - $\text{NOCl}_2$ é produzido na Etapa 1 e consumido na Etapa 2 $\implies$ é a **espécie intermediária** (não aparece na reação global).
   - Equação Global:
     $$\mathbf{2\,\text{NO}_{(g)} + \text{Cl}_{2(g)} \to 2\,\text{NOCl}_{(g)}}$$
2. **Lei de Velocidade:**
   A velocidade global é governada pela **Etapa Lenta (Etapa 2)**:
   $$v = k_2 \cdot [\text{NOCl}_2] \cdot [\text{NO}]$$
   Como $\text{NOCl}_2$ é um intermediário gerado no equilíbrio rápido da Etapa 1 ($K_1 = \frac{[\text{NOCl}_2]}{[\text{NO}][\text{Cl}_2]} \implies [\text{NOCl}_2] = K_1 \cdot [\text{NO}] \cdot [\text{Cl}_2]$), substituindo na lei:
   $$v = k_2 \cdot (K_1 \cdot [\text{NO}] \cdot [\text{Cl}_2]) \cdot [\text{NO}] = \mathbf{k \cdot [\text{NO}]^2 \cdot [\text{Cl}_2]}$$

---

## Erros Comuns

| Padrão de Erro | Explicação Conceitual | Raciocínio Corretivo |
|---|---|---|
| Copiar os coeficientes estequiométricos da reação global como expoentes da lei da velocidade. | Para $2\,\text{A} + 3\,\text{B} \to \text{C}$, o aluno escreve de imediato $v = k[\text{A}]^2[\text{B}]^3$. | **Proibido:** A lei da velocidade só coincide com os coeficientes se a reação for expressamente declarada **Elementar**. Caso contrário, os expoentes devem ser determinados por tabela experimental ou pela etapa lenta. |
| Incluir substâncias sólidas na expressão da lei de velocidade. | O aluno inclui $[\text{C}_{(s)}]$ na lei de queima de carvão. | Substâncias **sólidas puras** têm concentração superficial constante e são incorporadas na constante $k$. Elas **NUNCA entram** na equação da lei da velocidade. |
| Achar que a constante $k$ é independente da temperatura. | O aluno usa o mesmo valor de $k$ quando a temperatura salta de $25\,^\circ\text{C}$ para $500\,^\circ\text{C}$. | A constante de velocidade $k$ **depende criticamente da temperatura** (Equação de Arrhenius: $k = A \cdot e^{-E_a/RT}$). Aquecer o sistema aumenta o valor numérico de $k$. |
| Confundir espécie intermediária com catalisador. | O aluno vê uma espécie sumir na equação e chama de catalisador. | O **Intermediário** é produzido primeiro e consumido depois. O **Catalisador** entra como reagente primeiro e é regenerado intacto nos produtos ao final. |

---

## Conexões Interdisciplinares

- **Engenharia de Reatores Nucleares e Cinética de Fissão:** O controle do fluxo de nêutrons térmicos em reatores de fissão nuclear apoia-se em equações cinéticas diferenciais de 1ª ordem com tempos de decaimento de nêutrons atrasados gerados pelos fragmentos de iodo e bromo, permitindo que barras de controle de cádmio se desloquem a tempo para manter a criticidade exata sem descontrole térmico.
- **Farmacologia de Overdose e Cinética de Ordem Zero:** A metabolização do álcool etílico no fígado humano satura as enzimas álcool-desidrogenase (ADH) em concentrações muito baixas. Consequentemente, o metabolismo do álcool segue **cinética de Ordem Zero** ($v = k$): o fígado metaboliza uma taxa fixa de cerca de $10\text{ a }15\,\text{mL}$ de etanol por hora, independentemente de quanta cerveja o indivíduo bebeu, explicando por que doses excessivas levam rapidamente ao coma alcoólico por acúmulo no sangue.
- **Química Atmosférica e Destruição Catalítica do Ozônio:** A degradação da camada de ozônio por átomos de cloro de gases clorofluorcarbonetos (CFCs) segue um mecanismo em duas etapas com cinética de 2ª ordem global: $\text{Cl} + \text{O}_3 \to \text{ClO} + \text{O}_2$ e $\text{ClO} + \text{O} \to \text{Cl} + \text{O}_2$, onde um único radical livre de cloro age como catalisador em cadeia destruindo mais de $100.000$ moléculas de ozônio.
- **Tratamento de Água por Ozoniolise e Desinfecção:** No projeto de tanques de contato de ozônio em estações de tratamento de água potável, a cinética de inativação de cistos de *Cryptosporidium* e *Giardia* é modelada pelo produto $C \cdot t$ (concentração do desinfetante multiplicada pelo tempo de detenção hidráulica), garantindo potabilidade biológica absoluta.

---

## Resumo para Revisão

- **Lei de Ação das Massas:** $\mathbf{v = k \cdot [\text{A}]^\alpha \cdot [\text{B}]^\beta}$.
- **Constante $k$:** Varia exclusivamente com a temperatura e presença de catalisador.
- **Reações Elementares:** Ocorrem em uma única etapa $\implies \alpha = a$ e $\beta = b$.
- **Reações Não Elementares:** Ocorrem em múltiplas etapas $\implies$ expoentes determinados experimentalmente.
- **Etapa Lenta:** É o gargalo cinético que governa e dita a Lei da Velocidade da reação global.
- **Ordem de Reação:**
  - $0^{\text{a}}$ Ordem: Velocidade independe da concentração ($2\times \to 1\times$).
  - $1^{\text{a}}$ Ordem: Proporcionalidade linear direta ($2\times \to 2\times$).
  - $2^{\text{a}}$ Ordem: Dependência quadrática ($2\times \to 4\times$).
  - $3^{\text{a}}$ Ordem: Dependência cúbica ($2\times \to 8\times$).
- Próximo tópico recomendado na sequência curricular: [Catalisadores e Mecanismos de Catálise](qui2-c08-obj2-catalisadores-mecanismo-catalise.md).

---

## Referências

- ATKINS, Peter; JONES, Loretta. *Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente*. 7. ed. Porto Alegre: Bookman, 2018.
- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*. Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.
- BROWN, Theodore L.; LEMAY, H. Eugene; BURSTEN, Bruce E.; MURPHY, Catherine J.; WOODWARD, Patrick M.; STOLTZFUS, Matthew W. *Química: A Ciência Central*. 13. ed. São Paulo: Pearson Education do Brasil, 2016.
- FELTRE, Ricardo. *Química: Físico-Química (Volume 2)*. 6. ed. São Paulo: Moderna, 2004.
- RUSSELL, John B. *Química Geral (Volume 2)*. 2. ed. São Paulo: Makron Books, 1994.

---
> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`qui2-c08-obj1-lei-acao-massas-ordem-mecanismo-exercicios.md`) utilizando a skill **Exercise Creator**.
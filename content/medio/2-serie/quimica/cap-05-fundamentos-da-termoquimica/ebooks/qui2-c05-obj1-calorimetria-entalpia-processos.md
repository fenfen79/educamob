---
série: "2ª Série"
disciplina: "Química"
unidade_temática: "Termoquímica"
objeto_de_conhecimento: "Calorimetria Química, Entalpia e Processos Endotérmicos e Exotérmicos"
habilidades: "EM13CNT101, EM13CNT102"
pré-requisitos: "Energia nas Transformações e a Química no Cotidiano (qui1-c01-obj2-energia-conceito-quimica-cotidiano.md)"
nível_dificuldade: "Básico"
tempo_estimado_de_leitura: "35 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Termoquímica", "Calorimetria", "Calor Específico", "Capacidade Térmica", "Caloria", "Joule", "Entalpia", "Variação de Entalpia", "Processo Exotérmico", "Processo Endotérmico", "Diagramas de Entalpia"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); FELTRE, Ricardo. Química: Físico-Química (Volume 2). Moderna, 2004; ATKINS, Peter; JONES, Loretta. Princípios de Química. Bookman, 2018; BROWN, Theodore L. et al. Química: A Ciência Central. Pearson, 2016; RUSSELL, John B. Química Geral. McGraw-Hill, 1994."
---

# Calorimetria Química, Entalpia e Processos Endotérmicos e Exotérmicos

## Conceitos

### 1. O Escopo da Termoquímica e a Primeira Lei da Termodinâmica
Em quase todas as transformações da matéria conhecidas pela humanidade — desde a queima da lenha em fogueiras ancestrais e a combustão de hidrocarbonetos nos motores de automóveis até as sutis reações enzimáticas que mantêm o corpo humano a $36,5\,^\circ\text{C}$ —, as transformações químicas são acompanhadas por absorção ou liberação de energia na forma de calor (Feltre, 2004, p. 142).

A **Termoquímica** é o ramo fundamental da Físico-Química dedicado a estudar e quantificar as trocas de energia na forma de calor ($\text{Q}$) e trabalho mecânico ($\text{W}$) que ocorrem entre um **Sistema Químico** (as substâncias participantes da reação) e as suas **Vizinhanças** (o restante do universo ao redor do frasco de reação) (Atkins; Jones, 2018, p. 248).

A base conceitual da termoquímica apoia-se diretamente na **Primeira Lei da Termodinâmica (Princípio da Conservação da Energia)**:
> *"A energia total do universo é uma constante invariável: ela não pode ser criada nem destruída, mas apenas convertida de uma modalidade para outra."*

No nível submicroscópico, a energia contida no interior das moléculas — denominada **Energia Interna ($U$)** — compreende a soma da energia cinética translacional, rotacional e vibracional de átomos e elétrons somada à energia potencial eletrostática armazenada nas ligações químicas interatômicas e interações intermoleculares. Pela primeira lei:
$$\mathbf{\Delta U = Q - W}$$

---

### 2. Calorimetria Química e Unidades de Energia
A quantificação experimental do calor trocado durante uma reação química apoia-se no uso de aparelhos de isolamento térmico denominados **Calorímetros** (como o calorímetro de copo de isopor a pressão constante ou a bomba calorimétrica de volume constante) (Brown et al., 2016, p. 176).

#### A) A Equação Fundamental da Calorimetria:
$$\mathbf{Q = m \cdot c \cdot \Delta t}$$
Onde:
- $Q$ é a quantidade de calor trocada (em Joules, $\text{J}$, ou calorias, $\text{cal}$).
- $m$ é a massa da substância que absorveu ou liberou calor (em gramas, $\text{g}$).
- $c$ é o **Calor Específico** da substância (para a água líquida pura: $c = 1,0\,\text{cal}/(\text{g}\cdot^\circ\text{C}) \approx 4,184\,\text{J}/(\text{g}\cdot^\circ\text{C})$).
- $\Delta t$ é a variação de temperatura observada no termômetro ($\Delta t = t_{\text{final}} - t_{\text{inicial}}$).

#### B) Unidades de Energia e Equivalência Mecânica do Calor:
1. **Caloria ($\text{cal}$):** Definida historicamente como a quantidade de calor estritamente necessária para elevar a temperatura de $1,0\,\text{grama}$ de água líquida pura de $14,5\,^\circ\text{C}$ para $15,5\,^\circ\text{C}$ sob pressão normal.
2. **Joule ($\text{J}$):** A unidade oficial de energia do Sistema Internacional de Unidades (SI).
3. **Equivalente Mecânico de Joule (James Prescott Joule, 1843):**
   $$\mathbf{1\,\text{cal} = 4,184\,\text{J}}\quad\text{e}\quad\mathbf{1\,\text{kcal} = 1.000\,\text{cal} = 4,184\,\text{kJ}}$$
4. **A Caloria Alimentar ($\text{Cal}$ ou $\text{kcal}$):** Nas tabelas nutricionais de embalagens de alimentos, a "Caloria" com "C" maiúsculo representa na verdade uma **quilocaloria ($1\,\text{Cal} = 1\,\text{kcal} = 1.000\,\text{cal}$)**. A metabolização oxidativa de $1\,\text{g}$ de carboidratos ou proteínas libera cerca de $4,0\,\text{kcal}$ ($16,7\,\text{kJ}$), enquanto $1\,\text{g}$ de lipídios (gorduras) fornece cerca de $9,0\,\text{kcal}$ ($37,7\,\text{kJ}$).

---

### 3. A Grandeza Termodinâmica "Entalpia" ($H$)
Na quase totalidade dos ensaios em béqueres abertos de laboratório ou em processos industriais e biológicos, as transformações químicas ocorrem sob a **Pressão Atmosférica Constante** ($P = \text{constante}$).

Quando uma reação a pressão constante produz gases que se expandem contra a atmosfera, parte da energia do sistema é gasta na realização de trabalho de expansão mecânica ($W = P \cdot \Delta V$). Para simplificar o tratamento matemático e contabilizar o calor trocado sob pressão fixa sem a necessidade de calcular o trabalho mecânico a cada etapa, o físico-químico americano Josiah Willard Gibbs definiu formalmente a função de estado denominada **Entalpia** (simbolizada pela letra $H$, do grego *enthalpein*, "aquecer por dentro"):

$$\mathbf{H = U + P \cdot V}$$

#### A Variação de Entalpia ($\Delta H$):
Para um processo que ocorre sob pressão atmosférica constante:
$$\mathbf{\Delta H = Q_P}$$
> *"A Variação de Entalpia ($\Delta H$) de uma transformação química a pressão constante é numericamente igual à **quantidade de calor trocada ($Q_P$) entre o sistema e as vizinhanças**."*

Matematicamente, define-se a Variação de Entalpia como a diferença entre a entalpia total dos produtos finais ($H_{\text{produtos}}$ ou $H_p$) e a entalpia total dos reagentes iniciais ($H_{\text{reagentes}}$ ou $H_r$):

$$\mathbf{\Delta H = H_{\text{produtos}} - H_{\text{reagentes}} = H_p - H_r}$$

---

### 4. Processos Exotérmicos versus Processos Endotérmicos

#### A) Processos Exotérmicos ($\Delta H < 0$)
São transformações físicas ou reações químicas que **LIBERAM calor para as vizinhanças** (Feltre, 2004, p. 148).
- Como o sistema perde energia térmica para o ambiente exterior, a entalpia dos produtos é estritamente **menor** que a entalpia dos reagentes iniciais ($H_p < H_r$).
- Consequentemente, a Variação de Entalpia é invariavelmente **NEGATIVA**:
  $$\mathbf{\Delta H < 0}\quad(\text{ou }\Delta H = -\text{ valor em kJ})$$
- *Sensação Térmica nas Vizinhanças:* As vizinhanças **aquecem** (a temperatura no termômetro do calorímetro sobe).
- *Exemplos:* Todas as reações de combustão (queima de gás de cozinha, carvão, velas, etanol), dissolução de soda cáustica ($\text{NaOH}$) ou ácido sulfúrico em água, explosões e mudanças de estado físico regressivas exotérmicas (condensação de vapor em líquido e solidificação de líquido em gelo).

#### B) Processos Endotérmicos ($\Delta H > 0$)
São transformações físicas ou reações químicas que **ABSORVEM calor das vizinhanças**.
- Para que a reação ocorra, o sistema precisa retirar energia térmica do ambiente, incorporando-a na estrutura das novas ligações químicas. Logo, a entalpia dos produtos é estritamente **maior** que a dos reagentes ($H_p > H_r$).
- Consequentemente, a Variação de Entalpia é invariavelmente **POSITIVA**:
  $$\mathbf{\Delta H > 0}\quad(\text{ou }\Delta H = +\text{ valor em kJ})$$
- *Sensação Térmica nas Vizinhanças:* As vizinhanças **esfriam** (a temperatura no termômetro do calorímetro cai).
- *Exemplos:* A fotossíntese vegetal realizada pelas plantas clorofiladas, a decomposição térmica do calcário ($\text{CaCO}_3 \xrightarrow{\Delta} \text{CaO} + \text{CO}_2$), a dissolução de nitrato de amônio ($\text{NH}_4\text{NO}_3$) em água (usado em bolsas térmicas instantâneas de gelo para contusões esportivas) e mudanças de estado físico progressivas endotérmicas (fusão do gelo em água e vaporização da água líquida em vapor).

---

### 5. Diagramas Gráficos de Entalpia
A evolução energética de uma transformação química é representada graficamente através de **Diagramas de Entalpia**, nos quais o eixo vertical ($y$) representa a Entalpia absoluta crescente ($H$) e o eixo horizontal ($x$) representa o Caminho da Reação (ou Coordenada de Reação):

```
       DIAGRAMA EXOTÉRMICO (ΔH < 0)              DIAGRAMA ENDOTÉRMICO (ΔH > 0)
   H                                          H
   ^                                          ^
   |  [ Reagentes ]                           |               [ Produtos ]
   |       |                                  |                    ^
   |       | ΔH < 0                           |                    | ΔH > 0
   |       v (Libera Calor)                   |                    | (Absorve Calor)
   |              [ Produtos ]                |  [ Reagentes ] ----+
   +---------------------------->             +---------------------------->
         Caminho da Reação                          Caminho da Reação
```

- **Degrau Descendente (Exotérmico):** Reagentes no patamar superior e Produtos no patamar inferior. A seta aponta para baixo ($\Delta H < 0$). O sistema estabiliza-se em um nível de menor energia potencial química.
- **Degrau Ascendente (Endotérmico):** Reagentes no patamar inferior e Produtos no patamar superior. A seta aponta para cima ($\Delta H > 0$). O sistema absorve calor e atinge um nível de maior entalpia armazenada.

---

## Exemplos (Na Prática)

### Exemplo 1: Medição Calorimétrica da Dissolução do Nitrato de Amônio
Em um calorímetro de bancada constituído por dois copos de isopor encaixados providos de tampa e termômetro digital (pressão constante de $1\,\text{atm}$ e capacidade térmica do calorímetro desprezível), adicionaram-se $200,0\,\text{g}$ de água destilada. A temperatura inicial da água estabilizou-se em $25,0\,^\circ\text{C}$.

Em seguida, o operador adicionou exatamente $16,0\,\text{g}$ de nitrato de amônio sólido ($\text{NH}_4\text{NO}_3$, massa molar $= 80,0\,\text{g/mol}$) sob agitação contínua. Após a dissolução completa do sal, a temperatura do líquido no calorímetro caiu para $19,5\,^\circ\text{C}$.
Considere o calor específico da solução como sendo aproximadamente igual ao da água pura ($c = 4,18\,\text{J}/(\text{g}\cdot^\circ\text{C})$) e a massa total da solução como $m = 200,0 + 16,0 = 216,0\,\text{g}$.
Determine:
a) A quantidade de calor ($Q$) trocada entre o sal e a água em Joules.
b) Se o processo de dissolução do $\text{NH}_4\text{NO}_3$ é endotérmico ou exotérmico, justificando pelo sinal de $\Delta H$.
c) A Variação de Entalpia molar de dissolução ($\Delta H_{\text{dissolução}}$) em quilojoules por mol ($\text{kJ/mol}$) de soluto.

**Resolução Passo a Passo:**

**Parte a) Quantidade de calor absorvida pelo sal da água:**
1. Variação térmica da água/solução:
   $$\Delta t = t_{\text{final}} - t_{\text{inicial}} = 19,5\,^\circ\text{C} - 25,0\,^\circ\text{C} = \mathbf{-5,5\,^\circ C}$$
2. Calor cedido pela água:
   $$Q_{\text{água}} = m \cdot c \cdot \Delta t$$
   $$Q_{\text{água}} = 216,0\,\text{g} \times 4,18\,\text{J}/(\text{g}\cdot^\circ\text{C}) \times (-5,5\,^\circ\text{C})$$
   $$Q_{\text{água}} \approx -4.965,8\,\text{J} \approx \mathbf{-4,97\,kJ}$$

**Parte b) Diagnóstico e Classificação Termoquímica:**
Como a água sofreu resfriamento ($\Delta t < 0$, perdeu calor), o sal absorveu integralmente essa energia térmica para romper sua rede cristalina:
$$Q_{\text{reação}} = -Q_{\text{água}} = +4.965,8\,\text{J} = \mathbf{+4,97\,kJ}$$
Portanto, o processo é indubitavelmente **ENDOTÉRMICO**, apresentando **$\Delta H > 0$**.

**Parte c) Cálculo da Entalpia Molar em $\text{kJ/mol}$:**
1. Quantidade de matéria de $\text{NH}_4\text{NO}_3$ dissolvida:
   $$n = \frac{m_1}{M_1} = \frac{16,0\,\text{g}}{80,0\,\text{g/mol}} = \mathbf{0,20\,mol}$$
2. Entalpia molar de dissolução:
   $$\Delta H_{\text{dissolução}} = \frac{+4,97\,\text{kJ}}{0,20\,\text{mol}} = \mathbf{+24,85\,kJ/mol}$$
- **Aplicação Médica Cotidiana:** É este expressivo $\Delta H > 0$ ($+24,85\,\text{kJ/mol}$) que viabiliza as compressas frias descartáveis utilizadas por socorristas esportivos para controlar inchaços e traumas em atletas: basta apertar a bolsa para romper o lacre interno de água e misturá-la ao nitrato de amônio, gerando frio instantâneo sem necessidade de geladeira.

---

### Exemplo 2: Interpretação de Diagrama e Cálculo da Queima do Metano
O gráfico termoquímico abaixo representa a combustão completa do gás metano ($\text{CH}_4$, principal componente do gás natural veicular e biogás):
- Entalpia inicial dos reagentes $[\text{CH}_{4(g)} + 2\,\text{O}_{2(g)}]$: patamar de $H_r = -75,0\,\text{kJ}$.
- Entalpia final dos produtos $[\text{CO}_{2(g)} + 2\,\text{H}_2\text{O}_{(l)}]$: patamar de $H_p = -965,0\,\text{kJ}$.

Calcule o valor de $\Delta H$ dessa reação, classifique o processo e calcule o calor liberado na queima de $80,0\,\text{g}$ de metano puro.
Dado: $\text{CH}_4 = 16,0\,\text{g/mol}$.

**Resolução Passo a Passo:**
1. **Cálculo da Variação de Entalpia ($\Delta H$):**
   $$\Delta H = H_p - H_r = -965,0\,\text{kJ} - (-75,0\,\text{kJ}) = -965,0 + 75,0 = \mathbf{-890,0\,kJ}$$
   - Como $\Delta H < 0$ (seta descendente), o processo é **EXOTÉRMICO**, com liberação de $890,0\,\text{kJ}$ por mol de metano queimado.
2. **Cálculo da queima de $80,0\,\text{g}$ de metano:**
   - Mols de $\text{CH}_4$: $n = \frac{80,0\,\text{g}}{16,0\,\text{g/mol}} = \mathbf{5,0\,mols}$.
   - Proporção estequiométrica:
     $$\begin{array}{ccc}
     1\,\text{mol de CH}_4 & \longrightarrow & -890,0\,\text{kJ liberados} \\
     5,0\,\text{mols de CH}_4 & \longrightarrow & Q
     \end{array}$$
     $$Q = 5,0 \times (-890,0\,\text{kJ}) = \mathbf{-4.450,0\,kJ}\quad(\text{ou }4.450\,\text{kJ liberados})$$

---

## Erros Comuns

| Padrão de Erro | Explicação Conceitual | Raciocínio Corretivo |
|---|---|---|
| Achar que reação exotérmica esfria o frasco porque libera calor. | O aluno confunde o calor que sai do sistema com a temperatura sentida pelas mãos. | Ao liberar calor para as vizinhanças, a reação exotérmica **aquece o frasco e a solução**. A reação endotérmica é que absorve calor das vizinhanças, **esfriando o frasco**. |
| Subtrair Reagentes de Produtos de forma invertida ($\Delta H = H_r - H_p$). | O aluno inverte a fórmula e encontra sinal positivo para reação de queima. | A Variação em Física e Química é sempre **Final menos Inicial**: $\mathbf{\Delta H = H_{\text{produtos}} - H_{\text{reagentes}}}$. |
| Confundir Entalpia ($H$) com Variação de Entalpia ($\Delta H$). | O estudante acha que é possível medir a entalpia absoluta de uma molécula em repouso. | A ciência termodinâmica **não mede entalpias absolutas ($H$)**, mas apenas **variações de entalpia ($\Delta H$)** através do calor trocado nos calorímetros. |
| Esquecer de atrelar o sinal de $\Delta H$ à quantidade estequiométrica em mols. | O aluno diz que a reação libera $-890\,\text{kJ}$ para qualquer quantidade de combustível queimada. | $\Delta H$ é uma grandeza extensiva diretamente proporcional à **massa e aos mols queimados**. O valor indicado na equação refere-se estritamente aos coeficientes molares descritos. |

---

## Conexões Interdisciplinares

- **Engenharia de Incêndio e Combate a Sinistros:** A termoquímica da combustão de materiais sólidos e inflamáveis governa o Triângulo e Tetraedro do Fogo. O combate a incêndios de Classe A com água apoia-se no elevadíssimo calor específico ($1\,\text{cal/g}^\circ\text{C}$) e calor latente de vaporização da água ($540\,\text{cal/g}$), que absorve endotermicamente gigajoules de energia das chamas, resfriando o combustível abaixo de sua temperatura de ignição.
- **Biologia Evolutiva e Termorregulação Animal:** Animais homeotérmicos (mamíferos e aves) utilizam a termoquímica da fosforilação oxidativa mitocondrial desacoplada pela proteína termogenina no tecido adiposo marrom para gerar calor metabólico endógeno contínuo em resposta ao estresse de frio polar.
- **Meteorologia e Dinâmica de Tempestades:** A condensação massiva de vapor de água na alta troposfera durante a formação de nuvens do tipo cúmulo-nimbo libera quantidades astronômicas de calor latente exotérmico na atmosfera (centenas de megatons equivalentes de TNT), alimentando as correntes ascendentes de vento que geram furacões, ciclones e tempestades severas com granizo.
- **Odontologia e Polimerização de Resinas:** A cura de cimentos cirúrgicos de polimetilmetacrilato (acrílico ortopédico) e resinas dentárias é uma reação de polimerização altamente exotérmica, exigindo refrigeração com spray de água pelo dentista para evitar que o aumento de temperatura cause necrose térmica do tecido ósseo ou da polpa dentária adjacente.

---

## Resumo para Revisão

- **Termoquímica:** Estudo das trocas de calor entre o sistema químico e as vizinhanças sob pressão constante.
- **Calorimetria:** $Q = m \cdot c \cdot \Delta t$. Unidade: $1\,\text{cal} = 4,184\,\text{J}$.
- **Entalpia ($H$):** Conteúdo energético total a pressão constante ($H = U + PV$).
- **Variação de Entalpia:**
  $$\mathbf{\Delta H = H_{\text{produtos}} - H_{\text{reagentes}} = Q_P}$$
- **Processo Exotérmico ($\Delta H < 0$):** Libera calor, $H_p < H_r$, aquece as vizinhanças.
- **Processo Endotérmico ($\Delta H > 0$):** Absorve calor, $H_p > H_r$, esfria as vizinhanças.
- **Diagramas de Entalpia:** Degrau descendente = Exotérmico; Degrau ascendente = Endotérmico.
- Próximo tópico recomendado na sequência curricular: [Equação Termoquímica e Fatores que Influenciam a Entalpia](qui2-c05-obj2-fatores-entalpia-equacao-termoquimica.md).

---

## Referências

- ATKINS, Peter; JONES, Loretta. *Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente*. 7. ed. Porto Alegre: Bookman, 2018.
- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*. Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.
- BROWN, Theodore L.; LEMAY, H. Eugene; BURSTEN, Bruce E.; MURPHY, Catherine J.; WOODWARD, Patrick M.; STOLTZFUS, Matthew W. *Química: A Ciência Central*. 13. ed. São Paulo: Pearson Education do Brasil, 2016.
- FELTRE, Ricardo. *Química: Físico-Química (Volume 2)*. 6. ed. São Paulo: Moderna, 2004.
- RUSSELL, John B. *Química Geral (Volume 2)*. 2. ed. São Paulo: Makron Books, 1994.

---
> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`qui2-c05-obj1-calorimetria-entalpia-processos-exercicios.md`) utilizando a skill **Exercise Creator**.
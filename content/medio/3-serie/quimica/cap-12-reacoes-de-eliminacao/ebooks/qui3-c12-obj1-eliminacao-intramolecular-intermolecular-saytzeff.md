---
série: "3ª Série"
disciplina: "Química"
unidade_temática: "Reações Orgânicas"
objeto_de_conhecimento: "Reações de Eliminação Intramolecular e Intermolecular e a Regra de Saytzeff"
habilidades: "EM13CNT101, EM13CNT302, EM13CNT307"
pré-requisitos: "Álcoois, Haletos e Reações de Adição (qui3-c03-obj1-alcoois-fenois-eteres.md, qui3-c11-obj1-adicao-alcenos-alcinos-markovnikov.md)"
nível_dificuldade: "Avançado"
tempo_estimado_de_leitura: "35 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Reações de Eliminação", "Eliminação Beta 1,2", "Regra de Saytzeff", "Desidratação de Álcoois", "Desidro-halogenação", "Competição Substituição vs Eliminação", "Desidratação de Ácidos e Anidridos", "Eliminações 1,3"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); FELTRE, Ricardo. Química: Química Orgânica (Volume 3). Moderna, 2004; ATKINS, Peter; JONES, Loretta. Princípios de Química. Bookman, 2018; SOLOMONS, T. W. Graham; FRYHLE, Craig B. Química Orgânica. LTC, 2012; VOLLHARDT, K. Peter C.; SCHORE, Neil E. Química Orgânica: Estrutura e Função. Bookman, 2013."
---

# Reações de Eliminação Intramolecular e Intermolecular e a Regra de Saytzeff

## Conceitos

### 1. O Conceito Geral das Reações de Eliminação
As **reações de eliminação** constituem termodinamicamente o **processo inverso das reações de adição**. Trata-se de transformações químicas orgânicas nas quais dois átomos ou grupos químicos são formalmente ejetados de uma molécula orgânica substrato sem serem substituídos por nenhum outro fragmento:
$$\text{Molécula Saturada} \xrightarrow{-\text{AB}} \textbf{Molécula Insaturada (ou Cíclica)} + \text{A}-\text{B}$$

Durante a reação de eliminação mais comum — a **eliminação 1,2 ou eliminação $\beta$** —, dois substituintes ancorados em átomos de carbono vizinhos contíguos são eliminados simultaneamente ou consecutivamente. Ocorre a clivagem de duas ligações sigma ($\sigma$) estáveis e a consolidação compensatória de uma **nova ligação pi ($\pi$)**, gerando uma insaturação (ligação dupla $\text{C}=\text{C}$ ou tripla $\text{C}\equiv\text{C}$) ou promovendo o fechamento de um anel. Em termos entrópicos, a eliminação é altamente favorecida pelo **aumento da temperatura térmica**, pois converte um único reagente em dois ou mais fragmentos independentes nos produtos ($\Delta S^\circ > 0$).

---

### 2. Principais Tipos de Reações de Eliminação 1,2 ($\beta$)

#### A) Desidro-halogenação de Haletos de Alquila (Eliminação de $\text{H}X$)
Consiste na remoção simultânea de um átomo de hidrogênio e de um átomo de halogênio de um haleto orgânico sob a ação de uma **base inorgânica forte concentrada em meio estritamente alcoólico a quente** (tipicamente hidróxido de potássio em etanol, $\text{KOH}_{\text{alcoólico}}$ a quente):
$$\text{CH}_3-\text{CH}_2-\text{Br} + \text{KOH} \xrightarrow[\Delta]{\text{etanol}} \mathbf{\text{CH}_2=\text{CH}_2}\text{ (eteno)} + \text{KBr} + \text{H}_2\text{O}$$

#### O Dilema da Competição: Substituição ($S_N$) vs Eliminação ($E$)
O controle do solvente é o fator determinante de seletividade na bancada de laboratório:
* **$\text{KOH}$ em Meio Aquoso ($\text{KOH}_{(aq)}$ a temperatura moderada):** A água solvata e estabiliza os íons hidróxido ($\text{OH}^-$), que atuam preferencialmente como nucleófilos sofrendo **Substituição Nucleofílica ($S_N$)**, produzindo álcoois ($\text{R}-\text{OH}$).
* **$\text{KOH}$ em Meio Alcoólico ($\text{KOH}_{\text{etanol}}$ a refluxo quente):** O hidróxido desprotona traços de etanol gerando íons etóxido ($\text{CH}_3\text{CH}_2\text{O}^-$), uma base muito mais forte e volumosa. Em alta temperatura, a base atua arrancando prótons do carbono vizinho, favorecendo massivamente a **Eliminação ($E$)** com formação de alcenos ($\text{C}=\text{C}$).

#### B) De-halogenação de Di-haletos Vicinais (Eliminação de $X_2$)
Quando um di-haleto vicinal (átomos de halogênio em carbonos adjacentes) é aquecido com raspas de **zinco metálico em pó ($\text{Zn}^0$)** em solvente alcoólico, o metal oxida-se a haleto de zinco ($\text{Zn}X_2$) abstraindo os dois halogênios e forçando a formação imediata de uma ligação dupla:
$$\text{CH}_2\text{Br}-\text{CH}_2\text{Br} + \text{Zn}^0 \xrightarrow[\Delta]{\text{etanol}} \mathbf{\text{CH}_2=\text{CH}_2}\text{ (eteno)} + \text{ZnBr}_2$$
Se o substrato for um tetra-haleto vicinal ($\text{CHBr}_2-\text{CHBr}_2$), a reação com 2 mols de zinco elimina dois pares de halogênios gerando uma ligação tripla (alcino).

#### C) Desidrogenação Catalítica Industrial
Eliminação de hidrogênio gasoso ($\text{H}_2$) de alcanos aquecidos a mais de $500\,^\circ\text{C}$ sobre catalisadores de óxido de cromo e alumina ($\text{Cr}_2\text{O}_3/\text{Al}_2\text{O}_3$). É a rota petroquímica de obtenção do estireno (vinilbenzeno para isopor) a partir da desidrogenação do etilbenzeno.

---

### 3. Regiosseletividade: A Regra de Saytzeff (Zaitsev)
Quando o substrato que sofre eliminação (haleto ou álcool secundário/terciário) possui hidrogênios disponíveis em dois carbonos vizinhos distintos e não equivalentes, surge a indagação: de qual carbono o átomo de hidrogênio será arrancado preferencialmente?

Em 1875, o químico russo Alexander Mikhailovich Saytzeff (Zaitsev) formulou a **Regra de Saytzeff**:
> *"Na reação de eliminação de haletos de hidrogênio ($\text{H}X$) ou de água ($\text{H}_2\text{O}$) a partir de compostos assimétricos, o átomo de hidrogênio é eliminado preferencialmente do **átomo de carbono vizinho menos hidrogenado (mais substituído por carbonos)**, gerando como produto principal o **alceno mais estável (mais substituído)**."*

*Ordem Prática de Facilidade de Saída do Hidrogênio na Eliminação:*
$$\mathbf{\text{Carbono Terciário } [3^\circ] > \text{Secundário } [2^\circ] > \text{Primário } [1^\circ]}$$

#### Justificativa Eletrônica e Termodinâmica
A regra de Saytzeff é fundamentada na estabilidade termodinâmica relativa dos alcenos: quanto maior a quantidade de grupos alquila ligados aos carbonos da ligação dupla, maior é a dispersão de elétrons por **hiperconjugação** dos orbitais $\sigma_{\text{C}-\text{H}}$ com os orbitais $\pi^*$, diminuindo a energia livre da molécula:
$$\mathbf{\text{Estabilidade de Alcenos: Tetrassubstituído} > \text{Trissubstituído} > \text{Dissubstituído} > \text{Monossubstituído} > \text{Eteno}}$$
Considere a desidro-halogenação do 2-bromobutano com $\text{KOH}$ alcoólico:
* O carbono 2 sustenta o bromo. Ele possui dois vizinhos: o carbono 1 (primário, com 3 hidrogênios) e o carbono 3 (secundário, com 2 hidrogênios).
* Pela regra de Saytzeff, a eliminação do hidrogênio ocorre preferencialmente do carbono 3 menos hidrogenado:
$$\text{CH}_3-\text{CH(Br)}-\text{CH}_2-\text{CH}_3 \xrightarrow[\Delta]{\text{KOH alcoólico}} \mathbf{\text{CH}_3-\text{CH}=\text{CH}-\text{CH}_3}\text{ (but-2-eno, 81\%)} + \text{CH}_2=\text{CH}-\text{CH}_2-\text{CH}_3\text{ (but-1-eno, 19\%)}$$
O **but-2-eno** é um alceno dissubstituído mais estável (produto de Saytzeff), formando-se em proporção amplamente majoritária sobre o but-1-eno monossubstituído (produto de Hofmann).

---

### 4. Desidratação de Álcoois Catalisada por Ácido Sulfúrico ($\text{H}_2\text{SO}_4$)
A desidratação (eliminação de uma molécula de água) de álcoois alifáticos requer a presença de um agente desidratante forte — o **ácido sulfúrico concentrado ($\text{H}_2\text{SO}_4$)** — e é governada criticamente pela **temperatura operacional do sistema**:

#### A) Desidratação Intramolecular (Temperatura Elevada: $\approx 170\,^\circ\text{C}$ a $180\,^\circ\text{C}$)
Ocorre **no interior da mesmíssima molécula de álcool**. A hidroxila e um átomo de hidrogênio do carbono vizinho (respeitando a regra de Saytzeff) são ejetados simultaneamente na forma de água, convertendo o álcool em um **ALCENO**:
$$\text{CH}_3-\text{CH}_2-\text{OH} \xrightarrow[\approx 170\,^\circ\text{C}]{\text{H}_2\text{SO}_4\text{ conc.}} \mathbf{\text{CH}_2=\text{CH}_2}\text{ (eteno)} + \text{H}_2\text{O}$$
*Mecanismo:* O ácido sulfúrico protona a hidroxila alcoólica ($\text{R}-\text{OH}_2^+$), convertendo-a em uma excelente molécula abandonadora neutra ($\text{H}_2\text{O}$). Em seguida, a saída de água gera um carbocátion que perde um próton para a base conjugada ($\text{HSO}_4^-$), consolidando a ligação dupla. A facilidade de desidratação acompanha a estabilidade dos carbocátions:
$$\mathbf{\text{Facilidade de Desidratação: Álcool Terciário } > \text{Secundário } > \text{Primário}}$$

#### B) Desidratação Intermolecular (Temperatura Moderada: $\approx 140\,^\circ\text{C}$)
Ocorre **entre duas moléculas distintas de álcool**. A hidroxila de uma molécula e o hidrogênio da hidroxila da outra molécula são eliminados na forma de água, condensando os dois radicais alquila através de uma ponte de oxigênio para gerar um **ÉTER**:
$$2\,\text{CH}_3-\text{CH}_2-\text{OH} \xrightarrow[\approx 140\,^\circ\text{C}]{\text{H}_2\text{SO}_4\text{ conc.}} \mathbf{\text{CH}_3-\text{CH}_2-\text{O}-\text{CH}_2-\text{CH}_3}\text{ (éter dietílico)} + \text{H}_2\text{O}$$
Esta é a clássica síntese industrial do éter sulfúrico comum. Se a temperatura subir inadvertidamente para $170\,^\circ\text{C}$, a reação desvia imediatamente para eteno gasoso.

---

### 5. Outras Reações Notáveis de Eliminação
1. **Desidratação de Ácidos Carboxílicos (Formação de Anidridos):**
   * Aquecendo ácidos carboxílicos na presença de pentóxido de fósforo ($\text{P}_2\text{O}_5$, agente desidratante vigoroso), ocorre desidratação intermolecular eliminando água e gerando **anidridos de ácido**:
   $$2\,\text{CH}_3-\text{COOH} \xrightarrow[\Delta]{\text{P}_2\text{O}_5} \mathbf{\text{CH}_3-\text{CO}-\text{O}-\text{CO}-\text{CH}_3}\text{ (anidrido acético)} + \text{H}_2\text{O}$$
   * Ácidos dicarboxílicos vizinhos (como o ácido ftálico) sofrem desidratação intramolecular com fechamento de anel gerando anidrido ftálico cíclico estável.
2. **Desidratação Térmica de Sais de Amônio (Síntese de Amidas e Nitrilas):**
   * O aquecimento contínuo de sais de amônio de ácidos carboxílicos elimina sucessivamente duas moléculas de água:
   $$\text{CH}_3-\text{COO}^-\text{NH}_4^+ \xrightarrow[-\text{H}_2\text{O}]{\Delta} \mathbf{\text{CH}_3-\text{CO}-\text{NH}_2}\text{ (etanamida)} \xrightarrow[-\text{H}_2\text{O}]{\Delta, \text{P}_2\text{O}_5} \mathbf{\text{CH}_3-\text{C}\equiv\text{N}}\text{ (etanonitrila)}$$
3. **Eliminações 1,3 (Fechamento de Anéis Cíclicos):**
   * Quando os átomos eliminados encontram-se separados por um carbono intermediário (posições 1 e 3), a perda dos substituintes força a união dos carbonos terminais, gerando um **anel cíclico de ciclano**:
   $$\text{CH}_2\text{Cl}-\text{CH}_2-\text{CH}_2\text{Cl} + \text{Zn}^0 \xrightarrow{\Delta} \mathbf{\text{Ciclopropano}}\text{ (anel triangular)} + \text{ZnCl}_2$$

---

## Exemplos (Na Prática)

### Exemplo 1: Aplicação da Regra de Saytzeff na Desidratação de Álcool
Preveja os produtos orgânicos isoméricos formados na desidratação intramolecular do butan-2-ol aquecido a $170\,^\circ\text{C}$ com ácido sulfúrico concentrado, indicando o produto principal majoritário e o minoritário.

*Resolução Passo a Passo:*
1. **Fórmula Estrutural do Substrato:**
   O butan-2-ol apresenta a estrutura:
   $$\text{C}_1\text{H}_3-\text{C}_2\text{H(OH)}-\text{C}_3\text{H}_2-\text{C}_4\text{H}_3$$
2. **Identificação dos Carbonos $\beta$ Vizinhos:**
   * A hidroxila está ancorada no carbono 2.
   * O carbono vizinho da esquerda é o $\text{C}_1$ (carbono primário com 3 hidrogênios).
   * O carbono vizinho da direita é o $\text{C}_3$ (carbono secundário com 2 hidrogênios).
3. **Aplicação da Regra de Saytzeff:**
   * A eliminação de hidrogênio ocorre preferencialmente do carbono vizinho menos hidrogenado (carbono 3).
   * A saída da hidroxila de $\text{C}_2$ e do hidrogênio de $\text{C}_3$ consolida uma ligação dupla entre os carbonos 2 e 3:
     $$\mathbf{\text{CH}_3-\text{CH}=\text{CH}-\text{CH}_3}\text{ (but-2-eno, produto principal majoritário, }\approx 85\%)$$
   * A saída da hidroxila de $\text{C}_2$ e do hidrogênio de $\text{C}_1$ gera o alceno terminal:
     $$\mathbf{\text{CH}_2=\text{CH}-\text{CH}_2-\text{CH}_3}\text{ (but-1-eno, produto secundário minoritário, }\approx 15\%)$$
4. **Refinamento Estereoquímico:**
   Como o but-2-eno admite isomeria geométrica cis-trans, o isômero ***trans*-but-2-eno** (mais simétrico e estável) forma-se em maior quantidade que o *cis*-but-2-eno.

### Exemplo 2: Discriminação Operacional por Temperatura na Desidratação do Etanol
Um operador petroquímico dispõe de etanol e ácido sulfúrico concentrado. Como obter etoxietano (éter dietílico) e como obter eteno (gás etileno) controlando as variáveis operacionais?

*Resolução Passo a Passo:*
1. **Para Obter Éter Dietílico (Desidratação Intermolecular):**
   * Deve-se manter o meio reacional com excesso estequiométrico de etanol em relação ao ácido sulfúrico e calibrar a temperatura rigorosamente a **$140\,^\circ\text{C}$**:
   $$2\,\text{C}_2\text{H}_5\text{OH} \xrightarrow[\approx 140\,^\circ\text{C}]{\text{H}_2\text{SO}_4} \mathbf{\text{C}_2\text{H}_5-\text{O}-\text{C}_2\text{H}_5} + \text{H}_2\text{O}$$
2. **Para Obter Gás Eteno (Desidratação Intramolecular):**
   * Deve-se empregar excesso de ácido sulfúrico concentrado e aquecer a mistura vigorosamente a **$170\,^\circ\text{C}$ ou $180\,^\circ\text{C}$**:
   $$\text{C}_2\text{H}_5\text{OH} \xrightarrow[\approx 170\,^\circ\text{C}]{\text{H}_2\text{SO}_4} \mathbf{\text{CH}_2=\text{CH}_2}\uparrow + \text{H}_2\text{O}$$

---

## Erros Comuns

| Erro Frequente | Causa do Erro | Como Evitar Corretamente |
| :--- | :--- | :--- |
| Inverter as temperaturas de desidratação do etanol ($140\,^\circ\text{C}$ e $170\,^\circ\text{C}$). | Confundir qual processo exige maior aporte de energia térmica. | A desidratação intramolecular rompe ligações na mesma molécula e exige **maior energia ($170\,^\circ\text{C} \to$ alceno)**. A condensação intermolecular ocorre a **temperatura mais branda ($140\,^\circ\text{C} \to$ éter)**. |
| Supor que o $\text{KOH}$ aquoso promove eliminação em haletos de alquila. | Desconsiderar a natureza do solvente na competição $S_N$ vs $E$. | Meio **aquoso** favorece **Substituição ($S_N \to$ álcool)**. Apenas meio **alcoólico a quente** favorece **Eliminação ($E \to$ alceno)**. |
| Arrancar o hidrogênio do carbono mais hidrogenado na eliminação. | Confundir a Regra de Saytzeff com a Regra de Markovnikov. | Markovnikov é para **ADIÇÃO** ($\text{H}$ vai para o carbono MAIS hidrogenado). Saytzeff é para **ELIMINAÇÃO** ($\text{H}$ sai do carbono MENOS hidrogenado). |
| Achar que o metanol ($\text{CH}_3\text{OH}$) sofre desidratação intramolecular. | Não verificar a conectividade estrutural mínima necessária. | O metanol possui apenas um átomo de carbono. Para formar alceno intramolecular ($\text{C}=\text{C}$), são necessários **no mínimo dois carbonos**. Metanol só sofre desidratação intermolecular ($\to$ éter dimetílico). |

---

## Conexões Interdisciplinares

### Bioquímica Metabólica: A Desidratação no Ciclo de Krebs
No ciclo do ácido cítrico (Ciclo de Krebs) mitocondrial, a etapa sequencial entre o citrato e o isocitrato processa-se através de reações sucessivas de eliminação e adição catalisadas pela enzima estereoespecífica aconitase. Primeiramente, a aconitase promove a **eliminação intramolecular de água** do citrato (desidratação), gerando o intermediário insaturado *cis*-aconitato (ligação dupla $\text{C}=\text{C}$). Em seguida, a mesma enzima promove a hidratação seletiva dessa dupla em orientação espacial invertida, sintetizando o D-isocitrato com uma hidroxila secundária passível de ser oxidada a $\alpha$-cetoglutarato com geração do carreador energético $\text{NADH}$.

### Química Verde e Bioplásticos: O Polietileno Verde da Cana-de-Açúcar
A tecnologia pioneira do "Polietileno Verde" (PE verde), desenvolvida industrialmente no Brasil pela petroquímica Braskem, baseia-se na **desidratação intramolecular em larga escala do bioetanol**. O etanol oriundo da fermentação biológica da cana-de-açúcar é vaporizado e conduzido através de reatores de leito fluidizado a $300\,^\circ\text{C}$ contendo catalisadores sólidos de alumina modificada. A desidratação quantitativa converte o biocombustível em gás eteno puro de fonte renovável ($\text{CH}_3\text{CH}_2\text{OH} \to \text{CH}_2=\text{CH}_2 + \text{H}_2\text{O}$), que é polimerizado em plásticos de polietileno indistinguíveis dos fósseis, com o benefício ecológico de capturar cerca de 3 toneladas de $\text{CO}_2$ atmosférico fixado pela fotossíntese para cada tonelada de plástico manufaturado.

### Engenharia Química e Combustíveis: A Síntese do Éter Metil-Terc-Butílico (MTBE)
O MTBE, aditivo oxigenado que elevou a octanagem das gasolinas mundiais, requer como matéria-prima o alceno ramificado **isobuteno (2-metilpropeno)**. Em refinarias petroquímicas, o isobuteno é obtido em volumes maciços através da **desidratação catalítica a quente do *terc*-butanol** ($(\text{CH}_3)_3\text{C}-\text{OH} \xrightarrow{\Delta, \text{H}^+} (\text{CH}_3)_2\text{C}=\text{CH}_2 + \text{H}_2\text{O}$). Como o substrato é um álcool terciário, sua desidratação ocorre com facilidade incomum mesmo sob baixas concentrações ácidas, otimizando o balanço térmico das plantas industriais.

---

## Resumo para Revisão
* **Reações de Eliminação:** Processo inverso da adição; ejeta dois átomos ou grupos ($\text{AB}$) convertendo ligações simples $\sigma$ em ligações insaturadas $\pi$ ($\text{C}=\text{C}, \text{C}\equiv\text{C}$) ou ciclos. Entropicamente favorecidas pelo calor.
* **Desidro-halogenação:** $\text{Haleto} + \text{KOH alcoólico a quente} \to \textbf{Alceno} + \text{KX} + \text{H}_2\text{O}$.
* **Competição $S_N$ vs $E$:** $\text{KOH}$ aquoso a frio favorece **Substituição (álcool)**; $\text{KOH}$ alcoólico a quente favorece **Eliminação (alceno)**.
* **Regra de Saytzeff (Zaitsev):** Na eliminação de haletos e álcoois, o hidrogênio sai preferencialmente do **carbono vizinho MENOS hidrogenado**, gerando o **alceno mais substituído e termodinamicamente mais estável**.
* **Desidratação de Álcoois com $\text{H}_2\text{SO}_4$:**
  * **Intramolecular ($170\,^\circ\text{C}$ a $180\,^\circ\text{C}$):** Gera **ALCENO**. Facilidade: $\text{Terciário} > \text{Secundário} > \text{Primário}$. Metanol não sofre.
  * **Intermolecular ($140\,^\circ\text{C}$):** Condensa 2 moléculas gerando **ÉTER** (síntese do éter dietílico).
* **Eliminação de Di-haletos com Zinco ($\text{Zn}^0$):** Di-haletos vicinais geram alcenos; di-haletos 1,3 geram anéis de ciclanos (ciclopropano).

---

## Referências
* BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**. Área de Ciências da Natureza e suas Tecnologias no Ensino Médio: Habilidades EM13CNT101, EM13CNT302 e EM13CNT307. Brasília: MEC, 2018.
* FELTRE, Ricardo. **Química: Química Orgânica**. 6. ed. São Paulo: Moderna, 2004. v. 3.
* ATKINS, Peter; JONES, Loretta; LAVERMAN, Leroy. **Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente**. 7. ed. Porto Alegre: Bookman, 2018.
* SOLOMONS, T. W. Graham; FRYHLE, Craig B.; SNYDER, Scott A. **Química Orgânica**. 12. ed. Rio de Janeiro: LTC, 2018. v. 1.
* VOLLHARDT, K. Peter C.; SCHORE, Neil E. **Química Orgânica: Estrutura e Função**. 6. ed. Porto Alegre: Bookman, 2013.

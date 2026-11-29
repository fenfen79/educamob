---
série: "3ª Série"
disciplina: "Química"
unidade_temática: "Reações Orgânicas"
objeto_de_conhecimento: "Adições em Dienos Conjugados, Reatividade dos Ciclanos e Adição Nucleofílica à Carbonila"
habilidades: "EM13CNT101, EM13CNT302, EM13CNT307"
pré-requisitos: "Alcadienos, Ciclanos e Compostos Carbonilados (qui3-c02-obj2-alcenos-alcadienos-alcinos.md, qui3-c03-obj2-aldeidos-e-cetonas.md)"
nível_dificuldade: "Avançado"
tempo_estimado_de_leitura: "35 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Adição 1,2 e 1,4", "Dienos Conjugados", "Abertura de Anel em Ciclanos", "Teoria de Baeyer", "Adição ao Benzeno e BHC", "Adição Nucleofílica", "Cianidrinas", "Reagentes de Grignard"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); FELTRE, Ricardo. Química: Química Orgânica (Volume 3). Moderna, 2004; ATKINS, Peter; JONES, Loretta. Princípios de Química. Bookman, 2018; SOLOMONS, T. W. Graham; FRYHLE, Craig B. Química Orgânica. LTC, 2012; BRUICE, Paula Y. Química Orgânica. Pearson, 2006."
---

# Adições em Dienos Conjugados, Reatividade dos Ciclanos e Adição Nucleofílica à Carbonila

## Conceitos

### 1. Reações de Adição em Alcadienos Conjugados (Adição 1,2 vs Adição 1,4)
Nos **alcadienos conjugados** (como o buta-1,3-dieno, $\text{CH}_2=\text{CH}-\text{CH}=\text{CH}_2$), as duas duplas ligações encontram-se alternadas por uma ligação simples, viabilizando a sobreposição paralela contínua dos quatro orbitais atômicos $p$. 

Quando um dieno conjugado reage com **1 mol de reagente eletrofílico** ($\text{HBr}, \text{Br}_2$), a adição não se limita ao ataque convencional a uma das duplas isoladas. Surgem dois produtos isoméricos concorrentes decorrentes da ressonância do intermediário:
1. **Adição 1,2 (Adição Normal Direta):**
   * O eletrófilo e o nucleófilo adicionam-se aos carbonos 1 e 2 contíguos da cadeia:
   $$\text{CH}_2=\text{CH}-\text{CH}=\text{CH}_2 + \text{HBr} \to \mathbf{\text{CH}_3-\text{CH(Br)}-\text{CH}=\text{CH}_2}\text{ (3-bromobut-1-eno)}$$
2. **Adição 1,4 (Adição Conjugada com Migração de Dupla):**
   * O eletrófilo adiciona-se ao carbono terminal 1 e o nucleófilo adiciona-se ao outro carbono terminal 4, ocorrendo o **deslocamento concomitante da ligação dupla remanescente para o centro da molécula (entre os carbonos 2 e 3)**:
   $$\text{CH}_2=\text{CH}-\text{CH}=\text{CH}_2 + \text{HBr} \to \mathbf{\text{CH}_3-\text{CH}=\text{CH}-\text{CH}_2\text{Br}}\text{ (1-bromobut-2-eno)}$$

#### Controle Cinético vs Controle Termodinâmico
O destino da reação é governado de modo elegante pela **temperatura reacional**:
* **A Baixas Temperaturas ($-80\,^\circ\text{C}$ — Controle Cinético):**
  * O produto preponderante é o **aduto 1,2 ($\approx 80\%$)**.
  * A baixa temperatura não fornece energia suficiente para vencer barreiras de transição elevadas. O ataque do nucleófilo ao carbono 2 ocorre mais rápido simplesmente por **proximidade espacial imediata** do carbocátion recém-formado no carbono 2 ("efeito de vizinhança"). O produto cinético é aquele formado com **menor energia de ativação**, independentemente de sua estabilidade final.
* **A Altas Temperaturas ($+40\,^\circ\text{C}$ — Controle Termodinâmico):**
  * O produto preponderante reverte-se para o **aduto 1,4 ($\approx 80\%$)**.
  * Em temperaturas mais elevadas, as moléculas possuem energia cinética suficiente para equilibrar-se reversivelmente entre os dois intermediários. O aduto 1,4 é um alceno **dissubstituído interno** ($\text{R}-\text{CH}=\text{CH}-\text{R}$), o qual é termodinamicamente mais estável que o aduto 1,2 (que é um alceno monossubstituído terminal). O produto termodinâmico é o de **menor energia livre global final**.

---

### 2. Reatividade dos Ciclanos Conforme a Teoria das Tensões de Baeyer
A reatividade dos hidrocarbonetos cíclicos saturados (ciclanos) correlaciona-se diretamente com o desvio angular imposto aos orbitais híbridos $sp^3$ pela geometria do anel:
1. **Ciclopropano (Ângulos internos de $60^\circ$) e Ciclobutano (Ângulos de $90^\circ$):**
   * Apresentam colossal **tensão angular de anel** decorrente da compressão forçada dos ângulos ideais tetraédricos de $109^\circ 28'$.
   * Comportam-se como alcenos atípicos: **sofrem facilmente reações de adição com quebra e abertura irreversível do anel cíclico**:
     * Com hidrogênio gasoso:
     $$\text{Ciclopropano} + \text{H}_{2(g)} \xrightarrow[\approx 80\,^\circ\text{C}]{\text{Ni}} \mathbf{\text{CH}_3-\text{CH}_2-\text{CH}_3}\text{ (propano acíclico)}$$
     $$\text{Ciclobutano} + \text{H}_{2(g)} \xrightarrow[\approx 200\,^\circ\text{C}]{\text{Ni}} \mathbf{\text{CH}_3-\text{CH}_2-\text{CH}_2-\text{CH}_3}\text{ (butano acíclico)}$$
     * Com halogênios ($\text{Br}_2$ e $\text{Cl}_2$): O ciclopropano reage no escuro quebrando o anel e formando o **1,3-dibromopropano** acíclico aberto.
2. **Ciclopentano ($108^\circ$) e Ciclo-hexano (Conformação em cadeira a $109^\circ 28'$):**
   * Possuem tensão angular praticamente nula. Os anéis são extremamente estáveis e resistentes à clivagem.
   * **NÃO sofrem reações de adição com abertura de anel** sob condições normais de bancada.
   * Reagem de forma idêntica aos alcanos acíclicos convencionais: sofrem reações de **substituição com preservação total do anel fechado** (ex: bromação do ciclo-hexano sob luz $UV$ formando bromociclo-hexano e $\text{HBr}$).

#### Adições Drásticas ao Benzeno: Ciclo-hexano e o Inseticida BHC
Sob condições ordinárias, o benzeno resiste com tenacidade à adição para preservar sua estabilidade de ressonância. No entanto, sob condições termodinâmicas extremas, o anel aromático pode ser forçado a sofrer adições totais:
* **Hidrogenação Total:** Benzeno reage com 3 mols de $\text{H}_2$ sob pressões industriais elevadas ($> 150\,\text{atm}$) e $200\,^\circ\text{C}$ sobre catalisador de níquel, convertendo-se em ciclo-hexano ($\text{C}_6\text{H}_{12}$).
* **Cloração Total Fotoquímica (Síntese do BHC):** Sob irradiação ultravioleta intensa prolongada e refluxo de cloro gasoso na ausência de ácidos de Lewis, o benzeno adiciona 3 mols de $\text{Cl}_2$, rompendo as três duplas de ressonância e gerando o **1,2,3,4,5,6-hexaclorociclo-hexano ($\text{C}_6\text{H}_6\text{Cl}_6$)**, comercializado historicamente como o potente inseticida organoclorado **BHC** (ou lindano), altamente bioacumulativo e hoje banido internacionalmente.

---

### 3. Mecanismo de Adição Nucleofílica à Carbonila ($\text{C}=\text{O}$)
Diferentemente das duplas ligações carbono-carbono apolares dos alcenos (que atraem eletrófilos), o grupo **carbonila** de aldeídos e cetonas possui uma ligação dupla fortemente polarizada:
$$\overset{\delta+}{\text{C}}=\overset{\delta-}{\text{O}}$$
O átomo de oxigênio retém a densidade eletrônica, deixando o **átomo de carbono carbonílico fortemente eletrofílico (deficiente em elétrons)** e com geometria planar trigonal ($sp^2$). Consequentemente, o mecanismo fundamental de adição a aldeídos e cetonas é a **Adição Nucleofílica ($A_N$)**:
1. O reagente **nucleófilo ($\text{Nu}^-$)** ataca o carbono carbonílico eletrofílico perpendicularmente ao plano molecular.
2. O par de elétrons da ligação $\pi$ desloca-se integralmente para o átomo de oxigênio, formando um **intermediário alcóxido tetraédrico ($sp^3$)**.
3. O oxigênio alcóxido captura um próton $\text{H}^+$ do meio, consolidando o produto de adição.

*Reatividade Relativa:* Aldeídos são muito mais reativos à adição nucleofílica do que as cetonas:
$$\mathbf{\text{Formaldeído } (\text{HCHO}) > \text{Demais Aldeídos } (\text{RCHO}) > \text{Cetonas } (\text{RCOR}')}$$
Isso decorre de fatores eletrônicos (grupos alquila empurram elétrons por efeito $+I$, reduzindo a carga positiva da carbonila nas cetonas) e estéricos (cetonas possuem dois grupos volumosos bloqueando o acesso do nucleófilo).

---

### 4. Principais Adições Nucleofílicas em Compostos Carbonilados
1. **Adição de Cianeto de Hidrogênio ($\text{HCN}$ — Síntese de Cianidrinas):**
   Reação catalisada por base ($\text{CN}^-$ livre). O cianeto ataca a carbonila formando uma **cianidrina (hidroxinitrila)**:
   $$\text{CH}_3-\text{CHO} + \text{HCN} \to \mathbf{\text{CH}_3-\text{CH(OH)}-\text{C}\equiv\text{N}}\text{ (2-hidroxipropanonitrila)}$$
   As cianidrinas são intermediários cruciais para a síntese biológica de $\alpha$-aminoácidos (Síntese de Strecker) e de $\alpha$-hidroxiácidos (como o ácido lático por hidrólise).
2. **Adição de Bissulfito de Sódio ($\text{NaHSO}_3$):**
   O ânion bissulfito ($\text{HSO}_3^-$) adiciona-se reversivelmente a aldeídos e metilcetonas, gerando **compostos de adição bissulfíticos cristalinos insolúveis**. Essa reação é empregada na indústria para separar e purificar aldeídos de misturas complexas, pois o aquecimento posterior com ácido regenera o aldeído puro.
3. **Redução e Hidrogenação de Carbonilas:**
   Adição de hidreto catalisada por redutores complexos como o hidreto de lítio e alumínio ($\text{LiAlH}_4$) ou boroidreto de sódio ($\text{NaBH}_4$):
   * Aldeídos reduzem-se a **álcoois primários**: $\text{R}-\text{CHO} + 2\,[\text{H}] \to \mathbf{\text{R}-\text{CH}_2-\text{OH}}$.
   * Cetonas reduzem-se a **álcoois secundários**: $\text{R}-\text{CO}-\text{R}' + 2\,[\text{H}] \to \mathbf{\text{R}-\text{CH(OH)}-\text{R}'}$.
4. **Adição de Reagentes de Grignard ($\text{R}-\text{Mg}X$):**
   O carbânion nucleofílico $\text{R}^{\delta-}$ ataca a carbonila, gerando, após hidrólise ácida final:
   * Com Metanal ($\text{HCHO}$): produz **Álcool Primário** com aumento de um carbono.
   * Com outros Aldeídos ($\text{R}'\text{CHO}$): produz **Álcool Secundário**.
   * Com Cetonas ($\text{R}'\text{CO}\text{R}''$): produz **Álcool Terciário** com cadeia ramificada.

---

## Exemplos (Na Prática)

### Exemplo 1: Adição 1,2 vs 1,4 em Dieno Conjugado
Considere a adição de 1 mol de bromo molecular ($\text{Br}_2$) ao buta-1,3-dieno a duas temperaturas distintas:
a) A $-80\,^\circ\text{C}$ (controle cinético).
b) A $+40\,^\circ\text{C}$ (controle termodinâmico).
Identifique os nomes IUPAC e estruturas dos produtos predominantes em cada condição.

*Resolução Passo a Passo:*
1. **Estrutura do Dieno:** $\text{CH}_2=\text{CH}-\text{CH}=\text{CH}_2$.
2. **Ataque a $-80\,^\circ\text{C}$ (Controle Cinético):**
   * A baixa temperatura favorece o produto formado mais rapidamente por proximidade de ataque ao carbono 2 adjacente.
   * Ocorre a **Adição 1,2**. O bromo entra nos carbonos 1 e 2, preservando intacta a ligação dupla entre os carbonos 3 e 4.
   * Produto predominante: $\text{CH}_2\text{Br}-\text{CH(Br)}-\text{CH}=\text{CH}_2$ $\to$ **3,4-dibromobut-1-eno**.
3. **Ataque a $+40\,^\circ\text{C}$ (Controle Termodinâmico):**
   * A alta temperatura possibilita o rearranjo por ressonância para o produto termodinamicamente mais estável.
   * Ocorre a **Adição 1,4**. Os dois átomos de bromo ligam-se aos carbonos terminais 1 e 4, e a dupla ligação desloca-se para o centro (carbonos 2 e 3).
   * Produto predominante: $\text{CH}_2\text{Br}-\text{CH}=\text{CH}-\text{CH}_2\text{Br}$ $\to$ **1,4-dibromobut-2-eno**.

### Exemplo 2: Síntese de Álcoois via Reagente de Grignard
Deseja-se sintetizar o 2-metilbutan-2-ol utilizando propanona como composto carbonilado de partida. Qual reagente de Grignard e quais etapas operacionais devem ser empregados?

*Resolução Passo a Passo:*
1. **Estrutura do Produto Alvo:**
   O 2-metilbutan-2-ol é um álcool terciário:
   $$\text{CH}_3-\text{C}(\text{CH}_3)(\text{OH})-\text{CH}_2-\text{CH}_3$$
2. **Análise Retrossintética:**
   * O substrato fornecido é a propanona: $\text{CH}_3-\text{C}(=\text{O})-\text{CH}_3$ (contém a carbonila central e dois grupos metil).
   * Para chegar ao 2-metilbutan-2-ol, falta introduzir um grupo **etil ($-\text{CH}_2-\text{CH}_3$)** no carbono central.
3. **Seleção do Reagente de Grignard:**
   Deve-se selecionar um haleto de etilmagnésio, como o **brometo de etilmagnésio ($\text{CH}_3\text{CH}_2\text{MgBr}$)**.
4. **Mecanismo Operacional:**
   * Etapa 1: Em meio de éter anidro, o carbono nucleofílico do grupo etil ataca o carbono carbonílico da propanona, formando o intermediário alcóxido de bromo-magnésio:
   $$\text{CH}_3-\text{CO}-\text{CH}_3 + \text{CH}_3\text{CH}_2\text{MgBr} \to \text{CH}_3-\text{C}(\text{CH}_3)(\text{OMgBr})-\text{CH}_2\text{CH}_3$$
   * Etapa 2: Adiciona-se água e traços de ácido para hidrolisar o intermediário, liberando o **2-metilbutan-2-ol** puro e precipitado básico de magnésio:
   $$\text{CH}_3-\text{C}(\text{CH}_3)(\text{OMgBr})-\text{CH}_2\text{CH}_3 + \text{H}_2\text{O} \to \mathbf{\text{CH}_3-\text{C}(\text{CH}_3)(\text{OH})-\text{CH}_2\text{CH}_3} + \text{Mg(OH)Br}$$

---

## Erros Comuns

| Erro Frequente | Causa do Erro | Como Evitar Corretamente |
| :--- | :--- | :--- |
| Supor que o ciclopentano abre o anel ao reagir com bromo como o ciclopropano. | Generalizar a reatividade de anéis pequenos para todos os ciclanos. | Ciclopentano e ciclo-hexano possuem ângulos próximos do tetraédrico ($108^\circ$ e $109^\circ 28'$); **não sofrem abertura de anel**. Eles reagem por **substituição** com preservação do ciclo. |
| Achar que a adição à carbonila ($\text{C}=\text{O}$) é eletrofílica como nos alcenos. | Não atentar para a inversão de polaridade da dupla com oxigênio. | O carbono carbonílico é deficiente em elétrons ($\text{C}^{\delta+}$). Ele sofre **Adição NUCLEOFÍLICA** (atacado por espécies ricas em elétrons). |
| Esquecer de deslocar a dupla ligação para os carbonos 2 e 3 na Adição 1,4 de dienos. | Adicionar nos carbonos 1 e 4 mantendo as duplas originais nos carbonos 1 e 3. | Na adição 1,4, os elétrons $\pi$ rearranjam-se obrigatoriamente por ressonância; **a dupla restante fica compulsoriamente centralizada entre os carbonos 2 e 3**. |
| Achar que reagente de Grignard com qualquer aldeído forma álcool primário. | Generalizar o resultado exclusivo do formaldeído. | Apenas o **metanal (formaldeído)** gera álcool primário. Qualquer outro aldeído gera **álcool secundário**, e cetonas geram **álcoois terciários**. |

---

## Conexões Interdisciplinares

### Biologia Molecular e Defesa Química Vegetal: O Mecanismo da Mandioca-Brava
A mandioca-brava (*Manihot esculenta*) armazena em seus vacúolos celulares o glicosídeo cianogênico linamarina. Quando as células vegetais são trituradas por mastigação de herbívoros ou no processamento agroindustrial da farinha, a enzima linamarase hidrolisa a molécula liberando a **cianidrina da propanona (acetona-cianidrina)**. Em seguida, a enzima hidroxinitrila liase cliva espontaneamente a cianidrina pela reação inversa da adição nucleofílica, desprendendo gás cianídrico volátil ($\text{HCN}$) e acetona. Esse sofisticado mecanismo de defesa química letal é neutralizado na culinária tradicional indígena pela torrefação e cozimento prolongado da massa de mandioca, que expulsa o $\text{HCN}$ volátil antes do consumo humano seguro.

### História Ambiental e Toxicologia: O Caso do Agrotóxico Lindano (BHC)
O 1,2,3,4,5,6-hexaclorociclo-hexano ($\text{C}_6\text{H}_6\text{Cl}_6$), produzido pela adição extrema de cloro ao benzeno, existe sob a forma de oito estereoisômeros conformacionais distintos. Apenas o isômero $\gamma$ (gama), conhecido como **lindano**, possui potente ação inseticida contra pragas agrícolas ao atuar como antagonista alostérico de receptores GABA neuronais em insetos. Contudo, a estabilidade e lipofilicidade das moléculas de BHC levaram à sua persistência durante décadas em sedimentos fluviais e à bioacumulação na gordura do gado leiteiro, sendo classificado na Convenção de Estocolmo como Poluente Orgânico Persistente (POP) e banido mundialmente por suas propriedades neurotóxicas e carcinogênicas.

### Engenharia Química e Polímeros: Os Elastômeros Butílicos e a Adição 1,4
Na fabricação de pneus de alta performance e revestimentos internos de bolas esportivas de retenção hermética de ar, utiliza-se a **borracha butílica**. Trata-se de um copolímero produzido pela polimerização catiônica cruzada de isobuteno com pequenas frações (cerca de 2%) de isopreno (2-metilbuta-1,3-dieno). O isopreno incorpora-se à cadeia prioritariamente através do mecanismo de **adição 1,4**, inserindo ligações duplas internas que viabilizam a vulcanização controlada com enxofre sem comprometer a densidade compacta impermeável a gases típica do polímero saturado.

---

## Resumo para Revisão
* **Dienos Conjugados ($\text{C}=\text{C}-\text{C}=\text{C}$):**
  * **Adição 1,2:** Eletrófilo e nucleófilo entram nos carbonos contíguos 1 e 2. Favorecida sob **controle cinético (baixas temperaturas, $-80\,^\circ\text{C}$)**.
  * **Adição 1,4:** Eletrófilo no carbono 1, nucleófilo no carbono 4 e **dupla desloca-se para o centro (carbonos 2-3)**. Favorecida sob **controle termodinâmico (altas temperaturas, $+40\,^\circ\text{C}$)**.
* **Ciclanos e Teoria de Baeyer:**
  * Anéis tensionados (ciclopropano e ciclobutano): reagem por **adição com abertura de anel**.
  * Anéis livres de tensão (ciclopentano e ciclo-hexano): reagem por **substituição com preservação do ciclo**.
  * Benzeno sob condições drásticas: adiciona $3\,\text{H}_2 \to \text{ciclo-hexano}$ e $3\,\text{Cl}_2 \xrightarrow{UV} \textbf{BHC (lindano)}$.
* **Adição Nucleofílica à Carbonila ($\text{C}=\text{O}$):** Carbono carbonílico polarizado ($\text{C}^{\delta+}$) sofre ataque de nucleófilos. Aldeídos são mais reativos que cetonas.
* **Cianidrinas:** Formadas pela adição de $\text{HCN}$ ($\text{R}-\text{CH(OH)}-\text{CN}$).
* **Compostos de Grignard ($\text{R}-\text{Mg}X$):**
  * Metanal $\to$ Álcool Primário.
  * Outros Aldeídos $\to$ Álcool Secundário.
  * Cetonas $\to$ Álcool Terciário.

---

## Referências
* BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**. Área de Ciências da Natureza e suas Tecnologias no Ensino Médio: Habilidades EM13CNT101, EM13CNT302 e EM13CNT307. Brasília: MEC, 2018.
* FELTRE, Ricardo. **Química: Química Orgânica**. 6. ed. São Paulo: Moderna, 2004. v. 3.
* ATKINS, Peter; JONES, Loretta; LAVERMAN, Leroy. **Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente**. 7. ed. Porto Alegre: Bookman, 2018.
* SOLOMONS, T. W. Graham; FRYHLE, Craig B.; SNYDER, Scott A. **Química Orgânica**. 12. ed. Rio de Janeiro: LTC, 2018. v. 1.
* BRUICE, Paula Yurkanis. **Química Orgânica**. 4. ed. São Paulo: Pearson Prentice Hall, 2006. v. 1.

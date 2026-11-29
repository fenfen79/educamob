---
série: "3ª Série"
disciplina: "Química"
unidade_temática: "Outras Reações Orgânicas"
objeto_de_conhecimento: "Sínteses Orgânicas: Aumento de Cadeia, Reagentes de Grignard e Cicloadição de Diels-Alder"
habilidades: "EM13CNT101, EM13CNT104, EM13CNT302"
pré-requisitos: "Haletos Orgânicos, Reagentes de Grignard e Alcadienos (qui3-c02-obj2-alcenos-alcadienos-alcinos.md, qui3-c06-obj1-haletos-sulfurados-organometalicos.md)"
nível_dificuldade: "Avançado"
tempo_estimado_de_leitura: "35 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Sínteses Orgânicas", "Síntese de Wurtz", "Síntese de Wurtz-Fittig", "Síntese de Williamson", "Reagentes de Grignard", "Cicloadição de Diels-Alder", "Alquilação de Hofmann", "Sais de Diazônio"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); FELTRE, Ricardo. Química: Química Orgânica (Volume 3). Moderna, 2004; ATKINS, Peter; JONES, Loretta. Princípios de Química. Bookman, 2018; SOLOMONS, T. W. Graham; FRYHLE, Craig B. Química Orgânica. LTC, 2012; VOLLHARDT, K. Peter C.; SCHORE, Neil E. Química Orgânica: Estrutura e Função. Bookman, 2013."
---

# Sínteses Orgânicas: Aumento de Cadeia, Reagentes de Grignard e Cicloadição de Diels-Alder

## Conceitos

### 1. A Lógica da Síntese Orgânica e Reações de Acoplamento Carbono-Carbono
A síntese orgânica moderna visa à construção planejada de moléculas complexas de elevado valor agregado (como fármacos oncológicos, pesticidas estereoespecíficos e materiais nanoestruturados) a partir de precursores químicos elementares e baratos de baixo peso molecular. O maior desafio metodológico reside na formação de novas **ligações covalentes carbono-carbono ($\text{C}-\text{C}$)**, o que exige a união orientada de um centro de carbono eletrofílico com um centro de carbono nucleofílico.

---

### 2. Reações Clássicas de Aumento de Cadeia Carbônica

#### A) A Síntese de Wurtz (Acoplamento de Alcanos Simétricos)
Desenvolvida em 1855 pelo químico francês Charles Adolphe Wurtz, consiste no aquecimento de haletos de alquila com **sódio metálico elementar ($\text{Na}^0$)** em solvente éter etílico seco anidro:
$$2\,\text{R}-X + 2\,\text{Na}^0 \xrightarrow[\text{éter seco}]{\Delta} \mathbf{\text{R}-\text{R}}\text{ (alcano simétrico com o dobro de carbonos)} + 2\,\text{Na}X$$
*Mecanismo Operacional:* O sódio transfere um elétron para o haleto gerando um radical alquila livre ($\text{R}^\bullet$), ou transfere dois elétrons formando um composto organossódico intermediário fortemente carbaniônico ($\text{R}^-\text{Na}^+$), que ataca uma segunda molécula de haleto via substituição nucleofílica ($S_N2$).
*Limitação Metodológica:* A reação de Wurtz é **excelente apenas para síntese de alcanos perfeitamente simétricos** a partir de um único tipo de haleto (ex: dois iodometanos gerando etano). Se for utilizada uma mistura de dois haletos distintos ($\text{R}_1-X$ e $\text{R}_2-X$), o acoplamento radicalar estatístico gera uma **mistura complexa inseparável de três alcanos diferentes** ($\text{R}_1-\text{R}_1$, $\text{R}_1-\text{R}_2$ e $\text{R}_2-\text{R}_2$).

#### B) A Síntese de Wurtz-Fittig (Alquilação de Aromáticos)
Modificação desenvolvida por Rudolph Fittig em 1864 para estender a reação de Wurtz ao acoplamento entre um **haleto de arila** e um **haleto de alquila**:
$$\text{C}_6\text{H}_5-\text{Br} + \text{CH}_3-\text{Br} + 2\,\text{Na}^0 \xrightarrow{\text{éter}} \mathbf{\text{C}_6\text{H}_5-\text{CH}_3}\text{ (tolueno)} + 2\,\text{NaBr}$$

#### C) Acoplamento com Acetiletos Metálicos (Alquilação de Alcinos)
Como os alcinos terminais ($\text{R}-\text{C}\equiv\text{C}-\text{H}$) possuem hidrogênio ácido ($\text{p}K_a \approx 25$), o tratamento com amideto de sódio ($\text{NaNH}_2$) em amônia líquida gera o poderoso carbânion nucleófilo **acetileto de sódio ($\text{R}-\text{C}\equiv\text{C}^-\text{Na}^+$)**.
* O acetileto ataca um haleto de alquila primário ($\text{R}'-X$) via mecanismo $S_N2$, aumentando a cadeia carbônica com introdução precisa de uma tripla ligação interna:
$$\text{R}-\text{C}\equiv\text{C}^-\text{Na}^+ + \text{R}'-X \to \mathbf{\text{R}-\text{C}\equiv\text{C}-\text{R}'}\text{ (alcino de cadeia alongada)} + \text{Na}X$$

#### D) A Síntese de Williamson (Preparação de Éteres Assimétricos)
Acoplamento nucleofílico entre um alcóxido de sódio ($\text{R}-\text{O}^-\text{Na}^+$) e um haleto de alquila primário desimpedido ($\text{R}'-X$), gerando ligações carbono-oxigênio-carbono com alto rendimento:
$$\text{R}-\text{O}^-\text{Na}^+ + \text{R}'-X \to \mathbf{\text{R}-\text{O}-\text{R}'}\text{ (éter)} + \text{Na}X$$

---

### 3. A Versatilidade dos Reagentes de Grignard em Sínteses Orgânicas
Os compostos organomagnésios de Grignard ($\text{R}-\text{Mg}X$, onde o carbono atua como carbânion nucleofílico altamente reativo, $\text{R}^{\delta-}$) constituem a "ferramenta canivete-suíço" do químico orgânico sintético:
1. **Reação com Água e Compostos com Hidrogênio Ativo:** Sofrem hidrólise protônica imediata gerando alcanos correspondentes: $\text{R}-\text{Mg}X + \text{H}_2\text{O} \to \mathbf{\text{R}-\text{H}} + \text{Mg(OH)}X$.
2. **Síntese de Álcoois de Todas as Classes com Carbonilas:**
   * Com Metanal ($\text{HCHO}$): produz **ÁLCOOL PRIMÁRIO** com acréscimo de um carbono.
   * Com Aldeídos Superiores ($\text{R}'\text{CHO}$): produz **ÁLCOOL SECUNDÁRIO**.
   * Com Cetonas ($\text{R}'\text{CO}\text{R}''$): produz **ÁLCOOL TERCIÁRIO**.
3. **Reação com Dióxido de Carbono (Gás Carbônico / Gelo Seco, $\text{CO}_2$):**
   O reagente de Grignard ataca o carbono eletrofílico do $\text{CO}_2$; após hidrólise ácida, obtém-se um **ÁCIDO CARBOXÍLICO** com aumento de um carbono na cadeia:
   $$\text{R}-\text{Mg}X + \text{O}=\text{C}=\text{O} \to \text{R}-\text{COO}^-\text{Mg}X^+ \xrightarrow{\text{H}_3\text{O}^+} \mathbf{\text{R}-\text{COOH}}\text{ (ácido carboxílico)} + \text{Mg(OH)}X$$
4. **Reação com Ésteres:** Um mol de éster consome dois mols de reagente de Grignard para gerar um **álcool terciário** portador de dois grupos alquila idênticos derivados do reagente organometálico.
5. **Reação com Nitrilas ($\text{R}'-\text{C}\equiv\text{N}$):** O reagente de Grignard adiciona-se à ligação tripla carbono-nitrogênio formando uma imina que, ao ser hidrolisada, converte-se quantitativamente em uma **CETONA ($\text{R}'-\text{CO}-\text{R}$)**.

---

### 4. A Reação de Cicloadição de Diels-Alder
Descoberta em 1928 pelos químicos alemães Otto Diels e Kurt Alder (laureados conjuntamente com o Prêmio Nobel de Química em 1950), a **Reação de Diels-Alder** é uma transformação pericíclica universalmente consagrada para a **síntese estereoespecífica de anéis ciclo-hexênicos de seis membros**.

#### A Anatomia Mecanística da Cicloadição $[4+2]$
Consiste na reação entre dois componentes moleculares complementares:
1. Um **Dieno Conjugado (o componente $4\pi$):** Contém 4 elétrons $\pi$ em duas duplas alternadas. Deve ser capaz de adotar a conformação espacial **s-*cis*** (duplas voltadas para o mesmo lado da ligação simples intermediária).
2. Um **Dienófilo (o componente $2\pi$):** Alqueno ou alquino que atua como aceptor, preferencialmente ativado pela presença de grupos retiradores de elétrons (como $-\text{CHO}, -\text{COR}, -\text{COOR}, -\text{CN}$):
$$\begin{array}{ccc}
\textbf{Dieno Conjugado (s-cis)} & + & \textbf{Dienófilo} \\
(\text{buta-1,3-dieno, } 4\pi) & & (\text{eteno, } 2\pi)
\end{array} \xrightarrow{\Delta} \mathbf{\text{Ciclo-hexeno}}\text{ (anel de 6 membros)}$$

#### Características Notáveis de Diels-Alder
* É uma reação **pericíclica concertada de etapa única**, na qual o fluxo circular de 6 elétrons ocorre simultaneamente através de um estado de transição cíclico aromático aromatoide, sem formação de intermediários radicalares ou carbocátions.
* **Estereoespecificidade Plena:** A estereoquímica original dos substituintes no dienófilo é conservada com precisão absoluta no produto final (um dienófilo *cis* origina exclusivamente um ciclo-hexeno dissubstituído *cis*; um dienófilo *trans* gera um ciclo-hexeno *trans*).

---

### 5. Reações com Nitrogênio: Hofmann e Sais de Diazônio
* **Alquilação Exaustiva de Hofmann (Síntese de Aminas e Sais Quaternários):**
  A amônia reage sucessivamente com haletos de alquila, aumentando o número de substituintes orgânicos:
  $$\text{NH}_3 \xrightarrow{+\text{RX}} \text{R}-\text{NH}_2\text{ (1$^\circ$)} \xrightarrow{+\text{RX}} \text{R}_2\text{NH}\text{ (2$^\circ$)} \xrightarrow{+\text{RX}} \text{R}_3\text{N}\text{ (3$^\circ$)} \xrightarrow{+\text{RX}} \mathbf{\text{R}_4\text{N}^+X^-}\text{ (sal de amônio quaternário)}$$
* **Reações com Ácido Nitroso ($\text{HNO}_2$) e Sais de Diazônio:**
  O ácido nitroso é gerado *in situ* em meio frio ($0\,^\circ\text{C}$ a $5\,^\circ\text{C}$) misturando nitrito de sódio e ácido clorídrico ($\text{NaNO}_2 + \text{HCl}$):
  * **Com Aminas Aromáticas Primárias (Anilina):** Gera os versáteis **sais de arenodiazônio ($\text{Ar}-\text{N}\equiv\text{N}^+\text{Cl}^-$)**. Os sais de diazônio sofrem substituição nucleofílica com desprendimento termodinâmico irreversível de gás nitrogênio ($\text{N}_2\uparrow$), permitindo a síntese de fenol, iodobenzeno, benzonitrila e a produção industrial maciça de **corantes azóicos** (reação de copulação azoica).
  * **Com Aminas Secundárias:** Forma **nitrosaminas ($\text{R}_2\text{N}-\text{N}=\text{O}$)**, substâncias de comprovada ação carcinogênica celular.

---

## Exemplos (Na Prática)

### Exemplo 1: Planejamento Retrossintético com Cicloadição de Diels-Alder
Projete os reagentes de partida necessários para sintetizar o seguinte anel ciclo-hexênico substituído através de uma reação de Diels-Alder:
$$\text{4-metilciclo-hex-1-eno-carboxilato de metila}$$

*Resolução Passo a Passo:*
1. **Identificação do Anel Ciclo-hexeno:**
   A molécula possui um anel de seis membros com uma ligação dupla remanescente.
2. **Desconexão Retrossintética de Diels-Alder:**
   Em qualquer aduto de Diels-Alder, os dois carbonos da ligação dupla remanescente pertenciam originalmente aos **carbonos 2 e 3 do dieno conjugado**. As ligações simples adjacentes foram as novas ligações $\sigma$ formadas na cicloadição.
3. **Mapeamento dos Precursores:**
   * O dieno conjugado fornecedor dos 4 carbonos com o grupo metila na posição 2 é o **2-metilbuta-1,3-dieno (isopreno)**.
   * O dienófilo aceptor dos 2 carbonos sustentando o grupo éster acrílico ($-\text{COOCH}_3$) é o **propenoato de metila (acrilato de metila, $\text{CH}_2=\text{CH}-\text{COOCH}_3$)**.
4. **Equação da Síntese:**
   $$\text{Isopreno (dieno)} + \text{Acrilato de Metila (dienófilo)} \xrightarrow{\Delta} \mathbf{\text{4-metilciclo-hex-1-eno-carboxilato de metila}}$$

### Exemplo 2: Síntese de Ácido Carboxílico via Reagente de Grignard e $\text{CO}_2$
Deseja-se sintetizar o ácido 2,2-dimetilpropanoico (ácido piválico) a partir do cloreto de *terc*-butila. Equacione as etapas reacionais utilizando compostos de Grignard.

*Resolução Passo a Passo:*
1. **Etapa 1: Preparação do Reagente de Grignard:**
   Reage-se o cloreto de *terc*-butila com raspas de magnésio metálico em éter etílico seco anidro:
   $$(\text{CH}_3)_3\text{C}-\text{Cl} + \text{Mg}^0 \xrightarrow{\text{éter seco}} \mathbf{(\text{CH}_3)_3\text{C}-\text{MgCl}}\text{ (cloreto de terc-butilmagnésio)}$$
2. **Etapa 2: Carbonatação com Dióxido de Carbono ($\text{CO}_2$):**
   Despeja-se o reagente de Grignard sobre gelo seco sólido ($\text{CO}_2$). O carbono terciário nucleofílico ataca o carbono do dióxido de carbono:
   $$(\text{CH}_3)_3\text{C}-\text{MgCl} + \text{O}=\text{C}=\text{O} \to (\text{CH}_3)_3\text{C}-\text{COO}^-\text{MgCl}^+$$
3. **Etapa 3: Hidrólise Ácida Final:**
   Adiciona-se água acidificada com $\text{HCl}$ para protonar o carboxilato:
   $$(\text{CH}_3)_3\text{C}-\text{COO}^-\text{MgCl}^+ + \text{HCl}_{(aq)} \to \mathbf{(\text{CH}_3)_3\text{C}-\text{COOH}}\text{ (ácido 2,2-dimetilpropanoico)} + \text{MgCl}_2$$
O método adiciona um átomo de carbono com excelente rendimento sem sofrer rearranjos estéricos.

---

## Erros Comuns

| Erro Frequente | Causa do Erro | Como Evitar Corretamente |
| :--- | :--- | :--- |
| Tentar utilizar a Síntese de Wurtz com dois haletos diferentes para preparar um alcano assimétrico puro. | Ignorar a formação estocástica de subprodutos homólogos. | Wurtz gera misturas estatísticas inseparáveis ($A-A, A-B, B-B$). Para aumentar cadeias com carbonos diferentes, use **alquilação de acetiletos ou Reagentes de Grignard**. |
| Tentar realizar a reação de Diels-Alder com o dieno travado na conformação s-*trans*. | Desconsiderar a exigência geométrica espacial da cicloadição. | O dieno conjugado **deve ser capaz de adotar compulsoriamente a conformação s-*cis*** para que os orbitais das pontas alcancem simultaneamente o dienófilo. |
| Esquecer que o Reagente de Grignard com ésteres consome 2 mols de organometálico. | Tratar ésteres como se fossem aldeídos simples. | Ésteres sofrem uma primeira substituição nucleofílica gerando uma cetona intermediária, a qual consome imediatamente um **segundo mol de reagente de Grignard**, gerando **álcool terciário**. |
| Supor que os sais de diazônio alifáticos são estáveis como os aromáticos. | Não atentar para a estabilização por ressonância do anel. | Sais de diazônio alifáticos ($\text{R}-\text{N}_2^+$) são instáveis e explodem instantaneamente mesmo a $-20\,^\circ\text{C}$, liberando $\text{N}_2$. Apenas **sais de arenodiazônio aromáticos ($\text{Ar}-\text{N}_2^+$)** são manipuláveis a $0\,^\circ\text{C}$. |

---

## Conexões Interdisciplinares

### Química Fina e Indústria Têxtil: Os Corantes Azóicos e Sais de Diazônio
Mais de 60% de todos os corantes sintéticos comerciais consumidos pela indústria têxtil, coureira e alimentícia (como o Vermelho Allura, a Tartrazina e o Alaranjado de Metila) são **compostos azóicos** portadores da ponte cromófora azo ($-\text{N}=\text{N}-$). A síntese industrial fundamenta-se na **reação de copulação azoica**: um sal de arenodiazônio aromático frio ($\text{Ar}-\text{N}_2^+\text{Cl}^-$) atua como um eletrófilo suave, atacando o anel aromático ativado de um fenol ou anilina. A união dos anéis por ressonância contínua estende a deslocalização quântica de elétrons $\pi$, permitindo a absorção de comprimentos de onda específicos da luz visível e conferindo cores vibrantes e alta solidez à lavagem nos tecidos.

### Síntese Total e Fármacos Anticâncer: Diels-Alder na Manufatura do Taxol
A síntese total de produtos naturais anticancerígenos complexos — como o **paclitaxel (Taxol)**, isolado originalmente em rendimentos microscópicos da casca do teixo-do-Pacífico (*Taxus brevifolia*) — demanda o fechamento estereoespecífico de anéis carbônicos altamente tensionados. A estratégia dos laboratórios de Nicolaou e Holton baseou-se em **cicloadições de Diels-Alder intramoleculares**, nas quais o dieno e o dienófilo integram a mesma cadeia precursora aberta. O fechamento térmico concertado constrói simultaneamente duas ligações $\text{C}-\text{C}$ e fixa quatro centros quirais assimétricos em uma única operação de bancada, viabilizando o suprimento farmacêutico de quimioterápicos contra o câncer de ovário e mama.

### Farmacologia e Toxicologia Alimentar: As Nitrosaminas e o Câncer Gástrico
Na conservação industrial de carnes curadas, embutidos e bacon, sais de nitrito de sódio ($\text{NaNO}_2$) são adicionados obrigatoriamente para inibir a germinação dos esporos letais da bactéria anaeróbia *Clostridium botulinum* (produtora da toxina botulínica). Contudo, no ambiente ácido do estômago humano ($\text{pH} \approx 1,5$) ou durante a fritura em frigideiras a altas temperaturas, o nitrito decompõe-se em agentes nitrosantes que atacam aminas secundárias presentes nas proteínas da carne, sintetizando **$N$-nitrosaminas voláteis** (como a $N$-nitrosodimetilamina). As nitrosaminas sofrem ativação metabólica hepática gerando íons diazônio metilantes que atacam as bases guanina do DNA, elevando estatisticamente o risco de neoplasias gástricas e colorretais, o que levou agências de saúde a imporem a adição de ascorbato (vitamina C) para bloquear a nitrosação nas indústrias de carnes.

---

## Resumo para Revisão
* **Síntese de Wurtz:** $2\,\text{R}-X + 2\,\text{Na}^0 \to \textbf{Alcano Simétrico } (\text{R}-\text{R}) + 2\,\text{Na}X$. Excelente apenas para alcanos simétricos de cadeia duplicada.
* **Wurtz-Fittig:** Acoplamento entre haleto aromático e haleto de alquila com $\text{Na}^0$ ($\to$ alquilbenzeno).
* **Alquilação de Alcinos:** Acetileto de sódio ($\text{R}-\text{C}\equiv\text{C}^-\text{Na}^+$) reage com $\text{R}'-X$ via $S_N2$, aumentando a cadeia carbônica com tripla ligação interna.
* **Reagentes de Grignard ($\text{R}-\text{Mg}X$):**
  * Com $\text{CO}_2$ (gelo seco) $\to$ **ÁCIDO CARBOXÍLICO**.
  * Com Metanal $\to$ **Álcool Primário**; com outros Aldeídos $\to$ **Álcool Secundário**; com Cetonas $\to$ **Álcool Terciário**.
  * Com Ésteres $\to$ consome 2 mols de Grignard $\to$ **Álcool Terciário**.
  * Com Nitrilas $\to$ **Cetonas**.
* **Cicloadição de Diels-Alder:** Reação concertada pericíclica $[4+2]$ entre um **Dieno Conjugado (s-cis)** e um **Dienófilo** formando um anel de **Ciclo-hexeno** com retenção total da estereoquímica.
* **Sais de Arenodiazônio ($\text{Ar}-\text{N}_2^+\text{Cl}^-$):** Formados por anilina $+ \text{HNO}_2$ a $0\,^\circ\text{C}$; base da síntese de fenóis e dos **corantes azóicos** por copulação.

---

## Referências
* BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**. Área de Ciências da Natureza e suas Tecnologias no Ensino Médio: Habilidades EM13CNT101, EM13CNT104 e EM13CNT302. Brasília: MEC, 2018.
* FELTRE, Ricardo. **Química: Química Orgânica**. 6. ed. São Paulo: Moderna, 2004. v. 3.
* ATKINS, Peter; JONES, Loretta; LAVERMAN, Leroy. **Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente**. 7. ed. Porto Alegre: Bookman, 2018.
* SOLOMONS, T. W. Graham; FRYHLE, Craig B.; SNYDER, Scott A. **Química Orgânica**. 12. ed. Rio de Janeiro: LTC, 2018. v. 1.
* VOLLHARDT, K. Peter C.; SCHORE, Neil E. **Química Orgânica: Estrutura e Função**. 6. ed. Porto Alegre: Bookman, 2013.

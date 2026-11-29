---
série: "1ª Série"
disciplina: "Química"
unidade_temática: "Geometria Molecular e Polaridade"
objeto_de_conhecimento: "Eletronegatividade e Polaridade das Ligações e Moléculas"
habilidades: "EM13CNT101, EM13CNT307"
pré-requisitos: "Geometria Molecular (VSEPR) e Alotropia (qui1-c09-obj1-geometria-molecular-alotropia.md)"
nível_dificuldade: "Intermediário"
tempo_estimado_de_leitura: "30 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Polaridade das Ligações", "Polaridade Molecular", "Vetor Momento Dipolar", "Simetria Geométrica", "Moléculas Polares", "Moléculas Apolares", "Semelhante Dissolve Semelhante", "Tensoativos"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); FELTRE, Ricardo. Química: Química Geral. Moderna, 2004; ATKINS, Peter; JONES, Loretta. Princípios de Química. Bookman, 2018; BROWN, Theodore L. et al. Química: A Ciência Central. Pearson, 2016; RUSSELL, John B. Química Geral. McGraw-Hill, 1994."
---

# Eletronegatividade e Polaridade das Ligações e Moléculas

## Conceitos

### 1. A Polaridade das Ligações Covalentes
Quando dois átomos unem-se através do compartilhamento de um ou mais pares de elétrons, a distribuição espacial da densidade eletrônica entre eles depende diretamente da diferença de **Eletronegatividade** ($\Delta E$) dos núcleos envolvidos (Atkins; Jones, 2018, p. 76):

#### A) Ligação Covalente Apolar
Ocorre quando os dois átomos ligados possuem **eletronegatividades rigorosamente iguais** ($\Delta E = 0$), como em moléculas diatômicas homonucleares simples ($\text{H}_2, \text{O}_2, \text{N}_2, \text{Cl}_2$) ou com diferença de eletronegatividade insignificante (como na ligação carbono-hidrogênio, $\text{C}-\text{H}$, em que $\Delta E \approx 0,4$).
- A nuvem eletrônica compartilhada distribui-se de maneira perfeitamente homogênea e simétrica entre os dois núcleos. Não há acúmulo preferencial de carga em nenhuma extremidade.

#### B) Ligação Covalente Polar
Ocorre quando os dois átomos participantes possuem **eletronegatividades diferentes** ($\Delta E > 0$), como nas ligações $\text{H}-\text{Cl}$, $\text{O}-\text{H}$ e $\text{C}-\text{O}$.
- O átomo de maior eletronegatividade atrai com maior intensidade a nuvem do par eletrônico compartilhado para a sua vizinhança.
- Essa assimetria na distribuição de carga gera duas regiões elétricas permanentes na ligação:
  1. Uma **densidade de carga parcial negativa** ($\delta^-$) sobre o átomo mais eletronegativo.
  2. Uma **densidade de carga parcial positiva** ($\delta^+$) sobre o átomo menos eletronegativo.
- Estabelece-se ao longo do eixo da ligação um dipolo elétrico infinitesimal caracterizado pelo **Vetor Momento Dipolar de Ligação** ($\vec{\mu}$), cuja orientação vetorial aponta convencionalmente do polo positivo para o polo negativo ($\delta^+ \to \delta^-$). A intensidade de $\vec{\mu}$ é expressa em unidades de Debye ($\text{D}$, onde $1\,\text{D} \approx 3,336 \times 10^{-30}\,\text{C}\cdot\text{m}$).

---

### 2. Da Polaridade das Ligações à Polaridade Global da Molécula
Um erro comum e perigoso na Química é assumir que toda molécula contendo ligações polares é obrigatoriamente uma molécula polar. 

A polaridade global de uma molécula depende simultaneamente de dois fatores inseparáveis (Feltre, 2004, p. 138):
1. A **presença e intensidade de ligações polares** entre os átomos constituintes.
2. A **Geometria Espacial Tridimensional** da molécula, que define como os vetores momento dipolar de todas as ligações se somam vetorialmente no espaço.

Define-se o **Momento Dipolar Resultante** ($\vec{\mu}_R$) da molécula através da soma vetorial euclidiana de todos os vetores momentos dipolares individuais de cada ligação presente:
$$\vec{\mu}_R = \sum_{i} \vec{\mu}_i$$

---

### 3. Critérios de Classificação: Moléculas Polares versus Apolares

#### A) Moléculas Apolares ($\vec{\mu}_R = \vec{0}$)
Uma molécula é globalmente **Apolar** quando a soma vetorial de todos os momentos dipolares das ligações é rigorosamente nula ($\vec{\mu}_R = \vec{0}$). Isso ocorre em duas circunstâncias:
1. Todas as ligações internas da molécula são apolares (ex: $\text{O}_2, \text{N}_2, \text{P}_4, \text{S}_8$).
2. A molécula possui ligações individuais fortemente polares, mas sua **geometria espacial é altamente simétrica**, de modo que os vetores momentos dipolares puxam em direções espaciais opostas com mesma intensidade, anulando-se mutuamente.

*Exemplos Notáveis de Moléculas com Ligações Polares que são Apolares por Simetria:*
- **Dióxido de Carbono ($\text{CO}_2$):** Possui geometria linear ($\text{O}=\text{C}=\text{O}$). Cada ligação $\text{C}=\text{O}$ é polar, mas os dois vetores $\vec{\mu}$ possuem a mesma intensidade e apontam em sentidos opostos ($180^\circ$). Logo, $\vec{\mu}_R = \vec{0}$ (molécula apolar).
- **Trifluoreto de Boro ($\text{BF}_3$):** Geometria trigonal plana simétrica com ângulos de $120^\circ$. Os três vetores dipolares $\text{B}\to\text{F}$ formam um sistema coplanar simétrico cuja soma vetorial resultante é rigorosamente $\vec{\mu}_R = \vec{0}$.
- **Tetracloreto de Carbono ($\text{CCl}_4$) e Metano ($\text{CH}_4$):** Geometria tetraédrica perfeitamente simétrica ($109^\circ 28'$). A soma vetorial dos quatro dipolos orientados para os vértices do tetraedro anula-se perfeitamente no centro de gravidade da molécula ($\vec{\mu}_R = \vec{0}$).

#### B) Moléculas Polares ($\vec{\mu}_R \ne \vec{0}$)
Uma molécula é globalmente **Polar** quando exibe assimetria eletrônica e espacial tal que a soma vetorial dos momentos dipolares resulta em um valor estritamente diferente de zero ($\vec{\mu}_R \ne \vec{0}$). A molécula apresenta um centro de gravidade positivo que não coincide espacialmente com seu centro de gravidade negativo, possuindo um dipolo elétrico permanente macroscópico.

*Exemplos Notáveis:*
- **Água ($\text{H}_2\text{O}$):** Geometria angular ($104,5^\circ$). Os dois vetores dipolares das ligações $\text{O}-\text{H}$ apontam na direção do átomo de oxigênio mais eletronegativo. Devido à curvatura angular imposta pelos pares isolados, os vetores não se cancelam; ao contrário, somam-se construtivamente, gerando um momento dipolar resultante de extraordinária intensidade:
  $$\vec{\mu}_R \approx 1,85\,\text{Debye}\quad(\text{molécula fortemente polar})$$
- **Amônia ($\text{NH}_3$):** Geometria piramidal trigonal ($107^\circ$). Os três vetores dipolares das ligações $\text{N}-\text{H}$ convergem para o vértice superior do nitrogênio, reforçados pela densidade do par isolado, gerando $\vec{\mu}_R \approx 1,47\,\text{D}$ (molécula polar).
- **Clorofórmio ($\text{CHCl}_3$):** Embora tetraédrico, a presença de um átomo de hidrogênio quebra a simetria tetraédrica em relação aos três cloros eletronegativos. A resultante vetorial não se anula ($\vec{\mu}_R \ne \vec{0}$), tornando o clorofórmio um solvente polar moderado.

---

### 4. O Princípio da Solubilidade: "Semelhante Dissolve Semelhante"
A polaridade molecular é a variável termodinâmica primária que determina a solubilidade mútua entre substâncias químicas (Brown et al., 2016, p. 534):
> *"Substâncias formadas por moléculas polares tendem a dissolver-se preferencialmente em solventes polares; substâncias apolares dissolvem-se preferencialmente em solventes apolares."*

- **Água Líquida (Solvente Polar Universal):** Dissolve compostos iônicos (por atração íon-dipolo e solvatação de cátions e ânions) e compostos moleculares fortemente polares capazes de formar ligações de hidrogênio (como sacarose, etanol, glicose e ácido acético). É completamente imiscível em substâncias apolares como hidrocarbonetos, óleos vegetais e gasolina.
- **Hexano, Benzeno e Éter de Petróleo (Solventes Apolares):** Dissolvem ceras, óleos, graxas automotivas, parafinas e compostos orgânicos hidrofóbicos através de forças de dispersão transitórias mútuas.

---

### 5. Moléculas Anfifílicas (Tensoativos e Detergentes)
Existem compostos químicos com arquitetura molecular mista, denominados **anfifílicos** ou **anfipáticos**:
- Possuem uma **"cabeça" polar ou iônica hidrofílica** (com afinidade por água) ligada quimicamente a uma longa **"cauda" carbônica apolar hidrofóbica** (lipofílica, com afinidade por óleos e gorduras).
- É a estrutura universal de **sabões, detergentes e fosfolipídios de membranas biológicas**.
- *Mecanismo de Limpeza e Formação de Micelas:* Quando um sabão é adicionado à água na presença de sujeira gordurosa, as caudas apolares apensam-se e penetram nas gotículas de óleo, enquanto as cabeças polares ficam voltadas para a fase aquosa circundante. Esse agrupamento esférico organizado denomina-se **Micela**. As micelas suspendem o óleo na água em forma de emulsão estável, permitindo que a gordura seja enxaguada pela água corrente da torneira.

---

## Exemplos (Na Prática)

### Exemplo 1: Análise Vetorial Comparativa entre $\text{CO}_2$ e $\text{H}_2\text{O}$
Demonstre algebricamente e vetorialmente por que o dióxido de carbono gasoso ($\text{CO}_2$) é uma molécula apolar solúvel em solventes orgânicos, enquanto a água ($\text{H}_2\text{O}$) é intensamente polar, sabendo que em ambas as espécies as ligações químicas individuais são polares ($\text{C}-\text{O}$ e $\text{O}-\text{H}$).

**Resolução Vetorial Passo a Passo:**
1. **Molécula de $\text{CO}_2$:**
   - Geometria: Linear ($180^\circ$), com o carbono no centro e dois oxigênios nas extremidades: $\text{O} \leftarrow \text{C} \to \text{O}$.
   - O oxigênio é mais eletronegativo que o carbono ($E_{\text{O}} \approx 3,5 > E_{\text{C}} \approx 2,5$).
   - Temos dois vetores dipolares de magnitude idêntica $|\vec{\mu}_1| = |\vec{\mu}_2| \approx 2,7\,\text{D}$.
   - Como estão orientados sobre a mesma reta no sentido exatamente oposto ($\theta = 180^\circ$):
     $$\vec{\mu}_R = \vec{\mu}_1 + \vec{\mu}_2 = |\vec{\mu}_1| - |\vec{\mu}_2| = 0$$
   - A resultante vetorial é rigorosamente zero. A molécula é **Apolar**.
2. **Molécula de $\text{H}_2\text{O}$:**
   - Geometria: Angular ($104,5^\circ$), com o oxigênio no vértice e dois hidrogênios nas pontas.
   - O oxigênio é mais eletronegativo que o hidrogênio ($E_{\text{O}} \approx 3,5 > E_{\text{H}} \approx 2,1$).
   - Os dois vetores dipolares $\vec{\mu}_1$ e $\vec{\mu}_2$ apontam das extremidades de hidrogênio em direção ao centro de carga do oxigênio.
   - Pela Lei dos Cossenos para a resultante vetorial:
     $$\mu_R = \sqrt{\mu_1^2 + \mu_2^2 + 2\mu_1\mu_2\cos(104,5^\circ)}$$
   - Como $\cos(104,5^\circ) \approx -0,25$, a resultante vetorial é estritamente **não nula** ($\mu_R \approx 1,85\,\text{D}$). A molécula é **Fortemente Polar**.

---

### Exemplo 2: O Desvio de um Filete de Água por um Pente Eletrizado
Em uma clássica demonstração escolar, atrita-se um pente de plástico contra os cabelos secos e aproxima-se o pente (sem encostar) de um fino filete de água líquida que escorre de uma torneira. Observa-se que o filete de água curva-se expressivamente em direção ao pente. O mesmo experimento repetido com um filete de tetracloreto de carbono ($\text{CCl}_4$) ou óleo mineral não sofre qualquer deflexão. Explique o fenômeno.

**Mecanismo Físico-Químico:**
- O pente plástico atritado adquire carga elétrica estática líquida (negativa ou positiva por acúmulo de elétrons).
- As moléculas de água ($\text{H}_2\text{O}$) são dipolos elétricos permanentes assimétricos dotados de momento dipolar líquido não nulo.
- Ao adentrarem o campo elétrico não uniforme gerado pelo pente eletrizado, as moléculas de água sofrem rotação espontânea para orientar seu polo oposto em direção ao pente (se o pente for negativo, as extremidades $\delta^+$ de hidrogênio giram em sua direção).
- Como o polo oposto atrativo fica mais próximo do pente do que o polo de mesmo sinal repulsivo, a força eletrostática líquida de Coulomb resultante é atrativa, desviando macroscopicamente o fluxo de água.
- No caso do tetracloreto de carbono ($\text{CCl}_4$) ou do óleo mineral, as moléculas são perfeitamente apolares ($\vec{\mu}_R = \vec{0}$), sem centros de dipolo permanente que possam ser reorientados e atraídos pelo gradiente de campo elétrico externo, mantendo o escoamento retilíneo.

---

## Erros Comuns

| Padrão de Erro | Explicação Conceitual | Raciocínio Corretivo |
|---|---|---|
| Afirmar que toda molécula com ligações polares é polar. | O estudante ignora o cancelamento vetorial por simetria geométrica. | Moléculas como $\text{CO}_2, \text{BF}_3, \text{CH}_4$ e $\text{CCl}_4$ possuem ligações fortemente polares, mas são **completamente apolares** porque seus vetores dipolares se anulam na simetria espacial ($\vec{\mu}_R = \vec{0}$). |
| Achar que a regra "semelhante dissolve semelhante" é uma lei absoluta sem exceções. | Aplica-se a regra de forma rígida sem considerar o tamanho de cadeias carbônicas. | Moléculas orgânicas com longas cadeias apolares e apenas um grupo polar (como o octanol, $\text{C}_8\text{H}_{17}\text{OH}$) comportam-se predominantemente como apolares e são quase insolúveis em água líquida. |
| Confundir apolaridade de substâncias simples com apolaridade de compostos. | O estudante assume que compostos nunca são apolares. | Toda substância simples diatômica homonuclear ($\text{O}_2, \text{N}_2$) é apolar, mas compostos com múltiplos elementos também podem ser apolares por simetria geométrica. |
| Considerar a amônia ($\text{NH}_3$) como uma molécula apolar plana. | O aluno desenha o $\text{NH}_3$ como um triângulo plano sem o par isolado. | A amônia possui geometria **Piramidal Trigonal**; seus dipolos apontam para o vértice do nitrogênio e somam-se em uma resultante fortemente polar ($\vec{\mu}_R \approx 1,47\,\text{D}$). |

---

## Conexões Interdisciplinares

- **Fisiologia de Membranas Celulares:** A bicamada lipídica que envolve todas as células vivas apoia-se no caráter anfifílico dos fosfolipídios. As cabeças polares ficam em contato com a água citoplasmática e intersticial, enquanto as caudas lipofílicas formam uma barreira hidrofóbica interna impermeável a íons e macromoléculas polares.
- **Nutrição e Toxicologia de Vitaminas:** As vitaminas dividem-se em **Hidrossolúveis** (polares, como Vitamina C e Complexo B, excretadas rapidamente na urina sem risco de acúmulo tóxico) e **Lipossolúveis** (apolares, como Vitaminas A, D, E e K, que se acumulam no tecido adiposo e fígado, exigindo cautela contra hipervitaminose).
- **Engenharia Ambiental e Derramamento de Óleo:** Em desastres ecológicos petrolíferos em alto-mar, o petróleo bruto boia na superfície da água do mar porque é apolar e menos denso, espalhando-se em manchas quilométricas que asfixiam a biota marinha e demandam o uso de dispersantes tensoativos ou barreiras de contenção mecânica.
- **Química Forense e Revelação de Impressões Digitais:** O pó magnético utilizado por peritos criminais adere preferencialmente às secreções sebáceas apolares (ácidos graxos e triglicerídeos) depositadas pelas papilas dérmicas dos dedos sobre superfícies lisas.

---

## Resumo para Revisão

- **Polaridade da Ligação:** Depende da diferença de eletronegatividade ($\Delta E$). Ligação apolar ($\Delta E \approx 0$); ligação polar ($\Delta E > 0$, com formação de dipolos $\delta^+$ e $\delta^-$).
- **Polaridade Molecular:** Determinada pela soma vetorial euclidiana de todos os momentos dipolares das ligações ($\vec{\mu}_R = \sum \vec{\mu}$).
- **Moléculas Apolares ($\vec{\mu}_R = \vec{0}$):** Ligações apolares ou geometria altamente simétrica com cancelamento mútuo dos dipolos ($\text{CO}_2, \text{BF}_3, \text{CH}_4, \text{CCl}_4$).
- **Moléculas Polares ($\vec{\mu}_R \ne \vec{0}$):** Geometrias assimétricas com centros de cargas positivo e negativo separados espacialmente ($\text{H}_2\text{O}, \text{NH}_3, \text{SO}_2, \text{HCl}$).
- **Regra de Solubilidade:** Polar dissolve polar; apolar dissolve apolar.
- **Tensoativos / Anfifílicos:** Moléculas de estrutura mista (cabeça polar hidrofílica e cauda apolar hidrofóbica) que atuam como agentes emulsionantes e detergentes através de micelas.
- Próximo tópico recomendado na sequência curricular: [Forças Intermoleculares e Propriedades Físicas das Substâncias](qui1-c10-obj1-forcas-intermoleculares-propriedades.md).

---

## Referências

- ATKINS, Peter; JONES, Loretta. *Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente*. 7. ed. Porto Alegre: Bookman, 2018.
- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*. Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.
- BROWN, Theodore L.; LEMAY, H. Eugene; BURSTEN, Bruce E.; MURPHY, Catherine J.; WOODWARD, Patrick M.; STOLTZFUS, Matthew W. *Química: A Ciência Central*. 13. ed. São Paulo: Pearson Education do Brasil, 2016.
- FELTRE, Ricardo. *Química: Química Geral (Volume 1)*. 6. ed. São Paulo: Moderna, 2004.
- RUSSELL, John B. *Química Geral (Volume 1)*. 2. ed. São Paulo: Makron Books, 1994.

---
> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`qui1-c09-obj2-eletronegatividade-polaridade-molecular-exercicios.md`) utilizando a skill **Exercise Creator**.

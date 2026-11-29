---
série: "2ª Série"
disciplina: "Química"
unidade_temática: "Eletroquímica III — Eletrólise e Leis de Faraday"
objeto_de_conhecimento: "Eletrólise Ígnea, Eletrólise Aquosa e Regras de Prioridade de Descarga"
habilidades: "EM13CNT101, EM13CNT301, EM13CNT302"
pré-requisitos: "Pilhas Galvânicas e Potenciais Padrão (qui2-c13-obj1-pilhas-galvanicas-daniell-potenciais.md)"
nível_dificuldade: "Avançado"
tempo_estimado_de_leitura: "35 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Eletrólise", "Célula Eletrolítica", "Eletrólise Ígnea", "Eletrólise Aquosa", "Prioridade de Descarga", "Processo Downs", "Processo Hall-Héroult", "Eletrólise do Cloreto de Sódio"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); FELTRE, Ricardo. Química: Físico-Química (Volume 2). Moderna, 2004; ATKINS, Peter; JONES, Loretta. Princípios de Química. Bookman, 2018; BROWN, Theodore L. et al. Química: A Ciência Central. Pearson, 2016; RUSSELL, John B. Química Geral. McGraw-Hill, 1994."
---

# Eletrólise Ígnea, Eletrólise Aquosa e Regras de Prioridade de Descarga

## Conceitos

### 1. O Conceito Termodinâmico de Eletrólise
Na célula galvânica (pilha), uma reação de oxirredução intrinsecamente espontânea ($\Delta G < 0$, $\Delta E > 0$) gera uma diferença de potencial que empurra elétrons através de um circuito condutor, produzindo corrente elétrica. A **eletrólise**, em contrapartida, é o processo inverso: trata-se de um fenômeno físico-químico **não espontâneo ($\Delta G > 0$, $\Delta E < 0$) no qual uma reação de oxirredução forçada é impulsionada pela passagem de corrente elétrica contínua fornecida por uma fonte externa geradora** (como uma bateria, pilha ou retificador de rede) (Feltre, 2004, p. 396).

A eletrólise opera convertendo **energia elétrica em energia química**. Ela viabiliza transformações termodinamicamente "impossíveis" sob condições ambientes naturais, tais como a decomposição da água em gases hidrogênio e oxigênio puros, ou o isolamento de metais alcalinos altamente redutores (sódio, potássio, alumínio) a partir de seus minérios oxidados.

### 2. A Inversão de Polaridade dos Eletrodos
Uma das distinções conceituais mais importantes entre pilhas e eletrólise reside na convenção de polaridade física dos eletrodos:

1. **A Definição Químico-Operacional Universal:**
   - **Ânodo:** É, por definição conceitual invariável, o eletrodo no qual ocorre **oxidação** (perda de elétrons).
   - **Cátodo:** É, por definição conceitual invariável, o eletrodo no qual ocorre **redução** (ganho de elétrons).
   Essa regra de nomenclatura é universal para pilhas e cubas eletrolíticas.

2. **A Polaridade dos Polos:**
   - Na **Pilha Galvânica (Espontânea)**: O ânodo é a fonte espontânea de elétrons, sendo o **polo negativo ($-$)**. O cátodo atrai elétrons, sendo o **polo positivo ($+$)**.
   - Na **Célula Eletrolítica (Forçada)**: Para arrancar elétrons de uma espécie química contra a sua vontade espontânea, o ânodo deve ser conectado ao terminal positivo da fonte externa, tornando-se o **polo positivo ($+$)**. Os elétrons ejetados pela fonte são bombeados para o cátodo, tornando-o o **polo negativo ($-$)**.

Mnemônico Operacional para a Eletrólise:
- **Cátodo ($-$)**: Atrai **cátions** ($+$) presentes no eletrólito líquido para sofrerem **redução**.
- **Ânodo ($+$)**: Atrai **ânions** ($-$) presentes no eletrólito líquido para sofrerem **oxidação**.

### 3. Eletrólise Ígnea
A **eletrólise ígnea** é a decomposição eletrolítica realizada sobre uma **substância iônica pura no estado líquido fundido**, em ausência absoluta de água ou qualquer outro solvente. Como os compostos iônicos no estado sólido possuem seus íons rigidamente travados no retículo cristalino (isolantes elétricos), o composto deve ser aquecido até seu ponto de fusão, onde a quebra térmica da rede cristalina confere livre mobilidade aos cátions e ânions fundidos.

#### A. Obtenção do Sódio Metálico e Gás Cloro (Processo Downs):
O cloreto de sódio puro ($\text{NaCl}$) funde-se a $801\,^\circ\text{C}$ (temperatura reduzida industrialmente para cerca de $600\,^\circ\text{C}$ pela adição de cloreto de cálcio, $\text{CaCl}_2$, que atua como fundente eutético).
1. **Fusão Térmica:**
   $$\text{NaCl}_{(s)} \xrightarrow{\Delta} \text{Na}^+_{(l)} + \text{Cl}^-_{(l)}$$
2. **Semirreação Catódica (Cátodo, Polo $-$):**
   Os cátions $\text{Na}^+$ migram para o cátodo de ferro e recebem elétrons da fonte, sofrendo redução a sódio metálico líquido:
   $$\text{Na}^+_{(l)} + e^- \to \text{Na}_{(l)} \quad (\times 2)$$
3. **Semirreação Anódica (Ânodo, Polo $+$):**
   Os ânions $\text{Cl}^-$ migram para o ânodo de grafite e perdem elétrons para a fonte, sofrendo oxidação a gás cloro molecular:
   $$2\,\text{Cl}^-_{(l)} \to \text{Cl}_{2(g)} + 2\,e^-$$
4. **Equação Global da Eletrólise Ígnea:**
   $$\mathbf{2\,\text{NaCl}_{(l)} \xrightarrow{\text{corrente elétrica}} 2\,\text{Na}_{(l)} + \text{Cl}_{2(g)}}$$
O sódio metálico líquido, menos denso que o banho salino fundido, flutua e é canalizado sob atmosfera inerte, enquanto o gás cloro tóxico é succionado para envase industrial.

#### B. A Metalurgia Eletrolítica do Alumínio (Processo Hall-Héroult):
O alumínio metálico, o metal estrutural mais abundante da crosta terrestre, era mais valioso que a prata e o ouro no século XIX devido à impossibilidade de reduzi-lo termicamente com carvão em altos-fornos. Em 1886, Charles Martin Hall e Paul Héroult descobriram independentemente que a alumina pura ($\text{Al}_2\text{O}_3$, ponto de fusão $2072\,^\circ\text{C}$) dissolve-se perfeitamente em criolita fundida ($\text{Na}_3\text{AlF}_6$) a cerca de $950\,^\circ\text{C}$.
- No cátodo de carbono da cuba eletrolítica, íons alumínio são reduzidos a alumínio metálico líquido:
  $$\text{Al}^{3+}_{(l)} + 3\,e^- \to \text{Al}_{(l)}$$
- No ânodo de grafite, íons óxido oxidam-se reagindo com o próprio carbono do eletrodo:
  $$2\,\text{O}^{2-}_{(l)} + \text{C}_{(s)} \to \text{CO}_{2(g)} + 4\,e^-$$
Essa reação consome continuamente os ânodos de grafite e viabilizou a fabricação em massa de aeronaves, embalagens e linhas de transmissão elétrica que moldam o mundo contemporâneo.

### 4. Eletrólise Aquosa e a Competição Iônica de Descarga
Quando a eletrólise é conduzida em solução aquosa, surge um fenômeno de imensa complexidade físico-química: **a água pura sofre autoionização contínua**, fornecendo íons hidrogênio/hidrônio ($\text{H}^+$) e hidróxido ($\text{OH}^-$) ao meio líquido:
$$\text{H}_2\text{O}_{(l)} \rightleftharpoons \text{H}^+_{(aq)} + \text{OH}^-_{(aq)}$$

Dessa forma, no interior da cuba eletrolítica aquosa coexistem simultaneamente:
- **Dois cátions disputando a redução no Cátodo (Polo $-$):** o cátion do soluto ($\text{M}^{n+}$) versus o íon $\text{H}^+$ da água.
- **Dois ânions disputando a oxidação no Ânodo (Polo $+$):** o ânion do soluto ($\text{X}^{m-}$) versus o íon $\text{OH}^-$ da água.

Aquele que descarregará efetivamente no eletrodo é determinado pela **Ordem de Prioridade de Descarga**, fundamentada diretamente nos potenciais padrão de eletrodo ($E^\circ$) e em efeitos de sobrepotencial cinético interfacial.

#### A. Ordem de Facilidade de Descarga Catódica (Redução no Cátodo $-$):
$$\text{Metais Alcalinos, Alcalinoterrosos e Al}^{3+} < \mathbf{H^+}\text{ (da água)} < \text{Demais Cátions Metálicos (ex: } \text{Zn}^{2+}, \text{Fe}^{2+}, \text{Ni}^{2+}, \text{Pb}^{2+}, \text{Cu}^{2+}, \text{Ag}^+, \text{Au}^{3+}\text{)}$$

- **Metais muito reativos (Família 1, Família 2 e $\text{Al}^{3+}$):** Possuem potenciais de redução extremamente negativos ($E^\circ < -1{,}66\,\text{V}$). É muito mais fácil para a água receber elétrons do que para esses cátions. Portanto, esses cátions **NÃO descarregam em água**. Quem descarrega é o íon $\text{H}^+$ da água, liberando gás hidrogênio:
  $$2\,\text{H}^+_{(aq)} + 2\,e^- \to \mathbf{\text{H}_{2(g)}} \quad \left(\text{ou } 2\,\text{H}_2\text{O}_{(l)} + 2\,e^- \to \text{H}_{2(g)} + 2\,\text{OH}^-_{(aq)}\right)$$
- **Demais metais (metais de transição e pós-transição):** Possuem potenciais de redução maiores que o $\text{H}^+$ ou sofrem redução mais rapidamente. Eles descarregam preferencialmente, depositando metal sólido sobre a placa catódica:
  $$\text{Cu}^{2+}_{(aq)} + 2\,e^- \to \mathbf{\text{Cu}_{(s)}}$$

#### B. Ordem de Facilidade de Descarga Anódica (Oxidação no Ânodo $+$):
$$\text{Fluoreto (F}^-\text{) e Ânions Oxigenados (ex: } \text{SO}_4^{2-}, \text{NO}_3^-, \text{CO}_3^{2-}, \text{PO}_4^{3-}\text{)} < \mathbf{OH^-}\text{ (da água)} < \text{Ânions Não Oxigenados (ex: } \text{Cl}^-, \text{Br}^-, \text{I}^-, \text{S}^{2-}\text{)} < \text{Ânion Hidrogenossulfeto}$$

- **Ânions Oxigenados e Fluoreto:** No íon fluoreto ($\text{F}^-$), o flúor é o elemento mais eletronegativo da tabela periódica, com potencial de oxidação inviável. Nos ânions oxigenados ($\text{SO}_4^{2-}, \text{NO}_3^-$), o átomo central já se encontra em seu estado de oxidação máximo ($+6$ no enxofre, $+5$ no nitrogênio). Esses ânions **NÃO descarregam**. Quem oxida é o íon $\text{OH}^-$ da água, liberando gás oxigênio molecular:
  $$2\,\text{OH}^-_{(aq)} \to \mathbf{\frac{1}{2}\,\text{O}_{2(g)}} + \text{H}_2\text{O}_{(l)} + 2\,e^- \quad \left(\text{ou } 2\,\text{H}_2\text{O}_{(l)} \to \text{O}_{2(g)} + 4\,\text{H}^+_{(aq)} + 4\,e^-\right)$$
- **Ânions Não Oxigenados ($\text{Cl}^-, \text{Br}^-, \text{I}^-, \text{S}^{2-}$):** Descarregam com muito maior facilidade do que a água, oxidando-se aos seus respectivos halogênios elementares:
  $$2\,\text{Cl}^-_{(aq)} \to \mathbf{\text{Cl}_{2(g)}} + 2\,e^-$$

### 5. A Eletrólise Aquosa do Cloreto de Sódio (Processo Cloro-Álcali)
A eletrólise de salmoura saturada de $\text{NaCl}$ é um dos processos industriais de maior faturamento econômico mundial:
1. **Espécies presentes na solução aquosa:**
   - Dissociação do sal: $\text{NaCl}_{(s)} \to \text{Na}^+_{(aq)} + \text{Cl}^-_{(aq)}$
   - Autoionização da água: $\text{H}_2\text{O}_{(l)} \rightleftharpoons \text{H}^+_{(aq)} + \text{OH}^-_{(aq)}$
2. **No Cátodo (Polo $-$):** Disputa entre $\text{Na}^+$ e $\text{H}^+$.
   Pela regra de prioridade, $\text{H}^+$ descarrega preferencialmente:
   $$2\,\text{H}^+_{(aq)} + 2\,e^- \to \text{H}_{2(g)}$$
3. **No Ânodo (Polo $+$):** Disputa entre $\text{Cl}^-$ e $\text{OH}^-$.
   O ânion não oxigenado $\text{Cl}^-$ descarrega preferencialmente:
   $$2\,\text{Cl}^-_{(aq)} \to \text{Cl}_{2(g)} + 2\,e^-$$
4. **Espécies Espectadoras Remanescentes na Solução:**
   Os íons $\text{Na}^+$ e $\text{OH}^-$ não participaram das descargas redox e permanecem dissolvidos no meio aquoso. Conforme a eletrólise avança, a solução enriquece-se maciçamente em **hidróxido de sódio ($\text{NaOH}$, soda cáustica)**, elevando o pH para níveis altamente alcalinos ($pH > 13$).
5. **Equação Global do Processo Cloro-Álcali:**
   $$\mathbf{2\,\text{NaCl}_{(aq)} + 2\,\text{H}_2\text{O}_{(l)} \xrightarrow{\text{eletrólise}} \text{Cl}_{2(g)} + \text{H}_{2(g)} + 2\,\text{NaOH}_{(aq)}}$$

## Exemplos (Na Prática)

### Exemplo 1: Eletrólise Aquosa com Eletrodos Inertes de Sulfato de Cobre(II)
Prever os produtos catódicos e anódicos gerados na eletrólise aquosa de uma solução de sulfato de cobre(II), $\text{CuSO}_4$, utilizando eletrodos inertes de platina.

**Passo 1: Listar todas as espécies iônicas presentes no meio:**
- Sal: $\text{CuSO}_{4(s)} \to \text{Cu}^{2+}_{(aq)} + \text{SO}^{2-}_{4(aq)}$
- Solvente: $\text{H}_2\text{O}_{(l)} \rightleftharpoons \text{H}^+_{(aq)} + \text{OH}^-_{(aq)}$

**Passo 2: Análise catódica (Cátodo, Polo $-$):**
- Disputa entre $\text{Cu}^{2+}$ e $\text{H}^+$.
- Como o cobre é um metal de transição não alcalino, ele possui prioridade de redução sobre o $\text{H}^+$:
$$\text{Cu}^{2+}_{(aq)} + 2\,e^- \to \mathbf{\text{Cu}_{(s)}}\text{ [depósito metálico vermelho-brilhante no eletrodo]}$$

**Passo 3: Análise anódica (Ânodo, Polo $+$):**
- Disputa entre $\text{SO}_4^{2-}$ (ânion oxigenado) e $\text{OH}^-$.
- Pela regra de prioridade, o ânion oxigenado não descarrega. O íon hidróxido da água descarrega oxidando-se:
$$2\,\text{OH}^-_{(aq)} \to \mathbf{\frac{1}{2}\,\text{O}_{2(g)}}\uparrow + \text{H}_2\text{O}_{(l)} + 2\,e^-$$

**Passo 4: Comportamento da solução residual:**
O cátion $\text{Cu}^{2+}$ e o ânion $\text{OH}^-$ foram consumidos. Restaram no meio os íons $\text{H}^+$ e $\text{SO}_4^{2-}$, transformando gradativamente a solução em **ácido sulfúrico ($\text{H}_2\text{SO}_4$)**, com desbotamento da cor azul e queda contínua do pH ($pH < 2$).

### Exemplo 2: A Eletrólise da Água Acidulada
Ao tentar eletrolisar água pura, a corrente elétrica não flui satisfatoriamente devido à condutividade quase nula da água desionizada ($[\text{H}^+] = [\text{OH}^-] = 10^{-7}\,\text{mol/L}$). Adiciona-se uma pequena quantidade de ácido sulfúrico ($\text{H}_2\text{SO}_4$) para acidular a água.

**Análise dos Produtos:**
- No cátodo: íons $\text{H}^+$ descarregam gerando gás hidrogênio:
  $$4\,\text{H}^+ + 4\,e^- \to 2\,\text{H}_{2(g)}$$
- No ânodo: os ânions $\text{SO}_4^{2-}$ não descarregam; a água oxida liberando gás oxigênio:
  $$2\,\text{H}_2\text{O} \to \text{O}_{2(g)} + 4\,\text{H}^+ + 4\,e^-$$
- **Reação Líquida:**
  $$2\,\text{H}_2\text{O}_{(l)} \xrightarrow{\text{eletricidade}} 2\,\text{H}_{2(g)} + \text{O}_{2(g)}$$
Constata-se com rigor estequiométrico que o volume gasoso de hidrogênio recolhido no cátodo é **rigorosamente o dobro do volume de oxigênio** recolhido no ânodo ($V_{\text{H}_2} = 2 \times V_{\text{O}_2}$).

## Erros Comuns

| Concepção Incorreta | Realidade Físico-Química e Justificativa Teórica |
| :--- | :--- |
| Supor que seja possível produzir sódio ou potássio metálico por eletrólise de suas soluções aquosas salinas. | Em meio aquoso, o íon $\text{H}^+$ da água possui prioridade de redução absoluta sobre os cátions alcalinos. A eletrólise aquosa de $\text{NaCl}$ produz gás hidrogênio ($\text{H}_2$), e jamais sódio metálico. Para obter sódio, deve-se realizar eletrólise **ígnea**. |
| Achar que o ânodo de uma célula eletrolítica seja polo negativo como nas pilhas. | Na eletrólise, o ânodo é forçado a doar elétrons conectando-se ao terminal positivo da fonte externa; portanto, o ânodo é o **polo positivo ($+$)** da célula eletrolítica. |
| Imaginar que ânions oxigenados como nitrato ($\text{NO}_3^-$) e sulfato ($\text{SO}_4^{2-}$) oxidem liberando óxidos gasosos no ânodo aquoso. | Esses ânions possuem o átomo central no estado de oxidação máximo. Eles não sofrem oxidação em meio aquoso; quem oxida obrigatoriamente é a água, gerando gás oxigênio ($\text{O}_2$). |
| Esquecer que a eletrólise é um processo não espontâneo que exige tensão mínima externa. | A eletrólise só se inicia se a fonte externa aplicar uma voltagem estritamente superior ao módulo da fem da reação não espontânea ($\Delta E_{\text{ext}} > |\Delta E^\circ_{\text{célula}}|$), superando também os sobrepotenciais de ativação dos eletrodos. |
| Confundir o destino dos gases gerados na eletrólise da água. | O hidrogênio gasoso ($\text{H}_2$) desprende-se exclusivamente no **cátodo (polo $-$)** por redução; o oxigênio gasoso ($\text{O}_2$) desprende-se no **ânodo (polo $+$)** por oxidação. |

## Conexões Interdisciplinares

### 1. Economia Circular e Mineração Verde: O Refino Eletrolítico do Cobre
O cobre extraído dos minérios de flotação (calcopirita) possui cerca de $98\text{ a }99\%$ de pureza, denominado *cobre blister*. Essa pequena quantidade de impurezas (ferro, níquel, prata, ouro e platina) degrada severamente a condutividade elétrica do metal, tornando-o imprestável para a confecção de cabos elétricos de alta fidelidade e transformadores. No **refino eletrolítico industrial**:
- O ânodo é moldado como uma espessa placa impura de cobre blister.
- O cátodo consiste em uma folha ultrafina de cobre de alta pureza.
- O eletrólito é uma solução aquosa acidulada de $\text{CuSO}_4$.
Ao aplicar uma voltagem criteriosamente controlada, o cobre impuro e metais menos nobres (Fe, Ni) oxidam-se no ânodo passando para a solução. Contudo, no cátodo, apenas os íons $\text{Cu}^{2+}$ possuem potencial para reduzir, depositando-se em camadas perfeitas com pureza de $99{,}99\%$. Os metais nobres insolúveis presentes no blister (prata, ouro e platina) não oxidam e precipitam no fundo da cuba como a valiosíssima *lama anódica*, cuja comercialização paga todos os custos operacionais da refinaria eletrolítica.

### 2. Engenharia Aeroespacial e Submarinos Nucleares: Geradores Eletrolíticos de Oxigênio
Em submarinos nucleares que realizam patrulhas de patrulhamento imersas por meses ininterruptos sem vir à superfície, e na Estação Espacial Internacional (ISS), o oxigênio respirado pelas tripulações é gerado continuamente por cubas de eletrólise da água desionizada (sistema OGS - Oxygen Generation System). A energia elétrica abundante gerada pelos reatores atômicos ou pelos painéis solares espaciais quebra moléculas de água coletadas do suor e da urina reciclada dos astronautas, canalizando o oxigênio para a atmosfera da estação e expelindo o hidrogênio excedente para o espaço.

### 3. Geopolítica Energética e o Hidrogênio Verde
Na descarbonização da economia global para frear o aquecimento planetário, o "hidrogênio verde" desponta como o combustível limpo do futuro. Diferente do hidrogênio cinza (obtido por reforma a vapor do gás natural com emissão massiva de $\text{CO}_2$), o hidrogênio verde é produzido exclusivamente pela eletrólise da água alimentada por parques de energia eólica e usinas solares fotovoltaicas. Quando utilizado posteriormente em células a combustível, fecha um ciclo energético com pegada de carbono zero.

## Resumo para Revisão

- **Eletrólise:** Processo redox forçado e não espontâneo ($\Delta G > 0$) no qual energia elétrica é convertida em energia química através de corrente contínua externa.
- **Convenção de Polos:**
  - **Cátodo:** Polo negativo ($-$), local de **Redução**. Cátions migram para ele.
  - **Ânodo:** Polo positivo ($+$), local de **Oxidação**. Ânions migram para ele.
- **Eletrólise Ígnea:** Realizada com composto iônico puro fundido, sem água. Os próprios íons do sal descarregam (ex: $\text{NaCl}$ fundido gera $\text{Na}$ líquido no cátodo e $\text{Cl}_2$ gás no ânodo).
- **Eletrólise Aquosa:** Competição obrigatória entre os íons do soluto e os íons $\text{H}^+$ e $\text{OH}^-$ da autoionização da água.
- **Prioridade Catódica (Redução):**
  - Família 1, 2 e $\text{Al}^{3+}$ **não descarregam** $\implies$ a água descarrega: $2\text{H}^+ + 2e^- \to \text{H}_2$.
  - Demais cátions metálicos ($\text{Cu}^{2+}, \text{Ag}^+, \text{Ni}^{2+}$) descarregam formando metal sólido.
- **Prioridade Anódica (Oxidação):**
  - Fluoreto e Ânions Oxigenados ($\text{SO}_4^{2-}, \text{NO}_3^-$) **não descarregam** $\implies$ a água oxida: $2\text{OH}^- \to \frac{1}{2}\text{O}_2 + \text{H}_2\text{O} + 2e^-$.
  - Ânions não oxigenados ($\text{Cl}^-, \text{Br}^-, \text{I}^-$) descarregam formando halogênios gasosos ou líquidos.
- **Processo Cloro-Álcali ($\text{NaCl}$ aquoso):** Gera gás hidrogênio ($\text{H}_2$) no cátodo, gás cloro ($\text{Cl}_2$) no ânodo e soda cáustica ($\text{NaOH}$) na solução residual.

## Referências

- ATKINS, Peter; JONES, Loretta; LAVERMAN, Leroy. **Princípios de Química**: Questionando a vida moderna e o meio ambiente. 7. ed. Porto Alegre: Bookman, 2018.
- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**: Ensino Médio — Área de Ciências da Natureza e suas Tecnologias. Brasília: MEC, 2018.
- BROWN, Theodore L. et al. **Química**: A Ciência Central. 13. ed. São Paulo: Pearson Education do Brasil, 2016.
- CHANG, Raymond; GOLDSBY, Kenneth A. **Química**. 11. ed. Porto Alegre: AMGH, 2013.
- FELTRE, Ricardo. **Química**: Físico-Química. v. 2. 6. ed. São Paulo: Moderna, 2004.
- RUSSELL, John B. **Química Geral**. 2. ed. São Paulo: Makron Books, 1994. v. 2.

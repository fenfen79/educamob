---
série: "2ª Série"
disciplina: "Química"
unidade_temática: "Equilíbrios Heterogêneos e Produto de Solubilidade"
objeto_de_conhecimento: "Efeito do Íon Comum na Solubilidade, Critérios de Precipitação e Precipitação Fracionada"
habilidades: "EM13CNT101, EM13CNT301, EM13CNT302"
pré-requisitos: "Solubilidade e Produto de Solubilidade Kps (qui2-c12-obj1-solubilidade-produto-solubilidade-kps.md)"
nível_dificuldade: "Avançado"
tempo_estimado_de_leitura: "35 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Efeito do Íon Comum", "Critério de Precipitação", "Quociente de Solubilidade Qps", "Produto Iônico PI", "Precipitação Fracionada", "Separação Qualitativa de Cátions", "Tratamento de Efluentes", "Dissolução de Precipitados"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); FELTRE, Ricardo. Química: Físico-Química (Volume 2). Moderna, 2004; ATKINS, Peter; JONES, Loretta. Princípios de Química. Bookman, 2018; BROWN, Theodore L. et al. Química: A Ciência Central. Pearson, 2016; SKOOG, Douglas A. et al. Fundamentos de Química Analítica. Cengage, 2014."
---

# Efeito do Íon Comum na Solubilidade, Critérios de Precipitação e Precipitação Fracionada

## Conceitos

### 1. O Efeito do Íon Comum em Equilíbrios Heterogêneos
O **efeito do íon comum** é a aplicação direta e rigorosa do Princípio de Le Chatelier aos equilíbrios de solubilidade de sais pouco solúveis. Ele descreve a expressiva **redução da solubilidade molar ($S$) de um eletrólito pouco solúvel quando a dissolução é realizada em uma solução que já contenha um dos íons constituintes de sua rede cristalina** (Feltre, 2004, p. 334).

Considere o equilíbrio heterogêneo de saturação do cloreto de prata em água pura:
$$\text{AgCl}_{(s)} \rightleftharpoons \text{Ag}^+_{(aq)} + \text{Cl}^-_{(aq)} \quad (K_{ps} = [\text{Ag}^+][\text{Cl}^-] = 1{,}8 \times 10^{-10})$$
Em água pura a $25\,^\circ\text{C}$, a solubilidade molar do sal é $S = \sqrt{K_{ps}} \approx 1{,}34 \times 10^{-5}\,\text{mol/L}$.

Se tentarmos dissolver cloreto de prata em uma solução aquosa de cloreto de sódio ($\text{NaCl}$) $0{,}10\,\text{mol/L}$:
- A solução já possui uma concentração volumosa prévia de íons cloreto provenientes do eletrólito forte: $[\text{Cl}^-]_{\text{inicial}} = 0{,}10\,\text{mol/L}$.
- Para que o produto $[\text{Ag}^+][\text{Cl}^-]$ permaneça igual à constante termodinâmica invariável $K_{ps}$, a concentração de equilíbrio de íons $\text{Ag}^+$ deve satisfazer:
$$[\text{Ag}^+] = \frac{K_{ps}}{[\text{Cl}^-]} = \frac{1{,}8 \times 10^{-10}}{0{,}10} = 1{,}8 \times 10^{-9}\,\text{mol/L}$$
- A nova solubilidade do $\text{AgCl}$ despencou de $1{,}34 \times 10^{-5}\,\text{mol/L}$ para meros $1{,}8 \times 10^{-9}\,\text{mol/L}$ — uma redução colossal de quase dez mil vezes na capacidade de dissolução. O íon comum adicionado empurrou o equilíbrio violentamente para a esquerda, precipitando o sal sólido.

### 2. O Quociente de Reação Iônico ($Q_{ps}$ ou Produto Iônico $PI$)
No laboratório químico e em processos industriais, frequentemente misturam-se duas soluções aquosas contendo íons que potencialmente podem formar um precipitado insolúvel. Para prever teoricamente se haverá ou não a separação de uma fase sólida precipitada, utiliza-se o conceito de **Quociente de Reação Iônico ($Q_{ps}$)**, comumente denominado na literatura brasileira por **Produto Iônico ($PI$)**.

Para um sal genérico $A_x B_y$:
$$A_x B_{y(s)} \rightleftharpoons x\,A^{y+}_{(aq)} + y\,B^{x-}_{(aq)}$$
O Produto Iônico é calculado aplicando-se as concentrações instantâneas reais dos íons logo após a mistura das alíquotas (levando em conta a diluição mútua pelo novo volume total):
$$PI = [A^{y+}]_{\text{mistura}}^x \cdot [B^{x-}]_{\text{mistura}}^y$$

### 3. Os Critérios Termodinâmicos de Precipitação
A comparação entre o valor numérico do Produto Iônico ($PI$) e a constante termodinâmica do Produto de Solubilidade ($K_{ps}$) fornece o diagnóstico exato do estado físico-químico do sistema:

1. **$PI < K_{ps}$ (Solução Não Saturada ou Insaturada):**
   - As concentrações iônicas no meio encontram-se aquém do limite termodinâmico de saturação.
   - **Comportamento:** Não há formação de corpo de fundo. Se houver sólido adicionado, ele se dissolverá até que $PI = K_{ps}$ ou até ser completamente consumido.
2. **$PI = K_{ps}$ (Solução Saturada sem Precipitado):**
   - O sistema encontra-se no limiar exato do equilíbrio dinâmico de saturação.
   - **Comportamento:** A solução contém a quantidade máxima possível de matéria dissolvida sem formar precipitado espontâneo macroscopicamente visível.
3. **$PI > K_{ps}$ (Solução Supersaturada / Precipitação Imediata):**
   - A quantidade momentânea de íons na mistura excede a capacidade termodinâmica de solvatação do líquido solvente.
   - **Comportamento:** O sistema é termodinamicamente instável. Ocorre a precipitação espontânea e imediata do sal sólido ($A_x B_{y(s)}$) até que o excesso de matéria seja expelido para o corpo de fundo e as concentrações iônicas residuais satisfaçam $PI = K_{ps}$.

### 4. A Técnica de Precipitação Fracionada Seletiva
A **precipitação fracionada** é uma metodologia analítica e industrial de separação na qual um único reagente precipitante é adicionado gota a gota a uma solução que contém uma mistura de dois ou mais cátions (ou ânions), provocando a precipitação sequencial e seletiva de um íon quase que totalmente antes que o próximo íon comece a precipitar (Skoog et al., 2014, p. 380).

#### O Fundamento Teórico da Separação
Considere uma solução que contenha uma mistura equimolar de íons iodeto ($\text{I}^-$) e íons cloreto ($\text{Cl}^-$) a $0{,}10\,\text{mol/L}$ cada. Goteja-se lentamente uma solução concentrada de nitrato de prata ($\text{AgNO}_3$):
- Dados de $K_{ps}$ a $25\,^\circ\text{C}$:
  - $\text{AgI}$: $K_{ps} = 8{,}3 \times 10^{-17}$
  - $\text{AgCl}$: $K_{ps} = 1{,}8 \times 10^{-10}$

**Cálculo da concentração de $\text{Ag}^+$ necessária para iniciar a precipitação de cada sal:**
1. Para iniciar a precipitação de $\text{AgI}$:
$$[\text{Ag}^+]_{\text{início AgI}} = \frac{K_{ps}(\text{AgI})}{[\text{I}^-]} = \frac{8{,}3 \times 10^{-17}}{0{,}10} = 8{,}3 \times 10^{-16}\,\text{mol/L}$$
2. Para iniciar a precipitação de $\text{AgCl}$:
$$[\text{Ag}^+]_{\text{início AgCl}} = \frac{K_{ps}(\text{AgCl})}{[\text{Cl}^-]} = \frac{1{,}8 \times 10^{-10}}{0{,}10} = 1{,}8 \times 10^{-9}\,\text{mol/L}$$

**Análise do Processo de Fracionamento:**
Conforme os íons $\text{Ag}^+$ são adicionados à solução, no instante infinitesimal em que $[\text{Ag}^+]$ atinge $8{,}3 \times 10^{-16}\,\text{mol/L}$, o precipitado amarelo brilhante de $\text{AgI}$ começa a se formar. Para que o $\text{AgCl}$ branco comece a precipitar, a concentração de $\text{Ag}^+$ livre precisa subir mais de um milhão de vezes, atingindo $1{,}8 \times 10^{-9}\,\text{mol/L}$. 

No instante exato em que o $\text{AgCl}$ estiver na iminência de precipitar ($[\text{Ag}^+] = 1{,}8 \times 10^{-9}\,\text{mol/L}$), a concentração residual de íons iodeto remanescentes na solução será de:
$$[\text{I}^-]_{\text{residual}} = \frac{K_{ps}(\text{AgI})}{[\text{Ag}^+]} = \frac{8{,}3 \times 10^{-17}}{1{,}8 \times 10^{-9}} \approx 4{,}6 \times 10^{-8}\,\text{mol/L}$$

Como a concentração inicial de $\text{I}^-$ era $0{,}10\,\text{mol/L}$, a porcentagem de iodeto não precipitada é:
$$\%\text{ I}^-_{\text{remanescente}} = \frac{4{,}6 \times 10^{-8}}{0{,}10} \times 100 \approx 0{,}000046\%$$
Mais de $99{,}999\%$ de todo o iodeto foi isolado e decantado com sucesso na fase sólida antes que o primeiro cristal de cloreto de prata se formasse, constituindo uma separação analítica de pureza praticamente quantitativa.

### 5. Mecanismos de Dissolução de Precipitados
Muitos precipitados insolúveis podem ser solubilizados e redissolvidos deslocando-se seu equilíbrio heterogêneo de saturação pela remoção seletiva de um de seus íons constituintes em solução aquosa. Os dois mecanismos fundamentais são:

1. **Dissolução por Formação de Eletrólito Fraco ou Ácido (Efeito de pH):**
   - Sais de ácidos fracos (como carbonatos, sulfetos e fosfatos) dissolvem-se facilmente em meio ácido forte.
   - Ao adicionar $\text{HCl}$ a uma suspensão de $\text{CaCO}_{3(s)}$:
   $$\text{CaCO}_{3(s)} \rightleftharpoons \text{Ca}^{2+}_{(aq)} + \text{CO}^{2-}_{3(aq)}$$
   $$\text{CO}^{2-}_{3(aq)} + 2\,\text{H}^+_{(aq)} \to \text{H}_2\text{CO}_{3(aq)} \to \text{H}_2\text{O}_{(l)} + \text{CO}_{2(g)}\uparrow$$
   A reação paralela dos íons $\text{H}^+$ consome os ânions carbonato livres, reduzindo $[\text{CO}_3^{2-}]$ e tornando $PI < K_{ps}$, forçando o sólido a dissolver-se totalmente.
2. **Dissolução por Formação de Íons Complexos Solúveis:**
   - Adicionando-se ligantes como amônia ($\text{NH}_3$) ou cianeto ($\text{CN}^-$) a precipitados de metais de transição:
   $$\text{AgCl}_{(s)} + 2\,\text{NH}_{3(aq)} \rightleftharpoons [\text{Ag}(\text{NH}_3)_2]^+_{(aq)}\text{ [diaminprata (solúvel)]} + \text{Cl}^-_{(aq)}$$
   A formação do complexo estável consome os cátions $\text{Ag}^+$ livres, destruindo a saturação e dissolvendo o precipitado.

## Exemplos (Na Prática)

### Exemplo 1: Verificação Numérica de Formação de Precipitado
Misturam-se $100\,\text{mL}$ de uma solução aquosa de nitrato de chumbo(II), $\text{Pb(NO}_3)_2$, $0{,}020\,\text{mol/L}$ com $100\,\text{mL}$ de iodeto de potássio, $\text{KI}$, $0{,}010\,\text{mol/L}$. Verificar se haverá precipitação de iodeto de chumbo(II), $\text{PbI}_2$. Dado: $K_{ps}(\text{PbI}_2) = 7{,}1 \times 10^{-9}$ a $25\,^\circ\text{C}$.

**Passo 1: Calcular as concentrações iônicas no momento da mistura (considerando o volume final $V_f = 100 + 100 = 200\,\text{mL}$):**
O volume dobrou; logo, as concentrações molares caem pela metade (fator de diluição $2$):
$$[\text{Pb}^{2+}] = \frac{0{,}020\,\text{mol/L} \times 100\,\text{mL}}{200\,\text{mL}} = 0{,}010\,\text{mol/L} = 1{,}0 \times 10^{-2}\,\text{mol/L}$$
$$[\text{I}^-] = \frac{0{,}010\,\text{mol/L} \times 100\,\text{mL}}{200\,\text{mL}} = 0{,}0050\,\text{mol/L} = 5{,}0 \times 10^{-3}\,\text{mol/L}$$

**Passo 2: Montar a expressão do Produto Iônico ($PI$):**
O equilíbrio heterogêneo de solubilidade do $\text{PbI}_2$ é:
$$\text{PbI}_{2(s)} \rightleftharpoons \text{Pb}^{2+}_{(aq)} + 2\,\text{I}^-_{(aq)}$$
$$PI = [\text{Pb}^{2+}][\text{I}^-]^2$$

**Passo 3: Calcular o valor numérico de $PI$ e confrontar com $K_{ps}$:**
$$PI = (1{,}0 \times 10^{-2}) \times (5{,}0 \times 10^{-3})^2 = (1{,}0 \times 10^{-2}) \times (2{,}5 \times 10^{-5}) = 2{,}5 \times 10^{-7}$$
Comparando:
$$PI = 2{,}5 \times 10^{-7} \quad \text{e} \quad K_{ps} = 7{,}1 \times 10^{-9}$$
Como $PI > K_{ps}$, a mistura é instável e **haverá precipitação imediata** de $\text{PbI}_2$, formando um belo precipitado amarelo dourado característico ("chuva de ouro").

### Exemplo 2: Solubilidade do Sulfato de Cálcio com Íon Comum
O $K_{ps}$ do sulfato de cálcio ($\text{CaSO}_4$) é $2{,}4 \times 10^{-5}$ a $25\,^\circ\text{C}$. Calcular sua solubilidade molar em uma solução de sulfato de sódio ($\text{Na}_2\text{SO}_4$) $0{,}050\,\text{mol/L}$.

**Passo 1: Escrever as espécies presentes:**
$\text{Na}_2\text{SO}_4$ é eletrólito forte solúvel: $[\text{SO}_4^{2-}]_{\text{inicial}} = 0{,}050\,\text{mol/L}$.
$$\text{CaSO}_{4(s)} \rightleftharpoons \text{Ca}^{2+}_{(aq)} + \text{SO}^{2-}_{4(aq)}$$
- $[\text{Ca}^{2+}] = S'$
- $[\text{SO}_4^{2-}] = 0{,}050 + S'$

**Passo 2: Resolver a aproximação:**
Como $K_{ps}$ é pequeno, $S' \ll 0{,}050 \implies 0{,}050 + S' \approx 0{,}050$:
$$K_{ps} = [\text{Ca}^{2+}][\text{SO}_4^{2-}] \implies 2{,}4 \times 10^{-5} = S' \times 0{,}050$$
$$S' = \frac{2{,}4 \times 10^{-5}}{0{,}050} = 4{,}8 \times 10^{-4}\,\text{mol/L}$$
Em água pura a solubilidade seria $S = \sqrt{2{,}4 \times 10^{-5}} \approx 4{,}9 \times 10^{-3}\,\text{mol/L}$. A presença do sulfato reduziu a solubilidade do sal em mais de 10 vezes.

## Erros Comuns

| Concepção Incorreta | Realidade Físico-Química e Justificativa Teórica |
| :--- | :--- |
| Calcular o Produto Iônico ($PI$) utilizando as concentrações das soluções originais sem considerar a diluição do volume total misturado. | Ao misturar duas soluções, os volumes somam-se. Deve-se obrigatoriamente recalcular a concentração de cada íon no volume final ($c_1 V_1 = c_f V_f$) antes de inseri-las na fórmula de $PI$. |
| Achar que o sal com o menor valor de $K_{ps}$ sempre precipita primeiro na precipitação fracionada. | A ordem de precipitação depende da concentração inicial dos íons e da concentração mínima necessária do reagente precipitante ($[\text{agente}] = \sqrt[y]{K_{ps}/[\text{íon}]^x}$), e não apenas do $K_{ps}$ absoluto. |
| Supor que a adição de um íon comum altere o valor numérico da constante $K_{ps}$. | O $K_{ps}$ é rigorosamente constante a uma dada temperatura. A adição do íon comum reduz a concentração do outro íon em equilíbrio para manter o produto estritamente invariável. |
| Esquecer de elevar a concentração ao expoente estequiométrico no cálculo do $PI$. | No produto iônico do $\text{PbI}_2$, o termo $[\text{I}^-]$ deve ser elevado ao quadrado ($[\text{Pb}^{2+}][\text{I}^-]^2$), exatamente como na expressão de $K_{ps}$. |
| Considerar que um precipitado nunca pode ser redissolvido quimicamente. | Precipitados dissolvem-se quando uma reação química paralela (como variação de pH ou complexação) sequestra íons livres do meio aquoso, forçando $PI < K_{ps}$. |

## Conexões Interdisciplinares

### 1. Engenharia Ambiental: Descontaminação de Metais Pesados em Efluentes Industriais
A galvanoplastia e indústrias metalúrgicas geram efluentes tóxicos ricos em cátions pesados como cádmio ($\text{Cd}^{2+}$), chumbo ($\text{Pb}^{2+}$), níquel ($\text{Ni}^{2+}$) e cromo ($\text{Cr}^{3+}$). O método primário de remediação baseia-se na precipitação fracionada por ajuste de pH com hidróxido de sódio ou cal:
$$\text{M}^{2+}_{(aq)} + 2\,\text{OH}^-_{(aq)} \rightleftharpoons \text{M(OH)}_{2(s)}$$
Controlando-se o pH do reator entre $8{,}5$ e $10{,}5$, os produtos iônicos de todos os hidróxidos metálicos superam largamente seus $K_{ps}$ ($10^{-14}$ a $10^{-30}$), precipitando mais de $99{,}9\%$ dos metais nocivos na forma de lodos pesados insolúveis, que são decantados e filtrados antes do descarte seguro do efluente nos cursos d'água.

### 2. Geologia e Espeleologia: A Formação de Estalactites e Estalagmites
O equilíbrio heterogêneo de precipitação do carbonato de cálcio com íons bicarbonato em cavernas cársticas exemplifica a dinâmica de $PI$ versus $K_{ps}$:
$$\text{Ca}^{2+}_{(aq)} + 2\,\text{HCO}^-_{3(aq)} \rightleftharpoons \text{CaCO}_{3(s)}\text{ [calcita]} + \text{CO}_{2(g)}\uparrow + \text{H}_2\text{O}_{(l)}$$
Ao pingar no teto da caverna, a gota de água subterrânea perde $\text{CO}_2$ para a atmosfera interna da gruta. A perda do gás carbônico desloca a reação para a direita, elevando a concentração do íon carbonato de tal forma que $PI > K_{ps}(\text{CaCO}_3)$. Ocorre a precipitação infinitesimal de cristais de calcita milímetro a milímetro ao longo de séculos, esculpindo os espeleotemas geológicos.

### 3. Nefrologia e Fisiologia Médica: A Patogênese dos Cálculos Renais
Mais de $80\%$ de todos os casos de litíase renal (pedras nos rins) são constituídos por cristais insolúveis de oxalato de cálcio mono-hidratado ($\text{CaC}_2\text{O}_4\cdot\text{H}_2\text{O}$, $K_{ps} \approx 2{,}3 \times 10^{-9}$). Na urina normal, inibidores biológicos (como o citrato e o magnésio) formam complexos solúveis que sequestram cálcio livre. Contudo, em estados de desidratação crônica com baixa ingestão hídrica, a concentração urinária de íons $\text{Ca}^{2+}$ e $\text{C}_2\text{O}_4^{2-}$ eleva-se vertiginosamente. Quando o Produto Iônico ultrapassa o limiar crítico de supersaturação ($PI > K_{ps}$), o oxalato de cálcio cristaliza-se espontaneamente nos túbulos coletores renais, agregando-se em cálculos dolorosos. O tratamento clínico profilático inclui hiper-hidratação para diluir os íons e administração de citrato de potássio para deslocar os equilíbrios de solubilidade.

## Resumo para Revisão

- **Efeito do Íon Comum:** Adição de um eletrólito contendo um íon idêntico a um dos íons do sal pouco solúvel desloca o equilíbrio para a formação de sólido ($\leftarrow$), reduzindo drasticamente a solubilidade molar ($S$).
- **Constante $K_{ps}$ Invariável:** O valor do $K_{ps}$ não muda com o íon comum; a concentração do contra-íon diminui na proporção exata para que o produto permaneça estritamente idêntico a $K_{ps}$.
- **Produto Iônico ($PI$ ou $Q_{ps}$):** Cálculo do produto das concentrações instantâneas dos íons na mistura:
  - $PI < K_{ps} \implies$ Solução insaturada (não há precipitação).
  - $PI = K_{ps} \implies$ Solução saturada no limiar de equilíbrio.
  - $PI > K_{ps} \implies$ Solução supersaturada (ocorre precipitação imediata).
- **Diluição Obrigatória:** Ao misturar soluções, as concentrações molares de todos os íons devem ser recalculadas considerando o novo volume final antes do cálculo de $PI$.
- **Precipitação Fracionada:** Adição de um reagente precipitante a uma mistura de íons provoca a precipitação sequencial do sal que atinge seu $K_{ps}$ sob a menor concentração do titulante.
- **Dissolução de Precipitados:** Concretizada via consumo químico de um dos íons da solução saturada por reação ácido-base ou formação de íons complexos solúveis.

## Referências

- ATKINS, Peter; JONES, Loretta; LAVERMAN, Leroy. **Princípios de Química**: Questionando a vida moderna e o meio ambiente. 7. ed. Porto Alegre: Bookman, 2018.
- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**: Ensino Médio — Área de Ciências da Natureza e suas Tecnologias. Brasília: MEC, 2018.
- BROWN, Theodore L. et al. **Química**: A Ciência Central. 13. ed. São Paulo: Pearson Education do Brasil, 2016.
- CHANG, Raymond; GOLDSBY, Kenneth A. **Química**. 11. ed. Porto Alegre: AMGH, 2013.
- FELTRE, Ricardo. **Química**: Físico-Química. v. 2. 6. ed. São Paulo: Moderna, 2004.
- SKOOG, Douglas A. et al. **Fundamentos de Química Analítica**. 9. ed. São Paulo: Cengage Learning, 2014.

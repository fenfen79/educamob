---
série: "1ª Série"
disciplina: "Química"
unidade_temática: "Estudo dos Gases"
objeto_de_conhecimento: "Leis Volumétricas, Volume Molar e Equação de Clapeyron"
habilidades: "EM13CNT101, EM13CNT301, EM13CNT302"
pré-requisitos: "Variáveis de Estado, Leis Físicas dos Gases e Teoria Cinética (qui1-c16-obj1-leis-fisicas-gases-equacao-geral.md)"
nível_dificuldade: "Intermediário"
tempo_estimado_de_leitura: "30 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Leis Volumétricas", "Gay-Lussac", "Hipótese de Avogadro", "Volume Molar", "CNPT", "Equação de Clapeyron", "Constante Universal dos Gases", "Gás Ideal"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); FELTRE, Ricardo. Química: Química Geral. Moderna, 2004; ATKINS, Peter; JONES, Loretta. Princípios de Química. Bookman, 2018; BROWN, Theodore L. et al. Química: A Ciência Central. Pearson, 2016; RUSSELL, John B. Química Geral. McGraw-Hill, 1994."
---

# Leis Volumétricas, Volume Molar e Equação de Clapeyron

## Conceitos

### 1. As Leis Volumétricas das Reações Químicas (Gay-Lussac, 1808)
No início do século XIX, enquanto cientistas como Proust e Lavoisier investigavam as leis ponderais com base na pesagem de massas sólidas, o químico francês **Joseph Louis Gay-Lussac** realizou ensaios pioneiros medindo os volumes de substâncias estritamente no estado gasoso durante reações químicas.

Ao manter a pressão e a temperatura constantes ao longo de todo o experimento, Gay-Lussac enunciou sua célebre **Lei Volumétrica**:
> *"Nas mesmas condições de temperatura e pressão, os volumes de todos os gases que participam de uma reação química (tanto os reagentes consumidos quanto os produtos formados) guardam entre si uma relação de números inteiros e pequenos."*

*Exemplo Experimental da Síntese da Água:*
$$2\,\text{H}_{2(g)} + 1\,\text{O}_{2(g)} \to 2\,\text{H}_2\text{O}_{(g)}\quad(T\text{ e }P\text{ constantes})$$
Ao medir os volumes gasosos:
- $2\,\text{litros de gás hidrogênio} + 1\,\text{litro de gás oxigênio} \to \mathbf{2\,litros\ de\ vapor\ d'\acute{a}gua}$ (e não 3 litros!).
- A relação entre os volumes consumidos e formados é de:
  $$\mathbf{2 : 1 : 2}$$
  Essa proporção é rigorosamente idêntica aos **coeficientes estequiométricos** inteiros da equação química balanceada! Nos gases, sob mesmas condições termodinâmicas, **a proporção volumétrica é a própria proporção molar**.

---

### 2. A Hipótese de Avogadro (1811)
Para solucionar o aparente enigma de por que $2\,\text{litros}$ de hidrogênio somados a $1\,\text{litro}$ de oxigênio geravam apenas $2\,\text{litros}$ de vapor d'água (e não 3 litros), o físico e químico italiano **Amedeo Avogadro** formulou em 1811 uma das premissas mais audaciosas e luminosas da história da ciência (Atkins; Jones, 2018, p. 150):

> *"Volumes iguais de quaisquer gases diferentes, quando medidos nas mesmíssimas condições de temperatura e pressão, encerram rigorosamente a **mesma quantidade de moléculas** (ou a mesma quantidade de matéria em mols)."*

Matematicamente:
$$\mathbf{V \propto n}\quad(T\text{ e }P\text{ constantes}) \iff \frac{V_1}{n_1} = \frac{V_2}{n_2}$$
Se tivermos um frasco de $10\,\text{litros}$ preenchido com gás hidrogênio ($\text{H}_2$) e outro frasco idêntico de $10\,\text{litros}$ com gás carbônico ($\text{CO}_2$), ambos sob $1\,\text{atm}$ e $25\,^\circ\text{C}$:
- Embora o frasco de $\text{CO}_2$ seja cerca de 22 vezes mais pesado na balança que o frasco de $\text{H}_2$ (pois as moléculas de $\text{CO}_2$ possuem massa individual maior), **ambos os recipientes contêm exatamente a mesmíssima quantidade de moléculas** em seu interior.

---

### 3. O Conceito Fundamental de Volume Molar ($V_m$)
A consequência física direta e inevitável da Hipótese de Avogadro é a existência do **Volume Molar**:
> *"Volume Molar ($V_m$) é o volume ocupado por exatamente **$1\,\text{mol}$ de qualquer substância no estado gasoso**, sob determinadas condições de temperatura e pressão."*

$$V_m = \frac{V}{n}\quad\left[\frac{\text{L}}{\text{mol}}\right]$$

#### A) O Volume Molar nas CNPT (Condições Normais de Temperatura e Pressão)
Nas CNPT clássicas consagradas na literatura brasileira ($T = 0\,^\circ\text{C} = 273,15\,\text{K}$ e $P = 1,0\,\text{atm} = 760\,\text{mmHg}$):
$$\mathbf{V_m\ (\text{CNPT}) = 22,4\,\text{L/mol}}$$
- *Nota Atualizada IUPAC:* Quando a pressão padrão é definida como exatamente $1\,\text{bar} = 100\,\text{kPa}$ a $0\,^\circ\text{C}$, o volume molar é de $22,71\,\text{L/mol}$. Contudo, na quase totalidade dos vestibulares tradicionais e do ENEM, adota-se o valor canônico de **$22,4\,\text{L/mol}$**.
- Isso significa que $1\,\text{mol}$ de qualquer gás ideal ($6,02 \times 10^{23}$ moléculas) ocupa invariavelmente $22,4\,\text{litros}$ nas CNPT:
  - $2,0\,\text{g de H}_2$ ($1\,\text{mol}$) ocupam $22,4\,\text{L}$ nas CNPT.
  - $32,0\,\text{g de O}_2$ ($1\,\text{mol}$) ocupam $22,4\,\text{L}$ nas CNPT.
  - $44,0\,\text{g de CO}_2$ ($1\,\text{mol}$) ocupam $22,4\,\text{L}$ nas CNPT.

#### B) O Volume Molar nas CPTP (Condições Ambientes de Temperatura e Pressão)
Em muitos ensaios cotidianos, opera-se a temperatura ambiente de $25\,^\circ\text{C}$ ($298\,\text{K}$) e pressão de $1,0\,\text{atm}$:
$$\mathbf{V_m\ (\text{CPTP ou Condi\c{c}\~oes Ambientes}) \approx 25,0\,\text{L/mol}}\quad(24,46\,\text{L/mol})$$

---

### 4. A Dedução da Equação de Estado de Clapeyron (1834)
O engenheiro e físico francês **Benoît Paul Émile Clapeyron** unificou com elegância matemática suprema as quatro leis experimentais dos gases (Boyle, Gay-Lussac, Charles e Avogadro) em uma única relação termodinâmica universal (Feltre, 2004, p. 240).

Sabemos que para uma amostra gasosa:
1. $V \propto \frac{1}{P}$ (Lei de Boyle)
2. $V \propto T$ (Lei de Charles)
3. $V \propto n$ (Hipótese de Avogadro)

Reunindo as proporcionalidades:
$$V \propto \frac{n \cdot T}{P} \implies \frac{P \cdot V}{n \cdot T} = R = \text{constante}$$
Chega-se à célebre **Equação de Estado de Clapeyron para os Gases Ideais**:
$$\mathbf{P \cdot V = n \cdot R \cdot T}$$

Como a quantidade de matéria é dada pela razão entre a massa em gramas e a massa molar ($n = m / M$), a equação pode ser escrita em sua poderosa forma expandida:
$$\mathbf{P \cdot V = \frac{m}{M} \cdot R \cdot T}$$

---

### 5. Os Valores da Constante Universal dos Gases Perfeitos ($R$)
O valor numérico da constante universal $R$ depende exclusivamente das unidades de medida empregadas para pressão e volume:

1. **Quando a Pressão está em atmosferas ($\text{atm}$) e o Volume em litros ($\text{L}$):**
   Calculando para $1\,\text{mol}$ nas CNPT ($P = 1\,\text{atm}, V = 22,414\,\text{L}, T = 273,15\,\text{K}$):
   $$R = \frac{1\,\text{atm} \times 22,414\,\text{L}}{1\,\text{mol} \times 273,15\,\text{K}} \approx \mathbf{0,082057\,\frac{atm \cdot L}{mol \cdot K}} \approx \mathbf{0,082\,\frac{atm \cdot L}{mol \cdot K}}$$
2. **Quando a Pressão está em milímetros de mercúrio ($\text{mmHg}$) e o Volume em litros ($\text{L}$):**
   $$R = \frac{760\,\text{mmHg} \times 22,414\,\text{L}}{1\,\text{mol} \times 273,15\,\text{K}} \approx \mathbf{62,3\,\frac{mmHg \cdot L}{mol \cdot K}}$$
3. **No Sistema Internacional de Unidades (SI — Pressão em Pascal $\text{N/m}^2$ e Volume em $\text{m}^3$):**
   $$R \approx \mathbf{8,314\,\frac{J}{mol \cdot K}}\quad\left(\text{onde }1\,\text{J} = 1\,\text{Pa}\cdot\text{m}^3\right)$$

---

## Exemplos (Na Prática)

### Exemplo 1: Cálculo da Massa Molar de um Gás Desconhecido em Laboratório
Em um ensaio de identificação de compostos orgânicos voláteis, uma amostra pura de vapor foi introduzida em um balão de vidro de volume fixo igual a $0,82\,\text{litros}$. A $127\,^\circ\text{C}$, o manômetro registrou a pressão interna de $2,0\,\text{atm}$. Sabendo que a pesagem na balança analítica revelou que a massa de gás injetada foi de exatamente $4,40\,\text{gramas}$, determine a massa molar desse gás e sugira sua identidade molecular. Dado: $R = 0,082\,\text{atm}\cdot\text{L}/(\text{mol}\cdot\text{K})$.

**Resolução Passo a Passo:**
1. **Conversão da Temperatura para a Escala Absoluta:**
   $$T = 127 + 273 = \mathbf{400\,K}$$
2. **Identificação dos Dados:**
   - $P = 2,0\,\text{atm}$
   - $V = 0,82\,\text{L}$
   - $m = 4,40\,\text{g}$
   - $R = 0,082\,\text{atm}\cdot\text{L}/(\text{mol}\cdot\text{K})$
   - $T = 400\,\text{K}$
   - $M = ?$
3. **Aplicação da Equação de Clapeyron Expandida:**
   $$P \cdot V = \frac{m}{M} \cdot R \cdot T$$
   $$2,0 \times 0,82 = \frac{4,40}{M} \times 0,082 \times 400$$
4. **Resolução Algébrica:**
   $$1,64 = \frac{4,40}{M} \times 32,8$$
   $$1,64 \times M = 144,32$$
   $$M = \frac{144,32}{1,64} = \mathbf{88,0\,g/mol}$$
- **Conclusão:** A massa molar do gás é de **$88,0\,\text{g/mol}$**, correspondendo perfeitamente, por exemplo, à molécula do solvente orgânico acetato de etila ($\text{C}_4\text{H}_8\text{O}_2$, com $MM = 88\,\text{g/mol}$) ou do gás butano fluorado.

---

### Exemplo 2: Cálculo do Volume de Gás Desprendido em Reação Fora das CNPT
Determine o volume de gás dióxido de carbono ($\text{CO}_2$) medido a $27\,^\circ\text{C}$ e $3,0\,\text{atm}$ que é liberado pela combustão completa de $46,0\,\text{gramas}$ de etanol líquido $(\text{C}_2\text{H}_5\text{OH})$. Dados: $M(\text{etanol}) = 46,0\,\text{g/mol}$; $R = 0,082\,\text{atm}\cdot\text{L}/(\text{mol}\cdot\text{K})$.

**Resolução Passo a Passo:**
1. **Equação Química Balanceada da Combustão:**
   $$\text{C}_2\text{H}_5\text{OH}_{(l)} + 3\,\text{O}_{2(g)} \to \mathbf{2\,CO_{2(g)}} + 3\,\text{H}_2\text{O}_{(g)}$$
2. **Estequiometria em Mols:**
   - Massa de etanol: $m = 46,0\,\text{g} \implies n = \frac{46,0}{46,0} = 1,0\,\text{mol de etanol}$.
   - Pela proporção da equação balanceada: $1,0\,\text{mol de etanol}$ produz exatamente **$2,0\,\text{mols de CO}_2$** ($n = 2,0\,\text{mol}$).
3. **Como as condições NÃO são as CNPT ($27\,^\circ\text{C} \ne 0\,^\circ\text{C}$ e $3,0\,\text{atm} \ne 1,0\,\text{atm}$), NÃO se pode usar $22,4\,\text{L/mol}$!**
   - Deve-se aplicar a Equação de Clapeyron:
   - $T = 27 + 273 = 300\,\text{K}$.
   - $P = 3,0\,\text{atm}$; $n = 2,0\,\text{mols}$; $R = 0,082$.
   $$P \cdot V = n \cdot R \cdot T$$
   $$3,0 \times V = 2,0 \times 0,082 \times 300$$
   $$3,0 \times V = 49,2 \implies V = \frac{49,2}{3,0} = \mathbf{16,4\,litros}$$
- **Conclusão:** O volume de $\text{CO}_2$ gerado é de exatamente **$16,4\,\text{litros}$**.

---


---

### Exemplo 3: Determinação Experimental da Massa Molar de um Gás pelo Método de Dumas
No século XIX, o químico francês Jean-Baptiste Dumas desenvolveu um método elegante para determinar a massa molecular de substâncias voláteis no estado de vapor. Um experimentador introduziu uma amostra de um hidrocarboneto líquido desconhecido em um balão de vidro de volume interno calibrado em $410\,\text{mL}$. 

O balão foi imerso em banho de água fervente a $100\,^\circ\text{C}$ sob pressão barométrica de $1,0\,\text{atm}$ até que todo o líquido evaporasse, expulsando o ar e preenchendo completamente o frasco com vapor. O bulbo foi lacrado, resfriado e pesado, revelando que a massa de vapor aprisionado correspondia a exatamente $0,75\,\text{g}$.
Dado: $R = 0,082\,\text{atm}\cdot\text{L}\cdot\text{mol}^{-1}\cdot\text{K}^{-1}$. Determine a massa molar ($M$) desse hidrocarboneto e identifique se ele pode ser o propano ($\text{C}_3\text{H}_8 = 44\,\text{g/mol}$) ou o butano ($\text{C}_4\text{H}_{10} = 58\,\text{g/mol}$).

**Resolução Passo a Passo:**
1. **Compatibilização das grandezas e unidades:**
   - Pressão: $P = 1,0\,\text{atm}$.
   - Volume: $V = 410\,\text{mL} = 0,410\,\text{L}$.
   - Temperatura: $T = 100 + 273 = 373\,\text{K}$.
   - Massa do vapor: $m = 0,75\,\text{g}$.
2. **Aplicação da Equação de Clapeyron com desmembramento de massa:**
   $$P \cdot V = n \cdot R \cdot T \implies P \cdot V = \frac{m}{M} \cdot R \cdot T$$
   Isolando a massa molar ($M$):
   $$\mathbf{M = \frac{m \cdot R \cdot T}{P \cdot V}}$$
3. **Substituição dos valores numéricos:**
   $$M = \frac{0,75 \cdot 0,082 \cdot 373}{1,0 \cdot 0,410}$$
   $$M = \frac{22,9395}{0,410} \approx \mathbf{55,95\,g/mol} \approx \mathbf{56\,g/mol}$$
4. **Análise Comparativa:**
   - Massa molar teórica do propano ($\text{C}_3\text{H}_8$): $3(12) + 8(1) = 44\,\text{g/mol}$.
   - Massa molar teórica do butano ($\text{C}_4\text{H}_{10}$): $4(12) + 10(1) = 58\,\text{g/mol}$.
   - O valor obtido experimentalmente ($56\,\text{g/mol}$) aproxima-se com desvio aceitável da massa molar do **butano** (ou um isômero como o ciclobutano/buteno de $56\,\text{g/mol}$), confirmando a eficácia da Equação de Clapeyron em caracterizar substâncias puras em laboratório.


## Erros Comuns

| Padrão de Erro | Explicação Conceitual | Raciocínio Corretivo |
|---|---|---|
| Usar o volume de $22,4\,\text{L/mol}$ em reações que ocorrem a $25\,^\circ\text{C}$ ou fora de $1\,\text{atm}$. | O estudante memorizou o número $22,4$ e o utiliza mecanicamente em qualquer situação. | O valor $22,4\,\text{L/mol}$ é válido **EXCLUSIVAMENTE NAS CNPT ($0\,^\circ\text{C}$ e $1\,\text{atm}$)**. Para qualquer outra temperatura ou pressão, deve-se usar obrigatoriamente a Equação de Clapeyron ($PV = nRT$). |
| Usar o valor de $R = 0,082$ quando a pressão foi dada em $\text{mmHg}$ sem converter. | O estudante esquece que a constante $R = 0,082$ exige a pressão em atmosferas ($\text{atm}$). | Se a pressão estiver em $\text{mmHg}$, ou você converte a pressão dividindo por $760$ para obter $\text{atm}$, ou utiliza a constante $R = 62,3\,\text{mmHg}\cdot\text{L}/(\text{mol}\cdot\text{K})$. |
| Esquecer de converter a temperatura Celsius para Kelvin na fórmula de Clapeyron. | Erro recorrente de inserção de $25$ no lugar de $298$. | Em absolutamente qualquer fórmula de gases ($PV = nRT$), a temperatura deve ser inserida na escala absoluta Kelvin ($T = \theta + 273$). |
| Somar volumes de líquidos e sólidos como se fossem gases na lei volumétrica. | O estudante soma os volumes de reagentes sólidos na proporção de Gay-Lussac. | A Lei Volumétrica de Gay-Lussac aplica-se **restrita e exclusivamente a substâncias no ESTADO GASOSO**. Sólidos e líquidos possuem volumes próprios densos e não seguem Avogadro. |

---

## Conexões Interdisciplinares

- **Fisiologia Pulmonar e Espirometria:** Exames médicos de espirometria clínica medem a Capacidade Pulmonar Total de um paciente (cerca de $6\,\text{litros}$ de ar), corrigindo os volumes expirados medidos pelo aparelho nas condições de laboratório (ATPS) para as condições corporais de temperatura, pressão e vapor saturado nos pulmões (BTPS: $37\,^\circ\text{C}$ e pressão de vapor da água de $47\,\text{mmHg}$).
- **Engenharia de Gás Natural e GNL:** O transporte de gás natural (metano, $\text{CH}_4$) por navios metaneiros exige a sua liquefação criogênica a $-162\,^\circ\text{C}$ (Gás Natural Liquefeito — GNL). A liquefação reduz o volume gasoso em extraordinárias **$600\text{ vezes}$** frente às condições ambientes calculadas por Clapeyron, viabilizando o transporte transoceânico de combustíveis.
- **Astronomia Planetária e Atmosferas do Sistema Solar:** A atmosfera do planeta Vênus exerce na superfície uma pressão colossal de $92\,\text{atm}$ a uma temperatura infernal de $465\,^\circ\text{C}$ ($738\,\text{K}$), sendo composta por $96,5\%$ de $\text{CO}_2$. Sob essas condições, o gás carbônico atinge estado supercrítico de densidade quase líquida.
- **Indústria Cervejeira e Carbonatação:** A dissolução de $\text{CO}_2$ em refrigerantes e espumantes apoia-se na Lei de Henry ($C = k_H P$), que correlaciona a solubilidade do gás com a sua pressão parcial gasosa no gargalo da garrafa lacrada.

---

## Resumo para Revisão

- **Lei Volumétrica de Gay-Lussac (1808):** Sob mesma temperatura e pressão, os volumes de gases em uma reação guardam relações de números inteiros iguais aos coeficientes estequiométricos da equação.
- **Hipótese de Avogadro (1811):** Volumes iguais de quaisquer gases sob mesmas $T$ e $P$ contêm a mesma quantidade de moléculas ($V \propto n$).
- **Volume Molar ($V_m$):** Volume ocupado por $1\,\text{mol}$ de qualquer gás.
  - Nas CNPT ($0\,^\circ\text{C}$ e $1\,\text{atm}$): $\mathbf{V_m = 22,4\,L/mol}$.
  - Nas CPTP ($25\,^\circ\text{C}$ e $1\,\text{atm}$): $\mathbf{V_m \approx 25,0\,L/mol}$.
- **Equação de Estado de Clapeyron:**
  $$\mathbf{P \cdot V = n \cdot R \cdot T = \frac{m}{M} \cdot R \cdot T}$$
  - $R = 0,082\,\text{atm}\cdot\text{L}/(\text{mol}\cdot\text{K})$
  - $R = 62,3\,\text{mmHg}\cdot\text{L}/(\text{mol}\cdot\text{K})$
  - $R = 8,314\,\text{J}/(\text{mol}\cdot\text{K})$ (no SI).
- Próximo tópico recomendado na sequência curricular: [Misturas Gasosas, Densidade e Difusão/Efusão (Lei de Graham)](qui1-c16-obj3-misturas-gasosas-densidade-difusao.md).

---

## Referências

- ATKINS, Peter; JONES, Loretta. *Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente*. 7. ed. Porto Alegre: Bookman, 2018.
- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*. Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.
- BROWN, Theodore L.; LEMAY, H. Eugene; BURSTEN, Bruce E.; MURPHY, Catherine J.; WOODWARD, Patrick M.; STOLTZFUS, Matthew W. *Química: A Ciência Central*. 13. ed. São Paulo: Pearson Education do Brasil, 2016.
- FELTRE, Ricardo. *Química: Química Geral (Volume 1)*. 6. ed. São Paulo: Moderna, 2004.
- RUSSELL, John B. *Química Geral (Volume 1)*. 2. ed. São Paulo: Makron Books, 1994.

---
> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`qui1-c16-obj2-equacao-clapeyron-volume-molar-exercicios.md`) utilizando a skill **Exercise Creator**.

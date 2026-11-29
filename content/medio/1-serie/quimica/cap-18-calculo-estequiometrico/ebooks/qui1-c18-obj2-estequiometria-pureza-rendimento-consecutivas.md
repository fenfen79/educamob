---
série: "1ª Série"
disciplina: "Química"
unidade_temática: "Grandezas Químicas e Estequiometria"
objeto_de_conhecimento: "Casos Especiais I: Reagentes Impuros, Rendimento de Reação e Reações Consecutivas"
habilidades: "EM13CNT101, EM13CNT301, EM13CNT302"
pré-requisitos: "Estequiometria Básica e Casos Gerais (qui1-c18-obj1-estequiometria-casos-gerais.md)"
nível_dificuldade: "Avançado"
tempo_estimado_de_leitura: "40 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Grau de Pureza", "Impurezas Inertes", "Rendimento Teórico", "Rendimento Real", "Reações Consecutivas", "Equação Global", "Consumo de Ar Atmosférico"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); FELTRE, Ricardo. Química: Química Geral. Moderna, 2004; ATKINS, Peter; JONES, Loretta. Princípios de Química. Bookman, 2018; BROWN, Theodore L. et al. Química: A Ciência Central. Pearson, 2016; RUSSELL, John B. Química Geral. McGraw-Hill, 1994."
---

# Casos Especiais I: Reagentes Impuros, Rendimento de Reação e Reações Consecutivas

## Conceitos

### 1. A Fronteira entre o Ideal de Bancada e a Realidade Industrial
No estudo introdutório da estequiometria, parte-se da premissa teórica idealizada de que todos os reagentes empregados são quimicamente $100\%$ puros e que toda reação química processa-se até o consumo total, com $100\%$ de conversão nos produtos desejados. 

No entanto, no mundo fabril e nos processos tecnológicos reais, tais condições ideais nunca se verificam (Atkins; Jones, 2018, p. 168):
- Matérias-primas minerais (como calcário, hematita, bauxita e sal-gema) contêm teores apreciáveis de areia, sílica, umidade e outras **impurezas inertes**.
- As reações sofrem perdas por equilíbrios químicos incompletos, reações paralelas secundárias indesejadas, perdas mecânicas nas paredes de tubulações e filtros, fazendo com que o **rendimento real seja inferior a $100\%$**.
- Grandes processos químicos industriais (como a fabricação de ácido sulfúrico ou a metalurgia do ferro) não ocorrem em uma única etapa, mas através de **sucessivas reações químicas acopladas em série (reações consecutivas)**.

---

### 2. Grau de Pureza de Reagentes ($P$)
O **Grau de Pureza** ($P$) de uma amostra de matéria-prima representa a porcentagem em massa da substância principal quimicamente ativa presente na massa bruta total:
$$\mathbf{P = \frac{m_{\text{pura}}}{m_{\text{bruta (amostra)}}} \times 100\% \iff m_{\text{pura}} = m_{\text{bruta}} \times \left(\frac{P}{100}\right)}$$

#### Regra de Ouro da Pureza:
> *"Impurezas inertes não participam da reação química nem obedecem à equação estequiométrica!"*
Portanto, você **NUNCA** deve colocar a massa bruta impura diretamente na regra de três da reação. O primeiro passo mandatório de qualquer cálculo que envolva pureza é calcular a **massa pura efetiva** antes de inseri-la na estequiometria.

*Analogia Prática:* Imagine comprar $100\,\text{kg}$ de laranjas com $20\%$ de casca e folhas imprestáveis. Apenas os $80\,\text{kg}$ de polpa pura produzirão suco na máquina extratora. Na Química ocorre exatamente o mesmo: somente a fração pura entra na linha estequiométrica da reação.

---

### 3. Rendimento de uma Reação Química ($R$)
Mesmo utilizando reagentes puríssimos, a quantidade de produto efetivamente recolhida ao final de uma síntese química raramente atinge o total previsto no papel (Feltre, 2004, p. 254).

Distinguem-se formalmente:
- **Rendimento Teórico ($m_{\text{teórica}}$):** A quantidade máxima de produto que se obteria matematicamente se todos os reagentes fossem convertidos com eficiência de $100\%$. É o valor obtido pela regra de três estequiométrica ideal.
- **Rendimento Real ($m_{\text{real}}$):** A quantidade concreta de produto coletada, pesada ou aferida experimentalmente na balança de laboratório.
- **Porcentagem de Rendimento ($R$):**
  $$\mathbf{R = \frac{m_{\text{real}}}{m_{\text{teórica}}} \times 100\% \iff m_{\text{real}} = m_{\text{teórica}} \times \left(\frac{R}{100}\right)}$$

#### As Quatro Causas Físico-Químicas de Perdas de Rendimento:
1. **Reversibilidade da Reação:** A reação atinge um estado de Equilíbrio Químico dinâmico antes da conversão total dos reagentes.
2. **Reações Paralelas ou Competitivas:** Ocorre formação simultânea de subprodutos indesejados (ex: na queima de carbono, forma-se dióxido de carbono acompanhado de monóxido de carbono e fuligem).
3. **Perdas Físicas e Operacionais:** Resíduos de produto retidos em papéis de filtro, cristalizadores, destiladores ou perdas por evaporação.
4. **Cinética Lenta:** A reação não dispôs de tempo ou aquecimento suficiente para se completar totalmente.

---

### 4. Reações Químicas Consecutivas em Série
Muitos processos industriais vitais ocorrem em **múltiplas etapas consecutivas**, onde o produto formado em uma etapa atua diretamente como o reagente da etapa seguinte (Brown et al., 2016, p. 104).

#### O Método da Equação Global
Para calcular a estequiometria entre a matéria-prima da primeira etapa e o produto final da última etapa, adota-se o elegante método da **Equação Global**:
1. Escrevem-se todas as equações parciais ordenadas cronologicamente.
2. Identifica-se a **substância intermediária** (aquela que é gerada em uma reação e imediatamente consumida na etapa seguinte, não figurando nos produtos finais do processo).
3. **Multiplicam-se as equações parciais por coeficientes inteiros convenientes** para que a quantidade de mols da substância intermediária seja rigorosamente idêntica no lado dos produtos de uma etapa e no lado dos reagentes da etapa seguinte.
4. **Somam-se algebricamente as equações**, cancelando os intermediários em ambos os membros para obter a **Equação Química Global**.
5. Aplica-se a regra de três estequiométrica diretamente sobre a Equação Global resultante!

*O Exemplo da Fabricação Industrial do Ácido Sulfúrico (Processo de Contato):*
- Etapa 1 (Queima do Enxofre):
  $$\text{S}_{(s)} + \text{O}_{2(g)} \to \text{SO}_{2(g)}$$
- Etapa 2 (Oxidação Catalítica):
  $$2\,\text{SO}_{2(g)} + \text{O}_{2(g)} \xrightarrow{\text{V}_2\text{O}_5} 2\,\text{SO}_{3(g)}$$
- Etapa 3 (Hidratação do Trióxido):
  $$\text{SO}_{3(g)} + \text{H}_2\text{O}_{(l)} \to \text{H}_2\text{SO}_{4(aq)}$$

Para somar, multiplicamos a Etapa 1 por $2$ e a Etapa 3 por $2$:
- $2\,\text{S} + 2\,\text{O}_2 \to 2\,\text{SO}_2$
- $2\,\text{SO}_2 + 1\,\text{O}_2 \to 2\,\text{SO}_3$
- $2\,\text{SO}_3 + 2\,\text{H}_2\text{O} \to 2\,\text{H}_2\text{SO}_4$

Cancelando os intermediários ($2\,\text{SO}_2$ e $2\,\text{SO}_3$), obtém-se a **Equação Global**:
$$\mathbf{2\,\text{S}_{(s)} + 3\,\text{O}_{2(g)} + 2\,\text{H}_2\text{O}_{(l)} \to 2\,\text{H}_2\text{SO}_{4(aq)}} \iff \mathbf{1\,\text{S} + \frac{3}{2}\,\text{O}_2 + 1\,\text{H}_2\text{O} \to 1\,\text{H}_2\text{SO}_4}$$
A proporção molar entre o enxofre inicial e o ácido sulfúrico final é simplesmente de **$1 : 1$**!

---

### 5. Reações com Consumo de Ar Atmosférico
Em fornos industriais e motores de combustão, o oxidante utilizado não é oxigênio puro liquefeito, mas o ar atmosférico circundante.
- O ar seco é composto volumetricamente por aproximadamente **$21\%$ de gás oxigênio ($\text{O}_2$)** e **$79\%$ de gás nitrogênio ($\text{N}_2$)** inerte (ou, em aproximação pedagógica usual: **$20\%$ de $\text{O}_2$ e $80\%$ de $\text{N}_2$**, proporção de $1 : 4$).
- Quando um problema solicita o volume de ar necessário para a combustão, calcula-se primeiro o volume estequiométrico estrito de $\text{O}_2$ e, em seguida, monta-se a proporcionalidade atmosférica:
  $$V_{\text{ar}} = \frac{V_{\text{O}_2}}{0,20} = 5 \times V_{\text{O}_2}\quad(\text{ou } \frac{V_{\text{O}_2}}{0,21})$$

---

## Exemplos (Na Prática)

### Exemplo 1: Cálculo Conjugado de Pureza e Rendimento na Produção de Ferro
Na siderurgia, o ferro metálico ($\text{Fe}$) é extraído em altos-fornos pela redução da hematita ($\text{Fe}_2\text{O}_3$) com monóxido de carbono:
$$\text{Fe}_2\text{O}_{3(s)} + 3\,\text{CO}_{(g)} \to 2\,\text{Fe}_{(s)} + 3\,\text{CO}_{2(g)}$$
Uma usina siderúrgica processou $400\,\text{toneladas}$ de um minério de hematita com $80\%$ de pureza em $\text{Fe}_2\text{O}_3$. Sabendo que o rendimento operacional do alto-forno é de $90\%$, calcule a massa de ferro metálico puro obtida.
Dados: $\text{Fe} = 56,0\,\text{g/mol}$; $\text{O} = 16,0\,\text{g/mol}$.

**Resolução Passo a Passo:**

**Passo 1 — Aplicação do Grau de Pureza da Matéria-Prima:**
A massa bruta de minério é de $400\,\text{toneladas}$, mas apenas $80\%$ é $\text{Fe}_2\text{O}_3$ puro:
$$m_{\text{pura de Fe}_2\text{O}_3} = 400\,\text{t} \times 0,80 = \mathbf{320\,\text{toneladas}}$$

**Passo 2 — Linha Teórica Estequiométrica (Rendimento Ideal de 100%):**
- Massa molar do $\text{Fe}_2\text{O}_3$: $(2 \times 56,0) + (3 \times 16,0) = 112,0 + 48,0 = 160,0\,\text{g/mol}$.
- Massa atômica do $\text{Fe}$: $56,0\,\text{g/mol}$.
- Equação balanceada: $1\,\text{mol de Fe}_2\text{O}_3 \to 2\,\text{mols de Fe}$.
  $$\begin{array}{ccc}
  160,0\,\text{t de Fe}_2\text{O}_3 & \longrightarrow & 2 \times 56,0\,\text{t de Fe} = 112,0\,\text{t de Fe} \\
  320\,\text{t de Fe}_2\text{O}_3 & \longrightarrow & m_{\text{teórica}}
  \end{array}$$
  $$m_{\text{teórica}} = \frac{320 \times 112,0}{160,0} = 2 \times 112,0 = \mathbf{224\,\text{toneladas de Fe}}$$

**Passo 3 — Aplicação do Rendimento Real (90%):**
Como o forno opera com $90\%$ de conversão prática:
$$m_{\text{real de Fe}} = 224\,\text{t} \times 0,90 = \mathbf{201,6\,\text{toneladas de Ferro}}$$

---

### Exemplo 2: Reações Consecutivas — Produção de Ácido Nítrico (Processo Ostwald)
O ácido nítrico ($\text{HNO}_3$), matéria-prima vital na produção de explosivos e fertilizantes de nitrato de amônio, é produzido industrialmente pelo Processo Ostwald em três etapas catalíticas consecutivas:
1. $4\,\text{NH}_{3(g)} + 5\,\text{O}_{2(g)} \xrightarrow{\text{Pt}} 4\,\text{NO}_{(g)} + 6\,\text{H}_2\text{O}_{(g)}$
2. $2\,\text{NO}_{(g)} + \text{O}_{2(g)} \to 2\,\text{NO}_{2(g)}$
3. $3\,\text{NO}_{2(g)} + \text{H}_2\text{O}_{(l)} \to 2\,\text{HNO}_{3(aq)} + \text{NO}_{(g)}$

Calcule a massa de ácido nítrico puro ($\text{HNO}_3$) que pode ser obtida teoricamente a partir de $68\,\text{kg}$ de amônia gasosa ($\text{NH}_3$).
Dados: $\text{N} = 14,0\,\text{g/mol}$; $\text{H} = 1,0\,\text{g/mol}$; $\text{O} = 16,0\,\text{g/mol}$.

**Resolução Passo a Passo:**
1. **Determinação da Relação Molar entre $\text{NH}_3$ e $\text{HNO}_3$:**
   - Na Etapa 1: $4\,\text{mols de NH}_3$ geram $4\,\text{mols de NO}$.
   - Na Etapa 2: $4\,\text{mols de NO}$ reagem com $2\,\text{O}_2$ gerando $4\,\text{mols de NO}_2$ (multiplicando a etapa 2 por 2).
   - Na Etapa 3: $3\,\text{mols de NO}_2$ geram $2\,\text{mols de HNO}_3$. Logo, $4\,\text{mols de NO}_2$ gerarão:
     $$n_{\text{HNO}_3} = 4 \times \frac{2}{3} = \frac{8}{3}\,\text{mols de HNO}_3$$
   - Simplificando a proporção direta entre a amônia inicial e o ácido final:
     $$4\,\text{mols de NH}_3 \longrightarrow \frac{8}{3}\,\text{mols de HNO}_3 \iff 1\,\text{mol de NH}_3 \longrightarrow \frac{2}{3}\,\text{mol de HNO}_3$$
2. **Cálculo das Massas Molares:**
   - $M(\text{NH}_3) = 14 + 3(1) = 17,0\,\text{g/mol}$.
   - $M(\text{HNO}_3) = 1 + 14 + 3(16) = 63,0\,\text{g/mol}$.
3. **Cálculo da Massa:**
   - Em $68\,\text{kg}$ de $\text{NH}_3$:
     $$n_{\text{NH}_3} = \frac{68.000\,\text{g}}{17,0\,\text{g/mol}} = 4.000\,\text{mols de NH}_3$$
   - Mols de $\text{HNO}_3$ formados:
     $$n_{\text{HNO}_3} = 4.000 \times \frac{2}{3} = \frac{8.000}{3}\,\text{mols de HNO}_3$$
   - Massa de $\text{HNO}_3$:
     $$m = \left(\frac{8.000}{3}\,\text{mols}\right) \times 63,0\,\text{g/mol} = 8.000 \times 21,0 = \mathbf{168.000\,g} = \mathbf{168\,kg de HNO_3}$$

---

### Exemplo 3: Cálculo do Volume de Ar Atmosférico para Combustão Completa
Calcule o volume total de ar atmosférico, medido nas CNPT, necessário para queimar completamente $110\,\text{g}$ de gás propano ($\text{C}_3\text{H}_8$). Considere que o ar contém $20\%$ em volume de gás oxigênio ($\text{O}_2$).
Dados: $\text{C} = 12,0\,\text{g/mol}$; $\text{H} = 1,0\,\text{g/mol}$; Volume molar nas CNPT $= 22,4\,\text{L/mol}$.

**Resolução Passo a Passo:**
1. **Equação Balanceada:**
   $$\text{C}_3\text{H}_{8(g)} + 5\,\text{O}_{2(g)} \to 3\,\text{CO}_{2(g)} + 4\,\text{H}_2\text{O}_{(g)}$$
2. **Cálculo do volume de oxigênio estequiométrico nas CNPT:**
   - Massa molar do propano: $M = 44,0\,\text{g/mol}$.
   $$\begin{array}{ccc}
   44,0\,\text{g de C}_3\text{H}_8 & \longrightarrow & 5 \times 22,4\,\text{L de O}_2 = 112,0\,\text{L de O}_2 \\
   110\,\text{g de C}_3\text{H}_8 & \longrightarrow & V_{\text{O}_2}
   \end{array}$$
   $$V_{\text{O}_2} = \frac{110 \times 112,0}{44,0} = \frac{12.320}{44,0} = \mathbf{280,0\,L de O_2}$$
3. **Cálculo do Volume de Ar Total:**
   Como o $\text{O}_2$ representa apenas $20\%$ do volume do ar:
   $$V_{\text{ar}} = \frac{V_{\text{O}_2}}{0,20} = 280,0\,\text{L} \times 5 = \mathbf{1.400,0\,L de ar atmosférico}$$

---

## Erros Comuns

| Padrão de Erro | Explicação Conceitual | Raciocínio Corretivo |
|---|---|---|
| Aplicar o rendimento sobre a massa do reagente. | O aluno multiplica a massa do reagente por $0,80$ quando o rendimento é $80\%$. | O rendimento avalia a **eficiência de formação do produto**. Ele deve ser aplicado no **final do cálculo**, sobre a quantidade teórica de produto obtida (ou no início caso o problema forneça o produto e peça o reagente necessário). |
| Aplicar o grau de pureza sobre o produto obtido. | O aluno confunde pureza de matéria-prima com rendimento da reação. | A pureza refere-se à **qualidade da matéria-prima reagente**. Deve ser descontada logo na primeira etapa, antes de montar a regra de três estequiométrica. |
| Somar equações consecutivas sem igualar os intermediários. | O estudante soma as etapas parciais deixando sobrar intermediários nos produtos da equação global. | Multiplique as etapas por números inteiros até que todo intermediário gerado em uma etapa seja **exatamente cancelado** na etapa seguinte. |
| Esquecer que o ar não é oxigênio puro. | O aluno calcula o volume de $\text{O}_2$ e responde como sendo o volume de ar. | O oxigênio representa apenas $\approx 20\%$ do ar atmosférico. O volume de ar consumido é sempre aproximadamente **cinco vezes maior** do que o volume estequiométrico de $\text{O}_2$. |

---

## Conexões Interdisciplinares

- **Siderurgia e Mineração Sustentável:** O cálculo da pureza dos minérios de ferro e bauxita determina o balanço de massa da escória gerada em altos-fornos e bacias de rejeitos, influenciando diretamente a viabilidade econômica da mina e os estudos de impacto ambiental.
- **Engenharia Automotiva e Sonda Lambda:** Em automóveis bicombustíveis modernos, o sensor de oxigênio (sonda lambda) posicionado no escapamento monitora continuamente se a queima na câmara dos cilindros está estequiométrica ($14,7 : 1$ ar/gasolina ou $9 : 1$ ar/etanol), ajustando a injeção eletrônica para garantir rendimento térmico máximo e mínima emissão de $\text{CO}$ e óxidos de nitrogênio.
- **Indústria Farmacêutica e Fator E de Química Verde:** Na síntese em múltiplas etapas de fármacos quimioterápicos contra o câncer, rendimentos de $80\%$ por etapa acumulam-se exponencialmente ($0,8^8 \approx 16\%$ de rendimento global ao final de 8 etapas). O conceito de *Fator E* avalia os quilogramas de resíduos impuros gerados por quilograma de remédio purificado.
- **Metalurgia e Reciclagem de Metais:** A reciclagem de latas de alumínio requer apenas $5\%$ da energia consumida na rota eletrolítica primária a partir da bauxita impura, demonstrando o impacto termodinâmico de se trabalhar com insumos de alta pureza.

---

## Resumo para Revisão

- **Pureza de Reagente ($P$):** Apenas a fração pura reage ($m_{\text{pura}} = m_{\text{bruta}} \times P\%$). As impurezas inertes são descartadas antes da estequiometria.
- **Rendimento de Reação ($R$):** Razão entre a massa real produzida e a máxima teórica prevista ($m_{\text{real}} = m_{\text{teórica}} \times R\%$).
- **Reações Consecutivas:** Balancear etapas parciais $\to$ Multiplicar para igualar intermediários $\to$ Somar algebricamente para obter a Equação Global $\to$ Calcular proporção estequiométrica.
- **Ar Atmosférico:** Composto por aproximadamente $20\%$ de $\text{O}_2$ em volume ($V_{\text{ar}} = 5 \times V_{\text{O}_2}$).
- Próximo tópico recomendado na sequência curricular: [Casos Especiais II: Reagente Limitante e Excesso](qui1-c18-obj3-reagente-limitante-excesso-misturas.md).

---

## Referências

- ATKINS, Peter; JONES, Loretta. *Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente*. 7. ed. Porto Alegre: Bookman, 2018.
- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*. Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.
- BROWN, Theodore L.; LEMAY, H. Eugene; BURSTEN, Bruce E.; MURPHY, Catherine J.; WOODWARD, Patrick M.; STOLTZFUS, Matthew W. *Química: A Ciência Central*. 13. ed. São Paulo: Pearson Education do Brasil, 2016.
- FELTRE, Ricardo. *Química: Química Geral (Volume 1)*. 6. ed. São Paulo: Moderna, 2004.
- RUSSELL, John B. *Química Geral (Volume 1)*. 2. ed. São Paulo: Makron Books, 1994.

---
> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`qui1-c18-obj2-estequiometria-pureza-rendimento-consecutivas-exercicios.md`) utilizando a skill **Exercise Creator**.
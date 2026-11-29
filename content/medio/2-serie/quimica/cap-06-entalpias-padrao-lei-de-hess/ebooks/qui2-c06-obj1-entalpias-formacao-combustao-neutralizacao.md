---
série: "2ª Série"
disciplina: "Química"
unidade_temática: "Termoquímica"
objeto_de_conhecimento: "Estado Padrão e Entalpias de Formação, Combustão e Neutralização"
habilidades: "EM13CNT101, EM13CNT102, EM13CNT309"
pré-requisitos: "Equação Termoquímica e Fatores que Influenciam a Entalpia (qui2-c05-obj2-fatores-entalpia-equacao-termoquimica.md)"
nível_dificuldade: "Intermediário"
tempo_estimado_de_leitura: "35 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Estado Padrão Termodinâmico", "Entalpia Padrão de Formação", "Calor de Combustão", "Poder Calorífico", "Biocombustíveis", "Entalpia de Neutralização", "Cálculo do Delta H por Formação"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); FELTRE, Ricardo. Química: Físico-Química (Volume 2). Moderna, 2004; ATKINS, Peter; JONES, Loretta. Princípios de Química. Bookman, 2018; BROWN, Theodore L. et al. Química: A Ciência Central. Pearson, 2016; RUSSELL, John B. Química Geral. McGraw-Hill, 1994."
---

# Estado Padrão e Entalpias de Formação, Combustão e Neutralização

## Conceitos

### 1. A Convenção Termodinâmica do Estado Padrão
Como a Termodinâmica não dispõe de instrumentos para mensurar o valor absoluto da entalpia ($H$) de uma substância em repouso atômico — sendo mensuráveis apenas as variações energéticas ($\Delta H$) —, os químicos internacionais estabeleceram uma **convenção de referência universal** análoga à convenção cartográfica que fixa a altitude zero ao nível do mar (Feltre, 2004, p. 162).

Define-se como **Estado Padrão** de uma substância a sua forma física e alotrópica mais estável e comum sob as condições termodinâmicas de referência:
- **Temperatura:** convencionalmente fixada em **$25\,^\circ\text{C}$ ($298,15\,\text{K}$)**.
- **Pressão:** exatamente **$1\,\text{atm}$ ($101.325\,\text{Pa}$)** ou a nova recomendação IUPAC de **$1\,\text{bar}$ ($10^5\,\text{Pa}$)**.
- A indicação de que uma grandeza termodinâmica foi aferida no estado padrão é assinalada pelo expoente "zero" ou "bolinha" sobrescrito: $\mathbf{H^\circ}$ ou $\mathbf{\Delta H^\circ}$.

#### A Convenção Universal da Entalpia Zero:
> *"Toda **substância simples**, em seu **estado padrão** e em sua **forma alotrópica mais estável**, possui por convenção internacional arbitrária **Entalpia Padrão igual a ZERO ($H^\circ = 0$)**."*

*Exemplos de substâncias com $H^\circ = 0$:*
- $\text{C}_{(\text{grafite})}$, $\text{O}_{2(g)}$, $\text{H}_{2(g)}$, $\text{N}_{2(g)}$, $\text{Fe}_{(s)}$, $\text{Al}_{(s)}$, $\text{S}_{(\text{rômbico})}$, $\text{Cl}_{2(g)}$, $\text{Br}_{2(l)}$, $\text{I}_{2(s)}$.
- *Substâncias que NÃO possuem $H^\circ = 0$:*
  - Alótropos menos estáveis: $\text{C}_{(\text{diamante})}$ ($H^\circ \neq 0$), $\text{O}_{3(g)}$ ($H^\circ \neq 0$), $\text{S}_{(\text{monoclínico})}$ ($H^\circ \neq 0$).
  - Substâncias fora do estado físico comum a $25\,^\circ\text{C}$: $\text{H}_2\text{O}_{(g)}$ ($H^\circ \neq 0$), $\text{Fe}_{(l)}$ ($H^\circ \neq 0$).
  - **Substâncias compostas:** $\text{H}_2\text{O}_{(l)}, \text{CO}_{2(g)}, \text{CH}_{4(g)}, \text{NaCl}_{(s)}$ **NUNCA** possuem entalpia padrão zero!

---

### 2. Entalpia Padrão de Formação ($\Delta H_f^\circ$)
A **Entalpia Padrão de Formação** (ou Calor Padrão de Formação, $\Delta H_f^\circ$) é a **variação de entalpia verificada na síntese (formação) de exatamente $1,0\,\text{mol}$ de uma determinada substância pura**, a partir de suas substâncias simples constituintes no estado padrão (Atkins; Jones, 2018, p. 256).

*Exemplo — Síntese da Água Líquida:*
$$1\,\text{H}_{2(g)} + \frac{1}{2}\,\text{O}_{2(g)} \to 1\,\text{H}_2\text{O}_{(l)}\quad\mathbf{\Delta H_f^\circ = -286,0\,kJ/mol}$$
Como por convenção $H^\circ(\text{H}_2) = 0$ e $H^\circ(\text{O}_2) = 0$:
$$\Delta H = H_p - H_r \implies -286,0 = H^\circ(\text{H}_2\text{O}_{(l)}) - [0 + 0] \implies \mathbf{H^\circ(\text{H}_2\text{O}_{(l)}) = -286,0\,kJ/mol}$$
- **Conclusão Soberana:** A Entalpia Padrão de Formação ($\Delta H_f^\circ$) de um composto químico é numericamente idêntica à sua própria **Entalpia Absoluta Convencionada ($H^\circ$)**!

#### O Método do Cálculo do $\Delta H$ de Qualquer Reação por Entalpias de Formação:
Conhecendo-se os valores de $\Delta H_f^\circ$ de todas as substâncias compostas tabeladas, pode-se calcular com precisão matemática a variação de entalpia de qualquer reação química utilizando a consagrada relação:

$$\mathbf{\Delta H^\circ_{\text{reação}} = \sum \left(n_p \cdot \Delta H_f^\circ(\text{produtos})\right) - \sum \left(n_r \cdot \Delta H_f^\circ(\text{reagentes})\right)}$$

Onde $n_p$ e $n_r$ representam os coeficientes estequiométricos molares balanceados de cada espécie.

---

### 3. Entalpia Padrão de Combustão ($\Delta H_c^\circ$) e Poder Calorífico
A **Entalpia Padrão de Combustão** ($\Delta H_c^\circ$) é a **variação de entalpia associada à queima completa de exatamente $1,0\,\text{mol}$ de uma substância combustível**, na presença de gás oxigênio ($\text{O}_2$) em excesso, sob estado padrão ($25\,^\circ\text{C}$ e $1\,\text{atm}$), produzindo os óxidos em seu grau máximo de oxidação estável (como $\text{CO}_{2(g)}, \text{H}_2\text{O}_{(l)}$ e $\text{SO}_{2(g)}$) (Brown et al., 2016, p. 186).

- Como toda combustão é obrigatoriamente um processo de liberação violenta de energia térmica:
  $$\mathbf{\Delta H_c^\circ\ \text{é SEMPRE um valor NEGATIVO } (\Delta H_c^\circ < 0)}$$

#### A) O Conceito de Poder Calorífico:
Na engenharia e na economia dos transportes, os combustíveis não são comercializados por mols, mas sim por quilogramas ($\text{kg}$), litros ($\text{L}$) ou metros cúbicos ($\text{m}^3$).
O **Poder Calorífico** representa a quantidade de energia térmica liberada por **unidade de massa ($\text{kJ/g}$ ou $\text{MJ/kg}$)** ou por **unidade de volume ($\text{kJ/L}$ ou $\text{MJ/m}^3$)** de combustível queimado:
$$\mathbf{\text{Poder Calorífico Mássico} = \frac{|\Delta H_c^\circ|}{M_{\text{combustível}}}}$$

*Comparativo dos Principais Combustíveis da Matriz Energética:*

| Combustível | Fórmula | Massa Molar ($M$) | $\Delta H_c^\circ$ ($\text{kJ/mol}$) | Poder Calorífico Mássico ($\text{kJ/g}$) | Impacto Ambiental e Pegada de Carbono |
|---|---|---|---|---|---|
| **Gás Hidrogênio** | $\text{H}_2$ | $2,0\,\text{g/mol}$ | $-286,0$ | $\mathbf{143,0\,kJ/g}$ | **Zero emissão de $\text{CO}_2$** (gera apenas vapor de água puro). Maior poder calorífico do universo. |
| **Gás Metano (GNV)** | $\text{CH}_4$ | $16,0\,\text{g/mol}$ | $-890,0$ | $\mathbf{55,6\,kJ/g}$ | Menor emissão de $\text{CO}_2$ por $\text{kJ}$ gerado entre os combustíveis fósseis. |
| **Gás Propano (GLP)** | $\text{C}_3\text{H}_8$ | $44,0\,\text{g/mol}$ | $-2.220,0$ | $\mathbf{50,5\,kJ/g}$ | Fácil liquefação, utilizado no botijão de gás doméstico. |
| **Gasolina (Iso-octano)** | $\text{C}_8\text{H}_{18}$ | $114,0\,\text{g/mol}$ | $-5.470,0$ | $\mathbf{48,0\,kJ/g}$ | Combustível fóssil de alta densidade energética líquida, emissor de $\text{CO}_2$ fóssil. |
| **Etanol Hidratado** | $\text{C}_2\text{H}_6\text{O}$ | $46,0\,\text{g/mol}$ | $-1.367,0$ | $\mathbf{29,7\,kJ/g}$ | **Biocombustível renovável**: o $\text{CO}_2$ emitido na queima é recapturado na fotossíntese da cana-de-açúcar. |

---

### 4. Entalpia Padrão de Neutralização ($\Delta H_n^\circ$)
A **Entalpia Padrão de Neutralização** ($\Delta H_n^\circ$) é a **variação de entalpia associada à reação entre um ácido e uma base em solução aquosa diluída, suficiente para produzir exatamente $1,0\,\text{mol}$ de moléculas de água líquida ($\text{H}_2\text{O}_{(l)}$)** sob estado padrão.

#### O Comportamento Notável de Ácidos Fortes com Bases Fortes:
Quando se neutraliza qualquer ácido forte com qualquer base forte em solução aquosa diluída (como $\text{HCl} + \text{NaOH}$, ou $\text{HNO}_3 + \text{KOH}$, ou $\text{HClO}_4 + \text{LiOH}$), o calor de neutralização obtido no calorímetro é rigorosamente **idêntico e constante**:

$$\mathbf{\Delta H_n^\circ \approx -57,7\,kJ/mol de H_2O\quad(\approx -13,8\,kcal/mol)}$$

#### Por que o $\Delta H$ de neutralização forte é sempre o mesmo?
Como os ácidos fortes e as bases fortes encontram-se $100\%$ ionizados e dissociados em água, os íons espectadores (cátions metálicos e ânions do ácido) não sofrem nenhuma alteração química. A **Equação Iônica Efetiva** de qualquer neutralização forte é sempre a mesma:
$$\mathbf{\text{H}^+_{(aq)} + \text{OH}^-_{(aq)} \to \text{H}_2\text{O}_{(l)}\quad\Delta H^\circ = -57,7\,kJ/mol}$$
- *Caso de Eletrólitos Fracos:* Se o ácido ou a base for fraco (como ácido acético $\text{HAc}$ ou ácido cianídrico $\text{HCN}$), o valor experimental de $|\Delta H_n^\circ|$ será **menor que $57,7\,\text{kJ/mol}$**, pois parte da energia liberada na neutralização é absorvida endotermicamente para forçar a ionização prévia das moléculas que ainda estavam neutras em solução.

---

## Exemplos (Na Prática)

### Exemplo 1: Cálculo da Entalpia de Combustão do Etanol por Entalpias de Formação
O etanol ($\text{C}_2\text{H}_5\text{OH}_{(l)}$) é o principal biocombustível automotivo do Brasil. Considere as seguintes Entalpias Padrão de Formação ($\Delta H_f^\circ$) a $25\,^\circ\text{C}$ e $1\,\text{atm}$:
- $\Delta H_f^\circ(\text{C}_2\text{H}_5\text{OH}_{(l)}) = -277,0\,\text{kJ/mol}$
- $\Delta H_f^\circ(\text{CO}_{2(g)}) = -394,0\,\text{kJ/mol}$
- $\Delta H_f^\circ(\text{H}_2\text{O}_{(l)}) = -286,0\,\text{kJ/mol}$
- $\Delta H_f^\circ(\text{O}_{2(g)}) = 0,0\,\text{kJ/mol}$ (substância simples estável).

Determine:
a) A Equação Termoquímica balanceada de combustão completa do etanol líquido.
b) A Variação de Entalpia Padrão de Combustão ($\Delta H_c^\circ$) em $\text{kJ/mol}$.
c) O calor liberado na queima de $1,0\,\text{litro}$ de etanol puro (densidade $d = 0,80\,\text{g/mL}$).
Dados: $\text{C} = 12,0\,\text{g/mol}$; $\text{H} = 1,0\,\text{g/mol}$; $\text{O} = 16,0\,\text{g/mol}$.

**Resolução Passo a Passo:**

**Parte a) Equação Termoquímica balanceada:**
$$\mathbf{1\,\text{C}_2\text{H}_5\text{OH}_{(l)} + 3\,\text{O}_{2(g)} \to 2\,\text{CO}_{2(g)} + 3\,\text{H}_2\text{O}_{(l)}}$$

**Parte b) Cálculo do $\Delta H_c^\circ$ por Somatório de Formação:**
$$\Delta H^\circ = \sum \Delta H_f^\circ(\text{produtos}) - \sum \Delta H_f^\circ(\text{reagentes})$$
1. Entalpia dos Produtos ($H_p$):
   $$H_p = [2 \times \Delta H_f^\circ(\text{CO}_2)] + [3 \times \Delta H_f^\circ(\text{H}_2\text{O})]$$
   $$H_p = [2 \times (-394,0)] + [3 \times (-286,0)] = -788,0 - 858,0 = \mathbf{-1.646,0\,kJ}$$
2. Entalpia dos Reagentes ($H_r$):
   $$H_r = [1 \times \Delta H_f^\circ(\text{etanol})] + [3 \times \Delta H_f^\circ(\text{O}_2)]$$
   $$H_r = [1 \times (-277,0)] + [3 \times 0] = \mathbf{-277,0\,kJ}$$
3. Cálculo do $\Delta H^\circ$:
   $$\Delta H^\circ = H_p - H_r = -1.646,0 - (-277,0) = -1.646,0 + 277,0 = \mathbf{-1.369,0\,kJ/mol de etanol}$$

**Parte c) Queima de $1,0\,\text{litro}$ de etanol:**
1. Massa de $1,0\,\text{L}$ de etanol ($1.000\,\text{mL}$):
   $$m = d \times V = 0,80\,\text{g/mL} \times 1.000\,\text{mL} = 800,0\,\text{g}$$
2. Massa molar do etanol ($\text{C}_2\text{H}_6\text{O}$):
   $$M = 2(12) + 6(1) + 16 = 46,0\,\text{g/mol}$$
3. Quantidade de mols em $800\,\text{g}$:
   $$n = \frac{800,0\,\text{g}}{46,0\,\text{g/mol}} \approx \mathbf{17,39\,mols de etanol}$$
4. Energia total liberada:
   $$Q = 17,39\,\text{mols} \times (-1.369,0\,\text{kJ/mol}) \approx \mathbf{-23.806,9\,kJ}\quad(\approx 23,8\,\text{MJ liberados})$$

---

### Exemplo 2: Neutralização de Ácido Diprótico
Misturou-se em um calorímetro $1\,\text{mol}$ de ácido sulfúrico ($\text{H}_2\text{SO}_4$) diluído com $2\,\text{mols}$ de hidróxido de potássio ($\text{KOH}$) diluído, ambos no estado padrão:
$$\text{H}_2\text{SO}_{4(aq)} + 2\,\text{KOH}_{(aq)} \to \text{K}_2\text{SO}_{4(aq)} + 2\,\text{H}_2\text{O}_{(l)}$$
Sabendo que a entalpia padrão de neutralização por mol de água formada é de $-57,7\,\text{kJ/mol}$, calcule a variação total de entalpia observada nessa reação.

**Resolução:**
- A reação completa balanceada produz exatamente **$2\,\text{mols}$ de moléculas de água líquida**.
- Como a definição de $\Delta H_n^\circ$ refere-se a $1\,\text{mol}$ de água:
  $$\Delta H_{\text{total}} = 2 \times (-57,7\,\text{kJ}) = \mathbf{-115,4\,kJ}$$

---

## Erros Comuns

| Padrão de Erro | Explicação Conceitual | Raciocínio Corretivo |
|---|---|---|
| Atribuir entalpia zero a substâncias compostas no estado padrão. | O aluno vê $\text{H}_2\text{O}_{(l)}$ ou $\text{CO}_{2(g)}$ e assume $H^\circ = 0$. | O valor zero aplica-se **exclusivamente a substâncias SIMPLES** em sua forma alotrópica mais estável ($\text{O}_2, \text{H}_2, \text{C}_{\text{grafite}}$). Compostos têm entalpia de formação tabelada própria. |
| Esquecer de multiplicar a entalpia de formação pelos coeficientes estequiométricos da reação. | Ao calcular $\Delta H$, o aluno soma os $\Delta H_f^\circ$ diretamente sem multiplicar pelos mols da equação. | É **obrigatório** multiplicar o $\Delta H_f^\circ$ de cada substância pelo seu respectivo coeficiente estequiométrico ($\sum n_p \Delta H_{fp} - \sum n_r \Delta H_{fr}$). |
| Achar que a combustão pode ter $\Delta H > 0$ em algum caso. | O aluno comete erro de sinal na álgebra e acha que uma queima é endotérmica. | Toda e qualquer reação de combustão é **invariavelmente exotérmica ($\Delta H_c < 0$)**. Revise seus sinais se encontrar valor positivo. |
| Errar o jogo de sinais ao subtrair números negativos no cálculo de $\Delta H$. | Em $H_p - (-H_r)$, o aluno subtrai em vez de somar o oposto. | Cuidado rigoroso com parênteses: subtrair um número negativo equivale a **somar seu valor absoluto** ($-1.646 - (-277) = -1.646 + 277 = -1.369$). |

---

## Conexões Interdisciplinares

- **Transição Energética e Economia do Hidrogênio:** O hidrogênio verde ($\text{H}_2$) obtido pela eletrólise da água com energia solar e eólica destaca-se como o vetor energético de descarbonização do século XXI. Com um poder calorífico colossal de $143\,\text{kJ/g}$ (quase o triplo da gasolina), ele alimenta células a combustível em caminhões pesados e navios mercantes com emissão estrita de vapor de água.
- **Engenharia Aeroespacial e Propelentes de Satélites:** O controle de atitude orbital de sondas espaciais utiliza a decomposição catalítica exotérmica instantânea de hidrazina ($\text{N}_2\text{H}_4 \to \text{N}_2 + 2\,\text{H}_2$, $\Delta H < 0$), propelente líquido que não exige oxigênio para ignição e fornece pulsos precisos de empuxo no vácuo espacial.
- **Biologia Marinha e Fontes Hidrotermais Abissais:** Em dorsais oceânicas a $3.000\text{ metros}$ de profundidade na escuridão total, ecossistemas complexos de vermes-tubo gigantes e caranguejos sobrevivem sem fotossíntese graças à **quimiossíntese** de bactérias autotróficas que oxidam o sulfeto de hidrogênio ($\text{H}_2\text{S}$) ejetado pelas chaminés vulcânicas hidrotermais, aproveitando a entalpia de oxidação para fixar carbono orgânico.
- **Nutrição e Termogênese dos Alimentos:** Na dietética clínica, a taxa metabólica basal (TMB) é estimada a partir da calorimetria indireta, medindo-se o consumo respiratório de oxigênio ($\text{VO}_2$) e a produção de dióxido de carbono ($\text{VCO}_2$) para calcular as entalpias de combustão celular de glicose e lipídios metabolizados pelo paciente.

---

## Resumo para Revisão

- **Estado Padrão:** $25\,^\circ\text{C}$ e $1\,\text{atm}$ (ou $1\,\text{bar}$). Forma física e alotrópica mais estável.
- **Convenção $H^\circ = 0$:** Válida apenas para substâncias simples mais estáveis ($\text{O}_{2(g)}, \text{H}_{2(g)}, \text{C}_{(\text{grafite})}$).
- **Entalpia de Formação ($\Delta H_f^\circ$):** Síntese de $1\,\text{mol}$ de composto a partir de substâncias simples no estado padrão.
- **Cálculo da Reação:**
  $$\mathbf{\Delta H^\circ = \sum \left(n_p \cdot \Delta H_f^\circ(\text{produtos})\right) - \sum \left(n_r \cdot \Delta H_f^\circ(\text{reagentes})\right)}$$
- **Entalpia de Combustão ($\Delta H_c^\circ$):** Queima completa de $1\,\text{mol}$ de combustível em $\text{O}_2$. Sempre $\Delta H_c^\circ < 0$.
- **Poder Calorífico:** Energia liberada por grama ou litro de combustível ($|\Delta H_c| / M$).
- **Entalpia de Neutralização ($\Delta H_n^\circ$):** Formação de $1\,\text{mol}$ de $\text{H}_2\text{O}$ líquida por neutralização ($\approx -57,7\,\text{kJ/mol}$ para ácido forte + base forte).
- Próximo tópico recomendado na sequência curricular: [Energia de Ligação e Lei de Hess](qui2-c06-obj2-energia-ligacao-lei-de-hess.md).

---

## Referências

- ATKINS, Peter; JONES, Loretta. *Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente*. 7. ed. Porto Alegre: Bookman, 2018.
- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*. Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.
- BROWN, Theodore L.; LEMAY, H. Eugene; BURSTEN, Bruce E.; MURPHY, Catherine J.; WOODWARD, Patrick M.; STOLTZFUS, Matthew W. *Química: A Ciência Central*. 13. ed. São Paulo: Pearson Education do Brasil, 2016.
- FELTRE, Ricardo. *Química: Físico-Química (Volume 2)*. 6. ed. São Paulo: Moderna, 2004.
- RUSSELL, John B. *Química Geral (Volume 2)*. 2. ed. São Paulo: Makron Books, 1994.

---
> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`qui2-c06-obj1-entalpias-formacao-combustao-neutralizacao-exercicios.md`) utilizando a skill **Exercise Creator**.
---
série: "2ª Série"
disciplina: "Química"
unidade_temática: "Termoquímica"
objeto_de_conhecimento: "Energia de Ligação e Lei de Hess"
habilidades: "EM13CNT101, EM13CNT102, EM13CNT301"
pré-requisitos: "Estado Padrão e Entalpias de Formação, Combustão e Neutralização (qui2-c06-obj1-entalpias-formacao-combustao-neutralizacao.md)"
nível_dificuldade: "Avançado"
tempo_estimado_de_leitura: "40 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Energia de Ligação", "Ruptura de Ligações", "Formação de Ligações", "Lei de Hess", "Função de Estado", "Aditividade dos Calores de Reação", "Equações Termoquímicas Intermediárias", "Entropia", "Energia Livre de Gibbs", "Espontaneidade"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); FELTRE, Ricardo. Química: Físico-Química (Volume 2). Moderna, 2004; ATKINS, Peter; JONES, Loretta. Princípios de Química. Bookman, 2018; BROWN, Theodore L. et al. Química: A Ciência Central. Pearson, 2016; RUSSELL, John B. Química Geral. McGraw-Hill, 1994."
---

# Energia de Ligação e Lei de Hess

## Conceitos

### 1. A Origem Atômica do Calor de Reação: Energia de Ligação
O que determina, em última instância física e quântica, se uma reação química absorve ou libera calor?
A resposta reside na dinâmica de rearranjo das ligações químicas interatômicas. Uma reação química nada mais é do que um evento no qual **as ligações químicas presentes nos reagentes são rompidas**, e os átomos isolados resultantes reorganizam-se para **formar novas ligações químicas nos produtos** (Feltre, 2004, p. 172).

Define-se formalmente **Energia de Ligação** como a **quantidade média de energia necessária para romper exatamente $1,0\,\text{mol}$ de determinadas ligações químicas**, entre dois átomos no estado gasoso, a $25\,^\circ\text{C}$ e $1\,\text{atm}$ (Atkins; Jones, 2018, p. 262).

#### O Princípio Universal da Energia de Ligação:
1. **Quebra (Ruptura) de Ligações:** Exige fornecimento de energia externa para vencer a atração eletrostática do par eletrônico compartilhado pelos núcleos. A ruptura de ligações é **SEMPRE UM PROCESSO ENDOTÉRMICO ($\Delta H > 0$)**.
2. **Formação de Novas Ligações:** Quando dois átomos aproximam-se e compartilham elétrons para atingir estabilidade do octeto, eles despencam em um poço de potencial atrativo, liberando energia para o meio. A formação de ligações é **SEMPRE UM PROCESSO EXOTÉRMICO ($\Delta H < 0$)**.

$$\mathbf{\text{Quebrar Liga\c{c}\~ao} \implies \text{Absorve Energia}\ (+)}$$
$$\mathbf{\text{Formar Liga\c{c}\~ao} \implies \text{Libera Energia}\ (-)}$$

#### Cálculo do $\Delta H$ da Reação por Energias de Ligação:
Para calcular o $\Delta H$ de uma reação no estado gasoso a partir das energias de ligação tabeladas:
1. Somam-se as energias necessárias para romper todas as ligações químicas nos reagentes ($\sum E_{\text{rompidas}}$, valor positivo).
2. Somam-se as energias liberadas na formação de todas as novas ligações químicas nos produtos ($\sum E_{\text{formadas}}$, valor negativo).

$$\mathbf{\Delta H = \sum E_{\text{ligações rompidas (reagentes)}} - \sum E_{\text{ligações formadas (produtos)}}}$$

- Se a energia liberada na formação das novas ligações for superior à energia gasta para quebrar as antigas $\implies$ Reação Exotérmica ($\Delta H < 0$).
- Se a quebra das ligações exigir mais energia do que a formação das novas é capaz de devolver $\implies$ Reação Endotérmica ($\Delta H > 0$).

---

### 2. A Lei de Hess (Germain Henri Hess, 1840)
Em muitos processos industriais e de bancada, é experimentalmente impossível medir o calor de uma determinada reação diretamente no calorímetro. 
- *Exemplo clássico:* Ao queimar grafite com oxigênio insuficiente para sintetizar monóxido de carbono ($\text{C} + \frac{1}{2}\,\text{O}_2 \to \text{CO}$), é impossível impedir que parte do $\text{CO}$ gerado queime simultaneamente formando dióxido de carbono ($\text{CO}_2$). A reação parcial nunca ocorre de forma isolada e pura na câmara.

Para solucionar essa barreira experimental intransponível, o médico e químico suíço-russo Germain Henri Hess enunciou em 1840 uma das leis mais elegantes de toda a ciência:

> *"A Variação de Entalpia ($\Delta H$) associada a uma transformação química depende **exclusivamente do estado inicial (reagentes) e do estado final (produtos)**, sendo rigorosamente **independente do número ou da natureza dos caminhos intermediários** pelos quais a reação se processa."*

#### A Entalpia como Função de Estado:
A Entalpia ($H$) é uma **Função de Estado** termodinâmica pura. 
- *A Analogia da Montanha:* A diferença de altitude entre o sopé e o pico de uma montanha é rigorosamente a mesma, seja escalando pela encosta íngreme em linha reta, seja subindo suavemente por uma estrada em espiral com vinte curvas. A distância percorrida varia, mas o desnível vertical ($\Delta h$) é constante.
- Da mesma forma, se os reagentes A se transformam nos produtos B em uma única etapa direta ou através de dez reações parciais consecutivas acopladas, **a soma das variações de entalpia de todas as etapas parciais é rigorosamente idêntica à variação de entalpia da reação global**:

$$\mathbf{\Delta H_{\text{global}} = \Delta H_1 + \Delta H_2 + \Delta H_3 + \dots = \sum \Delta H_i}$$

---

### 3. As Três Regras Operacionais de Manipulação Algébrica da Lei de Hess
Para calcular o $\Delta H$ de uma reação-alvo a partir de um conjunto de equações termoquímicas intermediárias fornecidas, aplicam-se regras algébricas sistemáticas (Brown et al., 2016, p. 192):

1. **Regra da Inversão da Equação:**
   - Se invertermos o sentido de uma equação termoquímica (trocando reagentes por produtos e vice-versa), o valor numérico de seu $\Delta H$ mantém-se rigorosamente idêntico, mas o seu **sinal algébrico deve ser compulsoriamente invertido** (o que era exotérmico torna-se endotérmico e vice-versa):
     $$\text{A} \to \text{B}\quad\Delta H = -100\,\text{kJ} \iff \text{B} \to \text{A}\quad\mathbf{\Delta H = +100\,kJ}$$
2. **Regra da Multiplicação ou Divisão por Coeficientes:**
   - Se multiplicarmos ou dividirmos todos os coeficientes estequiométricos de uma equação intermediária por um número inteiro ou fracionário conveniente ($n$), o valor de $\Delta H$ dessa etapa deve ser **multiplicado ou dividido pelo mesmíssimo número**:
     $$2\,\text{A} \to 2\,\text{B}\quad\mathbf{\Delta H = 2 \times (-100\,\text{kJ}) = -200\,kJ}$$
3. **Regra da Soma Global e Cancelamento de Intermediários:**
   - Organizam-se as equações intermediárias ajustadas de modo que as substâncias da reação-alvo fiquem exatamente nos lados corretos (reagentes à esquerda e produtos à direita) e com as quantidades molares corretas.
   - Todas as **espécies intermediárias** (que não figuram na equação-alvo) devem aparecer em quantidades estequiométricas rigorosamente idênticas no lado dos produtos de uma etapa e no lado dos reagentes de outra etapa, de forma que se **cancelem mutuamente** na soma final.
   - Somam-se algebricamente as equações químicas para reconstituir a reação-alvo e somam-se os respectivos valores numéricos de $\Delta H$ para obter o $\Delta H_{\text{global}}$.

---

### 4. Introdução à Espontaneidade Termodinâmica: Entropia ($S$) e Energia Livre de Gibbs ($\Delta G$)
Por que nem todas as reações exotérmicas ocorrem espontaneamente, e por que certas reações endotérmicas (como a dissolução de sais e a evaporação da água) processam-se com facilidade espontânea à temperatura ambiente?
A resposta exige a introdução do segundo pilar da termodinâmica: a **Segunda Lei da Termodinâmica e a Entropia** (Atkins; Jones, 2018, p. 270).

1. **Entropia ($S$):** Mede o grau de dispersão da energia e da matéria (grau de desordem ou multiplicidade microscópica de microestados de um sistema). A natureza exibe uma tendência espontânea irresistível para estados de maior desordem e maior entropia ($\Delta S > 0$):
   $$\mathbf{S_{\text{gás}} \gg S_{\text{líquido}} > S_{\text{sólido}}}$$
2. **Energia Livre de Gibbs ($\Delta G$):** Proposta por Josiah Willard Gibbs em 1878, a função de estado Energia Livre de Gibbs unifica a Entalpia ($\Delta H$) e a Entropia ($\Delta S$) em uma única equação decisória para avaliar a espontaneidade de processos a temperatura ($T$) e pressão constantes:

$$\mathbf{\Delta G = \Delta H - T \cdot \Delta S}$$

#### O Critério Termodinâmico Inviolável de Espontaneidade:
- **$\mathbf{\Delta G < 0}$ (Negativo):** O processo é **ESPONTÂNEO** (exergônico). Ocorre naturalmente liberando energia livre capaz de realizar trabalho útil.
- **$\mathbf{\Delta G = 0}$:** O sistema encontra-se em estado de **EQUILÍBRIO QUÍMICO DINÂMICO**.
- **$\mathbf{\Delta G > 0}$ (Positivo):** O processo é **NÃO ESPONTÂNEO** (endergônico) no sentido direto (o sentido inverso é que é espontâneo).

---

## Exemplos (Na Prática)

### Exemplo 1: Aplicação da Lei de Hess — Síntese do Monóxido de Carbono ($\text{CO}$)
Calcule a Variação de Entalpia padrão ($\Delta H^\circ$) associada à reação de queima parcial do grafite formando monóxido de carbono (a reação-alvo que não pode ser medida isoladamente em calorímetro):
$$\mathbf{\text{C}_{(\text{grafite})} + \frac{1}{2}\,\text{O}_{2(g)} \to \text{CO}_{(g)}\quad\Delta H^\circ = ?}$$

Dados experimentais das equações termoquímicas intermediárias fornecidas pela queima completa e oxidação de gases:
- **Etapa (I):** $\text{C}_{(\text{grafite})} + 1\,\text{O}_{2(g)} \to \text{CO}_{2(g)}\quad\Delta H_1^\circ = -393,5\,kJ$
- **Etapa (II):** $\text{CO}_{(g)} + \frac{1}{2}\,\text{O}_{2(g)} \to \text{CO}_{2(g)}\quad\Delta H_2^\circ = -283,0\,kJ$

**Resolução Passo a Passo e Montagem da Rota Algébrica:**
1. **Análise dos componentes da Reação-Alvo:**
   - Precisamos de $1\,\text{mol}$ de $\text{C}_{(\text{grafite})}$ nos reagentes: a **Etapa (I)** já possui $1\,\text{mol}$ de $\text{C}_{(\text{grafite})}$ nos reagentes. Logo, **MANTEMOS a Etapa (I) inalterada**.
   - Precisamos de $1\,\text{mol}$ de $\text{CO}_{(g)}$ nos PRODUTOS: a **Etapa (II)** contém $1\,\text{mol}$ de $\text{CO}_{(g)}$ no lado dos reagentes. Logo, **INVERTEMOS a Etapa (II)**, trocando o sinal de seu $\Delta H$ para positivo ($+283,0\,\text{kJ}$).
2. **Escrevendo as equações ajustadas:**
   - (I mantida):
     $$\text{C}_{(\text{grafite})} + 1\,\text{O}_{2(g)} \to \text{CO}_{2(g)}\quad\Delta H = -393,5\,\text{kJ}$$
   - (II invertida):
     $$\text{CO}_{2(g)} \to \text{CO}_{(g)} + \frac{1}{2}\,\text{O}_{2(g)}\quad\Delta H = +283,0\,\text{kJ}$$
3. **Cancelamento de espécies intermediárias e soma algébrica:**
   - O $\text{CO}_{2(g)}$ aparece nos produtos de (I) e nos reagentes de (II): **cancela-se integralmente**.
   - O oxigênio possui $1\,\text{mol}$ nos reagentes de (I) e $\frac{1}{2}\,\text{mol}$ nos produtos de (II). Subtraindo: $1 - \frac{1}{2} = \mathbf{\frac{1}{2}\,\text{O}_{2(g)}}$ que resta nos reagentes.
   - Somando os membros restantes:
     $$\mathbf{\text{C}_{(\text{grafite})} + \frac{1}{2}\,\text{O}_{2(g)} \to \text{CO}_{(g)}}$$
     (A equação resultante é rigorosamente idêntica à reação-alvo!).
4. **Cálculo do $\Delta H_{\text{global}}$:**
   $$\Delta H^\circ = \Delta H_1 + \Delta H_2 = -393,5\,\text{kJ} + (+283,0\,\text{kJ}) = \mathbf{-110,5\,kJ}$$
- **Conclusão:** A síntese parcial de $1\,\text{mol}$ de monóxido de carbono libera exatamente $110,5\,\text{kJ}$ de calor em condições padrão.

---

### Exemplo 2: Determinação de $\Delta H$ por Energias de Ligação
Calcule a Variação de Entalpia ($\Delta H$) da reação de cloração do gás etileno ($\text{C}_2\text{H}_4$) no estado gasoso, produzindo 1,2-dicloroetano ($\text{C}_2\text{H}_4\text{Cl}_2$), utilizando os dados de energias médias de ligação fornecidos:
$$\text{H}_2\text{C}=\text{CH}_{2(g)} + \text{Cl}-\text{Cl}_{(g)} \to \text{CH}_2\text{Cl}-\text{CH}_2\text{Cl}_{(g)}$$

Dados médios de energias de ligação em $\text{kJ/mol}$:
- Ligação $\text{C}=\text{C}$ (dupla): $612\,\text{kJ/mol}$
- Ligação $\text{C}-\text{C}$ (simples): $348\,\text{kJ/mol}$
- Ligação $\text{C}-\text{H}$: $412\,\text{kJ/mol}$
- Ligação $\text{Cl}-\text{Cl}$: $242\,\text{kJ/mol}$
- Ligação $\text{C}-\text{Cl}$: $338\,\text{kJ/mol}$

**Resolução Passo a Passo:**
1. **Contabilidade de Ligações Rompidas nos Reagentes (Endotérmico, $+$):**
   - Na molécula de etileno ($\text{C}_2\text{H}_4$): temos $4$ ligações $\text{C}-\text{H}$ e $1$ ligação dupla $\text{C}=\text{C}$.
   - Na molécula de cloro ($\text{Cl}_2$): temos $1$ ligação simples $\text{Cl}-\text{Cl}$.
   - Rompimento total:
     $$\sum E_{\text{rompidas}} = [4 \times E(\text{C}-\text{H})] + [1 \times E(\text{C}=\text{C})] + [1 \times E(\text{Cl}-\text{Cl})]$$
     $$\sum E_{\text{rompidas}} = [4 \times 412] + [1 \times 612] + [1 \times 242] = 1.648 + 612 + 242 = \mathbf{+2.502\,kJ}$$

2. **Contabilidade de Novas Ligações Formadas nos Produtos (Exotérmico, $-$):**
   - Na molécula de 1,2-dicloroetano ($\text{CH}_2\text{Cl}-\text{CH}_2\text{Cl}$): temos $4$ ligações $\text{C}-\text{H}$, $1$ ligação simples $\text{C}-\text{C}$ e $2$ ligações $\text{C}-\text{Cl}$.
   - Formação total:
     $$\sum E_{\text{formadas}} = [4 \times E(\text{C}-\text{H})] + [1 \times E(\text{C}-\text{C})] + [2 \times E(\text{C}-\text{Cl})]$$
     $$\sum E_{\text{formadas}} = [4 \times 412] + [1 \times 348] + [2 \times 338] = 1.648 + 348 + 676 = \mathbf{2.672\,kJ}$$

3. **Cálculo da Variação de Entalpia ($\Delta H$):**
   $$\Delta H = \sum E_{\text{rompidas}} - \sum E_{\text{formadas}} = +2.502\,\text{kJ} - 2.672\,\text{kJ} = \mathbf{-170,0\,kJ}$$
- **Atalho Didático Inteligente:** As 4 ligações $\text{C}-\text{H}$ não sofrem alteração líquida durante a reação (foram rompidas e formadas novamente). Poderíamos simplificar calculando apenas o balanço líquido das que efetivamente mudaram:
  - Rompidas: $1\,\text{C}=\text{C}\ (612) + 1\,\text{Cl}-\text{Cl}\ (242) = +854\,\text{kJ}$.
  - Formadas: $1\,\text{C}-\text{C}\ (348) + 2\,\text{C}-\text{Cl}\ (676) = 1.024\,\text{kJ}$.
  - $\Delta H = +854 - 1.024 = \mathbf{-170,0\,kJ}$ (resultado idêntico e muito mais rápido!).

---

## Erros Comuns

| Padrão de Erro | Explicação Conceitual | Raciocínio Corretivo |
|---|---|---|
| Esquecer de inverter o sinal do $\Delta H$ ao inverter uma equação intermediária na Lei de Hess. | O aluno inverte reagentes por produtos mas mantém o sinal de $\Delta H$ inalterado. | Regra mandatória da Termoquímica: inverter a equação química exige obrigatoriamente **inverter o sinal algébrico de $\Delta H$** ($-\to +$ e $+\to -$). |
| Usar a fórmula de formação ($\Delta H = H_p - H_r$) para o cálculo com Energia de Ligação. | O aluno tenta subtrair Reagentes de Produtos nas energias de ligação e inverte todos os sinais. | Para Energia de Ligação a lógica é física: quebrar consome energia ($+$) e formar libera energia ($-$). Logo: $\mathbf{\Delta H = \sum E_{\text{rompidas(reagentes)}} - \sum E_{\text{formadas(produtos)}}}$. |
| Esquecer de desenhar as fórmulas estruturais completas no cálculo por energia de ligação. | O aluno não enxerga ligações duplas ou triplas na molécula e conta como se fossem ligações simples. | **Passo Zero Obrigatório:** Sempre desenhe a fórmula estrutural de Lewis de todas as moléculas envolvidas para visualizar e contar com precisão cada ligação simples, dupla e tripla. |
| Achar que a energia de ligação de uma dupla ($\text{C}=\text{C}$) é simplesmente o dobro da simples ($\text{C}-\text{C}$). | O aluno pega o valor da simples e multiplica por 2 em vez de usar o valor da tabela. | A ligação dupla é formada por uma ligação $\sigma$ forte e uma ligação $\pi$ mais fraca. Sua energia média ($612\,\text{kJ}$) é **menor que o dobro** de duas simples ($2 \times 348 = 696\,\text{kJ}$). Use sempre o valor tabelado específico da dupla. |

---

## Conexões Interdisciplinares

- **Engenharia de Materiais e Ciclo de Born-Haber:** O Ciclo de Born-Haber é uma aplicação sofisticada da Lei de Hess em rede cristalina iônica que permite calcular a **Energia Reticular** de sais (como $\text{NaCl}$ e $\text{MgO}$), somando em ciclo termoquímico as etapas de sublimação metálica, ionização, dissociação de ligação do ametal e afinidade eletrônica.
- **Biologia Molecular e ATP como Moeda Energética Celular:** A hidrólise da molécula de adenosina trifosfato ($\text{ATP}^{4-} + \text{H}_2\text{O} \to \text{ADP}^{3-} + \text{HPO}_4^{2-} + \text{H}^+$) apresenta $\Delta G^\circ' = -30,5\,\text{kJ/mol}$. As células acoplam essa reação altamente exergônica a reações biológicas endergônicas não espontâneas (como a síntese de proteínas e o bombeamento ativo de íons na bomba $\text{Na}^+/\text{K}^+$), tornando o processo global espontâneo por aditividade de Gibbs.
- **Química Computacional e Modelagem Molecular:** Programas modernos de química quântica (como Gaussian e ORCA) calculam as energias de ligação e perfis de superfície de energia potencial a partir da Equação de Schrödinger relativística, permitindo desenhar novos catalisadores e fármacos em computador antes da síntese experimental em bancada.
- **Astrofísica e Fusão no Interior das Estrelas:** No ciclo estelar próton-próton que alimenta o Sol, a formação de núcleos de hélio-4 a partir de prótons apoia-se em ciclos nucleares análogos à Lei de Hess, onde o defeito de massa atômico é convertido na radiação eletromagnética solar que ilumina e sustenta a biosfera terrestre.

---

## Resumo para Revisão

- **Energia de Ligação:** Energia média para romper $1\,\text{mol}$ de ligações no estado gasoso a $25\,^\circ\text{C}$ e $1\,\text{atm}$.
  - Ruptura de Ligações: Processo Endotérmico ($\sum E_{\text{rompidas}}$, $+$).
  - Formação de Ligações: Processo Exotérmico ($\sum E_{\text{formadas}}$, $-$).
  $$\mathbf{\Delta H = \sum E_{\text{rompidas}} - \sum E_{\text{formadas}}}$$
- **Lei de Hess:** A variação de entalpia depende exclusivamente dos estados inicial e final, sendo independente dos caminhos intermediários ($\Delta H_{\text{global}} = \sum \Delta H_i$).
- **Regras Operacionais da Lei de Hess:**
  - Inverter equação $\implies$ Trocar o sinal de $\Delta H$.
  - Multiplicar/Dividir coeficientes por $n \implies$ Multiplicar/Dividir $\Delta H$ por $n$.
  - Somar equações e cancelar intermediários $\implies$ Somar algebricamente os $\Delta H$.
- **Espontaneidade e Energia Livre de Gibbs:** $\mathbf{\Delta G = \Delta H - T\Delta S}$. Processo espontâneo requer $\Delta G < 0$.
- Próximo tópico recomendado na sequência curricular: [Velocidade Média e Instantânea das Reações Químicas](qui2-c07-obj1-velocidade-media-instantanea-reacoes.md).

---

## Referências

- ATKINS, Peter; JONES, Loretta. *Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente*. 7. ed. Porto Alegre: Bookman, 2018.
- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*. Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.
- BROWN, Theodore L.; LEMAY, H. Eugene; BURSTEN, Bruce E.; MURPHY, Catherine J.; WOODWARD, Patrick M.; STOLTZFUS, Matthew W. *Química: A Ciência Central*. 13. ed. São Paulo: Pearson Education do Brasil, 2016.
- FELTRE, Ricardo. *Química: Físico-Química (Volume 2)*. 6. ed. São Paulo: Moderna, 2004.
- RUSSELL, John B. *Química Geral (Volume 2)*. 2. ed. São Paulo: Makron Books, 1994.

---
> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`qui2-c06-obj2-energia-ligacao-lei-de-hess-exercicios.md`) utilizando a skill **Exercise Creator**.
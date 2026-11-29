---
série: "1ª Série"
disciplina: "Química"
unidade_temática: "Reações Químicas e Equações"
objeto_de_conhecimento: "Equações Químicas, Balanceamento e Classificação"
habilidades: "EM13CNT101, EM13CNT302"
pré-requisitos: "Definição, Classificação e Nomenclatura dos Óxidos (qui1-c13-obj1-classificacao-nomenclatura-oxidos.md)"
nível_dificuldade: "Básico"
tempo_estimado_de_leitura: "30 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Reações Químicas", "Equações Químicas", "Balanceamento", "Regra do MACHO", "Reações de Síntese", "Reações de Decomposição", "Simples Troca", "Dupla Troca", "Pirólise", "Eletrólise"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); FELTRE, Ricardo. Química: Química Geral. Moderna, 2004; ATKINS, Peter; JONES, Loretta. Princípios de Química. Bookman, 2018; BROWN, Theodore L. et al. Química: A Ciência Central. Pearson, 2016; RUSSELL, John B. Química Geral. McGraw-Hill, 1994."
---

# Equações Químicas, Balanceamento e Classificação

## Conceitos

### 1. A Representação Simbólica das Transformações Químicas
Uma reação química é um processo material dinâmico no qual determinadas substâncias iniciais (denominadas **Reagentes**) têm suas ligações químicas interatômicas rompidas e reorganizam seus átomos constituintes para originar novas substâncias finais com propriedades químicas inteiramente distintas (os **Produtos**) (Atkins; Jones, 2018, p. 122).

Para descrever com rigor quantitativo e qualitativo essas transformações, a ciência utiliza as **Equações Químicas**:
$$\mathbf{Reagentes} \xrightarrow{\quad\text{condi\c{c}\~oes}\quad} \mathbf{Produtos}$$
A seta central indica o sentido espontâneo da transformação. Para conferir máxima precisão física, adicionam-se entre parênteses índices que especificam o estado de agregação de cada espécie:
- Sólido: $(s)$ | Líquido puro: $(l)$ | Gás ou vapor: $(g)$ | Dissolvido em água: $(aq)$
- Símbolos operacionais complementares: desprendimento de gás ($\uparrow$), precipitação de sólido insolúvel ($\downarrow$), aquecimento térmico com calor ($\Delta$), presença de luz ($\lambda$ ou $h\nu$) e corrente elétrica ($\text{eletrólise}$).

---

### 2. O Princípio do Balanceamento de Equações Químicas
Em estrita conformidade com a **Lei da Conservação das Massas de Lavoisier** e os postulados atômicos de John Dalton, os átomos não podem ser criados do nada e nem aniquilados em transformações químicas convencionais. 

Por conseguinte, vigora a **Regra de Ouro do Balanceamento**:
> *"A quantidade total de átomos de cada elemento químico presente no membro dos reagentes deve ser rigorosamente igual à quantidade total de átomos desse mesmo elemento no membro dos produtos."*

Para igualar essas quantidades, inserem-se números inteiros antes das fórmulas das substâncias denominados **Coeficientes Estequiométricos**.
- **REGRA CRÍTICA DE PROIBIÇÃO:** Jamais se deve alterar os subíndices das fórmulas químicas para balancear uma equação! Mudar um subíndice (por exemplo, transformar $\text{H}_2\text{O}$ em $\text{H}_2\text{O}_2$) altera a própria identidade da substância. O balanceamento é feito exclusivamente ajustando os coeficientes colocados à frente da fórmula.

---

### 3. Métodos Práticos de Balanceamento

#### A) O Método das Tentativas e a Regra do MACHO
Para a maioria esmagadora das reações inorgânicas ordinárias, o balanceamento por tentativas é executado de forma rápida e infalível seguindo a ordem prioritária do mnemônico **M.A.C.H.O.**:

1. **M — Metais:** Balanceiam-se em primeiro lugar todos os átomos metálicos presentes na equação ($\text{Na, Ca, Fe, Al, K...}$).
2. **A — Ametais:** Em segundo lugar, balanceiam-se os ametais diferentes de carbono, hidrogênio e oxigênio ($\text{Cl, S, N, P, Br, F...}$).
3. **C — Carbono:** Balanceia-se o elemento carbono ($\text{C}$).
4. **H — Hidrogênio:** Em penúltimo lugar, balanceiam-se todos os átomos de hidrogênio ($\text{H}$).
5. **O — Oxigênio:** Deixa-se o oxigênio ($\text{O}$) por último. Quando todos os elementos anteriores foram corretamente balanceados, o oxigênio frequentemente se fecha de forma automática, servindo como verificação matemática de acerto.

*Exemplo Prático — Balanceamento da Combustão do Propano:*
$$\text{C}_3\text{H}_{8(g)} + \text{O}_{2(g)} \to \text{CO}_{2(g)} + \text{H}_2\text{O}_{(g)}$$
1. Metais: não há.
2. Ametais: não há.
3. Carbono: temos $3$ carbonos no reagente ($\text{C}_3\text{H}_8$). Coloca-se o coeficiente $3$ no $\text{CO}_2$:
   $$\text{C}_3\text{H}_8 + \text{O}_2 \to \mathbf{3}\,\text{CO}_2 + \text{H}_2\text{O}$$
4. Hidrogênio: temos $8$ hidrogênios no reagente. Coloca-se o coeficiente $4$ na água ($4 \times 2 = 8$):
   $$\text{C}_3\text{H}_8 + \text{O}_2 \to 3\,\text{CO}_2 + \mathbf{4}\,\text{H}_2\text{O}$$
5. Oxigênio: contamos os oxigênios nos produtos: $(3 \times 2) + (4 \times 1) = 6 + 4 = 10$ átomos de oxigênio. Para obter $10$ oxigênios a partir de moléculas de $\text{O}_2$, coloca-se o coeficiente $5$ no reagente ($5 \times 2 = 10$):
   $$\mathbf{1\,C_3H_8 + 5\,O_2 \to 3\,CO_2 + 4\,H_2O}$$
   A equação está perfeita e minimamente balanceada com números inteiros: $1, 5, 3, 4$.

#### B) O Método Algébrico
Quando uma reação é excessivamente complexa para o método das tentativas, atribui-se uma incógnita literal ($a, b, c, d...$) para cada coeficiente estequiométrico e monta-se um sistema linear de equações de conservação para cada elemento, fixando-se uma das incógnitas com valor unitário ($a=1$).

---

### 4. Classificação Sistemática das Reações Inorgânicas
As reações inorgânicas são agrupadas em quatro grandes categorias com base na forma de reorganização dos reagentes em produtos (Feltre, 2004, p. 196):

#### A) Reações de Síntese ou Adição
Ocorrem quando **duas ou mais substâncias reagentes simples ou compostas unem-se para formar uma única substância produto mais complexa**:
$$\mathbf{A + B \to AB}$$
1. **Síntese Total:** Todos os reagentes são substâncias simples puras:
   $$\text{C}_{(s)} + \text{O}_{2(g)} \to \text{CO}_{2(g)}\quad\text{ou}\quad\text{N}_{2(g)} + 3\,\text{H}_{2(g)} \to 2\,\text{NH}_{3(g)}$$
2. **Síntese Parcial:** Pelo menos um dos reagentes é uma substância composta:
   $$\text{CaO}_{(s)} + \text{H}_2\text{O}_{(l)} \to \text{Ca(OH)}_{2(s)}\quad\text{ou}\quad\text{SO}_{3(g)} + \text{H}_2\text{O}_{(l)} \to \text{H}_2\text{SO}_{4(aq)}$$

#### B) Reações de Análise ou Decomposição
Ocorrem quando **uma única substância reagente composta é cindida ou desdobrada em duas ou mais substâncias produtos mais simples**:
$$\mathbf{AB \to A + B}$$
Conforme o agente energético que provoca a quebra, a decomposição recebe nomes específicos:
1. **Pirólise ou Termólise:** Decomposição provocada exclusivamente pela ação do **calor ($\Delta$)**:
   $$\text{CaCO}_{3(s)} \xrightarrow{\Delta} \text{CaO}_{(s)} + \text{CO}_{2(g)}\uparrow$$
   $$2\,\text{KClO}_{3(s)} \xrightarrow{\Delta} 2\,\text{KCl}_{(s)} + 3\,\text{O}_{2(g)}\uparrow$$
2. **Fotólise:** Decomposição provocada pela incidência de **energia luminosa (fótons, $h\nu$ ou $\lambda$):**
   $$2\,\text{H}_2\text{O}_{2(aq)} \xrightarrow{\text{luz}} 2\,\text{H}_2\text{O}_{(l)} + \text{O}_{2(g)}\uparrow$$
   $$2\,\text{AgBr}_{(s)} \xrightarrow{\text{luz}} 2\,\text{Ag}_{(s)} + \text{Br}_{2(l)}\quad(\text{base da fotografia analógica clássica})$$
3. **Eletrólise:** Decomposição provocada pela passagem forçada de uma **corrente elétrica contínua** através de um eletrólito fundido ou em solução aquosa:
   $$2\,\text{H}_2\text{O}_{(l)} \xrightarrow{\text{eletricidade}} 2\,\text{H}_{2(g)}\uparrow + \text{O}_{2(g)}\uparrow$$
   $$2\,\text{NaCl}_{(l)} \xrightarrow{\text{eletrólise ígnea}} 2\,\text{Na}_{(l)} + \text{Cl}_{2(g)}\uparrow$$

#### C) Reações de Simples Troca, Deslocamento ou Substituição
Ocorrem quando **uma substância simples reage com uma substância composta, deslocando um dos elementos desta e assumindo o seu lugar**, gerando uma nova substância simples e uma nova substância composta:
$$\mathbf{A + BC \to AC + B}$$
- Trata-se invariavelmente de uma reação de **oxirredução**.
- *Exemplo com Metal:* O zinco desloca o hidrogênio do ácido:
  $$\text{Zn}_{(s)} + 2\,\text{HCl}_{(aq)} \to \text{ZnCl}_{2(aq)} + \text{H}_{2(g)}\uparrow$$
- *Exemplo com Ametal:* O cloro desloca o bromo do sal:
  $$\text{Cl}_{2(g)} + 2\,\text{NaBr}_{(aq)} \to 2\,\text{NaCl}_{(aq)} + \text{Br}_{2(l)}$$

#### D) Reações de Dupla Troca, Permuta ou Metátese
Ocorrem quando **duas substâncias compostas reagem entre si, permutando mutuamente seus cátions e ânions**, originando duas novas substâncias compostas:
$$\mathbf{AB + CD \to AD + CB}$$
- **NÃO OCORRE VARIAÇÃO DE NOX** (não é reação de oxirredução).
- *Exemplo de Precipitação:*
  $$\text{AgNO}_{3(aq)} + \text{NaCl}_{(aq)} \to \mathbf{AgCl_{(s)}\downarrow} + \text{NaNO}_{3(aq)}$$
- *Exemplo de Neutralização Ácido-Base Clássica:*
  $$\text{H}_2\text{SO}_{4(aq)} + 2\,\text{NaOH}_{(aq)} \to \text{Na}_2\text{SO}_{4(aq)} + 2\,\text{H}_2\text{O}_{(l)}$$

---

## Exemplos (Na Prática)

### Exemplo 1: Balanceamento Completo pelo Método MACHO
Balanceie a equação química de neutralização entre o hidróxido de alumínio e o ácido sulfúrico:
$$\text{Al(OH)}_3 + \text{H}_2\text{SO}_4 \to \text{Al}_2(\text{SO}_4)_3 + \text{H}_2\text{O}$$

**Aplicação Metódica do MACHO:**
1. **M (Metal — Alumínio):** Nos produtos temos $2$ alumínios no $\text{Al}_2(\text{SO}_4)_3$. Coloca-se o coeficiente $2$ no $\text{Al(OH)}_3$:
   $$\mathbf{2}\,\text{Al(OH)}_3 + \text{H}_2\text{SO}_4 \to \text{Al}_2(\text{SO}_4)_3 + \text{H}_2\text{O}$$
2. **A (Ametal — Enxofre):** Nos produtos temos $3$ enxofres no $\text{Al}_2(\text{SO}_4)_3$. Coloca-se o coeficiente $3$ no $\text{H}_2\text{SO}_4$:
   $$2\,\text{Al(OH)}_3 + \mathbf{3}\,\text{H}_2\text{SO}_4 \to \text{Al}_2(\text{SO}_4)_3 + \text{H}_2\text{O}$$
3. **C (Carbono):** Não há carbono na reação.
4. **H (Hidrogênio):**
   - Nos reagentes temos: $(2 \times 3) + (3 \times 2) = 6 + 6 = 12$ hidrogênios.
   - Para obter $12$ hidrogênios nos produtos, coloca-se o coeficiente $6$ na molécula de água ($6 \times 2 = 12$):
     $$2\,\text{Al(OH)}_3 + 3\,\text{H}_2\text{SO}_4 \to \text{Al}_2(\text{SO}_4)_3 + \mathbf{6}\,\text{H}_2\text{O}$$
5. **O (Oxigênio — Conferência Automática):**
   - Oxigênios nos reagentes: $(2 \times 3) + (3 \times 4) = 6 + 12 = 18$ átomos de $\text{O}$.
   - Oxigênios nos produtos: $(3 \times 4) + (6 \times 1) = 12 + 6 = 18$ átomos de $\text{O}$.
- **Equação Final Perfeitamente Balanceada:**
  $$\mathbf{2\,Al(OH)_3 + 3\,H_2SO_4 \to 1\,Al_2(SO_4)_3 + 6\,H_2O}$$
  Soma dos menores coeficientes inteiros estequiométricos: $2 + 3 + 1 + 6 = \mathbf{12}$.

---

### Exemplo 2: Classificação Cruzada de Quatro Transformações
Classifique rigorosamente cada uma das transformações abaixo:
1. $\text{Fe} + \text{CuSO}_4 \to \text{FeSO}_4 + \text{Cu}$
2. $2\,\text{NaN}_3 \xrightarrow{\text{choque}} 2\,\text{Na} + 3\,\text{N}_2$ (reação do airbag automotivo)
3. $\text{NH}_3 + \text{HCl} \to \text{NH}_4\text{Cl}$
4. $\text{BaCl}_2 + \text{Na}_2\text{SO}_4 \to \text{BaSO}_4 + 2\,\text{NaCl}$

**Resolução:**
1. A substância simples ferro ($\text{Fe}$) desloca o cobre do sulfato cúprico: **Reação de Simples Troca (Deslocamento)**.
2. A substância composta azida de sódio ($\text{NaN}_3$) é cindida em sódio metálico e gás nitrogênio: **Reação de Análise ou Decomposição**.
3. A amônia e o cloreto de hidrogênio unem-se formando o sal cloreto de amônio: **Reação de Síntese ou Adição**.
4. Dois sais solúveis trocam seus ânions gerando sulfato de bário insolúvel e cloreto de sódio: **Reação de Dupla Troca (Metátese)**.

---

## Erros Comuns

| Padrão de Erro | Explicação Conceitual | Raciocínio Corretivo |
|---|---|---|
| Alterar o subíndice molecular durante o balanceamento. | O aluno escreve $\text{H}_2 + \text{O}_2 \to \text{H}_2\text{O}_2$ achando que balanceou a formação da água. | Mudar o subíndice transforma a água em água oxigenada, que é uma substância completamente diferente. Deve-se ajustar **exclusivamente os coeficientes à frente**: $2\,\text{H}_2 + \text{O}_2 \to 2\,\text{H}_2\text{O}$. |
| Classificar reações de dupla troca como reações de oxirredução. | O estudante assume que toda reação envolve transferência de elétrons. | Reações de dupla troca ordinárias (como precipitações e neutralizações ácidobase) **NÃO alteram o NOX** de nenhum átomo participante. Apenas as reações de simples troca, combustão e eletrólise são redox. |
| Iniciar o balanceamento de tentativas pelo oxigênio ou hidrogênio. | O aluno tenta balancear o $\text{O}$ primeiro, entrando em círculos de frações repetidas. | O oxigênio e o hidrogênio aparecem em múltiplas substâncias diferentes. Siga rigorosamente a ordem **M.A.C.H.O.** (metais e ametais primeiro); o oxigênio fecha sozinho no final. |
| Esquecer de multiplicar os átomos que estão dentro de parênteses pelo subíndice externo. | O aluno vê $\text{Al}_2(\text{SO}_4)_3$ e conta apenas 4 oxigênios. | O subíndice fora do parêntese multiplica todos os índices internos: no $\text{Al}_2(\text{SO}_4)_3$ temos $3 \times 1 = 3$ enxofres e $3 \times 4 = 12$ oxigênios. |

---

## Conexões Interdisciplinares

- **Engenharia Automobilística e Segurança Viária:** O acionamento em milissegundos dos **Airbags** veiculares decorre da decomposição por detonação elétrica ultrarrápida da azida de sódio sólida ($2\,\text{NaN}_{3(s)} \to 2\,\text{Na}_{(s)} + 3\,\text{N}_{2(g)}$), liberando mais de 60 litros de gás nitrogênio que inflam a bolsa de nylon antes do impacto do motorista contra o volante.
- **Metalurgia e Altos-Fornos:** A produção de ferro gusa apoia-se em reações sucessivas de simples troca e redução do óxido de ferro por monóxido de carbono ($\text{Fe}_2\text{O}_3 + 3\,\text{CO} \to 2\,\text{Fe} + 3\,\text{CO}_2$).
- **Bioquímica e Fotossíntese Clorofiliana:** A fotólise da água na fase clara da fotossíntese ($2\,\text{H}_2\text{O} \xrightarrow{h\nu} 4\,\text{H}^+ + 4\,e^- + \text{O}_2$) utiliza a energia dos fótons solares para cindir a molécula de água, liberando o gás oxigênio respiratório para a biosfera.
- **Tratamento de Efluentes por Eletrofloculação:** Indústrias têxteis empregam a eletrólise com eletrodos de sacrifício de ferro e alumínio para decompor quimicamente corantes azo e precipitar poluentes por dupla troca e coagulação.

---

## Resumo para Revisão

- **Equação Química:** Representação simbólica com reagentes à esquerda e produtos à direita, com estados físicos $(s, l, g, aq)$.
- **Conservação das Massas:** A quantidade de átomos de cada elemento deve ser rigorosamente igual nos dois membros, sem alteração de subíndices de fórmulas.
- **Regra do MACHO:** Ordem prioritária de balanceamento por tentativas: Metais $\to$ Ametais $\to$ Carbono $\to$ Hidrogênio $\to$ Oxigênio.
- **Classificação Sistemática:**
  - *Síntese ou Adição:* $A + B \to AB$ (total ou parcial).
  - *Análise ou Decomposição:* $AB \to A + B$ (pirólise pelo calor, fotólise pela luz, eletrólise por corrente elétrica).
  - *Simples Troca ou Deslocamento:* $A + BC \to AC + B$ (sempre oxirredução).
  - *Dupla Troca ou Metátese:* $AB + CD \to AD + CB$ (sem variação de NOX).
- Próximo tópico recomendado na sequência curricular: [Condições de Ocorrência e Reatividade nas Reações Inorgânicas](qui1-c14-obj2-ocorrencia-reacoes-reatividade-inorganica.md).

---

## Referências

- ATKINS, Peter; JONES, Loretta. *Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente*. 7. ed. Porto Alegre: Bookman, 2018.
- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*. Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.
- BROWN, Theodore L.; LEMAY, H. Eugene; BURSTEN, Bruce E.; MURPHY, Catherine J.; WOODWARD, Patrick M.; STOLTZFUS, Matthew W. *Química: A Ciência Central*. 13. ed. São Paulo: Pearson Education do Brasil, 2016.
- FELTRE, Ricardo. *Química: Química Geral (Volume 1)*. 6. ed. São Paulo: Moderna, 2004.
- RUSSELL, John B. *Química Geral (Volume 1)*. 2. ed. São Paulo: Makron Books, 1994.

---
> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`qui1-c14-obj1-equacoes-balanceamento-classificacao-exercicios.md`) utilizando a skill **Exercise Creator**.

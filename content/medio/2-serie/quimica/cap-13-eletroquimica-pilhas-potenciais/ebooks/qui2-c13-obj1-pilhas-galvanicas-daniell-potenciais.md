---
série: "2ª Série"
disciplina: "Química"
unidade_temática: "Eletroquímica I — Pilhas Galvânicas e Potenciais de Eletrodo"
objeto_de_conhecimento: "Pilhas Galvânicas, Pilha de Daniell, Potenciais Padrão e Espontaneidade"
habilidades: "EM13CNT101, EM13CNT301, EM13CNT302"
pré-requisitos: "Reações de Oxirredução e Número de Oxidação (qui1-c17-obj1-conceito-oxirreducao-nox.md)"
nível_dificuldade: "Avançado"
tempo_estimado_de_leitura: "35 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Eletroquímica", "Pilha Galvânica", "Pilha de Daniell", "Ânodo e Cátodo", "Ponte Salina", "Potencial Padrão de Redução", "Força Eletromotriz", "Energia Livre de Gibbs"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); FELTRE, Ricardo. Química: Físico-Química (Volume 2). Moderna, 2004; ATKINS, Peter; JONES, Loretta. Princípios de Química. Bookman, 2018; BROWN, Theodore L. et al. Química: A Ciência Central. Pearson, 2016; RUSSELL, John B. Química Geral. McGraw-Hill, 1994."
---

# Pilhas Galvânicas, Pilha de Daniell, Potenciais Padrão e Espontaneidade

## Conceitos

### 1. Fundamentos da Eletroquímica e Células Galvânicas
A **Eletroquímica** é o ramo da físico-química que investiga os fenômenos de interconversão entre a **energia química** armazenada nas ligações intramoleculares e a **energia elétrica** transportada pelo fluxo direcionado de elétrons (Feltre, 2004, p. 350).

Quando uma lâmina de zinco metálico ($\text{Zn}$) é mergulhada diretamente em uma solução aquosa azul de sulfato de cobre(II) ($\text{CuSO}_4$), ocorre uma reação espontânea e imediata de oxirredução:
$$\text{Zn}_{(s)} + \text{Cu}^{2+}_{(aq)} \to \text{Zn}^{2+}_{(aq)} + \text{Cu}_{(s)}$$
O zinco transfere elétrons diretamente para os íons cobre em escala microscópica no ponto de contato. A energia liberada pela quebra e formação de ligações dissipa-se integralmente na forma de calor para o meio ambiente ($\Delta H < 0$).

Para converter essa energia química em trabalho elétrico útil, é necessário **separar fisicamente a semirreação de oxidação da semirreação de redução** em compartimentos distintos, forçando os elétrons cedidos pelo agente redutor a transitarem através de um condutor metálico externo (circuito elétrico) até alcançarem o agente oxidante. Esse dispositivo físico-químico ordenado denomina-se **célula galvânica**, **célula voltaica** ou simplesmente **pilha**.

### 2. A Pilha Clássica de John Frederic Daniell (1836)
A pilha concebida pelo meteorologista e químico britânico John Frederic Daniell em 1836 é o modelo paradigmático para o estudo dos sistemas eletroquímicos:

#### A. Arquitetura dos Compartimentos e Eletrodos:
1. **Semicélula Anódica (Ânodo):**
   - Constituída por uma placa metálica de zinco puro ($\text{Zn}$) imersa em solução aquosa de sulfato de zinco ($\text{ZnSO}_4$) $1{,}0\,\text{mol/L}$.
   - O zinco metálico possui maior tendência a oxidar-se (perder elétrons). Ocorre corrosão da placa:
   $$\text{Zn}_{(s)} \to \text{Zn}^{2+}_{(aq)} + 2\,e^- \quad (\text{Oxidação})$$
   - **Polo Negativo ($-$)**: Os elétrons liberados pela oxidação concentram-se momentaneamente na superfície da placa metálica de zinco antes de ingressarem no circuito externo.
   - **Massa da lâmina de zinco:** Diminui continuamente com o funcionamento da pilha.
   - **Concentração de íons $[\text{Zn}^{2+}]$ na solução:** Aumenta progressivamente.

2. **Semicélula Catódica (Cátodo):**
   - Constituída por uma placa de cobre metálico puro ($\text{Cu}$) imersa em solução aquosa de sulfato de cobre(II) ($\text{CuSO}_4$) $1{,}0\,\text{mol/L}$.
   - Os elétrons que chegam pelo circuito externo são capturados pelos cátions de cobre da solução que colidem com a placa:
   $$\text{Cu}^{2+}_{(aq)} + 2\,e^- \to \text{Cu}_{(s)} \quad (\text{Redução})$$
   - **Polo Positivo ($+$)**: Possui maior potencial elétrico e atrai os elétrons do circuito.
   - **Massa da lâmina de cobre:** Aumenta continuamente pelo depósito de cobre metálico avermelhado.
   - **Concentração de íons $[\text{Cu}^{2+}]$ na solução:** Diminui progressivamente, provocando o desbotamento gradativo da coloração azul característica da solução.

3. **Sentido do Fluxo de Elétrons:**
   Os elétrons fluem espontaneamente pelo circuito metálico externo **do ânodo para o cátodo** ($\text{Zn} \to \text{Cu}$), impulsionados pela diferença de potencial eletroquímico.

#### B. A Função Crítica da Ponte Salina:
A **ponte salina** consiste em um tubo de vidro em formato de "U" invertido preenchido com um eletrólito inerte e altamente condutor em meio gelatinoso (ágar-ágar saturado com cloreto de potássio, $\text{KCl}$, ou nitrato de potássio, $\text{KNO}_3$).
- Se a ponte salina não estivesse presente, a oxidação contínua do ânodo geraria um acúmulo excessivo de cargas positivas livres ($\text{Zn}^{2+}$) na semicélula anódica, enquanto a redução catódica geraria excesso de cargas negativas livres ($\text{SO}_4^{2-}$). Esse desbalanceamento eletrostático geraria um campo elétrico reverso que paralisaria o fluxo de elétrons em frações de segundo.
- **Funções da Ponte Salina:**
  1. Fechar o circuito elétrico permitindo a condução eletrolítica por migração iônica.
  2. Manter a **eletroneutralidade das soluções**: ânions ($\text{Cl}^-$ ou $\text{NO}_3^-$) migram da ponte salina em direção à semicélula anódica para neutralizar o excesso de $\text{Zn}^{2+}$; cátions ($\text{K}^+$) migram em direção à semicélula catódica para neutralizar o excesso de ânions $\text{SO}_4^{2-}$ remanescentes.

#### C. Convenção Notacional da IUPAC para Pilhas:
A União Internacional de Química Pura e Aplicada (IUPAC) padroniza a representação textual de células galvânicas dispondo o ânodo (oxidação) à esquerda e o cátodo (redução) à direita, separados por barras verticais:
$$\text{Ânodo (s)} \mid \text{Eletrólito Anódico (aq)} \parallel \text{Eletrólito Catódico (aq)} \mid \text{Cátodo (s)}$$
- Barra simples ($\mid$): representa a interface entre fases físicas diferentes (sólido/líquido).
- Barra dupla ($\parallel$): representa a ponte salina ou diafragma poroso.
Para a Pilha de Daniell em condições padrão:
$$\mathbf{\text{Zn}_{(s)} \mid \text{Zn}^{2+}_{(aq)}\,(1{,}0\,\text{mol/L}) \parallel \text{Cu}^{2+}_{(aq)}\,(1{,}0\,\text{mol/L}) \mid \text{Cu}_{(s)}}$$

### 3. O Eletrodo Padrão de Hidrogênio (EPH) e Potenciais de Eletrodo
O potencial elétrico absoluto de uma semicélula isolada não pode ser mensurado isoladamente, pois a oxidação ou redução só ocorrem quando há acoplamento eletroquímico com outro eletrodo. Torna-se indispensável definir um eletrodo de referência universal.

A comunidade científica internacional convencionou como padrão primário universal o **Eletrodo Padrão de Hidrogênio (EPH)**:
- Constituído por uma lâmina de platina platinada (metal inerte com alta área superficial catalítica) imersa em solução aquosa de íons $\text{H}^+$ com atividade unitária ($[\text{H}^+] = 1{,}0\,\text{mol/L}$), borbulhada continuamente com gás hidrogênio molecular puro ($\text{H}_2$) sob pressão de $1{,}0\,\text{atm}$ ($100\,\text{kPa}$) e mantida a $25\,^\circ\text{C}$ ($298\,\text{K}$).
- A IUPAC atribuiu arbitrariamente o valor de **zero volt** ao potencial padrão de redução do hidrogênio:
$$2\,\text{H}^+_{(aq)}\,(1{,}0\,\text{mol/L}) + 2\,e^- \rightleftharpoons \text{H}_{2(g)}\,(1{,}0\,\text{atm}) \quad (\mathbf{E^\circ = 0{,}00\,\text{V}})$$

Ao conectar qualquer semicélula de interesse em condições padrão ao EPH, a diferença de potencial registrada no voltímetro corresponde numericamente ao **Potencial Padrão de Redução ($E^\circ$)** da referida semicélula:
- **Espécies com $E^\circ > 0{,}00\,\text{V}$:** Possuem maior tendência a receber elétrons (reduzir-se) do que os íons $\text{H}^+$. Atuam preferencialmente como agentes oxidantes (ex: $\text{F}_2$, $\text{Au}^{3+}$, $\text{Cl}_2$, $\text{Cu}^{2+}$).
- **Espécies com $E^\circ < 0{,}00\,\text{V}$:** Possuem menor tendência a receber elétrons do que $\text{H}^+$ (ou, equivalentemente, sua forma metálica reduzida possui maior tendência a oxidar-se do que o gás $\text{H}_2$). Atuam preferencialmente como agentes redutores (ex: $\text{Li}$, $\text{K}$, $\text{Na}$, $\text{Mg}$, $\text{Zn}$, $\text{Fe}$).

### 4. Cálculo da Força Eletromotriz ($\Delta E^\circ$ ou fem) e Espontaneidade
A **Força Eletromotriz Padrão ($\Delta E^\circ$ ou fem)** de uma pilha galvânica operando em condições padrão ($25\,^\circ\text{C}$, $1\,\text{atm}$, soluções $1{,}0\,\text{mol/L}$) é calculada pela diferença algébrica entre os potenciais de redução dos dois eletrodos:
$$\mathbf{\Delta E^\circ = E^\circ_{\text{redução (cátodo)}} - E^\circ_{\text{redução (ânodo)}} = E^\circ_{\text{maior}} - E^\circ_{\text{menor}}}$$

Regra de Ouro da Espontaneidade Eletroquímica:
- O eletrodo com o **maior potencial padrão de redução ($E^\circ_{\text{maior}}$)** sofre obrigatoriamente **redução** $\implies$ atua como **Cátodo (Polo $+$)**.
- O eletrodo com o **menor potencial padrão de redução ($E^\circ_{\text{menor}}$)** sofre obrigatoriamente **oxidação** $\implies$ atua como **Ânodo (Polo $-$)**.
- Para qualquer pilha galvânica operando espontaneamente, a fem calculada deve ser rigorosamente **positiva ($\Delta E^\circ > 0$)**.

#### Relação com a Variação da Energia Livre de Gibbs ($\Delta G^\circ$)
A conexão entre a eletroquímica e a termodinâmica clássica expressa-se pela equação fundamental de Gibbs-Helmholtz:
$$\mathbf{\Delta G^\circ = -n \cdot F \cdot \Delta E^\circ}$$
- $n$: número de mols de elétrons transferidos na equação redox balanceada global.
- $F$: Constante de Faraday ($96.485\,\text{C/mol}$ de elétrons).
- $\Delta E^\circ$: força eletromotriz em Volts ($\text{J/C}$).

Análise Termodinâmica:
- Se $\Delta E^\circ > 0 \implies \Delta G^\circ < 0$: o processo químico é **espontâneo** (célula galvânica/pilha).
- Se $\Delta E^\circ < 0 \implies \Delta G^\circ > 0$: o processo é **não espontâneo** (eletrólise forçada).
- Se $\Delta E^\circ = 0 \implies \Delta G^\circ = 0$: a pilha atingiu o **equilíbrio eletroquímico** (pilha completamente descarregada).

## Exemplos (Na Prática)

### Exemplo 1: Determinação da fem da Pilha de Daniell em Condições Padrão
Considere os potenciais padrão de redução fornecidos pela tabela da IUPAC a $25\,^\circ\text{C}$:
- $\text{Zn}^{2+}_{(aq)} + 2\,e^- \rightleftharpoons \text{Zn}_{(s)} \quad E^\circ = -0{,}76\,\text{V}$
- $\text{Cu}^{2+}_{(aq)} + 2\,e^- \rightleftharpoons \text{Cu}_{(s)} \quad E^\circ = +0{,}34\,\text{V}$

**Passo 1: Identificar o cátodo e o ânodo pela magnitude dos potenciais:**
- $E^\circ(\text{Cu}^{2+}/\text{Cu}) = +0{,}34\,\text{V} > E^\circ(\text{Zn}^{2+}/\text{Zn}) = -0{,}76\,\text{V}$.
- Logo, o cobre tem maior tendência a reduzir: **Cátodo (Polo $+$)**.
- O zinco tem menor potencial de redução (maior tendência a oxidar): **Ânodo (Polo $-$)**.

**Passo 2: Escrever as semirreações e a equação global:**
- Oxidação (Ânodo): $\text{Zn}_{(s)} \to \text{Zn}^{2+}_{(aq)} + 2\,e^-$
- Redução (Cátodo): $\text{Cu}^{2+}_{(aq)} + 2\,e^- \to \text{Cu}_{(s)}$
- Global Redox: $\text{Zn}_{(s)} + \text{Cu}^{2+}_{(aq)} \to \text{Zn}^{2+}_{(aq)} + \text{Cu}_{(s)}$

**Passo 3: Calcular a força eletromotriz ($\Delta E^\circ$):**
$$\Delta E^\circ = E^\circ_{\text{cátodo}} - E^\circ_{\text{ânodo}} = (+0{,}34\,\text{V}) - (-0{,}76\,\text{V}) = +0{,}34 + 0{,}76 = \mathbf{+1{,}10\,\text{V}}$$
Como $\Delta E^\circ = +1{,}10\,\text{V} > 0$, a reação é espontânea, operando com tensão padrão de $1{,}10\,\text{V}$.

**Passo 4: Calcular a energia livre padrão ($\Delta G^\circ$):**
$$\Delta G^\circ = -n F \Delta E^\circ = -2 \times 96.485\,\text{C/mol} \times 1{,}10\,\text{J/C} \approx -212.267\,\text{J/mol} \approx -212{,}3\,\text{kJ/mol}$$
O valor acentuadamente negativo ($\Delta G^\circ < 0$) confirma a elevada espontaneidade termodinâmica da transformação.

### Exemplo 2: Previsão da Espontaneidade de Reações em Recipientes Metálicos
Pode-se armazenar com segurança uma solução aquosa de nitrato de níquel(II) ($\text{Ni(NO}_3)_2$) em um frasco feito de alumínio metálico?
Dados:
- $\text{Al}^{3+}_{(aq)} + 3\,e^- \rightleftharpoons \text{Al}_{(s)} \quad E^\circ = -1{,}66\,\text{V}$
- $\text{Ni}^{2+}_{(aq)} + 2\,e^- \rightleftharpoons \text{Ni}_{(s)} \quad E^\circ = -0{,}25\,\text{V}$

**Análise:**
Para que o recipiente de alumínio atacasse quimicamente a solução, o alumínio precisaria oxidar ($\text{Al} \to \text{Al}^{3+} + 3e^-$) e os íons níquel precisariam reduzir ($\text{Ni}^{2+} + 2e^- \to \text{Ni}$).
- Potencial do receptor de elétrons (redução do $\text{Ni}^{2+}$): $E^\circ = -0{,}25\,\text{V}$.
- Potencial do doador de elétrons (redução do $\text{Al}^{3+}$): $E^\circ = -1{,}66\,\text{V}$.
$$\Delta E^\circ = E^\circ_{\text{redução}} - E^\circ_{\text{oxidação}} = (-0{,}25\,\text{V}) - (-1{,}66\,\text{V}) = +1{,}41\,\text{V}$$
Como $\Delta E^\circ = +1{,}41\,\text{V} > 0$, a reação redox entre o alumínio metálico e os íons níquel é altamente espontânea. O alumínio seria rapidamente corroído e perfurado, destruindo o frasco. Logo, **não se pode armazenar** essa solução em recipiente de alumínio.

## Erros Comuns

| Concepção Incorreta | Realidade Físico-Química e Justificativa Teórica |
| :--- | :--- |
| Multiplicar o valor do potencial padrão de redução ($E^\circ$) pelo coeficiente estequiométrico ao balancear a equação global redox. | O potencial elétrico é uma **propriedade intensiva** (mede energia por unidade de carga, $\text{J/C}$), e não extensiva. Ele independe da quantidade de matéria ou dos coeficientes de balanceamento da reação. |
| Trocar o sinal do potencial de redução e também subtraí-lo na fórmula de $\Delta E^\circ$. | Deve-se utilizar uma convenção consistente: ou calcula-se $\Delta E^\circ = E^\circ_{\text{maior}} - E^\circ_{\text{menor}}$ mantendo ambos como potenciais de redução, ou inverte-se o sinal da oxidação e soma-se: $\Delta E^\circ = E^\circ_{\text{red}} + E^\circ_{\text{ox}}$. Aplicar ambas as operações simultaneamente gera erro de sinal. |
| Supor que os elétrons trafeguem através da solução aquosa e da ponte salina. | Elétrons deslocam-se **exclusivamente através do circuito condutor metálico externo**. Na solução aquosa e na ponte salina, a corrente elétrica é transportada unicamente pela **migração de íons solvatados**. |
| Acreditar que a massa do ânodo aumente durante a reação da pilha. | No ânodo ocorre oxidação: átomos do metal neutro perdem elétrons e passam para a solução na forma de cátions hidratados, acarretando **perda de massa (corrosão) da placa anódica**. |
| Assumir que o cátodo seja sempre o eletrodo com placa de cobre. | O cátodo é definido pelo processo químico que nele ocorre: o cátodo é o eletrodo onde ocorre **redução**, qualquer que seja a identidade dos elementos químicos envolvidos. |

## Conexões Interdisciplinares

### 1. Neurobiologia e Eletrofisiologia: Potenciais de Membrana e Sinapses
O funcionamento do cérebro humano e a propagação de impulsos nervosos operam através de gradientes eletroquímicos comparáveis aos das semicélulas galvânicas. A bomba de sódio-potássio ($\text{Na}^+/\text{K}^+$-ATPase) transporta ativamente íons contra seus gradientes de concentração, mantendo um potencial elétrico transmembrana em repouso de aproximadamente $-70\,\text{mV}$ no interior do axônio neuronal. Quando um neurotransmissor abre canais iônicos voltagem-dependentes, a entrada maciça de íons $\text{Na}^+$ e a saída subsequente de $\text{K}^+$ geram ondas despolarizantes transitórias de potencial de ação que transmitem estímulos sensoriais a velocidades de até $120\,\text{m/s}$.

### 2. Engenharia Aeroespacial: Pilhas Térmicas e Sondas Interplanetárias
Em missões espaciais de longa duração para os confins do Sistema Solar (como as sondas Voyager e os rovers marcianos Curiosity e Perseverance), a luz solar é fraca demais para alimentar painéis fotovoltaicos. A eletricidade necessária para a instrumentação científica é gerada por **Geradores Termoelétricos de Radioisótopos (RTG)**. O decaimento radioativo alfa do dióxido de plutônio-238 aquece termopares bimetálicos, gerando corrente elétrica por efeito Seebeck diretamente através da diferença de potenciais termoelétricos mantida entre a fonte aquecida e o frio do vácuo espacial.

### 3. História da Ciência: A Polêmica Galvani versus Volta
No final do século XVIII, a descoberta da bioeletricidade desencadeou uma histórica contenda científica entre Luigi Galvani e Alessandro Volta. Galvani observou que pernas de rãs dissecadas contraíam-se ao serem tocadas simultaneamente por pinças de ferro e cobre, postulando a existência de uma misteriosa "eletricidade animal" intrínseca aos tecidos vivos. Volta demonstrou brilhantemente que a fonte real da eletricidade residia no contato bimetálico entre dois metais dissimilares mediados pelo fluido salino condutor do tecido biológico, invenção que culminou em 1800 na criação da Pilha Voltaica de discos alternados de zinco e prata, inaugurando a era moderna da eletroquímica.

## Resumo para Revisão

- **Célula Galvânica (Pilha):** Dispositivo que converte energia química espontânea ($\Delta G^\circ < 0$) em energia elétrica útil através da separação das semirreações redox.
- **Mnemônico Vogal/Consoante:**
  - **A**nódo $\to$ **O**xidação (perda de elétrons, polo negativo, corrosão da placa, concentração de cátions aumenta).
  - **C**átodo $\to$ **R**edução (ganho de elétrons, polo positivo, depósito metálico, concentração de cátions diminui).
- **Sentido dos Elétrons:** Sempre do Ânodo para o Cátodo pelo circuito externo ($\text{Ânodo} \to \text{Cátodo}$).
- **Ponte Salina:** Fecha o circuito elétrico e mantém a neutralidade das soluções por migração iônica (ânions vão para o ânodo; cátions vão para o cátodo).
- **Potencial Padrão ($E^\circ$):** Medido frente ao Eletrodo Padrão de Hidrogênio ($E^\circ = 0{,}00\,\text{V}$).
  - Maior $E^\circ \implies$ Cátodo (Redução).
  - Menor $E^\circ \implies$ Ânodo (Oxidação).
- **Cálculo da Tensão:** $\Delta E^\circ = E^\circ_{\text{cátodo}} - E^\circ_{\text{ânodo}} = E^\circ_{\text{maior}} - E^\circ_{\text{menor}} > 0$.
- **Termodinâmica:** $\Delta G^\circ = -n F \Delta E^\circ$. Reações espontâneas possuem $\Delta E^\circ > 0$ e $\Delta G^\circ < 0$.

## Referências

- ATKINS, Peter; JONES, Loretta; LAVERMAN, Leroy. **Princípios de Química**: Questionando a vida moderna e o meio ambiente. 7. ed. Porto Alegre: Bookman, 2018.
- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**: Ensino Médio — Área de Ciências da Natureza e suas Tecnologias. Brasília: MEC, 2018.
- BROWN, Theodore L. et al. **Química**: A Ciência Central. 13. ed. São Paulo: Pearson Education do Brasil, 2016.
- CHANG, Raymond; GOLDSBY, Kenneth A. **Química**. 11. ed. Porto Alegre: AMGH, 2013.
- FELTRE, Ricardo. **Química**: Físico-Química. v. 2. 6. ed. São Paulo: Moderna, 2004.
- RUSSELL, John B. **Química Geral**. 2. ed. São Paulo: Makron Books, 1994. v. 2.

---
série: "2ª Série"
disciplina: "Química"
unidade_temática: "Equilíbrios Químicos Homogêneos"
objeto_de_conhecimento: "Reversibilidade Química, Dinâmica do Equilíbrio e Constantes Kc e Kp"
habilidades: "EM13CNT101, EM13CNT301, EM13CNT302"
pré-requisitos: "Cinética Química e Lei de Ação das Massas (qui2-c08-obj1-lei-acao-massas-ordem-mecanismo.md)"
nível_dificuldade: "Intermediário"
tempo_estimado_de_leitura: "35 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Equilíbrio Químico Dinâmico", "Reversibilidade Química", "Constante de Equilíbrio Kc", "Constante de Equilíbrio Kp", "Quociente de Reação Qc", "Lei de Ação das Massas", "Grau de Conversão", "Equilíbrios Gasosos"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); FELTRE, Ricardo. Química: Físico-Química (Volume 2). Moderna, 2004; ATKINS, Peter; JONES, Loretta. Princípios de Química. Bookman, 2018; BROWN, Theodore L. et al. Química: A Ciência Central. Pearson, 2016; RUSSELL, John B. Química Geral. McGraw-Hill, 1994."
---

# Reversibilidade Química, Dinâmica do Equilíbrio e Constantes Kc e Kp

## Conceitos

### 1. Reversibilidade Química e o Conceito de Equilíbrio Dinâmico
Na termodinâmica clássica e na cinética química elementar, muitas reações são frequentemente tratadas como processos unidirecionais ou irreversíveis, nos quais reagentes colidem eficazmente para gerar produtos até que ao menos um dos reagentes limitantes seja completamente exaurido. Contudo, em sistemas fechados e sob condições energéticas apropriadas, a esmagadora maioria das transformações químicas possui caráter estritamente reversível: à medida que os produtos são sintetizados, suas moléculas também passam a colidir entre si com energia suficiente e orientação espacial favorável para regenerar os reagentes originais.

Considere uma reação elementar hipotética e reversível em fase homogênea:
$$aA + bB \\rightleftharpoons cC + dD$$

No instante inicial ($t = 0$), apenas as espécies $A$ e $B$ encontram-se presentes no reator. A velocidade da reação direta ($v_d$), governada pela lei cinética de ação das massas, é máxima:
$$v_d = k_d [A]^a [B]^b$$

Conforme a transformação avança no tempo, as concentrações molares $[A]$ e $[B]$ diminuem continuamente em decorrência do consumo de matéria, provocando uma desaceleração progressiva de $v_d$. Concomitantemente, formam-se as moléculas de $C$ e $D$. Inicialmente, a velocidade da reação inversa ($v_i$) é nula ($v_i = 0$ em $t = 0$), mas cresce exponencialmente ou linearmente de acordo com a regeneração dos reagentes:
$$v_i = k_i [C]^c [D]^d$$

O estado de **equilíbrio químico dinâmico** é formalmente atingido no instante exato $t_{eq}$ em que a velocidade da reação direta iguala-se à velocidade da reação inversa:
$$v_d = v_i$$

É imperativo salientar a natureza estritamente **dinâmica** dessa condição físico-química. O equilíbrio químico não representa um estado de paralisia mecânica ou cessação de colisões moleculares em escala microscópica. Ao contrário: as reações direta e inversa continuam ocorrendo incessantemente e com taxas rigorosamente idênticas. Do ponto de vista macroscópico, contudo, todas as propriedades mensuráveis do sistema — tais como temperatura, pressão total, condutividade elétrica, coloração e, principalmente, as concentrações molares de todas as espécies químicas envolvidas — permanecem rigorosamente constantes e invariantes ao longo do tempo.

### 2. A Dedução Termodinâmica e a Lei de Ação das Massas
A formulação quantitativa que descreve a distribuição de reagentes e produtos no equilíbrio foi estabelecida experimentalmente em 1864 pelos químicos noruegueses Cato Maximilian Guldberg e Peter Waage através da **Lei de Ação das Massas**, sendo posteriormente fundamentada pela termodinâmica estatística por Josiah Willard Gibbs.

Ao igualar as equações cinéticas no ponto de equilíbrio ($v_d = v_i$):
$$k_d [A]_{eq}^a [B]_{eq}^b = k_i [C]_{eq}^c [D]_{eq}^d$$

Reagrupando as constantes cinéticas específicas ($k_d$ e $k_i$) em uma única razão matemática:
$$\\frac{k_d}{k_i} = \\frac{[C]_{eq}^c [D]_{eq}^d}{[A]_{eq}^a [B]_{eq}^b} = K_c$$

O termo $K_c$ é denominado **constante de equilíbrio em termos de concentrações molares**. Em termos rigorosos da termodinâmica de soluções reais, a constante de equilíbrio é definida adimensionalmente a partir das *atividades químicas* ($a_i$) das espécies envolvidas ($a_i = \\gamma_i [i] / c^\\circ$, onde $\\gamma_i$ representa o coeficiente de atividade e $c^\\circ = 1\\text{ mol/L}$ o estado padrão). Em soluções ideais e gases perfeitos diluídos, onde os coeficientes de atividade aproximam-se da unidade ($\\gamma_i \\approx 1$), a atividade confunde-se com a concentração molar ou a pressão parcial.

Por convenção internacional estabelecida pela IUPAC:
1. Substâncias sólidas puras e líquidos puros que atuam como solventes em largo excesso possuem atividade unitária ($a = 1$) invariável. Consequentemente, suas concentrações molares não figuram explicitamente na expressão de $K_c$ nem de $K_p$.
2. Espécies gasosas e solutos aquosos participam ativamente da expressão algébrica de equilíbrio.

### 3. A Constante de Equilíbrio em Termos de Pressões Parciais ($K_p$)
Quando todas as espécies participantes do equilíbrio químico encontram-se no estado gasoso (equilíbrios homogêneos em fase gasosa), torna-se experimentalmente conveniente e termodinamicamente elegante expressar o equilíbrio em termos das **pressões parciais** dos gases participantes ($p_i$), em vez de suas concentrações molares.

Para a reação em fase gasosa:
$$aA_{(g)} + bB_{(g)} \\rightleftharpoons cC_{(g)} + dD_{(g)}$$

A constante de equilíbrio em pressões parciais ($K_p$) é dada pelo quociente:
$$K_p = \\frac{(p_C)^c (p_D)^d}{(p_A)^a (p_B)^b}$$

A pressão parcial de cada gás componente em uma mistura ideal é regida pela Equação de Clapeyron dos gases ideais:
$$p_i V = n_i R T \\implies p_i = \\left(\\frac{n_i}{V}\\right) R T = [i] R T$$

Substituindo a expressão $p_i = [i] R T$ para cada componente na equação de $K_p$:
$$K_p = \\frac{([C] R T)^c ([D] R T)^d}{([A] R T)^a ([B] R T)^b} = \\frac{[C]^c [D]^d}{[A]^a [B]^b} \\cdot \\frac{(RT)^{c+d}}{(RT)^{a+b}}$$

Reconhecendo a expressão de $K_c$ e definindo a variação no número de mols gasosos entre produtos e reagentes da equação balanceada como:
$$\\Delta n = (c + d) - (a + b) = \\sum n_{produtos(g)} - \\sum n_{reagentes(g)}$$

Obtém-se a relação fundamental entre as constantes $K_p$ e $K_c$:
$$K_p = K_c (R T)^{\\Delta n}$$

Nesta equação de transposição termodinâmica:
- $R$ é a constante universal dos gases perfeitos ($0{,}082\\text{ atm}\\cdot\\text{L}/(\\text{mol}\\cdot\\text{K})$ ou $8{,}314\\text{ J}/(\\text{mol}\\cdot\\text{K})$);
- $T$ é a temperatura termodinâmica absoluta expressa obrigatoriamente em Kelvin ($K$);
- $\\Delta n$ é a diferença algébrica entre os coeficientes estequiométricos dos produtos gasosos e dos reagentes gasosos.

Casos particulares de $\\Delta n$:
- Se $\\Delta n = 0$ (o número de mols gasosos é idêntico nos dois membros da equação): $(RT)^0 = 1$, logo $K_p = K_c$.
- Se $\\Delta n > 0$ (expansão molar gasosa): $K_p > K_c$ para valores de $RT > 1$.
- Se $\\Delta n < 0$ (contração molar gasosa): $K_p < K_c$ para valores de $RT > 1$.

### 4. Interpretação Física da Magnitude de $K$ e o Quociente de Reação ($Q$)
A magnitude numérica da constante de equilíbrio fornece um diagnóstico termodinâmico imediato sobre a extensão espontânea da transformação química sob uma dada temperatura:
- **$K \\gg 1$ ($K > 10^3$):** O equilíbrio encontra-se fortemente deslocado no sentido direto. A mistura reacional em equilíbrio é constituída predominantemente por produtos, indicando que a conversão dos reagentes foi quase quantitativa.
- **$K \\approx 1$ ($10^{-2} < K < 10^2$):** Reagentes e produtos coexistem em ordens de grandeza semelhantes de concentração no estado de equilíbrio dinâmico.
- **$K \\ll 1$ ($K < 10^{-3}$):** O equilíbrio encontra-se maciçamente deslocado no sentido inverso. A conversão de reagentes em produtos é insignificante sob o prisma industrial e sintético.

Quando um sistema reacional não se encontra garantidamente em equilíbrio, calcula-se o **Quociente de Reação ($Q$)**, inserindo na mesma fórmula analítica de $K$ as concentrações instantâneas ou pressões parciais momentâneas:
$$Q_c = \\frac{[C]^c_{inst} [D]^d_{inst}}{[A]^a_{inst} [B]^b_{inst}}$$

O confronto numérico entre $Q_c$ e $K_c$ determina rigorosamente a direção termodinâmica espontânea do sistema para atingir o equilíbrio:
1. **$Q_c < K_c$:** O numerador está menor do que no equilíbrio. O sistema evolui espontaneamente no sentido direto (reagentes $\\to$ produtos) para elevar $[C]$ e $[D]$ até que $Q_c = K_c$.
2. **$Q_c = K_c$:** O sistema encontra-se rigorosamente no estado de equilíbrio dinâmico. Não há tendência espontânea líquida de transformação em nenhuma direção macroscópica.
3. **$Q_c > K_c$:** O numerador está excessivamente elevado. O sistema evolui espontaneamente no sentido inverso (produtos $\\to$ reagentes), consumindo produtos e recompondo reagentes até alcançar $Q_c = K_c$.

## Exemplos (Na Prática)

### Exemplo 1: Cálculo e Relação entre $K_c$ e $K_p$ na Síntese do Trióxido de Enxofre
O dióxido de enxofre reage reversivelmente com gás oxigênio formando trióxido de enxofre, uma etapa intermediária crucial na produção industrial do ácido sulfúrico:
$$2\\text{ SO}_{2(g)} + \\text{O}_{2(g)} \\rightleftharpoons 2\\text{ SO}_{3(g)}$$

Em um reator fechado de volume fixo igual a $2{,}0\\text{ L}$, mantido a $1000\\text{ K}$, encontram-se em equilíbrio dinâmico:
- $n(\\text{SO}_2) = 0{,}40\\text{ mol}$
- $n(\\text{O}_2) = 0{,}20\\text{ mol}$
- $n(\\text{SO}_3) = 0{,}80\\text{ mol}$

**Passo 1: Determinar as concentrações molares no equilíbrio:**
$$[\\text{SO}_2] = \\frac{0{,}40\\text{ mol}}{2{,}0\\text{ L}} = 0{,}20\\text{ mol/L}$$
$$[\\text{O}_2] = \\frac{0{,}20\\text{ mol}}{2{,}0\\text{ L}} = 0{,}10\\text{ mol/L}$$
$$[\\text{SO}_3] = \\frac{0{,}80\\text{ mol}}{2{,}0\\text{ L}} = 0{,}40\\text{ mol/L}$$

**Passo 2: Calcular a constante $K_c$:**
$$K_c = \\frac{[\\text{SO}_3]^2}{[\\text{SO}_2]^2 [\\text{O}_2]} = \\frac{(0{,}40)^2}{(0{,}20)^2 \\times (0{,}10)} = \\frac{0{,}16}{0{,}04 \\times 0{,}10} = \\frac{0{,}16}{0{,}004} = 40{,}0\\text{ (mol/L)}^{-1}$$

**Passo 3: Calcular $K_p$ a $1000\\text{ K}$:**
A variação de mols gasosos é:
$$\\Delta n = 2 - (2 + 1) = 2 - 3 = -1$$
Aplicando a equação fundamental com $R = 0{,}082\\text{ atm}\\cdot\\text{L}/(\\text{mol}\\cdot\\text{K})$:
$$K_p = K_c (RT)^{\\Delta n} = 40{,}0 \\times (0{,}082 \\times 1000)^{-1} = \\frac{40{,}0}{82} \\approx 0{,}488\\text{ atm}^{-1}$$

### Exemplo 2: Previsão do Deslocamento Espontâneo via Quociente de Reação ($Q_c$)
Considere a decomposição em fase gasosa do tetraóxido de dinitrogênio em dióxido de nitrogênio a $298\\text{ K}$:
$$\\text{N}_2\\text{O}_{4(g)} \\rightleftharpoons 2\\text{ NO}_{2(g)} \\quad (K_c = 4{,}66 \\times 10^{-3}\\text{ mol/L})$$

Em um dado instante dentro de um vaso reacional de $5{,}0\\text{ L}$, uma análise instrumental revela as seguintes quantidades de matéria presentes:
- $n(\\text{N}_2\\text{O}_4) = 0{,}10\\text{ mol} \\implies [\\text{N}_2\\text{O}_4] = \\frac{0{,}10}{5{,}0} = 0{,}020\\text{ mol/L}$
- $n(\\text{NO}_2) = 0{,}050\\text{ mol} \\implies [\\text{NO}_2] = \\frac{0{,}050}{5{,}0} = 0{,}010\\text{ mol/L}$

**Cálculo do Quociente de Reação:**
$$Q_c = \\frac{[\\text{NO}_2]^2}{[\\text{N}_2\\text{O}_4]} = \\frac{(0{,}010)^2}{0{,}020} = \\frac{1{,}0 \\times 10^{-4}}{2{,}0 \\times 10^{-2}} = 5{,}0 \\times 10^{-3}\\text{ mol/L}$$

**Análise Comparativa:**
Comparando os valores:
$$Q_c = 5{,}0 \\times 10^{-3} > K_c = 4{,}66 \\times 10^{-3}$$
Como $Q_c > K_c$, a concentração do produto $\\text{NO}_2$ está acima do nível de equilíbrio termodinâmico. O sistema não está em equilíbrio e reagirá espontaneamente no sentido inverso ($\leftarrow$), consumindo $\\text{NO}_2$ e produzindo $\\text{N}_2\\text{O}_4$ até que o quociente se iguale ao valor da constante $K_c$.

## Erros Comuns

| Concepção Incorreta | Realidade Físico-Química e Justificativa Teórica |
| :--- | :--- |
| Acreditar que no equilíbrio químico as concentrações de reagentes e produtos devem ser rigorosamente iguais. | No equilíbrio dinâmico, o que é estritamente idêntico são as velocidades das reações direta e inversa ($v_d = v_i$). As concentrações molares tornam-se constantes no tempo, mas podem ser radicalmente distintas entre si, dependendo da magnitude da constante $K$. |
| Incluir a concentração de espécies sólidas puras ou solventes líquidos na expressão analítica de $K_c$ ou $K_p$. | Sólidos puros e líquidos em excesso (solventes) possuem atividade termodinâmica constante e unitária ($a = 1$). Por definição, não figuram na expressão da constante de equilíbrio. |
| Supor que a adição de um catalisador altera o valor numérico da constante de equilíbrio ($K$) ou o rendimento final da reação. | O catalisador reduz igualmente a energia de ativação direta e inversa ($E_{a,d}$ e $E_{a,i}$), acelerando $v_d$ e $v_i$ na mesma proporção. Ele permite que o equilíbrio seja atingido em menos tempo, mas não altera $K$ nem as frações molares finais. |
| Utilizar temperaturas em graus Celsius ($^\\circ\\text{C}$) ao aplicar a equação de conversão $K_p = K_c(RT)^{\\Delta n}$. | A constante dos gases perfeitos $R$ requer o emprego mandatório da temperatura absoluta na escala Kelvin ($T\\text{ [K]} = T\\text{ [}^\\circ\\text{C]} + 273{,}15$). Usar Celsius acarreta erros dimensionais e matemáticos severos. |
| Considerar que a reação "para" quando o equilíbrio químico é atingido. | O equilíbrio é dinâmico em escala atômico-molecular. A taxa de quebra de ligações em reagentes é rigorosamente compensada pela taxa idêntica de quebra de ligações nos produtos regenerando os reagentes. |

## Conexões Interdisciplinares

### 1. Engenharia Química e o Processo Haber-Bosch
A fixação industrial do nitrogênio atmosférico para a síntese da amônia ($\\text{N}_{2(g)} + 3\\text{ H}_{2(g)} \\rightleftharpoons 2\\text{ NH}_{3(g)}$), desenvolvida por Fritz Haber e Carl Bosch no início do século XX, representa um dos marcos da aplicação dos princípios do equilíbrio químico. A magnitude de $K_p$ para a síntese da amônia cai abruptamente com a elevação da temperatura porque a reação direta é fortemente exotérmica ($\Delta H < 0$). Sob temperaturas baixas, a constante termodinâmica $K_p$ é favorável à formação de amônia, mas a cinética é proibitivamente lenta devido à energia de ativação gigantesca exigida para romper a tripla ligação covalente $\\text{N}\\equiv\\text{N}$. A engenharia química contorna esse paradoxo operando sob pressão elevada ($150\\text{ a }250\\text{ atm}$), temperatura moderadamente alta ($400\\text{ a }450\\text{ }^\\circ\\text{C}$) e catalisador heterogêneo à base de ferro finamente dividido promovido por óxidos metálicos, garantindo taxa de conversão economicamente rentável sem paralisar o rendimento termodinâmico.

### 2. Bioquímica Médica: Transporte de Oxigênio pela Hemoglobina
A fisiologia do transporte de oxigênio no sistema circulatório humano obedece com rigor às leis do equilíbrio químico homogêneo. A proteína hemoglobina ($\text{Hb}$) liga-se reversivelmente ao gás oxigênio dissolvido nos capilares pulmonares:
$$\\text{Hb}_{(aq)} + 4\\text{ O}_{2(aq)} \\rightleftharpoons \\text{Hb}(\\text{O}_2)_{4(aq)}$$

Nos alvéolos pulmonares, onde a pressão parcial de oxigênio é elevada ($p_{\\text{O}_2} \\approx 100\\text{ mmHg}$), o quociente de reação $Q$ fica momentaneamente menor do que $K_c$, impulsionando a reação direta e saturando a oxiemoglobina em quase 98%. Nos tecidos periféricos metabolicamente ativos, o oxigênio é intensamente consumido pela fosforilação oxidativa mitocondrial ($p_{\\text{O}_2} \\approx 20\\text{ a }40\\text{ mmHg}$). Isso reduz a concentração local de oxigênio livre, tornando $Q > K_c$ e induzindo a decomposição espontânea da oxiemoglobina no sentido inverso, liberando as moléculas de $\\text{O}_2$ necessárias para a sobrevivência celular.

### 3. Geociências e o Equilíbrio de Carste em Cavernas Calcárias
A dissolução e precipitação do carbonato de cálcio em maciços rochosos calcários, responsáveis pela formação de grutas e espeleotemas (estalactites e estalagmites), decorre de múltiplos equilíbrios químicos simultâneos acoplados:
$$\\text{CaCO}_{3(s)} + \\text{CO}_{2(aq)} + \\text{H}_2\\text{O}_{(l)} \\rightleftharpoons \\text{Ca}^{2+}_{(aq)} + 2\\text{ HCO}^-_{3(aq)}$$

Águas subterrâneas enriquecidas em dióxido de carbono dissolvido deslocam o equilíbrio no sentido de solubilizar o carbonato, escavando galerias subterrâneas colossais. Ao gotejarem no teto de cavernas onde a pressão parcial de $\\text{CO}_2$ é menor, ocorre a perda contínua de dióxido de carbono para o ar da caverna, fazendo com que o equilíbrio retroceda no sentido inverso, precipitando microscopicamente o $\\text{CaCO}_3$ e construindo os cristais de calcita ao longo de milênios.

## Resumo para Revisão

- **Equilíbrio Químico Dinâmico:** Estado em que a velocidade da reação direta iguala-se à velocidade da reação inversa ($v_d = v_i$), mantendo constantes no tempo todas as propriedades macroscópicas mensuráveis (concentrações, pressão, temperatura e cor).
- **Constante $K_c$:** Razão entre as concentrações de produtos e reagentes elevadas a seus respectivos coeficientes estequiométricos, dependente exclusivamente da temperatura. Sólidos puros e solventes líquidos em excesso não constam na expressão.
- **Constante $K_p$:** Expressão de equilíbrio formulada a partir das pressões parciais das espécies gasosas. Relaciona-se com $K_c$ através da identidade $K_p = K_c(RT)^{\\Delta n}$, onde $\\Delta n = \\sum n_{produtos(g)} - \\sum n_{reagentes(g)}$.
- **Condição $\\Delta n = 0$:** Sempre que a soma dos coeficientes estequiométricos gasosos dos reagentes for idêntica à dos produtos, tem-se $K_p = K_c$.
- **Quociente de Reação ($Q$):** Avaliação momentânea das concentrações fora do equilíbrio:
  - $Q < K$: Sistema evolui no sentido direto ($\to$ formação de produtos).
  - $Q = K$: Sistema em equilíbrio químico dinâmico.
  - $Q > K$: Sistema evolui no sentido inverso ($\leftarrow$ regeneração de reagentes).
- **Ação de Catalisadores:** Aceleram igualmente $v_d$ e $v_i$, reduzindo o tempo de estabelecimento do equilíbrio sem alterar $K_c$, $K_p$ ou o rendimento percentual do processo.

## Referências

- ATKINS, Peter; JONES, Loretta; LAVERMAN, Leroy. **Princípios de Química**: Questionando a vida moderna e o meio ambiente. 7. ed. Porto Alegre: Bookman, 2018.
- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**: Ensino Médio — Área de Ciências da Natureza e suas Tecnologias. Brasília: MEC, 2018.
- BROWN, Theodore L. et al. **Química**: A Ciência Central. 13. ed. São Paulo: Pearson Education do Brasil, 2016.
- CHANG, Raymond; GOLDSBY, Kenneth A. **Química**. 11. ed. Porto Alegre: AMGH, 2013.
- FELTRE, Ricardo. **Química**: Físico-Química. v. 2. 6. ed. São Paulo: Moderna, 2004.
- RUSSELL, John B. **Química Geral**. 2. ed. São Paulo: Makron Books, 1994. v. 2.

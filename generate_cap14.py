import os
import re

content = """---
série: "Ensino Médio (Volume Único)"
disciplina: "Matemática"
unidade_temática: "Álgebra"
objeto_de_conhecimento: "Inequação Produto e Inequação Quociente"
habilidades: "EM13MAT302"
pré-requisitos: "Funções afins, funções quadráticas, estudo do sinal, inequações do primeiro e segundo graus"
nível_dificuldade: "Intermediário"
tempo_estimado_de_leitura: "45 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Inequação Produto", "Inequação Quociente", "Quadro de Sinais", "Estudo do Sinal", "Álgebra"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC)"
---

# Inequação Produto e Inequação Quociente

## Conceitos

O estudo das inequações transcende as resoluções algorítmicas de expressões lineares elementares, exigindo, em graus de maior sofisticação matemática, a análise comportamental de funções sob a perspectiva dos sinais. Nesse contexto de aprofundamento algébrico, destacam-se a inequação produto e a inequação quociente. O cerne deste objeto de conhecimento não reside unicamente em isolar uma variável $x$, mas sim em compreender como o comportamento conjunto de múltiplos fatores, ou do dividendo e do divisor, determina os intervalos de validade para a condição de desigualdade proposta. A compreensão profunda desse tema constitui o alicerce indispensável para o estudo subsequente de domínios de funções reais e do cálculo diferencial e integral, nos quais a determinação de intervalos de crescimento e decrescimento frequentemente recai no estudo de sinais de derivadas expressas como produtos ou quocientes.

### Definição Formal da Inequação Produto

Denomina-se inequação produto toda desigualdade matemática cujos membros podem ser redutíveis a uma forma canônica onde o lado esquerdo consiste no produto de duas ou mais funções reais de variável real, denotadas genericamente por $f(x)$, $g(x)$, $h(x)$, etc., e o lado direito é o elemento neutro aditivo, o zero. Matematicamente, a inequação produto pode assumir qualquer uma das seguintes formas canônicas, dado um conjunto universo (geralmente os números reais $\\mathbb{R}$):

- $f(x) \\cdot g(x) > 0$
- $f(x) \\cdot g(x) < 0$
- $f(x) \\cdot g(x) \\ge 0$
- $f(x) \\cdot g(x) \\le 0$

A resolução dessas formas está intrinsecamente ancorada na "Regra de Sinais" da multiplicação de números reais. O princípio fundamental estabelece que o produto de dois números reais não nulos será positivo se, e somente se, ambos possuírem o mesmo sinal (ambos positivos ou ambos negativos). Contrariamente, o produto será negativo se, e somente se, os números possuírem sinais algébricos opostos (um positivo e o outro negativo). Assim, a resolução não se dá por manipulações como passar fatores dividindo (o que seria um erro gravíssimo, visto que o sinal do divisor, sendo variável, alteraria de forma desconhecida a orientação da desigualdade), mas mediante o estudo de sinais individualizado de cada função $f(x)$ e $g(x)$.

### Definição Formal da Inequação Quociente

De forma inteiramente análoga à estrutura da inequação produto, define-se a inequação quociente como toda desigualdade matemática que, após possíveis manipulações algébricas elementares, pode ser expressa em uma forma canônica onde o lado esquerdo é a razão (quociente) entre duas funções reais de variável real, $f(x)$ sendo o numerador e $g(x)$ o denominador, e o lado direito é zero. As formas canônicas possíveis são:

- $\\frac{f(x)}{g(x)} > 0$
- $\\frac{f(x)}{g(x)} < 0$
- $\\frac{f(x)}{g(x)} \\ge 0$
- $\\frac{f(x)}{g(x)} \\le 0$

O princípio multiplicativo que rege os sinais é exata e perfeitamente isomórfico ao princípio que rege a divisão de números reais. A razão entre dois números reais será estritamente positiva se o numerador e o denominador tiverem o mesmo sinal, e será estritamente negativa se possuírem sinais divergentes. No entanto, a inequação quociente carrega consigo uma restrição estrutural de existência gravíssima, herdada da definição da operação de divisão no conjunto dos números reais: não existe divisão por zero. Portanto, em qualquer inequação quociente que envolva o denominador $g(x)$, impõe-se imperativamente a condição de existência (também chamada de restrição do domínio) de que $g(x) \\neq 0$. Essa restrição deve ser observada rigorosamente ao longo de todo o processo de resolução, o que implica que a raiz ou raízes de $g(x)$ jamais poderão pertencer ao conjunto solução (ou seja, suas "bolinhas" no eixo real serão sempre abertas, incondicionalmente, mesmo que o sinal de desigualdade seja não estrito, como $\\ge$ ou $\\le$).

### O Dispositivo Prático: O Quadro de Sinais (Tabela de Sinais)

Para sistematizar a análise simultânea e sobreposta dos sinais de múltiplas funções – sejam elas afins (do primeiro grau) ou quadráticas (do segundo grau) –, a didática matemática desenvolveu uma ferramenta visual altamente eficaz conhecida como quadro de sinais, ou tabela de sinais. A construção rigorosa desse dispositivo algorítmico obedece às seguintes etapas lógicas e sequenciais:

1. **Determinação das Raízes (Zeros da Função):** O primeiro passo consiste em isolar mentalmente cada fator $f(x)$, $g(x)$, etc., e calcular suas raízes reais, isto é, resolver as equações $f(x) = 0$, $g(x) = 0$. Esses valores numéricos constituem as fronteiras críticas onde a função transita de valores positivos para negativos ou vice-versa, cruzando o eixo das abscissas.
2. **Estudo Individual do Sinal:** Para cada função fatorada, examina-se o seu comportamento nos intervalos demarcados por suas respectivas raízes. 
   - Para uma função afim do tipo $f(x) = ax + b$, se $a > 0$ (função estritamente crescente), ela assume valores negativos à esquerda da raiz ($-b/a$) e valores positivos à direita. Se $a < 0$ (função estritamente decrescente), ela assume valores positivos à esquerda e negativos à direita.
   - Para uma função quadrática $f(x) = ax^2 + bx + c$, a concavidade da parábola (determinada pelo sinal do coeficiente dominante $a$) e o número de raízes reais (determinado pelo discriminante $\\Delta$) ditam os sinais. Se $a > 0$ e possuir duas raízes reais distintas, a função é negativa no intervalo interno entre as raízes e positiva nas regiões externas; se $a < 0$, o comportamento inverte-se.
3. **Estruturação Gráfica do Quadro:** Traçam-se retas numéricas horizontais e paralelas. A primeira reta horizontal representará exclusivamente os sinais da função $f(x)$, a segunda representará os sinais da função $g(x)$, e assim sucessivamente para todos os fatores. O eixo superior (ou um eixo de referência global) deve elencar, em rigorosa ordem geométrica crescente, todas as raízes encontradas em todas as funções envolvidas. Traçam-se linhas verticais tracejadas descendo de cada raiz para particionar o espaço em intervalos comuns a todas as retas.
4. **Preenchimento dos Sinais e Produto/Quociente Final:** Em cada reta representativa de uma função, preenchem-se os compartimentos com os símbolos $+$ ou $-$, consoante ao estudo individual realizado na etapa 2. A última reta horizontal destina-se ao resultado final, isto é, ao produto $f(x) \\cdot g(x)$ ou ao quociente $\\frac{f(x)}{g(x)}$. Em cada coluna (intervalo), aplica-se verticalmente a regra de sinais: a contagem do número de sinais negativos ditará o resultado. Se houver uma quantidade ímpar de sinais negativos em uma coluna, o resultado final nesse intervalo será negativo ($-$). Se houver uma quantidade par, o resultado será positivo ($+$).
5. **Formulação do Conjunto Solução:** Observando a última reta (reta resultante), identifica-se quais intervalos satisfazem a inequação original (por exemplo, buscando as regiões demarcadas com $+$ caso a desigualdade exija valores maiores que zero). Deve-se atentar ao tipo de intervalo (aberto ou fechado nas extremidades) de acordo com a presença do sinal de igualdade na inequação original, bem como, fundamentalmente, excluir qualquer raiz proveniente do denominador.

Este processo, apesar de laborioso, é absolutamente sistemático, robusto e livre de ambiguidades, permitindo a resolução de inequações compostas por qualquer número finito de fatores.

## Exemplos (Na Prática)

A maestria na resolução da inequação produto e da inequação quociente requer não apenas a absorção do conhecimento teórico, mas a vivência de sua aplicação em contextos detalhados, desvelando as minúcias de cada etapa do processo algorítmico e interpretativo.

### Exemplo 1: Resolução de uma Inequação Produto com Funções Afins

Considere a seguinte desigualdade algébrica, um clássico exemplo de inequação produto:
$$(2x - 6) \\cdot (-x + 4) \\ge 0$$

O objetivo é encontrar o conjunto de todos os números reais $x$ para os quais o produto entre os binômios lineares $f(x) = 2x - 6$ e $g(x) = -x + 4$ resulta em um valor maior ou igual a zero, isto é, um valor positivo ou nulo. A tentação primária de aplicar a propriedade distributiva e recair em uma inequação quadrática existe, e seria uma via válida, porém, o uso do quadro de sinais revela-se uma ferramenta mais poderosa e escalável (especialmente para três ou mais fatores). Assim, optaremos pelo método dos sinais.

**Passo 1: Determinação e Estudo Individual da Função $f(x) = 2x - 6$**
Determinamos o zero da função igualando-a a zero:
$$2x - 6 = 0 \\implies 2x = 6 \\implies x = 3$$
O gráfico de $f(x) = 2x - 6$ é uma reta. Como o coeficiente angular $a = 2$ é estritamente positivo, a reta é ascendente. Isso implica que, para valores de $x$ inferiores à raiz ($x < 3$), os valores de $f(x)$ são negativos (o gráfico encontra-se sob o eixo das abscissas). Para valores superiores ($x > 3$), $f(x)$ torna-se positiva.

**Passo 2: Determinação e Estudo Individual da Função $g(x) = -x + 4$**
Determinamos o zero da função igualando-a a zero:
$$-x + 4 = 0 \\implies -x = -4 \\implies x = 4$$
O gráfico de $g(x) = -x + 4$ é uma reta. Aqui, o coeficiente angular $a = -1$ é negativo, conferindo à reta uma inclinação descendente. Portanto, para $x < 4$, a função assume valores positivos. Para $x > 4$, a função assume valores negativos, situando-se abaixo do eixo horizontal.

**Passo 3 e 4: Construção do Quadro de Sinais e Resultante**
As raízes globais ordenadas na reta real são $3$ e $4$. Elas dividem a reta real em três grandes intervalos abertos disjuntos: $(-\\infty, 3)$, $(3, 4)$ e $(4, +\\infty)$.

| Intervalos / Funções | $x < 3$ | $3 < x < 4$ | $x > 4$ |
| :--- | :---: | :---: | :---: |
| Sinal de $f(x) = 2x - 6$ | $-$ | $+$ | $+$ |
| Sinal de $g(x) = -x + 4$ | $+$ | $+$ | $-$ |
| Sinal de $f(x) \\cdot g(x)$ | $-$ | $+$ | $-$ |

Análise vertical da tabela:
- Para $x < 3$: $(-)$ vezes $(+) = (-)$
- Para $3 < x < 4$: $(+)$ vezes $(+) = (+)$
- Para $x > 4$: $(+)$ vezes $(-) = (-)$

**Passo 5: Conclusão e Conjunto Solução**
A inequação propõe $(2x - 6) \\cdot (-x + 4) \\ge 0$. Estamos buscando os intervalos em que o produto seja positivo ou nulo. Pelo quadro, o produto é estritamente positivo no intervalo aberto $(3, 4)$. Ademais, por possuir o sinal de "maior ou igual" ($\\ge$), devemos incluir as raízes $x = 3$ e $x = 4$, pois nelas o produto é zero, o que satisfaz a condição.
Portanto, o conjunto solução $S$ no universo real é o intervalo fechado nas duas extremidades:
$$S = \\{ x \\in \\mathbb{R} \\mid 3 \\le x \\le 4 \\}$$
Em notação de colchetes, $S = [3, 4]$.

### Exemplo 2: Resolução de uma Inequação Quociente Envolvendo Função Quadrática

Analise cuidadosamente a seguinte inequação racional, que configura uma inequação quociente:
$$\\frac{x^2 - 5x + 6}{x - 5} < 0$$

Temos um quociente onde o numerador é a função polinomial de grau dois $f(x) = x^2 - 5x + 6$ e o denominador é a função afim $g(x) = x - 5$. Buscamos os valores reais de $x$ que tornam esse quociente estritamente negativo. A restrição intrínseca e inalienável ao domínio já deve ser postulada de antemão: $x - 5 \\neq 0$, logo $x \\neq 5$. Esta é uma proibição absoluta.

**Passo 1: Estudo da Função Numerador $f(x) = x^2 - 5x + 6$**
Calculamos as raízes aplicando a fórmula resolutiva de Bhaskara ou por soma e produto.
A soma das raízes é $-(-5)/1 = 5$ e o produto é $6/1 = 6$. As raízes são evidentes: $x_1 = 2$ e $x_2 = 3$.
O gráfico representativo desta função no plano cartesiano é uma parábola com concavidade orientada para cima (pois o coeficiente dominante é $a = 1 > 0$). Cortando o eixo $x$ em $2$ e $3$, deduz-se que a parábola submerge (valores negativos) no intervalo interno $(2, 3)$ e emerge (valores positivos) nos flancos exteriores: $(-\\infty, 2)$ e $(3, +\\infty)$.

**Passo 2: Estudo da Função Denominador $g(x) = x - 5$**
A raiz é obtida trivialmente: $x - 5 = 0 \\implies x = 5$.
Sendo uma reta ascendente ($a = 1 > 0$), $g(x)$ é negativa para todo $x < 5$ e positiva para todo $x > 5$.

**Passo 3 e 4: O Quadro de Sinais Composto**
O conjunto das raízes críticas a serem lançadas ordenadamente no eixo superior do quadro é $\\{2, 3, 5\\}$. Estes marcos fracionam a reta real em quatro seções distintas: $(-\\infty, 2)$, $(2, 3)$, $(3, 5)$ e $(5, +\\infty)$.

| Intervalos | $x < 2$ | $2 < x < 3$ | $3 < x < 5$ | $x > 5$ |
| :--- | :---: | :---: | :---: | :---: |
| Sinal de $x^2 - 5x + 6$ | $+$ | $-$ | $+$ | $+$ |
| Sinal de $x - 5$ | $-$ | $-$ | $-$ | $+$ |
| Sinal do Quociente | $-$ | $+$ | $-$ | $+$ |

Verificação vertical minuciosa:
- Primeiro intervalo $(x < 2)$: positivo dividido por negativo resulta em negativo ($-$).
- Segundo intervalo $(2 < x < 3)$: negativo dividido por negativo resulta em positivo ($+$).
- Terceiro intervalo $(3 < x < 5)$: positivo dividido por negativo resulta em negativo ($-$).
- Quarto intervalo $(x > 5)$: positivo dividido por positivo resulta em positivo ($+$).

**Passo 5: Síntese e Conjunto Solução**
O enunciado original exige os valores para os quais a fração algébrica é **estritamente menor** que zero ($\\frac{f(x)}{g(x)} < 0$). Consultando a linha derradeira da nossa tabela estruturada, constatamos que os sinais negativos figuram no primeiro e no terceiro intervalos. Como a desigualdade é estrita (não inclui a igualdade a zero), todas as fronteiras são conjuntos abertos; ademais, a restrição de domínio $x \\neq 5$ está automaticamente respeitada ao usarmos intervalos abertos.
Logo, o conjunto solução $S$ consolida-se através da operação de união de conjuntos:
$$S = \\{ x \\in \\mathbb{R} \\mid x < 2 \\text{ ou } 3 < x < 5 \\}$$
Em notação de intervalos, expressamos como $S = (-\\infty, 2) \\cup (3, 5)$.

### Aplicação em Problemas de Otimização e Restrição (Lucro e Custo)

Considere a conjectura econômica de uma pequena indústria. Uma modelagem econométrica determinou que o lucro diário $L$, em milhares de reais, advindo da venda de $x$ lotes de componentes eletrônicos, é perfeitamente descrito pela expressão fracionária:
$$L(x) = \\frac{100 - x^2}{x - 2}$$
O diretor financeiro necessita identificar qual é o intervalo viável de lotes comercializados diariamente para que a companhia não opere em déficit, isto é, exige-se que o lucro seja estritamente positivo ($L(x) > 0$). É imperativo notar que a variável independente $x$ (número de lotes) deve ser um número real positivo por restrição física e econômica ($x \\ge 0$).

Temos a inequação quociente: $\\frac{100 - x^2}{x - 2} > 0$.

O numerador, $f(x) = 100 - x^2$, é uma função quadrática de concavidade voltada para baixo (já que $a = -1$). Igualando a zero, obtermos as raízes $x = -10$ e $x = 10$. Devido à concavidade negativa, a parábola mantém-se com ordenadas positivas na região confinada entre as raízes, ou seja, $f(x) > 0$ se $-10 < x < 10$. Fora desse perímetro, a função é negativa.

O denominador, $g(x) = x - 2$, é uma simples função afim crescente. Sua raiz unitária é $x = 2$. Portanto, assume valores negativos antes do dois ($x < 2$) e positivos após o dois ($x > 2$). Existe a restrição ontológica do quociente, garantindo que o divisor nunca se anule, determinando de imediato a exclusão do dois: $x \\neq 2$.

Montando mentalmente (ou no papel) a estrutura de colunas particionada pelas fronteiras $-10$, $2$ e $10$, e avaliando a sobreposição, focando apenas no domínio físico da existência ($x \\ge 0$):
1. **Região entre $0$ e $2$ ($0 \\le x < 2$):** O numerador ($100 - x^2$) é positivo, pois $x$ é menor que 10. O denominador ($x - 2$) é negativo. O quociente resultante, sendo $(+) / (-)$, consolida-se em um valor estritamente negativo. Há prejuízo operacional.
2. **Região entre $2$ e $10$ ($2 < x < 10$):** O numerador permanece positivo. O denominador transcende o limiar do zero e torna-se positivo também. A divisão $(+) / (+)$ gera um índice de lucro estritamente positivo, satisfazendo plenamente a restrição administrativa.
3. **Região além do $10$ ($x > 10$):** O numerador torna-se impetuosamente negativo (pois $x^2$ superará 100). O denominador continua positivo. O quociente recai no território negativo $(-)$. A indústria volta a sangrar caixa.

Conclui-se através deste meticuloso escrutínio que a meta de lucratividade ($L(x) > 0$) será alcançada unicamente se a quantidade de lotes $x$ estiver estritamente compreendida entre dois e dez. Expressando a solução final para este contexto econômico aplicado, temos:
$$S = \\{ x \\in \\mathbb{R} \\mid 2 < x < 10 \\}$$
Portanto, a venda diária deve superar a marca de 2 lotes e manter-se aquém de 10 lotes para assegurar retorno financeiro positivo em reais, demonstrando o formidável poder das inequações quocientes no balizamento de decisões estratégicas em engenharia de produção.

## Erros Comuns

O percurso de aprendizagem de inequações compostas é frequentemente ladeado por armadilhas cognitivas e equívocos procedimentais severos. Abaixo, isolamos os padrões de falhas mais recorrentes e oferecemos as estruturas corretivas apropriadas.

| Padrão de Erro | Explicação | Raciocínio Corretivo |
| :--- | :--- | :--- |
| **Passar multiplicando/dividindo o termo com variável** | Em $\\frac{x+3}{x-2} > 1$, multiplicar ambos os lados por $(x-2)$, transformando em $x+3 > x-2$. O erro reside na ignorância sobre o sinal de $(x-2)$. | Deve-se subtrair $1$ de ambos os lados para que o segundo membro torne-se zero: $\\frac{x+3}{x-2} - 1 > 0$. Realiza-se o MMC para unificar em uma única fração e aplica-se o quadro de sinais. O sinal da desigualdade só se mantém inalterado se tivermos a garantia incondicional de que o multiplicador é estritamente positivo, o que não ocorre quando há variáveis. |
| **Esquecimento da Condição de Existência (Domínio)** | Ao resolver $\\frac{x+5}{x-1} \\ge 0$, incluir a raiz do denominador ($x=1$) no conjunto solução através de um intervalo fechado, formando $[1, +\\infty)$ por distração com o símbolo $\\ge$. | O denominador de uma fração jamais poderá anular-se. A restrição $x \\neq 1$ atua como uma barreira intransponível, não negociável, independentemente de a desigualdade ser frouxa (com igualdade) ou rigorosa. O intervalo na raiz do denominador sempre será aberto, denotado por parênteses ou colchetes invertidos. |
| **Confusão entre União e Interseção (Sistemas vs. Inequação Produto)** | Confundir a técnica usada para resolver Sistemas de Inequações (onde se busca a interseção simultânea dos conjuntos) com a técnica da Inequação Produto (onde se realiza a multiplicação das funções e, no final, une-se os intervalos satisfatórios). | Um sistema algébrico requer o conectivo lógico "E", exigindo satisfação em comum. Uma inequação produto é uma única condição, cuja resolução demanda a análise vertical dos sinais (multiplicação coluna a coluna) e a posterior união visual dos blocos adjacentes (ou não) que ostentem o sinal final compatível com a orientação da desigualdade exigida. |
| **Equívoco no sinal do coeficiente "a" na função afim** | Assumir, sem análise atenta, que toda reta é crescente. Para a função $f(x) = -2x + 8$, colocar o sinal negativo antes do $4$ e positivo depois, como se fosse uma função ascendente. | A inspeção meticulosa da inclinação é o passo alfa. O número que acompanha a variável $x$ determina a orientação. Sendo negativo, a função decrece; portanto, os valores são positivos para abscissas menores que a raiz e convertem-se em negativos para abscissas que superam a referida raiz. |

## Conexões Interdisciplinares

A competência de operar com exatidão a inequação produto e quociente extravasa vastamente as fronteiras internas da Matemática, espraiando-se por múltiplas áreas do conhecimento onde a modelagem não-linear ou a razão entre taxas de variação são mandatórias. 

Na Física clássica e cinemática, por exemplo, o conceito de sinal dita o vetor sentido das grandezas. Se analisarmos o produto da posição escalar pela velocidade escalar ($s \\cdot v$), podemos, mediante uma inequação produto $s \\cdot v < 0$, modelar analiticamente os exatos intervalos de tempo nos quais um móvel executa movimento retrógrado aproximando-se da origem dos espaços. Na eletrodinâmica, ao analisar a dissipação de potência em circuitos de corrente alternada através de elementos complexos, surgem expressões fracionárias envolvendo impedância, capacitância e indutância, cujas inequações quocientes estabelecem rigorosamente os espectros de frequência nos quais o comportamento é dominantemente capacitivo, propiciando o design correto de filtros passa-banda.

Ademais, a Biologia Populacional e a Ecologia Quantitativa apoiam-se neste instrumental matemático para avaliar o delicado equilíbrio ambiental. Quando a taxa per capita de crescimento temporal de uma espécie é modelada pela equação logística, muitas vezes a viabilidade do bioma está atrelada a uma desigualdade cuja estrutura assemelha-se a uma inequação produto que congrega a densidade populacional atual e a capacidade de suporte do meio, indicando os domínios demográficos críticos onde a taxa de mortandade superará a natalidade.

## Resumo para Revisão
- A inequação produto e a inequação quociente são métodos de resolução de desigualdades cuja estrutura engloba múltiplas funções multiplicadas ou divididas, cujo outro membro da desigualdade foi previamente reduzido ao elemento nulo (zero).
- O alicerce irredutível da resolução não se ampara em manobras de transposição de membros ("passar multiplicando"), mas sim na aplicação rigorosa do dispositivo gráfico-analítico denominado Tabela de Sinais ou Quadro de Sinais.
- A primeira etapa mandatória do estudo consiste em determinar cirurgicamente o zero (raiz real) de cada fator individualmente componente, seja do numerador, seja do denominador, e promover o estudo elementar do comportamento de seus sinais (positivo ou negativo) em função da raiz.
- O resultado do produto ou divisão é obtido avaliando, verticalmente e por colunas, as interseções na reta real particionada. Aplica-se a regra de sinais consagrada da aritmética: sinais iguais produzem um resultante algébrico positivo; sinais contrários culminam em um resultante negativo.
- Existe uma proibição absoluta e pétrea nas inequações fracionárias (quociente): as raízes derivadas da função que ocupa a posição do denominador, jamais, sob nenhuma hipótese, poderão ser abarcadas pelo conjunto solução, exigindo sempre notação de intervalo aberto nesses pontos nevrálgicos, preservando a integridade da condição de existência matemática.

---
## Referências
- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*. Brasília: MEC, 2018.
- DANTE, Luiz Roberto. *Matemática: contexto & aplicações - Ensino Médio*. 3. ed. São Paulo: Ática, 2016.
- IEZZI, Gelson; MURAKAMI, Carlos. *Fundamentos de Matemática Elementar: Conjuntos, funções*. 9. ed. São Paulo: Atual, 2013.
- PAIVA, Manoel. *Matemática: Paiva*. 2. ed. São Paulo: Moderna, 2015.
- SMOLE, Kátia Stocco; DINIZ, Maria Ignez. *Matemática - Ensino Médio*. 8. ed. São Paulo: Saraiva, 2013.
"""

def generate_file():
    with open("bncc_cap14.md", "w", encoding="utf-8") as f:
        f.write(content)

if __name__ == "__main__":
    generate_file()

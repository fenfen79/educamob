---
série: "Ensino Médio (Volume Único)"
disciplina: "Matemática"
unidade_temática: "Álgebra e Geometria Analítica"
objeto_de_conhecimento: "Sistemas Lineares e Programação Linear"
habilidades: "EM13MAT101, EM13MAT301, EM13MAT401, EM13MAT501"
pré-requisitos: "Equações de 1º Grau, Estudo da Reta, Geometria Analítica Básica"
nível_dificuldade: "Avançado"
tempo_estimado_de_leitura: "60 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Sistemas Lineares", "Programação Linear", "Equações", "Inequações", "Região Factível", "Otimização", "Vértices", "Função Objetivo"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC); Taha, H. A.; Dante, L. R.; Iezzi, G.; Stewart, J."
---

# Sistemas Lineares e Programação Linear

## Conceitos

O estudo de sistemas lineares e, de modo mais abrangente, da programação linear, representa um dos pilares mais fundamentais da matemática aplicada, estabelecendo as bases teóricas necessárias para a otimização de recursos e a modelagem algébrica de fenômenos multivariáveis. A compreensão estrutural das relações lineares transcende a mera manipulação simbólica de variáveis; ela exige uma visão integrada que une o raciocínio algébrico à interpretação geométrica no espaço cartesiano. O presente documento delineia, com extremo rigor acadêmico, o arcabouço teórico em torno das equações e inequações lineares com duas variáveis, culminando no teorema fundamental da programação linear, essencial para problemas de tomada de decisão, logística e produção industrial.

### 19.1 Sistemas de Equações Lineares com Duas Variáveis

Uma equação linear com duas variáveis, tradicionalmente denotadas como $x$ e $y$, é uma expressão algébrica estruturada na forma geral $ax + by = c$, onde $a$, $b$ e $c$ são coeficientes reais e não nulos simultaneamente ($a \neq 0$ ou $b \neq 0$). Do ponto de vista da geometria analítica, toda equação linear de duas variáveis descreve perfeitamente o comportamento de uma reta no plano cartesiano bidimensional ($\mathbb{R}^2$). A variável $x$ tipicamente representa a coordenada das abscissas, enquanto a variável $y$ representa a coordenada das ordenadas. 

Quando agrupamos duas ou mais dessas equações, de forma que as variáveis obedeçam a todas as relações de modo simultâneo, constituímos um **Sistema de Equações Lineares**. Em sua forma bidimensional padrão, um sistema linear apresenta a seguinte formulação abstrata:

$$ 
\begin{cases}
a_1 x + b_1 y = c_1 \\
a_2 x + b_2 y = c_2
\end{cases}
$$

A solução de um sistema como esse consiste na determinação de um par ordenado $(x, y)$ que satisfaça simultaneamente ambas as equações. Geometricamente, resolver esse sistema significa buscar as coordenadas do ponto (ou pontos) de interseção entre as duas retas representadas pelas equações no plano cartesiano. 

Para extrair as soluções possíveis desse conjunto analítico, a literatura matemática consagra essencialmente dois métodos algébricos elementares, porém dotados de extrema elegância e utilidade na construção de matrizes de operações: o método da substituição e o método da adição.

#### Método da Substituição
O método da substituição é suportado pelo axioma da igualdade, o qual postula que grandezas iguais a uma terceira grandeza são iguais entre si, e que a substituição de uma variável por uma expressão equivalente preserva a veracidade da equação. O protocolo dedutivo exige os seguintes passos:
1. Isola-se uma das variáveis (digamos, $x$) em uma das equações do sistema, gerando uma expressão em função da outra variável ($y$).
2. Substitui-se essa expressão algébrica gerada na outra equação remanescente. Esse passo opera uma redução da dimensionalidade do problema, transformando uma equação com duas incógnitas em uma equação elementar de apenas uma incógnita.
3. Resolve-se a nova equação obtida, determinando o valor numérico para a variável sobrevivente.
4. Munido do valor exato de uma das variáveis, retorna-se à expressão isolada no primeiro passo para descobrir o valor correspondente da outra variável.

Este método é particularmente eficiente e preferível quando um dos coeficientes das variáveis é igual a $1$ ou $-1$, eliminando a necessidade de manipulações fracionárias complexas nas etapas intermediárias.

#### Método da Adição (Combinação Linear)
O método da adição repousa sobre as propriedades fundamentais das igualdades: se somarmos os membros correspondentes de duas equações verdadeiras, a igualdade resultante manter-se-á verdadeira. Mais sofisticado, este método é o precursor embrionário da eliminação gaussiana e da álgebra matricial moderna. O raciocínio consiste em:
1. Analisar as equações e, se necessário, multiplicar uma ou ambas por constantes reais adequadas (escalares não nulos), de maneira que os coeficientes associados a uma das variáveis em ambas as equações passem a ser numericamente opostos (simétricos, possuindo a mesma magnitude absoluta, mas sinais contrários).
2. Adicionar membro a membro as duas equações. A consequência direta da oposição dos coeficientes será o cancelamento (eliminação) daquela variável específica, recaindo em uma equação trivial de primeiro grau com apenas uma incógnita.
3. Determinar o valor desta incógnita.
4. Substituir a raiz encontrada em qualquer uma das formulações originais para evidenciar o valor da variável previamente eliminada.

#### Classificação dos Sistemas Lineares
As relações de paralelismo e concorrência na geometria euclidiana traduzem-se algebricamente na classificação rigorosa do comportamento analítico de um sistema linear. A análise estrutural dos determinantes associados às matrizes dos coeficientes define três categorias axiomáticas para um sistema do tipo $2 \times 2$:

1. **Sistema Possível e Determinado (SPD):**
   Ocorre quando o sistema admite uma, e apenas uma, solução algébrica exclusiva. O par ordenado de coordenadas é perfeitamente distinto. Sob a perspectiva da álgebra matricial, a matriz principal dos coeficientes possui determinante não nulo ($a_1 \cdot b_2 - a_2 \cdot b_1 \neq 0$), implicando que os vetores diretores não são colineares. Geometricamente, as retas associadas são **concorrentes**, ou seja, elas se cruzam interceptando-se em exatos um ponto no plano $\mathbb{R}^2$. A proporção fundamental a ser observada é:
   $$ \frac{a_1}{a_2} \neq \frac{b_1}{b_2} $$

2. **Sistema Possível e Indeterminado (SPI):**
   Manifesta-se quando o sistema possui infinitas soluções. O par de equações não fornece restrições independentes, sendo uma equação apenas uma combinação linear trivial (ou múltiplo escalar) da outra. O determinante da matriz dos coeficientes é nulo, assim como os determinantes parciais de $x$ e $y$. Geometricamente, trata-se de retas **coincidentes**; ambas sobrepõem-se integralmente. Todo ponto que habita a primeira reta pertence obrigatoriamente à segunda.
   A relação estrita de proporcionalidade total atesta que:
   $$ \frac{a_1}{a_2} = \frac{b_1}{b_2} = \frac{c_1}{c_2} $$

3. **Sistema Impossível (SI):**
   Configura o cenário matemático de ausência absoluta de soluções. Não existe par ordenado real que consiga satisfazer ambas as igualdades ao mesmo tempo, gerando inconsistências algébricas na resolução (como a conclusão espúria de que $0 = 5$). As inclinações das retas são idênticas, mas suas interseções com o eixo das ordenadas divergem. Logo, as retas caracterizam-se por serem estritamente **paralelas e distintas**, não partilhando qualquer ponto de interseção. A constante da matriz independente quebra o padrão de colinearidade.
   A formulação de análise indica:
   $$ \frac{a_1}{a_2} = \frac{b_1}{b_2} \neq \frac{c_1}{c_2} $$

### 19.2 Sistemas de Inequações Lineares com Duas Variáveis

Enquanto uma equação linear constringe a realidade geométrica à unidimensionalidade de uma linha no plano, a inequação linear descreve áreas, varrendo um subconjunto bidimensional do espaço, tradicionalmente referenciado como **semiplano**.

A expressão generalizada de uma inequação linear apresenta-se como:
$ax + by < c$, $ax + by \le c$, $ax + by > c$ ou $ax + by \ge c$.

A reta originária $ax + by = c$, denominada "reta suporte" ou "fronteira topológica", fragmenta o espaço cartesiano $\mathbb{R}^2$ em exatas duas metades, os semiplanos fechados (no caso de $\le$ e $\ge$) ou abertos (no caso de $<$ e $>$). Para discernir qual semiplano constitui a matriz de soluções analíticas para a restrição de desigualdade, elege-se um "ponto de teste", convencionalmente adotando a origem $(0,0)$ por razões de simplicidade de cálculo (desde que a fronteira não perpasse este exato ponto). Se a substituição desse ponto validar a sentença matemática, o semiplano que o abriga desponta como o conjunto-verdade.

O **Sistema de Inequações Lineares** ergue-se mediante a conjunção imperativa (um operador lógico do tipo "E" — interseção de conjuntos) de múltiplas inequações. 

**Região Factível:**
O conceito nuclear inerente ao sistema de inequações é a **Região Factível**, denotada por polígonos convexos ou por regiões abertas ilimitadas. Esta região é estritamente definida pela área geométrica que configura a interseção de todos os semiplanos descritos pelas inequações individuais presentes no sistema delimitador. Apenas as coordenadas que residem dentro da região factível, bem como (eventualmente) sobre suas bordas restritivas, suprem conjuntamente as exigências estipuladas. As quinas ou "cantos" dessa região topológica recebem o nome de vértices do polígono de soluções, que têm a particularidade de serem definidos pela interseção estrita das equações das retas-suporte limítrofes.

### 19.3 Programação Linear

O ápice intelectual da construção de equações e inequações interligadas resulta em uma estrutura monumental de matemática aplicada batizada de **Programação Linear (PL)**. O termo "Programação", concebido nas raízes históricas militares e logísticas da Segunda Guerra Mundial (com grandes expoentes como George Dantzig e Leonid Kantorovich), denota as táticas de planejamento e elaboração de agendas ótimas, enquanto o termo "Linear" indica rigorosamente que as relações entre variáveis obedecem a equações de expoente uno.

A Programação Linear atua como um método científico determinístico cujo escopo cinge-se a alocar e utilizar de forma otimizada recursos inerentemente limitados e escassos. Todo modelo modelado em PL necessita apresentar os seguintes componentes morfológicos e matemáticos incontornáveis:

1. **Variáveis de Decisão ($x$, $y$):**
   Símbolos quantificáveis que encarnam as escolhas, o volume a ser concebido, ou a magnitude que o ente decisor pretende regular. 

2. **Função Objetivo ($Z$ ou $F(x,y)$):**
   É a balança do desempenho. Trata-se da expressão analítica puramente linear que mensura quantitativamente a meta primordial da otimização: **maximizar** o rendimento, o lucro e as eficiências, ou **minimizar** as distâncias, os desperdícios e os custos. Sua forma matricial canônica expressa-se como:
   $$ Z = c_1 x + c_2 y $$
   Onde $c_1$ e $c_2$ são os coeficientes de lucro, contribuição ou custo de cada unidade da variável sob análise.

3. **Restrições Estruturais e de Não Negatividade:**
   O ambiente factual nunca é infinito. As variáveis de decisão estão engaioladas por restrições operacionais moldadas como sistemas de inequações lineares ($a_{i1} x + a_{i2} y \le b_i$). Tais restrições exprimem a disponibilidade teto de matéria-prima, orçamento restritivo de capital em reais, tempo exíguo de maquinário ou mão-de-obra contratada, além das demandas compulsórias de mercado mínimo ou máximo. Um corolário fundamental na elaboração prática desses modelos recai nas "Restrições de Não Negatividade", formalizadas pelas imposições $x \ge 0$ e $y \ge 0$, justificadas na premissa materialista de que não se manufaturam objetos com contagens negativas.

#### O Teorema Fundamental da Programação Linear e a Lógica dos Vértices Ótimos
Como o tomador de decisões mapeia a solução ideal sob um universo denso e contínuo com infinitos pontos de coordenadas fracionárias? A salvação matemática adota o princípio de análise convexa.
A área formatada pelas restrições de um modelo canônico desenha um polígono convexo de soluções possíveis (Região Factível).

O Teorema Fundamental atesta, sob prova formal do cálculo diferencial multivariado para funções hiperplanas, que a **Função Objetivo**, por figurar como um polinômio linear contínuo destituído de curvatura local, não apresenta vales e picos isolados (sem máximos ou mínimos locais soltos no interior da malha de factibilidade). Assim sendo, se existe uma solução ótima que otimize globalmente as variáveis, a magnitude superior extrema (ou a inferior extrema) ocorrerá invariavelmente em um dos limites perimetrais. Em rigor, **a solução maximizada ou minimizada deve alocar-se obrigatoriamente sobre um dos "Vértices Ótimos" do polígono factível.**

O fluxo de raciocínio passa pela análise geométrica da Função Objetivo, cujos diversos valores representam uma infinidade de retas paralelas de mesma inclinação, conhecidas por "curvas de nível". À proporção que o valor de $Z$ cresce ou diminui, essa família de retas paralelas sofre uma translação retilínea uniforme ao longo do polígono. O exato último ponto tangencial que a reta de máxima capacidade conseguir interceptar antes de desvincular-se em definitivo da Região Factível caracterizará a solução ótima em sua plenitude, evidenciando, de forma irrefutável, que se projeta em um vértice (a interseção cirúrgica de duas retas de restrição vitais).


## Exemplos (Na Prática)

A densidade teórica se assenta e solidifica por meio da exploração exaustiva de simulações com enraizamento metodológico rigoroso. Serão delineados, a seguir, passos determinísticos para desconstruir e otimizar as matrizes e sistemas em modelagem.

### Demonstração Algébrica de um Sistema Possível e Determinado

Considere um modelo estático regido pelo seguinte Sistema de Equações Lineares atrelado a coordenadas métricas.

$$
\begin{cases}
3x + 2y = 16 \quad \text{(Equação 1)} \\
5x - y = 18 \quad \text{(Equação 2)}
\end{cases}
$$

A verificação do determinante inicial para assegurar sua consistência única nos dita que $3 \cdot (-1) - (5 \cdot 2) = -3 - 10 = -13$, valor divergente do elemento nulo nulo, chancelando-o peremptoriamente como um SPD. 
Aplicando o método da substituição:
1. Extrai-se uma das variáveis. Pela simplicidade do coeficiente $-1$, o isolamento de $y$ na Equação 2 mostra-se altamente inteligente:
   $5x - y = 18 \implies -y = 18 - 5x \implies y = 5x - 18$

2. Processa-se a infusão desta parcela algébrica na Equação 1, onde quer que a letra $y$ se faça presente:
   $3x + 2 \cdot (5x - 18) = 16$
   $3x + 10x - 36 = 16$

3. Promove-se a redução a termos idênticos (manipulação de incógnitas semelhantes) para resolver a nova estrutura univariável:
   $13x = 16 + 36$
   $13x = 52$
   $x = \frac{52}{13}$
   $x = 4$

4. Tendo desvendado a coordenada analítica das abscissas, procede-se ao resgate da identidade funcional inicial para calcular $y$:
   $y = 5 \cdot (4) - 18$
   $y = 20 - 18 = 2$

A resolução algébrica aponta que o par ordenado que soluciona plenamente a congruência sistêmica é $(4, 2)$. Graficamente, ao construir e plotar as equações modulares no plano, atesta-se inequivocamente a presença de duas retas não paralelas intersectando-se em um único átomo matemático de coordenada $x=4$ e $y=2$.

### Modelagem de Programação Linear com Maximizações Operacionais

Uma fábrica de bens duráveis aloca o capital e o parque fabril na confecção e montagem final de dois produtos principais de seu portfólio mobiliário: Cadeiras ($x$) e Mesas ($y$). A formulação visa a ampliação estrondosa dos recursos de capital provenientes da venda comercial bruta, contudo, é flagelada por graves entraves temporais intrínsecos nos setores de Corte e Pintura.

As contingências operacionais da fábrica impõem a seguinte arquitetura das restrições restritivas, medidas rigorosamente em horas por ciclo de turno temporal:
- Setor de Corte dispõe de um máximo global intocável de 100 horas.
  Uma Cadeira drena 2 horas da equipe de corte, ao passo que uma Mesa consome 5 horas.
  Desigualdade delineada: $2x + 5y \le 100$

- Setor de Pintura abriga a cota exígua de até 60 horas utilizáveis.
  Uma Cadeira carece de 3 horas para finalização da tintura, sendo que uma Mesa necessita apenas de 2 horas.
  Desigualdade delineada: $3x + 2y \le 60$

- Condicional de subsistência corpórea: Por se tratar de mercadorias físicas palpáveis em volume estático, $x \ge 0$ e $y \ge 0$.

A lucratividade operacional (Função Objetivo) assinala lucro unitário bruto da ordem de $120$ reais por unidade de Cadeira, e da ordem de $200$ reais por unidade de Mesa. A meta global predefinida do modelador é Maximizar e extrair as eficiências, cujo constructo algébrico transparece em: 
**Max. $Z = 120x + 200y$**

O método resolutivo apela ao desdobramento analítico da Região Factível e seus cobiçados vértices de interseção perimetral:

**Etapa 1: Obtenção das Coordenadas Interseccionais Específicas nos Eixos.**
Para $2x + 5y = 100$:
- Se $x=0$, $y=20$. Ponto $A (0, 20)$.
- Se $y=0$, $x=50$. Ponto $B (50, 0)$.

Para $3x + 2y = 60$:
- Se $x=0$, $y=30$. Ponto $C (0, 30)$.
- Se $y=0$, $x=20$. Ponto $D (20, 0)$.

Ao cruzarem-se todas essas áreas poligonais fechadas dentro do primeiro quadrante (respeitando que as variáveis devem ser estritamente não negativas), percebe-se imediatamente que a restrição superior das abscissas e das ordenadas está cerceada aos vértices menores que englobam a interseção limítrofe, culminando no desenho de um polígono com quatro cantos (quadrilátero irregular e convexo).

**Etapa 2: Determinação Exata do Vértice Estrutural das Retas Restritivas (Cruzamento das Restrições)**
A solução ótima pode residir sorrateiramente no entrecruzamento simultâneo e brutal de ambas as retas setoriais. Essa quina específica (Vértice Central) exige solucionar um sistema SPD:
$2x + 5y = 100$
$3x + 2y = 60$

Por meio de uma combinação linear (Método da Adição), multiplica-se a primeira sentença integralmente por $3$, e a segunda restrição integralmente por $-2$:
$6x + 15y = 300$
$-6x - 4y = -120$

Somando ambas, opera-se o extermínio de $x$:
$11y = 180 \implies y = \frac{180}{11} \approx 16,36$

Descobrindo a correspondência de $x$:
$2x + 5 \cdot (\frac{180}{11}) = 100$
$2x + \frac{900}{11} = \frac{1100}{11}$
$2x = \frac{200}{11} \implies x = \frac{100}{11} \approx 9,09$

**Etapa 3: Valoração da Função Objetivo sobre os Vértices Plausíveis da Região.**
A topografia do polígono factível repousa soberanamente sobre as quatro pedras angulares em coordenadas cartesianas:
Vértice 1: A Origem Absoluta $(0, 0)$
Vértice 2: O Vértice da Restrição Específica de Ordenadas $(0, 20)$
Vértice 3: O Vértice da Restrição Específica de Abscissas $(20, 0)$
Vértice 4: O Vértice do Entrecruzamento $(\frac{100}{11}, \frac{180}{11})$

Rodando a calibragem da máquina analítica da Função $Z$:
Para $V_1 (0,0)$: $Z = 120(0) + 200(0) = 0$ reais. (Cenário fúnebre e nulo, a empresa jaz estática).
Para $V_2 (0,20)$: $Z = 120(0) + 200(20) = 4000$ reais. (Produção extremista orientada a apenas mesas).
Para $V_3 (20,0)$: $Z = 120(20) + 200(0) = 2400$ reais. (Produção unilateral e exclusiva de cadeiras).
Para $V_4 (9,09; 16,36)$: $Z = 120(9,09) + 200(16,36) \approx 1090,80 + 3272,00 = 4362,80$ reais. 

Conclusão formal inabalável: O cume da montanha produtiva em um cenário otimizado para a rentabilidade sugere o uso agressivo da linha mista no Vértice de Interseção $V_4$, auferindo a marca máxima insuperável de 4362,80 reais. (A nota teórica e industrial observa que as unidades teriam de ser tratadas sob algoritmos de restrição inteira — Programação Inteira —, pois mercadorias parciais não são processáveis no mercado varejista sem deformar a comercialização).


## Erros Comuns

| Padrão de Erro | Explicação | Raciocínio Corretivo |
|----------------|------------|----------------------|
| **Esquecimento da inversão de sinais de inequação.** | Durante manipulações matemáticas, a tentativa de multiplicar ou dividir uma sentença analítica desequilibrada (inequação) por um escalar negativo mantém de maneira negligente o sinal de orientação primário (ex.: transformar $-3x \le 12$ em $x \le -4$). | A regra inflexível postula que a inversão de polaridade sobre todos os elementos altera drasticamente a natureza intrínseca e o ordenamento do semiplano, forçando logicamente a troca de direcionalidade. A correção requer inverter compulsoriamente a boca da desigualdade matemática: se $\le$, inverte-se para $\ge$. Logo, o isolamento produz a veracidade indiscutível $x \ge -4$. |
| **Ignorar a não-negatividade estrutural.** | Na elaboração do polígono factível de PL, restrições $x \ge 0$ e $y \ge 0$ não são modeladas. | Sistemas não restritos à positividade geram aberrações econômicas como fabricar um número negativo de computadores. Restrija a Região Factível fundamentalmente ao limite perimetral do primeiro quadrante cartesiano. |
| **Averiguação isolada e preguiçosa de vértices.** | Ao empregar o Teorema Fundamental de PL, o analista localiza apenas o cruzamento das inequações centrais sem checar sistematicamente as intercepções independentes com os eixos ortogonais, saltando precipitadamente para o cálculo de máxima. | Um vértice ótimo não mora incondicionalmente no cruzamento da nuvem de restrições das retas inclinadas; dependendo dos vetores de angulação e grau de inclinação estipulados pela Função Objetivo $Z$, as coordenadas limites nos bordos ortogonais (como eixo-X ou eixo-Y) podem desencadear a rentabilidade global em isolamento. A varredura de TODOS os cantos é axiomática. |
| **Confundir SPD, SPI e SI no campo geométrico.** | Ao analisar o número de raízes algébricas, crê-se erroneamente que retas paralelas possuam múltiplas soluções. | O sistema traduz estritamente "pontos de cruzamento e partilha de moradia comum". Retas colineares que divergem e caminham por retas rodovias paralelas nunca se encontram no plano e, sob esta ótica, refletem o vácuo de cruzamentos (Sistema Impossível, $SI$). |


## Conexões Interdisciplinares

A compreensão minuciosa das métricas que subjazem à estrutura da Programação Linear constitui uma alavanca epistêmica vital que encontra vazão e conectividade em variados e complexos campos setoriais do pensamento técnico moderno e na organização socioprodutiva. O mapeamento topológico e algébrico atende a uma demanda inescrupulosa por otimização real:

- **Logística Operacional e Malha de Transportes:**
  Quando redes gigantescas de supermercados deparam-se com a missão premente e titânica de despachar caixas unitárias de milhares de centro-distribuições segmentados pelo país em direção à ponta do varejo, o custo e o fluxo dos pneus que correm o asfalto operam mediante formulações de Programação Linear. Variáveis independentes tornam-se rotas e veículos da malha estrutural. Restrições representam peso bruto da caçamba e volume litúrgico dos compartimentos estancados de carga, além dos horários e jornadas fixas de motoristas sindicalizados. A Função Objetivo minimiza atrozmente a queima inútil do combustível fétil do frete por galão consumido e as tarifas aduaneiras das balanças fiscais nas estradas.

- **Economia Teórica e Microeconomia de Mercado:**
  A noção predatória de "Cesta de Bens" do consumidor soberano repousa ineditamente sobre as bases de inequações lineares da chamada "Restrição Orçamentária" (budget constraint). O orçamento limitado de um indivíduo frente à imensidão de opções vitrine define-se como a inequação restritiva linear de poder aquisitivo no modelo geral, $P_1 x_1 + P_2 x_2 \le Renda$, delimitando no primeiro plano um polígono factível de escolhas utilitárias reais.

- **Nutrição, Saúde Pública e Dietética Militar:**
  A formulação alimentar quantificada do cardápio das divisões da Segunda Guerra exigiu o uso seminal de algoritmos de substituição e cálculo ótimo na chamada "Regra da Dieta de Stigler". Procurou-se, de modo científico, estabelecer a proporção exata calórica, unindo nutrientes (vitamina, ferro, carboidratos - que servem como exigências dos semiplanos $\ge$) ao menor preço unitário por grama exata provida (minimização de custo do alimento, mantendo-se sempre acima da subsistência física).


## Resumo para Revisão

- **A Essência do Sistema Linear:** É um conjunto coordenado de equações interligadas para as quais se exige uma única raiz simultânea ou se expõe a consistência coletiva das restrições. Retrata geometricamente relações no espaço contínuo.
- **Métodos Exatos de Desmembramento:** O princípio lógico da Substituição utiliza a permeabilidade funcional de expressar uma variável em termos da parceira, reduzindo dimensões, enquanto a Combinação e Adição utilizam o expurgo intencional através de escalas simétricas aditivas.
- **Topologia de Classificação Sistêmica:** Classifica-se rigidamente mediante interações. O SPD espelha uma única âncora cruzada; O SPI representa o feixe redundante que ocupa sobreposição infinita; O SI projeta trilhos geométricos que evadem o infinito eternamente separados (ausência de colisão).
- **Semantização das Inequações:** Desigualdades não indicam um local preciso, mas delimitam latifúndios poligonais conhecidos como "semiplanos".
- **Dogma da Programação Linear:** Um algoritmo puramente científico fundamentado na limitação pragmática de tempo e subsídios, voltado ao design superior do custo-benefício. Possui Variáveis independentes intrínsecas, Restrições formadoras de Polígonos Fechados, e uma Bússola que é a Função Objetivo.
- **Teorema de Confinamento Ótimo:** As respostas magistrais da PL flutuam unicamente no choque periférico (vértices ou quinas de restrição). Bastando localizar e checar os limites poligonais para deduzir o veredicto definitivo econômico ou estrutural exigido na métrica em reais do rendimento ou custo basal.

---

## Referências

- Base Nacional Comum Curricular (BNCC). **Área de Matemática e suas Tecnologias e Ciências da Natureza para o Ensino Médio**. Ministério da Educação do Brasil. Brasília, DF: MEC, 2018.
- Dante, Luiz Roberto. **Matemática: contexto & aplicações**. 3. ed. São Paulo: Ática, 2016.
- Iezzi, Gelson, et al. **Fundamentos de Matemática Elementar: Geometria Analítica**. 7. ed. São Paulo: Atual, 2013.
- Stewart, James. **Cálculo, Volume 2: Vetores e Geometria Analítica**. 8. ed. São Paulo: Cengage Learning, 2017.
- Taha, Hamdy A. **Pesquisa Operacional: Uma Visão Geral (Sistemas Lineares e Modelagem de Programação Otimizada)**. 8. ed. São Paulo: Pearson Prentice Hall, 2008.

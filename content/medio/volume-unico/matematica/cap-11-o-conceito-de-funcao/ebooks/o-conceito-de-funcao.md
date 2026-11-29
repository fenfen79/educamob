---
série: "Ensino Médio (Volume Único)"
disciplina: "Matemática"
unidade_temática: "Álgebra"
objeto_de_conhecimento: "O Conceito de Função"
habilidades: "EM13MAT101, EM13MAT302"
pré-requisitos: "Teoria dos Conjuntos e Geometria Plana"
nível_dificuldade: "Intermediário"
tempo_estimado_de_leitura: "30 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Função", "Plano Cartesiano", "Relação de Dependência", "Domínio", "Imagem"]
fonte_bibliografica: "BNCC; DANTE; IEZZI; SMOLE; MACHADO"
---

# O Conceito de Função

## Conceitos

O estudo do conceito de função é um dos pilares centrais da matemática, servindo como base para a compreensão de fenômenos quantitativos e qualitativos nas mais diversas áreas do conhecimento humano. A noção de dependência entre duas grandezas transcende a mera manipulação algébrica, constituindo uma linguagem poderosa capaz de descrever o movimento dos corpos celestes, a dinâmica das populações biológicas, as oscilações dos mercados financeiros e a propagação de ondas eletromagnéticas. Nesta seção, aprofundaremos rigorosamente os fundamentos teóricos que alicerçam a definição de função, percorrendo o caminho desde a associação de números reais a pontos geométricos até a formalização do conceito de função real de variável real.

### 11.1 Associando números reais a pontos de uma reta ou plano

A construção do conhecimento matemático sobre funções inicia-se com a representação geométrica dos números. A correspondência biunívoca entre o conjunto dos números reais ($\mathbb{R}$) e os pontos de uma reta orientada é o axioma fundamental que permite a algebrização da geometria e a geometrização da álgebra. Estabelecemos uma reta infinita, escolhemos um ponto arbitrário como origem ($O$), ao qual associamos o número zero ($0$), e definimos uma unidade de medida de comprimento. Fixado um sentido positivo (usualmente da esquerda para a direita ou de baixo para cima), todo ponto geométrico sobre essa reta pode ser identificado por um único número real, denominado sua coordenada. Reciprocamente, todo número real determina exatamente um ponto na reta. Esta correspondência perfeita é o que chamamos de Eixo Real ou Reta Numérica. 

Quando avançamos da dimensão unidimensional para a bidimensional, a necessidade de localizar pontos em uma superfície plana culmina na criação do Sistema de Coordenadas Cartesianas Ortogonais, idealizado por René Descartes. Este sistema é composto por duas retas numéricas perpendiculares entre si, que se cruzam em suas respectivas origens. A reta horizontal é tradicionalmente denominada Eixo das Abscissas (ou eixo $x$), enquanto a reta vertical recebe o nome de Eixo das Ordenadas (ou eixo $y$). O ponto de interseção de ambos é a Origem do sistema, denotada por $(0,0)$. 

Qualquer ponto $P$ no plano cartesiano é associado de maneira única a um par ordenado de números reais, representado por $(x, y)$. O primeiro elemento do par, a abscissa $x$, indica a projeção ortogonal do ponto $P$ sobre o eixo horizontal, medindo sua distância orientada em relação ao eixo vertical. O segundo elemento, a ordenada $y$, indica a projeção ortogonal do ponto $P$ sobre o eixo vertical, medindo sua distância orientada em relação ao eixo horizontal. O uso da notação de "par ordenado" evidencia que a ordem dos elementos é estritamente relevante; isto é, em geral, $(x, y) \neq (y, x)$, a menos que $x = y$. Esse sistema de eixos divide o plano em quatro regiões infinitas, denominadas quadrantes, numerados de I a IV no sentido anti-horário, a partir do quadrante superior direito (onde ambas as coordenadas são estritamente positivas).

Essa biunivocidade entre $\mathbb{R} \times \mathbb{R}$ (o produto cartesiano de $\mathbb{R}$ por ele mesmo, denotado por $\mathbb{R}^2$) e os pontos do plano geométrico fornece o substrato indispensável para a visualização gráfica de relações matemáticas. A partir desse momento, equações algébricas envolvendo duas variáveis podem ser traduzidas em figuras geométricas, e propriedades geométricas de curvas podem ser investigadas puramente através de métodos algébricos. Esta simbiose entre álgebra e geometria é a essência da Geometria Analítica e o palco sobre o qual as funções atuarão.

### 11.2 Conceito de Função e Representação Gráfica

A ideia intuitiva de função está intrinsecamente ligada à noção de correspondência ou dependência determinística. Quando o valor de uma grandeza varia e, em consequência disso, o valor de outra grandeza também varia de forma previsível e única, dizemos que a segunda grandeza está em função da primeira. Historicamente, essa dependência funcional evoluiu de descrições verbais para tabelas de valores empíricos, até culminar nas abstrações formais da teoria dos conjuntos no século XIX e início do século XX.

Do ponto de vista conjuntista, considere dois conjuntos não vazios, $A$ e $B$. Uma função $f$ de $A$ em $B$ é uma relação binária (um subconjunto do produto cartesiano $A \times B$) que satisfaz uma condição de existência e unicidade categórica: para todo elemento $x$ pertencente ao conjunto $A$, existe um, e somente um, elemento $y$ pertencente ao conjunto $B$ tal que o par ordenado $(x, y)$ pertence à relação $f$. 

Simbolicamente, expressamos que $f$ mapeia $A$ em $B$ através da notação $f: A \rightarrow B$. A lei de formação ou regra de associação que conecta $x$ a $y$ é escrita como $y = f(x)$. Neste contexto rigoroso, introduzimos três conjuntos de importância vital:
1.  **Domínio ($D$ ou $D(f)$):** É o conjunto de partida $A$. Compreende todos os valores possíveis que a variável independente $x$ pode assumir. A definição formal de função exige que o domínio não tenha elementos "ociosos"; todo $x \in A$ deve ser mapeado em algum lugar.
2.  **Contradomínio ($CD$ ou $CD(f)$):** É o conjunto de chegada $B$. Ele contém todos os valores potenciais que a variável dependente $y$ poderia assumir, embora não necessariamente todos sejam efetivamente atingidos pela função.
3.  **Conjunto Imagem ($Im$ ou $Im(f)$):** É o subconjunto do contradomínio $B$ formado por todos os valores $y$ que efetivamente são imagem de algum $x \in A$. Matematicamente, $Im(f) = \{y \in B \mid \exists x \in A \text{ com } f(x) = y\}$. O conjunto imagem está sempre contido no contradomínio ($Im(f) \subseteq CD(f)$).

A variável $x$ é classificada como **variável independente**, pois seus valores são escolhidos livremente dentre os elementos do domínio. A variável $y$ é chamada de **variável dependente**, uma vez que o seu valor é estritamente determinado pelo valor escolhido para $x$ através da regra de associação $f$.

Uma função pode ser representada de múltiplas formas analíticas e visuais, sendo a **representação gráfica** a mais poderosa para a apreensão global do comportamento funcional. O gráfico de uma função $f: A \rightarrow B$, onde $A$ e $B$ são subconjuntos dos números reais, é o conjunto de todos os pontos $(x, y)$ no plano cartesiano tais que $x \in A$ e $y = f(x)$. O gráfico é a materialização visual do conjunto de pares ordenados que define a função. 

Um critério prático fundamental para determinar se uma curva desenhada no plano cartesiano representa o gráfico de uma função em relação ao eixo $x$ é o **Teste da Reta Vertical**. Devido à condição de unicidade na definição de função, qualquer reta vertical (equação da forma $x = c$, onde $c$ é uma constante real no domínio) que intercepte o gráfico de uma função $f$ deve fazê-lo em exatamente um único ponto. Se uma reta vertical cruzar a curva em dois ou mais pontos, isso significa que um único valor do domínio (a abscissa da reta) está associado a múltiplos valores no contradomínio (as ordenadas das interseções), violando a unicidade da relação de dependência funcional. Nesse caso, a curva não representa uma função.

As funções também podem ser descritas tabularmente, através de listas pareadas de valores independentes e dependentes, o que é especialmente útil na tabulação inicial de dados experimentais. Outra forma é o diagrama de flechas (Diagrama de Venn generalizado), bastante ilustrativo em conjuntos finitos e com poucos elementos, permitindo enxergar as conexões explícitas. Contudo, na matemática contínua, a representação algébrica através de uma fórmula explícita é soberana.

### 11.3 Função real de variável real

Quando tratamos de funções em que tanto o conjunto domínio quanto o contradomínio são subconjuntos do conjunto dos números reais ($\mathbb{R}$), estamos diante das **funções reais de variável real**. Esta é a principal categoria de funções estudadas ao longo da educação básica e que fundamenta o estudo subsequente de Cálculo Diferencial e Integral.

Simbologicamente, definimos $f: A \rightarrow \mathbb{R}$, sendo $A \subseteq \mathbb{R}$. A riqueza desta categoria reside na infinita densidade e completude do conjunto dos números reais, o que permite a modelagem de fenômenos contínuos. Enquanto uma função definida apenas sobre os números naturais gera um gráfico de pontos isolados, uma função definida sobre os reais frequentemente produz curvas suaves e ininterruptas (funções contínuas) no plano cartesiano.

O domínio de uma função real, quando não explicitamente declarado, é por convenção assumido como o maior subconjunto possível de $\mathbb{R}$ para o qual a lei de formação matemática tem validade e resulta em um número real bem definido. Isso é conhecido como **Domínio Máximo ou Domínio Natural** da função. A determinação do domínio máximo exige a cuidadosa verificação das restrições fundamentais das operações algébricas elementares:
1.  **Denominadores não nulos:** É axiomaticamente impossível realizar uma divisão por zero no corpo dos números reais. Assim, se a lei de formação apresentar variáveis no denominador de uma fração, o domínio será restrito de forma a excluir os valores que tornam esse denominador igual a zero.
2.  **Radicandos não negativos em raízes de índice par:** No conjunto dos números reais, não existe raiz de índice par (quadrada, quarta, etc.) de números estritamente negativos, pois todo número real elevado a um expoente par resulta em um valor não negativo. Portanto, o radicando de qualquer raiz de índice par deve ser imposto como maior ou igual a zero.
3.  **Logaritmandos positivos:** Embora as funções logarítmicas sejam introduzidas mais detalhadamente em unidades posteriores, vale destacar que o argumento de um logaritmo real deve ser estritamente maior que zero.

A análise rigorosa de uma função real também envolve a caracterização de suas raízes. As raízes (ou zeros) de uma função $f$ são todos os valores reais de $x$ pertencentes ao domínio para os quais $f(x) = 0$. Geometricamente, as raízes correspondem precisamente às abscissas dos pontos em que o gráfico da função intercepta o eixo $x$ (o eixo das abscissas horizontal). Determinar as raízes de uma função equivale a resolver a equação $f(x) = 0$.

Outro ponto de extrema relevância teórica é a análise de sinal da função real, ou seja, determinar para quais intervalos do domínio a função produz imagens estritamente positivas ($f(x) > 0$), estritamente negativas ($f(x) < 0$) ou nulas. Graficamente, intervalos de positividade correspondem às regiões onde a curva está acima do eixo das abscissas, enquanto intervalos de negatividade correspondem às regiões onde a curva está abaixo do eixo das abscissas. O estudo do sinal é indispensável para a resolução de inequações e para o entendimento qualitativo do comportamento das variações do fenômeno modelado.

Adicionalmente, funções reais podem exibir comportamentos de crescimento ou decrescimento em intervalos específicos. Uma função $f$ é considerada estritamente crescente em um intervalo se, ao tomarmos dois valores quaisquer $x_1$ e $x_2$ no intervalo, com $x_1 < x_2$, a consequência lógica obrigatória é que $f(x_1) < f(x_2)$. De forma análoga, a função é estritamente decrescente se, sob as mesmas condições para $x_1$ e $x_2$, tivermos $f(x_1) > f(x_2)$. Esse comportamento de variação constitui a estrutura fundamental para identificar pontos de máximo e mínimo locais, cruciais em problemas de otimização em engenharias e economia.

## Exemplos (Na Prática)

O domínio teórico precisa ser validado por demonstrações analíticas rigorosas. Apresentaremos construções matemáticas pormenorizadas sobre as diferentes vertentes do conceito de função.

### Exemplo 1: Formalização de conjuntos e representação gráfica de domínio finito

Seja a função $f: A \rightarrow B$, onde o conjunto domínio é $A = \{-2, -1, 0, 1, 2\}$ e o conjunto contradomínio é $B = \{-5, -3, -1, 0, 1, 3, 5, 7, 9\}$. A lei de formação que associa $x \in A$ ao correspondente $y \in B$ é dada pela expressão analítica $y = f(x) = 2x + 1$. 

Procedemos com a avaliação sistemática da função para cada elemento individual pertencente ao conjunto $A$:
- Para $x = -2 \Rightarrow f(-2) = 2(-2) + 1 = -4 + 1 = -3$.
- Para $x = -1 \Rightarrow f(-1) = 2(-1) + 1 = -2 + 1 = -1$.
- Para $x = 0 \Rightarrow f(0) = 2(0) + 1 = 0 + 1 = 1$.
- Para $x = 1 \Rightarrow f(1) = 2(1) + 1 = 2 + 1 = 3$.
- Para $x = 2 \Rightarrow f(2) = 2(2) + 1 = 4 + 1 = 5$.

O Conjunto Imagem ($Im$) é restrito unicamente aos valores efetivamente produzidos, logo $Im(f) = \{-3, -1, 1, 3, 5\}$. Observe criticamente que o conjunto Imagem é de fato um subconjunto próprio de $B$ (existem elementos em $B$ que não são imagem de ninguém, como $-5, 0, 7, 9$). 

O conjunto de pares ordenados que define esta função é $\{(-2, -3), (-1, -1), (0, 1), (1, 3), (2, 5)\}$. Ao plotarmos esses pares no plano cartesiano, o gráfico resultante não será uma reta contínua, mas sim um conjunto discreto de cinco pontos perfeitamente alinhados, uma vez que o domínio $A$ não é contínuo. É um equívoco metodológico unir esses pontos com uma linha contínua, pois valores como $x = 0,5$ não pertencem ao domínio estipulado $A$.

### Exemplo 2: Análise profunda do Domínio Máximo em funções de variável real

Determinaremos algebricamente o domínio máximo (natural) para a função complexa $h(x) = \frac{\sqrt{x - 3}}{x^2 - 25}$.

Esta expressão analítica realça duas operações matemáticas que exigem a imposição de restrições de existência no conjunto dos números reais:
1.  **Restrição do Radicando (Numerador):** A presença de uma raiz de índice par (neste caso, raiz quadrada, índice 2) impõe que a expressão matemática em seu interior seja obrigatoriamente não negativa. Portanto, estabelecemos a inequação:
    $$x - 3 \geq 0$$
    $$x \geq 3$$
2.  **Restrição do Denominador:** A existência da fração demanda que o denominador seja estritamente diferente de zero. Impomos a inequação de diferença:
    $$x^2 - 25 \neq 0$$
    $$x^2 \neq 25$$
    Extraindo a raiz quadrada de ambos os membros e recordando que $\sqrt{x^2} = |x|$, obtemos $|x| \neq 5$, o que implica que $x \neq 5$ e $x \neq -5$.

O Domínio Máximo é determinado pela interseção simultânea de todas as condições restritivas. Devemos encontrar o conjunto de valores de $x$ que satisfaçam $x \geq 3$ E, concomitantemente, não sejam $5$ nem $-5$.
A condição $x \geq 3$ já exclui intrinsecamente o valor $-5$, pois $-5$ não é maior nem igual a $3$. No entanto, o valor $5$ atende à condição de ser maior que $3$, logo, ele precisa ser explicitamente removido do intervalo válido.
O domínio analítico de $h$ será a notação de intervalos: $D(h) = \{x \in \mathbb{R} \mid x \geq 3 \text{ e } x \neq 5\}$. Em notação de intervalos formal: $D(h) = [3, 5) \cup (5, +\infty)$.

### Exemplo 3: Raízes da Função e a interpretação geométrica

Seja a função polinomial de segundo grau descrita por $p(x) = -x^2 + 4x - 3$, com domínio em $\mathbb{R}$. Nosso objetivo é encontrar as raízes reais desta função.
Determinar as raízes significa resolver a equação matemática para $p(x) = 0$.
$$-x^2 + 4x - 3 = 0$$
Multiplicando toda a equação por $-1$ para simplificar a aplicação da fórmula resolutiva, obtemos:
$$x^2 - 4x + 3 = 0$$
Aplicando a soma e produto ou a fórmula de Bhaskara.
Para Bhaskara, os coeficientes são $a = 1$, $b = -4$, $c = 3$. O discriminante $\Delta$ é dado por:
$$\Delta = b^2 - 4ac = (-4)^2 - 4(1)(3) = 16 - 12 = 4$$
Como $\Delta > 0$, a função possui duas raízes reais distintas:
$$x = \frac{-b \pm \sqrt{\Delta}}{2a} = \frac{-(-4) \pm \sqrt{4}}{2(1)} = \frac{4 \pm 2}{2}$$
As soluções são $x_1 = \frac{4 + 2}{2} = 3$ e $x_2 = \frac{4 - 2}{2} = 1$.
Geometricamente, isso significa que a parábola descrita por $p(x)$ cruza perfeitamente o eixo das abscissas (eixo $x$) exatamente nos pontos associados aos pares ordenados $(1, 0)$ e $(3, 0)$. O reconhecimento destas interceptações é indispensável para esboçar a concavidade e a simetria gráfica da função.

## Erros Comuns

| Padrão de Erro | Explicação | Raciocínio Corretivo |
|----------------|------------|----------------------|
| Confundir $(x,y)$ com $(y,x)$ no plano cartesiano. | Acreditam que o par coordenado é permutável, localizando o ponto em posição invertida no eixo cartesiano. A abscissa ($x$) é erroneamente mapeada no eixo vertical e a ordenada ($y$) no horizontal. | A notação formal exige ordem: o primeiro número refere-se sempre ao eixo horizontal ($x$), e o segundo, ao eixo vertical ($y$). Entenda o par como uma instrução geométrica de navegação: "caminhe $x$ lateralmente, depois suba/desça $y$". |
| Confundir Contradomínio com Imagem. | Assume-se que todos os elementos dispostos no conjunto de chegada da função ($B$) são necessariamente respostas da função, igualando os dois conjuntos para qualquer $f(x)$. | O Contradomínio é o conjunto passivo total de "chegada". A Imagem é o subconjunto ativo de valores que realmente foram atingidos através da regra $f(x)$ originada do domínio. O conjunto imagem sempre é subconjunto do contradomínio. |
| Unir pontos em gráficos de domínio discreto. | Ao plotar funções cujo domínio abrange apenas inteiros (ou naturais), o estudante traça uma linha contínua que conecta todos os pontos. | Uma linha contínua desenhada no gráfico indica que todos os valores reais entre dois pontos marcados possuem imagens válidas. Se o domínio é de números inteiros, o gráfico é categoricamente um conjunto de pontos separados (discretos). |
| Assumir que domínio natural é sempre $\mathbb{R}$. | Desconsiderar que algumas expressões algébricas contêm operações que não são universalmente definidas, resultando em cálculos inválidos. | Sempre realize a varredura das duas grandes restrições no conjunto real: divisões nunca podem ter zero no denominador e raízes de índice par não admitem radicandos negativos no seu interior. |
| Violar o critério de unicidade da função. | Aceitar que uma única entrada (um mesmo valor $x$) produza múltiplos resultados $y$, tratando circunferências ou parábolas deitadas como funções da variável $x$. | Para ser função de $A$ em $B$, todo $x$ em $A$ deve apontar para apenas UM único destino. A ferramenta visual de prova definitiva para esse erro é a aplicação estrita do Teste da Reta Vertical. |

## Conexões Interdisciplinares

A generalidade abstraída pelo conceito de função serve como linguagem universal para as ciências exatas, naturais e sociais aplicadas, permitindo formalizar matematicamente inter-relações do mundo real.

Na **Física (Cinemática)**, o estudo do movimento e da trajetória corporifica-se inteiramente por meio das chamadas "funções horárias". A posição $S$ de um corpo móvel, a sua velocidade $V$ e a aceleração resultante são expressas como funções cuja variável independente essencial é o tempo $t$. A Função Horária das Posições do Movimento Retilíneo Uniforme ($S = S_0 + v\cdot t$), por exemplo, constitui uma típica função polinomial do primeiro grau, onde cada instante temporal unicamente mapeia a coordenada de posição exata do corpo sobre o plano.

No campo da **Economia e Gestão Financeira**, funções são os mecanismos para modelar os fenômenos de Custos de Produção, Receita Empresarial e Lucro Operacional. A variável independente costuma referir-se à quantidade $q$ de itens produzidos ou comercializados, enquanto a variável dependente representa os valores monetários associados. O Lucro $L(q)$ define-se pela operação formal da função Receita $R(q)$ menos a função Custo $C(q)$, determinando intervalos rigorosos de lucro positivo, prejuízo e o chamado *break-even point* (onde $L(q)=0$, raízes da função). Tudo analisado sempre em medidas como milhares de reais, utilizando os preceitos de domínio e raízes para determinar a viabilidade sistêmica do negócio.

Na **Biologia Molecular e Epidemiologia**, os modelos populacionais são fundamentados em funções determinísticas para prever taxas de expansão ou declínio da quantidade de microrganismos. O crescimento da cultura bacteriana e a evolução das infecções virais em uma epidemia costumam ser mapeados em funções onde a taxa de variação populacional depende da própria população acumulada na variável temporal.

## Resumo para Revisão

- **Correspondência Biunívoca:** O fundamento que interliga números reais a pontos na reta, permitindo a construção do Plano Cartesiano através do cruzamento perpendicular de dois eixos.
- **Plano Cartesiano:** Estrutura formada pelos eixos $x$ (abscissas) e $y$ (ordenadas), onde a localização de qualquer elemento ocorre por meio de pares ordenados $(x, y)$, essenciais para desenhar gráficos matemáticos.
- **Definição Formal de Função:** Uma correspondência rigorosa entre os elementos do conjunto $A$ (domínio) com o conjunto $B$ (contradomínio), que obedece invariavelmente a regra fundamental: cada elemento em $A$ possui apenas uma e única respectiva imagem no conjunto $B$.
- **Estruturas Conjuntistas:** O **Domínio** contempla todos os valores de origem da variável independente; o **Contradomínio** abraça os destinos potenciais; e a **Imagem** é o subconjunto que agrupa os valores do contradomínio realmente atingidos e conectados.
- **Teste da Reta Vertical:** Instrumento geométrico avaliativo; se, ao varrer um gráfico desenhado no plano cartesiano, qualquer linha estritamente vertical cortar a figura em mais de um ponto, a relação ali apresentada não pode ser qualificada como função na variável abscissa.
- **Estudo do Domínio Real:** A identificação do domínio máximo viável depende invariavelmente do mapeamento algébrico das impossibilidades matemáticas, notadamente raízes de índice par limitadas a radicandos nulos ou positivos e frações proibindo categoricamente denominadores iguais a zero.
- **Estudo de Raízes:** Elementos fundamentais originários do domínio que, inseridos na função, anulam o sistema, zerando a variável dependente. Correspondem graficamente à intersecção direta da curva da função sobre o eixo horizontal.

---
## Referências

- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018.
- DANTE, Luiz Roberto. Matemática: contexto e aplicações. 3. ed. São Paulo: Ática, 2016.
- IEZZI, Gelson et al. Fundamentos de Matemática Elementar: Conjuntos e Funções. 9. ed. São Paulo: Atual, 2013.
- SMOLE, Kátia Stocco; DINIZ, Maria Ignez. Matemática Ensino Médio. 8. ed. São Paulo: Saraiva, 2013.
- MACHADO, Antônio dos Santos. Matemática e Realidade: Ensino Médio. 7. ed. São Paulo: Atual, 2012.

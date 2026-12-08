---
série: "Ensino Médio (Volume Único)"
disciplina: "Matemática"
unidade_temática: "Trigonometria"
objeto_de_conhecimento: "Equações e Transformações Trigonométricas"
habilidades: "EM13MAT306"
pré-requisitos: "Ciclo Trigonométrico"
nível_dificuldade: "Avançado"
tempo_estimado_de_leitura: "60 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Equações trigonométricas", "Transformações", "Fórmulas de adição", "Arco duplo", "Arco metade", "Inequações trigonométricas"]
fonte_bibliografica: "BNCC; Fundamentos de Matemática Elementar (Iezzi); Matemática Paiva"
---

# Equações e Transformações Trigonométricas

## Conceitos

O estudo das equações e transformações trigonométricas constitui um dos pilares avançados da matemática no Ensino Médio. Este campo trata da manipulação algébrica de expressões envolventes de funções circulares e da busca por valores angulares que satisfaçam igualdades ou desigualdades. O rigor matemático exige uma compreensão profunda do ciclo trigonométrico e das identidades fundamentais.

As funções trigonométricas são periódicas. Isso significa que seus valores se repetem em intervalos regulares. A periodicidade afeta diretamente a resolução de equações trigonométricas. Um valor obtido não é único. Ele representa um conjunto infinito de soluções, descritas através de uma expressão geral que inclui a constante inteira $k$.

Equações trigonométricas fundamentais assumem as formas básicas: $\sin(x) = \sin(\alpha)$, $\cos(x) = \cos(\alpha)$ e $\tan(x) = \tan(\alpha)$. A resolução dessas equações depende da simetria do ciclo trigonométrico. O seno é positivo nos quadrantes I e II. O cosseno é positivo nos quadrantes I e IV. A tangente é positiva nos quadrantes I e III.

Para a equação $\sin(x) = \sin(\alpha)$, a igualdade ocorre quando os ângulos têm a mesma projeção no eixo das ordenadas. Isso acontece em duas situações distintas no intervalo de uma volta completa. A primeira situação é quando os ângulos são côngruos: $x = \alpha + 2k\pi$. A segunda situação ocorre pela simetria em relação ao eixo das ordenadas, onde o ângulo suplementar possui o mesmo seno. Assim, temos a segunda família de soluções: $x = (\pi - \alpha) + 2k\pi$. Portanto, a solução geral para o seno é a união dessas duas condições, com $k \in \mathbb{Z}$.

Para a equação $\cos(x) = \cos(\alpha)$, a igualdade ocorre quando os ângulos possuem a mesma projeção no eixo das abscissas. A simetria relevante aqui é em relação ao eixo horizontal. O ângulo $\alpha$ e o ângulo $-\alpha$ possuem exatamente o mesmo valor de cosseno. Dessa forma, as duas situações possíveis no ciclo são dadas por $x = \alpha + 2k\pi$ e $x = -\alpha + 2k\pi$. A solução geral para o cosseno é expressa de forma compacta como $x = \pm \alpha + 2k\pi$, com $k \in \mathbb{Z}$.

Para a equação $\tan(x) = \tan(\alpha)$, a análise é baseada na reta paralela ao eixo dos senos tangente ao ciclo na origem dos arcos. A tangente representa a ordenada do ponto de interseção do prolongamento do raio vetor com esta reta paralela. Dois ângulos distintos no intervalo $[0, 2\pi)$ possuem a mesma tangente se forem diametralmente opostos no ciclo trigonométrico. Isso significa que estão separados por um ângulo de meia volta, ou seja, $\pi$ radianos. Portanto, a solução geral para a tangente é $x = \alpha + k\pi$, com $k \in \mathbb{Z}$. A restrição importante é que $x \neq \frac{\pi}{2} + k\pi$.

Inequações trigonométricas envolvem as relações de desigualdade: $<$, $\leq$, $>$, e $\geq$. A resolução de uma inequação trigonométrica exige a determinação dos intervalos angulares no ciclo trigonométrico que satisfazem a condição estabelecida. O método geral consiste em transformar a inequação trigonométrica em uma equação equivalente para encontrar os pontos limites. Após encontrar as raízes, o ciclo trigonométrico é dividido em regiões. Cada região deve ser testada para verificar a validade da inequação original. A notação de conjunto é fundamental para expressar as infinitas famílias de intervalos que compõem a solução geral, levando em conta a periodicidade da função envolvida.

As transformações trigonométricas são ferramentas algébricas poderosas. Elas permitem reescrever expressões complexas em formas mais simples ou adequadas para um dado problema. As fórmulas de adição e subtração de arcos são as mais fundamentais. Elas relacionam as funções trigonométricas de uma soma ou diferença de ângulos com as funções trigonométricas dos ângulos individuais.

A dedução geométrica para o cosseno da diferença, $\cos(a - b)$, utiliza a lei dos cossenos e a distância entre dois pontos no ciclo trigonométrico. Considere dois pontos no ciclo unitário, $A = (\cos(a), \sin(a))$ e $B = (\cos(b), \sin(b))$. O ângulo entre os vetores posição desses pontos é $a - b$. Pela lei dos cossenos, o quadrado da distância entre $A$ e $B$ é dado por $d^2 = 1^2 + 1^2 - 2(1)(1)\cos(a - b) = 2 - 2\cos(a - b)$. Pela fórmula da distância euclidiana, $d^2 = (\cos(a) - \cos(b))^2 + (\sin(a) - \sin(b))^2$. Expandindo os quadrados, obtemos $d^2 = \cos^2(a) - 2\cos(a)\cos(b) + \cos^2(b) + \sin^2(a) - 2\sin(a)\sin(b) + \sin^2(b)$. Utilizando a identidade fundamental $\sin^2(x) + \cos^2(x) = 1$, a expressão simplifica para $d^2 = 1 + 1 - 2\cos(a)\cos(b) - 2\sin(a)\sin(b) = 2 - 2(\cos(a)\cos(b) + \sin(a)\sin(b))$. Igualando as duas expressões para $d^2$, temos $2 - 2\cos(a - b) = 2 - 2(\cos(a)\cos(b) + \sin(a)\sin(b))$. Subtraindo 2 de ambos os lados e dividindo por -2, estabelecemos a fórmula fundamental: $\cos(a - b) = \cos(a)\cos(b) + \sin(a)\sin(b)$.

A partir da identidade do cosseno da diferença, deduzimos todas as outras fórmulas de adição e subtração. Para obter $\cos(a + b)$, substituímos $b$ por $-b$. Temos $\cos(a + b) = \cos(a - (-b)) = \cos(a)\cos(-b) + \sin(a)\sin(-b)$. Como a função cosseno é par, $\cos(-b) = \cos(b)$. Como a função seno é ímpar, $\sin(-b) = -\sin(b)$. Substituindo essas paridades, resulta em $\cos(a + b) = \cos(a)\cos(b) - \sin(a)\sin(b)$.

Para deduzir as fórmulas do seno da soma e da diferença, utilizamos os ângulos complementares: $\sin(x) = \cos\left(\frac{\pi}{2} - x\right)$. Assim, $\sin(a + b) = \cos\left(\frac{\pi}{2} - (a + b)\right) = \cos\left(\left(\frac{\pi}{2} - a\right) - b\right)$. Aplicando a fórmula do cosseno da diferença: $\cos\left(\frac{\pi}{2} - a\right)\cos(b) + \sin\left(\frac{\pi}{2} - a\right)\sin(b)$. Sabendo que $\cos\left(\frac{\pi}{2} - a\right) = \sin(a)$ e $\sin\left(\frac{\pi}{2} - a\right) = \cos(a)$, obtemos $\sin(a + b) = \sin(a)\cos(b) + \sin(b)\cos(a)$. Para a diferença, substituímos $b$ por $-b$: $\sin(a - b) = \sin(a)\cos(-b) + \sin(-b)\cos(a)$, o que simplifica para $\sin(a - b) = \sin(a)\cos(b) - \sin(b)\cos(a)$.

As fórmulas da tangente derivam da razão entre o seno e o cosseno. Para $\tan(a + b)$, calculamos $\frac{\sin(a + b)}{\cos(a + b)} = \frac{\sin(a)\cos(b) + \sin(b)\cos(a)}{\cos(a)\cos(b) - \sin(a)\sin(b)}$. Para expressar o resultado exclusivamente em termos das tangentes de $a$ e $b$, dividimos tanto o numerador quanto o denominador pelo produto $\cos(a)\cos(b)$. Supondo que essas funções são não nulas, obtemos: $\tan(a + b) = \frac{\frac{\sin(a)\cos(b)}{\cos(a)\cos(b)} + \frac{\sin(b)\cos(a)}{\cos(a)\cos(b)}}{\frac{\cos(a)\cos(b)}{\cos(a)\cos(b)} - \frac{\sin(a)\sin(b)}{\cos(a)\cos(b)}}$. Simplificando as frações, resulta em $\tan(a + b) = \frac{\tan(a) + \tan(b)}{1 - \tan(a)\tan(b)}$. De maneira análoga, substituindo $b$ por $-b$ e lembrando que a tangente é uma função ímpar, obtemos $\tan(a - b) = \frac{\tan(a) - \tan(b)}{1 + \tan(a)\tan(b)}$.

As fórmulas do arco duplo são casos particulares das fórmulas de adição, onde $a = b$.
Para o seno do arco duplo: $\sin(2a) = \sin(a + a) = \sin(a)\cos(a) + \sin(a)\cos(a) = 2\sin(a)\cos(a)$.
Para o cosseno do arco duplo: $\cos(2a) = \cos(a + a) = \cos(a)\cos(a) - \sin(a)\sin(a) = \cos^2(a) - \sin^2(a)$. Esta expressão pode ser reescrita usando a relação trigonométrica fundamental. Substituindo $\sin^2(a) = 1 - \cos^2(a)$, obtemos $\cos(2a) = 2\cos^2(a) - 1$. Substituindo $\cos^2(a) = 1 - \sin^2(a)$, obtemos $\cos(2a) = 1 - 2\sin^2(a)$.
Para a tangente do arco duplo: $\tan(2a) = \tan(a + a) = \frac{\tan(a) + \tan(a)}{1 - \tan(a)\tan(a)} = \frac{2\tan(a)}{1 - \tan^2(a)}$.

As fórmulas do arco metade derivam das variações da fórmula do cosseno do arco duplo.
A partir de $\cos(2x) = 1 - 2\sin^2(x)$, fazemos a substituição de variável $2x = a$, ou seja, $x = \frac{a}{2}$. Temos $\cos(a) = 1 - 2\sin^2\left(\frac{a}{2}\right)$. Isolando o seno ao quadrado, $2\sin^2\left(\frac{a}{2}\right) = 1 - \cos(a)$. Portanto, $\sin\left(\frac{a}{2}\right) = \pm\sqrt{\frac{1 - \cos(a)}{2}}$. O sinal positivo ou negativo é definido pelo quadrante ao qual o arco $\frac{a}{2}$ pertence.
A partir de $\cos(2x) = 2\cos^2(x) - 1$, com a mesma substituição, obtemos $\cos(a) = 2\cos^2\left(\frac{a}{2}\right) - 1$. Isolando o cosseno ao quadrado, $2\cos^2\left(\frac{a}{2}\right) = 1 + \cos(a)$. Logo, $\cos\left(\frac{a}{2}\right) = \pm\sqrt{\frac{1 + \cos(a)}{2}}$.
A tangente do arco metade é a razão: $\tan\left(\frac{a}{2}\right) = \frac{\sin(\frac{a}{2})}{\cos(\frac{a}{2})} = \pm\sqrt{\frac{1 - \cos(a)}{1 + \cos(a)}}$.

As fórmulas de transformação de soma em produto, também conhecidas como Fórmulas de Prostaférese, são derivadas pela adição ou subtração das fórmulas do seno da soma e da diferença, ou do cosseno da soma e da diferença.
Consideremos o sistema:
1) $\sin(p + q) = \sin(p)\cos(q) + \sin(q)\cos(p)$
2) $\sin(p - q) = \sin(p)\cos(q) - \sin(q)\cos(p)$
Somando as duas equações: $\sin(p + q) + \sin(p - q) = 2\sin(p)\cos(q)$.
Fazendo as mudanças de variáveis $p + q = A$ e $p - q = B$. Somando essas novas equações, $2p = A + B$, logo $p = \frac{A + B}{2}$. Subtraindo as novas equações, $2q = A - B$, logo $q = \frac{A - B}{2}$.
Substituindo essas relações na soma das equações trigonométricas:
$\sin(A) + \sin(B) = 2\sin\left(\frac{A + B}{2}\right)\cos\left(\frac{A - B}{2}\right)$.
Subtraindo a equação 2 da equação 1, obtemos $\sin(p + q) - \sin(p - q) = 2\sin(q)\cos(p)$. Aplicando a mudança de variáveis:
$\sin(A) - \sin(B) = 2\sin\left(\frac{A - B}{2}\right)\cos\left(\frac{A + B}{2}\right)$.
Para os cossenos, o raciocínio é análogo usando as expansões:
3) $\cos(p + q) = \cos(p)\cos(q) - \sin(p)\sin(q)$
4) $\cos(p - q) = \cos(p)\cos(q) + \sin(p)\sin(q)$
Somando 3 e 4: $\cos(p + q) + \cos(p - q) = 2\cos(p)\cos(q)$. Aplicando as variáveis $A$ e $B$:
$\cos(A) + \cos(B) = 2\cos\left(\frac{A + B}{2}\right)\cos\left(\frac{A - B}{2}\right)$.
Subtraindo 4 de 3: $\cos(p + q) - \cos(p - q) = -2\sin(p)\sin(q)$. Aplicando as variáveis:
$\cos(A) - \cos(B) = -2\sin\left(\frac{A + B}{2}\right)\sin\left(\frac{A - B}{2}\right)$.

A resolução de equações trigonométricas complexas exige a manipulação algébrica com as identidades deduzidas acima para reduzir a expressão a uma forma fundamental. Substituições de variáveis, fatoração de polinômios trigonométricos e análise do domínio da função são passos essenciais.

## Exemplos (Na Prática)

Resolução detalhada da equação: $2\sin^2(x) + \sin(x) - 1 = 0$.
Esta é uma equação polinomial de segundo grau em relação à variável $\sin(x)$.
1. Realizamos a substituição algébrica $y = \sin(x)$. A equação se torna $2y^2 + y - 1 = 0$.
2. Aplicamos a fórmula de Bhaskara para encontrar as raízes $y$. O discriminante é $\Delta = 1^2 - 4(2)(-1) = 1 + 8 = 9$.
3. Calculamos $y = \frac{-1 \pm \sqrt{9}}{2(2)} = \frac{-1 \pm 3}{4}$. As raízes são $y_1 = \frac{2}{4} = \frac{1}{2}$ e $y_2 = \frac{-4}{4} = -1$.
4. Desfazemos a substituição e retornamos para a variável original $x$.
Caso 1: $\sin(x) = \frac{1}{2}$. No ciclo trigonométrico, os ângulos cujo seno é igual a $0.5$ estão no primeiro e segundo quadrantes. O ângulo de referência é $\frac{\pi}{6}$. O segundo ângulo no mesmo ciclo é $\pi - \frac{\pi}{6} = \frac{5\pi}{6}$. Portanto, a família de soluções para este caso é $x = \frac{\pi}{6} + 2k\pi$ ou $x = \frac{5\pi}{6} + 2k\pi$, com $k \in \mathbb{Z}$.
Caso 2: $\sin(x) = -1$. O único ângulo no ciclo padrão com esse valor de seno é $\frac{3\pi}{2}$. A família de soluções é $x = \frac{3\pi}{2} + 2k\pi$, com $k \in \mathbb{Z}$.
O conjunto solução final é a união dos dois casos. $S = \{x \in \mathbb{R} | x = \frac{\pi}{6} + 2k\pi \text{ ou } x = \frac{5\pi}{6} + 2k\pi \text{ ou } x = \frac{3\pi}{2} + 2k\pi, k \in \mathbb{Z}\}$.

Resolução da equação com arco duplo: $\cos(2x) - \cos(x) = 0$.
1. O objetivo é uniformizar o argumento das funções trigonométricas. Aplicamos a identidade do cosseno do arco duplo que envolve apenas cosseno para facilitar a fatoração: $\cos(2x) = 2\cos^2(x) - 1$.
2. Substituímos a identidade na equação original: $2\cos^2(x) - 1 - \cos(x) = 0$. Reordenando os termos, obtemos $2\cos^2(x) - \cos(x) - 1 = 0$.
3. Fazemos a substituição de variável $u = \cos(x)$, gerando a equação quadrática $2u^2 - u - 1 = 0$.
4. As raízes dessa equação em $u$ são $u_1 = 1$ e $u_2 = -\frac{1}{2}$.
5. Retornamos à variável trigonométrica.
Caso 1: $\cos(x) = 1$. O valor angular correspondente é $x = 0$, portanto $x = 2k\pi$.
Caso 2: $\cos(x) = -\frac{1}{2}$. O cosseno é negativo nos quadrantes II e III. O arco de referência no primeiro quadrante é $\frac{\pi}{3}$. No segundo quadrante, temos $\pi - \frac{\pi}{3} = \frac{2\pi}{3}$. No terceiro, $\pi + \frac{\pi}{3} = \frac{4\pi}{3}$. A solução geral é $x = \pm\frac{2\pi}{3} + 2k\pi$.
Conjunto solução: $S = \{x \in \mathbb{R} | x = 2k\pi \text{ ou } x = \pm\frac{2\pi}{3} + 2k\pi, k \in \mathbb{Z}\}$.

Resolução usando fatoração e prostaférese: $\sin(3x) + \sin(x) = 0$.
1. Aplicamos a fórmula de transformação em produto para $\sin(A) + \sin(B)$.
2. Substituindo $A = 3x$ e $B = x$, obtemos: $2\sin\left(\frac{3x + x}{2}\right)\cos\left(\frac{3x - x}{2}\right) = 0$.
3. Simplificando os argumentos, a equação se reduz a $2\sin(2x)\cos(x) = 0$.
4. Dividindo por 2, temos $\sin(2x)\cos(x) = 0$. Como se trata de um produto nulo, ao menos um dos fatores deve ser zero.
Caso 1: $\sin(2x) = 0$. A solução para o seno igual a zero é quando o argumento é múltiplo inteiro de $\pi$. Portanto, $2x = k\pi$. Dividindo por 2, resulta em $x = \frac{k\pi}{2}$.
Caso 2: $\cos(x) = 0$. O cosseno é nulo nos eixos verticais do ciclo, que correspondem aos ângulos $\frac{\pi}{2} + k\pi$.
5. A solução geral é a união das condições. Notemos que as raízes dadas por $x = \frac{\pi}{2} + k\pi$ já estão contidas na família de soluções $x = \frac{k\pi}{2}$ para valores de $k$ ímpares. Logo, a resposta pode ser compactada.
Conjunto solução: $S = \{x \in \mathbb{R} | x = \frac{k\pi}{2}, k \in \mathbb{Z}\}$.

Resolução da inequação trigonométrica: $2\cos(x) - 1 > 0$.
1. O primeiro passo é isolar a função trigonométrica, tratando a desigualdade algebricamente. Somamos 1 aos dois lados da inequação, resultando em $2\cos(x) > 1$.
2. Dividimos ambos os lados por 2, obtendo $\cos(x) > \frac{1}{2}$.
3. Determinamos os ângulos limitantes no ciclo trigonométrico. A igualdade $\cos(x) = \frac{1}{2}$ ocorre nos ângulos $\frac{\pi}{3}$ e $\frac{5\pi}{3}$ para uma primeira volta $[0, 2\pi)$.
4. Analisamos o eixo dos cossenos. O cosseno representa a coordenada horizontal. Queremos os arcos cuja projeção no eixo x seja maior que $0.5$.
5. No ciclo trigonométrico, esses arcos correspondem à região entre $-\frac{\pi}{3}$ (ou $\frac{5\pi}{3}$) e $\frac{\pi}{3}$, passando pelo ponto $0$. O intervalo de validação primária é aberto, pois a desigualdade é estrita.
6. Expressando a solução com generalização periódica, consideramos o intervalo principal em torno da origem: $-\frac{\pi}{3} < x < \frac{\pi}{3}$. Adicionando a constante de periodicidade para representar todas as voltas, obtemos o conjunto completo.
Conjunto solução: $S = \{x \in \mathbb{R} | -\frac{\pi}{3} + 2k\pi < x < \frac{\pi}{3} + 2k\pi, k \in \mathbb{Z}\}$.

## Erros Comuns

| Padrão de Erro | Explicação | Raciocínio Corretivo |
|----------------|------------|----------------------|
| Omissão do $k$ na solução geral. | Tratar equações trigonométricas como algébricas de primeiro grau esquecendo que as funções são periódicas com infinitas soluções. | Sempre adicione o termo de periodicidade, por exemplo, $+ 2k\pi$ para seno e cosseno, ou $+ k\pi$ para tangente, imediatamente após encontrar a primeira raiz. |
| Distribuir o argumento indevidamente. | Escrever equações falsas do tipo $\sin(x + y) = \sin(x) + \sin(y)$. O argumento das funções não segue a lei distributiva. | Utilize as identidades formais de adição de arcos. Jamais assuma linearidade na operação dos ângulos internos de funções não-lineares. |
| Divisão de equações por variáveis. | Dividir os dois lados por $\sin(x)$ ou $\cos(x)$ para "simplificar" o problema. Isso descarta as raízes da função no ciclo e gera perda de soluções. | Fatore as expressões ao invés de dividir. Por exemplo, em $\sin(2x) = \sin(x)$, expanda e fatore: $2\sin(x)\cos(x) - \sin(x) = 0 \Rightarrow \sin(x)(2\cos(x) - 1) = 0$. Avalie cada fator igualado a zero separadamente. |
| Confusão nos sinais do ciclo trigonométrico em inequações. | Selecionar o intervalo incorreto do arco porque memorizou o quadrante errado para o sinal requerido da função trigonométrica sob análise. | Desenhe o ciclo trigonométrico em rascunho para projetar a reta perpendicular ao eixo relevante e marcar os limites com precisão visual. Verifique sempre o sinal em cada quadrante. |
| Desprezar restrições de domínio. | Ao resolver equações envolvendo tangentes, secantes ou radiciações, o aluno esquece de excluir os ângulos onde a função original é indefinida. | Sempre declare a restrição inicial do domínio. Por exemplo, em problemas com $\tan(x)$, anote a restrição fundamental $x \neq \frac{\pi}{2} + k\pi$ e verifique o resultado contra isso. |

## Conexões Interdisciplinares

As equações e transformações trigonométricas transcendem a pura abstração matemática e desempenham papel vital em diversas áreas da ciência. Na Física, elas são fundamentais para o estudo de movimentos periódicos. O Movimento Harmônico Simples (MHS), que modela osciladores mecânicos como molas e pêndulos ideais, é descrito por funções da forma $x(t) = A\cos(\omega t + \phi)$. A resolução de equações trigonométricas é exigida para prever o instante temporal preciso em que a massa passa por uma determinada posição no espaço. As transformações de adição são utilizadas para calcular interferências e batimentos acústicos advindos da superposição de ondas com frequências próximas.

Na Engenharia Elétrica, as correntes alternadas e tensões são modeladas como funções senoidais complexas no tempo. A análise de circuitos requer constantemente a redução de expressões formadas pela soma de defasagens angulares. Identidades trigonométricas de arco duplo são frequentemente usadas para o cálculo da potência elétrica média e instantânea dissipada em impedâncias reativas. A determinação das condições de ressonância em redes RL e RC depende da resolução de igualdades que igualam reatâncias modeladas por relações trigonométricas entre defasagens.

## Resumo para Revisão

- As equações trigonométricas requerem a constante $k \in \mathbb{Z}$ para expressar a multiplicidade de soluções decorrentes da natureza cíclica das funções (período $2\pi$ para seno e cosseno, e $\pi$ para tangente).
- Equações básicas do tipo $\sin(x) = a$ geram duas famílias simétricas de resultados, exceto nos pontos limites do ciclo onde convergem.
- Fórmulas de adição fundamentais não admitem linearidade e baseiam-se nos produtos alternados. O seno intercala termos e mantém o sinal: $\sin(a \pm b) = \sin(a)\cos(b) \pm \sin(b)\cos(a)$. O cosseno unifica as funções e inverte o sinal no centro: $\cos(a \pm b) = \cos(a)\cos(b) \mp \sin(a)\sin(b)$.
- As identidades do arco duplo derivam da adoção de $a=b$ nas relações de adição.
- Fórmulas de prostaférese substituem adições de senos e cossenos por multiplicações de componentes para promover a fatoração algébrica em busca de raízes.
- Inequações trigonométricas são mapeadas como intervalos delimitados no ciclo. O raciocínio central é fixar pontos de igualdade e realizar testes em porções setoriais de radianos.

---
## Referências
- BRASIL. Ministério da Educação. Base Nacional Comum Curricular. Brasília, DF: MEC, 2018.
- IEZZI, Gelson. Fundamentos de Matemática Elementar: Trigonometria. 8. ed. São Paulo: Atual, 2013.
- PAIVA, Manoel. Matemática Paiva. 2. ed. São Paulo: Moderna, 2015.
- DANTE, Luiz Roberto. Matemática: Contexto e Aplicações. 3. ed. São Paulo: Ática, 2016.
- LIMA, Elon Lages et al. A Matemática do Ensino Médio. 10. ed. Rio de Janeiro: SBM, 2012.

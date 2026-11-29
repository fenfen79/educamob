---
série: "Ensino Médio (Volume Único)"
disciplina: "Matemática"
unidade_temática: "Geometria"
objeto_de_conhecimento: "Geometria Analítica"
habilidades: "EM13MAT501, EM13MAT502"
pré-requisitos: "N/A"
nível_dificuldade: "Avançado"
tempo_estimado_de_leitura: "60 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Distância", "Ponto", "Reta", "Circunferência", "Cônicas", "Plano"]
fonte_bibliografica: "BRASIL (2018); DANTE (2017); IEZZI (2013); LIMA (2014); MACHADO (2015)"
---

# Geometria Analítica

## Conceitos

A Geometria Analítica une a Álgebra à Geometria. Pontos, retas e curvas são representados por equações no plano cartesiano. O plano cartesiano possui dois eixos perpendiculares. O eixo $x$ é a horizontal. O eixo $y$ é a vertical. A origem é o ponto $(0,0)$. Cada ponto no plano possui um par ordenado $(x, y)$. Esta estrutura permite resolver problemas geométricos através de cálculos algébricos.

### 37.1 Distância entre dois pontos e ponto médio

A distância entre dois pontos decorre do Teorema de Pitágoras. Considere os pontos $A(x_A, y_A)$ e $B(x_B, y_B)$. A distância $d_{AB}$ é o comprimento do segmento $AB$. Formamos um triângulo retângulo. Os catetos medem $|x_B - x_A|$ e $|y_B - y_A|$. Aplicamos o Teorema de Pitágoras. A equação inicial é $(d_{AB})^2 = (x_B - x_A)^2 + (y_B - y_A)^2$. Extraímos a raiz quadrada. A fórmula final é $d_{AB} = \sqrt{(x_B - x_A)^2 + (y_B - y_A)^2}$. O cálculo exige atenção aos sinais das coordenadas.

O ponto médio $M$ divide o segmento em duas partes iguais. As coordenadas de $M(x_M, y_M)$ são as médias aritméticas. Calculamos $x_M = \frac{x_A + x_B}{2}$. Calculamos $y_M = \frac{y_A + y_B}{2}$. O baricentro $G$ de um triângulo é o encontro das medianas. Para vértices $A, B, C$, calculamos $G$ usando médias. Calculamos $x_G = \frac{x_A + x_B + x_C}{3}$. Calculamos $y_G = \frac{y_A + y_B + y_C}{3}$. O baricentro divide as medianas na proporção de dois para um.

### 37.2 Equação da reta e posições relativas

A reta possui uma equação de primeiro grau. Dados três pontos colineares $A, B, P$, o determinante de suas coordenadas é zero. Isso gera a equação geral da reta: $ax + by + c = 0$. Os coeficientes $a$ e $b$ não são simultaneamente nulos. 

A equação reduzida isola o $y$. O formato é $y = mx + q$. O valor $m$ é o coeficiente angular. Ele define a inclinação da reta. Calculamos $m = \frac{y_B - y_A}{x_B - x_A}$. O valor $m$ equivale à tangente do ângulo da reta. O valor $q$ é o coeficiente linear. Ele indica onde a reta corta o eixo $y$. 

A equação segmentária da reta é $\frac{x}{p} + \frac{y}{q} = 1$. Os denominadores $p$ e $q$ são as interseções com os eixos $x$ e $y$. As equações paramétricas usam uma terceira variável, geralmente $t$. Formato paramétrico: $x = f(t)$ e $y = g(t)$.

A distância de um ponto $P(x_0, y_0)$ a uma reta $r$ mede o menor caminho. A fórmula é $d = \frac{|a x_0 + b y_0 + c|}{\sqrt{a^2 + b^2}}$. Usamos módulo para garantir valores positivos. 

Posições relativas entre duas retas $r$ e $s$:
- Retas paralelas. Possuem coeficientes angulares iguais: $m_r = m_s$. Coeficientes lineares são diferentes.
- Retas coincidentes. Possuem as mesmas equações. Logo, $m_r = m_s$ e $q_r = q_s$.
- Retas concorrentes. Cruzam-se em um ponto. Possuem $m_r \neq m_s$.
- Retas perpendiculares. Cruzam-se formando ângulo reto. A relação é $m_r \cdot m_s = -1$. 

### 37.3 Equação da circunferência e Reta/Circunferência

A circunferência reúne pontos equidistantes de um centro $C(x_C, y_C)$. A distância constante é o raio $R$. A fórmula da distância gera a equação reduzida. Equação reduzida: $(x - x_C)^2 + (y - y_C)^2 = R^2$. 

Expandindo os termos ao quadrado, obtemos a equação geral. Equação geral: $x^2 + y^2 - 2x_C x - 2y_C y + x_C^2 + y_C^2 - R^2 = 0$. Identificamos a circunferência observando coeficientes de $x^2$ e $y^2$. Eles devem ser iguais. O termo multiplicando $xy$ não existe.

A posição relativa entre ponto e circunferência usa a distância. A distância $d$ vai do ponto ao centro. Se $d < R$, o ponto é interno. Se $d = R$, o ponto pertence à borda. Se $d > R$, o ponto é externo.

A posição relativa entre reta e circunferência compara distâncias. Calculamos a distância $d$ do centro à reta.
- Reta secante: $d < R$. A reta corta a curva em dois pontos.
- Reta tangente: $d = R$. A reta toca a curva em um ponto.
- Reta exterior: $d > R$. A reta não cruza a curva.

### 37.4 As cônicas (Elipse, Hipérbole e Parábola) e Lugar Geométrico

Um lugar geométrico é um conjunto de pontos com uma propriedade exclusiva. As cônicas são lugares geométricos gerados por cortes num cone.

A **Elipse** é o lugar geométrico focado numa soma de distâncias. A soma das distâncias aos dois focos é constante. Essa constante vale $2a$. A distância entre focos é $2c$. Temos $2a > 2c$. O semieixo maior é $a$. O semieixo menor é $b$. A relação é $a^2 = b^2 + c^2$. Equação reduzida com centro na origem: $\frac{x^2}{a^2} + \frac{y^2}{b^2} = 1$. A excentricidade $e = \frac{c}{a}$. Na elipse, $0 < e < 1$.

A **Hipérbole** baseia-se numa diferença de distâncias. O módulo da diferença das distâncias aos focos é constante. Essa constante vale $2a$. A relação fundamental inverte: $c^2 = a^2 + b^2$. A equação reduzida é $\frac{x^2}{a^2} - \frac{y^2}{b^2} = 1$. A excentricidade é $e = \frac{c}{a}$. Na hipérbole, $e > 1$.

A **Parábola** baseia-se numa igualdade de distâncias. A distância a um ponto foco é igual à distância a uma reta diretriz. A distância foco-diretriz é $p$. O vértice fica no meio. A equação reduzida principal é $x^2 = 4py$. A concavidade depende do sinal de $p$. A excentricidade da parábola vale sempre $e = 1$.

O estudo de cônicas requer o completamento de quadrados. Pegamos a equação polinomial de segundo grau geral. Agrupamos os termos em $x$ e em $y$. Adicionamos os valores que formam trinômios perfeitos. Somamos o mesmo valor no outro lado da igualdade. Dividimos pelo termo independente. Chegamos na forma reduzida para identificar o centro e os parâmetros.

## Exemplos (Na Prática)

**Caso 1: Cálculo de Ponto Médio e Distância**
Dados os pontos $A(2, 3)$ e $B(8, 11)$. 
Cálculo do ponto médio $M$:
$x_M = \frac{2 + 8}{2} = \frac{10}{2} = 5$.
$y_M = \frac{3 + 11}{2} = \frac{14}{2} = 7$.
O ponto médio é $M(5, 7)$.
Cálculo da distância $d_{AB}$:
$d_{AB} = \sqrt{(8 - 2)^2 + (11 - 3)^2}$.
$d_{AB} = \sqrt{6^2 + 8^2}$.
$d_{AB} = \sqrt{36 + 64}$.
$d_{AB} = \sqrt{100} = 10$.

**Caso 2: Equação da Reta**
Dados os pontos $P(1, 4)$ e $Q(3, 10)$.
Cálculo do coeficiente angular $m$:
$m = \frac{10 - 4}{3 - 1} = \frac{6}{2} = 3$.
Uso da equação do feixe de retas: $y - y_0 = m(x - x_0)$.
Escolhemos o ponto $P(1,4)$.
$y - 4 = 3(x - 1)$.
$y - 4 = 3x - 3$.
$y = 3x + 1$ (Equação reduzida).
Reorganizando para a geral: $3x - y + 1 = 0$.

**Caso 3: Reta Perpendicular**
Reta $r: y = 2x + 5$. Logo $m_r = 2$.
A reta $s$ é perpendicular a $r$ e passa por $A(4, -1)$.
Cálculo de $m_s$: $m_r \cdot m_s = -1$.
$2 \cdot m_s = -1$. 
$m_s = -\frac{1}{2}$.
Equação de $s$:
$y - (-1) = -\frac{1}{2}(x - 4)$.
$y + 1 = -\frac{1}{2}x + 2$.
$y = -\frac{1}{2}x + 1$.
Na forma geral: $x + 2y - 2 = 0$.

**Caso 4: Distância de Ponto a Reta**
Ponto $P(3, 2)$ e reta $r: 4x - 3y + 6 = 0$.
Fórmula: $d = \frac{|a x_0 + b y_0 + c|}{\sqrt{a^2 + b^2}}$.
Valores: $a = 4$, $b = -3$, $c = 6$. Coordenadas: $x_0 = 3$, $y_0 = 2$.
$d = \frac{|4(3) - 3(2) + 6|}{\sqrt{4^2 + (-3)^2}}$.
$d = \frac{|12 - 6 + 6|}{\sqrt{16 + 9}}$.
$d = \frac{|12|}{\sqrt{25}}$.
$d = \frac{12}{5} = 2,4$.

**Caso 5: Equação da Circunferência**
Centro $C(5, -2)$ e raio $R = 4$.
Equação reduzida: $(x - 5)^2 + (y - (-2))^2 = 4^2$.
$(x - 5)^2 + (y + 2)^2 = 16$.
Expansão para equação geral:
$(x^2 - 10x + 25) + (y^2 + 4y + 4) = 16$.
$x^2 + y^2 - 10x + 4y + 25 + 4 - 16 = 0$.
$x^2 + y^2 - 10x + 4y + 13 = 0$.

**Caso 6: Identificação de Circunferência**
Equação: $x^2 + y^2 + 8x - 6y + 9 = 0$.
Completamento de quadrados:
$(x^2 + 8x) + (y^2 - 6y) = -9$.
Adicionamos $\left(\frac{8}{2}\right)^2 = 16$ para $x$.
Adicionamos $\left(\frac{-6}{2}\right)^2 = 9$ para $y$.
$(x^2 + 8x + 16) + (y^2 - 6y + 9) = -9 + 16 + 9$.
$(x + 4)^2 + (y - 3)^2 = 16$.
Centro $C(-4, 3)$. Raio $R = \sqrt{16} = 4$.

**Caso 7: Interseção Reta e Circunferência**
Circunferência: $(x - 1)^2 + (y - 2)^2 = 10$. Centro $C(1, 2)$ e raio $R = \sqrt{10} \approx 3,16$.
Reta $r: x - y = 0$. Equação geral: $x - y + 0 = 0$.
Distância do centro à reta:
$d = \frac{|1(1) - 1(2) + 0|}{\sqrt{1^2 + (-1)^2}}$.
$d = \frac{|1 - 2|}{\sqrt{1 + 1}}$.
$d = \frac{|-1|}{\sqrt{2}} = \frac{1}{\sqrt{2}} = \frac{\sqrt{2}}{2} \approx 0,7$.
Como $d < R$, a reta é secante. Ela corta a circunferência em dois pontos.

**Caso 8: Equação da Elipse**
Centro na origem $(0,0)$. Focos no eixo $x$. Eixo maior igual a $10$. Eixo menor igual a $6$.
Temos $2a = 10$, logo $a = 5$. Temos $2b = 6$, logo $b = 3$.
A relação é $a^2 = b^2 + c^2$.
$25 = 9 + c^2$.
$c^2 = 16$. Logo $c = 4$.
Distância focal é $2c = 8$. Excentricidade $e = \frac{4}{5} = 0,8$.
Equação reduzida: $\frac{x^2}{25} + \frac{y^2}{9} = 1$.

**Caso 9: Equação da Hipérbole**
Centro na origem $(0,0)$. Focos no eixo $y$. Distância focal igual a $26$. Eixo real igual a $10$.
Temos $2c = 26$, logo $c = 13$. Temos $2a = 10$, logo $a = 5$.
Relação: $c^2 = a^2 + b^2$.
$169 = 25 + b^2$.
$b^2 = 144$. Logo $b = 12$.
O eixo real está em $y$, então a parcela positiva é de $y$.
Equação reduzida: $\frac{y^2}{25} - \frac{x^2}{144} = 1$.
Excentricidade $e = \frac{13}{5} = 2,6$.

**Caso 10: Equação da Parábola**
Vértice na origem $V(0,0)$. Foco no eixo $x$ em $F(2,0)$.
O parâmetro é a distância entre o foco e a diretriz.
A distância do vértice ao foco é $\frac{p}{2}$. Logo $\frac{p}{2} = 2$. O parâmetro é $p = 4$.
A diretriz é a reta vertical $x = -2$.
Como o eixo de simetria é horizontal, a equação tem $y$ ao quadrado.
Concavidade para a direita. Equação reduzida: $y^2 = 2px$.
$y^2 = 2(4)x$.
$y^2 = 8x$.

**Caso 11: Baricentro de Triângulo**
Vértices: $A(-2, 4)$, $B(5, -1)$ e $C(3, 6)$.
Cálculo de $x_G$:
$x_G = \frac{-2 + 5 + 3}{3} = \frac{6}{3} = 2$.
Cálculo de $y_G$:
$y_G = \frac{4 - 1 + 6}{3} = \frac{9}{3} = 3$.
O baricentro é $G(2, 3)$.

**Caso 12: Área de Triângulo por Determinante**
Vértices: $A(1, 2)$, $B(4, 5)$ e $C(6, 1)$.
Montamos o determinante $D$ com as coordenadas e coluna de uns.
$D = (1 \cdot 5 \cdot 1) + (2 \cdot 1 \cdot 6) + (1 \cdot 4 \cdot 1) - (1 \cdot 5 \cdot 6) - (1 \cdot 1 \cdot 1) - (2 \cdot 4 \cdot 1)$.
$D = 5 + 12 + 4 - 30 - 1 - 8$.
$D = 21 - 39 = -18$.
Área é $\frac{1}{2}|D|$.
Área = $\frac{1}{2}|-18| = 9$ unidades de área.

## Erros Comuns

| Padrão de Erro | Explicação | Raciocínio Corretivo |
|----------------|------------|----------------------|
| Sinal na Distância | Confundir o sinal ao subtrair coordenadas negativas. | Utilize parênteses. Exemplo: $x_B - (-x_A) = x_B + x_A$. |
| Coeficiente Perpendicular | Inverter apenas o sinal ou apenas a fração. | Aplique a inversão completa: inverta o sinal e inverta a fração. Exemplo: se $m=3$, o perpendicular é $-1/3$. |
| Módulo na Distância | Esquecer o módulo na fórmula da distância entre ponto e reta. | O módulo garante que a distância nunca seja negativa. A distância é um comprimento absoluto. |
| Equação da Circunferência | Esquecer de somar os valores dos quadrados perfeitos do outro lado. | Ao completar o quadrado, o que é somado num membro deve ser somado no outro para manter a igualdade. |
| Equações de Cônicas | Confundir a posição do eixo maior na elipse. | O maior denominador indica a direção do eixo maior. Se estiver sob $x^2$, o eixo é horizontal. |
| Hipérbole e Eixos | Achar que $a$ é sempre maior que $b$ na hipérbole. | Na hipérbole, $a$ não precisa ser maior que $b$. A ordem dos termos (positivo e negativo) define o eixo real. |
| Parâmetro da Parábola | Confundir o parâmetro com a distância do vértice ao foco. | O parâmetro $p$ é a distância total entre foco e diretriz. A distância vértice-foco é metade de $p$. |
| Determinante e Área | Usar o determinante sem dividir por dois para achar a área. | O módulo do determinante dá a área do paralelogramo. O triângulo exige a divisão por dois. |

## Conexões Interdisciplinares

A Geometria Analítica possui aplicação direta na Física. A Cinemática estuda o movimento através de gráficos de posição no tempo. Esses gráficos utilizam equações de retas e parábolas. O coeficiente angular da reta no gráfico posição-tempo equivale à velocidade. O coeficiente angular no gráfico velocidade-tempo equivale à aceleração. 

A Astronomia utiliza as cônicas extensamente. As Leis de Kepler determinam as órbitas dos planetas. Os planetas orbitam o Sol em elipses. O Sol fica num dos focos da elipse. Cometas podem ter órbitas hiperbólicas. Isso indica que eles passarão pelo Sol apenas uma vez e escaparão da atração gravitacional. 

A Engenharia usa a parábola para projetos estruturais. Cabos de pontes suspensas formam parábolas sob carga uniforme. Antenas de satélite possuem formato parabólico. Ondas que incidem paralelamente ao eixo refletem-se exatamente no foco da antena. Isso concentra o sinal. Faróis de carros e lanternas posicionam a lâmpada no foco da parábola. A luz reflete-se formando um feixe paralelo e constante. 

A Computação Gráfica depende inteiramente do plano cartesiano. Imagens tridimensionais são projetadas em telas bidimensionais usando transformações analíticas de coordenadas. A programação de videogames calcula as colisões calculando as distâncias entre pontos e verificando interseções entre curvas, linhas e limites.

## Resumo para Revisão

- A distância entre pontos é a hipotenusa calculada pela variação no eixo $x$ e no eixo $y$.
- O ponto médio e o baricentro usam médias aritméticas puras de coordenadas.
- A equação geral da reta não tem coeficientes a e b nulos simultaneamente.
- O coeficiente angular $m$ mede a inclinação. O coeficiente linear $q$ indica o corte em $y$.
- Retas paralelas têm coeficientes angulares idênticos. Retas perpendiculares multiplicam seus coeficientes resultando em $-1$.
- A equação reduzida da circunferência mostra claramente o centro e o quadrado do raio.
- Circunferência no plano: secante (corta em dois), tangente (toca em um), exterior (não encosta).
- Elipse usa soma de distâncias constantes aos focos. $a^2 = b^2 + c^2$. Excentricidade entre 0 e 1.
- Hipérbole usa diferença de distâncias constantes aos focos. $c^2 = a^2 + b^2$. Excentricidade maior que 1.
- Parábola equilibra distância do foco e da diretriz. Excentricidade igual a 1.
- Cônicas são estudadas usando o método algébrico de completamento de quadrados nas equações completas de segundo grau.

---
## Referências

- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018.
- IEZZI, Gelson. Fundamentos de Matemática Elementar: Geometria Analítica. 7. ed. São Paulo: Atual, 2013.
- DANTE, Luiz Roberto. Matemática: Contexto e Aplicações. 3. ed. São Paulo: Ática, 2017.
- LIMA, Elon Lages. A Matemática do Ensino Médio - Volume 3. 6. ed. Rio de Janeiro: SBM, 2014.
- MACHADO, Antônio dos Santos. Matemática - Temas e Metas. 2. ed. São Paulo: Scipione, 2015.

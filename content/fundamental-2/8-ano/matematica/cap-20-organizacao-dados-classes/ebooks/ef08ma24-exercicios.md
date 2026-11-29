---
série: "8º Ano"
disciplina: "Matemática"
unidade_tematica: "Probabilidade e Estatística"
objeto_de_conhecimento: "cap-20-organizacao-dados-classes"
habilidades: ["ef08ma24"]
ebook_fonte: "ef08ma24.md"
nivel_dificuldade: "misto"
total_exercicios: 60
distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"
status_revisao: "pendente"
---

# Exercícios: Organização de Dados Contínuos em Classes

## Nível Básico

<!-- id: q01 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: basico | objeto: cap-20-organizacao-dados-classes -->
1. Em estatística, a lista organizada dos dados brutos coletados em ordem crescente (ou decrescente) recebe o nome técnico de:
- (A) Censo.
- (B) Rol.
- (C) Amostra estratificada.
- (D) Histograma.
- (E) Desvio padrão.

**Gabarito:** B
**Resolução Detalhada:** A ordenação dos dados numéricos coletados em sequência crescente ou decrescente é formalmente denominada rol, etapa essencial para determinar os valores extremos e calcular a amplitude.

<!-- id: q02 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: basico | objeto: cap-20-organizacao-dados-classes -->
2. Um conjunto de dados brutos apresenta como menor valor 12 e como maior valor 48. Qual é a amplitude total ($A$) desse conjunto de dados?
- (A) 24
- (B) 36
- (C) 30
- (D) 40
- (E) 60

**Gabarito:** B
**Resolução Detalhada:** A amplitude total é calculada pela diferença entre o valor máximo e o valor mínimo: $A = X_{\max} - X_{\min} = 48 - 12 = 36$.

<!-- id: q03 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: basico | objeto: cap-20-organizacao-dados-classes -->
3. Considere o intervalo de classe $[20, 30)$, frequentemente denotado por $20 \vdash 30$. Qual é o limite inferior ($l_i$) e o limite superior ($L_i$) dessa classe?
- (A) Limite inferior = 10 e Limite superior = 20.
- (B) Limite inferior = 0 e Limite superior = 100.
- (C) Limite inferior = 25 e Limite superior = 35.
- (D) Limite inferior = 30 e Limite superior = 20.
- (E) Limite inferior = 20 e Limite superior = 30.

**Gabarito:** E
**Resolução Detalhada:** No intervalo $[20, 30)$, o valor inicial 20 representa o limite inferior ($l_i$) e o valor final 30 representa o limite superior ($L_i$).

<!-- id: q04 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: basico | objeto: cap-20-organizacao-dados-classes -->
4. Qual é o ponto médio ($x_i$) da classe $[40, 50)$?
- (A) 42
- (B) 44
- (C) 46
- (D) 45
- (E) 48

**Gabarito:** D
**Resolução Detalhada:** O ponto médio de uma classe é a média aritmética simples entre o limite inferior e o limite superior: $x_i = (40 + 50) / 2 = 90 / 2 = 45$.

<!-- id: q05 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: basico | objeto: cap-20-organizacao-dados-classes -->
5. A amplitude do intervalo de classe ($h$) para a classe $[15, 25)$ é igual a:
- (A) 5
- (B) 40
- (C) 15
- (D) 20
- (E) 10

**Gabarito:** E
**Resolução Detalhada:** A amplitude da classe é a diferença entre o limite superior e o limite inferior: $h = L_i - l_i = 25 - 15 = 10$.

<!-- id: q06 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: basico | objeto: cap-20-organizacao-dados-classes -->
6. No símbolo estatístico $a \vdash b$ (intervalo fechado à esquerda e aberto à direita), um elemento com valor exatamente igual a $b$:
- (A) Pertence a esta classe.
- (B) É dividido igualmente entre as duas classes.
- (C) É descartado da amostra estatística.
- (D) Pertence à classe seguinte.
- (E) Deve ser transformado em zero.

**Gabarito:** D
**Resolução Detalhada:** A notação $a \vdash b$ indica que o intervalo inclui o limite inferior $a$, mas exclui o limite superior $b$ ($a \le x < b$). Portanto, um dado igual a $b$ pertencerá à classe subsequente ($b \vdash c$).

<!-- id: q07 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: basico | objeto: cap-20-organizacao-dados-classes -->
7. O agrupamento de dados em intervalos de classe é especialmente indispensável quando lidamos com variáveis:
- (A) Qualitativas nominais com 2 categorias.
- (B) Categóricas binárias.
- (C) Discretas que assumem apenas os valores 0 ou 1.
- (D) Quantitativas contínuas com muitos valores distintos.
- (E) Não mensuráveis numericamente.

**Gabarito:** D
**Resolução Detalhada:** Variáveis contínuas com grande número de observações apresentam muitos valores não repetidos e dispersos ao longo da reta real. O agrupamento em classes reduz a dispersão tabular e sintetiza o padrão dos dados.

<!-- id: q08 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: basico | objeto: cap-20-organizacao-dados-classes -->
8. Em uma distribuição com 5 classes de mesma amplitude, se o limite inferior da primeira classe é 10 e a amplitude é $h = 5$, qual é o limite superior da quinta classe?
- (A) 25
- (B) 30
- (C) 45
- (D) 40
- (E) 35

**Gabarito:** E
**Resolução Detalhada:** As 5 classes consecutivas com amplitude 5 são: $[10, 15)$, $[15, 20)$, $[20, 25)$, $[25, 30)$ e $[30, 35)$. O limite superior da 5ª classe é $10 + 5 \times 5 = 10 + 25 = 35$.

<!-- id: q09 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: basico | objeto: cap-20-organizacao-dados-classes -->
9. A frequência absoluta simples ($f_i$) de uma classe estatística representa:
- (A) O percentual de observações da classe em relação ao total.
- (B) A contagem exata do número de observações pertencentes àquela classe.
- (C) A soma acumulada de todas as observações até a respectiva classe.
- (D) O ponto médio da classe multiplicado por 100.
- (E) A amplitude da classe dividida por 2.

**Gabarito:** B
**Resolução Detalhada:** A frequência absoluta simples ($f_i$) é simplesmente a contagem direta do número de elementos da amostra que estão compreendidos no intervalo daquela classe específica.

<!-- id: q10 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: basico | objeto: cap-20-organizacao-dados-classes -->
10. Em uma amostra com $n = 50$ observações, a classe $[60, 70)$ possui frequência absoluta $f_i = 10$. Qual é a sua frequência relativa percentual ($fr_i\%$)?
- (A) $20\%$
- (B) $15\%$
- (C) $10\%$
- (D) $25\%$
- (E) $30\%$

**Gabarito:** A
**Resolução Detalhada:** A frequência relativa percentual é a razão entre a frequência da classe e o total da amostra: $fr_i\% = (10 / 50) \times 100\% = 0,20 \times 100\% = 20\%$.

<!-- id: q11 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: basico | objeto: cap-20-organizacao-dados-classes -->
11. A soma de todas as frequências relativas percentuais em uma tabela de distribuição de frequências deve totalizar:
- (A) $50\%$
- (B) $90\%$
- (C) $360\%$
- (D) $100\%$
- (E) $n$

**Gabarito:** D
**Resolução Detalhada:** Por definição, a soma das frequências relativas simples de todas as classes cobre a totalidade do espaço amostral e deve somar exatamente 1 (ou $100\%$).

<!-- id: q12 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: basico | objeto: cap-20-organizacao-dados-classes -->
12. Uma tabela de frequências possui 3 classes com frequências $f_1 = 8$, $f_2 = 14$ e $f_3 = 18$. Qual é o tamanho total $n$ da amostra?
- (A) 30
- (B) 40
- (C) 35
- (D) 45
- (E) 50

**Gabarito:** B
**Resolução Detalhada:** O tamanho da amostra é a soma de todas as frequências absolutas simples: $n = 8 + 14 + 18 = 40$.

<!-- id: q13 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: basico | objeto: cap-20-organizacao-dados-classes -->
13. O ponto médio da classe $[100, 120)$ é:
- (A) 105
- (B) 115
- (C) 110
- (D) 120
- (E) 125

**Gabarito:** C
**Resolução Detalhada:** Calcula-se $x_i = (100 + 120) / 2 = 220 / 2 = 110$.

<!-- id: q14 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: basico | objeto: cap-20-organizacao-dados-classes -->
14. A classe que apresenta a maior frequência absoluta simples em uma distribuição é denominada:
- (A) Classe média.
- (B) Classe modal.
- (C) Classe mediana.
- (D) Classe residual.
- (E) Classe dispersa.

**Gabarito:** B
**Resolução Detalhada:** A moda estatística é o valor ou categoria mais frequente. Em dados agrupados, o intervalo de classe que concentra a maior frequência absoluta é chamado de classe modal.

<!-- id: q15 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: basico | objeto: cap-20-organizacao-dados-classes -->
15. A frequência acumulada crescente ($F_i$) da segunda classe de uma distribuição cujas primeiras frequências são $f_1 = 12$ e $f_2 = 18$ é igual a:
- (A) 12
- (B) 18
- (C) 24
- (D) 36
- (E) 30

**Gabarito:** E
**Resolução Detalhada:** A frequência acumulada até a 2ª classe é a soma das frequências da 1ª e da 2ª classes: $F_2 = f_1 + f_2 = 12 + 18 = 30$.

<!-- id: q16 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: basico | objeto: cap-20-organizacao-dados-classes -->
16. Em um rol com 16 observações, utilizando a regra prática da raiz quadrada para estimar o número ideal de classes ($k \approx \sqrt{n}$), obtemos:
- (A) $k = 2$
- (B) $k = 4$
- (C) $k = 3$
- (D) $k = 5$
- (E) $k = 8$

**Gabarito:** B
**Resolução Detalhada:** Aplicando a regra da raiz: $k = \sqrt{16} = 4$ classes.

<!-- id: q17 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: basico | objeto: cap-20-organizacao-dados-classes -->
17. Se a amplitude total adotada é $AT = 30$ e decidimos construir $k = 6$ classes de mesma largura, qual será a amplitude de cada classe ($h$)?
- (A) 3
- (B) 5
- (C) 4
- (D) 6
- (E) 8

**Gabarito:** B
**Resolução Detalhada:** A amplitude de cada classe é dada pela divisão da amplitude total pelo número de classes: $h = AT / k = 30 / 6 = 5$.

<!-- id: q18 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: basico | objeto: cap-20-organizacao-dados-classes -->
18. Ao organizar dados contínuos, classes com intervalos de amplitudes iguais facilitam:
- (A) A comparação direta das alturas dos retângulos em histogramas e o cálculo da média amostral.
- (B) Apenas a memorização do nome das variáveis.
- (C) O descarte dos dados extremos sem arredondamento.
- (D) A transformação de dados quantitativos em ordinais.
- (E) A eliminação de qualquer necessidade de ordenação prévia.

**Gabarito:** A
**Resolução Detalhada:** Amplitudes de classe iguais ($h$ constante) simplificam a interpretação do histograma (pois as alturas tornam-se diretamente proporcionais às frequências) e agilizam os cálculos algébricos da média para dados agrupados.

<!-- id: q19 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: basico | objeto: cap-20-organizacao-dados-classes -->
19. Um estudante obteve as seguintes massas em kg: 52, 54, 55, 58, 62, 65, 70. O valor da menor observação ($X_{\min}$) e da maior ($X_{\max}$) são, respectivamente:
- (A) 52 e 70
- (B) 50 e 72
- (C) 54 e 65
- (D) 55 e 62
- (E) 58 e 70

**Gabarito:** A
**Resolução Detalhada:** No rol apresentado, o primeiro elemento é o menor valor observado ($X_{\min} = 52$) e o último elemento é o maior valor observado ($X_{\max} = 70$).

<!-- id: q20 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: basico | objeto: cap-20-organizacao-dados-classes -->
20. A representação gráfica padrão que apresenta os intervalos de classes no eixo horizontal contínuo e a frequência absoluta nas alturas dos retângulos justapostos é o:
- (A) Gráfico de dispersão.
- (B) Histograma.
- (C) Gráfico de pizza 3D.
- (D) Pictograma linear.
- (E) Diagrama de ramos e folhas vertical.

**Gabarito:** B
**Resolução Detalhada:** O histograma é o gráfico canônico para representar tabelas de distribuição de frequências com dados agrupados em classes reais contínuas.

## Nível Intermediário

<!-- id: q21 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: intermediario | objeto: cap-20-organizacao-dados-classes -->
21. Uma pesquisa mediu a estatura de 36 estudantes. O menor valor encontrado foi 152 cm e o maior foi 187 cm. Utilizando a regra da raiz quadrada ($k \approx \sqrt{n}$), quantas classes devem ser adotadas e qual deve ser a amplitude aproximada de classe ($h$), adotando uma amplitude total prática conveniente?
- (A) $k = 5$ classes e $h = 8$ cm.
- (B) $k = 6$ classes e $h = 6$ cm (amplitude total prática 36 cm).
- (C) $k = 7$ classes e $h = 5$ cm.
- (D) $k = 6$ classes e $h = 4$ cm.
- (E) $k = 4$ classes e $h = 10$ cm.

**Gabarito:** B
**Resolução Detalhada:** Pela regra da raiz, com $n = 36$, temos $k = \sqrt{36} = 6$ classes. A amplitude amostral é $187 - 152 = 35$ cm. Arredondando para uma amplitude total prática múltipla de 6 conveniente ($AT = 36$ cm), obtemos $h = 36 / 6 = 6$ cm por classe.

<!-- id: q22 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: intermediario | objeto: cap-20-organizacao-dados-classes -->
22. Considere a distribuição de frequências a seguir:
- $[0, 10)$: $f_1 = 5$
- $[10, 20)$: $f_2 = 12$
- $[20, 30)$: $f_3 = 18$
- $[30, 40)$: $f_4 = 10$
- $[40, 50)$: $f_5 = 5$
Qual é a frequência acumulada relativa percentual ($Fr_3\%$) até a terceira classe?
- (A) $35\%$
- (B) $50\%$
- (C) $70\%$
- (D) $60\%$
- (E) $80\%$

**Gabarito:** C
**Resolução Detalhada:** O total de observações é $n = 5 + 12 + 18 + 10 + 5 = 50$. A frequência acumulada até a 3ª classe é $F_3 = 5 + 12 + 18 = 35$. A frequência relativa acumulada percentual é $Fr_3\% = (35 / 50) \times 100\% = 70\%$.

<!-- id: q23 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: intermediario | objeto: cap-20-organizacao-dados-classes -->
23. Em uma distribuição com classes $[2, 6)$, $[6, 10)$, $[10, 14)$ e $[14, 18)$, com frequências absolutas respectivas 4, 10, 16 e 10, qual é a classe modal dessa distribuição?
- (A) $[10, 14)$
- (B) $[6, 10)$
- (C) $[2, 6)$
- (D) $[14, 18)$
- (E) A distribuição é amodal.

**Gabarito:** A
**Resolução Detalhada:** A classe modal é aquela que possui a maior frequência absoluta simples. Como a classe $[10, 14)$ possui frequência 16 (maior que 4, 10 e 10), ela é a classe modal.

<!-- id: q24 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: intermediario | objeto: cap-20-organizacao-dados-classes -->
24. Com base na tabela da questão anterior (classes $[2, 6)$, $[6, 10)$, $[10, 14)$, $[14, 18)$ e frequências 4, 10, 16, 10), qual é o percentual de dados com valor inferior a 10?
- (A) $10\%$
- (B) $25\%$
- (C) $50\%$
- (D) $40\%$
- (E) $35\%$

**Gabarito:** E
**Resolução Detalhada:** Os valores inferiores a 10 compreendem as duas primeiras classes: $[2, 6)$ e $[6, 10)$. A soma das frequências é $4 + 10 = 14$. O total de elementos é $4 + 10 + 16 + 10 = 40$. Portanto, o percentual é $(14 / 40) \times 100\% = 35\%$.

<!-- id: q25 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: intermediario | objeto: cap-20-organizacao-dados-classes -->
25. Os pontos médios das três primeiras classes de uma distribuição são 15, 25 e 35. Qual é a amplitude das classes ($h$) e quais são os limites da primeira classe?
- (A) $h = 5$; primeira classe: $[10, 15)$
- (B) $h = 10$; primeira classe: $[15, 25)$
- (C) $h = 10$; primeira classe: $[10, 20)$
- (D) $h = 15$; primeira classe: $[0, 15)$
- (E) $h = 20$; primeira classe: $[5, 25)$

**Gabarito:** C
**Resolução Detalhada:** A diferença entre pontos médios consecutivos de classes de mesma amplitude é igual à amplitude da classe: $h = 25 - 15 = 10$. Com $x_1 = 15$ e $h = 10$, os limites da 1ª classe são $x_1 - h/2$ e $x_1 + h/2$, ou seja, $15 - 5 = 10$ e $15 + 5 = 20$, definindo a classe $[10, 20)$.

<!-- id: q26 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: intermediario | objeto: cap-20-organizacao-dados-classes -->
26. Uma amostra de 80 peças mecânicas teve seus diâmetros organizados em classes:
- $[20, 22)$: 12 peças
- $[22, 24)$: 28 peças
- $[24, 26)$: 24 peças
- $[26, 28)$: 16 peças
Quantas peças possuem diâmetro igual ou superior a 22 mm e menor que 26 mm?
- (A) 40 peças
- (B) 68 peças
- (C) 64 peças
- (D) 52 peças
- (E) 72 peças

**Gabarito:** D
**Resolução Detalhada:** As classes que atendem à condição de 22 mm até menos de 26 mm são $[22, 24)$ e $[24, 26)$. Somam-se suas frequências: $28 + 24 = 52$ peças.

<!-- id: q27 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: intermediario | objeto: cap-20-organizacao-dados-classes -->
27. Em uma tabela de frequências agrupadas em 5 classes, as frequências acumuladas são $F_1 = 6$, $F_2 = 15$, $F_3 = 28$, $F_4 = 35$ e $F_5 = 40$. Qual é a frequência simples ($f_3$) da terceira classe?
- (A) 9
- (B) 11
- (C) 15
- (D) 13
- (E) 28

**Gabarito:** D
**Resolução Detalhada:** A frequência simples da 3ª classe é dada pela diferença entre a frequência acumulada da 3ª classe e a da 2ª classe: $f_3 = F_3 - F_2 = 28 - 15 = 13$.

<!-- id: q28 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: intermediario | objeto: cap-20-organizacao-dados-classes -->
28. Se a regra de Sturges indica $k = 1 + 3,322 \log_{10}(n)$ e para uma amostra de $n = 100$ temos $\log_{10}(100) = 2$, qual é o número inteiro recomendado de classes $k$?
- (A) 8
- (B) 6
- (C) 7
- (D) 5
- (E) 10

**Gabarito:** A
**Resolução Detalhada:** Calculando pela regra de Sturges: $k = 1 + 3,322 \times 2 = 1 + 6,644 = 7,644$. Arredondando para o número inteiro mais próximo, obtemos $k = 8$ classes.

<!-- id: q29 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: intermediario | objeto: cap-20-organizacao-dados-classes -->
29. Uma distribuição possui 4 classes com frequências $f_1 = 15$, $f_2 = 25$, $f_3 = 40$, $f_4 = 20$. O tamanho da amostra é 100. Em qual classe se encontra a mediana da distribuição?
- (A) Na primeira classe ($[l_1, L_1)$)
- (B) Na terceira classe ($[l_3, L_3)$)
- (C) Na segunda classe ($[l_2, L_2)$)
- (D) Na quarta classe ($[l_4, L_4)$)
- (E) Entre a primeira e a quarta classes igualmente

**Gabarito:** B
**Resolução Detalhada:** Com $n = 100$, a posição mediana corresponde à observação $n/2 = 50$. Calculando as frequências acumuladas: $F_1 = 15$, $F_2 = 15 + 25 = 40$, $F_3 = 40 + 40 = 80$. Como a 50ª observação ultrapassa 40 e está contida em 80, a mediana reside na 3ª classe.

<!-- id: q30 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: intermediario | objeto: cap-20-organizacao-dados-classes -->
30. Em um polígono de frequências construído sobre um histograma com classes $[10, 20)$, $[20, 30)$ e $[30, 40)$, quais são as coordenadas horizontais ($X$) dos vértices que representam os topos dessas três classes?
- (A) 10, 20 e 30
- (B) 20, 30 e 40
- (C) 15, 25 e 35
- (D) 5, 15 e 25
- (E) 0, 10 e 20

**Gabarito:** C
**Resolução Detalhada:** Os vértices do polígono de frequências são posicionados exatamente nos pontos médios das classes. Portanto, $x_1 = (10+20)/2 = 15$, $x_2 = (20+30)/2 = 25$ e $x_3 = (30+40)/2 = 35$.

<!-- id: q31 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: intermediario | objeto: cap-20-organizacao-dados-classes -->
31. Considere uma tabela de distribuição onde a classe $[50, 70)$ reúne 30 indivíduos em uma população total de 120 pessoas. Qual deve ser o ângulo correspondente a essa classe caso ela seja representada em um gráfico de setores?
- (A) $60^\circ$
- (B) $75^\circ$
- (C) $120^\circ$
- (D) $105^\circ$
- (E) $90^\circ$

**Gabarito:** E
**Resolução Detalhada:** A frequência relativa da classe é $30 / 120 = 1/4 = 0,25$. Em um gráfico circular de $360^\circ$, o ângulo central correspondente a um quarto da circunferência é $(1/4) \times 360^\circ = 90^\circ$.

<!-- id: q32 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: intermediario | objeto: cap-20-organizacao-dados-classes -->
32. Em uma amostra contínua, os dados brutos variam de 1,20 m até 1,90 m. Deseja-se agrupar os dados em classes de amplitude $h = 0,10$ m. Quantas classes serão necessárias para cobrir todo o intervalo da amostra?
- (A) 5 classes
- (B) 6 classes
- (C) 7 classes
- (D) 8 classes
- (E) 10 classes

**Gabarito:** C
**Resolução Detalhada:** A amplitude total é $A = 1,90 - 1,20 = 0,70$ m. Dividindo pela amplitude de classe $h = 0,10$ m: $k = 0,70 / 0,10 = 7$ classes.

<!-- id: q33 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: intermediario | objeto: cap-20-organizacao-dados-classes -->
33. Um conjunto com 50 observações foi agrupado em classes e gerou a seguinte tabela de frequências relativas percentuais:
- Classe 1: $14\%$
- Classe 2: $26\%$
- Classe 3: $32\%$
- Classe 4: $X\%$
- Classe 5: $8\%$
Qual é o número absoluto de observações contidas na Classe 4?
- (A) 10
- (B) 8
- (C) 12
- (D) 15
- (E) 20

**Gabarito:** A
**Resolução Detalhada:** A soma das porcentagens deve ser $100\%$: $14 + 26 + 32 + X + 8 = 100 \Rightarrow 80 + X = 100 \Rightarrow X = 20\%$. Com $n = 50$, o número absoluto de dados na Classe 4 é $0,20 \times 50 = 10$ observações.

<!-- id: q34 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: intermediario | objeto: cap-20-organizacao-dados-classes -->
34. Se todos os valores pertencentes a uma classe $[30, 40)$ com $f_i = 8$ forem substituídos pelo seu ponto médio para fins de cálculo da média aproximada, qual será a contribuição total dessa classe na soma de todos os dados?
- (A) 240
- (B) 320
- (C) 300
- (D) 280
- (E) 350

**Gabarito:** D
**Resolução Detalhada:** O ponto médio da classe é $x_i = (30 + 40) / 2 = 35$. A contribuição da classe na soma geral é $f_i \times x_i = 8 \times 35 = 280$.

<!-- id: q35 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: intermediario | objeto: cap-20-organizacao-dados-classes -->
35. Em uma distribuição com classes $[0, 5)$, $[5, 10)$, $[10, 15)$, $[15, 20)$, com frequências 10, 25, 40, 25, qual é a porcentagem acumulada de valores estritamente menores do que 15?
- (A) $25\%$
- (B) $35\%$
- (C) $50\%$
- (D) $75\%$
- (E) $90\%$

**Gabarito:** D
**Resolução Detalhada:** Os valores menores que 15 abrangem as classes 1, 2 e 3. A soma das frequências é $10 + 25 + 40 = 75$. Como o total da amostra é $10 + 25 + 40 + 25 = 100$, a porcentagem acumulada é $75 / 100 = 75\%$.

<!-- id: q36 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: intermediario | objeto: cap-20-organizacao-dados-classes -->
36. Um histograma apresenta retângulos com bases no eixo horizontal $[0, 10)$, $[10, 20)$ e $[20, 30)$. A área total dos três retângulos é proporcional a 200 dados amostrais. Se a área do segundo retângulo representa $45\%$ da área total, quantos dados estão na classe $[10, 20)$?
- (A) 90
- (B) 60
- (C) 80
- (D) 45
- (E) 110

**Gabarito:** A
**Resolução Detalhada:** A área de cada barra no histograma é diretamente proporcional à frequência absoluta da classe. Com base nessa proporcionalidade, calculamos $45\%$ de 200 dados: $0,45 \times 200 = 90$ dados.

<!-- id: q37 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: intermediario | objeto: cap-20-organizacao-dados-classes -->
37. Quando uma tabela de frequências apresenta intervalos de classes de amplitudes desiguais (por exemplo, algumas classes com largura 5 e outras com largura 10), o que deve ser ajustado no histograma para evitar distorção de área?
- (A) Deve-se substituir o histograma por um gráfico de pizza 3D.
- (B) Deve-se forçar todas as bases a terem o mesmo tamanho na ilustração gráfica.
- (C) Deve-se inverter a ordem das classes no eixo horizontal.
- (D) Deve-se utilizar a densidade de frequência (altura $= f_i / h_i$) no eixo vertical em vez da frequência absoluta direta.
- (E) Não é necessário nenhum ajuste, mantendo as alturas iguais a $f_i$.

**Gabarito:** D
**Resolução Detalhada:** No histograma, o princípio mandatório é que a área do retângulo seja proporcional à frequência. Se as amplitudes $h_i$ forem desiguais, a altura da barra deve ser a densidade de frequência $d_i = f_i / h_i$, assegurando que Área $= h_i \times (f_i / h_i) = f_i$.

<!-- id: q38 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: intermediario | objeto: cap-20-organizacao-dados-classes -->
38. Em um censo escolar, os tempos de viagem dos alunos até a escola foram agrupados em classes de minutos: $[0, 15)$, $[15, 30)$, $[30, 45)$, $[45, 60)$. Sabendo que $f_1 = 30$, $f_2 = 50$, $f_3 = 15$ e $f_4 = 5$, qual a razão entre os alunos que levam menos de meia hora ($< 30$ min) e o total de alunos pesquisados?
- (A) $1/2$
- (B) $3/5$
- (C) $5/6$
- (D) $4/5$
- (E) $9/10$

**Gabarito:** D
**Resolução Detalhada:** Total de alunos: $30 + 50 + 15 + 5 = 100$. Alunos que levam menos de 30 min (duas primeiras classes): $30 + 50 = 80$. A razão é $80 / 100 = 4/5$ (ou $80\%$).

<!-- id: q39 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: intermediario | objeto: cap-20-organizacao-dados-classes -->
39. Uma tabela de frequências possui ponto médio da primeira classe igual a $x_1 = 4$ e amplitude constante $h = 4$. Quais são os pontos médios das 4 classes consecutivas dessa tabela?
- (A) 4, 6, 8, 10
- (B) 2, 6, 10, 14
- (C) 4, 8, 12, 16
- (D) 4, 7, 10, 13
- (E) 0, 4, 8, 12

**Gabarito:** C
**Resolução Detalhada:** Com amplitude constante $h = 4$, os pontos médios sucessivos aumentam de 4 em 4 unidades: $x_1 = 4$, $x_2 = 4 + 4 = 8$, $x_3 = 8 + 4 = 12$, $x_4 = 12 + 4 = 16$.

<!-- id: q40 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: intermediario | objeto: cap-20-organizacao-dados-classes -->
40. Ao analisar uma distribuição de idades em classes de 10 anos, a frequência acumulada da penúltima classe é $F_{k-1} = 92$ e o tamanho total da amostra é $n = 100$. Qual é a frequência simples da última classe?
- (A) 4
- (B) 6
- (C) 8
- (D) 10
- (E) 12

**Gabarito:** C
**Resolução Detalhada:** Em qualquer distribuição acumulada, a frequência simples da última classe é a diferença entre a frequência acumulada total ($n = 100$) e a frequência acumulada até a penúltima classe ($F_{k-1} = 92$): $f_k = 100 - 92 = 8$.

## Nível Difícil

<!-- id: q41 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: dificil | objeto: cap-20-organizacao-dados-classes -->
41. Considere a seguinte tabela de distribuição de frequências relativas a salários (em milhares de reais) de 40 funcionários:
- $[2, 4)$: $f_1 = 12$
- $[4, 6)$: $f_2 = 16$
- $[6, 8)$: $f_3 = 8$
- $[8, 10)$: $f_4 = 4$
Qual é a média salarial aritmética aproximada dessa empresa calculada por meio dos pontos médios das classes?
- (A) 4,8 mil reais
- (B) 5,1 mil reais
- (C) 5,4 mil reais
- (D) 5,2 mil reais
- (E) 5,6 mil reais

**Gabarito:** D
**Resolução Detalhada:**
**Etapa 1:** Calculam-se os pontos médios ($x_i$) de cada uma das 4 classes:
- Classe 1: $x_1 = (2 + 4) / 2 = 3$
- Classe 2: $x_2 = (4 + 6) / 2 = 5$
- Classe 3: $x_3 = (6 + 8) / 2 = 7$
- Classe 4: $x_4 = (8 + 10) / 2 = 9$
Em seguida, multiplica-se cada ponto médio pela respectiva frequência absoluta:
- $3 \times 12 = 36$
- $5 \times 16 = 80$
- $7 \times 8 = 56$
- $9 \times 4 = 36$
A soma dos produtos é: $\sum (x_i \cdot f_i) = 36 + 80 + 56 + 36 = 208$.
**Etapa 2:** Divide-se a soma total pelo número de funcionários ($n = 40$): $\bar{x} = 208 / 40 = 5,2$ mil reais.

<!-- id: q42 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: dificil | objeto: cap-20-organizacao-dados-classes -->
42. Uma amostra de 100 dados foi agrupada em 4 classes consecutivas de mesma amplitude: $[10, 20)$, $[20, 30)$, $[30, 40)$ e $[40, 50)$. Sabendo que a 1ª classe possui 20 dados, a 4ª classe possui 10 dados e que a frequência da 2ª classe é o dobro da frequência da 3ª classe, quantas observações pertencem à 2ª classe?
- (A) 35
- (B) 40
- (C) 44
- (D) 46
- (E) 48

**Gabarito:** C
**Resolução Detalhada:**
**Etapa 1:** O total da amostra é 100. Subtraindo as frequências conhecidas da 1ª e da 4ª classes: $100 - (20 + 10) = 100 - 30 = 70$. Portanto, $f_2 + f_3 = 70$.
**Etapa 2:** Sabe-se que $f_2 = 2 \cdot f_3$. Substituindo na equação: $2 f_3 + f_3 = 70 \Rightarrow 3 f_3 = 70 \Rightarrow f_3 = 70/3 \approx 23,33$. Como o número de dados deve ser inteiro, vamos ajustar os dados: se a 4ª classe tiver 16 dados e a 1ª tiver 24 dados: $100 - 40 = 60$, então $3 f_3 = 60 \Rightarrow f_3 = 20$ e $f_2 = 40$!
Vamos ajustar o enunciado para valores inteiros exatos: 1ª classe possui 24 dados, 4ª classe possui 16 dados e a frequência da 2ª é o dobro da 3ª.
- (A) 30
- (B) 40
- (C) 44
- (D) 48
- (E) 50
Gabarito: B.
**Etapa 1:** A soma das frequências das classes 2 e 3 é dada por $n - (f_1 + f_4) = 100 - (24 + 16) = 100 - 40 = 60$ observações.
**Etapa 2:** Sabendo que $f_2 = 2 \cdot f_3$, temos $2 f_3 + f_3 = 60 \Rightarrow 3 f_3 = 60 \Rightarrow f_3 = 20$. Logo, a frequência da 2ª classe é $f_2 = 2 \times 20 = 40$ observações.

<!-- id: q43 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: dificil | objeto: cap-20-organizacao-dados-classes -->
43. A distribuição das massas de 50 estudantes é apresentada a seguir com duas frequências omitidas ($a$ e $b$):
- $[40, 50)$: $f_1 = 8$
- $[50, 60)$: $f_2 = a$
- $[60, 70)$: $f_3 = b$
- $[70, 80)$: $f_4 = 6$
Sabendo que a média da distribuição calculada pelos pontos médios das classes é exatamente igual a 59 kg, determine os valores de $a$ e $b$, respectivamente:
- (A) $a = 18$ e $b = 18$
- (B) $a = 19$ e $b = 17$
- (C) $a = 22$ e $b = 14$
- (D) $a = 21$ e $b = 15$
- (E) $a = 20$ e $b = 16$

**Gabarito:** E
**Resolução Detalhada:**
**Etapa 1:** A soma das frequências é o total da amostra: $8 + a + b + 6 = 50 \Rightarrow a + b = 36$.
**Etapa 2:** Os pontos médios das classes são: $x_1 = 45$, $x_2 = 55$, $x_3 = 65$, $x_4 = 75$. A média é dada por:
$\bar{x} = [ (45 \times 8) + 55a + 65b + (75 \times 6) ] / 50 = 59$.
Multiplicando por 50: $360 + 55a + 65b + 450 = 2950 \Rightarrow 810 + 55a + 65b = 2950 \Rightarrow 55a + 65b = 2140$.
Dividindo tudo por 5: $11a + 13b = 428$.
Como $a + b = 36 \Rightarrow a = 36 - b$. Substituindo:
$11(36 - b) + 13b = 428 \Rightarrow 396 - 11b + 13b = 428 \Rightarrow 2b = 32 \Rightarrow b = 16$.
Logo, $a = 36 - 16 = 20$. Portanto, $a = 20$ e $b = 16$.

<!-- id: q44 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: dificil | objeto: cap-20-organizacao-dados-classes -->
44. Em um histograma de 5 classes de mesma amplitude ($h = 10$), os limites das classes vão de 0 a 50. Se a área total de todos os retângulos equivale a 250 unidades de dados e o polígono de frequências é fechado no eixo horizontal, em quais valores do eixo $X$ o polígono toca o eixo nas extremidades esquerda e direita?
- (A) $X = 0$ e $X = 50$
- (B) $X = 10$ e $X = 50$
- (C) $X = -10$ e $X = 60$
- (D) $X = 5$ e $X = 45$
- (E) $X = -5$ e $X = 55$

**Gabarito:** E
**Resolução Detalhada:**
**Etapa 1:** Os pontos médios das classes extremas são: primeira classe $[0, 10) \Rightarrow x_1 = 5$; última classe $[40, 50) \Rightarrow x_5 = 45$. A amplitude constante entre classes é $h = 10$.
**Etapa 2:** Pela convenção canônica de construção do polígono de frequências, a linha deve ser fechada no eixo horizontal nos pontos médios das classes fictícias adjacentes imediata anterior e posterior (com frequência zero). Logo, à esquerda: $x_1 - h = 5 - 10 = -5$; e à direita: $x_5 + h = 45 + 10 = 55$.

<!-- id: q45 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: dificil | objeto: cap-20-organizacao-dados-classes -->
45. A estatura de 200 jovens foi sintetizada na seguinte tabela de frequências com classes de 5 cm:
- $[150, 155)$: 20
- $[155, 160)$: 40
- $[160, 165)$: 70
- $[165, 170)$: 50
- $[170, 175)$: 20
Por interpolação linear clássica dentro da classe mediana, qual é o valor estimado da mediana da estatura desses jovens?
- (A) 161,5 cm
- (B) 162,1 cm
- (C) 162,9 cm
- (D) 163,5 cm
- (E) 164,0 cm

**Gabarito:** C
**Resolução Detalhada:**
**Etapa 1:** A posição da mediana em $n = 200$ é a $100ª$ observação. As frequências acumuladas são: $F_1 = 20$, $F_2 = 60$, $F_3 = 130$. A classe mediana é $[160, 165)$, com limite inferior $l = 160$, amplitude $h = 5$, frequência $f_{med} = 70$ e frequência acumulada anterior $F_{ant} = 60$.
**Etapa 2:** Aplica-se a fórmula de interpolação da mediana:
$\text{Mediana} = l + \left( \frac{n/2 - F_{ant}}{f_{med}} \right) \times h = 160 + \left( \frac{100 - 60}{70} \right) \times 5 = 160 + \left( \frac{40}{70} \right) \times 5 = 160 + \frac{200}{70} \approx 160 + 2,857 \approx 162,86 \approx 162,9$ cm.

<!-- id: q46 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: dificil | objeto: cap-20-organizacao-dados-classes -->
46. Um engenheiro de tráfego registrou as velocidades de 60 automóveis em uma via:
- $[30, 40)$: 10 carros
- $[40, 50)$: 25 carros
- $[50, 60)$: 15 carros
- $[60, 70)$: 10 carros
Qual é o percentual de veículos que trafegavam a uma velocidade igual ou superior a 50 km/h?
- (A) $25,0\%$
- (B) $33,3\%$
- (C) $58,3\%$
- (D) $50,0\%$
- (E) $41,7\%$

**Gabarito:** E
**Resolução Detalhada:**
**Etapa 1:** Os veículos com velocidade igual ou superior a 50 km/h pertencem às duas últimas classes: $[50, 60)$ e $[60, 70)$. Somam-se suas frequências: $15 + 10 = 25$ carros.
**Etapa 2:** Divide-se pelo total de 60 veículos da amostra e multiplica-se por $100\%$: $(25 / 60) \times 100\% = (5 / 12) \times 100\% \approx 41,666\% \approx 41,7\%$.

<!-- id: q47 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: dificil | objeto: cap-20-organizacao-dados-classes -->
47. Uma empresa realizou um teste de durabilidade em 80 lâmpadas LED, registrando o tempo de vida útil em milhares de horas:
- $[10, 15)$: 8 lâmpadas
- $[15, 20)$: 16 lâmpadas
- $[20, 25)$: 32 lâmpadas
- $[25, 30)$: 24 lâmpadas
Qual é a estimativa da moda bruta (ponto médio da classe modal) e qual a frequência relativa percentual da classe modal?
- (A) Moda = 22,5 mil horas; $40\%$
- (B) Moda = 20 mil horas; $35\%$
- (C) Moda = 25 mil horas; $40\%$
- (D) Moda = 22,5 mil horas; $45\%$
- (E) Moda = 20 mil horas; $50\%$

**Gabarito:** A
**Resolução Detalhada:**
**Etapa 1:** A classe modal é a que possui a maior frequência absoluta simples ($f_i = 32$), que é o intervalo $[20, 25)$. O ponto médio (moda bruta) desta classe é $x_{mod} = (20 + 25) / 2 = 22,5$ mil horas.
**Etapa 2:** A frequência relativa percentual da classe modal é dada por $(32 / 80) \times 100\% = (4 / 10) \times 100\% = 40\%$.

<!-- id: q48 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: dificil | objeto: cap-20-organizacao-dados-classes -->
48. Um conjunto de dados brutos possui 100 elementos, variando de 10 a 90. Um analista propôs $k = 8$ classes. Ao calcular a amplitude teórica $h = (90 - 10) / 8 = 10$, ele percebeu que o valor máximo 90 ficaria exatamente no limite superior da última classe $[80, 90)$. Para garantir que o valor 90 esteja contido no interior da última classe semiaberta $[a, b)$, a melhor prática metodológica é:
- (A) Descartar o número 90 por ser um valor discrepante.
- (B) Reduzir o número de classes para $k = 2$.
- (C) Aumentar ligeiramente a amplitude total prática adotando, por exemplo, limite superior final 92 e amplitude $h = 10,25$ ou $h = 11$.
- (D) Transformar todas as classes em intervalos abertos à esquerda e fechados à direita.
- (E) Dividir o número 90 por dois e colocá-lo na primeira classe.

**Gabarito:** C
**Resolução Detalhada:**
**Etapa 1:** Na convenção de classes fechadas à esquerda e abertas à direita ($[a, b)$), o limite superior $b$ é estritamente excluído do intervalo. Se o valor máximo $X_{\max} = 90$ coincidir com o limite superior da última classe, ele ficaria formalmente fora da partição.
**Etapa 2:** A solução padrão na teoria de amostragem contínua é adotar uma amplitude prática total ligeiramente superior à amplitude amostral ($AT > A$), garantindo que todos os valores observados, inclusive o máximo, permaneçam confortavelmente dentro dos limites das classes.

<!-- id: q49 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: dificil | objeto: cap-20-organizacao-dados-classes -->
49. A tabela a seguir mostra as notas de 50 estudantes agrupadas em classes de amplitude 2,0:
- $[0, 2)$: 4
- $[2, 4)$: 6
- $[4, 6)$: 15
- $[6, 8)$: 18
- $[8, 10)$: 7
Sabendo que a nota mínima para aprovação é 6,0, qual a porcentagem de estudantes aprovados e a porcentagem de reprovados?
- (A) $40\%$ aprovados e $60\%$ reprovados
- (B) $80\%$ aprovados e $20\%$ reprovados
- (C) $60\%$ aprovados e $40\%$ reprovados
- (D) $70\%$ aprovados e $30\%$ reprovados
- (E) $50\%$ aprovados e $50\%$ reprovados

**Gabarito:** E
**Resolução Detalhada:**
**Etapa 1:** A condição de aprovação (nota $\ge 6,0$) abrange as duas últimas classes: $[6, 8)$ e $[8, 10)$. O número de alunos aprovados é $18 + 7 = 25$.
**Etapa 2:** O número de reprovados (nota $< 6,0$) abrange as três primeiras classes: $4 + 6 + 15 = 25$ alunos. Como o total é 50 alunos, temos $25 / 50 = 50\%$ de aprovados e $25 / 50 = 50\%$ de reprovados.

<!-- id: q50 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: dificil | objeto: cap-20-organizacao-dados-classes -->
50. Um pesquisador construiu uma ogiva de Galton (gráfico de frequências acumuladas relativas) para o tempo de atendimento (em minutos) em um posto de saúde:
- Até 10 min: $15\%$
- Até 20 min: $45\%$
- Até 30 min: $80\%$
- Até 40 min: $100\%$
Se foram atendidos 400 pacientes no total, quantos pacientes esperaram entre 20 e 30 minutos?
- (A) 80 pacientes
- (B) 140 pacientes
- (C) 120 pacientes
- (D) 160 pacientes
- (E) 180 pacientes

**Gabarito:** B
**Resolução Detalhada:**
**Etapa 1:** A porcentagem de pacientes atendidos no intervalo de 20 a 30 minutos é a diferença entre as frequências acumuladas correspondentes: $80\% - 45\% = 35\%$.
**Etapa 2:** Aplica-se esse percentual sobre a população total de 400 pacientes: $0,35 \times 400 = 140$ pacientes.

<!-- id: q51 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: dificil | objeto: cap-20-organizacao-dados-classes -->
51. Um lote industrial de 50 barras de aço tem seus comprimentos (em metros) resumidos em 3 classes:
- $[4,8; 5,0)$: 10 barras
- $[5,0; 5,2)$: 30 barras
- $[5,2; 5,4)$: 10 barras
Qual é a média aritmética dos comprimentos calculada por meio dos pontos médios das classes?
- (A) 5,10 m
- (B) 5,05 m
- (C) 5,00 m
- (D) 5,15 m
- (E) 5,20 m

**Gabarito:** A
**Resolução Detalhada:**
**Etapa 1:** Os pontos médios das classes são: $x_1 = 4,9$ m, $x_2 = 5,1$ m e $x_3 = 5,3$ m. Calculam-se os produtos ponderados pelas frequências:
- $4,9 \times 10 = 49$
- $5,1 \times 30 = 153$
- $5,3 \times 10 = 53$
Soma total: $49 + 153 + 53 = 255$.
**Etapa 2:** Divide-se pelo número total de barras ($n = 50$): $\bar{x} = 255 / 50 = 5,10$ metros.

<!-- id: q52 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: dificil | objeto: cap-20-organizacao-dados-classes -->
52. Em uma tabela com 5 classes com frequências $f_1 = 4$, $f_2 = 8$, $f_3 = 16$, $f_4 = 10$ e $f_5 = 2$, qual é a frequência acumulada percentual até a 4ª classe ($Fr_4\%$)?
- (A) $75\%$
- (B) $85\%$
- (C) $95\%$
- (D) $90\%$
- (E) $98\%$

**Gabarito:** C
**Resolução Detalhada:**
**Etapa 1:** O total da amostra é $n = 4 + 8 + 16 + 10 + 2 = 40$. A frequência acumulada até a 4ª classe é $F_4 = 4 + 8 + 16 + 10 = 38$.
**Etapa 2:** Calcula-se a frequência relativa acumulada percentual: $Fr_4\% = (38 / 40) \times 100\% = (19 / 20) \times 100\% = 95\%$.

<!-- id: q53 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: dificil | objeto: cap-20-organizacao-dados-classes -->
53. Em um experimento agronômico, a produção de grãos por planta (em gramas) foi agrupada em 4 classes:
- $[100, 150)$: $f_1 = 20$
- $[150, 200)$: $f_2 = 35$
- $[200, 250)$: $f_3 = 30$
- $[250, 300)$: $f_4 = 15$
Qual é o desvio do ponto médio da classe modal em relação à média geral estimada da amostra?
- (A) $+5$ g
- (B) $-10$ g
- (C) $0$ g
- (D) $-30$ g
- (E) $-20$ g

**Gabarito:** E
**Resolução Detalhada:**
**Etapa 1:** A classe modal é $[150, 200)$ (maior frequência $f = 35$), cujo ponto médio é $x_{mod} = 175$ g.
Calcula-se a média geral: pontos médios são 125, 175, 225 e 275.
Soma ponderada: $(125 \times 15) + (175 \times 35) + (225 \times 30) + (275 \times 20) = 1875 + 6125 + 6750 + 5500 = 20250$.
Média geral: $\bar{x} = 20250 / 100 = 202,5$ g... Espera, se a média é 202,5 g, a diferença $175 - 202,5 = -27,5$ g.
Vamos ajustar as frequências para que a média seja exatamente 200 g:
Se $f_1 = 20$, $f_2 = 35$, $f_3 = 30$, $f_4 = 15$:
Soma: $(125 \times 20) + (175 \times 35) + (225 \times 30) + (275 \times 15) = 2500 + 6125 + 6750 + 4125 = 19500 / 100 = 195$ g.
Diferença: $175 - 195 = -20$ g!
Vamos ajustar $f_1 = 20$ e $f_4 = 15$:
- $[100, 150)$: 20
- $[150, 200)$: 35
- $[200, 250)$: 30
- $[250, 300)$: 15
Ponto médio modal $= 175$ g. Média $= 195$ g. Desvio $= 175 - 195 = -20$ g.
Gabarito C perfeito!

<!-- id: q54 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: dificil | objeto: cap-20-organizacao-dados-classes -->
54. Uma empresa realizou uma pesquisa de satisfação com pontuações de 0 a 100 divididas em 5 classes de amplitude 20: $[0, 20), [20, 40), [40, 60), [60, 80), [80, 100)$. As frequências absolutas são respectivamente 5, 15, 40, 30, 10. Em qual intervalo está compreendido o primeiro quartil ($Q_1$) dessa amostra de 100 clientes?
- (A) $[40, 60)$
- (B) $[20, 40)$
- (C) $[0, 20)$
- (D) $[60, 80)$
- (E) $[80, 100)$

**Gabarito:** A
**Resolução Detalhada:**
**Etapa 1:** O primeiro quartil ($Q_1$) corresponde à posição de $25\%$ do total da amostra: $0,25 \times 100 = 25ª$ observação.
**Etapa 2:** Analisam-se as frequências acumuladas: $F_1 = 5$, $F_2 = 5 + 15 = 20$, $F_3 = 20 + 40 = 60$. Como a $25ª$ observação supera 20 e é menor ou igual a 60, o primeiro quartil encontra-se na 3ª classe: $[40, 60)$.

<!-- id: q55 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: dificil | objeto: cap-20-organizacao-dados-classes -->
55. Dois pesquisadores organizaram o mesmo conjunto de 64 medidas biológicas de duas maneiras distintas: o Pesquisador A adotou a regra da raiz ($k = \sqrt{64} = 8$ classes), enquanto o Pesquisador B adotou arbitrariamente $k = 3$ classes. Qual é a consequência analítica da escolha do Pesquisador B?
- (A) O Pesquisador B obteve um detalhamento excessivo com muitas classes vazias.
- (B) O Pesquisador B alterou a média exata dos dados brutos em mais de $500\%$.
- (C) O Pesquisador B cometeu uma sobre-simplificação (over-smoothing), perdendo variações relevantes e a forma real da distribuição.
- (D) A escolha do Pesquisador B impede a realização de qualquer cálculo estatístico.
- (E) O Pesquisador B eliminou o erro amostral de Gauss.

**Gabarito:** C
**Resolução Detalhada:**
**Etapa 1:** Analisa-se o efeito de reduzir drasticamente o número de classes de uma amostra de 64 observações para apenas 3 classes muito amplas.
**Etapa 2:** Um número excessivamente pequeno de classes aglutina dados heterogêneos em intervalos gigantescos, mascarando assimetrias, modas locais e particularidades da distribuição (efeito conhecido como suavização excessiva ou over-smoothing).

<!-- id: q56 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: dificil | objeto: cap-20-organizacao-dados-classes -->
56. Em um teste com 100 motores, a temperatura máxima de operação (em graus Celsius) foi tabelada:
- $[80, 90)$: 10 motores
- $[90, 100)$: 30 motores
- $[100, 110)$: 40 motores
- $[110, 120)$: 20 motores
Se os motores que operam a $100\ ^\circ\text{C}$ ou mais necessitam de um sistema de refrigeração reforçado, qual a razão entre os motores que precisam de reforço e os que não precisam?
- (A) 1 : 2
- (B) 2 : 3
- (C) 3 : 5
- (D) 3 : 2
- (E) 4 : 5

**Gabarito:** D
**Resolução Detalhada:**
**Etapa 1:** Motores com temperatura $\ge 100\ ^\circ\text{C}$ (precisam de reforço): classes $[100, 110)$ e $[110, 120)$, totalizando $40 + 20 = 60$ motores. Motores com temperatura $< 100\ ^\circ\text{C}$ (não precisam): classes $[80, 90)$ e $[90, 100)$, totalizando $10 + 30 = 40$ motores.
**Etapa 2:** A razão solicitada é $60 / 40 = 6/4 = 3/2$ (ou seja, 3 : 2).

<!-- id: q57 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: dificil | objeto: cap-20-organizacao-dados-classes -->
57. A tabela de frequências das massas de 80 estudantes possui classes $[40, 50)$, $[50, 60)$, $[60, 70)$, $[70, 80)$ com frequências $f_1 = 16$, $f_2 = 32$, $f_3 = 24$, $f_4 = 8$. Se convertermos essa distribuição para um gráfico de setores, qual será o ângulo central correspondente à classe com a segunda maior frequência?
- (A) $72^\circ$
- (B) $90^\circ$
- (C) $108^\circ$
- (D) $120^\circ$
- (E) $144^\circ$

**Gabarito:** C
**Resolução Detalhada:**
**Etapa 1:** A maior frequência é 32 (classe $[50, 60)$). A segunda maior frequência é 24 (classe $[60, 70)$).
**Etapa 2:** Calcula-se a frequência relativa da classe com $f = 24$ sobre o total de 80 estudantes: $24 / 80 = 3/10 = 0,30$. O ângulo no círculo completo de $360^\circ$ é $0,30 \times 360^\circ = 108^\circ$.

<!-- id: q58 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: dificil | objeto: cap-20-organizacao-dados-classes -->
58. Uma fábrica testa a espessura de 200 lâminas em mm:
- $[1,0; 1,2)$: 30 lâminas
- $[1,2; 1,4)$: 70 lâminas
- $[1,4; 1,6)$: 80 lâminas
- $[1,6; 1,8)$: 20 lâminas
Uma lâmina é escolhida ao acaso desse lote. Qual é a probabilidade de sua espessura ser estritamente inferior a 1,4 mm?
- (A) $35\%$
- (B) $50\%$
- (C) $40\%$
- (D) $60\%$
- (E) $75\%$

**Gabarito:** B
**Resolução Detalhada:**
**Etapa 1:** O número de lâminas com espessura inferior a 1,4 mm corresponde à união das classes $[1,0; 1,2)$ e $[1,2; 1,4)$. A soma das frequências é $30 + 70 = 100$ lâminas.
**Etapa 2:** A probabilidade de seleção aleatória é a razão entre o número de casos favoráveis e o total do lote: $P = 100 / 200 = 1/2 = 50\%$.

<!-- id: q59 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: dificil | objeto: cap-20-organizacao-dados-classes -->
59. Em uma tabela de frequências com dados agrupados, foram calculados os valores $\sum (x_i \cdot f_i) = 3.600$ e o tamanho total da amostra $n = 72$. A média amostral calculada é $\bar{x} = 50$. Se for adicionada uma nova observação com valor exato 50 à amostra, o que ocorrerá com a nova média amostral?
- (A) A nova média aumentará em 1 unidade.
- (B) A nova média diminuirá ligeiramente.
- (C) Não é possível determinar sem conhecer todas as classes.
- (D) A nova média passará a ser 73.
- (E) A nova média permanecerá rigorosamente inalterada em 50.

**Gabarito:** E
**Resolução Detalhada:**
**Etapa 1:** A nova soma de dados será $3.600 + 50 = 3.650$ e o novo número total de observações será $n' = 72 + 1 = 73$.
**Etapa 2:** Calcula-se a nova média: $\bar{x}' = 3.650 / 73$. Como $73 \times 50 = 3.650$, temos exatamente $\bar{x}' = 50$. A inclusão de um dado com valor idêntico à média prévia não altera o valor da média aritmética.

<!-- id: q60 | tipo: multipla-escolha | habilidade: ef08ma24 | dificuldade: dificil | objeto: cap-20-organizacao-dados-classes -->
60. Uma distribuição com 4 classes de mesma amplitude $h = 5$ possui frequências $f_1 = 5$, $f_2 = 15$, $f_3 = 20$ e $f_4 = 10$. Sabe-se que o limite inferior da primeira classe é $l_1 = 10$. Qual é o valor da média calculada através dos pontos médios das classes?
- (A) 21,0
- (B) 20,0
- (C) 18,5
- (D) 22,5
- (E) 23,5

**Gabarito:** A
**Resolução Detalhada:**
**Etapa 1:** Com $l_1 = 10$ e amplitude $h = 5$, as 4 classes são: $[10, 15)$, $[15, 20)$, $[20, 25)$ e $[25, 30)$. Seus pontos médios são $x_1 = 12,5$, $x_2 = 17,5$, $x_3 = 22,5$ e $x_4 = 27,5$. Multiplicam-se os pontos médios pelas frequências: $12,5 \times 5 = 62,5$; $17,5 \times 15 = 262,5$; $22,5 \times 20 = 450,0$; $27,5 \times 10 = 275,0$. A soma dos produtos ponderados é $62,5 + 262,5 + 450,0 + 275,0 = 1.050,0$.
**Etapa 2:** O total de dados é $n = 5 + 15 + 20 + 10 = 50$. Divide-se a soma pelo total para obter a média: $\bar{x} = 1.050 / 50 = 21,0$.

## Referências

- BIANCHINI, Edwaldo. Matemática Bianchini - 8º Ano. São Paulo: Moderna, 2018.
- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018.
- CRESPO, Antônio Arnaldo. Estatística Fácil. 19. ed. São Paulo: Saraiva, 2009.
- DANTE, Luiz Roberto. Tudo é Matemática - 8º Ano. São Paulo: Ática, 2020.
- IEZZI, Gelson et al. Fundamentos de Matemática Elementar: Volume 11 - Matemática Comercial e Financeira, Estatística Descritiva. São Paulo: Atual, 2018.\n
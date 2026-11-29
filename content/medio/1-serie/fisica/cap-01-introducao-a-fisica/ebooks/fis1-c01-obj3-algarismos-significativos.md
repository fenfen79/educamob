---
série: "1ª Série"
disciplina: "Física"
unidade_temática: "Mecânica (Introdução)"
objeto_de_conhecimento: "Algarismos Significativos, Notação Científica e Ordem de Grandeza"
habilidades: "EM13CNT101"
pré-requisitos: "fis1-c01-obj2-grandezas-si.md"
nível_dificuldade: "Básico"
tempo_estimado_de_leitura: "30 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Algarismos Significativos", "Notação Científica", "Ordem de Grandeza", "Incerteza Experimental", "Arredondamento", "Metrologia"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC); HALLIDAY, RESNICK, WALKER (2016); RAMALHO, FERRARO, TOLEDO (2015); YOUNG, FREEDMAN (2016); TIPLER, MOSCA (2009); NUSSENZVEIG (2013)."
---

# Algarismos Significativos, Notação Científica e Ordem de Grandeza

## Conceitos

### A Epistemologia da Medição Física e a Inevitabilidade da Incerteza Experimental
Na matemática pura, os números habitam um universo abstrato e exato. O número inteiro $5$ representa rigorosamente cinco unidades perfeitas, sem qualquer resquício de dúvida, podendo ser formalmente concebido com infinitos zeros decimais ($5,00000...$). Na Física, contudo, os números obedecem a uma realidade ontológica inteiramente diversa. A Física é uma ciência empírica fundamentada na observação, na experimentação e no teste de hipóteses contra o mundo material (Young; Freedman, 2016, p. 12). Portanto, todo dado numérico que expressa uma grandeza física no mundo real é fruto de um ato concreto de medição.

Medir significa comparar quantitativamente uma grandeza física desconhecida com um padrão preestabelecido da mesma espécie, utilizando para isso um instrumento de medição. Nenhum instrumento fabricado pela engenharia humana é infinitamente sensível ou perfeitamente imune a ruídos. Seja uma régua escolar milimetrada, um cronômetro digital com quartzo oscilante, uma balança analítica de laboratório químico ou um paquímetro de alta precisão, todo e qualquer dispositivo instrumental possui uma resolução finita (Halliday; Resnick; Walker, 2016, p. 8). Além dos limites físicos do aparelho, a própria interação do experimentador com a escala introduz variabilidade operacional.

Como estabelece a Base Nacional Comum Curricular, a investigação científica no Ensino Médio requer a compreensão da natureza quantitativa dos fenômenos, identificando as potencialidades e as limitações dos instrumentos de observação e medição (Brasil, 2018, p. 545). Disso decorre o primeiro postulado fundamental da metrologia científica: **toda medição experimental carrega consigo uma incerteza intrínseca**. Dizer que uma haste metálica mede $14\text{ cm}$ não significa que sua extensão seja matematicamente idêntica a quatorze unidades infinitas, mas sim que o instrumento utilizado permitiu determinar o comprimento com essa margem de confiabilidade.

No campo da metrologia, o Vocabulário Internacional de Metrologia (Inmetro, 2012, p. 24) estabelece uma distinção rigorosa entre dois termos frequentemente confundidos no senso comum:
1. **Exatidão (Acurácia):** É a proximidade entre a média de uma série de medições e o valor verdadeiro convencional da grandeza física avaliada (ou valor padrão de referência). Um instrumento com defeito de calibração pode fornecer leituras extremamente próximas entre si, porém sistematicamente distantes do valor real; tal medição possui alta precisão, mas baixa exatidão.
2. **Precisão (Repetibilidade):** É o grau de concordância mútua entre resultados de medições sucessivas da mesma grandeza sob as mesmas condições experimentais. A precisão reflete a menor divisão detectável pelo instrumento e a dispersão estocástica dos dados obtidos.

Os erros que afetam as medições dividem-se em duas categorias primárias:
- **Erros Sistemáticos:** Aqueles provocados por causas identificáveis que atuam de forma constante ou previsível em todas as repetições de um experimento, tais como o erro de zero em uma balança descalibrada, desgaste mecânico de parafusos micrométricos ou atraso constante em circuitos eletrônicos. Podem ser identificados e eliminados através de calibração cuidadosa contra padrões de referência.
- **Erros Aleatórios (ou Acidentais):** Flutuações imprevisíveis e inevitáveis decorrentes de perturbações térmicas infinitesimais, vibrações mecânicas ambientais, oscilações na tensão da rede elétrica e variações na acuidade visual ou reflexo do observador. Não podem ser anulados por completo, mas seus impactos estatísticos são atenuados pela realização de múltiplas medições independentes e subsequente cálculo da média aritmética.

### Anatomia da Medição Direta: Algarismos Corretos e o Algarismo Duvidoso
Diante da impossibilidade física de obter medições absolutas e infinitamente subdivididas, a comunidade científica internacional padronizou a forma como os dados experimentais devem ser registrados por extenso (Ramalho; Ferraro; Toledo, 2015, p. 28). Essa padronização constitui o sistema dos **Algarismos Significativos**.

Ao realizar a leitura direta de uma grandeza com um instrumento graduado analógico, o observador analisa a escala e constata a existência de duas classes distintas de dígitos numéricos:
- **Algarismos Corretos (ou Certos):** São todos os dígitos sobre os quais não paira nenhuma dúvida física, pois decorrem de marcas, traços ou divisões explícitas gravadas na escala do instrumento de medida.
- **Algarismo Duvidoso (ou Estimado/Avaliado):** É o último dígito registrado na medida, correspondente à avaliação subjetiva do observador a respeito da fração de divisão compreendida entre dois traços contíguos da menor escala do instrumento.

A convenção metrológica universal estabelece uma diretriz inegociável: **toda medição direta deve ser expressa por todos os algarismos corretos acompanhados de um único, e somente um, algarismo duvidoso** (Halliday; Resnick; Walker, 2016, p. 8). Tentar acrescentar um segundo dígito estimado além do primeiro constituiria pura ficção aritmética sem respaldo experimental, enquanto omitir o algarismo duvidoso implicaria descartar informação útil adquirida pelo observador.

Portanto, o conjunto denominado **Algarismos Significativos** de uma medição física consiste no número total de dígitos formado por **todos os algarismos corretos somados ao único algarismo duvidoso**. A quantidade de algarismos significativos expressa com fidelidade a resolução experimental do procedimento realizado.

No caso de instrumentos digitais (como balanças eletrônicas ou multímetros digitais), o mostrador numérico já processa internamente o sinal analógico através de um conversor analógico-digital. Por convenção normativa, o último dígito exibido no display digital é tratado como o algarismo duvidoso da medição, uma vez que ele flutua em conformidade com a resolução do conversor e a incerteza do fabricante (Tipler; Mosca, 2009, p. 10).

### Regras Universais para Identificação e Contagem de Algarismos Significativos
Para analisar e quantificar rigorosamente o número de algarismos significativos presentes em uma medida registrada, aplicam-se cinco regras metrológicas universais:

1. **Dígitos Não Nulos:** Todos os algarismos diferentes de zero ($1, 2, 3, 4, 5, 6, 7, 8, 9$) são sempre estritamente significativos (Tipler; Mosca, 2009, p. 10).
   - A medida $384,6\text{ cm}$ possui 4 algarismos significativos.
   - A medida $2,71828\text{ s}$ possui 6 algarismos significativos.

2. **Zeros Situados Entre Dígitos Não Nulos:** Zeros localizados entre algarismos diferentes de zero são sempre significativos, pois correspondem a ordens de grandeza que foram efetivamente lidas pelo instrumento e atestadas como nulas.
   - A medida $608\text{ mm}$ possui 3 algarismos significativos.
   - A medida $3,0042\text{ kg}$ possui 5 algarismos significativos.

3. **Zeros à Esquerda do Primeiro Dígito Não Nulo:** Zeros posicionados à esquerda do primeiro algarismo não nulo (em números com ou sem vírgula) **nunca** são algarismos significativos. A função exclusiva desses zeros é indicar o posicionamento decimal da vírgula.
   - A medida $0,0073\text{ m}$ possui apenas 2 algarismos significativos (os dígitos 7 e 3). Ao reescrevermos essa mesma medida como $7,3\text{ mm}$, os zeros à esquerda desaparecem, o que evidencia que eles não agregavam precisão instrumental à medição.
   - A medida $0,00005\text{ kg}$ possui apenas 1 algarismo significativo (o dígito 5).

4. **Zeros à Direita da Vírgula Decimal e Após Dígito Não Nulo:** Zeros grafados no final de um número após a vírgula decimal **são sempre significativos**. A inclusão intencional de um zero terminal indica que o instrumento possuía sensibilidade para ler aquela casa decimal específica, e que a medição confirmou ser zero o dígito correspondente.
   - A medida $5,60\text{ m}$ possui 3 algarismos significativos (5, 6 e o zero final). Omitir esse zero final escrevendo $5,6\text{ m}$ acarretaria perda de informação experimental, reduzindo incorretamente a precisão informada para 2 algarismos significativos.
   - A medida $18,000\text{ g}$ possui 5 algarismos significativos.

5. **Zeros Finais em Números Inteiros sem Vírgula Explícita (A Ambiguidade Operacional):** Em registros inteiros como $3500\text{ m}$, há ambiguidade na notação convencional. Sem informações adicionais sobre o instrumento, não é viável afirmar se a medida possui 2 significativos (com incerteza na centena), 3 significativos (incerteza na dezena) ou 4 significativos (incerteza na unidade). Para solucionar em definitivo essa indefinição, a física exige o uso compulsório da **Notação Científica**, cuja estrutura revela com exatidão a quantidade de dígitos significativos pretendida pelo experimentador.

### Notação Científica Padrão: Formalismo, Normalização e Potências de 10
Na descrição do Universo físico, deparamo-nos com grandezas situadas em ordens de magnitude extremas: desde o diâmetro característico de um próton ($0,000000000000001\text{ m}$) até a distância da Terra à galáxia de Andrômeda ($24000000000000000000000\text{ m}$). Escrever números com dezenas de zeros é impraticável, consome espaço e induz a erros sistemáticos de transcrição (Nussenzveig, 2013, p. 6).

A **Notação Científica** é uma representação compacta baseada na base dez que padroniza o registro numérico e explicita a precisão experimental. Um número $N$ encontra-se na forma canônica (normalizada) de notação científica quando expresso pelo produto:
$$N = M \cdot 10^p$$

Onde:
- $M$ é a **mantissa** (ou coeficiente numérico), que deve obrigatoriamente satisfazer a condição de normalização:
$$1 \le |M| < 10$$
Isso impõe que a mantissa contenha exatamente um único dígito não nulo à esquerda da vírgula decimal.
- $p$ é o **expoente** (ou ordem exponencial), sendo um número inteiro ($p \in \mathbb{Z}$).

#### Eliminação Definitiva da Ambiguidade Metrológica
A regra soberana da notação científica dita que **todos os dígitos explicitados na mantissa $M$ são rigorosamente significativos**, enquanto o termo $10^p$ atua meramente como fator de escala decimal (Young; Freedman, 2016, p. 12). 

Retomando o exemplo ambíguo do valor inteiro $3500\text{ m}$:
- Se a medida foi obtida com 2 algarismos significativos: expressa-se como $3,5 \cdot 10^3\text{ m}$.
- Se a leitura alcançou 3 algarismos significativos: expressa-se como $3,50 \cdot 10^3\text{ m}$.
- Se o instrumento avaliou com precisão de 4 algarismos significativos: expressa-se como $3,500 \cdot 10^3\text{ m}$.

#### Prefixos do Sistema Internacional (SI) e Potências de 10
O Sistema Internacional de Unidades associa prefixos oficiais às potências de dez mais recorrentes na ciência:
- Pico ($\text{p}$): $10^{-12}$
- Nano ($\text{n}$): $10^{-9}$
- Micro ($\mu$): $10^{-6}$
- Mili ($\text{m}$): $10^{-3}$
- Centi ($\text{c}$): $10^{-2}$
- Deci ($\text{d}$): $10^{-1}$
- Quilo ($\text{k}$): $10^3$
- Mega ($\text{M}$): $10^6$
- Giga ($\text{G}$): $10^9$
- Tera ($\text{T}$): $10^{12}$

### Critérios Normativos de Arredondamento (Norma ABNT NBR 5891)
Durante a resolução de problemas em física aplicada, operações matemáticas geram resultados com mais dígitos do que a precisão dos dados de entrada autoriza. Cortar dígitos arbitrariamente introduz erros de truncamento que se propagam em cascata. No Brasil, o processo formal de descarte de algarismos excedentes é regido pela norma ABNT NBR 5891 (ABNT, 2014, p. 3).

Ao arredondar um número para conservar uma determinada casa decimal fixada (o último dígito significativo admitido), analisam-se os algarismos imediatamente posteriores ao ponto de corte:

1. **Algarismo posterior ao ponto de corte inferior a 5:** O dígito fixado permanece inalterado.
   - O valor $6,432$ arredondado para duas casas decimais torna-se $6,43$ (o dígito 2 descartado é menor que 5).

2. **Algarismo posterior ao ponto de corte superior a 5 (ou igual a 5 seguido de qualquer dígito diferente de zero):** O dígito fixado é aumentado em uma unidade ($+1$).
   - O valor $9,167$ arredondado para duas casas decimais torna-se $9,17$ (o dígito 7 descartado é maior que 5).
   - O valor $4,28503$ arredondado para duas casas decimais torna-se $4,29$ (o dígito 5 é seguido pelo algarismo não nulo 3).

3. **Algarismo posterior ao ponto de corte exatamente igual a 5 seguido unicamente de zeros:** Aplica-se a regra de arredondamento simétrico, também conhecida como regra do dígito par:
   - Se o algarismo fixado for **ímpar**, ele é incrementado em uma unidade para transformar-se em **par**.
     - O valor $3,750$ arredondado para uma casa decimal torna-se $3,8$ (o dígito ímpar 7 é elevado a 8).
   - Se o algarismo fixado for **par**, ele é mantido **inalterado**.
     - O valor $3,650$ arredondado para uma casa decimal torna-se $3,6$ (o dígito par 6 permanece inalterado).

*Justificativa Estatística e Metrológica:* Se todo número terminado em 5 fosse invariavelmente arredondado para cima, conjuntos extensos de dados experimentais sofreriam uma distorção sistemática inflacionária (viés positivo acumulado). A regra do dígito par garante que, em uma distribuição estatística uniforme de números, metade dos cincos seja arredondada para cima e a outra metade mantida, anulando o viés e preservando a neutralidade estatística dos dados (ABNT, 2014, p. 3).

### Álgebra Experimental: Operações Matemáticas com Algarismos Significativos
Quando realizamos cálculos físicos combinando grandezas experimentais, cada medida injeta no sistema sua respectiva margem de incerteza. Para impedir que cálculos algébricos inventem uma precisão ilusória inexistente nos dados brutos, aplicam-se regras rigorosas para cada operação aritmética elementar.

#### 1. Adição e Subtração: O Critério Posicional das Casas Decimais
Na soma e na subtração de grandezas dimensionais, a incerteza final é dominada pela posição decimal absoluta do dígito duvidoso menos preciso (Halliday; Resnick; Walker, 2016, p. 8). A regra categórica estabelece que:
**O resultado de uma adição ou subtração não pode conter mais casas decimais do que a parcela que possuir a menor quantidade de casas decimais.**

*Demonstração do Mecanismo de Contaminação Posicional:*
Considere a adição de três comprimentos lineares obtidos por diferentes equipes em laboratório:
$$d_1 = 142,65\text{ cm} \quad (\text{dúvida na 2ª casa decimal: centésimos})$$
$$d_2 = 14,3\text{ cm} \quad (\text{dúvida na 1ª casa decimal: décimos})$$
$$d_3 = 0,428\text{ cm} \quad (\text{dúvida na 3ª casa decimal: milésimos})$$

Armando o cálculo coluna por coluna:
```
  142,65?
+  14,3??
+   0,428
---------
  157,378
```
Observe a coluna dos centésimos: a medição $d_2$ não dispõe de nenhuma informação instrumental a respeito dos centésimos ou dos milésimos. Qualquer operação matemática efetuada sobre uma quantidade desconhecida gera um resultado incerto. Logo, na coluna dos décimos ($6 + 3 + 4 = 13$, subindo 1), o dígito $3$ já recebe a contaminação do algarismo duvidoso $3$ de $d_2$. Todas as casas posicionadas à direita dos décimos são puramente hipotéticas. Portanto, o resultado deve ser truncado e arredondado para exatamente uma casa decimal:
$$d_{\text{total}} = 157,4\text{ cm}$$

*Atenção fundamental:* O critério da adição e subtração independe do número total de algarismos significativos de cada medida ($142,65$ possui 5 significativos e $14,3$ possui 3); a regra depende única e exclusivamente do número de casas decimais após a vírgula.

#### 2. Multiplicação e Divisão: O Critério da Menor Quantidade de Significativos
Na multiplicação e na divisão, não são as posições decimais que governam a incerteza, mas sim a fração relativa de dúvida que cada termo carrega consigo (Tipler; Mosca, 2009, p. 11). Em termos práticos:
**O resultado de uma multiplicação ou divisão deve ser apresentado com o mesmo número de algarismos significativos da medida que apresentar a menor quantidade de algarismos significativos entre os fatores.**

*Demonstração Conceitual:*
Calculemos a área superficial $A$ de uma bancada laboratorial com as dimensões:
- Largura $L = 3,6\text{ m}$ (possui 2 algarismos significativos; o dígito 6 é o duvidoso, significando que o valor real oscila entre $3,55\text{ m}$ e $3,65\text{ m}$, correspondendo a uma incerteza relativa próxima a $1,4\%$).
- Comprimento $C = 8,425\text{ m}$ (possui 4 algarismos significativos; incerteza relativa de aproximadamente $0,01\%$).

Multiplicando diretamente:
$$A = 3,6 \cdot 8,425 = 30,33\text{ m}^2$$

Expressar a área com quatro algarismos sugeriria que a bancada foi medida com precisão centimétrica em ambas as direções. Como a largura é conhecida com apenas dois algarismos significativos (incerteza de mais de $1\%$), a área não pode ter confiabilidade superior a dois algarismos significativos. Aplicando o critério normativo de arredondamento para 2 significativos, temos:
$$A = 30\text{ m}^2 \quad \text{ou, preferencialmente,} \quad A = 3,0 \cdot 10^1\text{ m}^2$$

#### 3. Potenciação e Radiciação
As operações de potenciação e radiciação comportam-se como extensões da multiplicação e divisão. Ao elevar uma medida experimental a uma potência inteira conhecida ou ao extrair sua raiz quadrada, o resultado deve reter o mesmo número de algarismos significativos da base medida original (Tipler; Mosca, 2009, p. 11).

#### 4. Constantes Matemáticas, Fatores Geométricos e Contagens Discretas
Nas equações físicas surgem frequentemente números puros, contagens inteiras ou coeficientes geométricos predefinidos (exemplo: o número $2$ na equação do raio $r = d / 2$, o fator $4\pi$ na área da esfera $A = 4\pi r^2$, ou a contagem de $5$ voltas em um carrossel).

Números exatos e fatores de contagem possuem **infinitos algarismos significativos** ($2,000000...$) (Young; Freedman, 2016, p. 13). Eles jamais restringem a precisão final da conta e não devem ser levados em conta na escolha da menor quantidade de algarismos significativos ou casas decimais. Quando constantes irracionais como $\pi$ ou $e$ participam do cálculo, recomenda-se adotar nas contas intermediárias uma quantidade de casas decimais sensivelmente superior à das medições reais (por exemplo, usar $\pi \approx 3,14159$ quando os dados possuem 3 significativos) para que a constante não introduza erros espúrios de truncamento precoce.

### Ordem de Grandeza (OG) e o Critério Geométrico de Demarcação
Em diversas situações da física teórica, astrofísica ou fases preliminares de projetos de engenharia, os pesquisadores não necessitam da precisão minuciosa de cada casa decimal, mas sim de uma noção clara da escala de magnitude de um fenômeno natural. O conceito que traduz essa percepção imediata é a **Ordem de Grandeza (OG)** (Ramalho; Ferraro; Toledo, 2015, p. 30).

A Ordem de Grandeza de uma grandeza física é formalmente definida como **a potência de dez inteira mais próxima do valor real da grandeza**.

Para encontrar a ordem de grandeza de uma medida física:
1. Escreve-se a medida na forma canônica de Notação Científica: $N = M \cdot 10^p$, com $1 \le M < 10$ e $p \in \mathbb{Z}$.
2. Compara-se a mantissa $M$ com o valor de corte de transição que divide a década exponencial.

#### A Justificativa Matemática da Média Geométrica ($\sqrt{10}$)
Uma dúvida recorrente entre estudantes reside na determinação do ponto divisório para a mantissa. Em uma escala linear aritmética de $1$ a $10$, o ponto central é a média aritmética:
$$\frac{1 + 10}{2} = 5,5$$

Entretanto, as potências de base dez operam em uma escala multiplicativa, ou seja, em uma escala logarítmica. Entre $10^0 = 1$ e $10^1 = 10$, o ponto médio em escala logarítmica não é a média aritmética, mas sim a **média geométrica**:
$$\sqrt{10^0 \cdot 10^1} = \sqrt{1 \cdot 10} = \sqrt{10} \approx 3,16227... \approx 3,16$$

Para verificar isso algebricamente por meio de logaritmos decimais:
$$\log_{10}(1) = 0$$
$$\log_{10}(\sqrt{10}) = \log_{10}(10^{0,5}) = 0,5$$
$$\log_{10}(10) = 1$$

O valor $\sqrt{10}$ situa-se exatamente na metade da distância logarítmica entre $1$ e $10$. Qualquer número cuja mantissa seja estritamente inferior a $\sqrt{10}$ está mais próximo da potência $10^0$ do que de $10^1$ em proporção multiplicativa. Inversamente, qualquer número cuja mantissa seja igual ou superior a $\sqrt{10}$ está mais próximo de $10^1$ (Ramalho; Ferraro; Toledo, 2015, p. 30).

Por esse motivo, no Ensino Médio rigoroso, em exames vestibulares nacionais e nas olimpíadas científicas, o critério oficial adotado estabelece:
- Se $M < \sqrt{10} \approx 3,16$, então a ordem de grandeza é a própria potência expressa:
$$\text{OG} = 10^p$$
- Se $M \ge \sqrt{10} \approx 3,16$, então a ordem de grandeza salta para a potência imediatamente superior:
$$\text{OG} = 10^{p+1}$$

*Exemplo Ilustrativo A:* A velocidade de propagação da luz no vácuo é aproximadamente $c = 3,00 \cdot 10^8\text{ m/s}$.
- Mantissa $M = 3,00$.
- Como $3,00 < 3,16$, a ordem de grandeza da velocidade da luz é:
$$\text{OG} = 10^8\text{ m/s}$$

*Exemplo Ilustrativo B:* O raio médio do planeta Terra é de aproximadamente $R = 6,37 \cdot 10^6\text{ m}$.
- Mantissa $M = 6,37$.
- Como $6,37 \ge 3,16$, a ordem de grandeza do raio terrestre é:
$$\text{OG} = 10^{6+1} = 10^7\text{ m}$$

---

## Exemplos (Na Prática)

Apresentamos a seguir cinco situações experimentais resolvidas passo a passo, detalhando a dedução lógica de cada etapa para demonstrar a aplicação rigorosa da teoria metrológica.

### Exemplo 1: Medição com Instrumentos Analógicos, Identificação de Dígitos e Invariância por Mudança de Escala
Um estudante em um laboratório didático de mecânica posiciona uma barra de cobre sobre uma régua rígida graduada em milímetros. A extremidade esquerda da barra coincide rigorosamente com o traço de $0\text{ mm}$. Ao inspecionar a extremidade direita, o estudante constata que ela ultrapassa a marca de $18,4\text{ cm}$ ($184\text{ mm}$), mas não alcança a marca de $18,5\text{ cm}$ ($185\text{ mm}$). 

O estudante estima cuidadosamente que a borda encontra-se a aproximadamente sete décimos do intervalo entre os dois traços de milímetro, registrando a medida:
$$L = 18,47\text{ cm}$$

**Resolução Detalhada Passo a Passo:**

*Etapa 1: Classificação dos Algarismos da Leitura*
- Os dígitos $1$, $8$ e $4$ decorrem de subdivisões explícitas da régua milimetrada ($18\text{ cm}$ e $4\text{ mm}$). São, portanto, **três algarismos corretos (certos)**.
- O dígito $7$ resultou da interpolação visual subjetiva entre duas marcas de milímetro consecutivas. Trata-se do **único algarismo duvidoso (estimado)**.
- Total de algarismos significativos: **4 algarismos significativos** ($1, 8, 4, 7$).

*Etapa 2: Conversão de Unidades e Preservação da Precisão Experimental*
A escolha da unidade de medida é puramente convencional e não pode alterar a precisão física conquistada no ensaio experimental (Halliday; Resnick; Walker, 2016, p. 9). Vamos converter $L$ para diferentes escalas do SI:
- Em milímetros: $L = 18,47 \cdot 10\text{ mm} = 184,7\text{ mm}$. A medida preserva 4 algarismos significativos. O dígito 7 agora ocupa a casa dos décimos de milímetro e permanece como o único duvidoso.
- Em metros: $L = \frac{18,47}{100}\text{ m} = 0,1847\text{ m}$. A medida preserva 4 algarismos significativos. O zero à esquerda da vírgula atua estritamente como localizador de ordem posicional decimal.
- Em quilômetros: $L = \frac{18,47}{100000}\text{ km} = 0,0001847\text{ km}$. Os quatro zeros à esquerda não são significativos; a medida continua com 4 algarismos significativos.
- Em Notação Científica canônica:
$$L = 1,847 \cdot 10^{-1}\text{ m}$$
A mantissa $1,847$ expõe cristalinamente todos os quatro algarismos significativos, comprovando que a informação experimental foi plenamente preservada.

### Exemplo 2: Determinação da Densidade Volumétrica de um Cilindro com Propagação de Significativos
Em um ensaio de caracterização de materiais metálicos, um estudante realiza as seguintes medições diretas em uma peça cilíndrica maciça:
- Massa da peça (determinada em balança analítica digital): $m = 68,4\text{ g}$
- Diâmetro da base circular (medido com paquímetro): $d = 2,50\text{ cm}$
- Altura longitudinal da peça (medida com paquímetro): $h = 6,20\text{ cm}$

Pede-se determinar:
1. O volume $V$ do cilindro, respeitando a regra de algarismos significativos.
2. A densidade volumétrica $\rho$ do metal em $\text{g/cm}^3$ e no SI ($\text{kg/m}^3$).
3. A ordem de grandeza da densidade expressa no SI.

**Resolução Detalhada Passo a Passo:**

*Etapa 1: Análise dos Significativos dos Dados Experimentais*
- Massa $m = 68,4\text{ g}$ $\rightarrow$ possui 3 algarismos significativos.
- Diâmetro $d = 2,50\text{ cm}$ $\rightarrow$ possui 3 algarismos significativos (o zero após o 5 foi confirmado pelo nônio do paquímetro).
- Altura $h = 6,20\text{ cm}$ $\rightarrow$ possui 3 algarismos significativos.
- Raio da base: $r = \frac{d}{2} = \frac{2,50}{2} = 1,25\text{ cm}$. Como o divisor $2$ é um número inteiro exato proveniente da definição geométrica do diâmetro, ele possui infinitos significativos e não restringe a precisão do raio. Portanto, $r = 1,25\text{ cm}$ possui 3 algarismos significativos.

*Etapa 2: Cálculo do Volume do Cilindro*
A expressão geométrica do volume cilíndrico reto é:
$$V = \pi \cdot r^2 \cdot h$$
Substituindo os valores conhecidos, adotando $\pi \approx 3,14159$ para não induzir erro por truncamento da constante:
$$r^2 = (1,25\text{ cm})^2 = 1,5625\text{ cm}^2$$
$$V = 3,14159 \cdot 1,5625 \cdot 6,20 = 30,434778...\text{ cm}^3$$

Como a equação consiste exclusivamente em potenciações e multiplicações de grandezas com 3 algarismos significativos, o volume deve ser expresso com exatamente **3 algarismos significativos**.
Analisando o dígito de corte em $30,4347...$: o primeiro dígito a ser descartado é o $3$ (localizado nos centésimos). Como $3 < 5$, o algarismo anterior é mantido inalterado:
$$V = 30,4\text{ cm}^3$$

*Etapa 3: Determinação da Densidade Volumétrica em $\text{g/cm}^3$*
A densidade é a razão entre massa e volume:
$$\rho = \frac{m}{V}$$
Substituindo os valores com 3 significativos ($m = 68,4\text{ g}$ e $V = 30,4\text{ cm}^3$):
$$\rho = \frac{68,4\text{ g}}{30,4\text{ cm}^3} = 2,25\text{ g/cm}^3$$
*(Caso utilizássemos o volume sem arredondamento prévio na memória da calculadora: $\frac{68,4}{30,434778} = 2,2474...$, que arredondado para 3 significativos com o dígito $7 > 5$ resulta exatamente no mesmo valor: $2,25\text{ g/cm}^3$).*

*Etapa 4: Conversão para o Sistema Internacional e Notação Científica*
Sabendo que $1\text{ g/cm}^3 = 1000\text{ kg/m}^3 = 10^3\text{ kg/m}^3$:
$$\rho = 2,25 \cdot 10^3\text{ kg/m}^3$$
O número encontra-se normalizado em Notação Científica com mantissa $M = 2,25$ e expoente $p = 3$.

*Etapa 5: Avaliação da Ordem de Grandeza*
Comparamos a mantissa com o referencial geométrico $\sqrt{10} \approx 3,16$:
$$2,25 < 3,16$$
Como a mantissa é estritamente menor que $\sqrt{10}$, o expoente permanece inalterado:
$$\text{OG} = 10^3\text{ kg/m}^3$$

### Exemplo 3: Operações Mistas em Geometria — Contraste entre Perímetro (Adição) e Área (Multiplicação)
Uma equipe de técnicos realiza o levantamento dimensional de uma placa fotovoltaica retangular para um sistema de energia solar isolado. Os instrumentos forneceram:
- Comprimento da placa: $C = 145,8\text{ cm}$ (4 algarismos significativos; incerteza na casa dos décimos, 1 casa decimal).
- Largura da placa: $L = 42,35\text{ cm}$ (4 algarismos significativos; incerteza na casa dos centésimos, 2 casas decimais).

Pede-se determinar:
1. O perímetro exterior total $P_{\text{total}}$ da moldura de alumínio.
2. A área superficial coletora $A$ da placa.

**Resolução Detalhada Passo a Passo:**

*Etapa 1: Cálculo do Perímetro (Adição de Parcelas)*
O perímetro do retângulo é dado pela soma de seus quatro lados:
$$P_{\text{total}} = C + C + L + L = 2 \cdot C + 2 \cdot L$$
Multiplicando os lados pelo fator exato $2$:
$$2 \cdot C = 2 \cdot 145,8\text{ cm} = 291,6\text{ cm} \quad (\text{1 casa decimal})$$
$$2 \cdot L = 2 \cdot 42,35\text{ cm} = 84,70\text{ cm} \quad (\text{2 casas decimais})$$
Somando as parcelas:
$$P_{\text{total}} = 291,6 + 84,70 = 376,30\text{ cm}$$

*Aplicação da Regra da Adição:* O resultado final não pode conter mais casas decimais do que a parcela menos precisa em casas decimais. Como a medida $291,6\text{ cm}$ possui apenas 1 casa decimal, o resultado deve ser delimitado em uma única casa decimal.
Descartando o zero da segunda casa:
$$P_{\text{total}} = 376,3\text{ cm}$$
Note que o resultado possui 4 algarismos significativos em virtude do alinhamento decimal, e não por imposição de significativos prévios.

*Etapa 2: Cálculo da Área Superficial (Multiplicação de Fatores)*
A área do retângulo é dada pelo produto do comprimento pela largura:
$$A = C \cdot L$$
Substituindo os valores medidos:
$$A = 145,8\text{ cm} \cdot 42,35\text{ cm} = 6174,63\text{ cm}^2$$

*Aplicação da Regra da Multiplicação:* O resultado deve ser apresentado com o número de algarismos significativos do fator que possuir a menor quantidade de significativos.
- Comprimento $C = 145,8\text{ cm}$ possui 4 significativos.
- Largura $L = 42,35\text{ cm}$ possui 4 significativos.
Portanto, a área calculada deve ser expressa com rigorosamente **4 algarismos significativos**.

Arredondando o valor $6174,63\text{ cm}^2$:
- Os quatro primeiros dígitos significativos são $6, 1, 7, 4$.
- O dígito posterior de corte é o $6$ (na primeira casa decimal).
- Como $6 > 5$, incrementamos o algarismo fixado de $4$ para $5$.
Para evitar qualquer ambiguidade em relação ao zero que surgiria na forma inteira ($6175$), expressamos o resultado canonicamente em Notação Científica:
$$A = 6,175 \cdot 10^3\text{ cm}^2$$
Se escrito na forma decimal convencional: $A = 6175\text{ cm}^2$.

### Exemplo 4: Propagação de Algarismos Significativos no Cálculo da Energia Cinética
Em um experimento de trilho de ar horizontal para estudo da dinâmica dos corpos, um carrinho de massa $m$ atravessa um sensor fotoelétrico conectado a um cronômetro digital. Os dados apurados foram:
- Massa do carrinho: $m = 0,450\text{ kg}$
- Velocidade instantânea do carrinho: $v = 1,4\text{ m/s}$

Deseja-se determinar:
1. O valor da energia cinética translacional $E_c$ associada ao carrinho.
2. A ordem de grandeza dessa energia em Joules ($\text{J}$).

**Resolução Detalhada Passo a Passo:**

*Etapa 1: Análise dos Significativos dos Dados Iniciais*
- A massa $m = 0,450\text{ kg}$ possui 3 algarismos significativos (o zero final à direita da vírgula foi garantido pela balança de precisão; o zero inicial é mero posicionador).
- A velocidade $v = 1,4\text{ m/s}$ possui 2 algarismos significativos.
- A constante numérica $1/2$ (ou $0,5$) da fórmula da energia cinética é um fator exato derivado da integração da mecânica newtoniana; logo, possui infinitos significativos e não restringe a precisão do cálculo (Young; Freedman, 2016, p. 13).

*Etapa 2: Aplicação da Equação da Energia Cinética*
A energia cinética translacional é dada por:
$$E_c = \frac{1}{2} \cdot m \cdot v^2$$
Calculando a velocidade ao quadrado:
$$v^2 = (1,4\text{ m/s})^2 = 1,96\text{ m}^2/\text{s}^2$$
Como $1,4$ possui 2 algarismos significativos, a operação de potenciação deve gerar um termo dominado por 2 significativos. Conservamos os dígitos na memória da calculadora para o produto final:
$$E_c = 0,5 \cdot 0,450 \cdot 1,96 = 0,441\text{ J}$$

*Etapa 3: Aplicação da Regra de Algarismos Significativos na Multiplicação*
Entre os fatores físicos experimentais envolvidos:
- $m$ possui 3 significativos.
- $v$ possui 2 significativos.
A grandeza que limita a precisão é a velocidade com **2 algarismos significativos**. Portanto, o resultado final da energia cinética deve ser arredondado para conter exatamente **2 algarismos significativos**.

Em $0,441\text{ J}$:
- Os dois primeiros dígitos significativos são os números $4$ e $4$.
- O dígito posterior de corte é o $1$ (localizado na casa dos milésimos).
- Como $1 < 5$, mantemos o algarismo fixado inalterado:
$$E_c = 0,44\text{ J} = 4,4 \cdot 10^{-1}\text{ J}$$

*Etapa 4: Determinação da Ordem de Grandeza da Energia Cinética*
Apresentando em Notação Científica canônica: $E_c = 4,4 \cdot 10^{-1}\text{ J}$.
- Mantissa $M = 4,4$.
- Expoente $p = -1$.
Comparando a mantissa com o referencial geométrico $\sqrt{10} \approx 3,16$:
$$4,4 \ge 3,16$$
Como a mantissa é maior que $3,16$, incrementamos o expoente em uma unidade ($p + 1$):
$$\text{OG} = 10^{-1 + 1} = 10^0\text{ J} = 1\text{ J}$$
A ordem de grandeza da energia cinética do carrinho é de $1\text{ Joule}$.

### Exemplo 5: Estimativa de Fermi — Ordem de Grandeza de Moléculas em um Copo com Água
Na história da física moderna, o cientista Enrico Fermi consagrou o método das estimativas de ordem de grandeza baseadas em encadeamento lógico de potências de dez para problemas cujos dados completos não estão imediatamente acessíveis (Tipler; Mosca, 2009, p. 11).

**Situação-Problema:** Estime a ordem de grandeza do número total de moléculas de água ($\text{H}_2\text{O}$) contidas em um copo convencional de água de $250\text{ mL}$.

**Resolução Detalhada Passo a Passo:**

*Etapa 1: Levantamento de Parâmetros e Hipóteses Físico-Químicas*
- Volume de água no copo: $V = 250\text{ mL} = 250\text{ cm}^3 = 2,5 \cdot 10^{-4}\text{ m}^3$.
- Densidade volumétrica da água líquida à temperatura ambiente: $\rho \approx 1,0\text{ g/cm}^3$.
- Massa molar da água ($\text{H}_2\text{O}$): cada átomo de hidrogênio possui massa atômica de aproximadamente $1\text{ g/mol}$ e o oxigênio possui $16\text{ g/mol}$. Portanto:
$$M_{\text{molar}} = 2 \cdot 1 + 16 = 18\text{ g/mol} \approx 1,8 \cdot 10^{-2}\text{ kg/mol}$$
- Constante de Avogadro ($N_A$): número de entidades elementares contidas em um mol de substância:
$$N_A \approx 6,02 \cdot 10^{23}\text{ moléculas/mol}$$

*Etapa 2: Cálculo da Massa de Água no Copo*
A massa de água contida no recipiente é obtida pelo produto da densidade pelo volume:
$$m = \rho \cdot V = (1,0\text{ g/cm}^3) \cdot (250\text{ cm}^3) = 250\text{ g} = 2,5 \cdot 10^2\text{ g}$$

*Etapa 3: Cálculo da Quantidade de Matéria (Número de Moles)*
O número de moles $n$ presentes em $250\text{ g}$ de água é dado por:
$$n = \frac{m}{M_{\text{molar}}} = \frac{250\text{ g}}{18\text{ g/mol}} \approx 13,888...\text{ mol}$$
Em Notação Científica:
$$n \approx 1,39 \cdot 10^1\text{ mol}$$

*Etapa 4: Cálculo do Número Total de Moléculas*
Multiplicamos o número de moles pela Constante de Avogadro:
$$N_{\text{total}} = n \cdot N_A = (1,3888... \cdot 10^1) \cdot (6,02 \cdot 10^{23})$$
$$N_{\text{total}} = (1,3888... \cdot 6,02) \cdot 10^{1 + 23} = 8,360... \cdot 10^{24}$$
Como nossos dados iniciais de estimativa ($250\text{ mL}$ e massa molar $18$) possuem 2 algarismos significativos, arredondamos o resultado para 2 algarismos significativos:
$$N_{\text{total}} = 8,4 \cdot 10^{24}\text{ moléculas}$$

*Etapa 5: Determinação da Ordem de Grandeza*
Avaliamos a mantissa normalizada $M = 8,4$ em confronto com o critério geométrico $\sqrt{10} \approx 3,16$:
$$8,4 \ge 3,16$$
Como a mantissa é manifestamente maior que o referencial divisório de $3,16$, incrementamos o expoente em uma unidade ($24 + 1$):
$$\text{OG} = 10^{24 + 1} = 10^{25}\text{ moléculas}$$
Conclui-se que a ordem de grandeza do número de moléculas de água em um copo convencional é de $10^{25}$. Este resultado expressa quantitativamente a colossal granularidade submicroscópica da matéria.

---

## Erros Comuns

A tabela estruturada a seguir consolida os principais equívocos conceituais e operacionais identificados no estudo de algarismos significativos, notação científica e ordem de grandeza, fornecendo a justificativa metrológica e a estratégia corretiva para cada caso.

| Padrão de Erro | Explicação Detalhada | Raciocínio Corretivo Imediato |
|----------------|----------------------|-------------------------------|
| Confundir o total de casas decimais com o número de algarismos significativos. | O número de casas decimais computa exclusivamente as posições após a vírgula, enquanto os algarismos significativos contam todos os dígitos confiáveis somados ao único duvidoso. O valor $0,00042\text{ kg}$ possui 5 casas decimais, mas apenas 2 algarismos significativos. | Isole mentalmente os dois conceitos: para contar significativos, ignore todos os zeros que precedem o primeiro dígito não nulo e conte deste dígito em diante até o fim da representação. |
| Omitir zeros finais após a vírgula por acreditar que "zeros à direita não possuem valor". | Na aritmética abstrata pura, $8,5 = 8,50 = 8,500$. Na física experimental, cada zero acrescido à direita indica que a escala instrumental possuía resolução para atestar aquela casa decimal. Suprimir o zero degrada artificialmente a confiabilidade da medida. | Considere sempre os zeros terminais à direita após a vírgula como significativos. Escrever $14,0\text{ cm}$ atesta que a medida foi aferida até os décimos de centímetro com exatidão confirmada no zero. |
| Aplicar o critério de algarismos significativos na adição e na subtração. | É frequente forçar o resultado de uma soma a conter a mesma quantidade de algarismos significativos do menor termo. Na adição e na subtração, a precisão posicional absoluta (menor número de casas decimais) é o único critério que governa o resultado. | Na adição e na subtração: alinhe as vírgulas decimais verticalmente e limite o resultado final pela coluna da parcela que apresentar o menor número de casas decimais. |
| Empregar o ponto médio linear ($5$ ou $5,5$) em vez da média geométrica ($\sqrt{10} \approx 3,16$) para determinar ordens de grandeza. | As potências de dez pertencem a uma escala logarítmica multiplicativa. A metade exata de uma década exponencial é dada pela média geométrica $\sqrt{10} \approx 3,162$. Usar 5 superestima a abrangência da potência inferior e induz a ordens de grandeza errôneas. | Compare sempre a mantissa normalizada com $\sqrt{10} \approx 3,16$. Se a mantissa for maior ou igual a $3,16$, adicione 1 ao expoente da potência de dez; se for menor, conserve o expoente inalterado. |
| Realizar arredondamentos prematuros em etapas intermediárias de cálculos encadeados. | Arredondar os resultados parciais a cada operação individual acumula erros sistemáticos de truncamento, distorcendo o algarismo duvidoso e invalidando o resultado final. | Mantenha todas as casas decimais disponíveis na memória da calculadora durante as operações intermediárias; aplique a regra de corte e arredondamento estritamente sobre a resposta final. |
| Escrever notações científicas com mantissas desnormalizadas ($M < 1$ ou $M \ge 10$). | Expressões como $42 \cdot 10^5$ ou $0,85 \cdot 10^{-3}$ configuram notação de engenharia ou escrita mista, desrespeitando o padrão canônico internacional da ciência e induzindo a erros na apuração da ordem de grandeza. | Desloque a vírgula até que reste apenas um único dígito não nulo à esquerda e ajuste simultaneamente o expoente da potência de dez ($42 \cdot 10^5 = 4,2 \cdot 10^6$). |
| Supor que constantes geométricas ou contagens inteiras limitam os algarismos significativos. | Constantes teóricas (como o $2$ no perímetro ou na equação da energia cinética) e contagens discretas de objetos possuem infinitos algarismos significativos e margem de erro nula. | Nunca utilize números exatos, contagens ou coeficientes de fórmulas teóricas para delimitar a quantidade de algarismos significativos do resultado experimental. |

---

## Conexões Interdisciplinares

A compreensão de algarismos significativos, notação científica e análise de incertezas metrológicas não se restringe aos exercícios acadêmicos da mecânica básica. Ela é o pilar que sustenta o avanço científico e tecnológico contemporâneo em múltiplos domínios do saber:

### Química Analítica e Farmacologia
No desenvolvimento e na fabricação industrial de fármacos, o rigor no tratamento de algarismos significativos é uma salvaguarda para a vida humana. Em análises quantitativas de bancada, tais como titulações de neutralização ácido-base e ensaios por cromatografia líquida de alta eficiência (HPLC), os químicos utilizam balanças analíticas com sensibilidade de décimos de miligrama ($0,0001\text{ g}$, ou 4 casas decimais em gramas). Ao calcular a concentração plasmática de substâncias com janela terapêutica estreita (como digitálicos para insuficiência cardíaca, anestésicos gerais ou quimioterápicos oncológicos expressos em microgramas por quilograma), um erro de arredondamento em cadeia pode ultrapassar a dose letal mediana ($DL_{50}$) ou reduzir a concentração abaixo da dose eficaz mínima, inviabilizando o tratamento e gerando resistência bacteriana.

### Engenharia Aeroespacial e Falhas Catastróficas Históricas
A indústria aeronáutica e espacial opera sob normas de toleranciamento geométrico e dimensional (GD&T) em escala de micrômetros ($10^{-6}\text{ m}$). A declaração precisa dos algarismos significativos nas especificações de desenho técnico define se as pás de uma turbina suportarão os esforços mecânicos de rotação ou colapsarão por fadiga estrutural.

A história da tecnologia registra casos trágicos decorrentes da negligência no tratamento de incertezas numéricas e conversões de escala:
1. **O Desastre da Bateria de Mísseis Patriot (1991):** Durante o conflito no Golfo Pérsico, uma bateria de mísseis Patriot falhou em interceptar um míssil Scud. A falha decorreu de um erro sistemático acumulado de truncamento de ponto flutuante: o relógio interno do sistema operava com registros de $24\text{ bits}$, convertendo décimos de segundo em frações binárias. A perda infinitesimal de algarismos decimais, multiplicada por cem horas consecutivas de operação contínua do radar, provocou um desvio temporal acumulado de aproximadamente $0,34\text{ s}$. Na velocidade hipersônica dos mísseis, essa fração de segundo deslocou a janela de rastreamento do radar em mais de seiscentos metros, resultando no impacto do míssil e na perda de 28 vidas militares.
2. **A Perda da Sonda Mars Climate Orbiter (1999):** A missão espacial da NASA de 125 milhões de dólares foi destruída na atmosfera marciana devido a uma incompatibilidade computacional entre sistemas de unidades: o software de controle em solo calculava impulsos em unidades imperiais de libra-força segundo, enquanto a espaçonave interpretava os dados na unidade padrão do Sistema Internacional (Newton segundo). A disparidade de escala e arredondamento resultou em uma trajetória de entrada atmosférica excessivamente baixa, incinerando a sonda.

### Computação Científica e Ponto Flutuante (Norma IEEE 754)
Nas ciências da computação, os processadores armazenam valores numéricos reais utilizando a norma internacional IEEE 754 para representação em ponto flutuante (precisão simples de 32 bits e precisão dupla de 64 bits). Como a memória eletrônica armazena frações na base binária, números simples em base dez como $0,1$ tornam-se dízimas periódicas infinitas em binário ($0,0001100110011..._2$). Quando algoritmos computacionais subtraem números quase idênticos sem o devido cuidado com os algarismos significativos, ocorre o grave fenômeno conhecido como **cancelamento catastrófico**, no qual os dígitos significativos mais relevantes se anulam mutuamente, amplificando o ruído numérico e provocando instabilidades em simulações meteorológicas de larga escala e na modelagem de mercados financeiros globais.

### Astrofísica e Geociências
Para investigar a evolução do cosmos e a idade geológica dos planetas, a notação científica e a ordem de grandeza são instrumentos indispensáveis. A constante da gravitação universal de Newton ($G \approx 6,674 \cdot 10^{-11}\text{ N}\cdot\text{m}^2/\text{kg}^2$), a velocidade da luz no vácuo ($c \approx 3,00 \cdot 10^8\text{ m/s}$), a idade estimada do Universo ($1,38 \cdot 10^{10}\text{ anos}$) e a constante de Hubble requerem o uso sistemático da forma canônica de potências de dez. Na geocronologia, a datação radiométrica de minerais antigos através do decaimento do Urânio-238 em Chumbo-206 exige a contagem de proporções isotópicas na faixa de partes por bilhão ($\text{ppb}$), conectando as leis da mecânica quântica subatômica à cronologia geológica das rochas terrestres.

---

## Resumo para Revisão

- **Incerteza Experimental Inevitável:** Toda medição física carrega uma incerteza oriunda da resolução instrumental finita e de erros aleatórios e sistemáticos; na física, não existem dados empíricos infinitamente precisos.
- **Estrutura dos Algarismos Significativos:** Compreende todos os algarismos corretos (garantidos pelas divisões do instrumento) somados ao primeiro e único algarismo duvidoso (avaliado pelo experimentador).
- **Regras Práticas de Identificação:**
  - Dígitos não nulos são sempre significativos.
  - Zeros situados entre dígitos não nulos são significativos.
  - Zeros à esquerda nunca são significativos (atuam meramente como marcadores da posição da vírgula).
  - Zeros à direita após a vírgula são sempre significativos (expressam precisão experimental confirmada).
- **Notação Científica Padrão:** Representada na forma $N = M \cdot 10^p$, com mantissa $1 \le |M| < 10$ e expoente $p \in \mathbb{Z}$. Todos os dígitos da mantissa são estritamente significativos, resolvendo a ambiguidade metrológica de números inteiros extensos.
- **Regras de Arredondamento (ABNT NBR 5891):**
  - Descarte de dígitos $< 5$: mantém-se o algarismo fixado inalterado.
  - Descarte de dígitos $> 5$ (ou 5 seguido de dígitos não nulos): incrementa-se em $+1$ o algarismo fixado.
  - Descarte de 5 seguido unicamente de zeros: aplica-se a regra do dígito par (se o fixado for ímpar, eleva-se para o par adjacente; se já for par, permanece inalterado), evitando viés inflacionário sistemático.
- **Operações com Medidas Experimentais:**
  - *Adição e Subtração:* Limitadas pela menor quantidade de **casas decimais** entre as parcelas somadas (princípio do alinhamento posicional da incerteza).
  - *Multiplicação e Divisão:* Limitadas pela menor quantidade de **algarismos significativos** entre os fatores que participam da operação (princípio da propagação relativa de incertezas).
- **Ordem de Grandeza com Critério Geométrico ($\sqrt{10}$):** Representa a potência de dez mais próxima do valor real. Na forma canônica $M \cdot 10^p$:
  - Se $M < \sqrt{10} \approx 3,16$, então $\text{OG} = 10^p$.
  - Se $M \ge \sqrt{10} \approx 3,16$, então $\text{OG} = 10^{p+1}$.
- [Próximo Capítulo: Estudo dos Movimentos - Posição, Referencial e Trajetória](../../cap-02-estudo-movimentos/ebooks/fis1-c02-obj1-posicao-referencial.md)

---

## Referências

- ASSOCIAÇÃO BRASILEIRA DE NORMAS TÉCNICAS. NBR 5891: Regras de arredondamento na numeração decimal. Rio de Janeiro: ABNT, 2014.
- BRASIL. Ministério da Educação. Base Nacional Comum Curricular: Educação é a Base (Ensino Médio). Brasília: MEC, 2018.
- HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. Fundamentos de Física, Volume 1: Mecânica. 10. ed. Rio de Janeiro: LTC, 2016.
- INMETRO. Vocabulário Internacional de Metrologia: Conceitos fundamentais e gerais e termos associados (VIM 2012). Duque de Caxias: INMETRO, 2012.
- NUSSENZVEIG, Herch Moysés. Curso de Física Básica, Volume 1: Mecânica. 5. ed. São Paulo: Blucher, 2013.
- RAMALHO, Francisco; FERRARO, Nicolau G.; TOLEDO, Paulo A. de. Os Fundamentos da Física, Volume 1: Mecânica. 11. ed. São Paulo: Moderna, 2015.
- TIPLER, Paul A.; MOSCA, Gene. Física para Cientistas e Engenheiros, Volume 1: Mecânica, Oscilações e Ondas, Termodinâmica. 6. ed. Rio de Janeiro: LTC, 2009.
- YOUNG, Hugh D.; FREEDMAN, Roger A. Física I: Mecânica (Sears & Zemansky). 14. ed. São Paulo: Pearson Education do Brasil, 2016.

---

> **Nota do Arquiteto:** Este e-book é 100% teórico e adota o protocolo de densificação acadêmica máxima e microaprendizagem isolada para a modelagem RAG do LLM. As 60 questões de exercícios correspondentes a este Objeto de Conhecimento deverão ser geradas posteriormente em um arquivo markdown independente (`fis1-c01-obj3-algarismos-significativos-exercicios.md`) utilizando a arquitetura da inteligência **Exercise Creator**.

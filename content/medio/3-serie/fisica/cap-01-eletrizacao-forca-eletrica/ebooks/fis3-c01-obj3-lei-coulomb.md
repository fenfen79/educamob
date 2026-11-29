---
série: "3ª Série do Ensino Médio"
disciplina: "Física"
unidade_temática: "Eletrostática"
objeto_de_conhecimento: "A Lei de Coulomb e o Princípio da Superposição de Forças"
habilidades: "EM13CNT101, EM13CNT204, EM13CNT301, EM13CNT302"
pré-requisitos: "fis3-c01-obj2-processos-eletrizacao"
nível_dificuldade: "Intermediário"
tempo_estimado_de_leitura: "35 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Lei de Coulomb", "Força Eletrostática", "Princípio da Superposição", "Constante Eletrostática", "Permissividade Elétrica", "Dielétrico", "Balança de Torção", "Decomposição Vetorial"]
fonte_bibliografica: "HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. Fundamentos de Física, Volume 3: Eletromagnetismo. 10. ed. Rio de Janeiro: LTC, 2016. // NUSSENZVEIG, Herch Moysés. Curso de Física Básica, Volume 3: Eletromagnetismo. 2. ed. São Paulo: Blucher, 2014. // PURCELL, Edward M.; MORIN, David J. Eletricidade e Magnetismo. 3. ed. Rio de Janeiro: LTC, 2015. // TIPLER, Paul A.; MOSCA, Gene. Física para Cientistas e Engenheiros, Volume 2: Eletricidade e Magnetismo, Óptica. 6. ed. Rio de Janeiro: LTC, 2009. // YOUNG, Hugh D.; FREEDMAN, Roger A. Física III: Eletromagnetismo. 14. ed. São Paulo: Pearson Education do Brasil, 2016. // BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília, DF: MEC, 2018."
---

# A Lei de Coulomb e o Princípio da Superposição de Forças

## Conceitos

O ramo da Física denominado Eletrostática dedica-se à investigação dos fenômenos decorrentes da presença de cargas elétricas em repouso relativo a um referencial inercial. Uma vez estabelecido o modelo atômico clássico da matéria e compreendidos os processos fundamentais de eletrização (atrito, contato e indução eletrostática), surge a necessidade incontornável de quantificar a interação mecânica exercida entre corpos eletrizados. A formalização matemática pioneira dessa interação ocorreu no final do século XVIII, por meio dos experimentos rigorosos desenvolvidos pelo físico e engenheiro militar francês Charles-Augustin de Coulomb, consolidando a base quantitativa sobre a qual se assenta todo o eletromagnetismo clássico (Nussenzveig, 2014, p. 8).

### O Experimento Histórico da Balança de Torção

Antes dos trabalhos de Coulomb publicados em 1785 perante a Real Academia de Ciências da França, a existência de forças elétricas atrativas e repulsivas era reconhecida apenas qualitativamente. Filósofos e cientistas anteriores, como Benjamin Franklin e Joseph Priestley, já haviam sugerido analogias entre a atração elétrica e a Lei da Gravitação Universal de Newton, propondo que a força elétrica talvez também decaísse na proporção inversa do quadrado da distância (Tipler; Mosca, 2009, p. 614). Contudo, a verificação experimental dessa hipótese esbarrava na inexistência de instrumentos dotados de sensibilidade suficiente para medir as forças minúsculas originadas por pequenas cargas eletrostáticas.

Para contornar esse obstáculo técnico, Coulomb idealizou um instrumento experimental de precisão extraordinária: a balança de torção. O dispositivo consistia em uma haste isolante leve e horizontal sustentada em seu ponto médio por um fino fio metálico vertical de prata. Em uma das extremidades da haste, fixava-se uma pequena esfera condutora móvel $A$, enquanto na outra extremidade colocava-se um contrapeso para assegurar o equilíbrio mecânico do sistema. Uma segunda esfera condutora idêntica $B$, montada em um suporte fixo, podia ser introduzida no interior da câmara de vidro selada, posicionando-se em contato inicial com a esfera $A$.

Ao eletrizar uma das esferas e permitir o contato entre ambas, a carga distribuía-se simetricamente entre $A$ e $B$. Em seguida, as duas esferas, portando cargas de mesmo sinal, passavam a se repelir com uma força eletrostática de módulo $F$. Sob a ação dessa repulsão, a haste horizontal girava, torcendo o fio de sustentação por um ângulo de deflexão $\theta$. De acordo com a lei de torção elástica (análoga angular da Lei de Hooke), o torque mecânico restaurador $\tau$ exercido pelo fio de prata é rigorosamente proporcional ao ângulo de torção:

$$\tau = \kappa_{\text{torção}} \cdot \theta$$

sendo $\kappa_{\text{torção}}$ a constante elástica de torção do fio. Ao medir o ângulo de rotação $\theta$ no equilíbrio estático, Coulomb pôde calcular com precisão microscópica a intensidade da força repulsiva $F$. Variando sistematicamente a distância de separação $d$ entre os centros das esferas e dividindo as cargas entre esferas descarregadas idênticas, Coulomb demonstrou duas conclusões experimentais decisivas:
1. A intensidade da força eletrostática entre duas cargas puntiformes é inversamente proporcional ao quadrado da distância $d$ que as separa ($F \propto 1/d^2$);
2. A intensidade da força eletrostática é diretamente proporcional ao produto dos valores absolutos das cargas elétricas participantes ($F \propto |q_1 \cdot q_2|$) (Young; Freedman, 2016, p. 74).

### Formulação Escalar da Lei de Coulomb

Considerando duas partículas eletrizadas cujas dimensões lineares são desprezíveis perante a distância mútua que as separa — denominadas formalmente cargas pontuais ou puntiformes —, a Lei de Coulomb estabelece a intensidade da força eletrostática que atua entre elas por meio da seguinte equação escalar:

$$F = k \cdot \frac{|q_1 \cdot q_2|}{d^2}$$

Nessa expressão:
- $F$ representa o módulo da força eletrostática, expresso em newtons ($\text{N}$);
- $q_1$ e $q_2$ representam os valores algébricos das cargas elétricas pontuais, medidos em coulombs ($\text{C}$);
- $d$ corresponde à distância euclidiana entre as cargas, expressa em metros ($\text{m}$);
- $k$ é a constante eletrostática de proporcionalidade característica do meio material circundante, medida em $\text{N}\cdot\text{m}^2/\text{C}^2$.

A adoção dos módulos absolutos $|q_1 \cdot q_2|$ assegura que a grandeza escalar $F$ resulte estritamente não negativa ($F \ge 0$), representando a intensidade da força mecânica. A natureza da interação decorre dos sinais das cargas:
- Se $q_1$ e $q_2$ possuem sinais iguais ($q_1 \cdot q_2 > 0$), a interação é mútua e repulsiva, impelindo cada partícula a afastar-se da outra ao longo da reta que as une;
- Se $q_1$ e $q_2$ possuem sinais opostos ($q_1 \cdot q_2 < 0$), a interação é atrativa, impelindo cada partícula a aproximar-se da outra na direção da reta que as conecta (Halliday; Resnick; Walker, 2016, p. 23).

### Interação Mútua e a Terceira Lei de Newton

É fundamental destacar o caráter rigorosamente interativo da força eletrostática à luz da Mecânica Clássica. A força que a partícula $1$ exerce sobre a partícula $2$, denotada por $\vec{F}_{12}$, e a força que a partícula $2$ exerce reciprocamente sobre a partícula $1$, denotada por $\vec{F}_{21}$, constituem um par genuíno de ação e reação no sentido da Terceira Lei de Newton (Nussenzveig, 2014, p. 11).

Isso significa que, independentemente da disparidade entre as magnitudes das cargas (por exemplo, ainda que $|q_1|$ seja cem ou um milhão de vezes superior a $|q_2|$), as duas forças satisfazem plenamente às três propriedades determinantes:
1. Apresentam exatamente a mesma intensidade em módulo: $|\vec{F}_{12}| = |\vec{F}_{21}| = F$;
2. Compartilham a mesma direção espacial, coincidente com a reta suporte imaginária que interliga os centros geométricos das duas cargas;
3. Possuem sentidos estritamente opostos: $\vec{F}_{12} = -\vec{F}_{21}$.

Por atuarem em corpos físicos distintos (a força $\vec{F}_{12}$ atua sobre a massa da carga $2$, enquanto $\vec{F}_{21}$ atua sobre a massa da carga $1$), essas forças jamais se anulam mutuamente no corpo isolado. Caso as duas partículas constituam um sistema fechado isolado de forças externas, a resultante vetorial interna total é nula ($\vec{F}_{12} + \vec{F}_{21} = \vec{0}$), conservando o momento linear total do sistema.

### Constante Eletrostática no Vácuo e Permissividade Elétrica

O valor numérico da constante de proporcionalidade $k$ depende essencialmente do sistema de unidades selecionado e do meio físico no qual as cargas estão imersas. No Sistema Internacional de Unidades (SI), a constante eletrostática no vácuo é representada por $k_0$. Seu valor teórico exato vincula-se à velocidade da luz no vácuo $c$ e à constante magnética $\mu_0$, definindo-se a permissividade elétrica do vácuo $\varepsilon_0$:

$$k_0 = \frac{1}{4\pi \varepsilon_0}$$

O valor experimental e padronizado da permissividade do vácuo no SI é:

$$\varepsilon_0 \approx 8{,}854187817 \times 10^{-12} \ \frac{\text{C}^2}{\text{N}\cdot\text{m}^2} \quad (\text{ou } \text{F/m})$$

Consequentemente, a constante eletrostática no vácuo assume o valor aproximado amplamente empregado na resolução de problemas do Ensino Médio e de exames vestibulares:

$$k_0 \approx 8{,}98755 \times 10^9 \ \frac{\text{N}\cdot\text{m}^2}{\text{C}^2} \approx 9{,}0 \times 10^9 \ \frac{\text{N}\cdot\text{m}^2}{\text{C}^2}$$

A introdução do fator geométrico $4\pi$ no denominador decorre da racionalização do Sistema Internacional, refletindo a simetria esférica tridimensional do espaço no qual o fluxo elétrico se propaga radialmente (Purcell; Morin, 2015, p. 5).

### Influência do Meio Dielétrico e a Permissividade Relativa

Quando as cargas elétricas deixam de estar situadas no vácuo e são imersas em um meio material isolante (chamado de meio dielétrico), como água pura desionizada, óleo mineral, ar atmosférico, vidro ou polietileno, a intensidade da força eletrostática entre elas sofre uma atenuação sensível. Esse fenômeno não decorre de qualquer alteração intrínseca na carga das partículas, mas sim da resposta eletrostática do meio material circundante (Tipler; Mosca, 2009, p. 617).

Sob a ação do campo elétrico gerado pelas cargas inseridas, os átomos e moléculas do dielétrico sofrem deformações em suas nuvens eletrônicas ou orientação de seus dipolos elétricos permanentes. Esse processo microscópico, denominado polarização dielétrica, faz surgir cargas elétricas induzidas na vizinhança das partículas que produzem campos contrários, enfraquecendo a atração ou repulsão líquida transmitida pelo meio.

A resposta dielétrica do meio é quantificada pela sua permissividade elétrica absoluta $\varepsilon$, frequentemente expressa em relação ao vácuo por meio da permissividade relativa ou constante dielétrica do meio, representada pelo símbolo adimensional $\varepsilon_r$ (ou $\kappa$):

$$\varepsilon_r = \frac{\varepsilon}{\varepsilon_0}$$

No meio material, a constante eletrostática efetiva $k$ passa a ser calculada por:

$$k = \frac{1}{4\pi \varepsilon} = \frac{1}{4\pi (\varepsilon_r \cdot \varepsilon_0)} = \frac{k_0}{\varepsilon_r}$$

Dessa forma, a força eletrostática $F_{\text{meio}}$ que se estabelece entre duas cargas pontuais mantidas à mesma distância $d$ dentro de um meio dielétrico homogêneo é reduzida pelo fator numérico $\varepsilon_r$:

$$F_{\text{meio}} = \frac{F_{\text{vácuo}}}{\varepsilon_r}$$

Para o ar seco à pressão de uma atmosfera e temperatura ambiente, a constante dielétrica é $\varepsilon_r \approx 1{,}00059$, permitindo utilizar na prática escolar $k_{\text{ar}} \approx k_0 \approx 9{,}0 \times 10^9 \text{ N}\cdot\text{m}^2/\text{C}^2$ sem erros expressivos. Por outro lado, para a água líquida pura a $20 \ ^\circ\text{C}$, a constante dielétrica atinge um valor elevado, $\varepsilon_r \approx 80$. Isso significa que a atração elétrica entre dois íons imersos em meio aquoso é aproximadamente $80$ vezes menor do que a observada no vácuo, propriedade físico-química crucial que possibilita a dissociação de eletrólitos e a estabilidade biológica celular (Purcell; Morin, 2015, p. 14).

### O Princípio da Superposição de Forças Eletrostáticas

A Lei de Coulomb estabelece com rigor a interação mútua entre exatamente duas cargas puntiformes isoladas. No entanto, os arranjos físicos reais frequentemente congregam múltiplos corpos eletrizados simultaneamente. A determinação da força total sobre qualquer uma dessas partículas apoia-se em um dos postulados mais nobres da Física: o Princípio da Superposição de Forças (Halliday; Resnick; Walker, 2016, p. 26).

Esse princípio postula que a força exercida entre quaisquer duas cargas pontuais específicas é perfeitamente independente da presença ou do movimento de todas as outras cargas situadas no espaço. Em consequência direta, a força eletrostática resultante $\vec{F}_{\text{res}}$ atuando sobre uma determinada carga $q_0$ em um sistema estático composto por $n$ cargas puntiformes discretas ($q_1, q_2, \dots, q_n$) é igual à soma vetorial das forças individuais exercidas isoladamente por cada uma das $n$ cargas sobre $q_0$:

$$\vec{F}_{\text{res}} = \sum_{i=1}^{n} \vec{F}_i = \vec{F}_1 + \vec{F}_2 + \dots + \vec{F}_n$$

Sendo uma adição vetorial, a determinação de $\vec{F}_{\text{res}}$ não pode ser executada por meio de uma simples soma aritmética dos módulos das forças. É imperativo respeitar estritamente a orientação geométrica e a direção de cada vetor no espaço.

### Tratamento Algébrico e Decomposição Trigonométrica no Plano Cartesiano

Em problemas bidimensionais situados no plano cartesiano $xy$, cada vetor força individual $\vec{F}_i$ atuante sobre a carga de prova pode ser decomposto em suas componentes ortogonais através de relações trigonométricas elementares. Definindo $\theta_i$ como o ângulo de inclinação do vetor $\vec{F}_i$ em relação ao semi-eixo positivo das abscissas (eixo $x$), temos:

$$F_{i,x} = F_i \cdot \cos \theta_i$$

$$F_{i,y} = F_i \cdot \sin \theta_i$$

O Princípio da Superposição projeta-se independentemente em cada eixo cartesiano:

$$F_{\text{res},x} = \sum_{i=1}^{n} F_{i,x} = F_{1,x} + F_{2,x} + \dots + F_{n,x}$$

$$F_{\text{res},y} = \sum_{i=1}^{n} F_{i,y} = F_{1,y} + F_{2,y} + \dots + F_{n,y}$$

Com as componentes ortogonais agregadas, o módulo final da força resultante é obtido pela aplicação do Teorema de Pitágoras:

$$F_{\text{res}} = \sqrt{(F_{\text{res},x})^2 + (F_{\text{res},y})^2}$$

A direção e o sentido do vetor resultante em relação ao eixo $x$ são determinados pelo arco tangente da razão entre as componentes:

$$\theta_{\text{res}} = \arctan\left(\frac{F_{\text{res},y}}{F_{\text{res},x}}\right)$$

ajustando-se o quadrante correspondente aos sinais individuais de $F_{\text{res},x}$ e $F_{\text{res},y}$. Esse procedimento analítico estruturado elimina ambiguidades conceituais e garante a resolução confiável de configurações eletrostáticas de qualquer geometria planar (Brasil, 2018, p. 553).

---

## Exemplos (Na Prática)

Para sedimentar com profundidade teórica e instrumental os conceitos expostos, analisaremos a seguir cinco cenários canônicos resolvidos minuciosamente passo a passo, explorando desde a dependência paramétrica e os efeitos do meio até configurações geométricas bidimensionais e acoplamentos com o equilíbrio estático da mecânica.

### Cenário 1: Variação Paramétrica e Influência do Meio Dielétrico

Considere duas pequenas esferas metálicas idênticas fixadas no vácuo, separadas por uma distância $d = 30 \text{ cm} = 0{,}30 \text{ m}$. As esferas encontram-se carregadas com cargas elétricas pontuais $q_1 = +4{,}0 \ \mu\text{C} = +4{,}0 \times 10^{-6} \text{ C}$ e $q_2 = -6{,}0 \ \mu\text{C} = -6{,}0 \times 10^{-6} \text{ C}$. A constante eletrostática no vácuo é $k_0 = 9{,}0 \times 10^9 \text{ N}\cdot\text{m}^2/\text{C}^2$.

**Etapa 1: Cálculo do módulo da força de atração no vácuo**
Como as cargas possuem sinais opostos (uma positiva e outra negativa), a força mútua é atrativa. Aplicando a Lei de Coulomb com os valores no Sistema Internacional:

$$F = k_0 \cdot \frac{|q_1 \cdot q_2|}{d^2}$$

Substituindo os dados:

$$F = (9{,}0 \times 10^9) \cdot \frac{|(+4{,}0 \times 10^{-6}) \cdot (-6{,}0 \times 10^{-6})|}{(0{,}30)^2}$$

Calculando o numerador:

$$|q_1 \cdot q_2| = 24{,}0 \times 10^{-12} \text{ C}^2$$

Calculando o denominador:

$$d^2 = (3{,}0 \times 10^{-1})^2 = 9{,}0 \times 10^{-2} \text{ m}^2$$

Efetuando a divisão e multiplicando por $k_0$:

$$F = (9{,}0 \times 10^9) \cdot \left(\frac{24{,}0 \times 10^{-12}}{9{,}0 \times 10^{-2}}\right) = (9{,}0 \times 10^9) \cdot (2{,}6667 \times 10^{-10}) = 2{,}4 \text{ N}$$

Portanto, cada esfera atrai a outra com uma força de intensidade $2{,}4 \text{ N}$.

**Etapa 2: Análise da alteração na força sob modificações paramétricas**
Suponha agora que a distância de separação seja duplicada ($d' = 2d = 0{,}60 \text{ m}$) e que a carga da primeira esfera seja triplicada ($q_1' = 3q_1 = +12{,}0 \ \mu\text{C}$), mantendo-se $q_2$ inalterada. Sem necessidade de refazer todas as contas do zero, podemos deduzir a nova força $F'$ por proporcionalidade analítica:

$$F' = k_0 \cdot \frac{|q_1' \cdot q_2|}{(d')^2} = k_0 \cdot \frac{|(3q_1) \cdot q_2|}{(2d)^2} = \frac{3}{4} \cdot \left(k_0 \cdot \frac{|q_1 \cdot q_2|}{d^2}\right) = \frac{3}{4} \cdot F$$

Substituindo o valor inicial de $F = 2{,}4 \text{ N}$:

$$F' = \frac{3}{4} \cdot 2{,}4 \text{ N} = 1{,}8 \text{ N}$$

O módulo da força cai para $1{,}8 \text{ N}$, demonstrando que a ampliação da distância por um fator 2 gera uma redução quadrática (dividindo por 4), enquanto a ampliação linear da carga multiplica a força por 3.

**Etapa 3: Efeito da imersão em meio aquoso dielétrico**
Mantendo as cargas originais ($q_1 = +4{,}0 \ \mu\text{C}$, $q_2 = -6{,}0 \ \mu\text{C}$) e a distância inicial $d = 0{,}30 \text{ m}$, o sistema é completamente submerso em água desionizada pura, cuja permissividade relativa é $\varepsilon_r = 80$. A força eletrostática no novo meio passa a ser:

$$F_{\text{água}} = \frac{F_{\text{vácuo}}}{\varepsilon_r} = \frac{2{,}4 \text{ N}}{80} = 0{,}030 \text{ N} = 3{,}0 \times 10^{-2} \text{ N}$$

A atração mecânica cai expressivamente de $2{,}4 \text{ N}$ para apenas $0{,}030 \text{ N}$ devido à polarização das moléculas de água ao redor de cada esfera carregada.

---

### Cenário 2: Configuração Colinear Unidimensional e Ponto de Equilíbrio

Duas cargas elétricas puntiformes fixas estão dispostas sobre o eixo horizontal $x$: a carga $q_1 = +1{,}0 \ \mu\text{C}$ posiciona-se na origem $x_1 = 0 \text{ m}$, e a carga $q_2 = +4{,}0 \ \mu\text{C}$ situa-se no ponto $x_2 = 0{,}60 \text{ m}$. O meio é o vácuo ($k_0 = 9{,}0 \times 10^9 \text{ N}\cdot\text{m}^2/\text{C}^2$).

**Etapa 1: Força resultante sobre uma terceira carga situada no ponto médio**
Uma terceira carga $q_3 = +2{,}0 \ \mu\text{C}$ é introduzida sobre o eixo $x$ exatamente no ponto médio entre $q_1$ e $q_2$, ou seja, na coordenada $x_3 = 0{,}30 \text{ m}$.
A distância entre $q_1$ e $q_3$ é $d_{13} = 0{,}30 \text{ m}$. Como ambas são positivas, $q_1$ repele $q_3$, gerando uma força $\vec{F}_{13}$ apontando no sentido positivo do eixo $x$ (para a direita). O módulo dessa força é:

$$F_{13} = k_0 \cdot \frac{q_1 \cdot q_3}{d_{13}^2} = (9{,}0 \times 10^9) \cdot \frac{(1{,}0 \times 10^{-6}) \cdot (2{,}0 \times 10^{-6})}{(0{,}30)^2} = (9{,}0 \times 10^9) \cdot \frac{2{,}0 \times 10^{-12}}{0{,}09} = 0{,}20 \text{ N}$$

A distância entre $q_2$ e $q_3$ é $d_{23} = 0{,}60 - 0{,}30 = 0{,}30 \text{ m}$. Sendo ambas positivas, $q_2$ repele $q_3$, gerando uma força $\vec{F}_{23}$ orientada no sentido negativo do eixo $x$ (para a esquerda). O módulo dessa força é:

$$F_{23} = k_0 \cdot \frac{q_2 \cdot q_3}{d_{23}^2} = (9{,}0 \times 10^9) \cdot \frac{(4{,}0 \times 10^{-6}) \cdot (2{,}0 \times 10^{-6})}{(0{,}30)^2} = (9{,}0 \times 10^9) \cdot \frac{8{,}0 \times 10^{-12}}{0{,}09} = 0{,}80 \text{ N}$$

Pelo Princípio da Superposição de Forças, a força resultante sobre $q_3$ ao longo do eixo $x$ é a soma vetorial:

$$F_{\text{res},x} = F_{13} - F_{23} = 0{,}20 \text{ N} - 0{,}80 \text{ N} = -0{,}60 \text{ N}$$

Portanto, a força resultante possui módulo de $0{,}60 \text{ N}$ e aponta para a esquerda (no sentido de aproximar-se da carga $q_1$).

**Etapa 2: Determinação da coordenada exata de equilíbrio eletrostático**
Deseja-se encontrar uma posição $x$ no eixo onde a carga $q_3$ possa ser colocada de forma a permanecer em equilíbrio mecânico translacional estático, no qual a força eletrostática resultante seja rigorosamente nula ($\vec{F}_{\text{res}} = \vec{0}$).

Como $q_1$ e $q_2$ possuem o mesmo sinal positivo, as forças exercidas por elas sobre uma carga teste só podem ter sentidos contrários no segmento compreendido entre elas ($0 < x < 0{,}60 \text{ m}$). Fora desse intervalo (à esquerda de $x=0$ ou à direita de $x=0{,}60 \text{ m}$), ambas as forças apontariam no mesmo sentido, tornando impossível o cancelamento mútuo.
Seja $x$ a posição da carga $q_3$. A distância de $q_1$ até $q_3$ é $x$, e a distância de $q_2$ até $q_3$ é $(0{,}60 - x)$. Para que a resultante se anule, os módulos das duas forças repulsivas devem ser iguais:

$$F_{13} = F_{23} \iff k_0 \cdot \frac{q_1 \cdot q_3}{x^2} = k_0 \cdot \frac{q_2 \cdot q_3}{(0{,}60 - x)^2}$$

Cancelando as grandezas comuns $k_0$ e $q_3$ em ambos os membros da igualdade:

$$\frac{q_1}{x^2} = \frac{q_2}{(0{,}60 - x)^2}$$

Essa simplificação demonstra que a posição de equilíbrio independe da intensidade e do sinal da carga $q_3$. Substituindo os valores $q_1 = 1{,}0 \ \mu\text{C}$ e $q_2 = 4{,}0 \ \mu\text{C}$:

$$\frac{1{,}0}{x^2} = \frac{4{,}0}{(0{,}60 - x)^2}$$

Como $x$ e $(0{,}60 - x)$ são comprimentos positivos, podemos extrair a raiz quadrada em ambos os lados da equação:

$$\frac{1}{x} = \frac{2}{0{,}60 - x}$$

Multiplicando em cruz:

$$0{,}60 - x = 2x \implies 3x = 0{,}60 \implies x = 0{,}20 \text{ m}$$

Conclui-se que o ponto de equilíbrio localiza-se a $0{,}20 \text{ m}$ ($20 \text{ cm}$) de $q_1$, estando mais próximo da carga de menor magnitude, o que compensa a menor carga com uma distância menor elevada ao quadrado.

---

### Cenário 3: Superposição Bidimensional em Geometria de Triângulo Equilátero

Três cargas pontuais positivas idênticas de valor $q_A = q_B = q_C = +5{,}0 \ \mu\text{C} = 5{,}0 \times 10^{-6} \text{ C}$ estão posicionadas nos vértices de um triângulo equilátero de lado $L = 0{,}50 \text{ m}$ no vácuo ($k_0 = 9{,}0 \times 10^9 \text{ N}\cdot\text{m}^2/\text{C}^2$). A base do triângulo situa-se sobre o eixo horizontal $x$, com os vértices $A$ e $B$ nas posições $(-L/2, 0)$ e $(+L/2, 0)$, respectivamente. O terceiro vértice $C$ localiza-se no eixo vertical positivo $y$. Deseja-se calcular o vetor força eletrostática resultante exercido sobre a carga $C$.

**Etapa 1: Determinação do módulo das forças individuais**
Como os lados do triângulo possuem comprimento $L = 0{,}50 \text{ m}$ e os pares de cargas envolvidos são idênticos, a intensidade da força repulsiva que a carga $A$ exerce sobre $C$ ($F_{AC}$) e a intensidade da força repulsiva que a carga $B$ exerce sobre $C$ ($F_{BC}$) são rigorosamente iguais em módulo:

$$F_{AC} = F_{BC} = k_0 \cdot \frac{q^2}{L^2}$$

Substituindo os valores numéricos:

$$F_{AC} = F_{BC} = (9{,}0 \times 10^9) \cdot \frac{(5{,}0 \times 10^{-6})^2}{(0{,}50)^2} = (9{,}0 \times 10^9) \cdot \frac{25 \times 10^{-12}}{0{,}25} = 0{,}90 \text{ N}$$

**Etapa 2: Orientação espacial e análise dos ângulos**
No triângulo equilátero, todos os ângulos internos medem $60^\circ$. A reta suporte que une $A$ a $C$ forma um ângulo de $60^\circ$ com a horizontal, inclinado para cima e para a direita. Como a interação entre $A$ e $C$ é repulsiva, o vetor $\vec{F}_{AC}$ aponta para fora do triângulo, formando um ângulo de $60^\circ$ com o semi-eixo horizontal positivo.
Simetricamente, a reta que une $B$ a $C$ inclina-se a $60^\circ$ em relação à horizontal, de modo que o vetor repulsivo $\vec{F}_{BC}$ aponta para cima e para a esquerda, formando um ângulo de $120^\circ$ com o semi-eixo horizontal positivo (ou $60^\circ$ acima do semi-eixo horizontal negativo). O ângulo total entre os dois vetores $\vec{F}_{AC}$ e $\vec{F}_{BC}$ é de $60^\circ$.

**Etapa 3: Decomposição cartesiana das forças**
Decompondo cada força nos eixos ortogonais $x$ e $y$:
Para a força $\vec{F}_{AC}$:
- $F_{AC,x} = F_{AC} \cdot \cos(60^\circ) = 0{,}90 \cdot 0{,}50 = +0{,}45 \text{ N}$
- $F_{AC,y} = F_{AC} \cdot \sin(60^\circ) = 0{,}90 \cdot \frac{\sqrt{3}}{2} \approx 0{,}90 \cdot 0{,}8660 = +0{,}7794 \text{ N}$

Para a força $\vec{F}_{BC}$:
- $F_{BC,x} = -F_{BC} \cdot \cos(60^\circ) = -0{,}90 \cdot 0{,}50 = -0{,}45 \text{ N}$
- $F_{BC,y} = F_{BC} \cdot \sin(60^\circ) = 0{,}90 \cdot \frac{\sqrt{3}}{2} \approx 0{,}90 \cdot 0{,}8660 = +0{,}7794 \text{ N}$

**Etapa 4: Soma vetorial e força resultante**
Somando as componentes nos respectivos eixos:
No eixo horizontal $x$:

$$F_{\text{res},x} = F_{AC,x} + F_{BC,x} = +0{,}45 \text{ N} - 0{,}45 \text{ N} = 0 \text{ N}$$

A simetria bilateral do arranjo anula completamente a componente horizontal líquida.
No eixo vertical $y$:

$$F_{\text{res},y} = F_{AC,y} + F_{BC,y} = 2 \cdot \left(0{,}90 \cdot \frac{\sqrt{3}}{2}\right) = 0{,}90 \sqrt{3} \approx 1{,}56 \text{ N}$$

O vetor força resultante final sobre a carga $C$ possui direção vertical, sentido ascendente (ao longo do eixo $+y$) e módulo dado por:

$$F_{\text{res}} = 0{,}90 \sqrt{3} \text{ N} \approx 1{,}56 \text{ N}$$

Esse mesmo resultado pode ser confirmado diretamente pela aplicação da Lei dos Cossenos para a soma vetorial com ângulo de $60^\circ$:

$$F_{\text{res}} = \sqrt{F^2 + F^2 + 2 F \cdot F \cdot \cos(60^\circ)} = \sqrt{F^2 + F^2 + F^2} = F\sqrt{3} = 0{,}90\sqrt{3} \approx 1{,}56 \text{ N}$$

---

### Cenário 4: Distribuição Quadrupolar nos Vértices de um Quadrado

Considere quatro cargas puntiformes dispostas nos vértices de um quadrado de lado $L = 0{,}20 \text{ m}$ no vácuo ($k_0 = 9{,}0 \times 10^9 \text{ N}\cdot\text{m}^2/\text{C}^2$). A disposição geométrica nos vértices é a seguinte:
- Vértice 1 (superior esquerdo): $q_1 = +2{,}0 \ \mu\text{C}$;
- Vértice 2 (superior direito): $q_2 = +2{,}0 \ \mu\text{C}$;
- Vértice 3 (inferior direito): $q_3 = -2{,}0 \ \mu\text{C}$;
- Vértice 4 (inferior esquerdo): $q_4 = -2{,}0 \ \mu\text{C}$.

Uma carga pontual positiva de prova $q_0 = +1{,}0 \ \mu\text{C}$ é colocada no centro geométrico $O$ do quadrado. Deseja-se calcular o módulo, a direção e o sentido da força eletrostática resultante sobre $q_0$.

**Etapa 1: Distância entre o centro e os vértices**
A diagonal do quadrado é dada por $D = L\sqrt{2}$. A distância $r$ do centro até qualquer um dos quatro vértices é a metade da diagonal:

$$r = \frac{L\sqrt{2}}{2} = \frac{0{,}20 \sqrt{2}}{2} = 0{,}10 \sqrt{2} \text{ m}$$

Elevando essa distância ao quadrado:

$$r^2 = (0{,}10 \sqrt{2})^2 = 0{,}01 \cdot 2 = 0{,}020 \text{ m}^2$$

**Etapa 2: Módulo das forças individuais**
Como todas as quatro cargas dos vértices possuem o mesmo valor absoluto $|q| = 2{,}0 \ \mu\text{C} = 2{,}0 \times 10^{-6} \text{ C}$ e estão à mesma distância $r$ de $q_0 = 1{,}0 \ \mu\text{C} = 1{,}0 \times 10^{-6} \text{ C}$, o módulo da força exercida por cada uma delas sobre $q_0$ é idêntico:

$$F_0 = k_0 \cdot \frac{|q| \cdot q_0}{r^2} = (9{,}0 \times 10^9) \cdot \frac{(2{,}0 \times 10^{-6}) \cdot (1{,}0 \times 10^{-6})}{0{,}020} = (9{,}0 \times 10^9) \cdot \frac{2{,}0 \times 10^{-12}}{0{,}020} = 0{,}90 \text{ N}$$

Cada vértice exerce individualmente uma força de intensidade $0{,}90 \text{ N}$ sobre a carga central.

**Etapa 3: Análise direcional dos vetores ao longo das diagonais**
Analisemos o comportamento das forças ao longo de cada uma das duas diagonais perpendiculares do quadrado:
1. **Diagonal principal (vértice 1 ao vértice 3):**
   - A carga $q_1$ é positiva e $q_0$ é positiva, gerando repulsão. O vetor $\vec{F}_1$ atua sobre $q_0$ empurrando-a para longe de $q_1$, ou seja, apontando ao longo da diagonal em direção ao vértice 3 (para baixo e para a direita).
   - A carga $q_3$ é negativa e $q_0$ é positiva, gerando atração. O vetor $\vec{F}_3$ atua sobre $q_0$ atraindo-a em direção ao vértice 3 (para baixo e para a direita).
   - Como os vetores $\vec{F}_1$ e $\vec{F}_3$ possuem a mesma direção e o mesmo sentido, a força resultante nessa diagonal é a soma aritmética de seus módulos:
     $$F_{13} = F_1 + F_3 = 0{,}90 \text{ N} + 0{,}90 \text{ N} = 1{,}80 \text{ N}$$
     apontando para baixo e para a direita (ângulo de $-45^\circ$ em relação à horizontal).

2. **Diagonal secundária (vértice 2 ao vértice 4):**
   - A carga $q_2$ é positiva, repelindo $q_0$ ao longo da diagonal secundária em direção ao vértice 4 (para baixo e para a esquerda).
   - A carga $q_4$ é negativa, atraindo $q_0$ em direção a si mesma, isto é, em direção ao vértice 4 (para baixo e para a esquerda).
   - Os vetores $\vec{F}_2$ e $\vec{F}_4$ atuam na mesma direção e no mesmo sentido, resultando em:
     $$F_{24} = F_2 + F_4 = 0{,}90 \text{ N} + 0{,}90 \text{ N} = 1{,}80 \text{ N}$$
     apontando para baixo e para a esquerda (ângulo de $-135^\circ$ em relação à horizontal).

**Etapa 4: Composição final dos vetores resultantes**
As duas forças resultantes diagonais, $\vec{F}_{13}$ e $\vec{F}_{24}$, possuem módulos iguais a $1{,}80 \text{ N}$ e atuam ao longo das diagonais de um quadrado, as quais são ortogonais entre si (formam um ângulo de $90^\circ$).
Decompondo nos eixos horizontal e vertical:
- Componentes horizontais: $\vec{F}_{13}$ tem componente para a direita ($+1{,}80 \cdot \cos(45^\circ)$) e $\vec{F}_{24}$ tem componente para a esquerda ($-1{,}80 \cdot \cos(45^\circ)$). Elas se anulam perfeitamente ($F_{\text{res},x} = 0$).
- Componentes verticais: ambas as forças apontam para baixo:
  $$F_{\text{res},y} = -1{,}80 \cdot \sin(45^\circ) - 1{,}80 \cdot \sin(45^\circ) = -2 \cdot \left(1{,}80 \cdot \frac{\sqrt{2}}{2}\right) = -1{,}80 \sqrt{2} \approx -2{,}55 \text{ N}$$

O módulo da força resultante final sobre a carga de teste no centro é:

$$F_{\text{res}} = 1{,}80 \sqrt{2} \text{ N} \approx 2{,}55 \text{ N}$$

orientada perpendicularmente para baixo (direção vertical, sentido negativo do eixo $y$).

---

### Cenário 5: Equilíbrio Estático de Pêndulos Eletrostáticos Duplos

Duas pequenas esferas condutoras idênticas, cada qual com massa $m = 2{,}0 \text{ g} = 2{,}0 \times 10^{-3} \text{ kg}$, encontram-se suspensas por fios isolantes inextensíveis e de massa desprezível de comprimento $L = 1{,}0 \text{ m}$, fixados a um mesmo ponto do teto. Inicialmente neutras, as esferas recebem cargas elétricas idênticas positivas $q_1 = q_2 = q$. Devido à repulsão mútua, as esferas afastam-se e atingem o equilíbrio estático mantendo uma distância de separação mútua $d = 0{,}10 \text{ m}$ ($10 \text{ cm}$). Adote a aceleração da gravidade local como $g = 10 \text{ m/s}^2$ e $k_0 = 9{,}0 \times 10^9 \text{ N}\cdot\text{m}^2/\text{C}^2$. Deseja-se calcular o valor da carga elétrica $q$ presente em cada esfera.

**Etapa 1: Diagrama de corpo livre e isolamento mecânico de uma das esferas**
Isolando a esfera situada à direita, identificamos exatamente três forças atuantes sobre ela:
1. **Força Peso ($\vec{P}$):** orientada na vertical para baixo, com módulo:
   $$P = m \cdot g = (2{,}0 \times 10^{-3} \text{ kg}) \cdot (10 \text{ m/s}^2) = 2{,}0 \times 10^{-2} \text{ N}$$
2. **Força Eletrostática de Repulsão ($\vec{F}_e$):** orientada na horizontal para a direita, dada pela Lei de Coulomb:
   $$F_e = k_0 \cdot \frac{q^2}{d^2}$$
3. **Força de Tração no fio ($\vec{T}$):** atuando ao longo do fio isolante, inclinada de um ângulo $\theta$ em relação à vertical.

**Etapa 2: Equações de equilíbrio estático**
Para que a esfera permaneça em repouso estático, a força resultante em ambos os eixos cartesianos deve ser nula:
No eixo vertical $y$:

$$\sum F_y = 0 \implies T \cdot \cos \theta - P = 0 \implies T \cdot \cos \theta = P$$

No eixo horizontal $x$:

$$\sum F_x = 0 \implies F_e - T \cdot \sin \theta = 0 \implies T \cdot \sin \theta = F_e$$

Dividindo a equação horizontal pela equação vertical, eliminamos a tração $T$:

$$\frac{T \cdot \sin \theta}{T \cdot \cos \theta} = \frac{F_e}{P} \implies \tan \theta = \frac{F_e}{P}$$

Isolando a força elétrica:

$$F_e = P \cdot \tan \theta$$

**Etapa 3: Relação geométrica para pequenas deflexões angulares**
Observando a geometria do arranjo pendular, cada fio estende-se do ponto de fixação até uma das esferas, formando um triângulo retângulo onde a hipotenusa é o comprimento do fio $L = 1{,}0 \text{ m}$ e o cateto oposto horizontal ao ângulo $\theta$ mede a metade da distância total entre as esferas, ou seja, $d/2 = 0{,}050 \text{ m}$.
Dessa forma, o seno do ângulo de inclinação é:

$$\sin \theta = \frac{d/2}{L} = \frac{0{,}050}{1{,}0} = 0{,}050$$

Para valores de $\theta$ suficientemente reduzidos ($\theta \approx 2{,}86^\circ$), a aproximação de pequenos ângulos estabelece com rigor que:

$$\tan \theta \approx \sin \theta \approx \frac{d}{2L} = 0{,}050$$

Substituindo essa aproximação geométrica na relação das forças:

$$F_e = P \cdot \left(\frac{d}{2L}\right) = (2{,}0 \times 10^{-2} \text{ N}) \cdot 0{,}050 = 1{,}0 \times 10^{-3} \text{ N}$$

A força eletrostática repulsiva entre as esferas no equilíbrio é de exatamente $1{,}0 \times 10^{-3} \text{ N}$.

**Etapa 4: Cálculo da carga elétrica $q$ pela Lei de Coulomb**
Igualando essa força à expressão da Lei de Coulomb:

$$F_e = k_0 \cdot \frac{q^2}{d^2} \implies 1{,}0 \times 10^{-3} = (9{,}0 \times 10^9) \cdot \frac{q^2}{(0{,}10)^2}$$

Isolando $q^2$:

$$q^2 = \frac{(1{,}0 \times 10^{-3}) \cdot (0{,}010)}{9{,}0 \times 10^9} = \frac{1{,}0 \times 10^{-5}}{9{,}0 \times 10^9} = \frac{1}{9} \times 10^{-14} \text{ C}^2$$

Extraindo a raiz quadrada em ambos os membros:

$$q = \sqrt{\frac{1}{9} \times 10^{-14}} = \frac{1}{3} \times 10^{-7} \text{ C} \approx 3{,}33 \times 10^{-8} \text{ C} \approx 33{,}3 \text{ nC}$$

Cada esfera metálica armazena uma carga positiva de aproximadamente $33{,}3 \text{ nC}$, evidenciando como cargas da ordem de bilionésimos de coulomb são suficientes para sustentar corpos macroscópicos em repulsão contra a gravidade terrestre.

---

## Erros Comuns

A aplicação prática da Lei de Coulomb e do Princípio da Superposição frequentemente induz concepções errôneas em alunos do Ensino Médio. A tabela a seguir categoriza os equívocos mais recorrentes, elucidando suas falhas e apresentando os raciocínios corretivos adequados:

| Padrão de Erro | Explicação | Raciocínio Corretivo |
|----------------|------------|----------------------|
| **Omissão do quadrado da distância** | O estudante escreve a fórmula como $F = k \frac{|q_1 q_2|}{d}$, assumindo linearidade com a distância em vez de decaimento quadrático inverso. | A força decai proporcionalmente a $1/d^2$. Se a distância entre duas partículas for triplicada, a força reduz-se por um fator de nove ($3^2 = 9$), e não por três. |
| **Soma escalar dos módulos em problemas multidimensionais** | Somar simplesmente as grandezas aritméticas das forças individuais atuantes sobre uma carga ($F_{\text{res}} = F_1 + F_2$), ignorando ângulos e orientações. | Força é uma grandeza vetorial. As forças devem ser decompostas nos eixos ortogonais ($x$ e $y$) por trigonometria antes de somar suas componentes, computando $F_{\text{res}} = \sqrt{F_x^2 + F_y^2}$. |
| **Violação da Terceira Lei de Newton para cargas desiguais** | Supor que uma carga maior (ex: $+100 \ \mu\text{C}$) exerce uma força repulsiva mais intensa sobre uma carga menor (ex: $+1 \ \mu\text{C}$) do que a força que recebe de volta. | O par de forças constitui ação e reação em corpos distintos. Pelo produto simétrico $|q_1 \cdot q_2|$, ambas as forças possuem exatamente o mesmo módulo ($|\vec{F}_{12}| = |\vec{F}_{21}|$), mesma direção e sentidos contrários. |
| **Inclusão de sinais algébricos no cálculo do módulo** | Substituir cargas negativas diretamente como números negativos na fórmula escalar, obtendo forças com módulo negativo e gerando confusão vetorial. | Deve-se utilizar estritamente o módulo das cargas ($|q_1 \cdot q_2|$). Os sinais servem exclusivamente para determinar a natureza física da interação (atração ou repulsão) no diagrama de corpo livre. |
| **Manutenção da distância em centímetros sem conversão para metros** | Utilizar valores de distância expressos em centímetros diretamente no cálculo, distorcendo o resultado em ordens de magnitude. | As unidades devem respeitar estritamente o SI. Centímetros devem ser convertidos em metros dividindo por 100 ($d = 10 \text{ cm} = 0{,}10 \text{ m}$), de modo que $d^2 = 10^{-2} \text{ m}^2$. |
| **Ignorar a constante dielétrica do meio material** | Empregar a constante do vácuo $k_0 \approx 9{,}0 \times 10^9 \text{ N}\cdot\text{m}^2/\text{C}^2$ para cargas imersas em líquidos como a água. | Meios materiais dielétricos atenuam o campo elétrico por polarização. A força real no meio é dada por $F_{\text{meio}} = F_{\text{vácuo}} / \varepsilon_r$, onde na água $\varepsilon_r \approx 80$. |

*(Nota de Integração: Usado pelo Mob.me para corrigir proativamente e pelo SPA para gerar alternativas incorretas nos quizzes futuros)*

---

## Conexões Interdisciplinares

A formulação matemática da Lei de Coulomb transcende os limites tradicionais da física mecânica, constituindo um dos pilares estruturantes das ciências naturais e da engenharia moderna:

- **Química Estrutural e Ligações Químicas:** A coesão da matéria em nível atômico e molecular é regida predominantemente pela força eletrostática de Coulomb. Na formação do retículo cristalino de compostos iônicos (como o cloreto de sódio, $\text{NaCl}$), a energia de rede decorre diretamente da atração coulômbica entre os cátions $\text{Na}^+$ e os ânions $\text{Cl}^-$, balanceada pela repulsão quântica de curto alcance entre seus elétrons de caroço. Além disso, a solubilidade e a dissociação eletrolítica de sais em solventes decorrem diretamente da constante dielétrica do líquido; a elevada constante da água ($\varepsilon_r \approx 80$) atenua as forças de atração interna do cristal, permitindo que as moléculas polares de água estabilizem os íons dissociados por hidratação.
- **Biologia Molecular e Eletrofisiologia:** Os canais iônicos presentes nas membranas das células neuronais e musculares operam controlando fluxos de íons potássio ($\text{K}^+$), sódio ($\text{Na}^+$) e cálcio ($\text{Ca}^{2+}$). A seletividade desses canais baseia-se em anéis de aminoácidos carregados cujas forças de Coulomb interagem seletivamente com o raio iônico de cada elemento químico. A diferença de concentração iônica gera o potencial elétrico de repouso da membrana celular, viabilizando a propagação dos potenciais de ação no sistema nervoso humano.
- **Engenharia Ambiental e Controle de Poluição:** Os precipitadores eletrostáticos industriais são equipamentos fundamentais instalados em chaminés de usinas termoelétricas e indústrias cimenteiras. Ao passarem por eletrodos sob altíssima tensão, as partículas sólidas de fuligem e cinzas são ionizadas negativamente e, sob a ação das intensas forças de Coulomb exercidas por placas coletoras com carga positiva oposta, são atraídas e recolhidas, evitando a dispersão de toneladas de particulados tóxicos na atmosfera.
- **Tecnologia de Manufatura e Impressão:** Processos industriais como a pintura eletrostática a pó utilizam a Lei de Coulomb para garantir acabamentos homogêneos em peças metálicas automotivas e eletrodomésticos. O pó de polímero é pulverizado e eletrizado com uma carga positiva, enquanto a lataria da peça é aterrada ou carregada negativamente; as forças coulômbicas garantem que a tinta seja atraída uniformemente até mesmo para ranhuras e regiões de difícil acesso geométrico, minimizando desperdício de material.
- **Meteorologia e Fenômenos Atmosféricos:** No interior das nuvens de tempestade do tipo cumulonimbus, intensas correntes ascendentes provocam atrito contínuo entre cristais de gelo e granizo, gerando uma separação vertical maciça de cargas elétricas. Quando a intensidade acumulada das forças eletrostáticas supera o limite de ruptura da rigidez dielétrica do ar atmosférico (aproximadamente $3 \times 10^6 \text{ N/C}$), ocorre a ionização brusca das moléculas de ar, deflagrando a descarga elétrica atmosférica violenta conhecida como raio.

---

## Resumo para Revisão

- A Lei de Coulomb quantifica a intensidade da força mecânica exercida entre duas cargas elétricas pontuais em repouso no espaço.
- O módulo da força escalar é regido por $F = k \cdot \frac{|q_1 \cdot q_2|}{d^2}$, exibindo proporcionalidade direta com o produto dos módulos das cargas e dependência com o inverso do quadrado da distância euclidiana de separação.
- A força eletrostática obedece rigorosamente à Terceira Lei de Newton: as forças exercidas entre duas cargas formam um par de ação e reação, possuindo mesmo módulo, mesma direção ao longo da linha que as une e sentidos estritamente opostos, atuando em corpos distintos.
- No vácuo, a constante de proporcionalidade no Sistema Internacional é $k_0 \approx 9{,}0 \times 10^9 \text{ N}\cdot\text{m}^2/\text{C}^2$, relacionada à permissividade do vácuo por $k_0 = \frac{1}{4\pi \varepsilon_0}$.
- Em meios materiais dielétricos, a polarização atômica atenua a interação eletrostática por um fator numérico igual à constante dielétrica relativa $\varepsilon_r$, reduzindo a força para $F_{\text{meio}} = F_{\text{vácuo}} / \varepsilon_r$.
- O Princípio da Superposição de Forças postula que a força resultante exercida sobre uma determinada carga pontual devida a um conjunto de cargas discretas é igual à soma vetorial das forças eletrostáticas individuais: $\vec{F}_{\text{res}} = \sum_{i=1}^n \vec{F}_i$.
- Em problemas bidimensionais planos, decompõem-se os vetores força nos eixos ortogonais cartesianos $x$ e $y$ via trigonometria ($\cos \theta$ e $\sin \theta$), computando o módulo final pelo Teorema de Pitágoras ($F_{\text{res}} = \sqrt{F_x^2 + F_y^2}$).

- [Próximo Tópico - Campo Elétrico e Linhas de Força](fis3-c01-obj4-campo-eletrico)

*(Nota de Integração: Usado para respostas curtas e futuras sessões de revisão no app)*

---

## Referências

- BRASIL. Ministério da Educação. Base Nacional Comum Curricular: Educação é a Base. Brasília, DF: MEC, 2018.
- HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. Fundamentos de Física, Volume 3: Eletromagnetismo. 10. ed. Rio de Janeiro: LTC, 2016.
- NUSSENZVEIG, Herch Moysés. Curso de Física Básica, Volume 3: Eletromagnetismo. 2. ed. São Paulo: Blucher, 2014.
- PURCELL, Edward M.; MORIN, David J. Eletricidade e Magnetismo. 3. ed. Rio de Janeiro: LTC, 2015.
- TIPLER, Paul A.; MOSCA, Gene. Física para Cientistas e Engenheiros, Volume 2: Eletricidade e Magnetismo, Óptica. 6. ed. Rio de Janeiro: LTC, 2009.
- YOUNG, Hugh D.; FREEDMAN, Roger A. Física III: Eletromagnetismo. 14. ed. São Paulo: Pearson Education do Brasil, 2016.

---

> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`fis3-c01-obj3-lei-coulomb-exercicios.md`) utilizando a skill **Exercise Creator**.

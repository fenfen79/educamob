---
série: "2ª Série"
disciplina: "Química"
unidade_temática: "Soluções-Tampão, Hidrólise Salina e Titulação"
objeto_de_conhecimento: "Hidrólise Salina, Constante Kh e Cálculo de pH em Soluções Salinas"
habilidades: "EM13CNT101, EM13CNT301, EM13CNT302"
pré-requisitos: "Autoionização da Água, Produto Iônico Kw e Escalas de pH e pOH (qui2-c10-obj2-produto-ionico-agua-ph-poh.md)"
nível_dificuldade: "Avançado"
tempo_estimado_de_leitura: "35 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Hidrólise Salina", "Constante de Hidrólise Kh", "Grau de Hidrólise", "Sais de Ácido Fraco e Base Forte", "Sais de Ácido Forte e Base Fraca", "pH de Soluções Salinas", "Cátions Hidratados", "Ânions Básicos"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); FELTRE, Ricardo. Química: Físico-Química (Volume 2). Moderna, 2004; ATKINS, Peter; JONES, Loretta. Princípios de Química. Bookman, 2018; BROWN, Theodore L. et al. Química: A Ciência Central. Pearson, 2016; SKOOG, Douglas A. et al. Fundamentos de Química Analítica. Cengage, 2014."
---

# Hidrólise Salina, Constante Kh e Cálculo de pH em Soluções Salinas

## Conceitos

### 1. O Fenômeno Físico-Químico da Hidrólise Salina
Na química elementar, a reação entre um ácido e uma base é comumente denominada "neutralização", sugerindo intuitivamente que a dissolução de qualquer sal em água pura resultará sempre em uma solução perfeitamente neutra com $pH = 7{,}00$ a $25\,^\circ\text{C}$. No entanto, medições potenciométricas rigorosas no laboratório revelam que muitas soluções salinas exibem acentuado caráter ácido ou básico. 

O cloreto de amônio ($\text{NH}_4\text{Cl}$), por exemplo, dissolvido em água desionizada, gera uma solução nitidamente ácida ($pH \approx 5{,}1$). Já o acetato de sódio ($\text{CH}_3\text{COONa}$) produz um meio francamente alcalino ($pH \approx 8{,}9$). 

Esse comportamento decorre da **hidrólise salina**: a reação de equilíbrio iônico em que os íons constituintes do sal (cátions ou ânions) reagem quimicamente com as moléculas de água do solvente, alterando o balanço estequiométrico natural entre os íons hidrogênio/hidrônio ($\text{H}^+$) e os íons hidróxido ($\text{OH}^-$) estabelecido pela autoionização da água (Feltre, 2004, p. 288).

### 2. O Princípio Termodinâmico da Força Ácido-Base Conjugada
A ocorrência e a extensão da hidrólise salina são governadas estritamente pela teoria protônica de Brønsted-Lowry:
- **Ânions provenientes de ácidos fortes** (como $\text{Cl}^-$, $\text{NO}_3^-$, $\text{SO}_4^{2-}$, $\text{ClO}_4^-$) são bases conjugadas de força termodinamicamente desprezível. Possuem afinidade insignificante pelo próton $\text{H}^+$ e, portanto, **não sofrem hidrólise**, permanecendo como ânions espectadores solvatados.
- **Ânions provenientes de ácidos fracos** (como $\text{CH}_3\text{COO}^-$, $\text{F}^-$, $\text{CN}^-$, $\text{NO}_2^-$) são bases conjugadas relativamente fortes. Eles competem avidamente pelo próton da molécula de água, capturando $\text{H}^+$ e liberando íons $\text{OH}^-$ livres no meio aquoso:
$$\text{A}^-_{(aq)} + \text{H}_2\text{O}_{(l)} \rightleftharpoons \text{HA}_{(aq)} + \text{OH}^-_{(aq)}$$
- **Cátions provenientes de bases fortes** (como $\text{Na}^+$, $\text{K}^+$, $\text{Li}^+$, $\text{Ca}^{2+}$, $\text{Ba}^{2+}$) são ácidos conjugados inertes. Não interagem covalentemente com o oxigênio da água para quebrar a ligação $\text{O}-\text{H}$ e **não sofrem hidrólise**.
- **Cátions provenientes de bases fracas** (como $\text{NH}_4^+$, $\text{CH}_3\text{NH}_3^+$, $\text{Fe}^{3+}$, $\text{Al}^{3+}$) são ácidos conjugados ativos. Ao sofrerem hidratação, desprotonam a molécula de água liberando íons $\text{H}^+$ livres:
$$\text{NH}^+_{4(aq)} + \text{H}_2\text{O}_{(l)} \rightleftharpoons \text{NH}_{3(aq)} + \text{H}_3\text{O}^+_{(aq)}$$

### 3. Classificação dos Sais e Comportamento em Solução Aquosa

#### A. Sal de Ácido Forte e Base Forte (ex: $\text{NaCl}$, $\text{KNO}_3$, $\text{NaClO}_4$)
- Cátion ($\text{Na}^+$): derivado da base forte $\text{NaOH}$ $\implies$ não hidrolisa.
- Ânion ($\text{Cl}^-$): derivado do ácido forte $\text{HCl}$ $\implies$ não hidrolisa.
- **Resultado:** Não ocorre nenhuma perturbação no produto iônico da água. A solução salina permanece estritamente **neutra**:
$$[\text{H}^+] = [\text{OH}^-] = 10^{-7}\,\text{mol/L} \implies pH = 7{,}00 \quad (\text{a } 25\,^\circ\text{C})$$

#### B. Sal de Ácido Fraco e Base Forte (ex: $\text{CH}_3\text{COONa}$, $\text{KCN}$, $\text{NaNO}_2$)
- Cátion ($\text{Na}^+$): espectador (não hidrolisa).
- Ânion ($\text{CH}_3\text{COO}^-$): hidrolisa a água capturando $\text{H}^+$:
$$\text{CH}_3\text{COO}^-_{(aq)} + \text{H}_2\text{O}_{(l)} \rightleftharpoons \text{CH}_3\text{COOH}_{(aq)} + \text{OH}^-_{(aq)}$$
- **Resultado:** A geração contínua de íons $\text{OH}^-$ no equilíbrio torna a solução **básica (alcalina)**:
$$[\text{OH}^-] > [\text{H}^+] \implies pH > 7{,}00 \quad (\text{a } 25\,^\circ\text{C})$$

#### C. Sal de Ácido Forte e Base Fraca (ex: $\text{NH}_4\text{Cl}$, $\text{FeCl}_3$, $\text{Al(NO}_3)_3$)
- Ânion ($\text{Cl}^-$): espectador (não hidrolisa).
- Cátion ($\text{NH}_4^+$): hidrolisa a água liberando $\text{H}^+$:
$$\text{NH}^+_{4(aq)} + \text{H}_2\text{O}_{(l)} \rightleftharpoons \text{NH}_{3(aq)} + \text{H}^+_{(aq)}$$
- **Resultado:** O acúmulo de íons $\text{H}^+$ livres torna a solução salina **ácida**:
$$[\text{H}^+] > [\text{OH}^-] \implies pH < 7{,}00 \quad (\text{a } 25\,^\circ\text{C})$$

#### D. Sal de Ácido Fraco e Base Fraca (ex: $\text{NH}_4\text{F}$, $\text{CH}_3\text{COONH}_4$, $\text{NH}_4\text{CN}$)
Neste caso, tanto o cátion quanto o ânion sofrem hidrólise simultânea no meio aquoso:
$$\text{NH}^+_{4(aq)} + \text{H}_2\text{O}_{(l)} \rightleftharpoons \text{NH}_{3(aq)} + \text{H}^+_{(aq)}$$
$$\text{CN}^-_{(aq)} + \text{H}_2\text{O}_{(l)} \rightleftharpoons \text{HCN}_{(aq)} + \text{OH}^-_{(aq)}$$
O caráter ácido, básico ou neutro da solução depende do confronto direto entre a força do ácido fraco ($K_a$) e a força da base fraca ($K_b$) progenitoras:
1. **Se $K_a = K_b$:** As taxas de hidrólise equilibram-se perfeitamente $\implies$ Solução **neutra** ($pH = 7{,}00$). Exemplo clássico: acetato de amônio ($\text{CH}_3\text{COONH}_4$), onde $K_a(\text{CH}_3\text{COOH}) = 1{,}8 \times 10^{-5}$ e $K_b(\text{NH}_3) = 1{,}8 \times 10^{-5}$.
2. **Se $K_a > K_b$:** O cátion hidrolisa com maior intensidade do que o ânion, gerando excesso líquido de íons $\text{H}^+$ $\implies$ Solução **ácida** ($pH < 7{,}00$). Exemplo: fluoreto de amônio ($\text{NH}_4\text{F}$), onde $K_a(\text{HF}) = 6{,}8 \times 10^{-4} > K_b(\text{NH}_3) = 1{,}8 \times 10^{-5}$.
3. **Se $K_b > K_a$:** O ânion hidrolisa mais extensamente que o cátion, prevalecendo a geração de $\text{OH}^-$ $\implies$ Solução **básica** ($pH > 7{,}00$). Exemplo: cianeto de amônio ($\text{NH}_4\text{CN}$), onde $K_b(\text{NH}_3) = 1{,}8 \times 10^{-5} > K_a(\text{HCN}) = 4{,}9 \times 10^{-10}$.

### 4. Dedução Matemática da Constante de Hidrólise ($K_h$)
A **constante de hidrólise ($K_h$)** é a constante de equilíbrio específica que quantifica a reação do íon hidrolisado com a água líquida.

Considere a hidrólise aniônica em um sal de ácido fraco e base forte:
$$\text{A}^-_{(aq)} + \text{H}_2\text{O}_{(l)} \rightleftharpoons \text{HA}_{(aq)} + \text{OH}^-_{(aq)}$$
A expressão analítica da constante de equilíbrio é:
$$K_h = \frac{[\text{HA}][\text{OH}^-]}{[\text{A}^-]}$$

Multiplicando o numerador e o denominador dessa expressão pela concentração molar $[\text{H}^+]$:
$$K_h = \frac{[\text{HA}][\text{OH}^-][\text{H}^+]}{[\text{A}^-][\text{H}^+]}$$

Reconhecendo que $[\text{H}^+][\text{OH}^-] = K_w$ (produto iônico da água) e que $\frac{[\text{H}^+][\text{A}^-]}{[\text{HA}]} = K_a$ (constante de ionização ácida):
$$K_h = \frac{K_w}{K_a}$$

De modo rigorosamente análogo, para a hidrólise de um cátion proveniente de base fraca ($\text{B}^+$):
$$\text{B}^+_{(aq)} + \text{H}_2\text{O}_{(l)} \rightleftharpoons \text{BOH}_{(aq)} + \text{H}^+_{(aq)}$$
$$K_h = \frac{K_w}{K_b}$$

Para a hidrólise simultânea de cátion e ânion em sal de ácido fraco e base fraca:
$$K_h = \frac{K_w}{K_a \cdot K_b}$$

### 5. O Grau de Hidrólise ($\alpha_h$) e o Cálculo Quantitativo de pH
O **grau de hidrólise ($\alpha_h$)** representa a fração de mols de sal que efetivamente reagiu com a água:
$$\alpha_h = \frac{\text{mols de íons hidrolisados}}{\text{mols de íons inicialmente dissolvidos}}$$

Para um sal de ácido fraco e base forte de concentração molar inicial $M$:
$$K_h = \frac{M \alpha_h^2}{1 - \alpha_h} \approx M \alpha_h^2 \implies \alpha_h = \sqrt{\frac{K_h}{M}} = \sqrt{\frac{K_w}{K_a \cdot M}}$$

Como $[\text{OH}^-] = M \alpha_h = \sqrt{\frac{K_w \cdot M}{K_a}}$:
Aplicando o operador logarítmico negativo ($pOH = -\log[\text{OH}^-]$) e convertendo para pH ($pH = 14 - pOH$):
$$pH = 7 + \frac{1}{2} pK_a + \frac{1}{2} \log M$$

Para um sal de ácido forte e base fraca, o desenvolvimento matemático análogo resulta em:
$$[\text{H}^+] = M \alpha_h = \sqrt{\frac{K_w \cdot M}{K_b}}$$
$$pH = 7 - \frac{1}{2} pK_b - \frac{1}{2} \log M$$

Para um sal de ácido fraco e base fraca (independente da concentração $M$ na primeira aproximação):
$$pH = 7 + \frac{1}{2} pK_a - \frac{1}{2} pK_b$$

## Exemplos (Na Prática)

### Exemplo 1: Cálculo Analítico do pH de uma Solução de Acetato de Sódio
Calcular o valor exato do $pH$ de uma solução aquosa de acetato de sódio ($\text{CH}_3\text{COONa}$) preparada na concentração de $0{,}10\,\text{mol/L}$ a $25\,^\circ\text{C}$. Dados: $K_a(\text{CH}_3\text{COOH}) = 1{,}8 \times 10^{-5}$; $K_w = 1{,}0 \times 10^{-14}$; $\log(7{,}5) = 0{,}88$.

**Passo 1: Identificar a reação de hidrólise e calcular a constante $K_h$:**
O acetato de sódio dissocia-se completamente:
$$\text{CH}_3\text{COONa}_{(s)} \to \text{Na}^+_{(aq)} + \text{CH}_3\text{COO}^-_{(aq)}$$
Como $[\text{CH}_3\text{COONa}] = 0{,}10\,\text{mol/L}$, a concentração do íon acetato é $[\text{CH}_3\text{COO}^-] = 0{,}10\,\text{mol/L}$. O íon $\text{Na}^+$ é inerte. A reação de hidrólise do acetato é:
$$\text{CH}_3\text{COO}^-_{(aq)} + \text{H}_2\text{O}_{(l)} \rightleftharpoons \text{CH}_3\text{COOH}_{(aq)} + \text{OH}^-_{(aq)}$$
$$K_h = \frac{K_w}{K_a} = \frac{1{,}0 \times 10^{-14}}{1{,}8 \times 10^{-5}} \approx 5{,}56 \times 10^{-10}$$

**Passo 2: Determinar a concentração de íons $[\text{OH}^-]$ no equilíbrio:**
Como $K_h$ é extremamente pequeno ($5{,}56 \times 10^{-10}$), $\alpha_h \ll 0{,}05$:
$$[\text{OH}^-] = \sqrt{K_h \cdot M} = \sqrt{5{,}56 \times 10^{-10} \times 0{,}10} = \sqrt{5{,}56 \times 10^{-11}} = \sqrt{55{,}6 \times 10^{-12}} \approx 7{,}46 \times 10^{-6}\,\text{mol/L}$$

**Passo 3: Calcular o pOH e o pH:**
$$pOH = -\log[\text{OH}^-] = -\log(7{,}46 \times 10^{-6}) = 6 - \log(7{,}46) \approx 6 - 0{,}88 = 5{,}12$$
$$pH = 14{,}00 - pOH = 14{,}00 - 5{,}12 = 8{,}88$$
A solução é de fato alcalina ($pH = 8{,}88$), corroborando o fundamento teórico da hidrólise aniônica.

### Exemplo 2: Previsão Qualitativa e Quantitativa para Cloreto de Amônio
Uma solução aquosa de cloreto de amônio ($\text{NH}_4\text{Cl}$) $0{,}20\,\text{mol/L}$ é testada em bancada. Sabendo que $K_b(\text{NH}_3) = 1{,}8 \times 10^{-5}$ e $\log(1{,}05) = 0{,}02$, calcular seu pH.

**Resolução:**
1. O cátion $\text{NH}_4^+$ hidrolisa:
$$\text{NH}^+_{4(aq)} + \text{H}_2\text{O}_{(l)} \rightleftharpoons \text{NH}_{3(aq)} + \text{H}^+_{(aq)}$$
$$K_h = \frac{K_w}{K_b} = \frac{1{,}0 \times 10^{-14}}{1{,}8 \times 10^{-5}} = 5{,}56 \times 10^{-10}$$
2. Concentração de hidrogênio gerada:
$$[\text{H}^+] = \sqrt{K_h \cdot M} = \sqrt{5{,}56 \times 10^{-10} \times 0{,}20} = \sqrt{1{,}11 \times 10^{-10}} \approx 1{,}05 \times 10^{-5}\,\text{mol/L}$$
3. Cálculo do pH:
$$pH = -\log(1{,}05 \times 10^{-5}) = 5 - \log(1{,}05) = 5 - 0{,}02 = 4{,}98$$
O valor experimental confirma a acidez da solução salina ($pH \approx 4{,}98$).

## Erros Comuns

| Concepção Incorreta | Realidade Físico-Química e Justificativa Teórica |
| :--- | :--- |
| Afirmar genericamente que toda reação de neutralização produz sempre uma solução neutra de pH 7. | A neutralização só gera pH rigorosamente 7 se tanto o ácido quanto a base forem fortes. A reação de ácido fraco com base forte gera sal básico; ácido forte com base fraca gera sal ácido. |
| Supor que íons cloreto ($\text{Cl}^-$) ou sódio ($\text{Na}^+$) sofram hidrólise em água. | $\text{Na}^+$ e $\text{Cl}^-$ derivam de eletrólitos fortes. Suas espécies conjugadas não possuem reatividade suficiente com a água para hidrolisar sob condições ambientes normais. |
| Deduzir que o valor da constante de hidrólise $K_h$ aumenta quando a força do ácido fraco progenitor aumenta. | A relação termodinâmica é inversa: $K_h = K_w / K_a$. Quanto mais fraco for o ácido (menor $K_a$), mais forte será sua base conjugada e, consequentemente, **maior será a constante de hidrólise $K_h$**. |
| Acreditar que sais de ácido fraco e base fraca tenham sempre pH 7 porque "ambos os lados são fracos". | O pH depende da magnitude comparativa entre $K_a$ e $K_b$. Se $K_a > K_b$, o pH será ácido; se $K_b > K_a$, será alcalino; somente se $K_a = K_b$ a solução será neutra. |
| Esquecer que a constante $K_w$ depende da temperatura ao calcular $K_h$. | $K_h = K_w / K_a$. Se a temperatura for diferente de $25\,^\circ\text{C}$, deve-se utilizar o valor real de $K_w$ na temperatura da medição, pois $K_w$ varia consideravelmente com o aquecimento. |

## Conexões Interdisciplinares

### 1. Tratamento de Água e Saneamento Básico: Coagulação por Sulfato de Alumínio
Nas Estações de Tratamento de Água (ETA), a etapa de coagulação para remoção de argila em suspensão utiliza sulfato de alumínio, $\text{Al}_2(\text{SO}_4)_3$. O íon alumínio trivalente solvatado $[\text{Al}(\text{H}_2\text{O})_6]^{3+}$ atua como um ácido poliprótico de força comparável ao ácido fosfórico, sofrendo hidrólise intensa que libera prótons livres:
$$[\text{Al}(\text{H}_2\text{O})_6]^{3+}_{(aq)} + 3\,\text{H}_2\text{O}_{(l)} \rightleftharpoons \text{Al(OH)}_{3(s)}\text{ [floco insolúvel]} + 3\,\text{H}_3\text{O}^+_{(aq)}$$
A liberação de $\text{H}_3\text{O}^+$ acidifica severamente a água bruta tratada. Para evitar corrosão nas tubulações da rede de distribuição e garantir a precipitação volumosa do hidróxido de alumínio gelatinoso, as ETAs injetam hidróxido de cálcio (cal hidratada, $\text{Ca(OH)}_2$) para neutralizar o excesso de acidez resultante da hidrólise salina.

### 2. Gastronomia e Confeitaria: O Papel do Bicarbonato de Sódio
O fermento químico e o bicarbonato de sódio ($\text{NaHCO}_3$) são amplamente empregados na panificação e culinária. Ao se dissolver em massas úmidas, o ânion hidrogenocarbonato ($\text{HCO}_3^-$) sofre hidrólise salina ligeiramente alcalinizante ($pH \approx 8{,}3$):
$$\text{HCO}_3^- + \text{H}_2\text{O} \rightleftharpoons \text{H}_2\text{CO}_3 + \text{OH}^-$$
Esse leve meio alcalino favorece termodinamicamente a Reação de Maillard entre açúcares redutores e aminoácidos de proteínas da massa sob temperatura de forno, acelerando o escurecimento dourado e a produção de aromas e compostos voláteis característicos de pães e biscoitos crocantes.

### 3. Fisiologia e Terapia Intensiva: Correção de Acidose com Bicarbonato
Na medicina de urgência, pacientes em choque séptico ou cetoacidose diabética grave frequentemente desenvolvem acidose metabólica severa ($pH < 7{,}10$). A infusão intravenosa controlada de solução aquosa hipertônica ou isotônica de bicarbonato de sódio ($\text{NaHCO}_3$) aproveita o equilíbrio da hidrólise salina aniônica: os ânions $\text{HCO}_3^-$ infundidos ligam-se aos prótons $\text{H}^+$ livres circulantes no plasma, convertendo-se em $\text{H}_2\text{CO}_3$, que é rapidamente eliminado pelos pulmões como gás carbônico ($\text{CO}_2$), restabelecendo o pH plasmático à faixa de compatibilidade biológica ($7{,}35\text{ a }7{,}45$).

## Resumo para Revisão

- **Hidrólise Salina:** Reação entre cátions ou ânions provenientes de eletrólitos fracos com as moléculas de água, modificando o balanço de $[\text{H}^+]$ e $[\text{OH}^-]$.
- **Espécies Inertes:** Cátions de bases fortes ($\text{Na}^+, \text{K}^+, \text{Ca}^{2+}$) e ânions de ácidos fortes ($\text{Cl}^-, \text{NO}_3^-, \text{SO}_4^{2-}$) não sofrem hidrólise.
- **Sal de Ácido Fraco + Base Forte:** O ânion hidrolisa $\implies$ Meio **Básico** ($pH > 7$). Constante: $K_h = K_w / K_a$.
- **Sal de Ácido Forte + Base Fraca:** O cátion hidrolisa $\implies$ Meio **Ácido** ($pH < 7$). Constante: $K_h = K_w / K_b$.
- **Sal de Ácido Fraco + Base Fraca:** Ambos os íons hidrolisam. O pH final é determinado pela comparação entre $K_a$ e $K_b$:
  - Se $K_a > K_b \implies$ Ácido.
  - Se $K_b > K_a \implies$ Básico.
  - Se $K_a = K_b \implies$ Neutro.
  - Constante global: $K_h = K_w / (K_a \cdot K_b)$.
- **Cálculo de pH:**
  - Solução de sal de ácido fraco e base forte: $[\text{OH}^-] = \sqrt{K_h \cdot M}$.
  - Solução de sal de ácido forte e base fraca: $[\text{H}^+] = \sqrt{K_h \cdot M}$.

## Referências

- ATKINS, Peter; JONES, Loretta; LAVERMAN, Leroy. **Princípios de Química**: Questionando a vida moderna e o meio ambiente. 7. ed. Porto Alegre: Bookman, 2018.
- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**: Ensino Médio — Área de Ciências da Natureza e suas Tecnologias. Brasília: MEC, 2018.
- BROWN, Theodore L. et al. **Química**: A Ciência Central. 13. ed. São Paulo: Pearson Education do Brasil, 2016.
- CHANG, Raymond; GOLDSBY, Kenneth A. **Química**. 11. ed. Porto Alegre: AMGH, 2013.
- FELTRE, Ricardo. **Química**: Físico-Química. v. 2. 6. ed. São Paulo: Moderna, 2004.
- SKOOG, Douglas A. et al. **Fundamentos de Química Analítica**. 9. ed. São Paulo: Cengage Learning, 2014.

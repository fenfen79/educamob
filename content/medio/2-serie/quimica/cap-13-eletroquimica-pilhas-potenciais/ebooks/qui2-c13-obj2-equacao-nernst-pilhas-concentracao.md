---
série: "2ª Série"
disciplina: "Química"
unidade_temática: "Eletroquímica I — Pilhas Galvânicas e Potenciais de Eletrodo"
objeto_de_conhecimento: "Efeito da Concentração, Equação de Nernst e Pilhas de Concentração"
habilidades: "EM13CNT101, EM13CNT301, EM13CNT302"
pré-requisitos: "Pilhas Galvânicas e Potenciais Padrão (qui2-c13-obj1-pilhas-galvanicas-daniell-potenciais.md)"
nível_dificuldade: "Avançado"
tempo_estimado_de_leitura: "35 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Equação de Nernst", "Potencial Eletroquímico Não Padrão", "Quociente de Reação Q", "Pilhas de Concentração", "Esgotamento da Pilha", "Constante de Equilíbrio Eletroquímica", "Eletrodo Seletivo"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); FELTRE, Ricardo. Química: Físico-Química (Volume 2). Moderna, 2004; ATKINS, Peter; JONES, Loretta. Princípios de Química. Bookman, 2018; BROWN, Theodore L. et al. Química: A Ciência Central. Pearson, 2016; SKOOG, Douglas A. et al. Fundamentos de Química Analítica. Cengage, 2014."
---

# Efeito da Concentração, Equação de Nernst e Pilhas de Concentração

## Conceitos

### 1. O Desvio das Condições Padrão e o Efeito das Concentrações
Nas tabelas termodinâmicas internacionais de eletroquímica, os valores tabelados de força eletromotriz ($\Delta E^\circ$) referem-se rigorosamente ao **estado padrão**: temperatura fixa de $25\,^\circ\text{C}$ ($298{,}15\,\text{K}$), pressão de $1{,}0\,\text{atm}$ para gases e concentrações molares estritamente unitárias de todos os solutos dissolvidos ($[i] = 1{,}0\,\text{mol/L}$).

Todavia, no mundo real, nas baterias operantes e nos processos biológicos celulares, as concentrações dos íons quase nunca são unitárias. Conforme uma pilha galvânica descarrega gerando eletricidade:
- A concentração de cátions no ânodo aumenta continuamente ($[\text{Ânodo}] > 1{,}0\,\text{mol/L}$).
- A concentração de cátions no cátodo diminui gradativamente ($[\text{Cátodo}] < 1{,}0\,\text{mol/L}$).
- Pelo Princípio de Le Chatelier, o aumento da concentração dos produtos e a diminuição da concentração dos reagentes deslocam o equilíbrio químico da pilha no sentido inverso, **reduzindo progressivamente a diferença de potencial real ($E$)** até que o fluxo de elétrons cesse por completo.

A modelagem quantitativa exata dessa dependência físico-química foi formulada em 1889 pelo físico-químico alemão Walther Hermann Nernst.

### 2. Dedução Termodinâmica da Equação de Nernst
A termodinâmica clássica expressa a variação real da Energia Livre de Gibbs ($\Delta G$) sob quaisquer condições arbitrárias de concentração e pressão através da relação com o estado padrão ($\Delta G^\circ$) e o Quociente de Reação ($Q$):
$$\Delta G = \Delta G^\circ + R \cdot T \cdot \ln Q$$

Sabendo que o trabalho elétrico máximo reversível liga-se diretamente à energia de Gibbs pelas relações:
$$\Delta G = -n \cdot F \cdot E \quad \text{e} \quad \Delta G^\circ = -n \cdot F \cdot \Delta E^\circ$$

Substituindo essas identidades na equação termodinâmica fundamental:
$$-n F E = -n F \Delta E^\circ + R T \ln Q$$

Dividindo todos os termos da equação por $-n F$:
$$\mathbf{E = \Delta E^\circ - \frac{R \cdot T}{n \cdot F} \ln Q}$$

Essa é a clássica **Equação de Nernst**. Convertendo o logaritmo neperiano ($\ln$) para a base decimal ($\log_{10}$) através do fator de conversão $\ln(x) = 2{,}3026 \cdot \log_{10}(x)$:
$$E = \Delta E^\circ - \frac{2{,}3026 \cdot R \cdot T}{n \cdot F} \log Q$$

#### A Forma Prática da Equação de Nernst a $25\,^\circ\text{C}$ ($298\,\text{K}$):
Substituindo as constantes físicas fundamentais:
- $R = 8{,}3144\,\text{J}\cdot\text{mol}^{-1}\cdot\text{K}^{-1}$
- $T = 298{,}15\,\text{K}$
- $F = 96.485\,\text{C}\cdot\text{mol}^{-1}$

O termo constante agrupa-se numericamente:
$$\frac{2{,}3026 \times 8{,}3144 \times 298{,}15}{96.485} \approx 0{,}05916\,\text{V} \approx \mathbf{0{,}0592\,\text{V}}$$

Resultando na expressão analítica universal utilizada em exercícios de bancada:
$$\mathbf{E = \Delta E^\circ - \frac{0{,}0592}{n} \log Q}$$
- $E$: potencial elétrico real da célula sob as condições de operação (em Volts).
- $\Delta E^\circ$: força eletromotriz padrão calculada pela tabela da IUPAC (em Volts).
- $n$: número de mols de elétrons transferidos na equação redox global balanceada.
- $Q$: Quociente de Reação, dado pela razão entre as concentrações dos íons produtos e dos íons reagentes, elevados aos seus respectivos coeficientes estequiométricos:
$$Q = \frac{[\text{íons produtos}]^p}{[\text{íons reagentes}]^r}$$

### 3. A Condição de Esgotamento da Pilha e o Equilíbrio Químico
Conforme a reação redox progride no tempo, o consumo de reagentes e o acúmulo de produtos fazem o Quociente de Reação ($Q$) aumentar monotonicamente. Em consequência, o termo subtraído na Equação de Nernst cresce, fazendo com que o potencial elétrico real ($E$) decresça gradativamente.

No instante em que a pilha **"descarrega completamente"**:
1. O potencial da célula torna-se nulo: **$E = 0{,}00\,\text{V}$**.
2. O sistema atinge o estado de **equilíbrio químico dinâmico**: $\Delta G = 0$.
3. O quociente de reação momentâneo iguala-se à **Constante de Equilíbrio ($K$)**: $Q = K$.

Substituindo essa condição na Equação de Nernst ($E = 0$ e $Q = K$):
$$0 = \Delta E^\circ - \frac{0{,}0592}{n} \log K$$
$$\mathbf{\Delta E^\circ = \frac{0{,}0592}{n} \log K \iff \log K = \frac{n \cdot \Delta E^\circ}{0{,}0592}}$$

Essa relação constitui um dos pilares mais extraordinários da físico-química moderna: **ela permite determinar experimentalmente constantes de equilíbrio químicas gigantescas ou infinitesimais ($K$) com precisão atômica**, bastando medir a força eletromotriz padrão ($\Delta E^\circ$) da pilha correspondente com um voltímetro digital.

### 4. Pilhas de Concentração
Uma **pilha de concentração** é uma célula galvânica fascinante construída empregando-se **o mesmo elemento químico e o mesmo eletrodo metálico em ambas as semicélulas**, diferindo exclusivamente pela **concentração molar da solução eletrolítica** em cada compartimento (Brown et al., 2016, p. 860).

Considere dois eletrodos de cobre puro imersos em soluções de sulfato de cobre(II), conectadas por fio condutor e ponte salina:
- Semicélula 1: $[\text{Cu}^{2+}] = 0{,}0010\,\text{mol/L}$ (solução diluída).
- Semicélula 2: $[\text{Cu}^{2+}] = 1{,}0\,\text{mol/L}$ (solução concentrada).

#### Princípio de Funcionamento via Le Chatelier e Nernst:
Como os dois eletrodos são idênticos em composição material, a força eletromotriz padrão da célula é nula:
$$\Delta E^\circ = E^\circ(\text{Cu}^{2+}/\text{Cu}) - E^\circ(\text{Cu}^{2+}/\text{Cu}) = 0{,}00\,\text{V}$$
No entanto, o sistema termodinâmico busca espontaneamente igualar as concentrações das duas semicélulas para maximizar a entropia da mistura:
1. **No compartimento diluído:** O sistema tende a produzir mais cátions $[\text{Cu}^{2+}]$ para elevar sua concentração. Ocorre oxidação da placa metálica $\implies$ **Ânodo (Polo $-$)**:
   $$\text{Cu}_{(s)} \to \text{Cu}^{2+}_{(\text{diluído})} + 2\,e^-$$
2. **No compartimento concentrado:** O sistema tende a consumir cátions $[\text{Cu}^{2+}]$ para reduzir sua concentração. Ocorre redução e deposição de cobre $\implies$ **Cátodo (Polo $+$)**:
   $$\text{Cu}^{2+}_{(\text{concentrado})} + 2\,e^- \to \text{Cu}_{(s)}$$

A reação global da pilha de concentração é puramente a transferência de matéria entre estados de diluição:
$$\text{Cu}^{2+}_{(\text{concentrado})} \to \text{Cu}^{2+}_{(\text{diluído})}$$
Aplicando a Equação de Nernst:
$$E = 0{,}00 - \frac{0{,}0592}{2} \log\left(\frac{[\text{Cu}^{2+}]_{\text{diluído}}}{[\text{Cu}^{2+}]_{\text{concentrado}}}\right)$$
$$\mathbf{E = -\frac{0{,}0592}{n} \log\left(\frac{[\text{cátion}]_{\text{ânodo}}}{[\text{cátion}]_{\text{cátodo}}}\right) = \frac{0{,}0592}{n} \log\left(\frac{[\text{cátion}]_{\text{concentrado}}}{[\text{cátion}]_{\text{diluído}}}\right)}$$
A pilha de concentração gera uma tensão elétrica pequena, porém estável, até que a oxidação e a redução igualem as concentrações em ambas as cubas eletrolíticas ($[\text{Cu}^{2+}]_1 = [\text{Cu}^{2+}]_2$).

#### 5. O Eletrodo de Hidrogênio como Sensor de pH e o Coeficiente Térmico da fem
A sensibilidade do potencial eletroquímico às variações de concentração molar é a base fundamental da potenciometria analítica moderna. Considere o Eletrodo Padrão de Hidrogênio operando fora das condições padrão de acidez:
$$2\,\text{H}^+_{(aq)} + 2\,e^- \rightleftharpoons \text{H}_{2(g)}\,(1{,}0\,\text{atm})$$

Aplicando a Equação de Nernst a essa semirreação a $25\,^\circ\text{C}$:
$$E_{\text{H}^+/\text{H}_2} = E^\circ_{\text{H}^+/\text{H}_2} - \frac{0{,}0592}{2} \log\left(\frac{p_{\text{H}_2}}{[\text{H}^+]^2}\right)$$
Como $E^\circ = 0{,}00\,\text{V}$ e $p_{\text{H}_2} = 1{,}0\,\text{atm}$:
$$E_{\text{H}^+/\text{H}_2} = 0{,}00 - \frac{0{,}0592}{2} \log([\text{H}^+]^{-2}) = -\frac{0{,}0592}{2} \times (-2 \log[\text{H}^+])$$
$$E_{\text{H}^+/\text{H}_2} = -0{,}0592 \times (-\log[\text{H}^+])$$
Lembrando que por definição $pH = -\log[\text{H}^+]$:
$$\mathbf{E_{\text{H}^+/\text{H}_2} = -0{,}0592 \times pH}$$

Essa relação linear direta estabelece que, para cada unidade de aumento no pH da solução (ou seja, a cada redução de dez vezes na concentração de íons $\text{H}^+$), o potencial de redução do eletrodo de hidrogênio sofre uma queda exata de $0{,}0592\,\text{V}$ ($59{,}2\,\text{mV}$). Esse é o princípio físico que viabiliza a medição de pH com eletrodos de vidro combinados.

Além disso, a termodinâmica estabelece que a variação de entropia ($\Delta S^\circ$) de uma reação de pilha pode ser determinada medindo-se o **coeficiente de temperatura da fem** a pressão constante:
$$\left(\frac{\partial E}{\partial T}\right)_P = \frac{\Delta S^\circ}{n \cdot F}$$
Se a fem aumenta com o aquecimento, a reação absorve calor reversivelmente do ambiente ao gerar corrente elétrica; se a fem diminui com o aquecimento, a pilha dissipa calor reversível além do efeito Joule irreversível.

## Exemplos (Na Prática)

### Exemplo 1: Cálculo do Potencial Real de uma Pilha de Daniell Não Padrão
Calcular o potencial elétrico real ($E$) gerado por uma Pilha de Daniell a $25\,^\circ\text{C}$ sob as seguintes condições de concentração:
- $[\text{Zn}^{2+}] = 2{,}0\,\text{mol/L}$ (solução anódica enriquecida)
- $[\text{Cu}^{2+}] = 0{,}010\,\text{mol/L}$ (solução catódica esgotada)
Dados: $\Delta E^\circ = 1{,}10\,\text{V}$; $\log(200) = 2{,}30$.

**Passo 1: Escrever a reação global e determinar o número de elétrons ($n$):**
$$\text{Zn}_{(s)} + \text{Cu}^{2+}_{(aq)} \rightleftharpoons \text{Zn}^{2+}_{(aq)} + \text{Cu}_{(s)} \quad (n = 2)$$

**Passo 2: Montar a expressão do Quociente de Reação ($Q$):**
Como sólidos puros possuem atividade unitária:
$$Q = \frac{[\text{Zn}^{2+}]}{[\text{Cu}^{2+}]} = \frac{2{,}0\,\text{mol/L}}{0{,}010\,\text{mol/L}} = 200$$

**Passo 3: Aplicar a Equação de Nernst:**
$$E = \Delta E^\circ - \frac{0{,}0592}{n} \log Q$$
$$E = 1{,}10 - \frac{0{,}0592}{2} \log(200) = 1{,}10 - 0{,}0296 \times 2{,}30$$
$$E = 1{,}10 - 0{,}068 = \mathbf{1{,}032\,\text{V}}$$
Nota-se com extrema clareza que, conforme o íon reagente ($\text{Cu}^{2+}$) foi consumido e o produto ($\text{Zn}^{2+}$) acumulou-se, a tensão real caiu de $1{,}10\,\text{V}$ para $1{,}032\,\text{V}$.

### Exemplo 2: Determinação da Constante de Equilíbrio da Pilha de Daniell
Calcular a magnitude da Constante de Equilíbrio ($K$) para a reação redox da Pilha de Daniell a $25\,^\circ\text{C}$, sabendo que $\Delta E^\circ = 1{,}10\,\text{V}$ e $n = 2$.

**Resolução:**
No esgotamento completo da pilha ($E = 0$):
$$\log K = \frac{n \cdot \Delta E^\circ}{0{,}0592} = \frac{2 \times 1{,}10}{0{,}0592} = \frac{2{,}20}{0{,}0592} \approx 37{,}16$$
$$K = 10^{37{,}16} = 10^{0{,}16} \times 10^{37} \approx 1{,}45 \times 10^{37}$$
A magnitude astronômica de $K \approx 10^{37}$ revela que a reação da Pilha de Daniell é virtualmente quantitativa e irreversível na prática: os reagentes continuam convertendo-se em produtos até que reste uma fração ínfima imperceptível de íons $\text{Cu}^{2+}$ livres no meio aquoso.

### Exemplo 3: Medição Potenciométrica de pH com Eletrodo de Hidrogênio
Uma célula eletroquímica é montada conectando-se um Eletrodo Padrão de Hidrogênio de referência ($p_{\text{H}_2} = 1{,}0\,\text{atm}$, $[\text{H}^+] = 1{,}0\,\text{mol/L}$) a um segundo eletrodo de hidrogênio imerso em uma solução aquosa de pH desconhecido sob a mesma pressão gasosa a $25\,^\circ\text{C}$. O voltímetro digital acoplado acusa uma fem estável de $0{,}296\,\text{V}$. Determinar o pH da solução teste.

**Passo 1: Identificar a polaridade da célula:**
Como a solução teste possui pH superior a zero ($[\text{H}^+] < 1{,}0\,\text{mol/L}$), ela atua como o compartimento diluído (ânodo):
$$\text{H}_{2(g)} \to 2\,\text{H}^+_{(\text{teste})} + 2\,e^-$$
O compartimento padrão atua como cátodo:
$$2\,\text{H}^+_{(\text{padrão})} + 2\,e^- \to \text{H}_{2(g)}$$

**Passo 2: Escrever a Equação de Nernst para a célula de concentração:**
$$\Delta E = 0{,}00 - \frac{0{,}0592}{2} \log\left(\frac{[\text{H}^+]^2_{\text{teste}}}{[\text{H}^+]^2_{\text{padrão}}}\right)$$
Como $[\text{H}^+]_{\text{padrão}} = 1{,}0\,\text{mol/L}$:
$$\Delta E = -\frac{0{,}0592}{2} \times 2 \log[\text{H}^+]_{\text{teste}} = 0{,}0592 \times (-\log[\text{H}^+]_{\text{teste}}) = 0{,}0592 \times pH$$

**Passo 3: Calcular o pH:**
$$pH = \frac{\Delta E}{0{,}0592} = \frac{0{,}296\,\text{V}}{0{,}0592\,\text{V}} = \mathbf{5{,}00}$$
A solução teste possui pH exatamente igual a $5{,}00$, demonstrando a precisão matemática da determinação potenciométrica via Nernst.

## Erros Comuns

| Concepção Incorreta | Realidade Físico-Química e Justificativa Teórica |
| :--- | :--- |
| Incluir espécies sólidas puras (lâminas metálicas) no cálculo do Quociente de Reação ($Q$) da Equação de Nernst. | Sólidos puros possuem atividade química unitária e constante ($a = 1$). Apenas espécies em solução aquosa ou gases figuram na expressão de $Q$. |
| Acreditar que uma pilha pare de funcionar quando a concentração de reagentes for rigorosamente zero. | A pilha atinge $E = 0$ no momento em que alcança o equilíbrio químico dinâmico ($Q = K$). Pequenas quantidades de reagentes ainda coexistem com produtos em equilíbrio. |
| Inverter o numerador e o denominador na razão de concentrações de uma pilha de concentração. | Na pilha de concentração, o compartimento diluído sempre atua como ânodo (produto) e o concentrado como cátodo (reagente). Portanto, $Q = [\text{diluído}] / [\text{concentrado}] < 1$. |
| Esquecer de elevar a concentração ao expoente estequiométrico no cálculo do Quociente de Reação ($Q$). | Para reações com coeficientes não unitários (ex: $\text{Ag}^+ + \text{Fe}^{2+} \rightleftharpoons \dots$ ou $\text{Cu} + 2\text{Ag}^+$), o termo $[\text{Ag}^+]^2$ deve ser elevado ao quadrado na expressão de $Q$. |
| Supor que a Equação de Nernst só se aplique à célula galvânica completa e não a semicélulas isoladas. | A Equação de Nernst aplica-se perfeitamente a semicélulas individuais: $E_{\text{semi}} = E^\circ_{\text{semi}} - \frac{0{,}0592}{n}\log\frac{[\text{red}]}{[\text{ox}]}$. |

## Conexões Interdisciplinares

### 1. Fisiologia Celular: Potencial de Ação e Eletrogênese nas Células Nervosas
As membranas celulares dos neurônios funcionam estritamente como pilhas biológicas de concentração dinâmicas. O interior do axônio mantém uma concentração intracelular de potássio $[\text{K}^+]_{int} \approx 140\,\text{mmol/L}$, enquanto o fluido intersticial extracelular apresenta $[\text{K}^+]_{ext} \approx 4\,\text{mmol/L}$. Pela Equação de Nernst a $37\,^\circ\text{C}$ ($310\,\text{K}$):
$$E_{\text{K}} = -\frac{2{,}303 R T}{F} \log\left(\frac{[\text{K}^+]_{int}}{[\text{K}^+]_{ext}}\right) = -61{,}5\,\text{mV} \times \log\left(\frac{140}{4}\right) \approx -95\,\text{mV}$$
Esse potencial eletroquímico de equilíbrio de Nernst é a força motriz termodinâmica primária que define o potencial de repouso das células excitáveis, governando os batimentos cardíacos, as contrações musculares e o processamento de pensamentos no encéfalo humano.

### 2. Química Analítica Instrumental: Os Eletrodos Íon-Seletivos (ISE)
Na medicina laboratorial e na indústria farmacêutica, a dosagem ultra-rápida de eletrólitos no sangue (como $\text{Na}^+$, $\text{K}^+$, $\text{Ca}^{2+}$ e fluoreto $\text{F}^-$) não utiliza métodos gravimétricos demorados, mas sim **eletrodos íon-seletivos**. O sensor possui uma membrana de cristal ou polímero dopado com ionóforos que desenvolve um potencial elétrico transmembrana regido estritamente pela Equação de Nernst em resposta à concentração do íon analisado. A medição em milivolts é convertida instantaneamente pelo microprocessador na concentração clínica do paciente.

### 3. Geologia Econômica e Metalogenia: Formação de Jazidas Supergênicas
Na crosta terrestre superficial, águas meteóricas percolam depósitos sulfetados profundos de cobre. O contato do minério com soluções de oxigênio cria gradientes hidrogeoquímicos de concentração e pH que operam como pilhas de concentração geológicas colossais em escala de quilômetros. Esses gradientes transportam íons $\text{Cu}^{2+}$ de zonas superiores oxidadas lixiviadas para zonas inferiores anóxicas, onde sofrem redução secundária e enriquecimento supergênico, originando as ricas jazidas de calcocita e malaquita mineradas comercialmente.

## Resumo para Revisão

- **Condições Não Padrão:** Concentrações diferentes de $1{,}0\,\text{mol/L}$ alteram a voltagem real da pilha de acordo com a disponibilidade de reagentes e produtos.
- **Equação de Nernst Fundamental:** $E = \Delta E^\circ - \frac{R T}{n F} \ln Q$.
- **Forma Didática a $25\,^\circ\text{C}$:** $E = \Delta E^\circ - \frac{0{,}0592}{n} \log Q$.
- **Influência das Concentrações:**
  - Aumento de reagentes $\implies Q$ diminui $\implies E$ aumenta.
  - Aumento de produtos $\implies Q$ aumenta $\implies E$ diminui.
- **Pilha Esgotada ($E = 0$):** O sistema atinge o equilíbrio químico ($\Delta G = 0$ e $Q = K$).
  - Correlação com $K$: $\log K = \frac{n \cdot \Delta E^\circ}{0{,}0592}$.
- **Pilhas de Concentração:** Constituídas pelo mesmo metal e mesmos íons em concentrações diferentes.
  - $\Delta E^\circ = 0{,}00\,\text{V}$.
  - Compartimento diluído $\implies$ Ânodo (Oxidação).
  - Compartimento concentrado $\implies$ Cátodo (Redução).
  - Tensão gerada: $E = \frac{0{,}0592}{n} \log\left(\frac{[\text{concentrado}]}{[\text{diluído}]}\right)$.

## Referências

- ATKINS, Peter; JONES, Loretta; LAVERMAN, Leroy. **Princípios de Química**: Questionando a vida moderna e o meio ambiente. 7. ed. Porto Alegre: Bookman, 2018.
- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**: Ensino Médio — Área de Ciências da Natureza e suas Tecnologias. Brasília: MEC, 2018.
- BROWN, Theodore L. et al. **Química**: A Ciência Central. 13. ed. São Paulo: Pearson Education do Brasil, 2016.
- CHANG, Raymond; GOLDSBY, Kenneth A. **Química**. 11. ed. Porto Alegre: AMGH, 2013.
- FELTRE, Ricardo. **Química**: Físico-Química. v. 2. 6. ed. São Paulo: Moderna, 2004.
- SKOOG, Douglas A. et al. **Fundamentos de Química Analítica**. 9. ed. São Paulo: Cengage Learning, 2014.

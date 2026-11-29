---
série: "2ª Série"
disciplina: "Física"
unidade_temática: "Ondulatória"
objeto_de_conhecimento: "Propriedades do Som e Qualidades Fisiológicas: Altura, Intensidade e Timbre"
habilidades: "EM13CNT101, EM13CNT103, EM13CNT106"
pré-requisitos: "../cap-17-ondas/ebooks/fis2-c17-obj1-natureza-ondas.md"
nível_dificuldade: "Intermediário"
tempo_estimado_de_leitura: "45 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Ondas Sonoras", "Qualidades Fisiológicas do Som", "Altura", "Frequência", "Intensidade Sonora", "Nível Sonoro", "Decibel", "Timbre", "Espectro Harmônico", "Acústica", "Audição Humana"]
fonte_bibliografica: "BNCC; Halliday, Resnick e Walker; Tipler e Mosca; Sears e Zemansky; Nussenzveig; Máximo e Alvarenga"
---

# Propriedades do Som e Qualidades Fisiológicas: Altura, Intensidade e Timbre

## Conceitos

### 1. A Natureza Física das Ondas Sonoras e Propagação em Meios Deformáveis
A acústica física estuda a geração, propagação e recepção de vibrações mecânicas em meios materiais contínuos. Uma onda sonora consiste intrinsecamente em uma perturbação mecânica longitudinal que se desloca através de um meio compressível (sólido, líquido ou gasoso), caracterizada pela propagação de flutuações oscilatórias de pressão e de densidade em torno dos valores médios de equilíbrio termodinâmico do meio (HALLIDAY; RESNICK; WALKER, 2016, p. 120).

Quando uma fonte vibratória — tal como o cone de um alto-falante, uma corda de violão acoplada a um tampo de ressonância ou as pregas vocais na laringe humana — oscila em direção ao ar circundante, ela empurra as moléculas de gás adjacentes, criando uma região local de compressão (onde a pressão $p$ e a densidade $\rho$ são ligeiramente superiores aos valores atmosféricos em repouso). No semiperíodo seguinte de recuo do oscilador, uma região de rarefação (ou descompressão) é gerada, onde a pressão e a densidade situam-se abaixo dos valores de equilíbrio (SEARS et al., 2016, p. 48). 

Como o ar e os fluidos em geral não suportam tensões cisalhantes estáticas apreciáveis, o som se propaga em fluidos estritamente como uma **onda longitudinal**: o deslocamento microscópico das moléculas ocorre na mesma linha de ação em que a perturbação e a energia mecânica avançam (NUSSENZVEIG, 2014, p. 91). Não há deslocamento líquido e permanente de matéria; as moléculas individuais apenas realizam pequenas oscilações em torno de suas posições médias de equilíbrio, transmitindo quantidade de movimento e energia às camadas moleculares vizinhas por meio de colisões mecânicas elásticas.

Em decorrência de sua natureza ondulatória mecânica, **o som necessita imperativamente de um meio material deformável para se propagar, sendo absolutamente incapaz de viajar através do vácuo** (TIPLER; MOSCA, 2009, p. 485). No espaço exterior interestelar, a ausência quase completa de partículas impede a formação de gradientes contínuos de pressão mecânica, inviabilizando qualquer transmissão sonora clássica.

A velocidade com que a perturbação sonora viaja através de um meio material contínuo depende com exclusividade das propriedades elásticas (capacidade do meio de reagir à compressão e retornar ao equilíbrio) e inerciais (massa volúmica ou densidade do meio), expressa genericamente pela relação fundamental:

$$v = \sqrt{\frac{B}{\rho}}$$

onde $B$ representa o módulo de elasticidade volumétrica do meio (resistência à compressão volumétrica) e $\rho$ corresponde à massa específica do meio (densidade volumétrica). Nos sólidos, onde as ligações atômicas e intermoleculares são significativamente mais rígidas, o módulo de elasticidade é ordens de grandeza superior ao dos gases, resultando na seguinte hierarquia empírica de velocidades de propagação acústica:

$$v_{\text{sólidos}} > v_{\text{líquidos}} > v_{\text{gases}}$$

A título de comparação quantitativa a uma temperatura de $20^\circ\text{C}$:
- No ar atmosférico seco ao nível do mar, a velocidade do som é de aproximadamente $v_{\text{ar}} \approx 343\text{ m/s}$.
- Na água pura líquida, atinge cerca de $v_{\text{água}} \approx 1480\text{ m/s}$.
- Em uma barra sólida de aço estrutural, a velocidade do som alcança aproximadamente $v_{\text{aço}} \approx 5100\text{ m/s}$ (MÁXIMO; ALVARENGA, 2018, p. 328).

Nos gases ideais, a velocidade de propagação do som varia diretamente com a raiz quadrada da temperatura absoluta em kelvins ($T$), pois o aumento da energia cinética média das partículas acelera as colisões moleculares que transportam a perturbação. No ar seco, em temperaturas próximas à ambiente, utiliza-se a excelente aproximação linear:

$$v(T) \approx 331{,}45 + 0{,}61 \cdot T_{\text{C}}$$

onde $T_{\text{C}}$ é a temperatura expressa em graus Celsius.

### 2. O Espectro Acústico e os Limiares de Frequência da Audição Humana
A frequência de uma onda sonora ($f$), expressa no Sistema Internacional de Unidades em hertz ($\text{Hz}$), corresponde ao número de oscilações completas de pressão realizadas por segundo em um ponto fixo do espaço. Pela Equação Fundamental da Ondulatória ($v = \lambda \cdot f$), a frequência é rigorosamente determinada pela fonte geradora da vibração e permanece inalterada quando a onda refrata entre meios com velocidades de propagação distintas (HALLIDAY; RESNICK; WALKER, 2016, p. 122).

O espectro mecânico vibracional classifica as ondas sonoras em três domínios fundamentais com base na sensibilidade fisiológica do aparelho auditivo humano médio:
1. **Infrassom ($f < 20\text{ Hz}$):** Ondas mecânicas cujas frequências situam-se abaixo do limite inferior de percepção auditiva humana. Perturbações infrassônicas de alta energia são geradas por sismos tectônicos, atividade vulcânica, avalanches, ondas de gravidade atmosféricas e por grandes mamíferos terrestres e marinhos (como elefantes e baleias) para comunicação de longo alcance com baixa atenuação atmosférica.
2. **Faixa Audível ($20\text{ Hz} \le f \le 20.000\text{ Hz}$):** Intervalo no qual o complexo biomecânico tímpano-ossículos-cóclea do ser humano saudável é fisiologicamente capaz de converter a oscilação de pressão em potenciais de ação eletroquímicos interpretáveis pelo cérebro como sensação acústica consciente (TIPLER; MOSCA, 2009, p. 488). Com o envelhecimento natural (processo conhecido na medicina como presbiacusia), o limite superior cai com frequência para valores entre $12.000\text{ Hz}$ e $14.000\text{ Hz}$.
3. **Ultrassom ($f > 20.000\text{ Hz}$):** Ondas mecânicas de alta frequência, imperceptíveis ao ouvido humano, mas prontamente detectadas e emitidas por animais como morcegos, golfinhos e cães para fins de biossonar e ecolocalização. Na tecnologia moderna, o ultrassom é amplamente empregado na medicina diagnóstica (ecografia fetal não ionizante), no ensaio não destrutivo de ligas metálicas industriais e na emulsificação química de substâncias.

### 3. A Dicotomia entre Grandezas Físicas Objetivas e Qualidades Fisiológicas
Um erro conceitual recorrente na compreensão da acústica advém da confusão entre parâmetros físicos puramente objetivos — mensuráveis diretamente por instrumentos de bancada laboratoriais (como osciloscópios, medidores de pressão hidrostática e decibelímetros digitais) — e as **qualidades fisiológicas do som**, que constituem respostas neurosensoriais subjetivas processadas no córtex auditivo do sistema nervoso central humano (BRASIL, 2018, p. 556).

A tabela epistemológica a seguir sintetiza a correspondência biunívoca entre os domínios:

| Grandeza Física Objetiva (Estímulo Mensurável) | Qualidade Fisiológica Subjetiva (Percepção Auditiva) | Efeito Perceptivo no Aparelho Auditivo |
| :--- | :--- | :--- |
| **Frequência Fundamental ($f$)** | **Altura** | Som Grave (Baixo) vs. Som Agudo (Alto) |
| **Intensidade Física ($I$) e Amplitude ($A$)** | **Intensidade Auditiva (Sonoridade)** | Som Forte vs. Som Fraco (Volume) |
| **Forma da Onda (Composição Harmônica)** | **Timbre** | Identidade da Fonte Sonora Emissora |

### 4. Primeira Qualidade Fisiológica: Altura Sonora
A **altura** é a qualidade fisiológica que permite ao sistema auditivo humano classificar os sons em uma escala que vai do **grave** ao **agudo**. A altura de um som depende direta e exclusivamente da **frequência** da onda sonora gerada pela fonte (NUSSENZVEIG, 2014, p. 94):
- **Sons Graves (Sons Baixos):** Ondas de baixa frequência e grande comprimento de onda ($\lambda$). A fonte executa poucas oscilações por unidade de tempo. Exemplos típicos incluem o som de um contrabaixo acústico, a voz de um cantor baixo lírico e o ronco de motores a diesel pesados.
- **Sons Agudos (Sons Altos):** Ondas de alta frequência e pequeno comprimento de onda ($\lambda$). A fonte executa um elevado número de oscilações por unidade de tempo. Exemplos incluem o assobio humano, o canto de um canário, o som agudo de um triângulo metálico e o registro de uma cantora soprano.

Na linguagem cotidiana e informal, emprega-se incorretamente a palavra "alto" para designar um aparelho com grande volume ("abaixe o som, a televisão está muito alta"). No rigor da ciência Física, contudo, **a altura refere-se estritamente à frequência, e jamais ao volume ou à energia da onda**. Dizer que um som é alto significa unicamente que ele é agudo; dizer que um som é baixo significa exclusivamente que ele é grave (MÁXIMO; ALVARENGA, 2018, p. 331).

#### Escalas Musicais e a Razão de Frequências (A Oitava)
A teoria musical e a acústica conectam-se matematicamente através da divisão do espectro de frequências audíveis. Dois sons cujas frequências fundamentais satisfazem a razão exata de $2:1$ são percebidos pelo ouvido humano como dotados de extraordinária consonância e recebem o mesmo nome de nota musical, diferindo por um intervalo de **uma oitava**:

$$\frac{f_2}{f_1} = 2 \implies f_2 = 2 \cdot f_1$$

Por convenção internacional contemporânea adotada em física e engenharia de áudio (afinação padrão de concerto), a nota Lá central ($A_4$) é padronizada na frequência exata de:

$$f_{\text{Lá}_4} = 440\text{ Hz}$$

Uma oitava acima dessa nota corresponderá à nota Lá ($A_5$) vibrando com o dobro da frequência:

$$f_{\text{Lá}_5} = 2 \times 440\text{ Hz} = 880\text{ Hz}$$

De modo recíproco, uma oitava abaixo corresponderá à nota Lá ($A_3$) vibrando com a metade da frequência:

$$f_{\text{Lá}_3} = \frac{440\text{ Hz}}{2} = 220\text{ Hz}$$

Para um salto de $n$ oitavas acima, a frequência final decorrente de sucessivas duplicações é descrita pela progressão geométrica:

$$f_n = f_0 \cdot 2^n$$

### 5. Segunda Qualidade Fisiológica: Intensidade Sonora e Nível Sonoro
A **intensidade auditiva** (frequentemente denominada sonoridade ou sensação de volume) é a qualidade fisiológica que capacita o ouvinte a discriminar entre um **som forte** e um **som fraco**. A intensidade auditiva relaciona-se fundamentalmente à amplitude de vibração das partículas do meio e, portanto, à quantidade de energia mecânica transportada pela onda por unidade de tempo (HALLIDAY; RESNICK; WALKER, 2016, p. 125).

#### 5.1. Intensidade Física do Som ($I$)
A **intensidade física** ($I$) de uma onda sonora é uma grandeza puramente objetiva, definida formalmente como a potência média ($\text{Pot}$) que flui perpendicularmente através de uma superfície de área unitária $A$:

$$I = \frac{\text{Pot}}{A}$$

No Sistema Internacional de Unidades (SI), a potência é aferida em watts ($\text{W}$) e a área em metros quadrados ($\text{m}^2$); por conseguinte, a unidade de medida da intensidade sonora é o **watt por metro quadrado** ($\text{W/m}^2$).

A amplitude de deslocamento das partículas do meio ($s_{\text{máx}}$) e a amplitude da variação de pressão gerada pela onda sonora ($\Delta p_{\text{máx}}$) estão diretamente ligadas à intensidade física pela relação proporcional:

$$I \propto (\Delta p_{\text{máx}})^2 \propto (s_{\text{máx}})^2$$

Isso evidencia que duplicar a amplitude de pressão de uma onda quadruplica a sua intensidade física transportada.

#### 5.2. Atenuação Geométrica: A Lei do Inverso do Quadrado da Distância
Quando uma fonte sonora pontual irradia energia mecânica de forma uniforme em todas as direções tridimensionais (irradiação esférica isotrópica) em um meio homogêneo e sem perdas dissipativas por atrito viscoso, a potência emitida distribui-se progressivamente sobre cascas esféricas de raio $r$ concêntricas à fonte.

Sendo a área de uma esfera de raio $r$ expressa por $A = 4\pi r^2$, a intensidade sonora física a uma distância $r$ da fonte decai segundo a **lei do inverso do quadrado da distância**:

$$I(r) = \frac{\text{Pot}}{4\pi r^2}$$

Comparando as intensidades físicas $I_1$ e $I_2$ medidas em duas distâncias distintas $r_1$ e $r_2$ da mesma fonte sonora emissora de potência constante:

$$\frac{I_1}{I_2} = \left(\frac{r_2}{r_1}\right)^2 \implies I_2 = I_1 \cdot \left(\frac{r_1}{r_2}\right)^2$$

Se um ouvinte dobrar sua distância até a fonte sonora ($r_2 = 2r_1$), a intensidade física da onda recebida por seu ouvido será reduzida a um quarto de seu valor original ($I_2 = \frac{I_1}{4}$).

#### 5.3. A Resposta Logarítmica do Ouvido e os Limiares Auditivos
O sistema auditivo humano exibe uma amplitude de resposta sensorial colossal: a relação de potências entre o som mais intenso que o ouvido humano pode suportar sem dor imediata e o som mais tênue que ele consegue detectar chega a uma impressionante razão de $10^{12}$ para $1$ (um trilhão de vezes) (SEARS et al., 2016, p. 52).

Para a frequência de referência de $1000\text{ Hz}$, definem-se os dois patamares fisiológicos extremos:
- **Limiar de Audibilidade ($I_0$):** A menor intensidade física de som perceptível pelo ouvido humano em repouso absoluto. Adota-se internacionalmente o valor padrão:
  $$I_0 = 1{,}0 \times 10^{-12}\text{ W/m}^2$$
- **Limiar de Dor ($I_{\text{dor}}$):** A intensidade física na qual a sensação acústica atinge o limite mecânico de desconforto e dor física aguda no tímpano, com risco iminente de trauma acústico e lesão coclear irreversível:
  $$I_{\text{dor}} = 1{,}0\text{ W/m}^2$$

Em virtude dessa extensão de doze ordens de grandeza, e em consonância com a Lei Psicofísica de Weber-Fechner (segundo a qual a resposta sensorial de um órgão receptor biológico varia proporcionalmente ao logaritmo do estímulo físico externo), o ser humano não percebe a sonoridade de forma linear.

#### 5.4. Definição do Nível de Intensidade Sonora ($\beta$) em Decibéis
Para modelar matematicamente a percepção biológica e condensar a escala prática de valores sonoros, a física acústica estabelece a grandeza adimensional **nível sonoro** (ou nível de intensidade sonora), representada classicamente pela letra grega $\beta$ e mensurada na unidade derivada **decibel** ($\text{dB}$):

$$\beta = 10 \cdot \log_{10}\left(\frac{I}{I_0}\right)$$

onde:
- $\beta$ é o nível de intensidade sonora expresso em decibéis ($\text{dB}$).
- $I$ é a intensidade física da onda sonora em estudo ($\text{W/m}^2$).
- $I_0 = 1{,}0 \times 10^{-12}\text{ W/m}^2$ é a intensidade de referência padrão do limiar de audibilidade.
- $\log_{10}$ indica o logaritmo comum na base decimal ($10$).

Avaliando os limites fundamentais da escala:
- No limiar da audibilidade humana ($I = I_0$):
  $$\beta = 10 \cdot \log_{10}\left(\frac{I_0}{I_0}\right) = 10 \cdot \log_{10}(1) = 10 \cdot 0 = 0\text{ dB}$$
  Portanto, um nível sonoro de $0\text{ dB}$ **não significa ausência física total de som ou vácuo absoluto**, mas apenas que a intensidade física é igual ao menor valor que um ouvido humano perfeito consegue detectar.
- No limiar da dor humana ($I = 1{,}0\text{ W/m}^2$):
  $$\beta = 10 \cdot \log_{10}\left(\frac{1{,}0}{10^{-12}}\right) = 10 \cdot \log_{10}(10^{12}) = 10 \cdot 12 = 120\text{ dB}$$

#### 5.5. Propriedades Operatórias Fundamentais do Nível Sonoro
O trabalho com decibéis no Ensino Médio requer o domínio rigoroso das propriedades algébricas dos logaritmos para evitar equívocos conceituais:

1. **Acréscimo de Nível Sonoro na Multiplicação da Intensidade Física:**
   Se uma intensidade inicial $I_1$ é multiplicada por um fator constante $k$, de modo que $I_2 = k \cdot I_1$, o novo nível sonoro $\beta_2$ é dado por:
   $$\beta_2 = 10 \cdot \log_{10}\left(\frac{k \cdot I_1}{I_0}\right) = 10 \cdot \left[\log_{10}(k) + \log_{10}\left(\frac{I_1}{I_0}\right)\right] = \beta_1 + 10 \cdot \log_{10}(k)$$
   - **Caso da Duplicação da Intensidade ($k = 2$):** Sabendo que $\log_{10}(2) \approx 0{,}301$:
     $$\Delta \beta = 10 \cdot \log_{10}(2) \approx 10 \cdot 0{,}301 \approx 3{,}01\text{ dB} \approx 3\text{ dB}$$
     Duplicar a intensidade física de uma fonte emissora sonora acarreta invariavelmente um aumento de apenas aproximadamente $3\text{ dB}$ no nível sonoro medido.
   - **Caso do Aumento Decuplicado ($k = 10$):** Sabendo que $\log_{10}(10) = 1$:
     $$\Delta \beta = 10 \cdot \log_{10}(10) = 10 \cdot 1 = 10\text{ dB}$$
     Multiplicar a intensidade física por $10$ provoca um acréscimo linear de exatos $10\text{ dB}$.

2. **Inadmissibilidade da Soma Direta de Decibéis (Superposição Não Linear):**
   Quando duas fontes sonoras incoerentes e independentes operam simultaneamente em um mesmo local (por exemplo, dois motores idênticos emitindo ruídos com nível individual de $70\text{ dB}$ cada), **é estritamente proibido somar os decibéis algebricamente** ($70\text{ dB} + 70\text{ dB} \neq 140\text{ dB}$).
   O princípio físico da superposição de energias dita que **somam-se as grandezas físicas reais de intensidade ($I_{\text{total}} = I_1 + I_2$)**, e em seguida recalcula-se o nível logarítmico resultante:
   $$I_{\text{total}} = I_1 + I_1 = 2 \cdot I_1 \implies \beta_{\text{total}} = \beta_1 + 10 \cdot \log_{10}(2) \approx 70\text{ dB} + 3\text{ dB} = 73\text{ dB}$$

### 6. Terceira Qualidade Fisiológica: Timbre e Espectro Harmônico
O **timbre** é a qualidade fisiológica que permite ao ouvido humano distinguir sons de **mesma altura** (mesma frequência fundamental) e de **mesma intensidade auditiva**, emitidos por instrumentos musicais ou fontes sonoras distintas (TIPLER; MOSCA, 2009, p. 492).

Se um piano de cauda, um violino acústico, um clarinete e um trompete executarem com exatidão a nota Lá padrão ($440\text{ Hz}$) com rigorosamente o mesmo nível sonoro de $75\text{ dB}$, um ouvinte atento reconhece instantaneamente qual instrumento está soando. O timbre atua como a genuína "impressão digital acústica" ou a identidade espectral de um corpo emissor sonoro.

#### 6.1. O Teorema de Fourier e a Estrutura dos Harmônicos
O fundamento físico que determina o timbre foi formalizado pelo matemático e físico francês Jean-Baptiste Joseph Fourier no início do século XIX. O **Teorema de Fourier** estabelece que qualquer onda periódica complexa de período $T$ e frequência fundamental $f_1 = \frac{1}{T}$ pode ser perfeitamente decomposta em uma série infinita de ondas harmônicas puramente senoidais, cujas frequências correspondem a múltiplos inteiros da frequência fundamental:

$$f_n = n \cdot f_1 \quad (n = 1, 2, 3, 4, \dots)$$

Nesta estrutura modal:
- O termo para $n = 1$ é denominado **frequência fundamental** ou **primeiro harmônico** ($f_1$). É este componente básico que define unicamente a sensação de **altura sonora** percebida pelo sistema auditivo humano.
- Os termos para $n \ge 2$ ($f_2 = 2f_1, f_3 = 3f_1, f_4 = 4f_1, \dots$) são denominados **harmônicos superiores** ou sobretons.

O timbre de uma fonte sonora resulta diretamente da quantidade de harmônicos presentes na onda emitida, das **amplitudes relativas** ($A_n$) de cada harmônico na mistura e das fases relativas de cada oscilação senoidal constituinte (NUSSENZVEIG, 2014, p. 98). 

Uma fonte que vibra em um Movimento Harmônico Simples ideal — como um diapasão metálico em ressonância pura — gera uma onda sonora monocromática com apenas o harmônico fundamental presente ($A_1 > 0$ e $A_n = 0$ para todo $n \ge 2$), produzindo um som perceptual considerado "seco" e puro. Em contrapartida, as cordas friccionadas de um violino geram dezenas de harmônicos superiores bem definidos, que se somam geometricamente para produzir um perfil dente-de-serra complexo na pressão temporal, resultando na riqueza aveludada característica de seu timbre.

---

## Exemplos (Na Prática)

### 1. Cálculo de Altura Sonora e Relação de Oitavas em Teclados Musicais
**Situação-Problema:** Um sintetizador digital em um laboratório acústico está configurado para emitir uma onda acústica periódica que representa a nota Lá padrão central ($A_4$), cuja frequência fundamental é aferida em $f_1 = 440\text{ Hz}$.
a) Determine o período temporal de oscilação ($T$) das partículas de ar excitadas por essa nota no laboratório.
b) O músico aciona um comando no teclado e sobe a execução musical em exatamente duas oitavas completas ($+2$ oitavas). Em seguida, aciona outro comando que gera uma nota situada três oitavas completas abaixo da nota resultante. Calcule a frequência fundamental de cada uma dessas duas notas executadas e classifique-as quanto à altura física.

*Resolução Analítica Passo a Passo:*

- **Passo 1: Determinação do período temporal de oscilação ($T$):**
  A relação entre período e frequência no Movimento Periódico é dada pela expressão recíproca:
  $$T = \frac{1}{f_1} = \frac{1}{440\text{ Hz}}$$
  Efetuando a divisão com rigor decimal:
  $$T \approx 0{,}002273\text{ s} = 2{,}273 \times 10^{-3}\text{ s} = 2{,}273\text{ ms}$$
  A perturbação de pressão completa um ciclo a cada aproximadamente $2{,}273$ milissegundos.

- **Passo 2: Elevação da afinação em duas oitavas ($+2$ oitavas):**
  Cada oitava acima corresponde à duplicação da frequência fundamental. Para uma translação de $n = +2$ oitavas:
  $$f_{\text{elevada}} = f_1 \cdot 2^n = 440 \cdot 2^2 = 440 \cdot 4 = 1760\text{ Hz}$$
  Essa nota ($A_6$) possui frequência quatro vezes superior à original. Em termos de qualidade fisiológica, trata-se de um som substancialmente **mais alto (mais agudo)** do que a nota de referência inicial.

- **Passo 3: Redução da afinação em três oitavas a partir da nota elevada ($ -3$ oitavas):**
  A nota resultante sofre uma redução em três oitavas a partir dos $1760\text{ Hz}$ alcançados:
  $$f_{\text{final}} = f_{\text{elevada}} \cdot 2^{-3} = \frac{1760}{2^3} = \frac{1760}{8} = 220\text{ Hz}$$
  Alternativamente, note que $+2$ oitavas somadas a $-3$ oitavas equivalem a um deslocamento líquido de $-1$ oitava em relação ao som original:
  $$f_{\text{final}} = 440 \cdot 2^{-1} = \frac{440}{2} = 220\text{ Hz}$$
  Essa frequência de $220\text{ Hz}$ corresponde à nota Lá ($A_3$), caracterizada fisiologicamente como um som **mais baixo (mais grave)** do que o Lá de $440\text{ Hz}$.

### 2. Atenuação Espacial e Lei do Inverso do Quadrado da Distância
**Situação-Problema:** Uma sirene industrial de alarme emite ondas sonoras omnidirecionais no ar livre com potência acústica constante e uniforme de $\text{Pot} = 12\pi\text{ W} \approx 37{,}70\text{ W}$. Admitindo que o ar atmosférico atue como um meio perfeitamente homogêneo e sem absorção térmica significativa de energia:
a) Calcule a intensidade física do som ($I_1$) a uma distância radial de $r_1 = 10\text{ m}$ da sirene.
b) Calcule a intensidade física do som ($I_2$) a uma distância radial de $r_2 = 30\text{ m}$ da sirene, e comprove a validade da razão do inverso do quadrado das distâncias.

*Resolução Analítica Passo a Passo:*

- **Passo 1: Cálculo da intensidade física a $10\text{ m}$ ($I_1$):**
  A onda expande-se em frentes esféricas concêntricas de área superficial $A_1 = 4\pi r_1^2$. Aplicando a definição de intensidade física:
  $$I_1 = \frac{\text{Pot}}{4\pi r_1^2} = \frac{12\pi}{4\pi \cdot (10)^2} = \frac{12\pi}{4\pi \cdot 100} = \frac{3}{100} = 0{,}03\text{ W/m}^2 = 3{,}0 \times 10^{-2}\text{ W/m}^2$$

- **Passo 2: Cálculo da intensidade física a $30\text{ m}$ ($I_2$):**
  Na nova posição radial de $30\text{ m}$, a área da casca esférica atinge $A_2 = 4\pi r_2^2$:
  $$I_2 = \frac{\text{Pot}}{4\pi r_2^2} = \frac{12\pi}{4\pi \cdot (30)^2} = \frac{12\pi}{4\pi \cdot 900} = \frac{3}{900} = \frac{1}{300} \approx 0{,}00333\text{ W/m}^2 \approx 3{,}33 \times 10^{-3}\text{ W/m}^2$$

- **Passo 3: Verificação formal da Lei do Inverso do Quadrado:**
  A relação teórica entre distâncias e intensidades prediz que:
  $$\frac{I_1}{I_2} = \left(\frac{r_2}{r_1}\right)^2 = \left(\frac{30}{10}\right)^2 = (3)^2 = 9$$
  Dividindo algebricamente os valores calculados:
  $$\frac{I_1}{I_2} = \frac{0{,}03}{\frac{1}{300}} = 0{,}03 \times 300 = 9$$
  Ao triplicar a distância da fonte emissora ($r_2 = 3r_1$), a área da frente de onda esférica decuplica de tamanho por um fator $3^2 = 9$, diluindo a energia e reduzindo a intensidade física recebida a exatamente $\frac{1}{9}$ do valor inicial.

### 3. Nível Sonoro ($\beta$) de Fontes Múltiplas e o Falso Paradoxo da Soma
**Situação-Problema:** Em um refeitório estudantil, uma máquina de suco industrial em funcionamento contínuo gera, na posição das mesas de estudo, uma intensidade física de $I_1 = 1{,}0 \times 10^{-5}\text{ W/m}^2$.
a) Determine o nível de intensidade sonora ($\beta_1$), em decibéis, gerado por essa única máquina em operação.
b) A direção do colégio decide instalar uma segunda máquina de suco absolutamente idêntica à primeira, posicionada imediatamente ao lado dela e operando com a mesma potência. Determine o novo nível de intensidade sonora total ($\beta_{\text{total}}$) nas mesas de estudo.

*Resolução Analítica Passo a Passo:*

- **Passo 1: Cálculo do nível sonoro da primeira máquina individual ($\beta_1$):**
  Utilizando a fórmula matemática de decibéis e adotando o limiar de referência $I_0 = 1{,}0 \times 10^{-12}\text{ W/m}^2$:
  $$\beta_1 = 10 \cdot \log_{10}\left(\frac{I_1}{I_0}\right) = 10 \cdot \log_{10}\left(\frac{1{,}0 \times 10^{-5}}{1{,}0 \times 10^{-12}}\right)$$
  Simplificando a divisão de potências de mesma base ($10^{-5 - (-12)} = 10^7$):
  $$\beta_1 = 10 \cdot \log_{10}(10^7) = 10 \cdot 7 = 70\text{ dB}$$
  Portanto, uma única máquina emite ruído a um nível de $70\text{ decibéis}$.

- **Passo 2: Determinação da intensidade física total combinada ($I_{\text{total}}$):**
  Como as máquinas vibram de forma independente e incoerente, as energias sonoras superpõem-se aditivamente:
  $$I_{\text{total}} = I_1 + I_2 = 1{,}0 \times 10^{-5} + 1{,}0 \times 10^{-5} = 2{,}0 \times 10^{-5}\text{ W/m}^2$$

- **Passo 3: Cálculo do nível de intensidade sonora total ($\beta_{\text{total}}$):**
  Aplicando as propriedades dos logaritmos ao novo valor de intensidade:
  $$\beta_{\text{total}} = 10 \cdot \log_{10}\left(\frac{2{,}0 \times 10^{-5}}{1{,}0 \times 10^{-12}}\right) = 10 \cdot \log_{10}(2 \times 10^7)$$
  Pela propriedade do logaritmo do produto ($\log_{10}(a \cdot b) = \log_{10}(a) + \log_{10}(b)$):
  $$\beta_{\text{total}} = 10 \cdot [\log_{10}(2) + \log_{10}(10^7)]$$
  Substituindo o valor numérico padrão $\log_{10}(2) \approx 0{,}301$:
  $$\beta_{\text{total}} = 10 \cdot [0{,}301 + 7] = 10 \cdot 7{,}301 = 73{,}01\text{ dB} \approx 73\text{ dB}$$
  Esse resultado prova categoricamente a falácia da soma direta de decibéis: ligar duas máquinas de $70\text{ dB}$ **não produz $140\text{ dB}$** (o que equivaleria a uma explosão ensurdecedora superior ao limiar de dor humana), mas sim apenas cerca de $73\text{ dB}$.

### 4. Variação do Nível Sonoro com o Afastamento da Fonte
**Situação-Problema:** Um técnico de segurança do trabalho mede o ruído proveniente da turbina de um avião a jato durante os testes de solo. A uma distância de $r_1 = 10\text{ m}$ da turbina, o decibelímetro registra um nível sonoro crítico de $\beta_1 = 120\text{ dB}$ (limiar de dor).
Deseja-se determinar o nível sonoro percebido ($\beta_2$) por uma equipe de apoio localizada a uma distância de segurança de $r_2 = 100\text{ m}$ da turbina. Considere que a fonte emite som de forma aproximadamente esférica e despreze a dissipação atmosférica.

*Resolução Analítica Passo a Passo:*

- **Passo 1: Estabelecimento da relação entre níveis sonoros e distâncias:**
  Por definição, a diferença entre os níveis sonoros $\beta_2$ e $\beta_1$ é expressa por:
  $$\beta_2 - \beta_1 = 10 \cdot \log_{10}\left(\frac{I_2}{I_0}\right) - 10 \cdot \log_{10}\left(\frac{I_1}{I_0}\right) = 10 \cdot \log_{10}\left(\frac{I_2}{I_1}\right)$$
  Como a intensidade decai com o quadrado da distância ($I \propto 1/r^2$), a razão entre as intensidades obedece a:
  $$\frac{I_2}{I_1} = \left(\frac{r_1}{r_2}\right)^2$$
  Substituindo essa razão na equação logarítmica:
  $$\beta_2 - \beta_1 = 10 \cdot \log_{10}\left[\left(\frac{r_1}{r_2}\right)^2\right] = 10 \cdot 2 \cdot \log_{10}\left(\frac{r_1}{r_2}\right) = 20 \cdot \log_{10}\left(\frac{r_1}{r_2}\right)$$
  Isolando $\beta_2$ e invertendo a fração interna para trabalhar com valores positivos:
  $$\beta_2 = \beta_1 - 20 \cdot \log_{10}\left(\frac{r_2}{r_1}\right)$$

- **Passo 2: Substituição dos valores numéricos dados:**
  Os raios são $r_1 = 10\text{ m}$ e $r_2 = 100\text{ m}$. Portanto:
  $$\frac{r_2}{r_1} = \frac{100}{10} = 10$$
  Sabendo que $\log_{10}(10) = 1$:
  $$\beta_2 = 120 - 20 \cdot \log_{10}(10) = 120 - 20 \cdot 1 = 120 - 20 = 100\text{ dB}$$
  Portanto, ao multiplicar a distância da fonte por um fator de $10$ em um espaço tridimensional livre, a intensidade física cai por um fator de $10^2 = 100$, resultando em uma atenuação exata e fixa de $20\text{ decibéis}$ no nível sonoro percebido, reduzindo o valor de $120\text{ dB}$ para $100\text{ dB}$.

### 5. Decomposição Harmônica e Análise do Timbre
**Situação-Problema:** Um transdutor eletroacústico emite um som periódico complexo no interior de uma câmara de testes. A análise espectral realizada em um analisador de Fourier revela que o sinal de pressão do som emitido é formado pela superposição de três componentes senoidais harmônicas puras:
- Primeiro Harmônico (Fundamental): frequência $f_1 = 250\text{ Hz}$ com amplitude de pressão $\Delta p_1 = 4{,}0\text{ Pa}$.
- Segundo Harmônico: frequência $f_2 = 500\text{ Hz}$ com amplitude de pressão $\Delta p_2 = 2{,}0\text{ Pa}$.
- Terceiro Harmônico: frequência $f_3 = 750\text{ Hz}$ com amplitude de pressão $\Delta p_3 = 1{,}0\text{ Pa}$.
a) Identifique a frequência que determinará a sensação de altura (afinação) percebida pelo sistema auditivo humano.
b) Explique por que uma onda contendo apenas o primeiro harmônico soará distintamente diferente desse som composto, mesmo que ambas as ondas possuam rigorosamente a mesma frequência fundamental e idêntica potência total.

*Resolução Analítica Passo a Passo:*

- **Passo 1: Identificação da altura do som composto:**
  A sensação fisiológica de altura é primariamente governada pela **frequência fundamental** da série harmônica, correspondente ao menor valor de frequência do espectro discreto periódico ou ao máximo divisor comum das frequências presentes.
  No caso em análise, $f_1 = 250\text{ Hz}$. Portanto, o ouvinte humano perceberá uma nota musical cuja afinação corresponde com exatidão a $250\text{ Hz}$ (uma nota próxima ao Si central, $B_3$). Os harmônicos superiores de $500\text{ Hz}$ e $750\text{ Hz}$ não geram sensações de três notas separadas na percepção consciente global; em vez disso, o sistema auditivo funde todas as frequências em um único evento sonoro unificado.

- **Passo 2: Explicação da diferença perceptiva de timbre:**
  Uma onda puramente senoidal gerada apenas pelo harmônico fundamental ($250\text{ Hz}$) apresenta um perfil gráfico de pressão no tempo perfeitamente suave e sinusoidal. 
  Quando o segundo ($500\text{ Hz}$) e o terceiro ($750\text{ Hz}$) harmônicos são somados ponto a ponto no domínio temporal:
  $$\Delta p(t) = 4{,}0 \cdot \sin(2\pi \cdot 250 \cdot t) + 2{,}0 \cdot \sin(2\pi \cdot 500 \cdot t) + 1{,}0 \cdot \sin(2\pi \cdot 750 \cdot t)$$
  a crista da onda resultante torna-se assimétrica, com picos mais angulosos e vales alterados. 
  O tímpano e a membrana basilar do ouvido interno realizam mecanicamente uma transformada espectral em tempo real: enquanto a onda pura estimula apenas uma faixa restrita de células ciliadas na cóclea, a onda rica em harmônicos estimula simultaneamente três grupos distintos de células receptoras mecanossensíveis em frequências harmoniosamente ordenadas. 
  Essa diferença na distribuição espacial de estímulos na membrana basilar é traduzida pelo córtex cerebral como uma alteração profunda no **timbre**: o som composto é percebido como mais brilhante, encorpado e com maior riqueza tímbrica, permitindo identificar a "personalidade" única da fonte sonora.

---

## Erros Comuns

| Padrão de Erro Mental ou Algorítmico | Explicação Lógica do Colapso Sistêmico | Raciocínio Corretivo Obrigatório (Ajuste Cognitivo Estrutural) |
| :--- | :--- | :--- |
| **Confundir Altura com Intensidade Sonora (Chamar som forte de "alto" e som fraco de "baixo").** | O uso coloquial no cotidiano emprega a expressão "aumentar o som" ou "o rádio está muito alto" para se referir ao volume de reprodução. O estudante transfere essa linguagem informal para os testes de Física, confundindo a qualidade de Altura (ligada estritamente à frequência) com a qualidade de Intensidade (ligada à amplitude e energia). | Na terminologia estrita da Física e da Acústica, **Altura diz respeito exclusivamente à Frequência**: som alto é sinônimo obrigatório de som agudo (alta frequência), enquanto som baixo é sinônimo obrigatório de som grave (baixa frequência). O volume, por sua vez, é governado pela **Intensidade Sonora**: sons com grande amplitude de pressão e alta energia são denominados sons fortes, ao passo que sons de pequena amplitude e baixa energia são denominados sons fracos. |
| **Somar Decibéis Diretamente ao Superpor Múltiplas Fontes Sonoras.** | Diante de um enunciado que afirma que uma máquina de corte produz $80\text{ dB}$ e indaga qual será o ruído de duas máquinas idênticas trabalhando juntas, o estudante comete o erro clássico de somar $80\text{ dB} + 80\text{ dB} = 160\text{ dB}$, ignorando a natureza logarítmica da grandeza. | A escala em decibéis é não linear e baseada no logaritmo decimal da razão de intensidades físicas. O princípio físico de conservação e superposição exige somar as intensidades físicas reais expressas em watts por metro quadrado ($I_{\text{total}} = I_1 + I_2$). Como as máquinas são idênticas, a intensidade física total dobra ($I_{\text{total}} = 2I_1$). Pela propriedade $\Delta \beta = 10 \cdot \log_{10}(2) \approx 3\text{ dB}$, duas fontes de $80\text{ dB}$ produzem conjuntamente um nível sonoro de aproximadamente $83\text{ dB}$, e jamais $160\text{ dB}$. |
| **Acreditar que Sons Mais Graves Propagam-se Mais Devagar que Sons Mais Agudos no Ar.** | O estudante assume erroneamente que, por transportarem frequências diferentes ou amplitudes diferentes, os sons graves e agudos viajam com velocidades distintas na atmosfera em condições normais de pressão e temperatura. | A velocidade de propagação de qualquer onda mecânica depende **exclusivamente das propriedades elásticas e inerciais do meio material de propagação** (e de sua temperatura termodinâmica), sendo rigorosamente independente da frequência, do comprimento de onda ou da amplitude do som no ar em regime linear. Na Equação Fundamental da Ondulatória ($v = \lambda \cdot f$), quando a frequência ($f$) aumenta, o comprimento de onda ($\lambda$) diminui na exata mesma proporção inversa, mantendo a velocidade de propagação $v$ constante. Se a velocidade dependesse da frequência, o público em um auditório ouviria as notas agudas de uma orquestra antes ou depois das notas graves emitidas no mesmo instante. |
| **Julgar que o Timbre Modifica a Frequência Fundamental da Nota Musical.** | Diante de dois instrumentos executando a mesma nota musical e soando com timbres nitidamente diferentes, o estudante supõe incorretamente que as notas possuem frequências fundamentais distintas porque seus gráficos de oscilação visual não coincidem perfeitamente. | O timbre não altera nem redefine a frequência fundamental ($f_1$); ambos os instrumentos estão oscilando exatamente no mesmo período básico $T = 1/f_1$. O que difere no timbre é a presença, as fases e as amplitudes dos sobretons harmônicos superiores ($2f_1, 3f_1, 4f_1, \dots$) somados à onda fundamental. A forma geométrica resultante da onda muda drasticamente, mas o período de repetição do padrão global permanece rigorosamente inalterado e idêntico nos dois instrumentos. |
| **Assumir que um Nível Sonoro de $0\text{ dB}$ Significa Ausência Absoluta de Som no Meio.** | Ao observar o valor numérico $\beta = 0\text{ dB}$, o estudante associa o algarismo zero à nulidade física da grandeza vibratória, concluindo precipitadamente que não há qualquer onda mecânica presente no ambiente. | O valor de $0\text{ dB}$ resulta da propriedade elementar dos logaritmos em que $\log_{10}(1) = 0$. Esse patamar indica simplesmente que a intensidade física do som analisado é rigorosamente igual à intensidade de referência do limiar de audibilidade humano ($I = I_0 = 1{,}0 \times 10^{-12}\text{ W/m}^2$). Há vibração mecânica mensurável e energia fluindo pelo meio; trata-se apenas do menor valor médio que o ouvido de um ser humano jovem e sadio consegue discriminar. Sons com intensidades físicas inferiores a $I_0$ geram níveis sonoros matematicamente negativos em decibéis, embora continuem existindo fisicamente na matéria. |

---

## Conexões Interdisciplinares

### 1. Fisiologia Humana e Mecanismos da Audição Biológica
A percepção das três qualidades fisiológicas do som apoia-se em um primoroso aparato de engenharia biomecânica localizado no crânio humano:
- O **ouvido externo** (pavilhão auricular e meato acústico externo) atua como um captador direcional e ressonador acústico, amplificando passivamente as frequências situadas na faixa de $2000\text{ Hz}$ a $4000\text{ Hz}$ — faixa crítica para a inteligibilidade da fala e das consoantes na comunicação humana.
- O **ouvido médio** abriga a membrana timpânica conectada a uma cadeia de três minúsculos ossículos (martelo, bigorna e estribo). Esse sistema funciona como um casador de impedância acústica: converte as oscilações de grande amplitude e baixa pressão do ar em oscilações de pequena amplitude e alta pressão no fluido aquoso (perilinfa) do ouvido interno, superando a perda reflexiva que ocorreria em uma interface direta ar-líquido.
- O **ouvido interno** abriga a cóclea, uma estrutura helicoidal que contém o órgão de Corti sobre a membrana basilar. Conforme demonstrado pelo biofísico Georg von Békésy (Nobel de Medicina de 1961), a membrana basilar possui largura e rigidez mecânica graduadas continuamente ao longo de seu percurso:
  - A base da cóclea, próxima à janela oval, é estreita e muito rígida, ressonando com **altas frequências (sons agudos)**.
  - O ápice da cóclea (helicotrema) é largo e flexível, ressonando preferencialmente com **baixas frequências (sons graves)**.
Essa organização espacial topográfica, denominada **tonotopia**, permite que o cérebro identifique a altura do som com base na localização exata das células ciliadas mecanossensíveis que sofrem despolarização, ilustrando a simbiose perfeita entre a física ondulatória e a neurobiologia.

### 2. Musicologia, Teoria Harmônica e Acústica dos Instrumentos Musicais
A construção e a classificação organológica dos instrumentos musicais clássicos e populares baseiam-se diretamente na manipulação física do timbre, da altura e da intensidade:
- Nos **instrumentos de corda** (como violão, violoncelo e piano), a afinação (altura) é determinada pela densidade linear de massa ($\mu$), pelo comprimento vibrante ($L$) e pela tração aplicada ($T$), segundo a Lei de Mersenne ($v = \sqrt{T/\mu}$ e $f_1 = \frac{v}{2L}$). O timbre singular de cada modelo é moldado pela caixa acústica oca de madeira compensada, que seleciona certas frequências harmônicas por ressonância modal interna e atenua outras.
- Nos **instrumentos de sopro** (como flautas, oboés, clarinetes e trompetes), a geração do som ocorre pelo confinamento de ondas estacionárias de pressão em colunas gasosas no interior de tubos abertos ou fechados. Tubos cilíndricos abertos produzem todos os harmônicos inteiros ($f_n = n \cdot f_1$), enquanto tubos fechados em uma das extremidades produzem estritamente os harmônicos ímpares ($f_n = n \cdot f_1$, com $n = 1, 3, 5, \dots$), conferindo ao clarinete um timbre oco e característico que difere acentuadamente do brilho harmônico do saxofone ou da flauta doce.

### 3. Engenharia de Áudio, Arquitetura e Controle de Poluição Sonora
A aplicação prática dos princípios de intensidade sonora e decibéis é basilar na arquitetura civil contemporânea e na saúde pública ocupacional:
- O projeto de teatros, auditórios e salas de concerto exige o controle meticuloso do **tempo de reverberação** (tempo necessário para que o nível de intensidade sonora decaia em $60\text{ dB}$ após o desligamento da fonte emissora primária). Materiais porosos e de alta densidade (como painéis de lã mineral e espumas anecóicas com relevo piramidal) dissipam a energia mecânica vibratória em calor microscópico através de atrito viscoso nos poros, diminuindo os níveis indesejáveis de eco e reflexões parasitas que prejudicariam a percepção do timbre orquestral.
- No âmbito da saúde coletiva e medicina do trabalho, a exposição crônica prolongada a níveis sonoros superiores a $85\text{ dB}$ (normatizado no Brasil pela NR-15 do Ministério do Trabalho) provoca a Perda Auditiva Induzida por Ruído (PAIR). Esse trauma contínuo danifica irreparavelmente as células ciliadas da membrana basilar coclear, que não possuem capacidade de regeneração celular em seres humanos adultos, justificando o uso mandatório de Equipamentos de Proteção Individual (EPI), como protetores auriculares circum-auriculares e conchas isolantes em canteiros de obras e fábricas industriais.

### 4. Engenharia Biomédica e Medicina Diagnóstica: O Efeito Piezoelétrico no Ultrassom
A exploração das propriedades de propagação de ondas mecânicas em tecidos moles viabilizou a criação da **Ultrassonografia (Ecografia)** médica:
- Os transdutores ecográficos utilizam cristais cerâmicos artificiais (como o titanato zirconato de chumbo - PZT) que exibem o **efeito piezoelétrico inverso**: pulsos elétricos periódicos induzem deformações mecânicas microscópicas de altíssima frequência no cristal, emitindo feixes de ondas ultrassônicas na faixa de $2\text{ MHz}$ a $15\text{ MHz}$.
- Ao penetrarem no corpo humano, essas ondas propagam-se longitudinalmente e sofrem reflexões mecânicas parciais nas interfaces que separam tecidos corporais com impedâncias acústicas distintas ($Z = \rho \cdot v$), como a fronteira entre músculo, gordura e líquido amniótico.
- Medindo com precisão cronométrica o tempo decorrido entre a emissão do pulso acústico e a recepção do eco refletido ($\Delta t$), um microprocessador reconstrói imagens anatômicas bidimensionais e tridimensionais em tempo real. Por empregar ondas puramente mecânicas de potência controlada, a ultrassonografia não possui natureza ionizante, representando um procedimento diagnóstico inteiramente seguro para a avaliação obstétrica fetal e monitoramento de gestantes.

---

## Resumo para Revisão

- **Natureza Mecânica Longitudinal do Som:** O som propaga-se como ondas longitudinais de compressão e rarefação de pressão em fluidos, exigindo imperativamente um meio material elástico para viajar ($v_{\text{sólidos}} > v_{\text{líquidos}} > v_{\text{gases}}$). É **impossível a propagação do som no vácuo**.
- **Espectro de Frequências da Audição Humana:** Compreende a faixa audível entre $20\text{ Hz}$ e $20.000\text{ Hz}$. Frequências abaixo de $20\text{ Hz}$ constituem o **infrassom**; frequências superiores a $20.000\text{ Hz}$ constituem o **ultrassom**.
- **Primeira Qualidade: Altura Sonora:** Relacionada direta e unicamente com a **frequência** ($f$) da onda:
  - *Sons Graves (Baixos):* Baixa frequência, grande comprimento de onda ($\lambda$).
  - *Sons Agudos (Altos):* Alta frequência, pequeno comprimento de onda ($\lambda$).
  - *Oitava Musical:* Dobro da frequência fundamental ($f_2 = 2f_1$).
- **Segunda Qualidade: Intensidade Sonora (Sonoridade):** Relacionada com a **amplitude** ($A$) e a quantidade de energia mecânica transportada pela onda:
  - *Sons Fortes:* Grande amplitude, alta densidade de energia (grande volume).
  - *Sons Fracos:* Pequena amplitude, baixa densidade de energia (pequeno volume).
- **Intensidade Física ($I$):** Potência distribuída por unidade de área perpendicular ($I = \text{Pot}/A$, em $\text{W/m}^2$). Para fontes esféricas isotrópicas tridimensionais, obedece à lei do inverso do quadrado da distância: $I = \frac{\text{Pot}}{4\pi r^2}$.
- **Nível de Intensidade Sonora em Decibéis ($\beta$):** Escala logarítmica proporcional à resposta auditiva humana:
  $$\beta = 10 \cdot \log_{10}\left(\frac{I}{I_0}\right)$$
  onde $I_0 = 1{,}0 \times 10^{-12}\text{ W/m}^2$ é o limiar de audibilidade humano ($0\text{ dB}$) e $I_{\text{dor}} = 1{,}0\text{ W/m}^2$ é o limiar de dor ($120\text{ dB}$).
- **Regras Operatórias dos Decibéis:**
  - Duplicar a intensidade física ($2I$) acarreta um aumento de aproximadamente $+3\text{ dB}$.
  - Multiplicar a intensidade física por dez ($10I$) adiciona $+10\text{ dB}$.
  - **Superposição de fontes:** Somam-se sempre as intensidades físicas reais ($I_{\text{total}} = I_1 + I_2$), **sendo estritamente vedada a soma algébrica direta dos decibéis**.
- **Terceira Qualidade: Timbre:** Capacidade fisiológica de discriminar sons de mesma altura e mesma intensidade emitidos por instrumentos distintos. O timbre é determinado pela **forma geométrica da onda**, originada pela superposição da frequência fundamental com seus harmônicos superiores ($f_n = n \cdot f_1$) em amplitudes e fases específicas (Teorema de Fourier).
- [Próximo Tópico: Fenômenos Ondulatórios Sonoros: Reflexão, Refração, Difração e Efeito Doppler](../cap-19-as-ondas-sonoras/ebooks/fis2-c19-obj2-fenomenos-sonoros-doppler.md)

*(Nota de Integração: Usado para respostas curtas e futuras sessões de revisão no app)*

---

## Referências

- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular: Educação é a Base**. Brasília: MEC/SEB, 2018.
- HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. **Fundamentos de Física, Volume 2: Gravitação, Ondas e Termodinâmica**. 10. ed. Rio de Janeiro: LTC, 2016.
- MÁXIMO, Antonio; ALVARENGA, Beatriz. **Física: Volume Único**. 1. ed. São Paulo: Scipione, 2018.
- NUSSENZVEIG, Herch Moysés. **Curso de Física Básica: Fluidos, Oscilações e Ondas, Calor (Vol. 2)**. 5. ed. São Paulo: Blucher, 2014.
- SEARS, Francis Weston; ZEMANSKY, Mark Waldo; YOUNG, Hugh D.; FREEDMAN, Roger A. **Física II: Termodinâmica e Ondas**. 14. ed. São Paulo: Pearson Education do Brasil, 2016.
- TIPLER, Paul Allen; MOSCA, Gene. **Física para Cientistas e Engenheiros, Volume 1: Mecânica, Oscilações e Ondas, Termodinâmica**. 6. ed. Rio de Janeiro: LTC, 2009.

---

> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`fis2-c19-obj1-qualidades-fisiologicas-som-exercicios.md`) utilizando a skill **Exercise Creator**.

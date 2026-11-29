---
série: "3ª Série - Ensino Médio"
disciplina: "Física"
unidade_temática: "Eletromagnetismo"
objeto_de_conhecimento: "Campo Magnético Gerado por Correntes: Fio Retilíneo, Espira Circular e Solenoide"
habilidades: "EM13CNT103, EM13CNT106, EM13CNT308"
pré-requisitos: "Conceito de Campo Magnético, Fontes Naturais e Artificiais de Magnetismo, Corrente Elétrica, Vetores no Espaço Tridimensional"
nível_dificuldade: "Intermediário a Avançado"
tempo_estimado_de_leitura: "35 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Campo Magnético", "Fio Retilíneo Longo", "Espira Circular", "Solenoide", "Permeabilidade Magnética", "Regra da Mão Direita", "Eletroímã", "Superposição de Campos"]
fonte_bibliografica: "BNCC (MEC, 2018); Ramalho, Ferraro e Toledo (2014); Halliday, Resnick e Walker (2016); Tipler e Mosca (2019); Sears, Zemansky, Young e Freedman (2016); Alvarenga e Máximo (2018)"
---

# Campo Magnético Gerado por Correntes: Fio Retilíneo, Espira Circular e Solenoide

## Conceitos

### 1. O Experimento de Oersted (1820) e a Origem Eletrodinâmica do Magnetismo

Até as primeiras décadas do século XIX, os fenômenos elétricos e magnéticos eram compreendidos pela ciência natural como províncias inteiramente isoladas e independentes da física. A eletricidade confinava-se ao estudo das cargas elétricas estáticas em repouso (eletrostática) e ao recente fluxo contínuo de cargas obtido por meio da pilha voltaica de 1800. O magnetismo, por sua vez, restringia-se às forças de atração e repulsão manifestadas por ímãs naturais de magnetita e pelas agulhas orientadoras das bússolas de navegação.

Em julho de 1820, o físico e químico dinamarquês Hans Christian Oersted (1777–1851) realizou uma observação experimental que transformou de forma definitiva os fundamentos da física clássica: ao posicionar uma bússola magnética orientada paralelamente a um condutor metálico e fechar o circuito elétrico conectado a uma bateria, a agulha imantada sofreu uma deflexão abrupta e imediata, buscando estabilizar-se em uma posição perpendicular ao alinhamento original do condutor (Ramalho et al., 2014, p. 192).

A relevância teórica dessa constatação é monumental:
1. **Cargas em repouso:** Criam no espaço circunvizinho exclusivamente um campo elétrico $\vec{E}$. Não geram nenhuma modalidade de interação ou força magnética sobre ímãs estacionários.
2. **Cargas em movimento ordenado (corrente elétrica $i$):** Mantêm a neutralidade eletrostática macroscópica global do condutor (pois o número de elétrons livres em trânsito iguala rigorosamente o número de íons positivos fixos na rede cristalina), mas dão origem no espaço a um **campo magnético** $\vec{B}$.
3. **Unificação do Eletromagnetismo:** O magnetismo não decorre da existência de uma "massa magnética" hipotética ou de monopolos magnéticos isolados, mas sim da movimentação relativa de cargas elétricas. Todo magnetismo no Universo, desde o ímã de neodímio fixado em um refrigerador até o campo geomagnético da Terra, provém em última instância do movimento de cargas elétricas (correntes de condução microscópicas e momentos magnéticos orbitais e de spin eletrônico) (Tipler; Mosca, 2019, p. 815).

O vetor indução magnética, designado pelo símbolo $\vec{B}$, é a grandeza vetorial que quantifica a intensidade, a direção e o sentido do campo magnético em cada ponto do espaço. No Sistema Internacional de Unidades (SI), a unidade fundamental de intensidade de campo magnético é o **tesla** ($\text{T}$), em homenagem ao cientista sérvio-americano Nikola Tesla (1856–1943):
$$1 \ \text{T} = 1 \ \frac{\text{N}}{\text{A}\cdot\text{m}} = 1 \ \frac{\text{kg}}{\text{A}\cdot\text{s}^2}$$

Uma unidade histórica e prática frequentemente empregada em contextos de campos fracos (como o campo magnético terrestre) é o **gauss** ($\text{G}$), cuja conversão direta é:
$$1 \ \text{T} = 10^4 \ \text{G} \quad \Longleftrightarrow \quad 1 \ \text{G} = 10^{-4} \ \text{T}$$

---

### 2. A Permeabilidade Magnética do Meio ($\mu$)

A intensidade do campo magnético estabelecido por uma determinada corrente elétrica em um ponto depende decisivamente da natureza material do meio físico circundante. Essa propriedade física de resposta e transmissão magnética é denominada **permeabilidade magnética** e simbolizada pela letra grega $\mu$.

No vácuo (e, com excelente aproximação prática, no ar atmosférico à pressão ambiente), a constante fundamental de permeabilidade magnética é designada por $\mu_0$ e possui o valor tabelado no SI de:
$$\mu_0 = 4\pi \times 10^{-7} \ \frac{\text{T}\cdot\text{m}}{\text{A}} \approx 1,2566 \times 10^{-6} \ \frac{\text{T}\cdot\text{m}}{\text{A}}$$

Quando o meio circundante ou o núcleo interno de uma estrutura condutora é preenchido por um material ponderável qualquer, a permeabilidade absoluta do meio $\mu$ é relacionada à constante do vácuo por meio da **permeabilidade magnética relativa** ($\mu_r$):
$$\mu = \mu_r \cdot \mu_0$$

De acordo com o valor adimensional de $\mu_r$ e o comportamento de seus dipolos magnéticos atômicos frente a um campo externo indutor, as substâncias são classificadas em três categorias fundamentais (Sears et al., 2016, p. 210):

1. **Materiais Diamagnéticos:** Apresentam permeabilidade relativa ligeiramente inferior a $1$ ($\mu_r \lesssim 1$). Quando submetidos a um campo magnético externo, os dipolos atômicos induzidos orientam-se em sentido contrário ao campo aplicado, provocando uma repulsão tênue e uma discreta redução na intensidade do campo resultante (exemplos: cobre, bismuto, prata, água e grafite).
2. **Materiais Paramagnéticos:** Apresentam permeabilidade relativa ligeiramente superior a $1$ ($\mu_r \gtrsim 1$). Seus átomos possuem momentos magnéticos permanentes aleatoriamente orientados pela agitação térmica; sob a ação de um campo externo, sofrem um alinhamento parcial e transitório na mesma direção do campo, amplificando-o muito discretamente (exemplos: alumínio, platina, magnésio e oxigênio molecular líquido).
3. **Materiais Ferromagnéticos:** Apresentam permeabilidade relativa extremamente elevada, atingindo valores da ordem de centenas, milhares ou dezenas de milhares ($\mu_r \gg 1$, com valores variando tipicamente entre $10^2$ e $10^5$). Em sua estrutura cristalina microscópica, as interações de troca quântica formam grandes agrupamentos de átomos com momentos magnéticos estritamente paralelos entre si, denominados **domínios magnéticos de Weiss**. Na presença de uma corrente elétrica externa indutora, esses domínios alinham-se massivamente na direção do campo aplicado, multiplicando a intensidade do campo em centenas ou milhares de vezes (exemplos clássicos: ferro macio, níquel, cobalto e ligas de aço-silício). Essa propriedade física é a espinha dorsal da engenharia de eletroímãs, transformadores e núcleos de solenoides industriais (Halliday et al., 2016, p. 230).

---

### 3. Convenção de Representação Espacial Tridimensional em Planos Bidimensionais

Como o campo magnético é um ente intrinsecamente tridimensional cujas linhas de indução circulam em torno dos condutores, a representação de correntes e vetores de indução em páginas de livros, quadros e telas requer uma convenção gráfica rigorosa para orientações perpendiculares ao plano do desenho:

- **Símbolo de Saída ($\odot$ ou $\bullet$):** Representa um vetor orientado perpendicularmente ao plano, **apontando para fora da página/tela** (no sentido do observador). Faz analogia visual com a ponta cônica de uma flecha que avança em direção aos olhos do observador.
- **Símbolo de Entrada ($\otimes$ ou $\times$):** Representa um vetor orientado perpendicularmente ao plano, **apontando para dentro da página/tela** (afastando-se do observador). Faz analogia visual com a cruz formada pelas penas estabilizadoras traseiras de uma flecha que se afasta do observador.

O domínio imediato dessa convenção gráfica é indispensável para evitar equívocos graves na determinação de sentidos em exames e modelagens analíticas (Alvarenga; Máximo, 2018, p. 388).

---

### 4. Campo Magnético Gerado por Fio Retilíneo Longo

Considere um condutor metálico retilíneo, delgado e de comprimento muito superior às distâncias radiais dos pontos de observação (modelo idealizado de **fio retilíneo longo** ou semi-infinito), percorrido por uma corrente elétrica contínua e estacionária de intensidade $i$.

#### Morfologia das Linhas de Indução Magnética
As linhas de indução do campo magnético gerado por um condutor retilíneo possuem uma geometria perfeitamente circular:
- Formam **circunferências concêntricas** situadas em planos estritamente perpendiculares ao eixo longitudinal do fio condutor;
- Têm o próprio eixo do fio como centro comum geométrico;
- Não possuem começo nem fim (são curvas contínuas e fechadas sobre si mesmas), refletindo a propriedade física universal da inexistência de cargas magnéticas pontuais isoladas (ausência de monopolos magnéticos).

#### A Regra da Mão Direita (Para Fios Retilíneos)
A orientação espacial das linhas de indução ao redor do condutor retilíneo é determinada univocamente pela clássica **Regra da Mão Direita** (frequentemente chamada de Regra do Polegar Direito):
1. Posicione o **polegar da mão direita** estendido e alinhado paralelamente ao condutor metálico, apontando no sentido convencional da corrente elétrica $i$ (sentido do fluxo hipotético de portadores positivos);
2. Envolva imaginariamente o condutor com os **outros quatro dedos flexionados** da mão direita;
3. O sentido de encurvamento natural desses quatro dedos indica precisamente o **sentido de circulação tangencial** das linhas de indução magnética $\vec{B}$ ao redor do condutor.

Em qualquer ponto do espaço a uma distância radial $r$, o vetor campo magnético $\vec{B}$ é rigorosamente **tangente à linha de indução circular** que passa por esse ponto e possui o mesmo sentido de circulação indicado pela mão direita (Ramalho et al., 2014, p. 195).

```
        ^  Corrente i (sentido do polegar)
        |
        |      . P  (B saindo do plano: [O])
        |      .
     ---|----------------- Condutor Retilneo Longo
        |      .
        |      . Q  (B entrando no plano: [X])
        |
```

#### Dedução Conceitual e Expressão Matemática
A intensidade do campo magnético $B$ gerado por um fio retilíneo longo resulta da distribuição cumulativa dos efeitos magnéticos de cada segmento de carga em movimento ao longo de toda a extensão do condutor. No âmbito do Ensino Médio, essa relação quantitativa é fundamentada pela simetria cilíndrica do problema:
- A intensidade $B$ é diretamente proporcional à intensidade da corrente elétrica $i$ que atravessa a seção transversal do fio ($B \propto i$);
- A intensidade $B$ decresce continuamente à medida que o ponto de medição se afasta radialmente do eixo do condutor, sendo inversamente proporcional ao perímetro da linha circular imaginária de raio $r$, que vale $2\pi r$ ($B \propto 1/r$).

Agrupando a constante fundamental do meio ($\mu_0$), obtém-se a célebre expressão da intensidade do campo magnético a uma distância perpendicular $r$ de um fio retilíneo longo:
$$B = \frac{\mu_0 \cdot i}{2\pi \cdot r}$$

Nessa equação:
- $B$ representa a intensidade do campo magnético em teslas ($\text{T}$);
- $\mu_0$ é a permeabilidade magnética do vácuo ($4\pi \times 10^{-7} \ \text{T}\cdot\text{m}/\text{A}$);
- $i$ é a corrente elétrica estacionária em ampères ($\text{A}$);
- $r$ é a menor distância perpendicular medida a partir do centro do fio até o ponto considerado, em metros ($\text{m}$).

Se o condutor estiver imerso em um meio material homogêneo com permeabilidade relativa $\mu_r$, a permeabilidade do vácuo $\mu_0$ é substituída por $\mu = \mu_r \cdot \mu_0$:
$$B = \frac{\mu \cdot i}{2\pi \cdot r} = \frac{\mu_r \cdot \mu_0 \cdot i}{2\pi \cdot r}$$

#### Princípio da Superposição Linear
Quando dois ou mais condutores retilíneos percorridos por correntes coexistem em uma mesma região do espaço, o campo magnético resultante $\vec{B}_{\text{res}}$ em qualquer ponto é obtido pela **soma vetorial direta** dos campos individuais produzidos isoladamente por cada condutor naquele ponto (Halliday et al., 2016, p. 226):
$$\vec{B}_{\text{res}} = \vec{B}_1 + \vec{B}_2 + \dots + \vec{B}_n = \sum_{k=1}^n \vec{B}_k$$

Como se trata de uma soma estritamente vetorial, deve-se levar em conta não apenas os módulos numéricos, mas os ângulos e sentidos de cada vetor no espaço tridimensional.

---

### 5. Campo Magnético Gerado por Espira Circular Plana e Bobina Chata

Se dobrarmos um condutor retilíneo homogêneo e fecharmos sua forma em uma trajetória circular de raio $R$, mantendo seus dois terminais isolados e muito próximos para entrada e saída de corrente, temos uma **espira circular condutora plana**.

#### Morfologia das Linhas de Indução na Espira
Ao curvar o condutor em formato de círculo, as linhas circulares concêntricas geradas por cada trecho do fio somam-se construtivamente na região interna da espira:
- No interior da espira, as linhas de indução atravessam o plano circular de maneira concentrada;
- No ponto central geométrico (centro da espira), a linha de indução magnética é rigorosamente **retilínea e perpendicular ao plano da espira**;
- À medida que se afasta do centro em direção à borda condutora, as linhas curvam-se progressivamente, envolvendo o fio e fechando-se no espaço exterior.

#### Orientação do Vetor Campo no Centro da Espira
Para determinar a direção e o sentido do vetor campo magnético $\vec{B}$ no centro da espira circular, aplica-se uma variante ergonômica da Regra da Mão Direita:
1. Posicione os **quatro dedos flexionados da mão direita** acompanhando o sentido de rotação da corrente elétrica $i$ ao longo da circunferência da espira;
2. O **polegar da mão direita**, mantido estendido e apontando perpendicularmente ao plano da espira, indicará imediatamente a direção e o sentido do vetor campo magnético $\vec{B}$ no centro do anel condutor.

#### Polaridade Magnética da Espira
Uma espira circular percorrida por corrente elétrica comporta-se identicamente a um ímã dipolar delgado em formato de disco:
- **Face Norte Magnética:** É a face da espira da qual as linhas de campo magnético **emergem** (saem). Ao olhar diretamente de frente para essa face, observa-se que o sentido convencional da corrente elétrica é **anti-horário** (associação mnemônica da letra maiúscula $\mathbf{N}$, cujas extremidades apontam em sentido anti-horário).
- **Face Sul Magnética:** É a face da espira na qual as linhas de campo magnético **penetram** (entram). Ao olhar de frente para essa face, observa-se que o sentido convencional da corrente elétrica é **horário** (associação mnemônica da letra maiúscula $\mathbf{S}$, cujas extremidades apontam em sentido horário).

Portanto, duas espiras circulares paralelas e coaxiais atraem-se mutuamente quando percorridas por correntes de mesmo sentido (faces de nomes contrários defrontadas: Norte com Sul) e repelem-se quando percorridas por correntes de sentidos opostos (faces de mesmo nome defrontadas: Norte com Norte ou Sul com Sul) (Tipler; Mosca, 2019, p. 817).

#### Expressão Matemática do Campo no Centro da Espira
No centro exato de uma espira circular plana de raio $R$ no vácuo, percorrida por corrente $i$, a intensidade do campo magnético é calculada por:
$$B = \frac{\mu_0 \cdot i}{2 R}$$

#### Comparação Analítica Crucial com o Fio Retilíneo
É imperativo confrontar a fórmula do fio retilíneo com a fórmula do centro da espira:
- Fio Retilíneo Longo: $B_{\text{fio}} = \frac{\mu_0 \cdot i}{2\pi \cdot r}$
- Centro da Espira Circular: $B_{\text{espira}} = \frac{\mu_0 \cdot i}{2 R}$

Observe a ausência do fator irracional $\pi$ no denominador da espira circular. Essa diferença física e geométrica fundamental decorre do fato de que, na espira, todos os pontos da circunferência condutora encontram-se rigorosamente à mesma distância $R$ do centro e contribuem vetorialmente no mesmo sentido normal ao plano, eliminando o fator geométrico de integração angular ($2\pi$) que dispersa o campo no espaço aberto do fio infinito (Sears et al., 2016, p. 212).

#### A Bobina Chata (Associação Compacta de Espiras)
Quando se enrolam $N$ espiras condutoras circulares idênticas de raio comum $R$, justapostas firmemente umas sobre as outras de tal forma que a espessura total do enrolamento seja desprezível em relação ao raio $R$, o dispositivo é denominado **bobina chata**.

Como cada uma das $N$ espiras é percorrida pela mesma corrente $i$ no mesmo sentido, os campos magnéticos individuais no centro somam-se construtivamente por superposição linear:
$$B = N \cdot \left(\frac{\mu_0 \cdot i}{2 R}\right) = \frac{\mu_0 \cdot N \cdot i}{2 R}$$

Essa propriedade possibilita construir dispositivos de alta sensibilidade e campos intensos sem a necessidade de elevar a corrente elétrica a valores perigosos que causariam aquecimento excessivo por Efeito Joule.

---

### 6. Campo Magnético no Interior de um Solenoide Ideal (Bobina Longa)

O **solenoide**, vulgarmente conhecido no meio técnico como **bobina longa**, é um dispositivo constituído por um fio condutor isolado enrolado em forma de hélice cilíndrica com passos regulares em torno de um núcleo (que pode ser o próprio ar/vácuo ou um corpo cilíndrico de material ferromagnético).

#### O Conceito de Solenoide Ideal
Um solenoide é classificado matematicamente como **ideal** quando satisfaz duas condições de contorno físicas:
1. Seu comprimento longitudinal $L$ é muito superior ao seu diâmetro ou raio transversal $R$ ($L \gg R$);
2. Suas espiras são extremamente cerradas e compactas, de modo que o passo da hélice seja infinitesimalmente pequeno e cada volta possa ser aproximada por uma espira circular plana perpendicular ao eixo longitudinal.

#### Características do Campo Magnético no Solenoide Ideal
O arranjo cilíndrico em hélice do solenoide ideal confere ao campo magnético propriedades de excepcional regularidade e simetria:
- **No interior do solenoide:** Longe das extremidades, o campo magnético é **rigorosamente uniforme**. As linhas de indução são retas paralelas ao eixo do cilindro, perfeitamente equidistantes e com a mesmíssima intensidade vetorial em qualquer ponto transversal ou longitudinal da câmara interna.
- **No exterior do solenoide:** O campo magnético externo é praticamente **nulo** ($B_{\text{ext}} \approx 0$). Os campos magnéticos gerados por segmentos de espiras adjacentes no espaço exterior cancelam-se destrutivamente por interferência vetorial.
- **Nas extremidades abertas (bordas do solenoide):** As linhas de campo divergem no espaço exterior, e a intensidade do campo magnético nas bordas exatas de um solenoide longo cai exatamente para a metade do valor do centro uniforme ($B_{\text{borda}} \approx \frac{1}{2} B_{\text{interno}}$).

#### Orientação do Campo no Solenoide
Para determinar o sentido do vetor $\vec{B}$ no interior do solenoide:
1. Envolva o cilindro com a mão direita, fazendo com que os quatro dedos flexionados acompanhem o sentido da corrente elétrica $i$ que percorre as espiras na superfície cilíndrica;
2. O polegar direito estendido apontará ao longo do eixo central do solenoide, indicando a extremidade que atua como **Polo Norte** (de onde as linhas de indução emergem para o meio externo). A extremidade oposta atua como **Polo Sul** (onde as linhas de indução retornam e entram no cilindro).

#### Densidade Linear de Espiras ($n$)
A intensidade do campo magnético interno depende da densidade espacial com que as espiras estão distribuídas ao longo do comprimento $L$ do solenoide. Define-se a **densidade linear de espiras** ($n$) como o quociente entre o número total de espiras $N$ e o comprimento longitudinal total $L$:
$$n = \frac{N}{L}$$

No Sistema Internacional, a unidade de $n$ é expressa em **espiras por metro** ($\text{espiras}/\text{m}$ ou simplesmente $\text{m}^{-1}$).

#### Equação Fundamental do Solenoide Ideal
A intensidade do campo magnético uniforme $B$ no interior de um solenoide ideal no vácuo é dada pelo produto da permeabilidade do meio, da densidade linear de espiras e da corrente elétrica:
$$B = \mu_0 \cdot n \cdot i = \mu_0 \cdot \left(\frac{N}{L}\right) \cdot i$$

Observe um fato físico extraordinário nessa equação: **a intensidade do campo magnético no interior de um solenoide ideal não depende do raio transversal $R$ nem da área da seção reta do cilindro**! Desde que a condição de solenoide longo ($L \gg R$) seja mantida, um solenoide de raio fino e um solenoide de raio largo com o mesmo valor de $n$ e atravessados pela mesma corrente $i$ produzirão rigorosamente o mesmíssimo valor de campo magnético em seu interior (Halliday et al., 2016, p. 232).

#### Efeito da Inserção de um Núcleo Ferromagnético: O Eletroímã
Se o interior oco do solenoide for preenchido com uma barra de material ferromagnético de alta permeabilidade (como ferro doce ou aço com silício), a permeabilidade magnética é multiplicada pelo fator $\mu_r$:
$$B = \mu \cdot n \cdot i = \mu_r \cdot \mu_0 \cdot \left(\frac{N}{L}\right) \cdot i$$

Como $\mu_r$ para o ferro doce atinge ordens de grandeza entre $1.000$ e $10.000$, o campo magnético é amplificado por milhares de vezes com o mesmíssimo consumo de energia elétrica. Esse dispositivo constitui a base física dos **eletroímãs**, cujas propriedades magnéticas podem ser instantaneamente ativadas, moduladas ou interrompidas por meio da abertura e do fechamento de interruptores elétricos (Ramalho et al., 2014, p. 198).

---

### 7. Síntese Comparativa das Três Fontes Clássicas de Campo Magnético

A tabela a seguir consolida as três geometrias fundamentais estudadas, destacando a relação funcional da intensidade com os parâmetros geométricos:

| Configuração Condutora | Geometria das Linhas de Indução | Fórmula da Intensidade do Campo ($B$) | Dependência da Distância / Dimensão |
| :--- | :--- | :--- | :--- |
| **Fio Retilíneo Longo** | Circunferências concêntricas perpendiculares ao fio | $B = \frac{\mu_0 \cdot i}{2\pi \cdot r}$ | Inversamente proporcional à distância radial $r$ |
| **Espira Circular Plana** | Curvas fechadas; no centro é reta perpendicular ao plano | $B = \frac{\mu_0 \cdot i}{2 R}$ (para $N$ espiras: $B = \frac{N \mu_0 i}{2 R}$) | Inversamente proporcional ao raio geométrico $R$ |
| **Solenoide Ideal Longo** | Retas paralelas uniformes no interior; nulo no exterior | $B = \mu_0 \cdot n \cdot i = \mu_0 \left(\frac{N}{L}\right) i$ | Independente do raio $R$; proporcional à densidade linear $n = N/L$ |

---

## Exemplos (Na Prática)

### Exemplo 1: Campo de Fio Retilíneo e Deflexão de Bússola no Experimento de Oersted
Um condutor retilíneo muito longo é disposto horizontalmente no laboratório, alinhado exatamente ao longo da direção Norte-Sul magnética da Terra. Um experimentador posiciona uma bússola magnética horizontal a uma distância vertical $r = 5{,}0 \ \text{cm}$ ($0{,}050 \ \text{m}$) diretamente abaixo do condutor. Sabe-se que a componente horizontal do campo magnético terrestre local vale $B_T = 20 \ \mu\text{T} = 2{,}0 \times 10^{-5} \ \text{T}$ e aponta para o Norte geográfico. Uma corrente contínua de intensidade $i = 20 \ \text{A}$ é acionada no fio, fluindo do Sul para o Norte.

Determine:
a) A intensidade do campo magnético $B_{\text{fio}}$ gerado pela corrente na posição da bússola;
b) A direção e o sentido do vetor $\vec{B}_{\text{fio}}$;
c) O ângulo de deflexão $\theta$ assumido pela agulha da bússola em relação à direção Norte-Sul original.

#### Resolução Passo a Passo:

**Item a:** Cálculo da intensidade do campo gerado pelo fio retilíneo.
Dados fornecidos:
- $\mu_0 = 4\pi \times 10^{-7} \ \text{T}\cdot\text{m}/\text{A}$
- $i = 20 \ \text{A}$
- $r = 5{,}0 \ \text{cm} = 0{,}050 \ \text{m} = 5{,}0 \times 10^{-2} \ \text{m}$

Aplicando a equação fundamental do condutor retilíneo longo:
$$B_{\text{fio}} = \frac{\mu_0 \cdot i}{2\pi \cdot r} = \frac{(4\pi \times 10^{-7} \ \text{T}\cdot\text{m}/\text{A}) \cdot (20 \ \text{A})}{2\pi \cdot (0{,}050 \ \text{m})}$$

Simplificando o fator $2\pi$ do numerador com o denominador:
$$B_{\text{fio}} = \frac{2 \times 10^{-7} \cdot 20}{0{,}050} = \frac{40 \times 10^{-7}}{5{,}0 \times 10^{-2}} = 8{,}0 \times 10^{-5} \ \text{T} = 80 \ \mu\text{T}$$

**Item b:** Determinação vetorial pela Regra da Mão Direita.
Posicionando o polegar direito no sentido da corrente (apontando para o Norte):
- Acima do fio, os dedos emergem apontando para o Leste;
- À direita do fio, os dedos descem;
- Diretamente abaixo do fio (onde a bússola está situada), os dedos curvados apontam horizontalmente para o **Oeste**.
Portanto, o vetor $\vec{B}_{\text{fio}}$ possui direção horizontal e sentido apontando para o **Oeste**, sendo perpendicular à direção do campo magnético terrestre $\vec{B}_T$ (que aponta para o Norte).

**Item c:** Ângulo de equilíbrio da agulha magnética.
A agulha imantada da bússola alinha-se estritamente na direção da resultante vetorial dos campos magnéticos $\vec{B}_{\text{res}} = \vec{B}_T + \vec{B}_{\text{fio}}$.
Como $\vec{B}_T$ (direção Norte) e $\vec{B}_{\text{fio}}$ (direção Oeste) formam entre si um ângulo reto ($90^\circ$), o triângulo vetorial formado estabelece que:
$$\tan\theta = \frac{B_{\text{fio}}}{B_T} = \frac{80 \ \mu\text{T}}{20 \ \mu\text{T}} = 4{,}0$$

Calculando o arco cuja tangente vale $4{,}0$:
$$\theta = \arctan(4{,}0) \approx 76^\circ$$

Conclusão física: O campo magnético produzido pela corrente do fio superou amplamente o campo terrestre local, forçando a agulha da bússola a desviar expressivos $76^\circ$ para o Oeste, reproduzindo com precisão quantitativa a observação histórica de Hans Christian Oersted (Ramalho et al., 2014, p. 196).

---

### Exemplo 2: Superposição de Campos em Linha de Transmissão Bifásica
Dois condutores metálicos retilíneos, paralelos e muito longos, denominados Fio 1 e Fio 2, encontram-se fixados horizontalmente a uma distância mútua $d = 20 \ \text{cm} = 0{,}20 \ \text{m}$ um do outro em um plano horizontal. Os fios conduzem correntes elétricas de intensidades idênticas $i_1 = i_2 = 15 \ \text{A}$, porém em **sentidos opostos**: a corrente no Fio 1 sai perpendicularmente do plano da página ($\odot$), enquanto a corrente no Fio 2 entra perpendicularmente no plano da página ($\otimes$). Considere o meio como o vácuo.

Determine o vetor campo magnético resultante ($\vec{B}_{\text{res}}$):
a) No ponto médio $M$ situado exatamente no centro do segmento de reta que conecta os dois fios;
b) Em um ponto externo $P$ localizado sobre a mesma reta conectora, a uma distância de $10 \ \text{cm}$ à direita do Fio 2.

#### Resolução Passo a Passo:

**Item a:** Determinação no ponto médio $M$.
A distância de cada fio até o ponto central $M$ vale:
$$r_1 = r_2 = \frac{d}{2} = \frac{0{,}20 \ \text{m}}{2} = 0{,}10 \ \text{m}$$

1. Campo gerado pelo Fio 1 ($\odot$ - saindo da folha):
Pela Regra da Mão Direita (polegar apontando para o observador), as linhas circulam no sentido anti-horário. No ponto $M$ (situado à direita do Fio 1), a tangente à circunferência aponta **verticalmente para cima** ($\uparrow$).
Módulo de $\vec{B}_1$:
$$B_1 = \frac{\mu_0 \cdot i_1}{2\pi \cdot r_1} = \frac{(4\pi \times 10^{-7}) \cdot 15}{2\pi \cdot 0{,}10} = \frac{2 \times 10^{-7} \cdot 15}{0{,}10} = \frac{30 \times 10^{-7}}{10^{-1}} = 3{,}0 \times 10^{-5} \ \text{T}$$

2. Campo gerado pelo Fio 2 ($\otimes$ - entrando na folha):
Pela Regra da Mão Direita (polegar entrando na página), as linhas circulam no sentido horário. No ponto $M$ (situado à esquerda do Fio 2), a tangente à circunferência aponta também **verticalmente para cima** ($\uparrow$).
Módulo de $\vec{B}_2$:
$$B_2 = \frac{\mu_0 \cdot i_2}{2\pi \cdot r_2} = \frac{(4\pi \times 10^{-7}) \cdot 15}{2\pi \cdot 0{,}10} = 3{,}0 \times 10^{-5} \ \text{T}$$

3. Campo resultante em $M$:
Como os vetores $\vec{B}_1$ e $\vec{B}_2$ têm a mesma direção vertical e o mesmíssimo sentido para cima, somam-se diretamente:
$$B_{\text{res}, M} = B_1 + B_2 = 3{,}0 \times 10^{-5} \ \text{T} + 3{,}0 \times 10^{-5} \ \text{T} = 6{,}0 \times 10^{-5} \ \text{T} = 60 \ \mu\text{T}$$
Sentido resultante: Vertical para cima.

**Item b:** Determinação no ponto externo $P$ à direita do Fio 2.
Distâncias geométricas até o ponto $P$:
- Distância até o Fio 2: $r_2' = 0{,}10 \ \text{m}$;
- Distância até o Fio 1: $r_1' = d + 0{,}10 \ \text{m} = 0{,}20 \ \text{m} + 0{,}10 \ \text{m} = 0{,}30 \ \text{m}$.

1. Campo gerado pelo Fio 2 em $P$:
Como $P$ está à direita do Fio 2 (sentido horário das linhas), a tangente aponta **verticalmente para baixo** ($\downarrow$).
$$B_2' = \frac{\mu_0 \cdot i_2}{2\pi \cdot r_2'} = \frac{2 \times 10^{-7} \cdot 15}{0{,}10} = 3{,}0 \times 10^{-5} \ \text{T}$$

2. Campo gerado pelo Fio 1 em $P$:
Como $P$ está à direita do Fio 1 (sentido anti-horário das linhas), a tangente aponta **verticalmente para cima** ($\uparrow$).
$$B_1' = \frac{\mu_0 \cdot i_1}{2\pi \cdot r_1'} = \frac{2 \times 10^{-7} \cdot 15}{0{,}30} = \frac{30 \times 10^{-7}}{0{,}30} = 1{,}0 \times 10^{-5} \ \text{T}$$

3. Campo resultante em $P$:
Os vetores possuem sentidos opostos. Subtraindo o menor do maior:
$$B_{\text{res}, P} = B_2' - B_1' = 3{,}0 \times 10^{-5} \ \text{T} - 1{,}0 \times 10^{-5} \ \text{T} = 2{,}0 \times 10^{-5} \ \text{T} = 20 \ \mu\text{T}$$
Sentido resultante: Vertical para baixo (prevalece o campo do Fio 2 devido à maior proximidade geométrica) (Halliday et al., 2016, p. 228).

---

### Exemplo 3: Anulação e Ortogonalidade em Espiras Circulares Concêntricas
Considere dois arranjos envolvendo espiras circulares delgadas e concêntricas com centro comum no ponto $O$:

**Caso A (Espiras Coplanares):** Duas espiras circulares planas concêntricas, dispostas no mesmo plano horizontal, possuem raios $R_1 = 4\pi \ \text{cm} = 0{,}04\pi \ \text{m}$ e $R_2 = 12\pi \ \text{cm} = 0{,}12\pi \ \text{m}$. A espira interna 1 conduz uma corrente $i_1 = 3{,}0 \ \text{A}$ no sentido horário. Determine a intensidade e o sentido da corrente $i_2$ que deve percorrer a espira externa 2 para que o campo magnético resultante no centro comum $O$ seja rigorosamente nulo ($\vec{B}_{\text{res}} = \vec{0}$).

#### Resolução do Caso A:
Para que $\vec{B}_{\text{res}} = \vec{B}_1 + \vec{B}_2 = \vec{0}$, os vetores devem possuir a mesma direção, sentidos estritamente opostos e módulos exatamente iguais:
$$B_2 = B_1$$

Como a corrente $i_1$ gira no sentido horário, pela Regra da Mão Direita ela gera no centro um campo $\vec{B}_1$ perpendicular ao plano entrando na página ($\otimes$). Para cancelá-lo, o campo $\vec{B}_2$ gerado pela espira 2 deve apontar saindo da página ($\odot$), o que exige que a corrente $i_2$ circule no **sentido anti-horário**.

Igualando as expressões algébricas dos módulos:
$$\frac{\mu_0 \cdot i_2}{2 R_2} = \frac{\mu_0 \cdot i_1}{2 R_1}$$

Cancelando as constantes $\mu_0$ e o fator $2$:
$$\frac{i_2}{R_2} = \frac{i_1}{R_1} \implies i_2 = i_1 \cdot \left(\frac{R_2}{R_1}\right)$$

Substituindo os valores numéricos dos raios:
$$i_2 = 3{,}0 \ \text{A} \cdot \left(\frac{0{,}12\pi \ \text{m}}{0{,}04\pi \ \text{m}}\right) = 3{,}0 \ \text{A} \cdot 3 = 9{,}0 \ \text{A}$$

Portanto, a espira externa deve conduzir uma corrente de $9{,}0 \ \text{A}$ no sentido anti-horário.

---

**Caso B (Espiras Ortogonais / Perpendiculares):** Duas espiras circulares delgadas idênticas de raio comum $R = 10 \ \text{cm} = 0{,}10 \ \text{m}$ possuem o mesmo centro $O$, porém seus planos são perpendiculares entre si ($90^\circ$). A espira 1 está contida no plano horizontal $xy$ e conduz corrente $i_1 = 6{,}0 \ \text{A}$. A espira 2 está contida no plano vertical $yz$ e conduz corrente $i_2 = 8{,}0 \ \text{A}$. Calcule o módulo do campo magnético resultante no centro comum $O$.

#### Resolução do Caso B:
1. Módulo do campo gerado pela espira horizontal 1:
O vetor $\vec{B}_1$ é perpendicular ao plano da espira 1, portanto aponta ao longo do eixo vertical $z$.
$$B_1 = \frac{\mu_0 \cdot i_1}{2 R} = \frac{(4\pi \times 10^{-7} \ \text{T}\cdot\text{m}/\text{A}) \cdot (6{,}0 \ \text{A})}{2 \cdot (0{,}10 \ \text{m})} = \frac{24\pi \times 10^{-7}}{0{,}20} = 120\pi \times 10^{-7} \ \text{T} = 1{,}2\pi \times 10^{-5} \ \text{T}$$

2. Módulo do campo gerado pela espira vertical 2:
O vetor $\vec{B}_2$ é perpendicular ao plano da espira 2, portanto aponta horizontalmente ao longo do eixo perpendicular $x$.
$$B_2 = \frac{\mu_0 \cdot i_2}{2 R} = \frac{(4\pi \times 10^{-7} \ \text{T}\cdot\text{m}/\text{A}) \cdot (8{,}0 \ \text{A})}{2 \cdot (0{,}10 \ \text{m})} = \frac{32\pi \times 10^{-7}}{0{,}20} = 160\pi \times 10^{-7} \ \text{T} = 1{,}6\pi \times 10^{-5} \ \text{T}$$

3. Composição vetorial ortogonal:
Como os planos das duas espiras formam $90^\circ$, os vetores indução $\vec{B}_1$ e $\vec{B}_2$ são mutuamente ortogonais ($\vec{B}_1 \perp \vec{B}_2$). Aplicando o Teorema de Pitágoras vetorial:
$$B_{\text{res}} = \sqrt{B_1^2 + B_2^2} = \sqrt{(1{,}2\pi \times 10^{-5})^2 + (1{,}6\pi \times 10^{-5})^2}$$
$$B_{\text{res}} = \pi \times 10^{-5} \cdot \sqrt{1{,}2^2 + 1{,}6^2} = \pi \times 10^{-5} \cdot \sqrt{1{,}44 + 2{,}56} = \pi \times 10^{-5} \cdot \sqrt{4{,}0} = 2{,}0\pi \times 10^{-5} \ \text{T}$$

Aproximando $\pi \approx 3{,}1416$:
$$B_{\text{res}} \approx 2{,}0 \cdot 3{,}1416 \times 10^{-5} \ \text{T} \approx 6{,}28 \times 10^{-5} \ \text{T} = 62{,}8 \ \mu\text{T}$$

Esse arranjo de espiras perpendiculares é a base física do magnetômetro triaxial utilizado em sistemas de navegação inercial aeroespacial e bússolas digitais de smartphones (Tipler; Mosca, 2019, p. 820).

---

### Exemplo 4: Dimensionamento de Solenoide Industrial e Eletroímã
Um laboratório de física aplicada projeta um solenoide longo com comprimento longitudinal $L = 50 \ \text{cm} = 0{,}50 \ \text{m}$ e diâmetro interno $D = 4{,}0 \ \text{cm}$ ($R = 0{,}020 \ \text{m}$). O enrolamento é constituído por $N = 2.500$ espiras justapostas de fio de cobre esmaltado, operando sob uma corrente contínua estável de intensidade $i = 4{,}0 \ \text{A}$.

Considere $\mu_0 = 4\pi \times 10^{-7} \ \text{T}\cdot\text{m}/\text{A} \approx 1{,}26 \times 10^{-6} \ \text{T}\cdot\text{m}/\text{A}$.

Determine:
a) A densidade linear de espiras $n$ do solenoide em espiras por metro;
b) A intensidade do campo magnético uniforme $B_0$ em seu interior quando preenchido apenas com ar/vácuo;
c) A intensidade do campo magnético resultante $B_{\text{ferro}}$ se o interior do solenoide for completamente preenchido por um cilindro de ferro-silício macio com permeabilidade magnética relativa $\mu_r = 1.800$ (admitindo operação na região linear antes da saturação magnética).

#### Resolução Passo a Passo:

**Item a:** Densidade linear de espiras ($n$).
$$n = \frac{N}{L} = \frac{2.500 \ \text{espiras}}{0{,}50 \ \text{m}} = 5.000 \ \frac{\text{espiras}}{\text{m}} = 5{,}0 \times 10^3 \ \text{m}^{-1}$$

**Item b:** Intensidade do campo magnético no vácuo ($B_0$).
Aplicando a equação do solenoide ideal:
$$B_0 = \mu_0 \cdot n \cdot i = \mu_0 \cdot \left(\frac{N}{L}\right) \cdot i$$
$$B_0 = (4\pi \times 10^{-7} \ \text{T}\cdot\text{m}/\text{A}) \cdot (5.000 \ \text{m}^{-1}) \cdot (4{,}0 \ \text{A})$$
$$B_0 = 4\pi \times 10^{-7} \cdot 20.000 = 4\pi \times 10^{-7} \cdot 2{,}0 \times 10^4 = 8\pi \times 10^{-3} \ \text{T}$$

Substituindo a aproximação de $\pi \approx 3{,}1416$:
$$B_0 \approx 8 \cdot 3{,}1416 \times 10^{-3} \ \text{T} \approx 2{,}51 \times 10^{-2} \ \text{T} = 25{,}1 \ \text{mT}$$

Note que o raio do solenoide ($R = 0{,}020 \ \text{m}$) não entrou no cálculo do campo magnético interno, pois o comprimento $L = 0{,}50 \ \text{m}$ é mais de $10$ vezes superior ao diâmetro, assegurando excelente uniformidade do campo interno.

**Item c:** Campo magnético amplificado com núcleo ferromagnético.
Com a inserção do núcleo de ferro-silício, a permeabilidade do meio passa a ser $\mu = \mu_r \cdot \mu_0$:
$$B_{\text{ferro}} = \mu_r \cdot B_0 = 1.800 \cdot (2{,}51 \times 10^{-2} \ \text{T})$$
$$B_{\text{ferro}} = 1.800 \cdot 0{,}02513 \ \text{T} \approx 45{,}2 \ \text{T}$$

*Discussão Física Importante sobre Saturação Magnética:*
Teoricamente, a multiplicação linear direta indicaria um campo de mais de $45 \ \text{T}$. Contudo, na engenharia dos materiais reais, os núcleos ferromagnéticos apresentam um limite físico intrínseco conhecido como **saturação magnética**, que ocorre quando todos os domínios de Weiss já se encontram $100\%$ alinhados com o campo externo. Para o ferro macio e ligas de aço-silício, esse teto de saturação magnética ocorre tipicamente em torno de $1{,}8 \ \text{T}$ a $2{,}2 \ \text{T}$. Portanto, na prática operacional, o campo crescerá vertiginosamente até atingir o limite de saturação de aproximadamente $2{,}0 \ \text{T}$, demonstrando como o núcleo transforma uma bobina comum em um poderoso eletroímã capaz de sustentar toneladas de carga em guindastes de pátios siderúrgicos (Sears et al., 2016, p. 216).

---

## Erros Comuns

| Padrão de Erro | Explicação Conceitual do Equívoco | Raciocínio Corretivo e Regra Prática |
| :--- | :--- | :--- |
| **Confundir as fórmulas do Fio Retilíneo e da Espira Circular** | O estudante frequentemente inclui o termo $\pi$ no denominador da espira ($B = \frac{\mu_0 i}{2\pi R}$) ou omite o $\pi$ na fórmula do fio ($B = \frac{\mu_0 i}{2 r}$). | **Regra Mnemônica:** O fio retilíneo gera linhas de campo que são círculos de perímetro $2\pi r$, logo **tem $\pi$** na fórmula: $B = \frac{\mu_0 i}{2\pi r}$. A espira já é um círculo em si mesma e todo o anel está à distância fixa $R$ do centro; sua fórmula no centro **não tem $\pi$**: $B = \frac{\mu_0 i}{2 R}$. |
| **Uso da mão esquerda na Regra da Mão Direita** | Estudantes canhotos ou desatentos usam instintivamente a mão esquerda, invertendo completamente o sentido dos vetores de campo calculados. | **A regra física é exclusivamente destra.** Force-se conscientemente a usar a mão direita: polegar no sentido da corrente $i$, quatro dedos curvados indicando a circulação do campo magnético $\vec{B}$. A mão esquerda é reservada para regras mnemônicas de força magnética (Regra de Fleming). |
| **Achar que o campo do solenoide ideal depende do raio transversal ($R$)** | Supor intuitivamente que bobinas mais largas produzem campos magnéticos internos mais fracos ou mais dispersos. | No solenoide ideal ($L \gg R$), o campo interno depende única e exclusivamente de $\mu$, da corrente $i$ e da densidade linear de espiras $n = N/L$. O raio $R$ não afeta o módulo do campo interno uniforme ($B = \mu n i$). |
| **Soma puramente escalar de campos magnéticos** | Calcular os módulos $B_1$ e $B_2$ de dois condutores em um ponto e somá-los diretamente como números ordinários ($B_{\text{res}} = B_1 + B_2$), ignorando orientações espaciais. | O campo magnético é uma **grandeza vetorial**. Se os vetores tiverem sentidos opostos, subtraem-se ($B_1 - B_2$); se forem perpendiculares, aplica-se o Teorema de Pitágoras ($\sqrt{B_1^2 + B_2^2}$); somente quando forem estritamente paralelos e no mesmo sentido é que seus módulos se somam. |
| **Confundir número total de espiras ($N$) com densidade de espiras ($n$)** | Substituir o número absoluto de voltas do enrolamento $N$ diretamente na fórmula $B = \mu_0 n i$, ignorando o comprimento $L$ do dispositivo. | A densidade linear $n$ é calculada por $n = N / L$ (medida em espiras por metro). Um solenoide de $1.000$ espiras com $2 \ \text{m}$ possui $n = 500 \ \text{m}^{-1}$, enquanto um de $1.000$ espiras com $0{,}5 \ \text{m}$ possui $n = 2.000 \ \text{m}^{-1}$ e gera um campo quatro vezes mais intenso para a mesma corrente. |
| **Supor que o fio com corrente atrai cargas estáticas por força elétrica** | Acreditar que, por conduzir corrente, o fio adquire carga elétrica líquida superficial e atrai eletrostaticamente corpos leves próximos. | Um condutor metálico percorrido por corrente é **eletricamente neutro**: o número de prótons nos núcleos atômicos fixos iguala exatamente a soma de todos os elétrons livres e presos. O fio cria exclusivamente campo magnético, que interage apenas com ímãs e cargas em movimento, sem atrair cargas elétricas estáticas. |

*(Nota de Integração: Usado pelo Mob.me para corrigir proativamente e pelo SPA para gerar alternativas incorretas nos quizzes futuros)*

---

## Conexões Interdisciplinares

### 1. Engenharia Elétrica e Mecatrônica: Atuadores, Relés e Eletroímãs Industriais
A conversão controlada de energia elétrica em trabalho mecânico através do campo magnético gerado por correntes é um dos pilares da automação industrial moderna. O **relé eletromecânico** é um exemplo clássico dessa interdisciplinaridade entre física e engenharia: uma pequena corrente elétrica de comando (de poucos miliampères, oriunda de microcontroladores como placas Arduino ou computadores de bordo automotivos) percorre um pequeno solenoide dotado de núcleo ferromagnético. O campo magnético intenso gerado no interior do solenoide atrai uma armadura metálica articulada conectada a uma mola de retorno, fechando contatos elétricos mecânicos robustos capazes de manobrar correntes de centenas de ampères em motores de indução, bombas hidráulicas ou no sistema de ignição de automóveis.

Em guindastes portuários e esteiras de reciclagem, eletroímãs circulares gigantescos suspendem blocos de sucata ferrosa de até 20 toneladas. A vantagem sobre os ímãs permanentes é a controlabilidade: ao se interromper a corrente elétrica no enrolamento do solenoide, o campo magnético cessa quase instantaneamente, liberando a carga no local desejado sem a necessidade de aplicação de força mecânica de desengate (Ramalho et al., 2014, p. 199).

### 2. Medicina e Biotecnologia: Imagem por Ressonância Magnética (MRI)
Na medicina diagnóstica moderna, a Imagem por Ressonância Magnética (IRM ou MRI) constitui o padrão de excelência para a visualização não invasiva e de altíssima resolução anatômica de tecidos moles corporais, como cérebro, medula espinhal, ligamentos articulares e miocárdio.

O componente central de um equipamento hospitalar de MRI é um imenso solenoide de bobinas supercondutoras cilíndricas. Para gerar campos magnéticos extremamente intensos e rigorosamente homogêneos (geralmente entre $1{,}5 \ \text{T}$ e $3{,}0 \ \text{T}$, o que equivale a aproximadamente $30.000$ a $60.000$ vezes a intensidade do campo magnético da Terra), os condutores metálicos de nióbio-titânio do solenoide são imersos em hélio líquido a temperaturas criogênicas próximas do zero absoluto ($-269 \ ^\circ\text{C}$ ou $4{,}2 \ \text{K}$). Nessa temperatura, a resistência elétrica dos enrolamentos cai rigorosamente para zero (supercondutividade pura), permitindo a circulação perpétua de correntes elétricas de centenas de ampères sem qualquer perda de energia térmica por Efeito Joule.

Esse campo magnético solenoideano uniforme alinha os momentos magnéticos intrínsecos (spins nucleares) dos prótons dos átomos de hidrogênio presentes na água e nos lipídios do corpo do paciente. Em seguida, pulsos de radiofrequência desalinham temporariamente esses prótons. Ao retornarem ao seu estado de equilíbrio magnético (processo de relaxamento tecidual), os prótons emitem sinais de radiofrequência específicos, processados por computadores hospitalares para reconstruir imagens tomográficas com riqueza milimétrica de detalhes (Tipler; Mosca, 2019, p. 825).

### 3. Geofísica e Ciências Planetárias: A Geodinamo e o Escudo Protetor Terrestre
Em consonância com as competências da BNCC (Brasil, 2018, p. 558), o estudo do campo magnético gerado por correntes permite aos estudantes compreender a origem e a sustentação do campo geomagnético da Terra. A hipótese científica mais robusta para explicar o magnetismo terrestre é o **Efeito Dínamo Auto-Sustentado**: no núcleo externo da Terra, situado entre $2.900 \ \text{km}$ e $5.100 \ \text{km}$ de profundidade, massas gigantescas de ligas líquidas de ferro e níquel fundidos encontram-se em permanente convecção térmica acoplada à força inercial de Coriolis gerada pela rotação planetária.

O movimento helicoidal desse fluido condutor superaquecido gera correntes elétricas colossais contínuas em escala planetária. Exatamente como previsto pela teoria do solenoide e das espiras, essas correntes de convecção em espiral geram um imenso campo magnético dipolar que emerge no hemisfério sul e penetra no hemisfério norte. Esse campo magnético envolve a Terra formando a **magnetosfera**, que funciona como um escudo blindado essencial à preservação da vida na superfície, defletindo as partículas eletricamente carregadas de alta energia do vento solar (prótons e elétrons emitidos pelo Sol) e gerando o espetáculo luminoso das auroras boreais e austrais nas altas latitudes polares.

### 4. Tecnologia da Informação: Armazenamento Magnético e Sensores de Efeito Hall
Na ciência da computação e na indústria microeletrônica, a manipulação de campos magnéticos gerados em microespiras permitiu a criação dos discos rígidos de alta capacidade (HDDs). O cabeçote de gravação de um disco rígido moderno é constituído por uma bobina indutiva microscópica construída com técnicas de litografia de semicondutores. Quando um pulso elétrico digital correspondente a um bit '1' ou '0' atravessa a microbobina, ela gera um campo magnético instantâneo em sua fenda polar que magnetiza uma região microscópica de poucos nanômetros na superfície do disco revestida de cobalto-platina, orientando os domínios magnéticos permanentemente.

Além disso, em sistemas automotivos de freios antitravamento (ABS) e em motores elétricos sem escovas (*brushless*), pequenos sensores baseados no Efeito Hall detectam a passagem de correntes e campos magnéticos com resposta em nanossegundos, controlando a frenagem e a sincronia de rotação veicular sem nenhum desgaste mecânico por atrito.

---

## Resumo para Revisão

- **Origem Eletrodinâmica:** Cargas elétricas em repouso criam apenas campo elétrico; cargas em movimento ordenado (corrente elétrica $i$) geram no espaço circunvizinho um campo magnético $\vec{B}$. O condutor permanece eletricamente neutro no plano macroscópico.
- **Unidade no SI:** O campo magnético é medido em teslas ($\text{T} = \text{N}/(\text{A}\cdot\text{m})$). Na escala de campos brandos, $1 \ \text{T} = 10^4 \ \text{gauss}$ ($\text{G}$).
- **Permeabilidade do Meio ($\mu$):** No vácuo, $\mu_0 = 4\pi \times 10^{-7} \ \text{T}\cdot\text{m}/\text{A}$. Materiais ferromagnéticos (ferro, níquel, ligas de aço) possuem $\mu_r \gg 1$ ($10^2$ a $10^5$), multiplicando a intensidade do campo e permitindo a construção de eletroímãs potentes.
- **Convenção Gráfica Tridimensional:** Símbolo $\odot$ indica vetor saindo perpendicularmente da página (apontando para o observador); símbolo $\otimes$ indica vetor entrando perpendicularmente na página (afastando-se do observador).
- **Fio Retilíneo Longo:**
  - Linhas de indução são circunferências concêntricas perpendiculares ao eixo do fio;
  - Sentido de circulação dado pela **Regra da Mão Direita** (polegar na corrente $i$, quatro dedos flexionados indicam a circulação de $\vec{B}$);
  - Expressão matemática: $B = \frac{\mu_0 \cdot i}{2\pi \cdot r}$;
  - Decai com o inverso da distância radial $r$.
- **Espira Circular Plana de Raio $R$:**
  - Linhas circulam pela borda; no centro da espira, a linha de campo é retilínea e perpendicular ao plano da espira;
  - Sentido no centro dado pelo polegar estendido enquanto os dedos acompanham a rotação da corrente;
  - Polaridade: Corrente anti-horária $\to$ Face Norte (linhas saem); Corrente horária $\to$ Face Sul (linhas entram);
  - Expressão no centro da espira: $B = \frac{\mu_0 \cdot i}{2 R}$ (sem $\pi$ no denominador!);
  - Bobina chata com $N$ espiras compactas: $B = \frac{\mu_0 \cdot N \cdot i}{2 R}$.
- **Solenoide Ideal ($L \gg R$):**
  - Campo externo praticamente nulo ($B_{\text{ext}} \approx 0$);
  - Campo interno **uniforme** (linhas retas paralelas e equidistantes ao longo de todo o comprimento interno);
  - Densidade linear de espiras: $n = \frac{N}{L}$ ($\text{espiras}/\text{m}$);
  - Expressão no interior do solenoide: $B = \mu_0 \cdot n \cdot i = \mu_0 \cdot \left(\frac{N}{L}\right) \cdot i$;
  - **Independência Dimensional:** O campo magnético interno uniforme não depende do raio $R$ nem da área da seção reta do solenoide.
- **Superposição Vetorial:** Quando múltiplos condutores estão presentes, $\vec{B}_{\text{res}} = \sum \vec{B}_k$. Vetores com direções coincidentes e mesmo sentido somam-se; sentidos opostos subtraem-se; direções perpendiculares compõem-se pelo Teorema de Pitágoras ($\sqrt{B_1^2 + B_2^2}$).
- [Link relativo para o próximo tópico/capítulo do escopo: Força Magnética sobre Cargas e Condutores](fis3-c13-obj3-forca-magnetica.md)

*(Nota de Integração: Usado para respostas curtas e futuras sessões de revisão no app)*

---

## Referências

- ALVARENGA, Beatriz; MÁXIMO, Antônio. **Física: Volume 3 - Eletromagnetismo e Física Moderna**. 2. ed. São Paulo: Scipione, 2018.
- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular**: Educação é a Base. Brasília: MEC/SEB, 2018.
- HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. **Fundamentos de Física**: Eletromagnetismo. 10. ed. Rio de Janeiro: LTC, 2016. v. 3.
- RAMALHO JÚNIOR, Francisco; FERRARO, Nicolau Gilberto; TOLEDO, Paulo Antônio de. **Os Fundamentos da Física: Eletricidade e Física Moderna**. 11. ed. São Paulo: Moderna, 2014. v. 3.
- SEARS, Francis Weston; ZEMANSKY, Mark Waldo; YOUNG, Hugh D.; FREEDMAN, Roger A. **Física III**: Eletromagnetismo. 14. ed. São Paulo: Pearson Education do Brasil, 2016.
- TIPLER, Paul A.; MOSCA, Gene. **Física para Cientistas e Engenheiros**: Eletricidade e Magnetismo, Óptica. 6. ed. Rio de Janeiro: LTC, 2019. v. 2.

---

> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`fis3-c13-obj2-campo-magnetico-correntes-exercicios.md`) utilizando a skill **Exercise Creator**.

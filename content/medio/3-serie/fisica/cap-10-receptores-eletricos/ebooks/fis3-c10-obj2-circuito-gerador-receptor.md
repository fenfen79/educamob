---
série: "3ª Série - Ensino Médio"
disciplina: "Física"
unidade_temática: "Eletromagnetismo"
objeto_de_conhecimento: "Circuito Gerador-Receptor-Resistor e Conservação da Energia"
habilidades: "EM13CNT103, EM13CNT106, EM13CNT308"
pré-requisitos: "Geradores Elétricos Reais, Força Eletromotriz, Receptores Elétricos, Força Contra-eletromotriz, Resistores e Lei de Ohm-Pouillet Simples"
nível_dificuldade: "Intermediário"
tempo_estimado_de_leitura: "35 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Circuito Gerador-Receptor-Resistor", "Lei de Pouillet Generalizada", "Força Contra-eletromotriz", "Conservação da Energia", "Balanço de Potências", "Rendimento Elétrico"]
fonte_bibliografica: "BNCC (MEC, 2018); Alvarenga e Máximo (2018); Halliday, Resnick e Walker (2016); Sears, Zemansky, Young e Freedman (2016); Tipler e Mosca (2009); Nussenzveig (2014)"
---

# Circuito Gerador-Receptor-Resistor e Conservação da Energia

## Conceitos

### 1.1 Introdução e Princípio da Conservação da Energia em Circuitos Fechados

A Eletrodinâmica clássica encontra sua mais sólida fundamentação no Princípio da Conservação da Energia. Em qualquer sistema físico isolado, a quantidade total de energia permanece invariante ao longo do tempo, podendo apenas transformar-se entre diferentes modalidades qualitativas (Nussenzveig, 2014, p. 95). Quando aplicamos esse postulado a uma malha condutora fechada percorrida por corrente elétrica estacionária, estabelecemos que toda a potência química, mecânica ou de outra natureza suprida pelos elementos ativos deve ser rigorosamente contabilizada como potência útil absorvida por outros dispositivos ou como energia térmica dissipada no meio circundante por efeito Joule (Alvarenga; Máximo, 2018, p. 348).

Em circuitos elétricos de corrente contínua (CC), a interação entre diferentes dispositivos conectados em série — nomeadamente geradores, receptores e resistores — ilustra perfeitamente essa dinâmica de trocas energéticas. Longe de ser um mero arranjo abstrato de equações, o circuito fechado constitui uma cadeia de conversões termodinâmicas contínuas (Sears et al., 2016, p. 140). A Base Nacional Comum Curricular (BNCC) enfatiza a importância de compreender tais transformações sob a ótica da conservação de energia e de analisar a eficiência e os impactos dos sistemas elétricos tecnológicos presentes no cotidiano (Brasil, 2018, p. 556).

Para modelar matematicamente esses circuitos sem recorrer a artifícios puramente empíricos, é fundamental examinar as propriedades intrínsecas de cada um dos três elementos fundamentais que compõem o circuito clássico: o gerador elétrico real, o receptor elétrico real e o resistor passivo.

---

### 1.2 Os Elementos do Circuito: Gerador, Receptor e Resistor

Cada dispositivo inserido em uma malha elétrica comporta-se de maneira singular quanto à direção e à natureza das transformações energéticas que opera entre as cargas que o atravessam (Tipler; Mosca, 2009, p. 810).

#### 1.2.1 O Gerador Elétrico Real

O gerador elétrico é um dispositivo ativo cuja função primária é converter energia não elétrica (química em pilhas e baterias, mecânica em dínamos e alternadores, ou luminosa em células fotovoltaicas) em energia potencial elétrica entregue aos portadores de carga (Halliday; Resnick; Walker, 2016, p. 182).

Dentro de um gerador real, forças de natureza não eletrostática (frequentemente designadas como campos não eletrostáticos de origem química ou magnética) realizam trabalho sobre os elétrons, forçando-os a mover-se do polo de maior potencial para o de menor potencial no interior da fonte. Em termos de corrente convencional ($i$), isso equivale a dizer que a corrente flui do terminal negativo ($-$) para o terminal positivo ($+$) no interior do gerador:

- **Força Eletromotriz ($E$):** Representa o trabalho realizado por unidade de carga pelas forças não eletrostáticas. É a máxima diferença de potencial que o gerador pode fornecer aos seus terminais em circuito aberto ($i = 0$), sendo expressa em volts ($\text{V}$).
- **Resistência Interna ($r$):** Corresponde à oposição ôhmica oferecida pelos materiais constitutivos da fonte (eletrólitos, eletrodos, bobinados internos), provocando aquecimento interno por efeito Joule.

A equação característica do gerador elétrico expressa a diferença de potencial útil ($U_g$) disponível em seus terminais externos em função da corrente $i$ que dele emerge (Alvarenga; Máximo, 2018, p. 350):

$$U_g = E - r \cdot i$$

Essa relação linear explicita que, à medida que a corrente solicitada ao gerador se eleva, a queda ôhmica interna $r \cdot i$ aumenta, reduzindo a tensão terminal útil entregue ao circuito externo.

#### 1.2.2 O Receptor Elétrico Real

O receptor elétrico é igualmente um dispositivo ativo, porém opera no sentido termodinâmico inverso ao do gerador: ele retira energia potencial elétrica dos portadores de carga e a converte em outra modalidade útil de energia que não seja exclusivamente calor (Sears et al., 2016, p. 142). Exemplos notáveis de receptores incluem:
- **Motores elétricos de corrente contínua:** que convertem energia elétrica em energia mecânica de rotação ou translação;
- **Acumuladores e baterias secundárias durante o processo de recarga:** que convertem energia elétrica em energia potencial química de regeneração eletrolítica;
- **Cubas eletrolíticas industriais:** que aproveitam a corrente elétrica para promover reações químicas de oxirredução não espontâneas (eletrólise).

No interior de um receptor em operação normal, a corrente convencional entra compulsoriamente pelo terminal positivo ($+$) e sai pelo terminal negativo ($-$). Os portadores de carga perdem potencial elétrico ao realizar trabalho contra o campo interno do dispositivo. Seus parâmetros característicos são:

- **Força Contra-eletromotriz ($E'$):** Representa o trabalho útil não térmico extraído do circuito por unidade de carga elétrica transportada, medida em volts ($\text{V}$).
- **Resistência Interna ($r'$):** Representa a resistência ôhmica intrínseca dos enrolamentos de cobre do motor, dos eletrodos ou da solução eletrolítica, responsável por dissipações térmicas inevitáveis por efeito Joule.

A equação característica do receptor elétrico real estabelece que a diferença de potencial aplicada aos seus terminais ($U_r$) deve suprir tanto a força contra-eletromotriz quanto a queda de tensão ôhmica interna (Alvarenga; Máximo, 2018, p. 355):

$$U_r = E' + r' \cdot i$$

Observe que, diferentemente do gerador, a tensão nos terminais do receptor cresce linearmente com a corrente elétrica, pois o dispositivo exige um potencial externo superior a $E'$ para forçar a passagem de corrente através de sua resistência interna $r'$.

#### 1.2.3 O Resistor Passivo

O resistor ôhmico é um componente puramente passivo. Ele não possui fontes internas de força eletromotriz ou contra-eletromotriz ($E = 0$). Sua única função em regime permanente é limitar a corrente elétrica no circuito convertendo integralmente a energia potencial elétrica recebida em energia térmica degradada para o ambiente por meio de colisões entre os elétrons de condução e a rede cristalina do condutor (efeito Joule) (Nussenzveig, 2014, p. 98).

Regido pela Primeira Lei de Ohm, a diferença de potencial nos terminais de um resistor de resistência ôhmica $R$ percorrido por uma corrente $i$ é dada por:

$$U_R = R \cdot i$$

A polaridade da queda de potencial no resistor acompanha o sentido da corrente: o terminal por onde a corrente entra encontra-se em potencial elétrico mais elevado do que o terminal por onde ela sai.

---

### 1.3 Sentido da Corrente Elétrica e Critério de Distinção Dinâmico (Gerador vs. Receptor)

Uma das questões mais cruciais no estudo dos circuitos contendo múltiplos elementos bipolares ativos reside na identificação de qual dispositivo atua efetivamente como gerador e qual opera compulsoriamente como receptor (Halliday; Resnick; Walker, 2016, p. 185).

Considere uma malha fechada simples contendo duas máquinas elétricas de corrente contínua ou fontes químicas com forças nominais $E_1$ e $E_2$, associadas em oposição direta (isto é, com seus terminais homólogos voltados um contra o outro no sentido de circulação). Ambas tentam impor ao circuito correntes em sentidos contrários:
- A fonte $1$ tenta impulsionar corrente convencional saindo de seu terminal positivo;
- A fonte $2$ tenta impulsionar corrente convencional saindo de seu próprio terminal positivo.

Como o circuito possui uma única malha em série, a corrente elétrica deve ter magnitude e sentido únicos em regime estacionário. O critério dinâmico rigoroso que rege esse comportamento é baseado na magnitude relativa das forças eletromotrizes:

1. **Condição de Predominância ($E_1 > E_2$):** A fonte dotada de maior força eletromotriz impõe o sentido da circulação de corrente ao circuito. Assim:
   - A fonte $1$ atua como **gerador**, com $E = E_1$, pois a corrente convencional sai de seu terminal positivo ($+$) e entra pelo negativo ($-$).
   - A fonte $2$ é vencida pela força eletromotriz superior da fonte $1$ e é forçada a receber corrente entrando por seu terminal positivo ($+$) e saindo pelo negativo ($-$). Portanto, a fonte $2$ funciona compulsoriamente como **receptor**, com força contra-eletromotriz $E' = E_2$.
2. **Condição de Equilíbrio Eletrostático ($E_1 = E_2$):** As tendências propulsoras se cancelam exatamente. A diferença de potencial resultante é nula e a intensidade de corrente elétrica no circuito é zero ($i = 0$), não havendo transferências energéticas contínuas na malha.

Portanto, o papel desempenhado por um dispositivo com força eletromotriz/contra-eletromotriz não é uma etiqueta construtiva estática, mas depende inteiramente do sentido da corrente que o percorre no circuito em que se encontra acoplado (Tipler; Mosca, 2009, p. 813). Uma bateria de automóvel de $12\text{ V}$, por exemplo, atua como gerador ao fornecer corrente para o motor de arranque, mas atua como receptor quando recebe corrente do alternador para ser recarregada.

---

### 1.4 Dedução Formal da Lei de Pouillet Generalizada

O físico francês Claude Pouillet (1790–1868) generalizou os estudos de Georg Ohm para circuitos fechados completos, formulando a relação direta entre a intensidade da corrente, as forças presentes e a resistência total da malha (Alvarenga; Máximo, 2018, p. 358).

Podemos deduzir formalmente a Lei de Pouillet Generalizada através de dois caminhos conceituais rigorosos: o método das variações de potencial elétrico ao longo de uma curva fechada e o método da conservação da energia mecânica e eletrodinâmica.

#### 1.4.1 Dedução pelo Método das Variações de Potencial Elétrico

Considere uma malha fechada constituída por:
- Um gerador de força eletromotriz $E$ e resistência interna $r$;
- Um receptor de força contra-eletromotriz $E'$ e resistência interna $r'$;
- Um resistor de carga externa com resistência ôhmica $R$.

Suponha $E > E'$, de modo que a corrente elétrica $i$ circula no sentido imposto pelo gerador. Escolhemos um ponto arbitrário de referência $A$ imediatamente antes do polo negativo do gerador e percorremos a malha no sentido horário da corrente, registrando as variações de potencial elétrico até retornar ao ponto inicial $A$:

1. Ao atravessar a fonte interna do gerador do terminal negativo para o positivo, o potencial sofre uma elevação de $+E$.
2. Ao atravessar a resistência interna $r$ do gerador no sentido da corrente, há uma queda de potencial ôhmica de $-r \cdot i$.
3. Ao percorrer os fios condutores e atravessar o resistor externo $R$ no sentido da corrente, há uma queda de potencial de $-R \cdot i$.
4. Ao penetrar no receptor pelo terminal positivo e sair pelo terminal negativo contra a força contra-eletromotriz, há uma diminuição de potencial de $-E'$.
5. Ao atravessar a resistência interna $r'$ do receptor no sentido da corrente, há uma queda de potencial ôhmica de $-r' \cdot i$.
6. Retorna-se ao ponto de partida com potencial $V_A$.

Pelo princípio da conservação da energia em um campo eletrostático ou estacionário, a variação total de potencial em um caminho fechado é identicamente nula:

$$V_A + E - r \cdot i - R \cdot i - E' - r' \cdot i = V_A$$

Subtraindo $V_A$ de ambos os membros da igualdade:

$$E - E' - (R + r + r') \cdot i = 0$$

Isolando o termo que contém a corrente elétrica:

$$(R + r + r') \cdot i = E - E'$$

Donde obtemos a expressão da Lei de Pouillet para uma malha simples com gerador, receptor e resistor:

$$i = \frac{E - E'}{R + r + r'}$$

#### 1.4.2 Generalização para Múltiplos Dispositivos

Se o circuito em série contiver múltiplos geradores associados ($E_1, E_2, \dots$), múltiplos receptores ($E'_1, E'_2, \dots$) e diversas resistências ôhmicas distribuídas ($R_1, R_2, \dots$), a soma algébrica das forças propulsoras e das forças contrapostas determina a corrente de malha (Sears et al., 2016, p. 144):

$$i = \frac{\sum E - \sum E'}{\sum R_{\text{externos}} + \sum r_{\text{geradores}} + \sum r'_{\text{receptores}}}$$

Essa equação condensa a **Lei de Pouillet Generalizada**: a intensidade de corrente em um circuito de malha única é diretamente proporcional à força eletromotriz resultante líquida ($\sum E - \sum E'$) e inversamente proporcional à resistência elétrica total equivalente da malha ($\sum R_{\text{total}}$).

Para que exista corrente elétrica no sentido assumido, a condição física mandatória é que o somatório das forças eletromotrizes supere o somatório das forças contra-eletromotrizes:

$$\sum E > \sum E'$$

Se $\sum E < \sum E'$, a corrente fluirá no sentido oposto ao originalmente postulado, invertendo-se automaticamente as funções dos elementos ativos do circuito.

---

### 1.5 Balanço Energético e Análise de Potências no Circuito Completo

A Lei de Pouillet pode ser deduzida alternativamente e compreendida em sua plenitude física por meio da análise rigorosa da potência elétrica desenvolvida no circuito fechado (Halliday; Resnick; Walker, 2016, p. 186; Nussenzveig, 2014, p. 101).

Multipliquemos a equação de balanço de tensões ($E = E' + (R + r + r') \cdot i$) pela intensidade de corrente $i$:

$$E \cdot i = E' \cdot i + r \cdot i^2 + r' \cdot i^2 + R \cdot i^2$$

Cada termo dessa equação possui dimensão física de potência (energia por unidade de tempo, expressa em watts no Sistema Internacional de Unidades, $\text{W} = \text{J/s}$) e traduz um processo físico específico:

#### 1.5.1 Potência do Gerador

1. **Potência Total Gerada ($P_{t,\text{ger}}$):**
   $$P_{t,\text{ger}} = E \cdot i$$
   É a taxa temporal com que a fonte primária converte energia não elétrica (química, mecânica) em energia elétrica. Representa toda a energia injetada no circuito a cada segundo.
2. **Potência Dissipada Interna no Gerador ($P_{d,\text{ger}}$):**
   $$P_{d,\text{ger}} = r \cdot i^2$$
   É a fração de potência que é degradada irreversivelmente em calor dentro do próprio gerador devido ao atrito de condução iônico ou eletrônico em sua resistência interna $r$.
3. **Potência Útil Fornecida pelo Gerador ($P_{u,\text{ger}}$):**
   $$P_{u,\text{ger}} = U_g \cdot i = (E - r \cdot i) \cdot i = E \cdot i - r \cdot i^2$$
   É a potência elétrica líquida que efetivamente sai dos terminais do gerador e é entregue ao restante do circuito externo.

#### 1.5.2 Potência do Receptor

1. **Potência Total Absorvida pelo Receptor ($P_{t,\text{rec}}$):**
   $$P_{t,\text{rec}} = U_r \cdot i = (E' + r' \cdot i) \cdot i = E' \cdot i + r' \cdot i^2$$
   É a taxa de energia elétrica total que adentra os terminais do receptor a cada segundo.
2. **Potência Útil Aproveitada pelo Receptor ($P_{u,\text{rec}}$):**
   $$P_{u,\text{rec}} = E' \cdot i$$
   É a taxa com que a energia elétrica é efetivamente convertida em trabalho mecânico no eixo de um motor ou em energia química acumulada nos eletrodos de uma bateria em recarga. É o objetivo primordial do dispositivo receptor.
3. **Potência Dissipada Interna no Receptor ($P_{d,\text{rec}}$):**
   $$P_{d,\text{rec}} = r' \cdot i^2$$
   É a potência elétrica perdida sob forma de aquecimento por efeito Joule nas bobinas ou no eletrólito do receptor, aquecendo o motor ou a bateria durante seu funcionamento.

#### 1.5.3 Potência Dissipada no Resistor Externo

$$P_{d,R} = R \cdot i^2 = U_R \cdot i$$
Representa a taxa de conversão puramente térmica de energia elétrica no meio condutor externo.

#### 1.5.4 Equação Fundamental do Balanço Global de Potências

Reagrupando os termos, obtemos a formulação clássica da Conservação da Energia em circuitos fechados:

$$\sum P_{\text{total gerada}} = \sum P_{\text{útil aproveitada}} + \sum P_{\text{dissipada total}}$$

Em que a potência dissipada total na malha é a soma de todas as perdas térmicas por efeito Joule:

$$P_{d,\text{total}} = P_{d,\text{ger}} + P_{d,\text{rec}} + P_{d,R} = (r + r' + R) \cdot i^2$$

Portanto:

$$E \cdot i = E' \cdot i + (r + r' + R) \cdot i^2$$

Essa formulação comprova de forma incontestável que nem um único joule de energia é criado ou destruído: toda a energia fornecida pela força motriz primária do gerador é matematicamente balanceada entre a transformação útil no receptor e a degradação entrópica nas resistências ôhmicas de todo o sistema condutor (Alvarenga; Máximo, 2018, p. 360).

---

### 1.6 Rendimento de Cada Dispositivo e Rendimento Global da Instalação

O conceito de rendimento ($\eta$) traduz a eficiência termodinâmica e eletrodinâmica de um dispositivo, sendo definido de forma geral como a razão adimensional entre a potência útil aproveitada e a potência total envolvida (Sears et al., 2016, p. 146).

#### 1.6.1 Rendimento Elétrico do Gerador ($\eta_g$)

Para o gerador, a potência útil é aquela entregue aos seus terminais ($U_g \cdot i$) e a potência total é aquela gerada a partir da fonte primária ($E \cdot i$):

$$\eta_g = \frac{P_{u,\text{ger}}}{P_{t,\text{ger}}} = \frac{U_g \cdot i}{E \cdot i} = \frac{U_g}{E}$$

Substituindo a equação do gerador ($U_g = E - r \cdot i$):

$$\eta_g = \frac{E - r \cdot i}{E} = 1 - \frac{r \cdot i}{E}$$

O rendimento do gerador diminui à medida que a corrente do circuito aumenta. Em circuito aberto ($i = 0$), $\eta_g = 1$ ($100\%$), mas nenhuma potência útil é entregue; em curto-circuito ($U_g = 0$), $\eta_g = 0$.

#### 1.6.2 Rendimento Elétrico do Receptor ($\eta_r$)

Para o receptor, a potência útil é aquela convertida em trabalho mecânico ou químico ($E' \cdot i$), enquanto a potência total é toda a energia elétrica que adentra seus terminais ($U_r \cdot i$):

$$\eta_r = \frac{P_{u,\text{rec}}}{P_{t,\text{rec}}} = \frac{E' \cdot i}{U_r \cdot i} = \frac{E'}{U_r}$$

Substituindo a equação do receptor ($U_r = E' + r' \cdot i$):

$$\eta_r = \frac{E'}{E' + r' \cdot i}$$

O rendimento do receptor aproxima-se de $100\%$ em correntes infinitesimais ($i \to 0$), nas quais as perdas por efeito Joule na resistência interna tornam-se desprezíveis em relação ao trabalho de contra-eletromotriz. À medida que o receptor opera sob cargas elétricas mais pesadas e a corrente se eleva, as perdas térmicas $r' \cdot i^2$ crescem com o quadrado da corrente, degradando substancialmente o rendimento da máquina elétrica (Tipler; Mosca, 2009, p. 815).

#### 1.6.3 Rendimento Global do Sistema ($\eta_{\text{global}}$)

O rendimento global da instalação circuital quantifica que fração da energia primária originalmente convertida pelo gerador ($E \cdot i$) conseguiu efetivamente ser transformada em trabalho útil pelo receptor ($E' \cdot i$):

$$\eta_{\text{global}} = \frac{P_{u,\text{rec}}}{P_{t,\text{ger}}} = \frac{E' \cdot i}{E \cdot i} = \frac{E'}{E}$$

Essa equação deduzida revela uma elegante propriedade dos circuitos em malha simples: o rendimento global máximo teórico do sistema depende exclusivamente da razão direta entre a força contra-eletromotriz do receptor e a força eletromotriz do gerador! Para que um sistema opere com elevado rendimento global, a força contra-eletromotriz do receptor deve ser o mais próxima possível da força eletromotriz da fonte geradora, o que minimiza a corrente circulante e, consequentemente, minimiza as perdas térmicas por efeito Joule em toda a fiação e nas resistências internas (Halliday; Resnick; Walker, 2016, p. 188).

---

### 1.7 Diagrama de Potenciais ao Longo do Circuito Fechado

Uma ferramenta pedagógica e analítica de alto valor para a visualização dos processos energéticos é o **Diagrama de Potenciais Elétricos** ao longo da malha retificada (Alvarenga; Máximo, 2018, p. 362).

Se imaginarmos o circuito elétrico aberto e esticado ao longo de um eixo horizontal unidimensional de posição $x$ (começando no polo negativo do gerador e percorrendo a malha até retornar a ele), o potencial eletrostático $V(x)$ apresenta um perfil característico em "montanha-russa energética":

```
Potencial V
   ^
   |        B (Potencial Máximo: V_A + E)
   |       /|
   |      / |
   |     /  |  C (V_B - r*i)
   |    /   +-------+
   |   /             \
   |  /               \  D (V_C - R*i)
   | /                 +-------+
   |/                           \
   +-----------------------------+----> Posição x
   A                             A' (Retorno ao potencial V_A)
```

1. **Trecho $A \to B$ (Elevação interna de fem no gerador):** O potencial sobe abruptamente de $V_A$ para $V_B = V_A + E$. A força não eletrostática eleva os elétrons energeticamente.
2. **Trecho $B \to C$ (Queda na resistência interna $r$ do gerador):** O potencial cai linearmente de $V_B$ para $V_C = V_B - r \cdot i = V_A + (E - r \cdot i) = V_A + U_g$. O terminal externo positivo do gerador está no potencial $V_C$.
3. **Trecho $C \to D$ (Queda no resistor externo $R$):** O potencial decresce linearmente ao longo do resistor de carga: $V_D = V_C - R \cdot i$.
4. **Trecho $D \to E$ (Queda pela FCEM no receptor):** O potencial sofre uma diminuição brusca associada à conversão útil em energia mecânica ou química: $V_E = V_D - E'$.
5. **Trecho $E \to A'$ (Queda na resistência interna $r'$ do receptor):** O potencial tem sua última queda linear por efeito Joule na resistência interna do receptor: $V_{A'} = V_E - r' \cdot i$.

Como a malha é fechada, temos $V_{A'} = V_A$. A soma de todas as subidas de potencial é rigorosamente idêntica à soma de todas as descidas de potencial, atestando a conservação da energia por unidade de carga (Nussenzveig, 2014, p. 103).

---

## Exemplos (Na Prática)

### Exemplo 1: Análise Passo a Passo de Circuito Simples Gerador-Receptor-Resistor

Considere um circuito elétrico fechado de malha simples composto por:
- Um gerador de corrente contínua com força eletromotriz $E = 120\text{ V}$ e resistência interna $r = 2\ \Omega$;
- Um motor elétrico (receptor) com força contra-eletromotriz $E' = 80\text{ V}$ e resistência interna $r' = 3\ \Omega$;
- Um resistor de aquecimento externo com resistência $R = 15\ \Omega$;
- Fios condutores de ligação de resistência desprezível.

Deseja-se determinar:
a) A intensidade da corrente elétrica que percorre a malha.
b) As diferenças de potencial nos terminais do gerador, do receptor e do resistor.
c) O balanço completo de potências (potência total gerada, útil do receptor e todas as potências dissipadas).
d) Os rendimentos elétricos do gerador, do receptor e do sistema global.

#### Resolução Passo a Passo:

**Passo a) Intensidade de Corrente Elétrica ($i$):**
Como $E = 120\text{ V} > E' = 80\text{ V}$, o gerador impõe o sentido da corrente no circuito. Aplicando diretamente a Lei de Pouillet Generalizada:

$$i = \frac{E - E'}{R + r + r'}$$

Substituindo os valores numéricos:

$$i = \frac{120 - 80}{15 + 2 + 3} = \frac{40}{20} = 2{,}0\text{ A}$$

A corrente elétrica estacionária em todo o circuito é de $2{,}0\text{ A}$.

**Passo b) Tensões nos Terminais dos Componentes:**
- **Tensão nos terminais do Gerador ($U_g$):**
  $$U_g = E - r \cdot i = 120 - 2 \cdot (2{,}0) = 120 - 4 = 116\text{ V}$$
- **Tensão nos terminais do Receptor ($U_r$):**
  $$U_r = E' + r' \cdot i = 80 + 3 \cdot (2{,}0) = 80 + 6 = 86\text{ V}$$
- **Tensão nos terminais do Resistor Externo ($U_R$):**
  $$U_R = R \cdot i = 15 \cdot (2{,}0) = 30\text{ V}$$

*Verificação da conservação das diferenças de potencial:*
A tensão útil entregue pelo gerador ao circuito externo é $U_g = 116\text{ V}$. Os elementos consumidores externos são o resistor e o receptor:
$$U_R + U_r = 30\text{ V} + 86\text{ V} = 116\text{ V} = U_g$$
A igualdade confirma a exatidão das tensões calculadas.

**Passo c) Balanço Completo de Potências:**
- **Potência Total Gerada pelo Gerador ($P_{t,\text{ger}}$):**
  $$P_{t,\text{ger}} = E \cdot i = 120 \cdot 2{,}0 = 240\text{ W}$$
- **Potência Útil Mecânica do Motor ($P_{u,\text{rec}}$):**
  $$P_{u,\text{rec}} = E' \cdot i = 80 \cdot 2{,}0 = 160\text{ W}$$
- **Potência Dissipada Internamente no Gerador ($P_{d,\text{ger}}$):**
  $$P_{d,\text{ger}} = r \cdot i^2 = 2 \cdot (2{,}0)^2 = 2 \cdot 4 = 8\text{ W}$$
- **Potência Dissipada Internamente no Receptor ($P_{d,\text{rec}}$):**
  $$P_{d,\text{rec}} = r' \cdot i^2 = 3 \cdot (2{,}0)^2 = 3 \cdot 4 = 12\text{ W}$$
- **Potência Dissipada no Resistor Externo ($P_{d,R}$):**
  $$P_{d,R} = R \cdot i^2 = 15 \cdot (2{,}0)^2 = 15 \cdot 4 = 60\text{ W}$$

*Verificação da Conservação da Energia:*
Somando as potências úteis e dissipadas:
$$P_{\text{total consumida}} = P_{u,\text{rec}} + P_{d,\text{ger}} + P_{d,\text{rec}} + P_{d,R} = 160 + 8 + 12 + 60 = 240\text{ W}$$
Como $P_{t,\text{ger}} = 240\text{ W}$, o balanço é exato: $240\text{ W} = 240\text{ W}$. Dos $240\text{ W}$ produzidos pela fonte, $160\text{ W}$ convertem-se em trabalho mecânico útil e $80\text{ W}$ dissipam-se em calor ($8\text{ W} + 12\text{ W} + 60\text{ W} = 80\text{ W}$).

**Passo d) Rendimentos Elétricos:**
- **Rendimento do Gerador ($\eta_g$):**
  $$\eta_g = \frac{U_g}{E} = \frac{116}{120} \approx 0{,}967 \implies 96{,}7\%$$
- **Rendimento do Receptor ($\eta_r$):**
  $$\eta_r = \frac{E'}{U_r} = \frac{80}{86} \approx 0{,}930 \implies 93{,}0\%$$
- **Rendimento Global do Circuito ($\eta_{\text{global}}$):**
  $$\eta_{\text{global}} = \frac{P_{u,\text{rec}}}{P_{t,\text{ger}}} = \frac{E'}{E} = \frac{80}{120} = \frac{2}{3} \approx 0{,}667 \implies 66{,}7\%$$

---

### Exemplo 2: Determinação Dinâmica do Sentido da Corrente em Fontes em Oposição e Inversão de Papel

Duas baterias $B_1$ e $B_2$ são conectadas em série e em oposição através de um resistor limitador de $R = 10\ \Omega$. As especificações das baterias são:
- Bateria 1: $E_1 = 36\text{ V}$, resistência interna $r_1 = 1{,}0\ \Omega$.
- Bateria 2: $E_2 = 12\text{ V}$, resistência interna $r_2 = 1{,}0\ \Omega$.

Deseja-se analisar:
a) Qual bateria opera como gerador e qual opera como receptor.
b) A intensidade da corrente elétrica no circuito.
c) A diferença de potencial nos terminais de cada bateria.
d) O que ocorreria se a bateria $B_2$ fosse substituída por uma fonte de $E_2 = 48\text{ V}$ e $r_2 = 1{,}0\ \Omega$.

#### Resolução Passo a Passo:

**Passo a) Identificação dos Papéis dos Elementos:**
Como as baterias estão em oposição, comparamos os módulos de suas forças eletromotrizes:
$$E_1 = 36\text{ V} > E_2 = 12\text{ V}$$
A Bateria 1 impõe a circulação de cargas. Portanto:
- A **Bateria 1** opera como **Gerador** ($E = 36\text{ V}$, $r = 1{,}0\ \Omega$).
- A **Bateria 2** opera compulsoriamente como **Receptor** (está sendo recarregada), com força contra-eletromotriz $E' = 12\text{ V}$ e resistência interna $r' = 1{,}0\ \Omega$.

**Passo b) Intensidade da Corrente ($i$):**
Pela Lei de Pouillet Generalizada:
$$i = \frac{E_1 - E_2}{R + r_1 + r_2} = \frac{36 - 12}{10 + 1{,}0 + 1{,}0} = \frac{24}{12} = 2{,}0\text{ A}$$
A corrente circula no sentido horário (saindo do polo positivo de $B_1$).

**Passo c) Diferença de Potencial nos Terminais de Cada Bateria:**
- Para a Bateria 1 (Gerador):
  $$U_1 = E_1 - r_1 \cdot i = 36 - 1{,}0 \cdot 2{,}0 = 36 - 2{,}0 = 34{,}0\text{ V}$$
  Como esperado para um gerador real, $U_1 < E_1$.
- Para a Bateria 2 (Receptor / Bateria em Carga):
  $$U_2 = E_2 + r_2 \cdot i = 12 + 1{,}0 \cdot 2{,}0 = 12 + 2{,}0 = 14{,}0\text{ V}$$
  Como esperado para um receptor real, $U_2 > E_2$.

*Interpretação Física:* Para recarregar uma bateria de $12\text{ V}$ com resistência interna de $1\ \Omega$ com uma corrente de $2\text{ A}$, a fonte externa deve aplicar sobre os seus terminais uma tensão superior à sua f.e.m. nominal ($14\text{ V}$), vencendo tanto a barreira eletroquímica ($12\text{ V}$) quanto a oposição ôhmica interna ($2\text{ V}$).

**Passo d) Inversão de Papel com Fonte de $48\text{ V}$:**
Substituindo $B_2$ por uma fonte com $E_2 = 48\text{ V}$:
Agora, $E_2 = 48\text{ V} > E_1 = 36\text{ V}$. A Bateria 2 assume o papel de gerador predominante, invertendo o sentido da corrente em toda a malha:
$$i_{\text{novo}} = \frac{E_2 - E_1}{R + r_1 + r_2} = \frac{48 - 36}{10 + 1{,}0 + 1{,}0} = \frac{12}{12} = 1{,}0\text{ A}$$
A corrente inverte de sentido. Agora, a Bateria 1 opera como receptor ($U_1 = 36 + 1{,}0 \cdot 1{,}0 = 37\text{ V}$) e a Bateria 2 opera como gerador ($U_2 = 48 - 1{,}0 \cdot 1{,}0 = 47\text{ V}$). Isso evidencia empiricamente que a função de um bipolo ativo depende da relação de forças do circuito no qual está inserido.

---

### Exemplo 3: Balanço Completo de Potências e Eficiência Energética de um Motor de Corrente Contínua Alimentado por Bateria

Um motor elétrico de corrente contínua utilizado em um carrinho elétrico didático possui força contra-eletromotriz $E' = 20\text{ V}$ e resistência interna dos enrolamentos $r' = 0{,}8\ \Omega$. O motor é alimentado por uma bateria de acumuladores com $E = 24\text{ V}$ e resistência interna $r = 0{,}2\ \Omega$. Os cabos de conexão entre a bateria e o motor apresentam resistência total de fiação $R = 1{,}0\ \Omega$.

Deseja-se determinar:
a) A corrente em regime de operação nominal de rotação livre do motor.
b) A potência mecânica entregue às rodas do carrinho.
c) O que ocorre se o eixo do motor for bruscamente travado por um obstáculo mecânico (condição de rotor bloqueado com $E' = 0$).

#### Resolução Passo a Passo:

**Passo a) Corrente em Operação Nominal:**
Com o motor girando normalmente, a rotação das bobinas no campo magnético gera a força contra-eletromotriz de $20\text{ V}$.
$$i = \frac{E - E'}{R + r + r'} = \frac{24 - 20}{1{,}0 + 0{,}2 + 0{,}8} = \frac{4}{2{,}0} = 2{,}0\text{ A}$$

**Passo b) Potência Mecânica Útil ($P_{u,\text{motor}}$):**
A potência mecânica disponível no eixo do motor é exatamente a potência de contra-eletromotriz:
$$P_{u,\text{motor}} = E' \cdot i = 20 \cdot 2{,}0 = 40\text{ W}$$
A potência total elétrica entregue pela bateria é $P_{t} = 24 \cdot 2{,}0 = 48\text{ W}$. As perdas por efeito Joule totalizam $(0{,}2 + 0{,}8 + 1{,}0) \cdot (2{,}0)^2 = 2{,}0 \cdot 4 = 8\text{ W}$. O rendimento global do carrinho é $\eta = 40 / 48 \approx 83{,}3\%$.

**Passo c) Condição Crítica de Rotor Bloqueado ($E' = 0$):**
Quando o eixo é travado mecanicamente, as espiras deixam de girar no campo magnético e a indução contra-eletromotriz colapsa a zero ($E' = 0$). O motor perde o comportamento de receptor e passa a se comportar como um simples resistor passivo de valor $r' = 0{,}8\ \Omega$.
Calculando a nova corrente de curto-circuito eletromecânico ($i_{\text{travado}}$):
$$i_{\text{travado}} = \frac{E - 0}{R + r + r'} = \frac{24}{2{,}0} = 12{,}0\text{ A}$$
A intensidade de corrente sofre uma elevação de seis vezes (passando de $2\text{ A}$ para $12\text{ A}$).
Avaliando a potência dissipada por calor nas bobinas do motor ($P'_{d}$):
$$P'_{d} = r' \cdot (i_{\text{travado}})^2 = 0{,}8 \cdot (12{,}0)^2 = 0{,}8 \cdot 144 = 115{,}2\text{ W}$$
Em operação normal, as bobinas dissipavam apenas $r' \cdot i^2 = 0{,}8 \cdot 4 = 3{,}2\text{ W}$. Com o rotor travado, a dissipação salta para $115{,}2\text{ W}$ — um aumento de $36$ vezes na taxa de aquecimento! Sem a proteção de um disjuntor ou fusível, o isolamento dos fios de cobre derrete em poucos segundos, provocando a queima catastrófica do motor elétrico.

---

### Exemplo 4: Processo de Recarga de Acumuladores (Baterias Automotivas / Smartphones) e Dissipação Térmica

Um carregador inteligente de baterias automotivas atua como gerador de corrente contínua fornecendo força eletromotriz $E = 14{,}4\text{ V}$ com resistência interna $r = 0{,}15\ \Omega$. Ele é conectado a uma bateria de chumbo-ácido descarregada, que atua como receptor apresentando força contra-eletromotriz $E' = 11{,}4\text{ V}$ e resistência interna eletrolítica $r' = 0{,}35\ \Omega$. A resistência dos cabos de fixação (garras jacaré) é de $R = 0{,}10\ \Omega$.

Deseja-se determinar:
a) A corrente elétrica de recarga estabelecida no início do processo.
b) A diferença de potencial registrada pelo voltímetro nos bornes da bateria durante a recarga.
c) A potência química absorvida para reconstituição das placas de chumbo e a potência térmica dissipada dentro da bateria.

#### Resolução Passo a Passo:

**Passo a) Corrente Elétrica de Recarga:**
Aplicando a Lei de Pouillet:
$$i = \frac{E - E'}{R + r + r'} = \frac{14{,}4 - 11{,}4}{0{,}10 + 0{,}15 + 0{,}35} = \frac{3{,}0}{0{,}60} = 5{,}0\text{ A}$$

**Passo b) Tensão nos Bornes da Bateria ($U_r$):**
Como a bateria funciona como receptor:
$$U_r = E' + r' \cdot i = 11{,}4 + 0{,}35 \cdot 5{,}0 = 11{,}4 + 1{,}75 = 13{,}15\text{ V}$$
Observa-se que a tensão medida nos polos da bateria durante o carregamento ($13{,}15\text{ V}$) é sensivelmente maior do que sua força contra-eletromotriz interna ($11{,}4\text{ V}$).

**Passo c) Potência Química Útil vs. Dissipação Térmica na Bateria:**
- Potência química de recarga ($P_{u,\text{química}}$):
  $$P_{u,\text{química}} = E' \cdot i = 11{,}4 \cdot 5{,}0 = 57{,}0\text{ W}$$
- Potência dissipada em calor no eletrólito ($P_{d,\text{bateria}}$):
  $$P_{d,\text{bateria}} = r' \cdot i^2 = 0{,}35 \cdot (5{,}0)^2 = 0{,}35 \cdot 25 = 8{,}75\text{ W}$$
*Análise Tecnológica:* Dos $65{,}75\text{ W}$ de potência elétrica total absorvida pela bateria ($U_r \cdot i = 13{,}15 \cdot 5{,}0 = 65{,}75\text{ W}$), $57{,}0\text{ W}$ são estocados sob a forma de energia potencial química reversível nas placas e $8{,}75\text{ W}$ transformam-se em calor, explicando por que baterias e celulares aquecem durante processos de carga rápida (*fast charging*).

---

### Exemplo 5: Análise Numérica e Mapeamento do Diagrama de Potenciais ao Longo de uma Malha Completa

Considere uma malha fechada formada por cinco pontos de conexão ordenados consecutivamente ($A, B, C, D, E$) contendo:
- Entre $A$ e $B$: Gerador ideal com $E = 50\text{ V}$ (polo negativo em $A$, polo positivo em $B$);
- Entre $B$ e $C$: Resistor que inclui a resistência interna do gerador e dos cabos, com $r_{\text{eq}} = 2\ \Omega$;
- Entre $C$ e $D$: Resistor de carga externa $R = 8\ \Omega$;
- Entre $D$ e $E$: Receptor com força contra-eletromotriz $E' = 20\text{ V}$ e resistência interna $r' = 5\ \Omega$ (polo positivo em $D$, polo negativo em $E$);
- O ponto $E$ é conectado diretamente de volta ao ponto $A$ por um condutor ideal.

Adotando o ponto $A$ como potencial de referência nulo aterrado ($V_A = 0\text{ V}$), determine o potencial elétrico absoluto em cada um dos nós $B, C, D$ e $E$.

#### Resolução Passo a Passo:

**1. Determinação da Corrente de Malha ($i$):**
Resistência total da malha: $R_{\text{total}} = r_{\text{eq}} + R + r' = 2 + 8 + 5 = 15\ \Omega$.
$$i = \frac{E - E'}{R_{\text{total}}} = \frac{50 - 20}{15} = \frac{30}{15} = 2{,}0\text{ A}$$

**2. Mapeamento Nó a Nó dos Potenciais:**
- **Nó $A$ (Referência):**
  $$V_A = 0\text{ V}$$
- **Nó $B$ (Após a fem ideal do gerador):**
  Ao passar do polo negativo para o positivo do gerador:
  $$V_B = V_A + E = 0 + 50 = 50\text{ V}$$
- **Nó $C$ (Após a resistência interna do gerador):**
  A corrente de $2\text{ A}$ atravessa a resistência de $2\ \Omega$ no sentido $B \to C$, provocando uma queda ôhmica:
  $$V_C = V_B - r_{\text{eq}} \cdot i = 50 - 2 \cdot 2{,}0 = 50 - 4 = 46\text{ V}$$
- **Nó $D$ (Após o resistor de carga $R$):**
  A corrente atravessa o resistor de $8\ \Omega$ no sentido $C \to D$:
  $$V_D = V_C - R \cdot i = 46 - 8 \cdot 2{,}0 = 46 - 16 = 30\text{ V}$$
- **Nó $E$ (Após o receptor completo com $E'$ e $r'$):**
  Ao atravessar a FCEM de $20\text{ V}$ (do terminal positivo para o negativo):
  $$V_{\text{intermediário}} = V_D - E' = 30 - 20 = 10\text{ V}$$
  Ao atravessar a resistência interna de $r' = 5\ \Omega$ no sentido da corrente:
  $$V_E = V_{\text{intermediário}} - r' \cdot i = 10 - 5 \cdot 2{,}0 = 10 - 10 = 0\text{ V}$$

Ao fechar a malha e reconectar $E$ a $A$, constatamos que $V_E = V_A = 0\text{ V}$. O potencial elétrico cumpre um ciclo fechado perfeito, demonstrando experimental e numericamente que a força eletrostática em regime estacionário é conservativa e que a soma algébrica das diferenças de potencial ao longo de qualquer malha fechada é rigorosamente nula.

---

## Erros Comuns

| Padrão de Erro | Explicação | Raciocínio Corretivo |
|---|---|---|
| Somar as forças $E$ e $E'$ na Lei de Pouillet ($i = \frac{E + E'}{R_{\text{total}}}$). | O estudante confunde geradores associados em série que cooperam entre si com receptores que operam em oposição de potencial. | Um receptor consome energia potencial das cargas; portanto, sua força contra-eletromotriz se opõe à força eletromotriz do gerador, exigindo a subtração das grandezas no numerador: $i = \frac{E - E'}{\sum R}$. |
| Tratar o receptor como um simples resistor que dissipa toda a energia em calor ($P = U \cdot i = R \cdot i^2$). | O estudante ignora a conversão de energia elétrica em trabalho mecânico ou químico, igualando motores elétricos a estufas ou chuveiros. | O receptor possui força contra-eletromotriz $E'$. Apenas a parcela $r' \cdot i^2$ vira calor; a parcela útil $E' \cdot i$ transforma-se em rotação de eixos ou reconstituição química de baterias. |
| Supor que a tensão nos terminais de um receptor é menor do que sua força contra-eletromotriz ($U_r = E' - r' \cdot i$). | Confusão direta entre as equações características do gerador e do receptor, aplicando a queda de potencial de forma invertida. | Para forçar corrente a entrar pelo polo positivo de um receptor vencendo sua resistência interna, a tensão externa deve superar a FCEM: $U_r = E' + r' \cdot i > E'$. |
| Acreditar que uma bateria descarregada sempre funciona como gerador no circuito. | Pensar que pilhas e baterias são geradores por definição construtiva física inalterável. | Se a bateria for conectada a uma fonte de tensão superior em oposição, ela é forçada a receber corrente pelo polo positivo, atuando como receptor em processo de recarga. |
| Calcular o rendimento global multiplicando os rendimentos individuais ignorando resistores externos. | O aluno presume que $\eta_{\text{global}} = \eta_g \cdot \eta_r$, desconsiderando que a linha de transmissão ou resistores externos dissipam potência adicional. | A definição primária de rendimento global relaciona a potência útil do receptor com a potência total da fonte primária: $\eta_{\text{global}} = \frac{P_{u,\text{rec}}}{P_{t,\text{ger}}} = \frac{E'}{E}$. |
| Supor que a corrente em um motor travado cai para zero devido à ausência de movimento. | Achar que o fim da rotação mecânica interrompe a passagem de corrente condutora. | Sem rotação, a FCEM anula-se ($E' = 0$), eliminando a contraposição à corrente. A corrente atinge seu pico máximo de curto-circuito, gerando aquecimento extremo e risco de incêndio. |

*(Nota de Integração: Usado pelo Mob.me para corrigir proativamente e pelo SPA para gerar alternativas incorretas nos quizzes futuros)*

---

## Conexões Interdisciplinares

### Eletroquímica e Termodinâmica (Física e Química)
A distinção entre geradores e receptores reflete diretamente as duas classes fundamentais de transformações eletroquímicas estudadas na Química Geral: os processos espontâneos e os processos não espontâneos.
- **Pilhas Galvânicas (Geradores):** Dispositivos em que uma reação redox espontânea ($\Delta G < 0$) converte energia livre química diretamente em corrente elétrica, impulsionando elétrons do ânodo para o cátodo pelo circuito externo (Sears et al., 2016, p. 148).
- **Eletrólise e Recarga de Acumuladores (Receptores):** Dispositivos em que uma reação redox não espontânea ($\Delta G > 0$) só ocorre quando uma fonte geradora externa fornece trabalho elétrico suficiente para forçar a transferência de elétrons no sentido termodinamicamente desfavorável. As Leis de Faraday da Eletrólise fornecem a base quantitativa para correlacionar a corrente de Pouillet à massa de matéria depositada ou dissolvida nos eletrodos industriais.

### Engenharia de Transportes e Sustentabilidade (Mobilidade Elétrica)
Nos veículos elétricos modernos e trens metropolitanos, os motores de tração exemplificam com perfeição a dualidade operacional entre gerador e receptor por meio da **frenagem regenerativa**:
- Durante a aceleração e velocidade de cruzeiro, a bateria atua como gerador ($E$) e os motores elétricos nas rodas atuam como receptores ($E'$), convertendo eletricidade em energia cinética mecânica de deslocamento.
- Durante a frenagem ou declives, o sistema eletrônico de potência inverte os papéis: o movimento inercial do veículo passa a girar os motores, que se transformam instantaneamente em geradores acionados pelas rodas. A corrente flui em sentido inverso, penetrando no terminal positivo do banco de baterias de íons de lítio, que passa a operar como receptor, recuperando até $20\%$ a $30\%$ da energia cinética que seria completamente desperdiçada como calor em freios de atrito convencionais.

### Bioeletricidade e Neurofisiologia (Física e Biologia)
O funcionamento das membranas celulares de neurônios e miócitos cardíacos pode ser perfeitamente modelado como circuitos elétricos com geradores e receptores microscópicos:
- Os canais iônicos de vazamento de potássio e sódio comportam-se como condutâncias (resistores) associados a pilhas de concentração de Nernst (forças eletromotrizes locais).
- A **Bomba de Sódio-Potássio ($\text{Na}^+/\text{K}^+$-ATPase)** atua como um verdadeiro receptor bioquímico ativo: ela despende energia química proveniente da hidrólise do trifosfato de adenosina (ATP) para transportar íons contra seus gradientes eletroquímicos naturais de concentração, restabelecendo o potencial de repouso da membrana axonal (aproximadamente $-70\text{ mV}$). Sem essa contra-eletromotriz celular contínua, o equilíbrio iônico colapsaria e a transmissão dos impulsos nervosos cessaria.

### Gestão Térmica e Eficiência Energética (Termodinâmica Aplicada)
A Segunda Lei da Termodinâmica impõe que nenhuma conversão energética macroscópica em sistemas eletrodinâmicos atinge rendimento de $100\%$. Em centros de processamento de dados (*data centers*) e estações de carregamento veicular ultrarrápido, a perda ôhmica por efeito Joule ($(r + r' + R) \cdot i^2$) atinge ordens de grandeza de megawatts. O controle dessas perdas exige sofisticados sistemas de arrefecimento líquido (*liquid cooling*), cujo dimensionamento térmico decorre diretamente das equações de balanço de potência desenvolvidas na Lei de Pouillet.

---

## Resumo para Revisão

- **Princípio da Conservação da Energia:** A potência total gerada pelas forças não eletrostáticas da fonte é rigorosamente igual à soma da potência útil mecânica ou química absorvida pelos receptores com as potências dissipadas por efeito Joule em todos os resistores e resistências internas do circuito ($\sum P_t = \sum P_u + \sum P_d$).
- **Gerador Real:** Converte energia não elétrica em energia elétrica. A corrente convencional sai do polo positivo e entra no negativo ($U_g = E - r \cdot i$).
- **Receptor Real:** Converte energia elétrica em energia útil não exclusivamente térmica. A corrente convencional entra pelo polo positivo e sai pelo negativo ($U_r = E' + r' \cdot i$).
- **Resistor Ôhmico:** Elemento puramente dissipativo que converte energia elétrica integralmente em calor por efeito Joule ($U_R = R \cdot i$).
- **Critério do Sentido da Corrente:** Em malhas em oposição, o elemento de maior força eletromotriz impõe o sentido do fluxo de portadores de carga e opera como gerador; o elemento de menor força é forçado a operar como receptor.
- **Lei de Pouillet Generalizada:** Determina a intensidade de corrente estacionária na malha fechada simples:
  $$i = \frac{\sum E - \sum E'}{\sum R + \sum r + \sum r'}$$
  com a condição de que $\sum E > \sum E'$.
- **Potências no Gerador:** Potência total gerada $P_{t} = E \cdot i$; potência útil externa $P_u = U_g \cdot i$; potência dissipada interna $P_d = r \cdot i^2$. Rendimento: $\eta_g = U_g / E = 1 - (r \cdot i / E)$.
- **Potências no Receptor:** Potência total absorvida $P_t = U_r \cdot i$; potência útil mecânica/química $P_u = E' \cdot i$; potência dissipada interna $P_d = r' \cdot i^2$. Rendimento: $\eta_r = E' / U_r = E' / (E' + r' \cdot i)$.
- **Rendimento Global de Malha Simples:** Expressa a eficiência direta do sistema gerador-receptor: $\eta_{\text{global}} = E' / E$.
- **Condição Crítica de Motor Travado:** Se o rotor de um motor for bloqueado mecanicamente, a força contra-eletromotriz anula-se ($E' = 0$), provocando uma elevação drástica da corrente elétrica e o risco iminente de queima do enrolamento por aquecimento por efeito Joule.
- [Aprofundamento no próximo tópico curricular: Associação de Receptores Elétricos em Série e Paralelo](fis3-c10-obj3-associacao-receptores.md)

*(Nota de Integração: Usado para respostas curtas e futuras sessões de revisão no app)*

---

## Referências

- ALVARENGA, Beatriz; MÁXIMO, Antônio. **Física: Volume 3 - Eletromagnetismo e Física Moderna**. 2. ed. São Paulo: Scipione, 2018.
- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular**: Educação é a Base. Brasília: MEC/SEB, 2018.
- HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. **Fundamentos de Física: Volume 3 - Eletromagnetismo**. 10. ed. Rio de Janeiro: LTC, 2016.
- NUSSENZVEIG, Herch Moysés. **Curso de Física Básica: Volume 3 - Eletromagnetismo**. 2. ed. São Paulo: Blucher, 2014.
- SEARS, Francis Weston; ZEMANSKY, Mark Waldo; YOUNG, Hugh D.; FREEDMAN, Roger A. **Física III: Eletromagnetismo**. 14. ed. São Paulo: Pearson Education do Brasil, 2016.
- TIPLER, Paul A.; MOSCA, Gene. **Física para Cientistas e Engenheiros: Volume 2 - Eletricidade e Magnetismo, Óptica**. 6. ed. Rio de Janeiro: LTC, 2009.

---

> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`fis3-c10-obj2-circuito-gerador-receptor-exercicios.md`) utilizando a skill **Exercise Creator**.

---
série: "2ª Série"
disciplina: "Física"
unidade_temática: "Termodinâmica"
objeto_de_conhecimento: "Primeira Lei da Termodinâmica e Energia Interna"
habilidades: "EM13CNT101, EM13CNT102, EM13CNT106"
pré-requisitos: "fis2-c08-obj1-trabalho-gasoso"
nível_dificuldade: "Intermediário"
tempo_estimado_de_leitura: "35 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Primeira Lei da Termodinâmica", "Energia Interna", "Conservação de Energia", "Calor e Trabalho", "Transformação Adiabática", "Transformação Isotérmica", "Transformação Isocórica", "Transformação Isobárica"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC); HALLIDAY, D.; RESNICK, R.; WALKER, J. Fundamentos de Física, v. 2, 2016; SEARS, F. W.; ZEMANSKY, M. W.; YOUNG, H. D.; FREEDMAN, R. A. Física II: Termodinâmica e Ondas, 2016; TIPLER, P. A.; MOSCA, G. Física para Cientistas e Engenheiros, v. 1, 2009; RAMALHO, F.; FERRARO, N. G.; TOLEDO, P. A. Os Fundamentos da Física, v. 2, 2016; NUSSENZVEIG, H. M. Curso de Física Básica, v. 2, 2014."
---

# Primeira Lei da Termodinâmica e Energia Interna

## Conceitos

### 1. Fundamentos da Energia Interna e Perspectiva Microscópica
A termodinâmica clássica descreve o comportamento macroscópico da matéria por meio de variáveis de estado diretamente mensuráveis em laboratório, tais como a pressão ($p$), o volume ($V$) e a temperatura termodinâmica absoluta ($T$). Todavia, a fundamentação física subjacente a essas variáveis repousa sobre a estrutura atômico-molecular da substância de trabalho (Halliday et al., 2016, p. 215). Em qualquer porção macroscópica de matéria, os constituintes microscópicos (átomos, moléculas ou íons) encontram-se em perpétuo movimento térmico desordenado, denominado agitação térmica, além de interagirem mutuamente por meio de forças intermoleculares fundamentais.

A **energia interna** ($U$) de um sistema termodinâmico é definida formalmente como a soma de todas as formas microscópicas de energia associadas aos constituintes atômicos e moleculares desse sistema (Sears et al., 2016, p. 201). Sob o ponto de vista da física microscópica, essa grandeza engloba:
- A energia cinética translacional associada ao movimento do centro de massa de cada molécula no espaço tridimensional;
- A energia cinética rotacional de moléculas poliatômicas em torno de seus eixos principais de inércia;
- A energia cinética e potencial vibracional vinculada às oscilações periódicas dos núcleos atômicos ao longo das ligações químicas intramoleculares;
- A energia potencial de interação molecular proveniente de forças intermoleculares de atração e repulsão (forças de Van der Waals, dipolo-dipolo ou pontes de hidrogênio);
- As energias de ligação eletrônica e nuclear no interior dos próprios átomos.

É fundamental delimitar com clareza o que **não** pertence à energia interna de um sistema. A energia cinética macroscópica de translação do sistema como um todo (por exemplo, a energia cinética de um cilindro com gás acelerado no compartimento de carga de um veículo) e a energia potencial gravitacional externa da massa total do sistema em relação a um referencial exterior arbitrário não integram a energia interna $U$. A energia interna é calculada estritamente em um referencial inercial fixo no centro de massa do próprio sistema em repouso (Tipler e Mosca, 2009, p. 618).

Uma distinção epistemológica indispensável na termodinâmica separa as grandezas em duas naturezas operacionais: **funções de estado** e **funções de processo** (ou de linha). A energia interna ($U$) é rigorosamente uma função de estado. Isso significa que o valor numérico de $U$ depende com exclusividade do estado de equilíbrio termodinâmico atual em que o sistema se encontra, caracterizado de maneira unívoca pelas variáveis $(p, V, T)$. Quando o sistema evolui de um estado inicial $1$ para um estado final $2$, a variação de sua energia interna ($\Delta U$) é dada unicamente pela diferença entre os valores final e inicial:
$$\Delta U = U_2 - U_1$$
A variação $\Delta U$ é completamente independente da trajetória particular ou da sucessão de estados intermediários percorridos pelo sistema durante a transformação (Nussenzveig, 2014, p. 188). 

Em contrapartida, o calor ($Q$) e o trabalho mecânico ($\tau$) não são propriedades do sistema; nenhum corpo "contém" calor ou trabalho armazenado em seu interior. Ambas são grandezas de fronteira, manifestando-se estritamente durante uma interação dinâmica em que ocorre transferência energética entre o sistema e sua vizinhança. Calor e trabalho são, portanto, funções de processo cujo cômputo quantitativo depende visceralmente do caminho percorrido no diagrama termodinâmico (Ramalho et al., 2016, p. 152).

### 2. O Modelo do Gás Ideal e a Lei de Joule
No modelo do gás ideal (ou gás perfeito), adotado como base dedutiva primordial no Ensino Médio e referendado pela BNCC (Brasil, 2018, p. 556), formulam-se duas premissas estruturais simplificadoras:
1. As moléculas do gás são partículas puntiformes dotadas de massa, cujo volume próprio ocupado é absolutamente desprezível em confronto com o volume total do recipiente de contenção;
2. As forças intermoleculares de longo alcance são estritamente nulas, ocorrendo interações mútuas apenas durante colisões mecânicas perfeitamente elásticas de duração infinitesimal.

Em decorrência imediata da ausência de forças de atração ou repulsão entre as moléculas pontuais, a energia potencial intermolecular do gás ideal é nula em quaisquer condições de confinamento volumétrico. Por conseguinte, a energia interna de um gás ideal é constituída de modo exclusivo pela soma das energias cinéticas de agitação térmica de suas partículas constituintes (Halliday et al., 2016, p. 216).

De acordo com o Teorema da Equipartição da Energia formulado por James Clerk Maxwell e Ludwig Boltzmann na Mecânica Estatística, cada grau de liberdade quadrático acessível ao movimento molecular contribui com uma energia cinética média por molécula igual a:
$$\overline{E_c} = \frac{1}{2} k_B T$$
onde $k_B \approx 1,38 \times 10^{-23} \text{ J/K}$ representa a constante universal de Boltzmann e $T$ é a temperatura absoluta expressa obrigatoriamente na escala Kelvin.

Para um **gás ideal monoatômico** (como os gases nobres hélio, neônio e argônio), os átomos possuem apenas três graus de liberdade translacionais correspondentes aos três eixos cartesianos independentes do espaço tridimensional ($x, y, z$). A rotação do átomo pontual em torno de seu próprio eixo não armazena energia mensurável, e inexistem vibrações intramoleculares. Portanto, a energia cinética média de translação por átomo é:
$$\overline{E_c} = \frac{3}{2} k_B T$$

Para uma amostra gasosa contendo $n$ mols de substância, o número total de átomos é dado pelo produto $N = n \cdot N_A$, onde $N_A \approx 6,022 \times 10^{23} \text{ mol}^{-1}$ é a constante de Avogadro. Multiplicando a energia cinética média individual pelo número total de partículas e empregando a relação $R = N_A \cdot k_B$, na qual $R \approx 8,314 \text{ J/(mol}\cdot\text{K)}$ é a constante universal dos gases perfeitos, obtém-se a expressão fundamental da energia interna do gás ideal monoatômico:
$$U = n \cdot N_A \cdot \left(\frac{3}{2} k_B T\right) = \frac{3}{2} n R T$$

Esta dedução revela a monumental **Lei de Joule para os gases perfeitos**: a energia interna de uma massa fixa de gás ideal depende única e exclusivamente de sua temperatura termodinâmica absoluta $T$ (Sears et al., 2016, p. 203). Variações de pressão ou de volume que ocorram sem alteração na temperatura não exercem qualquer efeito sobre a energia interna do gás.

Para gases diatômicos com ligações químicas rígidas à temperatura ambiente (tais como o nitrogênio $N_2$ e o oxigênio $O_2$, componentes majoritários do ar atmosférico), somam-se dois graus de liberdade rotacionais aos três translacionais, totalizando cinco graus de liberdade ativos. Nesse caso, a energia interna expressa-se como $U = \frac{5}{2} n R T$. Independentemente do número de graus de liberdade da molécula, a dependência funcional direta e linear em relação à temperatura absoluta $T$ permanece irredutível.

Aplicando a Equação de Estado de Clapeyron ($p V = n R T$), a variação da energia interna de uma massa gasosa monoatômica entre dois estados de equilíbrio $1$ e $2$ pode ser calculada de duas maneiras equivalentes:
$$\Delta U = \frac{3}{2} n R \Delta T = \frac{3}{2} n R (T_2 - T_1)$$
ou, alternativamente, em termos das coordenadas de pressão e volume:
$$\Delta U = \frac{3}{2} (p_2 V_2 - p_1 V_1) = \frac{3}{2} \Delta(p V)$$

### 3. A Conservação da Energia e o Enunciado da Primeira Lei
Historicamente, o estabelecimento da Primeira Lei da Termodinâmica consolidou o princípio geral da conservação da energia e sepultou em definitivo a teoria do calórico — concepção setecentista que postulava ser o calor um fluido sutil e indestrutível denominado calórico (Tipler e Mosca, 2009, p. 619). Experimentos pioneiros de Benjamin Thompson (Conde Rumford) ao perfurar canhões de bronze em 1798 demonstraram que o atrito mecânico gerava fornecimento ilimitado de calor, sugerindo uma natureza motora e mecanicista. Subsequentemente, nas décadas de 1840, James Prescott Joule realizou célebres experimentos quantitativos com pás rotativas acionadas por pesos cadentes imersas em água calorimétrica, mensurando com precisão o equivalente mecânico do calor e estabelecendo que uma quantidade determinada de trabalho mecânico consome-se gerando invariavelmente uma quantidade equivalente de calor.

A **Primeira Lei da Termodinâmica** nada mais é do que o Princípio da Conservação da Energia formulado para sistemas que realizam trocas de calor e de trabalho mecânico com suas vizinhanças (Halliday et al., 2016, p. 218). Em termos físicos universais: a energia não pode ser criada a partir do nada nem destruída no vácuo; ela pode apenas ser transformada entre suas diferentes modalidades e transferida entre o sistema e o meio exterior.

Considere um sistema termodinâmico fechado (que não realiza troca de matéria com a vizinhança). Durante qualquer transformação que o conduza de um estado inicial de equilíbrio para um estado final, a variação líquida de sua energia interna ($\Delta U$) é regida pelo balanço exato entre a energia transferida na forma de calor ($Q$) e a energia transferida sob a forma de trabalho mecânico ($\tau$):
$$\Delta U = Q - \tau$$

Na convenção adotada de modo predominante pela literatura acadêmica lusófona, pelas diretrizes da BNCC e pelas matrizes do ENEM (Ramalho et al., 2016, p. 154; Sears et al., 2016, p. 202):
- $\Delta U$ representa a variação da energia interna do sistema entre o término e o início da evolução;
- $Q$ designa o calor trocado com as fontes térmicas da vizinhança;
- $\tau$ (ou $W$) define o trabalho mecânico realizado **pelo sistema sobre o meio externo** através do deslocamento de fronteiras móveis ($\tau = p \Delta V$ em transformações a pressão constante).

Em certas abordagens de química termodinâmica e em normas da IUPAC, adota-se a formulação $\Delta U = Q + W_{\text{sobre}}$, na qual $W_{\text{sobre}} = -\tau$ representa o trabalho realizado *sobre o sistema* pela vizinhança. Ambas as notações expressam rigorosamente a mesma lei de conservação; contudo, a formulação $\Delta U = Q - \tau$ destaca a herança da engenharia mecânica, em que o trabalho produzido externamente pelo fluido ($\tau > 0$) reduz o estoque interno de energia do sistema caso não haja suprimento concomitante de calor.

### 4. Convenção Universal de Sinais
Para aplicar com exatidão a equação $\Delta U = Q - \tau$, é mandatório interiorizar as convenções físicas atribuídas aos sinais algébricos de cada uma das três variáveis intervenientes:

1. **Calor ($Q$):**
   - $Q > 0$ (**Calor recebido/absorvido**): A vizinhança cede energia térmica ao sistema. Ocorre fluxo de energia da fonte mais quente para o gás, tendendo a elevar sua energia interna;
   - $Q < 0$ (**Calor cedido/rejeitado**): O sistema transfere energia térmica para a vizinhança. Ocorre fluxo de energia para uma fonte mais fria, reduzindo o conteúdo térmico do gás;
   - $Q = 0$ (**Processo adiabático**): O sistema encontra-se envolto por fronteiras perfeitamente isolantes térmicas ou a evolução processa-se em um intervalo temporal tão fugaz que as transferências térmicas por condução ou convecção são nulas.

2. **Trabalho ($\tau$):**
   - $\tau > 0$ (**Trabalho realizado pelo gás / Expansão gasosa**): O volume final é maior que o volume inicial ($\Delta V > 0$). O gás empurra o êmbolo e cede energia mecânica à vizinhança;
   - $\tau < 0$ (**Trabalho realizado sobre o gás / Compressão gasosa**): O volume final é menor que o volume inicial ($\Delta V < 0$). Forças externas empurram o êmbolo, injetando energia mecânica no gás;
   - $\tau = 0$ (**Transformação isocórica**): Não há deslocamento macroscópico de fronteiras móveis ($\Delta V = 0$). O sistema não troca trabalho mecânico de volume.

3. **Variação da Energia Interna ($\Delta U$):**
   - $\Delta U > 0$ (**Aquecimento**): A temperatura termodinâmica absoluta do gás ideal se eleva ($T_2 > T_1 \implies \Delta T > 0$). A velocidade média e a agitação molecular aumentam;
   - $\Delta U < 0$ (**Resfriamento**): A temperatura absoluta decresce ($T_2 < T_1 \implies \Delta T < 0$). O nível de agitação térmica e a energia cinética molecular diminuem;
   - $\Delta U = 0$ (**Temperatura constante / Ciclo Fechado**): O estado térmico final possui a mesma temperatura do inicial ($T_2 = T_1 \implies \Delta T = 0$), implicando energia interna inalterada.

### 5. Análise da Primeira Lei em Transformações Particulares
A aplicação da Primeira Lei da Termodinâmica ganha clareza e poder dedutivo ao ser examinada nos quatro processos termodinâmicos elementares de um gás ideal (Nussenzveig, 2014, p. 190):

#### A) Transformação Isocórica (Isovolumétrica ou Isométrica)
Neste processo, o volume ocupado pelo gás permanece rigorosamente constante ao longo de toda a transformação ($V = \text{constante} \implies \Delta V = 0$). Como as paredes do recipiente são indeformáveis e não há deslocamento de fronteiras, o trabalho mecânico trocado é rigorosamente nulo:
$$\tau = 0$$
Substituindo esse valor na equação da Primeira Lei ($\Delta U = Q - \tau$), obtém-se:
$$\Delta U = Q_V$$
Significado físico: em um recipiente de volume fixo, todo o calor absorvido pelo gás converte-se exclusivamente em aumento de sua energia interna, provocando uma elevação proporcional em sua temperatura absoluta e em sua pressão interna. Reciprocamente, todo calor cedido ao meio acarreta decréscimo imediato de energia interna e queda na temperatura.

A relação quantitativa é modelada pela capacidade térmica molar a volume constante ($C_V$):
$$Q_V = n C_V \Delta T$$
Para o gás ideal monoatômico, sendo $\Delta U = \frac{3}{2} n R \Delta T$, segue que $C_V = \frac{3}{2} R$.

#### B) Transformação Isobárica
Na evolução isobárica, a pressão termodinâmica é mantida estritamente constante durante a troca de calor ($p = \text{constante}$). O trabalho mecânico é calculado diretamente por:
$$\tau = p \Delta V = p (V_2 - V_1)$$
Pela equação de Clapeyron sob pressão invariável, temos $p \Delta V = n R \Delta T$. Aplicando a Primeira Lei da Termodinâmica:
$$Q_p = \Delta U + \tau = \frac{3}{2} n R \Delta T + n R \Delta T = \frac{5}{2} n R \Delta T$$
Definindo a capacidade térmica molar a pressão constante ($C_p$) como $Q_p = n C_p \Delta T$, obtém-se a consagrada **Relação de Mayer** para gases ideais (Tipler e Mosca, 2009, p. 621):
$$C_p = C_V + R$$
Para o gás monoatômico, $C_p = \frac{5}{2} R$. 

Essa dedução elucida por que $C_p$ é sempre superior a $C_V$: quando um gás é aquecido sob pressão constante, o calor fornecido desempenha uma dupla função. Uma parcela da energia é gasta para realizar trabalho mecânico de expansão contra a pressão externa atmosférica ($\tau > 0$), enquanto apenas a porção restante é canalizada para elevar a energia cinética molecular e aumentar a temperatura ($\Delta U > 0$). Para um gás ideal monoatômico em expansão isobárica:
- A fração $\frac{\Delta U}{Q} = \frac{\frac{3}{2} n R \Delta T}{\frac{5}{2} n R \Delta T} = \frac{3}{5} = 60\%$ do calor absorvido é destinada a elevar a energia interna;
- A fração restante $\frac{\tau}{Q} = \frac{n R \Delta T}{\frac{5}{2} n R \Delta T} = \frac{2}{5} = 40\%$ é convertida em trabalho mecânico externo.

#### C) Transformação Isotérmica
Em uma evolução isotérmica, a temperatura termodinâmica do sistema é mantida invariável pelo contato contínuo com um reservatório térmico de capacidade infinita ($T = \text{constante} \implies \Delta T = 0$). Pela Lei de Joule, como a energia interna do gás ideal é dependente apenas da temperatura:
$$\Delta U = 0$$
Inserindo essa condição na Primeira Lei da Termodinâmica:
$$0 = Q - \tau \implies Q = \tau$$
Significado físico: durante uma expansão isotérmica, o gás consome calor da fonte térmica em quantidade exatamente igual ao trabalho mecânico que transfere à vizinhança. O gás atua como um canal perfeito de conversão energética em quase-equilíbrio: todo calor que entra pela base do cilindro é integralmente transmitido ao êmbolo como trabalho mecânico, preservando rigorosamente inalterada sua própria energia interna. No diagrama $p \times V$, a transformação é representada por um ramo de hipérbole equilátera regido pela lei de Boyle-Mariotte ($p \cdot V = \text{constante}$).

#### D) Transformação Adiabática
Em uma transformação adiabática, o sistema não troca calor com o meio externo em nenhuma etapa da evolução ($Q = 0$). Esse regime ocorre quando as fronteiras são termicamente isoladas (paredes adiabáticas) ou quando o processo é efetuado com extrema rapidez (como na compressão súbita da mistura ar-combustível em motores a explosão ou na propagação das ondas sonoras no ar atmosférico), impedindo o fluxo apreciável de calor por falta de tempo hábil.

Impondo $Q = 0$ na Primeira Lei da Termodinâmica:
$$\Delta U = -\tau$$
Esse resultado encerra um dos comportamentos físicos mais expressivos da matéria gasosa:
1. **Expansão adiabática ($\tau > 0$):** O gás realiza trabalho mecânico positivo sobre o meio. Como $\Delta U = -\tau$, a variação de energia interna é necessariamente negativa ($\Delta U < 0$). Consequentemente, o gás sofre um pronunciado resfriamento térmico ($\Delta T < 0$). O trabalho realizado pelo gás provém de seu próprio estoque de energia interna;
2. **Compressão adiabática ($\tau < 0$):** O meio externo realiza trabalho sobre o gás. Sendo $\tau$ negativo, temos $\Delta U = -(-|\tau|) > 0$. A energia interna do gás é forçada a aumentar, resultando em expressivo aquecimento térmico ($\Delta T > 0$).

No diagrama $p \times V$, a curva adiabática obedece à equação de Poisson ($p V^\gamma = \text{constante}$, onde $\gamma = \frac{C_p}{C_V} = \frac{5}{3} \approx 1,67$ para gás monoatômico). A curva adiabática é comprovadamente mais íngreme e decai mais abruptamente que a curva isotérmica, pois na expansão adiabática a queda simultânea de volume e de temperatura acelera o declínio da pressão.

#### E) Transformações Cíclicas
Um ciclo termodinâmico consiste em uma sequência de transformações sucessivas ao final das quais o sistema retorna exatamente ao seu estado termodinâmico inicial. Como as variáveis $(p, V, T)$ reassumem seus valores primitivos e a energia interna é uma função de estado:
$$\Delta U_{\text{ciclo}} = U_{\text{final}} - U_{\text{inicial}} = 0$$
Aplicando a Primeira Lei ao ciclo global completo:
$$Q_{\text{líquido}} = \tau_{\text{líquido}}$$
O trabalho mecânico líquido gerado ou absorvido em um ciclo termodinâmico fechado é quantitativamente idêntico à quantidade líquida de calor trocada com as fontes térmicas externas ($Q_{\text{líquido}} = Q_{\text{recebido}} - |Q_{\text{cedido}}|$). Esse corolário ratifica a impossibilidade do chamado "moto-perpétuo de primeira espécie" — dispositivo imaginário que produziria trabalho mecânico contínuo sem consumir uma quantidade rigorosamente correspondente de calor ou outra forma de energia.

---

## Exemplos (Na Prática)

### Exemplo 1: Aquecimento Isobárico com Partição Energética
**Situação-Problema:** Uma amostra constituída por $2,0 \text{ mol}$ de gás hélio (considerado um gás ideal monoatômico com $C_V = \frac{3}{2} R$ e $C_p = \frac{5}{2} R$) está confinada em um cilindro dotado de êmbolo móvel sem atrito sob pressão constante de $1,0 \times 10^5 \text{ Pa}$. O gás encontra-se inicialmente a uma temperatura $T_1 = 300 \text{ K}$ e recebe calor de uma fonte externa até atingir a temperatura final $T_2 = 500 \text{ K}$. Adote a constante universal dos gases perfeitos como $R = 8,31 \text{ J/(mol}\cdot\text{K)}$.
Determine:
a) A variação da energia interna do gás ($\Delta U$);
b) O trabalho mecânico realizado pelo gás na expansão ($\tau$);
c) A quantidade de calor absorvida pelo sistema ($Q$);
d) A proporção percentual da energia térmica absorvida que foi convertida em trabalho mecânico externo.

**Resolução Passo a Passo:**

*Passo 1: Determinação da variação de temperatura ($\Delta T$)*
$$\Delta T = T_2 - T_1 = 500 \text{ K} - 300 \text{ K} = 200 \text{ K}$$

*Passo 2: Cálculo da variação da energia interna ($\Delta U$)*
Como o hélio é monoatômico, sua energia interna depende exclusivamente de sua temperatura absoluta:
$$\Delta U = \frac{3}{2} n R \Delta T$$
Substituindo os valores conhecidos:
$$\Delta U = \frac{3}{2} \cdot (2,0 \text{ mol}) \cdot \left(8,31 \frac{\text{J}}{\text{mol}\cdot\text{K}}\right) \cdot (200 \text{ K})$$
$$\Delta U = 3 \cdot 8,31 \cdot 200 = 4.986 \text{ J}$$
A energia interna do gás aumentou em $4.986 \text{ J}$, indicando incremento substancial na velocidade quadrática média de translação dos átomos de hélio.

*Passo 3: Cálculo do trabalho mecânico ($\tau$)*
Em uma transformação isobárica sob pressão $p = \text{constante}$, o trabalho de expansão pode ser expresso diretamente em termos da temperatura através da equação de Clapeyron ($p \Delta V = n R \Delta T$):
$$\tau = p \Delta V = n R \Delta T$$
Substituindo os dados:
$$\tau = (2,0 \text{ mol}) \cdot \left(8,31 \frac{\text{J}}{\text{mol}\cdot\text{K}}\right) \cdot (200 \text{ K})$$
$$\tau = 3.324 \text{ J}$$
O trabalho é positivo ($\tau > 0$), comprovando que o gás realizou trabalho mecânico de expansão contra o êmbolo e empurrou a atmosfera externa.

*Passo 4: Cálculo da quantidade total de calor absorvido ($Q$)*
Podemos calcular o calor por dois métodos independentes para certificar a consistência física.
Pela Primeira Lei da Termodinâmica:
$$\Delta U = Q - \tau \implies Q = \Delta U + \tau$$
$$Q = 4.986 \text{ J} + 3.324 \text{ J} = 8.310 \text{ J}$$

Alternativamente, pela capacidade térmica molar a pressão constante ($C_p = \frac{5}{2} R$):
$$Q = n C_p \Delta T = (2,0) \cdot \left(\frac{5}{2} \cdot 8,31\right) \cdot (200)$$
$$Q = 5 \cdot 8,31 \cdot 200 = 8.310 \text{ J}$$
Ambos os métodos convergem rigorosamente para o mesmo valor: $Q = 8.310 \text{ J}$.

*Passo 5: Análise da partição percentual da energia*
A fração de calor convertida em trabalho mecânico útil é:
$$\eta_{\tau} = \frac{\tau}{Q} = \frac{3.324 \text{ J}}{8.310 \text{ J}} = 0,40 \implies 40\%$$
A fração de calor armazenada como energia interna é:
$$\eta_U = \frac{\Delta U}{Q} = \frac{4.986 \text{ J}}{8.310 \text{ J}} = 0,60 \implies 60\%$$
Constata-se a exata partição prevista pela teoria cinética para gases ideais monoatômicos submetidos a regimes isobáricos.

---

### Exemplo 2: Compressão Adiabática em um Cilindro Pneumático
**Situação-Problema:** Em um ensaio de compressão rápida simulando o ciclo de compressão de um cilindro pneumático, uma amostra contendo $0,50 \text{ mol}$ de ar (aproximado para comportamento de gás ideal monoatômico para fins didáticos, $C_V = \frac{3}{2} R$) a uma temperatura inicial $T_1 = 290 \text{ K}$ sofre uma compressão súbita. As paredes do cilindro são altamente isolantes e o processo ocorre com rapidez tal que a troca de calor com o meio externo é nula. A força mecânica aplicada externamente sobre o êmbolo realiza um trabalho de $1.246,5 \text{ J}$ sobre o fluido. Adote $R = 8,31 \text{ J/(mol}\cdot\text{K)}$.
Determine:
a) A quantidade de calor $Q$ trocada durante o processo;
b) O trabalho termodinâmico $\tau$ associado ao gás;
c) A variação da energia interna do gás ($\Delta U$);
d) A temperatura final atingida pelo gás ($T_2$).

**Resolução Passo a Passo:**

*Passo 1: Identificação das características do processo e do calor*
Por se tratar de uma transformação adiabática rápida em cilindro termicamente isolado:
$$Q = 0 \text{ J}$$

*Passo 2: Estabelecimento do sinal do trabalho mecânico ($\tau$)*
O enunciado informa que o meio externo realizou trabalho de $1.246,5 \text{ J}$ *sobre o gás*, acarretando diminuição de volume ($\Delta V < 0$). Na convenção termodinâmica onde $\tau$ mede o trabalho executado pelo gás sobre o exterior:
$$\tau = -1.246,5 \text{ J}$$

*Passo 3: Aplicação da Primeira Lei da Termodinâmica para encontrar $\Delta U$*
$$\Delta U = Q - \tau$$
Substituindo os valores:
$$\Delta U = 0 - (-1.246,5 \text{ J}) = +1.246,5 \text{ J}$$
A energia interna do gás aumentou em $1.246,5 \text{ J}$. Todo o trabalho mecânico injetado pela vizinhança foi forçado a converter-se integralmente em energia interna do sistema.

*Passo 4: Determinação da temperatura final ($T_2$)*
Relacionando a variação de energia interna com a variação de temperatura:
$$\Delta U = \frac{3}{2} n R \Delta T \implies \Delta T = \frac{2 \Delta U}{3 n R}$$
Inserindo os dados numéricos:
$$\Delta T = \frac{2 \cdot (1.246,5)}{3 \cdot (0,50) \cdot (8,31)} = \frac{2.493}{12,465} = 200 \text{ K}$$
Como $\Delta T = T_2 - T_1$:
$$T_2 = T_1 + \Delta T = 290 \text{ K} + 200 \text{ K} = 490 \text{ K}$$
Expressando em graus Celsius ($T_2 - 273$): o gás aqueceu de $17 \text{ °C}$ para $217 \text{ °C}$, exemplificando o princípio fundamental da ignição por compressão em motores termodinâmicos.

---

### Exemplo 3: Balanço Energético Completo em um Ciclo Termodinâmico Triangular
**Situação-Problema:** Uma máquina térmica didática opera com $1,0 \text{ mol}$ de gás ideal monoatômico segundo o ciclo termodinâmico fechado $A \to B \to C \to A$ representado no diagrama $p \times V$:
- **Estado $A$:** $p_A = 1,0 \times 10^5 \text{ Pa}$ e $V_A = 2,0 \times 10^{-2} \text{ m}^3$;
- **Estado $B$:** $p_B = 3,0 \times 10^5 \text{ Pa}$ e $V_B = 2,0 \times 10^{-2} \text{ m}^3$ (aquecimento isocórico);
- **Estado $C$:** $p_C = 1,0 \times 10^5 \text{ Pa}$ e $V_C = 6,0 \times 10^{-2} \text{ m}^3$;
- O percurso $B \to C$ é uma expansão retilínea no gráfico $p \times V$ que liga diretamente o ponto $(V_B, p_B)$ ao ponto $(V_C, p_C)$;
- O percurso $C \to A$ é uma compressão isobárica sob pressão constante $p = 1,0 \times 10^5 \text{ Pa}$ de $V_C$ até $V_A$.

Determine:
a) O trabalho termodinâmico trocado em cada uma das etapas ($\tau_{AB}$, $\tau_{BC}$, $\tau_{CA}$) e o trabalho líquido do ciclo ($\tau_{\text{ciclo}}$);
b) A variação da energia interna em cada uma das etapas ($\Delta U_{AB}$, $\Delta U_{BC}$, $\Delta U_{CA}$) e certifique o fechamento do ciclo;
c) O calor trocado em cada etapa ($Q_{AB}$, $Q_{BC}$, $Q_{CA}$) aplicando a Primeira Lei;
d) O balanço energético global do ciclo demonstrando que $Q_{\text{líquido}} = \tau_{\text{ciclo}}$.

**Resolução Passo a Passo:**

*Passo 1: Análise da Etapa $A \to B$ (Transformação Isocórica)*
- O volume permanece constante: $V_A = V_B = 2,0 \times 10^{-2} \text{ m}^3 \implies \Delta V_{AB} = 0$.
- Trabalho: $\tau_{AB} = 0 \text{ J}$.
- Variação da energia interna:
  $$\Delta U_{AB} = \frac{3}{2} (p_B V_B - p_A V_A) = \frac{3}{2} V_A (p_B - p_A)$$
  $$\Delta U_{AB} = \frac{3}{2} \cdot (2,0 \times 10^{-2}) \cdot (3,0 \times 10^5 - 1,0 \times 10^5)$$
  $$\Delta U_{AB} = \frac{3}{2} \cdot (2,0 \times 10^{-2}) \cdot (2,0 \times 10^5) = 6.000 \text{ J}$$
- Pela Primeira Lei: $Q_{AB} = \Delta U_{AB} + \tau_{AB} = 6.000 \text{ J} + 0 = 6.000 \text{ J}$ (calor absorvido da fonte quente).

*Passo 2: Análise da Etapa $B \to C$ (Expansão Linear com Decréscimo de Pressão)*
- No diagrama $p \times V$, a área sob a reta $B \to C$ delimita a figura de um trapézio retângulo delimitado pelo eixo dos volumes:
  $$\tau_{BC} = \frac{p_B + p_C}{2} \cdot (V_C - V_B)$$
  $$\tau_{BC} = \frac{3,0 \times 10^5 + 1,0 \times 10^5}{2} \cdot (6,0 \times 10^{-2} - 2,0 \times 10^{-2})$$
  $$\tau_{BC} = (2,0 \times 10^5) \cdot (4,0 \times 10^{-2}) = 8.000 \text{ J}$$
  Como houve expansão ($\Delta V > 0$), $\tau_{BC} = +8.000 \text{ J}$.
- Variação da energia interna:
  $$\Delta U_{BC} = \frac{3}{2} (p_C V_C - p_B V_B)$$
  $$p_C V_C = (1,0 \times 10^5) \cdot (6,0 \times 10^{-2}) = 6.000 \text{ J}$$
  $$p_B V_B = (3,0 \times 10^5) \cdot (2,0 \times 10^{-2}) = 6.000 \text{ J}$$
  $$\Delta U_{BC} = \frac{3}{2} (6.000 - 6.000) = 0 \text{ J}$$
  Notavelmente, embora as variáveis de estado individuais tenham mudado, o produto $p V$ nos estados $B$ e $C$ é idêntico, implicando $T_B = T_C$ e $\Delta U_{BC} = 0 \text{ J}$.
- Pela Primeira Lei: $Q_{BC} = \Delta U_{BC} + \tau_{BC} = 0 + 8.000 \text{ J} = 8.000 \text{ J}$ (calor líquido absorvido durante a expansão).

*Passo 3: Análise da Etapa $C \to A$ (Compressão Isobárica)*
- A pressão é constante a $p_C = 1,0 \times 10^5 \text{ Pa}$ e o volume decresce de $V_C$ para $V_A$:
  $$\tau_{CA} = p_C (V_A - V_C) = (1,0 \times 10^5) \cdot (2,0 \times 10^{-2} - 6,0 \times 10^{-2})$$
  $$\tau_{CA} = (1,0 \times 10^5) \cdot (-4,0 \times 10^{-2}) = -4.000 \text{ J}$$
  O trabalho é negativo porque o sistema foi comprimido pela vizinhança.
- Variação da energia interna:
  $$\Delta U_{CA} = \frac{3}{2} (p_A V_A - p_C V_C)$$
  $$p_A V_A = (1,0 \times 10^5) \cdot (2,0 \times 10^{-2}) = 2.000 \text{ J}$$
  $$\Delta U_{CA} = \frac{3}{2} (2.000 - 6.000) = \frac{3}{2} (-4.000) = -6.000 \text{ J}$$
- Pela Primeira Lei:
  $$Q_{CA} = \Delta U_{CA} + \tau_{CA} = -6.000 \text{ J} + (-4.000 \text{ J}) = -10.000 \text{ J}$$
  O calor é negativo ($Q_{CA} = -10.000 \text{ J}$), o que indica que $10.000 \text{ J}$ de calor foram rejeitados para a fonte fria.

*Passo 4: Verificação do Fechamento do Ciclo e Balanço Global*
- Variação total de energia interna no ciclo:
  $$\Delta U_{\text{ciclo}} = \Delta U_{AB} + \Delta U_{BC} + \Delta U_{CA} = 6.000 \text{ J} + 0 \text{ J} + (-6.000 \text{ J}) = 0 \text{ J}$$
  O fechamento estrito confirma com exatidão que a energia interna é uma função de estado.
- Trabalho líquido realizado no ciclo:
  $$\tau_{\text{ciclo}} = \tau_{AB} + \tau_{BC} + \tau_{CA} = 0 \text{ J} + 8.000 \text{ J} - 4.000 \text{ J} = +4.000 \text{ J}$$
  Geometricamente, a área interna do triângulo retângulo no gráfico $p \times V$ é:
  $$\text{Área} = \frac{\text{base} \cdot \text{altura}}{2} = \frac{(V_C - V_A) \cdot (p_B - p_A)}{2} = \frac{(4,0 \times 10^{-2}) \cdot (2,0 \times 10^5)}{2} = 4.000 \text{ J}$$
  Como o ciclo percorre o sentido horário, o trabalho líquido é motor e positivo ($\tau_{\text{ciclo}} = +4.000 \text{ J}$).
- Calor líquido trocado no ciclo:
  $$Q_{\text{líquido}} = Q_{AB} + Q_{BC} + Q_{CA} = 6.000 \text{ J} + 8.000 \text{ J} - 10.000 \text{ J} = +4.000 \text{ J}$$
- Balanço final da Primeira Lei:
  $$Q_{\text{líquido}} = \tau_{\text{ciclo}} = 4.000 \text{ J}$$
  A demonstração fecha o balanço com perfeita harmonia física e matemática.

---

### Exemplo 4: Comparação Crítica entre Expansão Isotérmica e Expansão Adiabática
**Situação-Problema:** Considere dois cilindros idênticos contendo massas exatamente iguais ($n \text{ mol}$) de um mesmo gás ideal monoatômico, partindo exatamente do mesmo estado termodinâmico inicial caracterizado por $(p_1, V_1, T_1)$. O gás no primeiro cilindro sofre uma expansão isotérmica reversível até dobrar de volume ($V_2 = 2 V_1$). O gás no segundo cilindro sofre uma expansão adiabática reversível também até duplicar de volume ($V_2' = 2 V_1$).
Analise conceitual e matematicamente:
a) A pressão final atingida em cada um dos processos;
b) A variação de energia interna em cada processo;
c) Em qual dos dois processos o gás realiza maior quantidade de trabalho mecânico sobre o meio externo.

**Resolução Conceitual e Dedutiva:**

*Passo 1: Análise das pressões finais*
- **Na expansão isotérmica:** Como $T = \text{constante}$, a pressão varia inversamente com o volume segundo a lei de Boyle-Mariotte ($p \cdot V = \text{constante}$):
  $$p_{\text{iso}} \cdot (2 V_1) = p_1 \cdot V_1 \implies p_{\text{iso}} = \frac{p_1}{2} = 0,50 p_1$$
- **Na expansão adiabática:** A transformação rege-se pela lei de Poisson ($p V^\gamma = \text{constante}$), onde para gás monoatômico $\gamma = \frac{5}{3} \approx 1,67$:
  $$p_{\text{ad}} \cdot (2 V_1)^{5/3} = p_1 \cdot V_1^{5/3} \implies p_{\text{ad}} = \frac{p_1}{2^{5/3}} = \frac{p_1}{2 \cdot 2^{2/3}} \approx \frac{p_1}{3,17} \approx 0,315 p_1$$
Como $0,315 p_1 < 0,50 p_1$, a pressão final no processo adiabático cai muito mais acentuadamente do que no processo isotérmico ($p_{\text{ad}} < p_{\text{iso}}$). A razão microscópica para isso reside no fato de que, além do aumento de volume afastar as moléculas das paredes, o resfriamento térmico simultâneo reduz a velocidade média das partículas, diminuindo duplamente o ímpeto e a frequência das colisões contra a fronteira.

*Passo 2: Análise da variação da energia interna*
- **Na expansão isotérmica:** A temperatura final é rigorosamente igual à inicial ($T_2 = T_1$). Pela Lei de Joule:
  $$\Delta U_{\text{iso}} = 0 \text{ J}$$
- **Na expansão adiabática:** Pela Primeira Lei ($Q = 0 \implies \Delta U = -\tau$). Como o gás se expandiu ($\Delta V > 0$), ele realizou trabalho mecânico sobre a vizinhança ($\tau_{\text{ad}} > 0$). Portanto:
  $$\Delta U_{\text{ad}} = -\tau_{\text{ad}} < 0 \text{ J}$$
O gás sofreu decréscimo efetivo de energia interna e resfriamento compulsório.

*Passo 3: Comparação dos trabalhos realizados*
Graficamente, no plano $p \times V$, a curva isotérmica e a curva adiabática partem do mesmo ponto $(V_1, p_1)$. Durante toda a expansão até $2 V_1$, a curva adiabática situa-se estritamente abaixo da curva isotérmica, pois sua inclinação é superior em módulo em todos os pontos intermediários.
Como o trabalho mecânico equivale geometricamente à área sob a curva do processo:
$$\text{Área}_{\text{iso}} > \text{Área}_{\text{ad}} \implies \tau_{\text{iso}} > \tau_{\text{ad}}$$
Fisicamente, na transformação isotérmica o sistema recebe injeção contínua de calor da fonte térmica externa ($Q = \tau_{\text{iso}}$), mantendo a agitação molecular e sustentando pressões mais elevadas ao longo do percurso. Na expansão adiabática, sem nenhuma absorção de calor ($Q = 0$), o trabalho tem que ser financiado integralmente pelo consumo da energia interna original do fluido, fazendo a pressão desabar rapidamente e resultando em menor trabalho mecânico líquido realizado.

---

## Erros Comuns

| Padrão de Erro | Explicação | Raciocínio Corretivo |
|----------------|------------|----------------------|
| Confundir calor ($Q$) com energia interna ($U$) | Dizer que "um corpo possui calor" ou que "o calor está armazenado no gás". Calor não é propriedade de substância, mas energia em trânsito motivada por desnível de temperatura (Halliday et al., 2016, p. 210). | Um corpo ou gás possui **energia interna** ($U$). O termo **calor** ($Q$) só tem sentido físico enquanto a energia está cruzando a fronteira do sistema devido a uma diferença térmica. Cessado o fluxo, o sistema apenas tem sua energia interna alterada. |
| Inverter o sinal algébrico do trabalho mecânico ($\tau$) | Tratar o trabalho como positivo em compressões e negativo em expansões, distorcendo a Primeira Lei. | Lembre-se: quando o gás se expande ($\Delta V > 0$), ele "gasta energia" para empurrar o meio externo, logo $\tau > 0$. Quando o meio esmaga o gás ($\Delta V < 0$), o exterior realiza trabalho sobre ele, logo $\tau < 0$. Em $\Delta U = Q - \tau$, a compressão ($\tau < 0$) gera $-(-|\tau|) = +|\tau|$, aumentando a energia interna. |
| Julgar que expansão adiabática não altera a temperatura porque "$Q = 0$" | Achar erroneamente que, por não haver troca de calor com o meio externo, a temperatura do gás deve permanecer invariante ($\Delta T = 0$). | Na transformação adiabática, $Q = 0$, o que obriga $\Delta U = -\tau$. Na expansão, o gás realiza trabalho positivo ($\tau > 0$) à custa da sua energia interna, que é forçada a cair ($\Delta U < 0$). Consequentemente, o gás esfria ($\Delta T < 0$). Temperatura constante só ocorre em transformações **isotérmicas**. |
| Assumir que $\Delta U$ depende do caminho da transformação | Tentar calcular a variação da energia interna integrando o caminho percorrido no gráfico $p \times V$ tal como se faz com o trabalho mecânico. | A energia interna é uma **função de estado**. Sua variação $\Delta U$ depende com exclusividade das coordenadas dos pontos inicial e final ($U_2 - U_1 = \frac{3}{2} n R \Delta T$). Se dois caminhos distintos partem do mesmo estado $A$ e chegam ao mesmo estado $B$, o $\Delta U$ será rigorosamente idêntico em ambos, embora os valores de $Q$ e $\tau$ variem de um trajeto para o outro. |
| Supor que em ciclos termodinâmicos fechados não há troca líquida de calor | Argumentar que, como $\Delta U_{\text{ciclo}} = 0$, o calor trocado com as fontes também deve ser nulo. | Em um ciclo completo, as variáveis de estado retornam ao ponto de partida ($\Delta U = 0$), mas a Primeira Lei estabelece que $Q_{\text{líquido}} = \tau_{\text{líquido}}$. Se o ciclo delimita uma área não nula no diagrama $p \times V$, trabalho mecânico foi produzido ou consumido, o que exige troca líquida equivalente de calor com as fontes térmicas. |
| Ignorar a conversão da temperatura para a escala absoluta Kelvin | Utilizar a temperatura em graus Celsius (°C) diretamente na equação de Clapeyron ou nas fórmulas de energia interna ($U = \frac{3}{2} n R T$). | A temperatura $T$ nas equações fundamentais dos gases perfeitos é estritamente termodinâmica e deve ser medida na escala absoluta Kelvin ($T_{\text{K}} = \theta_{\text{°C}} + 273,15$). Utilizar Celsius anula as proporções físicas e conduz a resultados errôneos (por exemplo, prever energia interna negativa em temperaturas subzero na escala Celsius). |

---

## Conexões Interdisciplinares

### 1. Climatologia e Meteorologia: Expansão Adiabática e Formação de Chuvas
A dinâmica atmosférica planetária é governada em larga escala por processos termodinâmicos adiabáticos regidos pela Primeira Lei. Quando uma massa de ar úmido e aquecido na superfície terrestre se eleva na troposfera — impulsionada por convecção térmica ou por barreiras orográficas montanhosas —, ela encontra camadas atmosféricas superiores de pressão gradativamente menor. 

Devido à baixa condutividade térmica do ar e à grande escala das massas gasosas, a ascensão ocorre sem troca apreciável de calor com as massas vizinhas ($Q \approx 0$). Ao se deparar com menor pressão ambiente, a parcela de ar expande-se contra a atmosfera circundante ($\tau > 0$). Pela Primeira Lei da Termodinâmica, essa expansão impõe decréscimo compulsório de energia interna ($\Delta U = -\tau < 0$), resultando em um resfriamento adiabático a uma taxa aproximada de $1 \text{ °C}$ a cada $100 \text{ metros}$ de altitude (gradiente adiabático seco) (Tipler e Mosca, 2009, p. 624). Ao atingir o ponto de orvalho, a umidade relativa do ar atinge $100\%$, provocando a condensação do vapor em gotículas líquidas que formam nuvens do tipo cúmulo-nimbos e precipitação pluvial. O fenômeno inverso ocorre no efeito Föhn (ou vento Zonda): o ar descende a sotavento das cordilheiras, sofre compressão adiabática pela maior pressão atmosférica basal ($\tau < 0$), absorve trabalho mecânico e aquece expressivamente, gerando ventos quentes e ressecados nos vales adjacentes.

### 2. Engenharia Mecânica e Mobilidade: O Ciclo de Ignição Diesel
No campo da engenharia automobilística e de transporte pesado, a Primeira Lei da Termodinâmica manifesta-se com vigor no funcionamento dos motores a combustão interna concebidos por Rudolf Diesel em 1893. Diferentemente dos motores de ciclo Otto (a gasolina e etanol), que dependem de uma centelha elétrica disparada por velas de ignição para deflagrar a combustão, os motores Diesel operam pelo princípio da **autoignição por compressão adiabática rápida** (Sears et al., 2016, p. 210).

Durante o primeiro tempo do ciclo, o cilindro aspira unicamente ar atmosférico filtrado. No segundo tempo, o êmbolo sobe rapidamente, comprimindo o ar em uma taxa volumétrica drástica que oscila tipicamente entre $16:1$ e $22:1$. Pela velocidade do evento mecânico e pelo isolamento térmico temporário do cilindro, o processo aproxima-se de uma compressão adiabática pura ($Q \approx 0$). O vultoso trabalho mecânico realizado pela biela sobre o gás ($\tau < 0$) transforma-se integralmente em elevação abrupta da energia interna do ar confinado ($\Delta U = -\tau > 0$). Essa injeção de energia eleva a temperatura do ar para além de $600 \text{ °C}$ a $800 \text{ °C}$ sob pressões superiores a $40 \text{ atm}$. No momento exato em que o êmbolo atinge o ponto morto superior, o óleo diesel é pulverizado a alta pressão na câmara por bicos injetores. Em contato com o ar superaquecido pela compressão adiabática, o combustível inflama espontaneamente sem qualquer faísca elétrica, gerando expansão gasosa potente que empurra o pistão e move locomotivas, navios e caminhões.

### 3. Fisiologia Humana e Bioenergética: O Balanço Metabólico
Embora a termodinâmica clássica tenha nascido da análise de cilindros e gases sob pistões mecânicos, a Primeira Lei da Termodinâmica aplica-se com rigor inquestionável aos sistemas biológicos e ao organismo humano (Halliday et al., 2016, p. 222). O corpo humano é um sistema termodinâmico aberto que realiza trocas contínuas de matéria e energia com o ambiente.

Em termos metabólicos, o balanço energético vital pode ser formulado através de uma adaptação direta da conservação de energia:
$$\Delta U_{\text{tecido}} = E_{\text{alimento}} - \tau_{\text{externo}} - Q_{\text{dissipado}}$$
A energia química potencial contida nas ligações covalentes dos macronutrientes ingeridos (glicose, lipídios, proteínas) é liberada nas vias oxidativas celulares (ciclo de Krebs e fosforilação oxidativa mitocondrial), atuando como o termo de entrada energética ($E_{\text{alimento}}$). Essa energia é particionada em:
- Trabalho mecânico externo ($\tau_{\text{externo}}$), exercido pelos sarcômeros da musculatura esquelética ao locomover cargas ou movimentar o esqueleto;
- Calor metabólico dissipado ($Q_{\text{dissipado}}$), gerado pela ineficiência intrínseca dos processos bioquímicos e irradiado para o meio externo por convecção, radiação e evaporação do suor para manter a homeotermia em torno de $36,5 \text{ °C}$;
- Variação do estoque interno de energia corporal ($\Delta U_{\text{tecido}}$), armazenada sob a forma de glicogênio hepático/muscular e triglicerídeos no tecido adiposo.
Quando a ingestão calórica supera a somatória do trabalho realizado e do calor dissipado, a Primeira Lei exige que $\Delta U > 0$, acumulando energia na forma de lipídios de reserva. Caso o dispêndio energético ultrapasse o aporte alimentar, $\Delta U < 0$, forçando o organismo a consumir suas reservas teciduais para suprir as demandas vitais.

### 4. Cosmologia e Astrofísica: A Expansão do Universo e a Radiação Cósmica
Na cosmologia física moderna, a Primeira Lei da Termodinâmica governa a evolução térmica do Universo desde a Grande Explosão (Big Bang). O Universo observável, considerado em grande escala como homogêneo e isotrópico (Princípio Cosmológico), pode ser modelado termodinamicamente como um sistema isolado em expansão métrica contínua do próprio espaço-tempo.

Por ser o Universo a totalidade do espaço físico, inexiste uma "vizinhança exterior" com a qual ele possa trocar calor por condução ou radiação, configurando um processo perfeitamente adiabático em escala cósmica ($Q = 0$). À medida que o fator de escala cosmológico $a(t)$ cresce e o volume espacial se expande ($\tau > 0$), o gás primordial de fótons que constituía o plasma cósmico realizou trabalho sobre a expansão do tecido espacial. Em consequência da conservação de energia descrita pela Primeira Lei ($\Delta U = -\tau < 0$), a densidade de energia da radiação decresceu e a temperatura do Universo declinou de modo inversamente proporcional ao seu raio cósmico ($T \propto \frac{1}{a}$). 

Quando os primeiros átomos neutros de hidrogênio e hélio se formaram na época da recombinação (cerca de 380 mil anos após o Big Bang), a temperatura do gás de fótons era de aproximadamente $3.000 \text{ K}$. Desde então, a expansão adiabática ininterrupta ao longo de 13,8 bilhões de anos resfriou esse banho de fótons até a temperatura atual de $2,725 \text{ K}$, detectada hoje em todas as direções do céu como a Radiação Cósmica de Fundo em Micro-ondas (CMBR).

---

## Resumo para Revisão

- **Energia Interna ($U$):** Soma de todas as energias cinéticas microscópicas (translação, rotação, vibração) e potenciais de interação das moléculas do sistema. É uma **função de estado** cujo valor depende apenas das coordenadas termodinâmicas atuais $(p, V, T)$, sendo independente da trajetória percorrida: $\Delta U = U_2 - U_1$.
- **Gás Ideal Monoatômico:** Sem forças intermoleculares, a energia potencial é nula. A energia interna depende unicamente da temperatura absoluta (Lei de Joule):
  $$U = \frac{3}{2} n R T \quad \implies \quad \Delta U = \frac{3}{2} n R \Delta T = \frac{3}{2} (p_2 V_2 - p_1 V_1)$$
- **Enunciado da Primeira Lei da Termodinâmica:** Expressão formal do Princípio da Conservação da Energia para sistemas termodinâmicos. O calor trocado divide-se entre a variação da energia interna e o trabalho mecânico:
  $$\Delta U = Q - \tau \quad \iff \quad Q = \Delta U + \tau$$
- **Convenção de Sinais Universal:**
  - $Q > 0$: calor absorvido pelo gás; $Q < 0$: calor rejeitado pelo gás; $Q = 0$: processo adiabático.
  - $\tau > 0$: expansão do gás ($\Delta V > 0$, trabalho realizado pelo gás); $\tau < 0$: compressão ($\Delta V < 0$, trabalho realizado sobre o gás); $\tau = 0$: processo isocórico ($\Delta V = 0$).
  - $\Delta U > 0$: aquecimento do gás ($\Delta T > 0$); $\Delta U < 0$: resfriamento do gás ($\Delta T < 0$); $\Delta U = 0$: temperatura invariante ($\Delta T = 0$).
- **Aplicações às Transformações Notáveis:**
  - **Isocórica ($V = \text{cte}$):** $\tau = 0 \implies \Delta U = Q_V = n C_V \Delta T$ (todo calor vira energia interna).
  - **Isobárica ($p = \text{cte}$):** $\tau = p \Delta V = n R \Delta T \implies Q_p = \Delta U + \tau = n C_p \Delta T$. Relação de Mayer: $C_p = C_V + R$. Em gás monoatômico: $60\%$ do calor vai para $\Delta U$ e $40\%$ para $\tau$.
  - **Isotérmica ($T = \text{cte}$):** $\Delta U = 0 \implies Q = \tau$ (todo calor absorvido é convertido em trabalho).
  - **Adiabática ($Q = 0$):** $\Delta U = -\tau$. Na expansão ($\tau > 0$), $\Delta U < 0$ (o gás esfria). Na compressão ($\tau < 0$), $\Delta U > 0$ (o gás esquenta).
  - **Ciclo Fechado:** Retorno ao estado inicial $\implies \Delta U_{\text{ciclo}} = 0 \implies Q_{\text{líquido}} = \tau_{\text{líquido}}$. Proíbe o moto-perpétuo de primeira espécie.
- [Próximo Objeto do Currículo: Transformações Cíclicas e Máquinas Térmicas](fis2-c08-obj3-transformacoes-ciclicas-maquinas-termicas.md)

---

## Referências

- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (Ensino Médio)**: Área de Ciências da Natureza e suas Tecnologias. Brasília: MEC/SEB, 2018. Disponível em: http://basenacionalcomum.mec.gov.br/. Acesso em: 07 out. 2026.
- HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. **Fundamentos de Física**: Gravitação, Ondas e Termodinâmica. v. 2. 10. ed. Rio de Janeiro: LTC, 2016.
- HEWITT, Paul G. **Física Conceitual**. 12. ed. Porto Alegre: Bookman, 2015.
- NUSSENZVEIG, Herch Moysés. **Curso de Física Básica**: Fluidos, Oscilações e Ondas, Calor. v. 2. 5. ed. São Paulo: Blucher, 2014.
- RAMALHO, Francisco; FERRARO, Nicolau Gilberto; TOLEDO, Paulo Antônio de. **Os Fundamentos da Física**: Termologia, Óptica e Ondas. v. 2. 11. ed. São Paulo: Moderna, 2016.
- SEARS, Francis Weston; ZEMANSKY, Mark Waldo; YOUNG, Hugh D.; FREEDMAN, Roger A. **Física II**: Termodinâmica e Ondas. 14. ed. São Paulo: Pearson Education do Brasil, 2016.
- TIPLER, Paul Allen; MOSCA, Gene. **Física para Cientistas e Engenheiros**: Mecânica, Oscilações e Ondas, Termodinâmica. v. 1. 6. ed. Rio de Janeiro: LTC, 2009.

---

> **Nota do Arquiteto:** Este e-book é 100% teórico e adota o protocolo de densificação acadêmica e microaprendizagem isolada para a modelagem RAG do LLM. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`fis2-c08-obj2-primeira-lei-termodinamica-exercicios.md`) utilizando a arquitetura da inteligência **Exercise Creator**.

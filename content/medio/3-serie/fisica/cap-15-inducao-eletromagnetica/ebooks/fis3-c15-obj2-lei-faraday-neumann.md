---
série: "3ª Série - Ensino Médio"
disciplina: "Física"
unidade_temática: "Eletromagnetismo"
objeto_de_conhecimento: "Lei da Indução de Faraday-Neumann e Força Eletromotriz Induzida"
habilidades: "EM13CNT103, EM13CNT106, EM13CNT308"
pré-requisitos: "Fluxo Magnético, Força Magnética sobre Cargas em Movimento, Corrente Elétrica e Resistência Elétrica"
nível_dificuldade: "Intermediário a Avançado"
tempo_estimado_de_leitura: "35 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Lei de Faraday-Neumann", "Força Eletromotriz Induzida", "Variação do Fluxo Magnético", "Lei de Lenz", "Condutor Móvel em Campo Magnético", "Força Magnética de Frenagem", "Balanço Energético", "Conservação da Energia"]
fonte_bibliografica: "BNCC (MEC, 2018); Ramalho, Ferraro e Toledo (2014); Halliday, Resnick e Walker (2016); Tipler e Mosca (2019); Sears, Zemansky, Young e Freedman (2016); Nussenzveig (2015); Alvarenga e Máximo (2018)"
---

# Lei da Indução de Faraday-Neumann e Força Eletromotriz Induzida

## Conceitos

### 1. O Contexto Histórico e a Descoberta da Indução Eletromagnética

No ano de 1820, o físico dinamarquês Hans Christian Oersted realizou um experimento que inaugurou uma nova era na ciência: ao aproximar uma bússola de um fio condutor percorrido por corrente elétrica contínua, constatou que a agulha imantada sofria uma deflexão imediata. Essa observação estabeleceu o primeiro vínculo empírico entre fenômenos elétricos e magnéticos, provando de forma inequívoca que correntes elétricas produzem campos magnéticos ao seu redor (Alvarenga; Máximo, 2018, p. 418).

Diante dessa descoberta, a comunidade científica internacional passou a se questionar intensamente sobre o caminho inverso: se uma corrente elétrica é capaz de gerar um campo magnético, seria o campo magnético capaz de gerar uma corrente elétrica? Durante mais de uma década, diversos físicos tentaram produzir eletricidade posicionando ímãs estáticos de grande intensidade no interior de bobinas ou circuitos condutores fixos, sempre sem obter qualquer corrente detectável (Ramalho et al., 2014, p. 248). O erro fundamental dessas tentativas residia na concepção de que a mera presença de um campo magnético bastaria para originar corrente.

A solução desse enigma foi alcançada em agosto de 1831 pelo físico e químico britânico Michael Faraday (1791–1851). Por meio de uma série de investigações experimentais brilhantes e meticulosas, Faraday percebeu que o fator determinante para a geração de eletricidade não é a intensidade bruta do campo magnético, mas sim o seu dinamismo temporal. Em seus cadernos de laboratório, Faraday registrou que o galvanômetro conectado a uma bobina condutora fechada sofria deflexão apenas em momentos específicos: quando um ímã era inserido na bobina, quando o ímã era retirado ou quando a corrente em uma bobina vizinha era ligada ou desligada (Tipler; Mosca, 2019, p. 832). Enquanto o ímã ou a bobina permaneciam absolutamente em repouso mútuo sob corrente constante, a agulha do medidor retornava com precisão à marca de zero.

Quase que simultaneamente, o físico norte-americano Joseph Henry (1797–1878) observou manifestações idênticas em experimentos independentes nos Estados Unidos. Todavia, Faraday publicou suas conclusões formalmente com primazia e desenvolveu o arcabouço conceitual baseado na ideia de "linhas de força", estabelecendo o princípio da indução eletromagnética como o pilar estrutural que viabilizou os geradores elétricos, transformadores e a distribuição industrial de energia elétrica moderna (Sears et al., 2016, p. 266).

---

### 2. Fluxo Magnético: O Pré-Requisito Geométrico Essencial

Para quantificar matematicamente a indução eletromagnética no Ensino Médio, é indispensável definir a grandeza física escalar denominada **fluxo magnético**, simbolizada pela letra grega maiúscula $\Phi$ (Phi).

Considere uma espira condutora plana delimitando uma superfície plana de área $A$, imersa em uma região de campo magnético uniforme caracterizado pelo vetor indução magnética $\vec{B}$. Definimos o vetor unitário normal $\vec{n}$, perpendicular à superfície delimitada pela espira. Seja $\theta$ o ângulo formado entre o vetor campo magnético $\vec{B}$ e a reta normal $\vec{n}$ à espira (Ramalho et al., 2014, p. 249).

O fluxo magnético $\Phi$ através dessa superfície plana é definido algebricamente pela relação:

$$\Phi = B \cdot A \cdot \cos(\theta)$$

Onde:
- $\Phi$ é o fluxo magnético através da superfície delimitada pelo condutor;
- $B$ é o módulo do vetor indução magnética;
- $A$ é a área geométrica da superfície delimitada pela espira;
- $\theta$ é o ângulo formado entre o vetor campo magnético $\vec{B}$ e o vetor normal $\vec{n}$ da superfície.

No Sistema Internacional de Unidades (SI), a unidade de medida do fluxo magnético é o **Weber** ($\text{Wb}$), em homenagem ao físico alemão Wilhelm Eduard Weber. Analisando as grandezas envolvidas na equação, obtemos a relação dimensional direta:

$$1\text{ Wb} = 1\text{ T} \cdot \text{m}^2 = 1\text{ V} \cdot \text{s}$$

#### Casos Notáveis de Orientação Angular:
1. **Linhas de campo perpendiculares ao plano da espira (paralelas à normal):** Quando o vetor $\vec{B}$ é perpendicular à superfície da espira, ele é paralelo à normal $\vec{n}$, resultando em $\theta = 0^\circ$. Como $\cos(0^\circ) = 1$, o fluxo magnético atinge seu valor máximo positivo:
   $$\Phi_{\text{máx}} = B \cdot A$$

2. **Linhas de campo paralelas ao plano da espira (perpendiculares à normal):** Quando as linhas de indução rasam o plano da espira sem atravessá-la, o ângulo entre $\vec{B}$ e a normal $\vec{n}$ é $\theta = 90^\circ$. Como $\cos(90^\circ) = 0$, nenhuma linha intercepta a superfície delimitada:
   $$\Phi = 0$$

3. **Linhas de campo antiparalelas à normal:** Se o vetor campo magnético $\vec{B}$ possui sentido oposto ao vetor normal escolhido, temos $\theta = 180^\circ$. Como $\cos(180^\circ) = -1$, o fluxo magnético assume valor negativo:
   $$\Phi = -B \cdot A$$

#### As Três Maneiras de Produzir Variação de Fluxo Magnético:
A variação do fluxo magnético $\Delta \Phi = \Phi_{\text{final}} - \Phi_{\text{inicial}}$ em um intervalo de tempo finito $\Delta t = t_{\text{final}} - t_{\text{inicial}}$ pode ser obtida por meio de três processos físicos distintos (Halliday et al., 2016, p. 261):
1. **Variação temporal da intensidade do campo magnético ($\Delta B \neq 0$):** Ocorre quando aproximamos ou afastamos um ímã da espira, ou quando alteramos a corrente elétrica que alimenta um eletroímã próximo.
2. **Variação temporal da área útil da espira imersa no campo ($\Delta A \neq 0$):** Ocorre quando uma espira é comprimida, distendida ou quando um condutor retilíneo móvel desliza sobre trilhos, alterando as dimensões geométricas do circuito sob o campo.
3. **Variação temporal da orientação angular ($\Delta \theta \neq 0$):** Ocorre quando a espira gira em torno de um eixo perpendicular às linhas de indução, alterando continuamente o valor de $\cos(\theta)$. Este é o princípio de operação dos alternadores de usinas hidroelétricas e eólicas.

---

### 3. A Lei da Indução de Faraday-Neumann

A sistematização matemática quantitativa das observações de Faraday foi desenvolvida em 1845 pelo físico e matemático alemão Franz Ernst Neumann (1798–1895). Neumann estabeleceu que a intensidade da força eletromotriz induzida em um circuito é diretamente proporcional à rapidez com que ocorre a variação do fluxo magnético que enlaça esse circuito ao longo do tempo (Nussenzveig, 2015, p. 182).

No escopo da Física do Ensino Médio, trabalhamos com a formulação algébrica que relaciona grandezas médias ao longo de um intervalo de tempo finito $\Delta t$. A **Lei de Faraday-Neumann** para uma espira condutora simples é expressa pela equação:

$$\mathcal{E}_{\text{méd}} = -\frac{\Delta \Phi}{\Delta t}$$

Em que:
- $\mathcal{E}_{\text{méd}}$ é a força eletromotriz induzida média gerada no circuito (medida em volts, $\text{V}$);
- $\Delta \Phi = \Phi_2 - \Phi_1$ é a variação escalar do fluxo magnético através do circuito (medida em webers, $\text{Wb}$);
- $\Delta t = t_2 - t_1$ é a duração do intervalo de tempo no qual ocorre a variação (medida em segundos, $\text{s}$).

Frequentemente, em análises escalares onde nos concentramos primordialmente na magnitude da tensão elétrica gerada, utilizamos a expressão em módulo:

$$|\mathcal{E}_{\text{méd}}| = \frac{|\Delta \Phi|}{\Delta t}$$

#### Bobinas e Solenoides com Múltiplas Espiras:
Quando o circuito elétrico é constituído não por uma única espira isolada, mas por um enrolamento composto por $N$ espiras condutoras idênticas, justapostas e associadas em série (como em uma bobina ou em um solenoide longo), a variação do fluxo magnético ocorre simultaneamente através de cada uma das $N$ espiras. Pelo princípio de superposição e associação em série de geradores, as forças eletromotrizes geradas em cada espira se somam algebricamente (Sears et al., 2016, p. 270):

$$\mathcal{E}_{\text{méd}} = -N \frac{\Delta \Phi}{\Delta t}$$

$$|\mathcal{E}_{\text{méd}}| = N \frac{|\Delta \Phi|}{\Delta t}$$

Essa formulação explica por que bobinas industriais e transformadores utilizam centenas ou milhares de voltas de fio condutor esmaltado: para multiplicar linearmente a força eletromotriz induzida aproveitável mesmo a partir de taxas modestas de variação de fluxo magnético.

---

### 4. A Lei de Lenz e o Significado Físico do Sinal Negativo

O sinal negativo presente na Lei de Faraday-Neumann possui uma profunda significação física e expressa a chamada **Lei de Lenz**, formulada em 1834 pelo físico russo Heinrich Friedrich Emil Lenz (1804–1865).

#### Enunciado da Lei de Lenz:
> *"O sentido da corrente elétrica induzida em um circuito fechado é tal que o campo magnético criado por ela se opõe à variação do fluxo magnético indutor que lhe deu origem."* (Ramalho et al., 2014, p. 250).

A Lei de Lenz representa uma verdadeira "inércia magnética" e constitui uma manifestação direta e indispensável do **Princípio da Conservação da Energia** no domínio eletromagnético (Tipler; Mosca, 2019, p. 835). O circuito elétrico nunca "facilita" ou amplifica a perturbação imposta pelo agente externo; ao contrário, ele reage gerando grandezas induzidas que tentam preservar a configuração magnética original.

#### Análise Sistemática dos Dois Cenários Fundamentais:
1. **Aumento do fluxo magnético externo ($\Delta \Phi > 0$):**
   - Se o fluxo magnético indutor que atravessa a espira está aumentando com o tempo (por exemplo, quando o polo norte de um ímã é aproximado da face da espira), a natureza responde criando uma corrente induzida cujo campo magnético próprio ($\vec{B}_{\text{ind}}$) possui **sentido oposto** ao campo magnético indutor externo ($\vec{B}_{\text{ext}}$).
   - O campo induzido em oposição age no sentido de reduzir o fluxo total resultante, contrariando o crescimento imposto.
   - Consequentemente, a face da espira voltada para o ímã adquire polaridade magnética de mesmo nome (norte contra norte), gerando uma força magnética de repulsão que freia a aproximação do ímã.

2. **Diminuição do fluxo magnético externo ($\Delta \Phi < 0$):**
   - Se o fluxo magnético indutor que atravessa a espira está diminuindo com o tempo (por exemplo, quando o polo norte do ímã é afastado da espira), a corrente induzida circula em um sentido tal que seu campo magnético próprio ($\vec{B}_{\text{ind}}$) possui o **mesmo sentido** do campo externo ($\vec{B}_{\text{ext}}$).
   - O campo induzido reforça o campo original em declínio, tentando impedir a queda do fluxo total.
   - Como resultado, a face da espira adquire polaridade contrária à do polo que se afasta (polo sul atraindo o polo norte em fuga), criando uma força magnética atrativa que busca impedir o afastamento do ímã.

Para determinar formalmente o sentido de circulação da corrente elétrica induzida na espira, aplica-se a **Regra da Mão Direita**: posiciona-se o polegar da mão direita apontando no sentido do vetor campo magnético induzido $\vec{B}_{\text{ind}}$ (determinado previamente pela Lei de Lenz) e fecham-se os quatro dedos restantes. O sentido de encurvamento dos dedos indicará com precisão o sentido de circulação da corrente induzida $i_{\text{ind}}$ no anel ou espira condutora (Alvarenga; Máximo, 2018, p. 429).

---

### 5. Força Eletromotriz Induzida Motora em Condutores Retilíneos Móveis

Um dos modelos físicos mais férteis e didáticos do Eletromagnetismo no Ensino Médio é o estudo de um condutor metálico retilíneo que se desloca no interior de um campo magnético uniforme. Esse sistema permite compreender a indução eletromagnética sob dois prismas teóricos rigorosamente complementares: a variação de área na Lei de Faraday e a ação microscópica da Força Magnética de Lorentz sobre elétrons livres (Sears et al., 2016, p. 272).

Considere um circuito composto por dois trilhos condutores metálicos retilíneos, paralelos, horizontais e de resistência elétrica desprezível, separados por uma distância fixa $L$. Em uma das extremidades, os trilhos são conectados a um resistor fixo de resistência elétrica $R$. Sobre os trilhos, apoia-se perpendicularmente uma barra condutora retilínea de comprimento útil $L$, com atrito desprezível. Todo o dispositivo está imerso em uma região de campo magnético uniforme de vetor indução $\vec{B}$, cujas linhas são perpendiculares ao plano dos trilhos (digamos, apontando verticalmente para fora do plano do papel).

Se a barra móvel é deslocada para a direita por um agente mecânico externo com velocidade vetorial constante $\vec{v}$ (perpendicular ao seu próprio comprimento e perpendicular ao campo magnético $\vec{B}$), estabelece-se no circuito fechado uma diferença de potencial induzida, denominada **força eletromotriz motora** ou **cinética**.

Podemos deduzir o valor dessa força eletromotriz por dois caminhos puramente algébricos:

#### Dedução 1: Por Variação Temporal de Área (Perspectiva Macroscópica de Faraday)
À medida que a barra se desloca com velocidade constante $v$, a área delimitada pelo circuito retangular condutor aumenta continuamente. Em um intervalo de tempo finito $\Delta t$, a barra percorre uma distância escalar $\Delta x$ dada pelo movimento uniforme da Cinemática:

$$\Delta x = v \cdot \Delta t$$

A variação de área da superfície do circuito no intervalo de tempo $\Delta t$ é dada pela área do retângulo acrescido:

$$\Delta A = L \cdot \Delta x = L \cdot (v \cdot \Delta t)$$

Como as linhas do campo magnético $\vec{B}$ são estritamente perpendiculares à superfície do circuito ($\theta = 0^\circ$ em relação à normal, portanto $\cos(0^\circ) = 1$), a correspondente variação do fluxo magnético que atravessa a malha fechada é:

$$\Delta \Phi = B \cdot \Delta A = B \cdot (L \cdot v \cdot \Delta t)$$

Aplicando a Lei de Faraday-Neumann em módulo para calcular a força eletromotriz induzida média (que, sendo a velocidade constante, coincide ponto a ponto com o valor instantâneo):

$$\mathcal{E} = \frac{\Delta \Phi}{\Delta t} = \frac{B \cdot L \cdot v \cdot \Delta t}{\Delta t}$$

Cancelando o fator temporal $\Delta t$ no numerador e no denominador, obtemos a fórmula fundamental da f.e.m. motora:

$$\mathcal{E} = B \cdot L \cdot v$$

Em que:
- $\mathcal{E}$ é a força eletromotriz induzida motora (em volts, $\text{V}$);
- $B$ é o módulo da indução magnética do campo uniforme (em teslas, $\text{T}$);
- $L$ é o comprimento útil do condutor que intercepta o campo (em metros, $\text{m}$);
- $v$ é a velocidade linear com que o condutor se desloca perpendicularmente a $\vec{B}$ (em metros por segundo, $\text{m/s}$).

#### Dedução 2: Pela Ação da Força Magnética sobre Elétrons Livres (Perspectiva Microscópica de Lorentz)
Quando a barra metálica se move com velocidade $\vec{v}$ perpendicular ao campo magnético $\vec{B}$, todos os seus portadores de carga livres (elétrons de condução) participam desse movimento coletivo com a mesma velocidade $\vec{v}$.

Cada portador de carga elétrica $q$ imerso no campo magnético experimenta uma força magnética de Lorentz dada por:

$$F_{\text{mag}} = |q| \cdot v \cdot B \cdot \operatorname{sen}(90^\circ) = |q| \cdot v \cdot B$$

Pela regra da mão esquerda (ou regra da palma), essa força magnética direciona os portadores de carga ao longo do eixo longitudinal da barra (de comprimento $L$). As cargas sofrem separação eletrostática: uma extremidade da barra acumula excesso de cargas de um sinal, enquanto a outra extremidade fica com carência equivalente, criando uma diferença de potencial elétrico entre seus terminais (Halliday et al., 2016, p. 265).

O trabalho mecânico $W$ realizado pela força magnética para deslocar a carga $q$ ao longo de todo o comprimento $L$ da barra é:

$$W = F_{\text{mag}} \cdot L = (|q| \cdot v \cdot B) \cdot L$$

Por definição termodinâmica e eletrodinâmica de Ensino Médio, a força eletromotriz $\mathcal{E}$ é o trabalho realizado por unidade de carga elétrica transportada entre os polos:

$$\mathcal{E} = \frac{W}{|q|} = \frac{|q| \cdot v \cdot B \cdot L}{|q|} = B \cdot L \cdot v$$

As duas deduções, partindo de premissas inteiramente distintas (uma baseada na taxa macroscópica de fluxo magnético e outra baseada na mecânica newtoniana de partículas sob força magnética), convergem com exatidão matemática para a mesma relação: $\mathcal{E} = B \cdot L \cdot v$.

---

### 6. Corrente Induzida, Força Magnética de Frenagem e a Rigorosa Conservação da Energia

Uma vez estabelecida a força eletromotriz induzida $\mathcal{E}$ no circuito condutor fechado, cuja resistência elétrica total é $R$, podemos calcular a corrente elétrica induzida $i$ aplicando a Primeira Lei de Ohm (Ramalho et al., 2014, p. 252):

$$i = \frac{\mathcal{E}}{R} = \frac{B \cdot L \cdot v}{R}$$

#### A Força Magnética de Frenagem (Decorrente da Lei de Lenz):
Agora que o condutor móvel de comprimento $L$ é percorrido por uma corrente elétrica real $i$ e encontra-se imerso no campo magnético $\vec{B}$, ele passa a sofrer uma nova ação física: a força magnética sobre condutores retilíneos percorridos por corrente (expressa pela conhecida fórmula $F = B \cdot i \cdot L \cdot \operatorname{sen}\theta$):

$$F_{\text{mag}} = B \cdot i \cdot L$$

Substituindo a expressão da corrente induzida $i = \frac{B \cdot L \cdot v}{R}$ nessa equação:

$$F_{\text{mag}} = B \cdot \left(\frac{B \cdot L \cdot v}{R}\right) \cdot L$$

Agrupando os termos semelhantes, obtemos a fórmula algébrica fechada para a magnitude da força magnética que atua sobre o condutor móvel:

$$F_{\text{mag}} = \frac{B^2 \cdot L^2 \cdot v}{R}$$

Ao aplicarmos a regra da mão esquerda ou a regra da mão direita espalmada para identificar a direção e o sentido dessa força magnética, constatamos um fato notável: o vetor $\vec{F}_{\text{mag}}$ aponta **rigorosamente no sentido oposto** ao vetor velocidade $\vec{v}$ da barra. Trata-se de uma força de frenagem magnética.

Se a barra fosse simplesmente abandonada com velocidade inicial $v_0$ sem a atuação de nenhuma outra força externa, a força magnética de frenagem provocaria uma desaceleração contínua até o repouso absoluto da barra, convertendo toda a sua energia cinética original em energia térmica no resistor por efeito Joule.

#### Ação do Agente Externo e Balanço Rigoroso de Potência:
Para manter a barra condutora deslocando-se em regime estacionário, ou seja, em Movimento Retilíneo Uniforme (MRU) com velocidade vetorial constante $\vec{v}$, a Primeira Lei de Newton (Princípio da Inércia) exige que a força resultante sobre a barra seja identicamente nula. Portanto, um operador mecânico ou agente externo deve aplicar continuamente sobre a barra uma força motora externa $\vec{F}_{\text{ext}}$, paralela ao movimento e orientada no sentido de $\vec{v}$, cujo módulo compense com exatidão a força magnética de frenagem:

$$F_{\text{ext}} = F_{\text{mag}} = \frac{B^2 \cdot L^2 \cdot v}{R}$$

Calculamos a taxa com que esse agente mecânico externo realiza trabalho, isto é, a **potência mecânica fornecida** ao sistema:

$$P_{\text{mec}} = F_{\text{ext}} \cdot v = \left(\frac{B^2 \cdot L^2 \cdot v}{R}\right) \cdot v$$

Multiplicando os fatores de velocidade, temos:

$$P_{\text{mec}} = \frac{B^2 \cdot L^2 \cdot v^2}{R}$$

Por outro lado, a circulação da corrente elétrica induzida $i$ através do resistor de resistência $R$ provoca aquecimento contínuo por colisão dos elétrons contra a rede cristalina do metal (Efeito Joule). A taxa com que essa energia elétrica é transformada e dissipada na forma de calor, isto é, a **potência térmica dissipada**, é calculada pela expressão clássica da Eletrodinâmica:

$$P_{\text{disp}} = R \cdot i^2$$

Substituindo na expressão de potência dissipada o valor da corrente elétrica induzida $i = \frac{B \cdot L \cdot v}{R}$:

$$P_{\text{disp}} = R \cdot \left(\frac{B \cdot L \cdot v}{R}\right)^2 = R \cdot \frac{B^2 \cdot L^2 \cdot v^2}{R^2}$$

Simplificando o fator de resistência $R$ do numerador com uma unidade de $R$ do denominador:

$$P_{\text{disp}} = \frac{B^2 \cdot L^2 \cdot v^2}{R}$$

#### Conclusão Epistemológica sobre a Conservação da Energia:
Comparando membro a membro as duas expressões finais obtidas exclusivamente com a álgebra do Ensino Médio, constatamos uma identidade física perfeita e incondicional:

$$P_{\text{mec}} = P_{\text{disp}}$$

A potência mecânica injetada pelo operador externo para vencer a oposição magnética é **rigorosamente idêntica** à potência elétrica dissipada por efeito Joule no resistor condutor (Tipler; Mosca, 2019, p. 838).

Essa demonstração comprova que a indução eletromagnética e a Lei de Lenz não são regras empíricas arbitrárias, mas salvaguardas universais da Primeira Lei da Termodinâmica. Suponhamos, por redução ao absurdo, que a Lei de Lenz operasse com sinal oposto: o campo magnético induzido teria o mesmo sentido da perturbação externa, gerando uma força magnética orientada a favor da velocidade. Isso faria a barra acelerar espontaneamente sem consumo de trabalho externo; com maior velocidade, geraria mais corrente, o que aumentaria ainda mais a força aceleradora, criando uma quantidade infinita de energia cinética e elétrica a partir do nada. A inexistência de motos-perpétuos na natureza impõe com rigor inabalável o sinal negativo de Faraday-Neumann e Lenz (Brasil, 2018, p. 556).

---

## Exemplos (Na Prática)

### Estudo de Caso 1: Variação de Campo Magnético em Bobina Multiespiras e Carga Transportada

Uma bobina circular plana, constituída por $N = 400$ espiras justapostas de fio condutor de cobre, possui raio geométrico médio de $r = 10\text{ cm} = 0{,}10\text{ m}$. A bobina encontra-se fixada em repouso sobre uma mesa de laboratório, de modo que seu plano é estritamente perpendicular às linhas de indução de um campo magnético uniforme criado por um eletroímã. A resistência elétrica total de todo o circuito da bobina (fio condutor e medidores) é de $R = 8{,}0\ \Omega$.

O eletroímã é ajustado de modo que o módulo do campo magnético decresce de maneira uniforme a partir de um valor inicial $B_1 = 0{,}60\text{ T}$ até um valor final $B_2 = 0{,}10\text{ T}$, em um intervalo de tempo de $\Delta t = 0{,}20\text{ s}$. Adote a aproximação $\pi \approx 3{,}14$.

Deseja-se determinar:
a) A área de cada espira e a variação do fluxo magnético através de uma única espira;
b) A força eletromotriz induzida média na bobina;
c) A intensidade da corrente elétrica média induzida no circuito;
d) A quantidade total de carga elétrica líquida que atravessou a seção transversal do fio condutor durante o processo de redução do campo;
e) A energia total dissipada na forma de calor por efeito Joule durante o intervalo.

#### Resolução Passo a Passo:

**Etapa 1: Cálculo da área da espira e da variação do fluxo magnético ($\Delta \Phi$)**
Como a espira é circular, sua área plana $A$ é dada pela fórmula geométrica do círculo:
$$A = \pi \cdot r^2 = 3{,}14 \cdot (0{,}10\text{ m})^2 = 3{,}14 \cdot 0{,}010\text{ m}^2 = 0{,}0314\text{ m}^2$$

Sendo o plano da espira perpendicular às linhas de indução magnética, o vetor normal $\vec{n}$ da superfície é paralelo às linhas de campo $\vec{B}$, logo o ângulo entre eles é $\theta = 0^\circ$ e $\cos(0^\circ) = 1$.

O fluxo magnético inicial através de uma espira é:
$$\Phi_1 = B_1 \cdot A \cdot \cos(0^\circ) = 0{,}60\text{ T} \cdot 0{,}0314\text{ m}^2 \cdot 1 = 0{,}01884\text{ Wb}$$

O fluxo magnético final através de uma espira é:
$$\Phi_2 = B_2 \cdot A \cdot \cos(0^\circ) = 0{,}10\text{ T} \cdot 0{,}0314\text{ m}^2 \cdot 1 = 0{,}00314\text{ Wb}$$

A variação de fluxo magnético $\Delta \Phi$ em uma espira é:
$$\Delta \Phi = \Phi_2 - \Phi_1 = 0{,}00314\text{ Wb} - 0{,}01884\text{ Wb} = -0{,}01570\text{ Wb}$$
O sinal negativo indica que houve uma diminuição de $0{,}0157\text{ Wb}$ no fluxo magnético enlaçado.

**Etapa 2: Determinação da força eletromotriz média induzida ($\mathcal{E}_{\text{méd}}$)**
Aplicando a Lei de Faraday-Neumann para a associação de $N = 400$ espiras associadas em série:
$$\mathcal{E}_{\text{méd}} = -N \frac{\Delta \Phi}{\Delta t} = -400 \cdot \left(\frac{-0{,}01570\text{ Wb}}{0{,}20\text{ s}}\right)$$

Multiplicando os sinais negativos, o valor resulta positivo:
$$\mathcal{E}_{\text{méd}} = 400 \cdot 0{,}0785\text{ V} = 31{,}4\text{ V}$$
Portanto, a força eletromotriz induzida média nos terminais da bobina é de $31{,}4\text{ V}$.

**Etapa 3: Cálculo da intensidade média da corrente induzida ($i$)**
Aplicando a Primeira Lei de Ohm ao circuito fechado com resistência total $R = 8{,}0\ \Omega$:
$$i = \frac{\mathcal{E}_{\text{méd}}}{R} = \frac{31{,}4\text{ V}}{8{,}0\ \Omega} = 3{,}925\text{ A}$$
A intensidade média da corrente elétrica que circula pela bobina durante o intervalo de tempo é de aproximadamente $3{,}93\text{ A}$. Pela Lei de Lenz, essa corrente circula em um sentido tal que gera um campo magnético induzido apontando no mesmo sentido do campo original, visando compensar a sua redução.

**Etapa 4: Quantidade total de carga elétrica líquida deslocada ($\Delta q$)**
Da definição elementar de corrente elétrica média na Eletrodinâmica, temos:
$$i = \frac{\Delta q}{\Delta t} \implies \Delta q = i \cdot \Delta t$$
Substituindo os valores calculados:
$$\Delta q = 3{,}925\text{ A} \cdot 0{,}20\text{ s} = 0{,}785\text{ C}$$

*Destaque Teórico Fundamental (A Lei de Felici):*
Observe que podemos deduzir algebricamente uma expressão direta para a carga induzida combinando Faraday e Ohm:
$$\Delta q = i \cdot \Delta t = \left(\frac{|\mathcal{E}_{\text{méd}}|}{R}\right) \cdot \Delta t = \frac{N \frac{|\Delta \Phi|}{\Delta t}}{R} \cdot \Delta t = \frac{N \cdot |\Delta \Phi|}{R}$$
Note que o intervalo de tempo $\Delta t$ é cancelado! Isso significa que a quantidade total de carga líquida que circula em uma bobina durante uma variação de fluxo magnético depende **exclusivamente da variação total de fluxo ($\Delta \Phi$) e da resistência ($R$)**, sendo totalmente independente da velocidade ou do tempo levado para realizar a operação. Essa propriedade notável é a base de funcionamento dos galvanômetros balísticos utilizados para medição de campos magnéticos (Nussenzveig, 2015, p. 185).

Calculando pela Lei de Felici para conferência:
$$\Delta q = \frac{400 \cdot 0{,}01570\text{ Wb}}{8{,}0\ \Omega} = \frac{6{,}28}{8{,}0} = 0{,}785\text{ C}$$
O resultado coincide perfeitamente.

**Etapa 5: Cálculo da energia dissipada por efeito Joule ($E_{\text{diss}}$)**
A potência elétrica média dissipada no resistor é:
$$P_{\text{disp}} = R \cdot i^2 = 8{,}0\ \Omega \cdot (3{,}925\text{ A})^2 = 8{,}0 \cdot 15{,}4056\text{ W} \approx 123{,}245\text{ W}$$
A energia total dissipada na forma de calor durante os $\Delta t = 0{,}20\text{ s}$ é dada por:
$$E_{\text{diss}} = P_{\text{disp}} \cdot \Delta t = 123{,}245\text{ W} \cdot 0{,}20\text{ s} \approx 24{,}65\text{ J}$$
Durante o processo, cerca de $24{,}65\text{ joules}$ de energia magnética armazenada no sistema foram transformados em energia térmica.

---

### Estudo de Caso 2: Barra Deslizante sobre Trilhos e Demonstração Numérica da Conservação da Energia

Dois trilhos condutores metálicos retilíneos, sem resistência elétrica apreciável, estão assentados horizontalmente e paralelamente entre si, separados por uma distância útil $L = 0{,}50\text{ m}$. Em uma de suas extremidades, os trilhos encontram-se conectados eletricamente a um resistor comercial de resistência fixa $R = 2{,}5\ \Omega$. O arranjo experimental está submetido a um campo magnético uniforme vertical, de módulo $B = 0{,}80\text{ T}$, apontando perpendicularmente para fora do plano horizontal da bancada.

Sobre esses trilhos, uma barra condutora retilínea de cobre de massa $m = 0{,}20\text{ kg}$ e comprimento $L = 0{,}50\text{ m}$ (com resistência interna desprezível) pode mover-se sem qualquer atrito mecânico. Um motor linear externo puxa a barra para a direita com velocidade vetorial constante de módulo $v = 5{,}0\text{ m/s}$.

Deseja-se determinar passo a passo:
a) A força eletromotriz induzida gerada no circuito;
b) O sentido de circulação da corrente induzida na malha e a polaridade elétrica da barra móvel;
c) A intensidade da corrente elétrica induzida;
d) A intensidade, a direção e o sentido da força magnética que atua sobre a barra móvel;
e) A força motora externa necessária para garantir o movimento uniforme;
f) A potência mecânica desenvolvida pelo motor externo e a potência térmica dissipada no resistor, comprovando algebricamente e numericamente o balanço de energia.

#### Resolução Passo a Passo:

**Etapa 1: Cálculo da força eletromotriz induzida motora ($\mathcal{E}$)**
Como a velocidade $v$, o comprimento $L$ da barra e as linhas do campo magnético $B$ são mutuamente ortogonais entre si, aplicamos diretamente a fórmula da f.e.m. motora:
$$\mathcal{E} = B \cdot L \cdot v = 0{,}80\text{ T} \cdot 0{,}50\text{ m} \cdot 5{,}0\text{ m/s} = 2{,}0\text{ V}$$
Portanto, a força eletromotriz motora gerada entre os extremos da barra é de $2{,}0\text{ volts}$.

**Etapa 2: Determinação do sentido da corrente induzida e polaridade**
- À medida que a barra se desloca para a direita, a área do retângulo formado pelo resistor, pelos trilhos e pela barra está aumentando ($\Delta A > 0$).
- Consequentemente, o fluxo magnético do campo externo apontando para fora da bancada está aumentando ($\Delta \Phi > 0$).
- Pela Lei de Lenz, a corrente induzida no circuito fechado deve gerar um campo magnético induzido ($\vec{B}_{\text{ind}}$) que se oponha a esse aumento, ou seja, $\vec{B}_{\text{ind}}$ deve apontar **para dentro da bancada**.
- Aplicando a Regra da Mão Direita: apontando o polegar direito para dentro da bancada (sentido de $\vec{B}_{\text{ind}}$), os dedos curvam-se no **sentido horário**.
- Logo, a corrente induzida circula no sentido horário: ao longo dos trilhos, desce pela barra condutora móvel (de cima para baixo no diagrama) e sobe pelo resistor $R$.
- Como a barra móvel atua como um gerador de f.e.m. para o circuito externo, o ponto por onde a corrente sai no circuito externo é o seu polo positivo. Portanto, o terminal inferior da barra comporta-se como polo positivo ($+$) e o terminal superior como polo negativo ($-$).

**Etapa 3: Cálculo da corrente induzida ($i$)**
Pela Primeira Lei de Ohm aplicada ao circuito fechado:
$$i = \frac{\mathcal{E}}{R} = \frac{2{,}0\text{ V}}{2{,}5\ \Omega} = 0{,}80\text{ A}$$
A corrente que percorre continuamente a barra e o resistor vale $0{,}80\text{ ampères}$.

**Etapa 4: Cálculo da força magnética sobre a barra móvel ($F_{\text{mag}}$)**
A barra condutora percorrida pela corrente induzida $i = 0{,}80\text{ A}$ no seio do campo magnético externo $B = 0{,}80\text{ T}$ experimenta uma força magnética de frenagem:
$$F_{\text{mag}} = B \cdot i \cdot L = 0{,}80\text{ T} \cdot 0{,}80\text{ A} \cdot 0{,}50\text{ m} = 0{,}32\text{ N}$$
- *Sentido da força magnética:* Aplicando a regra da mão esquerda para o condutor (campo apontando para fora da bancada, corrente orientada para baixo), o polegar aponta **para a esquerda**.
- Constata-se fisicamente que $\vec{F}_{\text{mag}}$ aponta para a esquerda, ou seja, em sentido estritamente contrário à velocidade $\vec{v}$ (que é orientada para a direita). A força magnética atua inequivocamente como uma força de frenagem resistiva.

Utilizando a fórmula direta deduzida na seção de conceitos para verificação:
$$F_{\text{mag}} = \frac{B^2 \cdot L^2 \cdot v}{R} = \frac{(0{,}80)^2 \cdot (0{,}50)^2 \cdot 5{,}0}{2{,}5} = \frac{0{,}64 \cdot 0{,}25 \cdot 5{,}0}{2{,}5} = \frac{0{,}80}{2{,}5} = 0{,}32\text{ N}$$
Os valores calculados convergem exatamente para $0{,}32\text{ newtons}$.

**Etapa 5: Determinação da força externa necessária ($F_{\text{ext}}$)**
Para que a barra permaneça se deslocando em movimento retilíneo uniforme com velocidade constante de $5{,}0\text{ m/s}$, a força resultante sobre ela deve ser nula ($\Sigma \vec{F} = \vec{0}$).
Logo, o motor externo deve aplicar uma força para a direita cujo módulo satisfaça:
$$F_{\text{ext}} = F_{\text{mag}} = 0{,}32\text{ N}$$

**Etapa 6: Balanço de potência mecânica vs potência elétrica dissipada**
- Potência mecânica fornecida continuamente pelo motor externo:
  $$P_{\text{mec}} = F_{\text{ext}} \cdot v = 0{,}32\text{ N} \cdot 5{,}0\text{ m/s} = 1{,}60\text{ W}$$
- Potência elétrica convertida em calor por efeito Joule no resistor:
  $$P_{\text{disp}} = R \cdot i^2 = 2{,}5\ \Omega \cdot (0{,}80\text{ A})^2 = 2{,}5 \cdot 0{,}64\text{ W} = 1{,}60\text{ W}$$
- Constatamos algebricamente e numericamente:
  $$P_{\text{mec}} = 1{,}60\text{ W} = P_{\text{disp}} = 1{,}60\text{ W}$$
Cada fração de energia mecânica realizada pelo motor contra a força magnética de oposição de Lenz é transformada instantaneamente em energia elétrica e transferida para o ambiente sob a forma de energia térmica no resistor.

---

### Estudo de Caso 3: Rotação de Espira em Campo Magnético Uniforme (Fundamento do Alternador)

Uma espira retangular rígida, cujas dimensões geométricas são $a = 0{,}20\text{ m}$ de largura por $b = 0{,}30\text{ m}$ de comprimento, está montada em um eixo de rotação situado em seu plano médio. A espira encontra-se imersa em uma região onde existe um campo magnético uniforme de módulo $B = 0{,}50\text{ T}$, cujas linhas são horizontais e paralelas ao plano da mesa.

Inicialmente, a espira está orientada de tal forma que o seu plano é perpendicular às linhas de campo magnético, e o vetor normal $\vec{n}$ aponta no mesmo sentido de $\vec{B}$ ($\theta_1 = 0^\circ$). Em seguida, por ação mecânica externa, a espira é girada em torno de seu eixo com velocidade angular constante até completar uma rotação de $90^\circ$ ($\theta_2 = 90^\circ$), gastando um intervalo de tempo de $\Delta t_A = 0{,}040\text{ s}$.

Em uma segunda etapa, o giro prossegue de $\theta_2 = 90^\circ$ até $\theta_3 = 180^\circ$ (meia-volta completa em relação à posição inicial), em um intervalo idêntico de $\Delta t_B = 0{,}040\text{ s}$. A resistência elétrica do circuito da espira é de $R = 1{,}5\ \Omega$.

Deseja-se determinar:
a) A área da espira e os valores do fluxo magnético nas posições $\theta_1 = 0^\circ$, $\theta_2 = 90^\circ$ e $\theta_3 = 180^\circ$;
b) A força eletromotriz média induzida no primeiro quarto de volta ($0^\circ \to 90^\circ$);
c) A força eletromotriz média induzida no segundo quarto de volta ($90^\circ \to 180^\circ$);
d) A força eletromotriz média considerando o semi-giro completo ($0^\circ \to 180^\circ$);
e) A análise física comparativa dos sentidos da corrente induzida em cada etapa.

#### Resolução Passo a Passo:

**Etapa 1: Cálculo da área da espira e dos fluxos magnéticos**
A área retangular da espira é dada por:
$$A = a \cdot b = 0{,}20\text{ m} \cdot 0{,}30\text{ m} = 0{,}060\text{ m}^2$$

Calculando o fluxo magnético nas três orientações espaciais:
1. Posição inicial ($\theta_1 = 0^\circ$):
   $$\Phi_1 = B \cdot A \cdot \cos(0^\circ) = 0{,}50\text{ T} \cdot 0{,}060\text{ m}^2 \cdot 1 = 0{,}030\text{ Wb}$$
2. Posição intermediária ($\theta_2 = 90^\circ$):
   $$\Phi_2 = B \cdot A \cdot \cos(90^\circ) = 0{,}50\text{ T} \cdot 0{,}060\text{ m}^2 \cdot 0 = 0\text{ Wb}$$
3. Posição final da meia-volta ($\theta_3 = 180^\circ$):
   $$\Phi_3 = B \cdot A \cdot \cos(180^\circ) = 0{,}50\text{ T} \cdot 0{,}060\text{ m}^2 \cdot (-1) = -0{,}030\text{ Wb}$$

**Etapa 2: Força eletromotriz média no primeiro quarto de volta ($0^\circ \to 90^\circ$)**
A variação do fluxo magnético na primeira etapa é:
$$\Delta \Phi_A = \Phi_2 - \Phi_1 = 0 - 0{,}030\text{ Wb} = -0{,}030\text{ Wb}$$

Aplicando a Lei de Faraday-Neumann:
$$\mathcal{E}_{\text{méd}, A} = -\frac{\Delta \Phi_A}{\Delta t_A} = -\left(\frac{-0{,}030\text{ Wb}}{0{,}040\text{ s}}\right) = +0{,}75\text{ V}$$
No primeiro quarto de volta, a f.e.m. média vale $+0{,}75\text{ V}$. Como o fluxo inicial positivo diminuiu, a corrente induzida circula em sentido tal que reforça o fluxo ao longo da normal $\vec{n}$.

**Etapa 3: Força eletromotriz média no segundo quarto de volta ($90^\circ \to 180^\circ$)**
A variação do fluxo magnético na segunda etapa é:
$$\Delta \Phi_B = \Phi_3 - \Phi_2 = -0{,}030\text{ Wb} - 0 = -0{,}030\text{ Wb}$$

Aplicando a Lei de Faraday-Neumann:
$$\mathcal{E}_{\text{méd}, B} = -\frac{\Delta \Phi_B}{\Delta t_B} = -\left(\frac{-0{,}030\text{ Wb}}{0{,}040\text{ s}}\right) = +0{,}75\text{ V}$$
A magnitude e o sinal algébrico da força eletromotriz média mantêm-se iguais em relação ao vetor normal de referência, continuando a injetar corrente em circulação coerente com a taxa contínua de variação angular.

**Etapa 4: Força eletromotriz média no semi-giro completo ($0^\circ \to 180^\circ$)**
O intervalo de tempo total para o semi-giro completo é:
$$\Delta t_{\text{total}} = \Delta t_A + \Delta t_B = 0{,}040\text{ s} + 0{,}040\text{ s} = 0{,}080\text{ s}$$
A variação total de fluxo magnético acumulada é:
$$\Delta \Phi_{\text{total}} = \Phi_3 - \Phi_1 = -0{,}030\text{ Wb} - (+0{,}030\text{ Wb}) = -0{,}060\text{ Wb}$$
A f.e.m. média global é dada por:
$$\mathcal{E}_{\text{méd, total}} = -\frac{\Delta \Phi_{\text{total}}}{\Delta t_{\text{total}}} = -\left(\frac{-0{,}060\text{ Wb}}{0{,}080\text{ s}}\right) = +0{,}75\text{ V}$$

**Etapa 5: Análise física da alternância de corrente (Gênese da Corrente Alternada - CA)**
Se a espira continuar girando de $180^\circ$ até $360^\circ$ (retornando à orientação inicial), o fluxo magnético evoluirá de $-0{,}030\text{ Wb}$ para $+0{,}030\text{ Wb}$.
Nesse segundo semi-giro, a variação de fluxo será positiva:
$$\Delta \Phi = +0{,}030 - (-0{,}030) = +0{,}060\text{ Wb}$$
E a força eletromotriz média resultante inverterá seu sinal:
$$\mathcal{E}_{\text{méd}} = -\left(\frac{+0{,}060\text{ Wb}}{0{,}080\text{ s}}\right) = -0{,}75\text{ V}$$
Essa inversão periódica do sinal da f.e.m. a cada meia rotação demonstra o fundamento de todos os alternadores mecânicos da civilização contemporânea: a rotação mecânica contínua de uma bobina sob campo magnético estacionário gera necessariamente uma **corrente alternada senoidal** (Ramalho et al., 2014, p. 256).

---

### Estudo de Caso 4: Deformação Mecânica de Espira Flexível sob Campo Constante

Uma espira circular condutora maleável e flexível, constituída por um anel de estanho, possui raio inicial $r_1 = 0{,}14\text{ m}$. A espira repousa em um plano horizontal sob a ação de um campo magnético uniforme de módulo $B = 0{,}75\text{ T}$, apontando perpendicularmente para dentro do plano de apoio ($\theta = 0^\circ$). A resistência elétrica total da espira é de $R = 0{,}50\ \Omega$.

Duas forças mecânicas opostas tracionam simultaneamente as bordas laterais do anel condutor, deformando a sua geometria até achatá-la completamente, reduzindo sua área delimitada a praticamente zero ($A_2 \approx 0\text{ m}^2$) em um intervalo de tempo de $\Delta t = 0{,}070\text{ s}$. Adote $\pi \approx \frac{22}{7} \approx 3{,}142$.

Deseja-se determinar:
a) A área inicial da espira e a variação do fluxo magnético provocada pela deformação;
b) A força eletromotriz média induzida durante a deformação mecânica;
c) A corrente elétrica média que circula na espira;
d) O sentido de circulação da corrente induzida durante a contração de área.

#### Resolução Passo a Passo:

**Etapa 1: Cálculo da área inicial e da variação de fluxo**
A área inicial do círculo é dada por:
$$A_1 = \pi \cdot r_1^2 \approx \frac{22}{7} \cdot (0{,}14\text{ m})^2 = \frac{22}{7} \cdot 0{,}0196\text{ m}^2 = 22 \cdot 0{,}0028\text{ m}^2 = 0{,}0616\text{ m}^2$$
O fluxo magnético inicial enlaçado pela espira é:
$$\Phi_1 = B \cdot A_1 \cdot \cos(0^\circ) = 0{,}75\text{ T} \cdot 0{,}0616\text{ m}^2 = 0{,}0462\text{ Wb}$$
Como a espira foi colapsada até ter área final $A_2 = 0$, o fluxo final é nulo:
$$\Phi_2 = 0\text{ Wb}$$
A variação do fluxo magnético decorrente exclusivamente da variação geométrica de área é:
$$\Delta \Phi = \Phi_2 - \Phi_1 = 0 - 0{,}0462\text{ Wb} = -0{,}0462\text{ Wb}$$

**Etapa 2: Determinação da força eletromotriz média induzida ($\mathcal{E}_{\text{méd}}$)**
Pela Lei de Faraday-Neumann:
$$\mathcal{E}_{\text{méd}} = -\frac{\Delta \Phi}{\Delta t} = -\left(\frac{-0{,}0462\text{ Wb}}{0{,}070\text{ s}}\right) = +0{,}66\text{ V}$$
A força eletromotriz induzida média durante a deformação mecânica atinge o valor de $0{,}66\text{ volts}$.

**Etapa 3: Cálculo da corrente induzida ($i$)**
Pela Primeira Lei de Ohm:
$$i = \frac{\mathcal{E}_{\text{méd}}}{R} = \frac{0{,}66\text{ V}}{0{,}50\ \Omega} = 1{,}32\text{ A}$$
A corrente elétrica média que circula na espira durante o colapso de área é de $1{,}32\text{ ampères}$.

**Etapa 4: Análise do sentido da corrente induzida pela Lei de Lenz**
- O fluxo magnético externo apontando para dentro do plano diminuiu drasticamente com a redução da área do anel condutor ($\Delta \Phi < 0$).
- Pela Lei de Lenz, a corrente induzida deve circular em sentido que gere um campo induzido $\vec{B}_{\text{ind}}$ que **reforce** o fluxo perdido, apontando também **para dentro do plano**.
- Aplicando a Regra da Mão Direita: posicionando o polegar direito apontando para dentro da folha/plano, os dedos fecham-se no **sentido horário**.
- Portanto, a corrente circula no sentido horário. As forças magnéticas resultantes que atuam sobre cada elemento do anel tentarão empurrar o condutor para fora, procurando restabelecer a área original da espira (manifestação da oposição mecânica prescrita por Lenz).

---

### Estudo de Caso 5: Anel Condutor em Queda Livre através de Campo Magnético Não-Uniforme

Um anel circular de alumínio de massa $m = 0{,}050\text{ kg}$ e resistência elétrica $R = 0{,}020\ \Omega$ é abandonado do repouso a partir de uma altura determinada, caindo verticalmente sob a ação da gravidade ($g = 10\text{ m/s}^2$). Durante a queda, o anel atravessa uma região do espaço onde existe um campo magnético vertical não uniforme, cujas linhas apontam para cima e cuja densidade de fluxo aumenta com a proximidade do polo magnético inferior.

Em um determinado instante da trajetória de entrada no campo, o anel possui velocidade de descida de $v = 4{,}0\text{ m/s}$ e a variação temporal do fluxo magnético que o atravessa é medida experimentalmente como $\frac{\Delta \Phi}{\Delta t} = +0{,}12\text{ Wb/s}$.

Deseja-se determinar:
a) A magnitude da força eletromotriz induzida instantânea no anel;
b) O sentido da corrente induzida visto por um observador situado acima do anel;
c) A intensidade da corrente elétrica induzida;
d) A direção, o sentido e a intensidade da força magnética resultante que atua sobre o anel, sabendo que a taxa de conversão mecânico-elétrica instantânea gera uma força magnética de desaceleração dada pelo balanço $F_{\text{mag}} = \frac{P_{\text{disp}}}{v}$;
e) A aceleração de descida instantânea do anel nesse instante, comparando-a com a aceleração da gravidade livre.

#### Resolução Passo a Passo:

**Etapa 1: Cálculo da força eletromotriz induzida ($\mathcal{E}$)**
Aplicando a Lei de Faraday-Neumann em módulo:
$$|\mathcal{E}| = \frac{|\Delta \Phi|}{\Delta t} = 0{,}12\text{ V}$$
A tensão elétrica induzida que impulsiona as cargas no interior do alumínio é de $0{,}12\text{ volts}$.

**Etapa 2: Determinação do sentido da corrente induzida**
- À medida que o anel desce em direção à região de campo mais intenso, o fluxo magnético apontando para cima está aumentando com o tempo ($\Delta \Phi > 0$).
- Pela Lei de Lenz, a corrente induzida deve produzir um campo magnético que se oponha a esse crescimento, ou seja, o campo induzido $\vec{B}_{\text{ind}}$ deve apontar **para baixo**.
- Pela Regra da Mão Direita: apontando o polegar para baixo, a curvatura dos dedos indica o sentido da corrente. Visto por um observador situado no alto (olhando para o anel de cima para baixo), a corrente circula no **sentido horário**.

**Etapa 3: Cálculo da corrente induzida ($i$)**
Pela Primeira Lei de Ohm:
$$i = \frac{\mathcal{E}}{R} = \frac{0{,}12\text{ V}}{0{,}020\ \Omega} = 6{,}0\text{ A}$$
A intensidade da corrente elétrica induzida que circula na massa do anel é de $6{,}0\text{ ampères}$.

**Etapa 4: Cálculo da força magnética de sustentação ($F_{\text{mag}}$)**
A potência elétrica dissipada instantaneamente no anel por efeito Joule é:
$$P_{\text{disp}} = R \cdot i^2 = 0{,}020\ \Omega \cdot (6{,}0\text{ A})^2 = 0{,}020 \cdot 36\text{ W} = 0{,}72\text{ W}$$
Pelo princípio da conservação da energia e balanço de potência eletromecânico, a taxa com que a força magnética de frenagem realiza trabalho resistente ao frear o anel com velocidade $v = 4{,}0\text{ m/s}$ deve equivaler à potência dissipada:
$$P_{\text{mec}} = F_{\text{mag}} \cdot v = P_{\text{disp}} \implies F_{\text{mag}} = \frac{P_{\text{disp}}}{v}$$
Substituindo os valores numéricos:
$$F_{\text{mag}} = \frac{0{,}72\text{ W}}{4{,}0\text{ m/s}} = 0{,}18\text{ N}$$
- *Direção e sentido da força magnética:* Por Lenz, o anel adquire polo norte magnético voltado para o polo norte do campo inferior, gerando repulsão magnética. Portanto, a força magnética aponta **verticalmente para cima**, atuando em sentido contrário à queda gravitacional.

**Etapa 5: Cálculo da aceleração resultante ($a$)**
Sobre o anel em queda atuam duas forças verticais:
1. O peso gravitacional ($P$), voltado para baixo:
   $$P = m \cdot g = 0{,}050\text{ kg} \cdot 10\text{ m/s}^2 = 0{,}50\text{ N}$$
2. A força magnética de frenagem ($F_{\text{mag}}$), voltada para cima:
   $$F_{\text{mag}} = 0{,}18\text{ N}$$

Pela Segunda Lei de Newton ($\Sigma \vec{F} = m \cdot \vec{a}$):
$$F_{\text{res}} = P - F_{\text{mag}} = 0{,}50\text{ N} - 0{,}18\text{ N} = 0{,}32\text{ N}$$
Calculando a aceleração instantânea de queda:
$$a = \frac{F_{\text{res}}}{m} = \frac{0{,}32\text{ N}}{0{,}050\text{ kg}} = 6{,}4\text{ m/s}^2$$
Como $a = 6{,}4\text{ m/s}^2 < g = 10\text{ m/s}^2$, o anel cai significativamente mais devagar do que cairia no vácuo em queda livre comum. Esse fenômeno é a demonstração prática das correntes parasitas de Foucault e ilustra o princípio físico de frenagem eletrodinâmica adotado em trens de alta velocidade (Tipler; Mosca, 2019, p. 840).

---

## Erros Comuns

A tabela a seguir consolida os principais equívocos conceituais e operacionais identificados na resolução de problemas de indução eletromagnética no Ensino Médio, fornecendo os respectivos diagnósticos e o raciocínio corretivo padronizado.

| Padrão de Erro | Explicação | Raciocínio Corretivo |
|---|---|---|
| Supor que a existência de um campo magnético intenso é suficiente para induzir corrente | O estudante assume que uma espira em repouso dentro de um campo magnético extremamente forte (como o de uma máquina de ressonância de $3\text{ T}$) produzirá corrente elétrica espontânea. | A indução depende estritamente da **variação temporal do fluxo magnético** ($\Delta \Phi / \Delta t \neq 0$). Se o fluxo for constante, mesmo que gigantesco, a força eletromotriz induzida é rigorosamente nula ($\mathcal{E} = 0$). |
| Confundir o ângulo da fórmula do fluxo magnético utilizando a inclinação com o plano da espira | Ao aplicar $\Phi = B \cdot A \cdot \cos\theta$, o aluno utiliza o ângulo entre o vetor $\vec{B}$ e a superfície física da espira em vez do ângulo entre $\vec{B}$ e a reta normal $\vec{n}$. | O ângulo $\theta$ na definição do fluxo magnético é medido sempre em relação à **reta normal (perpendicular)** ao plano da espira. Se as linhas rasam o plano, $\theta = 90^\circ$ e $\Phi = 0$; se as linhas são perpendiculares ao plano, $\theta = 0^\circ$ e $\Phi = B \cdot A$. |
| Acreditar que o campo induzido $\vec{B}_{\text{ind}}$ tem sempre sentido oposto ao campo externo $\vec{B}_{\text{ext}}$ | O estudante decora erroneamente que a Lei de Lenz manda inverter sempre a orientação do campo magnético indutor. | A Lei de Lenz impõe oposição à **variação do fluxo ($\Delta \Phi$)**, e não ao campo em si. Se o fluxo estiver aumentando ($\Delta \Phi > 0$), $\vec{B}_{\text{ind}}$ opõe-se a $\vec{B}_{\text{ext}}$; mas se o fluxo estiver diminuindo ($\Delta \Phi < 0$), $\vec{B}_{\text{ind}}$ aponta no **mesmo sentido** de $\vec{B}_{\text{ext}}$ para tentar sustentá-lo. |
| Achar que a força magnética sobre um condutor móvel atua a favor da velocidade acelerando a barra | O aluno inverte a regra prática ou assume que a força magnética gerada pela corrente induzida auxilia o movimento mecânico da barra condutora. | Isso violaria a Conservação da Energia criando um moto-perpétuo. A força magnética decorrente da corrente induzida é sempre uma **força de frenagem** contrária ao vetor velocidade $\vec{v}$, exigindo trabalho de um agente externo para manter o movimento. |
| Confundir a força eletromotriz induzida ($\mathcal{E}$) com a corrente induzida ($i$) quanto à dependência da resistência | O estudante afirma que alterar a resistência elétrica do circuito modifica o valor da força eletromotriz induzida gerada por Faraday-Neumann. | A força eletromotriz induzida $\mathcal{E} = |\Delta \Phi / \Delta t|$ depende **exclusivamente de fatores magnéticos e temporais** (área, campo, velocidade, tempo). A resistência elétrica $R$ afeta unicamente a **corrente elétrica induzida** resultante ($i = \mathcal{E} / R$), jamais a f.e.m. gerada. |
| Acreditar que a quantidade de carga líquida induzida depende da rapidez do movimento | O aluno calcula a carga induzida $\Delta q$ assumindo que puxar o ímã rapidamente transferirá mais coulombs do que puxá-lo lentamente entre os mesmos pontos. | Pela Lei de Felici ($\Delta q = N \cdot |\Delta \Phi| / R$), a carga total transportada depende **apenas da variação geométrica total do fluxo e da resistência**, sendo independente do tempo $\Delta t$. Movimentar rápido aumenta a corrente instantânea ($i$), mas reduz o tempo ($\Delta t$) na mesma proporção, mantendo $\Delta q = i \cdot \Delta t$ estritamente constante. |

---

## Conexões Interdisciplinares

O estudo da Lei da Indução de Faraday-Neumann e da Força Eletromotriz Induzida conecta-se de maneira profunda com múltiplos campos científicos, industriais e tecnológicos, constituindo uma das maiores pontes entre a Física teórica e a sociedade contemporânea.

### 1. Engenharia de Energia e Matriz Elétrica Global
Aproximadamente 90% de toda a energia elétrica consumida no planeta Terra é gerada por meio do princípio da indução eletromagnética formulado por Faraday. Seja em usinas hidrelétricas (onde a energia potencial da água em queda gira turbinas hidráulicas), em parques eólicos (onde a força dos ventos move as pás dos aerogeradores), em usinas termelétricas a biomassa ou em usinas nucleares (onde o vapor superaquecido sob alta pressão expande-se nas turbinas), o componente central é o **alternador elétrico trifásico**. Nele, gigantescos eletroímãs giram dentro de bobinas estatoras fixas, variando ciclicamente o fluxo magnético e gerando dezenas de milhares de megawatts de força eletromotriz alternada para a rede de distribuição (Sears et al., 2016, p. 275).

### 2. Tecnologia de Transportes e Frenagem Eletrodinâmica Regenerativa
Nos sistemas de transporte modernos, tais como os trens de alta velocidade (Shinkansen, TGV e trens de levitação magnética Maglev) e veículos híbridos e elétricos, o fenômeno da força magnética de frenagem e das **correntes de Foucault** é aproveitado para criar freios magnéticos sem desgaste mecânico. Ao acionar o sistema de frenagem, eletroímãs são excitados próximos aos discos metálicos condutores das rodas ou aos próprios trilhos. A variação de fluxo induz correntes parasitas intensas na massa metálica, gerando forças de oposição de Lenz imediatas que desaceleram suavemente o veículo. Em automóveis elétricos, esse processo opera em reversão: os motores elétricos de tração atuam momentaneamente como geradores durante a desaceleração (KERS - Kinetic Energy Recovery System), convertendo a energia cinética do carro em corrente elétrica induzida que recarrega os bancos de baterias químicas, otimizando a sustentabilidade e a eficiência energética do transporte urbano (Ramalho et al., 2014, p. 258).

### 3. Termodinâmica e Eletrodomésticos de Alta Eficiência (Cooktops de Indução)
Na gastronomia e na indústria de materiais, os fogões por indução magnética utilizam bobinas indutoras sob uma superfície de vitrocerâmica alimentadas por correntes alternadas de alta frequência (tipicamente entre $20\text{ kHz}$ e $50\text{ kHz}$). Esse campo magnético oscilante atravessa o vidro e atinge a base ferromagnética da panela, induzindo correntes circulares de Foucault de alta densidade no metal. Pelo Efeito Joule, a própria panela aquece quase que instantaneamente de dentro para fora, transferindo calor diretamente aos alimentos sem aquecer a superfície do fogão e sem a combustão de gases fósseis, alcançando rendimentos térmicos superiores a 85%, em contraste com os 40% típicos de queimadores a gás convencionais.

### 4. Geofísica, Astrofísica e Tempestades Solares
A indução eletromagnética opera também em escala planetária. O Sol emite continuamente o vento solar, um plasma de partículas carregadas de alta energia. Durante eventos de Ejeção de Massa Coronal (CMEs), nuvens gigantescas de plasma colidem com a magnetosfera terrestre, provocando compressões e oscilações bruscas no campo magnético do planeta (tempestades geomagnéticas). De acordo com a Lei de Faraday-Neumann, essa variação maciça do fluxo magnético na crosta terrestre induz correntes elétricas de milhares de ampères (denominadas correntes geomagneticamente induzidas - GIC) ao longo de linhas condutoras de transmissão de alta tensão e gasodutos continentais. Em 1989, uma tempestade solar dessa natureza induziu f.e.m. saturante nos transformadores da rede de Quebec (Canadá), provocando um blecaute total que deixou 6 milhões de pessoas sem energia em menos de dois minutos (Halliday et al., 2016, p. 270).

### 5. Medicina Diagnóstica e Biofísica
Na neurociência e na medicina psiquiátrica, a técnica de **Estimulação Magnética Transcraniana (EMT)** aplica bobinas condutoras junto ao couro cabeludo de pacientes para emitir pulsos magnéticos ultrarrápidos com duração de frações de milissegundo. A variação abrupta de fluxo induz forças eletromotrizes pontuais no tecido cerebral, gerando correntes microscópicas locais suficientes para despolarizar a membrana de neurônios no córtex motor ou pré-frontal, permitindo mapear funções cerebrais e tratar quadros refratários de depressão maior e transtornos neurológicos de modo não invasivo e seguro.

---

## Resumo para Revisão

- **A Essência da Indução:** Uma corrente elétrica induzida surge em um circuito fechado se, e somente se, houver uma **variação temporal do fluxo magnético** ($\Delta \Phi / \Delta t \neq 0$) enlaçado por ele. Campos magnéticos estáticos, por mais intensos que sejam, produzem força eletromotriz nula em circuitos parados.
- **Definição de Fluxo Magnético:** O fluxo através de uma espira plana de área $A$ é uma grandeza escalar dada por $\Phi = B \cdot A \cdot \cos(\theta)$, onde $\theta$ é o ângulo entre o vetor indução magnética $\vec{B}$ e a reta normal $\vec{n}$ à espira. No SI, mede-se em Webers ($1\text{ Wb} = 1\text{ T} \cdot \text{m}^2 = 1\text{ V} \cdot \text{s}$). O fluxo pode variar por alteração do campo ($B$), da área ($A$) ou da orientação angular ($\theta$).
- **Equação de Faraday-Neumann:** A magnitude média da força eletromotriz induzida é dada pela taxa de variação do fluxo magnético no tempo: $|\mathcal{E}_{\text{méd}}| = \frac{|\Delta \Phi|}{\Delta t}$. Para bobinas com $N$ espiras em série, a tensão multiplica-se linearmente: $|\mathcal{E}_{\text{méd}}| = N \frac{|\Delta \Phi|}{\Delta t}$.
- **Lei de Lenz e Inércia Magnética:** O sentido da corrente induzida é sempre aquele cujo campo magnético gerado se opõe à variação do fluxo magnético externo. Fluxo aumentando implica campo induzido em sentido oposto; fluxo diminuindo implica campo induzido no mesmo sentido.
- **F.E.M. Motora em Condutores em Movimento:** Um condutor retilíneo de comprimento $L$ movendo-se com velocidade $v$ perpendicular a um campo uniforme $B$ gera entre seus terminais uma tensão $\mathcal{E} = B \cdot L \cdot v$. Ao fechar o circuito com resistência $R$, surge corrente $i = \frac{B \cdot L \cdot v}{R}$ e uma força magnética de frenagem $F_{\text{mag}} = \frac{B^2 \cdot L^2 \cdot v}{R}$.
- **Conservação Rigorosa da Energia:** A potência mecânica gasta por um agente externo para manter o condutor em movimento retilíneo uniforme ($P_{\text{mec}} = F_{\text{ext}} \cdot v = \frac{B^2 \cdot L^2 \cdot v^2}{R}$) é matematicamente e fisicamente idêntica à potência térmica dissipada por efeito Joule no resistor ($P_{\text{disp}} = R \cdot i^2 = \frac{B^2 \cdot L^2 \cdot v^2}{R}$), confirmando que a Lei de Lenz é a manifestação da Primeira Lei da Termodinâmica no eletromagnetismo.
- [Próximo Objeto de Conhecimento: Autoindução, Indutores e Transformadores de Tensão](fis3-c15-obj3-transformadores-autoinducao.md)

---

## Referências

- ALVARENGA, Beatriz; MÁXIMO, Antônio. Física: Ensino Médio. 2. ed. São Paulo: Scipione, 2018. v. 3.
- BRASIL. Ministério da Educação. Base Nacional Comum Curricular: Educação é a Base. Brasília: MEC/SEB, 2018.
- HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. Fundamentos de Física: Volume 3 - Eletromagnetismo. 10. ed. Rio de Janeiro: LTC, 2016.
- NUSSENZVEIG, Herch Moysés. Curso de Física Básica: Volume 3 - Eletromagnetismo. 2. ed. São Paulo: Blucher, 2015.
- RAMALHO, Francisco; FERRARO, Nicolau Gilberto; TOLEDO, Paulo Antônio de. Os Fundamentos da Física: Volume 3 - Eletricidade e Física Moderna. 11. ed. São Paulo: Moderna, 2014.
- SEARS, Francis W.; ZEMANSKY, Mark W.; YOUNG, Hugh D.; FREEDMAN, Roger A. Física III: Eletromagnetismo. 14. ed. São Paulo: Pearson Education do Brasil, 2016.
- TIPLER, Paul A.; MOSCA, Gene. Física para Cientistas e Engenheiros: Volume 2 - Eletricidade e Magnetismo, Luz. 6. ed. Rio de Janeiro: LTC, 2019.

---

> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`fis3-c15-obj2-lei-faraday-neumann-exercicios.md`) utilizando a skill **Exercise Creator**.

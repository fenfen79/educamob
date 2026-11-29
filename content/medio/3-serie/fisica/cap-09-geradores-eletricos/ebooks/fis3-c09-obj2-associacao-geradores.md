---
série: "3ª Série - Ensino Médio"
disciplina: "Física"
unidade_temática: "Eletromagnetismo"
objeto_de_conhecimento: "Associação de Geradores Elétricos em Série e Paralelo"
habilidades: "EM13CNT103, EM13CNT106, EM13CNT308"
pré-requisitos: "Força Eletromotriz, Resistência Interna de Geradores, Equação do Gerador e Leis de Kirchhoff"
nível_dificuldade: "Intermediário"
tempo_estimado_de_leitura: "35 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Associação de Geradores", "Associação em Série", "Associação em Paralelo", "Associação Mista", "Força Eletromotriz Equivalente", "Resistência Interna Equivalente", "Corrente de Circulação", "Gerenciamento de Baterias"]
fonte_bibliografica: "BNCC (MEC, 2018); Alvarenga e Máximo (2018); Halliday, Resnick e Walker (2016); Sears, Zemansky, Young e Freedman (2016); Tipler e Mosca (2009)"
---

# Associação de Geradores Elétricos em Série e Paralelo

## Conceitos

### 1.1 O Gerador Real e o Modelo Eletrodinâmico Linear

Em sistemas eletrodinâmicos, geradores elétricos são transdutores energéticos fundamentais cuja função física primária é converter formas não elétricas de energia — como energia química em pilhas e baterias, energia mecânica em dínamos e alternadores ou energia luminosa em células fotovoltaicas — em energia potencial elétrica disponível para circulação de cargas (Halliday; Resnick; Walker, 2016, p. 210).

Diferentemente de um dispositivo idealizado, todo gerador físico real apresenta limitações termodinâmicas e dissipativas intrínsecas ao meio material em que ocorre a separação de cargas. Consequentemente, o comportamento terminal de uma fonte real é modelado com precisão analítica por dois parâmetros eletrodinâmicos conjugados:
1. **Força Eletromotriz ($\mathcal{E}$):** Representa o trabalho realizado por unidade de carga por forças de natureza não eletrostática (forças químicas, térmicas ou de indução) para transportar portadores de carga do polo de menor potencial elétrico para o polo de maior potencial elétrico em seu interior (Sears et al., 2016, p. 192). A força eletromotriz expressa a diferença de potencial elétrico máxima teórica que o gerador pode estabelecer em seus terminais quando nenhuma corrente elétrica é drenada para o circuito exterior ($i = 0$), sendo mensurada em volts ($\text{V}$) no Sistema Internacional de Unidades ($\text{SI}$).
2. **Resistência Interna ($r$):** Representa a oposição ôhmica efetiva oferecida pelos próprios constituintes materiais internos da fonte — como a solução eletrolítica, os eletrodos metálicos, as interfaces semicondutoras e as conexões condutoras internas — à passagem do fluxo ordenado de cargas elétricas (Alvarenga; Máximo, 2018, p. 348).

Quando o gerador elétrico real é conectado a um circuito externo fechado e fornece uma corrente elétrica contínua de intensidade $i$, parte da energia disponibilizada pelas reações internas dissipa-se irreversivelmente na própria resistência interna por meio do Efeito Joule. Portanto, a diferença de potencial útil ($U$) observada entre os terminais externos $A$ (polo positivo) e $B$ (polo negativo) do gerador obedece rigorosamente à clássica **Equação do Gerador**:

$$U = \mathcal{E} - r \cdot i$$

Nesta relação linear, a parcela $r \cdot i$ quantifica a queda interna de tensão devida às perdas resistivas. A análise do balanço de potência em um gerador real operando em regime estacionário decorre da multiplicação direta dessa equação pela intensidade de corrente $i$:

$$U \cdot i = \mathcal{E} \cdot i - r \cdot i^2 \implies P_u = P_g - P_d$$

Em que:
- $P_g = \mathcal{E} \cdot i$ designa a potência elétrica total gerada pelo mecanismo de conversão primário;
- $P_d = r \cdot i^2$ designa a potência dissipada internamente em forma de calor na resistência interna;
- $P_u = U \cdot i$ designa a potência elétrica útil efetivamente entregue aos componentes da malha externa.

O rendimento elétrico ($\eta$) do gerador real é formalmente definido pela razão adimensional entre a potência útil entregue e a potência total gerada:

$$\eta = \frac{P_u}{P_g} = \frac{U \cdot i}{\mathcal{E} \cdot i} = \frac{U}{\mathcal{E}} = 1 - \frac{r \cdot i}{\mathcal{E}}$$

Observa-se que, à medida que a corrente drenada $i$ aumenta, a tensão terminal $U$ decresce linearmente e o rendimento elétrico degrada-se. Quando os polos positivo e negativo são colocados em contato direto por meio de um condutor de resistência ôhmica desprezível ($R \approx 0$), estabelece-se a condição de curto-circuito, sob a qual a diferença de potencial útil anula-se ($U = 0$) e a corrente atinge seu valor máximo teórico, denominado corrente de curto-circuito ($i_{\text{cc}}$):

$$i_{\text{cc}} = \frac{\mathcal{E}}{r}$$

Nessa condição extrema, todo o rendimento cai a zero ($\eta = 0$) e a totalidade da potência gerada é convertida em calor no interior do dispositivo, frequentemente provocando colapso térmico, derretimento de isolantes e risco iminente de ignição (Tipler; Mosca, 2009, p. 782).

Em incontáveis aplicações práticas da engenharia elétrica e da tecnologia cotidiana — desde lanternas e veículos elétricos até satélites orbitais e bancos de baterias residenciais para energia solar —, uma única célula geradora elementar não é capaz de fornecer simultaneamente a diferença de potencial requerida e a capacidade de corrente necessária para acionar as cargas (Brasil, 2018, p. 556). Surge, portanto, a imperiosa necessidade técnica de associar múltiplos geradores em arranjos topológicos específicos: em série, em paralelo ou de forma mista.

---

### 1.2 Associação de Geradores em Série

#### 1.2.1 Topologia e Princípio Físico

A associação de geradores em série caracteriza-se pela interligação sucessiva dos elementos em uma cadeia condutora unidirecional. Para configurar uma associação em série cooperativa ou aditiva, conecta-se invariavelmente o polo positivo de um gerador ao polo negativo do gerador subsequente, de forma que todos atuem de maneira coordenada impulsionando portadores de carga no mesmo sentido circuital (Alvarenga; Máximo, 2018, p. 350).

Considere um conjunto linear de $n$ geradores reais conectados em série entre dois terminais externos $A$ e $B$. Sejam $\mathcal{E}_1, \mathcal{E}_2, \dots, \mathcal{E}_n$ as respectivas forças eletromotrizes e $r_1, r_2, \dots, r_n$ as respectivas resistências internas ôhmicas.

Como os elementos encontram-se conectados em um ramo único sem derivações ou bifurcações nodais, o princípio da conservação da carga elétrica dita que todos os geradores são atravessados de ponta a ponta pela mesma e idêntica intensidade de corrente elétrica $i$:

$$i_1 = i_2 = \dots = i_n = i$$

#### 1.2.2 Dedução da Força Eletromotriz Equivalente ($\mathcal{E}_{\text{eq}}$)

Para determinar a força eletromotriz equivalente da associação, analisa-se a diferença de potencial elétrico global entre os terminais externos $A$ e $B$ quando o conjunto opera em regime de circuito aberto ($i = 0$).

Pela definição fundamental de potencial eletrostático, a diferença de potencial total entre os extremos do ramo é a soma telescópica das diferenças de potencial individuais sobre cada gerador componente:

$$V_A - V_B = (V_A - V_1) + (V_1 - V_2) + \dots + (V_{n-1} - V_B)$$

Como não há circulação de corrente ($i = 0$), a diferença de potencial em cada gerador isolado $k$ corresponde exatamente à sua respectiva força eletromotriz interna ($\Delta V_k = \mathcal{E}_k$). Logo, a força eletromotriz equivalente ($\mathcal{E}_{\text{eq}}$) do conjunto em série é rigorosamente igual à soma algébrica das forças eletromotrizes individuais:

$$\mathcal{E}_{\text{eq}} = \sum_{k=1}^n \mathcal{E}_k = \mathcal{E}_1 + \mathcal{E}_2 + \dots + \mathcal{E}_n$$

#### 1.2.3 Dedução da Resistência Interna Equivalente ($r_{\text{eq}}$)

Quando o circuito fecha-se sobre uma carga externa e uma corrente $i$ percorre o arranjo, cada gerador individual desenvolve em seus terminais uma tensão útil regida por sua respectiva equação operacional:

$$U_k = \mathcal{E}_k - r_k \cdot i$$

A diferença de potencial total $U_{AB}$ entre os bornes externos da associação é obtida pela adição das tensões de cada elemento em cascata:

$$U_{AB} = \sum_{k=1}^n U_k = \sum_{k=1}^n (\mathcal{E}_k - r_k \cdot i)$$

Aplicando as propriedades de linearidade do somatório:

$$U_{AB} = \left(\sum_{k=1}^n \mathcal{E}_k\right) - \left(\sum_{k=1}^n r_k\right) \cdot i$$

Comparando essa expressão diretamente com a equação canônica que rege o comportamento de um gerador equivalente singular ($U_{AB} = \mathcal{E}_{\text{eq}} - r_{\text{eq}} \cdot i$), identifica-se imediatamente a resistência interna equivalente:

$$r_{\text{eq}} = \sum_{k=1}^n r_k = r_1 + r_2 + \dots + r_n$$

Portanto, em qualquer associação em série de geradores, as resistências internas somam-se algebricamente de maneira idêntica à associação em série de resistores comuns (Halliday; Resnick; Walker, 2016, p. 212).

#### 1.2.4 Caso Particular de $n$ Geradores Idênticos em Série

Quando a associação é constituída por $n$ geradores perfeitamente idênticos, cada um caracterizado pela mesma força eletromotriz $\mathcal{E}$ e pela mesma resistência interna $r$, as equações de equivalência simplificam-se diretamente para:

$$\mathcal{E}_{\text{eq}} = n \cdot \mathcal{E}$$

$$r_{\text{eq}} = n \cdot r$$

Conectando-se uma carga resistiva externa pura de resistência ôhmica $R$ aos terminais da associação em série de geradores idênticos, a intensidade de corrente elétrica total que percorre todo o circuito fechado é dada pela clássica Lei de Pouillet generalizada:

$$i = \frac{\mathcal{E}_{\text{eq}}}{R + r_{\text{eq}}} = \frac{n \cdot \mathcal{E}}{R + n \cdot r}$$

#### 1.2.5 Associação em Oposição de Polaridade: Gerador versus Receptor

Uma situação de elevada relevância teórica e experimental ocorre quando um ou mais geradores são introduzidos no circuito em série com seus polos invertidos em relação aos demais (por exemplo, conectando-se polo positivo com polo positivo).

Considere dois elementos reais em série, caracterizados por $(\mathcal{E}_1, r_1)$ e $(\mathcal{E}_2, r_2)$, interligados com polaridades contrapostas, de forma que $\mathcal{E}_1 > \mathcal{E}_2$. Em virtude da predominância da força eletromotriz de maior magnitude, o elemento 1 impõe o sentido da circulação de corrente convencional no circuito. Consequentemente:
- O elemento 1 comporta-se ativamente como **gerador**, descarregando energia no circuito à medida que as cargas entram pelo polo negativo e saem pelo polo positivo;
- O elemento 2 é percorrido pela corrente em sentido oposto ao seu ciclo normal de geração (as cargas entram pelo seu polo positivo e saem pelo negativo). Portanto, o elemento 2 comporta-se como um **receptor elétrico** (ou acumulador em processo de recarga), consumindo energia elétrica para regenerar sua estrutura química interna ou transformá-la em outras modalidades energéticas (Tipler; Mosca, 2009, p. 786).

A força eletromotriz equivalente líquida do sistema é reduzida pela oposição:

$$\mathcal{E}_{\text{eq}} = \mathcal{E}_1 - \mathcal{E}_2$$

Entretanto, as resistências internas dos condutores e eletrólitos de ambos os dispositivos continuam oferecendo oposição física inevitável à passagem das cargas. Logo, **as resistências internas continuam se somando**:

$$r_{\text{eq}} = r_1 + r_2$$

A corrente circulante na malha fechada sem carga externa (ou alimentando uma carga $R$) é dada por:

$$i = \frac{\mathcal{E}_1 - \mathcal{E}_2}{R + r_1 + r_2}$$

Este resultado evidencia que geradores em oposição diminuem a disponibilidade de tensão útil total, ao passo que as perdas térmicas por efeito Joule continuam acumulando-se integralmente.

---

### 1.3 Associação de Geradores em Paralelo

#### 1.3.1 Topologia e Condição de Operação Equilibrada

A associação de geradores em paralelo realiza-se conectando todos os polos positivos dos geradores a um único ponto nodal condutor comum (nó $A$) e todos os polos negativos a um segundo ponto nodal comum (nó $B$).

O objetivo primordial de uma associação em paralelo não é elevar a diferença de potencial elétrico do sistema, mas sim **ampliar a capacidade de fornecimento de corrente elétrica total**, dividir a carga entre múltiplas fontes e **reduzir a resistência interna equivalente global** (Sears et al., 2016, p. 196).

#### 1.3.2 Associação de $n$ Geradores Idênticos em Paralelo

Considere uma malha contendo $n$ ramos paralelos, na qual cada ramo aloja um gerador real perfeitamente idêntico, com força eletromotriz $\mathcal{E}$ e resistência interna $r$.

Como todos os ramos estão submetidos rigorosamente aos mesmos dois nós elétricos $A$ e $B$, a força eletromotriz equivalente do conjunto em vazio ($i = 0$) é rigorosamente idêntica à força eletromotriz de um único gerador individual:

$$\mathcal{E}_{\text{eq}} = \mathcal{E}$$

A resistência interna equivalente do conjunto resulta da associação em paralelo de $n$ condutores ôhmicos de resistência $r$:

$$\frac{1}{r_{\text{eq}}} = \sum_{k=1}^n \frac{1}{r} = \frac{n}{r} \implies r_{\text{eq}} = \frac{r}{n}$$

Conectando-se aos terminais $A$ e $B$ uma carga externa resistiva $R$, a corrente elétrica total entregue à carga é obtida pela aplicação direta da Lei de Pouillet:

$$i = \frac{\mathcal{E}_{\text{eq}}}{R + r_{\text{eq}}} = \frac{\mathcal{E}}{R + \frac{r}{n}}$$

Pela Primeira Lei de Kirchhoff (conservação da carga no nó $A$), a corrente total $i$ divide-se em frações rigorosamente iguais entre os $n$ ramos idênticos da associação:

$$i_k = \frac{i}{n}$$

Esta partilha uniforme de corrente confere uma vantagem termodinâmica profunda à topologia paralela. A potência elétrica total dissipada por Efeito Joule no conjunto dos $n$ geradores operando em paralelo é calculada por:

$$P_{\text{diss, paralelo}} = n \cdot (r \cdot i_k^2) = n \cdot r \cdot \left(\frac{i}{n}\right)^2 = \frac{r \cdot i^2}{n} = r_{\text{eq}} \cdot i^2$$

Se uma única bateria isolada de resistência interna $r$ fornecesse a mesma intensidade de corrente total $i$, a potência dissipada em seu interior seria dada por $P_{\text{diss, única}} = r \cdot i^2$. Portanto, a associação de $n$ geradores idênticos em paralelo **reduz o aquecimento térmico interno por um fator igual a $n$**, preservando a integridade físico-química das células, aumentando consideravelmente a autonomia de operação e minimizando a queda interna de tensão ($r_{\text{eq}} \cdot i = \frac{r \cdot i}{n}$) (Halliday; Resnick; Walker, 2016, p. 215).

#### 1.3.3 O Risco Crítico de Associar Geradores Não Idênticos em Paralelo

Na prática da eletrotécnica e da eletrônica moderna, **é estritamente desaconselhado conectar geradores com forças eletromotrizes desiguais ($\mathcal{E}_1 \neq \mathcal{E}_2$) em paralelo direto sem circuitos de proteção ou diodos de bloqueio** (Tipler; Mosca, 2009, p. 788).

Para compreender as graves consequências físicas desse erro, considere dois geradores reais conectados em paralelo entre os nós $A$ e $B$, apresentando parâmetros $(\mathcal{E}_1, r_1)$ e $(\mathcal{E}_2, r_2)$, com $\mathcal{E}_1 > \mathcal{E}_2$. Suponha inicialmente que os terminais externos $A$ e $B$ encontram-se abertos, isto é, nenhuma carga externa está conectada ($R \to \infty$).

Embora o circuito externo esteja aberto, os dois ramos paralelos formam uma malha condutora fechada interna entre si. Aplicando a Segunda Lei de Kirchhoff (Lei das Malhas) percorrendo essa malha no sentido de $\mathcal{E}_1$:

$$\mathcal{E}_1 - r_1 \cdot i_{\text{circ}} - r_2 \cdot i_{\text{circ}} - \mathcal{E}_2 = 0$$

Isolando a corrente interna resultante, obtém-se a intensidade da denominada **corrente de circulação parasita** ($i_{\text{circ}}$):

$$i_{\text{circ}} = \frac{\mathcal{E}_1 - \mathcal{E}_2}{r_1 + r_2}$$

Como as resistências internas $r_1$ e $r_2$ de acumuladores comerciais e baterias eletroquímicas são extremamente pequenas — tipicamente frações decimais de ohm (por exemplo, entre $0{,}01\ \Omega$ e $0{,}10\ \Omega$) —, mesmo uma diferença de potencial aparentemente insignificante de alguns décimos de volt entre as fontes produz uma corrente de circulação contínua de dezenas de ampères.

Sob essas condições:
1. O gerador de maior força eletromotriz ($\mathcal{E}_1$) descarrega-se violentamente em regime contínuo, mesmo com o equipamento desligado;
2. O gerador de menor força eletromotriz ($\mathcal{E}_2$) é forçado a absorver essa corrente como se fosse um receptor elétrico forçado, operando frequentemente além de seus limites nominais de recarga;
3. Ambas as baterias dissipam calor massivo por Efeito Joule internamente ($P_{\text{diss}} = (r_1 + r_2) \cdot i_{\text{circ}}^2$), o que acarreta aquecimento destrutivo, evaporação e ebulição do eletrólito, liberação de gases tóxicos e inflamáveis e o fenômeno de fuga térmica (*thermal runaway*), podendo culminar em explosão física das células de íons de lítio (Alvarenga; Máximo, 2018, p. 352).

Por essa razão fundamental, associações de baterias em paralelo exigem células rigorosamente emparelhadas de mesmo lote de fabricação, mesma idade de uso e idêntico estado de carga (*State of Charge* - SoC), supervisionadas ativamente por sistemas microprocessados de gerenciamento de baterias (*Battery Management Systems* - BMS).

---

### 1.4 Associação Mista de Geradores

A associação mista consiste na combinação estruturada de ligações em série e em paralelo de células geradoras elementares. Essa topologia é amplamente empregada quando uma aplicação exige simultaneamente elevar a diferença de potencial elétrico além do valor de uma única célula e disponibilizar correntes elétricas substanciais sem sobrecarregar termicamente nenhum ramo individual (Sears et al., 2016, p. 198).

#### 1.4.1 Configuração Matricial Uniforme ($m \times s$)

Considere um arranjo matricial composto por um número total $N$ de geradores elementares rigorosamente idênticos, cada um dotado de força eletromotriz $\mathcal{E}$ e resistência interna $r$. O banco de geradores é estruturado em $m$ ramos idênticos dispostos em paralelo, sendo que cada ramo contém $s$ geradores associados em série. O total de células ativas no arranjo é dado por:

$$N = s \cdot m$$

Analisando isoladamente um único ramo formado por $s$ elementos em série:
- A força eletromotriz do ramo é: $\mathcal{E}_{\text{ramo}} = s \cdot \mathcal{E}$;
- A resistência interna ôhmica do ramo é: $r_{\text{ramo}} = s \cdot r$.

Como o banco completo é formado pela ligação em paralelo desses $m$ ramos perfeitamente homogêneos, os parâmetros equivalentes globais da associação mista assumem as seguintes formas canônicas:

$$\mathcal{E}_{\text{eq}} = \mathcal{E}_{\text{ramo}} = s \cdot \mathcal{E}$$

$$r_{\text{eq}} = \frac{r_{\text{ramo}}}{m} = \frac{s \cdot r}{m}$$

#### 1.4.2 Operação com Carga Externa e Divisão de Corrente

Ao conectar uma carga resistiva externa $R$ aos bornes do banco misto, a corrente total drenada do sistema é dada pela relação:

$$i = \frac{\mathcal{E}_{\text{eq}}}{R + r_{\text{eq}}} = \frac{s \cdot \mathcal{E}}{R + \frac{s \cdot r}{m}} = \frac{m \cdot s \cdot \mathcal{E}}{m \cdot R + s \cdot r}$$

A corrente total $i$ divide-se igualmente entre os $m$ ramos paralelos. Logo, a corrente que flui através de cada gerador individual em cada série é:

$$i_{\text{ramo}} = \frac{i}{m} = \frac{s \cdot \mathcal{E}}{m \cdot R + s \cdot r}$$

A tensão útil efetiva $U$ disponibilizada sobre os terminais da carga externa é expressa por:

$$U = R \cdot i = \mathcal{E}_{\text{eq}} - r_{\text{eq}} \cdot i = s \cdot \mathcal{E} - \left(\frac{s \cdot r}{m}\right) \cdot i$$

#### 1.4.3 Condição de Rendimento e Máxima Transferência de Potência

A potência elétrica líquida entregue à carga resistiva $R$ é dada por:

$$P_u(R) = R \cdot i^2 = R \cdot \left(\frac{\mathcal{E}_{\text{eq}}}{R + r_{\text{eq}}}\right)^2 = \frac{R \cdot \mathcal{E}_{\text{eq}}^2}{(R + r_{\text{eq}})^2}$$

Por análise algébrica das propriedades das frações e do produto notável $(R - r_{\text{eq}})^2 \ge 0$, demonstra-se que o denominador atinge seu valor mínimo e a potência útil transferida à carga atinge seu valor máximo absoluto quando a resistência da carga externa iguala com precisão a resistência interna equivalente de todo o banco gerador:

$$R = r_{\text{eq}} \implies R = \frac{s \cdot r}{m}$$

Nessa condição singular de adaptação de impedâncias:
- A corrente no circuito é metade da corrente de curto-circuito equivalente: $i = \frac{\mathcal{E}_{\text{eq}}}{2 \cdot r_{\text{eq}}}$;
- A tensão útil nos bornes da carga é metade da força eletromotriz equivalente: $U = \frac{\mathcal{E}_{\text{eq}}}{2}$;
- O rendimento do gerador é fixado exatamente em cinquenta por cento ($\eta = 0{,}50$ ou $50\%$);
- A potência máxima dissipada na carga externa atinge o valor: $P_{u,\text{max}} = \frac{\mathcal{E}_{\text{eq}}^2}{4 \cdot r_{\text{eq}}}$.

Essa relação teórica é amplamente aplicada no dimensionamento preliminar de subsistemas de transmissão de sinal, geradores termelétricos e sistemas de colheita de energia (*energy harvesting*) (Tipler; Mosca, 2009, p. 794).

---

## Exemplos (Na Prática)

### Exemplo 1: Associação em Série para Alimentação de Iluminação de Alta Potência

Um refletor de iluminação cênica de segurança requer uma tensão de operação consideravelmente mais elevada do que a fornecida por uma única bateria automotiva comum. Para alimentá-lo em um local remoto, uma equipe técnica associa $4$ baterias idênticas de chumbo-ácido em **série aditiva**. Cada bateria possui força eletromotriz nominal $\mathcal{E} = 12\text{ V}$ e resistência interna ôhmica $r = 0{,}25\ \Omega$. O refletor comporta-se eletricamente como um resistor puro de resistência $R = 19\ \Omega$.

Deseja-se determinar:
a) A força eletromotriz equivalente ($\mathcal{E}_{\text{eq}}$) e a resistência interna equivalente ($r_{\text{eq}}$) do banco de baterias;
b) A intensidade da corrente elétrica total ($i$) que percorre o circuito em regime contínuo;
c) A diferença de potencial útil ($U$) estabelecida sobre os terminais do refletor e sobre os polos de cada uma das baterias individuais;
d) A potência gerada total ($P_g$), a potência dissipada interna acumulada ($P_d$), a potência útil consumida pelo refletor ($P_u$) e o rendimento elétrico global ($\eta$) do sistema.

#### Resolução Passo a Passo:

**Etapa 1: Determinação dos parâmetros equivalentes da associação em série**
Como as $4$ baterias estão associadas em série cooperativa ($n = 4$):
$$\mathcal{E}_{\text{eq}} = n \cdot \mathcal{E} = 4 \times 12\text{ V} = 48\text{ V}$$
$$r_{\text{eq}} = n \cdot r = 4 \times 0{,}25\ \Omega = 1{,}00\ \Omega$$

Portanto, o conjunto de baterias equivale a um único gerador elétrico real caracterizado por $\mathcal{E}_{\text{eq}} = 48\text{ V}$ e $r_{\text{eq}} = 1{,}00\ \Omega$.

**Etapa 2: Cálculo da intensidade de corrente pela Lei de Pouillet**
A corrente total que percorre o circuito em malha única fechada contendo o refletor $R = 19\ \Omega$ é dada por:
$$i = \frac{\mathcal{E}_{\text{eq}}}{R + r_{\text{eq}}} = \frac{48\text{ V}}{19\ \Omega + 1{,}00\ \Omega} = \frac{48\text{ V}}{20\ \Omega} = 2{,}40\text{ A}$$

**Etapa 3: Cálculo das diferenças de potencial úteis**
A tensão útil sobre o refletor $R$ é dada diretamente pela Primeira Lei de Ohm:
$$U = R \cdot i = 19\ \Omega \times 2{,}40\text{ A} = 45{,}60\text{ V}$$

Pela equação do gerador global:
$$U = \mathcal{E}_{\text{eq}} - r_{\text{eq}} \cdot i = 48\text{ V} - (1{,}00\ \Omega \times 2{,}40\text{ A}) = 48\text{ V} - 2{,}40\text{ V} = 45{,}60\text{ V}$$

A diferença de potencial útil nos polos de cada bateria individual é:
$$U_{\text{bateria}} = \mathcal{E} - r \cdot i = 12\text{ V} - (0{,}25\ \Omega \times 2{,}40\text{ A}) = 12\text{ V} - 0{,}60\text{ V} = 11{,}40\text{ V}$$

Como esperado pela topologia em série:
$$\sum_{k=1}^4 U_{\text{bateria}} = 4 \times 11{,}40\text{ V} = 45{,}60\text{ V} = U$$

**Etapa 4: Análise de potências e rendimento elétrico global**
- Potência total gerada pelo banco:
$$P_g = \mathcal{E}_{\text{eq}} \cdot i = 48\text{ V} \times 2{,}40\text{ A} = 115{,}20\text{ W}$$
- Potência útil transferida ao refletor:
$$P_u = U \cdot i = 45{,}60\text{ V} \times 2{,}40\text{ A} = 109{,}44\text{ W}$$
- Potência dissipada internamente por Efeito Joule nas baterias:
$$P_d = r_{\text{eq}} \cdot i^2 = 1{,}00\ \Omega \times (2{,}40\text{ A})^2 = 1{,}00 \times 5{,}76 = 5{,}76\text{ W}$$

Verificação do balanço de energia:
$$P_g = P_u + P_d \implies 115{,}20\text{ W} = 109{,}44\text{ W} + 5{,}76\text{ W}$$

O rendimento global da associação é:
$$\eta = \frac{P_u}{P_g} = \frac{109{,}44\text{ W}}{115{,}20\text{ W}} = 0{,}95 \implies 95{,}0\%$$

Esse resultado mostra que a associação em série operou com alto rendimento ($95\%$) porque a resistência externa da carga ($19\ \Omega$) é muito superior à resistência interna equivalente acumulada ($1{,}00\ \Omega$).

---

### Exemplo 2: Associação em Paralelo de Fontes Idênticas para Carga de Baixa Impedância

Um motor elétrico de corrente contínua utilizado em um guincho naval portátil apresenta resistência elétrica equivalente muito baixa, de apenas $R = 1{,}80\ \Omega$. Um engenheiro dispõe de baterias industriais seladas de $\mathcal{E} = 12\text{ V}$ e resistência interna relativamente elevada de $r = 0{,}60\ \Omega$ cada. O engenheiro precisa avaliar o desempenho do sistema em duas configurações distintas:
- **Cenário A:** O motor é acionado por uma única bateria individual isolada;
- **Cenário B:** O motor é acionado por uma associação em **paralelo** de $3$ baterias idênticas ($n = 3$).

Deseja-se comparar rigorosamente:
a) A corrente total drenada pelo motor em cada cenário;
b) A tensão útil efetiva entregue aos bornes do motor;
c) A potência dissipada por calor internamente em cada bateria e no conjunto total;
d) O ganho percentual de potência mecânica disponível no motor no Cenário B em relação ao Cenário A.

#### Resolução Passo a Passo:

**Etapa 1: Análise do Cenário A (Uma única bateria isolada)**
- Parâmetros da fonte: $\mathcal{E}_A = 12\text{ V}$, $r_A = 0{,}60\ \Omega$.
- Corrente no circuito:
$$i_A = \frac{\mathcal{E}_A}{R + r_A} = \frac{12\text{ V}}{1{,}80\ \Omega + 0{,}60\ \Omega} = \frac{12\text{ V}}{2{,}40\ \Omega} = 5{,}00\text{ A}$$
- Tensão útil nos terminais do motor:
$$U_A = R \cdot i_A = 1{,}80\ \Omega \times 5{,}00\text{ A} = 9{,}00\text{ V}$$
Note que a queda interna de tensão foi substancial: $r_A \cdot i_A = 0{,}60 \times 5{,}00 = 3{,}00\text{ V}$ (uma perda de $25\%$ da força eletromotriz nominal).
- Potência útil entregue ao motor:
$$P_{u,A} = U_A \cdot i_A = 9{,}00\text{ V} \times 5{,}00\text{ A} = 45{,}00\text{ W}$$
- Potência dissipada internamente na bateria:
$$P_{d,A} = r_A \cdot i_A^2 = 0{,}60\ \Omega \times (5{,}00\text{ A})^2 = 0{,}60 \times 25{,}00 = 15{,}00\text{ W}$$

**Etapa 2: Análise do Cenário B (Três baterias idênticas em paralelo)**
- Parâmetros equivalentes da associação paralela ($n = 3$):
$$\mathcal{E}_{\text{eq},B} = \mathcal{E} = 12\text{ V}$$
$$r_{\text{eq},B} = \frac{r}{n} = \frac{0{,}60\ \Omega}{3} = 0{,}20\ \Omega$$
- Corrente total no motor:
$$i_B = \frac{\mathcal{E}_{\text{eq},B}}{R + r_{\text{eq},B}} = \frac{12\text{ V}}{1{,}80\ \Omega + 0{,}20\ \Omega} = \frac{12\text{ V}}{2{,}00\ \Omega} = 6{,}00\text{ A}$$
- Corrente que atravessa cada bateria individual:
$$i_{\text{bateria}} = \frac{i_B}{n} = \frac{6{,}00\text{ A}}{3} = 2{,}00\text{ A}$$
- Tensão útil nos terminais do motor:
$$U_B = R \cdot i_B = 1{,}80\ \Omega \times 6{,}00\text{ A} = 10{,}80\text{ V}$$
A queda interna de tensão caiu para apenas $12\text{ V} - 10{,}80\text{ V} = 1{,}20\text{ V}$.
- Potência útil entregue ao motor:
$$P_{u,B} = U_B \cdot i_B = 10{,}80\text{ V} \times 6{,}00\text{ A} = 64{,}80\text{ W}$$
- Potência dissipada internamente em cada bateria individual:
$$P_{d,\text{ind}} = r \cdot (i_{\text{bateria}})^2 = 0{,}60\ \Omega \times (2{,}00\text{ A})^2 = 0{,}60 \times 4{,}00 = 2{,}40\text{ W}$$
- Potência dissipada térmica acumulada nas $3$ baterias:
$$P_{d,\text{total},B} = 3 \times P_{d,\text{ind}} = 3 \times 2{,}40\text{ W} = 7{,}20\text{ W}$$
Observe que:
$$r_{\text{eq},B} \cdot i_B^2 = 0{,}20\ \Omega \times (6{,}00\text{ A})^2 = 0{,}20 \times 36{,}00 = 7{,}20\text{ W}$$

**Etapa 3: Comparação crítica entre os dois cenários**
- Comparação do aquecimento interno individual: No Cenário A, a bateria única dissipava $15{,}00\text{ W}$ em seu núcleo. No Cenário B, cada bateria dissipa apenas $2{,}40\text{ W}$, representando uma redução de aquecimento individual de:
$$\frac{15{,}00 - 2{,}40}{15{,}00} \times 100\% = 84{,}0\%$$
- Ganho de potência útil no motor:
$$\Delta P_u = \frac{P_{u,B} - P_{u,A}}{P_{u,A}} \times 100\% = \frac{64{,}80\text{ W} - 45{,}00\text{ W}}{45{,}00\text{ W}} \times 100\% = \frac{19{,}80}{45{,}00} \times 100\% = 44{,}0\%$$

O guincho naval ganhou $44\%$ de potência útil, as baterias operam muito mais frias e a vida útil do sistema eletroquímico é amplamente preservada pela divisão de carga proporcionada pela associação em paralelo.

---

### Exemplo 3: O Perigo da Associação em Paralelo de Baterias Não Idênticas

Um operador inexperiente decide ligar em paralelo duas baterias automotivas de mesma tensão nominal declarada ($12\text{ V}$), sem verificar seu estado prévio de carga. 
- A **Bateria 1** está plenamente recarregada e em perfeito estado, apresentando força eletromotriz real $\mathcal{E}_1 = 12{,}80\text{ V}$ e resistência interna $r_1 = 0{,}04\ \Omega$;
- A **Bateria 2** está profundamente descarregada e envelhecida, apresentando força eletromotriz real $\mathcal{E}_2 = 11{,}60\text{ V}$ e resistência interna $r_2 = 0{,}06\ \Omega$.

Deseja-se determinar:
a) A intensidade da corrente de circulação parasitária ($i_{\text{circ}}$) estabelecida na malha interna fechada quando os bornes externos permanecem completamente em aberto (sem nenhuma carga externa conectada);
b) A potência térmica dissipada por Efeito Joule em cada uma das baterias nessa condição de vazio;
c) O comportamento do circuito caso uma carga externa de resistência $R = 2{,}00\ \Omega$ seja conectada em paralelo aos nós comuns da associação, calculando a corrente em cada ramo ($i_1$, $i_2$ e $i_{\text{carga}}$) e a tensão terminal comum ($U_{AB}$).

#### Resolução Passo a Passo:

**Etapa 1: Circulação parasitária em regime de circuito aberto ($R \to \infty$)**
Quando as duas baterias são conectadas polo positivo com polo positivo e polo negativo com polo negativo, sem carga externa, elas formam uma malha interna fechada simples.

Aplicando a Segunda Lei de Kirchhoff percorrendo a malha no sentido horário (sentido imposto pela bateria de maior força eletromotriz $\mathcal{E}_1$):
$$\mathcal{E}_1 - r_1 \cdot i_{\text{circ}} - r_2 \cdot i_{\text{circ}} - \mathcal{E}_2 = 0$$

Isolando a corrente de circulação:
$$i_{\text{circ}} = \frac{\mathcal{E}_1 - \mathcal{E}_2}{r_1 + r_2} = \frac{12{,}80\text{ V} - 11{,}60\text{ V}}{0{,}04\ \Omega + 0{,}06\ \Omega} = \frac{1{,}20\text{ V}}{0{,}10\ \Omega} = 12{,}00\text{ A}$$

Circula continuamente uma corrente massiva de $12{,}00\text{ A}$ entre as duas baterias, sem que nenhum aparelho útil esteja ligado aos terminais! A Bateria 1 descarrega-se fornecendo $12\text{ A}$, enquanto a Bateria 2 atua como receptor forçado, absorvendo $12\text{ A}$.

**Etapa 2: Potência dissipada internamente em vazio**
- Potência dissipada no interior da Bateria 1:
$$P_{d1} = r_1 \cdot i_{\text{circ}}^2 = 0{,}04\ \Omega \times (12{,}00\text{ A})^2 = 0{,}04 \times 144 = 5{,}76\text{ W}$$
- Potência dissipada no interior da Bateria 2:
$$P_{d2} = r_2 \cdot i_{\text{circ}}^2 = 0{,}06\ \Omega \times (12{,}00\text{ A})^2 = 0{,}06 \times 144 = 8{,}64\text{ W}$$
- Potência térmica total dissipada:
$$P_{d,\text{total}} = P_{d1} + P_{d2} = 5{,}76\text{ W} + 8{,}64\text{ W} = 14{,}40\text{ W}$$
Essa dissipação contínua de mais de $14\text{ W}$ concentrada em caixas seladas e mal ventiladas provoca superaquecimento acelerado e risco de danos estruturais permanentes às placas de chumbo.

**Etapa 3: Conexão de uma carga externa de $R = 2{,}00\ \Omega$**
Conectando a carga de $R = 2{,}00\ \Omega$ aos nós comuns $A$ e $B$, montamos as equações das correntes e tensões pelo método dos nós e malhas de Kirchhoff.

Seja $U_{AB}$ a diferença de potencial elétrico comum entre os nós positivos ($A$) e negativos ($B$).
Para o ramo da Bateria 1 (adotando sentido de corrente saindo de $A$):
$$U_{AB} = \mathcal{E}_1 - r_1 \cdot i_1 \implies i_1 = \frac{\mathcal{E}_1 - U_{AB}}{r_1} = \frac{12{,}80 - U_{AB}}{0{,}04}$$

Para o ramo da Bateria 2 (adotando sentido de corrente saindo de $A$):
$$U_{AB} = \mathcal{E}_2 - r_2 \cdot i_2 \implies i_2 = \frac{\mathcal{E}_2 - U_{AB}}{r_2} = \frac{11{,}60 - U_{AB}}{0{,}06}$$

Para o ramo da carga externa $R = 2{,}00\ \Omega$:
$$i_R = \frac{U_{AB}}{R} = \frac{U_{AB}}{2{,}00}$$

Pela Primeira Lei de Kirchhoff no nó $A$ (a soma das correntes que convergem ao nó iguala a soma das que saem):
$$i_1 + i_2 = i_R$$

Substituindo as expressões em função de $U_{AB}$:
$$\frac{12{,}80 - U_{AB}}{0{,}04} + \frac{11{,}60 - U_{AB}}{0{,}06} = \frac{U_{AB}}{2{,}00}$$

Multiplicando todos os termos da equação pelo mínimo múltiplo comum dos denominadores ($0{,}12$):
$$3 \times (12{,}80 - U_{AB}) + 2 \times (11{,}60 - U_{AB}) = 0{,}06 \times U_{AB}$$
$$38{,}40 - 3 \cdot U_{AB} + 23{,}20 - 2 \cdot U_{AB} = 0{,}06 \cdot U_{AB}$$
$$61{,}60 - 5 \cdot U_{AB} = 0{,}06 \cdot U_{AB}$$
$$5{,}06 \cdot U_{AB} = 61{,}60 \implies U_{AB} = \frac{61{,}60}{5{,}06} \approx 12{,}1739\text{ V}$$

Calculando agora as correntes em cada ramo com a tensão nodal $U_{AB} \approx 12{,}174\text{ V}$:
- Corrente drenada pela carga externa:
$$i_R = \frac{12{,}174\text{ V}}{2{,}00\ \Omega} \approx 6{,}087\text{ A}$$
- Corrente fornecida pela Bateria 1:
$$i_1 = \frac{12{,}80\text{ V} - 12{,}174\text{ V}}{0{,}04\ \Omega} = \frac{0{,}626\text{ V}}{0{,}04\ \Omega} = 15{,}65\text{ A}$$
- Corrente no ramo da Bateria 2:
$$i_2 = \frac{11{,}60\text{ V} - 12{,}174\text{ V}}{0{,}06\ \Omega} = \frac{-0{,}574\text{ V}}{0{,}06\ \Omega} \approx -9{,}567\text{ A}$$

A corrente $i_2$ resultou **negativa**! Isso significa que o sentido real da corrente através da Bateria 2 é oposto ao que foi adotado: em vez de a Bateria 2 ajudar a fornecer energia à carga, ela está **sendo recarregada forçadamente** pela Bateria 1 com uma corrente reversa de aproximadamente $9{,}57\text{ A}$.

Verificação no nó $A$:
$$i_1 = i_R + |i_2| \implies 15{,}65\text{ A} \approx 6{,}087\text{ A} + 9{,}567\text{ A} = 15{,}654\text{ A}$$

A Bateria 1 está sobrecarregada, fornecendo mais de $15{,}6\text{ A}$ (dos quais $6{,}1\text{ A}$ vão para a carga útil e $9{,}57\text{ A}$ são desperdiçados forçando corrente contra a Bateria 2). Este exemplo demonstra de forma inequívoca o desastre operacional que constitui associar fontes desiguais em paralelo.

---

### Exemplo 4: Projeto de Painel Solar Fotovoltaico em Associação Mista

Um módulo solar fotovoltaico de silício cristalino é projetado para acionar uma minibomba d'água de corrente contínua em uma instalação agrícola autônoma. O módulo é composto por $36$ células solares elementares idênticas, cada uma produzindo, sob insolação padrão de $1000\text{ W/m}^2$, uma força eletromotriz em circuito aberto $\mathcal{E} = 0{,}60\text{ V}$ e apresentando resistência interna $r = 0{,}10\ \Omega$.

As $36$ células são organizadas em uma associação mista matricial com $m = 2$ ramos paralelos idênticos, contendo $s = 18$ células conectadas em série em cada ramo ($N = 18 \times 2 = 36$ células). A minibomba d'água acoplada ao painel comporta-se como uma carga resistiva de resistência ôhmica equivalente $R = 4{,}10\ \Omega$.

Deseja-se determinar:
a) A força eletromotriz equivalente ($\mathcal{E}_{\text{eq}}$) e a resistência interna equivalente ($r_{\text{eq}}$) do módulo fotovoltaico completo;
b) A intensidade da corrente elétrica total ($i$) entregue à minibomba e a corrente que circula em cada ramo de células ($i_{\text{ramo}}$);
c) A diferença de potencial útil ($U$) nos bornes de conexão da minibomba;
d) A potência mecânica e hidráulica absorvida pela bomba ($P_u$), a potência dissipada interna acumulada no painel ($P_d$) e o rendimento elétrico ($\eta$) do painel solar sob essa condição operacional;
e) O valor da resistência de carga $R_{\text{ótima}}$ que deveria ser acoplada ao painel para extrair dele a máxima potência útil teórica possível, calculando essa potência máxima ($P_{u,\text{max}}$).

#### Resolução Passo a Passo:

**Etapa 1: Determinação dos parâmetros equivalentes da associação mista**
- Para cada um dos $2$ ramos contendo $18$ células em série:
$$\mathcal{E}_{\text{ramo}} = s \cdot \mathcal{E} = 18 \times 0{,}60\text{ V} = 10{,}80\text{ V}$$
$$r_{\text{ramo}} = s \cdot r = 18 \times 0{,}10\ \Omega = 1{,}80\ \Omega$$

- Para a associação mista global composta pelos $m = 2$ ramos idênticos em paralelo:
$$\mathcal{E}_{\text{eq}} = \mathcal{E}_{\text{ramo}} = 10{,}80\text{ V}$$
$$r_{\text{eq}} = \frac{r_{\text{ramo}}}{m} = \frac{1{,}80\ \Omega}{2} = 0{,}90\ \Omega$$

O módulo solar completo comporta-se eletrodinamicamente como uma única fonte com $\mathcal{E}_{\text{eq}} = 10{,}80\text{ V}$ e $r_{\text{eq}} = 0{,}90\ \Omega$.

**Etapa 2: Cálculo das correntes na carga e nos ramos**
A intensidade de corrente total drenada pela minibomba com $R = 4{,}10\ \Omega$ é:
$$i = \frac{\mathcal{E}_{\text{eq}}}{R + r_{\text{eq}}} = \frac{10{,}80\text{ V}}{4{,}10\ \Omega + 0{,}90\ \Omega} = \frac{10{,}80\text{ V}}{5{,}00\ \Omega} = 2{,}16\text{ A}$$

A corrente que flui por cada um dos dois ramos paralelos do módulo é:
$$i_{\text{ramo}} = \frac{i}{m} = \frac{2{,}16\text{ A}}{2} = 1{,}08\text{ A}$$

Cada uma das $36$ células solares é percorrida por uma corrente moderada de apenas $1{,}08\text{ A}$, o que evita o estresse térmico dos contatos metálicos de silício.

**Etapa 3: Cálculo da diferença de potencial útil**
A tensão elétrica aplicada aos bornes da minibomba é dada por:
$$U = R \cdot i = 4{,}10\ \Omega \times 2{,}16\text{ A} = 8{,}856\text{ V}$$

Pela equação do gerador equivalente:
$$U = \mathcal{E}_{\text{eq}} - r_{\text{eq}} \cdot i = 10{,}80\text{ V} - (0{,}90\ \Omega \times 2{,}16\text{ A}) = 10{,}80\text{ V} - 1{,}944\text{ V} = 8{,}856\text{ V}$$

**Etapa 4: Análise do balanço de potências e rendimento elétrico**
- Potência útil consumida pela minibomba:
$$P_u = U \cdot i = 8{,}856\text{ V} \times 2{,}16\text{ A} \approx 19{,}13\text{ W}$$
- Potência elétrica total gerada pela conversão fotovoltaica:
$$P_g = \mathcal{E}_{\text{eq}} \cdot i = 10{,}80\text{ V} \times 2{,}16\text{ A} \approx 23{,}33\text{ W}$$
- Potência dissipada internamente por Efeito Joule nas células:
$$P_d = r_{\text{eq}} \cdot i^2 = 0{,}90\ \Omega \times (2{,}16\text{ A})^2 = 0{,}90 \times 4{,}6656 \approx 4{,}20\text{ W}$$

Verificação do balanço energético:
$$P_g = P_u + P_d \implies 23{,}33\text{ W} = 19{,}13\text{ W} + 4{,}20\text{ W}$$

Rendimento elétrico do gerador fotovoltaico:
$$\eta = \frac{P_u}{P_g} = \frac{19{,}13\text{ W}}{23{,}33\text{ W}} \approx 0{,}82 \implies 82{,}0\%$$

**Etapa 5: Condição de máxima transferência de potência útil**
Pelo Teorema de Transferência de Potência Máxima, a carga externa ótima ($R_{\text{ótima}}$) que maximiza a potência útil extraída do painel deve igualar com precisão a resistência interna equivalente:
$$R_{\text{ótima}} = r_{\text{eq}} = 0{,}90\ \Omega$$

Nessa condição operacional especial:
- A nova corrente de trabalho seria:
$$i_{\text{ótima}} = \frac{\mathcal{E}_{\text{eq}}}{2 \cdot r_{\text{eq}}} = \frac{10{,}80\text{ V}}{2 \times 0{,}90\ \Omega} = \frac{10{,}80\text{ V}}{1{,}80\ \Omega} = 6{,}00\text{ A}$$
- A tensão útil sobre essa carga ótima seria:
$$U_{\text{ótima}} = \frac{\mathcal{E}_{\text{eq}}}{2} = \frac{10{,}80\text{ V}}{2} = 5{,}40\text{ V}$$
- A potência útil máxima absoluta extraída seria:
$$P_{u,\text{max}} = U_{\text{ótima}} \cdot i_{\text{ótima}} = 5{,}40\text{ V} \times 6{,}00\text{ A} = 32{,}40\text{ W}$$
- O rendimento elétrico nessa condição seria de exatamente $50\%$.

Em sistemas fotovoltaicos reais de alta eficiência, conversores eletrônicos conhecidos como rastreadores de ponto de máxima potência (*MPPT - Maximum Power Point Trackers*) modulam dinamicamente a impedância aparente vista pelo painel para mantê-lo operando continuamente próximo a esse ponto de máxima extração de energia solar.

---

## Erros Comuns

| Padrão de Erro | Explicação | Raciocínio Corretivo |
|---|---|---|
| **Somar Forças Eletromotrizes em Associação em Paralelo** | O estudante supõe intuitivamente que conectar duas baterias de $1{,}5\text{ V}$ em paralelo resultará em uma tensão equivalente de $3{,}0\text{ V}$, transpondo erroneamente a regra da associação em série. | A ligação em paralelo impõe que todos os terminais estejam submetidos aos mesmos dois nós elétricos equipotenciais. Para geradores idênticos em paralelo, a diferença de potencial entre os nós em vazio é constante: $\mathcal{E}_{\text{eq}} = \mathcal{E}$. O ganho reside na capacidade de corrente e na diminuição da resistência interna ($r_{\text{eq}} = r/n$), nunca na elevação da tensão. |
| **Supor que a Resistência Interna Reduz em Associações em Série** | Acreditar que, por haver mais baterias alimentando o circuito em série, o sistema global oferece menor oposição interna ao fluxo das cargas. | A corrente elétrica é obrigada a atravessar sequencialmente cada eletrólito e eletrodo de cada gerador ligado em série. Pela natureza aditiva do percurso condutor, as resistências internas somam-se algebricamente ($r_{\text{eq}} = \sum r_k$). Em associações com muitas células em série, a resistência interna acumulada pode se tornar tão alta a ponto de restringir severamente o rendimento se a carga for pequena. |
| **Associar Baterias de Diferentes Tensões ou Estados de Carga em Paralelo** | Conectar em paralelo acumuladores com forças eletromotrizes desiguais ($\mathcal{E}_1 \neq \mathcal{E}_2$), imaginando que elas simplesmente fornecerão uma tensão média sem efeitos colaterais adversos. | A diferença de força eletromotriz cria uma malha interna fechada mesmo sem carga externa. Como as resistências internas são mínimas, estabelece-se uma violenta corrente parasitária de circulação ($i_{\text{circ}} = \frac{\mathcal{E}_1 - \mathcal{E}_2}{r_1 + r_2}$) que descarrega a bateria mais forte e sobrecarrega perigosamente a mais fraca, gerando calor excessivo, gases e risco de explosão. |
| **Subtrair a Resistência Interna ao Inverter um Gerador na Série** | Ao analisar uma associação em série com um elemento em oposição de polaridade ($\mathcal{E}_{\text{eq}} = \mathcal{E}_1 - \mathcal{E}_2$), o aluno calcula erroneamente a resistência equivalente subtraindo as resistências internas ($r_{\text{eq}} = r_1 - r_2$). | A oposição geométrica da força eletromotriz inverte apenas o trabalho químico de conversão de energia (fazendo o elemento funcionar como receptor). A resistência ôhmica da matéria, contudo, é uma grandeza puramente dissipativa e sempre se opõe ao movimento dos portadores de carga, somando-se invariavelmente: $r_{\text{eq}} = r_1 + r_2$. |
| **Ignorar a Resistência Interna no Cálculo de Curto-Circuito de Associações** | Supor que a corrente de curto-circuito de um banco de baterias em série é infinita ou proporcional ao quadrado do número de elementos. | Ao colocar uma associação em curto-circuito ($R = 0$), a corrente é estritamente limitada pela resistência interna equivalente. Para $n$ geradores idênticos em série, $i_{\text{cc}} = \frac{n \cdot \mathcal{E}}{n \cdot r} = \frac{\mathcal{E}}{r}$. Portanto, a corrente de curto-circuito de $n$ geradores idênticos em série é idêntica à de uma única bateria isolada, embora a potência térmica total liberada no evento seja multiplicada por $n$. |

*(Nota de Integração: Usado pelo Mob.me para corrigir proativamente e pelo SPA para gerar alternativas incorretas nos quizzes futuros)*

---

## Conexões Interdisciplinares

### Eletromobilidade e Engenharia Automotiva: Packs de Baterias e o Papel Crítico do BMS

Nos veículos elétricos modernos (EVs), o trem de força requer tensões operacionais elevadas — tipicamente entre $400\text{ V}$ e $800\text{ V}$ — para fornecer potências mecânicas de centenas de cavalos mantendo a intensidade de corrente em níveis que viabilizem condutores de cobre leves e eficientes. Como uma célula eletroquímica elementar de íons de lítio (como a célebre célula cilíndrica $21700$ ou $4680$) fornece apenas uma força eletromotriz nominal de aproximadamente $3{,}7\text{ V}$, a engenharia veicular concebe os denominados **packs de baterias** estruturados rigorosamente em associações mistas complexas (Alvarenga; Máximo, 2018, p. 354).

Por exemplo, uma arquitetura veicular designada por $96\text{s}4\text{p}$ conecta $96$ blocos em série, cada um formado por $4$ células em paralelo, totalizando $384$ células de tração. A ligação em série eleva a força eletromotriz do pack para cerca de $355\text{ V}$ ($96 \times 3{,}7\text{ V}$), enquanto as $4$ células em paralelo quadruplicam a capacidade de corrente e a energia acumulada em ampères-hora ($\text{Ah}$). 

Contudo, devido a variações mínimas de fabricação e gradientes térmicos no interior do chassi veicular, células reais desenvolvem resistências internas e taxas de envelhecimento ligeiramente distintas ao longo do tempo. Se deixadas desreguladas, as células mais fracas sofreriam sobretensão durante a recarga regenerativa ou subdescarga durante acelerações bruscas, desencadeando reações exotérmicas perigosas. A solução obrigatória é a inclusão do **Sistema de Gerenciamento de Baterias** (*Battery Management System* - BMS), uma unidade de controle eletrônico microprocessada que monitora individualmente a tensão e a temperatura de cada módulo e executa o **balanceamento ativo ou passivo de carga**, dissipando pequenas frações de energia de células com excesso de tensão ou transferindo carga entre ramos paralelos para manter todo o arranjo em perfeito equilíbrio operacional.

### Transição Energética e Sustentabilidade: Topologia de Strings em Usinas Fotovoltaicas

Na geração de energia solar fotovoltaica conectada à rede de distribuição, os princípios de associação em série e em paralelo ditam o dimensionamento físico dos parques geradores e a escolha da tecnologia de inversores de potência. Cada painel solar comercial é composto pela associação interna em série de $60$, $72$ ou $144$ meios-células de silício. No arranjo do campo gerador externo, múltiplos painéis são conectados em série formando as denominadas **strings fotovoltaicas** (Halliday; Resnick; Walker, 2016, p. 220).

A conexão em série em strings eleva a tensão de corrente contínua para patamares entre $600\text{ V}$ e $1500\text{ V}$, o que minimiza drasticamente as perdas ôhmicas por Efeito Joule ($P_{\text{diss}} = R_{\text{linha}} \cdot i^2$) ao longo das dezenas de quilômetros de cabos coletores que conduzem a energia até a subestação inversora central. Posteriormente, múltiplas strings de igual comprimento e orientação são associadas em **paralelo** nas caixas de junção (*string boxes*), somando as correntes geradas para alimentar os grandes inversores de frequência que convertem a corrente contínua em corrente alternada sincronizada com a rede elétrica trifásica nacional.

A compreensão precisa das limitações da associação em série revela ainda o impacto crítico do sombreamento parcial: se uma única célula ou painel em uma string sofrer sombreamento por árvores ou sujeira, sua resistência interna cresce e sua produção de corrente cai drasticamente. Como todos os elementos da série compartilham a mesma corrente, o elemento sombreado restringe o fluxo de toda a string e passa a dissipar a energia das demais células na forma de um ponto quente (*hotspot*), exigindo a instalação de **diodos de desvio (*bypass*)** antiparalelos para contornar a célula afetada e proteger o módulo fotovoltaico contra queima.

### Eletroquímica e Físico-Química: Cinética de Eletrodos e a Degradação da Resistência Interna

A origem física e química da resistência interna e das limitações das associações elétricas reside na termodinâmica e na cinética eletroquímica que governam o interior das células galvânicas. Em uma bateria recarregável, a força eletromotriz teórica é determinada diretamente pela diferença entre os potenciais de redução padrão dos pares redox que constituem o ânodo e o cátodo, de acordo com a célebre Equação de Nernst (Tipler; Mosca, 2009, p. 802).

A resistência interna ôhmica não decorre apenas da condutividade elétrica dos coletores de corrente metálicos, mas é predominantemente composta por três impedâncias dinâmicas fundamentais:
1. A resistência ôhmica do eletrólito líquido ou polimérico ao transporte iônico de cátions (como íons de lítio $\text{Li}^+$ ou prótons $\text{H}^+$);
2. A resistência de transferência de carga através da dupla camada elétrica na interface eletrodo-eletrólito;
3. A polarização por concentração devida à lentidão dos processos de difusão de massa no interior dos materiais ativos sólidos.

À medida que uma bateria é submetida a sucessivos ciclos de carga e descarga em associações elétricas, ocorrem fenômenos físico-químicos irreversíveis de envelhecimento: crescimento da camada de interface sólida-eletrólito (*Solid Electrolyte Interphase* - SEI), dissolução de metais de transição, formação de dendritos microscópicos e microfissuras mecânicas nas partículas ativas decorrentes da contração e expansão volumétrica. Esse processo contínuo degrada a cinética iônica e eleva progressivamente a resistência interna ($r$) da célula. 

Quando várias baterias operam associadas, as células com maior elevação de resistência interna aquecem-se mais intensamente durante a descarga ($P_d = r \cdot i^2$), acelerando ainda mais sua própria degradação química em um ciclo de realimentação positiva. Compreender a modelagem de circuitos de geradores reais permite a cientistas e engenheiros de materiais projetar novos eletrólitos em estado sólido e nanopartículas que reduzem a resistência interna e prolongam a vida útil de acumuladores elétricos em todo o planeta (Brasil, 2018, p. 558).

---

## Resumo para Revisão

- **Gerador Real:** Dispositivo transdutor que converte energias não elétricas em energia potencial elétrica. É caracterizado pela força eletromotriz ($\mathcal{E}$) e pela resistência interna ($r$).
- **Equação Canônica do Gerador:** $U = \mathcal{E} - r \cdot i$, em que $U$ decresce linearmente com o aumento da corrente $i$.
- **Corrente de Curto-Circuito:** Obtida para $U = 0$, sendo calculada por $i_{\text{cc}} = \frac{\mathcal{E}}{r}$. Condição de máximo perigo térmico e rendimento nulo ($\eta = 0$).
- **Associação de Geradores em Série:** Conexão consecutiva unindo polo positivo ao polo negativo do elemento adjacente.
  - Força eletromotriz equivalente: $\mathcal{E}_{\text{eq}} = \sum_{k=1}^n \mathcal{E}_k = \mathcal{E}_1 + \mathcal{E}_2 + \dots + \mathcal{E}_n$.
  - Resistência interna equivalente: $r_{\text{eq}} = \sum_{k=1}^n r_k = r_1 + r_2 + \dots + r_n$.
  - Para $n$ geradores idênticos: $\mathcal{E}_{\text{eq}} = n \cdot \mathcal{E}$ e $r_{\text{eq}} = n \cdot r$.
  - Objetivo principal: Aumentar a tensão útil disponível no circuito.
- **Geradores em Oposição na Série:** O gerador com maior f.e.m. atua como fonte geradora e o com menor f.e.m. comporta-se como receptor (acumulador recarregando). A f.e.m. resultante subtrai ($\mathcal{E}_{\text{eq}} = \mathcal{E}_1 - \mathcal{E}_2$), mas as resistências internas continuam se somando ($r_{\text{eq}} = r_1 + r_2$).
- **Associação de Geradores em Paralelo (Fontes Idênticas):** Polos de mesmo sinal interligados aos mesmos nós comuns.
  - Força eletromotriz equivalente: $\mathcal{E}_{\text{eq}} = \mathcal{E}$ (a tensão não se altera).
  - Resistência interna equivalente: $r_{\text{eq}} = \frac{r}{n}$.
  - Divisão de corrente: Cada gerador fornece apenas uma parcela da corrente total ($i_k = \frac{i}{n}$).
  - Redução térmica: A dissipação interna cai por um fator igual a $n$ ($P_{\text{diss}} = \frac{r \cdot i^2}{n}$).
  - Objetivo principal: Aumentar a capacidade de corrente, reduzir a resistência interna e prolongar a autonomia operacional.
- **Risco de Fontes Não Idênticas em Paralelo:** Quando $\mathcal{E}_1 \neq \mathcal{E}_2$, forma-se uma malha interna fechada mesmo em circuito aberto, gerando uma perigosa corrente parasitária de circulação: $i_{\text{circ}} = \frac{\mathcal{E}_1 - \mathcal{E}_2}{r_1 + r_2}$. Isso provoca descarga espontânea, sobreaquecimento por efeito Joule e risco de fuga térmica.
- **Associação Mista Uniforme ($m$ ramos paralelos com $s$ geradores em série):**
  - Número total de células: $N = s \cdot m$.
  - Força eletromotriz equivalente: $\mathcal{E}_{\text{eq}} = s \cdot \mathcal{E}$.
  - Resistência interna equivalente: $r_{\text{eq}} = \frac{s \cdot r}{m}$.
  - Corrente na carga externa $R$: $i = \frac{s \cdot \mathcal{E}}{R + \frac{s \cdot r}{m}}$.
- **Teorema da Máxima Transferência de Potência:** A potência útil dissipada na carga externa atinge o valor máximo absoluto quando a resistência da carga iguala a resistência interna equivalente da fonte: $R = r_{\text{eq}}$. Nessa condição, o rendimento elétrico do gerador é fixado em $50\%$ ($\eta = 0{,}50$) e $P_{u,\text{max}} = \frac{\mathcal{E}_{\text{eq}}^2}{4 \cdot r_{\text{eq}}}$.
- [Aprofundamento no próximo tópico do currículo: Receptores Elétricos e Circuitos de Múltiplas Malhas](fis3-c10-obj1-receptores-eletricos.md)

*(Nota de Integração: Usado para respostas curtas e futuras sessões de revisão no app)*

---

## Referências

- ALVARENGA, Beatriz; MÁXIMO, Antônio. **Física: Volume 3 - Eletromagnetismo e Física Moderna**. 2. ed. São Paulo: Scipione, 2018.
- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular**: Educação é a Base. Brasília: MEC/SEB, 2018.
- HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. **Fundamentos de Física: Volume 3 - Eletromagnetismo**. 10. ed. Rio de Janeiro: LTC, 2016.
- SEARS, Francis Weston; ZEMANSKY, Mark Waldo; YOUNG, Hugh D.; FREEDMAN, Roger A. **Física III: Eletromagnetismo**. 14. ed. São Paulo: Pearson Education do Brasil, 2016.
- TIPLER, Paul A.; MOSCA, Gene. **Física para Cientistas e Engenheiros: Volume 2 - Eletricidade e Magnetismo, Óptica**. 6. ed. Rio de Janeiro: LTC, 2009.

---

> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`fis3-c09-obj2-associacao-geradores-exercicios.md`) utilizando a skill **Exercise Creator**.

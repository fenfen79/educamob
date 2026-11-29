---
série: "3ª Série"
disciplina: "Física"
unidade_tematica: "Eletromagnetismo"
objeto_de_conhecimento: "Aplicações da Indução: Transformadores e Transmissão de Energia"
habilidades:
  - "EM13CNT103"
  - "EM13CNT106"
  - "EM13CNT301"
  - "EM13CNT307"
  - "EM13CNT308"
ebook_fonte: "fis3-c16-obj1-transformadores-geradores-ca.md"
nivel_dificuldade: "misto"
total_exercicios: 60
distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"
status_revisao: "pendente"
---

# Banco de Exercícios: Transformadores e Transmissão de Energia Elétrica

## Nível Básico (Questões 01 a 20)

<!-- id: q01 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Transformadores e Transmissao de Energia -->
1. Um transformador elétrico ideal é um dispositivo que opera fundamentando-se diretamente no princípio físico da:
- A) indução eletromagnética mútua entre dois enrolamentos acoplados por um núcleo ferromagnético.
- B) dilatação térmica dos condutores de cobre.
- C) atração eletrostática entre cargas elétricas em repouso.
- D) emissão termoiônica em tubos a vácuo.
- E) piezoeletricidade de cristais de quartzo.

**Gabarito:** A
*Comentário:* O transformador funciona pela indução mútua: a corrente alternada no enrolamento primário cria um fluxo magnético variável no núcleo ferromagnético, o qual induz uma f.e.m. alternada no enrolamento secundário.

<!-- id: q02 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Transformadores e Transmissao de Energia -->
2. A relação fundamental entre as tensões eficazes no primário ($U_1$) e secundário ($U_2$) e o número de espiras correspondentes ($N_1$ e $N_2$) em um transformador ideal é dada por:
- A) $\frac{U_1}{U_2} = \frac{N_2}{N_1}$
- B) $\frac{U_1}{U_2} = \left(\frac{N_1}{N_2}\right)^2$
- C) $U_1 \cdot U_2 = N_1 \cdot N_2$
- D) $\frac{U_1}{U_2} = \frac{N_1}{N_2}$
- E) $U_1 + U_2 = N_1 + N_2$

**Gabarito:** D
*Comentário:* Em um transformador ideal com o mesmo fluxo concatenado em cada espira: $U_1 = N_1 \frac{d\Phi}{dt}$ e $U_2 = N_2 \frac{d\Phi}{dt} \implies \frac{U_1}{U_2} = \frac{N_1}{N_2}$.

<!-- id: q03 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Transformadores e Transmissao de Energia -->
3. Em um transformador ideal (com rendimento de $100\%$, sem perdas de energia), a relação de conservação da potência aparente estabelece que:
- A) $P_1 = 2 P_2$
- B) $P_1 = P_2 \implies U_1 \cdot I_1 = U_2 \cdot I_2$
- C) $P_1 \cdot P_2 = 1$
- D) $U_1 \cdot I_2 = U_2 \cdot I_1$
- E) a potência no secundário é sempre nula.

**Gabarito:** B
*Comentário:* Por conservação da energia sem perdas térmicas, a potência fornecida ao primário deve ser integralmente transferida à carga no secundário: $P_1 = P_2 \implies U_1 I_1 = U_2 I_2$.

<!-- id: q04 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Transformadores e Transmissao de Energia -->
4. A relação entre as correntes elétricas eficazes no primário ($I_1$) e secundário ($I_2$) e o número de espiras ($N_1$ e $N_2$) em um transformador ideal é:
- A) $\frac{I_1}{I_2} = \frac{N_1}{N_2}$
- B) $\frac{I_1}{I_2} = \left(\frac{N_2}{N_1}\right)^2$
- C) $I_1 \cdot I_2 = N_1 \cdot N_2$
- D) $\frac{I_1}{I_2} = \frac{N_2}{N_1}$
- E) $I_1 = I_2$, independentemente do número de espiras.

**Gabarito:** D
*Comentário:* Combinando $U_1 I_1 = U_2 I_2$ com $U_1/U_2 = N_1/N_2$, obtém-se $\frac{I_1}{I_2} = \frac{U_2}{U_1} = \frac{N_2}{N_1}$. Quando a tensão é elevada, a corrente é reduzida na mesma proporção.

<!-- id: q05 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Transformadores e Transmissao de Energia -->
5. Um transformador possui $N_1 = 1.000$ espiras no primário e $N_2 = 200$ espiras no secundário. Ao ligar o primário em uma rede de corrente alternada de $U_1 = 220\text{ V}$, a tensão fornecida no secundário ($U_2$) é:
- A) $44\text{ V}$
- B) $22\text{ V}$
- C) $88\text{ V}$
- D) $110\text{ V}$
- E) $1.100\text{ V}$

**Gabarito:** A
*Comentário:* Pela relação de transformação: $U_2 = U_1 \cdot \frac{N_2}{N_1} = 220\text{ V} \times \frac{200}{1.000} = 220 \times 0{,}20 = 44\text{ V}$.

<!-- id: q06 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Transformadores e Transmissao de Energia -->
6. Um transformador que possui número de espiras no secundário superior ao número de espiras no primário ($N_2 > N_1$) é classificado como um transformador:
- A) rebaixador de tensão.
- B) inversor de frequência pura.
- C) retificador de corrente contínua.
- D) elevador de tensão.
- E) atenuador resistivo passivo.

**Gabarito:** D
*Comentário:* Se $N_2 > N_1$, a relação $U_2 / U_1 = N_2 / N_1 > 1 \implies U_2 > U_1$, tratando-se de um transformador elevador de tensão (step-up).

<!-- id: q07 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Transformadores e Transmissao de Energia -->
7. Se os terminais do enrolamento primário de um transformador convencional forem conectados a uma bateria automotiva de corrente contínua constante ($12\text{ V CC}$), a tensão contínua em regime permanente obtida no secundário em aberto será:
- A) $120\text{ V}$
- B) $240\text{ V}$
- C) pulsante com frequência de $60\text{ Hz}$.
- D) $-12\text{ V}$ invertida.
- E) rigorosamente nula ($0\text{ V}$), com risco iminente de queima do primário por superaquecimento.

**Gabarito:** E
*Comentário:* Em corrente contínua pura estável, a corrente é constante ($di/dt = 0$), logo o fluxo magnético no núcleo é estático ($d\Phi/dt = 0$). Pela Lei de Faraday, nenhuma tensão é induzida no secundário em regime CC permanente. A ausência de força contraeletromotriz provoca sobrecorrente destrutiva no primário.

<!-- id: q08 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Transformadores e Transmissao de Energia -->
8. A principal razão técnica e econômica pela qual a energia elétrica é transmitida a longas distâncias das usinas geradoras até as cidades em altíssima tensão (ex: $230\text{ kV}$ ou $500\text{ kV}$) é:
- A) aumentar a velocidade dos elétrons livres até quase a velocidade da luz.
- B) converter a corrente alternada em calor antes de chegar às residências.
- C) permitir o uso de cabos condutores de espessura de vários metros.
- D) evitar que raios caiam sobre as torres de transmissão.
- E) reduzir drasticamente a corrente elétrica transmitida, minimizando as perdas de potência por efeito Joule nos cabos ($P = R \cdot I^2$).

**Gabarito:** E
*Comentário:* Para transmitir uma dada potência $P = U \cdot I$, elevar a tensão $U$ reduz a corrente $I$ na mesma proporção. Como a perda nos condutores dissipa-se por efeito Joule proporcional a $I^2$ ($P_{\text{perda}} = R_{\text{linha}} I^2$), a perda de energia cai com o quadrado da elevação da tensão.

<!-- id: q09 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Transformadores e Transmissao de Energia -->
9. A relação matemática entre o valor de pico de uma tensão senoidal alternada ($U_{\text{máx}}$) e o seu respectivo valor eficaz ($U_{\text{rms}}$) é dada por:
- A) $U_{\text{rms}} = U_{\text{máx}} \cdot \sqrt{2}$
- B) $U_{\text{rms}} = \frac{U_{\text{máx}}}{\sqrt{2}} \approx 0{,}707 \cdot U_{\text{máx}}$
- C) $U_{\text{rms}} = 2 \cdot U_{\text{máx}}$
- D) $U_{\text{rms}} = \frac{U_{\text{máx}}}{2}$
- E) $U_{\text{rms}} = \frac{U_{\text{máx}}}{\pi}$

**Gabarito:** B
*Comentário:* O valor eficaz de uma onda senoidal pura representa o valor contínuo equivalente que dissiparia a mesma potência térmica média em um resistor, valendo $U_{\text{rms}} = \frac{U_{\text{máx}}}{\sqrt{2}}$.

<!-- id: q10 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Transformadores e Transmissao de Energia -->
10. A tensão elétrica nominal padrão de uma tomada residencial no Brasil é indicada como $127\text{ V}$ (ou $220\text{ V}$). Esse valor especificado nas normas técnicas refere-se à:
- A) tensão de pico instantânea absoluta.
- B) tensão eficaz (valor RMS) da corrente alternada.
- C) tensão média aritmética ao longo de um ciclo completo (que é nula).
- D) frequência da rede multiplicada pelo tempo.
- E) resistência interna do gerador hidrelétrico.

**Gabarito:** B
*Comentário:* Todas as tensões e correntes nominais de equipamentos de corrente alternada expressam seus valores eficazes (Root Mean Square - RMS), os quais determinam a potência e o aquecimento útil real.

<!-- id: q11 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Transformadores e Transmissao de Energia -->
11. Se a tensão eficaz de uma rede residencial for de $U_{\text{rms}} = 127\text{ V}$, a amplitude máxima de pico dessa tensão senoidal ($U_{\text{máx}} = U_{\text{rms}} \sqrt{2}$) vale aproximadamente:
- A) $180\text{ V}$
- B) $150\text{ V}$
- C) $127\text{ V}$
- D) $220\text{ V}$
- E) $254\text{ V}$

**Gabarito:** A
*Comentário:* Multiplicando pelo fator $\sqrt{2} \approx 1{,}4142$: $U_{\text{máx}} = 127 \times 1{,}4142 \approx 179{,}6\text{ V} \approx 180\text{ V}$.

<!-- id: q12 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Transformadores e Transmissao de Energia -->
12. Um transformador ideal redutor de tensão recebe $U_1 = 220\text{ V}$ no primário e fornece $U_2 = 110\text{ V}$ a uma carga que consome corrente $I_2 = 4\text{ A}$. A corrente $I_1$ demandada no primário da rede vale:
- A) $1\text{ A}$
- B) $8\text{ A}$
- C) $4\text{ A}$
- D) $2\text{ A}$
- E) $16\text{ A}$

**Gabarito:** D
*Comentário:* Pela conservação da potência no transformador ideal: $U_1 \cdot I_1 = U_2 \cdot I_2 \implies 220 \times I_1 = 110 \times 4 \implies 220 I_1 = 440 \implies I_1 = 2\text{ A}$.

<!-- id: q13 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Transformadores e Transmissao de Energia -->
13. O núcleo ferromagnético de um transformador é constituído por lâminas delgadas de aço-silício eletricamente isoladas entre si por verniz com o objetivo fundamental de:
- A) reduzir as perdas por correntes de Foucault (parasitas) que circulam no núcleo.
- B) aumentar a condução térmica para o ambiente.
- C) permitir a circulação de corrente contínua entre as lâminas.
- D) dobrar a frequência de operação da rede elétrica.
- E) evitar a dilatação mecânica sob alta pressão.

**Gabarito:** A
*Comentário:* O empilhamento de lâminas isoladas restringe o caminho geométrico disponível para as correntes de Foucault induzidas no ferro, diminuindo intensamente as perdas de potência por efeito Joule no núcleo.

<!-- id: q14 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Transformadores e Transmissao de Energia -->
14. A frequência padrão da corrente alternada gerada e distribuída pelo Sistema Interligado Nacional (SIN) no Brasil é de:
- A) $25\text{ Hz}$
- B) $50\text{ Hz}$
- C) $100\text{ Hz}$
- D) $60\text{ Hz}$
- E) $120\text{ Hz}$

**Gabarito:** D
*Comentário:* No Brasil, o padrão unificado de frequência para o sistema elétrico de geração, transmissão e distribuição em corrente alternada é de $60\text{ Hz}$ (60 ciclos completos por segundo).

<!-- id: q15 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Transformadores e Transmissao de Energia -->
15. Em uma usina hidrelétrica, a sequência básica de transformações sucessivas de energia para produção de eletricidade é:
- A) energia potencial gravitacional da água $\to$ energia cinética do fluxo $\to$ energia mecânica de rotação da turbina $\to$ energia elétrica no alternador.
- B) energia nuclear $\to$ energia térmica $\to$ energia elétrica.
- C) energia química dos combustíveis $\to$ energia cinética $\to$ energia potencial eletrostática.
- D) energia solar fotovoltaica $\to$ calor $\to$ rotação mecânica.
- E) energia magnética pura $\to$ energia de empuxo.

**Gabarito:** A
*Comentário:* A água represada no reservatório possui energia potencial gravitacional que se converte em cinética na descida pelos dutos forçados, acionando a turbina hidráulica (energia mecânica) que gira o rotor do gerador, induzindo energia elétrica.

<!-- id: q16 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Transformadores e Transmissao de Energia -->
16. Um transformador real apresenta rendimento $\eta = 90\%$ e recebe uma potência de entrada de $P_{\text{entrada}} = 1.000\text{ W}$ no enrolamento primário. A potência útil fornecida à carga no secundário é:
- A) $100\text{ W}$
- B) $900\text{ W}$
- C) $810\text{ W}$
- D) $1.000\text{ W}$
- E) $1.111\text{ W}$

**Gabarito:** B
*Comentário:* O rendimento é $\eta = \frac{P_{\text{útil}}}{P_{\text{entrada}}} \implies P_{\text{útil}} = \eta \cdot P_{\text{entrada}} = 0{,}90 \times 1.000\text{ W} = 900\text{ W}$.

<!-- id: q17 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Transformadores e Transmissao de Energia -->
17. No transformador da questão anterior, a quantidade de potência perdida na forma de calor no núcleo e nos enrolamentos vale:
- A) $50\text{ W}$
- B) $100\text{ W}$
- C) $150\text{ W}$
- D) $200\text{ W}$
- E) zero

**Gabarito:** B
*Comentário:* A potência dissipada por perdas é a diferença entre a potência de entrada e a potência útil: $P_{\text{perda}} = P_{\text{entrada}} - P_{\text{útil}} = 1.000\text{ W} - 900\text{ W} = 100\text{ W}$.

<!-- id: q18 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Transformadores e Transmissao de Energia -->
18. Em um carregador de smartphone conectado a uma tomada de $127\text{ V}$, a tensão contínua típica fornecida na porta USB de saída para carregar a bateria de íons de lítio é de aproximadamente:
- A) $1{,}5\text{ V}$
- B) $60{,}0\text{ V}$
- C) $24{,}0\text{ V}$
- D) $5{,}0\text{ V}$
- E) $127{,}0\text{ V}$

**Gabarito:** D
*Comentário:* Carregadores padrão USB utilizam transformadores rebaixadores e fontes chaveadas com retificadores para converter os $127\text{ V}$ alternados da rede em tensão contínua estabilizada de $5{,}0\text{ V}$ (ou tensões gerenciadas de carga rápida de até $9\text{ V}$ ou $12\text{ V}$).

<!-- id: q19 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Transformadores e Transmissao de Energia -->
19. Um transformador ideal possui $N_1 = 500$ espiras e $N_2 = 1.500$ espiras. Se o primário for alimentado com tensão eficaz de $U_1 = 120\text{ V}$, a tensão eficaz no secundário vale:
- A) $40\text{ V}$
- B) $120\text{ V}$
- C) $240\text{ V}$
- D) $360\text{ V}$
- E) $480\text{ V}$

**Gabarito:** D
*Comentário:* A relação de transformação é $N_2 / N_1 = 1.500 / 500 = 3$. Logo: $U_2 = 3 \times U_1 = 3 \times 120\text{ V} = 360\text{ V}$.

<!-- id: q20 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Transformadores e Transmissao de Energia -->
20. As perdas de energia que ocorrem nos enrolamentos de fios de cobre de um transformador real decorrem da resistência elétrica dos próprios condutores e são comumente denominadas na engenharia de:
- A) perdas por histerese magnética.
- B) perdas dielétricas por radiação de micro-ondas.
- C) perdas no cobre ou perdas por efeito Joule ($R I^2$).
- D) dispersão coronal de alta frequência.
- E) ruído acústico de magnetostrição pura.

**Gabarito:** C
*Comentário:* As perdas nos condutores são chamadas perdas no cobre (copper losses), decorrentes do efeito Joule $P = R_{\text{fios}} I^2$ devido à resistividade do metal sob corrente.

## Nível Intermediário (Questões 21 a 40)

<!-- id: q21 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Transformadores e Transmissao de Energia -->
21. Uma linha de transmissão com resistência elétrica total de $R_{\text{linha}} = 10\,\Omega$ deve transmitir uma potência de $P = 100\text{ kW}$ ($1{,}0 \times 10^5\text{ W}$) a uma cidade. Se a transmissão for realizada sob uma tensão de $U_A = 10\text{ kV}$ ($1{,}0 \times 10^4\text{ V}$), a potência dissipada por efeito Joule ao longo dos cabos da linha será de:
- A) $50\text{ kW}$
- B) $5\text{ kW}$
- C) $10\text{ kW}$
- D) $20\text{ kW}$
- E) $1\text{ kW}$

**Gabarito:** E
*Comentário:* A corrente na linha sob $10\text{ kV}$ é $I_A = \frac{P}{U_A} = \frac{100.000\text{ W}}{10.000\text{ V}} = 10\text{ A}$. A perda por efeito Joule na linha é: $P_{\text{perda}} = R_{\text{linha}} \cdot I_A^2 = 10\,\Omega \times (10\text{ A})^2 = 10 \times 100 = 1.000\text{ W} = 1\text{ kW}$ (apenas $1\%$ de perda).

<!-- id: q22 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Transformadores e Transmissao de Energia -->
22. Se a mesma potência de $100\text{ kW}$ da questão anterior fosse transmitida através da mesma linha de $10\,\Omega$ sob uma tensão de apenas $U_B = 1\text{ kV}$ ($1.000\text{ V}$), a potência dissipada nos cabos passaria a ser:
- A) $10\text{ kW}$
- B) $25\text{ kW}$
- C) $50\text{ kW}$
- D) $200\text{ kW}$
- E) $100\text{ kW}$ (toda a potência gerada seria integralmente perdida como calor na fiação)

**Gabarito:** E
*Comentário:* Sob $1.000\text{ V}$, a corrente necessária seria $I_B = \frac{100.000\text{ W}}{1.000\text{ V}} = 100\text{ A}$. A perda Joule seria $P_{\text{perda}} = 10\,\Omega \times (100\text{ A})^2 = 10 \times 10.000 = 100.000\text{ W} = 100\text{ kW}$. A redução de 10 vezes na tensão aumentou as perdas em 100 vezes ($10^2$), dissipando toda a energia transmitida.

<!-- id: q23 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Transformadores e Transmissao de Energia -->
23. Um transformador ideal alimenta um resistor de carga de $R_L = 10\,\Omega$ conectado ao secundário. Sabendo que o transformador possui relação de espiras $N_1 / N_2 = 5$ e o primário é conectado a uma fonte de $U_1 = 100\text{ V}$, a corrente no secundário ($I_2$) e a corrente no primário ($I_1$) valem:
- A) $I_2 = 2\text{ A}$ e $I_1 = 10\text{ A}$
- B) $I_2 = 10\text{ A}$ e $I_1 = 2\text{ A}$
- C) $I_2 = 2\text{ A}$ e $I_1 = 0{,}4\text{ A}$
- D) $I_2 = 5\text{ A}$ e $I_1 = 1\text{ A}$
- E) $I_2 = 4\text{ A}$ e $I_1 = 0{,}8\text{ A}$

**Gabarito:** C
*Comentário:* A tensão no secundário é $U_2 = U_1 \cdot \frac{N_2}{N_1} = 100 \times \frac{1}{5} = 20\text{ V}$. A corrente na carga é $I_2 = \frac{U_2}{R_L} = \frac{20\text{ V}}{10\,\Omega} = 2\text{ A}$. A corrente no primário é $I_1 = I_2 \cdot \frac{N_2}{N_1} = 2\text{ A} \times \frac{1}{5} = 0{,}4\text{ A}$.

<!-- id: q24 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Transformadores e Transmissao de Energia -->
24. A resistência refletida (ou impedância aparente vista pelo primário) $R_{\text{in}}$ do circuito da questão anterior ($N_1/N_2 = 5$, $R_L = 10\,\Omega$) é dada por $R_{\text{in}} = \left(\frac{N_1}{N_2}\right)^2 R_L$. O valor dessa resistência equivalente de entrada vale:
- A) $50\,\Omega$
- B) $100\,\Omega$
- C) $500\,\Omega$
- D) $250\,\Omega$
- E) $2\,\Omega$

**Gabarito:** D
*Comentário:* Aplicando a relação do casamento de impedâncias: $R_{\text{in}} = \left(\frac{N_1}{N_2}\right)^2 R_L = (5)^2 \times 10\,\Omega = 25 \times 10 = 250\,\Omega$. Note que conferindo pela Lei de Ohm na entrada: $R_{\text{in}} = U_1 / I_1 = 100\text{ V} / 0{,}4\text{ A} = 250\,\Omega$.

<!-- id: q25 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Transformadores e Transmissao de Energia -->
25. Uma subestação rebaixadora de distribuição urbana recebe energia a $U_1 = 13{,}8\text{ kV}$ ($13.800\text{ V}$) e alimenta um transformador de poste trifásico com relação para fase-neutro que fornece $U_2 = 220\text{ V}$. Se o secundário alimenta um conjunto de residências consumindo uma potência aparente de $P = 66\text{ kVA}$, a corrente total fornecida no secundário ($I_2$) e a corrente demandada no primário ($I_1$) valem aproximadamente:
- A) $I_2 = 600\text{ A}$ e $I_1 = 9{,}56\text{ A}$
- B) $I_2 = 150\text{ A}$ e $I_1 = 2{,}39\text{ A}$
- C) $I_2 = 300\text{ A}$ e $I_1 = 4{,}78\text{ A}$
- D) $I_2 = 300\text{ A}$ e $I_1 = 9{,}56\text{ A}$
- E) $I_2 = 100\text{ A}$ e $I_1 = 1{,}60\text{ A}$

**Gabarito:** C
*Comentário:* No secundário: $I_2 = \frac{P}{U_2} = \frac{66.000\text{ VA}}{220\text{ V}} = 300\text{ A}$. No primário: $I_1 = \frac{P}{U_1} = \frac{66.000\text{ VA}}{13.800\text{ V}} \approx 4{,}78\text{ A}$.

<!-- id: q26 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Transformadores e Transmissao de Energia -->
26. Um aparelho de som importado especificado para $110\text{ V}$ consome uma potência de $220\text{ W}$. Para utilizá-lo com segurança em uma rede de $220\text{ V}$, utiliza-se um autotransformador de $220\text{ V} \to 110\text{ V}$. Considerando o dispositivo ideal, as correntes nominais no aparelho e na tomada de $220\text{ V}$ são, respectivamente:
- A) $1\text{ A}$ e $2\text{ A}$
- B) $4\text{ A}$ e $2\text{ A}$
- C) $2\text{ A}$ e $4\text{ A}$
- D) $0{,}5\text{ A}$ e $1\text{ A}$
- E) $2\text{ A}$ e $1\text{ A}$

**Gabarito:** E
*Comentário:* No aparelho (secundário a $110\text{ V}$): $I_2 = \frac{P}{U_2} = \frac{220\text{ W}}{110\text{ V}} = 2\text{ A}$. Na tomada (primário a $220\text{ V}$): $I_1 = \frac{P}{U_1} = \frac{220\text{ W}}{220\text{ V}} = 1\text{ A}$.

<!-- id: q27 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Transformadores e Transmissao de Energia -->
27. Um transformador possui dois enrolamentos secundários independentes: Secundário A com $12\text{ V}$ alimentando uma lâmpada que drena $3\text{ A}$, e Secundário B com $24\text{ V}$ alimentando um relé que consome $1\text{ A}$. Se o primário é alimentado com $120\text{ V}$, a corrente total demandada pela rede no primário do transformador ideal é:
- A) $0{,}25\text{ A}$
- B) $0{,}75\text{ A}$
- C) $0{,}50\text{ A}$
- D) $1{,}00\text{ A}$
- E) $1{,}50\text{ A}$

**Gabarito:** C
*Comentário:* A potência total consumida pelas duas cargas secundárias é $P_{\text{total}} = P_A + P_B = (12\text{ V} \times 3\text{ A}) + (24\text{ V} \times 1\text{ A}) = 36\text{ W} + 24\text{ W} = 60\text{ W}$. Pela conservação da potência: $P_1 = P_{\text{total}} \implies U_1 \cdot I_1 = 60\text{ W} \implies 120 \times I_1 = 60 \implies I_1 = \frac{60}{120} = 0{,}50\text{ A}$.

<!-- id: q28 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Transformadores e Transmissao de Energia -->
28. Em uma usina termoelétrica a biomassa de cana-de-açúcar, a queima de bagaço produz vapor sob alta pressão que gira turbinas a vapor conectadas a geradores síncronos de $13{,}8\text{ kV}$. Um transformador elevador eleva a tensão para $138\text{ kV}$ para injetar $50\text{ MW}$ no sistema elétrico. A corrente que flui pela linha de alta tensão de $138\text{ kV}$ vale aproximadamente:
- A) $362\text{ A}$
- B) $36\text{ A}$
- C) $724\text{ A}$
- D) $1.200\text{ A}$
- E) $3.623\text{ A}$

**Gabarito:** A
*Comentário:* Pela relação da potência elétrica monofásica equivalente: $I = \frac{P}{U} = \frac{50 \times 10^6\text{ W}}{138 \times 10^3\text{ V}} = \frac{50.000}{138} \approx 362{,}3\text{ A} \approx 362\text{ A}$.

<!-- id: q29 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Transformadores e Transmissao de Energia -->
29. A perda de potência mecânica por histerese magnética em um transformador com núcleo de ferro operando sob corrente alternada de frequência $f$ decorre do fato de que:
- A) os elétrons livres sofrem fissão atômica.
- B) o alinhamento e reversão cíclica periódica dos domínios magnéticos de Weiss dissipam calor devido ao atrito molecular interno no retículo cristalino.
- C) a permeabilidade do vácuo anula-se periodicamente.
- D) o cobre dos fios funde-se superficialmente.
- E) a frequência da onda decai a zero a cada meio ciclo.

**Gabarito:** B
*Comentário:* A histerese decorre do atraso entre a indução $\vec{B}$ e a excitação $\vec{H}$. A cada ciclo de reversão do campo alternado, a energia equivalente à área interna do laço de histerese é dissipada irreversivelmente como calor na estrutura cristalina do núcleo.

<!-- id: q30 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Transformadores e Transmissao de Energia -->
30. Em um aerogerador de energia eólica de $2\text{ MW}$, as pás do rotor giram a baixa rotação (cerca de $15\text{ rpm}$). Para que o gerador elétrico interno funcione na rotação nominal eficiente de $1.500\text{ rpm}$, utiliza-se um sistema mecânico denominado:
- A) diferencial autoblocante.
- B) caixa multiplicadora de engrenagens (gearbox).
- C) turbocompressor de admissão.
- D) reostato hidrostático.
- E) inversor eletroquímico.

**Gabarito:** B
*Comentário:* A caixa de engrenagens multiplicadora (gearbox) converte a rotação lenta e de alto torque do eixo principal das pás em alta velocidade angular no eixo de entrada do gerador elétrico síncrono ou de indução.

<!-- id: q31 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Transformadores e Transmissao de Energia -->
31. Um transformador monofásico de ensaio possui ensaio a vazio com perdas no ferro medidas em $P_{\text{ferro}} = 120\text{ W}$ e ensaio em curto-circuito com perdas no cobre de $P_{\text{cobre}} = 180\text{ W}$ quando opera a plena carga. Se a potência nominal fornecida à carga sob essas condições for de $P_{\text{carga}} = 5{,}7\text{ kW}$ ($5.700\text{ W}$), o rendimento percentual do transformador a plena carga vale:
- A) $90\%$
- B) $93\%$
- C) $95\%$
- D) $97\%$
- E) $99\%$

**Gabarito:** C
*Comentário:* As perdas totais são $P_{\text{perdas}} = P_{\text{ferro}} + P_{\text{cobre}} = 120 + 180 = 300\text{ W}$. A potência total de entrada necessária é $P_{\text{entrada}} = P_{\text{carga}} + P_{\text{perdas}} = 5.700 + 300 = 6.000\text{ W}$. O rendimento percentual é: $\eta = \frac{P_{\text{carga}}}{P_{\text{entrada}}} = \frac{5.700}{6.000} = 0{,}95 = 95\%$.

<!-- id: q32 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Transformadores e Transmissao de Energia -->
32. Em uma máquina de solda a arco elétrico por transformador, para fundir o eletrodo e a chapa de aço exige-se uma corrente elétrica altíssima (da ordem de $150\text{ A}$ a $200\text{ A}$) sob uma tensão segura relativamente baixa (da ordem de $20\text{ V}$ a $30\text{ V}$). Para atender a essa exigência alimentando-se em $220\text{ V}$, o transformador interno deve ser:
- A) elevador de tensão e elevador de corrente.
- B) puramente resistivo sem núcleo magnético.
- C) rebaixador de tensão e elevador de corrente.
- D) de relação unitária $1:1$.
- E) isolador de corrente contínua pura.

**Gabarito:** C
*Comentário:* O transformador de solda é um rebaixador de tensão ($220\text{ V} \to 25\text{ V}$); pela conservação de potência ($U_1 I_1 \approx U_2 I_2$), ao rebaixar a tensão por um fator de quase 10, a corrente no secundário é multiplicada pelo mesmo fator, atingindo as centenas de ampères necessárias para o arco elétrico Joule.

<!-- id: q33 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Transformadores e Transmissao de Energia -->
33. Um transformador isolador possui relação de espiras unitária ($N_1 = N_2 \implies U_1 = U_2$). Esse componente é amplamente utilizado em hospitais e bancadas de testes eletrônicos com a finalidade primária de:
- A) duplicar a potência consumida pela carga.
- B) acelerar a velocidade de processamento dos computadores.
- C) eliminar completamente a necessidade de fiação de retorno.
- D) retificar a onda senoidal em corrente contínua pura.
- E) isolar galvanicamente o circuito de saída da rede de aterramento pública, prevenindo choques elétricos graves por contato acidental com uma das fases.

**Gabarito:** E
*Comentário:* O transformador de isolação desacopla galvanicamente o circuito secundário do neutro aterrado da concessionária. Como nenhum dos polos do secundário está ligado à terra, o usuário que tocar acidentalmente em um dos fios não fecha circuito pelo solo, prevenindo choques elétricos fatais.

<!-- id: q34 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Transformadores e Transmissao de Energia -->
34. Um transformador com derivação central (center-tap) no secundário possui $N_1 = 1.000$ espiras no primário e $N_2 = 100 + 100$ espiras no secundário. Se o primário é alimentado com $220\text{ V}$, as tensões disponíveis entre a derivação central e cada uma das extremidades, e entre as duas extremidades livres são, respectivamente:
- A) $22\text{ V}$ e $44\text{ V}$
- B) $11\text{ V}$ e $22\text{ V}$
- C) $44\text{ V}$ e $88\text{ V}$
- D) $110\text{ V}$ e $220\text{ V}$
- E) $12\text{ V}$ e $24\text{ V}$

**Gabarito:** A
*Comentário:* Entre o centro e cada metade ($100$ espiras): $U = 220 \times \frac{100}{1.000} = 22\text{ V}$. Entre os dois extremos somados ($200$ espiras): $U_{\text{total}} = 220 \times \frac{200}{1.000} = 44\text{ V}$.

<!-- id: q35 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Transformadores e Transmissao de Energia -->
35. As perdas de energia por efeito corona (ou descarga corona) em linhas de transmissão aéreas de extra-alta tensão (como $500\text{ kV}$) ocorrem quando:
- A) o ar seco se torna supercondutor.
- B) os pássaros pousam nos isoladores cerâmicos.
- C) a água da chuva congela instantaneamente sobre os cabos.
- D) as linhas cruzam rios caudalosos.
- E) o campo elétrico na superfície dos condutores metálicos supera a rigidez dielétrica do ar circunvizinho, ionizando o ar e gerando eflúvios luminosos, ozônio e chiado acústico com perda contínua de energia.

**Gabarito:** E
*Comentário:* O Efeito Corona ocorre quando o gradiente de potencial elétrico na superfície de condutores finos de alta tensão ultrapassa a rigidez dielétrica do ar ($\approx 30\text{ kV/cm}$), ionizando o ar ao redor e dissipando energia na forma de luz azulada, ruído acústico e perdas elétricas.

<!-- id: q36 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Transformadores e Transmissao de Energia -->
36. Para reduzir o efeito corona e diminuir o gradiente de campo elétrico superficial em linhas de transmissão de $500\text{ kV}$, a engenharia de potência adota a solução técnica de:
- A) substituir os cabos de alumínio por fios de nylon isolante.
- B) reduzir a distância entre as fases e o solo para $1\text{ metro}$.
- C) desligar as linhas durante as horas de sol intenso.
- D) utilizar feixes de condutores múltiplos (ex: 3 ou 4 cabos subcondutores paralelos mantidos afastados por espaçadores em cada fase).
- E) pintar os cabos de preto fosco.

**Gabarito:** D
*Comentário:* O uso de feixes de condutores por fase (bundle conductors) aumenta o raio geométrico equivalente da fase sem aumentar excessivamente a massa de metal, diminuindo drasticamente a densidade de carga superficial e o campo elétrico na borda, o que extingue o efeito corona.

<!-- id: q37 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Transformadores e Transmissao de Energia -->
37. Um transformador elevador de alta potência possui óleo mineral isolante no interior de sua carcaça selada de aço com aletas de radiador externas. As duas funções primordiais desempenhadas pelo óleo mineral nesse equipamento são:
- A) queimar para gerar calor complementar e lubrificar engrenagens giratórias.
- B) evitar a propagação de ondas de rádio.
- C) conduzir corrente elétrica contínua entre o primário e o secundário.
- D) atrair o oxigênio para provocar oxidação acelerada.
- E) prover isolamento elétrico dielétrico superior ao do ar e atuar como fluido refrigerante térmico transportando calor dos enrolamentos para os radiadores por convecção.

**Gabarito:** E
*Comentário:* O óleo mineral tem alta rigidez dielétrica (evita centelhamento interno em alta tensão) e circula por convecção natural ou forçada retirando calor do núcleo e enrolamentos para dissipá-lo nos trocadores de calor externos.

<!-- id: q38 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Transformadores e Transmissao de Energia -->
38. Um circuito inversor de frequência (inversor CC/CA) empregado em sistemas fotovoltaicos solares desempenha a função de converter a:
- A) corrente contínua gerada pelas placas solares em corrente alternada sincronizada em tensão e frequência ($127/220\text{ V}, 60\text{ Hz}$) com a rede elétrica da concessionária.
- B) corrente alternada da rede em calor por efeito Joule.
- C) luz solar diretamente em rotação mecânica de turbinas hidráulicas.
- D) energia potencial gravitacional em energia cinética dos elétrons livres.
- E) frequência de $60\text{ Hz}$ em corrente contínua para motores a combustão.

**Gabarito:** A
*Comentário:* Os módulos solares geram energia em corrente contínua (CC). O inversor solar utiliza pontes semicondutoras (IGBTs) comandadas por PWM para converter essa energia em corrente alternada (CA) a $60\text{ Hz}$ com forma de onda senoidal pura para alimentação residencial e injeção na rede.

<!-- id: q39 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Transformadores e Transmissao de Energia -->
39. Em uma usina termoelétrica convencional a gás natural em ciclo combinado, a eficiência térmica global de conversão da energia química do combustível em energia elétrica atinge patamares da ordem de:
- A) $10\%$ a $15\%$
- B) $20\%$ a $25\%$
- C) $55\%$ a $60\%$
- D) $95\%$ a $99\%$
- E) rigorosamente $100\%$

**Gabarito:** C
*Comentário:* Ciclos combinados utilizam turbinas a gás na primeira etapa e aproveitam os gases quentes de exaustão em uma caldeira de recuperação para gerar vapor para uma turbina a vapor secundária, elevando o rendimento termodinâmico global a cerca de $55\text{ a }60\%$.

<!-- id: q40 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Transformadores e Transmissao de Energia -->
40. Um transformador monofásico ideal de $10\text{ kVA}$ possui $U_1 = 2.200\text{ V}$ e $U_2 = 220\text{ V}$. As correntes nominais de plena carga no primário e no secundário valem, respectivamente:
- A) $10{,}0\text{ A}$ e $100{,}0\text{ A}$
- B) $2{,}20\text{ A}$ e $22{,}0\text{ A}$
- C) $4{,}55\text{ A}$ e $45{,}5\text{ A}$
- D) $1{,}00\text{ A}$ e $10{,}0\text{ A}$
- E) $0{,}45\text{ A}$ e $4{,}55\text{ A}$

**Gabarito:** C
*Comentário:* A potência aparente nominal é $S = 10\text{ kVA} = 10.000\text{ VA}$. A corrente primária nominal é $I_1 = \frac{S}{U_1} = \frac{10.000}{2.200} \approx 4{,}55\text{ A}$. A corrente secundária nominal é $I_2 = \frac{S}{U_2} = \frac{10.000}{220} \approx 45{,}45\text{ A} \approx 45{,}5\text{ A}$.

## Nível Difícil (Questões 41 a 60)

<!-- id: q41 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Transformadores e Transmissao de Energia -->
41. Uma usina hidrelétrica gera uma potência de $P = 500\text{ MW}$ ($5{,}0 \times 10^8\text{ W}$) que é transmitida a um centro consumidor distante através de uma linha trifásica com resistência total por fase de $R = 20\,\Omega$. Compare as perdas totais por efeito Joule se a transmissão for feita em $U_A = 200\text{ kV}$ versus $U_B = 500\text{ kV}$. A redução percentual nas perdas Joule ao elevar a tensão de $200\text{ kV}$ para $500\text{ kV}$ vale:
- A) $40\%$
- B) $60\%$
- C) $75\%$
- D) $84\%$
- E) $96\%$

**Gabarito:** D
- **Etapa 1:** A potência perdida na linha é dada por $P_{\text{perda}} \propto \frac{1}{U^2}$. Portanto: $\frac{P_{\text{perda},B}}{P_{\text{perda},A}} = \left(\frac{U_A}{U_B}\right)^2 = \left(\frac{200}{500}\right)^2 = (0{,}4)^2 = 0{,}16 = 16\%$.
- **Etapa 2:** Como a perda com $500\text{ kV}$ corresponde a apenas $16\%$ da perda com $200\text{ kV}$, a redução percentual das perdas é de: $\Delta \% = 100\% - 16\% = 84\%$ de economia de energia na transmissão.

<!-- id: q42 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Transformadores e Transmissao de Energia -->
42. Um transformador real monofásico de $50\text{ kVA}$, $2.400\text{ V} / 240\text{ V}$, $60\text{ Hz}$, possui resistência do enrolamento primário $R_1 = 0{,}80\,\Omega$ e do secundário $R_2 = 0{,}008\,\Omega$. A resistência total equivalente dos enrolamentos referida ao lado de alta tensão (primário), calculada por $R_{\text{eq},1} = R_1 + R_2 \left(\frac{N_1}{N_2}\right)^2$, vale:
- A) $0{,}88\,\Omega$
- B) $1{,}60\,\Omega$
- C) $1{,}20\,\Omega$
- D) $2{,}40\,\Omega$
- E) $3{,}20\,\Omega$

**Gabarito:** B
- **Etapa 1:** A relação de transformação é $\frac{N_1}{N_2} = \frac{2.400\text{ V}}{240\text{ V}} = 10$. O quadrado da relação de espiras é $\left(\frac{N_1}{N_2}\right)^2 = 100$.
- **Etapa 2:** A resistência do secundário refletida para o lado primário é $R_2' = R_2 \times 100 = 0{,}008\,\Omega \times 100 = 0{,}80\,\Omega$. A resistência total equivalente referida ao primário é: $R_{\text{eq},1} = R_1 + R_2' = 0{,}80 + 0{,}80 = 1{,}60\,\Omega$.

<!-- id: q43 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Transformadores e Transmissao de Energia -->
43. No transformador da questão anterior operando a plena carga com fator de potência unitário ($I_1 = \frac{50.000\text{ VA}}{2.400\text{ V}} \approx 20{,}83\text{ A}$ e $R_{\text{eq},1} = 1{,}60\,\Omega$), e sabendo que as perdas no núcleo de ferro por histerese e Foucault totalizam $P_{\text{ferro}} = 250\text{ W}$, o rendimento percentual do transformador sob plena carga vale aproximadamente:
- A) $98{,}1\%$
- B) $97{,}5\%$
- C) $96{,}2\%$
- D) $98{,}9\%$
- E) $99{,}5\%$

**Gabarito:** A
- **Etapa 1:** A perda total no cobre nos dois enrolamentos combinados é $P_{\text{cobre}} = R_{\text{eq},1} \cdot I_1^2 = 1{,}60\,\Omega \times (20{,}83\text{ A})^2 \approx 1{,}60 \times 434 \approx 694\text{ W}$. As perdas totais somam: $P_{\text{perdas}} = P_{\text{cobre}} + P_{\text{ferro}} = 694 + 250 = 944\text{ W}$.
- **Etapa 2:** A potência útil de saída sob fator de potência unitário é $P_{\text{saída}} = 50.000\text{ W}$. A potência total de entrada é $P_{\text{entrada}} = 50.000 + 944 = 50.944\text{ W}$. O rendimento percentual vale: $\eta = \frac{50.000}{50.944} \approx 0{,}98147 \approx 98{,}1\%$.

<!-- id: q44 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Transformadores e Transmissao de Energia -->
44. Em um transformador trifásico industrial conectado em configuração Estrela-Triângulo ($Y-\Delta$), o primário está conectado em estrela ($Y$) recebendo tensão de linha de $U_{L1} = 13{,}8\text{ kV}$ e o secundário está conectado em triângulo ($\Delta$). Cada enrolamento de fase possui relação de espiras por fase $N_{\text{fase},1} / N_{\text{fase},2} = 20$. A tensão de linha disponível nos terminais de saída do secundário em triângulo ($U_{L2}$) é de aproximadamente:
- A) $220\text{ V}$
- B) $398\text{ V}$
- C) $690\text{ V}$
- D) $1.195\text{ V}$
- E) $2.400\text{ V}$

**Gabarito:** B
- **Etapa 1:** No primário em estrela ($Y$), a tensão de fase aplicada sobre cada bobina é $U_{F1} = \frac{U_{L1}}{\sqrt{3}} = \frac{13.800\text{ V}}{1{,}732} \approx 7.967\text{ V}$.
- **Etapa 2:** A tensão induzida na bobina de fase do secundário é $U_{F2} = \frac{U_{F1}}{20} = \frac{7.967}{20} \approx 398{,}4\text{ V}$. Como o secundário está conectado em triângulo ($\Delta$), a tensão de linha é idêntica à tensão de fase: $U_{L2} = U_{F2} \approx 398\text{ V}$.

<!-- id: q45 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Transformadores e Transmissao de Energia -->
45. A curva de rendimento de um transformador de potência atinge seu ponto de rendimento máximo absoluto quando:
- A) a corrente de carga for estritamente nula (operação a vazio).
- B) a tensão do secundário ultrapassar o dobro da tensão nominal.
- C) as perdas variáveis no cobre nos enrolamentos igualam-se exatamente às perdas fixas no núcleo de ferro ($P_{\text{cobre}}(I) = P_{\text{ferro}}$).
- D) a temperatura do óleo isolante atingir $100^\circ\text{C}$.
- E) o transformador for submetido a um curto-circuito pleno nos terminais de saída.

**Gabarito:** C
- **Etapa 1:** O rendimento é $\eta = \frac{P}{P + P_{\text{ferro}} + R_{\text{eq}} I^2} = \frac{U I \cos\phi}{U I \cos\phi + P_{\text{ferro}} + R_{\text{eq}} I^2} = \frac{U \cos\phi}{U \cos\phi + \frac{P_{\text{ferro}}}{I} + R_{\text{eq}} I}$.
- **Etapa 2:** Derivando a função em relação à corrente $I$ e igualando a zero para encontrar o ponto de máximo, obtém-se $-\frac{P_{\text{ferro}}}{I^2} + R_{\text{eq}} = 0 \implies R_{\text{eq}} I^2 = P_{\text{ferro}}$, comprovando que a eficiência máxima ocorre rigorosamente quando as perdas no cobre igualam-se às perdas no ferro.

<!-- id: q46 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Transformadores e Transmissao de Energia -->
46. Uma linha de transmissão de corrente contínua em ultra-alta tensão (HVDC, como a linha de Belo Monte com $\pm 800\text{ kV}$) é preferida em relação à transmissão em corrente alternada (CA) para distâncias superiores a $1.000\text{ km}$ porque:
- A) não exige estações conversoras retificadoras nem inversoras.
- B) a corrente contínua não sofre perdas de reatância indutiva em série nem perdas por correntes capacitivas transversais com o solo, além de permitir o intercâmbio assíncrono entre sistemas não sincronizados.
- C) permite o uso de transformadores convencionais diretamente nas residências sem retificação.
- D) opera com fios de cobre sem sustentação em torres.
- E) elimina totalmente a necessidade de cabos de retorno e de aterramento.

**Gabarito:** B
- **Etapa 1:** Em longas distâncias em corrente alternada, a capacitância e a indutância dos cabos geram imensa potência reativa que sobrecarrega a linha e reduz a estabilidade angular síncrona do sistema.
- **Etapa 2:** Em corrente contínua estável ($f = 0$), a reatância capacitiva e indutiva anulam-se ($X_L = 0, X_C \to \infty$), eliminando perdas reativas e correntes de carregamento capacitivo, viabilizando o transporte de grandes blocos de energia limpa a distâncias continentais superiores a $2.000\text{ km}$ com perdas mínimas.

<!-- id: q47 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Transformadores e Transmissao de Energia -->
47. Um gerador eólico síncrono com rotor de ímãs permanentes de $N = 40$ polos magnéticos gira acoplado diretamente ao eixo das pás a uma velocidade de rotação de $n = 15\text{ rpm}$ sem caixa de engrenagens (Direct Drive). A frequência elétrica fundamental $f$ da corrente alternada gerada no estator desse aerogerador é dada por $f = \frac{P_{\text{polos}} \cdot n}{120}$. O valor da frequência gerada é:
- A) $50\text{ Hz}$
- B) $10\text{ Hz}$
- C) $5\text{ Hz}$
- D) $60\text{ Hz}$
- E) $120\text{ Hz}$

**Gabarito:** C
- **Etapa 1:** A relação clássica de máquinas síncronas entre número de polos $P_{\text{polos}}$, rotação mecânica $n$ em $\text{rpm}$ e frequência elétrica $f$ em $\text{Hz}$ é expressa por: $f = \frac{P_{\text{polos}} \cdot n}{120}$.
- **Etapa 2:** Substituindo $P_{\text{polos}} = 40$ polos e $n = 15\text{ rpm}$: $f = \frac{40 \times 15}{120} = \frac{600}{120} = 5\text{ Hz}$ (essa frequência de $5\text{ Hz}$ é posteriormente retificada para corrente contínua e convertida por inversor para os $60\text{ Hz}$ padrão da rede).

<!-- id: q48 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Transformadores e Transmissao de Energia -->
48. Um transformador com regulação de tensão de $5\%$ possui tensão nominal secundária a vazio de $U_{2,\text{vazio}} = 231\text{ V}$. A regulação percentual de tensão é definida por $Reg\% = \frac{U_{2,\text{vazio}} - U_{2,\text{plena}}}{U_{2,\text{plena}}} \times 100\%$. A tensão real disponível nos terminais do secundário quando o transformador opera a plena carga vale:
- A) $220\text{ V}$
- B) $210\text{ V}$
- C) $225\text{ V}$
- D) $230\text{ V}$
- E) $242\text{ V}$

**Gabarito:** A
- **Etapa 1:** Da fórmula da regulação: $0{,}05 = \frac{231 - U_{2,\text{plena}}}{U_{2,\text{plena}}} \implies 0{,}05 U_{2,\text{plena}} = 231 - U_{2,\text{plena}}$.
- **Etapa 2:** Somando os termos: $1{,}05 U_{2,\text{plena}} = 231 \implies U_{2,\text{plena}} = \frac{231}{1{,}05} = 220\text{ V}$.

<!-- id: q49 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Transformadores e Transmissao de Energia -->
49. Um transformador de corrente (TC) para medição de alta tensão possui relação de corrente nominal de $1.000\text{ A} : 5\text{ A}$ (relação de transformação $200:1$). Por razões críticas de segurança operacional, o enrolamento secundário de um TC **NUNCA** deve ser deixado em circuito aberto enquanto o primário estiver energizado com corrente, pois a abertura do circuito provocará:
- A) o resfriamento imediato do condutor a $0\text{ K}$.
- B) a perda irreversível da carga de todos os capacitores do país.
- C) a reversão da rotação do gerador da usina hidrelétrica.
- D) o curto-circuito imediato da subestação vizinha.
- E) a anulação da f.e.m. desmagnetizante no secundário, fazendo com que todo o fluxo primário sature o núcleo e induza uma sobretensão perigosíssima de milhares de Volts nos terminais abertos, com risco de explosão e choque fatal.

**Gabarito:** E
- **Etapa 1:** Em operação normal, a corrente secundária fechada no amperímetro cria uma f.m.m. desmagnetizante que quase anula a f.m.m. primária, mantendo o fluxo magnético resultante no núcleo em níveis extremamente baixos e seguros.
- **Etapa 2:** Ao abrir o secundário ($I_2 = 0$), cessa a força contraeletromotriz compensadora: toda a imensa corrente primária passa a atuar como corrente de magnetização pura, saturando violentamente o núcleo e induzindo pulsos de altíssima tensão ($> 10.000\text{ V}$) nos terminais do secundário, destruindo a isolação e colocando operadores em perigo mortal.

<!-- id: q50 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Transformadores e Transmissao de Energia -->
50. Uma instalação industrial possui fator de potência baixo de $\cos\phi = 0{,}60$ indutivo consumindo uma potência ativa de $P = 600\text{ kW}$. A potência aparente demandada da subestação é de $S_1 = 1.000\text{ kVA}$. Ao instalar um banco de capacitores em derivação para corrigir o fator de potência para $\cos\phi = 1{,}00$, a nova potência aparente demandada da rede passa a ser de $S_2 = 600\text{ kVA}$. A corrente eficaz fornecida pelos transformadores da subestação é reduzida em uma fração de:
- A) $20\%$
- B) $30\%$
- C) $60\%$
- D) $50\%$
- E) $40\%$

**Gabarito:** E
- **Etapa 1:** A corrente é diretamente proporcional à potência aparente sob tensão constante: $I = \frac{S}{\sqrt{3} U}$.
- **Etapa 2:** A razão entre as correntes antes e após a correção capacitiva é $\frac{I_2}{I_1} = \frac{S_2}{S_1} = \frac{600\text{ kVA}}{1.000\text{ kVA}} = 0{,}60 = 60\%$. Portanto, a redução percentual da corrente na subestação e nos cabos de alimentação é de: $100\% - 60\% = 40\%$ de alívio na capacidade do transformador.

<!-- id: q51 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Transformadores e Transmissao de Energia -->
51. Um autotransformador monofásico possui um enrolamento contínuo único de $N_{\text{total}} = 300$ espiras. Uma derivação intermediária no tap de $N_1 = 200$ espiras é conectada à rede de $200\text{ V}$ e a carga é ligada em todo o enrolamento de $300$ espiras ($N_2 = 300$). A tensão disponível na carga e a vantagem construtiva do autotransformador em relação a um transformador convencional de dois enrolamentos são:
- A) $133\text{ V}$; isolação galvânica total entre entrada e saída.
- B) $300\text{ V}$; menor volume de cobre e ferro e maior rendimento devido ao compartilhamento de espiras.
- C) $300\text{ V}$; consumo nulo de energia em qualquer condição de carga.
- D) $100\text{ V}$; capacidade de transformar corrente contínua pura sem perdas.
- E) $600\text{ V}$; imunidade a sobrecargas atmosféricas de raios.

**Gabarito:** B
- **Etapa 1:** A tensão no secundário é $U_2 = U_1 \cdot \frac{N_2}{N_1} = 200\text{ V} \times \frac{300}{200} = 300\text{ V}$.
- **Etapa 2:** Como parte da potência é transferida por condução metálica direta e apenas uma fração por indução magnética, o autotransformador exige menor quantidade de cobre e aço silício, apresentando menor volume, menor custo e rendimento superior, embora não forneça isolamento galvânico.

<!-- id: q52 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Transformadores e Transmissao de Energia -->
52. Em uma usina hidrelétrica com desnível útil de queda d'água $H = 100\text{ m}$ e vazão volumétrica turbinada de $Q = 200\text{ m}^3\text{/s}$, a densidade da água é $\rho = 1.000\text{ kg/m}^3$ e a aceleração da gravidade é $g = 10\text{ m/s}^2$. Sabendo que o conjunto turbina-gerador opera com rendimento global $\eta = 90\%$, a potência elétrica líquida gerada pela usina vale:
- A) $100\text{ MW}$
- B) $200\text{ MW}$
- C) $180\text{ MW}$
- D) $222\text{ MW}$
- E) $360\text{ MW}$

**Gabarito:** C
- **Etapa 1:** A potência hidráulica bruta teórica disponível na queda d'água é $P_{\text{hid}} = \rho \cdot g \cdot Q \cdot H = 1.000\text{ kg/m}^3 \times 10\text{ m/s}^2 \times 200\text{ m}^3\text{/s} \times 100\text{ m} = 2{,}0 \times 10^8\text{ W} = 200\text{ MW}$.
- **Etapa 2:** Considerando o rendimento global de conversão hidromecânica-elétrica de $90\%$: $P_{\text{el}} = \eta \cdot P_{\text{hid}} = 0{,}90 \times 200\text{ MW} = 180\text{ MW}$.

<!-- id: q53 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Transformadores e Transmissao de Energia -->
53. Um transformador trifásico de distribuição de $150\text{ kVA}$ alimenta uma carga balanceada de $120\text{ kW}$ com fator de potência $\cos\phi = 0{,}80$ indutivo. Sabendo que o transformador opera 24 horas por dia, 30 dias por mês, a energia elétrica ativa consumida pela indústria ao longo de um mês completo de 720 horas de operação vale:
- A) $144{,}0\text{ MWh}$
- B) $108{,}0\text{ MWh}$
- C) $86{,}4\text{ MWh}$
- D) $216{,}0\text{ MWh}$
- E) $288{,}0\text{ MWh}$

**Gabarito:** C
- **Etapa 1:** A energia elétrica ativa consumida é dada pelo produto da potência ativa constante pelo tempo total de faturamento: $E = P \cdot \Delta t$.
- **Etapa 2:** Substituindo $P = 120\text{ kW}$ e $\Delta t = 24 \times 30 = 720\text{ h}$: $E = 120\text{ kW} \times 720\text{ h} = 86.400\text{ kWh} = 86{,}4\text{ MWh}$.

<!-- id: q54 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Transformadores e Transmissao de Energia -->
54. Uma fonte de áudio de alta fidelidade possui impedância de saída de $R_g = 800\,\Omega$ e deve transferir a máxima potência possível a um alto-falante de baixa impedância $R_L = 8\,\Omega$. Para realizar o casamento ideal de impedâncias ($R_g = R_{\text{in}} = (N_1/N_2)^2 R_L$), a relação de espiras $N_1 / N_2$ do transformador de áudio utilizado deve ser rigorosamente:
- A) $10:1$
- B) $5:1$
- C) $50:1$
- D) $100:1$
- E) $1:10$

**Gabarito:** A
- **Etapa 1:** Pelo Teorema da Máxima Transferência de Potência, a impedância vista pelo gerador no primário deve igualar sua resistência interna: $R_{\text{in}} = R_g = 800\,\Omega$.
- **Etapa 2:** Da relação de impedância refletida: $R_{\text{in}} = \left(\frac{N_1}{N_2}\right)^2 R_L \implies 800 = \left(\frac{N_1}{N_2}\right)^2 \times 8 \implies \left(\frac{N_1}{N_2}\right)^2 = \frac{800}{8} = 100 \implies \frac{N_1}{N_2} = \sqrt{100} = 10$ (relação $10:1$).

<!-- id: q55 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Transformadores e Transmissao de Energia -->
55. O fenômeno da magnetostrição em transformadores de potência é responsável direto pelo:
- A) zumbido sonoro audível de baixa frequência (principalmente a $120\text{ Hz}$ na rede de $60\text{ Hz}$) emitido pelo núcleo, devido à contração e expansão mecânica microscópica das lâminas de ferro sob a ação do campo magnético alternado.
- B) congelamento do óleo mineral durante o inverno.
- C) faiscamento contínuo nas buchas de porcelana.
- D) aumento da resistência ôhmica dos enrolamentos em alta frequência.
- E) aparecimento de corrente contínua pura no neutro aterrado.

**Gabarito:** A
- **Etapa 1:** A magnetostrição é uma propriedade dos materiais ferromagnéticos na qual suas dimensões mecânicas lineares sofrem minúsculas deformações cíclicas elásticas quando o estado de magnetização se altera.
- **Etapa 2:** Como a deformação ocorre em ambos os semiciclos da onda (independentemente do sentido do campo magnético $\vec{B}$), a vibração mecânica das lâminas do núcleo ocorre com o dobro da frequência da rede elétrica ($2 \times 60\text{ Hz} = 120\text{ Hz}$), gerando o característico ruído acústico de zumbido emitido pelas subestações.

<!-- id: q56 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Transformadores e Transmissao de Energia -->
56. Em um transformador monofásico real, a corrente de excitação de magnetização $I_\phi$ que circula no primário mesmo quando o secundário está totalmente em circuito aberto (a vazio) compõe-se de duas parcelas ortogonais:
- A) corrente térmica e corrente nuclear.
- B) corrente de saturação de emissão termoiônica.
- C) corrente de fuga superficial e corrente de deslocamento de Maxwell no vácuo.
- D) corrente de Townsend e corrente de ionização secundária.
- E) corrente de magnetização puramente indutiva em quadratura com a tensão ($I_m$) e corrente de perdas no ferro em fase com a tensão ($I_w$).

**Gabarito:** E
- **Etapa 1:** A corrente a vazio $I_\phi$ supre o fluxo magnético no ferro e as perdas internas do transformador sem carga.
- **Etapa 2:** Vetorialmente, decompõe-se na componente em fase $I_w$ (responsável pelas perdas ativas por histerese e Foucault no ferro) e na componente reativa indutiva $I_m$ defasada de $90^\circ$ (responsável por magnetizar o circuito magnético do núcleo), de modo que $I_\phi = \sqrt{I_w^2 + I_m^2}$.

<!-- id: q57 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Transformadores e Transmissao de Energia -->
57. Uma central hidrelétrica reversível (usina reversível de bombeamento) contribui para a estabilidade e segurança energética da matriz elétrica nacional porque:
- A) opera continuamente como carga consumidora sem nunca gerar energia elétrica.
- B) funciona sem conexão com as linhas de transmissão.
- C) queima gás de xisto durante a noite.
- D) elimina o uso de transformadores nas cidades.
- E) bombeia água do reservatório inferior para o reservatório superior nos horários de excesso de geração eólica e solar (energia barata na base), e turbina essa água nos horários de pico de consumo, atuando como uma gigantesca bateria hidromecânica recarregável.

**Gabarito:** E
- **Etapa 1:** A intermitência de fontes renováveis como eólica e solar gera excedentes pontuais de eletricidade que precisam ser armazenados em larga escala para suprir momentos de pico de demanda noturna.
- **Etapa 2:** A usina reversível utiliza motores-bombas durante as horas de excedente para elevar água a um reservatório alto (acumulando energia potencial gravitacional) e inverte o ciclo nos horários de ponta para turbinar a água, gerando eletricidade despachável limpa de resposta ultrarrápida.

<!-- id: q58 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Transformadores e Transmissao de Energia -->
58. Dois transformadores idênticos monofásicos de $220\text{ V} / 110\text{ V}$ operam com seus primários em paralelo ligados a uma rede de $220\text{ V}$. Deseja-se ligar os dois enrolamentos secundários em série aditiva para obter uma tensão combinada de saída de $220\text{ V}$. Para que as tensões se somem algebricamente ($U_{\text{total}} = 110 + 110 = 220\text{ V}$) sem que ocorra um curto-circuito interno de oposição destrutivo, deve-se:
- A) inverter a ligação dos cabos do primário na rede.
- B) conectar um resistor de $1\text{ M}\Omega$ em série.
- C) substituir os núcleos de ferro por ar.
- D) respeitar rigorosamente a polaridade relativa dos enrolamentos identificada pelas marcas de ponto de início das espiras (polaridade aditiva).
- E) desacoplar os dois sistemas fisicamente.

**Gabarito:** D
- **Etapa 1:** As marcas de polaridade instantânea (pontos) indicam os terminais que se encontram no mesmo potencial relativo no mesmo instante de tempo.
- **Etapa 2:** Para associação em série aditiva, o terminal sem ponto do primeiro secundário deve ser conectado ao terminal com ponto do segundo secundário, somando as f.e.m. induzidas em fase ($U_{\text{total}} = U_1 + U_2 = 110 + 110 = 220\text{ V}$); se fossem ligados com mesma polaridade em série, as tensões opor-se-iam gerando $0\text{ V}$.

<!-- id: q59 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Transformadores e Transmissao de Energia -->
59. A "Guerra das Correntes" travada no final do século XIX entre Thomas Edison (defensor do sistema em corrente contínua - CC) e Nikola Tesla/George Westinghouse (defensores do sistema em corrente alternada - CA) foi decidida tecnicamente a favor da corrente alternada fundamentalmente porque:
- A) a corrente alternada não apresentava perdas de energia de nenhum tipo na fiação.
- B) os motores a vapor só operavam sincronizados com $60\text{ Hz}$.
- C) a corrente contínua é intrinsecamente incapaz de acionar lâmpadas incandescentes.
- D) a invenção do transformador em corrente alternada permitiu elevar com extrema facilidade a tensão para transmissão econômica a longas distâncias com perdas Joule mínimas e rebaixá-la com segurança para o consumo final residencial e industrial.
- E) Thomas Edison desistiu de atuar no setor elétrico.

**Gabarito:** D
- **Etapa 1:** O sistema CC de Edison não contava com uma tecnologia eficiente de elevação de tensão estática sem partes móveis, limitando o alcance de transmissão a cerca de $1\text{ a }2\text{ km}$ das usinas a carvão devido às pesadas perdas por efeito Joule na fiação grossa de cobre.
- **Etapa 2:** Tesla e Westinghouse demonstraram que a corrente alternada, combinada com os transformadores e o motor de indução trifásico, permitia elevar as tensões a milhares de Volts para transmissão interestadual de alta eficiência com cabos leves e econômicos e rebaixá-las localmente para níveis seguros, consolidando o padrão global da matriz elétrica moderna.

<!-- id: q60 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Transformadores e Transmissao de Energia -->
60. Um transformador ideal possui primário com $N_1 = 400$ espiras e secundário com $N_2 = 100$ espiras. O primário é conectado a uma fonte senoidal de $U_1 = 120\text{ V}$ eficaz em série com um resistor interno $R_s = 20\,\Omega$. O secundário alimenta uma carga resistiva pura $R_L$. O valor de $R_L$ que maximiza a potência ativa útil transferida à carga secundária e o valor dessa potência máxima são:
- A) $R_L = 2{,}50\,\Omega$ e $P_{\text{máx}} = 180\text{ W}$
- B) $R_L = 1{,}25\,\Omega$ e $P_{\text{máx}} = 180\text{ W}$
- C) $R_L = 5{,}00\,\Omega$ e $P_{\text{máx}} = 90\text{ W}$
- D) $R_L = 10{,}00\,\Omega$ e $P_{\text{máx}} = 360\text{ W}$
- E) $R_L = 20{,}00\,\Omega$ e $P_{\text{máx}} = 720\text{ W}$

**Gabarito:** B
- **Etapa 1:** A máxima transferência de potência do gerador ocorre quando a resistência da carga refletida ao primário iguala a resistência interna da fonte: $R_L' = R_s = 20\,\Omega$. A relação de espiras é $\frac{N_1}{N_2} = \frac{400}{100} = 4$. Da relação refletida: $R_L' = \left(\frac{N_1}{N_2}\right)^2 R_L \implies 20 = (4)^2 R_L = 16 R_L \implies R_L = \frac{20}{16} = 1{,}25\,\Omega$.
- **Etapa 2:** Sob casamento de impedâncias no primário, a tensão sobre a resistência refletida é $U_L' = \frac{U_1}{2} = \frac{120\text{ V}}{2} = 60\text{ V}$. A potência máxima entregue à carga é: $P_{\text{máx}} = \frac{(U_L')^2}{R_L'} = \frac{(60\text{ V})^2}{20\,\Omega} = \frac{3.600}{20} = 180\text{ W}$.

## Referências

1. ALVARENGA, Beatriz; MÁXIMO, Antônio. **Física: Volume Único**. 2. ed. São Paulo: Scipione, 2018.
2. BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**: Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.
3. HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. **Fundamentos de Física: Eletromagnetismo**. 10. ed. Rio de Janeiro: LTC, 2016. v. 3.
4. RAMALHO JÚNIOR, Francisco; FERRARO, Nicolau Gilberto; TOLEDO, Paulo Antônio de. **Os Fundamentos da Física: Eletricidade e Física Moderna**. 11. ed. São Paulo: Moderna, 2014. v. 3.
5. TIPLER, Paul A.; MOSCA, Gene. **Física para Cientistas e Engenheiros: Eletricidade e Magnetismo, Óptica**. 6. ed. Rio de Janeiro: LTC, 2019. v. 2.

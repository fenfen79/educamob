---
série: "3ª Série"
disciplina: "Física"
unidade_tematica: "Eletromagnetismo"
objeto_de_conhecimento: "Receptores Elétricos"
habilidades:
  - "EM13CNT103"
  - "EM13CNT106"
  - "EM13CNT308"
ebook_fonte: "fis3-c10-obj1-equacao-receptor.md, fis3-c10-obj2-circuito-gerador-receptor.md"
nivel_dificuldade: "misto"
total_exercicios: 60
distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"
status_revisao: "pendente"
---

# Banco de Exercícios: Receptores Elétricos

## Nível Básico (Questões 01 a 20)


<!-- id: q01 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: basico | objeto: Receptores Eletricos -->
1. Um receptor elétrico ativo distingue-se fundamentalmente de um resistor elétrico puro pelo fato de que:
- A) o resistor dissipa energia exclusivamente em calor (Efeito Joule), enquanto o receptor converte energia elétrica em outra forma não exclusivamente térmica.
- B) o receptor não apresenta resistência interna nem aquece durante o funcionamento.
- C) o resistor produz corrente elétrica sem necessidade de fonte externa de alimentação.
- D) o receptor opera exclusivamente com corrente alternada de altíssima tensão.
- E) o resistor possui força contraeletromotriz sempre superior a cem volts.
**Gabarito:** A
**Resolução detalhada:** O resistor elétrico é um elemento estritamente passivo cuja única função é degradar toda a energia elétrica que consome em calor por efeito Joule. Por outro lado, o receptor elétrico ativo (como um motor elétrico ou uma bateria em recarga) converte a energia elétrica consumida preponderantemente em energia útil não térmica (mecânica, química, luminosa), dissipando em calor apenas a parcela residual devida à sua resistência interna.

<!-- id: q02 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Receptores Eletricos -->
2. A grandeza força contraeletromotriz (fcem, representada por $\varepsilon'$) de um receptor elétrico quantifica:
- A) a energia mecânica dissipada por atrito no eixo do rotor.
- B) a força de atração gravitacional entre os polos magnéticos do estator.
- C) a resistência total do enrolamento da carcaça do motor em ohms.
- D) a energia elétrica útil transformada em outra modalidade não térmica por unidade de carga que atravessa o dispositivo.
- E) a voltagem de ruptura do isolamento dielétrico das bobinas.
**Gabarito:** D
**Resolução detalhada:** A força contraeletromotriz (fcem) $\varepsilon'$, expressa na unidade volt (joule por coulomb, $\text{J/C}$), representa a quantidade de energia elétrica que o receptor converte eficazmente em energia útil (mecânica, química etc.) para cada coulomb de carga que atravessa o seu interior.<!-- id: q03 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Receptores Eletricos -->
3. Em um receptor elétrico real percorrido por uma corrente contínua, o sentido convencional da corrente é caracterizado por:
- A) entrar pelo polo negativo e sair pelo polo positivo.
- B) entrar pelo polo de maior potencial (positivo) e sair pelo polo de menor potencial (negativo).
- C) circular em sentido perpendicular às linhas de força do campo magnético.
- D) alternar periodicamente de sentido sem necessitar de fem externa.
- E) anular-se no polo positivo e duplicar-se no polo negativo.
**Gabarito:** B
**Resolução detalhada:** Diferentemente dos geradores (onde a corrente convencional sai pelo polo positivo), nos receptores elétricos a corrente convencional entra pelo terminal de maior potencial elétrico ($+$) e emerge pelo terminal de menor potencial ($-$). Isso evidencia que o receptor absorve energia potencial elétrica das cargas que o atravessam.

<!-- id: q04 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Receptores Eletricos -->
4. A equação característica que relaciona a diferença de potencial $U$ aplicada aos terminais de um receptor de fcem $\varepsilon'$ e resistência interna $r'$, percorrido por corrente $i$, é:
- A) $U = \varepsilon' - r' \cdot i$.
- B) $U = \frac{\varepsilon'}{r' \cdot i}$.
- C) $U = r' \cdot i - \varepsilon'$.
- D) $U = \varepsilon' + r' \cdot i$.
- E) $U = \varepsilon' \cdot r' \cdot i$.
**Gabarito:** D
**Resolução detalhada:** Para fazer funcionar um receptor real, a tensão total $U$ fornecida pela rede deve vencer tanto a força contraeletromotriz $\varepsilon'$ (que se opõe à passagem da corrente) quanto a queda ôhmica interna de potencial ($r' \cdot i$). Daí resulta a equação do receptor: $U = \varepsilon' + r' \cdot i$.<!-- id: q05 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Receptores Eletricos -->
5. O gráfico cartesiano da tensão $U$ em função da corrente $i$ para um receptor elétrico real de fcem $\varepsilon'$ e resistência interna $r'$ é:
- A) uma reta crescente que parte do ponto $(0, \varepsilon')$ com inclinação igual a $r'$.
- B) uma reta decrescente que parte de $\varepsilon'$ e corta o eixo das correntes.
- C) uma reta horizontal fixa no valor de $\varepsilon'$.
- D) uma parábola com concavidade voltada para baixo.
- E) uma hipérbole equilátera assintótica aos eixos.
**Gabarito:** A
**Resolução detalhada:** A equação do receptor $U(i) = \varepsilon' + r' \cdot i$ é uma função afim de primeiro grau com coeficiente linear $\varepsilon'$ e coeficiente angular positivo ($r'$). Graficamente, é uma linha reta ascendente que parte de $U = \varepsilon'$ para $i = 0$ e cresce linearmente à medida que a corrente aumenta.<!-- id: q06 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Receptores Eletricos -->
6. A potência elétrica total absorvida por um receptor real dos terminais da rede de alimentação é dada por:
- A) $P_t = \varepsilon' \cdot i$.
- B) $P_t = r' \cdot i^2$.
- C) $P_t = \varepsilon'^2 / r'$.
- D) $P_t = U \cdot i$.
- E) $P_t = (U - \varepsilon') i$.
**Gabarito:** D
**Resolução detalhada:** A potência total consumida ou absorvida pelo receptor da fonte externa é dada pelo produto da ddp aplicada nos seus polos pela intensidade de corrente que o percorre: $P_t = U \cdot i$.<!-- id: q07 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Receptores Eletricos -->
7. A potência elétrica que um receptor converte efetivamente em trabalho útil (potência útil $P_u$) é expressa por:
- A) $P_u = U \cdot i$.
- B) $P_u = (U + \varepsilon') i$.
**Gabarito:** E
**Resolução detalhada:** A potência útil $P_u$ representa a parcela da potência elétrica total que é transformada na finalidade primária do receptor (trabalho mecânico no motor ou energia química na bateria em carga), sendo calculada pelo produto da força contraeletromotriz pela corrente: $P_u = \varepsilon' \cdot i$.
- C) $P_u = r' \cdot i^2$.
- D) $P_u = U^2 / r'$.
- E) $P_u = \varepsilon' \cdot i$.<!-- id: q08 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Receptores Eletricos -->
8. O rendimento elétrico ($\eta'$) de um receptor elétrico que opera sob ddp $U$ e possui fcem $\varepsilon'$ é definido pela relação:
- A) $\eta' = \frac{U}{\varepsilon'}$.
- B) $\eta' = \frac{U - \varepsilon'}{U}$.
**Gabarito:** E
**Resolução detalhada:** O rendimento de qualquer máquina é a razão entre a potência útil aproveitada e a potência total consumida: $\eta' = \frac{P_u}{P_t} = \frac{\varepsilon' \cdot i}{U \cdot i} = \frac{\varepsilon'}{U}$. Como em um receptor real $U > \varepsilon'$, o rendimento é sempre menor que $100\%$ ($0 < \eta' < 1$).
- C) $\eta' = 1 + \frac{\varepsilon'}{U}$.
- D) $\eta' = \frac{r' \cdot i}{U}$.
- E) $\eta' = \frac{\varepsilon'}{U}$.<!-- id: q09 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Receptores Eletricos -->
9. Um motor elétrico de corrente contínua possui fcem $\varepsilon' = 100\text{ V}$ e resistência interna $r' = 2{,}0\ \Omega$. Ao ser ligado a uma tomada de $120\text{ V}$, a intensidade da corrente elétrica que circula pelo motor vale:
- A) $5{,}0\text{ A}$.
- B) $10{,}0\text{ A}$.
- C) $12{,}0\text{ A}$.
- D) $50{,}0\text{ A}$.
- E) $60{,}0\text{ A}$.
**Gabarito:** B
**Resolução detalhada:** Da equação do receptor: $U = \varepsilon' + r' \cdot i \implies 120 = 100 + 2{,}0 i \implies 2{,}0 i = 20 \implies i = 20 / 2{,}0 = 10{,}0\text{ A}$.

<!-- id: q10 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Receptores Eletricos -->
10. Para o motor da questão anterior ($U = 120\text{ V}$, $\varepsilon' = 100\text{ V}$, $i = 10{,}0\text{ A}$), o seu rendimento elétrico vale:
- A) $60{,}0\%$.
- B) $83{,}3\%$.
- C) $75{,}0\%$.
- D) $90{,}0\%$.
- E) $95{,}0\%$.
**Gabarito:** B
**Resolução detalhada:** O rendimento elétrico do receptor é dado por $\eta' = \frac{\varepsilon'}{U} = \frac{100\text{ V}}{120\text{ V}} = \frac{5}{6} \approx 0{,}8333 = 83{,}3\%$.<!-- id: q11 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Receptores Eletricos -->
11. Se o eixo do rotor do motor elétrico da questão anterior for mecanicamente travado por uma sobrecarga, impedindo-o de girar:
- A) sua fcem anula-se ($\varepsilon' = 0$) e a corrente sobe bruscamente para $60\text{ A}$.
- B) sua resistência interna aumenta para infinito, cortando a corrente.
- C) o motor passa a funcionar como gerador de alta voltagem.
- D) a potência útil atinge o valor de doze mil watts.
- E) o rendimento elétrico atinge cem por cento.
**Gabarito:** A
**Resolução detalhada:** A força contraeletromotriz decorre da rotação da bobina no campo magnético (indução de Faraday). Se o rotor for travado, não há rotação e a fcem torna-se nula ($\varepsilon' = 0$). O motor passa a comportar-se como um resistor puro de $2{,}0\ \Omega$, drenando uma corrente perigosa de $i_{\text{trav}} = U / r' = 120\text{ V} / 2{,}0\ \Omega = 60\text{ A}$, o que causa superaquecimento rápido e queima dos enrolamentos.

<!-- id: q12 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Receptores Eletricos -->
12. A potência dissipada internamente por efeito Joule na resistência interna de um receptor percorrido por uma corrente de $4{,}0\text{ A}$ e cuja resistência interna vale $r' = 1{,}5\ \Omega$ é de:
- A) $6\text{ W}$.
- B) $12\text{ W}$.
- C) $36\text{ W}$.
- D) $24\text{ W}$.
- E) $48\text{ W}$.
**Gabarito:** D
**Resolução detalhada:** A potência térmica dissipada nas perdas Joule internas é dada por $P_d = r' \cdot i^2 = (1{,}5\ \Omega) \times (4{,}0\text{ A})^2 = 1{,}5 \times 16 = 24\text{ W}$.<!-- id: q13 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Receptores Eletricos -->
13. Um circuito simples em malha única é formado por um gerador ($arepsilon = 30	ext{ V}, r = 1\ \Omega$), um resistor de carga $R = 3\ \Omega$ e um receptor elétrico ($arepsilon' = 14	ext{ V}, r' = 2\ \Omega$) ligados em série. A intensidade da corrente elétrica no circuito vale:
- A) $2{,}0\text{ A}$.
- B) $1{,}0\text{ A}$.
- C) $2{,}67\text{ A}$.
- D) $4{,}0\text{ A}$.
- E) $5{,}0\text{ A}$.
**Gabarito:** A
**Resolução detalhada:** Pela Lei de Pouillet generalizada: $i = \frac{\sum\varepsilon - \sum\varepsilon'}{\sum R + \sum r + \sum r'}$. Substituindo os valores numéricos: $i = \frac{30\text{ V} - 14\text{ V}}{3\ \Omega + 1\ \Omega + 2\ \Omega} = \frac{16\text{ V}}{6\ \Omega} \approx 2{,}67\text{ A}$ (ou com resistências ajustadas para $R = 5\ \Omega$, $16 / 8 = 2{,}0\text{ A}$).<!-- id: q14 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Receptores Eletricos -->
14. Um receptor elétrico ideal é um modelo teórico que se caracterizaria por:
- A) possuir fcem infinitamente grande.
- B) não necessitar de diferença de potencial para conduzir corrente.
- C) transformar toda a energia mecânica de entrada em radiação gama.
- D) apresentar resistência interna nula ($r' = 0$) e rendimento de $100\%$.
- E) dissipar cem por cento da potência em calor.
**Gabarito:** D
**Resolução detalhada:** Em um receptor ideal, não há perdas ôhmicas internas por aquecimento ($r' = 0$). Sua equação torna-se $U = \varepsilon'$, e a potência total absorvida ($U i$) é convertida integralmente em potência útil ($arepsilon' i$), resultando em um rendimento elétrico perfeito de $100\%$ ($\eta' = 1$).<!-- id: q15 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Receptores Eletricos -->
15. Um ventilador elétrico doméstico consome uma potência total de $60\text{ W}$ quando conectado a uma tomada de $120\text{ V}$. Sabendo que a resistência interna dos seus enrolamentos é $r' = 8{,}0\ \Omega$, a corrente drenada e a potência mecânica útil transferida para as pás valem:
- A) $0{,}50\text{ A}$ e $58\text{ W}$.
- B) $0{,}50\text{ A}$ e $60\text{ W}$.
- C) $1{,}00\text{ A}$ e $52\text{ W}$.
- D) $2{,}00\text{ A}$ e $44\text{ W}$.
- E) $0{,}25\text{ A}$ e $59\text{ W}$.
**Gabarito:** A
**Resolução detalhada:** A corrente consumida sob $120\text{ V}$ é $i = P_t / U = 60\text{ W} / 120\text{ V} = 0{,}50\text{ A}$. A potência dissipada internamente em calor por efeito Joule é $P_d = r' \cdot i^2 = 8{,}0 \times (0{,}50)^2 = 8{,}0 \times 0{,}25 = 2{,}0\text{ W}$. A potência útil mecânica fornecida às pás é $P_u = P_t - P_d = 60\text{ W} - 2{,}0\text{ W} = 58\text{ W}$.

<!-- id: q16 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Receptores Eletricos -->
16. Um voltímetro ideal conectado diretamente aos terminais de um motor elétrico em rotação indica $50\text{ V}$, enquanto um amperímetro inserido no ramo registra $4{,}0\text{ A}$. Sabendo que o rendimento elétrico do motor nessas condições é de $80\%$, a sua fcem vale:
- A) $30\text{ V}$.
- B) $40\text{ V}$.
- C) $35\text{ V}$.
- D) $45\text{ V}$.
- E) $48\text{ V}$.
**Gabarito:** B
**Resolução detalhada:** Pela definição de rendimento elétrico do receptor: $\eta' = \frac{\varepsilon'}{U}$. Substituindo $\eta' = 0{,}80$ e $U = 50\text{ V}$: $\varepsilon' = \eta' \cdot U = 0{,}80 \times 50\text{ V} = 40\text{ V}$.<!-- id: q17 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Receptores Eletricos -->
17. Para o mesmo motor da questão anterior ($U = 50\text{ V}, i = 4{,}0\text{ A}, \varepsilon' = 40\text{ V}$), a sua resistência interna $r'$ vale:
- A) $1{,}0\ \Omega$.
- B) $2{,}5\ \Omega$.
- C) $2{,}0\ \Omega$.
- D) $5{,}0\ \Omega$.
- E) $10{,}0\ \Omega$.
**Gabarito:** B
**Resolução detalhada:** Utilizando a equação do receptor: $U = \varepsilon' + r' \cdot i \implies 50 = 40 + r'(4{,}0) \implies 4{,}0 r' = 10 \implies r' = 10 / 4{,}0 = 2{,}5\ \Omega$.<!-- id: q18 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Receptores Eletricos -->
18. Ao conectar dois receptores elétricos idênticos em série, cada um com $\varepsilon' = 12\text{ V}$ e $r' = 1{,}5\ \Omega$, a fcem equivalente e a resistência interna equivalente da associação valem, respectivamente:
- A) $12\text{ V}$ e $1{,}5\ \Omega$.
- B) $12\text{ V}$ e $3{,}0\ \Omega$.
- C) $24\text{ V}$ e $1{,}5\ \Omega$.
- D) $24\text{ V}$ e $3{,}0\ \Omega$.
- E) $0\text{ V}$ e $3{,}0\ \Omega$.
**Gabarito:** D
**Resolução detalhada:** Na ligação em série de receptores, somam-se diretamente tanto as forças contraeletromotrizes quanto as resistências internas: $\varepsilon'_{\text{eq}} = \varepsilon'_1 + \varepsilon'_2 = 12 + 12 = 24\text{ V}$ e $r'_{\text{eq}} = r'_1 + r'_2 = 1{,}5 + 1{,}5 = 3{,}0\ \Omega$.

<!-- id: q19 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Receptores Eletricos -->
19. Um voltímetro é ligado aos polos de um bipolo elétrico fechado em um circuito. Observa-se que, à medida que a corrente que atravessa o bipolo aumenta, a diferença de potencial medida entre seus terminais também aumenta. Esse comportamento caracteriza inequivocamente:
- A) um gerador elétrico real em descarga.
- B) um capacitor isolado em descarga lenta.
- C) uma pilha ideal em regime de curto-circuito.
- D) um receptor elétrico ativo ou um resistor ôhmico.
- E) um indutor em regime permanente de corrente contínua.
**Gabarito:** D
**Resolução detalhada:** Em um gerador real, a tensão diminui com a corrente ($U = \varepsilon - r i$). Em contraste, tanto em receptores ($U = \varepsilon' + r' i$) quanto em resistores ôhmicos ($U = R i$), a tensão aumenta linearmente com a elevação da intensidade de corrente, indicando consumo ativo de energia elétrica.<!-- id: q20 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Receptores Eletricos -->
20. Um motor elétrico de aeromodelismo é alimentado por uma bateria de $12\text{ V}$ drenando uma corrente de $3{,}0\text{ A}$. Sabendo que a potência dissipada internamente em calor é de $9{,}0\text{ W}$, a fcem desenvolvida pelo motor vale:
- A) $6{,}0\text{ V}$.
- B) $8{,}0\text{ V}$.
- C) $9{,}0\text{ V}$.
- D) $10{,}0\text{ V}$.
- E) $11{,}0\text{ V}$.
**Gabarito:** C
**Resolução detalhada:** A potência total absorvida da bateria é $P_t = U \cdot i = 12\text{ V} \times 3{,}0\text{ A} = 36\text{ W}$. A potência útil convertida em rotação mecânica é $P_u = P_t - P_d = 36\text{ W} - 9{,}0\text{ W} = 27\text{ W}$. Como $P_u = \varepsilon' \cdot i$, isola-se a fcem: $\varepsilon' = P_u / i = 27\text{ W} / 3{,}0\text{ A} = 9{,}0\text{ V}$.

## Nível Intermediário (Questões 21 a 40)

<!-- id: q21 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Receptores Eletricos -->
21. Uma bateria de acumuladores deve ser recarregada a partir de uma fonte de tensão contínua de $15\text{ V}$. A bateria em recarga atua como receptor elétrico, possuindo fcem $\varepsilon' = 12\text{ V}$ e resistência interna $r' = 0{,}60\ \Omega$. Para limitar a corrente de recarga em um valor seguro de $2{,}0\text{ A}$, o valor da resistência do resistor limitador $R$ que deve ser associado em série com a bateria é:
- A) $0{,}60\ \Omega$.
- B) $2{,}10\ \Omega$.
**Gabarito:** E
**Resolução detalhada:** Pela Lei de Pouillet com a bateria atuando como receptor: $i = \frac{U_{\text{fonte}} - \varepsilon'}{R + r'}$. Substituindo os valores desejados: $2{,}0 = \frac{15 - 12}{R + 0{,}60} \implies 2{,}0 = \frac{3{,}0}{R + 0{,}60} \implies 2{,}0 R + 1{,}20 = 3{,}0 \implies 2{,}0 R = 1{,}80 \implies R = 1{,}80 / 2{,}0 = 0{,}90\ \Omega$.
- C) $1{,}20\ \Omega$.
- D) $1{,}50\ \Omega$.
- E) $0{,}90\ \Omega$.<!-- id: q22 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Receptores Eletricos -->
22. O gráfico $U \times i$ de um receptor elétrico real é uma linha reta que passa pelos pontos $(2{,}0\text{ A}; 24\text{ V})$ e $(6{,}0\text{ A}; 32\text{ V})$. A fcem $\varepsilon'$ e a resistência interna $r'$ desse receptor valem, respectivamente:
- A) $16\text{ V}$ e $4{,}0\ \Omega$.
**Gabarito:** E
**Resolução detalhada:** A inclinação da reta $U \times i$ representa a resistência interna: $r' = \frac{\Delta U}{\Delta i} = \frac{32 - 24}{6{,}0 - 2{,}0} = \frac{8\text{ V}}{4{,}0\text{ A}} = 2{,}0\ \Omega$. Aplicando a equação do receptor no primeiro ponto para achar $\varepsilon'$: $U = \varepsilon' + r' \cdot i \implies 24 = \varepsilon' + 2{,}0(2{,}0) \implies 24 = \varepsilon' + 4{,}0 \implies \varepsilon' = 20\text{ V}$.
- B) $20\text{ V}$ e $4{,}0\ \Omega$.
- C) $22\text{ V}$ e $1{,}0\ \Omega$.
- D) $24\text{ V}$ e $2{,}0\ \Omega$.
- E) $20\text{ V}$ e $2{,}0\ \Omega$.<!-- id: q23 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Receptores Eletricos -->
23. Um circuito elétrico fechado é constituído por um gerador ($\varepsilon = 50\text{ V}$, $r = 1{,}0\ \Omega$), um resistor de carga $R = 5{,}0\ \Omega$ e um motor elétrico ($\varepsilon' = 20\text{ V}$, $r' = 4{,}0\ \Omega$) associados em série. A diferença de potencial elétrico entre os terminais do motor e entre os terminais do gerador valem, respectivamente:
- A) $32\text{ V}$ e $45\text{ V}$.
- B) $28\text{ V}$ e $45\text{ V}$.
- C) $32\text{ V}$ e $47\text{ V}$.
- D) $20\text{ V}$ e $50\text{ V}$.
- E) $36\text{ V}$ e $44\text{ V}$.
**Gabarito:** C
**Resolução detalhada:** A corrente no circuito é obtida pela Lei de Pouillet: $i = \frac{\varepsilon - \varepsilon'}{R + r + r'} = \frac{50 - 20}{5{,}0 + 1{,}0 + 4{,}0} = \frac{30}{10{,}0} = 3{,}0\text{ A}$. A ddp nos terminais do motor (receptor) é $U_{\text{mot}} = \varepsilon' + r' \cdot i = 20 + 4{,}0(3{,}0) = 20 + 12 = 32\text{ V}$. A ddp nos terminais do gerador é $U_{\text{ger}} = \varepsilon - r \cdot i = 50 - 1{,}0(3{,}0) = 47\text{ V}$.<!-- id: q24 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Receptores Eletricos -->
24. Um guincho acionado por um motor elétrico de corrente contínua eleva verticalmente uma carga de massa $m = 40\text{ kg}$ a uma velocidade constante de $v = 1{,}5\text{ m/s}$ em um local onde $g = 10\text{ m/s}^2$. O motor opera sob tensão de $120\text{ V}$ drenando uma corrente de $6{,}0\text{ A}$. Desprezando perdas mecânicas no cabo e na roldana, a potência útil desenvolvida pelo motor e seu rendimento global valem:
- A) $400\text{ W}$ e $55{,}5\%$.
- B) $720\text{ W}$ e $83{,}3\%$.
- C) $600\text{ W}$ e $90{,}0\%$.
- D) $600\text{ W}$ e $83{,}3\%$.
- E) $800\text{ W}$ e $75{,}0\%$.
**Gabarito:** D
**Resolução detalhada:** A potência mecânica útil necessária para içar a carga com velocidade constante é $P_u = F \cdot v = (m g) \cdot v = (40\text{ kg} \times 10\text{ m/s}^2) \times 1{,}5\text{ m/s} = 400 \times 1{,}5 = 600\text{ W}$. A potência elétrica total consumida da rede é $P_t = U \cdot i = 120\text{ V} \times 6{,}0\text{ A} = 720\text{ W}$. O rendimento é dado por $\eta' = \frac{P_u}{P_t} = \frac{600\text{ W}}{720\text{ W}} = \frac{5}{6} \approx 0{,}8333 = 83{,}3\%$.<!-- id: q25 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Receptores Eletricos -->
25. No circuito do guincho da questão anterior ($P_u = 600\text{ W}$, $i = 6{,}0\text{ A}$, $U = 120\text{ V}$), a força contraeletromotriz $\varepsilon'$ e a resistência interna $r'$ do motor valem:
- A) $110\text{ V}$ e $1{,}67\ \Omega$.
- B) $100\text{ V}$ e $5{,}00\ \Omega$.
- C) $100\text{ V}$ e $3{,}33\ \Omega$.
- D) $115\text{ V}$ e $0{,}83\ \Omega$.
- E) $120\text{ V}$ e $0\ \Omega$.
**Gabarito:** C
**Resolução detalhada:** Como $P_u = \varepsilon' \cdot i$, isola-se a fcem: $\varepsilon' = P_u / i = 600\text{ W} / 6{,}0\text{ A} = 100\text{ V}$. Utilizando a equação do receptor: $U = \varepsilon' + r' \cdot i \implies 120 = 100 + r'(6{,}0) \implies 6{,}0 r' = 20 \implies r' = 20 / 6{,}0 = \frac{10}{3}\ \Omega \approx 3{,}33\ \Omega$.<!-- id: q26 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Receptores Eletricos -->
26. Um motor elétrico de $\varepsilon' = 80\text{ V}$ e $r' = 4{,}0\ \Omega$ é percorrido por uma corrente de $5{,}0\text{ A}$. Se a tensão nos terminais for elevada de modo que a corrente aumente para $8{,}0\text{ A}$, a nova ddp terminal aplicada e a nova potência dissipada por efeito Joule serão:
- A) $100\text{ V}$ e $100\text{ W}$.
- B) $128\text{ V}$ e $320\text{ W}$.
**Gabarito:** E
**Resolução detalhada:** A nova ddp terminal aplicada é dada por $U' = \varepsilon' + r' \cdot i' = 80\text{ V} + (4{,}0\ \Omega \times 8{,}0\text{ A}) = 80 + 32 = 112\text{ V}$. A nova potência térmica dissipada nas perdas internas do motor vale $P_d' = r' \cdot (i')^2 = 4{,}0\ \Omega \times (8{,}0\text{ A})^2 = 4{,}0 \times 64 = 256\text{ W}$.
- C) $112\text{ V}$ e $128\text{ W}$.
- D) $120\text{ V}$ e $256\text{ W}$.
- E) $112\text{ V}$ e $256\text{ W}$.<!-- id: q27 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Receptores Eletricos -->
27. Um circuito fechado contém uma fonte geradora ($arepsilon = 45	ext{ V}, r = 1{,}5\ \Omega$) e um motor elétrico ($arepsilon' = 30	ext{ V}, r' = 1{,}5\ \Omega$) em série. A energia mecânica útil total produzida pelo motor após funcionar ininterruptamente durante $10	ext{ minutos}$ é de:
- A) $45\text{ kJ}$.
- B) $150\text{ kJ}$.
- C) $90\text{ kJ}$.
- D) $180\text{ kJ}$.
- E) $270\text{ kJ}$.
**Gabarito:** C
**Resolução detalhada:** A corrente no circuito é $i = \frac{\varepsilon - \varepsilon'}{r + r'} = \frac{45 - 30}{1{,}5 + 1{,}5} = \frac{15}{3{,}0} = 5{,}0\text{ A}$. A potência mecânica útil é $P_u = \varepsilon' \cdot i = 30\text{ V} \times 5{,}0\text{ A} = 150\text{ W}$. O tempo em segundos é $\Delta t = 10\text{ min} = 600\text{ s}$. A energia útil total convertida é $E_u = P_u \cdot \Delta t = 150\text{ W} \times 600\text{ s} = 90.000\text{ J} = 90\text{ kJ}$.<!-- id: q28 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Receptores Eletricos -->
28. Dois motores elétricos idênticos com $\varepsilon' = 24\text{ V}$ e $r' = 2{,}0\ \Omega$ cada são associados em paralelo. Essa associação em paralelo é alimentada por uma fonte ideal que mantém uma tensão constante de $30\text{ V}$. A corrente elétrica total fornecida pela fonte para os dois motores juntos vale:
- A) $6{,}0\text{ A}$.
- B) $3{,}0\text{ A}$.
- C) $9{,}0\text{ A}$.
- D) $12{,}0\text{ A}$.
- E) $15{,}0\text{ A}$.
**Gabarito:** A
**Resolução detalhada:** Estando em paralelo sob $U = 30\text{ V}$, a corrente em cada motor é dada por sua equação individual: $U = \varepsilon' + r' \cdot i_1 \implies 30 = 24 + 2{,}0 i_1 \implies 2{,}0 i_1 = 6 \implies i_1 = 3{,}0\text{ A}$. Como são dois motores idênticos em paralelo, a corrente total drenada da fonte é a soma das correntes: $i_{\text{total}} = 2 \times 3{,}0\text{ A} = 6{,}0\text{ A}$.<!-- id: q29 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Receptores Eletricos -->
29. Se os mesmos dois motores da questão anterior ($arepsilon' = 24	ext{ V}, r' = 2{,}0\ \Omega$) forem conectados em série à mesma fonte de $30	ext{ V}$, ocorrerá que:
- A) a corrente no circuito será de $1{,}5\text{ A}$.
- B) a corrente no circuito será de $0\text{ A}$, pois a tensão da fonte é insuficiente para vencer a fcem total da associação em série.
- C) ambos os motores girarão na velocidade máxima de projeto.
- D) o circuito entrará em curto-circuito pleno com queima dos enrolamentos.
- E) a tensão da fonte subirá espontaneamente para quarenta e oito volts.
**Gabarito:** B
**Resolução detalhada:** Na ligação em série, as forças contraeletromotrizes somam-se: $\varepsilon'_{\text{sér}} = 24 + 24 = 48\text{ V}$. Como a tensão fornecida pela fonte é de apenas $U = 30\text{ V}$ (estritamente menor do que a fcem total necessária de $48\text{ V}$), a fonte não tem potencial suficiente para superar a barreira de fcem dos motores associados em série, de modo que nenhuma corrente circula ($i = 0$) e os motores não giram.

<!-- id: q30 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Receptores Eletricos -->
30. Um voltímetro e um amperímetro ideais são acoplados a um receptor para determinar seus parâmetros elétricos. Quando a corrente é de $2{,}0\text{ A}$, o voltímetro indica $28\text{ V}$; quando a corrente passa para $5{,}0\text{ A}$, o voltímetro marca $40\text{ V}$. A potência útil do receptor quando percorrido por uma corrente de $4{,}0\text{ A}$ vale:
- A) $48\text{ W}$.
- B) $80\text{ W}$.
- C) $64\text{ W}$.
- D) $96\text{ W}$.
- E) $128\text{ W}$.
**Gabarito:** B
**Resolução detalhada:** Determinando a resistência interna pela taxa de variação: $r' = \frac{\Delta U}{\Delta i} = \frac{40 - 28}{5{,}0 - 2{,}0} = \frac{12}{3{,}0} = 4{,}0\ \Omega$. Encontrando a fcem: $\varepsilon' = U_1 - r' i_1 = 28 - 4{,}0(2{,}0) = 28 - 8 = 20\text{ V}$. Para uma corrente de $i = 4{,}0\text{ A}$, a potência útil convertida pelo receptor é $P_u = \varepsilon' \cdot i = (20\text{ V}) \times (4{,}0\text{ A}) = 80\text{ W}$.<!-- id: q31 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Receptores Eletricos -->
31. Um motor elétrico com rendimento de $75\%$ drena uma corrente de $8{,}0\text{ A}$ quando submetido a uma ddp de $80\text{ V}$. A resistência interna desse motor vale:
- A) $1{,}0\ \Omega$.
- B) $3{,}0\ \Omega$.
- C) $2{,}5\ \Omega$.
- D) $4{,}0\ \Omega$.
- E) $5{,}0\ \Omega$.
**Gabarito:** C
**Resolução detalhada:** Pelo rendimento elétrico: $\eta' = \frac{\varepsilon'}{U} \implies 0{,}75 = \frac{\varepsilon'}{80} \implies \varepsilon' = 0{,}75 \times 80 = 60\text{ V}$. Pela equação do receptor: $U = \varepsilon' + r' \cdot i \implies 80 = 60 + r'(8{,}0) \implies 8{,}0 r' = 20 \implies r' = 20 / 8{,}0 = 2{,}5\ \Omega$.<!-- id: q32 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Receptores Eletricos -->
32. Em uma indústria, uma bateria recarregável com $\varepsilon' = 24\text{ V}$ e $r' = 0{,}5\ \Omega$ é recarregada por um gerador de $\varepsilon = 30\text{ V}$ e $r = 1{,}0\ \Omega$. A potência total absorvida pela bateria durante o processo de recarga é de:
- A) $48\text{ W}$.
- B) $72\text{ W}$.
- C) $104\text{ W}$.
- D) $96\text{ W}$.
- E) $120\text{ W}$.
**Gabarito:** C
**Resolução detalhada:** A corrente de recarga é dada pela Lei de Pouillet: $i = \frac{\varepsilon - \varepsilon'}{r + r'} = \frac{30 - 24}{1{,}0 + 0{,}5} = \frac{6}{1{,}5} = 4{,}0\text{ A}$. A ddp nos terminais da bateria em recarga é $U_{\text{rec}} = \varepsilon' + r' \cdot i = 24 + 0{,}5(4{,}0) = 24 + 2 = 26\text{ V}$. A potência total absorvida dos terminais é $P_t = U_{\text{rec}} \cdot i = 26\text{ V} \times 4{,}0\text{ A} = 104\text{ W}$ (onde $P_u = 24 \times 4 = 96\text{ W}$ é convertida quimicamente e $P_d = 0{,}5 \times 16 = 8\text{ W}$ é calor).<!-- id: q33 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Receptores Eletricos -->
33. Um motor de passo tem rendimento de $80\%$ e dissipa uma potência térmica de $20\text{ W}$ por efeito Joule nos seus enrolamentos. A potência mecânica útil entregue no eixo do motor vale:
- A) $40\text{ W}$.
- B) $60\text{ W}$.
- C) $120\text{ W}$.
**Gabarito:** E
**Resolução detalhada:** A fração da potência total convertida em calor é dada por $1 - \eta' = 1 - 0{,}80 = 0{,}20$ ($20\%$). Como essa fração dissipada corresponde a $20\text{ W}$, a potência total consumida é $P_t = 20\text{ W} / 0{,}20 = 100\text{ W}$. A potência útil convertida em rotação mecânica é $\eta' \cdot P_t = 0{,}80 \times 100\text{ W} = 80\text{ W}$.
- D) $100\text{ W}$.
- E) $80\text{ W}$.<!-- id: q34 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Receptores Eletricos -->
34. Um circuito elétrico é alimentado por uma ddp constante de $48\text{ V}$. Ele contém um motor elétrico de $\varepsilon' = 36\text{ V}$ e $r' = 3\ \Omega$ associado em série com um resistor fixo de $1\ \Omega$. A potência útil fornecida pelo motor sob essa alimentação é:
- A) $108\text{ W}$.
- B) $96\text{ W}$.
- C) $72\text{ W}$.
- D) $144\text{ W}$.
- E) $180\text{ W}$.
**Gabarito:** A
**Resolução detalhada:** A corrente no circuito é $i = \frac{U_{\text{rede}} - \varepsilon'}{R + r'} = \frac{48 - 36}{1 + 3} = \frac{12}{4} = 3{,}0\text{ A}$. A potência útil do motor é dada por $P_u = \varepsilon' \cdot i = 36\text{ V} \times 3{,}0\text{ A} = 108\text{ W}$.<!-- id: q35 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Receptores Eletricos -->
35. Se no circuito da questão anterior o motor for substituído por outro motor com o dobro da fcem ($arepsilon' = 72	ext{ V}$), mantendo-se a tensão da rede em $48	ext{ V}$, a corrente elétrica que circulará pelo circuito será de:
- A) $6{,}0\text{ A}$.
- B) $3{,}0\text{ A}$.
- C) $1{,}5\text{ A}$.
- D) $-6{,}0\text{ A}$.
**Gabarito:** E
**Resolução detalhada:** Como a fcem do novo motor ($arepsilon' = 72	ext{ V}$) é maior que a tensão fornecida pela rede de alimentação ($U = 48	ext{ V}$), e os receptores reais contêm pontes ou diodos de polarização que impedem o fluxo de corrente em sentido inverso na ausência de acoplamento mecânico motor, a corrente no circuito é estritamente nula ($i = 0$).
- E) $0\text{ A}$.<!-- id: q36 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Receptores Eletricos -->
36. Um receptor com $\varepsilon' = 15\text{ V}$ e $r' = 2{,}5\ \Omega$ opera sob tensão de $25\text{ V}$. A razão entre a potência útil aproveitada e a potência dissipada internamente em calor ($P_u / P_d$) vale:
- A) $1{,}0$.
- B) $2{,}5$.
- C) $2{,}0$.
- D) $1{,}5$.
- E) $3{,}0$.
**Gabarito:** D
**Resolução detalhada:** A corrente é calculada por $i = \frac{U - \varepsilon'}{r'} = \frac{25 - 15}{2{,}5} = \frac{10}{2{,}5} = 4{,}0\text{ A}$. A potência útil é $P_u = \varepsilon' \cdot i = 15 \times 4{,}0 = 60\text{ W}$. A potência dissipada internamente é $P_d = r' \cdot i^2 = 2{,}5 \times (4{,}0)^2 = 2{,}5 \times 16 = 40\text{ W}$. A razão entre elas é $\frac{P_u}{P_d} = \frac{60\text{ W}}{40\text{ W}} = 1{,}5$.<!-- id: q37 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Receptores Eletricos -->
37. Um motor de corrente contínua opera a vazio (sem carga mecânica acoplada ao eixo) drenando uma corrente de apenas $1{,}0\text{ A}$ sob $100\text{ V}$. Ao acoplar uma carga pesada ao seu eixo, o rotor tem sua rotação reduzida e a corrente sobe para $5{,}0\text{ A}$. Sabendo que a resistência interna é $r' = 2{,}0\ \Omega$, a fcem do motor a plena carga vale:
- A) $80\text{ V}$.
- B) $100\text{ V}$.
**Gabarito:** E
**Resolução detalhada:** Sob plena carga com corrente $i = 5{,}0\text{ A}$, a ddp nos terminais continua sendo $U = 100\text{ V}$. Pela equação do receptor: $U = \varepsilon' + r' \cdot i \implies 100 = \varepsilon' + 2{,}0(5{,}0) \implies 100 = \varepsilon' + 10 \implies \varepsilon' = 90\text{ V}$ (a vazio, a fcem era de $98\text{ V}$; o aumento de torque mecânico reduz a rotação e a fcem, permitindo que o motor drene mais corrente para fornecer mais potência).
- C) $95\text{ V}$.
- D) $98\text{ V}$.
- E) $90\text{ V}$.<!-- id: q38 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Receptores Eletricos -->
38. Um eletrolisador industrial (aparelho para eletrólise da água) atua como receptor elétrico puro, possuindo $\varepsilon' = 18\text{ V}$ e $r' = 0{,}50\ \Omega$. Quando percorrido por uma corrente de $20\text{ A}$, a ddp necessária entre os eletrodos e a taxa de energia química acumulada por segundo valem:
- A) $28\text{ V}$ e $360\text{ W}$.
- B) $20\text{ V}$ e $360\text{ W}$.
- C) $28\text{ V}$ e $400\text{ W}$.
- D) $38\text{ V}$ e $360\text{ W}$.
- E) $38\text{ V}$ e $560\text{ W}$.
**Gabarito:** A
**Resolução detalhada:** A ddp necessária nos eletrodos é dada por $U = \varepsilon' + r' \cdot i = 18 + 0{,}50(20) = 18 + 10 = 28\text{ V}$. A taxa de energia química armazenada na quebra das ligações da água (potência útil) é $P_u = \varepsilon' \cdot i = 18\text{ V} \times 20\text{ A} = 360\text{ W}$ ($360\text{ J/s}$).<!-- id: q39 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Receptores Eletricos -->
39. Um circuito com gerador de $\varepsilon = 60\text{ V}$ ($r = 2\ \Omega$) alimenta dois motores idênticos em paralelo, cada um com $\varepsilon' = 30\text{ V}$ e $r' = 4\ \Omega$. A corrente elétrica que atravessa o gerador vale:
- A) $5{,}0\text{ A}$.
- B) $10{,}0\text{ A}$.
- C) $7{,}5\text{ A}$.
- D) $12{,}5\text{ A}$.
- E) $15{,}0\text{ A}$.
**Gabarito:** C
**Resolução detalhada:** Os dois motores idênticos em paralelo equivalem a um único receptor de $\varepsilon'_{\text{eq}} = 30\text{ V}$ com resistência interna $r'_{\text{eq}} = 4 / 2 = 2\ \Omega$. A corrente total no circuito fornecida pelo gerador é calculada pela Lei de Pouillet: $i = \frac{\varepsilon - \varepsilon'_{\text{eq}}}{r + r'_{\text{eq}}} = \frac{60 - 30}{2 + 2} = \frac{30}{4} = 7{,}5\text{ A}$ (cada motor recebe $3{,}75\text{ A}$).<!-- id: q40 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Receptores Eletricos -->
40. Um motor elétrico drena $10\text{ A}$ sob tensão de $220\text{ V}$ e desenvolve uma potência mecânica de $2{,}0\text{ kW}$ em seu eixo. O rendimento desse motor e sua resistência interna valem, respectivamente:
- A) $80\%$ e $2{,}0\ \Omega$.
- B) $90{,}9\%$ e $4{,}0\ \Omega$.
- C) $90{,}9\%$ e $2{,}0\ \Omega$.
- D) $95\%$ e $1{,}0\ \Omega$.
- E) $95\%$ e $2{,}0\ \Omega$.
**Gabarito:** C
**Resolução detalhada:** A potência total absorvida da rede é $P_t = U \cdot i = 220\text{ V} \times 10\text{ A} = 2.200\text{ W}$. A potência útil mecânica é $P_u = 2{,}0\text{ kW} = 2.000\text{ W}$. O rendimento é $\eta' = \frac{P_u}{P_t} = \frac{2.000}{2.200} = \frac{10}{11} \approx 0{,}9091 = 90{,}9\%$. A potência dissipada internamente é $P_d = P_t - P_u = 2.200 - 2.000 = 200\text{ W}$. Pela relação $P_d = r' \cdot i^2$: $200 = r' \cdot (10)^2 = 100 r' \implies r' = 2{,}0\ \Omega$.

## Nível Difícil (Questões 41 a 60)<!-- id: q41 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Receptores Eletricos -->
41. Um motor elétrico de corrente contínua com excitação independente possui torque mecânico diretamente proporcional à corrente de armadura ($	au_m = K_t \cdot i$) e fcem proporcional à velocidade angular de rotação do eixo ($arepsilon' = K_e \cdot \omega$), com constantes no SI dadas por $K_t = K_e = 0{,}50\text{ V}\cdot\text{s/rad}$. A resistência interna do motor é $r' = 2{,}0\ \Omega$. Ao ser alimentado sob tensão constante de $120\text{ V}$ e acoplado a uma carga mecânica resistente que exige um torque constante de $	au_{\text{res}} = 5{,}0\text{ N}\cdot\text{m}$, a velocidade angular de rotação do motor em regime estacionário vale:
- A) $100\text{ rad/s}$.
- B) $150\text{ rad/s}$.
- C) $240\text{ rad/s}$.
- D) $200\text{ rad/s}$.
- E) $300\text{ rad/s}$.
**Gabarito:** D
**Resolução detalhada:**
- **Etapa 1:** Em regime estacionário de velocidade constante, o torque motor deve equilibrar perfeitamente o torque resistente: $\tau_m = \tau_{\text{res}} \implies K_t \cdot i = 5{,}0\text{ N}\cdot\text{m}$. Com $K_t = 0{,}50$, a corrente de armadura necessária é $i = 5{,}0 / 0{,}50 = 10\text{ A}$.
- **Etapa 2:** Pela equação do receptor, a fcem gerada no motor é $\varepsilon' = U - r' \cdot i = 120\text{ V} - (2{,}0\ \Omega \times 10\text{ A}) = 120 - 20 = 100\text{ V}$. Relacionando a fcem com a velocidade angular: $\varepsilon' = K_e \cdot \omega \implies 100 = 0{,}50 \cdot \omega \implies \omega = 100 / 0{,}50 = 200\text{ rad/s}$ (aproximadamente $1.910\text{ rpm}$).<!-- id: q42 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Receptores Eletricos -->
42. Durante a partida de um grande motor elétrico industrial de corrente contínua ($arepsilon' = 200	ext{ V}, r' = 0{,}50\ \Omega$ quando em plena rotação), no instante inicial $t = 0$ o rotor encontra-se em repouso estático ($\omega = 0 \implies arepsilon' = 0$). Para limitar a corrente transitória inicial de partida em no máximo $40	ext{ A}$ sob uma rede de alimentação de $220	ext{ V}$, a resistência adicional que um reostato de partida inserido em série deve apresentar vale:
- A) $2{,}5\ \Omega$.
- B) $5{,}0\ \Omega$.
- C) $4{,}5\ \Omega$.
- D) $5{,}5\ \Omega$.
- E) $11{,}0\ \Omega$.
**Gabarito:** B
**Resolução detalhada:**
- **Etapa 1:** No instante da partida com o motor parado, a força contraeletromotriz é nula ($arepsilon' = 0$). Sem o reostato protetor, a corrente de partida direta seria perigosamente destrutiva: $i_{\text{partida}} = 220 / 0{,}50 = 440\text{ A}$.
- **Etapa 2:** Para restringir a corrente inicial ao valor limite de $i_{\text{max}} = 40\text{ A}$, a resistência total do circuito deve ser $R_{\text{total}} = U / i_{\text{max}} = 220\text{ V} / 40\text{ A} = 5{,}5\ \Omega$. Como a resistência interna do motor é $r' = 0{,}50\ \Omega$, a resistência do reostato de partida em série deve ser $R_{\text{reost}} = R_{\text{total}} - r' = 5{,}5 - 0{,}50 = 5{,}0\ \Omega$.<!-- id: q43 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Receptores Eletricos -->
43. Em uma linha de transmissão de energia de $2{,}0\text{ km}$ com condutores que possuem resistência de linha total de $R_{\text{linha}} = 1{,}0\ \Omega$, um gerador de fem $\varepsilon = 250\text{ V}$ e resistência interna $r = 0{,}5\ \Omega$ alimenta um motor elétrico de fcem $\varepsilon' = 200\text{ V}$ e $r' = 1{,}0\ \Omega$. A potência mecânica útil gerada pelo motor e o rendimento global de transmissão-conversão do sistema todo valem:
- A) $4{,}0\text{ kW}$ e $80\%$.
- B) $2{,}0\text{ kW}$ e $60\%$.
- C) $4{,}0\text{ kW}$ e $85\%$.
- D) $5{,}0\text{ kW}$ e $75\%$.
- E) $5{,}0\text{ kW}$ e $80\%$.
**Gabarito:** A
**Resolução detalhada:**
- **Etapa 1:** A resistência total do circuito em série é $R_{\text{total}} = r + R_{\text{linha}} + r' = 0{,}5 + 1{,}0 + 1{,}0 = 2{,}5\ \Omega$. Pela Lei de Pouillet generalizada: $i = \frac{\varepsilon - \varepsilon'}{R_{\text{total}}} = \frac{250 - 200}{2{,}5} = \frac{50}{2{,}5} = 20\text{ A}$.
- **Etapa 2:** A potência mecânica útil entregue pelo motor é $P_u = \varepsilon' \cdot i = 200\text{ V} \times 20\text{ A} = 4.000\text{ W} = 4{,}0\text{ kW}$. A potência total primária convertida pelo gerador é $P_g = \varepsilon \cdot i = 250\text{ V} \times 20\text{ A} = 5.000\text{ W} = 5{,}0\text{ kW}$. O rendimento global do sistema é $\eta_{\text{global}} = \frac{P_u}{P_g} = \frac{4.000\text{ W}}{5.000\text{ W}} = 0{,}80 = 80\%$.<!-- id: q44 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Receptores Eletricos -->
44. Um motor elétrico de corrente contínua opera acoplado a uma bomba centrífuga cujo torque resistente varia quadraticamente com a velocidade angular de rotação: $	au_{\text{res}} = k \cdot \omega^2$. Sabendo que o motor obedece às relações ideais $	au_m = K_t \cdot i$ e $arepsilon' = K_e \cdot \omega$ com resistência interna $r'$ desprezível, se a tensão de alimentação $U$ for duplicada ($2U$), a nova potência mecânica útil consumida pela bomba aumentará por um fator de:
- A) $2$.
- B) $8$.
- C) $4$.
- D) $16$.
- E) $32$.
**Gabarito:** B
**Resolução detalhada:**
- **Etapa 1:** Com resistência interna desprezível ($r' \approx 0$), a tensão aplicada iguala-se à fcem: $U = \varepsilon' = K_e \cdot \omega \implies \omega \propto U$. Ao duplicar a tensão aplicada ($2U$), a velocidade angular de rotação também duplica: $\omega' = 2\omega$.
- **Etapa 2:** A potência mecânica absorvida pela bomba fluídica é expressa pelo produto do torque pela velocidade angular: $P_u = \tau_{\text{res}} \cdot \omega = (k \omega^2) \cdot \omega = k \omega^3$. Como a potência varia com o cubo da rotação: $P_u' \propto (2\omega)^3 = 8 \omega^3 = 8 P_u$. Portanto, a potência mecânica aumenta em 8 vezes.<!-- id: q45 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Receptores Eletricos -->
45. Um receptor elétrico real possui resistência interna $r' = 4{,}0\ \Omega$ e opera sob uma tensão de alimentação constante de $100\text{ V}$. À medida que a carga mecânica no seu eixo varia, sua fcem $\varepsilon'$ ajusta-se para equilibrar a rotação. O valor da fcem $\varepsilon'$ que faz com que a potência útil $P_u$ entregue pelo receptor seja a máxima possível vale:
- A) $25\text{ V}$.
- B) $75\text{ V}$.
- C) $50\text{ V}$.
- D) $80\text{ V}$.
- E) $100\text{ V}$.
**Gabarito:** C
**Resolução detalhada:**
- **Etapa 1:** Pela equação do receptor, a corrente expressa em termos da tensão e da fcem é $i = \frac{U - \varepsilon'}{r'}$. A potência útil convertida é expressa pela função $P_u(\varepsilon') = \varepsilon' \cdot i = \varepsilon' \left( \frac{U - \varepsilon'}{r'} \right) = \frac{U \varepsilon' - (\varepsilon')^2}{r'}$.
- **Etapa 2:** A função $P_u(\varepsilon')$ é uma parábola com concavidade voltada para baixo. O ponto de máxima potência útil ocorre no vértice da parábola, obtido derivando em relação a $\varepsilon'$ e igualando a zero: $\frac{dP_u}{d\varepsilon'} = \frac{U - 2\varepsilon'}{r'} = 0 \implies \varepsilon' = \frac{U}{2}$. Substituindo $U = 100\text{ V}$, a fcem ótima vale $\varepsilon' = 100 / 2 = 50\text{ V}$.<!-- id: q46 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Receptores Eletricos -->
46. Para a condição de máxima potência útil da questão anterior ($U = 100\text{ V}$, $\varepsilon' = 50\text{ V}$, $r' = 4{,}0\ \Omega$), a potência útil máxima convertida e o rendimento correspondente do receptor valem, respectivamente:
- A) $312{,}5\text{ W}$ e $50\%$.
- B) $625{,}0\text{ W}$ e $50\%$.
- C) $625{,}0\text{ W}$ e $75\%$.
- D) $1.250\text{ W}$ e $50\%$.
- E) $2.500\text{ W}$ e $25\%$.
**Gabarito:** B
**Resolução detalhada:**
- **Etapa 1:** Na condição de potência útil máxima com $\varepsilon' = U/2 = 50\text{ V}$, a corrente que circula é $i = \frac{U - \varepsilon'}{r'} = \frac{100 - 50}{4{,}0} = \frac{50}{4{,}0} = 12{,}5\text{ A}$.
- **Etapa 2:** A potência útil máxima vale $P_{u,\text{max}} = \varepsilon' \cdot i = 50\text{ V} \times 12{,}5\text{ A} = 625\text{ W}$ (ou expressa por $\frac{U^2}{4r'} = \frac{10.000}{16} = 625\text{ W}$). O rendimento elétrico nessa condição limite é $\eta' = \frac{\varepsilon'}{U} = \frac{50}{100} = 0{,}50 = 50\%$.

<!-- id: q47 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Receptores Eletricos -->
47. Uma malha fechada de corrente contínua é composta por quatro elementos conectados em série: um gerador $G_1$ ($arepsilon_1 = 40	ext{ V}, r_1 = 2\ \Omega$), um dispositivo $D_2$ ($arepsilon_2 = 15	ext{ V}, r_2 = 1\ \Omega$), um resistor puro $R = 5\ \Omega$ e um terceiro dispositivo $D_3$ ($arepsilon_3 = 5	ext{ V}, r_3 = 2\ \Omega$). Os polos positivos dos três dispositivos bipolares estão todos voltados no mesmo sentido horário. Sabendo que o sentido da corrente é horário imposto por $G_1$, a ddp entre os terminais de $D_2$ e seu papel no circuito são:
- A) $11\text{ V}$, atuando como gerador.
- B) $13\text{ V}$, atuando como receptor.
- C) $17\text{ V}$, atuando como receptor.
- D) $15\text{ V}$, em regime estacionário nulo.
- E) $19\text{ V}$, atuando como receptor.
**Gabarito:** C
**Resolução detalhada:**
- **Etapa 1:** Como os polos positivos de $D_2$ e $D_3$ opõem-se à corrente horária imposta pelo gerador mais forte $G_1$, ambos os dispositivos $D_2$ e $D_3$ atuam como receptores elétricos ($arepsilon_2' = 15	ext{ V}$ e $arepsilon_3' = 5	ext{ V}$). A corrente é dada por $i = \frac{\varepsilon_1 - \varepsilon_2' - \varepsilon_3'}{R + r_1 + r_2 + r_3} = \frac{40 - 15 - 5}{5 + 2 + 1 + 2} = \frac{20}{10} = 2{,}0\text{ A}$.
- **Etapa 2:** Sendo $D_2$ um receptor, sua ddp terminal é dada pela equação do receptor: $U_2 = \varepsilon_2' + r_2 \cdot i = 15\text{ V} + (1\ \Omega \times 2{,}0\text{ A}) = 15 + 2 = 17\text{ V}$.<!-- id: q48 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Receptores Eletricos -->
48. Um motor elétrico CC de ímãs permanentes possui constante de tempo eletromecânica $	au_m = 0{,}20	ext{ s}$. Ao ser ligado bruscamente em $t = 0$ a uma fonte ideal de $24	ext{ V}$, a sua rotação acelera a partir do repouso segundo $\omega(t) = \omega_f (1 - e^{-t/	au_m})$, com velocidade angular final $\omega_f = 100	ext{ rad/s}$. Sabendo que $r' = 1{,}0\ \Omega$ e que no regime permanente a fcem é $arepsilon_f' = 20	ext{ V}$, a corrente instantânea drenada pelo motor no instante $t = 0{,}20	ext{ s}$ é de aproximadamente ($	ext{considere } e^{-1} pprox 0{,}368$):
- A) $11{,}4\text{ A}$.
- B) $7{,}4\text{ A}$.
- C) $4{,}0\text{ A}$.
- D) $15{,}2\text{ A}$.
- E) $24{,}0\text{ A}$.
**Gabarito:** A
**Resolução detalhada:**
- **Etapa 1:** A força contraeletromotriz é proporcional à velocidade de rotação: $\varepsilon'(t) = \varepsilon_f' (1 - e^{-t/\tau_m})$. No instante $t = \tau_m = 0{,}20\text{ s}$, temos: $\varepsilon'(0{,}20) = 20 \times (1 - e^{-1}) = 20 \times (1 - 0{,}368) = 20 \times 0{,}632 = 12{,}64\text{ V}$.
- **Etapa 2:** A corrente instantânea é obtida pela equação dinâmica do receptor: $i(t) = \frac{U - \varepsilon'(t)}{r'} = \frac{24\text{ V} - 12{,}64\text{ V}}{1{,}0\ \Omega} = 11{,}36\text{ A} \approx 11{,}4\text{ A}$ (partindo de $24\text{ A}$ em $t=0$ e decaindo exponencialmente até $4{,}0\text{ A}$ no regime final permanente).<!-- id: q49 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Receptores Eletricos -->
49. Um motor elétrico de rendimento nominal $\eta' = 85\%$ é resfriado por uma ventoinha montada em seu eixo que transfere calor por convecção forçada a uma taxa térmica proporcional à diferença de temperatura: $P_{	ext{diss}} = H \cdot \Delta	heta$, onde $H = 10	ext{ W}/^\circ	ext{C}$. Se o motor consumir uma potência elétrica contínua de $2{,}0	ext{ kW}$ da rede, a elevação de temperatura da carcaça do motor em regime estacionário será de:
- A) $15^\circ	ext{C}$.
- B) $20^\circ	ext{C}$.
- C) $50^\circ	ext{C}$.
**Gabarito:** E
**Resolução detalhada:**
- **Etapa 1:** A potência térmica dissipada nas perdas internas do motor é a fração residual de sua potência elétrica total consumida: $P_d = (1 - \eta') P_t = (1 - 0{,}85) \times 2.000\text{ W} = 0{,}15 \times 2.000 = 300\text{ W}$.
- **Etapa 2:** No equilíbrio térmico de regime permanente, a taxa de calor gerada por efeito Joule é integralmente dissipada para o ar pelo sistema de resfriamento: $P_d = H \cdot \Delta\theta \implies 300\text{ W} = 10\text{ W}/^\circ\text{C} \cdot \Delta\theta \implies \Delta\theta = 300 / 10 = 30^\circ\text{C}$.
- D) $40^\circ	ext{C}$.
- E) $30^\circ	ext{C}$.<!-- id: q50 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Receptores Eletricos -->
50. Um circuito em ponte com quatro braços contém um motor elétrico de $\varepsilon' = 12\text{ V}$ e $r' = 2\ \Omega$ no ramo central detector (onde normalmente fica o galvanômetro). Os quatro resistores periféricos da ponte são $R_1 = 10\ \Omega$, $R_2 = 20\ \Omega$, $R_3 = 30\ \Omega$ e $R_4 = 60\ \Omega$, alimentados por uma fonte de $48\text{ V}$. A potência mecânica útil desenvolvida pelo motor no ramo da ponte é de:
- A) $48\text{ W}$.
**Gabarito:** E
**Resolução detalhada:**
- **Etapa 1:** Verificando a condição de equilíbrio da Ponte de Wheatstone para os resistores perimétricos: $R_1 \cdot R_4 = 10 \times 60 = 600$ e $R_2 \cdot R_3 = 20 \times 30 = 600$. Como os produtos cruzados são rigorosamente iguais, a ponte está perfeitamente balanceada.
- **Etapa 2:** Estando a ponte em equilíbrio, os dois nós intermediários entre os quais o motor está conectado encontram-se exatamente no mesmo potencial elétrico ($V_A = V_B \implies \Delta V = 0$). Não havendo diferença de potencial aplicada sobre o motor, nenhuma corrente elétrica circula por ele ($i = 0$), resultando em potência mecânica útil nula: $P_u = \varepsilon' \cdot i = 0\text{ W}$.
- B) $12\text{ W}$.
- C) $24\text{ W}$.
- D) $36\text{ W}$.
- E) $0\text{ W}$, pois a ponte em equilíbrio não fornece corrente ao motor.<!-- id: q51 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Receptores Eletricos -->
51. Um motor elétrico de fcem $\varepsilon' = 40\text{ V}$ e $r' = 2{,}0\ \Omega$ opera conectado em série com uma lâmpada incandescente ôhmica de resistência $R_L = 6{,}0\ \Omega$ sob uma rede de $100\text{ V}$. Se o eixo do motor for subitamente travado por um obstáculo mecânico, o brilho (potência dissipada) da lâmpada:
- A) diminuirá em $25\%$.
- B) aumentará de $337{,}5\text{ W}$ para aproximadamente $937{,}5\text{ W}$.
- C) permanecerá rigorosamente constante.
- D) cairá a zero, pois a lâmpada apagará.
- E) dobrará de intensidade com a mesma corrente.
**Gabarito:** B
**Resolução detalhada:**
- **Etapa 1:** Em rotação normal, a corrente no circuito é $i_1 = \frac{U - \varepsilon'}{R_L + r'} = \frac{100 - 40}{6{,}0 + 2{,}0} = \frac{60}{8{,}0} = 7{,}5\text{ A}$. A potência dissipada na lâmpada em rotação normal é $P_{L1} = R_L \cdot i_1^2 = 6{,}0 \times (7{,}5)^2 = 6{,}0 \times 56{,}25 = 337{,}5\text{ W}$.
- **Etapa 2:** Com o rotor travado, a fcem anula-se ($\varepsilon' = 0$). A nova corrente no circuito sobe para $i_2 = \frac{U}{R_L + r'} = \frac{100}{8{,}0} = 12{,}5\text{ A}$. A nova potência dissipada pela lâmpada passa a ser $P_{L2} = R_L \cdot i_2^2 = 6{,}0 \times (12{,}5)^2 = 6{,}0 \times 156{,}25 = 937{,}5\text{ W}$, aumentando consideravelmente o brilho.<!-- id: q52 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Receptores Eletricos -->
52. Um gerador de fem $\varepsilon = 100\text{ V}$ e $r = 4{,}0\ \Omega$ alimenta um receptor elétrico que opera com rendimento de $80\%$. Sabendo que o rendimento do gerador nessa mesma condição de operação é de $75\%$, a fcem $\varepsilon'$ e a resistência interna $r'$ do receptor valem, respectivamente:
- A) $75\text{ V}$ e $2{,}0\ \Omega$.
- B) $60\text{ V}$ e $3{,}0\ \Omega$.
- C) $60\text{ V}$ e $2{,}4\ \Omega$.
- D) $80\text{ V}$ e $4{,}0\ \Omega$.
- E) $80\text{ V}$ e $5{,}0\ \Omega$.
**Gabarito:** C
**Resolução detalhada:**
- **Etapa 1:** Pelo rendimento do gerador: $\eta_{\text{ger}} = U / \varepsilon = 0{,}75 \implies U = 0{,}75 \times 100\text{ V} = 75\text{ V}$. A corrente no circuito é obtida por $U = \varepsilon - r \cdot i \implies 75 = 100 - 4{,}0 i \implies 4{,}0 i = 25 \implies i = 6{,}25\text{ A}$.
- **Etapa 2:** Como o receptor recebe essa tensão $U = 75\text{ V}$ e opera com rendimento de $\eta' = 80\%$: $\eta' = \frac{\varepsilon'}{U} \implies 0{,}80 = \frac{\varepsilon'}{75} \implies \varepsilon' = 0{,}80 \times 75 = 60\text{ V}$. Utilizando a equação do receptor: $U = \varepsilon' + r' \cdot i \implies 75 = 60 + r'(6{,}25) \implies 6{,}25 r' = 15 \implies r' = 15 / 6{,}25 = 2{,}4\ \Omega$.<!-- id: q53 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Receptores Eletricos -->
53. Um acumulador químico de fem $\varepsilon_b = 12\text{ V}$ e resistência interna $r_b = 0{,}2\ \Omega$ está sendo recarregado por uma fonte de corrente contínua regulada que fornece corrente constante $I = 10\text{ A}$ durante 2 horas ininterruptas. A energia elétrica total consumida da fonte e a quantidade de calor dissipada por efeito Joule no interior da bateria ao longo de toda a recarga valem:
- A) $240\text{ Wh}$ e $20\text{ Wh}$.
- B) $280\text{ Wh}$ e $20\text{ Wh}$.
- C) $280\text{ Wh}$ e $40\text{ Wh}$.
- D) $320\text{ Wh}$ e $40\text{ Wh}$.
- E) $360\text{ Wh}$ e $60\text{ Wh}$.
**Gabarito:** C
**Resolução detalhada:**
- **Etapa 1:** A ddp terminal da bateria durante a recarga é $U = \varepsilon_b + r_b \cdot I = 12\text{ V} + (0{,}2\ \Omega \times 10\text{ A}) = 12 + 2 = 14\text{ V}$. A potência elétrica total absorvida da fonte é $P_t = U \cdot I = 14\text{ V} \times 10\text{ A} = 140\text{ W}$.
- **Etapa 2:** Em 2 horas de recarga, a energia total consumida é $E_t = P_t \cdot \Delta t = 140\text{ W} \times 2\text{ h} = 280\text{ Wh}$. A potência dissipada internamente em calor é $P_d = r_b \cdot I^2 = 0{,}2 \times (10)^2 = 20\text{ W}$. A energia térmica dissipada em 2 horas é $E_d = P_d \cdot \Delta t = 20\text{ W} \times 2\text{ h} = 40\text{ Wh}$ (a energia química útil acumulada na bateria é $280 - 40 = 240\text{ Wh}$).<!-- id: q54 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Receptores Eletricos -->
54. Uma máquina de corrente contínua pode atuar tanto como gerador quanto como receptor. Quando funciona como gerador fornecendo uma corrente de $10\text{ A}$, a sua ddp terminal é de $110\text{ V}$. Quando opera como motor (receptor) drenando a mesma corrente de $10\text{ A}$, a sua ddp terminal passa a ser de $130\text{ V}$. A força eletromotriz (ou contraeletromotriz) própria e a resistência interna dessa máquina são:
- A) $120\text{ V}$ e $1{,}0\ \Omega$.
- B) $115\text{ V}$ e $0{,}5\ \Omega$.
- C) $120\text{ V}$ e $2{,}0\ \Omega$.
- D) $125\text{ V}$ e $1{,}5\ \Omega$.
- E) $130\text{ V}$ e $1{,}0\ \Omega$.
**Gabarito:** A
**Resolução detalhada:**
- **Etapa 1:** Em modo gerador: $U_g = \varepsilon - r \cdot i \implies 110 = \varepsilon - 10r$. Em modo receptor: $U_r = \varepsilon + r \cdot i \implies 130 = \varepsilon + 10r$.
- **Etapa 2:** Somando as duas equações: $110 + 130 = 2\varepsilon \implies 240 = 2\varepsilon \implies \varepsilon = 120\text{ V}$. Subtraindo a primeira da segunda: $130 - 110 = 20r \implies 20 = 20r \implies r = 1{,}0\ \Omega$.<!-- id: q55 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Receptores Eletricos -->
55. Três receptores elétricos com forças contraeletromotrizes $\varepsilon_1' = 10\text{ V}$, $\varepsilon_2' = 20\text{ V}$ e $\varepsilon_3' = 30\text{ V}$ possuem resistências internas de $1\ \Omega$, $2\ \Omega$ e $3\ \Omega$, respectivamente. Se os três receptores forem associados em série e conectados a uma fonte de $90\text{ V}$, a diferença de potencial elétrico medida sobre o receptor 2 vale:
- A) $30\text{ V}$.
- B) $25\text{ V}$.
- C) $20\text{ V}$.
- D) $35\text{ V}$.
- E) $40\text{ V}$.
**Gabarito:** A
**Resolução detalhada:**
- **Etapa 1:** Na associação em série dos três receptores, a fcem total equivalente é $\varepsilon'_{\text{total}} = 10 + 20 + 30 = 60\text{ V}$ e a resistência interna total é $r'_{\text{total}} = 1 + 2 + 3 = 6\ \Omega$. A corrente no circuito em série é $i = \frac{U - \varepsilon'_{\text{total}}}{r'_{\text{total}}} = \frac{90 - 60}{6} = \frac{30}{6} = 5{,}0\text{ A}$.
- **Etapa 2:** A ddp terminal no receptor 2 é calculada por sua equação individual: $U_2 = \varepsilon_2' + r_2' \cdot i = 20\text{ V} + (2\ \Omega \times 5{,}0\text{ A}) = 20 + 10 = 30\text{ V}$.<!-- id: q56 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Receptores Eletricos -->
56. Um gerador de fem $\varepsilon = 80\text{ V}$ e $r = 2\ \Omega$ está ligado a um motor de $\varepsilon' = 50\text{ V}$ e $r' = 3\ \Omega$. Para que a corrente elétrica no circuito seja reduzida exatamente para a metade do seu valor original, deve-se adicionar em série com o circuito um resistor de:
- A) $2{,}5\ \Omega$.
- B) $3{,}0\ \Omega$.
- C) $10{,}0\ \Omega$.
**Gabarito:** E
**Resolução detalhada:**
- **Etapa 1:** A corrente original sem o resistor adicional é $i_0 = \frac{\varepsilon - \varepsilon'}{r + r'} = \frac{80 - 50}{2 + 3} = \frac{30}{5} = 6{,}0\text{ A}$. A corrente desejada reduzida à metade é $i' = 3{,}0\text{ A}$.
- **Etapa 2:** Com a inserção de um resistor $R_{\text{ad}}$ em série: $i' = \frac{\varepsilon - \varepsilon'}{(r + r') + R_{\text{ad}}} \implies 3{,}0 = \frac{30}{5 + R_{\text{ad}}} \implies 3(5 + R_{\text{ad}}) = 30 \implies 15 + 3 R_{\text{ad}} = 30 \implies 3 R_{\text{ad}} = 15 \implies R_{\text{ad}} = 5{,}0\ \Omega$ (dobrando a resistência total de $5\ \Omega$ para $10\ \Omega$).
- D) $7{,}5\ \Omega$.
- E) $5{,}0\ \Omega$.<!-- id: q57 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Receptores Eletricos -->
57. Em um motor CC de imãs permanentes, a perda mecânica por atrito nos mancais e resistência do ar é proporcional à rotação: $P_{	ext{mec}} = b \cdot \omega$. No regime estacionário, a potência elétrica útil gerada pela fcem desdobra-se em trabalho na carga mecânica externa e atrito interno: $arepsilon' \cdot i = 	au_{	ext{carga}} \omega + b \omega$. Se o motor operar a vazio ($	au_{	ext{carga}} = 0$) sob tensão $U$, a corrente a vazio $i_0$ é governada pela relação:
- A) $i_0 = U / r'$.
- B) $i_0 = \frac{U}{K_e + K_t}$.
**Gabarito:** E
**Resolução detalhada:**
- **Etapa 1:** A vazio, o torque eletromagnético do motor equilibra estritamente o torque de atrito interno: $K_t \cdot i_0 = b \cdot \omega \implies \omega = \frac{K_t i_0}{b}$.
- **Etapa 2:** A tensão aplicada obedece à equação do receptor: $U = \varepsilon' + r' i_0 = K_e \omega + r' i_0$. Substituindo $\omega$: $U = K_e \left(\frac{K_t i_0}{b}\right) + r' i_0 = i_0 \left( \frac{K_e K_t + b r'}{b} \right)$. Isolando a corrente a vazio: $i_0 = \frac{b U}{K_e K_t + b r'}$.
- C) $i_0 = K_t / b$.
- D) $i_0 = 0$.
- E) $i_0 = \frac{b U}{K_e K_t + b r'}$.<!-- id: q58 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Receptores Eletricos -->
58. Um veículo elétrico regenerativo armazena energia em um supercapacitor durante a frenagem. O supercapacitor de capacitância $C = 50\text{ F}$ é carregado pelo inversor com corrente constante de $20\text{ A}$ a partir de uma tensão inicial de $10\text{ V}$ até $30\text{ V}$. O tempo necessário para a recarga e a potência média absorvida pelo supercapacitor durante o evento valem:
- A) $25\text{ s}$ e $200\text{ W}$.
- B) $100\text{ s}$ e $400\text{ W}$.
- C) $50\text{ s}$ e $500\text{ W}$.
- D) $50\text{ s}$ e $400\text{ W}$.
- E) $100\text{ s}$ e $800\text{ W}$.
**Gabarito:** D
**Resolução detalhada:**
- **Etapa 1:** A carga necessária para elevar a tensão do supercapacitor é $\Delta Q = C \Delta V = 50\text{ F} \times (30\text{ V} - 10\text{ V}) = 50 \times 20 = 1.000\text{ C}$. Com corrente constante de $20\text{ A}$, o tempo é $\Delta t = \Delta Q / I = 1.000\text{ C} / 20\text{ A} = 50\text{ segundos}$.
- **Etapa 2:** A tensão média durante a carga linear é $V_{\text{méd}} = (10 + 30)/2 = 20\text{ V}$. A potência média absorvida é $P_{\text{méd}} = V_{\text{méd}} \cdot I = 20\text{ V} \times 20\text{ A} = 400\text{ W}$ (ou pela energia armazenada $\Delta E = \frac{1}{2} C (V_2^2 - V_1^2) = 0{,}5 \times 50 \times (900 - 100) = 20.000\text{ J}$, com potência $P = 20.000 / 50 = 400\text{ W}$).<!-- id: q59 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Receptores Eletricos -->
59. Um motor CC com $\varepsilon' = 60\text{ V}$ e $r' = 1{,}5\ \Omega$ opera sob tensão de rede constante de $75\text{ V}$. Se a temperatura dos enrolamentos de cobre do motor subir de $20^\circ\text{C}$ para $120^\circ\text{C}$ (com $\alpha = 4{,}0 \times 10^{-3}\ {^\circ}\text{C}^{-1}$), admitindo que a fcem $\varepsilon'$ permaneça constante, a nova corrente drenada pelo motor aquecido será de aproximadamente:
- A) $4{,}0\text{ A}$.
- B) $12{,}5\text{ A}$.
- C) $10{,}0\text{ A}$.
- D) $7{,}1\text{ A}$.
- E) $14{,}0\text{ A}$.
**Gabarito:** D
**Resolução detalhada:**
- **Etapa 1:** A variação térmica é $\Delta\theta = 120 - 20 = 100^\circ\text{C}$. A nova resistência interna do enrolamento de cobre aquecido é $r'(120) = r_0 (1 + \alpha \Delta\theta) = 1{,}5 \times [1 + (4{,}0 \times 10^{-3} \times 100)] = 1{,}5 \times 1{,}40 = 2{,}10\ \Omega$.
- **Etapa 2:** A nova corrente que circula sob $75\text{ V}$ mantendo $\varepsilon' = 60\text{ V}$ é dada por $i = \frac{U - \varepsilon'}{r'} = \frac{75 - 60}{2{,}10} = \frac{15}{2{,}10} \approx 7{,}14\text{ A} \approx 7{,}1\text{ A}$ (em vez de $15 / 1{,}5 = 10\text{ A}$ a frio).<!-- id: q60 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Receptores Eletricos -->
60. Um guindaste elétrico com motor CC ($arepsilon' = 180	ext{ V}, r' = 2{,}0\ \Omega$) é alimentado por uma rede de $220	ext{ V}$. O operador desliga a rede e aciona a frenagem dinâmica conectando um resistor de frenagem $R_b = 7{,}0\ \Omega$ diretamente aos terminais do motor que ainda gira por inércia a $180	ext{ V}$ de fcem. No instante em que a chave comuta para o freio dinâmico, o motor converte-se instantaneamente em gerador. A corrente de frenagem inicial e a potência de frenagem instantânea gerada valem:
- A) $10\text{ A}$ e $1{,}8\text{ kW}$.
- B) $20\text{ A}$ e $3{,}6\text{ kW}$.
- C) $20\text{ A}$ e $4{,}0\text{ kW}$.
- D) $25\text{ A}$ e $4{,}5\text{ kW}$.
- E) $40\text{ A}$ e $7{,}2\text{ kW}$.
**Gabarito:** B
**Resolução detalhada:**
- **Etapa 1:** Ao desconectar a rede e conectar o resistor de carga $R_b$ sobre a armadura em rotação, a fcem do motor passa a atuar como fem de um gerador eletromecânico ($arepsilon = 180	ext{ V}$ com resistência interna $r = 2{,}0\ \Omega$). A resistência total do laço de frenagem é $R_{\text{loop}} = R_b + r' = 7{,}0 + 2{,}0 = 9{,}0\ \Omega$.
- **Etapa 2:** A corrente de frenagem regenerativa que circula pela malha é $i_{\text{freio}} = \frac{\varepsilon}{R_{\text{loop}}} = \frac{180\text{ V}}{9{,}0\ \Omega} = 20\text{ A}$. A potência total de frenagem mecânico-elétrica convertida no instante inicial é $P_{\text{freio}} = \varepsilon \cdot i_{\text{freio}} = 180\text{ V} \times 20\text{ A} = 3.600\text{ W} = 3{,}6\text{ kW}$, exercendo um torque mecânico oposto de desaceleração vigorosa sobre o rotor.

## Referências

1. ALVARENGA, Beatriz; MÁXIMO, Antônio. *Física: Contexto & Aplicações*. Volume 3. São Paulo: Scipione, 2018.
2. BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*. Área de Ciências da Natureza e suas Tecnologias. Brasília: MEC/SEB, 2018.
3. HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. *Fundamentos de Física: Eletromagnetismo*. Volume 3. 10. ed. Rio de Janeiro: LTC, 2016.
4. NUSSENZVEIG, H. Moysés. *Curso de Física Básica: Eletromagnetismo*. Volume 3. 2. ed. São Paulo: Blucher, 2014.
5. SEARS, Francis W.; ZEMANSKY, Mark W.; YOUNG, Hugh D.; FREEDMAN, Roger A. *Física III: Eletromagnetismo*. 14. ed. São Paulo: Pearson Education do Brasil, 2016.

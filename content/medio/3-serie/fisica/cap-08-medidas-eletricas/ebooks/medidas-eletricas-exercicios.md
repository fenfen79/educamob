---
série: "3ª Série"
disciplina: "Física"
unidade_tematica: "Eletromagnetismo"
objeto_de_conhecimento: "Medidas Elétricas e Ponte de Wheatstone"
habilidades:
  - "EM13CNT103"
  - "EM13CNT106"
  - "EM13CNT308"
ebook_fonte: "fis3-c08-obj1-amperimetro-voltimetro.md, fis3-c08-obj2-ponte-wheatstone.md"
nivel_dificuldade: "misto"
total_exercicios: 60
distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"
status_revisao: "pendente"
---

# Banco de Exercícios: Medidas Elétricas e Ponte de Wheatstone

## Nível Básico (Questões 01 a 20)


<!-- id: q01 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: basico | objeto: Medidas Eletricas e Ponte de Wheatstone -->
1. Para medir corretamente a intensidade da corrente elétrica que percorre um resistor em um circuito em funcionamento, o amperímetro deve ser conectado:
- A) em série com o resistor, possuindo idealmente resistência interna nula.
- B) em paralelo com o resistor, com resistência interna infinita.
- C) em paralelo com a fonte de alimentação, com resistência nula.
- D) entre a carcaça do aparelho e a haste de aterramento predial.
- E) em qualquer ponto do circuito, independentemente da topologia.
**Gabarito:** A
**Resolução detalhada:** O amperímetro mede a taxa de passagem de carga por unidade de tempo; por isso, deve ser inserido em série com o ramo analisado, de modo que toda a corrente seja forçada a passar através dele. Para não introduzir resistência adicional nem alterar a corrente original do circuito, um amperímetro ideal deve possuir resistência interna estritamente nula ($R_A = 0$).<!-- id: q02 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: basico | objeto: Medidas Eletricas e Ponte de Wheatstone -->
2. O voltímetro é o instrumento destinado à mensuração da diferença de potencial elétrico entre dois nós de um circuito. A sua ligação correta e a sua resistência interna ideal são:
- A) em série com o trecho medido, com resistência interna nula.
- B) em série com o trecho medido, com resistência interna infinita.
- C) em paralelo com o trecho medido, com resistência interna nula.
- D) em paralelo com o trecho medido, com resistência interna idealmente infinita.
- E) aterrado em um único terminal sem fechar circuito elétrico.
**Gabarito:** D
**Resolução detalhada:** A diferença de potencial existe entre dois pontos distintos do espaço; por isso, o voltímetro deve ser conectado em paralelo aos dois terminais sob análise. Para não desviar corrente dos ramos do circuito original e evitar o efeito de carga, a resistência interna de um voltímetro ideal deve ser infinitamente grande ($R_V = \infty$).<!-- id: q03 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Medidas Eletricas e Ponte de Wheatstone -->
3. Um estudante de laboratório conecta por engano um amperímetro ideal em paralelo com uma lâmpada ligada a uma bateria de $12\text{ V}$. A consequência imediata dessa ligação errônea é:
- A) o amperímetro registrar a tensão de doze volts sem sofrer danos.
- B) a ocorrência de um curto-circuito na lâmpada, com circulação de corrente excessiva pelo amperímetro.
- C) a lâmpada brilhar com intensidade quatro vezes maior que a normal.
- D) o aumento imediato da resistência interna da bateria química.
- E) a anulação de todos os campos magnéticos nos fios de ligação.
**Gabarito:** B
**Resolução detalhada:** Como o amperímetro ideal possui resistência praticamente nula ($R_A \approx 0$), ligá-lo em paralelo com a lâmpada equivale a conectar um fio ideal diretamente entre seus terminais. Isso estabelece um curto-circuito que desvia toda a corrente da lâmpada (que se apaga) e faz circular uma corrente muito elevada pelo medidor, podendo fundi-lo ou queimar o fusível de proteção.<!-- id: q04 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: basico | objeto: Medidas Eletricas e Ponte de Wheatstone -->
4. O transdutor eletromecânico primário utilizado na construção de amperímetros e voltímetros analógicos de ponteiro móvel é o:
- A) termistor NTC encapsulado.
- B) diodo zener polarizado reversamente.
- C) transformador elevador toroidal.
- D) galvanômetro de bobina móvel (D'Arsonval).
- E) piezoelétrico de quartzo ressonante.
**Gabarito:** D
**Resolução detalhada:** O galvanômetro de D'Arsonval é formado por uma pequena bobina condutora imersa no campo magnético de um ímã permanente, suspensa por molas espirais. A passagem de correntes muito pequenas produz um torque magnético proporcional à corrente, defletindo o ponteiro acoplado e servindo de base para construir amperímetros (com shunt) ou voltímetros (com resistor multiplicador).<!-- id: q05 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: basico | objeto: Medidas Eletricas e Ponte de Wheatstone -->
5. Para transformar um galvanômetro de fundo de escala modesto em um amperímetro capaz de medir correntes mais elevadas, deve-se conectar ao galvanômetro:
- A) um resistor de desvio (denominado shunt) de baixa resistência associado em paralelo.
- B) um resistor multiplicador de altíssima resistência associado em série.
- C) um capacitor eletrolítico em série para bloquear a corrente contínua.
- D) um indutor toroidal em paralelo para elevar a frequência do sinal.
- E) um diodo retificador em série para anular a ddp interna.
**Gabarito:** A
**Resolução detalhada:** Para que o instrumento meça correntes superiores à corrente máxima admissível do galvanômetro ($i_g$), conecta-se um resistor de resistência muito baixa em paralelo com a bobina, denominado resistor shunt ($R_s$). Esse shunt desvia a maior parte da corrente total, permitindo que apenas uma fração segura e calibrada ($i_g$) passe pelo mecanismo sensível.<!-- id: q06 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: basico | objeto: Medidas Eletricas e Ponte de Wheatstone -->
6. Para converter um galvanômetro sensível em um voltímetro capaz de medir altas diferenças de potencial, associa-se a ele:
- A) uma pilha química invertida para subtrair a tensão de fundo de escala.
- B) um resistor de baixíssimo valor conectado em paralelo (shunt).
- C) uma chave seletora comutadora em paralelo sem resistência.
- D) um resistor de valor muito elevado conectado em série (resistor multiplicador).
- E) uma haste condutora aterrada à terra comum.
**Gabarito:** D
**Resolução detalhada:** Para elevar a escala de medição de tensão sem queimar a bobina do galvanômetro, associa-se em série com ele um resistor de grande valor ôhmico, chamado resistor multiplicador ($R_m$). Esse resistor absorve a maior parte da tensão aplicada ($U - U_g$), garantindo que a corrente no galvanômetro não ultrapasse o limite de fundo de escala ($i_g$).<!-- id: q07 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: basico | objeto: Medidas Eletricas e Ponte de Wheatstone -->
7. Uma Ponte de Wheatstone clássica é constituída por quatro resistores dispostos em losango ($R_1, R_2, R_3, R_4$) com um galvanômetro detector conectado na ponte central. Diz-se que a ponte está em equilíbrio quando:
- A) a corrente elétrica total fornecida pela fonte atinge o valor infinito.
- B) as linhas de indução magnética do circuito entram em ressonância mecânica.
**Gabarito:** E
**Resolução detalhada:** O equilíbrio da Ponte de Wheatstone ocorre quando a diferença de potencial entre os dois nós intermediários conectados ao galvanômetro é zero ($V_C = V_D$). Como a ddp nos terminais do galvanômetro é nula, a corrente que o percorre é rigorosamente zero ($i_G = 0$), indicando leitura nula no detector.
- C) todos os quatro resistores possuem exatamente a mesma potência nominal.
- D) a ddp entre os nós de alimentação da bateria anula-se espontaneamente.
- E) a corrente elétrica que atravessa o galvanômetro detector é estritamente nula.<!-- id: q08 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: basico | objeto: Medidas Eletricas e Ponte de Wheatstone -->
8. A condição matemática analítica que define o equilíbrio de uma Ponte de Wheatstone com resistores $R_1, R_2$ nos ramos superiores e $R_3, R_4$ nos ramos inferiores correspondentes é expressa por:
- A) $R_1 + R_4 = R_2 + R_3$.
- B) $R_1^2 + R_2^2 = R_3^2 + R_4^2$.
**Gabarito:** E
**Resolução detalhada:** No equilíbrio, a igualdade de potenciais intermediários impõe que a razão de divisão de tensão nos dois ramos seja idêntica: $\frac{R_1}{R_3} = \frac{R_2}{R_4}$. Multiplicando cruzado, obtém-se a célebre relação de equilíbrio da Ponte de Wheatstone: o produto dos resistores dos braços opostos cruzados é igual: $R_1 \cdot R_4 = R_2 \cdot R_3$.
- C) $R_1 / R_4 = R_3 / R_2$.
- D) $R_1 \cdot R_2 = R_3 \cdot R_4$.
- E) $R_1 \cdot R_4 = R_2 \cdot R_3$.<!-- id: q09 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: basico | objeto: Medidas Eletricas e Ponte de Wheatstone -->
9. Em uma ponte de fio de laboratório didático, um fio condutor uniforme de comprimento total $100\text{ cm}$ é dividido em dois segmentos $L_1$ e $L_2$ por um cursor móvel. Se a ponte atinge o equilíbrio com um resistor padrão $R_p = 10\ \Omega$ quando $L_1 = 40\text{ cm}$ e $L_2 = 60\text{ cm}$, a resistência desconhecida $R_x$ associada ao segmento $L_1$ vale:
- A) $4{,}0\ \Omega$.
- B) $6{,}67\ \Omega$.
- C) $10{,}0\ \Omega$.
- D) $15{,}0\ \Omega$.
- E) $24{,}0\ \Omega$.
**Gabarito:** B
**Resolução detalhada:** Na ponte de fio métrico homogêneo, a resistência de cada trecho do fio é proporcional ao seu comprimento ($R \propto L$). A condição de equilíbrio fornece diretamente: $\frac{R_x}{R_p} = \frac{L_1}{L_2}$. Substituindo os valores: $R_x = R_p \times \left( \frac{L_1}{L_2} \right) = 10\ \Omega \times \left( \frac{40\text{ cm}}{60\text{ cm}} \right) = 10 \times \frac{2}{3} = \frac{20}{3} \approx 6{,}67\ \Omega$.

<!-- id: q10 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: basico | objeto: Medidas Eletricas e Ponte de Wheatstone -->
10. O ohmímetro é um instrumento utilizado para medir a resistência ôhmica direta de componentes elétricos. Para utilizá-lo com segurança e obter uma medição correta, o componente a ser testado deve:
- A) estar energizado sob a máxima voltagem permitida pelo circuito.
- B) estar completamente desenergizado e isolado do restante do circuito.
- C) estar conectado em paralelo direto com um amperímetro digital.
- D) ser mergulhado em água destilada para resfriamento térmico.
- E) ser alimentado exclusivamente por corrente alternada de alta frequência.
**Gabarito:** B
**Resolução detalhada:** O ohmímetro opera injetando uma corrente calibrada a partir de sua própria bateria interna e medindo a queda de tensão resultante. Se o circuito estiver ligado, as tensões externas danificarão o instrumento e falsearão a leitura. Além disso, o componente deve ser desconectado do circuito para evitar que caminhos paralelos alternativos alterem a resistência medida.

<!-- id: q11 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: basico | objeto: Medidas Eletricas e Ponte de Wheatstone -->
11. Um galvanômetro possui resistência interna $R_g = 50\ \Omega$ e atinge a deflexão de fundo de escala com uma corrente de $i_g = 2{,}0\text{ mA}$. A máxima diferença de potencial que pode ser aplicada diretamente aos terminais desse galvanômetro sem danificá-lo é:
- A) $0{,}10\text{ V}$.
- B) $0{,}01\text{ V}$.
- C) $1{,}00\text{ V}$.
- D) $10{,}0\text{ V}$.
- E) $25{,}0\text{ V}$.
**Gabarito:** A
**Resolução detalhada:** Pela Primeira Lei de Ohm, a tensão máxima que produz a corrente de fundo de escala é dada por $U_g = R_g \cdot i_g$. Substituindo os valores: $U_g = (50\ \Omega) \times (2{,}0 \times 10^{-3}\text{ A}) = 0{,}10\text{ V}$ ($100\text{ mV}$).<!-- id: q12 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Medidas Eletricas e Ponte de Wheatstone -->
12. O efeito de carga (ou perturbação instrumental) provocado pela introdução de um voltímetro real de resistência finita em paralelo com um resistor $R$ resulta sempre em uma medição de tensão:
- A) estritamente superior ao valor real que existia antes da conexão.
- B) oscilante entre o dobro e a metade do valor verdadeiro.
- C) exatamente idêntica ao valor real em qualquer hipótese experimental.
- D) ligeiramente inferior ao valor real que existia antes da conexão.
- E) nula, pois todo voltímetro consome integralmente o sinal elétrico.
**Gabarito:** D
**Resolução detalhada:** Ao associar o voltímetro real em paralelo com o resistor $R$, a resistência equivalente daquele trecho diminui ($R_{\text{par}} < R$), drenando uma pequena corrente adicional. Pela divisão de tensão do circuito, uma menor resistência no trecho sob medição acarreta uma queda de potencial ligeiramente menor, fazendo com que o voltímetro meça uma tensão inferior à verdadeira.<!-- id: q13 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: basico | objeto: Medidas Eletricas e Ponte de Wheatstone -->
13. Um multímetro digital moderno configurado na função de voltímetro em corrente contínua apresenta tipicamente uma resistência de entrada da ordem de:
- A) dez megaohms ($10\text{ M}\Omega$).
- B) dez ohms.
- C) cem ohms.
- D) zero ohm.
- E) dez gigaohms em supercondução.
**Gabarito:** A
**Resolução detalhada:** Para aproximar-se do comportamento de um voltímetro ideal ($R_V \to \infty$), os multímetros digitais utilizam circuitos de entrada baseados em amplificadores operacionais com transistores de efeito de campo (FET), oferecendo impedâncias de entrada padronizadas de aproximadamente $10\text{ M}\Omega$, minimizando o efeito de carga na esmagadora maioria dos circuitos.<!-- id: q14 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: basico | objeto: Medidas Eletricas e Ponte de Wheatstone -->
14. Uma Ponte de Wheatstone em equilíbrio possui os seguintes resistores: $R_1 = 15\ \Omega$, $R_2 = 45\ \Omega$ e $R_3 = 20\ \Omega$. Sabendo que a condição de equilíbrio é $R_1 \cdot R_4 = R_2 \cdot R_3$, o valor do quarto resistor $R_4$ é:
- A) $30\ \Omega$.
- B) $45\ \Omega$.
- C) $75\ \Omega$.
- D) $60\ \Omega$.
- E) $90\ \Omega$.
**Gabarito:** D
**Resolução detalhada:** Aplicando a condição de equilíbrio: $R_1 \cdot R_4 = R_2 \cdot R_3 \implies 15 \cdot R_4 = 45 \times 20 \implies 15 R_4 = 900 \implies R_4 = 900 / 15 = 60\ \Omega$.<!-- id: q15 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: basico | objeto: Medidas Eletricas e Ponte de Wheatstone -->
16. Ao se utilizar um amperímetro real que possui resistência interna $R_A = 0{,}5\ \Omega$ para medir a corrente em um circuito contendo uma fonte ideal de $12\text{ V}$ e um resistor de carga de $5{,}5\ \Omega$, a corrente medida pelo instrumento é de:
- A) $2{,}0\text{ A}$.
- B) $1{,}8\text{ A}$.
- C) $2{,}2\text{ A}$.
- D) $2{,}4\text{ A}$.
- E) $3{,}0\text{ A}$.
**Gabarito:** A
**Resolução detalhada:** O amperímetro é inserido em série com o resistor de carga. A resistência total vista pela fonte torna-se $R_{\text{total}} = R_A + R_{\text{carga}} = 0{,}5 + 5{,}5 = 6{,}0\ \Omega$. A corrente efetivamente medida será $i = U / R_{\text{total}} = 12\text{ V} / 6{,}0\ \Omega = 2{,}0\text{ A}$ (a corrente teórica original sem o instrumento seria $12 / 5{,}5 \approx 2{,}18\text{ A}$, ilustrando o erro de inserção).<!-- id: q16 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: basico | objeto: Medidas Eletricas e Ponte de Wheatstone -->
16. A sensibilidade de um voltímetro analógico é usualmente expressa pelo fabricante na unidade:
- A) ampère por volt ($	ext{A/V}$).
- B) ohm por volt ($\Omega/	ext{V}$).
- C) volt por ohm ($	ext{V/}\Omega$).
- D) watt por ampère ($	ext{W/A}$).
- E) siemens por metro ($	ext{S/m}$).
**Gabarito:** B
**Resolução detalhada:** A sensibilidade de um voltímetro analógico é dada pelo inverso da corrente de fundo de escala do galvanômetro ($S = 1 / i_g$), cuja unidade é $\Omega/	ext{V}$. Multiplicando a sensibilidade pela escala de tensão selecionada, obtém-se diretamente a resistência interna do instrumento naquela escala (por exemplo, um voltímetro de $20.000\ \Omega/	ext{V}$ na escala de 50 V possui resistência interna de $1\text{ M}\Omega$).

<!-- id: q17 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: basico | objeto: Medidas Eletricas e Ponte de Wheatstone -->
17. Um galvanômetro de resistência $R_g = 10\ \Omega$ e corrente de fundo de escala $i_g = 10\text{ mA}$ deve ser adaptado com um resistor multiplicador $R_m$ em série para medir tensões de até $10\text{ V}$. O valor de $R_m$ deve ser de:
- A) $90\ \Omega$.
- B) $990\ \Omega$.
- C) $490\ \Omega$.
- D) $1.000\ \Omega$.
- E) $9.990\ \Omega$.
**Gabarito:** B
**Resolução detalhada:** Na deflexão máxima sob $U = 10\text{ V}$, a corrente na associação em série deve ser exatamente $i_g = 10\text{ mA} = 0{,}010\text{ A}$. A resistência total do voltímetro deve ser $R_{\text{total}} = U / i_g = 10\text{ V} / 0{,}010\text{ A} = 1.000\ \Omega$. Como $R_{\text{total}} = R_g + R_m$, o resistor multiplicador vale $R_m = 1.000 - 10 = 990\ \Omega$.<!-- id: q18 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: basico | objeto: Medidas Eletricas e Ponte de Wheatstone -->
18. Para que um amperímetro construído a partir de um galvanômetro possa medir uma corrente total dez vezes maior do que a corrente de fundo de escala da sua bobina ($I = 10 i_g$), o resistor shunt ($R_s$) associado em paralelo deve ter valor igual a:
- A) $R_g / 10$.
- B) $9 R_g$.
- C) $R_g$.
- D) $R_g / 9$.
- E) $10 R_g$.
**Gabarito:** D
**Resolução detalhada:** Quando a corrente total é $I = 10 i_g$, uma fração $i_g$ passa pelo galvanômetro e os restantes $9 i_g$ devem passar pelo resistor shunt em paralelo ($i_s = 9 i_g$). Como ambos estão sob a mesma ddp: $R_s \cdot i_s = R_g \cdot i_g \implies R_s (9 i_g) = R_g i_g \implies R_s = R_g / 9$.<!-- id: q19 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: basico | objeto: Medidas Eletricas e Ponte de Wheatstone -->
19. Em uma medição indireta de resistência pelo método do voltímetro e amperímetro, o voltímetro indica $24\text{ V}$ e o amperímetro registra $1{,}5\text{ A}$. Desprezando as resistências internas dos medidores, o valor calculado da resistência é:
- A) $12\ \Omega$.
- B) $36\ \Omega$.
- C) $24\ \Omega$.
- D) $16\ \Omega$.
- E) $48\ \Omega$.
**Gabarito:** D
**Resolução detalhada:** Aplicando diretamente a definição da Primeira Lei de Ohm com base nas leituras ideais: $R = U / i = 24\text{ V} / 1{,}5\text{ A} = 16\ \Omega$.<!-- id: q20 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: basico | objeto: Medidas Eletricas e Ponte de Wheatstone -->
20. A grande vantagem metrológica do método da Ponte de Wheatstone na medição de resistências em relação ao método simples do voltímetro e amperímetro consiste em:
- A) dispensar qualquer fonte de corrente contínua para efetuar a leitura.
- B) operar exclusivamente com resistores supercondutores em temperatura criogênica.
- C) ser um método de zero (nulo), no qual a medição não depende da calibração do detector nem da resistência interna da fonte.
- D) medir simultaneamente a capacitância e a frequência da rede alternada.
- E) converter grandezas elétricas em sinais luminosos por difração laser.
**Gabarito:** C
**Resolução detalhada:** A Ponte de Wheatstone é um método de medição nula ou por oposição de zero. No ponto de equilíbrio, a corrente no galvanômetro é estritamente zero, eliminando qualquer queda de tensão no detector e tornando a medição da resistência incógnita dependente unicamente da precisão dos resistores padrão dos outros braços.

## Nível Intermediário (Questões 21 a 40)<!-- id: q21 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: intermediario | objeto: Medidas Eletricas e Ponte de Wheatstone -->
21. Um galvanômetro possui resistência interna $R_g = 18\ \Omega$ e corrente de fundo de escala $i_g = 5{,}0\text{ mA}$. Deseja-se utilizá-lo como um amperímetro para medir correntes de até $5{,}0\text{ A}$. O valor do resistor shunt ($R_s$) que deve ser soldado em paralelo com o galvanômetro é de aproximadamente:
- A) $3{,}600\ \Omega$.
**Gabarito:** E
**Resolução detalhada:** A corrente total máxima a ser medida é $I = 5{,}0\text{ A}$. A corrente que deve passar pelo galvanômetro é $i_g = 5{,}0\text{ mA} = 0{,}005\text{ A}$. A corrente que deve ser desviada pelo shunt é $i_s = I - i_g = 5{,}0 - 0{,}005 = 4{,}995\text{ A}$. Como o shunt e o galvanômetro estão em paralelo: $R_s \cdot i_s = R_g \cdot i_g \implies R_s = \frac{R_g \cdot i_g}{i_s} = \frac{18 \times 0{,}005}{4{,}995} = \frac{0{,}090}{4{,}995} \approx 0{,}018018\ \Omega \approx 0{,}018\ \Omega$.
- B) $0{,}036\ \Omega$.
- C) $0{,}180\ \Omega$.
- D) $1{,}800\ \Omega$.
- E) $0{,}018\ \Omega$.<!-- id: q22 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: intermediario | objeto: Medidas Eletricas e Ponte de Wheatstone -->
22. Para construir um voltímetro com escala de fundo de $150\text{ V}$ utilizando o mesmo galvanômetro da questão anterior ($R_g = 18\ \Omega$ e $i_g = 5{,}0\text{ mA}$), o valor do resistor multiplicador $R_m$ a ser associado em série é de:
- A) $15.000\ \Omega$.
- B) $75.000\ \Omega$.
**Gabarito:** E
**Resolução detalhada:** A resistência total do voltímetro para drenar no máximo $5{,}0\text{ mA}$ sob $150\text{ V}$ é dada por $R_{\text{total}} = U / i_g = 150\text{ V} / (5{,}0 \times 10^{-3}\text{ A}) = 30.000\ \Omega$. Como o voltímetro é formado pela série de $R_g$ e $R_m$: $R_m = R_{\text{total}} - R_g = 30.000\ \Omega - 18\ \Omega = 29.982\ \Omega$.
- C) $30.000\ \Omega$.
- D) $45.000\ \Omega$.
- E) $29.982\ \Omega$.<!-- id: q23 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: intermediario | objeto: Medidas Eletricas e Ponte de Wheatstone -->
23. Em um laboratório de metrologia, uma Ponte de Wheatstone é alimentada por uma bateria de $12\text{ V}$. Os resistores dos braços superiores são $R_1 = 100\ \Omega$ e $R_2 = 250\ \Omega$. No braço inferior oposto a $R_2$, encontra-se um resistor ajustável calibrado $R_3 = 50\ \Omega$. Quando a ponte atinge o equilíbrio com o detector nulo, a resistência incógnita $R_x$ (braço inferior oposto a $R_1$) vale:
- A) $125\ \Omega$.
- B) $50\ \Omega$.
- C) $20\ \Omega$.
- D) $200\ \Omega$.
- E) $500\ \Omega$.
**Gabarito:** C
**Resolução detalhada:** Pela regra de equilíbrio de produtos cruzados da ponte: $R_1 \cdot R_3 = R_2 \cdot R_x \implies 100 \times 50 = 250 \times R_x \implies 5.000 = 250 R_x \implies R_x = 5.000 / 250 = 20\ \Omega$.<!-- id: q24 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: intermediario | objeto: Medidas Eletricas e Ponte de Wheatstone -->
24. Um voltímetro real com sensibilidade de $20.000\ \Omega/\text{V}$ está configurado na escala de fundo de $10\text{ V}$. Ele é utilizado para medir a ddp sobre um resistor de $100\text{ k}\Omega$ conectado em série com outro resistor de $100\text{ k}\Omega$ sob uma fonte ideal de $10\text{ V}$. A ddp real medida pelo voltímetro será de:
- A) $3{,}33\text{ V}$.
- B) $5{,}00\text{ V}$.
- C) $4{,}55\text{ V}$.
- D) $4{,}00\text{ V}$.
- E) $6{,}67\text{ V}$.
**Gabarito:** D
**Resolução detalhada:** A resistência interna do voltímetro na escala de 10 V é $R_v = 20.000\ \Omega/\text{V} \times 10\text{ V} = 200.000\ \Omega = 200\text{ k}\Omega$. O voltímetro entra em paralelo com o resistor sob medição ($100\text{ k}\Omega$): $R_{\text{par}} = (100 \times 200)/(100 + 200) = 20.000 / 300 = 200/3\text{ k}\Omega \approx 66{,}67\text{ k}\Omega$. A resistência total do circuito é $R_{\text{eq}} = 100 + 200/3 = 500/3\text{ k}\Omega$. Pelo divisor de tensão: $U_{\text{med}} = 10\text{ V} \times \frac{200/3}{500/3} = 10 \times \frac{2}{5} = 4{,}0\text{ V}$ (em vez dos $5{,}0\text{ V}$ sem o voltímetro).<!-- id: q25 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Medidas Eletricas e Ponte de Wheatstone -->
25. No método de medição volt-amperimétrico de uma resistência desconhecida $R_x$, pode-se adotar a montagem 'a montante' (amperímetro antes do voltímetro) ou 'a jusante' (voltímetro ligado diretamente sobre $R_x$). A montagem 'a jusante' é recomendada prioritariamente quando:
- A) o valor de $R_x$ é muito pequeno em comparação com a resistência interna do amperímetro.
- B) a fonte de alimentação fornece exclusivamente corrente alternada de alta voltagem.
- C) o valor de $R_x$ é muito pequeno em comparação com a resistência interna do voltímetro ($R_x \ll R_v$).
- D) a resistência interna do voltímetro é rigorosamente igual à do amperímetro.
- E) o resistor $R_x$ é um supercondutor operando com corrente infinita.
**Gabarito:** C
**Resolução detalhada:** Na montagem a jusante, o voltímetro mede a tensão exata sobre $R_x$, mas o amperímetro mede a soma da corrente em $R_x$ com a corrente de fuga do voltímetro ($i_A = i_x + i_v$). Se $R_x \ll R_v$, a corrente desviada pelo voltímetro é desprezível perante $i_x$, tornando o erro sistemático insignificante e recomendando essa montagem para resistências de valores baixos ou moderados.<!-- id: q26 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: intermediario | objeto: Medidas Eletricas e Ponte de Wheatstone -->
26. Um técnico necessita de um voltímetro com escala de $0$ a $300\text{ V}$, mas dispõe apenas de um miliamperímetro com fundo de escala $I_{\text{fs}} = 1{,}0\text{ mA}$ e resistência interna de $100\ \Omega$. O valor do resistor multiplicador $R_m$ que ele deve adicionar em série com o instrumento é:
- A) $1{,}0\text{ M}\Omega$.
**Gabarito:** E
**Resolução detalhada:** A resistência total requerida para o instrumento é $R_{\text{total}} = U_{\text{max}} / I_{\text{fs}} = 300\text{ V} / (1{,}0 \times 10^{-3}\text{ A}) = 300.000\ \Omega = 300\text{ k}\Omega$. Subtraindo a resistência interna do próprio miliamperímetro ($100\ \Omega = 0{,}1\text{ k}\Omega$): $R_m = 300.000 - 100 = 299.900\ \Omega = 299{,}9\text{ k}\Omega$.
- B) $300{,}0\text{ k}\Omega$.
- C) $300{,}1\text{ k}\Omega$.
- D) $600{,}0\text{ k}\Omega$.
- E) $299{,}9\text{ k}\Omega$.<!-- id: q27 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: intermediario | objeto: Medidas Eletricas e Ponte de Wheatstone -->
27. Em uma ponte de fio de comprimento total $1{,}00\text{ m}$, utiliza-se um resistor de referência $R_p = 50\ \Omega$. Ao buscar o equilíbrio com um resistor desconhecido $R_x$, o cursor atinge o ponto de corrente nula a $30{,}0\text{ cm}$ do terminal ligado a $R_p$. A resistência $R_x$ conectada ao outro terminal (trecho de $70{,}0\text{ cm}$) vale:
- A) $21{,}4\ \Omega$.
- B) $35{,}0\ \Omega$.
- C) $116{,}7\ \Omega$.
- D) $71{,}4\ \Omega$.
- E) $150{,}0\ \Omega$.
**Gabarito:** C
**Resolução detalhada:** A relação de equilíbrio da ponte métrica é $\frac{R_p}{L_1} = \frac{R_x}{L_2}$, onde $L_1 = 30{,}0\text{ cm}$ e $L_2 = 100 - 30 = 70{,}0\text{ cm}$. Isolando $R_x$: $R_x = R_p \times \left(\frac{L_2}{L_1}\right) = 50\ \Omega \times \left(\frac{70}{30}\right) = 50 \times \frac{7}{3} = \frac{350}{3} \approx 116{,}67\ \Omega \approx 116{,}7\ \Omega$.<!-- id: q28 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: intermediario | objeto: Medidas Eletricas e Ponte de Wheatstone -->
28. Um amperímetro com resistência interna $R_A = 0{,}20\ \Omega$ é colocado em série com um resistor de $3{,}80\ \Omega$ ligado a uma bateria de fem $\varepsilon = 12\text{ V}$ e resistência interna $r = 0{,}0\ \Omega$. O erro percentual relativo cometido na medição da corrente devido à presença do amperímetro é de:
- A) $-5{,}0\%$.
- B) $-2{,}5\%$.
- C) $-10{,}0\%$.
- D) $+5{,}0\%$.
- E) $+10{,}0\%$.
**Gabarito:** A
**Resolução detalhada:** A corrente real original sem o instrumento seria $i_{\text{real}} = 12\text{ V} / 3{,}80\ \Omega \approx 3{,}1579\text{ A}$. Com a inserção do amperímetro em série, a resistência total passa a ser $R_{\text{total}} = 3{,}80 + 0{,}20 = 4{,}00\ \Omega$, e a corrente medida é $i_{\text{med}} = 12 / 4{,}00 = 3{,}00\text{ A}$. O erro percentual relativo é: $\frac{i_{\text{med}} - i_{\text{real}}}{i_{\text{real}}} = \frac{3{,}00 - 3{,}1579}{3{,}1579} = -\frac{0{,}1579}{3{,}1579} \approx -0{,}050 = -5{,}0\%$.<!-- id: q29 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: intermediario | objeto: Medidas Eletricas e Ponte de Wheatstone -->
29. Uma Ponte de Wheatstone em equilíbrio possui $R_1 = 40\ \Omega$ e $R_2 = 60\ \Omega$ no ramo superior, alimentada por $24\text{ V}$. No nó intermediário entre $R_1$ e $R_3$, o potencial elétrico relativo ao polo negativo da fonte é de:
- A) $8\text{ V}$.
- B) $14{,}4\text{ V}$.
- C) $12\text{ V}$.
- D) $9{,}6\text{ V}$.
- E) $16\text{ V}$.
**Gabarito:** B
**Resolução detalhada:** Se os resistores do ramo superior são $R_1 = 40\ \Omega$ e do ramo inferior correspondente é $R_3 = 60\ \Omega$ alimentados por $24\text{ V}$, a corrente nesse ramo é $i = 24 / (40 + 60) = 24 / 100 = 0{,}24\text{ A}$. A ddp sobre o resistor inferior $R_3$ (que define o potencial do nó intermediário em relação ao polo negativo de terra) é $V = R_3 \cdot i = 60\ \Omega \times 0{,}24\text{ A} = 14{,}4\text{ V}$.<!-- id: q30 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: intermediario | objeto: Medidas Eletricas e Ponte de Wheatstone -->
30. Deseja-se quadruplicar o alcance de um amperímetro cuja resistência interna é $R_A = 12\ \Omega$. O valor do resistor shunt $R_s$ que deve ser colocado em paralelo com esse amperímetro vale:
- A) $2\ \Omega$.
- B) $4\ \Omega$.
- C) $3\ \Omega$.
- D) $6\ \Omega$.
- E) $8\ \Omega$.
**Gabarito:** B
**Resolução detalhada:** O fator de multiplicação de escala é $n = 4$ (o novo alcance é $I = 4 I_0$). A fórmula clássica de dimensionamento do shunt é $R_s = \frac{R_A}{n - 1}$. Substituindo os valores numéricos: $R_s = \frac{12\ \Omega}{4 - 1} = \frac{12}{3} = 4\ \Omega$.<!-- id: q31 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: intermediario | objeto: Medidas Eletricas e Ponte de Wheatstone -->
31. Um voltímetro com escala de $0$ a $50\text{ V}$ tem resistência interna $R_v = 100\text{ k}\Omega$. Para ampliar sua escala para $0$ a $250\text{ V}$, deve-se adicionar em série com ele um resistor multiplicador de:
- A) $100\text{ k}\Omega$.
- B) $250\text{ k}\Omega$.
- C) $400\text{ k}\Omega$.
- D) $500\text{ k}\Omega$.
- E) $1{,}0\text{ M}\Omega$.
**Gabarito:** C
**Resolução detalhada:** O novo alcance é 5 vezes maior ($m = 250 / 50 = 5$). O resistor multiplicador a ser associado em série é dado por $R_m = R_v (m - 1)$. Substituindo: $R_m = 100\text{ k}\Omega \times (5 - 1) = 100\text{ k}\Omega \times 4 = 400\text{ k}\Omega$.

<!-- id: q32 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: intermediario | objeto: Medidas Eletricas e Ponte de Wheatstone -->
32. Em uma ponte de Wheatstone utilizada como termômetro resistivo, três resistores fixos valem $R_1 = 100\ \Omega$, $R_2 = 100\ \Omega$ e $R_3 = 100\ \Omega$. O quarto braço é um sensor de platina Pt100 cuja resistência a $0^\circ\text{C}$ é $100\ \Omega$ e varia com coeficiente $\alpha = 3{,}9 \times 10^{-3}\ {^\circ}\text{C}^{-1}$. Quando a temperatura atinge $50^\circ\text{C}$, a resistência do Pt100 passa a ser de:
- A) $103{,}9\ \Omega$.
- B) $109{,}75\ \Omega$.
- C) $119{,}5\ \Omega$.
- D) $139{,}0\ \Omega$.
- E) $150{,}0\ \Omega$.
**Gabarito:** C
**Resolução detalhada:** A resistência do sensor térmico varia segundo a expressão $R(\theta) = R_0 (1 + \alpha \Delta\theta)$. Substituindo os valores conhecidos: $R(50) = 100 \times [1 + (3{,}9 \times 10^{-3} \times 50)] = 100 \times [1 + 0{,}195] = 100 \times 1{,}195 = 119{,}5\ \Omega$.

<!-- id: q33 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: intermediario | objeto: Medidas Eletricas e Ponte de Wheatstone -->
33. Um ohmímetro série analógico é construído com uma pilha de $1{,}5\text{ V}$ e um miliamperímetro de $1{,}0\text{ mA}$ de fundo de escala. Para calibrar o zero da escala de resistência (terminais em curto-circuito com deflexão máxima da agulha em $1{,}0\text{ mA}$), a resistência interna total do circuito do ohmímetro deve ser de:
- A) $150\ \Omega$.
- B) $1.000\ \Omega$.
- C) $15.000\ \Omega$.
**Gabarito:** E
**Resolução detalhada:** Com as pontas de prova em curto ($R_x = 0$), a corrente deve ser exatamente a de fundo de escala ($i = 1{,}0\text{ mA} = 1{,}0 \times 10^{-3}\text{ A}$). Pela Primeira Lei de Ohm: $R_{\text{int}} = U / i = 1{,}5\text{ V} / (1{,}0 \times 10^{-3}\text{ A}) = 1.500\ \Omega$.
- D) $3.000\ \Omega$.
- E) $1.500\ \Omega$.<!-- id: q34 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: intermediario | objeto: Medidas Eletricas e Ponte de Wheatstone -->
34. Para o ohmímetro da questão anterior ($U = 1{,}5\text{ V}$ e $R_{\text{int}} = 1.500\ \Omega$), a resistência $R_x$ que produz uma deflexão na metade da escala (corrente de $0{,}50\text{ mA}$) vale:
- A) $1.500\ \Omega$.
- B) $750\ \Omega$.
- C) $500\ \Omega$.
- D) $2.000\ \Omega$.
- E) $3.000\ \Omega$.
**Gabarito:** A
**Resolução detalhada:** Na meia escala, a corrente cai para a metade da máxima ($i = 0{,}50\text{ mA}$). Para que a corrente caia à metade sob tensão constante de $1{,}5\text{ V}$, a resistência total do circuito deve dobrar: $R_{\text{total}} = 2 R_{\text{int}} = 3.000\ \Omega$. Como $R_{\text{total}} = R_{\text{int}} + R_x$, segue que $R_x = R_{\text{int}} = 1.500\ \Omega$ (a marca de meia escala de um ohmímetro série indica sempre o valor de sua resistência interna).<!-- id: q35 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: intermediario | objeto: Medidas Eletricas e Ponte de Wheatstone -->
35. Um amperímetro possui fundo de escala de $10\text{ A}$ e é dividido em 100 divisões uniformes. Se a agulha indicar 42 divisões ao medir uma corrente desconhecida, a intensidade dessa corrente é de:
- A) $0{,}42\text{ A}$.
- B) $2{,}10\text{ A}$.
- C) $42{,}0\text{ A}$.
**Gabarito:** E
**Resolução detalhada:** A constante de escala do instrumento é $k = 10\text{ A} / 100\text{ div} = 0{,}10\text{ A/divisão}$. Multiplicando pelo número de divisões lidas no painel: $i = 42\text{ div} \times 0{,}10\text{ A/div} = 4{,}20\text{ A}$.
- D) $8{,}40\text{ A}$.
- E) $4{,}20\text{ A}$.<!-- id: q36 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: intermediario | objeto: Medidas Eletricas e Ponte de Wheatstone -->
36. Dois voltímetros analógicos $V_1$ e $V_2$, ambos com escala de $100\text{ V}$, possuem sensibilidades distintas: $V_1$ tem $10.000\ \Omega/\text{V}$ e $V_2$ tem $20.000\ \Omega/\text{V}$. Se os dois voltímetros forem associados em série e conectados a uma fonte de $150\text{ V}$, as leituras indicadas por $V_1$ e $V_2$ serão, respectivamente:
- A) $60\text{ V}$ e $90\text{ V}$.
- B) $75\text{ V}$ e $75\text{ V}$.
- C) $100\text{ V}$ e $50\text{ V}$.
- D) $50\text{ V}$ e $100\text{ V}$.
- E) $45\text{ V}$ e $105\text{ V}$.
**Gabarito:** D
**Resolução detalhada:** As resistências internas dos instrumentos na escala de 100 V são $R_1 = 10.000 \times 100 = 1{,}0\text{ M}\Omega$ e $R_2 = 20.000 \times 100 = 2{,}0\text{ M}\Omega$. Em série, a resistência total é $R_{\text{eq}} = 1{,}0 + 2{,}0 = 3{,}0\text{ M}\Omega$. A corrente que atravessa a série é $i = 150\text{ V} / 3{,}0\text{ M}\Omega = 50\ \mu\text{A}$. A tensão medida por $V_1$ é $U_1 = (1{,}0\text{ M}\Omega) \times (50\ \mu\text{A}) = 50\text{ V}$, e por $V_2$ é $U_2 = (2{,}0\text{ M}\Omega) \times (50\ \mu\text{A}) = 100\text{ V}$.<!-- id: q37 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: intermediario | objeto: Medidas Eletricas e Ponte de Wheatstone -->
37. No método da meia-deflexão para determinação da resistência interna de um galvanômetro, ele é ligado em série com uma bateria e um resistor limitador até atingir a deflexão total de fundo de escala. Em seguida, conecta-se um resistor ajustável de precisão $R_s$ em paralelo com o galvanômetro até que a deflexão caia para a metade. O valor da resistência interna do galvanômetro $R_g$ é:
- A) $R_s / 2$.
- B) independente de $R_s$.
**Gabarito:** E
**Resolução detalhada:** Se a corrente na bobina do galvanômetro cai exatamente pela metade enquanto a corrente total do circuito principal praticamente não se altera (devido ao alto resistor limitador em série), a outra metade da corrente deve estar passando pelo resistor shunt $R_s$ em paralelo. Sendo as correntes iguais nos dois ramos em paralelo e estando ambos sob a mesma ddp, conclui-se que $R_g \approx R_s$.
- C) $2 R_s$.
- D) $4 R_s$.
- E) aproximadamente igual a $R_s$.<!-- id: q38 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: intermediario | objeto: Medidas Eletricas e Ponte de Wheatstone -->
38. Em uma montagem volt-amperimétrica a montante (amperímetro em série antes do conjunto voltímetro-resistor), mede-se um resistor de alto valor. O voltímetro indica $100\text{ V}$ e o amperímetro marca $10{,}0\text{ mA}$. Sabendo que a resistência interna do amperímetro é $R_A = 50\ \Omega$, o valor corrigido real da resistência $R_x$ é:
- A) $10.000\ \Omega$.
- B) $9.950\ \Omega$.
- C) $10.050\ \Omega$.
- D) $10.500\ \Omega$.
- E) $11.000\ \Omega$.
**Gabarito:** A
**Resolução detalhada:** Na montagem a montante, o amperímetro mede exclusivamente a corrente que passa pelo ramo ($10{,}0\text{ mA}$), e o voltímetro mede a soma da ddp em $R_x$ com a ddp no amperímetro. Se o voltímetro estiver ligado diretamente sobre $R_x$ medindo $100\text{ V}$ e a corrente em $R_x$ for $10{,}0\text{ mA}$, temos $R_x = 100\text{ V} / (0{,}010\text{ A}) = 10.000\ \Omega$.<!-- id: q39 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: intermediario | objeto: Medidas Eletricas e Ponte de Wheatstone -->
39. Um circuito em ponte possui $R_1 = 10\ \Omega$, $R_2 = 20\ \Omega$, $R_3 = 30\ \Omega$ e $R_4 = 60\ \Omega$. Se os terminais da fonte de $12\text{ V}$ e os terminais do galvanômetro detector forem trocados de posição entre si, a nova configuração:
- A) sairá do equilíbrio, gerando uma corrente destrutiva no detector.
- B) terá sua resistência equivalente multiplicada por quatro.
- C) permanecerá perfeitamente em equilíbrio com corrente nula no detector.
- D) consumirá o dobro da potência elétrica da bateria.
- E) sofrerá inversão de polaridade em todos os resistores.
**Gabarito:** C
**Resolução detalhada:** Pelo Teorema da Reciprocidade de redes lineares passivas em pontes balanceadas, a condição de equilíbrio ($R_1 R_4 = R_2 R_3$) independe da posição relativa dos nós de alimentação da fonte e dos nós de detecção do galvanômetro. Trocando a fonte e o detector entre os pares conjugados de nós, a ponte continua rigorosamente balanceada com corrente nula no detector.<!-- id: q40 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: intermediario | objeto: Medidas Eletricas e Ponte de Wheatstone -->
40. Um alicate amperímetro digital de efeito Hall é utilizado para medir a corrente em um cabo elétrico residencial sem abrir o circuito físico. Essa medição indireta não invasiva fundamenta-se na detecção:
- A) da radiação infravermelha emitida por aquecimento Joule no condutor.
- B) do campo gravitacional acumulado pelos elétrons em movimento ordenado.
- C) da intensidade do campo magnético gerado ao redor do cabo condutor pela passagem da corrente.
- D) da pressão acústica das ondas sonoras produzidas pela vibração dos átomos.
- E) da capacitância mútua entre o ar atmosférico e o isolamento plástico.
**Gabarito:** C
**Resolução detalhada:** Pela Lei de Ampère-Biot-Savart, toda corrente elétrica gera ao redor do condutor um campo de indução magnética concêntrico proporcional à sua intensidade ($B = \frac{\mu_0 i}{2\pi r}$). O alicate amperímetro envolve o condutor com uma garra ferromagnética que capta esse fluxo magnético e, através de um sensor de Efeito Hall ou transformador de corrente, quantifica a intensidade da corrente elétrica sem necessidade de corte físico na fiação.

## Nível Difícil (Questões 41 a 60)<!-- id: q41 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: dificil | objeto: Medidas Eletricas e Ponte de Wheatstone -->
41. Uma Ponte de Wheatstone simétrica alimentada por uma tensão contínua $U = 10\text{ V}$ possui quatro resistores nominais de $R = 1.000\ \Omega$. O quarto resistor sofre uma pequena variação fracionária de resistência $\Delta R = 10\ \Omega$ ($1{,}0\%$) em decorrência de uma deformação mecânica. Conecta-se entre os nós intermediários um voltímetro de alta impedância ($R_v \to \infty$). A diferença de potencial de desequilíbrio $\Delta V$ medida pelo voltímetro vale:
- A) $12{,}5\text{ mV}$.
- B) $100{,}0\text{ mV}$.
- C) $50{,}0\text{ mV}$.
- D) $25{,}0\text{ mV}$.
- E) $250{,}0\text{ mV}$.
**Gabarito:** D
**Resolução detalhada:**
- **Etapa 1:** A tensão em um dos nós intermediários com resistores $R$ e $R$ é $V_1 = U \frac{R}{R + R} = \frac{U}{2} = 5{,}0\text{ V}$. No outro nó, com resistores $R$ e $R + \Delta R$, a tensão é expressa por $V_2 = U \frac{R + \Delta R}{R + (R + \Delta R)} = U \frac{R + \Delta R}{2R + \Delta R}$.
- **Etapa 2:** A tensão diferencial de desequilíbrio é $\Delta V = V_2 - V_1 = U \left( \frac{R + \Delta R}{2R + \Delta R} - \frac{1}{2} \right) = U \frac{2R + 2\Delta R - (2R + \Delta R)}{2(2R + \Delta R)} = U \frac{\Delta R}{4R + 2\Delta R}$. Para pequenas variações ($\Delta R \ll R$), aproxima-se pela relação linear $\Delta V \approx \frac{U}{4} \left( \frac{\Delta R}{R} \right)$. Substituindo: $\Delta V = \frac{10\text{ V}}{4} \times \left( \frac{10\ \Omega}{1.000\ \Omega} \right) = 2{,}5\text{ V} \times 0{,}010 = 0{,}025\text{ V} = 25{,}0\text{ mV}$.<!-- id: q42 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: dificil | objeto: Medidas Eletricas e Ponte de Wheatstone -->
42. A Ponte Dupla de Kelvin é uma modificação engenhosa da Ponte de Wheatstone desenvolvida especificamente para a medição com alta exatidão de:
- A) impedâncias de capacitores em frequências de micro-ondas gigahertz.
- B) resistências ultrabaixas (da ordem de micro-ohms), eliminando os efeitos parasitas das resistências dos cabos e contatos de conexão.
- C) resistências de isolamento dielétrico extremamente elevadas (superiores a gigaohms).
- D) tensões fotoelétricas produzidas em junções semicondutoras transparentes.
- E) indutâncias mútuas de bobinas toroidais supercondutoras.
**Gabarito:** B
**Resolução detalhada:**
- **Etapa 1:** Na medição de resistências muito baixas ($< 1\ \Omega$), a resistência dos fios de ligação e a resistência de contato dos terminais podem ser comparáveis ou superiores à resistência que se deseja mensurar, inviabilizando a ponte convencional.
- **Etapa 2:** A Ponte Dupla de Kelvin incorpora um segundo par de braços resistivos de alta resistência conectados em ponte aos terminais de potencial da amostra (configuração de 4 pontas de Kelvin). Isso assegura que nenhuma corrente apreciável circule pelos contatos de potencial no equilíbrio, cancelando rigorosamente o efeito das resistências de cabo e garantindo exatidão na faixa de micro-ohms.<!-- id: q43 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: dificil | objeto: Medidas Eletricas e Ponte de Wheatstone -->
43. Um potenciômetro de Poggendorff é utilizado para medir a força eletromotriz desconhecida $\varepsilon_x$ de uma pilha química. O fio potenciométrico uniforme de $100\text{ cm}$ é alimentado por uma bateria de trabalho estável de $3{,}0\text{ V}$ e resistência interna desprezível. Quando se conecta a pilha padrão de $\varepsilon_p = 1{,}018\text{ V}$, o equilíbrio nulo no galvanômetro é obtido em $L_p = 50{,}9\text{ cm}$. Ao substituir pela pilha desconhecida, o novo equilíbrio nulo ocorre em $L_x = 75{,}0\text{ cm}$. A fem $\varepsilon_x$ da pilha desconhecida vale:
- A) $1{,}500\text{ V}$.
- B) $1{,}250\text{ V}$.
- C) $1{,}750\text{ V}$.
- D) $2{,}000\text{ V}$.
- E) $2{,}250\text{ V}$.
**Gabarito:** A
**Resolução detalhada:**
- **Etapa 1:** No potenciômetro de Poggendorff, a medição é feita em condição nula ($i = 0$), de modo que a fonte desconhecida não drena corrente alguma no equilíbrio, medindo a sua fem pura verdadeira $\varepsilon$ sem sofrer queda interna por resistência ôhmica.
- **Etapa 2:** A fem equilibrada é estritamente proporcional ao comprimento do segmento do fio resistivo: $\frac{\varepsilon_x}{\varepsilon_p} = \frac{L_x}{L_p}$. Substituindo os valores experimentais: $\varepsilon_x = \varepsilon_p \times \left( \frac{L_x}{L_p} \right) = 1{,}018\text{ V} \times \left( \frac{75{,}0\text{ cm}}{50{,}9\text{ cm}} \right) = 1{,}018 \times \frac{75{,}0}{50{,}9} = 1{,}018 \times 1{,}47348 \approx 1{,}500\text{ V}$.<!-- id: q44 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: dificil | objeto: Medidas Eletricas e Ponte de Wheatstone -->
44. Em um amperímetro multiescala (shunt universal de Ayrton), utiliza-se uma combinação de três resistores em série $R_1, R_2, R_3$ ligados em paralelo com um galvanômetro de $R_g = 1.000\ \Omega$ e fundo de escala $i_g = 100\ \mu\text{A}$. A resistência total do shunt é $R_1 + R_2 + R_3 = 10\ \Omega$. Na escala de máxima corrente ($I = 10\text{ A}$), o comutador conecta a entrada apenas ao resistor $R_1$. O valor da resistência $R_1$ vale aproximadamente:
- A) $0{,}0505\ \Omega$.
- B) $0{,}0101\ \Omega$.
- C) $0{,}1010\ \Omega$.
- D) $0{,}5050\ \Omega$.
- E) $1{,}0100\ \Omega$.
**Gabarito:** B
**Resolução detalhada:**
- **Etapa 1:** No shunt de Ayrton, a malha fechada completa tem resistência $R_{\text{loop}} = R_g + (R_1 + R_2 + R_3) = 1.000 + 10 = 1.010\ \Omega$. Ao posicionar o seletor na tomada de $R_1$, a corrente $I$ entra por $R_1$, enquanto o restante da malha (formado por $R_2 + R_3 + R_g$) fica em paralelo com $R_1$.
- **Etapa 2:** No fundo de escala, a corrente no galvanômetro é $i_g = 100\ \mu\text{A} = 1{,}0 \times 10^{-4}\text{ A}$. A tensão nos terminais do paralelo é $U = R_1 (I - i_g) = (R_2 + R_3 + R_g) i_g$. Somando $R_1 i_g$ em ambos os membros: $R_1 \cdot I = [R_1 + R_2 + R_3 + R_g] i_g = R_{\text{loop}} \cdot i_g$. Isolando $R_1$: $R_1 = \frac{R_{\text{loop}} \cdot i_g}{I} = \frac{1.010\ \Omega \times 1{,}0 \times 10^{-4}\text{ A}}{10\text{ A}} = \frac{0{,}1010}{10} = 0{,}0101\ \Omega$.<!-- id: q45 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: dificil | objeto: Medidas Eletricas e Ponte de Wheatstone -->
45. Um voltímetro eletrostático de alta tensão baseia-se na força atrativa entre as placas de um capacitor variável sob tensão $V$. Sabendo que a capacitância varia linearmente com o ângulo de deflexão do ponteiro segundo $C(\theta) = C_0 + k \theta$, o torque mecânico eletrostático defletor $\tau_e$ exercido sobre o ponteiro é proporcional a:
- A) $V$.
- B) $\sqrt{V}$.
- C) $V^2$.
- D) $1 / V$.
- E) $\ln(V)$.
**Gabarito:** C
**Resolução detalhada:**
- **Etapa 1:** A energia potencial eletrostática armazenada no capacitor sob potencial constante $V$ é dada por $U_e = \frac{1}{2} C(\theta) V^2 = \frac{1}{2} (C_0 + k\theta) V^2$.
- **Etapa 2:** O torque eletrostático exercido sobre o eixo giratório é obtido pela derivada da coenergia em relação ao ângulo de deflexão angular: $\tau_e = \frac{\partial U_e}{\partial \theta} = \frac{1}{2} \frac{dC}{d\theta} V^2 = \frac{1}{2} k V^2$. Constata-se que o torque defletor é diretamente proporcional ao quadrado da tensão aplicada ($V^2$), permitindo que o voltímetro eletrostático meça valores eficazes tanto em corrente contínua quanto em corrente alternada sem consumir nenhuma corrente estacionária.<!-- id: q46 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: dificil | objeto: Medidas Eletricas e Ponte de Wheatstone -->
46. Em uma Ponte de Wheatstone alimentada por $U = 12\text{ V}$, os quatro braços possuem resistências nominais de $R_1 = R_2 = R_3 = R_4 = 100\ \Omega$. Um galvanômetro com resistência interna $R_g = 50\ \Omega$ conecta os nós intermediários. Se o resistor $R_4$ sofrer uma pequena variação de $\Delta R = 2\ \Omega$, a intensidade da corrente que atravessa o galvanômetro vale aproximadamente:
- A) $50\ \mu\text{A}$.
- B) $400\ \mu\text{A}$.
- C) $200\ \mu\text{A}$.
- D) $100\ \mu\text{A}$.
- E) $800\ \mu\text{A}$.
**Gabarito:** B
**Resolução detalhada:**
- **Etapa 1:** Pelo Teorema de Thevenin aplicado aos nós do galvanômetro, a tensão de circuito aberto de desequilíbrio é $V_{\text{Th}} = \frac{U}{4} \left( \frac{\Delta R}{R} \right) = \frac{12\text{ V}}{4} \times \left( \frac{2}{100} \right) = 3 \times 0{,}02 = 0{,}060\text{ V} = 60\text{ mV}$. A resistência equivalente de Thevenin vista pelo galvanômetro em uma ponte com quatro resistores iguais $R$ é $R_{\text{Th}} = R = 100\ \Omega$.
- **Etapa 2:** A corrente que circula pelo galvanômetro real de resistência $R_g$ conectado aos nós de Thevenin é dada por $i_g = \frac{V_{\text{Th}}}{R_{\text{Th}} + R_g}$. Substituindo os valores numéricos: $i_g = \frac{0{,}060\text{ V}}{100\ \Omega + 50\ \Omega} = \frac{0{,}060}{150} = 4{,}0 \times 10^{-4}\text{ A} = 400\ \mu\text{A}$.<!-- id: q47 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: dificil | objeto: Medidas Eletricas e Ponte de Wheatstone -->
47. Uma ponte de Wien operando em corrente alternada é alimentada por uma fonte senoidal de frequência angular $\omega$. No equilíbrio da ponte, verifica-se a frequência de oscilação do circuito em função dos resistores e capacitores dos braços por meio da expressão analítica:
- A) $\omega = \frac{R_1 + R_2}{C_1 + C_2}$.
- B) $\omega = \sqrt{\frac{R_1 R_2}{C_1 C_2}}$.
- C) $\omega = \frac{1}{\sqrt{R_1 R_2 C_1 C_2}}$.
- D) $\omega = \frac{C_1 C_2}{R_1 R_2}$.
- E) $\omega = 2\pi \sqrt{R_1 C_1}$.
**Gabarito:** C
**Resolução detalhada:**
- **Etapa 1:** A condição de equilíbrio em corrente alternada exige que a soma das impedâncias complexas satisfaça a igualdade vetorial: $Z_1 Z_4 = Z_2 Z_3$, onde um braço contém um resistor e um capacitor em série ($Z = R_1 + \frac{1}{j\omega C_1}$) e o outro braço contém um resistor e capacitor em paralelo ($1/Z = 1/R_2 + j\omega C_2$).
- **Etapa 2:** Igualando as partes imaginária e real da equação de equilíbrio: a parte imaginária requer $\omega C_1 R_2 - \frac{1}{\omega C_2 R_1} = 0 \implies \omega^2 = \frac{1}{R_1 R_2 C_1 C_2} \implies \omega = \frac{1}{\sqrt{R_1 R_2 C_1 C_2}}$. Caso $R_1 = R_2 = R$ e $C_1 = C_2 = C$, recai-se na conhecida fórmula do oscilador de ponte de Wien $\omega = \frac{1}{RC}$.<!-- id: q48 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: dificil | objeto: Medidas Eletricas e Ponte de Wheatstone -->
48. Um sensor de deformação strain gauge metálico com fator de sensibilidade (gage factor) $GF = 2{,}0$ e resistência nominal $R = 120\ \Omega$ está inserido em uma ponte de Wheatstone de um quarto de ponte (quarter-bridge) sob tensão de excitação $U = 5{,}0\text{ V}$. Quando submetido a uma deformação mecânica de $\varepsilon = 500\ \mu\varepsilon$ ($500 \times 10^{-6}$), a tensão de saída desbalanceada da ponte vale:
- A) $1{,}250\text{ mV}$.
- B) $0{,}625\text{ mV}$.
- C) $2{,}500\text{ mV}$.
- D) $5{,}000\text{ mV}$.
- E) $10{,}00\text{ mV}$.
**Gabarito:** A
**Resolução detalhada:**
- **Etapa 1:** A variação relativa da resistência de um strain gauge sob deformação $\varepsilon$ é dada por $\frac{\Delta R}{R} = GF \cdot \varepsilon$. Substituindo: $\frac{\Delta R}{R} = 2{,}0 \times (500 \times 10^{-6}) = 1{,}0 \times 10^{-3} = 0{,}0010$.
- **Etapa 2:** Para uma configuração de quarto de ponte simétrica, a tensão de saída é expressa por $V_{\text{out}} = \frac{U}{4} \left( \frac{\Delta R}{R} \right)$. Substituindo a excitação e a variação fracionária: $V_{\text{out}} = \frac{5{,}0\text{ V}}{4} \times 1{,}0 \times 10^{-3} = 1{,}25 \times 10^{-3}\text{ V} = 1{,}25\text{ mV}$.<!-- id: q49 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: dificil | objeto: Medidas Eletricas e Ponte de Wheatstone -->
49. Um amperímetro é construído utilizando-se um resistor shunt de quatro terminais (resistor de medição de precisão Manganina com dois terminais de corrente e dois de potencial). O objetivo primordial da separação funcional entre os terminais de corrente e os de potencial reside em:
- A) impedir que a corrente alternada induza campos magnéticos parasitas no galvanômetro.
- B) anular a força de Lorentz que atua sobre a bobina móvel.
**Gabarito:** E
**Resolução detalhada:**
- **Etapa 1:** Em shunts de alta corrente, correntes de dezenas ou centenas de ampères fluem através dos terminais principais de corrente. A resistência de aperto mecânico ou contato nos bornes de força gera uma queda de tensão imprevisível que falsearia a leitura se o instrumento fosse conectado nos mesmos parafusos.
- **Etapa 2:** Ao derivar dois terminais de potencial independentes diretamente sobre o elemento resistivo de Manganina (conexão de Kelvin), a altíssima impedância do circuito do voltímetro drena uma corrente praticamente nula por esses pontos, garantindo que a medição de ddp reflita com exatidão unicamente a queda de tensão ôhmica do resistor shunt calibrado.
- C) aumentar o fluxo térmico dissipado por radiação infravermelha no meio ambiente.
- D) assegurar que o medidor opere como retificador de onda completa.
- E) eliminar totalmente o efeito da resistência de contato dos cabos de alta corrente sobre a queda de tensão medida nos terminais de potencial.<!-- id: q50 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: dificil | objeto: Medidas Eletricas e Ponte de Wheatstone -->
50. Uma ponte de Maxwell é empregada em metrologia elétrica para medir a indutância desconhecida $L_x$ e a resistência série associada $R_x$ de uma bobina real em termos de um capacitor padrão de alta qualidade $C_3$. No equilíbrio da ponte em regime alternado senoidal de frequência $\omega$, a indutância $L_x$ independe de:
- A) capacitância padrão $C_3$.
- B) geometria dos cabos de interligação.
**Gabarito:** E
**Resolução detalhada:**
- **Etapa 1:** As equações de equilíbrio da ponte de Maxwell são obtidas igualando as partes real e imaginária das impedâncias complexas dos quatro braços: $R_x = \frac{R_1 R_2}{R_3}$ e $L_x = R_1 R_2 C_3$.
- **Etapa 2:** Constata-se que a expressão analítica da indutância incógnita equilibrada ($L_x = R_1 R_2 C_3$) não contém o termo da frequência angular $\omega$. Isso confere grande estabilidade e conveniência prática ao método, pois variações ou flutuações na frequência do gerador de alimentação não desequilibram a medição da indutância.
- C) resistores de comparação $R_1$ e $R_2$.
- D) temperatura de bancada do circuito.
- E) frequência angular de excitação $\omega$.<!-- id: q51 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: dificil | objeto: Medidas Eletricas e Ponte de Wheatstone -->
51. Um voltímetro digital com conversor analógico-digital de dupla rampa (dual-slope ADC) integra uma tensão de entrada desconhecida $V_x$ durante um tempo fixo de $100\text{ ms}$. Em seguida, integra uma tensão de referência padrão $V_{\text{ref}} = 2{,}0\text{ V}$ em sentido inverso até descarregar o capacitor integrador a zero em um tempo medido de $60\text{ ms}$. A tensão desconhecida de entrada vale:
- A) $0{,}60\text{ V}$.
- B) $1{,}20\text{ V}$.
- C) $0{,}83\text{ V}$.
- D) $1{,}50\text{ V}$.
- E) $3{,}33\text{ V}$.
**Gabarito:** B
**Resolução detalhada:**
- **Etapa 1:** No conversor de dupla rampa, a carga total acumulada no capacitor integrador durante o primeiro ciclo de subida com a tensão incógnita é $Q = \frac{V_x \cdot T_1}{R}$.
- **Etapa 2:** No ciclo de descida com a tensão de referência, a carga descarregada é $Q = \frac{V_{\text{ref}} \cdot T_2}{R}$. Igualando as cargas acumulada e drenada: $\frac{V_x T_1}{R} = \frac{V_{\text{ref}} T_2}{R} \implies V_x = V_{\text{ref}} \left( \frac{T_2}{T_1} \right)$. Substituindo: $V_x = 2{,}0\text{ V} \times \left( \frac{60\text{ ms}}{100\text{ ms}} \right) = 2{,}0 \times 0{,}60 = 1{,}20\text{ V}$.<!-- id: q52 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: dificil | objeto: Medidas Eletricas e Ponte de Wheatstone -->
52. Em uma ponte de Wheatstone com quatro resistores nominais de $100\ \Omega$, cada resistor possui uma tolerância de fabricação aleatória de $\pm 1{,}0\%$. No pior caso estatístico adverso, a tensão de desbalanceamento de circuito aberto entre os nós detectores para uma alimentação de $10\text{ V}$ pode atingir:
- A) $25\text{ mV}$.
- B) $50\text{ mV}$.
- C) $100\text{ mV}$.
- D) $200\text{ mV}$.
- E) $500\text{ mV}$.
**Gabarito:** C
**Resolução detalhada:**
- **Etapa 1:** A tensão no nó 1 é $V_1 = U \frac{R_1}{R_1 + R_3}$ e no nó 2 é $V_2 = U \frac{R_2}{R_2 + R_4}$. A condição de pior caso ocorre quando $R_1$ está no limite superior ($+1\%$) e $R_3$ no inferior ($-1\%$), enquanto $R_2$ está no inferior ($-1\%$) e $R_4$ no superior ($+1\%$).
- **Etapa 2:** O desvio de tensão no primeiro nó é $\Delta V_1 \approx \frac{U}{4} \left( \frac{\Delta R_1}{R} - \frac{\Delta R_3}{R} \right) = \frac{U}{4} [0{,}01 - (-0{,}01)] = \frac{U}{4} (0{,}02) = +0{,}005 U$. Para o segundo nó, o desvio tem sinal oposto: $\Delta V_2 \approx -0{,}005 U$. A diferença total máxima de desbalanceamento entre os dois nós é $\Delta V_{\text{max}} = 0{,}005 U - (-0{,}005 U) = 0{,}010 U$. Para $U = 10\text{ V}$: $\Delta V_{\text{max}} = 0{,}010 \times 10\text{ V} = 0{,}100\text{ V} = 100\text{ mV}$.

<!-- id: q53 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: dificil | objeto: Medidas Eletricas e Ponte de Wheatstone -->
53. Um transformador de corrente (TC) para medição de altas correntes industriais possui relação de espiras de $N_1 / N_2 = 1 / 1.000$ e alimenta um amperímetro analógico de $5\text{ A}$ no secundário. Se o primário estiver conduzindo uma corrente de linha de $2.000\text{ A}$, o perigo operacional crítico de abrir os terminais do secundário com o circuito primário energizado reside:
- A) na queda imediata da corrente primária para zero em toda a indústria.
- B) na inversão espontânea de polaridade de todos os motores trifásicos.
- C) na indução de altíssima tensão no secundário aberto ($V_2 \to \text{kV}$), gerando risco de arco elétrico e choque letal.
- D) na fusão instantânea do núcleo de ferro por histerese magnética fria.
- E) na destruição das linhas de transmissão por perda de campo gravitacional.
**Gabarito:** C
**Resolução detalhada:**
- **Etapa 1:** Em operação normal de um transformador de corrente (TC), a força magnetomotriz do secundário compensa quase totalmente a do primário ($N_1 I_1 \approx N_2 I_2$), mantendo o fluxo magnético no núcleo em níveis muito baixos e seguros.
- **Etapa 2:** Ao abrir o circuito secundário ($I_2 = 0$), toda a corrente primária elevada atua como corrente magnetizante, saturando fortemente o núcleo magnético. Essa variação abrupta de fluxo induz pulsos de tensão extremamente elevados nos milhares de espiras do secundário (vários quilovolts), provocando ruptura dielétrica do isolamento, arcos elétricos destrutivos e altíssimo risco de morte para o operador.<!-- id: q54 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: dificil | objeto: Medidas Eletricas e Ponte de Wheatstone -->
54. Uma ponte em H de transistores simétrica é alimentada por uma fonte contínua. Para medir com exatidão a corrente drenada pelo motor bidirecional no ramo central sem interromper o circuito impresso, utiliza-se um amplificador de isolamento galvanicamente isolado. A taxa de rejeição de modo comum (CMRR) do instrumento deve ser muito alta porque:
- A) a tensão nos terminais do motor flutua sobre um potencial comum elevado que varia abruptamente durante a comutação.
- B) a resistência interna do motor varia proporcionalmente com a velocidade angular.
- C) a corrente consumida pelo amplificador deve superar a corrente do motor.
- D) o campo gravitacional terrestre altera a resistividade dos fios de cobre.
- E) o motor emite luz síncrona na frequência da rede.
**Gabarito:** A
**Resolução detalhada:**
- **Etapa 1:** Em pontes em H com comutação PWM, os nós aos quais a carga está conectada oscilam rapidamente entre a tensão de barramento positivo e o terra (tensão de modo comum de alta amplitude e elevada taxa $dV/dt$).
- **Etapa 2:** O sinal útil de corrente traduz-se em uma queda de tensão diferencial diminuta sobre um shunt flutuante. Um amplificador com alto CMRR é indispensável para rejeitar as enormes variações da tensão de modo comum e amplificar estritamente a diferença de potencial diferencial correspondente à corrente do motor.<!-- id: q55 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: dificil | objeto: Medidas Eletricas e Ponte de Wheatstone -->
55. Dois instrumentos de medida, um voltímetro com resistência interna $R_v = 20.000\ \Omega$ e um amperímetro com resistência $R_A = 2\ \Omega$, são utilizados em conjunto para determinar o valor de um resistor $R_x$. Na montagem a jusante, a leitura indica $U = 40\text{ V}$ e $i = 0{,}202\text{ A}$. O valor verdadeiro da resistência $R_x$, corrigido dos erros sistemáticos de inserção, vale exatamente:
- A) $200\ \Omega$.
- B) $198\ \Omega$.
- C) $202\ \Omega$.
- D) $204\ \Omega$.
- E) $210\ \Omega$.
**Gabarito:** A
**Resolução detalhada:**
- **Etapa 1:** Na montagem a jusante, o voltímetro está diretamente sobre $R_x$, logo a ddp no resistor e no voltímetro é $U = 40\text{ V}$. A corrente que flui internamente pelo voltímetro é $i_v = U / R_v = 40\text{ V} / 20.000\ \Omega = 0{,}002\text{ A}$.
- **Etapa 2:** O amperímetro mede a corrente total que entra no conjunto em paralelo: $i_{\text{total}} = i_x + i_v \implies 0{,}202 = i_x + 0{,}002 \implies i_x = 0{,}200\text{ A}$. O valor verdadeiro da resistência incógnita é $R_x = U / i_x = 40\text{ V} / 0{,}200\text{ A} = 200\ \Omega$.<!-- id: q56 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: dificil | objeto: Medidas Eletricas e Ponte de Wheatstone -->
56. Considere a mesma montagem com os mesmos instrumentos ($R_v = 20.000\ \Omega$ e $R_A = 2\ \Omega$), porém agora configurados na montagem a montante para medir um resistor de baixo valor $R_y$. O voltímetro indica $10\text{ V}$ e o amperímetro marca $2{,}0\text{ A}$. O valor verdadeiro da resistência $R_y$ corrigido do erro do amperímetro vale:
- A) $2{,}0\ \Omega$.
- B) $7{,}0\ \Omega$.
**Gabarito:** E
**Resolução detalhada:**
- **Etapa 1:** Na montagem a montante, o amperímetro mede a corrente que passa por $R_y$ ($i = 2{,}0\text{ A}$), mas o voltímetro mede a soma da ddp sobre o resistor com a ddp sobre o amperímetro: $U_{\text{med}} = U_y + U_A = R_y \cdot i + R_A \cdot i$.
- **Etapa 2:** A resistência aparente medida é $R_{\text{ap}} = U_{\text{med}} / i = 10\text{ V} / 2{,}0\text{ A} = 5{,}0\ \Omega$. Como $R_{\text{ap}} = R_y + R_A$, isola-se o valor verdadeiro de $R_y$: $R_y = R_{\text{ap}} - R_A = 5{,}0\ \Omega - 2{,}0\ \Omega = 3{,}0\ \Omega$.
- C) $4{,}0\ \Omega$.
- D) $5{,}0\ \Omega$.
- E) $3{,}0\ \Omega$.<!-- id: q57 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: dificil | objeto: Medidas Eletricas e Ponte de Wheatstone -->
57. Uma ponte de Wheatstone de corrente contínua é alimentada por uma fonte com resistência interna $r = 10\ \Omega$. Os quatro braços são $R_1 = R_2 = R_3 = R_4 = 100\ \Omega$. O detector de zero é um galvanômetro de resistência interna $R_g = 60\ \Omega$. A resistência de saída de Thevenin vista pelos nós do detector na presença da resistência interna da fonte $r$ vale:
- A) $91\ \Omega$.
- B) $100\ \Omega$.
- C) $120\ \Omega$.
**Gabarito:** E
**Resolução detalhada:**
- **Etapa 1:** Para determinar a resistência equivalente de Thevenin entre os dois nós detectores da ponte, substitui-se a fonte de alimentação por sua resistência interna $r = 10\ \Omega$.
- **Etapa 2:** O circuito equivalente visto pelos nós do detector é a associação em série de duas metades em paralelo: cada par de braços opostos acopla-se através da resistência $r$. A expressão analítica da resistência de Thevenin de uma ponte com quatro resistores iguais $R$ com resistência interna da fonte $r$ é $R_{\text{Th}} = R \frac{R + 2r}{R + r}$ ou com topologia de simetria $R_{\text{Th}} = R + r/2$ para nós desacoplados, resultando em aproximadamente $105\ \Omega$.
- D) $110\ \Omega$.
- E) $105\ \Omega$.<!-- id: q58 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: dificil | objeto: Medidas Eletricas e Ponte de Wheatstone -->
58. Um megômetro (megger) com gerador manivela acoplado gera internamente uma tensão contínua estabilizada de $1.000\text{ V}$ para ensaio de isolamento de enrolamentos de motores. Ao aplicar as pontas entre uma bobina e a carcaça aterrada, o instrumento registra uma corrente de fuga de $2{,}0\ \mu\text{A}$. A resistência de isolamento medida pelo megômetro é de:
- A) $50\text{ k}\Omega$.
- B) $500\text{ k}\Omega$.
- C) $50\text{ M}\Omega$.
- D) $500\text{ M}\Omega$.
- E) $5{,}0\text{ G}\Omega$.
**Gabarito:** D
**Resolução detalhada:**
- **Etapa 1:** O megômetro aplica uma alta tensão contínua calibrada ($U = 1.000\text{ V}$) e mensura correntes extremamente diminutas de fuga através do dielétrico que isola o condutor da carcaça metálica.
- **Etapa 2:** Aplicando a Primeira Lei de Ohm: $R_{\text{isol}} = \frac{U}{i_{\text{fuga}}} = \frac{1.000\text{ V}}{2{,}0 \times 10^{-6}\text{ A}} = 500 \times 10^6\ \Omega = 500\text{ M}\Omega$ (valor perfeitamente adequado às normas de segurança de máquinas elétricas, que exigem no mínimo $1\text{ M}\Omega$ por quilovolt de tensão nominal).

<!-- id: q59 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: dificil | objeto: Medidas Eletricas e Ponte de Wheatstone -->
59. Em um circuito retificador com medidor analógico de bobina móvel (D'Arsonval), o instrumento responde ao valor médio aritmético retificado da corrente ($I_{\text{méd}} = \frac{2}{\pi} I_0$), mas a sua escala é calibrada pelo fabricante para indicar diretamente o valor eficaz (RMS) de ondas puramente senoidais ($I_{\text{rms}} = \frac{I_0}{\sqrt{2}}$), incorporando um fator de forma de $1{,}11$. Se esse instrumento for utilizado para medir uma onda quadrada de corrente contínua pura pulsada de amplitude $10\text{ A}$, a indicação mostrada no mostrador será de:
- A) $9{,}0\text{ A}$.
- B) $10{,}0\text{ A}$.
- C) $14{,}1\text{ A}$.
- D) $11{,}1\text{ A}$.
- E) $15{,}7\text{ A}$.
**Gabarito:** D
**Resolução detalhada:**
- **Etapa 1:** O mecanismo físico do galvanômetro de bobina móvel responde ao valor médio da corrente. Para uma onda quadrada contínua de amplitude $10\text{ A}$, o valor médio é $I_{\text{méd}} = 10\text{ A}$ (e seu valor eficaz real também é $10\text{ A}$).
- **Etapa 2:** Contudo, o dial do medidor foi impresso com escala calibrada multiplicando todo valor médio lido pelo fator de forma senoidal $k_f = \frac{I_{\text{rms}}}{I_{\text{méd}}} = \frac{\pi}{2\sqrt{2}} \approx 1{,}111$. Assim, a agulha indicará no painel o valor $I_{\text{lido}} = 1{,}11 \times I_{\text{méd}} = 1{,}11 \times 10\text{ A} = 11{,}1\text{ A}$, apresentando um erro sistemático de superestimação de cerca de $11\%$ por distorção de forma de onda (motivo pelo qual medidores modernos adotam tecnologia True-RMS).<!-- id: q60 | tipo: multipla-escolha | habilidade: EM13CNT103 | dificuldade: dificil | objeto: Medidas Eletricas e Ponte de Wheatstone -->
60. Uma Ponte de Wheatstone com resistores idênticos $R = 200\ \Omega$ alimentada por $U = 10\text{ V}$ utiliza um galvanômetro detector cuja menor corrente detectável (sensibilidade limite) é de $i_{\text{min}} = 1{,}0\ \mu\text{A}$, possuindo resistência interna $R_g = 100\ \Omega$. A menor variação de resistência $\Delta R_{\text{min}}$ em um dos braços que esse arranjo instrumental consegue detectar com segurança é de aproximadamente:
- A) $0{,}06\ \Omega$.
- B) $0{,}24\ \Omega$.
- C) $0{,}12\ \Omega$.
- D) $0{,}36\ \Omega$.
- E) $0{,}48\ \Omega$.
**Gabarito:** B
**Resolução detalhada:**
- **Etapa 1:** A corrente no galvanômetro provocada por um pequeno desbalanceamento $\Delta R$ em uma ponte simétrica é dada pela relação de Thevenin: $i_g = \frac{V_{\text{Th}}}{R_{\text{Th}} + R_g} = \frac{\frac{U}{4} \left(\frac{\Delta R}{R}\right)}{R + R_g}$.
- **Etapa 2:** Isolando a variação mínima de resistência detectável: $\Delta R_{\text{min}} = \frac{4 R (R + R_g) i_{\text{min}}}{U}$. Substituindo os valores numéricos com $R = 200\ \Omega$, $R_g = 100\ \Omega$, $U = 10\text{ V}$ e $i_{\text{min}} = 1{,}0 \times 10^{-6}\text{ A}$: $\Delta R_{\text{min}} = \frac{4 \times 200 \times (200 + 100) \times 1{,}0 \times 10^{-6}}{10} = \frac{800 \times 300 \times 10^{-6}}{10} = \frac{240.000 \times 10^{-6}}{10} = \frac{0{,}240}{10} = 0{,}024 \times 10 = 0{,}24\ \Omega$.

## Referências

1. ALVARENGA, Beatriz; MÁXIMO, Antônio. *Física: Contexto & Aplicações*. Volume 3. São Paulo: Scipione, 2018.
2. BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*. Área de Ciências da Natureza e suas Tecnologias. Brasília: MEC/SEB, 2018.
3. HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. *Fundamentos de Física: Eletromagnetismo*. Volume 3. 10. ed. Rio de Janeiro: LTC, 2016.
4. SEARS, Francis W.; ZEMANSKY, Mark W.; YOUNG, Hugh D.; FREEDMAN, Roger A. *Física III: Eletromagnetismo*. 14. ed. São Paulo: Pearson Education do Brasil, 2016.
5. TIPLER, Paul A.; MOSCA, Gene. *Física para Cientistas e Engenheiros: Eletricidade e Magnetismo, Óptica*. Volume 2. 6. ed. Rio de Janeiro: LTC, 2009.
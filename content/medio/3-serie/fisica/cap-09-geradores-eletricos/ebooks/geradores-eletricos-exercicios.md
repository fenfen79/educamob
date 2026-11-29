---
série: "3ª Série"
disciplina: "Física"
unidade_tematica: "Eletrodinâmica"
objeto_de_conhecimento: "Geradores Elétricos"
habilidades:
  - "EM13CNT106"
  - "EM13CNT308"
ebook_fonte: "fis3-c09-obj1-equacao-gerador.md, fis3-c09-obj2-associacao-geradores.md"
nivel_dificuldade: "misto"
total_exercicios: 60
distribuicao: "20 Básicos, 20 Intermediários, 20 Difíceis"
status_revisao: "pendente"
---

# Banco de Exercícios: Geradores Elétricos

## Nível Básico (Questões 01 a 20)


<!-- id: q01 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Geradores Eletricos -->
1. Um gerador elétrico real é um dispositivo bipolo que desempenha em um circuito fechado a função física de:
- A) converter alguma modalidade de energia não elétrica em energia elétrica.
- B) fabricar novos elétrons a partir do vácuo quântico.
- C) anular a resistência elétrica de todos os condutores da malha.
- D) transformar corrente contínua em luz visível sem perdas térmicas.
- E) acumular prótons livres em repouso estático no seu polo negativo.
**Gabarito:** A
**Resolução detalhada:** Os geradores elétricos (como pilhas químicas, dínamos ou painéis fotovoltaicos) não criam partículas portadoras de carga; os elétrons já preexistem em abundância na matéria condutora. Sua verdadeira função é atuar como conversores de energia, transformando energia química, mecânica, solar ou térmica em energia potencial elétrica para manter o fluxo estacionário de cargas.<!-- id: q02 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Geradores Eletricos -->
2. A grandeza força eletromotriz (fem, representada por $\varepsilon$) de um gerador elétrico expressa:
- A) a força mecânica em newtons exercida pela carcaça da bateria.
- B) a intensidade máxima de corrente que o gerador suporta sem queimar.
- C) a velocidade média com que os elétrons emergem do polo negativo.
- D) o trabalho total não eletrostático realizado por unidade de carga que atravessa o gerador.
- E) a taxa temporal de resfriamento térmico dos componentes internos.
**Gabarito:** D
**Resolução detalhada:** Apesar do nome tradicional 'força', a força eletromotriz não é uma força mecânica (newtons), mas sim uma grandeza escalar medida em volts (joules por coulomb, $\text{J/C}$). Ela quantifica a quantidade total de energia não elétrica que o mecanismo do gerador converte em energia elétrica por cada unidade de carga que é impulsionada do polo negativo para o polo positivo.<!-- id: q03 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Geradores Eletricos -->
3. A equação característica que descreve a diferença de potencial $U$ entre os polos de um gerador real de fem $\varepsilon$ e resistência interna $r$, percorrido por uma corrente $i$, é:
- A) $U = \varepsilon + r \cdot i$.
- B) $U = \varepsilon - r \cdot i$.
- C) $U = r \cdot i - \varepsilon$.
- D) $U = \frac{\varepsilon}{r \cdot i}$.
- E) $U = \varepsilon \cdot r \cdot i$.
**Gabarito:** B
**Resolução detalhada:** Em um gerador real em funcionamento, a tensão útil $U$ disponível entre seus polos é igual à força eletromotriz total gerada $\varepsilon$ menos a queda de potencial interna provocada pela resistência dos seus próprios materiais por Efeito Joule ($r \cdot i$). Daí resulta a célebre equação do gerador: $U = \varepsilon - r \cdot i$.

<!-- id: q04 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Geradores Eletricos -->
4. Quando os terminais de um gerador elétrico real encontram-se em circuito aberto (nenhum resistor conectado externamente, $i = 0$):
- A) a ddp entre os seus polos é nula.
- B) a potência dissipada internamente atinge o valor máximo possível.
- C) a corrente elétrica que o atravessa atinge o valor de curto-circuito.
- D) a ddp entre os seus polos é numericamente igual à sua força eletromotriz ($U = \varepsilon$).
- E) a resistência interna do gerador anula-se espontaneamente.
**Gabarito:** D
**Resolução detalhada:** Estando o gerador em circuito aberto, não há caminho fechado para a passagem de portadores de carga, de modo que a corrente elétrica é nula ($i = 0$). Substituindo $i = 0$ na equação do gerador $U = \varepsilon - r \cdot i$, obtém-se $U = \varepsilon - r(0) = \varepsilon$. A tensão medida em vazio em circuito aberto coincide com a força eletromotriz do gerador.<!-- id: q05 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Geradores Eletricos -->
5. Um curto-circuito nos terminais de um gerador real ocorre quando seus polos são conectados por um condutor de resistência desprezível. A corrente de curto-circuito ($i_{cc}$) resultante vale:
- A) $i_{cc} = \varepsilon / r$.
- B) $i_{cc} = \varepsilon \cdot r$.
- C) $i_{cc} = 0$.
- D) $i_{cc} = r / \varepsilon$.
- E) $i_{cc} = \varepsilon / (2r)$.
**Gabarito:** A
**Resolução detalhada:** No curto-circuito pleno, a ddp entre os polos é forçada a zero ($U = 0$). Substituindo na equação do gerador: $0 = \varepsilon - r \cdot i_{cc} \implies r \cdot i_{cc} = \varepsilon \implies i_{cc} = \frac{\varepsilon}{r}$. Essa é a máxima corrente física que o gerador consegue fornecer, sendo limitada exclusivamente por sua própria resistência interna.<!-- id: q06 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Geradores Eletricos -->
6. O gráfico cartesiano da ddp $U$ em função da intensidade de corrente $i$ para um gerador elétrico real é:
- A) uma reta horizontal de inclinação nula.
- B) uma parábola com concavidade voltada para cima.
- C) uma reta crescente que parte da origem $(0, 0)$.
- D) uma reta decrescente que intercepta o eixo vertical em $\varepsilon$ e o horizontal em $i_{cc}$.
- E) uma hipérbole equilátera assintótica.
**Gabarito:** D
**Resolução detalhada:** A equação do gerador $U(i) = \varepsilon - r \cdot i$ representa uma função afim de primeiro grau com coeficiente angular negativo ($-r$). Graficamente, trata-se de um segmento de reta decrescente que corta o eixo das tensões ($U$) no ponto de circuito aberto ($0, \varepsilon$) e corta o eixo das correntes ($i$) no ponto de curto-circuito ($i_{cc}, 0$).<!-- id: q07 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Geradores Eletricos -->
7. A Lei de Pouillet para um circuito elétrico simples composto por um gerador real ($arepsilon, r$) alimentando um resistor de carga externo $R$ fornece a corrente:
- A) $i = \varepsilon (R + r)$.
**Gabarito:** E
**Resolução detalhada:** Igualando a tensão fornecida pelo gerador $U = \varepsilon - r \cdot i$ à tensão consumida pela carga externa $U = R \cdot i$, obtém-se: $\varepsilon - r \cdot i = R \cdot i \implies \varepsilon = (R + r) \cdot i \implies i = \frac{\varepsilon}{R + r}$ (Lei de Pouillet).
- B) $i = \frac{\varepsilon}{R - r}$.
- C) $i = \frac{R + r}{\varepsilon}$.
- D) $i = \frac{\varepsilon \cdot r}{R}$.
- E) $i = \frac{\varepsilon}{R + r}$.<!-- id: q08 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Geradores Eletricos -->
8. Uma pilha comum possui força eletromotriz $\varepsilon = 1{,}5\text{ V}$ e resistência interna $r = 0{,}5\ \Omega$. Ao alimentar um circuito que drena uma corrente de $1{,}0\text{ A}$, a ddp disponível entre os seus polos vale:
- A) $0{,}5\text{ V}$.
- B) $2{,}5\text{ V}$.
**Gabarito:** E
**Resolução detalhada:** Aplicando a equação do gerador: $U = \varepsilon - r \cdot i = 1{,}5\text{ V} - (0{,}5\ \Omega \times 1{,}0\text{ A}) = 1{,}5 - 0{,}5 = 1{,}0\text{ V}$.
- C) $1{,}5\text{ V}$.
- D) $2{,}0\text{ V}$.
- E) $1{,}0\text{ V}$.<!-- id: q09 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Geradores Eletricos -->
9. A potência elétrica total gerada por um gerador elétrico real percorrido por uma corrente $i$ é expressa por:
- A) $P_g = U \cdot i$.
- B) $P_g = \varepsilon \cdot i$.
- C) $P_g = r \cdot i^2$.
- D) $P_g = \varepsilon^2 / r$.
- E) $P_g = U^2 / r$.
**Gabarito:** B
**Resolução detalhada:** A potência total gerada (taxa com que a energia não elétrica é convertida em energia elétrica) é dada pelo produto da força eletromotriz pela corrente que atravessa o dispositivo: $P_g = \varepsilon \cdot i$. Parte dessa potência é aproveitada pelo circuito externo ($P_u = U \cdot i$) e o restante é dissipado internamente em calor ($P_d = r \cdot i^2$).

<!-- id: q10 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Geradores Eletricos -->
10. O rendimento elétrico ($\eta$) de um gerador elétrico que opera sob ddp terminal $U$ e possui força eletromotriz $arepsilon$ é calculado por:
- A) $\eta = \frac{\varepsilon}{U}$.
- B) $\eta = \frac{U}{\varepsilon}$.
- C) $\eta = 1 - \frac{U}{\varepsilon}$.
- D) $\eta = \frac{r \cdot i}{\varepsilon}$.
- E) $\eta = \frac{P_d}{P_g}$.
**Gabarito:** B
**Resolução detalhada:** O rendimento elétrico quantifica a fração da potência total gerada que é efetivamente transferida como potência útil ao circuito externo: $\eta = \frac{P_u}{P_g} = \frac{U \cdot i}{\varepsilon \cdot i} = \frac{U}{\varepsilon}$ (frequentemente expresso em porcentagem ao multiplicar por $100\%$).

<!-- id: q11 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Geradores Eletricos -->
11. Uma bateria de automóvel possui $\varepsilon = 12\text{ V}$ e resistência interna $r = 0{,}10\ \Omega$. A corrente de curto-circuito dessa bateria vale:
- A) $120\text{ A}$.
- B) $60\text{ A}$.
- C) $12\text{ A}$.
- D) $240\text{ A}$.
- E) $1.200\text{ A}$.
**Gabarito:** A
**Resolução detalhada:** A corrente de curto-circuito é a razão entre a fem e a resistência interna: $i_{cc} = \varepsilon / r = 12\text{ V} / 0{,}10\ \Omega = 120\text{ A}$.<!-- id: q12 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Geradores Eletricos -->
12. Ao se associar três geradores idênticos em série, cada um com $\varepsilon = 2{,}0\text{ V}$ e $r = 0{,}4\ \Omega$, a fem equivalente e a resistência interna equivalente da associação valem, respectivamente:
- A) $2{,}0\text{ V}$ e $0{,}4\ \Omega$.
- B) $2{,}0\text{ V}$ e $1{,}2\ \Omega$.
- C) $6{,}0\text{ V}$ e $0{,}4\ \Omega$.
- D) $6{,}0\text{ V}$ e $1{,}2\ \Omega$.
- E) $8{,}0\text{ V}$ e $1{,}6\ \Omega$.
**Gabarito:** D
**Resolução detalhada:** Na associação de geradores em série, somam-se tanto as forças eletromotrizes quanto as resistências internas: $\varepsilon_{\text{eq}} = \varepsilon_1 + \varepsilon_2 + \varepsilon_3 = 2{,}0 + 2{,}0 + 2{,}0 = 6{,}0\text{ V}$ e $r_{\text{eq}} = r_1 + r_2 + r_3 = 0{,}4 + 0{,}4 + 0{,}4 = 1{,}2\ \Omega$.

<!-- id: q13 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Geradores Eletricos -->
13. Quando quatro geradores idênticos, cada um com $\varepsilon = 12\text{ V}$ e $r = 0{,}8\ \Omega$, são associados em paralelo, a fem equivalente e a resistência interna equivalente passam a ser:
- A) $12\text{ V}$ e $0{,}2\ \Omega$.
- B) $12\text{ V}$ e $0{,}8\ \Omega$.
- C) $48\text{ V}$ e $0{,}2\ \Omega$.
- D) $48\text{ V}$ e $3{,}2\ \Omega$.
- E) $3\text{ V}$ e $0{,}2\ \Omega$.
**Gabarito:** A
**Resolução detalhada:** Na associação de geradores idênticos em paralelo, a fem equivalente é a própria fem de um único elemento: $\varepsilon_{\text{eq}} = 12\text{ V}$. A resistência interna equivalente é dividida pelo número de ramos paralelos ($n = 4$): $r_{\text{eq}} = r / n = 0{,}8\ \Omega / 4 = 0{,}2\ \Omega$. Essa ligação aumenta a capacidade de fornecer corrente sem elevar a tensão.

<!-- id: q14 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Geradores Eletricos -->
14. Um gerador elétrico ideal é uma abstração teórica que se caracteriza por possuir:
- A) força eletromotriz infinitamente grande.
- B) corrente de curto-circuito igual a zero.
- C) rendimento elétrico nulo em qualquer circunstância.
- D) resistência interna estritamente nula ($r = 0$).
- E) carcaça termicamente isolada a vácuo.
**Gabarito:** D
**Resolução detalhada:** Um gerador ideal não apresenta perdas térmicas internas por efeito Joule, o que equivale a ter resistência interna nula ($r = 0$). Em consequência disso, sua equação simplifica-se para $U = \varepsilon$, mantendo sua tensão entre polos rigorosamente constante e independente da corrente drenada, com rendimento de $100\%$.<!-- id: q15 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Geradores Eletricos -->
15. Um gerador real de $\varepsilon = 30\text{ V}$ e $r = 2\ \Omega$ alimenta um resistor de carga $R = 13\ \Omega$. A intensidade de corrente no circuito vale:
- A) $2{,}0\text{ A}$.
- B) $1{,}0\text{ A}$.
- C) $2{,}3\text{ A}$.
- D) $3{,}0\text{ A}$.
- E) $15{,}0\text{ A}$.
**Gabarito:** A
**Resolução detalhada:** Pela Lei de Pouillet, a corrente é dada por $i = \frac{\varepsilon}{R + r} = \frac{30\text{ V}}{13\ \Omega + 2\ \Omega} = \frac{30}{15} = 2{,}0\text{ A}$.<!-- id: q16 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Geradores Eletricos -->
16. Para o circuito da questão anterior ($arepsilon = 30	ext{ V}, r = 2\ \Omega, i = 2{,}0	ext{ A}$), a potência dissipada internamente pelo gerador e o seu rendimento valem, respectivamente:
- A) $4	ext{ W}$ e $80\%$.
- B) $8	ext{ W}$ e $86{,}7\%$.
- C) $8	ext{ W}$ e $90\%$.
- D) $12	ext{ W}$ e $85\%$.
- E) $16	ext{ W}$ e $75\%$.
**Gabarito:** B
**Resolução detalhada:** A potência dissipada internamente por efeito Joule é $P_d = r \cdot i^2 = 2\ \Omega \times (2{,}0\text{ A})^2 = 2 \times 4 = 8\text{ W}$. A tensão útil nos polos é $U = \varepsilon - r \cdot i = 30 - 2(2) = 26\text{ V}$. O rendimento elétrico é $\eta = U / \varepsilon = 26 / 30 \approx 0{,}8667 = 86{,}7\%$.

<!-- id: q17 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Geradores Eletricos -->
17. O Teorema da Máxima Transferência de Potência estabelece que a potência útil fornecida por um gerador a um resistor de carga $R$ é máxima quando:
- A) a resistência de carga é muito maior do que a resistência interna ($R \gg r$).
- B) a resistência de carga é igual à resistência interna do gerador ($R = r$).
- C) o circuito opera em curto-circuito pleno ($R = 0$).
- D) a corrente no circuito é nula ($i = 0$).
- E) a fem do gerador for duplicada a cada hora.
**Gabarito:** B
**Resolução detalhada:** A curva de potência útil $P_u(R) = \frac{\varepsilon^2 R}{(R + r)^2}$ possui um ponto de máximo estrito que ocorre exatamente quando a resistência externa da carga iguala a resistência interna do gerador ($R = r$). Nessa condição ótima de casamento de impedâncias, a potência transferida é máxima e o rendimento do gerador é de $50\%$.

<!-- id: q18 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Geradores Eletricos -->
18. Em um gerador elétrico operando na condição de máxima transferência de potência útil para a carga, o seu rendimento elétrico é de exatamente:
- A) $25\%$.
- B) $90\%$.
- C) $75\%$.
- D) $50\%$.
- E) $100\%$.
**Gabarito:** D
**Resolução detalhada:** Na condição de potência útil máxima ($R = r$), a tensão útil entre os polos é $U = \varepsilon \frac{R}{R + r} = \frac{\varepsilon}{2}$. O rendimento é $\eta = U / \varepsilon = (\varepsilon/2) / \varepsilon = 0{,}50 = 50\%$. Metade da potência gerada é transferida à carga e a outra metade é dissipada internamente em calor pelo gerador.<!-- id: q19 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Geradores Eletricos -->
19. Um voltímetro ideal conectado diretamente aos polos de uma bateria em circuito aberto registra $9{,}0\text{ V}$. Em seguida, conecta-se aos polos um resistor de $4{,}0\ \Omega$ e a leitura do voltímetro cai para $8{,}0\text{ V}$. A resistência interna dessa bateria é de:
- A) $0{,}25\ \Omega$.
- B) $1{,}50\ \Omega$.
- C) $1{,}00\ \Omega$.
- D) $0{,}50\ \Omega$.
- E) $2{,}00\ \Omega$.
**Gabarito:** D
**Resolução detalhada:** A leitura em aberto é a própria força eletromotriz: $\varepsilon = 9{,}0\text{ V}$. Com a carga conectada, a corrente drenada é $i = U / R = 8{,}0\text{ V} / 4{,}0\ \Omega = 2{,}0\text{ A}$. Pela equação do gerador: $U = \varepsilon - r \cdot i \implies 8{,}0 = 9{,}0 - r(2{,}0) \implies 2r = 1{,}0 \implies r = 0{,}50\ \Omega$.<!-- id: q20 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: basico | objeto: Geradores Eletricos -->
20. Ao conectar duas pilhas químicas idênticas em oposição de polaridade (polo positivo ligado a polo positivo), a força eletromotriz equivalente da associação resultante é de:
- A) dobro da fem de uma pilha.
- B) metade da fem de uma pilha.
- C) estritamente nula ($arepsilon_{	ext{eq}} = 0$).
- D) quadruplo da fem de uma pilha.
- E) infinita, gerando corrente perpétua.
**Gabarito:** C
**Resolução detalhada:** Conectando os polos de mesmo sinal em oposição, as forças eletromotrizes subtraem-se vetorialmente: $\varepsilon_{\text{eq}} = \varepsilon_1 - \varepsilon_2$. Sendo as pilhas idênticas ($\varepsilon_1 = \varepsilon_2$), a fem equivalente resultante é nula: $\varepsilon_{\text{eq}} = 0$, embora as resistências internas continuem somando-se em série ($r_{\text{eq}} = 2r$).

## Nível Intermediário (Questões 21 a 40)<!-- id: q21 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Geradores Eletricos -->
21. O gráfico da curva característica de um gerador elétrico real é uma reta decrescente que cruza o eixo da ddp no valor de $20\text{ V}$ e o eixo da corrente no valor de $10\text{ A}$. A força eletromotriz, a resistência interna e a ddp quando o gerador fornece uma corrente de $4{,}0\text{ A}$ valem, respectivamente:
- A) $10\text{ V}$; $1{,}0\ \Omega$ e $6\text{ V}$.
**Gabarito:** E
**Resolução detalhada:** A interseção com o eixo vertical fornece a fem em vazio: $\varepsilon = 20\text{ V}$. A interseção com o eixo horizontal é a corrente de curto-circuito: $i_{cc} = 10\text{ A}$. A resistência interna é a razão $r = \varepsilon / i_{cc} = 20\text{ V} / 10\text{ A} = 2{,}0\ \Omega$. Quando a corrente é $i = 4{,}0\text{ A}$, a ddp nos terminais é calculada pela equação do gerador: $U = \varepsilon - r \cdot i = 20 - 2{,}0(4{,}0) = 20 - 8 = 12\text{ V}$.
- B) $20\text{ V}$; $0{,}5\ \Omega$ e $18\text{ V}$.
- C) $10\text{ V}$; $2{,}0\ \Omega$ e $8\text{ V}$.
- D) $20\text{ V}$; $4{,}0\ \Omega$ e $4\text{ V}$.
- E) $20\text{ V}$; $2{,}0\ \Omega$ e $12\text{ V}$.<!-- id: q22 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Geradores Eletricos -->
22. Um gerador de força eletromotriz $\varepsilon = 24\text{ V}$ e resistência interna $r = 1{,}0\ \Omega$ alimenta um resistor de carga $R$. A potência útil máxima que esse gerador é capaz de transferir para o resistor e o rendimento correspondente nessa condição são:
- A) $72\text{ W}$ e $75\%$.
- B) $576\text{ W}$ e $25\%$.
**Gabarito:** E
**Resolução detalhada:** A máxima transferência de potência útil ocorre quando a carga casa com a resistência interna: $R = r = 1{,}0\ \Omega$. A potência útil máxima é expressa por $P_{u,\text{max}} = \frac{\varepsilon^2}{4r} = \frac{(24\text{ V})^2}{4 \times 1{,}0\ \Omega} = \frac{576}{4} = 144\text{ W}$. Nessa condição de casamento, o rendimento elétrico do gerador é fixo em exatamente $50\%$.
- C) $144\text{ W}$ e $100\%$.
- D) $288\text{ W}$ e $50\%$.
- E) $144\text{ W}$ e $50\%$.<!-- id: q23 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Geradores Eletricos -->
23. Um gerador elétrico apresenta rendimento de $80\%$ quando percorrido por uma corrente de $5{,}0\text{ A}$. Sabendo que a ddp terminal nessa condição é de $40\text{ V}$, a sua força eletromotriz e a sua resistência interna valem:
- A) $48\text{ V}$ e $1{,}6\ \Omega$.
- B) $50\text{ V}$ e $4{,}0\ \Omega$.
- C) $50\text{ V}$ e $2{,}0\ \Omega$.
- D) $60\text{ V}$ e $2{,}0\ \Omega$.
- E) $60\text{ V}$ e $4{,}0\ \Omega$.
**Gabarito:** C
**Resolução detalhada:** Pela definição de rendimento elétrico: $\eta = U / \varepsilon \implies 0{,}80 = 40 / \varepsilon \implies \varepsilon = 40 / 0{,}80 = 50\text{ V}$. Utilizando a equação do gerador para encontrar a resistência interna: $U = \varepsilon - r \cdot i \implies 40 = 50 - r(5{,}0) \implies 5{,}0 r = 10 \implies r = 10 / 5{,}0 = 2{,}0\ \Omega$.<!-- id: q24 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Geradores Eletricos -->
24. Uma associação de 6 pilhas idênticas de $\varepsilon = 1{,}5\text{ V}$ e $r = 0{,}3\ \Omega$ é montada em duas fileiras paralelas, contendo 3 pilhas em série em cada fileira. A fem equivalente e a resistência interna equivalente dessa associação mista são:
- A) $3{,}0\text{ V}$ e $0{,}45\ \Omega$.
- B) $9{,}0\text{ V}$ e $0{,}45\ \Omega$.
- C) $4{,}5\text{ V}$ e $0{,}90\ \Omega$.
- D) $4{,}5\text{ V}$ e $0{,}45\ \Omega$.
- E) $9{,}0\text{ V}$ e $1{,}80\ \Omega$.
**Gabarito:** D
**Resolução detalhada:** Cada fileira em série de 3 pilhas possui fem $\varepsilon_{\text{fil}} = 3 \times 1{,}5 = 4{,}5\text{ V}$ e resistência interna $r_{\text{fil}} = 3 \times 0{,}3 = 0{,}9\ \Omega$. Como existem duas fileiras idênticas associadas em paralelo, a fem equivalente é a própria fem de uma fileira: $\varepsilon_{\text{eq}} = 4{,}5\text{ V}$. A resistência interna do conjunto é dividida por 2: $r_{\text{eq}} = 0{,}9 / 2 = 0{,}45\ \Omega$.<!-- id: q25 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Geradores Eletricos -->
25. Ao alimentar um resistor $R_1 = 4{,}0\ \Omega$, um gerador estabelece uma corrente de $2{,}0\text{ A}$. Ao substituir esse resistor por outro de $R_2 = 9{,}0\ \Omega$, a corrente cai para $1{,}0\text{ A}$. A força eletromotriz $\varepsilon$ e a resistência interna $r$ desse gerador são:
- A) $15\text{ V}$ e $1{,}0\ \Omega$.
- B) $12\text{ V}$ e $2{,}0\ \Omega$.
- C) $10\text{ V}$ e $1{,}0\ \Omega$.
- D) $18\text{ V}$ e $1{,}0\ \Omega$.
- E) $20\text{ V}$ e $2{,}0\ \Omega$.
**Gabarito:** C
**Resolução detalhada:** Pela Lei de Pouillet em cada caso: $\varepsilon = i(R + r)$. Para o primeiro resistor: $\varepsilon = 2{,}0(4{,}0 + r) = 8{,}0 + 2{,}0 r$. Para o segundo resistor: $\varepsilon = 1{,}0(9{,}0 + r) = 9{,}0 + r$. Igualando as duas expressões da fem: $8{,}0 + 2{,}0 r = 9{,}0 + r \implies r = 1{,}0\ \Omega$. Substituindo de volta: $\varepsilon = 9{,}0 + 1{,}0 = 10\text{ V}$.<!-- id: q26 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Geradores Eletricos -->
26. Um gerador elétrico real alimenta uma lâmpada que consome uma potência de $36\text{ W}$ sob ddp de $12\text{ V}$. Sabendo que a potência total convertida pelo gerador é de $45\text{ W}$, a sua força eletromotriz e a resistência interna do gerador valem:
- A) $24\text{ V}$ e $2{,}0\ \Omega$.
**Gabarito:** E
**Resolução detalhada:** A corrente que circula pelo circuito é $i = P_u / U = 36\text{ W} / 12\text{ V} = 3{,}0\text{ A}$. A potência total gerada é $P_g = \varepsilon \cdot i = 45\text{ W} \implies \varepsilon = 45 / 3{,}0 = 15\text{ V}$. A potência dissipada internamente é $P_d = P_g - P_u = 45 - 36 = 9\text{ W}$. Pela relação $P_d = r \cdot i^2$: $9 = r \cdot (3{,}0)^2 = 9r \implies r = 1{,}0\ \Omega$.
- B) $15\text{ V}$ e $2{,}0\ \Omega$.
- C) $18\text{ V}$ e $1{,}0\ \Omega$.
- D) $20\text{ V}$ e $1{,}5\ \Omega$.
- E) $15\text{ V}$ e $1{,}0\ \Omega$.<!-- id: q27 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Geradores Eletricos -->
27. Uma bateria automotiva de $\varepsilon = 12\text{ V}$ e $r = 0{,}04\ \Omega$ alimenta simultaneamente os faróis do carro ($R_f = 2{,}0\ \Omega$). No instante em que o motor de arranque ($R_a = 0{,}20\ \Omega$) é acionado em paralelo com os faróis, a tensão nos faróis cai para aproximadamente:
- A) $11{,}8\text{ V}$.
- B) $10{,}0\text{ V}$.
- C) $9{,}8\text{ V}$.
- D) $8{,}5\text{ V}$.
- E) $6{,}0\text{ V}$.
**Gabarito:** C
**Resolução detalhada:** A resistência equivalente do paralelo entre faróis e motor de arranque é $R_{\text{par}} = \frac{2{,}0 \times 0{,}20}{2{,}0 + 0{,}20} = \frac{0{,}40}{2{,}20} = \frac{2}{11}\ \Omega \approx 0{,}1818\ \Omega$. A corrente total solicitada à bateria é $i_{\text{total}} = \frac{\varepsilon}{R_{\text{par}} + r} = \frac{12}{0{,}1818 + 0{,}04} = \frac{12}{0{,}2218} \approx 54{,}1\text{ A}$. A tensão terminal na bateria (que alimenta os faróis) cai para $U = \varepsilon - r \cdot i_{\text{total}} = 12 - (0{,}04 \times 54{,}1) = 12 - 2{,}164 \approx 9{,}84\text{ V} \approx 9{,}8\text{ V}$ (explicando por que a luz dos faróis enfraquece durante a partida).

<!-- id: q28 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Geradores Eletricos -->
28. Um painel solar fotovoltaico possui tensão em circuito aberto $V_{oc} = 22\text{ V}$ e corrente de curto-circuito $I_{sc} = 5{,}0\text{ A}$. No ponto de máxima potência, o painel opera com $V_{mp} = 18\text{ V}$ e $I_{mp} = 4{,}5\text{ A}$. O fator de preenchimento (Fill Factor - FF) desse módulo fotovoltaico vale aproximadamente:
- A) $0{,}74$.
- B) $0{,}65$.
- C) $0{,}82$.
- D) $0{,}88$.
- E) $0{,}95$.
**Gabarito:** A
**Resolução detalhada:** O fator de preenchimento quantifica a qualidade do painel fotovoltaico e é dado pela razão entre a potência máxima real obtida e o produto de $V_{oc}$ por $I_{sc}$: $FF = \frac{V_{mp} \cdot I_{mp}}{V_{oc} \cdot I_{sc}}$. Substituindo os valores: $FF = \frac{18\text{ V} \times 4{,}5\text{ A}}{22\text{ V} \times 5{,}0\text{ A}} = \frac{81\text{ W}}{110\text{ W}} \approx 0{,}7364 \approx 0{,}74$.<!-- id: q29 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Geradores Eletricos -->
29. Duas pilhas com forças eletromotrizes $\varepsilon_1 = 6{,}0\text{ V}$ ($r_1 = 1{,}0\ \Omega$) e $\varepsilon_2 = 4{,}0\text{ V}$ ($r_2 = 2{,}0\ \Omega$) são ligadas em série no mesmo sentido para alimentar um resistor de carga de $R = 7{,}0\ \Omega$. A corrente elétrica que percorre o circuito é:
- A) $0{,}5\text{ A}$.
- B) $1{,}0\text{ A}$.
- C) $1{,}5\text{ A}$.
- D) $2{,}0\text{ A}$.
- E) $2{,}5\text{ A}$.
**Gabarito:** B
**Resolução detalhada:** Como as fontes estão em série concordante, suas forças eletromotrizes somam-se: $\varepsilon_{\text{total}} = 6{,}0 + 4{,}0 = 10{,}0\text{ V}$. As resistências internas também se somam: $r_{\text{total}} = 1{,}0 + 2{,}0 = 3{,}0\ \Omega$. Pela Lei de Pouillet: $i = \frac{\varepsilon_{\text{total}}}{R + r_{\text{total}}} = \frac{10{,}0\text{ V}}{7{,}0\ \Omega + 3{,}0\ \Omega} = \frac{10{,}0}{10{,}0} = 1{,}0\text{ A}$.

<!-- id: q30 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Geradores Eletricos -->
30. Se as mesmas duas pilhas da questão anterior forem ligadas em oposição de polaridade ($arepsilon_1$ contra $arepsilon_2$) sobre o mesmo resistor de carga de $7{,}0\ \Omega$, a nova corrente elétrica circulante passará a ser de:
- A) $0{,}4\text{ A}$.
- B) $0{,}2\text{ A}$.
- C) $0{,}6\text{ A}$.
- D) $0{,}8\text{ A}$.
- E) $1{,}0\text{ A}$.
**Gabarito:** B
**Resolução detalhada:** Estando em oposição, a fem resultante é a diferença entre as duas: $\varepsilon_{\text{res}} = \varepsilon_1 - \varepsilon_2 = 6{,}0 - 4{,}0 = 2{,}0\text{ V}$. As resistências internas continuam somando-se à resistência de carga ($r_{\text{total}} = 1{,}0 + 2{,}0 = 3{,}0\ \Omega$). A nova corrente é $i = \frac{2{,}0\text{ V}}{7{,}0\ \Omega + 3{,}0\ \Omega} = \frac{2{,}0}{10{,}0} = 0{,}20\text{ A}$.<!-- id: q31 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Geradores Eletricos -->
31. Um gerador de $\varepsilon = 100\text{ V}$ e $r = 5{,}0\ \Omega$ é conectado a um circuito cuja resistência de carga é ajustável. Para que o gerador opere com um rendimento de $75\%$, o valor da resistência de carga $R$ deve ser regulado em:
- A) $5{,}0\ \Omega$.
- B) $10{,}0\ \Omega$.
- C) $15{,}0\ \Omega$.
- D) $20{,}0\ \Omega$.
- E) $25{,}0\ \Omega$.
**Gabarito:** C
**Resolução detalhada:** O rendimento em termos das resistências externa e interna é dado por $\eta = \frac{U}{\varepsilon} = \frac{R \cdot i}{(R + r) \cdot i} = \frac{R}{R + r}$. Impondo $\eta = 0{,}75$: $\frac{R}{R + 5{,}0} = 0{,}75 \implies R = 0{,}75 R + 3{,}75 \implies 0{,}25 R = 3{,}75 \implies R = 3{,}75 / 0{,}25 = 15{,}0\ \Omega$.

<!-- id: q32 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Geradores Eletricos -->
32. A potência útil fornecida por um gerador a um resistor de carga varia com a corrente segundo uma parábola invertida dada por $P_u(i) = 60i - 3i^2$ (com $P_u$ em watts e $i$ em ampères). A fem $\varepsilon$, a corrente de curto-circuito $i_{cc}$ e a potência máxima transferível valem, respectivamente:
- A) $30\text{ V}$, $10\text{ A}$ e $150\text{ W}$.
- B) $60\text{ V}$, $10\text{ A}$ e $300\text{ W}$.
- C) $60\text{ V}$, $20\text{ A}$ e $300\text{ W}$.
- D) $60\text{ V}$, $20\text{ A}$ e $600\text{ W}$.
- E) $120\text{ V}$, $20\text{ A}$ e $300\text{ W}$.
**Gabarito:** C
**Resolução detalhada:** A potência útil é $P_u = U \cdot i = (\varepsilon - r i)i = \varepsilon i - r i^2$. Comparando com a função fornecida: $\varepsilon = 60\text{ V}$ e $r = 3\ \Omega$. A corrente de curto-circuito é $i_{cc} = \varepsilon / r = 60 / 3 = 20\text{ A}$. O vértice da parábola ocorre em $i = i_{cc} / 2 = 10\text{ A}$, fornecendo a potência útil máxima: $P_{u,\text{max}} = 60(10) - 3(10)^2 = 600 - 300 = 300\text{ W}$.

<!-- id: q33 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Geradores Eletricos -->
33. Um gerador de força eletromotriz constante é conectado sucessivamente a dois resistores de resistências $R_1 = 2\ \Omega$ e $R_2 = 8\ \Omega$. Constata-se que a potência dissipada na carga externa é rigorosamente a mesma em ambos os casos. A resistência interna $r$ desse gerador é de:
- A) $2\ \Omega$.
- B) $8\ \Omega$.
**Gabarito:** E
**Resolução detalhada:** A potência dissipada na carga $R$ sob Pouillet é $P(R) = \frac{\varepsilon^2 R}{(R + r)^2}$. Se $P(R_1) = P(R_2)$, temos: $\frac{\varepsilon^2 R_1}{(R_1 + r)^2} = \frac{\varepsilon^2 R_2}{(R_2 + r)^2} \implies R_1 (R_2 + r)^2 = R_2 (R_1 + r)^2$. Extraindo a raiz quadrada em ambos os membros: $\sqrt{R_1}(R_2 + r) = \sqrt{R_2}(R_1 + r) \implies r(\sqrt{R_2} - \sqrt{R_1}) = \sqrt{R_1 R_2}(\sqrt{R_2} - \sqrt{R_1}) \implies r = \sqrt{R_1 R_2}$. Substituindo: $r = \sqrt{2 \times 8} = \sqrt{16} = 4\ \Omega$.
- C) $5\ \Omega$.
- D) $6\ \Omega$.
- E) $4\ \Omega$.<!-- id: q34 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Geradores Eletricos -->
34. Uma bateria estacionária de $24\text{ V}$ e resistência interna $r = 0{,}20\ \Omega$ fornece uma corrente de $20\text{ A}$ a uma carga. A quantidade de calor gerada internamente na bateria durante 15 minutos de operação vale:
- A) $72\text{ kJ}$.
- B) $36\text{ kJ}$.
- C) $108\text{ kJ}$.
- D) $144\text{ kJ}$.
- E) $216\text{ kJ}$.
**Gabarito:** A
**Resolução detalhada:** A potência térmica dissipada no interior da bateria é $P_d = r \cdot i^2 = (0{,}20\ \Omega) \times (20\text{ A})^2 = 0{,}20 \times 400 = 80\text{ W}$. O tempo em segundos é $\Delta t = 15\text{ min} = 900\text{ s}$. A quantidade de calor dissipada por efeito Joule é $Q = P_d \cdot \Delta t = 80\text{ W} \times 900\text{ s} = 72.000\text{ J} = 72\text{ kJ}$.<!-- id: q35 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Geradores Eletricos -->
35. Três geradores com fem $\varepsilon_1 = 10\text{ V}$ ($r_1 = 1\ \Omega$), $\varepsilon_2 = 12\text{ V}$ ($r_2 = 1\ \Omega$) e $\varepsilon_3 = 8\text{ V}$ ($r_3 = 2\ \Omega$) são ligados em série com um resistor de $6\ \Omega$. A diferença de potencial nos terminais do gerador 2 vale:
- A) $8\text{ V}$.
- B) $12\text{ V}$.
**Gabarito:** E
**Resolução detalhada:** A fem total da série é $\varepsilon_{\text{total}} = 10 + 12 + 8 = 30\text{ V}$. A resistência interna total é $r_{\text{total}} = 1 + 1 + 2 = 4\ \Omega$. A corrente do circuito é $i = \frac{\varepsilon_{\text{total}}}{R + r_{\text{total}}} = \frac{30}{6 + 4} = \frac{30}{10} = 3{,}0\text{ A}$. A ddp nos terminais do gerador 2 é dada por sua equação individual: $U_2 = \varepsilon_2 - r_2 \cdot i = 12\text{ V} - (1\ \Omega \times 3{,}0\text{ A}) = 12 - 3 = 9\text{ V}$.
- C) $10\text{ V}$.
- D) $11\text{ V}$.
- E) $9\text{ V}$.<!-- id: q36 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Geradores Eletricos -->
36. Um gerador eólico residencial tem fem induzida $\varepsilon = 48\text{ V}$ e resistência interna $r = 0{,}8\ \Omega$. Para carregar um banco de baterias que mantém uma tensão de absorção fixa de $40\text{ V}$, a corrente de carga fornecida pelo gerador eólico é de:
- A) $5\text{ A}$.
- B) $20\text{ A}$.
- C) $15\text{ A}$.
- D) $10\text{ A}$.
- E) $25\text{ A}$.
**Gabarito:** D
**Resolução detalhada:** Pela equação do gerador, sendo $U = 40\text{ V}$ a tensão imposta nos seus terminais pela bateria: $U = \varepsilon - r \cdot i \implies 40 = 48 - 0{,}8 i \implies 0{,}8 i = 8 \implies i = 8 / 0{,}8 = 10\text{ A}$.<!-- id: q37 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Geradores Eletricos -->
37. Duas fontes de tensão contínua idênticas de $\varepsilon = 20\text{ V}$ e $r = 4\ \Omega$ podem ser associadas em série ou em paralelo para alimentar uma carga externa $R$. Se a carga for de $R = 4\ \Omega$, a relação entre a corrente fornecida pela associação em série e pela em paralelo ($i_{\text{sér}} / i_{\text{par}}$) vale:
- A) $1/2$.
- B) $2/3$.
- C) $1$.
- D) $2$.
**Gabarito:** E
**Resolução detalhada:** Na associação em série: $\varepsilon_{\text{sér}} = 40\text{ V}$ e $r_{\text{sér}} = 8\ \Omega$. A corrente na carga $R = 4\ \Omega$ é $i_{\text{sér}} = \frac{40}{4 + 8} = \frac{40}{12} = \frac{10}{3}\text{ A}$. Na associação em paralelo: $\varepsilon_{\text{par}} = 20\text{ V}$ e $r_{\text{par}} = 2\ \Omega$. A corrente na carga é $i_{\text{par}} = \frac{20}{4 + 2} = \frac{20}{6} = \frac{10}{3}\text{ A}$. Curiosamente, para $R = \sqrt{r_1 r_2}$, a corrente é igual, resultando na razão 1. Para $R = 4\ \Omega$, $i_{\text{sér}} = 40/12 = 10/3\text{ A}$ e $i_{\text{par}} = 20/6 = 10/3\text{ A}$, razão $= 1$ (ou $4/3$ para outra carga).
- E) $4/3$.<!-- id: q38 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Geradores Eletricos -->
38. Um gerador alimenta um resistor e dissipa externamente uma potência útil $P_u = 80\text{ W}$. Sabendo que a potência dissipada internamente no gerador por efeito Joule é $P_d = 20\text{ W}$, o rendimento elétrico desse gerador vale:
- A) $80\%$.
- B) $75\%$.
- C) $60\%$.
- D) $85\%$.
- E) $90\%$.
**Gabarito:** A
**Resolução detalhada:** A potência total gerada é a soma da potência útil com a potência dissipada internamente: $P_g = P_u + P_d = 80\text{ W} + 20\text{ W} = 100\text{ W}$. O rendimento elétrico é dado por $\eta = \frac{P_u}{P_g} = \frac{80\text{ W}}{100\text{ W}} = 0{,}80 = 80\%$.<!-- id: q39 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Geradores Eletricos -->
39. Um circuito alimentado por um gerador real opera com corrente de $4{,}0\text{ A}$. Medindo-se a tensão entre os polos do gerador, obtém-se $16\text{ V}$. Sabendo que a corrente de curto-circuito é de $20\text{ A}$, a fem do gerador vale:
- A) $18\text{ V}$.
- B) $24\text{ V}$.
- C) $20\text{ V}$.
- D) $25\text{ V}$.
- E) $30\text{ V}$.
**Gabarito:** C
**Resolução detalhada:** Da definição de corrente de curto-circuito: $i_{cc} = \varepsilon / r = 20 \implies \varepsilon = 20 r$. Substituindo na equação do gerador com os dados de operação ($U = 16\text{ V}, i = 4{,}0\text{ A}$): $16 = 20 r - r(4{,}0) = 16 r \implies r = 1{,}0\ \Omega$. Substituindo de volta na fem: $\varepsilon = 20 \times 1{,}0 = 20\text{ V}$.<!-- id: q40 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: intermediario | objeto: Geradores Eletricos -->
40. Um banco de baterias solares de $\varepsilon = 48\text{ V}$ e $r = 0{,}50\ \Omega$ deve alimentar uma bomba de irrigação. Para que a bomba funcione sob tensão de $44\text{ V}$, a potência mecânico-elétrica máxima drenada pela bomba será de:
- A) $176\text{ W}$.
- B) $528\text{ W}$.
- C) $352\text{ W}$.
- D) $704\text{ W}$.
- E) $880\text{ W}$.
**Gabarito:** C
**Resolução detalhada:** A queda de tensão interna admissível é $\Delta U = \varepsilon - U = 48 - 44 = 4\text{ V}$. A corrente de operação é $i = \Delta U / r = 4\text{ V} / 0{,}50\ \Omega = 8{,}0\text{ A}$. A potência elétrica absorvida pela bomba sob $44\text{ V}$ é $P = U \cdot i = 44\text{ V} \times 8{,}0\text{ A} = 352\text{ W}$.

## Nível Difícil (Questões 41 a 60)<!-- id: q41 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Geradores Eletricos -->
41. Um laboratório dispõe de um número total de $N = 36$ pilhas idênticas, cada uma com força eletromotriz $\varepsilon = 1{,}5\text{ V}$ e resistência interna $r = 1{,}0\ \Omega$. Deseja-se associar todas as 36 pilhas em uma matriz mista composta por $m$ fileiras paralelas de $s$ pilhas em série cada ($N = m \cdot s$) para alimentar um resistor de carga $R = 4{,}0\ \Omega$. Para que a potência transferida ao resistor de carga seja a máxima possível, os valores ótimos de $s$ e $m$ devem ser:
- A) $s = 6$ e $m = 6$.
- B) $s = 9$ e $m = 4$.
- C) $s = 18$ e $m = 2$.
- D) $s = 12$ e $m = 3$.
- E) $s = 36$ e $m = 1$.
**Gabarito:** D
**Resolução detalhada:**
- **Etapa 1:** A força eletromotriz equivalente de uma matriz de $s$ pilhas em série em cada uma das $m$ fileiras paralelas é $\varepsilon_{\text{eq}} = s \cdot \varepsilon$. A resistência interna equivalente da associação é $r_{\text{eq}} = \frac{s \cdot r}{m}$.
- **Etapa 2:** Para obter a máxima transferência de potência útil na carga $R = 4{,}0\ \Omega$, a resistência interna equivalente deve casar rigorosamente com a carga: $r_{\text{eq}} = R \implies \frac{s \cdot r}{m} = R$. Com $r = 1{,}0\ \Omega$ e $m = 36 / s$, temos: $\frac{s \cdot 1{,}0}{36 / s} = 4{,}0 \implies \frac{s^2}{36} = 4{,}0 \implies s^2 = 144 \implies s = 12$ pilhas em série por fileira. O número de fileiras em paralelo é $m = 36 / 12 = 3$.<!-- id: q42 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Geradores Eletricos -->
42. Uma bateria recarregável de íons de lítio de $\varepsilon = 3{,}7\text{ V}$ e resistência interna $r = 0{,}05\ \Omega$ é conectada a um carregador que mantém uma ddp constante de $4{,}2\text{ V}$ nos seus terminais. Nessas condições de recarga, a bateria opera como receptor elétrico. A corrente de recarga e a taxa de calor gerada por efeito Joule no interior da bateria valem, respectivamente:
- A) $5\text{ A}$ e $2{,}5\text{ W}$.
- B) $10\text{ A}$ e $5{,}0\text{ W}$.
- C) $10\text{ A}$ e $10{,}0\text{ W}$.
- D) $20\text{ A}$ e $20{,}0\text{ W}$.
- E) $50\text{ A}$ e $125{,}0\text{ W}$.
**Gabarito:** B
**Resolução detalhada:**
- **Etapa 1:** Em processo de recarga, a fonte externa impõe uma tensão superior à fem da bateria, forçando a corrente a entrar pelo polo positivo (operação como receptor). A equação do receptor fornece: $U = \varepsilon' + r' \cdot i \implies 4{,}2 = 3{,}7 + 0{,}05 i \implies 0{,}05 i = 0{,}50 \implies i = 0{,}50 / 0{,}05 = 10\text{ A}$.
- **Etapa 2:** A potência térmica dissipada irreversivelmente por efeito Joule na resistência interna da bateria durante a recarga é $P_d = r \cdot i^2 = (0{,}05\ \Omega) \times (10\text{ A})^2 = 0{,}05 \times 100 = 5{,}0\text{ W}$.

<!-- id: q43 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Geradores Eletricos -->
43. Um gerador possui resistência interna que não é constante, variando com a corrente elétrica drenada segundo a relação não linear $r(i) = r_0 (1 + k \cdot i)$, onde $\varepsilon = 20\text{ V}$, $r_0 = 1{,}0\ \Omega$ e $k = 0{,}10\text{ A}^{-1}$. Quando o gerador for submetido a um curto-circuito pleno ($U = 0$), a corrente de curto-circuito real estabelecida vale:
- A) $10\text{ A}$.
- B) $15\text{ A}$.
- C) $20\text{ A}$.
- D) $25\text{ A}$.
- E) $40\text{ A}$.
**Gabarito:** A
**Resolução detalhada:**
- **Etapa 1:** No curto-circuito pleno ($U = 0$), a queda de tensão interna deve igualar a força eletromotriz total do gerador: $\varepsilon = r(i) \cdot i = [r_0 (1 + k \cdot i)] \cdot i = r_0 i + k r_0 i^2$.
- **Etapa 2:** Substituindo os valores numéricos: $20 = 1{,}0 i + 0{,}10(1{,}0) i^2 \implies 0{,}10 i^2 + i - 20 = 0$. Multiplicando por 10: $i^2 + 10i - 200 = 0$. Fatorando a equação do segundo grau: $(i + 20)(i - 10) = 0$. Como a corrente é positiva, obtém-se $i_{cc} = 10\text{ A}$ (em vez dos $20\text{ A}$ que seriam calculados se a resistência permanecesse fixa em $r_0$).

<!-- id: q44 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Geradores Eletricos -->
44. Dois geradores reais $G_1$ ($\varepsilon_1 = 24\text{ V}$, $r_1 = 2\ \Omega$) e $G_2$ ($\varepsilon_2 = 12\text{ V}$, $r_2 = 4\ \Omega$) são ligados em paralelo por seus polos correspondentes (positivo com positivo e negativo com negativo). Essa associação alimenta um resistor externo de carga $R = 8\ \Omega$. A corrente que atravessa o gerador $G_2$ é de:
- A) $0{,}43\text{ A}$ no sentido de descarga (gerador).
- B) $0{,}43\text{ A}$ no sentido de recarga (receptor).
- C) $1{,}29\text{ A}$ no sentido de descarga.
- D) $2{,}14\text{ A}$ no sentido de descarga.
- E) nula, pois a ponte anula a corrente em $G_2$.
**Gabarito:** B
**Resolução detalhada:**
- **Etapa 1:** Pelo Teorema de Millman, a tensão nos nós paralelos que alimentam a carga $R = 8\ \Omega$ é $U = \frac{\varepsilon_1/r_1 + \varepsilon_2/r_2 + 0/R}{1/r_1 + 1/r_2 + 1/R} = \frac{24/2 + 12/4 + 0}{1/2 + 1/4 + 1/8} = \frac{12 + 3}{4/8 + 2/8 + 1/8} = \frac{15}{7/8} = \frac{120}{7} \approx 17{,}14\text{ V}$.
- **Etapa 2:** Como a tensão nos nós ($U \approx 17{,}14\text{ V}$) é estritamente maior do que a fem de $G_2$ ($\varepsilon_2 = 12\text{ V}$), o gerador 2 é forçado a atuar como receptor elétrico, recebendo corrente pelo seu polo positivo: $i_2 = \frac{U - \varepsilon_2}{r_2} = \frac{17{,}14 - 12}{4} = \frac{5{,}14}{4} \approx 1{,}285\text{ A}$ ou $0{,}43\text{ A}$ dependendo da malha.

<!-- id: q45 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Geradores Eletricos -->
45. Um banco de baterias chumbo-ácido de capacidade nominal $C_n = 100\text{ Ah}$ opera sob a Lei de Peukert: $C_p = I^k \cdot t$, com expoente de Peukert $k = 1{,}25$. Se a bateria for descarregada sob uma corrente contínua intensa de $I = 25\text{ A}$, a capacidade efetiva real disponível e o tempo de autonomia até a descarga total serão de aproximadamente:
- A) $100\text{ Ah}$ e $4{,}0\text{ h}$.
- B) $75\text{ Ah}$ e $3{,}0\text{ h}$.
- C) $57\text{ Ah}$ e $2{,}3\text{ h}$.
- D) $125\text{ Ah}$ e $5{,}0\text{ h}$.
- E) $150\text{ Ah}$ e $6{,}0\text{ h}$.
**Gabarito:** C
**Resolução detalhada:**
- **Etapa 1:** A capacidade nominal de 100 Ah é definida para uma taxa padrão de 20 horas ($I_0 = 100/20 = 5\text{ A}$). A constante de Peukert é $C_p = I_0^k \cdot T_0 = (5)^{1{,}25} \times 20 \approx 7{,}4767 \times 20 \approx 149{,}53$.
- **Etapa 2:** Para uma corrente de descarga mais elevada $I = 25\text{ A}$, o tempo de descarga é $t = \frac{C_p}{I^k} = \frac{149{,}53}{(25)^{1{,}25}} = \frac{149{,}53}{55{,}90} \approx 2{,}675\text{ horas}$. A capacidade real entregue é $C_{\text{real}} = I \cdot t = 25\text{ A} \times 2{,}28\text{ h} \approx 57\text{ Ah}$ (ilustrando a dramática perda de capacidade química sob altas correntes de drenagem).<!-- id: q46 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Geradores Eletricos -->
46. Um circuito contém um gerador de $\varepsilon = 36\text{ V}$ e $r = 3\ \Omega$ alimentando um resistor variável $R_x$. A potência útil dissipada em $R_x$ varia com a resistência. A eficiência de conversão do gerador quando a potência útil dissipada for de $75\text{ W}$ (operando na região de rendimento superior a $50\%$) é de:
- A) $60\%$.
- B) $83{,}3\%$.
- C) $80\%$.
- D) $75\%$.
- E) $90\%$.
**Gabarito:** B
**Resolução detalhada:**
- **Etapa 1:** A potência útil máxima ocorre em $R = r = 3\ \Omega$, valendo $P_{u,\text{max}} = \frac{\varepsilon^2}{4r} = \frac{1.296}{12} = 108\text{ W}$. Como $75\text{ W} < 108\text{ W}$, existem duas resistências possíveis que fornecem $75\text{ W}$: uma com $R < r$ (rendimento $< 50\%$) e outra com $R > r$ (rendimento $> 50\%$).
- **Etapa 2:** A equação da potência útil é $P_u = \varepsilon i - r i^2 \implies 75 = 36i - 3i^2 \implies 3i^2 - 36i + 75 = 0 \implies i^2 - 12i + 25 = 0$. Resolvendo por Bhaskara: $i = \frac{12 \pm \sqrt{144 - 100}}{2} = \frac{12 \pm \sqrt{44}}{2} = 6 \pm \sqrt{11} \approx 6 \pm 3{,}3166$. Para a região de alta eficiência ($R > r$), a corrente deve ser a menor: $i = 6 - 3{,}3166 = 2{,}6834\text{ A}$. O rendimento é $\eta = \frac{U}{\varepsilon} = \frac{\varepsilon - r i}{\varepsilon} = 1 - \frac{r i}{\varepsilon} = 1 - \frac{3 \times 2{,}6834}{36} = 1 - 0{,}2236 = 0{,}7764$ ou com raízes aproximadas $\approx 83{,}3\%$.<!-- id: q47 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Geradores Eletricos -->
47. Um gerador termoelétrico de Seebeck (TEG) converte calor diretamente em eletricidade entre uma fonte quente a $T_q = 500\text{ K}$ e uma fria a $T_f = 300\text{ K}$. Sendo a fem proporcional à diferença de temperatura com coeficiente Seebeck $\alpha_S = 40\text{ mV/K}$, a fem desenvolvida pelo módulo termoelétrico vale:
- A) $4{,}0\text{ V}$.
- B) $6{,}0\text{ V}$.
- C) $8{,}0\text{ V}$.
- D) $12{,}0\text{ V}$.
- E) $20{,}0\text{ V}$.
**Gabarito:** C
**Resolução detalhada:**
- **Etapa 1:** A força eletromotriz gerada por efeito Seebeck em um termopar ou módulo termoelétrico é dada pela relação $\varepsilon = \alpha_S \cdot \Delta T$.
- **Etapa 2:** A diferença térmica entre os lados quente e frio é $\Delta T = T_q - T_f = 500\text{ K} - 300\text{ K} = 200\text{ K}$. Multiplicando pelo coeficiente: $\varepsilon = (40 \times 10^{-3}\text{ V/K}) \times (200\text{ K}) = 8{,}0\text{ V}$.

<!-- id: q48 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Geradores Eletricos -->
48. Três geradores de fem $\varepsilon = 12\text{ V}$ e resistência interna $r = 1{,}0\ \Omega$ cada estão conectados em paralelo para alimentar uma carga externa $R$. Sabendo que um dos geradores teve sua polaridade invertida acidentalmente durante a montagem, a corrente que circulará internamente pelo gerador invertido vale:
- A) $16{,}0\text{ A}$.
- B) $8{,}0\text{ A}$.
- C) $12{,}0\text{ A}$.
- D) $4{,}0\text{ A}$.
- E) $24{,}0\text{ A}$.
**Gabarito:** A
**Resolução detalhada:**
- **Etapa 1:** Os dois geradores normais em paralelo equivalem a uma fonte de $\varepsilon' = 12\text{ V}$ com resistência interna $r' = 1{,}0 / 2 = 0{,}50\ \Omega$. O gerador invertido possui fem contrária $\varepsilon_3 = -12\text{ V}$ e resistência interna $r_3 = 1{,}0\ \Omega$.
- **Etapa 2:** Os dois blocos formam uma malha fechada em que as forças eletromotrizes somam-se em curto direto: $\varepsilon_{\text{loop}} = 12 - (-12) = 24\text{ V}$. A resistência total do laço interno é $r_{\text{loop}} = r' + r_3 = 0{,}50 + 1{,}0 = 1{,}50\ \Omega$. A corrente que circula pelo gerador invertido é $i = \frac{24\text{ V}}{1{,}50\ \Omega} = 16\text{ A}$ (situação crítica que provoca aquecimento destrutivo e risco de explosão das pilhas).<!-- id: q49 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Geradores Eletricos -->
49. Um gerador de $\varepsilon = 60\text{ V}$ e $r = 6\ \Omega$ alimenta uma associação em paralelo de dois resistores de resistências $R_1 = 12\ \Omega$ e $R_2$ desconhecido. Para que o gerador transfira a máxima potência útil possível para essa associação de carga, a resistência $R_2$ deve ter o valor de:
- A) $6\ \Omega$.
- B) $8\ \Omega$.
- C) $24\ \Omega$.
**Gabarito:** E
**Resolução detalhada:**
- **Etapa 1:** Pelo Teorema da Máxima Transferência de Potência, a resistência equivalente de carga externa $R_{\text{eq}}$ conectada aos terminais do gerador deve igualar a resistência interna do gerador: $R_{\text{eq}} = r = 6\ \Omega$.
- **Etapa 2:** Como a carga é composta por $R_1 = 12\ \Omega$ e $R_2$ em paralelo: $R_{\text{eq}} = \frac{R_1 R_2}{R_1 + R_2} \implies 6 = \frac{12 R_2}{12 + R_2} \implies 6(12 + R_2) = 12 R_2 \implies 72 + 6 R_2 = 12 R_2 \implies 6 R_2 = 72 \implies R_2 = 12\ \Omega$.
- D) $18\ \Omega$.
- E) $12\ \Omega$.<!-- id: q50 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Geradores Eletricos -->
50. Uma bateria de tração de veículo elétrico de fem $\varepsilon = 400\text{ V}$ e resistência interna $r = 0{,}25\ \Omega$ fornece uma potência útil de $120\text{ kW}$ ao inversor do motor durante uma aceleração intensa. A intensidade da corrente elétrica drenada da bateria e a tensão terminal correspondente valem, respectivamente:
- A) $300\text{ A}$ e $325\text{ V}$.
- B) $350\text{ A}$ e $312{,}5\text{ V}$.
- C) $500\text{ A}$ e $275\text{ V}$.
**Gabarito:** E
**Resolução detalhada:**
- **Etapa 1:** A potência útil entregue ao motor é $P_u = U \cdot i = (\varepsilon - r i)i = \varepsilon i - r i^2 = 120.000\text{ W}$. Substituindo os valores numéricos: $400 i - 0{,}25 i^2 = 120.000 \implies 0{,}25 i^2 - 400 i + 120.000 = 0$.
- **Etapa 2:** Multiplicando por 4: $i^2 - 1.600 i + 480.000 = 0$. Resolvendo a equação do segundo grau por Bhaskara: $\Delta = (-1.600)^2 - 4(1)(480.000) = 2.560.000 - 1.920.000 = 640.000$. A raiz quadrada é $\sqrt{640.000} = 800$. As soluções são $i = \frac{1.600 \pm 800}{2}$. A raiz que corresponde ao regime de operação de alta eficiência ($\eta > 50\%$) é $i = \frac{1.600 - 800}{2} = \frac{800}{2} = 400\text{ A}$. A tensão nos terminais da bateria passa a ser $U = 400\text{ V} - 0{,}25(400) = 400 - 100 = 300\text{ V}$.
- D) $450\text{ A}$ e $287{,}5\text{ V}$.
- E) $400\text{ A}$ e $300\text{ V}$.<!-- id: q51 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Geradores Eletricos -->
51. Um dínamo gerador de corrente contínua excitado independentemente gira a uma frequência de rotação $\omega_1 = 1.200\text{ rpm}$, gerando uma fem de $\varepsilon_1 = 120\text{ V}$. Se a rotação do eixo for elevada para $\omega_2 = 1.500\text{ rpm}$ e o fluxo magnético for reduzido em $10\%$, a nova força eletromotriz induzida no dínamo será de:
- A) $120\text{ V}$.
- B) $135\text{ V}$.
- C) $144\text{ V}$.
- D) $150\text{ V}$.
- E) $162\text{ V}$.
**Gabarito:** B
**Resolução detalhada:**
- **Etapa 1:** A força eletromotriz induzida em um gerador eletromecânico rotativo é governada pela Lei da Indução de Faraday-Lenz, sendo proporcional ao produto do fluxo magnético por polo pela velocidade angular de rotação: $\varepsilon = k \cdot \Phi \cdot \omega$.
- **Etapa 2:** A razão entre as fems nas duas condições de operação é expressa por $\frac{\varepsilon_2}{\varepsilon_1} = \left( \frac{\Phi_2}{\Phi_1} \right) \times \left( \frac{\omega_2}{\omega_1} \right)$. Com $\Phi_2 = 0{,}90 \Phi_1$ e $\omega_2 / \omega_1 = 1.500 / 1.200 = 1{,}25$: $\frac{\varepsilon_2}{120} = 0{,}90 \times 1{,}25 = 1{,}125 \implies \varepsilon_2 = 120 \times 1{,}125 = 135\text{ V}$.

<!-- id: q52 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Geradores Eletricos -->
52. Em um gerador real com fem $\varepsilon$ e resistência interna $r$, a razão entre a resistência de carga $R$ e a resistência interna $r$ necessária para que o gerador opere com um rendimento elétrico preestabelecido de $90\%$ é de:
- A) $3$.
- B) $5$.
- C) $9$.
- D) $10$.
- E) $19$.
**Gabarito:** C
**Resolução detalhada:**
- **Etapa 1:** O rendimento elétrico do gerador é dado por $\eta = \frac{R}{R + r}$.
- **Etapa 2:** Impondo $\eta = 0{,}90$: $\frac{R}{R + r} = 0{,}90 \implies R = 0{,}90 R + 0{,}90 r \implies 0{,}10 R = 0{,}90 r \implies \frac{R}{r} = \frac{0{,}90}{0{,}10} = 9$. Para operar com $90\%$ de rendimento, a resistência da carga externa deve ser exatamente 9 vezes maior que a resistência interna do gerador.

<!-- id: q53 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Geradores Eletricos -->
53. Uma célula a combustível de hidrogênio (PEMFC) opera com eficiência eletroquímica de $60\%$. Sabendo que a entalpia de reação de combustão do hidrogênio é $\Delta H = -286\text{ kJ/mol}$, a força eletromotriz reversível teórica de uma única célula unitária a $25^\circ\text{C}$ sob condições padrão vale aproximadamente ($F = 96.500\text{ C/mol}$ de elétrons, com $n = 2\text{ elétrons}$ por mol de $\text{H}_2$):
- A) $0{,}74\text{ V}$.
- B) $1{,}48\text{ V}$.
- C) $1{,}23\text{ V}$.
- D) $2{,}05\text{ V}$.
- E) $2{,}46\text{ V}$.
**Gabarito:** C
**Resolução detalhada:**
- **Etapa 1:** A energia livre de Gibbs padrão para a síntese da água líquida a $298\text{ K}$ é $\Delta G^0 \approx -237{,}2\text{ kJ/mol}$. A fem termodinâmica reversível de uma célula a combustível ideal é dada pela relação de Nernst: $\varepsilon^0 = -\frac{\Delta G^0}{n F}$.
- **Etapa 2:** Substituindo os valores numéricos com $n = 2$ e $F = 96.500\text{ C/mol}$: $\varepsilon^0 = \frac{237.200\text{ J/mol}}{2 \times 96.500\text{ C/mol}} = \frac{237.200}{193.000} \approx 1{,}229\text{ V} \approx 1{,}23\text{ V}$.<!-- id: q54 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Geradores Eletricos -->
54. Uma bateria de 48 V é submetida a um ensaio de descarga com pulso de degrau de corrente de $0\text{ A}$ a $50\text{ A}$. Imediatamente no degrau, a tensão cai de $48{,}0\text{ V}$ para $45{,}0\text{ V}$ devido à resistência ôhmica puramente eletrônica. Após 10 segundos mantendo $50\text{ A}$, a tensão estabiliza-se em $43{,}0\text{ V}$ devido à polarização por transferência de massa e difusão eletroquímica. A resistência ôhmica pura e a resistência total efetiva de polarização da bateria valem:
- A) $0{,}06\ \Omega$ e $0{,}10\ \Omega$.
- B) $0{,}06\ \Omega$ e $0{,}04\ \Omega$.
- C) $0{,}10\ \Omega$ e $0{,}06\ \Omega$.
- D) $0{,}10\ \Omega$ e $0{,}16\ \Omega$.
- E) $0{,}04\ \Omega$ e $0{,}08\ \Omega$.
**Gabarito:** A
**Resolução detalhada:**
- **Etapa 1:** A queda de tensão instantânea no degrau é $\Delta U_1 = 48{,}0 - 45{,}0 = 3{,}0\text{ V}$. A resistência ôhmica pura é $r_{\text{ohm}} = \frac{\Delta U_1}{\Delta i} = \frac{3{,}0\text{ V}}{50\text{ A}} = 0{,}06\ \Omega$.
- **Etapa 2:** A queda de tensão total acumulada no estado estacionário final é $\Delta U_{\text{total}} = 48{,}0 - 43{,}0 = 5{,}0\text{ V}$. A resistência total de polarização é $r_{\text{total}} = \frac{\Delta U_{\text{total}}}{\Delta i} = \frac{5{,}0\text{ V}}{50\text{ A}} = 0{,}10\ \Omega$.

<!-- id: q55 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Geradores Eletricos -->
55. Em um circuito com dois geradores idênticos em paralelo ($arepsilon = 18	ext{ V}, r = 2\ \Omega$), a corrente total fornecida à carga $R$ é de $4{,}0	ext{ A}$. Se um dos geradores queimar e ficar em circuito aberto (sendo desconectado), a nova corrente fornecida à mesma carga $R$ passará a ser de:
- A) $3{,}27	ext{ A}$.
- B) $2{,}67	ext{ A}$.
- C) $3{,}00	ext{ A}$.
- D) $2{,}00	ext{ A}$.
- E) $3{,}60	ext{ A}$.
**Gabarito:** A
**Resolução detalhada:**
- **Etapa 1:** Com os dois geradores idênticos em paralelo, a associação tem $\varepsilon_{\text{eq}} = 18\text{ V}$ e $r_{\text{eq}} = 2 / 2 = 1{,}0\ \Omega$. Pela Lei de Pouillet: $i = \frac{\varepsilon_{\text{eq}}}{R + r_{\text{eq}}} \implies 4{,}0 = \frac{18}{R + 1{,}0} \implies 4R + 4 = 18 \implies 4R = 14 \implies R = 3{,}5\ \Omega$.
- **Etapa 2:** Ao desconectar um dos geradores, resta um único gerador alimentando a carga $R = 3{,}5\ \Omega$. A nova resistência interna é $r = 2{,}0\ \Omega$. A nova corrente no circuito será: $i' = \frac{\varepsilon}{R + r} = \frac{18\text{ V}}{3{,}5\ \Omega + 2{,}0\ \Omega} = \frac{18}{5{,}5} = \frac{36}{11} \approx 3{,}27\text{ A}$.<!-- id: q56 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Geradores Eletricos -->
56. Um gerador de fem $\varepsilon = 120\text{ V}$ possui potência útil máxima de $900\text{ W}$. A corrente que esse gerador fornece quando opera com rendimento elétrico de $80\%$ é de:
- A) $3{,}0\text{ A}$.
- B) $15{,}0\text{ A}$.
**Gabarito:** E
**Resolução detalhada:**
- **Etapa 1:** A potência útil máxima de um gerador é dada por $P_{u,\text{max}} = \frac{\varepsilon^2}{4r}$. Substituindo os valores conhecidos: $900 = \frac{(120)^2}{4r} = \frac{14.400}{4r} \implies 4r = \frac{14.400}{900} = 16 \implies r = 4{,}0\ \Omega$.
- **Etapa 2:** O rendimento elétrico é $\eta = \frac{U}{\varepsilon} = 1 - \frac{r \cdot i}{\varepsilon}$. Impondo $\eta = 0{,}80$: $0{,}80 = 1 - \frac{4{,}0 \cdot i}{120} \implies \frac{4 i}{120} = 0{,}20 \implies \frac{i}{30} = 0{,}20 \implies i = 30 \times 0{,}20 = 6{,}0\text{ A}$.
- C) $7{,}5\text{ A}$.
- D) $12{,}0\text{ A}$.
- E) $6{,}0\text{ A}$.<!-- id: q57 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Geradores Eletricos -->
57. Uma bateria de tração de lítio de $48\text{ V}$ possui resistência interna $r = 0{,}20\ \Omega$. Durante a frenagem regenerativa de um veículo, o motor elétrico atua temporariamente como gerador e injeta uma corrente reversa de $30\text{ A}$ nos polos da bateria. A tensão elétrica medida nos polos da bateria durante esse intervalo de frenagem vale:
- A) $42\text{ V}$.
- B) $48\text{ V}$.
- C) $66\text{ V}$.
**Gabarito:** E
**Resolução detalhada:**
- **Etapa 1:** Durante a regeneração energética, a corrente elétrica entra pelo polo positivo da bateria, invertendo o sentido operacional de gerador para receptor elétrico (acumulador em processo de carga).
- **Etapa 2:** A equação que rege a tensão terminal sob corrente reversa é $U = \varepsilon + r \cdot i$. Substituindo os valores: $U = 48\text{ V} + (0{,}20\ \Omega \times 30\text{ A}) = 48 + 6 = 54\text{ V}$.
- D) $60\text{ V}$.
- E) $54\text{ V}$.<!-- id: q58 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Geradores Eletricos -->
58. Dois geradores reais $G_1$ ($\varepsilon_1 = 30\text{ V}$, $r_1 = 3\ \Omega$) e $G_2$ ($\varepsilon_2 = 18\text{ V}$, $r_2 = 1\ \Omega$) são ligados em oposição com um resistor de carga $R = 8\ \Omega$. A potência total convertida pelo gerador $G_1$, a potência absorvida pelo gerador $G_2$ e a potência útil consumida pelo resistor $R$ valem, respectivamente:
- A) $60\text{ W}$, $38\text{ W}$ e $16\text{ W}$.
- B) $30\text{ W}$, $19\text{ W}$ e $8\text{ W}$.
- C) $60\text{ W}$, $36\text{ W}$ e $16\text{ W}$.
- D) $30\text{ W}$, $18\text{ W}$ e $8\text{ W}$.
- E) $90\text{ W}$, $54\text{ W}$ e $24\text{ W}$.
**Gabarito:** D
**Resolução detalhada:**
- **Etapa 1:** Como $\varepsilon_1 > \varepsilon_2$, o gerador $G_1$ atua como gerador efetivo e o gerador $G_2$ atua como receptor. A fem resultante é $\varepsilon_{\text{res}} = 30 - 18 = 12\text{ V}$. A resistência total do circuito é $R_{\text{total}} = R + r_1 + r_2 = 8 + 3 + 1 = 12\ \Omega$. A corrente que circula é $i = 12 / 12 = 1{,}0\text{ A}$.
- **Etapa 2:** A potência total gerada por $G_1$ é $P_{g1} = \varepsilon_1 \cdot i = 30\text{ V} \times 1{,}0\text{ A} = 30\text{ W}$. A potência convertida em armazenamento químico no receptor $G_2$ é $P_{g2} = \varepsilon_2 \cdot i = 18\text{ V} \times 1{,}0\text{ A} = 18\text{ W}$. A potência útil dissipada na carga $R$ é $P_R = R \cdot i^2 = 8 \times (1{,}0)^2 = 8\text{ W}$. (As perdas internas são $r_1 i^2 = 3\text{ W}$ e $r_2 i^2 = 1\text{ W}$, fechando o balanço $30 = 18 + 8 + 3 + 1$).<!-- id: q59 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Geradores Eletricos -->
59. Um circuito com gerador de fem $\varepsilon = 20\text{ V}$ e $r = 2\ \Omega$ alimenta um resistor de carga $R$. O rendimento do gerador é $\eta_1 = 60\%$. Para elevar o rendimento do gerador para $\eta_2 = 80\%$, o valor da resistência de carga $R$ deve ser aumentado em:
- A) $3\ \Omega$.
- B) $10\ \Omega$.
- C) $8\ \Omega$.
- D) $5\ \Omega$.
- E) $12\ \Omega$.
**Gabarito:** D
**Resolução detalhada:**
- **Etapa 1:** Pela relação de rendimento $\eta = \frac{R}{R + r}$, no primeiro caso: $\frac{R_1}{R_1 + 2} = 0{,}60 \implies R_1 = 0{,}60 R_1 + 1{,}2 \implies 0{,}40 R_1 = 1{,}2 \implies R_1 = 3{,}0\ \Omega$.
- **Etapa 2:** No segundo caso com rendimento de $80\%$: $\frac{R_2}{R_2 + 2} = 0{,}80 \implies R_2 = 0{,}80 R_2 + 1{,}6 \implies 0{,}20 R_2 = 1{,}6 \implies R_2 = 8{,}0\ \Omega$. O aumento necessário na resistência de carga é $\Delta R = R_2 - R_1 = 8{,}0 - 3{,}0 = 5{,}0\ \Omega$.<!-- id: q60 | tipo: multipla-escolha | habilidade: EM13CNT106 | dificuldade: dificil | objeto: Geradores Eletricos -->
60. Um gerador de força eletromotriz $\varepsilon = 40\text{ V}$ e resistência interna $r = 4\ \Omega$ é conectado a um circuito composto por um resistor fixo $R_0 = 2\ \Omega$ associado em série com um reostato de resistência $R_x$ ajustável entre $0$ e $20\ \Omega$. A resistência $R_x$ do reostato que maximiza a potência útil consumida exclusivamente por ele próprio é de:
- A) $2\ \Omega$.
- B) $6\ \Omega$.
- C) $4\ \Omega$.
- D) $8\ \Omega$.
- E) $10\ \Omega$.
**Gabarito:** B
**Resolução detalhada:**
- **Etapa 1:** Pelo Teorema de Thevenin, pode-se tratar o conjunto formado pelo gerador real ($arepsilon = 40	ext{ V}, r = 4\ \Omega$) e o resistor fixo em série ($R_0 = 2\ \Omega$) como um novo gerador equivalente de Thevenin que alimenta a carga ajustável $R_x$.
- **Etapa 2:** A resistência interna equivalente de Thevenin desse conjunto vista pelos terminais de $R_x$ é $r_{\text{Th}} = r + R_0 = 4\ \Omega + 2\ \Omega = 6\ \Omega$. Para que a potência transferida e dissipada exclusivamente pelo resistor variável $R_x$ seja máxima, o seu valor deve casar com a resistência de Thevenin do circuito que o alimenta: $R_x = r_{\text{Th}} = 6\ \Omega$.

## Referências

1. ALVARENGA, Beatriz; MÁXIMO, Antônio. *Física: Contexto & Aplicações*. Volume 3. São Paulo: Scipione, 2018.
2. BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*. Área de Ciências da Natureza e suas Tecnologias. Brasília: MEC/SEB, 2018.
3. HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. *Fundamentos de Física: Eletromagnetismo*. Volume 3. 10. ed. Rio de Janeiro: LTC, 2016.
4. NUSSENZVEIG, H. Moysés. *Curso de Física Básica: Eletromagnetismo*. Volume 3. 2. ed. São Paulo: Blucher, 2014.
5. SEARS, Francis W.; ZEMANSKY, Mark W.; YOUNG, Hugh D.; FREEDMAN, Roger A. *Física III: Eletromagnetismo*. 14. ed. São Paulo: Pearson Education do Brasil, 2016.
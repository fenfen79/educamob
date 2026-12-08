# -*- coding: utf-8 -*-
"""
Script construtor para o e-book teórico:
Trabalho da Força Elétrica, DDP e Superfícies Equipotenciais
Disciplina: Física (3ª Série - Ensino Médio)
Capítulo 03: Trabalho e Potencial Elétrico
Slug: fis3-c03-obj2-trabalho-forca-eletrica
"""

import os
import sys
import subprocess

draft_filename = "temp_draft_fis3_c03_2.md"
dest_filename = "content/ensino-medio/3-serie/fisica/cap-03-trabalho-potencial-eletrico/ebooks/fis3-c03-obj2-trabalho-forca-eletrica.md"

content = """---
série: "3ª Série - Ensino Médio"
disciplina: "Física"
unidade_temática: "Eletromagnetismo"
objeto_de_conhecimento: "Trabalho da Força Elétrica, Diferença de Potencial (DDP) e Superfícies Equipotenciais"
habilidades: "EM13CNT101, EM13CNT106, EM13CNT107, EM13CNT301, EM13CNT308"
pré-requisitos: "Potencial Elétrico e Energia Potencial Eletrostática (fis3-c03-obj1-energia-potencial-eletrica.md), Campo Elétrico Uniforme, Leis de Newton e Trabalho Mecânico"
nível_dificuldade: "Intermediário"
tempo_estimado_de_leitura: "35 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Trabalho da Força Elétrica", "Força Conservativa", "Diferença de Potencial", "DDP", "Tensão Elétrica", "Superfícies Equipotenciais", "Campo Elétrico Uniforme", "Elétron-Volt", "Conservação da Energia"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); Halliday, Resnick e Walker (2016); Tipler e Mosca (2019); Nussenzveig (2015); Sears, Zemansky, Young e Freedman (2016); Ramalho, Ferraro e Toledo (2015)."
---

# Trabalho da Força Elétrica, Diferença de Potencial (DDP) e Superfícies Equipotenciais

## Conceitos

### 1. A Natureza Conservativa da Força Eletrostática e a Independência da Trajetória

O estudo da dinâmica das partículas eletricamente carregadas atinge sua formulação mais refinada e elegante por meio da análise energética das interações eletrostáticas. Na mecânica newtoniana clássica, aprendemos que certas forças presentes na natureza possuem a notável propriedade de serem **conservativas**, como é o caso primordial da força gravitacional em regimes newtonianos (Ramalho; Ferraro; Toledo, 2015, p. 88). No eletromagnetismo clássico, a força eletrostática descrita pela Lei de Coulomb compartilha rigorosamente dessa mesmíssima propriedade física essencial.

Dizer que a força elétrica $\\vec{F}_e$ que atua sobre uma carga de prova pontual $q$ imersa em um campo eletrostático estático é uma força conservativa implica três postulados fundamentais interdependentes:

1. **Independência da Trajetória:** O trabalho mecânico $\\tau_{AB}$ realizado pela força elétrica sobre a carga de prova ao deslocá-la de um ponto inicial $A$ até um ponto final $B$ depende exclusivamente das posições dos pontos $A$ e $B$ no espaço, sendo estritamente independente da trajetória geométrica percorrida entre eles (Halliday; Resnick; Walker, 2016, p. 68). Quer a carga se desloque em linha reta, por um arco de parábola, em ziguezague ou por um caminho sinuoso e extenso, o valor escalar do trabalho da força elétrica será rigorosamente idêntico.
2. **Trabalho Nulo em Qualquer Circuito Fechado:** Se uma carga de prova realiza um percurso fechado completo — partindo de um ponto $A$, percorrendo uma trajetória arbitrária no espaço e retornando ao mesmíssimo ponto inicial $A$ —, o trabalho total realizado pela força eletrostática é identicamente nulo:
$$\\tau_{\\text{ciclo fechado}} = 0$$
3. **Existência de uma Função Energia Potencial:** Para toda força conservativa, é possível definir uma grandeza escalar denominada **energia potencial eletrostática** ($E_p$), associada à configuração espacial do sistema. O trabalho realizado pela força elétrica corresponde à diminuição (ao valor simétrico da variação) dessa energia potencial (Tipler; Mosca, 2019, p. 642):
$$\\tau_{AB} = -\\Delta E_p = - (E_{pB} - E_{pA}) = E_{pA} - E_{pB}$$

Essa relação fundamental estabelece que, quando a força eletrostática realiza um **trabalho motor** (positivo, $\\tau_{AB} > 0$), o sistema eletrostático gasta ou converte energia potencial elétrica acumulada ($E_{pB} < E_{pA}$). Inversamente, quando a força elétrica realiza um **trabalho resistente** (negativo, $\\tau_{AB} < 0$), ocorre um aumento na energia potencial do sistema ($E_{pB} > E_{pA}$), exigindo a intervenção de um agente mecânico externo para fornecer energia ao sistema (Nussenzveig, 2015, p. 44).

O alinhamento dessa formulação teórica com os parâmetros curriculares nacionais possibilita que os estudantes analisem sistemas físicos complexos a partir de princípios universais de conservação de energia e transformações de movimento (Brasil, 2018, p. 556).

---

### 2. Diferença de Potencial Elétrico (DDP ou Tensão Elétrica)

Embora a energia potencial eletrostática $E_p$ seja uma grandeza crucial para a descrição do sistema, seu valor numérico depende tanto das fontes que geram o campo quanto da magnitude da própria carga de prova $q$ colocada no local. Para caracterizar o estado energético do espaço circundante de forma puramente intrínseca — ou seja, dependente unicamente da distribuição de cargas geradoras do campo —, define-se a grandeza escalar **potencial elétrico** ($V$).

O potencial eletrostático $V$ em um ponto genérico $P$ do espaço é definido formalmente como a razão entre a energia potencial eletrostática adquirida por uma carga de prova $q$ posicionada em $P$ e a magnitude escalar dessa própria carga (Sears et al., 2016, p. 754):

$$V_P = \\frac{E_{pP}}{q}$$

A partir dessa definição primária, podemos expressar a energia potencial em qualquer ponto como o produto direto da carga de prova pelo potencial daquele ponto: $E_{pA} = q \\cdot V_A$ e $E_{pB} = q \\cdot V_B$. Substituindo essas relações na equação que relaciona o trabalho da força elétrica à variação da energia potencial, obtemos:

$$\\tau_{AB} = E_{pA} - E_{pB} = q \\cdot V_A - q \\cdot V_B = q \\cdot (V_A - V_B)$$

A grandeza $(V_A - V_B)$ é denominada **diferença de potencial elétrico (ddp)** entre os pontos $A$ e $B$, comumente representada pela letra maiúscula $U_{AB}$:

$$U_{AB} = V_A - V_B$$

Portanto, a equação mestra que quantifica o trabalho da força eletrostática entre quaisquer dois pontos $A$ e $B$ é dada por:

$$\\tau_{AB} = q \\cdot U_{AB} = q \\cdot (V_A - V_B)$$

Na engenharia elétrica e no vocabulário técnico cotidiano, a diferença de potencial elétrico é universalmente conhecida como **tensão elétrica** ou **voltagem**. 

#### Unidades de Medida no Sistema Internacional (SI) e o Volt

No Sistema Internacional de Unidades (SI), o trabalho e a energia são medidos em Joules ($\\text{J}$), enquanto a carga elétrica é quantificada em Coulombs ($\\text{C}$). Consequentemente, a unidade de potencial elétrico e de diferença de potencial elétrico é o Joule por Coulomb ($\\text{J/C}$), batizada em homenagem ao físico italiano Alessandro Volta com o nome de **Volt** (símbolo $\\text{V}$):

$$1\\text{ Volt (V)} = 1\\text{ Joule por Coulomb (J/C)}$$

Essa definição física revela que, quando existe uma diferença de potencial de $1\\text{ V}$ entre dois pontos condutores, a força elétrica realiza o trabalho de exatamente $1\\text{ Joule}$ ao transportar uma carga elementar agregada de $1\\text{ Coulomb}$ entre esses dois pontos. Da mesma forma, decorre diretamente dessa igualdade que:

$$1\\text{ Joule} = 1\\text{ Coulomb} \\cdot 1\\text{ Volt} \\quad (1\\text{ J} = 1\\text{ C} \\cdot \\text{V})$$

#### A Unidade Atômica Elétron-Volt ($\\text{eV}$)

Na física atômica, nuclear e do estado sólido, trabalhar com valores na ordem do Joule torna-se inconveniente devido à pequenez extrema das energias envolvidas no nível de partículas subatômicas. Por esse motivo, adota-se rotineiramente a unidade especial de energia denominada **elétron-volt** (símbolo $\\text{eV}$).

Define-se $1\\text{ elétron-volt (eV)}$ como a quantidade exata de energia cinética adquirida (ou de trabalho eletrostático realizado) por uma partícula portadora da carga elementar fundamental $e$ ($e \\approx 1{,}602 \\times 10^{-19}\\text{ C}$, como um elétron ou um próton) ao ser acelerada livremente através de uma diferença de potencial de exatamente $1\\text{ Volt}$ (Tipler; Mosca, 2019, p. 648):

$$\\tau = q \\cdot U \\implies 1\\text{ eV} = (1{,}602 \\times 10^{-19}\\text{ C}) \\cdot (1\\text{ V}) = 1{,}602 \\times 10^{-19}\\text{ J}$$

Seus múltiplos mais habituais incluem o quiloelétron-volt ($1\\text{ keV} = 10^3\\text{ eV} = 1{,}602 \\times 10^{-16}\\text{ J}$), o megaelétron-volt ($1\\text{ MeV} = 10^6\\text{ eV} = 1{,}602 \\times 10^{-13}\\text{ J}$) e o gigaelétron-volt ($1\\text{ GeV} = 10^9\\text{ eV} = 1{,}602 \\times 10^{-10}\\text{ J}$).

---

### 3. Sentido do Movimento Espontâneo de Cargas Livres

Uma das regras físicas mais determinantes para a compreensão de circuitos elétricos, descargas atmosféricas e funcionamento de tubos de raios catódicos diz respeito ao comportamento espontâneo de partículas eletrizadas livres inseridas em um campo elétrico.

Consideremos uma partícula carregada que é abandonada em repouso no interior de um campo eletrostático, sujeita unicamente à ação da força elétrica. Por repouso inicial, sua energia cinética inicial é nula ($E_{c,\\text{inicial}} = 0$). Pelo Teorema da Energia Cinética, o trabalho da força resultante que atua sobre ela deve ser estritamente positivo para que ela adquira velocidade e energia cinética: $\\tau_{AB} = \\Delta E_c > 0$.

Analisando a equação do trabalho $\\tau_{AB} = q \\cdot (V_A - V_B) > 0$, deduzem-se imediatamente dois comportamentos antagônicos dependentes exclusivamente do sinal algébrico da carga de prova $q$:

1. **Cargas Elétricas Positivas ($q > 0$):**
   Para que o produto $q \\cdot (V_A - V_B)$ seja estritamente positivo com $q > 0$, é matematicamente mandatória a condição:
   $$V_A - V_B > 0 \\implies V_A > V_B$$
   Portanto, **cargas elétricas positivas livres abandonadas em repouso movem-se espontaneamente no sentido de potenciais elétricos decrescentes** (de pontos de maior potencial para pontos de menor potencial). Como as linhas de força do campo elétrico sempre apontam na direção do potencial decrescente, conclui-se que as cargas positivas deslocam-se espontaneamente **a favor das linhas de força** (Ramalho; Ferraro; Toledo, 2015, p. 92).

2. **Cargas Elétricas Negativas ($q < 0$):**
   Para que o produto $q \\cdot (V_A - V_B)$ seja estritamente positivo com $q < 0$, a diferença de potenciais deve ser negativa, o que exige:
   $$V_A - V_B < 0 \\implies V_A < V_B$$
   Portanto, **cargas elétricas negativas livres abandonadas em repouso movem-se espontaneamente no sentido de potenciais elétricos crescentes** (de pontos de menor potencial para pontos de maior potencial). Em termos vetoriais, as cargas negativas deslocam-se espontaneamente **em sentido contrário ao das linhas de força do campo elétrico** (Halliday; Resnick; Walker, 2016, p. 71).

#### O Princípio Universal da Mínima Energia Potencial

Embora cargas positivas e negativas migrem para potenciais elétricos em direções opostas, ambos os movimentos satisfazem a um mesmo princípio termodinâmico e mecânico fundamental da natureza: **em qualquer movimento espontâneo sob forças conservativas, a energia potencial do sistema diminui**:

$$\\tau_{AB} > 0 \\implies -\\Delta E_p > 0 \\implies \\Delta E_p < 0$$

Tanto a carga positiva (ao mover-se de um $V$ mais alto para um $V$ mais baixo) quanto a carga negativa (ao mover-se de um $V$ mais baixo para um $V$ mais alto) reduzem sua energia potencial elétrica $E_p$, transformando-a integralmente em energia cinética (Nussenzveig, 2015, p. 47).

---

### 4. Relação Fundamental no Campo Elétrico Uniforme: $U = E \\cdot d$

Uma das aplicações analíticas mais frequentes e práticas na física clássica ocorre no domínio do **Campo Elétrico Uniforme (CEU)**. Recordemos que um campo é denominado uniforme quando o vetor campo elétrico $\\vec{E}$ apresenta rigorosamente o mesmo módulo, a mesma direção e o mesmo sentido em todos os pontos do espaço delimitado.

No interior de um CEU, uma carga puntiforme $q$ sofre a ação de uma força eletrostática $\\vec{F}_e = q \\cdot \\vec{E}$, que é estritamente constante em módulo, direção e sentido ao longo de todo o espaço.

#### Dedução Analítica da Relação $U = E \\cdot d$

Consideremos dois pontos $A$ e $B$ situados em um CEU de intensidade $E$. Suponhamos que o segmento retilíneo orientado de $A$ para $B$ seja percorrido no mesmo sentido das linhas de força do campo, com uma distância de separação retilínea $d$ (Alvarenga; Máximo, 2018, p. 290).

Pela definição clássica do trabalho de uma força mecânica constante ao longo de um deslocamento retilíneo paralelo:
$$\\tau_{AB} = F_e \\cdot d \\cdot \\cos(0^\\circ) = (q \\cdot E) \\cdot d$$

Por outro lado, a definição geral de trabalho eletrostático em função da diferença de potencial elétrico dita:
$$\\tau_{AB} = q \\cdot U_{AB} = q \\cdot (V_A - V_B)$$

Igualando rigorosamente as duas expressões deduzidas para o trabalho $\\tau_{AB}$:
$$q \\cdot (V_A - V_B) = q \\cdot E \\cdot d$$

Cancelando a magnitude escalar da carga de prova $q$ em ambos os membros da igualdade, obtém-se a consagrada relação:

$$V_A - V_B = E \\cdot d \\iff U_{AB} = E \\cdot d$$

#### Condições Geométricas Obrigatórias e a Projeção Efetiva da Distância

É fundamental sublinhar a restrição espacial contida nessa relação. O parâmetro $d$ presente na fórmula $U = E \\cdot d$ **não representa necessariamente a distância linear percorrida pela partícula**, mas sim a **distância geométrica medida paralelamente às linhas de força do campo elétrico** (ou a distância ortogonal entre os planos equipotenciais que contêm os pontos $A$ e $B$) (Sears et al., 2016, p. 757).

Se uma partícula desloca-se entre dois pontos $A$ e $C$ por um segmento de reta de comprimento $L$ que forma um ângulo $\\theta$ com as linhas de força, a projeção do vetor deslocamento na direção das linhas de campo é dada por $d = L \\cdot \\cos\\theta$. O trabalho da força elétrica será:
$$\\tau_{AC} = q \\cdot E \\cdot L \\cdot \\cos\\theta = q \\cdot E \\cdot d = q \\cdot (V_A - V_C)$$

Se o deslocamento for estritamente perpendicular às linhas de força do campo ($\\theta = 90^\\circ$), temos $\\cos(90^\\circ) = 0$, resultando em $d = 0$, $U = 0$ e trabalho identicamente nulo ($\\tau = 0$).

#### Nova Interpretação Dimensional para a Intensidade do Campo Elétrico

Isolando o módulo do campo elétrico na equação $U = E \\cdot d$, temos:

$$E = \\frac{U}{d}$$

Essa formulação permite expressar o campo elétrico como a taxa de variação espacial da diferença de potencial por unidade de distância ao longo das linhas de força. Em decorrência direta disso, o campo elétrico pode ser mensurado no SI em **Volts por metro (V/m)**, constituindo uma unidade equivalente e intercambiável ao **Newton por Coulomb (N/C)**:

$$1\\text{ V/m} = \\frac{1\\text{ J/C}}{\\text{m}} = \\frac{1\\text{ N}\\cdot\\text{m}}{\\text{C}\\cdot\\text{m}} = 1\\text{ N/C}$$

Essa equivalência dimensional confirma a profunda coerência analítica entre a formulação mecânica da força por unidade de carga e a formulação energética do gradiente de potencial elétrico.

---

### 5. Superfícies Equipotenciais: Definição, Propriedades e Morfologia Espacial

Denomina-se **superfície equipotencial** a toda superfície imaginária ou real no espaço cujos pontos apresentam rigorosamente o mesmo valor numérico de potencial eletrostático (Tipler; Mosca, 2019, p. 646). Em termos matemáticos:

$$\\text{Se } P_1, P_2 \\in \\mathcal{S}_{\\text{equipotencial}} \\implies V(P_1) = V(P_2) = V_0 = \\text{constante}$$

A partir dessa definição primária, derivam-se propriedades físicas cruciais que ditam o comportamento dos campos eletrostáticos e a cartografia dessas superfícies.

#### Propriedade 1: O Trabalho Nulo ao Longo de uma Superfície Equipotencial

Se uma carga elétrica de prova $q$ é deslocada entre quaisquer dois pontos arbitrários $A$ e $B$ pertencentes à mesmíssima superfície equipotencial, o trabalho realizado pela força eletrostática sobre essa carga é estritamente nulo:

$$\\tau_{AB} = q \\cdot (V_A - V_B) = q \\cdot (V_0 - V_0) = q \\cdot 0 = 0$$

Essa nulidade é absoluta e independe por completo da complexidade, curvatura ou comprimento da trajetória executada sobre a superfície equipotencial (Halliday; Resnick; Walker, 2016, p. 70).

#### Propriedade 2: Ortogonalidade Estrita entre Linhas de Força e Superfícies Equipotenciais

Uma das propriedades geométricas mais belas e fundamentais da eletrostática afirma que: **as linhas de força de um campo eletrostático são sempre perpendiculares (ortogonais) às superfícies equipotenciais em todos os pontos do espaço**.

Essa propriedade pode ser deduzida por um argumento lógico irrefutável ao nível do Ensino Médio:
1. Consideremos uma carga de prova $q$ que sofre um deslocamento elementar $\\Delta \\vec{s}$ tangente a uma superfície equipotencial.
2. Como os pontos inicial e final pertencem à mesma superfície equipotencial, o trabalho da força eletrostática deve ser nulo: $\\tau = 0$.
3. Por definição mecânica, o trabalho é expresso pelo produto escalar da força pelo deslocamento: $\\tau = F_e \\cdot \\Delta s \\cdot \\cos\\theta = 0$, onde $\\theta$ é o ângulo formado entre a força elétrica $\\vec{F}_e$ e a reta tangente à superfície.
4. Supondo que existe campo elétrico no local ($E \\ne 0 \\implies F_e = qE \\ne 0$) e que houve deslocamento real ($\\Delta s \\ne 0$), a única solução matemática possível para anular o produto é:
   $$\\cos\\theta = 0 \\implies \\theta = 90^\\circ$$
5. Como a força elétrica $\\vec{F}_e$ tem a mesma direção da reta suporte do vetor campo elétrico $\\vec{E}$, conclui-se obrigatoriamente que **o vetor campo elétrico $\\vec{E}$ é perpendicular à superfície equipotencial naquele ponto** (Nussenzveig, 2015, p. 50).

Se as linhas de campo não fossem ortogonais às equipotenciais, haveria uma componente não nula do campo elétrico paralela à superfície. Essa componente tangencial realizaria trabalho sobre cargas em movimento na superfície e faria com que o potencial variasse de ponto a ponto, contradizendo frontalmente a definição de equipotencial.

#### Propriedade 3: Sentido das Linhas de Força e o Perfil de Potencial

As linhas de força de qualquer campo eletrostático apontam sempre das superfícies equipotenciais de maior potencial elétrico para as superfícies equipotenciais de menor potencial elétrico. As linhas de campo funcionam como as linhas de maior declive em um mapa topográfico, indicando a rota de queda máxima do potencial no espaço tridimensional (Sears et al., 2016, p. 760).

#### Morfologia Espacial em Configurações Clássicas

1. **Carga Puntiforme Isolada ($Q$):**
   O potencial elétrico gerado por uma carga puntiforme no vácuo a uma distância radial $r$ é dado por $V(r) = \\frac{k_0 \\cdot Q}{r}$. Como o potencial depende unicamente da distância radial $r$, todos os pontos situados à mesma distância do centro da carga compartilham o mesmo potencial.
   Portanto, **as superfícies equipotenciais de uma carga puntiforme isolada são cascas esféricas concêntricas** centradas na carga elétrica geradora. As linhas de força são semirretas radiais retilíneas que cruzam essas esferas concêntricas formando ângulos rigorosos de $90^\\circ$ em qualquer ponto de interseção. À medida que o raio $r$ aumenta, o campo elétrico enfraquece com $1/r^2$; consequentemente, as cascas esféricas correspondentes a degraus iguais de potencial ($\\Delta V$ constante) tornam-se cada vez mais afastadas umas das outras no espaço (Ramalho; Ferraro; Toledo, 2015, p. 96).

2. **Campo Elétrico Uniforme (CEU):**
   Em um campo elétrico uniforme cujas linhas de força são retas paralelas e equiespaçadas, as superfícies que formam $90^\\circ$ com essas linhas são **planos paralelos entre si**.
   Como a intensidade $E$ é constante em todo o domínio, da relação $U = E \\cdot d$ resulta que $d = \\frac{\\Delta V}{E}$. Isso significa que os planos equipotenciais correspondentes a intervalos sucessivos de mesma ddp (por exemplo, planos separados de $10\\text{ V}$ em $10\\text{ V}$) são **rigorosamente equidistantes** entre si no espaço (Alvarenga; Máximo, 2018, p. 292).

3. **Dipolo Elétrico (+Q e -Q):**
   No caso de duas cargas de mesma intensidade e sinais contrários separadas por uma distância fixa, as superfícies equipotenciais próximas a cada carga assemelham-se a esferas distorcidas (ovoides). No plano mediatriz que divide simetricamente o segmento que une as duas partículas, as contribuições escalares de potencial se anulam exatamente: $V = \\frac{k_0 Q}{d_1} + \\frac{k_0 (-Q)}{d_1} = 0$.
   Portanto, **o plano mediatriz equatorial de um dipolo elétrico é uma superfície equipotencial perfeitamente plana de potencial nulo ($V = 0$)**, sendo cortado perpendicularmente pelas linhas de força axiais do dipolo (Halliday; Resnick; Walker, 2016, p. 73).

4. **Condutores em Equilíbrio Eletrostático:**
   Em qualquer condutor elétrico (seja maciço ou oco) que atinge o equilíbrio eletrostático, os elétrons livres redistribuem-se na superfície externa de tal forma que o campo elétrico no seu interior é identicamente nulo ($E_{\\text{int}} = 0$). Como o campo interno é nulo, não há trabalho realizado pela força elétrica entre quaisquer dois pontos do condutor: $\\tau_{AB} = 0 \\implies V_A = V_B$.
   Portanto, **todo o volume de um condutor em equilíbrio eletrostático é uma região equipotencial, e sua superfície externa constitui uma superfície equipotencial única**. O vetor campo elétrico imediatamente fora do condutor é rigorosamente ortogonal à superfície externa metálica em cada ponto (Tipler; Mosca, 2019, p. 650).

---

### 6. Princípio da Conservação da Energia Mecânica em Fenômenos Eletrostáticos

Quando partículas carregadas (como elétrons, prótons ou íons) deslocam-se no vácuo sob a influência de campos eletrostáticos estáticos na ausência de forças dissipativas (como resistência do ar ou atrito mecânico), a energia mecânica total do sistema ($E_m$) permanece rigorosamente conservada (Ramalho; Ferraro; Toledo, 2015, p. 98).

A energia mecânica total é a soma da energia cinética da partícula ($E_c = \\frac{1}{2}m v^2$) com a energia potencial eletrostática armazenada no sistema ($E_p = q \\cdot V$):

$$E_m = E_c + E_p = \\text{constante} \\implies E_{mA} = E_{mB}$$

$$\\frac{1}{2}m v_A^2 + q \\cdot V_A = \\frac{1}{2}m v_B^2 + q \\cdot V_B$$

Reorganizando analiticamente os termos energéticos da equação:

$$\\frac{1}{2}m v_B^2 - \\frac{1}{2}m v_A^2 = q \\cdot V_A - q \\cdot V_B = q \\cdot (V_A - V_B)$$

$$\\Delta E_c = \\tau_{AB} = q \\cdot U_{AB}$$

Essa equação estabelece a equivalência matemática formal entre o **Teorema da Energia Cinética** e a definição eletrostática de trabalho em termos de diferença de potencial. 

#### Dispositivos Aceleradores: O Canhão Eletrostático de Partículas

Uma das aplicações tecnológicas mais consagradas desse balanço energético reside nos **canhões de elétrons** (utilizados em microscópios eletrônicos, espectrômetros de massa e equipamentos hospitalares de radioterapia).

Em um canhão eletrostático, elétrons inicialmente emitidos do repouso ($v_A = 0$) a partir de um cátodo metálico aquecido mantido em potencial $V_A$ são acelerados em direção a um ânodo perfurado mantido a um potencial mais elevado $V_B$ ($V_B > V_A$), estabelecendo uma diferença de potencial aceleradora $U = V_B - V_A > 0$.

A energia cinética final adquirida pelo elétron ao atravessar o orifício do ânodo é:

$$\\frac{1}{2}m_e v_B^2 = |q| \\cdot U = e \\cdot U$$

Isolando a velocidade escalar final $v_B$:

$$v_B = \\sqrt{\\frac{2 \\cdot e \\cdot U}{m_e}}$$

Essa expressão quantitativa permite aos engenheiros e cientistas controlar a velocidade terminal de feixes subatômicos com extrema precisão variando unicamente a voltagem fornecida pela fonte de alta tensão (Brasil, 2018, p. 557).

---

## Exemplos (Na Prática)

A consolidação dos princípios teóricos acima expostos requer a análise de situações-problema resolvidas passo a passo, articulando as deduções conceituais com aplicações numéricas rigorosas.

### Exemplo 1: Trabalho em Trajetória Curvilínea Arbitrária e Independência do Percurso

**Enunciado Teórico-Conceitual:**
Em uma região de vácuo, estabelece-se um campo eletrostático estático que determina três superfícies equipotenciais planas paralelas, identificadas pelos seguintes potenciais elétricos:
- Superfície $S_1$: $V_1 = +240\\text{ V}$
- Superfície $S_2$: $V_2 = +150\\text{ V}$
- Superfície $S_3$: $V_3 = +40\\text{ V}$

Uma partícula puntiforme portadora de carga elétrica positiva $q = +2{,}5 \\times 10^{-6}\\text{ C}$ ($2{,}5\\,\\mu\\text{C}$) é deslocada entre pontos dessas superfícies por meio de três percursos distintos:
1. **Percurso I:** Em linha reta do ponto $A$ (situado sobre a superfície $S_1$) até o ponto $B$ (situado sobre a superfície $S_3$), percorrendo uma distância linear de $12{,}0\\text{ cm}$.
2. **Percurso II:** Por uma trajetória curvilínea sinuosa e complexa que parte de $A$, cruza a superfície $S_2$, atinge um ponto intermediário distante de potencial $V_2$, faz laços no espaço com extensão total de $45{,}0\\text{ cm}$ e finalmente chega ao mesmo ponto final $B$ sobre $S_3$.
3. **Percurso III:** Por uma trajetória fechada que parte do ponto $A$ em $S_1$, passa por múltiplos pontos intermediários em $S_2$ e $S_3$, e retorna exatamente ao ponto de partida $A$.

Determine o trabalho realizado pela força eletrostática em cada um dos três percursos e demonstre analiticamente a propriedade conservativa da interação.

**Resolução Passo a Passo:**

- **Análise do Percurso I (Trajetória retilínea de $A$ a $B$):**
  - Identificação dos potenciais nos pontos extremos: $V_A = V_1 = +240\\text{ V}$ e $V_B = V_3 = +40\\text{ V}$.
  - Cálculo da diferença de potencial entre a partida e a chegada:
    $$U_{AB} = V_A - V_B = 240\\text{ V} - 40\\text{ V} = +200\\text{ V}$$
  - Aplicação da fórmula do trabalho da força elétrica:
    $$\\tau_{\\text{I}} = q \\cdot (V_A - V_B) = (2{,}5 \\times 10^{-6}\\text{ C}) \\cdot (200\\text{ V}) = +5{,}0 \\times 10^{-4}\\text{ J}$$
  - Como $\\tau_{\\text{I}} > 0$, trata-se de um trabalho motor: o campo elétrico realizou trabalho positivo espontâneo impulsionando a carga positiva para o potencial menor, reduzindo sua energia potencial em $5{,}0 \\times 10^{-4}\\text{ J}$.

- **Análise do Percurso II (Trajetória curvilínea sinuosa extensa de $A$ a $B$):**
  - Devido à natureza conservativa do campo eletrostático, o trabalho mecânico realizado pela força elétrica independe por completo da extensão métrica percorrida ($45{,}0\\text{ cm}$) ou da geometria espacial do caminho (Halliday; Resnick; Walker, 2016, p. 69).
  - O cálculo depende estrita e exclusivamente do potencial do ponto inicial ($A$) e do ponto final ($B$):
    $$\\tau_{\\text{II}} = q \\cdot (V_A - V_B) = (2{,}5 \\times 10^{-6}\\text{ C}) \\cdot (240\\text{ V} - 40\\text{ V}) = +5{,}0 \\times 10^{-4}\\text{ J}$$
  - Constatação: $\\tau_{\\text{I}} = \\tau_{\\text{II}} = +5{,}0 \\times 10^{-4}\\text{ J}$. Esse resultado comprova quantitativamente a independência da trajetória.

- **Análise do Percurso III (Trajetória fechada completa $A \\to \\dots \\to A$):**
  - Como os pontos inicial e final coincidem no mesmo ponto geométrico $A$, os potenciais inicial e final são idênticos: $V_{\\text{inicial}} = V_A$ e $V_{\\text{final}} = V_A$.
  - A diferença de potencial associada ao ciclo fechado é:
    $$U_{\\text{ciclo}} = V_A - V_A = 0\\text{ V}$$
  - O trabalho resultante é:
    $$\\tau_{\\text{III}} = q \\cdot (V_A - V_A) = (2{,}5 \\times 10^{-6}\\text{ C}) \\cdot (0\\text{ V}) = 0\\text{ J}$$
  - Esse resultado confirma o segundo postulado formal das forças conservativas: a circulação de uma força conservativa ao longo de qualquer caminho fechado é identicamente nula.

---

### Exemplo 2: Determinação de Campo Elétrico, DDP e Trabalho em Placas Paralelas

**Enunciado Teórico-Conceitual:**
Duas placas condutoras metálicas, planas e paralelas, estão fixadas horizontalmente no vácuo, separadas por uma distância vertical de $d_{\\text{total}} = 10{,}0\\text{ cm} = 0{,}100\\text{ m}$. Entre as placas é mantida uma diferença de potencial constante de $U = 500\\text{ V}$ por meio de uma fonte de tensão contínua, estando a placa superior eletrizada positivamente (potencial $V_{\\text{sup}} = +500\\text{ V}$) e a placa inferior aterrada (potencial $V_{\\text{inf}} = 0\\text{ V}$). Despreze os efeitos de borda nas extremidades das placas.

No interior desse Campo Elétrico Uniforme, considere dois pontos:
- Ponto $M$: situado a $2{,}0\\text{ cm}$ da placa positiva superior.
- Ponto $N$: situado a $7{,}0\\text{ cm}$ da placa positiva superior, porém deslocado horizontalmente de $6{,}0\\text{ cm}$ em relação à linha vertical que passa por $M$.

Uma partícula de teste portadora de carga negativa $q = -1{,}5 \\times 10^{-6}\\text{ C}$ ($-1{,}5\\,\\mu\\text{C}$) é deslocada do ponto $M$ para o ponto $N$.
Pede-se:
a) A intensidade do vetor campo elétrico uniforme $\\vec{E}$ entre as placas.
b) Os potenciais eletrostáticos absolutos dos pontos $M$ e $N$.
c) O trabalho da força eletrostática no deslocamento da carga de $M$ até $N$, analisando seu significado físico.

**Resolução Passo a Passo:**

- **Item (a): Cálculo da intensidade do vetor campo elétrico $\\vec{E}$:**
  - Em um campo uniforme entre placas condutoras paralelas ideais, aplica-se a relação fundamental:
    $$U = E \\cdot d_{\\text{total}} \\implies E = \\frac{U}{d_{\\text{total}}}$$
  - Substituindo os valores numéricos fornecidos:
    $$E = \\frac{500\\text{ V}}{0{,}100\\text{ m}} = 5000\\text{ V/m} = 5{,}0 \\times 10^3\\text{ N/C}$$
  - O vetor campo elétrico é vertical, aponta de cima para baixo (da placa positiva para a placa negativa) e possui módulo de $5000\\text{ V/m}$ em todos os pontos internos entre as placas.

- **Item (b): Determinação dos potenciais nos pontos $M$ e $N$:**
  - As linhas de campo descem verticalmente da placa superior para a inferior. À medida que descemos uma distância $y$ a partir da placa positiva ($V_{\\text{sup}} = 500\\text{ V}$), o potencial elétrico decai linearmente conforme a relação $V(y) = V_{\\text{sup}} - E \\cdot y$.
  - Para o ponto $M$ ($y_M = 2{,}0\\text{ cm} = 0{,}020\\text{ m}$):
    $$V_M = V_{\\text{sup}} - E \\cdot y_M = 500\\text{ V} - (5000\\text{ V/m} \\cdot 0{,}020\\text{ m}) = 500\\text{ V} - 100\\text{ V} = +400\\text{ V}$$
  - Para o ponto $N$ ($y_N = 7{,}0\\text{ cm} = 0{,}070\\text{ m}$):
    Note que a coordenada horizontal de $6{,}0\\text{ cm}$ não altera o potencial, pois o deslocamento horizontal ocorre paralelamente aos planos equipotenciais, nos quais o potencial é rigorosamente constante (Sears et al., 2016, p. 759).
    $$V_N = V_{\\text{sup}} - E \\cdot y_N = 500\\text{ V} - (5000\\text{ V/m} \\cdot 0{,}070\\text{ m}) = 500\\text{ V} - 350\\text{ V} = +150\\text{ V}$$
  - Portanto, $V_M = +400\\text{ V}$ e $V_N = +150\\text{ V}$.

- **Item (c): Cálculo do trabalho da força elétrica $\\tau_{MN}$ e análise física:**
  - A diferença de potencial entre $M$ e $N$ é:
    $$U_{MN} = V_M - V_N = 400\\text{ V} - 150\\text{ V} = +250\\text{ V}$$
  - Aplicando a equação mestra com o sinal algébrico correto da carga ($q = -1{,}5 \\times 10^{-6}\\text{ C}$):
    $$\\tau_{MN} = q \\cdot (V_M - V_N) = (-1{,}5 \\times 10^{-6}\\text{ C}) \\cdot (+250\\text{ V}) = -3{,}75 \\times 10^{-4}\\text{ J}$$
  - **Interpretação Física Rigorosa:**
    O trabalho resultante é negativo ($\\tau_{MN} < 0$), classificando-se como **trabalho resistente**. Como a carga é negativa, o campo elétrico vertical voltado para baixo exerce sobre ela uma força orientada para cima (atração pela placa positiva superior e repulsão pela placa inferior). Ao deslocar a carga para baixo (em direção ao ponto $N$, de menor potencial), o deslocamento foi oposto ao sentido da força elétrica exercida pelo campo.
    Consequentemente, a energia potencial elétrica da carga negativa aumentou em $3{,}75 \\times 10^{-4}\\text{ J}$. Para realizar esse transporte sem alterar a energia cinética da partícula, um agente mecânico externo precisou exercer uma força e realizar um trabalho positivo compensatório de $+3{,}75 \\times 10^{-4}\\text{ J}$ contra o campo.

---

### Exemplo 3: Balanço Energético e Canhão de Elétrons em Tubo de Vácuo

**Enunciado Teórico-Conceitual:**
No cátodo de um tubo de raios catódicos experimental mantido sob vácuo de alta pureza, elétrons livres são liberados por efeito termoiônico praticamente a partir do repouso ($v_0 \\approx 0\\text{ m/s}$). O cátodo metálico encontra-se conectado ao polo de potencial nulo ($V_C = 0\\text{ V}$), enquanto o ânodo acelerador perfurado encontra-se polarizado a um potencial positivo de $V_A = +1800\\text{ V}$ ($1{,}80\\text{ kV}$).
Dados físicos fundamentais do elétron:
- Carga do elétron: $q_e = -e = -1{,}602 \\times 10^{-19}\\text{ C}$
- Massa inercial de repouso do elétron: $m_e = 9{,}109 \\times 10^{-31}\\text{ kg}$

Pede-se:
a) O trabalho realizado pela força eletrostática sobre um elétron desde o cátodo até o orifício do ânodo, expresso em Joules ($\\text{J}$) e em elétron-volts ($\\text{eV}$).
b) A velocidade escalar final $v_e$ com que o elétron emerge através do orifício do ânodo.
c) Avaliar a fração percentual que essa velocidade representa em relação à velocidade da luz no vácuo ($c \\approx 3{,}00 \\times 10^8\\text{ m/s}$), discutindo a validade do tratamento clássico não relativístico.

**Resolução Passo a Passo:**

- **Item (a): Cálculo do trabalho da força eletrostática:**
  - A diferença de potencial percorrida pelo elétron do ponto inicial $C$ ao ponto final $A$ é:
    $$U_{CA} = V_C - V_A = 0\\text{ V} - 1800\\text{ V} = -1800\\text{ V}$$
  - Calculando o trabalho mecânico em Joules:
    $$\\tau_{CA} = q_e \\cdot (V_C - V_A) = (-1{,}602 \\times 10^{-19}\\text{ C}) \\cdot (-1800\\text{ V})$$
    $$\\tau_{CA} = +2{,}884 \\times 10^{-16}\\text{ J}$$
  - Conversão direta para a unidade elétron-volt:
    Por definição, como a carga acelerada tem magnitude de $1\\,e$ e a diferença de potencial escalar percorrida em sentido acelerador tem módulo de $1800\\text{ V}$:
    $$\\tau_{CA} = 1800\\text{ eV} = 1{,}80\\text{ keV}$$
  - O trabalho é positivo (motor), indicando ganho efetivo de energia mecânica de movimento.

- **Item (b): Determinação da velocidade terminal $v_e$:**
  - Aplicando o Princípio da Conservação da Energia Mecânica no vácuo (Teorema da Energia Cinética):
    $$\\Delta E_c = \\tau_{CA} \\implies E_{cA} - E_{cC} = \\tau_{CA}$$
  - Como o elétron parte do repouso no cátodo, $E_{cC} = 0$:
    $$\\frac{1}{2}m_e v_e^2 = \\tau_{CA} \\implies v_e = \\sqrt{\\frac{2 \\cdot \\tau_{CA}}{m_e}}$$
  - Inserindo os dados numéricos no SI:
    $$v_e = \\sqrt{\\frac{2 \\cdot (2{,}8836 \\times 10^{-16}\\text{ J})}{9{,}109 \\times 10^{-31}\\text{ kg}}} = \\sqrt{\\frac{5{,}7672 \\times 10^{-16}}{9{,}109 \\times 10^{-31}}} = \\sqrt{6{,}3313 \\times 10^{14}}$$
    $$v_e \\approx 2{,}516 \\times 10^7\\text{ m/s} \\approx 2{,}52 \\times 10^7\\text{ m/s}$$

- **Item (c): Avaliação da fração em relação à velocidade da luz e limite de validade:**
  - Calculando a razão $\\beta = \\frac{v_e}{c}$:
    $$\\beta = \\frac{2{,}516 \\times 10^7\\text{ m/s}}{3{,}00 \\times 10^8\\text{ m/s}} \\approx 0{,}0839 \\implies 8{,}39\\%$$
  - **Discussão Epistemológica e Pedagógica:**
    Na física relativística de Einstein, os efeitos de dilatação temporal e correção de massa tornam-se mensuráveis quando a velocidade ultrapassa aproximadamente $10\\%$ da velocidade da luz ($\\beta > 0{,}10$). Como a velocidade obtida representa cerca de $8{,}4\\%$ de $c$, o fator de Lorentz correspondente $\\gamma = \\frac{1}{\\sqrt{1 - \\beta^2}} = \\frac{1}{\\sqrt{1 - (0{,}0839)^2}} \\approx 1{,}0035$ difere da unidade por apenas $0{,}35\\%$. Portanto, a mecânica clássica newtoniana e a conservação da energia escalar não relativística fornecem uma aproximação de altíssima precisão para o problema abordado (Tipler; Mosca, 2019, p. 652).

---

### Exemplo 4: Superfícies Equipotenciais Esféricas Concéntricas de uma Carga Puntiforme

**Enunciado Teórico-Conceitual:**
No vácuo absoluto ($k_0 = 8{,}99 \\times 10^9\\text{ N}\\cdot\\text{m}^2/\\text{C}^2 \\approx 9{,}0 \\times 10^9\\text{ N}\\cdot\\text{m}^2/\\text{C}^2$), uma carga puntiforme positiva fixa $Q = +6{,}0 \\times 10^{-6}\\text{ C}$ ($+6{,}0\\,\\mu\\text{C}$) encontra-se posicionada na origem das coordenadas. Em torno dessa carga, traçam-se duas cascas esféricas equipotenciais concêntricas:
- Superfície $S_1$ de raio $r_1 = 0{,}30\\text{ m}$
- Superfície $S_2$ de raio $r_2 = 0{,}90\\text{ m}$

Considere três pontos geométricos de interesse:
- Ponto $P_1$: localizado na superfície $S_1$ sobre o semi-eixo $+x$.
- Ponto $P_2$: localizado na superfície $S_2$ sobre o semi-eixo $+x$.
- Ponto $P_3$: localizado na mesma superfície $S_2$, porém sobre o semi-eixo $+y$ (formando $90^\\circ$ no espaço com $P_2$ em relação ao centro).

Uma carga de prova pontual $q = +4{,}0 \\times 10^{-9}\\text{ C}$ ($+4{,}0\\text{ nC}$) é submetida a três deslocamentos sucessivos:
a) Do ponto $P_1$ para o ponto $P_2$.
b) Do ponto $P_2$ para o ponto $P_3$ sobre a calota da casca $S_2$.
c) Do ponto $P_1$ diretamente para o ponto $P_3$ por uma reta transversal.

Determine o potencial em cada superfície, calcule o trabalho da força elétrica em cada deslocamento e verifique a coerência das propriedades de ortogonalidade e conservação.

**Resolução Passo a Passo:**

- **Etapa 1: Determinação dos potenciais das cascas equipotenciais:**
  - O potencial eletrostático gerado por uma carga pontual no vácuo adota o referencial padrão no infinito ($V(\\infty) = 0$):
    $$V(r) = \\frac{k_0 \\cdot Q}{r}$$
  - Para qualquer ponto situado sobre a casca esférica $S_1$ ($r = r_1 = 0{,}30\\text{ m}$):
    $$V(S_1) = V(P_1) = \\frac{(9{,}0 \\times 10^9) \\cdot (6{,}0 \\times 10^{-6})}{0{,}30} = \\frac{5{,}4 \\times 10^4}{0{,}30} = +180000\\text{ V} = +180\\text{ kV}$$
  - Para qualquer ponto situado sobre a casca esférica $S_2$ ($r = r_2 = 0{,}90\\text{ m}$):
    $$V(S_2) = V(P_2) = V(P_3) = \\frac{(9{,}0 \\times 10^9) \\cdot (6{,}0 \\times 10^{-6})}{0{,}90} = \\frac{5{,}4 \\times 10^4}{0{,}90} = +60000\\text{ V} = +60\\text{ kV}$$
  - Como $P_2$ e $P_3$ pertencem à mesma esfera de raio $0{,}90\\text{ m}$, concluímos rigorosamente que $V(P_2) = V(P_3) = +60\\text{ kV}$.

- **Etapa 2: Cálculo do trabalho de $P_1$ até $P_2$ (deslocamento radial de afastamento):**
  - Diferença de potencial percorrida:
    $$U_{P_1 \\to P_2} = V(P_1) - V(P_2) = 180000\\text{ V} - 60000\\text{ V} = +120000\\text{ V} = +120\\text{ kV}$$
  - Trabalho da força elétrica:
    $$\\tau_{P_1 \\to P_2} = q \\cdot (V(P_1) - V(P_2)) = (4{,}0 \\times 10^{-9}\\text{ C}) \\cdot (120000\\text{ V}) = +4{,}8 \\times 10^{-4}\\text{ J}$$
  - Análise: Como ambas as cargas são positivas ($Q > 0$ e $q > 0$), ocorre repulsão eletrostática mútua. Ao se afastar da fonte, a carga de prova se move espontaneamente a favor da força de repulsão radial do campo, gerando um trabalho motor positivo e liberando energia potencial.

- **Etapa 3: Cálculo do trabalho de $P_2$ até $P_3$ (deslocamento na mesma equipotencial):**
  - Como os pontos $P_2$ e $P_3$ pertencem à mesma superfície equipotencial $S_2$, temos $V(P_2) = V(P_3)$:
    $$U_{P_2 \\to P_3} = V(P_2) - V(P_3) = 60000\\text{ V} - 60000\\text{ V} = 0\\text{ V}$$
  - O trabalho da força eletrostática é:
    $$\\tau_{P_2 \\to P_3} = q \\cdot (V(P_2) - V(P_3)) = (4{,}0 \\times 10^{-9}\\text{ C}) \\cdot (0\\text{ V}) = 0\\text{ J}$$
  - Análise: Em qualquer ponto sobre a esfera de raio $r_2$, o vetor campo elétrico é puramente radial (apontando para fora da esfera), enquanto qualquer deslocamento sobre a superfície da esfera é puramente tangencial (ortogonal ao raio). Como $\\vec{E} \\perp \\Delta \\vec{s}$ em todos os instantes, o produto escalar $\\vec{F}_e \\cdot \\Delta \\vec{s}$ é identicamente zero, provando que não há trabalho executado sobre a mesma equipotencial.

- **Etapa 4: Cálculo do trabalho de $P_1$ até $P_3$ (deslocamento transversal oblíquo):**
  - Pelo princípio da independência da trajetória:
    $$\\tau_{P_1 \\to P_3} = q \\cdot (V(P_1) - V(P_3)) = (4{,}0 \\times 10^{-9}\\text{ C}) \\cdot (180000\\text{ V} - 60000\\text{ V}) = +4{,}8 \\times 10^{-4}\\text{ J}$$
  - Observe que $\\tau_{P_1 \\to P_3} = \\tau_{P_1 \\to P_2} + \\tau_{P_2 \\to P_3} = 4{,}8 \\times 10^{-4}\\text{ J} + 0 = 4{,}8 \\times 10^{-4}\\text{ J}$. A demonstração é completa e consistente.

---

## Erros Comuns

A tabela a seguir sistematiza os principais equívocos conceituais e operacionais identificados em avaliações nacionais e vestibulares no estudo de trabalho eletrostático, ddp e equipotenciais, apresentando o diagnóstico físico e a intervenção lógica corretiva.

| Padrão de Erro | Explicação | Raciocínio Corretivo |
|---|---|---|
| Confundir Potencial Elétrico ($V$) com Diferença de Potencial ($U$) | Tratar o valor do potencial em um único ponto isolado como se fosse a medida da energia disponível para realizar trabalho em um percurso. | O potencial $V_A$ é uma propriedade de um único ponto relativo ao referencial infinito ($V = E_p / q$). O trabalho mecânico e o fluxo de cargas dependem estritamente da diferença de potencial entre dois pontos distintos: $U_{AB} = V_A - V_B$. Não há trabalho realizado por estar em um potencial alto; o trabalho decorre da queda ou variação de potencial ao longo do deslocamento. |
| Supor que o trabalho da força elétrica depende do comprimento total da trajetória percorrida | Aplicar raciocínios de forças atritivas dissipativas, acreditando que caminhos mais longos ou sinuosos sempre gastam mais trabalho do campo elétrico. | A força eletrostática é estritamente conservativa. O trabalho entre dois pontos $A$ e $B$ depende unicamente das coordenadas dos pontos inicial e final através da fórmula $\\tau = q(V_A - V_B)$. Dois percursos distintos que conectem os mesmos pontos $A$ e $B$ realizam rigorosamente o mesmíssimo trabalho, independentemente do comprimento do trajeto. |
| Inverter o sentido do movimento espontâneo de cargas elétricas livres | Acreditar genericamente que todas as cargas elétricas se movem espontaneamente em direção aos menores potenciais. | Apenas cargas elétricas positivas ($q > 0$) migram espontaneamente para potenciais menores ($V_A > V_B$), acompanhando as linhas de campo. Cargas elétricas negativas ($q < 0$, como os elétrons) deslocam-se espontaneamente em direção a potenciais elétricos mais elevados ($V_B > V_A$), em sentido oposto às linhas de campo. Ambas realizam trabalho motor e minimizam sua energia potencial elétrica. |
| Utilizar a distância oblíqua na fórmula $U = E \\cdot d$ no Campo Elétrico Uniforme | Inserir o comprimento da hipotenusa ou o segmento oblíquo entre dois pontos quaisquer que não estejam alinhados na mesma linha de força. | Na relação $U = E \\cdot d$, a grandeza $d$ é estritamente a distância entre os planos equipotenciais que contêm os pontos, medida paralelamente à direção das linhas de força ($d = L \\cdot \\cos\\theta$). Deslocamentos perpendiculares às linhas de força não provocam alteração no potencial e não entram no cômputo da ddp. |
| Imaginar que duas superfícies equipotenciais possam se cruzar no espaço | Considerar geometricamente plausível que planos ou superfícies de potenciais distintos se interceptem. | Se duas superfícies equipotenciais com valores de potencial $V_1$ e $V_2$ ($V_1 \\ne V_2$) se cruzassem em uma linha ou ponto comum, esse ponto teria simultaneamente dois valores numéricos diferentes de potencial escalar, o que viola o princípio de unicidade física do potencial elétrico. Além disso, as linhas de força seriam perpendiculares a ambas no mesmo ponto, o que exigiria dois vetores campo elétrico resultantes distintos no mesmo ponto, violando a Lei da Superposição. |
| Acreditar que trabalho nulo significa que a força elétrica sobre a partícula é nula | Concluir que, se o trabalho da força elétrica é zero ao longo de uma equipotencial, então o campo elétrico deve ser inexistente na região. | O trabalho é nulo porque a força eletrostática atua em direção estritamente perpendicular ao deslocamento em todos os pontos da equipotencial ($\\theta = 90^\\circ \\implies \\cos\\theta = 0$). O campo elétrico e a força elétrica são reais e não nulos; eles apenas não realizam trabalho mecânico tangencial ao longo da superfície equipotencial. |

*(Nota de Integração: Usado pelo Mob.me para corrigir proativamente e pelo SPA para gerar alternativas incorretas nos quizzes futuros)*

---

## Conexões Interdisciplinares

### 1. Medicina e Eletrofisiologia: O Eletrocardiograma (ECG) e as Equipotenciais Cardíacas

Na medicina diagnóstica cardiológica, o funcionamento do Eletrocardiograma (ECG) é uma aplicação direta e extraordinária da teoria das superfícies equipotenciais e das diferenças de potencial no corpo humano. As células do miocárdio (células musculares cardíacas) funcionam como geradores biológicos microscópicos de corrente iônica. Durante as fases de despolarização e repolarização celular (especialmente a contração dos ventrículos e átrios), fluxos maciços de íons de sódio ($Na^+$), potássio ($K^+$) e cálcio ($Ca^{2+}$) através das membranas criam uma separação macroscópica dinâmica de cargas elétricas, transformando o coração em um dipolo elétrico cardíaco pulsante tridimensional (Tipler; Mosca, 2019, p. 650).

Os tecidos corporais circundantes, ricos em fluidos eletrolíticos (água e sais minerais), atuam como condutores volumétricos de volume finito. Esse dipolo cardíaco estabelece um campo elétrico variável no tempo que se propaga por todo o tórax, formando uma família dinâmica de superfícies equipotenciais que chegam até a pele do paciente. Ao fixar eletrodos condutores metálicos em posições geométricas padronizadas no tórax, pulsos e tornozelos (as clássicas derivações eletrocardiográficas de Einthoven), os aparelhos registram as diferenças de potencial elétrico instantâneas (da ordem de milivolts, $\\text{mV}$) entre diferentes superfícies equipotenciais cutâneas. O traçado gráfico obtido reflete a integridade do sistema de condução cardíaco, permitindo diagnosticar arritmias, isquemias e infartos com precisão milimétrica.

### 2. Meteorologia e Física Atmosférica: Gradiente de Potencial e Descargas Atmosféricas (Raios)

A atmosfera do planeta Terra comporta-se permanentemente como um gigantesco capacitor eletrostático natural esférico em regime dinâmico. A ionosfera superior encontra-se carregada positivamente por radiação solar ultravioleta e raios cósmicos, enquanto a superfície da crosta terrestre acumula excesso líquido de carga negativa líquida. Em dias de tempo limpo e seco, existe um **gradiente vertical de potencial elétrico natural** de aproximadamente $100\\text{ V/m}$ a $150\\text{ V/m}$ nas proximidades do solo, com as linhas de campo apontando verticalmente para baixo em direção à terra (Sears et al., 2016, p. 762).

Durante tempestades severas, a violenta turbulência de convecção mecânica no interior de nuvens do tipo cumulonimbus provoca colisão contínua entre cristais de gelo e granizo leve, promovendo a separação triboelétrica massiva de cargas. A base inferior da nuvem torna-se fortemente negativa, induzindo por proximidade uma densa concentração de cargas positivas na superfície do solo logo abaixo. Quando a diferença de potencial elétrico entre a base da nuvem e o solo atinge magnitudes colossais — tipicamente entre $10^7\\text{ V}$ e $10^8\\text{ V}$ ($10$ a $100$ milhões de Volts) —, o campo elétrico nas vizinhanças atinge a rigidez dielétrica do ar úmido (aproximadamente $3{,}0 \\times 10^6\\text{ V/m}$). Ocorre então a ionização violenta das moléculas de ar e o disparo de descargas atmosféricas (raios), dissipando dezenas de quilojoules de energia potencial eletrostática acumulada em frações de milissegundo.

### 3. Ciência dos Materiais e Microeletrônica: Implantação Iônica para Semicondutores

A fabricação de circuitos integrados e processadores modernos em silício na escala de nanômetros depende de uma técnica industrial denominada **implantação iônica**. Para alterar controladamente a condutividade elétrica de um cristal puro de silício (processo de dopagem semicondutora do tipo P ou do tipo N), átomos de fósforo, boro ou arsênio são ionizados em uma câmara de plasma e submetidos a um feixe acelerador baseado em diferenças de potencial eletrostático estritamente controladas (Halliday; Resnick; Walker, 2016, p. 74).

Os íons são acelerados através de múltiplos estágios cilíndricos com diferenças de potencial que variam de $10\\text{ kV}$ até $500\\text{ kV}$. Pelo balanço de conservação energética ($\\Delta E_c = q \\cdot U$), os íons adquirem uma energia cinética estritamente dosada que determina a profundidade exata em que penetrarão na rede cristalina da pastilha de silício ao colidir contra sua superfície. Superfícies equipotenciais planas montadas com anéis condutores colimam e focalizam o feixe de íons, evitando dispersões espaciais e garantindo a reprodução nanométrica dos transistores que compõem os microprocessadores de smartphones e computadores.

### 4. Química e Eletroquímica: Potencial Padrão de Eletrodo e Células Galvânicas

A conexão da eletrostática com a química moderna manifesta-se plenamente na termodinâmica eletroquímica. Em uma pilha ou bateria comercial (como a clássica Pilha de Daniell formada por eletrodos de zinco e cobre, ou as modernas baterias de íon-lítio), reações de oxirredução espontâneas transferem elétrons de um elemento químico doador para um aceptor.

A tendência termodinâmica relativa de uma espécie química oxidar-se ou reduzir-se é quantificada pelo **potencial padrão de redução** ($E^\\circ$), medido experimentalmente em Volts contra o eletrodo padrão de hidrogênio adotado como zero de referência. A diferença entre os potenciais de eletrodo no cátodo e no ânodo fornece a **força eletromotriz (fem)** da pilha, que é fisicamente a diferença de potencial elétrico de circuito aberto ($U = V_{\\text{cátodo}} - V_{\\text{ânodo}}$) disponibilizada para realizar trabalho elétrico nos circuitos eletrônicos portáteis (Ramalho; Ferraro; Toledo, 2015, p. 102).

---

## Resumo para Revisão

- **Força Conservativa:** A força eletrostática é conservativa. O trabalho realizado por ela entre dois pontos $A$ e $B$ independe da trajetória e é identicamente nulo em qualquer caminho fechado: $\\tau_{\\text{ciclo}} = 0$.
- **Relação com Energia Potencial:** O trabalho da força eletrostática é o simétrico da variação da energia potencial eletrostática: $\\tau_{AB} = -\\Delta E_p = E_{pA} - E_{pB}$.
- **Diferença de Potencial Elétrico (DDP / Tensão):** Definida como a variação de energia potencial por unidade de carga de prova: $U_{AB} = V_A - V_B$.
- **Equação Mestra do Trabalho Eletrostático:** $\\tau_{AB} = q \\cdot (V_A - V_B) = q \\cdot U_{AB}$. Unidade no SI: Volt ($\\text{V}$), equivalente a Joule por Coulomb ($\\text{J/C}$).
- **Elétron-Volt ($\\text{eV}$):** Unidade de energia definida como o trabalho necessário para mover uma carga elementar $e$ através de uma ddp de $1\\text{ V}$: $1\\text{ eV} = 1{,}602 \\times 10^{-19}\\text{ J}$.
- **Movimento Espontâneo de Cargas Livres:**
  - Cargas positivas ($q > 0$): movem-se espontaneamente no sentido de menores potenciais ($V_A > V_B$), acompanhando as linhas de campo elétrico.
  - Cargas negativas ($q < 0$): movem-se espontaneamente no sentido de maiores potenciais ($V_A < V_B$), em sentido contrário às linhas de campo.
  - Em ambos os casos espontâneos sob ação exclusiva do campo, o trabalho é motor ($\\tau > 0$) e a energia potencial elétrica diminui ($\\Delta E_p < 0$).
- **Relação Fundamental no Campo Elétrico Uniforme:** $U = E \\cdot d$, onde $d$ é a distância medida paralelamente às linhas de força (distância entre planos equipotenciais). O campo elétrico é expresso equivalentemente em $\\text{V/m}$ ou $\\text{N/C}$.
- **Superfícies Equipotenciais:** Lugar geométrico dos pontos com mesmo potencial elétrico ($V = \\text{constante}$).
  - Trabalho nulo ao longo da mesma superfície equipotencial: $\\tau_{AB} = q \\cdot (V - V) = 0$.
  - Ortogonalidade obrigatória: As linhas de força são rigorosamente perpendiculares ($90^\\circ$) às superfícies equipotenciais em todos os pontos do espaço.
  - Sentido das linhas: Apontam sempre no sentido do potencial eletrostático decrescente.
- **Geometrias Clássicas de Equipotenciais:**
  - Carga Puntiforme: Cascas esféricas concêntricas centradas na carga ($V = \\frac{k_0 Q}{r}$).
  - Campo Uniforme: Família de planos paralelos e equidistantes perpendiculares às linhas de campo.
  - Condutor em Equilíbrio: Todo o volume e a superfície metálica formam um corpo equipotencial único.
- **Conservação da Energia Mecânica:** No vácuo e sem atrito, a energia mecânica conserva-se: $\\Delta E_c + \\Delta E_p = 0 \\implies \\frac{1}{2}m v_B^2 - \\frac{1}{2}m v_A^2 = q(V_A - V_B)$. Em canhões de partículas: $v = \\sqrt{\\frac{2 q U}{m}}$.
- [Aprofundamento no próximo tópico curricular: Capacitância Eletrostática e Capacitores](fis3-c03-obj3-capacitancia-capacitores.md)

*(Nota de Integração: Usado para respostas curtas e futuras sessões de revisão no app)*

---

## Referências

- ALVARENGA, Beatriz; MÁXIMO, Antônio. **Física: Contexto & Aplicações**: Ensino Médio. 2. ed. São Paulo: Scipione, 2018. v. 3.
- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular**: Educação é a Base. Brasília: MEC/SEB, 2018.
- HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. **Fundamentos de Física**: Eletromagnetismo. 10. ed. Rio de Janeiro: LTC, 2016. v. 3.
- NUSSENZVEIG, Herch Moysés. **Curso de Física Básica**: Eletromagnetismo. 2. ed. São Paulo: Blucher, 2015. v. 3.
- RAMALHO, Francisco; FERRARO, Nicolau Gilberto; TOLEDO, Paulo Antônio de. **Os Fundamentos da Física**: Eletricidade, Óptica e Física Moderna. 10. ed. São Paulo: Moderna, 2015. v. 3.
- SEARS, Francis Weston; ZEMANSKY, Mark Waldo; YOUNG, Hugh D.; FREEDMAN, Roger A. **Física III**: Eletromagnetismo. 14. ed. São Paulo: Pearson Education do Brasil, 2016.
- TIPLER, Paul A.; MOSCA, Gene. **Física para Cientistas e Engenheiros**: Eletricidade e Magnetismo, Óptica. 6. ed. Rio de Janeiro: LTC, 2019. v. 2.

---

> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`fis3-c03-obj2-trabalho-forca-eletrica-exercicios.md`) utilizando a skill **Exercise Creator**.
"""

with open(draft_filename, "w", encoding="utf-8") as f:
    f.write(content)

print(f"Rascunho gravado em: {draft_filename}")

# Checagens locais
texto_limpo = content.split("---", 2)[-1]
palavras = len(texto_limpo.split())
print(f"Total de palavras no corpo: {palavras}")

# Checagem de paridade de cifrões
cifroes = [m for m in texto_limpo if m == '$']
print(f"Total de cifrões: {len(cifroes)} (Paridade: {'Par - OK' if len(cifroes)%2==0 else 'ÍMPAR - ERRO'})")

# Executa validador
cmd = f"python validador_educamob.py {draft_filename} {dest_filename}"
print(f"Executando: {cmd}")
ret = subprocess.run(cmd, shell=True, capture_output=True, text=True, encoding="utf-8")
print("Retorno do Validador:")
print("STDOUT:", ret.stdout)
print("STDERR:", ret.stderr)
print("Código de saída:", ret.returncode)

if ret.returncode == 0:
    print("\n>>> SUCESSO TOTAL! E-book validado e gravado no destino oficial. <<<")
else:
    print("\n>>> FALHA NA VALIDAÇÃO! <<<")
    sys.exit(ret.returncode)

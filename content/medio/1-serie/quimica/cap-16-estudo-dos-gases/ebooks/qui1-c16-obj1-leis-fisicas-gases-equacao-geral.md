---
série: "1ª Série"
disciplina: "Química"
unidade_temática: "Estudo dos Gases"
objeto_de_conhecimento: "Variáveis de Estado, Leis Físicas dos Gases e Teoria Cinética"
habilidades: "EM13CNT101, EM13CNT102, EM13CNT301"
pré-requisitos: "Conceito de Mol, Constante de Avogadro e Massa Molar (qui1-c15-obj2-conceito-mol-massa-molar.md)"
nível_dificuldade: "Intermediário"
tempo_estimado_de_leitura: "30 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Estado Gasoso", "Variáveis de Estado", "Pressão", "Volume", "Temperatura Kelvin", "Transformação Isotérmica", "Transformação Isobárica", "Transformação Isocórica", "Equação Geral dos Gases", "Teoria Cinética dos Gases"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); FELTRE, Ricardo. Química: Química Geral. Moderna, 2004; ATKINS, Peter; JONES, Loretta. Princípios de Química. Bookman, 2018; BROWN, Theodore L. et al. Química: A Ciência Central. Pearson, 2016; RUSSELL, John B. Química Geral. McGraw-Hill, 1994."
---

# Variáveis de Estado, Leis Físicas dos Gases e Teoria Cinética

## Conceitos

### 1. O Estado Gasoso e suas Propriedades Macroscópicas
Dentre os estados clássicos de agregação da matéria, o **Estado Gasoso** é aquele que exibe a mais simples e universal previsibilidade termodinâmica. No estado gasoso, a colossal distância média de separação entre as moléculas reduz drasticamente as forças atrativas intermoleculares, fazendo com que todos os gases reais comportem-se de maneira extraordinariamente análoga perante variações mecânicas de pressão, volume e temperatura, independentemente de sua natureza química íntima (Atkins; Jones, 2018, p. 144).

Macroscopicamente, os gases caracterizam-se por:
- **Grande Compressibilidade:** Podem sofrer expressivas reduções volumétricas sob ação de forças compressivas externas.
- **Espontânea Expansibilidade:** Ocupam integral e homogeneamente todo o espaço volumétrico disponível no recipiente que os contém.
- **Miscibilidade Total e Irrestrita:** Quaisquer dois ou mais gases misturados em qualquer proporção formam invariavelmente uma única fase homogênea contínua.

---

### 2. As Três Variáveis de Estado de um Gás

O estado termodinâmico de uma massa fixa de gás é completamente caracterizado por três parâmetros físicos mensuráveis denominados **Variáveis de Estado** (Feltre, 2004, p. 232):

#### A) Volume ($V$)
O volume de uma amostra gasosa é exatamente o **volume interno do recipiente que a confina**.
- Unidades de conversão fundamentais:
  $$1\,\text{m}^3 = 1.000\,\text{L} = 1.000.000\,\text{cm}^3$$
  $$1\,\text{L} = 1\,\text{dm}^3 = 1.000\,\text{mL} = 1.000\,\text{cm}^3$$

#### B) Pressão ($P$)
Mede a força mecânica perpendicular média que os incontáveis choques térmicos contínuos das moléculas gasosas exercem por unidade de área de parede do recipiente ($P = F / A$).
- Em 1643, Evangelista Torricelli equilibrou a pressão do ar atmosférico ao nível do mar contra uma coluna de mercúrio líquido, estabelecendo as equivalências:
  $$\mathbf{1\,atm = 760\,mmHg = 760\,Torr \approx 1,013 \times 10^5\,Pa\ (N/m^2) \approx 1,013\,bar}$$

#### C) Temperatura Absoluta ($T$) — A Escala Kelvin
A temperatura mede o **grau de agitação cinética média** das moléculas da amostra gasosa:
$$E_c = \frac{3}{2} k_B T$$
- **REGRA CRÍTICA INVIOLÁVEL:** Em absolutamente todas as fórmulas matemáticas dos gases, a temperatura deve ser obrigatoriamente expressa na **Escala Termodinâmica Absoluta Kelvin ($\text{K}$)**, e JAMAIS na escala relativa Celsius ($^\circ\text{C}$).
- Conversão oficial:
  $$\mathbf{T\ (K) = \theta\ (^\circ C) + 273,15} \approx \theta + 273$$
- **O Zero Absoluto ($0\,\text{K} = -273,15\,^\circ\text{C}$):** É o limite termodinâmico inferior do universo no qual cessa teoricamente toda e qualquer agitação cinética molecular de translação. Não existem temperaturas negativas na escala Kelvin.

---

### 3. As Transformações Gasosas sob Massa Constante

Quando uma massa fixa confinada de gás ($n = \text{constante}$) sofre uma transformação física passando de um estado inicial $(P_1, V_1, T_1)$ para um estado final $(P_2, V_2, T_2)$, mantendo-se constante uma das três variáveis de estado, aplicam-se as três leis físicas fundamentais:

#### A) Transformação Isotérmica: Lei de Boyle-Mariotte (1662)
Ocorre quando a **temperatura permanece rigorosamente constante** ($T_1 = T_2$):
> *"Sob temperatura constante, o volume ocupado por uma massa fixa de gás é inversamente proporcional à pressão a que ele é submetido."*

$$\mathbf{P_1 \cdot V_1 = P_2 \cdot V_2 = \text{constante}}$$
- Ao duplicar a pressão externa sobre o gás, o volume ocupado reduz-se exatamente à metade.
- *Perfil Gráfico:* No diagrama $P \times V$, a curva correspondente é um ramo de hipérbole equilátera denominado **Isoterma**.

#### B) Transformação Isobárica: Primeira Lei de Gay-Lussac e Charles (1787)
Ocorre quando a **pressão permanece rigorosamente constante** ($P_1 = P_2$):
> *"Sob pressão constante, o volume ocupado por uma massa fixa de gás é diretamente proporcional à sua temperatura absoluta em Kelvin."*

$$\mathbf{\frac{V_1}{T_1} = \frac{V_2}{T_2} = \text{constante}}$$
- Ao dobrar a temperatura em Kelvin de $300\,\text{K}$ para $600\,\text{K}$ sob pressão fixa, o volume do gás duplica.
- *Perfil Gráfico:* No diagrama $V \times T\text{ (em Kelvin)}$, a curva é uma **reta inclinada que parte da origem linear (Isóbara)**.

#### C) Transformação Isocórica, Isométrica ou Isovolumétrica: Segunda Lei de Charles (1802)
Ocorre quando o **volume permanece rigorosamente constante** ($V_1 = V_2$):
> *"Sob volume constante, a pressão exercida por uma massa fixa de gás é diretamente proporcional à sua temperatura absoluta em Kelvin."*

$$\mathbf{\frac{P_1}{T_1} = \frac{P_2}{T_2} = \text{constante}}$$
- Se aquecermos um botijão rígido de gás fechado duplicando sua temperatura Kelvin, a pressão interna duplica, aumentando o risco de ruptura mecânica do invólucro.
- *Perfil Gráfico:* No diagrama $P \times T\text{ (em Kelvin)}$, a curva é uma **reta que aponta para a origem do zero absoluto (Isócora)**.

---

### 4. A Equação Geral dos Gases Perfeitos
Reunindo as três transformações particulares sob massa constante em uma formulação unificada que descreve qualquer alteração simultânea de pressão, volume e temperatura:
$$\mathbf{\frac{P_1 \cdot V_1}{T_1} = \frac{P_2 \cdot V_2}{T_2}}$$

#### A) As Condições Normais de Temperatura e Pressão (CNPT)
Para permitir a comparação padronizada de volumes e massas gasosas entre diferentes laboratórios mundiais, definem-se as **CNPT**:
- **Temperatura normal:** $0\,^\circ\text{C} = \mathbf{273,15\,K}$.
- **Pressão normal:** $1\,\text{atm} = \mathbf{760\,mmHg} = 101.325\,\text{Pa}$.

---

### 5. Os Postulados da Teoria Cinética dos Gases e o Conceito de Gás Ideal
O modelo matemático do **Gás Ideal (ou Perfeito)** é uma idealização teórica simplificada que descreve com perfeição o comportamento dos fluidos gasosos com base em quatro postulados microscópicos (Brown et al., 2016, p. 402):

1. **Volume Próprio Desprezível:** As moléculas do gás são consideradas massas puntiformes cujo volume individual é infinitamente desprezível em relação ao volume total do recipiente.
2. **Ausência de Forças Intermoleculares:** Não existem forças de atração ou de repulsão eletrostática entre as moléculas gasosas a distância; elas comportam-se como partículas totalmente livres e independentes.
3. **Movimento Caótico e Colisões Perfeitamente Elásticas:** As moléculas movem-se em trajetórias retilíneas aleatórias e velozes em todas as direções, colidindo continuamente entre si e contra as paredes. As colisões são **perfeitamente elásticas**, conservando integralmente o momento linear e a energia cinética total do sistema sem perdas por atrito.
4. **Energia Cinética Proporcional à Temperatura:** A energia cinética translacional média das moléculas depende única e exclusivamente da temperatura absoluta ($T$).

#### A) O Comportamento dos Gases Reais e a Equação de Van der Waals
Gases reais desviam-se do comportamento ideal sob condições extremas de **alta pressão** (onde o volume próprio das moléculas passa a ser significativo frente ao volume do recipiente) e **baixa temperatura** (onde a baixa velocidade permite que as forças atrativas intermoleculares puxem as moléculas vizinhas). Para descrever gases reais, Johannes van der Waals formulou a equação modificada com constantes corretivas $a$ (atração) e $b$ (covolume):
$$\left( P + \frac{n^2 a}{V^2} \right) (V - n b) = n R T$$
Os gases reais aproximam-se do comportamento do gás ideal em condições de **baixas pressões e altas temperaturas**.

---

## Exemplos (Na Prática)

### Exemplo 1: Aplicação da Equação Geral dos Gases em um Balão Meteorológico
Um balão meteorológico elástico selado é inflado no solo ao nível do mar sob pressão de $1,0\,\text{atm}$ e temperatura de $27\,^\circ\text{C}$, atingindo um volume inicial de $60,0\,\text{litros}$. O balão é liberado e sobe na troposfera até uma altitude de $10.000\text{ metros}$, onde a pressão atmosférica cai para $0,20\,\text{atm}$ e a temperatura despenca para $-53\,^\circ\text{C}$. Desprezando a tensão elástica da borracha, calcule o volume final ocupado pelo balão nessa altitude.

**Resolução Passo a Passo:**
1. **Conversão Mandatória das Temperaturas para Kelvin:**
   - Estado 1 (solo): $T_1 = 27 + 273 = \mathbf{300\,K}$.
   - Estado 2 (altitude): $T_2 = -53 + 273 = \mathbf{220\,K}$.
2. **Dados do Problema:**
   - $P_1 = 1,0\,\text{atm}$; $V_1 = 60,0\,\text{L}$; $T_1 = 300\,\text{K}$.
   - $P_2 = 0,20\,\text{atm}$; $V_2 = ?$; $T_2 = 220\,\text{K}$.
3. **Aplicação da Equação Geral dos Gases:**
   $$\frac{P_1 \cdot V_1}{T_1} = \frac{P_2 \cdot V_2}{T_2}$$
   $$\frac{1,0 \times 60,0}{300} = \frac{0,20 \times V_2}{220}$$
4. **Isolando e Calculando $V_2$:**
   $$\frac{60}{300} = 0,20$$
   $$0,20 = \frac{0,20 \times V_2}{220}$$
   $$V_2 = 220\,\text{litros}$$
- **Conclusão:** O balão expandiu-se de $60\,\text{L}$ para impressionantes **$220\,\text{litros}$**. A drástica queda na pressão atmosférica externa sobrepujou a contração térmica, fazendo o balão quadruplicar de volume.

---

### Exemplo 2: Por que a Pressão dos Pneus do Carro Sobe na Rodovia?
O motorista calibra os quatro pneus de seu automóvel pela manhã, com o carro em repouso na garagem fria a $20\,^\circ\text{C}$, aplicando a pressão recomendada de $30\,\text{psi}$ (libras por polegada quadrada). Após trafegar por três horas contínuas em rodovia sob asfalto quente a alta velocidade, os pneus atingem uma temperatura de $70\,^\circ\text{C}$. Considerando que o volume da carcaça do pneu de borracha permaneceu praticamente constante, calcule a nova pressão interna do pneu e explique termodinamicamente o aumento.

**Resolução e Termologia:**
1. Trata-se de uma transformação isocórica sob volume fixo ($V_1 \approx V_2$).
2. Conversão para Kelvin:
   - $T_1 = 20 + 273 = 293\,\text{K}$.
   - $T_2 = 70 + 273 = 343\,\text{K}$.
3. Aplicação da Lei de Charles:
   $$\frac{P_1}{T_1} = \frac{P_2}{T_2} \implies \frac{30\,\text{psi}}{293\,\text{K}} = \frac{P_2}{343\,\text{K}}$$
   $$P_2 = 30 \times \frac{343}{293} \approx 30 \times 1,17 \approx \mathbf{35,1\,psi}$$
4. **Explicação pela Teoria Cinética:** O aumento da temperatura de $293\,\text{K}$ para $343\,\text{K}$ acelerou a velocidade de agitação térmica molecular do ar aprisionado. Com maior energia cinética, as moléculas colidem contra as paredes internas de borracha do pneu com maior violência mecânica e com frequência substancialmente maior, elevando a pressão em mais de $17\%$. É por isso que os fabricantes recomendam calibrar pneus sempre "a frio".

---

## Erros Comuns

| Padrão de Erro | Explicação Conceitual | Raciocínio Corretivo |
|---|---|---|
| Inserir temperaturas em graus Celsius ($^\circ\text{C}$) nas equações dos gases. | O estudante divide por zero quando $T = 0\,^\circ\text{C}$ ou calcula volumes negativos sob $-10\,^\circ\text{C}$. | É **expressamente proibido** usar Celsius em equações gasosas. Converta invariavelmente para **Kelvin ($T = \theta + 273$)** antes de qualquer cálculo. |
| Achar que o gás expande quando a pressão externa aumenta. | O aluno inverte a proporcionalidade da Lei de Boyle. | Pressão e volume são **inversamente proporcionais** sob temperatura constante ($P_1 V_1 = P_2 V_2$). Maior pressão espreme o gás, reduzindo seu volume. |
| Esquecer de converter as unidades de pressão e volume para o mesmo padrão em ambos os membros. | O aluno coloca $P_1$ em $\text{atm}$ e $P_2$ em $\text{mmHg}$ na mesma equação sem converter. | As grandezas nos dois membros da equação geral devem estar expressas **rigorosamente nas mesmíssimas unidades** para cancelamento correto. |
| Supor que as moléculas de um gás ideal atraem-se fortemente a grandes distâncias. | O estudante projeta as forças de coesão de líquidos no gás ideal. | No gás ideal teórico, os postulados da Teoria Cinética determinam que as forças intermoleculares de atração são **completamente nulas**. |

---

## Conexões Interdisciplinares

- **Fisiologia do Mergulho Autônomo e Medicina Hiperbárica:** Mergulhadores com cilindros de ar respiratório a $30\text{ metros}$ de profundidade estão submetidos a $4\,\text{atm}$ de pressão hidrostática total. Pela Lei de Boyle, se um mergulhador prender a respiração durante uma subida de emergência descontrolada para a superfície ($1\,\text{atm}$), o ar contido em seus alvéolos pulmonares expandirá quatro vezes, provocando **ruptura traumática pulmonar e embolia gasosa arterial fatal**.
- **Meteorologia e Balões de Ar Quente:** O funcionamento dos balões de ar quente apoia-se na Lei de Charles e na densidade volumétrica. Ao acionar o maçarico, o ar interno aquece, expande e expulsa massa para fora do balão; como o ar quente interno torna-se menos denso do que o ar frio externo circundante, o Princípio de Arquimedes gera um empuxo hidrostático que faz o balão flutuar.
- **Aeronáutica e Cabines Pressurizadas:** Aeronaves comerciais de passageiros voam na estratosfera a $11.000\text{ metros}$ de altitude, onde a pressão ambiente é de apenas $0,25\,\text{atm}$, incapaz de sustentar a difusão de oxigênio no sangue humano. Compressores acoplados às turbinas injetam ar forçado contínuo para manter a cabine artificialmente pressurizada a um patamar seguro equivalente a $2.400\text{ metros}$ de altitude ($0,75\,\text{atm}$).
- **Engenharia Mecânica e Motores a Combustão Interna:** O ciclo termodinâmico de Otto em motores a gasolina opera através de compressões adiabáticas e expansões isocóricas e isobáricas dos gases de queima para transformar energia térmica em trabalho mecânico nas bielas.

---

## Resumo para Revisão

- **Variáveis de Estado:** Volume ($V$, espaço do recipiente), Pressão ($P$, choque molecular nas paredes; $1\,\text{atm} = 760\,\text{mmHg}$) e Temperatura ($T$, agitação cinética; sempre em Kelvin: $T = \theta + 273$).
- **As Três Leis Físicas (Massa Constante):**
  - *Isotérmica ($T$ cte):* Lei de Boyle ($P_1 V_1 = P_2 V_2$). Inversamente proporcionais.
  - *Isobárica ($P$ cte):* Lei de Gay-Lussac/Charles ($V_1 / T_1 = V_2 / T_2$). Diretamente proporcionais.
  - *Isocórica ($V$ cte):* Lei de Charles ($P_1 / T_1 = P_2 / T_2$). Diretamente proporcionais.
- **Equação Geral dos Gases:**
  $$\mathbf{\frac{P_1 \cdot V_1}{T_1} = \frac{P_2 \cdot V_2}{T_2}}$$
- **Teoria Cinética do Gás Ideal:** Moléculas puntiformes de volume desprezível, ausência de forças intermoleculares, choques perfeitamente elásticos e energia cinética proporcional à temperatura absoluta.
- Próximo tópico recomendado na sequência curricular: [Leis Volumétricas, Volume Molar e Equação de Clapeyron](qui1-c16-obj2-equacao-clapeyron-volume-molar.md).

---

## Referências

- ATKINS, Peter; JONES, Loretta. *Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente*. 7. ed. Porto Alegre: Bookman, 2018.
- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*. Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.
- BROWN, Theodore L.; LEMAY, H. Eugene; BURSTEN, Bruce E.; MURPHY, Catherine J.; WOODWARD, Patrick M.; STOLTZFUS, Matthew W. *Química: A Ciência Central*. 13. ed. São Paulo: Pearson Education do Brasil, 2016.
- FELTRE, Ricardo. *Química: Química Geral (Volume 1)*. 6. ed. São Paulo: Moderna, 2004.
- RUSSELL, John B. *Química Geral (Volume 1)*. 2. ed. São Paulo: Makron Books, 1994.

---
> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`qui1-c16-obj1-leis-fisicas-gases-equacao-geral-exercicios.md`) utilizando a skill **Exercise Creator**.

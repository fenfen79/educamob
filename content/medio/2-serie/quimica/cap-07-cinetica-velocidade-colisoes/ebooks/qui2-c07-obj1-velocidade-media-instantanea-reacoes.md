---
série: "2ª Série"
disciplina: "Química"
unidade_temática: "Cinética Química"
objeto_de_conhecimento: "Velocidade Média e Instantânea das Reações Químicas"
habilidades: "EM13CNT101, EM13CNT301, EM13CNT302"
pré-requisitos: "Energia de Ligação e Lei de Hess (qui2-c06-obj2-energia-ligacao-lei-de-hess.md)"
nível_dificuldade: "Básico"
tempo_estimado_de_leitura: "35 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Cinética Química", "Velocidade Média de Reação", "Taxa de Consumo", "Taxa de Formação", "Velocidade Média Ponderada", "Velocidade Instantânea", "Curvas Cinéticas Concentração versus Tempo", "Coeficientes Estequiométricos"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); FELTRE, Ricardo. Química: Físico-Química (Volume 2). Moderna, 2004; ATKINS, Peter; JONES, Loretta. Princípios de Química. Bookman, 2018; BROWN, Theodore L. et al. Química: A Ciência Central. Pearson, 2016; RUSSELL, John B. Química Geral. McGraw-Hill, 1994."
---

# Velocidade Média e Instantânea das Reações Químicas

## Conceitos

### 1. A Dimensão Temporal das Transformações Químicas
No estudo da Termoquímica e das Leis Ponderais, investigamos se uma reação é energeticamente viável ($\Delta H$, $\Delta G$) e quais as proporções de massa convertidas entre reagentes e produtos. Contudo, a Termodinâmica não informa absolutamente nada sobre uma variável vital: **o tempo que a transformação leva para acontecer** (Feltre, 2004, p. 192).

Na natureza e na indústria, a rapidez das reações químicas varia em escalas temporais descomunais:
- A detonação da dinamite ou a deflagração da pólvora em fogos de artifício processam-se em milionésimos de segundo ($10^{-6}\,\text{s}$).
- A oxidação do ferro atmosférico formando ferrugem demora meses ou anos.
- A transformação do carbono em grafite ou a formação do petróleo e de fósseis a partir de matéria orgânica soterrada requer dezenas a centenas de milhões de anos.

A **Cinética Química** é a ciência físico-química que investiga a **velocidade (ou rapidez) com que as reações químicas ocorrem**, identifica os fatores que aceleram ou retardam essa velocidade e elucida a sequência detalhada de passos moleculares (o **mecanismo de reação**) que compõem o caminho dos reagentes aos produtos (Atkins; Jones, 2018, p. 574).

---

### 2. Conceito de Velocidade Média de Consumo e Formação
Em física mecânica, a velocidade média de um automóvel expressa a variação do espaço dividida pelo intervalo de tempo decorrido ($v_m = \Delta s / \Delta t$). Na química, como as reações acontecem dentro de um reator ou tubo de ensaio estático, a "distância percorrida" é substituída pela **variação na quantidade de substância reagente consumida ou de produto formado** por unidade de tempo (Brown et al., 2016, p. 578).

#### A) Velocidade Média em Relação a um Participante Específico ($v_m$):
Seja $A$ um participante de uma reação química. A **Velocidade Média de Consumo (se reagente) ou de Formação (se produto)** da substância $A$ no intervalo de tempo entre $t_1$ e $t_2$ ($\Delta t = t_2 - t_1$) é definida matematicamente pelo módulo da variação de sua quantidade:

$$\mathbf{v_{m(A)} = \frac{|\Delta\text{quantidade de A}|}{\Delta t} = \frac{|\text{Quantidade}_{\text{final}} - \text{Quantidade}_{\text{inicial}}|}{t_2 - t_1}}$$

- **Uso Obrigatório do Módulo ($|\Delta|$):** Como os reagentes são progressivamente consumidos ao longo da reação, sua quantidade final é sempre menor que a inicial, resultando em $\Delta\text{quantidade} < 0$. O uso do módulo garante que a velocidade média seja **sempre uma grandeza positiva e real**.
- **Unidades da Velocidade:** A quantidade de substância pode ser expressa em:
  1. **Concentração Molar (mais comum):** $[\text{A}]$ em $\text{mol/L} \implies v_m$ expressa em $\mathbf{\text{mol}\cdot\text{L}^{-1}\cdot\text{s}^{-1}}$ (ou $\text{mol}\cdot\text{L}^{-1}\cdot\text{min}^{-1}$).
  2. **Massa ($m$):** expressa em $\mathbf{\text{g/s}}$ ou $\mathbf{\text{g/min}}$.
  3. **Quantidade de Matéria ($n$):** expressa em $\mathbf{\text{mol/s}}$ ou $\mathbf{\text{mol/min}}$.
  4. **Volume de Gás ($V$):** para gases nas CNPT, expressa em $\mathbf{\text{L/s}}$ ou $\mathbf{\text{L/min}}$.

---

### 3. A Velocidade Média Única da Reação Ponderada pelos Coeficientes
Considere uma reação química hipotética com coeficientes estequiométricos desiguais:
$$\mathbf{1\,\text{N}_{2(g)} + 3\,\text{H}_{2(g)} \to 2\,\text{NH}_{3(g)}}$$

Pela estequiometria estrita da equação balanceada, a cada segundo decorrido:
- Consome-se $1\,\text{mol}$ de nitrogênio ($\text{N}_2$).
- Consomem-se simultaneamente **$3\,\text{mols}$ de hidrogênio ($\text{H}_2$)**.
- Formam-se concomitantemente **$2\,\text{mols}$ de amônia ($\text{NH}_3$)**.

Isso significa que o gás hidrogênio desaparece a uma velocidade três vezes maior do que a velocidade de consumo do gás nitrogênio! Se disséssemos simplesmente "a velocidade da reação é $0,3\,\text{mol/L}\cdot\text{min}$", a frase seria ambígua: a qual substância estaríamos nos referindo?

#### A Relação Fundamental de Ponderação Estequiométrica:
Para definir uma **Velocidade Média Única da Reação ($v_{\text{reação}}$)** que represente o sistema como um todo e seja independente da substância monitorada no laboratório, divide-se a velocidade individual de cada participante pelo seu respectivo **coeficiente estequiométrico**:

Para a reação genérica $\mathbf{a\,\text{A} + b\,\text{B} \to c\,\text{C} + d\,\text{D}}$:

$$\mathbf{v_{\text{reação}} = \frac{v_A}{a} = \frac{v_B}{b} = \frac{v_C}{c} = \frac{v_D}{d}}$$

- Para a síntese da amônia:
  $$v_{\text{reação}} = \frac{v_{\text{N}_2}}{1} = \frac{v_{\text{H}_2}}{3} = \frac{v_{\text{NH}_3}}{2}$$
  $$\mathbf{v_{\text{H}_2} = 3 \cdot v_{\text{N}_2}}\quad\text{e}\quad\mathbf{v_{\text{NH}_3} = 2 \cdot v_{\text{N}_2}}$$

---

### 4. Análise de Curvas Cinéticas (Concentração versus Tempo)
Quando acompanhamos uma reação química ao longo do tempo através de medições periódicas de concentração por espectrofotometria ou cromatografia, a representação gráfica de $[\text{concentração}]$ versus $[\text{tempo}]$ produz curvas com perfis característicos:

```
  Concentracao (mol/L)
   ^
   |  [Reagente A] \
   |                \  (Curva Descendente: Consumo)
   |                 \_____________________ (Esgotamento ou Equilíbrio)
   |
   |                                 ______ (Curva Ascendente: Formação)
   |                                /
   |  [Produto C]        __________/
   |             _______/
   +----------------------------------------------> Tempo (t)
```

1. **Curva do Reagente (Descendente):** Parte de um valor máximo inicial no instante $t = 0$ e decresce de forma encurvada assintótica até atingir zero (se for o reagente limitante de uma reação completa) ou estabilizar em um patamar horizontal reto constante (se a reação for reversível e atingir o Equilíbrio Químico).
2. **Curva do Produto (Ascendente):** Parte exatamente da origem ($[\text{Produto}] = 0$ em $t = 0$) e sobe com declividade progressiva até estabilizar no patamar máximo final.
3. **A Desaceleração Natural das Reações Químicas:**
   - Observe que a inclinação (declividade) da curva do reagente é **máxima no início da reação** ($t = 0$) e vai se tornando cada vez mais suave e achatada conforme o tempo passa.
   - Isso comprova experimentalmente que **as reações químicas são mais rápidas no início** e vão desacelerando espontaneamente com o passar do tempo. O motivo submicroscópico é direto: como os reagentes são consumidos, sua concentração no frasco diminui; com menos moléculas por unidade de volume, a frequência de choques efetivos entre elas cai, tornando a velocidade progressivamente menor.

---

### 5. Velocidade Média versus Velocidade Instantânea
- **Velocidade Média ($v_m$):** Avalia a taxa média de transformação ao longo de um **intervalo macroscópico finito de tempo** ($\Delta t = t_2 - t_1$). Graficamente, corresponde ao coeficiente angular da **reta secante** que corta a curva cinética nos dois pontos temporais $t_1$ e $t_2$.
- **Velocidade Instantânea ($v_{\text{inst}}$):** Avalia a rapidez exata com que a reação se processa em um **instante de tempo infinitesimal específico ($t$)**, quando o intervalo de tempo tende a zero ($\Delta t \to 0$):
  $$v_{\text{inst}} = \lim_{\Delta t \to 0} \frac{|\Delta[\text{A}]|}{\Delta t} = \mathbf{\left| \frac{d[\text{A}]}{dt} \right|}$$
- Graficamente, a velocidade instantânea em um ponto $t$ é dada pela inclinação (derivada primeira) da **reta tangente à curva cinética** naquele ponto específico.

---

## Exemplos (Na Prática)

### Exemplo 1: Decomposição do Pentóxido de Dinitrogênio ($\text{N}_2\text{O}_5$)
O pentóxido de dinitrogênio gasoso decompõe-se termicamente em dióxido de nitrogênio e gás oxigênio de acordo com a equação química balanceada:
$$2\,\text{N}_2\text{O}_{5(g)} \to 4\,\text{NO}_{2(g)} + 1\,\text{O}_{2(g)}$$

O acompanhamento cinético da concentração de $\text{N}_2\text{O}_5$ em um reator fechado mantido a $45\,^\circ\text{C}$ forneceu a seguinte tabela experimental:

| Tempo ($t$, em minutos) | $[\text{N}_2\text{O}_5]$ ($\text{mol/L}$) |
|---|---|
| $0$ | $0,200$ |
| $2$ | $0,140$ |
| $5$ | $0,080$ |
| $10$ | $0,030$ |

Determine:
a) A velocidade média de consumo do $\text{N}_2\text{O}_5$ no primeiro intervalo de tempo (de $0$ a $2\text{ minutos}$), em $\text{mol}\cdot\text{L}^{-1}\cdot\text{min}^{-1}$ e em $\text{mol}\cdot\text{L}^{-1}\cdot\text{s}^{-1}$.
b) A velocidade média de consumo do $\text{N}_2\text{O}_5$ no intervalo de $2$ a $10\text{ minutos}$.
c) A velocidade média única da reação ($v_{\text{reação}}$) e a velocidade média de formação do $\text{NO}_2$ e do $\text{O}_2$ no intervalo de $0$ a $2\text{ minutos}$.

**Resolução Passo a Passo:**

**Parte a) Velocidade no intervalo de $0$ a $2\text{ min}$:**
1. $\Delta t = 2 - 0 = 2\,\text{min}$.
2. $\Delta[\text{N}_2\text{O}_5] = 0,140 - 0,200 = -0,060\,\text{mol/L}$.
3. Cálculo de $v_m$:
   $$v_{m(\text{N}_2\text{O}_5)} = \frac{|\Delta[\text{N}_2\text{O}_5]|}{\Delta t} = \frac{|-0,060\,\text{mol/L}|}{2\,\text{min}} = \mathbf{0,030\,mol\cdot L^{-1}\cdot min^{-1}}$$
4. Convertendo para segundos ($1\,\text{min} = 60\,\text{s}$):
   $$v_{m(\text{N}_2\text{O}_5)} = \frac{0,030\,\text{mol/L}}{60\,\text{s}} = \mathbf{5,0 \times 10^{-4}\,mol\cdot L^{-1}\cdot s^{-1}}$$

**Parte b) Velocidade no intervalo de $2$ a $10\text{ min}$:**
1. $\Delta t = 10 - 2 = 8\,\text{min}$.
2. $\Delta[\text{N}_2\text{O}_5] = 0,030 - 0,140 = -0,110\,\text{mol/L}$.
3. Cálculo de $v_m$:
   $$v_{m(\text{N}_2\text{O}_5)} = \frac{|-0,110\,\text{mol/L}|}{8\,\text{min}} = \mathbf{0,01375\,mol\cdot L^{-1}\cdot min^{-1}}$$
- **Constatação Cinética:** Observe como a velocidade média caiu de $0,030$ para cerca de $0,014\,\text{mol}\cdot\text{L}^{-1}\cdot\text{min}^{-1}$, confirmando que a reação desacelera à medida que o reagente é consumido.

**Parte c) Velocidade única da reação e velocidades de $\text{NO}_2$ e $\text{O}_2$ (de $0$ a $2\text{ min}$):**
Pela relação de coeficientes da equação:
$$2\,\text{N}_2\text{O}_5 \to 4\,\text{NO}_2 + 1\,\text{O}_2$$
$$v_{\text{reação}} = \frac{v_{\text{N}_2\text{O}_5}}{2} = \frac{v_{\text{NO}_2}}{4} = \frac{v_{\text{O}_2}}{1}$$
1. **Velocidade única da reação:**
   $$v_{\text{reação}} = \frac{0,030\,\text{mol}\cdot\text{L}^{-1}\cdot\text{min}^{-1}}{2} = \mathbf{0,015\,mol\cdot L^{-1}\cdot min^{-1}}$$
2. **Velocidade de formação do dióxido de nitrogênio ($\text{NO}_2$):**
   $$v_{\text{NO}_2} = 4 \times v_{\text{reação}} = 4 \times 0,015 = \mathbf{0,060\,mol\cdot L^{-1}\cdot min^{-1}}$$
   *(O $\text{NO}_2$ é produzido com o dobro da rapidez com que o $\text{N}_2\text{O}_5$ é consumido).*
3. **Velocidade de formação do gás oxigênio ($\text{O}_2$):**
   $$v_{\text{O}_2} = 1 \times v_{\text{reação}} = \mathbf{0,015\,mol\cdot L^{-1}\cdot min^{-1}}$$

---

### Exemplo 2: Monitoramento Cinético por Desprendimento Volumétrico de Gás
No ataque químico de raspas de magnésio por ácido clorídrico em excesso:
$$\text{Mg}_{(s)} + 2\,\text{HCl}_{(aq)} \to \text{MgCl}_{2(aq)} + \text{H}_{2(g)}$$
O gás hidrogênio formado foi recolhido em uma proveta graduada invertida sobre água. Em um intervalo de $40\text{ segundos}$, o volume de gás hidrogênio desprendido passou de $10,0\,\text{mL}$ para $54,8\,\text{mL}$ medidos nas CNPT ($22,4\,\text{L/mol}$).
Calcule a velocidade média de consumo do magnésio metálico expressa em gramas por segundo ($\text{g/s}$).
Dado: $\text{Mg} = 24,3\,\text{g/mol}$.

**Resolução Passo a Passo:**
1. **Cálculo do volume de $\text{H}_2$ formado:**
   $$\Delta V = 54,8\,\text{mL} - 10,0\,\text{mL} = 44,8\,\text{mL} = 0,0448\,\text{L de H}_2\text{ nas CNPT}$$
2. **Conversão de volume de gás em quantidade de matéria (mols):**
   $$n_{\text{H}_2} = \frac{0,0448\,\text{L}}{22,4\,\text{L/mol}} = \mathbf{0,0020\,mol de H_2}\quad(2,0 \times 10^{-3}\,\text{mol})$$
3. **Estequiometria com o magnésio:**
   A proporção entre $\text{Mg}$ consumido e $\text{H}_2$ formado é de $1 : 1$.
   $$n_{\text{Mg consumido}} = 0,0020\,\text{mol de Mg}$$
4. **Massa de magnésio consumida:**
   $$m_{\text{Mg}} = n \times M = 0,0020\,\text{mol} \times 24,3\,\text{g/mol} = \mathbf{0,0486\,g de Mg}$$
5. **Cálculo da velocidade média em $\text{g/s}$:**
   $$v_{m(\text{Mg})} = \frac{m_{\text{Mg}}}{\Delta t} = \frac{0,0486\,\text{g}}{40\,\text{s}} \approx \mathbf{1,215 \times 10^{-3}\,g/s}\quad(\approx 1,22\,\text{mg/s})$$

---

## Erros Comuns

| Padrão de Erro | Explicação Conceitual | Raciocínio Corretivo |
|---|---|---|
| Apresentar valor negativo para a velocidade média de um reagente. | Como a variação de concentração é negativa ($\Delta[\text{A}] < 0$), o aluno esquece o módulo e responde $v_m = -0,03$. | A velocidade em Cinética Química é uma **grandeza sempre positiva**. Utilize rigorosamente o módulo: $v_m = |\Delta\text{quantidade}| / \Delta t$. |
| Esquecer de ponderar as velocidades pelos coeficientes estequiométricos da reação. | O aluno acha que todos os participantes de uma reação reagem e se formam na mesma velocidade. | A velocidade individual de cada participante é diretamente proporcional ao seu **coeficiente estequiométrico**. Use: $v_{\text{reação}} = v_A/a = v_B/b$. |
| Confundir o intervalo de tempo $\Delta t$ com o tempo final $t$. | No intervalo de $2$ a $10\text{ minutos}$, o aluno divide a variação de concentração por $10$ em vez de $8$. | $\Delta t$ é a **diferença de tempo decorrida**: $\Delta t = t_{\text{final}} - t_{\text{inicial}} = 10 - 2 = 8\text{ minutos}$. |
| Achar que a velocidade de uma reação permanece constante até o fim. | O estudante calcula a velocidade no primeiro minuto e assume que a reação continuará na mesma taxa por horas. | Reações químicas **desaceleram continuamente** conforme a concentração dos reagentes se esgota. A velocidade média em um intervalo curto não pode ser extrapolada linearmente. |

---

## Conexões Interdisciplinares

- **Farmacocinética e Posologia de Medicamentos:** A eliminação de fármacos pelo organismo (metabolização hepática pelo citocromo P450 e filtração glomerular renal) é descrita por curvas cinéticas de concentração plasmática versus tempo. Fármacos de eliminação de ordem 1 (como a maioria dos antibióticos) possuem velocidade de decaimento proporcional à concentração sanguínea, determinando o tempo de meia-vida plasmática que dita a cada quantas horas o paciente deve ingerir o comprimido (ex: a cada 8h ou 12h).
- **Engenharia Metalúrgica e Proteção contra Corrosão:** Em plataformas petrolíferas offshore na Bacia de Campos, a taxa de corrosão do aço exposto à maresia é monitorada cineticamente através de cupons de perda de massa por unidade de tempo ($\text{milímetros de espessura corroída por ano}, \text{mm/ano}$), permitindo programar paradas de manutenção antes do risco de falha estrutural.
- **Ciência Forense e Estimativa do Momento da Morte:** Em tanatologia forense, peritos estimam o intervalo pós-morte (IPM) medindo a velocidade cinética de resfriamento corporal cadavérico (Nomograma de Henssge) e a taxa de degradação enzimática e acúmulo de íons potássio no humor vítreo do olho humano.
- **Segurança Veicular e Airbags Automotivos:** O insuflamento de um airbag de carro exige uma reação com cinética de explosão controlada da azida de sódio ($2\,\text{NaN}_3 \to 2\,\text{Na} + 3\,\text{N}_2$), cuja velocidade deve gerar $60\,\text{litros}$ de gás nitrogênio em menos de $35\text{ milissegundos}$ para proteger o tórax do motorista antes da desaceleração contra o volante.

---

## Resumo para Revisão

- **Cinética Química:** Estudo da rapidez das reações químicas e dos seus mecanismos de colisão.
- **Velocidade Média Individual ($v_m$):**
  $$\mathbf{v_m = \frac{|\Delta\text{quantidade}|}{\Delta t}}\quad(\text{Sempre positiva, em módulo})$$
- **Ponderação Estequiométrica (Velocidade Única):**
  $$\mathbf{v_{\text{reação}} = \frac{v_A}{a} = \frac{v_B}{b} = \frac{v_C}{c}}$$
- **Curvas Cinéticas:** Reagentes possuem curva descendente; produtos possuem curva ascendente.
- **Desaceleração Natural:** A taxa de reação é máxima no início ($t=0$) e diminui com o tempo devido ao esgotamento dos reagentes.
- **Velocidade Instantânea:** Inclinação da reta tangente à curva cinética em um instante infinitesimal específico ($d[\text{A}]/dt$).
- Próximo tópico recomendado na sequência curricular: [Teoria das Colisões, Energia de Ativação e Fatores Cinéticos](qui2-c07-obj2-teoria-colisoes-energia-ativacao-fatores.md).

---

## Referências

- ATKINS, Peter; JONES, Loretta. *Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente*. 7. ed. Porto Alegre: Bookman, 2018.
- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*. Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.
- BROWN, Theodore L.; LEMAY, H. Eugene; BURSTEN, Bruce E.; MURPHY, Catherine J.; WOODWARD, Patrick M.; STOLTZFUS, Matthew W. *Química: A Ciência Central*. 13. ed. São Paulo: Pearson Education do Brasil, 2016.
- FELTRE, Ricardo. *Química: Físico-Química (Volume 2)*. 6. ed. São Paulo: Moderna, 2004.
- RUSSELL, John B. *Química Geral (Volume 2)*. 2. ed. São Paulo: Makron Books, 1994.

---
> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`qui2-c07-obj1-velocidade-media-instantanea-reacoes-exercicios.md`) utilizando a skill **Exercise Creator**.
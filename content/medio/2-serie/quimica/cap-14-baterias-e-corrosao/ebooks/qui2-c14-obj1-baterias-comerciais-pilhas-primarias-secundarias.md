---
série: "2ª Série"
disciplina: "Química"
unidade_temática: "Eletroquímica II — Baterias Comerciais e Corrosão Metálica"
objeto_de_conhecimento: "Baterias Comerciais, Pilhas Primárias, Secundárias e Células a Combustível"
habilidades: "EM13CNT101, EM13CNT301, EM13CNT302"
pré-requisitos: "Pilhas Galvânicas e Potenciais Padrão (qui2-c13-obj1-pilhas-galvanicas-daniell-potenciais.md)"
nível_dificuldade: "Avançado"
tempo_estimado_de_leitura: "35 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Pilhas Primárias", "Pilhas Secundárias", "Pilha Seca de Leclanché", "Pilha Alcalina", "Bateria de Chumbo-Ácido", "Bateria de Íon-Lítio", "Células a Combustível", "Eficiência Energética"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); FELTRE, Ricardo. Química: Físico-Química (Volume 2). Moderna, 2004; ATKINS, Peter; JONES, Loretta. Princípios de Química. Bookman, 2018; BROWN, Theodore L. et al. Química: A Ciência Central. Pearson, 2016; RUSSELL, John B. Química Geral. McGraw-Hill, 1994."
---

# Baterias Comerciais, Pilhas Primárias, Secundárias e Células a Combustível

## Conceitos

### 1. Classificação Geral dos Dispositivos Eletroquímicos Comerciais
As baterias comerciais e dispositivos geradores de energia portátil representam o ápice da engenharia eletroquímica aplicada. Embora compartilhem o mesmo princípio termodinâmico da Pilha de Daniell, os sistemas comerciais modernos são projetados para oferecer alta densidade energética, segurança contra vazamentos, compacidade física e estabilidade de voltagem durante a descarga (Feltre, 2004, p. 375).

Os sistemas de armazenamento eletroquímico dividem-se em três grandes famílias tecnológicas:
1. **Células ou Pilhas Primárias:** Sistemas **não recarregáveis**. As reações redox de descarga geram produtos que não podem ser reconvertidos eficientemente aos reagentes originais por simples passagem reversa de corrente elétrica, ou os componentes estruturais sofrem deformação mecânica e química irreversível. Devem ser descartadas após o esgotamento.
2. **Células Secundárias ou Acumuladores:** Sistemas **recarregáveis**. As semirreações redox são estritamente reversíveis termodinâmica e estruturalmente. Ao aplicar uma corrente contínua externa de sentido oposto, o dispositivo opera como uma célula eletrolítica, regenerando os compostos químicos originais dos eletrodos por centenas a milhares de ciclos.
3. **Células a Combustível (Fuel Cells):** Sistemas abertos contínuos nos quais os reagentes energéticos (combustível e oxidante) são injetados externamente de forma contínua, permitindo geração ininterrupta de eletricidade sem exigir recarga elétrica convencional.

### 2. Pilhas Primárias de Grande Consumo

#### A. A Pilha Seca Comum de Leclanché (Pilha de Zinco-Carbono)
Inventada pelo engenheiro francês Georges Leclanché em 1866, foi a primeira bateria comercial de massa:
- **Ânodo (Polo $-$):** O próprio invólucro cilíndrico metálico da pilha, feito de zinco puro ($\text{Zn}$):
  $$\text{Zn}_{(s)} \to \text{Zn}^{2+}_{(aq)} + 2\,e^-$$
- **Cátodo (Polo $+$):** Uma barra central inerte de grafite rodeada por uma pasta úmida compactada contendo dióxido de manganês ($\text{MnO}_2$), negro de fumo e cloreto de amônio ($\text{NH}_4\text{Cl}$):
  $$2\,\text{MnO}_{2(s)} + 2\,\text{NH}^+_{4(aq)} + 2\,e^- \to \text{Mn}_2\text{O}_{3(s)} + 2\,\text{NH}_{3(aq)} + \text{H}_2\text{O}_{(l)}$$
- **O Papel do Complexante:** A amônia gasosa ($\text{NH}_3$) formada acumular-se-ia aumentando perigosamente a pressão interna. Para evitar a explosão do cilindro, íons $\text{Zn}^{2+}$ reagem com a amônia e com o cloreto da pasta formando o complexo diamincicloreto de zinco insolúvel: $[\text{Zn}(\text{NH}_3)_2]\text{Cl}_2$.
- **Tensão de Saída:** Aproximadamente $1{,}5\,\text{V}$.
- **Limitação Crítica:** O eletrólito de $\text{NH}_4\text{Cl}$ é ligeiramente ácido por hidrólise salina. O ácido ataca lentamente o invólucro de zinco mesmo quando a pilha está fora de uso, propiciando vazamentos e perda de carga durante armazenamento prolongado.

#### B. A Pilha Alcalina
Constitui uma modernização técnica da pilha seca, substituindo o eletrólito ácido por uma pasta alcalina concentrada de hidróxido de potássio ($\text{KOH}$):
- **Ânodo (Polo $-$):** Zinco finamente pulverizado amalgamado em gel de celulose (proporcionando área de contato reacional monumental):
  $$\text{Zn}_{(s)} + 2\,\text{OH}^-_{(aq)} \to \text{ZnO}_{(s)} + \text{H}_2\text{O}_{(l)} + 2\,e^-$$
- **Cátodo (Polo $+$):** Dióxido de manganês ($\text{MnO}_2$) de alta pureza misturado com grafite:
  $$2\,\text{MnO}_{2(s)} + \text{H}_2\text{O}_{(l)} + 2\,e^- \to \text{Mn}_2\text{O}_{3(s)} + 2\,\text{OH}^-_{(aq)}$$
- **Equação Global:** $\text{Zn}_{(s)} + 2\,\text{MnO}_{2(s)} \to \text{ZnO}_{(s)} + \text{Mn}_2\text{O}_{3(s)}$
- **Vantagens Superiores:** Mantém voltagem estável de $1{,}5\,\text{V}$ por muito mais tempo, opera sob altas demandas de corrente e não sofre autodissolução ácida do invólucro externo de aço, oferecendo durabilidade cinco a dez vezes superior à de Leclanché.

### 3. Células Secundárias (Baterias Recarregáveis)

#### A. O Acumulador Chumbo-Ácido (Bateria Automotiva)
Projetada por Gaston Planté em 1859, é o padrão inabalável da indústria automotiva pesada:
- Uma bateria automotiva de $12\,\text{V}$ é formada pela associação em série de **seis células galvânicas idênticas**, gerando cada uma aproximadamente $2{,}0\,\text{V}$ ($6 \times 2{,}0\,\text{V} = 12\,\text{V}$).
- **Ânodo (Polo $-$):** Grades de chumbo esponjoso ($\text{Pb}$).
- **Cátodo (Polo $+$):** Grades preenchidas com dióxido de chumbo ($\text{PbO}_2$).
- **Eletrólito:** Solução aquosa densa de ácido sulfúrico ($\text{H}_2\text{SO}_4 \approx 38\%\,\text{m/m}$, densidade $\approx 1{,}28\,\text{g/cm}^3$).

**Semirreações durante o Processo de Descarga:**
- Ânodo: $\text{Pb}_{(s)} + \text{SO}^{2-}_{4(aq)} \to \text{PbSO}_{4(s)} + 2\,e^-$
- Cátodo: $\text{PbO}_{2(s)} + 4\,\text{H}^+_{(aq)} + \text{SO}^{2-}_{4(aq)} + 2\,e^- \to \text{PbSO}_{4(s)} + 2\,\text{H}_2\text{O}_{(l)}$
- **Reação Global Reversível:**
$$\mathbf{\text{Pb}_{(s)} + \text{PbO}_{2(s)} + 2\,\text{H}_2\text{SO}_{4(aq)} \underset{\text{Carga}}{\overset{\text{Descarga}}{\rightleftharpoons}} 2\,\text{PbSO}_{4(s)} + 2\,\text{H}_2\text{O}_{(l)}}$$
- **Processo de Carga:** O alternador do veículo impõe uma ddp externa de aproximadamente $14\,\text{V}$ com polaridade oposta. Os elétrons são empurrados no sentido forçado, redissolvendo o sulfato de chumbo insolúvel encrustado nas placas e restaurando as placas originais de $\text{Pb}$ e $\text{PbO}_2$, acompanhado pela recomposição da concentração do ácido sulfúrico.

#### B. A Bateria de Íon-Lítio ($\text{Li-ion}$)
Laureada com o Prêmio Nobel de Química de 2019 (concedido a John B. Goodenough, M. Stanley Whittingham e Akira Yoshino), a bateria de íon-lítio é o alicerce da revolução tecnológica moderna dos smartphones, computadores portáteis e veículos elétricos (VEs).
- **Mecanismo de Intercalação ("Rocking-Chair"):** A bateria não funciona pela dissolução ou consumo destrutivo de eletrodos metálicos maciços. Em vez disso, os íons de lítio ($\text{Li}^+$) movem-se reversivelmente inserindo-se nos espaços atômicos lamelares (intercalação) das estruturas cristalinas dos eletrodos:
  - **Ânodo:** Grafite lamelar intercalado com lítio ($\text{Li}_x\text{C}_6$).
  - **Cátodo:** Óxido complexo de metal de transição e lítio (tipicamente óxido de lítio e cobalto, $\text{Li}_{1-x}\text{CoO}_2$, ou fosfato de ferro-lítio, $\text{LiFePO}_4$).
  - **Eletrólito:** Solvente orgânico não aquoso (como carbonato de etileno) contendo sal condutor de lítio ($\text{LiPF}_6$). A água é estritamente proibida, pois reagiria explosivamente com o lítio.
- **Vantagens Extraordinárias:** Tensão nominal por célula extremamente elevada ($3{,}6\text{ a }3{,}8\,\text{V}$), ausência de efeito memória de carga, taxa de auto-descarga baixíssima e altíssima densidade volumétrica e gravimétrica de energia ($\text{Wh/kg}$).

### 4. Células a Combustível (Fuel Cells)
Uma **célula a combustível** converte a energia livre de oxidação química de um combustível diretamente em eletricidade, sem que haja queima térmica intermediária.

Na **Célula a Combustível de Hidrogênio-Oxigênio com Membrana Polimérica (PEMFC)**:
- **Ânodo:** Gás hidrogênio ($\text{H}_2$) entra em contato com catalisador de platina:
  $$\text{H}_{2(g)} \to 2\,\text{H}^+ + 2\,e^-$$
- Os prótons ($\text{H}^+$) atravessam uma membrana polimérica seletiva (Nafion), enquanto os elétrons realizam trabalho elétrico pelo circuito externo.
- **Cátodo:** Gás oxigênio ($\text{O}_2$) reage com os prótons que atravessaram a membrana e com os elétrons do circuito:
  $$\frac{1}{2}\,\text{O}_{2(g)} + 2\,\text{H}^+ + 2\,e^- \to \text{H}_2\text{O}_{(l)}$$
- **Reação Global:** $\text{H}_{2(g)} + \frac{1}{2}\,\text{O}_{2(g)} \to \text{H}_2\text{O}_{(l)} \quad (\Delta E^\circ = 1{,}23\,\text{V})$
- **Eficiência Superior:** Motores térmicos de combustão interna (ciclo Otto ou Diesel) são limitados pela barreira teórica do Ciclo de Carnot ($\eta \le 1 - T_f / T_q$), atingindo na prática eficiências de apenas $25\text{ a }35\%$. As células a combustível não sofrem essa barreira mecânica, alcançando rendimentos de $60\text{ a }70\%$, gerando exclusivamente vapor de água pura e calor como subprodutos.

## Exemplos (Na Prática)

### Exemplo 1: Associação em Série no Acumulador de Chumbo
Uma bateria automotiva moderna é projetada para fornecer uma tensão nominal de $12{,}0\,\text{V}$ em circuito aberto. Sabendo que cada elemento galvânico individual opera com a reação:
$$\text{Pb}_{(s)} + \text{PbO}_{2(s)} + 2\,\text{H}_2\text{SO}_{4(aq)} \to 2\,\text{PbSO}_{4(s)} + 2\,\text{H}_2\text{O}_{(l)}$$
E os potenciais padrão a $25\,^\circ\text{C}$ são:
- $\text{PbSO}_{4(s)} + 2\,e^- \rightleftharpoons \text{Pb}_{(s)} + \text{SO}^{2-}_{4(aq)} \quad E^\circ = -0{,}36\,\text{V}$
- $\text{PbO}_{2(s)} + 4\,\text{H}^+ + \text{SO}^{2-}_4 + 2\,e^- \rightleftharpoons \text{PbSO}_{4(s)} + 2\,\text{H}_2\text{O} \quad E^\circ = +1{,}69\,\text{V}$

**Passo 1: Calcular a fem padrão de uma única célula galvânica ($\Delta E^\circ$):**
$$\Delta E^\circ_{\text{célula}} = E^\circ_{\text{cátodo}} - E^\circ_{\text{ânodo}} = (+1{,}69\,\text{V}) - (-0{,}36\,\text{V}) = +2{,}05\,\text{V}$$

**Passo 2: Calcular a tensão total do conjunto associado:**
As células estão conectadas em série ($V_{\text{total}} = \sum V_{\text{célula}}$). Com 6 células idênticas:
$$V_{\text{total}} = 6 \times 2{,}05\,\text{V} = \mathbf{12{,}30\,\text{V}}$$
Isso explica com rigor científico por que as baterias de $12\,\text{V}$ totalmente carregadas apresentam leituras no voltímetro entre $12{,}4\text{ e }12{,}6\,\text{V}$ sob repouso.

### Exemplo 2: Monitoramento de Carga da Bateria por Densimetria
Em oficinas mecânicas antigas e centros automotivos, os técnicos medem o estado de carga da bateria introduzindo um densímetro de sucção no eletrólito.
- **Explicação Físico-Química:** Pela reação global, a descarga consome ácido sulfúrico ($\text{H}_2\text{SO}_4$, que é denso, $1{,}84\,\text{g/cm}^3$) e sintetiza água líquida ($\text{H}_2\text{O}$, densidade $1{,}00\,\text{g/cm}^3$).
- **Bateria 100% Carregada:** Eletrólito rico em ácido $\implies$ densidade $\approx 1{,}28\,\text{g/cm}^3$.
- **Bateria Esgotada/Descarregada:** Eletrólito empobrecido em ácido e rico em água $\implies$ densidade cai para valores próximos de $1{,}10\text{ a }1{,}12\,\text{g/cm}^3$. A medição da propriedade física de densidade reflete diretamente a extensão do equilíbrio químico redox.

## Erros Comuns

| Concepção Incorreta | Realidade Físico-Química e Justificativa Teórica |
| :--- | :--- |
| Tentar recarregar pilhas primárias comuns em carregadores de tomada comerciais. | As reações das pilhas secas primárias produzem gases ($\text{H}_2$, $\text{NH}_3$) e fases sólidas irreversíveis. Forçar corrente reversa pode provocar aquecimento súbito, estufamento violento e explosão do invólucro metálico. |
| Supor que a bateria de íon-lítio contenha lítio metálico puro em seu interior. | Baterias de íon-lítio utilizam compostos de intercalação e íons $\text{Li}^+$ em matrizes lamelares sólidas. O lítio metálico elementar reagiria com inflamabilidade extrema se exposto à umidade atmosférica. |
| Acreditar que células a combustível violem a termodinâmica por não serem limitadas pelo ciclo de Carnot. | Motores térmicos convertem calor em trabalho mecânico (sujeitos a Carnot). Células a combustível convertem energia livre eletroquímica diretamente em trabalho elétrico, sendo governadas pelo limite de $\Delta G / \Delta H$, sem passar por calor intermediário. |
| Imaginar que em uma bateria automotiva ocorra apenas a formação de chumbo e ácido durante a descarga. | A descarga consome o ácido e forma sulfato de chumbo sólido ($\text{PbSO}_4$) insolúvel em ambos os eletrodos; a recarga regenera o ácido sulfúrico. |
| Descartar pilhas e baterias esgotadas em lixo doméstico comum. | Metais pesados (como chumbo, cádmio e mercúrio) e solventes orgânicos inflamáveis lixiviam em aterros sanitários, contaminando lençóis freáticos e bioacumulando em cadeias tróficas. |

## Conexões Interdisciplinares

### 1. Transição Energética e Sustentabilidade: A Eletrificação Veicular
A substituição dos veículos movidos a combustíveis fósseis por veículos elétricos (VEs) alimentados por baterias de íon-lítio constitui o vetor central para mitigar as emissões antropogênicas de gases de efeito estufa ($\text{CO}_2$, $\text{NO}_x$). Um pacote de baterias automotivo moderno opera com arranjos de milhares de células individuais gerenciadas por computador (BMS - Battery Management System), integrando química do estado sólido, nanotecnologia e inteligência computacional para garantir recarga ultrarrápida em menos de 20 minutos e autonomias superiores a $500\,\text{km}$.

### 2. Engenharia de Materiais: O Desafio da Reciclagem de Baterias
O crescimento exponencial da frota elétrica global pressiona a demanda mineral por lítio, cobalto, níquel e manganês. Processos hidrometalúrgicos e pirometalúrgicos avançados de reciclagem utilizam lixiviação ácida seletiva e precipitação fracionada para recuperar mais de $95\%$ dos metais estratégicos de baterias exauridas, fechando o ciclo de economia circular da mineração urbana sustentável.

### 3. Exploração Espacial e Submarina: O Voo das Missões Apollo
Nas missões lunares do Programa Apollo da NASA, células a combustível alimentadas por tanques criogênicos de hidrogênio e oxigênio líquidos geravam toda a eletricidade para os computadores de bordo do Módulo de Comando. Além de fornecer energia elétrica silenciosa e contínua, a reação química sintetizava a água potável pura consumida pelos astronautas durante toda a viagem espacial rumo à Lua.

## Resumo para Revisão

- **Pilhas Primárias:** Não recarregáveis; as reações redox são irreversíveis na prática (ex: Pilha de Leclanché, Pilha Alcalina).
- **Pilhas Secundárias (Acumuladores):** Recarregáveis; as reações redox revertem-se perfeitamente mediante aplicação de corrente contínua externa (ex: Chumbo-ácido, Íon-lítio).
- **Pilha Seca de Leclanché:** Ânodo de zinco, cátodo de grafite/$\text{MnO}_2$, eletrólito ácido de $\text{NH}_4\text{Cl}$. Tensão: $1{,}5\,\text{V}$.
- **Pilha Alcalina:** Ânodo de zinco pulverizado, eletrólito básico de $\text{KOH}$. Maior vida útil e ausência de corrosão ácida precoce.
- **Bateria Chumbo-Ácido:** 6 células associadas em série ($12\,\text{V}$). $\text{Pb}$ (ânodo) e $\text{PbO}_2$ (cátodo) em $\text{H}_2\text{SO}_4$. Ambos os eletrodos convertem-se em $\text{PbSO}_4$ na descarga.
- **Bateria de Íon-Lítio:** Funciona pelo vaivém de íons $\text{Li}^+$ intercalados em matrizes de grafite e óxidos metálicos. Alta densidade energética e voltagem de $3{,}7\,\text{V}$ por célula.
- **Células a Combustível:** Sistemas abertos com injeção contínua de reagentes ($\text{H}_2 + \frac{1}{2}\text{O}_2 \to \text{H}_2\text{O}$). Altíssima eficiência energética sem restrições do Ciclo de Carnot.

## Referências

- ATKINS, Peter; JONES, Loretta; LAVERMAN, Leroy. **Princípios de Química**: Questionando a vida moderna e o meio ambiente. 7. ed. Porto Alegre: Bookman, 2018.
- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**: Ensino Médio — Área de Ciências da Natureza e suas Tecnologias. Brasília: MEC, 2018.
- BROWN, Theodore L. et al. **Química**: A Ciência Central. 13. ed. São Paulo: Pearson Education do Brasil, 2016.
- CHANG, Raymond; GOLDSBY, Kenneth A. **Química**. 11. ed. Porto Alegre: AMGH, 2013.
- FELTRE, Ricardo. **Química**: Físico-Química. v. 2. 6. ed. São Paulo: Moderna, 2004.
- RUSSELL, John B. **Química Geral**. 2. ed. São Paulo: Makron Books, 1994. v. 2.

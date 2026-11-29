---
série: "3ª Série"
disciplina: "Química"
unidade_temática: "Reações Orgânicas"
objeto_de_conhecimento: "Conceitos Mecanísticos Gerais, Cisões Covalentes e Substituições em Alcanos e Haletos"
habilidades: "EM13CNT101, EM13CNT302"
pré-requisitos: "Alcanos, Haletos e Eletronegatividade (qui3-c02-obj1-alcanos-petroleo-combustiveis.md, qui3-c06-obj1-haletos-sulfurados-organometalicos.md)"
nível_dificuldade: "Avançado"
tempo_estimado_de_leitura: "35 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Reações de Substituição", "Cisão Homolítica", "Cisão Heterolítica", "Radicais Livres", "Halogenação Fotoquímica", "Reatividade do Hidrogênio Terciário", "Substituição Nucleofílica SN1 e SN2", "Síntese de Williamson"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); FELTRE, Ricardo. Química: Química Orgânica (Volume 3). Moderna, 2004; ATKINS, Peter; JONES, Loretta. Princípios de Química. Bookman, 2018; SOLOMONS, T. W. Graham; FRYHLE, Craig B. Química Orgânica. LTC, 2012; VOLLHARDT, K. Peter C.; SCHORE, Neil E. Química Orgânica: Estrutura e Função. Bookman, 2013."
---

# Conceitos Mecanísticos Gerais, Cisões Covalentes e Substituições em Alcanos e Haletos

## Conceitos

### 1. Classificação das Cisões de Ligações Covalentes
Uma reação química orgânica processa-se através do rompimento de ligações covalentes em moléculas reagentes e da concomitante formação de novos vínculos estáveis nos produtos. A natureza termodinâmica e eletrônica da quebra de uma ligação covalente entre dois átomos ($\text{A}-\text{B}$) segue dois caminhos fundamentais:

#### A) Cisão Homolítica (Homólise)
Na homólise (do grego *homos*, igual, e *lysis*, quebra), a ligação covalente é cindida de forma perfeitamente **simétrica**: cada um dos dois átomos participantes da ligação retém consigo **um dos elétrons** do par compartilhado:
$$\text{A}-\text{B} \xrightarrow{h\nu \text{ ou } \Delta} \mathbf{\text{A}^\bullet} + \mathbf{\text{B}^\bullet}$$
As espécies químicas geradas são eletricamente neutras, porém contêm um elétron desemparelhado em um de seus orbitais de valência: são denominadas **radicais livres**.
* Condições que favorecem a homólise: Ligações apolares ou pouco polarizadas (como $\text{C}-\text{C}, \text{C}-\text{H}, \text{Cl}-\text{Cl}$), ausência de solventes polares ionizantes e presença de **radiação eletromagnética ultravioleta ($h\nu$)** ou elevadas temperaturas térmicas ($\Delta$).
* Radicais livres são intermediários extraordinariamente reativos e de vida fugaz, que reagem em mecanismos em cadeia de alta energia.

#### B) Cisão Heterolítica (Heterólise)
Na heterólise (do grego *heteros*, diferente), a quebra da ligação covalente ocorre de forma **assimétrica**: o átomo de maior eletronegatividade ($\chi_{\text{B}} > \chi_{\text{A}}$) apropria-se integralmente do **par de elétrons compartilhado**, convertendo-se em um ânion estável, enquanto o átomo menos eletronegativo perde seu elétron de valência, gerando um cátion:
$$\text{A}-\text{B} \xrightarrow{\text{solvente polar}} \mathbf{\text{A}^+} + \mathbf{:\text{B}^-}$$
Quando o átomo de carbono é o centro da cisão heterolítica:
1. **Carbocátion (Cátion Alquila, $\text{R}_3\text{C}^+$):** O carbono perde o par eletrônico e adquire carga formal $+1$, hibridização $sp^2$ planar e um orbital $p$ vazio. Atua como um potente centro **eletrófilo** (ávido por elétrons).
   * A estabilidade dos carbocátions alifáticos é governada pela dispersão da carga positiva pelo efeito indutivo doador ($+I$) e hiperconjugação dos grupos alquila vizinhos:
   $$\mathbf{\text{Carbocátion Terciário } [3^\circ] > \text{Secundário } [2^\circ] > \text{Primário } [1^\circ] > \text{Metila } [^+\text{CH}_3]}$$
2. **Carbânion ($\text{R}_3\text{C}:^-$):** O carbono retém o par de elétrons e assume carga formal $-1$, geometria piramidal ($sp^3$) e atua como um vigoroso centro **nucleófilo** (doador de par eletrônico, base de Lewis).

---

### 2. Reações de Substituição em Alcanos (Mecanismo Radicalar em Cadeia)
Os alcanos (parafinas) possuem ligações $\sigma_{\text{C}-\text{C}}$ e $\sigma_{\text{C}-\text{H}}$ fortes e apolares, sendo quimicamente inertes frente a ácidos concentrados, bases fortes e oxidantes comuns em temperatura ambiente. Contudo, na presença de **luz ultravioleta ($h\nu$)** ou calor vigoroso ($> 300\,^\circ\text{C}$), reagem prontamente com halogênios ($\text{Cl}_2$ e $\text{Br}_2$) através de um mecanismo de **Substituição Radicalar em Cadeia ($S_R$)**, compreendendo três etapas cinéticas canônicas:

#### As Três Etapas da Halogenação Fotoquímica
1. **Iniciação:** A radiação ultravioleta fornece energia para a cisão homolítica da frágil ligação do halogênio ($\text{Cl}-\text{Cl}$), gerando dois radicais cloro atômicos:
   $$\text{Cl}_2 \xrightarrow{h\nu} 2\,\mathbf{\text{Cl}^\bullet}$$
2. **Propagação (Ciclo Autocatalítico):**
   * O radical cloro ataca a molécula do alcano, abstraindo um átomo de hidrogênio e gerando cloreto de hidrogênio gasoso ($\text{HCl}$) e um radical alquila livre centrado no carbono:
   $$\text{CH}_4 + \text{Cl}^\bullet \to \mathbf{^\bullet\text{CH}_3} + \text{HCl}$$
   * O radical alquila gerado ataca outra molécula de $\text{Cl}_2$, capturando um cloro e regenerando um novo radical $\text{Cl}^\bullet$, que perpetua a reação em cadeia:
   $$^\bullet\text{CH}_3 + \text{Cl}_2 \to \mathbf{\text{CH}_3\text{Cl}} + \text{Cl}^\bullet$$
3. **Terminação:** A reação é cessada quando dois radicais colidem mutuamente, aniquilando os elétrons desemparelhados:
   $$\text{Cl}^\bullet + \text{Cl}^\bullet \to \text{Cl}_2 \quad ; \quad ^\bullet\text{CH}_3 + \text{Cl}^\bullet \to \text{CH}_3\text{Cl} \quad ; \quad ^\bullet\text{CH}_3 + ^\bullet\text{CH}_3 \to \text{CH}_3-\text{CH}_3\text{ (etano)}$$

#### Regiosseletividade: Ordem de Facilidade de Saída do Hidrogênio
Quando o alcano possui átomos de carbono de naturezas distintas (primários, secundários e terciários), a substituição do hidrogênio não ocorre de forma estatística aleatória. O ataque do radical halogênio dá-se preferencialmente no carbono que gera o **radical livre alquila termodinamicamente mais estável**:
$$\mathbf{\text{Facilidade de Substituição: } \text{C}_{\text{terciário}} > \text{C}_{\text{secundário}} > \text{C}_{\text{primário}}}$$

* Comparação de Halogênios: O **cloro ($\text{Cl}_2$)** é muito reativo e pouco seletivo (gera misturas complexas de isômeros monoclorados). O **bromo ($\text{Br}_2$)**, por ser menos reativo, é **altamente regiosseletivo**, atacando com mais de 99% de preferência o hidrogênio ancorado no carbono terciário. O iodo ($\text{I}_2$) não reage (termodinamicamente desfavorável) e o flúor ($\text{F}_2$) reage com violência explosiva incontrolável.
* **Nitração e Sulfonação de Alcanos:**
  * Nitração: Reação a quente com vapores de ácido nítrico ($\text{HNO}_3 \to \text{HO}-\text{NO}_2$) formando nitroalcanos ($\text{R}-\text{NO}_2 + \text{H}_2\text{O}$).
  * Sulfonação: Reação com ácido sulfúrico fumegante ($\text{H}_2\text{SO}_4 \to \text{HO}-\text{SO}_3\text{H}$) gerando ácidos alquilsulfônicos ($\text{R}-\text{SO}_3\text{H} + \text{H}_2\text{O}$).

---

### 3. Reações de Substituição Nucleofílica em Haletos Orgânicos
Os haletos de alquila ($\text{R}-X$) possuem uma ligação $\text{C}^{\delta+}-X^{\delta-}$ fortemente polarizada. O carbono deficiente em elétrons sofre facilmente o ataque de espécies nucleofílicas ricas em elétrons ($\text{Nu}^-$ ou $\text{Nu:}$), que substituem o haleto (que atua como grupo de saída abandonador, $X^-$):
$$\text{R}-X + \text{Nu}^- \to \mathbf{\text{R}-\text{Nu}} + X^-$$

Existem dois mecanismos fundamentais concorrentes de Substituição Nucleofílica:

#### A) Mecanismo $S_N2$ (Substituição Nucleofílica Bimolecular)
* **Cinética:** Reação concertada de **etapa única sem formação de intermediários**. A velocidade da reação depende simultaneamente da concentração do substrato e do nucleófilo:
$$v = k\,[\text{R}-X][\text{Nu}^-]$$
* **Mecanismo Espacial:** O nucleófilo ataca o carbono pelo **lado oposto** ao grupo abandonador (ataque pela retaguarda a $180^\circ$). No estado de transição pentacoordenado ativado, a ligação $\text{C}-\text{Nu}$ forma-se ao mesmo tempo em que a ligação $\text{C}-X$ se rompe.
* **Estereoquímica:** Ocorre **inversão completa da configuração espacial tridimensional** em torno do carbono quiral — fenômeno conhecido como **Inversão de Walden** (análogo a um guarda-chuva virado pelo vento).
* **Fator Determinante (Impedimento Estérico):** O ataque pela retaguarda exige caminho desimpedido. Logo, a reatividade $S_N2$ decai com o volume dos grupos vizinhos:
$$\mathbf{\text{Reatividade } S_N2: \text{Metila } (\text{CH}_3X) > \text{Haleto Primário } [1^\circ] > \text{Secundário } [2^\circ] \gg \text{Terciário } [3^\circ\text{ (não reage por } S_N2)]}$$

#### B) Mecanismo $S_N1$ (Substituição Nucleofílica Unimolecular)
* **Cinética:** Processo em **duas etapas consecutivas**. A etapa lenta determinante da velocidade envolve unicamente a dissociação espontânea do haleto:
$$v = k\,[\text{R}-X]$$
* **Etapa 1 (Lenta):** Heterólise da ligação $\text{C}-X$ com saída do haleto e geração de um **carbocátion intermediário planar ($sp^2$)**.
* **Etapa 2 (Rápida):** O nucleófilo ataca o carbocátion planar. Como o orbital $p$ vazio é plano, o ataque pode ocorrer com igual probabilidade por cima ou por baixo da face molecular.
* **Estereoquímica:** Se o substrato for quiral, o ataque bilateral equiprovável resulta na perda da atividade óptica com formação de uma **mistura racêmica (racemização)**.
* **Fator Determinante (Estabilidade do Carbocátion):** A reação exige carbocátions estáveis:
$$\mathbf{\text{Reatividade } S_N1: \text{Haleto Terciário } [3^\circ] > \text{Secundário } [2^\circ] \gg \text{Primário } [1^\circ]}$$

---

### 4. Principais Sínteses Industriais e Laboratoriais via $S_N$
1. **Hidrólise Alcalina de Haletos de Alquila (Obtenção de Álcoois):**
   Aquece-se o haleto com hidróxido de potássio ou sódio em **meio estritamente aquoso**:
   $$\text{CH}_3-\text{CH}_2-\text{Br} + \text{KOH}_{(aq)} \xrightarrow{\Delta} \mathbf{\text{CH}_3-\text{CH}_2-\text{OH}}\text{ (etanol)} + \text{KBr}$$
2. **Síntese de Williamson (Obtenção de Éteres):**
   Reação entre um alcóxido metálico ($\text{R}-\text{O}^-\text{Na}^+$) e um haleto de alquila primário via mecanismo $S_N2$, permitindo a preparação controlada de éteres assimétricos:
   $$\text{CH}_3-\text{O}^-\text{Na}^+ + \text{CH}_3\text{CH}_2-\text{Cl} \to \mathbf{\text{CH}_3-\text{O}-\text{CH}_2\text{CH}_3}\text{ (metoxietano)} + \text{NaCl}$$
3. **Reação com Cianetos Metálicos (Aumento da Cadeia Carbônica):**
   O íon cianeto ($\text{CN}^-$) atua como nucleófilo de carbono, introduzindo um átomo de carbono adicional na cadeia:
   $$\text{R}-X + \text{NaCN} \to \mathbf{\text{R}-\text{C}\equiv\text{N}}\text{ (nitrila)} + \text{Na}X$$
4. **Amonólise de Haletos (Síntese de Hofmann de Aminas):**
   Ataque nucleofílico da amônia sobre haletos gerando aminas primárias:
   $$\text{R}-X + 2\,\text{NH}_3 \to \mathbf{\text{R}-\text{NH}_2} + \text{NH}_4X$$

---

## Exemplos (Na Prática)

### Exemplo 1: Regiosseletividade da Bromação do 2-Metilpropano
Ao submeter o 2-metilpropano (isobutano, $(\text{CH}_3)_3\text{CH}$) à halogenação com bromo molecular ($\text{Br}_2$) sob irradiação ultravioleta a $127\,^\circ\text{C}$, qual será o produto orgânico predominante obtido?

*Resolução Passo a Passo:*
1. **Análise dos Tipos de Hidrogênio Presentes:**
   * A molécula possui 9 hidrogênios equivalentes ligados a carbonos primários (as 3 metilas periféricas: $-\text{CH}_3$).
   * A molécula possui apenas 1 átomo de hidrogênio ligado ao carbono central terciário: $(\text{CH}_3)_3\mathbf{C-H}$.
2. **Comparação de Reatividade Relativa do Bromo:**
   * A facilidade cinética de abstração de hidrogênio pelo radical $\text{Br}^\bullet$ em fase gasosa segue a proporção de velocidades relativas aproximadas:
   $$\text{Hidrogênio Terciário } (1600) \gg \text{Secundário } (82) \gg \text{Primário } (1)$$
3. **Cálculo da Proporção Teórica dos Produtos:**
   * Ataque no carbono terciário: $1\text{ H} \times 1600 = 1600$.
   * Ataque nos carbonos primários: $9\text{ H} \times 1 = 9$.
   * Total de frações reativas: $1600 + 9 = 1609$.
   * Percentual do produto terciário: $\frac{1600}{1609} \times 100 \approx \mathbf{99,4\%}$.
4. **Conclusão:** O produto formado de maneira praticamente exclusiva ($> 99\%$) é o **2-bromo-2-metilpropano** (brometo de *terc*-butila), evidenciando a seletividade soberana do bromo sobre o carbono terciário.

### Exemplo 2: Mecanismo de Inversão de Walden na Síntese de Williamson
Explique o resultado estereoquímico obtido ao reagir o $(R)$-2-bromobutano puro com etóxido de sódio ($\text{CH}_3\text{CH}_2\text{O}^-\text{Na}^+$) em etanol.

*Resolução Passo a Passo:*
1. O 2-bromobutano é um haleto secundário e o íon etóxido é um nucleófilo forte com carga negativa concentrada.
2. Sob essas condições, a reação processa-se preferencialmente pelo mecanismo de **Substituição Nucleofílica Bimolecular ($S_N2$)**.
3. O íon etóxido aproxima-se do carbono quiral pelo lado oposto à saída do íon brometo (ataque pela retaguarda).
4. À medida que a ligação $\text{C}-\text{O}$ se consolida, os três ligantes restantes são forçados a passar por uma conformação planar no estado de transição, invertendo-se no lado oposto (Inversão de Walden).
5. O produto gerado apresenta inversão total de configuração estereoquímica, isolando-se exclusivamente o **$(S)$-2-etoxibutano**.

---

## Erros Comuns

| Erro Frequente | Causa do Erro | Como Evitar Corretamente |
| :--- | :--- | :--- |
| Supor que a cloração do isobutano produz 99% de derivado terciário como na bromação. | Tratar o cloro e o bromo como reagentes de idêntica reatividade e seletividade. | O cloro é muito mais reativo e menos seletivo (proporção relativa $5 : 3,8 : 1$). Na cloração do isobutano, formam-se cerca de 65% de derivado primário e 35% de terciário. **Apenas a bromação é altamente seletiva no terciário**. |
| Achar que uma reação $S_N2$ ocorre em duas etapas com formação de carbocátion. | Confundir o número 2 de "bimolecular" com número de etapas mecanísticas. | O número 2 em $S_N2$ indica que **duas espécies participam da etapa lenta** determinante (lei cinética). O mecanismo $S_N2$ ocorre em **ETAPA ÚNICA concertada sem carbocátions**. |
| Supor que haletos terciários reagem rapidamente via mecanismo $S_N2$. | Desconsiderar o impedimento estérico tridimensional. | O carbono terciário é bloqueado espacialmente por três grupos alquila volumosos; o nucleófilo não consegue atingir a retaguarda. Haletos terciários **reagem exclusivamente por $S_N1$**. |
| Achar que a homólise gera íons positivos e negativos. | Confundir homólise com heterólise. | Homólise reparte os elétrons igualmente gerando **radicais livres eletricamente neutros ($\text{R}^\bullet$)**. Quem gera íons (carbocátions e carbânions) é a **heterólise**. |

---

## Conexões Interdisciplinares

### Bioquímica Molecular e Envelhecimento: Os Radicais Livres e o Estresse Oxidativo
O mecanismo de radicais livres operante na halogenação fotoquímica dos alcanos é análogo aos processos patológicos de degradação celular biológica. Durante a fosforilação oxidativa mitocondrial, cerca de 1% a 2% do oxigênio consumido sofre redução unieletrônica incompleta gerando Espécies Reativas de Oxigênio (EROs), como o radical ânion superóxido ($\text{O}_2^{\bullet-}$) e o radical hidroxila ($\text{OH}^\bullet$). Esses radicais livres atacam as caudas carbônicas insaturadas dos fosfolipídios de membranas celulares em uma reação em cadeia de **peroxidação lipídica**, lesando mitocôndrias e DNA. Enzimas antioxidantes endógenas (superóxido dismutase, catalase) e antioxidantes da dieta (vitamina E, vitamina C e polifenóis) atuam como "sequestradores de radicais livres", doando elétrons para interromper a propagação da cadeia oxidativa.

### Síntese Farmacológica e Fármacos Quirais: O Controle Estereoquímico de Walden
O domínio do mecanismo de inversão de Walden em reações $S_N2$ revolucionou a química farmacêutica fina. Fármacos quirais (como anti-hipertensivos inibidores da ECA e antibióticos) exigem síntese assimétrica pura, visto que frequentemente apenas um dos enantiômeros encaixa-se no sítio ativo enzimático. Ao empregar haletos ópticos puros de partida com configuração conhecida sob condições $S_N2$ rigorosamente controladas, os químicos orgânicos garantem 100% de inversão estereoquímica previsível, eliminando a dispendiosa necessidade de separação e descarte de misturas racêmicas no produto final.

### Engenharia de Materiais e Polímeros: A Cloração do Polietileno
Na tecnologia dos elastômeros sintéticos, o polietileno de alta densidade (PEAD) é submetido à **cloração radicalar heterogênea** em suspensão aquosa sob irradiação luminosa. Os radicais cloro substituem aleatoriamente os átomos de hidrogênio da longa espinha dorsal carbônica saturada. A introdução volumosa e polarizada dos átomos de cloro ao longo da cadeia destrói a cristalinidade regular do polietileno linear original, convertendo o plástico termoplástico rígido em um polímero flexível emborrachado (polietileno clorado, CPE), amplamente empregado na confecção de mangueiras de radiadores automotivos de alta resistência química e térmica.

---

## Resumo para Revisão
* **Cisão Homolítica (Homólise):** Quebra simétrica de ligações covalentes gerando **radicais livres eletricamente neutros ($\text{R}^\bullet$)**, ativada por radiação $UV$ ($h\nu$) ou calor.
* **Cisão Heterolítica (Heterólise):** Quebra assimétrica gerando íons: **carbocátions** ($\text{R}_3\text{C}^+$, eletrófilos planares $sp^2$) e **carbânions** ($\text{R}_3\text{C}:^-$, nucleófilos). Estabilidade de carbocátions: $\text{Terciário} > \text{Secundário} > \text{Primário}$.
* **Substituição Radicalar em Alcanos ($S_R$):** Ocorre em 3 etapas (Iniciação, Propagação em cadeia e Terminação).
* **Regiosseletividade:** Ordem de facilidade de saída do hidrogênio: $\text{C}_{\text{terciário}} > \text{C}_{\text{secundário}} > \text{C}_{\text{primário}}$. O bromo ($\text{Br}_2$) é altamente seletivo no carbono terciário; o cloro é pouco seletivo.
* **Mecanismo $S_N2$:** Etapa única concertada, cinética bimolecular, ataque pela retaguarda com **inversão de Walden** estereoquímica. Favorecido em haletos primários e metila; impedido em terciários.
* **Mecanismo $S_N1$:** Duas etapas com formação de carbocátion intermediário planar, cinética unimolecular e **racemização** óptica. Favorecido em haletos terciários.
* **Sínteses Clássicas:** Hidrólise alcalina aquosa com $\text{KOH}_{(aq)}$ (álcoois), Síntese de Williamson com alcóxidos (éteres) e cianetos metálicos (aumento da cadeia).

---

## Referências
* BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**. Área de Ciências da Natureza e suas Tecnologias no Ensino Médio: Habilidades EM13CNT101 e EM13CNT302. Brasília: MEC, 2018.
* FELTRE, Ricardo. **Química: Química Orgânica**. 6. ed. São Paulo: Moderna, 2004. v. 3.
* ATKINS, Peter; JONES, Loretta; LAVERMAN, Leroy. **Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente**. 7. ed. Porto Alegre: Bookman, 2018.
* SOLOMONS, T. W. Graham; FRYHLE, Craig B.; SNYDER, Scott A. **Química Orgânica**. 12. ed. Rio de Janeiro: LTC, 2018. v. 1.
* VOLLHARDT, K. Peter C.; SCHORE, Neil E. **Química Orgânica: Estrutura e Função**. 6. ed. Porto Alegre: Bookman, 2013.

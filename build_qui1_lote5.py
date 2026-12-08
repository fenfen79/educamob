# -*- coding: utf-8 -*-
"""
Script de Geração e Homologação Automática - Química I
Capítulo 11: Ácidos e Bases de Arrhenius (2 E-books)
Capítulo 12: Sais Inorgânicos e Neutralização (2 E-books)
"""

import os
import subprocess
import sys

if sys.stdout.encoding.lower() != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

BASE_DIR = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra"
VALIDATOR = os.path.join(BASE_DIR, "validador_educamob.py")

C11_OBJ1 = r"""---
série: "1ª Série"
disciplina: "Química"
unidade_temática: "Funções Inorgânicas"
objeto_de_conhecimento: "Dissociação, Ionização e Estudo dos Ácidos de Arrhenius"
habilidades: "EM13CNT101, EM13CNT104, EM13CNT302"
pré-requisitos: "Oxidação, Redução e Cálculo do Número de Oxidação (NOX) (qui1-c10-obj2-oxidacao-reducao-calculo-nox.md)"
nível_dificuldade: "Intermediário"
tempo_estimado_de_leitura: "30 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Ácidos de Arrhenius", "Ionização", "Dissociação Iônica", "Grau de Ionização", "Hidrácidos", "Oxiácidos", "Força Ácida", "Regra de Pauling", "Ácido Sulfúrico", "Ácido Clorídrico"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); FELTRE, Ricardo. Química: Química Geral. Moderna, 2004; ATKINS, Peter; JONES, Loretta. Princípios de Química. Bookman, 2018; BROWN, Theodore L. et al. Química: A Ciência Central. Pearson, 2016; RUSSELL, John B. Química Geral. McGraw-Hill, 1994."
---

# Dissociação, Ionização e Estudo dos Ácidos de Arrhenius

## Conceitos

### 1. A Teoria da Dissociação Eletrolítica de Svante Arrhenius (1887)
No final do século XIX, o químico sueco **Svante Arrhenius** investigou por que determinadas soluções aquosas conduziam corrente elétrica com espantosa facilidade, enquanto outras se comportavam como isolantes elétricos perfeitos (Atkins; Jones, 2018, p. 94). Arrhenius propôs que a passagem de eletricidade através de uma solução líquida depende da presença de partículas carregadas livres dotadas de mobilidade: os **íons**.

A partir dessa constatação, classificou as soluções aquosas em duas categorias fundamentais:
1. **Soluções Não Eletrolíticas:** Formadas pela dissolução de compostos moleculares que não reagem com a água e não produzem íons. As moléculas apenas se dispersam intactas no líquido (como a sacarose, $\text{C}_{12}\text{H}_{22}\text{O}_{11}$, ou o álcool etílico, $\text{C}_2\text{H}_5\text{OH}$). Não conduzem eletricidade.
2. **Soluções Eletrolíticas (Eletrocondutoras):** Formadas pela presença de íons livres em meio aquoso, capazes de migrar ordenadamente em direção a eletrodos de polaridades opostas quando submetidos a uma diferença de potencial elétrico.

---

### 2. A Distinção Físico-Química Crítica: Dissociação Iônica versus Ionização
Para dominar as funções inorgânicas, é imprescindível não confundir esses dois fenômenos microscópicos distintos (Feltre, 2004, p. 154):

#### A) Dissociação Iônica
- Ocorre exclusivamente com **compostos iônicos** (como $\text{NaCl}, \text{KOH}, \text{Ca(OH)}_2$).
- Nesses compostos, os íons (cátions e ânions) **já existiam previamente formados** e aprisionados no retículo cristalino sólido.
- A água atua unicamente como solvente polar cujos dipolos atraem os íons da superfície do cristal (hidratação/solvatação), vencendo a energia reticular e **separando (dissociando)** espacialmente íons preexistentes:
  $$\text{NaCl}_{(s)} \xrightarrow{\text{H}_2\text{O}} \text{Na}^+_{(aq)} + \text{Cl}^-_{(aq)}$$

#### B) Ionização
- Ocorre exclusivamente com **compostos covalentes moleculares** (como $\text{HCl}, \text{H}_2\text{SO}_4, \text{HNO}_3$).
- Nesses compostos, **não existem íons prévios** no estado puro isolado; a substância pura líquida ou gasosa é formada por moléculas neutras unidas por ligações covalentes que não conduzem eletricidade.
- Ao entrar em contato com a água, ocorre uma **reação química** na qual a molécula polar de água quebra heteroliticamente a ligação covalente polar do ácido, **gerando (produzindo)** novos íons que antes não existiam:
  $$\text{HCl}_{(g)} + \text{H}_2\text{O}_{(l)} \to \text{H}_3\text{O}^+_{(aq)} + \text{Cl}^-_{(aq)}$$
  O próton $\text{H}^+$ liberado não permanece isolado como um núcleo nu, mas liga-se coordenadamente a uma molécula de água formando o **íon hidrônio ou hidroxônio** ($\text{H}_3\text{O}^+$). Em notação simplificada corrente, representa-se pedagogicamente por $\text{H}^+_{(aq)}$.

#### C) O Grau de Ionização ($\alpha$)
A intensidade com que um ácido ou eletrólito se ioniza é mensurada quantitativamente pelo **Grau de Ionização** ($\alpha$):
$$\alpha = \frac{\text{número de moléculas efetivamente ionizadas}}{\text{número total de moléculas dissolvidas inicialmente}}$$
Geralmente expresso em porcentagem ($\alpha\%$).

---

### 3. Definição Clássica de Ácido de Arrhenius
Segundo Svante Arrhenius (1887):
> *"Ácido é toda substância molecular que, em solução aquosa, sofre ionização, liberando exclusivamente como cátion o íon hidrogênio ($\text{H}^+$), mais rigorosamente denominado cátion hidrônio ($\text{H}_3\text{O}^+$)."*

---

### 4. Classificação Sistemática dos Ácidos

#### A) Quanto à Presença de Oxigênio na Molécula
1. **Hidrácidos:** Ácidos que **não contêm oxigênio** em sua fórmula molecular.
   - Exemplos: $\text{HCl}$ (ácido clorídrico), $\text{HBr}$ (ácido bromídrico), $\text{HI}$ (ácido iodídrico), $\text{HF}$ (ácido fluorídrico), $\text{H}_2\text{S}$ (ácido sulfídrico) e $\text{HCN}$ (ácido cianídrico).
2. **Oxiácidos:** Ácidos que **contêm oxigênio** ligado covalentemente na molécula.
   - Exemplos: $\text{H}_2\text{SO}_4$ (ácido sulfúrico), $\text{HNO}_3$ (ácido nítrico), $\text{H}_3\text{PO}_4$ (ácido fosfórico), $\text{H}_2\text{CO}_3$ (ácido carbônico).

#### B) Quanto ao Número de Hidrogênios Ionizáveis
Nem todo hidrogênio presente em uma fórmula molecular é capaz de se ionizar. Nos oxiácidos, apenas os hidrogênios **ligados diretamente a átomos de oxigênio ($\text{H}-\text{O}-$)** possuem polaridade suficiente para sofrer ataque hidrolítico da água e liberar $\text{H}^+$.
1. **Monoácidos:** Liberam $1$ próton $\text{H}^+$ por molécula (ex: $\text{HCl}, \text{HNO}_3, \text{HF}$, e o ácido hipofosforoso $\text{H}_3\text{PO}_2$).
2. **Diácidos:** Liberam $2$ prótons $\text{H}^+$ por molécula (ex: $\text{H}_2\text{SO}_4, \text{H}_2\text{CO}_3, \text{H}_2\text{S}$, e o ácido fosforoso $\text{H}_3\text{PO}_3$).
3. **Triácidos:** Liberam $3$ prótons $\text{H}^+$ por molécula (ex: $\text{H}_3\text{PO}_4, \text{H}_3\text{BO}_3$).
4. **Tetrácidos:** Liberam $4$ prótons $\text{H}^+$ por molécula (ex: $\text{H}_4\text{P}_2\text{O}_7$ - ácido pirofosfórico, $\text{H}_4\text{SiO}_4$).

*As Célebres Exceções Estruturais do Fósforo:*
- O **Ácido Fosfórico ($\text{H}_3\text{PO}_4$):** Possui três hidrogênios ligados a oxigênios ($\text{P}(=\text{O})(\text{OH})_3$) $\implies$ **Triácido** (3 hidrogênios ionizáveis).
- O **Ácido Fosforoso ($\text{H}_3\text{PO}_3$):** Possui dois hidrogênios ligados a oxigênios e um hidrogênio ligado diretamente ao átomo central de fósforo ($\text{P}-\text{H}$). Como a ligação $\text{P}-\text{H}$ é apolar e não se rompe em água, ele é um **Diácido** (apenas 2 hidrogênios ionizáveis).
- O **Ácido Hipofosforoso ($\text{H}_3\text{PO}_2$):** Possui apenas um hidrogênio ligado ao oxigênio e dois ligados diretamente ao fósforo $\implies$ **Monoácido** (apenas 1 hidrogênio ionizável).

#### C) Quanto à Força Ácida (Grau de Ionização $\alpha$)
- **Ácidos Fortes:** $\alpha > 50\%$ (ionizam-se quase totalmente em água).
- **Ácidos Moderados ou Semifortes:** $5\% \le \alpha \le 50\%$.
- **Ácidos Fracos:** $\alpha < 5\%$ (a grande maioria das moléculas permanece íntegra na forma molecular não ionizada).

*Critérios Práticos para Previsão de Força:*
1. **Nos Hidrácidos:**
   - *Fortes:* $\text{HI} > \text{HBr} > \text{HCl}$ (grau de ionização superior a $90\%$, decorrente do aumento do raio atômico do halogênio e menor energia de ligação $\text{H}-\text{X}$).
   - *Moderado:* $\text{HF}$ (grau de ionização em torno de $8\%$, devido à forte atração eletrostática do flúor pequeno e ligações de hidrogênio).
   - *Fracos:* Todos os demais hidrácidos ($\text{H}_2\text{S}, \text{HCN}, \text{H}_2\text{Se}$ possuem $\alpha < 1\%$).
2. **Nos Oxiácidos (A Regra Empírica de Pauling):**
   Para um oxiácido genérico de fórmula molecular $\text{H}_x\text{E}\text{O}_y$, calcula-se a diferença aritmética:
   $$m = y - x = (\text{número de átomos de Oxigênio}) - (\text{número de átomos de Hidrogênio ionizável})$$
   - $m = 3 \implies$ **Ácido Muito Forte** (ex: $\text{HClO}_4$, onde $m = 4 - 1 = 3$).
   - $m = 2 \implies$ **Ácido Forte** (ex: $\text{H}_2\text{SO}_4$, onde $m = 4 - 2 = 2$; $\text{HNO}_3$, onde $m = 3 - 1 = 2$).
   - $m = 1 \implies$ **Ácido Moderado** (ex: $\text{H}_3\text{PO}_4$, onde $m = 4 - 3 = 1$; $\text{HNO}_2$, onde $m = 2 - 1 = 1$).
   - $m = 0 \implies$ **Ácido Fraco** (ex: $\text{HClO}$, onde $m = 1 - 1 = 0$; $\text{H}_3\text{BO}_3$, onde $m = 3 - 3 = 0$).
   - *Exceção Vital:* O **Ácido Carbônico ($\text{H}_2\text{CO}_3$)** possui $m = 3 - 2 = 1$, mas é considerado na prática um **ácido fraco**, pois é instável e decompõe-se espontaneamente em água líquida e gás carbônico:
     $$\text{H}_2\text{CO}_{3(aq)} \rightleftharpoons \text{H}_2\text{O}_{(l)} + \text{CO}_{2(g)}$$

---

### 5. Nomenclatura Oficial dos Ácidos (IUPAC)

#### A) Nomenclatura dos Hidrácidos
A regra é universal e direta: adiciona-se o sufixo **"-ídrico"** ao radical do nome do elemento ametálico:
$$\text{Ácido} + \text{nome do elemento/radical} + \mathbf{-ídrico}$$
- $\text{HCl} \implies$ Ácido clor**ídrico**.
- $\text{HBr} \implies$ Ácido brom**ídrico**.
- $\text{HI} \implies$ Ácido iod**ídrico**.
- $\text{HF} \implies$ Ácido fluor**ídrico**.
- $\text{H}_2\text{S} \implies$ Ácido sulf**ídrico** (do latim *sulfur*).
- $\text{HCN} \implies$ Ácido cian**ídrico**.

#### B) Nomenclatura dos Oxiácidos
A nomenclatura apoia-se no **Número de Oxidação (NOX)** do elemento central. Toma-se como referência padrão o ácido terminado em **"-ico"**:

| Estado de Oxidação (NOX) do Elemento Central | Prefixo e Sufixo Oficial | Exemplo com Cloro ($Z=17$) |
|---|---|---|
| NOX $+1$ (muito baixo) | **Ácido hipo-...-oso** | $\text{HClO}$ (Ácido hipocloroso) |
| NOX $+3$ (baixo) | **Ácido ...-oso** | $\text{HClO}_2$ (Ácido cloroso) |
| NOX $+5$ (padrão) | **Ácido ...-ico** | $\text{HClO}_3$ (Ácido clórico) |
| NOX $+7$ (máximo) | **Ácido per-...-ico** | $\text{HClO}_4$ (Ácido perclórico) |

*Ácidos Padrões Fundamentais (-ico):*
- $\text{H}_2\text{SO}_4 \implies$ Ácido sulfúr**ico** (NOX central $\text{S} = +6$).
- $\text{H}_2\text{SO}_3 \implies$ Ácido sulfur**oso** (NOX central $\text{S} = +4$).
- $\text{HNO}_3 \implies$ Ácido nítr**ico** (NOX central $\text{N} = +5$).
- $\text{HNO}_2 \implies$ Ácido nitr**oso** (NOX central $\text{N} = +3$).
- $\text{H}_3\text{PO}_4 \implies$ Ácido fosfór**ico** (NOX central $\text{P} = +5$).
- $\text{H}_2\text{CO}_3 \implies$ Ácido carbôn**ico** (NOX central $\text{C} = +4$).

---

### 6. Ácidos de Amplo Destaque Industrial e Cotidiano
1. **Ácido Sulfúrico ($\text{H}_2\text{SO}_4$):** Considerado o termômetro econômico-industrial de um país. É um líquido viscoso, denso, ávido por água (desidratante violento capaz de carbonizar açúcar e celulose) e oxidante a quente. Empregado em baterias automotivas de chumbo, na fabricação de fertilizantes fosfatados e em refino de petróleo.
2. **Ácido Clorídrico ($\text{HCl}$):** No comércio impuro recebe o nome vulgar de **Ácido Muriático** (usado na decapagem de peças metálicas e limpeza de pisos pós-obra). Em solução aquosa diluída a cerca de $0,5\%$, constitui o **suco gástrico** estomacal humano, ativando a pepsina para digestão proteica e eliminando bactérias.
3. **Ácido Nítrico ($\text{HNO}_3$):** Líquido volátil e fumegante que mancha a pele de amarelo (reação xantoproteica). Essencial na fabricação de fertilizantes nitrogenados (como nitrato de amônio) e explosivos bélicos e de mineração (TNT, nitroglicerina e pólvora sem fumaça).
4. **Ácido Fluorídrico ($\text{HF}$):** Único ácido capaz de **corroer o vidro borossilicato** reagindo com a sílica ($\text{SiO}_2 + 4\,\text{HF} \to \text{SiF}_4 + 2\,\text{H}_2\text{O}$), sendo empregado na gravação artística de vidros e no enriquecimento isotópico do urânio. Deve ser armazenado exclusivamente em frascos plásticos de polietileno ou teflon.

---

## Exemplos (Na Prática)

### Exemplo 1: Equacionamento da Ionização por Etapas do Ácido Sulfúrico
Equacione as duas etapas sucessivas de ionização do ácido sulfúrico $(\text{H}_2\text{SO}_4)$ em água, indicando a força relativa de cada etapa e a equação global resultante.

**Resolução Passo a Passo:**
1. **Primeira Ionização (Muito Forte, $\alpha_1 \approx 100\%$):**
   A primeira molécula de água ataca a ligação $\text{H}-\text{O}$, liberando o primeiro próton quase que instantaneamente:
   $$\text{H}_2\text{SO}_{4(aq)} + \text{H}_2\text{O}_{(l)} \to \text{H}_3\text{O}^+_{(aq)} + \text{HSO}^-_{4(aq)}\quad(\text{ânion hidrogenossulfato ou bissulfato})$$
2. **Segunda Ionização (Moderada, $K_{a2} \approx 1,2 \times 10^{-2}$):**
   A retirada do segundo próton torna-se mais difícil, pois o $\text{H}^+$ precisa desprender-se de um ânion já negativamente carregado ($\text{HSO}_4^-$), sofrendo forte atração eletrostática:
   $$\text{HSO}^-_{4(aq)} + \text{H}_2\text{O}_{(l)} \rightleftharpoons \text{H}_3\text{O}^+_{(aq)} + \text{SO}^{2-}_{4(aq)}\quad(\text{ânion sulfato})$$
3. **Equação de Ionização Total Global:**
   Somando membro a membro as duas etapas e simplificando o intermediário $\text{HSO}_4^-$:
   $$\mathbf{H_2SO_{4(aq)} + 2\,H_2O_{(l)} \to 2\,H_3O^+_{(aq)} + SO^{2-}_{4(aq)}}$$

---

### Exemplo 2: Previsão da Força de Oxiácidos pela Regra de Pauling
Ordene os seguintes oxiácidos em ordem estritamente decrescente de força ácida: Ácido Perclórico ($\text{HClO}_4$), Ácido Hipobromoso ($\text{HBrO}$), Ácido Nítrico ($\text{HNO}_3$) e Ácido Fosfórico ($\text{H}_3\text{PO}_4$).

**Resolução:**
1. Cálculo do parâmetro $m = y - x$ de Pauling para cada espécie:
   - $\text{HClO}_4$: $m = 4 - 1 = \mathbf{3}$ (Ácido Muito Forte).
   - $\text{HNO}_3$: $m = 3 - 1 = \mathbf{2}$ (Ácido Forte).
   - $\text{H}_3\text{PO}_4$: $m = 4 - 3 = \mathbf{1}$ (Ácido Moderado).
   - $\text{HBrO}$: $m = 1 - 1 = \mathbf{0}$ (Ácido Fraco).
2. Ordem decrescente de força:
   $$\mathbf{HClO_4 > HNO_3 > H_3PO_4 > HBrO}$$

---

## Erros Comuns

| Padrão de Erro | Explicação Conceitual | Raciocínio Corretivo |
|---|---|---|
| Afirmar que o ácido clorídrico puro gasoso conduce eletricidade. | O estudante confunde a solução aquosa do ácido com o gás cloreto de hidrogênio puro. | O $\text{HCl}$ puro é um gás molecular covalente; **não possui íons** e não conduz eletricidade. A condução só surge quando ele é dissolvido em água e sofre **ionização química**. |
| Achar que o ácido fosforoso ($\text{H}_3\text{PO}_3$) é um triácido porque tem 3 hidrogênios na fórmula. | O aluno conta o subíndice do hidrogênio sem analisar a geometria molecular. | Apenas hidrogênios ligados a oxigênio sofrem ionização. No $\text{H}_3\text{PO}_3$, um hidrogênio está ligado diretamente ao fósforo ($\text{P}-\text{H}$), sendo **apenas um diácido** (2 hidrogênios ionizáveis). |
| Confundir o sufixo *-ídrico* com o sufixo *-ico*. | O estudante chama o ácido clorídrico de "ácido clórico". | Hidrácidos (sem oxigênio) terminam invariavelmente em **"-ídrico"** ($\text{HCl} \to$ clorídrico). O sufixo **"-ico"** é reservado aos oxiácidos de alto NOX ($\text{HClO}_3 \to$ clórico). |
| Achar que o Ácido Fluorídrico ($\text{HF}$) é um ácido forte porque corrói vidro. | Confunde-se reatividade química específica com o grau de ionização eletrolítico. | A corrosão do vidro é uma reação química afim com o silício; eletroliticamente, o $\text{HF}$ é um **ácido moderado/fraco** ($\alpha \approx 8\%$), pois sua ligação intramolecular $\text{H}-\text{F}$ é muito curta e difícil de quebrar. |

---

## Conexões Interdisciplinares

- **Fisiologia Gastrintestinal e Farmacologia:** A azia e o refluxo gastroesofágico decorrem da hipersecreção de ácido clorídrico no estômago. O tratamento farmacológico moderno utiliza **Inibidores da Bomba de Prótons (IBPs)** como omeprazol e pantoprazol, que bloqueiam enzimaticamente a enzima $\text{H}^+/\text{K}^+$ ATPase parietal gástrica.
- **Geologia e Cavernas Cársticas:** A formação de grutas e estalactites em rochas calcárias decorre da ação dissolvente lenta da água da chuva enriquecida com ácido carbônico ($\text{H}_2\text{CO}_3$), que converte o carbonato de cálcio insolúvel em bicarbonato de cálcio solúvel.
- **Engenharia de Alimentos:** Ácido fosfórico ($\text{H}_3\text{PO}_4$) é utilizado como aditivo acidulante (INS 338) em refrigerantes à base de cola para conferir sabor cítrico pungente e atuar como conservante contra crescimento microbiano.
- **Ecologia e Química Ambiental:** A queima de combustíveis fósseis sulfurosos e a queima de nitrogênio em motores a combustão geram óxidos gasosos ($\text{SO}_2, \text{NO}_2$) que se hidratam na atmosfera formando ácido sulfúrico e ácido nítrico, originando a **Chuva Ácida** com pH inferior a 4,5.

---

## Resumo para Revisão

- **Arrhenius (1887):** Ácido é a substância molecular que, em água, sofre ionização e libera como cátion exclusivamente $\text{H}^+$ (ou hidrônio $\text{H}_3\text{O}^+$).
- **Dissociação vs Ionização:**
  - *Dissociação Iônica:* Separação física de íons preexistentes em compostos iônicos ($\text{NaCl}$).
  - *Ionização:* Reação química da água com moléculas covalentes criando novos íons ($\text{HCl}$).
- **Classificação:**
  - *Composição:* Hidrácidos (sem oxigênio) vs Oxiácidos (com oxigênio).
  - *Hidrogênios Ionizáveis:* Mono, di, tri e tetrácidos. Atenção às exceções: $\text{H}_3\text{PO}_3$ é diácido e $\text{H}_3\text{PO}_2$ é monoácido.
  - *Força:* Grau $\alpha$ (forte $>50\%$, moderado $5-50\%$, fraco $<5\%$).
- **Regra de Pauling nos Oxiácidos ($m = y - x$):** $m = 3$ (muito forte), $m = 2$ (forte), $m = 1$ (moderado), $m = 0$ (fraco). O $\text{H}_2\text{CO}_3$ é fraco por ser instável.
- **Nomenclatura:** Hidrácidos terminam em *-ídrico*. Oxiácidos variam com o NOX: *hipo-...-oso, -oso, -ico, per-...-ico*.
- Próximo tópico recomendado na sequência curricular: [Bases ou Hidróxidos de Arrhenius e Indicadores Ácido-Base](qui1-c11-obj2-bases-arrhenius-indicadores-acido-base.md).

---

## Referências

- ATKINS, Peter; JONES, Loretta. *Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente*. 7. ed. Porto Alegre: Bookman, 2018.
- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*. Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.
- BROWN, Theodore L.; LEMAY, H. Eugene; BURSTEN, Bruce E.; MURPHY, Catherine J.; WOODWARD, Patrick M.; STOLTZFUS, Matthew W. *Química: A Ciência Central*. 13. ed. São Paulo: Pearson Education do Brasil, 2016.
- FELTRE, Ricardo. *Química: Química Geral (Volume 1)*. 6. ed. São Paulo: Moderna, 2004.
- RUSSELL, John B. *Química Geral (Volume 1)*. 2. ed. São Paulo: Makron Books, 1994.

---
> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`qui1-c11-obj1-dissociacao-ionizacao-acidos-arrhenius-exercicios.md`) utilizando a skill **Exercise Creator**.
"""

C11_OBJ2 = r"""---
série: "1ª Série"
disciplina: "Química"
unidade_temática: "Funções Inorgânicas"
objeto_de_conhecimento: "Bases ou Hidróxidos de Arrhenius e Indicadores Ácido-Base"
habilidades: "EM13CNT101, EM13CNT104, EM13CNT307"
pré-requisitos: "Dissociação, Ionização e Estudo dos Ácidos de Arrhenius (qui1-c11-obj1-dissociacao-ionizacao-acidos-arrhenius.md)"
nível_dificuldade: "Intermediário"
tempo_estimado_de_leitura: "30 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Bases de Arrhenius", "Hidróxidos", "Dissociação Iônica", "Hidroxila", "Força Básica", "Solubilidade de Bases", "Indicadores Ácido-Base", "Fenolftaleína", "Soda Cáustica"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); FELTRE, Ricardo. Química: Química Geral. Moderna, 2004; ATKINS, Peter; JONES, Loretta. Princípios de Química. Bookman, 2018; BROWN, Theodore L. et al. Química: A Ciência Central. Pearson, 2016; VOGEL, Arthur Israel. Química Analítica Qualitativa. Mestre Jou, 1981."
---

# Bases ou Hidróxidos de Arrhenius e Indicadores Ácido-Base

## Conceitos

### 1. Definição Clássica de Base de Arrhenius
Na formulação pioneira de Svante Arrhenius em 1887, o comportamento químico antagônico e neutralizador das substâncias alcalinas diante dos ácidos foi sistematizado com base no desprendimento de espécies aniônicas em meio aquoso (Atkins; Jones, 2018, p. 98):

> *"Base (ou hidróxido) é toda substância predominantemente iônica que, ao ser dissolvida em água, sofre dissociação iônica, liberando exclusivamente como ânion o íon **hidróxido (ou hidroxila, $\text{OH}^-$)**."*

Genericamente, a dissociação de uma base formada por um metal de valência $x$ equaciona-se por:
$$\text{M(OH)}_{x(s)} \xrightarrow{\text{H}_2\text{O}} \text{M}^{x+}_{(aq)} + x\,\text{OH}^-_{(aq)}$$
As bases caracterizam-se sensorialmente pelo sabor adstringente ou cáustico ("amarra a boca", análogo ao consumo de uma banana verde ou caqui verde), sensação untuosa e escorregadia ao tato (devido à saponificação imediata dos lipídios da pele humana), capacidade de mudar a cor de corantes vegetais e ação neutralizante diante dos ácidos.

---

### 2. Classificação das Bases

#### A) Quanto ao Número de Hidroxilas na Fórmula
1. **Monobases:** Liberam $1$ ânion hidróxido por unidade-fórmula ao se dissociarem.
   - Exemplos: $\text{NaOH}$ (hidróxido de sódio), $\text{KOH}$ (hidróxido de potássio), $\text{AgOH}$ (hidróxido de prata) e $\text{NH}_4\text{OH}$ (hidróxido de amônio).
2. **Dibases:** Liberam $2$ ânions hidróxido por unidade-fórmula.
   - Exemplos: $\text{Ca(OH)}_2$ (hidróxido de cálcio), $\text{Mg(OH)}_2$ (hidróxido de magnésio), $\text{Ba(OH)}_2$ (hidróxido de bário), $\text{Fe(OH)}_2$ (hidróxido de ferro II).
3. **Tribases:** Liberam $3$ ânions hidróxido por unidade-fórmula.
   - Exemplos: $\text{Al(OH)}_3$ (hidróxido de alumínio), $\text{Fe(OH)}_3$ (hidróxido de ferro III).
4. **Tetrabases:** Liberam $4$ ânions hidróxido por unidade-fórmula.
   - Exemplos: $\text{Pb(OH)}_4$ (hidróxido de chumbo IV), $\text{Sn(OH)}_4$ (hidróxido de estanho IV).

#### B) Quanto à Força Básica (Grau de Dissociação)
A força de uma base decorre diretamente da facilidade com que ela libera ânions hidróxido livres na solução aquosa:
1. **Bases Fortes:** Apresentam grau de dissociação iônica elevado ($\alpha \approx 100\%$). A quase totalidade da porção dissolvida encontra-se dissociada em cátions metálicos e ânions $\text{OH}^-$.
   - **Regra Geral:** São exclusivamente os hidróxidos dos **Metais Alcalinos (Grupo 1: $\text{LiOH, NaOH, KOH, RbOH, CsOH}$)** e dos **Metais Alcalinoterrosos (Grupo 2: $\text{Ca(OH)}_2, \text{Sr(OH)}_2, \text{Ba(OH)}_2$)**.
   - *Exceções Críticas do Grupo 2:* O hidróxido de berílio ($\text{Be(OH)}_2$) e o hidróxido de magnésio ($\text{Mg(OH)}_2$) são considerados **bases fracas**, pois são praticamente insolúveis em água líquida e possuem ligação com pronunciado caráter covalente.
2. **Bases Fracas:** Apresentam grau de dissociação reduzido ($\alpha < 5\%$).
   - Compreendem o **hidróxido de amônio ($\text{NH}_4\text{OH}$)** e **todos os hidróxidos dos demais metais** da Tabela Periódica (metais de transição, alumínio, chumbo, estanho, etc.).

#### C) Quanto à Solubilidade em Água
1. **Bases Solúveis:** Dissolvem-se em grandes quantidades em água. Compreendem as bases dos **Metais Alcalinos (Grupo 1)** e o **Hidróxido de Amônio ($\text{NH}_4\text{OH}$)**.
2. **Bases Parcialmente Solúveis (Pouco Solúveis):** Dissolvem-se em pequenas quantidades. Compreendem as bases dos **Metais Alcalinoterrosos (Grupo 2)**, como $\text{Ca(OH)}_2$ e $\text{Ba(OH)}_2$.
3. **Bases Praticamente Insolúveis:** Praticamente não se dissolvem em água, formando precipitados pastosos ou coloidais coloridos. Compreendem o $\text{Mg(OH)}_2, \text{Be(OH)}_2$ e **todos os hidróxidos dos outros metais** (ex: $\text{Fe(OH)}_3$ precipitado marrom-ferrugem, $\text{Cu(OH)}_2$ azul claro, $\text{Al(OH)}_3$ branco gelatinoso).

---

### 3. O Caso Singular do Hidróxido de Amônio ($\text{NH}_4\text{OH}$)
O hidróxido de amônio é uma exceção fascinante e amplamente cobrada em avaliações acadêmicas:
1. **Natureza Molecular Prévia:** Ao contrário de todas as demais bases inorgânicas (que são sólidas iônicas puras), o hidróxido de amônio **não existe isolado no estado sólido puro**. Ele existe exclusivamente em solução aquosa, formado pela dissolução e reação química do gás amônia ($\text{NH}_{3(g)}$) com a água líquida:
   $$\text{NH}_{3(g)} + \text{H}_2\text{O}_{(l)} \rightleftharpoons \text{NH}^+_{4(aq)} + \text{OH}^-_{(aq)}$$
2. **Paradoxo Solubilidade vs Força:** O $\text{NH}_4\text{OH}$ é uma base **extremamente solúvel em água**, porém é uma base **quimicamente fraca** ($\alpha \approx 1,3\%$). A quase totalidade da amônia dissolvida permanece sob a forma molecular não dissociada de $\text{NH}_3\cdot\text{H}_2\text{O}$.
3. **Volatilidade:** É a única base comum altamente **volátil**, desprendendo vapores pungentes, irritantes e asfixiantes de gás amônia à temperatura ambiente.

---

### 4. Nomenclatura Oficial das Bases (IUPAC)

#### A) Para Elementos Metálicos de NOX Fixo
Quando o elemento metálico forma apenas uma única base (Grupo 1, Grupo 2, $\text{Al}^{3+}, \text{Ag}^+, \text{Zn}^{2+}, \text{NH}_4^+$), a regra é direta:
$$\mathbf{Hidr\acute{o}xido\ de} + \text{nome do elemento}$$
- $\text{NaOH} \implies$ Hidróxido de sódio.
- $\text{KOH} \implies$ Hidróxido de potássio.
- $\text{Ca(OH)}_2 \implies$ Hidróxido de cálcio.
- $\text{Al(OH)}_3 \implies$ Hidróxido de alumínio.
- $\text{AgOH} \implies$ Hidróxido de prata.
- $\text{Zn(OH)}_2 \implies$ Hidróxido de zinco.
- $\text{NH}_4\text{OH} \implies$ Hidróxido de amônio.

#### B) Para Elementos Metálicos de NOX Variável
Quando o metal apresenta múltiplos estados de oxidação (metais de transição como Ferro, Cobre, Chumbo, Estanho, Ouro):
1. **Regra de Stock (Oficial da IUPAC — Recomendada):** Indica-se a valência do metal em algarismos romanos entre parênteses ao final:
   - $\text{Fe(OH)}_2 \implies$ Hidróxido de ferro (II).
   - $\text{Fe(OH)}_3 \implies$ Hidróxido de ferro (III).
   - $\text{CuOH} \implies$ Hidróxido de cobre (I).
   - $\text{Cu(OH)}_2 \implies$ Hidróxido de cobre (II).
2. **Regra Tradicional Clássica (Sufixos *-oso* e *-ico*):**
   - Sufixo **"-oso"** para o menor NOX do metal.
   - Sufixo **"-ico"** para o maior NOX do metal.
   - $\text{Fe(OH)}_2 \implies$ Hidróxido ferr**oso** (NOX $+2$).
   - $\text{Fe(OH)}_3 \implies$ Hidróxido férr**ico** (NOX $+3$).
   - $\text{CuOH} \implies$ Hidróxido cupr**oso** (NOX $+1$).
   - $\text{Cu(OH)}_2 \implies$ Hidróxido cúpr**ico** (NOX $+2$).

---

### 5. Bases de Amplo Destaque Industrial e Social
1. **Hidróxido de Sódio ($\text{NaOH}$ — Soda Cáustica):** Sólido branco higroscópico e deliquescente (absorve umidade do ar até se dissolver em sua própria água). Reage com o dióxido de carbono do ar carbonatando-se. Dissolve a queratina e a gordura animal, sendo amplamente empregado na fabricação de sabões (saponificação alcalina), papel celulósico, desentupidores de esgoto doméstico e purificação de bauxita no Processo Bayer.
2. **Hidróxido de Cálcio ($\text{Ca(OH)}_2$ — Cal Hidratada, Cal Extinta ou Cal Apagada):** Pó branco pouco solúvel obtido pela hidratação da cal virgem ($\text{CaO} + \text{H}_2\text{O} \to \text{Ca(OH)}_2$). Utilizado na construção civil para argamassas e caiação de paredes (pintura a cal), na neutralização da acidez de solos agrícolas (calagem) e no tratamento de efluentes industriais.
3. **Hidróxido de Magnésio ($\text{Mg(OH)}_2$ — Leite de Magnésia):** Suspensão coloidal branca praticamente insolúvel. Utilizada na medicina como antiácido estomacal suave e laxante osmótico. Por ser insolúvel em água, libera ânions $\text{OH}^-$ apenas na presença de ácido clorídrico no estômago, sem queimar as mucosas orais ou esofágicas.

---

### 6. Indicadores Ácido-Base
Os **Indicadores Ácido-Base** são substâncias químicas (geralmente corantes orgânicos que atuam como ácidos ou bases fracos) que possuem a propriedade de **mudar de coloração** em função da concentração de íons $\text{H}^+$ ou hidroxilas no meio aquoso (faixa de transição de pH) (Vogel, 1981, p. 86).

| Indicador | Cor em Meio Fortemente Ácido ($\text{pH} < 7$) | Cor em Meio Neutro ($\text{pH} = 7$) | Cor em Meio Alcalino/Básico ($\text{pH} > 7$) |
|---|---|---|---|
| **Fenolftaleína** | Incolor | Incolor | **Rosa choque / Carmim intenso** |
| **Papel de Tornassol** | **Vermelho** | Roxo / Neutro | **Azul** |
| **Azul de Bromotimol** | **Amarelo** | Verde límpido | **Azul royal** |
| **Alaranjado de Metila** | **Vermelho / Rosa** | Laranja | **Amarelo dourado** |
| **Extrato de Repolho Roxo** | **Vermelho vivo / Rosa** | Roxo / Violeta | **Verde / Amarelo** |

---

## Exemplos (Na Prática)

### Exemplo 1: Equacionamento da Dissociação Iônica e Cálculo de Íons
Considere uma solução aquosa preparada pela dissolução completa de $0,10\,\text{mol}$ de hidróxido de bário puro sólido $(\text{Ba(OH)}_2)$ em água destilada suficiente para perfazer $1,0\,\text{litro}$ de solução. Sabendo que o $\text{Ba(OH)}_2$ é uma dibase forte de metal alcalinoterroso:
1. Escreva a equação química de sua dissociação iônica.
2. Calcule a concentração em $\text{mol/L}$ de cátions de bário $(\text{Ba}^{2+})$ e de ânions hidróxido $(\text{OH}^-)$ na solução final.

**Resolução Passo a Passo:**
1. O hidróxido de bário é um composto iônico sólido formado pelo cátion bivalente $\text{Ba}^{2+}$ e dois ânions hidróxido $\text{OH}^-$. Sua dissociação total em meio aquoso é:
   $$\mathbf{Ba(OH)_{2(s)} \xrightarrow{H_2O} Ba^{2+}_{(aq)} + 2\,OH^-_{(aq)}}$$
2. Pela estequiometria química da equação balanceada, cada $1\,\text{mol}$ de $\text{Ba(OH)}_2$ que se dissocia libera rigorosamente $1\,\text{mol}$ de $\text{Ba}^{2+}$ e **$2\,\text{mols}$ de $\text{OH}^-$**.
3. Como tínhamos $0,10\,\text{mol/L}$ de $\text{Ba(OH)}_2$:
   - Concentração de cátions bário: $[\text{Ba}^{2+}] = 1 \times 0,10\,\text{mol/L} = \mathbf{0,10\,mol/L}$.
   - Concentração de ânions hidróxido: $[\text{OH}^-] = 2 \times 0,10\,\text{mol/L} = \mathbf{0,20\,mol/L}$.

---

### Exemplo 2: O Teste da Fenolftaleína e o Efeito do Sopro Humano
Adicionam-se duas gotas de fenolftaleína a um béquer contendo água e uma pitada de hidróxido de sódio ($\text{NaOH}$). O líquido adquire instantaneamente coloração rosa-carmim viva. Em seguida, um experimentador introduz um canudo plástico e assopra continuamente no interior da solução por alguns minutos. Observa-se que a coloração rosa desbota gradualmente até a solução tornar-se límpida e incolor. Explique o fenômeno químico.

**Mecanismo Químico Passo a Passo:**
1. Inicialmente, o $\text{NaOH}$ dissocia-se completamente, liberando alta concentração de ânions $\text{OH}^-$, tornando o meio fortemente alcalino ($\text{pH} > 9$). Na presença de excesso de $\text{OH}^-$, a estrutura molecular da fenolftaleína desprotona-se e sofre um rearranjo quinoidal conjugado que absorve a luz verde e reflete a cor **rosa-carmim intensa**.
2. Ao assoprar pelo canudo, o experimentador introduz **dióxido de carbono gasoso ($\text{CO}_2$)** proveniente da sua respiração celular pulmonar.
3. O gás carbônico é um óxido ácido que reage com a água formando ácido carbônico instável ($\text{H}_2\text{CO}_3$), o qual reage e **neutraliza os ânions hidróxido** da base:
   $$\text{CO}_{2(g)} + 2\,\text{NaOH}_{(aq)} \to \text{Na}_2\text{CO}_{3(aq)} + \text{H}_2\text{O}_{(l)}$$
4. Com o consumo contínuo da base, o pH da solução cai abaixo da faixa de viragem da fenolftaleína ($\text{pH} < 8,2$). A fenolftaleína retorna à sua conformação molecular lactônica neutra protonada, tornando a solução perfeitamente **incolor**.

---

## Erros Comuns

| Padrão de Erro | Explicação Conceitual | Raciocínio Corretivo |
|---|---|---|
| Dizer que o leite de magnésia é perigoso para ingestão porque é uma base. | O estudante generaliza a causticidade da soda cáustica para todas as bases. | O $\text{Mg(OH)}_2$ é **praticamente insolúvel em água**. Como não libera grandes concentrações de $\text{OH}^-$ livres na boca, não agride tecidos biológicos, agindo suavemente apenas no ácido do estômago. |
| Achar que o hidróxido de amônio ($\text{NH}_4\text{OH}$) é uma base forte porque é muito solúvel. | Confunde-se solubilidade mecânica com força eletrolítica de dissociação. | O $\text{NH}_4\text{OH}$ é muito solúvel em água, mas é uma **base fraca** ($\alpha \approx 1,3\%$), pois a grande maioria permanece na forma de amônia molecular dissolvida ($\text{NH}_3$). |
| Supor que a fenolftaleína fica azul em meio básico. | O estudante confunde as cores do papel de tornassol com as da fenolftaleína. | A fenolftaleína é **incolor em meio ácido/neutro** e fica **rosa-carmim viva em meio alcalino/básico**. Quem fica azul em meio básico é o tornassol e o azul de bromotimol. |
| Escrever a fórmula do hidróxido de ferro III como $\text{FeOH}_3$ sem parênteses. | O aluno esquece que a hidroxila é um ânion poliatômico ($\text{OH}^-$). | Sem os parênteses, o subíndice multiplicaria apenas o átomo de hidrogênio. A notação correta que indica três ânions hidróxido para cada cátion férrico é obrigatoriamente **$\text{Fe(OH)}_3$**. |

---

## Conexões Interdisciplinares

- **Agronomia e Manejo de Solos Tropicais:** Os solos do Cerrado brasileiro são naturalmente ácidos e ricos em íons alumínio tóxicos ($\text{Al}^{3+}$). A prática agrícola da **Calagem** aplica toneladas de calcário moído ($\text{CaCO}_3$ e $\text{MgCO}_3$), cujos carbonatos se hidrolisam gerando hidróxidos que elevam o pH do solo e precipitam o alumínio como $\text{Al(OH)}_3$ insolúvel inerte.
- **Odontologia e Clareamento Dental:** Compostos alcalinos brandos são utilizados para controlar a proliferação da bactéria *Streptococcus mutans*, que fermenta carboidratos e libera ácido lático, o qual desmineraliza o esmalte dentário de hidroxiapatita $(\text{Ca}_{10}(\text{PO}_4)_6(\text{OH})_2)$.
- **Engenharia Civil e Corrosão de Armaduras de Concreto:** O concreto fresco possui pH extremamente alcalino ($\text{pH} \approx 12,5 - 13,5$) devido à presença de $\text{Ca(OH)}_2$. Essa alta basicidade passiva o aço das vigas internas, prevenindo a oxidação. Quando ocorre a carbonatação do concreto por penetração de $\text{CO}_2$ atmosférico, o pH desaba e as armaduras de aço enferrujam, comprometendo edifícios.
- **Bioquímica e Homeostase Sanguínea:** O pH do plasma sanguíneo humano deve ser rigidamente mantido entre $7,35$ e $7,45$. Desvios metabólicos que causem alcalose ($\text{pH} > 7,45$) provocam espasmos musculares severos (tetania) e arritmias cardíacas fatais.

---

## Resumo para Revisão

- **Arrhenius (1887):** Base é a substância predominantemente iônica que, em água, sofre dissociação liberando exclusivamente como ânion o íon hidróxido ($\text{OH}^-$).
- **Classificação:**
  - *Número de $\text{OH}^-$:* Monobases ($\text{NaOH}$), Dibases ($\text{Ca(OH)}_2$), Tribases ($\text{Al(OH)}_3$), Tetrabases ($\text{Pb(OH)}_4$).
  - *Força:* Fortes (Metais Alcalinos e Alcalinoterrosos, exceto $\text{Be}$ e $\text{Mg}$); Fracas ($\text{NH}_4\text{OH}$ e todos os demais metais).
  - *Solubilidade:* Solúveis (Grupo 1 e $\text{NH}_4\text{OH}$); Pouco Solúveis (Grupo 2, exceto $\text{Mg}$); Insolúveis (todas as demais).
- **O Caso do $\text{NH}_4\text{OH}$:** Base solúvel, fraca e volátil, derivada da reação de equilíbrio da amônia gasosa com água ($\text{NH}_3 + \text{H}_2\text{O} \rightleftharpoons \text{NH}_4^+ + \text{OH}^-$).
- **Nomenclatura:** NOX fixo: *Hidróxido de [Metal]*. NOX variável: *Hidróxido de [Metal] (Algarismo Romano de Stock)* ou sufixos *-oso / -ico*.
- **Indicadores:** Fenolftaleína (incolor em ácido $\to$ rosa em base); Tornassol (vermelho em ácido $\to$ azul em base); Azul de Bromotimol (amarelo em ácido $\to$ azul em base).
- Próximo tópico recomendado na sequência curricular: [Reação de Neutralização Total e Sais Normais](qui1-c12-obj1-neutralizacao-sais-normais-nomenclatura.md).

---

## Referências

- ATKINS, Peter; JONES, Loretta. *Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente*. 7. ed. Porto Alegre: Bookman, 2018.
- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*. Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.
- BROWN, Theodore L.; LEMAY, H. Eugene; BURSTEN, Bruce E.; MURPHY, Catherine J.; WOODWARD, Patrick M.; STOLTZFUS, Matthew W. *Química: A Ciência Central*. 13. ed. São Paulo: Pearson Education do Brasil, 2016.
- FELTRE, Ricardo. *Química: Química Geral (Volume 1)*. 6. ed. São Paulo: Moderna, 2004.
- VOGEL, Arthur Israel. *Química Analítica Qualitativa*. 5. ed. São Paulo: Mestre Jou, 1981.

---
> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`qui1-c11-obj2-bases-arrhenius-indicadores-acido-base-exercicios.md`) utilizando a skill **Exercise Creator**.
"""

C12_OBJ1 = r"""---
série: "1ª Série"
disciplina: "Química"
unidade_temática: "Funções Inorgânicas"
objeto_de_conhecimento: "Reação de Neutralização Total e Sais Normais"
habilidades: "EM13CNT101, EM13CNT302"
pré-requisitos: "Bases ou Hidróxidos de Arrhenius e Indicadores Ácido-Base (qui1-c11-obj2-bases-arrhenius-indicadores-acido-base.md)"
nível_dificuldade: "Intermediário"
tempo_estimado_de_leitura: "30 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Sais Inorgânicos", "Neutralização Total", "Salificação", "Sais Normais", "Nomenclatura de Sais", "Regras de Solubilidade", "Retículo Cristalino Iônico"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); FELTRE, Ricardo. Química: Química Geral. Moderna, 2004; ATKINS, Peter; JONES, Loretta. Princípios de Química. Bookman, 2018; BROWN, Theodore L. et al. Química: A Ciência Central. Pearson, 2016; RUSSELL, John B. Química Geral. McGraw-Hill, 1994."
---

# Reação de Neutralização Total e Sais Normais

## Conceitos

### 1. Definição Clássica de Sal Inorgânico segundo Arrhenius
Na clássica sistematização das funções químicas formulada por Svante Arrhenius em 1887, os sais inorgânicos emergem como os produtos da interação mútua de oposição entre ácidos e bases (Atkins; Jones, 2018, p. 102):

> *"Sal é todo composto químico iônico que, em solução aquosa, sofre dissociação iônica liberando pelo menos um cátion diferente do íon hidrogênio ($\text{H}^+$ ou $\text{H}_3\text{O}^+$) e pelo menos um ânion diferente do íon hidróxido ($\text{OH}^-$)."*

Os sais constituem a mais numerosa e variada família de compostos inorgânicos da crosta terrestre e dos oceanos. Em condições ambientes ($25\,^\circ\text{C}$ e $1\,\text{atm}$), todos os sais puros conhecidos são **sólidos cristalinos duros e quebradiços**, mantidos por fortes redes tridimensionais de atração eletrostática culombiana (retículo cristalino iônico), com elevados pontos de fusão e ebulição.

---

### 2. A Reação de Neutralização Total (Salificação)
A reação entre um ácido de Arrhenius e uma base de Arrhenius denomina-se **Reação de Neutralização** ou **Salificação**:
$$\mathbf{\acute{A}cido} + \mathbf{Base} \to \mathbf{Sal} + \mathbf{\acute{A}gua}$$
- **A Essência Físico-Química da Neutralização:**
  No nível submicroscópico e iônico, o ácido fornece cátions hidrogênio ($\text{H}^+$) e a base fornece ânions hidróxido ($\text{OH}^-$). O motor termodinâmico espontâneo e fortemente exotérmico do processo é a união desses dois íons de sinais opostos para formar moléculas estáveis de água líquida fracamente ionizada:
  $$\mathbf{H^+_{(aq)} + OH^-_{(aq)} \to H_2O_{(l)}}\quad(\Delta H \approx -57,3\,\text{kJ/mol})$$
- Os cátions metálicos remanescentes da base e os ânions ametálicos do ácido permanecem solvatados na fase aquosa como íons espectadores. Ao evaporar o solvente água, esses íons aproximam-se ordenadamente e precipitam no estado sólido como cristais do sal puro.

#### A) O Conceito de Neutralização Total
Diz-se que a neutralização é **Total** quando **todos os hidrogênios ionizáveis** fornecidos pelas moléculas do ácido reagem e unem-se a **todas as hidroxilas ($\text{OH}^-$)** fornecidas pelas unidades-fórmula da base, em proporções estequiométricas rigorosamente equivalentes:
$$\text{Quantidade em mols de }\text{H}^+ = \text{Quantidade em mols de }\text{OH}^-$$
O produto iônico resultante dessa neutralização total é denominado **Sal Normal** ou **Sal Neutro**, sendo totalmente desprovido de $\text{H}^+$ ou $\text{OH}^-$ residuais em sua fórmula unitária cristalina.

---

### 3. Mecanismo de Formulação e Cruzamento de Cargas em Sais Normais
Para escrever com correção a fórmula unitária de um sal normal:
1. Identifica-se o cátion metálico gerado pela base ($\text{M}^{x+}$).
2. Identifica-se o ânion ametálico gerado pela ionização do ácido ($\text{A}^{y-}$).
3. Aplica-se a regra da neutralidade elétrica global da matéria (cruzamento eletrostático de valências):
   $$\mathbf{M^{x+} + A^{y-} \implies M_y A_x}$$

*Exemplos de Neutralizações Totais Clássicas:*
- **Neutralização de Monoácido com Monobase ($1:1$):**
  $$\text{HCl}_{(aq)} + \text{NaOH}_{(aq)} \to \mathbf{NaCl_{(aq)}} + \text{H}_2\text{O}_{(l)}$$
- **Neutralização de Diácido com Monobase ($1:2$):**
  Para neutralizar os dois $\text{H}^+$ do $\text{H}_2\text{SO}_4$, são necessários dois $\text{OH}^-$, exigindo duas unidades de $\text{NaOH}$:
  $$\text{H}_2\text{SO}_{4(aq)} + 2\,\text{NaOH}_{(aq)} \to \mathbf{Na_2SO_{4(aq)}} + 2\,\text{H}_2\text{O}_{(l)}$$
- **Neutralização de Monoácido com Dibase ($2:1$):**
  $$2\,\text{HCl}_{(aq)} + \text{Ca(OH)}_{2(aq)} \to \mathbf{CaCl_{2(aq)}} + 2\,\text{H}_2\text{O}_{(l)}$$
- **Neutralização de Diácido com Dibase ($1:1$):**
  $$\text{H}_2\text{SO}_{4(aq)} + \text{Ca(OH)}_{2(aq)} \to \mathbf{CaSO_{4(s)}} + 2\,\text{H}_2\text{O}_{(l)}$$
- **Neutralização Cruzada ($3:2$): Triácido com Dibase:**
  Para neutralizar o ácido fosfórico ($\text{H}_3\text{PO}_4$) com hidróxido de cálcio ($\text{Ca(OH)}_2$): o mínimo múltiplo comum entre $3$ e $2$ é $6$. São necessários $2$ mols do triácido ($6\,\text{H}^+$) e $3$ mols da dibase ($6\,\text{OH}^-$):
  $$2\,\text{H}_3\text{PO}_{4(aq)} + 3\,\text{Ca(OH)}_{2(aq)} \to \mathbf{Ca_3(PO_4)_{2(s)}} + 6\,\text{H}_2\text{O}_{(l)}$$

---

### 4. A Nomenclatura Oficial dos Sais Normais (IUPAC)
A denominação sistemática de qualquer sal inorgânico é obtida unindo-se o **nome do ânion** originário do ácido ao **nome do cátion** originário da base (Feltre, 2004, p. 168):
$$\mathbf{Nome\ do\ \hat{A}nion} + \mathbf{de} + \mathbf{Nome\ do\ C\acute{a}tion}$$

#### A) A Tabela de Transformação de Sufixos do Ácido para o Ânion
A terminação do nome do ácido original determina o sufixo correspondente do ânion segundo o clássico mnemônico da Química brasileira (*"Te mato, te pico, te meto no bico, te piro no gico"*):

| Sufixo no Ácido Originário | Sufixo no Ânion do Sal | Exemplo de Ácido | Ânion Formado | Sal com Sódio ($\text{Na}^+$) |
|---|---|---|---|---|
| **-ídrico** (hidrácido) | **-eto** | $\text{HCl}$ (clor**ídrico**) | $\text{Cl}^-$ (clor**eto**) | $\text{NaCl}$ (Clor**eto** de sódio) |
| **-oso** (menor NOX) | **-ito** | $\text{HNO}_2$ (nitr**oso**) | $\text{NO}_2^-$ (nitr**ito**) | $\text{NaNO}_2$ (Nitr**ito** de sódio) |
| **-ico** (maior NOX) | **-ato** | $\text{HNO}_3$ (nítr**ico**) | $\text{NO}_3^-$ (nitr**ato**) | $\text{NaNO}_3$ (Nitr**ato** de sódio) |

#### B) Tabela Consagrada dos Principais Ânions Inorgânicos

- **Ânions com Terminação "-eto" (derivados de hidrácidos):**
  - $\text{F}^- \implies$ Fluor**eto**
  - $\text{Cl}^- \implies$ Clor**eto**
  - $\text{Br}^- \implies$ Brom**eto**
  - $\text{I}^- \implies$ Iod**eto**
  - $\text{S}^{2-} \implies$ Sulf**eto**
  - $\text{CN}^- \implies$ Cian**eto**
- **Ânions com Terminação "-ito" e "-ato" (derivados de oxiácidos):**
  - $\text{SO}_3^{2-} \implies$ Sulf**ito** (de $\text{H}_2\text{SO}_3$)
  - $\text{SO}_4^{2-} \implies$ Sulf**ato** (de $\text{H}_2\text{SO}_4$)
  - $\text{NO}_2^- \implies$ Nitr**ito** (de $\text{HNO}_2$)
  - $\text{NO}_3^- \implies$ Nitr**ato** (de $\text{HNO}_3$)
  - $\text{CO}_3^{2-} \implies$ Carbon**ato** (de $\text{H}_2\text{CO}_3$)
  - $\text{PO}_4^{3-} \implies$ Fosf**ato** (de $\text{H}_3\text{PO}_4$)
  - $\text{ClO}^- \implies$ Hipoclor**ito** (de $\text{HClO}$)
  - $\text{ClO}_2^- \implies$ Clor**ito** (de $\text{HClO}_2$)
  - $\text{ClO}_3^- \implies$ Clor**ato** (de $\text{HClO}_3$)
  - $\text{ClO}_4^- \implies$ Perclor**ato** (de $\text{HClO}_4$)
  - $\text{MnO}_4^- \implies$ Permangan**ato** (de $\text{HMnO}_4$)
  - $\text{CrO}_4^{2-} \implies$ Crom**ato**
  - $\text{Cr}_2\text{O}_7^{2-} \implies$ Dicrom**ato**

---

### 5. Regras Práticas de Solubilidade dos Sais em Água
A previsão analítica da solubilidade de um sal em água destilada a $25\,^\circ\text{C}$ é indispensável para identificar reações de precipitação em laboratório (Brown et al., 2016, p. 122):

1. **Sais Universalmente Solúveis (Sem Exceção):**
   - Todos os sais contendo cátions de **Metais Alcalinos (Grupo 1: $\text{Li}^+, \text{Na}^+, \text{K}^+, \text{Rb}^+, \text{Cs}^+$)**.
   - Todos os sais contendo o cátion **Amônio ($\text{NH}_4^+$)**.
   - Todos os **Nitratos ($\text{NO}_3^-$)**, **Nitritos ($\text{NO}_2^-$)**, **Acetatos ($\text{CH}_3\text{COO}^-$)** e **Cloratos ($\text{ClO}_3^-$)**.
2. **Haletos (Cloretos $\text{Cl}^-$, Brometos $\text{Br}^-$, Iodetos $\text{I}^-$):**
   - A regra geral é que são **Solúveis**.
   - *Exceções Insolúveis:* Quando combinados com os cátions de metais pesados **Prata ($\text{Ag}^+$)**, **Chumbo ($\text{Pb}^{2+}$)** e **Mercúrio I ($\text{Hg}_2^{2+}$)** (mnemônico: *"Hoje Prata e Chumbo"* — formam precipitados como $\text{AgCl}_{(s)}$ branco e $\text{PbI}_{2(s)}$ amarelo ouro).
3. **Sulfatos ($\text{SO}_4^{2-}$):**
   - A regra geral é que são **Solúveis**.
   - *Exceções Insolúveis:* Sulfatos de **Bário ($\text{BaSO}_4$)**, **Chumbo ($\text{PbSO}_4$)**, **Estrôncio ($\text{SrSO}_4$)** e **Cálcio ($\text{CaSO}_4$, pouco solúvel)**.
4. **Carbonatos ($\text{CO}_3^{2-}$), Fosfatos ($\text{PO}_4^{3-}$), Sulfetos ($\text{S}^{2-}$) e Cromatos ($\text{CrO}_4^{2-}$):**
   - A regra geral é que são **Praticamente Insolúveis**.
   - *Exceções Solúveis:* Apenas quando combinados com cátions do **Grupo 1** ou com **$\text{NH}_4^+$** (e no caso de sulfetos, os do Grupo 2 também solubilizam).

---

## Exemplos (Na Prática)

### Exemplo 1: Equacionamento Completo da Reação de Neutralização e Nomeação do Sal
Equacione a reação química de neutralização total entre o ácido nítrico aquoso ($\text{HNO}_3$) e o hidróxido de bário aquoso ($\text{Ba(OH)}_2$). Forneça a equação molecular balanceada, a equação iônica completa, a equação iônica simplificada e dê o nome oficial do sal formado.

**Resolução Passo a Passo:**
1. **Equação Molecular Balanceada:**
   O ácido nítrico é um monoácido ($1\,\text{H}^+$) e o hidróxido de bário é uma dibase ($2\,\text{OH}^-$). São necessários $2$ mols de ácido para cada $1\,\text{mol}$ de base:
   $$2\,\text{HNO}_{3(aq)} + \text{Ba(OH)}_{2(aq)} \to \mathbf{Ba(NO_3)_{2(aq)}} + 2\,\text{H}_2\text{O}_{(l)}$$
2. **Equação Iônica Completa:**
   Como ambos os reagentes e o sal formado são eletrólitos fortes solúveis em água:
   $$2\,\text{H}^+_{(aq)} + 2\,\text{NO}^-_{3(aq)} + \text{Ba}^{2+}_{(aq)} + 2\,\text{OH}^-_{(aq)} \to \text{Ba}^{2+}_{(aq)} + 2\,\text{NO}^-_{3(aq)} + 2\,\text{H}_2\text{O}_{(l)}$$
3. **Equação Iônica Simplificada (Eliminando Íons Espectadores $\text{Ba}^{2+}$ e $\text{NO}_3^-$):**
   $$2\,\text{H}^+_{(aq)} + 2\,\text{OH}^-_{(aq)} \to 2\,\text{H}_2\text{O}_{(l)} \implies \mathbf{H^+_{(aq)} + OH^-_{(aq)} \to H_2O_{(l)}}$$
4. **Nome Oficial do Sal Formado ($\text{Ba(NO}_3)_2$):**
   - O ácido originário é o ácido nítr**ico** $\implies$ o ânion correspondente é o nitr**ato** ($\text{NO}_3^-$).
   - O cátion metálico é o bário ($\text{Ba}^{2+}$).
   - Nome oficial: **Nitrato de bário**.

---

### Exemplo 2: Previsão de Reação de Precipitação com Formação de Sal Insolúvel
Ao misturar em um béquer uma solução aquosa incolor de nitrato de prata ($\text{AgNO}_3$) com uma solução aquosa incolor de cloreto de sódio ($\text{NaCl}$), observa-se a formação instantânea de uma turbidez leitosa espessa que se deposita no fundo na forma de um precipitado branco. Explique o fenômeno à luz das regras de solubilidade dos sais.

**Resolução Físico-Química:**
1. Ao misturar as duas soluções, colocam-se em contato mútuo quatro íons livres: $\text{Ag}^+_{(aq)}, \text{NO}^-_{3(aq)}, \text{Na}^+_{(aq)}$ e $\text{Cl}^-_{(aq)}$.
2. Os possíveis novos pares iônicos formados são: $\text{NaNO}_3$ e $\text{AgCl}$.
3. Consultando as regras de solubilidade:
   - O $\text{NaNO}_3$ (nitrato de metal alcalino) é **extremamente solúvel** e permanece totalmente dissociado na água.
   - O cloreto de prata ($\text{AgCl}$) é uma das raras exceções insolúveis da família dos cloretos ($\text{Ag}^+, \text{Pb}^{2+}, \text{Hg}_2^{2+}$).
4. Assim que os íons $\text{Ag}^+$ e $\text{Cl}^-$ se tocam, sua atração eletrostática supera a energia de hidratação da água, empacotando-se instantaneamente em um retículo cristalino insolúvel que precipita:
   $$\text{AgNO}_{3(aq)} + \text{NaCl}_{(aq)} \to \mathbf{AgCl_{(s)}\downarrow} + \text{NaNO}_{3(aq)}$$
   Equação iônica líquida essencial: $\mathbf{Ag^+_{(aq)} + Cl^-_{(aq)} \to AgCl_{(s)}}$.

---

## Erros Comuns

| Padrão de Erro | Explicação Conceitual | Raciocínio Corretivo |
|---|---|---|
| Esquecer de balancear os coeficientes estequiométricos na reação de neutralização. | O aluno junta simplesmente $\text{H}_2\text{SO}_4 + \text{NaOH} \to \text{NaSO}_4 + \text{H}_2\text{O}$ violando valências. | A neutralização exige balancear a carga: o sulfato é bivalente ($\text{SO}_4^{2-}$) e o sódio é monovalente ($\text{Na}^+$). A fórmula correta exige dois sódios ($\mathbf{Na_2SO_4}$), requerendo $2\,\text{NaOH}$ e gerando $2\,\text{H}_2\text{O}$. |
| Chamar o sal $\text{NaCl}$ de "clorato de sódio". | O estudante confunde o sufixo *-eto* com *-ato*. | Sais derivados de hidrácidos (sem oxigênio, como $\text{HCl} \to$ clorídrico) terminam obrigatoriamente em **"-eto"** ($\text{NaCl} \implies$ **cloreto** de sódio). O termo *clorato* é exclusivo do oxissal $\text{NaClO}_3$. |
| Achar que todo sal inorgânico é solúvel em água. | O estudante associa todo sal ao sal de cozinha comum. | Centenas de sais minerais são **completamente insolúveis em água**, como o carbonato de cálcio ($\text{CaCO}_3$, mármore), o sulfato de bário ($\text{BaSO}_4$) e o cloreto de prata ($\text{AgCl}$). |
| Supor que a água da neutralização surge do nada. | O estudante ignora a união física dos íons $\text{H}^+$ e $\text{OH}^-$. | A água é o produto termodinâmico central da reação: cada cátion $\text{H}^+$ fornecido pelo ácido une-se a um ânion $\text{OH}^-$ fornecido pela base formando uma molécula de $\text{H}_2\text{O}$. |

---

## Conexões Interdisciplinares

- **Medicina Diagnóstica e Radiologia:** O sulfato de bário ($\text{BaSO}_4$) é administrado por via oral a pacientes antes de radiografias do trato gastrintestinal (contraste radiológico baritado). Embora os íons de bário $(\text{Ba}^{2+})$ sejam extremamente cardiotóxicos e letais em solução, o $\text{BaSO}_4$ é tão insolúvel em água que atravessa o tubo digestivo sem ser absorvido pelo organismo humano.
- **Engenharia e Indústria de Papel:** O processo Kraft de produção de celulose utiliza uma mistura concentrada de sulfeto de sódio ($\text{Na}_2\text{S}$) e hidróxido de sódio para degradar a lignina que une as fibras de madeira.
- **Geologia Sedimentar e Espeleologia:** O carbonato de cálcio ($\text{CaCO}_3$), sal insolúvel derivado da neutralização de $\text{H}_2\text{CO}_3$ com $\text{Ca(OH)}_2$, é a rocha constituinte dos recifes de corais marinhos, das conchas de moluscos e de montanhas inteiras de calcário e mármore.
- **Oceanografia Química:** A salinidade média dos oceanos da Terra é de cerca de $35\,\text{g}$ de sais dissolvidos por quilograma de água do mar, sendo constituída por $85\%$ de $\text{NaCl}$, acompanhado de sais dissolvidos de magnésio ($\text{MgCl}_2, \text{MgSO}_4$), sulfatos e cálcio.

---

## Resumo para Revisão

- **Definição de Sal:** Composto iônico que, em água, dissocia-se liberando cátion diferente de $\text{H}^+$ e ânion diferente de $\text{OH}^-$.
- **Reação de Neutralização:** $\text{Ácido} + \text{Base} \to \text{Sal} + \text{Água}$. A essência química do processo é: $\text{H}^+ + \text{OH}^- \to \text{H}_2\text{O}$.
- **Sal Normal (Neutro):** Produto da neutralização estequiométrica total de todos os $\text{H}^+$ por todos os $\text{OH}^-$, sem resíduos ácidos ou básicos na fórmula unitária.
- **Nomenclatura Oficial:** Nome do Ânion + de + Nome do Cátion:
  - Ácido terminado em *-ídrico* $\implies$ Sal terminado em **-eto**.
  - Ácido terminado em *-oso* $\implies$ Sal terminado em **-ito**.
  - Ácido terminado em *-ico* $\implies$ Sal terminado em **-ato**.
- **Solubilidade:** Sais do Grupo 1, de $\text{NH}_4^+$ e de nitratos são sempre solúveis. Haletos são solúveis (exceto $\text{Ag}^+, \text{Pb}^{2+}, \text{Hg}_2^{2+}$). Sulfatos são solúveis (exceto $\text{Ba}^{2+}, \text{Pb}^{2+}, \text{Sr}^{2+}, \text{Ca}^{2+}$). Carbonatos e fosfatos são geralmente insolúveis.
- Próximo tópico recomendado na sequência curricular: [Neutralização Parcial, Sais Especiais e Aplicações Cotidianas](qui1-c12-obj2-sais-especiais-aplicacoes-importantes.md).

---

## Referências

- ATKINS, Peter; JONES, Loretta. *Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente*. 7. ed. Porto Alegre: Bookman, 2018.
- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*. Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.
- BROWN, Theodore L.; LEMAY, H. Eugene; BURSTEN, Bruce E.; MURPHY, Catherine J.; WOODWARD, Patrick M.; STOLTZFUS, Matthew W. *Química: A Ciência Central*. 13. ed. São Paulo: Pearson Education do Brasil, 2016.
- FELTRE, Ricardo. *Química: Química Geral (Volume 1)*. 6. ed. São Paulo: Moderna, 2004.
- RUSSELL, John B. *Química Geral (Volume 1)*. 2. ed. São Paulo: Makron Books, 1994.

---
> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`qui1-c12-obj1-neutralizacao-sais-normais-nomenclatura-exercicios.md`) utilizando a skill **Exercise Creator**.
"""

C12_OBJ2 = r"""---
série: "1ª Série"
disciplina: "Química"
unidade_temática: "Funções Inorgânicas"
objeto_de_conhecimento: "Neutralização Parcial, Sais Especiais e Aplicações Cotidianas"
habilidades: "EM13CNT104, EM13CNT307"
pré-requisitos: "Reação de Neutralização Total e Sais Normais (qui1-c12-obj1-neutralizacao-sais-normais-nomenclatura.md)"
nível_dificuldade: "Intermediário"
tempo_estimado_de_leitura: "30 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Neutralização Parcial", "Hidrogenossais", "Bicarbonato de Sódio", "Hidroxissais", "Sais Duplos", "Sais Hidratados", "Água de Cristalização", "Aplicações de Sais"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); FELTRE, Ricardo. Química: Química Geral. Moderna, 2004; ATKINS, Peter; JONES, Loretta. Princípios de Química. Bookman, 2018; BROWN, Theodore L. et al. Química: A Ciência Central. Pearson, 2016; RUSSELL, John B. Química Geral. McGraw-Hill, 1994."
---

# Neutralização Parcial, Sais Especiais e Aplicações Cotidianas

## Conceitos

### 1. O Fenômeno da Neutralização Parcial
Em muitas transformações químicas industriais e biológicas, a reação entre um ácido e uma base não ocorre na proporção estequiométrica exata requerida para a eliminação total de todos os íons $\text{H}^+$ ou $\text{OH}^-$. Quando há uma quantidade estequiometricamente insuficiente de um dos reagentes para consumir todos os sítios reativos do outro, ocorre a **Neutralização Parcial** (Atkins; Jones, 2018, p. 106).

A neutralização parcial gera duas classes nobres de sais que conservam frações de funções originais em sua própria rede cristalina:

---

### 2. Hidrogenossais (Sais Ácidos)

#### A) Origem Química
Ocorrem quando um **poliácido** (diácido ou triácido) reage com uma quantidade insuficiente de base. Como resultado, **apenas parte dos hidrogênios ionizáveis é neutralizada**, permanecendo um ou mais átomos de hidrogênio incorporados à estrutura cristalina do ânion do sal.
- *Exemplo Paradigmático:* Neutralização parcial do ácido carbônico ($\text{H}_2\text{CO}_3$, diácido) com hidróxido de sódio na proporção estequiométrica de $1:1$ (em vez de $1:2$):
  $$\text{H}_2\text{CO}_{3(aq)} + \text{NaOH}_{(aq)} \to \mathbf{NaHCO_{3(aq)}} + \text{H}_2\text{O}_{(l)}$$
  O sal resultante é o **Bicarbonato de Sódio** (ou hidrogenocarbonato de sódio).
- Outro exemplo: Neutralização parcial do ácido sulfúrico com hidróxido de potássio na proporção $1:1$:
  $$\text{H}_2\text{SO}_{4(aq)} + \text{KOH}_{(aq)} \to \mathbf{KHSO_{4(aq)}} + \text{H}_2\text{O}_{(l)}$$
  Origina o **Hidrogenossulfato de Potássio** (ou bissulfato de potássio).

#### B) Nomenclatura dos Hidrogenossais
Existem três sistemas aceitos pela IUPAC:
1. **Prefixo "Hidrogeno-" no Ânion:** Adiciona-se o prefixo *hidrogeno-* (ou *di-hidrogeno-*, quando restarem dois hidrogênios) ao nome do ânion padrão:
   - $\text{NaHCO}_3 \implies$ **Hidrogenocarbonato de sódio**.
   - $\text{NaHSO}_4 \implies$ **Hidrogenossulfato de sódio**.
   - $\text{NaH}_2\text{PO}_4 \implies$ **Di-hidrogenofosfato de sódio**.
   - $\text{Na}_2\text{HPO}_4 \implies$ **Monoidrogenofosfato de sódio**.
2. **Denominação "Sal Ácido":** Nome do ânion + o adjetivo *ácido* + de + metal:
   - $\text{NaHCO}_3 \implies$ **Carbonato monoácido de sódio**.
   - $\text{NaH}_2\text{PO}_4 \implies$ **Fosfato diácido de sódio**.
3. **Prefixo Tradicional "Bi-":** Aplicável exclusivamente a diácidos quando exatamente metade dos hidrogênios foi neutralizada:
   - $\text{NaHCO}_3 \implies$ **Bicarbonato de sódio**.
   - $\text{NaHSO}_4 \implies$ **Bissulfato de sódio**.
   - $\text{NaHSO}_3 \implies$ **Bissulfito de sódio**.

---

### 3. Hidroxissais (Sais Básicos)

#### A) Origem Química
Ocorrem quando uma **polibase** (dibase ou tribase) reage com uma quantidade insuficiente de ácido. Apenas parte das hidroxilas ($\text{OH}^-$) é neutralizada, restando um ou mais grupos hidróxido incorporados à estrutura do sal.
- *Exemplo:* Neutralização parcial do hidróxido de cálcio com ácido clorídrico na proporção $1:1$ (em vez de $1:2$):
  $$\text{Ca(OH)}_{2(aq)} + \text{HCl}_{(aq)} \to \mathbf{Ca(OH)Cl_{(aq)}} + \text{H}_2\text{O}_{(l)}$$
- *Exemplo com Tribase:*
  $$\text{Al(OH)}_{3(s)} + \text{HCl}_{(aq)} \to \mathbf{Al(OH)_2Cl_{(s)}} + \text{H}_2\text{O}_{(l)}$$

#### B) Nomenclatura dos Hidroxissais
1. **Prefixo "Hidróxi-" no Ânion:**
   - $\text{Ca(OH)Cl} \implies$ **Hidroxicloreto de cálcio**.
   - $\text{Al(OH)}_2\text{Cl} \implies$ **Di-hidroxicloreto de alumínio**.
2. **Denominação "Sal Básico":**
   - $\text{Ca(OH)Cl} \implies$ **Cloreto monobásico de cálcio**.
   - $\text{Al(OH)}_2\text{Cl} \implies$ **Cloreto dibásico de alumínio**.

---

### 4. Outras Classes Especiais de Sais Inorgânicos

#### A) Sais Duplos ou Mistos
São sais que apresentam em sua rede cristalina **dois cátions metálicos diferentes** ligados a um único ânion, ou **dois ânions diferentes** coordenados a um único cátion (Feltre, 2004, p. 176):
1. **Sal Duplo quanto ao Cátion:** Origina-se da neutralização total de um poliácido com duas bases de cátions distintos:
   $$\text{H}_2\text{SO}_4 + \text{NaOH} + \text{KOH} \to \mathbf{NaKSO_4} + 2\,\text{H}_2\text{O}$$
   Nome: **Sulfato duplo de sódio e potássio**.
2. **Sal Duplo quanto ao Ânion:** Origina-se da neutralização de uma polibase com dois ácidos distintos:
   $$\text{Ca(OH)}_2 + \text{HCl} + \text{HClO} \to \mathbf{Ca(Cl)(ClO)} + 2\,\text{H}_2\text{O}$$
   Nome: **Cloreto-hipoclorito de cálcio** (constituinte ativo do pó de branqueamento e desinfecção de piscinas).

#### B) Sais Hidratados (Água de Cristalização)
Ao evaporar lentamente soluções aquosas de certos sais inorgânicos, uma quantidade estequiométrica rigorosamente definida de moléculas de água líquida incorpora-se fisicamente aos interstícios do retículo cristalino sólido através de atrações íon-dipolo ordenadas, constituindo a chamada **Água de Cristalização** ou de hidratação.
- A água de cristalização **não torna o sal úmido ou molhado**; o sólido é perfeitamente seco e cristalino ao toque manual.
- *Notação Química:* Representa-se a fórmula do sal anidro seguida de um ponto central e o número inteiro de moléculas de água agregadas:
  - $\text{CuSO}_4\cdot 5\text{H}_2\text{O} \implies$ **Sulfato de cobre (II) pentahidratado** (cristais azul-turquesa vivos). Ao ser aquecido acima de $110\,^\circ\text{C}$, perde a água de hidratação, convertendo-se em $\text{CuSO}_4$ anidro cinza-esbranquiçado.
  - $\text{CaSO}_4\cdot 2\text{H}_2\text{O} \implies$ **Sulfato de cálcio di-hidratado** (mineral gipsita natural). Ao ser calcinado e desidratado parcialmente, forma o **Gesso comercial** ($\text{CaSO}_4\cdot \frac{1}{2}\text{H}_2\text{O}$).
  - $\text{MgSO}_4\cdot 7\text{H}_2\text{O} \implies$ **Sulfato de magnésio hepta-hidratado** (Sal de Epsom / Sal Amargo laxativo).
  - *O Curioso "Galo do Tempo":* O cloreto de cobalto II anidro ($\text{CoCl}_2$) possui coloração azul intensa. Quando a umidade relativa do ar aumenta, o sal absorve vapor d'água atmosférico e converte-se em cloreto de cobalto II hexa-hidratado ($\text{CoCl}_2\cdot 6\text{H}_2\text{O}$), que possui coloração rosa viva, servindo como higrômetro decorativo popular.

---

### 5. Sais de Extrema Relevância no Cotidiano e na Indústria
1. **Cloreto de Sódio ($\text{NaCl}$):** O sal de cozinha refinado por evaporação da água marinha. Matéria-prima de toda a indústria cloro-álcali para produção de cloro gasoso ($\text{Cl}_2$), gás hidrogênio ($\text{H}_2$) e soda cáustica ($\text{NaOH}$) via eletrólise em salmoura concentrada. É também o principal conservante alimentício tradicional por dessecação bacteriana osmótica.
2. **Carbonato de Sódio ($\text{Na}_2\text{CO}_3$ — Barrilha ou Soda):** Sal alcalino obtido industrialmente pelo secular Processo Solvay. Empregado massivamente na fabricação de vidros comuns (como fundente da sílica), tratamento de águas duras municipais e fabricação de sabões em pó.
3. **Bicarbonato de Sódio ($\text{NaHCO}_3$):** Hidrogenossal com propriedades anfóteras brandas. Utilizado como antiácido estomacal, componente ativo de **fermentos químicos em pó** para bolos (decompõe-se com o calor liberando gás carbônico que faz a massa expandir: $2\,\text{NaHCO}_3 \xrightarrow{\Delta} \text{Na}_2\text{CO}_3 + \text{H}_2\text{O} + \text{CO}_2\uparrow$), desodorizador de geladeiras e carga de extintores de incêndio de pó químico seco.
4. **Hipoclorito de Sódio ($\text{NaClO}$):** Comercializado em solução aquosa diluída a cerca de $2,0\%\text{ a }2,5\%$ sob a denominação popular de **Água Sanitária** (ou cloro líquido). Possui ação bactericida, virucida e descolorante/alvejante monumental devido ao seu alto poder oxidante contra biomoléculas patogênicas.
5. **Nitrato de Potássio ($\text{KNO}_3$ — Salitre do Chile ou Nitro):** Sal oxidante vigoroso utilizado na produção secular da **Pólvora Negra** tradicional ($75\%\,\text{KNO}_3 + 15\%\,\text{C} + 10\%\,\text{S}$), além de adubo nitrogenado-potássico nobre na agricultura de alta tecnologia.
6. **Carbonato de Cálcio ($\text{CaCO}_3$):** Sal insolúvel formador de calcários, estalactites, conchas e mármore. Utilizado na fabricação do cimento Portland e na calagem de solos ácidos.

---

## Exemplos (Na Prática)

### Exemplo 1: O Mecanismo Químico do Fermento Químico em Bolos
Por que o bicarbonato de sódio $(\text{NaHCO}_3)$ faz bolos e pães crescerem no forno, e por que os fermentos comerciais modernos misturam bicarbonato com fosfato monocálcico?

**Mecanismo Químico Passo a Passo:**
1. **Decomposição Térmica Espontânea:**
   Quando a massa do bolo atinge temperaturas superiores a $60\,^\circ\text{C}-80\,^\circ\text{C}$ no forno, o bicarbonato de sódio sofre pirólise térmica interna:
   $$2\,\text{NaHCO}_{3(s)} \xrightarrow{\Delta} \text{Na}_2\text{CO}_{3(s)} + \text{H}_2\text{O}_{(g)} + \mathbf{CO_{2(g)}\uparrow}$$
   As bolhas de dióxido de carbono gasoso formadas ficam aprisionadas na rede de glúten viscosa da massa, expandindo-se volumetricamente com o calor e criando a textura fofa e aerada do bolo.
2. **A Função do Ácido no Fermento Moderno:**
   A decomposição térmica simples deixa como resíduo o carbonato de sódio ($\text{Na}_2\text{CO}_3$), que possui sabor amargo alcalino desagradável e coloração amarelada na massa. Para evitar isso, os fabricantes adicionam ao fermento um sal ácido sólido (como o di-hidrogenofosfato de cálcio, $\text{Ca(H}_2\text{PO}_4)_2$, ou bitartarato de potássio). Na presença de água líquida, o sal ácido reage com o bicarbonato:
   $$\text{NaHCO}_3 + \text{H}^+ \to \text{Na}^+ + \text{H}_2\text{O} + \mathbf{CO_2\uparrow}$$
   O gás carbônico é liberado em dobro com altíssima eficiência e sem deixar resíduos alcalinos amargos na sobremesa.

---

### Exemplo 2: A Pega e o Endurecimento do Gesso na Construção Civil e Ortopedia
Explique a transformação física e química que ocorre quando o gesso em pó comercial $(\text{CaSO}_4\cdot \frac{1}{2}\text{H}_2\text{O})$ é misturado com água líquida para moldar uma placa decorativa ou imobilizar um membro fraturado no hospital.

**Resolução e Termoquímica:**
1. O mineral natural extraído de jazidas é a gipsita, que consiste no sulfato de cálcio di-hidratado: $\text{CaSO}_4\cdot 2\text{H}_2\text{O}$.
2. Na fábrica, a gipsita é calcinada em fornos rotativos a cerca de $150\,^\circ\text{C}$, sofrendo desidratação parcial controlada e originando o hemi-hidratado (gesso em pó comercial):
   $$\text{CaSO}_4\cdot 2\text{H}_2\text{O}_{(s)} \xrightarrow{\Delta} \mathbf{CaSO_4\cdot \frac{1}{2}H_2O_{(s)}} + \frac{3}{2}\,\text{H}_2\text{O}_{(g)}$$
3. No momento do uso na obra ou hospital, adiciona-se água líquida ao pó. Ocorre uma reação de reidratação exotérmica (libera calor sensível ao toque):
   $$\text{CaSO}_4\cdot \frac{1}{2}\text{H}_2\text{O}_{(s)} + \frac{3}{2}\,\text{H}_2\text{O}_{(l)} \to \mathbf{CaSO_4\cdot 2H_2O_{(s)}}$$
4. Durante a reidratação (fenômeno de "pega do gesso"), milhões de microcristais aciculares (em forma de agulha) de gipsita crescem e entrelaçam-se intimamente em uma malha rígida compacta, ocorrendo simultaneamente uma sutil expansão volumétrica de cerca de $0,3\%$ que preenche com perfeição os detalhes do molde antes de endurecer completamente.

---

## Erros Comuns

| Padrão de Erro | Explicação Conceitual | Raciocínio Corretivo |
|---|---|---|
| Acreditar que o bicarbonato de sódio é um ácido porque tem hidrogênio na fórmula. | O estudante vê o átomo de hidrogênio e classifica a substância como ácido. | O $\text{NaHCO}_3$ é um **sal** (especificamente um hidrogenossal). Quando dissolvido em água, o ânion bicarbonato sofre hidrólise salina gerando leve alcalinidade ($\text{pH} \approx 8,3$), atuando como antiácido. |
| Achar que o sal hidratado está "molhado" ou úmido. | O aluno imagina que as moléculas de água formam uma poça líquida em volta do sal. | As moléculas de água estão **quimicamente coordenadas** em posições fixas do retículo cristalino seco (água de cristalização). O pó é perfeitamente seco e cristalino. |
| Misturar água sanitária ($\text{NaClO}$) com produtos à base de amoníaco na limpeza doméstica. | O morador junta múltiplos produtos de limpeza achando que aumentará a eficácia desinfetante. | **Mistura extremamente perigosa e letal!** O hipoclorito oxida a amônia gerando cloraminas gasosas tóxicas ($\text{NH}_2\text{Cl}, \text{NHCl}_2$), que causam queimaduras pulmonares graves e edema agudo de glote. |
| Supor que a calagem do solo é feita com cloreto de sódio. | Confunde-se a palavra "calagem" com salinização. | A calagem utiliza sais básicos insolúveis como o **carbonato de cálcio ($\text{CaCO}_3$)** para corrigir a acidez; o $\text{NaCl}$ jamais deve ser lançado na lavoura, pois saliniza e desertifica o solo. |

---

## Conexões Interdisciplinares

- **Fisiologia Renal e Tampão Bicarbonato:** A estabilidade do pH sanguíneo humano depende do **Sistema Tampão Ácido Carbônico/Bicarbonato de Sódio** ($\text{H}_2\text{CO}_3 / \text{NaHCO}_3$). Quando a respiração celular gera excesso de acidez metabólica, os íons bicarbonato capturam prótons ($\text{H}^+ + \text{HCO}_3^- \to \text{H}_2\text{CO}_3 \to \text{H}_2\text{O} + \text{CO}_2$), permitindo a eliminação do ácido volátil via pulmões.
- **Geologia e Cavernas de Cristal:** Na Mina de Naica, no México, cavernas subterrâneas abrigam os maiores cristais do planeta Terra: gigantescas vigas de gipsita e selenita ($\text{CaSO}_4\cdot 2\text{H}_2\text{O}$) com mais de $12\text{ metros}$ de comprimento, desenvolvidas por deposição hidrotérmica lenta ao longo de meio milhão de anos.
- **História da Arte e Arqueologia:** A técnica pictórica do afresco renascentista (como as pinturas de Michelangelo no teto da Capela Sistina) baseia-se na aplicação de pigmentos minerais sobre argamassa fresca de hidróxido de cálcio; conforme a argamassa seca, ela reage com o $\text{CO}_2$ do ar, convertendo-se em carbonato de cálcio cristalino e aprisionando as cores para sempre na rocha.
- **Engenharia de Incêndios:** Extintores de pó químico à base de fosfato monoamônico ($(\text{NH}_4)\text{H}_2\text{PO}_4$) são extintores polivalentes da Classe ABC, fundindo-se sobre a brasa de materiais sólidos e isolando o oxigênio atmosférico.

---

## Resumo para Revisão

- **Neutralização Parcial:** Ocorre quando reagentes reagem em proporções estequiométricas incompletas.
- **Hidrogenossais (Sais Ácidos):** Provenientes da neutralização parcial de poliácidos; conservam hidrogênios ionizáveis no ânion ($\text{NaHCO}_3, \text{KHSO}_4$).
- **Hidroxissais (Sais Básicos):** Provenientes da neutralização parcial de polibases; conservam hidroxilas no sal ($\text{Ca(OH)Cl}$).
- **Sais Duplos:** Possuem dois cátions distintos ($\text{NaKSO}_4$) ou dois ânions distintos ($\text{Ca(Cl)(ClO)}$).
- **Sais Hidratados:** Possuem quantidade estequiométrica definida de moléculas de água coordenadas no retículo cristalino ($\text{CuSO}_4\cdot 5\text{H}_2\text{O}$, gesso $\text{CaSO}_4\cdot \frac{1}{2}\text{H}_2\text{O}$).
- **Aplicações Célebres:** $\text{NaCl}$ (indústria cloro-álcali e cozinha), $\text{NaHCO}_3$ (fermentos e antiácido), $\text{Na}_2\text{CO}_3$ (vidros), $\text{NaClO}$ (água sanitária desinfetante), $\text{CaCO}_3$ (calcário e cimento).
- Próximo tópico recomendado na sequência curricular: [Definição, Classificação e Nomenclatura dos Óxidos](qui1-c13-obj1-classificacao-nomenclatura-oxidos.md).

---

## Referências

- ATKINS, Peter; JONES, Loretta. *Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente*. 7. ed. Porto Alegre: Bookman, 2018.
- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*. Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.
- BROWN, Theodore L.; LEMAY, H. Eugene; BURSTEN, Bruce E.; MURPHY, Catherine J.; WOODWARD, Patrick M.; STOLTZFUS, Matthew W. *Química: A Ciência Central*. 13. ed. São Paulo: Pearson Education do Brasil, 2016.
- FELTRE, Ricardo. *Química: Química Geral (Volume 1)*. 6. ed. São Paulo: Moderna, 2004.
- RUSSELL, John B. *Química Geral (Volume 1)*. 2. ed. São Paulo: Makron Books, 1994.

---
> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`qui1-c12-obj2-sais-especiais-aplicacoes-importantes-exercicios.md`) utilizando a skill **Exercise Creator**.
"""

EBOOKS = [
    {
        "name": "qui1_c11_1",
        "content": C11_OBJ1,
        "dest": os.path.join(BASE_DIR, "content", "medio", "1-serie", "quimica", "cap-11-acidos-e-bases-inorganicos", "ebooks", "qui1-c11-obj1-dissociacao-ionizacao-acidos-arrhenius.md")
    },
    {
        "name": "qui1_c11_2",
        "content": C11_OBJ2,
        "dest": os.path.join(BASE_DIR, "content", "medio", "1-serie", "quimica", "cap-11-acidos-e-bases-inorganicos", "ebooks", "qui1-c11-obj2-bases-arrhenius-indicadores-acido-base.md")
    },
    {
        "name": "qui1_c12_1",
        "content": C12_OBJ1,
        "dest": os.path.join(BASE_DIR, "content", "medio", "1-serie", "quimica", "cap-12-sais-inorganicos", "ebooks", "qui1-c12-obj1-neutralizacao-sais-normais-nomenclatura.md")
    },
    {
        "name": "qui1_c12_2",
        "content": C12_OBJ2,
        "dest": os.path.join(BASE_DIR, "content", "medio", "1-serie", "quimica", "cap-12-sais-inorganicos", "ebooks", "qui1-c12-obj2-sais-especiais-aplicacoes-importantes.md")
    }
]

def main():
    print("=== INICIANDO GERAÇÃO E VALIDAÇÃO: CAPÍTULOS 11 E 12 ===")
    for item in EBOOKS:
        name = item["name"]
        content = item["content"].strip()
        dest = item["dest"]
        temp_draft = os.path.join(BASE_DIR, f"temp_draft_{name}.md")
        
        words = len(content.split())
        print(f"\n[*] Rascunho '{name}' gerado com {words} palavras.")
        
        with open(temp_draft, "w", encoding="utf-8") as f:
            f.write(content + "\n")
            
        cmd = [sys.executable, VALIDATOR, temp_draft, dest]
        res = subprocess.run(cmd, capture_output=True, text=True)
        
        print(f"[*] Validador exit code: {res.returncode}")
        if res.stdout:
            print(res.stdout.strip())
        if res.stderr:
            print("[STDERR]", res.stderr.strip())
            
        if res.returncode != 0:
            print(f"[ERRO CRÍTICO] Falha na validação de {name}!")
            sys.exit(1)
            
        if os.path.exists(temp_draft):
            os.remove(temp_draft)
            
    print("\n=== CAPÍTULOS 11 E 12 CONCLUÍDOS E VALIDADOS COM SUCESSO! ===")

if __name__ == "__main__":
    main()

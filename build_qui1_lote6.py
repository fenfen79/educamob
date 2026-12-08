# -*- coding: utf-8 -*-
"""
Script de Geração e Homologação Automática - Química I
Capítulo 13: Óxidos Inorgânicos e Meio Ambiente (2 E-books)
Capítulo 14: Reações Químicas e seu Balanceamento (2 E-books)
"""

import os
import subprocess
import sys

if sys.stdout.encoding.lower() != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

BASE_DIR = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra"
VALIDATOR = os.path.join(BASE_DIR, "validador_educamob.py")

C13_OBJ1 = r"""---
série: "1ª Série"
disciplina: "Química"
unidade_temática: "Funções Inorgânicas"
objeto_de_conhecimento: "Definição, Classificação e Nomenclatura dos Óxidos"
habilidades: "EM13CNT101, EM13CNT302"
pré-requisitos: "Neutralização Parcial, Sais Especiais e Aplicações Cotidianas (qui1-c12-obj2-sais-especiais-aplicacoes-importantes.md)"
nível_dificuldade: "Intermediário"
tempo_estimado_de_leitura: "30 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Óxidos", "Compostos Binários", "Óxidos Básicos", "Óxidos Ácidos", "Anidridos", "Óxidos Anfóteros", "Óxidos Neutros", "Peróxidos", "Superóxidos"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); FELTRE, Ricardo. Química: Química Geral. Moderna, 2004; ATKINS, Peter; JONES, Loretta. Princípios de Química. Bookman, 2018; BROWN, Theodore L. et al. Química: A Ciência Central. Pearson, 2016; RUSSELL, John B. Química Geral. McGraw-Hill, 1994."
---

# Definição, Classificação e Nomenclatura dos Óxidos

## Conceitos

### 1. Definição Rigorosa de Óxido
Na química inorgânica moderna, a definição de óxido assenta-se em dois critérios estritos e cumulativos (Atkins; Jones, 2018, p. 112):

> *"Óxido é todo **composto binário** (formado exclusivamente por dois elementos químicos diferentes) no qual o **oxigênio é o elemento mais eletronegativo** da combinação."*

#### A) A Exceção Fundamental dos Fluoretos de Oxigênio
Como o elemento químico flúor ($\text{F}$) é o único elemento de toda a Tabela Periódica que possui eletronegatividade superior à do oxigênio ($E_{\text{F}} = 4,0 > E_{\text{O}} = 3,5$), os compostos formados exclusivamente entre oxigênio e flúor — como o difluoreto de oxigênio ($\text{OF}_2$) e o difluoreto de dioxigênio ($\text{O}_2\text{F}_2$) — **NÃO SÃO ÓXIDOS**. Neles, o oxigênio adquire estados de oxidação positivos ($\text{NOX} = +2$ e $+1$, respectivamente), sendo classificados rigorosamente pela IUPAC como **fluoretos**.

#### B) Fórmula Geral dos Óxidos
Um óxido inorgânico ordinário qualquer possui a representação estequiométrica:
$$\mathbf{E_x O_y}$$
Onde $E$ representa o elemento ligado ao oxigênio, com número de oxidação $+y$ (ou valência $y$), e $x$ e $y$ são coeficientes inteiros simplificados decorrentes da bivalência usual do oxigênio ($\text{O}^{2-}$).

---

### 2. Classificação Sistemática dos Óxidos quanto ao Comportamento Químico
Os óxidos dividem-se em famílias funcionais com base no seu caráter ácido-básico e na sua reatividade perante a água, ácidos e bases (Feltre, 2004, p. 182):

#### A) Óxidos Básicos
São formados pela ligação do oxigênio com **metais de baixa eletronegatividade e baixo estado de oxidação (geralmente $\text{NOX} = +1$ ou $+2$)**, sobretudo metais alcalinos (Grupo 1) e alcalinoterrosos (Grupo 2).
- Apresentam acentuado **caráter iônico** e retículo cristalino sólido.
- **Reações Fundamentais:**
  1. *Com Água:* Reagem exotermicamente originando uma **Base (Hidróxido)**:
     $$\mathbf{\acute{O}xido\ B\acute{a}sico} + \mathbf{H_2O} \to \mathbf{Base}$$
     Exemplo: $\text{Na}_2\text{O}_{(s)} + \text{H}_2\text{O}_{(l)} \to 2\,\text{NaOH}_{(aq)}$; $\text{CaO}_{(s)} + \text{H}_2\text{O}_{(l)} \to \text{Ca(OH)}_{2(aq)}$.
  2. *Com Ácidos:* Reagem neutralizando-os, originando **Sal e Água** (comportamento de base):
     $$\mathbf{\acute{O}xido\ B\acute{a}sico} + \mathbf{\acute{A}cido} \to \mathbf{Sal} + \mathbf{\acute{A}gua}$$
     Exemplo: $\text{CaO}_{(s)} + 2\,\text{HCl}_{(aq)} \to \text{CaCl}_{2(aq)} + \text{H}_2\text{O}_{(l)}$.

#### B) Óxidos Ácidos (ou Anidridos de Ácidos)
São formados pela união do oxigênio com **ametais** ou com **metais de transição em estados de oxidação muito elevados ($\text{NOX} \ge +5, +6, +7$)**, como $\text{CrO}_3$ e $\text{Mn}_2\text{O}_7$.
- Apresentam caráter predominantemente **covalente molecular**.
- **Reações Fundamentais:**
  1. *Com Água:* Hidratam-se originando um **Oxiácido correspondente**:
     $$\mathbf{\acute{O}xido\ \acute{A}cido} + \mathbf{H_2O} \to \mathbf{\acute{A}cido}$$
     Exemplos: $\text{SO}_3 + \text{H}_2\text{O} \to \text{H}_2\text{SO}_4$; $\text{CO}_2 + \text{H}_2\text{O} \rightleftharpoons \text{H}_2\text{CO}_3$; $\text{P}_2\text{O}_5 + 3\,\text{H}_2\text{O} \to 2\,\text{H}_3\text{PO}_4$.
  2. *Com Bases:* Reagem neutralizando-as, originando **Sal e Água** (comportamento de ácido):
     $$\mathbf{\acute{O}xido\ \acute{A}cido} + \mathbf{Base} \to \mathbf{Sal} + \mathbf{\acute{A}gua}$$
     Exemplo: $\text{CO}_{2(g)} + \text{Ca(OH)}_{2(aq)} \to \text{CaCO}_{3(s)}\downarrow + \text{H}_2\text{O}_{(l)}$.

#### C) Óxidos Anfóteros
São óxidos que apresentam um comportamento dual de "camaleão químico": **comportam-se como óxidos básicos na presença de ácidos fortes, e comportam-se como óxidos ácidos na presença de bases fortes**, gerando em ambos os casos sal e água.
- São sólidos covalentes/iônicos insolúveis em água formados por metais de transição ou representativos em estados de oxidação intermediários ($+3$ ou $+4$), destacando-se quatro membros fundamentais que devem ser decorados para exames:
  $$\mathbf{ZnO}\text{ (óxido de zinco)},\quad \mathbf{Al_2O_3}\text{ (óxido de alumínio)},\quad \mathbf{PbO}\text{ (óxido de chumbo)},\quad \mathbf{SnO}\text{ (óxido de estanho)}$$
- *Exemplo de Comportamento Anfótero do $\text{ZnO}$:*
  - Com ácido forte: $\text{ZnO} + 2\,\text{HCl} \to \text{ZnCl}_2 + \text{H}_2\text{O}$ (atua como base).
  - Com base forte: $\text{ZnO} + 2\,\text{NaOH} + \text{H}_2\text{O} \to \text{Na}_2[\text{Zn(OH)}_4]$ (zincato de sódio, atua como ácido).

#### D) Óxidos Neutros (ou Indiferentes)
São óxidos moleculares formados por ametais que **NÃO REAGEM com a água, NÃO REAGEM com ácidos e NÃO REAGEM com bases** em condições ordinárias.
- São gases incolores muito estáveis e pouco solúveis. Compreendem uma tríade clássica mandatória:
  $$\mathbf{CO}\text{ (monóxido de carbono)},\quad \mathbf{NO}\text{ (monóxido de nitrogênio)},\quad \mathbf{N_2O}\text{ (óxido nitroso / gás hilariante)}$$

#### E) Óxidos Duplos, Mistos ou Salinos
São sólidos cristalinos que se comportam quimicamente como se fossem constituídos pela associação e fusão estequiométrica de **dois óxidos distintos do mesmo elemento**, exibindo a fórmula geral empírica:
$$\mathbf{M_3O_4} \iff \mathbf{MO \cdot M_2O_3}$$
- **Magnetita ($\text{Fe}_3\text{O}_4$):** Mineral ferromagnético formado pela união de óxido de ferro II e óxido de ferro III: $\text{FeO} \cdot \text{Fe}_2\text{O}_3$.
- **Zarcão ($\text{Pb}_3\text{O}_4$):** Pigmento antiferrugem alaranjado formado por $2\,\text{PbO} \cdot \text{PbO}_2$.
- *Reação com Ácido:* Reagem com ácidos fortes gerando uma **mistura de dois sais de valências diferentes e água**:
  $$\text{Fe}_3\text{O}_4 + 8\,\text{HCl} \to \text{FeCl}_2 + 2\,\text{FeCl}_3 + 4\,\text{H}_2\text{O}$$

#### F) Peróxidos e Superóxidos
1. **Peróxidos:** Compostos que contêm o grupo ânion **peróxido $(\text{O}_2^{2-})$**, onde os dois átomos de oxigênio encontram-se ligados entre si por uma ligação covalente simples homonuclear $(-\text{O}-\text{O}-)$, fazendo com que o oxigênio apresente **$\text{NOX} = -1$**.
   - Formados tipicamente por hidrogênio ($\text{H}_2\text{O}_2$, água oxigenada), metais alcalinos ($\text{Na}_2\text{O}_2$) e alcalinoterrosos ($\text{BaO}_2$).
   - *Reação Típica:* Reagem com água líquida ou ácidos gerando hidróxidos/sais e liberando peróxido de hidrogênio ($\text{H}_2\text{O}_2$).
2. **Superóxidos:** Compostos contendo o ânion **$(\text{O}_2^-)$**, onde o oxigênio possui estado de oxidação fracionário **$\text{NOX} = -1/2$** (ex: $\text{KO}_2, \text{CsO}_2$). Reagem com umidade liberando oxigênio gasoso puro ($\text{O}_2$), sendo empregados em máscaras respiratórias autônomas de submarinos e naves espaciais.

---

### 3. Nomenclatura Oficial dos Óxidos (IUPAC)

#### A) Nomenclatura de Óxidos Iônicos (Óxidos Básicos)
1. **Para Metais de NOX Fixo (Grupos 1, 2, $\text{Al}^{3+}, \text{Ag}^+, \text{Zn}^{2+}$):**
   $$\mathbf{\acute{O}xido\ de} + \text{nome do metal}$$
   - $\text{Na}_2\text{O} \implies$ Óxido de sódio.
   - $\text{CaO} \implies$ Óxido de cálcio.
   - $\text{Al}_2\text{O}_3 \implies$ Óxido de alumínio.
   - $\text{ZnO} \implies$ Óxido de zinco.
2. **Para Metais de NOX Variável (Regra de Stock):**
   - $\text{FeO} \implies$ Óxido de ferro (II) ou óxido ferroso.
   - $\text{Fe}_2\text{O}_3 \implies$ Óxido de ferro (III) ou óxido férrico.
   - $\text{Cu}_2\text{O} \implies$ Óxido de cobre (I) ou óxido cuproso.
   - $\text{CuO} \implies$ Óxido de cobre (II) ou óxido cúprico.

#### B) Nomenclatura de Óxidos Moleculares Covalentes (Prefixos Gregos)
Indica-se a quantidade estequiométrica de oxigênios e de átomos do outro elemento através dos prefixos gregos *mono, di, tri, tetra, penta, hexa, hepta*:
$$\mathbf{Prefixo} + \mathbf{\acute{o}xido\ de} + \mathbf{Prefixo} + \mathbf{nome\ do\ ametal}$$
- $\text{CO} \implies$ **Monóxido de carbono**.
- $\text{CO}_2 \implies$ **Dióxido de carbono**.
- $\text{SO}_2 \implies$ **Dióxido de enxofre**.
- $\text{SO}_3 \implies$ **Trióxido de enxofre**.
- $\text{N}_2\text{O}_3 \implies$ **Trióxido de dinitrogênio**.
- $\text{N}_2\text{O}_5 \implies$ **Pentóxido de dinitrogênio**.
- $\text{Cl}_2\text{O}_7 \implies$ **Heptóxido de dicloro**.

---

## Exemplos (Na Prática)

### Exemplo 1: Dedução do Anidrido Ácido a Partir da Fórmula do Oxiácido
O termo *anidrido* significa etimologicamente "sem água". Para encontrar qual é o óxido ácido que originou um determinado oxiácido, basta realizar a desidratação teórica da molécula de ácido (subtraindo moléculas inteiras de $\text{H}_2\text{O}$). Determine a fórmula e o nome oficial do óxido ácido correspondente ao Ácido Nítrico ($\text{HNO}_3$).

**Resolução Passo a Passo:**
1. A fórmula do ácido nítrico é $\text{HNO}_3$.
2. Como uma molécula de água ($\text{H}_2\text{O}$) exige dois átomos de hidrogênio e o $\text{HNO}_3$ possui apenas um, multiplicamos a fórmula do ácido por dois para balancear o hidrogênio:
   $$2\,\text{HNO}_3 \implies \text{H}_2\text{N}_2\text{O}_6$$
3. Subtraímos formalmente uma molécula de água líquida ($\text{H}_2\text{O}$):
   $$\text{H}_2\text{N}_2\text{O}_6 - \text{H}_2\text{O} = \mathbf{N_2O_5}$$
4. **Conclusão:** O anidrido do ácido nítrico é o **$\text{N}_2\text{O}_5$**, denominado oficialmente de **Pentóxido de dinitrogênio** (ou anidrido nítrico). No $\text{HNO}_3$ e no $\text{N}_2\text{O}_5$, o átomo de nitrogênio conserva o mesmo estado de oxidação: $\mathbf{\text{NOX} = +5}$.

---

### Exemplo 2: Discriminação entre Óxidos Ácidos, Básicos, Neutros e Anfóteros
Classifique cada um dos seguintes óxidos em relação ao seu comportamento químico funcional: $\text{BaO}$, $\text{N}_2\text{O}$, $\text{CrO}_3$, $\text{ZnO}$ e $\text{Fe}_3\text{O}_4$.

**Resolução Fundamentada:**
- **$\text{BaO}$ (Óxido de Bário):** O bário é metal alcalinoterroso (Grupo 2, $\text{NOX} = +2$). É um sólido iônico que reage com água gerando a base $\text{Ba(OH)}_2$. Classificação: **Óxido Básico**.
- **$\text{N}_2\text{O}$ (Óxido Nitroso):** Composto molecular que não reage com água, ácidos ou bases. Classificação: **Óxido Neutro (Indiferente)**.
- **$\text{CrO}_3$ (Trióxido de Cromo):** O cromo é metal de transição, mas encontra-se em seu estado máximo de oxidação: $\text{NOX} = +6$. Metais com $\text{NOX} \ge +5$ comportam-se como ametais; reage com água formando ácido crômico ($\text{H}_2\text{CrO}_4$). Classificação: **Óxido Ácido**.
- **$\text{ZnO}$ (Óxido de Zinco):** Sólido insolúvel que reage tanto com ácidos fortes quanto com bases fortes. Classificação: **Óxido Anfótero**.
- **$\text{Fe}_3\text{O}_4$ (Magnetita):** Composto resultante da fusão dos óxidos $\text{FeO}$ e $\text{Fe}_2\text{O}_3$, reagindo com ácido clorídrico para formar dois sais ($\text{FeCl}_2$ e $\text{FeCl}_3$). Classificação: **Óxido Duplo (Misto ou Salino)**.

---

## Erros Comuns

| Padrão de Erro | Explicação Conceitual | Raciocínio Corretivo |
|---|---|---|
| Classificar a água oxigenada ($\text{H}_2\text{O}_2$) como um óxido comum. | O estudante assume que o oxigênio sempre tem NOX $-2$. | O $\text{H}_2\text{O}_2$ é um **Peróxido**; nele existe a ligação peroxo $-\text{O}-\text{O}-$, e o oxigênio atua com **$\text{NOX} = -1$**. |
| Achar que o monóxido de carbono ($\text{CO}$) é um óxido ácido porque tem carbono. | Confunde-se o $\text{CO}$ com o dióxido de carbono ($\text{CO}_2$). | O $\text{CO}_2$ é ácido (reage com água formando $\text{H}_2\text{CO}_3$). O $\text{CO}$ é um **Óxido Neutro**, não reagindo com água nem neutralizando bases. |
| Supor que todo metal sempre forma óxido básico. | O estudante ignora o efeito do estado de oxidação do metal de transição. | Metais de transição com **$\text{NOX}$ elevado ($+6, +7$)** como $\text{CrO}_3$ e $\text{Mn}_2\text{O}_7$ formam **Óxidos Ácidos** violentos, gerando ácidos como $\text{H}_2\text{CrO}_4$ e $\text{HMnO}_4$. |
| Achar que o composto $\text{OF}_2$ é o óxido de flúor. | O aluno vê o oxigênio e nomeia como óxido. | Como o flúor é mais eletronegativo que o oxigênio, o composto chama-se **Difluoreto de oxigênio**; não é um óxido, pois o oxigênio atua com carga positiva $+2$. |

---

## Conexões Interdisciplinares

- **Engenharia de Materiais e Refratários:** O óxido de magnésio ($\text{MgO}$) e a zircônia ($\text{ZrO}_2$) são óxidos básicos cerâmicos dotados de ponto de fusão superior a $2.800\,^\circ\text{C}$, utilizados no revestimento interno de cadinhos e fornos siderúrgicos de aciarias.
- **Biomedicina e Protetores Solares Físicos:** O dióxido de titânio ($\text{TiO}_2$) e o óxido de zinco ($\text{ZnO}$) atuam como filtros solares físicos minerais opacos inorgânicos de amplo espectro, refletindo e espalhando a radiação ultravioleta UVA e UVB sem absorção sistêmica dérmica.
- **Aeronáutica e Ligas Leves:** A resistência à corrosão do alumínio decorre da formação espontânea de uma película nanométrica impermeável de óxido de alumínio ($\text{Al}_2\text{O}_3$, alumina) na superfície do metal exposto ao ar (anodização protetora).
- **Astrobiologia e Planeta Marte:** A coloração avermelhada característica da superfície de Marte decorre da abundância colossal de óxidos de ferro no regolito marciano, predominantemente grãos finos de hematita ($\text{Fe}_2\text{O}_3$), oxidada ao longo de bilhões de anos.

---

## Resumo para Revisão

- **Definição de Óxido:** Composto binário no qual o oxigênio é o elemento mais eletronegativo ($\text{E}_x\text{O}_y$). Os fluoretos $\text{OF}_2$ e $\text{O}_2\text{F}_2$ não são óxidos.
- **Classificação Funcional:**
  - *Óxidos Básicos:* Metais de baixo NOX ($+1, +2$). Reagem com água gerando base; reagem com ácido gerando sal e água ($\text{Na}_2\text{O}, \text{CaO}$).
  - *Óxidos Ácidos (Anidridos):* Ametais ou metais de alto NOX ($\ge +5$). Reagem com água gerando ácido; reagem com base gerando sal e água ($\text{SO}_3, \text{CO}_2, \text{CrO}_3$).
  - *Óxidos Anfóteros:* Comportam-se como ácido perante base forte e como base perante ácido forte ($\text{ZnO}, \text{Al}_2\text{O}_3, \text{PbO}, \text{SnO}$).
  - *Óxidos Neutros:* Não reagem com água, ácidos ou bases ($\text{CO}, \text{NO}, \text{N}_2\text{O}$).
  - *Óxidos Duplos/Mistos:* Associação de dois óxidos do mesmo metal ($\text{M}_3\text{O}_4 \to \text{Fe}_3\text{O}_4$).
  - *Peróxidos:* Contêm o grupo $(\text{O}_2^{2-})$ com $\text{NOX} = -1$ ($\text{H}_2\text{O}_2$).
- **Nomenclatura:** Iônica: *Óxido de [metal] (Stock)*. Covalente: *Prefixos gregos (monóxido, dióxido...)*.
- Próximo tópico recomendado na sequência curricular: [Óxidos no Cotidiano, Tabela Periódica e Impactos Ambientais](qui1-c13-obj2-oxidos-cotidiano-impactos-ambientais.md).

---

## Referências

- ATKINS, Peter; JONES, Loretta. *Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente*. 7. ed. Porto Alegre: Bookman, 2018.
- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*. Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.
- BROWN, Theodore L.; LEMAY, H. Eugene; BURSTEN, Bruce E.; MURPHY, Catherine J.; WOODWARD, Patrick M.; STOLTZFUS, Matthew W. *Química: A Ciência Central*. 13. ed. São Paulo: Pearson Education do Brasil, 2016.
- FELTRE, Ricardo. *Química: Química Geral (Volume 1)*. 6. ed. São Paulo: Moderna, 2004.
- RUSSELL, John B. *Química Geral (Volume 1)*. 2. ed. São Paulo: Makron Books, 1994.

---
> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`qui1-c13-obj1-classificacao-nomenclatura-oxidos-exercicios.md`) utilizando a skill **Exercise Creator**.
"""

C13_OBJ2 = r"""---
série: "1ª Série"
disciplina: "Química"
unidade_temática: "Química Ambiental e Óxidos"
objeto_de_conhecimento: "Óxidos no Cotidiano, Tabela Periódica e Impactos Ambientais"
habilidades: "EM13CNT104, EM13CNT105, EM13CNT309"
pré-requisitos: "Definição, Classificação e Nomenclatura dos Óxidos (qui1-c13-obj1-classificacao-nomenclatura-oxidos.md)"
nível_dificuldade: "Intermediário"
tempo_estimado_de_leitura: "30 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Química Ambiental", "Efeito Estufa", "Chuva Ácida", "Monóxido de Carbono", "Smog Fotoquímico", "Inversão Térmica", "Cal Virgem", "Gelo Seco", "Dióxido de Carbono"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); FELTRE, Ricardo. Química: Química Geral. Moderna, 2004; ATKINS, Peter; JONES, Loretta. Princípios de Química. Bookman, 2018; BAIRD, Colin; CANN, Michael. Química Ambiental. Bookman, 2011; BROWN, Theodore L. et al. Química: A Ciência Central. Pearson, 2016."
---

# Óxidos no Cotidiano, Tabela Periódica e Impactos Ambientais

## Conceitos

### 1. Óxidos de Amplo Destaque Industrial e Tecnológico
Os óxidos inorgânicos estão no coração da civilização material moderna, desde a matéria-prima da indústria pesada até os dispositivos eletroeletrônicos avançados (Atkins; Jones, 2018, p. 116):

1. **Óxido de Cálcio ($\text{CaO}$ — Cal Virgem ou Cal Viva):** Sólido branco obtido pela calcinação industrial de rochas calcárias em fornos a cerca de $900\,^\circ\text{C}$ ($\text{CaCO}_{3(s)} \xrightarrow{\Delta} \text{CaO}_{(s)} + \text{CO}_{2(g)}$). Ao ser hidratado, reage com violência exotérmica, originando a cal apagada ($\text{Ca(OH)}_2$). É empregado no refino do aço (como escorificante de impurezas silicosas), na indústria de celulose e na fabricação de argamassas.
2. **Dióxido de Carbono ($\text{CO}_2$ — Gás Carbônico):** Gás incolor e inodoro liberado na respiração aeróbica, fermentação alcóolica e queima de combustíveis fósseis e biomassa. É o substrato inorgânico essencial da **fotossíntese vegetal**. No estado sólido sob baixíssimas temperaturas ($-78,5\,^\circ\text{C}$ sob $1\,\text{atm}$), recebe o nome de **Gelo Seco**, sublimando-se diretamente para a fase gasosa sem passar pela fase líquida, sendo empregado em refrigeração de vacinas e transporte criogênico de órgãos.
3. **Peróxido de Hidrogênio ($\text{H}_2\text{O}_2$ — Água Oxigenada):** Líquido límpido e instável que se decompõe exotermicamente em água e oxigênio gasoso na presença de catalisadores como a enzima catalase do sangue ou dióxido de manganês:
   $$2\,\text{H}_2\text{O}_{2(aq)} \xrightarrow{\text{catalisador}} 2\,\text{H}_2\text{O}_{(l)} + \text{O}_{2(g)}\uparrow$$
   A efervescência de oxigênio liberada sobre ferimentos atua como oxidante antisséptico destrutivo contra bactérias anaeróbias estritas (como o *Clostridium tetani*, agente causador do tétano), além de ser empregado no branqueamento industrial de papel e descoloração capilar.
4. **Dióxido de Silício ($\text{SiO}_2$ — Sílica):** Sólido covalente reticular macromolecular abundante na crosta terrestre na forma mineral de **quartzo, ágata e areia**. Possui altíssimo ponto de fusão ($> 1.700\,^\circ\text{C}$). É a matéria-prima essencial para a manufatura do vidro comum (fundido com carbonato de sódio e carbonato de cálcio), cerâmicas e isolantes de fibra óptica.
5. **Óxido de Ferro III ($\text{Fe}_2\text{O}_3$ — Hematita):** Mineral metálico avermelhado abundante no solo brasileiro, constituindo o minério nobre do qual se extrai o ferro metálico nos altos-fornos siderúrgicos.

---

### 2. A Variação Periódica do Caráter Ácido-Básico dos Óxidos
Ao longo da Tabela Periódica, as propriedades químicas dos óxidos exibem uma variação sistemática regida pela **eletronegatividade** e pelo **raio atômico** do elemento ligado ao oxigênio (Feltre, 2004, p. 188):

```
CARÁTER BÁSICO CRESCE (Para a esquerda e para baixo: Grupos 1 e 2)  <----  ÓXIDOS ANFÓTEROS (Fronteira)  ---->  CARÁTER ÁCIDO CRESCE (Para a direita e para cima: Ametais)
```

1. **Metais Eletropositivos (Extrema Esquerda — Grupos 1 e 2):** Baixa eletronegatividade, grandes raios. Ligação marcadamente iônica. O oxigênio atua como o ânion livre $\text{O}^{2-}$, que possui altíssima basicidade e reage com a água arrancando um próton para gerar hidroxilas ($\text{O}^{2-} + \text{H}_2\text{O} \to 2\,\text{OH}^-$). São **óxidos fortemente básicos**.
2. **Metais de Transição Intermediários:** Raio menor, densidade de carga maior. Formam **óxidos anfóteros**.
3. **Ametais Eletronegativos (Extrema Direita — Grupos 14 a 17):** Alta eletronegatividade, raios pequenos. Ligação marcadamente covalente. O elemento central polariza os elétrons, enfraquecendo as ligações $\text{O}-\text{H}$ após a hidratação e facilitando a ionização de prótons $\text{H}^+$. São **óxidos fortemente ácidos**.

---

### 3. A Química Ambiental dos Óxidos: Os Grandes Desafios Planetários

A atividade industrial e a queima desenfreada de combustíveis fósseis (carvão mineral, derivados de petróleo e gás natural) emite bilhões de toneladas de óxidos gasosos na troposfera anualmente, gerando graves desequilíbrios ecológicos e climáticos (Baird; Cann, 2011, p. 58):

#### A) A Intensificação do Efeito Estufa e o Aquecimento Global
- **O Fenômeno Natural Benéfico:** O efeito estufa é um fenômeno termodinâmico natural vital. A radiação solar ultravioleta e visível atravessa a atmosfera e aquece a superfície da Terra. A Terra resfriada reirradia essa energia sob a forma de radiação eletromagnética de baixa energia: **raios infravermelhos (calor)**. Certos gases da atmosfera (como vapor d'água $\text{H}_2\text{O}$, dióxido de carbono $\text{CO}_2$ e metano $\text{CH}_4$) absorvem a radiação infravermelha em virtude dos modos vibracionais de deformação angular de suas ligações, retendo calor e mantendo a temperatura média da Terra em confortáveis $+15\,^\circ\text{C}$ (sem o efeito estufa natural, a temperatura média global seria de congelantes $-18\,^\circ\text{C}$, inviabilizando a água líquida).
- **A Intensificação Antropogênica:** Desde a Revolução Industrial, a queima massiva de carvão e petróleo elevou a concentração atmosférica de $\text{CO}_2$ de cerca de $280\,\text{ppm}$ para mais de $420\,\text{ppm}$. Esse espessamento do "cobertor térmico" impede a dissipação regular do calor infravermelho para o espaço sideral, provocando o aquecimento das águas oceânicas, o derretimento de calotas polares, a acidificação dos mares (formação de ácido carbônico que dissolve esqueletos de corais de $\text{CaCO}_3$) e a multiplicação de eventos climáticos extremos.

#### B) O Fenômeno da Chuva Ácida
A água da chuva natural e não poluída já é ligeiramente ácida ($\text{pH} \approx 5,6$), devido à dissolução espontânea do dióxido de carbono natural presente no ar:
$$\text{CO}_{2(g)} + \text{H}_2\text{O}_{(l)} \rightleftharpoons \text{H}_2\text{CO}_{3(aq)} \rightleftharpoons \text{H}^+_{(aq)} + \text{HCO}^-_{3(aq)}$$
Considera-se rigorosamente como **Chuva Ácida** qualquer precipitação meteorológica cujo **pH seja inferior a 5,0 ou 4,5**, causada pela emissão antropogênica descontrolada de dois grupos de óxidos ácidos poluentes:

1. **Óxidos de Enxofre ($\text{SO}_x$ — $\text{SO}_2$ e $\text{SO}_3$):**
   - *Origem:* Queima de carvão mineral de baixa qualidade e de óleo diesel pesado que contêm enxofre como impureza natural em usinas termelétricas e motores a diesel:
     $$\text{S}_{(s)} + \text{O}_{2(g)} \to \text{SO}_{2(g)}\quad(\text{dióxido de enxofre})$$
   - *Transformação Atmosférica:* O $\text{SO}_2$ emitido reage lentamente com o oxigênio do ar, oxidando-se a trióxido de enxofre catalisado por fuligem e poeira suspensa:
     $$2\,\text{SO}_{2(g)} + \text{O}_{2(g)} \xrightarrow{\text{catalisador}} 2\,\text{SO}_{3(g)}$$
   - O trióxido de enxofre dissolve-se nas gotículas das nuvens formando **ácido sulfúrico ($\text{H}_2\text{SO}_4$)**, um ácido diprótico muito forte:
     $$\text{SO}_{3(g)} + \text{H}_2\text{O}_{(l)} \to \mathbf{H_2SO_{4(aq)}}$$
2. **Óxidos de Nitrogênio ($\text{NO}_x$ — $\text{NO}$ e $\text{NO}_2$):**
   - *Origem:* No interior dos cilindros de motores de automóveis e turbinas de aviões, sob as altíssimas temperaturas da câmara de combustão (superiores a $1.500\,^\circ\text{C}$), o gás nitrogênio e o oxigênio do ar reagem diretamente:
     $$\text{N}_{2(g)} + \text{O}_{2(g)} \to 2\,\text{NO}_{(g)}$$
   - Ao ser expelido pelo escapamento, o $\text{NO}$ oxida-se rapidamente a dióxido de nitrogênio ($\text{NO}_2$, gás castanho tóxico):
     $$2\,\text{NO}_{(g)} + \text{O}_{2(g)} \to 2\,\text{NO}_{2(g)}$$
   - O $\text{NO}_2$ reage com a umidade das nuvens gerando uma mistura corrosiva de **ácido nítrico ($\text{HNO}_3$, ácido forte)** e ácido nitroso:
     $$2\,\text{NO}_{2(g)} + \text{H}_2\text{O}_{(l)} \to \mathbf{HNO_{3(aq)}} + \text{HNO}_{2(aq)}$$
- **Impactos Ecológicos e Estruturais da Chuva Ácida:**
  - Acidificação severa de lagos e mananciais, matando peixes e fitoplâncton.
  - Lixiviação e arraste de nutrientes nobres do solo (cálcio, magnésio, potássio) e liberação de íons tóxicos solúveis de alumínio ($\text{Al}^{3+}$), desfolhando e matando florestas inteiras.
  - Degradação e corrosão de estruturas metálicas de pontes e dissolução de monumentos históricos e estátuas de mármore esculpidas em carbonato de cálcio:
    $$\text{CaCO}_{3(s)} + \text{H}_2\text{SO}_{4(aq)} \to \text{CaSO}_{4(s)} + \text{H}_2\text{O}_{(l)} + \text{CO}_{2(g)}\uparrow$$

#### C) A Intoxicação Silenciosa pelo Monóxido de Carbono ($\text{CO}$)
O monóxido de carbono é um gás incolor, inodoro, insípido e não irritante gerado pela **combustão incompleta** de compostos orgânicos na presença de oxigênio escasso (aquecedores a gás descalibrados em banheiros sem ventilação, fumaça de incêndios, queima de carvão em ambientes fechados e escapamento de veículos em garagens):
$$2\,\text{C} + \text{O}_2 \to 2\,\text{CO}$$
- **Mecanismo Bioquímico Fatal:** Ao ser inalado, o $\text{CO}$ atravessa os alvéolos pulmonares e liga-se ao sítio ativo do íon ferro II $(\text{Fe}^{2+})$ da **hemoglobina** do sangue, formando um complexo de coordenação estável denominado **Carboxihemoglobina ($\text{HbCO}$)**.
- A afinidade de ligação da hemoglobina pelo monóxido de carbono é cerca de **$200\text{ a }250\text{ vezes maior}$** do que pelo oxigênio molecular ($\text{O}_2$).
- Essa ligação bloqueia irreversivelmente o transporte de oxigênio para o cérebro, miocárdio e tecidos celulares vitais, provocando cefaleia, sonolência, perda de consciência ("morte doce") e óbito por asfixia celular em poucos minutos.

#### D) O Smog Fotoquímico e a Inversão Térmica
- **Smog Fotoquímico:** Termo derivado da junção inglesa de *smoke* (fumaça) e *fog* (neblina). Ocorre em grandes metrópoles urbanas em dias ensolarados, secos e sem vento com intenso tráfego veicular. A radiação ultravioleta do sol quebra o dióxido de nitrogênio ($\text{NO}_2 \xrightarrow{h\nu} \text{NO} + \text{O}^\bullet$). O oxigênio atômico livre reage com o $\text{O}_2$, formando **Ozônio ao nível do solo ($\text{O}_3$ troposférico)** e nitrato de peroxiacetila (PAN), potentes irritantes de mucosas respiratórias e olhos.
- **Inversão Térmica:** Fenômeno meteorológico natural frequente no inverno no qual uma camada de ar quente fica estacionada sobre uma camada de ar frio no solo. Como o ar frio é mais denso, ele não sobe; cessa a convecção vertical, aprisionando a fumaça e os óxidos poluentes nos primeiros metros de atmosfera urbana, multiplicando as crises asmáticas hospitalares.

---

## Exemplos (Na Prática)

### Exemplo 1: Equacionamento da Degradação de Monumentos Históricos pela Chuva Ácida
Muitas estátuas históricas barrocas esculpidas no Brasil colonial (como os Profetas de Aleijadinho em Congonhas do Campo, esculpidos em pedra-sabão e esteatita/calcário) e templos da Grécia Antiga esculpidos em mármore puro sofrem degradação corrosiva milimétrica contínua. Equacione a reação química entre o mármore ($\text{CaCO}_3$) e a água da chuva contendo ácido sulfúrico.

**Resolução Passo a Passo:**
1. O mármore é constituído predominantemente por carbonato de cálcio sólido: $\text{CaCO}_{3(s)}$.
2. A chuva ácida deposita ácido sulfúrico em solução aquosa diluída: $\text{H}_2\text{SO}_{4(aq)}$.
3. Ocorre uma reação inorgânica de dupla troca entre o sal e o ácido:
   $$\text{CaCO}_{3(s)} + \text{H}_2\text{SO}_{4(aq)} \to \text{CaSO}_{4(s)} + \text{H}_2\text{CO}_{3(aq)}$$
4. Como o ácido carbônico $(\text{H}_2\text{CO}_3)$ é instável, decompõe-se espontaneamente em água líquida e gás carbônico:
   $$\mathbf{CaCO_{3(s)} + H_2SO_{4(aq)} \to CaSO_{4(s)} + H_2O_{(l)} + CO_{2(g)}\uparrow}$$
5. **Consequência Macroscópica:** O carbonato de cálcio insolúvel e polido é convertido em sulfato de cálcio ($\text{CaSO}_4$, gesso). O gesso formado é mais poroso, friável e quebradiço do que o mármore original, sendo arrastado mecanicamente pelas enxurradas seguintes, "apagando" feições faciais e inscrições seculares nas obras de arte.

---

### Exemplo 2: O Funcionamento dos Conversores Catalíticos Automotivos (Catalisadores)
Os veículos automotores modernos são obrigatoriamente equipados com conversores catalíticos no cano de escapamento. Explique como o catalisador atua quimicamente para neutralizar as emissões tóxicas de $\text{CO}$ e $\text{NO}_x$ antes de serem descarregadas na atmosfera.

**Mecanismo das Reações Catalisadas:**
- O catalisador automotivo contém uma colmeia cerâmica revestida por nanopartículas de metais nobres ultra-reativos: platina ($\text{Pt}$), paládio ($\text{Pd}$) e ródio ($\text{Rh}$).
- Ao atingir sua temperatura de trabalho ($\approx 400\,^\circ\text{C}$), o equipamento promove reações redox simultâneas em duas vias:
  1. **Oxidação do Monóxido de Carbono e Hidrocarbonetos Incombustos:** Os gases tóxicos $\text{CO}$ e vapores de combustível $\text{C}_x\text{H}_y$ reagem com o oxigênio residual dos gases de escape sobre os sítios de platina e paládio, convertendo-se em compostos atóxicos:
     $$2\,\text{CO}_{(g)} + \text{O}_{2(g)} \xrightarrow{\text{Pt/Pd}} 2\,\mathbf{CO_{2(g)}}$$
     $$\text{C}_x\text{H}_{y} + \left(x + \frac{y}{4}\right)\text{O}_2 \xrightarrow{\text{Pt/Pd}} x\,\mathbf{CO_2} + \frac{y}{2}\,\mathbf{H_2O}$$
  2. **Redução dos Óxidos de Nitrogênio:** Os óxidos tóxicos $\text{NO}$ e $\text{NO}_2$ entram em contato com o ródio redutor, sendo convertidos em gás nitrogênio inerte inofensivo:
     $$2\,\text{NO}_{(g)} \xrightarrow{\text{Rh}} \mathbf{N_{2(g)}} + \text{O}_{2(g)}$$
- Assim, os gases letais são transformados em vapor d'água, nitrogênio gasoso e gás carbônico, despoluindo significativamente os centros urbanos.

---

## Erros Comuns

| Padrão de Erro | Explicação Conceitual | Raciocínio Corretivo |
|---|---|---|
| Achar que o efeito estufa é um mal que deveria ser $100\%$ eliminado da Terra. | O estudante confunde o efeito estufa natural com a sua intensificação poluente. | O efeito estufa natural é **indispensável à vida**; sem ele a Terra seria uma esfera de gelo a $-18\,^\circ\text{C}$. O problema ecológico é a sua **intensificação antropogênica excessiva** por queima desmedida de combustíveis fósseis. |
| Dizer que o monóxido de carbono ($\text{CO}$) é o principal responsável pela chuva ácida. | O estudante associa o gás tóxico do escapamento à chuva ácida. | O $\text{CO}$ é um óxido neutro insolúvel que não forma ácidos com a água. Os causadores da chuva ácida são exclusivamente os óxidos ácidos **$\text{SO}_2, \text{SO}_3, \text{NO}$ e $\text{NO}_2$**. |
| Achar que a água oxigenada ($\text{H}_2\text{O}_2$) queima a pele por ser um ácido forte. | O estudante confunde ação oxidante com acidez de Arrhenius. | A queima provocada pela água oxigenada concentrada decorre de seu **violento poder de oxidação** contra as células epiteliais, e não por alta concentração de íons $\text{H}^+$. |
| Supor que a chuva ácida queima a pele humana como ácido de bateria imediatamente. | Imagina-se uma chuva corrosiva que derrete guarda-chuvas e tecidos instantaneamente. | O pH da chuva ácida gira em torno de $4,0$ a $4,5$ (semelhante ao vinagre de cozinha diluído ou suco de laranja). Ela não queima a pele de imediato, mas causa **destruição ecológica cumulativa** de solos, mananciais, florestas e monumentos de mármore. |

---

## Conexões Interdisciplinares

- **Fisiologia Respiratória e Primeiros Socorros:** Vítimas de inalação de monóxido de carbono em incêndios devem ser tratadas imediatamente em **câmara hiperbárica com oxigênio a $100\%$ sob alta pressão**, forçando o deslocamento competitivo do $\text{CO}$ da carboxihemoglobina pela Lei de Ação das Massas de Le Chatelier.
- **Geopolítica e Acordos Climáticos Globais:** O Protocolo de Kyoto (1997) e o Acordo de Paris (2015) estabeleceram metas internacionais juridicamente vinculantes para redução de emissões de $\text{CO}_2$ e descarbonização da matriz energética global visando limitar o aquecimento do planeta a $1,5\,^\circ\text{C}$ acima dos níveis pré-industriais.
- **Agronomia e Neutralização de Acidez:** Em regiões atingidas por chuvas ácidas, agrônomos realizam a calagem preventiva com calcário dolomítico ($\text{CaCO}_3 + \text{MgCO}_3$) para tamponar o solo e repor o cálcio lixiviado pelo ácido sulfúrico.
- **Engenharia Mecânica e Combustíveis Renováveis:** O desenvolvimento do etanol de cana-de-açúcar no Brasil apresenta uma vantagem climática crucial em relação à gasolina: o $\text{CO}_2$ emitido na combustão do etanol no motor é integralmente reabsorvido pelos canaviais na safra seguinte via fotossíntese (ciclo de carbono fechado neutro).

---

## Resumo para Revisão

- **Óxidos Tecnológicos:** $\text{CaO}$ (cal virgem / calagem), $\text{CO}_2$ (fotossíntese e gelo seco sublimável a $-78,5\,^\circ\text{C}$), $\text{H}_2\text{O}_2$ (antisséptico e oxidante), $\text{SiO}_2$ (sílica, quartzo e vidros).
- **Variação Periódica:** Caráter básico cresce para a esquerda e para baixo (metais eletropositivos); caráter ácido cresce para a direita e para cima (ametais).
- **Efeito Estufa:** Fenômeno natural de retenção de calor infravermelho por $\text{H}_2\text{O}, \text{CO}_2, \text{CH}_4$, mantendo a Terra a $+15\,^\circ\text{C}$. A queima fóssil intensifica o efeito, aquecendo o clima e acidificando os oceanos.
- **Chuva Ácida ($\text{pH} < 5,0$):** Causada por emissões de $\text{SO}_x$ (queima de enxofre fóssil $\to \text{H}_2\text{SO}_4$) e $\text{NO}_x$ (combustão veicular em alta temperatura $\to \text{HNO}_3$). Corrói monumentos de mármore e acidifica florestas e lagos.
- **Monóxido de Carbono ($\text{CO}$):** Óxido neutro gerado por combustão incompleta. Liga-se irreversivelmente à hemoglobina formando carboxihemoglobina ($\text{HbCO}$), causando asfixia e morte por falta de oxigenação tecidual.
- Próximo tópico recomendado na sequência curricular: [Equações Químicas, Balanceamento e Classificação](qui1-c14-obj1-equacoes-balanceamento-classificacao.md).

---

## Referências

- ATKINS, Peter; JONES, Loretta. *Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente*. 7. ed. Porto Alegre: Bookman, 2018.
- BAIRD, Colin; CANN, Michael. *Química Ambiental*. 4. ed. Porto Alegre: Bookman, 2011.
- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*. Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.
- BROWN, Theodore L.; LEMAY, H. Eugene; BURSTEN, Bruce E.; MURPHY, Catherine J.; WOODWARD, Patrick M.; STOLTZFUS, Matthew W. *Química: A Ciência Central*. 13. ed. São Paulo: Pearson Education do Brasil, 2016.
- FELTRE, Ricardo. *Química: Química Geral (Volume 1)*. 6. ed. São Paulo: Moderna, 2004.

---
> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`qui1-c13-obj2-oxidos-cotidiano-impactos-ambientais-exercicios.md`) utilizando a skill **Exercise Creator**.
"""

C14_OBJ1 = r"""---
série: "1ª Série"
disciplina: "Química"
unidade_temática: "Reações Químicas e Equações"
objeto_de_conhecimento: "Equações Químicas, Balanceamento e Classificação"
habilidades: "EM13CNT101, EM13CNT302"
pré-requisitos: "Definição, Classificação e Nomenclatura dos Óxidos (qui1-c13-obj1-classificacao-nomenclatura-oxidos.md)"
nível_dificuldade: "Básico"
tempo_estimado_de_leitura: "30 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Reações Químicas", "Equações Químicas", "Balanceamento", "Regra do MACHO", "Reações de Síntese", "Reações de Decomposição", "Simples Troca", "Dupla Troca", "Pirólise", "Eletrólise"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); FELTRE, Ricardo. Química: Química Geral. Moderna, 2004; ATKINS, Peter; JONES, Loretta. Princípios de Química. Bookman, 2018; BROWN, Theodore L. et al. Química: A Ciência Central. Pearson, 2016; RUSSELL, John B. Química Geral. McGraw-Hill, 1994."
---

# Equações Químicas, Balanceamento e Classificação

## Conceitos

### 1. A Representação Simbólica das Transformações Químicas
Uma reação química é um processo material dinâmico no qual determinadas substâncias iniciais (denominadas **Reagentes**) têm suas ligações químicas interatômicas rompidas e reorganizam seus átomos constituintes para originar novas substâncias finais com propriedades químicas inteiramente distintas (os **Produtos**) (Atkins; Jones, 2018, p. 122).

Para descrever com rigor quantitativo e qualitativo essas transformações, a ciência utiliza as **Equações Químicas**:
$$\mathbf{Reagentes} \xrightarrow{\quad\text{condi\c{c}\~oes}\quad} \mathbf{Produtos}$$
A seta central indica o sentido espontâneo da transformação. Para conferir máxima precisão física, adicionam-se entre parênteses índices que especificam o estado de agregação de cada espécie:
- Sólido: $(s)$ | Líquido puro: $(l)$ | Gás ou vapor: $(g)$ | Dissolvido em água: $(aq)$
- Símbolos operacionais complementares: desprendimento de gás ($\uparrow$), precipitação de sólido insolúvel ($\downarrow$), aquecimento térmico com calor ($\Delta$), presença de luz ($\lambda$ ou $h\nu$) e corrente elétrica ($\text{eletrólise}$).

---

### 2. O Princípio do Balanceamento de Equações Químicas
Em estrita conformidade com a **Lei da Conservação das Massas de Lavoisier** e os postulados atômicos de John Dalton, os átomos não podem ser criados do nada e nem aniquilados em transformações químicas convencionais. 

Por conseguinte, vigora a **Regra de Ouro do Balanceamento**:
> *"A quantidade total de átomos de cada elemento químico presente no membro dos reagentes deve ser rigorosamente igual à quantidade total de átomos desse mesmo elemento no membro dos produtos."*

Para igualar essas quantidades, inserem-se números inteiros antes das fórmulas das substâncias denominados **Coeficientes Estequiométricos**.
- **REGRA CRÍTICA DE PROIBIÇÃO:** Jamais se deve alterar os subíndices das fórmulas químicas para balancear uma equação! Mudar um subíndice (por exemplo, transformar $\text{H}_2\text{O}$ em $\text{H}_2\text{O}_2$) altera a própria identidade da substância. O balanceamento é feito exclusivamente ajustando os coeficientes colocados à frente da fórmula.

---

### 3. Métodos Práticos de Balanceamento

#### A) O Método das Tentativas e a Regra do MACHO
Para a maioria esmagadora das reações inorgânicas ordinárias, o balanceamento por tentativas é executado de forma rápida e infalível seguindo a ordem prioritária do mnemônico **M.A.C.H.O.**:

1. **M — Metais:** Balanceiam-se em primeiro lugar todos os átomos metálicos presentes na equação ($\text{Na, Ca, Fe, Al, K...}$).
2. **A — Ametais:** Em segundo lugar, balanceiam-se os ametais diferentes de carbono, hidrogênio e oxigênio ($\text{Cl, S, N, P, Br, F...}$).
3. **C — Carbono:** Balanceia-se o elemento carbono ($\text{C}$).
4. **H — Hidrogênio:** Em penúltimo lugar, balanceiam-se todos os átomos de hidrogênio ($\text{H}$).
5. **O — Oxigênio:** Deixa-se o oxigênio ($\text{O}$) por último. Quando todos os elementos anteriores foram corretamente balanceados, o oxigênio frequentemente se fecha de forma automática, servindo como verificação matemática de acerto.

*Exemplo Prático — Balanceamento da Combustão do Propano:*
$$\text{C}_3\text{H}_{8(g)} + \text{O}_{2(g)} \to \text{CO}_{2(g)} + \text{H}_2\text{O}_{(g)}$$
1. Metais: não há.
2. Ametais: não há.
3. Carbono: temos $3$ carbonos no reagente ($\text{C}_3\text{H}_8$). Coloca-se o coeficiente $3$ no $\text{CO}_2$:
   $$\text{C}_3\text{H}_8 + \text{O}_2 \to \mathbf{3}\,\text{CO}_2 + \text{H}_2\text{O}$$
4. Hidrogênio: temos $8$ hidrogênios no reagente. Coloca-se o coeficiente $4$ na água ($4 \times 2 = 8$):
   $$\text{C}_3\text{H}_8 + \text{O}_2 \to 3\,\text{CO}_2 + \mathbf{4}\,\text{H}_2\text{O}$$
5. Oxigênio: contamos os oxigênios nos produtos: $(3 \times 2) + (4 \times 1) = 6 + 4 = 10$ átomos de oxigênio. Para obter $10$ oxigênios a partir de moléculas de $\text{O}_2$, coloca-se o coeficiente $5$ no reagente ($5 \times 2 = 10$):
   $$\mathbf{1\,C_3H_8 + 5\,O_2 \to 3\,CO_2 + 4\,H_2O}$$
   A equação está perfeita e minimamente balanceada com números inteiros: $1, 5, 3, 4$.

#### B) O Método Algébrico
Quando uma reação é excessivamente complexa para o método das tentativas, atribui-se uma incógnita literal ($a, b, c, d...$) para cada coeficiente estequiométrico e monta-se um sistema linear de equações de conservação para cada elemento, fixando-se uma das incógnitas com valor unitário ($a=1$).

---

### 4. Classificação Sistemática das Reações Inorgânicas
As reações inorgânicas são agrupadas em quatro grandes categorias com base na forma de reorganização dos reagentes em produtos (Feltre, 2004, p. 196):

#### A) Reações de Síntese ou Adição
Ocorrem quando **duas ou mais substâncias reagentes simples ou compostas unem-se para formar uma única substância produto mais complexa**:
$$\mathbf{A + B \to AB}$$
1. **Síntese Total:** Todos os reagentes são substâncias simples puras:
   $$\text{C}_{(s)} + \text{O}_{2(g)} \to \text{CO}_{2(g)}\quad\text{ou}\quad\text{N}_{2(g)} + 3\,\text{H}_{2(g)} \to 2\,\text{NH}_{3(g)}$$
2. **Síntese Parcial:** Pelo menos um dos reagentes é uma substância composta:
   $$\text{CaO}_{(s)} + \text{H}_2\text{O}_{(l)} \to \text{Ca(OH)}_{2(s)}\quad\text{ou}\quad\text{SO}_{3(g)} + \text{H}_2\text{O}_{(l)} \to \text{H}_2\text{SO}_{4(aq)}$$

#### B) Reações de Análise ou Decomposição
Ocorrem quando **uma única substância reagente composta é cindida ou desdobrada em duas ou mais substâncias produtos mais simples**:
$$\mathbf{AB \to A + B}$$
Conforme o agente energético que provoca a quebra, a decomposição recebe nomes específicos:
1. **Pirólise ou Termólise:** Decomposição provocada exclusivamente pela ação do **calor ($\Delta$)**:
   $$\text{CaCO}_{3(s)} \xrightarrow{\Delta} \text{CaO}_{(s)} + \text{CO}_{2(g)}\uparrow$$
   $$2\,\text{KClO}_{3(s)} \xrightarrow{\Delta} 2\,\text{KCl}_{(s)} + 3\,\text{O}_{2(g)}\uparrow$$
2. **Fotólise:** Decomposição provocada pela incidência de **energia luminosa (fótons, $h\nu$ ou $\lambda$):**
   $$2\,\text{H}_2\text{O}_{2(aq)} \xrightarrow{\text{luz}} 2\,\text{H}_2\text{O}_{(l)} + \text{O}_{2(g)}\uparrow$$
   $$2\,\text{AgBr}_{(s)} \xrightarrow{\text{luz}} 2\,\text{Ag}_{(s)} + \text{Br}_{2(l)}\quad(\text{base da fotografia analógica clássica})$$
3. **Eletrólise:** Decomposição provocada pela passagem forçada de uma **corrente elétrica contínua** através de um eletrólito fundido ou em solução aquosa:
   $$2\,\text{H}_2\text{O}_{(l)} \xrightarrow{\text{eletricidade}} 2\,\text{H}_{2(g)}\uparrow + \text{O}_{2(g)}\uparrow$$
   $$2\,\text{NaCl}_{(l)} \xrightarrow{\text{eletrólise ígnea}} 2\,\text{Na}_{(l)} + \text{Cl}_{2(g)}\uparrow$$

#### C) Reações de Simples Troca, Deslocamento ou Substituição
Ocorrem quando **uma substância simples reage com uma substância composta, deslocando um dos elementos desta e assumindo o seu lugar**, gerando uma nova substância simples e uma nova substância composta:
$$\mathbf{A + BC \to AC + B}$$
- Trata-se invariavelmente de uma reação de **oxirredução**.
- *Exemplo com Metal:* O zinco desloca o hidrogênio do ácido:
  $$\text{Zn}_{(s)} + 2\,\text{HCl}_{(aq)} \to \text{ZnCl}_{2(aq)} + \text{H}_{2(g)}\uparrow$$
- *Exemplo com Ametal:* O cloro desloca o bromo do sal:
  $$\text{Cl}_{2(g)} + 2\,\text{NaBr}_{(aq)} \to 2\,\text{NaCl}_{(aq)} + \text{Br}_{2(l)}$$

#### D) Reações de Dupla Troca, Permuta ou Metátese
Ocorrem quando **duas substâncias compostas reagem entre si, permutando mutuamente seus cátions e ânions**, originando duas novas substâncias compostas:
$$\mathbf{AB + CD \to AD + CB}$$
- **NÃO OCORRE VARIAÇÃO DE NOX** (não é reação de oxirredução).
- *Exemplo de Precipitação:*
  $$\text{AgNO}_{3(aq)} + \text{NaCl}_{(aq)} \to \mathbf{AgCl_{(s)}\downarrow} + \text{NaNO}_{3(aq)}$$
- *Exemplo de Neutralização Ácido-Base Clássica:*
  $$\text{H}_2\text{SO}_{4(aq)} + 2\,\text{NaOH}_{(aq)} \to \text{Na}_2\text{SO}_{4(aq)} + 2\,\text{H}_2\text{O}_{(l)}$$

---

## Exemplos (Na Prática)

### Exemplo 1: Balanceamento Completo pelo Método MACHO
Balanceie a equação química de neutralização entre o hidróxido de alumínio e o ácido sulfúrico:
$$\text{Al(OH)}_3 + \text{H}_2\text{SO}_4 \to \text{Al}_2(\text{SO}_4)_3 + \text{H}_2\text{O}$$

**Aplicação Metódica do MACHO:**
1. **M (Metal — Alumínio):** Nos produtos temos $2$ alumínios no $\text{Al}_2(\text{SO}_4)_3$. Coloca-se o coeficiente $2$ no $\text{Al(OH)}_3$:
   $$\mathbf{2}\,\text{Al(OH)}_3 + \text{H}_2\text{SO}_4 \to \text{Al}_2(\text{SO}_4)_3 + \text{H}_2\text{O}$$
2. **A (Ametal — Enxofre):** Nos produtos temos $3$ enxofres no $\text{Al}_2(\text{SO}_4)_3$. Coloca-se o coeficiente $3$ no $\text{H}_2\text{SO}_4$:
   $$2\,\text{Al(OH)}_3 + \mathbf{3}\,\text{H}_2\text{SO}_4 \to \text{Al}_2(\text{SO}_4)_3 + \text{H}_2\text{O}$$
3. **C (Carbono):** Não há carbono na reação.
4. **H (Hidrogênio):**
   - Nos reagentes temos: $(2 \times 3) + (3 \times 2) = 6 + 6 = 12$ hidrogênios.
   - Para obter $12$ hidrogênios nos produtos, coloca-se o coeficiente $6$ na molécula de água ($6 \times 2 = 12$):
     $$2\,\text{Al(OH)}_3 + 3\,\text{H}_2\text{SO}_4 \to \text{Al}_2(\text{SO}_4)_3 + \mathbf{6}\,\text{H}_2\text{O}$$
5. **O (Oxigênio — Conferência Automática):**
   - Oxigênios nos reagentes: $(2 \times 3) + (3 \times 4) = 6 + 12 = 18$ átomos de $\text{O}$.
   - Oxigênios nos produtos: $(3 \times 4) + (6 \times 1) = 12 + 6 = 18$ átomos de $\text{O}$.
- **Equação Final Perfeitamente Balanceada:**
  $$\mathbf{2\,Al(OH)_3 + 3\,H_2SO_4 \to 1\,Al_2(SO_4)_3 + 6\,H_2O}$$
  Soma dos menores coeficientes inteiros estequiométricos: $2 + 3 + 1 + 6 = \mathbf{12}$.

---

### Exemplo 2: Classificação Cruzada de Quatro Transformações
Classifique rigorosamente cada uma das transformações abaixo:
1. $\text{Fe} + \text{CuSO}_4 \to \text{FeSO}_4 + \text{Cu}$
2. $2\,\text{NaN}_3 \xrightarrow{\text{choque}} 2\,\text{Na} + 3\,\text{N}_2$ (reação do airbag automotivo)
3. $\text{NH}_3 + \text{HCl} \to \text{NH}_4\text{Cl}$
4. $\text{BaCl}_2 + \text{Na}_2\text{SO}_4 \to \text{BaSO}_4 + 2\,\text{NaCl}$

**Resolução:**
1. A substância simples ferro ($\text{Fe}$) desloca o cobre do sulfato cúprico: **Reação de Simples Troca (Deslocamento)**.
2. A substância composta azida de sódio ($\text{NaN}_3$) é cindida em sódio metálico e gás nitrogênio: **Reação de Análise ou Decomposição**.
3. A amônia e o cloreto de hidrogênio unem-se formando o sal cloreto de amônio: **Reação de Síntese ou Adição**.
4. Dois sais solúveis trocam seus ânions gerando sulfato de bário insolúvel e cloreto de sódio: **Reação de Dupla Troca (Metátese)**.

---

## Erros Comuns

| Padrão de Erro | Explicação Conceitual | Raciocínio Corretivo |
|---|---|---|
| Alterar o subíndice molecular durante o balanceamento. | O aluno escreve $\text{H}_2 + \text{O}_2 \to \text{H}_2\text{O}_2$ achando que balanceou a formação da água. | Mudar o subíndice transforma a água em água oxigenada, que é uma substância completamente diferente. Deve-se ajustar **exclusivamente os coeficientes à frente**: $2\,\text{H}_2 + \text{O}_2 \to 2\,\text{H}_2\text{O}$. |
| Classificar reações de dupla troca como reações de oxirredução. | O estudante assume que toda reação envolve transferência de elétrons. | Reações de dupla troca ordinárias (como precipitações e neutralizações ácidobase) **NÃO alteram o NOX** de nenhum átomo participante. Apenas as reações de simples troca, combustão e eletrólise são redox. |
| Iniciar o balanceamento de tentativas pelo oxigênio ou hidrogênio. | O aluno tenta balancear o $\text{O}$ primeiro, entrando em círculos de frações repetidas. | O oxigênio e o hidrogênio aparecem em múltiplas substâncias diferentes. Siga rigorosamente a ordem **M.A.C.H.O.** (metais e ametais primeiro); o oxigênio fecha sozinho no final. |
| Esquecer de multiplicar os átomos que estão dentro de parênteses pelo subíndice externo. | O aluno vê $\text{Al}_2(\text{SO}_4)_3$ e conta apenas 4 oxigênios. | O subíndice fora do parêntese multiplica todos os índices internos: no $\text{Al}_2(\text{SO}_4)_3$ temos $3 \times 1 = 3$ enxofres e $3 \times 4 = 12$ oxigênios. |

---

## Conexões Interdisciplinares

- **Engenharia Automobilística e Segurança Viária:** O acionamento em milissegundos dos **Airbags** veiculares decorre da decomposição por detonação elétrica ultrarrápida da azida de sódio sólida ($2\,\text{NaN}_{3(s)} \to 2\,\text{Na}_{(s)} + 3\,\text{N}_{2(g)}$), liberando mais de 60 litros de gás nitrogênio que inflam a bolsa de nylon antes do impacto do motorista contra o volante.
- **Metalurgia e Altos-Fornos:** A produção de ferro gusa apoia-se em reações sucessivas de simples troca e redução do óxido de ferro por monóxido de carbono ($\text{Fe}_2\text{O}_3 + 3\,\text{CO} \to 2\,\text{Fe} + 3\,\text{CO}_2$).
- **Bioquímica e Fotossíntese Clorofiliana:** A fotólise da água na fase clara da fotossíntese ($2\,\text{H}_2\text{O} \xrightarrow{h\nu} 4\,\text{H}^+ + 4\,e^- + \text{O}_2$) utiliza a energia dos fótons solares para cindir a molécula de água, liberando o gás oxigênio respiratório para a biosfera.
- **Tratamento de Efluentes por Eletrofloculação:** Indústrias têxteis empregam a eletrólise com eletrodos de sacrifício de ferro e alumínio para decompor quimicamente corantes azo e precipitar poluentes por dupla troca e coagulação.

---

## Resumo para Revisão

- **Equação Química:** Representação simbólica com reagentes à esquerda e produtos à direita, com estados físicos $(s, l, g, aq)$.
- **Conservação das Massas:** A quantidade de átomos de cada elemento deve ser rigorosamente igual nos dois membros, sem alteração de subíndices de fórmulas.
- **Regra do MACHO:** Ordem prioritária de balanceamento por tentativas: Metais $\to$ Ametais $\to$ Carbono $\to$ Hidrogênio $\to$ Oxigênio.
- **Classificação Sistemática:**
  - *Síntese ou Adição:* $A + B \to AB$ (total ou parcial).
  - *Análise ou Decomposição:* $AB \to A + B$ (pirólise pelo calor, fotólise pela luz, eletrólise por corrente elétrica).
  - *Simples Troca ou Deslocamento:* $A + BC \to AC + B$ (sempre oxirredução).
  - *Dupla Troca ou Metátese:* $AB + CD \to AD + CB$ (sem variação de NOX).
- Próximo tópico recomendado na sequência curricular: [Condições de Ocorrência e Reatividade nas Reações Inorgânicas](qui1-c14-obj2-ocorrencia-reacoes-reatividade-inorganica.md).

---

## Referências

- ATKINS, Peter; JONES, Loretta. *Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente*. 7. ed. Porto Alegre: Bookman, 2018.
- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*. Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.
- BROWN, Theodore L.; LEMAY, H. Eugene; BURSTEN, Bruce E.; MURPHY, Catherine J.; WOODWARD, Patrick M.; STOLTZFUS, Matthew W. *Química: A Ciência Central*. 13. ed. São Paulo: Pearson Education do Brasil, 2016.
- FELTRE, Ricardo. *Química: Química Geral (Volume 1)*. 6. ed. São Paulo: Moderna, 2004.
- RUSSELL, John B. *Química Geral (Volume 1)*. 2. ed. São Paulo: Makron Books, 1994.

---
> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`qui1-c14-obj1-equacoes-balanceamento-classificacao-exercicios.md`) utilizando a skill **Exercise Creator**.
"""

C14_OBJ2 = r"""---
série: "1ª Série"
disciplina: "Química"
unidade_temática: "Reações Químicas e Equações"
objeto_de_conhecimento: "Condições de Ocorrência e Reatividade nas Reações Inorgânicas"
habilidades: "EM13CNT101, EM13CNT104, EM13CNT301"
pré-requisitos: "Equações Químicas, Balanceamento e Classificação (qui1-c14-obj1-equacoes-balanceamento-classificacao.md)"
nível_dificuldade: "Intermediário"
tempo_estimado_de_leitura: "30 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Condições de Ocorrência", "Reações de Simples Troca", "Fila de Reatividade dos Metais", "Fila de Reatividade dos Ametais", "Condições de Berthollet", "Reações de Dupla Troca", "Precipitação", "Eletrólito Fraco"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); FELTRE, Ricardo. Química: Química Geral. Moderna, 2004; ATKINS, Peter; JONES, Loretta. Princípios de Química. Bookman, 2018; BROWN, Theodore L. et al. Química: A Ciência Central. Pearson, 2016; RUSSELL, John B. Química Geral. McGraw-Hill, 1994."
---

# Condições de Ocorrência e Reatividade nas Reações Inorgânicas

## Conceitos

### 1. A Questão Termodinâmica: Toda Mistura Reage?
Na prática de laboratório, não basta misturar duas substâncias em um tubo de ensaio para que uma transformação química ocorra espontaneamente. Se colocarmos uma moeda de ouro dentro de uma solução de ácido clorídrico, ou se misturarmos uma solução de cloreto de sódio com uma de nitrato de potássio, nada acontece: não há formação de precipitado, desprendimento de gás, mudança de cor ou liberação de calor (Atkins; Jones, 2018, p. 126).

Para prever teoricamente **se uma reação química ocorre ou não**, a química inorgânica estabelece critérios rigorosos baseados na **termodinâmica de reatividade eletroquímica** (para reações de simples troca) e no **equilíbrio de fases e ionização** (para reações de dupla troca).

---

### 2. Condições de Ocorrência das Reações de Simples Troca (Deslocamento)
Uma reação de simples troca ($A + BC \to AC + B$) envolve a transferência de elétrons (oxirredução). A regra termodinâmica fundamental é universal e absoluta:
> *"Uma reação de simples troca só ocorre espontaneamente se a substância simples reagente ($A$) for **mais reativa** do que o elemento ($B$) que ela pretende deslocar da substância composta."*

#### A) A Fila de Reatividade Eletroquímica dos Metais
A reatividade de um metal mede a sua **facilidade em oxidar-se**, ou seja, em perder elétrons, formar cátions e atuar como agente redutor. Organizando os metais em ordem decrescente de seu potencial de oxidação padrão ($E^\circ_{\text{ox}}$), obtém-se a célebre **Fila de Reatividade dos Metais**:

```
+ REATIVOS (Oxidam-se mais fácil)  --------------------------------------------------->  - REATIVOS (Metais Nobres)
Metais Alcalinos > Metais Alcalinoterrosos > Alumínio (Al) > Metais Comuns (Zn, Fe, Ni, Pb...) > HIDROGÊNIO (H) > Metais Nobres (Cu, Hg, Ag, Pt, Au)
```

Fila completa detalhada em ordem estritamente decrescente de reatividade:
$$\mathbf{Li > K > Ba > Sr > Ca > Na > Mg > Al > Mn > Zn > Cr > Fe > Ni > Sn > Pb > [H] > Cu > Hg > Ag > Pt > Au}$$

*Consequências Práticas Cruciais da Fila dos Metais:*
1. **Reação com Ácidos Diluídos ($\text{H}^+$):** Apenas os metais situados **antes do Hidrogênio** na fila (como $\text{Na, Mg, Zn, Fe}$) têm potencial eletroquímico suficiente para deslocar o $\text{H}^+$ de ácidos diluídos, oxidando-se e liberando bolhas do gás hidrogênio ($\text{H}_2\uparrow$):
   $$\text{Zn}_{(s)} + 2\,\text{HCl}_{(aq)} \to \mathbf{ZnCl_{2(aq)} + H_{2(g)}\uparrow}\quad\mathbf{(OCORRE!)}$$
2. **Metais Nobres ($\text{Cu, Hg, Ag, Pt, Au}$):** Estão posicionados **depois do Hidrogênio**. Portanto, **NÃO REAGEM com ácidos comuns** como $\text{HCl}$ diluído:
   $$\text{Cu}_{(s)} + \text{HCl}_{(aq)} \to \mathbf{N\tilde{A}O\ OCORRE!}$$
   (Metais nobres reagem apenas com ácidos fortemente oxidantes, como $\text{HNO}_3$ ou água régia, por mecanismos redox mais complexos).
3. **Deslocamento Mútuo entre Metais em Solução:**
   - O ferro é mais reativo que o cobre ($\text{Fe} > \text{Cu}$):
     $$\text{Fe}_{(s)} + \text{CuSO}_{4(aq)} \to \mathbf{FeSO_{4(aq)} + Cu_{(s)}}\quad\mathbf{(OCORRE!)}$$
     O prego de ferro recobre-se de uma camada avermelhada de cobre metálico reduzido.
   - O inverso é impossível:
     $$\text{Cu}_{(s)} + \text{FeSO}_{4(aq)} \to \mathbf{N\tilde{A}O\ OCORRE!}$$

#### B) A Fila de Reatividade dos Ametais
A reatividade de um ametal mede a sua **facilidade em reduzir-se**, ou seja, em receber elétrons, formar ânions e atuar como agente oxidante. Como a capacidade de atrair elétrons depende diretamente da **eletronegatividade**, a fila decrescente de reatividade dos ametais coincide rigorosamente com a clássica fila decrescente de eletronegatividade de Pauling (Feltre, 2004, p. 202):

$$\mathbf{F > O > Cl > Br > I > S > C > P}$$

- O gás cloro ($\text{Cl}_2$) é mais reativo que o bromo ($\text{Cl} > \text{Br}$), conseguindo deslocá-lo de seus haletos:
  $$\text{Cl}_{2(g)} + 2\,\text{KBr}_{(aq)} \to \mathbf{2\,KCl_{(aq)} + Br_{2(l)}}\quad\mathbf{(OCORRE!)}$$
- O iodo não consegue deslocar o cloro ($\text{I} < \text{Cl}$):
  $$\text{I}_{2(s)} + \text{NaCl}_{(aq)} \to \mathbf{N\tilde{A}O\ OCORRE!}$$

---

### 3. Condições de Ocorrência das Reações de Dupla Troca (As Regras de Berthollet)
Em uma reação de dupla troca entre eletrólitos em solução aquosa ($AB + CD \to AD + CB$), os íons estão inicialmente todos livres e dispersos na água. Para que a reação ocorra de fato e não seja meramente uma mistura estéril de íons espectadores, é imperativo que o equilíbrio seja deslocado no sentido direto.

O químico francês Claude Louis Berthollet estabeleceu as **Três Condições Mandatórias de Ocorrência**. Uma reação de dupla troca só ocorre se **pelo menos um dos produtos formados for**:

#### Condição 1: Formação de um Precipitado (Composto Insolúvel $\downarrow$)
Se a combinação de um cátion com um ânion formar um sal, hidróxido ou óxido insolúvel segundo as regras de solubilidade, esses íons empacotam-se na rede cristalina e abandonam a fase aquosa, forçando a ocorrência da reação:
$$\text{AgNO}_{3(aq)} + \text{NaCl}_{(aq)} \to \mathbf{AgCl_{(s)}\downarrow}\text{ (precipitado branco insolúvel)} + \text{NaNO}_{3(aq)}\quad\mathbf{(OCORRE!)}$$
$$\text{Na}_2\text{SO}_{4(aq)} + \text{BaCl}_{2(aq)} \to \mathbf{BaSO_{4(s)}\downarrow}\text{ (precipitado branco)} + 2\,\text{NaCl}_{(aq)}\quad\mathbf{(OCORRE!)}$$

#### Condição 2: Formação de uma Substância Volátil ou Gás ($\uparrow$)
Se um dos produtos gerados possuir ponto de ebulição baixo ou for instável, escapando da solução líquida na forma gasosa para a atmosfera, o equilíbrio é deslocado irreversivelmente:
1. **Formação de Ácidos Gasosos Voláteis:**
   $$\text{NaCl}_{(s)} + \text{H}_2\text{SO}_{4(\text{conc})} \to \text{NaHSO}_{4(s)} + \mathbf{HCl_{(g)}\uparrow}\text{ (gás volátil)}\quad\mathbf{(OCORRE!)}$$
   $$\text{FeS}_{(s)} + 2\,\text{HCl}_{(aq)} \to \text{FeCl}_{2(aq)} + \mathbf{H_2S_{(g)}\uparrow}\text{ (gás sulfídrico com cheiro de ovo podre)}\quad\mathbf{(OCORRE!)}$$
2. **Reação com Carbonatos (Decomposição do $\text{H}_2\text{CO}_3$):**
   Ao atacar qualquer carbonato ou bicarbonato com um ácido forte, forma-se ácido carbônico instável que se decompõe em água e efervesce gás carbônico:
   $$\text{CaCO}_{3(s)} + 2\,\text{HCl}_{(aq)} \to \text{CaCl}_{2(aq)} + \mathbf{H_2O_{(l)} + CO_{2(g)}\uparrow}\quad\mathbf{(OCORRE!)}$$
3. **Reação com Sais de Amônio e Bases Fortes (Liberação de Amônia):**
   Ao aquecer sais de amônio com bases fortes, forma-se hidróxido de amônio que se decompõe liberando gás amônia:
   $$\text{NH}_4\text{Cl}_{(aq)} + \text{NaOH}_{(aq)} \to \text{NaCl}_{(aq)} + \mathbf{H_2O_{(l)} + NH_{3(g)}\uparrow}\quad\mathbf{(OCORRE!)}$$

#### Condição 3: Formação de um Eletrólito Fraco (Menos Ionizado que os Reagentes)
Se um dos produtos for uma substância molecular fracamente ionizada (baixo $\alpha$), os íons combinam-se para formar moléculas neutras estáveis, reduzindo a concentração de íons livres na solução:
- O caso supremo é a **formação de Água Líquida ($\text{H}_2\text{O}$)** nas reações clássicas de neutralização entre ácidos e bases:
  $$\text{HCl}_{(aq)} + \text{NaOH}_{(aq)} \to \text{NaCl}_{(aq)} + \mathbf{H_2O_{(l)}}\quad(\alpha_{\text{água}} \approx 10^{-7}\%)\quad\mathbf{(OCORRE!)}$$
- Outro exemplo: Formação de um ácido fraco a partir de um sal e um ácido mais forte:
  $$\text{NaC}_2\text{H}_3\text{O}_{2(aq)} + \text{HCl}_{(aq)} \to \text{NaCl}_{(aq)} + \mathbf{HC_2H_3O_{2(aq)}}\text{ (ácido acético fraco, }\alpha \approx 1,3\%)\quad\mathbf{(OCORRE!)}$$

---

### 4. Quando a Reação de Dupla Troca NÃO OCORRE
Se misturarmos duas soluções aquosas de eletrólitos solúveis e fortes em que **todos os possíveis produtos também forem eletrólitos fortes e solúveis** (sem precipitado, sem gás e sem eletrólito fraco), **NÃO OCORRE NENHUMA REAÇÃO QUÍMICA**.
- Considere a mistura de nitrato de sódio com cloreto de potássio:
  $$\text{NaNO}_{3(aq)} + \text{KCl}_{(aq)} \to \text{NaCl}_{(aq)} + \text{KNO}_{3(aq)}$$
- Escrevendo a equação na forma iônica real:
  $$\text{Na}^+ + \text{NO}_3^- + \text{K}^+ + \text{Cl}^- \to \text{Na}^+ + \text{Cl}^- + \text{K}^+ + \text{NO}_3^-$$
  Todos os íons permanecem exatamente nos mesmos estados termodinâmicos dispersos antes e depois da mistura. O resultado é meramente uma solução física mista contendo quatro íons espectadores inertes. **Reação Nula!**

---

## Exemplos (Na Prática)

### Exemplo 1: Diagnóstico de Ocorrência em Três Ensaios de Simples Troca
Analise se ocorrem ou não as transformações químicas abaixo e justifique com base na fila de reatividade:
1. $\text{Mg}_{(s)} + \text{ZnSO}_{4(aq)} \to$ ?
2. $\text{Cu}_{(s)} + 2\,\text{AgNO}_{3(aq)} \to$ ?
3. $\text{Ag}_{(s)} + \text{HCl}_{(aq)} \to$ ?

**Resolução Passo a Passo:**
1. **$\text{Mg}$ frente ao $\text{ZnSO}_4$:**
   Na fila dos metais: $\text{Mg} > \text{Zn}$. O magnésio é mais eletropositivo e possui maior potencial de oxidação do que o zinco. Logo, o magnésio oxida-se a $\text{Mg}^{2+}$ e reduz o zinco a $\text{Zn}^0$.
   - **Resultado: OCORRE!**
     $$\mathbf{Mg_{(s)} + ZnSO_{4(aq)} \to MgSO_{4(aq)} + Zn_{(s)}}$$
2. **$\text{Cu}$ frente ao $\text{AgNO}_3$:**
   Na fila dos metais: $\text{Cu} > \text{Ag}$. O cobre metálico é mais reativo que a prata. Logo, o cobre desloca a prata da solução aquosa:
   - **Resultado: OCORRE!**
     $$\mathbf{Cu_{(s)} + 2\,AgNO_{3(aq)} \to Cu(NO_3)_{2(aq)} + 2\,Ag_{(s)}}$$
     A solução adquire cor azulada típica do íon $\text{Cu}^{2+}$ e formam-se agulhas brilhantes de prata metálica sobre o cobre.
3. **$\text{Ag}$ frente ao $\text{HCl}$:**
   Na fila dos metais: o hidrogênio é mais reativo que a prata ($\text{H} > \text{Ag}$). A prata é um metal nobre e não possui força redutora suficiente para ceder elétrons para o próton $\text{H}^+$.
   - **Resultado: NÃO OCORRE!**

---

### Exemplo 2: O Teste de Efervescência de Bicarbonato com Vinagre
Quando se adiciona vinagre (ácido acético aquoso) sobre uma colher de bicarbonato de sódio $(\text{NaHCO}_3)$, ocorre uma intensa e instantânea efervescência espumosa com liberação de gás. Explique por que essa reação de dupla troca ocorre segundo os critérios de Berthollet.

**Resolução Físico-Química:**
1. A equação de dupla troca entre o ácido acético e o sal é:
   $$\text{CH}_3\text{COOH}_{(aq)} + \text{NaHCO}_{3(s)} \to \text{CH}_3\text{COONa}_{(aq)} + \text{H}_2\text{CO}_{3(aq)}$$
2. O ácido formado é o ácido carbônico $(\text{H}_2\text{CO}_3)$.
3. O ácido carbônico é termodinamicamente instável em condições ambientes e sofre pirólise/decomposição espontânea imediata:
   $$\text{H}_2\text{CO}_{3(aq)} \to \mathbf{H_2O_{(l)} + CO_{2(g)}\uparrow}$$
4. Equação global:
   $$\mathbf{CH_3COOH_{(aq)} + NaHCO_{3(s)} \to CH_3COONa_{(aq)} + H_2O_{(l)} + CO_{2(g)}\uparrow}$$
5. **Conclusão:** A reação é plenamente favorecida e ocorre vigorosamente porque atende simultaneamente a **duas condições de Berthollet**: a formação de uma espécie volátil gasosa que escapa do sistema ($\text{CO}_2\uparrow$) e a formação de um eletrólito muito fraco ($\text{H}_2\text{O}$).

---

## Erros Comuns

| Padrão de Erro | Explicação Conceitual | Raciocínio Corretivo |
|---|---|---|
| Achar que o ouro ou a prata reagem com ácido clorídrico comum liberando gás hidrogênio. | O aluno deduz que todo metal reage com todo ácido. | Metais nobres ($\text{Cu, Hg, Ag, Pt, Au}$) estão situados **depois do hidrogênio** na fila de reatividade. Eles **não conseguem deslocar o $\text{H}_2$ de ácidos comuns**. |
| Acreditar que a mistura de $\text{NaCl}_{(aq)}$ com $\text{KNO}_{3(aq)}$ produz uma reação química real. | O estudante apenas troca as letras no papel e escreve uma equação falsa. | Na água, todos os quatro íons ($\text{Na}^+, \text{Cl}^-, \text{K}^+, \text{NO}_3^-$) permanecem solúveis e dissociados. Não há precipitado, gás ou água formada; portanto, a **reação é nula (não ocorre)**. |
| Inverter a fila de reatividade dos ametais. | O aluno acha que o iodo é mais reativo que o flúor porque o iodo tem maior massa atômica. | Em ametais, maior reatividade significa **maior facilidade de receber elétrons (eletronegatividade)**. A ordem correta é decrescente: $\mathbf{F > O > Cl > Br > I > S}$. O Flúor é o mais reativo de todos. |
| Ignorar a decomposição do $\text{H}_2\text{CO}_3$ ao balancear reações de carbonatos. | O estudante escreve o $\text{H}_2\text{CO}_3$ como produto final estável. | O ácido carbônico em solução livre decompõe-se quase que instantaneamente em **$\text{H}_2\text{O} + \text{CO}_2\uparrow$**. Deve-se sempre registrar os produtos decompostos na equação final. |

---

## Conexões Interdisciplinares

- **Engenharia de Dutos e Proteção Catódica:** Oleodutos de ferro enterrados são conectados por cabos a blocos de magnésio ou zinco colocados no solo. Como $\text{Mg} > \text{Fe}$ e $\text{Zn} > \text{Fe}$ na fila de reatividade, o magnésio oxida-se prioritariamente (ânodo de sacrifício), fornecendo elétrons que mantêm o ferro em estado reduzido, impedindo vazamentos ecológicos de óleo.
- **Metalurgia Extrativa e Cimentação:** O método hidrometalúrgico de cimentação do cobre utiliza sucatas de ferro trituradas imersas em lixiviados de sulfato de cobre ($\text{Fe} + \text{Cu}^{2+} \to \text{Fe}^{2+} + \text{Cu}\downarrow$) para precipitar toneladas de cobre metálico puro com baixo custo energético.
- **Tratamento de Água e Abrandamento:** Águas duras ricas em íons $\text{Ca}^{2+}$ e $\text{Mg}^{2+}$ provocam incrustações calcárias em caldeiras industriais. O tratamento de abrandamento químico adiciona barrilha ($\text{Na}_2\text{CO}_3$) e cal hidratada para forçar a precipitação por dupla troca de carbonato de cálcio insolúvel ($\text{CaCO}_3\downarrow$).
- **Gastroenterologia e Diagnóstico de Refluxo:** O teste respiratório da urease para diagnóstico da bactéria gástrica *Helicobacter pylori* detecta a produção de gás carbônico marcado isotopicamente ($\text{CO}_2\uparrow$) liberado no hálito do paciente pela hidrólise da ureia na mucosa estomacal.

---

## Resumo para Revisão

- **Simples Troca ($A + BC \to AC + B$):** Ocorre apenas se $A$ for mais reativo que $B$.
- **Fila dos Metais:** $\text{Metais Alcalinos} > \text{Alcalinoterrosos} > \text{Al} > \text{Metais Comuns (Zn, Fe...)} > \mathbf{H} > \text{Metais Nobres (Cu, Hg, Ag, Pt, Au)}$. Metais antes do $\text{H}$ reagem com ácidos liberando $\text{H}_2\uparrow$; metais nobres não reagem com ácidos simples.
- **Fila dos Ametais:** $\mathbf{F > O > Cl > Br > I > S}$ (ordem de eletronegatividade decrescente).
- **Dupla Troca ($AB + CD \to AD + CB$):** Critérios de Berthollet. Ocorre se formar pelo menos um produto:
  1. *Insolúvel:* Precipitado sólido ($\text{AgCl}, \text{BaSO}_4$).
  2. *Volátil / Gás:* Ácidos voláteis ou gases instáveis ($\text{CO}_2\uparrow, \text{SO}_2\uparrow, \text{H}_2\text{S}\uparrow, \text{NH}_3\uparrow$).
  3. *Eletrólito Fraco:* Água ($\text{H}_2\text{O}$) em neutralizações, ou ácidos fracos.
- Se todos os reagentes e produtos forem solúveis e fortes: **A reação não ocorre (mistura inerte)**.
- Próximo tópico recomendado na sequência curricular: [Unidade de Massa Atômica ($u$), Massa Atômica e Massa Molecular](qui1-c15-obj1-massa-atomica-massa-molecular.md).

---

## Referências

- ATKINS, Peter; JONES, Loretta. *Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente*. 7. ed. Porto Alegre: Bookman, 2018.
- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*. Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.
- BROWN, Theodore L.; LEMAY, H. Eugene; BURSTEN, Bruce E.; MURPHY, Catherine J.; WOODWARD, Patrick M.; STOLTZFUS, Matthew W. *Química: A Ciência Central*. 13. ed. São Paulo: Pearson Education do Brasil, 2016.
- FELTRE, Ricardo. *Química: Química Geral (Volume 1)*. 6. ed. São Paulo: Moderna, 2004.
- RUSSELL, John B. *Química Geral (Volume 1)*. 2. ed. São Paulo: Makron Books, 1994.

---
> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`qui1-c14-obj2-ocorrencia-reacoes-reatividade-inorganica-exercicios.md`) utilizando a skill **Exercise Creator**.
"""

EBOOKS = [
    {
        "name": "qui1_c13_1",
        "content": C13_OBJ1,
        "dest": os.path.join(BASE_DIR, "content", "medio", "1-serie", "quimica", "cap-13-oxidos-inorganicos", "ebooks", "qui1-c13-obj1-classificacao-nomenclatura-oxidos.md")
    },
    {
        "name": "qui1_c13_2",
        "content": C13_OBJ2,
        "dest": os.path.join(BASE_DIR, "content", "medio", "1-serie", "quimica", "cap-13-oxidos-inorganicos", "ebooks", "qui1-c13-obj2-oxidos-cotidiano-impactos-ambientais.md")
    },
    {
        "name": "qui1_c14_1",
        "content": C14_OBJ1,
        "dest": os.path.join(BASE_DIR, "content", "medio", "1-serie", "quimica", "cap-14-reacoes-quimicas", "ebooks", "qui1-c14-obj1-equacoes-balanceamento-classificacao.md")
    },
    {
        "name": "qui1_c14_2",
        "content": C14_OBJ2,
        "dest": os.path.join(BASE_DIR, "content", "medio", "1-serie", "quimica", "cap-14-reacoes-quimicas", "ebooks", "qui1-c14-obj2-ocorrencia-reacoes-reatividade-inorganica.md")
    }
]

def main():
    print("=== INICIANDO GERAÇÃO E VALIDAÇÃO: CAPÍTULOS 13 E 14 ===")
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
            
    print("\n=== CAPÍTULOS 13 E 14 CONCLUÍDOS E VALIDADOS COM SUCESSO! ===")

if __name__ == "__main__":
    main()

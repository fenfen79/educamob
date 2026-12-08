# -*- coding: utf-8 -*-
import sys
import os
import subprocess

if sys.stdout.encoding.lower() != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

cwd = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra"

ebook_01 = r"""---
série: "1ª Série"
disciplina: "Química"
unidade_temática: "Matéria e suas Propriedades"
objeto_de_conhecimento: "Sistemas, Fases, Substâncias Puras e Misturas"
habilidades: "EM13CNT101, EM13CNT307"
pré-requisitos: "Observando a Natureza e as Transformações da Matéria (qui1-c01-obj1-natureza-transformacoes-materia.md)"
nível_dificuldade: "Básico"
tempo_estimado_de_leitura: "30 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Sistemas Materiais", "Fases", "Substância Pura", "Mistura Homogênea", "Mistura Heterogênea", "Alotropia"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); FELTRE, Ricardo. Química: Química Geral. Moderna, 2004; ATKINS, Peter; JONES, Loretta. Princípios de Química. Bookman, 2018; BROWN, Theodore L. et al. Química: A Ciência Central. Pearson, 2016; BRADY, James E.; HUMISTON, Gerard E. Química Geral. LTC, 1986."
---

# Sistemas, Fases, Substâncias Puras e Misturas

## Conceitos

### 1. Definição Termodinâmica de Sistema e Classificação de Fases
No estudo científico da matéria, qualquer porção do universo físico que seja deliberadamente isolada para investigação analítica é denominada **sistema material**. O restante do universo que com ele pode interagir por troca de matéria ou energia constitui a sua **vizinhança** (Atkins; Jones, 2018, p. 4).

Os sistemas materiais são classificados termodinamicamente conforme a permeabilidade de suas fronteiras:
1. **Sistema Aberto:** Permite trocas livres de matéria e de energia com a vizinhança (exemplo: um béquer aberto com água fervendo sobre uma chama).
2. **Sistema Fechado:** Não permite troca de matéria, mas permite troca de calor ou trabalho com as vizinhanças (exemplo: uma ampola de vidro hermeticamente selada contendo um gás sob aquecimento).
3. **Sistema Isolado:** Fronteira rígida, impermeável e perfeitamente adiabática que não permite troca de matéria e nem de energia com o meio externo (exemplo aproximado: o interior de uma garrafa térmica de alta eficiência ou o universo em sua totalidade).

Do ponto de vista óptico e macroscópico, o conceito central de análise é a **fase**. Uma **fase** é definida como qualquer porção homogênea de um sistema material que apresenta propriedades físicas e químicas rigorosamente idênticas em todos os seus pontos e que se encontra delimitada por superfícies de separação nítidas (denominadas **interfaces**) em relação às demais partes do sistema (Feltre, 2004, p. 12).

---

### 2. Homogeneidade e Heterogeneidade dos Sistemas
Conforme o número de fases constituintes, os sistemas materiais são categorizados em:

#### A) Sistemas Homogêneos (Monofásicos)
Apresentam uma única fase contínua em toda a sua extensão ($1\text{ fase}$). Em um sistema homogêneo, qualquer fração microscópica retirada do topo, do centro ou do fundo revelará exatamente a mesma densidade, o mesmo índice de refração óptico, a mesma condutividade térmica e a mesma composição percentual (Brown et al., 2016, p. 10).
- Exemplos: água pura destilada; uma solução aquosa límpida de sacarose; o ar atmosférico filtrado e seco (uma mistura homogênea de $\text{N}_2, \text{O}_2, \text{Ar}, \text{CO}_2$); ligas metálicas sólidas monofásicas como o ouro 18 quilates ($\text{Au}-\text{Cu}-\text{Ag}$) ou o latão ($\text{Cu}-\text{Zn}$).
- **Regra de Ouro dos Gases:** Toda mistura contendo exclusivamente substâncias no estado gasoso é, sem exceção, perfeitamente homogênea (monofásica), haja vista que a colossal distância média entre as moléculas gasosas permite a sua completa e espontânea miscibilidade em qualquer proporção.

#### B) Sistemas Heterogêneos (Polifásicos)
Apresentam duas ou mais fases macroscopicamente ou microscopicamente distintas ($2$ ou mais fases), separadas por interfaces visíveis a olho nu ou detectáveis por microscopia óptica (Feltre, 2004, p. 12).
- Classificação por número de fases: **bifásico** ($2$ fases), **trifásico** ($3$ fases) ou **polifásico** ($N$ fases).
- Exemplos: água líquida em equilíbrio com cubos de gelo flutuantes (sistema com 2 fases e 1 componente químico); água e óleo vegetal (2 fases e 2 componentes); granito (rocha polifásica formada pelos minerais quartzo, feldspato e mica, apresentando 3 fases e dezenas de componentes).
- **Distinção Crítica: O critério de homogeneidade depende do instrumento de observação.** O leite e o sangue parecem líquidos homogêneos a olho nu. Contudo, sob observação em microscópio óptico com aumento de mil vezes, revelam-se sistemas coloidais heterogêneos formados por micelas de gordura e proteínas em suspensão (no leite) ou glóbulos vermelhos, leucócitos e plaquetas dispersos no plasma (no sangue). Em química rigorosa, tais sistemas são heterogêneos.

---

### 3. Substâncias Puras: Elementos e Compostos Químicos
Uma **substância pura** (ou espécie química pura) é uma modalidade de matéria que possui composição química fixa, invariável e perfeitamente definida, expressa por uma fórmula química única e dotada de um conjunto próprio e constante de propriedades características (pontos de fusão e ebulição constantes sob pressão fixa, densidade fixa e calor específico característico) (Brady; Humiston, 1986, p. 14).

As substâncias puras subdividem-se em:

#### A) Substâncias Puras Simples (Elementos)
São formadas por átomos de um único e mesmo elemento químico (mesmo número atômico $Z$). Não podem ser decompostas em substâncias mais simples por nenhuma reação química convencional.
- Exemplos moleculares e atômicos: gás oxigênio ($\text{O}_2$), gás nitrogênio ($\text{N}_2$), gás hidrogênio ($\text{H}_2$), gás hélio ($\text{He}$), ferro metálico ($\text{Fe}$), enxofre rômbico ($\text{S}_8$) e fósforo branco ($\text{P}_4$).
- **Fenômeno da Alotropia:** É a capacidade que certos elementos químicos possuem de formar duas ou mais substâncias simples distintas, que diferem entre si pela atomicidade (número de átomos na molécula) ou pelo arranjo geométrico espacial no retículo cristalino (Feltre, 2004, p. 159). Exemplos marcantes:
  - *Carbono:* Grafite (hexágonos em planos condutores, lubrificante e macio) vs Diamante (retículo tetraédrico tridimensional tridimensional, isolante elétrico e material natural mais duro conhecido) vs Fulerenos ($\text{C}_{60}$) e Grafeno.
  - *Oxigênio:* Gás oxigênio ($\text{O}_2$, vital para a respiração) vs Gás ozônio ($\text{O}_3$, oxidante enérgico que filtra a radiação ultravioleta na estratosfera).
  - *Fósforo:* Fósforo branco ($\text{P}_4$, tetraédrico instável, pirofórico ao ar) vs Fósforo vermelho (polimérico, estável, usado em caixas de fósforo).

#### B) Substâncias Puras Compostas (Compostos Químicos)
São formadas pela união química de átomos de dois ou mais elementos químicos diferentes em proporções estequiométricas fixas e invariáveis em massa (conforme a Lei de Proust). Podem ser desdobradas e decompostas em substâncias simples por meio de reações químicas (pirólise, fotólise ou eletrólise).
- Exemplos: água pura ($\text{H}_2\text{O}$), dióxido de carbono ($\text{CO}_2$), sacarose ($\text{C}_{12}\text{H}_{22}\text{O}_{11}$), cloreto de sódio ($\text{NaCl}$) e ácido sulfúrico ($\text{H}_2\text{SO}_4$).

---

### 4. Misturas: Homogêneas (Soluções) e Heterogêneas
Uma **mistura** é o sistema material formado pela reunião física de duas ou mais substâncias puras diferentes, em proporções variáveis, sem que ocorra reação química com perda de identidade dos constituintes (Feltre, 2004, p. 13).

Principais distinções entre Misturas e Substâncias Compostas:
1. **Composição:** A mistura possui composição variável e arbitrária (podemos dissolver 5 gramas ou 20 gramas de sal em 100 gramas de água), enquanto a substância composta tem proporção em massa rigorosamente fixa pela estequiometria (a água é sempre constituída por aproximadamente 11,1% de hidrogênio e 88,9% de oxigênio em massa).
2. **Propriedades Térmicas de Mudança de Estado:** A substância pura funde e entra em ebulição a temperaturas estritamente constantes sob pressão fixa. A mistura comum sofre fusão e ebulição ao longo de uma **faixa variável de temperaturas** (não apresenta patamar térmico horizontal nos gráficos de aquecimento).
3. **Separação de Componentes:** Os componentes de uma mistura podem ser dissociados através de métodos puramente físicos ou mecânicos (filtração, decantação, destilação), preservando suas estruturas moleculares. Já a decomposição de um composto exige o rompimento de ligações químicas por métodos químicos ou eletroquímicos (eletrólise).

---

## Exemplos (Na Prática)

### Exemplo 1: Análise Numérica de Fases e Componentes em Sistemas Complexos
Determine rigorosamente o número de fases e o número de componentes químicos presentes em cada um dos seguintes sistemas em equilíbrio:
1. *Sistema A:* Recipiente fechado contendo água líquida, cubos de gelo flutuantes e vapor d'água no topo.
2. *Sistema B:* Béquer aberto contendo água líquida, óleo mineral, álcool etílico comum dissolvido e sal de cozinha ($\text{NaCl}$) em quantidade que dissolveu totalmente.
3. *Sistema C:* Recipiente aberto contendo água líquida, sal de cozinha dissolvido, sal de cozinha depositado em excesso no fundo (precipitado não dissolvido) e areia ($\text{SiO}_2$).

**Resolução Passo a Passo:**
- **Sistema A:**
  - *Fases:* O gelo constitui a fase sólida ($1$), a água líquida constitui a fase líquida ($2$) e o vapor d'água constitui a fase gasosa ($3$). Total: **3 fases** (sistema trifásico).
  - *Componentes:* As três fases são formadas exclusivamente pela mesma espécie química molecular ($\text{H}_2\text{O}$). Total: **1 componente** (substância pura unicomponente em equilíbrio trifásico).
- **Sistema B:**
  - *Fases:* A água, o álcool etílico e o sal dissolvido são mutuamente miscíveis e formam uma única solução aquosa homogênea inferior. O óleo mineral é apolar e imiscível em água, formando uma camada sobrenadante distinta. Total: **2 fases** (sistema bifásico).
  - *Componentes:* Água ($\text{H}_2\text{O}$), óleo mineral (hidrocarbonetos), etanol ($\text{C}_2\text{H}_5\text{OH}$) e cloreto de sódio ($\text{NaCl}$). Total: **4 componentes**.
- **Sistema C:**
  - *Fases:* (1) Solução aquosa saturada de sal; (2) Cristais de sal de cozinha em excesso no fundo; (3) Grãos de areia insolúveis no fundo. Total: **3 fases** (sistema trifásico, pois sólidos imiscíveis contam cada um como uma fase independente).
  - *Componentes:* Água ($\text{H}_2\text{O}$), cloreto de sódio ($\text{NaCl}$) e areia ($\text{SiO}_2$). Total: **3 componentes** (o sal dissolvido e o sal precipitado contam como o mesmo componente químico).

### Exemplo 2: Discriminação entre Alotropia e Isomeria
Diferencie com precisão epistemológica o conceito de Alotropia do conceito de Isomeria na Química.

**Resolução:**
- **Alotropia:** Refere-se a **substâncias simples diferentes** formadas a partir de um mesmo elemento químico. Ocorre pela variação no número de átomos da molécula ($\text{O}_2$ e $\text{O}_3$) ou pela geometria da rede cristalina atômica (diamante e grafite). Aplica-se estritamente ao reino das substâncias simples.
- **Isomeria:** Refere-se a **substâncias compostas diferentes** que compartilham a mesma fórmula molecular idêntica (mesmo número e tipos de átomos), mas diferem na disposição espacial ou na conectividade dos átomos na molécula (por exemplo, o álcool etílico $\text{CH}_3\text{CH}_2\text{OH}$ e o éter dimetílico $\text{CH}_3\text{O}\text{CH}_3$, ambos com fórmula $\text{C}_2\text{H}_6\text{O}$).

---

## Erros Comuns

| Padrão de Erro | Explicação Conceitual | Raciocínio Corretivo |
|---|---|---|
| Confundir "número de fases" com "número de componentes". | O estudante assume que cada substância adicionada cria uma nova fase. Se duas substâncias forem miscíveis (como água e álcool), formam uma única fase. | Conte as fases pela quantidade de porções visualmente uniformes separadas por interfaces; conte os componentes pela quantidade de fórmulas químicas distintas presentes no frasco. |
| Achar que uma mistura de vários gases pode ser heterogênea. | O estudante supõe que gases com densidades diferentes (como gás hélio e gás carbônico) se separam em camadas em um frasco fechado. | Em frascos laboratoriais normais, a agitação térmica molecular supera a gravidade e promove a difusão completa. Toda mistura exclusivamente gasosa é **100% homogênea (monofásica)**. |
| Acreditar que a água com gelo é uma mistura heterogênea. | Confunde-se o estado heterogêneo do sistema com o conceito de mistura. Trata-se de um sistema heterogêneo (duas fases), mas é uma **substância pura** (apenas moléculas de $\text{H}_2\text{O}$). | Mistura exige a presença de pelo menos duas espécies químicas diferentes. Gelo fundente em água líquida é substância pura bifásica. |
| Supor que dois sólidos misturados em pó formam uma única fase homogênea se bem moídos. | Mesmo moídos em pós finos, grãos de enxofre amarelo e ferro cinza mantêm interfaces nítidas entre os cristais microscópicos. | Toda mistura mecânica de sólidos insolúveis constitui um sistema heterogêneo com tantas fases quantos forem os sólidos distintos. |

---

## Conexões Interdisciplinares

- **Física Termodinâmica e Mecânica Estatística:** O conceito de fase e equilíbrio entre fases fundamenta a Regra das Fases de Gibbs ($F = C - P + 2$), que calcula os graus de liberdade termodinâmicos de qualquer sistema físico-químico.
- **Geologia e Engenharia de Materiais:** A formação de rochas ígneas e metamórficas decorre da separação de fases em magmas silicáticos resfriados, e o desenvolvimento de ligas metálicas (aços e superligas de titânio) exige controle estrito de microestruturas e contornos de grão.
- **Biologia e Medicina:** O transporte de nutrientes pelo sangue e a homeostase celular dependem do equilíbrio entre fases dispersas coloidais e soluções aquosas no citoplasma e na membrana plasmática.
- **Indústria e Meio Ambiente:** O tratamento de efluentes industriais e a despoluição de corpos hídricos exigem a decantação e flotação de fases imiscíveis antes do tratamento químico de solutos dissolvidos.

---

## Resumo para Revisão

- **Sistema:** Porção da matéria isolada para estudo (aberto, fechado ou isolado).
- **Fase:** Porção homogênea com propriedades uniformes delimitada por interfaces nítidas.
- **Sistemas Homogêneos:** Monofásicos ($1\text{ fase}$). Ex: soluções límpidas e qualquer mistura puramente gasosa.
- **Sistemas Heterogêneos:** Polifásicos ($\ge 2\text{ fases}$). Ex: água e óleo, dispersões coloidais e misturas de sólidos.
- **Substância Pura:** Composição constante e propriedades fixas (PF e PE constantes). Simples (um elemento) ou Composta (dois ou mais elementos unidos quimicamente).
- **Alotropia:** Substâncias simples distintas originadas do mesmo elemento químico ($\text{O}_2/\text{O}_3$; grafite/diamante).
- **Mistura:** Reunião física de substâncias em proporções variáveis, com PF e PE não constantes (faixa de transição).
- Próximo tópico recomendado na sequência curricular: [Transformações Físicas e Curvas de Aquecimento](qui1-c02-obj2-mudancas-estado-curvas-aquecimento.md).

---

## Referências

- ATKINS, Peter; JONES, Loretta. *Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente*. 7. ed. Porto Alegre: Bookman, 2018.
- BRADY, James E.; HUMISTON, Gerard E. *Química Geral (Volume 1)*. 2. ed. Rio de Janeiro: LTC, 1986.
- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*. Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.
- BROWN, Theodore L.; LEMAY, H. Eugene; BURSTEN, Bruce E.; MURPHY, Catherine J.; WOODWARD, Patrick M.; STOLTZFUS, Matthew W. *Química: A Ciência Central*. 13. ed. São Paulo: Pearson Education do Brasil, 2016.
- FELTRE, Ricardo. *Química: Química Geral (Volume 1)*. 6. ed. São Paulo: Moderna, 2004.

---
> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`qui1-c02-obj1-sistemas-fases-substancias-misturas-exercicios.md`) utilizando a skill **Exercise Creator**.
"""

ebook_02 = r"""---
série: "1ª Série"
disciplina: "Química"
unidade_temática: "Matéria e suas Propriedades"
objeto_de_conhecimento: "Transformações Físicas e Curvas de Aquecimento"
habilidades: "EM13CNT101, EM13CNT102, EM13CNT302"
pré-requisitos: "Sistemas, Fases, Substâncias Puras e Misturas (qui1-c02-obj1-sistemas-fases-substancias-misturas.md)"
nível_dificuldade: "Básico"
tempo_estimado_de_leitura: "30 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Estados de Agregação", "Mudanças de Estado", "Ponto de Fusão", "Ponto de Ebulição", "Curvas de Aquecimento", "Misturas Eutéticas", "Misturas Azeotrópicas"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); FELTRE, Ricardo. Química: Química Geral. Moderna, 2004; ATKINS, Peter; JONES, Loretta. Princípios de Química. Bookman, 2018; BROWN, Theodore L. et al. Química: A Ciência Central. Pearson, 2016; RUSSELL, John B. Química Geral. McGraw-Hill, 1994."
---

# Transformações Físicas e Curvas de Aquecimento

## Conceitos

### 1. Estados Físicos de Agregação da Matéria: O Balanço Cinético-Potencial
No nível submicroscópico, o estado de agregação em que uma substância material se encontra na natureza decorre da competição termodinâmica contínua entre dois fatores opostos (Atkins; Jones, 2018, p. 182):
1. **As Forças de Coesão (Atratividade Intermolecular):** Forças eletrostáticas atrativas que tendem a aproximar os átomos, íons ou moléculas e mantê-los unidos em arranjos ordenados.
2. **As Forças de Repulsão e Agitação Térmica (Energia Cinética):** A agitação cinética caótica das partículas, que é diretamente proporcional à temperatura termodinâmica absoluta ($T$) e tende a afastar as partículas umas das outras.

A partir desse balanço, caracterizam-se os três estados clássicos de agregação da matéria:

#### A) Estado Sólido
- **Características Macroscópicas:** Possui forma própria definida e volume fixo constante. Apresenta rigidez mecânica e incompressibilidade quase absoluta (Feltre, 2004, p. 15).
- **Estrutura Submicroscópica:** As forças de coesão atrativas sobrepujam maciçamente a energia cinética de agitação térmica. As partículas constituintes encontram-se empacotadas em posições fixas de equilíbrio no espaço, formando na maioria das vezes um **retículo cristalino ordenado tridimensional** (sólidos cristalinos como quartzo, gelo e cloreto de sódio; quando não há ordem de longo alcance, denominam-se sólidos amorfos ou vidros). As partículas não transladam livremente, executando apenas pequenas oscilações vibracionais em torno de suas posições médias.

#### B) Estado Líquido
- **Características Macroscópicas:** Possui volume constante definido, mas **forma variável**, adaptando-se espontaneamente à geometria do recipiente que o contém. Apresenta fluidez e superfície livre plana e horizontal em repouso.
- **Estrutura Submicroscópica:** Há um equilíbrio dinâmico aproximado entre as forças de coesão intermoleculares e a energia cinética de agitação térmica. As partículas estão próximas umas das outras, mas possuem energia suficiente para deslizar, transladar e rolar mutuamente, mudando constantemente de vizinhos imediatos.

#### C) Estado Gasoso
- **Características Macroscópicas:** Não possui forma própria e **não possui volume fixo**, expandindo-se indefinidamente até ocupar a totalidade do espaço volumétrico disponível. Apresenta altíssima compressibilidade e grande expansibilidade (Brown et al., 2016, p. 396).
- **Estrutura Submicroscópica:** A energia cinética de agitação térmica sobrepuja completamente as forças de atração mútua. As partículas (moléculas ou átomos) encontram-se a distâncias relativas colossais umas das outras, movendo-se com velocidades ultravelozes em trajetórias retilíneas e aleatórias (movimento caótico contínuo), colidindo elasticamente entre si e contra as paredes do recipiente.

---

### 2. A Nomenclatura Rigorosa das Mudanças de Estado Físico
O fornecimento ou a remoção de energia térmica sob pressão controlada força a transição entre os estados de agregação. Cada transição possui nomenclatura técnica internacional padronizada (Feltre, 2004, p. 16):

1. **Fusão:** Passagem endotérmica do estado sólido para o estado líquido (exemplo: gelo fundindo em água líquida).
2. **Solidificação:** Passagem exotérmica do estado líquido para o estado sólido (exemplo: congelamento da água ou cristalização de metal fundido).
3. **Vaporização:** Passagem endotérmica do estado líquido para o estado gasoso. Ocorre em três modalidades cinéticas distintas:
   - *Evaporação:* Processo lento, brando, silencioso e espontâneo que ocorre exclusivamente na superfície livre do líquido, em qualquer temperatura abaixo do ponto de ebulição (exemplo: a secagem de uma poça de água na rua).
   - *Ebulição:* Processo rápido, turbulento e ruidoso, caracterizado pela formação copiosa de bolhas de vapor no interior de toda a massa líquida. Ocorre em uma temperatura fixa e determinada para cada pressão, quando a pressão máxima de vapor do líquido iguala a pressão atmosférica externa ($P_v = P_{\text{ext}}$).
   - *Calefação:* Processo instantâneo e ultra-abrupto que ocorre quando gotas de líquido entram em contato direto com uma superfície aquecida a uma temperatura muito superior ao seu ponto de ebulição, gerando um colchão de vapor isolante intermediário (Efeito Leidenfrost).
4. **Condensação (ou Liquefação):** Passagem exotérmica do estado gasoso para o estado líquido. Reserva-se formalmente o termo *condensação* para a transição de um vapor (substância abaixo de sua temperatura crítica, condensável por mera compressão isotérmica) e *liquefação* para a transição de um gás real (exigindo resfriamento abaixo da temperatura crítica).
5. **Sublimação:** Passagem direta endotérmica do estado sólido para a fase vapor sem passar pelo estado líquido intermediário (exemplo: naftaleno, iodo metálico sólido $\text{I}_2$ aquecido e gelo seco $/ \text{CO}_{2(s)}$ à pressão ambiente de $1\,\text{atm}$). O retorno direto do vapor para a fase sólida é tecnicamente denominado **ressublimação** (ou deposição).

---

### 3. Curvas de Aquecimento e Resfriamento: Substância Pura vs Misturas
A análise termodinâmica de gráficos de temperatura em função do tempo decorrido sob aquecimento a taxa constante (calorímetro) permite diagnosticar experimentalmente a pureza de uma amostra (Feltre, 2004, p. 24):

#### A) Gráfico de Aquecimento de uma Substância Pura
Durante a mudança de estado físico de uma substância pura homogênea sob pressão externa constante, **a temperatura permanece rigorosamente constante ao longo de toda a transição**.
- No gráfico $T \times t$, formam-se dois **patamares horizontais perfeitos** (linhas de inclinação nula):
  1. *Primeiro Patamar (Patamar de Fusão):* A temperatura estabiliza-se no **Ponto de Fusão (PF)**. Todo o calor fornecido pelo queimador é convertido em energia potencial para desmantelar o retículo cristalino sólido (Calor Latente de Fusão), sem elevar a energia cinética molecular média. Coexistem sólido e líquido em equilíbrio.
  2. *Segundo Patamar (Patamar de Ebulição):* A temperatura estabiliza-se no **Ponto de Ebulição (PE)**. Toda a energia térmica absorvida é consumida para vencer integralmente as atrações intermoleculares e expandir o líquido em vapor (Calor Latente de Vaporização). Coexistem líquido e vapor em equilíbrio.

#### B) Gráfico de Aquecimento de uma Mistura Comum
Em uma mistura comum de duas ou mais substâncias (como água com sal ou água com álcool), a composição molar das fases em equilíbrio varia à medida que o componente mais volátil evapora preferencialmente.
- Em consequência disso, **não ocorrem patamares horizontais**: a fusão inicia em uma temperatura $T_1$ e termina em uma temperatura $T_2 > T_1$ (faixa de fusão); a ebulição inicia em $T_3$ e encerra em $T_4 > T_3$ (faixa de ebulição). O gráfico apresenta apenas rampas inclinadas.

---

### 4. Misturas Especiais: Misturas Eutéticas e Misturas Azeotrópicas
Existem certas misturas líquidas ou sólidas que, em concentrações percentuais específicas e sob determinada pressão, mimetizam o comportamento térmico de substâncias puras em uma das transições de fase (Feltre, 2004, p. 25; Brown et al., 2016, p. 544):

#### A) Mistura Eutética
- **Comportamento Térmico:** Funde e solidifica a uma **temperatura rigorosamente constante** (possui patamar horizontal de fusão, comportando-se como substância pura na fusão).
- Contudo, durante a ebulição, a temperatura varia continuamente ao longo de uma faixa de temperaturas (rampa inclinada de ebulição).
- *Exemplo Canônico Industrial:* A solda de estanho e chumbo (liga eutética composta por aproximadamente 63% de estanho e 37% de chumbo em massa), que funde a uma temperatura nítida e constante de $183\,^\circ\text{C}$ (temperatura muito inferior ao ponto de fusão do chumbo puro, $327\,^\circ\text{C}$, e do estanho puro, $232\,^\circ\text{C}$).

#### B) Mistura Azeotrópica (Azeótropo)
- **Comportamento Térmico:** Entra em ebulição a uma **temperatura rigorosamente constante** (possui patamar horizontal de ebulição, comportando-se como substância pura na ebulição).
- Na temperatura de ebulição azeotrópica, o vapor em equilíbrio possui **exatamente a mesma composição percentual do líquido**. Por essa razão transcendental, **uma mistura azeotrópica não pode ser fracionada por destilação simples nem por destilação fracionada comum**.
- Contudo, durante a fusão, a temperatura varia continuamente ao longo de uma faixa de temperaturas (rampa inclinada de fusão).
- *Exemplo Canônico:* A mistura azeotrópica binária de água e etanol a 96% de álcool e 4% de água em volume (ou 92,6% em massa / $96^\circ\text{GL}$), que entra em ebulição a $78,15\,^\circ\text{C}$ sob $1\,\text{atm}$ (ponto de ebulição ligeiramente inferior ao do etanol puro, $78,3\,^\circ\text{C}$). A obtenção do álcool etílico absoluto (anidro, 99,5%+) exige destilação azeotrópica ternária com adição de benzeno/ciclo-hexano ou secagem por peneiras moleculares (zeólitas).

---

## Exemplos (Na Prática)

### Exemplo 1: Diagnóstico Gráfico de Amostras Desconhecidas
Em um ensaio laboratorial termométrico sob pressão de 1 atmosfera, quatro amostras líquidas ($A, B, C$ e $D$) foram aquecidas até a completa vaporização e seus registros de temperatura foram tabulados:
- *Amostra A:* Apresenta início de fusão a $0\,^\circ\text{C}$ e término a $0\,^\circ\text{C}$; início de ebulição a $100\,^\circ\text{C}$ e término a $100\,^\circ\text{C}$.
- *Amostra B:* Apresenta início de fusão a $-8\,^\circ\text{C}$ e término a $-3\,^\circ\text{C}$; início de ebulição a $102\,^\circ\text{C}$ e término a $108\,^\circ\text{C}$.
- *Amostra C:* Apresenta início de fusão a $183\,^\circ\text{C}$ e término a $183\,^\circ\text{C}$; início de ebulição a $1.740\,^\circ\text{C}$ e término a $1.850\,^\circ\text{C}$.
- *Amostra D:* Apresenta início de fusão a $-117\,^\circ\text{C}$ e término a $-114\,^\circ\text{C}$; início de ebulição a $78,15\,^\circ\text{C}$ e término a $78,15\,^\circ\text{C}$.

**Classificação Racional:**
1. **Amostra A:** Trata-se de uma **substância pura** (água pura), pois exibe dois patamares horizontais nítidos de temperatura constante durante a fusão e durante a ebulição.
2. **Amostra B:** Trata-se de uma **mistura comum** (como água com sal dissolvido), pois exibe faixas variáveis de temperatura tanto durante a fusão quanto durante a ebulição.
3. **Amostra C:** Trata-se de uma **mistura eutética** (como a liga de solda $\text{Sn}-\text{Pb}$), pois possui temperatura de fusão constante (patamar) e faixa de ebulição variável.
4. **Amostra D:** Trata-se de uma **mistura azeotrópica** (como o álcool azeotrópico 96%), pois apresenta faixa de temperatura variável na fusão e ponto de ebulição perfeitamente constante (patamar).

### Exemplo 2: O Comportamento Térmico da Panela de Pressão e a Altitude
Explique, com base na física e termodinâmica das mudanças de estado, por que a água ferve a temperaturas inferiores no topo do Monte Everest e como a panela de pressão acelera o cozimento dos alimentos.

**Resolução Conceitual:**
- A ebulição de um líquido só se manifesta quando a sua pressão máxima de vapor ($P_v$, que cresce com a temperatura) se iguala à pressão externa exercida sobre a superfície livre do líquido ($P_{\text{ext}}$).
- **No topo do Monte Everest (altitude $\approx 8.848\,\text{m}$):** A coluna de ar atmosférico é rarefeita e a pressão atmosférica cai para aproximadamente $0,33\,\text{atm}$. Em consequência dessa baixa pressão externa, a pressão de vapor da água consegue igualar $P_{\text{atm}}$ a meros $71\,^\circ\text{C}$. Como a água ferve a $71\,^\circ\text{C}$, os alimentos demoram horas para cozinhar ou não cozinham adequadamente, pois a temperatura máxima da água líquida fica limitada a esse patamar reduzido.
- **Na Panela de Pressão:** A tampa veda hermeticamente o sistema. À medida que a água aquece e vaporiza, o acúmulo de vapor confinado eleva a pressão interna para cerca de $2,0\,\text{atm}$. Sob essa pressão duplicada, a água só atinge a ebulição a aproximadamente $120\,^\circ\text{C}$. Por estar em contato com água líquida e vapor a $120\,^\circ\text{C}$ (em vez de $100\,^\circ\text{C}$), a velocidade das reações químicas de quebra de colágeno e amido nos alimentos cresce exponencialmente (Regra de Van't Hoff), cozinhando o alimento em um terço do tempo habitual.

---

## Erros Comuns

| Padrão de Erro | Explicação Conceitual | Raciocínio Corretivo |
|---|---|---|
| Achar que a evaporação da água só ocorre a 100 graus Celsius. | O estudante confunde **evaporação** (fenômeno de superfície que ocorre em qualquer temperatura em que haja fase líquida) com **ebulição** (fenômeno turbulento que ocorre a temperatura fixa sob pressão dada). | A água de uma roupa no varal evapora a $25\,^\circ\text{C}$ porque as moléculas mais energéticas da superfície superam as forças intermoleculares e passam para o ar, sem necessidade de ferver a $100\,^\circ\text{C}$. |
| Imaginar que durante a fusão do gelo a temperatura continua subindo. | Enquanto houver simultaneamente gelo e água em contato sob pressão constante, toda a energia térmica absorvida quebra a rede cristalina (calor latente), sem elevar a energia cinética molecular média. | A temperatura do sistema em equilíbrio sólido-líquido puro permanece estritamente fixada em $0\,^\circ\text{C}$ até que o último fragmento de gelo se funda. |
| Acreditar que é possível obter álcool puro 100% por destilação fracionada comum. | O etanol e a água formam um azeótropo a 96% de pureza. Nessa concentração, o vapor tem a mesma proporção que o líquido e a destilação fracionada atinge seu limite físico intransponível. | Para romper o azeótropo e obter álcool anidro, é necessário recorrer a métodos químicos, peneiras moleculares dessecantes ou destilação azeotrópica com solvente extrator ternário. |
| Supor que a ebulição de uma mistura ocorre sempre em temperatura constante. | Somente substâncias puras e misturas azeotrópicas fervem a temperatura constante. As misturas comuns fervem ao longo de uma faixa de temperaturas contínua. | Na mistura comum, o líquido vai se tornando mais concentrado no componente menos volátil, elevando continuamente a temperatura de ebulição ao longo do tempo. |

---

## Conexões Interdisciplinares

- **Física Térmica:** O cálculo quantitativo de calor sensível ($Q = mc\Delta T$) e calor latente ($Q = mL$) e o estudo do ponto triplo e ponto crítico nos diagramas de fase $P \times T$ integram a Termodinâmica clássica.
- **Meteorologia e Climatologia:** A circulação atmosférica, a formação de nuvens (condensação), o ciclo hidrológico e fenômenos como granizo e geada (sublimação/solidificação) são manifestações macroscópicas das mudanças de estado da água em escala planetária.
- **Engenharia Química e Metalurgia:** A purificação de compostos por fusão por zonas, a fundição de ligas eutéticas para soldas em placas de circuito eletrônico e a destilação do petróleo em torres de fracionamento dependem do domínio absoluto das curvas de aquecimento.
- **Biologia e Criogenia:** A preservação de células-tronco e tecidos biológicos por congelamento ultra-rápido com nitrogênio líquido a $-196\,^\circ\text{C}$ evita a formação de cristais de gelo pontiagudos que romperiam a membrana plasmática celular.

---

## Resumo para Revisão

- **Estados de Agregação:** Sólido (forma e volume fixos, rede cristalina), Líquido (volume fixo, forma variável) e Gasoso (forma e volume variáveis, expansibilidade e alta compressibilidade).
- **Mudanças de Estado:** Fusão, Solidificação, Vaporização (evaporação, ebulição e calefação), Condensação/Liquefação e Sublimação/Ressublimação.
- **Substância Pura:** Apresenta patamares horizontais de temperatura perfeitamente constantes tanto na fusão (PF) quanto na ebulição (PE).
- **Mistura Comum:** Não apresenta patamares; transições ocorrem ao longo de faixas variáveis de temperatura.
- **Mistura Eutética:** Ponto de fusão constante (patamar) e faixa variável de ebulição. Ex: liga de solda $\text{Sn}-\text{Pb}$.
- **Mistura Azeotrópica:** Faixa variável de fusão e ponto de ebulição constante (patamar). Não pode ser separada por destilação fracionada comum. Ex: álcool a 96%.
- Próximo tópico recomendado na sequência curricular: [Medições na Ciência, Densidade e Gráficos](qui1-c02-obj3-medicoes-densidade-graficos.md).

---

## Referências

- ATKINS, Peter; JONES, Loretta. *Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente*. 7. ed. Porto Alegre: Bookman, 2018.
- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*. Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.
- BROWN, Theodore L.; LEMAY, H. Eugene; BURSTEN, Bruce E.; MURPHY, Catherine J.; WOODWARD, Patrick M.; STOLTZFUS, Matthew W. *Química: A Ciência Central*. 13. ed. São Paulo: Pearson Education do Brasil, 2016.
- FELTRE, Ricardo. *Química: Química Geral (Volume 1)*. 6. ed. São Paulo: Moderna, 2004.
- RUSSELL, John B. *Química Geral*. 2. ed. São Paulo: McGraw-Hill do Brasil, 1994.

---
> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`qui1-c02-obj2-mudancas-estado-curvas-aquecimento-exercicios.md`) utilizando a skill **Exercise Creator**.
"""

ebook_03 = r"""---
série: "1ª Série"
disciplina: "Química"
unidade_temática: "Matéria e suas Propriedades"
objeto_de_conhecimento: "Medições na Ciência, Densidade e Gráficos"
habilidades: "EM13CNT301, EM13CNT302, EM13CNT303"
pré-requisitos: "Transformações Físicas e Curvas de Aquecimento (qui1-c02-obj2-mudancas-estado-curvas-aquecimento.md)"
nível_dificuldade: "Básico"
tempo_estimado_de_leitura: "30 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Medição Científica", "Sistema Internacional", "Densidade Absoluta", "Massa Específica", "Algarismos Significativos", "Interpretação de Gráficos"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); FELTRE, Ricardo. Química: Química Geral. Moderna, 2004; ATKINS, Peter; JONES, Loretta. Princípios de Química. Bookman, 2018; BROWN, Theodore L. et al. Química: A Ciência Central. Pearson, 2016; SKOOG, Douglas A. et al. Fundamentos de Química Analítica. Cengage Learning, 2008."
---

# Medições na Ciência, Densidade e Gráficos

## Conceitos

### 1. Metrologia Química: A Medição no Cotidiano e no Método Científico
A Química é uma ciência fundamentalmente quantitativa e empírica. Todo avanço teórico, desde a descoberta da conservação das massas até a determinação da massa atômica de elementos transurânicos, assenta-se sobre a capacidade de realizar medições reprodutíveis e confiáveis no laboratório (Skoog et al., 2008, p. 12).

No cotidiano, a palavra "medir" muitas vezes é associada a estimativas grosseiras (como uma "pitada de sal" ou um "punhado de farinha"). Na ciência formal, contudo, **medir é o ato metrológico estrito de comparar quantitativamente uma grandeza física ou química com um padrão unitário universalmente estabelecido e previamente convencionado**, utilizando um instrumento graduado apropriado (Feltre, 2004, p. 20).

As grandezas físicas fundamentais mais frequentemente quantificadas no laboratório químico e suas respectivas unidades no Sistema Internacional (SI) compreendem:
- **Massa:** Quantidade inercial de matéria constituinte de um corpo. A unidade fundamental do SI é o quilograma ($\text{kg}$), embora na bancada da química o grama ($\text{g}$, onde $1\,\text{kg} = 1.000\,\text{g}$) e o miligrama ($\text{mg} = 10^{-3}\,\text{g}$) sejam as unidades de rotina. É medida com balanças de prato, semianalíticas ($0,001\,\text{g}$) e analíticas de precisão ($0,0001\,\text{g}$).
- **Volume:** Quantidade de espaço tridimensional ocupado pela amostra material. A unidade derivada do SI é o metro cúbico ($\text{m}^3$), mas o decímetro cúbico denominado litro ($\text{L}$, onde $1\,\text{m}^3 = 1.000\,\text{L}$) e o centímetro cúbico ou mililitro ($\text{cm}^3$ ou $\text{mL}$, onde $1\,\text{L} = 1.000\,\text{mL}$) são universalmente empregados. É medido em vidrarias volumétricas graduadas (proveta, bureta, pipeta graduada e balão volumétrico de precisão).
- **Temperatura Termodinâmica:** Medida da energia cinética média de agitação caótica das partículas do sistema. A unidade oficial do SI é o Kelvin ($\text{K}$), baseada no Zero Absoluto. A conversão da escala cotidiana Celsius ($^\circ\text{C}$) para Kelvin obedece à equação:
  $$T(\text{K}) = \theta(^\circ\text{C}) + 273,15$$
- **Pressão:** Força normal exercida por unidade de área de superfície. A unidade do SI é o Pascal ($\text{Pa} = \text{N/m}^2$). No laboratório químico de bancada, a atmosfera padrão ($\text{atm}$) e o milímetro de mercúrio ($\text{mmHg}$ ou Torr) são rotineiros:
  $$1\,\text{atm} = 760\,\text{mmHg} = 101.325\,\text{Pa} \approx 1,013\,\text{bar}$$

---

### 2. Tratamento de Incertezas: Exatidão, Precisão e Algarismos Significativos
Nenhuma medição empírica realizada por seres humanos ou instrumentos é absolutamente perfeita. Toda medida física carrega um grau inevitável de incerteza instrumental ou observacional (Brown et al., 2016, p. 22):

1. **Exatidão (Veracidade):** Refere-se à proximidade entre o valor medido experimentalmente e o valor verdadeiro (ou aceito como padrão de referência) daquela grandeza.
2. **Precisão (Reprodutibilidade):** Refere-se à concordância e proximidade mútua entre sucessivas medições individuais repetidas da mesma amostra sob as mesmíssimas condições operatórias.
3. **Algarismos Significativos:** Numa medida laboratorial, os algarismos significativos englobam **todos os dígitos conhecidos com certeza inabalável pelo instrumento graduado, somados a um e somente um único dígito incerto (ou duvidoso)**, resultante da estimativa do observador.
   - Regras universais:
     - Dígitos diferentes de zero são sempre significativos ($45,2\,\text{g}$ possui 3 algarismos significativos).
     - Zeros entre dígitos diferentes de zero são significativos ($405\,\text{g}$ possui 3 algarismos significativos).
     - Zeros à esquerda antes do primeiro dígito não nulo **não são significativos**, atuando apenas para posicionar a vírgula ($0,0025\,\text{g}$ possui apenas 2 algarismos significativos).
     - Zeros à direita após a vírgula decimal **são rigorosamente significativos**, indicando a precisão do instrumento ($2,50\,\text{g}$ possui 3 algarismos significativos).
   - Em operações matemáticas:
     - Na adição e subtração, o resultado final não pode conter mais casas decimais do que a parcela menos precisa.
     - Na multiplicação e divisão, o resultado final deve ser arredondado para conter a mesma quantidade de algarismos significativos do termo que possui a menor contagem de algarismos significativos.

---

### 3. A Grandeza Física e Química Central: Densidade Absoluta
A **Densidade Absoluta** (frequentemente tratada como **massa específica** quando aplicada a materiais puros homogêneos) é uma das grandezas intensivas mais determinantes no reconhecimento e caracterização das substâncias materiais (Feltre, 2004, p. 23).

#### A) Definição Matemática
A densidade ($d$ ou $\rho$) é a razão direta entre a massa de uma porção de matéria ($m$) e o volume espacial que ela ocupa ($V$):
$$d = \frac{m}{V}$$

- **Unidades:** No SI, a unidade oficial é $\text{kg/m}^3$. No laboratório de química e no cotidiano industrial, utilizam-se largamente $\text{g/cm}^3$, $\text{g/mL}$ para líquidos e sólidos, e $\text{g/L}$ para gases.
- Conversão fundamental:
  $$1\,\text{g/cm}^3 = 1\,\text{g/mL} = 1.000\,\text{kg/m}^3 = 1.000\,\text{g/L}$$

#### B) Propriedade Intensiva e Dependência Térmica
Diferente da massa ou do volume — que são **propriedades extensivas** (seus valores dependem do tamanho da amostra: 10 litros de água possuem mais massa e mais volume que 1 litro de água) —, a densidade é uma **propriedade intensiva**. Isso significa que a densidade da água pura destilada a $4\,^\circ\text{C}$ sob $1\,\text{atm}$ é rigorosamente $1,00\,\text{g/cm}^3$, independentemente de medirmos uma microgota de orvalho de $0,05\,\text{mL}$ ou o volume colossal de uma represa hidrelétrica inteira (Atkins; Jones, 2018, p. 18).

Como a esmagadora maioria das substâncias dilata volumetricamente ao ser aquecida (aumento de volume $V$ sob massa constante $m$), **a densidade diminui com o aumento da temperatura**. Por essa razão, qualquer citação de densidade em tabelas científicas exige a declaração mandatória da temperatura de ensaio (por exemplo: $d^{20^\circ\text{C}}$).

#### C) O Comportamento Anômalo da Água
Entre $0\,^\circ\text{C}$ e $4\,^\circ\text{C}$, a água apresenta um comportamento térmico anômalo único entre os líquidos comuns: ao ser aquecida de $0\,^\circ\text{C}$ a $4\,^\circ\text{C}$, o colapso parcial da rede aberta de ligações de hidrogênio do gelo faz com que as moléculas de $\text{H}_2\text{O}$ se aproximem, provocando **contração volumétrica** em vez de dilatação. Consequentemente, a água atinge sua **densidade máxima aos $4\,^\circ\text{C}$ ($d = 1,000\,\text{g/cm}^3$)**. Esse fenômeno é biologicamente transcendental: a água mais densa a $4\,^\circ\text{C}$ afunda para o fundo de lagos e rios em regiões polares, enquanto o gelo menos denso ($d \approx 0,92\,\text{g/cm}^3$) flutua e forma uma camada isolante térmica na superfície, preservando a vida aquática submersa durante invernos rigorosos.

#### D) Flutuação e Miscibilidade
Quando colocados em um mesmo recipiente sem que haja reação química:
- Entre líquidos imiscíveis ou entre um sólido insolúvel e um líquido, **o material de menor densidade sempre flutua (posiciona-se na camada superior), enquanto o material de maior densidade afunda (deposita-se no fundo)**, segundo o Princípio de Arquimedes (Feltre, 2004, p. 23).
- Exemplo: o óleo vegetal ($d \approx 0,90\,\text{g/cm}^3$) flutua sobre a água ($d \approx 1,00\,\text{g/cm}^3$), que por sua vez flutua sobre o clorofórmio líquido ($d \approx 1,48\,\text{g/cm}^3$).

---

### 4. A Importância dos Gráficos no Dia a Dia e na Ciência
Os dados colhidos em bancada adquirem sentido pleno quando organizados visualmente em diagramas cartesianos ($x, y$). Um gráfico científico não é uma mera ilustração artística; é uma representação funcional exata que expressa correlações matemáticas de causa e efeito entre grandezas físicas (Feltre, 2004, p. 24):

1. **Variável Independente (Eixo das Abscissas, $x$):** O parâmetro controlado e manipulado intencionalmente pelo pesquisador (tempo decorrido, temperatura imposta, concentração de reagente).
2. **Variável Dependente (Eixo das Ordenadas, $y$):** A grandeza mensurada como resposta experimental do sistema (massa obtida, volume gerado, pressão registrada, densidade).
3. **Proporcionalidade Direta e Linearidade:** Quando a equação é da forma $y = k \cdot x$, o gráfico é uma reta que parte da origem $(0,0)$. O coeficiente angular da reta ($k = \frac{\Delta y}{\Delta x}$) revela uma constante física fundamental do sistema.
   - No caso de um gráfico de massa em função do volume ($m \times V$) para uma substância pura a temperatura fixa, a inclinação angular da reta representa analiticamente a sua **densidade**:
     $$\text{Inclinação} = \frac{\Delta m}{\Delta V} = d$$
4. **Interpretação de Desvios e Tendências:** Gráficos permitem identificar patamares de estabilidade (como mudanças de fase), pontos de saturação em curvas de solubilidade, comportamentos exponenciais em decaimentos químicos ou radioativos e pontos experimentais anômalos (*outliers*).

---

## Exemplos (Na Prática)

### Exemplo 1: Determinação Experimental da Densidade de um Sólido Irregular (Método de Arquimedes)
Um químico deseja determinar a densidade de um fragmento metálico brilhante de formato irregular para verificar se é ouro puro ($\text{Au}$, densidade tabelada de $19,3\,\text{g/cm}^3$). 
- Ele pesa o fragmento em uma balança de precisão e registra a massa de $77,20\,\text{g}$.
- Em seguida, coloca $50,0\,\text{mL}$ de água pura em uma proveta graduada.
- Ao mergulhar cuidadosamente o metal na proveta, o nível da água sobe para $54,0\,\text{mL}$.

**Resolução Passo a Passo:**
1. **Determinação do Volume do Metal:** O metal sólido, sendo insolúvel e mais denso que a água, afunda e desloca um volume de água rigorosamente idêntico ao seu próprio volume espacial:
   $$V_{\text{metal}} = V_{\text{final}} - V_{\text{inicial}} = 54,0\,\text{mL} - 50,0\,\text{mL} = 4,0\,\text{mL} = 4,0\,\text{cm}^3$$
2. **Cálculo da Densidade:**
   $$d = \frac{m}{V} = \frac{77,20\,\text{g}}{4,0\,\text{cm}^3} = 19,3\,\text{g/cm}^3$$
3. **Conclusão:** A densidade calculada ($19,3\,\text{g/cm}^3$) coincide perfeitamente com o valor tabelado do ouro puro a $20\,^\circ\text{C}$, confirmando a identidade do material com base em uma propriedade intensiva específica.

### Exemplo 2: Interpretação Gráfica de Massa versus Volume
Em um ensaio, mediram-se massas e volumes para dois líquidos imiscíveis $A$ e $B$ a $20\,^\circ\text{C}$, plotando-se as retas no gráfico $m \times V$:
- Para o Líquido $A$, uma amostra de volume $20\,\text{mL}$ possui massa de $16\,\text{g}$.
- Para o Líquido $B$, uma amostra de volume $30\,\text{mL}$ possui massa de $36\,\text{g}$.
Se $50\,\text{mL}$ do Líquido $A$ e $50\,\text{mL}$ do Líquido $B$ forem despejados em uma mesma proveta, determine as densidades, a inclinação das retas e a disposição final das fases.

**Resolução:**
1. **Densidade do Líquido A:**
   $$d_A = \frac{m_A}{V_A} = \frac{16\,\text{g}}{20\,\text{mL}} = 0,80\,\text{g/mL}$$
2. **Densidade do Líquido B:**
   $$d_B = \frac{m_B}{V_B} = \frac{36\,\text{g}}{30\,\text{mL}} = 1,20\,\text{g/mL}$$
3. **Análise das Retas no Gráfico:** A reta do líquido $B$ possui maior inclinação angular em relação ao eixo horizontal do volume do que a reta do líquido $A$, visto que o coeficiente angular $\frac{\Delta m}{\Delta V}$ expressa diretamente a densidade.
4. **Disposição na Proveta:** Sendo imiscíveis, o Líquido $A$ (menos denso, $0,80\,\text{g/mL}$) forma a camada superior (flutua), e o Líquido $B$ (mais denso, $1,20\,\text{g/mL}$) forma a camada inferior (afunda).

---

## Erros Comuns

| Padrão de Erro | Explicação Conceitual | Raciocínio Corretivo |
|---|---|---|
| Dizer que um material pesado sempre afunda e um material leve sempre flutua. | O estudante confunde **massa total** (propriedade extensiva) com **densidade** (propriedade intensiva). Um navio de aço de 50.000 toneladas flutua, enquanto uma agulha de aço de 1 grama afunda. | A flutuação depende exclusivamente da razão $\frac{m}{V}$ em relação ao fluido circundante. O navio flutua porque seu volume interno oco gigantesco preenchido com ar confere uma densidade média global inferior à da água. |
| Achar que a densidade do chumbo muda se cortarmos a barra ao meio. | O estudante assume que, ao cortar a barra, a densidade diminui pela metade porque a massa caiu pela metade. | Densidade é propriedade intensiva. Ao dividir a barra ao meio, a massa cai pela metade ($m/2$) e o volume cai pela metade ($V/2$). A razão $\frac{m/2}{V/2} = \frac{m}{V} = d$ permanece perfeitamente inalterada. |
| Escrever zeros à esquerda como algarismos significativos (ex: achar que $0,005\,\text{g}$ possui 3 algarismos). | Zeros à esquerda servem puramente para localizar a vírgula decimal em potências de dez ($5 \times 10^{-3}\,\text{g}$). | A medida $0,005\,\text{g}$ possui apenas 1 algarismo significativo (o dígito 5). Se quisermos indicar três algarismos significativos, devemos grafar $5,00 \times 10^{-3}\,\text{g}$ ou $0,00500\,\text{g}$. |
| Ignorar a temperatura ao tabular a densidade de líquidos e gases. | Como os materiais dilatam termicamente, o volume varia com a temperatura enquanto a massa permanece constante, alterando numericamente a densidade. | Sempre declare a temperatura na qual a densidade foi aferida (exemplo: a água a $4\,^\circ\text{C}$ tem densidade $1,00\,\text{g/mL}$, mas a $90\,^\circ\text{C}$ sua densidade cai para $0,965\,\text{g/mL}$). |

---

## Conexões Interdisciplinares

- **Física dos Fluidos (Hidrostática):** O Princípio de Arquimedes, a força de empuxo hidrostático ($E = \rho_{\text{fluido}} \cdot V_{\text{imerso}} \cdot g$) e a estabilidade de corpos flutuantes fundamentam-se no conceito de densidade.
- **Oceanografia e Dinâmica Global:** A circulação termohalina planetária (as grandes esteiras de correntes oceânicas que regulam o clima global) é impulsionada puramente por variações de densidade da água do mar provocadas por diferenças de temperatura e salinidade.
- **Geologia Planetária e Estrutura da Terra:** A estratificação interna da Terra em núcleo denso de ferro e níquel ($\text{Ni-Fe}$, densidade $\approx 13\,\text{g/cm}^3$), manto de peridotito ($\approx 4,5\,\text{g/cm}^3$) e crosta superficial de silicatos leves ($\approx 2,7\,\text{g/cm}^3$) decorreu da decantação gravitacional magmática por densidade durante a formação primordial do planeta.
- **Matemática e Estatística:** A modelagem de dados por regressão linear por mínimos quadrados e a determinação de limites de confiança e desvio padrão em gráficos experimentais.

---

## Resumo para Revisão

- **Medição:** Comparação quantitativa e reprodutível de uma grandeza com um padrão unitário definido.
- **Grandezas Fundamentais no Laboratório:** Massa ($\text{kg, g}$), Volume ($\text{m}^3, \text{L, mL}$), Temperatura ($\text{K}, ^\circ\text{C}$) e Pressão ($\text{Pa, atm, mmHg}$).
- **Algarismos Significativos:** Algarismos corretos certos + um único algarismo duvidoso estimado. Zeros à esquerda não contam; zeros à direita contam.
- **Densidade Absoluta:** Razão entre massa e volume ($d = \frac{m}{V}$). É propriedade intensiva e varia com a temperatura.
- Em corpos não miscíveis, materiais de menor densidade flutuam sobre materiais de maior densidade.
- A água atinge densidade máxima anômala a $4\,^\circ\text{C}$ ($1,00\,\text{g/cm}^3$), e o gelo flutua porque é menos denso ($0,92\,\text{g/cm}^3$).
- **Gráficos Científicos:** A inclinação da reta no gráfico de massa em função do volume ($m \times V$) expressa analiticamente a densidade da substância.
- Próximo tópico recomendado na sequência curricular: [Processos Mecânicos de Separação de Misturas Heterogêneas](qui1-c03-obj1-separacao-misturas-heterogeneas.md).

---

## Referências

- ATKINS, Peter; JONES, Loretta. *Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente*. 7. ed. Porto Alegre: Bookman, 2018.
- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*. Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.
- BROWN, Theodore L.; LEMAY, H. Eugene; BURSTEN, Bruce E.; MURPHY, Catherine J.; WOODWARD, Patrick M.; STOLTZFUS, Matthew W. *Química: A Ciência Central*. 13. ed. São Paulo: Pearson Education do Brasil, 2016.
- FELTRE, Ricardo. *Química: Química Geral (Volume 1)*. 6. ed. São Paulo: Moderna, 2004.
- SKOOG, Douglas A.; WEST, Donald M.; HOLLER, F. James; CROUCH, Stanley R. *Fundamentos de Química Analítica*. 8. ed. São Paulo: Thomson Learning, 2008.

---
> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`qui1-c02-obj3-medicoes-densidade-graficos-exercicios.md`) utilizando a skill **Exercise Creator**.
"""

def process_ebook(name, content, dest_subpath):
    tmp_file = os.path.join(cwd, f"temp_draft_{name}.md")
    dest_file = os.path.join(cwd, dest_subpath)
    
    with open(tmp_file, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    
    words = len(content.split())
    print(f"[*] Rascunho '{name}' gerado com {words} palavras.")
    
    cmd = [sys.executable, os.path.join(cwd, "validador_educamob.py"), tmp_file, dest_file]
    res = subprocess.run(cmd, capture_output=True, text=True, cwd=cwd)
    print(f"[*] Validador exit code: {res.returncode}")
    print(res.stdout)
    if res.returncode != 0:
        print(res.stderr)
        sys.exit(1)

process_ebook("qui1_c02_1", ebook_01, r"content\medio\1-serie\quimica\cap-02-materia-estados-propriedades\ebooks\qui1-c02-obj1-sistemas-fases-substancias-misturas.md")
process_ebook("qui1_c02_2", ebook_02, r"content\medio\1-serie\quimica\cap-02-materia-estados-propriedades\ebooks\qui1-c02-obj2-mudancas-estado-curvas-aquecimento.md")
process_ebook("qui1_c02_3", ebook_03, r"content\medio\1-serie\quimica\cap-02-materia-estados-propriedades\ebooks\qui1-c02-obj3-medicoes-densidade-graficos.md")
print("=== CAPÍTULO 02 CONCLUÍDO E VALIDADO COM SUCESSO! ===")

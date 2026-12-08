# -*- coding: utf-8 -*-
"""
Script de Geração e Homologação Automática - Química I
Capítulo 07: A Classificação Periódica dos Elementos (2 E-books)
Capítulo 08: Ligações Químicas Interatômicas (3 E-books)
"""

import os
import subprocess
import sys

if sys.stdout.encoding.lower() != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

BASE_DIR = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra"
VALIDATOR = os.path.join(BASE_DIR, "validador_educamob.py")

C07_OBJ1 = r"""---
série: "1ª Série"
disciplina: "Química"
unidade_temática: "Tabela Periódica dos Elementos"
objeto_de_conhecimento: "Histórico, Estrutura da Tabela Periódica e Configuração Eletrônica"
habilidades: "EM13CNT201, EM13CNT209, EM13CNT302"
pré-requisitos: "Distribuição Eletrônica: Diagrama de Linus Pauling (qui1-c06-obj3-distribuicao-eletronica-pauling.md)"
nível_dificuldade: "Básico"
tempo_estimado_de_leitura: "30 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Tabela Periódica", "Dmitri Mendeleev", "Henry Moseley", "Lei Periódica Moderna", "Períodos", "Grupos e Famílias", "Blocos s, p, d, f", "Metais e Não-Metais"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); FELTRE, Ricardo. Química: Química Geral. Moderna, 2004; ATKINS, Peter; JONES, Loretta. Princípios de Química. Bookman, 2018; BROWN, Theodore L. et al. Química: A Ciência Central. Pearson, 2016; GREENWOOD, Norman N.; EARNSHAW, Alan. Chemistry of the Elements. Elsevier, 1997."
---

# Histórico, Estrutura da Tabela Periódica e Configuração Eletrônica

## Conceitos

### 1. A Necessidade Histórica de Sistematização dos Elementos
Ao longo do século XIX, com a expansão das técnicas de análise química mineral e a descoberta da eletrólise por Humphry Davy, o número de elementos químicos conhecidos saltou de cerca de trinta para mais de sessenta. Diante dessa profusão de substâncias simples com comportamentos reacionais aparentemente díspares, a comunidade científica sentiu a imperiosa necessidade de descobrir uma ordem subjacente na natureza que permitisse correlacionar as propriedades físicas e químicas dos elementos de maneira sistemática e unificada (Atkins; Jones, 2018, p. 44).

---

### 2. A Evolução Histórica das Propostas de Classificação

#### A) As Tríades de Döbereiner (1829)
O químico alemão Johann Wolfgang Döbereiner observou que certos elementos químicos com propriedades marcadamente análogas podiam ser reunidos em grupos de três, denominados **Tríades**. Surpreendentemente, a massa atômica do elemento central correspondia com grande aproximação à média aritmética das massas dos outros dois elementos extremos:
- *Tríade dos Metais Alcalinos:* Lítio ($m_{\text{Li}} \approx 7$), Sódio ($m_{\text{Na}} \approx 23$) e Potássio ($m_{\text{K}} \approx 39$). Média: $\frac{7 + 39}{2} = 23$.
- *Tríade dos Halogênios:* Cloro ($m_{\text{Cl}} \approx 35,5$), Bromo ($m_{\text{Br}} \approx 80$) e Iodo ($m_{\text{I}} \approx 127$). Média: $\frac{35,5 + 127}{2} = 81,25$.

#### B) O Parafuso Telúrico de Chancourtois (1862)
O geólogo francês Alexandre-Émile de Chancourtois organizou os elementos químicos em ordem crescente de suas massas atômicas sobre uma linha helicoidal traçada em um cilindro vertical, inclinada a $45^\circ$. Os elementos com propriedades químicas semelhantes alinhavam-se nas mesmas geratrizes verticais do cilindro.

#### C) A Lei das Oitavas de Newlands (1864)
O químico inglês John Newlands dispôs os elementos em ordem crescente de massas atômicas em colunas de sete. Observou que o oitavo elemento exibia propriedades químicas semelhantes ao primeiro, analogamente às notas de uma escala musical (Dó, Ré, Mi, Fá, Sol, Lá, Si e Dó). Embora satirizada à época por seus contemporâneos, a Lei das Oitavas foi a primeira a capturar a natureza cíclica e periódica das propriedades dos elementos.

#### D) A Genialidade de Dmitri Mendeleev e Julius Lothar Meyer (1869)
De forma independente, o químico russo **Dmitri Ivanovich Mendeleev** e o alemão Julius Lothar Meyer elaboraram a primeira tabela periódica moderna abrangente. Mendeleev organizou os $63$ elementos então conhecidos em linhas horizontais e colunas verticais em **ordem crescente de suas massas atômicas**, agrupando na mesma coluna aqueles que apresentavam propriedades químicas e fórmulas de óxidos e hidretos análogas.

A superioridade do trabalho de Mendeleev sobre todos os seus antecessores residiu em duas atitudes científicas audaciosas:
1. **Inversões Estratégicas por Coerência Química:** Em certos pares de elementos em que a massa atômica teórica invertia a ordem esperada das propriedades (como Telúrio, $A = 127,6$, e Iodo, $A = 126,9$), Mendeleev priorizou as afinidades químicas, mantendo o Telúrio na família dos calcogênios e o Iodo na família dos halogênios, afirmando que as massas atômicas de sua época estavam mal calculadas.
2. **Previsão Precisa de Elementos Desconhecidos:** Mendeleev deixou espaços vazios em sua tabela para elementos ainda não descobertos, aos quais chamou provisoriamente de *Eka-Alumínio*, *Eka-Boro* e *Eka-Silício*. Anos mais tarde, a descoberta do Gálio (1875), Escândio (1879) e Germânio (1886) revelou que as densidades, pontos de fusão e reatividades desses novos metais correspondiam milimetricamente às previsões quantitativas de Mendeleev, consagrando mundialmente a sua tabela periódica.

#### E) A Lei Periódica Moderna de Henry Moseley (1913)
O critério original de Mendeleev — a massa atômica — apresentava inconsistências teóricas inexplicadas. Em 1913, o físico britânico **Henry Moseley**, ao estudar a emissão de raios X por alvos metálicos excitados, estabeleceu que a verdadeira identidade de um elemento reside em sua carga nuclear positiva ($Z$, número de prótons). Nasceu assim a formulação definitiva da **Lei Periódica Moderna**:
> *"Muitas propriedades físicas e químicas das substâncias simples e de seus compostos variam periodicamente em função de seus **números atômicos crescentes ($Z$)**."*

---

### 3. A Estrutura da Tabela Periódica Atual (IUPAC)
A Tabela Periódica contemporânea padronizada pela IUPAC organiza os $118$ elementos químicos conhecidos em uma matriz bidimensional:

#### A) Os Períodos (Linhas Horizontais)
São exatamente **7 períodos**, numerados de $1$ a $7$.
- O número do período corresponde rigorosamente à **quantidade de níveis de energia (camadas eletrônicas)** ocupados por elétrons no átomo em seu estado fundamental:
  - 1º Período: $1$ camada ($K$) — contém apenas $2$ elementos ($\text{H}$ e $\text{He}$).
  - 2º Período: $2$ camadas ($K, L$) — $8$ elementos ($\text{Li}$ ao $\text{Ne}$).
  - 3º Período: $3$ camadas ($K, L, M$) — $8$ elementos ($\text{Na}$ ao $\text{Ar}$).
  - 4º Período: $4$ camadas ($K$ a $N$) — $18$ elementos ($\text{K}$ ao $\text{Kr}$).
  - 5º Período: $5$ camadas ($K$ a $O$) — $18$ elementos ($\text{Rb}$ ao $\text{Xe}$).
  - 6º Período: $6$ camadas ($K$ a $P$) — $32$ elementos ($\text{Cs}$ ao $\text{Rn}$, incluindo a série dos lantanídeos destacados abaixo).
  - 7º Período: $7$ camadas ($K$ a $Q$) — $32$ elementos ($\text{Fr}$ ao $\text{Og}$, incluindo a série dos actinídeos).

#### B) Os Grupos ou Famílias (Colunas Verticais)
São exatamente **18 grupos verticais**, numerados oficialmente de $1$ a $18$ pela IUPAC (substituindo a antiga notação americana de subgrupos $A$ e $B$).
- Os elementos que pertencem ao mesmo grupo possuem a **mesma quantidade de elétrons na camada de valência** (para os elementos representativos), resultando em configurações eletrônicas terminais análogas e comportamentos químicos acentuadamente semelhantes.
- *Nomenclatura Tradicional das Famílias Representativas:*
  - **Grupo 1 (Metais Alcalinos):** Configuração terminal $ns^1$. Lítio ($\text{Li}$), Sódio ($\text{Na}$), Potássio ($\text{K}$), Rubídio ($\text{Rb}$), Césio ($\text{Cs}$), Frâncio ($\text{Fr}$). Metais moles, ultra-reativos, que reagem violentamente com a água. (O Hidrogênio não é metal alcalino).
  - **Grupo 2 (Metais Alcalinoterrosos):** Configuração terminal $ns^2$. Berílio ($\text{Be}$), Magnésio ($\text{Mg}$), Cálcio ($\text{Ca}$), Estrôncio ($\text{Sr}$), Bário ($\text{Ba}$), Rádio ($\text{Ra}$). Menos reativos que o Grupo 1, formam compostos básicos abundantes na crosta terrestre.
  - **Grupo 13 (Família do Boro):** Configuração terminal $ns^2\,np^1$. Boro ($\text{B}$), Alumínio ($\text{Al}$), Gálio ($\text{Ga}$), Índio ($\text{In}$), Tálio ($\text{Tl}$).
  - **Grupo 14 (Família do Carbono):** Configuração terminal $ns^2\,np^2$. Carbono ($\text{C}$), Silício ($\text{Si}$), Germânio ($\text{Ge}$), Estanho ($\text{Sn}$), Chumbo ($\text{Pb}$).
  - **Grupo 15 (Família do Nitrogênio ou Pnictogênios):** Configuração terminal $ns^2\,np^3$. Nitrogênio ($\text{N}$), Fósforo ($\text{P}$), Arsênio ($\text{As}$), Antimônio ($\text{Sb}$), Bismuto ($\text{Bi}$).
  - **Grupo 16 (Calcogênios — "formadores de cobre/minérios"):** Configuração terminal $ns^2\,np^4$. Oxigênio ($\text{O}$), Enxofre ($\text{S}$), Selênio ($\text{Se}$), Telúrio ($\text{Te}$), Polônio ($\text{Po}$).
  - **Grupo 17 (Halogênios — "formadores de sais"):** Configuração terminal $ns^2\,np^5$. Flúor ($\text{F}$), Cloro ($\text{Cl}$), Bromo ($\text{Br}$), Iodo ($\text{I}$), Ástato ($\text{At}$). Ametais altamente eletronegativos e oxidantes energéticos.
  - **Grupo 18 (Gases Nobres ou Raros):** Configuração terminal estável $ns^2\,np^6$ (com exceção do Hélio, que é estável com $1s^2$). Hélio ($\text{He}$), Neônio ($\text{Ne}$), Argônio ($\text{Ar}$), Criptônio ($\text{Kr}$), Xenônio ($\text{Xe}$), Radônio ($\text{Rn}$), Oganessônio ($\text{Og}$). Apresentam inércia química excepcional em condições ambientes.
  - **O Hidrogênio ($\text{H}$):** É um elemento singular que possui $1$ próton e $1$ elétron ($1s^1$). Não possui família química real. Embora posicionado no topo do Grupo 1 por possuir $1$ elétron na camada única, não é metal; comporta-se como um ametal formador de moléculas diatômicas gasosas ($\text{H}_2$).

---

### 4. A Divisão em Blocos Eletrônicos ($s, p, d, f$)
A Tabela Periódica é a manifestação gráfica direta da mecânica quântica e do Diagrama de Linus Pauling. Conforme o subnível mais energético em que reside o último elétron da distribuição fundamental, a tabela divide-se em quatro blocos:

1. **Bloco $s$ (Grupos 1 e 2 + Hélio):** Subnível mais energético $s^1$ ou $s^2$. Compreende os metais mais eletropositivos.
2. **Bloco $p$ (Grupos 13 a 18):** Subnível mais energético $p^1$ a $p^6$. Juntamente com o bloco $s$, forma os **Elementos Representativos**.
3. **Bloco $d$ (Grupos 3 a 12):** Subnível mais energético $(n-1)d^1$ a $(n-1)d^{10}$. Denominados **Elementos de Transição Externa**. São todos metais com valências múltiplas, cátions coloridos e condutividade elevada.
4. **Bloco $f$ (Duas linhas destacadas na base da tabela):** Subnível mais energético $(n-2)f^1$ a $(n-2)f^{14}$. Denominados **Elementos de Transição Interna**:
   - *Lantanídeos (Terras Raras):* Pertencem formalmente ao 6º período e ao Grupo 3, com preenchimento progressivo do subnível $4f$ ($Z = 57$ a $71$).
   - *Actinídeos:* Pertencem ao 7º período e ao Grupo 3, com preenchimento do subnível $5f$ ($Z = 89$ a $103$). São todos radioativos; a partir do Urânio ($Z = 92$), são elementos sintéticos artificiais transurânicos produzidos em aceleradores de partículas.

---

## Exemplos (Na Prática)

### Exemplo 1: Localização de um Elemento na Tabela a Partir de Seu Número Atômico
Dado um elemento químico hipotético $X$ que possui número atômico $Z = 34$, determine sem consultar a Tabela Periódica:
1. Sua configuração eletrônica completa.
2. O período em que se encontra.
3. O grupo (família) e o bloco quântico ao qual pertence.
4. Sua classificação em metal, ametal ou gás nobre.

**Resolução Passo a Passo:**
1. Distribuição de Linus Pauling para $34$ elétrons:
   $$1s^2\quad 2s^2\quad 2p^6\quad 3s^2\quad 3p^6\quad 4s^2\quad 3d^{10}\quad 4p^4$$
2. **Determinação do Período:** O maior número quântico principal $n$ que contém elétrons é $n = 4$ (camadas $1, 2, 3$ e $4$). Logo, o elemento pertence ao **4º Período**.
3. **Determinação do Bloco e Grupo:**
   - O subnível mais energético é o $4p^4$. Como termina em subnível $p$, pertence ao **Bloco $p$** (elemento representativo).
   - O número de elétrons na camada de valência ($n=4$) é a soma dos elétrons em $4s^2$ e $4p^4$: $2 + 4 = 6$ elétrons de valência.
   - Pela convenção oficial da IUPAC para o bloco $p$, o número do grupo é $10 + \text{elétrons de valência} = 10 + 6 = 16$.
   - O elemento pertence ao **Grupo 16 (Família dos Calcogênios)**.
4. **Classificação:** Pertencendo ao Grupo 16 no 4º período, trata-se do elemento Selênio ($\text{Se}$), classificado como um **ametal** (não-metal).

---

### Exemplo 2: Discriminação entre Transição Externa e Transição Interna
Analise a configuração eletrônica terminal de duas espécies metálicas no estado fundamental:
- Átomo $A$: $[\text{Ar}]\,4s^2\,3d^7$
- Átomo $B$: $[\text{Xe}]\,6s^2\,4f^3$
Classifique cada espécie na sistemática da Tabela Periódica.

**Resolução:**
- **Átomo $A$:** O subnível mais energético é o $3d^7$. Pertence ao bloco $d$, caracterizando um **Elemento de Transição Externa**. Seu período é o 4º (maior $n=4$). Seu grupo é obtido pela soma dos elétrons em $s$ e $d$: $2 + 7 = 9$ (Grupo 9 da Tabela Periódica, correspondente ao Cobalto, $_{27}\text{Co}$).
- **Átomo $B$:** O subnível mais energético é o $4f^3$. Pertence ao bloco $f$, caracterizando um **Elemento de Transição Interna** pertencente à série dos **Lantanídeos** (6º período, alocado coletivamente no Grupo 3, correspondente ao Praseodímio, $_{59}\text{Pr}$).

---

## Erros Comuns

| Padrão de Erro | Explicação Conceitual | Raciocínio Corretivo |
|---|---|---|
| Achar que a Tabela Periódica moderna é ordenada por massa atômica. | O estudante memoriza o modelo histórico de Mendeleev e esquece a revisão de Moseley. | A ordenação oficial moderna é estritamente pelo **Número Atômico crescente ($Z$, quantidade de prótons)**, conforme estabelecido por Henry Moseley. |
| Incluir o Hidrogênio na família dos metais alcalinos. | O hidrogênio está desenhado no topo da coluna 1 por conveniência da sua configuração $1s^1$. | O hidrogênio **não é metal alcalino**. É um ametal gasoso formador de moléculas com comportamento eletroquímico singular que não compartilha as propriedades metálicas da família. |
| Confundir o número do período com o subnível mais energético. | O estudante vê o subnível $3d$ em $[\text{Ar}]\,4s^2\,3d^6$ e acha que o ferro está no 3º período. | O período é dado pelo **maior valor de $n$** (camada de valência). No ferro, a camada mais externa é $4s^2$, logo ele pertence ao **4º período**, embora seu subnível mais energético seja o $3d$. |
| Achar que os elementos de transição interna pertencem a períodos separados no fundo. | As duas linhas destacadas na base da tabela levam a crer que existem um "8º e 9º períodos". | Os lantanídeos pertencem integralmente ao **6º período** e os actinídeos pertencem ao **7º período**, ambos inseridos no Grupo 3. São destacados abaixo apenas por conveniência de proporção gráfica na impressão em papel. |

---

## Conexões Interdisciplinares

- **Engenharia de Eletrônica e Semicondutores:** O silício ($\text{Si}$) e o germânio ($\text{Ge}$), situados no Grupo 14 na fronteira entre metais e ametais, possuem bandas proibidas de energia (*bandgap*) perfeitas que viabilizam a dopagem atômica para criação de transistores, chips e processadores computacionais.
- **Geopolítica e Terras Raras:** Os elementos lantanídeos (Neodímio, Samário, Disprósio) são insumos minerais estratégicos globais indispensables na fabricação de superímãs para turbinas eólicas e motores de veículos elétricos.
- **Medicina e Farmacologia:** A semelhança química entre elementos do mesmo grupo explica a toxicidade do chumbo ($\text{Pb}^{2+}$, Grupo 14) que mimetiza o cálcio ($\text{Ca}^{2+}$, Grupo 2) nos ossos humanos, e o uso de sais de Lítio ($\text{Li}^+$, Grupo 1) como estabilizadores de humor na psiquiatria.
- **Astrofísica Nuclear:** A nucleossíntese estelar em supernovas e fusões de estrelas de nêutrons (processo $r$) é o fenômeno cosmológico responsável pela formação dos elementos pesados da Tabela Periódica além do ferro.

---

## Resumo para Revisão

- **Evolução Histórica:** Döbereiner (tríades), Newlands (oitavas), Mendeleev (tabela periódica por massa com previsão de lacunas) e Moseley (lei periódica moderna por número atômico $Z$).
- **Estrutura Atual:**
  - *7 Períodos (linhas):* Indicam a quantidade de camadas eletrônicas ocupadas ($n = 1$ a $7$).
  - *18 Grupos (colunas):* Agrupam elementos com configurações eletrônicas análogas e propriedades químicas semelhantes.
- **Famílias Notáveis:** Alcalinos (1), Alcalinoterrosos (2), Calcogênios (16), Halogênios (17) e Gases Nobres (18). O Hidrogênio é um elemento à parte.
- **Blocos Quânticos:**
  - *Blocos $s$ e $p$:* Elementos Representativos.
  - *Bloco $d$:* Elementos de Transição Externa.
  - *Bloco $f$:* Elementos de Transição Interna (Lantanídeos no 6º período e Actinídeos no 7º período).
- Próximo tópico recomendado na sequência curricular: [Propriedades Periódicas e Aperiódicas dos Elementos](qui1-c07-obj2-propriedades-periodicas-aperiodicas.md).

---

## Referências

- ATKINS, Peter; JONES, Loretta. *Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente*. 7. ed. Porto Alegre: Bookman, 2018.
- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*. Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.
- BROWN, Theodore L.; LEMAY, H. Eugene; BURSTEN, Bruce E.; MURPHY, Catherine J.; WOODWARD, Patrick M.; STOLTZFUS, Matthew W. *Química: A Ciência Central*. 13. ed. São Paulo: Pearson Education do Brasil, 2016.
- FELTRE, Ricardo. *Química: Química Geral (Volume 1)*. 6. ed. São Paulo: Moderna, 2004.
- GREENWOOD, Norman N.; EARNSHAW, Alan. *Chemistry of the Elements*. 2. ed. Oxford: Butterworth-Heinemann, 1997.

---
> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`qui1-c07-obj1-historico-estrutura-tabela-periodica-exercicios.md`) utilizando a skill **Exercise Creator**.
"""

C07_OBJ2 = r"""---
série: "1ª Série"
disciplina: "Química"
unidade_temática: "Tabela Periódica dos Elementos"
objeto_de_conhecimento: "Propriedades Periódicas e Aperiódicas dos Elementos"
habilidades: "EM13CNT201, EM13CNT302, EM13CNT307"
pré-requisitos: "Histórico, Estrutura da Tabela Periódica e Configuração Eletrônica (qui1-c07-obj1-historico-estrutura-tabela-periodica.md)"
nível_dificuldade: "Intermediário"
tempo_estimado_de_leitura: "30 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Propriedades Periódicas", "Raio Atômico", "Raio Iônico", "Energia de Ionização", "Afinidade Eletrônica", "Eletronegatividade", "Carga Nuclear Efetiva", "Efeito de Blindagem"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); FELTRE, Ricardo. Química: Química Geral. Moderna, 2004; ATKINS, Peter; JONES, Loretta. Princípios de Química. Bookman, 2018; BROWN, Theodore L. et al. Química: A Ciência Central. Pearson, 2016; RUSSELL, John B. Química Geral. McGraw-Hill, 1994."
---

# Propriedades Periódicas e Aperiódicas dos Elementos

## Conceitos

### 1. Distinção entre Propriedades Periódicas e Aperiódicas
A organização dos elementos químicos em ordem crescente de seus números atômicos revela dois padrões comportamentais distintos em relação às suas propriedades macroscópicas e submicroscópicas (Feltre, 2004, p. 84):
1. **Propriedades Aperiódicas:** São aquelas cujos valores numéricos crescem ou decrescem de forma contínua, monótona ou linear com o aumento do número atômico ($Z$), sem exibir repetições cíclicas de máximos e mínimos.
   - *Exemplos:* A massa atômica dos elementos (que cresce de forma praticamente contínua com $Z$) e o calor específico das substâncias simples (que diminui continuamente com o aumento da massa molar segundo a Lei de Dulong-Petit).
2. **Propriedades Periódicas:** São aquelas cujos valores aumentam e diminuem em intervalos regulares à medida que o número atômico cresce, repetindo perfis gráficos oscilatórios semelhantes ao longo de cada período da Tabela Periódica.
   - *Exemplos:* Raio atômico, energia de ionização, afinidade eletrônica, eletronegatividade, eletropositividade, densidade absoluta e ponto de fusão.

---

### 2. Os Dois Fatores Determinantes: Carga Nuclear Efetiva ($Z_{\text{ef}}$) e Efeito de Blindagem
A compreensão teórica rigorosa das variações periódicas apoia-se em dois conceitos fundamentais da mecânica ondulatória (Atkins; Jones, 2018, p. 48):

1. **A Força Atrativa Nuclear e a Carga Nuclear Efetiva ($Z_{\text{ef}}$):** Os elétrons mais externos da camada de valência são atraídos eletrostaticamente pelos prótons do núcleo. No entanto, os elétrons das camadas internas (o caroço eletrônico) interpõem-se entre o núcleo e os elétrons de valência, repelindo-os eletrostaticamente. Esse fenômeno denomina-se **Efeito de Blindagem Eletrônica** ($\sigma$ ou $S$). A carga líquida que o elétron de valência efetivamente experimenta é a **Carga Nuclear Efetiva**:
   $$Z_{\text{ef}} = Z - S$$
   Ao longo de um mesmo período (da esquerda para a direita), o número de prótons $Z$ cresce a cada coluna, enquanto novos elétrons são adicionados à mesma camada principal (blindagem $S$ cresce muito pouco). Como consequência, **$Z_{\text{ef}}$ aumenta significativamente da esquerda para a direita**, puxando a nuvem eletrônica com violência para mais perto do núcleo.
2. **O Número de Camadas Eletrônicas ($n$):** Ao descer ao longo de um mesmo grupo (de cima para baixo), adiciona-se uma camada eletrônica inteira a cada período. O aumento na distância média do elétron ao núcleo sobrepuja o aumento de carga nuclear, expandindo o volume atômico.

---

### 3. As Principais Propriedades Periódicas

#### A) Raio Atômico
O raio de um átomo isolado não pode ser medido diretamente com uma régua mecânica, pois a nuvem eletrônica não possui uma borda física rígida. Define-se operacionalmente o **raio atômico** como a metade da distância internuclear ($d$) entre dois átomos idênticos ligados quimicamente em uma substância simples:
$$r = \frac{d}{2}$$
- **Variação na Tabela Periódica:**
  - *Nas Famílias (de cima para baixo):* O raio atômico **aumenta**, pois cresce o número de camadas eletrônicas ocupadas ($n$).
  - *Nos Períodos (da direita para a esquerda):* O raio atômico **aumenta para a esquerda**. Indo para a direita, como o número de camadas é o mesmo e a carga nuclear efetiva ($Z_{\text{ef}}$) aumenta, o núcleo atrai mais fortemente os elétrons de valência, comprimindo o raio atômico.
  - *Resumo do Crescimento do Raio Atômico:* **Para a esquerda e para baixo** ($\swarrow$). O maior átomo da tabela é o Césio/Frâncio; o menor é o Hélio/Hidrogênio.

#### B) Comparação de Raios Iônicos
1. **Raio do Cátion vs Raio do Átomo Neutro ($r_{\text{cátion}} < r_{\text{neutro}}$):**
   Ao perder elétrons para formar um cátion, frequentemente perde-se a totalidade da camada mais externa. Além disso, a mesma quantidade de prótons nucleares passa a atrair um número menor de elétrons, aumentando a atração eletrostática por elétron e contraindo a nuvem eletrônica.
   - *Exemplo:* $r(\text{Na}^+) \approx 102\,\text{pm} < r(\text{Na}^0) \approx 186\,\text{pm}$.
2. **Raio do Ânion vs Raio do Átomo Neutro ($r_{\text{ânion}} > r_{\text{neutro}}$):**
   Ao receber elétrons, a repulsão mútua entre os elétrons da camada de valência intensifica-se sem qualquer acréscimo de prótons no núcleo, forçando a expansão volumétrica da nuvem.
   - *Exemplo:* $r(\text{Cl}^-) \approx 181\,\text{pm} > r(\text{Cl}^0) \approx 99\,\text{pm}$.
3. **Séries Isoeletrônicas:**
   Em espécies químicas com a mesma quantidade de elétrons, **o raio diminui à medida que o número atômico ($Z$) aumenta**, pois uma maior quantidade de prótons atrai com mais força o mesmo número de elétrons:
   $$r(\text{N}^{3-}) > r(\text{O}^{2-}) > r(\text{F}^-) > r(\text{Ne}) > r(\text{Na}^+) > r(\text{Mg}^{2+}) > r(\text{Al}^{3+})$$

#### C) Energia ou Potencial de Ionização (E.I.)
É a energia mínima necessária para **remover um elétron** de um átomo (ou íon) isolado no estado gasoso e no seu estado fundamental, transformando-o em um cátion gasoso:
$$\text{X}_{(g)} + \text{1ª E.I.} \to \text{X}^+_{(g)} + e^-$$
- É um processo invariavelmente **endotérmico** ($\Delta H > 0$).
- A retirada de elétrons sucessivos exige energias exponencialmente maiores ($\text{1ª E.I.} < \text{2ª E.I.} < \text{3ª E.I.}$), pois o raio contrai e a atração nuclear por elétron remanescente cresce. Quando a remoção passa a atingir uma camada interna fechada de gás nobre, ocorre um **salto energético monumental** de mais de $500\%$.
- *Variação Periódica:* Quanto menor o raio atômico, mais próximo do núcleo o elétron se encontra e mais fortemente está retido. Logo, a Energia de Ionização cresce no sentido oposto ao raio atômico: **Para a direita e para cima** ($\nearrow$). O Hélio possui a maior 1ª E.I. da tabela periódica.

#### D) Afinidade Eletrônica ou Eletroafinidade (A.E.)
É a quantidade de energia liberada (ou variada) quando um elétron é adicionado a um átomo neutro isolado no estado gasoso, formando um ânion gasoso monovalente:
$$\text{X}_{(g)} + e^- \to \text{X}^-_{(g)} + \text{Energia liberada}$$
- Mede a tendência de um átomo ametálico de atrair e incorporar um elétron livre.
- *Variação Periódica:* Cresce **para a direita e para cima** ($\nearrow$), desconsiderando os gases nobres (que possuem octeto fechado estável e A.E. desfavorável). O elemento com maior afinidade eletrônica da tabela periódica é o **Cloro** ($\approx -349\,\text{kJ/mol}$), superando sutilmente o Flúor devido à forte repulsão intereletrônica no pequeno raio do flúor.

#### E) Eletronegatividade e Eletropositividade
- **Eletronegatividade (Escala de Linus Pauling):** Mede a capacidade ou tendência de um átomo de **atrair para si o par compartilhado de elétrons em uma ligação química covalente**. Não se aplica aos gases nobres ordinários.
  - Variação: Cresce **para a direita e para cima** ($\nearrow$).
  - Fila decrescente clássica de eletronegatividade:
    $$\text{F} > \text{O} > \text{N} \approx \text{Cl} > \text{Br} > \text{I} \approx \text{S} \approx \text{C} > \text{P} \approx \text{H} > \text{metais}$$
    O Flúor é o elemento mais eletronegativo da natureza (valor $4,0$ na escala de Pauling).
- **Eletropositividade (Caráter Metálico):** Tendência de um átomo de perder elétrons, oxidar-se e formar cátions em ligações químicas. Varia no sentido exatamente oposto à eletronegatividade: **para a esquerda e para baixo** ($\swarrow$). O Frâncio e o Césio são os elementos mais eletropositivos.

---

## Exemplos (Na Prática)

### Exemplo 1: Identificação de Camada de Valência por Energias de Ionização Sucessivas
A tabela a seguir apresenta os valores experimentais das quatro primeiras energias de ionização consecutivas (em $\text{kJ/mol}$) de um elemento representativo $M$:

| 1ª E.I. | 2ª E.I. | 3ª E.I. | 4ª E.I. |
|---|---|---|---|
| $578\,\text{kJ/mol}$ | $1.817\,\text{kJ/mol}$ | $2.745\,\text{kJ/mol}$ | $11.578\,\text{kJ/mol}$ |

Com base nesses dados termoquímicos:
1. Determine quantos elétrons o elemento $M$ possui em sua camada de valência.
2. Identifique a qual grupo (família) da Tabela Periódica ele pertence.
3. Preveja a fórmula do composto iônico formado entre o elemento $M$ e o oxigênio ($_{8}\text{O}$).

**Resolução Passo a Passo:**
1. Analisando a evolução das energias de ionização:
   - Da 1ª para a 2ª: aumenta cerca de $3$ vezes ($578 \to 1.817$).
   - Da 2ª para a 3ª: aumenta cerca de $1,5$ vezes ($1.817 \to 2.745$).
   - Da 3ª para a 4ª: ocorre um salto energético gigantesco de mais de **$4,2$ vezes** ($2.745 \to 11.578\,\text{kJ/mol}$).
2. Esse salto abrupto demonstra que os três primeiros elétrons estavam situados na camada de valência externa e foram removidos com relativa facilidade. O quarto elétron pertence a uma camada interna mais profunda e energeticamente blindada, com configuração estável de gás nobre. Logo, o elemento $M$ possui **$3$ elétrons de valência**.
3. Pertencendo ao bloco dos representativos com 3 elétrons de valência, situa-se no **Grupo 13 (Família do Boro)**, formando tipicamente o cátion trivalente $M^{3+}$ (como o Alumínio).
4. O oxigênio pertence ao Grupo 16 e recebe $2$ elétrons para atingir o octeto, formando o ânion bivalente $\text{O}^{2-}$. Pela regra do cruzamento de valências eletrostáticas:
   $$M^{3+} + \text{O}^{2-} \implies \mathbf{M_2O_3}$$

---

### Exemplo 2: Ordenação de Raios em Série Isoeletrônica
Ordene em ordem estritamente crescente de raio atômico ou iônico as seguintes espécies isoeletrônicas com $10$ elétrons: $_{12}\text{Mg}^{2+}$, $_{9}\text{F}^{-}$, $_{11}\text{Na}^{+}$, $_{8}\text{O}^{2-}$.

**Resolução:**
1. Todas as quatro espécies possuem exatamente $10$ elétrons na eletrosfera.
2. O fator que desempata a atração culombiana é a quantidade de cargas positivas no núcleo (prótons, $Z$):
   - $\text{Mg}^{2+}$ possui $Z = 12$ prótons.
   - $\text{Na}^+$ possui $Z = 11$ prótons.
   - $\text{F}^-$ possui $Z = 9$ prótons.
   - $\text{O}^{2-}$ possui $Z = 8$ prótons.
3. Quanto maior o número de prótons, mais intensamente a nuvem de $10$ elétrons é comprimida em direção ao núcleo, diminuindo o raio iônico.
4. Ordem crescente de raio:
   $$\mathbf{r(\text{Mg}^{2+}) < r(\text{Na}^+) < r(\text{F}^-) < r(\text{O}^{2-})}$$

---

## Erros Comuns

| Padrão de Erro | Explicação Conceitual | Raciocínio Corretivo |
|---|---|---|
| Acreditar que o raio do cátion é maior que o do átomo neutro porque "ganhou carga positiva". | O estudante confunde sinal algébrico de carga ($+$) com aumento de massa ou volume. | Cátion forma-se pela **perda de elétrons**. Menos elétrons com o mesmo núcleo positivo geram maior atração e contração de volume ($r_{\text{cátion}} < r_{\text{neutro}}$). |
| Atribuir eletronegatividade elevada aos gases nobres por estarem na extrema direita. | Aplica-se mecanicamente a seta periódica sem analisar a definição do conceito. | Eletronegatividade mede a atração por elétrons em **ligações químicas covalentes**. Como os gases nobres possuem octeto completo e inércia em condições ambientes, eles **não possuem eletronegatividade** na escala clássica de Pauling. |
| Achar que a 2ª Energia de Ionização pode ser menor que a 1ª. | Supõe-se que, após perder o primeiro elétron, o segundo sai com maior facilidade. | A cada elétron retirado, o raio diminui e a atração nuclear restante por elétron aumenta. A energia de ionização subsequente é **sempre estritamente maior** que a anterior ($\text{1ª E.I.} < \text{2ª E.I.} < \text{3ª E.I.}$). |
| Confundir eletronegatividade com eletroafinidade. | O estudante trata ambos os termos como sinônimos perfeitos. | Eletroafinidade mede a energia na captura de um elétron por um átomo isolado no vácuo gasoso; eletronegatividade mede a atração sobre o par eletrônico compartilhado em uma ligação química molecular. |

---

## Conexões Interdisciplinares

- **Fisiologia Humana e Potencial de Ação:** O impulso nervoso neuronal nos axônios decorre da Bomba de Sódio-Potássio ($\text{Na}^+/\text{K}^+$ ATPase). Os canais iônicos de membrana discriminam os dois cátions exclusivamente pela diferença em seus **raios iônicos hidratados** ($r_{\text{Na}^+} < r_{\text{K}^+}$).
- **Metalurgia e Baterias de Íon-Lítio:** O Lítio é a base dos veículos elétricos modernos porque combina o menor raio atômico entre os metais com a mais baixa massa molar e extraordinária densidade de carga, maximizando a densidade de energia por quilograma de bateria.
- **Geoquímica e Cristalografia:** A Regra de Goldschmidt na mineralogia dita que dois íons podem se substituir livremente em uma rede cristalina magmática se seus raios iônicos divergirem por menos de $15\%$, explicando a dispersão de elementos traço na crosta terrestre.
- **Engenharia de Corrosão:** Metais com baixa energia de ionização e alta eletropositividade (como zinco e magnésio) são utilizados como **anodos de sacrifício** em cascos de navios e oleodutos enterrados, oxidando-se prioritariamente para proteger o ferro contra a ferrugem.

---

## Resumo para Revisão

- **Carga Nuclear Efetiva ($Z_{\text{ef}} = Z - S$):** Aumenta da esquerda para a direita no período, comprimindo a eletrosfera.
- **Raio Atômico:** Cresce para a esquerda e para baixo ($\swarrow$). Maior no Césio/Frâncio, menor no Hélio.
- **Raios Iônicos:**
  - Cátion < Átomo Neutro (contração da nuvem).
  - Ânion > Átomo Neutro (expansão por repulsão intereletrônica).
  - Em isoeletrônicos: maior $Z \implies$ menor raio.
- **Energia de Ionização:** Energia para remover elétron no estado gasoso. Cresce para a direita e para cima ($\nearrow$). Atinge saltos abruptos ao quebrar camadas internas estáveis.
- **Afinidade Eletrônica:** Energia liberada ao receber elétron gasoso. Máxima nos halogênios (Cloro é o maior).
- **Eletronegatividade:** Atração sobre o par ligante. Cresce para a direita e para cima ($\nearrow$). O Flúor é o mais eletronegativo ($4,0$).
- **Eletropositividade:** Tendência de perder elétrons (caráter metálico). Cresce para a esquerda e para baixo ($\swarrow$).
- Próximo tópico recomendado na sequência curricular: [Estabilidade Eletrônica e Ligação Iônica](qui1-c08-obj1-teoria-octeto-ligacao-ionica.md).

---

## Referências

- ATKINS, Peter; JONES, Loretta. *Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente*. 7. ed. Porto Alegre: Bookman, 2018.
- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*. Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.
- BROWN, Theodore L.; LEMAY, H. Eugene; BURSTEN, Bruce E.; MURPHY, Catherine J.; WOODWARD, Patrick M.; STOLTZFUS, Matthew W. *Química: A Ciência Central*. 13. ed. São Paulo: Pearson Education do Brasil, 2016.
- FELTRE, Ricardo. *Química: Química Geral (Volume 1)*. 6. ed. São Paulo: Moderna, 2004.
- RUSSELL, John B. *Química Geral (Volume 1)*. 2. ed. São Paulo: Makron Books, 1994.

---
> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`qui1-c07-obj2-propriedades-periodicas-aperiodicas-exercicios.md`) utilizando a skill **Exercise Creator**.
"""

C08_OBJ1 = r"""---
série: "1ª Série"
disciplina: "Química"
unidade_temática: "Ligações Químicas Interatômicas"
objeto_de_conhecimento: "Estabilidade Eletrônica e Ligação Iônica"
habilidades: "EM13CNT101, EM13CNT307"
pré-requisitos: "Propriedades Periódicas e Aperiódicas dos Elementos (qui1-c07-obj2-propriedades-periodicas-aperiodicas.md)"
nível_dificuldade: "Básico"
tempo_estimado_de_leitura: "30 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Ligações Químicas", "Gases Nobres", "Teoria do Octeto", "Gilbert Lewis", "Ligação Iônica", "Retículo Cristalino", "Energia Reticular", "Propriedades dos Compostos Iônicos"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); FELTRE, Ricardo. Química: Química Geral. Moderna, 2004; ATKINS, Peter; JONES, Loretta. Princípios de Química. Bookman, 2018; BROWN, Theodore L. et al. Química: A Ciência Central. Pearson, 2016; BRADY, James E.; HUMISTON, Gerard E. Química Geral. LTC, 1986."
---

# Estabilidade Eletrônica e Ligação Iônica

## Conceitos

### 1. Por que os Átomos se Ligam? O Princípio da Energia Potencial Mínima
Com exceção dos gases nobres, os átomos isolados raramente são encontrados em estado livre e desimpedido na natureza. A tendência espontânea da matéria de unir átomos mediante **Ligações Químicas** decorre de um imperativo termodinâmico fundamental: a busca pela **estabilidade eletrônica e energia potencial mínima** (Atkins; Jones, 2018, p. 54).

Quando dois átomos se aproximam, forças eletrostáticas atrativas (núcleo de um átomo atraindo a nuvem eletrônica do outro) e repulsivas (núcleo contra núcleo, elétron contra elétron) entram em competição. A uma distância internuclear precisa (o comprimento de ligação de equilíbrio), a energia potencial do sistema atinge um mínimo estável absoluto. A formação de qualquer ligação química é um processo espontaneamente **exotérmico** (libera calor), e a quebra de uma ligação requer invariavelmente o fornecimento de energia (**endotérmico**).

---

### 2. A Teoria do Octeto (Lewis e Kossel, 1916)
Ao investigar por que os gases nobres (Grupo 18) eram as únicas espécies químicas monoatômicas que não formavam compostos espontaneamente, o químico norte-americano **Gilbert Newton Lewis** e o alemão **Walther Kossel** observaram que todos eles (com exceção do Hélio, que possui $2$ elétrons em sua camada única $K$) compartilham uma configuração de valência comum com **$8$ elétrons**:
$$ns^2\,np^6\quad(8\text{ elétrons na camada de valência})$$
A partir dessa constatação, formularam a célebre **Regra ou Teoria do Octeto**:
> *"Muitos átomos ligam-se uns aos outros perdendo, ganhando ou compartilhando elétrons com o objetivo de adquirir a configuração eletrônica estável de um gás nobre, ou seja, preencher sua camada de valência com $8$ elétrons (ou $2$ elétrons, no caso do dupleto do hélio)."*

---

### 3. A Ligação Iônica (Eletrovalente ou Heteropolar)
A **Ligação Iônica** estabelece-se tipicamente entre elementos que possuem uma **diferença drástica de eletronegatividade** ($\Delta E > 1,7$ a $2,0$ na escala de Pauling):
- Um elemento de acentuado caráter metálico (baixa energia de ionização, baixa afinidade eletrônica, tendência a perder elétrons — Metais dos Grupos 1, 2 e certos metais de transição).
- Um elemento de acentuado caráter ametálico (alta eletronegatividade, alta afinidade eletrônica, tendência a receber elétrons — Ametais dos Grupos 15, 16 e 17, além do hidrogênio).

#### A) O Mecanismo da Transferência Irreversível de Elétrons
A ligação iônica ocorre em três etapas conceituais consecutivas:
1. **Transferência de Elétrons:** O átomo metálico transfere integralmente seus elétrons de valência para o átomo ametálico.
2. **Formação de Cátions e Ânions:** O metal converte-se em um cátion estável com o octeto da camada anterior completa, e o ametal converte-se em um ânion estável com octeto completo em sua valência.
3. **Interação Eletrostática Não Direcional:** Os cátions e ânions formados atraem-se mutuamente através da Força Eletrostática de Coulomb, regida pela física clássica:
   $$F_e = k \cdot \frac{|q_1 \cdot q_2|}{r^2}$$

#### B) Determinação de Fórmulas Empíricas (A Regra do Cruzamento de Valências)
Como a matéria macroscópica resultante é eletricamente neutra, a soma de todas as cargas positivas dos cátions deve anular exatamente a soma de todas as cargas negativas dos ânions:
$$\text{Metal: } \text{M}^{x+}\quad\text{e}\quad\text{Ametal: } \text{A}^{y-} \implies \mathbf{M_y A_x}$$
- *Exemplo 1:* Sódio ($\text{Na}^+$, perde $1\,e^-$) e Cloro ($\text{Cl}^-$, ganha $1\,e^-$):
  $$\text{Na}^+ + \text{Cl}^- \implies \mathbf{NaCl}\quad\text{(Cloreto de Sódio)}$$
- *Exemplo 2:* Magnésio ($\text{Mg}^{2+}$, perde $2\,e^-$) e Flúor ($\text{F}^-$, ganha $1\,e^-$):
  $$\text{Mg}^{2+} + \text{F}^- \implies \mathbf{MgF_2}\quad\text{(Fluoreto de Magnésio)}$$
- *Exemplo 3:* Alumínio ($\text{Al}^{3+}$, perde $3\,e^-$) e Oxigênio ($\text{O}^{2-}$, ganha $2\,e^-$):
  $$\text{Al}^{3+} + \text{O}^{2-} \implies \mathbf{Al_2O_3}\quad\text{(Óxido de Alumínio)}$$

---

### 4. A Estrutura do Retículo Cristalino e a Energia de Rede (Reticular)
Uma das distinções conceituais mais importantes da química é que **NÃO EXISTEM MOLÉCULAS ISOLADAS EM COMPOSTOS IÔNICOS**.

A fórmula $\text{NaCl}$ não representa uma partícula isolada de um átomo de sódio colado em um átomo de cloro. Em vez disso, íons de sinais opostos organizam-se espontaneamente no espaço tridimensional formando uma rede geométrica ordenada e infinita denominada **Retículo Cristalino Iônico** (Feltre, 2004, p. 102). No cristal de sal de cozinha ($\text{NaCl}$), cada cátion $\text{Na}^+$ encontra-se circundado octaedricamente por $6$ ânions $\text{Cl}^-$ vizinhos mais próximos, e cada ânion $\text{Cl}^-$ está coordenado por $6$ cátions $\text{Na}^+$ vizinhos (número de coordenação $6:6$). A fórmula $\text{NaCl}$ é meramente uma **fórmula unitária mínima** que expressa a proporção estequiométrica real de $1:1$ entre os íons na rede.

#### A) A Energia Reticular (Ciclo de Born-Haber)
A estabilidade colossal dos sólidos iônicos é governada pela **Energia Reticular** ($E_{\text{ret}}$), definida como a quantidade de energia liberada quando um mol de um composto iônico sólido cristalino é formado a partir de seus cátions e ânions gasosos infinitamente separados:
$$\text{M}^+_{(g)} + \text{X}^-_{(g)} \to \text{MX}_{(s)} + E_{\text{ret}}\quad(\Delta H < 0)$$
Pela Equação de Born-Landé, a energia reticular é diretamente proporcional ao produto das cargas iônicas ($|q_1 \cdot q_2|$) e inversamente proporcional à soma dos raios iônicos ($r_+ + r_-$). É por isso que o óxido de magnésio ($\text{MgO}$, cargas $+2$ e $-2$) possui uma energia reticular quase quatro vezes maior e ponto de fusão incomparavelmente mais alto ($2.852\,^\circ\text{C}$) do que o fluoreto de sódio ($\text{NaF}$, cargas $+1$ e $-1$, $\text{PF} = 993\,^\circ\text{C}$).

---

### 5. Propriedades Macroscópicas Típicas dos Compostos Iônicos
A força imensa e não direcional das atrações eletrostáticas no retículo cristalino dita o comportamento físico dos compostos iônicos:
1. **Estado Físico:** São invariavelmente **sólidos cristalinos duros** sob condições normais de temperatura e pressão ($25\,^\circ\text{C}$ e $1\,\text{atm}$).
2. **Elevados Pontos de Fusão e Ebulição:** A quebra do retículo cristalino exige o fornecimento de quantidades monumentais de energia térmica para vencer a atração de Coulomb entre os milhões de íons vizinhos (a maioria funde acima de $500\,^\circ\text{C} - 1.000\,^\circ\text{C}$).
3. **Quebradiços e Dureza com Clivagem:** Embora rígidos e resistentes ao risco, os cristais iônicos são mecanicamente **frágeis e quebradiços**. Se um impacto mecânico for aplicado sobre um cristal de $\text{NaCl}$, planos adjacentes de íons deslizam uns sobre os outros. Esse deslocamento faz com que íons de mesma carga fiquem frente a frente ($\text{Na}^+$ contra $\text{Na}^+$ e $\text{Cl}^-$ contra $\text{Cl}^-$); a repulsão eletrostática violenta fragmenta o cristal instantaneamente ao longo de superfícies perfeitamente planas (**clivagem cristalina**).
4. **Condutividade Elétrica Seletiva:**
   - *No Estado Sólido:* **Não conduzem corrente elétrica**, pois os íons encontram-se travados e fixos em posições rígidas no retículo, sem portadores livres de carga móveis.
   - *No Estado Fundido (Líquido) ou Dissolvidos em Água (Solução Aquosa):* **Conduzem eletricidade com altíssima eficiência**, pois a fusão térmica ou a solvatação pela água desmantela o retículo, liberando cátions e ânions móveis capazes de migrar em direção aos polos elétricos externos (eletrólitos fortes).

---

## Exemplos (Na Prática)

### Exemplo 1: Representação Completa de Lewis da Formação do Cloreto de Cálcio
Represente através das estruturas eletrônicas de pontos de Lewis a transferência de elétrons e a formação do composto iônico entre o metal cálcio ($_{20}\text{Ca}$) e o ametal cloro ($_{17}\text{Cl}$).

**Resolução Passo a Passo:**
1. **Distribuição Eletrônica:**
   - Cálcio ($Z = 20$): $1s^2\,2s^2\,2p^6\,3s^2\,3p^6\,\mathbf{4s^2}$ $\to$ possui **$2$ elétrons de valência** ($\text{Ca}\mathbf{:}$).
   - Cloro ($Z = 17$): $1s^2\,2s^2\,2p^6\,\mathbf{3s^2\,3p^5}$ $\to$ possui **$7$ elétrons de valência** ($\cdot\mathbf{\ddot{Cl}:}$).
2. **Transferência de Elétrons:**
   - O cálcio necessita perder seus $2$ elétrons da camada 4 para atingir o octeto na camada 3 ($3s^2\,3p^6$, configuração estável do gás nobre Argônio).
   - Cada átomo de cloro necessita receber exatamente $1$ elétron para completar seu octeto de $8$ elétrons de valência.
   - Logo, são necessários **dois átomos de cloro** para receber os dois elétrons transferidos por um único átomo de cálcio.
3. **Equação de Lewis e Fórmula Unitária:**
   $$\text{Ca}\mathbf{:} + 2\,\cdot\mathbf{\ddot{Cl}:} \to \mathbf{Ca^{2+}} + 2\,\mathbf{[:\ddot{Cl}:]^-} \implies \mathbf{CaCl_2}$$

---

### Exemplo 2: Por que a Solução de Sal Conduz Eletricidade e o Sal Sólido Não?
Um experimento de condutividade elétrica utiliza uma lâmpada ligada a dois fios de cobre.
1. Quando os fios são inseridos em um pote contendo cristais de cloreto de sódio seco ($\text{NaCl}_{(s)}$), a lâmpada permanece completamente apagada.
2. Quando se dissolve o sal em água destilada líquida ou quando o sal é fundido com um maçarico a mais de $801\,^\circ\text{C}$, a lâmpada acende com brilho intenso.
Explique a causa dessa discrepância.

**Resolução Físico-Química:**
- Para que haja condução macroscópica de corrente elétrica através de um meio material, é imperativo que existam **portadores de carga elétrica dotados de mobilidade física livre** (elétrons livres ou íons móveis).
- No sal sólido, os cátions $\text{Na}^+$ e os ânions $\text{Cl}^-$ estão firmemente aprisionados por energias reticulares colossais em nós fixos do cristal tridimensional. Sem mobilidade translacional, nenhuma carga pode se deslocar sob a ação da diferença de potencial aplicada; a corrente elétrica é nula e a lâmpada permanece apagada.
- Ao fundir o sólido ou dissolvê-lo em água (dissociação iônica):
  $$\text{NaCl}_{(s)} \xrightarrow{\text{H}_2\text{O}} \text{Na}^+_{(aq)} + \text{Cl}^-_{(aq)}$$
  As moléculas polares de água quebram a rede cristalina por solvatação, deixando os íons perfeitamente livres para se deslocarem no líquido (os cátions $\text{Na}^+$ migram em direção ao cátodo negativo e os ânions $\text{Cl}^-$ migram para o ânodo positivo), fechando o circuito elétrico e acendendo a lâmpada.

---

## Erros Comuns

| Padrão de Erro | Explicação Conceitual | Raciocínio Corretivo |
|---|---|---|
| Falar em "molécula de $\text{NaCl}$". | O estudante transfere o vocabulário das substâncias covalentes para compostos iônicos. | Compostos iônicos **não formam moléculas discretas**. Formam retículos cristalinos tridimensionais gigantescos e infinitos. A fórmula $\text{NaCl}$ é apenas uma proporção mínima estequiométrica (fórmula unitária). |
| Achar que o sal de cozinha conduz eletricidade no estado sólido. | O aluno sabe que o sal "tem a ver com eletricidade" e deduz que o sólido emite corrente. | Sólidos iônicos são **isolantes elétricos perfeitos**, pois seus íons estão rigidamente travados no retículo. A condução só surge após **fusão** ou **dissolução em água**. |
| Achar que metais conduzem eletricidade por íons móveis. | O estudante confunde condutores iônicos com condutores eletrônicos. | Metais conduzem corrente elétrica por fluxo de **elétrons livres deslocalizados** (mar de elétrons); compostos iônicos líquidos/dissolvidos conduzem por migração de **íons materiais inteiros**. |
| Supor que a quebra de uma ligação química libera energia. | Confusão com a expressão biológica leiga "quebra de ATP gera energia". | A quebra de qualquer ligação química na física é invariavelmente **endotérmica** (absorve energia). A liberação de energia no metabolismo ocorre porque a formação das *novas ligações* nos produtos libera mais energia do que a energia gasta para quebrar as anteriores. |

---

## Conexões Interdisciplinares

- **Física do Estado Sólido e Mineralogia:** A determinação da geometria de redes cristalinas iônicas cúbicas de face centrada (CFC) e de corpo centrado (CCC) foi viabilizada pelo método de Difração de Raios X desenvolvido por William Henry Bragg e William Lawrence Bragg (Lei de Bragg: $n\lambda = 2d\sin\theta$).
- **Fisiologia e Farmacologia:** O soro de reidratação oral e os eletrólitos isotônicos de atletas apoiam-se na reposição balanceada de íons dissociados $\text{Na}^+, \text{K}^+, \text{Cl}^-$ para restabelecer o equilíbrio osmótico e o potencial elétrico transmembrana.
- **Geologia Sedimentar:** As gigantescas bacias de evaporitos marinhas depositadas no fundo oceânico (como o sal-gema do pré-sal brasileiro) formaram-se pela evaporação lenta da água do mar ao longo de eras geológicas, precipitando gipsita $(\text{CaSO}_4\cdot 2\text{H}_2\text{O})$ e halita $(\text{NaCl})$.
- **Ciência dos Materiais e Cerâmicas Avançadas:** Compostos iônicos refratários de alta energia de rede, como a zircônia $(\text{ZrO}_2)$ e a alumina $(\text{Al}_2\text{O}_3)$, são empregados em escudos térmicos de espaçonaves e próteses ortopédicas de alta durabilidade mecânica.

---

## Resumo para Revisão

- **Princípio Energético:** Átomos ligam-se para atingir um mínimo de energia potencial e adquirir estabilidade eletrônica.
- **Regra do Octeto:** Tendência dos átomos representativos de adquirir $8$ elétrons na camada de valência (ou $2$ no dupleto), assemelhando-se aos gases nobres.
- **Ligação Iônica:** Estabelece-se por transferência completa de elétrons de um metal (eletropositivo) para um ametal (eletronegativo), seguida de atração eletrostática culombiana mútua.
- **Retículo Cristalino:** Arranjo tridimensional ordenado infinito de cátions e ânions coordenados; compostos iônicos não formam moléculas isoladas.
- **Energia Reticular:** Mede a força da rede cristalina, aumentando com o produto das cargas e com a diminuição dos raios iônicos.
- **Propriedades Macroscópicas:** Sólidos cristalinos duros, quebradiços com clivagem, com elevados pontos de fusão e ebulição. Isolantes no estado sólido; excelentes condutores quando fundidos ou em solução aquosa.
- Próximo tópico recomendado na sequência curricular: [Ligação Covalente e Exceções à Regra do Octeto](qui1-c08-obj2-ligacao-covalente-excecoes-octeto.md).

---

## Referências

- ATKINS, Peter; JONES, Loretta. *Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente*. 7. ed. Porto Alegre: Bookman, 2018.
- BRADY, James E.; HUMISTON, Gerard E. *Química Geral (Volume 1)*. 2. ed. Rio de Janeiro: LTC, 1986.
- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*. Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.
- BROWN, Theodore L.; LEMAY, H. Eugene; BURSTEN, Bruce E.; MURPHY, Catherine J.; WOODWARD, Patrick M.; STOLTZFUS, Matthew W. *Química: A Ciência Central*. 13. ed. São Paulo: Pearson Education do Brasil, 2016.
- FELTRE, Ricardo. *Química: Química Geral (Volume 1)*. 6. ed. São Paulo: Moderna, 2004.

---
> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`qui1-c08-obj1-teoria-octeto-ligacao-ionica-exercicios.md`) utilizando a skill **Exercise Creator**.
"""

C08_OBJ2 = r"""---
série: "1ª Série"
disciplina: "Química"
unidade_temática: "Ligações Químicas Interatômicas"
objeto_de_conhecimento: "Ligação Covalente e Exceções à Regra do Octeto"
habilidades: "EM13CNT101, EM13CNT302, EM13CNT307"
pré-requisitos: "Estabilidade Eletrônica e Ligação Iônica (qui1-c08-obj1-teoria-octeto-ligacao-ionica.md)"
nível_dificuldade: "Intermediário"
tempo_estimado_de_leitura: "30 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Ligação Covalente", "Compartilhamento de Elétrons", "Fórmula de Lewis", "Ligação Sigma e Pi", "Ligação Dativa", "Carga Formal", "Octeto Expandido", "Octeto Incompleto"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); FELTRE, Ricardo. Química: Química Geral. Moderna, 2004; ATKINS, Peter; JONES, Loretta. Princípios de Química. Bookman, 2018; BROWN, Theodore L. et al. Química: A Ciência Central. Pearson, 2016; RUSSELL, John B. Química Geral. McGraw-Hill, 1994."
---

# Ligação Covalente e Exceções à Regra do Octeto

## Conceitos

### 1. A Natureza da Ligação Covalente (Molecular ou Homopolar)
Quando dois átomos que participam de uma ligação química possuem **eletronegatividades semelhantes e elevadas** (como ocorre entre dois ametais, ou entre um ametal e o hidrogênio), nenhum deles é capaz de arrancar unilateralmente os elétrons do outro para formar íons isolados estáveis. Diante dessa impossibilidade termodinâmica de transferência integral, a estabilização eletrônica é alcançada mediante o **compartilhamento de pares de elétrons** (Atkins; Jones, 2018, p. 58).

A ligação covalente consiste na interpenetração e sobreposição espacial parcial de orbitais atômicos incompletos pertencentes a dois átomos distintos. O par eletrônico compartilhado passa a pertencer simultaneamente à camada de valência de ambos os átomos envolvidos, sendo atraído eletrostaticamente por ambos os núcleos positivos, o que reduz a energia potencial do sistema e sela a união química (Feltre, 2004, p. 110).

Ao contrário dos compostos iônicos, que formam retículos cristalinos contínuos infinitos, a união covalente entre números discretos e finitos de átomos origina entidades individuais autônomas perfeitamente delimitadas denominadas **Moléculas**.

---

### 2. Classificação das Ligações Covalentes e Simetria Orbital

#### A) Ligações Simples, Duplas e Triplas
Conforme o número de pares eletrônicos compartilhados entre os dois núcleos atômicos:
1. **Ligação Simples:** Compartilhamento de **$1$ único par de elétrons** (representado na fórmula estrutural plana por um traço simples: $-$). Exemplo: a molécula de gás hidrogênio ($\text{H}-\text{H}$) ou de gás cloro ($\text{Cl}-\text{Cl}$).
2. **Ligação Dupla:** Compartilhamento de **$2$ pares de elétrons** (representado por dois traços paralelos: $=$). Exemplo: a molécula de gás oxigênio ($\text{O}=\text{O}$) e de dióxido de carbono ($\text{O}=\text{C}=\text{O}$).
3. **Ligação Tripla:** Compartilhamento de **$3$ pares de elétrons** (representado por três traços paralelos: $\equiv$). Exemplo: a molécula de gás nitrogênio ($\text{N}\equiv\text{N}$) e do gás acetileno ($\text{H}-\text{C}\equiv\text{C}-\text{H}$).

#### B) Simetria das Ligações: Orbitais Sigma ($\sigma$) e Pi ($\pi$)
Sob a ótica da Teoria da Ligação de Valência (TLV):
- **Ligação Sigma ($\sigma$):** Ocorre pela **sobreposição frontal (coaxial)** direta de orbitais atômicos ao longo do próprio eixo internuclear imaginário. Apresenta simetria cilíndrica e altíssima densidade eletrônica entre os núcleos, conferindo grande estabilidade e elevada energia de dissociação. Permite rotação livre em torno do eixo.
- **Ligação Pi ($\pi$):** Ocorre pela **sobreposição lateral (paralela)** de orbitais atômicos $p$ que se encontram orientados perpendicularmente ao eixo internuclear. A densidade eletrônica distribui-se em duas regiões espaciais situadas acima e abaixo do plano internuclear. Por possuir menor sobreposição efetiva, a ligação $\pi$ é intrinsecamente mais fraca e reativa que a ligação $\sigma$, e impede a rotação livre (rigidez conformacional).
- *Regra Geral de Contagem em Ligações Múltiplas:*
  - Toda ligação simples é obrigatoriamente: **$1\,\sigma$**.
  - Toda ligação dupla é composta por: **$1\,\sigma + 1\,\pi$**.
  - Toda ligação tripla é composta por: **$1\,\sigma + 2\,\pi$**.

---

### 3. Fórmulas de Representação e Ligação Covalente Coordenada (Dativa)

#### A) As Três Notações Clássicas
1. **Fórmula Eletrônica de Lewis:** Representa todos os elétrons da camada de valência (tanto os pares ligantes compartilhados quanto os pares isolados não-ligantes) através de pontos ($\cdot$) ou pequenas cruzes ao redor do símbolo químico do elemento.
2. **Fórmula Estrutural Plana de Couper:** Substitui cada par eletrônico compartilhado por um traço contínuo que conecta os átomos, mantendo ou omitindo os pares de elétrons isolados não-ligantes.
3. **Fórmula Molecular:** Indica unicamente o símbolo dos elementos químicos constituintes e o número inteiro exato de átomos de cada espécie que formam a molécula isolada (ex: $\text{H}_2\text{O}, \text{CH}_4, \text{H}_2\text{SO}_4$).

#### B) Ligação Covalente Coordenada (Dativa)
Historicamente designada como "ligação dativa", ocorre quando **o par de elétrons compartilhado na ligação provém integralmente de apenas um dos átomos ligantes**, em vez de um elétron cedido por cada participante.
- Para que ocorra, o átomo doador deve possuir ao menos um par de elétrons isolado (não-ligante) em sua valência após já ter atingido o octeto estável, e o átomo receptor deve possuir um orbital de valência totalmente vazio capaz de acomodar esse par.
- *Nota Epistemológica Moderna da IUPAC:* A mecânica quântica demonstrou que, uma vez estabelecida a ligação coordenada, ela é física e quimicamente **absolutamente indistinguível** de uma ligação covalente simples comum. Por essa razão, a notação antiga de setas direcionadas ($\to$) foi formalmente descontinuada na literatura acadêmica internacional contemporânea, sendo representada por um traço simples acompanhado da verificação da **Carga Formal**.

---

### 4. O Cálculo da Carga Formal
A **Carga Formal** ($\text{CF}$) é uma ferramenta contábil de alocação de cargas elétricas que permite discriminar a estrutura de Lewis termodinamicamente mais estável e provável entre várias estruturas de ressonância possíveis para uma mesma molécula ou íon poliatômico:
$$\text{CF} = V - N - \frac{B}{2}$$
Onde:
- $V$ = número de elétrons de valência do átomo livre isolado na Tabela Periódica.
- $N$ = número total de elétrons não-ligantes (pares isolados) atribuídos exclusivamente ao átomo.
- $B$ = número total de elétrons compartilhados em ligações químicas que envolvem esse átomo ($B/2$ equivale ao número de traços de ligação ligados ao átomo).

*Critérios de Estabilidade de Lewis via Carga Formal:*
1. A estrutura mais plausível é aquela na qual as cargas formais de todos os átomos individuais são o mais próximo possível de zero ($\text{CF} = 0$).
2. Caso existam cargas formais inevitáveis, as cargas negativas devem residir preferencialmente nos átomos de **maior eletronegatividade**.
3. A soma das cargas formais de todos os átomos deve ser rigorosamente igual a zero para uma molécula neutra, ou igual à carga líquida total do íon poliatômico.

---

### 5. Exceções à Regra do Octeto
Embora a Teoria do Octeto explique com êxito a química de centenas de compostos formados pelos elementos do 2º período (especialmente Carbono, Nitrogênio, Oxigênio e Flúor), ela não constitui uma lei universal da física quântica. Existem três categorias clássicas de transgressão e exceção ao octeto:

#### A) Octeto Incompleto (Subocteto ou Deficiência Eletrônica)
Certos elementos atingem máxima estabilidade química coordenando-se com **menos de 8 elétrons** em sua camada de valência:
- **Hidrogênio ($\text{H}$):** Estabiliza-se com apenas **$2$ elétrons** (dupleto do gás nobre hélio). O mesmo aplica-se ao Hélio ($\text{He}$), ao íon Lítio ($\text{Li}^+$) e ao Berílio em certos compostos.
- **Berílio ($\text{Be}$):** Nos haletos gasosos como o dicloreto de berílio ($\text{BeCl}_2$), o átomo central de berílio estabiliza-se compartilhando apenas dois pares eletrônicos, perfazendo um octeto incompleto com **$4$ elétrons de valência** ($\text{Cl}-\text{Be}-\text{Cl}$).
- **Boro ($\text{B}$) e Alumínio ($\text{Al}$):** Elementos do Grupo 13 que possuem $3$ elétrons de valência. Em compostos como o trifluoreto de boro ($\text{BF}_3$) ou tricloreto de alumínio ($\text{AlCl}_3$), o boro estabiliza-se com apenas três ligações covalentes simples, totalizando **$6$ elétrons na camada de valência**. Como consequência, essas espécies comportam-se como vigorosos ácidos de Lewis (receptores de pares de elétrons).

#### B) Octeto Expandido (Hipervalência)
Elementos pertencentes ao **3º período da Tabela Periódica em diante** (como Fósforo, Enxofre, Cloro, Selênio, Bromo, Iodo e gases nobres pesados como o Xenônio) possuem, além dos subníveis $s$ e $p$, o subnível **$d$ vazio** energeticamente acessível na mesma camada quântica ($n \ge 3$). Essa flexibilidade orbital permite acomodar mais de $8$ elétrons na camada de valência:
- **Pentacloreto de Fósforo ($\text{PCl}_5$):** O fósforo central ($Z = 15$) compartilha cinco pares de elétrons com cinco cloros, expandindo sua valência para **$10$ elétrons**.
- **Hexafluoreto de Enxofre ($\text{SF}_6$):** O enxofre central ($Z = 16$) estabelece seis ligações covalentes com seis átomos de flúor, totalizando **$12$ elétrons de valência** em uma geometria octaédrica estável.
- **Tetrafluoreto de Xenônio ($\text{XeF}_4$):** O gás nobre xenônio quebra sua inércia ligando-se a quatro flúores e preservando dois pares isolados não-ligantes, expandindo a camada para **$12$ elétrons**.

#### C) Moléculas com Número Ímpar de Elétrons (Radicais Livres)
Espécies químicas que possuem um número ímpar total de elétrons de valência, tornando matematicamente impossível emparelhar todos os elétrons em dupletos ou octetos completos.
- Exemplos marcantes: **Monóxido de Nitrogênio ($\text{NO}$)**, com $5 (\text{de N}) + 6 (\text{de O}) = 11$ elétrons de valência, e **Dióxido de Nitrogênio ($\text{NO}_2$ gasoso castanho)**, com $5 + 2 \times 6 = 17$ elétrons. O átomo de nitrogênio retém um elétron desemparelhado solitário ($\cdot\text{NO}_2$), o que confere a essas espécies altíssima reatividade química, paramagnetismo e tendência espontânea a dimerizar formando tetraóxido de dinitrogênio incolor ($\text{N}_2\text{O}_4$).

---

## Exemplos (Na Prática)

### Exemplo 1: Contagem Rigorosa de Ligações Sigma e Pi no Ácido Fosfórico
Analise a fórmula estrutural plana do ácido fosfórico $(\text{H}_3\text{PO}_4)$ representada na sua conformação com octeto expandido mais estável (com uma dupla ligação $\text{P}=\text{O}$ e três ligações simples $\text{P}-\text{O}-\text{H}$):
1. Determine o número total de ligações $\sigma$ (sigma).
2. Determine o número total de ligações $\pi$ (pi).
3. Determine o número total de pares de elétrons isolados não-ligantes.

**Resolução Passo a Passo:**
1. **Mapeamento das Ligações Químicas:**
   - Entre o fósforo central e os três oxigênios dos grupos hidroxila: temos $3$ ligações simples $\text{P}-\text{O}$, correspondendo a **$3$ ligações $\sigma$**.
   - Em cada grupo hidroxila, temos a ligação $\text{O}-\text{H}$: total de $3$ ligações simples $\text{O}-\text{H}$, correspondendo a **$3$ ligações $\sigma$**.
   - Entre o fósforo central e o oxigênio apical: temos $1$ dupla ligação $\text{P}=\text{O}$, que é composta por **$1$ ligação $\sigma$ e $1$ ligação $\pi$**.
2. **Somatório de Ligações:**
   - Total de ligações sigma: $3 + 3 + 1 = \mathbf{7\text{ ligações }\sigma}$.
   - Total de ligações pi: $\mathbf{1\text{ ligação }\pi}$.
3. **Pares Não-Ligantes:**
   - O átomo de fósforo central utilizou todos os seus $5$ elétrons de valência (sem pares isolados).
   - O oxigênio apical ($\text{P}=\text{O}$) possui $2$ pares isolados ($4$ elétrons).
   - Cada um dos três oxigênios de hidroxila ($\text{P}-\text{O}-\text{H}$) possui $2$ pares isolados ($2 \times 3 = 6$ pares).
   - Total de pares isolados na molécula: $2 + 6 = \mathbf{8\text{ pares isolados (16 elétrons não-ligantes)}}$.

---

### Exemplo 2: Determinação da Carga Formal no Íon Tiocianato ($\text{SCN}^-$)
Calcule a carga formal de cada átomo na estrutura de Lewis $[\mathbf{:\ddot{S}-C\equiv N:}]^-$ para o íon tiocianato e verifique se a carga total é consistente com o ânion. Dados de valência: $\text{S} = 6$, $\text{C} = 4$, $\text{N} = 5$.

**Resolução:**
- **Átomo de Enxofre ($\text{S}$):**
  - Possui $3$ pares isolados ($N = 6$) e $1$ ligação simples ($B = 2$).
  - $\text{CF}(\text{S}) = 6 - 6 - \frac{2}{2} = -1$.
- **Átomo de Carbono ($\text{C}$):**
  - Não possui pares isolados ($N = 0$). Faz $1$ ligação simples com o enxofre e $1$ tripla com o nitrogênio ($B = 8$).
  - $\text{CF}(\text{C}) = 4 - 0 - \frac{8}{2} = 0$.
- **Átomo de Nitrogênio ($\text{N}$):**
  - Possui $1$ par isolado ($N = 2$) e $1$ ligação tripla ($B = 6$).
  - $\text{CF}(\text{N}) = 5 - 2 - \frac{6}{2} = 0$.
- **Conclusão:** A soma das cargas formais é $(-1) + 0 + 0 = -1$, exatamente idêntica à carga do ânion $[\text{SCN}]^-$. A carga negativa reside no enxofre, conferindo coerência à distribuição de Lewis.

---

## Erros Comuns

| Padrão de Erro | Explicação Conceitual | Raciocínio Corretivo |
|---|---|---|
| Achar que o Nitrogênio ou o Oxigênio podem sofrer octeto expandido. | O estudante vê o enxofre com 12 elétrons e tenta fazer o mesmo com o oxigênio ou nitrogênio. | Elementos do **2º período** ($\text{C}, \text{N}, \text{O}, \text{F}$) possuem apenas orbitais $2s$ e $2p$ na camada de valência ($n=2$ não possui subnível $d$). Seu limite físico quântico intransponível é de no máximo **$8$ elétrons**. O octeto expandido só é possível a partir do **3º período**. |
| Contar uma ligação dupla como duas ligações sigma. | O estudante confunde ligações múltiplas com ligações simples repetidas. | Qualquer ligação entre dois átomos, por mais que seja dupla ou tripla, possui **apenas uma única ligação frontal sigma ($\sigma$)**. As demais conexões são obrigatoriamente ligações laterais pi ($\pi$). |
| Tratar a ligação coordenada dativa como uma ligação mais fraca que a covalente comum. | Supõe-se que, por vir de um único átomo, ela é instável e se rompe facilmente. | Após estabelecida, os elétrons sofrem deslocalização e atração idêntica por ambos os núcleos. A ligação coordenada possui a **mesmíssima força, energia e comprimento** de uma ligação covalente comum. |
| Imaginar que substâncias moleculares covalentes possuem pontos de fusão tão altos quanto compostos iônicos. | Confunde-se a força da ligação intramolecular com as fracas forças intermoleculares. | Para fundir água ou gelo seco, **não se quebram as fortes ligações covalentes** dentro das moléculas; apenas vencem-se as fracas forças intermoleculares que as mantêm agregadas, explicando por que compostos moleculares fundem a baixas temperaturas. |

---

## Conexões Interdisciplinares

- **Bioquímica e Radicais Livres:** O estresse oxidativo celular e o envelhecimento precoce decorrem da reatividade destrutiva de espécies reativas de oxigênio e radicais livres como o ânion superóxido ($\text{O}_2^{\bullet-}$) e o radical hidroxila ($\text{OH}^\bullet$), que possuem elétrons desemparelhados e atacam o DNA celular.
- **Farmacologia do Óxido Nítrico:** A descoberta de que o radical livre gasoso monóxido de nitrogênio ($\text{NO}$) atua como neurotransmissor e potente agente vasodilatador cardiovascular rendeu o Prêmio Nobel de Medicina em 1998 e viabilizou o desenvolvimento de terapias para hipertensão arterial.
- **Ciência dos Materiais e Polímeros:** O processo de polimerização que transforma o etileno gasoso $(\text{CH}_2=\text{CH}_2)$ no plástico polietileno utilizado em sacolas e embalagens apoia-se no rompimento homolítico da frágil ligação $\pi$ sob a ação de iniciadores radicalares.
- **Química Atmosférica:** O gás hexafluoreto de enxofre ($\text{SF}_6$, clássico octeto expandido) é um isolante elétrico de altíssima rigidez dielétrica utilizado em subestações de alta tensão, mas constitui o mais potente gás de efeito estufa conhecido, com potencial de aquecimento global $23.500$ vezes superior ao do $\text{CO}_2$.

---

## Resumo para Revisão

- **Ligação Covalente:** Compartilhamento de pares de elétrons entre ametais com eletronegatividades similares para atingir estabilidade de energia potencial mínima.
- **Tipos de Ligações:**
  - *Simples:* $1\,\sigma$.
  - *Dupla:* $1\,\sigma + 1\,\pi$.
  - *Tripla:* $1\,\sigma + 2\,\pi$.
- **Simetria Orbital:** Ligação $\sigma$ é frontal e permite rotação; ligação $\pi$ é lateral, mais fraca e rígida.
- **Ligação Coordenada (Dativa):** O par compartilhado é fornecido integralmente por um único átomo com pares isolados, sendo quimicamente indistinguível da ligação covalente simples comum.
- **Carga Formal:** $\text{CF} = V - N - (B/2)$. Avalia a estabilidade relativa de fórmulas de Lewis.
- **Exceções ao Octeto:**
  - *Incompleto:* $\text{H}$ ($2\,e^-$), $\text{Be}$ ($4\,e^-$), $\text{B}$ e $\text{Al}$ ($6\,e^-$).
  - *Expandido:* Elementos do 3º período em diante com orbitais $d$ vazios ($\text{PCl}_5$ com $10\,e^-$, $\text{SF}_6$ com $12\,e^-$).
  - *Radicais Livres:* Número ímpar total de elétrons ($\text{NO}, \text{NO}_2$).
- Próximo tópico recomendado na sequência curricular: [Ligação Metálica, Propriedades dos Metais e Ligas](qui1-c08-obj3-ligacao-metalica-propriedades-metais.md).

---

## Referências

- ATKINS, Peter; JONES, Loretta. *Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente*. 7. ed. Porto Alegre: Bookman, 2018.
- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*. Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.
- BROWN, Theodore L.; LEMAY, H. Eugene; BURSTEN, Bruce E.; MURPHY, Catherine J.; WOODWARD, Patrick M.; STOLTZFUS, Matthew W. *Química: A Ciência Central*. 13. ed. São Paulo: Pearson Education do Brasil, 2016.
- FELTRE, Ricardo. *Química: Química Geral (Volume 1)*. 6. ed. São Paulo: Moderna, 2004.
- RUSSELL, John B. *Química Geral (Volume 1)*. 2. ed. São Paulo: Makron Books, 1994.

---
> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`qui1-c08-obj2-ligacao-covalente-excecoes-octeto-exercicios.md`) utilizando a skill **Exercise Creator**.
"""

C08_OBJ3 = r"""---
série: "1ª Série"
disciplina: "Química"
unidade_temática: "Ligações Químicas Interatômicas"
objeto_de_conhecimento: "Ligação Metálica, Propriedades dos Metais e Ligas"
habilidades: "EM13CNT307, EM13CNT309"
pré-requisitos: "Ligação Covalente e Exceções à Regra do Octeto (qui1-c08-obj2-ligacao-covalente-excecoes-octeto.md)"
nível_dificuldade: "Básico"
tempo_estimado_de_leitura: "30 minutos"
status_de_revisao: "Produzido"
palavras_chave: ["Ligação Metálica", "Mar de Elétrons Livres", "Nuvem Eletrônica Deslocalizada", "Condutividade Térmica e Elétrica", "Maleabilidade", "Ductilidade", "Ligas Metálicas", "Aço Carbono", "Bronze", "Latão"]
fonte_bibliografica: "Base Nacional Comum Curricular (BNCC 2018); FELTRE, Ricardo. Química: Química Geral. Moderna, 2004; ATKINS, Peter; JONES, Loretta. Princípios de Química. Bookman, 2018; BROWN, Theodore L. et al. Química: A Ciência Central. Pearson, 2016; SHACKELFORD, James F. Ciência dos Materiais. Pearson, 2008."
---

# Ligação Metálica, Propriedades dos Metais e Ligas

## Conceitos

### 1. A Natureza Singular do Estado Metálico
Dos 118 elementos químicos conhecidos na Tabela Periódica contemporânea, mais de $80\%$ são rigorosamente classificados como **Metais**. Os átomos metálicos situam-se preferencialmente no lado esquerdo e no centro da tabela periódica (blocos $s, d, f$ e parte inferior do bloco $p$), caracterizando-se por possuírem baixas energias de ionização, baixa eletronegatividade, raios atômicos relativamente grandes e poucos elétrons na camada de valência (geralmente $1, 2$ ou $3$ elétrons) (Atkins; Jones, 2018, p. 64).

Quando bilhões de átomos metálicos idênticos se reúnem para constituir um bloco sólido macroscópico, eles não podem estabelecer ligações iônicas (pois nenhum deles possui afinidade eletrônica suficiente para receber elétrons e formar ânions estáveis) e nem ligações covalentes localizadas convencionais (pois não possuem elétrons suficientes para preencher os octetos de todos os vizinhos por pares compartilhados discretos). A coesão do retículo é mantida por uma modalidade exclusiva de interação: a **Ligação Metálica**.

---

### 2. O Modelo do Mar de Elétrons Livres (Nuvem Eletrônica Deslocalizada)
O modelo clássico mais intuitivo e poderoso para descrever a ligação metálica foi formulado pelo físico alemão Paul Drude e refinado por Hendrik Lorentz no início do século XX, sendo consagrado didaticamente como o **Modelo do Mar de Elétrons** ou da **Nuvem Eletrônica** (Feltre, 2004, p. 118):

1. **Desprendimento dos Elétrons de Valência:** Em decorrência da reduzida atração nuclear sobre as camadas periféricas, os átomos metálicos cedem seus elétrons de valência com extraordinária facilidade.
2. **Formação de Cátions Fixos e Elétrons Deslocalizados:** Os núcleos atômicos, juntamente com suas camadas eletrônicas internas preenchidas, organizam-se em arranjos geométricos cristalinos tridimensionais perfeitamente ordenados e regulares, constituindo uma rede de **cátions metálicos fixos**.
3. **O Mar de Elétrons Móveis:** Os elétrons de valência desprendidos não pertencem mais a nenhum átomo individual específico; eles adquirem **deslocalização quântica completa**, movendo-se com liberdade caótica contínua em todas as direções através dos interstícios da rede cristalina, como um gás de elétrons ou um "mar" fluido que envolve e banha todos os cátions positivos.
4. **Coesão Eletrostática Global:** A forte atração eletrostática multidirecional e não localizada que se estabelece entre o mar de elétrons negativos deslocalizados e a totalidade dos cátions metálicos positivos atua como uma "cola eletrostática perfeita", mantendo o retículo cristalino coeso, estável e compacto.

---

### 3. As Propriedades Macroscópicas Exclusivas dos Metais
A presença contínua de uma nuvem densa de elétrons livres e deslocalizados permeando a rede cristalina explica diretamente todas as propriedades tecnológicas fundamentais das substâncias metálicas:

#### A) Condutividade Elétrica Excepcional
Ao aplicar uma diferença de potencial elétrico ($\Delta V$ ou voltagem) nas extremidades de uma barra metálica, o movimento caótico e desordenado do mar de elétrons livres converte-se instantaneamente em um **movimento ordenado de deriva unidirecional** em direção ao polo positivo (ânodo). Como não há necessidade de rompimento de ligações químicas localizadas, os metais oferecem baixíssima resistência ao transporte de corrente elétrica, sendo os melhores condutores eletrônicos da natureza (destaque para a prata, cobre, ouro e alumínio).

#### B) Elevada Condutividade Térmica
Ao aquecer a extremidade de uma barra metálica, a energia térmica absorvida excita violentamente a agitação cinética dos elétrons livres naquela região. Como esses elétrons possuem velocidade de translação altíssima e movem-se desimpedidos por todo o retículo, eles colidem com elétrons e cátions mais frios ao longo da barra, transferindo calor por condução com velocidade centenas de vezes superior à de sólidos covalentes ou iônicos.

#### C) Brilho Metálico Característico e Opacidade
A luz visível incidente sobre a superfície polida de um metal não consegue penetrar no sólido porque o mar superficial de elétrons livres oscila em ressonância com a frequência da onda eletromagnética incidente, absorvendo a radiação luminosa e **refletindo-a instantaneamente em todas as direções**. Isso confere aos metais seu clássico brilho prateado ou amarelado (no caso do ouro e do cobre, devido a transições eletrônicas relativísticas de orbitais $d$).

#### D) Maleabilidade e Ductilidade
Diferentemente dos sólidos iônicos (que se fragmentam violentamente por repulsão eletrostática quando deformados), os metais são extraordinariamente plásticos:
- **Maleabilidade:** Capacidade mecânica de serem martelados, prensados ou laminados em **folhas ultrafinas** sem quebrar (o ouro pode ser reduzido a lâminas com espessura de apenas $0,0001\,\text{mm}$).
- **Ductilidade:** Capacidade de serem deformados plasticamente por tração através de fieiras, sendo transformados em **fios longos e delgados** (como os filamentos de tungstênio em lâmpadas ou os cabos de cobre da rede elétrica).
- *Explicação Submicroscópica:* Como a atração eletrostática do mar de elétrons é **não direcional e omnidirecional**, quando um esforço mecânico externo faz um plano de cátions deslizar sobre o plano adjacente, o mar fluido de elétrons flui instantaneamente acompanhando a deformação, acomodando a nova posição dos núcleos sem que ocorra repulsão catastrófica entre cátions vizinhos.

#### E) Elevados Pontos de Fusão e Ebulição
A ligação metálica é intrinsecamente forte. Com exceção do mercúrio ($\text{Hg}$, único metal líquido a $25\,^\circ\text{C}$, com $\text{PF} = -38,8\,^\circ\text{C}$) e de metais alcalinos macios como césio e gálio, a maioria esmagadora dos metais funde a temperaturas elevadas (o ferro funde a $1.538\,^\circ\text{C}$ e o tungstênio metálico atinge o recorde de ponto de fusão a $3.422\,^\circ\text{C}$).

---

### 4. Ligas Metálicas: Engenharia de Materiais no Cotidiano
Metais puros raramente atendem com perfeição a todas as exigências mecânicas da engenharia civil, automobilística e aeroespacial. O ferro puro, por exemplo, é excessivamente macio e oxida-se rapidamente ao ar; o ouro puro ($24\text{ quilates}$) deforma-se com extrema facilidade em joias finas.

Para aprimorar drasticamente a dureza, a resistência à tração, a tenacidade mecânica e a resistência à corrosão, a metalurgia desenvolveu as **Ligas Metálicas**:
> *"Uma liga metálica é uma mistura homogênea ou heterogênea macroscópica de dois ou mais elementos químicos na qual pelo menos um dos componentes é obrigatoriamente um metal."*

As ligas dividem-se estruturalmente em:
1. **Ligas Substitucionais:** Átomos de um elemento soluto com raio atômico semelhante substituem diretamente cátions do metal solvente na rede cristalina (ex: latão e bronze).
2. **Ligas Intersticiais:** Átomos de elementos ametais muito pequenos (como carbono, boro ou nitrogênio) alojam-se nos interstícios vazios microscópicos entre os cátions metálicos maiores, travando os planos de deslizamento e aumentando brutalmente a dureza mecânica do material (ex: aço carbono).

---

### 5. As Principais Ligas Metálicas Comerciais

| Liga Metálica | Composição Percentual Típica | Principais Propriedades | Aplicações no Cotidiano e Indústria |
|---|---|---|---|
| **Aço Carbono** | $\approx 98,5\%\text{ a }99,5\%\,\text{Fe} + 0,5\%\text{ a }1,5\%\,\text{C}$ | Altíssima resistência à tração e dureza; tenacidade mecânica. | Vigas e vergalhões da construção civil, trilhos de trem, chassis automotivos. |
| **Aço Inoxidável** | $\approx 74\%\,\text{Fe} + 18\%\,\text{Cr} + 8\%\,\text{Ni} + 0,1\%\,\text{C}$ | Não enferruja (passivação pelo óxido de cromo); atóxico e durável. | Talheres, pias industriais, instrumentos cirúrgicos hospitalares, reatores químicos. |
| **Bronze** | $\approx 90\%\,\text{Cu} + 10\%\,\text{Sn}$ (Estanho) | Resistência à corrosão marinha, baixo atrito mecânico e sonoridade acústica. | Sinos de catedrais, estátuas monumentais, medalhas esportivas, engrenagens e hélices navais. |
| **Latão** | $\approx 65\%\text{ a }70\%\,\text{Cu} + 30\%\text{ a }35\%\,\text{Zn}$ (Zinco) | Maleabilidade extraordinária, acabamento dourado brilhante, acústica nobre. | Instrumentos musicais de sopro (trompetes, saxofones), torneiras, fechaduras, cartuchos de munição. |
| **Ouro 18 Quilates (Ouro 750)** | $75\%\,\text{Au} + 12,5\%\,\text{Ag} + 12,5\%\,\text{Cu}$ | Dureza mecânica sem perder o brilho nobre e a resistência à oxidação. | Confecção de anéis, alianças de casamento e joalheria nobre (o ouro $24\text{k}$ puro é impróprio por amassar fácil). |
| **Solda Comum** | $\approx 60\%\,\text{Sn} + 40\%\,\text{Pb}$ (Chumbo) | Baixíssimo ponto de fusão ($\approx 183\,^\circ\text{C}$), excelente adesão e condutividade. | Soldagem de placas de circuitos eletrônicos, chips e conexões elétricas de computadores. |
| **Amálgama Odontológico** | $\approx 50\%\,\text{Hg} + 30\%\,\text{Ag} + 15\%\,\text{Sn} + 5\%\,\text{Cu}$ | Pasta moldável que endurece rapidamente por cristalização; alta resistência mastigatória. | Restaurações dentárias históricas clássicas (toda liga que contém mercúrio líquido chama-se amálgama). |

---

## Exemplos (Na Prática)

### Exemplo 1: O Fenômeno de Passivação no Aço Inoxidável
O ferro metálico puro exposto ao ar úmido oxida-se continuamente até a degradação total de sua integridade estrutural através da ferrugem ($\text{Fe}_2\text{O}_3\cdot n\text{H}_2\text{O}$). Explique quimicamente por que a adição de $18\%$ de cromo na fabricação do aço inoxidável confere imunidade contra a corrosão.

**Mecanismo de Passivação Passo a Passo:**
- O elemento cromo ($\text{Cr}$) possui afinidade química termodinâmica pelo oxigênio atmosférico ligeiramente superior à do próprio ferro.
- Logo após o corte ou polimento de uma lâmina de aço inoxidável, os átomos de cromo expostos na superfície reagem instantaneamente com o oxigênio do ar:
  $$4\,\text{Cr}_{(s)} + 3\,\text{O}_{2(g)} \to 2\,\text{Cr}_2\text{O}_{3(s)}$$
- Forma-se sobre a superfície do metal uma película cerâmica ultrafina (com espessura de poucos nanômetros) de óxido de cromo III ($\text{Cr}_2\text{O}_3$).
- Essa película é **invisível, compacta, quimicamente inerte e perfeitamente impermeável** à água e ao oxigênio, blindando o ferro subjacente contra o contato atmosférico (fenômeno de **Passivação**). Caso a lâmina seja riscada com uma lixa, os novos átomos de cromo expostos reagem imediatamente com o ar, regenerando espontaneamente a camada protetora.

---

### Exemplo 2: Discriminação Macroscópica e Microscópica entre Três Tipos de Condutores
Um estudante analisa três barras de materiais puros em laboratório:
1. *Barra A:* Conduz eletricidade no estado sólido e fundido; é maleável e brilhante.
2. *Barra B:* É um sólido isolante que não conduz corrente, mas ao ser fundida a $800\,^\circ\text{C}$ conduz eletricidade com eficiência e quebra-se ao ser martelada.
3. *Barra C:* É um sólido isolante duro que não conduz eletricidade nem no estado sólido e nem fundido, fundindo acima de $3.000\,^\circ\text{C}$.
Identifique o tipo de ligação química predominante em cada barra.

**Resolução:**
- **Barra A:** Condução no estado sólido associada à maleabilidade e brilho é a assinatura universal da **Ligação Metálica** (condução por mar de elétrons livres). Exemplo: cobre metálico.
- **Barra B:** Isolante no estado sólido, condutora quando fundida e quebradiça com clivagem caracteriza a **Ligação Iônica** (condução por íons móveis liberados pela quebra da rede cristalina). Exemplo: cloreto de sódio.
- **Barra C:** Isolante em qualquer estado físico e com ponto de fusão astronômico corresponde a um **Sólido Covalente Reticular Macromolecular** (átomos unidos por ligações covalentes tridimensionais contínuas). Exemplo: diamante de carbono ou sílica pura ($\text{SiO}_2$).

---

## Erros Comuns

| Padrão de Erro | Explicação Conceitual | Raciocínio Corretivo |
|---|---|---|
| Acreditar que uma liga metálica é uma substância pura composta com fórmula fixa. | O estudante vê o aço e supõe que existe uma "molécula de aço" com estequiometria fixa. | Ligas metálicas são **misturas (soluções sólidas)** e não substâncias compostas; suas proporções percentuais em massa são variáveis e ajustáveis conforme a necessidade mecânica. |
| Supor que o ouro 18 quilates é menos valioso por ser falso. | Confunde-se o conceito de liga com falsificação de joalheria. | O ouro 24k puro é excessivamente macio e deforma-se sob leve pressão dos dedos. A adição de $25\%$ de cobre e prata no ouro 18k é mandatória para conferir dureza mecânica que preserve o formato das joias e cravação de pedras. |
| Achar que o mercúrio não é metal por ser líquido à temperatura ambiente. | O estudante associa obrigatoriamente a palavra metal ao estado sólido rígido. | O mercúrio ($\text{Hg}$) é um metal autêntico com condutividade elétrica elevada, brilho característico e ligação metálica; apenas seu ponto de fusão é excepcionalmente baixo ($-38,8\,^\circ\text{C}$) devido a efeitos relativísticos quânticos em seus elétrons $6s^2$. |
| Confundir maleabilidade com ductilidade. | O estudante usa os termos como sinônimos genéricos de flexibilidade. | **Maleabilidade** é a capacidade de conformação em **folhas e lâminas finas**; **Ductilidade** é a capacidade de estiramento em **fios e cabos finos**. |

---

## Conexões Interdisciplinares

- **Física Quântica e Teoria das Bandas:** O comportamento dos metais é rigorosamente descrito pela sobreposição contínua da **Banda de Valência** com a **Banda de Condução**, eliminando o intervalo proibido de energia (*bandgap*) e permitindo que elétrons saltem para estados de condução sob qualquer campo elétrico infinitesimal.
- **Arqueologia e História das Civilizações:** As grandes revoluções tecnológicas da humanidade são demarcadas pela metalurgia: a Idade do Cobre, a Idade do Bronze ($\approx 3.300\,\text{a.C.}$, que viabilizou arados e espadas resistentes) e a Idade do Ferro ($\approx 1.200\,\text{a.C.}$), culminando na Revolução Industrial movida pelo aço.
- **Engenharia Aeroespacial e Superligas:** Turbinas de caças militares e motores de foguetes operam em temperaturas superiores a $1.200\,^\circ\text{C}$ graças a superligas monocristalinas à base de níquel e titânio dopadas com cobalto, que mantêm a rigidez estrutural sob estresse de fluência térmica extrema.
- **Odontologia e Biocompatibilidade:** Implantes osteointegrados de raiz dentária utilizam titânio comercialmente puro grau 4 e ligas de titânio-alumínio-vanádio ($\text{Ti}-6\text{Al}-4\text{V}$), materiais que não sofrem rejeição pelo sistema imunológico humano e integram-se intimamente ao tecido ósseo maxilar.

---

## Resumo para Revisão

- **Características dos Átomos Metálicos:** Baixa energia de ionização, baixa eletronegatividade, facilidade de ceder elétrons periféricos.
- **Modelo do Mar de Elétrons:** Cátions metálicos fixos organizados em retículo cristalino geométrico ordenado, imersos em um mar fluido de elétrons de valência deslocalizados.
- **Propriedades Físicas dos Metais:**
  - *Condutores Elétricos e Térmicos:* Movimento desimpedido e instantâneo dos elétrons livres.
  - *Brilho Metálico:* Reflexão total da luz visível por ressonância eletrônica superficial.
  - *Maleabilidade:* Deformação plástica em folhas e lâminas finas.
  - *Ductilidade:* Deformação por estiramento em fios e cabos.
  - *Elevados Pontos de Fusão:* Forte coesão eletrostática omnidirecional na rede.
- **Ligas Metálicas:** Misturas sólidas homogêneas ou heterogêneas contendo metais:
  - *Aço Carbono:* Ferro + Carbono (alta resistência mecânica).
  - *Aço Inoxidável:* Ferro + Cromo + Níquel (resistente à corrosão por passivação).
  - *Bronze:* Cobre + Estanho.
  - *Latão:* Cobre + Zinco.
  - *Ouro 18k:* $75\%$ Ouro + $25\%$ Cobre/Prata.
  - *Amálgama:* Liga contendo Mercúrio líquido.
- Próximo tópico recomendado na sequência curricular: [Geometria Molecular (VSEPR) e Alotropia](qui1-c09-obj1-geometria-molecular-alotropia.md).

---

## Referências

- ATKINS, Peter; JONES, Loretta. *Princípios de Química: Questionando a Vida Moderna e o Meio Ambiente*. 7. ed. Porto Alegre: Bookman, 2018.
- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*. Área de Ciências da Natureza e suas Tecnologias no Ensino Médio. Brasília: MEC, 2018.
- BROWN, Theodore L.; LEMAY, H. Eugene; BURSTEN, Bruce E.; MURPHY, Catherine J.; WOODWARD, Patrick M.; STOLTZFUS, Matthew W. *Química: A Ciência Central*. 13. ed. São Paulo: Pearson Education do Brasil, 2016.
- FELTRE, Ricardo. *Química: Química Geral (Volume 1)*. 6. ed. São Paulo: Moderna, 2004.
- SHACKELFORD, James F. *Ciência dos Materiais*. 6. ed. São Paulo: Pearson Prentice Hall, 2008.

---
> **Nota do Arquiteto:** Este e-book é 100% teórico. Os 60 exercícios correspondentes a este Objeto de Conhecimento deverão ser gerados posteriormente em um arquivo separado (`qui1-c08-obj3-ligacao-metalica-propriedades-metais-exercicios.md`) utilizando a skill **Exercise Creator**.
"""

EBOOKS = [
    {
        "name": "qui1_c07_1",
        "content": C07_OBJ1,
        "dest": os.path.join(BASE_DIR, "content", "medio", "1-serie", "quimica", "cap-07-classificacao-periodica", "ebooks", "qui1-c07-obj1-historico-estrutura-tabela-periodica.md")
    },
    {
        "name": "qui1_c07_2",
        "content": C07_OBJ2,
        "dest": os.path.join(BASE_DIR, "content", "medio", "1-serie", "quimica", "cap-07-classificacao-periodica", "ebooks", "qui1-c07-obj2-propriedades-periodicas-aperiodicas.md")
    },
    {
        "name": "qui1_c08_1",
        "content": C08_OBJ1,
        "dest": os.path.join(BASE_DIR, "content", "medio", "1-serie", "quimica", "cap-08-ligacoes-quimicas", "ebooks", "qui1-c08-obj1-teoria-octeto-ligacao-ionica.md")
    },
    {
        "name": "qui1_c08_2",
        "content": C08_OBJ2,
        "dest": os.path.join(BASE_DIR, "content", "medio", "1-serie", "quimica", "cap-08-ligacoes-quimicas", "ebooks", "qui1-c08-obj2-ligacao-covalente-excecoes-octeto.md")
    },
    {
        "name": "qui1_c08_3",
        "content": C08_OBJ3,
        "dest": os.path.join(BASE_DIR, "content", "medio", "1-serie", "quimica", "cap-08-ligacoes-quimicas", "ebooks", "qui1-c08-obj3-ligacao-metalica-propriedades-metais.md")
    }
]

def main():
    print("=== INICIANDO GERAÇÃO E VALIDAÇÃO: CAPÍTULOS 07 E 08 ===")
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
            
    print("\n=== CAPÍTULOS 07 E 08 CONCLUÍDOS E VALIDADOS COM SUCESSO! ===")

if __name__ == "__main__":
    main()

---
série: "Ensino Médio"
volume: "volume-unico"
disciplina: "Geografia"
eixo: "eixo-1-epistemologia-cartografia"
unidade_temática: "Eixo I: Epistemologia Geográfica, Cartografia e Tecnologias Espaciais"
capitulo: "cap-03-projecoes-cartograficas-ideologia-mapas"
arquivo_ebook: "em-geo-c03-projecoes-cartograficas-ideologia-mapas.md"
objeto_de_conhecimento: "A Distorção Geométrica Inevitável: Planificar uma Superfície Curva e as Propriedades das Projeções (Conformes, Equivalentes, Equidistantes e Afiláticas); Tipos de Superfície de Contato: Cilíndricas, Cônicas e Azimutais/Planares (O Símbolo da ONU); As Projeções Clássicas em Confronto Ideológico: A Projeção de Mercator (Século XVI: Conforme, Eurocêntrica, Instrumento das Grandes Navegações e Superdimensionamento do Hemisfério Norte) vs. A Projeção de Peters / Gall-Peters (1973: Equivalente, Terceiro-Mundista, Foco no Sul Global e Proporção Real dos Continentes); A Projeção de Robinson."
habilidades: "EM13CHS101, EM13CHS102, EM13CHS106, EM13CHS203, H1, H2, H6, H7"
habilidades_bncc: ["EM13CHS101", "EM13CHS102", "EM13CHS106", "EM13CHS203"]
habilidades_enem: ["H1", "H2", "H6", "H7"]
pré-requisitos: "em-geo-c02-fundamentos-cartografia-coordenadas-fusos-escalas.md"
nível_dificuldade: "Intermediário a Avançado"
tempo_estimado_de_leitura: "35 minutos"
status_de_revisao: "Homologado"
palavras_chave: ["Projeções Cartográficas", "Mercator", "Peters", "Robinson", "Ideologia nos Mapas", "Projeção Azimutal", "Indicatriz de Tissot"]
fonte_bibliografica: "BNCC; Duarte, Paulo Araújo; Joly, Fernand; Martinelli, Marcello; Monmonier, Mark; Harley, J. B."
---

# Projeções Cartográficas e a Dimensão Ideológica dos Mapas

## Conceitos

O mapa é uma das mais sofisticadas construções científicas, culturais e políticas elaboradas pela humanidade. Ao contrário da percepção ingênua que o enxerga como um reflexo passivo, fotográfico e neutro da superfície terrestre, todo mapa é uma representação intencional mediada por escolhas matemáticas, técnicas e ideológicas (HARLEY, 2005). Toda representação plana do globo terrestre carrega uma impossibilidade geométrica originária: é matematicamente impossível planificar uma superfície esférica ou geoidal sem deformar, em algum grau, suas propriedades métricas fundamentais (ângulos, formas, áreas ou distâncias).

As **projeções cartográficas** constituem o conjunto de modelos matemáticos e geométricos formulados para transferir a rede de coordenadas geográficas (paralelos e meridianos) da superfície curva da Terra para uma superfície plana (DUARTE, 2002). Dominar a teoria das projeções cartográficas exige examinar suas propriedades intrínsecas, suas superfícies de contato e, sobretudo, a dimensão geopolítica e ideológica que atravessa o confronto histórico entre as projeções clássicas de **Gerhard Mercator** e de **Arno Peters**.

### 1. A Inevitabilidade da Deformação Geométrica: O Teorema de Gauss e a Indicatriz de Tissot

O fundamento matemático que explica por que todo mapa de escala pequena possui deformações foi demonstrado no século XIX pelo matemático alemão Carl Friedrich Gauss em seu célebre *Theorema Egregium* (1828). Gauss provou que a curvatura gaussiana de uma esfera é estritamente positiva, enquanto a curvatura de um plano euclidiano é nula ($0$). Consequentemente, não existe nenhuma função matemática contínua e isométrica que permita desenrolar ou aplainar uma esfera sobre um plano sem que ocorra alongamento, compressão, torção ou rasgamento de sua superfície.

Para visualizar esse desafio de modo intuitivo, imagine a casca de uma laranja: ao tentar achatá-la completamente sobre uma mesa plana, a casca fatalmente se partirá nas bordas ou será esmagada no centro. O cartógrafo é, portanto, forçado a realizar uma escolha metodológica: ao privilegiar a fidelidade de uma propriedade geométrica, deverá sacrificar deliberadamente as demais.

Para avaliar e quantificar visualmente o tipo e a magnitude das deformações introduzidas por uma projeção cartográfica em cada ponto da malha terrestre, o matemático francês Nicolas Auguste Tissot formulou em 1859 a **Indicatriz de Tissot**. O método consiste em projetar pequenos círculos infinitesimais de raio idêntico uniformemente distribuídos sobre o globo esférico. Ao passarem para o mapa plano:
- Se os círculos preservarem rigorosamente a forma circular (sem achatamento), variando apenas de tamanho de acordo com a latitude, a projeção conserva as formas locais (**Projeção Conforme**);
- Se os círculos se deformarem em elipses alongadas, mas a área superficial de cada elipse permanecer rigorosamente proporcional e constante em relação ao original, a projeção preserva as áreas relativas (**Projeção Equivalente**);
- Se tanto a forma quanto a área dos círculos sofrerem alterações simultâneas e balanceadas, trata-se de uma projeção de compromisso (**Projeção Afilática**).

```
  GLOBO ESFÉRICO                    MAPA PLANO
┌─────────────────┐             ┌─────────────────────────────────┐
│     ○   ○       │             │   ( )   ( )  <- Deformação em   │
│   ○   ○   ○     │ ──────────> │    O     O      elipse ou aumento│
│     ○   ○       │             │  (   ) (   )    de tamanho      │
└─────────────────┘             └─────────────────────────────────┘
 Círculos idênticos              Indicatriz de Tissot (elipses)
 na esfera terrestre             revelando a distorção no plano
```

### 2. As Quatro Propriedades Métricas das Projeções Cartográficas

A Cartografia classifica as projeções matemáticas em quatro categorias mutuamente exclusivas quanto à conservação das propriedades geométricas (JOLY, 1990; FITZ, 2008):

#### A) Projeções Conformes (ou Isogonais)
São aquelas que conservam com exatidão matemática os **ângulos** e a **forma** dos acidentes geográficos em torno de qualquer ponto infinitesimal. Nessas projeções, a rede de paralelos e meridianos cruza-se rigorosamente em ângulos retos de $90^\circ$, de modo idêntico ao globo. Contudo, para manter as formas inalteradas, a projeção conforme é forçada a **distorcer drasticamente as áreas**, provocando um agigantamento artificial das regiões situadas nas médias e altas latitudes conforme se afasta da linha equatorial. O exemplo clássico e universal é a **Projeção de Mercator**.

#### B) Projeções Equivalentes (ou Homolográficas)
São aquelas que conservam a **proporção real das áreas territoriais**, mantendo a equivalência das superfícies entre todos os continentes e países. Um centímetro quadrado medido sobre a América do Sul no mapa representa exatamente a mesma área territorial real que um centímetro quadrado medido sobre a Europa ou sobre a Groenlândia. Para alcançar essa fidelidade de superfície, a projeção equivalente **deforma severamente a forma e os ângulos** dos continentes, fazendo com que as terras equatoriais pareçam artificialmente esticadas no sentido vertical e as terras polares achatadas horizontalmente. Os exemplos paradigmáticos são a **Projeção de Peters (Gall-Peters)** e a **Projeção de Mollweide**.

#### C) Projeções Equidistantes
São aquelas que conservam a **proporcionalidade das distâncias lineares** ao longo de direções predeterminadas. Nenhuma projeção consegue manter distâncias corretas em todas as direções a partir de todos os pontos simultaneamente. Portanto, as projeções equidistantes preservam a escala verdadeira apenas a partir de um ponto central específico (geralmente o centro do mapa) ou ao longo de certos paralelos padrão. As formas e as áreas sofrem deformações graduais. O exemplo supremo é a **Projeção Azimutal Equidistante de Postel**, amplamente utilizada na aviação comercial e nas telecomunicações militares de radares estratégicos.

#### D) Projeções Afiláticas (ou de Compromisso)
São projeções que não conservam rigorosamente nenhuma das propriedades métricas anteriores — não são nem perfeitamente conformes, nem estritamente equivalentes, nem plenamente equidistantes. Seu objetivo matemático é promover um compromisso harmônico e equilibrado entre todas as distorções, minimizando a deformação visual global de formas e áreas para que nenhuma delas se torne excessivamente grotesca aos olhos do observador. São ideais para fins didáticos, livros didáticos escolares e atlas geográficos mundiais. Os exemplos notáveis são a **Projeção de Robinson** e a **Projeção de Winkel-Tripel** (adotada pela National Geographic Society desde 1998).

### 3. Tipos de Superfície Geométrica de Contato e Desenvolvimento

Para projetar matematicamente a malha esférica, os cartógrafos utilizam superfícies geométricas auxiliares que podem ser cortadas e desenroladas sobre uma mesa plana sem rasgamento (superfícies desenvolvíveis) (DUARTE, 2002; MARTINELLI, 2014):

```
       CILÍNDRICA                     CÔNICA                    AZIMUTAL / PLANAR
   ┌─────────────────┐                 /\                          ┌─────────┐
   │ ─── ─── ─── ─── │                /  \                         │    ●    │
   │ │   │   │   │   │               /____\                        │ ───┼─── │
   │ ─── ─── ─── ─── │              /      \                       │    │    │
   └─────────────────┘             /________\                      └─────────┘
  Linhas retas e perpen-       Meridianos convergem           Círculos concêntricos a
  diculares; ideal para        ao polo; ideal para            partir de um ponto central;
  planisférios mundiais.       latitudes médias (Europa, EUA).ideal para polos e rotas aéreas.
```

#### A) Projeções Cilíndricas
A esfera terrestre é envolvida por um cilindro geométrico imaginário tangente (que toca o globo ao longo de uma linha, geralmente o Equador) ou secante (que corta o globo em dois paralelos padrão).
- **Características Gráficas:** Os paralelos e os meridianos são representados como linhas retas que se interceptam perpendicularmente em ângulos de $90^\circ$. Os meridianos aparecem como retas verticais paralelas equidistantes entre si, enquanto o espaçamento entre os paralelos horizontais varia de acordo com o modelo matemático.
- **Área de Menor Deformação:** Apresenta precisão máxima na faixa de contato com o cilindro (baixas latitudes / faixa equatorial). As deformações crescem progressivamente em direção às regiões polares. É a matriz adotada para a construção de planisférios mundiais integrais.

#### B) Projeções Cônicas
A esfera é envolvida por um cone imaginário cujo vértice situa-se no prolongamento do eixo de rotação polar da Terra. O cone pode ser tangente a um paralelo ou secante a dois paralelos de referência.
- **Características Gráficas:** Os meridianos são representados como linhas retas que convergem radialmente em direção ao vértice do cone (o polo), enquanto os paralelos aparecem como arcos de círculos concêntricos e paralelos entre si.
- **Área de Menor Deformação:** Apresenta deformação mínima ao longo do paralelo ou paralelos padrão de contato, situados nas **latitudes médias** (entre $30^\circ$ e $60^\circ$ Norte ou Sul). É a projeção ideal para mapear continentes ou países de extensão leste-oeste situados nas zonas temperadas, como os Estados Unidos, o Canadá, a Europa e a Rússia. É inadequada para representar o globo inteiro em uma única folha.

#### C) Projeções Azimutais (Planares ou Zenitais)
A malha da Terra é projetada diretamente sobre uma folha de papel plana colocada em contato tangente ou secante com um ponto qualquer do globo terrestre.
- **Classificação quanto ao Ponto de Contato:**
  - **Polar:** O plano tangencia um dos polos geográficos. Os paralelos formam círculos concêntricos em torno do polo central, e os meridianos irradiam-se como retas que partem do centro em direção às bordas.
  - **Equatorial:** O plano tangencia um ponto da Linha do Equador.
  - **Oblíqua ou Horizontal:** O plano tangencia qualquer ponto intermediário das médias latitudes.
- **Área de Menor Deformação:** A deformação é nula ($0$) no ponto central de contato geométrico e cresce de maneira radial e simétrica em direção às extremidades circulares do mapa. É o modelo utilizado para mapeamentos das calotas polares (Ártico e Antártica), para traçar rotas de navegação aérea transpolar e em emblemas de instituições internacionais multilaterais.

### 4. As Projeções Clássicas em Confronto Ideológico: Mercator vs. Peters

Nenhum tema na epistemologia cartográfica ilustra com tanta lucidez a natureza política do mapa quanto o confronto histórico entre a **Projeção de Mercator** e a **Projeção de Peters**. Ambas são projeções cilíndricas, mas operam a partir de opções matemáticas e posicionamentos ideológicos diametralmente opostos.

#### A Projeção de Gerhard Mercator (1569): O Triunfo da Conformalidade e a Cartografia Eurocêntrica

Em 1569, o geógrafo e matemático flamengo Gerhard Kremer (cujo nome latinizado era **Gerhard Mercator**) publicou seu mapa-múndi intitulado *Nova et Aucta Orbis Terrae Descriptio ad Usum Navigantium Emendate Accommodata* ("Nova e mais completa descrição da Terra corretamente adaptada ao uso dos navegadores").

1. **A Função Náutica e Matemática Revolucionária:** Mercator desenhou seu mapa para atender às necessidades práticas imediatas dos marinheiros na era da expansão marítima e comercial europeia do século XVI. Por ser uma **projeção cilíndrica conforme**, sua extraordinária virtude consistiu em representar as **linhas de rumo constante de bússola** (denominadas **loxodromias**) como **linhas retas**. Um navegador podia traçar uma linha reta com uma régua sobre o mapa entre Lisboa e Salvador, medir o ângulo de azimute e seguir a rota mantendo a bússola fixa, sem necessidade de recalcular correções de curvatura a todo instante.
2. **A Distorção de Escala Latitudinal:** Para preservar com rigor os ângulos locais de $90^\circ$ e a forma dos litorais, Mercator teve que afastar os paralelos entre si à medida que se aproximavam dos polos, com base em uma função matemática secante da latitude. Em consequência, a escala linear do mapa cresce exponencialmente rumo aos polos:
   - Na linha do Equador, a distorção de área é igual a $1$;
   - Na latitude $60^\circ$ (onde se situam o norte da Europa e o sul da Groenlândia), as dimensões lineares dobram e as áreas superficiais quadruplicam ($2^2 = 4$ vezes maiores que a realidade);
   - Na latitude $80^\circ$ (extremo norte da Groenlândia e Sibéria), as áreas territoriais são multiplicadas por mais de 30 vezes.
3. **A Dimensão Ideológica do Eurocentrismo Cartográfico:** Embora Mercator tenha concebido sua projeção com finalidade náutica legítima, seu mapa foi universalizado e imposto ao longo dos séculos XVII, XVIII, XIX e XX como a imagem canônica e "natural" do planeta em salas de aula, órgãos de imprensa e chancelarias diplomáticas (HARLEY, 2005). Essa consagração consolidou uma profunda visão de mundo **eurocêntrica**:
   - A **Europa** aparece inflada no centro superior do mapa, aparentando ser territorialmente muito maior que a América do Sul (na realidade geográfica, a América do Sul, com 17,8 milhões de $\text{km}^2$, é quase o dobro da Europa, que possui cerca de 10 milhões de $\text{km}^2$);
   - A ilha da **Groenlândia** (2,16 milhões de $\text{km}^2$) é projetada visualmente com uma área equivalente ou até superior à de todo o continente africano (30,3 milhões de $\text{km}^2$). Na realidade material do planeta, a **África é 14 vezes maior que a Groenlândia**.
   - Os países colonizadores do Norte imperialista foram superdimensionados visualmente, transmitindo uma sensação simbólica de superioridade territorial, geopolítica e civilizatória sobre os povos colonizados e explorados do Sul global.

#### A Projeção de Arno Peters / Gall-Peters (1973): O Manifesto Terceiro-Mundista da Equivalência Espacial

Em maio de 1973, em meio ao auge da Guerra Fria, ao avanço das lutas de libertação nacional na África e na Ásia e à emergência do Movimento dos Países Não Alinhados no Terceiro Mundo, o historiador alemão **Arno Peters** convocou uma concorrida coletiva de imprensa na cidade de Bonn para apresentar seu mapa-múndi alternativo. Peters baseou-se em formulações matemáticas originariamente desenvolvidas pelo reverendo escocês James Gall em 1855, motivo pelo qual a cartografia acadêmica designa o modelo como projeção de **Gall-Peters**.

1. **A Equivalência de Áreas como Princípio de Justiça Espacial:** Peters denunciou enfaticamente que a perpetuação do mapa de Mercator nas escolas do mundo consistia em uma violência simbólica colonialista desenhada para apequenar e subordinar os povos do Terceiro Mundo. Peters concebeu uma **projeção cilíndrica equivalente** que garante que todos os países e continentes guardem com rigor matemático suas proporções territoriais relativas verdadeiras.
2. **A "Estética do Varal" e as Deformações de Forma:** Para manter a igualdade das áreas sem romper a ortogonalidade dos eixos, Peters estreitou drasticamente a distância entre os paralelos nas altas latitudes e expandiu os paralelos nas baixas latitudes equatoriais. O resultado visual é impactante: os continentes da África e da América do Sul aparecem com suas formas severamente alongadas no sentido vertical, como se estivessem esticados ou "pendurados em um varal" secando ao vento. A Europa e a América do Norte sofrem um achatamento horizontal correspondente.
3. **O Impacto Político e Humanitário:** A Projeção de Peters foi calorosamente acolhida pela UNESCO, pelo Programa das Nações Unidas para o Desenvolvimento (PNUD), por igrejas cristãs progressistas e por organizações não governamentais engajadas na defesa dos direitos humanos. O mapa de Peters restituiu a dignidade territorial ao continente africano e à América Latina, tornando visível a gigantesca dimensão material das nações em desenvolvimento diante das pequenas metrópoles europeias.

```
┌─────────────────────────────────┐   ┌─────────────────────────────────┐
│     PROJEÇÃO DE MERCATOR (1569) │   │     PROJEÇÃO DE PETERS (1973)   │
├─────────────────────────────────┤   ├─────────────────────────────────┤
│ • Cilíndrica CONFORME           │   │ • Cilíndrica EQUIVALENTE        │
│ • Preserva os ÂNGULOS e FORMAS  │   │ • Preserva as ÁREAS RELATIVAS   │
│ • Deforma brutalmente as ÁREAS  │   │ • Deforma as FORMAS (alongadas) │
│ • Agiganta o Norte (Europa/Groen│   │ • Destaca o Sul Global e África │
│ • Instrumento das Navegações    │   │ • Manifesto Terceiro-Mundista   │
│ • Viés Ideológico Eurocêntrico  │   │ • Viés de Solidariedade Sul-Sul │
└─────────────────────────────────┘   └─────────────────────────────────┘
```

#### A Projeção de Arthur Robinson (1963): O Equilíbrio da Representação Didática

Diante da polarização entre as distorções de área de Mercator e as distorções de forma de Peters, o cartógrafo norte-americano **Arthur Robinson** desenvolveu em 1963, a pedido da editora cartográfica Rand McNally, uma **projeção afilática cilíndrica modificada** de compromisso:

- Robinson abandonou as fórmulas matemáticas puras e calibrou visualmente as coordenadas por meio de tabelas de interpolação geométrica.
- Os meridianos curvam-se suavemente em arcos elípticos à medida que se afastam do meridiano central, convergindo visualmente em direção aos polos, que são representados não como pontos, mas como linhas horizontais de comprimento equivalente a metade do Equador.
- Não conserva nem a área nem a forma de forma perfeita, mas minimiza visualmente ambas as deformações ao mesmo tempo. Em razão de sua estética realista, elegante e didática, a Projeção de Robinson foi adotada pela National Geographic Society entre 1988 e 1998 e tornou-se a matriz padrão predominante nos livros escolares de Geografia no Brasil e no mundo contemporâneo.

### 5. O Mapa como Discurso de Poder e as Convenções Arbitrárias da Cartografia

A historiografia crítica da Cartografia, liderada por autores como **John Brian Harley** (*A Nova Natureza dos Mapas*, 2005) e **Mark Monmonier** (*Como Mentir com Mapas*, 1996), desfez definitivamente o mito da objetividade positivista da imagem cartográfica. O mapa não é a realidade ("o mapa não é o território"), mas um texto social e político que reflete os interesses materiais e simbólicos de quem financia sua produção (governos, impérios, cartórios e grandes corporações).

Duas convenções arbitrárias amplamente naturalizadas ilustram esse poder discursivo:

1. **A Convenção do Norte "para cima":** Não há nenhuma razão física, astronômica ou gravitacional para que o Polo Norte figure na parte superior dos mapas e o Polo Sul na parte inferior. No espaço cósmico não existe "em cima" nem "embaixo". Durante a Idade Média europeia, os mapas medievais cristãos (como os mapas *T-O*) colocavam o **Leste (Oriente) no topo do mapa**, pois acreditava-se que lá se localizava o Jardim do Éden bíblico e a cidade sagrada de Jerusalém (daí a origem da palavra **orientar-se**: voltar-se para o Oriente). Por outro lado, cartógrafos islâmicos medievais célebres, como Al-Idrisi no século XII, desenhavam seus mapas sistematicamente com o **Sul no topo**, posicionando Meca no quadrante superior. A colocação do Norte no ápice dos planisférios foi uma imposição cultural e geopolítica dos navegadores renascentistas europeus para situar seus países colonizadores no topo hierárquico do mundo.
2. **O Mapa Invertido de Stuart McArthur (1979):** Como recurso didático de descolonização mental, o desenhista australiano Stuart McArthur publicou em 1979 a *Universal Corrective Map of the World*, posicionando a Austrália e o continente sul-americano no centro superior do planisfério ("Sul para cima"). Essa inversão não contém nenhum erro astronômico ou métrico; seu objetivo foi demonstrar graficamente como a perspectiva espacial condiciona a geopolítica e como o Norte global naturalizou sua supremacia visual ao longo da história.

---

## Exemplos (Na Prática)

### Estudo de Caso 1: A Deformação de Áreas na Projeção de Mercator — Análise Comparativa Empírica

Para desmascarar a ilusão visual reproduzida em mapas escolares tradicionais baseados na Projeção de Mercator, comparemos os dados matemáticos reais de superfície territorial apurados pelo IBGE e pelas agências cartográficas internacionais com as aparências no plano:

```
┌──────────────────────────┬──────────────────────────┬──────────────────────────┐
│ Entidade Geográfica      │ Área Real (Superfície)   │ Aparência em Mercator    │
├──────────────────────────┼──────────────────────────┼──────────────────────────┤
│ Continente Africano      │ 30.370.000 km²           │ Aparenta mesmo tamanho   │
│ Ilha da Groenlândia      │  2.166.000 km²           │ ou menor que a Groenlândia│
├──────────────────────────┼──────────────────────────┼──────────────────────────┤
│ Brasil                   │  8.510.417 km²           │ Parece ter apenas metade │
│ Alasca (EUA)             │  1.717.856 km²           │ ou 1/3 do tamanho do Alasca│
├──────────────────────────┼──────────────────────────┼──────────────────────────┤
│ América do Sul           │ 17.840.000 km²           │ Parece quase idêntica à  │
│ Europa Ocidental/Oriental│ 10.180.000 km²           │ Europa                   │
└──────────────────────────┴──────────────────────────┴──────────────────────────┘
```

**Análise Crítica Guiada:**
- **A Relação África-Groenlândia:** A África possui uma extensão territorial de mais de 30 milhões de $\text{km}^2$, sendo **14 vezes maior** que a Groenlândia. No entanto, no mapa de Mercator, como a Groenlândia situa-se próxima ao paralelo de $75^\circ\text{ N}$ e a África é cortada pelo Equador ($0^\circ$), o fator de multiplicação de escala deforma a Groenlândia de tal maneira que ambas aparentam ter a mesma dimensão espacial.
- **O Brasil diante do Alasca:** O território brasileiro (quinto maior país do mundo) abriga quase cinco vezes o território do Alasca. Contudo, em Mercator, o Alasca parece rivalizar em área com o continente sul-americano inteiro, operando uma nítida diminuição simbólica das nações do Sul tropical frente às terras árticas do Norte global.

### Estudo de Caso 2: A Projeção Cartográfica no Emblema da Organização das Nações Unidas (ONU)

O logotipo oficial da **Organização das Nações Unidas (ONU)**, criado em 1945 na Conferência de São Francisco durante o pós-Segunda Guerra Mundial, constitui um exemplo supremo de escolha cartográfica deliberada a serviço da diplomacia e da ideologia pacifista internacional:

```
                        EMBLEMA OFICIAL DA ONU
                                  │
         ┌────────────────────────┴────────────────────────┐
         ▼                                                 ▼
[ PROJEÇÃO AZIMUTAL EQUIDISTANTE ]                [ EIXO GEOPOLÍTICO ]
Ponto de contato: Polo Norte ($90^\circ\text{ N}$).     Representação de todos os continentes
Todos os continentes irradiam-se                  em círculo de igualdade visual,
em simetria radial a partir do topo ártico.       envolvidos por ramos de oliveira (paz).
```

1. **A Matriz Geométrica:** O símbolo utiliza uma **Projeção Azimutal Equidistante centrada no Polo Norte**. 
2. **A Intencionalidade Diplomática e Geopolítica:**
   - Em um planisfério cilíndrico comum (Mercator ou Peters), a escolha do meridiano central inevitavelmente privilegia uma região (por exemplo, centrar o mapa no Atlântico divide o Pacífico ao meio e coloca a Europa no centro; centrar no Pacífico corta o Atlântico).
   - Ao adotar uma projeção polar centrada no topo do globo, todos os continentes habitados (América do Norte, América do Sul, Europa, África, Ásia e Oceania) distribuem-se harmoniosamente em círculos concêntricos ao redor do ponto central. Não há nenhum país figurando como "topo" ou "base" em relação aos demais.
   - Além disso, no contexto imediato da Guerra Fria (1945), a rota aérea transpolar era a rota de menor distância geométrica entre os dois grandes blocos de superpotências militares: os Estados Unidos e a União Soviética. A projeção polar conferia visibilidade estratégica ao teatro ártico onde as negociações de dissuasão nuclear e paz se desenrolavam, simbolizando o esforço coletivo das nações para evitar um novo conflito global.

### Estudo de Caso 3: O Sistema Universal Transverso de Mercator (UTM) na Engenharia e Defesa Nacional

Embora a projeção cilíndrica clássica de Mercator deforme áreas em escala global, uma variação matemática sua tornou-se o padrão obrigatório para o mapeamento topográfico do planeta em escalas médias e grandes: o sistema **UTM (Universal Transverse Mercator)**.

1. **O Mecanismo da Transversalidade:** Em vez de posicionar o cilindro de papel tangente à linha do Equador (Mercator padrão), o sistema UTM gira o cilindro em $90^\circ$, tornando-o **secante a meridianos**.
2. **Divisão em 60 Fusos:** O globo terrestre é fatiado em **60 fusos longitudinais de $6^\circ$ de largura cada** ($60 \times 6^\circ = 360^\circ$), numerados de 1 a 60 a partir do antimeridiano de Greenwich ($180^\circ$).
3. **Erradicação Prática da Deformação:** Como cada mapa abrange apenas uma faixa estreita de $6^\circ$ de longitude, as deformações de área da projeção conforme tornam-se virtualmente imperceptíveis (inferiores a $0,04\%$). É essa precisão que torna o sistema UTM a base universal utilizada pelas Forças Armadas brasileiras, pelo IBGE, pela mineração e pela engenharia civil para traçar hidrelétricas, rodovias e divisões de terras com coordenadas métricas planas ($X$ e $Y$ em metros).

---

## Erros Comuns

| Padrão de Erro | Explicação Cartográfica | Raciocínio Corretivo |
|---|---|---|
| Afirmar que a Projeção de Mercator está "errada" ou com defeito | Mercator não cometeu um erro matemático. Ele formulou uma projeção cilíndrica conforme cujo objetivo deliberado e rigoroso era preservar os ângulos de navegação (loxodromias). A deformação de área é o preço geométrico inevitável para manter a fidelidade dos ângulos. | Compreenda que toda projeção atende a uma **finalidade específica**: Mercator é tecnicamente perfeita para navegação náutica e mapas de ventos/correntes marítimas, mas inadequada para comparar áreas econômicas e demográficas mundiais. |
| Dizer que a Projeção de Peters mostra os continentes com suas formas perfeitas | Peters elaborou uma projeção equivalente: ela mantém a proporção exata das áreas terrestres, mas para conseguir isso sacrifica severamente a forma, esticando os trópicos e achatando os polos. | Lembre-se: Peters preserva **áreas**, mas deforma **formas e ângulos**; Mercator preserva **formas e ângulos**, mas deforma **áreas**. |
| Acreditar que existe uma projeção perfeita que não deforma nada | O Teorema Egregium de Gauss demonstra que é matematicamente impossível planificar uma superfície curva sobre um plano sem distorcer ângulos, distâncias ou áreas. | Não existe projeção neutra ou perfeita: todo mapa é uma simplificação que deforma algum aspecto geométrico em função de escolhas humanas. |
| Tratar a convenção do "Norte para cima" como lei da física terrestre | A orientação do Norte na parte superior do mapa é puramente uma convenção cultural e política adotada pela Europa a partir do Renascimento. No espaço sideral, a Terra não possui "cima" ou "baixo". | Reconheça que a orientação cartográfica é uma **escolha social**: mapas islâmicos medievais usavam o Sul para cima e mapas cristãos antigos colocavam o Leste (Oriente) no topo. |
| Supor que a Projeção de Robinson é conforme ou equivalente | A Projeção de Robinson é afilática (de compromisso): ela não preserva rigorosamente nem ângulos nem áreas, buscando um equilíbrio visual entre ambas as deformações para fins didáticos. | Caracterize Robinson como uma **projeção de compromisso estético**: minimiza distorções gerais para que os continentes pareçam naturais e proporcionais em atlas escolares. |

---

## Conexões Interdisciplinares

- **Matemática e Geometria Diferencial:** O estudo das projeções baseia-se na trigonometria esférica, no cálculo infinitesimal e no Teorema Egregium de Gauss, ilustrando concretamente a transição de geometrias não euclidianas (superfícies curvas de Riemann) para o plano euclidiano bidimensional.
- **História Moderna e Contemporânea:** A Projeção de Mercator (1569) sintetiza a era do Renascimento e das Grandes Navegações mercantilistas europeias; a Projeção de Peters (1973) reflete os movimentos de descolonização na África e Ásia, a Conferência de Bandung (1955) e a emergência política do Terceiro Mundo durante a Guerra Fria.
- **Filosofia e Teoria Crítica:** A análise do mapa como construto ideológico dialoga com a epistemologia pós-estruturalista e com a crítica da colonialidade do poder (Aníbal Quijano), demonstrando como discursos científicos abstratos podem operar como dispositivos de dominação geopolítica e subordinação cultural.
- **Artes Visuais e Semiótica:** A desconstrução de mapas consagrados dialoga com obras de vanguarda que subverteram a cartografia tradicional, como o *América Invertida* (1943) do artista uruguaio Joaquín Torres García, que desenhou o mapa da América do Sul com o Cabo Horn para cima para proclamar: "O nosso Norte é o Sul".

---

## Resumo para Revisão

- Pelo **Teorema de Gauss**, é matematicamente impossível planificar uma esfera sobre um plano sem gerar distorções de forma, área ou distância. A **Indicatriz de Tissot** mede essas deformações graficamente.
- As quatro propriedades métricas das projeções cartográficas são:
  1. **Conformes:** Preservam **ângulos e formas locais**, mas deformam áreas (ex: Mercator);
  2. **Equivalentes:** Preservam a **proporção real das áreas**, mas deformam as formas (ex: Peters, Mollweide);
  3. **Equidistantes:** Preservam as **distâncias** ao longo de certas direções predeterminadas (ex: Azimutal Equidistante);
  4. **Afiláticas (de compromisso):** Não preservam nenhuma propriedade plenamente, mas **equilibram as distorções** de forma e área (ex: Robinson, Winkel-Tripel).
- As três superfícies geométricas de desenvolvimento são:
  - **Cilíndricas:** Paralelos e meridianos cruzam-se em $90^\circ$; precisão nas baixas latitudes equatoriais; ideais para planisférios mundiais.
  - **Cônicas:** Meridianos convergem para o polo; precisão nas **latitudes médias** (zonas temperadas: Europa, EUA).
  - **Azimutais / Planares:** Projeção sobre um plano tangente; precisão máxima no ponto central; adotada nas regiões polares e no **emblema da ONU**.
- **O Confronto Ideológico Mercator vs. Peters:**
  - **Mercator (1569):** Conforme, traça loxodromias retas para navegação; superdimensiona as altas latitudes e a Europa, consagrando o **eurocentrismo cartográfico** (Groenlândia parece maior que a África).
  - **Peters / Gall-Peters (1973):** Equivalente, altera as formas (continentes esticados verticalmente como num varal), mas garante a proporção territorial real dos países, constituindo um **manifesto de valorização do Terceiro Mundo e do Sul Global** (restitui a magnitude da África e América Latina).
- A convenção do "Norte no topo" e a centralidade europeia são **construções culturais arbitrárias e históricas de poder**, desconstruídas por autores críticos como J. B. Harley e por obras como o mapa invertido de Stuart McArthur e de Joaquín Torres García.
- [Avance para o Capítulo 04: Cartografia Temática, Perfis Topográficos e Curvas de Nível](../../cap-04-cartografia-tematica-curvas-nivel/ebooks/em-geo-c04-cartografia-tematica-curvas-nivel.md)

---

## Referências

- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Educação é a Base. Área de Ciências Humanas e Sociais Aplicadas no Ensino Médio. Brasília: MEC/SEB, 2018.
- DUARTE, Paulo Araújo. *Fundamentos de Cartografia*. 2. ed. Florianópolis: Editora da UFSC, 2002.
- FITZ, Paulo Roberto. *Cartografia Básica*. São Paulo: Oficina de Textos, 2008.
- HARLEY, John Brian. *A Nova Natureza dos Mapas: ensaios sobre a história da cartografia*. Organização de Paul Laxton. Tradução de Hélio Guimarães. São Paulo: Edusp, 2005.
- JOLY, Fernand. *A Cartografia*. Tradução de Joaquim Ramos Silva. Campinas: Papirus, 1990.
- MARTINELLI, Marcello. *Mapas da Geografia e Cartografia Temática*. 6. ed. São Paulo: Contexto, 2014.
- MONMONIER, Mark. *Como Mentir com Mapas*. Tradução de Cássio de Arantes Leite. São Paulo: Editora Senac São Paulo, 1996.
- PETERS, Arno. *Space and Time: Mapping the World*. New York: Friendship Press, 1989.

---
série: "Ensino Médio"
disciplina: "Geografia"
objeto_de_conhecimento: "Sistemas de Informações Geográficas (SIG): Arquitetura, Modelos Vetorial e Raster, Álgebra de Mapas e Aplicações Estratégicas"
ebook_fonte: "em-geo-c06-sistemas-informacoes-geograficas-sig.md"
habilidades: "EM13CHS106, EM13CHS202, EM13CHS206"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
---

# Exercícios — Sistemas de Informações Geográficas (SIG)

## Nível Básico (Questões 1-20)

<!-- id: q01 | tipo: multipla-escolha | habilidade: EM13CHS106 | dificuldade: basico | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 1
No contexto das geotecnologias, a distinção entre Geoprocessamento e Sistema de Informação Geográfica (SIG) reside no fato de que o SIG é:

a) um conjunto integrado de hardware, software, dados espaciais e pessoas capaz de capturar, armazenar, manipular, analisar e exibir dados geograficamente referenciados.
b) apenas um programa gráfico de computador idêntico a editores de imagem comuns sem capacidade de associar tabelas de atributos.
c) uma máquina física exclusiva para a impressão de plantas e cartas topográficas de engenharia em papel térmico.
d) um método manual e artesanal de desenho cartográfico executado com réguas milimetradas e papel vegetal.
e) um satélite orbital militar que transmite fotografias sem nenhuma necessidade de processamento computacional em terra.

**Gabarito:** A
**Resolução:** O SIG é a ferramenta computacional estruturada em quatro pilares fundamentais (hardware, software, dados e pessoas) desenhada para processar e analisar informações georreferenciadas.

<!-- id: q02 | tipo: multipla-escolha | habilidade: EM13CHS106 | dificuldade: basico | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 2
A arquitetura clássica de um Sistema de Informação Geográfica é estruturada em quatro pilares essenciais. O pilar denominado tecnicamente de 'peopleware' corresponde:

a) aos servidores físicos de alta capacidade de armazenamento onde residem as bases de dados.
b) aos recursos humanos qualificados, englobando analistas, técnicos e usuários que formulam perguntas espaciais e interpretam resultados.
c) às licenças comerciais e aos códigos-fonte abertos das plataformas de software instaladas.
d) aos cabos de fibra ótica submarinos que interligam os continentes e as redes de transmissão de dados.
e) às cartas topográficas impressas digitalizadas por escâneres óticos de grande formato.

**Gabarito:** B
**Resolução:** O componente humano (peopleware) é o pilar que mobiliza o raciocínio geográfico para formular problemas espaciais, definir parâmetros analíticos e tomar decisões informadas.

<!-- id: q03 | tipo: multipla-escolha | habilidade: EM13CHS106 | dificuldade: basico | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 3
No modelo de dados vetorial em ambiente SIG, as entidades do mundo real são representadas geometricamente por meio de três primitivas gráficas fundamentais, que são:

a) volumes, sombras e texturas em relevo sombreado.
b) graus, minutos e segundos decimais contados a partir dos polos.
c) pontos, linhas e polígonos associados a coordenadas geográficas discretas.
d) frequências eletromagnéticas, comprimentos de onda e bandas termais.
e) números inteiros, frações ordinárias e equações algébricas lineares.

**Gabarito:** C
**Resolução:** A estrutura vetorial descreve o espaço geométrico utilizando pontos (coordenada x, y única), linhas (série ordenada de pontos) e polígonos (linhas fechadas que delimitam áreas).

<!-- id: q04 | tipo: multipla-escolha | habilidade: EM13CHS106 | dificuldade: basico | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 4
Ao representar um poste de iluminação pública ou um hidrante em uma base de dados cartográfica municipal em ambiente SIG vetorial, a primitiva geométrica mais adequada é o:

a) polígono de delimitação territorial contínua.
b) traço curvilíneo contínuo com espessura variável.
c) pixel matricial de cinquenta metros de resolução.
d) ponto, definido por um único par de coordenadas cartesianas ou geográficas.
e) raster de altimetria derivado de radar interferométrico.

**Gabarito:** D
**Resolução:** Entidades de dimensão espacial insignificante na escala adotada, como um hidrante ou poste, são armazenadas como feições do tipo ponto.

<!-- id: q05 | tipo: multipla-escolha | habilidade: EM13CHS106 | dificuldade: basico | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 5
Em um projeto de planejamento rodoviário realizado em SIG, a representação do eixo de uma rodovia federal ou do curso de um rio caudaloso utiliza tipicamente a primitiva:

a) ponto com raio de dispersão circular concêntrico.
b) polígono triangular fechado sem continuidade vetorial.
c) célula matricial quadrada de valor numérico nulo.
d) bloco volumétrico tridimensional sem projeção horizontal.
e) linha (ou polilinha), constituída por uma sequência conectada de vértices e segmentos.

**Gabarito:** E
**Resolução:** Feições lineares de extensão contínua e largura desprezível na escala de trabalho, como rios e estradas, são representadas como linhas ou polilinhas.

<!-- id: q06 | tipo: multipla-escolha | habilidade: EM13CHS106 | dificuldade: basico | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 6
A representação do perímetro de um município, de um parque nacional ou de um reservatório hídrico em formato vetorial é realizada por meio de:

a) polígonos, que são figuras planas fechadas cujos limites definem a área e o perímetro do objeto espacial.
b) pontos isolados sem qualquer conexão topológica ou atributo descritivo associado.
c) linhas abertas perpendiculares ao meridiano de referência local.
d) pixels triangulares desprovidos de coordenadas geográficas no sistema geodésico.
e) tabelas alfanuméricas puras sem representação cartográfica vetorial.

**Gabarito:** A
**Resolução:** Elementos espaciais que ocupam áreas contínuas mensuráveis (com área e perímetro) são modelados em SIG vetorial como polígonos.

<!-- id: q07 | tipo: multipla-escolha | habilidade: EM13CHS106 | dificuldade: basico | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 7
O modelo de dados matricial (também conhecido como modelo raster) caracteriza-se por dividir o espaço geográfico em:

a) um mosaico de vetores dinâmicos que mudam de orientação conforme o vento dominante.
b) uma grade regular de células quadradas (pixels), onde cada célula armazena um valor numérico representativo do atributo estudado.
c) camadas manuais desenhadas sobre acetato transparente com canetas nanquim.
d) esferas tridimensionais concêntricas centradas no núcleo da Terra.
e) polígonos irregulares construídos a partir de narrativas orais sem precisão métrica.

**Gabarito:** B
**Resolução:** O modelo raster organiza o espaço em uma matriz bidimensional regular de células/pixels, cada uma com um valor numérico associado ao atributo (ex: elevação, temperatura, reflectância).

<!-- id: q08 | tipo: multipla-escolha | habilidade: EM13CHS106 | dificuldade: basico | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 8
A resolução espacial em um dado matricial (raster) corresponde diretamente:

a) ao tempo necessário para que o computador processe a tabela de atributos no disco rígido.
b) ao número de analistas que participaram da coleta de dados em campo no território.
c) ao tamanho do lado da área no terreno representada por cada célula individual (pixel).
d) à quantidade de cores que o monitor de vídeo do usuário é capaz de exibir simultaneamente.
e) à data de publicação da carta topográfica oficial no diário oficial da união.

**Gabarito:** C
**Resolução:** A resolução espacial refere-se à dimensão física no terreno correspondente a um único pixel na imagem matricial (por exemplo, 10 metros x 10 metros).

<!-- id: q09 | tipo: multipla-escolha | habilidade: EM13CHS106 | dificuldade: basico | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 9
Uma das maiores vantagens operacionais e analíticas de um SIG em relação a mapas tradicionais impressos em papel consiste na:

a) eliminação definitiva de qualquer necessidade de verificação empírica no terreno real.
b) impossibilidade de alterar dados após a gravação inicial dos arquivos no sistema.
c) redução forçada de todas as variáveis geográficas a simples ilustrações pictóricas.
d) capacidade de integrar e cruzar diferentes planos de informação (camadas ou layers) georreferenciados em uma mesma base de coordenadas.
e) utilização exclusiva de medições baseadas em passos humanos sem instrumentos científicos.

**Gabarito:** D
**Resolução:** A lógica das camadas sobrepostas (layers) permite correlacionar temas distintos (solo, relevo, vegetação, malha viária) sob a mesma referência espacial.

<!-- id: q10 | tipo: multipla-escolha | habilidade: EM13CHS106 | dificuldade: basico | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 10
Em um SIG, a cada elemento geométrico do mapa (seja um ponto, linha ou polígono) está associado um conjunto de informações descritivas organizadas em uma:

a) antena parabólica receptora de sinais de alta frequência.
b) escala gráfica desenhada à mão na borda do mapa físico.
c) curva de nível mestre com intervalo altimétrico fixo.
d) fita magnética analógica sem sistema de busca rápida.
e) tabela de atributos alfanuméricos ligada diretamente à geometria por um identificador único.

**Gabarito:** E
**Resolução:** A conexão biunívoca entre a representação espacial e a tabela de atributos é o coração relacional de um SIG, permitindo consultas e análises espaciais.

<!-- id: q11 | tipo: multipla-escolha | habilidade: EM13CHS106 | dificuldade: basico | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 11
O conceito de 'álgebra de mapas', introduzido na cartografia digital por Dana Tomlin, designa:

a) o cálculo manual de distâncias astronômicas usando trigonometria esférica clássica.
b) o conjunto de operações matemáticas e lógicas aplicadas a uma ou mais camadas de dados espaciais matriciais para gerar novas informações territoriais.
c) a regra tipográfica para escolher o tamanho das fontes e letras na legenda do mapa.
d) a conversão obrigatória de todas as coordenadas geográficas em polegadas náuticas inglesas.
e) a catalogação de mapas antigos guardados em arquivos históricos municipais.

**Gabarito:** A
**Resolução:** A álgebra de mapas aplica operadores aritméticos, relacionais e lógicos célula a célula para produzir mapas derivados a partir de dados geográficos raster.

<!-- id: q12 | tipo: multipla-escolha | habilidade: EM13CHS202 | dificuldade: basico | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 12
No planejamento socioambiental brasileiro, o Zoneamento Ecológico-Econômico (ZEE) utiliza o SIG para:

a) conceder autorização irrestrita de desmatamento em terras públicas e reservas biológicas.
b) compatibilizar o desenvolvimento socioeconômico com a conservação da natureza, integrando dados de vulnerabilidade natural e potencialidades produtivas.
c) isentar grandes empreendimentos da realização de estudos de impacto ambiental obrigatórios.
d) padronizar os limites de todos os municípios brasileiros em quadriláteros geometricamente perfeitos.
e) bloquear o acesso de pequenas comunidades tradicionais à coleta de frutos nativos do Cerrado.

**Gabarito:** B
**Resolução:** O ZEE é um instrumento de ordenamento territorial que cruza dados ambientais e socioeconômicos em SIG para orientar políticas públicas e ocupação sustentável do solo.

<!-- id: q13 | tipo: multipla-escolha | habilidade: EM13CHS206 | dificuldade: basico | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 13
A Defesa Civil municipal recorre amplamente ao geoprocessamento em áreas urbanas com o objetivo de:

a) construir condomínios de luxo em encostas instáveis sem fiscalização de engenharia.
b) aumentar a velocidade máxima permitida de veículos leves em rodovias estaduais.
c) identificar e mapear áreas de risco de escorregamento de encostas e inundações para subsidiar planos de contingência e evacuação.
d) substituir os postos de saúde de emergência por totens eletrônicos de autoatendimento.
e) eliminar a cobertura vegetal remanescente para acelerar o escoamento superficial das chuvas.

**Gabarito:** C
**Resolução:** O cruzamento de dados de declividade, geologia, ocupação habitacional e pluviosidade em SIG permite mapear com precisão setores de risco geológico-hidrológico.

<!-- id: q14 | tipo: multipla-escolha | habilidade: EM13CHS106 | dificuldade: basico | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 14
Ao realizar uma consulta espacial em SIG para selecionar apenas os lotes residenciais que estão localizados a menos de duzentos metros de uma estação de metrô, utiliza-se a ferramenta de:

a) interpolação climática global.
b) conversão raster para vetor com redução de pixels.
c) deformação azimutal conforme de Mercator.
d) criação de zona de amortecimento (*buffer*) combinada com seleção por localização.
e) ajuste de brilho e contraste de fotografias analógicas.

**Gabarito:** D
**Resolução:** A ferramenta de buffer gera uma área de influência poligonal contínua em torno de feições (pontos, linhas ou polígonos) a uma distância pré-determinada.

<!-- id: q15 | tipo: multipla-escolha | habilidade: EM13CHS106 | dificuldade: basico | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 15
O formato de arquivo digital vetorial do tipo 'Shapefile' (.shp), amplamente disseminado em projetos de SIG, requer para o seu funcionamento mínimo a presença simultânea de arquivos auxiliares com extensões:

a) .mp3 e .avi para armazenamento de áudio e vídeo de campo.
b) .exe e .bat para inicialização automática do sistema operacional.
c) .jpg e .png para visualização raster em alta compressão.
d) .docx e .pdf para leitura de relatórios textuais de auditoria.
e) .shx (índice posicional) e .dbf (tabela de atributos em formato de banco de dados).

**Gabarito:** E
**Resolução:** O formato Shapefile compõe-se obrigatoriamente de ao menos três arquivos integrados: .shp (geometria), .shx (índice espacial) e .dbf (tabela de atributos dBase).

<!-- id: q16 | tipo: multipla-escolha | habilidade: EM13CHS106 | dificuldade: basico | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 16
Diferente do formato vetorial, o modelo matricial é especialmente recomendado para representar fenômenos espaciais de variação contínua na superfície, tais como:

a) elevação altimétrica do relevo, temperatura média do ar e umidade relativa.
b) postes de energia elétrica e paradas sinalizadas de transporte coletivo.
c) divisas políticas estaduais e fronteiras territoriais entre nações soberanas.
d) pontos de fiscalização de radar de velocidade em rodovias estaduais.
e) traçados retilíneos de dutos subterrâneos de transporte de gás natural.

**Gabarito:** A
**Resolução:** Fenômenos de distribuição contínua na paisagem, como temperatura, relevo e precipitação, são modelados com maior fidelidade no formato matricial (raster).

<!-- id: q17 | tipo: multipla-escolha | habilidade: EM13CHS202 | dificuldade: basico | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 17
No Brasil, o Cadastro Ambiental Rural (CAR) foi instituído pelo Código Florestal de 2012 e opera obrigatoriamente sobre plataformas de geoprocessamento porque:

a) exige que os proprietários comprem sementes transgênicas exclusivas de empresas estatais.
b) permite identificar digitalmente a delimitação dos imóveis rurais, áreas de preservação permanente (APP) e reservas legais para monitoramento ambiental.
c) estabelece a cobrança de pedágios automáticos em estradas de terra vicinais.
d) transfere a posse de todas as fazendas do país para cooperativas estrangeiras de crédito.
e) impede que satélites científicos sobrevoem o espaço aéreo brasileiro durante a colheita.

**Gabarito:** B
**Resolução:** O CAR é um registro público eletrônico de âmbito nacional que utiliza SIG para integrar informações ambientais das propriedades rurais e fiscalizar o cumprimento das APPs e Reservas Legais.

<!-- id: q18 | tipo: multipla-escolha | habilidade: EM13CHS106 | dificuldade: basico | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 18
Quando duas camadas temáticas vetoriais são combinadas em uma operação de interseção espacial (INTERSECT), o resultado gerado pelo SIG consiste em:

a) uma camada vazia sem dados geométricos nem atributos descritivos.
b) um arquivo de texto puro desvinculado de projeções cartográficas.
c) uma nova camada contendo apenas as áreas onde as feições de ambas as camadas de entrada coincidem geograficamente, unindo seus atributos.
d) uma soma indiscriminada de todas as áreas geográficas sem considerar as coordenadas reais.
e) uma exclusão total de polígonos que possuam menos de dez hectares de extensão.

**Gabarito:** C
**Resolução:** A interseção espacial preserva apenas as feições e porções de áreas que se sobrepõem geograficamente em ambas as camadas de entrada, mesclando suas tabelas de atributos.

<!-- id: q19 | tipo: multipla-escolha | habilidade: EM13CHS106 | dificuldade: basico | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 19
Em um software de SIG de código aberto, como o QGIS, o termo 'georreferenciamento' refere-se ao procedimento técnico de:

a) trocar o disco rígido do computador por uma memória flash mais moderna.
b) traduzir os nomes das cidades do mapa original para a língua inglesa.
c) aplicar filtros de cores saturadas para melhorar a estética de apresentações escolares.
d) atribuir coordenadas geográficas ou projetadas reais a uma imagem digitalizada ou carta antiga que não possuía referência espacial.
e) imprimir mapas em papel reciclado com certificação florestal internacional.

**Gabarito:** D
**Resolução:** Georreferenciar é associar pontos de controle conhecidos da imagem com suas coordenadas verdadeiras na superfície terrestre (relação entre coordenadas de tela e de terreno).

<!-- id: q20 | tipo: multipla-escolha | habilidade: EM13CHS106 | dificuldade: basico | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 20
A principal limitação computacional do modelo matricial (raster) quando comparado ao modelo vetorial reside no fato de que:

a) o modelo matricial não permite armazenar nenhuma informação sobre altitudes ou relevo.
b) os dados matriciais são incompatíveis com qualquer monitor de computador contemporâneo.
c) a estrutura raster exige o uso de papel milimetrado para ser interpretada por analistas.
d) o formato vetorial não permite desenhar círculos nem retângulos na tela do sistema.
e) arquivos matriciais de alta resolução espacial ocupam grande volume de memória e sofrem perda de nitidez (pixelização) ao sofrerem ampliações excessivas de escala.

**Gabarito:** E
**Resolução:** A ampliação excessiva de dados raster revela o tamanho das células (pixelização), além de demandar enorme espaço de armazenamento conforme a resolução espacial aumenta.

## Nível Intermediário (Questões 21-40)

<!-- id: q21 | tipo: multipla-escolha | habilidade: EM13CHS106 | dificuldade: intermediario | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 21
Em um estudo de planejamento urbano para a instalação de um novo hospital municipal, o analista de SIG define que o terreno deve atender simultaneamente a dois critérios: estar a menos de 500 metros de uma avenida principal E fora de áreas sujeitas a inundações. Na álgebra booleana de mapas, a operação lógica utilizada para encontrar as áreas aptas é o operador:

a) E (AND), que seleciona apenas os espaços que satisfazem concomitantemente a todas as condições restritivas estabelecidas.
b) OU (OR), que inclui qualquer área que atenda a pelo menos um dos critérios, mesmo que esteja em zona inundável.
c) NÃO (NOT), que descarta sumariamente qualquer lote que esteja próximo de vias de circulação.
d) XOR (OU Exclusivo), que escolhe apenas áreas que sejam hospitais construídos no século passado.
e) SOMA ARITMÉTICA SIMPLES, que duplica a área territorial do município nos cálculos finais.

**Gabarito:** A
**Resolução:** O operador booleano E (AND) realiza a interseção lógica, selecionando apenas as células ou feições espaciais que atendem a todos os critérios restritivos de forma simultânea.

<!-- id: q22 | tipo: multipla-escolha | habilidade: EM13CHS206 | dificuldade: intermediario | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 22
A modelagem de bacias hidrográficas em ambiente SIG frequentemente utiliza um Modelo Digital de Elevação (MDE). A partir do MDE matricial, o algoritmo é capaz de extrair automaticamente variáveis geomorfológicas cruciais, como:

a) os limites político-administrativos dos municípios vizinhos e suas receitas tributárias anuais.
b) a declividade do terreno (slope), a direção do fluxo superficial e a rede de drenagem teórica da bacia.
c) a composição química exata dos defensivos agrícolas aplicados nas lavouras de soja.
d) os dados cadastrais de propriedade fundiária e os números de registro em cartório de imóveis.
e) a quantidade de veículos automotores que transitam diariamente pelas pontes da região.

**Gabarito:** B
**Resolução:** O MDE armazena a altitude de cada célula da grade, permitindo ao SIG calcular gradientes de inclinação (declividade), direcionamento do escoamento da água e delimitação de bacias.

<!-- id: q23 | tipo: multipla-escolha | habilidade: EM13CHS106 | dificuldade: intermediario | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 23
Na operação vetorial conhecida como 'Dissolver' (Dissolve), o software de SIG realiza uma simplificação geométrica com a finalidade de:

a) dividir um polígono contínuo em centenas de pequenos quadrados sem atributos.
b) converter automaticamente todas as feições vetoriais em imagens fotográficas de baixa resolução.
c) fundir feições adjacentes que compartilham o mesmo valor de atributo, eliminando as fronteiras internas entre elas.
d) apagar permanentemente as coordenadas geográficas de toda a base cartográfica do estado.
e) gerar faixas circulares de amortecimento concêntricas ao redor de pontos de ônibus.

**Gabarito:** C
**Resolução:** A função Dissolve agrupa feições vizinhas que possuem o mesmo valor em um atributo selecionado (por exemplo, agregar municípios para formar microrregiões), unificando as geometrias.

<!-- id: q24 | tipo: multipla-escolha | habilidade: EM13CHS106 | dificuldade: intermediario | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 24
Ao delimitar Áreas de Preservação Permanente (APP) ao longo de cursos d'água no Brasil conforme o Código Florestal (Lei 12.651/2012), um técnico em SIG utiliza uma base hidrográfica vetorial linear. A ferramenta de geoprocessamento primária para gerar a faixa marginal de proteção de trinta metros é o:

a) filtro passa-alta de convolução matricial.
b) recorte de polígonos por máscara de satélite meteorológico.
c) algoritmo de triangulação de Delaunay para curvas de nível.
d) buffer (zona de amortecimento) de largura fixa aplicado simetricamente ao longo da linha da drenagem.
e) georreferenciamento por polinômio de terceiro grau sem pontos de controle.

**Gabarito:** D
**Resolução:** O comando Buffer cria uma área poligonal contínua com distância definida (ex: 30 metros) em torno da feição linear do rio, delimitando a faixa legal de APP marginal.

<!-- id: q25 | tipo: multipla-escolha | habilidade: EM13CHS202 | dificuldade: intermediario | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 25
No combate à grilagem de terras públicas na Amazônia Legal, analistas ambientais cruzam camadas do Cadastro Ambiental Rural (CAR) com dados do Sistema de Gestão Fundiária (SIGEF) e mapas de Terras Indígenas homologadas. Quando polígonos autodeclarados do CAR se sobrepõem a Terras Indígenas, o SIG evidencia:

a) a plena legalidade da ocupação privada sobre áreas ancestrais demarcadas pelo Estado.
b) a necessidade imediata de revogação das demarcações indígenas existentes no país.
c) um erro irreparável do software de geoprocessamento que deve ser desinstalado pelos técnicos.
d) a inexistência de conflitos agrários no interior das unidades de conservação federais.
e) uma tentativa ilícita de apropriação privada de patrimônio público da União mediante sobreposição cartográfica digital.

**Gabarito:** E
**Resolução:** A sobreposição em SIG entre registros autodeclarados do CAR e Terras Indígenas ou Unidades de Conservação é um dos métodos digitais mais eficazes para flagrar fraudes e grilagem de terras públicas.

<!-- id: q26 | tipo: multipla-escolha | habilidade: EM13CHS106 | dificuldade: intermediario | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 26
Ao realizar a análise de redes (Network Analysis) em ambiente SIG para otimizar as rotas de coleta de resíduos sólidos domiciliares em uma grande metrópole, o sistema modela as ruas como feições lineares conectadas. Para que a rota seja fisicamente viável no mundo real, a topologia de rede deve obrigatoriamente incorporar atributos como:

a) mão de direção das vias, restrições de conversão em cruzamentos, limites de velocidade e semáforos.
b) tipo de solo pedológico subterrâneo e profundidade do lençol freático local.
c) índice de radiação ultravioleta incidente nos telhados das residências.
d) número de espécies de aves migratórias registradas nos parques municipais.
e) composição mineralógica das rochas cristalinas que formam o embasamento do município.

**Gabarito:** A
**Resolução:** A análise de redes em SIG requer impedâncias e regras topológicas reais da malha viária, como sentido de tráfego, proibições de conversão e tempos de deslocamento em nós e arcos.

<!-- id: q27 | tipo: multipla-escolha | habilidade: EM13CHS106 | dificuldade: intermediario | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 27
A interpolação espacial é um método frequentemente empregado em SIG para estimar valores de variáveis contínuas em locais onde não houve medição direta. Ao gerar um mapa contínuo de precipitação pluviométrica para um estado brasileiro a partir de vinte estações meteorológicas pontuais, o analista está aplicando:

a) uma eliminação de dados inconsistentes para reduzir o custo de impressão de mapas.
b) um método determinístico ou geoestatístico (como IDW ou Krigagem) fundamentado no princípio da autocorrelação espacial.
c) uma transformação afim de coordenadas sem vínculo com a primeira lei da geografia.
d) um sorteio probabilístico aleatório sem nenhuma dependência espacial entre as estações.
e) um corte vetorial baseado exclusivamente no perímetro dos distritos industriais.

**Gabarito:** B
**Resolução:** A interpolação fundamenta-se no princípio da dependência espacial (feições próximas tendem a ser mais semelhantes do que feições distantes), utilizando técnicas como IDW e Krigagem para prever superfícies contínuas.

<!-- id: q28 | tipo: multipla-escolha | habilidade: EM13CHS206 | dificuldade: intermediario | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 28
Em um estudo de vulnerabilidade ambiental a deslizamentos em encostas urbanas da Serra do Mar, um SIG combina três camadas temáticas matriciais: declividade acentuada, solo raso sobre rocha impermeável e ausência de cobertura vegetal. Esse procedimento de ponderação e cruzamento de planos de informação é denominado tecnicamente:

a) digitalização manual em mesa digitalizadora ótica.
b) projeção estereográfica polar meridional.
c) avaliação multicritério ou análise de decisão espacial multicritério.
d) conversão de coordenadas geodésicas em milhas marítimas.
e) registro fotográfico de satélite sem correção atmosférica.

**Gabarito:** C
**Resolução:** A análise multicritério (MCE) atribui pesos e notas a diferentes variáveis físicas e sociais, sobrepondo camadas para gerar mapas de aptidão ou de risco socioambiental.

<!-- id: q29 | tipo: multipla-escolha | habilidade: EM13CHS106 | dificuldade: intermediario | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 29
Durante a construção de uma base de dados cartográfica vetorial municipal, o operador comete erros de digitalização, resultando em linhas que ultrapassam o cruzamento previsto (*overshoots*) ou linhas que não se conectam ao nó correto (*undershoots*). O conjunto de regras matemáticas e lógicas em SIG que identifica e corrige essas inconsistências chama-se:

a) simbologia temática qualitativa de Jacques Bertin.
b) escala nominal de mensuração estatística contínua.
c) sistema de coordenadas polares esféricas.
d) topologia (ou consistência topológica entre feições geométricas).
e) compressão de imagens sem perda de informação gráfica.

**Gabarito:** D
**Resolução:** A topologia em SIG define as relações espaciais de conectividade, adjacência e pertinência entre feições, assegurando que linhas se encontrem perfeitamente em nós sem frestas ou sobras.

<!-- id: q30 | tipo: multipla-escolha | habilidade: EM13CHS202 | dificuldade: intermediario | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 30
O monitoramento do desmatamento na Amazônia brasileira em tempo real, realizado pelo sistema DETER do INPE, utiliza o SIG para cruzar polígonos de alerta de supressão vegetal com bases fundiárias. Ao sobrepor esses alertas à malha fundiária, o poder público consegue:

a) atribuir a responsabilidade do corte de árvores a fenômenos exclusivamente climáticos globais.
b) reduzir as penalidades financeiras impostas a invasores de florestas públicas.
c) autorizar a exportação de madeira sem a comprovação do Documento de Origem Florestal.
d) restringir as operações de fiscalização apenas às propriedades agrícolas familiares de subsistência.
e) identificar a titularidade jurídica do imóvel e direcionar equipes do Ibama e da Polícia Federal com precisão geográfica.

**Gabarito:** E
**Resolução:** A integração entre dados de desmatamento quase em tempo real e o cadastro fundiário em SIG permite responsabilizar os infratores com base na localização exata da área desmatada.

<!-- id: q31 | tipo: multipla-escolha | habilidade: EM13CHS106 | dificuldade: intermediario | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 31
Considere que um analista de SIG necessita recortar uma camada vetorial contendo todas as escolas do estado de Minas Gerais para manter apenas as unidades localizadas no município de Belo Horizonte. A operação de geoprocessamento estritamente indicada para essa finalidade, funcionando como uma 'forma de cortar biscoitos', é o:

a) Recortar (Clip), que utiliza o polígono do município como máscara de corte sem alterar os atributos das escolas selecionadas.
b) União (Union), que soma todas as escolas do país em um único arquivo desestruturado.
c) Diferença Simétrica, que exclui as escolas de Belo Horizonte e preserva apenas as dos demais municípios.
d) Envelope Convexo, que traça um círculo em torno de todo o estado mineiro.
e) Interpolação de Voronoi, que transforma cada escola em um polígono de precipitação hídrica.

**Gabarito:** A
**Resolução:** A função Clip utiliza um polígono delimitador (máscara) para recortar feições de outra camada, mantendo intactos os atributos originais dos elementos internos à área de corte.

<!-- id: q32 | tipo: multipla-escolha | habilidade: EM13CHS106 | dificuldade: intermediario | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 32
A transição de uma representação espacial em formato vetorial para o formato matricial (rasterização) acarreta consequências metodológicas fundamentais para a análise geográfica. A principal alteração decorrente da rasterização é que:

a) todas as feições passam a ser representadas por pontos esféricos flutuantes sem posição fixa.
b) as fronteiras nítidas e as coordenadas vetoriais exatas são convertidas em uma malha celular onde o limite espacial passa a depender da resolução do pixel.
c) os dados perdem totalmente o vínculo com sistemas de projeção cartográfica e datum geodésico.
d) as tabelas de atributos alfanuméricos são automaticamente apagadas de forma irreversível.
e) a área total calculada do polígono torna-se infinitamente grande e imensurável.

**Gabarito:** B
**Resolução:** A rasterização simplifica a geometria contínua em células discretas de grade, introduzindo generalizações nos contornos que são controladas pelo tamanho da célula (resolução espacial).

<!-- id: q33 | tipo: multipla-escolha | habilidade: EM13CHS206 | dificuldade: intermediario | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 33
Em estudos de planejamento de mobilidade urbana, o cálculo de bacias de atratividade (isócronas) ao redor de terminais de transporte coletivo em ambiente SIG mede:

a) o nível de emissão de monóxido de carbono por passageiro transportado em veículos elétricos.
b) a quantidade de combustível diesel estocado nos reservatórios subterrâneos dos postos.
c) a área geográfica acessível a partir do terminal dentro de intervalos de tempo predeterminados (por exemplo, 10, 20 ou 30 minutos a pé ou de ônibus).
d) o custo financeiro total da construção de ciclovias em bairros periféricos sem pavimentação.
e) a frequência com que passageiros trocam de aparelho telefônico durante o trajeto diário.

**Gabarito:** C
**Resolução:** Mapas de isócronas em SIG conectam pontos que demandam o mesmo tempo de deslocamento a partir de um nó de transporte, sendo essenciais para avaliar a acessibilidade urbana.

<!-- id: q34 | tipo: multipla-escolha | habilidade: EM13CHS106 | dificuldade: intermediario | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 34
Em um banco de dados geográfico relacional (como PostgreSQL com extensão PostGIS), a capacidade de executar 'consultas espaciais' via linguagem SQL estruturada permite realizar buscas avançadas, tais como:

a) alterar o brilho dos monitores dos computadores de uma secretaria municipal de fazenda.
b) desligar os semáforos da cidade durante o horário de pico de circulação de veículos.
c) descobrir a idade cronológica exata dos cartógrafos que elaboraram cartas militares no século XIX.
d) selecionar todos os imóveis cujo perímetro intercepta a faixa de servidão de uma linha de transmissão elétrica de alta tensão.
e) imprimir declarações de imposto de renda sem conferência de rendimentos declarados.

**Gabarito:** D
**Resolução:** O PostGIS adiciona tipos e predicados espaciais (como ST_Intersects, ST_Contains, ST_Distance) ao banco de dados, permitindo consultas territoriais de alta complexidade.

<!-- id: q35 | tipo: multipla-escolha | habilidade: EM13CHS202 | dificuldade: intermediario | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 35
O Plano Diretor Participativo de um município de médio porte utiliza o SIG para aplicar o IPTU Progressivo no Tempo sobre imóveis urbanos não edificados ou subutilizados. Para fundamentar juridicamente a cobrança, o geoprocessamento deve cruzar camadas de:

a) endereços de agências bancárias privadas e postos de combustível com bandeira estrangeira.
b) densidade de antenas de telefonia celular e horários de funcionamento de cinemas comerciais.
c) consumo médio de energia elétrica em indústrias de transformação de produtos químicos.
d) escolas particulares de idiomas e restaurantes credenciados em guias turísticos internacionais.
e) cadastro imobiliário municipal, zoneamento urbano do Plano Diretor e cartas de infraestrutura instalada (água, esgoto e pavimentação).

**Gabarito:** E
**Resolução:** A comprovação de que um imóvel urbano está desocupado em área dotada de infraestrutura urbana básica exige o cruzamento cadastral e de redes de serviços públicos em SIG.

<!-- id: q36 | tipo: multipla-escolha | habilidade: EM13CHS106 | dificuldade: intermediario | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 36
A análise de visibilidade (*viewshed analysis*) em ambiente SIG, amplamente empregada na instalação de torres de telefonia móvel e postos de observação de incêndios florestais, fundamenta-se:

a) no cálculo da linha de visada direta sobre uma superfície topográfica (MDE), identificando quais células do terreno são visíveis a partir de um ponto de observação.
b) na medição do campo magnético residual gravado em rochas basálticas continentais antigas.
c) no número de árvores que florescem simultaneamente durante o equinócio de primavera no hemisfério sul.
d) na velocidade média das ondas sísmicas secundárias que atravessam o manto rochoso da Terra.
e) no cálculo do peso bruto das estruturas metálicas instaladas sobre telhados residenciais.

**Gabarito:** A
**Resolução:** A ferramenta de viewshed analisa a altimetria do MDE e obstáculos verticais para mapear todas as células do espaço que mantêm linha de visão desimpedida até o ponto emissor/receptor.

<!-- id: q37 | tipo: multipla-escolha | habilidade: EM13CHS106 | dificuldade: intermediario | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 37
Ao calcular o Índice de Vegetação por Diferença Normalizada (NDVI) a partir de imagens orbitais em ambiente SIG matricial, o operador aplica uma expressão matemática entre bandas espectrais. Essa operação insere-se metodologicamente no campo da:

a) topologia relacional entre polígonos adjacentes.
b) álgebra de mapas, onde equações aritméticas são computadas célula a célula na grade matricial.
c) transformação manual de coordenadas astronômicas.
d) criação de zonas de amortecimento concêntricas euclidianas.
e) triangulação trigonométrica de geodésicos terrestres.

**Gabarito:** B
**Resolução:** A extração de índices biofísicos (como o NDVI) por meio de equações entre imagens matriciais é uma aplicação direta da álgebra de mapas sobre grades celulares.

<!-- id: q38 | tipo: multipla-escolha | habilidade: EM13CHS206 | dificuldade: intermediario | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 38
Na gestão de bacias hidrográficas, o cálculo do tempo de concentração e do risco de enchentes em ambiente SIG integra parâmetros morfométricos do relevo. Se uma bacia apresenta formato circular e alta densidade de drenagem em relevo escarpado, a análise espacial aponta:

a) uma retenção hídrica infinita sem nenhum escoamento superficial para o canal principal.
b) a impossibilidade física de ocorrência de chuvas torrenciais na área da bacia.
c) uma resposta hidrológica rápida com picos de cheia elevados e alto potencial de inundação a jusante.
d) uma redução gradual do volume de água devido à evaporação completa das gotas de chuva no ar.
e) a transformação espontânea dos rios de planalto em canais meândricos navegáveis.

**Gabarito:** C
**Resolução:** Bacias circulares com declividades elevadas concentram o escoamento superficial rapidamente em direção ao exutório, gerando picos de vazão expressivos e risco agudo de cheias.

<!-- id: q39 | tipo: multipla-escolha | habilidade: EM13CHS106 | dificuldade: intermediario | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 39
Ao integrar dados provenientes de diferentes fontes governamentais em um mesmo projeto de SIG (por exemplo, bases do IBGE, CPRM e ANA), o primeiro cuidado técnico indispensável do analista deve ser:

a) imprimir todos os mapas em escalas distintas para posterior colagem manual com fita adesiva.
b) converter todos os arquivos para planilhas de cálculo sem coordenadas geográficas de localização.
c) apagar as informações relativas aos nomes de municípios e bacias hidrográficas.
d) padronizar o Sistema de Referência Geodésico (Datum) e o Sistema de Coordenadas de todas as camadas para o padrão oficial brasileiro (SIRGAS 2000).
e) aumentar a resolução espacial das imagens até que os pixels desapareçam completamente da tela.

**Gabarito:** D
**Resolução:** Camadas com sistemas de referência geográfica distintos (ex: Córrego Alegre, SAD 69 e SIRGAS 2000) sofrem deslocamentos espaciais graves se não forem reprojetadas para um mesmo datum.

<!-- id: q40 | tipo: multipla-escolha | habilidade: EM13CHS202 | dificuldade: intermediario | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 40
Em projetos de implantação de parques eólicos no Nordeste brasileiro, o SIG é utilizado para selecionar áreas favoráveis combinando mapas de velocidade média dos ventos, proximidade de linhas de transmissão existentes, declividade do terreno e distância mínima de comunidades tradicionais. A principal vantagem do uso do SIG nessa triagem locacional é:

a) permitir a construção de aerogeradores sem a necessidade de licenças ambientais prévias.
b) garantir que a energia gerada seja consumida exclusivamente pelos próprios técnicos do projeto.
c) eliminar a influência do relevo sobre a circulação das massas de ar regionais.
d) tornar a velocidade do vento constante e idêntica em todos os meses do ano.
e) otimizar a eficiência técnica e econômica do empreendimento reduzindo impactos socioambientais negativos por meio da análise integrada do território.

**Gabarito:** E
**Resolução:** O SIG otimiza a tomada de decisão locacional em infraestrutura energética ao integrar variáveis de engenharia, viabilidade econômica e restrições socioambientais em um modelo espacial.

## Nível Difícil (Questões 41-60)

<!-- id: q41 | tipo: multipla-escolha | habilidade: EM13CHS106 | dificuldade: dificil | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 41
Um consórcio metropolitano precisa selecionar uma área para implantação de um aterro sanitário consorciado. O protocolo de análise espacial multicritério em SIG estabelece quatro condições restritivas obrigatórias:
1. Distância mínima de 1.000 metros de corpos d'água superficiais (rios e represas);
2. Distância mínima de 2.000 metros de qualquer núcleo urbano habitado;
3. Declividade máxima do terreno de 15% (para prevenir escorregamentos e facilitar a terraplenagem);
4. Substrato geológico de solo argiloso e impermeável.

Um determinado sítio Alpha cumpre as seguintes condições: localiza-se a 1.200 metros de um rio, a 2.500 metros do perímetro urbano, em terreno com declividade de 22% sobre solo argiloso. Na modelagem booleana de decisão binária (Apto = 1, Inapto = 0), a classificação do sítio Alpha e a justificativa técnica espacial são:

a) Inapto (valor 0), pois, embora cumpra três das diretrizes, a operação booleana E (AND) exige a conformidade irrestrita de todas as variáveis, e a declividade de 22% excede o teto permitido de 15%.
b) Apto (valor 1), uma vez que o operador OU (OR) ponderado aprova o terreno quando mais de cinquenta por cento dos requisitos são satisfeitos com folga.
c) Apto com ressalvas (valor 0,75), pois a grande distância do núcleo urbano compensa automaticamente a declividade excessiva do terreno.
d) Inapto (valor 0), exclusivamente em decorrência da presença de solo argiloso impermeável, que é contraindicado na engenharia de aterros.
e) Apto (valor 1), porque a distância de 1.200 metros de corpos d'água autoriza o consórcio a ignorar restrições topográficas de relevo.

**Gabarito:** A
**Resolução Detalhada:**
- **Etapa 1:** Identificação da regra de decisão lógica. Na modelagem booleana estrita para seleção de áreas, adota-se a lógica booleana de interseção (operador E / AND), onde a aptidão final é o produto booleano das camadas binárias: $$Aptidão = C_1 \times C_2 \times C_3 \times C_4$$.
- **Etapa 2:** Avaliação individual de cada critério para o sítio Alpha:
  - Distância hídrica: $$1.200\text{ m} \ge 1.000\text{ m} \rightarrow$$ Apto (1);
  - Distância urbana: $$2.500\text{ m} \ge 2.000\text{ m} \rightarrow$$ Apto (1);
  - Declividade: $$22\% > 15\% \rightarrow$$ Inapto (0);
  - Solo argiloso impermeável: Adequado $$\rightarrow$$ Apto (1).
- **Etapa 3:** Cálculo do valor booleano final: $$1 \times 1 \times 0 \times 1 = 0$$.
- **Etapa 4:** Conclusão diagnóstica. Como o operador AND exige aprovação unânime, a transgressão da declividade máxima inviabiliza o sítio Alpha, classificando-o como Inapto (0).

<!-- id: q42 | tipo: multipla-escolha | habilidade: EM13CHS106 | dificuldade: dificil | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 42
Uma imagem de satélite matricial em formato GeoTIFF cobre uma região geográfica de 20 quilômetros de largura por 20 quilômetros de comprimento. Cada célula (pixel) da grade matricial possui uma resolução espacial de 10 metros x 10 metros. Sabendo que cada pixel armazena a reflectância em um byte (8 bits de informação por pixel), o número total de pixels que compõe essa matriz e o tamanho aproximado do arquivo bruto descompactado de uma única banda são, respectivamente:

a) 40.000 pixels e 400 kilobytes.
b) 4.000.000 de pixels e 4 megabytes.
c) 400.000 pixels e 8 megabytes.
d) 40.000.000 de pixels e 40 megabytes.
e) 2.000.000 de pixels e 2 megabytes.

**Gabarito:** B
**Resolução Detalhada:**
- **Etapa 1:** Conversão das dimensões geográficas da área para metros lineares:
  - Largura: $$20\text{ km} = 20.000\text{ metros}$$;
  - Comprimento: $$20\text{ km} = 20.000\text{ metros}$$.
- **Etapa 2:** Cálculo do número de linhas e colunas na grade matricial considerando a resolução de 10 metros:
  - Colunas: $$20.000 / 10 = 2.000\text{ pixels}$$;
  - Linhas: $$20.000 / 10 = 2.000\text{ pixels}$$.
- **Etapa 3:** Determinação do total de pixels da imagem:
  - Total de pixels = $$2.000 \times 2.000 = 4.000.000\text{ de pixels}$$.
- **Etapa 4:** Cálculo do tamanho do arquivo de dados: Como cada pixel consome 1 byte (8 bits), o arquivo ocupa $$4.000.000\text{ bytes}$$. Dividindo por $$1.000.000$$ (ou $$1024^2$$ para a aproximação padrão), obtém-se aproximadamente 4 megabytes (MB).

<!-- id: q43 | tipo: multipla-escolha | habilidade: EM13CHS206 | dificuldade: dificil | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 43
Em um estudo de zoneamento de risco de escorregamento na Serra do Mar, uma prefeitura realizou a álgebra de mapas ponderada (AHP - Processo Analítico Hierárquico) integrando três camadas matriciais normalizadas de 0 a 10:
- Camada 1: Declividade ($D$), peso 0,50;
- Camada 2: Espessura do solo sobre rocha sã ($S$), peso 0,30;
- Camada 3: Densidade de cobertura vegetal arbórea ($V$), peso 0,20 (com valores invertidos, onde solo exposto = 10 e mata densa = 0).

Uma encosta ocupada irregularmente apresentou os seguintes escores: $$D = 8$$, $$S = 7$$ e $$V = 9$$. O índice de risco ponderado final calculado pelo SIG para essa encosta e a faixa correspondente de vulnerabilidade são:

a) 5,2 (Risco Moderado).
b) 6,5 (Risco Médio-Baixo).
c) 7,9 (Risco Alto).
d) 8,8 (Risco Crítico).
e) 9,4 (Risco Extremo Catastrófico).

**Gabarito:** C
**Resolução Detalhada:**
- **Etapa 1:** Estruturação da fórmula da média ponderada em álgebra de mapas:
  $$Índice de Risco = (D \times P_D) + (S \times P_S) + (V \times P_V)$$.
- **Etapa 2:** Aplicação dos valores observados e seus respectivos pesos analíticos:
  - Declividade: $$8 \times 0,50 = 4,0$$;
  - Espessura do solo: $$7 \times 0,30 = 2,1$$;
  - Cobertura vegetal (solo exposto): $$9 \times 0,20 = 1,8$$.
- **Etapa 3:** Soma dos produtos parciais calculados pelo algoritmo celular:
  $$Índice = 4,0 + 2,1 + 1,8 = 7,9$$.
- **Etapa 4:** Interpretação técnica do resultado. Em uma escala de 0 a 10, o escore 7,9 enquadra-se na classe de Risco Alto, exigindo intervenções estruturais imediatas de contenção e monitoramento da Defesa Civil.

<!-- id: q44 | tipo: multipla-escolha | habilidade: EM13CHS202 | dificuldade: dificil | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 44
Durante a análise de sobreposições territoriais no Cadastro Ambiental Rural (CAR) em uma comarca do sul do Pará, um perito florestal utilizou o comando de geoprocessamento 'Intersect' entre a camada de imóveis rurais privados cadastrados e a camada oficial de Terras Indígenas demarcadas pela Funai. O resultado revelou que uma fazenda de 10.000 hectares possui 3.500 hectares inseridos dentro da Terra Indígena. Sob o ponto de vista cartográfico e da governança territorial, esse diagnóstico demonstra que:

a) a ferramenta Intersect fundiu permanentemente as matrículas fundiárias, tornando o fazendeiro co-proprietário legal da reserva indígena.
b) os dados de satélite foram corrompidos por interferências na ionosfera, invalidando a auditoria pericial.
c) o polígono da Terra Indígena foi automaticamente reduzido em 3.500 hectares no banco de dados federal.
d) o sistema gerou uma nova camada contendo exclusivamente a área de litígio de 3.500 hectares com os atributos de ambos os registros, comprovando a invasão e grilagem sobre patrimônio público.
e) o CAR autoriza a exploração de madeira em áreas indígenas desde que o proprietário pague tributos estaduais.

**Gabarito:** D
**Resolução Detalhada:**
- **Etapa 1:** Compreensão da operação geométrica de Interseção (Intersect): O comando Intersect calcula a sobreposição espacial entre duas ou mais camadas vetoriais.
- **Etapa 2:** Comportamento das geometrias e tabelas: O algoritmo preserva exclusivamente a área geométrica compartilhada pelas feições sobrepostas, unindo os atributos descritivos de ambos os planos de informação.
- **Etapa 3:** Identificação do polígono litigioso: O resultado isola o polígono exato de 3.500 hectares que coincide espacialmente com a Terra Indígena demarcada pela Funai e o imóvel declarado no CAR.
- **Etapa 4:** Conclusão: Ao cruzar os atributos da demarcação pública com os dados do particular, o SIG materializa a prova documental e pericial inequívoca da tentativa de grilagem e apropriação indevida de patrimônio público da União.

<!-- id: q45 | tipo: multipla-escolha | habilidade: EM13CHS106 | dificuldade: dificil | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 45
Um técnico em SIG precisa calcular a densidade de focos de queimada na Amazônia Legal a partir de uma tabela de pontos coletados por sensores de satélite. Ele utiliza o método de Densidade de Kernel (*Kernel Density Estimation*). Ao configurar o algoritmo, o parâmetro fundamental que determina o raio de suavização espacial ao redor de cada foco pontual, influenciando diretamente se o mapa resultante será mais pontual ou mais generalizado, é o:

a) número de faixas espectrais do sensor de calibração.
b) azimute solar medido no instante da queima de biomassa.
c) intervalo entre curvas de nível batimétricas.
d) fator de conversão entre graus decimais e nós marítimos.
e) raio de busca ou largura de banda (*bandwidth*).

**Gabarito:** E
**Resolução Detalhada:**
- **Etapa 1:** Identificação do método estatístico espacial. A Estimativa de Densidade de Kernel calcula a densidade de eventos pontuais por unidade de área sobre uma superfície contínua regular.
- **Etapa 2:** Função do raio de busca (largura de banda / bandwidth): Esse parâmetro define a distância circular em torno de cada ponto na qual o efeito do evento se propaga matematicamente.
- **Etapa 3:** Análise do impacto cartográfico: Bandas muito estreitas produzem superfícies fragmentadas e pontiagudas ao redor de cada fogo; bandas muito largas geram superfícies excessivamente suavizadas e dispersas.
- **Etapa 4:** Conclusão técnica: A largura de banda (bandwidth) é a variável determinante para o controle da escala de generalização na modelagem de densidade por Kernel.

<!-- id: q46 | tipo: multipla-escolha | habilidade: EM13CHS106 | dificuldade: dificil | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 46
Considere a estrutura relacional de uma tabela de atributos em SIG associada a uma camada vetorial de municípios brasileiros. Se o analista necessita unir (Join) dados demográficos do Censo Demográfico do IBGE (que estão em uma planilha externa em formato CSV) com a geometria dos municípios, a condição primária obrigatória para que a junção relacional seja executada sem erros no software é a existência de:

a) um campo com o código de identificação padronizado idêntico (como o código geocódigo de 7 dígitos do IBGE) presente em ambas as tabelas.
b) uma coluna com o nome do prefeito em letras maiúsculas e sem acentuação gráfica.
c) uma fotografia aérea oblíqua de cada sede municipal anexada ao registro.
d) um mapa impresso em escala um para cinquenta mil arquivado na biblioteca municipal.
e) um mesmo número de habitantes registrado em todos os municípios do estado.

**Gabarito:** A
**Resolução Detalhada:**
- **Etapa 1:** Compreensão da operação de junção tabular (*Table Join*). A união de dados alfanuméricos externos a uma camada vetorial baseia-se na teoria dos bancos de dados relacionais.
- **Etapa 2:** Requisito de chave primária e estrangeira: Para conectar duas tabelas distintas de forma inequívoca, é indispensável a presença de um campo-chave comum (*key field*).
- **Etapa 3:** Fragilidade dos nomes de municípios: Nomes textuais sofrem com variações de grafia, abreviações, espaços e acentos (ex: São Paulo vs. Sao Paulo), gerando falhas em cascata.
- **Etapa 4:** Conclusão: O código numérico oficial do IBGE de 7 dígitos é a chave inequívoca padronizada que garante a correspondência perfeita entre a planilha do Censo e os polígonos municipais.

<!-- id: q47 | tipo: multipla-escolha | habilidade: EM13CHS206 | dificuldade: dificil | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 47
Em um projeto de restauração florestal em uma bacia hidrográfica degradada, o SIG é utilizado para priorizar o plantio de mudas em Áreas de Preservação Permanente (APP) desmatadas. Para calcular a área exata a ser restaurada, o analista deve executar a seguinte sequência de geoprocessamento:
1. Gerar os buffers legais de APP sobre a drenagem linear;
2. Cruzar a camada de buffers com a camada de uso e cobertura da terra (mapa temático de vegetação);
3. Filtrar e extrair os polígonos onde o uso atual é classificado como 'pastagem' ou 'solo exposto'.

A operação de sobreposição espacial que combina as geometrias e atributos das APPs com a camada de uso da terra, permitindo essa extração temática subsequente, é a:

a) Buffer reverso de compressão isotrópica com exclusão de atributos hidrográficos.
b) Interseção (Intersect) ou União (Union) seguida de consulta por atributos na tabela resultante.
c) Interpolação de Krigagem universal com semivariograma exponencial.
d) Classificação não supervisionada de pixels por agrupamento K-Means.
e) Deformação linear cilíndrica secante de Robinson.

**Gabarito:** B
**Resolução Detalhada:**
- **Etapa 1:** Geração da geometria de referência: O buffer produz os polígonos das faixas legais de APP em torno dos corpos hídricos.
- **Etapa 2:** Cruzamento com a cobertura da terra: Para herdar simultaneamente a condição de APP e o tipo de uso da terra, deve-se aplicar uma operação booleana geométrica como Intersect ou Union.
- **Etapa 3:** A tabela resultante conterá feições que possuem o atributo 'Pertence a APP' e o atributo 'Uso Atual' (ex: mata nativa, pasto, lavoura).
- **Etapa 4:** Extração analítica: A consulta relacional filtra os polígonos onde 'Uso Atual = Pastagem' dentro da APP, isolando a área exata a ser replantada.

<!-- id: q48 | tipo: multipla-escolha | habilidade: EM13CHS106 | dificuldade: dificil | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 48
Uma empresa de logística precisa localizar o centro de distribuição ótimo para atender cinco capitais do Centro-Sul brasileiro. Em um SIG vetorial, cada cidade é modelada como um ponto associado ao volume mensal de cargas demandado. O algoritmo de localização-alocação calcula o ponto que minimiza a soma ponderada das distâncias euclidianas ou de rede multiplicadas pela carga transportada. Esse ponto geográfico de equilíbrio ótimo é conhecido conceitualmente como:

a) nó cego de rede sem conectividade topológica.
b) vértice azimutal de convergência meridiana.
c) baricentro espacial ponderado ou centro de gravidade da demanda.
d) pixel aberrante com valor numérico de saturação.
e) foco epicentral de propagação ondulatória.

**Gabarito:** C
**Resolução Detalhada:**
- **Etapa 1:** Definição do problema de engenharia de transportes em ambiente SIG: Trata-se de uma questão clássica de localização-alocação com demanda espacialmente distribuída.
- **Etapa 2:** Equação de equilíbrio: O ponto ótimo $$(X, Y)$$ minimiza o custo total de transporte dado por $$\sum (d_i \times W_i)$$, onde $$d_i$$ é a distância até a cidade $$i$$ e $$W_i$$ é o peso da demanda.
- **Etapa 3:** Formulação matemática: As coordenadas do baricentro ponderado são obtidas pelas médias ponderadas: $$X = \frac{\sum (x_i \times W_i)}{\sum W_i}$$ e $$Y = \frac{\sum (y_i \times W_i)}{\sum W_i}$$.
- **Etapa 4:** Conclusão: O centro geométrico ponderado (baricentro espacial) é o referencial técnico utilizado para posicionar o centro de distribuição com o menor custo logístico total.

<!-- id: q49 | tipo: multipla-escolha | habilidade: EM13CHS106 | dificuldade: dificil | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 49
Em um SIG de monitoramento urbano, a taxa de criminalidade por bairro é frequentemente associada à área do polígono territorial para fins de comparação. O perigo metodológico de inferir comportamentos individuais ou relações de causa e efeito a partir de dados agregados em polígonos espaciais arbitrários (como setores censitários ou distritos policiais) é conhecido na ciência geográfica como:

a) projeção ortogonal estereográfica reversa.
b) lei universal da gravitação universal de Newton.
c) efeito Coriolis de desvio de ventos alísios.
d) Problema da Unidade de Área Modificável (MAUP) e falácia ecológica.
e) distorção de Tissot em cartas náuticas.

**Gabarito:** D
**Resolução Detalhada:**
- **Etapa 1:** Identificação da armadilha analítica em dados agregados no espaço geográfico.
- **Etapa 2:** O Efeito MAUP (*Modifiable Areal Unit Problem*): Demonstra que os coeficientes estatísticos e correlações espaciais mudam drasticamente conforme os limites das zonas de agregação são alterados ou combinados em escalas diferentes.
- **Etapa 3:** A Falácia Ecológica: Ocorre quando conclusões sobre indivíduos específicos são deduzidas incorretamente a partir de médias agregadas do polígono em que habitam.
- **Etapa 4:** Conclusão: A combinação de MAUP e falácia ecológica exige rigor metodológico ao interpretar mapas temáticos em SIG para evitar conclusões precipitadas sobre dinâmicas sociais complexas.

<!-- id: q50 | tipo: multipla-escolha | habilidade: EM13CHS206 | dificuldade: dificil | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 50
Um órgão de defesa florestal analisa um modelo digital de elevação (MDE) para mapear a susceptibilidade de florestas a incêndios espontâneos. Além da declividade, o analista extrai a camada de 'orientação de vertentes' (*Aspect*). No Hemisfério Sul, as encostas que recebem maior quantidade de radiação solar direta ao longo do ano, apresentando menor umidade no solo e maior predisposição térmica à propagação do fogo, são as vertentes voltadas para o:

a) Centro da Terra, em decorrência da curvatura gravitacional das massas continentais.
b) Sul, pois os ventos polares da Antártica aquecem a atmosfera por compressão adiabática intensa.
c) Leste exclusivamente, porque a rotação da Terra impede que a luz solar incida à tarde.
d) Oeste exclusivamente, porque a chuva ocorre somente durante a madrugada em todo o território.
e) Norte, pois a trajetória aparente do Sol permanece predominantemente inclinada ao norte no céu ao longo de todo o ano fora da faixa intertropical estreita.

**Gabarito:** E
**Resolução Detalhada:**
- **Etapa 1:** Mecânica da ferramenta de orientação de vertentes (*Aspect*): O algoritmo calcula a direção azimutal para a qual a encosta está inclinada (de 0° a 360°).
- **Etapa 2:** Movimento aparente do Sol e latitude: No Hemisfério Sul (especialmente abaixo do Trópico de Capricórnio e na maior parte do Brasil meridional e subtropical), o Sol atinge sua culminação diária no quadrante norte do horizonte celeste.
- **Etapa 3:** Balanço de radiação: Vertentes voltadas para o norte recebem insolação direta mais intensa e prolongada, o que eleva a temperatura superficial e intensifica a evapotranspiração da biomassa.
- **Etapa 4:** Conclusão: Com o solo e a matéria orgânica mais secos, as vertentes norte no Hemisfério Sul tornam-se zonas criticamente mais vulneráveis à ignição e propagação de incêndios.

<!-- id: q51 | tipo: multipla-escolha | habilidade: EM13CHS106 | dificuldade: dificil | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 51
Considere que um mapa de aptidão agrícola foi construído cruzando duas camadas matriciais booleanas (0 e 1): Aptidão Climática ($C$) e Aptidão Pedológica ($P$). O analista aplica a operação lógica 'OU' (OR), gerando a camada $R = C \text{ OR } P$. Um segundo analista contesta a metodologia, afirmando que a operação adequada deveria ser o 'E' (AND), gerando $S = C \text{ AND } P$. Comparando rigorosamente as camadas resultantes $R$ e $S$, conclui-se que:

a) a camada $R$ incluirá qualquer célula que seja climaticamente favorável mesmo com solo imprestável, superestimando as áreas agrícolas viáveis, enquanto $S$ selecionará apenas terras onde solo e clima são simultaneamente aptos.
b) a camada $R$ é muito mais restritiva que a camada $S$, apresentando uma área apta menor.
c) ambas as camadas produzirão exatamente o mesmo número de células aptas em qualquer situação matemática.
d) a camada $S$ anula completamente a produção agrícola nacional por erro de programação em Python.
e) a operação booleana OR exige que ambas as condições sejam simultaneamente verdadeiras para validar o pixel.

**Gabarito:** A
**Resolução Detalhada:**
- **Etapa 1:** Definição da tabela-verdade do operador booleano OR: Se $$C=1$$ ou $$P=1$$, a saída é 1. Apenas quando $$C=0$$ e $$P=0$$ a saída é 0.
- **Etapa 2:** Definição da tabela-verdade do operador booleano AND: A saída só é 1 se $$C=1$$ E $$P=1$$. Qualquer zero torna a saída 0.
- **Etapa 3:** Interpretação agronômica e territorial: Na modelagem com OR ($R$), áreas com clima perfeito mas rocha pura (solo inapto) seriam marcadas como agricultáveis, o que é um equívoco de planejamento grave.
- **Etapa 4:** Conclusão: A camada $R$ superestima a aptidão real ao aceitar adequação parcial, enquanto a camada $S$ garante a conformidade integrada e indispensável de ambas as variáveis ambientais.

<!-- id: q52 | tipo: multipla-escolha | habilidade: EM13CHS202 | dificuldade: dificil | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 52
No planejamento de corredores ecológicos na Mata Atlântica, o SIG utiliza algoritmos de 'Caminho de Menor Custo' (*Least Cost Path*). Esse modelo exige uma superfície de custo onde cada célula da grade recebe um valor numérico representando a resistência que o animal encontra para se deslocar. Para uma espécie de mamífero que depende estritamente de floresta densa e tem aversão a rodovias e cidades, os menores valores de resistência (custo próximo de 1) e os maiores valores de resistência (custo tendendo ao infinito) devem ser atribuídos, respectivamente, a:

a) áreas urbanas densamente povoadas e fragmentos florestais primários preservados.
b) fragmentos de floresta nativa preservada e autoestradas asfaltadas com intenso fluxo de veículos.
c) pastagens abertas sem árvores e rios navegáveis de grande largura.
d) monoculturas de eucalipto recém-plantadas e parques nacionais de proteção integral.
e) lixões municipais a céu aberto e reservas biológicas estaduais.

**Gabarito:** B
**Resolução Detalhada:**
- **Etapa 1:** Entendimento do algoritmo Least Cost Path: O método calcula o trajeto contínuo entre dois pontos que acumula o menor somatório de valores de resistência na matriz celular.
- **Etapa 2:** Comportamento ecológico da espécie-alvo: Como o animal necessita de cobertura vegetal fechada para proteção e abrigo, a floresta preservada oferece facilidade máxima de trânsito (custo mínimo de deslocamento).
- **Etapa 3:** Barreira antropogênica: Rodovias e cidades impõem risco crítico de atropelamento, fragmentação e ruído, funcionando como obstáculos intransponíveis (custo máximo ou impeditivo).
- **Etapa 4:** Conclusão: Atribui-se custo mínimo aos remanescentes florestais (facilitadores do fluxo biogênico) e custo máximo às autoestradas e áreas urbanas para desenhar o traçado mais seguro do corredor ecológico.

<!-- id: q53 | tipo: multipla-escolha | habilidade: EM13CHS106 | dificuldade: dificil | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 53
Durante a conversão de um arquivo vetorial em formato CAD (como .dwg) proveniente da secretaria de obras para um banco de dados geográfico SIG, o analista constata que todas as ruas do município foram desenhadas em coordenadas arbitrárias de tela (em torno de $$X = 500$$, $$Y = 1.000$$), sem amarração geodésica real. O procedimento técnico corretivo indispensável para integrar essas ruas à malha do IBGE sem distorções é:

a) excluir as coordenadas e desenhar todas as ruas novamente sem régua.
b) aumentar a espessura gráfica das linhas para ocultar os erros métricos.
c) a transformação afim com georreferenciamento por pontos de controle no terreno (GCPs) com ajuste por mínimos quadrados.
d) adotar a projeção cilíndrica de Peters com centro polar fixo.
e) publicar as plantas em sítios da internet sem escala cartográfica definida.

**Gabarito:** C
**Resolução Detalhada:**
- **Etapa 1:** Diagnóstico da anomalia espacial: Desenhos de engenharia civil em CAD costumam adotar sistemas de coordenadas locais ou arbitrários, desprovidos de projeção cartográfica ou datum geodésico reconhecido.
- **Etapa 2:** Método matemático de correção: A transformação geométrica afim (rotação, translação e escalonamento) ajusta o desenho local às coordenadas geodésicas reais da Terra.
- **Etapa 3:** Uso de Ground Control Points (GCPs): Coletam-se pontos homólogos inequívocos (esquinas de quadras, pontes) tanto no CAD quanto em ortofotos georreferenciadas.
- **Etapa 4:** Conclusão: O algoritmo calcula a matriz de transformação afim minimizando o erro médio quadrático (RMS), alinhando perfeitamente as feições de engenharia à base cartográfica do IBGE.

<!-- id: q54 | tipo: multipla-escolha | habilidade: EM13CHS206 | dificuldade: dificil | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 54
Em um estudo de hidrologia urbana em SIG, um engenheiro ambiental analisa o impacto da impermeabilização do solo sobre o coeficiente de escoamento superficial (*Runoff*). Ele calcula que, antes da expansão imobiliária, uma bacia de 10 quilômetros quadrados possuía 80% de mata nativa (coeficiente de escoamento $$C_1 = 0,20$$) e 20% de pastagem ($$C_2 = 0,40$$). Após a urbanização desordenada, a bacia passou a ter 70% de área asfaltada/construída ($$C_3 = 0,85$$) e apenas 30% de áreas verdes remanescentes ($$C_4 = 0,25$$). O coeficiente médio ponderado de escoamento superficial da bacia antes e depois da urbanização foi, respectivamente, de:

a) 0,15 e 0,95.
b) 0,30 e 0,55.
c) 0,45 e 0,80.
d) 0,24 e 0,67.
e) 0,50 e 0,72.

**Gabarito:** D
**Resolução Detalhada:**
- **Etapa 1:** Cálculo do coeficiente de escoamento médio ponderado original (cenário pré-ocupação):
  $$C_{original} = (0,80 \times 0,20) + (0,20 \times 0,40) = 0,16 + 0,08 = 0,24$$.
- **Etapa 2:** Cálculo do coeficiente de escoamento médio ponderado após a urbanização:
  $$C_{urbanizado} = (0,70 \times 0,85) + (0,30 \times 0,25) = 0,595 + 0,075 = 0,67$$.
- **Etapa 3:** Comparação hidrológica: O coeficiente de escoamento quase triplicou (subiu de 0,24 para 0,67), o que significa que 67% de toda a água da chuva escoa instantaneamente para as calhas dos rios urbanos.
- **Etapa 4:** Conclusão: O modelo em SIG quantifica precisamente os índices de 0,24 (antes) e 0,67 (depois), demonstrando a gênese técnica das enchentes urbanas catastróficas em bacias impermeabilizadas.

<!-- id: q55 | tipo: multipla-escolha | habilidade: EM13CHS106 | dificuldade: dificil | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 55
No processamento digital de imagens de relevo em SIG, o filtro de sombreamento de relevo (*Hillshade*) gera uma representação visual tridimensional altamente intuitiva da topografia. Para que o relevo sombreado não produza a ilusão de ótica conhecida como 'pseudorrelevo' (onde vales profundos parecem cristas e montanhas parecem buracos), a convenção cartográfica universal estabelece que a fonte hipotética de luz solar deve ser posicionada no quadrante:

a) Sudeste (azimute 135° e elevação 45°).
b) Sudoeste (azimute 225° e elevação 30°).
c) Nordeste (azimute 45° e elevação 60°).
d) Sul exato (azimute 180° e elevação 90°).
e) Noroeste (azimute 315° e elevação 45°).

**Gabarito:** E
**Resolução Detalhada:**
- **Etapa 1:** Origem perceptiva do fenômeno: O cérebro humano está condicionado psicologicamente a interpretar sombras projetadas na parte inferior direita dos objetos como indício de elevação, pressupondo luz vinda do topo esquerdo.
- **Etapa 2:** O problema do pseudorrelevo: Se a fonte de iluminação em cartas topográficas for colocada a sudeste ou sul, a inversão das sombras faz o cérebro enxergar os fundos de vale como cristas montanhosas invertidas.
- **Etapa 3:** A convenção cartográfica clássica: Desde o início da cartografia de relevo sombreado, consagrou-se a iluminação artificial a partir do quadrante noroeste (azimute típico de 315° e ângulo de elevação em torno de 45°).
- **Etapa 4:** Conclusão: O posicionamento a noroeste garante que as cristas e escarpas sejam interpretadas com máxima fidelidade geomorfológica pelo observador sem inversão perceptual.

<!-- id: q56 | tipo: multipla-escolha | habilidade: EM13CHS202 | dificuldade: dificil | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 56
A detecção de mudanças (*Change Detection*) na cobertura florestal do Cerrado em ambiente SIG combina duas matrizes de classificação temática de uso do solo de anos distintos (2015 e 2025). As classes são codificadas numericamente: 1 = Floresta Nativa, 2 = Pastagem, 3 = Agricultura e 4 = Área Urbana. Para gerar uma matriz de transição onde cada célula revele simultaneamente a classe antiga e a classe nova sem ambiguidade matemática, o analista deve aplicar a seguinte equação de álgebra de mapas:

a) Matriz de Transição = (Classe 2015 × 100) + Classe 2025.
b) Matriz de Transição = Classe 2015 / Classe 2025.
c) Matriz de Transição = Classe 2015 + Classe 2025.
d) Matriz de Transição = Raiz Quadrada de (Classe 2015 - Classe 2025).
e) Matriz de Transição = Tangente de (Classe 2015 × Classe 2025).

**Gabarito:** A
**Resolução Detalhada:**
- **Etapa 1:** O desafio da matriz de transição espacial: Se operarmos por simples adição ($$1 + 2 = 3$$ e $$2 + 1 = 3$$), perde-se o sentido da mudança temporal (não se saberia se floresta virou pastagem ou se pastagem virou floresta).
- **Etapa 2:** Multiplicação por base decimal: Multiplicar a classe antiga por 10 ou 100 cria um dígito isolado para o ano base.
- **Etapa 3:** Exemplo prático da equação:
  - Floresta (1) que virou Agricultura (3): $$(1 \times 100) + 3 = 103$$;
  - Pastagem (2) que virou Agricultura (3): $$(2 \times 100) + 3 = 203$$;
  - Floresta (1) inalterada: $$(1 \times 100) + 1 = 101$$.
- **Etapa 4:** Conclusão: A fórmula $$(Classe\_2015 \times 100) + Classe\_2025$$ codifica com precisão unívoca tanto o estado inicial quanto o final de cada célula na grade matricial.

<!-- id: q57 | tipo: multipla-escolha | habilidade: EM13CHS106 | dificuldade: dificil | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 57
Durante a execução de uma análise geoestatística de contaminação de águas subterrâneas por metais pesados em uma bacia hidrográfica, o analista constrói um 'semivariograma experimental' a partir de poços de monitoramento. O semivariograma apresenta três componentes estruturais fundamentais: o Efeito Pepita (*Nugget*), o Patamar (*Sill*) e o Alcance (*Range*). O parâmetro que estabelece a distância geográfica limite a partir da qual as amostras deixam de ter dependência espacial entre si é o:

a) Efeito Pepita, que quantifica os erros de medição instrumental em laboratório.
b) Alcance (Range), que determina o raio de autocorrelação espacial entre os pontos coletados.
c) Patamar (Sill), que representa a variância total a priori de todos os poços da bacia.
d) Desvio padrão amostral dos valores extremos sem correção barométrica.
e) Gradiente hidráulico descendente da calha fluvial principal.

**Gabarito:** B
**Resolução Detalhada:**
- **Etapa 1:** Fundamentos da geoestatística: O semivariograma modela a autocorrelação espacial calculando a semivariância entre pares de pontos em função da distância que os separa.
- **Etapa 2:** Efeito Pepita (*Nugget*): Representa a descontinuidade na origem, refletindo erros de amostragem ou variações espaciais em distâncias menores que a menor distância entre poços.
- **Etapa 3:** Patamar (*Sill*): É o valor em que a semivariância se estabiliza, igualando-se à variância total dos dados.
- **Etapa 4:** Alcance (*Range*): É a distância no eixo horizontal correspondente ao ponto onde a curva atinge o patamar. Para distâncias superiores ao Alcance, não há mais correlação espacial entre as amostras.

<!-- id: q58 | tipo: multipla-escolha | habilidade: EM13CHS206 | dificuldade: dificil | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 58
Em um projeto de zoneamento ambiental municipal, um analista precisa identificar as áreas que devem ser desapropriadas para preservação estrita. Ele dispõe de duas camadas vetoriais poligonais: a Camada A (Áreas com Declividade > 30%) e a Camada B (Áreas com Solos Raso/Litólicos). O município determina que a desapropriação deve ocorrer se o terreno apresentar declividade superior a 30% OU solo raso, mas terrenos que apresentem AMBAS as condições simultaneamente já foram desapropriados em decreto anterior e não devem ser incluídos na nova lista. Na álgebra booleana de conjuntos em SIG, a operação booleana que atende com exatidão a esse mandamento legal é o:

a) NÃO (NOT), que apaga permanentemente as tabelas de atributos de ambas as camadas.
b) E (AND), que seleciona apenas os terrenos que possuem ambas as características concomitantemente.
c) OU Exclusivo (XOR), que seleciona os elementos que pertencem exclusivamente a um dos conjuntos, excluindo a interseção mútua.
d) UNIÃO COMPLETA (OR), que engloba todas as áreas sem subtrair a interseção pretérita.
e) INTERSECT clássico, que extrai unicamente as porções compartilhadas no espaço.

**Gabarito:** C
**Resolução Detalhada:**
- **Etapa 1:** Tradução da regra jurídica para a lógica formal de conjuntos: Deseja-se $$(A \text{ OU } B)$$ subtraindo-se $$(A \text{ E } B)$$.
- **Etapa 2:** Definição da tabela-verdade do operador XOR (Disjunção Exclusiva):
  - Apenas $$A$$ verdadeiro $$\rightarrow$$ Saída 1;
  - Apenas $$B$$ verdadeiro $$\rightarrow$$ Saída 1;
  - Ambos verdadeiros ($$A$$ e $$B$$) $$\rightarrow$$ Saída 0;
  - Ambos falsos $$\rightarrow$$ Saída 0.
- **Etapa 3:** Análise territorial: Os terrenos com apenas alta declividade entram; os terrenos com apenas solo raso entram; os terrenos com ambas as condições (já desapropriados) são filtrados para fora.
- **Etapa 4:** Conclusão: A operação booleana de 'Diferença Simétrica' ou 'OU Exclusivo' (XOR) modela perfeitamente o requisito da legislação municipal.

<!-- id: q59 | tipo: multipla-escolha | habilidade: EM13CHS106 | dificuldade: dificil | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 59
Ao exportar um mapa coroplético de desigualdade socioespacial municipal para publicação em formato vetorial SVG na internet, o cartógrafo percebe que o arquivo ficou excessivamente pesado (mais de 50 megabytes), travando os navegadores dos usuários devido ao número colossal de vértices das divisas estaduais e litorâneas. O algoritmo matemático clássico em SIG utilizado para simplificar e generalizar linhas e polígonos, reduzindo drasticamente o número de vértices enquanto preserva o formato essencial da feição dentro de uma tolerância métrica ($$\epsilon$$), é o:

a) transformação rápida de Fourier para sinais sismológicos profundos.
b) algoritmo de compressão de áudio MP3.
c) método de equações diferenciais polinomiais para equações diferenciais orbitais.
d) algoritmo de simplificação vetorial por tolerância métrica.
e) cálculo da constante cosmológica de Einstein.

**Gabarito:** D
**Resolução Detalhada:**
- **Etapa 1:** O problema da generalização cartográfica digital: Polígonos de alta precisão métrica contêm centenas de milhares de nós que são imperceptíveis em telas de resolução padrão ou escalas pequenas.
- **Etapa 2:** Funcionamento do algoritmo de simplificação vetorial por tolerância métrica: O algoritmo traça uma linha reta entre o ponto inicial e o final de um segmento e calcula a distância perpendicular de todos os pontos intermediários até essa linha.
- **Etapa 3:** Ponto de corte pela tolerância $$\epsilon$$: Pontos cuja distância perpendicular for menor que $$\epsilon$$ são descartados; se a maior distância exceder $$\epsilon$$, o vértice correspondente é mantido e o segmento é subdividido recursivamente.
- **Etapa 4:** Conclusão: O algoritmo de simplificação vetorial por tolerância métrica é a referência universal em SIG para simplificação geométrica de contornos vetoriais, reduzindo drasticamente o peso dos arquivos sem desfigurar o desenho territorial.

<!-- id: q60 | tipo: multipla-escolha | habilidade: EM13CHS106 | dificuldade: dificil | objeto: sistemas-informacoes-geograficas-sig -->
### Questão 60
Considere o seguinte cenário em um SIG governamental: um analista recebe uma camada vetorial de rodovias em coordenadas UTM (Zona 23 Sul, Datum WGS 84) e precisa sobrepô-la a uma camada municipal em coordenadas Geográficas decimais (Latitude/Longitude, Datum SIRGAS 2000). Se o software não realizar a reprojeção 'on the fly' (em tempo real) de forma correta, o resultado visível e técnico na tela do computador será:

a) o sistema operacional do computador será bloqueado por violação de patentes internacionais.
b) as rodovias serão automaticamente duplicadas e impressas em folhas de papel térmico na impressora da sala.
c) os dados de satélite sofrerão alteração na órbita, atrasando a previsão meteorológica regional.
d) os polígonos municipais se transformarão espontaneamente em círculos perfeitos de raio igual a cem metros.
e) as duas camadas não coincidirão visualmente, pois as coordenadas UTM (expressas em centenas de milhares de metros, ex: X = 350.000 m) serão interpretadas erroneamente como graus de longitude, jogando a rodovia para fora da Terra.

**Gabarito:** E
**Resolução Detalhada:**
- **Etapa 1:** Compreensão das ordens de grandeza dos sistemas de coordenadas:
  - Coordenadas geográficas: expressas em graus decimais (latitude entre -90° e +90°, longitude entre -180° e +180°);
  - Coordenadas planas UTM: expressas em metros métricos (este/falso leste de 500.000 m e norte variando até 10.000.000 m).
- **Etapa 2:** Consequência da ausência de reprojeção: Se o sistema tentar plotar um valor de X como 350.000 em uma tela cujo eixo de longitude varia apenas de -180 a +180, a feição será projetada a milhares de ordens de magnitude de distância.
- **Etapa 3:** A incompatibilidade de Datum (WGS 84 vs. SIRGAS 2000): Embora a discrepância entre WGS 84 e SIRGAS 2000 seja centimétrica na prática, a confusão entre metros UTM e graus geográficos inviabiliza completamente a sobreposição.
- **Etapa 4:** Conclusão: O desalinhamento espacial catastrófico ocorre porque o software projeta valores numéricos de magnitude métrica em eixos parametrizados em graus angulares.

## Referências

- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**: Ensino Médio. Brasília: MEC, 2018.
- BURROUGH, Peter A.; McDONNELL, Rachael A. **Principles of Geographical Information Systems**. Oxford: Oxford University Press, 1998.
- CÂMARA, Gilberto; DAVIS, Clodoveu; MONTEIRO, Antônio Miguel Vieira. **Introdução à Ciência da Geoinformação**. São José dos Campos: INPE, 2001.
- FITZ, Paulo Roberto. **Geoprocessamento sem Complicação**. São Paulo: Oficina de Textos, 2008.
- LONGLEY, Paul A.; GOODCHILD, Michael F.; MAGUIRE, David J.; RHIND, David W. **Sistemas e Ciência da Informação Geográfica**. 3. ed. Porto Alegre: Bookman, 2013.
- SILVA, Ardemirio de Barros. **Sistemas de Informações Geo-referenciadas: conceitos e fundamentos**. Campinas: Editora da Unicamp, 2003.
- TOMLIN, C. Dana. **Geographic Information Systems and Cartographic Modeling**. Englewood Cliffs: Prentice Hall, 1990.

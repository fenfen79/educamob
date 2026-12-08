# -*- coding: utf-8 -*-
"""
Gerador da Lista de Exercícios - 9º Ano - Ciências - Capítulo 12
Objeto de Conhecimento: Preservação da biodiversidade e unidades de conservação
Habilidade BNCC: EF09CI12
Total: 60 questões (20 básicas, 20 intermediárias, 20 difíceis)
"""

import sys

def main():
    questoes_basicas = [
        # 1
        ("Qual é o conceito amplo e abrangente de biodiversidade reconhecido pela biologia da conservação moderna?",
         ["A variedade da vida em todos os seus níveis de organização, abrangendo a diversidade genética, a diversidade de espécies e a diversidade de ecossistemas.",
          "A contagem numérica exclusiva de animais vertebrados carnívoros presentes em uma floresta.",
          "A quantidade de madeira comercializável que pode ser extraída anualmente de uma plantação de eucalipto.",
          "O número de espécies de peixes marinhos capturados pela frota de pesca industrial.",
          "A soma de todos os microrganismos patogênicos causadores de doenças infecciosas no gado."],
         "A",
         "A biodiversidade compreende a variabilidade genética intrínseca, a riqueza de espécies e a variedade de ecossistemas na biosfera."),

        # 2
        ("Qual nível biológico da biodiversidade refere-se à variabilidade de genes e alelos existente entre os indivíduos de uma mesma espécie ou população?",
         ["Diversidade genética.",
          "Diversidade ecossistêmica.",
          "Diversidade taxonômica de filos.",
          "Diversidade de biomas continentais.",
          "Diversidade de estratos sedimentares."],
         "A",
         "A diversidade genética expressa o polimorfismo alélico dentro de uma população, fornecendo matéria-prima adaptativa contra mudanças ambientais."),

        # 3
        ("Como se denominam os múltiplos benefícios vitais diretos e indiretos que os ecossistemas naturais saudáveis fornecem gratuitamente para a sustentação da sociedade e economia humana?",
         ["Serviços ecossistêmicos (ou serviços ambientais).",
          "Recursos minerais esgotáveis.",
          "Créditos de carbono especulativos.",
          "Bens de capital manufaturados.",
          "Receitas fiscais governamentais."],
         "A",
         "Serviços ecossistêmicos são as funções e processos ecológicos da natureza que sustentam a vida humana (água, regulação climática, polinização)."),

        # 4
        ("O fornecimento direto de água doce potável, alimentos, plantas medicinais e matérias-primas vegetais pela natureza classifica-se em qual categoria de serviço ecossistêmico?",
         ["Serviços de provisão.",
          "Serviços de suporte.",
          "Serviços culturais.",
          "Serviços de amortecimento sísmico.",
          "Serviços tributários municipais."],
         "A",
         "Serviços de provisão são os bens materiais diretos obtidos dos ecossistemas (alimentos, água potável, fibras, fitoterápicos)."),

        # 5
        ("A regulação do clima regional e global pelos 'rios voadores' da Amazônia, a polinização de plantações agrícolas por abelhas e a retenção de enchentes por matas ciliares são:",
         ["Serviços de regulação.",
          "Serviços de provisão mineral.",
          "Serviços exclusivamente culturais de lazer.",
          "Atividades industriais subsidiadas.",
          "Serviços de transporte aquaviário."],
         "A",
         "Serviços de regulação compreendem a modulação do clima, purificação da água, controle biológico de pragas e polinização agrícola."),

        # 6
        ("Qual é o único bioma terrestre exclusivo do Brasil, cuja flora e fauna são hiperadaptadas ao clima semiárido e a secas prolongadas?",
         ["Caatinga.",
          "Cerrado.",
          "Mata Atlântica.",
          "Pantanal.",
          "Pampa."],
         "A",
         "A Caatinga é um bioma 100% brasileiro, abrigando endemismos notáveis adaptados ao semiárido com folhas xerofíticas e caules suculentos."),

        # 7
        ("Qual bioma brasileiro é considerado a savana com maior biodiversidade vegetal do planeta e é frequentemente denominado o 'berço das águas' do Brasil por abrigar nascentes estratégicas?",
         ["Cerrado.",
          "Pampa.",
          "Caatinga.",
          "Pantanal.",
          "Mata das Araucárias."],
         "A",
         "O Cerrado abriga nascentes de 8 das 12 principais bacias hidrográficas do Brasil (incluindo São Francisco, Paraná e Tocantins/Araguaia)."),

        # 8
        ("Qual bioma brasileiro, caracterizado por planícies alagáveis contínuas que passam por ciclos anuais de cheia e vazante, abriga a maior concentração de fauna aquática e aves pantaneiras da América do Sul?",
         ["Pantanal.",
          "Cerrado.",
          "Pampa gaúcho.",
          "Caatinga sertaneja.",
          "Floresta de Cocais."],
         "A",
         "O Pantanal é a maior planície de inundação contínua de água doce do mundo, com excepcional densidade de jacarés, capivaras e aves aquáticas."),

        # 9
        ("De acordo com os critérios internacionais do ecólogo Norman Myers, o que define formalmente um Hotspot de Biodiversidade global?",
         ["Conter pelo menos 1.500 espécies de plantas vasculares endêmicas e já ter perdido pelo menos 70% de sua cobertura vegetal nativa original.",
          "Ser um local onde a temperatura média do ar permanece acima de 40 graus Celsius o ano inteiro.",
          "Apresentar intensa atividade vulcânica com gêiseres de enxofre em erupção.",
          "Ser uma floresta onde a caça esportiva de mamíferos é permitida legalmente sem restrições.",
          "Possuir exclusivamente espécies marinhas de corais e algas calcárias sem vegetação terrestre."],
         "A",
         "Hotspot combina alta riqueza com alto endemismo vegetal (>= 1.500 espécies exclusivas) e ameaça crítica (perda de >= 70% da área original)."),

        # 10
        ("Quais são os dois biomas brasileiros formalmente classificados pela ciência internacional como Hotspots globais de biodiversidade em virtude de sua alta riqueza biológica e extremo grau de devastação?",
         ["Mata Atlântica e Cerrado.",
          "Amazônia e Pantanal.",
          "Caatinga e Pampa.",
          "Floresta Nacional do Tapajós e Manguezal de Santos.",
          "Restinga litorânea e Dunas de Natal."],
         "A",
         "A Mata Atlântica e o Cerrado preenchem os critérios de Hotspots internacionais por abrigarem milhares de espécies endêmicas e terem sofrido destruição severa."),

        # 11
        ("No acrônimo internacional HIPPO, que resume as cinco principais causas antrópicas da crise global de extinção das espécies, a letra H refere-se a:",
         ["Habitat loss (destruição, degradação e fragmentação de hábitats naturais).",
          "Human intelligence (aumento da capacidade científica humana).",
          "Heat waves (ondas de calor geotérmico do manto terrestre).",
          "Hydraulic energy (construção de rodas d'água artesanais).",
          "Herbicide storage (depósito de pesticidas em galpões industriais)."],
         "A",
         "Habitat loss (perda e fragmentação de hábitats) é estatisticamente a principal causa primária de extinção de espécies no planeta."),

        # 12
        ("Como se define uma espécie exótica invasora no contexto ecológico?",
         ["Uma espécie introduzida fora de sua área geográfica natural que se adapta, prolifera descontroladamente e ameaça espécies nativas por falta de predadores naturais.",
          "Um animal selvagem que foge momentaneamente do zoológico para passear em parques municipais.",
          "Uma planta nativa que floresce duas vezes durante a mesma estação chuvosa anual.",
          "Uma bactéria benéfica utilizada na fabricação artesanal de queijos e iogurtes.",
          "Uma ave migratória que cruza oceanos e retorna anualmente ao seu ninho de origem."],
         "A",
         "Espécies invasoras proliferam sem controle por ausência de predadores ou competidores locais, dizimando espécies nativas e desequilibrando cadeias tróficas."),

        # 13
        ("Qual espécie exótica de molusco bivalve asiático, introduzida acidentalmente nas bacias hidrográficas brasileiras por água de lastro de navios cargueiros, incrusta em turbinas de hidrelétricas e compete com a fauna nativa?",
         ["Mexilhão-dourado (Limnoperna fortunei).",
          "Caracol-gigante-africano.",
          "Ostra perlífera do Pacífico.",
          "Polvo de anéis azuis.",
          "Lula gigante abissal."],
         "A",
         "O mexilhão-dourado é uma praga invasora asiática em rios do Prata, Paraná e São Francisco, entupindo tubulações e turbinas de usinas hidrelétricas."),

        # 14
        ("Qual predador marinho carnívoro venenoso originário dos oceanos Índico e Pacífico foi recentemente introduzido na costa brasileira e nos recifes de corais, ameaçando alevinos de espécies comerciais nativas?",
         ["Peixe-leão (Pterois volitans).",
          "Tubarão-baleia gigante.",
          "Cavalo-marinho rajado.",
          "Peixe-palhaço do mar vermelho.",
          "Badejo quadrado da restinga."],
         "A",
         "O peixe-leão é um predador voraz invasor com espinhos venenosos que devora pequenos peixes recifais nativos na costa brasileira."),

        # 15
        ("Qual lei federal brasileira, sancionada no ano 2000, regulamentou o Artigo 225 da Constituição Federal e instituiu o Sistema Nacional de Unidades de Conservação da Natureza (SNUC)?",
         ["Lei nº 9.985/2000.",
          "Lei de Diretrizes e Bases da Educação (LDB).",
          "Estatuto da Criança e do Adolescente (ECA).",
          "Código de Trânsito Brasileiro (CTB).",
          "Lei das Sociedades Anônimas."],
         "A",
         "A Lei Federal nº 9.985/2000 instituiu o SNUC, estabelecendo critérios e normas para a criação e gestão de Unidades de Conservação no Brasil."),

        # 16
        ("Em quais duas grandes categorias com objetivos de manejo distintos o SNUC subdivide todas as Unidades de Conservação no Brasil?",
         ["Unidades de Proteção Integral e Unidades de Uso Sustentável.",
          "Unidades de Caça Esportiva e Unidades de Pesca Noturna.",
          "Unidades de Monocultura Florestal e Unidades de Mineração Pesada.",
          "Unidades Militares de Fronteira e Unidades de Turismo Urbano.",
          "Unidades de Piscicultura Fechada e Parques de Diversões Aquáticos."],
         "A",
         "O SNUC divide as UCs em duas categorias fundamentais: Proteção Integral (preservação estrita) e Uso Sustentável (conservação com manejo sustentável)."),

        # 17
        ("Qual é a característica essencial que define uma Unidade de Proteção Integral no âmbito da legislação brasileira?",
         ["Manter a natureza intacta sem exploração direta de recursos, sendo admitido apenas o uso indireto (como pesquisa científica, educação ambiental e ecoturismo regrado).",
          "Permitir a instalação de indústrias petroquímicas desde que construam chaminés altas.",
          "Autorizar a derrubada de 80% das árvores para criação de gado de corte confinado.",
          "Liberar a caça esportiva de onças-pintadas e tamanduás aos fins de semana.",
          "Funcionar como depósito de resíduos sólidos e aterro sanitário metropolitano."],
         "A",
         "Unidades de Proteção Integral proíbem a extração ou consumo direto de recursos naturais, permitindo apenas uso indireto (turismo, pesquisa)."),

        # 18
        ("Qual dos seguintes tipos de Unidades de Conservação pertence obrigatoriamente ao grupo de Proteção Integral do SNUC?",
         ["Parque Nacional (PARNA).",
          "Área de Proteção Ambiental (APA).",
          "Reserva Extrativista (RESEX).",
          "Floresta Nacional (FLONA).",
          "Reserva de Desenvolvimento Sustentável (RDS)."],
         "A",
         "O Parque Nacional é uma categoria de Proteção Integral voltada à preservação de ecossistemas de grande relevância e ao turismo ecológico sustentável."),

        # 19
        ("Qual é o objetivo principal das Unidades de Conservação do grupo de Uso Sustentável segundo a Lei do SNUC?",
         ["Conciliar a conservação da natureza com o uso sustentável de parcela dos recursos naturais, valorizando as populações tradicionais e seus saberes.",
          "Erradicar toda e qualquer presença humana da floresta através de desapropriação forçada.",
          "Permitir a queima anual da vegetação nativa para expansão de cana-de-açúcar.",
          "Construir rodovias expressas asfaltadas cortando o centro de manguezais costeiros.",
          "Transferir a propriedade da floresta para empresas multinacionais de celulose."],
         "A",
         "Unidades de Uso Sustentável visam compatibilizar a conservação com o uso direto regulado de recursos e a permanência de comunidades tradicionais."),

        # 20
        ("As Reservas Extrativistas (RESEX), como a célebre RESEX Chico Mendes no Acre, foram criadas historicamente com a finalidade precípua de:",
         ["Assegurar a posse coletiva da terra e os meios de vida sustentáveis a populações extrativistas tradicionais (como seringueiros e castanheiros) que protegem a floresta em pé.",
          "Construir pistas de pouso clandestinas para garimpo de ouro aluvionar.",
          "Substituir a floresta amazônica por plantações intensivas de soja transgênica.",
          "Isolar os indígenas em aldeias fechadas sem acesso a serviços de saúde ou educação.",
          "Estimular a exportação predatória de toras brutas de madeira nobre para outros continentes."],
         "A",
         "A RESEX assegura a sustentabilidade e a sobrevivência de populações tradicionais (seringueiros, castanheiros, ribeirinhos) que usam a floresta sem destruí-la.")
    ]

    questoes_intermediarias = [
        # 21
        ("Uma prefeitura planeja recuperar a vegetação degradada de uma serra municipal que abastece os mananciais hídricos da cidade. Um assessor sugere plantar uma floresta homogênea de eucalipto ou pinus por apresentarem crescimento rápido. Sob o ponto de vista da biologia da conservação e dos serviços ecossistêmicos, por que essa proposta é tecnicamente equivocada?",
         ["Monoculturas de árvores exóticas não reconstituem a teia trófica nativa, não fornecem frutos à fauna local e consomem grandes volumes de água do lençol freático, exigindo-se o plantio diversificado de dezenas de espécies nativas locais do bioma.",
          "Porque os pinus atraem descargas elétricas de raios durante as tempestades de verão.",
          "Porque o eucalipto transforma o oxigênio da atmosfera em gás metano combustível.",
          "Porque as folhas de árvores exóticas transmitem febre amarela para os moradores da cidade.",
          "Porque qualquer árvore plantada pelo ser humano morre antes de atingir dois metros de altura."],
         "A",
         "Monoculturas exóticas formam 'desertos verdes' pobres em biodiversidade e ressecam bacias; restauração efetiva requer matriz diversa de espécies nativas."),

        # 22
        ("Qual é a distinção fundamental de regime de visitação pública e objetivos entre uma Estação Ecológica (ESEC) e um Parque Nacional (PARNA), ambos enquadrados como unidades de Proteção Integral do SNUC?",
         ["A Estação Ecológica tem visitação pública estritamente proibida, sendo destinada exclusivamente à preservação da natureza e pesquisas científicas; o Parque Nacional tem como objetivo expresso conciliar a preservação com a recreação, ecoturismo e educação ambiental pública.",
          "No Parque Nacional é permitida a extração de madeira e na Estação Ecológica é permitida a caça esportiva.",
          "A Estação Ecológica é administrada por mineradoras privadas e o Parque Nacional por cooperativas de pescadores.",
          "Não há qualquer distinção, sendo nomes perfeitamente sinônimos na legislação brasileira.",
          "O Parque Nacional só pode ser criado em ilhas fluviais e a Estação Ecológica apenas no topo de cordilheiras."],
         "A",
         "ESECs e REBIOs vedam visitação recreativa pública (admitindo apenas cientistas em pesquisa); Parques incentivam o turismo ecológico e recreação em contato com a natureza."),

        # 23
        ("Em 1861, o imperador Dom Pedro II decretou a desapropriação de fazendas de café degradadas e ordenou o reflorestamento manual com mais de cem mil mudas nativas da Mata Atlântica das encostas da serra carioca para proteger as nascentes de água doce que abasteciam o Rio de Janeiro. Essa área protegida histórica corresponde hoje a qual Unidade de Conservação federal?",
         ["Parque Nacional da Tijuca.",
          "Parque Nacional do Iguaçu.",
          "Estação Ecológica do Taim.",
          "Reserva Biológica de Poço das Antas.",
          "Área de Proteção Ambiental de Petrópolis."],
         "A",
         "O replantio pioneiro ordenado por D. Pedro II recuperou as nascentes e o microclima carioca, formando o atual Parque Nacional da Tijuca."),

        # 24
        ("Por que a fragmentação de hábitats — como a abertura de estradas que cortam uma floresta contínua em pequenas 'ilhas de mata' isoladas — provoca uma acentuada perda de diversidade biológica mesmo que a área total de árvores não seja totalmente destruída?",
         ["A fragmentação isola populações em grupos pequenos (intensificando a deriva genética e endogamia) e amplifica o danoso 'Efeito de Borda', ressecando as margens da mata e expondo a fauna a predadores, ventos e atropelamentos.",
          "As árvores isoladas deixam de realizar fotossíntese por falta de sombra mútua.",
          "Os pássaros esquecem as rotas migratórias quando avistam faixas de asfalto cinzento.",
          "O solo das margens de floresta perde sua gravidade fazendo com que as folhas flutuem no ar.",
          "Os animais silvestres aprendem a comer lixo urbano e se recusam a retornar para a mata."],
         "A",
         "O efeito de borda desidrata a vegetação periférica e a divisão física isola populações, limitando o fluxo gênico e aumentando a mortalidade por atropelamento."),

        # 25
        ("Dados oficiais do monitoramento por satélite do Instituto Nacional de Pesquisas Espaciais (INPE) e estudos socioambientais comprovam que as Terras Indígenas demarcadas e as Reservas Extrativistas apresentam as menores taxas históricas de desmatamento da Amazônia e do Cerrado. Esse fato comprova cientificamente que:",
         ["A conservação da biodiversidade atinge máxima eficiência quando integrada ao reconhecimento territorial e à valorização dos saberes e modos de vida das populações tradicionais originárias.",
          "As florestas tropicais se preservam sozinhas sem qualquer necessidade de fiscalização pública ou demarcação legal.",
          "Os povos indígenas não utilizam nenhum recurso vegetal ou animal para sua alimentação diária.",
          "O desmatamento na Amazônia é provocado exclusivamente por fatores climáticos solares.",
          "As áreas demarcadas são inacessíveis porque estão localizadas no alto de geleiras polares."],
         "A",
         "Comunidades tradicionais e povos originários praticam manejo de baixo impacto e fiscalizam ativamente suas terras contra invasores, sendo barreiras eficazes contra o desmatamento."),

        # 26
        ("Uma Área de Proteção Ambiental (APA) é uma Unidade de Conservação de Uso Sustentável bastante ampla, que geralmente abrange terras públicas e grandes extensões de propriedades rurais privadas habitadas. Em uma APA, a gestão territorial estabelece regras para:",
         ["Zoneamento ecológico-econômico que regula o uso do solo, ocupação urbana e atividades produtivas, protegendo os mananciais e a fauna sem desapropriar compulsoriamente os proprietários legítimos.",
          "Proibir a presença de seres humanos em todo o perímetro delimitado pelo mapa.",
          "Derrubar todas as árvores para construção obrigatória de condomínios fechados horizontais.",
          "Isentar as indústrias instaladas de qualquer licenciamento ou fiscalização ambiental.",
          "Substituir o Código Florestal brasileiro por acordos verbais informais entre vizinhos."],
         "A",
         "A APA concilia ocupação humana e atividades econômicas com a proteção da paisagem e mananciais através de zoneamento e plano de manejo, sem desapropriação geral de terras privadas."),

        # 27
        ("Qual é a definição de uma Reserva Particular do Patrimônio Natural (RPPN) e como ela se insere na estratégia nacional de conservação do SNUC?",
         ["Uma unidade de conservação de Uso Sustentável criada voluntariamente por iniciativa do proprietário em terra privada, gravada com perpetuidade na matrícula do imóvel para preservar a biodiversidade nativa.",
          "Um terreno de propriedade do governo federal cedido gratuitamente para empresas mineradoras.",
          "Uma chácara de recreio familiar onde é permitida a caça esportiva de aves silvestres.",
          "Uma fazenda estatal utilizada exclusivamente para testes de agrotóxicos químicos industriais.",
          "Um lote urbano desocupado destinado à especulação imobiliária sem vegetação."],
         "A",
         "A RPPN é criada por ato voluntário do proprietário rural, que preserva formalmente a floresta em caráter perpétuo na escritura do imóvel, recebendo isenção de ITR."),

        # 28
        ("O capim-braquiária (Urochloa spp.), originário da África e amplamente introduzido no Brasil como pastagem para pecuária bovina, escapou dos pastos e invadiu áreas nativas do Cerrado. Por que essa espécie invasora representa uma grave ameaça à flora e fauna nativas desse bioma?",
         ["A braquiarinha forma tapetes densos que bloqueiam a germinação de sementes nativas, sufocam herbáceas e gramíneas do Cerrado e acumulam biomassa seca que alimenta incêndios florestais devastadores de alta intensidade.",
          "O capim produz toxinas gasosas que dissolvem as raízes das árvores frutíferas vizinhas.",
          "A planta atrai morcegos hematófagos gigantes que transmitem doenças aos pássaros campestres.",
          "As raízes da braquiária congelam a água do subsolo impedindo que os rios fluam na seca.",
          "O capim converte o solo do Cerrado em blocos compactos de pedra sabão impermeável."],
         "A",
         "A braquiária compete deslealmente com a flora rasteira do Cerrado por luz e nutrientes e atua como combustível de alta inflamabilidade nas queimadas sazonais."),

        # 29
        ("O conceito biogeográfico de 'Efeito de Borda' refere-se às alterações microclimáticas e biológicas que ocorrem na fronteira entre um fragmento florestal e uma área aberta desmatada (como um pasto ou rodovia). Quais são as principais alterações físicas observadas nessa borda?",
         ["Maior incidência de radiação solar, aumento das temperaturas diurnas, diminuição da umidade do ar, maior ação dos ventos que dessecam árvores e maior vulnerabilidade a incêndios e invasão de pragas.",
          "Resfriamento polar imediato com congelamento da seiva das árvores de dossel.",
          "Aumento exponencial da camada de ozônio ao nível do chão da floresta.",
          "Desaparecimento total de insetos e fungos decompositores de madeira morta.",
          "Surgimento espontâneo de nascentes de água mineral gaseificada na terra."],
         "A",
         "A borda florestal sofre drástica dessecação por vento e insolação direta, elevando a mortalidade de árvores de sombra e favorecendo cipós e espécies oportunistas."),

        # 30
        ("Em relação à valoração econômica dos ecossistemas, o que é o mecanismo financeiro conhecido como Pagamento por Serviços Ambientais (PSA), adotado em programas como o 'Produtor de Água' da Agência Nacional de Águas (ANA)?",
         ["A remuneração financeira direta a proprietários rurais que adotam práticas comprovadas de conservação de matas ciliares, proteção de nascentes e contenção de erosão em suas terras, gerando água limpa para a bacia.",
          "A cobrança de multas confiscatórias sobre qualquer cidadão que visite cachoeiras em parques nacionais.",
          "A venda de lotes em terras indígenas para empresas estrangeiras de exploração de madeira.",
          "O pagamento de salários a caçadores profissionais para eliminação de animais silvestres carnívoros.",
          "A distribuição de sementes transgênicas subsidiadas para plantio em margens de rios urbanos."],
         "A",
         "O PSA internaliza economicamente o valor da conservação, remunerando proprietários que preservam cobertura florestal que recarrega aquíferos e gera água para a sociedade."),

        # 31
        ("O javali europeu (Sus scrofa) e seu cruzamento com porcos domésticos (o javaporco) espalharam-se pelo interior dos biomas Pampa, Mata Atlântica e Cerrado. Por que o Instituto Brasileiro do Meio Ambiente e dos Recursos Naturais Renováveis (IBAMA) classifica essa espécie como exótica invasora nociva de controle prioritário?",
         ["Por não possuir predadores naturais capazes de conter sua população, os javalis destroem lavouras, revolvem o solo erodindo nascentes, devoram ovos de aves de chão, competem com queixadas e caititus nativos e transmitem zoonoses severas.",
          "Porque os javalis liberam substâncias químicas que contaminam o ar atmosférico com dióxido de enxofre.",
          "Porque a espécie ataca aviões em voo rasante durante a estação chuvosa de outono.",
          "Porque os javalis cruzam com onças-pintadas gerando animais carnívoros gigantes sem ferrão.",
          "Porque os javalis consomem todo o calcário dos solos impossibilitando a agricultura moderna."],
         "A",
         "Javalis causam imensos danos ecológicos e agrícolas: revolvem raízes, assoreiam nascentes hídricas, atacam ninhos terrestres e transmitem febre aftosa e peste suína."),

        # 32
        ("Qual é a importância ecológica crucial dos chamados 'Corredores Ecológicos' (faixas contínuas de vegetação nativa que interligam fragmentos florestais isolados na paisagem)?",
         ["Permitir o deslocamento seguro da fauna silvestre e a dispersão de sementes e pólen entre fragmentos, restabelecendo o fluxo gênico e reduzindo o risco de extinção local por endogamia.",
          "Servir como pistas de corrida exclusivas para veículos off-road durante o fim de semana.",
          "Concentrar todos os animais da floresta em um único ponto para facilitar a caça comercial.",
          "Impedir a entrada de luz solar nos rios para evitar a reprodução de peixes de escama.",
          "Facilitar a derrubada mecânica de árvores por motosserras em áreas de preservação."],
         "A",
         "Corredores de vegetação conectam manchas isoladas de floresta, viabilizando o trânsito gênico de animais e plantas e sustentando populações viáveis a longo prazo."),

        # 33
        ("Em muitas cidades litorâneas brasileiras, as restingas e manguezais foram massivamente aterrados para a especulação imobiliária urbana e abertura de avenidas costeiras. Qual consequência ambiental desastrosa decorre diretamente da destruição desses ecossistemas costeiros?",
         ["A perda do berçário reprodutivo natural de dezenas de espécies de peixes, siris e camarões comerciais, além da perda da barreira natural de amortecimento da energia de ressacas e subida do nível do mar, provocando erosão destrutiva nas praias e avenidas.",
          "O aumento imediato da produção de sal marinho nas calçadas da orla urbana.",
          "A diminuição da temperatura da água do mar para níveis de congelamento permanente.",
          "A atração de cardumes de golfinhos que passam a habitar as ruas alagadas da cidade.",
          "O fim completo de qualquer ressaca marítima por ausência de vegetação amortecedora."],
         "A",
         "Manguezais funcionam como berçários da biodiversidade marinha e filtros de sedimentos; sua supressão colapsa estoques pesqueiros e agrava a erosão costeira urbana."),

        # 34
        ("A Lei da Mata Atlântica (Lei Federal nº 11.428/2006) estabeleceu um regime jurídico especial de proteção para esse bioma no Brasil. Qual foi o principal motivo que justificou a aprovação de uma lei federal específica para um único bioma brasileiro?",
         ["A Mata Atlântica é o bioma mais ameaçado e historicamente degradado do país (restando cerca de 12% da cobertura original), abrigando a maioria da população e dos mananciais urbanos do Brasil, com altíssimo número de espécies endêmicas em perigo crítico de extinção.",
          "A Mata Atlântica é a única floresta tropical do mundo que não possui insetos transmissores de vírus.",
          "O bioma foi o único do território nacional onde nenhum colono português pisou até o século XX.",
          "A vegetação litorânea é a principal fonte mundial de combustíveis fósseis inflamáveis.",
          "Todas as árvores da Mata Atlântica produzem frutos de ouro metálico solúvel em água."],
         "A",
         "A extrema degradação histórica associada à imensa concentração de endemismos e à dependência de mais de 140 milhões de brasileiros de seus mananciais justificou a lei de blindagem da Mata Atlântica."),

        # 35
        ("O fenômeno da 'Amazônia Azul' é uma denominação geopolítica e ambiental que compreende os cerca de 5,7 milhões de quilômetros quadrados da Zona Econômica Exclusiva marítima e da plataforma continental brasileira no Oceano Atlântico. A preservação da biodiversidade marinha da Amazônia Azul é vital porque:",
         ["Abriga ecossistemas marinhos estratégicos (recifes de corais, montes submarinos e bancos de algas calcárias) que sustentam a pesca comercial, concentram recursos biotecnológicos marinhos e estocam gigatoneladas de carbono azul nos sedimentos oceânicos.",
          "Impede que a água salgada do oceano evapore e se transforme em nuvens de chuva.",
          "Garante que o oxigênio da atmosfera seja consumido exclusivamente pelas baleias jubarte.",
          "Serve como local de teste para submarinos movidos a carvão mineral pesado.",
          "Elimina a circulação de correntes oceânicas quentes que geram ciclones no polo sul."],
         "A",
         "O oceano brasileiro abriga fantástica biodiversidade e ecossistemas (como o Banco dos Abrolhos) que sustentam a economia pesqueira, bioprospecção e fixação de carbono azul."),

        # 36
        ("Por que a caça predatória de grandes mamíferos predadores de topo de cadeia (como a onça-pintada e a sussuarana) em uma Unidade de Conservação gera um desequilíbrio ecológico em cascata conhecido como 'desregulação trófica de topo' (top-down cascade)?",
         ["A eliminação do predador de topo permite a explosão populacional descontrolada de herbívoros médios (como capivaras e veados), que sobrepastoreiam e devoram os brotos e plântulas do sub-bosque, impedindo a regeneração natural da floresta.",
          "A ausência da onça faz com que as árvores deixem de realizar a fotossíntese por tristeza biológica.",
          "Os rios da floresta secam imediatamente em virtude da ausência de pegadas de felinos nas margens.",
          "As árvores de grande porte caem ao solo por falta de arranhões de marcação territorial nos troncos.",
          "Os insetos polinizadores param de voar e passam a rastejar no interior de formigueiros."],
         "A",
         "Predadores de topo exercem controle trófico essencial: sem eles, mesopredadores ou herbívoros proliferam, dizimando a regeneração florestal e reduzindo a biodiversidade global."),

        # 37
        ("As comunidades quilombolas do Vale do Ribeira (SP/PR) praticam há mais de dois séculos o sistema agrícola tradicional de corte e queima itinerante em mosaico ('roça de coivara'). Estudos científicos desenvolvidos pela Universidade de São Paulo (USP) comprovaram que esse manejo tradicional quilombola:",
         ["Não destrói a floresta e promove alta agrobiodiversidade de variedades crioulas de mandioca, permitindo a regeneração sucessional vigorosa da Mata Atlântica nos períodos de pousio da terra.",
          "É o principal responsável pelo avanço do desmatamento ilegal na Região Sudeste do país.",
          "Consiste no uso intensivo de tratores pesados e fertilizantes químicos nitrogenados industriais.",
          "Elimina todas as espécies de aves de rapina dos topos das serras litorâneas.",
          "Transforma a terra fértil em desertos de areia branca estéril sem vida bacteriana."],
         "A",
         "O sistema de coivara com longo pousio praticado por povos tradicionais respeita a capacidade de regeneração da floresta e foi reconhecido pelo IPHAN como Patrimônio Cultural Imaterial."),

        # 38
        ("Qual é o papel do Plano de Manejo na administração técnica de qualquer Unidade de Conservação instituída pelo SNUC?",
         ["É o documento técnico oficial fundamentado em estudos científicos que estabelece o zoneamento da UC, as normas de uso da área, a proteção dos recursos naturais e a gestão dos programas de pesquisa e fiscalização.",
          "É uma planilha contábil que estipula a quantidade de toras de madeira a serem cortadas por dia na área.",
          "É um panfleto turístico comercial distribuído em aeroportos internacionais para atrair caçadores.",
          "É um contrato de cessão que transfere a posse das terras públicas para fazendeiros vizinhos.",
          "É uma autorização judicial provisória para despejo de lixo hospitalar em rios protegidos."],
         "A",
         "O Plano de Manejo é a ferramenta diretiva central obrigatória de uma UC, orientando o zoneamento, programas de conservação, uso público e fiscalização da área protegida."),

        # 39
        ("A ararinha-azul (Cyanopsitta spixii), ave endêmica da Caatinga baiana, foi considerada formalmente extinta na natureza no ano 2000 em razão da destruição de suas matas ciliares de caraibeira e do intenso tráfico de animais silvestres. Esse fato histórico exemplifica a convergência de quais fatores do acrônimo HIPPO?",
         ["Habitat loss (perda de hábitat específico de nidificação) e Overexploitation (superexploração pelo tráfico criminoso de animais silvestres).",
          "Poluição nuclear e superpopulação de cavalos marinhos na costa oceânica.",
          "Invasão maciça de ursos polares que devoraram os ovos nos ninhos de cactos.",
          "Uso excessivo de antibióticos na alimentação de aves migratórias de rapina.",
          "Erosão do solo provocada pela construção de usinas termoelétricas a gás."],
         "A",
         "A perda do hábitat crítico (galerias de caraibeiras) associada à captura predatória ilegal para colecionadores internacionais causou a extinção selvagem da ararinha-azul."),

        # 40
        ("Qual é a importância de uma 'Zona de Amortecimento' (buffer zone) que envolve o perímetro externo de uma Unidade de Conservação de Proteção Integral?",
         ["Filtrar e atenuar os impactos negativos das atividades antrópicas vizinhas (como agrotóxicos, ruídos, espécies invasoras e fogo) antes que atinjam o núcleo sensível protegido da unidade.",
          "Servir como área de testes para explosões de mineração subterrânea de carvão mineral.",
          "Permitir o desmatamento raso e a queima livre de qualquer árvore nativa nas bordas do parque.",
          "Funcionar como estacionamento de caminhões de transporte de cargas inflamáveis.",
          "Impedir a entrada de equipes de guardas-parques e pesquisadores científicos autorizados."],
         "A",
         "A zona de amortecimento é uma faixa de transição regulada ao redor da UC que amortece pressões externas e protege o ecossistema nuclear da área protegida.")
    ]

    questoes_dificeis = [
        # 41
        ("Considere a teoria biogeográfica de Inselberge e Biogeografia de Ilhas de MacArthur e Wilson (1967) aplicada à conservação de fragmentos de Mata Atlântica. Dois fragmentos florestais isolados (Fragmento A com 10.000 hectares e Fragmento B com 10 hectares), situados a distâncias semelhantes de uma grande reserva florestal contínua, são monitorados por 20 anos. De acordo com a teoria e a dinâmica de extinção e colonização, qual é o comportamento esperado da riqueza de espécies e das taxas de extinção em cada fragmento?",
         ["O Fragmento A sustentará uma riqueza de espécies significativamente maior e taxas de extinção muito menores que o Fragmento B, pois áreas amplas abrigam populações maiores menos suscetíveis à deriva genética e possuem maior diversidade de micro-habitats.",
          "O Fragmento B terá maior riqueza de espécies que o Fragmento A, pois a menor área concentra os animais facilitando o encontro de parceiros sexuais.",
          "Ambos os fragmentos terão exatamente as mesmas taxas de extinção e colonização, pois o tamanho da área não afeta a ecologia populacional.",
          "O Fragmento A sofrerá extinção de 100% de suas espécies em decorrência do excesso de espaço para predadores.",
          "O Fragmento B transformará todas as suas espécies de mamíferos em animais hermafroditas imortais."],
         "A",
         "Aplicar os postulados da Biogeografia de Ilhas: a taxa de extinção é inversamente proporcional à área do fragmento (S é função da área: S = c * A^z).",
         "Analisar o impacto demográfico: áreas pequenas (Fragmento B) comportam populações reduzidas altamente vulneráveis a flutuações estocásticas, perda de alelos por deriva genética e severo efeito de borda, resultando em altas taxas de extinção local frente a áreas extensas (Fragmento A)."),

        # 42
        ("A criação de uma Unidade de Conservação de Uso Sustentável do tipo Reserva Extrativista (RESEX) exige o cumprimento rigoroso de etapas participativas e de estudos socioterritoriais. Em uma região de manguezal no litoral paraense ameaçada pela expansão da carcinicultura (fazendas de camarão exótico), uma comunidade tradicional de catadores de caranguejo e pescadores artesanais solicita ao ICMBio a criação de uma RESEX Marinha. Sob o ponto de vista do SNUC e da sustentabilidade socioecológica, qual é a fundamentação jurídica e ecológica que legitima essa criação?",
         ["Garantir o direito territorial e a sustentabilidade de populações tradicionais cuja sobrevivência depende da extração racional dos recursos, protegendo o ecossistema de manguezal contra a destruição da carcinicultura e instituindo gestão compartilhada através de Conselho Deliberativo.",
          "Desapropriar imediatamente as casas dos pescadores e proibir qualquer extração de caranguejos na lama do mangue.",
          "Autorizar a venda do manguezal para empresas estrangeiras de mineração de areia pesada.",
          "Substituir todos os caranguejos nativos por espécies exóticas asiáticas de crescimento rápido em tanques químicos.",
          "Transformar a área marinha em um porto privado de atracação de navios petroleiros de grande porte."],
         "A",
         "Compreender a base legal da RESEX no SNUC (Artigo 18 da Lei 9.985/2000): criada para proteger os meios de vida e a cultura de populações tradicionais e assegurar o uso sustentável dos recursos naturais.",
         "Avaliar a eficácia de conservação: a concessão de direito real de uso aos catadores tradicionais alinha a preservação do manguezal (berçário da vida marinha) à segurança alimentar e soberania comunitária, barrando empreendimentos ecocidas predatórios como a carcinicultura."),

        # 43
        ("Em um experimento de restauração ecológica da Mata Atlântica em áreas de pastagem degradada, os ecólogos comparam três tratamentos metodológicos: (Tratamento 1) Abandono passivo da pastagem sem nenhuma intervenção; (Tratamento 2) Plantio exclusivo de mudas de espécies clímax tolerantes à sombra em espaçamento adensado; (Tratamento 3) Plantio consorciado em mosaico de espécies pioneiras de crescimento rápido fixadoras de nitrogênio (como leguminosas) combinadas com secundárias iniciais e tardias. Qual tratamento proporcionará a trajetória sucessional mais rápida, diversificada e com maior cobertura de dossel nos primeiros 3 anos?",
         ["Tratamento 3, pois as espécies pioneiras cobrem rapidamente o solo suprimindo gramíneas invasoras, fixam nitrogênio e criam microclima sombreado propício ao desenvolvimento das secundárias e atração de dispersores de sementes.",
          "Tratamento 1, pois a pastagem regenera espontaneamente espécies clímax centenárias sem necessidade de mudas em menos de um ano.",
          "Tratamento 2, pois as espécies clímax suportam a insolação direta e a seca do solo de pastagem compactado melhor que as pioneiras.",
          "Todos os três tratamentos apresentarão exatamente o mesmo resultado por convergência fenotípica climática.",
          "Tratamento 1, pois as braquiárias transformam-se em árvores de cedro por mutações induzidas pela chuva ácida."],
         "A",
         "Analisar as barreiras à sucessão em pastagens: gramíneas exóticas agressivas competem com plântulas nativas e o solo exposto sofre dessecação e compactação.",
         "Explicar a facilitação sucessional no Tratamento 3: espécies pioneiras e fixadoras de nitrogênio (como ingás e mutambas) atuam como facilitadoras ecológicas, sombreando o solo, erradicando a braquiária por falta de luz e melhorando a fertilidade do solo, criando o berço ambiental indispensável para o avanço das espécies secundárias e clímax."),

        # 44
        ("Considere os impactos ecológicos da fragmentação florestal sobre guildas funcionais de vertebrados. Estudos de ecologia trófica demonstram que em fragmentos de Mata Atlântica menores que 50 hectares ocorre o desaparecimento quase total de aves e mamíferos frugívoros de grande porte (como antas, queixadas, jacutingas e tucanos-de-bico-preto). Qual é a consequência direta e irreversível a longo prazo dessa defaunação sobre a composição florística da floresta remanescente?",
         ["A perda da dispersão zoocórica de sementes grandes de árvores nobres de madeira de lei e clímax, provocando empobrecimento florístico progressivo e dominância de plantas pioneiras de sementes pequenas dispersas pelo vento ou por morcegos generalistas.",
          "O aumento imediato do número de árvores centenárias com diâmetro superior a três metros no fragmento.",
          "A transformação da floresta tropical em uma savana árida desprovida de fungos micorrízicos no solo.",
          "A substituição espontânea de todas as plantas com flores por samambaias e musgos carnívoros aquáticos.",
          "O fim completo de qualquer mutação genética no DNA das árvores remanescentes da floresta."],
         "A",
         "Compreender a defaunação e a perda de interações mutualísticas: grandes árvores de florestas tropicais produzem frutos e sementes grandes que dependem exclusivamente de grandes frugívoros para dispersão eficaz longe da planta-mãe.",
         "Avaliar a cascata ecológica de longo prazo: sem grandes dispersores, as sementes grandes caem sob a copa parental sofrendo alta mortalidade por patógenos e predadores de sementes (Hipótese de Janzen-Connell); ao longo das décadas a floresta sofre recrutamento truncado, perdendo árvores nobres e homogeneizando-se com espécies oportunistas de baixa densidade de carbono."),

        # 45
        ("A introdução do mexilhão-dourado (Limnoperna fortunei) em reservatórios de usinas hidrelétricas brasileiras gera graves impactos ecológicos e econômicos de bioincrustação mecânica. Sob o aspecto ecológico populacional, a proliferação explosiva dessa espécie exótica deve-se fundamentalmente à combinação de:",
         ["Ausência de competidores bentônicos e predadores naturais especializados em bacias brasileiras, associada à altíssima fecundidade, ciclo reprodutivo rápido com larvas planctônicas velígeras de ampla dispersão e grande plasticidade fisiológica.",
          "Capacidade de realizar fotossíntese aquática sem consumir fitoplâncton ou oxigênio dissolvido.",
          "Presença de conchas de ouro metálico impenetráveis a qualquer ataque de substâncias químicas industriais.",
          "Hibridização instantânea com peixes ósseos nativos gerando cardumes de moluscos nadadores.",
          "Comportamento terrestre que permite ao mexilhão caminhar pelas margens secas entre diferentes bacias hidrográficas."],
         "A",
         "Identificar os traços biológicos de espécie invasora de sucesso (Life-history traits): alta taxa intrínseca de crescimento (r-estrategista), estágio larval livre-natante disperso por correntes fluviais e ausência de peixes bentônicos nativos coevoluídos com dentição adequada para quebrar conchas incrustadas em massa.",
         "Explicar a vantagem competitiva no bioincrustamento: como não evoluiu competidores locais por substrato duro submerso nas bacias neotropicais, o mexilhão coloniza massivamente tubulações e estruturas rochosas alterando a cadeia trófica pelágica por superfiltração de fitoplâncton."),

        # 46
        ("Em um processo de avaliação de impacto ambiental (EIA/RIMA) para a instalação de uma linha de transmissão elétrica de alta tensão que cruzará a Zona de Amortecimento de um Parque Estadual de Mata Atlântica, os analistas ambientais identificam alto risco de fragmentação e atropelamento da fauna arborícola. Dentre as seguintes medidas mitigadoras de engenharia ambiental, qual apresenta eficácia técnica comprovada para restabelecer a conectividade do dossel para primatas sem comprometer a segurança da rede elétrica?",
         ["Instalação de passarelas de dossel suspensas de corda reforçada sobre a faixa de servidão, associadas a cercas direcionadoras laterais e plantio de vegetação arbustiva nas bordas.",
          "Supressão total de todas as árvores em um raio de cinco quilômetros ao redor de toda a linha de transmissão.",
          "Substituição das torres metálicas por postes de madeira de eucalipto sem tratamento químico.",
          "Instalação de refletores de luz solar halógena de alta potência operando ininterruptamente durante a noite.",
          "Construção de valas profundas de concreto impermeável ao longo de toda a extensão da servidão."],
         "A",
         "Analisar o desafio da fragmentação linear por infraestrutura: faixas de servidão abertas no solo expõem primatas e outros animais arborícolas a predadores terrestres e choques acidentais em cabos elétricos.",
         "Identificar a solução de mitigação ecológica validada: pontes ou passarelas de dossel suspensas restabelecem a continuidade física tridimensional das copas, permitindo o trânsito seguro de macacos e bichos-preguiça através do vão desmatado da servidão elétrica."),

        # 47
        ("O Parque Nacional do Iguaçu (PR) e o Parque Nacional Iguazú (Argentina) formam um complexo transfronteiriço de Proteção Integral contíguo de mais de 250.000 hectares de floresta estacional semidecidual. A gestão integrada transfronteiriça entre Brasil e Argentina para o monitoramento contínuo da população de onças-pintadas (Panthera onca) fundamenta-se no princípio ecológico de que:",
         ["A conservação de carnívoros de topo com extensas áreas de vida exige populações geneticamente viáveis sustentadas por territórios contínuos amplos que transcendem as fronteiras políticas nacionais estabelecidas pelos humanos.",
          "As onças-pintadas pertencem juridicamente ao patrimônio aduaneiro do Mercosul sem proteção federal.",
          "A fauna silvestre necessita de passaportes biológicos para cruzar os leitos de rios internacionais.",
          "A população de onças da Argentina não possui afinidade genética com a população brasileira por barreira de idioma.",
          "A proteção conjunta tem como objetivo capturar todos os animais para exposição permanente em zoológicos urbanos."],
         "A",
         "Compreender a escala de paisagem na biologia da conservação: grandes carnívoros (espécies guarda-chuva) demandam centenas de quilômetros quadrados por indivíduo para caçar e encontrar parceiros reprodutivos não aparentados.",
         "Explicar a conservação transfronteiriça: fronteiras políticas entre nações são invisíveis para a ecologia da paisagem; proteger o bloco contínuo binacional Iguaçu assegura uma população efetiva (Ne) grande o suficiente para prevenir a depressão por endogamia e manter o topo de cadeia saudável."),

        # 48
        ("A sobrepesca predatória nas plataformas continentais globais tem provocado o colapso de populações de grandes peixes pelágicos predadores (como atuns e cações). Para reverter essa tragédia ecológica e econômica, os biólogos marinhos preconizam a criação de Áreas Marinhas Protegidas de Proteção Integral ('No-Take Marine Reserves'). O mecanismo ecológico fundamental pelo qual essas reservas beneficiam inclusive os pescadores fora de seus limites é o:",
         ["Efeito de Transbordamento (Spillover Effect), no qual a biomassa reprodutiva de peixes se multiplica dentro da área protegida e o excesso de adultos, ovos e larvas migra para as áreas abertas de pesca vizinhas.",
          "Confinamento magnético que atrai todos os peixes do oceano para dentro da rede de navios industriais.",
          "Aumento forçado da salinidade da água que transforma peixes de água salgada em peixes fluviais.",
          "Isolamento térmico que impede a passagem de tempestades marinhas tropicais sobre a costa.",
          "Extinção programada de mamíferos marinhos para que os pescadores não tenham competidores."],
         "A",
         "Compreender o Efeito de Transbordamento (Spillover): áreas marinhas sem pesca (No-Take) permitem que peixes vivam mais e atinjam portes corporais gigantescos (uma fêmea grande produz exponencialmente mais ovos viáveis que dezenas de fêmeas jovens fecundas).",
         "Correlacionar com o benefício pesqueiro: o excedente populacional transborda para além dos limites da reserva, recompondo os estoques das zonas de pesca adjacentes e garantindo a sustentabilidade duradoura da pesca artesanal costeira."),

        # 49
        ("A biopirataria é o ato ilícito de apropriação, exploração comercial ou patenteamento de recursos genéticos da biodiversidade nativa ou de saberes tradicionais associados de povos indígenas e comunidades tradicionais sem autorização prévia e sem repartição justa de benefícios. No Brasil, o marco regulatório que combate a biopirataria e regulamenta o acesso ao patrimônio genético nacional é a:",
         ["Lei da Biodiversidade (Lei Federal nº 13.123/2015) e o Sistema Nacional de Gestão do Patrimônio Genético (SisGen).",
          "Lei de Falências e Recuperação Judicial de Empresas.",
          "Código de Defesa do Consumidor e Proteção ao Crédito.",
          "Lei das Telecomunicações e Frequências de Satélite.",
          "Estatuto da OAB e Prerrogativas da Advocacia."],
         "A",
         "Identificar a legislação nacional de acesso ao patrimônio genético: a Lei nº 13.123/2015 internalizou os princípios do Protocolo de Nagoia sobre Biodiversidade.",
         "Explicar a proteção e repartição de benefícios: a lei exige cadastro obrigatório no SisGen para qualquer pesquisa com flora/fauna nativa e estabelece a repartição compulsória de lucros comerciais com o Fundo Nacional de Repartição de Benefícios e com as comunidades detentoras de conhecimentos tradicionais."),

        # 50
        ("Considere a análise da vulnerabilidade biológica de espécies à extinção. Uma espécie vegetal que possui baixíssima densidade populacional, polinização altamente especializada por uma única espécie de vespa endêmica e dispersão de sementes restrita a um único vale montanhoso rochoso (alto grau de endemismo estrito) possui:",
         ["Altíssima vulnerabilidade intrínseca à extinção em decorrência de sua extrema especialização ecológica e reduzida área de ocupação geográfica.",
          "Imunidade evolutiva total contra qualquer tipo de perturbação ambiental ou climática.",
          "Capacidade de se reproduzir assexuadamente em qualquer deserto seco do planeta.",
          "Proteção natural que elimina a necessidade de ser incluída em listas de espécies ameaçadas.",
          "Comportamento de espécie invasora dominante capaz de extinguir gramíneas nativas."],
         "A",
         "Avaliar os critérios de categorização de risco da Lista Vermelha da IUCN: espécies especialistas com amplitude geográfica minúscula (critério B da IUCN) e mutualismos estritos enfrentam altíssimo risco de extinção.",
         "Concluir sobre a vulnerabilidade intrínseca: a dependência de um único polinizador e nicho hiperespecífico faz com que qualquer impacto pontual no microclima ou no vetor inviabilize todo o ciclo reprodutivo da espécie, enquadrando-a como criticamente em perigo."),

        # 51
        ("O fogo é um elemento ecológico natural que moldou a evolução do bioma Cerrado ao longo de milhões de anos, conferindo às árvores nativas adaptações admiráveis (como cascas espessas de cortiça suberosa, gemas apicais protegidas por folhas pilosas e raízes tuberosas profundas com xilopódios). Em contraste, na floresta úmida da Amazônia, o fogo:",
         ["É um elemento totalmente estranho e catastrófico à dinâmica florestal natural, pois as árvores amazônicas de casca fina não possuem adaptações evolutivas ao calor e morrem em massa, permitindo a penetração de capins e transformando a floresta em vegetação degradada.",
          "É essencial para a germinação anual de todas as castanheiras e palmeiras de açaí nativas.",
          "Ocorre naturalmente todos os meses de inverno promovendo a fertilização do solo por cinzas vulcânicas.",
          "Tem exatamente o mesmo efeito benéfico observado nos campos limpos do cerrado campestre.",
          "Provoca a transformação instantânea de jacarés em lagartos terrestres com asas funcionais."],
         "A",
         "Diferenciar a ecologia do fogo em biomas adaptados versus sensíveis: o Cerrado é uma savana que coevoluiu com o fogo sazonal de raios de final de seca, apresentando casca corticosa espessa que isola o tecido condutor de seiva.",
         "Explicar a catástrofe do fogo na Amazônia: a floresta tropical úmida é evolutivamente sensível ao fogo; incêndios provocados por desmatamento matam até 80% das árvores de casca delgada, rompendo o dossel e desencadeando um ciclo vicioso de dessecação que pode levar à savanização degradada de extensas áreas."),

        # 52
        ("O Livro Vermelho da Fauna Brasileira Ameaçada de Extinção, publicado pelo ICMBio e Ministério do Meio Ambiente, classifica as espécies ameaçadas segundo as categorias internacionais padronizadas da União Internacional para a Conservação da Natureza (IUCN). Quais são as três categorias oficiais formais que configuram espécies 'Ameaçadas de Extinção' no sistema internacional?",
         ["Vulnerável (VU), Em Perigo (EN) e Criticamente em Perigo (CR).",
          "Pouco Preocupante (LC), Quase Ameaçada (NT) e Doméstica (DOM).",
          "Extinta na Natureza (EW), Fóssil (FOS) e Mutante (MUT).",
          "Comercial (COM), Extrativista (EXT) e Protegida (PRO).",
          "Abundante (AB), Rara (RAR) e Inofensiva (INO)."],
         "A",
         "Compreender o sistema de categorias da IUCN: o grupo formal das espécies 'Ameaçadas' (Threatened) engloba rigorosamente três níveis de risco hierárquico decrescente de perigo: Criticamente em Perigo (CR), Em Perigo (EN) e Vulnerável (VU).",
         "Diferenciar de outras categorias: Pouco Preocupante (LC) e Quase Ameaçada (NT) não estão na faixa de ameaça iminente; Extinta (EX) e Extinta na Natureza (EW) indicam a perda terminal de populações selvagens."),

        # 53
        ("Em estudos de ecologia de paisagens no bioma Pampa, no Rio Grande do Sul, biólogos constatam que a conversão extensiva de campos nativos em monoculturas florestais de pinus e lavouras contínuas de soja elimina a vegetação campestre original. A preservação da biodiversidade pampeana é singular porque:",
         ["Os campos nativos do Pampa mantêm sua rica diversidade florística secular através do pastejo tradicional moderado e sustentável do gado bovino da pecuária tradicional sulina, que mimetiza o papel ecológico de herbívoros selvagens extintos no controle de gramíneas dominantes.",
          "O Pampa é um deserto árido que só adquire biodiversidade quando coberto por plantações industriais de eucalipto.",
          "Todas as espécies animais do Pampa são peixes que vivem sob o solo arenoso dos arrozais.",
          "A vegetação campestre só se desenvolve quando o solo é adubado com agrotóxicos químicos industriais.",
          "Não existem aves nativas no Pampa em decorrência da baixa altitude dos cerros de granito."],
         "A",
         "Compreender a dinâmica evolutiva de ecossistemas campestres abertos: o Pampa desenvolveu-se sob pastoreio de grandes mamíferos pleistocênicos extintos.",
         "Explicar a compatibilidade da pecuária sustentável pampeana: o gado em pastoreio moderado atua como mantenedor da heterogeneidade da estrutura da pastagem nativa, impedindo que poucas gramíneas fibrosas sombreiem e extingam ervas endêmicas rasteiras, tornando a pecuária tradicional uma aliada da conservação campestre frente à destruição pela silvicultura e monoculturas mecanizadas de soja."),

        # 54
        ("A fragmentação de hábitats e a abertura de estradas cortando Unidades de Conservação causam alta mortalidade da fauna por atropelamento. Um estudo de ecologia de estradas indica que em determinada rodovia que corta uma floresta morrem anualmente mais de 3.000 vertebrados silvestres (incluindo tamanduás-bandeira, antas e jaguatiricas). A medida de mitigação de engenharia mais eficiente e ecologicamente recomendada para solucionar esse conflito é:",
         ["A instalação de passagens de fauna subterrâneas (túneis) e aéreas associadas ao cercamento físico contínuo das margens da rodovia direcionando os animais aos túneis, combinadas com redutores de velocidade e radares.",
          "A distribuição de repelentes químicos industriais ao longo do asfalto para assustar os animais.",
          "A pintura do asfalto com cores fluorescentes para que os animais enxerguem a pista no escuro.",
          "A autorização expressa para que os motoristas cacem os animais que estiverem na beira da estrada.",
          "A remoção total da floresta em uma faixa de vinte quilômetros para que os animais fiquem longe dos carros."],
         "A",
         "Analisar as intervenções de ecologia de estradas: redutores de velocidade isolados são insuficientes em rodovias de tráfego intenso.",
         "Identificar a solução integrada de passagem de fauna: cercas condutoras nas margens canalizam os animais para túneis inferiores (sob a pista) ou ecodutos suspensos vegetados (sobre a pista), restabelecendo a travessia segura e reduzindo em mais de 90% a mortalidade por atropelamento."),

        # 55
        ("Considere a conservação genética ex situ (fora do hábitat natural) de espécies vegetais e animais ameaçadas de extinção. Essa estratégia complementar atua através de:",
         ["Bancos de germoplasma de sementes a baixíssimas temperaturas, jardins botânicos, criadouros conservacionistas científicos e zoológicos que mantêm populações de segurança genética para futuros programas de reintrodução na natureza.",
          "Criação de reservas extrativistas no interior de áreas urbanas densamente povoadas.",
          "Aplicação de agrotóxicos seletivos diretamente nas copas das árvores das florestas primárias.",
          "Clonagem de animais domésticos para corte e consumo em frigoríficos comerciais.",
          "Eliminação de predadores selvagens em todas as unidades de conservação do território nacional."],
         "A",
         "Diferenciar conservação in situ (no próprio ecossistema natural, como parques e UCs) de conservação ex situ (fora do local original).",
         "Explicar os instrumentos ex situ: bancos de sementes criogênicos (como o Banco Mundial de Sementes de Svalbard e o da Embrapa Recursos Genéticos) e programas de reprodução em cativeiro mantêm estoques vivos de segurança contra extinções catastróficas, viabilizando reintroduções futuras (como ocorreu com o mico-leão-dourado e a ararinha-azul)."),

        # 56
        ("O ecoturismo sustentável em Unidades de Conservação de Proteção Integral (como no Parque Nacional da Chapada dos Veadeiros ou no Parque Nacional Marinho de Fernando de Noronha) desempenha papel estratégico na economia regional ao:",
         ["Gerar emprego e renda direta para as comunidades do entorno (guias de turismo, pousadas, restaurantes e artesanato local), transformando a natureza preservada em um ativo econômico mais valioso em pé do que desmatado.",
          "Permitir a extração livre de pedras semipreciosas e orquídeas raras pelos visitantes das trilhas.",
          "Substituir todos os animais silvestres por réplicas infláveis de plástico para evitar acidentes com turistas.",
          "Eliminar a necessidade de pagamento de impostos estaduais por empresas de turismo.",
          "Autorizar a construção de pistas de motocross nas margens de cachoeiras protegidas."],
         "A",
         "Compreender a bioeconomia do uso público sustentável em Parques: quando bem gerido por planos de capacidade de carga, o turismo ecológico movimenta cadeias produtivas locais inteiras.",
         "Correlacionar com a sustentabilidade: os moradores vizinhos passam a atuar como os maiores defensores da unidade contra incêndios e desmatamentos, pois seu sustento econômico familiar depende diretamente da floresta viva e intocada."),

        # 57
        ("O desmatamento ilegal no Cerrado brasileiro nas áreas de recarga hídrica de chapadões arenosos (Ufirs) no oeste baiano e sul do Piauí tem provocado a dessecação de nascentes e o rebaixamento expressivo do lençol freático que alimenta o Rio São Francisco. A razão hidrogeológica para esse fenômeno ecológico grave decorre do fato de que:",
         ["A vegetação nativa do Cerrado possui um monumental sistema de raízes profundas (o 'bosque invertido') que funciona como uma esponja natural perfurando o solo e infiltrando a água da chuva nos aquíferos profundos (como o Aquífero Urucuia); ao ser substituída por monoculturas rasas de ciclo curto, a água não infiltra, escorre na superfície e as nascentes secam.",
          "As árvores nativas do Cerrado evaporam toda a água subterrânea impedindo que ela alcance os rios.",
          "A água da chuva evapora no ar antes de tocar o solo em virtude do calor emitido pelas folhas de gramíneas.",
          "O Rio São Francisco é abastecido exclusivamente por geleiras que derretem na Cordilheira dos Andes.",
          "As raízes das árvores nativas produzem substâncias químicas ácidas que destroem as nuvens de chuva."],
         "A",
         "Compreender a função de recarga hídrica da vegetação do Cerrado: as árvores do Cerrado investem até 70% de sua biomassa sob o solo (raízes pivotantes de até 15 metros que quebram camadas compactadas).",
         "Explicar o colapso de nascentes por substituição de cobertura: raízes profundas canalizam as chuvas torrenciais para a recarga de aquíferos regionais (Urucuia e Guarani) que alimentam os rios na estação seca; a substituição por soja/milho de raízes superficiais impermeabiliza o solo, gerando enxurradas erosivas no verão e seca dos mananciais no inverno."),

        # 58
        ("Em muitas regiões tropicais, a fragmentação e destruição de florestas nativas provocam o surgimento de novas epidemias e pandemias de doenças zoonóticas graves (como Febre Amarela, Malária, Leishmaniose e vírus emergentes). O mecanismo ecológico de proteção que a biodiversidade florestal intacta oferece contra a transmissão de patógenos para os humanos é denominado:",
         ["Efeito de Diluição (Dilution Effect), no qual ecossistemas ricos em diversas espécies de hospedeiros silvestres não competentes diluem a carga de patógenos, reduzindo a taxa de infecção dos vetores e o risco de transbordamento zoonótico para humanos.",
          "Efeito de Concentração Tóxica, no qual os animais silvestres atacam as bactérias com venenos bucais.",
          "Mimetismo de Hospedeiro, no qual os vírus se perdem na floresta por ausência de bússola biológica.",
          "Isolamento Gamético Viral, que impede a replicação de vírus fora de conchas marinhas.",
          "Deriva meiótica que converte vírus letais em células de colágeno inofensivas."],
         "A",
         "Compreender o Efeito de Diluição na ecologia de doenças infecciosas: em florestas íntegras com alta biodiversidade, os mosquitos vetores picam dezenas de espécies de aves e mamíferos que não amplificam o vírus de forma eficiente (hospedeiros de beco sem saída).",
         "Explicar o desequilíbrio na fragmentação: a degradação florestal extingue os hospedeiros reguladores e favorece espécies generalistas oportunistas (como roedores e macacos urbanos) que são excelentes reservatórios amplificadores de patógenos, aumentando dramaticamente a probabilidade de transbordamento (spillover) para populações humanas vizinhas."),

        # 59
        ("O Cadastro Ambiental Rural (CAR), criado pelo Código Florestal Brasileiro (Lei Federal nº 12.651/2012), é um registro público eletrônico de âmbito nacional obrigatório para todos os imóveis rurais do país. A função precípua do CAR na governança ambiental e na conservação da biodiversidade é:",
         ["Mapear georreferenciadamente as Áreas de Preservação Permanente (APPs, como matas ciliares de rios e topos de morros) e as Áreas de Reserva Legal (RL) de cada propriedade rural, integrando informações para fiscalização, controle do desmatamento e recuperação de passivos ambientais.",
          "Autorizar a desapropriação automática de todas as fazendas produtivas para criação de favelas rurais.",
          "Isentar os proprietários rurais do pagamento de salários a seus trabalhadores agrícolas.",
          "Transferir a posse das nascentes de água doce de propriedades privadas para empresas estrangeiras de bebidas.",
          "Permitir o uso de fogo livre em qualquer época do ano sem necessidade de autorização dos órgãos ambientais."],
         "A",
         "Identificar a finalidade estratégica do CAR: registro geoespacial obrigatório que delimita a malha fundiária das propriedades rurais brasileiras.",
         "Correlacionar com a conformidade ambiental: ao identificar as APPs hídricas e as frações obrigatórias de Reserva Legal florestal (de 20% a 80% do imóvel conforme o bioma), o CAR permite aos órgãos de fiscalização (Ibama e órgãos estaduais) monitorar por satélite o cumprimento de metas de regeneração e coibir o desmatamento ilegal."),

        # 60
        ("A Convenção sobre Diversidade Biológica (CDB), assinada por mais de 190 países durante a conferência Rio-92 no Brasil e recentemente atualizada no Marco Global de Biodiversidade de Kunming-Montreal (2022), estabeleceu como meta planetária histórica a chamada 'Meta 30x30'. O compromisso central assumido formalmente pelas nações na Meta 30x30 consiste em:",
         ["Assegurar e viabilizar que até o ano de 2030 pelo menos 30% de todas as áreas terrestres continentais, de águas interiores e de zonas marinhas e costeiras do planeta sejam efetivamente protegidas e conservadas por meio de sistemas de Unidades de Conservação e outras medidas espaciais sustentáveis (OECMs).",
          "Permitir que 30% das espécies de mamíferos selvagens sejam extintas anualmente sem punição penal.",
          "Obrigar que 30% da população mundial resida permanentemente dentro de tendas em parques nacionais.",
          "Reduzir em 30% a produção de oxigênio vegetal para conter a expansão de florestas tropicais úmidas.",
          "Transferir 30% do orçamento público de saúde humana para construção de zoológicos na Antártica."],
         "A",
         "Compreender os tratados multilaterais de governança ambiental da ONU: a CDB é o maior tratado internacional de conservação da biosfera.",
         "Explicar o compromisso histórico da Meta 30x30 de Kunming-Montreal (2022): reconhecendo a urgência da crise de extinção e das mudanças climáticas, os países comprometeram-se a expandir e consolidar Unidades de Conservação e terras indígenas/tradicionais para proteger no mínimo 30% dos continentes e 30% dos oceanos do planeta até 2030.")
    ]

    # Construção do documento
    linhas = []
    linhas.append("---")
    linhas.append('série: "9º Ano"')
    linhas.append('disciplina: "Ciências"')
    linhas.append('unidade_temática: "Vida e evolução"')
    linhas.append('objeto_de_conhecimento: "Preservação da biodiversidade e unidades de conservação"')
    linhas.append("habilidades:")
    linhas.append('  - "EF09CI12"')
    linhas.append('ebook_fonte: "content/fundamental-2/9-ano/ciencias/cap-12-preservacao-biodiversidade-unidades-conservacao/ebooks/ef09ci12.md"')
    linhas.append("total_exercicios: 60")
    linhas.append('distribuicao: "20 básicos, 20 intermediários, 20 difíceis"')
    linhas.append('nivel_dificuldade: "Gradual (Básico ao Difícil)"')
    linhas.append('tempo_estimado_resolucao: "120 minutos"')
    linhas.append('status_de_revisao: "Homologado"')
    linhas.append("palavras_chave:")
    linhas.append('  - "biodiversidade"')
    linhas.append('  - "biomas brasileiros"')
    linhas.append('  - "hotspots ecológicos"')
    linhas.append('  - "serviços ecossistêmicos"')
    linhas.append('  - "extinção de espécies"')
    linhas.append('  - "Unidades de Conservação"')
    linhas.append('  - "SNUC"')
    linhas.append('  - "populações tradicionais"')
    linhas.append("fonte_bibliografica:")
    linhas.append('  - "BRASIL. Lei nº 9.985, de 18 de julho de 2000. Regulamenta o art. 225 da Constituição Federal, institui o Sistema Nacional de Unidades de Conservação da Natureza (SNUC). Diário Oficial da União, Brasília, DF, 2000."')
    linhas.append('  - "BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC): Educação é a Base. Brasília: MEC/SEB, 2018."')
    linhas.append('  - "ICMBIO. Instituto Chico Mendes de Conservação da Biodiversidade. Atlas das Unidades de Conservação Federais. Brasília: ICMBio, 2022."')
    linhas.append('  - "MMA. Ministério do Meio Ambiente. Livro Vermelho da Fauna Brasileira Ameaçada de Extinção. Brasília: MMA/ICMBio, 2018."')
    linhas.append('  - "PRIMACK, Richard B.; RODRIGUES, Efraim. Biologia da Conservação. Londrina: Planta, 2001."')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios: Preservação da Biodiversidade e Unidades de Conservação\n")

    # BÁSICAS 1 a 20
    linhas.append("## Nível Básico (Questões 01 a 20)\n")
    letras = ["A", "B", "C", "D", "E"]
    for i, (enun, alts, gab, exp) in enumerate(questoes_basicas, 1):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF09CI12 | dificuldade: basico | objeto: Preservação da biodiversidade e unidades de conservação -->")
        linhas.append(f"### Questão {i:02d}")
        linhas.append(f"{enun}\n")
        for let, alt in zip(letras, alts):
            linhas.append(f"- ({let}) {alt}")
        linhas.append("")
        linhas.append(f"> **Gabarito:** Alternativa ({gab}).")
        linhas.append(">")
        linhas.append(f"> **Justificativa:** {exp}\n")

    # INTERMEDIÁRIAS 21 a 40
    linhas.append("## Nível Intermediário (Questões 21 a 40)\n")
    for i, (enun, alts, gab, exp) in enumerate(questoes_intermediarias, 21):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF09CI12 | dificuldade: intermediario | objeto: Preservação da biodiversidade e unidades de conservação -->")
        linhas.append(f"### Questão {i:02d}")
        linhas.append(f"{enun}\n")
        for let, alt in zip(letras, alts):
            linhas.append(f"- ({let}) {alt}")
        linhas.append("")
        linhas.append(f"> **Gabarito:** Alternativa ({gab}).")
        linhas.append(">")
        linhas.append(f"> **Justificativa:** {exp}\n")

    # DIFÍCEIS 41 a 60
    linhas.append("## Nível Difícil (Questões 41 a 60)\n")
    for i, (enun, alts, gab, et1, et2) in enumerate(questoes_dificeis, 41):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF09CI12 | dificuldade: dificil | objeto: Preservação da biodiversidade e unidades de conservação -->")
        linhas.append(f"### Questão {i:02d}")
        linhas.append(f"{enun}\n")
        for let, alt in zip(letras, alts):
            linhas.append(f"- ({let}) {alt}")
        linhas.append("")
        linhas.append(f"> **Gabarito:** Alternativa ({gab}).")
        linhas.append(">")
        linhas.append(f"> - **Etapa 1:** {et1}")
        linhas.append(">")
        linhas.append(f"> - **Etapa 2:** {et2}\n")

    linhas.append("## Referências\n")
    linhas.append("- BRASIL. **Lei nº 9.985, de 18 de julho de 2000**. Regulamenta o art. 225 da Constituição Federal, institui o Sistema Nacional de Unidades de Conservação da Natureza (SNUC). Diário Oficial da União, Brasília, DF, 19 jul. 2000.")
    linhas.append("- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC): Educação é a Base**. Versão final. Brasília: MEC/SEB, 2018.")
    linhas.append("- INSTITUTO CHICO MENDES DE CONSERVAÇÃO DA BIODIVERSIDADE (ICMBIO). **Atlas das Unidades de Conservação Federais**. Brasília: ICMBio, 2022.")
    linhas.append("- MINISTÉRIO DO MEIO AMBIENTE (MMA). **Livro Vermelho da Fauna Brasileira Ameaçada de Extinção**. Brasília: MMA/ICMBio, 2018.")
    linhas.append("- PRIMACK, Richard B.; RODRIGUES, Efraim. **Biologia da Conservação**. Londrina: Planta, 2001.\n")

    conteudo = "\n".join(linhas)

    with open("temp_draft.md", "w", encoding="utf-8") as f:
        f.write(conteudo)
    print("temp_draft.md gerado com sucesso para o Cap 12!")

if __name__ == "__main__":
    main()

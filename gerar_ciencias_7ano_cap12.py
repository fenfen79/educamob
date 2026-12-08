# -*- coding: utf-8 -*-
"""
Script gerador da lista de exercícios de Ciências - 7º Ano - Capítulo 12
Habilidade: EF07CI13
Objeto: Efeito estufa e aquecimento global
Destino: content/fundamental-2/7-ano/ciencias/cap-12-efeito-estufa-aquecimento-global/ebooks/ef07ci13-exercicios.md
"""

import os
import subprocess
import re

questoes_basicas = [
    (
        "Qual é a distinção científica fundamental entre o efeito estufa natural e o aquecimento global antrópico?",
        [
            "O efeito estufa natural é um fenômeno biofísico espontâneo e vital que aquece a Terra em +33°C, enquanto o aquecimento global antrópico é o desequilíbrio térmico causado por emissões humanas excedentes.",
            "O efeito estufa ocorre apenas na estratosfera polar, enquanto o aquecimento global restringe-se às águas superficiais do Oceano Índico.",
            "O efeito estufa é provocado exclusivamente por poeiras espaciais, enquanto o aquecimento global decorre do resfriamento do manto da Terra.",
            "Ambos os termos referem-se a fraudes conceituais inexistentes desprovidas de comprovação em medições termométricas reais.",
            "O efeito estufa natural destrói a camada de ozônio e o aquecimento global gera oxigênio puro para a respiração animal."
        ],
        "A",
        "O efeito estufa natural mantém a temperatura média global em amenos +15°C (sem ele seria de -18°C congelando os mares); já o aquecimento global antrópico é a intensificação perigosa desse processo pela queima fóssil e desmatamento."
    ),
    (
        "Em qual faixa do espectro eletromagnético a superfície da Terra, aquecida pelo Sol, emite a maior parte de sua energia térmica em direção ao espaço?",
        [
            "Radiação infravermelha termal de ondas longas.",
            "Radiação gama de frequência ultra-alta.",
            "Luz visível de ondas curtas azuis.",
            "Radiação ultravioleta C de alta energia.",
            "Ondas de rádio de quilômetros de comprimento."
        ],
        "A",
        "Pela Lei de Wien, como a superfície da Terra possui temperatura média amena em torno de 288 K (+15°C), ela reemite energia para o espaço predominantemente no espectro do infravermelho termal de ondas longas (4 a 100 micrômetros)."
    ),
    (
        "Qual é o gás que mais contribui percentualmente para o efeito estufa natural da Terra, atuando como agente de retroalimentação térmica amplificadora?",
        [
            "O vapor de água (H₂O).",
            "O gás nitrogênio (N₂).",
            "O gás hélio (He).",
            "O gás xenônio (Xe).",
            "O monóxido de carbono (CO)."
        ],
        "A",
        "O vapor de água é responsável por cerca de 60% a 70% do efeito estufa natural do planeta; embora não seja controlado diretamente pelas chaminés industriais, ele amplifica o aquecimento iniciado por outros gases por retroalimentação positiva."
    ),
    (
        "Qual é o principal gás de efeito estufa diretamente emitido pelas atividades humanas a partir da queima de combustíveis fósseis e do desmatamento?",
        [
            "Dióxido de carbono (CO₂).",
            "Gás oxigênio (O₂).",
            "Gás argônio (Ar).",
            "Gás ozônio estratosférico (O₃).",
            "Gás nitrogênio diatômico (N₂)."
        ],
        "A",
        "O CO₂ é o principal forçante radiativo antrópico, tendo subido de 280 ppm na era pré-industrial para mais de 420 ppm na atualidade devido à queima maciça de carvão, derivados de petróleo, gás fóssil e queima de florestas."
    ),
    (
        "No que consiste o conceito de Potencial de Aquecimento Global (GWP - Global Warming Potential) utilizado pelo IPCC para comparar os gases estufa?",
        [
            "A capacidade que uma tonelada de determinado gás tem de absorver calor na atmosfera em 100 anos em comparação com uma tonelada de CO₂.",
            "A velocidade com que um gás se dissolve nas águas profundas de lagos polares no inverno ártico.",
            "A temperatura máxima de congelamento do gás quando exposto a radiações ultravioletas artificiais.",
            "O percentual de átomos de hidrogênio que uma molécula precisa perder para se transformar em fuligem.",
            "A densidade volumétrica do gás comparada rigorosamente à densidade da água destilada a quatro graus Celsius."
        ],
        "A",
        "O GWP quantifica o impacto radiativo de um composto ao longo de um horizonte temporal (geralmente 100 anos), tomando o CO₂ como referência padrão unitária ($GWP = 1$)."
    ),
    (
        "Qual é o Potencial de Aquecimento Global aproximado do gás metano (CH₄) em um horizonte temporal de 100 anos quando comparado ao CO₂?",
        [
            "Aproximadamente 28 a 30 vezes superior ao do CO₂.",
            "Exatamente idêntico ao do CO₂ (GWP = 1).",
            "Aproximadamente metade do potencial do CO₂ (GWP = 0,5).",
            "Mais de 500.000 vezes superior ao do CO₂.",
            "Menor do que zero porque o metano resfria a troposfera."
        ],
        "A",
        "Em 100 anos, uma tonelada de metano retém cerca de 28 a 30 vezes mais calor infravermelho na atmosfera do que uma tonelada de dióxido de carbono, sendo um gás de forçamento rápido de alta potência."
    ),
    (
        "Quais atividades antrópicas constituem as fontes primordiais de emissão do gás metano (CH₄) para a atmosfera terrestre?",
        [
            "Fermentação entérica de bovinos ruminantes, cultivo de arroz irrigado por inundação e decomposição anaeróbia em aterros e lixões.",
            "Fabricação de tijolos de argila cozida e circulação de bicicletas em ciclovias urbanas.",
            "Fotossíntese de florestas equatoriais e evaporação de salinas litorâneas marinhas.",
            "Produção de medicamentos homeopáticos e fiação têxtil de algodão orgânico.",
            "Pintura com tintas à base de água e pavimentação de calçadas de concreto com brita."
        ],
        "A",
        "O metano é gerado pela atividade de arqueias metanogênicas em ambientes anaeróbios: no rúmen de gado bovino (liberado por arrotos), no lodo de arrozais inundados e no lixo orgânico apodrecido de aterros."
    ),
    (
        "Qual gás de efeito estufa de altíssimo poder radiativo (cerca de 273 vezes superior ao CO₂) é emitido pelo uso excessivo de adubos nitrogenados no solo?",
        [
            "Óxido nitroso (N₂O).",
            "Gás hélio (He).",
            "Vapor d'água (H₂O).",
            "Gás hidrogênio (H₂).",
            "Dióxido de enxofre (SO₂)."
        ],
        "A",
        "O óxido nitroso (N₂O) resulta da desnitrificação incompleta de fertilizantes químicos nitrogenados no solo, possuindo GWP de 273 e sobrevivendo mais de um século na atmosfera, onde também degrada o ozônio."
    ),
    (
        "Quais compostos sintéticos fluoretados artificiais possuem Potencial de Aquecimento Global milhares de vezes superior ao do CO₂ e permanência milenar no ar?",
        [
            "Gases fluorados como o hexafluoreto de enxofre (SF₆) e os hidrofluorcarbonetos (HFCs).",
            "O gás nitrogênio diatômico e o gás argônio purificados.",
            "As cinzas vulcânicas de rochas basálticas continentais.",
            "O oxigênio molecular medicinal gerado em usinas criogênicas.",
            "O vapor d'água condensado nas folhas durante as noites de geada."
        ],
        "A",
        "Gases industriais fluorados criados pelo ser humano (como o $\text{SF}_6$, com $GWP \approx 23.500$) permanecem milênios na atmosfera retendo calor com extrema agressividade molecular."
    ),
    (
        "Qual é a meta central estabelecida no Acordo de Paris firmado por quase 200 países na COP21 em dezembro de 2015?",
        [
            "Limitar o aumento da temperatura média global a bem abaixo de 2°C, envidando esforços para restringir a no máximo 1,5°C acima dos níveis pré-industriais.",
            "Obrigar todos os países a abolirem completamente o uso de qualquer tipo de eletricidade até o ano de 2025.",
            "Transferir a capital política de todas as nações costeiras para o interior do continente antártico.",
            "Proibir o cultivo de grãos como feijão, arroz e trigo em todo o hemisfério sul do planeta.",
            "Promover a derrubada de florestas nativas para instalação de fazendas de criação intensiva de cavalos."
        ],
        "A",
        "O Acordo de Paris dita a contenção do aquecimento global abaixo de 2°C, com esforços focados no limite de 1,5°C até 2100, exigindo a neutralidade líquida de emissões (Net Zero) até meados deste século."
    ),
    (
        "Como a queima de combustíveis fósseis e o desmatamento provocam o fenômeno da acidificação dos oceanos?",
        [
            "O excesso de CO₂ atmosférico dissolve-se na água do mar formando ácido carbônico, que libera íons H⁺ e consome íons carbonato essenciais para corais e conchas.",
            "As cinzas da queima caem na água do mar transformando o cloreto de sódio em ácido clorídrico concentrado.",
            "O calor excessivo evapora todo o sal marinho fazendo com que a água dos oceanos se transforme em água destilada ácida.",
            "Os navios petroleiros despejam fertilizantes de nitrogênio que alimentam tubarões carnívoros no litoral.",
            "O aumento da temperatura impede a fotossíntese do fitoplâncton gerando precipitação de enxofre sólido."
        ],
        "A",
        "A absorção de CO₂ pelos oceanos forma $\text{H}_2\text{CO}_3 \rightleftharpoons \text{H}^+ + \text{HCO}_3^-$. Os prótons livres reagem com carbonato ($\text{CO}_3^{2-}$), impedindo a calcificação de corais, ostras e plânctons marinhos."
    ),
    (
        "Por quais dois mecanismos físicos aditivos o aquecimento global provoca a elevação do nível médio dos oceanos?",
        [
            "Pela dilatação térmica volumétrica da água do mar aquecida somada ao derretimento de geleiras continentais e calotas polares terrestres.",
            "Pelo aumento da rotação da Terra que empurra a água para os polos e pela evaporação de rios fluviais.",
            "Pela sedimentação de garrafas plásticas no leito abissal somada à atração gravitacional da Lua cheia.",
            "Pela proliferação desenfreada de baleias jubartes que ocupam volume físico maciço nas baías litorâneas.",
            "Pelo esmagamento de montanhas submarinas provocado pela pressão de ventos alísios equatoriais."
        ],
        "A",
        "A expansão térmica dos oceanos (que absorvem 90% do calor estufa excedente) responde por cerca de metade da subida do mar; a outra metade decorre do degelo de mantos de gelo terrestres da Groenlândia e montanhas."
    ),
    (
        "O que representa o fenômeno do branqueamento dos recifes de corais observado em oceanos tropicais aquecidos?",
        [
            "A expulsão ou morte das microalgas fotossintetizantes simbióticas (zooxantelas) devido ao estresse térmico, deixando visível o esqueleto branco de carbonato de cálcio.",
            "A pintura artificial de corais com tintas marinhas impermeabilizantes por mergulhadores de turismo.",
            "A deposição de camadas de sal de cozinha puro sobre os pólipos marinhos durante as marés baixas.",
            "A evolução biológica acelerada dos corais transformando-os em rochas calcárias sem vida vegetal.",
            "A blindagem natural dos recifes contra o ataque predatório de estrelas-do-mar carnívoras invasoras."
        ],
        "A",
        "Sob temperaturas da água superiores em apenas 1°C a 2°C à média histórica, a simbiose entre o pólipo do coral e as zooxantelas colapsa; sem as algas nutritivas e coloridas, o coral expõe seu esqueleto calcário e morre de inanição."
    ),
    (
        "Qual é a diferença entre as ações climáticas classificadas como de 'mitigação' e aquelas classificadas como de 'adaptação'?",
        [
            "A mitigação busca combater as causas reduzindo as emissões de gases estufa e capturando carbono; a adaptação busca enfrentar as consequências inevitáveis aumentando a resiliência das cidades.",
            "A mitigação reconstrói florestas em outros planetas; a adaptação proíbe o nascimento de novas crianças no Brasil.",
            "A mitigação foca exclusivamente na compra de protetor solar; a adaptação consiste em fechar todas as fábricas fabris.",
            "Ambas significam rigorosamente a mesma estratégia de mudar de cidade após uma enchente fluvial.",
            "A mitigação destrói barragens hidrelétricas e a adaptação incentiva a queima de óleo diesel fóssil."
        ],
        "A",
        "Mitigação atua na raiz do problema (energia solar, eólica, reflorestamento e eficiência para cortar emissões); adaptação atua nos efeitos já instalados (diques contra ressacas, variedades agrícolas resistentes e drenagem)."
    ),
    (
        "Como a transição energética global para fontes renováveis (solar e eólica) atua diretamente na contenção do aquecimento global?",
        [
            "Substitui a queima de combustíveis fósseis (carvão e gás) em termelétricas, eliminando emissões contínuas de bilhões de toneladas de CO₂ na geração elétrica.",
            "Resfria o núcleo de ferro fundido do planeta Terra por meio da absorção magnética dos ventos.",
            "Converte o dióxido de carbono da atmosfera em oxigênio líquido diretamente no interior dos painéis fotovoltaicos.",
            "Impede a incidência de qualquer raio solar sobre as lavouras agrícolas diminuindo a evaporação do solo.",
            "Elimina a necessidade de linhas de transmissão elétrica de cobre e alumínio nos centros urbanos."
        ],
        "A",
        "O setor elétrico global é historicamente o maior emissor individual de gases estufa pelo uso de carvão e gás fóssil; usinas solares fotovoltaicas e aerogeradores eólicos geram eletricidade sem queima de hidrocarbonetos."
    ),
    (
        "Qual papel as florestas tropicais maduras (como a Floresta Amazônica) desempenham no equilíbrio do clima global quando mantidas preservadas em pé?",
        [
            "Atuam como gigantescos sumidouros e reservatórios de carbono vivo estocado na madeira, além de reciclarem umidade atmosférica pelos rios voadores.",
            "Aquecem a atmosfera em dez graus por liberarem metano vulcânico através das raízes das seringueiras.",
            "Consomem todo o oxigênio do planeta durante o dia liberando monóxido de carbono asfixiante.",
            "Impedem a precipitação de chuvas sobre as bacias hidrográficas agrícolas do Centro-Sul brasileiro.",
            "Bloqueiam a passagem dos ventos polares provocando secas permanentes no litoral leste da América do Sul."
        ],
        "A",
        "Árvores absorvem CO₂ atmosférico pela fotossíntese e o estocam na biomassa lenhosa e raízes por séculos, além de evaporarem bilhões de litros de água por dia na transpiração que formam os rios voadores benéficos."
    ),
    (
        "O que estabelece a histórica 'Curva de Keeling' registrada continuamente desde 1958 no observatório de Mauna Loa no Havaí?",
        [
            "A comprovação observacional irrefutável da elevação contínua e acelerada da concentração média de CO₂ na atmosfera global ao longo de mais de 65 anos.",
            "A demonstração de que a temperatura da atmosfera terrestre diminuiu continuamente desde o fim da era glacial.",
            "A descoberta de que o gás oxigênio está desaparecendo da atmosfera em ritmo de dez por cento ao ano.",
            "O mapeamento de rotas migratórias sazonais de baleias azuis ao redor do equador geográfico pacífico.",
            "A comprovação de que o Sol está se apagando rapidamente transformando-se em uma estrela anã branca."
        ],
        "A",
        "Iniciada por Charles David Keeling, a série temporal de Mauna Loa atesta o aumento ininterrupto do CO₂ global de cerca de 315 ppm em 1958 para mais de 420 ppm na década de 2020, comprovando o impacto humano planetário."
    ),
    (
        "Por que é cientificamente incorreto afirmar que a ocorrência de uma nevasca severa no inverno europeu 'desmente o aquecimento global'?",
        [
            "Porque tempo meteorológico refere-se a variações locais passageiras de curto prazo, enquanto o clima é o padrão térmico estatístico médio de pelo menos trinta anos.",
            "Porque a neve que precipita no inverno moderno é composta exclusivamente por cinzas de chumbo industrial aquecidas.",
            "Porque tempestades de neve ocorrem unicamente em países que não assinaram o tratado ambiental de Paris.",
            "Porque o aquecimento global só afeta o hemisfério sul do planeta Terra deixando o hemisfério norte inalterado.",
            "Porque a presença de gelo nas ruas prova que o Sol parou de emitir radiação infravermelha de ondas longas."
        ],
        "A",
        "O clima avalia médias e desvios de décadas; além disso, a atmosfera mais quente evapora mais água dos oceanos, aumentando a umidade do ar que, ao colidir com massas de ar polar continentais no inverno, provoca nevascas volumosas."
    ),
    (
        "Qual é a relação de causa e efeito entre a degradação da camada de ozônio e o efeito estufa intensificado?",
        [
            "São fenômenos atmosféricos distintos em gases, causas e altitudes: o ozônio estratosférico filtra o ultravioleta e os gases estufa troposféricos retêm o infravermelho termal.",
            "Ambos são exatamente o mesmo fenômeno idêntico gerado unicamente pela evaporação de água de piscinas.",
            "O buraco na camada de ozônio permite que o calor do núcleo da Terra escape para a órbita de Marte.",
            "O efeito estufa ocorre na estratosfera e destrói o gás oxigênio transformando-o em vapor de mercúrio.",
            "A recuperação da camada de ozônio provoca a extinção definitiva de todas as espécies de plantas terrestres."
        ],
        "A",
        "O efeito estufa retém calor infravermelho de ondas longas na troposfera baixa por $\text{CO}_2$ e $\text{CH}_4$; a destruição da camada de ozônio ocorre na estratosfera alta por CFCs e expõe a Terra a raios ultravioleta (UV-B)."
    ),
    (
        "O que são os chamados 'Créditos de Carbono' negociados no mercado internacional de mitigação climática?",
        [
            "Certificados padronizados que atestam a não emissão ou a captura comprovada de uma tonelada de dióxido de carbono equivalente (1 tCO₂e) da atmosfera.",
            "Moedas de ouro maciço distribuídas pela ONU para países que fecham refinarias de petróleo no exterior.",
            "Descontos tributários aplicados exclusivamente na compra de aparelhos de ar-condicionado de alta potência.",
            "Títulos de dívida pública emitidos por governos municipais para financiar aterros sanitários a céu aberto.",
            "Autorizações perpétuas para desmatamento de florestas primárias sem exigência de compensação ambiental."
        ],
        "A",
        "Cada crédito de carbono equivale a 1 tonelada de $\text{CO}_2$ evitada ou sequestrada por projetos certificados (como restauração florestal ou energia eólica), permitindo que poluidores compensem suas emissões residuais."
    )
]

questoes_intermediarias = [
    (
        "Considere as características de absorção molecular dos gases atmosféricos perante a radiação eletromagnética. Por que o nitrogênio molecular (N₂) e o oxigênio molecular (O₂), que somados compõem 99% do ar seco, não atuam como gases de efeito estufa?",
        [
            "Porque são moléculas diatômicas homonucleares perfeitamente simétricas que não sofrem variação líquida em seu momento de dipolo elétrico durante suas vibrações, sendo transparentes ao infravermelho.",
            "Porque esses gases absorvem apenas ondas de rádio de comprimento quilométrico sem interagir com calor.",
            "Porque o oxigênio e o nitrogênio só existem no estado sólido cristalino no interior da baixa troposfera.",
            "Porque suas moléculas são tão grandes e pesadas que a radiação solar é refletida mecanicamente como em espelhos.",
            "Porque o N₂ e o O₂ possuem cargas elétricas positivas permanentes que repelem todos os fótons térmicos do Sol."
        ],
        "A",
        "Para absorver radiação na faixa do infravermelho, a vibração molecular deve alterar o momento de dipolo elétrico. Moléculas diatômicas com átomos idênticos ($\text{N}\equiv\text{N}$ e $\text{O}=\text{O}$) não possuem momento de dipolo variável, sendo 'invisíveis' ao calor infravermelho."
    ),
    (
        "No interior de um automóvel fechado estacionado sob o sol do meio-dia, a temperatura da cabine sobe de 25°C para mais de 55°C em menos de uma hora. Qual é a analogia física correta entre o comportamento dos vidros do carro e a ação dos gases de efeito estufa na atmosfera?",
        [
            "O vidro automotivo é transparente à radiação solar de ondas curtas (luz visível) mas opaco à radiação infravermelha de ondas longas reemitida pelo painel e bancos aquecidos, aprisionando o calor no interior.",
            "O vidro atua como uma lente de aumento que incendeia os tecidos dos assentos por meio de reações de fusão nuclear.",
            "O vidro impede a saída da luz visível transformando as ondas de luz amarela em partículas de carvão sólido.",
            "As janelas fechadas atraem o calor do asfalto por condução magnética direta através das rodas de borracha vulcanizada.",
            "O ar de dentro do carro decompõe-se espontaneamente liberando gás oxigênio líquido que aquece a cabine."
        ],
        "A",
        "A luz solar visível atravessa o vidro transparente e é absorvida pelo interior escuro, aquecendo-o; os objetos aquecidos emitem radiação infravermelha longa, que não consegue atravessar o vidro de volta, elevando a temperatura interna."
    ),
    (
        "Em um cenário de aquecimento global acelerado, o descongelamento do permafrost (solo permanentemente congelado das tundras da Sibéria, Alasca e Canadá) gera imensa preocupação na comunidade climatológica do IPCC. Qual mecanismo de 'feedback positivo' (retroalimentação amplificadora perigosa) o degelo do permafrost deflagra?",
        [
            "A matéria orgânica pré-histórica antes congelada sofre decomposição bacteriana anaeróbia rápida, liberando gigatoneladas de metano e CO₂ que aceleram ainda mais o aquecimento do planeta.",
            "O gelo derretido resfria o manto terrestre paralisando a movimentação de todas as placas tectônicas continentais.",
            "A liberação de água doce polar transforma os oceanos em rios navegáveis de alta salinidade e alcalinidade extrema.",
            "O solo exposto atua como um espelho de prata refletindo cem por cento da luz solar de volta para a órbita de Vênus.",
            "O degelo faz com que o gás nitrogênio da atmosfera seja absorvido pelo solo transformando a tundra em desertos de sal."
        ],
        "A",
        "O permafrost retém bilhões de toneladas de restos vegetais congelados há milênios; com o degelo, bactérias decompõem essa matéria orgânica e liberam pulsos massivos de $\text{CH}_4$ e $\text{CO}_2$, criando um ciclo vicioso de aquecimento incontrolável."
    ),
    (
        "O albedo planetário médio da Terra é de aproximadamente 0,30 (30% da radiação solar incidente é refletida de volta ao espaço sem ser absorvida). Com o derretimento do gelo marinho branco do Oceano Ártico, que possui albedo de 0,85, expondo a água líquida oceânica escura que possui albedo de apenas 0,07, qual consequência térmica ocorre na região polar?",
        [
            "A superfície escura do oceano absorve 93% da radiação solar incidente (em vez de refletir 85%), aquecendo a água e acelerando o derretimento do gelo remanescente (feedback do albedo).",
            "A perda de gelo faz com que o oceano resfrie instantaneamente atingindo temperaturas de sessenta graus negativos.",
            "A água escura reflete a totalidade da radiação solar para fora da órbita da Terra estabilizando o clima polar.",
            "O Oceano Ártico transforma-se em um deserto de areia movediça sem nenhuma molécula de água líquida livre.",
            "A evaporação oceânica cessa completamente impedindo qualquer formação de névoas ou ventos no norte polar."
        ],
        "A",
        "O gelo reflete a maioria da luz solar ($85\%$); a água aberta absorve quase tudo ($93\%$). A perda de gelo expõe água escura, que aquece mais e derrete mais gelo, mecanismo clássico de retroalimentação radiativa amplificadora no Ártico."
    ),
    (
        "Um estudo biogeoquímico analisou as emissões de gases de efeito estufa na agropecuária brasileira. Constatou-se que a substituição de pastagens degradadas com solo compactado por sistemas de Integração Lavoura-Pecuária-Floresta (ILPF) e melhoria da dieta bovina reduz significativamente a pegada de carbono da carne. Qual é a justificativa técnica dessa redução de emissões?",
        [
            "A forragem de melhor qualidade acelera a digestão no rúmen diminuindo a fermentação entérica e o metano expelido, enquanto as árvores do ILPF sequestram carbono em seus troncos.",
            "As árvores impedem que o gado respire oxigênio forçando os animais a realizarem fermentação alcoólica assintomática.",
            "O capim melhorado absorve os dejetos fecais instantaneamente transformando a celulose em ferro metálico no solo.",
            "O gado deixa de emitir dióxido de carbono pela respiração passando a realizar fotossíntese foliar em sua pele.",
            "A presença de árvores bloqueia a gravidade solar impedindo que o metano escape para a média troposfera."
        ],
        "A",
        "Dietas com leguminosas e concentrados diminuem o tempo de retenção ruminal da fibra, reduzindo as emissões de $\text{CH}_4$ por kg de carne, enquanto a biomassa arbórea consorciada fixa ativamente $\text{CO}_2$ atmosférico."
    ),
    (
        "A queima de combustíveis fósseis derivados de petróleo (como a gasolina e o diesel) adiciona carbono 'novo' ao ciclo biogeoquímico ativo da atmosfera, enquanto a queima de biocombustíveis sustentáveis (como o etanol de cana-de-açúcar) é considerada neutra em carbono em seu ciclo biológico direto. Qual é a razão dessa diferenciação biogeoquímica fundamental?",
        [
            "O carbono do combustível fóssil estava estocado no subsolo há centenas de milhões de anos fora do ciclo ativo, enquanto o carbono do etanol foi retirado recentemente da atmosfera pela fotossíntese da planta.",
            "O etanol não produz nenhuma molécula de gás carbônico durante sua combustão nos pistões de motores veiculares.",
            "O petróleo é um mineral metálico que consome oxigênio sem gerar resíduos gasosos após a queima completa.",
            "A gasolina queima sem liberar calor térmico operando exclusivamente por reações de fissão nuclear nos bicos injetores.",
            "O etanol é um hidrocarboneto fóssil extraído de rochas basálticas profundas desprovidas de matéria orgânica."
        ],
        "A",
        "Combustíveis fósseis injetam na atmosfera carbono aprisionado no manto sedimentar geológico há centenas de milhões de anos (acréscimo líquido); já a biomassa vegetal apenas recircula o carbono que a própria planta removeu do ar dias antes."
    ),
    (
        "Em um recife de corais na Grande Barreira de Corais da Austrália, cientistas registraram uma onda de calor marinha com anomalia térmica positiva de +2,5°C durante 8 semanas consecutivas. Qual desfecho ecológico foi documentado em relação à comunidade bentônica de corais pétreos?",
        [
            "Branqueamento maciço de corais por colapso simbiótico com algas zooxantelas, seguido de mortalidade generalizada de colônias e perda de biodiversidade da ictiofauna associada.",
            "Multiplicação acelerada de novos ramos de corais com fortalecimento da síntese de carbonato de cálcio calcário.",
            "Transformação de todos os pólipos de corais carnívoros em peixes teleósteos migradores de alta velocidade.",
            "Aumento em dez vezes da concentração de oxigênio dissolvido nas águas rasas pela respiração dos recifes.",
            "Desaparecimento total da água salgada ao redor dos recifes transformando o fundo do mar em rocha vulcânica seca."
        ],
        "A",
        "O estresse térmico prolongado deflagra a fotoinibição e toxicidade oxidativa nas zooxantelas; o pólipo expele as microalgas e perde sua principal fonte nutricional, provocando o branqueamento e a morte do recife."
    ),
    (
        "O Acordo de Paris introduziu o mecanismo das Contribuições Nacionalmente Determinadas (NDCs - Nationally Determined Contributions). O que representa a NDC de um país signatário perante o regime internacional de clima?",
        [
            "O compromisso público e soberano de metas voluntárias e progressivas de redução de emissões de gases estufa e medidas de adaptação estabelecidas pelo próprio país.",
            "O valor em dinheiro que o país é obrigado a pagar anualmente à sede da ONU em Nova York para manter embaixadas abertas.",
            "A quantidade máxima de turistas estrangeiros autorizados a entrar no território nacional durante o verão.",
            "O volume compulsório de petróleo que o país deve exportar para nações industrializadas do hemisfério norte.",
            "A proibição internacional do uso de tratores agrícolas em propriedades rurais com mais de cinco hectares."
        ],
        "A",
        "Cada nação define sua própria NDC com metas auditáveis de corte de emissões (como combate ao desmatamento, restauração de matas e energias limpas) revisadas a cada cinco anos com base no princípio da ambição progressiva."
    ),
    (
        "Por que as pequenas nações insulares de baixa altitude no Oceano Pacífico (como Tuvalu, Quiribati e Ilhas Marshall) e comunidades ribeirinhas de deltas fluviais estão entre as populações mais vulneráveis ao aquecimento global?",
        [
            "Porque a elevação do nível do mar provoca erosão costeira violenta, intrusão de água salgada em lençóis freáticos de água potável e risco real de inundação permanente de seus territórios.",
            "Porque essas ilhas estão localizadas exatamente sobre crateras de vulcões que entrarão em erupção diária no calor.",
            "Porque o aumento da temperatura do ar congela a água das praias impedindo a pesca artesanal de subsistência.",
            "Porque os recifes de coral dessas ilhas expandem seu tamanho esmagando todas as habitações de madeira do litoral.",
            "Porque a gravidade nessas ilhas diminui à medida que os oceanos aquecem fazendo os barcos flutuarem no ar."
        ],
        "A",
        "Com altitudes médias de apenas 1 a 2 metros acima do mar, nações insulares sofrem com a salinização de poços de água doce e solos agrícolas, perda de terras por marés de tempestade e a perspectiva de desaparecimento físico total."
    ),
    (
        "Como a queima da palhada de cana-de-açúcar e o desmatamento com queimadas na Amazônia impactam a dinâmica climática além da emissão direta de gases de efeito estufa?",
        [
            "Liberam carbono negro (fuligem) e aerossóis que absorvem radiação solar no ar, alteram a formação de nuvens e diminuem o albedo de geleiras andinas onde se depositam.",
            "Esterilizam a água dos rios fluviais transformando toda a bacia hidrográfica em salmoura comercial.",
            "Aumentam a umidade relativa do ar em cem por cento provocando nevascas contínuas em pleno verão equatorial.",
            "Eliminam todo o oxigênio da troposfera impedindo a decolagem de aeronaves comerciais em pistas locais.",
            "Provocam a rotação retrógrada da Terra alterando a sucessão regular dos dias e das noites."
        ],
        "A",
        "O carbono negro é um potente agente forçante radiativo de curta duração; suspenso no ar, ele absorve luz solar e aquece a atmosfera localmente; ao pousar sobre a neve dos Andes, escurece o gelo e acelera seu derretimento."
    ),
    (
        "Em um estudo de dendrocronologia e paleoclimatologia, cientistas perfuraram cilindros profundos de gelo na Antártica (testemunhos de gelo de Vostok e Dome C) com mais de 800.000 anos de idade. Como essas amostras milenares de gelo comprovam a relação histórica entre gases estufa e temperatura?",
        [
            "As bolhas de ar fóssil aprisionadas no gelo preservam a composição atmosférica original de cada época, revelando que picos de temperatura coincidiram perfeitamente com picos de CO₂ e CH₄ ao longo de centenas de milênios.",
            "O gelo fóssil não contém nenhuma bolha gasosa comprovando que o ar não existia no passado geológico.",
            "As amostras de gelo revelam que a concentração de CO₂ na era glacial era dez vezes superior à concentração atual.",
            "Os cilindros de gelo mostram que a temperatura da Terra permaneceu rigorosamente constante em zero grau Celsius por um milhão de anos.",
            "O estudo comprova que os oceanos surgiram na Terra há apenas duzentos anos após a Revolução Industrial."
        ],
        "A",
        "Bolhas de ar microscópicas presas em camadas anuais de gelo registram a atmosfera do passado; as análises isotópicas de oxigênio e hidrogênio mostram estreita correlação histórica entre concentração de gases estufa e ciclos de temperatura glacial/interglacial."
    ),
    (
        "Qual é o impacto do aquecimento global sobre a distribuição espacial e altimétrica de vetores transmissores de arboviroses, como o mosquito Aedes aegypti?",
        [
            "Permite a expansão do vetor para latitudes mais altas e cidades de maior altitude outrora frias, ampliando a população humana vulnerável à dengue, zika e chikungunya.",
            "Elimina completamente as fêmeas de mosquitos culicídeos em todo o continente americano pelo calor.",
            "Faz com que o mosquito passe a depositar seus ovos exclusivamente na água salgada do mar aberto.",
            "Transforma o vírus da dengue em uma bactéria fotossintetizante inofensiva para as células humanas.",
            "Restringe a ocorrência de picadas de mosquitos apenas a recintos fechados com ar-condicionado a quinze graus."
        ],
        "A",
        "Invernos amenos e noites mais quentes encurtam o ciclo de desenvolvimento das larvas do Aedes e aumentam a taxa de replicação viral (período de incubação extrínseca), expandindo a transmissão para regiões antes livres de arboviroses."
    ),
    (
        "Por que a técnica do plantio direto na palha, preconizada no Plano ABC (Agricultura de Baixo Carbono) do Brasil, é considerada uma ação eficaz de mitigação climática?",
        [
            "Porque evita o revolvimento do solo com arados, mantendo os resíduos vegetais na superfície e estocando matéria orgânica (carbono) no solo por décadas.",
            "Porque exige a queima de óleo diesel em fornos subterrâneos para aquecimento das raízes de soja.",
            "Porque elimina a necessidade de luz solar para o crescimento de grãos transgênicos de milho e trigo.",
            "Porque converte o dióxido de carbono do solo em minério de ferro sólido de alto valor comercial.",
            "Porque impede a infiltração de água das chuvas transformando o terreno agrícola em piso de asfalto liso."
        ],
        "A",
        "Ao não revolver o solo com gradagem, a oxidação bacteriana da matéria orgânica é contida, fixando carbono no solo como húmus estável, retendo umidade e reduzindo emissões de $\text{CO}_2$ e erosão."
    ),
    (
        "Em ecossistemas árticos, a redução do gelo marinho sobre o oceano força os ursos-polares (Ursus maritimus) a nadarem distâncias cada vez maiores para encontrar blocos estáveis de gelo onde caçam focas. Qual consequência demográfica e bioenergética atinge essas populações de grandes carnívoros?",
        [
            "Gasto energético colossal na natação em mar aberto, jejum forçado prolongado, perda acentuada de peso e colapso na taxa de reprodução e sobrevivência de filhotes.",
            "Aumento em cinco vezes no peso corporal médio de adultos decorrente da ingestão contínua de água marinha rica em sal.",
            "Adaptação instantânea dos ursos-polares que passam a voar na troposfera para caçar pássaros migratórios.",
            "Transformação de sua pelagem branca em escamas marinhas impermeáveis semelhantes às de tubarões.",
            "Extinção espontânea de todas as focas-aneladas decorrente do excesso de calor nas águas árticas."
        ],
        "A",
        "Sem o gelo marinho para emboscar focas, os ursos enfrentam balanço bioenergético negativo, queimando reservas de gordura essenciais para a gestação e amamentação, reduzindo drasticamente as populações no norte polar."
    ),
    (
        "Qual é o papel da chamada 'amplificação ártica' nas anomalias das correntes de jato (jet stream) e na intensificação de eventos meteorológicos extremos nas latitudes médias do Hemisfério Norte?",
        [
            "O Ártico aquece quase quatro vezes mais rápido que o equador, reduzindo o gradiente térmico meridional e tornando a corrente de jato ondulada e lenta, estagnando ondas de calor e secas severas por semanas.",
            "A amplificação ártica acelera a rotação da Terra fazendo com que os dias no hemisfério norte durem apenas seis horas.",
            "O calor no polo norte impede a circulação de massas de ar fazendo com que o vento pare de soprar na Europa.",
            "A corrente de jato transforma-se em um ciclone submarino permanente que esvazia as águas do Mar Mediterrâneo.",
            "O fenômeno elimina a existência das quatro estações do ano unificando o clima global em um outono permanente."
        ],
        "A",
        "A velocidade das correntes de jato da alta troposfera é impulsionada pela diferença de temperatura entre os polos e o equador. Conforme o Ártico aquece velozmente, o jato enfraquece e oscila em meandros gigantes que bloqueiam sistemas meteorológicos extremos no mesmo local."
    ),
    (
        "Como a acidificação dos oceanos compromete diretamente a formação de conchas e estruturas esqueléticas de moluscos bivalves (como ostras e mexilhões) e caracóis marinhos (pterópodes)?",
        [
            "O aumento de íons H⁺ livres reage com os íons carbonato (CO₃²⁻) formando bicarbonato (HCO₃⁻), reduzindo a saturação de carbonato de cálcio (CaCO₃) e dissolvendo estruturas calcárias.",
            "Os íons de cálcio da água do mar transformam-se espontaneamente em ouro puro que não adere às conchas.",
            "O pH baixo da água do mar evapora o tecido muscular dos moluscos sem afetar suas cascas duras.",
            "A acidez atrai bactérias terrestres que perfuram as conchas com ferramentas de silício microscópicas.",
            "Os moluscos passam a produzir conchas de sílica pura imunes a qualquer alteração de acidez química."
        ],
        "A",
        "A equação $\text{H}^+ + \text{CO}_3^{2-} \to \text{HCO}_3^-$ reduz a disponibilidade de carbonato livre na água do mar; sem carbonato suficiente, larvas de ostras e pterópodes não conseguem calcificar suas conchas, que sofrem corrosão química direta."
    ),
    (
        "Em cidades metropolitanas costeiras como Santos (SP) e Recife (PE), as prefeituras têm investido em obras de engenharia costeira e recuperação de manguezais. Por que essas medidas são classificadas cientificamente como ações de adaptação climática baseada em ecossistemas?",
        [
            "Porque manguezais intactos amortecem mecanicamente a energia de ressacas e ondas extremas e retêm sedimentos, protegendo a infraestrutura urbana contra a subida do nível do mar.",
            "Porque os manguezais absorvem toda a água do oceano impedindo a subida das marés gravitacionais lunares.",
            "Porque os caranguejos de manguezais atacam e destroem navios petroleiros que emitem dióxido de carbono.",
            "Porque a vegetação de mangue resfria a água do mar até transformá-la em blocos de gelo protetores contra tempestades.",
            "Porque o manguezal elimina a necessidade de construir sistemas de drenagem pluvial ou bueiros na cidade."
        ],
        "A",
        "A adaptação baseada em ecossistemas utiliza a resiliência natural: raízes entrelaçadas de manguezais dissipam a energia das ondas de ressacas marinhas, protegem a orla contra a erosão e fixam sedimentos, defendendo cidades litorâneas."
    ),
    (
        "Qual é a função do Painel Intergovernamental sobre Mudanças Climáticas (IPCC), criado em 1988 pela Organização Meteorológica Mundial (OMM) e pelo PNUMA?",
        [
            "Reunir milhares de cientistas do mundo inteiro para avaliar periodicamente a literatura científica revisada por pares e publicar relatórios consensuais que subsidiam decisões políticas globais.",
            "Comercializar petróleo e gás natural com desconto tarifário para países em desenvolvimento da América Latina.",
            "Financiar a construção de fábricas de automóveis movidos a carvão mineral em países do continente africano.",
            "Aplicar multas fiscais e embargar as fronteiras territoriais de nações que não cumprem metas ambientais.",
            "Substituir os governos eleitos de países poluidores por comitês de cientistas estrangeiros temporários."
        ],
        "A",
        "O IPCC não produz ciência primária nem dita leis coercitivas; ele realiza a mais rigorosa revisão sistemática da literatura científica mundial sobre a base física, impactos, vulnerabilidade e mitigação das mudanças climáticas para orientar governos."
    ),
    (
        "Por que as chamadas 'soluções baseadas na natureza' (como restauração florestal de bacias hidrográficas e proteção de áreas úmidas) são consideradas estratégias de triplo benefício na agenda climática contemporânea?",
        [
            "Porque sequestram carbono da atmosfera (mitigação), amortecem secas e enchentes extremas (adaptação) e protegem a biodiversidade e os mananciais de água potável.",
            "Porque substituem completamente a necessidade de reduzir a queima de combustíveis fósseis por indústrias petroquímicas.",
            "Porque geram eletricidade por fissão nuclear limpa diretamente nas raízes das árvores plantadas.",
            "Porque transformam a água da chuva em etanol combustível pronto para abastecer frotas de automóveis.",
            "Porque eliminam a necessidade de leis ambientais ou fiscalização territorial contra o desmatamento ilegal."
        ],
        "A",
        "Recuperar matas ciliares e manguezais estoca $\text{CO}_2$ na biomassa vegetal, regula a vazão hídrica prevenindo inundações e escassez, e preserva polinizadores e habitats da fauna, integrando mitigação, adaptação e conservação biológica."
    ),
    (
        "Como a meta de Neutralidade Líquida de Carbono (Net Zero) até o ano de 2050, recomendada pelo IPCC para cumprir o limite de 1,5°C, é matematicamente conceituada?",
        [
            "O equilíbrio estrito no qual todas as emissões antrópicas residuais inevitáveis de gases estufa são integralmente compensadas por remoções equivalentes por sumidouros (reflorestamento e captura de carbono).",
            "A proibição total e imediata de qualquer atividade humana que libere vapor d'água na atmosfera terrestre.",
            "A redução forçada da população humana global em noventa por cento através de restrições de imigração internacional.",
            "O consumo compulsório de alimentos sintéticos produzidos exclusivamente a partir de plástico reciclado.",
            "O congelamento artificial de todos os vulcões ativos da Terra por injeção de nitrogênio líquido em crateras."
        ],
        "A",
        "Net Zero não significa necessariamente emissão zero absoluta em todas as atividades, mas sim que qualquer emissão residual residual na economia seja balanceada na mesma proporção por remoção ativa equivalente por sumidouros florestais ou tecnológicos."
    )
]

questoes_dificeis = [
    (
        "O balanço de radiação planetário da Terra é expresso pela Lei de Stefan-Boltzmann ($I = \\sigma \\cdot T^4$, onde $\\sigma = 5{,}67 \\times 10^{-8} \\text{ W/(m}^2\\cdot\\text{K}^4)$). Sabendo que a Terra absorve da radiação solar líquida uma irradiância média de $I_{\\text{líquida}} = 240 \\text{ W/m}^2$ (após deduzir o albedo de $30\\%$), a temperatura efetiva teórica de emissão da Terra para o espaço no vácuo seria calculada por $T_{\\text{teórica}} = \\left(\\frac{240}{\\sigma}\\right)^{1/4} \\approx 255 \\text{ K}$ ($-18^\\circ\\text{C}$). Contudo, a temperatura média real medida na superfície da Terra é de $T_{\\text{real}} = 288 \\text{ K}$ ($+15^\\circ\\text{C}$) devido ao efeito estufa natural benéfico da atmosfera. Calcule a elevação térmica proporcionada pelo efeito estufa natural em graus Celsius ($^\\circ\\text{C}$) e a irradiância infravermelha total emitida pela superfície terrestre a 288 K em W/m²:",
        [
            "Elevação térmica de 33°C proporcionada pelo efeito estufa natural e irradiância emitida pela superfície de aproximadamente 390 W/m² (demonstrando que a atmosfera retém e devolve calor excedente ao solo).",
            "Elevação térmica de 15°C e irradiância de 240 W/m².",
            "Elevação térmica de 50°C e irradiância de 500 W/m².",
            "Elevação térmica de 3,3°C e irradiância de 288 W/m².",
            "Elevação térmica de 100°C e irradiância de 1.000 W/m²."
        ],
        "A",
        r"**Etapa 1: Cálculo da elevação térmica propiciada pelo efeito estufa natural.**" + "\n" + r"Temperatura real da superfície: $T_{\text{real}} = 288 \text{ K} = +15^\circ\text{C}$." + "\n" + r"Temperatura sem efeito estufa: $T_{\text{sem estufa}} = 255 \text{ K} = -18^\circ\text{C}$." + "\n" + r"$$\Delta T = T_{\text{real}} - T_{\text{sem estufa}} = 15 - (-18) = +33^\circ\text{C}$$",
        r"**Etapa 2: Determinação da irradiância emitida pela superfície a 288 K.**" + "\n" + r"Pela Lei de Stefan-Boltzmann ($I = \sigma \cdot T^4$):" + "\n" + r"$$I = 5{,}67 \times 10^{-8} \times (288)^4 \approx 5{,}67 \times 10^{-8} \times 6{,}8797 \times 10^9 \approx 390{,}08 \approx 390 \text{ W/m}^2$$" + "\n" + r"A superfície emite $390\text{ W/m}^2$, mas o topo da atmosfera emite apenas $240\text{ W/m}^2$ para o espaço. Os $150\text{ W/m}^2$ restantes são aprisionados pelos gases estufa e re-irradiados de volta para a Terra, mantendo a vida possível."
    ),
    (
        "Em uma propriedade rural com rebanho de $1.000 \\text{ bovinos}$ de corte criados em pastagem, estima-se que cada animal adulto emita em média $60 \\text{ kg de gás metano (CH}_4\\text{)}$ por ano por fermentação entérica (arrotos). Sabendo que o Potencial de Aquecimento Global do metano em horizonte de 100 anos é $GWP = 28$ (cada 1 tonelada de $\text{CH}_4$ equivale radiativamente a 28 toneladas de $\text{CO}_2$ equivalente - $\text{tCO}_2\text{e}$), calcule a massa total anual de metano emitida pelo rebanho em toneladas e determine a pegada de carbono correspondente em toneladas de $\text{CO}_2$ equivalente ($\text{tCO}_2\text{e/ano}$):",
        [
            "Emissão anual de 60 toneladas de CH₄ puro pelo rebanho, correspondendo a uma pegada de carbono de 1.680 toneladas de CO₂ equivalente (tCO₂e) por ano.",
            "Emissão anual de 6 toneladas de CH₄ e pegada de 168 tCO₂e/ano.",
            "Emissão anual de 600 toneladas de CH₄ e pegada de 16.800 tCO₂e/ano.",
            "Emissão anual de 60 toneladas de CH₄ e pegada de 60 tCO₂e/ano.",
            "Emissão anual de 120 toneladas de CH₄ e pegada de 3.360 tCO₂e/ano."
        ],
        "A",
        r"**Etapa 1: Cálculo da emissão anual de metano pelo rebanho bovino.**" + "\n" + r"Emissão unitária: $60 \text{ kg CH}_4\text{/animal/ano}$." + "\n" + r"Rebanho: $1.000 \text{ animais}$." + "\n" + r"$$M_{\text{metano}} = 1.000 \times 60 \text{ kg} = 60.000 \text{ kg} = 60{,}0 \text{ toneladas de CH}_4\text{/ano}$$",
        r"**Etapa 2: Conversão em toneladas de CO₂ equivalente ($\text{tCO}_2\text{e}$).**" + "\n" + r"Com $GWP = 28$:" + "\n" + r"$$\text{Emissões} = 60{,}0 \text{ t CH}_4 \times 28 \text{ tCO}_2\text{e/t CH}_4 = 1.680{,}0 \text{ tCO}_2\text{e/ano}$$" + "\n" + r"Apenas o rebanho dessa fazenda gera impacto de aquecimento equivalente a 1.680 toneladas de dióxido de carbono por ano, justificando pesquisas com suplementação alimentar para inibir bactérias metanogênicas ruminais."
    ),
    (
        "Um aterro sanitário municipal recebe resíduos orgânicos de uma cidade de $100.000 \\text{ habitantes}$, gerando uma vazão contínua de biogás de $500 \\text{ m}^3\\text{ por hora}$ com concentração de $60\\%$ de metano ($\text{CH}_4$) em volume ($300 \\text{ m}^3\\text{ de CH}_4\\text{/h}$, equivalente a cerca de $200 \\text{ kg de CH}_4\\text{ por hora}$). Se o aterro não queimar o gás, esse metano escapa livremente para a atmosfera. Se o aterro instalar um queimador (flare) ou motogerador termelétrico, todo o metano é oxidado a dióxido de carbono: $\\text{CH}_4 + 2 \\text{ O}_2 \\to \\text{CO}_2 + 2 \\text{ H}_2\\text{O}$ (massas molares: $\\text{CH}_4 = 16 \\text{ g/mol}$, $\\text{CO}_2 = 44 \\text{ g/mol}$, $GWP_{\\text{CH}_4} = 28$). Calcule a redução líquida de impacto climático promovida pela queima completa do biogás em uma única hora em termos de $\text{tCO}_2\text{ equivalente}$:",
        [
            "Redução líquida de 5,05 tCO₂e por hora gerada pela queima do metano (o impacto despenca de 5,60 tCO₂e de metano bruto para apenas 0,55 tCO₂e de CO₂ gerado na combustão).",
            "Redução líquida de 1,00 tCO₂e por hora.",
            "Redução líquida de 10,00 tCO₂e por hora.",
            "Redução líquida nula porque queimar o metano produz outro gás de efeito estufa com impacto idêntico.",
            "Redução líquida de 28,0 tCO₂e por hora."
        ],
        "A",
        r"**Etapa 1: Cálculo do impacto de aquecimento do metano bruto não queimado em 1 hora.**" + "\n" + r"Massa de $\text{CH}_4: 200 \text{ kg} = 0{,}20 \text{ tonelada}$." + "\n" + r"Impacto bruto: $\text{Impacto}_0 = 0{,}20 \text{ t CH}_4 \times 28 = 5{,}60 \text{ tCO}_2\text{e}$",
        r"**Etapa 2: Determinação da massa de CO₂ produzida na queima e balanço líquido.**" + "\n" + r"Pela estequiometria ($16 \text{ g de CH}_4 \to 44 \text{ g de CO}_2$):" + "\n" + r"$$M_{\text{CO}_2} = 0{,}20 \text{ t} \times \frac{44}{16} = 0{,}20 \times 2{,}75 = 0{,}55 \text{ tonelada de CO}_2$$" + "\n" + r"Como o $GWP$ do $\text{CO}_2$ é $1$, o impacto pós-queima é de apenas $0{,}55 \text{ tCO}_2\text{e}$." + "\n" + r"Redução líquida de impacto estufa obtida:" + "\n" + r"$$\Delta \text{Impacto} = 5{,}60 - 0{,}55 = 5{,}05 \text{ tCO}_2\text{e poupadas por hora}$$" + "\n" + r"Queimar o metano em aterros ou usinas de biogás diminui em mais de $90\%$ o seu potencial danoso de aquecimento planetário."
    ),
    (
        "Na análise de dilatação térmica oceânica global, os primeiros $1.000 \\text{ metros}$ de profundidade dos oceanos possuem volume de água de cerca de $V_0 = 3{,}60 \\times 10^8 \\text{ km}^3$ distribuídos sobre uma área oceânica total de $A = 3{,}60 \\times 10^8 \\text{ km}^2$. O coeficiente de dilatação volumétrica térmica da água do mar é de $\\gamma = 2{,}0 \\times 10^{-4} \\text{ }^\\circ\\text{C}^{-1}$. Se essa massa de água oceânica sofrer um aquecimento médio de $\\Delta T = 0{,}50^\\circ\\text{C}$ devido ao aprisionamento de calor pelo efeito estufa, calcule a variação de volume térmico líquido dos oceanos em quilômetros cúbicos (km³) e determine a elevação média resultante no nível do mar em centímetros (cm):",
        [
            "Expansão volumétrica de 36.000 km³ de água e elevação média de 10,0 centímetros no nível dos oceanos decorrente exclusivamente da dilatação térmica da água.",
            "Expansão de 3.600 km³ e elevação de 1,0 centímetro.",
            "Expansão de 72.000 km³ e elevação de 20,0 centímetros.",
            "Expansão de 360 km³ e elevação de 0,1 centímetro.",
            "Expansão de 18.000 km³ e elevação de 5,0 centímetros."
        ],
        "A",
        r"**Etapa 1: Cálculo da variação volumétrica térmica oceânica.**" + "\n" + r"Pela dilatação térmica ($\Delta V = V_0 \cdot \gamma \cdot \Delta T$):" + "\n" + r"$$\Delta V = (3{,}60 \times 10^8 \text{ km}^3) \times (2{,}0 \times 10^{-4} \text{ }^\circ\text{C}^{-1}) \times (0{,}50 \text{ }^\circ\text{C}) = 36.000 \text{ km}^3$$",
        r"**Etapa 2: Determinação da subida vertical da coluna de água dos oceanos.**" + "\n" + r"Subida vertical ($\Delta h = \frac{\Delta V}{A}$):" + "\n" + r"$$\Delta h = \frac{36.000 \text{ km}^3}{3{,}60 \times 10^8 \text{ km}^2} = 1{,}0 \times 10^{-4} \text{ km} = 0{,}10 \text{ metro} = 10{,}0 \text{ centímetros}$$" + "\n" + r"Apenas meio grau de aquecimento na coluna de água é suficiente para elevar o nível global do mar em 10 centímetros por simples expansão física molecular, antes mesmo de somar as águas do degelo de geleiras continentais."
    ),
    (
        "Um projeto certificado de reflorestamento socioambiental na Amazônia (REDD+) recuperou $2.000 \\text{ hectares}$ de pastagens degradadas com espécies florestais nativas de rápido e médio crescimento. Ao longo de 10 anos de desenvolvimento vegetal vigoroso, a floresta em recomposição sequestrou da atmosfera uma média de $15 \\text{ toneladas de CO}_2 \\text{ por hectare ao ano}$ (incorporadas na biomassa viva de troncos, galhos e raízes). Sabendo que no mercado voluntário de carbono cada crédito de carbono ($1 \\text{ tCO}_2\\text{e}$) é comercializado a 40,00 reais, calcule a massa total de CO₂ sequestrada nos 10 anos em toneladas e a receita financeira bruta gerada pelo projeto em reais:",
        [
            "Total de 300.000 toneladas de CO₂ sequestradas em 10 anos, gerando uma receita financeira bruta de 12.000.000,00 reais em créditos de carbono para a conservação e comunidade local.",
            "Total de 30.000 toneladas de CO₂ e receita de 1.200.000,00 reais.",
            "Total de 600.000 toneladas de CO₂ e receita de 24.000.000,00 reais.",
            "Total de 150.000 toneladas de CO₂ e receita de 6.000.000,00 reais.",
            "Total de 300.000 toneladas de CO₂ e receita de 3.000.000,00 reais."
        ],
        "A",
        r"**Etapa 1: Cálculo da massa acumulada de carbono sequestrado da atmosfera.**" + "\n" + r"Taxa anual: $15 \text{ tCO}_2\text{/ha/ano}$. Área: $2.000 \text{ ha}$. Tempo: $10 \text{ anos}$." + "\n" + r"$$M_{\text{CO}_2} = 2.000 \text{ ha} \times 15 \text{ t/ha/ano} \times 10 \text{ anos} = 300.000 \text{ toneladas de CO}_2\text{ sequestradas}$$",
        r"**Etapa 2: Determinação da receita bruta gerada pela valorização ambiental.**" + "\n" + r"Valor por crédito: 40,00 reais por $\text{tCO}_2$." + "\n" + r"$$\text{Receita} = 300.000 \text{ créditos} \times 40{,}00 \text{ reais} = 12.000.000{,}00 \text{ reais}$$" + "\n" + r"A restauração ecológica atua simultaneamente como sumidouro de mitigação climática e geradora de 12 milhões de reais para remuneração de serviços ambientais e empregos verdes locais."
    ),
    (
        "Em uma lavoura comercial de grãos de $1.000 \\text{ hectares}$, o agricultor aplicou uma adubação nitrogenada pesada utilizando $200 \\text{ kg de fertilizante nitrogenado solúvel por hectare}$ ($200.000 \\text{ kg de adubo no total}$). Estudos agronômicos indicam que cerca de $1{,}50\\%$ do nitrogênio aplicado perde-se para a atmosfera por desnitrificação incompleta na forma de óxido nitroso gasoso ($\text{N}_2\text{O}$), totalizando $3.000 \\text{ kg de N}_2\text{O}$ emitidos ($3{,}0 \\text{ toneladas de N}_2\text{O}$). Sabendo que o Potencial de Aquecimento Global do óxido nitroso é de $GWP = 273$ perante o CO₂, calcule a pegada de carbono equivalente dessa emissão de óxido nitroso em toneladas de $\text{CO}_2$ equivalente ($\text{tCO}_2\text{e}$) e determine a quantos quilômetros rodados por um carro a gasolina que emite $150 \\text{ gramas de CO}_2\\text{/km}$ essa adubação equivale:",
        [
            "Pegada de 819 toneladas de CO₂e de óxido nitroso, equivalente ao impacto de emissões de um automóvel a gasolina percorrendo aproximadamente 5.460.000 quilômetros.",
            "Pegada de 81,9 toneladas de CO₂e e equivalente a 546.000 quilômetros.",
            "Pegada de 819 toneladas de CO₂e e equivalente a 81.900 quilômetros.",
            "Pegada de 2.730 toneladas de CO₂e e equivalente a 18.200.000 quilômetros.",
            "Pegada de 300 toneladas de CO₂e e equivalente a 2.000.000 quilômetros."
        ],
        "A",
        r"**Etapa 1: Cálculo da pegada em toneladas de CO₂ equivalente.**" + "\n" + r"Massa de $\text{N}_2\text{O}: 3{,}0 \text{ toneladas}$." + "\n" + r"Com $GWP = 273$:" + "\n" + r"$$\text{Pegada} = 3{,}0 \text{ t N}_2\text{O} \times 273 \text{ tCO}_2\text{e/t N}_2\text{O} = 819{,}0 \text{ tCO}_2\text{e}$$",
        r"**Etapa 2: Determinação da distância veicular equivalente.**" + "\n" + r"Emissão veicular: $150 \text{ g/km} = 0{,}150 \text{ kg/km} = 0{,}000150 \text{ t/km}$." + "\n" + r"$$\text{Distância} = \frac{819 \text{ tCO}_2\text{e}}{0{,}000150 \text{ t/km}} = 5.460.000 \text{ quilômetros rodados}$$" + "\n" + r"Apenas 3 toneladas de óxido nitroso emitidas pelo solo agrícola geram o mesmo forçamento térmico de mais de 5,4 milhões de km rodados por um automóvel, ressaltando a urgência da adubação de precisão."
    ),
    (
        "Um parque de geração solar fotovoltaica com capacidade instalada de $50 \\text{ MW}$ gera em média $90.000 \\text{ MWh de eletricidade limpa por ano}$. Essa eletricidade substitui a geração de uma antiga usina termelétrica a óleo combustível que emitia $0{,}80 \\text{ tonelada de CO}_2$ para cada $1 \\text{ MWh}$ de energia gerada. Calcule a massa total anual de dióxido de carbono evitada de ser lançada na atmosfera pelo parque solar em toneladas de $\text{CO}_2$ e determine a quantidade de árvores nativas que precisariam ser plantadas para absorver essa mesma massa em um ano, sabendo que uma árvore adulta sequestra em média $20 \\text{ kg de CO}_2 \\text{ ao ano}$ ($0{,}020 \\text{ tCO}_2\\text{/árvore/ano}$):",
        [
            "Emissões evitadas de 72.000 toneladas de CO₂ por ano, correspondendo ao sequestro biológico anual de 3.600.000 árvores nativas adultas.",
            "Emissões evitadas de 7.200 toneladas de CO₂ e 360.000 árvores.",
            "Emissões evitadas de 90.000 toneladas de CO₂ e 4.500.000 árvores.",
            "Emissões evitadas de 72.000 toneladas de CO₂ e 720.000 árvores.",
            "Emissões evitadas de 36.000 toneladas de CO₂ e 1.800.000 árvores."
        ],
        "A",
        r"**Etapa 1: Determinação da massa anual de CO₂ fóssil evitada.**" + "\n" + r"Geração anual: $90.000 \text{ MWh}$. Fator de emissão termelétrico evitado: $0{,}80 \text{ tCO}_2\text{/MWh}$." + "\n" + r"$$M_{\text{evitada}} = 90.000 \text{ MWh} \times 0{,}80 \text{ tCO}_2\text{/MWh} = 72.000 \text{ toneladas de CO}_2\text{/ano}$$",
        r"**Etapa 2: Cálculo do equivalente em árvores nativas de reflorestamento.**" + "\n" + r"Sequestro por árvore: $20 \text{ kg} = 0{,}020 \text{ tonelada de CO}_2\text{/árvore/ano}$." + "\n" + r"$$N_{\text{árvores}} = \frac{72.000 \text{ tCO}_2}{0{,}020 \text{ t/árvore}} = 3.600.000 \text{ árvores}$$" + "\n" + r"A operação do parque solar fotovoltaico poupa à atmosfera o equivalente a uma floresta inteira de 3,6 milhões de árvores adultas trabalhando continuamente em sequestro de carbono a cada ano."
    ),
    (
        "Em um cenário de modelagem climática do IPCC, as emissões globais de gases de efeito estufa somam atualmente cerca de $50 \\text{ bilhões de toneladas de CO}_2 \\text{ equivalente por ano}$ ($50 \\text{ GtCO}_2\\text{e/ano}$). Para limitar o aquecimento global em $1{,}5^\\circ\\text{C}$ até 2100 segundo o Acordo de Paris, a meta mandatória exige cortar as emissões globais em $45\\%$ até o ano de 2030 em relação ao nível de 2010 ($40 \\text{ GtCO}_2\\text{e/ano}$). Calcule o teto máximo de emissões globais permitidas em 2030 em gigatoneladas ($\text{GtCO}_2\\text{e/ano}$) e a redução absoluta necessária a partir do nível atual de 50 GtCO₂e/ano:",
        [
            "Teto máximo de emissões de 22,0 GtCO₂e/ano em 2030, exigindo um corte absoluto de 28,0 gigatoneladas de emissões anuais a partir do nível atual de 50 GtCO₂e/ano.",
            "Teto de 35,0 GtCO₂e/ano e corte absoluto de 15,0 GtCO₂e/ano.",
            "Teto de 27,5 GtCO₂e/ano e corte absoluto de 22,5 GtCO₂e/ano.",
            "Teto de 10,0 GtCO₂e/ano e corte absoluto de 40,0 GtCO₂e/ano.",
            "Teto de 20,0 GtCO₂e/ano e corte absoluto de 30,0 GtCO₂e/ano."
        ],
        "A",
        r"**Etapa 1: Cálculo do teto máximo de emissões em 2030 com base na meta de corte de 45% sobre 2010.**" + "\n" + r"Emissões de referência de 2010: $40{,}0 \text{ GtCO}_2\text{e/ano}$." + "\n" + r"Corte exigido de $45\%$ ($0{,}45$), deixando um teto de $55\%$ ($0{,}55$):" + "\n" + r"$$\text{Teto}_{2030} = 40{,}0 \times (1 - 0{,}45) = 40{,}0 \times 0{,}55 = 22{,}0 \text{ GtCO}_2\text{e/ano}$$",
        r"**Etapa 2: Determinação da redução absoluta a partir da taxa atual de 50 Gt.**" + "\n" + r"$$\Delta E = 50{,}0 - 22{,}0 = 28{,}0 \text{ GtCO}_2\text{e/ano de corte absoluto}$$" + "\n" + r"A humanidade precisa eliminar 28 bilhões de toneladas de poluição climática por ano até 2030, demonstrando a magnitude sem precedentes da transição industrial e energética requerida pelo Acordo de Paris."
    ),
    (
        "Um estudo de acidificação oceânica avaliou a concentração hidrogeniônica $[\\text{H}^+]$ da água do mar superficial. Na era pré-industrial, o pH médio dos oceanos era de $8{,}20$, o que corresponde a uma concentração de íons hidrogênio de $[\\text{H}^+]_0 = 10^{-8{,}20} \\approx 6{,}31 \\times 10^{-9} \\text{ mol/L}$. Devido à absorção de centenas de bilhões de toneladas de $\text{CO}_2$ de queima fóssil pela hidrosfera, o pH médio atual caiu para $8{,}10$, correspondendo a $[\\text{H}^+]_1 = 10^{-8{,}10} \\approx 7{,}94 \\times 10^{-9} \\text{ mol/L}$. Calcule o aumento percentual relativo na concentração de íons $\text{H}^+$ ácidos dissolvidos na água do mar entre a era pré-industrial e a atualidade:",
        [
            "Aumento de aproximadamente 25,8% na acidez efetiva (concentração de íons H⁺) das águas superficiais oceânicas em escala planetária.",
            "Aumento de 10,0% na acidez efetiva.",
            "Aumento de 1,2% na acidez efetiva.",
            "Aumento de 50,0% na acidez efetiva.",
            "Aumento de 100,0% na acidez efetiva."
        ],
        "A",
        r"**Etapa 1: Equacionamento das concentrações hidrogeniônicas.**" + "\n" + r"$[\text{H}^+]_0 = 10^{-8{,}20} \approx 6{,}3096 \times 10^{-9} \text{ mol/L}$." + "\n" + r"$[\text{H}^+]_1 = 10^{-8{,}10} \approx 7{,}9433 \times 10^{-9} \text{ mol/L}$." + "\n" + r"Variação absoluta: $\Delta [\text{H}^+] = (7{,}9433 - 6{,}3096) \times 10^{-9} = 1{,}6337 \times 10^{-9} \text{ mol/L}$.",
        r"**Etapa 2: Cálculo da elevação percentual da acidez marinha.**" + "\n" + r"$$\text{Aumento (\%)} = \frac{1{,}6337 \times 10^{-9}}{6{,}3096 \times 10^{-9}} \times 100 \approx 25{,}89\% \approx 25{,}8\%$$" + "\n" + r"Como o pH é uma escala logarítmica, uma queda de apenas 0,10 unidade de pH representa um aumento de quase $26\%$ na concentração de prótons ácidos no mar, corroendo carapaças de corais e moluscos bivalves."
    ),
    (
        "Uma frota municipal de transporte público com $500 \\text{ ônibus}$ convencionais a diesel fóssil roda em média $60.000 \\text{ km por ônibus ao ano}$ ($30.000.000 \\text{ km/ano no total da frota}$). Cada ônibus a diesel emite $1{,}20 \\text{ kg de CO}_2 \\text{ por km rodado}$. A prefeitura contratou a eletrificação completa de toda a frota, substituindo os 500 ônibus a diesel por ônibus elétricos modernos abastecidos com eletricidade solar fotovoltaica com emissão de carbono zero. Calcule a massa total anual de dióxido de carbono fóssil que deixará de ser emitida para a atmosfera da cidade em toneladas de $\text{CO}_2$ e determine a economia cumulativa de emissões em 10 anos de operação da frota limpa:",
        [
            "Redução anual de 36.000 toneladas de CO₂ e redução cumulativa de 360.000 toneladas de CO₂ evitadas em 10 anos de operação da frota pública eletrificada.",
            "Redução anual de 18.000 toneladas de CO₂ e cumulativa de 180.000 toneladas em 10 anos.",
            "Redução anual de 3.600 toneladas de CO₂ e cumulativa de 36.000 toneladas em 10 anos.",
            "Redução anual de 72.000 toneladas de CO₂ e cumulativa de 720.000 toneladas em 10 anos.",
            "Redução anual de 50.000 toneladas de CO₂ e cumulativa de 500.000 toneladas em 10 anos."
        ],
        "A",
        r"**Etapa 1: Cálculo da emissão anual da frota a óleo diesel fóssil.**" + "\n" + r"Quilometragem anual da frota: $500 \text{ ônibus} \times 60.000 \text{ km} = 30.000.000 \text{ km/ano}$." + "\n" + r"Emissão anual em kg e toneladas:" + "\n" + r"$$M_{\text{anual}} = 30.000.000 \text{ km} \times 1{,}20 \text{ kg/km} = 36.000.000 \text{ kg} = 36.000 \text{ toneladas de CO}_2\text{/ano}$$",
        r"**Etapa 2: Determinação da mitigação acumulada em 10 anos de transição limpa.**" + "\n" + r"$$M_{10\text{ anos}} = 36.000 \text{ t/ano} \times 10 \text{ anos} = 360.000 \text{ toneladas de CO}_2\text{ evitadas}$$" + "\n" + r"A eletrificação dos ônibus municipais poupa mais de 360 mil toneladas de gases estufa em uma década, além de eliminar a fuligem de material particulado que provoca asma em crianças nas ruas."
    ),
    (
        "Em um experimento de paleoclimatologia em laboratório, simulou-se a variação na concentração de $\text{CO}_2$ atmosférico ao longo de um ciclo glacial-interglacial de 100.000 anos. No auge do período glacial (era do gelo), a concentração atmosférica era de $C_0 = 180 \\text{ ppm}$. No período interglacial pré-industrial, subiu para $C_1 = 280 \\text{ ppm}$ ($+100 \\text{ ppm}$ em cerca de 10.000 anos). Já no período antrópico moderno (1850 a 2024), a concentração saltou de $280 \\text{ ppm}$ para $420 \\text{ ppm}$ ($+140 \\text{ ppm}$ em apenas 174 anos). Calcule a taxa média de aumento anual de $\text{CO}_2$ na transição glacial natural em ppm/ano e a taxa média anual no período antrópico industrial, determinando a razão de aceleração provocada pelas emissões humanas:",
        [
            "Taxa natural de 0,010 ppm/ano versus taxa antrópica de aproximadamente 0,805 ppm/ano, comprovando que as emissões humanas aceleraram o acúmulo de carbono em mais de 80 vezes perante os ciclos geológicos naturais.",
            "Taxa natural de 0,10 ppm/ano versus taxa antrópica de 0,20 ppm/ano (razão de 2 vezes).",
            "Taxa natural de 1,00 ppm/ano versus taxa antrópica de 1,40 ppm/ano (razão de 1,4 vez).",
            "Taxa natural de 0,001 ppm/ano versus taxa antrópica de 0,008 ppm/ano (razão de 8 vezes).",
            "Taxa natural e taxa antrópica rigorosamente idênticas sem nenhuma aceleração comprovada."
        ],
        "A",
        r"**Etapa 1: Cálculo das taxas de variação temporal de CO₂.**" + "\n" + r"Transição glacial natural: $\Delta C_{\text{natural}} = 280 - 180 = 100 \text{ ppm}$ em $10.000 \text{ anos}$:" + "\n" + r"$$T_{\text{natural}} = \frac{100 \text{ ppm}}{10.000 \text{ anos}} = 0{,}010 \text{ ppm/ano}$$" + "\n" + r"Período industrial antrópico: $\Delta C_{\text{antrópica}} = 420 - 280 = 140 \text{ ppm}$ em $174 \text{ anos}$:" + "\n" + r"$$T_{\text{antrópica}} = \frac{140 \text{ ppm}}{174 \text{ anos}} \approx 0{,}8046 \approx 0{,}805 \text{ ppm/ano}$$",
        r"**Etapa 2: Determinação da razão de aceleração antrópica.**" + "\n" + r"$$\text{Aceleração} = \frac{0{,}805 \text{ ppm/ano}}{0{,}010 \text{ ppm/ano}} \approx 80{,}5 \text{ vezes}$$" + "\n" + r"A queima maciça de fósseis injeta carbono na atmosfera a uma velocidade mais de 80 vezes superior aos processos geológicos naturais mais intensos do planeta Terra, impedindo a adaptação evolutiva das espécies."
    ),
    (
        "Um modelo bioclimático avaliou o impacto do aumento da temperatura média global sobre a produtividade de uma grande bacia produtora de milho no Brasil Central. Para cada $1{,}0^\\circ\\text{C}$ de aquecimento médio estival acima do ótimo fisiológico da cultura ($25^\\circ\\text{C}$), a taxa de abortamento floral e estresse hídrico reduz a produtividade em $8{,}0\\%$. Em uma fazenda que produz em média $8.000 \\text{ kg de milho por hectare}$ em $5.000 \\text{ hectares}$ ($40.000 \\text{ toneladas de grãos/safra}$), calcule a quebra total de safra em toneladas e o prejuízo econômico anual se a temperatura regional subir $2{,}0^\\circ\\text{C}$ sem adoção de medidas de adaptação, sabendo que a saca de milho de $60 \\text{ kg}$ é cotada a 60,00 reais (1,00 real por kg de milho):",
        [
            "Quebra de safra de 6.400 toneladas de milho (16,0% de perda produtiva) e prejuízo financeiro anual de 6.400.000,00 reais para o produtor.",
            "Quebra de safra de 3.200 toneladas e prejuízo de 3.200.000,00 reais.",
            "Quebra de safra de 8.000 toneladas e prejuízo de 8.000.000,00 reais.",
            "Quebra de safra de 1.600 toneladas e prejuízo de 1.600.000,00 reais.",
            "Quebra de safra de 12.800 toneladas e prejuízo de 12.800.000,00 reais."
        ],
        "A",
        r"**Etapa 1: Cálculo da perda percentual e quebra física de safra com aquecimento de +2°C.**" + "\n" + r"Taxa de perda por grau: $8{,}0\%/^\circ\text{C}$." + "\n" + r"Perda total com $+2{,}0^\circ\text{C}$: $2 \times 8{,}0\% = 16{,}0\%$ ($0{,}16$)." + "\n" + r"Produção normal esperada: $40.000 \text{ toneladas de milho}$." + "\n" + r"Quebra física de produção:" + "\n" + r"$$\Delta P = 40.000 \text{ toneladas} \times 0{,}16 = 6.400 \text{ toneladas de milho perdidas}$$",
        r"**Etapa 2: Determinação do prejuízo financeiro anual.**" + "\n" + r"Preço: 1,00 real por kg de milho (1.000,00 reais por tonelada):" + "\n" + r"$$\text{Prejuízo} = 6.400 \text{ toneladas} \times 1.000{,}00 \text{ reais/t} = 6.400.000{,}00 \text{ reais}$$" + "\n" + r"O aquecimento global compromete diretamente a segurança alimentar e a viabilidade econômica do agronegócio, exigindo investimentos urgentes em cultivares adaptadas ao estresse térmico."
    ),
    (
        "Em uma metrópole litorânea com $500.000 \\text{ habitantes}$, a elevação projetada de $50 \\text{ centímetros}$ no nível do mar até o ano de 2070 ameaça inundar uma área urbanizada costeira de $10 \\text{ km}^2$ ($10.000.000 \\text{ m}^2$). Para proteger a cidade contra ressacas marinhas, a prefeitura elaborou um plano de adaptação composto pela construção de um dique marinho de concreto armado de $10 \\text{ km de extensão}$ a um custo de 150.000.000,00 reais e a restauração de $500 \\text{ hectares de manguezais costeiros}$ por 20.000.000,00 reais (custo total de adaptação de 170.000.000,00 reais). Se o valor dos imóveis, redes elétricas e infraestrutura preservados da destruição atinge 3.400.000.000,00 reais, calcule a razão benefício-custo da intervenção preventiva de adaptação climática:",
        [
            "Razão benefício-custo de 20,0 (cada 1 real investido preventivamente em obras de adaptação e manguezais resguarda 20,00 reais em patrimônio público e privado contra inundações).",
            "Razão benefício-custo de 10,0.",
            "Razão benefício-custo de 5,0.",
            "Razão benefício-custo de 50,0.",
            "Razão benefício-custo de 2,0."
        ],
        "A",
        r"**Etapa 1: Consolidação dos custos e benefícios da adaptação.**" + "\n" + r"Custo total do plano de adaptação: $150.000.000{,}00 + 20.000.000{,}00 = 170.000.000{,}00 \text{ reais}$." + "\n" + r"Patrimônio e ativos protegidos: $3.400.000.000{,}00 \text{ reais}$.",
        r"**Etapa 2: Cálculo da razão benefício-custo.**" + "\n" + r"$$\text{Razão} = \frac{3.400.000.000{,}00 \text{ reais}}{170.000.000{,}00 \text{ reais}} = 20{,}0$$" + "\n" + r"O planejamento de adaptação climática urbana apresenta alto retorno econômico e social, comprovando que prevenir o impacto do nível do mar é vinte vezes mais barato do que arcar com a reconstrução de bairros destruídos por ressacas."
    ),
    (
        "Um biodigestor anaeróbio instalado em uma granja de suínos com $5.000 \\text{ animais}$ trata diariamente todos os dejetos líquidos gerados. O sistema capta $800 \\text{ m}^3\\text{ de metano (CH}_4\\text{) puro por dia}$. Em vez de queimar o gás em tocha simples (flare), a granja canaliza o metano para um motogerador que converte essa energia em eletricidade limpa com rendimento de $35\\%$, substituindo a compra de energia da rede elétrica fóssil. Sabendo que o poder calorífico do metano é $36 \\text{ MJ/m}^3$ e que $1 \\text{ kWh} = 3{,}6 \\text{ MJ}$, calcule a energia elétrica diária gerada pela granja em kWh e a receita anual obtida sabendo que o valor compensado de energia na concessionária é de 0,60 real por kWh gerado:",
        [
            "Geração diária de 2.800 kWh de eletricidade limpa e receita anual de 613.200,00 reais gerada pela valorização energética do biometano suinícola.",
            "Geração diária de 1.400 kWh e receita de 306.600,00 reais.",
            "Geração diária de 5.600 kWh e receita de 1.226.400,00 reais.",
            "Geração diária de 2.800 kWh e receita de 100.000,00 reais.",
            "Geração diária de 800 kWh e receita de 175.200,00 reais."
        ],
        "A",
        r"**Etapa 1: Cálculo da energia calorífica e conversão elétrica em 24 horas.**" + "\n" + r"Energia química bruta: $800 \text{ m}^3 \times 36 \text{ MJ/m}^3 = 28.800 \text{ MJ/dia}$." + "\n" + r"Com rendimento de $35\%$ ($0{,}35$):" + "\n" + r"$$E_{\text{elétrica}} = 28.800 \text{ MJ} \times 0{,}35 = 10.080 \text{ MJ/dia}$$" + "\n" + r"Convertendo para kWh ($1 \text{ kWh} = 3{,}6 \text{ MJ}$):" + "\n" + r"$$\text{Geração} = \frac{10.080 \text{ MJ}}{3{,}6 \text{ MJ/kWh}} = 2.800 \text{ kWh/dia}$$",
        r"**Etapa 2: Determinação da receita anual gerada.**" + "\n" + r"Geração anual: $2.800 \text{ kWh/dia} \times 365 \text{ dias} = 1.022.000 \text{ kWh/ano}$." + "\n" + r"$$\text{Receita} = 1.022.000 \text{ kWh} \times 0{,}60 \text{ real/kWh} = 613.200{,}00 \text{ reais/ano}$$" + "\n" + r"O biodigestor transforma um passivo poluidor de chorume e gás de efeito estufa em mais de 600 mil reais anuais de bioeletricidade limpa para o produtor rural."
    ),
    (
        "Em um reservatório hidrelétrico tropical, a decomposição anaeróbia de vegetação afogada na época do enchimento da represa emite anualmente $50.000 \\text{ toneladas de metano (CH}_4\\text{)}$ por borbulhamento na superfície e turbinas ($GWP = 28$). No mesmo período, a hidrelétrica gera $10.000.000 \\text{ MWh de eletricidade}$ ($10 \\text{ TWh}$). Calcule a pegada de emissão líquida de gases de efeito estufa da hidrelétrica expressa em gramas de $\text{CO}_2$ equivalente por quilowatt-hora gerado ($\text{gCO}_2\text{e/kWh}$) e compare com uma termelétrica a carvão que emite $900 \\text{ gCO}_2\\text{e/kWh}$:",
        [
            "Emissão de 140 gCO₂e/kWh pela hidrelétrica tropical, representando um impacto de carbono cerca de 6,4 vezes menor do que o de uma usina termelétrica a carvão mineral (900 gCO₂e/kWh).",
            "Emissão de 500 gCO₂e/kWh e impacto idêntico ao do carvão.",
            "Emissão de 14 gCO₂e/kWh e impacto 64 vezes menor.",
            "Emissão de 900 gCO₂e/kWh e impacto idêntico ao do carvão.",
            "Emissão de zero gCO₂e/kWh porque represas não emitem nenhum gás."
        ],
        "A",
        r"**Etapa 1: Determinação da emissão total anual em toneladas de CO₂ equivalente.**" + "\n" + r"Massa de $\text{CH}_4: 50.000 \text{ toneladas/ano}$." + "\n" + r"Com $GWP = 28$:" + "\n" + r"$$\text{Emissões} = 50.000 \times 28 = 1.400.000 \text{ tCO}_2\text{e/ano} = 1{,}40 \times 10^{12} \text{ gCO}_2\text{e/ano}$$",
        r"**Etapa 2: Cálculo da intensidade de carbono por kWh gerado.**" + "\n" + r"Energia total gerada: $10.000.000 \text{ MWh} = 10^{10} \text{ kWh}$." + "\n" + r"$$\text{Intensidade} = \frac{1{,}40 \times 10^{12} \text{ gCO}_2\text{e}}{10^{10} \text{ kWh}} = 140 \text{ gCO}_2\text{e/kWh}$$" + "\n" + r"Embora hidrelétricas tropicais emitam metano por vegetação submersa, sua intensidade ($140\text{ g/kWh}$) permanece mais de seis vezes inferior à de termelétricas a carvão ($900\text{ g/kWh}$), ressaltando a importância do desmatamento prévio das bacias antes do barramento."
    ),
    (
        "Uma família de 4 pessoas realizou um inventário de sua pegada de carbono doméstica anual. As emissões diretas de queima de gasolina em dois carros totalizaram $4{,}50 \\text{ tCO}_2\\text{/ano}$, o consumo elétrico residencial gerou $0{,}50 \\text{ tCO}_2\\text{/ano}$ e o consumo de carne bovina e lixo gerou $3{,}00 \\text{ tCO}_2\\text{/ano}$ (pegada total de $8{,}00 \\text{ tCO}_2\\text{/ano}$, ou $2{,}00 \\text{ tCO}_2\\text{ per capita}$). A família decidiu atingir a Neutralidade Líquida de Carbono (Net Zero) familiar: trocou um dos carros por bicicleta e transporte público (cortando $2{,}00 \\text{ tCO}_2\\text{/ano}$), reduziu o desperdício de alimentos (cortando $1{,}00 \\text{ tCO}_2\\text{/ano}$) e compensou as $5{,}00 \\text{ tCO}_2\\text{ residuais}$ comprando créditos de carbono de reflorestamento a 50,00 reais por tonelada. Calcule a redução percentual obtida pelas mudanças de hábito e o investimento anual em compensação florestal em reais:",
        [
            "Redução de 37,5% nas emissões diretas por mudanças de hábitos de mobilidade e consumo, com investimento anual de 250,00 reais na compra de créditos de carbono para atingir a neutralidade líquida total.",
            "Redução de 50,0% nas emissões e investimento de 500,00 reais.",
            "Redução de 25,0% nas emissões e investimento de 100,00 reais.",
            "Redução de 37,5% nas emissões e investimento de 1.000,00 reais.",
            "Redução de 10,0% nas emissões e investimento de 50,00 reais."
        ],
        "A",
        r"**Etapa 1: Cálculo da redução percentual de emissões diretas.**" + "\n" + r"Emissões iniciais: $8{,}00 \text{ tCO}_2\text{/ano}$." + "\n" + r"Cortes diretos obtidos: $2{,}00 \text{ t (transporte)} + 1{,}00 \text{ t (alimentos)} = 3{,}00 \text{ tCO}_2\text{ cortadas/ano}$." + "\n" + r"$$\text{Redução (\%)} = \frac{3{,}00}{8{,}00} \times 100 = 37{,}5\%$$",
        r"**Etapa 2: Determinação do investimento em créditos de compensação para as 5 t residuais.**" + "\n" + r"Emissões residuais a neutralizar: $5{,}00 \text{ tCO}_2$." + "\n" + r"Custo por crédito: 50,00 reais." + "\n" + r"$$\text{Investimento} = 5{,}00 \times 50{,}00 \text{ reais} = 250{,}00 \text{ reais por ano}$$" + "\n" + r"A transição individual e familiar alinha mudanças comportamentais de consumo consciente com investimento acessível em restauração ecológica florestal, exercendo cidadania climática ativa."
    ),
    (
        "Um estudo de viabilidade econômica avaliou a instalação de painéis solares fotovoltaicos no telhado de uma escola pública de Ensino Fundamental com 800 alunos. A escola consome anualmente $60.000 \\text{ kWh de eletricidade}$ da rede comercial, pagando uma tarifa de 0,80 real por kWh (gasto de 48.000,00 reais/ano). O projeto fotovoltaico orçado em 120.000,00 reais gerará $100\\%$ da energia consumida pela escola e evitará a emissão de $300 \\text{ gramas de CO}_2 \\text{ por kWh}$ gerado na matriz. Calcule o tempo de retorno do investimento (Payback) em anos e determine a massa de dióxido de carbono evitada de poluir o ar ao longo de 25 anos de vida útil dos painéis solares em toneladas:",
        [
            "Retorno do investimento em apenas 2,5 anos de economia na conta de luz e mitigação cumulativa de 450 toneladas de CO₂ evitadas em 25 anos de operação limpa.",
            "Retorno em 5,0 anos e mitigação de 900 toneladas de CO₂.",
            "Retorno em 1,0 ano e mitigação de 200 toneladas de CO₂.",
            "Retorno em 2,5 anos e mitigação de 45 toneladas de CO₂.",
            "Retorno em 10,0 anos e mitigação de 450 toneladas de CO₂."
        ],
        "A",
        r"**Etapa 1: Cálculo da economia financeira anual e tempo de retorno (Payback).**" + "\n" + r"Economia anual: $60.000 \text{ kWh} \times 0{,}80 \text{ real/kWh} = 48.000{,}00 \text{ reais/ano}$." + "\n" + r"Investimento inicial: 120.000,00 reais." + "\n" + r"$$\text{Payback} = \frac{120.000{,}00 \text{ reais}}{48.000{,}00 \text{ reais/ano}} = 2{,}5 \text{ anos}$$",
        r"**Etapa 2: Determinação das emissões evitadas em 25 anos.**" + "\n" + r"Emissão evitada por ano: $60.000 \text{ kWh} \times 0{,}300 \text{ kg/kWh} = 18.000 \text{ kg} = 18{,}0 \text{ toneladas de CO}_2\text{/ano}$." + "\n" + r"Massa evitada em 25 anos:" + "\n" + r"$$M_{\text{total}} = 18{,}0 \text{ t/ano} \times 25 \text{ anos} = 450{,}0 \text{ toneladas de CO}_2\text{ evitadas}$$" + "\n" + r"A escola amortiza o investimento em apenas dois anos e meio, liberando 48 mil reais por ano para a compra de livros e merenda de qualidade pelos próximos 22 anos, além de evitar 450 toneladas de poluição estufa."
    ),
    (
        "Em uma conferência internacional de clima (COP), diplomatas debateram a aplicação do princípio das 'Responsabilidades Comuns, Porém Diferenciadas'. Dados históricos consolidados do IPCC revelam que, desde o início da Revolução Industrial em 1750, a queima cumulativa global de combustíveis fósseis emitiu cerca de $1.700 \\text{ bilhões de toneladas de CO}_2$ ($1.700 \\text{ GtCO}_2$). Os países desenvolvidos (com apenas $15\\%$ da população mundial atual) foram responsáveis por emitir historicamente cerca de $1.020 \\text{ GtCO}_2$, enquanto as nações em desenvolvimento emitiram o restante ($680 \\text{ GtCO}_2$). Calcule a porcentagem de responsabilidade histórica cumulativa dos países desenvolvidos perante as emissões globais e analise a justificativa ética dos fundos de financiamento climático:",
        [
            "Responsabilidade histórica de 60,0% das emissões cumulativas concentrada nos países desenvolvidos, justificando eticamente sua obrigação de liderar o financiamento climático e a transferência tecnológica para nações em desenvolvimento.",
            "Responsabilidade histórica de 30,0% dos países desenvolvidos.",
            "Responsabilidade histórica de 85,0% dos países desenvolvidos.",
            "Responsabilidade histórica de 15,0% correspondente exatamente à sua fatia populacional.",
            "Responsabilidade histórica de 50,0% igualmente dividida entre todos os continentes."
        ],
        "A",
        r"**Etapa 1: Cálculo da fração percentual de responsabilidade histórica.**" + "\n" + r"Emissões históricas cumulativas dos países desenvolvidos: $1.020 \text{ GtCO}_2$." + "\n" + r"Total global acumulado: $1.700 \text{ GtCO}_2$." + "\n" + r"$$\text{Fração (\%)} = \frac{1.020}{1.700} \times 100 = 0{,}60 \times 100 = 60{,}0\%$$",
        r"**Etapa 2: Fundamentação ético-jurídica internacional.**" + "\n" + r"Com apenas $15\%$ da população mundial, os países ricos geraram $60\%$ de todo o carbono acumulado que hoje aquece o planeta; portanto, o Acordo de Paris e os tratados climáticos estabelecem que essas nações devem arcar proporcionalmente com os custos de fundos de perdas e danos e financiar a transição energética justa em países vulneráveis."
    ),
    (
        "Um modelo bioclimático investigou a expansão latitudinal da dengue no Brasil devido ao aquecimento de $+1{,}5^\\circ\\text{C}$ na temperatura média estival. Constatou-se que o número de municípios com condições térmicas propícias à reprodução do mosquito *Aedes aegypti* durante todo o ano na Região Sul do Brasil saltaria de 150 municípios para 450 municípios (um acréscimo de 300 municípios expostos). Sabendo que a população média de cada um desses 300 novos municípios expostos é de $40.000 \\text{ habitantes}$ e que a taxa média anual de incidência esperada em epidemias é de $500 \\text{ casos por 100 mil habitantes}$, calcule o contingente populacional adicional colocado sob risco de arboviroses e o número anual estimado de novos casos de dengue nesses municípios:",
        [
            "População adicional sob risco de 12.000.000 de habitantes (12 milhões de pessoas), gerando uma estimativa anual de 60.000 novos casos de dengue adicionais atribuíveis à expansão climática do vetor.",
            "População de 6.000.000 de habitantes e 30.000 novos casos de dengue.",
            "População de 1.200.000 de habitantes e 6.000 novos casos de dengue.",
            "População de 24.000.000 de habitantes e 120.000 novos casos de dengue.",
            "População de 12.000.000 de habitantes e 6.000 novos casos de dengue."
        ],
        "A",
        r"**Etapa 1: Cálculo da população vulnerável adicional.**" + "\n" + r"Novos municípios expostos: 300 municípios." + "\n" + r"População média: $40.000 \text{ hab/município}$." + "\n" + r"$$N_{\text{população}} = 300 \times 40.000 = 12.000.000 \text{ habitantes sob novo risco epidemiológico}$$",
        r"**Etapa 2: Determinação da incidência anual esperada de novos casos de dengue.**" + "\n" + r"Taxa de incidência: $500 \text{ casos por 100.000 hab}$ ($0{,}005$ caso por habitante)." + "\n" + r"$$\text{Novos Casos} = 12.000.000 \times \frac{500}{100.000} = 12.000.000 \times 0{,}005 = 60.000 \text{ casos de dengue/ano}$$" + "\n" + r"O aquecimento do clima expande a fronteira biológica do vetor para regiões serranas e austrais outrora protegidas pelo frio, expondo 12 milhões de pessoas e gerando 60 mil adoecimentos evitáveis por ano no SUS."
    ),
    (
        "Em uma análise integrada de economia circular e descarbonização da indústria da construção civil, comparou-se o impacto da fabricação de cimento Portland tradicional com o uso de cimento de baixo carbono contendo escória granulada de alto-forno e cinzas volantes. A fabricação de 1 tonelada de clínquer tradicional emite cerca de $800 \\text{ kg de CO}_2$ (por calcinação do calcário e queima térmica), enquanto o cimento de escória emite apenas $200 \\text{ kg de CO}_2$ por tonelada. Em uma obra de infraestrutura habitacional que consome $5.000 \\text{ toneladas de cimento}$, calcule a massa de dióxido de carbono fóssil evitada de poluir a atmosfera pela adoção do cimento sustentável em toneladas e determine a redução percentual nas emissões de materiais da obra:",
        [
            "Emissões evitadas de 3.000 toneladas de CO₂ fóssil na construção, correspondendo a uma redução de 75,0% na pegada de carbono dos ligantes da obra habitacional.",
            "Emissões evitadas de 1.500 toneladas de CO₂ e redução de 50,0%.",
            "Emissões evitadas de 4.000 toneladas de CO₂ e redução de 80,0%.",
            "Emissões evitadas de 600 toneladas de CO₂ e redução de 25,0%.",
            "Emissões evitadas de 3.000 toneladas de CO₂ e redução de 37,5%."
        ],
        "A",
        r"**Etapa 1: Comparação direta das emissões em 5.000 toneladas de cimento.**" + "\n" + r"Emissão no cimento tradicional: $5.000 \text{ t} \times 0{,}800 \text{ tCO}_2\text{/t} = 4.000 \text{ toneladas de CO}_2$." + "\n" + r"Emissão no cimento sustentável de escória: $5.000 \text{ t} \times 0{,}200 \text{ tCO}_2\text{/t} = 1.000 \text{ toneladas de CO}_2$." + "\n" + r"$$\Delta M_{\text{evitada}} = 4.000 - 1.000 = 3.000 \text{ toneladas de CO}_2\text{ poupadas}$$",
        r"**Etapa 2: Determinação da redução percentual de pegada de carbono.**" + "\n" + r"$$\text{Redução (\%)} = \frac{3.000}{4.000} \times 100 = 75{,}0\%$$" + "\n" + r"A inovação na química dos materiais da construção civil corta três quartos do carbono embutido em obras públicas, demonstrando como a engenharia sustentável viabiliza cidades resilientes e de baixo carbono."
    )
]

def gerar_lista():
    caminho_final = "content/fundamental-2/7-ano/ciencias/cap-12-efeito-estufa-aquecimento-global/ebooks/ef07ci13-exercicios.md"
    arquivo_temporario = "temp_draft.md"

    linhas = []
    linhas.append("---")
    linhas.append('série: "7º Ano do Ensino Fundamental"')
    linhas.append('disciplina: "Ciências"')
    linhas.append('unidade_temática: "Terra e Universo"')
    linhas.append('objeto_de_conhecimento: "Efeito estufa e aquecimento global"')
    linhas.append('habilidades: "EF07CI13"')
    linhas.append('ebook_fonte: "content/fundamental-2/7-ano/ciencias/cap-12-efeito-estufa-aquecimento-global/ebooks/ef07ci13.md"')
    linhas.append('total_exercicios: 60')
    linhas.append('distribuicao: "20 Básicas | 20 Intermediárias | 20 Difíceis"')
    linhas.append('nivel_dificuldade: "Balanceado (Básico, Intermediário, Difícil)"')
    linhas.append('tempo_estimado_resolucao: "120 minutos"')
    linhas.append('status_de_revisao: "Homologado"')
    linhas.append('palavras_chave: ["efeito estufa natural", "aquecimento global antrópico", "gases de efeito estufa", "radiação infravermelha", "mudanças climáticas", "Acordo de Paris"]')
    linhas.append('fonte_bibliografica: "Base Nacional Comum Curricular (MEC, 2018); Fundamentos de Física (Halliday et al., 2016); Climate Change 2021 (IPCC, 2021); The Atmosphere (Lutgens et al., 2018); Fundamentos Científicos das Mudanças Climáticas (Nobre et al., 2012)."')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios: Efeito Estufa e Aquecimento Global (EF07CI13)\n")

    # Seção 1: Básicas
    linhas.append("## Nível Básico (Questões 01 a 20)\n")
    for i, (enunciado, alts, gab, resolucao) in enumerate(questoes_basicas, start=1):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF07CI13 | dificuldade: basico | objeto: Efeito estufa e aquecimento global -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for letra, alt in zip(letras, alts):
            linhas.append(f"- ({letra}) {alt}")
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}). {resolucao}\n")

    # Seção 2: Intermediárias
    linhas.append("## Nível Intermediário (Questões 21 a 40)\n")
    for i, (enunciado, alts, gab, resolucao) in enumerate(questoes_intermediarias, start=21):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF07CI13 | dificuldade: intermediario | objeto: Efeito estufa e aquecimento global -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for letra, alt in zip(letras, alts):
            linhas.append(f"- ({letra}) {alt}")
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}). {resolucao}\n")

    # Seção 3: Difíceis
    linhas.append("## Nível Difícil (Questões 41 a 60)\n")
    for i, (enunciado, alts, gab, etapa1, etapa2) in enumerate(questoes_dificeis, start=41):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF07CI13 | dificuldade: dificil | objeto: Efeito estufa e aquecimento global -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for letra, alt in zip(letras, alts):
            linhas.append(f"- ({letra}) {alt}")
        
        etapa1_fmt = re.sub(r'^\*{0,2}Etapa 1:?\*{0,2}\s*', '', etapa1).strip()
        etapa2_fmt = re.sub(r'^\*{0,2}Etapa 2:?\*{0,2}\s*', '', etapa2).strip()
        
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}).\n>\n> - **Etapa 1:** {etapa1_fmt}\n>\n> - **Etapa 2:** {etapa2_fmt}\n")

    linhas.append("## Referências\n")
    linhas.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC). Brasília: MEC, 2018.")
    linhas.append("- HALLIDAY, David; RESNICK, Robert; WALKER, Jearl. Fundamentos de Física: Gravitação, Ondas e Termodinâmica. 10. ed. Rio de Janeiro: LTC, 2016. v. 2.")
    linhas.append("- IPCC. Intergovernmental Panel on Climate Change. Climate Change 2021: The Physical Science Basis. Cambridge: Cambridge University Press, 2021.")
    linhas.append("- LUTGENS, Frederick K.; TARBUCK, Edward J.; TERMAN, Dennis G. The Atmosphere: An Introduction to Meteorology. 14. ed. Boston: Pearson, 2018.")
    linhas.append("- NOBRE, Carlos A.; REID, Julia; VEIGA, Ana Paula Soares. Fundamentos Científicos das Mudanças Climáticas. São Paulo: Rede Clima/INPE, 2012.\n")

    conteudo_final = "\n".join(linhas)

    print(f"Básicas: {len(questoes_basicas)}, Intermediárias: {len(questoes_intermediarias)}, Difíceis: {len(questoes_dificeis)}")

    with open(arquivo_temporario, "w", encoding="utf-8") as f:
        f.write(conteudo_final)

    print(f"Rascunho salvo em {arquivo_temporario}. Total de questões escritas: {len(questoes_basicas) + len(questoes_intermediarias) + len(questoes_dificeis)}")

    cmd = ["python", "validador_educamob.py", arquivo_temporario, caminho_final]
    print(f"Executando validador: {' '.join(cmd)}")
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    print("OUTPUT DO VALIDADOR:")
    print(res.stdout)
    if res.stderr:
        print("STDERR:")
        print(res.stderr)
    print(f"Exit code: {res.returncode}")
    if res.returncode != 0:
        raise SystemExit(f"Validador falhou com código {res.returncode}")

if __name__ == "__main__":
    gerar_lista()

import os
import subprocess
import json
import re

def gerar_exercicios_cap07():
    basicas = [
        (
            "Em Ecologia Teórica, qual é a definição científica do conceito de 'resiliência ecológica' de um ecossistema?",
            [
                "A capacidade que um sistema natural tem de absorver distúrbios, reorganizar-se e retornar ao seu estado funcional estável prévio sem sofrer colapso estrutural.",
                "A propriedade de manter a temperatura interna dos animais rigorosamente em 37°C.",
                "A velocidade com que os rios fluem em direção aos oceanos durante as marés altas.",
                "A resistência mecânica de rochas ígneas contra a quebra por ferramentas de mineração.",
                "A impossibilidade física de qualquer espécie vegetal sofrer mutações genéticas."
            ],
            "A",
            "Resiliência ecológica é a capacidade de um sistema natural de absorver impactos e tensões temporárias, recuperando sua integridade estrutural e funcional prévia."
        ),
        (
            "O que estabelece a clássica 'Hipótese do Distúrbio Intermediário' formulada pelo ecólogo Joseph Connell em 1978?",
            [
                "A diversidade biológica máxima de espécies em um ecossistema é mantida sob níveis intermediários de frequência e intensidade de distúrbios naturais, que impedem a monopolização por competidores dominantes.",
                "Os ecossistemas só atingem a estabilidade se forem mantidos sob ausência absoluta de qualquer vento ou chuva.",
                "Distúrbios naturais catastróficos diários são indispensáveis para a sobrevivência de todos os grandes carnívoros.",
                "A extinção total de espécies vegetais pioneiras é obrigatória para que haja equilíbrio ecológico.",
                "A biodiversidade é diretamente proporcional à quantidade de agrotóxicos aplicados nas lavouras."
            ],
            "A",
            "A Hipótese do Distúrbio Intermediário postula que perturbações moderadas em frequência e intensidade aumentam a diversidade por abrir clareiras e viabilizar a coexistência entre pioneiras e clímax."
        ),
        (
            "Qual das seguintes perturbações ambientais é classificada cientificamente como um distúrbio natural (independente de intervenção humana)?",
            [
                "Erupção vulcânica explosiva com emissão de fluxos piroclásticos e nuvens de cinzas.",
                "Vazamento massivo de petróleo cru decorrente da explosão de uma plataforma marítima.",
                "Rompimento de barragem de rejeitos de mineração de ferro em bacia hidrográfica.",
                "Desmatamento por tratores de esteira com correntão para implantação de lavoura.",
                "Contaminação de aquífero por lixiviação de pesticidas organoclorados sintéticos."
            ],
            "A",
            "Erupções vulcânicas, terremotos e tempestades climáticas cíclicas são eventos geológicos e meteorológicos naturais gerados pela própria dinâmica interna e orbital da Terra."
        ),
        (
            "O que é a 'fragmentação de hábitats' decorrente da expansão de rodovias, cidades e campos agrícolas sobre florestas nativas?",
            [
                "A subdivisão de uma área contínua original de vegetação nativa em manchas ou ilhas isoladas de menor extensão e cercadas por matriz antropizada.",
                "A multiplicação de novas espécies de grandes mamíferos decorrente do barulho do tráfego.",
                "O enriquecimento químico do solo por deposição de asfalto moído biodegradável.",
                "A junção de pequenos bosques isolados para formar uma única floresta continental ininterrupta.",
                "O processo de transplante de árvores centenárias para jardins botânicos urbanos."
            ],
            "A",
            "A fragmentação reduz a área total habitável e isola as subpopulações em ilhas florestais, restringindo o fluxo gênico e aumentando a vulnerabilidade a extinções locais."
        ),
        (
            "Em ecologia de paisagens, como se denomina a alteração nas condições microclimáticas (maior insolação, ventos fortes e menor umidade) na faixa periférica de uma floresta fragmentada?",
            [
                "Efeito de borda.",
                "Efeito estufa artificial.",
                "Efeito Coriolis.",
                "Efeito Doppler ecológico.",
                "Efeito piezoelétrico vegetal."
            ],
            "A",
            "O efeito de borda ocorre na transição entre o fragmento e a matriz aberta: a borda sofre dessecação, maior mortalidade de árvores de sub-bosque e invasão por cipós e espécies heliófitas."
        ),
        (
            "O que caracteriza uma 'espécie exótica invasora' quando introduzida deliberada ou acidentalmente fora de sua área de distribuição natural original?",
            [
                "Multiplica-se rapidamente sem controle de predadores ou competidores locais naturais, alterando ecossistemas nativos e causando declínio ou extinção de espécies autóctones.",
                "Sobrevive exclusivamente em cativeiro sendo incapaz de se reproduzir no meio silvestre.",
                "Alimenta-se apenas de lixo plástico urbano transformando-o em oxigênio atmosférico.",
                "Perde todas as suas características biológicas e transforma-se em fóssil em poucos dias.",
                "Ajuda obrigatoriamente a regenerar as florestas nativas sem nenhuma interação predatória."
            ],
            "A",
            "Espécies invasoras proliferam na ausência de inimigos naturais coevoluídos, competem por recursos, predam espécies nativas desprovidas de defesas e introduzem novas doenças parasitárias."
        ),
        (
            "Qual espécie de molusco bivalve de água doce originária da Ásia invadiu rios e reservatórios hidrelétricos brasileiros através de água de lastro de navios cargueiros, encrustando em turbinas e tubulações?",
            [
                "Mexilhão-dourado (Limnoperna fortunei).",
                "Caracol gigante africano (Achatina fulica).",
                "Ostra nativa do mangue (Crassostrea gasar).",
                "Marisco-branco das praias (Mesodesma mactroides).",
                "Polvo comum dos recifes (Octopus vulgaris)."
            ],
            "A",
            "O mexilhão-dourado (*Limnoperna fortunei*) entope tubulações de usinas hidrelétricas e sistemas de captação de água, além de alterar a teia trófica bentônica e sufocar moluscos nativos."
        ),
        (
            "O que estabelece a Lei Federal nº 9.985/2000 no Brasil ao instituir o Sistema Nacional de Unidades de Conservação da Natureza (SNUC)?",
            [
                "O ordenamento e as diretrizes oficiais para a criação e gestão de Unidades de Conservação divididas em dois grupos: Proteção Integral e Uso Sustentável.",
                "A obrigatoriedade de derrubar florestas nativas para loteamento imobiliário urbano.",
                "A autorização expressa para a caça comercial de onças e antas em todas as praias brasileiras.",
                "A extinção definitiva de todos os parques ecológicos estaduais e federais do país.",
                "A permissão para o despejo de efluentes de mineração sem tratamento em áreas de preservação."
            ],
            "A",
            "O SNUC organiza as áreas protegidas do Brasil em duas categorias mestras: Proteção Integral (preservação estrita dos recursos) e Uso Sustentável (compatibilização da conservação com uso sustentável)."
        ),
        (
            "Qual das seguintes categorias de Unidade de Conservação pertence ao grupo de Proteção Integral do SNUC, onde apenas o uso indireto de seus recursos naturais é admitido (como pesquisa e turismo ecológico)?",
            [
                "Parque Nacional.",
                "Área de Proteção Ambiental (APA).",
                "Reserva Extrativista (RESEX).",
                "Floresta Nacional (FLONA).",
                "Reserva de Desenvolvimento Sustentável (RDS)."
            ],
            "A",
            "Parques Nacionais têm como objetivo a preservação de ecossistemas naturais de grande relevância, sendo permitida apenas a pesquisa científica, educação ambiental e ecoturismo regulamentado."
        ),
        (
            "Em qual grupo do SNUC enquadram-se as Reservas Extrativistas (RESEX), como as criadas historicamente pelo movimento de seringueiros liderado por Chico Mendes no Acre?",
            [
                "Unidades de Uso Sustentável.",
                "Unidades de Proteção Integral estrita.",
                "Zonas de Sacrifício Industrial e Minerário.",
                "Áreas de Desmatamento Comercial Irrestrito.",
                "Distritos Militares de Testes Balísticos."
            ],
            "A",
            "RESEX são Unidades de Uso Sustentável destinadas a populações extrativistas tradicionais, que asseguram o uso sustentável dos recursos (como borracha e castanha) e protegem a floresta em pé."
        ),
        (
            "O que é o fenômeno ecotoxicológico denominado 'biomagnificação trófica' (ou magnificação trófica)?",
            [
                "O aumento progressivo da concentração de substâncias poluentes persistentes e lipossolúveis (como mercúrio e pesticidas) ao longo dos níveis sucessivos de uma cadeia alimentar.",
                "A redução natural da quantidade de veneno no organismo dos animais predadores.",
                "A velocidade de decomposição de matéria orgânica por bactérias anaeróbias.",
                "A multiplicação do volume corporal de herbívoros alimentados com capim verde.",
                "A transformação de metais pesados tóxicos em glicose por ação do suco gástrico."
            ],
            "A",
            "Poluentes não biodegradáveis e lipossolúveis (como metilmercúrio e DDT) não são excretados, acumulando-se nos tecidos e atingindo concentrações letais máximas nos predadores do topo da cadeia."
        ),
        (
            "Qual metal pesado líquido tóxico é amplamente empregado na amalgamação artesanal do ouro em garimpos ilegais na Bacia Amazônica, provocando grave contaminação neurológica em comunidades ribeirinhas e indígenas?",
            [
                "Mercúrio (Hg).",
                "Cobre (Cu).",
                "Ferro metálico (Fe).",
                "Alumínio puro (Al).",
                "Magnésio em pó (Mg)."
            ],
            "A",
            "O mercúrio utilizado para separar o ouro é lançado nos rios e volatilizado ao ar; nos sedimentos, bactérias o transformam em metilmercúrio, que contamina peixes carnívoros e seres humanos."
        ),
        (
            "O que constitui a 'capacidade de suporte' (representada pela letra K) de um determinado ambiente para uma população biológica?",
            [
                "O tamanho populacional máximo que um ambiente pode sustentar indefinidamente com os recursos abióticos e bióticos disponíveis, sem sofrer degradação ecológica.",
                "A velocidade máxima que um animal corredor consegue atingir ao fugir de queimadas.",
                "O peso físico de todas as árvores que cabem no compartimento de carga de um navio.",
                "A profundidade máxima que as raízes de gramíneas conseguem perfurar o subsolo rochoso.",
                "A quantidade de água que evapora das folhas durante tempestades noturnas."
            ],
            "A",
            "A capacidade suporte ($K$) é o limite ecológico imposto pela disponibilidade finita de alimento, água, abrigo e espaço; se a população ultrapassa $K$, sofre mortalidade por escassez de recursos."
        ),
        (
            "Como a proliferação descontrolada do javali-europeu e do 'javaporco' (híbrido invasor) ameaça a biodiversidade e a agricultura em biomas como Mata Atlântica e Pampa?",
            [
                "Destroem raízes e nascentes ao fossarem o solo, atacam ninhos de aves terrícolas, transmitem zoonoses perigosas ao gado e devastam lavouras de milho e soja.",
                "Absorvem radiação solar diminuindo a temperatura de cidades do interior paulista.",
                "Transformam a água de riachos em óleo diesel combustível inflamável.",
                "Alimentam-se exclusivamente de folhas de eucalipto seco sem interagir com a fauna.",
                "Constroem barragens de concreto que impedem a vazão natural dos rios da bacia."
            ],
            "A",
            "O javali/javaporco é uma das espécies invasoras mais danosas do Brasil: sem predadores naturais em número suficiente, causa erosão ao revolver o solo, depreda fauna nativa e dissemina febre aftosa."
        ),
        (
            "O que são os 'corredores ecológicos' na biologia da conservação e planejamento territorial?",
            [
                "Faixas contínuas de vegetação nativa que interligam fragmentos florestais ou unidades de conservação isoladas, permitindo o trânsito e o fluxo gênico entre populações silvestres.",
                "Túneis subterrâneos de concreto construídos exclusivamente para o tráfego de caminhões de soja.",
                "Pistas de pouso asfaltadas para aviões de combate a incêndios florestais nas metrópoles.",
                "Canais artificiais de esgoto doméstico que drenam águas pluviais para o oceano.",
                "Muralhas de pedras construídas para impedir a passagem de qualquer animal silvestre."
            ],
            "A",
            "Corredores ecológicos reconectam paisagens fragmentadas, reduzindo a mortalidade por atropelamento, amenizando a endogamia e permitindo a recolonização de manchas esvaziadas."
        ),
        (
            "Qual o papel das 'zonas de amortecimento' (ou zonas tampão) obrigatórias ao redor do perímetro de Unidades de Conservação de Proteção Integral?",
            [
                "Filtrar e atenuar os impactos negativos das atividades humanas externas (como agrotóxicos, ruídos, invasão de espécies e caça) sobre o interior preservado da área protegida.",
                "Permitir a instalação de indústrias químicas pesadas e aterros sanitários clandestinos.",
                "Servir como área de desmatamento total para que o fogo não alcance a portaria do parque.",
                "Impedir que os guardas-parques realizem pesquisas científicas com a flora nativa.",
                "Garantir a pavimentação de estacionamentos para milhares de caminhões de combustível."
            ],
            "A",
            "A zona de amortecimento é o cinturão circunvizinho à UC onde as atividades humanas estão sujeitas a regras e restrições específicas para minimizar perturbações externas no núcleo preservado."
        ),
        (
            "O que caracteriza a prática de conservação *in situ* em contraposição à conservação *ex situ* da vida silvestre?",
            [
                "A conservação *in situ* protege espécies e ecossistemas em seus próprios hábitats naturais originais (como parques e reservas), enquanto a *ex situ* mantém organismos fora de seu ambiente (como em zoológicos e bancos de sementes).",
                "A conservação *in situ* realiza-se exclusivamente em laboratórios de clonagem molecular.",
                "A conservação *ex situ* exige o corte de 100% das árvores nativas da bacia hidrográfica.",
                "A conservação *in situ* proíbe a sobrevivência de qualquer espécie de animal carnívoro.",
                "Ambos os termos são sinônimos perfeitos para o cultivo comercial de plantas em estufas."
            ],
            "A",
            "*In situ* conserva populações viáveis em seus ecossistemas naturais dinâmicos. *Ex situ* atua como plano de segurança complementar (jardins botânicos, criatórios científicos, bancos de germoplasma)."
        ),
        (
            "Qual o impacto ambiental provocado pelo despejo de esgoto doméstico e efluentes ricos em fósforo e nitrogênio em corpos d'água lênticos (como represas e lagoas urbanas)?",
            [
                "Eutrofização artificial, proliferação descontrolada de algas (florações), consumo total do oxigênio dissolvido pela decomposição e mortandade em massa de peixes.",
                "Purificação instantânea da água tornando-a própria para consumo infantil sem tratamento.",
                "Aumento da transparência da água permitindo enxergar o leito rochoso a 50 metros.",
                "Congelamento imediato da represa devido à quebra de moléculas térmicas de calor.",
                "Multiplicação espontânea de corais marinhos calcários em lagoas de água doce."
            ],
            "A",
            "A eutrofização ocorre pelo excesso de nutrientes: algas proliferam na superfície bloqueando a luz; ao morrerem, a decomposição aeróbia esgota o oxigênio da água ($O_2$), anoxiando e asfixiando a ictiofauna."
        ),
        (
            "Qual animal mamífero símbolo da Mata Atlântica esteve à beira da extinção na década de 1970 e recuperou suas populações após décadas de conservação de fragmentos e criação de corredores florestais no Rio de Janeiro?",
            [
                "Mico-leão-dourado (Leontopithecus rosalia).",
                "Lobo-guará dos campos (Chrysocyon brachyurus).",
                "Urso-panda-gigante (Ailuropoda melanoleuca).",
                "Peixe-boi-marinho (Trichechus manatus).",
                "Arara-azul-de-lear (Anodorhynchus leari)."
            ],
            "A",
            "O mico-leão-dourado (*Leontopithecus rosalia*) é um caso clássico de sucesso da biologia da conservação brasileira: ações integradas de proteção, reflorestamento e corredores salvaram a espécie do colapso."
        ),
        (
            "Em relação à 'Lista Vermelha de Espécies Ameaçadas' da União Internacional para a Conservação da Natureza (IUCN) e do ICMBio, quais são as três categorias de maior risco que definem uma espécie como ameaçada de extinção?",
            [
                "Vulnerável (VU), Em Perigo (EN) e Criticamente em Perigo (CR).",
                "Segura, Abundante e Invasora.",
                "Comercial, Doméstica e Urbana.",
                "Fóssil, Radioativa e Sintética.",
                "Primária, Secundária e Terciária."
            ],
            "A",
            "As três categorias oficiais de ameaça de extinção da IUCN e do Instituto Chico Mendes (ICMBio) são: Vulnerável (VU), Em Perigo (EN) e Criticamente em Perigo (CR), baseadas em taxas de declínio e tamanho populacional."
        )
    ]

    intermediarias = [
        (
            "Em um modelo clássico de crescimento logístico de dinâmica populacional ($dN/dt = r N (1 - N/K)$), onde $N$ é o número de indivíduos, $r$ é a taxa intrínseca de crescimento e $K$ é a capacidade de suporte do meio, em qual condição demográfica a população atinge a taxa máxima absoluta de crescimento populacional líquido (produtividade máxima sustentável)?",
            [
                "Quando o tamanho populacional atinge exatamente a metade da capacidade suporte ($N = K / 2$).",
                "Quando a população atinge o valor total de saturação máxima ($N = K$).",
                "Quando a população está reduzida a apenas dois indivíduos reprodutores ($N = 2$).",
                "Quando a capacidade suporte do ambiente tende ao valor infinito ($K \\rightarrow \\infty$).",
                "Quando a taxa intrínseca de crescimento torna-se estritamente negativa ($r < 0$)."
            ],
            "A",
            "Na curva logística sigmoide, o ponto de inflexão da função ocorre em $N = K/2$. Nesse ponto, o produto $N(1 - N/K)$ atinge seu valor máximo, fornecendo o maior rendimento reprodutivo líquido sustentável."
        ),
        (
            "Em uma lagoa costeira receptora de efluentes de garimpo artesanal, a concentração de metilmercúrio na água é de $C_{\\text{água}} = 0{,}00005 \\text{ mg/L}$ ($0{,}05 \\text{ microgramas/L}$). O fitoplâncton bioacumula o mercúrio atingindo $0{,}50 \\text{ mg/kg}$ nos seus tecidos. Os peixes herbívoros que comem o plâncton acumulam $5{,}0 \\text{ mg/kg}$, e o peixe carnívoro topo de cadeia que preda os herbívoros acumula $50{,}0 \\text{ mg/kg}$ de carne. Calcule o Fator de Biomagnificação global da cadeia alimentar (da água até o peixe carnívoro de topo):",
            [
                "O peixe carnívoro apresenta uma concentração de mercúrio 1.000.000 de vezes maior que a água do ambiente (1 milhão de vezes).",
                "O fator de concentração é de apenas 100 vezes.",
                "O fator de concentração é de 1.000 vezes.",
                "A concentração no peixe de topo é menor que na água.",
                "O mercúrio não se concentra em nenhum nível da teia alimentar."
            ],
            "A",
            "Fator de Biomagnificação: $50{,}0 \\text{ mg/kg} / 0{,}00005 \\text{ mg/L} = 1.000.000$ (um milhão de vezes). Os predadores de topo acumulam doses altíssimas e tóxicas através da ingestão contínua de presas contaminadas."
        ),
        (
            "Em um fragmento florestal quadrado de Mata Atlântica de $100 \\text{ hectares}$ ($1.000 \\text{ m} \\times 1.000 \\text{ m}$), o efeito de borda (vento ressecante, insolação e proliferação de lianas) penetra ativamente por uma faixa perimetral de $100 \\text{ metros}$ de profundidade a partir da margem externa. Calcule a área da faixa de borda degradada e a área restante de 'interior preservado' (core area) do fragmento florestal:",
            [
                "Faixa de borda de 36 hectares e Área de interior preservado de 64 hectares.",
                "Faixa de borda de 50 hectares e Área de interior de 50 hectares.",
                "Faixa de borda de 10 hectares e Área de interior de 90 hectares.",
                "Faixa de borda de 80 hectares e Área de interior de 20 hectares.",
                "Faixa de borda de 100 hectares e Área de interior nula."
            ],
            "A",
            "O fragmento tem $1.000\\text{ m} \\times 1.000\\text{ m} = 100\\text{ ha}$. O núcleo interno fica a 100 m de cada margem: mede $(1.000 - 200) \\times (1.000 - 200) = 800\\text{ m} \\times 800\\text{ m} = 640.000\\text{ m}^2 = 64\\text{ ha}$. A borda ocupa $100 - 64 = 36\\text{ ha}$."
        ),
        (
            "Se o mesmo fragmento florestal de $100 \\text{ hectares}$ da questão anterior fosse subdividido por duas estradas pavimentadas em 4 fragmentos menores quadrados de $25 \\text{ hectares}$ cada ($500 \\text{ m} \\times 500 \\text{ m}$), com a mesma penetração de borda de $100 \\text{ metros}$, qual seria a nova área total somada de interior preservado nos quatro fragmentos?",
            [
                "Apenas 36 hectares de interior preservado no total (cada fragmento de 25 ha teria apenas 9 ha de interior, totalizando 36 ha nos quatro blocos).",
                "Permaneceria exatamente em 64 hectares de interior.",
                "Aumentaria para 80 hectares de interior preservado.",
                "Cairia para zero hectares de interior preservado.",
                "Subiria para 100 hectares de interior."
            ],
            "A",
            "Cada fragmento de 25 ha tem lado de 500 m. O núcleo interno mede $(500 - 200) \\times (500 - 200) = 300\\text{ m} \\times 300\\text{ m} = 90.000\\text{ m}^2 = 9\\text{ ha}$. Nos 4 blocos: $4 \\times 9 = 36\\text{ ha}$ de interior, perdendo 28 ha de área protegida."
        ),
        (
            "Em relação ao mexilhão-dourado (*Limnoperna fortunei*), por que esse molusco asiático apresenta uma capacidade de invasão ecológica incomparavelmente mais agressiva nos rios brasileiros do que os bivalves nativos da família Hyriidae?",
            [
                "Possui fecundação externa com larvas planctônicas móveis velíger dispersas pela água e fixa-se densamente em substratos duros por meio de filamentos de bisso resistentes, formando colônias de até 150 mil indivíduos por metro quadrado.",
                "Alimenta-se de areia e pedras desintegrando o leito rochoso dos rios.",
                "Respira nitrogênio puro e não consome fitoplâncton ou zooplâncton nativo.",
                "Multiplica-se exclusivamente através de reprodução assexuada em terra seca.",
                "Possui concha de chumbo que afunda nos sedimentos sem oxigênio."
            ],
            "A",
            "Bivalves nativos têm larvas parasitas de peixes e vivem enterrados na areia; o invasor tem larvas livres que colonizam qualquer superfície dura via bisso, formando aglomerações gigantescas que alteram toda a ecologia fluvial."
        ),
        (
            "Em uma Unidade de Conservação de Uso Sustentável do tipo Área de Proteção Ambiental (APA), qual é o regime de posse da terra e quais atividades são juridicamente permitidas em seu território?",
            [
                "Pode ser constituída por terras públicas e privadas, sendo permitida a ocupação humana e atividades econômicas (como agropecuária e turismo), desde que em conformidade com o Plano de Manejo e zoneamento ecológico-econômico.",
                "A terra deve ser 100% desapropriada pelo governo federal com proibição total de moradores.",
                "É permitida a mineração de urânio e o corte raso de toda a vegetação nativa sem licenciamento.",
                "Apenas povos indígenas isolados têm autorização de entrar no perímetro da APA.",
                "A APA não possui nenhuma restrição ambiental e equivale a uma zona industrial comum."
            ],
            "A",
            "APAs são unidades de uso sustentável amplas que compatibilizam propriedades privadas existentes e uso dos recursos com a conservação da biodiversidade, regidas por Plano de Manejo e Conselho Gestor."
        ),
        (
            "Em uma população silvestre de lobos-guará (*Chrysocyon brachyurus*) isolada em uma ilha florestal cercada por lavouras no Cerrado, o número de indivíduos caiu para apenas 20 animais. Por qual mecanismo genético populações tão reduzidas sofrem perda acelerada de alelos raros e redução na aptidão biológica média dos descendentes?",
            [
                "Deriva genética acentuada associada à depressão por endogamia (acasalamento entre parentes próximos que expõe alelos recessivos deletérios em homozigose).",
                "Aumento extraordinário da taxa de recombinação meiótica que gera superpredadores imunes a doenças.",
                "Mutações intencionais provocadas pelo consumo excessivo de frutos de lobeira.",
                "Conversão espontânea dos lobos em espécies herbívoras de estômago poligástrico.",
                "Perda irreversível do DNA mitocondrial por ação da radiação solar direta."
            ],
            "A",
            "Em populações pequenas, o cruzamento consanguíneo (endogamia) expressa mutações recessivas prejudiciais, provocando abortos espontâneos, deformidades ósseas, infertilidade e suscetibilidade a infecções."
        ),
        (
            "Qual o papel ecológico das queimadas antrópicas repetidas anualmente no Cerrado em comparação com o regime de queima natural pré-histórico do bioma?",
            [
                "O fogo antrópico ocorre no auge da estação seca (agosto/setembro) com calor e intensidade devastadores, enquanto o fogo natural ocorre no início da estação chuvosa por raios, sendo mais brando e rápido.",
                "O fogo antrópico é frio e não queima a vegetação nem as folhas das árvores.",
                "O fogo natural destruía 100% das raízes profundas esterilizando os lençóis freáticos.",
                "As queimadas anuais aumentam a fertilidade do solo em dez vezes ano após ano.",
                "O fogo artificial impede que o dióxido de carbono seja liberado para a atmosfera."
            ],
            "A",
            "O fogo antrópico de fim de seca ocorre com umidade do ar < 15% e altíssima carga de palha ressecada, gerando temperaturas extremas (> 800°C) que carbonizam o súber protetor e matam gemas e fauna silvestre."
        ),
        (
            "Em um estudo de ecologia de ecossistemas sobre o rompimento da barragem de rejeitos de mineração de ferro em Mariana e Brumadinho (MG), qual foi o mecanismo físico-químico primário que causou a morte imediata da ictiofauna em centenas de quilômetros de rios?",
            [
                "A altíssima turbidez e o espalhamento de lama asfixiaram os peixes por colmatação e abrasão mecânica das brânquias, além de bloquear a fotossíntese e soterrar invertebrados bentônicos.",
                "A lama elevou a temperatura da água a mais de 100°C fervendo todos os animais aquáticos.",
                "Os rejeitos continham bactérias carnívoras geneticamente modificadas que devoraram os peixes.",
                "A água dos rios transformou-se instantaneamente em gelo sólido sob pressão osmótica.",
                "A lama mineral aumentou o oxigênio da água a níveis explosivos matando a fauna por embolia."
            ],
            "A",
            "A onda de lama estéril de rejeitos soterrou leitos e corredeiras; a carga de sólidos suspensos entupiu as lamelas branquiais impedindo a hematose respiratória dos peixes, colapsando a cadeia trófica bentônica."
        ),
        (
            "Por que os agroquímicos organoclorados (como o pesticida DDT e o BHC), embora banidos internacionalmente pela Convenção de Estocolmo há décadas, ainda são detectados em tecidos adiposos de aves de rapina e mamíferos aquáticos no Brasil?",
            [
                "Porque possuem alta estabilidade química (baixa biodegradabilidade) e elevada lipossolubilidade, persistindo por decênios no ambiente e acumulando-se no tecido adiposo das espécies de topo.",
                "Porque o DDT é sintetizado naturalmente pelas raízes de árvores nativas em florestas primárias.",
                "Porque os animais ingerem areia de praia que se transforma espontaneamente em pesticida.",
                "Porque o oxigênio do ar reage com a água das chuvas gerando moléculas de organoclorados.",
                "Porque o DDT é utilizado atualmente como suplemento vitamínico em rações de aves."
            ],
            "A",
            "Compostos orgânicos persistentes (POPs) resistem à degradação biológica e fotolítica e são extremamente lipofílicos, armazenando-se na gordura corporal e transferindo-se via placenta e leite materno."
        ),
        (
            "Em uma floresta tropical primária, o corte seletivo de madeiras nobres de alto valor comercial (como ipê e mogno) altera a estrutura demográfica das populações vegetais remanescentes ao provocar qual efeito genético negativo?",
            [
                "Depleção genética dos melhores genótipos (desseleção artificial), onde a remoção das árvores mais vigorosas e saudáveis deixa para reprodução apenas indivíduos tortuosos, doentes ou de menor vigor biológico.",
                "Aumento imediato da taxa de crescimento de todas as árvores vizinhas em quinhentos por cento.",
                "Transformação das árvores restantes em espécies produtoras de frutas cítricas comestíveis.",
                "Eliminação definitiva de todos os insetos polinizadores que passam a evitar a floresta.",
                "Imunização das sementes nativas contra o calor de incêndios florestais futuros."
            ],
            "A",
            "O corte seletivo predatório remove os fenótipos superiores (árvores retas, frondosas e de madeira densa), reduzindo a diversidade alélica e diminuindo a qualidade genética das gerações futuras da floresta."
        ),
        (
            "O que caracteriza a categoria de Unidade de Conservação denominada 'Estação Ecológica' (ESEC) segundo a legislação ambiental brasileira do SNUC?",
            [
                "Área de posse e domínio públicos de Proteção Integral voltada estritamente à preservação da natureza e à realização de pesquisas científicas, sendo proibida a visitação pública recreativa.",
                "Parque temático de diversões com autorização para resorts turísticos e pistas de motocross.",
                "Propriedade privada rural destinada à exploração de eucalipto para papel e celulose.",
                "Área costeira destinada à pesca comercial de arrasto de camarão por frotas industriais.",
                "Local de treinamento militar com uso de explosivos de alta potência em cavernas calcárias."
            ],
            "A",
            "Estações Ecológicas são unidades de Proteção Integral com regras estritas: admitem apenas pesquisa científica e visitação com fins estritamente pedagógicos, com alteração máxima de 3% da área para estudos."
        ),
        (
            "Em uma bacia hidrográfica costeira, a retirada total da vegetação ripária (Mata Ciliar) ao longo das margens dos rios provoca qual conjunto de impactos físicos e biológicos imediatos sobre o corpo d'água?",
            [
                "Erosão e desmoronamento das margens, assoreamento do leito com perda de profundidade, elevação da temperatura da água por perda de sombreamento e proliferação de sedimentos finos sobre a desova de peixes.",
                "Diminuição da velocidade da correnteza com congelamento perene do leito fluvial.",
                "Aumento da profundidade do rio para mais de cem metros permitindo navios de cruzeiro.",
                "Transformação da água doce em água salobra própria para criação de tubarões marinhos.",
                "Extinção imediata de todas as bactérias decompositoras presentes nos sedimentos bentônicos."
            ],
            "A",
            "Matas ciliares são Áreas de Preservação Permanente (APPs) que estabilizam barrancos com raízes, filtram agrotóxicos da enxurrada e mantêm o microclima aquático sombreado propício para a vida bentônica."
        ),
        (
            "Qual o impacto do tráfico de animais silvestres sobre a ecologia funcional das florestas tropicais brasileiras?",
            [
                "Provoca o fenômeno da 'floresta vazia', onde a retirada em massa de aves e mamíferos frugívoros e predadores interrompe a dispersão de sementes de árvores clímax e desregula teias alimentares nativas.",
                "Aumenta a diversidade de plantas nativas porque as sementes não são mais consumidas por animais.",
                "Diminui o risco de queimadas florestais porque os animais consomem o oxigênio do ar.",
                "Acelera a velocidade dos ventos alísios por redução do peso biológico sobre os continentes.",
                "Não gera impacto ecológico porque os animais silvestres reproduzem-se melhor em gaiolas urbanas."
            ],
            "A",
            "A remoção de dispersores (macacos, antas, tucanos) empobrece a regeneração florestal; sem animais para carregar sementes grandes, a floresta perde diversidade e domina-se por espécies pioneiras anemocóricas."
        ),
        (
            "Sob a perspectiva prática da restauração ecológica pelo método de 'nucleação', qual é o princípio biológico adotado pelos técnicos para acelerar a regeneração natural em pastagens abandonadas?",
            [
                "A criação de pequenas ilhas de biodiversidade ('núcleos') através da transposição de solo florestal rico em sementes, poleiros artificiais para aves e montes de galharias que atraem dispersores nativos.",
                "O uso de tratores para arrancar 100% das raízes e aplicar herbicidas glifosato contínuos.",
                "A pavimentação do solo com pedras de brita para evitar o crescimento de qualquer capim nativo.",
                "A introdução de rebanhos de cabras famintas para pastorear toda a biomassa verde.",
                "A queima diária do terreno para manter o solo aquecido a temperaturas vulcânicas."
            ],
            "A",
            "A nucleação mimetiza a sucessão natural: poleiros artificiais atraem aves que defecam sementes, pilhas de galhos abrigam pequenos animais e transposição de solo introduz banco de propágulos e micorrizas."
        ),
        (
            "Por qual razão ecológica o peixe-leão (*Pterois volitans*), recentemente introduzido no litoral brasileiro e no Caribe, tornou-se uma das espécies marinhas invasoras mais temidas pelos biólogos marinhos?",
            [
                "É um predador generalista voraz de peixes e crustáceos juvenis nativos com espinhos dorsais venenosos que repelem predadores locais, e as presas autóctones não reconhecem o peixe-leão como ameaça.",
                "Alimenta-se exclusivamente de óleo combustível vazado de motores de barcos de pesca.",
                "Multiplica-se apenas em lagoas de água doce congelada durante o inverno polar.",
                "Transforma os corais de pedra em esponjas de banho macias e estéreis.",
                "Emite ondas ultrassônicas que desorientam os sistemas de radar da Marinha do Brasil."
            ],
            "A",
            "O peixe-leão não possui predadores naturais no Atlântico Sul, possui espinhos venenosos de defesa e caça peixes recifais que sofrem de 'ingenuidade ecológica' (não fogem de sua camuflagem), arrasando a ictiofauna."
        ),
        (
            "Qual o mecanismo pelo qual a construção de rodovias sem passagens de fauna (viadutos vegetados ou túneis subterrâneos) fragmenta populações de animais terrestres de grande porte?",
            [
                "Atua como barreira comportamental e física que isola territórios e impõe altíssima taxa de mortalidade por atropelamento, dizimando indivíduos reprodutores e impedindo a dispersão genética.",
                "Ensina os animais silvestres a utilizarem automóveis para viajar entre cidades vizinhas.",
                "Atrai animais para o asfalto quente onde realizam fotossíntese foliar acelerada.",
                "Permite que os animais carnívoros se transformem em animais domésticos de estimação.",
                "Não interfere na locomoção de nenhuma espécie animal nativa de florestas tropicais."
            ],
            "A",
            "Rodovias causam mortandade massiva por colisão e barreira psicológica/física (efeito repulsa do asfalto, ruído e faróis), separando populações em subgrupos inviáveis sem passagens ecológicas dedicadas."
        ),
        (
            "Em relação ao plástico descartável de uso único e aos microplásticos nos ecossistemas marinhos, qual é o impacto biológico sobre a fauna oceânica (tartarugas, peixes e aves marinhas)?",
            [
                "Ingestão equivocada por atratividade visual causando obstrução mecânica e perfuração do trato digestório, sensação falsa de saciedade levando à inanição e absorção de poluentes químicos adsorvidos ao plástico.",
                "Fornecimento de vitaminas lipossolúveis que aceleram o crescimento de peixes juvenis.",
                "Substituição benéfica do cálcio nos ossos e carapaças dos animais marinhos.",
                "Eliminação de qualquer tipo de bactéria patogênica presente nas águas do mar.",
                "O plástico dissolve-se instantaneamente em contato com a água salgada gerando oxigênio puro."
            ],
            "A",
            "Aves e tartarugas confundem sacolas e fragmentos com águas-vivas e lulas: o plástico ocupa o estômago impedindo a digestão, causa úlceras e lixivia plastificantes tóxicos (ftalatos e bisfenol A) nos tecidos."
        ),
        (
            "Sob quais condições fundiárias e legais um proprietário rural particular pode transformar voluntariamente sua área de floresta preservada em uma RPPN perante o ICMBio?",
            [
                "Gravando a área com perpetuidade na matrícula do imóvel para preservação ambiental, mantendo a titularidade da terra privada e obtendo isenção de ITR.",
                "Área privada confiscada obrigatoriamente pelo governo sem indenização ao agricultor.",
                "Propriedade rural destinada exclusivamente à caça esportiva remunerada de onças-pintadas.",
                "Lote urbano destinado à instalação de centros comerciais e condomínios fechados de luxo.",
                "Fazenda onde a legislação ambiental é suspensa por prazo determinado de 100 anos."
            ],
            "A",
            "A RPPN é um instrumento pioneiro de conservação voluntária privada: o proprietário protege a área para sempre, obtendo isenção de ITR e preferência em projetos de apoio e créditos ambientais."
        ),
        (
            "Qual é a relação entre o desmatamento acelerado da Floresta Amazônica e a alteração no regime de chuvas e segurança energética das usinas hidrelétricas da Região Sudeste do Brasil?",
            [
                "A perda da floresta reduz o volume de vapor d'água bombeado para os rios voadores, diminuindo a precipitação no Sudeste, rebaixando reservatórios hidrelétricos e gerando crises hídricas e energéticas.",
                "O desmatamento amazônico aumenta as chuvas no Sudeste gerando tempestades diárias de granizo.",
                "A derrubada de árvores no Norte resfria os geradores elétricos das turbinas de Itaipu.",
                "As usinas hidrelétricas do Sudeste dependem exclusivamente do derretimento de geleiras de Minas Gerais.",
                "A queima da floresta equatorial não possui nenhuma conexão com a atmosfera das outras regiões."
            ],
            "A",
            "A Amazônia bombeia trilhões de litros de vapor pelos rios voadores que alimentam as chuvas de verão na bacia do rio Paraná e bacias do Sudeste; o desmatamento enfraquece esse fluxo, secando reservatórios vitais."
        )
    ]

    dificeis = [
        (
            "Em uma análise ecotoxicológica de biomagnificação em um lago eutrofizado receptor de efluentes agrícolas com pesticida organoclorado persistente e lipossolúvel (DDT), a cadeia alimentar é composta por 4 níveis tróficos lineares: Nível 1: Fitoplâncton ($C_1 = 0{,}040 \\text{ mg/kg}$); Nível 2: Zooplâncton herbívoro; Nível 3: Peixes forrageiros planctívoros; Nível 4: Aves piscívoras de topo (como a garça-branca). A cada transferência trófica de biomassa ingerida, a eficiência ecológica de transferência de energia é de $10\\%$, mas a taxa de retenção do pesticida lipossolúvel nos tecidos corporais é de $100\\%$ (não é metabolizado nem excretado), gerando um Fator de Biomagnificação trófico constante de $FBM = 8{,}0$ entre níveis sucessivos ($C_{n+1} = 8{,}0 \\cdot C_n$). Calcule a concentração de DDT nos tecidos dos peixes forrageiros (Nível 3) e na gordura das aves piscívoras de topo (Nível 4) em mg/kg de biomassa fresca:",
            [
                "Concentração de 2,56 mg/kg nos peixes forrageiros e 20,48 mg/kg nas aves piscívoras de topo (uma amplificação de 512 vezes em relação ao fitoplâncton).",
                "Concentração de 0,32 mg/kg nos peixes e 2,56 mg/kg nas aves.",
                "Concentração de 0,04 mg/kg nos peixes e 0,04 mg/kg nas aves.",
                "Concentração de 10,0 mg/kg nos peixes e 100,0 mg/kg nas aves.",
                "Concentração de 0,001 mg/kg nos peixes e 0,0001 mg/kg nas aves."
            ],
            "A",
            r"**Etapa 1: Cálculo da concentração acumulada no Nível 2 e no Nível 3.**" + "\n" + r"Concentração no fitoplâncton basal ($N_1$): $C_1 = 0{,}040 \text{ mg/kg}$." + "\n" + r"Concentração no zooplâncton ($N_2$) com $FBM = 8{,}0$:" + "\n" + r"$$C_2 = C_1 \times 8{,}0 = 0{,}040 \times 8{,}0 = 0{,}32 \text{ mg/kg}$$" + "\n" + r"Concentração nos peixes forrageiros planctívoros ($N_3$):" + "\n" + r"$$C_3 = C_2 \times 8{,}0 = 0{,}32 \times 8{,}0 = 2{,}56 \text{ mg/kg}$$",
            r"**Etapa 2: Cálculo da concentração no Nível 4 e fator de amplificação global.**" + "\n" + r"Concentração na gordura corporal das aves piscívoras de topo ($N_4$):" + "\n" + r"$$C_4 = C_3 \times 8{,}0 = 2{,}56 \times 8{,}0 = 20{,}48 \text{ mg/kg}$$" + "\n" + r"Amplificação global ao longo dos 4 níveis tróficos:" + "\n" + r"$$\text{Fator global} = \frac{C_4}{C_1} = \frac{20{,}48 \text{ mg/kg}}{0{,}040 \text{ mg/kg}} = 512{,}0 \text{ vezes}$$" + "\n" + r"A concentração de DDT nas aves de rapina e piscívoras torna-se mais de quinhentas vezes superior à do plâncton basal, provocando afinamento da casca dos ovos de cálcio e quebra de ovos durante o choco, colapsando o recrutamento populacional."
        ),
        (
            "Em um fragmento retangular remanescente de floresta ombrófila densa na Mata Atlântica medindo $2.000 \\text{ metros de comprimento por } 500 \\text{ metros de largura}$ (área total de $100{,}0 \\text{ hectares} = 1.000.000 \\text{ m}^2$), o efeito de borda degrada a vegetação e o microclima ao longo de uma faixa perimetral de $100 \\text{ metros}$ para dentro a partir de todas as margens. Compare a área de interior preservado (core area) desse fragmento retangular estreito com a de um fragmento hipotético quadrado de mesma área total ($100 \\text{ hectares}$, medindo $1.000 \\text{ m} \\times 1.000 \\text{ m}$) sob a mesma penetração de borda de 100 m. Calcule a área de interior de cada formato e a perda percentual de área nuclear útil induzida pelo formato alongado em relação ao quadrado:",
            [
                "Fragmento retangular possui 54 hectares de interior preservado contra 64 hectares do quadrado, representando uma perda relativa de aproximadamente 15,6% de habitat de interior provocada exclusivamente pela forma alongada.",
                "Fragmento retangular possui 80 hectares e o quadrado possui 50 hectares.",
                "Ambos os fragmentos possuem exatamente 60 hectares de interior preservado.",
                "Fragmento retangular possui zero hectares de interior e o quadrado possui 100 hectares.",
                "Fragmento retangular possui 20 hectares e o quadrado possui 90 hectares."
            ],
            "A",
            r"**Etapa 1: Cálculo da área de interior preservado no fragmento retangular.**" + "\n" + r"Dimensões totais: $2.000\text{ m} \times 500\text{ m} = 1.000.000\text{ m}^2 = 100\text{ ha}$." + "\n" + r"Com recuo de borda de $100\text{ m}$ em todas as faces, as dimensões do núcleo interno são:" + "\n" + r"$$\text{Comprimento interno} = 2.000 - 200 = 1.800 \text{ metros}$$" + "\n" + r"$$\text{Largura interna} = 500 - 200 = 300 \text{ metros}$$" + "\n" + r"Área de interior do retângulo: $A_{\text{ret}} = 1.800 \text{ m} \times 300 \text{ m} = 540.000 \text{ m}^2 = 54{,}0 \text{ hectares}$ (a borda ocupa $46\text{ ha}$).",
            r"**Etapa 2: Cálculo no fragmento quadrado e determinação da perda por formato.**" + "\n" + r"No quadrado de $1.000\text{ m} \times 1.000\text{ m}$, as dimensões internas são $(1.000 - 200) \times (1.000 - 200) = 800\text{ m} \times 800\text{ m}$:" + "\n" + r"$$A_{\text{quad}} = 800 \text{ m} \times 800 \text{ m} = 640.000 \text{ m}^2 = 64{,}0 \text{ hectares}$$" + "\n" + r"Perda relativa de área de interior provocada pela forma alongada com maior perímetro exposto:" + "\n" + r"$$\text{Perda} = \frac{64{,}0 - 54{,}0}{64{,}0} \times 100\% = \frac{10{,}0}{64{,}0} \times 100\% \approx 15{,}625\% \approx 15{,}6\%$$" + "\n" + r"Geometrias circulares ou quadradas minimizam a razão perímetro/área, preservando frações muito maiores de habitat de sub-bosque intocado do que fragmentos compridos ou recortados de mesma metragem."
        ),
        (
            "Em uma bacia hidrográfica do bioma Cerrado com área total de $20.000 \\text{ hectares}$, uma empresa agropecuária desmata ilegalmente $10.000 \\text{ hectares}$ de vegetação nativa contínua em área plana sobre latossolo profundo para plantio de monocultura de grãos. Sob cobertura nativa do Cerrado, a taxa média de erosão laminar do solo era de $0{,}40 \\text{ t/ha/ano}$. Sob a lavoura sem terraceamento e com solo gradeado descoberto nas primeiras chuvas, a taxa de perda de solo salta para $20{,}40 \\text{ t/ha/ano}$ ($\Delta T = +20{,}0 \\text{ t/ha/ano}$). Sabendo que o solo carreado pelas enxurradas assoreia um reservatório hidrelétrico municipal a jusante e que o custo técnico de dragagem e remoção mecânica do lodo assoreado é de 15,00 reais por tonelada de sedimento, calcule a massa total anual de solo adicional carreado para os rios e o prejuízo econômico anual associado à dragagem em reais:",
            [
                "Massa adicional de 200.000 toneladas de solo erodido por ano, gerando um prejuízo econômico anual de 3.000.000 de reais em custos de dragagem.",
                "Massa adicional de 20.000 toneladas de solo e custo de 300.000 reais.",
                "Massa adicional de 1.000.000 toneladas de solo e custo de 15.000.000 de reais.",
                "Massa adicional de 50.000 toneladas de solo e custo de 750.000 reais.",
                "Massa adicional nula de solo e prejuízo zero, pois o solo agrícola não se move com as chuvas."
            ],
            "A",
            r"**Etapa 1: Cálculo da massa de solo adicional erodida nos 10.000 hectares por ano.**" + "\n" + r"Taxa adicional de desprendimento e arraste de solo: $\Delta T = 20{,}40 - 0{,}40 = 20{,}0 \text{ toneladas por hectare por ano}$." + "\n" + r"Para a área de $10.000 \text{ hectares}$ desmatados:" + "\n" + r"$$M_{\text{solo}} = 10.000 \text{ ha} \times 20{,}0 \text{ t/ha/ano} = 200.000 \text{ toneladas de solo fértil carreadas por ano}$$",
            r"**Etapa 2: Determinação do impacto econômico financeiro dos serviços de dragagem.**" + "\n" + r"Com custo de dragagem e desassoreamento de $15{,}00 \text{ reais por tonelada}$:" + "\n" + r"$$\text{Prejuízo anual} = 200.000 \text{ toneladas} \times 15{,}00 \text{ reais/t} = 3.000.000 \text{ de reais por ano}$$" + "\n" + r"O desmatamento no planalto impõe uma externalidade negativa de $3$ milhões de reais anuais para a gestão pública municipal de abastecimento e geração hidrelétrica, demonstrando a conexão direta entre conservação do Cerrado e economia real."
        ),
        (
            "Ao modelar matematicamente a dinâmica populacional de uma espécie invasora de peixe carnívoro (*Cichla kelberi*, tucunaré-amarelo) introduzida em um reservatório hidrelétrico no rio Paraná, a população inicial de 50 indivíduos introduzidos reproduz-se com taxa intrínseca de crescimento per capita de $r = 0{,}80 \\text{ ao ano}$ em um ambiente cuja capacidade suporte estimada para essa espécie predadora é de $K = 2.000 \\text{ peixes}$. Utilizando a equação diferencial logística de Verhulst ($dN/dt = r N (1 - N/K)$), calcule a taxa instantânea de crescimento populacional ($dN/dt$) no momento em que a população atinge $N_1 = 500 \\text{ peixes}$ e no momento em que atinge a metade da capacidade suporte ($N_2 = 1.000 \\text{ peixes}$):",
            [
                "Taxa de crescimento de 300 peixes por ano para N = 500 e Taxa máxima de 400 peixes por ano para N = 1.000.",
                "Taxa de crescimento de 50 peixes por ano para N = 500 e 100 peixes por ano para N = 1.000.",
                "Taxa de crescimento de 400 peixes por ano para N = 500 e 200 peixes por ano para N = 1.000.",
                "Taxa de crescimento de 800 peixes por ano para N = 500 e 1.600 peixes por ano para N = 1.000.",
                "Taxa de crescimento de zero peixes por ano em ambos os pontos."
            ],
            "A",
            r"**Etapa 1: Cálculo da taxa de crescimento populacional instantâneo para N = 500.**" + "\n" + r"Aplicando a equação logística com $r = 0{,}80$ e $K = 2.000$:" + "\n" + r"$$\frac{dN}{dt} = r \cdot N \cdot \left(1 - \frac{N}{K}\right)$$" + "\n" + r"Para $N = 500$:" + "\n" + r"$$\frac{dN}{dt} = 0{,}80 \times 500 \times \left(1 - \frac{500}{2.000}\right) = 400 \times (1 - 0{,}25) = 400 \times 0{,}75 = 300 \text{ novos peixes por ano}$$",
            r"**Etapa 2: Cálculo da taxa máxima de incremento populacional para N = 1.000.**" + "\n" + r"Para $N = K/2 = 1.000$ peixes:" + "\n" + r"$$\frac{dN}{dt} = 0{,}80 \times 1.000 \times \left(1 - \frac{1.000}{2.000}\right) = 800 \times (1 - 0{,}50) = 800 \times 0{,}50 = 400 \text{ novos peixes por ano}$$" + "\n" + r"A taxa máxima de invasão e multiplicação atinge o ápice de $400$ indivíduos ao ano exatamente na metade da capacidade suporte ($N = K/2$), acelerando o colapso por predação sobre as espécies nativas de lambaris e piabas desprovidas de defesas coevoluídas."
        ),
        (
            "Em um garimpo ilegal de ouro na Terra Indígena Yanomami em Roraima, garimpeiros utilizam motores a diesel para dragar sedimentos e usam mercúrio líquido para amalgamar o pó de ouro. A cada $1{,}0 \\text{ kg de ouro extraído}$, estima-se que sejam consumidos e lançados no meio ambiente cerca de $1{,}5 \\text{ kg de mercúrio metálico}$ ($Hg$), dos quais $60\\%$ são queimados com maçarico escapando como vapor de $Hg$ para a atmosfera e $40\\%$ são descartados diretamente como efluente líquido no leito dos igarapés. Se um acampamento garimpeiro clandestino extrai $120 \\text{ kg de ouro}$ em um ano de operação predatória, calcule a massa total de mercúrio lançada no ecossistema, a massa dispersa na atmosfera e a massa despejada diretamente nas águas fluviais em quilogramas:",
            [
                "Massa total de 180 kg de mercúrio lançada no ambiente, sendo 108 kg dispersos como vapor na atmosfera e 72 kg despejados diretamente nos rios.",
                "Massa total de 120 kg de mercúrio, sendo 60 kg no ar e 60 kg nos rios.",
                "Massa total de 500 kg de mercúrio, sendo 300 kg no ar e 200 kg nos rios.",
                "Massa total de 50 kg de mercúrio, sendo 25 kg no ar e 25 kg nos rios.",
                "Massa total de 18 kg de mercúrio, sendo 10 kg no ar e 8 kg nos rios."
            ],
            "A",
            r"**Etapa 1: Cálculo da massa total de mercúrio consumida na extração do ouro.**" + "\n" + r"Ouro extraído: $120 \text{ kg de Au}$." + "\n" + r"Razão de consumo: $1{,}5 \text{ kg de Hg por kg de ouro}$." + "\n" + r"Massa total de mercúrio metálico lançada no meio ambiente:" + "\n" + r"$$M_{\text{total } Hg} = 120 \text{ kg Au} \times 1{,}5 \text{ kg Hg/kg Au} = 180 \text{ kg de mercúrio líquido}$$",
            r"**Etapa 2: Determinação da partição entre emissão atmosférica e descarte aquático.**" + "\n" + r"Fração volatilizada na queima do amálgama com maçarico ($60\%$ de $180\text{ kg}$):" + "\n" + r"$$M_{\text{ar}} = 180 \times 0{,}60 = 108 \text{ kg de vapor de mercúrio na atmosfera}$$" + "\n" + r"Fração despejada nas águas fluviais e sedimentos dos igarapés ($40\%$ de $180\text{ kg}$):" + "\n" + r"$$M_{\text{água}} = 180 \times 0{,}40 = 72 \text{ kg de mercúrio líquido nos rios}$$" + "\n" + r"Quase duas centenas de quilos de um metal neurotóxico bioacumulativo são introduzidos anualmente na teia trófica de um único garimpo, provocando lesões neurológicas irreversíveis, má-formações congênitas e perda de visão em aldeias indígenas."
        ),
        (
            "Na análise biomatemática de viabilidade genética em populações pequenas, analise a perda de heterozigose esperada por geração em uma população isolada de micos-leões-dourados (*Leontopithecus rosalia*) com tamanho populacional efetivo de apenas $N_e = 25 \\text{ reprodutores}$. Pela equação da genética de populações, a taxa de perda de heterozigose por deriva genética a cada geração é dada por $\Delta H = \\frac{1}{2 N_e}$. Calcule a perda percentual de variabilidade genética por geração e a heterozigose remanescente ($H_t / H_0$) após 10 gerações consecutivas sob isolamento reprodutivo estrito ($H_t = H_0 (1 - \\frac{1}{2 N_e})^t$):",
            [
                "Perda de 2,0% de variabilidade genética por geração e Heterozigose remanescente de aproximadamente 81,7% após 10 gerações (uma perda genética cumulativa de mais de 18% da diversidade alélica).",
                "Perda de 10,0% por geração e heterozigose remanescente de 10,0%.",
                "Perda de 0,10% por geração e heterozigose remanescente de 99,0%.",
                "Perda de 5,0% por geração e heterozigose remanescente de 50,0%.",
                "Perda nula de variabilidade genética, pois populações pequenas não sofrem deriva."
            ],
            "A",
            r"**Etapa 1: Cálculo da taxa de perda de heterozigose por geração.**" + "\n" + r"Com tamanho efetivo populacional de $N_e = 25$ indivíduos:" + "\n" + r"$$\Delta H = \frac{1}{2 \cdot N_e} = \frac{1}{2 \times 25} = \frac{1}{50} = 0{,}020 = 2{,}0\% \text{ de perda por geração}$$",
            r"**Etapa 2: Determinação da heterozigose cumulativa retida após 10 gerações.**" + "\n" + r"Fração retida a cada geração: $1 - \Delta H = 1 - 0{,}020 = 0{,}980$." + "\n" + r"Após $t = 10 \text{ gerações}$:" + "\n" + r"$$\frac{H_{10}}{H_0} = (0{,}980)^{10} \approx 0{,}81707 = 81{,}71\% \approx 81{,}7\%$$" + "\n" + r"A perda de variabilidade é de $100\% - 81{,}7\% = 18{,}3\%$. Em apenas 10 gerações de isolamento, a população perde quase um quinto de todo o seu patrimônio genético por endogamia, comprovando a urgência dos corredores ecológicos para conectar fragmentos isolados."
        ),
        (
            "Em uma lagoa urbana eutrofizada com volume de $100.000 \\text{ m}^3$ de água, a concentração inicial de oxigênio dissolvido em equilíbrio é de $OD_0 = 8{,}0 \\text{ mg/L}$ ($8{,}0 \\text{ g/m}^3$, totalizando $800 \\text{ kg de } O_2$ dissolvido). Um despejo clandestino de esgoto doméstico não tratado introduz uma carga orgânica com Demanda Bioquímica de Oxigênio total de $DBO = 650 \\text{ kg de } O_2$ requeridos para a digestão bacteriana aeróbia nos primeiros 5 dias. Desconsiderando a reaeração pela atmosfera, calcule a concentração residual de oxigênio dissolvido na água da lagoa após o consumo do esgoto e determine se o ambiente entrará em hipóxia crítica (definida internacionalmente como $OD < 2{,}0 \\text{ mg/L}$ para a sobrevivência de peixes):",
            [
                "A concentração residual de oxigênio despenca para 1,50 mg/L (restando apenas 150 kg de O2), caracterizando estado crítico de hipóxia e provocando asfixia e mortandade em massa da ictiofauna.",
                "A concentração residual de oxigênio permanece em 8,0 mg/L sem nenhuma alteração.",
                "A concentração residual cai para 6,50 mg/L sem risco para a fauna aquática.",
                "A concentração residual de oxigênio atinge zero instantaneamente no primeiro segundo.",
                "A concentração de oxigênio aumenta para 15,0 mg/L devido à fertilização mineral."
            ],
            "A",
            r"**Etapa 1: Determinação do oxigênio dissolvido total consumido e restante.**" + "\n" + r"Massa inicial de oxigênio na lagoa: $M_{OD0} = 100.000 \text{ m}^3 \times 8{,}0 \text{ g/m}^3 = 800.000 \text{ g} = 800 \text{ kg de } O_2$." + "\n" + r"Consumo biológico de oxigênio pelas bactérias decompositoras: $650 \text{ kg de } O_2$." + "\n" + r"Massa residual de oxigênio dissolvido:" + "\n" + r"$$M_{\text{residual}} = 800 \text{ kg} - 650 \text{ kg} = 150 \text{ kg de } O_2$$",
            r"**Etapa 2: Cálculo da concentração residual e diagnóstico ecotoxicológico.**" + "\n" + r"Concentração final de oxigênio dissolvido:" + "\n" + r"$$OD_{\text{final}} = \frac{150 \text{ kg}}{100.000 \text{ m}^3} = \frac{150.000 \text{ g}}{100.000 \text{ m}^3} = 1{,}50 \text{ g/m}^3 = 1{,}50 \text{ mg/L}$$" + "\n" + r"Como $OD_{\text{final}} = 1{,}50 \text{ mg/L} < 2{,}0 \text{ mg/L}$, o corpo d'água atinge hipóxia severa: peixes e invertebrados aeróbios morrem por sufocamento mecânico, restando apenas bactérias anaeróbias fermentativas que liberam sulfeto de hidrogênio e metano de odor fétido."
        ),
        (
            "Em um projeto de restauração florestal para compensação de reserva legal degradada no Pontal do Paranapanema (SP), uma propriedade deve recuperar $40 \\text{ hectares}$ de Mata Atlântica conectando dois fragmentos florestais isolados. O projeto combina plantio em área total de $20 \\text{ hectares}$ (densidade de $1.500 \\text{ mudas/ha}$ a um custo de 12,00 reais por muda plantada e mantida por 2 anos) com regeneração natural assistida e cercamento nos outros $20 \\text{ hectares}$ (custo de 3.000,00 reais por hectare). Calcule a quantidade total de mudas plantadas e o custo financeiro total do projeto de recuperação florestal em reais:",
            [
                "Plantio de 30.000 mudas florestais e Custo financeiro total do projeto de 420.000 reais.",
                "Plantio de 10.000 mudas e Custo total de 120.000 reais.",
                "Plantio de 50.000 mudas e Custo total de 600.000 reais.",
                "Plantio de 15.000 mudas e Custo total de 200.000 reais.",
                "Plantio de 3.000 mudas e Custo total de 50.000 reais."
            ],
            "A",
            r"**Etapa 1: Cálculo das mudas e custos do plantio ativo em área total.**" + "\n" + r"Área de plantio ativo: $20 \text{ hectares}$." + "\n" + r"Mudas necessárias: $20 \text{ ha} \times 1.500 \text{ mudas/ha} = 30.000 \text{ mudas}$." + "\n" + r"Custo de mudas, insumos, plantio e coroamento a $12{,}00 \text{ reais por muda}$:" + "\n" + r"$$C_{\text{plantio}} = 30.000 \text{ mudas} \times 12{,}00 \text{ reais/muda} = 360.000 \text{ reais}$$",
            r"**Etapa 2: Cálculo dos custos de regeneração natural assistida e total geral.**" + "\n" + r"Área de regeneração assistida: $20 \text{ hectares}$." + "\n" + r"Custo de cercamento, aceiros e eliminação de formigas a $3.000{,}00 \text{ reais/ha}$:" + "\n" + r"$$C_{\text{assistida}} = 20 \text{ ha} \times 3.000{,}00 \text{ reais/ha} = 60.000 \text{ reais}$$" + "\n" + r"Custo global consolidado de restauração:" + "\n" + r"$$\text{Custo total} = 360.000 + 60.000 = 420.000 \text{ reais}$$" + "\n" + r"O investimento restaura o corredor florestal, viabilizando o fluxo gênico da fauna e cumprindo as exigências do Código Florestal Brasileiro (Lei nº 12.651/2012)."
        ),
        (
            "Em uma análise demográfica de atropelamento de fauna silvestre em uma rodovia federal não pedagiada que corta uma Unidade de Conservação no Cerrado ao longo de $50 \\text{ km}$ de extensão, a taxa média anual de atropelamento registrada por biólogos é de $120 \\text{ mamíferos de médio e grande porte por km por ano}$. A concessionária privada assume o trecho e implanta um sistema integrado de mitigação composto por cerca viva condutora, telas de direcionamento de fauna e 10 passagens subterrâneas (túneis com substrato vegetal e sensores), reduzindo a taxa de atropelamentos em $85\\%$. Calcule o número total de animais atropelados por ano antes da intervenção e a quantidade anual de animais silvestres salvos pelo sistema de mitigação ecológica:",
            [
                "Registravam-se 6.000 mamíferos atropelados por ano antes da obra e o sistema de passagens salva 5.100 animais silvestres anualmente.",
                "Registravam-se 1.200 atropelamentos e o sistema salva 600 animais por ano.",
                "Registravam-se 10.000 atropelamentos e o sistema salva 1.000 animais por ano.",
                "Registravam-se 500 atropelamentos e o sistema salva 250 animais por ano.",
                "Registravam-se 600 atropelamentos e o sistema salva 510 animais por ano."
            ],
            "A",
            r"**Etapa 1: Determinação do número total de animais atropelados na rodovia original.**" + "\n" + r"Extensão da rodovia: $50 \text{ km}$." + "\n" + r"Taxa média original: $120 \text{ atropelamentos por km por ano}$." + "\n" + r"Total de mortes anuais de mamíferos:" + "\n" + r"$$N_{\text{antes}} = 50 \text{ km} \times 120 \text{ animais/km/ano} = 6.000 \text{ mamíferos mortos por ano}$$",
            r"**Etapa 2: Cálculo da redução obtida e número de animais salvos.**" + "\n" + r"Com eficácia de mitigação de $85\%$ ($0{,}85$):" + "\n" + r"$$N_{\text{salvos}} = 6.000 \times 0{,}85 = 5.100 \text{ animais silvestres salvos por ano}$$" + "\n" + r"O número de atropelamentos remanescentes cai de $6.000$ para apenas $900$ animais/ano, preservando espécimes reprodutores vitais de tamanduás-bandeira, antas, lobos-guará e jaguatiricas."
        ),
        (
            "Ao monitorar o microclima e a dinâmica da borda florestal na Amazônia Oriental, sensores de radiação e temperatura registram que a temperatura média do solo ao meio-dia a $10 \\text{ metros}$ da borda exposta para pastagem atinge $T_{\\text{borda}} = 38{,}0^\\circ\\text{C}$ com umidade relativa do ar de $45\\%$, enquanto no interior intocado da mata (a $300 \\text{ metros}$ da margem) a temperatura do solo estabiliza-se em $T_{\\text{interior}} = 25{,}0^\\circ\\text{C}$ com umidade de $90\\%$. Analise as consequências ecológicas desse gradiente microclimático sobre a germinação de sementes e sobrevivência de mudas de espécies florestais clímax umbrófilas versus lianas heliófitas pioneiras:",
            [
                "A dessecação térmica e hídrica na faixa de borda mata embriões de sementes clímax e inibe fungos micorrízicos, favorecendo a proliferação agressiva de lianas e gramíneas heliófitas que sufocam o dossel e aumentam a inflamabilidade da floresta.",
                "A temperatura de 38°C acelera o crescimento de árvores nobres clímax em dez vezes.",
                "O microclima de interior provoca a morte de todas as espécies florestais nativas.",
                "A umidade de 90% transforma o interior da floresta em um deserto pedregoso.",
                "Não existe nenhuma diferença na flora ou fauna entre a borda e o interior da mata."
            ],
            "A",
            r"**Etapa 1: Caracterização das alterações biofísicas na borda florestal.**" + "\n" + r"A exposição direta à radiação solar e aos ventos secos da pastagem eleva a temperatura do solo em $+13{,}0^\circ\text{C}$ ($38^\circ\text{C}$ vs $25^\circ\text{C}$) e despenca a umidade relativa do ar pela metade ($45\%$ vs $90\%$)." + "\n" + r"Essa amplitude térmica desidrata a serapilheira e aumenta o déficit de pressão de vapor foliar dos vegetais nativos.",
            r"**Etapa 2: Ruptura da sucessão ecológica e dominância de lianas pioneiras.**" + "\n" + r"Plântulas de espécies clímax são intolerantes a potenciais hídricos negativos e estresse de temperatura, sofrendo dessecação meristemática letal." + "\n" + r"Em contrapartida, cipós e trepadeiras heliófitas pioneiras (lianas) proliferam em massa na borda, cobrindo as copas das árvores periféricas, quebrando galhos por sobrepeso e acumulando biomassa fina altamente inflamável, retroalimentando o risco de incêndios florestais."
        ),
        (
            "Em uma lagoa costeira receptora de efluentes agrícolas com inseticida organofosforado, a meia-vida do composto na água sob radiação solar é de $t_{1/2} = 15 \\text{ dias}$. Se após uma aplicação massiva nas lavouras a concentração inicial do pesticida na lagoa atinge $C_0 = 160 \\text{ microgramas por litro}$ ($\\mu\\text{g/L}$), determine a concentração residual do pesticida após 60 dias (4 meias-vidas completas) e avalie se o efluente continuará tóxico para o zooplâncton, cuja concentração letal média é $LC_{50} = 5{,}0 \\ \\mu\\text{g/L}$:",
            [
                "Concentração residual de 10,0 microgramas por litro após 60 dias, permanecendo duas vezes acima da concentração letal média LC50 e mantendo a toxicidade aguda para o zooplâncton.",
                "Concentração residual de 40,0 microgramas por litro.",
                "Concentração residual de 0,10 micrograma por litro eliminando a toxicidade.",
                "Concentração residual nula após 15 dias de radiação solar.",
                "Concentração residual de 80,0 microgramas por litro."
            ],
            "A",
            r"**Etapa 1: Aplicação da lei do decaimento exponencial de meia-vida.**" + "\n" + r"Concentração inicial: $C_0 = 160 \ \mu\text{g/L}$ e meia-vida $t_{1/2} = 15 \text{ dias}$." + "\n" + r"Número de meias-vidas decorridas em 60 dias: $n = 60 / 15 = 4 \text{ meias-vidas}$." + "\n" + r"Concentração residual após 4 decaimentos sucessivos:" + "\n" + r"$$C(60) = \frac{C_0}{2^n} = \frac{160}{2^4} = \frac{160}{16} = 10{,}0 \ \mu\text{g/L}$$",
            r"**Etapa 2: Avaliação do limiar ecotoxicológico sobre a comunidade biológica.**" + "\n" + r"A concentração letal média do zooplâncton é $LC_{50} = 5{,}0 \ \mu\text{g/L}$." + "\n" + r"Como $C(60) = 10{,}0 \ \mu\text{g/L} = 2 \times LC_{50}$, o nível de contaminação residual continua provocando mortalidade superior a $50\%$ nos microcrustáceos (dáfnias e copépodes), colapsando a base da pirâmide trófica e impedindo a recuperação de alevinos por dois meses inteiros."
        ),
        (
            "Em uma Reserva Biológica (REBIO) de Proteção Integral na Amazônia com área de $100.000 \\text{ hectares}$, a equipe de fiscalização do ICMBio detecta uma invasão de garimpo ilegal que desmata $500 \\text{ hectares}$ de floresta ripária ao longo de um rio. Sabendo que cada hectare de floresta primária amazônica estoca em média $160 \\text{ toneladas de carbono}$ em sua biomassa viva acima do solo e que $80\\%$ desse carbono é oxidado e liberado como $CO_2$ após a derrubada e queima das árvores, calcule a quantidade total de $CO_2$ fóssil/biogênico emitido para a atmosfera por esse garimpo em toneladas (fator de conversão $44/12 \\approx 3{,}67$):",
            [
                "Emissão de aproximadamente 234.880 toneladas de dióxido de carbono (CO2) na atmosfera decorrentes do desmatamento de 500 hectares.",
                "Emissão de 50.000 toneladas de CO2.",
                "Emissão de 500.000 toneladas de CO2.",
                "Emissão de 10.000 toneladas de CO2.",
                "Emissão nula de CO2, pois a floresta ripária não armazena carbono orgânico."
            ],
            "A",
            r"**Etapa 1: Cálculo da massa total de carbono florestal liberada.**" + "\n" + r"Área desmatada: $500 \text{ hectares}$." + "\n" + r"Estoque de carbono por hectare: $160 \text{ t C/ha}$." + "\n" + r"Carbono total estocado na vegetação suprimida: $500 \times 160 = 80.000 \text{ toneladas de carbono}$." + "\n" + r"Massa de carbono efetivamente volatilizada na queima ($80\%$ de $80.000\text{ t}$):" + "\n" + r"$$M_C = 80.000 \times 0{,}80 = 64.000 \text{ toneladas de carbono}$$",
            r"**Etapa 2: Conversão estequiométrica em dióxido de carbono equivalente.**" + "\n" + r"Com fator de conversão molar $44 / 12 \approx 3{,}67$:" + "\n" + r"$$M_{CO_2} = 64.000 \text{ t C} \times 3{,}67 \text{ t } CO_2\text{/t C} \approx 234.880 \text{ toneladas de } CO_2$$" + "\n" + r"A invasão ilegal de apenas 500 hectares em uma unidade de conservação despeja quase um quarto de milhão de toneladas de gases estufa no ar, agravando a crise climática planetária."
        ),
        (
            "Em uma usina hidrelétrica no rio Tietê (SP), o mexilhão-dourado invasor encrusta-se nas grelhas metálicas de tomada d'água das turbinas com densidade de $80.000 \\text{ indivíduos por metro quadrado}$. Sabendo que cada molusco adulto filtra ativamente em média $0{,}10 \\text{ litro de água por hora}$, calcule o volume total de água filtrado por uma colônia de mexilhões instalada sobre uma área de gradeamento de $50{,}0 \\text{ m}^2$ em um dia de operação ($24 \\text{ horas}$) em metros cúbicos (m³):",
            [
                "Volume filtrado de 9.600 metros cúbicos de água por dia (equivalente a 9.600.000 litros de água filtrados diariamente pela colônia).",
                "Volume filtrado de 960 metros cúbicos por dia.",
                "Volume filtrado de 96.000 metros cúbicos por dia.",
                "Volume filtrado de 1.000 metros cúbicos por dia.",
                "Volume filtrado de 100 metros cúbicos por dia."
            ],
            "A",
            r"**Etapa 1: Determinação do número total de indivíduos encrustados.**" + "\n" + r"Área de grelha metálica colonizada: $50{,}0 \text{ m}^2$." + "\n" + r"Densidade populacional: $80.000 \text{ mexilhões/m}^2$." + "\n" + r"Número total de moluscos filtradores:" + "\n" + r"$$N = 50{,}0 \text{ m}^2 \times 80.000 \text{ indivíduos/m}^2 = 4.000.000 \text{ indivíduos (quatro milhões de mexilhões)}$$",
            r"**Etapa 2: Cálculo da vazão volumétrica de filtração em 24 horas.**" + "\n" + r"Taxa individual de filtração: $0{,}10 \text{ L/h/indivíduo}$." + "\n" + r"Vazão horária total: $4.000.000 \times 0{,}10 \text{ L/h} = 400.000 \text{ litros por hora}$." + "\n" + r"Em 24 horas contínuas de filtração:" + "\n" + r"$$V_{\text{diário}} = 400.000 \text{ L/h} \times 24 \text{ h} = 9.600.000 \text{ litros d'água/dia}$$" + "\n" + r"Convertendo para metros cúbicos ($1 \text{ m}^3 = 1.000 \text{ L}$):" + "\n" + r"$$V = \frac{9.600.000 \text{ L}}{1.000 \text{ L/m}^3} = 9.600 \text{ m}^3\text{ de água filtrados por dia}$$" + "\n" + r"Essa massiva capacidade de filtração remove algas e plâncton nativo da água, alterando a transparência e roubando a base alimentar de peixes nativos do reservatório."
        ),
        (
            "Em projetos de preservação de tartarugas marinhas (*Caretta caretta*, tartaruga-cabeçuda) ameaçadas de extinção em praias de desova no litoral norte da Bahia, a poluição luminosa artificial de postes e resorts costeiros desorienta os filhotes recém-eclodidos, que caminham em direção ao asfalto em vez de seguirem o reflexo natural da lua no mar. De cada ninho com 100 ovos eclodidos em praias com iluminação artificial intensa, $75\\%$ dos filhotes desorientam-se e morrem por desidratação ou atropelamento. Sabendo que em uma praia são postos 200 ninhos na temporada reprodutiva, quantos filhotes morrem devido à poluição luminosa e quantos seriam salvos com a simples implantação de iluminação ecológica âmbar direcionada que reduz a desorientação a apenas $5\\%$?",
            [
                "Morrem 15.000 filhotes por ano na praia iluminada; com iluminação ecológica, 14.000 tartarugas filhotes adicionais seriam salvas por temporada.",
                "Morrem 5.000 filhotes e seriam salvas 2.000 tartarugas.",
                "Morrem 1.500 filhotes e seriam salvas 1.000 tartarugas.",
                "Morrem 20.000 filhotes e seriam salvas 5.000 tartarugas.",
                "Morrem zero filhotes, pois a luz artificial atrai os filhotes diretamente para o mar."
            ],
            "A",
            r"**Etapa 1: Cálculo da mortalidade sob iluminação convencional não direcionada.**" + "\n" + r"Total de filhotes eclodidos em 200 ninhos: $200 \text{ ninhos} \times 100 \text{ filhotes/ninho} = 20.000 \text{ filhotes}$." + "\n" + r"Mortalidade por desorientação sob luz artificial comum ($75\%$ de $20.000$):" + "\n" + r"$$N_{\text{mortos}} = 20.000 \times 0{,}75 = 15.000 \text{ tartarugas filhotes mortas na temporada}$$",
            r"**Etapa 2: Determinação do número de filhotes salvos com iluminação ecológica.**" + "\n" + r"Com iluminação protegida de baixa intensidade âmbar, a desorientação cai para $5\%$ ($0{,}05 \times 20.000 = 1.000 \text{ mortos}$)." + "\n" + r"Filhotes adicionais salvos a cada temporada:" + "\n" + r"$$\text{Filhotes salvos} = 15.000 - 1.000 = 14.000 \text{ tartarugas marinhas salvas por ano}$$" + "\n" + r"A adequação da iluminação costeira é uma medida barata e de altíssimo impacto para a recuperação de populações de tartarugas marinhas ameaçadas de extinção no Brasil."
        ),
        (
            "Em uma análise dos impactos das mudanças climáticas sobre a acidificação dos oceanos, a absorção continuada de dióxido de carbono ($CO_2$) pela água do mar reduz a disponibilidade de íons carbonato ($CO_3^{2-}$), indispensáveis para a calcificação de corais pétreos e conchas de moluscos marinhos ($Ca^{2+} + CO_3^{2-} \\rightarrow CaCO_3$). Explique o mecanismo químico da acidificação marinha decorrente da queima de combustíveis fósseis e analise por que recifes de corais como os do Parque Nacional Marinho de Abrolhos sofrem branqueamento e dissolução esquelética:",
            [
                "O CO2 dissolvido reage com a água formando ácido carbônico (H2CO3) que se dissocia liberando H⁺; esses íons reagem com o carbonato formando bicarbonato (HCO3⁻), esgotando o CO3²⁻ livre e forçando a descalcificação e dissolução do carbonato de cálcio dos recifes.",
                "O gás carbônico dissolve o sal do oceano transformando o mar em água doce.",
                "O CO2 aquece as águas oceânicas até atingir a temperatura de fusão do chumbo.",
                "A acidificação dos oceanos é causada pelo despejo de lixo hospitalar nas praias.",
                "Os corais produzem mais esqueleto calcário quando a água atinge pH extremamente ácido."
            ],
            "A",
            r"**Etapa 1: Equacionamento químico da acidificação marinha.**" + "\n" + r"A queima de combustíveis fósseis eleva o $CO_2$ atmosférico, que se dissolve no mar: $CO_2 + H_2O \rightleftharpoons H_2CO_3 \rightleftharpoons H^+ + HCO_3^-$." + "\n" + r"O aumento dos íons hidrogênio ($H^+$) reduz o pH da água oceânica (acidificação).",
            r"**Etapa 2: Esgotamento do estado de saturação de aragonita e impacto sobre os corais.**" + "\n" + r"Os íons $H^+$ em excesso reagem avidamente com os íons carbonato livres: $H^+ + CO_3^{2-} \rightleftharpoons HCO_3^-$." + "\n" + r"Isso derruba a saturação de carbonato ($\Omega_{\text{arag}}$); corais não conseguem precipitar seus esqueletos de aragonita ($CaCO_3$) e as estruturas calcárias existentes sofrem corrosão química ácida, desestruturando os recifes que abrigam 25% da biodiversidade marinha."
        ),
        (
            "Em uma pastagem degradada de $100 \\text{ hectares}$ no Cerrado, uma invasão maciça por capim-braquiária exótico (*Urochloa decumbens*) impede a regeneração de árvores nativas devido à produção de substâncias químicas alelopáticas que inibem a germinação de sementes arbóreas e ao sombreamento rente ao solo. Para recuperar a área, uma equipe técnica realiza o controle mecânico da forragem invasora e aplica semeadura direta de sementes nativas ('muvuca de sementes') a uma densidade de $50 \\text{ kg de sementes diversas por hectare}$ ao custo de 80,00 reais por kg de sementes. Calcule a massa total de sementes nativas necessária para os 100 hectares e o custo financeiro total de aquisição da muvuca em reais:",
            [
                "Necessidade de 5.000 kg de sementes nativas (5 toneladas) e Custo de aquisição de 400.000 reais.",
                "Necessidade de 500 kg de sementes e Custo de 40.000 reais.",
                "Necessidade de 50.000 kg de sementes e Custo de 4.000.000 de reais.",
                "Necessidade de 1.000 kg de sementes e Custo de 80.000 reais.",
                "Necessidade de 250 kg de sementes e Custo de 20.000 reais."
            ],
            "A",
            r"**Etapa 1: Determinação da massa total de sementes nativas.**" + "\n" + r"Área de plantio por muvuca: $100 \text{ hectares}$." + "\n" + r"Taxa de semeadura direta: $50 \text{ kg de sementes por hectare}$." + "\n" + r"Massa total de sementes florestais e arbustivas necessárias:" + "\n" + r"$$M_{\text{sementes}} = 100 \text{ ha} \times 50 \text{ kg/ha} = 5.000 \text{ kg de sementes (5 toneladas)}$$",
            r"**Etapa 2: Cálculo financeiro do custo de aquisição da muvuca.**" + "\n" + r"Com custo de aquisição de redes de sementes comunitárias a $80{,}00 \text{ reais por kg}$:" + "\n" + r"$$\text{Custo total} = 5.000 \text{ kg} \times 80{,}00 \text{ reais/kg} = 400.000 \text{ reais}$$" + "\n" + r"A muvuca de sementes é uma técnica de alta eficiência ecológica e menor custo que o plantio convencional de mudas, restaurando dezenas de espécies do Cerrado e gerando renda para coletores indígenas e tradicionais."
        ),
        (
            "Em uma lagoa costeira de $2{,}0 \\text{ km}^2$ ($2.000.000 \\text{ m}^2$) com profundidade média de $1{,}50 \\text{ metro}$ ($3.000.000 \\text{ m}^3$ de água), a contaminação crônica por esgoto e fertilizantes mantém uma floração persistente de cianobactérias tóxicas (*Microcystis aeruginosa*), com densidade celular de $200.000 \\text{ células por mililitro}$ ($2{,}0 \\times 10^8 \\text{ células por litro}$). As cianobactérias produzem a hepatotoxina microcistina a uma taxa média de $0{,}050 \\text{ microgramas por milhão de células}$. Calcule a concentração total de microcistina presente na água da lagoa em microgramas por litro ($\\mu\\text{g/L}$) e compare com o limite máximo de potabilidade estabelecido pelo Ministério da Saúde do Brasil ($1{,}0 \\ \\mu\\text{g/L}$):",
            [
                "Concentração de 10,0 microgramas por litro na água da lagoa, estando exatamente 10 vezes acima do limite máximo de segurança para saúde humana.",
                "Concentração de 1,0 micrograma por litro dentro do limite permitido.",
                "Concentração de 0,10 micrograma por litro sem risco toxicológico.",
                "Concentração de 100,0 microgramas por litro estando 100 vezes acima.",
                "Concentração nula de toxinas, pois as cianobactérias não sintetizam substâncias químicas."
            ],
            "A",
            r"**Etapa 1: Cálculo da produção de toxina celular por litro de água.**" + "\n" + r"Densidade de cianobactérias: $200.000 \text{ células/mL} = 2{,}0 \times 10^8 \text{ células por litro}$." + "\n" + r"Em milhões de células por litro: $200 \text{ milhões de células/L}$." + "\n" + r"Produção de microcistina por milhão de células: $0{,}050 \ \mu\text{g}$." + "\n" + r"Concentração total de toxina na água:" + "\n" + r"$$C_{\text{toxina}} = 200 \text{ milhões de células/L} \times 0{,}050 \ \mu\text{g/milhão de células} = 10{,}0 \ \mu\text{g/L}$$",
            r"**Etapa 2: Comparação regulatória e diagnóstico sanitário.**" + "\n" + r"Limite máximo permitido pela Portaria de Consolidação GM/MS nº 888: $1{,}0 \ \mu\text{g/L}$." + "\n" + r"Razão de contaminação acima do padrão seguro:" + "\n" + r"$$\text{Razão} = \frac{10{,}0 \ \mu\text{g/L}}{1{,}0 \ \mu\text{g/L}} = 10{,}0 \text{ vezes o limite máximo permitido}$$" + "\n" + r"A ingestão da água contaminada por florações tóxicas causa necrose hepática aguda, lesões gástricas e hemorragias, justificando investimentos urgentes em saneamento e tratamento de efluentes."
        ),
        (
            "Na proteção estuarina do peixe-boi-marinho (*Trichechus manatus*), mamífero aquático ameaçado de extinção que habita estuários no Nordeste brasileiro, a principal causa de mortalidade antropogênica é a colisão com hélices de embarcações motorizadas rápidas (lanchas e jet-skis). Em uma área costeira de $100 \\text{ km}^2$ com população estimada em apenas 40 peixes-bois, a taxa de mortalidade por colisões de barcos atinge $4 \\text{ indivíduos adultos por ano}$ ($10\\%$ da população total ao ano), enquanto a taxa intrínseca de natalidade da espécie (que gera um único filhote após 13 meses de gestação e 2 anos de amamentação) é de apenas $1 \\text{ novo filhote a cada 2 anos por fêmea adulta}$, gerando um crescimento populacional líquido negativo de $\Delta N = -2 \\text{ indivíduos por ano}$. Se essa taxa de mortalidade persistir sem fiscalização, em quantos anos essa população local estará funcionalmente extinta ($N < 5$ indivíduos)?",
            [
                "A população estará funcionalmente extinta em aproximadamente 18 anos, exigindo zoneamento náutico com limitação de velocidade e fiscalização rigorosa nos estuários.",
                "A população estará extinta em 2 anos.",
                "A população estará extinta em 100 anos.",
                "A população nunca se extinguirá porque as tartarugas marinhas protegem os peixes-bois.",
                "A população atinge a estabilidade demográfica em 50 anos sem intervenção."
            ],
            "A",
            r"**Etapa 1: Modelagem da taxa líquida de declínio demográfico anual.**" + "\n" + r"População inicial: $N_0 = 40 \text{ peixes-bois}$." + "\n" + r"Taxa anual líquida de perda populacional: $\frac{dN}{dt} = -2 \text{ indivíduos por ano}$." + "\n" + r"Indivíduos a serem perdidos até o limiar de extinção funcional ($N_{\text{crítico}} = 4$):" + "\n" + r"$$\Delta N = 40 - 4 = 36 \text{ animais}$$",
            r"**Etapa 2: Determinação do tempo de colapso populacional.**" + "\n" + r"Tempo até a quase extinção local:" + "\n" + r"$$t = \frac{\Delta N}{|\frac{dN}{dt}|} = \frac{36 \text{ animais}}{2 \text{ animais/ano}} = 18 \text{ anos}$$" + "\n" + r"Em menos de duas décadas, a lentidão reprodutiva associada a colisões evitáveis com lanchas elimina a população local, exigindo velocidade restrita em estuários e áreas marinhas protegidas."
        ),
        (
            "Em uma análise abrangente de biologia da conservação baseada na Convenção sobre Diversidade Biológica (Meta 30x30 do Marco Global de Kunming-Montreal), os países signatários comprometeram-se a proteger efetivamente pelo menos $30\\%$ das áreas terrestres e marinhas do planeta até o ano de 2030. Considerando que o território continental do Brasil possui cerca de $8.515.000 \\text{ km}^2$, calcule a extensão territorial mínima que deve estar sob Unidades de Conservação ou Terras Indígenas demarcadas para atingir a meta de $30\\%$ no país em quilômetros quadrados (km²) e em milhões de hectares:",
            [
                "Extensão mínima de 2.554.500 km² (equivalente a 255,45 milhões de hectares protegidos sob gestão sustentável).",
                "Extensão de 500.000 km² (50 milhões de hectares).",
                "Extensão de 8.515.000 km² (851,5 milhões de hectares).",
                "Extensão de 1.000.000 km² (100 milhões de hectares).",
                "Extensão de 25.545 km² (2,55 milhões de hectares)."
            ],
            "A",
            r"**Etapa 1: Cálculo da área territorial mínima requerida pela meta internacional.**" + "\n" + r"Território continental do Brasil: $A_{\text{Brasil}} = 8.515.000 \text{ km}^2$." + "\n" + r"Meta percentual de proteção de $30\%$ ($0{,}30$):" + "\n" + r"$$A_{\text{protegida}} = 8.515.000 \text{ km}^2 \times 0{,}30 = 2.554.500 \text{ km}^2$$",
            r"**Etapa 2: Conversão em hectares e implicações de política pública.**" + "\n" + r"Como $1 \text{ km}^2 = 100 \text{ hectares}$:" + "\n" + r"$$A_{\text{ha}} = 2.554.500 \times 100 = 255.450.000 \text{ hectares} = 255{,}45 \text{ milhões de hectares}$$" + "\n" + r"Para cumprir o compromisso internacional de frear a perda de biodiversidade, o Brasil precisa consolidar e expandir suas redes de parques, reservas extrativistas e terras indígenas, protegendo mais de dois milhões e meio de quilômetros quadrados de biomas nativos."
        ),
        (
            "Durante avaliações fitossociológicas e edáficas sobre a desertificação no Núcleo de Gilbués (PI) no bioma Cerrado/Caatinga, a erosão hídrica severa em solo de arenito exposto por desmatamento formou voçorocas gigantes com profundidade média de $15 \\text{ metros}$ e largura de $20 \\text{ metros}$ que avançam a uma taxa linear de $10 \\text{ metros por ano}$ em um comprimento total de ravina de $500 \\text{ metros}$. Calcule o volume total de solo fértil colapsado e tragado pela voçoroca em um único ano em metros cúbicos (m³) e a massa correspondente considerando a densidade aparente do solo como $\\rho = 1{,}50 \\text{ t/m}^3$:",
            [
                "Volume colapsado de 3.000 metros cúbicos de solo por ano, correspondendo a uma massa de 4.500 toneladas de terra perdida anualmente por uma única voçoroca.",
                "Volume de 300 metros cúbicos e massa de 450 toneladas por ano.",
                "Volume de 30.000 metros cúbicos e massa de 45.000 toneladas por ano.",
                "Volume de 1.500 metros cúbicos e massa de 2.250 toneladas por ano.",
                "Volume nulo, pois as voçorocas não aumentam de tamanho com as chuvas."
            ],
            "A",
            r"**Etapa 1: Determinação da secção transversal e volume anual de solo colapsado.**" + "\n" + r"Profundidade da fenda: $15 \text{ metros}$." + "\n" + r"Largura da voçoroca: $20 \text{ metros}$." + "\n" + r"Área de secção reta aproximada: $A_s = 15 \times 20 = 300 \text{ m}^2$." + "\n" + r"Avanço linear da erosão de cabeceira em um ano: $\Delta L = 10 \text{ metros/ano}$." + "\n" + r"Volume anual de solo tragado pela voçoroca:" + "\n" + r"$$V = A_s \cdot \Delta L = 300 \text{ m}^2 \times 10 \text{ m} = 3.000 \text{ m}^3\text{ de solo por ano}$$",
            r"**Etapa 2: Cálculo da massa de solo e diagnóstico geomorfológico.**" + "\n" + r"Com densidade aparente do solo de $\rho = 1{,}50 \text{ t/m}^3$:" + "\n" + r"$$M_{\text{solo}} = 3.000 \text{ m}^3 \times 1{,}50 \text{ t/m}^3 = 4.500 \text{ toneladas de solo perdidas por ano}$$" + "\n" + r"A destruição da vegetação de cerrado sobre solos arenosos frágeis ativa processos erosivos catastróficos que engolem estradas e pastagens, assoreiam mananciais e transformam terras produtivas em deserto estéril de difícil regeneração."
        )
    ]

    print(f"Básicas: {len(basicas)}, Intermediárias: {len(intermediarias)}, Difíceis: {len(dificeis)}")
    assert len(basicas) == 20
    assert len(intermediarias) == 20
    assert len(dificeis) == 20

    linhas = []
    linhas.append("---")
    linhas.append('série: "7º Ano do Ensino Fundamental"')
    linhas.append('disciplina: "Ciências"')
    linhas.append('unidade_temática: "Vida e evolução"')
    linhas.append('objeto_de_conhecimento: "Impactos ambientais, dinâmica de populações e conservação da biodiversidade"')
    linhas.append('habilidades: "EF07CI08"')
    linhas.append('ebook_fonte: "content/fundamental-2/7-ano/ciencias/cap-07-impactos-ambientais-conservacao/ebooks/ef07ci08.md"')
    linhas.append('total_exercicios: 60')
    linhas.append('distribuicao: "20 Básicas | 20 Intermediárias | 20 Difíceis"')
    linhas.append('nivel_dificuldade: "Balanceado (Básico, Intermediário, Difícil)"')
    linhas.append('tempo_estimado_resolucao: "120 minutos"')
    linhas.append('status_de_revisao: "Homologado"')
    linhas.append('palavras_chave: ["impactos ambientais", "dinâmica de populações", "conservação da biodiversidade", "fragmentação de hábitats", "efeito de borda", "espécies invasoras", "SNUC", "unidades de conservação"]')
    linhas.append('fonte_bibliografica: "Base Nacional Comum Curricular (MEC, 2018); MMA, Sistema Nacional de Unidades de Conservação (2011); Odum, Fundamentos de Ecologia (Cengage, 2011); Primack & Rodrigues, Biologia da Conservação (Planta, 2001); Ricklefs, A Economia da Natureza (Guanabara Koogan, 2016)."')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios: Impactos Ambientais, Dinâmica de Populações e Conservação da Biodiversidade\n")

    # Seção 1: Básicas
    linhas.append("## Nível Básico (Questões 01 a 20)\n")
    for i, (enunciado, alts, gab, resolucao) in enumerate(basicas, start=1):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF07CI08 | dificuldade: basico | objeto: Impactos ambientais, dinâmica de populações e conservação da biodiversidade -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for letra, alt in zip(letras, alts):
            linhas.append(f"- ({letra}) {alt}")
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}). {resolucao}\n")

    # Seção 2: Intermediárias
    linhas.append("## Nível Intermediário (Questões 21 a 40)\n")
    for i, (enunciado, alts, gab, resolucao) in enumerate(intermediarias, start=21):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF07CI08 | dificuldade: intermediario | objeto: Impactos ambientais, dinâmica de populações e conservação da biodiversidade -->")
        linhas.append(f"### Questão {i}")
        linhas.append(f"{enunciado}\n")
        letras = ["A", "B", "C", "D", "E"]
        for letra, alt in zip(letras, alts):
            linhas.append(f"- ({letra}) {alt}")
        linhas.append(f"\n> **Gabarito:** Alternativa ({gab}). {resolucao}\n")

    # Seção 3: Difíceis
    linhas.append("## Nível Difícil (Questões 41 a 60)\n")
    for i, (enunciado, alts, gab, etapa1, etapa2) in enumerate(dificeis, start=41):
        linhas.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EF07CI08 | dificuldade: dificil | objeto: Impactos ambientais, dinâmica de populações e conservação da biodiversidade -->")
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
    linhas.append("- MMA. Ministério do Meio Ambiente. Sistema Nacional de Unidades de Conservação da Natureza (SNUC): Lei nº 9.985/2000. Brasília: MMA, 2011.")
    linhas.append("- ODUM, Eugene P.; BARRETT, Gary W. Fundamentos de Ecologia. 5. ed. São Paulo: Cengage Learning, 2011.")
    linhas.append("- PRIMACK, Richard B.; RODRIGUES, Efraim. Biologia da Conservação. Londrina: Planta, 2001.")
    linhas.append("- RICKLEFS, Robert E. A Economia da Natureza. 7. ed. Rio de Janeiro: Guanabara Koogan, 2016.\n")

    conteudo_final = "\n".join(linhas)

    with open("temp_draft.md", "w", encoding="utf-8") as f:
        f.write(conteudo_final)

    print(f"Rascunho salvo em temp_draft.md. Total de questões escritas: {len(basicas) + len(intermediarias) + len(dificeis)}")

    destino = "content/fundamental-2/7-ano/ciencias/cap-07-impactos-ambientais-conservacao/ebooks/ef07ci08-exercicios.md"
    cmd = ["python", "validador_educamob.py", "temp_draft.md", destino]
    print(f"Executando validador: {' '.join(cmd)}")
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    print("OUTPUT DO VALIDADOR:")
    print(res.stdout)
    if res.stderr:
        print("ERRO:")
        print(res.stderr)
    print("Exit code:", res.returncode)

if __name__ == "__main__":
    gerar_exercicios_cap07()

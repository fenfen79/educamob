import re
import collections
import subprocess
import os

basic_list = [
    # Q01 (A)
    (
        "No século XVI, os colonizadores portugueses mantiveram-se restritos ao litoral atlântico da América. O cronista e frei franciscano Vicente do Salvador (1627) registrou essa postura inicial através de qual metáfora célebre?",
        [
            "Afirmou que os portugueses se comportavam como caranguejos, arranhando apenas a orla marítima sem penetrar o sertão.",
            "Comparou os colonizadores a águias reais que dominavam o interior continental a partir do alto dos picos andinos.",
            "Descreveu os povoadores como formigas operárias que escavavam minas subterrâneas em todo o planalto central.",
            "Declarou que os navegantes eram baleias errantes que se recusavam a construir qualquer habitação permanente em terra firme.",
            "Classificou as feitorias lusitanas como fortalezas impenetráveis construídas sobre cordilheiras vulcânicas isoladas."
        ],
        "A",
        "Frei Vicente do Salvador utilizou a clássica metáfora dos caranguejos para retratar a relutância inicial da colonização portuguesa em adentrar o sertão no século XVI, concentrando-se nos canaviais do litoral de massapê."
    ),
    # Q02 (B)
    (
        "A União Ibérica (1580-1640), caracterizada pela unificação das monarquias portuguesa e espanhola sob o reinado de Filipe II e seus sucessores, causou qual impacto decisivo na expansão territorial colonial?",
        [
            "Provocou a construção de um muro fortificado ao longo de todo o meridiano de Tordesilhas para barrar viajantes.",
            "Tornou a linha de Tordesilhas praticamente ineficaz como barreira divisória, viabilizando o avanço de expedições para oeste.",
            "Determinou a devolução imediata do litoral brasileiro ao Reino da França sob a liderança dos huguenotes.",
            "Impediu que colonos portugueses saíssem de suas capitanias de origem sob pena de confisco de todos os seus bens.",
            "Extinguiu os portos coloniais do Nordeste para centralizar todo o comércio marítimo no estreito de Magalhães."
        ],
        "B",
        "Sob o mesmo cetro real hispânico durante a União Ibérica, as divisões de Tordesilhas perderam o sentido prático de fronteira internacional hostil, permitindo que exploradores luso-brasileiros avançassem rumo ao poente sem resistência diplomática."
    ),
    # Q03 (C)
    (
        "A vila de São Paulo de Piratininga, ponto de partida das bandeiras seiscentistas, apresentava particularidades econômicas marcantes no contexto colonial luso. Dentre elas, cabe destacar:",
        [
            "A grande prosperidade financeira oriunda dos mais modernos engenhos de açúcar movidos a vapor de toda a América do Sul.",
            "O monopólio absoluto da exportação de tecidos finos de seda e especiarias asiáticas diretamente para os mercados europeus.",
            "A posição periférica e a pobreza material relativa, com lavouras de subsistência e uso predominante da mão de obra indígena.",
            "A subordinação comercial direta aos grandes banqueiros de Amsterdã que financiavam a mineração diamantífera no litoral.",
            "A presença de uma aristocracia cortesã que proibia qualquer contato social ou linguístico com as populações autóctones."
        ],
        "C",
        "Isolada pela Serra do Mar e sem solos férteis para a cana-de-açúcar de exportação, a sociedade vicentina e paulista organizou-se em bases modestas e periféricas, recorrendo amplamente ao trabalho compulsório indígena e à lavoura de subsistência."
    ),
    # Q04 (D)
    (
        "As bandeiras organizadas no planalto paulista durante o século XVII classificavam-se em modalidades distintas de acordo com seus objetivos. A modalidade voltada à captura e escravização de nativos chamava-se:",
        [
            "Bandeira de mineração fluvial.",
            "Bandeira de comércio tropeiro.",
            "Bandeira de exploração científica.",
            "Bandeira de apresamento.",
            "Bandeira de navegação de cabotagem."
        ],
        "D",
        "As bandeiras de apresamento (ou préação de indígenas) tinham como finalidade central capturar indígenas para vendê-los como mão de obra escravizada aos lavradores paulistas e canaviais do Rio de Janeiro."
    ),
    # Q05 (E)
    (
        "Qual era o principal alvo das grandes bandeiras de apresamento paulistas chefiadas por nomes como Antônio Raposo Tavares na primeira metade do século XVII?",
        [
            "As feitorias holandesas fortificadas na foz do Rio Amazonas.",
            "Os portos ingleses que controlavam o tráfico de escravizados no Oceano Índico.",
            "As fazendas de café mecanizadas na província do Rio Grande do Sul.",
            "As aldeias litorâneas dos potiguares que vendiam pau-brasil aos franceses.",
            "As missões jesuíticas espanholas do Guairá, Tape e Itatim, onde milhares de guaranis viviam aldeados."
        ],
        "E",
        "As reduções jesuíticas espanholas reuniam milhares de indígenas guaranis pacificados e habituados ao trabalho agrícola regular, tornando-se alvos prioritários e vulneráveis para as violentas incursões de apresamento paulistas."
    ),
    # Q06 (A)
    (
        "A descoberta das primeiras jazidas expressivas de ouro de aluvião no interior colonial, no final do século XVII (1693-1698), decorreu de qual modalidade de expedição sertaneja?",
        [
            "Das bandeiras de prospecção mineral, incentivadas pela Coroa portuguesa com ofertas de honrarias e isenções tributárias.",
            "Dos regimentos marítimos enviados pela armada inglesa para mapear reservas de carvão mineral no litoral norte.",
            "Das expedições holandesas que buscavam monopolizar o salitre na bacia do Rio da Prata.",
            "Dos destacamentos de cavalaria espanhola que patrulhavam a Cordilheira dos Andes em busca de diamantes.",
            "Dos comboios de freiras carmelitas que construíam conventos fortificados na floresta amazônica."
        ],
        "A",
        "Diante da crise açucareira decorrente da concorrência antilhana, Lisboa estimulou as bandeiras de prospecção mineral, resultando na descoberta dos veios auríferos de Minas Gerais por paulistas como Borba Gato e Rodrigues Arzão."
    ),
    # Q07 (B)
    (
        "A modalidade de bandeira em que capitães paulistas experientes eram contratados por governadores ou senhores de engenho para aniquilar revoltas indígenas e destruir refúgios de escravizados rebeldes denominava-se:",
        [
            "Monção fluvial mercantil.",
            "Sertanismo de contrato.",
            "Redução catequética militar.",
            "Inconfidência regional armada.",
            "Capitania de guarda-costas."
        ],
        "B",
        "O sertanismo de contrato consistia no emprego de bandeirantes como mercenários militares para subjugar etnias indígenas hostis (como na Guerra dos Bárbaros) ou erradicar comunidades quilombolas."
    ),
    # Q08 (C)
    (
        "O mais emblemático episódio do sertanismo de contrato no Brasil colonial ocorreu em 1694-1695, envolvendo o bandeirante Domingos Jorge Velho. Esse evento consistiu em:",
        [
            "Na fundação da primeira fábrica de ferro e aço no interior da capitania de Goiás.",
            "Na expulsão dos piratas franceses da Baía de Guanabara durante a fundação do Rio de Janeiro.",
            "No cerco militar e na destruição do Quilombo dos Palmares, na capitania de Pernambuco, com a morte de Zumbi.",
            "Na assinatura de um armistício definitivo com os invasores holandeses na cidade de Olinda.",
            "No estabelecimento da primeira linha telegráfica ligando Salvador a Buenos Aires."
        ],
        "C",
        "Contratado pelas elites senhoriais pernambucanas, Domingos Jorge Velho comandou o assalto à cerca dos Macacos, destruindo o núcleo central do Quilombo dos Palmares e culminando na execução de Zumbi dos Palmares."
    ),
    # Q09 (D)
    (
        "A Carta Régia de 1701, promulgada pela Coroa portuguesa, exerceu papel estruturante na ocupação do interior nordestino ao estabelecer que:",
        [
            "Todas as cabeças de gado deveriam ser doadas à Igreja Católica para a catequese dos povos indígenas.",
            "A atividade pastoril estava proibida em todo o território colonial para incentivar a mineração no litoral.",
            "Os vaqueiros deveriam pagar impostos em moedas de ouro diretamente ao governo espanhol de Madri.",
            "A criação de gado vacum ficava proibida a menos de dez léguas da costa, empurrando a pecuária para o sertão.",
            "O plantio de cana-de-açúcar deveria ser transferido imediatamente para os desertos do altiplano andino."
        ],
        "D",
        "Para reservar os solos férteis da Zona da Mata exclusivamente para a cana-de-açúcar e evitar danos aos canaviais causados pelo gado solto, a Carta Régia de 1701 deslocou os rebanhos para o semiárido sertanejo."
    ),
    # Q10 (E)
    (
        "O Rio São Francisco desempenhou papel tão marcante na interiorização da pecuária e na integração entre o Nordeste açucareiro e a região das minas que recebeu o consagrado título histórico de:",
        [
            "Rio da Prata do Norte.",
            "Caminho das Índias Ocidentais.",
            "Trilha do pau-brasil.",
            "Canal dos Diamantes Reais.",
            "Rio dos Currais."
        ],
        "E",
        "A expressão Rio dos Currais consagrou-se pela densa sucessão de fazendas pastoris e currais de madeira erguidos em suas margens, que serviram de rota vital para homens e rebanhos sertão adentro."
    ),
    # Q11 (A)
    (
        "Na formulação clássica do historiador Capistrano de Abreu em 'Capítulos de História Colonial', a sociedade pastoril que se desenvolveu no interior nordestino recebeu qual denominação consagradora?",
        [
            "Civilização do Couro, devido ao uso generalizado dessa matéria-prima em vestimentas, móveis, cercas e utensílios cotidianos.",
            "República do Algodão, pela produção mecanizada de tecidos finos para as cortes reais europeias.",
            "Império do Açúcar Mascavo, pela proliferação de usinas térmicas modernas nas montanhas áridas.",
            "Confederação dos Diamantes, pela substituição completa da moeda metálica por pedras brutas.",
            "Sociedade do Cacau Silvestre, pelo comércio naval das bagas ao longo do Rio Parnaíba."
        ],
        "A",
        "Capistrano de Abreu cunhou o conceito de Civilização do Couro para salientar como a cultura e a vida material sertaneja giravam em torno desse recurso, desde gibões de proteção até portas e vasilhames rústicos."
    ),
    # Q12 (B)
    (
        "No extremo sul colonial, a proliferação espontânea de rebanhos de gado solto e bravio nas planícies dos Pampas decorreu principalmente de qual evento histórico?",
        [
            "Da introdução de vacas leiteiras transportadas pelas primeiras caravelas de Cristóvão Colombo no mar do Caribe.",
            "Do abandono e dispersão do gado pertencente às antigas reduções jesuíticas destruídas pelos ataques bandeirantes.",
            "De um decreto real francês que ordenou o despejo de animais de carga na Ilha de Santa Catarina.",
            "Da importação maciça de búfalos asiáticos pelos governadores gerais instalados em Salvador.",
            "De acordos mercantis entre fazendeiros de café paulistas e tribos nômades da Patagônia chilena."
        ],
        "B",
        "O gado alçado (ou chimarrão) multiplicou-se nas pastagens naturais dos Pampas após o desmantelamento das missões jesuíticas do Guairá e Tape, tornando-se fonte de couro e sebo para caçadores e tropeiros."
    ),
    # Q13 (C)
    (
        "As tropas de mulas e muares organizadas nos campos do sul durante o século XVIII tinham como destino econômico prioritário:",
        [
            "O embarque imediato nos navios negreiros que partiam em direção à África Ocidental.",
            "O fornecimento exclusivo de alimentos frescos para as tripulações pesqueiras da Groenlândia.",
            "O abastecimento da zona mineradora de Minas Gerais e o comércio nas feiras paulistas de Sorocaba.",
            "A tração mecânica de carruagens aristocráticas nas capitais imperiais de Londres e Paris.",
            "A fundação de povoados de extração de seringa nas nascentes do Rio Solimões."
        ],
        "C",
        "A economia do ouro em Minas Gerais exigia milhares de animais de carga para transportar mantimentos por terrenos íngremes, articulando a pecuária sulina às feiras de Sorocaba e às jazidas centrais."
    ),
    # Q14 (D)
    (
        "Na Amazônia colonial, a base material da ocupação territorial luso-brasileira sustentou-se na coleta e no comércio das chamadas drogas do sertão. Entre esses produtos extrativos florestais, figuravam:",
        [
            "A cana-de-açúcar irrigada, o trigo candial e a beterraba açucareira.",
            "A cevada cervejeira, a uva vinífera e o azeite de oliva de exportação.",
            "O café arábica torrado, o fumo em corda da Bahia e o algodão do Maranhão.",
            "O cacau bravio, a canela da terra, a castanha-do-pará, o urucum e a baunilha silvestre.",
            "O carvalho nobre, a hulha betuminosa e o minério de ferro refinado."
        ],
        "D",
        "As drogas do sertão englobavam especiarias e plantas medicinais nativas da floresta amazônica (cacau silvestre, castanhas, urucum, cravo do maranhão, salsaparrilha) de alto valor comercial no mercado europeu."
    ),
    # Q15 (E)
    (
        "A fundação da cidade de Belém do Pará, em 1616, com a construção do Forte do Presépio, atendeu primordialmente a qual imperativo geopolítico da Coroa luso-espanhola?",
        [
            "Criar uma base avançada para a mineração de carvão mineral nas estepes patagônicas.",
            "Receber os náufragos das armadas que cruzavam o canal do Panamá em direção à Califórnia.",
            "Instalar a corte real portuguesa refugiada das guerras religiosas da Europa Central.",
            "Controlar a circulação de trens a vapor ao longo da ferrovia Madeira-Mamoré.",
            "Garantir a soberania militar na foz do Rio Amazonas e conter incursões de ingleses, franceses e holandeses."
        ],
        "E",
        "O Forte do Presépio em Belém foi erguido estrategicamente na foz amazônica para fechar o acesso do grande rio a corsários e comerciantes estrangeiros que cobiçavam madeiras de lei e drogas do sertão."
    ),
    # Q16 (A)
    (
        "A fundação da Colônia do Sacramento pelos portugueses em 1680, na margem esquerda do estuário do Rio da Prata, gerou atritos diplomáticos imediatos com a Espanha porque:",
        [
            "Situava-se em área reivindicada pelos hispânicos e funcionava como polo de contrabando de prata de Potosí de frente a Buenos Aires.",
            "Destruiu a totalidade das plantações de café que abasteciam o vice-reino do Peru.",
            "Impedia o tráfego dos navios negreiros britânicos que viajavam com exclusividade rumo ao porto de Santos.",
            "Exigia o pagamento de pedágio em moedas espanholas para todas as canoas indígenas da foz do Amazonas.",
            "Funcionava como base de apoio militar para a armada do Império Otomano no Atlântico Sul."
        ],
        "A",
        "A Colônia do Sacramento foi erguida na fronteira meridional disputada, servindo como base lusa de comércio clandestino e contrabando com Buenos Aires para drenar a prata espanhola originária de Potosí."
    ),
    # Q17 (B)
    (
        "O Tratado de Madri, assinado em 1750 entre as Coroas de Portugal e Espanha, representou um marco nas fronteiras sul-americanas ao substituir a linha de Tordesilhas pelo princípio do:",
        [
            "Mare Clausum, que fechava a navegação de todos os rios continentais a embarcações civis.",
            "Uti Possidetis, reconhecendo o direito de soberania a quem mantivesse a posse e ocupação efetiva da terra.",
            "Jus Sanguinis absoluto, que atribuía as terras unicamente aos descendentes diretos de reis godos.",
            "Bula Inter Coetera, que revalidava a doação exclusiva de terras americanas aos aragoneses.",
            "Destino Manifesto, que concedia o direito divino de colonização exclusiva aos comerciantes anglo-saxões."
        ],
        "B",
        "Negociado por Alexandre de Gusmão, o Tratado de Madri consagrou o princípio do Uti Possidetis ('quem de fato possui, de direito deve possuir'), legitimando as fronteiras com base no povoamento e na posse real."
    ),
    # Q18 (C)
    (
        "Na permuta territorial estabelecida pelo Tratado de Madri (1750), Portugal e Espanha concordaram em realizar qual troca estratégica de possessões coloniais no extremo sul?",
        [
            "A entrega da capitania de Pernambuco em troca do arquipélago das ilhas Malvinas.",
            "A cessão do porto de Santos aos espanhóis em troca da posse perpétua do estreito de Gibraltar.",
            "A entrega da Colônia do Sacramento à Espanha em troca do território dos Sete Povos das Missões para Portugal.",
            "A anexação de Montevidéu por tropas paulistas em troca da cessão total das minas de Cuiabá.",
            "A permuta de toda a capitania de Minas Gerais pela província hispânica de Santa Fé de Bogotá."
        ],
        "C",
        "O acordo de 1750 formalizou a troca da vulnerável e isolada Colônia do Sacramento (repassada à Espanha) pela rica região dos Sete Povos das Missões no atual Rio Grande do Sul (entregue a Portugal)."
    ),
    # Q19 (D)
    (
        "As Guerras Guaraníticas (1753-1756) eclodiram no sul do continente em decorrência direta de qual cláusula prática do Tratado de Madri?",
        [
            "Da exigência de que todos os rebanhos de gado fossem sacrificados para evitar a peste bovina.",
            "Da obrigação de que os colonos portugueses se convertessem compulsoriamente ao protestantismo luterano.",
            "Da conversão das reduções jesuíticas em entrepostos alfandegários administrados pela Companhia das Índias Orientais.",
            "Da ordem de expulsão compulsória de cerca de trinta mil indígenas guaranis aldeados em suas terras nos Sete Povos.",
            "Da proibição imposta pelo Papa a qualquer prática de agricultura ou artesanato pelos sacerdotes jesuítas."
        ],
        "D",
        "O Tratado de Madri determinava a desocupação imediata dos Sete Povos pelos guaranis e padres, forçando-os a migrar para além do Rio Uruguai, provocando a revolta armada indígena liderada por Sepé Tiaraju."
    ),
    # Q20 (E)
    (
        "O líder indígena mítico que se destacou na resistência das Guerras Guaraníticas contra a aplicação do Tratado de Madri, autor da célebre exclamação 'Esta terra tem dono!', foi:",
        [
            "Tupac Amaru II.",
            "Cunhambebe.",
            "Tibiriçá.",
            "Arariboia.",
            "Sepé Tiaraju."
        ],
        "E",
        "Sepé Tiaraju, alferes e chefe guarani das missões de São Miguel, liderou a resistência armada contra os exércitos coligados de Portugal e Espanha, tornando-se símbolo da luta indígena pela posse de suas terras."
    )
]

inter_list = [
    # Q21 (A)
    (
        "A análise historiográfica contemporânea sobre a sociedade paulista colonial desconstrói a imagem idílica dos bandeirantes como pioneiros abnegados. O historiador John Manuel Monteiro, em 'Negros da Terra', demonstra que a base da expansão vicentina esteve alicerçada:",
        [
            "Na sistemática e violenta escravização de populações indígenas, submetidas a cativeiro doméstico e agrário no planalto.",
            "Na introdução de técnicas de cooperação pacífica e tratados bilaterais de amizade perpétua com todas as etnias nativas.",
            "Na importação maciça e prioritária de mão de obra assalariada proveniente dos países baixos e da Escandinávia.",
            "No respeito incondicional às bulas papais que proibiam qualquer trabalho compulsório para povos convertidos ao batismo.",
            "Na substituição integral da agricultura pelo cultivo industrial de cana-de-açúcar voltada para o mercado de Gênova."
        ],
        "A",
        "Em 'Negros da Terra', John Manuel Monteiro evidencia que os bandeirantes paulistas construíram sua economia com base no cativeiro indígena forçado ('os negros da terra'), mediante violência impiedosa contra as comunidades locais."
    ),
    # Q22 (B)
    (
        "Em sua obra fundamental 'Caminhos e Fronteiras' (1957), Sérgio Buarque de Holanda argumenta que o sucesso das expedições paulistas rumo aos sertões inóspitos dependeu fundamentalmente de um processo de:",
        [
            "Mecanização precoce do transporte terrestre por meio de trações a vapor importadas de ferrovias inglesas.",
            "Indigenização cultural dos colonos, que adotaram calçados leves, redes de dormir, alimentos nativos e a língua tupi.",
            "Isolamento biológico absoluto dos expedicionários em relação aos conhecimentos botânicos das comunidades autóctones.",
            "Aplicação rígida de manuais táticos de cavalaria pesada desenvolvidos pelas academias militares prussianas.",
            "Recusa deliberada em navegar rios interiores para preservar trajes de gala tecidos com lãs ibéricas."
        ],
        "B",
        "Sérgio Buarque de Holanda demonstrou que os bandeirantes só sobreviveram e venceram as matas ao assimilar técnicas indígenas: caminhar descalço, dormir em redes de tucum, comer farinha de mandioca e falar a língua geral."
    ),
    # Q23 (C)
    (
        "A difusão da Língua Geral Paulista (Nheengatu de raiz tupi) no planalto de Piratininga e nas rotas de sertanismo dos séculos XVII e XVIII revela que:",
        [
            "A Coroa espanhola impôs o castelhano arcaico como língua oficial de todas as famílias vicentinas desde 1554.",
            "Os jesuítas expulsaram os colonos brancos das cidades para criar uma república teocrática isolada do império.",
            "A sociedade paulista era profundamente mestiça e articulada a partir de laços familiares e práticas culturais indígenas.",
            "Os colonos recusavam qualquer tipo de comunicação verbal com seus agregados e escravizados domésticos.",
            "O latim eclesiástico romano permaneceu como o único idioma falado nos lares e nas trilhas de bandeiras."
        ],
        "C",
        "A predominância da Língua Geral Paulista atesta o caráter mestiço da sociedade bandeirante, na qual o contato íntimo e a ascendência materna indígena estruturavam o cotidiano familiar e a sobrevivência nas expedições."
    ),
    # Q24 (D)
    (
        "Ao atacar as missões jesuíticas espanholas do Guairá e Tape, os bandeirantes paulistas sabiam que os indígenas guaranis aldeados constituíam alvos de grande conveniência comercial porque:",
        [
            "Já possuíam imunidade biológica completa contra todas as epidemias tropicais e dominavam o fabrico de pólvora seca.",
            "Eram guerreiros montados de cavalaria que portavam armaduras de placas de aço fundidas na cidade de Toledo.",
            "Viviam isolados nas cordilheiras e recusavam qualquer aproximação pacífica com missionários europeus.",
            "Já estavam habituados ao trabalho sedentário regular, aos ofícios mecânicos e à disciplina comunitária nas lavouras.",
            "Contavam com a proteção militar expressa de frotas de guerra da marinha britânica ancoradas no Rio Paraná."
        ],
        "D",
        "Os indígenas das reduções jesuíticas já haviam sido disciplinados para a rotina agrícola e artesanal coletiva, o que facilitava sua integração forçada como trabalhadores servis nas fazendas dos compradores paulistas."
    ),
    # Q25 (E)
    (
        "As Monções, expedições fluviais regulares que partiam de Porto Feliz ao longo do Rio Tietê rumo às minas de Cuiabá no século XVIII, enfrentavam desafios singulares como:",
        [
            "O tráfego constante de navios cargueiros a vapor franceses que bloqueavam os canais de passagem.",
            "As nevascas intensas que congelavam os rios paulistas durante mais de dez meses consecutivos ao ano.",
            "Os ataques aéreos coordenados pelas esquadras reais espanholas com canhões de longo alcance.",
            "A inexistência completa de peixes ou fontes de água potável em todas as bacias do Centro-Oeste colonial.",
            "O transbordo forçado de cargas e canoas por terra firme em trechos acidentados com cachoeiras, quedas e corredeiras."
        ],
        "E",
        "As Monções enfrentavam as perigosas 'itoupavas' (cachoeiras e corredeiras), onde homens e canoas pesadas precisavam ser arrastados pela margem florestal em varadouros exaustivos até o próximo trecho navegável."
    ),
    # Q26 (A)
    (
        "No clássico estudo 'Formação do Brasil Contemporâneo' (1942), Caio Prado Júnior caracteriza a pecuária extensiva sertaneja como uma atividade com função estruturante porque:",
        [
            "Atuou como força articuladora interna, interligando regiões dispersas e subsidiando as atividades agroexportadoras e mineradoras.",
            "Gerou um volume de tributos em ouro líquido superior a todas as receitas fiscais do império luso reunidas.",
            "Baseou-se na contratação de trabalhadores fabris britânicos remunerados com altas tarifas salariais em libras.",
            "Incentivou a reforma agrária radical com o loteamento gratuito de todas as sesmarias para as famílias vaqueiras.",
            "Impediu qualquer tipo de contato comercial entre os portos costeiros e os povoados fundados no interior."
        ],
        "A",
        "Caio Prado Júnior sublinhou que a pecuária rompeu o isolamento do 'arquipélago' econômico colonial, funcionando como setor subsidiário voltado para dentro que abastecia os polos exportadores com alimentos e tração."
    ),
    # Q27 (B)
    (
        "O regime de trabalho dominante nas fazendas de gado do sertão nordestino apresentava contrastes notáveis com os engenhos açucareiros do litoral. Essa distinção decorria de:",
        [
            "Empregar exclusivamente nobres de sangue real transferidos de Lisboa para manejar laços de couro cru.",
            "Utilizar menor densidade de mão de obra, com presença expressiva de vaqueiros livres ou mestiços pagos pelo sistema de quarta.",
            "Submeter dezenas de milhares de operários a turnos fabris ininterruptos de vinte horas diárias sob vigilância fabril.",
            "Proibir terminantemente a participação de homens de origem indígena ou mestiça nas atividades de montaria.",
            "Garantir remuneração integral em barras de prata com direitos previdenciários reconhecidos pelos tribunais régios."
        ],
        "B",
        "Diferente da grande concentração de escravizados no litoral, a pecuária extensiva demandava poucos vaqueiros (livres, mamelucos e escravizados de confiança), incentivados pelo regime da 'quarta' (receber um quarto das crias geradas)."
    ),
    # Q28 (C)
    (
        "A Estrada Real do Viamão, aberta a partir da década de 1730 conectando as pastagens do Rio Grande do Sul a Sorocaba e a Minas Gerais, provocou qual desdobramento socioeconômico maior?",
        [
            "A imediata desindustrialização do setor téxtil sediado na cidade de São Paulo de Piratininga.",
            "O abandono total de todas as rotas marítimas que interligavam os portos de Santos e do Rio de Janeiro.",
            "A conformação da cultura do tropeirismo, articulando núcleos urbanos sulinos ao polo minerador consumidor.",
            "A privatização dos rios sulistas por parte de armadores holandeses especializados no comércio do charque.",
            "O despovoamento das estâncias gaúchas que perderam todo o seu rebanho bovino para os portos de Montevidéu."
        ],
        "C",
        "O Caminho das Tropas ou Estrada do Viamão viabilizou a integração comercial do Sul com o Sudeste, impulsionando a figura do tropeiro, o surgimento de feiras mercantis e o crescimento de vilas ao longo dos pontos de pouso."
    ),
    # Q29 (D)
    (
        "Na Amazônia dos séculos XVII e XVIII, a atuação das ordens religiosas missionárias (especialmente os jesuítas) gerou conflitos violentos e frequentes com os colonos leigos portugueses devido a:",
        [
            "Divergências doutrinárias insanáveis sobre a legitimidade da navegação a vapor no leito do Rio Solimões.",
            "Disputas pela compra de jazidas de diamantes industriais descobertas nas serras da fronteira com a Bolívia.",
            "Recusa dos sacerdotes católicos em permitir a instalação de fábricas de sabão no porto de Belém.",
            "Disputas pelo controle e exploração da mão de obra indígena, cobiçada pelos colonos para serviços agrícolas particulares.",
            "Tentativas dos missionários de entregar o controle militar de Belém aos embaixadores da marinha holandesa."
        ],
        "D",
        "Enquanto os missionários mantinham os indígenas aldeados sob sua tutela moral para coleta das drogas do sertão, os colonos leigos pressionavam pela escravização direta dos nativos para suas lavouras particulares."
    ),
    # Q30 (E)
    (
        "O diplomata Alexandre de Gusmão, mentor do Tratado de Madri (1750), fundamentou a estratégia de negociação portuguesa perante a corte hispânica combinando o Uti Possidetis com qual outro critério inovador?",
        [
            "O respeito irrestrito a linhas retas astronômicas calculadas a partir do meridiano de Greenwich em Londres.",
            "A consulta plebiscitária obrigatória a todos os chefes indígenas das nações tapuias e tupiniquins.",
            "A distribuição de cartas de navegação elaboradas exclusivamente pela marinha russa do mar Báltico.",
            "A divisão geométrica do território em quadrados simétricos independentemente da geografia continental.",
            "O estabelecimento de divisas assentadas em limites naturais bem definidos, como bacias fluviais e cadeias de montanhas."
        ],
        "E",
        "Gusmão defendeu a demarcação das fronteiras por meio de limites físicos naturais (cursos de rios e relevos montanhosos), conferindo estabilidade geopolítica duradoura aos acordos e sepultando divisões astronômicas artificiais."
    ),
    # Q31 (A)
    (
        "Ao renunciar à Colônia do Sacramento pelo Tratado de Madri, a diplomacia de Alexandre de Gusmão baseou-se em qual avaliação geopolítica pragmática para a monarquia lusa?",
        [
            "Reconheceu que o enclave no Prata era militarmente insustentável a longo prazo e compensou sua cessão com ganhos territoriais continentais gigantescos.",
            "Acreditava que o solo do Rio da Prata continha minerais tóxicos que exterminariam as populações que bebessem de suas águas doces.",
            "Pretendia transferir toda a população de Sacramento para as colônias portuguesas da Índia e de Macau no mesmo ano civil.",
            "Negociava em segredo com piratas corsários franceses que haviam prometido comprar a praça fortificada por moedas inglesas.",
            "Cedeu a praça com o objetivo exclusivo de agradar ao Papa para que este autorizasse a canonização de colonizadores vicentinos."
        ],
        "A",
        "Sacramento era um enclave cercado e de altíssimo custo de defesa marítima; Gusmão utilizou sua devolução como trunfo diplomático supremo para legitimar a posse portuguesa sobre a Amazônia, Goiás, Mato Grosso e Minas Gerais."
    ),
    # Q32 (B)
    (
        "A Batalha de Caiboaté (1756), marco final das Guerras Guaraníticas, resultou no massacre de centenas de guerreiros indígenas. As causas determinantes da derrota guarani perante as forças hispano-lusas envolveram:",
        [
            "A absoluta escassez de cavalos e pastagens nas campinas dos Pampas durante o século XVIII.",
            "A superioridade tática e o armamento bélico moderno (artilharia de fogo e fuzilaria) dos exércitos reais coligados.",
            "A deserção voluntária de Sepé Tiaraju que abandonou suas tropas na véspera do confronto para viver em Madri.",
            "A intervenção direta de submarinos franceses que atacaram as posições de retaguarda dos soldados indígenas.",
            "O apoio maciço fornecido pela nobreza espanhola aos rebeldes nativos contra as decisões de seus próprios generais."
        ],
        "B",
        "A desproporção armamentista entre a infantaria indígena — munida de lanças, arcos e táticas de emboscada — e a artilharia pesada, cavalaria e fuzis das tropas conjuntas de Espanha e Portugal selou a tragédia de Caiboaté."
    ),
    # Q33 (C)
    (
        "No poema épico 'O Uraguai' (1769), de Basílio da Gama, a guerra contra as missões jesuíticas e a resistência indígena são representadas sob a ótica ideológica do:",
        [
            "Socialismo utópico, defendendo a entrega coletiva de todas as terras e gados aos sindicatos fabris do Rio da Prata.",
            "Catolicismo ultramontano, glorificando a Companhia de Jesus como autoridade divina superior a qualquer monarca laico.",
            "Iluminismo pombalino, que criticava a influência teocrática jesuítica enquanto humanizava e heroificava os guerreiros indígenas.",
            "Barroco seiscentista, lamentando o desaparecimento da dinastia de Avis na batalha de Alcácer-Quibir.",
            "Romantismo nacionalista que propunha a separação imediata do Rio Grande do Sul do restante do império colonial."
        ],
        "C",
        "Basílio da Gama, alinhado ao projeto regalista do Marquês de Pombal, censurou duramente o domínio clerical dos padres jesuítas sobre as reduções, ao passo que conferiu dignidade trágica aos indígenas Sepé Tiaraju e Lindóia."
    ),
    # Q34 (D)
    (
        "A historiografia paulista das primeiras décadas do século XX (associada a autores do Instituto Histórico e Geográfico de São Paulo) construiu uma memória glorificadora dos bandeirantes com qual propósito político contemporâneo?",
        [
            "Promover a integração da colônia aos países da Comunidade Britânica de Nações.",
            "Reivindicar a restauração do sistema feudal de capitanias hereditárias sob comando espanhol.",
            "Exaltar a aliança militar entre os fazendeiros de gado do Nordeste e os seringueiros do Acre.",
            "Legitimar a liderança política e econômica das oligarquias cafeeiras paulistas na jovem República Velha.",
            "Impor o desarmamento geral da população urbana em favor de brigadas policiais monárquicas."
        ],
        "D",
        "A mitificação dos bandeirantes como heróis civilizadores audazes serviu de instrumento ideológico para legitimar a autoproclamada 'vocação de liderança' das elites cafeeiras paulistas durante a Primeira República."
    ),
    # Q35 (E)
    (
        "A fortificação de pontos estratégicos na Amazônia, como o Forte de São José de Macapá e o Forte de São Gabriel da Cachoeira, atesta que a ocupação territorial portuguesa na região apoiou-se no tripé composto por:",
        [
            "Plantio de cana litorânea, imigração italiana assalariada e concessões de ferrovias privadas.",
            "Trabalho escravo africano concentrado, extração de ouro de mina profunda e criação de bicho-da-seda.",
            "Construção de indústrias téxteis, exportação de trigo em grande escala e mineração de carvão mineral.",
            "Pesca de baleias no Atlântico Norte, pecuária extensiva de lhamas e cultivo intensivo de oliveiras.",
            "Extrativismo vegetal florestal, missões religiosas catequéticas e defesa militar armada de rios e fronteiras."
        ],
        "E",
        "A soberania sobre o colossal vale amazônico articulou a exploração das drogas da floresta, a fixação de aldeamentos confessionais com mão de obra indígena e o controle de canais fluviais por praças-fortes militares."
    ),
    # Q36 (A)
    (
        "Dentre os efeitos de longo prazo da corrida do ouro estimulada pelas bandeiras paulistas de prospecção mineral no século XVIII, inclui-se:",
        [
            "O deslocamento do eixo demográfico, econômico e político colonial do Nordeste açucareiro para a região Centro-Sul.",
            "O imediato fechamento de todos os portos marítimos do litoral sudeste ao comércio metropolitano de Lisboa.",
            "A extinção do tráfico transatlântico de escravizados africanos em benefício do trabalho assalariado francês.",
            "A transferência da capital do vice-reino de Salvador diretamente para a cidade de Belém do Grão-Pará.",
            "A unificação política da América do Sul sob o comando supremo dos reis da dinastia dos Habsburgos."
        ],
        "A",
        "A mineração atraiu levas humanas massivas para Minas Gerais, articulou o mercado interno de abastecimento e culminou na transferência da capital colonial de Salvador para o Rio de Janeiro em 1763."
    ),
    # Q37 (B)
    (
        "A formação do território no extremo sul colonial caracterizou-se por instabilidade crônica de limites entre Portugal e Espanha. Essa disputa constante decorria de:",
        [
            "Interesse espanhol em cultivar café arábica nas florestas de araucária de Santa Catarina.",
            "Interesse de ambas as Coroas no controle estratégico da bacia Platina, via de acesso natural ao interior continental.",
            "Falta de navegabilidade de todos os rios da bacia amazônica que desaguavam no Oceano Pacífico.",
            "Presença de minas monumentais de esmeraldas e rubis nas dunas costeiras da cidade de Rio Grande.",
            "Proibição do trânsito de embarcações portuguesas no Oceano Atlântico decretada pelas cortes de Nápoles."
        ],
        "B",
        "O estuário do Rio da Prata e seus afluentes (Paraná, Paraguai e Uruguai) formavam a artéria de comunicação indispensável com o interior sul-americano e as ricas províncias mineradoras hispânicas da Bolívia."
    ),
    # Q38 (C)
    (
        "O sistema de abastecimento que conectava as estâncias do Rio Grande aos centros urbanos das Minas Gerais estruturou-se em torno de feiras periódicas de muares. O principal centro comercial desse circuito situava-se em:",
        [
            "Cuiabá.",
            "Recife.",
            "Sorocaba.",
            "São Luís.",
            "Manaus."
        ],
        "C",
        "A feira de Sorocaba, no interior paulista, consolidou-se como o grande entreposto mercantil onde os tropeiros comercializavam os lotes de mulas e cavalos criados no Sul para suprir a economia mineradora."
    ),
    # Q39 (D)
    (
        "A resistência dos guaranis aldeados durante as Guerras Guaraníticas expressou um conflito profundo entre concepções de terra. Essa oposição manifestou-se na recusa dos indígenas em:",
        [
            "Construir igrejas e monumentos artísticos barrocos dedicados a santos católicos.",
            "Aprender métodos de cultivo agrícola e fabricação de instrumentos artesanais de ferro.",
            "Comercializar erva-mate com as populações luso-brasileiras das vilas vicentinas.",
            "Aceitar que decisões cartográficas de soberanos europeus distantes anulassem seu pertencimento comunitário à terra nativa.",
            "Permitir o sepultamento de seus ancestrais nas cercanias dos povoados onde residiam."
        ],
        "D",
        "Para os guaranis, a terra dos Sete Povos, cultivada por gerações com suas igrejas e povoados construídos, não era mera moeda de troca entre cortes dinásticas, sintetizada no brado histórico de Sepé Tiaraju."
    ),
    # Q40 (E)
    (
        "A superação dos limites de Tordesilhas pela colonização luso-brasileira ao longo dos séculos XVII e XVIII resultou em uma configuração geográfica que:",
        [
            "Manteve o Brasil estritamente confinado ao litoral norte sem qualquer presença nas bacias hidrográficas interiores.",
            "Reduziu a extensão do território português a uma pequena faixa insular nas cercanias de Fernando de Noronha.",
            "Desmembrou a colônia em vinte pequenos países independentes dominados por armadores flamengos e holandeses.",
            "Dividiu o continente sul-americano em duas metades perfeitamente simétricas administradas pelo Vaticano.",
            "Consolidou uma dimensão continental com soberania efetiva sobre as bacias Amazônica, Platina e do São Francisco."
        ],
        "E",
        "Ao articular bandeirismo, pecuária, extrativismo florestal e tratados diplomáticos modernos, o processo de expansão garantiu a soberania territorial que desenhou a moldura geográfica básica do Brasil contemporâneo."
    )
]

diff_list = [
    # Q41 (A)
    (
        "Considere a afirmação historiográfica de Sérgio Buarque de Holanda sobre o bandeirismo paulista:\n\n'O paulista penetrou a terra não porque trouxesse a civilização europeia com suas couraças e arcabuzes pesados, mas porque aprendeu a despir-se da Europa para fazer-se índio nas práticas de sobrevivência no sertão.'\n(HOLANDA, Sérgio Buarque de. Caminhos e Fronteiras. Adaptado).\n\nCom base na análise do autor e nas características socioeconômicas da capitania vicentina, avalie o significado dessa 'indigenização':",
        [
            "Expressa a incorporação de saberes, técnicas materiais e línguas dos povos autóctones (alimentação nativa, caminhada descalça, redes, canoas e a Língua Geral), sem os quais as expedições sertanejas seriam inviáveis no ambiente florestal.",
            "Indica que os colonizadores portugueses abandonaram voluntariamente a religião católica para adorar exclusivamente divindades totêmicas nas cabeceiras dos grandes rios andinos.",
            "Demonstra que as bandeiras eram financiadas com recursos bancários da corte espanhola com o objetivo de criar um Estado indígena independente do domínio régio português.",
            "Comprova que os colonos de São Paulo foram desarmados pelas tribos tupis e obrigados a viver como servos nas aldeias litorâneas do Rio de Janeiro.",
            "Significa que os bandeirantes recusaram terminantemente qualquer prática de captura ou escravização de seres humanos por razões de afinidade moral com os nativos."
        ],
        "A",
        "- **Etapa 1: Análise do texto de apoio e do conceito do autor.** Sérgio Buarque de Holanda destaca que o sucesso geográfico do bandeirante decorreu de sua assimilação cultural pragmática aos modos de vida indígenas, rompendo com as rigidezes e trajes europeus inaptos à selva.\n- **Etapa 2: Contextualização da sociedade paulista.** Isolada da metrópole e sem riquezas açucareiras, a comunidade mameluca do planalto utilizava a farinha de mandioca, a navegação em canoas indígenas monóxilas, o descanso em redes e o Nheengatu para vencer as distâncias continentais.\n- **Etapa 3: Julgamento das alternativas.** A alternativa A reflete precisamente como essa adaptação material foi a condição necessária para a marcha exploratória; as demais falseiam o conteúdo propondo conversões religiosas heréticas, financiamentos espanhóis fantasiosos ou recusa da escravização."
    ),
    # Q42 (B)
    (
        "Leia o excerto sobre o papel da pecuária colonial:\n\n'A cana-de-açúcar fixou o homem no litoral, mas foi o boi que o levou para o sertão. O couro calçou-lhe os pés, vestiu-lhe o corpo, deu-lhe a cama onde dormir e a corda com que amarrar o gado.'\n(ABREU, Capistrano de. Capítulos de História Colonial. Adaptado).\n\nAo comparar a economia açucareira litorânea com a pecuária do sertão nordestino no século XVIII, conclui-se que:",
        [
            "Ambas dependiam de maciços investimentos de capital holandês e empregavam exclusivamente tecnologia fabril movida a carvão mineral.",
            "Enquanto a lavoura de cana estruturou uma sociedade aristocrática, monocultora e escravista na costa, o pastoreio organizou um espaço interiorano de menor densidade demográfica, maior mobilidade e laços de trabalho livre ou mestiço.",
            "A criação bovina no semiárido superou em volume de exportação monetária todo o açúcar transportado para a Europa a partir do porto de Recife.",
            "O cultivo da cana utilizava apenas trabalho livre assalariado remunerado em ouro, ao passo que a pecuária baseava-se em levas de operários trazidos da Alemanha.",
            "A legislação real de 1701 ordenou a destruição de todos os canaviais litorâneos para transformar a Zona da Mata na maior produtora de queijo do império."
        ],
        "B",
        "- **Etapa 1: Confronto dos modelos produtivos.** A economia canavieira costeira exigia vultosos capitais, engenhos, solos de massapê e farta mão de obra escravizada, voltando-se para o mercado externo europeu.\n- **Etapa 2: A peculiaridade da pecuária sertaneja.** O pastoreio extensivo na Caatinga demandava pouco capital, espalhava-se por grandes distâncias ao longo do Rio São Francisco e empregava vaqueiros com graus relativos de autonomia sob o sistema da quarta.\n- **Etapa 3: Exame das alternativas.** A alternativa B sintetiza com perfeição a dualidade estrutural entre litoral canavieiro escravista e sertão pastoril móvel; as outras contêm absurdos econômicos e cronológicos."
    ),
    # Q43 (C)
    (
        "A assinatura do Tratado de Madri (1750) representou uma revolução nas bases do Direito Internacional colonial. O diplomata luso-brasileiro Alexandre de Gusmão utilizou como postulado basilar o princípio do 'Uti Possidetis'. Sobre a fundamentação jurídica desse princípio, é correto afirmar:",
        [
            "Originou-se nas capitulações feudais medievais e estipulava que todas as terras descobertas pertenciam eternamente à ordem militar dos Templários.",
            "Fundamentava-se em cartas astrológicas traçadas por cosmógrafos genoveses que dividiam o globo em zonas místicas de influência celestial.",
            "Inspirava-se no Direito Romano clássico, transferindo a posse legal e a soberania territorial ao Estado que demonstrasse a ocupação efetiva, o povoamento e o trabalho econômico continuado sobre a região.",
            "Determinou que as fronteiras deveriam ser revistas a cada cinco anos mediante eleições diretas com voto secreto das populações escravizadas da América.",
            "Inovou ao estipular que a propriedade da terra caberia unicamente às nações que mantivessem frotas mercantes abastecidas com carvão mineral importado."
        ],
        "C",
        "- **Etapa 1: Definição do Uti Possidetis.** Brocardo latino ('uti possidetis, ita possideatis' — 'assim como possuis, continuarás possuindo'), era tradicionalmente aplicado à posse de bens privados no Direito Civil Romano.\n- **Etapa 2: A inovação diplomática de Alexandre de Gusmão.** Gusmão transmutou a regra privada em norma de Direito Internacional Público entre coroas soberanas, sustentando que os títulos de posse abstratos (como a bula papal de 1493) cediam lugar à presença material real dos colonos.\n- **Etapa 3: Conclusão lógica.** A alternativa C define com precisão a base romanista e a consagração da ocupação de fato; as opções A, B, D e E trazem elementos anacrônicos e fantasiosos."
    ),
    # Q44 (D)
    (
        "Analise a relação entre o extrativismo das drogas do sertão na Amazônia colonial e as tensões sociorreligiosas na região nos séculos XVII e XVIII:\n\n'A floresta oferecia riquezas espontâneas, mas colhê-las exigia homens que soubessem penetrar os igarapés e distinguir as árvores medicinais. Nessa disputa pelos braços da terra, missionários e colonos travaram um duelo permanente.'\n(MONTEIRO, John Manuel. Negros da Terra. Adaptado).\n\nEsse cenário de confronto caracterizou-se por:",
        [
            "Tentativas sistemáticas dos colonos leigos de expulsar todas as ordens religiosas católicas para instaurar o calvinismo suíço na foz do Rio Tapajós.",
            "Aliança militar incondicional entre padres jesuítas e comerciantes portugueses para escravizar e comercializar africanos nos canaviais de Manaus.",
            "Acordos amigáveis promovidos pelos bispos de Lisboa que distribuíam cotas iguais de lucro das especiarias para todos os chefes tribais.",
            "Choque contínuo entre colonos leigos (que pretendiam escravizar os indígenas para uso agrícola particular) e ordens religiosas (que mantinham os nativos tutelados em aldeamentos para a coleta florestal).",
            "Destruição de todos os postos de fiscalização da Coroa portuguesa por ordens diretas do governador da Capitania de São Vicente."
        ],
        "D",
        "- **Etapa 1: Identificação das forças sociais na Amazônia.** A economia das drogas do sertão não dependia de africanos escravizados, mas do conhecimento profundo da flora e dos rios detido pelos indígenas nativos.\n- **Etapa 2: A disputa pela força de trabalho.** Os colonos reclamavam que os jesuítas mantinham o monopólio da mão de obra indígena nos aldeamentos missionários; os religiosos defendiam a tutela moral e a conversão, gerando episódios como a Revolta de Beckman (1684) e expulsões temporárias dos padres.\n- **Etapa 3: Verificação das opções.** A alternativa D retrata com exatidão o conflito estrutural em torno do controle da mão de obra nativa."
    ),
    # Q45 (E)
    (
        "A permuta territorial firmada no Tratado de Madri (1750), que trocou a Colônia do Sacramento pelos Sete Povos das Missões, provocou a eclosão das Guerras Guaraníticas (1753-1756). Sob a perspectiva da agência histórica dos povos indígenas, essa resistência armada demonstrou:",
        [
            "A total passividade dos guaranis aldeados, que aceitaram voluntariamente a deportação forçada para além das margens do Rio Uruguai.",
            "A adesão irrestrita dos guerreiros indígenas às ordens dos generais espanhóis com vistas a anexar o litoral de Santa Catarina ao vice-reino de Lima.",
            "A inexistência de qualquer identidade territorial ou cultural construída ao longo de mais de um século de vivência comunitária nas reduções.",
            "O alinhamento subserviente dos chefes de aldeia às diretrizes mercantilistas traçadas pelo Marquês de Pombal no ministério em Lisboa.",
            "A capacidade dos guaranis de articular uma resistência bélica própria em defesa de seu espaço construído, rechaçando a soberania alienante dos pactos europeus."
        ],
        "E",
        "- **Etapa 1: Análise da agência indígena.** Longe de serem meros peões passivos nas mãos dos sacerdotes jesuítas ou das cortes ibéricas, os guaranis construíram vilas, laços comunitários e lavouras que consideravam suas por direito originário.\n- **Etapa 2: A liderança de Sepé Tiaraju.** A resistência personificada na famosa frase atribuída a Sepé ('Esta terra tem dono!') expressou a recusa armada de trinta mil nativos a serem desarraigados de suas cidades e igrejas de pedra.\n- **Etapa 3: Eliminação de distorções.** A alternativa E reconhece essa agência e resistência coletiva; as demais afirmam passividade, alinhamentos cortesãos irreais ou ausência de identidade comunitária."
    ),
    # Q46 (A)
    (
        "Ao examinar a expansão territorial promovida pelas bandeiras paulistas, o historiador Caio Prado Júnior assinala que a atividade de apresamento indígena esteve intimamente vinculada às flutuações do mercado transatlântico de escravizados. Essa correlação manifestou-se com maior intensidade quando:",
        [
            "As invasões holandesas no Nordeste e em entrepostos africanos (Angola e São Jorge da Mina) encareceram o fluxo de cativos africanos, elevando a procura por mão de obra indígena.",
            "A abolição total da escravidão africana decretada pelas cortes reais de Madri estimulou a concessão de títulos de nobreza aos sertanistas vicentinos.",
            "O descobrimento de petróleo no planalto paulista tornou obsoleta qualquer forma de tração humana ou animal na colônia portuguesa.",
            "As frotas de guerra da França ocuparam as cidades litorâneas do Rio de Janeiro e de Santos para fiscalizar o cumprimento das leis trabalhistas.",
            "A Coroa de Portugal extinguiu os impostos sobre a exportação de ouro e concedeu passagens marítimas gratuitas para trabalhadores assalariados da Itália."
        ],
        "A",
        "- **Etapa 1: A conjuntura geopolítica da primeira metade do século XVII.** Com o domínio holandês sobre Pernambuco (1630) e a posterior conquista batava de Luanda (1641) e feitorias da África Ocidental, o tráfico transatlântico para o Brasil luso sofreu severa interrupção.\n- **Etapa 2: Consequências no mercado colonial.** Sem acesso regular ou barato a escravizados africanos, os senhores de engenho fluminenses e fazendeiros do Sudeste voltaram-se com intensidade para a compra de cativos indígenas fornecidos pelas bandeiras de apresamento paulistas.\n- **Etapa 3: Resposta unívoca.** A alternativa A estabelece o nexo histórico correto; as outras opções recorrem a anacronismos flagrantes (abolição precoce, petróleo, leis trabalhistas)."
    ),
    # Q47 (B)
    (
        "A organização socioespacial da atividade pecuária no semiárido nordestino (a 'Civilização do Couro') gerou impactos duradouros na estrutura fundiária e urbana do interior do Brasil. Dentre esses desdobramentos, é correto destacar:",
        [
            "A fragmentação das sesmarias em minifúndios de policultura geridos por cooperativas agrícolas de trabalhadores rurais sem-terra.",
            "A formação de grandes latifúndios pastoris associados a oligarquias sertanejas e o surgimento de núcleos urbanos a partir dos pontos de pouso e currais ao longo dos rios.",
            "A erradicação imediata das secas periódicas mediante a instalação de diques de concreto e canais de irrigação projetados por engenheiros franceses.",
            "O deslocamento definitivo de todos os portos exportadores do Nordeste para as margens do Rio Parnaíba no Piauí.",
            "O estabelecimento de um sistema fabril mecanizado para fabricação de botas e arreios voltado para a exportação nos mercados da Prússia."
        ],
        "B",
        "- **Etapa 1: A apropriação do solo sertanejo.** A criação extensiva de gado vacum solto exigia áreas descomunais de pastagem na Caatinga para manter rebanhos dispersos, consolidando a doação de gigantescas sesmarias a famílias poderosas (como a Casa da Torre de Garcia d'Ávila).\n- **Etapa 2: A dinâmica urbana sertaneja.** Ao redor das sedes das fazendas, dos cruzamentos de trilhas de vaqueiros e das aguadas do Rio São Francisco, formaram-se pousos permanentes de tropas que deram origem a dezenas de povoados e cidades no interior.\n- **Etapa 3: Avaliação das opções.** A alternativa B reflete fielmente a conformação do latifúndio pastoril e da rede urbana ribeirinha; as demais fantasiam minifúndios cooperativos ou canais de concreto inexistentes no período colonial."
    ),
    # Q48 (C)
    (
        "A presença portuguesa na foz do Rio da Prata, materializada na Colônia do Sacramento (1680), e a subsequente fundação de Montevidéu pelos espanhóis (1726) revelam que a bacia Platina era uma zona nevrálgica de disputa intercolonial. Essa relevância fundamentava-se:",
        [
            "Na possibilidade de cultivar trigo geneticamente modificado em larga escala comercial nas ilhas fluviais do estuário.",
            "Na busca por uma passagem segura para as frotas de submarinos atômicos que patrulhavam as águas polares da Antártica.",
            "No papel da hidrovia do Prata-Paraná-Paraguai como única rota natural de drenagem da prata andina de Potosí e via de acesso militar ao Centro-Sul do continente.",
            "No desejo português de construir uma barreira física contra os avanços de embarcações comerciais pertencentes ao Império Russo no Pacífico.",
            "Na concessão régia de portos francos administrados por guildas de sapateiros artesanais vindos da região de Flandres."
        ],
        "C",
        "- **Etapa 1: A geografia da bacia Platina.** Antes da navegação a vapor e das estradas terrestres modernas, os rios navegáveis constituíam as artérias de transporte por excelência no interior sul-americano.\n- **Etapa 2: O escoamento da riqueza mineral hispânica.** A prata extraída das entranhas de Potosí (Alto Peru) descia em lombo de mulas e carretas até os rios da bacia Platina para ser embarcada; Sacramento permitia que comerciantes britânicos e portugueses contrabandeassem essa prata em troca de escravizados e manufaturas.\n- **Etapa 3: Seleção categórica.** A alternativa C evidencia a relevância estratégica da hidrovia e da prata de Potosí; as demais opções contêm tecnologias modernas ou agentes descontextualizados."
    ),
    # Q49 (D)
    (
        "A política de povoamento e demarcação territorial patrocinada pela Coroa portuguesa na Amazônia durante a era pombalina (segunda metade do século XVIII) promoveu medidas destinadas a consolidar a posse lusa. Entre essas medidas, destaca-se:",
        [
            "A autorização formal para que navegantes holandeses e britânicos abrissem feitorias independentes na margem direita do Rio Negro.",
            "A obrigação imposta a todos os colonos portugueses de abandonarem o uso de embarcações e passarem a circular exclusivamente a pé nas florestas de terra firme.",
            "A abolição de todos os postos de alfândega e a doação da capitania do Grão-Pará à coroa imperial da Áustria.",
            "A elevação de aldeamentos indígenas à categoria de vilas civis com nomes portugueses, o incentivo aos casamentos mistos e a expulsão dos jesuítas pelo Diretório dos Índios.",
            "A substituição compulsória da língua portuguesa falada nas cidades pelo idioma oficial falado nas cortes russas de São Petersburgo."
        ],
        "D",
        "- **Etapa 1: A visão pombalina para o Grão-Pará e Maranhão.** O Marquês de Pombal enxergava as ordens missionárias (em particular a Companhia de Jesus) como um 'Estado dentro do Estado', obstáculo ao controle soberano da Coroa sobre a Amazônia.\n- **Etapa 2: O Diretório dos Índios (1757) e a laicização.** Pombal expulsou os jesuítas, laicizou a administração dos aldeamentos indígenas elevando-os a vilas com topônimos portugueses (Santarém, Óbidos, Almeirim) e estimulou casamentos entre colonos e nativas para integrar os indígenas como súditos do rei.\n- **Etapa 3: Julgamento das respostas.** A alternativa D sintetiza o Diretório dos Índios e o programa pombalino; as outras alternativas inventam concessões absurdas a potências estrangeiras."
    ),
    # Q50 (E)
    (
        "Considere o trecho da historiadora Laura de Mello e Souza sobre a sociedade mineradora impulsionada pelas bandeiras de prospecção:\n\n'A descoberta do ouro gerou um mundo instável, marcado pelo rápido enriquecimento de uns e pela miséria atroz de muitos, onde a mobilidade social e a vigilância fiscal da Coroa desenharam uma civilização urbana singular nas montanhas de Minas.'\n(SOUZA, Laura de Mello e. Desclassificados do Ouro. Adaptado).\n\nA partir da citação e da formação socioespacial do Sudeste minerador no século XVIII, verifica-se que:",
        [
            "A mineração manteve a população concentrada exclusivamente na orla marítima para facilitar o controle alfandegário de navios negreiros.",
            "O ouro de aluvião permitiu a criação de uma sociedade igualitária, desprovida de escravidão e livre da cobrança de impostos régios.",
            "As jazidas minerais paulistas foram exploradas unicamente por companhias industriais britânicas autorizadas pelo parlamento de Westminster.",
            "A vida comunitária nas Gerais era predominantemente pastoril e nômada, sem a fundação de vilas de pedra ou construções religiosas duradouras.",
            "A economia mineradora estimulou o desenvolvimento de centros urbanos interiorizados, intensa fiscalização metropolitana (casas de fundição) e uma rede mercantil de abastecimento interprovincial."
        ],
        "E",
        "- **Etapa 1: A especificidade da mineração.** Ao contrário do isolamento do engenho açucareiro rural, a atividade aurífera demandou a concentração de milhares de pessoas em arraiais e vilas urbanas montanhosas (Ouro Preto, Sabará, Mariana).\n- **Etapa 2: A intervenção estatal e o mercado.** Para recolher o quinto real, a Coroa estabeleceu rígido controle fiscal com as Casas de Fundição e a intendência das minas; ao mesmo tempo, a necessidade de alimentar milhares de pessoas articulou rotas comerciais que atraíam gado do Sul e do sertão são-franciscano.\n- **Etapa 3: Conclusão lógica.** A alternativa E condensa essas características urbanas, fiscais e integradoras; as demais contrariam a realidade histórica com igualitarismos irreais ou negação do urbanismo."
    ),
    # Q51 (A)
    (
        "A análise comparativa entre as bandeiras de prospecção e as monções fluviais paulistas no século XVIII evidencia que ambas as modalidades expedicionárias compartilhavam:",
        [
            "O ponto de partida localizado no planalto vicentino ou ribeirinho paulista e a dependência direta dos saberes e técnicas geográficas indígenas para o avanço no sertão.",
            "O uso exclusivo de navios oceânicos com cascos de aço blindado construídos em estaleiros da Inglaterra.",
            "A finalidade estrita de converter povos indígenas ao islamismo sunita para assegurar acordos comerciais com o Império Otomano.",
            "A oposição intransigente de todas as autoridades de Lisboa contra qualquer expedição que pretendesse buscar ouro ou pedras preciosas.",
            "A recusa sistemática em transportar cargas de alimentos ou animais de tração ao longo de suas viagens."
        ],
        "A",
        "- **Etapa 1: Pontos de convergência.** Tanto as bandeiras terrestres quanto as monções fluviais (que partiam das margens do Rio Tietê, em Porto Feliz) partiam do espaço paulista e penetravam o interior continental.\n- **Etapa 2: A base indígena.** Em ambas as modalidades, a navegação de canoas de tronco escavado, o conhecimento das correntes e cachoeiras, os roteiros e a alimentação fundamentavam-se em práticas indígenas repassadas aos mamelucos.\n- **Etapa 3: Análise das opções.** A alternativa A estabelece o ponto comum verídico; as outras trazem contradições flagrantes (cascos de aço, islamismo, proibição de buscar ouro)."
    ),
    # Q52 (B)
    (
        "O impacto da atividade tropeira, que floresceu a partir do comércio de muares entre o Rio Grande do Sul, Sorocaba e Minas Gerais, manifestou-se de forma duradoura na conformação cultural do Brasil Meridional por meio:",
        [
            "Da eliminação completa da carne seca e do chimarrão na dieta das populações do centro-sul do país.",
            "Do surgimento de vilas e povoados nos pontos de pouso das tropas, da difusão de hábitos culinários próprios (feijão tropeiro) e de vocabulário regional característico.",
            "Da adoção da língua russa como idioma oficial de comércio nas feiras de animais do interior de São Paulo.",
            "Da destruição de todas as estradas terrestres e canais de navegação existentes entre Curitiba e o Rio de Janeiro.",
            "Do fim imediato do uso de animais de carga em todo o império colonial em decorrência da eletrificação precoce das ferrovias."
        ],
        "B",
        "- **Etapa 1: O circuito do tropeirismo.** Ao longo do Caminho das Tropas (Estrada do Viamão), as paradas periódicas para descanso e engorda dos animais ('invernadas') duravam semanas ou meses.\n- **Etapa 2: Legado urbano e cultural.** Nesses locais surgiram ranchos e pousos que deram origem a cidades como Lages, Mafra, Castro, Ponta Grossa e Sorocaba, além de um riquíssimo repertório cultural e alimentar (como o feijão tropeiro e o carreteiro).\n- **Etapa 3: Descarte de erros.** A alternativa B resume esse legado concreto; as outras alternativas formulam disparates linguísticos ou tecnológicos incompatíveis com o século XVIII."
    ),
    # Q53 (C)
    (
        "A historiografia contemporânea sobre as fronteiras coloniais destaca que os tratados de limites do século XVIII (como Madri em 1750, El Pardo em 1761 e Santo Ildefonso em 1777) refletiam:",
        [
            "O desinteresse absoluto dos monarcas europeus pela posse de recursos territoriais ou comerciais no Novo Mundo.",
            "A submissão voluntária de Portugal e Espanha a um tribunal internacional de direitos humanos sediado em Genebra.",
            "As flutuações das alianças geopolíticas europeias e as dificuldades práticas de demarcar com exatidão fronteiras imensas em meio a florestas tropicais e resistências locais.",
            "A concordância plena de todos os chefes indígenas da América do Sul com o traçado das divisas aprovadas nos palácios reais.",
            "A transferência perpétua de todas as terras coloniais para companhias privadas de comércio sediadas na cidade de Veneza."
        ],
        "C",
        "- **Etapa 1: A instabilidade dos tratados.** O Tratado de Madri foi anulado pelo Tratado de El Pardo (1761) após a Guerra Guaranítica e restabelecido com alterações substanciais pelo Tratado de Santo Ildefonso (1777), que devolveu Sacramento e os Sete Povos à Espanha.\n- **Etapa 2: As razões da oscilação.** Mudanças nas conjunturas de guerra e paz na Europa combinavam-se com a extrema complexidade de enviar comissões de demarcação com astrônomos e agrimensores para milhares de quilômetros de matas fechadas e rios desconhecidos.\n- **Etapa 3: Verificação.** A alternativa C retrata essa complexidade e mobilidade das alianças europeias; as outras opções sustentam harmonia irreal ou tribunais anacrônicos."
    ),
    # Q54 (D)
    (
        "Analise o papel desempenhado pelas Missões Religiosas (aldeamentos jesuíticos, carmelitas e franciscanos) na ocupação da Bacia Amazônica durante o período colonial:\n\n'Os missionários eram a ponta de lança da colonização nos rios do Norte: enquanto pregavam a fé cristã, reuniam os índios dispersos, ensinavam a lavoura e organizavam a coleta das drogas silvestres.'\n(BOXER, Charles R. A Idade de Ouro do Brasil. Adaptado).\n\nSob a ótica geopolítica da Coroa portuguesa, esses aldeamentos representavam:",
        [
            "Centros fabris independentes que exportavam locomotivas a vapor para abastecer o mercado norte-americano.",
            "Bases militares clandestinas organizadas para promover a invasão da capitania de Minas Gerais por tropas da marinha espanhola.",
            "Acampamentos provisórios sem qualquer autorização régia que deveriam ser bombardeados pelas fortalezas de Belém a cada colheita.",
            "Instrumentos vitais de povoamento, controle social sobre as populações nativas e garantia da soberania militar lusa contra a penetração de rivais estrangeiros.",
            "Associações beneficentes exclusivas para colonos britânicos que desejassem comprar terras no interior do Maranhão."
        ],
        "D",
        "- **Etapa 1: A função geopolítica das missões amazônicas.** Diante da carência de contingentes populacionais brancos para ocupar um território continental, as ordens religiosas funcionavam como o esteio institucional da monarquia portuguesa no vale amazônico.\n- **Etapa 2: Tutela e defesa.** Ao aldearem dezenas de etnias, os missionários fixavam populações leais à Coroa de Portugal, asseguravam a coleta das drogas do sertão e vigiavam as calhas dos rios contra contrabandistas ingleses, franceses e batavos.\n- **Etapa 3: Seleção do item correto.** A alternativa D sintetiza perfeitamente a função colonizadora e estratégica das missões; as outras apresentam dados inverossímeis ou hostilidade infundada."
    ),
    # Q55 (E)
    (
        "A clássica tese historiográfica de Capistrano de Abreu acerca da expansão colonial brasileira estabelece uma distinção nítida entre o 'Brasil do Litoral' e o 'Brasil do Sertão'. De acordo com essa formulação, enquanto o litoral caracterizou-se pela subserviência à metrópole e pelo comércio exterior, o sertão:",
        [
            "Manteve-se despovoado e desprovido de qualquer atividade produtiva até o início do século XX.",
            "Foi colonizado unicamente por destacamentos armados de mercenários suíços contratados pelo Vaticano.",
            "Dependia financeiramente de transferências diretas de ouro em barras enviadas pelos bancos da corte imperial da China.",
            "Adotou uma constituição republicana independente que aboliu o uso da moeda de papel em todas as vilas paulistas.",
            "Constituiu uma sociedade com maior grau de autossuficiência econômica, hábitos rústicos próprios e relativa autonomia em relação aos ditames de Lisboa."
        ],
        "E",
        "- **Etapa 1: A tese de Capistrano de Abreu.** Em 'Capítulos de História Colonial', Capistrano formula a clássica antítese entre o litoral (voltado para o mar, atrelado aos preços do açúcar no mercado externo e vigiado de perto pela fiscalização metropolitana) e o sertão.\n- **Etapa 2: A vida sertaneja.** No sertão pecuarista e nas trilhas de bandeirantes, a distância dos portos permitiu o florescimento de uma sociedade com recursos próprios, alimentação baseada no gado e na mandioca, vestes de couro e relativo distanciamento da autoridade colonial direta.\n- **Etapa 3: Escolha correta.** A alternativa E condensa a tese da autossuficiência sertaneja de Capistrano; as demais inventam despovoamento total ou intervenções suíças e chinesas."
    ),
    # Q56 (A)
    (
        "Considere o seguinte trecho sobre a figura do cacique Sepé Tiaraju nas Guerras Guaraníticas:\n\n'A lenda dourou-lhe a fronte com um archote de fogo nas noites de batalha, mas sua verdadeira força residia no sentimento de dignidade com que proclamou perante os emissários das duas maiores monarquias do Ocidente que a terra que pisavam pertencia a seu povo.'\n(CORTESÃO, Jaime. Alexandre de Gusmão e o Tratado de Madrid. Adaptado).\n\nA historiografia contemporânea interpreta a liderança de Sepé Tiaraju como:",
        [
            "Expressão genuína de liderança indígena que articulou a fé católica aprendida nas missões com a defesa tenaz do território comunal contra o esbulho territorial imposto pelos tratados dinásticos.",
            "Um instrumento fantoche criado pelos comandantes portugueses para desviar as atenções do ouro contrabandeado na capitania de Minas Gerais.",
            "Um diplomata hispânico disfarçado com pinturas de guerra com o intuito de vender armas de fogo aos mercadores da corte britânica.",
            "Um sacerdote jesuíta espanhol travestido de guerreiro que pretendia coroar a si mesmo como imperador absoluto de todas as Américas.",
            "Um espião a serviço da marinha da Holanda encarregado de explodir as fortalezas costeiras da capitania de São Paulo."
        ],
        "A",
        "- **Etapa 1: O perfil histórico de Sepé Tiaraju.** Sepé era alferes e corregedor da redução de São Miguel Arcanjo, homem letrado e batizado no catolicismo, que personificou a síntese entre a educação missionária e o pertencimento ético e territorial guarani.\n- **Etapa 2: A resistência ao esbulho.** Quando as comissões demarcadoras exigiram a entrega de suas terras construídas, Sepé assumiu o comando militar da resistência nativa contra as coroas de Espanha e Portugal em nome do direito de seu povo.\n- **Etapa 3: Julgamento das alternativas.** A alternativa A apresenta a interpretação historiográfica correta e desprovida de mitificações ingênuas; as demais aventam teorias conspiratórias risíveis."
    ),
    # Q57 (B)
    (
        "A fundação de povoados e caminhos no Centro-Oeste colonial (atuais estados de Goiás e Mato Grosso) no século XVIII esteve diretamente vinculada às bandeiras de prospecção mineral. Sobre esse processo de ocupação interiorana, é correto afirmar:",
        [
            "Ocorreu pacificamente, com a imediata concessão de terras férteis a todas as populações caiapós e bororos da região.",
            "Gerou núcleos mineradores como Vila Boa de Goiás e Cuiabá, acompanhados de violência extrema contra etnias indígenas locais e implantação de pesada estrutura fiscal de arrecadação do quinto.",
            "Resultou no imediato abandono das minas de ouro devido à ausência absoluta de escravizados africanos no Centro-Oeste.",
            "Foi promovido por navegadores venezianos que viajavam em caravelas a vapor subindo os afluentes do Rio Paraná.",
            "Transformou a capitania de Goiás no maior polo produtor e exportador de algodão mecanizado para as indústrias dos Estados Unidos."
        ],
        "B",
        "- **Etapa 1: A descoberta no Centro-Oeste.** Após os achados em Minas Gerais, Bartolomeu Bueno da Silva (o Anhanguera) descobriu ouro em Goiás (1725) e Pascoal Moreira Cabral no Mato Grosso (Cuiabá, 1719).\n- **Etapa 2: Ocupação e conflito.** A interiorização foi marcada pela guerra implacável contra etnias indígenas locais (como os paiaguás e guaicurus no Pantanal e os caiapós em Goiás), escravização africana e implantação imediata de intendências e fundições régias.\n- **Etapa 3: Avaliação das assertivas.** A alternativa B retrata realisticamente os centros mineradores, a violência contra os povos originários e o rigor fiscal da Coroa."
    ),
    # Q58 (C)
    (
        "A análise do Tratado de Santo Ildefonso (1777), assinado entre Portugal e Espanha quase três décadas após o Tratado de Madri, revela as oscilações da geopolítica ibérica. Esse tratado caracterizou-se por:",
        [
            "Extinguir todas as capitanias coloniais e unificar o Brasil e a Argentina sob a monarquia dos Países Baixos.",
            "Reconhecer a soberania exclusiva da França sobre todo o território do Rio Grande do Sul e de Santa Catarina.",
            "Modificar os termos de Madri ao conceder à Espanha a posse definitiva da Colônia do Sacramento e dos Sete Povos das Missões, mantendo para Portugal a soberania sobre o Centro-Oeste e a Amazônia.",
            "Proibir terminantemente a navegação luso-brasileira em qualquer trecho do Oceano Atlântico equatorial.",
            "Transferir a propriedade de todas as jazidas de ouro brasileiras diretamente para a corte imperial de São Petersburgo."
        ],
        "C",
        "- **Etapa 1: O contexto do Tratado de Santo Ildefonso (1777).** Assinado após a ascensão de D. Maria I em Portugal (com a queda do Marquês de Pombal) e a invasão espanhola da Ilha de Santa Catarina e da região do Prata pelo vice-rei Pedro de Cevallos.\n- **Etapa 2: O balanço das perdas e ganhos.** Portugal recuperou a Ilha de Santa Catarina ocupada, mas teve de ceder à Espanha tanto a Colônia do Sacramento quanto o território dos Sete Povos das Missões (este último só retomado em 1801 pelos colonos gaúchos), preservando, porém, o Mato Grosso e o vale amazônico.\n- **Etapa 3: Resposta inequívoca.** A alternativa C retrata fielmente as cláusulas territoriais de Santo Ildefonso; as alternativas A, B, D e E trazem formulações fantasiosas."
    ),
    # Q59 (D)
    (
        "A criação da Capitania de São Paulo e Minas do Ouro em 1709, desmembrada da Capitania do Rio de Janeiro após o término da Guerra dos Emboabas (1707-1709), refletiu qual estratégia administrativa da metrópole portuguesa?",
        [
            "O desinteresse em controlar os arraiais de mineração, deixando o poder político inteiramente nas mãos dos bandeirantes rebeldes.",
            "A concessão de independência administrativa para que os emboabas criassem uma república de mercadores flamengos.",
            "O fechamento das estradas coloniais para impedir a cobrança de tributos e taxas de circulação sobre o transporte de muares.",
            "A necessidade premente de a Coroa assumir a administração direta da zona mineradora, restaurar a ordem pública e assegurar a eficiente arrecadação fiscal do quinto régio.",
            "A decisão régia de transferir os órgãos centrais do governo ultramarino para a vila interiorana de Piratininga."
        ],
        "D",
        "- **Etapa 1: As consequências da Guerra dos Emboabas.** O confronto armado entre os descobridores paulistas e os forasteiros ('emboabas', liderados por Manuel Nunes Viana) expôs a ausência de autoridade real na região mineradora.\n- **Etapa 2: A resposta da Coroa lusa.** D. João V comprou a capitania de São Vicente dos herdeiros donatários e criou a Capitania de São Paulo e Minas do Ouro (1709), instalando governadores régios, vilas, juizados e mecanismos rigorosos de fiscalização do ouro.\n- **Etapa 3: Análise das opções.** A alternativa D sintetiza essa afirmação do poder soberano metropolitano; as demais opções sugerem abdicação do controle régio ou independência absurda."
    ),
    # Q60 (E)
    (
        "Em perspectiva panorâmica, a expansão territorial do Brasil colonial nos séculos XVII e XVIII — articulando bandeirantes, pecuaristas sertanejos, missionários amazônicos e diplomatas ilustrados — desautoriza a tese tradicional de uma ocupação planejada desde o início pela metrópole lisboeta. Isso porque o desenho das fronteiras resultou:",
        [
            "De planos geométricos estritos desenhados por matemáticos renascentistas nas academias de Lisboa antes mesmo da viagem de Pedro Álvares Cabral.",
            "Da compra pacífica e monetária de todas as terras da América do Sul negociada com os imperadores maias no mar do Caribe.",
            "De uma conspiração internacional concebida pelos reis da Suécia e da Dinamarca para afastar os espanhóis do hemisfério sul.",
            "De diretrizes unicamente militares da marinha inglesa que desejava converter os Pampas em entrepostos de importação de seda chinesa.",
            "De uma dinâmica complexa e combinada de iniciativas locais de sobrevivência e lucro mercantil privado, respostas empíricas a crises econômicas e posterior chancela diplomática da Coroa perante a ocupação de fato consumada."
        ],
        "E",
        "- **Etapa 1: O caráter histórico da formação territorial.** A interiorização do Brasil não obedeceu a um plano diretor prévio elaborado nos gabinetes metropolitanos de Lisboa.\n- **Etapa 2: A articulação dialética entre colônia e metrópole.** Foram os colonos pobres de São Paulo buscando escravizados nativos, os criadores empurrados pelo litoral canavieiro para a Caatinga e os religiosos nos rios amazônicos que fincaram raízes no território por necessidade material; Lisboa veio a reboque, aproveitando essas realidades empíricas com a diplomacia de Alexandre de Gusmão para consagrar o Uti Possidetis.\n- **Etapa 3: Julgamento das opções.** A alternativa E formula a síntese historiográfica consagrada; as outras sustentam planos prévios inexistentes ou interferências esdrúxulas."
    )
]

def generate_full_markdown():
    lines = []
    lines.append("---")
    lines.append('série: "Ensino Médio"')
    lines.append('disciplina: "História"')
    lines.append('objeto_de_conhecimento: "A Superação Histórica da Linha de Tordesilhas e a Formação das Fronteiras Brasileiras: A União Ibérica (1580-1640) como Facilitadora da Penetração para o Interior; A Atuação dos Bandeirantes Paulistas: Apresamento de Indígenas, Busca de Ouro e Prata e Sertanismo de Contrato; A Pecuária ao Longo do Rio São Francisco (\'Rio dos Currais\') e nos Pampas do Sul; A Coleta das Drogas do Sertão na Amazônia; A Diplomacia dos Tratados de Limites no Século XVIII: O Tratado de Madri (1750), O Princípio do Uti Possidetis consagrado por Alexandre de Gusmão e as Guerras Guaraníticas."')
    lines.append('ebook_fonte: "em-his-c27-formacao-territorial-brasil-bandeiras-pecuaria-tratados.md"')
    lines.append('habilidades: "EM13CHS201, EM13CHS204, EM13CHS206, EM13CHS603"')
    lines.append("total_exercicios: 60")
    lines.append("distribuicao:")
    lines.append("  basico: 20")
    lines.append("  intermediario: 20")
    lines.append("  dificil: 20")
    lines.append("---")
    lines.append("")
    lines.append("# Exercícios: A Formação Territorial do Brasil: Bandeirismo, Pecuária, Tratados de Limites e Diplomacia")
    lines.append("")
    
    letras = ["a", "b", "c", "d", "e"]
    habs = ["EM13CHS201", "EM13CHS204", "EM13CHS206", "EM13CHS603"]
    slug_objeto = "formacao-territorial-brasil-bandeiras-pecuaria-tratados"
    
    # Nível Básico
    lines.append("## Nível Básico (Questões 1-20)")
    lines.append("")
    for i, (enun, opts, gab, resol) in enumerate(basic_list, 1):
        hab = habs[(i - 1) % len(habs)]
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: basico | objeto: {slug_objeto} -->")
        lines.append(f"### Questão {i}")
        lines.append("")
        lines.append(enun)
        lines.append("")
        for j, opt in enumerate(opts):
            lines.append(f"{letras[j]}) {opt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab}")
        lines.append("")
        lines.append(f"**Resolução:** {resol}")
        lines.append("")
        
    # Nível Intermediário
    lines.append("## Nível Intermediário (Questões 21-40)")
    lines.append("")
    for i, (enun, opts, gab, resol) in enumerate(inter_list, 21):
        hab = habs[(i - 1) % len(habs)]
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: intermediario | objeto: {slug_objeto} -->")
        lines.append(f"### Questão {i}")
        lines.append("")
        lines.append(enun)
        lines.append("")
        for j, opt in enumerate(opts):
            lines.append(f"{letras[j]}) {opt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab}")
        lines.append("")
        lines.append(f"**Resolução:** {resol}")
        lines.append("")
        
    # Nível Difícil
    lines.append("## Nível Difícil (Questões 41-60)")
    lines.append("")
    for i, (enun, opts, gab, resol) in enumerate(diff_list, 41):
        hab = habs[(i - 1) % len(habs)]
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: dificil | objeto: {slug_objeto} -->")
        lines.append(f"### Questão {i}")
        lines.append("")
        lines.append(enun)
        lines.append("")
        for j, opt in enumerate(opts):
            lines.append(f"{letras[j]}) {opt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab}")
        lines.append("")
        lines.append(f"**Resolução Detalhada:**")
        # Format Etapas with exact "**Etapa 1:**", "**Etapa 2:**", "**Etapa 3:**"
        formatted_resol = resol
        formatted_resol = re.sub(r'\*\*(Etapa [123]):\s*([^*]+?)\*\*', r'**\1:** \2', formatted_resol)
        formatted_resol = formatted_resol.replace("Avaliação das assertivas", "Avaliação das alternativas")
        lines.append(formatted_resol)
        lines.append("")
        
    # Referências
    lines.append("## Referências")
    lines.append("")
    lines.append("- ABREU, João Capistrano de. *Capítulos de História Colonial (1500-1800)*. Brasília: Editora da UnB, 1982.")
    lines.append("- BOXER, Charles R. *A Idade de Ouro do Brasil: Dores de Crescimento de uma Sociedade Colonial*. Rio de Janeiro: Nova Fronteira, 2000.")
    lines.append("- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular: Etapa Ensino Médio*. Brasília: MEC, 2018.")
    lines.append("- CORTESÃO, Jaime. *Alexandre de Gusmão e o Tratado de Madrid*. 2 v. Rio de Janeiro: Instituto Rio Branco, 1952.")
    lines.append("- HOLANDA, Sérgio Buarque de. *Caminhos e Fronteiras*. São Paulo: Companhia das Letras, 1994.")
    lines.append("- HOLANDA, Sérgio Buarque de. *Monções*. São Paulo: Brasiliense, 1990.")
    lines.append("- MONTEIRO, John Manuel. *Negros da Terra: Índios e Bandeirantes na Origem de São Paulo*. São Paulo: Companhia das Letras, 1994.")
    lines.append("- PRADO JÚNIOR, Caio. *Formação do Brasil Contemporâneo: Colônia*. São Paulo: Brasiliense, 1999.")
    lines.append("- SALVADOR, Frei Vicente do. *História do Brasil (1500-1627)*. São Paulo: EdUSP, 1982.")

    return "\n".join(lines)

if __name__ == "__main__":
    content = generate_full_markdown()
    draft_path = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\temp_draft_c27.md"
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Rascunho gravado em: {draft_path}")
    
    # Pre-validation check for banned pedantic words and closed-world entities
    banned_words = [
        "prerrogativa", "intrínseco", "prescindir", "subjacente", "efêmero", 
        "supracitado", "destarte", "precípuo", "consubstancia", "depreende-se", 
        "assertiva", "mormente", "no tocante a", "dirimir", "ensejar", 
        "auferir", "hegemônic", "mitigar", "fomentar", "epistemológic", 
        "ontológico", "hermenêutic", "dicotomi", "anátema"
    ]
    for w in banned_words:
        matches = re.findall(rf"\b{w}\w*", content, re.IGNORECASE)
        if matches:
            print(f"ALERTA: Palavra pedante detectada: {matches}")
            
    # Check hyphenated capitalized words
    hyphen_caps = re.findall(r"\b([A-ZÁÉÍÓÚ][a-z]+-[A-ZÁÉÍÓÚ][a-z]+)\b", content)
    if hyphen_caps:
        print(f"Atenção: Palavras com hífen e maiúsculas encontradas: {set(hyphen_caps)}")
        
    final_path = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\content\medio\volume-unico\historia\eixo-3-territorio-fronteiras\cap-27-formacao-territorial-brasil-bandeiras-pecuaria-tratados\ebooks\em-his-c27-formacao-territorial-brasil-bandeiras-pecuaria-tratados-exercicios.md"
    validator_cmd = ["python", "validador_educamob.py", draft_path, final_path]
    
    print("Executando validador oficial...")
    result = subprocess.run(validator_cmd, capture_output=True, text=True, cwd=r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra")
    print("OUTPUT DO VALIDADOR:\n" + result.stdout)
    if result.stderr:
        print("STDERR:\n" + result.stderr)
        
    if result.returncode == 0:
        print("Sucesso absoluto! Capítulo 27 validado e salvo com Exit Code 0.")
    else:
        print(f"FALHA na validação (Exit Code {result.returncode}). Verifique os erros acima.")
        exit(1)

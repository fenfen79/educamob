import re
import collections
import subprocess
import os

basic_list = [
    # Q01 (A)
    (
        "A Doutrina Monroe, proclamada pelo presidente norte-americano James Monroe em 1823 perante o Congresso de Washington, sintetizou-se no célebre lema:",
        [
            "'A América para os Americanos', estabelecendo que o continente não estava aberto a novas colonizações europeias.",
            "'Ordem e Progresso no Novo Mundo', determinando a criação de um parlamento continental conjunto em Genebra.",
            "'Trabalhadores do Mundo, Uni-vos', propondo a abolição imediata da propriedade privada de terras agrícolas.",
            "'Navegar é Preciso, Viver não é Preciso', visando subordinar todas as frotas mercantes à corte real de Lisboa.",
            "'Paz Armada e Equilíbrio Nuclear', restringindo a produção de carvão mineral nas colônias da América do Sul."
        ],
        "A",
        "A Doutrina Monroe (1823) fixou o princípio de 'A América para os Americanos', rechaçando qualquer tentativa das potências absolutistas europeias de restabelecer o domínio colonial no continente americano recém-independente."
    ),
    # Q02 (B)
    (
        "O contexto geopolítico internacional que motivou a formulação da Doutrina Monroe em 1823 esteve diretamente associado a:",
        [
            "À invasão das tropas de Napoleão Bonaparte na cidade de Moscou durante o rigoroso inverno russo de 1812.",
            "Às ameaças de intervenção militar da Santa Aliança na América Latina para restaurar o império colonial espanhol.",
            "Ao ataque surpresa da aviação militar japonesa à base naval de Pearl Harbor nas ilhas do Havaí.",
            "À eclosão da Comuna de Paris que proclamou a república socialista em toda a Europa Ocidental.",
            "À assinatura do Tratado de Versalhes que desmembrou o Império Austro-Húngaro após a Grande Guerra."
        ],
        "B",
        "A Santa Aliança, forjada após o Congresso de Viena (1815) pelas monarquias absolutistas da Europa, pretendia intervir militarmente no Novo Mundo para sufocar os movimentos de independência das colônias espanholas, gerando a reação de Monroe."
    ),
    # Q03 (C)
    (
        "A expressão ideológica 'Destino Manifesto', cunhada pelo jornalista John L. O'Sullivan em 1845, fundamentava a expansão dos Estados Unidos na crença de que:",
        [
            "O governo norte-americano deveria dividir suas terras em lotes iguais para todas as nações indígenas do continente.",
            "As potências europeias possuíam o direito divino de recolonizar a América do Norte a partir da bacia do Rio Mississippi.",
            "Os anglo-saxões haviam sido escolhidos pela Providência Divina para dominar e civilizar o continente de costa a costa.",
            "O comércio transatlântico de escravizados africanos deveria ser mantido perpétuo sob a tutela de bancos franceses.",
            "A capital da república deveria ser transferida para as margens do Oceano Pacífico para fundar uma monarquia militar."
        ],
        "C",
        "O Destino Manifesto combinava providencialismo religioso puritano e noções de superioridade racial branca, postulando que os norte-americanos tinham a missão sagrada outorgada por Deus de expandir a civilização do Atlântico ao Pacífico."
    ),
    # Q04 (D)
    (
        "Em 1803, o presidente Thomas Jefferson realizou uma monumental aquisição territorial que dobrou a extensão dos Estados Unidos da noite para o dia. Tratou-se da compra:",
        [
            "Da ilha de Cuba, comprada da coroa espanhola por cinquenta milhões de francos suíços.",
            "Do território do Alasca, adquirido do imperador do Japão após o término da guerra civil.",
            "Das pradarias da Patagônia, cedidas pela armada argentina em troca de navios mercantes a vapor.",
            "Do vasto território da Louisiana, comprado da França de Napoleão Bonaparte por quinze milhões de dólares.",
            "Das províncias do Canadá meridional, repassadas pelo parlamento britânico sem compensações financeiras."
        ],
        "D",
        "A Compra da Louisiana (1803) garantiu aos EUA o controle do Rio Mississippi e do porto estratégico de Nova Orleans, assegurando a navegação comercial e a expansão para o vale central por 15 milhões de dólares pagos à França."
    ),
    # Q05 (E)
    (
        "A corrida do ouro de 1848-1849, que impulsionou levas migratórias massivas e acelerou a integração do litoral oeste norte-americano, teve como epicentro inicial:",
        [
            "As minas de prata de Potosí, no vice-reino do Alto Peru.",
            "Os garimpos fluviais de diamantes no interior da capitania de Minas Gerais.",
            "As planícies desérticas do estado do Texas, próximas ao Rio Grande.",
            "Os campos de carvão mineral nas cercanias da cidade portuária de Boston.",
            "A região de Sutter's Mill, nas proximidades de San Francisco, na Califórnia."
        ],
        "E",
        "O achado de ouro nas terras de John Sutter (Sutter's Mill) deflagrou a febre do ouro de 1849 (movimento dos 'forty-niners'), atraindo centenas de milhares de pessoas para a Califórnia e precipitando sua transformação em estado da União."
    ),
    # Q06 (A)
    (
        "Promulgado pelo presidente Abraham Lincoln em 1862, durante a Guerra Civil Americana, o Homestead Act (Lei de Povoamento) estabeleceu qual mecanismo fundamental para a ocupação do Oeste?",
        [
            "A concessão gratuita de 160 acres de terras públicas a pioneiros que cultivassem o lote e residissem nele por cinco anos.",
            "A proibição de instalação de ferrovias em qualquer estado localizado a oeste do Rio Mississippi.",
            "O confisco de todas as propriedades rurais de pequenos agricultores para formar cooperativas estatais de trigo.",
            "A venda exclusiva de terras públicas para banqueiros britânicos e aristocratas franceses em leilões em Londres.",
            "A exigência de conversão compulsória de todos os colonos ao catolicismo romano antes de qualquer concessão agrária."
        ],
        "A",
        "O Homestead Act concedeu lotes de 160 acres (cerca de 65 hectares) a cidadãos e imigrantes que comprovassem cinco anos de cultivo e moradia, promovendo a fixação de milhões de famílias camponesas nas Grandes Planícies."
    ),
    # Q07 (B)
    (
        "A conclusão da primeira Ferrovia Transcontinental em 1869, com o encontro solene das companhias Union Pacific e Central Pacific em Promontory Summit (Utah), provocou qual impacto decisivo?",
        [
            "O retorno imediato de toda a população urbana do leste para aldeias camponesas nas montanhas Apalaches.",
            "A redução do tempo de travessia do continente de seis meses para apenas seis dias, acelerando a colonização e a fragmentação do habitat indígena.",
            "A suspensão de todo o comércio de trigo e milho dos Estados Unidos com os mercados portuários da Europa.",
            "A falência total das indústrias siderúrgicas e de carvão do norte em favor da produção artesanal manual.",
            "A proibição do trânsito de pessoas ou mercadorias entre os estados do litoral atlântico e o Oceano Pacífico."
        ],
        "B",
        "A malha ferroviária transcontinental conectou os oceanos Atlântico e Pacífico em menos de uma semana, viabilizando o transporte rápido de grãos, carne e minérios, ao passo que destruiu o ecossistema dos povos originários das planícies."
    ),
    # Q08 (C)
    (
        "A Lei de Remoção Indígena (Indian Removal Act), sancionada pelo presidente Andrew Jackson em 1830, determinou:",
        [
            "A concessão de cidadania plena e assento parlamentar a todos os líderes nativos no Congresso federal.",
            "A devolução perpétua das treze colônias originais aos chefes de clãs das nações algonquinas.",
            "A transferência forçada de nações indígenas do sudeste fértil para terras áridas a oeste do Mississippi (atual Oklahoma).",
            "A criação de escolas bilíngues financiadas pela Coroa britânica nas cidades litorâneas da Flórida.",
            "A proibição de deslocamento de qualquer comunidade nativa de seus territórios ancestrais sob pena de prisão."
        ],
        "C",
        "A legislação imposta por Andrew Jackson expulsou violentamente povos autóctones (como os Cherokees, Creeks e Choctaws) de suas terras no sudeste para territórios designados no oeste árido, liberando solos férteis para plantadores brancos de algodão."
    ),
    # Q09 (D)
    (
        "A trágica marcha forçada de mais de 16 mil indígenas Cherokees no inverno de 1838-1839, que resultou na morte de cerca de quatro mil pessoas por frio, fome e doenças, ficou conhecida na história como:",
        [
            "A Trilha de Santa Fé.",
            "O Caminho de Oregom.",
            "A Marcha dos Cem Dias.",
            "A Trilha das Lágrimas.",
            "A Rota da Seda Americana."
        ],
        "D",
        "A Trilha das Lágrimas (The Trail of Tears) designa o cruel deslocamento forçado da Nação Cherokee, arrancada de suas casas pelo exército federal e arrastada a pé por mais de 1.200 quilômetros sob condições desumanas."
    ),
    # Q10 (E)
    (
        "Para quebrar a independência e a resistência militar das nações guerreiras das Grandes Planícies (como os Sioux e Cheyennes), o governo federal e as companhias ferroviárias promoveram:",
        [
            "A distribuição de tratores agrícolas modernos a cada família de caçadores nômades.",
            "O fornecimento gratuito de carne bovina salgada trazida das estâncias do Rio da Prata.",
            "A construção de muralhas de pedra isolando todas as florestas montanhosas do Colorado.",
            "A importação de camelos da África do Norte para substituir os cavalos nas batalhas de cavalaria.",
            "O extermínio deliberado em massa das manadas de bisões, destruindo a base material de sobrevivência dos povos nativos."
        ],
        "E",
        "O abate maciço de milhões de bisões por caçadores a soldo de ferrovias e militares aniquilou a fonte primordial de alimentação, roupas e moradia das nações nômades, forçando-as pela fome a aceitarem o confinamento nas reservas."
    ),
    # Q11 (A)
    (
        "O confronto militar em que guerreiros Sioux e Cheyennes, comandados pelos chefes Touro Sentado e Cavalo Louco, aniquilaram o 7º Regimento de Cavalaria do general George Custer em 1876, foi:",
        [
            "A Batalha de Little Bighorn.",
            "O Cerco do Álamo.",
            "A Batalha de Gettysburg.",
            "O Massacre de Wounded Knee.",
            "A Tomada de Veracruz."
        ],
        "A",
        "Em Little Bighorn (Montana, 1876), as forças indígenas lideradas por Sitting Bull e Crazy Horse impuseram a maior derrota militar da história ao exército dos EUA nas guerras indígenas, destruindo integralmente o regimento de Custer."
    ),
    # Q12 (B)
    (
        "O trágico episódio ocorrido em 29 de dezembro de 1890 em Dakota do Sul, no qual tropas federais massacraram mais de trezentos homens, mulheres e crianças Sioux desarmados reunidos para a Dança dos Fantasmas, denomina-se:",
        [
            "Batalha de San Jacinto.",
            "Massacre de Wounded Knee.",
            "Conflito de Fort Sumter.",
            "Insurreição de Harper's Ferry.",
            "Combate de Buena Vista."
        ],
        "B",
        "O Massacre de Wounded Knee (1890) marcou o encerramento violento da resistência armada das nações indígenas norte-americanas, consumando o confinamento forçado dos sobreviventes sob vigilância federal."
    ),
    # Q13 (C)
    (
        "Antes da guerra entre México e Estados Unidos (1846-1848), colonos norte-americanos estabeleceram-se na província mexicana do Texas. A insurreição armada separatista desses colonos em 1836 esteve motivada, entre outros fatores, por:",
        [
            "Exigências do governo mexicano para que todos os colonos falassem unicamente o idioma russo.",
            "Tentativas das autoridades mexicanas de obrigar os colonos a destruírem todas as suas plantações de milho.",
            "Recusa dos colonos anglo-americanos em aceitar a abolição da escravidão decretada pelo México e o centralismo político.",
            "Desejo dos colonos de entregar o território texano à administração direta da marinha francesa.",
            "Proibição do uso de armas de caça em todo o território da América do Norte decretada pelo Vaticano."
        ],
        "C",
        "O México havia abolido a escravidão em 1829 e buscava centralizar o controle sobre as províncias do norte; os colonos anglo-americanos, liderados por donos de escravizados, rebelaram-se contra essas medidas, proclamando a República do Texas em 1836."
    ),
    # Q14 (D)
    (
        "O Tratado de Guadalupe-Hidalgo, assinado em 2 de fevereiro de 1848 após a derrota militar mexicana perante os Estados Unidos, estipulou que o México deveria:",
        [
            "Assumir o controle administrativo sobre as cidades portuárias de Boston e Nova York por cem anos.",
            "Receber gratuitamente a totalidade das reservas de ouro extraídas do Alasca.",
            "Ceder apenas uma pequena faixa desértica de cinco quilômetros ao redor da cidade de Tijuana.",
            "Ceder mais de 55% de seu território nacional aos Estados Unidos, incluindo Califórnia, Nevada, Utah e Novo México.",
            "Extinguir suas forças armadas e adotar o dólar como moeda exclusiva de circulação interna."
        ],
        "D",
        "Pelo Tratado de Guadalupe-Hidalgo, o México mutilado entregou mais da metade de suas terras (Califórnia, Novo México, Arizona, Utah, Nevada e partes de Colorado e Wyoming) em troca de uma compensação irrisória de 15 milhões de dólares."
    ),
    # Q15 (E)
    (
        "A Guerra Hispano-Americana de 1898 representou a transição da expansão territorial continental dos EUA para o imperialismo ultramarino. O pretexto imediato utilizado pelo governo de Washington para declarar guerra à Espanha foi:",
        [
            "O bombardeio de portos ingleses por navios mercantes alemães no Canal da Mancha.",
            "A recusa do governo de Madri em vender a cidade de Sevilha para banqueiros de Chicago.",
            "A captura de soldados norte-americanos que navegavam em submarinos no Oceano Índico.",
            "A invasão da Flórida por tropas mercenárias financiadas por comerciantes de tabaco.",
            "A misteriosa explosão do couraçado norte-americano USS Maine ancorado no porto de Havana, em Cuba."
        ],
        "E",
        "A explosão do USS Maine em Havana (1898), amplamente explorada pela imprensa sensacionalista norte-americana de Hearst e Pulitzer, serviu de pretexto para a intervenção militar dos EUA na luta de independência cubana contra a Espanha."
    ),
    # Q16 (A)
    (
        "Após a derrota da Espanha em 1898, a independência formal de Cuba foi restringida pela imposição da Emenda Platt (1901) em sua Constituição. Esse dispositivo assegurava aos Estados Unidos:",
        [
            "O direito de intervir militarmente na ilha sempre que considerassem a ordem ameaçada e o arrendamento perpétuo de Guantánamo.",
            "O dever de construir ferrovias gratuitas interligando todas as cidades cubanas à costa da África.",
            "A obrigação de transferir a capital de Havana para o interior dos Estados Unidos em caso de chuvas intensas.",
            "A entrega de todas as colheitas de cana-de-açúcar para doação humanitária aos trabalhadores rurais da Espanha.",
            "A proibição de instalação de qualquer tipo de comércio varejista ou porto alfandegário em território insular."
        ],
        "A",
        "A Emenda Platt conferiu a Washington autorização jurídica para invasões militares em Cuba para defender seus interesses comerciais, além de garantir a cessão perpétua da área onde foi instalada a base naval de Guantánamo."
    ),
    # Q17 (B)
    (
        "No início do século XX, o presidente Theodore Roosevelt formulou o Corolário Roosevelt à Doutrina Monroe, sintetizado na célebre diplomacia do Big Stick. O princípio basilar dessa política consistia em:",
        [
            "Repartir equitativamente todos os lucros industriais norte-americanos com as repúblicas da América Central.",
            "Agir como um poder de polícia internacional no hemisfério ocidental, recorrendo à força militar para garantir a estabilidade e o pagamento de dívidas.",
            "Proibir qualquer presença de navios de guerra dos Estados Unidos nas águas do mar do Caribe.",
            "Ceder a administração do canal marítimo do Panamá aos governos populares da Bolívia e do Peru.",
            "Promover o desarmamento total das forças armadas de todos os países do continente americano."
        ],
        "B",
        "A diplomacia do Big Stick ('Fale com suavidade e tenha um grande porrete nas mãos') legitimou a intervenção militar armada dos fuzileiros navais dos EUA no Caribe e América Central para cobrar credores e proteger empresas monopolistas."
    ),
    # Q18 (C)
    (
        "A separação do Panamá em relação à Colômbia, articulada pelo governo de Theodore Roosevelt em 1903, teve como meta imediata:",
        [
            "Construir um monumento de mármore em homenagem aos heróis da independência hispânica.",
            "Criar uma área de preservação florestal intangível para a proteção de espécies de aves raras.",
            "Assegurar a construção e o controle militar exclusivo norte-americano sobre o canal interoceânico que ligou o Atlântico ao Pacífico.",
            "Transferir o cultivo de banana para as planícies agrícolas do estado norte-americano do Ohio.",
            "Impedir a navegação de embarcações a vapor entre as capitais de Londres e de Paris."
        ],
        "C",
        "Após o Senado colombiano rejeitar a cessão da zona do istmo, Roosevelt estimulou e protegeu militarmente a independência do Panamá, obtendo em troca a concessão perpétua para construir e controlar a hidrovia do Canal do Panamá."
    ),
    # Q19 (D)
    (
        "A pintura alegórica 'American Progress' (1872), de John Gast, é considerada a representação visual definitiva do Destino Manifesto. Na obra, a figura alada monumental de Colúmbia avança para o Oeste empunhando:",
        [
            "Uma espada de ferro medieval e o escudo militar do Império Bizantino.",
            "Uma balança de comércio livre e sacos de moedas de prata de Potosí.",
            "Uma cruz de bronze missionária e a coroa real da rainha da Espanha.",
            "Um livro escolar simbolizando a educação e fios condutores do telégrafo elétrico.",
            "Um rifle automático moderno e um machado de ferro para derrubada de árvores."
        ],
        "D",
        "Na pintura de Gast, Colúmbia personifica a marcha da civilização trazendo a luz da instrução (o livro na mão) e a tecnologia das comunicações (o fio do telégrafo), enquanto ao seu avanço as trevas, animais selvagens e indígenas recuam."
    ),
    # Q20 (E)
    (
        "A compra do Alasca em 1867 pelos Estados Unidos, negociada pelo Secretário de Estado William Seward por pouco mais de sete milhões de dólares, foi realizada junto a qual império europeu?",
        [
            "Ao Reino Unido da Grã-Bretanha.",
            "Ao Império Otomano.",
            "Ao Reino da Suécia e Noruega.",
            "Ao Império Austro-Húngaro.",
            "Ao Império Russo."
        ],
        "E",
        "O vasto território do Alasca foi adquirido do Império Russo em 1867; embora inicialmente ridicularizada pela imprensa como a 'Geladeira de Seward', a compra revelou-se estratégica com a posterior descoberta de ricas reservas de ouro e petróleo."
    )
]

inter_list = [
    # Q21 (A)
    (
        "A formulação da Doutrina Monroe (1823) encerrava uma aparente contradição entre seus propósitos declarados e seus desdobramentos práticos a longo prazo. Essa ambiguidade manifestou-se no fato de que:",
        [
            "Enquanto se apresentava externamente como defesa da soberania das novas repúblicas latino-americanas contra a Europa, funcionou internamente como legitimação para a futura tutela unilateral de Washington sobre o continente.",
            "Embora proclamasse o apoio total ao absolutismo dinástico europeu, financiou com recursos federais todas as revoluções camponesas socialistas do Caribe.",
            "Prometia anexar militarmente todo o continente sul-americano em menos de duas décadas, mas transferiu suas frotas de guerra para o mar Báltico.",
            "Defendia a criação de uma confederação de repúblicas indígenas independentes, mas impôs o retorno de vice-reis espanhóis em todas as capitais.",
            "Declarava neutralidade absoluta nos mares, mas financiou piratas berberes no norte da África contra navios mercantes ingleses."
        ],
        "A",
        "A Doutrina Monroe operou como instrumento de dupla face: serviu para barrar a concorrência colonial europeia e, simultaneamente, converteu a América Latina em espaço de reserva de mercado e intervenção geopolítica dos Estados Unidos."
    ),
    # Q22 (B)
    (
        "Na formulação ideológica do Destino Manifesto, o puritanismo de raiz calvinista dos colonos norte-americanos contribuiu decisivamente para:",
        [
            "A defesa da igualdade política incondicional entre pioneiros brancos, escravizados africanos e nações indígenas.",
            "A concepção de que os Estados Unidos eram um 'povo eleito por Deus', imbuído da missão de regenerar e civilizar as terras selvagens.",
            "O abandono total do espírito capitalista mercantil em benefício de comunidades monásticas franciscanas no deserto.",
            "A proibição do uso de qualquer tecnologia mecânica ou locomotiva a vapor em respeito aos animais sagrados da floresta.",
            "A submissão voluntária dos poderes executivo e legislativo às decisões tomadas pelo clero anglicano de Londres."
        ],
        "B",
        "A mística calvinista da predestinação e a imagem da 'Cidade sobre a Colina' transmutaram-se no Destino Manifesto em certeza providencial de que a expansão territorial era desígnio de Deus atribuído aos norte-americanos brancos."
    ),
    # Q23 (C)
    (
        "Em seu célebre ensaio de 1893, 'O Significado da Fronteira na História Americana', o historiador Frederick Jackson Turner formulou a tese de que a essência da democracia e da identidade norte-americana decorreu:",
        [
            "Da preservação fiel e sem alterações das instituições e hierarquias aristocráticas herdadas da Inglaterra monárquica.",
            "Da obediência cega dos cidadãos às bulas e encíclicas papais emitidas pelas autoridades católicas de Roma.",
            "Do confronto cotidiano repetido com a fronteira móvel selvagem, que forjou o individualismo, a energia prática e o igualitarismo.",
            "Da adoção dos sistemas comunitários tribais de posse da terra praticados pelas nações comanches e apaches.",
            "Do apoio financeiro contínuo concedido pelos imperadores da dinastia Qing da China para o desenvolvimento do Oeste."
        ],
        "C",
        "Turner sustentou que a experiência de desbravar a fronteira oeste transformou o europeu em americano, gerando individualismo, espírito prático e aversão ao controle estatal; historiadores modernos, contudo, apontam que Turner silenciou a violência do etnocídio indígena."
    ),
    # Q24 (D)
    (
        "Ao examinar a Marcha para o Oeste em 'Enterrem Meu Coração na Curva do Rio' (1970), Dee Brown desconstrói a historiografia triunfalista tradicional ao evidenciar que:",
        [
            "Os chefes guerreiros das grandes planícies possuíam armas atômicas fornecidas por navios mercantes alemães.",
            "As nações indígenas nativas recusavam qualquer tipo de acordo comercial pacífico com os comerciantes de peles franceses.",
            "A expansão pioneira ocorreu mediante a compra pacífica e voluntária de terras mediante contratos autenticados por juristas nativos.",
            "O governo norte-americano violou sistematicamente centenas de tratados solenes assim que recursos minerais ou terras férteis eram descobertos.",
            "Os pioneiros brancos adotaram os costumes religiosos indígenas e abandonaram a fé cristã em todo o litoral do Pacífico."
        ],
        "D",
        "Dee Brown expôs a história da conquista do Oeste sob a perspectiva das vítimas indígenas, demonstrando que Washington rasgava tratados de fronteira com regularidade brutal sempre que o avanço de ferrovias ou achados de ouro tornavam as terras cobiçadas."
    ),
    # Q25 (E)
    (
        "No caso jurídico histórico Worcester v. Georgia (1832), a Suprema Corte dos Estados Unidos, presidida pelo ministro John Marshall, decidiu que:",
        [
            "O presidente da república tinha poderes absolutos para confiscar as propriedades rurais de qualquer cidadão sem indenização.",
            "Todas as leis republicanas da União eram nulas caso contrariassem os decretos alfandegários da corte britânica.",
            "A escravidão africana estava automaticamente extinta em todos os territórios situados a oeste do Rio Mississippi.",
            "As companhias ferroviárias privadas possuíam o direito soberano de enforcar invasores sem processo judicial formal.",
            "A Nação Cherokee era uma comunidade política soberana e o estado da Geórgia não possuía autoridade jurídica sobre suas terras."
        ],
        "E",
        "John Marshall sentenciou que as tribos indígenas constituíam nações dependentes protegidas por tratados federais sobre as quais as leis estaduais não tinham força legal; o presidente Andrew Jackson, contudo, ignorou a decisão e executou a remoção forçada."
    ),
    # Q26 (A)
    (
        "O historiador Howard Zinn, em 'Uma História do Povo dos Estados Unidos' (1980), relaciona a eclosão da Guerra entre México e Estados Unidos (1846-1848) à dinâmica dos conflitos de classe internos ao argumentar que:",
        [
            "A guerra externa e o patriotismo inflamado funcionaram como artifício das elites dominantes para desviar a atenção popular das profundas divisões sociais e revoltas operárias domésticas.",
            "Os trabalhadores industriais de Nova York exigiram a invasão armada do território mexicano para fundar sindicatos operários socialistas nas montanhas de Monterrey.",
            "O conflito bélico foi uma conspiração militar arquitetada unicamente por sacerdotes católicos mexicanos que desejavam derrubar a república em seu próprio país.",
            "A liderança política do Norte desejava extinguir imediatamente todas as indústrias manufatureiras para transformar o país em uma sociedade de pastores artesãos.",
            "A guerra ocorreu em resposta à recusa das autoridades mexicanas em aceitar a importação de navios cargueiros franceses movidos a vapor."
        ],
        "A",
        "Howard Zinn demonstrou que a agressão expansionista contra o México serviu para unir artificialmente trabalhadores pobres e latifundiários sob o estandarte do nacionalismo ufanista, canalizando as tensões sociais internas para a conquista colonial além-fronteiras."
    ),
    # Q27 (B)
    (
        "A justificativa de guerra apresentada pelo presidente James K. Polk ao Congresso em 1846 — proclamando que o México havia 'derramado sangue americano em solo americano' — constituiu uma manobra política baseada em:",
        [
            "Fatos incontestáveis confirmados por uma comissão internacional de observadores da Organização das Nações Unidas.",
            "Uma provocação militar calculada, ao enviar tropas para uma área disputada entre os rios Nueces e Bravo para fabricar o pretexto belicoso.",
            "Uma invasão maciça de navios da marinha mexicana que desembarcaram milhares de soldados na capital Washington.",
            "Um ataque aéreo coordenado por balões de hidrogênio mexicanos sobre os quartéis da infantaria em Nova Orleans.",
            "Um complô secreto entre generais mexicanos e diplomatas da corte russa para tomar as minas de ferro da Pensilvânia."
        ],
        "B",
        "Polk ordenou intencionalmente que o general Zachary Taylor invadisse a faixa territorial contestada entre o Rio Nueces e o Rio Grande; o inevitável choque armado com patrulhas mexicanas forneceu o pretexto fabricado (casus belli) para a declaração de guerra."
    ),
    # Q28 (C)
    (
        "A anexação de vastos territórios mexicanos pelo Tratado de Guadalupe-Hidalgo (1848) reabriu com extrema virulência a crise política nacional nos Estados Unidos porque:",
        [
            "A população mexicana exigiu a imediata expulsão de todos os colonos industriais de volta para as ilhas da Grã-Bretanha.",
            "As novas províncias anexadas proibiram terminantemente a circulação de ferrovias e telégrafos elétricos em seus desertos.",
            "Reacendeu a disputa feroz entre os estados do Norte e do Sul sobre a extensão ou proibição da escravidão nos novos territórios incorporados.",
            "Os estados do litoral atlântico decidiram dissolver a marinha militar para evitar novos conflitos armados com a Espanha.",
            "O governo de Washington concordou em pagar indenizações bilionárias em barras de ouro para todos os banqueiros de Amsterdã."
        ],
        "C",
        "A incorporação de quase metade do México quebrou o frágil equilíbrio do Compromisso do Missouri (1820), acirrando o antagonismo entre o Norte livre e o Sul escravista pelo controle político das novas terras e conduzindo o país à Guerra Civil (1861-1865)."
    ),
    # Q29 (D)
    (
        "Durante a intervenção imperialista norte-americana na América Central e no Caribe no início do século XX, o termo pejorativo 'Repúblicas das Bananas' passou a designar países caracterizados por:",
        [
            "Economias agrárias socialistas autossuficientes administradas por conselhos de operários rurais sem contato externo.",
            "Estados industrializados modernos que lideravam as exportações globais de produtos siderúrgicos de alta precisão.",
            "Monarquias constitucionais parlamentares subordinadas exclusivamente às leis do tribunal internacional de Haia.",
            "Nações politicamente débeis e dependentes, governadas por oligarquias corruptas submissas aos interesses de corporações privadas como a United Fruit Company.",
            "Repúblicas teocráticas que utilizavam cascas de frutas tropicais como moeda fiduciária oficial de circulação interna."
        ],
        "D",
        "A expressão 'Repúblicas das Bananas' retrata as nações centro-americanas (Honduras, Guatemala, Nicarágua) cujos governos locais operavam como títeres das grandes corporações agrícolas dos EUA (como a United Fruit), respaldadas pelos fuzileiros navais."
    ),
    # Q30 (E)
    (
        "O impacto ecológico do extermínio dos bisões nas planícies centrais norte-americanas, acelerado na década de 1870, manifestou-se na:",
        [
            "Restauração imediata da cobertura vegetal nativa com a expansão de florestas tropicais úmidas no altiplano.",
            "Proliferação de rebanhos gigantescos de elefantes africanos trazidos para alimentar os operários ferroviários.",
            "Melhoria substancial na fertilidade do solo árido decorrente da ausência de pisoteio dos cascos dos animais.",
            "Extinção imediata de todas as pragas de gafanhotos e roedores que destruíam os trigais pioneiros.",
            "Desestruturação profunda dos ecossistemas de pradaria e na destruição das condições biológicas de reprodução social das nações indígenas caçadoras."
        ],
        "E",
        "O massacre sistemático dos bisões desequilibrou a cadeia alimentar das pradarias, facilitou a erosão do solo sob a monocultura do trigo e cumpriu seu objetivo político mais sinistro: arrancar das nações autóctones a possibilidade de subsistência autônoma."
    ),
    # Q31 (A)
    (
        "A diplomacia do Big Stick implementada por Theodore Roosevelt no mar do Caribe envolveu a prática rotineira de intervenções armadas para 'apreender alfândegas'. Essa medida tinha como objetivo primordial:",
        [
            "Garantir a arrecadação direta dos tributos aduaneiros dos países devedores para pagar pontualmente banqueiros e credores norte-americanos e europeus.",
            "Distribuir os recursos recolhidos nos portos para a fundação de hospitais públicos e universidades gratuitas para as populações caribenhas.",
            "Impedir que qualquer mercadoria manufaturada nos Estados Unidos fosse vendida para os consumidores locais da América Central.",
            "Confiscar as cargas de açúcar mascavo para entregá-las aos rebeldes cubanos que lutavam contra o domínio republicano.",
            "Exigir a conversão forçada de todos os funcionários portuários ao protestantismo luterano sob vigilância militar."
        ],
        "A",
        "Pelo Corolário Roosevelt, quando uma nação caribenha entrava em inadimplência com suas dívidas externas, fuzileiros navais ocupavam suas aduanas e recolhiam a renda dos impostos de importação para transferi-la diretamente aos bancos credores."
    ),
    # Q32 (B)
    (
        "A ideologia do progresso técnico-científico articulada ao Destino Manifesto concebia as inovações tecnológicas da época (como a ferrovia e o telégrafo) como:",
        [
            "Instrumentos demoníacos que deveriam ser banidos de todo o território continental para preservar a pureza das matas.",
            "Evidências materiais indiscutíveis da superioridade moral e civilizatória da cultura anglo-saxônica sobre as populações nativas.",
            "Tecnologias desenvolvidas originariamente pelos chefes cherokees e apropriadas indevidamente por inventores de Nova York.",
            "Armas bélicas obsoletas que enfraqueciam o poder defensivo dos Estados Unidos perante as armadas da América do Sul.",
            "Recursos perigosos que deveriam ser monopolizados exclusivamente pelas lideranças religiosas das reduções jesuíticas."
        ],
        "B",
        "O avanço dos trilhos e dos cabos telegráficos era celebrado pela propaganda expansionista como prova palpável do progresso civilizatório providencial, naturalizando a expulsão dos indígenas como o recuo inevitável da barbárie perante a técnica moderna."
    ),
    # Q33 (C)
    (
        "A concessão perpétua obtida pelos Estados Unidos sobre a Zona do Canal do Panamá em 1903 (Tratado Hay-Bunau-Varilla) garantiu a Washington:",
        [
            "O monopólio do plantio de cana-de-açúcar em toda a bacia hidrográfica do Rio Amazonas.",
            "A soberania sobre todas as ilhas oceânicas pertencentes à coroa da Noruega no mar Ártico.",
            "O controle militar, jurídico e estratégico indisputável sobre uma faixa de dez milhas de largura que ligava os dois oceanos.",
            "A transferência imediata de todas as fábricas têxteis da Inglaterra para a cidade portuária de Colón.",
            "O direito de confiscar a produção de petróleo de todos os poços da Patagônia chilena."
        ],
        "C",
        "O tratado assinado pelo governo recém-emancipado do Panamá concedeu aos EUA o controle soberano perpétuo sobre a faixa do canal interoceânico, permitindo a Washington erguer bases militares e controlar o tráfego naval estratégico global."
    ),
    # Q34 (D)
    (
        "A imprensa sensacionalista norte-americana do final do século XIX, liderada por William Randolph Hearst e Joseph Pulitzer, exerceu papel decisivo na eclosão da Guerra Hispano-Americana (1898) ao:",
        [
            "Defender o pacifismo irrestrito e a renúncia total ao uso de forças armadas além das fronteiras nacionais.",
            "Denunciar publicamente as atrocidades cometidas pelo exército norte-americano contra as nações indígenas do Oeste.",
            "Exigir a imediata devolução de todo o território anexado do México no Tratado de Guadalupe-Hidalgo.",
            "Inflamar o ódio popular contra a Espanha mediante reportagens ufanistas e acusações sem provas sobre a explosão do couraçado Maine.",
            "Propor a criação de uma aliança militar perpétua entre os Estados Unidos e as monarquias dinásticas absolutistas da Europa."
        ],
        "D",
        "A chamada 'imprensa amarela' (yellow journalism) explorou comercialmente a revolta cubana e culpou deliberadamente a Espanha pela explosão do USS Maine, manipulando o fervor nacionalista para arrastar a opinião pública para a guerra imperialista."
    ),
    # Q35 (E)
    (
        "A política indigenista norte-americana pós-Guerra Civil combinou o confinamento em reservas territoriais com programas sistemáticos de assimilação cultural compulsória. O principal instrumento dessa aculturação forçada foi:",
        [
            "A obrigatoriedade de serviço militar vitalício em marinhas mercantes que cruzavam o mar do Caribe.",
            "A distribuição de livros didáticos em línguas autóctones redigidos por chefes rebeldes de Little Bighorn.",
            "A proibição do ingresso de colonos brancos em qualquer estado fundado a oeste das montanhas Rochosas.",
            "A concessão de bolsas de estudo universitárias gratuitas para a totalidade dos jovens guerreiros apaches.",
            "O envio forçado de crianças indígenas para internatos federais distantes, onde eram proibidas de falar suas línguas e praticar suas tradições."
        ],
        "E",
        "Os internatos indígenas federais (como o Carlisle Indian Industrial School) operavam sob o lema racista 'mate o índio, salve o homem', arrancando crianças de seus clãs, cortando seus cabelos e proibindo seus idiomas ancestrais para aculturá-las."
    ),
    # Q36 (A)
    (
        "O conceito de 'Fronteira Móvel' na história dos Estados Unidos diferenciou-se radicalmente do conceito tradicional de fronteira vigente no continente europeu porque:",
        [
            "Enquanto na Europa a fronteira definia uma linha demarcatória fixa e juridicamente protegida entre Estados soberanos, nos EUA representava uma zona de transição em perpétua expansão para territórios considerados desabitados ou disponíveis.",
            "Nos Estados Unidos as fronteiras eram negociadas pacificamente a cada dez anos sob a supervisão do tribunal de Haia.",
            "Na Europa as fronteiras mudavam diariamente conforme a direção dos ventos marítimos do oceano Atlântico.",
            "Os estados norte-americanos mantinham exércitos permanentes com generais feudais patrulhando os limites entre condados.",
            "O governo de Washington recusava-se terminantemente a desenhar mapas topográficos de suas possessões continentais."
        ],
        "A",
        "A fronteira norte-americana era concebida como uma margem viva e móvel de avanço colonizador sobre a 'selva', desconsiderando os títulos e direitos dos povos nativos, em contraste com a fronteira rígida e linear entre nações europeias rivais."
    ),
    # Q37 (B)
    (
        "A transformação dos Estados Unidos em uma potência bioceânica na segunda metade do século XIX possibilitou à nação:",
        [
            "O isolamento econômico absoluto em relação ao restante do comércio marítimo do planeta.",
            "A projeção de sua força naval e comercial tanto sobre o Oceano Atlântico (em direção à Europa e Caribe) quanto sobre o Oceano Pacífico (em direção à Ásia e América Latina).",
            "A extinção de todos os portos fluviais da bacia do Mississippi em decorrência da navegação transpolar.",
            "O fechamento de suas fronteiras a qualquer fluxo de imigrantes provenientes da Europa Ocidental.",
            "A submissão de suas decisões alfandegárias aos ditames comerciais emitidos pelo Império Otomano."
        ],
        "B",
        "Ao alcançar o Pacífico com a anexação da Califórnia e Oregom, os EUA abriram rotas marítimas diretas para os mercados da Ásia (Japão, China, Filipinas), consolidando sua condição de superpotência marítima bioceânica."
    ),
    # Q38 (C)
    (
        "A reação dos povos hispânicos e das elites intelectuais latino-americanas à política do Big Stick e ao intervencionismo norte-americano expressou-se culturalmente em:",
        [
            "Um entusiasmo entusiástico pela anexação de todas as repúblicas hispano-americanas aos Estados Unidos.",
            "Na substituição do idioma espanhol pela língua inglesa em todas as academias literárias do continente.",
            "Obras e ensaios críticos de denúncia do imperialismo ianque, como o pensamento de José Martí em Cuba e o ensaio 'Ariel' de José Enrique Rodó.",
            "Na queima coletiva de todos os livros escolares que mencionassem os feitos dos libertadores Simón Bolívar e San Martín.",
            "Em petições formais enviadas ao parlamento britânico solicitando o retorno da colonização inglesa."
        ],
        "C",
        "Intelectuais latino-americanos reagiram vigorosamente à voracidade do imperialismo de Washington: José Martí alertou contra 'as garras do monstro' no norte, e José Enrique Rodó contrastou o espiritualismo hispânico com o utilitarismo materialista norte-americano."
    ),
    # Q39 (D)
    (
        "A doutrina do Destino Manifesto e o expansionismo territorial do século XIX deixaram marcas profundas na memória coletiva e nas relações internacionais contemporâneas ao:",
        [
            "Fazer com que o governo dos Estados Unidos renunciasse a qualquer presença militar em bases ultramarinas no mundo.",
            "Levar à unificação voluntária de todas as nações da América do Norte sob uma mesma assembleia legislativa indígena.",
            "Consolidar a crença de que os Estados Unidos possuem o direito de agir unilateralmente no cenário internacional como defensores globais da liberdade.",
            "Extinguir todas as reservas indígenas no território norte-americano e restaurar o nomadismo das pradarias.",
            "Provocar a devolução integral da Califórnia e do Texas à República do México com reparações em ouro."
        ],
        "D",
        "O excepcionalismo e o unilateralismo que marcaram invasões e intervenções da política externa dos EUA no século XX e XXI (Vietnã, Iraque, etc.) derivam diretamente da retórica messiânica de 'missão civilizadora' forjada no Destino Manifesto."
    ),
    # Q40 (E)
    (
        "A síntese entre o avanço ferroviário, o extermínio ecológico do bisão e a expulsão dos povos indígenas no Oeste norte-americano evidencia que a Marcha para o Oeste foi:",
        [
            "Um movimento romântico e espontâneo de famílias desarmadas que buscavam refúgio espiritual nas florestas.",
            "Um plano coordenado por líderes indígenas rebeldes para expulsar colonos pioneiros do litoral atlântico.",
            "Uma conspiração internacional de bancos suíços para desvalorizar a moeda em circulação na Europa.",
            "Uma iniciativa restrita a mineradores chineses que buscavam monopolizar o comércio do jade no Pacífico.",
            "Um projeto deliberado de modernização capitalista acelerada, operado pelo Estado e por corporações mediante a pilhagem violenta de terras e recursos."
        ],
        "E",
        "Longe dos mitos hollywoodianos do 'velho oeste', a marcha foi a expansão agressiva do capitalismo norte-americano, na qual o exército regular e grandes monopólios ferroviários atuaram em simbiose para desapossar brutalmente os povos nativos."
    )
]

diff_list = [
    # Q41 (A)
    (
        "Analise a famosa declaração do jornalista John L. O'Sullivan em 1845:\n\n'É o nosso destino manifesto espalharmo-nos pelo continente que a Providência Divina nos outorgou para o livre desenvolvimento de nossos milhões que anualmente se multiplicam.'\n(O'SULLIVAN, John L. Democratic Review, 1845).\n\nA partir da análise crítica do discurso expansionista e de seus desdobramentos sobre a formação territorial norte-americana, constata-se que a ideologia do Destino Manifesto:",
        [
            "Articulava o providencialismo religioso de matriz puritana a uma premissa de supremacia racial anglo-saxônica, fornecendo uma justificativa moral para desapossar as populações indígenas e guerrear contra o México.",
            "Consistia em uma proposta de reforma agrária inspirada no socialismo fabiano europeu, visando distribuir terras em proporções rigorosamente iguais entre colonos brancos, negros libertos e nativos.",
            "Pretendia convencer as lideranças políticas de Washington a devolver os territórios ultramarinos à coroa espanhola para preservar a pureza espiritual da república.",
            "Foi um movimento literário e filosófico estritamente desprovido de qualquer aplicação prática nas decisões geopolíticas ou militares do governo federal norte-americano.",
            "Defendia a criação de uma confederação pan-americana soberana, nos moldes do projeto bolivariano, sob a presidência rotativa de chefes cherokees e autoridades mexicanas."
        ],
        "A",
        "- **Etapa 1:** A declaração de O'Sullivan utiliza linguagem teológica e providencialista ('Providência Divina') para fundamentar a expansão geográfica como um dever moral inquestionável.\n- **Etapa 2:** O Destino Manifesto operava como instrumento de legitimação ideológica para a agressão bélica contra o México (1846-1848) e para a limpeza étnica das nações originárias, retratadas como obstáculos primitivos ao progresso da raça anglo-saxônica.\n- **Etapa 3:** A alternativa A identifica precisamente a confluência entre religiosidade calvinista, supremacia racial e imperialismo territorial; as outras opções sustentam socialismo fabiano precoce, pacificismo irreal ou união bolivariana descabida."
    ),
    # Q42 (B)
    (
        "Considere o trecho da mensagem anual do presidente James Monroe ao Congresso dos Estados Unidos em 1823:\n\n'Julgamos a ocasião propícia para asseverar, como um princípio que envolve os direitos e interesses dos Estados Unidos, que os continentes americanos, pela condição livre e independente que assumiram e mantêm, não devem ser daqui em diante considerados suscetíveis de futura colonização por qualquer potência europeia.'\n(MONROE, James. Mensagem ao Congresso, 2 dez. 1823).\n\nAo relacionar a Doutrina Monroe à geopolítica hemisférica do século XIX, conclui-se que:",
        [
            "O governo norte-americano assumiu o compromisso formal de prestar ajuda militar imediata a qualquer nação latino-americana ameaçada por conflitos de fronteira com seus vizinhos.",
            "A doutrina estabeleceu uma barreira diplomática à restauração colonial monárquica no continente, funcionando como pré-condição estratégica para assegurar a futura preponderância econômica e militar de Washington na América Latina.",
            "A iniciativa resultou de uma aliança secreta firmada entre os Estados Unidos e a Santa Aliança para repartir o comércio do Caribe em zonas de exclusividade mútua.",
            "O lema 'A América para os Americanos' pretendia estimular a imigração maciça de camponeses europeus para colonizar as províncias do interior da América Central.",
            "O anúncio presidencial provocou a imediata declaração de guerra conjunta de Portugal e Espanha contra a jovem república dos Estados Unidos no Atlântico Norte."
        ],
        "B",
        "- **Etapa 1:** A mensagem de Monroe reagia à conjuntura pós-Congresso de Viena (1815), onde a Santa Aliança ameaçava intervir militarmente para reconquistar as repúblicas hispano-americanas emancipadas.\n- **Etapa 2:** Ao proclamar a não-colonização e a não-intervenção das cortes europeias, os Estados Unidos não visavam defender desinteressadamente a soberania latino-americana, mas reservar o continente para sua própria área de influência e expansão mercantil.\n- **Etapa 3:** A alternativa B expressa com precisão a dupla face da doutrina (anti-europeia na forma e dominante no conteúdo); as demais formulam alianças conspiratórias com a Santa Aliança ou declarações bélicas inexistentes."
    ),
    # Q43 (C)
    (
        "Sobre o Homestead Act de 1862 e a política agrária norte-americana durante a Marcha para o Oeste, analise as afirmativas:\n\nI. A concessão gratuita de lotes de 160 acres destinava-se a incentivar a fixação de pequenos e médios proprietários agrícolas, fortalecendo a economia de trabalho familiar livre em oposição ao modelo latifundiário escravista sulista.\nII. A distribuição de terras públicas ocorreu sem o uso de força militar ou do deslocamento de povos originários, uma vez que as Grandes Planícies eram áreas completamente desprovidas de povoamento humano autóctone.\nIII. A legislação agrária atraiu levas massivas de imigrantes europeus (alemães, escandinavos, irlandeses), impulsionando a produção cerealífera e a consolidação do mercado consumidor interno integrado pelas ferrovias.\n\nEstá correto o que se afirma em:",
        [
            "I, apenas.",
            "II, apenas.",
            "I e III, apenas.",
            "II e III, apenas.",
            "I, II e III."
        ],
        "C",
        "- **Etapa 1:** A afirmativa I é verdadeira: o Homestead Act de 1862 (aprovado durante a Guerra de Secessão) visava expandir o modelo do 'free soil' (trabalho livre familiar) contra o latifúndio escravista dos estados sulistas rebelados.\n- **Etapa 2:** A afirmativa II é falsa: as Grandes Planícies eram densamente habitadas por nações nativas soberanas (Sioux, Cheyennes, Arapahos), que foram violentamente massacradas e despojadas pelo exército para liberar terras aos colonos.\n- **Etapa 3:** A afirmativa III é verdadeira: a promessa de terra gratuita atraiu milhões de imigrantes europeus pobres, catapultando a produção agrícola e integrando as planícies às ferrovias transcontinentais. Logo, apenas I e III estão corretas."
    ),
    # Q44 (D)
    (
        "Leia o relato histórico sobre a resistência indígena nas Grandes Planícies:\n\n'Os generais em Washington sabiam que os guerreiros Sioux não seriam derrotados nas pradarias enquanto pudessem caçar. Por isso, a ordem aos soldados e aos caçadores de ferrovias era clara: matem todos os bisões que puderem. Cada carcaça apodrecendo na terra é um índio a menos no caminho dos trilhos.'\n(BROWN, Dee. Enterrem Meu Coração na Curva do Rio. Adaptado).\n\nO abate planejado dos bisões constituiu uma tática de guerra de contrainsurgência que se caracterizou por:",
        [
            "Promover o equilíbrio ecológico das pastagens naturais para permitir o plantio intensivo de canaviais açucareiros irrigados.",
            "Exportar carne nobre desidratada para combater epidemias de cólera entre os operários fabris das cidades britânicas.",
            "Atender a tratados de cooperação ambiental firmados conjuntamente entre chefes comanches e ministros da marinha francesa.",
            "Destruir a base ecológica e alimentar fundamental da sociedade nômade indígena, provocando a fome massiva para coagir as tribos à rendição incondicional.",
            "Substituir o consumo de carne vermelha por farinhas de peixe marinho trazidas das feitorias mercantis do Alasca."
        ],
        "D",
        "- **Etapa 1:** As nações das Grandes Planícies dependiam do bisão para quase todas as esferas de sua vida material: carne para alimentação, peles para vestuário e confecção de tendas (tipis) e tendões para arcos.\n- **Etapa 2:** Conscientes dessa dependência, o governo e as ferrovias organizaram a matança de milhões de espécimes, conduzindo a população de bisões de mais de 30 milhões para poucas centenas de indivíduos em poucas décadas.\n- **Etapa 3:** A alternativa D aponta com precisão o caráter de guerra biológica e ecológica voltada à submissão forçada das nações nativas pela fome; as outras alternativas inventam exportações humanitárias ou motivos ambientais falsos."
    ),
    # Q45 (E)
    (
        "A análise iconográfica da pintura 'American Progress' (1872), de John Gast, revela como a arte visual do século XIX operava como dispositivo ideológico do Destino Manifesto. Ao representar o contraste lumínico e espacial entre o Leste e o Oeste, a obra:",
        [
            "Denuncia a ganância dos banqueiros nova-iorquinos que destruíam a harmonia paradisíaca e sustentável dos povos autóctones.",
            "Glorifica o regresso do homem branco a um estado de comunhão primitiva com a natureza, abandonando as ferrovias e fábricas de fumaça.",
            "Demonstra que o avanço imperialista norte-americano esteve subordinado aos preceitos da doutrina pacifista elaborada por mestres budistas.",
            "Comprova que o governo dos Estados Unidos pretendia congelar o avanço territorial nas margens orientais do Rio Mississippi.",
            "Naturaliza o etnocídio indígena e a conquista territorial como a marcha inevitável, serena e harmônica da 'Luz da Civilização' sobre a 'Escuridão da Selvageria'."
        ],
        "E",
        "- **Etapa 1:** Na pintura de Gast, o Leste luminoso, povoado por cidades portuárias, ferrovias e pontes, opõe-se ao Oeste sombrio e tempestuoso, onde animais selvagens e indígenas nus fogem apavorados.\n- **Etapa 2:** No centro flutua a deusa Colúmbia, serena e monumental, trazendo um livro escolar e fios de telégrafo, simbolizando que a expansão não era uma agressão violenta de Estado, mas um triunfo radiante do progresso civilizatório providencial.\n- **Etapa 3:** A alternativa E sintetiza perfeitamente a função ideológica da imagem na naturalização do etnocídio; as demais opções atribuem à obra um tom crítico ou pacifista inexistente."
    ),
    # Q46 (A)
    (
        "A Guerra Mexicano-Americana (1846-1848) resultou na assinatura do Tratado de Guadalupe-Hidalgo, cujos desdobramentos redefiniram as relações geopolíticas continentais. Dentre os efeitos estruturais desse tratado, destaca-se:",
        [
            "A incorporação de mais da metade do território mexicano aos EUA, permitindo a Washington transformar-se em uma potência bioceânica voltada para a Ásia e o Caribe, ao passo que desestabilizou o equilíbrio político interno sobre a expansão da escravidão.",
            "O fortalecimento da soberania militar do governo mexicano, que utilizou a indenização financeira para invadir e reconquistar o território da Louisiana.",
            "O estabelecimento de uma zona de livre circulação de pessoas e mercadorias sem passaporte em toda a fronteira do Rio Bravo.",
            "A unificação monetária entre as moedas de prata mexicanas e as libras esterlinas britânicas para eliminar as alfândegas portuárias.",
            "A devolução definitiva do Texas aos herdeiros legítimos da nobreza asteca com aval dos tribunais de justiça de Madri."
        ],
        "A",
        "- **Etapa 1:** Pelo Tratado de Guadalupe-Hidalgo (1848), o México perdeu cerca de 55% de seu território (Califórnia, Novo México, Arizona, Utah, Nevada, partes de Colorado e Wyoming) por 15 milhões de dólares.\n- **Etapa 2:** A anexação da Alta Califórnia abriu a costa do Pacífico para a navegação transoceânica rumo ao Oriente; ao mesmo tempo, a discussão sobre o estatuto escravista dessas terras desarticulou o sistema político e antecipou a Guerra de Secessão.\n- **Etapa 3:** A alternativa A expressa com precisão a dimensão bioceânica e a crise política interna; as opções B, C, D e E contêm cenários contrários aos fatos documentados."
    ),
    # Q47 (B)
    (
        "Em 1904, o presidente Theodore Roosevelt anunciou perante o Congresso o chamado 'Corolário Roosevelt' à Doutrina Monroe. Essa reelaboração doutrinária representou:",
        [
            "A retirada total de todas as tropas navais norte-americanas do mar do Caribe para respeitar a autodeterminação das pequenas repúblicas insulares.",
            "A autoproclamação dos Estados Unidos como um 'poder de polícia internacional' no hemisfério ocidental, arrogando-se o direito de intervir militarmente em qualquer país latino-americano com problemas fiscais ou instabilidade interna.",
            "A proposta de doação perpétua das ilhas de Porto Rico e Guam para a recém-fundada Liga das Nações com sede na Europa.",
            "O reconhecimento da supremacia das cortes de justiça espanholas para mediar conflitos mercantis no golfo do México.",
            "A condenação categórica do uso de canhoneiras e fuzileiros navais para proteger empréstimos contraídos com bancos privados de Wall Street."
        ],
        "B",
        "- **Etapa 1:** A Doutrina Monroe original (1823) falava em barrar a intervenção europeia na América. O Corolário Roosevelt (1904) deu um passo imperialista agressivo adiante.\n- **Etapa 2:** Roosevelt declarou que a 'frouxidão crônica' ou inadimplência de países latino-americanos exigia a intervenção preventiva dos EUA como 'poder de polícia internacional' ('police power'), justificando invasões militares para tomar alfândegas e assegurar pagamentos a credores.\n- **Etapa 3:** A alternativa B define fielmente o Corolário Roosevelt; as demais propõem retiradas militares pacíficas ou renúncias imperiais incompatíveis com a era do Big Stick."
    ),
    # Q48 (C)
    (
        "A criação da República do Panamá em 1903 e a posterior construção do Canal do Panamá constituem um caso clássico da diplomacia imperialista norte-americana do início do século XX. O processo caracterizou-se por:",
        [
            "Uma consulta democrática ampla e irrestrita a todos os povos camponeses da América do Sul realizada sob a mediação do Papa Leão XIII.",
            "A defesa militar desinteressada da integridade territorial da República da Colômbia contra piratas franceses que operavam no Caribe.",
            "O apoio militar e logístico ostensivo dos EUA à insurreição separatista panamenha contra a Colômbia, após o parlamento colombiano recusar a cessão da soberania sobre o istmo aos norte-americanos.",
            "A compra negociada pacificamente do istmo de Bogotá por meio da entrega de locomotivas e carruagens a vapor inglesas.",
            "A renúncia expressa do governo de Washington a qualquer privilégio militar ou alfandegário na hidrovia que ligava os dois oceanos."
        ],
        "C",
        "- **Etapa 1:** Em 1903, o Senado da Colômbia rejeitou o Tratado Herrán-Hay, que concedia aos EUA a faixa para o canal, por considerar a cessão de soberania humilhante.\n- **Etapa 2:** Em resposta imediata, Theodore Roosevelt patrocinou a revolta separatista de uma oligarquia local no Panamá e despachou navios de guerra para bloquear qualquer reação militar das tropas colombianas.\n- **Etapa 3:** Reconhecida a independência panamenha em dias, assinou-se o Tratado Hay-Bunau-Varilla com a concessão perpétua da Zona do Canal aos EUA. A alternativa C resume esse processo histórico com exatidão."
    ),
    # Q49 (D)
    (
        "A historiografia crítica contemporânea (como a representada por Patricia Nelson Limerick em 'The Legacy of Conquest') contesta a clássica 'Tese da Fronteira' de Frederick Jackson Turner (1893). A contestação fundamenta-se principalmente no argumento de que Turner:",
        [
            "Subestimou o papel da cavalaria imperial britânica na pacificação e no cultivo de cereais no vale do Rio Ohio.",
            "Superestimou a influência dos pensadores iluministas franceses na elaboração das constituições dos estados pioneiros do Oeste.",
            "Atribuiu excessiva importância às alianças militares forjadas entre mineiros da Califórnia e armadores do porto de Lisboa.",
            "Silenciou deliberadamente a violência da conquista militar colonial, o genocídio indígena, a espoliação territorial de camponeses mexicanos e a exploração de imigrantes chineses nas ferrovias.",
            "Afirmou erroneamente que a expansão em direção ao Pacífico dependeu de capitais fornecidos exclusivamente por bancos da corte imperial da Rússia."
        ],
        "D",
        "- **Etapa 1:** Frederick Jackson Turner celebrou a fronteira como cadinho da democracia, do individualismo viril e do rejuvenescimento institucional do homem branco norte-americano.\n- **Etapa 2:** A 'New Western History' de historiadores como Limerick demonstrou que a narrativa de Turner foi um mito eurocêntrico que apagou as vítimas do processo: o massacre das populações nativas, a anexação forçada de terras mexicanas e a brutal exploração de operários chineses que construíram os trilhos transcontinentais.\n- **Etapa 3:** A alternativa D condensa os pontos centrais da revisão historiográfica contemporânea; as outras opções trazem suposições anacrônicas ou fictícias."
    ),
    # Q50 (E)
    (
        "A atuação das grandes corporações transnacionais norte-americanas na América Central durante as primeiras décadas do século XX (com destaque para a United Fruit Company) esteve intrinsecamente articulada à intervenção militar dos Fuzileiros Navais (Marines). Essa articulação caracterizou-se por:",
        [
            "Empenho conjunto do governo de Washington e das empresas em promover a reforma agrária popular e a distribuição gratuita de títulos de posse da terra aos camponeses locais.",
            "Proibição imposta pelo Departamento de Estado dos EUA ao uso de força bélica para solucionar disputas tributárias envolvendo empresas norte-americanas no exterior.",
            "Subordinação das diretrizes de segurança nacional dos EUA às decisões autônomas emitidas pelas confederações sindicais dos trabalhadores da América Central.",
            "Compromisso assumido pelas companhias agrícolas de pagar os mais altos salários industriais do mundo para todos os colhedores de frutas caribenhos.",
            "Uso rotineiro das forças armadas dos EUA para depor governos locais nacionalistas, reprimir greves de trabalhadores agrícolas e garantir monopólios de terras, isenções tributárias e lucros vultosos para as empresas."
        ],
        "E",
        "- **Etapa 1:** As operações da United Fruit Company na América Central baseavam-se no controle de vastos latifúndios, no monopólio de ferrovias e portos e em regimes de trabalho com baixíssima remuneração.\n- **Etapa 2:** Sempre que um líder político local ameaçava taxar as empresas, rever concessões ou apoiar sindicatos operários, Washington enviava fuzileiros navais para derrubar o governo ou impor ditaduras aliadas submissas.\n- **Etapa 3:** A alternativa E descreve fielmente a engrenagem político-militar do imperialismo do Big Stick na América Central; as demais apresentam hipóteses antagônicas à realidade documental."
    ),
    # Q51 (A)
    (
        "Leia o trecho da decisão do Chefe de Justiça John Marshall no processo Worcester v. Georgia (1832):\n\n'A nação Cherokee é uma comunidade distinta, que ocupa seu próprio território, com limites rigorosamente delimitados, na qual as leis da Geórgia não têm força alguma, e que os cidadãos da Geórgia não têm nenhum direito de adentrar sem o consentimento dos próprios Cherokees ou em conformidade com tratados.'\n(MARSHALL, John. Worcester v. Georgia, 1832).\n\nA reação do presidente Andrew Jackson a esse veredito constitucional evidencia:",
        [
            "O desrespeito frontal do poder executivo às decisões da Suprema Corte para atender aos interesses da expansão agrária e à voracidade dos especuladores de terras brancos.",
            "A concordância plena do presidente que ordenou a prisão imediata dos colonos brancos invasores para devolver o território aos caciques locais.",
            "A renúncia coletiva de todos os ministros do tribunal que se recusaram a julgar matérias referentes ao estatuto das terras indígenas.",
            "A submissão voluntária do governo da Geórgia à autoridade militar britânica para garantir a autonomia da Nação Cherokee.",
            "A extinção do exército federal regular para criar uma força policial comunitária chefiada por delegados indígenas bilíngues."
        ],
        "A",
        "- **Etapa 1:** A sentença do ministro John Marshall reconheceu expressamente a soberania territorial e jurídica da Nação Cherokee contra a legislação usurpadora do estado da Geórgia.\n- **Etapa 2:** A resposta de Andrew Jackson ('John Marshall tomou sua decisão; agora que ele vá lá e a execute!') revelou o autoritarismo do executivo em ignorar a constituição para forçar a remoção violenta e entregar terras ricas em ouro a fazendeiros brancos.\n- **Etapa 3:** A alternativa A formula perfeitamente a ruptura entre executivo e judiciário para consumar o desapossamento nativo; as demais opções inventam obediências pacíficas ou medidas anacrônicas."
    ),
    # Q52 (B)
    (
        "O impacto da expansão territorial norte-americana sobre a diversidade cultural e linguística dos povos nativos das Grandes Planícies resultou:",
        [
            "No florescimento de mais de quinhentas novas línguas autóctones protegidas por programas federais de rádio e imprensa bilíngue.",
            "Na dizimação demográfica aterradora, na fragmentação violenta das estruturas comunitárias e no desaparecimento ou sufocamento de dezenas de idiomas ancestrais.",
            "Na adoção unânime do latim clássico como idioma litúrgico obrigatório de todas as aldeias confessionais do oeste.",
            "No enriquecimento cultural dos povos comanches que passaram a monopolizar as fábricas de papel-moeda e títulos da dívida pública em Chicago.",
            "Na renúncia de todos os pioneiros brancos ao uso do inglês para adotar os dialetos sioux nos debates do Congresso federal."
        ],
        "B",
        "- **Etapa 1:** As guerras de extermínio, a destruição do meio ecológico e as epidemias causadas pela colonização reduziram a população indígena norte-americana em mais de 90% em relação ao período pré-colombiano.\n- **Etapa 2:** A imposição do confinamento em reservas áridas e a ação repressiva dos internatos de aculturação golpearam de morte a transmissão oral de cosmologias, rituais e línguas dezenas de etnias nativas.\n- **Etapa 3:** A alternativa B reconhece a tragédia demográfica e linguística provocada pela expansão; as demais opções criam fantasias linguísticas absurdas."
    ),
    # Q53 (C)
    (
        "A política do Big Stick no Caribe e a intervenção em Cuba (1898-1901) marcaram uma transformação conceitual decisiva no direito de soberania na América Latina. Essa mudança traduziu-se na imposição de uma soberania limitada, caracterizada por:",
        [
            "Direito de todos os países latino-americanos de possuírem bases militares armadas na orla costeira da Flórida e da Virgínia.",
            "Obrigatoriedade de que todos os juízes federais norte-americanos fossem sabatinados e aprovados pelo Senado da República de Cuba.",
            "Tutelagem jurídica e militar direta por Washington, que arrogava o direito legal de intervir nos assuntos internos dos Estados vizinhos para proteger capitais privados.",
            "Adoção de cláusulas constitucionais que proibiam qualquer investimento econômico estrangeiro nos setores de energia e mineração.",
            "Restituição de todas as terras expropriadas às antigas comunidades indígenas que habitavam as ilhas do Caribe antes de 1492."
        ],
        "C",
        "- **Etapa 1:** O modelo imposto a Cuba com a Emenda Platt (1901) e estendido à América Central pelo Corolário Roosevelt não permitia soberania plena aos vizinhos do sul.\n- **Etapa 2:** Esses países mantinham governos formalmente nacionais, mas desprovidos de autodeterminação real: Washington reservava-se o direito tutelar de vetar alianças diplomáticas, ocupar alfândegas e despachar tropas navais para sufocar medidas contrárias aos seus bancos.\n- **Etapa 3:** A alternativa C define com precisão o conceito de 'soberania limitada' ou protetorado imperial; as demais opções trazem reciprocidades inexistentes na ordem imperialista."
    ),
    # Q54 (D)
    (
        "Ao examinar a expansão norte-americana para o Oeste, o historiador Richard White aponta que o Homestead Act e as ferrovias transcontinentais operaram como dois braços de uma mesma engrenagem corporativa do Estado. Essa relação manifestou-se no fato de que:",
        [
            "As companhias ferroviárias operavam como instituições de caridade religiosa sem fins lucrativos que distribuíam passagens gratuitas a trabalhadores rurais.",
            "O governo federal concedeu subsídios financeiros colossais e dezenas de milhões de acres de terras públicas às empresas ferroviárias, que lucravam tanto com o frete de escoamento agrícola quanto com a especulação imobiliária de lotes ao longo dos trilhos.",
            "Os pioneiros agrícolas recusavam terminantemente utilizar os comboios ferroviários, preferindo transportar milhões de sacas de trigo em carruagens puxadas por bois.",
            "A malha ferroviária foi construída unicamente por generais reformados da cavalaria que recusavam o emprego de operários imigrantes assalariados.",
            "As ferrovias foram privatizadas pelo parlamento mexicano para impedir a circulação de produtos industriais norte-americanos no Oceano Pacífico."
        ],
        "D",
        "- **Etapa 1:** A construção da ferrovia transcontinental não foi obra exclusiva da iniciativa privada puramente de mercado, mas de gigantescos favores e subsídios estatais (Pacific Railway Act de 1862).\n- **Etapa 2:** O governo federal cedeu faixas de 20 a 40 milhas de terras públicas gratuitas a cada milha de trilho assentado; as companhias vendiam essas terras a colonos atraídos pelo Homestead Act e monopolizavam o frete de suas colheitas.\n- **Etapa 3:** A alternativa D retrata realisticamente essa aliança entre poder estatal, especulação imobiliária e monopólio logístico; as outras alternativas falseiam o modelo empresarial das ferrovias."
    ),
    # Q55 (E)
    (
        "A resistência apache chefiada pelo lendário líder Gerônimo nos desertos do sudoeste norte-americano, estendendo-se até sua rendição final em 1886, demonstrou:",
        [
            "A facilidade do exército federal em derrotar tropas indígenas nos relevos montanhosos e desérticos sem o uso de guias e batedores nativos.",
            "A passividade absoluta dos povos do deserto que entregaram voluntariamente seus cavalos e fuzis aos delegados da Coroa da Espanha.",
            "A capacidade dos apaches de comprar navios couraçados blindados para bloquear os portos marítimos do Golfo do México.",
            "O desinteresse total do governo de Washington na exploração de minérios de cobre e prata nas terras do território do Arizona.",
            "A capacidade extraordinária de adaptação geográfica e guerra de guerrilha assimétrica dos guerreiros apaches perante forças armadas convencionais vastamente superiores em número e poder de fogo."
        ],
        "E",
        "- **Etapa 1:** Os apaches (Chiricahuas e outros bandos), liderados por guerreiros como Gerônimo e Cochise, dominavam como ninguém o relevo acidentado e a aridez do deserto do sudoeste.\n- **Etapa 2:** Com contingentes minúsculos de algumas dezenas de homens e mulheres, Gerônimo manteve em xeque milhares de soldados regulares do exército dos EUA e do México por mais de uma década, utilizando táticas de guerrilha relâmpago, camuflagem e grande mobilidade.\n- **Etapa 3:** A alternativa E sintetiza o caráter assimétrico e heróico dessa resistência guerrilheira no deserto; as outras alternativas falseiam a facilidade do combate ou inventam armadas navais."
    ),
    # Q56 (A)
    (
        "A relação entre a ideologia do Destino Manifesto e o racismo científico que floresceu no pensamento ocidental da segunda metade do século XIX manifestou-se na:",
        [
            "Hierarquização biológica e moral das raças humanas, que classificava os povos indígenas e os hispânicos mestiços como 'inferiores' ou 'degenerados', legitimando a conquista e o desapossamento de suas terras em nome da superioridade evolutiva anglo-saxônica.",
            "Defesa fervorosa da miscigenação biológica como a única via possível para o aprimoramento cultural da sociedade republicana americana.",
            "Convicção de que todas as civilizações do globo compartilhavam o mesmo grau de avanço moral e deveriam possuir parcelas idênticas do solo do planeta.",
            "Exaltação das tradições comunitárias das nações algonquinas como o modelo ético supremo a ser adotado pelas cortes de justiça de Washington.",
            "Proibição absoluta imposta pela comunidade científica de aplicar teorias evolucionistas ou darwinistas sociais aos fenômenos políticos e coloniais."
        ],
        "A",
        "- **Etapa 1:** O Destino Manifesto alimentou-se das teorias pseudocientíficas do darwinismo social e do racismo poligenista do século XIX, que concebiam a história humana como uma luta entre 'raças superiores' e 'raças inferiores'.\n- **Etapa 2:** Sob esse prisma, o recuo e o extermínio de nativos e a pilhagem territorial de mexicanos eram vistos não como atos cruéis de roubo e violência, mas como a aplicação natural das leis da biologia e da civilização moderna.\n- **Etapa 3:** A alternativa A formula perfeitamente essa conexão entre racismo científico e justificativa imperialista; as demais alternativas propõem fraternidades raciais ou condenações científicas inverídicas na época."
    ),
    # Q57 (B)
    (
        "O impacto da conquista do Oeste e da expansão ultramarina sobre a identidade nacional norte-americana traduziu-se na consolidação do mito do 'excepcionalismo americano'. Esse mito sustenta que:",
        [
            "Os Estados Unidos são uma nação comum, submetida às mesmas leis e fragilidades dinásticas dos pequenos reinos feudais da Europa Central.",
            "A nação norte-americana possui um caráter singular e superior na história universal, dotada de uma missão redentora de levar a liberdade, a democracia e o livre mercado a todos os cantos do planeta.",
            "O povo norte-americano deve renunciar à soberania de suas fronteiras para integrá-las a um governo mundial sediado no continente africano.",
            "A sociedade dos EUA caracterizou-se pela ausência de qualquer ambição de lucro mercantil ou de poder bélico ao longo de sua história.",
            "As instituições republicanas da União devem ser periodicamente submetidas à revisão jurídica das cortes imperiais da Áustria e da Prússia."
        ],
        "B",
        "- **Etapa 1:** O 'excepcionalismo americano' é uma das matrizes ideológicas centrais da cultura política dos Estados Unidos, enraizada na tradição puritana e coroada pelo Destino Manifesto e pela Marcha para o Oeste.\n- **Etapa 2:** Esse conceito postula que os EUA não são um império expansionista comum impulsionado por apetites materiais mesquinhos, mas um experimento de liberdade moralmente superior a todas as outras nações, autorizado a tutelar o mundo.\n- **Etapa 3:** A alternativa B expressa com precisão a tese do excepcionalismo; as demais alternativas contêm negações anacrônicas da soberania ou noções pacifistas falsas."
    ),
    # Q58 (C)
    (
        "Considere a análise historiográfica sobre a transição do capitalismo concorrencial para o capitalismo monopolista nos Estados Unidos no final do século XIX:\n\n'A fronteira de terras gratuitas no Oeste encerrou-se por volta de 1890. Quase simultaneamente, a concentração colossal de capital nos grandes trustes industriais e financeiros do Nordeste atingiu níveis de superprodução sem precedentes. As fronteiras do mercado precisavam agora transbordar os limites continentais.'\n(CARNES, Mark C.; GARRATY, John A. The American Nation. Adaptado).\n\nA correlação entre o fechamento da fronteira continental e a virada imperialista ultramarina de 1898 evidencia que:",
        [
            "O imperialismo norte-americano foi uma decisão exclusivamente militar de generais isolados que agiram sem o apoio dos grandes banqueiros e industriais.",
            "A conquista de colônias nas Filipinas e no Caribe ocorreu para reintroduzir a agricultura de subsistência manual em detrimento das fábricas automatizadas.",
            "O imperialismo externo decorreu das necessidades estruturais de escoamento de mercadorias excedentes e exportação de capitais de uma economia monopolista que havia esgotado as fronteiras de expansão agrária interna.",
            "A indústria dos EUA havia falido completamente em 1890, forçando o governo a buscar trigo e carvão nos portos da Espanha e de Portugal.",
            "As guerras de 1898 foram travadas unicamente para garantir a preservação ambiental das florestas tropicais de Cuba e de Porto Rico."
        ],
        "C",
        "- **Etapa 1:** O relatório do Censo dos EUA de 1890 constatou oficialmente que a linha de fronteira aberta no Oeste havia deixado de existir.\n- **Etapa 2:** Coincidindo com a consolidação dos mega-trustes (Standard Oil, Carnegie Steel, J.P. Morgan), a superprodução interna demandava mercados consumidores protegidos, rotas de abastecimento e bases navais no Caribe e no Pacífico (Havaí, Guam, Filipinas).\n- **Etapa 3:** A alternativa C vincula corretamente as dinâmicas da economia monopolista ao impulso imperialista ultramarino; as outras alternativas desvinculam economia de política ou aventam falências absurdas."
    ),
    # Q59 (D)
    (
        "A expansão territorial e a projeção geopolítica dos Estados Unidos no século XIX — da Doutrina Monroe (1823) ao Big Stick (1904) — expressam a construção de uma hegemonia que redefiniu o continente americano. Em perspectiva sintética, esse processo caracterizou-se pela combinação contínua entre:",
        [
            "Distribuição igualitária de recursos financeiros a todos os povos nativos e desarmamento geral de frotas navais mercantes.",
            "Defesa desinteressada do pacifismo universal e repúdio categórico a qualquer forma de lucro obtido por meio de guerras ou conquistas bélicas.",
            "Subordinação incondicional da política de Washington às bulas emitidas pelos bispos do Vaticano e às resoluções dos parlamentos da Europa.",
            "Retórica moral messiânica (Destino Manifesto, tutela republicana) e pragmatismo bélico impiedoso (anexação do território mexicano, etnocídio indígena e intervenções armadas no Caribe).",
            "Tentativas frustradas de restaurar as dinastias monárquicas no México e na América Central sob o comando de príncipes austríacos."
        ],
        "D",
        "- **Etapa 1:** Ao longo do século XIX, a política externa norte-americana construiu uma poderosa carapaça moral e religiosa para suas ações de força: falava-se em levar a liberdade, o progresso, a república e a civilização de Deus a povos menos afortunados.\n- **Etapa 2:** Sob essa fachada ideológica altruísta, a prática material foi de agressão bélica contínua: espoliação de mais de metade do México, genocídio dos povos originários e ocupação colonial de portos, ilhas e canais estratégicos.\n- **Etapa 3:** A alternativa D condensa magistralmente a simbiose entre retórica messiânica justificadora e prática imperial predatória; as outras opções trazem pacifismos irreais ou subordinações monárquicas incompatíveis com os fatos."
    ),
    # Q60 (E)
    (
        "A célebre frase do ditado popular mexicano — 'Pobre México: tão longe de Deus e tão perto dos Estados Unidos' — sintetiza o trauma histórico gerado pela perda de mais de metade de seu território na guerra de 1846-1848. Do ponto de vista da memória histórica e das relações bilaterais, esse sentimento expressa:",
        [
            "O agradecimento da população mexicana pela transferência de terras desérticas e estéreis para os colonos industriais do Norte.",
            "A constatação de que a República do México obteve lucros financeiros superiores ao custo da guerra mediante a indenização de quinze milhões de dólares.",
            "A celebração da aliança militar perpétua que permitiu aos generais mexicanos governarem o estado da Califórnia por mais de meio século.",
            "A concordância plena com as teorias raciais anglo-saxônicas que afirmavam a inferioridade da cultura hispânica e indígena mesoamericana.",
            "A dor e a vulnerabilidade geopolítica permanente de uma nação vizinha mutilada pelo poder militar expansionista de uma superpotência imperial vizinha."
        ],
        "E",
        "- **Etapa 1:** A perda de territórios gigantescos como a Califórnia e o Novo México no Tratado de Guadalupe-Hidalgo golpeou profundamente a soberania, a economia e a identidade nacional da jovem república mexicana.\n- **Etapa 2:** O ditado popular reflete o sentimento de assimetria profunda de forças e a constante sombra de vulnerabilidade histórica diante do expansionismo intervencionista do gigante do Norte ao longo dos séculos XIX e XX.\n- **Etapa 3:** A alternativa E expressa com rigor historiográfico a memória do trauma da mutilação territorial e a assimetria geopolítica duradoura; as alternativas A, B, C e D desvirtuam o sentido da máxima popular com gratidões ou subserviências falsas."
    )
]

def generate_full_markdown():
    lines = []
    lines.append("---")
    lines.append('série: "Ensino Médio"')
    lines.append('disciplina: "História"')
    lines.append('objeto_de_conhecimento: "A Expansão Continental e a Projeção Hemisférica dos Estados Unidos: A Doutrina Monroe (1823: \'A América para os Americanos\') e o Afastamento das Potências Europeias; A Ideologia do Destino Manifesto (A Convicção Religiosa de que os Anglo-Saxões foram Escolhidos por Deus para Dominar o Continente de Costa a Costa); A Marcha para o Oeste: O Extermínio e Confinamento das Nações Indígenas Nativas em Reservas; A Guerra Mexicano-Americana (1846-1848) e a Anexação de Mais da Metade do Território do México (Tratado de Guadalupe-Hidalgo); A Doutrina do Big Stick no Caribe."')
    lines.append('ebook_fonte: "em-his-c28-imperialismo-norte-americano-seculo-xix-destino-manifesto-monroe.md"')
    lines.append('habilidades: "EM13CHS102, EM13CHS201, EM13CHS204, EM13CHS206"')
    lines.append("total_exercicios: 60")
    lines.append("distribuicao:")
    lines.append("  basico: 20")
    lines.append("  intermediario: 20")
    lines.append("  dificil: 20")
    lines.append("---")
    lines.append("")
    lines.append("# Exercícios: O Imperialismo Norte-Americano no Século XIX: Marcha para o Oeste, Destino Manifesto e Doutrina Monroe")
    lines.append("")
    
    letras = ["a", "b", "c", "d", "e"]
    habs = ["EM13CHS102", "EM13CHS201", "EM13CHS204", "EM13CHS206"]
    slug_objeto = "imperialismo-norte-americano-destino-manifesto-monroe"
    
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
        lines.append(resol)
        lines.append("")
        
    # Referências
    lines.append("## Referências")
    lines.append("")
    lines.append("- BROWN, Dee. *Enterrem Meu Coração na Curva do Rio: Uma História Indígena do Oeste Americano*. Porto Alegre: L&PM, 2003.")
    lines.append("- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular: Etapa Ensino Médio*. Brasília: MEC, 2018.")
    lines.append("- CARNES, Mark C.; GARRATY, John A. *The American Nation: A History of the United States*. Nova York: Pearson, 2012.")
    lines.append("- GADDIS, John Lewis. *Surprise, Security, and the American Experience*. Cambridge: Harvard University Press, 2004.")
    lines.append("- LIMERICK, Patricia Nelson. *The Legacy of Conquest: The Unbroken Past of the American West*. Nova York: W. W. Norton, 1987.")
    lines.append("- MONROE, James. *The Monroe Doctrine (1823)*. In: Commager, Henry Steele (Ed.). Documents of American History. Nova York: Appleton-Century-Crofts, 1968.")
    lines.append("- ROOSEVELT, Theodore. *The Strenuous Life: Essays and Addresses*. Nova York: The Century Co., 1901.")
    lines.append("- TURNER, Frederick Jackson. *O Significado da Fronteira na História Americana*. In: História: Questões & Debates, Curitiba, v. 4, n. 6, 1983.")
    lines.append("- ZINN, Howard. *Uma História do Povo dos Estados Unidos (1492 até o presente)*. São Paulo: Record, 2012.")

    return "\n".join(lines)

if __name__ == "__main__":
    content = generate_full_markdown()
    draft_path = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\temp_draft_c28.md"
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
        
    final_path = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\content\medio\volume-unico\historia\eixo-3-territorio-fronteiras\cap-28-imperialismo-norte-americano-seculo-xix-destino-manifesto-monroe\ebooks\em-his-c28-imperialismo-norte-americano-seculo-xix-destino-manifesto-monroe-exercicios.md"
    validator_cmd = ["python", "validador_educamob.py", draft_path, final_path]
    
    print("Executando validador oficial...")
    result = subprocess.run(validator_cmd, capture_output=True, text=True, cwd=r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra")
    print("OUTPUT DO VALIDADOR:\n" + result.stdout)
    if result.stderr:
        print("STDERR:\n" + result.stderr)
        
    if result.returncode == 0:
        print("Sucesso absoluto! Capítulo 28 validado e salvo com Exit Code 0.")
    else:
        print(f"FALHA na validação (Exit Code {result.returncode}). Verifique os erros acima.")
        exit(1)

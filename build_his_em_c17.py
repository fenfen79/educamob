import re
import collections
import subprocess
import os

# Dados das 60 questões do Capítulo 17
# Distribuição de gabaritos: 12 A, 12 B, 12 C, 12 D, 12 E
# Padrão cíclico sem repetições consecutivas (streak máximo 1)

basic_list = [
    # Q01 (A)
    (
        "A descoberta de jazidas de ouro no final do século XVII provocou uma profunda reconfiguração espacial na América portuguesa. Qual foi o principal deslocamento geográfico e econômico ocorrido na colônia?",
        [
            "O deslocamento do eixo de gravidade econômico e demográfico do litoral açucareiro nordestino para a região Centro-Sul.",
            "A transferência em massa das populações coloniais para os seringais da Amazônia ocidental.",
            "O abandono total do comércio marítimo atlântico e a fixação exclusiva de colonos nas missões jesuíticas platinas.",
            "O retorno de quase toda a população colonial para o reino português em razão de uma crise alimentar generalizada.",
            "A concentração da produção manufatureira pesada na capitania de Pernambuco."
        ],
        "A",
        "A mineração de ouro no final do século XVII deslocou o centro dinâmico demográfico, econômico e político do Brasil colonial do litoral açucareiro do Nordeste para as regiões montanhosas do Centro-Sul."
    ),
    # Q02 (B)
    (
        "O conflito armado ocorrido entre 1707 e 1709 nas jazidas mineiras, opondo os descobridores paulistas aos forasteiros reinóis e colonos de outras províncias, ficou conhecido como:",
        [
            "Revolta de Filipe dos Santos.",
            "Guerra dos Emboabas.",
            "Inconfidência Mineira.",
            "Revolta da Cachaça.",
            "Revolta dos Malês."
        ],
        "B",
        "A Guerra dos Emboabas (1707–1709) colocou em confronto os bandeirantes paulistas (que pretendiam deter o monopólio das jazidas) e os forasteiros chamados de 'emboabas', liderados por Manuel Nunes Viana."
    ),
    # Q03 (C)
    (
        "Para controlar a circulação do ouro e assegurar a arrecadação fiscal, a Coroa portuguesa criou as Casas de Fundição. Qual era a função prioritária dessas repartições?",
        [
            "Distribuir ferramentas de ferro gratuitamente aos trabalhadores empobrecidos das faisqueiras.",
            "Conceder empréstimos bancários sem cobrança de juros aos proprietários de lavras falidos.",
            "Fundir o ouro em barras com o selo real e recolher a taxa tributária do Quinto, proibindo o ouro em pó.",
            "Organizar tropas militares de defesa para combater invasões armadas holandesas no sertão.",
            "Fiscalizar a exportação exclusiva de farinha de mandioca e carne de sol para Lisboa."
        ],
        "C",
        "As Casas de Fundição recolhiam o Quinto (20%), fundiam o metal em barras oficiais com o selo régio e impediam a circulação de ouro em pó e pepitas, coibindo a sonegação fiscal."
    ),
    # Q04 (D)
    (
        "Na exploração aurífera colonial, a extração em grande escala, com obras de engenharia hidráulica e grandes contingentes de cativos sob vigilância armada, era denominada:",
        [
            "Faisqueira.",
            "Capoeira.",
            "Companhia pombalina.",
            "Lavra.",
            "Feitoria."
        ],
        "D",
        "As lavras eram grandes empresas de mineração a céu aberto, caracterizadas pelo emprego concentrado de trabalhadores escravizados, represas e aquedutos para lavagem do cascalho aurífero."
    ),
    # Q05 (E)
    (
        "A extração de ouro de pequena escala, executada de forma itinerante com o uso da bateia em córregos por homens livres pobres ou cativos autorizados, chamava-se:",
        [
            "Lavra de desvio.",
            "Moinho de cana.",
            "Enseada régia.",
            "Engenho real.",
            "Faisqueira."
        ],
        "E",
        "As faisqueiras correspondiam à mineração de aluvião individual ou em pequenos grupos, de menor investimento, realizada em barrancos e leitos fluviais com o uso de bateias de madeira."
    ),
    # Q06 (A)
    (
        "Em razão do crescimento das cidades mineradoras e da necessidade de aproximar a corte do escoamento marítimo do ouro, qual medida geopolítica foi adotada em 1763 pelo governo colonial?",
        [
            "A transferência da capital do Estado do Brasil de Salvador para a cidade do Rio de Janeiro.",
            "A anexação definitiva de Buenos Aires ao território sob administração da Capitania de Minas Gerais.",
            "A extinção do porto de Santos e a transferência do comércio imperial para a barra de Paranaguá.",
            "A fundação de Brasília no planalto central para abrigar a sede do vice-reinado português.",
            "O isolamento militar permanente do porto de Salvador contra embarcações da marinha portuguesa."
        ],
        "A",
        "Em 1763, o Marquês de Pombal determinou a transferência da capital colonial de Salvador para o Rio de Janeiro, garantindo maior proximidade geográfica da Estrada Real e do fluxo do ouro."
    ),
    # Q07 (B)
    (
        "Na atividade de mineração em Minas Gerais, os trabalhadores escravizados enfrentavam severas condições de insalubridade. Uma das causas centrais de graves doenças respiratórias era:",
        [
            "O uso ininterrupto de fornos a carvão mineral dentro de túneis totalmente fechados.",
            "A permanência prolongada com pernas e tronco imersos nas águas frias dos rios sob forte sol.",
            "A inalação crônica de gases tóxicos provenientes de indústrias químicas instaladas nas lavras.",
            "A ingestão compulsória de substâncias químicas sintéticas usadas na purificação mecânica da prata.",
            "O contato constante com resíduos de petróleo derramados nas montanhas de Vila Rica."
        ],
        "B",
        "O trabalho aquático nas águas gélidas dos ribeirões de montanha sob calor intenso gerava choques térmicos contínuos, provocando reumatismo severo, pleurisia e pneumonia nos cativos."
    ),
    # Q08 (C)
    (
        "A modalidade de trabalho urbano na qual o escravizado prestava serviços livres ou vendia produtos pelas ruas da vila, entregando uma quantia fixa periódica ao seu senhor, era a:",
        [
            "Escravidão de eito.",
            "Mita colonial.",
            "Escravidão de ganho.",
            "Corveia real.",
            "Servidão da gleba."
        ],
        "C",
        "A escravidão de ganho caracterizava-se pela atuação dos cativos no espaço urbano, prestando serviços ou praticando comércio ambulante e pagando uma quantia diária ou semanal fixa ao seu proprietário."
    ),
    # Q09 (D)
    (
        "As mulheres africanas e crioulas, escravizadas ou forras, que vendiam doces, quitutes e comidas prontas em tabuleiros nas esquinas e praças mineiras, eram chamadas de:",
        [
            "Boticárias de alfândega.",
            "Guancheiras da prata.",
            "Lavadeiras de fazenda.",
            "Negras de tabuleiro.",
            "Carpinteiras coloniais."
        ],
        "D",
        "As negras de tabuleiro exerciam o comércio ambulante de alimentos nas cidades coloniais, vendendo doces, farofas, angu e milho, constituindo um dos pilares do abastecimento urbano."
    ),
    # Q10 (E)
    (
        "O excedente monetário que o escravizado de ganho conseguia arrecadar além da cota exigida pelo seu senhor pertencia à sua reserva financeira particular, denominada:",
        [
            "Quinto.",
            "Dízimo.",
            "Capitação.",
            "Finta régia.",
            "Pecúlio."
        ],
        "E",
        "O pecúlio era a reserva econômica acumulada pelo cativo através de seu trabalho autônomo de ganho, permitindo muitas vezes a compra negociada de sua carta de alforria."
    ),
    # Q11 (A)
    (
        "No Arraial do Tijuco, a Coroa portuguesa criou uma estrutura administrativa militarizada e com regras excepcionais de controle social para supervisionar as jazidas de pedras preciosas, conhecida como:",
        [
            "Distrito Diamantino.",
            "Capitania Hereditária de São Vicente.",
            "Tratado de Tordesilhas.",
            "Regedoria do Grão-Pará.",
            "Companhia de Comércio das Índias Orientais."
        ],
        "A",
        "O Distrito Diamantino, centrado no Arraial do Tijuco (atual Diamantina), foi governado autocraticamente pelo Intendente dos Diamantes sob normas rigorosas de fiscalização e isolamento."
    ),
    # Q12 (B)
    (
        "Quem foi a mulher negra alforriada que viveu em união com o contratador de diamantes João Fernandes de Oliveira no Arraial do Tijuco, tornando-se figura célebre da história colonial mineira?",
        [
            "Dandara dos Palmares.",
            "Chica da Silva.",
            "Luísa Mahin.",
            "Teresa de Benguela.",
            "Rosa Egipcíaca."
        ],
        "B",
        "Francisca da Silva de Oliveira (Chica da Silva) alcançou a liberdade, acumulou bens e prestígio social no Tijuco ao lado do contratador João Fernandes, quebrando barreiras estamentais da sociedade colonial."
    ),
    # Q13 (C)
    (
        "Qual associação leiga de fiéis exerceu papel fundamental na assistência social, no socorro comunitário mútuo e na compra coletiva de alforrias para a população negra em Minas Gerais?",
        [
            "A Ordem dos Templários de Ouro Preto.",
            "O Santo Ofício da Inquisição de Coimbra.",
            "A Irmandade de Nossa Senhora do Rosário dos Pretos.",
            "A Sociedade Protetora dos Jesuítas Descalços.",
            "A Confraria Aristocrática dos Emboabas Nobres."
        ],
        "C",
        "As irmandades religiosas de homens pretos, como a de Nossa Senhora do Rosário e a de São Benedito, funcionavam como redes de proteção social, rituais funerários e financiamento de cartas de alforria."
    ),
    # Q14 (D)
    (
        "O transporte de mercadorias no interior montanhoso das Minas Gerais exigiu animais resistentes a trilhas íngremes e pedregosas. O principal animal utilizado pelas tropas comerciais era o:",
        [
            "Dromedário árabe.",
            "Búfalo asiático.",
            "Lhama andina.",
            "Muar (mula).",
            "Cervo europeu."
        ],
        "D",
        "As mulas (muares) possuíam rusticidade, resistência física e estabilidade em relevos acidentados, tornando-se os animais padrão das tropas mercantis de abastecimento colonial."
    ),
    # Q15 (E)
    (
        "A grande feira comercial do interior paulista que centralizava a venda de muares criados nos campos do Sul para distribuição às áreas mineradoras situava-se em:",
        [
            "Ribeirão Preto.",
            "Campinas.",
            "Santos.",
            "Taubaté.",
            "Sorocaba."
        ],
        "E",
        "A Feira de Sorocaba, no interior paulista, era o grande polo agregador do comércio de mulas trazidas pelos tropeiros do Rio Grande do Sul e de Santa Catarina para abastecer as Minas Gerais."
    ),
    # Q16 (A)
    (
        "Em razão do grande afluxo de boiadas que desciam os sertões da Bahia e de Pernambuco para abastecer os açougues de Minas Gerais com carne de sol e gado em pé, qual curso d'água ficou conhecido como o 'Rio dos Currais'?",
        [
            "Rio São Francisco.",
            "Rio Amazonas.",
            "Rio Tietê.",
            "Rio Paraná.",
            "Rio Doce."
        ],
        "A",
        "O rio São Francisco ganhou a alcunha de 'Rio dos Currais' ou 'rio da integração nacional' por viabilizar as rotas pastoris do sertão nordestino em direção aos centros consumidores do Centro-Sul."
    ),
    # Q17 (B)
    (
        "O famoso escultor e arquiteto barroco mineiro, autor das monumentais estátuas em pedra-sabão dos doze profetas no Santuário de Bom Jesus de Matosinhos em Congonhas, foi:",
        [
            "Manuel da Costa Ataíde.",
            "Antônio Francisco Lisboa (O Aleijadinho).",
            "Cláudio Manuel da Costa.",
            "Tomás Antônio Gonzaga.",
            "Victor Meirelles."
        ],
        "B",
        "Antônio Francisco Lisboa, o Aleijadinho, mulato e artífice genial, produziu obras marcantes da arquitetura e da escultura religiosa do Barroco e Rococó mineiro, sobretudo em Congonhas e Ouro Preto."
    ),
    # Q18 (C)
    (
        "A pintura das abóbadas das igrejas coloniais mineiras, notabilizada pela representação de figuras sagradas cristãs com traços mestiços e anjos de feições mulatas, teve como grande mestre:",
        [
            "Benedito Calixto.",
            "Pedro Américo.",
            "Manoel da Costa Ataíde.",
            "Debret.",
            "Rugendas."
        ],
        "C",
        "Manoel da Costa Ataíde (Mestre Ataíde) destacou-se pela originalidade de suas pinturas sacras em Ouro Preto e Mariana, integrando a mestiçagem brasileira às composições artísticas coloniais."
    ),
    # Q19 (D)
    (
        "No ambiente das vilas coloniais mineiras do século XVIII, o profissional responsável por realizar sangrias, extrair dentes, cuidar de ferimentos e cortar cabelos era o:",
        [
            "Ourives oficial.",
            "Intendente geral.",
            "Tropeiro chefe.",
            "Cirurgião-barbeiro.",
            "Contratador de tributos."
        ],
        "D",
        "Os cirurgiões-barbeiros desempenhavam um papel prático essencial na saúde urbana colonial, acumulando serviços corporais estéticos, odontológicos rudimentares e pequenas cirurgias."
    ),
    # Q20 (E)
    (
        "O tributo régio cobrado pela Coroa portuguesa que confiscava a quinta parte (20%) de todo o metal extraído nas jazidas auríferas da América portuguesa chamava-se:",
        [
            "Dízimo eclesiástico.",
            "Sisa territorial.",
            "Alvissaras.",
            "Finta da carne.",
            "Quinto."
        ],
        "E",
        "O Quinto era a cobrança de 20% sobre o ouro bruto levado às Casas de Fundição, constituindo a principal fonte de arrecadação da Coroa portuguesa na economia mineradora."
    )
]

inter_list = [
    # Q21 (A)
    (
        "Em 'Desclassificados do Ouro', Laura de Mello e Souza analisa a composição social das cidades mineiras no século XVIII. De acordo com essa obra, qual realidade social caracterizava a vida urbana das Minas?",
        [
            "A coexistência de uma elite mineradora e burocrática abastada com uma imensa massa de homens livres pobres e forros vivendo na precariedade.",
            "A formação de uma sociedade igualitária e homogênea na qual a pobreza havia sido totalmente erradicada pelo ouro abundante.",
            "O domínio exclusivo de nobres fidalgos reinóis sem a existência de nenhum trabalhador escravizado nas cidades.",
            "O isolamento geográfico de vilas onde não existiam classes artesanais nem prestadores de serviços livres.",
            "A conversão de todos os cativos africanos em pequenos proprietários fundiários de fazendas cafeeiras."
        ],
        "A",
        "A tese fundamental de Laura de Mello e Souza demonstra que, sob a aparência de opulência e ouro, as Minas Gerais abrigavam expressiva massa de desocupados, forros, mestiços e homens livres pobres vivendo em extrema precariedade material."
    ),
    # Q22 (B)
    (
        "Compare a dinâmica espacial e produtiva do Nordeste açucareiro com a da sociedade mineradora do Centro-Sul. Qual contraste sociológico define com precisão essas duas regiões coloniais?",
        [
            "O Nordeste possuía vida urbana densa e cosmopolita, enquanto as Minas Gerais eram puramente agrícolas e latifundiárias.",
            "O Nordeste organizava-se em torno do latifúndio rural patriarcal e isolado, enquanto as Minas desenvolveram aglomerações urbanas dinâmicas e ofícios diversificados.",
            "O Nordeste apoiava-se unicamente em trabalhadores europeus assalariados, enquanto as Minas utilizavam exclusivamente indígenas submetidos à servidão.",
            "O Nordeste aboliu o trabalho compulsório no século XVII, enquanto as Minas criaram o regime fabril mercantil no século XVIII.",
            "O Nordeste comercializava mercadorias com todo o interior da colônia, enquanto as Minas mantinham comércio restrito ao mercado de Angola."
        ],
        "B",
        "Enquanto o Nordeste açucareiro estruturou-se em torno da Casa-Grande rural, isolada e polarizada entre senhor e escravos, a sociedade mineradora caracterizou-se pela urbanização acentuada, vida pública nas ladeiras e profusão de ofícios mecânicos livres e de ganho."
    ),
    # Q23 (C)
    (
        "O fenômeno dos 'negros de ganho' no contexto das vilas mineiras do século XVIII possibilitou modificações importantes no cotidiano do trabalho escravo. Uma característica dessa dinâmica foi:",
        [
            "A concessão automática e imediata de cidadania política plena pelo Senado da Câmara local a qualquer cativo que exercesse o comércio de rua.",
            "A eliminação da violência física senhorial e a equiparação jurídica dos negros forros aos desembargadores da corte régia.",
            "A relativa autonomia de circulação espacial pelas praças e mercados, permitindo ao escravizado negociar serviços e formar poupança individual.",
            "A obrigação legal de o trabalhador de ganho residir obrigatoriamente dentro de quarteis militares administrados pela guarda imperial.",
            "O confisco obrigatório de cem por cento de todas as moedas ganhas nas ruas pela tesouraria das ordens religiosas jesuíticas."
        ],
        "C",
        "O escravo de ganho desfrutava de maior mobilidade espacial nas ruas para prestar serviços e realizar trocas mercantis, viabilizando o acúmulo de pecúlio próprio para além da quantia diária devida ao senhor."
    ),
    # Q24 (D)
    (
        "Julita Scarano e outros pesquisadores destacam que as Irmandades de Homens Pretos constituíram núcleos de solidariedade cruciais no Brasil colonial. Como essas confrarias atuavam na esfera da emancipação jurídica?",
        [
            "Promoviam insurreições armadas sistemáticas que incendiavam os cartórios coloniais para queimar registros paroquiais.",
            "Financiavam a expulsão compulsória de colonos portugueses das capitanias por meio de acordos diplomáticos com a Inglaterra.",
            "Proibiam terminantemente que seus membros fossem enterrados segundo as liturgias cristãs de fé católica.",
            "Concediam empréstimos financeiros solidários para que seus irmãos cativos comprassem cartas de alforria perante os senhores.",
            "Exigiam a cobrança de taxas em ouro das famílias senhoriais para subsidiar as despesas de viagem de retorno a Lisboa."
        ],
        "D",
        "Além da assistência fúnebre e celebrações comunitárias, as irmandades recolhiam cotas e concediam empréstimos aos seus associados para a aquisição da carta de alforria em dinheiro vivo."
    ),
    # Q25 (E)
    (
        "A economia aurífera produziu uma profunda ruptura com o modelo colonial de 'arquipélago econômico'. De que maneira o tropeirismo consolidou a primeira integração inter-regional do território colonial?",
        [
            "Ao estabelecer linhas férreas de passageiros que ligavam o litoral fluminense ao interior de Goiás.",
            "Ao eliminar as barreiras tarifárias marítimas entre as províncias do Maranhão e da capitania de Moçambique.",
            "Ao substituir integralmente o uso de tração animal por caravelas mercantis nos rios do interior paulista.",
            "Ao impor o monopólio da cana-de-açúcar na Amazônia como fornecedora exclusiva de adubos para o Vale do Paraíba.",
            "Ao articular o gado e os muares do Sul e as boiadas do Nordeste para suprir as demandas alimentares e logísticas das Minas."
        ],
        "E",
        "A incapacidade de autossubsistência alimentar e logística de Minas Gerais exigiu o abastecimento sistemático por tropas de mulas do Sul (Sorocaba) e rebanhos bovinos do São Francisco, integrando regiões antes isoladas."
    ),
    # Q26 (A)
    (
        "Durante o período de 1699 a 1701, a região das minas recém-descobertas foi assolada pela chamada 'Grande Fome'. Esse episódio dramático decorreu diretamente:",
        [
            "Do foco obsessivo dos povoadores na extração do ouro e do consequente abandono das roças e da agricultura de alimentos.",
            "De uma seca contínua de quatro décadas que secou integralmente os mananciais fluviais do rio das Velhas.",
            "Do confisco total de todo o gado bovino da colônia pelas tropas francesas invasoras da Guanabara.",
            "Da destruição de todas as sementes alimentícias por pragas biológicas trazidas por corsários ingleses.",
            "Da recusa dos comerciantes marítimos em vender farinha de trigo para o mercado colonial atlântico."
        ],
        "A",
        "A atração fulminante do ouro levou dezenas de milhares de aventureiros a negligenciar o cultivo de milho, mandioca e feijão, provocando grave desabastecimento inicial e carestia extrema de alimentos nas montanhas mineiras."
    ),
    # Q27 (B)
    (
        "A circulação de escravizados no trabalho urbano de ganho gerava tensões e preocupações permanentes para as autoridades coloniais e para as Câmaras Municipais. Essas apreensões deviam-se principalmente:",
        [
            "À desvalorização acelerada da moeda metálica causada pelo desinteresse dos cativos pelo comércio.",
            "Ao receio de fugas, ajuntamentos rebeldes, formação de quilombos e articulação de conspirações nas feiras públicas.",
            "À recusa dos escravizados em continuar usando calçados de couro fino fornecidos pela municipalidade.",
            "Ao descontentamento dos senhores brancos por terem que trabalhar pessoalmente no carregamento de liteiras pesadas.",
            "Ao esvaziamento total das igrejas católicas e ao fechamento dos cultos religiosos do Santo Ofício."
        ],
        "B",
        "A livre circulação urbana dos cativos dificultava a vigilância física constante, gerando medo permanente nas elites de motins, contrabando de ouro em pó, redes de solidariedade rebelde e ampliação de quilombos periféricos."
    ),
    # Q28 (C)
    (
        "A historiografia destaca que, embora o índice de alforrias em Minas Gerais fosse proporcionalmente maior do que nas regiões de lavoura canavieira, esse dado não expressa benevolência senhorial. Essa interpretação fundamenta-se no fato de que:",
        [
            "A grande maioria dos escravizados forros era imediatamente deportada para entrepostos carcerários em Portugal.",
            "O tribunal da Intendência anulava todas as cartas de liberdade assinadas sem a chancela prévia da Coroa britânica.",
            "A maior parte das alforrias registradas em cartório era de modalidade onerosa, comprada pelo próprio cativo com recursos de seu pecúlio.",
            "Os proprietários rurais concediam cartas gratuitas exclusivamente a jovens trabalhadores em pleno vigor físico e de alta produtividade.",
            "As leis da Coroa proibiam terminantemente que pessoas negras libertas continuassem residindo nas cidades coloniais."
        ],
        "C",
        "Pesquisas em registros paroquiais e cartorários revelam que mais de 70% das alforrias em Minas eram pagas a dinheiro ('alforrias onerosas'), fruto de extrema disciplina e poupança de moedas obtidas no trabalho de ganho."
    ),
    # Q29 (D)
    (
        "No Distrito Diamantino, a administração colonial portuguesa aplicou medidas de controle policial extremamente severas consagradas no Livro da Capa Vermelha (1771). O principal objetivo dessas normas era:",
        [
            "Estimular a concorrência comercial aberta entre comerciantes holandeses e mercadores franceses no interior.",
            "Incentivar o cultivo industrial de algodão para substituir a extração de pedras preciosas no Vale do Jequitinhonha.",
            "Garantir a total liberdade de trânsito e moradia aos homens livres pobres que migrassem para o Arraial do Tijuco.",
            "Impedir o contrabando de diamantes por meio de revistas corporais, toque de recolher e autoridade absoluta do Intendente.",
            "Obrigar os mineradores locais a exportar todo o diamante bruto exclusivamente através de portos da bacia do Prata."
        ],
        "D",
        "O regulamento diamantino conferia poderes autocráticos ao Intendente dos Diamantes, estabelecendo fiscalização diária dos corpos dos trabalhadores, cancelas militares de isolamento e combate intransigente ao extravio de gemas."
    ),
    # Q30 (E)
    (
        "O Barroco Mineiro refletiu de modo singular as contradições e a composição social da capitania do ouro no século XVIII. Em relação ao perfil social de seus principais artífices, constata-se que:",
        [
            "Eram todos arquitetos nobres formados em academias reais de Paris e trazidos com altos salários pagos pelo tesouro real.",
            "Pertenciam exclusivamente ao clero regular jesuíta, cumprindo determinações estéticas emanadas do Vaticano.",
            "Eram imigrantes ingleses protestantes que dominavam o trabalho de corte de ferro nas fundições de Sabará.",
            "Constituíam uma corporação de fidalgos militares de alta patente proibidos de tocar em ferramentas de escultura braçal.",
            "Eram majoritariamente artesãos mestiços, mulatos e homens livres pobres que expressaram traços locais e identidades populares na arte sacra."
        ],
        "E",
        "Grandes nomes do Barroco e Rococó mineiro, como Aleijadinho e Mestre Ataíde, eram mulatos e artífices livres que viviam em um contexto de segregação racial, transpondo traços da sociedade mestiça colonial para suas criações sacras."
    ),
    # Q31 (A)
    (
        "A Coroa portuguesa baixou normas que proibiram o funcionamento de oficinas de ourivesaria e entalhe de metais preciosos na capitania de Minas Gerais. O fundamento dessa interdição régia residia:",
        [
            "Na dificuldade de controlar a fundição clandestina e no risco de que o ouro em pó fosse transformado em joias e barras sem recolhimento do Quinto.",
            "No desconhecimento técnico dos artesãos coloniais em manusear maçaricos e fornos de alta temperatura.",
            "No acordo mercantil com a Espanha que reservava a manufatura de joias com exclusividade para os artesãos de Potosí.",
            "Na inexistência de mercado comprador para artefatos religiosos ornamentados com fios de prata e ouro no Brasil.",
            "Na determinação papal de proibir o uso de ouro e prata na decoração interior dos templos católicos americanos."
        ],
        "A",
        "Para conter o contrabando e assegurar que todo o ouro passasse pelas Casas de Fundição para quitação tributária, a Coroa reprimiu e proibiu oficinas de ourivesaria em Minas Gerais."
    ),
    # Q32 (B)
    (
        "Sob a perspectiva sociológica de Georg Simmel em 'A Filosofia do Dinheiro', a expansão da economia monetária nas cidades do ouro alterou o padrão das relações humanas. No contexto da escravidão urbana, isso significou que:",
        [
            "O dinheiro restabeleceu os laços patriarcais feudais inquestionáveis, extinguindo a circulação de homens pelas ruas.",
            "A intermediação quantitativa da moeda flexibilizou o controle direto e permitiu ao cativo transformar seu esforço em pecúlio de redenção.",
            "As moedas de prata impediram qualquer forma de mobilidade social ao unificar juridicamente escravos e grandes senhores.",
            "O valor de troca foi completamente substituído pelo escambo tribal comunitário de sementes e raízes nos mercados.",
            "A autoridade senhorial deixou de existir na colônia, transformando Minas Gerais em uma república mercantil independente."
        ],
        "B",
        "A moeda impessoalizou parcelas do cotidiano: o proprietário urbano exigia a diária em dinheiro, o que abriu brechas para o cativo atuar no mercado, poupar o excedente e calcular pragmaticamente o custo de sua alforria."
    ),
    # Q33 (C)
    (
        "A transferência do eixo econômico para o Centro-Sul demandou rotas terrestres estruturadas para o transporte de riquezas e suprimentos. A chamada 'Estrada Real' articulava-se em dois eixos fundamentais:",
        [
            "A rota de Cuiabá a Belém do Pará e a ligação de Florianópolis a Assunção.",
            "A via de Santarém ao porto de Manaus e a ligação entre Fortaleza e o litoral do Ceará.",
            "O Caminho Velho (ligando as minas a Paraty) e o Caminho Novo (ligando as minas diretamente ao porto do Rio de Janeiro).",
            "A estrada marítima de Salvador a Luanda e a trilha fluvial do rio Tietê até o Chaco.",
            "A linha de carretas entre Recife e a foz do rio da Prata pelo interior do sertão baiano."
        ],
        "C",
        "A Estrada Real foi constituída pelo Caminho Velho (via Paraty) e posteriormente pelo Caminho Novo (aberto por Garcia Rodrigues Pais até o porto do Rio de Janeiro), canalizando o fluxo aurífero oficial e a fiscalização metropolitana."
    ),
    # Q34 (D)
    (
        "No ambiente das cidades mineiras, a formação de uma camada média urbana relativamente expressiva diferenciava a capitania de Minas Gerais do restante da colônia. Essa camada média era composta por:",
        [
            "Grandes latifundiários aristocratas açucareiros que passavam temporadas de férias nas montanhas frias.",
            "Pequenos camponeses franceses trazidos por companhias colonizadoras de vinhos para cultivar uvas em Vila Rica.",
            "Marinheiros da marinha de guerra lusitana encarregados de patrulhar diuturnamente as corredeiras do rio Doce.",
            "Burocratas fazendários, militares de baixa patente, tropeiros, cirurgiões-barbeiros, artesãos livres, poetas e mestres de obras.",
            "Índios missioneiros catequizados que monopolizavam os cargos jurídicos das comarcas e tribunais régios."
        ],
        "D",
        "A dinâmica urbana exigiu serviços administrativos, jurídicos, logísticos, artísticos e de comércio miúdo, forjando uma camada média intermediária sem equivalente no meio rural agroexportador."
    ),
    # Q35 (E)
    (
        "A historiadora Maria Odila Leite da Silva Dias, ao analisar o cotidiano feminino no período colonial, enfatiza a relevância socioeconômica das 'negras de tabuleiro'. O trabalho dessas mulheres destacava-se porque:",
        [
            "Permitia que as escravizadas assumissem o comando dos regimentos militares de guarda das Casas de Fundição.",
            "Restringia o papel feminino ao recolhimento enclausurado dentro das cozinhas senhoriais sem contato com a rua.",
            "Garantia a elas isenção tributária absoluta concedida pelo governador contra a cobrança de qualquer imposto de comércio.",
            "Impedia que qualquer mulher negra pudesse adquirir produtos hortigranjeiros cultivados nos sítios vizinhos.",
            "Constituía uma via de subsistência, autonomia de circulação e sustentação financeira de redes familiares e de irmandades."
        ],
        "E",
        "As quitandeiras e negras de tabuleiro geravam renda vital para si e para seus lares, articulavam redes comunitárias, financiavam a alforria de parentes e mantinham o circuito de alimentação urbana em movimento contínuo."
    ),
    # Q36 (A)
    (
        "O Arcadismo mineiro expressou literariamente o ambiente cultural e as contradições políticas de Vila Rica no final do século XVIII. As célebres 'Cartas Chilenas', de autoria anônima atribuída a Tomás Antônio Gonzaga, continham:",
        [
            "Críticas satíricas virulentas contra os desmandos e a corrupção do governador Luís da Cunha Meneses sob o pseudônimo de Fanfarrão Minésio.",
            "Elogios fervorosos à cobrança pontual do Quinto e à eficiência benevolente das autoridades fiscais de Lisboa.",
            "Tratados teológicos que defendiam a conversão forçada de todos os protestantes europeus que chegassem às minas.",
            "Hinos de exaltação patriótica à dinastia de Bragança pela fundação do Arraial do Tijuco.",
            "Manuais técnicos e instruções detalhadas de como usar bateias de madeira na separação de cascalho em ribeirões."
        ],
        "A",
        "As 'Cartas Chilenas' satirizavam o governador Cunha Meneses (o 'Fanfarrão Minésio') e denunciavam abusos de poder, refletindo o clima de contestação da elite letrada de Vila Rica que desaguou na Inconfidência Mineira."
    ),
    # Q37 (B)
    (
        "Em relação à tecnologia empregada nas lavras de mineração, a realização de grandes obras hidráulicas, como canais e represas suspensas, justificava-se tecnicamente pela necessidade de:",
        [
            "Gerar energia elétrica para acionar elevadores mecânicos nos poços mais fundos das serras.",
            "Desviar o leito natural de rios para expor o cascalho do fundo e conduzir água em volume para a lavagem do ouro em canoas de madeira.",
            "Criar reservatórios de água salobra para a criação intensiva de peixes oceânicos para a alimentação dos feitores.",
            "Abastecer moinhos a vapor industriais instalados para moer blocos maciços de granito nas montanhas.",
            "Impedir que os bandeirantes paulistas utilizassem a água potável dos ribeirões durante a Guerra dos Emboabas."
        ],
        "B",
        "A engenharia das lavras dependia da condução de grandes volumes de água por aquedutos rústicos e regos para desbarrancar encostas e lavar o cascalho aurífero em valas e canoas, separando o metal precioso por gravidade."
    ),
    # Q38 (C)
    (
        "Na análise sobre as origens das populações escravizadas levadas para a região das minas no século XVIII, historiadores apontam uma preferência manifestada pelos mineradores por cativos da 'Costa da Mina'. Essa escolha devia-se a:",
        [
            "Uma suposta facilidade de catequese jesuítica que transformava esses trabalhadores em monges carmelitas em curto prazo.",
            "Acordos alfandegários da Coroa portuguesa com o governo do Egito para o transporte gratuito de camponeses núbios.",
            "Conhecimentos ancestrais que esses povos da África Ocidental dominavam no manuseio de fornos, metalurgia e identificação de minerais.",
            "Tradições agrícolas ligadas ao cultivo mecanizado da beterraba açucareira em áreas de clima desértico.",
            "Uma proibição papal expressa de desembarcar cativos procedentes de portos de Angola e Moçambique na América."
        ],
        "C",
        "Africanos oriundos do Golfo do Benim e da Costa da Mina (povos iorubás, fons, minas) dominavam milenarmente a metalurgia, o trabalho com forjas e técnicas de prospecção mineral, saberes cruciais aproveitados na extração do ouro colonial."
    ),
    # Q39 (D)
    (
        "O impacto da arrecadação colonial aurífera nas finanças metropolitanas portuguesas foi marcado por contradições econômicas estruturais. Segundo historiadores da economia colonial, a maior parte do ouro drenado de Minas Gerais acabou:",
        [
            "Sendo entesourada indefinidamente nos cofres de Lisboa sem nunca ter sido colocada em circulação no mercado internacional.",
            "Financiando uma maciça reforma agrária em território português que eliminou completamente o poder da nobreza feudal reinol.",
            "Construindo uma colossal frota espacial de exploração científica pelo mar Báltico patrocinada pela Universidade de Coimbra.",
            "Escoando para a Inglaterra para saldar o déficit crônico da balança comercial portuguesa decorrente do Tratado de Methuen (1703).",
            "Sendo devolvida integralmente aos municípios coloniais brasileiros para a construção de hospitais públicos e escolas gratuitas."
        ],
        "D",
        "Em razão do Tratado de Methuen (panos e vinhos), Portugal mantinha déficit comercial crônico com a Inglaterra; desse modo, a expressiva massa de ouro extraída em Minas Gerais escoou de Lisboa para Londres, alimentando a liquidez do capitalismo britânico."
    ),
    # Q40 (E)
    (
        "Apesar da intensa repressão colonial e da rigidez dos castigos corporais, a resistência escrava no século XVIII mineiro assumiu múltiplas facetas. Uma forma de resistência coletiva expressiva na capitania foi:",
        [
            "O alistamento voluntário de escravizados na guarda pessoal dos governadores reinóis em troca de títulos nobiliárquicos hereditários.",
            "A fundação de partidos políticos parlamentares de oposição para disputar eleições abertas nas Câmaras Municipais.",
            "O recurso sistemático a tribunais arbitrais internacionais na Holanda para denunciar as condições de insalubridade nas lavras.",
            "A apresentação de petições coletivas ao rei de Espanha exigindo a anulação imediata das bulas papais sobre as terras americanas.",
            "A formação de inúmeros quilombos em regiões de serra e mata fechada, como o lendário Quilombo do Ambrósio e o Quilombo do Campo Grande."
        ],
        "E",
        "A geografia montanhosa e o trânsito contínuo de pessoas facilitavam fugas e a estruturação de núcleos de resistência comunitária; a capitania de Minas Gerais conheceu grandes confederações quilombolas, como o Quilombo do Ambrósio e o Campo Grande."
    )
]

diff_list = [
    # Q41 (A)
    (
        "Considere o texto a seguir sobre a sociedade mineradora:\n\n'A cidade colonial mineira engendrou um universo de relações contratuais fragmentadas. O escravo de ganho que descia as ladeiras de Vila Rica operava no tênue limiar entre a coerção do cativeiro e a racionalidade de um mercado monetarizado. Ele não era livre, mas sua circulação física nas ruas e a exigência de uma quota periódica impunham-lhe a necessidade de gerir seu próprio tempo de labuta.'\n(PAIVA, Eduardo França. Escravidão e Universo Cultural na Colônia: Minas Gerais, século XVIII. Adaptado).\n\nCom base na análise do texto e na historiografia sobre o trabalho urbano colonial, é correto afirmar que a escravidão de ganho:",
        [
            "Articulava a coerção da propriedade jurídica com espaços de negociação cotidiana, permitindo ao cativo obter renda suplementar e buscar a alforria onerosa sem extinguir o vínculo escravista.",
            "Extinguia automaticamente a propriedade senhorial a partir do momento em que o escravizado colocava seus pés fora dos limites da residência doméstica.",
            "Representava um pacto feudal arcaico que impedia a circulação de moedas metálicas e proibia qualquer forma de comércio ambulante nas praças das vilas.",
            "Consistia em uma política assistencialista da Coroa portuguesa que pagava salários fixos a todos os trabalhadores das lavras para combater a criminalidade urbana.",
            "Subordinava todos os artesãos e negras de tabuleiro à autoridade dos bispos católicos, retirando o direito de posse dos proprietários civis."
        ],
        "A",
        "- **Etapa 1:** Compreender a tese historiográfica: a escravidão de ganho não abolia a opressão jurídica do cativeiro, mas abria frestas inéditas de autonomia prática e negociação de tempo no espaço público.\n- **Etapa 2:** Analisar a operacionalização: o cativo cumpria a obrigação da diária ao senhor e acumulava o excedente monetário em seu pecúlio pessoal.\n- **Etapa 3:** Concluir que a alforria decorrente desse processo era fruto do esforço e da compra negociada pelo próprio trabalhador, mantendo-se a estrutura escravista intacta até a quitação formal do valor."
    ),
    # Q42 (B)
    (
        "Analise o seguinte relato historiográfico:\n\n'No Arraial do Tijuco, a vigilância sobre os corpos alcançou seu paroxismo regulamentar. O Intendente dos Diamantes detinha poderes de justiça sumaríssima, suspendendo garantias e instaurando revistas invasivas diárias para conter a evasão do tributo régio.'\n(SCARANO, Julita. Devoção e Escravidão, 1975. Adaptado).\n\nA partir da análise do funcionamento do Distrito Diamantino e de suas implicações políticas e sociais, constata-se que esse enclave colonial:",
        [
            "Adotava um regime democrático e descentralizado pioneiro, permitindo que a própria população escravizada elegesse os juízes da comarca.",
            "Constituía uma área de exceção jurídica e militarizada, onde o monopólio da Coroa impunha severo cerceamento à circulação e devassa permanente sobre a sociedade.",
            "Operava como um entreposto de livre comércio internacional onde eram abolidos todos os impostos de importação sobre produtos manufaturados.",
            "Garantia a divisão equitativa de todos os diamantes de mais de vinte quilates entre os faiscadores livres e os cativos das lavras fluviais.",
            "Eliminou completamente o uso de mão de obra escravizada ao substituir o trabalho de extração por máquinas trazidas da Prússia."
        ],
        "B",
        "- **Etapa 1:** Identificar o estatuto jurídico do Distrito Diamantino: território sujeito ao 'Livro da Capa Vermelha', isolado do restante da colônia por postos militares e cancelas armadas.\n- **Etapa 2:** Avaliar os amplos poderes do Intendente: autoridade autocrática de fiscalização corporal, deportação e julgamento sumário para blindar o monopólio das gemas.\n- **Etapa 3:** Reconhecer que o distrito representou o mais extremo modelo de vigilância militarizada e repressão estatal montado pelo Império português na América."
    ),
    # Q43 (C)
    (
        "Examine o fragmento sobre a vida associativa dos homens pretos na colônia:\n\n'A irmandade do Rosário não era apenas um espaço de devoção sacra e consolo espiritual. Sob as vestes de confraria autorizada pela Igreja romana, os cativos e libertos erguiam verdadeiras instituições de amparo previdenciário e resistência comunitária.'\n(SCARANO, Julita. Devoção e Escravidão. Adaptado).\n\nConsiderando a atuação das irmandades religiosas de homens pretos em Minas Gerais, avalie como essa instituição conjugava práticas religiosas com mecanismos de sobrevivência material:",
        [
            "Assegurava aos membros o direito legal de portar armamento pesado em desfiles oficiais autorizados pelos governadores reinóis.",
            "Rompia integralmente com o catolicismo oficial, expulsando os padres brancos das cidades e instaurando cultos abertamente anticristãos nas praças.",
            "Oferecia assistência mútua na enfermidade, garantia sepultamento digno segundo os ritos rituais e financiava solidariamente cartas de alforria.",
            "Restringia a participação exclusivamente aos grandes proprietários de terras e proibia o ingresso de homens de cor nas capelas.",
            "Exigia que os irmãos de fé doassem todo o seu ouro aos comerciantes ingleses para financiar a revolução industrial na Grã-Bretanha."
        ],
        "C",
        "- **Etapa 1:** Analisar a função social das irmandades leigas de negros (Rosário, São Benedito, Santa Efigênia) diante da exclusão nas ordens brancas aristocráticas.\n- **Etapa 2:** Identificar a dimensão de seguridade comunitária: fundo financeiro coletivo para pagamento de mortalhas, missas, remédios e custeio da alforria de irmãos escravizados.\n- **Etapa 3:** Concluir que a religiosidade operava como manto institucional de sobrevivência física, solidariedade de grupo e reafirmação identitária afro-brasileira."
    ),
    # Q44 (D)
    (
        "Analise a reflexão historiográfica de Caio Prado Júnior sobre a economia do ouro:\n\n'A mineração arrancou o Brasil colonial de seu letargo litorâneo. Ela criou fluxos de abastecimento que integraram áreas antes incomunicáveis, transformando os caminhos terrestres nas artérias do comércio interiorano.'\n(PRADO JÚNIOR, Caio. Formação do Brasil Contemporâneo. Adaptado).\n\nO processo de integração econômica interna engendrado pela mineração caracterizou-se fundamentalmente por:",
        [
            "Tornar cada capitania autossuficiente na produção de cereais e de ferramentas de aço, acabando com as feiras de gado.",
            "Conectar a economia das Minas exclusivamente às províncias espanholas do Peru, sem qualquer contato com o litoral brasileiro.",
            "Estimular a substituição das lavouras de exportação do Nordeste por indústrias automobilísticas mecanizadas no interior fluminense.",
            "Superar a lógica do arquipélago econômico exportador ao articular a pecuária sulina e nordestina para o sustento das cidades auríferas.",
            "Fazer da navegação fluvial na bacia amazônica o eixo exclusivo de transporte de todo o ouro extraído em Ouro Preto."
        ],
        "D",
        "- **Etapa 1:** Compreender o conceito de 'arquipélago econômico colonial': regiões costeiras voltadas unicamente para a metrópole sem intercâmbio entre si.\n- **Etapa 2:** Identificar a demanda gerada pela sociedade mineradora: consumo massivo de alimentos, gado de corte e muares de carga que Minas não produzia.\n- **Etapa 3:** Concluir que o tropeirismo e o 'Rio dos Currais' costuraram as primeiras redes de interdependência mercantil e cultural do mercado interno colonial brasileiro."
    ),
    # Q45 (E)
    (
        "Considere a seguinte análise sobre as condições sanitárias e físicas na mineração colonial:\n\n'A labuta nas lavras exigia o mergulho contínuo nas correntes fluviais de montanha. A exposição às intempéries, combinada com a carência alimentar e o confinamento noturno em senzalas úmidas, ceifava vidas em ritmo vertiginoso.'\n(SOUZA, Laura de Mello e. Desclassificados do Ouro. Adaptado).\n\nSob a perspectiva das relações de trabalho e exploração física no século XVIII, a mortalidade precoce nas lavras demonstrava que:",
        [
            "A mineração oferecia jornadas leves de apenas quatro horas diárias com repouso remunerado garantido pelas Ordenações Filipinas.",
            "Os mineradores preferiam dispensar os trabalhadores nos meses de inverno para que pudessem cuidar de suas propriedades particulares.",
            "A expectativa de vida dos cativos alcançava com facilidade os setenta anos de idade em virtude da excelente alimentação fornecida pelas Casas de Fundição.",
            "A mortalidade decorria exclusivamente de epidemias tropicais originadas em navios mercantes franceses ancorados na baía de Paranaguá.",
            "A lógica predatória da acumulação aurífera tratava a vida do escravizado como custo amortizável no curto prazo, extraindo o máximo esforço corporal em poucos anos."
        ],
        "E",
        "- **Etapa 1:** Observar as condições de insalubridade: trabalho aquático gélido, surtos de tuberculose, reumatismo deformante e risco de soterramento.\n- **Etapa 2:** Constatar que a expectativa média de vida produtiva de um escravo nas lavras variava de apenas cinco a sete anos.\n- **Etapa 3:** Concluir que o proprietário operava dentro de um cálculo predatório: a alta rentabilidade imediata do ouro compensava a reposição contínua de mão de obra pelo tráfico transatlântico."
    ),
    # Q46 (A)
    (
        "Sobre a trajetória de Chica da Silva no Arraial do Tijuco, a historiografia contemporânea tem desconstruído visões anacrônicas e romantizadas. A análise crítica de sua biografia revela que:",
        [
            "Sua ascensão social expressou a complexidade e as contradições da ordem colonial, onde a conquista de prestígio por pessoas de cor forras não abolia as hierarquias estamentais e a posse de escravizados.",
            "Sua união matrimonial com o contratador instaurou a igualdade racial plena e a extinção de todas as senzalas na capitania de Minas Gerais.",
            "Sua atuação política esteve restrita a financiar revoluções operárias republicanas inspiradas na Tomada da Bastilha francesa.",
            "Seu enriquecimento material motivou a Coroa portuguesa a proibir imediatamente a entrada de homens reinóis no Distrito Diamantino.",
            "Sua vida comprovou a inexistência de preconceito de cor e de estratificação social na sociedade luso-brasileira do século XVIII."
        ],
        "A",
        "- **Etapa 1:** Desconstruir a visão folclórica de Chica da Silva como mera figura exótica ou de concubina passiva.\n- **Etapa 2:** Analisar sua real inserção social: mulher forra que circulou pela alta sociedade do Tijuco, acumulou riqueza e possuiu dezenas de cativos próprios.\n- **Etapa 3:** Concluir que sua trajetória evidencia a mobilidade individual excepcional permitida pelo ouro, a qual, no entanto, reafirmava os próprios símbolos de distinção e poder da ordem senhorial escravista."
    ),
    # Q47 (B)
    (
        "Leia atentamente o trecho extraído de um manifesto do século XVIII:\n\n'O Governador manda que todo o ouro seja levado às Casas de Fundição para ser marcado e quintado. Quem for encontrado com ouro em pó nas estradas incorrerá na pena de confisco dos bens e degredo perpétuo para as galés da África.'\n(Regimento das Minas de 1702. Adaptado).\n\nA política de centralização fiscal implementada pela Coroa portuguesa gerou reações violentas na capitania de Minas Gerais. O descontentamento com o rigor das Casas de Fundição explodiu diretamente na:",
        [
            "Revolta da Vacina em Vila Rica.",
            "Revolta de Filipe dos Santos (ou de Vila Rica) em 1720.",
            "Revolução Farroupilha nas margens do rio Doce.",
            "Cabanagem do Vale do Jequitinhonha.",
            "Revolta dos Alfaiates de Salvador."
        ],
        "B",
        "- **Etapa 1:** Identificar o alvo do protesto: a criação das Casas de Fundição e a proibição terminante do ouro em pó, meio de troca corrente da população.\n- **Etapa 2:** Associar o evento histórico: a Revolta de Vila Rica de 1720, liderada por Filipe dos Santos, contra a opressão fiscal e os monopólios régios.\n- **Etapa 3:** Lembrar que a violenta repressão ao levante resultou no esquartejamento de Filipe dos Santos e na criação da capitania autônoma de Minas Gerais no mesmo ano."
    ),
    # Q48 (C)
    (
        "Observe o fragmento poético das 'Cartas Chilenas':\n\n'Pretende o nosso chefe vigoroso\nQue os povos deste clima desgraçado\nLhe paguem no momento os seus tributos,\nSem que aos tristes lhes fique nem a capa!'\n(GONZAGA, Tomás Antônio. Cartas Chilenas. Século XVIII).\n\nO clima de tensão fiscal e o sentimento de opressão tributária expresso nos versos de Critilo relacionavam-se diretamente à conjuntura que preparou a Inconfidência Mineira (1789). Essa conjuntura caracterizava-se por:",
        [
            "Uma fase de produção aurífera sem precedentes históricos, que tornou a população mineira a mais rica e satisfeita de todo o Império.",
            "A renúncia voluntária da rainha D. Maria I a todos os impostos devidos pela capitania de Minas Gerais.",
            "O esgotamento progressivo das jazidas de ouro aluvial confrontado com a intransigência da cobrança régia e a ameaça iminente da Derrama.",
            "A declaração de guerra imediata da capitania de Minas Gerais contra o governo dos Estados Unidos da América.",
            "O desarmamento geral das forças metropolitanas e a entrega das fortalezas de Vila Rica aos escravizados de ganho."
        ],
        "C",
        "- **Etapa 1:** Analisar o contexto econômico do final do século XVIII em Minas Gerais: declínio vertiginoso da extração do ouro de aluvião nas lavras.\n- **Etapa 2:** Observar a reação da metrópole: acusando os colonos de contrabando, a Coroa manteve a cota compulsória de cem arrobas anuais e ameaçou aplicar a Derrama (cobrança forçada sobre os bens dos cidadãos).\n- **Etapa 3:** Concluir que essa contradição estrutural mobilizou a elite letrada e proprietária de Vila Rica em torno do movimento republicano e emancipacionista da Inconfidência Mineira."
    ),
    # Q49 (D)
    (
        "Avalie a representação iconográfica do Barroco Mineiro nas pinturas de Manoel da Costa Ataíde, especificamente no teto da Igreja de São Francisco de Assis em Ouro Preto. A inovação estética do artista residiu em:",
        [
            "Importar telas prontas diretamente de pintores flamengos e assinar as obras sem realizar modificações na composição.",
            "Retratar o rei de Portugal com vestimentas indígenas caetés para homenagear os povos nativos das montanhas.",
            "Pintar unicamente figuras geométricas abstratas sem qualquer alusão a personagens da tradição cristã ocidental.",
            "Subverter os padrões eurocêntricos ao pintar a Virgem Maria e os querubins com traços fisionômicos mestiços e mulatos.",
            "Copiar estritamente as instruções anatômicas greco-romanas clássicas que proibiam a representação de rostos humanos nos tetos."
        ],
        "D",
        "- **Etapa 1:** Compreender a estética do Barroco e Rococó mineiro: apropriação e recriação local das formas sacras europeias no contexto colonial.\n- **Etapa 2:** Analisar a intervenção artística de Mestre Ataíde: inserção de modelos locais, rostos mestiços e a feição mulata na representação de Nossa Senhora da Porciúncula e de seus anjos.\n- **Etapa 3:** Concluir que essa inovação estética constituiu uma ruptura simbólica com o racismo estético eurocêntrico, afirmando visualmente a identidade mestiça da população mineira."
    ),
    # Q50 (E)
    (
        "No âmbito das dinâmicas de abastecimento e integração econômica, examine o papel desempenhado pelo tropeiro nas rotas coloniais. Além do transporte de víveres e muares, o tropeirismo funcionou sociologicamente como:",
        [
            "Um mecanismo de segregação territorial que bloqueava o contato cultural entre os habitantes de diferentes capitanias.",
            "Um exército mercenário a serviço exclusivo dos emboabas para fechar as rotas comerciais marítimas do porto do Rio de Janeiro.",
            "Um corpo de funcionários régios encarregados de queimar todas as correspondências e livros impressos que circulassem na colônia.",
            "Um conjunto de ordens monásticas que impunha o silêncio absoluto e o isolamento meditativo durante todas as viagens.",
            "Um poderoso vetor de circulação cultural, gastronômica, linguística e de transmissão oral de notícias e ideias políticas pelo interior do Brasil."
        ],
        "E",
        "- **Etapa 1:** Analisar a prática itinerante das tropas de mulas: viagens de meses interligando Rio Grande do Sul, Paraná, São Paulo, Rio de Janeiro e Minas Gerais.\n- **Etapa 2:** Observar os impactos materiais e culturais: difusão de hábitos culinários (feijão tropeiro), vocabulário comum, pousos que deram origem a vilas e cidades ao longo dos caminhos.\n- **Etapa 3:** Concluir que os tropeiros operavam como verdadeiros correios humanos da época, transmitindo relatos, opiniões críticas sobre o fisco régio e ideários políticos rebeldes pelo interior colonial."
    ),
    # Q51 (A)
    (
        "Considere o texto historiográfico sobre a circulação mercantil no século XVIII:\n\n'A Feira de Sorocaba converteu-se no nó górdio do comércio colonial interno. Ali se encontravam os criadores dos campos do Sul com os compradores vindos das lavras mineiras e das lavouras paulistas. O muar não era apenas mercadoria: era a própria condição de viabilidade de todo o sistema produtivo do ouro.'\n(HOLANDA, Sérgio Buarque de. História Geral da Civilização Brasileira. Adaptado).\n\nCom base no texto e nos conhecimentos sobre a logística colonial, a centralidade das tropas de muares decorria do fato de que:",
        [
            "A topografia montanhosa das Minas Gerais e a precariedade dos caminhos impediam o uso de carroças, tornando o passo seguro e a rusticidade das mulas essenciais ao transporte de cargas.",
            "A lei colonial proibia expressamente o uso de cavalos em qualquer território localizado ao sul da capitania da Bahia.",
            "Os mineradores utilizavam os muares exclusivamente para consumo de carne nos açougues municipais de Ouro Preto.",
            "As mulas eram os únicos animais domesticados capazes de farejar pepitas de ouro sob o cascalho dos rios de montanha.",
            "Os bandeirantes paulistas haviam exterminado todos os rebanhos de gado bovino durante as campanhas militares contra os jesuítas."
        ],
        "A",
        "- **Etapa 1:** Compreender o relevo geográfico das serras de Minas Gerais: encostas íngremes, despenhadeiros, vales profundos e inexistência de estradas planas carroçáveis.\n- **Etapa 2:** Analisar as qualidades biológicas e operacionais do muar: animal híbrido de força excepcional, resistência a longos jejuns e passo firme em terrenos pedregosos e escorregadios.\n- **Etapa 3:** Concluir que a manutenção do abastecimento alimentar, do trânsito de ferramentas de ferro e da remessa do ouro dependia de forma insubstituível da logística das tropas de mulas negociadas em Sorocaba."
    ),
    # Q52 (B)
    (
        "Analise a seguinte reflexão sociológica sobre a condição dos libertos em Minas Gerais:\n\n'A obtenção da carta de alforria em Minas Gerais marcava o término da escravidão formal, mas inaugurava uma nova e complexa batalha pela sobrevivência social. O forro continuava imerso em uma sociedade estamental e racializada, onde a marca da cor limitava o exercício de direitos e a ocupação de cargos honoríficos.'\n(PAIVA, Eduardo França. Escravidão e Universo Cultural na Colônia. Adaptado).\n\nA partir da reflexão apresentada, constata-se que a alforria no contexto colonial mineiro:",
        [
            "Equiparava juridicamente o liberto à fidalguia portuguesa, garantindo-lhe pensões vitalícias pagas pelo tesouro da Coroa.",
            "Conferia liberdade jurídica civil, mas não assegurava igualdade de direitos políticos nem eliminava o preconceito de cor e as barreiras estamentais da sociedade colonial.",
            "Obrigava o recém-liberto a prestar serviço militar não remunerado de guarda pessoal nas Casas de Fundição até o fim de sua vida.",
            "Era cancelada compulsoriamente pelo Senado da Câmara caso o alforriado demonstrasse capacidade de enriquecimento pessoal através do comércio.",
            "Isentava o indivíduo de qualquer tributação e concedia a ele o direito de fundar corporações monásticas exclusivas de padres negros."
        ],
        "B",
        "- **Etapa 1:** Diferenciar liberdade jurídica civil (cessação da condição de propriedade de outrem) de cidadania plena e igualdade social.\n- **Etapa 2:** Observar a ordem estamental luso-brasileira: estatutos de pureza de sangue e preconceito racial barravam o acesso de homens de cor a ordens nobiliárquicas, câmaras municipais e alta burocracia.\n- **Etapa 3:** Concluir que a alforria permitia a reorganização da vida econômica do trabalhador, mas o mantinha sob permanente vigilância policial e vulnerabilidade na base da sociedade livre."
    ),
    # Q53 (C)
    (
        "Examine o seguinte relato sobre a repressão aos trabalhadores livres e desocupados em Minas Gerais:\n\n'Os governadores e ouvidores régios viam com pânico a massa de vadios, garimpeiros itinerantes e forros que povoavam as cercanias das lavras. Para essa população sem eira nem beira, a Coroa reservava o recrutamento forçado para tropas de fronteira e o degredo.'\n(SOUZA, Laura de Mello e. Desclassificados do Ouro. Adaptado).\n\nA perseguição sistemática do aparelho colonial contra os 'desclassificados do ouro' decorria da necessidade de:",
        [
            "Conceder terras públicas e lotes de lavras gratuitamente para que todos os desocupados se transformassem em agricultores prósperos.",
            "Proteger os desvalidos contra a exploração dos grandes comerciantes reinóis através de leis trabalhistas garantidas por juízes de fora.",
            "Impor a disciplina social sobre uma população volante que desafiava a ordem senhorial, sonegava o Quinto e ameaçava a estabilidade política da capitania.",
            "Transformar os garimpeiros empobrecidos em clérigos católicos para rezar missas diárias nas capelas do Arraial do Tijuco.",
            "Garantir a emigração em massa desses homens para as províncias espanholas de Buenos Aires a fim de povoar o Prata."
        ],
        "C",
        "- **Etapa 1:** Analisar a figura sociológica dos 'desclassificados': indivíduos livres que não eram grandes mineradores nem escravos de eito, vivendo de pequenos serviços ou da faiscagem clandestina.\n- **Etapa 2:** Compreender a visão estamental da Coroa: a itinerância e o desemprego eram interpretados como ameaça potencial de desordem, motim e desvio de ouro tributável.\n- **Etapa 3:** Concluir que a política colonial combinava vigilância penal draconiana, prisões arbitrárias e recrutamento militar forçado para enquadrar a população marginalizada nas exigências da ordem fiscal metropolitana."
    ),
    # Q54 (D)
    (
        "Sobre o papel das técnicas africanas na exploração das lavras e faisqueiras coloniais, historiadores contemporâneos têm enfatizado a importância da agência tecnológica dos povos escravizados. Essa abordagem destaca que:",
        [
            "Os colonos portugueses trouxeram dos portos de Lisboa toda a tecnologia avançada de perfuração de rochas e purificação química do ouro.",
            "Os escravizados africanos desconheciam por completo qualquer atividade de mineração e foram instruídos unicamente pelos jesuítas nos arraiais.",
            "A mineração mineira foi integralmente planejada e executada por engenheiros de minas formados nas universidades da Inglaterra e da Alemanha.",
            "Os saberes tradicionais trazidos por africanos sobre metalurgia, cursos d'água e identificação de veios minerais foram elementos decisivos para o êxito econômico da extração nas montanhas.",
            "A Coroa portuguesa rejeitou terminantemente qualquer método tradicional de trabalho trazido do continente africano, punindo seu uso nas lavras."
        ],
        "D",
        "- **Etapa 1:** Reconhecer que Portugal não possuía tradição nem conhecimentos práticos avançados de mineração aurífera de grande porte no século XVII.\n- **Etapa 2:** Analisar a procedência dos povos africanos traficados: regiões da Costa da Mina com longa história milenar de extração, fundição e tratamento de metais preciosos.\n- **Etapa 3:** Concluir que a transferência compulsória desses saberes tecnológicos e empíricos pelos cativos foi condição indispensável para a viabilidade e o enriquecimento das lavras na colônia."
    ),
    # Q55 (E)
    (
        "Considere o texto a seguir sobre as 'negras de ganho' nas vilas de Minas Gerais:\n\n'O tabuleiro sobre a cabeça não era apenas um meio de transporte de quitutes; era o próprio suporte material de uma rede de circulação monetária e social. Pelo tabuleiro, mulheres escravizadas e forras alimentavam a cidade e acumulavam fundos de redenção pessoal e familiar.'\n(DIAS, Maria Odila Leite da Silva. Quotidiano e Poder em São Paulo no Século XIX. Adaptado).\n\nCom base na análise da historiadora e no contexto do século XVIII mineiro, constata-se que a atuação das mulheres de tabuleiro nas feiras coloniais:",
        [
            "Subordinava inteiramente a mulher negra à autoridade doméstica de suas senhoras, impedindo-as de manter qualquer contato com fregueses na praça.",
            "Gerava conflitos violentos com as autoridades religiosas porque as quitandeiras se recusavam terminantemente a vender alimentos a pessoas católicas.",
            "Operava como um setor econômico secundário e irrelevante, sem qualquer repercussão no abastecimento diário dos centros urbanos.",
            "Provocou a falência dos grandes comerciantes reinóis de farinha de trigo, que foram forçados a abandonar as vilas coloniais.",
            "Expressava a centralidade do trabalho feminino negro na sustentação do abastecimento urbano popular e na conquista da autonomia econômica e jurídica."
        ],
        "E",
        "- **Etapa 1:** Analisar a inserção das mulheres escravizadas e forras no comércio miúdo urbano: venda de alimentos preparados, doces, raízes e farinhas.\n- **Etapa 2:** Observar o papel econômico e social: abastecimento da população trabalhadora e pobre nas feiras de rua e esquinas de grande movimento.\n- **Etapa 3:** Concluir que essa atividade constituiu um dos mais dinâmicos vetores de emancipação feminina negra na colônia, viabilizando o acúmulo de pecúlio e a libertação de núcleos familiares inteiros."
    ),
    # Q56 (A)
    (
        "Analise o quadro comparativo sobre as formas de extração de ouro no Brasil colonial:\n\n| Característica | Modalidade X | Modalidade Y |\n| :--- | :--- | :--- |\n| Escopo e Capital | Grande porte, infraestrutura pesada | Pequeno porte, itinerante e individualizada |\n| Força de Trabalho | Grandes grupos de escravizados | Faiscador livre pobre ou escravo com bateia |\n| Obras Estruturais | Represas, aquedutos, desvio de rios | Lavagem em barrancos de córregos e leitos |\n\nAs modalidades X e Y descritas no quadro correspondem, respectivamente, a:",
        [
            "Lavras e Faisqueiras.",
            "Faisqueiras e Engenhos reais.",
            "Seringais e Feitorias atlânticas.",
            "Companhias de comércio e Sesmarias agrícolas.",
            "Missões jesuíticas e Fazendas de gado."
        ],
        "A",
        "- **Etapa 1:** Analisar as características da Modalidade X: vultoso capital, emprego de muitos escravizados, infraestrutura pesada de canalização e represas (definição clássica das Lavras).\n- **Etapa 2:** Analisar as características da Modalidade Y: trabalho rústico, bateia individual, ausência de grandes obras, itinerância ao longo dos leitos (definição clássica das Faisqueiras).\n- **Etapa 3:** Concluir que as duas categorias definem a estrutura dual e polarizada da mineração de ouro no século XVIII colonial brasileiro."
    ),
    # Q57 (B)
    (
        "A formação do complexo urbano de Vila Rica favoreceu o surgimento de confrarias artísticas e musicais de grande sofisticação. Sobre a produção musical sacra em Minas Gerais no século XVIII, pesquisas documentais indicam que:",
        [
            "A música sacra nas igrejas coloniais era composta exclusivamente por padres franciscanos nascidos em Roma e trazidos por ordem do papa.",
            "A grande maioria dos compositores e mestres de capela era formada por homens pardos livres que compunham peças eruditas polifônicas de alta complexidade técnica.",
            "Os instrumentos musicais europeus foram totalmente banidos pelo Senado da Câmara, sendo substituídos por tambores tribais nos altares católicos.",
            "Não havia nenhuma atividade musical nas capitanias do interior em virtude da ausência completa de partituras e de instrumentos de corda.",
            "As orquestras eram formadas apenas por oficiais militares portugueses que tocavam marchas de guerra durante as celebrações da missa."
        ],
        "B",
        "- **Etapa 1:** Investigar o florescimento cultural das cidades do ouro: além da arquitetura e escultura, Minas conheceu uma extraordinária escola de música sacra barroca e clássica.\n- **Etapa 2:** Identificar os protagonistas: corporações de músicos e compositores mulatos e livres (como Emerico Lobo de Mesquita) que atuavam nas irmandades leigas.\n- **Etapa 3:** Concluir que a polifonia sacra mineira expressou a erudição técnica e a afirmação cultural das camadas mestiças urbanas no coração dos templos coloniais."
    ),
    # Q58 (C)
    (
        "Em relação ao impacto tributário da mineração e aos conflitos políticos subsequentes, examine a correlação entre a 'Derrama' e o projeto republicano dos inconfidentes de 1789. Os líderes do movimento planejavam deflagrar a insurreição no momento em que:",
        [
            "A frota marítima espanhola desembarcasse tropas militares na baía de Guanabara para expulsar os comerciantes britânicos.",
            "O governador de Minas Gerais anunciasse a doação de todas as fazendas da capitania aos escravizados de ganho de Vila Rica.",
            "A autoridade metropolitana decretasse a cobrança compulsória da Derrama, aproveitando a indignação e o pânico da população contra o fisco régio.",
            "O papa publicasse uma bula declarando que todo o ouro do mundo colonial pertencia aos reis da França.",
            "As Casas de Fundição abolissem o imposto do Quinto e distribuíssem barras de ouro comemorativas a todos os habitantes."
        ],
        "C",
        "- **Etapa 1:** Compreender a Derrama: mecanismo fiscal de cobrança violenta e compulsória de bens dos colonos para cobrir a cota anual de cem arrobas devida ao Quinto.\n- **Etapa 2:** Identificar a estratégia dos inconfidentes: usar o dia do anúncio da Derrama como estopim político, esperando a adesão imediata da população exasperada pela penhora de seus bens.\n- **Etapa 3:** Concluir que o descontentamento tributário foi o catalisador que articulou as ideias republicanas e iluministas da elite mineira contra o domínio metropolitano colonial."
    ),
    # Q59 (D)
    (
        "Considere a hipótese formulada por historiadores contemporâneos acerca da 'sociedade de ordens' em Minas Gerais:\n\n'Minas Gerais não foi uma exceção anômala à escravidão colonial, mas seu laboratório mais multifacetado. A cidade não destruiu a escravidão; ela conferiu-lhe uma plasticidade inédita, multiplicando as clivagens sociais entre homens livres, forros, escravos de ganho e cativos de eito.'\n(PAIVA, Eduardo França. Escravidão e Universo Cultural na Colônia. Adaptado).\n\nA partir da interpretação do historiador, conclui-se que o processo de urbanização no século XVIII mineiro:",
        [
            "Extinguiu a estratificação estamental colonial ao assegurar que todos os habitantes desfrutassem de igual poder aquisitivo.",
            "Impediu que novas formas de trabalho livre surgissem, mantendo apenas a relação clássica entre senhor de engenho e escravo de canavial.",
            "Provocou o isolamento total da colônia, cancelando qualquer contato com o mercado mercantil atlântico.",
            "Complexificou as relações sociais e de trabalho sem dissolver o fundamento escravista e hierárquico da ordem colonial luso-brasileira.",
            "Transformou as montanhas de Minas em um estado comunista independente com abolição do direito de herança e de propriedade senhorial."
        ],
        "D",
        "- **Etapa 1:** Analisar o conceito de complexificação social: a urbanização fez proliferar posições intermediárias (desclassificados, negros de ganho, forros, artesãos, tropeiros).\n- **Etapa 2:** Observar a persistência estrutural: a ordem jurídica colonial manteve a escravidão como base estrutural da economia e a supremacia senhorial inabalada.\n- **Etapa 3:** Concluir que a diversificação dos ofícios não significou democratização da sociedade, mas sim a adaptação funcional e refinada da hierarquia escravista às demandas do meio urbano."
    ),
    # Q60 (E)
    (
        "Analise a influência dos fluxos auríferos do Brasil no cenário geopolítico e econômico internacional do século XVIII. A drenagem sistemática do ouro de Minas Gerais para a Grã-Bretanha, mediada por Portugal, teve como repercussão histórica:",
        [
            "O empobrecimento imediato das indústrias têxteis inglesas em razão da desvalorização mundial de moedas metálicas de ouro.",
            "A declaração de falência da coroa britânica perante os tribunais civis da cidade de Lisboa.",
            "A criação do primeiro banco central socialista em território português sob controle dos líderes da Inconfidência Mineira.",
            "O retorno de toda a economia europeia ao sistema de trocas diretas mercantis sem uso de moedas monetárias.",
            "O aumento da liquidez financeira e a acumulação de capital monetário que impulsionaram a expansão prévia da Revolução Industrial na Inglaterra."
        ],
        "E",
        "- **Etapa 1:** Observar a rota do ouro colonial: das jazidas de Minas para as Casas de Fundição, de lá para os cofres do rei em Lisboa.\n- **Etapa 2:** Analisar a relação dependente luso-britânica: as compras de tecidos manufaturados ingleses por Portugal (Tratado de Methuen) canalizavam o ouro diretamente para os bancos de Londres.\n- **Etapa 3:** Concluir que a massa colossal de metal precioso brasileiro forneceu liquidez monetária e acúmulo de capital essenciais para o financiamento das inovações e da infraestrutura da Revolução Industrial britânica."
    )
]

def generate_full_markdown():
    # Verifica gabaritos
    all_questions = basic_list + inter_list + diff_list
    assert len(all_questions) == 60, f"Total deve ser 60, temos {len(all_questions)}"
    
    gabaritos = [q[2] for q in all_questions]
    counts = collections.Counter(gabaritos)
    print("Total de questões:", len(all_questions))
    print("Contagem de gabaritos:", counts)
    
    # Verifica streaks
    max_streak = 1
    cur_streak = 1
    for i in range(1, len(gabaritos)):
        if gabaritos[i] == gabaritos[i-1]:
            cur_streak += 1
            if cur_streak > max_streak:
                max_streak = cur_streak
        else:
            cur_streak = 1
    print("Maior repetição consecutiva:", max_streak)
    assert max_streak <= 1, f"Streak máximo violado: {max_streak}"
    assert all(counts[k] == 12 for k in 'ABCDE'), f"Desbalanceamento de gabarito: {counts}"
    
    # Validação anti-pedantismo
    pedant_patterns = [
        r'\bprescind\w*\b', r'\bimprescind\w*\b', r'\binexor\w*\b', r'\bidiossincra\w*\b',
        r'\banátema\b', r'\bprerrogativa\w*\b', r'\bcorrobor\w*\b', r'\bintrínsec[oa]s?\b',
        r'\bextrínsec[oa]s?\b', r'\bdicotomi\w*\b', r'\bsubjacente\w*\b', r'\befêmer[oa]s?\b',
        r'\bmitigar\b', r'\bfomentar\b', r'\bhegemônic\w*\b', r'\bepistemológic\w*\b',
        r'\bontológic\w*\b', r'\baxiológic\w*\b', r'\bteleológic\w*\b', r'\bhermenêutic\w*\b',
        r'\bpropedêutic\w*\b', r'\bvernáculo\b', r'\bqui-la\b', r'\bfi-lo\b', r'\bfizerdes\b',
        r'\baqueloutro\w*\b', r'\bprecípu[oa]s?\b', r'\bdestarte\b', r'\bsupracitad[oa]s?\b',
        r'\bconsubstancia\w*\b', r'\bdepreende-se\b', r'\bassertiva\w*\b', r'\bmormente\b',
        r'\bno tocante a\b', r'\bdirimir\b', r'\bensejar\b', r'\bauferir\b'
    ]
    for q_idx, (enun, opts, gab, resol) in enumerate(all_questions, 1):
        full_text = f"{enun} {' '.join(opts)} {resol}"
        for pat in pedant_patterns:
            m = re.search(pat, full_text, re.IGNORECASE)
            if m:
                raise ValueError(f"ERRO: Palavra pedante detectada na Questão {q_idx}: '{m.group(0)}'")
    
    slug_objeto = "em-his-c17-economia-mineradora-trabalho-urbano-brasil-seculo-xviii"
    habilidade = "EM13CHS104, EM13CHS201, EM13CHS401, EM13CHS402"
    
    lines = [
        "---",
        'série: "Ensino Médio"',
        'disciplina: "História"',
        'objeto_de_conhecimento: "As Transformações no Mundo do Trabalho com a Descoberta do Ouro e Diamantes: O Trabalho Escravizado nas Lavras e Faisqueiras das Minas Gerais (Falta de Segurança, Mortalidade e Trabalho Aquático); A Complexificação Social Urbana: O Surgimento dos \'Negros de Ganho\' e \'Negras de Tabuleiro\' (Comércio Ambulante, Aluguel de Serviços e Compra de Cartas de Alforria); O Desenvolvimento de Ofícios Urbanos Livres: Tropeiros, Ourives, Marceneiros, Cirurgiões-Barbeiros e Artistas; A Formação de uma Classe Média Colonial."',
        'ebook_fonte: "em-his-c17-economia-mineradora-trabalho-urbano-brasil-seculo-xviii.md"',
        'habilidades: "EM13CHS104, EM13CHS201, EM13CHS401, EM13CHS402"',
        "total_exercicios: 60",
        "distribuicao:",
        "  basico: 20",
        "  intermediario: 20",
        "  dificil: 20",
        "---",
        "",
        "# Exercícios — A Economia Mineradora e a Diversificação do Trabalho Urbano no Brasil do Século XVIII",
        "",
        "## Nível Básico (Questões 1-20)",
        ""
    ]
    
    letras = ["a", "b", "c", "d", "e"]
    
    # Nível Básico
    for i, (enun, opts, gab, resol) in enumerate(basic_list, 1):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CHS104 | dificuldade: basico | objeto: {slug_objeto} -->")
        lines.append(f"### Questão {i}")
        lines.append(enun)
        lines.append("")
        for j, opt in enumerate(opts):
            lines.append(f"{letras[j]}) {opt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab}")
        lines.append(f"**Resolução:** {resol}")
        lines.append("")
    
    # Nível Intermediário
    lines.append("## Nível Intermediário (Questões 21-40)")
    lines.append("")
    for i, (enun, opts, gab, resol) in enumerate(inter_list, 21):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CHS201 | dificuldade: intermediario | objeto: {slug_objeto} -->")
        lines.append(f"### Questão {i}")
        lines.append(enun)
        lines.append("")
        for j, opt in enumerate(opts):
            lines.append(f"{letras[j]}) {opt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab}")
        lines.append(f"**Resolução:** {resol}")
        lines.append("")
        
    # Nível Difícil
    lines.append("## Nível Difícil (Questões 41-60)")
    lines.append("")
    for i, (enun, opts, gab, resol) in enumerate(diff_list, 41):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CHS401 | dificuldade: dificil | objeto: {slug_objeto} -->")
        lines.append(f"### Questão {i}")
        lines.append(enun)
        lines.append("")
        for j, opt in enumerate(opts):
            lines.append(f"{letras[j]}) {opt}")
        lines.append("")
        lines.append(f"**Gabarito:** {gab}")
        lines.append(f"**Resolução Detalhada:**")
        lines.append(resol)
        lines.append("")
        
    # Referências
    lines.append("## Referências")
    lines.append("")
    lines.append("- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**. Área de Ciências Humanas e Sociais Aplicadas no Ensino Médio. Brasília: MEC/SEB, 2018.")
    lines.append("- HOLANDA, Sérgio Buarque de (Org.). **História Geral da Civilização Brasileira (Tomo I: A Época Colonial, v. 2)**. 8. ed. Rio de Janeiro: Bertrand Brasil, 1989.")
    lines.append("- PAIVA, Eduardo França. **Escravidão e Universo Cultural na Colônia: Minas Gerais, século XVIII**. Belo Horizonte: Editora UFMG, 2001.")
    lines.append("- PRADO JÚNIOR, Caio. **Formação do Brasil Contemporâneo: colônia**. São Paulo: Companhia das Letras, 2011.")
    lines.append("- SCARANO, Julita. **Devoção e Escravidão: a Irmandade de Nossa Senhora do Rosário dos Pretos no Distrito Diamantino no século XVIII**. São Paulo: Companhia Editora Nacional, 1975.")
    lines.append("- SIMMEL, Georg. **Filosofia do Dinheiro**. Tradução de Maria Luiza X. de A. Borges. São Paulo: Paz e Terra, 2021.")
    lines.append("- SOUZA, Laura de Mello e. **Desclassificados do Ouro: a pobreza mineira no século XVIII**. 4. ed. Rio de Janeiro: Graal, 2004.")
    lines.append("- SOUZA, Laura de Mello e. **O Diabo e a Terra de Santa Cruz: feitiçaria e religiosidade popular no Brasil colonial**. São Paulo: Companhia das Letras, 1986.")

    return "\n".join(lines)

if __name__ == "__main__":
    content = generate_full_markdown()
    draft_path = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\temp_draft_c17.md"
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Rascunho gravado em: {draft_path}")
    
    final_path = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\content\medio\volume-unico\historia\eixo-2-trabalho-producao\cap-17-economia-mineradora-trabalho-urbano-brasil-seculo-xviii\ebooks\em-his-c17-economia-mineradora-trabalho-urbano-brasil-seculo-xviii-exercicios.md"
    validator_cmd = ["python", "validador_educamob.py", draft_path, final_path]
    
    print("Executando validador oficial...")
    result = subprocess.run(validator_cmd, capture_output=True, text=True, cwd=r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra")
    print("OUTPUT DO VALIDADOR:\n" + result.stdout)
    if result.stderr:
        print("STDERR:\n" + result.stderr)
        
    if result.returncode == 0:
        print("Sucesso absoluto! Capítulo 17 validado e salvo com Exit Code 0.")
    else:
        print(f"FALHA na validação (Exit Code {result.returncode}). Verifique os erros acima.")
        exit(1)

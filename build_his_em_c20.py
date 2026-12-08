import re
import collections
import subprocess
import os

basic_list = [
    # Q01 (A)
    (
        "A lei imperial de 4 de setembro de 1850 que extinguiu em definitivo o tráfico transatlântico de africanos escravizados para o Brasil foi a:",
        [
            "Lei Eusébio de Queirós.",
            "Lei Áurea.",
            "Lei do Ventre Livre.",
            "Lei dos Sexagenários.",
            "Lei de Terras."
        ],
        "A",
        "A Lei Eusébio de Queirós encerrou o comércio transatlântico de cativos em 1850, respondendo às pressões militares da armada britânica decorrentes do Bill Aberdeen."
    ),
    # Q02 (B)
    (
        "Sancionada apenas duas semanas após o término do tráfico de escravizados, a Lei de Terras (Lei nº 601 de 1850) estabeleceu que as terras públicas só poderiam ser adquiridas por meio de:",
        [
            "Doação hereditária para famílias que comprovassem descendência indígena.",
            "Compra em dinheiro vivo em leilão público com pagamento integral à vista.",
            "Ocupação simples e pacífica acompanhada do cultivo de hortaliças.",
            "Concessão gratuita para imigrantes oriundos de colônias francesas.",
            "Sorteio anual realizado pelas câmaras municipais do interior paulista."
        ],
        "B",
        "A Lei de Terras de 1850 extinguiu a posse por ocupação e determinou que o acesso à terra pública devoluta ocorreria exclusivamente pela compra em leilão com pagamento em dinheiro à vista."
    ),
    # Q03 (C)
    (
        "A interrupção forçada do tráfico negreiro atlântico em 1850 provocou uma grande redistribuição interna da mão de obra escravizada no Brasil. Esse fluxo interno ficou conhecido como:",
        [
            "Transmigração amazônica.",
            "Êxodo da borracha.",
            "Tráfico interprovincial.",
            "Corveia nordestina.",
            "Bandeirismo moderno."
        ],
        "C",
        "O tráfico interprovincial deslocou mais de cem mil escravizados das lavouras decadentes de cana do Nordeste e do Sul para suprir a demanda urgente dos cafezais do Sudeste."
    ),
    # Q04 (D)
    (
        "A primeira experiência de trabalho livre com imigrantes europeus na lavoura cafeeira paulista, marcada pelo endividamento dos colonos suíços e alemães na Fazenda Ibicaba, denominou-se:",
        [
            "Colonato subvencionado.",
            "Trabalho assalariado puro.",
            "Mita cafeeira.",
            "Sistema de parceria.",
            "Cooperativa agrária de eito."
        ],
        "D",
        "O Sistema de Parceria, implantado pelo Senador Vergueiro na Fazenda Ibicaba, faliu ao gerar servidão por dívidas: o colono devia o custo de sua viagem e mantimentos aos preços abusivos do armazém da fazenda."
    ),
    # Q05 (E)
    (
        "A revolta dos imigrantes europeus ocorrida na Fazenda Ibicaba em 1856 contra os maus-tratos dos capatazes e a cobrança extorsiva de juros foi liderada por:",
        [
            "Luís Gama.",
            "Nicolau Vergueiro.",
            "André Rebouças.",
            "José do Patrocínio.",
            "Thomas Davatz."
        ],
        "E",
        "Thomas Davatz, professor suíço, liderou a Revolta de Ibicaba em 1856 e publicou na Europa um livro de memórias que gerou escândalo internacional e a proibição da emigração suíça para o Brasil."
    ),
    # Q06 (A)
    (
        "O modelo de organização do trabalho livre que substituiu a parceria e consagrou-se com grande êxito produtivo nas fazendas de café do Oeste Paulista foi o:",
        [
            "Colonato.",
            "Escambo indígena.",
            "Encomienda mercantil.",
            "Arrendamento feudal.",
            "Trabalho por tarefa servil."
        ],
        "A",
        "O colonato garantia passagens subvencionadas pelo Estado de São Paulo, remuneração fixa anual por mil pés tratados, pagamento por saca colhida e autorização para plantar alimentos nas entrelinhas."
    ),
    # Q07 (B)
    (
        "A Lei do Ventre Livre (Lei Rio Branco de 1871) declarava livres os filhos de mulheres escravizadas nascidos a partir daquela data, mas concedia aos senhores o direito de:",
        [
            "Matricular compulsoriamente os jovens em academias navais militares de Lisboa.",
            "Utilizar o trabalho do jovem até os 21 anos de idade a título de compensação de criação.",
            "Doar as crianças para comunidades camponesas isoladas do interior de Goiás.",
            "Exigir do Estado um lote de fazenda cafeeira no Paraná para cada recém-nascido.",
            "Emancipar imediatamente as mães escravizadas sem qualquer exigência indenizatória."
        ],
        "B",
        "A Lei de 1871 permitia ao senhor explorar a força de trabalho da criança até os 21 anos ou entregá-la ao Estado em troca de indenização pecuniária aos oito anos, mantendo a maioria nas senzalas."
    ),
    # Q08 (C)
    (
        "A Lei dos Sexagenários (Lei Saraiva-Cotegipe de 1885), embora libertasse formalmente cativos com mais de sessenta anos, trazia a exigência patronal de:",
        [
            "Prestação obrigatória de serviço militar nas fronteiras platinas por dez anos.",
            "Pagamento de uma pensão mensal vitalícia dos ex-escravizados aos seus antigos donos.",
            "Prestação de trabalho gratuito indenizatório ao senhor por mais três anos consecutivos.",
            "Exílio compulsório para os portos de Angola em navios fretados pela Marinha imperial.",
            "Transferência imediata da tutela dos idosos para os tribunais eclesiásticos de Roma."
        ],
        "C",
        "A Lei de 1885 exigia três anos de trabalho indenizatório gratuito adicional dos idosos e funcionou na prática como um descarte senhorial de trabalhadores desgastados e doentes."
    ),
    # Q09 (D)
    (
        "A política de imigração europeia subvencionada por fundos públicos no final do século XIX foi profundamente influenciada por uma ideologia racista pseudocientífica conhecida como:",
        [
            "Democracia racial freyriana.",
            "Pan-africanismo agrário.",
            "Socialismo libertário comunitário.",
            "Tese do branqueamento da população.",
            "Indigenismo romântico tupi."
        ],
        "D",
        "A ideologia do branqueamento, baseada no racismo científico europeu, postulava que a vinda em massa de imigrantes brancos 'clarearia' a população brasileira, eliminando os traços negros em poucas gerações."
    ),
    # Q10 (E)
    (
        "A Lei Áurea, sancionada pela Princesa Isabel em 13 de maio de 1888, aboliu formalmente a escravidão no território brasileiro, mas caracterizou-se historicamente por:",
        [
            "Conceder lotes de terra com títulos de posse a todas as famílias negras libertas.",
            "Pagar indenizações vultosas aos ex-escravizados pelos séculos de trabalho forçado.",
            "Garantir acesso automático de todos os libertos ao ensino superior gratuito.",
            "Instituir cotas de representação parlamentar para deputados negros na Câmara.",
            "Não prever qualquer indenização, reforma agrária, moradia ou assistência social aos libertos."
        ],
        "E",
        "A Lei Áurea extinguiu a escravidão jurídica com apenas dois artigos, jogando a população negra na rua sem terra, sem compensação financeira e sem políticas públicas de integração cidadã."
    ),
    # Q11 (A)
    (
        "No Código Penal da República promulgado em 1890, qual contravenção penal foi utilizada sistematicamente pelas polícias para encarcerar ex-escravizados que não possuíam emprego formal?",
        [
            "Crime de vadiagem.",
            "Crime de lesa-majestade.",
            "Sonegação de tributos do café.",
            "Prática de comércio exterior clandestino.",
            "Usura de empréstimos bancários."
        ],
        "A",
        "O crime de vadiagem (Artigo 399) punia quem não exercesse profissão ou ofício lícito comprovável, funcionando como ferramenta de perseguição e encarceramento da população negra no pós-abolição."
    ),
    # Q12 (B)
    (
        "O Código Penal republicano de 1890 também criminalizou expressamente uma manifestação cultural e de defesa física de matriz afro-brasileira nas praças públicas, tipificando o crime de:",
        [
            "Samba de roda.",
            "Capoeiragem.",
            "Baque virado.",
            "Jongo colonial.",
            "Maracatu de baque solto."
        ],
        "B",
        "Os artigos 402 a 404 do Código de 1890 proibiram a capoeira em vias públicas com penas de prisão celular e trabalhos forçados, visando desarticular redes de solidariedade e autodefesa negra."
    ),
    # Q13 (C)
    (
        "Qual intelectual e advogado negro autodidata destacou-se em São Paulo ao libertar mais de quinhentos escravizados nos tribunais utilizando a lei de proibição do tráfico de 1831?",
        [
            "Joaquim Nabuco.",
            "José Bonifácio.",
            "Luís Gama.",
            "Castro Alves.",
            "Ruy Barbosa."
        ],
        "C",
        "Luís Gama, ex-escravizado, jornalista e rábula genial, usou o direito para libertar centenas de cativos que haviam entrado ilegalmente no Brasil após 1831, tornando-se patrono do abolicionismo radical."
    ),
    # Q14 (D)
    (
        "O engenheiro negro e líder abolicionista que defendeu a necessidade imperiosa de vincular o fim da escravidão a uma ampla reforma agrária democratizadora da terra foi:",
        [
            "Barão de Mauá.",
            "Eusébio de Queirós.",
            "Senador Vergueiro.",
            "André Rebouças.",
            "Duque de Caxias."
        ],
        "D",
        "André Rebouças formulou o conceito de 'democracia rural', alertando que a abolição seria uma farsa se não fosse acompanhada da distribuição de terras aos libertos para garantir sua autonomia econômica."
    ),
    # Q15 (E)
    (
        "A reforma urbana conduzida na capital federal entre 1902 e 1906 pelo prefeito Pereira Passos, conhecida como 'bota-abaixo', provocou no espaço social do Rio de Janeiro:",
        [
            "A construção de bairros ecológicos gratuitos para operários ao longo das praias da zona sul.",
            "O retorno de quase toda a população trabalhadora negra para as fazendas de café do Vale do Paraíba.",
            "A distribuição de moradias com luz elétrica para todos os ex-moradores dos cortiços demolidos.",
            "A extinção definitiva de qualquer distinção de classes na cidade através do transporte gratuito.",
            "A demolição de cortiços centrais e a expulsão da população pobre para os morros, acelerando a favelização."
        ],
        "E",
        "O higienismo do 'bota-abaixo' demoliu moradias populares no centro para embelezar a cidade aos moldes europeus, empurrando a população negra e pobre para as encostas dos morros (nascimento das favelas)."
    ),
    # Q16 (A)
    (
        "No livro 'Sociologia do Negro Brasileiro' (1988), o sociólogo Clóvis Moura formulou o conceito de 'marginalização estrutural do negro' para explicar que o liberto:",
        [
            "Passou de mercadoria produtiva explorada na senzala a excedente social descartável nas cidades industriais e periferias.",
            "Foi transformado imediatamente em grande acionista das companhias ferroviárias britânicas em São Paulo.",
            "Assumiu com exclusividade os cargos de juiz de direito e desembargador nas comarcas do interior.",
            "Recebeu concessões do governo imperial para administrar as fazendas de café abandonadas pelos barões.",
            "Passou a controlar todas as exportações de cacau da Bahia através de sindicatos cooperativos."
        ],
        "A",
        "Clóvis Moura demonstra que, no pós-abolição, o capitalismo concorrencial brasileiro descartou o negro, que deixou de ser o motor produtivo explorado para ser empurrado para o subemprego e a marginalidade periférica."
    ),
    # Q17 (B)
    (
        "Em 1911, na Conferência Internacional das Raças em Londres, o médico e diretor do Museu Nacional João Batista de Lacerda apresentou uma tese eugênica afirmando que:",
        [
            "A miscigenação com indígenas criaria a raça mais resistente a doenças tropicais do planeta.",
            "Em cem anos, pelo influxo contínuo de imigrantes europeus brancos, a raça negra estaria extinta no Brasil.",
            "O Brasil deveria adotar o modelo educacional das tribos iorubás para todas as escolas públicas.",
            "A língua portuguesa deveria ser substituída pelo latim clássico em todas as faculdades de medicina.",
            "As mulheres brancas deveriam ser proibidas de se casar com cidadãos nascidos no exterior."
        ],
        "B",
        "João Batista de Lacerda defendeu perante cientistas mundiais que a imigração europeia e a seleção sexual branqueriam o país, prevendo que até o início do século XXI o Brasil seria uma nação totalmente branca."
    ),
    # Q18 (C)
    (
        "O romance naturalista 'O Cortiço' (1890), de Aluísio Azevedo, reflete literariamente a mentalidade racial determinista da época ao retratar o personagem português Jerônimo, que:",
        [
            "Enriquece na corte imperial ao fundar uma grande indústria química em Niterói.",
            "Lidera a greve geral dos trabalhadores do porto do Rio de Janeiro contra o trabalho forçado.",
            "Sofre uma suposta degeneração física e moral ao entrar em contato com o clima tropical e o samba do cortiço.",
            "Resolve doar todos os seus bens para financiar asilos de idosos escravizados libertos pela Lei Áurea.",
            "Torna-se monge beneditino para combater a influência de cientistas positivistas na capital."
        ],
        "C",
        "Aluísio Azevedo expressou o determinismo do Naturalismo em que o meio, a raça e o momento moldam o destino humano, mostrando a 'queda' do colono disciplinado Jerônimo perante o meio tropical mestiço."
    ),
    # Q19 (D)
    (
        "O sociólogo José de Souza Martins sintetizou a lógica estrutural da Lei de Terras de 1850 com a célebre fórmula:",
        [
            "'A terra aos que nela trabalham e produzem o pão com a enxada'.",
            "'A colônia aos nobres e o porto aos mercadores britânicos'.",
            "'O campo para o gado e as cidades para os engenheiros a vapor'.",
            "'Para libertar o homem, foi necessário primeiro prender a terra'.",
            "'A liberdade civil caminha junto com a distribuição de sesmarias gratuitas'."
        ],
        "D",
        "Martins ressaltou que, com o fim iminente do cativeiro do homem negro, as elites precisaram prender a terra juridicamente para impedir que os trabalhadores livres tivessem acesso ao solo e recusassem o trabalho assalariado."
    ),
    # Q20 (E)
    (
        "A Hospedaria dos Imigrantes, inaugurada no bairro do Brás em São Paulo em 1887, cumpria o papel institucional prioritário de:",
        [
            "Oferecer cursos universitários de direito e medicina aos trabalhadores rurais da Itália.",
            "Organizar assembleias operárias anarquistas para planejar greves gerais contra os cafeicultores.",
            "Fabricar uniformes de gala para os batalhões da Guarda Nacional de voluntários da pátria.",
            "Exportar café despolpado diretamente para os portos de Roterdã e Hamburgo.",
            "Recepcionar, higienizar, cadastrar e distribuir os imigrantes europeus para as fazendas de café do interior."
        ],
        "E",
        "A Hospedaria do Brás funcionava como entreposto logístico governamental: acolhia levas de milhares de imigrantes recém-desembarcados em Santos, realizava inspeções sanitárias e encaminhava os colonos para os cafezais."
    )
]

inter_list = [
    # Q21 (A)
    (
        "Em 'Da Senzala à Colônia', Emília Viotti da Costa conceitua a transição para o trabalho livre no Brasil como um processo de 'modernização conservadora'. Essa definição fundamenta-se no fato de que:",
        [
            "O trabalho assalariado foi introduzido sem que a estrutura fundiária concentrada e o domínio político dos latifundiários fossem abalados.",
            "Os proprietários de fazendas foram desapropriados pelo imperador e suas terras divididas entre os ex-escravizados.",
            "A escravidão foi abolida pacificamente no século XVIII através de decretos do Marquês de Pombal.",
            "A economia cafeeira foi integralmente estatizada e os lucros distribuídos a sindicatos operários rurais.",
            "Os cafeicultores do Oeste Paulista abandonaram as plantações para investir unicamente na aviação comercial."
        ],
        "A",
        "A modernização foi conservadora porque incorporou o assalariamento e a ferrovia sem realizar reforma agrária ou alterar a subordinação social do trabalhador, mantendo o poder oligárquico intacto."
    ),
    # Q22 (B)
    (
        "A Lei de Terras de 1850 desempenhou um papel decisivo na viabilização do sistema de colonato cafeeiro no Oeste Paulista. A eficácia dessa articulação residiu em:",
        [
            "Distribuir títulos de sesmarias gratuitas a qualquer imigrante europeu que chegasse ao porto de Santos.",
            "Impedir que os colonos tivessem acesso legal à propriedade da terra, garantindo uma oferta permanente de trabalhadores submissos às fazendas.",
            "Obrigar todos os cafeicultores a ceder metade de suas plantações para a criação de gado vacum dos colonos.",
            "Permitir que os trabalhadores libertos comprassem fazendas com financiamento público concedido pelo Banco do Brasil.",
            "Isentar os pequenos posseiros rurais de qualquer pagamento de tributos ou taxas de demarcação territorial."
        ],
        "B",
        "Ao trancar a posse da terra pública devoluta e exigir compra à vista, a lei bloqueou a formação de um campesinato livre autônomo, obrigando imigrantes e nacionais pobres a trabalhar para os barões do café."
    ),
    # Q23 (C)
    (
        "Ao comparar o Sistema de Parceria da Fazenda Ibicaba com o modelo posterior do Colonato Cafeeiro, identifica-se que o fator determinante para a sustentabilidade deste último foi:",
        [
            "A recusa dos colonos italianos em receber qualquer tipo de compensação monetária pelas sacas colhidas.",
            "A volta da escravidão por dívidas com aval oficial dos tribunais da Confederação Suíça.",
            "O subsídio público da viagem pago pelo Estado e o modelo de remuneração mista que permitia cultivo de subsistência e venda de excedentes.",
            "A obrigação dos fazendeiros de entregar a propriedade das terras aos colonos após cinco anos de trabalho contínuo.",
            "O isolamento total das fazendas paulistas em relação ao mercado consumidor das cidades vizinhas."
        ],
        "C",
        "O colonato superou as falhas da parceria: o Estado arcou com o custo da passagem (eliminando a dívida inicial esmagadora) e garantiu um salário fixo somado ao direito de colher excedentes de alimentos para poupança."
    ),
    # Q24 (D)
    (
        "A historiografia contemporânea sobre o abolicionismo brasileiro desmistifica a narrativa patriarcal da Lei Áurea como mera concessão benevolente da monarquia. Essa reavaliação evidencia que a abolição foi:",
        [
            "Um plano militar secreto elaborado pelo governo dos Estados Unidos para desestabilizar a agricultura sul-americana.",
            "Uma decisão tomada em comum acordo com os fazendeiros escravocratas do Vale do Paraíba em troca de títulos nobiliárquicos.",
            "Uma manobra diplomática inspirada pela Igreja Católica para expropriar todas as fazendas cafeeiras do Sudeste.",
            "O desfecho de intensa mobilização popular, fugas em massa organizadas pelos caifazes, revoltas de senzalas e pressão do abolicionismo negro ativo.",
            "Um evento pacífico sem qualquer participação de setores populares, orquestrado unicamente por diplomatas ingleses em Genebra."
        ],
        "D",
        "A queda do cativeiro decorreu da desobediência civil generalizada dos escravizados, da articulação de intelectuais negros (Gama, Rebouças, Patrocínio), de fugas em massa e de rebeliões que tornaram o sistema ingovernável."
    ),
    # Q25 (E)
    (
        "O racismo institucional manifesto na transição do trabalho no Brasil expressou-se de forma nítida na disparidade de tratamento estatal dispensada aos imigrantes europeus e aos negros nacionais. Essa diferença revelou-se quando o Estado:",
        [
            "Concedeu pensões financeiras aos libertos e expulsou todos os imigrantes italianos das fazendas do interior.",
            "Exigiu que apenas imigrantes europeus alfabetizados pudessem residir nas colônias agrícolas do Vale do Paraíba.",
            "Proibiu o cultivo de café por estrangeiros e entregou os armazéns de exportação às irmandades religiosas negras.",
            "Determinou a devolução das terras dos barões do café aos descendentes de povos originários e quilombolas.",
            "Financiou com recursos públicos a passagem e o acolhimento dos europeus brancos, enquanto criminalizou e empurrou os negros nacionais para a marginalidade sem terra."
        ],
        "E",
        "O Estado gastou fortunas do orçamento provincial para subsidiar o imigrante europeu branco, enquanto negou qualquer política compensatória aos ex-escravizados, tipificando seus costumes como contravenção penal no Código de 1890."
    ),
    # Q26 (A)
    (
        "Na obra 'A Integração do Negro na Sociedade de Classes' (1965), Florestan Fernandes investiga as razões pelas quais o fim da escravidão não garantiu igualdade socioeconômica aos libertos. O autor conclui que:",
        [
            "O capitalismo concorrencial brasileiro herdou o preconceito colonial e relegou o negro à condição de população marginal, mantendo intacta a assimetria racial.",
            "Os ex-escravizados enriqueceram rapidamente através do comércio ambulante e superaram a elite agrária tradicional em poucas décadas.",
            "A legislação imperial garantiu a divisão equitativa de todos os cafezais entre libertos e fazendeiros em 1888.",
            "O preconceito racial desapareceu completamente no momento da assinatura da Lei Áurea em virtude da mestiçagem generalizada.",
            "A população negra rejeitou o mercado de trabalho moderno por preferir retornar compulsoriamente aos portos da África Ocidental."
        ],
        "A",
        "Florestan Fernandes demonstrou que o negro foi deixado à própria sorte, desprovido de capital material e cultural para competir no mercado assalariado, sendo empurrado para a margem da nova sociedade de classes."
    ),
    # Q27 (B)
    (
        "A criminalização do espiritismo, da magia e das práticas de curandeirismo no Código Penal de 1890 (Artigos 157 e 158) atingiu diretamente as manifestações religiosas afro-brasileiras. O objetivo político dessa perseguição residia em:",
        [
            "Estimular a expansão de templos budistas japoneses nas áreas rurais do interior paulista.",
            "Deslegitimar a religiosidade e os saberes ancestrais negros (Candomblé, Xangô), enquadrando seus rituais como crime de charlatanismo sob vigilância policial.",
            "Garantir a total autonomia das ordens religiosas jesuíticas sobre a educação pública da República.",
            "Obrigar todos os cidadãos da capital federal a prestar culto público aos heróis da Guerra do Paraguai.",
            "Impedir que médicos formados nas faculdades oficiais cobrassem honorários por cirurgias em hospitais civis."
        ],
        "B",
        "A repressão ao 'espiritismo e magia' serviu para justificar invasões de terreiros de candomblé, apreensões de tambores sagrados e prisões de sacerdotes negros, operando a perseguição cultural aos saberes afro-brasileiros."
    ),
    # Q28 (C)
    (
        "Em relação à dinâmica demográfica do tráfico interprovincial ocorrido entre 1850 e 1880 no Brasil, qual consequência política e social decorreu da concentração massiva de escravizados no Sudeste cafeeiro?",
        [
            "O fortalecimento da bancada escravocrata do Nordeste, que passou a exigir a manutenção eterna do cativeiro no Congresso.",
            "A unificação imediata de todos os governos provinciais sob a liderança militar dos estancieiros do Rio Grande do Sul.",
            "O enfraquecimento do interesse econômico das províncias do Norte e Nordeste na defesa da escravidão, facilitando o avanço do abolicionismo nessas regiões.",
            "A cessação completa das fugas de escravizados em todo o território nacional devido à redução da distância física.",
            "A concessão de cidadania política automática a todos os cativos comercializados entre as províncias do Império."
        ],
        "C",
        "Como o Nordeste vendeu a maior parte de seus escravos para o café de São Paulo e Rio de Janeiro, a elite nordestina perdeu o interesse vital em defender o escravismo, viabilizando leis emancipacionistas precoces como no Ceará (1884)."
    ),
    # Q29 (D)
    (
        "Na obra 'O Espetáculo das Raças', a historiadora Lilia Moritz Schwarcz demonstra que os cientistas e médicos das instituições acadêmicas brasileiras no final do século XIX adotaram teorias raciais deterministas com uma especificidade local. Essa adaptação consistiu em:",
        [
            "Rejeitar qualquer teoria vinda da Europa para adotar exclusivamente os princípios da medicina popular indígena.",
            "Defender que a miscigenação genética entre brancos e negros criava a raça humana superior descrita na filosofia grega.",
            "Exigir a imediata abolição de todas as prisões e hospitais psiquiátricos em virtude da perfeita saúde moral da população.",
            "Articular o determinismo biológico europeu à ideologia do branqueamento, esperando que a miscigenação com europeus clareasse a nação com o tempo.",
            "Negar a existência de qualquer distinção física ou psicológica entre os seres humanos perante a ciência médica moderna."
        ],
        "D",
        "Os intelectuais brasileiros adaptaram o pessimismo das teorias arianistas (que condenavam países mestiços ao fracasso): transformaram a miscigenação em um instrumento de branqueamento paulatino através do influxo de sangue europeu."
    ),
    # Q30 (E)
    (
        "A eclosão do fenômeno das Favelas no Rio de Janeiro no início do século XX, a começar pela ocupação do Morro da Providência, esteve intimamente ligada às transformações no mundo do trabalho e do espaço urbano porque:",
        [
            "A prefeitura distribuiu lotes de terra com saneamento e iluminação nas encostas para incentivar o turismo internacional.",
            "Os operários das indústrias automobilísticas exigiam morar nos cumes das colinas para escapar das enchentes do oceano.",
            "A Igreja Católica construiu mosteiros gigantescos nos morros e contratou ex-escravizados para cultivar videiras.",
            "O governo republicano determinou o fechamento de todas as ferrovias urbanas para forçar a população a caminhar a pé.",
            "A demolição dos cortiços centrais pelo 'bota-abaixo' de Pereira Passos e a falta de moradia acessível empurraram a população negra e pobre para as encostas sem infraestrutura."
        ],
        "E",
        "As reformas higienistas e modernizadoras de Pereira Passos expulsaram a população trabalhadora e negra do centro histórico sem dar alternativa habitacional, gerando a ocupação desassistida dos morros e a segregação urbana."
    ),
    # Q31 (A)
    (
        "A promulgação do 'Bill Aberdeen' pelo Parlamento britânico em 1845 representou um momento de grave crise diplomática entre a Inglaterra e o Império do Brasil. A legislação britânica fundamentava-se na:",
        [
            "Declaração unilateral de que navios negreiros brasileiros podiam ser interceptados, apreendidos e julgados pela armada britânica como piratas em alto-mar.",
            "Proibição da entrada de qualquer embarcação de carga britânica em portos localizados no hemisfério ocidental.",
            "Exigência de que a corte de D. Pedro II transferisse a administração da Fazenda Ibicaba para banqueiros de Londres.",
            "Ameaça de bombardear as cidades de Salvador e Recife caso o Brasil não comprasse teares a vapor imediatamente.",
            "Declaração de guerra naval aberta contra todas as nações americanas que utilizassem madeira de pau-brasil em caravelas."
        ],
        "A",
        "O Bill Aberdeen autorizou a Marinha Real britânica a apreender navios negreiros em qualquer parte do oceano e processar seus comandantes sob a acusação de pirataria, violando águas territoriais do Brasil até a Lei Eusébio de 1850."
    ),
    # Q32 (B)
    (
        "No âmbito das propostas abolicionistas radicais da década de 1880, o jornalista e tribuno negro José do Patrocínio destacou-se pela atuação na Confederação Abolicionista. Sua estratégia política apoiava-se em:",
        [
            "Defender o pagamento de indenizações milionárias aos barões do café financiadas pela emissão desenfreada de papel-moeda.",
            "Mobilizar a opinião pública urbana, articular a imprensa, organizar comícios de massas e incentivar a desobediência civil contra os cativeiros.",
            "Exigir a coroação da Princesa Isabel como imperatriz absoluta com poderes teocráticos perpétuos.",
            "Preconizar a submissão dos escravizados às ordens patronais até que a monarquia proclamasse a reforma agrária.",
            "Incentivar o alistamento voluntário de cativos para combater conflitos armados no interior da bacia do rio da Prata."
        ],
        "B",
        "José do Patrocínio utilizou os jornais da capital e a oratória vibrante nas ruas e teatros para galvanizar a população urbana contra a escravidão, legitimando as fugas de senzalas e a recusa ao cativeiro."
    ),
    # Q33 (C)
    (
        "Ao analisar os contratos de trabalho dos imigrantes no sistema de colonato no interior paulista, constata-se a importância da concessão de terrenos para lavouras de mantimentos. Essa permissão era vantajosa para os cafeicultores porque:",
        [
            "Obrigava os colonos a doar cem por cento de suas colheitas de milho para o abastecimento exclusivo da Marinha imperial.",
            "Permitia que os fazendeiros eliminassem o plantio de café e se dedicassem apenas à horticultura de exportação.",
            "Desonerava o fazendeiro dos custos de alimentação direta da família do colono e mantinha os trabalhadores fixados à propriedade rural.",
            "Impedia que os colonos comercializassem qualquer produto nas feiras livres das vilas vizinhas à fazenda.",
            "Garantia a extinção imediata de qualquer cobrança de frete nas ferrovias da São Paulo Railway."
        ],
        "C",
        "Permitir o cultivo de subsistência e a criação de pequenos animais nas entrelinhas do café reduzia o desembolso salarial direto do patrão com alimentos e criava um vínculo material que diminuía a mobilidade e as fugas de colonos."
    ),
    # Q34 (D)
    (
        "Em que consistiu a ação abolicionista dos 'Caifazes', grupo organizado na província de São Paulo sob a liderança do advogado Antônio Bento na década de 1880?",
        [
            "Em prestar assessoria jurídica gratuita exclusiva para grandes proprietários rurais do Vale do Paraíba.",
            "Em defender nos jornais que a abolição só deveria ocorrer no século XXI através de cartas de alforria pagas pelo Estado.",
            "Em capturar escravizados fugitivos nas matas para devolvê-los aos fazendeiros em troca de recompensas em moedas de ouro.",
            "Em promover fugas coletivas planejadas de cativos das fazendas cafeeiras e encaminhá-los para o Quilombo do Jabaquara em Santos.",
            "Em construir presídios privados de segurança máxima para encarcerar lideranças operárias estrangeiras."
        ],
        "D",
        "Os Caifazes eram uma rede clandestina e audaciosa de ação direta que invadia fazendas paulistas, resgatava escravizados e os conduzia em comboios de trem e a pé para o colossal Quilombo do Jabaquara, desmantelando a cafeicultura escravista."
    ),
    # Q35 (E)
    (
        "A tese da 'Democracia Rural', formulada pelo engenheiro e abolicionista André Rebouças em 1883, propunha como condição indispensável para a real modernização do Brasil:",
        [
            "A entrega das terras públicas das fronteiras para companhias de mineração britânicas e alemãs.",
            "A proibição do ingresso de qualquer trabalhador estrangeiro que não professasse a fé católica apostólica romana.",
            "O fechamento das estradas de ferro e o retorno do transporte de cargas por tropas de mulas pelo interior.",
            "A concessão de títulos de nobreza e cargos vitalícios no Senado aos líderes dos movimentos abolicionistas.",
            "A desapropriação dos latifúndios improdutivos nas margens das ferrovias e a distribuição de lotes agrícolas aos negros libertos."
        ],
        "E",
        "Rebouças sustentava que a verdadeira abolição exigia a desconcentração agrária: transformar os ex-escravizados em pequenos proprietários de terra perto das ferrovias ('democracia rural'), impedindo a continuação do monopólio dos latifúndios."
    ),
    # Q36 (A)
    (
        "A transição para o trabalho livre no Brasil coincidiu com uma importante inflexão regional no poder político nacional. Essa mudança concretizou-se no avanço da hegemonia da oligarquia do:",
        [
            "Oeste Paulista, que utilizava o trabalho livre de colonos e ferrovias modernas, sobre os barões decadentes do Vale do Paraíba apegados à escravidão.",
            "Sertão da Bahia, que monopolizou as exportações de cacau e café para o mercado das repúblicas andinas.",
            "Maranhão e do Grão-Pará, que concentraram a produção de borracha natural em latifúndios administrados por nobres franceses.",
            "Rio Grande do Sul pastoril, que impôs o modelo das estâncias de charque a todas as capitanias do Nordeste.",
            "Vale do Paraíba fluminense, que manteve a liderança econômica inabalável no país até a metade do século XX."
        ],
        "A",
        "O Oeste Paulista superou economicamente o Vale do Paraíba (cujas terras estavam desgastadas e presas ao cativeiro arcaico), liderando a modernização do café com trabalho de colonos imigrantes, estradas de ferro e a Proclamação da República."
    ),
    # Q37 (B)
    (
        "O término do regime escravista sem indenização aos proprietários de escravizados provocou a ruptura de um importante setor das elites agrárias com a monarquia de D. Pedro II. Os cafeicultores do Vale do Paraíba atingidos por essa medida passaram a ser pejorativamente chamados de:",
        [
            "Republicanos históricos.",
            "Republicanos de última hora (ou republicanos do 14 de maio).",
            "Monarquistas jacobinos.",
            "Abolicionistas da colônia.",
            "Federalistas positivistas."
        ],
        "B",
        "Sentindo-se 'traídos' pela Coroa por não terem recebido indenizações financeiras pela libertação dos escravos em 13 de maio, os barões do café do Vale do Paraíba abandonaram o Império e aderiram ao republicanismo por puro ressentimento patrimonial."
    ),
    # Q38 (C)
    (
        "A respeito do papel desempenhado pelas teorias de Cesare Lombroso na Faculdade de Medicina da Bahia e na criminologia brasileira do final do século XIX, pesquisas históricas revelam que essas teses eram utilizadas para:",
        [
            "Demonstrar que o crime derivava exclusivamente da distribuição injusta de renda provocada pelos juros bancários.",
            "Defender a abolição imediata da polícia militar e a entrega da segurança aos comitês de bairro populares.",
            "Vincular biologicamente a criminalidade a traços fisionômicos e raciais, criminalizando de forma atávica e congênita a juventude negra e mestiça.",
            "Provar que os indivíduos nascidos na Europa possuíam maior tendência biológica à vadiagem e à desordem pública.",
            "Exigir a obrigatoriedade de cursos de artes plásticas e literatura clássica para todos os detentos das prisões do país."
        ],
        "C",
        "A antropologia criminal de Lombroso (o 'criminoso nato') foi importada por médicos legistas como Nina Rodrigues para associar biologicamente criminalidade à degeneração racial da população negra e mestiça, legitimando a repressão penal."
    ),
    # Q39 (D)
    (
        "Na análise sobre a transição do trabalho na cafeicultura brasileira, qual impacto o investimento maciço em infraestrutura ferroviária provocou nas relações de produção das fazendas paulistas?",
        [
            "Provocou o colapso imediato da produção cafeeira ao assustar as tropas de mulas dos tropeiros do interior.",
            "Impediu que os colonos imigrantes recebessem cartas e jornais enviados por suas famílias da Europa.",
            "Restabeleceu o monopólio da navegação fluvial como único meio viável de escoamento de cargas agrícolas.",
            "Acelerou o transporte das sacas de café até o porto de Santos, barateou fretes e valorizou as terras férteis de terra roxa no interior do Oeste Paulista.",
            "Eliminou a necessidade de empregar trabalhadores assalariados nas tarefas de capina e colheita nas fazendas."
        ],
        "D",
        "As estradas de ferro (como a São Paulo Railway e a Mogiana) conectaram o planalto produtor ao porto de Santos em poucas horas, dinamizando a economia cafeeira do Oeste Paulista e viabilizando o transporte rápido de milhares de colonos."
    ),
    # Q40 (E)
    (
        "O abolicionista negro Luís Gama construiu sua brilhante atuação jurídica nos tribunais do Império a partir da aplicação estrita de uma legislação que os proprietários rurais teimavam em ignorar. Essa base legal fundamental era a:",
        [
            "Constituição dos Estados Unidos de 1787.",
            "Declaração dos Direitos do Homem e do Cidadão de 1789.",
            "Bula papal do papa Clemente VII.",
            "Ordenação Manuelina do reino de Portugal.",
            "Lei de 7 de novembro de 1831 (Lei Feijó), que declarava livres todos os escravizados que ingressassem no Brasil a partir daquela data."
        ],
        "E",
        "Luís Gama utilizava a Lei Feijó de 1831 (a famosa lei 'para inglês ver') para provar nos tribunais que a imensa maioria dos cativos levados a São Paulo havia sido introduzida ilegalmente no país pelo contrabando, obtendo a alforria judicial irrevogável."
    )
]

diff_list = [
    # Q41 (A)
    (
        "Considere a reflexão de José de Souza Martins em 'O Cativeiro da Terra' sobre a conjuntura de 1850:\n\n'A Lei de Terras de 1850 e a Lei Eusébio de Queirós são as duas faces da mesma moeda histórica. Quando se tornou evidente que o cativeiro do homem negro chegara ao seu termo irrevogável pelas pressões britânicas, as classes proprietárias trataram imediatamente de trancar o solo. A terra, que até então fora livre em sua posse, foi enjaulada sob a forma da propriedade capitalista por compra. Para que o fazendeiro tivesse braços amanhã, era mister que o trabalhador não tivesse terra hoje.'\n(MARTINS, José de Souza. O Cativeiro da Terra. Adaptado).\n\nA partir da tese do historiador, a conexão estrutural entre o fim do tráfico negreiro e a Lei de Terras de 1850 expressou:",
        [
            "A estratégia deliberada da elite latifundiária de monopolizar o acesso à terra para bloquear a formação de um campesinato livre de ex-escravizados e imigrantes, forçando-os a se submeter como trabalhadores dependentes e assalariados nas fazendas de café.",
            "A intenção humanista da monarquia imperial de distribuir propriedades rurais férteis a todas as famílias libertas que não tivessem teto para morar.",
            "A vitória das classes camponesas e quilombolas que conseguiram transformar todas as terras devolutas do país em assentamentos comunitários autogeridos.",
            "A determinação do Parlamento britânico de extinguir as grandes fazendas de café para substituir a produção agrícola por tecelagens a vapor no Sudeste.",
            "O pacto pacífico celebrado entre os barões do café e as lideranças abolicionistas para extinguir o latifúndio no Brasil oitocentista."
        ],
        "A",
        "- **Etapa 1:** Analisar a coexistência temporal das duas leis de setembro de 1850: a Lei Eusébio (fim do tráfico) e a Lei nº 601 (Lei de Terras), promulgadas com duas semanas de diferença.\n- **Etapa 2:** Compreender o dilema da classe senhorial: em um país com fronteira aberta e mata virgem abundante, o fim da escravidão permitiria aos trabalhadores ocupar terras livres para subsistência autônoma, esvaziando as fazendas.\n- **Etapa 3:** Concluir que a Lei de Terras instituiu o 'cativeiro da terra' (compra obrigatória em dinheiro vivo em leilão), garantindo a reserva forçada de mão de obra proletarizada para os cafezais."
    ),
    # Q42 (B)
    (
        "Examine o seguinte fragmento do depoimento de Thomas Davatz em 'Memórias de um Colono no Brasil' (1858):\n\n'Os colonos não foram trazidos para serem parceiros livres; foram comprados para substituir os negros na mesma sujeição. O senhor Vergueiro nos cobra juros de seis por cento ao ano sobre dívidas de viagem que jamais terminam; no armazém da fazenda, o toucinho e a farinha custam o dobro da praça da vila. Se alguém reclama de fome ou de injustiça, os feitores ameaçam os colonos com os mesmos troncos e chibatas que castigavam os escravos.'\n(DAVATZ, Thomas. Memórias de um Colono no Brasil. Adaptado).\n\nA denúncia apresentada por Thomas Davatz revela que o fracasso do Sistema de Parceria decorreu da:",
        [
            "Incapacidade física dos camponeses alemães e suíços em manusear ferramentas agrícolas simples nas encostas.",
            "Mentalidade escravocrata dos fazendeiros paulistas que transferiram para o colono livre europeu os métodos de opressão senhorial, aprisionando-o na servidão por dívidas impagáveis.",
            "Decisão dos governos da Europa de confiscar todo o café produzido na Fazenda Ibicaba para pagar indenizações de guerra na Prússia.",
            "Intervenção de sindicatos operários russos que incendiaram as plantações de café para forçar a abolição da monarquia em 1856.",
            "Recusa dos colonos europeus em receber salários em ouro e sua exigência de trabalhar apenas na colheita da cana-de-açúcar."
        ],
        "B",
        "- **Etapa 1:** Analisar o choque estrutural na Fazenda Ibicaba: o fazendeiro tradicional estava habituado ao comando despótico sobre o corpo do escravizado na senzala.\n- **Etapa 2:** Observar a mecânica da servidão por dívidas (debt peonage): monopólio do armazém da fazenda, juros compostos sobre passagens marítimas e proibição legal de deixar a fazenda antes da quitação da dívida.\n- **Etapa 3:** Concluir que a revolta dos colonos desnudou a incapacidade da aristocracia cafeeira tradicional em lidar com relações genuínas de trabalho livre assalariado sem recorrer à coerção física e ao cativeiro econômico."
    ),
    # Q43 (C)
    (
        "Considere o texto a seguir sobre o pós-abolição brasileiro formulado por Florestan Fernandes:\n\n'O 13 de maio extinguiu a escravidão jurídica, mas não abriu os portões da cidadania substantiva. A sociedade brasileira operou uma transição que deserdou duplamente a população negra: no plano econômico, foi substituída pelo imigrante europeu subsidiado com o erário público; no plano social, foi culpabilizada por sua própria miséria mediante a pecha racista da indolência congênita.'\n(FERNANDES, Florestan. A Integração do Negro na Sociedade de Classes. Adaptado).\n\nCom base na leitura analítica do sociólogo, a dinâmica da transição para o trabalho livre consolidou uma 'abolição inconclusa' porque:",
        [
            "Manteve a monarquia parlamentar absolutista sob o comando militar direto dos generais da Guarda Nacional.",
            "Obrigou todos os imigrantes italianos a se tornarem proprietários de grandes fazendas de açúcar no Nordeste.",
            "Privou a população negra de qualquer base material de reprodução econômica (terra, indenização ou escola pública) e naturalizou a exclusão social por meio do racismo ideológico.",
            "Transferiu os libertos compulsoriamente para as colônias industriais britânicas na América Central.",
            "Eliminou todos os tributos sobre exportações de café e instaurou o imposto sobre grandes fortunas no Brasil."
        ],
        "C",
        "- **Etapa 1:** Compreender a crítica fundamental de Florestan Fernandes: a abolição de 1888 foi puramente formal-jurídica e desprovida de sustentação econômica material.\n- **Etapa 2:** Analisar a duplicidade da exclusão: os libertos não receberam terras nem compensações financeiras, sendo simultaneamente preteridos no mercado de trabalho formal pela importação subvencionada de imigrantes brancos.\n- **Etapa 3:** Concluir que a ideologia racista serviu para responsabilizar a própria vítima por sua vulnerabilidade, perpetuando a marginalização e a desigualdade racial estrutural até o tempo presente."
    ),
    # Q44 (D)
    (
        "Analise a tese formulada por Clóvis Moura em 'Sociologia do Negro Brasileiro' (1988) sobre as transformações da violência estatal no pós-abolição:\n\n'Com o colapso da senzala, a disciplina sobre os corpos negros não desapareceu: mudou de endereço institucional. O chicote privado do feitor na fazenda foi substituído pela baioneta do policial militar nas ruas e pela cela do delegado. A Lei da Vadiagem e a proibição da Capoeira no Código de 1890 foram as ferramentas jurídicas montadas para administrar o medo que as elites brancas tinham da massa negra emancipada.'\n(MOURA, Clóvis. Sociologia do Negro Brasileiro. Adaptado).\n\nA partir da interpretação do sociólogo, a criminalização penal e a perseguição à capoeira na Primeira República decorreram da necessidade de:",
        [
            "Proteger os templos religiosos afro-brasileiros contra atos de vandalismo praticados por imigrantes europeus.",
            "Incentivar o cultivo de cereais nas áreas rurais do interior fluminense através de empréstimos concedidos a mestres capoeiristas.",
            "Garantir a total igualdade de direitos cívicos entre cidadãos brancos e negros perante os juizados de pequenas causas da capital.",
            "Construir um aparato penal estatal disciplinar para enquadrar, coagir e encarcerar a população negra ex-escravizada que fora excluída do mercado de trabalho assalariado formal.",
            "Subordinar a guarda civil republicana à liderança dos antigos chefes de quilombos abolicionistas."
        ],
        "D",
        "- **Etapa 1:** Observar a mudança no local de controle social: transição do domínio privado senhorial na fazenda para a vigilância pública estatal nas cidades republicanas.\n- **Etapa 2:** Analisar os artigos do Código Penal de 1890: tipificação de condutas como 'vadiagem' e 'capoeiragem', penalizando a ausência de emprego formal e a expressão cultural corporal afro-brasileira.\n- **Etapa 3:** Concluir que a legislação penal operou como um muro de contenção social para reprimir, encarcerar e disciplinar a população negra abandonada à miséria após a abolição desprovida de direitos."
    ),
    # Q45 (E)
    (
        "Considere o texto a seguir sobre o Racismo Científico e a política de imigração no Brasil:\n\n'O subsídio à imigração não pode ser compreendido apenas pela aritmética dos pés de café. A elite brasileira sentia um pavor eugênico diante da escuridão demográfica da nação. Trazer o italiano e o alemão era trazer a \"semente da civilização\", o sangue que haveria de regenerar a raça e purificar o país de sua herança africana. O dinheiro público funcionou como bisturi de uma cirurgia racial planejada.'\n(SCHWARCZ, Lilia Moritz. O Espetáculo das Raças. Adaptado).\n\nSob a perspectiva da história social e cultural do final do século XIX, a política de imigração subvencionada expressou:",
        [
            "Uma decisão estritamente técnica e neutra do ponto de vista racial, voltada unicamente para baratear fretes de exportação marítima.",
            "Um projeto de solidariedade internacional destinado a socorrer operários anarquistas perseguidos pelas monarquias da Europa.",
            "A adesão irrestrita das elites paulistas às tradições culturais indígenas e afro-brasileiras.",
            "Uma recusa enfática dos barões do café em utilizar qualquer tipo de mão de obra de pele branca nas fazendas de terra roxa.",
            "A contaminação das elites dirigentes pelo racismo científico e pela ideologia do branqueamento, que viam na substituição demográfica do trabalhador negro pelo europeu a única via de inserção do Brasil no mundo civilizado."
        ],
        "E",
        "- **Etapa 1:** Compreender a dimensão ideológica da política imigratória para além da pura demanda econômica de braços: o influxo de teorias do racismo científico europeu (Gobineau, Lombroso, Le Bon).\n- **Etapa 2:** Analisar a atuação das instituições do Estado: o tesouro público paulista financiou a atração de milhões de europeus brancos sob a crença de que o 'branqueamento' salvaria o país do suposto atraso congênito da mestiçagem.\n- **Etapa 3:** Concluir que a política oficial de imigração constituiu um projeto de engenharia eugênica e demográfica deliberada, cujo efeito colateral direto foi o preterimento e a marginalização histórica da força de trabalho negra nacional."
    ),
    # Q46 (A)
    (
        "Analise a seguinte reflexão de André Rebouças sobre o significado da terra na abolição:\n\n'De que vale dizer ao homem que ele é livre, se não lhe dais a terra para cavar e o pão para alimentar os seus rebentos? A liberdade sem o solo é apenas a liberdade de morrer de inanição ou de cair novamente sob os pés do senhor que o açoitava. A abolição da escravatura sem a abolição do monopólio da terra não passa de uma mentira dourada.'\n(REBOUÇAS, André. Agricultura Nacional, 1883. Adaptado).\n\nA contundência do diagnóstico de Rebouças fundamenta-se na compreensão de que:",
        [
            "A real emancipação dos escravizados dependia indissociavelmente da desconcentração agrária e da garantia da propriedade da terra ao trabalhador como base de sua autonomia econômica e dignidade cidadã.",
            "A escravidão deveria ser mantida indefinidamente até que a monarquia inglesa comprasse todas as propriedades cafeeiras do Sudeste.",
            "O solo agrícola brasileiro era infértil para qualquer tipo de cultivo que não utilizasse o trabalho forçado sob capatazes armados.",
            "A liberdade civil outorgada pela Princesa Isabel já era suficiente para resolver todos os problemas de moradia e renda dos libertos.",
            "Os trabalhadores rurais deveriam ser compulsoriamente deportados para as cidades industriais da Europa para aprender técnicas metalúrgicas."
        ],
        "A",
        "- **Etapa 1:** Analisar a lucidez sociológica e política de André Rebouças: a identificação do nó górdio do subdesenvolvimento brasileiro na estrutura fundiária latifundiária herdada da colônia.\n- **Etapa 2:** Compreender a conexão entre liberdade civil e soberania econômica: sem a posse da terra, o trabalhador livre continuaria dependente da boa vontade senhorial para sobreviver.\n- **Etapa 3:** Concluir que a recusa do Estado brasileiro em realizar a reforma agrária proposta por Rebouças condenou a população negra liberta ao subproletariado e perpetuou a extrema concentração de renda e poder no campo."
    ),
    # Q47 (B)
    (
        "Considere a atuação de Luís Gama perante os tribunais de justiça da província de São Paulo no século XIX:\n\n'Luís Gama descobriu que a melhor arma contra os escravocratas estava no próprio texto das leis que eles fingiam esquecer. Ao invocar a Lei de 1831, que declarava formalmente livres todos os africanos que entrassem no Brasil após aquela data, ele virou a legislação colonial contra os seus próprios senhores. O advogado negro libertou mais de quinhentos cativos sem disparar um tiro, apenas provando a ilegalidade manifesta do cativeiro nos cartórios.'\n(AZEVEDO, Elciene. O Orfeu de Carapinha. Adaptado).\n\nA genialidade jurídica de Luís Gama residiu em demonstrar perante a magistratura imperial que:",
        [
            "Todos os juízes de carreira deveriam ser substituídos por comerciantes holandeses e franceses em audiências públicas.",
            "A esmagadora maioria dos cativos mantidos nas fazendas paulistas encontrava-se sob cárcere privado e sequestro ilegal continuado, visto que foram traficados após a proibição formal de 1831.",
            "A Carta Constitucional de 1824 proibia expressamente a cobrança de tributos aduaneiros sobre o carvão mineral importado da Grã-Bretanha.",
            "Os proprietários de fazendas tinham o direito irrestrito de reescravizar pessoas brancas nascidas em Portugal.",
            "As famílias escravizadas deveriam ser mantidas em cativeiro perpétuo até que completassem cem anos de idade."
        ],
        "B",
        "- **Etapa 1:** Compreender o contexto da Lei de 7 de novembro de 1831: primeira lei a proibir o tráfico negreiro, solenemente ignorada pelas elites senhoriais ('lei para inglês ver').\n- **Etapa 2:** Analisar a estratégia inovadora de Luís Gama: investigar a idade e a data de desembarque dos cativos para comprovar que haviam sido introduzidos ilegalmente no país, configurando o crime de sequestro e cárcere privado pelo proprietário.\n- **Etapa 3:** Concluir que Gama utilizou as próprias contradições da legalidade monárquica e a interpretação jurídica liberal para arrancar centenas de homens e mulheres da escravidão, consolidando o direito como trincheira da luta abolicionista."
    ),
    # Q48 (C)
    (
        "Examine o quadro comparativo sobre os modelos de transição do trabalho na cafeicultura paulista:\n\n| Critério | Sistema de Parceria (1847–1857) | Sistema de Colonato (A partir de 1880) |\n| :--- | :--- | :--- |\n| Financiamento da Viagem | Cobrado do colono com juros abusivos (privado) | Financiado pelo tesouro público do Estado de SP |\n| Remuneração | Divisão teórica de 50% dos lucros da safra | Salário fixo por mil pés + salário variável por saca |\n| Relação com a Terra | Proibição de plantio próprio; dependência do armazém | Autorização para cultivar alimentos nas entrelinhas |\n\nA evolução entre os dois modelos expostos no quadro demonstra que a consolidação do trabalho livre no Oeste Paulista exigiu:",
        [
            "O retorno compulsório ao uso de africanos escravizados trazidos ilegalmente pelo tráfico da Guiné.",
            "A desativação definitiva de todas as estradas de ferro para evitar a fuga dos colonos italianos.",
            "A intervenção ativa do Estado para subsidiar a reprodução da força de trabalho e a concessão de margens reais de autonomia produtiva que permitissem a poupança do colono.",
            "A proibição de que as famílias camponesas mantivessem suas crianças trabalhando nas lavouras nos meses de colheita.",
            "A renúncia dos fazendeiros ao lucro comercial obtido com as vendas das sacas de café no porto de Santos."
        ],
        "C",
        "- **Etapa 1:** Comparar as variáveis estruturais: a parceria faliu por privatizar os custos da imigração no lombo do colono e privá-lo de qualquer meio de subsistência autônomo.\n- **Etapa 2:** Analisar as correções introduzidas pelo colonato: socialização dos custos de transporte pelo Estado provincial e modelo salarial mista que permitia ao colono alimentar-se e vender excedentes nas feiras.\n- **Etapa 3:** Concluir que a transição bem-sucedida para o capitalismo agrário demandou a intervenção direta do Estado burguês e a criação de incentivos materiais mínimos para fixar a família trabalhadora nas fazendas."
    ),
    # Q49 (D)
    (
        "Considere a análise historiográfica sobre a repressão policial à Capoeira e às religiões de matriz africana no final do século XIX:\n\n'A República proclamou a cidadania nos discursos, mas organizou a perseguição aos costumes nos regulamentos penais. Ao tipificar a vadiagem, a capoeiragem e o curandeirismo, o Estado republicano não estava apenas reprimindo delitos; estava definindo quem era o cidadão desejado e quem era o corpo a ser expurgado do espaço público urbano.'\n(CHALHOUB, Sidney. Cidade Febril. Adaptado).\n\nA política de segurança pública implementada pela Primeira República brasileira articulava-se diretamente com o ideal de modernização higienista ao:",
        [
            "Garantir a total autonomia das manifestações populares e o apoio financeiro estatal aos terreiros de candomblé da Bahia.",
            "Subordinar a magistratura aos comitês de bairro populares liderados por ex-escravizados e operários do porto.",
            "Proibir terminantemente que qualquer cidadão branco europeu ocupasse cargos na administração pública das capitais.",
            "Higienizar e embranquecer simbolicamente o espaço público, utilizando o controle policial ostensivo para punir e invisibilizar a cultura e a presença física da população negra e pobre.",
            "Exigir a destruição das universidades médicas em virtude de sua recusa em adotar métodos tradicionais de cura popular."
        ],
        "D",
        "- **Etapa 1:** Compreender a ideologia higienista da República Oligárquica: a obsessão em transformar cidades como o Rio de Janeiro em capitais espelhadas em Paris ('a Paris dos Trópicos').\n- **Etapa 2:** Analisar os alvos da repressão estatal: tudo o que destoasse da estética burguesa europeia branca (cortiços, capoeira, atabaques de candomblé, trabalhadores informais sem carteira).\n- **Etapa 3:** Concluir que o Código Penal e as reformas urbanas higienistas funcionaram como dispositivos de exclusão social e racial, garantindo o controle policial permanente sobre a juventude negra urbana."
    ),
    # Q50 (E)
    (
        "Considere a hipótese sociológica formulada a respeito do mito da 'Democracia Racial' no Brasil pós-abolição:\n\n'O mito da democracia racial não foi uma descrição empírica da harmonia entre as raças, mas o mais eficiente anestésico ideológico forjado pela elite brasileira. Ao afirmar que o Brasil não possuía leis segregacionistas explícitas como o apartheid da África do Sul ou as leis Jim Crow dos Estados Unidos, o mito desarmou a contestação política dos negros e transformou a desigualdade racial gritante em uma suposta deficiência moral ou educacional individual.'\n(SKIDMORE, Thomas. Preto no Branco. Adaptado).\n\nA crítica contemporânea ao mito da democracia racial desvenda seu papel na perpetuação da desigualdade porque demonstra que:",
        [
            "O preconceito de cor foi integralmente erradicado no Brasil com a promulgação do Código Penal de 1890.",
            "A ausência de leis formais de segregação racial nos moldes norte-americanos impedia que a polícia realizasse prisões nos cortiços.",
            "O povo brasileiro rejeitou historicamente qualquer tipo de miscigenação biológica com imigrantes europeus brancos.",
            "A elite imperial brasileira distribuiu títulos de nobreza hereditários para todos os combatentes negros da Guerra do Paraguai.",
            "A negação discursiva do racismo operou como barreira à formulação de políticas públicas reparatórias, mantendo a hierarquia racial sob o manto de uma falsa igualdade formal perante a lei."
        ],
        "E",
        "- **Etapa 1:** Desconstruir a narrativa ufanista da 'cordialidade racial brasileira': a ausência de segregação legalizada explícita (como a lei sul-africana) não significou ausência de racismo institucional profundo.\n- **Etapa 2:** Compreender a função ideológica do mito: naturalizar as disparidades sociais (onde os negros ocupam a base e os brancos o topo), tratando a exclusão como 'falta de mérito pessoal' ou 'mero problema de classe'.\n- **Etapa 3:** Concluir que o mito da democracia racial operou historicamente para interditar o debate sobre ações afirmativas e reparações no pós-abolição, blindando o privilégio das elites brancas."
    ),
    # Q51 (A)
    (
        "Analise a seguinte passagem de Emília Viotti da Costa sobre o desmonte da escravidão:\n\n'A emancipação foi uma obra de gabinete e de contenção de danos. A Coroa imperial e as bancadas parlamentares conservadoras aprovaram leis homeopáticas — Ventre Livre em 1871, Sexagenários em 1885 — não para apressar a liberdade, mas para anestesiar a revolta e dar tempo para que os fazendeiros reorganizassem suas lavouras sem perder o comando da produção.'\n(COSTA, Emília Viotti da. Da Senzala à Colônia. Adaptado).\n\nA interpretação da historiadora acerca da 'marcha dilatória' do abolicionismo imperial atesta que:",
        [
            "As leis abolicionistas parciais foram pensadas como instrumentos táticos de amortecimento das pressões de massas, prolongando ao máximo a exploração econômica do trabalho escravo enquanto a elite articulava a transição para o colonato branco.",
            "O Parlamento brasileiro desejava abolir a escravidão de forma imediata em 1850, mas foi proibido de agir pelas ameaças bélicas da coroa britânica.",
            "As leis do Ventre Livre e dos Sexagenários garantiram plena cidadania política e doação imediata de terras rurais a todas as mães e idosos escravizados.",
            "A bancada cafeeira do Vale do Paraíba liderou com entusiasmo o movimento pela reforma agrária radical e pelo fim do latifúndio.",
            "Os proprietários de fazendas concordaram em libertar seus escravizados voluntariamente em 1871 sem exigir nenhuma compensação de trabalho."
        ],
        "A",
        "- **Etapa 1:** Analisar a estratégia política senhorial: diante do cerco britânico e da insurreição crescente, aprovar medidas fragmentadas que desarmassem a pressão abolicionista.\n- **Etapa 2:** Observar a eficácia prática das leis intermediárias: a Lei do Ventre Livre garantiu trabalho forçado até os 21 anos e a Lei dos Sexagenários impôs mais 3 anos de trabalho indenizatório de idosos.\n- **Etapa 3:** Concluir que a 'emancipação a conta-gotas' serviu aos interesses do latifúndio para ganhar quase quatro décadas de sobrevida do cativeiro enquanto o Estado financiava a infraestrutura ferroviária e a importação de colonos europeus."
    ),
    # Q52 (B)
    (
        "Considere o texto a respeito do Quilombo do Jabaquara em Santos no final da década de 1880:\n\n'O Jabaquara não era uma tapera isolada no sertão; era uma cidade negra livre com mais de dez mil habitantes acampada às portas de Santos. Sob a liderança do ex-escravizado Quintino de Lacerda e com a conivência do povo da cidade e dos ferroviários, o quilombo acolhia milhares de escravizados que fugiam em massa dos cafezais paulistas, tornando a continuação da escravidão em São Paulo militarmente insustentável.'\n(SILVA, Eduardo. As Camélias do Leblon e os Quilombos Urbanos. Adaptado).\n\nA existência de grandes quilombos urbanos e periurbanos como o Jabaquara e o Quilombo do Leblon (no Rio de Janeiro) revela que a crise final do cativeiro caracterizou-se por:",
        [
            "Um acordo de cooperação militar entre os senhores do Vale do Paraíba e a Guarda Real da Princesa Isabel para caçar fugitivos em praças públicas.",
            "Uma ruptura generalizada da disciplina escravista forçada pela desobediência em massa dos cativos, que contou com redes de cumplicidade popular urbana, ferroviária e abolicionista.",
            "A total passividade dos escravizados das fazendas, que aguardavam a aprovação pacífica das leis imperiais nos gabinetes ministeriais.",
            "A recusa dos libertos em acolher novos fugitivos para evitar conflitos comerciais com os comerciantes ingleses de Santos.",
            "A restauração dos castigos no pelourinho por determinação unânime dos juízes municipais da capital de São Paulo."
        ],
        "B",
        "- **Etapa 1:** Romper com a visão de que os quilombos pertenciam unicamente ao período colonial antigo (Palmares): a existência de núcleos de resistência ativa nas portas das cidades no final do século XIX.\n- **Etapa 2:** Analisar a conjuntura de 1886-1888: fuga generalizada de fazendas inteiras do interior paulista em direção ao litoral santista, amparadas pela recusa dos ferroviários em transportar capitães do mato e pela proteção dos caifazes.\n- **Etapa 3:** Concluir que a escravidão desmoronou pela base antes da sanção formal da Lei Áurea, pois as fazendas perderam o controle militar sobre a mão de obra cativa."
    ),
    # Q53 (C)
    (
        "Analise a seguinte reflexão antropológica sobre as teorias raciais adotadas pelo médico Nina Rodrigues em 'Os Africanos no Brasil' (1906):\n\n'Nina Rodrigues realizou estudos pioneiros sobre as religiões e línguas africanas na Bahia, mas sua lente científica estava cegada pelas premissas do racismo positivista. Ao examinar o Candomblé, via-o como uma manifestação patológica de histeria coletiva; ao analisar a mente do negro, sustentava a existência de responsabilidade penal atenuada em virtude da suposta inferioridade biológica e mental inata da raça negra perante o homem branco.'\n(CORRÊA, Mariza. As Ilusões da Liberdade. Adaptado).\n\nA ambiguidade do pensamento de Nina Rodrigues reflete a encruzilhada intelectual do Brasil na virada para o século XX, na qual a ciência oficial da época:",
        [
            "Defendia a superioridade genética dos povos bantos e exigia a substituição da medicina europeia pelos rituais das ialorixás.",
            "Recusava qualquer tipo de exame anatômico ou medição de crânios por considerá-los métodos pecaminosos contrários à Igreja Católica.",
            "Documentava etnograficamente a rica herança cultural afro-brasileira ao mesmo tempo em que a patologizava, fornecendo argumentos pseudocientíficos para a tutela penal e o controle policial sobre as populações negras.",
            "Exigia o desarmamento das polícias e a concessão de passagens marítimas gratuitas para quem desejasse viajar a Paris.",
            "Comprovava que o cérebro humano possuía idênticas capacidades cognitivas independentemente da cor da pele ou da etnia."
        ],
        "C",
        "- **Etapa 1:** Compreender a figura histórica de Nina Rodrigues: pioneiro nos estudos empíricos das religiões afro-baianas, mas prisioneiro do paradigma criminológico racista de Lombroso e Gobineau.\n- **Etapa 2:** Observar a patologização do negro: classificar o transe ritual como neurose e o negro como portador de 'desenvolvimento mental incompleto', propondo códigos penais diferenciados por raça.\n- **Etapa 3:** Concluir que essa produção científica institucionalizada chancelou a violência policial e o preconceito de Estado, transformando o racismo biológico em verdade médica inquestionável na Primeira República."
    ),
    # Q54 (D)
    (
        "Examine o texto documental a respeito da Reforma Urbana de Pereira Passos na Capital Federal (1902–1906):\n\n'A abertura da Avenida Central exigiu a derrubada sumária de mais de seiscentos edifícios no coração do Rio de Janeiro. Em nome da higiene pública e do combate à febre amarela, a picareta do prefeito demoliu as habitações coletivas onde viviam dezenas de milhares de trabalhadores pobres, ex-escravizados, carroceiros e quitandeiras. Sem qualquer indenização estatal, essas famílias subiram as ladeiras do Morro da Favela levando tábuas e folhas de flandres para construir seus barracos na terra de ninguém.'\n(BENCHIMOL, Jaime Larry. Pereira Passos: Um Haussmann Tropical. Adaptado).\n\nA correlação entre higienismo, segregação espacial e modernização excludente evidenciada na passagem demonstra que a reforma de Passos:",
        [
            "Priorizou a construção de conjuntos habitacionais populares gratuitos com fornecimento de saneamento básico em todos os bairros da zona norte.",
            "Preservou intactos os cortiços históricos da cidade como monumentos tombados do patrimônio cultural dos trabalhadores escravizados.",
            "Foi financiada por doações voluntárias dos próprios moradores de rua que queriam passear nas novas avenidas ajardinadas.",
            "Operou uma limpeza social e estética no centro da metrópole, expulsando a população negra e empobrecida para a periferia e para os morros sem assistência pública, inaugurando o padrão histórico da favelização brasileira.",
            "Determinou o fechamento definitivo do porto do Rio de Janeiro e a transferência de todas as caravelas de comércio para o porto de Santos."
        ],
        "D",
        "- **Etapa 1:** Analisar o modelo da reforma de Pereira Passos: transposição acrítica do modelo parisiense de Haussmann para a capital do Brasil no governo Rodrigues Alves.\n- **Etapa 2:** Observar as vítimas sociais do 'bota-abaixo': destruição violenta dos cortiços históricos (como o lendário Cabeça de Porco) sem a construção de moradias populares substitutas.\n- **Etapa 3:** Concluir que a modernização da 'vitrine da República' produziu uma fratura socioespacial profunda: o centro europeizado e elegante para a elite branca contrastando com o surgimento das favelas desassistidas habitadas pela classe trabalhadora negra."
    ),
    # Q55 (E)
    (
        "Considere a hipótese teórica sobre o impacto da imigração europeia na formação da classe trabalhadora urbana no Brasil do início do século XX:\n\n'O colono que desceu a serra do mar após as desilusões do colonato cafeeiro encontrou nas nascentes fábricas de São Paulo o mesmo patrão oligarca. Mas o imigrante italiano e espanhol trouxe consigo as sementes do anarquismo, do mutualismo e da greve geral aprendidas nas cidades industriais do Mediterrâneo, desafiando a ordem da República dos coronéis.'\n(HALL, Michael; PINHEIRO, Paulo Sérgio. A Classe Operária no Brasil. Adaptado).\n\nA presença massiva de trabalhadores europeus nas primeiras indústrias paulistanas gerou transformações no movimento operário brasileiro ao:",
        [
            "Restaurar as tradições monárquicas absolutistas de apoio incondicional aos fazendeiros cafeicultores da bancada do PRP.",
            "Impedir que qualquer manifestação grevista ou paralisação de fábricas ocorresse no estado de São Paulo até a década de 1950.",
            "Exigir a entrega de todas as oficinas mecânicas do estado para a supervisão dos bispos da Igreja Católica romana.",
            "Proibir o ingresso de brasileiros natos nas corporações sindicais e associações beneficentes de socorro mútuo.",
            "Introduzir ideologias operárias combativas (como o anarcossindicalismo e o socialismo) e métodos de ação direta que culminaram nas grandes greves gerais urbanas do início do século XX."
        ],
        "E",
        "- **Etapa 1:** Analisar o deslocamento dos colonos das fazendas para a capital paulista: a frustração com os limites do colonato levou milhares de imigrantes para as fábricas têxteis da Mooca, Brás e Barra Funda.\n- **Etapa 2:** Identificar a bagagem ideológica dos imigrantes: trabalhadores politizados da Europa que dominavam os conceitos do anarcossindicalismo, socialismo e cooperativismo operário.\n- **Etapa 3:** Concluir que essa confluência deu origem aos primeiros sindicatos de resistência combativa e à imprensa operária independente, explodindo na emblemática Greve Geral de 1917 em São Paulo."
    ),
    # Q56 (A)
    (
        "Analise o texto sobre a desarticulação das redes familiares escravizadas provocada pelo tráfico interno:\n\n'A marcha dos comboios de escravizados do Nordeste para o Vale do Paraíba rasgou laços de parentesco construídos por gerações. Mães eram apartadas de seus filhos pequenos nos leilões do cais de Salvador; maridos viam suas esposas embarcadas em navios negreiros de cabotagem sem esperança de reencontro. O café paulista alimentou-se da dor da separação familiar do escravismo crepuscular.'\n(SLENES, Robert. Na Senzala, uma Flor. Adaptado).\n\nA intensificação do tráfico interprovincial entre 1850 e 1880 revela que, na fase final da escravidão no Brasil:",
        [
            "O mercado escravista manteve uma lógica fria e predatória de compra e venda que desfez laços de solidariedade e parentesco da população cativa para atender às demandas de expansão do café no Sudeste.",
            "As famílias negras escravizadas conquistaram imunidade jurídica absoluta contra qualquer venda forçada que separasse pais e filhos menores.",
            "O imperador D. Pedro II proibiu terminantemente que escravizados fossem comercializados fora dos limites territoriais de suas províncias de nascimento.",
            "Os proprietários rurais do Nordeste concederam alforrias gratuitas a todos os seus trabalhadores para impedir que viajassem para o Sudeste.",
            "Os cativos comercializados no tráfico interno receberam salários semanais em libras esterlinas garantidos por contratos civis em cartório."
        ],
        "A",
        "- **Etapa 1:** Analisar o impacto da Lei Eusébio de Queirós sobre o mercado interno de cativos: o término da entrada de africanos transformou os escravizados do Nordeste na única reserva mercantil de braços.\n- **Etapa 2:** Observar a violência do tráfico interprovincial: leilões em praça pública, viagens marítimas de cabotagem penosas e desmembramento cruel de laços familiares e comunitários consolidados.\n- **Etapa 3:** Concluir que a transição econômica não humanizou as relações de produção; pelo contrário, acelerou a mercantilização e o sofrimento das famílias negras para saciar o apetite dos cafezais do Centro-Sul."
    ),
    # Q57 (B)
    (
        "Considere o seguinte trecho da 'Lei Áurea' (Lei nº 3.353 de 13 de maio de 1888):\n\n'A Princesa Imperial Regente, em Nome de Sua Majestade o Imperador o Senhor D. Pedro II, Faz saber a todos os súditos do Império que a Assembleia Geral Decretou e Ela Sancionou a Lei seguinte:\nArt. 1º: É declarada extinta desde a data desta lei a escravidão no Brasil.\nArt. 2º: Revogam-se as disposições em contrário.'\n\nA extrema brevidade e a concisão do texto legal sancionado pela monarquia revelam, sob a perspectiva da historiografia crítica, que a lei:",
        [
            "Previa minuciosamente a criação de um imposto sobre os latifúndios para financiar escolas rurais e casas populares para todos os libertos.",
            "Constituiu uma abolição puramente jurídica e negativa (cessação da propriedade sobre a pessoa) sem qualquer compromisso positivo de garantia de cidadania, reparação material, terras ou inclusão social aos novos cidadãos.",
            "Determinou que todos os ex-senhores fossem submetidos a julgamentos criminais por crimes de lesa-humanidade no Supremo Tribunal de Justiça.",
            "Obrigava a Marinha britânica a custear o transporte voluntário de retorno de todos os libertos para seus países de origem na África.",
            "Extinguiu a propriedade privada territorial em todo o Império do Brasil, transformando o país em uma federação de comunas agrícolas."
        ],
        "B",
        "- **Etapa 1:** Analisar a redação oficial da Lei nº 3.353: apenas dois artigos curtos, sem nenhuma menção a direitos sociais, distribuição de terras ou indenização compensatória.\n- **Etapa 2:** Compreender o conceito de liberdade negativa: o Estado cessou a escravidão formal perante o código civil, mas recusou-se a assegurar condições materiais reais de existência digna (liberdade positiva).\n- **Etapa 3:** Concluir que essa concisão legal intencional materializou a omissão histórica do Estado brasileiro perante os libertos, jogando a população negra no desamparo e perpetuando a subordinação de classe e raça."
    ),
    # Q58 (C)
    (
        "Analise a relação entre o desfecho da Guerra do Paraguai (1864–1870) e a crise de legitimidade do regime escravista no Brasil. A participação massiva de escravizados no conflito militar teve como repercussão política:",
        [
            "O apoio entusiasmado dos oficiais do Exército imperial à manutenção eterna da escravidão em todas as províncias.",
            "A decisão da monarquia de reescravizar todos os veteranos de guerra negros após a vitória militar em Assunção.",
            "A consolidação de uma contradição moral intolerável para o Exército brasileiro, onde oficiais e soldados negros combateram lado a lado pela pátria, tornando insustentável continuar defendendo o cativeiro da população negra.",
            "A expulsão imediata de todos os soldados de pele escura das forças armadas da Tríplice Aliança.",
            "O confisco compulsório de todas as armas de fogo utilizadas pelos voluntários da pátria para devolvê-las ao Paraguai."
        ],
        "C",
        "- **Etapa 1:** Contextualizar a Guerra do Paraguai: milhares de escravizados foram alistados pelo Império sob promessa de alforria ('Voluntários da Pátria').\n- **Etapa 2:** Analisar a transformação da mentalidade dos militares: oficiais do Exército conviveram nas trincheiras com a coragem e o sacrifício de soldados e sargentos negros.\n- **Etapa 3:** Concluir que a vitória na guerra forjou a consciência abolicionista no interior da corporação militar, levando o Exército brasileiro a declarar oficialmente em 1887 que não mais capturaria escravizados fugidos das fazendas."
    ),
    # Q59 (D)
    (
        "Ao examinar a eclosão da 'Revolta da Chibata' em 1910 na Marinha do Brasil, historiadores apontam a sobrevivência de práticas escravocratas nas instituições da jovem República. O levante dos marinheiros liderados por João Cândido decorreu diretamente:",
        [
            "Da recusa dos marujos em consumir alimentos importados de fazendas cafeeiras do interior paulista.",
            "Da decisão do presidente da República de entregar o comando da esquadra de guerra a almirantes britânicos.",
            "De uma disputa territorial entre marinheiros franceses e pescadores artesanais no litoral do Rio de Janeiro.",
            "Da permanência dos castigos corporais na Armada (onde marinheiros negros e pobres eram açoitados com chibatas de couro por oficiais brancos) e da luta por salários e dignidade humana.",
            "Da exigência de que os encouraçados militares fossem convertidos em barcos a vela tradicionais de pesca."
        ],
        "D",
        "- **Etapa 1:** Identificar a composição da Marinha republicana: marinheiros rasos majoritariamente negros, mestiços e pobres comandados por uma oficialidade branca aristocrática.\n- **Etapa 2:** Observar a persistência dos métodos da senzala: a aplicação rotineira de castigos com chicotes e chibatas nas costas dos marinheiros para punir faltas disciplinares banais.\n- **Etapa 3:** Concluir que o levante dos marinheiros nos encouraçados Minas Geraes e São Paulo sob a liderança do 'Almirante Negro' João Cândido em 1910 foi uma revolta contra a sobrevida do regime senhorial e dos suplícios corporais no seio das instituições republicanas."
    ),
    # Q60 (E)
    (
        "Considere o legado histórico da transição do trabalho livre no Brasil para os debates contemporâneos sobre igualdade e direitos humanos:\n\n'A ferida aberta pelo pós-abolição ainda sangra nas periferias brasileiras. A ausência de reforma agrária em 1888 produziu os sem-terra; a ausência de escolas e de moradia produziu as favelas; o Código Penal de 1890 produziu o encarceramento massivo dos jovens negros. A história do trabalho no Brasil comprova que o passado não passou: ele estrutura as desigualdades que desafiam a nossa democracia presente.'\n(ALMEIDA, Silvio de. Racismo Estrutural. Adaptado).\n\nA partir da análise do autor, a superação das desigualdades socioeconômicas e raciais no Brasil do século XXI exige historicamente:",
        [
            "A preservação do mito da democracia racial e a recusa formal de qualquer discussão sobre o passado colonial e escravocrata do país.",
            "A eliminação de qualquer programa de bolsas de estudos ou de cotas étnico-raciais para estudantes de escolas públicas nas universidades.",
            "A restauração das leis do Código Penal de 1890 que puniam o crime de vadiagem para conter a informalidade urbana.",
            "O retorno compulsório ao modelo da Lei de Terras de 1850 para restringir o acesso ao solo apenas a investidores financeiros internacionais.",
            "A implementação decidida de políticas públicas de reparação histórica, reforma agrária, valorização da educação pública e combate estrutural ao racismo institucional nas instituições de Estado e na sociedade civil."
        ],
        "E",
        "- **Etapa 1:** Compreender o conceito de racismo estrutural: as disparidades do presente não são anomalias acidentais, mas produtos diretos da arquitetura social e jurídica montada no desmonte da escravidão e na Primeira República.\n- **Etapa 2:** Analisar a cadeia de continuidades históricas: da negação da terra em 1850 e 1888 à exclusão urbana, à criminalização penal dos corpos negros e à segregação socioespacial.\n- **Etapa 3:** Concluir que a construção de uma democracia plena e inclusiva no Brasil demanda o reconhecimento dessas dívidas históricas e a efetivação de políticas afirmativas, redistributivas e reparatórias que garantam a emancipação cidadã plena da população negra."
    )
]

def generate_full_markdown():
    all_questions = basic_list + inter_list + diff_list
    assert len(all_questions) == 60, f"Total deve ser 60, temos {len(all_questions)}"
    
    gabaritos = [q[2] for q in all_questions]
    counts = collections.Counter(gabaritos)
    print("Total de questões:", len(all_questions))
    print("Contagem de gabaritos:", counts)
    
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
                
    slug_objeto = "em-his-c20-transicao-trabalho-livre-brasil-imigracao-pos-abolicao"
    
    lines = [
        "---",
        'série: "Ensino Médio"',
        'disciplina: "História"',
        'objeto_de_conhecimento: "O Longo Desmonte da Escravidão no Brasil Oitocentista: Do Fim do Tráfico Negreiro (Lei Eusébio de Queirós, 1850) à Lei de Terras (1850) que impede o acesso à terra pelos trabalhadores pobres e libertos; As Experiências de Parceria (Senador Vergueiro) e o Colonato Cafeeiro no Oeste Paulista; A Política Estatal de Imigração Europeia Subvencionada e as Teorias Pseudocientíficas de \'Branqueamento da População\'; A Abolição Sem Cidadania (Lei Áurea, 1888): A Marginalização Social, Falta de Indenização, Ausência de Reforma Agrária e o Encarceramento da População Negra."',
        'ebook_fonte: "em-his-c20-transicao-trabalho-livre-brasil-imigracao-pos-abolicao.md"',
        'habilidades: "EM13CHS102, EM13CHS201, EM13CHS401, EM13CHS502, EM13CHS601"',
        "total_exercicios: 60",
        "distribuicao:",
        "  basico: 20",
        "  intermediario: 20",
        "  dificil: 20",
        "---",
        "",
        "# Exercícios — A Transição para o Trabalho Livre no Brasil: Imigração Europeia e o Abandono no Pós-Abolição",
        "",
        "## Nível Básico (Questões 1-20)",
        ""
    ]
    
    letras = ["a", "b", "c", "d", "e"]
    
    # Nível Básico
    for i, (enun, opts, gab, resol) in enumerate(basic_list, 1):
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CHS102 | dificuldade: basico | objeto: {slug_objeto} -->")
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
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CHS401 | dificuldade: intermediario | objeto: {slug_objeto} -->")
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
        lines.append(f"<!-- id: q{i:02d} | tipo: multipla-escolha | habilidade: EM13CHS502 | dificuldade: dificil | objeto: {slug_objeto} -->")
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
    lines.append("- AZEVEDO, Aluísio. **O Cortiço**. Edição crítica. São Paulo: Ática, 2000.")
    lines.append("- BRASIL. Ministério da Educação. **Base Nacional Comum Curricular (BNCC)**. Área de Ciências Humanas e Sociais Aplicadas no Ensino Médio. Brasília: MEC/SEB, 2018.")
    lines.append("- COSTA, Emília Viotti da. **Da Senzala à Colônia**. 4. ed. São Paulo: Editora UNESP, 1998.")
    lines.append("- DAVATZ, Thomas. **Memórias de um Colono no Brasil (1850)**. São Paulo: Martins Fontes, 1980.")
    lines.append("- FERNANDES, Florestan. **A Integração do Negro na Sociedade de Classes**. 5. ed. São Paulo: Globo, 2008. 2 v.")
    lines.append("- MARTINS, José de Souza. **O Cativeiro da Terra**. 9. ed. São Paulo: Contexto, 2010.")
    lines.append("- MOURA, Clóvis. **Sociologia do Negro Brasileiro**. São Paulo: Ática, 1988.")
    lines.append("- SCHWARCZ, Lilia Moritz. **O Espetáculo das Raças: cientistas, instituições e questão racial no Brasil (1870–1930)**. São Paulo: Companhia das Letras, 1993.")
    lines.append("- SKIDMORE, Thomas. **Preto no Branco: raça e nacionalidade no pensamento brasileiro**. Rio de Janeiro: Paz e Terra, 1976.")

    return "\n".join(lines)

if __name__ == "__main__":
    content = generate_full_markdown()
    draft_path = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\temp_draft_c20.md"
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"Rascunho gravado em: {draft_path}")
    
    final_path = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\content\medio\volume-unico\historia\eixo-2-trabalho-producao\cap-20-transicao-trabalho-livre-brasil-imigracao-pos-abolicao\ebooks\em-his-c20-transicao-trabalho-livre-brasil-imigracao-pos-abolicao-exercicios.md"
    validator_cmd = ["python", "validador_educamob.py", draft_path, final_path]
    
    print("Executando validador oficial...")
    result = subprocess.run(validator_cmd, capture_output=True, text=True, cwd=r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra")
    print("OUTPUT DO VALIDADOR:\n" + result.stdout)
    if result.stderr:
        print("STDERR:\n" + result.stderr)
        
    if result.returncode == 0:
        print("Sucesso absoluto! Capítulo 20 validado e salvo com Exit Code 0.")
    else:
        print(f"FALHA na validação (Exit Code {result.returncode}). Verifique os erros acima.")
        exit(1)

import re
import collections
import subprocess
import os

basic_list = [
    # Q01 (A)
    (
        "O Neocolonialismo (ou Imperialismo) do século XIX diferenciou-se fundamentalmente do colonialismo mercantilista dos séculos XVI ao XVIII no que se refere aos seus objetivos econômicos centrais. Essa diferença consistiu em:",
        [
            "Priorizar a busca de matérias-primas industriais (como petróleo, borracha e cobre) e mercados cativos para a exportação de capitais excedentes, em vez da extração de ouro e prata e comércio de produtos tropicais.",
            "Promover a importação voluntária de tecidos artesanais indianos para suprir as famílias camponesas da Europa Ocidental.",
            "Restringir a presença europeia unicamente à compra de escravizados africanos para lavouras de cana-de-açúcar no mar do Caribe.",
            "Desativar todas as rotas marítimas comerciais transoceânicas para priorizar as feiras agropecuárias do interior da Alemanha.",
            "Financiar a conversão religiosa de nobres ingleses ao xintoísmo japonês mediante doações financeiras pontuais."
        ],
        "A",
        "Enquanto o colonialismo moderno baseava-se no mercantilismo comercial e metais preciosos nas Américas, o neocolonialismo oitocentista atendeu às necessidades da Segunda Revolução Industrial por insumos industriais e escoamento de capitais excedentes na África e Ásia."
    ),
    # Q02 (B)
    (
        "A ideologia do falso Darwinismo Social, formulada por pensadores como o filósofo inglês Herbert Spencer no final do século XIX, fundamentou a dominação imperialista ao sustentar que:",
        [
            "Todas as culturas humanas possuíam o mesmo valor ético e deveriam governar a Europa de forma comunitária.",
            "As sociedades humanas estavam divididas em raças biologicamente desiguais, cabendo à raça branca superior dominar e civilizar os povos considerados inferiores.",
            "A evolução biológica dependia exclusivamente do consumo diário de arroz e especiarias trazidas do sudeste asiático.",
            "Os impérios europeus deveriam transferir suas fábricas para a floresta equatorial africana para aprender técnicas de caça nativas.",
            "O progresso da humanidade seria alcançado unicamente com a extinção total de ferrovias e motores a combustão interna."
        ],
        "B",
        "Ao transpor de forma abusiva os conceitos biológicos de seleção natural de Darwin para as relações humanas, o Darwinismo Social postulou uma hierarquia racial racista que naturalizava a espoliação colonial como triunfo evolutivo do homem branco."
    ),
    # Q03 (C)
    (
        "O poema 'O Fardo do Homem Branco' (The White Man's Burden), escrito pelo britânico Rudyard Kipling em 1899, expressou a justificativa ideológica da 'Missão Civilizadora'. Essa retórica apresentava a invasão imperialista como:",
        [
            "Um crime de guerra planejado por generais sem qualquer autorização dos parlamentos metropolitanos.",
            "Uma conspiração internacional de mercadores indianos para derrubar a marinha militar da rainha da Inglaterra.",
            "Um dever moral ingrato e altruísta dos países brancos desenvolvidos de levar a luz do progresso a povos supostamente bárbaros.",
            "Um acordo comercial pacífico firmado voluntariamente entre reis africanos e industriais do carvão mineral.",
            "Uma iniciativa restrita a expedições turísticas marítimas sem qualquer impacto nas estruturas políticas locais."
        ],
        "C",
        "Kipling retratava a colonização como uma pesada e nobre obrigação humanitária dos povos ocidentais, encobrindo a pilhagem violenta de recursos sob a máscara moral de uma tarefa civilizatória desinteressada."
    ),
    # Q04 (D)
    (
        "A Conferência de Berlim (1884-1885), convocada pelo Chanceler alemão Otto von Bismarck com a presença das grandes potências europeias, teve como finalidade primordial:",
        [
            "Abolir o uso de carvão mineral e petróleo em todas as embarcações mercantes do Oceano Atlântico.",
            "Organizar uma expedição militar conjunta para devolver as terras coloniais aos chefes das etnias zulu e ashanti.",
            "Promover a independência imediata de todas as províncias do subcontinente indiano sob a tutela do Vaticano.",
            "Regulamentar a partilha colonial do continente africano, fixando o princípio da ocupação militar e administrativa efetiva.",
            "Proibir terminantemente a instalação de ferrovias e postos telegráficos em territórios localizados ao sul do deserto do Saara."
        ],
        "D",
        "Para evitar conflitos bélicos diretos entre as potências na disputa pela África, a Conferência de Berlim estabeleceu as regras da partilha, substituindo antigos direitos de descoberta pela exigência de ocupação material efetiva do território."
    ),
    # Q05 (E)
    (
        "Na partilha da África sacramentada pela Conferência de Berlim, o traçado das fronteiras coloniais caracterizou-se por:",
        [
            "Seguir com rigor milimétrico as divisões territoriais desenhadas pelos conselhos de anciãos dos impérios africanos.",
            "Respeitar integralmente as bacias hidrográficas e a distribuição dos santuários religiosos tradicionais dos nativos.",
            "Estabelecer a autonomia municipal democrática com voto direto e secreto para toda a população autóctone.",
            "Consultar previamente os soberanos dos reinos locais por meio de plebiscitos organizados por juristas independentes.",
            "Linhas geométricas artificiais traçadas com régua e compasso nos mapas, aprisionando etnias rivais e separando comunidades irmãs."
        ],
        "E",
        "Os diplomatas europeus dividiram a África com linhas retas arbitrárias sem qualquer consideração pelas realidades culturais, linguísticas e históricas locais, criando fronteiras artificiais que geraram guerras civis crônicas no pós-independência."
    ),
    # Q06 (A)
    (
        "Até o início da Primeira Guerra Mundial em 1914, quase a totalidade da África encontrava-se sob jugo colonial europeu. As duas únicas nações que conseguiram preservar sua soberania política foram:",
        [
            "A Etiópia e a Libéria.",
            "O Egito e a Argélia.",
            "O Congo e Madagascar.",
            "A África do Sul e Marrocos.",
            "Angola e Moçambique."
        ],
        "A",
        "A Etiópia resistiu ao imperialismo ao derrotar as tropas invasoras italianas na Batalha de Ádua (1896); a Libéria preservou sua independência sob proteção diplomática dos Estados Unidos, tendo sido fundada por ex-escravizados norte-americanos libertos."
    ),
    # Q07 (B)
    (
        "Entre 1885 e 1908, a bacia do Rio Congo foi administrada como propriedade privada pessoal do rei Leopoldo II da Bélgica sob o nome de Estado Livre do Congo. A riqueza primordial explorada sob um regime de terror extremo foi:",
        [
            "O trigo irrigado das montanhas nevadas.",
            "O látex da borracha silvestre das florestas equatoriais.",
            "A seda pura produzida por cooperativas agrícolas locais.",
            "A prata em barras refinada em fundições artesanais.",
            "A lã de ovelhas merino criada em estâncias pastoris."
        ],
        "B",
        "Com a invenção do pneu inflável de borracha e o crescimento da indústria automobilística, o látex do Congo tornou-se matéria-prima de cobiça máxima, levando Leopoldo II a escravizar populações inteiras para coletá-lo nas matas."
    ),
    # Q08 (C)
    (
        "Para forçar o cumprimento das cotas mensais de coleta de borracha e marfim no Congo de Leopoldo II, a milícia mercenária armada Force Publique adotou práticas sistemáticas de terror, como:",
        [
            "O pagamento de horas extras em moedas de ouro cunhadas nos bancos de Bruxelas.",
            "A distribuição de maquinário agrícola a vapor para todas as famílias camponesas.",
            "O sequestro de mulheres, trabalho compulsório sob chicote e amputação sistemática de mãos e pés de aldeões e crianças.",
            "A construção de bibliotecas públicas gratuitas nas aldeias da etnia Kuba.",
            "A realização de cursos profissionalizantes sobre navegação marítima no porto de Antuérpia."
        ],
        "C",
        "A Force Publique praticou atrocidades indescritíveis: mantinha mulheres e crianças reféns, queimava aldeias e amputava as mãos de homens e jovens como comprovante militar de munição gasta, provocando a morte de cerca de dez milhões de congoleses."
    ),
    # Q09 (D)
    (
        "A conquista e a exploração colonial do subcontinente indiano foram coordenadas até 1858 não diretamente pelo parlamento britânico, mas por uma corporação monopolista privada: a:",
        [
            "Companhia das Índias Ocidentais holandesa.",
            "Sociedade Geral de Navegação Francesa.",
            "Associação Bancária Internacional de Viena.",
            "Companhia Britânica das Índias Orientais.",
            "Liga Hanseática do Mar do Norte."
        ],
        "D",
        "A Companhia Britânica das Índias Orientais (East India Company) estabeleceu seu domínio sobre a Índia mediante exércitos mercenários próprios, arrecadação fiscal impiedosa e exploração de monopólios comerciais após a Batalha de Plassey (1757)."
    ),
    # Q10 (E)
    (
        "Um dos impactos econômicos mais devastadores da dominação britânica sobre a Índia tradicional foi a desindustrialização forçada de suas manufaturas. Esse processo resultou em:",
        [
            "Aumento salarial de todos os tecelões indianos pago diretamente pelo parlamento de Londres.",
            "Substituição das ferrovias por canais de irrigação administrados por ordens monásticas budistas.",
            "Transferência de todas as tecelagens a vapor de Manchester para as margens do Rio Ganges.",
            "Criação de sindicatos industriais mistos chefiados por príncipes hindus em todas as províncias.",
            "Arruinamento completo da tradicional tecelagem de algodão artesanal indiana perante a invasão de tecidos fabris baratos britânicos."
        ],
        "E",
        "A Inglaterra barrou os tecidos de algodão indianos com altas tarifas alfandegárias na metrópole e inundou o mercado da colônia com tecidos ingleses mecanizados, destruindo a manufatura têxtil nativa e reduzindo a Índia a exportadora de algodão cru."
    ),
    # Q11 (A)
    (
        "A Revolta dos Cipaios (1857-1858), grandioso levante popular ocorrido no norte da Índia contra o domínio britânico, teve como estopim imediato:",
        [
            "A introdução do novo fuzil Enfield cujos cartuchos vinham untados com banha de porco e vaca, ofendendo as fés muçulmana e hindu.",
            "A ordem expressa de fechamento de todos os templos religiosos católicos construídos na cidade de Calcutá.",
            "A proibição imposta pelo imperador Bahadur Shah II ao comércio de pimenta e noz-moscada com a França.",
            "A exigência de que todos os soldados nativos aprendessem a língua alemã em menos de quatro semanas.",
            "A decisão da marinha inglesa de queimar a totalidade das reservas de carvão mineral de Déli."
        ],
        "A",
        "Como os soldados cipaios precisavam rasgar com os dentes a ponta dos cartuchos besuntados de gordura bovina (animal sagrado hindu) e suína (animal impuro muçulmano), o procedimento foi encarado como afronta religiosa deliberada, deflagrando o motim armado."
    ),
    # Q12 (B)
    (
        "Após o esmagamento implacável da Revolta dos Cipaios pelas tropas coloniais em 1858, a estrutura administrativa da Índia sofreu qual alteração estrutural profunda?",
        [
            "A proclamação da república socialista indiana sob a liderança dos trabalhadores ferroviários de Bombaim.",
            "A extinção da Companhia das Índias Orientais e a subordinação direta do território à Coroa britânica (Raj Britânico).",
            "A devolução perpétua da soberania política às lideranças tribais do deserto de Thar.",
            "A doação do subcontinente indiano aos armadores comerciais do reino de Portugal.",
            "A transformação da cidade de Déli em porto livre sob administração exclusiva da corte espanhola."
        ],
        "B",
        "O Parlamento de Londres dissolveu a Companhia das Índias Orientais e assumiu a governança direta da Índia através de um vice-rei colonial; em 1876, a Rainha Vitória foi coroada Imperatriz da Índia, consagrando o país como a 'Jóia da Coroa'."
    ),
    # Q13 (C)
    (
        "Durante séculos, a dinastia Qing da China manteve o comércio com o Ocidente estritamente restrito através do 'Sistema de Cantão'. Esse modelo comercial gerava um grave déficit econômico para a Grã-Bretanha porque:",
        [
            "Os chineses exigiam receber manufaturas inglesas de ferro em quantidades superiores à capacidade das fundições britânicas.",
            "A Inglaterra era obrigada a comprar arroz integral em troca de títulos de dívida pública emitidos pelo parlamento russo.",
            "A China exportava montanhas de chá, seda e porcelana, mas só aceitava pagamento em moedas de prata pura, desinteressada em manufaturas inglesas.",
            "O imperador chinês proibiu a entrada de navios mercantes em qualquer oceano situado a leste do estreito de Malaca.",
            "Os mercadores britânicos eram forçados a doar toda a sua produção de tecidos de lã para o mosteiro imperial de Pequim."
        ],
        "C",
        "Os britânicos consumiam gigantescas quantidades de chá chinês, mas como a China produzia tudo o que necessitava, a Coroa britânica sangrava suas reservas de prata para quitar a balança comercial deficitária."
    ),
    # Q14 (D)
    (
        "Para estancar a sangria de prata e inverter a balança comercial desfavorável com o Império Chinês no século XIX, mercadores britânicos recorreram a qual estratégia criminosa?",
        [
            "À introdução maciça e clandestina de ópio refinado na Índia britânica e contrabandeado para a sociedade chinesa.",
            "À exportação clandestina de armas de fogo modernas para os camponeses que preparavam a revolução republicana em Cantão.",
            "Ao envio sistemático de livros didáticos protestantes traduzidos para o mandarim para fechar as escolas confucionistas.",
            "À queima intencional de todas as plantações de amoreiras para forçar a compra de lãs de ovelha inglesa.",
            "À compra de palácios imperiais em Pequim mediante moedas de bronze falsificadas em Liverpool."
        ],
        "D",
        "A Companhia Britânica das Índias Orientais monopolizou a produção de papoula e ópio na Índia e despejou o narcótico na China através de contrabandistas, gerando milhões de viciados e drenando a prata chinesa de volta para Londres."
    ),
    # Q15 (E)
    (
        "A Primeira Guerra do Ópio (1839-1842) foi deflagrada após uma enérgica medida de soberania adotada pelas autoridades imperiais chinesas. Tratou-se de:",
        [
            "O bombardeio da cidade de Londres por uma esquadra naval de juncos chineses blindados.",
            "O fechamento dos canais de navegação do Rio Yangtsé a todas as embarcações pertencentes a súditos franceses.",
            "A execução pública de todos os diplomatas norte-americanos residentes na embaixada de Xangai.",
            "A queima de todas as plantações de chá da província de Sichuan para evitar a exportação de folhas secas.",
            "A apreensão e destruição no mar de mais de vinte mil caixas de ópio contrabandeadas por navios britânicos no porto de Cantão."
        ],
        "E",
        "O comissário Lin Zexu confiscou e destruiu as caixas de ópio dos mercadores ingleses em Cantão; o governo britânico alegou atentado à propriedade privada e ao 'livre comércio', enviando canhoneiras para forçar a rendição militar da China."
    ),
    # Q16 (A)
    (
        "O Tratado de Nanquim, assinado em 1842 após a derrota militar chinesa na Primeira Guerra do Ópio, inaugurou a era dos 'Tratados Desiguais'. Entre suas cláusulas centrais, figuravam:",
        [
            "A abertura de cinco portos chineses ao comércio britânico, a cessão colonial da ilha de Hong Kong e indenização em prata.",
            "A anexação imediata de toda a província da Manchúria pelo império do Japão com aval da marinha inglesa.",
            "A renúncia da Grã-Bretanha ao comércio marítimo no Pacífico em favor de companhias mercantis da Espanha.",
            "A entrega gratuita de todas as colheitas de arroz de Pequim para alimentar a nobreza imperial de Berlim.",
            "A proibição do consumo de ópio em todo o continente asiático sob a fiscalização de tropas russas."
        ],
        "A",
        "O Tratado de Nanquim (1842) forçou a China a abrir portos como Xangai e Cantão, entregar Hong Kong à Inglaterra por mais de um século, pagar 21 milhões de dólares em prata e conceder extraterritorialidade jurídica aos britânicos."
    ),
    # Q17 (B)
    (
        "A cláusula da 'extraterritorialidade' jurídica, imposta à China nos Tratados Desiguais do século XIX pelas potências ocidentais, estipulava que:",
        [
            "Cidadãos chineses tinham o direito de votar nas eleições parlamentares realizadas nas cidades de Paris e Londres.",
            "Estrangeiros que cometessem crimes em solo chinês só poderiam ser julgados pelos tribunais consulares de seus próprios países.",
            "Os tribunais imperiais manchus passavam a ter jurisdição sobre todas as fazendas agrícolas da Austrália.",
            "Os magistrados de Pequim podiam prender generais europeus que navegassem nas águas do mar Mediterrâneo.",
            "Todos os prisioneiros de guerra ocidentais deveriam ser libertados para trabalhar como conselheiros do imperador."
        ],
        "B",
        "A extraterritorialidade violava a soberania judicial da China, garantindo imunidade de fato aos europeus, que ficavam isentos de punições pela lei chinesa e eram julgados com complacência por seus próprios cônsules."
    ),
    # Q18 (C)
    (
        "A Segunda Guerra do Ópio (1856-1860), travada conjuntamente por tropas britânicas e francesas contra a China, teve como momento de maior barbárie cultural:",
        [
            "O bombardeio aéreo com mísseis teleguiados sobre os arrozais da bacia do Rio Amarelo.",
            "A demolição de todas as seções de pedra da Grande Muralha da China por dinamite industrial.",
            "O saque desenfreado e o incêndio completo do suntuoso Antigo Palácio de Verão (Yuanmingyuan) em Pequim.",
            "A inundação intencional das cidades portuárias do sul provocada pela abertura de diques marítimos.",
            "O confisco de todos os instrumentos musicais tradicionais para doação a museus da Dinamarca."
        ],
        "C",
        "Tropas anglo-francesas pilharam milhares de relíquias e obras de arte inestimáveis do Antigo Palácio de Verão e, por ordem de Lorde Elgin, incendiaram o monumental complexo arquitetônico durante 48 horas, gerando o célebre protesto de Victor Hugo."
    ),
    # Q19 (D)
    (
        "No final do século XIX, a dominação sobre a China não se converteu em uma colônia territorial única, mas estruturou-se na divisão do país em:",
        [
            "Repúblicas confederadas independentes governadas por chefes militares muçulmanos.",
            "Ducados feudais hereditários controlados por bispos da Igreja Ortodoxa Russa.",
            "Comunas camponesas cooperativas com posse coletiva de todas as jazidas de carvão mineral.",
            "Esferas de Influência, em que potências (Grã-Bretanha, França, Alemanha, Rússia e Japão) monopolizavam portos, minas e ferrovias.",
            "Cidades e estados autônomos subordinados unicamente aos decretos alfandegários da corte de Roma."
        ],
        "D",
        "Mantendo formalmente a dinastia manchu Qing enfraquecida no trono, as grandes potências retalharam a China em 'Esferas de Influência', onde cada império controlava ferrovias, concessões alfandegárias e minérios exclusivos."
    ),
    # Q20 (E)
    (
        "A Rebelião dos Boxers (1899-1901), insurreição popular violenta e nacionalista que sacudiu o norte da China, teve como objetivo primordial:",
        [
            "Impor o modelo republicano dos Estados Unidos e adotar o inglês como língua oficial de Pequim.",
            "Defender a abertura irrestrita de todas as cidades do interior à instalação de bancos industriais britânicos.",
            "Promover a aliança militar incondicional entre a corte imperial manchu e o governo imperial de Berlim.",
            "Expulsar a totalidade dos imigrantes japoneses para permitir o retorno de missionários católicos franceses.",
            "Expulsar todos os estrangeiros invasores, missionários cristãos e influências ocidentais do território chinês."
        ],
        "E",
        "A sociedade secreta dos 'Punhos Harmoniosos e Justos' (Boxers) canalizou a revolta das massas chinesas contra a opressão colonial, missionários e ferrovias estrangeiras; a rebelião foi esmagada por uma expedição militar de oito potências coligadas."
    )
]

inter_list = [
    # Q21 (A)
    (
        "Em sua obra fundamental 'O Imperialismo: Fase Superior do Capitalismo' (1916), Vladimir I. Lênin formula a teoria econômica do neocolonialismo. Segundo a tese leninista, o imperialismo do século XIX constitui:",
        [
            "Uma consequência estrutural da transição do capitalismo de livre concorrência para o capitalismo monopolista financeiro, exigindo a exportação de capitais excedentes e a partilha territorial das fontes de matérias-primas.",
            "Uma conspiração pessoal de monarcas absolutistas empobrecidos que buscavam saquear tesouros reais para manter luxos cortesãos em Versalhes.",
            "Um projeto altruísta financiado por sindicatos operários europeus para fundar cooperativas de manufatura têxtil no continente africano.",
            "Uma reação desordenada das potências ocidentais às ameaças de invasão militar de impérios nômades provenientes da Ásia Central.",
            "Um plano de preservação ecológica concebido para impedir a queima de combustíveis fósseis nas indústrias da Europa Ocidental."
        ],
        "A",
        "Lênin demonstrou que a fusão entre capital bancário e industrial (capital financeiro) e a formação de monopólios geraram superacumulação de lucros; a exportação de capitais para a periferia e a conquista armada de colônias tornaram-se necessidades vitais do sistema."
    ),
    # Q22 (B)
    (
        "A filósofa Hannah Arendt, no segundo volume de 'As Origens do Totalitarismo' (1951), estabelece uma conexão histórica crucial entre o imperialismo oitocentista na África e as catástrofes políticas do século XX europeu ao apontar que:",
        [
            "O comércio de borracha do Congo Belga financiou a construção dos primeiros moinhos de trigo no sul da França.",
            "As colônias africanas funcionaram como laboratórios institucionais onde foram criados o racismo como política de Estado e a burocracia administrativa do massacre populacional, mais tarde aplicados pelo Nazismo.",
            "Os chefes tradicionais africanos foram os principais conselheiros jurídicos na redação das constituições democráticas da Europa.",
            "A partilha da África gerou um longo período de paz perpétua e harmonia diplomática absoluta entre todas as potências da Europa.",
            "O imperialismo promoveu a transferência pacífica de todas as frotas de guerra ocidentais para o controle da Sociedade das Nações."
        ],
        "B",
        "Hannah Arendt demonstrou que práticas genocidas (como o extermínio dos Hereros e Namas na Namíbia) e a ideologia da superioridade biológica testadas nas colônias serviram de base ideológica e técnica para os crimes do totalitarismo na Europa."
    ),
    # Q23 (C)
    (
        "A destruição da manufatura têxtil de algodão da Índia pela Inglaterra colonial no século XIX ilustra perfeitamente o funcionamento do 'Pacto Neocolonial'. Esse mecanismo estruturava-se de modo que:",
        [
            "A metrópole fornecia matéria-prima agrícola barata para que a colônia desenvolvesse as mais avançadas indústrias automatizadas do planeta.",
            "As fábricas coloniais concorriam livremente com os produtores metropolitanos sem a incidência de quaisquer tarifas ou taxas de alfândega.",
            "A colônia era desindustrializada forçadamente e coagida a exportar matéria-prima bruta (algodão) e a importar manufaturas industrializadas da metrópole.",
            "O governo metropolitano subsidiava a produção artesanal nativa com o objetivo de preservar os equilíbrios comunitários tradicionais.",
            "Os tecelões indianos mantinham o monopólio exclusivo das exportações de seda e calicos para todo o mercado norte-americano."
        ],
        "C",
        "O imperialismo impôs uma divisão internacional do trabalho desigual: a Índia foi reduzida à condição de fornecedora primária de algodão cru para as tecelagens de Lancashire e consumidora compulsória de tecidos ingleses industrializados."
    ),
    # Q24 (D)
    (
        "Na denúncia histórica das atrocidades no Congo de Leopoldo II, o diplomata britânico Roger Casement e o jornalista E. D. Morel utilizaram com grande pioneirismo registros fotográficos (como as imagens de Alice Seeley Harris). O impacto desses registros residiu em:",
        [
            "Comprovar que as ferrovias belgas ofereciam serviços de passageiros gratuitos para todas as famílias camponesas.",
            "Desmentir categoricamente os rumores de violência ao registrar a celebração alegre de festivais agrícolas tradicionais.",
            "Demonstrar que o monarca belga utilizava a totalidade dos lucros da borracha para financiar hospitais públicos na bacia do Rio Níger.",
            "Expor perante a opinião pública internacional a prova visual irrefutável de mutilações e assassinatos de nativos, desmontando o mito da filantropia cristã de Leopoldo II.",
            "Convencer o parlamento francês a enviar tropas mercenárias para expandir o regime das cotas de látex em Madagascar."
        ],
        "D",
        "As fotografias de pais congoleses contemplando as mãos decepadas de seus filhos chocaram a opinião pública ocidental, gerando protestos mundiais que desmascararam a fachada humanitária de Leopoldo II e forçaram a intervenção do Parlamento belga em 1908."
    ),
    # Q25 (E)
    (
        "A Batalha de Ádua (1896) constituiu um acontecimento singular e de enorme simbolismo na história das resistências africanas contra o imperialismo europeu porque:",
        [
            "Resultou na anexação voluntária da Etiópia ao império militar britânico em troca de armamentos modernos.",
            "Foi o único conflito militar no qual forças armadas de mercenários espanhóis combateram ao lado de marinheiros suecos.",
            "Consagrou a vitória da armada naval da França sobre as tropas de terra do imperador Menelik II.",
            "Provocou a dissolução imediata de todas as tribos nômades que habitavam a região do Chifre da África.",
            "O exército etíope do imperador Menelik II derrotou fragorosamente as tropas coloniais da Itália, garantindo a independência da Etiópia."
        ],
        "E",
        "Em Ádua, a Etiópia tornou-se o único país africano a esmagar uma potência colonial europeia invasora em uma grande batalha moderna, assegurando sua soberania política e desmontando os dogmas racistas da invencibilidade militar branca."
    ),
    # Q26 (A)
    (
        "Ao examinar a obra 'O Coração das Trevas' (1899), de Joseph Conrad, o ensaísta nigeriano Chinua Achebe reconhece o mérito da crítica conradiana à cobiça colonial, mas aponta uma limitação estrutural no texto, manifestada em:",
        [
            "Desumanizar o continente africano ao retratá-lo como um espaço mudo e selvagem que funciona apenas como espelho para a crise psicológica e moral do homem branco.",
            "Defender expressamente a legalidade dos massacres cometidos pelas tropas de infantaria do rei da Bélgica no porto de Matadi.",
            "Exigir que todas as aldeias do vale do Rio Congo abandonassem o uso de tambores para aprender a executar sinfonias alemãs de Beethoven.",
            "Afirmar que a extração da borracha equatorial deveria ser administrada unicamente por bispos católicos de Roma.",
            "Ignorar a existência de rios e florestas tropicais na geografia do continente africano."
        ],
        "A",
        "Achebe apontou que, embora Conrad critique a crueldade do imperialismo personificado em Kurtz, sua narrativa nega voz e humanidade aos africanos, reduzindo o continente a um cenário demoníaco destinado a testar a sanidade da mente europeia."
    ),
    # Q27 (B)
    (
        "A tática do 'dividir para governar' (divide et impera), amplamente operada pela administração imperial britânica na Índia, manifestou-se de forma sistemática em:",
        [
            "Repartir todas as terras produtivas da província do Punjab entre as famílias de camponeses sem-terra.",
            "Estimular e aprofundar antagonismos religiosos e comunitários entre hindus e muçulmanos para enfraquecer a articulação de uma frente nacionalista unificada.",
            "Garantir a eleição direta de parlamentares operários para todos os cargos de chefia do governo do vice-rei em Calcutá.",
            "Proibir o casamento civil entre cidadãos que pertencessem à mesma denominação religiosa em território indiano.",
            "Transferir a administração das receitas tributárias coloniais diretamente para os mosteiros tibetanos dos Himalaias."
        ],
        "B",
        "A Grã-Bretanha fomentou disputas sectárias entre maiorias hindus e minorias muçulmanas (concedendo privilégios e representações separadas), impedindo a construção de uma solidariedade anticolonial comum e preparando a trágica Partição de 1947."
    ),
    # Q28 (C)
    (
        "A Primeira Guerra do Ópio (1839-1842) encerrou o longo isolamento chinês do Sistema de Cantão e demonstrou a superioridade bélica trazida pela Revolução Industrial. Essa supremacia militar ocidental traduziu-se no uso de:",
        [
            "Bombardeiros atômicos supersônicos e satélites espiões que mapeavam os arrozais do norte.",
            "Carruagens medievais blindadas com tábuas de carvalho e catapultas de pedras incandescentes.",
            "Canhoneiras a vapor com cascos blindados de ferro e artilharia naval de tiro rápido capazes de subir rios e destruir fortes costeiros.",
            "Tropas mercenárias de samurais japoneses montados em camelos nos desertos da Mongólia.",
            "Armaduras de placas de aço forjadas nas oficinas artesanais do vale do Rio Reno."
        ],
        "C",
        "A esquadra britânica contava com modernos navios a vapor blindados (como o famoso 'Nemesis'), que navegavam contra ventos e correntes, adentravam os rios chineses e pulverizavam os fortes imperiais tradicionais de madeira e pedra."
    ),
    # Q29 (D)
    (
        "A célebre carta de protesto do escritor francês Victor Hugo em 1861 ('Lettre au Capitaine Butler sur le Sac du Palais d'Été') condenou com veemência a atuação das tropas ocidentais na China ao declarar que:",
        [
            "A marinha francesa deveria comprar a totalidade dos juncos mercantes chineses para evitar novos confrontos navais.",
            "A queima do palácio havia sido provocada por camponeses locais que comemoravam a fundação da república laica.",
            "O imperador chinês cometeu um ato de generosidade ao doar os tesouros artísticos imperiais para os museus de Londres e Paris.",
            "Dois bandidos — chamados França e Inglaterra — haviam invadido, saqueado e incendiado um patrimônio artístico da humanidade em nome de uma civilização hipócrita.",
            "Os soldados franceses deveriam permanecer em Pequim para construir templos católicos no centro da Cidade Proibida."
        ],
        "D",
        "Victor Hugo denunciou a barbárie perpetrada por seu próprio país e pela Grã-Bretanha no saque e destruição do Yuanmingyuan, expondo a inversão moral em que os autoproclamados 'homens civilizados' agiram como saqueadores selvagens contra a China."
    ),
    # Q30 (E)
    (
        "A partilha da África em fronteiras artificiais traçadas com régua na Conferência de Berlim gerou consequências estruturais devastadoras que se estendem até o tempo presente. Entre esses desdobramentos, inclui-se:",
        [
            "O surgimento de democracias parlamentares estáveis e ricas em todas as províncias do continente no início do século XX.",
            "A erradicação imediata de qualquer forma de epidemia ou doença tropical nas florestas do vale do Rio Congo.",
            "A unificação política de todas as nações do Saara sob a liderança do império monárquico da Suécia.",
            "O abandono total de todas as minas de diamantes e ouro do território africano em benefício da silvicultura.",
            "A eclosão de guerras civis e conflitos interétnicos violentos após os processos de descolonização, em virtude da reunião compulsória de etnias rivais no mesmo Estado nacional."
        ],
        "E",
        "Ao ignorar as identidades e fronteiras pré-coloniais, as potências geraram Estados nacionais pós-independência artificialmente heterogêneos, semeando as bases para tragédias humanitárias contemporâneas (como o genocídio de Ruanda em 1994)."
    ),
    # Q31 (A)
    (
        "O colapso da tradicional agricultura de subsistência comunitária em diversas regiões da África colonizada esteve diretamente associado à imposição do sistema de 'plantation' monocultora voltada para o mercado metropolitano. Essa alteração provocou:",
        [
            "Crises crônicas de fome e desnutrição entre as populações nativas, uma vez que as melhores terras agrícolas foram drenadas para o plantio de culturas de exportação (cacau, algodão, amendoim e café).",
            "Aumento substancial da produção de cereais locais e enriquecimento das cooperativas de pequenos agricultores nativos.",
            "Distribuição gratuita de fertilizantes industriais modernos trazidos de laboratórios de química da Dinamarca.",
            "Abolição definitiva de qualquer cobrança de impostos monetários por parte dos governadores coloniais europeus.",
            "Substituição integral da dieta alimentar africana por massas italianas e azeites finos importados de Nápoles."
        ],
        "A",
        "A substituição da policultura de subsistência por monoculturas de exportação para as indústrias da metrópole, somada aos impostos de palhota que forçavam o trabalho nas plantações, destruiu a segurança alimentar dos povos africanos, provocando fomes massivas."
    ),
    # Q32 (B)
    (
        "O massacre dos povos Herero e Nama na Namíbia (1904-1908), comandado pelo general alemão Lothar von Trotha, é reconhecido por historiadores contemporâneos e pela ONU como o primeiro genocídio do século XX. O plano de extermínio caracterizou-se por:",
        [
            "Promover a integração pacífica dos indígenas hereros na assembleia de deputados do parlamento de Berlim.",
            "A emissão de ordens formais de aniquilação ('Vernichtungsbefehl'), expulsando homens, mulheres e crianças para o deserto de Omaheke para morrerem de sede e fome, cercando os poços d'água.",
            "A transferência voluntária das famílias nativas em navios a vapor rumo a fazendas de trigo na América do Sul.",
            "O fornecimento diário de rações alimentares e medicamentos de ponta trazidos da Cruz Vermelha internacional.",
            "A doação perpétua das jazidas de diamantes aos sobreviventes das batalhas de cavalaria no planalto central."
        ],
        "B",
        "Von Trotha emitiu uma proclamação de extermínio explícita, empurrando a nação Herero para o deserto árido sem água e metralhando os que tentavam retornar, exterminando cerca de 80% dos Hereros e 50% dos Namas em campos de concentração."
    ),
    # Q33 (C)
    (
        "A imposição de tributos em dinheiro (como o 'imposto de palhota' ou 'hut tax') pelas administrações coloniais europeias na África tinha como propósito socioeconômico central:",
        [
            "Garantir a devolução de todas as receitas arrecadadas para a melhoria da habitação dos camponeses nativos.",
            "Permitir que os chefes tradicionais comprassem fábricas têxteis instaladas nas cidades de Liverpool e Marselha.",
            "Forçar os africanos a ingressarem no mercado de trabalho assalariado ou compulsório nas minas e plantações coloniais para obter moedas europeias e pagar os tributos.",
            "Extinguir todas as formas de moeda fiduciária na Europa e substituir o ouro por conchas marinhas sagradas.",
            "Incentivar o regresso de todas as famílias rurais para a vida comunitária isolada nas florestas equatoriais."
        ],
        "C",
        "Como as economias tradicionais africanas não utilizavam moeda monetária europeia, a cobrança de impostos em dinheiro obrigava os homens adultos a abandonarem suas lavouras e se submeterem ao trabalho degradante nas minas e fazendas coloniais."
    ),
    # Q34 (D)
    (
        "A dominação imperialista francesa no Sudeste Asiático (a constituição da Indochina Francesa, reunindo Vietnã, Laos e Camboja) caracterizou-se pela exploração intensiva de quais recursos estratégicos?",
        [
            "Cereais de inverno, petróleo de águas profundas e gado leiteiro de raça holandesa.",
            "Lã de vicunha, carvão vegetal e minério de urânio enriquecido.",
            "Madeiras nobres de carvalho europeu, azeitonas e vinhos de exportação.",
            "Látex da borracha em vastos seringais, minério de estanho, carvão mineral e cultivo extensivo de arroz para exportação.",
            "Trigo candial irrigado, hulha betuminosa e manufaturas finas de seda renana."
        ],
        "D",
        "A França estruturou a União Indochinesa como um grande enclave extrativo, explorando os imensos arrozais do delta do Rio Mekong, o estanho e, sobretudo, os gigantescos seringais de borracha mantidos sob regimes brutais de trabalho forçado."
    ),
    # Q35 (E)
    (
        "A reação nacionalista chinesa conhecida como Movimento de Autofortalecimento (segunda metade do século XIX), articulada por setores da burocracia manchu, buscou responder à humilhação dos Tratados Desiguais por meio:",
        [
            "Da adoção imediata da monarquia constitucional inglesa e da renúncia ao uso da escrita milenar em ideogramas.",
            "Da destruição de todos os canhões e navios de guerra do império para converter o país em um protetorado suíço.",
            "Da transferência da capital imperial para a ilha de Formosa com a entrega do continente à armada russa.",
            "Do fechamento total de todas as escolas budistas e da conversão compulsória da nobreza ao catolicismo romano.",
            "Da apropriação seletiva da tecnologia militar ocidental (armamentos, arsenais modernos e telégrafos) mantendo os valores filosóficos e a estrutura política tradicional confucionista."
        ],
        "E",
        "O lema do movimento ('conhecimento chinês como essência, aprendizado ocidental para utilidade prática') pretendia modernizar as defesas militares e indústrias bélicas da China sem alterar a estrutura autocrática do império Qing."
    ),
    # Q36 (A)
    (
        "A Guerra dos Bôeres (1899-1902), travada no extremo sul do continente africano, opôs o Império Britânico às repúblicas bôeres de colonos de origem holandesa (Transvaal e Estado Livre de Orange). O móvel fundamental do conflito foi:",
        [
            "A descoberta das mais ricas jazidas de ouro do mundo no Witwatersrand e de diamantes em Kimberley, cobiçadas pelos monopólios britânicos de Cecil Rhodes.",
            "A recusa dos colonos bôeres em cultivar laranjas e videiras para abastecer as tripulações mercantes da marinha francesa.",
            "Uma disputa doutrinária sobre a legitimidade da tradução da Bíblia sagrada para o idioma dos povos bantos.",
            "A tentativa dos fazendeiros holandeses de entregar o controle militar do porto de Durban para a coroa de Portugal.",
            "O desinteresse da Inglaterra em manter qualquer base de reabastecimento de navios na rota do Cabo da Boa Esperança."
        ],
        "A",
        "A cobiça do Império Britânico e de magnatas coloniais (como Cecil Rhodes) pelo fabuloso ouro de Joanesburgo e diamantes de Kimberley deflagrou a guerra sangrenta contra os bôeres, resultando no controle britânico sobre o território da África do Sul."
    ),
    # Q37 (B)
    (
        "O pioneirismo dos britânicos na Guerra dos Bôeres no que concerne a métodos de contrainsurgência militar envolveu a criação de:",
        [
            "Cooperativas de crédito rurais para a concessão de empréstimos sem juros às viúvas camponesas.",
            "Campos de concentração onde mais de vinte mil mulheres e crianças bôeres e milhares de africanos morreram de fome e epidemias em condições infectas.",
            "Universidades técnicas bilíngues para a formação de novos magistrados judiciais independentes.",
            "Companhias de teatro itinerantes encarregadas de difundir comédias românticas nas áreas de combate.",
            "Batalhões de infantaria desarmados encarregados de restaurar as casas de madeira destruídas pelo fogo."
        ],
        "B",
        "Para quebrar a tática de guerrilha dos bôeres, as tropas britânicas de Lorde Kitchener adotaram a tática da terra arrasada (queima de fazendas) e confinaram dezenas de milhares de civis em campos de concentração superlotados e desprovidos de higiene."
    ),
    # Q38 (C)
    (
        "A expedição naval norte-americana do comodoro Matthew Perry à baía de Tóquio em 1853 forçou a abertura dos portos do Japão feudal. A resposta histórica das elites japonesas diferenciou-se radicalmente da trajetória da China porque:",
        [
            "O Japão aceitou voluntariamente se transformar em uma colônia submissa da armada imperial britânica por meio século.",
            "As autoridades imperiais renunciaram a qualquer tentativa de industrialização para preservar as espadas dos samurais.",
            "O Japão deflagrou a Restauração Meiji (1868), modernizando rapidamente sua economia e forças armadas para tornar-se uma potência imperialista própria.",
            "O xogunato baniu a produção de seda e cerâmica para dedicar-se unicamente ao cultivo de trigo siberiano.",
            "O imperador japonês converteu-se ao protestantismo luterano e aboliu a soberania territorial das ilhas."
        ],
        "C",
        "Em vez de ser colonizado, o Japão promoveu a Revolução/Restauração Meiji: centralizou o poder no imperador, importou tecnologia industrial pesada do Ocidente, aboliu o feudalismo e converteu-se em uma nação imperialista que derrotou a China (1895) e a Rússia (1905)."
    ),
    # Q39 (D)
    (
        "As rivalidades interimperialistas decorrentes da corrida colonial na África e na Ásia no final do século XIX (como a crise de Fachoda em 1898 e as crises no Marrocos em 1905 e 1911) exerceram qual papel na geopolítica mundial?",
        [
            "Promoveram a dissolução voluntária de todas as alianças militares existentes entre os governos europeus.",
            "Estimularam a entrega de todo o comércio colonial para a mediação pacífica dos bispos católicos de Roma.",
            "Extinguiram as disputas territoriais mediante a concessão de empréstimos sem juros dos bancos alemães para a marinha francesa.",
            "Alimentaram a corrida armamentista naval e a formação de blocos antagônicos de alianças que culminaram na deflagração da Primeira Guerra Mundial em 1914.",
            "Garantiram a assinatura de um tratado de desarmamento geral com o fechamento definitivo de todas as indústrias químicas pesadas."
        ],
        "D",
        "O choque constante entre as potências pela partilha dos mercados coloniais e fontes de matéria-prima gerou atritos diplomáticos permanentes, consolidando a Tríplice Entente e a Tríplice Aliança e armando o pavio que explodiria na Grande Guerra."
    ),
    # Q40 (E)
    (
        "Em perspectiva panorâmica, o ciclo neocolonial do século XIX evidenciou a profunda contradição entre os discursos políticos metropolitanos e as práticas reais exercidas além-mar. Essa antinomia manifestou-se no fato de que:",
        [
            "As potências europeias fecharam todas as suas fábricas industriais para transferir seus lucros aos trabalhadores coloniais.",
            "As sociedades ocidentais abandonaram o regime monárquico nas metrópoles para instaurar ditaduras militares permanentes na Europa.",
            "Os governantes coloniais renunciaram a qualquer autoridade militar em favor de assembleias de chefes religiosos tradicionais.",
            "A expansão ultramarina foi rejeitada por todos os partidos políticos e intelectuais das capitais da Europa Ocidental.",
            "Enquanto as burguesias europeias celebravam em suas capitais o liberalismo, os direitos civis, a ciência e a democracia parlamentar, impuseram às colônias regimes de tirania despótica, trabalho forçado, racismo biológico e violência sistemática."
        ],
        "E",
        "A 'Belle Époque' e os avanços republicanos e liberais na Europa foram sustentados materialmente pela pilhagem violenta e pela mais cruel opressão racial e despótica exercida sobre centenas de milhões de seres humanos na África e na Ásia."
    )
]

diff_list = [
    # Q41 (A)
    (
        "Considere a formulação clássica do economista liberal britânico John A. Hobson em sua obra pioneira 'Imperialism: A Study' (1902):\n\n'O imperialismo é o fruto amargo da má distribuição da riqueza interna. O poder aquisitivo insuficiente das massas trabalhadoras impede que as manufaturas domésticas sejam consumidas em seu país de origem. Os proprietários de capitais excedentes pressionam seus governos a conquistar novos mercados exteriores para evitar que seus lucros entrem em colapso.'\n(HOBSON, John A. Imperialism: A Study. Adaptado).\n\nCom base na análise do autor e nos condicionantes socioeconômicos da Segunda Revolução Industrial, avalie a dinâmica do Neocolonialismo:",
        [
            "Demonstra que o motor fundamental da expansão imperialista residiu no subconsumo interno gerado pelos baixos salários operários e na saturação de capitais excedentes, impulsionando a busca armada por colônias para garantir a reprodução dos lucros monopolistas.",
            "Afirma que o imperialismo resultou exclusivamente da generosidade das burguesias ocidentais que pretendiam elevar o padrão de vida das populações africanas por meio da distribuição gratuita de mercadorias fabris.",
            "Sustenta que as guerras coloniais foram arquitetadas por lideranças operárias socialistas com o objetivo deliberado de falir as corporações bancárias das metrópoles.",
            "Argumenta que a conquista de colônias não apresentava qualquer relevância econômica real para as grandes indústrias, constituindo apenas uma distração estética para a nobreza aristocrática rural.",
            "Conclui que o comércio com o continente africano gerava prejuízos contínuos e foi mantido unicamente por pressões teológicas emitidas pelas congregações missionárias de Genebra."
        ],
        "A",
        "- **Etapa 1:** O texto de Hobson vincula a gênese do imperialismo à contradição interna da economia industrial europeia: a profunda desigualdade na distribuição de renda limitava a capacidade do mercado interno em absorver a gigantesca produção fabril.\n- **Etapa 2:** Diante da saturação de mercadorias e da queda das taxas de lucro domésticas, o capital financeiro pressionou as estruturas estatais a conquistarem militarmente novos territórios para abrir mercados protegidos e aplicar capitais com retornos elevados.\n- **Etapa 3:** A alternativa A expressa com precisão a tese de Hobson e as raízes materiais da expansão; as demais opções sustentam generosidades irreais, conspirações operárias absurdas ou negam a relevância econômica colonial."
    ),
    # Q42 (B)
    (
        "Considere o trecho da ata geral da Conferência de Berlim (1885):\n\n'Todas as potências que exercerem direitos de soberania ou uma influência nos territórios africanos comprometem-se a velar pela conservação das populações indígenas e pela melhoria de suas condições morais e materiais de existência, e a concorrer para a supressão da escravidão e sobretudo do tráfico de escravos.'\n(ATA GERAL DA CONFERÊNCIA DE BERLIM, 26 fev. 1885. Adaptado).\n\nAo contrastar a retórica humanitária do documento com as decisões práticas adotadas na partilha do continente africano, constata-se que a conferência:",
        [
            "Cumpriu integralmente suas promessas ao garantir a soberania territorial e a autodeterminação política de todos os reinos e impérios pré-coloniais africanos.",
            "Operou uma camuflagem moral desmentida pela realidade imediata, uma vez que consagrou o Princípio da Ocupação Efetiva militar e o retalhamento artificial do território em benefício exclusivo da pilhagem econômica das potências industriais.",
            "Determinou a devolução perpétua de todas as possessões costeiras de Portugal e Espanha para as confederações tribais do Congo e de Angola.",
            "Extinguiu os exércitos regulares das grandes potências imperialistas para criar uma força policial comunitária chefiada por bispos católicos de Roma.",
            "Proibiu qualquer tipo de exploração de minérios preciosos ou de recursos florestais em todo o território situado ao sul do deserto do Saara."
        ],
        "B",
        "- **Etapa 1:** A leitura atenta da Ata revela a fachada filantrópica oficial: as potências justificavam sua intervenção em nome da civilização, da abolição do tráfico negreiro e da moral cristã.\n- **Etapa 2:** Na prática das cláusulas secretas e territoriais, a Conferência fixou o 'Princípio da Ocupação Efetiva', desencadeando a violenta corrida armada pela tomada de terras, trabalho forçado compulsório e desenraizamento cultural das comunidades africanas.\n- **Etapa 3:** A alternativa B sintetiza com precisão o contraste entre o discurso ideológico de salvação moral e a prática material de rapina colonial; as outras opções atribuem cumprimentos humanitários inexistentes ao tratado."
    ),
    # Q43 (C)
    (
        "Sobre a dominação britânica na Índia e a eclosão da Rebelião dos Cipaios (1857-1858), analise as afirmativas:\n\nI. A Companhia Britânica das Índias Orientais operava não apenas como corporação comercial, mas como entidade governamental dotada de forças armadas próprias, juizados e mecanismos extorsivos de arrecadação tributária rural.\nII. A introdução dos novos fuzis Enfield com cartuchos lubrificados com banha de vaca e porco constituiu o estopim imediato de uma revolta cujas raízes profundas envolviam a desindustrialização artesanal, a humilhação cultural e a expropriação de reinos nativos.\nIII. A repressão britânica ao movimento caracterizou-se pela conciliação pacífica imediata, concedendo anistia geral e assentos ministeriais permanentes aos rebeldes no parlamento de Westminster.\n\nEstá correto o que se afirma em:",
        [
            "I, apenas.",
            "III, apenas.",
            "I e II, apenas.",
            "II e III, apenas.",
            "I, II e III."
        ],
        "C",
        "- **Etapa 1:** A afirmativa I é correta: a Companhia das Índias Orientais era um híbrido de monopólio mercantil e Estado soberano com exército próprio de nativos (cipaios) e jurisdição civil sobre centenas de milhões de habitantes.\n- **Etapa 2:** A afirmativa II é correta: o incidente dos cartuchos foi a gota d'água de um acúmulo de tensões sociais geradas pela ruína das manufaturas de algodão, impostos escorchantes sobre camponeses e desrespeito às crenças religiosas hindus e muçulmanas.\n- **Etapa 3:** A afirmativa III é falsa: a repressão colonial foi de violência brutal e sanguinária (execuções em massa na boca de canhões), culminando na transferência da colônia para a Coroa britânica sem anistias. Portanto, apenas I e II estão corretas."
    ),
    # Q44 (D)
    (
        "A Primeira Guerra do Ópio (1839-1842) e a assinatura do Tratado de Nanquim representaram um momento de inflexão nas relações entre a China e o Ocidente. Sob a perspectiva da soberania e do direito internacional, esse conflito evidenciou:",
        [
            "O respeito irrestrito da Coroa britânica às decisões sanitárias e alfandegárias legitimamente estabelecidas pelas cortes de Pequim.",
            "A capacidade das frotas de juncos de madeira chineses de derrotar esquadras a vapor modernas em combates de artilharia naval.",
            "A unificação voluntária dos impérios chinês e britânico em uma confederação comercial mista sediada na ilha de Ceilão.",
            "A imposição armada do livre comércio por uma superpotência industrial para proteger o narcotráfico ilegal de ópio, consolidando a era dos 'Tratados Desiguais' que mutilaram a soberania territorial e jurídica chinesa.",
            "O cancelamento de todas as dívidas financeiras internacionais contraídas pelas nações asiáticas junto a bancos da Europa."
        ],
        "D",
        "- **Etapa 1:** A decisão do comissário Lin Zexu de apreender e queimar o ópio inglês em Cantão constituiu um ato legítimo de defesa da saúde pública e da soberania nacional chinesa contra o narcotráfico.\n- **Etapa 2:** A reação britânica mobilizou navios a vapor blindados e artilharia naval para forçar a rendição militar, obrigando o imperador a assinar o humilhante Tratado de Nanquim (perda de Hong Kong, abertura forçada de portos e imunidade consular).\n- **Etapa 3:** A alternativa D retrata com rigor historiográfico a imposição colonial do narcotráfico disfarçada de livre-mercado; as demais opções trazem noções de respeito inexistente ou vitórias chinesas fictícias."
    ),
    # Q45 (E)
    (
        "Em seu livro 'O Fantasma do Rei Leopoldo' (1998), o historiador Adam Hochschild analisa a estrutura de exploração da borracha silvestre no Estado Livre do Congo (1885-1908). A máquina do terror administrada pela Force Publique apoiava-se fundamentalmente no fato de que:",
        [
            "As populações congolesas recebiam os mais altos salários industriais do mundo para realizarem a extração voluntária do látex nas árvores equatoriais.",
            "A Coroa belga distribuía títulos de nobreza e ações de empresas automobilísticas a todos os chefes de aldeia que cumprissem as metas de entrega.",
            "O regime operava sob vigilância internacional permanente de inspetores da Cruz Vermelha que proibiam qualquer tipo de punição física.",
            "A milícia mercenária utilizava apenas armas artesanais sem munição real para preservar a integridade física de todos os trabalhadores rurais.",
            "Para economizar cartuchos de fuzil e comprovar aos oficiais belgas que não desperdiçavam munição em caça, os soldados eram obrigados a entregar cestos de mãos humanas amputadas de homens, mulheres e crianças rebeldes ou inadimplentes."
        ],
        "E",
        "- **Etapa 1:** O sistema de trabalho forçado instituído por Leopoldo II baseava-se em cotas mensais de borracha impostas a cada aldeia; quem não atingisse a meta sofria castigos imediatos.\n- **Etapa 2:** Para controlar o gasto de balas fornecidas pela Coroa e assegurar que haviam sido usadas para reprimir rebeldes congoleses, os soldados da Force Publique precisavam apresentar aos seus superiores uma mão decepada por cada cartucho disparado.\n- **Etapa 3:** A alternativa E expressa a crueldade institucionalizada documentada por Hochschild e missionários da época; as outras alternativas inventam remunerações voluntárias ou controles humanitários desmentidos pelos fatos."
    ),
    # Q46 (A)
    (
        "Considere o seguinte trecho da famosa charge satírica francesa 'En Chine: Le gâteau des Rois et... des Empereurs' (1898), que retrata a partilha da China pelas potências imperialistas:\n\nA gravura apresenta a Rainha Vitória (Inglaterra), o Kaiser Guilherme II (Alemanha), o Czar Nicolau II (Rússia), Marianne (França) e o Imperador Meiji (Japão) reunidos ao redor de uma mesa, com facas afiadas na mão, cortando fatias de uma torta sobre a qual está escrita a palavra 'Chine', enquanto ao fundo um mandarim imperial ergue os braços em desespero impotente.\n\nA partir da análise crítica da imagem e do contexto histórico da Ásia no final do século XIX, conclui-se que:",
        [
            "A China, apesar de preservar formalmente sua dinastia monárquica manchu no poder, fora retalhada em 'Esferas de Influência' nas quais as potências estrangeiras exerciam monopólios territoriais, fiscais e minerários indisputáveis.",
            "Os governantes europeus reuniram-se em Pequim para assinar um tratado de defesa mútua que protegia os portos chineses contra as frotas de guerra dos Estados Unidos.",
            "O imperador manchu planejou a divisão amigável de seu império com o objetivo de transferir a administração financeira para bancos da Alemanha.",
            "A presença de Marianne na imagem simboliza o apoio incondicional do governo da França às revoltas populares camponesas no vale do Rio Yangtsé.",
            "A gravura celebra a expulsão definitiva de todas as potências imperialistas do continente asiático após a vitória militar dos guerreiros Boxers."
        ],
        "A",
        "- **Etapa 1:** A charge simboliza a humilhação do Império Qing, que não foi formalmente transformado em colônia territorial única de uma só metrópole (como ocorreu na Índia), mas sofreu partilha fatiada entre múltiplos impérios.\n- **Etapa 2:** Nas suas respectivas 'Esferas de Influência', britânicos, franceses, alemães, russos e japoneses controlavam ferrovias, concessões de mineração, portos e alfândegas, reduzindo o governo chinês a uma carcaça burocrática tutelada.\n- **Etapa 3:** A alternativa A traduz fielmente o significado iconográfico da torta chinesa fatiada; as outras alternativas falseiam a cena com alianças amistosas inexistentes ou vitórias rebeldes não consumadas."
    ),
    # Q47 (B)
    (
        "A resistência anticolonial no continente africano assumiu variadas formas de luta armada, política e religiosa. A Revolta Maji-Maji (1905-1907), ocorrida no território da África Oriental Alemã (atual Tanzânia), expressou essa multiplicidade ao conjugar:",
        [
            "A aliança militar entre aristocratas prussianos e pastores zulus para expulsar os comerciantes de seda vindos de Calcutá.",
            "A liderança espiritual do profeta Kinjikitile Ngwale, que difundiu a crença de que uma água sagrada ('maji') transformaria as balas de fuzil alemãs em gotas de chuva, unindo diversas etnias contra o trabalho forçado nas plantações de algodão.",
            "A intervenção militar de submarinos da marinha russa que bombardearam as praias do Oceano Índico em socorro aos camponeses locais.",
            "Um levante financiado pela Companhia Britânica das Índias Orientais para monopolizar o comércio de especiarias no lago Vitória.",
            "A adesão pacífica de todas as comunidades rurais à religião luterana para obter títulos de propriedade privada da terra."
        ],
        "B",
        "- **Etapa 1:** A revolta decorreu da extrema exploração imposta pela administração alemã, que forçava os camponeses a abandonarem suas roças de subsistência para trabalhar nas lavouras compulsórias de algodão de exportação.\n- **Etapa 2:** O movimento ganhou caráter messiânico e interétnico sob a liderança do profeta Kinjikitile, que distribuía a água sagrada ('maji') como proteção mágica contra os disparos das metralhadoras alemãs.\n- **Etapa 3:** A alternativa B sintetiza com rigor histórico as raízes socioeconômicas e o componente místico da revolta; as demais alternativas contêm elementos fantasiosos desprovidos de base factual."
    ),
    # Q48 (C)
    (
        "A filósofa Hannah Arendt aponta que o genocídio dos povos Herero e Nama na Namíbia (1904-1908), perpetrado sob a liderança do general Lothar von Trotha, constitui um elo precursor do Holocausto e do totalitarismo nazista. Essa correlação manifesta-se no fato de que:",
        [
            "As ordens militares de Trotha foram elaboradas diretamente pela chancelaria republicana de Weimar após o término da Primeira Guerra Mundial.",
            "Os guerreiros hereros conseguiram escapar em sua totalidade ao utilizarem trens elétricos blindados em direção ao litoral da África do Sul.",
            "O massacre combinou a emissão de ordens expressas de aniquilação ('Vernichtungsbefehl'), o confinamento de sobreviventes em campos de concentração e a realização de experimentos médicos pseudocientíficos sobre restos mortais e crânios.",
            "O governo imperial alemão realizou um referendo popular democrático no qual a maioria da população da Namíbia votou a favor de sua própria deportação.",
            "A totalidade dos bens materiais dos colonos germânicos foi entregue às famílias nativas como indenização pelos confrontos territoriais."
        ],
        "C",
        "- **Etapa 1:** O confronto na Namíbia alemã culminou na célebre ordem de extermínio de Lothar von Trotha, que determinou que nenhum homem, mulher ou criança herero fosse poupado nas fronteiras da colônia.\n- **Etapa 2:** Os sobreviventes foram jogados no infame campo de concentração de Shark Island (Ilha do Tubarão), submetidos a trabalho escravo, desnutrição forçada e estudos de 'higiene racial' (com crânios enviados a universidades de Berlim), antecipando a técnica burocrática dos campos nazistas.\n- **Etapa 3:** A alternativa C estabelece os nexos materiais e ideológicos destacados por Arendt; as opções A, B, D e E contêm incongruências históricas severas."
    ),
    # Q49 (D)
    (
        "A análise da economia política do Imperialismo formulada pelo economista liberal britânico John A. Hobson (1902) e aprofundada pelo revolucionário Vladimir Lênin (1916) estabelece uma divergência fundamental quanto à superação das agressões coloniais. Enquanto Hobson acreditava que o imperialismo poderia ser contido por meio de reformas democráticas que elevassem os salários internos dos operários na Europa, Lênin sustentava que:",
        [
            "O imperialismo cessaria espontaneamente assim que as potências europeias adotassem o padrão-ouro em todas as suas transações comerciais no Pacífico.",
            "A única forma de conter as invasões coloniais seria convencer a totalidade dos povos africanos a emigrarem em massa para a América do Norte.",
            "O sistema colonial era uma anomalia feudal sem conexão com o desenvolvimento dos bancos ou das grandes indústrias modernas.",
            "O imperialismo era inseparável e estrutural da fase monopolista do capitalismo, tornando impossível erradicar a corrida pelas colônias e as guerras interimperialistas sem a derrubada revolucionária da própria ordem capitalista.",
            "A diplomacia secreta dos ministros das relações exteriores resolveria pacificamente todas as disputas em tribunais internacionais."
        ],
        "D",
        "- **Etapa 1:** Hobson propunha uma solução reformista liberal: se os salários dos operários europeus aumentassem, o mercado consumidor interno cresceria, eliminando o subconsumo e a necessidade desesperada de conquistar colônias.\n- **Etapa 2:** Lênin criticou essa visão como utópica e ingênua: argumentou que a exportação de capitais decorre da lógica férrea dos monopólios e cartéis financeiros, sendo o imperialismo a própria fase superior do capitalismo, superável apenas pela revolução socialista.\n- **Etapa 3:** A alternativa D sintetiza com clareza a antítese entre o reformismo de Hobson e o horizonte revolucionário estrutural de Lênin."
    ),
    # Q50 (E)
    (
        "A imposição do regime de 'trabalho forçado' (corveia colonial) nas colônias africanas e asiáticas durante o auge do Neocolonialismo sustentava-se no argumento ideológico de que:",
        [
            "A população nativa necessitava ser protegida de qualquer esforço físico para dedicar-se exclusivamente à oração e à meditação budista.",
            "Os colonizadores brancos pretendiam substituir integralmente os operários industriais da Europa por cientistas e letrados vindos da África.",
            "A legislação trabalhista aprovada pelo parlamento de Paris concedia aposentadorias precoces aos mineradores de carvão da Indochina.",
            "Os lucros obtidos na construção de ferrovias coloniais pertenciam integralmente aos conselhos comunitários de camponeses nativos.",
            "O homem não branco era naturalmente indolente e preguiçoso, sendo o trabalho obrigatório e disciplinador uma ferramenta indispensável para sua redenção moral e civilizatória."
        ],
        "E",
        "- **Etapa 1:** A propaganda imperialista construiu o estereótipo racista do nativo 'inerentemente ocioso', incapaz de responder voluntariamente a estímulos salariais de mercado.\n- **Etapa 2:** Sob a justificativa cínica de 'ensinar a disciplina do trabalho' e combater a preguiça congênita, as potências legitimaram o trabalho compulsório desumano na construção de ferrovias, minas e lavouras sem remuneração digna.\n- **Etapa 3:** A alternativa E expressa a justificativa moral-pedagógica utilizada para justificar a escravização e servidão nas colônias; as outras opções atribuem privilégios e direitos inexistentes aos povos colonizados."
    ),
    # Q51 (A)
    (
        "A Batalha de Plassey (1757), comandada pelo general Robert Clive a serviço da Companhia Britânica das Índias Orientais, marcou o início da conquista britânica da Índia. O fator determinante para a vitória das forças numericamente inferiores da Companhia sobre o Nababo de Bengala consistiu em:",
        [
            "A articulação de intrigas políticas e corrupção financeira que cooptaram o comandante militar rival Mir Jafar para trair suas próprias tropas no campo de batalha.",
            "O desembarque maciço de tanques de guerra blindados e esquadrões de helicópteros militares vindos da Inglaterra.",
            "A adesão imediata de todos os sábios budistas do Ceilão que amaldiçoaram as armas de fogo dos soldados indianos.",
            "A recusa dos arqueiros bengaleses em utilizar flechas de ferro em respeito às leis religiosas do Corão.",
            "A assinatura de um armistício diplomático supervisionado conjuntamente por diplomatas da corte real de Lisboa."
        ],
        "A",
        "- **Etapa 1:** Em Plassey, as tropas da Companhia (cerca de 3 mil homens) enfrentavam um exército de mais de 50 mil soldados do Nababo Siraj-ud-Daulah.\n- **Etapa 2:** O triunfo britânico foi garantido antes da batalha por meio de conspirações secretas de Clive com Mir Jafar (tio e general do Nababo), que manteve grande parte do exército imóvel em troca da promessa britânica de ser empossado como novo governante fantoche.\n- **Etapa 3:** A alternativa A expressa a diplomacia venal e a tática divisionista da Companhia Britânica; as outras opções contêm tecnologias modernas ou agentes religiosos descabidos."
    ),
    # Q52 (B)
    (
        "O impacto da abertura forçada dos portos chineses e da imposição das 'Esferas de Influência' pelas potências ocidentais provocou o desencadeamento da Rebelião Taiping (1850-1864). Esse colossal levante popular camponês caracterizou-se por:",
        [
            "Uma aliança irrestrita entre a nobreza manchu e os industriais britânicos para queimar todas as reservas de arroz do sul.",
            "Uma insurreição de massas com forte componente religioso sincrético cristão liderada por Hong Xiuquan, que pregava a posse comunitária da terra, a igualdade de gênero e a derrubada da dinastia imperial corrupta.",
            "A exigência de que todos os cidadãos chineses se convertessem ao islamismo sunita para assegurar a proteção de marinheiros otomanos.",
            "A decisão unânime de todos os líderes rebeldes de entregar a cidade imperial de Nanquim à marinha da Espanha.",
            "Um movimento pacifista desarmado que promovia a queima de moedas de prata nas praças públicas para desvalorizar o comércio exterior."
        ],
        "B",
        "- **Etapa 1:** A miséria camponesa provocada pela crise agrária, impostos escorchantes para pagar indenizações de guerra e a humilhação ante os ocidentais geraram terreno fértil para a revolta social na China.\n- **Etapa 2:** A Rebelião Taiping (Reino Celestial da Grande Paz) reuniu dezenas de milhões de camponeses sob a liderança de Hong Xiuquan, propondo medidas revolucionárias (igualdade feminina, fim dos pés atados, propriedade comunal), custando mais de 20 milhões de vidas humanas.\n- **Etapa 3:** A alternativa B resume com precisão as características desse levante camponês; as demais alternativas inventam alianças com a nobreza ou conversões islâmicas inexistentes."
    ),
    # Q53 (C)
    (
        "A análise comparativa entre as táticas de dominação imperialista na África e na Ásia durante o século XIX revela que, no continente asiático, as potências ocidentais frequentemente preferiram o modelo do 'imperialismo informal'. Esse modelo caracterizava-se por:",
        [
            "Garantir a total autonomia militar e jurídica dos reinos asiáticos sem qualquer intervenção em suas alfândegas ou tratados de comércio.",
            "Transferir a administração de todas as ferrovias continentais para cooperativas operárias fundadas nas cidades de Bombaim e Xangai.",
            "Preservar as dinastias e estruturas burocráticas tradicionais locais no trono, ao mesmo tempo em que esvaziavam sua soberania real por meio de tratados extorsivos, controle de portos e extraterritorialidade.",
            "Proibir terminantemente a venda de mercadorias manufaturadas europeias nos mercados urbanos de Cantão e Calcutá.",
            "Promover o isolamento total dos portos asiáticos em relação a qualquer trânsito de embarcações mercantes do Oceano Índico."
        ],
        "C",
        "- **Etapa 1:** Em contraste com a África, onde o retalhamento direto e a administração colonial militar aberta dominaram quase todo o mapa, potências como a Inglaterra na China ou Pérsia adotaram com frequência o imperialismo informal.\n- **Etapa 2:** O império tradicional mantinha sua bandeira e monarca no palácio (poupando custos de ocupação permanente à metrópole), mas sua soberania econômica e jurídica era confiscada por Tratados Desiguais e enclaves alfandegários.\n- **Etapa 3:** A alternativa C define perfeitamente o funcionamento do imperialismo informal; as outras opções sugerem autonomias irreais ou proibições absurdas."
    ),
    # Q54 (D)
    (
        "A invenção do navio a vapor, a difusão da quinina como profilaxia contra a malária e o desenvolvimento da metralhadora Maxim no final do século XIX funcionaram como condições materiais determinantes para o Neocolonialismo porque:",
        [
            "Permitiram aos povos originários africanos e asiáticos destruir a totalidade das esquadras de guerra dos países imperialistas ocidentais.",
            "Tornaram obsoleta a necessidade de matérias-primas tropicais ao permitirem o fabrico sintético de cobre e borracha nas oficinas de Londres.",
            "Foram tecnologias desenvolvidas exclusivamente por cientistas nativos da Etiópia para impedir a penetração estrangeira no continente.",
            "Romperam as barreiras geográficas, imunológicas e militares que haviam barrado a invasão europeia para o interior da África e da Ásia durante séculos.",
            "Levaram ao fechamento de todas as faculdades de medicina e academias militares instaladas no continente europeu."
        ],
        "D",
        "- **Etapa 1:** Até meados do século XIX, a malária dizimava os exploradores europeus (a África era chamada de 'o túmulo do homem branco'), os veleiros não venciam as correntes fluviais e as armas de pederneira não davam ampla vantagem bélica.\n- **Etapa 2:** A quinina protegeu os invasores das febres tropicais, o vapor permitiu subir as calhas dos grandes rios (Congo, Níger, Yangtsé) e a metralhadora Maxim (disparando centenas de tiros por minuto) assegurou a destruição impiedosa de exércitos nativos numericamente superiores.\n- **Etapa 3:** A alternativa D condensa perfeitamente o papel dessa tríade técnica no desmonte das defesas da periferia; as demais apresentam hipóteses antagônicas aos fatos."
    ),
    # Q55 (E)
    (
        "A famosa frase satírica de Hilaire Belloc sobre a expansão imperialista britânica — 'Aconteça o que acontecer, nós temos a metralhadora Maxim, e eles não' — sintetiza com agudeza:",
        [
            "A superioridade espiritual e ética das instituições cristãs do Ocidente perante as filosofias orientais ancestrais.",
            "O desinteresse total dos generais ingleses no aperfeiçoamento de tecnologias bélicas e armas automáticas portáteis.",
            "A crença de que os conflitos coloniais foram decididos unicamente mediante negociações oratórias no parlamento de Westminster.",
            "A certeza de que as populações colonizadas aceitaram pacificamente o domínio estrangeiro sem qualquer resistência armada.",
            "A realidade crua de que a conquista colonial assentou-se primordialmente na esmagadora assimetria de poder bélico industrial, desfazendo mitos de superioridade moral ou civilizatória."
        ],
        "E",
        "- **Etapa 1:** A citação de Belloc desmascara a hipocrisia retórica da 'missão civilizadora' e do 'fardo do homem branco'.\n- **Etapa 2:** O triunfo dos impérios europeus não se deveu a supostas virtudes raciais ou morais superiores, mas à capacidade tecnológica industrial de fabricar armas de fogo automáticas de destruição em massa diante de lanças e arcos nativos.\n- **Etapa 3:** A alternativa E formula com precisão a crítica à violência armamentista como pilar da dominação colonial; as outras alternativas reproduzem visões ideológicas enganosas."
    ),
    # Q56 (A)
    (
        "O conceito de 'Fronteiras Artificiais' na África decorrente da Conferência de Berlim explica de forma estrutural a instabilidade política crônica de muitos Estados africanos contemporâneos. Esse fenômeno decorre de:",
        [
            "Confinar no interior de um mesmo território fronteiriço nacional etnias e povos com rivalidades históricas agudas, ao mesmo tempo em que fracionou comunidades linguística e culturalmente homogêneas entre diferentes Estados soberanos.",
            "Determinar que todas as decisões jurídicas dos governos africanos pós-independência deveriam ser redigidas exclusivamente no idioma dinamarquês.",
            "Extinguir todas as reservas florestais do continente para substituí-las por desertos de areia artificiais construídos por engenheiros franceses.",
            "Obrigar todos os cidadãos africanos a abandonarem suas residências para viverem em navios ancorados no Oceano Atlântico.",
            "Proibir o cultivo de qualquer tipo de alimento nas áreas urbanas construídas ao longo do século XX."
        ],
        "A",
        "- **Etapa 1:** As fronteiras coloniais desenhadas em 1885 obedeceram unicamente aos acordos de partilha entre potências europeias rivais, ignorando solenemente os mapas étnicos, linguísticos e políticos pré-coloniais.\n- **Etapa 2:** Esse traçado arbitrário dividiu etnias irmãs (como os somalis, divididos entre quatro administrações) e aprisionou povos com inimizades ancestrais sob o mesmo teto administrativo, estimulando choques sectários após a descolonização.\n- **Etapa 3:** A alternativa A expressa com precisão a tese historiográfica e sociológica consagrada; as outras alternativas trazem formulações absurdas e inverídicas."
    ),
    # Q57 (B)
    (
        "A política de aculturação e imposição linguística implementada pela França em suas colônias africanas e asiáticas (a chamada política de 'Assimilação') diferenciava-se formalmente do modelo de 'Administração Indireta' (Indirect Rule) britânico porque:",
        [
            "A França concedia cidadania e representação parlamentar imediata a todos os milhões de camponeses nativos sem exigir o abandono de suas religiões.",
            "O modelo francês postulava teoricamente a transformação dos colonizados em cidadãos franceses mediante a adoção integral da língua, cultura e valores da metrópole, enquanto o modelo britânico governava através das chefias e estruturas tradicionais existentes sem pretensão de assimilação cultural maciça.",
            "A Grã-Bretanha obrigava todos os nobres e comerciantes indianos a abandonarem suas famílias para residirem permanentemente nos subúrbios de Londres.",
            "O governo francês recusava-se a construir escolas nas colônias, preferindo que a totalidade das crianças aprendesse unicamente a língua árabe clássica.",
            "Ambos os modelos renunciavam ao uso de forças policiais ou judiciais para conter revoltas operárias nos portos de exportação."
        ],
        "B",
        "- **Etapa 1:** A França adotou oficialmente o ideal iluminista da 'Assimilação' (transformar uma elite nativa selecionada em 'franceses negros' letrados na cultura gaulesa, subordinando-os administrativamente a governadores de Paris).\n- **Etapa 2:** A Grã-Bretanha, pragmática, aplicou a 'Indirect Rule' teorizada por Lord Lugard, mantendo príncipes, emires e chefes tribais locais no poder cotidiano como prepostos e cobradores de impostos da Coroa.\n- **Etapa 3:** A alternativa B distingue com exatidão a matriz de assimilação centralista francesa do governo indireto consuetudinário britânico."
    ),
    # Q58 (C)
    (
        "A humilhação sofrida pela China no 'Século das Humilhações' (1839-1949), iniciado com a Primeira Guerra do Ópio e aprofundado pelos Tratados Desiguais e invasões estrangeiras, desempenha qual papel na memória política contemporânea do país?",
        [
            "Provocou o arrependimento formal do governo de Pequim e o pedido de retorno da administração colonial britânica à ilha de Hong Kong.",
            "Fez com que a sociedade chinesa renunciasse a qualquer ambição de soberania marítima ou desenvolvimento militar no século XXI.",
            "Constitui o pilar central do nacionalismo patriótico chinês atual, servindo de justificativa histórica para a defesa tenaz da soberania territorial, integridade nacional e ascensão como superpotência que não aceita tutelas ocidentais.",
            "Levou à extinção de todas as forças armadas do país para transformá-lo em uma confederação de mosteiros confessionais laicos.",
            "Incentivou a doação perpétua de todas as jazidas de terras raras do interior para o parlamento da Grã-Bretanha."
        ],
        "C",
        "- **Etapa 1:** O 'Século da Humilhação' nacional (iniciado na Guerra do Ópio em 1839 e encerrado na Revolução de 1949 de Mao Tsé-tung) é um dos conceitos mais poderosos e reverberantes da cultura política chinesa.\n- **Etapa 2:** A memória do país mutilado, das invasões estrangeiras e dos Tratados Desiguais é ensinada nas escolas e mobilizada pelo Estado para afirmar que a China nunca mais permitirá ser subjugada por grandes potências estrangeiras.\n- **Etapa 3:** A alternativa C expressa com precisão o impacto na memória coletiva e nas relações internacionais contemporâneas de Pequim."
    ),
    # Q59 (D)
    (
        "Considere o seguinte trecho da análise de Edward Said em 'Cultura e Imperialismo' (1993):\n\n'Nem o imperialismo nem o colonialismo são simples atos de acumulação de terras e pilhagem econômica. Ambos são sustentados e consolidados por impressionantes formações ideológicas que incluem a convicção de que certos povos e terras necessitam de dominação.'\n(SAID, Edward. Cultura e Imperialismo. Adaptado).\n\nA partir da tese do autor, avalie a relação entre produção cultural e dominação colonial no século XIX:",
        [
            "A literatura, a pintura e as ciências humanas da época foram instrumentos neutros e alheios aos projetos coloniais das metrópoles ocidentais.",
            "Os intelectuais europeus posicionaram-se de forma unânime e homogênea contra qualquer forma de presença de navios mercantes em mares asiáticos.",
            "As produções culturais das colônias foram prontamente traduzidas e adotadas como currículo escolar obrigatório em todas as academias militares de Berlim e Paris.",
            "A literatura, o romance realista, a antropologia e a imprensa burguesa do século XIX colaboraram ativamente na construção do 'Outro' exótico e inferior, naturalizando a conquista e transformando o império em valor moral positivo para os cidadãos metropolitanos.",
            "As expedições científicas tinham como finalidade exclusiva o desarmamento militar das capitais europeias para preservar as tradições orais dos povos autóctones."
        ],
        "D",
        "- **Etapa 1:** Edward Said demonstra que o imperialismo operou como um sistema cultural e representacional profundo, e não apenas uma manobra estritamente militar ou contábil de extração de recursos.\n- **Etapa 2:** Romances populares, reportagens de viagens, teorias antropológicas e exposições coloniais difundiam a imagem do nativo como ser infantil, perigoso ou exótico, convencendo a sociedade europeia de que dominá-lo era um bem moral e estético.\n- **Etapa 3:** A alternativa D formula fielmente a tese de Said sobre a cumplicidade entre cultura e imperialismo; as outras alternativas sustentam neutralidades falsas ou oposições unânimes inexistentes."
    ),
    # Q60 (E)
    (
        "Em perspectiva retrospectiva crítica, o Neocolonialismo europeu na África e na Ásia no século XIX pode ser sintetizado como um fenômeno histórico que:",
        [
            "Extinguiu as desigualdades materiais entre as nações do globo ao promover a industrialização espontânea e equilibrada de todos os continentes.",
            "Representou uma etapa harmônica de cooperação internacional pautada na autodeterminação dos povos e na defesa dos direitos humanos universais.",
            "Desmantelou os monopólios bancários e indústrias da Europa em benefício da economia agrária dos povos tradicionais da periferia.",
            "Limitou-se a intercâmbios culturais pacíficos sem qualquer impacto sobre a posse da terra ou as estruturas políticas nativas.",
            "Articulou a voracidade do capitalismo monopolista da Segunda Revolução Industrial a teorias racistas sistemáticas, resultando no desmantelamento violento de sociedades milenares, etnocídios em massa e na consolidação de uma ordem mundial profundamente assimétrica cujos traumas e conflitos persistem na contemporaneidade."
        ],
        "E",
        "- **Etapa 1:** O Neocolonialismo foi impulsionado pelas contradições materiais da Segunda Revolução Industrial (aço, eletricidade, borracha, superacumulação de capitais e cartéis bancários).\n- **Etapa 2:** Sob a máscara moral do Darwinismo Social e da 'missão civilizadora', as metrópoles praticaram violência descomunal (mãos decepadas no Congo, massacre dos hereros, guerras do ópio na China e esmagamento dos cipaios na Índia), desenhando fronteiras artificiais.\n- **Etapa 3:** A alternativa E sintetiza com perfeição a totalidade do processo histórico, seus pilares estruturais e seu legado de assimetrias contemporâneas; as alternativas A, B, C e D apresentam visões ingênuas ou contrárias à realidade documental."
    )
]

def generate_full_markdown():
    lines = []
    lines.append("---")
    lines.append('série: "Ensino Médio"')
    lines.append('disciplina: "História"')
    lines.append('objeto_de_conhecimento: "O Imperialismo no Século XIX: A Necessidade Estrutural das Potências Industriais Europeias por Fontes de Energia, Matérias-Primas e Mercados Consumidores Cativos; A Justificativa Ideológica da \'Missão Civilizadora\' e do Falso Darwinismo Social; A Conferência de Berlim (1884-1885) e o Retalhamento Arbitrário do Continente Africano sem Respeito às Fronteiras Étnicas Históricas; A Tragédia do Congo Belga sob Leopoldo II; A Dominação da Ásia: A Conquista da Índia pela Coroa Britânica (Revolta dos Cipaios) e a Abertura Forçada da China (Guerras do Ópio e Tratados Desiguais)."')
    lines.append('ebook_fonte: "em-his-c29-neocolonialismo-europeu-partilha-africa-submissao-asia.md"')
    lines.append('habilidades: "EM13CHS102, EM13CHS201, EM13CHS204, EM13CHS401, EM13CHS603"')
    lines.append("total_exercicios: 60")
    lines.append("distribuicao:")
    lines.append("  basico: 20")
    lines.append("  intermediario: 20")
    lines.append("  dificil: 20")
    lines.append("---")
    lines.append("")
    lines.append("# Exercícios: O Neocolonialismo Europeu: A Partilha da África e a Submissão da Ásia")
    lines.append("")
    
    letras = ["a", "b", "c", "d", "e"]
    habs = ["EM13CHS102", "EM13CHS201", "EM13CHS204", "EM13CHS401", "EM13CHS603"]
    slug_objeto = "neocolonialismo-europeu-partilha-africa-submissao-asia"
    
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
    lines.append("- ARENDT, Hannah. *As Origens do Totalitarismo: Imperialismo*. São Paulo: Companhia das Letras, 2012.")
    lines.append("- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular: Etapa Ensino Médio*. Brasília: MEC, 2018.")
    lines.append("- CONRAD, Joseph. *O Coração das Trevas*. São Paulo: Companhia das Letras, 2008.")
    lines.append("- HOBSBAWM, Eric J. *A Era dos Impérios: 1875-1914*. Rio de Janeiro: Paz e Terra, 1988.")
    lines.append("- HOCHSCHILD, Adam. *O Fantasma do Rei Leopoldo: Uma História de Cobiça, Terror e Heroísmo na África Colonial*. São Paulo: Companhia das Letras, 1999.")
    lines.append("- KIPLING, Rudyard. *The White Man's Burden: The United States and the Philippine Islands*. In: McClure's Magazine, v. 12, n. 4, 1899.")
    lines.append("- LÊNIN, Vladimir I. *O Imperialismo: Fase Superior do Capitalismo*. São Paulo: Centauro, 2008.")
    lines.append("- SAID, Edward W. *Cultura e Imperialismo*. São Paulo: Companhia das Letras, 1995.")
    lines.append("- WESSELING, Henri L. *Dividir para Dominar: A Partilha da África (1880-1914)*. Rio de Janeiro: Editora UFRJ / Revan, 1998.")

    return "\n".join(lines)

if __name__ == "__main__":
    content = generate_full_markdown()
    draft_path = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\temp_draft_c29.md"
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
        
    final_path = r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra\content\medio\volume-unico\historia\eixo-3-territorio-fronteiras\cap-29-neocolonialismo-europeu-partilha-africa-submissao-asia\ebooks\em-his-c29-neocolonialismo-europeu-partilha-africa-submissao-asia-exercicios.md"
    validator_cmd = ["python", "validador_educamob.py", draft_path, final_path]
    
    print("Executando validador oficial...")
    result = subprocess.run(validator_cmd, capture_output=True, text=True, cwd=r"c:\Users\nepov\Documents\Pessoal\Antigravity\🚀 Educamob - DevOps e Infra")
    print("OUTPUT DO VALIDADOR:\n" + result.stdout)
    if result.stderr:
        print("STDERR:\n" + result.stderr)
        
    if result.returncode == 0:
        print("Sucesso absoluto! Capítulo 29 validado e salvo com Exit Code 0.")
    else:
        print(f"FALHA na validação (Exit Code {result.returncode}). Verifique os erros acima.")
        exit(1)

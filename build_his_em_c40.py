# -*- coding: utf-8 -*-
"""
Gerador de 60 Exercícios - História EM - Capítulo 40
Objeto de Conhecimento: Quilombos e Resistência Anticolonial: De Palmares e Malês às Irmandades e Rebeliões Negras
"""

def build_content():
    header = """---
série: "Ensino Médio"
disciplina: "História"
objeto_de_conhecimento: "A Luta Incessante contra o Cativeiro: Desmistificação do Escravizado Passivo; Formas Cotidianas de Resistência: Sabotagens, Desobediência, Abortos, Suicídios e Fugas Coletivas; Os Quilombos como Territórios de Liberdade Política, Produtiva e Cultural: O Quilombo dos Palmares na Serra da Barriga (Alagoas), A Confederação Palmarina, Ganga Zumba, Dandara e Zumbi dos Palmares; A Destruição pelo Bandeirante Domingos Jorge Velho; As Irmandades Religiosas Negras (Nossa Senhora do Rosário dos Homens Pretos); A Revolta dos Malês (Salvador, 1835): O Levante dos Escravizados e Libertos Muçulmanos Alfabetizados."
ebook_fonte: "em-his-c40-quilombos-resistencia-anticolonial-palmares-males-insurreicoes.md"
habilidades: "EM13CHS102, EM13CHS503, EM13CHS601, EM13CHS602"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
---

# Exercícios: Quilombos e Resistência Anticolonial (Palmares, Malês e Irmandades)

## Nível Básico (Questões 1-20)
"""

    questions = []

    # -------------------------------------------------------------
    # BÁSICO (1 a 20) - gabaritos ciclo A, B, C, D, E
    # -------------------------------------------------------------
    # Q1 -> A
    questions.append({
        "num": 1,
        "habilidade": "EM13CHS102",
        "dificuldade": "basico",
        "objeto": "desmistificacao-escravizado-passivo",
        "enunciado": "A historiografia contemporânea sobre a escravidão no Brasil demoliu o mito do escravizado passivo e submisso ao demonstrar que:",
        "opts": {
            "a": "A escravidão foi permanentemente tensionada, combatida e abalada por uma ampla gama de formas de resistência cotidianas, institucionais e insurrecionais armadas.",
            "b": "Os africanos aceitavam alegremente os castigos corporais por considerarem o cativeiro uma bênção religiosa.",
            "c": "As revoltas escravas só começaram a ocorrer após a assinatura da Lei Áurea em 1888.",
            "d": "Os senhores de engenho aboliram voluntariamente os castigos físicos logo no século XVI.",
            "e": "Nenhum escravizado fugiu das fazendas durante todo o período colonial e imperial brasileiro."
        },
        "gabarito": "a",
        "resolucao": "Desde o primeiro dia do tráfico até a abolição, os escravizados resistiram incansavelmente através de fugas, sabotagens, formação de quilombos, suicídios rituais e levantes armados, desmentindo a tese da aceitação dócil do cativeiro."
    })

    # Q2 -> B
    questions.append({
        "num": 2,
        "habilidade": "EM13CHS601",
        "dificuldade": "basico",
        "objeto": "resistencia-cotidiana-banzo-sabotagem",
        "enunciado": "Entre as estratégias cotidianas e silenciosas de resistência praticadas por homens e mulheres escravizados nas fazendas e senzalas, destacava-se:",
        "opts": {
            "a": "O envio de cartas anônimas impressas em tipografias mecanizadas para o rei de Portugal.",
            "b": "O banzo (inanição profunda como recusa da servidão), a quebra de ferramentas de trabalho e a lentidão calculada no ritmo de produção.",
            "c": "A compra compulsória de ações na bolsa de valores de Londres com salários semanais.",
            "d": "A exigência sindical de pagamento de férias remuneradas e descanso semanal aos domingos.",
            "e": "O abandono do cultivo da mandioca para importação de trigo sarraceno das colônias norte-americanas."
        },
        "gabarito": "b",
        "resolucao": "A resistência diária manifestava-se no corpo e no trabalho: o banzo (profunda tristeza que levava à morte voluntária), a quebra de enxadas e moendas, os abortos provocados e a lentidão proposital desestabilizavam a lucratividade senhorial."
    })

    # Q3 -> C
    questions.append({
        "num": 3,
        "habilidade": "EM13CHS102",
        "dificuldade": "basico",
        "objeto": "conceito-de-quilombo-mocambo",
        "enunciado": "Os quilombos (ou mocambos), comunidades autônomas formadas na mata por africanos foragidos do cativeiro, caracterizavam-se por:",
        "opts": {
            "a": "Serem acampamentos provisórios e miseráveis que viviam exclusivamente de esmolas de viajantes.",
            "b": "Subordinarem-se religiosamente e militarmente às ordens diretas de governadores coloniais portugueses.",
            "c": "Estruturas socioeconômicas estáveis e organizadas, com agricultura policultora diversificada, forjas de ferro e comércio secreto com povoados vizinhos.",
            "d": "Campos de concentração criados pelas autoridades imperiais para castigar escravizados rebeldes.",
            "e": "Favelas urbanas industriais que dependiam da energia elétrica de usinas públicas."
        },
        "gabarito": "c",
        "resolucao": "Quilombos eram espaços soberanos de liberdade e fartura alimentar: plantavam milho, feijão e mandioca, criavam animais, fundiam ferro para ferramentas e comerciavam excedentes com sitiantes e mascates vizinhos."
    })

    # Q4 -> D
    questions.append({
        "num": 4,
        "habilidade": "EM13CHS102",
        "dificuldade": "basico",
        "objeto": "quilombo-dos-palmares-localizacao-duracao",
        "enunciado": "O Quilombo dos Palmares, a mais longeva e célebre república de homens livres das Américas, localizava-se na Serra da Barriga (atual estado de Alagoas) e notabilizou-se por:",
        "opts": {
            "a": "Durar apenas duas semanas antes de ser abandonado pacificamente por seus moradores.",
            "b": "Ser fundado por monges católicos beneditinos que fugiram de invasões francesas no Rio de Janeiro.",
            "c": "Proibir terminantemente a entrada de qualquer pessoa que não falasse o idioma holandês.",
            "d": "Resistir por quase um século (cerca de 1597 a 1694) a sucessivas investidas militares de tropas portuguesas e holandesas, abrigando mais de vinte mil habitantes.",
            "e": "Exportar toda a sua produção de cana-de-açúcar para a corte britânica em frotas de caravelas."
        },
        "gabarito": "d",
        "resolucao": "Palmares resistiu durante quase cem anos no século XVII na Serra da Barriga, congregando mais de vinte mil pessoas em uma confederação de mocambos que desafiou os exércitos imperiais de Portugal e da Holanda."
    })

    # Q5 -> E
    questions.append({
        "num": 5,
        "habilidade": "EM13CHS503",
        "dificuldade": "basico",
        "objeto": "ganga-zumba-acordo-cucau",
        "enunciado": "Na década de 1670, o líder palmarino Ganga Zumba negociou um acordo de paz com o governador colonial de Pernambuco. Esse tratado previa:",
        "opts": {
            "a": "A escravização imediata de todos os moradores de Palmares nas minas de ouro de Minas Gerais.",
            "b": "A coroação de Ganga Zumba como imperador soberano de todo o território brasileiro.",
            "c": "A doação de caravelas de guerra para que os palmarinos retornassem às praias de Angola.",
            "d": "A expulsão de todos os colonizadores brancos das capitanias do Nordeste brasileiro.",
            "e": "A liberdade apenas para os palmarinos nascidos no quilombo e transferência para o Vale do Cucaú, exigindo a devolução de novos escravizados fugidos."
        },
        "gabarito": "e",
        "resolucao": "O acordo de Cucaú aceito por Ganga Zumba concedia liberdade apenas aos nascidos em Palmares e os transferia para uma área sob controle militar português, obrigando o quilombo a entregar novos fugitivos, o que causou indignação entre os jovens líderes."
    })

    # Q6 -> A
    questions.append({
        "num": 6,
        "habilidade": "EM13CHS503",
        "dificuldade": "basico",
        "objeto": "ruptura-zumbi-dandara-ganga-zumba",
        "enunciado": "A liderança jovem de Palmares, encabeçada por Zumbi e pela guerreira Dandara, rompeu com Ganga Zumba em 1678 porque:",
        "opts": {
            "a": "Considerava inaceitável a devolução de qualquer escravizado fugido e recusava submeter o povo palmarino à tutela territorial da Coroa portuguesa.",
            "b": "Pretendia assinar um pacto militar de submissão voluntária às tropas da rainha da Inglaterra.",
            "c": "Exigia que todos os moradores de Palmares se convertessem obrigatoriamente à fé calvinista holandesa.",
            "d": "Desejava abandonar a Serra da Barriga para fundar fazendas monocultoras de café no Vale do Paraíba.",
            "e": "Propunha a entrega voluntária de todas as forjas de ferro em troca de espelhos de vidro."
        },
        "gabarito": "a",
        "resolucao": "Zumbi e Dandara rejeitaram o acordo de Cucaú por entenderem que devolver escravizados fugitivos violava o princípio sagrado da solidariedade e da liberdade irrestrita que sustentava Palmares."
    })

    # Q7 -> B
    questions.append({
        "num": 7,
        "habilidade": "EM13CHS503",
        "dificuldade": "basico",
        "objeto": "dandara-dos-palmares-lideranca",
        "enunciado": "A figura de Dandara dos Palmares destaca-se na história da resistência anticolonial brasileira como:",
        "opts": {
            "a": "Uma freira carmelita que atuou como espiã secreta do governador colonial de Pernambuco.",
            "b": "Uma estrategista militar e líder política de Palmares que participou ativamente dos combates e preferiu a morte ao retorno ao cativeiro.",
            "c": "Uma comerciante portuguesa de tecidos que abastecia secretamente as tropas de Domingos Jorge Velho.",
            "d": "Uma princesa holandesa que financiou a construção de moinhos de vento na Serra da Barriga.",
            "e": "Uma escritora que redigiu poemas abolicionistas em latim para jornais da corte de Lisboa."
        },
        "gabarito": "b",
        "resolucao": "Dandara foi companheira de luta de Zumbi, comandante guerreira e líder política; no cerco final de 1694, lançou-se de um penhasco na Serra da Barriga para não ser capturada viva e escravizada."
    })

    # Q8 -> C
    questions.append({
        "num": 8,
        "habilidade": "EM13CHS102",
        "dificuldade": "basico",
        "objeto": "destruicao-palmares-domingos-jorge-velho",
        "enunciado": "A destruição definitiva da Cerca Real dos Macacos, capital do Quilombo dos Palmares, em 1694, foi executada por tropas mercenárias comandadas pelo bandeirante paulista:",
        "opts": {
            "a": "Borba Gato, acompanhado de caravelas navais francesas.",
            "b": "Raposo Tavares, que usava flechas envenenadas trazidas do Paraguai.",
            "c": "Domingos Jorge Velho, contratado pelas autoridades coloniais e munido de canhões de artilharia pesada.",
            "d": "Fernão Dias Pais, célebre pela busca de esmeraldas nas matas de Minas Gerais.",
            "e": "Bartolomeu Bueno da Silva, conhecido pelo apelido de Anhanguera."
        },
        "gabarito": "c",
        "resolucao": "O governo de Pernambuco contratou o bandeirante Domingos Jorge Velho e seus terços de infantaria mercenária com armamento de artilharia pesada para sitiar e destruir a fortificação central de Palmares em 1694."
    })

    # Q9 -> D
    questions.append({
        "num": 9,
        "habilidade": "EM13CHS601",
        "dificuldade": "basico",
        "objeto": "morte-de-zumbi-20-novembro",
        "enunciado": "Em 20 de novembro de 1695, após sobreviver ao massacre de Palmares na clandestinidade, Zumbi foi emboscado e morto. A cabeça de Zumbi foi decepada e exposta em praça pública no Recife com a intenção de:",
        "opts": {
            "a": "Homenagear sua bravura concedendo-lhe honras militares do império português.",
            "b": "Entregar seu corpo para estudos anatômicos em faculdades de medicina de Lisboa.",
            "c": "Atender a um pedido de seus familiares para a realização de cultos fúnebres tradicionais.",
            "d": "Aterrorizar a população escravizada e desmentir a crença popular de que Zumbi era um guerreiro imortal protegido pelos ancestrais.",
            "e": "Celebrar a assinatura de um novo tratado de paz perpétua entre colonos e quilombolas."
        },
        "gabarito": "d",
        "resolucao": "A exposição da cabeça de Zumbi no Recife foi uma encenação pública de terror colonial para desmentir o mito popular de sua imortalidade e intimidar qualquer nova tentativa de insurreição negra."
    })

    # Q10 -> E
    questions.append({
        "num": 10,
        "habilidade": "EM13CHS601",
        "dificuldade": "basico",
        "objeto": "dia-da-consciencia-negra-20-novembro",
        "enunciado": "A escolha do dia 20 de novembro como o Dia Nacional da Consciência Negra e de Zumbi dos Palmares representa, perante a história brasileira:",
        "opts": {
            "a": "A comemoração da generosidade da Princesa Isabel ao assinar a Lei Áurea em 1888.",
            "b": "Uma homenagem aos soldados portugueses que lutaram na expulsão das tropas holandesas.",
            "c": "A celebração da fundação da primeira fábrica de tecidos industriais da cidade de São Paulo.",
            "d": "A recordação da chegada das primeiras caravelas de Pedro Álvares Cabral a Porto Seguro.",
            "e": "A afirmação do protagonismo negro na conquista de sua própria liberdade, elegendo a memória combativa de Zumbi em oposição à data tutelar e branca do 13 de maio."
        },
        "gabarito": "e",
        "resolucao": "Instituído pelo Movimento Negro e tornado feriado nacional, o 20 de novembro resgata a luta ativa, autônoma e corajosa de Zumbi e dos quilombolas, recusando a celebração paternalista do 13 de maio."
    })

    # Q11 -> A
    questions.append({
        "num": 11,
        "habilidade": "EM13CHS102",
        "dificuldade": "basico",
        "objeto": "irmandades-negras-mutualismo-alforria",
        "enunciado": "As Irmandades Religiosas Negras (como a de Nossa Senhora do Rosário dos Homens Pretos e de São Benedito) desempenhavam importante função de resistência social e econômica porque:",
        "opts": {
            "a": "Arrecadavam contribuições financeiras regulares em caixas de socorro mútuo para custear alforrias de irmãos escravizados e garantir sepultamentos dignos com cânticos sagrados.",
            "b": "Financiavam a construção de canhões de ferro para o exército absolutista português.",
            "c": "Exigiam que os escravizados entregassem todo o seu ouro aos senhores de engenho brancos.",
            "d": "Proibiam terminantemente que mulheres negras participassem de cortejos e orações.",
            "e": "Funcionavam como tribunais civis encarregados de aplicar sentenças de castigo físico na praça."
        },
        "gabarito": "a",
        "resolucao": "As irmandades de homens pretos eram sociedades de auxílio mútuo fundamentais: juntavam fundos coletivos para comprar a liberdade (alforria) de cativos, amparar viúvas e evitar que negros fossem sepultados em valas comuns sem ritos funerários."
    })

    # Q12 -> B
    questions.append({
        "num": 12,
        "habilidade": "EM13CHS601",
        "dificuldade": "basico",
        "objeto": "revolta-dos-males-data-local-1835",
        "enunciado": "A Revolta dos Malês, ocorrida no amanhecer do dia 25 de janeiro de 1835, eclodiu nas ruas da cidade de:",
        "opts": {
            "a": "Rio de Janeiro, ao redor do palácio imperial da Quinta da Boa Vista.",
            "b": "Salvador, capital da província da Bahia, durante o período regencial do Império do Brasil.",
            "c": "Ouro Preto, nas galerias de extração de ouro de aluvião de Minas Gerais.",
            "d": "Recife, durante as comemorações da expulsão das tropas holandesas.",
            "e": "Porto Alegre, nos quartéis de cavalaria farroupilha dos pampas gaúchos."
        },
        "gabarito": "b",
        "resolucao": "O Levante dos Malês explodiu na madrugada de 25 de janeiro de 1835 em Salvador, protagonizado por escravizados e libertos muçulmanos urbanos (hauçás e nagôs)."
    })

    # Q13 -> C
    questions.append({
        "num": 13,
        "habilidade": "EM13CHS102",
        "dificuldade": "basico",
        "objeto": "males-africanos-islamizados-alfabetizacao",
        "enunciado": "O termo 'malê' era utilizado na Bahia do século XIX para designar os africanos escravizados e libertos de confissão religiosa islâmica, que se caracterizavam por:",
        "opts": {
            "a": "Serem agricultores de café que desconheciam qualquer tipo de prática religiosa formal.",
            "b": "Usarem vestimentas militares espanholas e obedecerem a bispos católicos de Roma.",
            "c": "Saberem ler e escrever fluentemente em árabe clássico, utilizando textos sagrados do Alcorão em orações e correspondências clandestinas.",
            "d": "Defenderem a manutenção perpétua da monarquia portuguesa e do tráfico negreiro.",
            "e": "Comandarem frotas navais mercantes no litoral do oceano Pacífico."
        },
        "gabarito": "c",
        "resolucao": "Os malês (do iorubá imale, muçulmano) pertenciam principalmente às etnias nagô e hauçá; muitos eram alfabetizados em árabe, reuniam-se para orações e dominavam a escrita, contrastando com a elite senhorial baiana."
    })

    # Q14 -> D
    questions.append({
        "num": 14,
        "habilidade": "EM13CHS601",
        "dificuldade": "basico",
        "objeto": "amuletos-patuas-revolta-males",
        "enunciado": "Durante os combates da Revolta dos Malês em 1835, os guerreiros insurgentes vestiam túnicas brancas e portavam no pescoço e nos bolsos *patuás*, que eram:",
        "opts": {
            "a": "Cartas de crédito emitidas pelo Banco do Brasil com juros parcelados.",
            "b": "Crucifixos de madeira doados por padres jesuítas de conventos locais.",
            "c": "Moedas de prata cunhadas com os rostos de imperadores de Roma.",
            "d": "Amuletos de couro protetores contendo folhas dobradas com versículos e suratas do Alcorão escritas em árabe.",
            "e": "Passaportes diplomáticos emitidos pelo governo monárquico britânico."
        },
        "gabarito": "d",
        "resolucao": "Os combatentes malês utilizavam bolsas de couro (patuás) com versículos corânicos de proteção espiritual (como o Ayat al-Kursi) escritos por seus mestres religiosos (alufás)."
    })

    # Q15 -> E
    questions.append({
        "num": 15,
        "habilidade": "EM13CHS104",
        "dificuldade": "basico",
        "objeto": "objetivos-da-revolta-dos-males",
        "enunciado": "O plano insurrecional dos rebeldes malês em 1835 em Salvador tinha como principais objetivos:",
        "opts": {
            "a": "Apoiar a posse de um novo governador militar nomeado pelo imperador de Portugal.",
            "b": "Destruir todos os navios ingleses para impedir a importação de sabão e tecidos de linho.",
            "c": "Doar todas as fazendas de cana-de-açúcar aos padres da Igreja Católica de Salvador.",
            "d": "Exigir a redução de impostos alfandegários sobre a compra de cavalos de corrida.",
            "e": "Derrubar a ordem senhorial escravista, eliminar os senhores brancos e constituir um governo liderado por africanos livres."
        },
        "gabarito": "e",
        "resolucao": "Os malês planejavam uma insurreição urbana radical: tomar quartéis e fortalezas, aniquilar os senhores opressores e fundar um governo autônomo chefiado por africanos islâmicos."
    })

    # Q16 -> A
    questions.append({
        "num": 16,
        "habilidade": "EM13CHS602",
        "dificuldade": "basico",
        "objeto": "repressao-aos-males-1835",
        "enunciado": "Após a derrota militar da Revolta dos Malês no quartel de Água de Meninos, a repressão desencadeada pelas autoridades provinciais baianas caracterizou-se por:",
        "opts": {
            "a": "Julgamentos sumários, fuzilamento público de líderes, condenação de centenas de cativos a penas brutais de açoite e deportação em massa de africanos libertos para a África.",
            "b": "Concessão imediata de títulos de nobreza imperial a todos os combatentes que empunhavam adagas.",
            "c": "Assinatura de um tratado de paz oficial com doação de terras no recôncavo baiano aos insurgentes.",
            "d": "Proibição da presença de forças policiais militares no centro histórico de Salvador.",
            "e": "Anistia ampla e irrestrita concedida pelo imperador D. Pedro II a todos os rebeldes capturados."
        },
        "gabarito": "a",
        "resolucao": "A repressão foi impiedosa: fuzilamento das lideranças, chicoteamentos públicos de até mil chibatadas, trabalhos forçados nas galés e deportação sumária de centenas de libertos para portos do Golfo da Guiné."
    })

    # Q17 -> B
    questions.append({
        "num": 17,
        "habilidade": "EM13CHS602",
        "dificuldade": "basico",
        "objeto": "haitianismo-pavor-elites-senhoriais",
        "enunciado": "A Revolta dos Malês (1835) intensificou nas elites proprietárias e nos governantes do Império brasileiro o pânico conhecido como 'haitianismo', que correspondia:",
        "opts": {
            "a": "Ao receio de que navios mercantes do Haiti monopolizassem o comércio de café no porto de Santos.",
            "b": "Ao pavor obsessivo de que a imensa população negra escravizada se rebelasse em armas como na Revolução do Haiti de 1804, destruindo a elite branca e a ordem escravista.",
            "c": "À recusa da população brasileira em consumir açúcar mascavo importado das ilhas do Caribe.",
            "d": "Ao temor de que terremotos submarinos caribenhos provocassem ondas gigantescas no litoral da Bahia.",
            "e": "À proibição do desembarque de médicos haitianos em hospitais da capital do Rio de Janeiro."
        },
        "gabarito": "b",
        "resolucao": "O haitianismo era o pânico constante dos senhores brancos de que o Brasil sofresse uma revolução sangrenta liderada por escravizados negros como a vitoriosa Revolução do Haiti (1804)."
    })

    # Q18 -> C
    questions.append({
        "num": 18,
        "habilidade": "EM13CHS102",
        "dificuldade": "basico",
        "objeto": "arqueologia-serra-da-barriga-palmares",
        "enunciado": "As escavações arqueológicas realizadas no platô da Serra da Barriga (Alagoas) revelaram forjas de ferro, cerâmicas com padrões mistos banto-indígenas e restos de grãos cultivados. Essas descobertas materiais comprovam que Palmares:",
        "opts": {
            "a": "Dependia exclusivamente de saques e doações de fazendas vizinhas para alimentar seus habitantes.",
            "b": "Era um assentamento militar provisório ocupado apenas durante os meses de inverno chuvoso.",
            "c": "Possuía uma economia produtiva agroartesanal e metalúrgica sofisticada, autossuficiente e em equilíbrio com a floresta.",
            "d": "Foi construído por engenheiros militares enviados pelo rei Carlos V da Espanha.",
            "e": "Não possuía nenhum tipo de ferramenta de metal e utilizava apenas machados de pedra bruta."
        },
        "gabarito": "c",
        "resolucao": "A arqueologia de Palmares comprovou que o quilombo não era um bando famélico de saqueadores, mas uma sociedade com forjas de ferro, oficinas cerâmicas e agricultura diversificada de alta sustentabilidade."
    })

    # Q19 -> D
    questions.append({
        "num": 19,
        "habilidade": "EM13CHS601",
        "dificuldade": "basico",
        "objeto": "artigo-68-adct-constituicao-1988",
        "enunciado": "O Artigo 68 do Ato das Disposições Constitucionais Transitórias (ADCT) da Constituição Federal de 1988 representou uma conquista histórica para os descendentes de quilombolas ao estabelecer:",
        "opts": {
            "a": "A proibição da permanência de famílias negras em áreas rurais do território nacional.",
            "b": "O confisco estatal compulsório de todas as terras ocupadas por comunidades tradicionais.",
            "c": "A transferência obrigatória de todos os remanescentes de quilombos para centros urbanos de capitais.",
            "d": "O reconhecimento da propriedade definitiva das terras tradicionalmente ocupadas pelos remanescentes das comunidades dos quilombos, devendo o Estado emitir os respectivos títulos.",
            "e": "A obrigatoriedade de pagamento de aluguéis anuais pelas famílias quilombolas a antigos senhores de fazendas."
        },
        "gabarito": "d",
        "resolucao": "O artigo 68 do ADCT constitucionalizou o direito fundamental das comunidades remanescentes de quilombos à titulação coletiva e inalienável de suas terras ancestrais, marco de justiça agrária e reparação histórica."
    })

    # Q20 -> E
    questions.append({
        "num": 20,
        "habilidade": "EM13CHS102",
        "dificuldade": "basico",
        "objeto": "quilombos-como-espacos-interetnicos",
        "enunciado": "A composição populacional de grandes quilombos brasileiros revela que, além da grande maioria de africanos escravizados foragidos, essas comunidades abrigavam:",
        "opts": {
            "a": "Apenas generais reformados do exército monárquico da corte imperial de Lisboa.",
            "b": "Nobres franceses que fugiam das guilhotinas da Revolução Francesa de 1789.",
            "c": "Comerciantes holandeses de diamantes autorizados pela rainha Vitória da Inglaterra.",
            "d": "Piratas vikings que viajavam pelo oceano Atlântico em barcos a remo de madeira.",
            "e": "Indígenas desaldeados, mestiços foragidos da justiça, soldados desertores e brancos pobres marginalizados pela ordem colonial."
        },
        "gabarito": "e",
        "resolucao": "Os quilombos configuravam espaços de acolhimento solidário e convivência interétnica entre todos os setores escorraçados e perseguidos pela violenta e excludente sociedade senhorial colonial."
    })

    # -------------------------------------------------------------
    # INTERMEDIÁRIO (21 a 40) - gabaritos ciclo A, B, C, D, E
    # -------------------------------------------------------------
    # Q21 -> A
    questions.append({
        "num": 21,
        "habilidade": "EM13CHS503",
        "dificuldade": "intermediario",
        "objeto": "palmares-confederacao-mocambos-estrutura",
        "enunciado": "A organização territorial de Palmares estruturava-se como uma confederação de mocambos dispersos por mais de duzentos quilômetros ao longo da Serra da Barriga. Essa conformação espacial polinucleada tinha como vantagem estratégica:",
        "opts": {
            "a": "Dificultar a destruição completa do quilombo em um único ataque militar, permitindo que a queda de um mocambo não impedisse a resistência dos demais núcleos confederados.",
            "b": "Permitir a cobrança de pedágios alfandegários em dinheiro de tropas de soldados portugueses que cruzavam as montanhas.",
            "c": "Atender a ordens expressas de bispos da Igreja Católica que exigiam a separação de famílias por etnias linguísticas.",
            "d": "Facilitar o trabalho de capitães do mato que podiam prender todos os moradores em uma única operação noturna.",
            "e": "Garantir o isolamento das aldeias para impedir o casamento e o intercâmbio de sementes entre os quilombolas."
        },
        "gabarito": "a",
        "resolucao": "A estrutura confederativa de Palmares (com núcleos fortificados como Macacos, Subupira e Dambrabanga) garantia resiliência defensiva: se uma expedição colonial queimasse uma aldeia, os moradores refugiavam-se nos outros mocambos e continuavam a luta."
    })

    # Q22 -> B
    questions.append({
        "num": 22,
        "habilidade": "EM13CHS102",
        "dificuldade": "intermediario",
        "objeto": "policultura-quilombola-vs-monocultura-canavieira",
        "enunciado": "Ao comparar o modelo produtivo dos quilombos com a economia das grandes fazendas canavieiras coloniais, historiadores econômicos constatam um nítido contraste caracterizado pelo fato de que:",
        "opts": {
            "a": "Os engenhos brancos priorizavam a alimentação diversificada de seus trabalhadores, enquanto os quilombos plantavam apenas fumo para exportação.",
            "b": "Os quilombos praticavam a policultura sustentável de alimentos (milho, mandioca, feijão, cana, frutas) e criação de animais, enquanto os engenhos concentravam-se na monocultura predatória de exportação que provocava escassez crônica de comida nas vilas coloniais.",
            "c": "Ambos os sistemas dependiam de importações maciças de batata e trigo comprados na Argentina.",
            "d": "Os quilombolas desconheciam a agricultura e dependiam unicamente de raízes venenosas cruas colhidas na serra.",
            "e": "Os engenhos de açúcar operavam com trabalho assalariado voluntário e distribuição comunitária dos lucros."
        },
        "gabarito": "b",
        "resolucao": "A monocultura canavieira colonial voltada ao mercado externo gerava penúria alimentar crônica no litoral. Em oposição, os quilombos organizavam uma rica policultura agroecológica que garantia fartura de subsistência e excedentes para troca."
    })

    # Q23 -> C
    questions.append({
        "num": 23,
        "habilidade": "EM13CHS503",
        "dificuldade": "intermediario",
        "objeto": "divergencia-politica-ganga-zumba-zumbi",
        "enunciado": "A historiografia recente (como os estudos de Décio Freitas e Flávio dos Santos Gomes) desfaz visões maniqueístas sobre o cisma entre Ganga Zumba e Zumbi em Palmares, explicando que o conflito representou:",
        "opts": {
            "a": "Uma disputa pessoal pelo controle de minas de ouro inexistentes na capitania de Pernambuco.",
            "b": "Um conflito teológico entre defensores da Igreja Católica de Roma e adeptos do protestantismo holandês.",
            "c": "O embate entre duas concepções políticas legítimas sobre o destino do quilombo: uma diplomática pragmática (Ganga Zumba) que buscava assegurar legalmente a terra e a liberdade já conquistadas, e outra intransigente e solidária (Zumbi) que recusava a tutela colonial e a entrega de novos fugitivos.",
            "d": "A tentativa de Zumbi de entregar Palmares aos holandeses em troca de navios de guerra para navegar no oceano Índico.",
            "e": "A recusa de Ganga Zumba em permitir a realização de casamentos entre negros e indígenas na Serra da Barriga."
        },
        "gabarito": "c",
        "resolucao": "A divergência em Palmares não foi traição vulgar, mas um dilema político dramático: Ganga Zumba buscou uma saída diplomática formal com a Coroa, enquanto Zumbi e Dandara sustentavam que a liberdade de Palmares era inegociável e não podia ser comprada com a entrega de novos escravizados."
    })

    # Q24 -> D
    questions.append({
        "num": 24,
        "habilidade": "EM13CHS601",
        "dificuldade": "intermediario",
        "objeto": "irmandades-leigas-rosario-congo",
        "enunciado": "Nas cidades coloniais de Minas Gerais e do Nordeste, as festas de coroação do Rei e da Rainha do Congo promovidas pelas Irmandades de Nossa Senhora do Rosário dos Homens Pretos constituíam:",
        "opts": {
            "a": "Ensaios militares secretos para tomada armada de todos os palácios episcopais da Igreja Católica.",
            "b": "Uma imposição judicial das autoridades metropolitanas de Lisboa para humilhar publicamente a nobreza negra.",
            "c": "Uma representação teatral sem qualquer conexão com a história ou a espiritualidade africana.",
            "d": "Uma celebração pública de afirmação da soberania ancestral africana, na qual os negros ocupavam as ruas com cortejos régios, danças e tambores sob a proteção legal do calendário católico.",
            "e": "Um protocolo comercial fechado para celebração de contratos de compra e venda de gado bovino."
        },
        "gabarito": "d",
        "resolucao": "A coroação dos Reis de Congo pelas irmandades subvertia a hierarquia colonial: no dia da festa, homens e mulheres escravizados ou forros vestiam trajes de reis e rainhas, ocupavam o centro da cidade e reverenciavam a dignidade de suas linhagens africanas ancestrais."
    })

    # Q25 -> E
    questions.append({
        "num": 25,
        "habilidade": "EM13CHS102",
        "dificuldade": "intermediario",
        "objeto": "escravos-de-ganho-salvador-males",
        "enunciado": "A eclosão da Revolta dos Malês em Salvador em 1835 foi favorecida pela existência dos chamados 'escravos de ganho'. Essa modalidade de trabalho urbano caracterizava-se por:",
        "opts": {
            "a": "Trabalhadores rurais que viviam confinados dia e noite em senzalas fechadas com trancas de ferro.",
            "b": "Indígenas domesticados que trabalhavam como remadores em canoas da marinha real.",
            "c": "Soldados regulares do exército imperial brasileiro que recebiam salários pagos em moedas de ouro.",
            "d": "Funcionários públicos municipais encarregados da cobrança de impostos sobre feiras livres.",
            "e": "Cativos urbanos (carregadores, artesãos, vendedores de rua) que circulavam pela cidade prestando serviços, o que facilitava a comunicação, a troca de mensagens e a articulação conspiratória entre diferentes etnias."
        },
        "gabarito": "e",
        "resolucao": "Os escravizados de ganho circulavam diariamente pelas ruas do porto, praças e sobrados, entregando uma cota diária ao senhor e acumulando parte do pecúlio, o que lhes conferia mobilidade e redes de contato fundamentais para planejar a insurreição malê."
    })

    # Q26 -> A
    questions.append({
        "num": 26,
        "habilidade": "EM13CHS602",
        "dificuldade": "intermediario",
        "objeto": "alufas-mestres-religiosos-males",
        "enunciado": "A liderança da Revolta dos Malês esteve a cargo dos *alufás* (como Manoel Calafate, Pacífico Licutan e Dandará). O papel desses líderes destacou-se pela:",
        "opts": {
            "a": "Autoridade moral, religiosa e intelectual, conduzindo sessões de oração, ensinando a leitura e escrita do árabe e articulando estrategicamente os diferentes grupos étnicos urbanos.",
            "b": "Atuação como espiões contratados pelo governo britânico para forçar a abolição da escravidão na Bahia.",
            "c": "Exigência de que todos os combatentes negros abandonassem suas crenças islâmicas e fossem batizados na igreja da Sé.",
            "d": "Decisão de negociar a entrega dos revoltosos em troca de cargos na guarda municipal de Salvador.",
            "e": "Distribuição de armas de fogo automáticas contrabandeadas da Guerra Civil norte-americana."
        },
        "gabarito": "a",
        "resolucao": "Os alufás eram mestres de prestígio espiritual e político: realizavam círculos de leitura corânica, copiavam orações e planejavam a ação tática de tomada dos pontos estratégicos de Salvador."
    })

    # Q27 -> B
    questions.append({
        "num": 27,
        "habilidade": "EM13CHS602",
        "dificuldade": "intermediario",
        "objeto": "traicao-denuncia-revolta-males",
        "enunciado": "Apesar do planejamento rigoroso dos insurgentes malês, a revolta de 1835 teve seu desenrolar alterado na véspera da data marcada em razão de:",
        "opts": {
            "a": "Um terremoto no litoral de Salvador que destruiu todas as pontes e praças da cidade baixa.",
            "b": "Uma denúncia feita por uma escravizada liberta que revelou os planos conspiratórios a autoridades policiais, antecipando o confronto e surpreendendo os rebeldes.",
            "c": "A desistência unânime de todos os combatentes que decidiram fundar um quilombo na ilha de Itaparica.",
            "d": "A intervenção militar de esquadras de guerra vindas do Sultanato do Marrocos no porto de Salvador.",
            "e": "A entrega voluntária das armas pelos alufás em troca de salvo-conduto diplomático para a Europa."
        },
        "gabarito": "b",
        "resolucao": "A revolta estava marcada para a manhã de 25 de janeiro, mas uma delação na noite anterior alertou a polícia, que invadiu o sobrado onde os líderes se reuniam, forçando os rebeldes a deflagrar o levante prematuramente na escuridão da madrugada."
    })

    # Q28 -> C
    questions.append({
        "num": 28,
        "habilidade": "EM13CHS602",
        "dificuldade": "intermediario",
        "objeto": "haitianismo-e-leis-repressivas-pos-1835",
        "enunciado": "Após o sufocamento da Revolta dos Malês em 1835, a Assembleia Provincial da Bahia e o governo imperial aprovaram legislações draconianas destinadas a conter o 'haitianismo', entre as quais se incluíam:",
        "opts": {
            "a": "A concessão de cidadania eleitoral plena e distribuição de terras a todos os negros alforriados.",
            "b": "O fechamento de todos os portos brasileiros para embarcações procedentes de reinos europeus.",
            "c": "A imposição de toques de recolher noturnos para pessoas negras, vigilância severa sobre africanos libertos, taxas especiais para desestimular sua permanência e proibição do ensino do árabe.",
            "d": "A libertação imediata de todos os escravizados que trabalhavam no serviço doméstico de Salvador.",
            "e": "A obrigatoriedade de que todos os cidadãos brancos prestassem juramento de lealdade a governantes muçulmanos."
        },
        "gabarito": "c",
        "resolucao": "O pânico do haitianismo levou a medidas persecutórias duríssimas: africanos libertos foram expulsos do país, proibiu-se o uso de túnicas e papéis em árabe, impôs-se toque de recolher e multas abusivas para isolar e intimidar a comunidade negra."
    })

    # Q29 -> D
    questions.append({
        "num": 29,
        "habilidade": "EM13CHS102",
        "dificuldade": "intermediario",
        "objeto": "quilombo-do-cosme-balaiada-maranhao",
        "enunciado": "No Maranhão, durante o movimento popular da Balaiada (1838–1841), a resistência negra manifestou-se de forma contundente através da liderança de Cosme Bento das Chagas (o 'Tutor da Liberdade'), que:",
        "opts": {
            "a": "Comandava as tropas legalistas do exército de Luís Alves de Lima e Silva (Duque de Caxias).",
            "b": "Defendia a manutenção perpétua da escravidão nas fazendas de algodão do interior maranhense.",
            "c": "Atuava como cônsul diplomático da corte britânica no porto da cidade de São Luís.",
            "d": "Liderou mais de três mil escravizados aquilombados em aliança com os sertanejos rebeldes, fundando quilombos e lutando pela abolição e pela posse da terra.",
            "e": "Proibiu que escravizados armassem emboscadas contra soldados do império em estradas vicinais."
        },
        "gabarito": "d",
        "resolucao": "Cosme Bento liderou milhares de escravizados aquilombados na Balaiada, articulando a revolta popular maranhense à causa da abolição radical da escravidão e à autogestão quilombola no sertão."
    })

    # Q30 -> E
    questions.append({
        "num": 30,
        "habilidade": "EM13CHS601",
        "dificuldade": "intermediario",
        "objeto": "revolta-da-chibata-1910-heranca-escravista",
        "enunciado": "Em 1910, já no período republicano, a Revolta da Chibata, liderada pelo marinheiro negro João Cândido (o 'Almirante Negro'), denunciou a permanência da violência escravista no Brasil através da:",
        "opts": {
            "a": "Defesa do retorno imediato da família imperial portuguesa ao trono do Rio de Janeiro.",
            "b": "Exigência de importação exclusiva de carvão mineral de minas da África do Sul.",
            "c": "Proibição da presença de marinheiros analfabetos nas tripulações da armada nacional.",
            "d": "Reivindicação de aumento de impostos alfandegários sobre livros e jornais operários.",
            "e": "Insurreição das tripulações de encouraçados de guerra contra os castigos físicos corporais (chibatadas), a alimentação degradante e a discriminação racial ainda vigentes na Marinha de Guerra."
        },
        "gabarito": "e",
        "resolucao": "A Revolta da Chibata (1910) evidenciou que a herança da chibata escravocrata permanecia operando na República; liderados por João Cândido, marinheiros negros amotinaram encouraçados no Rio de Janeiro pelo fim dos castigos físicos."
    })

    # Q31 -> A
    questions.append({
        "num": 31,
        "habilidade": "EM13CHS102",
        "dificuldade": "intermediario",
        "objeto": "quilombos-em-areas-urbanas-rio-e-salvador",
        "enunciado": "Ao contrário da visão simplista que concebe os quilombos exclusivamente no interior de matas remotas, pesquisas históricas recentes (como as de Flávio dos Santos Gomes) revelam a intensa presença de **quilombos periurbanos** no Rio de Janeiro e em Salvador no século XIX. Essas comunidades caracterizavam-se por:",
        "opts": {
            "a": "Instalarem-se em morros, manguezais e encostas próximas aos centros urbanos, integrando redes mercantis clandestinas com quitandeiras, pescadores e feiras da cidade.",
            "b": "Construírem muralhas de pedra e cal de vinte metros de altura nas praias da baía de Guanabara.",
            "c": "Dependerem do fornecimento oficial de armas pesadas doadas por governadores provinciais monárquicos.",
            "d": "Proibirem a entrada de qualquer escravizado fugido para não chamar a atenção da polícia de corte.",
            "e": "Viverem exclusivamente do corte de madeira para venda em leilões promovidos pela alfândega real."
        },
        "gabarito": "a",
        "resolucao": "Havia quilombos nos morros e restingas ao redor das capitais (como no maciço da Tijuca e arredores de Salvador) perfeitamente integrados à economia urbana, prestando serviços e abastecendo feiras com lenha, peixes e hortaliças."
    })

    # Q32 -> B
    questions.append({
        "num": 32,
        "habilidade": "EM13CHS601",
        "dificuldade": "intermediario",
        "objeto": "disputas-judiciais-acoes-de-liberdade",
        "enunciado": "No século XIX, com o avanço das ideias abolicionistas e a atuação pioneira de advogados e rábula negros como **Luiz Gama**, a resistência à escravidão assumiu também o campo judicial através das chamadas 'ações de liberdade'. Essas ações fundamentavam-se em:",
        "opts": {
            "a": "Julgamentos sumários que condenavam todos os senhores de engenho a penas de morte imediata.",
            "b": "Processos jurídicos que utilizavam leis imperiais vigentes (como a Lei de 1831 que proibia o tráfico negreiro) para provar a ilegalidade da posse de escravizados e libertar milhares de cativos.",
            "c": "Doações voluntárias de todas as terras públicas da União para bancos comerciais britânicos.",
            "d": "Acordos secretos que proibiam a libertação de escravizados que soubessem ler e escrever em português.",
            "e": "Petições que solicitavam a intervenção de tropas armadas dos Estados Unidos nas cidades brasileiras."
        },
        "gabarito": "b",
        "resolucao": "Luiz Gama e abolicionistas utilizaram as brechas da lei (como a Lei Feijó de 1831 que tornava livres todos os africanos entrados após aquela data) para libertar mais de 500 escravizados perante os tribunais imperiais."
    })

    # Q33 -> C
    questions.append({
        "num": 33,
        "habilidade": "EM13CHS102",
        "dificuldade": "intermediario",
        "objeto": "aborto-como-recusa-da-reproducao-do-cativeiro",
        "enunciado": "O recurso frequente a ervas e práticas abortivas por mulheres escravizadas nas senzalas brasileiras é analisado por historiadoras contemporâneas (como Silvia Hunold Lara) não como mero ato de desespero individual, mas como:",
        "opts": {
            "a": "Uma exigência expressa dos senhores de engenho que não queriam gastar dinheiro com alimentação de crianças.",
            "b": "Uma recomendação médica oficial dos manuais sanitários da faculdade de medicina da Bahia.",
            "c": "Uma recusa política e corporal consciente em fornecer novos braços para a máquina de reprodução da propriedade escravocrata, poupando os descendentes do horror do cativeiro.",
            "d": "Uma prática desprovida de qualquer reflexão moral ou conhecimento sobre propriedades botânicas de plantas.",
            "e": "Um costume imposto por missionários jesuítas em aldeamentos indígenas do litoral norte."
        },
        "gabarito": "c",
        "resolucao": "O aborto praticado por mulheres escravizadas privava o senhor da geração de nova mercadoria humana gratuita, consistindo em uma das formas mais dolorosas e radicais de recusa à reprodução da engrenagem do cativeiro."
    })

    # Q34 -> D
    questions.append({
        "num": 34,
        "habilidade": "EM13CHS601",
        "dificuldade": "intermediario",
        "objeto": "palmares-mito-da-escravidao-interna-desmistificacao",
        "enunciado": "Setores conservadores contemporâneos frequentemente tentam desqualificar a memória de Zumbi dos Palmares alegando que 'havia escravidão dentro de Palmares'. A moderna pesquisa histórica e arqueológica (Flávio Gomes, Pedro Paulo Funari) refuta essa simplificação anacrônica ao esclarecer que:",
        "opts": {
            "a": "Palmares era uma prisão militar holandesa onde todos os negros trabalhavam acorrentados com ferro fundido.",
            "b": "Zumbi assinou um contrato mercantil de compra de escravizados na bolsa de valores de Amsterdã em 1690.",
            "c": "Não havia homens livres em Palmares e toda a população dependia de esmolas enviadas por Lisboa.",
            "d": "As formas de dependência pessoal ou de catividade temporária de prisioneiros de guerra em Palmares seguiam padrões tradicionais africanos de reintegração clânica e não tinham qualquer relação com a escravidão mercantil capitalista de exploração colonial.",
            "e": "Palmares possuía navios próprios que realizavam o tráfico negreiro direto nas costas da Nigéria."
        },
        "gabarito": "d",
        "resolucao": "Equiparar formas tradicionais de dependência comunitária africana à escravidão mercantil de plantation colonial é um erro anacrônico grosseiro; em Palmares, homens e mulheres libertavam-se da condição de mercadoria e integravam uma comunidade camponesa soberana."
    })

    # Q35 -> E
    questions.append({
        "num": 35,
        "habilidade": "EM13CHS601",
        "dificuldade": "intermediario",
        "objeto": "infrapolitica-james-scott-armas-dos-fracos",
        "enunciado": "O conceito sociológico de 'infrapolítica' e de 'armas dos fracos', formulado pelo cientista político James C. Scott e aplicado ao estudo da escravidão no Brasil, permite compreender:",
        "opts": {
            "a": "A superioridade militar dos exércitos coloniais armados com artilharia pesada contra camponeses descalços.",
            "b": "A necessidade de os trabalhadores rurais obedecerem cegamente a ordens sem questionar horários de expediente.",
            "c": "O desaparecimento de revoltas populares em períodos de estabilidade cambial da moeda nacional.",
            "d": "A impossibilidade de os escravizados expressarem qualquer descontentamento sob regimes autoritários.",
            "e": "O conjunto de atos sutis, invisíveis e cotidianos de resistência (dissimulação, ironia, falsas declarações de submissão, sabotagens miúdas) que os oprimidos utilizam nos bastidores para limitar a opressão quando o confronto aberto colocaria suas vidas em risco imediato."
        },
        "gabarito": "e",
        "resolucao": "A infrapolítica desvenda a resistência subterrânea: fingir ignorância, arrastar os pés na lavoura, afrouxar correias de maquinário e criar redes de solidariedade secreta são armas com as quais os fracos desafiam o poder senhorial sem se exporem ao cadafalso."
    })

    # Q36 -> A
    questions.append({
        "num": 36,
        "habilidade": "EM13CHS102",
        "dificuldade": "intermediario",
        "objeto": "revolta-dos-males-impacto-literario-castro-alves",
        "enunciado": "A memória da resistência negra e o terror da repressão senhorial inspiraram a literatura brasileira do século XIX, especialmente a poesia condoreira abolicionista. O poeta baiano Castro Alves, em obras como *O Navio Negreiro* e *Vozes d'África*, destacou-se por:",
        "opts": {
            "a": "Denunciar com veemência dramática a tragédia humanitária do tráfico atlântico e a violência da escravidão, conclamando a sociedade e os céus a darem fim à vergonha nacional do cativeiro.",
            "b": "Defender a expansão imediata da compra de escravizados africanos para fazendas de café de São Paulo.",
            "c": "Apoiar a prisão perpétua de todos os marinheiros negros que participassem de rodas de capoeira.",
            "d": "Compor hinos militares em homenagem aos capitães do mato que capturavam quilombolas foragidos.",
            "e": "Propor a emigração obrigatória de toda a população negra brasileira para ilhas desabitadas da Groenlândia."
        },
        "gabarito": "a",
        "resolucao": "Castro Alves foi a voz mais vibrante da poesia condoreira: seus versos líricos e indignados transformaram a dor da travessia e o horror dos tumbeiros em poderoso libelo humanitário pela abolição imediata da escravidão."
    })

    # Q37 -> B
    questions.append({
        "num": 37,
        "habilidade": "EM13CHS601",
        "dificuldade": "intermediario",
        "objeto": "titulacao-terras-quilombolas-dificuldades",
        "enunciado": "Apesar da garantia expressa no Artigo 68 do ADCT da Constituição de 1988, a titulação definitiva das terras ocupadas por comunidades remanescentes de quilombos enfrenta morosidade e intensos conflitos fundiários no Brasil atual devido:",
        "opts": {
            "a": "À recusa unânime de todas as famílias quilombolas em aceitarem a posse legal de suas terras ancestrais.",
            "b": "À pressão e oposição política e econômica de setores do agronegócio, grileiros de terras e grandes empreendimentos imobiliários que contestam as demarcações e judicializam os processos no INCRA.",
            "c": "À inexistência de qualquer descendente de quilombolas vivo no território nacional após o ano de 1990.",
            "d": "Ao fato de que todas as terras brasileiras já foram totalmente tituladas e registradas sem nenhuma sobreposição de títulos.",
            "e": "À proibição legal imposta pelo Supremo Tribunal Federal contra a demarcação de terras coletivas tradicionais."
        },
        "gabarito": "b",
        "resolucao": "A efetivação dos direitos quilombolas esbarra na ferrenha resistência de latifundiários, empreendimentos minerários e imobiliários, gerando lentidão burocrática e judicialização de processos no INCRA, o que deixa centenas de comunidades sob vulnerabilidade."
    })

    # Q38 -> C
    questions.append({
        "num": 38,
        "habilidade": "EM13CHS503",
        "dificuldade": "intermediario",
        "objeto": "aqualtune-mae-de-ganga-zumba-ancestralidade",
        "enunciado": "A tradição oral e as fontes históricas sobre Palmares registram a figura da princesa e líder guerreira **Aqualtune** (tida como mãe de Ganga Zumba e avó de Zumbi), cujo papel na formação da confederação simboliza:",
        "opts": {
            "a": "A subordinação militar dos quilombolas às ordens da rainha da corte real espanhola em Madri.",
            "b": "A recusa terminante de acolher mulheres e crianças nas aldeias fortificadas da Serra da Barriga.",
            "c": "A continuidade da linhagem nobre e guerreira do Reino do Congo transplantada para o solo brasileiro, evidenciando o protagonismo político e militar feminino na fundação de Palmares.",
            "d": "Uma freira católica que atuou como capelã das tropas de infantaria do bandeirante Domingos Jorge Velho.",
            "e": "A fundadora de uma companhia privada de navegação mercantil entre os portos de Santos e Lisboa."
        },
        "gabarito": "c",
        "resolucao": "Aqualtune, princesa congolesa capturada na África e escravizada no Brasil, liderou fugas e ajudou a fundar os primeiros mocambos de Palmares, encarnando a força da liderança feminina e a ponte viva de soberania entre o Congo e a Serra da Barriga."
    })

    # Q39 -> D
    questions.append({
        "num": 39,
        "habilidade": "EM13CHS602",
        "dificuldade": "intermediario",
        "objeto": "medo-branco-leis-pos-1835-seguranca",
        "enunciado": "Após a comoção provocada pela Revolta dos Malês em 1835, a elite brasileira passou a encarar com profunda desconfiança reuniões, cantos e ritos praticados por negros nas cidades imperiais. Essa obsessão com a segurança pública traduziu-se na criação de:",
        "opts": {
            "a": "Bolsas de estudos universitárias para que todos os escravizados viajassem para faculdades de Paris.",
            "b": "Associações empresariais de apoio e financiamento irrestrito a templos de candomblé na Bahia.",
            "c": "Projetos de lei que proibiam a compra de armas de fogo por oficiais militares brancos do exército.",
            "d": "Dispositivos policiais ostensivos de controle social, como a Guarda Nacional, postos de revista constante e a proibição expressa de toques de atabaques e ajuntamentos noturnos nas ruas.",
            "e": "Tribunais populares chefiados exclusivamente por líderes quilombolas foragidos da justiça."
        },
        "gabarito": "d",
        "resolucao": "O medo branco instaurou um verdadeiro Estado policial nas cidades: a Guarda Nacional e a polícia provincial vigiavam cantos de trabalho, proibiam batuques noturnos e revistavam transeuntes negros em busca de patuás ou papéis escritos."
    })

    # Q40 -> E
    questions.append({
        "num": 40,
        "habilidade": "EM13CHS601",
        "dificuldade": "intermediario",
        "objeto": "resistencia-negra-e-democracia-brasileira",
        "enunciado": "O legado histórico das lutas quilombolas, das revoltas urbanas como a dos Malês e da resistência cotidiana contra o cativeiro constitui, para a construção da democracia brasileira, um patrimônio indispensável porque:",
        "opts": {
            "a": "Comprova que o sistema escravocrata era um arranjo pacífico e harmonioso baseado na bondade dos senhores de terras.",
            "b": "Demonstra que a liberdade no Brasil resultou unicamente da generosidade diplomática de monarcas europeus.",
            "c": "Proíbe a convivência entre cidadãos de diferentes crenças religiosas em espaços públicos compartilhados.",
            "d": "Afirma que a história do país deve ser compreendida exclusivamente através dos retratos a óleo de generais de elite.",
            "e": "Revela que os direitos civis, a liberdade e a dignidade humana no Brasil não foram concessões benévolas do Estado, mas conquistas históricas arrancadas pela coragem, inteligência e sangue das populações negras que combateram a tirania escravocrata."
        },
        "gabarito": "e",
        "resolucao": "A luta dos escravizados e quilombolas foi a mais longa batalha pela cidadania e pelos direitos humanos na história brasileira: sem sua resistência tenaz, a própria ideia de liberdade e democracia no país seria inexistente."
    })

    # -------------------------------------------------------------
    # DIFÍCIL (41 a 60) - gabaritos ciclo A, B, C, D, E
    # Formato de Resolução Detalhada com Etapa 1, Etapa 2, Etapa 3
    # -------------------------------------------------------------
    # Q41 -> A
    questions.append({
        "num": 41,
        "habilidade": "EM13CHS102",
        "dificuldade": "dificil",
        "objeto": "palmares-arqueologia-funari-producao-ecologica",
        "enunciado": "As escavações estratigráficas realizadas na Serra da Barriga (Alagoas) sob a coordenação do arqueólogo Pedro Paulo Funari revelaram milhares de artefatos que modificaram definitivamente o paradigma sobre o Quilombo dos Palmares. A análise da cultura material palmarina atestou que:",
        "opts": {
            "a": "Palmares organizou uma sociedade camponesa autossuficiente e ecológica, com domínio de forjas metalúrgicas e uma cerâmica utilitária que combinava tradições africanas bantos e indígenas tupis, desmontando a versão colonial que o retratava como um mero covil de salteadores famélicos.",
            "b": "O quilombo dependia inteiramente de alimentos doados por capitães holandeses do porto de Recife em troca de escravizados indígenas.",
            "c": "As construções de Palmares eram feitas exclusivamente com mármore importado de pedreiras italianas através de contrabandistas.",
            "d": "A população palmarina desconhecia a produção de cerâmica e de metalurgia, utilizando apenas recipientes plásticos importados.",
            "e": "Os palmarinos mantinham campos de concentração para punir colonos brancos capturados em guerras na foz do rio São Francisco."
        },
        "gabarito": "a",
        "resolucao_etapas": [
            "Contextualizar a visão tradicional forjada pelos cronistas coloniais portugueses: Palmares era descrito pejorativamente como um reduto de criminosos e ladrões de gado sem organização produtiva real.",
            "Examinar as evidências da arqueologia histórica: identificação de forjas siderúrgicas com escórias de fundição, cerâmicas sincréticas produzidas pela convivência interétnica entre mulheres africanas e indígenas, e restos faunísticos e vegetais de agricultura diversificada.",
            "Confirmar que a cultura material comprova a existência de uma república camponesa complexa, produtiva e integrada à ecologia tropical, validando a alternativa A."
        ]
    })

    # Q42 -> B
    questions.append({
        "num": 42,
        "habilidade": "EM13CHS503",
        "dificuldade": "dificil",
        "objeto": "debate-historiografico-ganga-zumba-vs-zumbi-etica",
        "enunciado": "A análise historiográfica contemporânea do cisma político ocorrido em Palmares em 1678 — que opôs Ganga Zumba à jovem liderança de Zumbi e Dandara — exige a superação de anacronismos maniqueístas que dividem os líderes entre 'heróis puros' e 'traidores covardes'. Ao examinar as lógicas que orientaram ambos os posicionamentos, constata-se que:",
        "opts": {
            "a": "Ganga Zumba pretendia reescravizar todos os negros de Palmares para enriquecer em aliança com traficantes ingleses de escravizados.",
            "b": "Ganga Zumba operou como estadista que avaliou a exaustão material e humana de quase um século de guerras e tentou garantir a legalização definitiva de Palmares através de um acordo territorial (Cucaú), enquanto Zumbi e Dandara sustentaram uma postura ética intransigente que recusava a tutela colonial e a imoralidade de devolver novos fugitivos à escravidão.",
            "c": "Zumbi concordou com o acordo proposto pelo governador de Pernambuco e transferiu voluntariamente todas as tropas para a cidade de Salvador.",
            "d": "Dandara liderou um levante militar contra Zumbi por discordar do uso de lanças de ferro em batalhas noturnas.",
            "e": "O conflito foi orquestrado secretamente por missionários jesuítas que queriam construir uma catedral barroca na Serra da Barriga."
        },
        "gabarito": "b",
        "resolucao_etapas": [
            "Situar o contexto de 1678: Palmares enfrentava décadas de expedições anuais de terra arrasada comandadas por governadores portugueses decididos a aniquilar o quilombo.",
            "Analisar o cálculo de Ganga Zumba: um governante maduro que procurava salvar a comunidade da aniquilação física mediante concessões territoriais e garantias formais da Coroa.",
            "Contrastar com a visão radical e solidária de Zumbi e Dandara: aceitar a liberdade vigiada em Cucaú e entregar escravizados fugitivos recém-chegados destruiria a própria razão de ser de Palmares como santuário incondicional de liberdade, confirmando a alternativa B."
        ]
    })

    # Q43 -> C
    questions.append({
        "num": 43,
        "habilidade": "EM13CHS602",
        "dificuldade": "dificil",
        "objeto": "males-1835-letramento-arabe-joao-jose-reis",
        "enunciado": "O historiador João José Reis, em *Rebelião Escrava no Brasil*, analisa o papel do letramento em língua árabe como um dos mais sofisticados instrumentos de coesão, organização e resistência dos africanos na Revolta dos Malês de 1835. A posse da escrita no contexto da escravidão baiana significou:",
        "opts": {
            "a": "Um artifício inútil que facilitou a identificação imediata de todos os rebeldes pelas patrulhas policiais de Salvador.",
            "b": "Uma imposição dos senhores de escravizados que obrigavam seus cativos a redigirem balanços contábeis de frotas mercantes em árabe.",
            "c": "Uma arma subversiva de poder simbólico e operacional, permitindo a circulação de correspondências conspiratórias cifradas, a difusão de preceitos corânicos de justiça e a afirmação de uma superioridade intelectual dos escravizados frente à elite branca colonial que os subjugava.",
            "d": "Uma concessão feita pela Igreja Católica para incentivar o diálogo inter-religioso no período regencial.",
            "e": "A comprovação de que os insurgentes pretendiam transformar a Bahia em uma capitania hereditária dependente do Império Otomano."
        },
        "gabarito": "c",
        "resolucao_etapas": [
            "Analisar a função da escrita no cativeiro: na sociedade escravocrata, a escrita e o domínio das letras eram privilégios exclusivos das elites brancas proprietárias.",
            "Examinar a subversão dos malês: o domínio do árabe funcionou como código secreto inalcançável para os capitães do mato e policiais brancos, viabilizando redes de solidariedade, estudo e conspiração clandestina.",
            "Reconhecer que o letramento islâmico inverteu a hierarquia civilizatória colonial, conferindo autoridade moral e intelectual aos cativos e confirmando a alternativa C."
        ]
    })

    # Q44 -> D
    questions.append({
        "num": 44,
        "habilidade": "EM13CHS602",
        "dificuldade": "dificil",
        "objeto": "haitianismo-pavor-elites-republica-negra",
        "enunciado": "O conceito de 'haitianismo' operou como o maior fantasma político das classes proprietárias brasileiras durante todo o século XIX, moldando debates no Parlamento e reformas na legislação criminal imperial. O terror do haitianismo derivava da percepção senhorial de que:",
        "opts": {
            "a": "O Haiti invadiria o litoral brasileiro com frotas de submarinos modernos comandados por generais franceses.",
            "b": "Os produtos agrícolas cultivados no Caribe causariam a quebra imediata de todas as fazendas de café do Vale do Paraíba.",
            "c": "O imperador D. Pedro II pretendia abdicar do trono para assumir a presidência da república em Porto Príncipe.",
            "d": "A esmagadora maioria negra e escravizada da população brasileira poderia articular-se em armas e repetir o modelo da Revolução de 1804, promovendo o extermínio da elite branca e a refundação do país como uma república governada por negros.",
            "e": "Os tratados internacionais assinados em Viena exigiriam a abolição forçada da escravidão em todos os países do continente americano."
        },
        "gabarito": "d",
        "resolucao_etapas": [
            "Recuperar o impacto global da Revolução Haitiana (1791–1804): escravizados derrotaram potências europeias e fundaram a primeira república negra e livre das Américas.",
            "Avaliar a demografia brasileira no século XIX: em praças como Salvador e Rio de Janeiro, a população negra e mestiça (escravizada e forra) superava amplamente o contingente branco.",
            "Concluir que as revoltas urbanas (como a dos Malês em 1835) reavivavam o pânico real da elite senhorial de perder o controle e sucumbir perante uma insurreição generalizada, validando a alternativa D."
        ]
    })

    # Q45 -> E
    questions.append({
        "num": 45,
        "habilidade": "EM13CHS102",
        "dificuldade": "dificil",
        "objeto": "irmandades-como-esfera-publica-paralela",
        "enunciado": "A historiadora Silvia Hunold Lara e o historiador João José Reis analisam as Irmandades de Homens Pretos no Brasil colonial e imperial como verdadeiras 'esferas públicas paralelas'. Essa caracterização historiográfica sustenta-se pelo fato de que:",
        "opts": {
            "a": "As confrarias negras eram dirigidas exclusivamente por proprietários de fazendas de café de São Paulo.",
            "b": "As irmandades leigas proibiam que escravizados acumulassem pecúlio para compra de cartas de alforria.",
            "c": "Os membros das confrarias prestavam juramento militar de fidelidade aos oficiais da marinha imperial portuguesa.",
            "d": "Essas instituições funcionavam como filiais do tribunal do Santo Ofício da Inquisição dedicadas a denunciar ritos de candomblé.",
            "e": "No interior das irmandades, homens e mulheres escravizados e forros construíam lideranças eletivas legítimas, geriam orçamentos próprios, negociavam com a Igreja e o Estado e afirmavam sua dignidade cidadã fora da tutela dos senhores."
        },
        "gabarito": "e",
        "resolucao_etapas": [
            "Compreender a exclusão da ordem oficial: no espaço colonial branco, o escravizado era desprovido de direitos políticos e tratado como mera coisa jurídica.",
            "Analisar o espaço interno da irmandade leiga: ali o negro votava, exercia cargos de juiz, procurador ou tesoureiro, decidia o destino de verbas coletivas e coroava seus reis ancestrais.",
            "Confirmar que as irmandades operavam como espaços embrionários de cidadania, solidariedade e autogestão política negra, confirmando a alternativa E."
        ]
    })

    # Q46 -> A
    questions.append({
        "num": 46,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "luiz-gama-rabula-juridico-abolicionismo",
        "enunciado": "A atuação jurídica de Luiz Gama (1830–1882) em São Paulo constitui uma das páginas mais brilhantes da resistência negra anticolonial no século XIX. Filho de mãe africana livre (Luísa Mahin) e vendido ilegalmente como escravo pelo próprio pai aos dez anos, Gama libertou-se, estudou direito como autodidata e consagrou-se como o maior advogado dos escravizados. Sua estratégia nos tribunais imperiais baseava-se em:",
        "opts": {
            "a": "Mobilizar a legislação imperial brasileira de 1831 (Lei Feijó) para provar judicialmente que centenas de africanos haviam sido importados ilegalmente após a proibição oficial do tráfico, exigindo sua imediata soltura e alforria gratuita.",
            "b": "Exigir que todos os fazendistas fossem indenizados com barras de ouro pagas por bancos norte-americanos.",
            "c": "Defender a prorrogação da escravidão até o final do século XX para evitar crises financeiras nas lavouras.",
            "d": "Recusar o debate nos tribunais de justiça para dedicar-se unicamente ao contrabando de armas de fogo no porto de Santos.",
            "e": "Reivindicar a restauração do absolutismo monárquico de D. Pedro I em todo o território nacional."
        },
        "gabarito": "a",
        "resolucao_etapas": [
            "Conhecer a trajetória ímpar de Luiz Gama: escravizado ilegalmente na infância, conquistou a liberdade, tornou-se jornalista, poeta e rábula (advogado prático).",
            "Identificar sua estratégia jurídica revolucionária: cobrar o cumprimento da Lei de 7 de novembro de 1831 (a suposta 'lei para inglês ver'), demonstrando que o cativeiro de africanos desembarcados clandestinamente constituía crime de sequestro e cárcere privado de homens livres.",
            "Confirmar que Luiz Gama utilizou o próprio direito do colonizador como aríete de libertação jurídica de mais de 500 pessoas escravizadas, validando a alternativa A."
        ]
    })

    # Q47 -> B
    questions.append({
        "num": 47,
        "habilidade": "EM13CHS503",
        "dificuldade": "dificil",
        "objeto": "dandara-mulheres-luta-armada-palmares",
        "enunciado": "O resgate histórico da liderança de Dandara dos Palmares tem sido fundamental para os estudos de gênero e relações étnico-raciais no Brasil. A trajetória de Dandara rompe com a historiografia tradicional patriarcal porque:",
        "opts": {
            "a": "Demonstra que as mulheres negras em Palmares viviam isoladas em clausura sem autorização para falar em público.",
            "b": "Revela que as mulheres escravizadas e quilombolas atuavam ativamente na formulação de estratégias políticas, no comando de tropas bélicas e na tomada de decisões vitais sobre a defesa e a soberania das comunidades livres.",
            "c": "Comprova que a liderança de Palmares esteve subordinada exclusivamente a generais masculinos brancos de origem holandesa.",
            "d": "Confirma que as mulheres de Palmares dedicavam-se unicamente à oração e recusavam a prática de qualquer modalidade de combate físico.",
            "e": "Atesta que Dandara concordou com o acordo de paz de Ganga Zumba e aceitou mudar-se para as terras vigiadas de Cucaú."
        },
        "gabarito": "b",
        "resolucao_etapas": [
            "Criticar a invisibilização da mulher negra na historiografia tradicional oitocentista, que reduzia Dandara a um mero nome místico ou a papel coadjuvante doméstico.",
            "Examinar as fontes históricas e a memória quilombola: Dandara foi uma líder intransigente, dominava a capoeira e armas, planejava a segurança dos mocambos e teve voz decisiva na recusa do acordo de Cucaú.",
            "Confirmar que a agência de Dandara exemplifica o papel protagonista e libertário das mulheres na construção das repúblicas quilombolas, validando a alternativa B."
        ]
    })

    # Q48 -> C
    questions.append({
        "num": 48,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "banzo-psicopatologia-colonial-vs-protesto-existencial",
        "enunciado": "A medicina colonial e os cronistas escravocratas do século XIX descreviam o *banzo* como uma 'doença de negros' caracterizada pela nostalgia mórbida e apatia inexplicável que culminava na morte por inanição. A moderna historiografia social e a psicanálise descolonizada reinterpretam o banzo como:",
        "opts": {
            "a": "Uma patologia infecciosa provocada por bactérias transmitidas por alimentos estragados servidos nas senzalas.",
            "b": "Um sintoma biológico natural resultante da incapacidade dos povos africanos de se adaptarem ao clima quente do Brasil.",
            "c": "Um ato de recusa existencial radical e protesto místico extremo contra a desumanização do cativeiro, no qual o escravizado preferia a morte voluntária como retorno da alma à terra ancestral (*Aruanda*) à submissão como mercadoria do senhor.",
            "d": "Uma simulação teatral inventada pelos escravizados para conseguirem aposentadorias precoces pagas pelo Estado colonial.",
            "e": "Uma técnica médica utilizada por feitores para aumentar a fertilidade das mulheres escravizadas em fazendas de cana."
        },
        "gabarito": "c",
        "resolucao_etapas": [
            "Desconstruir o discurso médico colonialista: transformar o sofrimento psíquico decorrente da tortura e do cativeiro em 'doença natural da raça negra'.",
            "Compreender a profundidade existencial do banzo: o banzo era a resposta trágica do ser humano diante do colapso total de seu mundo, família e liberdade, constituindo um ato supremo de insubmissão no qual o indivíduo negava seu próprio corpo como propriedade alheia.",
            "Concluir que o banzo expressa a dor e a resistência no limite extremo da condição humana, confirmando a alternativa C."
        ]
    })

    # Q49 -> D
    questions.append({
        "num": 49,
        "habilidade": "EM13CHS602",
        "dificuldade": "dificil",
        "objeto": "revolta-dos-males-etnicidades-nago-hauca",
        "enunciado": "Embora a Revolta dos Malês de 1835 tenha congregado rebeldes sob a bandeira comum da religião islâmica, as investigações históricas de João José Reis revelam tensões e especificidades étnicas no interior do movimento, evidenciadas pelo fato de que:",
        "opts": {
            "a": "Os povos bantos de Angola comandavam os exércitos rebeldes enquanto os nagôs recusavam-se a empunhar espadas.",
            "b": "Todos os revoltosos pertenciam a uma única família de mercadores de ouro recém-chegados de Koumbi Saleh.",
            "c": "Os escravizados crioulos (nascidos no Brasil) lideraram a revolta e exigiram a expulsão de todos os africanos de Salvador.",
            "d": "O levante foi protagonizado preponderantemente pelas etnias nagô (iorubá) e hauçá, contando com pouca ou nenhuma participação de escravizados crioulos e pardos, os quais eram vistos com desconfiança pelos africanos por estarem mais integrados à ordem senhorial e à língua portuguesa.",
            "e": "Os escravizados mulatos foram os principais financiadores da compra de armas de fogo contrabandeadas de Portugal."
        },
        "gabarito": "d",
        "resolucao_etapas": [
            "Analisar a clivagem social e étnica na Salvador oitocentista: a profunda divisão entre africanos natos (que falavam línguas maternas e guardavam a memória da liberdade) e crioulos/pardos (nascidos no cativeiro e culturalmente lusitanizados).",
            "Examinar os dados dos processos criminais de 1835: a quase totalidade dos réus era de africanos nagôs e hauçás muçulmanos; os crioulos não aderiram e, em muitos casos, denunciaram a conspiração por temerem a violência do levante.",
            "Confirmar que o levante malê foi uma revolta essencialmente africana e de recorte étnico-religioso preciso, validando a alternativa D."
        ]
    })

    # Q50 -> E
    questions.append({
        "num": 50,
        "habilidade": "EM13CHS102",
        "dificuldade": "dificil",
        "objeto": "artigo-68-adct-quilombos-antropologia-laudos",
        "enunciado": "A aplicação do Artigo 68 do ADCT da Constituição de 1988 exigiu uma reformulação antropológica do conceito de 'remanescentes de comunidades de quilombos' pela Associação Brasileira de Antropologia (ABA) e pelo Decreto Federal nº 4.887/2003. Essa reformulação superou a visão arqueológica e fóssil ao estabelecer que:",
        "opts": {
            "a": "Apenas comunidades que comprovarem posse de canhões de ferro do século XVII têm direito ao reconhecimento territorial.",
            "b": "Os territórios quilombolas devem ser transformados em reservas biológicas fechadas sem direito à habitação humana.",
            "c": "O Estado brasileiro só reconhece comunidades onde todos os moradores vivam exclusivamente de caça e pesca artesanal com flechas.",
            "d": "A concessão do título de posse depende de teste genético obrigatório comprovando linhagem sanguínea direta com Zumbi dos Palmares.",
            "e": "Quilombo contemporâneo define-se por critérios de autoatribuição, trajetória histórica própria, territorialidade específica e ancestralidade negra compartilhada de resistência à opressão, independentemente de isolamento geográfico ou de resquícios de trincheiras coloniais."
        },
        "gabarito": "e",
        "resolucao_etapas": [
            "Superar a visão arqueológica ultrapassada: a falsa ideia de que quilombo precisava ter cerca de madeira na floresta para ser reconhecido legalmente.",
            "Apresentar a moderna jurisprudência e a Convenção 169 da OIT: o quilombo é uma categoria sociológica e política de autorreconhecimento (autoatribuição identitária) de grupos negros que ocupam tradicionalmente uma terra e resistem na preservação de seus modos de vida.",
            "Confirmar que o critério constitucional contemporâneo protege comunidades rurais e periurbanas vivas em todo o território nacional, confirmando a alternativa E."
        ]
    })

    # Q51 -> A
    questions.append({
        "num": 51,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "palmares-e-a-invenção-do-dia-da-consciencia-negra-1971",
        "enunciado": "A proposição do 20 de novembro como Dia da Consciência Negra nasceu em 1971 no seio do Grupo Palmares de Porto Alegre (liderado por intelectuais como Oliveira Silveira). Esse movimento de resgate histórico teve como objetivo político e simbólico:",
        "opts": {
            "a": "Deslocar o centro da reflexão sobre a liberdade do 13 de maio (marcado pela exaltação paternalista da Princesa Isabel) para o 20 de novembro, afirmando o heroísmo, a agência combativa e a autodeterminação da população negra corporificada na figura de Zumbi e dos quilombolas.",
            "b": "Proibir que a Lei Áurea fosse mencionada nos currículos escolares oficiais de todo o país.",
            "c": "Exigir a coroação de reis e rainhas do Congo em todas as assembleias legislativas do país.",
            "d": "Comemorar a fundação da primeira capitania hereditária de Pernambuco por Duarte Coelho.",
            "e": "Cancelar todas as festas de carnaval no território nacional em benefício exclusivo de celebrações fúnebres."
        },
        "gabarito": "a",
        "resolucao_etapas": [
            "Contextualizar a década de 1970 em plena ditadura militar: a narrativa oficial celebrava o 13 de maio como dia da 'generosidade da princesa bondosa', retratando o negro como objeto passivo de benevolência branca.",
            "Examinar a proposta pioneira de Oliveira Silveira e do Grupo Palmares: escolher a data da morte em combate de Zumbi (20 de novembro de 1695) para afirmar a liberdade como conquista própria arrancada com insubmissão e sangue.",
            "Confirmar que o 20 de novembro é um monumento de descolonização da memória e de autoafirmação da dignidade negra brasileira, validando a alternativa A."
        ]
    })

    # Q52 -> B
    questions.append({
        "num": 52,
        "habilidade": "EM13CHS503",
        "dificuldade": "dificil",
        "objeto": "estrategia-guerrilha-palmarina-floresta",
        "enunciado": "A longevidade militar do Quilombo dos Palmares frente a dezenas de expedições regulares coloniais ao longo de quase cem anos é explicada por historiadores militares e sociais através:",
        "opts": {
            "a": "Do uso exclusivo de navios blindados a vapor que patrulhavam o leito seco dos rios do sertão alagoano.",
            "b": "Do domínio magistral das táticas de guerra de emboscada na mata tropical fechada, uso de armadilhas, estreita rede de mensageiros entre mocambos e armas de ferro forjadas no próprio quilombo, adaptando o terreno montanhoso como aliado defensivo supremo.",
            "c": "Da ajuda militar direta de tropas de cavalaria do Sacro Império Germânico que desembarcaram em Alagoas.",
            "d": "Da rendição incondicional dos comandantes militares portugueses a cada início de estação de colheita da mandioca.",
            "e": "Do confisco de todos os canhões de artilharia pesada da fortaleza militar do Recife por guerreiros palmarinos."
        },
        "gabarito": "b",
        "resolucao_etapas": [
            "Analisar o terreno da Serra da Barriga: escarpas rochosas íngremes, mata atlântica densa e trilhas com estacas pontiagudas camufladas (estrepes).",
            "Examinar a tática guerreira palmarina: evitar combates campais abertos com as tropas régias superiores em arcabuzes e fustigar o inimigo com ataques surpresa, recuos estratégicos e isolamento logístico das colunas invasoras.",
            "Concluir que a adaptação geográfica e o domínio da guerrilha florestal garantiram quase um século de invencibilidade a Palmares, validando a alternativa B."
        ]
    })

    # Q53 -> C
    questions.append({
        "num": 53,
        "habilidade": "EM13CHS602",
        "dificuldade": "dificil",
        "objeto": "revolta-dos-males-e-a-geopolitica-do-reconcavo",
        "enunciado": "A conexão entre os escravizados urbanos de Salvador e os trabalhadores dos engenhos de açúcar do Recôncavo Baiano em 1835 era vigiada obsessivamente pelas autoridades imperiais. Durante as investigações pós-levante dos Malês, a polícia apurou que o plano dos insurgentes previa:",
        "opts": {
            "a": "A fuga imediata de todos os revoltosos para os portos da Inglaterra em vapores mercantes de carvão.",
            "b": "A entrega voluntária de todos os engenhos de açúcar para a Coroa de Portugal.",
            "c": "A tomada de Salvador e a imediata articulação com escravizados dos engenhos do Recôncavo para conflagrar uma rebelião agrária geral em toda a província da Bahia.",
            "d": "O fechamento de todas as feiras comerciais e a proibição do cultivo do fumo de rolo na comarca de Cachoeira.",
            "e": "A união com forças da Marinha portuguesa para restabelecer o absolutismo monárquico de D. Miguel."
        },
        "gabarito": "c",
        "resolucao_etapas": [
            "Analisar a geografia da escravidão na Bahia: Salvador concentrava escravizados de ganho e libertos urbanos, mas o motor econômico residia nos milhares de cativos dos engenhos de cana do Recôncavo.",
            "Examinar os interrogatórios dos réus malês: o plano previa tomar a capital e enviar emissários rápidos aos engenhos vizinhos (Santo Amaro, Cachoeira, Nazaré) para incitar a revolta geral dos canaviais.",
            "Confirmar que o pavor da confluência entre revolta urbana letrada e revolta agrária em massa acelerou a repressão implacável das elites senhoriais, validando a alternativa C."
        ]
    })

    # Q54 -> D
    questions.append({
        "num": 54,
        "habilidade": "EM13CHS102",
        "dificuldade": "dificil",
        "objeto": "comparacao-bandeirantes-vs-quilombolas-memoria",
        "enunciado": "No início do século XX, as elites paulistas financiaram a construção de monumentos e estátuas monumentais (como a estátua de Borba Gato e o Monumento às Bandeiras) retratando os bandeirantes como heróis civilizadores. A crítica historiográfica contemporânea desconstrói esse ufanismo bandeirante ao demonstrar que figuras como Domingos Jorge Velho:",
        "opts": {
            "a": "Eram intelectuais pacifistas dedicados exclusivamente à botânica e ao mapeamento de rios fluviais navegáveis.",
            "b": "Foram os pioneiros na criação de leis trabalhistas de proteção integral aos povos originários e negros.",
            "c": "Recusavam o uso de armas de fogo e pregavam a devolução de todas as terras aos chefes tupinambás.",
            "d": "Atuavam como mercenários da violência a serviço de latifundiários escravocratas, contratados pelo Estado colonial para caçar indígenas, queimar aldeias e massacrar comunidades livres de quilombolas, como fizeram na destruição sangrenta de Palmares.",
            "e": "Foram generais de esquadras navais que combateram os corsários ingleses no porto de Santos."
        },
        "gabarito": "d",
        "resolucao_etapas": [
            "Contrastar a mitologia cívica construída em São Paulo na década de 1920 (o bandeirante como herói desbravador intrépido) com a verdade histórica documental.",
            "Examinar a atividade concreta do bandeirismo de contrato: homens rudes e brutais especializados no apresamento de indígenas e na destruição de quilombos a soldo de governadores coloniais e latifundiários açucareiros.",
            "Confirmar que a celebração acrítica dos bandeirantes apaga a memória da violência genocida contra quilombolas e indígenas, validando a alternativa D."
        ]
    })

    # Q55 -> E
    questions.append({
        "num": 55,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "suicidio-escravo-como-recusa-metafisica",
        "enunciado": "O suicídio de escravizados no Brasil (frequentemente por enforcamento, afogamento voluntário ou ingestão de terra/geofagia) é interpretado pela moderna antropologia histórica não como ato de covardia, mas como:",
        "opts": {
            "a": "Uma exigência jurídica de testamentos cartoriais registrados perante sacerdotes franciscanos.",
            "b": "Uma tentativa de evitar o pagamento de impostos alfandegários sobre a compra de calçados de couro.",
            "c": "Um desrespeito voluntário aos ensinamentos religiosos de sociedades caçadoras e coletoras do sul do continente.",
            "d": "A consequência direta de epidemias de peste bubônica que afetavam apenas as tripulações de caravelas.",
            "e": "Um ato limite de insubmissão política e metafísica, no qual o cativo destruía o patrimônio financeiro do senhor (seu próprio corpo escravizado) e afirmava a crença de que sua alma retornaria livre e triunfante aos ancestrais e à terra natal africana."
        },
        "gabarito": "e",
        "resolucao_etapas": [
            "Superar a condenação teológica ocidental que trata o suicídio como pecado imperdoável.",
            "Analisar o significado no cativeiro: o senhor possuía o corpo do cativo, seu trabalho e seus filhos; ao tirar a própria vida, o escravizado infligia um prejuízo financeiro irreparável ao senhor e rompia a dominação física.",
            "Confirmar que o suicídio envolvia a cosmovisão de libertação espiritual e retorno místico à África ancestral, confirmando a alternativa E."
        ]
    })

    # Q56 -> A
    questions.append({
        "num": 56,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "educacao-antirracista-lei-10639-palmares-males",
        "enunciado": "A obrigatoriedade do ensino da História da Resistência Negra (Quilombos, Revolta dos Malês, Irmandades Leigas) instituída pela Lei 10.639/2003 tem como objetivo curricular e cidadão fundamental:",
        "opts": {
            "a": "Substituir a narrativa colonial da passividade por uma historiografia crítica da agência, da dignidade e da capacidade organizativa dos povos negros, capacitando as novas gerações a reconhecerem a luta antirracista como fundamento indispensável da democracia brasileira.",
            "b": "Eliminar o estudo de conflitos armados dos livros didáticos para evitar debates políticos nas escolas públicas.",
            "c": "Comprovar que a escravidão foi um fenômeno pacífico e benevolente sem repercussões econômicas no presente.",
            "d": "Exigir que todos os estudantes brasileiros aprendam a língua árabe clássica nas aulas de matemática financeira.",
            "e": "Restringir o estudo de Palmares aos cursos de pós-graduação em engenharia militar de fortalezas."
        },
        "gabarito": "a",
        "resolucao_etapas": [
            "Compreender a intencionalidade pedagógica da Lei 10.639/2003: combater o racismo estrutural desconstruindo no chão da escola a falsa ideia de que o negro foi apenas vítima passiva ou mercadoria.",
            "Valorizar a história da agência combativa: estudar Palmares, Malês e Luiz Gama devolve o orgulho, a cidadania e a referência heroica aos estudantes negros e a toda a nação brasileira.",
            "Confirmar que a educação antirracista é pilar indeclinável da formação cidadã e democrática contemporânea, validando a alternativa A."
        ]
    })

    # Q57 -> B
    questions.append({
        "num": 57,
        "habilidade": "EM13CHS102",
        "dificuldade": "dificil",
        "objeto": "mocambos-cariocas-flávio-gomes-resistencia-urbana",
        "enunciado": "O historiador Flávio dos Santos Gomes, em *Histórias de Quilombolas*, analisa as redes de fuga e os mocambos no Rio de Janeiro oitocentista (como o Quilombo da Serra dos Pretos Forros e os refúgios do Maciço da Tijuca), demonstrando que a sobrevivência dessas comunidades dependia de:",
        "opts": {
            "a": "Armas atômicas fornecidas por governos monárquicos europeus que pretendiam invadir o Brasil colonial.",
            "b": "Uma dinâmica de intercâmbio contínuo e dissimulado com a economia formal da cidade, vendendo lenha, carvão, farinha e frutas nas feiras através de laços de solidariedade com escravizados de ganho e taverneiros.",
            "c": "Tratados oficiais de paz assinados perante o imperador D. Pedro I na câmara municipal do Rio de Janeiro.",
            "d": "Um isolamento geográfico absoluto no qual nenhum habitante jamais descia até as ruas urbanas.",
            "e": "Doações financeiras semanais enviadas por companhias de mineração de ouro de Minas Gerais."
        },
        "gabarito": "b",
        "resolucao_etapas": [
            "Desconstruir a tese do isolamento absoluto: mocambos próximos a capitais não sobreviviam isolados da sociedade envolvente.",
            "Examinar a economia informal e a cumplicidade urbana: os quilombolas supriam a capital de produtos básicos (lenha de fogo, carvão, hortaliças) e compravam sal, tecidos e ferramentas de ferreiros e mascates compadrecidos.",
            "Confirmar que os quilombos integravam a economia real e as redes de resistência urbana contra a escravidão, validando a alternativa B."
        ]
    })

    # Q58 -> C
    questions.append({
        "num": 58,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "comparacao-palmares-vs-males-espaco-metodo",
        "enunciado": "Ao comparar o Quilombo dos Palmares (século XVII) com a Revolta dos Malês (século XIX), observa-se que, apesar de compartilharem o objetivo supremo de combater a opressão senhorial e conquistar a liberdade, distinguiram-se profundamente em suas estratégias e espaços de atuação caracterizados pelo fato de que:",
        "opts": {
            "a": "Palmares ocorreu no meio urbano do Rio de Janeiro com uso de canhões, enquanto os Malês foi uma fuga pacífica para o interior do pantanal mato-grossense.",
            "b": "Ambos os movimentos foram financiados pela Igreja Católica para expulsar comerciantes britânicos do país.",
            "c": "Palmares articulou uma resistência territorial e camponesa duradoura na mata fechada através de uma confederação autossuficiente de mocambos, ao passo que os Malês articularam uma insurreição urbana súbita e conspiratória pelas ruas da capital da Bahia liderada por trabalhadores muçulmanos letrados.",
            "d": "Os insurgentes malês eram contrários à abolição da escravidão e defendiam a manutenção do império português.",
            "e": "Palmares não enfrentou tropas militares coloniais e encerrou suas atividades por decisão espontânea de Zumbi."
        },
        "gabarito": "c",
        "resolucao_etapas": [
            "Analisar a espacialidade e duração de Palmares: movimento rural de longa duração (quase um século) assentado na Serra da Barriga, na policultura camponesa e na guerrilha florestal confederativa.",
            "Analisar a espacialidade e método dos Malês: movimento urbano, rápido, conspiratório, centrado na tomada dos centros de poder de Salvador, impulsionado pela disciplina e letramento islâmico.",
            "Concluir que ambos expressam a pluralidade genial das formas de resistência negra nos diferentes momentos da história brasileira, validando a alternativa C."
        ]
    })

    # Q59 -> D
    questions.append({
        "num": 59,
        "habilidade": "EM13CHS602",
        "dificuldade": "dificil",
        "objeto": "violencia-do-estado-senhorial-pedagogia-do-terror",
        "enunciado": "As penas impostas pelas autoridades do Império do Brasil aos condenados da Revolta dos Malês de 1835 (fuzilamento com leitura de sentenças em praça pública, açoites de até mil chibatadas divididos em sessões públicas e cortejos de deportação forçada) revelam o funcionamento daquilo que a historiografia designa como a 'pedagogia do terror senhorial'. Essa prática tinha como objetivo essencial:",
        "opts": {
            "a": "Converter os condenados em sacerdotes da Igreja Católica através da persuasão filosófica suave.",
            "b": "Incentivar a fundação de novas associações de capoeiristas no centro comercial de Salvador.",
            "c": "Permitir que os prisioneiros comprassem armas de fogo em leilões promovidos pela marinha real.",
            "d": "Inscrever no corpo físico e na memória coletiva dos escravizados o preço mortal da insubmissão, encenando o espetáculo da dor pública para aterrorizar e paralisar qualquer nova tentativa de rebelião negra.",
            "e": "Atender a ordens expressas de embaixadores britânicos que exigiam o fim de punições corporais."
        },
        "gabarito": "d",
        "resolucao_etapas": [
            "Examinar o conceito de 'pedagogia do terror': o suplício público do corpo não era apenas castigo; era uma encenação teatral de soberania e poder das elites sobre os subordinados.",
            "Analisar o objetivo das autoridades provinciais da Bahia: fazer com que cada chicotada na Praça da Piedade ecoasse nas mentes de milhares de cativos que assistiam compulsoriamente à punição.",
            "Confirmar que o Estado imperial utilizava a barbárie institucionalizada como mecanismo central de manutenção da ordem escravocrata, validando a alternativa D."
        ]
    })

    # Q60 -> E
    questions.append({
        "num": 60,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "sintese-resistencia-quilombos-males-memoria-nacional",
        "enunciado": "A reflexão histórica e sociológica sobre a resistência negra anticolonial no Brasil (sabotagens, quilombos, Palmares, irmandades leigas e o Levante dos Malês) impõe uma profunda revisão nos fundamentos da identidade nacional. Avalie as seguintes afirmações sobre esse processo histórico de emancipação:\n\nI. A resistência contra a escravidão foi permanente e multifacetada, operando tanto nas táticas micropolíticas diárias nas senzalas quanto na edificação de repúblicas autônomas e insurreições armadas urbanas.\nII. O Quilombo dos Palmares foi uma confederação soberana de alta complexidade sociopolítica e econômica, cuja destruição exigiu a contratação de mercenários e o uso de artilharia pesada pela Coroa colonial.\nIII. A Revolta dos Malês de 1835 foi um levante urbano desorganizado e desprovido de projeto político, motivado apenas por distúrbios de escravizados alcoolizados.\nIV. As conquistas jurídicas contemporâneas (como o Artigo 68 do ADCT e a Lei 10.639/2003) consagram o reconhecimento do protagonismo negro e o dever de reparação histórica do Estado brasileiro.\n\nEstão corretas apenas as afirmações:",
        "opts": {
            "a": "I e III.",
            "b": "II e III.",
            "c": "III e IV.",
            "d": "I, II e III.",
            "e": "I, II e IV."
        },
        "gabarito": "e",
        "resolucao_etapas": [
            "Avaliar o item I: verdadeiro, pois a historiografia moderna comprova a diversidade de frentes de resistência física, cultural, institucional e bélica dos povos escravizados.",
            "Avaliar o item II: verdadeiro, Palmares durou quase um século como confederação camponesa e só ruiu sob cerco de artilharia pesada das forças de Domingos Jorge Velho.",
            "Avaliar o item III: falso, pois a Revolta dos Malês foi minuciosamente planejada por sábios muçulmanos letrados em árabe, com claro projeto de tomada de poder e abolição.",
            "Avaliar o item IV: verdadeiro, haja vista a titulação constitucional de terras quilombolas e a inclusão mandatória da história e cultura afro-brasileira nos currículos escolares. Logo, I, II e IV estão corretas, confirmando a alternativa E."
        ]
    })

    # Montar arquivo markdown
    md = [header]

    for q in questions:
        num = q["num"]
        hab = q["habilidade"]
        dif = q["dificuldade"]
        obj = q["objeto"]
        
        if num == 21:
            md.append("\n## Nível Intermediário (Questões 21-40)\n")
        elif num == 41:
            md.append("\n## Nível Difícil (Questões 41-60)\n")
            
        md.append(f"<!-- id: q{num:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: {dif} | objeto: {obj} -->")
        md.append(f"### Questão {num}\n")
        md.append(f"{q['enunciado']}\n")
        
        opts = q["opts"]
        for opt_letter in ["a", "b", "c", "d", "e"]:
            md.append(f"{opt_letter}) {opts[opt_letter]}")
        md.append("")
        
        gab = q["gabarito"].lower()
        md.append(f"**Gabarito:** {gab}\n")
        
        if dif in ["basico", "intermediario"]:
            md.append(f"**Resolução:** {q['resolucao']}\n")
        else:
            md.append("**Resolução Detalhada:**")
            for idx, etapa in enumerate(q["resolucao_etapas"], 1):
                md.append(f"- **Etapa {idx}:** {etapa}")
            md.append("")

    # Referências
    md.append("""## Referências

- ALENCASTRO, Luiz Felipe de. *O Trato dos Viventes: Formação do Brasil no Atlântico Sul*. São Paulo: Companhia das Letras, 2000.
- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular: Educação é a Base*. Brasília: MEC/SEB, 2018.
- BRASIL. *Constituição da República Federativa do Brasil de 1988*. Brasília: Presidência da República, 1988.
- FUNARI, Pedro Paulo Abreu. A arqueologia de Palmares: sua importância para o conhecimento da história dos escravos negros no Brasil. *Revista do Instituto de Estudos Brasileiros*, São Paulo, n. 40, p. 11-28, 1996.
- GOMES, Flávio dos Santos. *Histórias de Quilombolas: Mocambos e Comunidades de Senzalas no Rio de Janeiro (Século XIX)*. São Paulo: Companhia das Letras, 2006.
- LARA, Silvia Hunold. *Campos da Violência: Escravos e Senhores na Capitania do Rio de Janeiro (1750-1808)*. Rio de Janeiro: Paz e Terra, 1988.
- REIS, João José. *Rebelião Escrava no Brasil: A História do Levante dos Malês em 1835*. Edição revista e ampliada. São Paulo: Companhia das Letras, 2003.
- REIS, João José; GOMES, Flávio dos Santos (Orgs.). *Liberdade por um Fio: História dos Quilombos no Brasil*. São Paulo: Companhia das Letras, 1996.
""")

    return "\n".join(md)

if __name__ == "__main__":
    content = build_content()
    with open("temp_draft_c40.md", "w", encoding="utf-8") as f:
        f.write(content)
    print("Rascunho temp_draft_c40.md gerado com sucesso!")

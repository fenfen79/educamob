# -*- coding: utf-8 -*-
"""
Gerador de 60 Exercícios - História EM - Capítulo 37
Objeto de Conhecimento: Civilizações Ameríndias Ancestrais: Maias, Astecas, Incas e os Povos Originários do Brasil
"""

def build_content():
    header = """---
série: "Ensino Médio"
disciplina: "História"
objeto_de_conhecimento: "A Complexidade e Pluralidade das Sociedades Pré-Colombianas na América: O Equívoco Histórico do Termo Genérico 'Índio'; A Civilização Maia: Astronomia, Cidades-Estados Independentes e Sistema de Escrita Hieroglífica; O Império Asteca (Mexica): A Majestosa Tenochtitlán, As Chinampas, A Organização Política Tributária e os Rituais Sagrados; O Império Inca no Altiplano Andino: O Estado Centralizado, Os Terraços Agrícolas, A Rede Viária e o Sistema de Registro por Quipus; Os Povos Indígenas Originários do Brasil: Troncos Tupi-Guarani, Macro-Jê, Aruak e Karib (Coletivismo, Saberes Botânicos, Mitologia e Manejo Sustentável das Florestas) (Lei 11.645/08)."
ebook_fonte: "em-his-c37-civilizacoes-amerindias-ancestrais-maias-astecas-incas-povos-brasil.md"
habilidades: "EM13CHS102, EM13CHS104, EM13CHS204, EM13CHS601"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
---

# Exercícios: Civilizações Ameríndias Ancestrais (Maias, Astecas, Incas e Povos do Brasil)

## Nível Básico (Questões 1-20)
"""

    questions = []

    # -------------------------------------------------------------
    # BÁSICO (1 a 20) - gabaritos alternando ciclo A, B, C, D, E
    # -------------------------------------------------------------
    # Q1 -> A
    questions.append({
        "num": 1,
        "habilidade": "EM13CHS102",
        "dificuldade": "basico",
        "objeto": "desconstrucao-termo-indio",
        "enunciado": "A historiografia contemporânea e a Lei 11.645/2008 apontam que o uso do termo genérico 'índio' para designar as populações nativas das Américas constitui um equívoco histórico porque:",
        "opts": {
            "a": "Homogeneíza povos com línguas, tradições e organizações sociais completamente distintas sob um rótulo colonial decorrente do erro geográfico de Colombo em 1492.",
            "b": "Designava exclusivamente os marinheiros que compunham as tripulações das caravelas ibéricas no século XV.",
            "c": "Representava um conceito biológico preciso criado por cientistas astecas para identificar os povos do Caribe.",
            "d": "Refere-se apenas aos habitantes que viviam nas cidades fortificadas de pedra dos Andes centrais.",
            "e": "Foi criado pelos próprios povos originários em assembleias intertribais para unificar seus exércitos contra invasores."
        },
        "gabarito": "a",
        "resolucao": "O termo 'índio' nasceu do erro de Cristóvão Colombo ao achar que havia chegado às Índias asiáticas em 1492, criando uma categoria homogeneizadora que apagou a rica pluralidade de centenas de culturas ameríndias distintas."
    })

    # Q2 -> B
    questions.append({
        "num": 2,
        "habilidade": "EM13CHS104",
        "dificuldade": "basico",
        "objeto": "organizacao-politica-maia",
        "enunciado": "Diferentemente dos impérios asteca e inca, a civilização maia organizou-se politicamente na Mesoamérica clássica sob a forma de:",
        "opts": {
            "a": "Um império centralizado governado por um imperador absoluto hereditário com sede permanente em Tenochtitlán.",
            "b": "Cidades-estados autônomas e independentes, como Tikal e Palenque, que compartilhavam elementos culturais e disputavam entre si poder e rotas comerciais.",
            "c": "Comunidades nômades de caçadores e coletores que desconheciam a agricultura sedentária e a escrita.",
            "d": "Uma confederação militar unificada submetida às ordens religiosas de generais incas vindos de Cusco.",
            "e": "Repúblicas democráticas laicas onde todos os cidadãos tinham direito a voto universal e secreto."
        },
        "gabarito": "b",
        "resolucao": "Os maias nunca formaram um império centralizado único; estruturavam-se em cidades-estados soberanas (como Tikal, Palenque, Calakmul e Copán) que compartilhavam religião e cultura, mas mantinham independência política e rivalidades locais."
    })

    # Q3 -> C
    questions.append({
        "num": 3,
        "habilidade": "EM13CHS102",
        "dificuldade": "basico",
        "objeto": "matematica-astronomia-maia",
        "enunciado": "Entre as realizações científicas e intelectuais da civilização maia, destaca-se no campo da matemática e da astronomia:",
        "opts": {
            "a": "A utilização de algarismos romanos gravados em placas de bronze importadas do mar Mediterrâneo.",
            "b": "O abandono de qualquer calendário em favor da medição do tempo pelas fases exclusivas da maré oceânica.",
            "c": "O desenvolvimento de um sistema numérico vigesimal com a concepção autônoma do valor zero e calendários de extraordinária precisão solar.",
            "d": "A invenção do relógio mecânico de engrenagens de ferro para sincronizar os rituais diários nos templos.",
            "e": "A recusa em observar o movimento dos astros celestes por considerarem os eclipses atos desprovidos de sentido cósmico."
        },
        "gabarito": "c",
        "resolucao": "Os maias desenvolveram um sistema numérico de base vinte (vigesimal) que utilizava de forma pioneira e autônoma o conceito posicional do zero, além de mapearem com exatidão os ciclos solares, lunares e de Vênus."
    })

    # Q4 -> D
    questions.append({
        "num": 4,
        "habilidade": "EM13CHS104",
        "dificuldade": "basico",
        "objeto": "capital-asteca-tenochtitlan",
        "enunciado": "A capital do Império Asteca, Tenochtitlán, fundada em 1325 sobre uma ilha do Lago Texcoco, impressionou os cronistas espanhóis pela sua:",
        "opts": {
            "a": "Completa ausência de água doce potável e dependência de chuvas sazonais raras.",
            "b": "Total falta de comércio, já que a economia operava sem feiras ou trocas de produtos.",
            "c": "Inexistência de calçadas de ligação com a terra firme, obrigando toda a locomoção a ser feita a nado.",
            "d": "Grandiosa engenharia urbana com calçadas de pedra, aquedutos duplos, canais navegáveis e rigorosa limpeza pública.",
            "e": "Arquitetura subterrânea construída em cavernas para proteção contra tempestades de neve no inverno."
        },
        "gabarito": "d",
        "resolucao": "Tenochtitlán era uma metrópole insular monumental com calçadas elevadas, pontes móveis, aquedutos duplos de Chapultepec, canais que serviam como vias de canoas e um sistema diário de limpeza que a tornava mais higiênica que as capitais europeias da época."
    })

    # Q5 -> E
    questions.append({
        "num": 5,
        "habilidade": "EM13CHS204",
        "dificuldade": "basico",
        "objeto": "chinampas-astecas-agricultura",
        "enunciado": "As chinampas astecas constituíram uma engenhosa solução produtiva no vale do México caracterizada por:",
        "opts": {
            "a": "Armazéns subterrâneos de ferro fundido para estocagem de trigo trazido das florestas do norte.",
            "b": "Grandes canais de desvio que secaram completamente o lago para permitir a criação de gado bovino.",
            "c": "Campos de pastoreio dedicados exclusivamente à reprodução de cavalos de combate militar.",
            "d": "Usinas térmicas movidas a carvão mineral instaladas às margens dos pântanos lacustres.",
            "e": "Ilhas artificiais agrícolas construídas no leito lacustre com lodo fértil e estacas, viabilizando várias colheitas anuais de milho e hortaliças."
        },
        "gabarito": "e",
        "resolucao": "As chinampas eram ilhas artificiais de cultivo construídas com lodo orgânico do fundo do lago e caniços, fixadas por salgueiros, garantindo irrigação permanente e altíssima produtividade agrícola para alimentar Tenochtitlán."
    })

    # Q6 -> A
    questions.append({
        "num": 6,
        "habilidade": "EM13CHS601",
        "dificuldade": "basico",
        "objeto": "religiao-asteca-sacrificios",
        "enunciado": "Na cosmovisão dos astecas, os sacrifícios humanos e as guerras floridas (*xochiyaoyotl*) tinham como principal fundamento religioso:",
        "opts": {
            "a": "Oferecer o sangue precioso às divindades solares para manter o movimento dos astros e garantir a sobrevivência do universo no Quinto Sol.",
            "b": "Atender a ordens expressas de sacerdotes católicos que habitavam aldeias camponesas mexicanas.",
            "c": "Eliminar os velhos e doentes para reduzir os custos assistenciais do tesouro real imperial.",
            "d": "Comemorar a assinatura de pactos de paz definitiva com a monarquia absolutista francesa.",
            "e": "Treinar animais de tração em pistas cercadas de pedra diante das multidões nos templos."
        },
        "gabarito": "a",
        "resolucao": "Para os astecas, o cosmos vivia sob a regência do Quinto Sol, que precisava ser nutrido pelo sangue humano (chalchíhuatl) para continuar nascendo a cada aurora, além de o ritual atuar como demonstração de poder frente aos povos dominados."
    })

    # Q7 -> B
    questions.append({
        "num": 7,
        "habilidade": "EM13CHS104",
        "dificuldade": "basico",
        "objeto": "imperio-inca-tawantinsuyu-cusco",
        "enunciado": "O Império Inca, conhecido como Tawantinsuyu, abrangia extensa área ao longo da Cordilheira dos Andes e possuía seu principal centro administrativo e sagrado na cidade de:",
        "opts": {
            "a": "Tenochtitlán, erguida sobre uma ilha de água doce cercada de vulcões ativos.",
            "b": "Cusco, considerada o umbigo do mundo e morada do soberano absoluto Sapa Inca.",
            "c": "Palenque, célebre pelas estelas funerárias de reis maias cercadas de selva densa.",
            "d": "Tlatelolco, famosa pelo comércio aberto de penas de quetzal e grãos de cacau.",
            "e": "Chichén Itzá, centro cerimonial com pirâmides dedicadas ao culto da serpente emplumada."
        },
        "gabarito": "b",
        "resolucao": "Cusco era a capital e coração sagrado do Império Inca (Tawantinsuyu, 'o império das quatro regiões reunidas'), sede do poder teocrático do Sapa Inca, tido como filho do Deus Sol (Inti)."
    })

    # Q8 -> C
    questions.append({
        "num": 8,
        "habilidade": "EM13CHS204",
        "dificuldade": "basico",
        "objeto": "andenes-incas-agricultura",
        "enunciado": "Para superar as dificuldades impostas pelo relevo íngreme e pelas grandes variações de altitude nos Andes, os incas desenvolveram a técnica dos *andenes*, que consistia em:",
        "opts": {
            "a": "Abertura de túneis subterrâneos onde os camponeses plantavam raízes no escuro total com adubos químicos.",
            "b": "Desmatamento total das florestas litorâneas com queima de toda a madeira para exportação de carvão.",
            "c": "Construção de escadarias de terraços agrícolas de pedra nas encostas das montanhas, irrigados pelas águas do degelo.",
            "d": "Aterramento dos vales fluviais com cascalho para impedir o crescimento de ervas daninhas nos pomares.",
            "e": "Desvio forçado de todos os rios andinos para desaguarem no oceano Atlântico em canais navegáveis."
        },
        "gabarito": "c",
        "resolucao": "Os andenes eram terraços em degraus esculpidos nas encostas das montanhas com muros de pedra e canais de degelo, que permitiam cultivar diferentes espécies (milho, batata, quinua) conforme os andares ecológicos."
    })

    # Q9 -> D
    questions.append({
        "num": 9,
        "habilidade": "EM13CHS102",
        "dificuldade": "basico",
        "objeto": "quipus-sistema-contabil-inca",
        "enunciado": "Na administração do Império Inca, o registro de dados demográficos, estoques de alimentos e tributos era realizado por meio dos *quipus*, que eram:",
        "opts": {
            "a": "Moedas redondas de prata cunhadas com efígies de generais de infantaria.",
            "b": "Tábuas de argila gravadas com caracteres cuneiformes assírios com estiletes pontiagudos.",
            "c": "Pergaminhos de couro de lhama encadernados em livros religiosos com tintas vegetais.",
            "d": "Sistemas de cordões coloridos de lã ou algodão com nós dispostos em posições decimais de contabilidade.",
            "e": "Sinos de cobre cujos toques sonoros indicavam o montante de impostos pagos pelas aldeias."
        },
        "gabarito": "d",
        "resolucao": "Os quipus eram instrumentos contábeis e mnemônicos feitos de cordões coloridos e nós, operados por funcionários especializados (quipucamayocs) para controlar censos, estoques e obras públicas no Tawantinsuyu."
    })

    # Q10 -> E
    questions.append({
        "num": 10,
        "habilidade": "EM13CHS104",
        "dificuldade": "basico",
        "objeto": "mita-inca-trabalho-rotativo",
        "enunciado": "A *mita* inca consistia em um mecanismo tributário e de trabalho obrigatório que se caracterizava por:",
        "opts": {
            "a": "Doação voluntária e espontânea de joias de ouro entregues exclusivamente por famílias nobres ao imperador.",
            "b": "Escravidão perpétua e hereditária imposta aos membros de famílias acusadas de heresia religiosa.",
            "c": "Trabalho assalariado remunerado em moeda corrente de prata segundo leis trabalhistas sindicais.",
            "d": "Pagamento de multas fiscais em dinheiro por comerciantes que atuavam no mercado livre de Cusco.",
            "e": "Prestação temporária e rotativa de serviços braçais pelas comunidades aldeãs em obras públicas, fortalezas e lavouras estatais."
        },
        "gabarito": "e",
        "resolucao": "A mita era a obrigação de trabalho rotativo que os membros das aldeias (ayllus) prestavam temporariamente ao Estado para erguer estradas, terraços, pontes, minas e cultivar terras do Sol e do Inca."
    })

    # Q11 -> A
    questions.append({
        "num": 11,
        "habilidade": "EM13CHS104",
        "dificuldade": "basico",
        "objeto": "rede-viaria-inca-chasquis",
        "enunciado": "A vasta rede de estradas incas (*Qhapaq Ñan*), com mais de quarenta mil quilômetros, contava com mensageiros velozes chamados *chasquis*, que desempenhavam a função de:",
        "opts": {
            "a": "Percorrer a pé e em revezamento os caminhos andinos para entregar mensagens oficiais, ordens imperiais e produtos frescos.",
            "b": "Conduzir carruagens puxadas por cavalos de corrida para transportar nobres e bispos entre as províncias.",
            "c": "Comandar frotas navais de navios a vela no litoral do Pacífico em viagens comerciais para a Europa.",
            "d": "Operar linhas telegráficas sem fio entre as fortalezas militares do norte e do sul do império.",
            "e": "Cobrar pedágios em dinheiro de camponeses que cruzavam as pontes de madeira sobre os precipícios."
        },
        "gabarito": "a",
        "resolucao": "Os chasquis eram corredores de elite que se revezavam em postos de descanso (tambos), transmitindo despachos imperiais, quipus e itens frescos com incrível velocidade por toda a malha viária andina."
    })

    # Q12 -> B
    questions.append({
        "num": 12,
        "habilidade": "EM13CHS102",
        "dificuldade": "basico",
        "objeto": "populacao-indigena-brasil-1500",
        "enunciado": "Estimativas demográficas e arqueológicas apontam que, no ano de 1500, o território que hoje forma o Brasil abrigava:",
        "opts": {
            "a": "Uma população escassa de poucas centenas de indivíduos isolados e destituídos de qualquer linguagem falada.",
            "b": "Entre três e cinco milhões de habitantes, distribuídos em centenas de etnias falantes de mais de mil línguas diferentes.",
            "c": "Apenas dois grupos tribais rivais que ocupavam de forma homogênea todo o interior do continente.",
            "d": "Uma colônia de povoamento composta unicamente por marinheiros náufragos de bandeira portuguesa.",
            "e": "Cidades fortificadas com muralhas de granito idênticas aos castelos da nobreza feudal europeia."
        },
        "gabarito": "b",
        "resolucao": "Estudos contemporâneos indicam que habitavam o Brasil pré-cabralino entre 3 e 5 milhões de pessoas organizadas em centenas de etnias e pertencentes a múltiplos troncos linguísticos, desmontando a tese do território vazio."
    })

    # Q13 -> C
    questions.append({
        "num": 13,
        "habilidade": "EM13CHS104",
        "dificuldade": "basico",
        "objeto": "troncos-linguisticos-brasil",
        "enunciado": "Os povos originários do território brasileiro antes da colonização agrupavam-se em diversos troncos linguísticos, entre os quais se destacam:",
        "opts": {
            "a": "Latim, saxão, céltico e grego jônico.",
            "b": "Mandarin, cantonês, mongol e tibetano arcaico.",
            "c": "Tupi-Guarani, Macro-Jê, Aruak e Karib.",
            "d": "Náuatle, quéchua, maia clássico e aimará.",
            "e": "Árabe clássico, bérbere, suaíli e zulu meridional."
        },
        "gabarito": "c",
        "resolucao": "Os quatro grandes troncos linguísticos predominantes no Brasil pré-colonial eram o Tupi (predominante no litoral), Macro-Jê (interior e cerrado), Aruak e Karib (bacias amazônica e orinoca)."
    })

    # Q14 -> D
    questions.append({
        "num": 14,
        "habilidade": "EM13CHS104",
        "dificuldade": "basico",
        "objeto": "organizacao-social-sem-estado-brasil",
        "enunciado": "A organização social das comunidades indígenas que habitavam o Brasil pré-cabralino caracterizava-se pela:",
        "opts": {
            "a": "Existência de um rei supremo dotado de poder militar para confiscar terras e cobrar dízimos de templos.",
            "b": "Propriedade privada de latifúndios rurais cercados com arame farpado e títulos cartoriais de posse.",
            "c": "Subdivisão da população em castas fechadas e hereditárias segundo preceitos teológicos escritos.",
            "d": "Ausência de Estado burocrático coercitivo e de propriedade privada da terra, com chefia baseada no prestígio moral e na oratória.",
            "e": "Instituição de prisões públicas para cumprimento de penas judiciais com base em códigos penais estatais."
        },
        "gabarito": "d",
        "resolucao": "As sociedades originárias do Brasil eram organizadas de forma comunitária e sem aparelho estatal coercitivo; a terra e seus recursos eram de usufruto comum e os chefes (caciques ou tuxauas) exerciam liderança pelo prestígio moral e pela capacidade de persuasão."
    })

    # Q15 -> E
    questions.append({
        "num": 15,
        "habilidade": "EM13CHS104",
        "dificuldade": "basico",
        "objeto": "divisao-trabalho-genero-indigenas",
        "enunciado": "Nas aldeias tupis do litoral brasileiro, a divisão social do trabalho estruturava-se a partir de critérios de gênero e idade, cabendo tradicionalmente aos homens:",
        "opts": {
            "a": "A fiação contínua do algodão e a confecção de cestarias e panelas de barro cozido.",
            "b": "A preparação das sementes, a capina diária da horta e a amamentação de todas as crianças da oca.",
            "c": "A moagem da mandioca no tipiti e o cozimento diário das refeições para os hóspedes da tribo.",
            "d": "O recolhimento diário de folhas medicinais no fundo da mata para abastecimento exclusivo de farmácias.",
            "e": "A derrubada das matas para abertura de clareiras de cultivo, a caça de animais silvestres, a pesca e a defesa guerreira da aldeia."
        },
        "gabarito": "e",
        "resolucao": "A divisão sexual do trabalho atribuía aos homens a derrubada de árvores (coivara), a caça, a pesca e as atividades bélicas de proteção, enquanto o cultivo, a colheita, a fiação e o preparo de alimentos eram conduzidos pelas mulheres."
    })

    # Q16 -> A
    questions.append({
        "num": 16,
        "habilidade": "EM13CHS204",
        "dificuldade": "basico",
        "objeto": "tipiti-tecnologia-mandioca",
        "enunciado": "O tipiti, engenho desenvolvido pelas mulheres indígenas para o processamento da mandioca-brava, é um instrumento confeccionado em palha trançada com a finalidade de:",
        "opts": {
            "a": "Espremer a massa da raiz ralada por compressão mecânica para extrair a manipueira, retirando o veneno do ácido cianídrico.",
            "b": "Medir a pressão arterial e a frequência cardíaca dos guerreiros antes do início de disputas esportivas.",
            "c": "Filtrar a água da chuva recolhida dos telhados de palha para abastecimento de fontes públicas de aldeias.",
            "d": "Servir como rede de descanso portátil pendurada em mastros de canoas em expedições fluviais longas.",
            "e": "Guardar pontas de flecha de pedra lascada para preservá-las contra ferrugens provocadas pela maresia."
        },
        "gabarito": "a",
        "resolucao": "O tipiti é um cesto tubular flexível que, tracionado, comprime a mandioca ralada e expulsa o sumo venenoso (manipueira, rica em ácido cianídrico), permitindo torrar a polpa para produzir farinha segura e nutritiva."
    })

    # Q17 -> B
    questions.append({
        "num": 17,
        "habilidade": "EM13CHS204",
        "dificuldade": "basico",
        "objeto": "terra-preta-de-indio-amazonia",
        "enunciado": "A descoberta arqueológica da fértil 'terra preta de índio' na bacia amazônica comprovou que:",
        "opts": {
            "a": "A floresta amazônica nunca foi habitada por populações humanas antes do início do século XX.",
            "b": "Os povos originários manejavam o solo florestal há milênios por meio da adição intencional de matéria orgânica, cinzas e cerâmica, criando solos férteis e duradouros.",
            "c": "O solo amazônico era naturalmente estéril devido a constantes erupções vulcânicas no interior da selva.",
            "d": "A agricultura só se tornou viável na região após a introdução de adubos químicos produzidos por fábricas europeias.",
            "e": "As árvores nativas eram derrubadas com motosserras a vapor para instalação de lavouras de trigo importado."
        },
        "gabarito": "b",
        "resolucao": "A 'terra preta de índio' é um solo antrópico de excepcional fertilidade criado intencionalmente por comunidades amazônicas ancestrais ao longo de séculos, demonstrando seu sofisticado manejo agroecológico milenar."
    })

    # Q18 -> C
    questions.append({
        "num": 18,
        "habilidade": "EM13CHS601",
        "dificuldade": "basico",
        "objeto": "pajes-xamans-funcao-social",
        "enunciado": "Nas sociedades indígenas brasileiras, a figura do pajé (xamã) desempenhava um papel central na comunidade como:",
        "opts": {
            "a": "Comandante supremo de tropas regulares que cobrava aluguéis dos moradores das malocas.",
            "b": "Juiz togado responsável por lavrar sentenças de prisão perpétua em cartórios de aldeias.",
            "c": "Líder espiritual e conhecedor de plantas medicinais, atuando como curador e mediador entre os homens e as forças cósmicas.",
            "d": "Coletor oficial de impostos alfandegários sobre mercadorias vendidas a outras tribos vizinhas.",
            "e": "Escriturário encarregado de registrar transações de compra e venda de escravizados em livros fiscais."
        },
        "gabarito": "c",
        "resolucao": "O pajé ou xamã é a autoridade religiosa e medicinal da aldeia, detentor de vastos saberes botânicos e intermediário com os espíritos dos antepassados e da natureza, assegurando a saúde e os ritos da comunidade."
    })

    # Q19 -> D
    questions.append({
        "num": 19,
        "habilidade": "EM13CHS601",
        "dificuldade": "basico",
        "objeto": "antropofagia-ritual-tupi",
        "enunciado": "A prática da antropofagia ritual entre grupos do tronco Tupi, como os Tupinambás, tinha como significado antropológico fundamental:",
        "opts": {
            "a": "Uma necessidade de combater a fome diária em períodos de escassez absoluta de peixes e mandioca.",
            "b": "Um ato de punição criminal aplicado contra membros da própria aldeia que descumprissem leis de trânsito.",
            "c": "Uma cópia direta de cerimônias de banquete aristocrático praticadas na corte imperial romana.",
            "d": "Um ritual sagrado de vingança guerreira voltado a vingar os ancestrais e incorporar a bravura e a honra do guerreiro capturado.",
            "e": "Um hábito desprovido de qualquer dimensão religiosa ou simbólica, realizado sem celebrações na praia."
        },
        "gabarito": "d",
        "resolucao": "A antropofagia tupi não decorria de fome biológica, mas de um ritual solene de guerra: matar e ingerir ritualmente o prisioneiro capturado com honra em combate representava a vingança sagrada e a apropriação de sua força e linhagem."
    })

    # Q20 -> E
    questions.append({
        "num": 20,
        "habilidade": "EM13CHS102",
        "dificuldade": "basico",
        "objeto": "desconstrucao-mito-selvageria",
        "enunciado": "A superação do mito eurocêntrico da 'selvageria' dos povos originários das Américas fundamenta-se no reconhecimento de que:",
        "opts": {
            "a": "Esses povos só alcançaram humanidade após abandonarem totalmente suas crenças para adotar hábitos de vestimenta espanhola.",
            "b": "As culturas nativas desapareceram por completo sem deixar qualquer descendente ou vestígio no mundo contemporâneo.",
            "c": "A ausência de cavalos e de pólvora impedia que qualquer comunidade das Américas elaborasse estruturas de parentesco e linguagem.",
            "d": "Apenas as sociedades que construíram monumentos de pedra talhada possuíam capacidade moral e inteligência abstrata.",
            "e": "As sociedades pré-colombianas criaram civilizações sofisticadas, ricas tecnologias agrícolas, cosmovisões complexas e equilíbrios ecológicos singulares."
        },
        "gabarito": "e",
        "resolucao": "As sociedades originárias das Américas desenvolveram soluções arquitetônicas, astronômicas, agrícolas e comunitárias de altíssima complexidade e valor humano, refutando a ideologia colonialista que as reduzia a seres atrasados ou 'selvagens'."
    })

    # -------------------------------------------------------------
    # INTERMEDIÁRIO (21 a 40) - gabaritos ciclo A, B, C, D, E
    # -------------------------------------------------------------
    # Q21 -> A
    questions.append({
        "num": 21,
        "habilidade": "EM13CHS104",
        "dificuldade": "intermediario",
        "objeto": "maias-sistema-cidades-estados-comparacao",
        "enunciado": "Ao analisar a estrutura sociopolítica da civilização maia no período clássico (séculos III a IX d.C.), historiadores frequentemente a comparam ao arranjo das cidades-estados da Grécia Antiga. Essa analogia justifica-se pelo fato de que os maias:",
        "opts": {
            "a": "Partilhavam uma matriz cultural, estética, linguística e religiosa comum, embora estivessem organizados em centros urbanos politicamente soberanos que rivalizavam entre si.",
            "b": "Criaram uma assembleia popular unificada em Tikal onde todos os cidadãos livres votavam leis obrigatórias para toda a América Central.",
            "c": "Eram governados por um conselho de filósofos pacifistas que proibiam a existência de armas ou conflitos bélicos entre as cidades.",
            "d": "Subordinavam todos os seus templos a uma única autoridade sacerdotal residente no litoral do oceano Pacífico.",
            "e": "Recusavam a prática do comércio interurbano, mantendo cada cidade em isolamento econômico absoluto e autossuficiente."
        },
        "gabarito": "a",
        "resolucao": "Assim como as pólis gregas (Esparta, Atenas, Tebas), as cidades maias (Tikal, Palenque, Copán) partilhavam elementos culturais, religiosos e arquitetônicos comuns, mas mantinham plena autonomia política, disputando hegemonia e recursos."
    })

    # Q22 -> B
    questions.append({
        "num": 22,
        "habilidade": "EM13CHS102",
        "dificuldade": "intermediario",
        "objeto": "escrita-hieroglifica-maia-codices",
        "enunciado": "A escrita hieroglífica desenvolvida pelos maias foi uma das poucas escritas originais do mundo antigo. O funcionamento desse sistema grafêmico caracterizava-se por:",
        "opts": {
            "a": "Utilizar exclusivamente letras sonoras do alfabeto grego gravadas em placas de mármore branco polido.",
            "b": "Combinar glifos logográficos (que expressavam conceitos e palavras inteiras) com sinais silábicos fonéticos, registrados em estelas de pedra e livros de papel vegetal chamados códices.",
            "c": "Servir unicamente para anotações financeiras banais de mercadores ambulantes sem qualquer uso sagrado ou histórico.",
            "d": "Ser copiada diretamente de inscrições em pergaminhos trazidos por fenícios através de rotas do Atlântico Norte.",
            "e": "Dispensa de qualquer suporte visual, operando apenas por meio de entalhes perfurados em ossos de animais fossilizados."
        },
        "gabarito": "b",
        "resolucao": "A escrita maia era logofonética (combinava logogramas de palavras inteiras com glifos silábicos fonéticos), com vasta aplicação em monumentos, templos e códices vegetais (como o Códice de Dresden)."
    })

    # Q23 -> C
    questions.append({
        "num": 23,
        "habilidade": "EM13CHS204",
        "dificuldade": "intermediario",
        "objeto": "colapso-maia-periodo-classico",
        "enunciado": "A historiografia recente explica o declínio e o abandono de importantes metrópoles maias do período clássico (em torno de 900 d.C.) através da:",
        "opts": {
            "a": "Invasão fulminante de tropas de cavalaria espanhola comandadas por Hernán Cortés em pleno século X.",
            "b": "Ocorrência de uma epidemia de peste bubônica que extinguiu toda a população do continente americano em poucas semanas.",
            "c": "Conjugação de crises ecológicas severas (secas prolongadas e esgotamento do solo) com pressões demográficas e guerras interurbanas contínuas.",
            "d": "Decisão coletiva voluntária de abandonar cidades e templos para viver exclusivamente na cordilheira dos Andes com os incas.",
            "e": "Destruição atômica de pirâmides e canais fluviais provocada pelo impacto de um cometa na foz do rio Mississipi."
        },
        "gabarito": "c",
        "resolucao": "O colapso dos centros clássicos maias decorreu da combinação de secas severas plurianuais, degradação ambiental pelo uso intensivo de solos tropicais frágeis, pressão demográfica e intensificação das guerras destrutivas entre cidades-estados rivais."
    })

    # Q24 -> D
    questions.append({
        "num": 24,
        "habilidade": "EM13CHS104",
        "dificuldade": "intermediario",
        "objeto": "triplice-alianca-tributacao-asteca",
        "enunciado": "A expansão territorial asteca no vale central do México consolidou-se a partir da Tríplice Aliança firmada em 1428 entre Tenochtitlán, Texcoco e Tlacopan. A natureza da dominação exercida sobre os povos subjugados estruturava-se:",
        "opts": {
            "a": "Na concessão imediata de cidadania política plena e isenção tributária para todas as aldeias que aceitassem o culto do Quinto Sol.",
            "b": "Na imposição de uma única língua em toda a Mesoamérica com banimento e execução sumária de falantes de outros idiomas.",
            "c": "Na anexação de territórios com redistribuição igualitária de todas as riquezas de Tenochtitlán entre os camponeses vencidos.",
            "d": "Na cobrança compulsória e periódica de pesados tributos em gêneros (milho, cacau, plumas, ouro, tecidos) e prisioneiros para rituais religiosos.",
            "e": "Na nomeação de governadores de origem espanhola para presidir os tribunais locais de julgamento de queixas agrárias."
        },
        "gabarito": "d",
        "resolucao": "O Império Asteca operava como uma rede tributária militarizada: os povos derrotados mantinham suas lideranças e estruturas internas, desde que pagassem tributos regulares em bens materiais e fornecessem prisioneiros de guerra para sacrifícios rituais."
    })

    # Q25 -> E
    questions.append({
        "num": 25,
        "habilidade": "EM13CHS104",
        "dificuldade": "intermediario",
        "objeto": "estratificacao-social-asteca",
        "enunciado": "A sociedade mexica (asteca) possuía uma estratificação social rígida, na qual os papéis e privilégios estavam bem delimitados. Os membros dos *calpullis* correspondiam a:",
        "opts": {
            "a": "Altos sacerdotes encarregados de definir os calendários astronômicos no topo do templo maior.",
            "b": "Mercadores de longa distância (*pochtecas*) que tinham permissão de comandar as frotas de guerra imperiais.",
            "c": "Chefes militares de linhagem real que recebiam palácios construídos em mármore na orla do lago.",
            "d": "Cativos de guerra condenados à execução sumária no primeiro dia de festividades do calendário solar.",
            "e": "Comunidades de homens livres (camponeses e artesãos) unidas por laços de parentesco e território que trabalhavam a terra e formavam a base militar e produtiva."
        },
        "gabarito": "e",
        "resolucao": "O calpulli era a unidade básica da comunidade asteca: grupos de famílias aparentadas com usufruto comunitário de terras agrícolas, responsáveis pelo cultivo, tributos e composição da infantaria das tropas imperiais."
    })

    # Q26 -> A
    questions.append({
        "num": 26,
        "habilidade": "EM13CHS204",
        "dificuldade": "intermediario",
        "objeto": "chinampas-beneficios-microclima-agroecologia",
        "enunciado": "Além da fertilidade do lodo lacustre, as chinampas astecas proporcionavam vantagens térmicas e hídricas excepcionais para a produção agrícola porque:",
        "opts": {
            "a": "A água que circulava pelos canais laterais hidratava continuamente as raízes por capilaridade e reduzia as oscilações térmicas, protegendo mudas contra geadas noturnas.",
            "b": "O vapor d'água aquecido artificialmente por caldeiras de ferro mantinha as folhas aquecidas durante tempestades tropicais de verão.",
            "c": "A água salobra do lago Texcoco impedia a aproximação de aves e insetos polinizadores sem necessidade de pesticidas químicos.",
            "d": "A camada de folhas de manguezal afastava mamíferos carnívoros e dispensava a semeadura anual de grãos de milho e feijão.",
            "e": "O vento seco do altiplano desidratava os frutos nos próprios ramos, facilitando o empacotamento em sacos de linho exportáveis."
        },
        "gabarito": "a",
        "resolucao": "As chinampas aproveitavam a porosidade do leito e a massa hídrica do lago: a umidade chegava às raízes por infiltração lateral (sem irrigação manual) e a grande quantidade de água amortecia as variações de temperatura, evitando danos de geadas."
    })

    # Q27 -> B
    questions.append({
        "num": 27,
        "habilidade": "EM13CHS104",
        "dificuldade": "intermediario",
        "objeto": "ayllu-reciprocidade-ayni-minka",
        "enunciado": "A estrutura comunitária básica do mundo andino, anterior aos próprios incas e incorporada por eles na administração imperial, era o *ayllu*. No interior do ayllu, as relações sociais baseavam-se no princípio da:",
        "opts": {
            "a": "Concorrência mercantil capitalista sem freios com leilão de terras ao maior lance em moedas de ouro.",
            "b": "Reciprocidade e ajuda mútua familiar (*ayni*) e no trabalho coletivo em obras comunitárias (*minka*), sob a liderança do *curaca*.",
            "c": "Herança individual por testamento cartorial registrado em língua latina perante sacerdotes franciscanos.",
            "d": "Cobrança de juros compostos sobre sementes de batata emprestadas entre parentes consanguíneos.",
            "e": "Servidão perpétua onde toda a produção familiar devia ser compulsoriamente entregue ao imperador sem sobras."
        },
        "gabarito": "b",
        "resolucao": "O ayllu operava sob a ética da reciprocidade: as famílias ajudavam-se mutuamente em tarefas rotineiras (ayni) e trabalhavam juntas em obras coletivas de interesse da aldeia (minka), sob coordenação do curaca."
    })

    # Q28 -> C
    questions.append({
        "num": 28,
        "habilidade": "EM13CHS204",
        "dificuldade": "intermediario",
        "objeto": "andenes-controle-vertical-andares-ecologicos",
        "enunciado": "O conceito de 'controle vertical de andares ecológicos', desenvolvido pelo antropólogo John Murra para explicar a economia andina, demonstra como as sociedades andinas e os incas:",
        "opts": {
            "a": "Plantavam uma única variedade de cereal em toda a extensão do império para facilitar a tributação centralizada.",
            "b": "Desprezavam as terras baixas e litorâneas por considerá-las impróprias para a sobrevivência de homens livres.",
            "c": "Aproveitavam diferentes altitudes da cordilheira para cultivar alimentos complementares: milho nas partes baixas, tubérculos nas médias e pastoreio de lhamas nas punas altas.",
            "d": "Destruíam as encostas com escavações em busca exclusiva de pedras preciosas para exportação ultramarina.",
            "e": "Obrigavam todas as famílias a mudar de casa anualmente para que nenhuma se afeiçoasse ao relevo montanhoso."
        },
        "gabarito": "c",
        "resolucao": "O controle vertical de andares ecológicos permitia a uma mesma comunidade ou império obter variedade alimentar explorando microclimas em diferentes altitudes da cordilheira: milho em áreas temperadas mais baixas, batata e quinua nas encostas médias e rebanhos de camelídeos nas altas estepes."
    })

    # Q29 -> D
    questions.append({
        "num": 29,
        "habilidade": "EM13CHS102",
        "dificuldade": "intermediario",
        "objeto": "quipus-leitura-posicional-decimal",
        "enunciado": "Os *quipus* incas surpreendem pela sua precisão contábil e capacidade de armazenamento de informações. A leitura de um quipu dependia de regras formais específicas, entre as quais se incluía:",
        "opts": {
            "a": "A medição do peso físico da corda principal em balanças de dois pratos de bronze fundido.",
            "b": "O contato com tintas aromáticas cujo perfume variava conforme a data de plantio das mudas de milho.",
            "c": "O toque musical das contas de vidro importadas da Índia que batiam umas nas outras com o sopro do vento.",
            "d": "A análise da cor das fibras, da espessura dos cordões pendentes e da posição vertical dos nós, que representavam unidades, dezenas, centenas e milhares.",
            "e": "O deciframento de letras hebraicas gravadas com punções de ferro nas pontas de cada linha de algodão."
        },
        "gabarito": "d",
        "resolucao": "O quipu funcionava em base decimal: a posição dos nós (unidades na ponta, dezenas no meio, centenas mais acima e milhares no topo), combinada com as cores dos cordões, indicava categorias precisas de censos, tributos e mantimentos."
    })

    # Q30 -> E
    questions.append({
        "num": 30,
        "habilidade": "EM13CHS104",
        "dificuldade": "intermediario",
        "objeto": "redistribuicao-estatal-inca-qollqas",
        "enunciado": "No modelo de administração incaica, a tributação cobrada pela *mita* não visava apenas ao enriquecimento pessoal do soberano, mas cumpria uma função estatal redistributiva garantida por meio dos:",
        "opts": {
            "a": "Bancos centrais autônomos que emitiam notas de crédito para comerciantes locais em Cusco.",
            "b": "Consulados diplomáticos estrangeiros que vendiam alimentos a juros reduzidos para nobres.",
            "c": "Sistemas de rifas semanais organizadas nas praças públicas para doação de tecidos finos.",
            "d": "Cartões de racionamento impressos em pergaminho vegetal distribuídos a cada início de estação.",
            "e": "Armazéns públicos estatais (*qollqas*), onde o excedente de grãos e roupas era estocado para socorrer aldeias em épocas de secas ou terremotos."
        },
        "gabarito": "e",
        "resolucao": "O excedente produtivo recolhido pelo Estado inca era armazenado em galpões estrategicamente distribuídos (qollqas) ao longo das estradas imperiais, usados para sustentar o exército, a burocracia e assistir populações atingidas por secas ou geadas."
    })

    # Q31 -> A
    questions.append({
        "num": 31,
        "habilidade": "EM13CHS104",
        "dificuldade": "intermediario",
        "objeto": "povos-tupi-litoral-agricultura-coivara",
        "enunciado": "Os povos do tronco Tupi-Guarani que habitavam a costa atlântica praticavam a agricultura itinerante, conhecida como técnica da coivara. Essa prática agrícola consistia em:",
        "opts": {
            "a": "Derrubada e queima controlada de uma clareira na mata para cultivo de milho e mandioca, mudando de área após alguns anos para permitir a regeneração natural da floresta.",
            "b": "Despejo contínuo de adubos fosfatados industriais no leito de lagoas litorâneas para produção em larga escala de arroz irrigado.",
            "c": "Construção de aquedutos de alvenaria com canos de chumbo importados de centros mercantis europeus.",
            "d": "Abertura de crateras profundas na terra para depósito de minérios de ferro e calcário agrícola.",
            "e": "Plantação de mudas de videira e oliveiras trazidas por mercadores genoveses antes da chegada de Cabral."
        },
        "gabarito": "a",
        "resolucao": "A coivara envolvia o corte e queima controlada da mata para abrir roças férteis temporárias. Quando o solo dava sinais de esgotamento após poucos anos, a área era deixada em pousio para a mata se regenerar, abrindo-se nova clareira em outro ponto."
    })

    # Q32 -> B
    questions.append({
        "num": 32,
        "habilidade": "EM13CHS104",
        "dificuldade": "intermediario",
        "objeto": "tronco-macro-je-caracteristicas",
        "enunciado": "Diferentemente dos grupos tupi-guaranis do litoral, as populações associadas ao tronco linguístico Macro-Jê ocupavam preponderantemente o planalto central e os cerrados brasileiros. Em suas características socioculturais, destacavam-se:",
        "opts": {
            "a": "A navegação exclusiva em caravelas de grande porte com canhões de ferro para controle das enseadas marinhas.",
            "b": "Uma maior mobilidade espacial com ciclos sazonais de caça, coleta e horticultura, e aldeias circulares com malocas ao redor de uma praça central.",
            "c": "A subordinação religiosa direta a pontífices residentes em mosteiros de pedra construídos na serra do Mar.",
            "d": "A total ausência de rituais religiosos ou crenças em seres espirituais ligados ao reino animal.",
            "e": "O isolamento estrito em cavernas profundas durante todas as épocas do ano sem praticar caça ou corridas de tora."
        },
        "gabarito": "b",
        "resolucao": "Os povos Macro-Jê (como Xavantes e Kayapós) habitavam o interior, praticavam horticultura combinada com ampla mobilidade de caça e coleta sazonal, vivendo em aldeias circulares organizadas em torno de metades clânicas e praças centrais de ritos e corridas rituais de tora."
    })

    # Q33 -> C
    questions.append({
        "num": 33,
        "habilidade": "EM13CHS204",
        "dificuldade": "intermediario",
        "objeto": "ceramica-marajoara-tapajos-amazonia",
        "enunciado": "A arqueologia amazônica revela que, antes de 1500, a região do estuário do rio Amazonas e do baixo Tapajós abrigou sociedades complexas que desenvolveram:",
        "opts": {
            "a": "Moedas de papel celulósico com marcas d'água impressas em prensas mecânicas com tipos móveis.",
            "b": "Ferrovias e veículos automotores para transporte rápido de toras de madeira até o oceano Atlântico.",
            "c": "Tradições cerâmicas de refinada sofisticação estética e técnica (como a cerâmica Marajoara e Tapajônica), aterros artificiais (*tesos*) e vilas densas.",
            "d": "Muralhas de concreto armado semelhantes às fortificações erguidas na muralha da China.",
            "e": "Sistemas de criação intensiva de bovinos de corte em pastagens plantadas com capim importado."
        },
        "gabarito": "c",
        "resolucao": "As culturas Marajoara e Tapajônica deixaram extraordinárias peças de cerâmica polícroma funerária e cerimonial, além de montículos artificiais (tesos) para habitação acima do nível das cheias, provando a complexidade urbana pré-cabralina na Amazônia."
    })

    # Q34 -> D
    questions.append({
        "num": 34,
        "habilidade": "EM13CHS104",
        "dificuldade": "intermediario",
        "objeto": "politica-tupi-lideranca-oratoria",
        "enunciado": "O antropólogo Pierre Clastres, em sua célebre obra *A Sociedade contra o Estado*, examinou a natureza do poder nas sociedades indígenas sul-americanas (como os Tupis e Guaranis), concluindo que:",
        "opts": {
            "a": "O chefe indígena possuía o monopólio legal da violência armada, podendo executar qualquer morador sem justificativa.",
            "b": "As aldeias indígenas eram monarquias despóticas onde as famílias dos chefes acumulavam toda a riqueza em palácios.",
            "c": "A liderança tribal era exercida por oficiais militares que obedeciam cegamente a ordens de imperadores andinos.",
            "d": "A chefia indígena não dispunha de poder de coerção ou mando; o cacique era um mediador de paz e um orador persuasivo cuja autoridade dependia da generosidade e do exemplo.",
            "e": "As decisões políticas eram impostas por polícias secretas armadas que reprimiam assembleias comunitárias de anciãos."
        },
        "gabarito": "d",
        "resolucao": "Pierre Clastres demonstrou que as sociedades indígenas sul-americanas eram 'sociedades contra o Estado': impediam o surgimento de um poder coercitivo separado; o líder não dava ordens autoritárias, exercendo influência pela oratória, prestígio moral e doações generosas."
    })

    # Q35 -> E
    questions.append({
        "num": 35,
        "habilidade": "EM13CHS601",
        "dificuldade": "intermediario",
        "objeto": "perspectivismo-amerindio-antropologia",
        "enunciado": "A teoria do 'perspectivismo ameríndio', formulada pelo antropólogo brasileiro Eduardo Viveiros de Castro a partir do estudo de cosmologias indígenas, propõe compreender que:",
        "opts": {
            "a": "Os povos originários viam a natureza como um recurso financeiro inanimado que devia ser explorado até a exaustão para gerar lucro.",
            "b": "Os indígenas acreditavam que apenas os animais carnívoros possuíam almas e que os seres humanos eram máquinas biológicas.",
            "c": "A religião indígena era uma cópia simplificada e imperfeita dos dogmas do cristianismo tridentino europeu.",
            "d": "Todas as tribos consideravam que a escrita alfabética europeia era a única ponte de comunicação com divindades do céu.",
            "e": "Nas cosmologias ameríndias, humanos, animais e espíritos compartilham uma humanidade de base, vendo a si mesmos como humanos e percebendo os outros seres a partir de pontos de vista corporais distintos."
        },
        "gabarito": "e",
        "resolucao": "O perspectivismo ameríndio de Viveiros de Castro inverte a divisão ocidental tradicional (uma só natureza e muitas culturas): no pensamento indígena há uma só cultura cósmica comum a humanos e animais (ambos são pessoas em sua essência espiritual), mas múltiplas naturezas corporais que definem pontos de vista diferentes."
    })

    # Q36 -> A
    questions.append({
        "num": 36,
        "habilidade": "EM13CHS204",
        "dificuldade": "intermediario",
        "objeto": "domesticacao-vegetais-amerindios",
        "enunciado": "A domesticação e o melhoramento genético de espécies vegetais realizados pelos povos ameríndios ao longo de milênios transformaram profundamente os hábitos alimentares globais. Entre as plantas nativas cultivadas nas Américas antes de 1492, incluem-se:",
        "opts": {
            "a": "Milho, batata, mandioca, cacau, feijão, tomate, amendoim e abacaxi.",
            "b": "Trigo, cevada, aveia, centeio, cana-de-açúcar e café arábica.",
            "c": "Arroz asiático, lentilha, grão-de-bico, azeitona e videira.",
            "d": "Maçã reineta, pera rocha, pêssego oriental e cereja europeia.",
            "e": "Soja transgênica, canola industrial, beterraba açucareira e linho têxtil."
        },
        "gabarito": "a",
        "resolucao": "As plantas domesticadas e selecionadas pelos povos ameríndios revolucionaram a alimentação humana: o milho (Mesoamérica), a batata (Andes), a mandioca (América do Sul tropical), além de cacau, tomate, feijão, abóbora e amendoim."
    })

    # Q37 -> B
    questions.append({
        "num": 37,
        "habilidade": "EM13CHS102",
        "dificuldade": "intermediario",
        "objeto": "engenharia-antissismica-inca",
        "enunciado": "A arquitetura monumental inca em pedra talhada, visível em fortalezas e santuários como Sacsayhuamán e Machu Picchu, é internacionalmente reconhecida pela sua avançada tecnologia antissísmica, baseada em:",
        "opts": {
            "a": "Uso abundante de cimento armado e vigas de ferro maciço fundido importadas da Europa renascentista.",
            "b": "Encaixes poligonais perfeitos de grandes blocos de pedra talhada sem uso de argamassa, que absorvem tremores de terra e evitam o colapso dos edifícios.",
            "c": "Construção de prédios inteiramente suspensos por balões de ar quente ancorados em cabos de fibra vegetal.",
            "d": "Fundação de templos sobre camadas de borracha elástica extraída das seringueiras da foz do rio Amazonas.",
            "e": "Emprego de paredes finas de gesso e madeira de balsa que se esfarelam sem machucar os moradores em abalos."
        },
        "gabarito": "b",
        "resolucao": "A arquitetura inca em cantaria encaixava blocos ciclópicos com precisão milimétrica sem cimento ou argamassa. Em terremotos, as pedras movem-se levemente absorvendo a energia sísmica e voltam ao lugar sem ruir, ao contrário das construções coloniais rígidas com argamassa."
    })

    # Q38 -> C
    questions.append({
        "num": 38,
        "habilidade": "EM13CHS601",
        "dificuldade": "intermediario",
        "objeto": "relato-hans-staden-antropofagia-critica",
        "enunciado": "O relato do mercenário alemão Hans Staden, que esteve cativo entre os Tupinambás no século XVI e publicou *Duas Viagens ao Brasil*, deve ser analisado criticamente pelo historiador porque:",
        "opts": {
            "a": "Comprova de forma neutra e científica que os indígenas comiam carne humana por mera preferência gastronômica diária.",
            "b": "Foi redigido por um padre jesuíta que nunca pisou no continente americano e inventou todos os diálogos em latim.",
            "c": "Embora traga valiosos registros etnográficos de época, foi filtrado pelo olhar eurocêntrico e sensacionalista do autor para chocar leitores europeus e justificar a colonização.",
            "d": "Reflete um manifesto de apoio incondicional à soberania territorial da confederação dos Tamoios contra Portugal.",
            "e": "Trata-se de uma tradução integral de canções de guerra tupis sem qualquer intervenção ou comentário de Staden."
        },
        "gabarito": "c",
        "resolucao": "O livro de Hans Staden (1557) é uma fonte primária fundamental, mas marcada pelas visões religiosas e sensacionalistas do autor e de seus editores em Frankfurt, que ressaltavam o 'horror' canibal para justificar a conquista e a escravização dos nativos."
    })

    # Q39 -> D
    questions.append({
        "num": 39,
        "habilidade": "EM13CHS104",
        "dificuldade": "intermediario",
        "objeto": "arqueologia-alto-xingu-heckenberger",
        "enunciado": "As pesquisas arqueológicas lideradas por Michael Heckenberger no Alto Xingu (Mato Grosso) revelaram um padrão de ocupação pré-colonial surpreendente, caracterizado por:",
        "opts": {
            "a": "Ausência completa de qualquer vestígio de assentamento sedentário na região antes da fundação de Brasília em 1960.",
            "b": "Grandes pirâmides de mármore branco com câmaras funerárias subterrâneas dedicadas a reis maias fugitivos.",
            "c": "Cidades subterrâneas escavadas em rochas calcárias com canais de esgoto revestidos de cerâmica esmaltada.",
            "d": "Redes de aldeias fortificadas interligadas por largas estradas planejadas, fossos defensivos e manejo agroflorestal, formando um tipo de urbanismo de baixa densidade.",
            "e": "Colônias industriais britânicas que extraíam ouro de aluvião com operários assalariados no século XIV."
        },
        "gabarito": "d",
        "resolucao": "Heckenberger identificou no Alto Xingu complexas redes de cidades-jardim pré-coloniais interligadas por estradas retilíneas, praças cerimoniais e valas defensivas, comprovando uma sofisticada engenharia de paisagem e alta densidade demográfica na Amazônia meridional."
    })

    # Q40 -> E
    questions.append({
        "num": 40,
        "habilidade": "EM13CHS601",
        "dificuldade": "intermediario",
        "objeto": "lei-11645-ensino-historia-indigena",
        "enunciado": "A Lei Federal nº 11.645/2008 estabeleceu a obrigatoriedade do ensino da História e Cultura dos Povos Indígenas na educação básica brasileira. No tocante aos povos originários, o objetivo pedagógico e cidadão dessa legislação é:",
        "opts": {
            "a": "Ensinar que as civilizações ameríndias eram inferiores às monarquias europeias e necessitavam de tutela colonial permanente.",
            "b": "Exigir que todos os estudantes brasileiros aprendam obrigatoriamente a caçar animais silvestres com arcos e flechas nas florestas.",
            "c": "Eliminar o estudo de qualquer acontecimento ocorrido na Europa ou na Ásia para concentrar o currículo apenas no período colonial.",
            "d": "Provar que os povos indígenas desapareceram após 1500 e hoje existem apenas como peças de exibição em museus de arqueologia.",
            "e": "Superar visões preconceituosas e eurocêntricas, reconhecendo o protagonismo histórico, as contribuições culturais e a luta contemporânea dos povos originários."
        },
        "gabarito": "e",
        "resolucao": "A Lei 11.645/2008 visa romper com o apagamento e os estereótipos sobre os povos indígenas, resgatando seu protagonismo, suas realizações civilizatórias milenares e suas lutas contemporâneas por território, cidadania e respeito cultural."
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
        "objeto": "comparacao-maias-astecas-incas-estruturas",
        "enunciado": "Analise comparativamente as estruturas sociopolíticas e produtivas das três grandes civilizações pré-colombianas: os maias clássicos na Mesoamérica tropical, os astecas no planalto central mexicano e os incas na cordilheira andina. Sobre as distinções estruturais entre essas sociedades, assinale a alternativa correta:",
        "opts": {
            "a": "Enquanto os maias estruturaram-se em cidades-estados independentes sem centralização unificada, os astecas ergueram uma confederação tributária sobre povos dominados e os incas edificaram um Estado centralizado teocrático baseado na mita e no ayllu.",
            "b": "Os incas desconheciam a agricultura em montanhas e dependiam exclusivamente de feiras litorâneas, ao passo que os maias e astecas fundaram dinastias unificadas hereditárias em capitais insulares.",
            "c": "Astecas e incas constituíram monarquias que dispensavam tributação ou trabalho comunitário, enquanto os maias organizaram um império continental militarmente unificado de Cusco à península de Iucatã.",
            "d": "As três civilizações compartilhavam o mesmo sistema de escrita logofonética e o mesmo calendário solar de 365 dias sem nenhuma diferenciação linguística ou regional.",
            "e": "Os maias foram a única civilização pré-colombiana que desconhecia o cultivo do milho e do feijão, dependendo unicamente de pastoreio de camelídeos em áreas pantanosas."
        },
        "gabarito": "a",
        "resolucao_etapas": [
            "Comparar a tipologia política das três civilizações: os maias organizavam-se em cidades-estados autônomas e descentralizadas (como Tikal e Palenque); os astecas conformaram uma confederação guerreira em Tenochtitlán que submetia povos vassalos por meio de tributos compulsórios.",
            "Analisar o modelo inca no Tawantinsuyu, caracterizado pela centralização teocrática na figura do Sapa Inca, mobilizando a mão de obra das aldeias (ayllus) por meio da mita e redistribuindo excedentes.",
            "Concluir que a alternativa A sintetiza com precisão historiográfica as diferentes formas de organização institucional e produtiva dessas civilizações, validando-a integralmente."
        ]
    })

    # Q42 -> B
    questions.append({
        "num": 42,
        "habilidade": "EM13CHS204",
        "dificuldade": "dificil",
        "objeto": "agroecologia-adaptacao-ecologica-asteca-inca",
        "enunciado": "Tanto o sistema de chinampas asteca no lago Texcoco quanto o sistema de andenes inca na cordilheira dos Andes representaram respostas originais e sofisticadas de engenharia agrícola a condicionantes ambientais desafiadores. Ao avaliar o impacto tecnológico dessas soluções pré-colombianas, constata-se que:",
        "opts": {
            "a": "Ambos os sistemas provocaram a salinização imediata dos solos e o esvaziamento populacional precoce dos dois impérios antes da invasão europeia.",
            "b": "As chinampas maximizaram a fertilidade orgânica e a umidade constante em meio lacustre, enquanto os andenes estabilizaram encostas íngremes e exploraram microclimas em diferentes altitudes através de canais de degelo.",
            "c": "Os andenes incas dependiam de bombas mecânicas movidas a vapor d'água, enquanto as chinampas astecas exigiam arados de tração puxados por manadas de cavalos selvagens.",
            "d": "Essas soluções decorreram da imitação de manuais agrícolas redigidos na Mesopotâmia antiga trazidos por navegadores vikings através do oceano Pacífico.",
            "e": "O modelo inca limitou a dieta andina ao cultivo do trigo mourisco, enquanto o sistema mexicano concentrou-se apenas na extração mineral de salitre para pólvora."
        },
        "gabarito": "b",
        "resolucao_etapas": [
            "Identificar as características ambientais específicas: o vale lacustre do México para os astecas e o relevo montanhoso acidentado com declives e variações de altitude para os incas.",
            "Examinar a tecnologia das chinampas (ilhas artificiais com lodo lacustre fértil e irrigação lateral constante) e dos andenes (terraços de pedra com cascalho que freavam a erosão e exploravam diferentes andares ecológicos).",
            "Confirmar que ambas as tecnologias demonstram profundo conhecimento ecológico e capacidade de sustentação de densas populações em ecossistemas difíceis, validando a alternativa B."
        ]
    })

    # Q43 -> C
    questions.append({
        "num": 43,
        "habilidade": "EM13CHS102",
        "dificuldade": "dificil",
        "objeto": "quipus-mnemonica-registro-sem-alfabeto",
        "enunciado": "A ausência de um alfabeto gráfico de caracteres fonéticos no Império Inca levou cronistas coloniais a afirmarem incorretamente que o Tawantinsuyu era uma sociedade desprovida de história ou memória administrativa. A moderna etno-história refuta essa tese eurocêntrica ao comprovar que os *quipus*:",
        "opts": {
            "a": "Eram simples instrumentos infantis de brinquedo sem qualquer conexão com dados do império ou das aldeias.",
            "b": "Foram copiados de alfabetos latinos gravados em sinos de igrejas construídas por ordens religiosas na costa caribenha.",
            "c": "Constituíam um complexo sistema tridimensional de registro mnemônico e decimal capaz de codificar censos, tributos, estoques e narrativas cronológicas dinásticas.",
            "d": "Serviam apenas como armas perfurantes utilizadas pela guarda pessoal do imperador em desfiles militares.",
            "e": "Tinham seu uso restrito a pescadores costeiros para marcar a quantidade de caranguejos capturados na maré baixa."
        },
        "gabarito": "c",
        "resolucao_etapas": [
            "Desconstruir o preconceito grafocêntrico de que apenas civilizações com escrita alfabética em papel possuem registro histórico e rigor contábil.",
            "Examinar a estrutura dos quipus: fios com nós organizados em posições decimais de unidades a milhares, cores representativas de diferentes categorias e ordens de cordões primários e subsidiários decodificados por especialistas (quipucamayocs).",
            "Reconhecer que os quipus permitiram a gestão precisa de um território de mais de 4.000 km de extensão e a preservação de narrativas dinásticas, confirmando a alternativa C."
        ]
    })

    # Q44 -> D
    questions.append({
        "num": 44,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "cosmologia-sacrificio-asteca-poder-religiao",
        "enunciado": "Ao analisar os rituais de sacrifício humano astecas, o antropólogo Tzvetan Todorov e o historiador Miguel León-Portilla advertem contra a simplificação moralizante do colonizador espanhol. A prática dos sacrifícios em Tenochtitlán articulava dimensões religiosas e políticas indissociáveis porque:",
        "opts": {
            "a": "Os sacerdotes mexicas aplicavam sentenças apenas a cidadãos nobres para garantir a ascensão democrática de camponeses sem terras.",
            "b": "O ritual atendia a exigências médicas de combate a epidemias de varíola introduzidas séculos antes por mercadores chineses.",
            "c": "O sacrifício consistia em uma simulação teatral com sangue artificial de cochonilha sem qualquer dano físico aos combatentes.",
            "d": "Garantia a manutenção cosmológica da energia do Sol e, simultaneamente, operava como demonstração ritual de poder intimidatório e controle militar sobre os povos tributários.",
            "e": "Os astecas acreditavam que as divindades solares puniriam com secas qualquer comunidade que utilizasse milho em suas refeições diárias."
        },
        "gabarito": "d",
        "resolucao_etapas": [
            "Compreender a cosmovisão mexica: a convicção de que o Sol (Huitzilopochtli) necessitava de sangue humano para vencer as forças da noite e preservar a existência do cosmos.",
            "Articular o fundamento religioso com a política imperial da Tríplice Aliança: as 'guerras floridas' e os sacrifícios no alto do Templo Maior funcionavam como encenação pública de terror e intimidação contra cidades tributárias recalcitrantes.",
            "Confirmar que a articulação entre manutenção do cosmos e coerção geopolítica explica a centralidade dos rituais na ordem mexica, validando a alternativa D."
        ]
    })

    # Q45 -> E
    questions.append({
        "num": 45,
        "habilidade": "EM13CHS104",
        "dificuldade": "dificil",
        "objeto": "tributacao-mita-andina-vs-exploracao-colonial",
        "enunciado": "Após a conquista espanhola do Peru no século XVI, os colonizadores mantiveram a instituição da *mita*, mas transformaram radicalmente sua natureza funcional. A diferença estrutural entre a mita no Império Inca e a mita colonial espanhola reside no fato de que:",
        "opts": {
            "a": "A mita inca era remunerada em coroas de ouro depositadas em bancos suíços, enquanto a mita colonial ocorria de forma estritamente voluntária e sem acidentes.",
            "b": "A mita colonial reduziu as jornadas de trabalho nas minas para quatro horas semanais sob fiscalização de médicos sanitaristas.",
            "c": "A mita inca servia unicamente para a produção de artefatos têxteis de luxo, enquanto a mita espanhola aboliu o trabalho compulsório na mineração.",
            "d": "A mita espanhola respeitava os ritos comunitários do ayllu e distribuía metade da prata extraída em Potosí diretamente às viúvas indígenas.",
            "e": "No Tawantinsuyu, a mita era rotativa, integrada a laços de reciprocidade e gerava estoques para apoio comunitário; na ordem colonial, transformou-se em extorsão mortal e desregulada nas minas de prata de Potosí sem contrapartida protetiva."
        },
        "gabarito": "e",
        "resolucao_etapas": [
            "Analisar o funcionamento da mita sob o império inca: prestação rotativa de trabalho que gerava bens armazenados em qollqas públicas para abastecer as próprias comunidades em crises.",
            "Examinar a apropriação colonial espanhola (mita de Potosí e Huancavelica): a rotatividade foi desrespeitada, a taxa de mortalidade por contaminação de mercúrio e desabamentos explodiu e a riqueza gerada foi canalizada exclusivamente para a Coroa espanhola e mineradores privados.",
            "Concluir que a colonização deformou uma relação tradicional de reciprocidade compulsória em brutal mecanismo de extorsão e genocídio indígena, confirmando a alternativa E."
        ]
    })

    # Q46 -> A
    questions.append({
        "num": 46,
        "habilidade": "EM13CHS204",
        "dificuldade": "dificil",
        "objeto": "arqueologia-amazonia-terra-preta-antropogenica",
        "enunciado": "As descobertas arqueológicas e edafológicas na Amazônia Central (conduzidas por pesquisadores como Eduardo Neves) modificaram o paradigma que retratava a floresta tropical como um 'falso paraíso' de solos naturalmente pobres que impediria o surgimento de sociedades densas. A presença das 'terras pretas de índio' demonstra que:",
        "opts": {
            "a": "As populações amazônicas ancestrais alteraram ativamente a paisagem, criando solos de altíssima e prolongada fertilidade através do acúmulo contínuo de biomassa, cinzas, carvão vegetal e fragmentos de cerâmica ao longo de séculos.",
            "b": "A floresta foi plantada por companhias agropecuárias europeias no século XIX utilizando tratores agrícolas modernos.",
            "c": "A bacia do rio Amazonas permaneceu inabitada até que expedições bandeirantes paulistas construíssem vilas de colonos no interior.",
            "d": "Os solos amazônicos eram formados por lavas vulcânicas recentes expelidas por vulcões da serra do Cachimbo.",
            "e": "Os povos originários praticavam desmatamento extensivo e predatório com queima total da cobertura florestal sem reflorestamento."
        },
        "gabarito": "a",
        "resolucao_etapas": [
            "Relembrar a tese determinista antiga (Betty Meggers), que sustentava que a Amazônia era um ambiente impróprio para assentamentos complexos por causa da acidez e pobreza natural do solo.",
            "Apresentar a revisão arqueológica contemporânea: a 'terra preta de índio' é antrópica (criada pela ação humana continuada), rica em nutrientes estáveis, gerada pelo manejo e descarte orgânico de aldeias sedentárias milenares.",
            "Confirmar que a Amazônia era densamente habitada e fruto de florestamento e manejo sustentável humano, validando a alternativa A."
        ]
    })

    # Q47 -> B
    questions.append({
        "num": 47,
        "habilidade": "EM13CHS104",
        "dificuldade": "dificil",
        "objeto": "tupis-sociedade-sem-classes-parentesco",
        "enunciado": "A organização social das aldeias tupinambás na costa brasileira no século XVI assentava-se em laços de parentesco e reciprocidade, caracterizada pela ausência de instituições coercitivas permanentes. Sobre a dinâmica de poder e cooperação nessas comunidades, avalie a proposição correta:",
        "opts": {
            "a": "As mulheres exerciam o comando militar exclusivo das tropas e proibiam que homens participassem de ritos de cura nos terreiros.",
            "b": "A solidariedade comunal impedia a acumulação privada de bens materiais perecíveis; o prestígio social derivava da bravura na guerra, da generosidade na distribuição de dádivas e da elocuência nas assembleias coletivas.",
            "c": "Os chefes guerreiros cobravam aluguéis mensais em sementes de milho dos habitantes que ocupavam as extremidades das malocas.",
            "d": "A divisão de tarefas fundamentava-se na compra de escravizados africanos transladados em navios comerciais negreiros no período pré-cabralino.",
            "e": "O casamento entre membros de diferentes aldeias era expressamente proibido por mandados judiciais expedidos pelo pajé mor."
        },
        "gabarito": "b",
        "resolucao_etapas": [
            "Compreender a estrutura social dos povos Tupi: ausência de propriedade privada de terras ou meios de produção e inexistência de divisão da sociedade em classes antagônicas exploradas.",
            "Identificar as fontes de autoridade moral do cacique e do guerreiro: a coragem no combate para vingar ancestrais, a oratória fluente nas deliberações comuns e a renúncia à acumulação de excedentes através da partilha generosa com a comunidade.",
            "Reconhecer que o poder residia na comunidade e nas redes de parentesco, validando a proposição B."
        ]
    })

    # Q48 -> C
    questions.append({
        "num": 48,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "antropofagia-vinganca-metafisica-tupinamba",
        "enunciado": "A antropologia contemporânea (com estudos de Manuela Carneiro da Cunha e Eduardo Viveiros de Castro) desfez a visão colonial que reduzia a antropofagia tupinambá a um ato de barbárie ou crueldade bestial. Essa prática integrava uma complexa metafísica da alteridade e da vingança que consistia em:",
        "opts": {
            "a": "Eliminar de forma higiênica os corpos de soldados espanhóis derrotados em emboscadas navais na baía de Guanabara.",
            "b": "Suprir a carência calórica decorrente da completa inexistência de peixes e mandioca no ecossistema litorâneo da Mata Atlântica.",
            "c": "Consumir ritualmente o inimigo honrado que combateu com bravura, incorporando sua força e perpetuando a memória da linhagem guerreira em um ciclo infinito de vinganças necessárias à identidade social.",
            "d": "Comemorar a chegada de comerciantes franceses e assinar tratados de concessão mineral no interior das minas gerais.",
            "e": "Cumprir prescrições litúrgicas do calendário gregoriano ditadas por padres franciscanos que habitavam aldeamentos costeiros."
        },
        "gabarito": "c",
        "resolucao_etapas": [
            "Superar as leituras eurocêntricas e sensacionalistas sobre o canibalismo ritual indígena.",
            "Analisar o ritual antropofágico: o cativo era tratado com honra, recebia alimentos e laços familiares temporários na aldeia; na execução ritual em praça pública, a ingestão de sua carne simbolizava a vingança sagrada dos guerreiros mortos e a absorção de sua bravura e linhagem.",
            "Concluir que a guerra e a antropofagia eram o motor central da reprodução social e da memória coletiva tupi, validando a alternativa C."
        ]
    })

    # Q49 -> D
    questions.append({
        "num": 49,
        "habilidade": "EM13CHS204",
        "dificuldade": "dificil",
        "objeto": "biotecnologia-indigena-mandioca-brava-tipiti",
        "enunciado": "A domesticação da mandioca-brava (*Manihot esculenta*) pelos povos originários da América do Sul constituiu uma conquista biotecnológica notável da agronomia indígena. O desafio químico e técnico superado pelas mulheres ameríndias envolveu:",
        "opts": {
            "a": "A adição de mercúrio metálico em tanques de decantação para neutralizar bactérias anaeróbias presentes na casca da raiz.",
            "b": "A fervura prolongada em caldeirões de ferro fundido alimentados por carvão de pedra importado de ilhas caribenhas.",
            "c": "A exposição da raiz a radiações solares concentradas por meio de lentes esféricas de vidro sopradas em fornos de cerâmica.",
            "d": "O processamento mecânico de compressão no tipiti para extração do ácido cianídrico tóxico solúvel em água, seguido de torrefação contínua para eliminar resíduos voláteis e produzir farinha estável.",
            "e": "A mistura da polpa ralada com cinzas de salitre para fabricação de explosivos defensivos contra frotas de caravelas."
        },
        "gabarito": "d",
        "resolucao_etapas": [
            "Compreender a toxicidade biológica da mandioca-brava: presença de glicosídeos cianogênicos que liberam ácido cianídrico letal se consumidos in natura.",
            "Identificar as etapas da engenhosa tecnologia originária: ralar a raiz para quebrar as células vegetais, comprimir a massa no cesto de palha elástica (tipiti) para extrair o líquido venenoso (manipueira) e submeter a farinha ao calor do forno para volatilizar qualquer traço residual de ácido.",
            "Reconhecer que esse processo transformou uma raiz altamente tóxica na principal base calórica de todo o continente sul-americano, confirmando a alternativa D."
        ]
    })

    # Q50 -> E
    questions.append({
        "num": 50,
        "habilidade": "EM13CHS102",
        "dificuldade": "dificil",
        "objeto": "comparacao-escrita-maia-vs-quipus-incas",
        "enunciado": "Ao comparar os sistemas de registro e comunicação das civilizações pré-colombianas, observa-se que, enquanto os maias desenvolveram uma sofisticada escrita logofonética gravada em pedra e códices, os incas consolidaram o sistema de quipus. Do ponto de vista da teoria da história e da antropologia, essa divergência metodológica demonstra que:",
        "opts": {
            "a": "Os maias eram biologicamente mais desenvolvidos e inteligentes do que as populações andinas e brasileiras.",
            "b": "Os incas não possuíam capacidade de pensamento abstrato e dependiam de inspiração de navegadores orientais.",
            "c": "A escrita alfabética europeia era a única tecnologia legítima de comunicação existente nas Américas pré-cabralinas.",
            "d": "Os quipus mostravam-se ineficazes para a contabilidade e provocaram a queda precoce da administração em Cusco.",
            "e": "Diferentes formações sociais concebem dispositivos materiais e semióticos originais para atender às suas necessidades específicas de memória, administração e cosmologia, refutando a tese de uma linha evolutiva unilinear e eurocêntrica."
        },
        "gabarito": "e",
        "resolucao_etapas": [
            "Examinar a diversidade de tecnologias mnemônicas e comunicativas nas Américas: escrita logofonética maia e sistema têxtil-cordel decimal inca.",
            "Superar a premissa colonialista de que toda civilização avançada deve obrigatoriamente produzir escrita alfabética em suporte de celulose para ser reconhecida como civilizada.",
            "Reconhecer que cada sociedade desenvolveu instrumentos sofisticados perfeitamente adaptados aos seus contextos ecológicos e institucionais, confirmando a alternativa E."
        ]
    })

    # Q51 -> A
    questions.append({
        "num": 51,
        "habilidade": "EM13CHS104",
        "dificuldade": "dificil",
        "objeto": "tenochtitlan-hidraulica-salubridade-comparacao-europa",
        "enunciado": "Estudos urbanísticos contemporâneos sobre a Tenochtitlán do início do século XVI revelam que a metrópole mexica possuía padrões de salubridade, mobilidade urbana e gestão hídrica superiores aos de centros urbanos europeus coetâneos como Paris ou Londres. Essa superioridade decorria:",
        "opts": {
            "a": "Da separação entre água doce e salobra por diques reguladores, aquedutos duplos que garantiam fluxo ininterrupto de água potável e coleta sistemática de lixo e dejetos por equipes públicas diárias.",
            "b": "Do confinamento de todos os animais de carga em estábulos subterrâneos dotados de pisos de azulejo importados da China.",
            "c": "Da pavimentação de todas as vias públicas com asfalto refinado derivado de petróleo extraído no golfo do México.",
            "d": "Da proibição absoluta de feiras comerciais e circulação de canoas no interior dos limites da ilha.",
            "e": "Do uso de redes elétricas movidas por geradores eólicos instalados nas montanhas que cercavam o lago Texcoco."
        },
        "gabarito": "a",
        "resolucao_etapas": [
            "Contextualizar as condições urbanas no século XVI: cidades europeias sofriam com ruas tomadas de lama, ausência de esgotamento e epidemias frequentes de cólera e tifo.",
            "Analisar as obras públicas de Tenochtitlán: o dique de Nezahualcóyotl que separava as águas doces das salobras, os aquedutos de Chapultepec e o sistema diário de varrição e canoas públicas de coleta de lixo.",
            "Concluir que o planejamento hídrico e a higiene urbana astecas expressavam altíssimo nível de engenharia e saúde pública, validando a alternativa A."
        ]
    })

    # Q52 -> B
    questions.append({
        "num": 52,
        "habilidade": "EM13CHS204",
        "dificuldade": "dificil",
        "objeto": "andenes-conservacao-termica-pedras-incas",
        "enunciado": "A eficiência agronômica dos *andenes* incas na alta montanha andina não se limitava à contenção mecânica da erosão provocada pelas chuvas torrenciais. No plano termodinâmico, os muros de pedra desempenhavam um papel ecológico crucial porque:",
        "opts": {
            "a": "Emitiam campos magnéticos que aceleravam a fotossíntese de plantas de trigo durante a noite.",
            "b": "Absorviam calor solar durante o dia e o liberavam lentamente durante as noites glaciais da altitude, evitando o congelamento das raízes dos cultivares.",
            "c": "Refletiam a luz lunar diretamente para o fundo dos vales, dispensando o descanso biológico dos vegetais.",
            "d": "Aqueciam as águas do degelo através de tubulações subterrâneas ligadas a fornalhas de queima de carvão mineral.",
            "e": "Neutralizavam o oxigênio do ar montanhoso para manter as plantas em hibernação constante durante o inverno."
        },
        "gabarito": "b",
        "resolucao_etapas": [
            "Compreender os desafios do cultivo em altitudes elevadas nos Andes: o risco letal das geadas noturnas e variações bruscas de temperatura entre o dia e a noite.",
            "Identificar a função térmica da cantaria de pedra escura dos andenes: atuavam como acumuladores térmicos, retendo calor durante o dia ensolarado e irradiando calor para o solo no período noturno.",
            "Confirmar que essa microclimatização prevenia a morte de tubérculos sensíveis e ampliava o período útil de colheitas, validando a alternativa B."
        ]
    })

    # Q53 -> C
    questions.append({
        "num": 53,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "visão-dos-vencidos-miguel-leon-portilla",
        "enunciado": "Na obra clássica *A Visão dos Vencidos*, o historiador Miguel León-Portilla reuniu relatos e cantos líricos em língua náuatle produzidos pelos próprios astecas durante e após a queda de Tenochtitlán. A incorporação dessas fontes indígenas à historiografia representou uma virada metodológica fundamental por:",
        "opts": {
            "a": "Confirmar que a conquista espanhola foi um processo totalmente pacífico e acolhido com festejos pelas populações nativas.",
            "b": "Invalidar o uso de qualquer documento escrito em alfabeto latino para o estudo da história da América colonial.",
            "c": "Romper a exclusividade das crônicas dos conquistadores europeus (como as cartas de Hernán Cortés), dando a conhecer a dor, a resistência e o trauma dos povos subjugados.",
            "d": "Comprovar que os astecas não possuíam sentimentos poéticos ou percepção crítica a respeito das batalhas travadas.",
            "e": "Demonstrar que a queda do império ocorreu unicamente em decorrência de terremotos e erupções vulcânicas no planalto central."
        },
        "gabarito": "c",
        "resolucao_etapas": [
            "Identificar a tradição historiográfica antiga: a narrativa da conquista era contada quase exclusivamente pela voz dos capitães e cronistas espanhóis vitoriosos (Cortés, Bernal Díaz del Castillo).",
            "Examinar a contribuição de León-Portilla: o resgate dos textos e cantos de luto e resistência preservados em códices e transcrições em náuatle (como os informantes de Sahagún).",
            "Reconhecer que essa virada historiográfica restitui a subjetividade e a dignidade trágica aos vencidos da conquista, validando a alternativa C."
        ]
    })

    # Q54 -> D
    questions.append({
        "num": 54,
        "habilidade": "EM13CHS104",
        "dificuldade": "dificil",
        "objeto": "aliancas-indigenas-espanhois-conquista",
        "enunciado": "A rápida queda do poderoso Império Asteca diante de um contingente relativamente reduzido de soldados espanhóis comandados por Hernán Cortés em 1521 é explicada pela historiografia contemporânea (Matthew Restall, Tzvetan Todorov) a partir de múltiplos fatores, destacando-se fundamentalmente:",
        "opts": {
            "a": "A superioridade moral e espiritual dos soldados europeus, que contavam com armaduras invulneráveis a qualquer ataque.",
            "b": "A recusa categórica dos generais mexicas em utilizar arcos, lanças ou escudos por motivos estritamente religiosos.",
            "c": "A deserção espontânea de toda a nobreza sacerdotal asteca para as fileiras da Igreja Católica espanhola logo no primeiro desembarque.",
            "d": "A exploração estratégica das rivalidades internas pelo invasor, que forjou alianças decisivas com povos subjugados pelos astecas (como os tlaxcaltecas), somada ao impacto devastador das epidemias de varíola.",
            "e": "O uso de bombas incendiárias e tanques de combate blindados operados por artilheiros reais espanhóis."
        },
        "gabarito": "d",
        "resolucao_etapas": [
            "Desconstruir o mito do herói espanhol invencível que derrota impérios sozinho.",
            "Identificar os fatores determinantes reais da queda de Tenochtitlán: a aliança de dezenas de milhares de guerreiros indígenas locais (especialmente os tlaxcaltecas) revoltados com a opressão fiscal e tributária mexica, associada à guerra biológica involuntária da varíola que dizimou a população sitiada.",
            "Confirmar que a conquista foi uma guerra interindígena aproveitada e liderada estrategicamente pelos espanhóis, validando a alternativa D."
        ]
    })

    # Q55 -> E
    questions.append({
        "num": 55,
        "habilidade": "EM13CHS104",
        "dificuldade": "dificil",
        "objeto": "conflito-sucessorio-inca-queda-atahualpa",
        "enunciado": "A captura do imperador Atahualpa e a consequente derrocada do Tawantinsuyu pelos invasores liderados por Francisco Pizarro em 1532 foram fortemente facilitadas por uma profunda crise interna prévia no império incaico, caracterizada por:",
        "opts": {
            "a": "Uma rebelião geral dos comerciantes de ouro contra a cobrança de juros altos pelas casas bancárias de Cusco.",
            "b": "Um maremoto no lago Titicaca que destruiu todas as fortalezas de pedra do planalto andino boliviano.",
            "c": "A recusa de todas as comunidades camponesas em plantar batatas após a proibição da mita pelo clero católico.",
            "d": "Uma invasão militar de tropas astecas que navegaram pelo oceano Pacífico para conquistar os vales peruanos.",
            "e": "Uma sangrenta guerra civil sucessória entre os irmãos Huáscar e Atahualpa pelo trono imperial, combinada à disseminação devastadora da varíola que já havia vitimado o imperador Huayna Cápac."
        },
        "gabarito": "e",
        "resolucao_etapas": [
            "Analisar o contexto político do Tawantinsuyu às vésperas de 1532: a morte súbita de Huayna Cápac e de seu herdeiro por uma peste de varíola que se alastrou antes mesmo da chegada física dos europeus.",
            "Examinar a violenta guerra civil que se seguiu entre Huáscar (apoiado pelas elites tradicionais de Cusco) e Atahualpa (apoiado pelos exércitos do norte em Quito), fragmentando a coesão imperial.",
            "Reconhecer que Pizarro desembarcou em um império exaurido por guerra fraticida e peste biológica, aproveitando a divisão para capturar o soberano em Cajamarca, confirmando a alternativa E."
        ]
    })

    # Q56 -> A
    questions.append({
        "num": 56,
        "habilidade": "EM13CHS204",
        "dificuldade": "dificil",
        "objeto": "manejo-florestal-indigena-mitos-natureza-intocada",
        "enunciado": "O mito do 'bom selvagem' ou da 'floresta virgem intocada' nas Américas pré-colombianas tem sido superado por pesquisas ecológicas e etno-históricas que demonstram a presença de um manejo antropogênico sustentável da biodiversidade. Essa abordagem científica comprova que:",
        "opts": {
            "a": "Os povos originários atuavam como agentes ativos de transformação e enriquecimento ecológico, selecionando espécies vegetais úteis (como castanheiras, pupunheiras e açaizeiros) e manejando clareiras que aumentavam a diversidade biológica da floresta.",
            "b": "As populações indígenas viviam em estado de inanição crônica e jamais provocaram qualquer modificação na flora ao seu redor.",
            "c": "A intervenção humana na Amazônia pré-colonial limitou-se ao plantio de sementes trazidas por caravelas portuguesas no século XVI.",
            "d": "A floresta amazônica era inteiramente desprovida de árvores frutíferas até o início da exploração da borracha natural.",
            "e": "As comunidades nativas praticavam técnicas de mineração hidráulica destrutiva idênticas ao garimpo predatório moderno."
        },
        "gabarito": "a",
        "resolucao_etapas": [
            "Desconstruir a visão romântica e passiva de que os povos indígenas eram meros elementos inertes da paisagem sem impacto ambiental.",
            "Reconhecer as evidências botânicas e arqueológicas: a alta concentração de espécies vegetais úteis (castanha-do-pará, cacau, mandioca, palmeiras) na Amazônia atual é resultado de milênios de dispersão, plantio e seleção humana consciente.",
            "Confirmar que o ecossistema amazônico é uma floresta biocultural manejada historicamente com alta sofisticação agroecológica, validando a alternativa A."
        ]
    })

    # Q57 -> B
    questions.append({
        "num": 57,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "perspectivismo-antropologia-levistrass-viveiros",
        "enunciado": "Claude Lévi-Strauss, em *Raça e História*, relatou um célebre paradoxo ocorrido nos primeiros anos após a conquista das Grandes Antilhas: enquanto os espanhóis organizavam comissões de teólogos e juristas para debater se os indígenas possuíam ou não alma humana, os indígenas mergulhavam os corpos dos prisioneiros espanhóis na água por dias para verificar se seus cadáveres estavam sujeitos ou não à decomposição física natural. Esse episódio revela:",
        "opts": {
            "a": "A total ignorância de ambas as sociedades sobre conceitos elementares de biologia e química dos corpos.",
            "b": "O confronto entre dois sistemas culturais dotados de lógicas próprias de investigação: os europeus questionavam a humanidade espiritual do Outro, enquanto os indígenas investigavam a natureza corporal e a mortalidade dos recém-chegados.",
            "c": "A superioridade moral inquestionável da teologia escolástica medieval sobre quaisquer mitologias caribenhas.",
            "d": "A confirmação de que os indígenas das Antilhas professavam crenças idênticas às correntes do positivismo do século XIX.",
            "e": "O desinteresse de ambos os grupos pelos mistérios da morte e pela vida espiritual pós-terrena."
        },
        "gabarito": "b",
        "resolucao_etapas": [
            "Analisar o caso relatado por Lévi-Strauss no debate sobre o etnocentrismo e a alteridade.",
            "Compreender as premissas em jogo: os europeus duvidavam da posse de 'alma' (pressuposto teológico ocidental de humanidade); os indígenas não duvidavam da humanidade espiritual dos invasores, mas testavam se seus corpos eram divinos e imortais ou humanos e passíveis de decomposição pútrida.",
            "Concluir que ambos operavam a partir de lógicas coerentes de seus próprios universos conceituais, confirmando a alternativa B."
        ]
    })

    # Q58 -> C
    questions.append({
        "num": 58,
        "habilidade": "EM13CHS104",
        "dificuldade": "dificil",
        "objeto": "confederacao-tamoios-resistencia-tupi",
        "enunciado": "No contexto da colonização do litoral sudeste do Brasil no século XVI, a **Confederação dos Tamoios** (1554–1567) congregou diversas aldeias de guerreiros Tupinambás contra os portugueses e seus aliados Tupiniquins. A análise histórica desse movimento demonstra:",
        "opts": {
            "a": "A ausência total de consciência bélica dos indígenas, que foram capturados sem oferecer qualquer resistência armada.",
            "b": "A união de todas as etnias do continente americano sob as ordens diplomáticas de bispos franceses calvinistas.",
            "c": "A capacidade dos povos originários de articular alianças políticas e bélicas interétnicas sofisticadas para resistir à escravização e à espoliação colonial de seus territórios ancestrais.",
            "d": "A tentativa dos Tupinambás de fundar uma monarquia absolutista nos moldes da corte espanhola de Madri.",
            "e": "O apoio voluntário dos jesuítas aos chefes tamoios contra o governo-geral de Mem de Sá."
        },
        "gabarito": "c",
        "resolucao_etapas": [
            "Identificar as causas da Confederação dos Tamoios: a resistência contra as incursões paulistas e vicentinas de escravização indígena e ocupação de terras.",
            "Avaliar a habilidade política e tática dos chefes indígenas (como Cunhambebe e Aimberê): articularam dezenas de aldeias tupinambás ao longo de centenas de quilômetros e estabeleceram alianças táticas com os franceses da França Antártica contra as forças portuguesas.",
            "Confirmar que o evento evidencia o protagonismo, a diplomacia e a firme resistência militar indígena contra o colonialismo, validando a alternativa C."
        ]
    })

    # Q59 -> D
    questions.append({
        "num": 59,
        "habilidade": "EM13CHS102",
        "dificuldade": "dificil",
        "objeto": "mitos-da-conquista-matthew-restall-indigenas",
        "enunciado": "O historiador Matthew Restall, em *Sete Mitos da Conquista Espanhola*, desconstrói a ideia da 'conquista completa' e a tese de que os indígenas foram agentes puramente passivos e derrotados de uma vez por todas em 1492 ou 1521. De acordo com a perspectiva de Restall, a experiência ameríndia pós-conquista caracteriza-se por:",
        "opts": {
            "a": "Extinção biológica e cultural imediata de todas as famílias que falavam línguas maternas não europeias.",
            "b": "Conversão voluntária de todos os templos sagrados em catedrais católicas sem qualquer resistência cotidiana.",
            "c": "Fuga em massa de milhões de camponeses para a Antártida para evitar o pagamento de dízimos alfandegários.",
            "d": "Processos contínuos de resistência ativa, negociação, apropriação tática de elementos jurídicos coloniais e sobrevivência cultural que persistem até os dias contemporâneos.",
            "e": "Abandono irrestrito de qualquer memória oral em favor da memorização de manuais de cavalaria espanhóis."
        },
        "gabarito": "d",
        "resolucao_etapas": [
            "Analisar a crítica aos mitos clássicos da conquista (o mito da devastação total, o mito da passividade indígena, o mito do exército do rei).",
            "Constatar que os povos originários não desapareceram nem aceitaram passivamente a dominação: reelaboraram suas crenças, usaram tribunais e títulos de terra coloniais para garantir direitos e mantiveram línguas e cosmologias vivas em suas comunidades.",
            "Confirmar que a história ameríndia é uma história contínua de sobrevivência, agência e resistência ativa secular, validando a alternativa D."
        ]
    })

    # Q60 -> E
    questions.append({
        "num": 60,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "sintese-civilizacoes-amerindias-cidadania-lei11645",
        "enunciado": "A reflexão crítica sobre a história e a cosmologia das civilizações pré-colombianas e dos povos originários do Brasil impõe uma revisão conceitual no ensino de História. Avalie as seguintes afirmações sobre a complexidade das sociedades ameríndias:\n\nI. A rotulação de milhões de habitantes nativos sob o termo 'índio' atendeu a interesses coloniais de apagamento da diversidade étnica e cultural das Américas.\nII. Sociedades como os maias, astecas e incas desenvolveram conhecimentos astronômicos, matemáticos e de engenharia produtiva que atendiam com eficácia a desafios ecossistêmicos rigorosos.\nIII. Os povos indígenas do território brasileiro viviam em estado de nomadismo errante e eram desprovidos de técnicas de cultivo agrícola ou de manejo ambiental sustentável.\nIV. A legislação brasileira contemporânea (Lei 11.645/2008) busca restituir o protagonismo dos povos originários, combatendo o preconceito e valorizando suas ricas contribuições materiais e imateriais.\n\nEstão corretas apenas as afirmativas:",
        "opts": {
            "a": "I e III.",
            "b": "II e III.",
            "c": "III e IV.",
            "d": "I, II e III.",
            "e": "I, II e IV."
        },
        "gabarito": "e",
        "resolucao_etapas": [
            "Avaliar a afirmativa I: correta, pois o termo 'índio' homogeneizou e subalternizou povos com trajetórias históricas distintas.",
            "Avaliar a afirmativa II: correta, haja vista a sofisticação dos calendários e astronomia maias, a agricultura lacustre asteca (chinampas) e o manejo vertical andino inca (andenes).",
            "Avaliar a afirmativa III: incorreta, pois centenas de povos praticavam agricultura de coivara, horticultura e manejo agroecológico milenar (ex: 'terra preta de índio' na Amazônia e assentamentos densos).",
            "Avaliar a afirmativa IV: correta, pois a Lei 11.645/2008 é um marco fundamental de reparação pedagógica e cidadania. Logo, I, II e IV são verdadeiras, confirmando a alternativa E."
        ]
    })

    # Montar o arquivo markdown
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

- BETHELL, Leslie (Org.). *História da América Latina: América Latina Colonial*. Volume 1. São Paulo: Edusp; Brasília: Fundação Alexandre de Gusmão, 2004.
- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular: Educação é a Base*. Brasília: MEC/SEB, 2018.
- CARNEIRO DA CUNHA, Manuela (Org.). *História dos Índios no Brasil*. São Paulo: Companhia das Letras; Secretaria Municipal de Cultura; Fapesp, 1992.
- FAUSTO, Carlos. *Os Índios Antes do Brasil*. Rio de Janeiro: Jorge Zahar Editor, 2010.
- LÉON-PORTILLA, Miguel. *A Visão dos Vencidos: Os Relatos Indígenas da Conquista*. Porto Alegre: L&PM Editores, 2018.
- MONTEIRO, John Manuel. *Tupis, Tapuias e Historiadores: Estudos de História Indígena e do Indigenismo*. Tese de Livre-Docência. Campinas: IFCH/Unicamp, 2001.
- NEVES, Eduardo Góes. *Sob os Tempos do Equinócio: Oito Mil Anos de História na Amazônia Central*. São Paulo: Ubu Editora, 2022.
- RESTALL, Matthew. *Sete Mitos da Conquista Espanhola*. Rio de Janeiro: Civilização Brasileira, 2006.
- TODOROV, Tzvetan. *A Conquista da América: A Questão do Outro*. São Paulo: Martins Fontes, 2019.
- VIVEIROS DE CASTRO, Eduardo. *A Inconstância da Alma Selvagem e Outros Ensaios de Antropologia*. São Paulo: Cosac Naify, 2002.
""")

    return "\n".join(md)

if __name__ == "__main__":
    content = build_content()
    with open("temp_draft_c37.md", "w", encoding="utf-8") as f:
        f.write(content)
    print("Rascunho temp_draft_c37.md gerado com sucesso!")

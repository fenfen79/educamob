# -*- coding: utf-8 -*-
"""
Gerador e Validador da Lista de Exercícios de História - 5º Ano - Capítulo 04
Habilidades: EF05HI04, EF05HI05
Objeto: Cidadania, diversidade cultural e respeito às diferenças sociais, culturais e históricas
Destino: content/fundamental-1/5-ano/historia/cap-04-cidadania-diversidade-direitos-humanos/ebooks/ef05hi04-ef05hi05-exercicios.md
"""

import os
import sys
import subprocess
import re
from collections import Counter

sys.stdout.reconfigure(encoding='utf-8')

caminho_final = r"content/fundamental-1/5-ano/historia/cap-04-cidadania-diversidade-direitos-humanos/ebooks/ef05hi04-ef05hi05-exercicios.md"
arquivo_temporario = r"temp_draft_ef05hi04_ef05hi05.md"
habilidade = "EF05HI04"
slug_objeto = "cidadania-diversidade-cultural-e-respeito-as-diferencas-sociais-culturais-e-historicas"

# 20 Questões Básicas (q01-q20) - 1 passo cognitivo direto
# Gabaritos (4 de cada: A, B, C, D, E)
# Seq: A, B, C, D, E, B, C, D, E, A, C, D, E, A, B, D, E, A, B, C
q_basicas = [
    # q01 - Gab A
    (
        "Por que a História afirma que a cidadania é uma conquista social construída ao longo do tempo?",
        [
            "Porque os direitos atuais resultaram de mobilizações populares e lutas históricas.",
            "Porque os reis sempre deram todos os direitos de presente sem ninguém pedir.",
            "Porque os direitos surgiram prontos na natureza junto com as florestas e rios.",
            "Porque apenas pessoas com muito dinheiro em bancos possuem direitos garantidos.",
            "Porque as leis foram criadas por computadores eletrônicos no século dezenove."
        ],
        "A",
        "A cidadania é uma conquista histórica progressiva, fruto de séculos de lutas sociais, debates e mobilizações populares."
    ),
    # q02 - Gab B
    (
        "Quem tinha direito de participar da democracia direta na cidade de Atenas na Antiguidade?",
        [
            "Todas as mulheres e crianças nascidas dentro das muralhas da cidade.",
            "Apenas homens adultos livres filhos de pais atenienses com serviço militar.",
            "Exclusivamente os escravizados que trabalhavam nas minas de prata de Laurion.",
            "Todos os estrangeiros comerciantes que pagavam taxas nos mercados urbanos.",
            "Qualquer pessoa que visitasse a Grécia Antiga durante os meses de verão."
        ],
        "B",
        "A cidadania ateniense era extremamente restrita: apenas homens livres, adultos e filhos de atenienses tinham direitos políticos."
    ),
    # q03 - Gab C
    (
        "Quais grupos sociais estavam totalmente excluídos da cidadania na Atenas Clássica?",
        [
            "Apenas os sacerdotes e os poetas que escreviam peças teatrais de comédia.",
            "Somente os soldados que usavam armaduras pesadas de bronze nas guerras.",
            "As mulheres, os escravizados e os estrangeiros livres conhecidos como metecos.",
            "Apenas os marinheiros que sabiam pilotar barcos a remo pelo Mar Egeu.",
            "Ninguém era excluído, pois todas as pessoas votavam em praça pública."
        ],
        "C",
        "Mulheres, metecos (estrangeiros) e pessoas escravizadas não tinham voz política nem cidadania na democracia ateniense."
    ),
    # q04 - Gab D
    (
        "O que são os direitos civis conquistados pela humanidade a partir do século dezoito?",
        [
            "O direito de não tomar banho e de dormir durante as aulas na escola.",
            "A obrigação de trabalhar de graça para o rei durante os fins de semana.",
            "O dever de comer apenas pão com azeite em todas as refeições do dia.",
            "Liberdades individuais básicas como o direito à vida, à expressão e de ir e vir.",
            "O direito de destruir as plantações de trigo dos vizinhos sem punição legal."
        ],
        "D",
        "Os direitos civis abrangem as liberdades individuais essenciais: liberdade de pensamento, de crença, igualdade perante a lei e locomoção."
    ),
    # q05 - Gab E
    (
        "Qual é um exemplo fundamental do exercício de um direito político no mundo moderno?",
        [
            "Comprar roupas de inverno em uma loja comercial da cidade.",
            "Andar de bicicleta pelas ruas do bairro durante a tarde ensolarada.",
            "Fazer uma viagem de férias para visitar parentes distantes no interior.",
            "Cozinhar um almoço delicioso para os amigos no domingo em casa.",
            "Votar e ser votado em eleições periódicas livres e organizar partidos."
        ],
        "E",
        "Os direitos políticos dizem respeito à participação na governança da sociedade: sufrágio (voto), elegibilidade e manifestação cívica."
    ),
    # q06 - Gab B
    (
        "O que caracterizou a luta das mulheres sufragistas no Brasil no início do século vinte?",
        [
            "A proibição de que as meninas frequentassem a escola primária da aldeia.",
            "A mobilização organizada para conquistar o direito de votar e de se candidatar.",
            "A exigência de que os homens parassem de trabalhar nas fábricas da cidade.",
            "A recusa em aceitar documentos de identidade emitidos pelo governo federal.",
            "A decisão de mudar todas as leis do país usando apenas mensagens de rádio."
        ],
        "B",
        "O movimento sufragista brasileiro, liderado por pioneiras como Bertha Lutz, conquistou o direito de voto feminino no Código Eleitoral de 1932."
    ),
    # q07 - Gab C
    (
        "Quais são os direitos sociais necessários para garantir uma vida digna a todo ser humano?",
        [
            "O direito de possuir carros voadores velozes e celulares de última geração.",
            "A permissão para faltar ao trabalho todos os dias da semana sem avisar ninguém.",
            "Educação pública de qualidade, saúde, moradia, trabalho digno e aposentadoria.",
            "A obrigação de comprar alimentos caros apenas em supermercados de luxo.",
            "O direito de viajar para a Lua em foguetes espaciais durante as férias de verão."
        ],
        "C",
        "Os direitos sociais garantem condições materiais de bem-estar proporcionadas pelo Estado: saúde, educação, previdência, moradia e remuneração justa."
    ),
    # q08 - Gab D
    (
        "Quando e por qual órgão internacional foi proclamada a Declaração Universal dos Direitos Humanos?",
        [
            "No ano 1500 pelos marinheiros portugueses que chegaram à costa do Brasil.",
            "Na Idade Média pelos reis que governavam castelos de pedra na Europa.",
            "Na Grécia Antiga pelos filósofos que conversavam na praça pública de Atenas.",
            "Em 1948 pela Assembleia Geral da Organização das Nações Unidas (ONU).",
            "No início da Pré-História pelos caçadores nômades em cavernas escuras."
        ],
        "D",
        "A Declaração Universal dos Direitos Humanos foi adotada em 10 de dezembro de 1948 pela recém-criada Organização das Nações Unidas."
    ),
    # q09 - Gab E
    (
        "Qual acontecimento histórico traumático motivou a criação da Declaração Universal de 1948?",
        [
            "A erupção de um vulcão submarino em uma ilha isolada do Oceano Pacífico.",
            "A quebra de pontes de madeira durante tempestades de verão em vários países.",
            "O desaparecimento de mamutes e bisões gigantes ao término da era do gelo.",
            "A disputa esportiva entre corredores velozes nos primeiros jogos olímpicos.",
            "As atrocidades cometidas na Segunda Guerra Mundial, em especial o Holocausto."
        ],
        "E",
        "A Declaração Universal nasceu como resposta moral do mundo diante da barbárie e do extermínio nazista praticado na Segunda Guerra Mundial."
    ),
    # q10 - Gab A
    (
        "O que significa dizer que os Direitos Humanos possuem a característica da universalidade?",
        [
            "Pertencem a todas as pessoas do planeta Terra sem nenhuma distinção de etnia ou gênero.",
            "Valem apenas para quem mora nas capitais dos países mais ricos do continente.",
            "São válidos somente para astronautas que viajam em naves espaciais pelo universo.",
            "Podem ser usados apenas por adultos que possuem diplomas de faculdade avançada.",
            "Valem exclusivamente para quem possui propriedades rurais e terras produtivas."
        ],
        "A",
        "A universalidade estabelece que os direitos humanos são inerentes a todo ser humano, independentemente de raça, sexo, nacionalidade ou religião."
    ),
    # q11 - Gab C
    (
        "Qual é o primeiro documento que assegura juridicamente a cidadania civil de uma criança no Brasil?",
        [
            "A carteira de motorista expedida para conduzir caminhões nas rodovias.",
            "O passaporte internacional usado em viagens de turismo para outros países.",
            "A Certidão de Nascimento, emitida gratuitamente nos cartórios de registro civil.",
            "O comprovante de compra de brinquedos em uma feira comercial de bairro.",
            "O diploma de formação universitária recebido após anos de estudo teórico."
        ],
        "C",
        "A Certidão de Nascimento é o documento público inaugural que reconhece o indivíduo perante o Estado, permitindo acesso a vacinas, saúde e escola."
    ),
    # q12 - Gab D
    (
        "Como a Constituição Brasileira de 1988 tratou os direitos dos povos indígenas em seu texto?",
        [
            "Proibiu o uso das línguas indígenas e mandou todos falarem apenas português.",
            "Negou o direito dos povos originários de viverem em suas terras ancestrais.",
            "Afirmou que os indígenas deviam abandonar suas culturas e tradições rituais.",
            "Reconheceu suas tradições, línguas, costumes e os direitos originários sobre suas terras.",
            "Obrigou todas as comunidades indígenas a morarem em grandes prédios urbanos."
        ],
        "D",
        "Os Artigos 231 e 232 da Constituição de 1988 asseguraram aos povos indígenas a posse permanente de suas terras tradicionais e o respeito às suas culturas."
    ),
    # q13 - Gab E
    (
        "O que foi o Quilombo dos Palmares na história da resistência negra no Brasil?",
        [
            "Uma fábrica de tecidos finos criada pelo governo português no litoral baiano.",
            "Uma fazenda onde os escravizados trabalhavam voluntariamente sem reclamar.",
            "Uma escola onde os colonizadores ensinavam a língua latina para os camponeses.",
            "Um porto marítimo onde atracavam navios que transportavam cargas de açúcar.",
            "Uma comunidade autônoma de negros livres que resistiu à escravidão em Alagoas."
        ],
        "E",
        "O Quilombo dos Palmares, liderado por Zumbi e Dandara, foi o maior símbolo de resistência contra a escravidão e de afirmação de liberdade no Brasil."
    ),
    # q14 - Gab A
    (
        "Qual lei brasileira tornou obrigatório o ensino de História e Cultura Afro-Brasileira nas escolas?",
        [
            "A Lei 10.639/2003, que valoriza o protagonismo negro na formação do país.",
            "O Código de Hamurabi gravado em diorito na Mesopotâmia no século dezoito antes de Cristo.",
            "A Lei Áurea de 1888 que proibiu o trabalho agrícola em todo o território nacional.",
            "O Código Comercial que estabeleceu regras para feiras livres no interior do estado.",
            "A Lei das Doze Tábuas aprovada pelos patrícios romanos na cidade de Roma Antiga."
        ],
        "A",
        "A Lei 10.639/2003 instituiu a obrigatoriedade do ensino da história e cultura afro-brasileira, combatendo o racismo e reconhecendo a matriz africana."
    ),
    # q15 - Gab B
    (
        "O que aconteceu com a população negra libertada após a assinatura da Lei Áurea em 1888?",
        [
            "Recebeu grandes fazendas de terra fértil doadas pelo governo monárquico brasileiro.",
            "Foi deixada sem moradia, sem acesso à terra, sem escolas e sem indenizações pelo Estado.",
            "Foi convidada para ocupar os mais altos cargos políticos nos parlamentos do império.",
            "Recebeu salários em ouro para viajar de navio e conhecer todos os países da Europa.",
            "Teve todas as suas moradias reformadas gratuitamente por engenheiros do governo."
        ],
        "B",
        "A abolição formal ocorreu sem medidas de inclusão socioeconômica, resultando em marginalização e desigualdades estruturais persistentes."
    ),
    # q16 - Gab D
    (
        "O que significa viver em uma sociedade plural que respeita a diversidade cultural?",
        [
            "Obrigar todas as famílias a terem exatamente a mesma religião e hábitos culinários.",
            "Proibir qualquer pessoa de expressar opiniões diferentes sobre a vida comunitária.",
            "Destruir os monumentos históricos para que ninguém lembre do passado colonial.",
            "Acolher diferentes costumes, etnias e crenças com igualdade de direitos e sem preconceito.",
            "Fazer com que todas as escolas ensinem apenas histórias de um único país europeu."
        ],
        "D",
        "Pluralidade e respeito à diversidade cultural significam conviver em harmonia democrática, reconhecendo a legitimidade de diferentes tradições e modos de vida."
    ),
    # q17 - Gab E
    (
        "Qual é o objetivo principal dos direitos difusos e coletivos reconhecidos no final do século vinte?",
        [
            "Garantir lucros comerciais rápidos para grandes empresas que derrubam florestas.",
            "Permitir que apenas os moradores de bairros nobres respirem ar limpo e puro.",
            "Proibir os jovens de estudarem ciências da natureza nos colégios públicos.",
            "Obrigar as pessoas a usarem apenas veículos motorizados que queimam combustível fóssil.",
            "Proteger o meio ambiente equilibrado, a paz e a herança cultural para as futuras gerações."
        ],
        "E",
        "Os direitos de terceira e quarta geração protegem bens de titularidade coletiva, como o meio ambiente saudável, a paz e o patrimônio cultural comum."
    ),
    # q18 - Gab A
    (
        "O que é a intolerância cultural ou discriminação racial?",
        [
            "A atitude preconceituosa que desrespeita ou agride pessoas por sua cor, origem ou cultura.",
            "O hábito de estudar línguas estrangeiras para fazer amizade com viajantes de fora.",
            "A prática de cozinhar pratos típicos de diferentes estados brasileiros em festas escolares.",
            "O ato de ler livros escritos por poetas indígenas e afrodescendentes na biblioteca.",
            "A decisão voluntária de plantar árvores nativas em praças públicas do município."
        ],
        "A",
        "A discriminação racial e a intolerância são atitudes hostis e preconceituosas que violam os direitos humanos fundamentais e ferem a dignidade humana."
    ),
    # q19 - Gab B
    (
        "Por que o voto censitário praticado no século dezenove era uma negação da cidadania plena?",
        [
            "Porque permitia que todas as pessoas votassem sem precisar comprovar renda mínima.",
            "Porque restringia o direito de votar apenas aos homens ricos proprietários de terras.",
            "Porque obrigava todos os eleitores a votar apenas em candidatos que fossem professores.",
            "Porque as eleições aconteciam todos os dias da semana sem nenhuma interrupção cívica.",
            "Porque proibia os homens ricos de serem eleitos para cargos no parlamento do país."
        ],
        "B",
        "O voto censitário vinculava a cidadania política à posse de renda ou terras, excluindo a maioria trabalhadora e desprovida de riquezas da tomada de decisões."
    ),
    # q20 - Gab C
    (
        "Qual é o papel da escola na formação cidadã dos estudantes brasileiros?",
        [
            "Ensinar que as pessoas devem obedecer a governantes autoritários sem fazer perguntas.",
            "Proibir os alunos de conversarem sobre a história de seus antepassados e comunidades.",
            "Desenvolver o pensamento crítico, a empatia e o respeito intransigente aos direitos humanos.",
            "Obrigar todos os estudantes a comprarem roupas caras para entrar nas salas de aula.",
            "Fazer com que as crianças acreditem que a desigualdade social é natural e justa."
        ],
        "C",
        "A educação cidadã visa formar sujeitos éticos, autônomos, solidários e comprometidos com a democracia, a justiça social e os direitos humanos."
    ),
]

# 20 Questões Intermediárias (q21-q40) - 2 passos cognitivos (comparação, causa e efeito, cenários)
# Seq: A, C, B, E, D, B, D, A, C, E, C, A, E, B, D, D, B, E, C, A
q_intermediarias = [
    # q21 - Gab A
    (
        "Compare a cidadania na Grécia Antiga com a cidadania na democracia brasileira atual. Qual é a principal diferença?",
        [
            "Hoje o voto é universal para todos os adultos, enquanto em Atenas excluía mulheres e escravizados.",
            "Em Atenas todas as mulheres eram governantes e no Brasil atual elas não podem votar.",
            "Na Grécia Antiga qualquer estrangeiro podia ser rei e no Brasil o voto é proibido por lei.",
            "Tanto em Atenas quanto no Brasil de hoje apenas homens ricos proprietários de terra votam.",
            "No Brasil atual não existem eleições periódicas e na Grécia Antiga votava-se pela internet."
        ],
        "A",
        "A cidadania antiga era censitária e excludente (homens livres atenienses); a cidadania moderna apoia-se no sufrágio universal e na igualdade jurídica."
    ),
    # q22 - Gab C
    (
        "Um cidadão tem direito de votar, mas mora em uma rua sem saneamento básico e não tem acesso a hospital público. Que contradição ocorre aqui?",
        [
            "O cidadão tem direitos sociais garantidos, mas não possui nenhum direito civil ou político.",
            "O cidadão possui todas as dimensões da cidadania atendidas plenamente pelo governo federal.",
            "Ele usufrui de direitos políticos formais, mas seus direitos sociais básicos estão desrespeitados.",
            "Ele é proibido de votar porque não possui água encanada dentro de sua residência particular.",
            "A situação mostra que os direitos humanos foram cumpridos com perfeição pelas autoridades."
        ],
        "C",
        "A plenitude da cidadania requer a integração das três dimensões de Marshall: o voto político sem condições materiais e direitos sociais gera cidadania incompleta."
    ),
    # q23 - Gab B
    (
        "Por que a conquista do voto feminino no Brasil em 1932 beneficiou não apenas as mulheres, mas toda a sociedade?",
        [
            "Porque os homens pararam de votar e deixaram as mulheres governando sozinhas o país.",
            "Porque dobrou o colégio eleitoral e permitiu aprovar leis sobre saúde materna e educação infantil.",
            "Porque todas as mulheres foram obrigadas a se tornarem juízas nos tribunais estaduais.",
            "Porque os governantes passaram a distribuir medalhas de ouro para todas as mães de família.",
            "Porque acabou imediatamente com todos os problemas econômicos das cidades brasileiras."
        ],
        "B",
        "A inclusão das mulheres no processo eleitoral democratizou a política e permitiu pautar temas vitais de direitos trabalhistas, educação e saúde familiar."
    ),
    # q24 - Gab E
    (
        "Em 1948, por que foi necessário declarar que os Direitos Humanos são inalienáveis e indivisíveis?",
        [
            "Para permitir que os reis vendessem direitos aos cidadãos que pagassem impostos em dobro.",
            "Para fazer com que os países ricos pudessem retirar direitos dos cidadãos mais pobres.",
            "Para autorizar os governos a prenderem qualquer pessoa sem direito de defesa nos tribunais.",
            "Para proibir os trabalhadores de realizarem greves pacíficas por salários mais justos.",
            "Para impedir que qualquer governante retire direitos ou negue liberdades a pretexto de ordem."
        ],
        "E",
        "A inalienabilidade e indivisibilidade garantem que os direitos não sejam suprimidos, negociados ou fragmentados por governantes autoritários."
    ),
    # q25 - Gab D
    (
        "Qual é a relação entre a demarcação das terras indígenas no Brasil e a conservação das florestas tropicais?",
        [
            "As terras demarcadas são desmatadas rapidamente para a construção de rodovias asfaltadas.",
            "Os povos indígenas vendem todas as árvores para madeireiras internacionais clandestinas.",
            "A demarcação impede a chuva de cair sobre os rios que abastecem as usinas hidrelétricas.",
            "Terras protegidas por povos originários apresentam os menores índices de desmatamento e degradação.",
            "Os indígenas queimam a vegetação para transformar toda a floresta em campos de areia seca."
        ],
        "D",
        "Estudos ecológicos comprovam que a garantia da posse das terras aos povos originários constitui a mais eficiente barreira contra a destruição ambiental."
    ),
    # q26 - Gab B
    (
        "Por que a Revolta dos Malês, ocorrida em Salvador em 1835, é um marco da luta por cidadania no Brasil?",
        [
            "Porque foi uma rebelião de colonizadores portugueses que queriam mais ouro da coroa.",
            "Porque demonstrou a resistência organizada de africanos escravizados letrados contra o cativeiro.",
            "Porque foi uma comemoração festiva onde os donos de engenho libertaram todos os cativos.",
            "Porque resultou na criação imediata de universidades públicas gratuitas na Bahia colonial.",
            "Porque foi liderada por generais europeus que pretendiam proibir o trabalho na lavoura."
        ],
        "B",
        "A Revolta dos Malês reuniu escravizados e libertos muçulmanos letrados que lutaram bravamente por liberdade e contra a opressão escravista em Salvador."
    ),
    # q27 - Gab D
    (
        "Analise a diferença entre igualdade formal na lei e igualdade material na prática social. O que o Brasil ainda precisa superar?",
        [
            "O país precisa aprovar uma lei que proíba todas as pessoas de ler livros e jornais.",
            "O Brasil precisa eliminar todas as escolas públicas e deixar apenas colégios particulares.",
            "O país precisa impedir que as pessoas votem em eleições livres a cada quatro anos.",
            "Embora a lei afirme que todos são iguais, desigualdades de renda e racismo persistem na prática.",
            "Todas as desigualdades sociais e econômicas do Brasil já foram superadas no século passado."
        ],
        "D",
        "A igualdade formal assegurada na Constituição precisa ser complementada pela igualdade material (real), que exige políticas públicas ativas contra a exclusão."
    ),
    # q28 - Gab A
    (
        "Uma família não registrou o nascimento de seu filho em cartório. Que consequência grave essa criança enfrentará na vida pública?",
        [
            "Dificuldade para matricular-se na escola, acessar postos de saúde do SUS e obter benefícios.",
            "A criança será obrigada a viver como caçadora nômade nas florestas do interior do país.",
            "A família terá que pagar multas diárias em barras de ouro maciço para o governo federal.",
            "A criança será convidada a ser presidente da República assim que completar dez anos.",
            "Nenhuma consequência, pois documentos de registro civil não servem para nada no Brasil."
        ],
        "A",
        "A ausência do registro civil (sub-registro) gera invisibilidade perante as políticas públicas, impedindo o acesso pleno aos direitos sociais e civis."
    ),
    # q29 - Gab C
    (
        "Por que o Quilombo dos Palmares é considerado um monumento histórico do patrimônio cultural brasileiro?",
        [
            "Porque foi um grande mercado onde os comerciantes vendiam tecidos finos e calçados novos.",
            "Porque era um palácio de mármore onde viviam os reis portugueses durante as viagens no mar.",
            "Porque materializou a resistência contra a escravidão e a capacidade de organização autônoma negra.",
            "Porque foi a primeira fábrica de automóveis motorizados instalada na América do Sul.",
            "Porque serviu como abrigo temporário para soldados que guardavam as fronteiras do sul."
        ],
        "C",
        "Palmares simboliza a dignidade, a bravura e a criatividade política da população negra ao construir uma república livre em meio à violência da escravidão."
    ),
    # q30 - Gab E
    (
        "Qual é a importância da Lei 10.639/2003 para a valorização da diversidade cultural brasileira?",
        [
            "Obriga as escolas a ensinarem apenas as guerras travadas por reis europeus na Idade Média.",
            "Proíbe os estudantes de pesquisarem sobre tradições culturais e manifestações artísticas.",
            "Determina que os livros didáticos sejam queimados no início de cada ano letivo escolar.",
            "Permite que apenas crianças que moram na capital aprendam sobre história geral do mundo.",
            "Resgata a contribuição fundamental dos povos africanos e afro-brasileiros na formação nacional."
        ],
        "E",
        "A lei promove o reconhecimento das raízes africanas na formação do Brasil, repara omissões curriculares históricas e educa para a igualdade racial."
    ),
    # q31 - Gab C
    (
        "Um estudante comentou: 'Direitos Humanos servem apenas para defender criminosos'. Por que esse comentário revela desinformação?",
        [
            "Porque os Direitos Humanos protegem apenas os animais silvestres que vivem nas florestas.",
            "Porque a Declaração de 1948 foi escrita exclusivamente para beneficiar os juízes dos tribunais.",
            "Porque eles protegem todas as pessoas, garantindo saúde, educação, moradia e julgamento justo.",
            "Porque ninguém no Brasil tem direitos humanos e todas as leis foram revogadas pelo Congresso.",
            "Porque os Direitos Humanos valem apenas para quem viaja para fora do país durante as férias."
        ],
        "C",
        "Os Direitos Humanos são universais: resguardam a dignidade de qualquer indivíduo — assegurando escola pública, atendimento médico, integridade física e justiça."
    ),
    # q32 - Gab A
    (
        "Como a conquista dos direitos trabalhistas (jornada diária limitada, férias, repouso) transformou a vida das famílias operárias?",
        [
            "Permitiu descanso físico, tempo para convivência familiar, cuidados com a saúde e dignidade.",
            "Obrigou os operários a trabalharem 20 horas por dia sem receber nenhum salário em dinheiro.",
            "Fez com que todas as fábricas fossem fechadas e as famílias ficassem sem comida no inverno.",
            "Impediu os trabalhadores de descansarem nos fins de semana e proibiu as férias anuais.",
            "Transformou todos os trabalhadores urbanos em soldados do exército da cidade."
        ],
        "A",
        "A regulação do trabalho assegurou proteção contra a exploração abusiva, garantindo saúde ocupacional, convivência familiar e remuneração mínima."
    ),
    # q33 - Gab E
    (
        "Se um município proibir moradores de rua de utilizarem postos de saúde públicos, qual princípio da cidadania estará sendo violado?",
        [
            "O direito de os governantes aumentarem os impostos cobrados nas feiras municipais.",
            "A permissão para construir prédios mais altos nas ruas centrais da cidade.",
            "O dever de os cidadãos comprarem apenas remédios importados em farmácias particulares.",
            "O direito de os médicos descansarem durante o atendimento de urgência em hospitais.",
            "A universalidade do direito à saúde e a dignidade humana de todas as pessoas sem discriminação."
        ],
        "E",
        "O direito à saúde no SUS é universal e gratuito; negar atendimento com base na condição socioeconômica fere o princípio da igualdade e da dignidade."
    ),
    # q34 - Gab B
    (
        "Por que o racismo e a xenofobia são considerados violações diretas da cidadania democrática?",
        [
            "Porque obrigam as pessoas a comerem pratos típicos que não gostam nos restaurantes.",
            "Porque hierarquizam seres humanos, negam a dignidade igual e promovem exclusão social.",
            "Porque impedem os times de futebol de contratarem atletas que correm muito rápido.",
            "Porque aumentam a quantidade de livros de literatura emprestados nas bibliotecas públicas.",
            "Porque fazem com que o clima da cidade fique mais frio durante os meses de outono."
        ],
        "B",
        "Racismo e xenofobia atacam a essência da democracia ao inferiorizar indivíduos e grupos, violando a igualdade perante a lei e os direitos humanos fundamentais."
    ),
    # q35 - Gab D
    (
        "Como a ação das associações comunitárias e movimentos sociais contribui para o aperfeiçoamento da cidadania?",
        [
            "Destruindo os canais de diálogo e impedindo a aprovação de leis nos parlamentos municipais.",
            "Obrigando todas as pessoas a votarem no mesmo candidato indicado pelos líderes do bairro.",
            "Fazendo com que as escolas públicas cobrem mensalidades caras de todas as famílias pobres.",
            "Pressionando o poder público por melhorias na iluminação, creches, saneamento e transporte.",
            "Substituindo todos os juízes e policiais por robôs eletrônicos importados de outros países."
        ],
        "D",
        "A organização da sociedade civil canaliza demandas populares legítimas, fiscaliza o poder público e impulsiona a ampliação concreta de direitos coletivos."
    ),
    # q36 - Gab D
    (
        "Em uma sala de aula com alunos de várias origens, um colega zombou do sotaque e dos costumes de um estudante migrante. Que atitude cidadã a turma deve adotar?",
        [
            "Apoiar as piadas preconceituosas para que o estudante migrante decida ir embora da escola.",
            "Fingir que nada aconteceu e proibir o estudante migrante de falar em sala de aula.",
            "Pedir ao professor que expulse o estudante migrante para não criar desentendimentos na turma.",
            "Repudiar a atitude desrespeitosa, acolher o colega e valorizar sua bagagem cultural.",
            "Obrigar o colega migrante a mudar seu jeito de falar para agradar aos que zombaram dele."
        ],
        "D",
        "A convivência cidadã exige empatia ativa e solidariedade, repudiando o preconceito e acolhendo a riqueza das diversas identidades regionais e culturais."
    ),
    # q37 - Gab B
    (
        "Por que os direitos de liberdade de expressão e de imprensa são fundamentais para que exista uma democracia real?",
        [
            "Para permitir que as pessoas inventem mentiras perigosas para prejudicar seus vizinhos.",
            "Para que os cidadãos conheçam os atos do governo, debatam ideias e fiscalizem as autoridades.",
            "Para que apenas os donos de jornais ricos possam falar em público durante as eleições.",
            "Para obrigar todos os canais de televisão a transmitirem apenas programas de música clássica.",
            "Para proibir qualquer pessoa de discordar das decisões tomadas pelo presidente do país."
        ],
        "B",
        "A livre circulação de informações e a liberdade de crítica pública são vitais para a transparência do poder e para a formação da opinião cívica autônoma."
    ),
    # q38 - Gab E
    (
        "Qual é a relação entre a preservação da memória de líderes como Dandara e Zumbi e a luta atual contra o racismo?",
        [
            "Nenhuma relação, pois os acontecimentos do período colonial não afetam a sociedade de hoje.",
            "A memória serve apenas para escrever peças de teatro infantil que não têm sentido histórico.",
            "Os líderes do passado devem ser esquecidos para que ninguém lembre da escravidão no Brasil.",
            "A lembrança de Palmares é usada para impedir que os jovens afrodescendentes entrem na universidade.",
            "Inspiram as novas gerações com exemplos de coragem, autoestima e compromisso com a igualdade."
        ],
        "E",
        "Reconhecer heróis negros do passado fortalece a identidade, combate a invisibilidade histórica e fornece paradigmas de luta contra o racismo no presente."
    ),
    # q39 - Gab C
    (
        "Como a criação do Sistema Único de Saúde (SUS) na Constituição de 1988 materializou o direito social à saúde no Brasil?",
        [
            "Cobrando taxas em dinheiro de todas as pessoas que precisassem tomar vacinas na infância.",
            "Permitindo atendimento médico exclusivamente para os trabalhadores que tivessem carteira assinada.",
            "Garantindo acesso público, gratuito e universal à saúde para qualquer habitante do país.",
            "Obrigando as famílias pobres a construírem seus próprios postos de saúde nos bairros.",
            "Fechando todos os hospitais públicos e vendendo os equipamentos para empresas privadas."
        ],
        "C",
        "O SUS universalizou a assistência à saúde como um dever do Estado e um direito de todos, superando a época em que apenas contribuintes formais tinham acesso."
    ),
    # q40 - Gab A
    (
        "O que significa dizer que os direitos e deveres dos cidadãos caminham juntos em uma sociedade democrática?",
        [
            "Que o cidadão usufrui de garantias legais e tem a responsabilidade de respeitar o direito alheio e as leis.",
            "Que quem pagar mais impostos em dinheiro tem o direito de desrespeitar os vizinhos de rua.",
            "Que os cidadãos devem apenas cumprir ordens dos governantes sem nunca exigir direitos públicos.",
            "Que os deveres existem apenas para as crianças e os direitos pertencem apenas aos idosos.",
            "Que as pessoas podem exigir escolas de qualidade sem precisar cuidar da conservação do prédio."
        ],
        "A",
        "A cidadania responsável harmoniza a fruição de direitos individuais e sociais com os deveres cívicos de respeito mútuo, preservação do patrimônio e cumprimento da lei."
    ),
]

# 20 Questões Difíceis (q41-q60) - Situações-problema investigativas em 2 etapas lógicas
# Gabaritos (4 de cada: A, B, C, D, E)
# Seq: A, B, D, C, E, B, C, E, D, A, C, D, A, E, B, D, A, E, B, C
q_dificeis = [
    # q41 - Gab A
    (
        "Uma trabalhadora fabril no século dezenove trabalhava 16 horas por dia sem descanso semanal e ganhava salário insuficiente para comer. Que dimensão de direitos ela não possuía e como essa situação foi alterada?",
        [
            "Faltavam direitos sociais; a situação mudou por greves operárias e leis trabalhistas.",
            "Faltavam direitos de caça; a situação mudou com o retorno das famílias às florestas.",
            "Faltavam direitos de navegação; a situação mudou com a compra de barcos a motor velozes.",
            "Ela possuía todos os direitos e trabalhava muitas horas apenas por diversão diária.",
            "Faltavam direitos de viajar para a Lua; a situação mudou com a invenção de foguetes."
        ],
        "A",
        "**Etapa 1:** A jornada extenuante e a remuneração indigna caracterizam a ausência dos direitos sociais de proteção ao trabalho e seguridade material.\n- **Etapa 2:** Essa carência foi superada por décadas de organização sindical e pressão popular operária, resultando em legislações trabalhistas regulamentadas pelo Estado."
    ),
    # q42 - Gab B
    (
        "Em Atenas antiga, um rico comerciante meteco pagava altos tributos para a cidade, mas foi impedido de falar na assembleia da Pnyx. Qual foi o argumento jurídico usado para barrar sua participação?",
        [
            "Ele foi barrado porque usava roupas de linho azul que eram proibidas na praça pública.",
            "Ele era estrangeiro livre e, pelas leis atenienses, não possuía o estatuto de cidadão da pólis.",
            "Ele foi impedido porque não tinha cavalos brancos para disputar as corridas no estádio.",
            "A assembleia estava fechada para reformas e nenhuma pessoa podia entrar naquele dia.",
            "Ele foi barrado porque era muito jovem e ainda não tinha completado dez anos de idade."
        ],
        "B",
        "**Etapa 1:** A cidadania ateniense exigia a condição de filho legítimo de pai e mãe atenienses natos, além de ser do sexo masculino.\n- **Etapa 2:** Por ser meteco (estrangeiro domiciliado), o comerciante gozava de direitos civis de comércio, mas era desprovido de direitos políticos de voto e deliberação."
    ),
    # q43 - Gab D
    (
        "Após 1888, ex-escravizados libertos pela Lei Áurea foram impedidos de votar na República de 1891 porque a Constituição exigia que o eleitor soubesse ler e escrever. Que barreira foi criada?",
        [
            "Uma barreira ecológica que impedia as pessoas de andarem pelas ruas durante a noite.",
            "Um teste esportivo onde apenas os melhores atletas podiam escolher os governantes.",
            "Uma exigência moderna que facilitou o voto de todas as pessoas pobres do interior do país.",
            "A exclusão pelo analfabetismo, já que o Estado nunca oferecera escolas públicas aos escravizados.",
            "Uma barreira linguística porque todos os votos deviam ser preenchidos em língua grega."
        ],
        "D",
        "**Etapa 1:** A Constituição de 1891 aboliu o voto censitário monetário, mas manteve a proibição do voto para os analfabetos da população.\n- **Etapa 2:** Como o poder público imperial e republicano deliberadamente negou instrução escolar aos escravizados, a norma manteve a população negra alijada da cidadania política."
    ),
    # q44 - Gab C
    (
        "Uma comunidade Yanomami denunciou invasões de garimpeiros ilegais que contaminavam rios com mercúrio. O Ministério Público Federal acionou a Justiça com base na Constituição de 1988. Qual fundamento legal sustentou a ação?",
        [
            "O direito de os invasores extraírem ouro para doar para os museus da capital do país.",
            "A proibição do uso de barcos a motor em todos os rios do território brasileiro.",
            "Os direitos originários e inalienáveis dos povos indígenas sobre suas terras tradicionais.",
            "A obrigação de os povos originários abandonarem a floresta e morarem em cidades costeiras.",
            "O dever de todos os cidadãos comprarem apenas peixes congelados em supermercados."
        ],
        "C",
        "**Etapa 1:** O Artigo 231 da Constituição Cidadã reconhece aos povos indígenas a posse permanente e o usufruto exclusivo das terras tradicionalmente ocupadas.\n- **Etapa 2:** A contaminação por garimpo ilegal viola o direito originário e a saúde comunitária, obrigando a União e o MPF a intervirem para expulsar os invasores."
    ),
    # q45 - Gab E
    (
        "Durante a elaboração da Declaração de 1948, representantes de países debateram se os direitos civis eram mais importantes que os direitos sociais. Qual foi a conclusão final expressa no documento?",
        [
            "Decidiram que apenas os direitos civis deviam existir e os direitos sociais foram banidos.",
            "Concluíram que quem tivesse emprego não precisava de liberdade de expressão nem de voto.",
            "Estabeleceram que os governantes podiam escolher quais direitos aplicar a cada mês do ano.",
            "Afirmaram que os direitos humanos valiam apenas para os países que venceram a Segunda Guerra.",
            "Concluíram pela indivisibilidade: liberdades civis e direitos sociais são inseparáveis para a dignidade."
        ],
        "E",
        "**Etapa 1:** O debate internacional contrapunha visões liberais (foco em liberdades individuais) e visões sociais (foco em igualdade material e bem-estar).\n- **Etapa 2:** A DUDH consagrou o princípio da indivisibilidade: a liberdade de pensamento torna-se inócua sem direito à alimentação, saúde e educação, e vice-versa."
    ),
    # q46 - Gab B
    (
        "Uma professora organizou na escola uma votação para escolher os representantes do grêmio estudantil, permitindo que todos os alunos votassem. Que prática pedagógica ela estava desenvolvendo?",
        [
            "Uma atividade para fazer os alunos perderem tempo de estudo nas disciplinas de ciências.",
            "O aprendizado prático da democracia representativa, da participação política e do debate ético.",
            "Uma forma de escolher os alunos que seriam obrigados a limpar as salas de aula no recreio.",
            "Um campeonato esportivo para premiar apenas os estudantes que corressem mais rápido.",
            "Uma tentativa de proibir os estudantes de conversarem durante os intervalos escolares."
        ],
        "B",
        "**Etapa 1:** A eleição do grêmio envolve campanhas, apresentação de propostas, debates de ideias e voto secreto em igualdade de condições.\n- **Etapa 2:** Essa vivência escolar prepara as crianças para a cidadania ativa, estimulando o protagonismo juvenil e a responsabilidade com o bem comum coletivo."
    ),
    # q47 - Gab C
    (
        "Em 1932, quando as mulheres conquistaram o direito ao voto no Brasil, alguns críticos disseram que 'isso desorganizaria a família'. Como a história desmentiu essa ideia preconceituosa?",
        [
            "As mulheres deixaram de cuidar de suas casas e passaram a viver em acampamentos militares.",
            "O governo teve que proibir os homens de votarem para que a harmonia voltasse às cidades.",
            "A participação feminina ampliou as pautas legislativas sobre infância, saúde e igualdade.",
            "As famílias foram extintas e todas as crianças brasileiras passaram a morar em escolas públicas.",
            "Nenhuma mulher compareceu aos locais de votação durante os cinquenta anos seguintes."
        ],
        "C",
        "**Etapa 1:** O argumento patriarcal tradicional utilizava o receio do conflito doméstico para justificar a tutela e a exclusão da mulher da esfera pública.\n- **Etapa 2:** A inclusão das mulheres qualificou a democracia, fortalecendo a proteção social das famílias e aprovando leis protetivas cruciais para a sociedade."
    ),
    # q48 - Gab E
    (
        "Um imigrante de outro país chegou ao Brasil, abriu uma padaria, paga impostos e teve um filho brasileiro. Se alguém tentar expulsá-lo por xenofobia, que garantia da lei ele pode acionar?",
        [
            "O direito de criar um exército particular de guerreiros armados com espadas de bronze.",
            "A permissão para não pagar tributos sobre a farinha de trigo utilizada na produção dos pães.",
            "A obrigação de fechar as portas da padaria e viver escondido no interior de uma caverna escura.",
            "O direito de exigir que o governo federal doe um palácio de mármore para sua família morar.",
            "O princípio da igualdade perante a lei e a proibição legal de discriminação por nacionalidade."
        ],
        "E",
        "**Etapa 1:** A Constituição de 1988 assegura aos estrangeiros residentes no país a inviolabilidade dos direitos civis à vida, à liberdade, à igualdade e à segurança.\n- **Etapa 2:** O imigrante está amparado pelas leis antidiscriminação e tratados internacionais de direitos humanos, que punem atos motivados por xenofobia."
    ),
    # q49 - Gab D
    (
        "Por que o Estatuto da Criança e do Adolescente (ECA - Lei 8.069/1990) representou uma revolução jurídica na história da cidadania no Brasil?",
        [
            "Porque permitiu que as crianças trabalhassem em fábricas pesadas a partir dos seis anos.",
            "Porque proibiu os pais de matricularem seus filhos em escolas públicas gratuitas do município.",
            "Porque transformou as crianças em soldados obrigatórios das forças armadas da nação.",
            "Porque reconheceu crianças e adolescentes como sujeitos plenos de direitos com prioridade absoluta.",
            "Porque eliminou a necessidade de emitir Certidão de Nascimento para os recém-nascidos."
        ],
        "D",
        "**Etapa 1:** Historicamente, a legislação brasileira tratava infâncias vulneráveis sob a ótica da punição e da situação irregular (Código de Menores).\n- **Etapa 2:** O ECA consagrou a Doutrina da Proteção Integral, conferindo status de sujeitos de direitos e exigindo prioridade absoluta da família, sociedade e Estado."
    ),
    # q50 - Gab A
    (
        "Em uma reunião de condomínio, moradores queriam proibir a entrada de entregadores de aplicativos pelos elevadores sociais. Como o conceito de direitos humanos avalia essa proibição?",
        [
            "Como uma prática discriminatória inaceitável que fere a dignidade e a igualdade dos trabalhadores.",
            "Como uma regra excelente para economizar a energia elétrica consumida pelos elevadores do prédio.",
            "Como uma medida necessária porque os entregadores não possuem direitos garantidos em lei.",
            "Como uma decisão que deveria ser copiada por todas as cidades brasileiras sem exceção.",
            "Como uma regra que não afeta a cidadania porque se trata de um edifício particular privado."
        ],
        "A",
        "**Etapa 1:** A segregação no uso de espaços comuns baseada na ocupação profissional ou classe social configura tratamento humilhante e degradante.\n- **Etapa 2:** O princípio da dignidade da pessoa humana proíbe distinções vexatórias, sendo tais restrições vedadas pela legislação e pela ética dos direitos humanos."
    ),
    # q51 - Gab C
    (
        "Por que a existência de uma imprensa livre e de jornalistas independentes é uma condição indispensável para o pleno exercício da cidadania?",
        [
            "Porque os jornais devem publicar apenas histórias de ficção científica para divertir os leitores.",
            "Porque os jornalistas são funcionários do governo que devem elogiar todas as decisões dos prefeitos.",
            "Porque a informação confiável permite à sociedade civil conhecer a realidade e cobrar transparência.",
            "Porque a liberdade de imprensa impede que os cidadãos façam perguntas sobre o uso de dinheiro público.",
            "Porque os jornais impressos substituem a necessidade de ter eleições periódicas para presidente."
        ],
        "C",
        "**Etapa 1:** A cidadania ativa requer discernimento crítico e conhecimento fundamentado sobre as ações governamentais e os problemas sociais.\n- **Etapa 2:** O jornalismo investigativo e independente informa a população, combate a desinformação e atua como ferramenta essencial de controle social do poder."
    ),
    # q52 - Gab D
    (
        "Uma lei de cotas reservou vagas em universidades públicas para estudantes negros e indígenas de escolas públicas. Qual é a justificativa histórica e social dessa política de ação afirmativa?",
        [
            "Criar privilégios permanentes para pessoas que não desejam estudar nem fazer exames escolares.",
            "Punir os estudantes que estudaram em colégios particulares no ensino fundamental e médio.",
            "Impedir que as universidades façam pesquisas científicas sobre a biodiversidade do país.",
            "Promover reparação histórica e igualdade de oportunidades diante de séculos de exclusão racial.",
            "Garantir que as universidades sejam fechadas após o término do primeiro semestre letivo."
        ],
        "D",
        "**Etapa 1:** Séculos de escravidão e falta de políticas públicas de inclusão após 1888 geraram abismos estruturais de acesso ao ensino superior no Brasil.\n- **Etapa 2:** As ações afirmativas atuam como medidas compensatórias transitórias legítimas para democratizar os espaços acadêmicos e acelerar a equidade racial e social."
    ),
    # q53 - Gab A
    (
        "Se um governo decidir fechar postos de saúde em bairros periféricos para economizar recursos, que impacto isso gera na cidadania dos moradores locais?",
        [
            "Gera retrocesso no direito social à saúde, aumentando a vulnerabilidade e ferindo a dignidade.",
            "Aumenta a qualidade de vida das famílias porque ninguém mais precisará tomar vacinas.",
            "Obriga os moradores a comprarem aviões para buscar médicos que moram em outros continentes.",
            "Garante que todos os moradores do bairro recebam diplomas de medicina gratuitamente.",
            "Não gera nenhum impacto, pois a saúde não faz parte dos direitos fundamentais da cidadania."
        ],
        "A",
        "**Etapa 1:** Os direitos sociais impõem ao Estado a obrigação de ofertar serviços essenciais de forma contínua, especialmente aos grupos de menor renda.\n- **Etapa 2:** O desmonte da rede pública de atenção básica viola o princípio da vedação ao retrocesso social, privando os cidadãos do direito inalienável à vida digna."
    ),
    # q54 - Gab E
    (
        "Ao estudar o conceito de diversidade cultural, um pesquisador concluiu: 'Culturas diferentes não são melhores nem piores; são plurais'. Que atitude ética essa conclusão promove?",
        [
            "O incentivo a guerras culturais entre os povos para ver quem tem os melhores hábitos.",
            "A imposição de uma única língua e uma única religião sobre todos os habitantes da Terra.",
            "A proibição do estudo de tradições artísticas e poesias escritas por povos do passado.",
            "A recusa em conversar com vizinhos que tenham costumes culinários diferentes dos nossos.",
            "A superação do etnocentrismo e o cultivo do respeito mútuo e da convivência harmoniosa."
        ],
        "E",
        "**Etapa 1:** O etnocentrismo adota a própria cultura como régua absoluta de superioridade, inferiorizando as manifestações alheias.\n- **Etapa 2:** O reconhecimento da pluralidade cultural desconstrói preconceitos, promovendo a alteridade, o diálogo intercultural e a fraternidade universal."
    ),
    # q55 - Gab B
    (
        "Por que a participação dos cidadãos em audiências públicas e conselhos municipais de saúde e educação aprimora a democracia representativa?",
        [
            "Porque impede que os governantes eleitos possam governar o município durante o mandato.",
            "Porque aproxima a tomada de decisões da realidade vivida pelas comunidades nos bairros.",
            "Porque obriga todas as pessoas da cidade a passarem o dia inteiro discursando em praça pública.",
            "Porque substitui a necessidade de ter leis escritas e códigos civis em todo o território nacional.",
            "Porque as audiências públicas proíbem a participação de professores e profissionais de saúde."
        ],
        "B",
        "**Etapa 1:** A democracia contemporânea não se esgota no depósito periódico do voto nas urnas eletrônicas a cada dois ou quatro anos.\n- **Etapa 2:** A participação direta em conselhos e conferências permite à cidadania fiscalizar o orçamento, apontar prioridades locais e deliberar sobre políticas públicas vitais."
    ),
    # q56 - Gab D
    (
        "Uma fábrica despejava produtos químicos em um rio utilizado por pescadores artesanais para sustento. Os pescadores acionaram a Justiça com base nos direitos difusos. Qual era o objetivo da ação?",
        [
            "Garantir que a fábrica comprasse todos os barcos de pesca para transformá-los em lenha.",
            "Obrigar a fábrica a pintar os produtos químicos de azul para que combinassem com o rio.",
            "Permitir que a poluição continuasse em troca de cestas básicas entregues uma vez por ano.",
            "Interromper o despejo tóxico, reparar o dano ambiental e proteger o sustento comunitário.",
            "Fazer com que os pescadores se mudassem para uma cidade sem rios ou lagos de água doce."
        ],
        "D",
        "**Etapa 1:** A proteção ambiental é um direito difuso de titularidade transindividual, indispensável à sadia qualidade de vida de toda a coletividade.\n- **Etapa 2:** O instrumento judicial visava fazer cessar a agressão ecológica, responsabilizar o poluidor e resguardar a integridade biológica do rio e a subsistência dos pescadores."
    ),
    # q57 - Gab A
    (
        "Por que o direito à memória e à verdade sobre períodos autoritários (como a escravidão e regimes de exceção) é indispensável para a cidadania?",
        [
            "Para conhecer os erros do passado, reparar injustiças históricas e evitar que se repitam.",
            "Para fazer com que todas as pessoas sintam vergonha de morar no Brasil nos dias de hoje.",
            "Para apagar as páginas dos livros escolares e proibir qualquer pesquisa científica no país.",
            "Para obrigar os jovens a esquecerem as lutas travadas pelos movimentos sociais populares.",
            "Para convencer a população de que os regimes autoritários eram benéficos para a sociedade."
        ],
        "A",
        "**Etapa 1:** O esquecimento imposto sobre violações de direitos humanos naturaliza a violência de Estado e silencia o sofrimento de grupos vulnerabilizados.\n- **Etapa 2:** A elucidação da verdade histórica honra as vítimas, desmistifica discursos autoritários e consolida a consciência cívica do 'nunca mais' na democracia."
    ),
    # q58 - Gab E
    (
        "Como a conquista do descanso semanal remunerado e das férias anuais protege a integridade biológica e mental do trabalhador?",
        [
            "Obriga o trabalhador a viajar de avião todas as semanas para países com praias quentes.",
            "Faz com que o trabalhador perca o salário mensal caso decida dormir durante o domingo.",
            "Permite que o trabalhador abandone a família e viva isolado nas montanhas sem documentos.",
            "Impede que os operários aprendam a ler e escrever em colégios públicos municipais.",
            "Previne o esgotamento físico, reduz acidentes de trabalho e garante tempo de lazer digno."
        ],
        "E",
        "**Etapa 1:** A fadiga crônica acumulada em jornadas sem pausas compromete a saúde cardiovascular, neurológica e a segurança operacional do trabalhador.\n- **Etapa 2:** O direito ao repouso periódico assegurado em lei recupera as capacidades físicas e mentais, promovendo o lazer, a convivência e a dignidade humana."
    ),
    # q59 - Gab B
    (
        "Ao analisar a frase 'A cidadania é um projeto inacabado', que conclusão histórica pode ser validada pelo estudante?",
        [
            "Que as pessoas desistiram de buscar direitos e que o mundo não terá mais nenhuma lei nova.",
            "Que novos desafios e demandas por direitos surgem continuamente com as transformações sociais.",
            "Que a cidadania só existiu na Grécia Antiga e deixou de funcionar no mundo contemporâneo.",
            "Que todas as pessoas do planeta já possuem rigorosamente todos os direitos necessários à vida.",
            "Que a sociedade do futuro não precisará de leis, de escolas públicas nem de postos de saúde."
        ],
        "B",
        "**Etapa 1:** As estruturas socioeconômicas e tecnológicas geram dinâmicas inéditas que demandam novos marcos regulatórios e garantias éticas de proteção.\n- **Etapa 2:** Direitos digitais, proteção de dados, justiça climática e equidade racial demonstram que a cidadania se renova a cada geração como conquista ininterrupta."
    ),
    # q60 - Gab C
    (
        "Considere a seguinte reflexão: 'Respeitar a diversidade não é tolerar por favor, é reconhecer a igualdade de direitos'. O que essa reflexão exige de cada um de nós?",
        [
            "Obriga-nos a exigir que todas as pessoas tenham os mesmos gostos e a mesma religião que nós.",
            "Faz com que a sociedade proíba os povos indígenas de falarem suas línguas originárias.",
            "Exige que tratemos as diferenças culturais com respeito ativo, justiça e sem preconceitos.",
            "Significa que os direitos humanos devem ser garantidos apenas para quem concordar conosco.",
            "Leva-nos a acreditar que a história do Brasil foi construída por um único grupo de pessoas."
        ],
        "C",
        "**Etapa 1:** A mera 'tolerância' carrega muitas vezes uma atitude de condescendência de quem se julga superior perante o outro cultural.\n- **Etapa 2:** O respeito fundamentado na cidadania democrática reconhece a igualdade ontológica de dignidade de todos os seres humanos, exigindo equidade e justiça ativa."
    ),
]

def formatar_questao(num, enunciado, alts, gab, resolucao, nivel):
    tag = f"<!-- id: q{num:02d} | tipo: multipla-escolha | habilidade: {habilidade} | dificuldade: {nivel} | objeto: {slug_objeto} -->"
    linhas = [tag, f"### Questão {num}", enunciado, ""]
    letras = ["A", "B", "C", "D", "E"]
    for l, texto in zip(letras, alts):
        linhas.append(f"- ({l}) {texto}")
    linhas.append("")
    if nivel == "dificil":
        linhas.append(f"> **Gabarito:** Alternativa ({gab}).")
        linhas.append(">")
        for line in resolucao.split("\n"):
            linhas.append(f"> {line}" if line else ">")
    else:
        linhas.append(f"> **Gabarito:** Alternativa ({gab}). {resolucao}")
    linhas.append("")
    return "\n".join(linhas)

def gerar_conteudo():
    linhas = []
    # Frontmatter
    linhas.append("---")
    linhas.append('série: "5º Ano do Ensino Fundamental"')
    linhas.append('disciplina: "História"')
    linhas.append('unidade_temática: "Povos e culturas: meu lugar no mundo e meu grupo social"')
    linhas.append('objeto_de_conhecimento: "Cidadania, diversidade cultural e respeito às diferenças sociais, culturais e históricas"')
    linhas.append('habilidades: "EF05HI04, EF05HI05"')
    linhas.append('ebook_fonte: "content/fundamental-1/5-ano/historia/cap-04-cidadania-diversidade-direitos-humanos/ebooks/ef05hi04-ef05hi05.md"')
    linhas.append("total_exercicios: 60")
    linhas.append('distribuicao: "20 Básicas | 20 Intermediárias | 20 Difíceis"')
    linhas.append('nivel_dificuldade: "Balanceado (Básico, Intermediário, Difícil)"')
    linhas.append('tempo_estimado_resolucao: "120 minutos"')
    linhas.append('status_de_revisao: "Homologado"')
    linhas.append('palavras_chave: ["Cidadania", "Direitos Humanos", "Conquista Histórica", "Diversidade Cultural", "Pluralidade", "Declaração de 1948", "Luta por Direitos"]')
    linhas.append('fonte_bibliografica: "Carvalho (2001), Comparato (2015), Marshall (1967), Santos (2007), Brasil/MEC - BNCC (2018)"')
    linhas.append("---\n")

    linhas.append("# Lista de Exercícios Homologada: Cidadania, Diversidade Cultural e Respeito às Diferenças Sociais, Culturais e Históricas\n")

    linhas.append("## Nível Básico (Questões 01-20)\n")
    for idx, (enun, alts, gab, res) in enumerate(q_basicas, 1):
        linhas.append(formatar_questao(idx, enun, alts, gab, res, "basico"))

    linhas.append("## Nível Intermediário (Questões 21-40)\n")
    for idx, (enun, alts, gab, res) in enumerate(q_intermediarias, 21):
        linhas.append(formatar_questao(idx, enun, alts, gab, res, "intermediario"))

    linhas.append("## Nível Difícil (Questões 41-60)\n")
    for idx, (enun, alts, gab, res) in enumerate(q_dificeis, 41):
        linhas.append(formatar_questao(idx, enun, alts, gab, res, "dificil"))

    linhas.append("## Referências Bibliográficas\n")
    linhas.append("- BRASIL. Ministério da Educação. Base Nacional Comum Curricular (BNCC): Educação é a Base. Brasília: MEC/SEB, 2018.")
    linhas.append("- CARVALHO, José Murilo de. Cidadania no Brasil: O longo caminho. 3. ed. Rio de Janeiro: Civilização Brasileira, 2001.")
    linhas.append("- COMPARATO, Fábio Konder. A Afirmação Histórica dos Direitos Humanos. 10. ed. São Paulo: Saraiva, 2015.")
    linhas.append("- MARSHALL, T. H. Cidadania, Classe Social e Status. 1. ed. Rio de Janeiro: Zahar Editores, 1967.")
    linhas.append("- SANTOS, Boaventura de Sousa. Reconhecer para Libertar: Os caminhos do cosmopolitismo multicultural. 1. ed. Rio de Janeiro: Civilização Brasileira, 2007.\n")

    return "\n".join(linhas)

def testar_e_validar():
    conteudo = gerar_conteudo()
    
    # Validação prévia de guardrails
    gabs = [g.upper() for g in re.findall(r'\*\*Gabarito:\*\*\s*(?:Alternativa\s*)?\(?([A-Ea-e])\)?', conteudo)]
    print(f"Total de gabaritos encontrados: {len(gabs)}")
    contagem = Counter(gabs)
    print(f"Distribuição de gabaritos: {contagem}")
    assert len(gabs) == 60, f"Erro: esperava 60 gabaritos, encontrou {len(gabs)}"
    for letra in ['A', 'B', 'C', 'D', 'E']:
        assert 8 <= contagem[letra] <= 16, f"Desbalanceamento na letra {letra}: {contagem[letra]}"
    
    # Streak check
    streak = 1
    max_streak = 1
    for i in range(1, len(gabs)):
        if gabs[i] == gabs[i-1]:
            streak += 1
            max_streak = max(max_streak, streak)
        else:
            streak = 1
    print(f"Maior repetição consecutiva de gabarito: {max_streak}")
    assert max_streak <= 3, f"Erro: streak maior que 3 ({max_streak})"

    # Caracteres
    blocos = re.split(r'### Questão \d+', conteudo)[1:]
    for i, bloco in enumerate(blocos, 1):
        bloco_sem_tag = re.sub(r'<!--.*?-->', '', bloco, flags=re.DOTALL).strip()
        match_enun = re.search(r'^(.*?)(?=\n\s*(?:\*\*|-)?\s*\(?[aA][\)\.])', bloco_sem_tag, re.DOTALL)
        enun = match_enun.group(1).strip() if match_enun else bloco_sem_tag.split('\n\n')[0].strip()
        if len(enun) > 340:
            print(f"[ALERTA] Enunciado q{i:02d} longo: {len(enun)} chars: {enun}")
            assert len(enun) <= 340
        alts = re.findall(r'^\s*(?:\*\*|-)?\s*\(?[a-eA-E][\)\.]\)?\*?\*?\s*(.+)$', bloco_sem_tag, re.MULTILINE)
        for idx_alt, alt in enumerate(alts[:5]):
            if len(alt.strip()) > 150:
                print(f"[ALERTA] Alt q{i:02d} ({idx_alt}) longa: {len(alt.strip())} chars: {alt}")
                assert len(alt.strip()) <= 150

    dir_base = os.path.dirname(os.path.abspath(__file__))
    caminho_validador = os.path.join(dir_base, "validador_educamob.py")
    caminho_temp_abs = os.path.join(dir_base, arquivo_temporario)
    caminho_dest_abs = os.path.join(dir_base, caminho_final)

    with open(caminho_temp_abs, "w", encoding="utf-8") as f:
        f.write(conteudo)
    print(f"Rascunho temporário gravado.")

    cmd = ["python", caminho_validador, caminho_temp_abs, caminho_dest_abs]
    print(f"Executando validador oficial...")
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", cwd=dir_base)
    print("SAÍDA DO VALIDADOR:")
    print(res.stdout)
    if res.stderr:
        print("STDERR:")
        print(res.stderr)
    print(f"Exit code: {res.returncode}")
    if res.returncode != 0:
        raise SystemExit(f"FALHA NO VALIDADOR: exit code {res.returncode}")
    print("Sucesso absoluto na validação e homologação do Capítulo 04!")

if __name__ == "__main__":
    testar_e_validar()

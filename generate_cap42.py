# -*- coding: utf-8 -*-
"""
Gerador da Lista de Exercícios de História EM - Capítulo 42
Objeto de Conhecimento: O Protagonismo Intelectual e Artístico Negro e Indígena no Brasil
Total de questões: 60 (20 básicas, 20 intermediárias, 20 difíceis com 3 etapas)
Gabaritos balanceados: 12 A, 12 B, 12 C, 12 D, 12 E (ciclo A->B->C->D->E)
Zero cifrão, zero jargão pedante, conformidade estrita de mundo fechado.
"""

import sys
import re

def create_c42_script():
    output_path = "build_his_em_c42.py"
    with open(output_path, "w", encoding="utf-8") as f:
        f.write('''# -*- coding: utf-8 -*-
"""
Script de geração dos 60 exercícios do Capítulo 42 de História EM.
"""

def generate_exercises():
    questions = []

    # ==========================================
    # NÍVEL BÁSICO (Questões 1 a 20)
    # Ciclo: A, B, C, D, E
    # ==========================================

    # Q1 -> A
    questions.append({
        "num": 1,
        "habilidade": "EM13CHS101",
        "dificuldade": "basico",
        "objeto": "luiz-gama-advocacia-abolicionista",
        "enunciado": "Nascido livre em Salvador, vendido ilegalmente como escravo pelo próprio pai e autodidata no Direito, Luiz Gama notabilizou-se no cenário abolicionista paulista do século XIX por:",
        "opts": {
            "a": "Atuar como rábula nos tribunais imperiais, conquistando judicialmente a liberdade de mais de quinhentos escravizados com base na Lei Feijó de 1831.",
            "b": "Comandar frotas navais mercantes no transporte de café entre Santos e portos da Inglaterra.",
            "c": "Fundar fazendas monocultoras com trabalho de imigrantes suíços no vale do rio Paraíba do Sul.",
            "d": "Redigir orações em latim para bispos da Igreja Católica na cidade de Mariana.",
            "e": "Defender a prorrogação perpétua do cativeiro para assegurar o pagamento de tributos alfandegários."
        },
        "gabarito": "a",
        "resolucao": "Luiz Gama utilizou com brilhantismo as brechas da legislação imperial, especialmente a Lei de 7 de novembro de 1831 (que declarava livres todos os africanos entrados após aquela data), libertando centenas de pessoas nos tribunais."
    })

    # Q2 -> B
    questions.append({
        "num": 2,
        "habilidade": "EM13CHS104",
        "dificuldade": "basico",
        "objeto": "andre-reboucas-confederacao-abolicionista",
        "enunciado": "O engenheiro negro André Rebouças destacou-se no movimento abolicionista imperial não apenas pelo suporte financeiro à causa, mas sobretudo por defender a tese da:",
        "opts": {
            "a": "Permanência compulsória de ex-escravizados nas lavouras sob regime de trabalho sem remuneração.",
            "b": "Democracia rural, sustentando que a abolição da escravidão deveria vir acompanhada da distribuição democrática de terras aos libertos por meio de uma reforma agrária.",
            "c": "Proibição da construção de estradas de ferro no território das províncias do Sul.",
            "d": "Expulsão em massa de todos os engenheiros brasileiros formados na Escola Politécnica.",
            "e": "Criação de reservas militares fechadas no centro da cidade do Rio de Janeiro."
        },
        "gabarito": "b",
        "resolucao": "André Rebouças compreendia que a liberdade jurídica sem terra seria incompleta; por isso, propôs a 'democracia rural', articulando o fim do cativeiro à desapropriação de terras improdutivas para assentar famílias de libertos."
    })

    # Q3 -> C
    questions.append({
        "num": 3,
        "habilidade": "EM13CHS601",
        "dificuldade": "basico",
        "objeto": "maria-firmina-dos-reis-ursula",
        "enunciado": "Publicado em 1859 no Maranhão, o romance 'Úrsula', de autoria de Maria Firmina dos Reis, é considerado um marco na literatura brasileira e latino-americana porque:",
        "opts": {
            "a": "Foi escrito em versos alexandrinos para celebrar a coroação de reis absolutistas da Espanha.",
            "b": "Defendeu a expansão das ordens religiosas jesuíticas no interior da bacia amazônica.",
            "c": "Constitui o primeiro romance publicado por uma mulher negra no Brasil, concedendo voz, humanidade e dignidade interior a personagens escravizados.",
            "d": "Propôs a substituição imediata da produção de algodão pelo cultivo intensivo de trigo europeu.",
            "e": "Foi financiado diretamente pelo imperador D. Pedro II como peça de propaganda governamental."
        },
        "gabarito": "c",
        "resolucao": "Maria Firmina dos Reis foi pioneira absoluta: primeira romancista negra do país, em 'Úrsula' rompeu com a visão coisificada do cativo, retratando o sofrimento, a consciência e a humanidade de personagens como Túlio e mãe Susana."
    })

    # Q4 -> D
    questions.append({
        "num": 4,
        "habilidade": "EM13CHS601",
        "dificuldade": "basico",
        "objeto": "machado-de-assis-critica-ao-escravismo",
        "enunciado": "No conto 'Pai contra Mãe', Machado de Assis expõe a perversidade da ordem social escravista no Rio de Janeiro do século XIX ao narrar a trajetória de Cândido Neves, que sobrevivia:",
        "opts": {
            "a": "Como mestre de obras na construção do Theatro Municipal da capital imperial.",
            "b": "Pintando retratos a óleo de barões do café no vale do rio Paraíba.",
            "c": "Importando máquinas a vapor da Inglaterra para engenhos de cana.",
            "d": "Capturando escravizados fugitivos para receber recompensas em dinheiro pagas pelos senhores proprietários.",
            "e": "Comandando marinheiros voluntários na guerra contra o Paraguai."
        },
        "gabarito": "d",
        "resolucao": "Machado de Assis desvenda a crueldade da sociedade escravocrata em 'Pai contra Mãe', mostrando um homem branco pobre e miserável que caça escravizados fugidos para alimentar o próprio filho recém-nascido."
    })

    # Q5 -> E
    questions.append({
        "num": 5,
        "habilidade": "EM13CHS104",
        "dificuldade": "basico",
        "objeto": "lima-barreto-critica-republica-velha",
        "enunciado": "O escritor carioca Lima Barreto (1881–1922) utilizou seus romances e crônicas jornalísticas para desferir uma crítica contundente contra a Primeira República brasileira, denunciando:",
        "opts": {
            "a": "A presença excessiva de industriais alemães no comando de quartéis do Exército.",
            "b": "O apoio irrestrito dos fazendeiros de café à distribuição de terras para imigrantes poloneses.",
            "c": "A falta de investimentos do governo federal na modernização de caravelas militares de madeira.",
            "d": "A exigência do domínio da língua grega para o exercício de cargos na alfândega portuária.",
            "e": "O racismo dissimulado da elite republicana, a corrupção burocrática, o nacionalismo ufanista ingênuo e o abandono das populações pobres dos subúrbios."
        },
        "gabarito": "e",
        "resolucao": "Lima Barreto retratou os subúrbios da Central do Brasil, a opressão contra negros e mestiços, o favoritismo das oligarquias e a hipocrisia das elites letradas em obras como 'Recordações do Escrivão Isaías Caminha' e 'Policarpo Quaresma'."
    })

    # Q6 -> A
    questions.append({
        "num": 6,
        "habilidade": "EM13CHS101",
        "dificuldade": "basico",
        "objeto": "carolina-maria-de-jesus-quarto-de-despejo",
        "enunciado": "Publicado em 1960, o livro 'Quarto de Despejo: Diário de uma Favelada', de Carolina Maria de Jesus, tornou-se um fenômeno editorial ao retratar de forma crua e poética:",
        "opts": {
            "a": "O cotidiano de fome, privação material e sobrevivência como catadora de papel na favela do Canindé, em São Paulo, vista como o 'quarto de despejo' da metrópole moderna.",
            "b": "As reuniões diplomáticas secretas de ministros brasileiros na sede da Liga das Nações em Genebra.",
            "c": "As memórias bucólicas de uma família de cafeicultores no interior do estado de Minas Gerais.",
            "d": "A fundação de colônias agrícolas alemãs nas serras do Rio Grande do Sul.",
            "e": "A celebração triunfal da industrialização pesada promovida pelo governo de Juscelino Kubitschek."
        },
        "gabarito": "a",
        "resolucao": "Carolina Maria de Jesus registrou em cadernos encontrados no lixo o drama da miséria, a rotina dura da favela do Canindé e a experiência devastadora da fome, que ela comparava à cor amarela."
    })

    # Q7 -> B
    questions.append({
        "num": 7,
        "habilidade": "EM13CHS601",
        "dificuldade": "basico",
        "objeto": "conceicao-evaristo-escrevivencia",
        "enunciado": "A escritora mineira Conceição Evaristo formulou o conceito de 'escrevivência', que se define fundamentalmente como:",
        "opts": {
            "a": "A elaboração de manuais técnicos de gramática para candidatos a concursos de cartórios.",
            "b": "Uma escrita enraizada na experiência vivida, na memória coletiva e no cotidiano das mulheres negras brasileiras, fundindo literatura, oralidade e resistência social.",
            "c": "A transcrição estenográfica literal de discursos parlamentares pronunciados no Senado Federal.",
            "d": "A adaptação de contos de fadas medievais europeus para telenovelas de emissoras comerciais.",
            "e": "A redação de peças teatrais de propaganda encomendadas por agências financeiras privadas."
        },
        "gabarito": "b",
        "resolucao": "Para Conceição Evaristo, escrevivência é a união indissociável de 'escrita' e 'vivência': uma literatura que brota do corpo, das dores, dos afetos e da memória ancestral das mulheres afrodescendentes brasileiras."
    })

    # Q8 -> C
    questions.append({
        "num": 8,
        "habilidade": "EM13CHS104",
        "dificuldade": "basico",
        "objeto": "ailton-krenak-constituinte-urucum",
        "enunciado": "Em 1987, durante os trabalhos da Assembleia Nacional Constituinte em Brasília, o líder indígena Ailton Krenak protagonizou um dos momentos mais emblemáticos da história recente ao:",
        "opts": {
            "a": "Assinar um tratado de comércio de minérios com embaixadores de nações europeias.",
            "b": "Recusar-se a falar português e exigir a tradução de leis para dialetos germânicos.",
            "c": "Pintar o próprio rosto com pasta preta de urucum enquanto discursava na tribuna, protestando contra o silenciamento e a perda de direitos territoriais dos povos originários.",
            "d": "Conclamar as forças policiais estaduais a desocuparem fazendas de criação de gado de corte.",
            "e": "Entregar a chave de uma mina de diamantes ao presidente da Câmara dos Deputados."
        },
        "gabarito": "c",
        "resolucao": "Ailton Krenak subiu à tribuna vestindo terno branco e pintou o rosto de preto com urucum em protesto fúnebre contra a tentativa de retirar os direitos indígenas, momento decisivo para a aprovação dos artigos 231 e 232 da CF/88."
    })

    # Q9 -> D
    questions.append({
        "num": 9,
        "habilidade": "EM13CHS601",
        "dificuldade": "basico",
        "objeto": "davi-kopenawa-queda-do-ceu",
        "enunciado": "Na obra 'A Queda do Céu: Palavras de um Xamã Yanomami', o líder e xamã Davi Kopenawa denuncia os impactos devastadores provocados na floresta amazônica pelo:",
        "opts": {
            "a": "Uso tradicional de canoas a remo pelos povos ribeirinhos da bacia do rio Negro.",
            "b": "Cultivo de mandioca e milho em clareiras comunitárias rotativas de subsistência.",
            "c": "Comércio artesanal de cerâmicas e esteiras de palha em feiras do interior do Amazonas.",
            "d": "Garimpo predatório do ouro e pelo 'povo da mercadoria', que espalham a fumaça da epidemia (xawara), poluem os rios e ameaçam derrubar a abóbada celeste.",
            "e": "Plantio de árvores nativas para reflorestamento de antigas pastagens de gado leiteiro."
        },
        "gabarito": "d",
        "resolucao": "Kopenawa denuncia a ganância do homem branco (o 'povo da mercadoria') que escava a terra em busca de ouro, liberando a fumaça de veneno (xawara), matando os espíritos xapiri e arriscando fazer o céu desabar."
    })

    # Q10 -> E
    questions.append({
        "num": 10,
        "habilidade": "EM13CHS101",
        "dificuldade": "basico",
        "objeto": "daniel-munduruku-diversidade-indigena",
        "enunciado": "Em suas obras didáticas e de ficção, o escritor e educador indígena Daniel Munduruku empenha-se em desconstruir o termo genérico 'índio', ressaltando que:",
        "opts": {
            "a": "Todos os grupos indígenas brasileiros possuem idêntica língua, religião e formato de aldeia.",
            "b": "As populações originárias deveriam abandonar suas terras ancestrais e migrar para capitais litorâneas.",
            "c": "A tecnologia digital deve ser estritamente proibida no cotidiano das comunidades do interior.",
            "d": "A escrita alfabética é um instrumento exclusivo de dominação dos povos do hemisfério norte.",
            "e": "O Brasil abriga mais de trezentos povos indígenas distintos, cada um com sua língua, história, cosmologia e organização social própria, superando estereótipos folclóricos redutores."
        },
        "gabarito": "e",
        "resolucao": "Daniel Munduruku combate o estereótipo colonizador do 'índio' genérico do dia 19 de abril, mostrando a riqueza de mais de 305 povos e 274 línguas indígenas vivas que habitam o território nacional."
    })

    # Q11 -> A
    questions.append({
        "num": 11,
        "habilidade": "EM13CHS601",
        "dificuldade": "basico",
        "objeto": "eliane-potiguara-mulheres-indigenas-grumin",
        "enunciado": "Pioneira na literatura e no ativismo pelos direitos humanos, Eliane Potiguara fundou a primeira organização de mulheres indígenas do Brasil (o Grumin) e publicou 'Metade Cara, Metade Máscara' para:",
        "opts": {
            "a": "Denunciar a violência física, o machismo e o silenciamento histórico sofrido pelas mulheres indígenas, resgatando a memória ancestral e a luta pela terra.",
            "b": "Defender a concessão de títulos de nobreza imperial a chefes de tribos que negociassem madeiras de lei.",
            "c": "Promover o consumo obrigatório de enlatados industriais em escolas de aldeias litorâneas.",
            "d": "Exigir o fim do voto feminino nas eleições municipais de pequenas cidades do Nordeste.",
            "e": "Incentivar a instalação de refinarias de petróleo em reservas ecológicas de proteção permanente."
        },
        "gabarito": "a",
        "resolucao": "Eliane Potiguara articulou gênero, etnicidade e literatura, dando visibilidade internacional à dor da mulher indígena arrancada de sua terra e violada pelo colonialismo, reafirmando sua dignidade ancestral."
    })

    # Q12 -> B
    questions.append({
        "num": 12,
        "habilidade": "EM13CHS101",
        "dificuldade": "basico",
        "objeto": "luiz-gama-satira-trovas-burlescas",
        "enunciado": "Além de sua reconhecida atuação como advogado dos escravizados, Luiz Gama destacou-se na literatura do século XIX com a obra 'Primeiras Trovas Burlescas de Getulino' (1859), na qual:",
        "opts": {
            "a": "Elogiava a pureza genealógica das famílias da aristocracia cafeeira paulista.",
            "b": "Utilizava versos satíricos e humor cáustico para ridicularizar a hipocrisia da elite branca escravocrata e denunciar a mestiçagem oculta da aristocracia imperial.",
            "c": "Traduzia manuais militares da cavalaria prussiana para o português arcaico.",
            "d": "Comemorava a expansão da cultura do chá em fazendas da Serra da Cantareira.",
            "e": "Defendia a criação de uma monarquia teocrática chefiada por bispos ultramontanos."
        },
        "gabarito": "b",
        "resolucao": "Sob o pseudônimo de Getulino, Luiz Gama usou a sátira mordaz em 'Primeiras Trovas Burlescas' para expor a pretensão aristocrática dos senhores brancos, lembrando que todos na elite traziam o sangue e as origens mestiças que fingiam desprezar."
    })

    # Q13 -> C
    questions.append({
        "num": 13,
        "habilidade": "EM13CHS601",
        "dificuldade": "basico",
        "objeto": "machado-de-assis-branqueamento-memoria",
        "enunciado": "A trajetória póstuma de consagração de Machado de Assis revela como a sociedade brasileira lidou com intelectuais negros de projeção nacional. Essa dinâmica traduziu-se no:",
        "opts": {
            "a": "Banimento de todos os seus contos e romances do currículo de faculdades de direito.",
            "b": "Fechamento imediato da Academia Brasileira de Letras após o falecimento do escritor em 1908.",
            "c": "Processo de branqueamento de sua imagem física em fotografias retocadas, pinturas e biografias oficiais, apagando sua ascendência afrodescendente para torná-lo aceitável ao padrão eurocêntrico da época.",
            "d": "Confisco de suas correspondências particulares pelo Ministério da Fazenda.",
            "e": "Envio compulsório de suas obras para bibliotecas de universidades no exterior."
        },
        "gabarito": "c",
        "resolucao": "Machado de Assis era neto de escravizados alforriados e homem pardo; contudo, a intelectualidade da Primeira República clareou sua pele em retratos e discursos oficiais para não admitir que o maior mestre da literatura fosse negro."
    })

    # Q14 -> D
    questions.append({
        "num": 14,
        "habilidade": "EM13CHS104",
        "dificuldade": "basico",
        "objeto": "lima-barreto-isaias-caminha-imprensa",
        "enunciado": "No romance 'Recordações do Escrivão Isaías Caminha' (1909), Lima Barreto realizou uma crítica demolidora aos bastidores do jornalismo carioca da Primeira República ao expor:",
        "opts": {
            "a": "A honestidade impecável de diretores de jornais que distribuíam lucros a tipógrafos operários.",
            "b": "O desinteresse dos repórteres por disputas políticas envolvendo gabinetes presidenciais.",
            "c": "A proibição de anúncios publicitários de casas comerciais e companhias de navegação marítima.",
            "d": "As barreiras intransponíveis de cor e origem que impediam o jovem mulato provinciano de ascender profissionalmente, confrontado com a manipulação e o cinismo da grande imprensa.",
            "e": "O apoio unânime dos jornais à reforma agrária em favor de camponeses libertos do interior."
        },
        "gabarito": "d",
        "resolucao": "Isaías Caminha personifica o jovem provinciano brilhante que chega à capital da República cheio de sonhos intelectuais, mas é esmagado pelo preconceito racial e pelo sensacionalismo venal da imprensa carioca."
    })

    # Q15 -> E
    questions.append({
        "num": 15,
        "habilidade": "EM13CHS601",
        "dificuldade": "basico",
        "objeto": "carolina-maria-de-jesus-cor-da-fome",
        "enunciado": "Em 'Quarto de Despejo', Carolina Maria de Jesus cunhou uma metáfora sensorial e comovente ao registrar no diário que 'a fome tem cor'. Para a autora, a fome tem a cor:",
        "opts": {
            "a": "Vermelha, lembrando as bandeiras das greves operárias do porto de Santos.",
            "b": "Azul, evocando as ondas do oceano Atlântico nas praias de Copacabana.",
            "c": "Branca, refletindo a cal usada para pintar as fachadas de prédios ministeriais.",
            "d": "Verde, representando a vegetação nativa das florestas de altitude de Minas Gerais.",
            "e": "Amarela, expressando a tontura, a náusea, o esgotamento físico e a vertigem de quem passa dias sem ingerir qualquer tipo de alimento."
        },
        "gabarito": "e",
        "resolucao": "Carolina escreveu: 'A tontura da fome é pior do que a do álcool. A tontura do álcool nos dá a ilusão de cantar, mas a da fome nos faz tremer. Percebi que se a fome continuar vou ficar amarela. A fome é amarela'."
    })

    # Q16 -> A
    questions.append({
        "num": 16,
        "habilidade": "EM13CHS601",
        "dificuldade": "basico",
        "objeto": "conceicao-evaristo-olhos-dagua-poncia-vicencio",
        "enunciado": "Nos livros 'Ponciá Vicêncio' (2003) e 'Olhos d'Água' (2014), Conceição Evaristo aborda temas centrais da experiência afro-brasileira, destacando:",
        "opts": {
            "a": "O impacto traumático da escravidão na memória familiar, a solidão da mulher negra nas periferias urbanas e os laços ancestrais de afeto e resistência transmitidos entre gerações.",
            "b": "A euforia com os lucros da bolsa de valores obtidos por investidores de capitais estrangeiros.",
            "c": "O cotidiano despreocupado de diplomatas europeus em recepções na embaixada do Rio de Janeiro.",
            "d": "A defesa apaixonada da substituição de vilas operárias por condomínios fechados de veraneio.",
            "e": "O elogio à privatização de ferrovias construídas no interior do planalto paulista."
        },
        "gabarito": "a",
        "resolucao": "Conceição Evaristo retrata a busca pela identidade, a diáspora interna de migrantes negros em favelas e a força de mulheres que sustentam suas famílias em meio à invisibilidade e à violência cotidiana."
    })

    # Q17 -> B
    questions.append({
        "num": 17,
        "habilidade": "EM13CHS104",
        "dificuldade": "basico",
        "objeto": "ailton-krenak-ideias-adiar-fim-do-mundo",
        "enunciado": "No livro 'Ideias para Adiar o Fim do Mundo' (2019), o pensador indígena Ailton Krenak critica o modelo de desenvolvimento da modernidade ocidental por:",
        "opts": {
            "a": "Exigir o aumento compulsório da extração de bauxita e petróleo em leitos de rios navegáveis.",
            "b": "Separar a humanidade da natureza, transformando a Terra em um mero almoxarifado de recursos exploráveis para o consumo insaciável de mercadorias.",
            "c": "Incentivar a leitura coletiva de clássicos da filosofia renascentista em comunidades rurais.",
            "d": "Propor a abolição do uso de moedas fiduciárias em transações de importação de maquinários.",
            "e": "Defender a construção de pontes suspensas sobre todos os grandes afluentes do rio Amazonas."
        },
        "gabarito": "b",
        "resolucao": "Krenak denuncia a ilusão ocidental de que os seres humanos estão separados da natureza; ao tratar o planeta como matéria-prima inanimada para o lucro, a sociedade capitalista caminha para o próprio colapso ecológico."
    })

    # Q18 -> C
    questions.append({
        "num": 18,
        "habilidade": "EM13CHS601",
        "dificuldade": "basico",
        "objeto": "davi-kopenawa-xapiri-espiritos",
        "enunciado": "Na cosmologia do povo Yanomami narrada por Davi Kopenawa em 'A Queda do Céu', os *xapiri* são:",
        "opts": {
            "a": "Armas de fogo de longo alcance adquiridas em postos militares de vigilância fronteiriça.",
            "b": "Técnicas agrícolas de adubação química utilizadas para recuperar solos arenosos degradados.",
            "c": "Espíritos da floresta que auxiliam os xamãs nas curas espirituais e mantêm o céu equilibrado e a terra viva, ameaçados pela poluição do garimpo.",
            "d": "Instrumentos musicais metálicos trazidos por missionários capuchinhos no período colonial.",
            "e": "Embarcações comerciais que transportam castanhas-do-pará para portos de exportação."
        },
        "gabarito": "c",
        "resolucao": "Os xapiri são os espíritos primordiais que habitam a floresta; o trabalho xamânico consiste em convocá-los através da inalação do pó de yãkoana para curar doenças, afastar epidemias e impedir que o céu caia sobre a humanidade."
    })

    # Q19 -> D
    questions.append({
        "num": 19,
        "habilidade": "EM13CHS101",
        "dificuldade": "basico",
        "objeto": "daniel-munduruku-literatura-indigena",
        "enunciado": "A vasta produção literária infantojuvenil de Daniel Munduruku (com dezenas de livros publicados e prêmios nacionais) desempenha um papel pedagógico crucial nas escolas brasileiras porque:",
        "opts": {
            "a": "Substitui as aulas de ciências naturais pelo treinamento diário em tiro com arco e flecha.",
            "b": "Obriga os estudantes a memorizarem provérbios jurídicos extraídos de tribunais feudais europeus.",
            "c": "Defende a extinção das demarcações constitucionais de terras indígenas no interior da Amazônia.",
            "d": "Apresenta a cosmologia, as narrativas ancestrais e os valores de respeito ambiental dos povos originários a partir de sua própria voz e perspectiva cultural autêntica.",
            "e": "Proíbe o uso da língua portuguesa em ambientes comunitários de microaprendizagem digital."
        },
        "gabarito": "d",
        "resolucao": "Daniel Munduruku coloca a criança e o jovem em contato direto com a sabedoria indígena sem a mediação do olhar colonizador, promovendo o respeito à diversidade cultural e à preservação ecológica."
    })

    # Q20 -> E
    questions.append({
        "num": 20,
        "habilidade": "EM13CHS601",
        "dificuldade": "basico",
        "objeto": "visibilidade-intelectualidade-subalternizada",
        "enunciado": "O resgate historiográfico contemporâneo de intelectuais, artistas e lideranças negras e indígenas no Brasil do século XXI atende a uma exigência da Lei nº 11.645/2008 e tem como efeito mais amplo:",
        "opts": {
            "a": "A supressão do ensino de história moderna e contemporânea nos vestibulares estaduais.",
            "b": "O confinamento compulsório de obras clássicas da literatura colonial em museus privados.",
            "c": "A redução da carga horária de disciplinas de linguagens e ciências humanas no ensino médio.",
            "d": "A restrição do acesso de pesquisadores universitários a arquivos públicos de governos provinciais.",
            "e": "A superação do epistemicídio e da narrativa eurocêntrica oficial, reconhecendo negros e indígenas como construtores fundamentais do pensamento social, literário e político do país."
        },
        "gabarito": "e",
        "resolucao": "O estudo sistemático desses autores rompe com séculos de epistemicídio (destruição e apagamento do saber dos subalternizados), revelando a pluralidade das vozes que construíram criticamente a identidade brasileira."
    })

    # ==========================================
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40)
    # Ciclo: A, B, C, D, E
    # ==========================================

    # Q21 -> A
    questions.append({
        "num": 21,
        "habilidade": "EM13CHS101",
        "dificuldade": "intermediario",
        "objeto": "luiz-gama-lei-1831-estrategia-juridica",
        "enunciado": "A principal ferramenta jurídica empregada por Luiz Gama nos tribunais paulistas do século XIX para libertar escravizados foi a Lei de 7 de novembro de 1831 (a chamada 'Lei Feijó'). Essa estratégia apoiava-se no fato de que a norma:",
        "opts": {
            "a": "Declarava formalmente livres todos os africanos que desembarcassem nos portos do Império a partir daquela data, tornando ilegais e criminosas todas as escravizações posteriores.",
            "b": "Obrigava os proprietários rurais a indenizarem em dinheiro todos os cativos com mais de trinta anos de idade.",
            "c": "Determinava a partilha imediata de metade dos lucros das fazendas cafeeiras com os trabalhadores da lavoura.",
            "d": "Permitia o porte de armas de fogo por libertos que ingressassem na Guarda Nacional.",
            "e": "Isentava comerciantes de tecidos do pagamento de taxas aduaneiras na alfândega do Rio de Janeiro."
        },
        "gabarito": "a",
        "resolucao": "Embora ignorada por autoridades ('lei para inglês ver'), a Lei de 1831 conferia liberdade legal a quem chegasse após sua sanção; Gama usava a lei nos tribunais para forçar os senhores a provarem que seus cativos haviam chegado antes de 1831, libertando centenas de pessoas."
    })

    # Q22 -> B
    questions.append({
        "num": 22,
        "habilidade": "EM13CHS104",
        "dificuldade": "intermediario",
        "objeto": "andre-reboucas-reforma-agraria-pos-abolicao",
        "enunciado": "Em seus escritos e conferências abolicionistas na década de 1880, o engenheiro André Rebouças antecipava as graves consequências sociais de uma emancipação que não redistribuísse terras, alertando que:",
        "opts": {
            "a": "Os ex-escravizados retornariam imediatamente aos seus reinos ancestrais no continente africano.",
            "b": "Sem acesso à terra para plantar e morar, os libertos permaneceriam sujeitos a uma escravidão disfarçada pelo endividamento e pela dependência econômica absoluta em relação aos latifundiários.",
            "c": "A economia industrial brasileira superaria a produção fabril da Alemanha antes do fim do século XIX.",
            "d": "O monopólio estatal sobre as estradas de ferro paralisaria as exportações de algodão do Nordeste.",
            "e": "Os trabalhadores imigrantes europeus organizariam revoltas armadas para restabelecer a coroa absolutista."
        },
        "gabarito": "b",
        "resolucao": "Rebouças viu com clarividência cirúrgica que a simples abolição jurídica manteria o monopólio da terra nas mãos dos barões, empurrando a população negra para a miséria e a dependência servil, profecia confirmada no pós-1888."
    })

    # Q23 -> C
    questions.append({
        "num": 23,
        "habilidade": "EM13CHS601",
        "dificuldade": "intermediario",
        "objeto": "maria-firmina-dos-reis-subjetividade-negra",
        "enunciado": "Ao analisar o romance 'Úrsula' (1859), a crítica literária destaca a personagem mãe Susana como uma criação profundamente inovadora para a literatura do romantismo brasileiro porque ela:",
        "opts": {
            "a": "Representa uma dama nobre portuguesa que financiava conventos de carmelitas descalças.",
            "b": "Atuava como espiã secreta a serviço de corsários franceses na costa do Maranhão.",
            "c": "Relata em primeira pessoa o trauma do sequestro na África, os horrores do navio negreiro e a dor da perda de sua família, humanizando a experiência da travessia atlântica sob o olhar da mulher negra.",
            "d": "Defendia a submissão voluntária dos povos indígenas aos capitães-do-mato.",
            "e": "Liderava milícias de fazendeiros armados na repressão à Revolta dos Malês em Salvador."
        },
        "gabarito": "c",
        "resolucao": "Mãe Susana é a primeira personagem da literatura brasileira a narrar a travessia atlântica em primeira pessoa, expressando a saudade de sua terra livre na África e desnudando a brutalidade inominável do tráfico negreiro."
    })

    # Q24 -> D
    questions.append({
        "num": 24,
        "habilidade": "EM13CHS601",
        "dificuldade": "intermediario",
        "objeto": "machado-de-assis-prudencio-ironia-mordaz",
        "enunciado": "No capítulo 'O Menino é Pai do Homem', de 'Memórias Póstumas de Brás Cubas' (1881), Machado de Assis narra como o protagonista, quando criança, montava no escravizado Prudêncio como se fosse um cavalo. Mais tarde, quando adulto e livre, Prudêncio é flagrado por Brás Cubas chicoteando furiosamente outro escravo na praça pública. Esse episódio machadiano ilustra:",
        "opts": {
            "a": "A adesão entusiástica dos escravizados libertos aos partidos políticos monarquistas.",
            "b": "O fracasso dos cursos de formação médica ministrados na corte imperial do Rio de Janeiro.",
            "c": "A pureza e a ingenuidade das brincadeiras infantis nas famílias aristocráticas do Segundo Reinado.",
            "d": "A reprodução da violência senhorial pelas próprias vítimas do sistema: ao conquistar a liberdade, o liberto reproduz sobre outro cativo a crueldade que sofreu, desnudando a deformação moral causada pela escravidão.",
            "e": "A eficiência das forças de segurança policial no patrulhamento de ruas do centro histórico."
        },
        "gabarito": "d",
        "resolucao": "Machado expõe a perversidade estruturante do cativeiro: a sociedade escravocrata introjeta a brutalidade de tal forma que o escravizado alforriado busca um 'escravo para si' para descarregar o chicote e sentir-se senhor."
    })

    # Q25 -> E
    questions.append({
        "num": 25,
        "habilidade": "EM13CHS104",
        "dificuldade": "intermediario",
        "objeto": "lima-barreto-policarpo-quaresma-desilusao",
        "enunciado": "Em 'Triste Fim de Policarpo Quaresma' (1915), Lima Barreto retrata o patriota ingênuo que propõe sucessivamente o tupi-guarani como língua oficial, a valorização da agricultura nacional e reformas políticas no governo de Floriano Peixoto. O desfecho trágico da personagem, condenada à morte pelo regime militar que defendia, simboliza:",
        "opts": {
            "a": "O triunfo das teorias econômicas mercantilistas sobre a expansão das ferrovias de café.",
            "b": "A superioridade cultural dos romances naturalistas franceses em relação à prosa brasileira.",
            "c": "A necessidade de modernização tecnológica das indústrias bélicas da Marinha de Guerra.",
            "d": "O sucesso da imigração alemã na colonização de vales agrícolas de Santa Catarina.",
            "e": "A falência do ufanismo nacionalista ingênuo e o autoritarismo violento da Primeira República, que esmagava o idealismo cívico e mantinha intacta a opressão oligárquica."
        },
        "gabarito": "e",
        "resolucao": "Quaresma personifica o delírio patriótico confrontado com a realidade brutal da República da Espada: a tirania de Floriano e a mesquinharia burocrática levam o herói ao fuzilamento, demonstrando o desencanto de Lima Barreto com o regime republicano."
    })

    # Q26 -> A
    questions.append({
        "num": 26,
        "habilidade": "EM13CHS601",
        "dificuldade": "intermediario",
        "objeto": "carolina-maria-de-jesus-escrita-resistencia",
        "enunciado": "Em 'Quarto de Despejo', Carolina Maria de Jesus subverte a linguagem padrão cultivada pelas academias literárias tradicionais ao:",
        "opts": {
            "a": "Utilizar uma escrita própria marcada por grafias orais, vocabulário expressivo e metáforas pungentes para relatar a realidade dos despossuídos sem a intermediação de intelectuais de classe média.",
            "b": "Traduzir poemas em latim medieval para distrair seus filhos durante a noite na favela.",
            "c": "Copiar integralmente trechos de discursos de generais do Exército publicados em gazetas diárias.",
            "d": "Adotar normas rigorosas de versificação parnasiana para descrever o preço do feijão nos armazéns.",
            "e": "Defender a expulsão de operários imigrantes das fábricas da zona leste de São Paulo."
        },
        "gabarito": "a",
        "resolucao": "A originalidade estética e sociológica de Carolina reside na sua autonomia enunciativa: uma mulher negra, favelada e semianalfabeta que se recusa a ser mero 'objeto de estudo' e se torna narradora contundente da opressão social."
    })

    # Q27 -> B
    questions.append({
        "num": 27,
        "habilidade": "EM13CHS601",
        "dificuldade": "intermediario",
        "objeto": "conceicao-evaristo-olhos-dagua-maternidade",
        "enunciado": "No conto que abre o livro 'Olhos d'Água', de Conceição Evaristo, a narradora se esforça desesperadamente para lembrar a cor dos olhos de sua mãe, confrontando a rotina de apagamento das famílias negras nas favelas. O desfecho da narrativa revela que os olhos da mãe eram:",
        "opts": {
            "a": "Castanhos escuros e fixos como retratos em molduras de madeira dourada.",
            "b": "Olhos d'água, umedecidos de lágrimas pelo choro silencioso acumulado através de gerações de privações e amor desmedido pela sobrevivência dos seus descendentes.",
            "c": "Azuis como os céus límpidos das manhãs de primavera nas montanhas de Minas Gerais.",
            "d": "Verdes como as esmeraldas lapidadas em oficinas coloniais do interior da Bahia.",
            "e": "Negros e altivos como as joias imperiais guardadas em cofres do palácio de Petrópolis."
        },
        "gabarito": "b",
        "resolucao": "A revelação comovente de 'olhos d'água' sintetiza a história de sofrimento, resistência e afeto das mulheres negras periféricas, que choram em silêncio para prover e proteger os filhos diante da miséria e da dor."
    })

    # Q28 -> C
    questions.append({
        "num": 28,
        "habilidade": "EM13CHS104",
        "dificuldade": "intermediario",
        "objeto": "ailton-krenak-humanidade-zumbi",
        "enunciado": "Em 'A Vida Não É Útil' (2020), Ailton Krenak utiliza a expressão 'humanidade zumbi' para descrever o modo de existência contemporâneo. Segundo o filósofo indígena, essa condição caracteriza-se por:",
        "opts": {
            "a": "Comunidades tradicionais que vivem isoladas nas florestas e recusam o comércio de peixes secos.",
            "b": "Bandos de forasteiros que constroem cabanas de madeira em praias desérticas do litoral norte.",
            "c": "Uma multidão de indivíduos desenraizados de seus territórios e saberes ancestrais, escravizados pela rotina de trabalho exaustivo e consumo de mercadorias supérfluas enquanto o planeta colapsa.",
            "d": "Grupos de estudantes secundaristas que protestam pacificamente contra o aumento da tarifa de trens.",
            "e": "Famílias de camponeses que praticam o cultivo coletivo de hortaliças sem o uso de defensivos agrícolas."
        },
        "gabarito": "c",
        "resolucao": "Krenak diagnostica a alienação do homem moderno ocidentalizado: seres humanos apartados da vida comunitária e da natureza, transformados em autômatos consumidores que destroem o planeta para produzir mercadorias inúteis."
    })

    # Q29 -> D
    questions.append({
        "num": 29,
        "habilidade": "EM13CHS601",
        "dificuldade": "intermediario",
        "objeto": "davi-kopenawa-critica-ao-povo-da-mercadoria",
        "enunciado": "Em diálogo com o antropólogo Bruce Albert em 'A Queda do Céu', Davi Kopenawa desconstrói a obsessão dos mineradores brancos pelo ouro, expondo a miopia ocidental ao afirmar que:",
        "opts": {
            "a": "O ouro deveria ser reservado unicamente para a confecção de armaduras de guardas florestais federais.",
            "b": "A mineração de ouro em encostas de morros protege os cursos d'água de tempestades tropicais de verão.",
            "c": "As barras de ouro depositadas em bancos suíços asseguram o aumento do volume de chuvas na Amazônia.",
            "d": "O ouro é metal frio e sem vida, que não se come nem sacia a sede; para arrancar essas pedras brilhantes do chão, os garimpeiros envenenam a água dos rios com mercúrio, matam os peixes e destroem a floresta viva.",
            "e": "Os povos originários deveriam substituir suas ferramentas de osso por machados esculpidos em pepitas de ouro bruto."
        },
        "gabarito": "d",
        "resolucao": "Kopenawa expõe o paradoxo destrutivo do capitalismo extrativista: a obsessão fetiche pelo ouro — uma pedra inerte e estéril — destrói o que realmente sustenta a vida humana: as árvores, as nascentes de água limpa, os peixes e a caça."
    })

    # Q30 -> E
    questions.append({
        "num": 30,
        "habilidade": "EM13CHS101",
        "dificuldade": "intermediario",
        "objeto": "daniel-munduruku-tempo-circular-ancestral",
        "enunciado": "Ao refletir sobre a concepção de tempo dos povos indígenas em contraste com a visão do mundo ocidental, Daniel Munduruku ressalta que as comunidades ancestrais operam sob uma lógica em que:",
        "opts": {
            "a": "O tempo é uma corrida competitiva de acumulação financeira medida pelo relógio de ponto industrial.",
            "b": "O passado deve ser totalmente apagado e esquecido para permitir o avanço veloz de rodovias de asfalto.",
            "c": "O futuro tecnológico na nuvem é a única dimensão temporal digna de celebração em reuniões de aldeia.",
            "d": "A velhice é desvalorizada como um fardo econômico improdutivo para a coletividade jovem.",
            "e": "O tempo é circular e integrado aos ciclos da natureza, onde os antepassados continuam vivos na memória dos anciãos e a infância é o tempo da aprendizagem comunitária pelo afeto e pela observação."
        },
        "gabarito": "e",
        "resolucao": "Daniel Munduruku contrapõe o tempo linear do relógio urbano (ansioso, acumulador e mercantil) ao tempo circular indígena (respeito aos ritmos biológicos, sabedoria acumulada dos velhos, histórias orais e harmonia com as estações)."
    })

    # Q31 -> A
    questions.append({
        "num": 31,
        "habilidade": "EM13CHS601",
        "dificuldade": "intermediario",
        "objeto": "eliane-potiguara-identidade-memoria-terra",
        "enunciado": "No livro 'Metade Cara, Metade Máscara' (2004), Eliane Potiguara utiliza poemas e prosa memorialística para reconstruir a história de sua avó Maria de Lourdes, expressando:",
        "opts": {
            "a": "O drama do desterro e da diáspora indígena forçada no Nordeste, onde famílias tiveram suas terras roubadas e suas identidades reprimidas, lutando para manter vivos os rituais e o orgulho potiguara.",
            "b": "A adesão irrestrita de camponeses nordestinos aos consórcios imobiliários da construção civil paulista.",
            "c": "A celebração da concessão de incentivos fiscais a multinacionais exportadoras de cana-de-açúcar.",
            "d": "A exigência do abandono de ervas medicinais tradicionais em favor de remédios sintéticos caros.",
            "e": "O incentivo à migração voluntária de comunidades litorâneas para mineradoras de carvão no Sul."
        },
        "gabarito": "a",
        "resolucao": "Eliane Potiguara relata a saga de sua família, expulsa de suas terras ancestrais na Paraíba pela violência fundiária, mostrando a resistência silenciosa de mulheres indígenas que transmitiram a memória e a dignidade aos netos."
    })

    # Q32 -> B
    questions.append({
        "num": 32,
        "habilidade": "EM13CHS101",
        "dificuldade": "intermediario",
        "objeto": "luiz-gama-imprensa-radicais-paulistas",
        "enunciado": "Durante as décadas de 1860 e 1870, Luiz Gama aliou sua atuação jurídica à militância na imprensa combativa de São Paulo, fundando e colaborando em folhas satíricas e jornais abolicionistas, tais como:",
        "opts": {
            "a": "O Diário da Noite e a Gazeta Mercantil de Ações Cambiais.",
            "b": "O Diabo Coxo e O Radical Paulistano, nos quais publicava artigos inflamados e caricaturas denunciando os horrores do tráfico clandestino de escravizados e a apatia dos magistrados.",
            "c": "O Correio das Damas de Paris e a Revista de Modas de Londres.",
            "d": "O Monitor Militar e o Boletim das Ordens Cavaleirescas de Avis.",
            "e": "A Gazeta das Feiras de Gado e o Almanaque dos Produtores de Café."
        },
        "gabarito": "b",
        "resolucao": "Ao lado do ilustrador Angelo Agostini, Luiz Gama lançou 'O Diabo Coxo' (primeiro jornal ilustrado de São Paulo) e 'O Radical Paulistano', revolucionando a imprensa com sátira política implacável contra os barões do café."
    })

    # Q33 -> C
    questions.append({
        "num": 33,
        "habilidade": "EM13CHS601",
        "dificuldade": "intermediario",
        "objeto": "andre-reboucas-engenharia-parana-abastecimento",
        "enunciado": "A genialidade profissional de André Rebouças como engenheiro manifestou-se na resolução de complexos desafios de infraestrutura no Brasil imperial, notadamente na:",
        "opts": {
            "a": "Construção de canais de irrigação de cana no vale do rio São Francisco com mão de obra cativa.",
            "b": "Instalação de turbinas de energia nuclear no litoral sul da província do Rio de Janeiro.",
            "c": "Projetação do sistema de abastecimento de água potável dos mananciais do rio D'Ouro para a cidade do Rio de Janeiro e no ousado traçado da ferrovia Curitiba-Paranaguá na Serra do Mar.",
            "d": "Fabricação de locomotivas a óleo diesel para o transporte de minério de ferro em Minas Gerais.",
            "e": "Demolição de edifícios coloniais do centro histórico para a passagem de carruagens cerimoniais."
        },
        "gabarito": "c",
        "resolucao": "André Rebouças e seu irmão Antônio enfrentaram o racismo da elite realizando façanhas técnicas históricas: salvaram o Rio de Janeiro de secas devastadoras trazendo água do rio D'Ouro e projetaram a impressionante estrada de ferro Curitiba-Paranaguá."
    })

    # Q34 -> D
    questions.append({
        "num": 34,
        "habilidade": "EM13CHS104",
        "dificuldade": "intermediario",
        "objeto": "lima-barreto-clara-dos-anjos-seducao-racismo",
        "enunciado": "No romance póstumo 'Clara dos Anjos' (1948), Lima Barreto aprofunda a análise das opressões sofridas pela mulher jovem, negra e pobre nos subúrbios cariocas da Primeira República através da personagem Clara, que é:",
        "opts": {
            "a": "Nomeada embaixatriz do Brasil junto à corte de Londres após vencer um concurso de piano.",
            "b": "Contratada como professora de gramática francesa em um tradicional colégio militar da capital.",
            "c": "Premiada com títulos de propriedades rurais por serviços prestados à Marinha de Guerra.",
            "d": "Seduzida, engravidada e covardemente abandonada por Cassi Jones, um malandro branco de classe média cuja família recorre a conexões sociais para desqualificar a vítima e escapar impune.",
            "e": "Promovida a comandante de milícias armadas nos confrontos da Revolta da Vacina de 1904."
        },
        "gabarito": "d",
        "resolucao": "Lima Barreto expõe a vulnerabilidade da jovem negra suburbana frente à impunidade da classe dominante branca: Cassi seduz jovens humildes sabendo que o preconceito de classe e raça protegerá sua honra familiar, silenciando as vítimas."
    })

    # Q35 -> E
    questions.append({
        "num": 35,
        "habilidade": "EM13CHS601",
        "dificuldade": "intermediario",
        "objeto": "machado-de-assis-ironia-narrador-aristocrata",
        "enunciado": "A originalidade estética e crítica da prosa machadiana no Segundo Reinado deve-se ao uso de narradores pertencentes à elite aristocrática (como Brás Cubas e Bento Santiago) cuja característica marcante é:",
        "opts": {
            "a": "A honestidade ingênua e o desapego total a riquezas materiais herdadas de parentes.",
            "b": "O engajamento militante em movimentos operários grevistas de fábricas têxteis paulistas.",
            "c": "O fervor religioso ultramontano e a defesa intransigente de votos monásticos perpétuos.",
            "d": "A dedicação voluntária à distribuição de alimentos gratuitos a crianças de cortiços cariocas.",
            "e": "A desfaçatez moral, o cinismo elegante e a instabilidade de julgamento, revelando de dentro as contradições, o capricho senhorial e a hipocrisia da classe dominante escravista."
        },
        "gabarito": "e",
        "resolucao": "Machado não discursa contra a elite: ele faz o próprio senhor aristocrata narrar sua vida com empáfia e cinismo, desnudando a volubilidade, o privilégio injusto e a mesquinharia moral da classe senhorial brasileira."
    })

    # Q36 -> A
    questions.append({
        "num": 36,
        "habilidade": "EM13CHS101",
        "dificuldade": "intermediario",
        "objeto": "carolina-maria-de-jesus-circulacao-internacional",
        "enunciado": "O impacto de 'Quarto de Despejo' transcendeu rapidamente as fronteiras do Brasil na década de 1960. A obra foi traduzida para mais de uma dúzia de idiomas e lida mundialmente porque:",
        "opts": {
            "a": "Ofereceu um testemunho universal e autêntico da pobreza urbana periférica no Terceiro Mundo, desmascarando a ilusão de que o desenvolvimento capitalista gerava prosperidade para todos.",
            "b": "Foi adotada como livro obrigatório de instruções de navegação náutica em academias de oficiais.",
            "c": "Defendeu a substituição de moedas nacionais por bônus de trocas emitidos por armazéns portuários.",
            "d": "Apresentou planos detalhados de pavimentação asfáltica para estradas de rodagem do interior paulista.",
            "e": "Propôs a reabertura de minas de carvão vegetal desativadas na serra da Mantiqueira."
        },
        "gabarito": "a",
        "resolucao": "A voz contundente de Carolina mostrou ao mundo a ferida aberta da urbanização excludente latino-americana: enquanto o país inaugurava Brasília com ufanismo moderno, milhões de pessoas catavam papel para não morrer de fome."
    })

    # Q37 -> B
    questions.append({
        "num": 37,
        "habilidade": "EM13CHS601",
        "dificuldade": "intermediario",
        "objeto": "conceicao-evaristo-insubmissas-lagrimas",
        "enunciado": "Em 'Insubmissas Lágrimas de Mulheres' (2011), Conceição Evaristo reúne contos em que a narradora colhe depoimentos de mulheres negras de diferentes origens. Essa tessitura literária caracteriza-se pela:",
        "opts": {
            "a": "Proibição da representação de emoções de dor e sofrimento físico em textos poéticos.",
            "b": "Recusa em tratar as dores femininas como sinônimo de fraqueza ou vitimização passiva, transformando o choro e a memória compartilhada em força insubmissa de superação e solidariedade coletiva.",
            "c": "Citação literal de códigos de leis tributárias em todos os parágrafos de abertura dos capítulos.",
            "d": "Defesa intransigente da censura prévia de publicações acadêmicas e teses de pós-graduação.",
            "e": "Exaltação de heróis militares que combateram levantes armados de camponeses no sertão."
        },
        "gabarito": "b",
        "resolucao": "As lágrimas não são de rendição, mas insubmissas: Evaristo subverte o choro da mulher negra humilhada em ato político de cura, denúncia da violência doméstica e racial e afirmação coletiva de sobrevivência."
    })

    # Q38 -> C
    questions.append({
        "num": 38,
        "habilidade": "EM13CHS104",
        "dificuldade": "intermediario",
        "objeto": "ailton-krenak-critica-ao-antropocentrismo",
        "enunciado": "Ao dialogar com as visões cosmológicas de seu povo e de outros grupos originários, Ailton Krenak desafia a hierarquia antropocêntrica ocidental sustentando que:",
        "opts": {
            "a": "Os animais silvestres devem ser domesticados e comercializados em feiras urbanas de artesanato.",
            "b": "A tecnologia de exploração de madeira nobre representa o único motor de emancipação das aldeias.",
            "c": "Rios, montanhas, florestas e ventos não são coisas inertes ou paisagens decorativas, mas seres vivos dotados de personalidade e parentesco cósmico com a humanidade, devendo ser respeitados como avós e pais.",
            "d": "A extração de areia em leitos de rios navegáveis fortalece a estabilidade das cheias fluviais.",
            "e": "A urbanização com arranha-céus constitui a forma superior de organização social do planeta."
        },
        "gabarito": "c",
        "resolucao": "Krenak lembra que para o povo Krenak o rio Doce (Watu) é seu avô, uma pessoa com quem conversam; conceber a natureza como parente desmonta a arrogância antropocêntrica que autorizou o desastre da mineração na bacia do rio Doce."
    })

    # Q39 -> D
    questions.append({
        "num": 39,
        "habilidade": "EM13CHS601",
        "dificuldade": "intermediario",
        "objeto": "davi-kopenawa-xawara-epidemia-fumaca",
        "enunciado": "O conceito de *xawara*, exposto por Davi Kopenawa em 'A Queda do Céu', refere-se simultaneamente à:",
        "opts": {
            "a": "Técnica tradicional de pesca com arco utilizada em riachos de águas rasas na estação da seca.",
            "b": "Tradução de textos poéticos em língua francesa realizada por professores em colégios da capital.",
            "c": "Construção de malocas circulares de palha projetadas para resistir a vendavais de tempestades.",
            "d": "Fumaça envenenada exalada pela queima do ouro e pelo maquinário do homem branco, portadora invisível de epidemias, malária e destruição que contamina e adoece os corpos e a floresta.",
            "e": "Doação de alimentos cultivados em hortas comunitárias para visitantes estrangeiros de passagem."
        },
        "gabarito": "d",
        "resolucao": "Xawara é a fumaça de metal da mineração e da queima de mercúrio; na visão xamânica Yanomami, essa fumaça tóxica é a respiração da morte do homem branco que espalha sarampo, gripe e malária, dizimando os povos da floresta."
    })

    # Q40 -> E
    questions.append({
        "num": 40,
        "habilidade": "EM13CHS101",
        "dificuldade": "intermediario",
        "objeto": "maria-firmina-dos-reis-gupeva-escritos",
        "enunciado": "Além de 'Úrsula', Maria Firmina dos Reis escreveu o conto 'Gupeva' (1861) e versos poéticos em 'Cantos à beira-mar' (1871), destacando-se também como educadora no Maranhão por:",
        "opts": {
            "a": "Proibir a entrada de alunas do sexo feminino em salas de aula de alfabetização no interior da província.",
            "b": "Exigir o pagamento de anuidades em moedas de ouro para o ensino de cálculo geométrico a fazendeiros.",
            "c": "Condicionar a matrícula escolar à apresentação de certificados de pureza de sangue aristocrático.",
            "d": "Impedir a circulação de livros impressos na corte imperial em bibliotecas públicas de São Luís.",
            "e": "Fundar a primeira escola mista e gratuita de sua província, oferecendo instrução a meninos e meninas pobres sem discriminação social em uma época em que tal prática causava escândalo na sociedade patriarcal."
        },
        "gabarito": "e",
        "resolucao": "Maria Firmina foi uma educadora revolucionária: em 1880, em Maçaricó (Maranhão), fundou uma escola gratuita e mista (meninos e meninas juntos na mesma sala), desafiando a moral conservadora da época."
    })

    # ==========================================
    # NÍVEL DIFÍCIL (Questões 41 a 60)
    # Ciclo: A, B, C, D, E
    # Com 3 Etapas (- **Etapa 1:**, - **Etapa 2:**, - **Etapa 3:**)
    # ==========================================

    # Q41 -> A
    questions.append({
        "num": 41,
        "habilidade": "EM13CHS101",
        "dificuldade": "dificil",
        "objeto": "analise-comparativa-luiz-gama-andre-reboucas",
        "enunciado": "Considere o texto a seguir:\\n\\n'Enquanto Luiz Gama atacava as entranhas jurídicas do sistema escravista a partir das salas de audiência do fórum paulista e das páginas satíricas da imprensa popular, André Rebouças articulava a alta política no Rio de Janeiro e concebia a engenharia socioeconômica da emancipação.'\\n\\nA comparação entre a atuação de Luiz Gama e André Rebouças revela que o abolicionismo negro no século XIX:",
        "opts": {
            "a": "Não foi um movimento monolítico, mas sim uma rede estratégica e multifacetada que combinou o ativismo jurídico radical e popular nos tribunais com a formulação de projetos estruturantes de modernização e reforma agrária para o país.",
            "b": "Dependeu exclusivamente da generosidade financeira e das diretrizes políticas formuladas pela família imperial brasileira.",
            "c": "Restringiu-se à organização de fugas armadas em plantações de café sem qualquer diálogo com a ordem legal ou a imprensa.",
            "d": "Defendeu a manutenção indefinida da monarquia constitucional como único regime capaz de garantir a integridade dos quilombos.",
            "e": "Rejeitou terminantemente a concessão de terras ou instrução pública aos ex-escravizados no período do pós-abolição."
        },
        "gabarito": "a",
        "resolucao_etapas": [
            "Analisar o perfil e a atuação de Luiz Gama: atuação combativa como rábula, foco na liberdade imediata dos escravizados via tribunais e sátira popular na imprensa, mobilizando estudantes e o povo comum.",
            "Analisar o perfil e a atuação de André Rebouças: circulação nos círculos letrados e de engenharia da corte, capacidade de articulação financeira e política na Confederação Abolicionista e visão socioeconômica de longo prazo ('democracia rural').",
            "Sintetizar que o abolicionismo protagonizado por negros articulou diferentes frentes complementares (jurídica, popular, institucional, técnica e agrária), confirmando com exatidão a alternativa A."
        ]
    })

    # Q42 -> B
    questions.append({
        "num": 42,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "ursula-pioneirismo-romance-antiescravista-comparado",
        "enunciado": "Ao comparar 'Úrsula' (1859), de Maria Firmina dos Reis, com obras antiescravistas consagradas do romantismo brasileiro (como 'A Escrava Isaura', de Bernardo Guimarães, publicado em 1875), a crítica literária contemporânea ressalta uma divergência conceitual fundamental:\\n\\nEnquanto Bernardo Guimarães construiu sua heroína escravizada como uma jovem branca de cabelos lisos e modos aristocráticos para torná-la simpática aos leitores brancos da corte, Maria Firmina dos Reis:",
        "opts": {
            "a": "Defendeu que o cativeiro era uma punição divina justificada pelas escrituras sagradas do Antigo Testamento.",
            "b": "Concedeu protagonismo humanizado a personagens negros de pele retinta (como Túlio e Susana), denunciando a desumanização do cativeiro a partir da voz e da dignidade interior daqueles que vivenciaram a escravização.",
            "c": "Optou por omitir qualquer referência aos castigos físicos aplicados nos troncos e senzalas das fazendas.",
            "d": "Exigiu a expulsão compulsória de todas as famílias católicas maranhenses que possuíssem criados domésticos.",
            "e": "Construiu um enredo policial em que a escravidão era apresentada como uma relação contratual harmoniosa."
        },
        "gabarito": "b",
        "resolucao_etapas": [
            "Examinar a convenção do romantismo tradicional em 'A Escrava Isaura': a simpatia do leitor burguês era conquistada embranquecendo a escrava (pele clara, educação refinada), o que evitava confrontar o racismo antinegro.",
            "Examinar a transgressão estética em 'Úrsula': Maria Firmina não disfarça a negritude dos personagens; Túlio e Susana são negros e assumem o papel de sujeitos morais elevados, generosos e conscientes da injustiça brutal que sofrem.",
            "Concluir que Maria Firmina desferiu um golpe pioneiro na literatura nacional ao conferir agência, humanidade e espessura psicológica ao povo negro escravizado, atestando a alternativa B."
        ]
    })

    # Q43 -> C
    questions.append({
        "num": 43,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "machado-de-assis-critica-social-sutil-ensaio-schwarz",
        "enunciado": "Nos ensaios 'As Idéias Fora do Lugar' e 'Um Mestre na Periferia do Capitalismo', o crítico Roberto Schwarz analisa a obra de Machado de Assis demonstrando que o escritor captou as contradições fundamentais do Brasil do século XIX porque:",
        "opts": {
            "a": "Defendia a cópia mecânica das instituições parlamentares britânicas para governar as províncias do interior.",
            "b": "Acreditava que o positivismo comteano havia solucionado todos os dilemas educacionais da sociedade imperial.",
            "c": "Representou literariamente o choque entre as ideias liberais europeias de liberdade e progresso e a realidade estrutural da escravidão e do favor paternalista, desvelando a volubilidade e o cinismo da elite dominante.",
            "d": "Rejeitou a escrita ficcional para redigir apenas laudos técnicos sobre o cultivo da cana-de-açúcar.",
            "e": "Exaltou a bravura militar dos generais monarquistas durante as campanhas platinas de meados do século."
        },
        "gabarito": "c",
        "resolucao_etapas": [
            "Compreender a tese de Roberto Schwarz sobre Machado de Assis: a elite brasileira adotava o vocabulário iluminista europeu de direitos, mas mantinha o cativeiro e a relação servil do favor clientelista.",
            "Analisar como a forma literária machadiana espelha essa contradição: os narradores de Machado (caprichosos e volúveis) usam a filosofia e o bom tom liberal apenas como enfeite para justificar seus privilégios egoístas e o domínio sobre os despossuídos.",
            "Deduzir que Machado realizou a mais profunda crítica sociológica do Brasil oitocentista através de sua prosa irônica e elegante, confirmando a alternativa C."
        ]
    })

    # Q44 -> D
    questions.append({
        "num": 44,
        "habilidade": "EM13CHS104",
        "dificuldade": "dificil",
        "objeto": "lima-barreto-tensao-canone-e-suburbio",
        "enunciado": "Ao confrontar os cânones estéticos vigentes na Belle Époque carioca (dominados pelo parnasianismo e pela afetação beletrista), Lima Barreto pagou um alto preço em vida por sua opção artística e política. Essa tensão manifestou-se no fato de que:",
        "opts": {
            "a": "Suas obras foram imediatamente adotadas como leituras obrigatórias nas academias navais da marinha imperial.",
            "b": "Recebeu prêmios internacionais de literatura concedidos por governos absolutistas da Europa oriental.",
            "c": "Foi eleito presidente perpétuo da Academia Brasileira de Letras com aclamação unânime de seus pares.",
            "d": "Foi marginalizado pela crítica tradicional, recusado três vezes pela Academia Brasileira de Letras e perseguido pela pobreza, pelo racismo institucional e pela internação psiquiátrica em hospícios da capital.",
            "e": "Financiou a impressão clandestina de jornais de apoio à restauração da monarquia parlamentar dos Bragança."
        },
        "gabarito": "d",
        "resolucao_etapas": [
            "Identificar o projeto estético de Lima Barreto: escrever em linguagem despojada, coloquial e direta ('escrever para ser compreendido'), retratando o subúrbio e a miséria do negro e do mestiço na capital republicana.",
            "Analisar a reação da elite letrada da época: os beletristas e bacharéis desqualificavam seu estilo acusando-o de 'descuidado' e 'vulgar', recusando repetidamente seu ingresso na Academia Brasileira de Letras.",
            "Concluir que Lima Barreto vivenciou na própria pele a exclusão racista e de classe que retratava em seus livros, vindo a falecer na miséria aos 41 anos, validando a alternativa D."
        ]
    })

    # Q45 -> E
    questions.append({
        "num": 45,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "carolina-maria-de-jesus-epistemicidio-editorial",
        "enunciado": "Considere o fragmento de 'Quarto de Despejo':\\n\\n'Quando eu não tinha nada para comer, em vez de xingar os políticos, eu catava papel e escrevia. (...) A tontura da fome é pior do que a do álcool. (...) O Brasil precisa ser dirigido por uma pessoa que já passou fome. A fome também é professora.'\\n\\nA trajetória editorial e crítica de Carolina Maria de Jesus no pós-1960 elucida o fenômeno que a sociologia contemporânea denomina de 'epistemicídio' porque:",
        "opts": {
            "a": "A autora recebeu incentivos financeiros do Ministério da Educação para ministrar palestras em universidades dos Estados Unidos.",
            "b": "O mercado editorial brasileiro republicou integralmente todas as suas obras poéticas e peças teatrais em edições populares.",
            "c": "Seus cadernos manuscritos foram adquiridos pelo Banco do Brasil e protegidos sob sigilo militar definitivo.",
            "d": "As lideranças operárias industriais rejeitaram seus relatos por considerá-los excessivamente centrados na vida rural sertaneja.",
            "e": "Após o sucesso pontual de 'Quarto de Despejo' (tratado como uma anomalia folclórica de consumo passageiro), o sistema literário e a elite cultural rejeitaram seus romances, romances musicais e poesias posteriores, relegando a escritora ao esquecimento e à miséria material até sua morte."
        },
        "gabarito": "e",
        "resolucao_etapas": [
            "Compreender a recepção inicial de 'Quarto de Despejo': a elite e a imprensa trataram o diário de Carolina como produto exótico e espetaculoso de uma catadora de papel.",
            "Analisar o que ocorreu com sua produção posterior: quando Carolina quis se afirmar como escritora de ficção, poesia e teatro (obras como 'Casa de Alvenaria', 'Pedaços da Fome' e 'Provérbios'), a crítica e as editoras lhe viraram as costas.",
            "Deduzir que essa rejeição exemplifica o epistemicídio: o sistema não aceitou que uma mulher negra favelada ultrapassasse o lugar de 'testemunha da miséria' para se constituir em intelectual e artista autônoma, atestando a alternativa E."
        ]
    })

    # Q46 -> A
    questions.append({
        "num": 46,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "conceicao-evaristo-poncia-vicencio-identidade",
        "enunciado": "No romance 'Ponciá Vicêncio' (2003), Conceição Evaristo constrói uma narrativa densa sobre as marcas intergeracionais da escravidão. A saga da família Vicêncio — marcada pelo avô que cortou as próprias orelhas no cativeiro, pela perda da terra camponesa e pelo silêncio de Ponciá na cidade grande — desvela:",
        "opts": {
            "a": "O drama existencial e social da população negra no pós-abolição, onde a perda das raízes ancestrais e a exclusão econômica metropolitana geram um processo de esvaziamento da memória que só é superado pela reconstrução dos laços familiares e comunitários.",
            "b": "A euforia com as facilidades de crédito financeiro concedidas a migrantes rurais nas agências bancárias.",
            "c": "O papel civilizador das fazendas cafeeiras no acolhimento de famílias de camponeses libertos sem terra.",
            "d": "A vitória pacífica da classe trabalhadora fabril na conquista do controle acionário de indústrias automotivas.",
            "e": "A total indiferença dos descendentes de escravizados em relação ao legado e ao sofrimento de seus antepassados."
        },
        "gabarito": "a",
        "resolucao_etapas": [
            "Analisar o percurso da personagem Ponciá: ela sai do campo em busca de vida melhor na metrópole, mas depara-se com o subemprego, a solidão e uma dormência profunda na alma provocada pelo racismo e pelo apagamento de suas origens.",
            "Compreender o simbolismo do avô Vicêncio e da mãe: a automutilação do avô sintetiza o protesto mudo contra a tirania da escravidão, enquanto o reencontro com o irmão e a memória devolve o sentido de existência a Ponciá.",
            "Concluir que Conceição Evaristo articula história e subjetividade, demonstrando que a cura do trauma escravista exige o resgate da identidade ancestral e comunitária, confirmando a alternativa A."
        ]
    })

    # Q47 -> B
    questions.append({
        "num": 47,
        "habilidade": "EM13CHS104",
        "dificuldade": "dificil",
        "objeto": "ailton-krenak-constituinte-1987-artigos-231-232",
        "enunciado": "A atuação articulada do movimento indígena na Assembleia Nacional Constituinte de 1987–1988 (liderada por nomes como Ailton Krenak, Marcos Terena e Álvaro Tukano) provocou uma ruptura revolucionária no Direito brasileiro ao conquistar os Artigos 231 e 232 da Constituição Federal. Essa conquista jurídica rompeu definitivamente com:",
        "opts": {
            "a": "O sistema presidencialista de governo em proveito de um regime parlamentarista misto.",
            "b": "O regime tutelar e assimilacionista do antigo Estatuto do Índio, que tratava os povos originários como sujeitos legalmente incapazes e previa seu desaparecimento gradual pela integração à sociedade nacional.",
            "c": "O direito de voto universal e secreto para os cidadãos maiores de dezesseis anos de idade.",
            "d": "A cobrança de impostos sobre o consumo de produtos essenciais da cesta básica de alimentos.",
            "e": "A divisão federativa do território nacional entre estados membros e municípios autônomos."
        },
        "gabarito": "b",
        "resolucao_etapas": [
            "Examinar a legislação anterior (Código Civil de 1916 e Lei 6.001/1973 - Estatuto do Índio): os indígenas eram considerados 'relativamente incapazes' e tutelados pela União (Funai), com a meta explícita de serem 'assimilados' até deixarem de existir como etnias diferenciadas.",
            "Compreender a inovação da CF/88 nos arts. 231 e 232: reconheceu-se aos indígenas sua organização social, costumes, línguas, crenças e os direitos originários sobre as terras que tradicionalmente ocupam, assegurando a eles capacidade jurídica plena para pleitear em juízo sem tutela governamental.",
            "Concluir que a Carta de 1988 consagrou a permanência eterna e autônoma dos povos indígenas no Brasil, validando a alternativa B."
        ]
    })

    # Q48 -> C
    questions.append({
        "num": 48,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "davi-kopenawa-queda-do-ceu-alerta-xamânico",
        "enunciado": "Em 'A Queda do Céu', Davi Kopenawa formula um alerta cósmico que ultrapassa a denúncia imediata do garimpo em Roraima para alcançar a sobrevivência de toda a espécie humana no planeta Terra:\\n\\n'Quando todos os xamãs tiverem morrido e a floresta for totalmente derrubada, não haverá mais quem segure os espíritos xapiri nem quem afaste os ventos pestilentos. O céu ficará pesado demais e desabará, esmagando brancos e Yanomami juntos.'\\n\\nDo ponto de vista filosófico e geopolítico, a mensagem de Kopenawa propõe:",
        "opts": {
            "a": "A transferência compulsória de populações urbanas do Sudeste para reservas florestais da bacia amazônica.",
            "b": "O abandono de toda e qualquer pesquisa biomédica em prol de orações místicas coletivas nas metrópoles.",
            "c": "Que a sabedoria xamânica e a preservação dos territórios indígenas constituem um serviço ecológico e existencial vital para o equilíbrio climático global e a sustentabilidade de todo o ecossistema planetário.",
            "d": "O fechamento de rotas marítimas internacionais entre o porto de Manaus e os mercados asiáticos de grãos.",
            "e": "A conversão forçada de garimpeiros ilegais em guardas municipais desarmados na capital do estado."
        },
        "gabarito": "c",
        "resolucao_etapas": [
            "Compreender a metáfora xamânica da 'queda do céu': não se trata de uma lenda infantil, mas de uma sofisticada teoria ecológica sobre os limites do sistema Terra.",
            "Articular a tese Yanomami com as ciências do clima contemporâneas: os povos originários são os guardiões dos rios voadores e da cobertura vegetal que regem o regime de chuvas e o resfriamento térmico do planeta.",
            "Deduzir que Kopenawa demonstra que a sobrevivência dos povos indígenas e da floresta amazônica é condição indispensável para impedir a catástrofe climática global que afetará toda a humanidade, confirmando a alternativa C."
        ]
    })

    # Q49 -> D
    questions.append({
        "num": 49,
        "habilidade": "EM13CHS101",
        "dificuldade": "dificil",
        "objeto": "daniel-munduruku-pedagogia-da-alteridade",
        "enunciado": "Considere a reflexão de Daniel Munduruku sobre o ensino escolar:\\n\\n'A escola brasileira ainda tem enorme dificuldade de conviver com o diferente. Quando ensina sobre os indígenas, costuma colocá-los no passado colonial, nus na praia esperando Cabral desembarcar. Desconhece o indígena de terno no plenário, a médica indígena, o advogado indígena, o professor doutor indígena.'\\n\\nA crítica de Munduruku aponta para a necessidade urgente de uma 'pedagogia da alteridade' capaz de:",
        "opts": {
            "a": "Impedir que estudantes indígenas frequentem cursos de pós-graduação e ciências exatas em capitais.",
            "b": "Substituir todas as bibliotecas escolares por acervos de manuscritos jurídicos do período provincial.",
            "c": "Proibir o debate sobre direitos territoriais em salas de aula das redes estaduais de ensino médio.",
            "d": "Superar a visão anacrônica e essencialista do indígena como fóssil histórico do passado, reconhecendo sua contemporaneidade, dinamismo cultural e protagonismo profissional ativo na sociedade atual.",
            "e": "Eliminar o ensino de ciências humanas dos currículos oficiais de formação de professores da educação básica."
        },
        "gabarito": "d",
        "resolucao_etapas": [
            "Identificar o problema apontado por Munduruku: a representação curricular engessada que só reconhece como 'índio autêntico' aquele que vive isolado, nu e na floresta do século XVI.",
            "Compreender a dinâmica da cultura: os povos indígenas utilizam roupas, internet, câmeras e universidades sem perder sua identidade, cosmologia e compromisso com seu povo.",
            "Concluir que uma educação antirracista e emancipatória deve ensinar a diversidade dos povos originários no presente como sujeitos de direitos e saberes contemporâneos, atestando a alternativa D."
        ]
    })

    # Q50 -> E
    questions.append({
        "num": 50,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "eliane-potiguara-feminismo-indigena-interseccional",
        "enunciado": "No manifesto 'A Mulher Indígena e a Colonização', Eliane Potiguara analisa as camadas de violência que recaem historicamente sobre a mulher originária:\\n\\n'A mulher indígena foi a primeira a ser estuprada na colonização, a primeira a ser escravizada e a primeira a ser expropriada de seus filhos e de sua terra ancestral.'\\n\\nA articulação entre gênero, etnicidade e desapropriação territorial na obra de Eliane Potiguara constitui um dos pilares do chamado 'feminismo comunitário e indígena', que se distingue dos feminismos liberais ocidentais porque:",
        "opts": {
            "a": "Defende que a ascensão individual a cargos corporativos de chefia é o único objetivo político das mulheres.",
            "b": "Nega a existência de conflitos fundiários em áreas de fronteira agropecuária do interior do país.",
            "c": "Exige o fim do direito à saúde pública reprodutiva para mães que residam em aldeias ribeirinhas.",
            "d": "Propõe o cancelamento de títulos de demarcação territorial conquistados na vigência da Constituição de 1988.",
            "e": "Compreende que o corpo da mulher e o território da terra são inseparáveis: a luta contra a opressão de gênero não pode ocorrer sem a demarcação e a proteção coletiva da terra-mãe contra a invasão predatória."
        },
        "gabarito": "e",
        "resolucao_etapas": [
            "Contrastar o feminismo liberal urbano (foco na igualdade salarial corporativa, direitos individuais abstratos e representatividade no mercado) com o feminismo indígena e comunitário.",
            "Compreender o conceito de corpo-território formulado por autoras como Eliane Potiguara: a invasão da terra indígena pelo garimpo, pelo agronegócio e por grileiros traduz-se imediatamente em estupro, contaminação por mercúrio e morte de mulheres e crianças indígenas.",
            "Concluir que para as mulheres originárias defender seus corpos significa indissociavelmente defender a floresta e seus territórios ancestrais demarcados, confirmando a alternativa E."
        ]
    })

    # Q51 -> A
    questions.append({
        "num": 51,
        "habilidade": "EM13CHS101",
        "dificuldade": "dificil",
        "objeto": "luiz-gama-rabula-oratoria-tribunais",
        "enunciado": "Considere o registro histórico sobre a oratória de Luiz Gama em um julgamento do Tribunal do Júri em São Paulo:\\n\\n'O escravo que mata o senhor, seja em que circunstância for, mata sempre em legítima defesa. Porque a escravidão é um crime permanente de roubo da pessoa humana cometido a mão armada.'\\n\\nA tese jurídica defendida com audácia por Luiz Gama nas cortes provinciais provocava pânico na aristocracia escravista porque:",
        "opts": {
            "a": "Invertia a ordem moral e jurídica da época: em vez de tratar a fuga ou a revolta do cativo como delito penal, classificava o próprio direito de propriedade senhorial sobre outro ser humano como uma agressão ilegítima contínua, legitimando a insurreição.",
            "b": "Exigia a entrega do porto de Santos a esquadras de guerra navais da coroa britânica.",
            "c": "Defendia a condenação compulsória de todos os advogados brancos formados na Faculdade do Largo de São Francisco.",
            "d": "Propunha o fechamento de quartéis do Exército imperial em cidades do litoral paulista.",
            "e": "Incentivava os juízes a dobrarem as multas aplicadas aos proprietários de fábricas têxteis."
        },
        "gabarito": "a",
        "resolucao_etapas": [
            "Examinar a ousadia conceitual do argumento de Luiz Gama: para o Direito imperial escravista, o senhor tinha direito de propriedade sagrado e o escravo desobediente cometia crime de insurreição punível com a forca ou galés.",
            "Analisar o argumento da legítima defesa perpétua: Gama demonstrava que o cativeiro era sequestro contínuo; logo, a resistência violenta do escravizado nada mais era do que o exercício do direito natural de autodefesa contra uma agressão armada permanente.",
            "Deduzir que essa tese desarmava moralmente os jurados e abalava os alicerces jurídicos da escravidão no coração da província cafeeira, validando a alternativa A."
        ]
    })

    # Q52 -> B
    questions.append({
        "num": 52,
        "habilidade": "EM13CHS104",
        "dificuldade": "dificil",
        "objeto": "andre-reboucas-exilio-monarquia-fidelidade",
        "enunciado": "Após a Proclamação da República em 15 de novembro de 1889, André Rebouças tomou a decisão drástica de acompanhar a família imperial brasileira no exílio para a Europa, recusando-se a colaborar com o novo regime militar. Esse posicionamento de Rebouças fundamentava-se em:",
        "opts": {
            "a": "Seu desprezo completo pelo destino das famílias de trabalhadores libertos no Vale do Paraíba.",
            "b": "Sua profunda desilusão com o golpe militar oligárquico de 1889, que considerava uma manobra dos latifundiários e cafeicultores escravistas ressentidos com a Lei Áurea para barrar a reforma agrária e consolidar o poder das elites tradicionais.",
            "c": "Planos secretos de restauração absolutista que pretendiam coroar príncipes alemães no Rio de Janeiro.",
            "d": "Convites oficiais do Ministério das Finanças da França para administrar fábricas de armamentos pesados.",
            "e": "Seu desejo pessoal de construir ferrovias transcontinentais na Sibéria oriental."
        },
        "gabarito": "b",
        "resolucao_etapas": [
            "Compreender a leitura política de André Rebouças sobre o 15 de novembro: para ele, a República não foi proclamada pelo povo, mas por uma aliança de militares positivistas e barões do café ('republicanos de última hora') enfurecidos com a monarquia por ter assinado a abolição sem indenização.",
            "Identificar sua fidelidade a D. Pedro II e à princesa Isabel: Rebouças via no imperador um aliado da causa abolicionista e percebeu que a nova República nascia manchada pelo compromisso oligárquico de não realizar reformas sociais.",
            "Concluir que seu autoexílio (que terminou tristemente com seu suicídio na ilha da Madeira em 1898) foi um protesto doloroso contra o destino conservador e excludente da República brasileira, confirmando a alternativa B."
        ]
    })

    # Q53 -> C
    questions.append({
        "num": 53,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "maria-firmina-dos-reis-resgate-memoria-historiografia",
        "enunciado": "O pioneirismo de Maria Firmina dos Reis no Maranhão oitocentista permaneceu esquecido pela historiografia literária tradicional por mais de um século, sendo redescoberto apenas a partir da década de 1970 por pesquisadores como Horácio de Almeida e Nascimento Morais Filho. As causas estruturais desse apagamento histórico residem na:",
        "opts": {
            "a": "Ausência de imprensa periódica ou tipografias na cidade de São Luís no século XIX.",
            "b": "Destruição acidental de todos os exemplares de 'Úrsula' em um incêndio ocorrido na Biblioteca Nacional.",
            "c": "Interseção entre machismo patriarcal, racismo institucional e centralismo geográfico, que marginalizou a produção de uma mulher negra e provinciana cujos textos desafiavam frontalmente a moral escravista dominante.",
            "d": "Proibição formal da leitura de romances de ficção imposta por decretos papais do Vaticano.",
            "e": "Decisão voluntária da própria escritora de não registrar suas obras em repartições públicas cartorárias."
        },
        "gabarito": "c",
        "resolucao_etapas": [
            "Analisar as engrenagens da formação do cânone literário brasileiro: controlado por homens, brancos, residentes na corte do Rio de Janeiro ou em São Paulo, vinculados a redes acadêmicas e políticas conservadoras.",
            "Identificar os fatores de exclusão que incidiram sobre Maria Firmina: ela era mulher em um meio literário misógino, negra em uma sociedade racista e radicada no Maranhão em um momento de perda de influência econômica do Nordeste para o Sudeste cafeeiro.",
            "Concluir que seu esquecimento não foi fruto do acaso, mas de um processo deliberado de silenciamento de uma voz transgressora que não se curvava ao cânone colonialista, atestando a alternativa C."
        ]
    })

    # Q54 -> D
    questions.append({
        "num": 54,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "machado-de-assis-critica-ao-darwinismo-social",
        "enunciado": "Em 'Quincas Borba' (1891), Machado de Assis ironiza as teorias do Darwinismo Social e do evolucionismo biológico do século XIX por meio da filosofia delirante do 'Humanitismo', formulada pelo filósofo Quincas Borba. O lema central dessa filosofia fictícia — 'Ao vencedor, as batatas!' — expressa uma sátira mordaz porque:",
        "opts": {
            "a": "Propõe a distribuição compulsória de tubérculos a todos os operários grevistas de ferrovias inglesas.",
            "b": "Critica a política monetária de emissão de moeda fiduciária adotada durante a crise do Encilhamento.",
            "c": "Celebra a harmonia comunitária e a fraternidade cristã entre camponeses no sertão das Alagoas.",
            "d": "Desmascara a tese spenceriana da 'sobrevivência do mais apto' como uma racionalização cínica e desumanizadora que apenas servia para legitimar o egoísmo, a espoliação e a destruição do mais fraco pelos poderosos.",
            "e": "Exige o fechamento de manicômios judiciais em benefício de tratamentos fitoterápicos de repouso."
        },
        "gabarito": "d",
        "resolucao_etapas": [
            "Compreender a parábola das duas tribos famintas e do campo de batatas inventada por Quincas Borba: se as duas tribos dividissem as batatas, ambas morreriam de fome; logo, a guerra e o extermínio de uma pela outra é celebrada como a marcha 'triunfal' do Humanitismo.",
            "Identificar o alvo da ironia machadiana: o Darwinismo Social e a moral burguesa utilitarista que consideravam a eliminação dos mais fracos e dos povos colonizados como sinal de progresso natural da civilização.",
            "Deduzir que Machado ridiculariza a pretensão científica da elite de disfarçar a barbárie sob o manto da evolução biológica, confirmando a alternativa D."
        ]
    })

    # Q55 -> E
    questions.append({
        "num": 55,
        "habilidade": "EM13CHS104",
        "dificuldade": "dificil",
        "objeto": "lima-barreto-diario-do-hospicio-cemiterio-dos-vivos",
        "enunciado": "Em 'Diário do Hospício' e 'O Cemitério dos Vivos' (escritos em 1919–1920 durante suas internações no Hospital Nacional de Alienados, na Praia Vermelha), Lima Barreto realizou um testemunho pungente e pioneiro na literatura brasileira ao denunciar que o hospício republicano funcionava como:",
        "opts": {
            "a": "Uma estalagem de luxo para aristocratas que desejavam repousar após os trabalhos parlamentares.",
            "b": "Uma escola técnica de enfermagem voltada para a capacitação de imigrantes espanhóis e portugueses.",
            "c": "Um departamento diplomático reservado para a recepção de autoridades de países vizinhos da América do Sul.",
            "d": "Um quartel disciplinar do Exército encarregado de treinar tropas de infantaria para combates no exterior.",
            "e": "Um depósito social eugenista destinado a encarcerar, vigiar e silenciar os indesejados da República: pobres, negros, alcoólatras, desempregados e rebeldes que maculavam a paisagem higienizada da capital federal."
        },
        "gabarito": "e",
        "resolucao_etapas": [
            "Analisar a experiência carcerária relatada por Lima Barreto no manicômio da Praia Vermelha: a ausência de tratamentos médicos reais, a violência dos enfermeiros e o confinamento de massas humanas sem dignidade.",
            "Identificar o perfil social dos internados descrito no livro: a esmagadora maioria dos asilados era composta por negros, mestiços e mendigos que a política sanitarista e policial varria das ruas para projetar uma imagem 'civilizada' do Rio de Janeiro.",
            "Concluir que Lima Barreto antecipou a crítica da psiquiatria e do controle biopolítico das populações marginalizadas, confirmando a alternativa E."
        ]
    })

    # Q56 -> A
    questions.append({
        "num": 56,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "carolina-maria-de-jesus-politica-do-despejo",
        "enunciado": "A metáfora do 'quarto de despejo', formulada por Carolina Maria de Jesus em 1960 para conceituar a favela, revelou-se um instrumento sociológico de altíssima precisão espacial ao articular que:\\n\\n'A cidade moderna é a casa nobre da classe dominante. O centro elegante com suas avenidas iluminadas é a sala de visitas; os bairros nobres e ajardinados são a sala de jantar e os quartos de dormir; e a favela é o quarto de despejo, o cômodo dos fundos onde a metrópole atira as coisas velhas, quebradas e incômodas que prefere esconder.'\\n\\nEssa formulação teórica de Carolina é precursora dos debates urbanísticos contemporâneos sobre:",
        "opts": {
            "a": "A segregação socioespacial urbana, a periferização compulsória e o racismo ambiental, desvelando como o planejamento urbano capitalista empurra populações negras e empobrecidas para áreas desprovidas de saneamento e infraestrutura.",
            "b": "A necessidade de tombamento arquitetônico de fábricas metalúrgicas inativas em capitais industriais.",
            "c": "O projeto de substituição compulsória de transportes sobre trilhos por ônibus movidos a eletricidade.",
            "d": "A concessão de incentivos fiscais para a construção de shopping centers em regiões de proteção ambiental.",
            "e": "A padronização das cores de edifícios residenciais para fins de vigilância aérea por satélites civis."
        },
        "gabarito": "a",
        "resolucao_etapas": [
            "Compreender a analogia da casa e do quarto de despejo concebida por Carolina: a favela não é uma anomalia isolada, mas a engrenagem oculta indispensável para a manutenção do luxo e da limpeza da cidade aparente.",
            "Relacionar o conceito com a teoria urbana crítica e a geografia social: a periferia e a favela são os territórios onde o Estado e as elites depositam os custos da especulação imobiliária, negando serviços essenciais à mão de obra que ergue a metrópole.",
            "Concluir que Carolina formulou pioneiramente a crítica da segregação socioespacial e do racismo ambiental, validando a alternativa A."
        ]
    })

    # Q57 -> B
    questions.append({
        "num": 57,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "conceicao-evaristo-oralidade-escrevivencia-saberes",
        "enunciado": "Em ensaios acadêmicos, Conceição Evaristo explica que a 'escrevivência' nasce de uma tradição em que 'a nossa voz ecoa a voz das ancestrais que contavam histórias ao pé do fogão de lenha'. Essa articulação entre oralidade e registro escrito no campo literário afro-brasileiro atua no sentido de:",
        "opts": {
            "a": "Substituir o ensino formal da língua portuguesa por aulas de línguas mortas da bacia mediterrânea.",
            "b": "Romper com a hierarquia eurocêntrica que supervaloriza o texto erudito escrito e desvaloriza a oralidade popular, transformando o ato de narrar em preservação da memória comunitária e reivindicação da dignidade de mulheres marginalizadas.",
            "c": "Exigir a destruição de bibliotecas públicas que não contem com acervos de literatura oral em fita magnética.",
            "d": "Proibir que escritores negros utilizem computadores ou recursos tecnológicos modernos de impressão.",
            "e": "Restringir a publicação de contos e poemas a comunidades rurais com menos de mil habitantes."
        },
        "gabarito": "b",
        "resolucao_etapas": [
            "Analisar o estatuto da oralidade na cultura africana e afro-brasileira: a palavra falada é força vital (axé), meio primordial de transmissão de saberes e filosofia comunitária através dos mais velhos (griôs).",
            "Examinar a operação realizada pela escrevivência de Conceição Evaristo: ela não nega a escrita alfabética, mas a fecunda com o ritmo, a memória afetiva e a sabedoria das mulheres negras que a antecederam, subvertendo a frieza do cânone elitista.",
            "Deduzir que a escrevivência democratiza o fazer literário e descoloniza o saber, validando a alternativa B."
        ]
    })

    # Q58 -> C
    questions.append({
        "num": 58,
        "habilidade": "EM13CHS104",
        "dificuldade": "dificil",
        "objeto": "ailton-krenak-a-terra-organismo-vivo",
        "enunciado": "Em conferências recentes sobre a crise climática e a pandemia, Ailton Krenak recorre à hipótese científica de Gaia (formulada por James Lovelock e Lynn Margulis) para dialogar com as cosmologias indígenas ancestrais, sustentando que:",
        "opts": {
            "a": "O planeta Terra foi criado exclusivamente para atender ao enriquecimento financeiro de corporações mineradoras.",
            "b": "O aquecimento global é uma invenção de marinheiros que desconhecem as marés do oceano Pacífico.",
            "c": "A Terra é um organismo biológico vivo e auto-regulado; ao ser atacada pelo extrativismo voraz da humanidade, ela reage com febres planetárias (aquecimento global), secas e tempestades para se purificar do predador insaciável.",
            "d": "A mineração de lítio em encostas de rios sagrados constitui o único caminho viável para salvar a biosfera.",
            "e": "Os seres humanos devem construir colônias permanentes no planeta Marte para abandonar a Terra degradada."
        },
        "gabarito": "c",
        "resolucao_etapas": [
            "Compreender a convergência conceitual entre a hipótese de Gaia e a sabedoria originária: tanto a ecologia avançada quanto os povos indígenas compreendem o planeta como organismo vivo integrado, onde rios são veias e florestas são pulmões.",
            "Analisar o diagnóstico de Krenak: o vírus e a emergência climática são respostas imunológicas da Terra contra o comportamento parasitário da sociedade capitalista industrial global.",
            "Concluir que Krenak propõe que a humanidade desacelere e pare de comer o mundo para ter chance de adiar o fim do planeta, confirmando a alternativa C."
        ]
    })

    # Q59 -> D
    questions.append({
        "num": 59,
        "habilidade": "EM13CHS601",
        "dificuldade": "dificil",
        "objeto": "davi-kopenawa-queda-do-ceu-antropologia-reversa",
        "enunciado": "A obra 'A Queda do Céu: Palavras de um Xamã Yanomami', de Davi Kopenawa e Bruce Albert, é consagrada nos estudos contemporâneos de ciências humanas como um monumento de 'antropologia reversa' porque:",
        "opts": {
            "a": "Defende a proibição da visita de médicos e vacinadores em postos de fronteira da Amazônia setentrional.",
            "b": "Obriga pesquisadores estrangeiros a se vestirem com trajes de corte militar em cerimônias de pesquisa de campo.",
            "c": "Determina que todas as universidades públicas federais fechem seus departamentos de antropologia e história.",
            "d": "Inverte o vetor tradicional da disciplina: em vez de o antropólogo branco analisar e classificar o indígena como objeto de estudo, é o pensador xamã indígena que analisa clinicamente a civilização ocidental, diagnosticando a loucura autodestrutiva da sociedade da mercadoria.",
            "e": "Propõe a tradução de dicionários de botânica medicinal para línguas germânicas do norte da Europa."
        },
        "gabarito": "d",
        "resolucao_etapas": [
            "Compreender o conceito de antropologia reversa: a inversão do papel histórico colonialista, onde o indígena deixava de ser o 'nativo estudado' para se tornar o analista crítico do colonizador.",
            "Analisar o olhar de Davi Kopenawa sobre a sociedade branca ocidental: ele diagnostica o homem branco como portador de uma doença mental coletiva — a ilusão de que pode devorar a terra sem morrer envenenado por suas próprias máquinas.",
            "Concluir que a obra desestabiliza a arrogância eurocêntrica e estabelece um diálogo filosófico entre saberes em condições de igualdade, validando a alternativa D."
        ]
    })

    # Q60 -> E
    questions.append({
        "num": 60,
        "habilidade": "EM13CHS101",
        "dificuldade": "dificil",
        "objeto": "sintese-analitica-protagonismo-negro-indigena",
        "enunciado": "Considere o conjunto dos autores e pensadores estudados no capítulo sobre protagonismo intelectual e artístico negro e indígena no Brasil:\\n\\nI. No século XIX, Luiz Gama e André Rebouças demonstraram a potência da liderança negra na advocacia libertária e na formulação de projetos socioeconômicos de democracia rural, enquanto Maria Firmina dos Reis e Machado de Assis desvelaram na literatura as feridas e a hipocrisia da sociedade escravocrata.\\nII. Na Primeira República, Lima Barreto desmontou o mito do progresso oligárquico e da cordialidade racial, pagando com o isolamento e o hospício o preço de retratar os subúrbios cariocas em linguagem direta e combativa.\\nIII. Em meados do século XX, Carolina Maria de Jesus e Conceição Evaristo subverteram o cânone literário tradicional ao colocar no centro da narrativa as vozes, a memória e a dor insubmissa das mulheres negras faveladas e periféricas.\\nIV. No pensamento contemporâneo, líderes como Ailton Krenak, Davi Kopenawa, Daniel Munduruku e Eliane Potiguara articulam suas cosmologias ancestrais na defesa irrestrita dos territórios demarcados e na crítica ao modelo de desenvolvimento predatório que ameaça o equilíbrio do planeta Terra.\\n\\nEstão corretas as afirmativas:",
        "opts": {
            "a": "I e II, apenas.",
            "b": "III e IV, apenas.",
            "c": "I, II e III, apenas.",
            "d": "II, III e IV, apenas.",
            "e": "I, II, III e IV."
        },
        "gabarito": "e",
        "resolucao_etapas": [
            "Avaliar as afirmativas I e II: a afirmativa I sintetiza fielmente a contribuição jurídica, agrária e literária dos pioneiros negros do século XIX; a afirmativa II resume com precisão a coragem crítica e o custo pessoal da trajetória de Lima Barreto.",
            "Avaliar as afirmativas III e IV: a afirmativa III consolida a potência literária de Carolina Maria de Jesus e Conceição Evaristo na formulação do quarto de despejo e da escrevivência; a afirmativa IV sintetiza com rigor o papel das lideranças e intelectuais indígenas contemporâneos na defesa climática e biocultural.",
            "Constatar que todas as afirmativas estão rigorosamente corretas, historicamente articuladas e pedagogicamente alinhadas com as diretrizes curriculares do Ensino Médio, confirmando a alternativa E como gabarito exato."
        ]
    })

    # ==========================================
    # VALIDAÇÃO DOS GABARITOS
    # ==========================================
    gab_counts = {"a": 0, "b": 0, "c": 0, "d": 0, "e": 0}
    for q in questions:
        gab_counts[q["gabarito"]] += 1
    
    print("Contagem de gabaritos:", gab_counts)
    assert len(questions) == 60, f"Esperado 60 questoes, obtido {len(questions)}"
    for k, v in gab_counts.items():
        assert v == 12, f"Gabarito {k} tem {v} ocorrencias, esperado 12"

    # ==========================================
    # MONTAGEM DO ARQUIVO MARKDOWN
    # ==========================================
    header = """---
série: "Ensino Médio"
disciplina: "História"
objeto_de_conhecimento: "O Resgate dos Intelectuais, Escritores e Artistas Subalternizados na História Oficial: No Campo das Letras e das Lutas Sociais: Machado de Assis, Lima Barreto (A Crítica Mordaz ao Racismo Republicano e ao Subúrbio Carioca), Maria Firmina dos Reis (Úrsula, Romance Pioneiro Abolicionista), Carolina Maria de Jesus (Quarto de Despejo) e Conceição Evaristo (O Conceito de Escrevivência); Os Abolicionistas Negros: Luiz Gama e André Rebouças; O Pensamento Indígena Contemporâneo: Ailton Krenak (Ideias para Adiar o Fim do Mundo), Davi Kopenawa (A Queda do Céu), Daniel Munduruku e Eliane Potiguara."
ebook_fonte: "em-his-c42-protagonismo-intelectual-artistico-negro-indigena-brasil.md"
habilidades: "EM13CHS101, EM13CHS104, EM13CHS601"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
---

# Lista de Exercícios: O Protagonismo Intelectual e Artístico Negro e Indígena no Brasil

## Nível Básico (Questões 1-20)
"""

    md_lines = [header]

    for q in questions:
        num = q["num"]
        hab = q["habilidade"]
        dif = q["dificuldade"]
        obj = q["objeto"]
        enun = q["enunciado"]
        opts = q["opts"]
        gab = q["gabarito"].upper()

        if num == 21:
            md_lines.append("\\n## Nível Intermediário (Questões 21-40)\\n")
        elif num == 41:
            md_lines.append("\\n## Nível Difícil (Questões 41-60)\\n")

        tag = f"<!-- id: q{num:02d} | tipo: multipla-escolha | habilidade: {hab} | dificuldade: {dif} | objeto: {obj} -->"
        md_lines.append(tag)
        md_lines.append(f"**Questão {num}**\\n{enun}\\n")
        md_lines.append(f"a) {opts['a']}")
        md_lines.append(f"b) {opts['b']}")
        md_lines.append(f"c) {opts['c']}")
        md_lines.append(f"d) {opts['d']}")
        md_lines.append(f"e) {opts['e']}\\n")
        md_lines.append(f"**Gabarito:** {gab}\\n")

        if dif in ["basico", "intermediario"]:
            res = q["resolucao"]
            md_lines.append(f"**Resolução:**\\n{res}\\n")
        else:
            etapas = q["resolucao_etapas"]
            md_lines.append("**Resolução Detalhada:**")
            for idx, etapa in enumerate(etapas, start=1):
                md_lines.append(f"- **Etapa {idx}:** {etapa}")
            md_lines.append("")

    references = """## Referências

- ASSIS, Machado de. *Contos Fluminenses / Histórias Sem Data*. São Paulo: Penguin Classics / Companhia das Letras, 2011.
- BARRETO, Lima. *Recordações do Escrivão Isaías Caminha / Triste Fim de Policarpo Quaresma*. São Paulo: Penguin Classics / Companhia das Letras, 2010.
- EVARISTO, Conceição. *Olhos d'Água*. Rio de Janeiro: Pallas, 2014.
- GAMA, Luiz. *Primeiras Trovas Burlescas de Getulino*. São Paulo: Tipografia 2 de Dezembro, 1859.
- JESUS, Carolina Maria de. *Quarto de Despejo: Diário de uma Favelada*. São Paulo: Livraria Francisco Alves, 1960.
- KOPENAWA, Davi; ALBERT, Bruce. *A Queda do Céu: Palavras de um Xamã Yanomami*. São Paulo: Companhia das Letras, 2015.
- KRENAK, Ailton. *Ideias para Adiar o Fim do Mundo*. São Paulo: Companhia das Letras, 2019.
- MUNDURUKU, Daniel. *O Povo Brasileiro e Suas Histórias: Narrativas Indígenas*. São Paulo: Editora Moderna, 2012.
- POTIGUARA, Eliane. *Metade Cara, Metade Máscara*. São Paulo: Global Editora, 2004.
- REBOUÇAS, André. *Agricultura Nacional: Estudos Econômicos*. Rio de Janeiro: Tipografia de Carlos Gaspar da Silva, 1883.
- REIS, Maria Firmina dos. *Úrsula*. São Luís: Tipografia Progresso, 1859.
- SCHWARZ, Roberto. *Ao Vencedor as Batatas: Forma literária e processo social nos inícios do romance brasileiro*. São Paulo: Duas Cidades / Editora 34, 2000.
"""
    md_lines.append(references)

    content = "\\n".join(md_lines)

    draft_path = "temp_draft_c42.md"
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(content)

    print(f"Rascunho {draft_path} gerado com sucesso!")

if __name__ == "__main__":
    generate_exercises()
''')

if __name__ == "__main__":
    create_c42_script()
    print("Script build_his_em_c42.py criado com sucesso!")

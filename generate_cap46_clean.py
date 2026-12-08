# -*- coding: utf-8 -*-
"""
Gerador de alta precisão para o Capítulo 46 de História EM
Assegura gabarito cíclico estrito (12 A, 12 B, 12 C, 12 D, 12 E), zero pedantismo,
mundo fechado rigoroso e formatação Educamob perfeita.
"""

import sys

def run():
    # 60 questoes completas
    # Gabaritos: i % 5 -> 0: A, 1: B, 2: C, 3: D, 4: E
    # Q1 -> A, Q2 -> B, Q3 -> C, Q4 -> D, Q5 -> E, etc.
    
    cycle = ["A", "B", "C", "D", "E"]
    
    questions = []
    
    # 1 a 20: Basico
    raw_data_basico = [
        # Q1 -> A
        {
            "hab": "EM13CHS101",
            "enunciado": "No início do século XVI, a prática eclesiástica conhecida como simonia consistia em:",
            "correta": "comércio venal de cargos na Igreja Católica e venda de relíquias sagradas de procedência duvidosa.",
            "distratores": [
                "distribuição gratuita de grãos aos camponeses desprovidos de terras cultiváveis.",
                "recusa dos clérigos em utilizar o latim clássico durante as missas dominicais.",
                "proibição estrita da cobrança de impostos sobre produtos comercializados nas feiras.",
                "adoção de cultos públicos sem a presença de imagens esculpidas ou pinturas sacras."
            ],
            "resolucao": "A simonia consistia no comércio de bens espirituais, como postos clericais e falsas relíquias sagradas, tornando-se um dos principais alvos das críticas dos reformadores."
        },
        # Q2 -> B
        {
            "hab": "EM13CHS102",
            "enunciado": "A condenação da usura e da busca do lucro mercantil pela Igreja medieval gerava forte atrito com:",
            "correta": "a burguesia comercial nascente, que necessitava de crédito a juros para expandir seus negócios.",
            "distratores": [
                "os servos feudais que exigiam o cancelamento de rendas em espécie sobre o trigo.",
                "os cavaleiros nobres que desejavam abolir as relações de vassalagem senhorial.",
                "as ordens monásticas que viviam exclusivamente da caridade pública nas aldeias.",
                "os governantes de Roma que pretendiam extinguir a circulação de moedas de prata."
            ],
            "resolucao": "A burguesia nascente enfrentava entraves morais impostos pela doutrina católica clássica contra a usura, buscando uma moralidade que legitimasse suas atividades mercantis."
        },
        # Q3 -> C
        {
            "hab": "EM13CHS104",
            "enunciado": "O evento histórico considerado o marco de início da Reforma Protestante em 1517 foi:",
            "correta": "a afixação das 95 Teses por Martinho Lutero na porta da Igreja do Castelo de Wittenberg.",
            "distratores": [
                "a coroação do imperador Carlos V pelos cardeais na cidade de Roma.",
                "o fechamento de todos os mosteiros da Ordem dos Beneditinos na Inglaterra.",
                "a assinatura do Tratado de Tordesilhas dividindo terras entre Espanha e Portugal.",
                "a reunião do primeiro parlamento burguês na cidade de Genebra."
            ],
            "resolucao": "A publicação das 95 Teses de Lutero em Wittenberg em 31 de outubro de 1517 abriu publicamente o confronto com a cúria papal sobre o tráfico de indulgências."
        },
        # Q4 -> D
        {
            "hab": "EM13CHS501",
            "enunciado": "O princípio teológico luterano da justificação pela fé (Sola Fide) estabelece que:",
            "correta": "a salvação eterna é uma graça concedida por Deus mediante a fé, e não decorre da compra de indulgências.",
            "distratores": [
                "o fiel atinge a remissão eterna acumulando certificados papais comprados no mercado.",
                "as boas obras materiais e esmolas aos bispos garantem a redenção do indivíduo.",
                "a salvação depende da autorização direta emitida pelo tribunal de bispos em Roma.",
                "o perdão dos pecados é conquistado pela submissão cívica aos reis de linhagem nobre."
            ],
            "resolucao": "Para Lutero, o ser humano não pode comprar sua salvação nem acumulá-la por obras mecânicas; ela é uma dádiva gratuita divina alcançada unicamente pela fé sincera."
        },
        # Q5 -> E
        {
            "hab": "EM13CHS101",
            "enunciado": "Ao traduzir a Bíblia do latim para o alemão enquanto esteve no Castelo de Wartburg, Lutero visava:",
            "correta": "permitir o livre exame das Escrituras e viabilizar o princípio do sacerdócio universal de todos os crentes.",
            "distratores": [
                "restringir a leitura sagrada exclusivamente aos príncipes e nobres germânicos.",
                "reforçar o latim clássico como língua obrigatória em toda a administração civil.",
                "garantir que os frades dominicanos mantivessem o controle das interpretações bíblicas.",
                "impedir que pessoas do povo comum tivessem acesso às mensagens dos Evangelhos."
            ],
            "resolucao": "Ao verter o texto bíblico para o alemão comum, Lutero permitiu que os fiéis lessem e compreendessem a Palavra diretamente, sem intermediação clerical obrigatória."
        },
        # Q6 -> A
        {
            "hab": "EM13CHS102",
            "enunciado": "A doutrina da predestinação absoluta formulada por João Calvino em Genebra sustentava que:",
            "correta": "Deus já determinou soberanamente desde a eternidade quais almas serão salvas e quais serão condenadas.",
            "distratores": [
                "o livre-arbítrio dos seres humanos define sua salvação por meio de caridade e esmolas.",
                "todas as almas são salvas de maneira igualitária se receberem os sete sacramentos romanos.",
                "o papa tem autoridade para alterar a lista dos predestinados mediante preces especiais.",
                "os governantes políticos podem conceder a graça divina aos súditos mais leais ao reino."
            ],
            "resolucao": "Calvino defendia que a salvação depende unicamente do desígnio insondável de Deus, sendo a predestinação anterior e independente dos méritos terrenos humanos."
        },
        # Q7 -> B
        {
            "hab": "EM13CHS104",
            "enunciado": "Segundo a conhecida tese de Max Weber, a ética calvinista favoreceu o desenvolvimento do capitalismo moderno porque:",
            "correta": "encarava o trabalho metódico, a vida regrada e o sucesso material como indícios da bênção e da eleição divina.",
            "distratores": [
                "proibia qualquer tipo de poupança financeira entre os membros das comunidades urbanas.",
                "defendia a entrega de todas as terras e propriedades privadas aos conventos de monges.",
                "considerava a pobreza absoluta como a única prova verdadeira de virtude religiosa.",
                "estimulava o consumo ostensivo de artigos luxuosos em banquetes promovidos pela nobreza."
            ],
            "resolucao": "Weber demonstrou que a valorização do trabalho produtivo e a contenção de gastos supérfluos no calvinismo estimularam a poupança e o reinvestimento de capitais."
        },
        # Q8 -> C
        {
            "hab": "EM13CHS501",
            "enunciado": "O Ato de Supremacia de 1534, aprovado pelo Parlamento inglês a pedido do rei Henrique VIII, teve como efeito:",
            "correta": "a criação da Igreja Anglicana, proclamando o rei da Inglaterra como seu chefe supremo na Terra.",
            "distratores": [
                "a submissão imediata das leis britânicas às determinações e bulas emitidas pelo papa de Roma.",
                "a entrega do trono real londrino para o imperador católico Carlos V da dinastia Habsburgo.",
                "a destruição de todas as paróquias rurais e a perseguição obrigatória a quem falasse inglês.",
                "a conversão de toda a população insular às teses revolucionárias do anabatismo suíço."
            ],
            "resolucao": "O Ato de Supremacia consumou o cisma anglicano, tornando o monarca Henrique VIII líder supremo da Igreja na Inglaterra e rompendo laços com a Sé Romana."
        },
        # Q9 -> D
        {
            "hab": "EM13CHS101",
            "enunciado": "O conjunto de ações defensivas e de reorganização interna promovidas pela Igreja Católica diante da Reforma é denominado:",
            "correta": "Contrarreforma ou Reforma Católica.",
            "distratores": [
                "Guerra dos Cem Anos.",
                "Renascença Carolíngia.",
                "Paz de Augsburgo.",
                "Grande Cisma do Ocidente."
            ],
            "resolucao": "A Contrarreforma compreendeu medidas de contenção do avanço protestante e reformas disciplinares internas pela Igreja Católica a partir de meados do século XVI."
        },
        # Q10 -> E
        {
            "hab": "EM13CHS102",
            "enunciado": "O Concílio de Trento (1545-1563) deliberou uma série de diretrizes para o mundo católico, confirmando:",
            "correta": "a doutrina tradicional dos sete sacramentos e a autoridade suprema do papa sobre a fé.",
            "distratores": [
                "o término do celibato para os padres a fim de atrair novos membros na Alemanha.",
                "a adoção integral do livre exame da Bíblia pelos cidadãos comuns sem controle clerical.",
                "a diminuição dos sacramentos para apenas o batismo e a eucaristia dominical.",
                "a transferência da capital do catolicismo da cidade de Roma para a cidade de Madri."
            ],
            "resolucao": "Trento não fez concessões teológicas aos protestantes: reafirmou os sete sacramentos, a autoridade dogmática do papa e a Tradição junto às Escrituras."
        },
        # Q11 -> A
        {
            "hab": "EM13CHS104",
            "enunciado": "A reativação do Tribunal do Santo Ofício da Inquisição pela Sé de Roma no século XVI tinha como finalidade:",
            "correta": "combater a disseminação de heresias e julgar desvios dogmáticos com severas penalidades judiciais.",
            "distratores": [
                "organizar frotas marítimas para explorar rotas de comércio de especiarias na Ásia.",
                "distribuir títulos nobiliárquicos a comerciantes que aceitassem as propostas de Lutero.",
                "estabelecer centros de ensino laico livres de qualquer influência de padres ou bispos.",
                "promover reuniões de conciliação e amizade com os pastores luteranos e calvinistas."
            ],
            "resolucao": "O Santo Ofício atuava como braço repressivo da Igreja Católica contra desvios de fé, investigando, prendendo e punindo suspeitos de heresia."
        },
        # Q12 -> B
        {
            "hab": "EM13CHS501",
            "enunciado": "O Index Librorum Prohibitorum, promulgado sob a liderança do papa Paulo IV em 1559, era:",
            "correta": "uma lista oficial de livros proibidos cuja leitura, impressão e posse eram vetadas aos católicos.",
            "distratores": [
                "um compêndio de leis marítimas obrigatórias para capitães de caravelas no Atlântico.",
                "um catálogo de textos literários antigos recomendados para leitura nas escolas paroquiais.",
                "um manual de técnicas agrícolas destinado a aumentar a produção de trigo nas aldeias.",
                "uma coletânea de poemas renascentistas celebrando a mitologia grega clássica."
            ],
            "resolucao": "O Index era a lista de leituras proibidas pela Igreja Católica para barrar a difusão de obras heréticas protestantes e ideias consideradas perigosas à fé."
        },
        # Q13 -> C
        {
            "hab": "EM13CHS101",
            "enunciado": "A Companhia de Jesus, criada por Inácio de Loyola e aprovada pelo papa Paulo III em 1540, notabilizou-se por:",
            "correta": "rígida organização disciplinar e forte atuação missionária nas terras da América, Ásia e África.",
            "distratores": [
                "rejeitar a autoridade papal e pregar a livre escolha religiosa em toda a Europa ocidental.",
                "opor-se à catequese de povos nativos e isolar-se em eremitérios afastados das cidades.",
                "adotar integralmente os tratados teológicos de Lutero a respeito da ceia eucarística.",
                "promover o armamento militar de camponeses para derrubar a nobreza católica da Baviera."
            ],
            "resolucao": "Os jesuítas destacaram-se pela disciplina quase militar, fidelidade irrestrita ao papa e criação de colégios e missões evangelizadoras em escala mundial."
        },
        # Q14 -> D
        {
            "hab": "EM13CHS102",
            "enunciado": "A tecnologia da imprensa de tipos móveis desenvolvida por Johannes Gutenberg foi fundamental para a Reforma porque:",
            "correta": "permitiu a multiplicação veloz e de baixo custo de panfletos, bíblias e textos dos reformadores.",
            "distratores": [
                "restringiu a circulação de notícias apenas aos palácios da cúria pontifícia de Roma.",
                "tornou a produção de livros mais lenta do que a tradicional cópia manual nos conventos.",
                "foi utilizada exclusivamente pela Inquisição para queimar obras críticas em praça pública.",
                "impediu que as populações das cidades tivessem contato com escritos na língua falada no país."
            ],
            "resolucao": "A imprensa possibilitou que as ideias de Lutero fossem impressas em milhares de cópias rapidamente, circulando por muitas cidades e desafiando o controle clerical."
        },
        # Q15 -> E
        {
            "hab": "EM13CHS104",
            "enunciado": "Durante a Revolta dos Camponeses alemães (1524-1525), liderada pelo pregador Thomas Müntzer, Martinho Lutero:",
            "correta": "condenou energicamente a revolta armada e incentivou os príncipes a reprimirem duramente os rebeldes.",
            "distratores": [
                "apoiou os camponeses e assumiu o comando de tropas para invadir castelos de príncipes.",
                "recusou-se a tomar qualquer partido, mantendo silêncio absoluto até o término do conflito.",
                "propôs a divisão coletiva de todas as grandes propriedades agrícolas entre as famílias pobres.",
                "abandonou a fé protestante e refugiou-se em um mosteiro católico na península Itálica."
            ],
            "resolucao": "Lutero dependia do apoio político e militar dos príncipes alemães para proteger a Reforma e condenou a rebelião camponesa em escritos incisivos."
        },
        # Q16 -> A
        {
            "hab": "EM13CHS501",
            "enunciado": "Na França e na Inglaterra, os seguidores das correntes religiosas inspiradas pela teologia calvinista ficaram conhecidos, respectivamente, como:",
            "correta": "huguenotes e puritanos.",
            "distratores": [
                "beneditinos e carmelitas.",
                "maristas e jesuítas.",
                "franciscanos e anglicanos.",
                "anabatistas e templários."
            ],
            "resolucao": "Os calvinistas receberam nomes específicos conforme a região: huguenotes na França, puritanos na Inglaterra e presbiterianos na Escócia."
        },
        # Q17 -> B
        {
            "hab": "EM13CHS101",
            "enunciado": "A Paz de Augsburgo, estabelecida em 1555 no Sacro Império, consagrou a regra 'cuius regio, eius religio', determinando que:",
            "correta": "cada príncipe tinha o direito de escolher a religião oficial (católica ou luterana) de seu território.",
            "distratores": [
                "o papa nomearia diretamente todos os juízes e administradores das cidades livres germânicas.",
                "todos os cidadãos do império poderiam praticar livremente qualquer religião sem regras estatais.",
                "a fé católica ficava banida de todos os principados e reinos ao norte dos Alpes.",
                "o rei da França assumiria a coroa imperial alemã para unificar as confissões cristãs."
            ],
            "resolucao": "O tratado de 1555 estabeleceu que a religião de cada príncipe determinaria a fé oficial de seus governados, legalizando o luteranismo ao lado do catolicismo."
        },
        # Q18 -> C
        {
            "hab": "EM13CHS102",
            "enunciado": "O monge dominicano Johann Tetzel notabilizou-se na Alemanha pré-Reforma pela pregação de indulgências com o dito popular de que:",
            "correta": "assim que a moeda cai na caixa e tilinta, a alma salta do purgatório para o céu.",
            "distratores": [
                "a oração em silêncio dispensa qualquer tipo de contribuição material à Igreja de Roma.",
                "os pobres herdarão a Terra enquanto os ricos serão banidos dos caminhos celestiais.",
                "a leitura dos Evangelhos no idioma materno é o único remédio verdadeiro para a mente.",
                "nenhum ser humano tem poder de salvar almas a não ser os reis coroados de Espanha."
            ],
            "resolucao": "A propaganda agressiva de Tetzel para arrecadar recursos para Roma e a família bancária Fugger revoltou Lutero, motivando as 95 Teses em 1517."
        },
        # Q19 -> D
        {
            "hab": "EM13CHS104",
            "enunciado": "O governo implantado por João Calvino na cidade suíça de Genebra a partir de 1541 organizou-se como:",
            "correta": "uma república moral com estrita fiscalização eclesiástica sobre o cotidiano e os costumes dos cidadãos.",
            "distratores": [
                "uma monarquia hereditária submissa aos bispos católicos enviados da corte francesa.",
                "um sistema laico com total liberdade para jogos, bailes festivos e sátiras religiosas.",
                "uma colônia camponesa anabatista que eliminou totalmente a propriedade privada urbana.",
                "um centro militar espanhol encarregado de prender os leitores de obras protestantes."
            ],
            "resolucao": "Genebra tornou-se uma cidadela de retidão puritana regida pelo Consistório, que vigiava condutas, punia o luxo e a dissidência e promovia a austeridade moral."
        },
        # Q20 -> E
        {
            "hab": "EM13CHS501",
            "enunciado": "Tanto Martinho Lutero quanto João Calvino rejeitavam a autoridade do papa de Roma com base no argumento de que:",
            "correta": "a autoridade suprema e infalível em matéria de fé reside unicamente na Palavra de Deus revelada nas Escrituras.",
            "distratores": [
                "o bispo de Roma deveria ser substituído por um patriarca grego nomeado em Constantinopla.",
                "as bulas papais continham valor sagrado superior ao dos próprios textos dos quatro Evangelhos.",
                "o imperador germânico deveria ser aclamado como autoridade religiosa máxima em toda a Terra.",
                "os sacerdotes católicos eram os únicos seres humanos detentores do perdão absoluto dos pecados."
            ],
            "resolucao": "O princípio fundamental de Sola Scriptura postulava que somente a Bíblia é norma suprema de fé, desautorizando a pretensão papal de infalibilidade dogmática."
        }
    ]
    
    # 21 a 40: Intermediario
    raw_data_inter = [
        # Q21 -> A
        {
            "hab": "EM13CHS101",
            "enunciado": "O apoio concedido por diversos príncipes alemães a Martinho Lutero decorreu de fortes motivações econômicas e políticas, tais como:",
            "correta": "o anseio de confiscar os amplos domínios de terras da Igreja e interromper a remessa de impostos a Roma.",
            "distratores": [
                "o plano de entregar suas propriedades senhoriais aos servos rurais para cultivo comum.",
                "o desejo de subordinar seus principados à autoridade administrativa do rei da Inglaterra.",
                "o objetivo de converter suas tropas aos ensinamentos pacíficos e sem armas do anabatismo.",
                "a exigência de manter o latim clássico em todas as escolas e tribunais germânicos."
            ],
            "resolucao": "Os príncipes alemães apoiaram Lutero porque a ruptura permitia secularizar os bens da Igreja Católica em seus territórios e cortar o fluxo de recursos enviados ao papa."
        },
        # Q22 -> B
        {
            "hab": "EM13CHS102",
            "enunciado": "Ao comparar a concepção de salvação em Lutero e nas deliberações do Concílio de Trento, verifica-se que:",
            "correta": "Trento sustentou que a salvação requer a fé unida à prática de boas obras e aos sacramentos eclesiásticos.",
            "distratores": [
                "Lutero defendeu a compra continuada de indulgências papais como requisito salvífico.",
                "Trento aprovou o princípio do livre exame individual de textos bíblicos sem bispos.",
                "ambas as doutrinas concordaram que o batismo na infância era totalmente dispensável.",
                "Lutero aceitou os sete sacramentos mantendo o latim como língua exclusiva do culto."
            ],
            "resolucao": "Enquanto Lutero defendia a salvação somente pela fé (Sola Fide), o Concílio de Trento reafirmou a cooperação humana por meio das boas obras e sacramentos da Igreja."
        },
        # Q23 -> C
        {
            "hab": "EM13CHS104",
            "enunciado": "A dissolução dos mosteiros católicos e o confisco de suas propriedades por Henrique VIII na Inglaterra resultaram em:",
            "correta": "fortalecimento financeiro da coroa e transferência de grandes extensões de terras para a nobreza local leal.",
            "distratores": [
                "imediata devolução de todos os campos agrícolas para a administração direta da cúria romana.",
                "queda do poder monárquico absolutista em benefício de corporações de tecelões londrinos.",
                "adesão oficial da dinastia real inglesa às ideias comunitaristas dos anabatistas rurais.",
                "completo isolamento comercial dos portos ingleses que suspenderam a venda de lã na Europa."
            ],
            "resolucao": "O confisco monástico enriqueceu o tesouro real de Henrique VIII e consolidou uma aliança com a nobreza de terras (gentry), que comprou propriedades a preços acessíveis."
        },
        # Q24 -> D
        {
            "hab": "EM13CHS501",
            "enunciado": "A execução do médico espanhol Miguel Servet na fogueira de Genebra em 1553, sob o governo de Calvino, demonstra que:",
            "correta": "a Reforma não instituiu automaticamente a tolerância religiosa, punindo com rigor as divergências doutrinárias.",
            "distratores": [
                "a cidade de Genebra obedecia cegamente a todos os vereditos da corte real espanhola.",
                "a liderança calvinista aboliu as leis criminais contra crimes comuns em toda a Suíça.",
                "os governantes protestantes permitiram que todas as heresias fossem pregadas nas praças públicas.",
                "o pensamento científico e médico passou a controlar o parlamento cívico da república suíça."
            ],
            "resolucao": "O caso de Miguel Servet, condenado por negar a Trindade, ilustra como as novas ortodoxias protestantes também exerciam repressão violenta contra discordâncias teológicas."
        },
        # Q25 -> E
        {
            "hab": "EM13CHS101",
            "enunciado": "A medida conciliar de criar seminários diocesanos obrigatórios para a formação dos padres em Trento visava solucionar:",
            "correta": "o despreparo teológico, o concubinato e os desvios de conduta moral de grande parte do clero secular.",
            "distratores": [
                "o excesso de monges dedicados à tradução de textos sagrados para o idioma grego.",
                "a escassez de riquezas minerais arrecadadas nas dioceses do norte europeu.",
                "o domínio dos príncipes protestantes sobre as nomeações cardenalícias na Itália central.",
                "a proibição de ordenar novos clérigos nas capitais dos reinos de Espanha e Portugal."
            ],
            "resolucao": "Os seminários foram instituídos em cada diocese para educar, moralizar e preparar teologicamente os sacerdotes, corrigindo o histórico despreparo denunciado pelos reformadores."
        },
        # Q26 -> A
        {
            "hab": "EM13CHS102",
            "enunciado": "O conceito de 'vocação' (em alemão, Beruf), ressignificado no pensamento da Reforma, provocou uma grande mudança de atitude diante do mundo ao:",
            "correta": "atribuir valor sagrado e dignidade religiosa ao cumprimento fiel e honesto de qualquer profissão secular.",
            "distratores": [
                "exigir que todos os trabalhadores manuais abandonassem suas oficinas para viverem em mosteiros.",
                "restringir a aprovação divina unicamente às atividades burocráticas exercidas nas cortes reais.",
                "condenar a atividade mercantil e classificar o trabalho produtivo como pecado de orgulho.",
                "determinar que a nobreza de espada era o único estrato social capacitado a agradar a Deus."
            ],
            "resolucao": "A Reforma valorizou as profissões seculares: trabalhar com disciplina e afinco tornou-se uma forma autêntica de culto e devoção divina no cotidiano."
        },
        # Q27 -> B
        {
            "hab": "EM13CHS104",
            "enunciado": "Na Dieta de Worms (1521), diante do imperador Carlos V e dos dignitários da Igreja, Martinho Lutero manteve sua postura ao:",
            "correta": "recusar qualquer retratação de suas teses, declarando sua fidelidade à Palavra divina e à sua própria consciência.",
            "distratores": [
                "pedir perdão formal e aceitar a destruição pública de todos os exemplares de seus livros.",
                "oferecer dinheiro à cúria romana para conseguir uma diocese no sul da península Itálica.",
                "submeter seus escritos à revisão dos conselheiros do reino francês na cidade de Paris.",
                "propor a entrega das cidades alemãs para a administração de um conselho de bispos espanhóis."
            ],
            "resolucao": "Em Worms, Lutero declarou que só revogaria o que escreveu se fosse convencido pelo testemunho das Escrituras ou por razões evidentes, pois agir contra a consciência é perigoso."
        },
        # Q28 -> C
        {
            "hab": "EM13CHS501",
            "enunciado": "Nas colônias americanas, a atuação evangelizadora da Companhia de Jesus caracterizou-se primordialmente por:",
            "correta": "aldeamentos e colégios destinados à catequese de populações nativas e à instrução das elites coloniais.",
            "distratores": [
                "incentivo aberto à revolta armada dos povos indígenas contra as coroas de Portugal e Espanha.",
                "adoção dos ensinamentos luteranos contrários ao batismo na infância e ao culto de santos.",
                "recusa em fundar escolas e isolamento em mosteiros distantes dos centros populacionais.",
                "entrega de todas as propriedades da ordem aos chefes de expedições militares privadas."
            ],
            "resolucao": "Os jesuítas criaram redes de colégios para educar os filhos das elites e aldeamentos missionários para catequizar e aculturar os povos indígenas nas possessões coloniais."
        },
        # Q29 -> D
        {
            "hab": "EM13CHS101",
            "enunciado": "As correntes radicais do anabatismo foram duramente perseguidas tanto por católicos quanto por luteranos e calvinistas por defenderem:",
            "correta": "o batismo consciente na vida adulta, a completa separação entre Igreja e Estado e o comunitarismo de bens.",
            "distratores": [
                "a volta irrestrita da submissão feudal de todos os reis europeus perante o papa de Roma.",
                "a cobrança compulsória de tributos sobre o comércio de grãos para enriquecer bispados.",
                "a obrigatoriedade de todo cristão prestar serviço militar em exércitos monárquicos.",
                "o banimento dos textos evangélicos e o restabelecimento de cultos politeístas da antiguidade."
            ],
            "resolucao": "Os anabatistas representavam a ala socialmente radical: rejeitavam o batismo infantil, não prestavam juramentos estatais, recusavam pegar em armas e pregavam a partilha comunitária."
        },
        # Q30 -> E
        {
            "hab": "EM13CHS102",
            "enunciado": "O terrível massacre da Noite de São Bartolomeu, ocorrido em Paris no ano de 1572, constituiu:",
            "correta": "o auge sangrento das Guerras de Religião francesas, com o assassinato em massa de milhares de protestantes huguenotes.",
            "distratores": [
                "a derrota final dos exércitos católicos e a consagração de Lutero como patrono espiritual de Paris.",
                "um tratado diplomático de tolerância assinado pacificamente entre reis vizinhos no rio Sena.",
                "a invasão de forças marítimas inglesas para derrubar a dinastia francesa da corte real.",
                "uma rebelião operária urbana em busca da redução da jornada diária de trabalho nas oficinas."
            ],
            "resolucao": "A matança de huguenotes na Noite de São Bartolomeu, sob instigação de setores intransigentes da nobreza católica, evidenciou a violência extrema dos conflitos religiosos na França."
        },
        # Q31 -> A
        {
            "hab": "EM13CHS104",
            "enunciado": "O Edito de Nantes, promulgado em 1598 pelo rei Henrique IV da França, assinalou um marco histórico porque:",
            "correta": "garantiu liberdade de consciência e direitos cívicos e militares aos protestantes calvinistas no reino francês.",
            "distratores": [
                "determinou a expulsão sumária de todos os católicos dos territórios sob controle da coroa.",
                "proibiu a circulação de livros religiosos impressos que utilizassem o idioma francês.",
                "subordinou o tesouro público de Paris ao pagamento perpétuo de dízimos para a cúria de Roma.",
                "declarou a abolição da monarquia francesa e instituiu um governo de cantões semelhantes aos da Suíça."
            ],
            "resolucao": "Henrique IV promulgou o Edito de Nantes para pacificar a França, concedendo aos huguenotes o direito de praticar sua fé e manter praças-fortes de segurança."
        },
        # Q32 -> B
        {
            "hab": "EM13CHS501",
            "enunciado": "A consolidação do modelo da Igreja Anglicana sob o reinado da rainha Elizabeth I (1558-1603) caracterizou-se pela via média, que consistia em:",
            "correta": "uma combinação entre teologia de influência protestante moderada e liturgia e organização episcopal herdadas do catolicismo.",
            "distratores": [
                "uma submissão cega e irrestrita a todas as bulas e ordens emanadas pelo tribunal inquisitorial de Roma.",
                "uma eliminação de qualquer rito religioso formal, transformando as igrejas em assembleias sindicais.",
                "um pacto secreto com o imperador Habsburgo para restabelecer a missa católica em latim em Londres.",
                "uma adesão completa às pregações anabatistas que pregavam o fim da propriedade privada de terras."
            ],
            "resolucao": "O arranjo elisabetano manteve o anglicanismo como uma solução moderada de compromisso: artigos de fé protestantes associados à hierarquia tradicional de bispos e rito cerimonial."
        },
        # Q33 -> C
        {
            "hab": "EM13CHS101",
            "enunciado": "Em relação à produção artística sacra, as diretrizes da Contrarreforma Católica valorizaram intensamente o estilo Barroco com o propósito de:",
            "correta": "emocionar e doutrinar visualmente os fiéis por meio de cores intensas, contrastes de luz e suntuosidade nos templos.",
            "distratores": [
                "eliminar todas as esculturas e afrescos para seguir à risca a proibição calvinista de imagens.",
                "reproduzir o minimalismo e a austeridade geométrica dos salões de culto das cidades suíças.",
                "adotar pinturas que mostrassem unicamente paisagens rurais desprovidas de personagens sagrados.",
                "banir qualquer representação visual da Virgem Maria ou dos mártires da tradição católica."
            ],
            "resolucao": "A arte barroca foi empregada pela Igreja como poderoso instrumento pedagógico e emotivo para reafirmar dogmas católicos, o culto aos santos e a glória divina."
        },
        # Q34 -> D
        {
            "hab": "EM13CHS102",
            "enunciado": "A doutrina luterana dos dois reinos (o espiritual e o temporal) estipulava que o cidadão cristão deveria:",
            "correta": "reconhecer a liberdade interior da consciência perante Deus, prestando obediência cívica às autoridades seculares terrenas.",
            "distratores": [
                "pegar em armas e rebelar-se contra qualquer juiz secular que cobrasse tributos sobre a terra.",
                "subordinar todos os magistrados civis do império às decisões judiciais dos tribunais papais.",
                "recusar-se a pagar tributos e abandonar os povoados para viver em comunidades isoladas.",
                "obedecer apenas aos magistrados que fossem membros ordenados da cúria papal em Roma."
            ],
            "resolucao": "Lutero distinguia a esfera espiritual (governada pelo Evangelho e pela graça) da esfera temporal (governada pela espada civil para conter a violência), exigindo obediência às leis cívicas."
        },
        # Q35 -> E
        {
            "hab": "EM13CHS104",
            "enunciado": "A respeito dos sacramentos, enquanto a Igreja Católica em Trento confirmou a existência de sete sacramentos, Martinho Lutero admitiu:",
            "correta": "apenas o batismo e a eucaristia como ritos legitimamente instituídos por Cristo nos textos evangélicos.",
            "distratores": [
                "a ordenação de padres e a confissão privada como os únicos sacramentos necessários à fé.",
                "a exclusão total de qualquer rito religioso visível, banindo tanto o batismo quanto a ceia.",
                "a inclusão de novos sacramentos civis criados pelas universidades alemãs no século XVI.",
                "apenas a unção dos enfermos celebrada em latim clássico perante a nobreza imperial."
            ],
            "resolucao": "Ao analisar os Evangelhos, Lutero manteve apenas o Batismo e a Eucaristia (Santa Ceia), por terem sido explicitamente ordenados por Jesus no texto bíblico."
        },
        # Q36 -> A
        {
            "hab": "EM13CHS501",
            "enunciado": "A reorganização do Santo Ofício da Inquisição Romana em 1542, impulsionada pelo cardeal Gian Pietro Carafa, diferenciou-se por:",
            "correta": "operar como tribunal centralizado diretamente subordinado ao papa, com autoridade para investigar desvios de fé.",
            "distratores": [
                "permitir a presença de jurados protestantes nos julgamentos para garantir debates livres.",
                "limitar suas apurações unicamente a crimes de contrabando de tecidos nas cidades costeiras.",
                "proibir qualquer punição física e transferir os réus para colégios administrados por leigos.",
                "conceder a absolvição imediata de qualquer autor que escrevesse no idioma popular germânico."
            ],
            "resolucao": "A Inquisição romana passou a ser um órgão centralizado em Roma, rigoroso e disciplinado, voltado para fiscalizar a ortodoxia e extirpar focos heréticos em terras católicas."
        },
        # Q37 -> B
        {
            "hab": "EM13CHS101",
            "enunciado": "A Guerra dos Trinta Anos (1618-1648), que devastou vastas áreas do Sacro Império, teve como uma de suas causas centrais:",
            "correta": "a disputa confessional e geopolítica entre os príncipes protestantes e a dinastia imperial católica dos Habsburgo.",
            "distratores": [
                "a invasão das costas francesas por armadas navais sob comando dos calvinistas de Genebra.",
                "um litígio comercial pacífico entre pescadores do mar Báltico e mercadores do Mediterrâneo.",
                "a revolta de camponeses que exigiam a aplicação universal das regras inquisitoriais em Londres.",
                "a decisão papal de extinguir todos os exércitos profissionais dos reinos cristãos da Europa."
            ],
            "resolucao": "O confronto começou com as disputas religiosas entre governantes protestantes e a dinastia Habsburgo católica no Sacro Império, evoluindo para disputa de poder europeu."
        },
        # Q38 -> C
        {
            "hab": "EM13CHS102",
            "enunciado": "A Paz de Westfália (1648), que colocou ponto final à Guerra dos Trinta Anos, inaugurou um novo ordenamento político ao:",
            "correta": "consagrar o princípio da soberania territorial de cada Estado e reconhecer a convivência legal de diferentes religiões.",
            "distratores": [
                "restabelecer o poder político indiscutível do papa sobre todas as monarquias coroadas.",
                "extinguir as fronteiras nacionais e criar uma única república unificada sob comando da Suécia.",
                "proibir terminantemente qualquer culto cristão que utilizasse idiomas locais nos serviços religiosos.",
                "entregar as cidades mercantis dos Países Baixos para o domínio feudal perpétuo da Espanha."
            ],
            "resolucao": "Westfália consolidou o sistema de Estados soberanos, no qual cada nação tem autoridade sobre seu território, encerrando as guerras gerais de religião no continente."
        },
        # Q39 -> D
        {
            "hab": "EM13CHS104",
            "enunciado": "A penetração do calvinismo nos Países Baixos durante o século XVI esteve intimamente ligada à:",
            "correta": "luta das províncias flamengas e holandesas por independência e liberdade frente ao domínio absolutista da Espanha.",
            "distratores": [
                "tentativa dos mercadores locais de restaurar os tribunais da inquisição espanhola em suas praças.",
                "aliança militar dos mercadores de Amsterdã com as tropas imperiais austríacas de Carlos V.",
                "decisão dos governadores de fechar as rotas de comércio marítimo no oceano Atlântico.",
                "rejeição da população local ao uso de bíblias traduzidas para as línguas populares do norte."
            ],
            "resolucao": "A luta de emancipação dos Países Baixos contra a dominação do rei Filipe II de Espanha assumiu bandeira calvinista, unindo causa nacional e identidade religiosa reformada."
        },
        # Q40 -> E
        {
            "hab": "EM13CHS501",
            "enunciado": "A respeito do celibato clerical, a ruptura protestante introduziu uma profunda alteração social ao:",
            "correta": "abolir a obrigação do celibato para os pastores, promovendo o casamento e a família como modelos de virtude.",
            "distratores": [
                "proibir o matrimônio para qualquer pessoa comum que frequentasse os cultos dominicais.",
                "determinar que apenas mulheres viúvas poderiam assumir a liderança das paróquias alemãs.",
                "impor o confinamento monástico a todos os filhos mais velhos das famílias de artesãos.",
                "estabelecer que os sacerdotes católicos deveriam viver isolados sem contato com paroquianos."
            ],
            "resolucao": "Lutero e os demais reformadores rejeitaram o celibato compulsório, casando-se e apresentando o lar familiar do pastor como exemplo vivo de vida cristã equilibrada."
        }
    ]
    
    # 41 a 60: Dificil (com 3 etapas)
    raw_data_dificil = [
        # Q41 -> A
        {
            "hab": "EM13CHS101",
            "enunciado": "Considere o seguinte trecho da 27ª Tese de Martinho Lutero (1517):\\n\\n'Pregam doutrina puramente humana aqueles que dizem que, logo que o dinheiro cai na caixa e tilinta, a alma sai voando do purgatório.'\\n\\nCom base na análise textual e nas tensões da época, essa declaração sintetiza a crítica de Lutero à Sé Romana porque:",
            "correta": "desmascara a mercantilização da graça divina e desafia a pretensão papal de trocar remissão espiritual por moeda sonante.",
            "distratores": [
                "defende que as quantias arrecadadas nas indulgências fossem usadas no soldo de mercenários.",
                "autoriza o comércio de cartas de perdão contanto que ocorra dentro de mosteiros da Saxônia.",
                "concorda com a existência do purgatório desde que fiscalizado pelas corporações de artesãos.",
                "propõe aumentar o valor das cartas de perdão para impedir que o povo humilde tenha acesso a elas."
            ],
            "resolucao_etapas": [
                "Identificar o contexto de ataque de Lutero aos abusos de pregadores como Tetzel, que utilizavam o temor popular da condenação para lucrar.",
                "Compreender o fundamento teológico do reformador, que vê a salvação como graça incondicional de Deus concedida mediante a fé viva.",
                "Concluir que a tese atingiu diretamente as finanças romanas ao deslegitimar a comercialização das indulgências."
            ]
        },
        # Q42 -> B
        {
            "hab": "EM13CHS102",
            "enunciado": "Em 'A Ética Protestante e o Espírito do Capitalismo', Max Weber investiga as consequências sociais da predestinação calvinista. Conforme a análise do autor, esse dogma agiu na psicologia dos fiéis ao:",
            "correta": "suscitar uma incerteza interior sobre a salvação, convertendo a disciplina do trabalho produtivo e o lucro metódico em sinal exterior de eleição.",
            "distratores": [
                "produzir apatia e recusa ao trabalho, visto que o destino da alma já estava traçado desde o princípio.",
                "estimular o gasto imediato de capitais em festejos suntuosos e palácios para aproveitar os dias terrenos.",
                "motivar a renúncia completa de bens materiais e a fuga para florestas desabitadas da Europa oriental.",
                "levar à entrega de todos os recursos monetários aos bispos de Roma para assegurar uma boa sepultura."
            ],
            "resolucao_etapas": [
                "Analisar o impacto psicológico da predestinação calvinista, que proibia garantias mágicas de salvação e gerava ansiedade sobre o destino da alma.",
                "Observar que a busca por sinais de eleição divina canalizou-se para a conduta metódica, a sobriedade cotidiana e o sucesso profissional.",
                "Concluir que esse comportamento ascético gerou poupança contínua e reinvestimento de lucros, nutrindo a dinâmica capitalista."
            ]
        },
        # Q43 -> C
        {
            "hab": "EM13CHS104",
            "enunciado": "Ao analisar a conjuntura do Sacro Império no século XVI, o historiador Jean Delumeau assinala que a proteção concedida a Lutero pelo príncipe Frederico da Saxônia refletiu:",
            "correta": "a afirmação de autonomia dos governantes locais frente à centralização do imperador Carlos V e a retenção de riquezas antes drenadas a Roma.",
            "distratores": [
                "a conversão secreta da nobreza alemã às teses revolucionárias anabatistas de igualitarismo camponês.",
                "o compromisso militar de anexar os principados germânicos à coroa monárquica de Henrique VIII.",
                "a ambição do príncipe eleitor de ser coroado o novo sumo pontífice de toda a cristandade ocidental.",
                "a estratégia de entregar o comando das cidades alemãs a companhias de mercadores marítimos holandeses."
            ],
            "resolucao_etapas": [
                "Mapear as tensões institucionais no Sacro Império, onde príncipes territoriais resistiam à autoridade universalista dos Habsburgo.",
                "Identificar a insatisfação com a pesada drenagem de recursos germânicos para sustentar o luxo e as construções da Sé de Roma.",
                "Constatar que dar acolhida e proteção a Lutero permitiu aos governantes consolidar sua soberania política e patrimonial."
            ]
        },
        # Q44 -> D
        {
            "hab": "EM13CHS501",
            "enunciado": "O Concílio de Trento (1545-1563) representou uma resposta estruturada da Igreja Católica à crise provocada pelas Reformas. Do ponto de vista institucional e disciplinar, Trento caracterizou-se por:",
            "correta": "manter a integridade de todos os dogmas e tradições da fé, implementando simultaneamente medidas rigorosas de moralização do clero.",
            "distratores": [
                "fazer concessões doutrinárias expressivas a Lutero, aceitando o livre exame bíblico sem intermediação episcopal.",
                "extinguir os tribunais de inquisição e permitir a ordenação sacerdotal de homens casados nas cidades portuárias.",
                "declarar a inutilidade das boas obras e aderir ao conceito calvinista de salvação por predestinação cega.",
                "transferir a liderança das decisões espirituais para as comissões paroquiais compostas exclusivamente por artesãos."
            ],
            "resolucao_etapas": [
                "Perceber a firmeza doutrinária conciliar, que não cedeu em nenhum ponto da teologia tradicional católica (sete sacramentos e primado de Roma).",
                "Verificar o saneamento disciplinar interno, proibindo o comércio de indulgências e estabelecendo seminários e residência de bispos.",
                "Concluir que essa combinação de fidelidade dogmática e reorganização moral permitiu recuperar o prestígio católico e frear o avanço protestante."
            ]
        },
        # Q45 -> E
        {
            "hab": "EM13CHS101",
            "enunciado": "A insurreição armada dos camponeses alemães (1524-1525) liderada por Thomas Müntzer colocou à prova os princípios sociais da Reforma. A recusa categórica de Martinho Lutero em apoiar o levante justificou-se pelo argumento de que:",
            "correta": "a liberdade cristã pertence à ordem espiritual da fé, sendo inadmissível recorrer à violência armada contra os governantes instituídos.",
            "distratores": [
                "os servos rurais pertenciam a uma casta espiritual inferior sem direito ao batismo evangélico.",
                "a Bíblia proibia expressamente o cultivo da terra por pessoas que não fossem proprietárias de gado.",
                "o papa Leão X era a única autoridade autorizada por Deus a promover mudanças na posse das terras alemãs.",
                "a monarquia espanhola de Carlos V havia concedido isenção perpétua de tributos para os camponeses revoltosos."
            ],
            "resolucao_etapas": [
                "Diferenciar a mensagem de emancipação espiritual da fé luterana das reivindicações sociais e econômicas feitas pelos camponeses.",
                "Observar que Müntzer associou o Evangelho à luta contra a exploração senhorial e à partilha de terras, ameaçando a estabilidade dos principados.",
                "Compreender que Lutero condenou a rebelião armada por defender a separação entre liberdade interior e submissão à ordem civil legítima."
            ]
        },
        # Q46 -> A
        {
            "hab": "EM13CHS102",
            "enunciado": "Durante o processo de cisma anglicano promovido por Henrique VIII na Inglaterra, a recusa do chanceler e escritor Thomas More em jurar fidelidade ao Ato de Supremacia de 1534 decorreu de:",
            "correta": "sua convicção inabalável na autoridade espiritual soberana do papa sobre a fé e na preservação da unidade da cristandade.",
            "distratores": [
                "seu apoio irrestrito aos pregadores anabatistas que contestavam a posse de terras pelos nobres ingleses.",
                "sua concordância com os princípios teológicos calvinistas desenvolvidos na cidade suíça de Genebra.",
                "seu plano pessoal de depor a dinastia Tudor para entregar o reino londrino ao comando dos príncipes da Saxônia.",
                "sua oposição ao uso da língua inglesa nos atos administrativos dos tribunais reais de Londres."
            ],
            "resolucao_etapas": [
                "Compreender o significado do Ato de Supremacia, que declarou o monarca Henrique VIII líder espiritual da Igreja da Inglaterra.",
                "Examinar o dilema ético enfrentado por humanistas fiéis a Roma como Thomas More, que recusaram submeter dogmas religiosos ao arbítrio secular.",
                "Concluir que sua postura de princípios custou-lhe a vida, transformando-o em mártir da defesa da fidelidade à Sé Apostólica."
            ]
        },
        # Q47 -> B
        {
            "hab": "EM13CHS104",
            "enunciado": "A governança teocrática implementada por João Calvino em Genebra contou com a atuação central do Consistório eclesiástico, cuja estrutura funcionava como:",
            "correta": "um conselho misto formado por pastores e anciãos leigos encarregado de vigiar costumes morais e punir condutas desviantes.",
            "distratores": [
                "uma assembleia democrática popular dedicada a promover eventos carnavalescos e feiras de artesanato sem censura.",
                "um colégio de diplomatas católicos responsáveis por reaproximar os magistrados suíços da corte de Roma.",
                "uma corte militar imperial estabelecida pelo rei Carlos V para reprimir quem imprimisse bíblias em francês.",
                "um grêmio de banqueiros encarregado de fixar taxas de juros no comércio internacional da bacia do rio Ródano."
            ],
            "resolucao_etapas": [
                "Identificar as instituições cívico-religiosas da Genebra calvinista criadas a partir das Ordenações Eclesiásticas de 1541.",
                "Compreender as atribuições do Consistório, que combinava pastores e representantes civis para fiscalizar a vida doméstica e comunitária.",
                "Constatar que essa supervisão estrita visava manter a comunidade purificada do pecado, erradicando jogos, luxo e dissidências teológicas."
            ]
        },
        # Q48 -> C
        {
            "hab": "EM13CHS501",
            "enunciado": "A política externa agressiva da dinastia Habsburgo na Espanha (sob Carlos V e Felipe II) de defesa militante do catolicismo relacionava-se com:",
            "correta": "o objetivo dinástico e geopolítico de preservar a coesão de um vasto império continental diante das forças de fragmentação nacional.",
            "distratores": [
                "o financiamento naval de armadas turcas no mar Mediterrâneo contra as cidades mercantis italianas.",
                "o plano de adotar o modelo político calvinista nas colônias de prata do vice-reinado do Peru.",
                "a concordância dos reis espanhóis com a separação territorial e religiosa definitiva das províncias holandesas.",
                "o fechamento de todas as rotas de comércio marítimo no oceano Atlântico para navios de bandeira católica."
            ],
            "resolucao_etapas": [
                "Contextualizar a magnitude dos domínios da dinastia Habsburgo, abrangendo terras na Espanha, Alemanha, Países Baixos, Itália e América.",
                "Perceber que a dissidência protestante atuava como catalisador de revoltas políticas locais contra a centralização da coroa de Madri e Viena.",
                "Concluir que as campanhas militares espanholas em prol da fé católica serviam para salvaguardar a unidade e a primazia do império dinástico."
            ]
        },
        # Q49 -> D
        {
            "hab": "EM13CHS101",
            "enunciado": "A historiadora Elizabeth Eisenstein ressalta o impacto decisivo da revolução da imprensa para o sucesso da Reforma Protestante. Essa tecnologia operou transformações no debate público porque:",
            "correta": "a reprodução em grande escala permitiu disseminar folhetos em línguas locais e com gravuras didáticas, alcançando rapidamente vastos públicos.",
            "distratores": [
                "a tecnologia de impressão era controlada com exclusividade pela comissão de cardeais da corte pontifícia romana.",
                "os tipos móveis de chumbo eram materiais frágeis que logo foram abandonados pelos impressores das cidades alemãs.",
                "as oficinas de livros impressos dedicavam-se unicamente a produzir tratados em latim clássico para príncipes.",
                "o clero católico proibiu a publicação de bulas papais e manuais catequéticos em todo o continente europeu."
            ],
            "resolucao_etapas": [
                "Avaliar o salto quantitativo e qualitativo proporcionado pela prensa móvel de Gutenberg na difusão da informação escrita.",
                "Reconhecer a estratégia dos reformadores de combinar textos em linguagem acessível com imagens satíricas em xilogravura para o povo iletrado.",
                "Concluir que essa velocidade de circulação impediu que a repressão episcopal tradicional silenciasse o movimento de reforma."
            ]
        },
        # Q50 -> E
        {
            "hab": "EM13CHS102",
            "enunciado": "O historiador Adriano Prosperi destaca que o Concílio de Trento desencadeou uma profunda ação de reorganização e disciplinamento da vida cotidiana dos fiéis. Esse processo concretizou-se principalmente mediante:",
            "correta": "a obrigatoriedade dos registros paroquiais de batismo, matrimônio e óbito, bem como a fiscalização da confissão e comunhão regulares.",
            "distratores": [
                "a transferência das decisões matrimoniais para juízes leigos das corporações de tecelões municipais.",
                "a permissão para que cada chefe de família rezasse a missa doméstica em língua alemã sem assistência clerical.",
                "a suspensão de qualquer fiscalização episcopal sobre a vida moral e marital dos habitantes das aldeias.",
                "o encerramento de todas as escolas dominicais e colégios criados pela Companhia de Jesus no campo."
            ],
            "resolucao_etapas": [
                "Compreender a noção de disciplinamento social católico após Trento, voltada para normatizar as condutas da população em todos os ciclos vitais.",
                "Identificar as exigências canônicas que impuseram aos párocos o registro sistemático de ritos de passagem e a supervisão dos sacramentos.",
                "Constatar que essas medidas consolidaram a presença e a autoridade da Igreja no cotidiano das famílias comunitárias."
            ]
        },
        # Q51 -> A
        {
            "hab": "EM13CHS104",
            "enunciado": "A expansão internacional do Calvinismo em centros urbanos dinâmicos da Europa (Suíça, Países Baixos, França, Inglaterra), em contraste com o Luteranismo mais restrito a principados, explicou-se em grande medida por:",
            "correta": "sua organização eclesial presbiteriana descentralizada dirigida por conselhos de leigos e sua afinidade moral com o dinamismo mercantil.",
            "distratores": [
                "sua completa fidelidade litúrgica às bulas emitidas pelo tribunal de cardeais da corte pontifícia de Roma.",
                "sua proibição absoluta de que comerciantes e banqueiros participassem de seus cultos dominicais.",
                "sua dependência estrita da figura de príncipes territoriais para governar e financiar as igrejas locais.",
                "seu pacifismo incondicional que proibia qualquer tipo de resistência civil diante de ordens tirânicas."
            ],
            "resolucao_etapas": [
                "Comparar a estrutura eclesial do calvinismo (governada por sínodos e presbitérios representativos) com a do luteranismo territorial alemão.",
                "Observar que a governança participativa permitiu ao calvinismo florescer em cidades mercantis autônomas e entre minorias sob reis hostis.",
                "Aliar essa flexibilidade estrutural à valorização do empenho profissional no comércio para entender sua ampla difusão cosmopolita."
            ]
        },
        # Q52 -> B
        {
            "hab": "EM13CHS501",
            "enunciado": "A publicação regular do Index Librorum Prohibitorum e a vigilância inquisitorial sobre os círculos intelectuais no sul da Europa nos séculos XVI e XVII provocaram:",
            "correta": "um clima de censura prévia e autocensura que cerceou a liberdade de investigação e retardou avanços da ciência moderna na região.",
            "distratores": [
                "o estímulo financeiro irrestrito a cientistas que contestavam a concepção geocêntrica ptolemaica do universo.",
                "a eliminação imediata de todo o ensino de teologia clássica nas universidades italianas e ibéricas.",
                "a transferência espontânea de todas as tipografias de Roma para as oficinas luteranas de Wittenberg.",
                "a proibição de que clérigos católicos atuassem na docência de filosofia ou matemática nos colégios."
            ],
            "resolucao_etapas": [
                "Avaliar o impacto da censura eclesiástica sobre o florescimento humanista e a aurora da revolução científica.",
                "Lembrar episódios emblemáticos de condenação, como os processos movidos pelo Santo Ofício contra Giordano Bruno e Galileu Galilei.",
                "Concluir que a repressão dogmática desestimulou o livre debate experimental, deslocando o dinamismo científico para países do norte europeu."
            ]
        },
        # Q53 -> C
        {
            "hab": "EM13CHS101",
            "enunciado": "Durante o breve reinado da rainha católica Maria I ('Maria Sangrenta', 1553-1558) na Inglaterra, a tentativa de restauração do catolicismo fracassou principalmente devido a:",
            "correta": "a firme oposição da nobreza e da burguesia que haviam adquirido as terras dos mosteiros e a rejeição ao casamento da rainha com Felipe II de Espanha.",
            "distratores": [
                "a invasão de Londres por forças expedicionárias enviadas pessoalmente por pastores calvinistas de Genebra.",
                "a morte repentina de todos os sacerdotes e bispos católicos que viviam nas cidades britânicas.",
                "a recusa do papa de Roma em conceder o perdão apostólico à população da ilha britânica.",
                "a adesão de toda a câmara parlamentar às reivindicações do movimento camponês anabatista."
            ],
            "resolucao_etapas": [
                "Compreender a tentativa autoritária de reverter a Reforma Anglicana pela força durante o governo de Maria I.",
                "Identificar o entrave material fundamental: a elite proprietária recusava-se a devolver os ricos patrimônios territoriais confiscados da Igreja.",
                "Somar a isso o forte sentimento nacionalista inglês avesso à submissão a um soberano espanhol católico, consolidando a opção protestante com Elizabeth I."
            ]
        },
        # Q54 -> D
        {
            "hab": "EM13CHS102",
            "enunciado": "A teoria calvinista do concerto ou pacto (covenant) e o ideal puritano de governança desempenharam papel basilar na história política britânica do século XVII, servindo para legitimar:",
            "correta": "a resistência cívica do Parlamento contra a tirania monárquica de reis absolutistas que desrespeitassem leis e direitos fundamentais.",
            "distratores": [
                "o direito sagrado e absoluto dos reis Stuart de governarem sem qualquer controle parlamentar.",
                "o restabelecimento da jurisdição fiscal do tribunal inquisitorial da corte romana sobre as alfândegas britânicas.",
                "a abolição das leis comerciais para instaurar um império feudal sob proteção de príncipes alemães.",
                "a obrigação de pagar dízimos aos monges de abadias que haviam sido destruídas no século anterior."
            ],
            "resolucao_etapas": [
                "Analisar a apropriação política dos conceitos teológicos calvinistas de aliança e responsabilidade mútua entre governantes e governados perante Deus.",
                "Observar que os puritanos ingleses viram no absolutismo dos reis Stuart uma quebra do pacto político e espiritual com a nação.",
                "Concluir que essas ideias forneceram o arcabouço ideológico para a Revolução Puritana e a contestação da tirania real."
            ]
        },
        # Q55 -> E
        {
            "hab": "EM13CHS104",
            "enunciado": "No início das reuniões do Concílio de Trento, uma ala de cardeais moderados (denominada spirituali) buscou pontos de aproximação com os protestantes sobre a questão da graça divina. A derrota dessa facção e a vitória dos setores rigoristas liderados por Gian Pietro Carafa resultaram em:",
            "correta": "uma postura de inflexibilidade doutrinária e vigilância institucional que inviabilizou acomodações com o pensamento reformado.",
            "distratores": [
                "um pacto ecumênico amigável que autorizou o uso exclusivo de línguas populares em todas as missas católicas.",
                "o fechamento de todos os tribunais da inquisição em território sob controle da dinastia dos reis espanhóis.",
                "a adoção voluntária dos textos teológicos de Calvino nos seminários para formação de novos clérigos em Roma.",
                "o desarmamento de todos os soldados dos estados pontifícios e a convocação de eleições populares para bispos."
            ],
            "resolucao_etapas": [
                "Reconhecer que no seio da Igreja Católica existiram correntes favoráveis ao diálogo doutrinário moderado com os reformadores.",
                "Identificar a vitória da facção zelante, favorável ao combate cerrado e ao endurecimento judicial por meio do Santo Ofício.",
                "Constatar que Trento optou conscientemente pelo isolamento das posições protestantes e pela blindagem dogmática da ortodoxia romana."
            ]
        },
        # Q56 -> A
        {
            "hab": "EM13CHS501",
            "enunciado": "No manifesto 'À Nobreza Cristã da Nação Alemã' (1520), Martinho Lutero escreveu:\\n\\n'Inventaram que o papa, bispos, padres e monges são chamados de estado espiritual, enquanto príncipes, artesãos e camponeses são o estado temporal. Isso é pura hipocrisia. Todos os cristãos pertencem ao estado espiritual e não há entre eles diferença alguma, a não ser por causa do ofício.'\\n\\nNesse excerto, Lutero consagra um princípio revolucionário de sua eclesiologia, correspondente:",
            "correta": "ao sacerdócio universal de todos os crentes, eliminando a superioridade espiritual da casta sacerdotal perante os leigos batizados.",
            "distratores": [
                "à concessão de autoridade sagrada perpétua aos bispos para arbitrarem dívidas comerciais de artesãos.",
                "à criação de uma monarquia teocrática chefiada diretamente pelo reitor da Universidade de Wittenberg.",
                "à obrigação de todos os cidadãos deixarem seus empregos na cidade para dedicarem-se a cânticos latinos.",
                "à entrega das decisões administrativas das províncias ao julgamento de um tribunal de monges agostinianos."
            ],
            "resolucao_etapas": [
                "Analisar a crítica frontal de Lutero à muralha medieval que separava o clero sagrado dos leigos considerados profanos.",
                "Identificar a afirmação doutrinária de que pelo batismo todo crente é consagrado sacerdote diante de Deus, diferenciando-se apenas pela função exercida.",
                "Concluir que esse postulado abalou a hegemonia corporativa da hierarquia católica e legitimou a atuação de autoridades laicas na vida eclesial."
            ]
        },
        # Q57 -> B
        {
            "hab": "EM13CHS101",
            "enunciado": "A respeito do papel desempenhado pelas mulheres no contexto da Reforma do século XVI, a historiografia salienta que, se por um lado o encerramento de conventos reduziu opções de autonomia letrada feminina fora do matrimônio, por outro lado:",
            "correta": "a ênfase no dever familiar de leitura bíblica diária nos lares estimulou a alfabetização feminina e valorizou o papel materno na formação cristã.",
            "distratores": [
                "as igrejas luteranas instituíram a ordenação ministerial imediata e exclusiva para mulheres em toda a Alemanha.",
                "a Igreja Católica permitiu que as freiras passassem a celebrar a missa em latim e conduzir a confissão sacramental.",
                "as cidades calvinistas colocaram o comando das tropas cívicas sob direção de comitês de mães e professoras.",
                "o movimento anabatista proibiu que qualquer mulher aprendesse a ler ou participasse de orações comunitárias."
            ],
            "resolucao_etapas": [
                "Reconhecer as contradições do impacto da Reforma na vida das mulheres: o fim da vida monástica fechou um espaço de produção intelectual conventual.",
                "Verificar que a nova centralidade atribuída à família e ao sacerdócio universal no lar impulsionou o aprendizado da leitura pelas mulheres.",
                "Concluir que as mulheres assumiram relevante responsabilidade pedagógica doméstica no ensino das Escrituras aos filhos."
            ]
        },
        # Q58 -> C
        {
            "hab": "EM13CHS102",
            "enunciado": "Na obra 'As Institutas da Religião Cristã', João Calvino formulou a doutrina da dupla predestinação. Segundo essa elaboração doutrinária, Deus:",
            "correta": "destinou por Seu conselho soberano alguns à vida eterna e outros à condenação eterna, em conformidade com Sua insondável vontade.",
            "distratores": [
                "concedeu salvação automática a toda a humanidade, anulando qualquer possibilidade de condenação espiritual.",
                "estabeleceu que a salvação das pessoas seria decidida anualmente com base na quantidade de orações recitadas em latim.",
                "deixou o destino espiritual dos indivíduos inteiramente sob controle de suas próprias escolhas e obras de caridade.",
                "atribuiu aos reis da Inglaterra e aos príncipes alemães o poder divino de decidir quem alcançaria o paraíso."
            ],
            "resolucao_etapas": [
                "Definir com exatidão o dogma calvinista da dupla predestinação: ordenação prévia tanto dos eleitos para a graça quanto dos réprobos para o juízo.",
                "Compreender que essa escolha não se alicerça na previsão de méritos individuais, mas na soberania majestosa e misteriosa do Criador.",
                "Perceber como essa teologia exigiu dos fiéis um padrão intransigente de santificação cotidiana para honrar o Deus que os chamou."
            ]
        },
        # Q59 -> D
        {
            "hab": "EM13CHS104",
            "enunciado": "A Paz de Augsburgo (1555) representou uma solução de compromisso para o Sacro Império, porém apresentava fragilidades estruturais que geraram novos conflitos no século seguinte. Sua principal limitação residia em:",
            "correta": "reconhecer apenas a coexistência entre o catolicismo e o luteranismo, excluindo calvinistas e anabatistas de qualquer proteção jurídica.",
            "distratores": [
                "proibir totalmente a permanência de fiéis católicos nos territórios situados nas províncias da Áustria e da Baviera.",
                "determinar que o governo da cidade imperial de Frankfurt fosse transferido para a coroa dos reis franceses de Paris.",
                "obrigar os habitantes das cidades mercantis do norte a falarem apenas a língua latina em suas transações portuárias.",
                "restringir as atividades industriais às guildas que fizessem juramentos anuais de lealdade ao bispo de Roma."
            ],
            "resolucao_etapas": [
                "Examinar o alcance dos termos firmados em Augsburgo pelo imperador Carlos V e pelos príncipes territoriais alemães.",
                "Constatar a omissão das outras vertentes evangélicas: o tratado ignorou solenemente o calvinismo, que crescia rapidamente no vale do Reno.",
                "Concluir que essa lacuna jurídica alimentou tensões sectárias acumuladas que explodiram em 1618 na sangrenta Guerra dos Trinta Anos."
            ]
        },
        # Q60 -> E
        {
            "hab": "EM13CHS501",
            "enunciado": "Ao analisar a quebra da unidade cristã ocidental no século XVI em uma perspectiva ampla, o historiador G. R. Elton ressalta que um dos resultados políticos mais marcantes das Reformas foi:",
            "correta": "o expressivo reforço do poder dos Estados absolutistas, que assumiram o controle das instituições eclesiásticas e usaram a confissão religiosa para disciplinar súditos.",
            "distratores": [
                "o término de todos os conflitos armados entre as coroas europeias e a fundação de uma república continental sem exércitos.",
                "o enfraquecimento total dos aparelhos burocráticos estatais em proveito do autogoverno das cooperativas camponesas.",
                "a entrega definitiva das chaves alfandegárias de todas as capitais europeias para o tribunal de cardeais de Roma.",
                "a união formal de todas as igrejas ocidentais sob a chefia suprema partilhada entre o patriarca de Moscou e os bispos londrinos."
            ],
            "resolucao_etapas": [
                "Articular o processo das reformas religiosas com a consolidação das monarquias e dos estados absolutistas modernos na Europa.",
                "Observar que, tanto em áreas protestantes (onde monarcas lideravam as igrejas) quanto católicas (com o padroado e a tutela das coroas), o poder estatal se ampliou.",
                "Concluir que a confessionalização serviu como um dos motores mais poderosos de centralização monárquica e disciplinamento cívico dos povos."
            ]
        }
    ]
    
    all_raw = raw_data_basico + raw_data_inter + raw_data_dificil
    
    processed_questions = []
    
    for i, data in enumerate(all_raw, start=1):
        target_gab = cycle[(i - 1) % 5]
        nivel = "basico" if i <= 20 else ("intermediario" if i <= 40 else "dificil")
        
        opts = {}
        distratores_list = list(data["distratores"])
        
        for letter in ["A", "B", "C", "D", "E"]:
            if letter == target_gab:
                opts[letter.lower()] = data["correta"]
            else:
                opts[letter.lower()] = distratores_list.pop(0)
                
        q_obj = {
            "num": i,
            "nivel": nivel,
            "hab": data["hab"],
            "enunciado": data["enunciado"],
            "opts": opts,
            "gabarito": target_gab,
        }
        if nivel in ["basico", "intermediario"]:
            q_obj["resolucao"] = data["resolucao"]
        else:
            q_obj["resolucao_etapas"] = data["resolucao_etapas"]
            
        processed_questions.append(q_obj)
        
    lines = []
    header = """---
série: "Ensino Médio"
disciplina: "História"
objeto_de_conhecimento: "A Ruptura Religiosa na Europa do Século XVI: A Crise Institucional e Moral do Clero Romano (Simonia e Venda de Indulgências); Martinho Lutero e a Reforma Luterana na Alemanha (As 95 Teses de Wittenberg, A Salvação pela Fé e a Livre Interpretação das Escrituras); João Calvino e a Teoria da Predestinação Absoluta (A Relação Histórica entre a Ética Calvinista e o Espírito do Capitalismo); O Cisma Anglicano de Henrique VIII na Inglaterra; A Contrarreforma Católica: O Concílio de Trento, O Tribunal do Santo Ofício da Inquisição, O Index Librorum Prohibitorum e a Criação da Companhia de Jesus."
ebook_fonte: "em-his-c46-reformas-religiosas-fratura-cristandade-ocidental.md"
habilidades: "EM13CHS101, EM13CHS102, EM13CHS104, EM13CHS501"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
---

# A Ruptura Religiosa na Europa do Século XVI: A Crise Institucional e Moral do Clero Romano (Simonia e Venda de Indulgências); Martinho Lutero e a Reforma Luterana na Alemanha (As 95 Teses de Wittenberg, A Salvação pela Fé e a Livre Interpretação das Escrituras); João Calvino e a Teoria da Predestinação Absoluta (A Relação Histórica entre a Ética Calvinista e o Espírito do Capitalismo); O Cisma Anglicano de Henrique VIII na Inglaterra; A Contrarreforma Católica: O Concílio de Trento, O Tribunal do Santo Ofício da Inquisição, O Index Librorum Prohibitorum e a Criação da Companhia de Jesus.

"""
    lines.append(header)
    lines.append("## Nível Básico (Questões 1-20)\n")
    for q in processed_questions:
        if q["num"] == 21:
            lines.append("## Nível Intermediário (Questões 21-40)\n")
        elif q["num"] == 41:
            lines.append("## Nível Difícil (Questões 41-60)\n")
            
        lines.append(f"<!-- id: q{q['num']:02d} | tipo: multipla-escolha | habilidade: {q['hab']} | dificuldade: {q['nivel']} | objeto: a-ruptura-religiosa-na-europa-do-seculo-xvi -->")
        lines.append(f"### Questão {q['num']:02d}\n")
        lines.append(f"{q['enunciado']}\n")
        for let in ["a", "b", "c", "d", "e"]:
            lines.append(f"{let}) {q['opts'][let]}")
        lines.append("")
        lines.append(f"**Gabarito:** {q['gabarito']}\n")
        
        if q["nivel"] in ["basico", "intermediario"]:
            lines.append(f"**Resolução:**\n{q['resolucao']}\n")
        else:
            lines.append("**Resolução Detalhada:**")
            for e_idx, etapa in enumerate(q["resolucao_etapas"], start=1):
                lines.append(f"- **Etapa {e_idx}:** {etapa}")
            lines.append("")
            
    referencias = """## Referências

- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular: Educação é a Base*. Brasília: MEC/SEB, 2018.
- CALVINO, João. *As Institutas ou Instituição da Religião Cristã*. São Paulo: Cultura Cristã, 2006.
- DELUMEAU, Jean. *O Nascimento e a Afirmação da Reforma*. São Paulo: Pioneira, 1989.
- ELTON, G. R. *A Europa Durante a Reforma: 1517-1559*. Lisboa: Editorial Presença, 1982.
- HILL, Christopher. *O Eleito de Deus: Oliver Cromwell e a Revolução Inglesa*. São Paulo: Companhia das Letras, 1990.
- LUTERO, Martinho. *Da Liberdade do Cristão*. São Paulo: Unesp, 1998.
- PROSPERI, Adriano. *O Concílio de Trento: Uma Introdução Histórica*. São Paulo: Loyola, 2013.
- WEBER, Max. *A Ética Protestante e o "Espírito" do Capitalismo*. Tradução de José Marcos Mariani de Macedo. São Paulo: Companhia das Letras, 2004.
"""
    lines.append(referencias)
    
    conteudo = "\n".join(lines)
    with open('temp_draft_c46.md', 'w', encoding='utf-8') as f_out:
        f_out.write(conteudo)
    print("temp_draft_c46.md gerado com sucesso!")

    # Verificacao de gabaritos
    from collections import Counter
    gabs = [q["gabarito"] for q in processed_questions]
    print("Contagem de gabaritos:", Counter(gabs))

if __name__ == '__main__':
    run()

# -*- coding: utf-8 -*-
"""
Gerador de Exercícios de História EM - Capítulo 49
Objeto de Conhecimento: Vanguardas Europeias e o Modernismo no Brasil: A Semana de 1922 e a Identidade Nacional
Gera 60 exercícios perfeitamente alinhados, com gabarito cíclico (12 de cada letra),
sem vocabulário pedante e estritamente aderente ao e-book fonte.
"""

import sys
from collections import Counter

def generate_c49():
    cycle = ["A", "B", "C", "D", "E"]
    
    # 20 Básicas (1 a 20)
    raw_basico = [
        # Q1 -> A
        {
            "hab": "EM13CHS101",
            "enunciado": "A vanguarda artística europeia do início do século XX caracterizada pela geometrização dos corpos, fragmentação poligonal e abolição da perspectiva tradicional renascentista foi o:",
            "correta": "Cubismo.",
            "distratores": [
                "Romantismo.",
                "Parnasianismo.",
                "Neoclassicismo.",
                "Realismo Acadêmico."
            ],
            "resolucao": "O Cubismo, fundado por Picasso e Braque a partir de 1907, rompeu com a ilusão do ponto de fuga clássico, mostrando múltiplos ângulos simultâneos de um objeto."
        },
        # Q2 -> B
        {
            "hab": "EM13CHS104",
            "enunciado": "O Futurismo, movimento vanguardista fundado pelo escritor italiano Filippo Tommaso Marinetti em seu manifesto de 1909, destacou-se por:",
            "correta": "exaltar a velocidade, as máquinas a motor, o dinamismo industrial e glorificar a guerra como 'higiene do mundo'.",
            "distratores": [
                "pregar o retorno à vida camponesa medieval e a cópia de manuscritos nos mosteiros.",
                "exigir a proteção rigorosa de todos os museus e bibliotecas como templos sagrados da arte.",
                "defender o pacifismo universal incondicional e o desarmamento de todos os exércitos europeus.",
                "propor a pintura exclusiva de santos e anjos com técnicas da escola florentina do século XV."
            ],
            "resolucao": "O Futurismo cultuava a velocidade, a tecnologia dos automóveis e as armas industriais, rejeitando o passado acadêmico de forma agressiva."
        },
        # Q3 -> C
        {
            "hab": "EM13CHS205",
            "enunciado": "O Dadaísmo, surgido em Zurique em 1916 sob a liderança de Tristan Tzara e Marcel Duchamp, respondeu ao massacre da Primeira Guerra Mundial com:",
            "correta": "a 'anti-arte' iconoclasta, o deboche ao mercado burguês e a criação dos 'ready-mades' (como o mictório invertido 'A Fonte').",
            "distratores": [
                "a defesa incondicional da métrica clássica e do preciosismo vocabular nos versos alexandrinos.",
                "o financiamento naval de tropas monárquicas para restaurar a dinastia dos czares na Rússia.",
                "a pintura hiper-realista fotográfica de generais em desfiles comemorativos de vitórias militares.",
                "a imposição do latim eclesiástico como a única língua autorizada nas exposições de arte."
            ],
            "resolucao": "O Dadaísmo fez do absurdo, do acaso e do deboche sua bandeira para protestar contra a carnificina racionalizada da Primeira Guerra, desfuncionalizando objetos industriais."
        },
        # Q4 -> D
        {
            "hab": "EM13CHS501",
            "enunciado": "A vanguarda do Surrealismo, lançada em Paris por André Breton em 1924, fundamentou sua proposta estética principalmente em:",
            "correta": "explorar o inconsciente, os delírios oníricos e a imaginação livre sem a censura da razão lógica, inspirando-se na psicanálise de Sigmund Freud.",
            "distratores": [
                "desenhar plantas arquitetônicas exatas de fábricas de tecidos mecânicos da Inglaterra.",
                "obedecer estritamente aos manuais da Academia Francesa de Letras sobre rimas poéticas.",
                "ensinar operários industriais a calcularem a velocidade média de trens a vapor nas ferrovias.",
                "reproduzir em estátuas de mármore branco as divindades do panteão olímpico grego clássico."
            ],
            "resolucao": "O Surrealismo valorizou o mundo dos sonhos, o automatismo psíquico e o inconsciente freudiano como mananciais de uma realidade superior (a surrealidade)."
        },
        # Q5 -> E
        {
            "hab": "EM13CHS101",
            "enunciado": "Em 1917, a exposição de arte da pintora Anita Malfatti em São Paulo causou enorme escândalo cultural e motivou o artigo demolidor 'Paranoia ou Mistificação?', escrito por:",
            "correta": "Monteiro Lobato.",
            "distratores": [
                "Mário de Andrade.",
                "Oswald de Andrade.",
                "Graça Aranha.",
                "Victor Brecheret."
            ],
            "resolucao": "Monteiro Lobato atacou com veemência a estética moderna de Anita Malfatti, acusando seus quadros expressionistas de serem aberrações parecidas com desenhos de loucos."
        },
        # Q6 -> A
        {
            "hab": "EM13CHS104",
            "enunciado": "A histórica Semana de Arte Moderna realizou-se em fevereiro de 1922 na cidade de São Paulo, tendo como palco principal:",
            "correta": "o Teatro Municipal de São Paulo.",
            "distratores": [
                "o Palácio do Catete.",
                "a Estação da Luz.",
                "o Museu do Ipiranga.",
                "a Faculdade de Direito do Largo de São Francisco."
            ],
            "resolucao": "A Semana de Arte Moderna ocorreu entre 13 e 18 de fevereiro de 1922 no suntuoso Teatro Municipal de São Paulo, financiada por cafeicultores paulistas."
        },
        # Q7 -> B
        {
            "hab": "EM13CHS205",
            "enunciado": "Na segunda noite da Semana de 1922, a leitura do poema satírico 'Os Sapos' provocou vaias, uivos e escândalo na plateia. Esse poema, que ridicularizava os parnasianos, foi escrito por:",
            "correta": "Manuel Bandeira.",
            "distratores": [
                "Carlos Drummond de Andrade.",
                "Castro Alves.",
                "Olavo Bilac.",
                "Casimiro de Abreu."
            ],
            "resolucao": "O poema de Manuel Bandeira (declamado no palco por Ronald de Carvalho) zombava com ironia do rigor métrico e da falta de sentimento da poesia parnasiana."
        },
        # Q8 -> C
        {
            "hab": "EM13CHS501",
            "enunciado": "Durante as apresentações musicais da Semana de 1922, o maestro Heitor Villa-Lobos foi ruidosamente vaiado pela plateia conservadora porque:",
            "correta": "subiu ao palco calçando um sapato e um chinelo (devido a um calo inflamado), gesto que o público tomou como provocação futurista.",
            "distratores": [
                "recusou-se a tocar instrumentos e exigiu que o público cantasse o hino da Alemanha.",
                "destruiu seu violoncelo com um machado em frente aos camarotes da elite cafeeira.",
                "declarou seu apoio armado aos marinheiros insurgentes da Revolta da Chibata carioca.",
                "abandonou o teatro na primeira música para assistir a uma partida de futebol de várzea."
            ],
            "resolucao": "O calçado improvisado de Villa-Lobos gerou enorme revolta na plateia burguesa, que viu no chinelo um desrespeito debochado às normas de vestimenta do teatro."
        },
        # Q9 -> D
        {
            "hab": "EM13CHS101",
            "enunciado": "O escultor ítalo-brasileiro que expôs no saguão do Teatro Municipal em 1922 peças arrojadas de linhas geométricas e volumetria inovadora foi:",
            "correta": "Victor Brecheret.",
            "distratores": [
                "Aleijadinho.",
                "Mestre Valentim.",
                "Auguste Rodin.",
                "Cândido Portinari."
            ],
            "resolucao": "Victor Brecheret apresentou esculturas modernas em bronze e granito (como a maquete do Monumento às Bandeiras), rompendo com o academicismo clássico."
        },
        # Q10 -> E
        {
            "hab": "EM13CHS104",
            "enunciado": "O 'Movimento Pau-Brasil', lançado por Oswald de Andrade em 1924, defendia uma proposta estética baseada em:",
            "correta": "uma poesia límpida e sintética de 'exportação', que unia a floresta e a escola e redescobria a língua viva e popular do Brasil.",
            "distratores": [
                "a destruição imediata de todas as árvores de pau-brasil para alimentar caldeiras a vapor de ferrovias.",
                "o cultivo exclusivo de café e a proibição da escrita de romances que não exaltassem os barões agrários.",
                "a tradução compulsória de todos os livros nacionais para o francês clássico da corte de Luís XIV.",
                "a adoção obrigatória das rimas ricas do parnasianismo em todos os documentos oficiais da República."
            ],
            "resolucao": "O Movimento Pau-Brasil propôs redescobrir o país real sem os ornamentos parnasianos pedantes, criando uma poesia original pronta para ser exportada ao mundo."
        },
        # Q11 -> A
        {
            "hab": "EM13CHS205",
            "enunciado": "A tela 'Abaporu' (1928), obra seminal de Tarsila do Amaral que inspirou o Manifesto Antropófago de Oswald de Andrade, representa:",
            "correta": "uma figura humana solitária e nua com pé e perna monumentais assentados na terra, cabeça diminuta e um cacto sob o sol.",
            "distratores": [
                "uma batalha naval entre navios corsários holandeses e galeões de guerra da marinha de Portugal.",
                "o retrato oficial a óleo do imperador d. Pedro II cercado por ministros da corte monárquica.",
                "uma fábrica têxtil com operários marchando em greve geral nas ruas do centro da cidade de São Paulo.",
                "uma procissão de santos católicos pelas ladeiras históricas da cidade mineira de Ouro Preto."
            ],
            "resolucao": "O 'Abaporu' (o homem que come carne humana em tupi) impressionou Oswald com seus membros gigantes fincados na terra e cabeça pequena, disparando a fase antropofágica."
        },
        # Q12 -> B
        {
            "hab": "EM13CHS501",
            "enunciado": "A ideia central do 'Manifesto Antropófago' (1928) formulada por Oswald de Andrade consistia em:",
            "correta": "devorar criticamente a técnica e as vanguardas da cultura estrangeira para transformá-las em uma síntese autêntica, brasileira e livre.",
            "distratores": [
                "adotar o canibalismo real e obrigatório nas aldeias camponesas para conter o avanço do desemprego.",
                "rejeitar qualquer tipo de contato com livros ou filmes estrangeiros para viver em isolamento geográfico.",
                "copiar de forma idêntica e sem qualquer alteração os manifestos futuristas dos poetas da Itália fascista.",
                "entregar a gestão dos museus brasileiros às embaixadas da França, da Inglaterra e da Suécia."
            ],
            "resolucao": "A antropofagia modernista utilizou o canibalismo ritual indígena como metáfora de deglutição cultural: comer a cultura do colonizador e regurgitar uma criação brasileira original."
        },
        # Q13 -> C
        {
            "hab": "EM13CHS101",
            "enunciado": "A célebre paródia 'Tupy, or not tupy: that is the question', presente no Manifesto Antropófago, apropriou-se da frase de:",
            "correta": "William Shakespeare, no drama clássico 'Hamlet'.",
            "distratores": [
                "Dante Alighieri, na 'Divina Comédia'.",
                "Luís de Camões, em 'Os Lusíadas'.",
                "Miguel de Cervantes, em 'Dom Quixote'.",
                "Johann Wolfgang von Goethe, em 'Fausto'."
            ],
            "resolucao": "Oswald parodiou o célebre dilema existencial de Hamlet ('To be, or not to be'), sintetizando o embate entre a identidade originária nativa (tupy) e a colonização."
        },
        # Q14 -> D
        {
            "hab": "EM13CHS104",
            "enunciado": "A respeito da presença de Tarsila do Amaral nos dias da Semana de Arte Moderna de fevereiro de 1922 em São Paulo, a historiografia esclarece que a pintora:",
            "correta": "não estava no Brasil durante a Semana de 22, pois encontrava-se em Paris estudando arte e integrou-se ao grupo ao retornar meses depois.",
            "distratores": [
                "foi a oradora principal na primeira noite, declamando manifestos no saguão do Teatro Municipal.",
                "recusou-se a participar do movimento por ser monarquista fiel à princesa Isabel de Bragança.",
                "comandou a orquestra musical do evento após uma briga aberta com o maestro Heitor Villa-Lobos.",
                "atuou como cenógrafa exclusiva de todas as peças de teatro apresentadas no palco paulistano."
            ],
            "resolucao": "Tarsila estava em Paris em fevereiro de 1922. Ela retornou a São Paulo em junho daquele ano, unindo-se então a Anita Malfatti, Mário, Oswald e Menotti (o 'Grupo dos Cinco')."
        },
        # Q15 -> E
        {
            "hab": "EM13CHS205",
            "enunciado": "A vertente modernista dissidente de extrema-direita surgida nos anos 1920 em oposição à antropofagia de Oswald de Andrade ficou conhecida como:",
            "correta": "o Movimento Verde-Amarelo (ou Movimento da Anta), que desembocou no Integralismo de Plínio Salgado.",
            "distratores": [
                "o Partido Trabalhista Brasileiro liderado pelos operários da bacia têxtil do rio Tamanduateí.",
                "a Sociedade Protetora dos Museus Históricos criada pelos cafeicultores do vale do Paraíba.",
                "o Grêmio Futurista de Salvador chefiado por marinheiros revoltosos da esquadra de couraçados.",
                "a Associação de Artistas Católicos Tradicionais devotos das relíquias sagradas de Roma."
            ],
            "resolucao": "O grupo Verde-Amarelo (Plínio Salgado, Cassiano Ricardo, Menotti del Picchia) pregava um nacionalismo ufanista e autoritário que deu origem à Ação Integralista Brasileira em 1932."
        },
        # Q16 -> A
        {
            "hab": "EM13CHS501",
            "enunciado": "A escritora, jornalista e militante comunista Patrícia Galvão (a Pagu) destacou-se na fase madura do modernismo brasileiro por publicar em 1933 o romance proletário:",
            "correta": "'Parque Industrial'.",
            "distratores": [
                "'Vidas Secas'.",
                "'Macunaíma'.",
                "'Menino de Engenho'.",
                "'Capitães da Areia'."
            ],
            "resolucao": "Pagu escreveu 'Parque Industrial', considerado o primeiro romance proletário brasileiro, denunciando a exploração das operárias nas fábricas de São Paulo."
        },
        # Q17 -> B
        {
            "hab": "EM13CHS101",
            "enunciado": "A segunda fase do Modernismo no Brasil (o 'Romance de 30', entre 1930 e 1945) caracterizou-se pela transição da irreverência formal de 1922 para:",
            "correta": "o regionalismo crítico de denúncia social da seca, da miséria camponesa e dos conflitos de classe no Nordeste e nas cidades.",
            "distratores": [
                "o retorno às regras rígidas da métrica parnasiana e à escrita exclusiva de sonetos em latim.",
                "a exaltação ingênua e ufanista da elite aristocrática açucareira e das festas de salão da corte.",
                "o abandono completo de qualquer temática brasileira em benefício da mitologia celta ancestral.",
                "a produção de peças publicitárias para divulgar a venda de terras públicas a armadores ingleses."
            ],
            "resolucao": "A geração de 30 (Graciliano Ramos, Rachel de Queiroz, Jorge Amado, José Lins do Rego) focou na crueza documental das dores sociais do país, como o drama dos retirantes."
        },
        # Q18 -> C
        {
            "hab": "EM13CHS104",
            "enunciado": "Na obra-prima 'Macunaíma: O Herói sem Nenhum Caráter' (1928), Mário de Andrade construiu um herói rapsódico que personifica:",
            "correta": "a síntese híbrida, multifacetada e contraditória da identidade cultural brasileira, fundindo elementos indígenas, negros e europeus.",
            "distratores": [
                "um cavaleiro nobre medieval que luta para salvar os privilégios das cortes reais lusitanas.",
                "um soldado prussiano disciplinado que viaja pelo mundo para impor a ordem positivista rígida.",
                "um pregador jesuíta que tenta proibir as manifestações populares de carnaval nas praias cariocas.",
                "um comerciante ganancioso que tenta transformar toda a selva amazônica em plantações de café."
            ],
            "resolucao": "Macunaíma representa a própria plasticidade do povo brasileiro: um herói mutável, sem caráter definitivo (no sentido de essência congelada), mestiço e polifônico."
        },
        # Q19 -> D
        {
            "hab": "EM13CHS205",
            "enunciado": "O artista plástico que desenhou a capa do catálogo oficial da Semana de Arte Moderna de 1922 e expôs telas de grande relevância no evento foi:",
            "correta": "Emiliano Di Cavalcanti.",
            "distratores": [
                "Candido Portinari.",
                "Pedro Américo.",
                "Victor Meirelles.",
                "Lasar Segall."
            ],
            "resolucao": "Di Cavalcanti foi um dos idealizadores do evento, elaborou o catálogo com traços expressionistas e exibiu pinturas com temas populares brasileiros."
        },
        # Q20 -> E
        {
            "hab": "EM13CHS501",
            "enunciado": "Na década de 1960, a metáfora antropofágica oswaldiana foi resgatada e atualizada na cultura brasileira por meio do movimento:",
            "correta": "da Tropicália (Tropicalismo), que fundiu guitarras elétricas estrangeiras com ritmos de baião, samba e vanguarda poética.",
            "distratores": [
                "da Jovem Guarda, que imitava sem alterações as canções de rock romântico em língua inglesa.",
                "da Bossa Nova purista, que proibia o uso de qualquer instrumento elétrico ou ritmo nordestino.",
                "do Integralismo restaurado, que exigia a censura de todas as músicas que não falassem da pátria.",
                "do Cinema Novo documental, que recusava qualquer diálogo com a música popular urbana das rádios."
            ],
            "resolucao": "O Tropicalismo de Caetano Veloso, Gilberto Gil e Tom Zé deglutiu a cultura pop internacional (guitarras elétricas) e a cultura popular brasileira, revitalizando a Antropofagia."
        }
    ]
    
    # 20 Intermediárias (21 a 40)
    raw_inter = [
        # Q21 -> A
        {
            "hab": "EM13CHS101",
            "enunciado": "Analise o impacto da Primeira Guerra Mundial na crise da arte acadêmica do século XIX:\\n\\nI. A destruição em massa pelas armas industriais abalou a confiança na civilização burguesa europeia e em suas formas artísticas tradicionais.\\nII. As vanguardas como o Dadaísmo responderam ao desespero bélico com a quebra de regras formais e a recusa da racionalidade comercial.\\nIII. Os artistas modernistas defenderam que as pinturas em tela deveriam ser substituídas unicamente por fotografias militares de trincheiras.\\n\\nEstá correto o que se afirma em:",
            "correta": "I e II, apenas.",
            "distratores": [
                "III, apenas.",
                "I e III, apenas.",
                "II e III, apenas.",
                "I, II e III."
            ],
            "resolucao": "As proposições I e II estão corretas. A proposição III é incorreta, pois as vanguardas buscaram novas linguagens plásticas (abstração, colagens, ready-mades), e não o mero registro fotográfico bélico."
        },
        # Q22 -> B
        {
            "hab": "EM13CHS104",
            "enunciado": "A influência da arte escultórica africana sobre a gênese do Cubismo (especialmente em Pablo Picasso ao pintar 'Les Demoiselles d'Avignon' em 1907) decorreu de:",
            "correta": "a síntese geométrica expressiva e a estilização das máscaras rituais africanas, que libertaram os europeus da obrigação de reproduzir fielmente a anatomia clássica.",
            "distratores": [
                "um pedido formal dos chefes tribais da bacia do rio Níger para que seus ritos fossem ensinados nas escolas de Roma.",
                "a exigência do governo colonial francês de que todas as galerias de Paris exibissem apenas artesanato importado da Argélia.",
                "a tentativa de Picasso de provar a superioridade das ferramentas de metal polido utilizadas nas indústrias inglesas.",
                "o desejo dos pintores europeus de abandonarem o uso de tintas a óleo para trabalharem apenas com cascas de árvores secas."
            ],
            "resolucao": "O contato com as máscaras da África Ocidental revelou a Picasso a força da abstração formal e da síntese não mimética, servindo de ponto de partida revolucionário para o Cubismo."
        },
        # Q23 -> C
        {
            "hab": "EM13CHS205",
            "enunciado": "No famoso poema 'Pronominais', publicado em 1925, Oswald de Andrade escreveu:\\n\\n'Dê-me um cigarro / Diz a gramática / Do professor e do aluno / E do mulato sabido / Mas o bom negro e o bom branco / Da Nação Brasileira / Dizem todos os dias / Deixa disso camarada / Me dá um cigarro.'\\n\\nA mensagem estética e social desse texto consiste em:",
            "correta": "valorizar a fala cotidiana e a variante linguística viva do povo brasileiro contra o preciosismo gramatical arcaico e pedante herdado de Portugal.",
            "distratores": [
                "incentivar o consumo compulsório de cigarros entre crianças das escolas primárias da capital.",
                "propor a proibição definitiva da língua portuguesa e sua substituição obrigatória pelo idioma francês.",
                "exigir que as universidades brasileiras contratem apenas professores que utilizem a próclise formal em todas as falas.",
                "defender que apenas as famílias nobres de linhagem fidalga possuem autorização legal para conversar nas ruas."
            ],
            "resolucao": "O poema faz uma crítica anticolonial e democrática: a língua real do Brasil mestiço ('Me dá um cigarro') supera a rigidez engessada da norma culta lusitana ('Dê-me um cigarro')."
        },
        # Q24 -> D
        {
            "hab": "EM13CHS501",
            "enunciado": "A respeito do contexto socioeconômico da cidade de São Paulo em 1922 que propiciou a realização da Semana de Arte Moderna, destaca-se:",
            "correta": "a acelerada expansão industrial, a urbanização e a riqueza dos capitais cafeeiros, que desejavam afirmar São Paulo como a metrópole mais moderna e cosmopolita do país.",
            "distratores": [
                "o declínio completo do comércio de exportação de café e a volta ao plantio manual de cana nos arredores da Sé.",
                "o isolamento geográfico de São Paulo que impedia a chegada de notícias e jornais impressos na Europa.",
                "a ausência total de imigrantes estrangeiros nas fábricas têxteis instaladas nos bairros do Brás e da Mooca.",
                "a decisão dos industriais paulistas de fecharem todas as linhas de trens para incentivar o transporte em lombo de burro."
            ],
            "resolucao": "São Paulo vivia um 'boom' industrial e urbano proporcionado pelos lucros cafeeiros, e a Semana de 22 refletiu a ambição cosmopolita de sua elite em liderar a modernidade cultural brasileira."
        },
        # Q25 -> E
        {
            "hab": "EM13CHS101",
            "enunciado": "A recepção hostil do público conservador paulistano aos artistas da Semana de 1922 no Teatro Municipal evidenciou:",
            "correta": "o abismo cultural entre a audácia das rupturas formais de vanguarda e o gosto tradicionalista da oligarquia cafeeira, acostumada com a arte acadêmica e a ópera italiana.",
            "distratores": [
                "a concordância total dos jornais diários que declararam os jovens poetas os novos líderes supremos da República.",
                "o sucesso financeiro instantâneo das vendas de quadros que esgotou todas as peças expostas em poucas horas.",
                "uma rebelião armada camponesa que invadiu o teatro para exigir a queima de todos os violoncelos da orquestra.",
                "a expulsão imediata de todos os poetas modernistas do território nacional por ordem judicial do presidente da República."
            ],
            "resolucao": "A elite paulista que frequentava o Teatro Municipal esperava concertos líricos convencionais; deparar-se com versos livres, chinelo de pano e figuras distorcidas gerou choque e revolta indignada."
        },
        # Q26 -> A
        {
            "hab": "EM13CHS104",
            "enunciado": "A célebre conferência de abertura da Semana de Arte Moderna (13 de fevereiro de 1922), proferida pelo consagrado escritor Graça Aranha sob o título 'A Emoção Estética na Arte Moderna', teve grande impacto porque:",
            "correta": "rompeu o isolamento dos jovens vanguardistas ao emprestar o prestígio de um membro ilustre da Academia Brasileira de Letras para legitimar a rebelião modernista.",
            "distratores": [
                "determinou a demolição imediata do Teatro Municipal para construir um campo de pouso de aviões.",
                "exigiu que todos os escritores da noite fossem presos em flagrante por desrespeito às leis de trânsito da cidade.",
                "declarou que a literatura parnasiana era perfeita e que os jovens deveriam queimar seus manuscritos em praça pública.",
                "propôs a restauração da suserania da Coroa de Portugal sobre os teatros e salas de concerto de todo o Brasil."
            ],
            "resolucao": "Graça Aranha pertencia à venerada Academia Brasileira de Letras; sua adesão ao movimento conferiu peso institucional à rebelião dos jovens modernistas contra o passadismo."
        },
        # Q27 -> B
        {
            "hab": "EM13CHS205",
            "enunciado": "A tela 'Operários' (1933), pintada por Tarsila do Amaral após sua viagem à União Soviética, marcou a transição da artista para a fase social do modernismo ao retratar:",
            "correta": "uma pirâmide de dezenas de rostos cansados de trabalhadores de diversas origens étnicas e migratórias sobrepostos diante de chaminés industriais cinzentas.",
            "distratores": [
                "um grupo de fazendeiros aristocráticos brindando com taças de champanhe nos salões de baile de Paris.",
                "guerreiros indígenas combatendo soldados colonizadores portugueses armados de arcabuzes no litoral da Bahia.",
                "uma paisagem desértica com animais míticos alados voando sobre montanhas cobertas por neves eternas.",
                "anjos barrocos esculpidos em madeira dourada decorando o altar-mor de uma catedral da corte de Lisboa."
            ],
            "resolucao": "A tela 'Operários' é um monumento visual da industrialização paulistana, capturando a diversidade étnica da classe trabalhadora e a melancolia do trabalho assalariado fabril."
        },
        # Q28 -> C
        {
            "hab": "EM13CHS501",
            "enunciado": "No manifesto antropofágico, a deglutição do inimigo praticada pelos índios tupinambás foi reconfigurada simbolicamente como:",
            "correta": "um ato de assimilação crítica no qual se devora a força, o conhecimento e a técnica do outro para enriquecer a própria identidade, sem perder a autenticidade.",
            "distratores": [
                "uma apologia ao assassinato violento de todos os imigrantes que desembarcassem nas praias brasileiras.",
                "um ritual religioso para garantir chuvas nas plantações de café do interior do estado de São Paulo.",
                "uma prova de que as civilizações ocidentais deveriam ser extintas pela força das armas de fogo.",
                "uma justificativa econômica para legalizar o roubo de sacas de açúcar nos armazéns do porto de Santos."
            ],
            "resolucao": "Os tupinambás não comiam o inimigo por fome, mas para assimilar suas virtudes guerreiras; metaforicamente, o modernismo canibaliza as técnicas ocidentais para fortificar a arte nacional."
        },
        # Q29 -> D
        {
            "hab": "EM13CHS101",
            "enunciado": "A respeito da relação entre o Romantismo indianista do século XIX (José de Alencar) e o Modernismo de 1922 em relação à figura indígena, verifica-se que:",
            "correta": "enquanto o Romantismo idealizou o índio como um nobre herói cavalheiresco com virtudes europeias, o Modernismo o retratou com irreverência, autenticidade e humor popular (como em Macunaíma).",
            "distratores": [
                "ambos os movimentos consideravam os povos indígenas como raças inferiores que deveriam ser expulsas das cidades.",
                "o Modernismo baniu qualquer menção a termos tupis ou crenças populares em romances e poemas.",
                "o Romantismo alencariano utilizava palavras obscenas e paródias satíricas para ridicularizar os chefes tribais.",
                "os modernistas propuseram a destruição das reservas florestais para acelerar o plantio de cana no vale amazônico."
            ],
            "resolucao": "Alencar europeizou o indígena (Peri é um cavaleiro medieval disfarçado de índio); Mário de Andrade resgatou o indígena real, mítico e contraditório nas lendas recolhidas da tradição popular."
        },
        # Q30 -> E
        {
            "hab": "EM13CHS104",
            "enunciado": "O poema-piada, gênero inovador largamente explorado por Oswald de Andrade nos livros 'Pau-Brasil' e 'Primeiro Caderno do Aluno de Poesia Oswald de Andrade', caracterizou-se por:",
            "correta": "versos curtíssimos, humor fulminante, quebra de solenidade acadêmica e síntese de cenas cotidianas com linguagem telegráfica.",
            "distratores": [
                "sonetos longos com mais de duzentos versos rimados rigorosamente segundo a gramática latina de Cícero.",
                "cânticos fúnebres de arrependimento espiritual destinados a serem entoados durante os velórios clericais.",
                "ensaios teóricos prolixos sobre a composição química dos solos agrícolas do interior do estado de São Paulo.",
                "tratados jurídicos versificados voltados a orientar os juízes nos julgamentos de crimes de falsificação de moedas."
            ],
            "resolucao": "O poema-piada oswaldiano demoliu a empáfia dos poetas parnasianos com pílulas de humor e ironia crítica rápida ('Amor / humor'), revolucionando a poesia brasileira."
        },
        # Q31 -> A
        {
            "hab": "EM13CHS205",
            "enunciado": "Em 1924, uma comitiva de artistas modernistas paulistas realizou a célebre 'viagem de redescoberta do Brasil' pelas cidades coloniais barrocas de Minas Gerais. O impacto cultural dessa expedição traduziu-se em:",
            "correta": "um olhar de fascínio e orgulho pelo Barroco de Aleijadinho e Mestre Ataíde, reconhecendo ali a primeira manifestação genuína de uma arte mestiça e autônoma brasileira.",
            "distratores": [
                "um pedido ao governo estadual de Minas Gerais para demolir todas as igrejas de Ouro Preto e abrir fábricas têxteis.",
                "a decisão unânime de abandonar a língua portuguesa e adotar o dialeto florentino do século XV nos jornais.",
                "uma revolta armada que tentou separar o estado de Minas Gerais da federação brasileira com apoio naval suíço.",
                "o repúdio definitivo a qualquer escultura em pedra-sabão por julgá-la material tosco e desprovido de beleza."
            ],
            "resolucao": "Guiados pelo poeta Blaise Cendrars, os modernistas redescobriram o barroco mineiro do século XVIII, enxergando na genialidade de Aleijadinho as raízes da originalidade brasileira."
        },
        # Q32 -> B
        {
            "hab": "EM13CHS501",
            "enunciado": "A fratura ideológica do Modernismo nos anos 1930 revelou que o movimento abrigava projetos políticos antagônicos. Essa oposição manifestou-se com nitidez entre:",
            "correta": "a vanguarda de esquerda ligada a Oswald de Andrade e Pagu e a extrema-direita do Movimento Verde-Amarelo de Plínio Salgado, que fundou o Integralismo fascista.",
            "distratores": [
                "os poetas que queriam que todas as poesias fossem cantadas em latim e os que exigiam a leitura em alemão.",
                "os pintores que defendiam o uso exclusivo da tinta a óleo e os escultores que exigiam o uso de mármore de Carrara.",
                "os fazendeiros de café do oeste paulista que queriam vender açúcar e os comerciantes que exportavam borracha.",
                "os músicos que apoiavam a orquestra sinfônica da marinha e os maestros que defendiam o coro das paróquias rurais."
            ],
            "resolucao": "O modernismo rachou na década de 30: enquanto a ala antropofágica aproximou-se do comunismo e das lutas operárias, a ala verde-amarela aliou-se ao fascismo integralista."
        },
        # Q33 -> C
        {
            "hab": "EM13CHS101",
            "enunciado": "O conceito de 'ready-made', criado pelo artista francês Marcel Duchamp em 1913 e difundido no seio do movimento Dadaísta, desafiou as convenções estéticas burguesas ao:",
            "correta": "retirar objetos utilitários de fabricação industrial seriada de seu contexto cotidiano e inseri-los no museu, transferindo o valor da obra da habilidade manual para o conceito e a escolha do artista.",
            "distratores": [
                "restaurar com precisão cirúrgica as esculturas da Grécia clássica que haviam perdido os braços durante as guerras.",
                "exigir que todos os quadros fossem pintados exclusivamente no escuro para testar a sensibilidade tátil dos mestres.",
                "proibir que qualquer visitante entrasse nas galerias de arte calçando sapatos que tivessem cadarços de algodão.",
                "determinar que as obras de arte deveriam ser vendidas exclusivamente a membros de famílias reais coroadas."
            ],
            "resolucao": "Ao assinar uma roda de bicicleta ou um mictório (*A Fonte*), Duchamp abalou a ideia tradicional de arte como artesanato virtuoso: a arte passa a ser a atitude mental e o questionamento do sistema institucional."
        },
        # Q34 -> D
        {
            "hab": "EM13CHS104",
            "enunciado": "A respeito do romance 'Vidas Secas' (1938), de Graciliano Ramos, obra-prima do Regionalismo de 30, o estilo literário do autor caracteriza-se por:",
            "correta": "uma linguagem concisa, despojada de sentimentalismos e adjetivos fáceis, refletindo a aridez da caatinga e a mudez sufocada dos retirantes Fabiano e Sinhá Vitória perante a opressão dos poderosos.",
            "distratores": [
                "versos rimados em estilo parnasiano que celebram a fartura de chuvas e a abundância de alimentos no sertão.",
                "um enredo cômico e carnavalesco em que os personagens viajam em caravelas para se tornarem barões de café em Paris.",
                "um tratado jurídico formal que reproduz minuciosamente os artigos do Código Civil de 1916 sem diálogos humanos.",
                "um diário místico de orações em língua latina rezadas por eremitas nos picos das serras da Chapada Diamantina."
            ],
            "resolucao": "Graciliano depurou a linguagem até o osso: seu estilo seco e contido espelha a terra calcinada pelo sol e a incapacidade de articulação verbal dos personagens esmagados pela estrutura latifundiária."
        },
        # Q35 -> E
        {
            "hab": "EM13CHS205",
            "enunciado": "A publicação da revista modernista 'Klaxon' em São Paulo entre 1922 e 1923 teve papel estratégico para a divulgação do grupo porque:",
            "correta": "foi o primeiro órgão periódico do Modernismo brasileiro a veicular artigos críticos, tipografia arrojada e anúncios publicitários paródicos que consolidavam as propostas da Semana.",
            "distratores": [
                "era um boletim diário da diocese católica de São Paulo voltado a arrecadar doações para orfanatos de meninas.",
                "funcionava como catálogo comercial exclusivo para vendas de sementes de café e adubos químicos importados da Prússia.",
                "dedicava-se unicamente a publicar partituras musicais para bandas militares que desfilavam nas festas da Independência.",
                "era um jornal oficial do governo estadual paulista que publicava os editais de desapropriações de imóveis urbanos."
            ],
            "resolucao": "'Klaxon' (termo que designava a buzina dos automóveis) foi a primeira revista modernista, combinando literatura de vanguarda, diagramação dinâmica e provocação cultural urbana."
        },
        # Q36 -> A
        {
            "hab": "EM13CHS501",
            "enunciado": "Na tela 'A Boba' (1915-1916), uma das obras mais polêmicas exibidas por Anita Malfatti em sua exposição de 1917, o traço da pintora notabiliza-se por:",
            "correta": "cores não naturalistas (como tons amarelos e verdes na face), pinceladas fortes e olhar vazio e desestabilizador, rompendo frontalmente com o retrato acadêmico certinho da época.",
            "distratores": [
                "uma reprodução fotográfica exata e perfeita de uma princesa fidalga da dinastia imperial portuguesa dos Bragança.",
                "o desenho geométrico de cubos transparentes sem nenhuma referência a rostos ou corpos humanos visíveis.",
                "o uso exclusivo de tintas douradas e prateadas para imitar os ícones sacros da tradição bizantina medieval.",
                "uma pintura detalhada da fachada do Teatro Municipal de São Paulo durante uma noite de gala comemorativa."
            ],
            "resolucao": "Em 'A Boba', Anita aplicou a lição do expressionismo alemão: a cor e a forma servem para transmitir o drama psicológico interior e a angústia, não para embelezar docemente a modelo."
        },
        # Q37 -> B
        {
            "hab": "EM13CHS101",
            "enunciado": "O conceito de 'automatismo psíquico puro', formulado por André Breton no 'Manifesto Surrealista' de 1924, definia o processo criativo como:",
            "correta": "o ditado do pensamento livre de qualquer vigilância exercida pela razão e isento de qualquer preocupação estética ou moral.",
            "distratores": [
                "a memorização repetitiva de fórmulas da física mecânica newtoniana antes do início da pintura de um quadro.",
                "o treinamento militar dos artistas plásticos para aprenderem a desenhar mapas topográficos de trincheiras de guerra.",
                "a cópia exata de trechos da Bíblia sagrada com pincéis finos de pelos de camelo importados do Oriente Médio.",
                "a fiscalização minuciosa de cada palavra escrita por uma comissão de cardeais e juízes togados da capital."
            ],
            "resolucao": "O automatismo consistia em deixar a caneta ou o pincel fluírem sem censura consciente, permitindo que as associações livres e os impulsos do inconsciente emergissem na obra."
        },
        # Q38 -> C
        {
            "hab": "EM13CHS104",
            "enunciado": "No romance 'Capitães da Areia' (1937), Jorge Amado retratou a vida de um grupo de meninos abandonados nas ruas de Salvador, destacando-se na historiografia literária por:",
            "correta": "humanizar as crianças marginalizadas, denunciar a violência policial e o preconceito da burguesia e valorizar a cultura popular e as religiões de matriz afro-brasileira na Bahia.",
            "distratores": [
                "elogiar os juízes que trancavam os menores infratores em masmorras sem água ou alimentação adequada.",
                "propor a expulsão de todas as pessoas negras da cidade de Salvador para transformar as praias em resorts ingleses.",
                "defender que os órfãos deveriam ser enviados obrigatoriamente para as tropas de choque do exército na Europa.",
                "escrever um romance sem nenhum personagem humano, focado unicamente na descrição geológica das areias da praia."
            ],
            "resolucao": "Jorge Amado expôs com lirismo e engajamento social o drama dos meninos da rua, a força do candomblé e a luta dos desvalidos, tendo exemplares de seu livro queimados em praça pública pela ditadura do Estado Novo."
        },
        # Q39 -> D
        {
            "hab": "EM13CHS205",
            "enunciado": "Em 'Sentimento do Mundo' (1940), coletânea poética magistral de Carlos Drummond de Andrade, o poeta capta com dolorosa sensibilidade:",
            "correta": "a solidão do indivíduo perante a catástrofe iminente da Segunda Guerra Mundial, a ascensão do totalitarismo e a esperança na fraternidade humana dos oprimidos.",
            "distratores": [
                "a celebração da vitória militar dos exércitos fascistas italianos nas planícies do norte do mar Mediterrâneo.",
                "a ordem expressa dos generais monarquistas para que os cidadãos façam jejum de orações nas sextas-feiras santas.",
                "um conjunto de poemas satíricos e jocosos zombando da miséria das famílias camponesas que fugiam da seca.",
                "a defesa inegociável de que os versos devem ter sempre doze sílabas poéticas para agradar aos críticos do Parnaso."
            ],
            "resolucao": "Publicado no início da Segunda Guerra, o livro expressa a consciência dilacerada do poeta: 'Tenho apenas duas mãos / e o sentimento do mundo', combinando solidariedade e denúncia da barbárie."
        },
        # Q40 -> E
        {
            "hab": "EM13CHS501",
            "enunciado": "O artista plástico Cândido Portinari, embora não tenha participado da Semana de 22, consolidou-se como um dos maiores herdeiros do Modernismo brasileiro na década de 1930 ao imortalizar em murais e telas monumentais:",
            "correta": "a epopeia dolorosa dos retirantes nordestinos, o trabalho penoso nas lavouras de café e os dramas do povo brasileiro com forte expressividade geométrica e humanista.",
            "distratores": [
                "os bailes de máscara da nobreza de Versalhes com perucas brancas empoadas e espelhos dourados.",
                "as batalhas mitológicas entre os deuses Júpiter e Marte narradas nos poemas épicos da Roma antiga.",
                "a apologia aos generais nazistas durante os desfiles de tropas de infantaria militar na cidade de Berlim.",
                "o desenho geométrico de engrenagens de ferro mecânico desprovidas de qualquer presença ou afeto humano."
            ],
            "resolucao": "Portinari aliou a herança formal de vanguarda à comoção social profunda: suas séries dos 'Retirantes' e dos cafezais colocaram o trabalhador brasileiro no centro épico das artes mundiais."
        }
    ]
    
    # 20 Difíceis (41 a 60)
    raw_dificil = [
        # Q41 -> A
        {
            "hab": "EM13CHS101",
            "enunciado": "Considere o texto a seguir extraído do 'Manifesto Antropófago' (1928), de Oswald de Andrade:\\n\\n'Só a Antropofagia nos une. Socialmente. Economicamente. Filosoficamente. Única lei do mundo. Expressão mascarada de todos os individualismos, de todos os coletivismos. De todas as religiões. De todos os tratados de paz. Tupy, or not tupy that is the question.'\\n\\nExamine como esse excerto articula a metáfora canibal a um projeto de descolonização cultural da identidade brasileira.",
            "correta": "O manifesto resgata o ritual canibal tupinambá como operador crítico: o Brasil não deve nem repudiar xenofobicamente a cultura europeia nem copiá-la servilmente, mas sim devorar a técnica e a herança do colonizador para digeri-las e recriá-las em uma síntese autônoma e libertadora.",
            "distratores": [
                "O texto defende a subordinação total dos artistas nacionais aos ditames estéticos emanados das academias clássicas de pintura de Paris e Lisboa.",
                "A proposta de Oswald visava erradicar a língua portuguesa do país e impor o tupi arcaico como o único idioma falado nas relações comerciais.",
                "O documento prega o isolamento autárquico e militar do Brasil, proibindo qualquer intercâmbio de livros ou filmes com países industrializados.",
                "Oswald utilizou a metáfora para justificar a perseguição e a eliminação física dos operários imigrantes que trabalhavam nas fábricas de tecidos."
            ],
            "resolucao_etapas": [
                "Compreender a metáfora da antropofagia ritual: a deglutição do colonizador para absorver sua força e superá-lo.",
                "Analisar a recusa à cópia servil e ao nacionalismo ufanista ingênuo: o modernismo antropofágico é universalista e cosmopolita, mas a partir do solo e da raiz nacional.",
                "Concluir que 'Tupy, or not tupy' formula a busca por uma identidade autêntica, descolonizada e irreverente que supera a subalternidade cultural periférica."
            ]
        },
        # Q42 -> B
        {
            "hab": "EM13CHS104",
            "enunciado": "No polêmico artigo 'Paranoia ou Mistificação?' (1917), Monteiro Lobato escreveu:\\n\\n'Há duas espécies de artistas: uma composta dos que veem normalmente as coisas e em consequência fazem arte pura [...]; a outra espécie é formada pelos que veem anormalmente a natureza e a interpretam à luz de teorias passageiras, sob a sugestão estrábica de escolas rebeldes, surgidas cá e lá como furúnculos da cultura excessiva. São produtos do cansaço e do sadismo de todos os períodos de decadência.'\\n\\nAvalie a fundamentação estética e ideológica que sustentou o ataque de Monteiro Lobato à exposição de Anita Malfatti.",
            "correta": "Lobato fundamentou sua crítica em um apego intransigente ao realismo mimético e ao academicismo anatômico do século XIX, desqualificando a liberdade expressiva de vanguarda ao associá-la patologicamente à loucura, à histeria e à degeneração mental.",
            "distratores": [
                "O crítico atacou a artista por considerar seus quadros excessivamente tradicionais e fiéis às técnicas das iluminuras medievais da Igreja de Roma.",
                "O artigo elogiava a vanguarda expressionista e propunha que a Academia de Letras fechasse todas as suas bibliotecas em prol do futurismo.",
                "Lobato criticava a exposição unicamente pelo fato de Anita Malfatti ter recusado vender suas telas para colecionadores da nobreza paulista.",
                "O escritor condenou a artista porque ela se recusou a pintar retratos dos generais que comandavam as forças armadas na Primeira Guerra Mundial."
            ],
            "resolucao_etapas": [
                "Analisar o argumento de Lobato: a oposição entre uma arte 'normal' (mimese da natureza) e uma arte 'anormal' (fruto de desvio psicológico ou charlatanismo).",
                "Observar a influência do vocabulário médico do século XIX (patologização da estética): o uso de termos como 'furúnculos', 'paranoia' e 'estrabismo' para atacar a inovação formal.",
                "Concluir que esse ataque expressou a resistência conservadora da crítica estabelecida perante o choque das vanguardas, precipitando a união do grupo da Semana de 22."
            ]
        },
        # Q43 -> C
        {
            "hab": "EM13CHS205",
            "enunciado": "A tela 'Abaporu' (1928), de Tarsila do Amaral, consolidou-se como o ícone visual máximo do Modernismo brasileiro. Do ponto de vista da composição semiótica e formal da obra, a relação desproporcional entre os pés agigantados fincados na terra e a cabeça diminuta simboliza:",
            "correta": "a valorização da materialidade física, da ligação telúrica com o solo e da força vital da natureza tropical brasileira, em contraposição crítica ao intelectualismo abstrato e hiper-racionalista da civilização europeia.",
            "distratores": [
                "uma ilustração didática das deformidades corporais causadas pela falta de vacinas contra a febre amarela nas periferias urbanas.",
                "a apologia aos generais militares que marchavam a pé pelas fronteiras territoriais com os países do vale do rio Prata.",
                "a tentativa da pintora de imitar sem alterações as pinturas sacras que decoravam o teto da Capela Sistina no Vaticano.",
                "uma denúncia contábil sobre os altos impostos cobrados pelo governo de São Paulo sobre os sapatos de couro importados da Inglaterra."
            ],
            "resolucao_etapas": [
                "Examinar a morfologia do Abaporu: o pé monumental, o braço pesado pousado no solo, a ausência de traços fisionômicos na cabeça pequena.",
                "Apreender o sentido alegórico: a conexão umbilical do homem com a terra tropical nativa, com o trabalho braçal e o sensorial versus o intelectualismo estéril.",
                "Articular com o Manifesto Antropófago: a afirmação de uma potência telúrica originária capaz de deglutir o colonizador e fundar uma arte visceral."
            ]
        },
        # Q44 -> D
        {
            "hab": "EM13CHS501",
            "enunciado": "A obra 'Macunaíma: O Herói sem Nenhum Caráter' (1928), de Mário de Andrade, é classificada como uma 'rapsódia' nacional. A caracterização do herói como alguém 'sem nenhum caráter' assume na teoria literária e cultural modernista o sentido de:",
            "correta": "uma constatação profunda e psicológica sobre a identidade em construção do brasileiro, que não possui um caráter fixo, imutável ou congelado, mas é marcado pela plasticidade, pela hibridez e pela assimilação polifônica de múltiplas culturas.",
            "distratores": [
                "uma acusação moral e jurídica de que todos os cidadãos nascidos no Brasil são propensos ao crime e devem ser internados em colônias penais.",
                "uma prova de que o autor pretendia incentivar a falta de honestidade nos contratos comerciais entre as indústrias e o governo federal.",
                "uma afirmação de que os heróis literários devem ser homens de fé cega e obediência absoluta aos mandamentos da Igreja Católica Romana.",
                "uma crítica à ausência de oficiais de cavalaria militar na liderança dos movimentos de emancipação política nas capitais litorâneas."
            ],
            "resolucao_etapas": [
                "Desconstruir a interpretação vulgar de 'sem caráter' como sinônimo de velhacaria ou falta de moral.",
                "Compreender a tese cultural de Mário de Andrade: o Brasil é uma nação jovem em formação, cuja identidade não está cristalizada em um molde único definitivo.",
                "Reconhecer em Macunaíma a fusão alegre e trágica de matrizes indígenas, afro-brasileiras e europeias, expressa em uma linguagem que costura falares de todas as regiões."
            ]
        },
        # Q45 -> E
        {
            "hab": "EM13CHS101",
            "enunciado": "A fratura entre o 'Movimento Antropofágico' de Oswald de Andrade e o 'Movimento Verde-Amarelo' (ou Movimento da Anta) liderado por Plínio Salgado e Cassiano Ricardo corporificou um dos confrontos ideológicos mais decisivos do entreguerras no Brasil. Enquanto a Antropofagia pregava a deglutição universalista cosmopolita a favor da emancipação libertária, o Movimento Verde-Amarelo:",
            "correta": "defendia um nacionalismo ufanista, xenófobo e autoritário de matriz fascista, rejeitando qualquer influência estrangeira e culminando na fundação da Ação Integralista Brasileira em 1932.",
            "distratores": [
                "exigia a abolição imediata da propriedade privada das terras agrárias e a formação de um governo operário anarquista.",
                "propunha a dissolução de todos os partidos políticos e a entrega do poder cívico às ordens de freiras beneditinas de São Paulo.",
                "lutava pelo fechamento de todas as faculdades de direito para incentivar a ida dos jovens para os cafezais do Paraná.",
                "defendia que o Brasil deveria ser governado diretamente pelo parlamento britânico para garantir a estabilidade do padrão-ouro."
            ],
            "resolucao_etapas": [
                "Identificar as duas matrizes opostas surgidas da herança de 1922: o modernismo de ruptura libertária versus o modernismo de ordem e culto patriótico.",
                "Analisar o programa do Verde-Amarelo: culto à anta (símbolo tupi de passividade telúrica), rejeição ao cosmopolitismo e ufanismo antimarxista.",
                "Concluir que essa vertente desaguou diretamente no Integralismo de Plínio Salgado (o fascismo brasileiro das camisas-verdes), ilustrando as contradições ideológicas do modernismo."
            ]
        },
        # Q46 -> A
        {
            "hab": "EM13CHS104",
            "enunciado": "Em 'Literatura e Sociedade' (1965), o crítico literário Antonio Candido analisa o Modernismo de 1922 não como um evento isolado e repentino, mas como parte de um longo processo de maturação da consciência nacional. Segundo o autor, a grande conquista do movimento foi:",
            "correta": "a conquista do direito à autocompreensão desprovida de complexo de inferioridade colonial, permitindo que a arte brasileira dialogasse de igual para igual com as vanguardas mundiais a partir de sua matéria-prima local.",
            "distratores": [
                "a destruição definitiva da língua portuguesa em favor da adoção do esperanto nas repartições públicas do Estado.",
                "a censura judicial perpétua a qualquer escritor que ousasse publicar romances que tratassem da vida dos trabalhadores das cidades.",
                "o restabelecimento dos privilégios tributários para a aristocracia cafeeira paulista em troca de verbas para museus.",
                "a substituição das universidades federais por academias militares dedicadas unicamente a estudos balísticos de artilharia."
            ],
            "resolucao_etapas": [
                "Compreender a tese de Antonio Candido sobre a dialética do localismo e do cosmopolitismo na literatura brasileira.",
                "Observar a superação do mimetismo colonizado: antes de 1922, copiar a Europa era visto como sinal de civilidade; com o modernismo, a originalidade local passa a ser valor internacional.",
                "Concluir que a Semana de 22 consolidou a maioridade estética e cultural do país, libertando a criação artística das amarras da subserviência acadêmica."
            ]
        },
        # Q47 -> B
        {
            "hab": "EM13CHS205",
            "enunciado": "A audácia da linguagem musical de Heitor Villa-Lobos na Semana de Arte Moderna de 1922 causou espanto à plateia aristocrática paulistana porque o compositor:",
            "correta": "abandonou a submissão aos modelos operísticos italianos tradicionais, incorporando em suas partituras polifônicas ritmos do candomblé, modinhas populares, choros e cantos indígenas e mestiços.",
            "distratores": [
                "recusou-se a utilizar instrumentos orquestrais e tocou apenas cornetas militares de cavalaria durante todo o espetáculo.",
                "exigiu que o público cantasse em uníssono hinos dedicados aos reis da dinastia dos Habsburgos da Áustria imperial.",
                "apresentou gravações em discos de vinil mecânico importadas de estúdios da marinha naval norte-americana.",
                "proibiu a presença de músicos brasileiros em sua orquestra, contratando apenas cantores alemães da ópera de Munique."
            ],
            "resolucao_etapas": [
                "Analisar o projeto musical nacionalista de Villa-Lobos: inventariar e transfigurar a riqueza rítmica e sonora das tradições populares do Brasil.",
                "Observar o impacto da ruptura: introdução de percussões afro-brasileiras, harmonias ousadas e atonalismo moderado em um espaço sacro da música erudita burguesa.",
                "Concluir que Villa-Lobos operou no campo musical a mesma revolução antropofágica realizada por Mário e Oswald nas letras e pelas artes visuais."
            ]
        },
        # Q48 -> C
        {
            "hab": "EM13CHS501",
            "enunciado": "No poema 'Os Sapos' (1918), recitado por Ronald de Carvalho em meio a vaias ensurdecedoras na segunda noite da Semana de 1922, Manuel Bandeira constrói uma sátira mordaz:\\n\\n'Enfunando os papos, / Saem da penumbra, / Aos pulos, os sapos. / A luz os deslumbra. / [...] Brada em um assomo / O sapo-tanoeiro: / — A meu cancioneiro / É bem martelado. / Vede como primo / Em comer os hiatos! / Que arte! E nunca rimo / Os termos cognatos.'\\n\\nO alvo estético imediato dessa caricatura zombeteira eram:",
            "correta": "os poetas parnasianos e sua obsessão pedante pela métrica rigorosa, rimas ricas e preciosismo formal desprovido de vida, emoção real e autenticidade.",
            "distratores": [
                "os operários industriais que organizavam greves nos bairros centrais da capital do estado de São Paulo.",
                "os pintores expressionistas que utilizavam cores berrantes para expressar a angústia da vida humana moderna.",
                "os fazendeiros de café que financiavam a construção de teatros de ópera nas cidades do interior paulista.",
                "os navegadores que realizavam expedições científicas para estudar os corais do arquipélago de Fernando de Noronha."
            ],
            "resolucao_etapas": [
                "Identificar o sapo-tanoeiro como símbolo do poeta parnasiano enfatuado, que se orgulha de regras mecânicas ('comer os hiatos', 'rimas não cognatas').",
                "Compreender a crítica de Manuel Bandeira: a redução da poesia a uma ginástica verbal de artífice frio e pedante, sem alma e sem contato com o mundo real.",
                "Reconhecer o escândalo da apresentação: atingiu o coração do gosto estético das elites letradas da época, que cultuavam Olavo Bilac como deus supremo."
            ]
        },
        # Q49 -> D
        {
            "hab": "EM13CHS101",
            "enunciado": "A escultura 'Monumento às Bandeiras', cujas primeiras maquetes em gesso foram apresentadas por Victor Brecheret em 1920 e que o artista defendeu durante a Semana de 22, rompeu com a estatuária acadêmica da Primeira República porque:",
            "correta": "rejeitou os detalhes realistas e os ornamentos anedóticos da escultura romântica, optando por blocos maciços de volumetria arcaica e linhas de força dinâmicas que expressam o esforço coletivo e a marcha épica dos corpos.",
            "distratores": [
                "foi esculpida inteiramente em madeira de jacarandá e decorada com folhas de ouro maciço doadas por ordens religiosas franciscanas.",
                "representava os bandeirantes vestidos com fraques e cartolas pretas passeando nos jardins botânicos da cidade de Londres.",
                "tinha como objetivo central celebrar a derrota militar das tropas republicanas paulistas na Revolução de 1930.",
                "era uma cópia em miniatura da Estátua da Liberdade de Nova York destinada a ser colocada dentro de uma igreja paroquial."
            ],
            "resolucao_etapas": [
                "Analisar a inovação plástica de Brecheret: a transição do realismo descritivo acadêmico para o geometrismo monumental moderno influenciado por Rodin e Bourdelle.",
                "Observar a representação da marcha: os bandeirantes, indígenas e mamelucos empurrando a canoa formam um bloco coeso de pedra, sugerindo esforço telúrico e força bruta.",
                "Concluir que a escultura revolucionou a intervenção artística no espaço público, tornando-se marco indelével da paisagem urbana de São Paulo."
            ]
        },
        # Q50 -> E
        {
            "hab": "EM13CHS104",
            "enunciado": "A respeito do romance 'Parque Industrial' (1933), escrito por Patrícia Galvão (Pagu) sob o pseudônimo de Mara Lobo, a crítica literária contemporânea assinala o caráter pioneiro da obra pelo fato de:",
            "correta": "ser o primeiro romance proletário brasileiro a articular a denúncia da exploração fabril com a opressão de gênero e raça vivida pelas mulheres trabalhadoras e costureiras no bairro do Brás em São Paulo.",
            "distratores": [
                "narrar a vida pacífica e ociosa das herdeiras de barões de café em estâncias termais do interior de Minas Gerais.",
                "defender que as fábricas deveriam ser destruídas e substituídas por oficinas familiares de tecelagem manual de lã de carneiro.",
                "propor a entrega do porto de Santos para companhias marítimas britânicas para evitar manifestações de operários.",
                "ser uma obra puramente teórica e matemática sem personagens, focada no cálculo de rendimento de teares mecânicos."
            ],
            "resolucao_etapas": [
                "Identificar o pioneirismo temático e formal de Pagu: a vanguarda posta a serviço da luta de classes e do feminismo operário.",
                "Observar a denúncia crua: a jornada dupla das trabalhadoras do Brás, a violência sexual dos patrões, os abortos clandestinos e a repressão policial getulista.",
                "Concluir que o romance une a experimentação da montagem rápida cinematográfica modernista ao engajamento comunista radical do início dos anos 30."
            ]
        },
        # Q51 -> A
        {
            "hab": "EM13CHS205",
            "enunciado": "No manifesto da 'Poesia Pau-Brasil' (1924), Oswald de Andrade formula o célebre aforismo: 'A poesia existe nos fatos. Os casebres de açafrão e de ocre nos verdes da Favela, sob o azul cabralino, são fatos estéticos'. Esse trecho expressa uma virada estética fundamental na literatura brasileira, que consiste em:",
            "correta": "elevar o cotidiano marginalizado, a paisagem das favelas populares e a espontaneidade da vida real à condição de matéria estética nobre, superando a reverência provinciana à pompa acadêmica europeia.",
            "distratores": [
                "exigir a destruição de todas as moradias populares nos morros cariocas para construir quartéis para a infantaria do Exército.",
                "determinar que a poesia só pode ser escrita se utilizar tintas importadas da Alemanha e papel fabricado com linho puro.",
                "proibir que artistas plásticos retratem pessoas negras ou operários em telas expostas nas galerias do centro de São Paulo.",
                "afirmar que apenas os fatos históricos comprovados por certidões de nascimento lavradas em cartórios possuem valor poético."
            ],
            "resolucao_etapas": [
                "Compreender a ruptura oswaldiana com o conceito elitista e beletrista de poesia: a poesia não é ornamento vocabular para poucos iniciados.",
                "Analisar o olhar descolonizado: a favela carioca, suas cores tropicais e sua gente tornam-se beleza poética legítima pronta para desafiar a erudição burguesa.",
                "Concluir que essa formulação abriu caminho para a redescoberta do Brasil popular e para a estética que desaguaria na Tropicália e na canção popular contemporânea."
            ]
        },
        # Q52 -> B
        {
            "hab": "EM13CHS501",
            "enunciado": "A respeito do Dadaísmo e da invenção do 'ready-made' por Marcel Duchamp, a famosa obra 'A Fonte' (1917) — um urinol de porcelana industrial invertido e assinado como 'R. Mutt' — foi rejeitada pela comissão do Salão de Artistas Independentes de Nova York. O argumento central de Duchamp e dos dadaístas em defesa da obra foi de que:",
            "correta": "se o senhor Mutt fabricou ou não a peça com suas próprias mãos não tem a menor importância; ele a ESCOLHEU, retirando-a de seu contexto usual e criando um novo pensamento sobre aquele objeto.",
            "distratores": [
                "a porcelana utilizada no urinol havia sido retirada das ruínas do Palácio de Versalhes após o término da guerra.",
                "o objeto foi esculpido manualmente por monges budistas que viviam isolados nos picos das montanhas do Tibete.",
                "a obra deveria ser utilizada pelos visitantes da galeria durante a noite para aliviar suas necessidades fisiológicas.",
                "o mictório continha inscrições secretas em grego antigo que profetizavam a queda das bolsas de mercadorias americanas."
            ],
            "resolucao_etapas": [
                "Apreender o editorial de defesa de Duchamp na revista The Blind Man: o deslocamento do fazer artesanal para o conceito e a intenção.",
                "Compreender o golpe contra o mercado de arte: desmistificar a aura de fetiche da 'obra de gênio intocável' ao introduzir uma mercadoria de consumo descartável no santuário do museu.",
                "Concluir que essa ruptura inaugurou a Arte Conceitual, influenciando decisivamente as vanguardas mundiais e o modernismo irreverente brasileiro."
            ]
        },
        # Q53 -> C
        {
            "hab": "EM13CHS101",
            "enunciado": "O escritor Graça Aranha, ao romper formalmente com a Academia Brasileira de Letras em 1924 com o discurso demolidor 'O Espírito Moderno', declarou: 'A Academia Brasileira de Letras morreu para a inteligência nacional. Não há nela criação, não há nela audácia; há apenas a repetição estéril de fórmulas consagradas pelo medo'. Esse gesto representou:",
            "correta": "a fratura irreconciliável entre a geração modernista e o passadismo institucional, consumando a autonomia dos intelectuais de vanguarda perante o conservadorismo da cultura oficial.",
            "distratores": [
                "um pedido formal para que o governo brasileiro fechasse todas as escolas primárias e secundárias do país.",
                "uma manobra secreta de Graça Aranha para assumir a presidência perpétua da congregação dos bispos católicos de Roma.",
                "a vitória definitiva dos poetas parnasianos que conseguiram proibir a circulação de livros modernistas nas livrarias.",
                "a decisão pacífica de transferir a sede da Academia de Letras do Rio de Janeiro para um mosteiro em Coimbra."
            ],
            "resolucao_etapas": [
                "Contextualizar a crise interna da Academia Brasileira de Letras após o abalo sísmico da Semana de 22.",
                "Analisar o rompimento de Graça Aranha: um dos fundadores da Casa de Machado de Assis abandonando a instituição em nome do 'espírito moderno'.",
                "Concluir que esse ato simbolizou a vitória histórica do modernismo, que recusava dobrar-se à liturgia parnasiana e reivindicava a vanguarda estética."
            ]
        },
        # Q54 -> D
        {
            "hab": "EM13CHS104",
            "enunciado": "A obra 'O Quinze' (1930), romance de estreia da escritora cearense Rachel de Queiroz escrito quando ela tinha apenas vinte anos, alcançou consagração instantânea na literatura nacional ao narrar:",
            "correta": "a terrível seca de 1915 no sertão cearense, expondo com despojamento dramático a marcha trágica dos retirantes famintos e as contradições entre a modernização urbana e o arcaísmo latifundiário.",
            "distratores": [
                "a história romântica entre um oficial da marinha portuguesa e uma fidalga francesa nos salões de Versalhes.",
                "a construção de represas hidrelétricas monumentais que resolveram definitivamente a escassez de água no Nordeste.",
                "uma sátira farsesca comédia sobre poetas futuristas que viajavam em naves espaciais para a constelação de Órion.",
                "a defesa da monarquia constitucional absolutista como a única forma de garantir boas colheitas de trigo no sertão."
            ],
            "resolucao_etapas": [
                "Situar a publicação de O Quinze no marco inaugural da Geração de 30 do Modernismo brasileiro.",
                "Observar a força narrativa de Rachel de Queiroz: a dor do campo de concentração do Alagadiço em Fortaleza, a perda dos animais e a desagregação familiar na seca.",
                "Reconhecer o pioneirismo feminino e a contundência do realismo social nordestino que influenciou toda a ficção brasileira posterior."
            ]
        },
        # Q55 -> E
        {
            "hab": "EM13CHS205",
            "enunciado": "Em 'A Vanguarda Antropofágica' (1985), a pesquisadora Maria Eugenia Boaventura destaca que o modernismo de Oswald de Andrade não foi um nacionalismo romântico e fechado, mas uma 'utopia crítica'. Essa dimensão utópica manifestava-se na aposta de que o Brasil:",
            "correta": "por sua condição mestiça e não corrompida pelo racionalismo burguês opressor, poderia oferecer ao mundo uma civilização alternativa baseada na alegria, na liberdade dos instintos e na comunhão sem tabus patriarcais.",
            "distratores": [
                "deveria submeter-se militarmente ao império do Japão para acelerar a construção de fábricas de motores elétricos.",
                "precisava expulsar todas as comunidades camponesas para transformar as florestas em pastagens de ovelhas inglesas.",
                "deveria restaurar o tribunal inquisitorial de Roma para queimar em fogueiras os autores que não rimassem seus versos.",
                "tinha como missão exclusiva exportar café em grão cru e comprar todos os artigos manufaturados da corte de Lisboa."
            ],
            "resolucao_etapas": [
                "Compreender a tese filosófica da antropofagia como utopia matriarcal libertária (a volta ao estado de inocência pré-vestibular e pré-colonial).",
                "Observar o aforismo oswaldiano: 'Antes dos portugueses descobrirem o Brasil, o Brasil tinha descoberto a felicidade'.",
                "Concluir que Oswald via na síntese tropical brasileira um antídoto revolucionário contra as neuroses capitalistas, patriarcais e messiânicas do Ocidente."
            ]
        },
        # Q56 -> A
        {
            "hab": "EM13CHS501",
            "enunciado": "O artista plástico Vicente do Rego Monteiro, que participou da Semana de Arte Moderna de 1922 com oito telas inovadoras, notabilizou-se por desenvolver uma estética originalíssima caracterizada por:",
            "correta": "uma fusão entre as técnicas cubistas europeias e as formas estilizadas da cerâmica marajoara indígena amazônica, criando figuras escultóricas de relevo quase tátil e tons terrosos.",
            "distratores": [
                "uma reprodução fotográfica de paisagens geladas dos fiordes da Escandinávia durante as noites de tempestade de neve.",
                "o abandono de qualquer representação de figuras humanas para pintar unicamente engrenagens mecânicas de relógios suíços.",
                "a colagem de pedaços de jornais alemães sobre tecidos de seda para homenagear os generais da Primeira Guerra Mundial.",
                "a pintura rápida de afrescos sacros no teto de basílicas católicas seguindo a técnica clássica de Michelangelo."
            ],
            "resolucao_etapas": [
                "Identificar a singularidade da obra de Rego Monteiro: pernambucano formado em Paris que mergulhou nas raízes amazônicas.",
                "Observar a influência da cerâmica Marajoara: os corpos arredondados, a paleta em ocres e cinzas e a textura que parece esculpida em barro cozido.",
                "Concluir que o artista operou uma das mais sofisticadas sínteses antropofágicas da arte moderna, aliando a geometria do pós-cubismo parisiense à ancestralidade nativa."
            ]
        },
        # Q57 -> B
        {
            "hab": "EM13CHS101",
            "enunciado": "A pintura 'O Homem Amarelo' (1915-1916), de Anita Malfatti, causou indignação aos críticos acadêmicos da época porque a artista:",
            "correta": "utilizou a cor amarela não de forma realista ou orientalizante, mas como uma escolha expressionista subjetiva para traduzir a solidão, o cansaço e a perturbação emocional do operário imigrante retratado.",
            "distratores": [
                "escreveu no fundo da tela xingamentos em língua inglesa contra o presidente da província do estado de São Paulo.",
                "recusou-se a pintar os olhos do modelo, colocando no lugar duas moedas de ouro maciço roubadas de um museu.",
                "representou um fidalgo da família imperial brasileira em trajes íntimos passeando no porto da cidade de Santos.",
                "desenhou a modelo flutuando sobre uma nave espacial iluminada por refletores elétricos no céu da Mooca."
            ],
            "resolucao_etapas": [
                "Analisar a poética expressionista de Anita: a autonomia da cor em relação à aparência fotográfica do mundo visível.",
                "Compreender a escolha do amarelo: uma cor febril que transmite o desgaste psíquico do imigrante pobre que serviu de modelo em Nova York.",
                "Contrastar com o academicismo: para a crítica conservadora de 1917, pintar um rosto de amarelo era sinal de incapacidade técnica ou loucura."
            ]
        },
        # Q58 -> C
        {
            "hab": "EM13CHS104",
            "enunciado": "A respeito do poema 'Evocação do Recife' (1925), de Manuel Bandeira, a crítica literária assinala que a reconstrução memorialística da infância do poeta opera uma superação do parnasianismo ao:",
            "correta": "mesclar o verso livre e a prosa poética com cantigas de roda, pregões populares de rua, gírias e referências às tradições do candomblé e do folclore nordestino, capturando a alma autêntica da cidade.",
            "distratores": [
                "utilizar exclusivamente o latim eclesiástico para provar que a cidade do Recife foi fundada por bispos da corte de Roma.",
                "exigir que todos os moradores da cidade abandonassem o consumo de peixes para alimentarem-se apenas de pão francês.",
                "fazer uma ode aos barões de café paulistas que compravam canaviais no estado de Pernambuco durante as crises financeiras.",
                "propor a destruição das pontes sobre os rios Capibaribe e Beberibe para impedir a circulação de carruagens populares."
            ],
            "resolucao_etapas": [
                "Examinar a revolução formal bandeiriana: o abandono definitivo da metrificação rígida em favor do ritmo orgânico da memória e da fala brasileira.",
                "Observar a matéria poética: o Recife real dos pregões ('Olha o peixe!'), das brincadeiras de menino e dos rios caudalosos, em oposição ao Recife oficial beletrista.",
                "Concluir que o poema consolida a conquista modernista: a poesia lírica maior nasce da simplicidade despojada do cotidiano e do afeto genuíno."
            ]
        },
        # Q59 -> D
        {
            "hab": "EM13CHS205",
            "enunciado": "No manifesto surrealista, André Breton define o Surrealismo como 'substância pura da liberdade mental'. Essa busca pela libertação total da imaginação artística expressou-se na técnica da 'escrita automática', cujo procedimento consistia em:",
            "correta": "redigir textos a uma velocidade tão rápida que a consciência crítica e a moral social não tivessem tempo de intervir, permitindo que o inconsciente fluísse sem filtros na página.",
            "distratores": [
                "conectar os dedos do escritor a fios elétricos acoplados a caldeiras de locomotivas em movimento contínuo.",
                "copiar de trás para frente todas as palavras de um dicionário oficial da língua francesa em menos de duas horas.",
                "usar uma máquina tipográfica industrial que imprimia palavras sorteadas por sorteios de loteria pública municipal.",
                "obrigar o poeta a escrever apenas enquanto recitava sermões religiosos em latim perante juízes togados da capital."
            ],
            "resolucao_etapas": [
                "Compreender a técnica da escrita automática concebida por Breton e Soupault em Os Campos Magnéticos (1919).",
                "Identificar o fundamento psicanalítico: romper a barreira do superego e da censura racional burguesa para acessar a linguagem primária do id.",
                "Concluir que essa busca pelo insólito e pelo maravilhoso revolucionou a metáfora literária moderna, fecundando a prosa e a poesia contemporâneas."
            ]
        },
        # Q60 -> E
        {
            "hab": "EM13CHS501",
            "enunciado": "Ao analisar em perspectiva histórica o legado da Semana de Arte Moderna de 1922 no Centenário do evento comemorado em 2022, historiadores e críticos contemporâneos assinalam uma revisão crítica necessária: embora a Semana tenha sido um marco decisivo de audácia e renovação cultural, ela precisa ser compreendida hoje:",
            "correta": "como um movimento paulistocêntrico e financiado pela elite cafeeira, cuja mitificação como marco inaugural absoluto da modernidade brasileira obscureceu a importância de modernismos múltiplos e anteriores que já floresciam no Recife, em Salvador, em Belo Horizonte e no Rio de Janeiro.",
            "distratores": [
                "como um evento sem nenhuma relevância artística que deveria ser apagado dos livros didáticos e dos programas de ensino escolar.",
                "como uma revolução comunista armada que tentou instituir a ditadura do proletariado em todas as capitais do país.",
                "como uma tentativa fracassada de restaurar a monarquia dos Bragança financiada por capitais de companhias de caravelas inglesas.",
                "como um festival folclórico menor organizado exclusivamente por padres franciscanos para arrecadar donativos para o interior."
            ],
            "resolucao_etapas": [
                "Apreender o debate historiográfico do Centenário de 1922: a desconstrução da 'mitologia paulista' que alçou a Semana ao monopólio exclusivo da modernidade nacional.",
                "Reconhecer a pluralidade dos modernismos brasileiros: as manifestações pioneiras no Rio (Lima Barreto, João do Rio), no Recife e no Norte/Nordeste que antecederam ou operaram com matrizes próprias.",
                "Concluir que essa revisão crítica não diminui a coragem estética do grupo de 1922, mas enriquece nossa compreensão sobre a diversidade federativa e a polifonia da cultura brasileira."
            ]
        }
    ]
    
    all_raw = raw_basico + raw_inter + raw_dificil
    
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
objeto_de_conhecimento: "As Rupturas Estéticas e Culturais no Século XX: O Choque da Modernidade e as Vanguardas Artísticas Europeias (Cubismo, Futurismo, Expressionismo, Dadaísmo e Surrealismo); A Semana de Arte Moderna de Fevereiro de 1922 no Teatro Municipal de São Paulo: Mário de Andrade, Oswald de Andrade, Anita Malfatti, Victor Brecheret e Heitor Villa-Lobos; O Manifesto Antropófago e o Movimento Pau-Brasil (A Ideia de Devorar a Cultura Estrangeira e Reelaborá-la sob a Ótica Autêntica Brasileira); A Releitura Crítica da Identidade Nacional, das Tradições Populares e das Contradições do Brasil."
ebook_fonte: "em-his-c49-vanguardas-europeias-modernismo-brasil-semana-1922.md"
habilidades: "EM13CHS101, EM13CHS104, EM13CHS205, EM13CHS501"
total_exercicios: 60
distribuicao:
  basico: 20
  intermediario: 20
  dificil: 20
---

# As Rupturas Estéticas e Culturais no Século XX: O Choque da Modernidade e as Vanguardas Artísticas Europeias (Cubismo, Futurismo, Expressionismo, Dadaísmo e Surrealismo); A Semana de Arte Moderna de Fevereiro de 1922 no Teatro Municipal de São Paulo: Mário de Andrade, Oswald de Andrade, Anita Malfatti, Victor Brecheret e Heitor Villa-Lobos; O Manifesto Antropófago e o Movimento Pau-Brasil (A Ideia de Devorar a Cultura Estrangeira e Reelaborá-la sob a Ótica Autêntica Brasileira); A Releitura Crítica da Identidade Nacional, das Tradições Populares e das Contradições do Brasil.

"""
    lines.append(header)
    lines.append("## Nível Básico (Questões 1-20)\n")
    for q in processed_questions:
        if q["num"] == 21:
            lines.append("## Nível Intermediário (Questões 21-40)\n")
        elif q["num"] == 41:
            lines.append("## Nível Difícil (Questões 41-60)\n")
            
        lines.append(f"<!-- id: q{q['num']:02d} | tipo: multipla-escolha | habilidade: {q['hab']} | dificuldade: {q['nivel']} | objeto: as-rupturas-esteticas-e-culturais -->")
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

- AMARAL, Aracy. *Artes Plásticas na Semana de 22*. São Paulo: Editora 34, 1998.
- ANDRADE, Mário de. *Macunaíma: O Herói sem Nenhum Caráter*. Edição Crítica. Rio de Janeiro: Agir, 2008.
- ANDRADE, Oswald de. *Manifesto da Poesia Pau-Brasil e Manifesto Antropófago*. In: *A Utopia Antropofágica*. São Paulo: Globo, 1990.
- BOAVENTURA, Maria Eugenia. *A Vanguarda Antropofágica*. São Paulo: Ática, 1985.
- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular: Educação é a Base*. Brasília: MEC/SEB, 2018.
- BRITO, Mário da Silva. *História do Modernismo Brasileiro: I - Antecedentes da Semana de Arte Moderna*. Rio de Janeiro: Civilização Brasileira, 1971.
- CANDIDO, Antonio. *Literatura e Sociedade*. 9. ed. Rio de Janeiro: Ouro sobre Azul, 2006.
- CHIPP, Herschel Browning. *Teorias da Arte Moderna*. São Paulo: Martins Fontes, 1996.
- SCHWARTZ, Jorge. *Vanguardas Latino-Americanas: Polêmicas, Manifestos e Textos Críticos*. São Paulo: Iluminuras; Fapesp, 1995.
"""
    lines.append(referencias)
    
    conteudo = "\n".join(lines)
    with open("temp_draft_c49.md", "w", encoding="utf-8") as f_out:
        f_out.write(conteudo)
    print("temp_draft_c49.md gerado com sucesso!")

    gabs = [q["gabarito"] for q in processed_questions]
    print("Contagem de gabaritos:", Counter(gabs))

if __name__ == "__main__":
    generate_c49()

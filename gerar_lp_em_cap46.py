# -*- coding: utf-8 -*-
"""
Script Gerador da Lista de Exercícios - Língua Portuguesa - Ensino Médio
Capítulo 46: O Realismo no Brasil e a Obra Monumental de Machado de Assis: A Fase Madura e a Ironia Cética
Objeto de Conhecimento: O Realismo no Brasil e a Obra Monumental de Machado de Assis: A Fase Madura e a Ironia Cética
E-book Fonte: em-lp-c46-obj1-realismo-machado-assis-segunda-fase.md
Total: 60 questões atômicas (20 Básicas, 20 Intermediárias, 20 Difíceis com Etapas 1 e 2)
Padrão-Ouro Educamob: Gabarito 12 A, 12 B, 12 C, 12 D, 12 E | Zero Blacklist | Zero R$ | Exit Code 0
"""

import subprocess
import re
from collections import Counter

QUESTOES_RAW = [
    # =========================================================================
    # NÍVEL BÁSICO (Questões 1 a 20)
    # Foco: Identificação conceitual direta, 1 passo cognitivo.
    # =========================================================================
    {
        "id": "q01",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "O marco cronológico que inaugura oficialmente o Realismo na literatura brasileira no ano de 1881 é a publicação do romance:",
        "alternativas": {
            "a": "'Memórias Póstumas de Brás Cubas', de Machado de Assis.",
            "b": "'O Guarani', de José de Alencar.",
            "c": "'Os Lusíadas', de Luís de Camões.",
            "d": "'Suspiros Poéticos e Saudades', de Gonçalves de Magalhães.",
            "e": "'Macunaíma', de Mário de Andrade."
        },
        "gabarito": "a",
        "resolucao": "Em 1881, com a publicação em livro de 'Memórias Póstumas de Brás Cubas' (ao lado de 'O Mulato' de Aluísio Azevedo), tem início oficial o Realismo no Brasil."
    },
    {
        "id": "q02",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "Sobre a trajetória biográfica de Machado de Assis (1839–1908), assinale a alternativa historicamente correta:",
        "alternativas": {
            "a": "Homem negro, neto de libertos, nascido pobre no morro do Livramento, que se tornou o fundador e primeiro presidente da Academia Brasileira de Letras.",
            "b": "Fidalgo herdeiro de vastos engenhos de cana-de-açúcar na Bahia que financiou expedições militares contra quilombos.",
            "c": "Padre jesuíta que dedicou sua vida exclusivamente à catequese de indígenas na Amazônia ocidental.",
            "d": "Comandante da marinha britânica que imigrou para o Rio de Janeiro para chefiar as alfândegas reais.",
            "e": "Poeta parnasiano que viveu recluso em Paris e nunca publicou obras em língua portuguesa."
        },
        "gabarito": "a",
        "resolucao": "Machado de Assis nasceu pobre, no morro do Livramento, era neto de negros escravizados libertos, superou barreiras do racismo institucional e fundou a Academia Brasileira de Letras em 1897."
    },
    {
        "id": "q03",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "A diferença temática fundamental entre a estética do Romantismo e o Realismo maduro de Machado de Assis reside em:",
        "alternativas": {
            "a": "A substituição da idealização amorosa e moral pela análise desiludida e crítica das vaidades e interesses da sociedade.",
            "b": "O abandono completo da prosa de ficção em favor de cantigas medievais de amigo em redondilha maior.",
            "c": "A defesa apaixonada da monarquia absoluta como regime político perfeito e imutável.",
            "d": "A recusa em abordar temas do cotidiano da cidade do Rio de Janeiro para focar aventuras na China.",
            "e": "O elogio ufanista e ingênuo da nobreza de sentimentos dos proprietários rurais do Segundo Reinado."
        },
        "gabarito": "a",
        "resolucao": "O Realismo rompe com a pureza sentimental e com o final feliz romântico, desnudando a hipocrisia das convenções sociais, a busca do dinheiro e as motivações ocultas do comportamento humano."
    },
    {
        "id": "q04",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "A divisão canônica da produção romanesca de Machado de Assis pela historiografia literária compreende:",
        "alternativas": {
            "a": "Primeira fase (romântica ou de formação) e Segunda fase (realista ou madura).",
            "b": "Fase medieval trovadoresca e Fase barroca contrarreformista.",
            "c": "Período simbolista musical e Período modernista antropofágico.",
            "d": "Fase do romance de cavalaria e Fase da tragédia renascentista.",
            "e": "Fase naturalista pura e Fase do romance regionalista dos pampas."
        },
        "gabarito": "a",
        "resolucao": "A crítica divide a obra romanesca de Machado em duas fases: a primeira (anos 1870, com traços românticos e contenção clássica) e a segunda (iniciada em 1881 com Brás Cubas, marcada pela maturidade realista)."
    },
    {
        "id": "q05",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "Pertencem exclusivamente à primeira fase (fase de formação) da carreira de romancista de Machado de Assis as obras:",
        "alternativas": {
            "a": "'Ressurreição', 'A Mão e a Luva', 'Helena' e 'Iaiá Garcia'.",
            "b": "'Memórias Póstumas de Brás Cubas', 'Quincas Borba' e 'Dom Casmurro'.",
            "c": "'Esaú e Jacó', 'Memorial de Aires' e 'O Cortiço'.",
            "d": "'O Ateneu', 'O Mulato' e 'Casa de Pensão'.",
            "e": "'Iracema', 'Senhora' e 'O Sertanejo'."
        },
        "gabarito": "a",
        "resolucao": "Os quatro romances da primeira fase machadiana são 'Ressurreição' (1872), 'A Mão e a Luva' (1874), 'Helena' (1876) e 'Iaiá Garcia' (1878)."
    },
    {
        "id": "q06",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "A célebre tríade de romances que consagra o ápice da fase madura e realista de Machado de Assis é formada por:",
        "alternativas": {
            "a": "'Memórias Póstumas de Brás Cubas', 'Quincas Borba' e 'Dom Casmurro'.",
            "b": "'O Guarani', 'Iracema' e 'Ubirajara'.",
            "c": "'O Mulato', 'O Cortiço' e 'O Homem'.",
            "d": "'Lucíola', 'Diva' e 'Senhora'.",
            "e": "'Inocência', 'A Retirada da Laguna' e 'O Tronco do Ipê'."
        },
        "gabarito": "a",
        "resolucao": "A tríade máxima do realismo maduro machadiano é constituída por 'Memórias Póstumas de Brás Cubas' (1881), 'Quincas Borba' (1891) e 'Dom Casmurro' (1899)."
    },
    {
        "id": "q07",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "Em 'Memórias Póstumas de Brás Cubas', o protagonista se define de forma original em relação à sua condição de narrador como:",
        "alternativas": {
            "a": "Um defunto autor, pois escreve suas memórias após a sua própria morte física.",
            "b": "Um profeta bíblico que recebeu tábuas de mandamentos sagrados do além.",
            "c": "Um diplomata aposentado que dita suas confidências a um secretário suíço.",
            "d": "Um soldado heroico que relata combates nas trincheiras da Batalha do Riachuelo.",
            "e": "Um imperador romano reencarnado em uma fazenda de café no interior fluminense."
        },
        "gabarito": "a",
        "resolucao": "Brás Cubas esclarece logo no prólogo que não é um autor defunto (alguém que escreveu e faleceu depois), mas um 'defunto autor', que escreve diretamente da sepultura."
    },
    {
        "id": "q08",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "O projeto mirabolante e pretensioso com o qual Brás Cubas sonhava alcançar glória mundial e enriquecimento chamava-se:",
        "alternativas": {
            "a": "O Emplasto Brás Cubas.",
            "b": "O Elixir da Longa Vida.",
            "c": "A Pomada do Humanitismo.",
            "d": "O Bálsamo Imperial da Corte.",
            "e": "A Tintura Milagrosa de Quincas Borba."
        },
        "gabarito": "a",
        "resolucao": "Brás Cubas concebeu o 'Emplasto Brás Cubas', medicamento mirabolante destinado a aliviar a melancolia da humanidade, projeto que o levou à pneumonia e à morte."
    },
    {
        "id": "q09",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "O célebre saldo final com que Brás Cubas encerra sua existência no capítulo 'Das Negativas' expressa-se na frase:",
        "alternativas": {
            "a": "'Não tive filhos, não transmiti a nenhuma criatura o legado da nossa miséria.'",
            "b": "'Amei com toda a força do meu peito e nada me restou além de lágrimas sagradas.'",
            "c": "'Deixo este mundo com a convicção serena de ter cumprido todos os deveres cívicos.'",
            "d": "'Glória aos vencedores das batalhas e repouso eterno aos bravos soldados da pátria.'",
            "e": "'Multiplicai os rebanhos e enriquecereis as terras de vossos antepassados nobres.'"
        },
        "gabarito": "a",
        "resolucao": "No encerramento de sua autobiografia póstuma, Brás Cubas celebra cinicamente não ter tido filhos, evitando perpetuar a miséria da condição humana."
    },
    {
        "id": "q10",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "A doutrina filosófica fictícia criada pelo personagem Quincas Borba e central no romance homônimo de 1891 denomina-se:",
        "alternativas": {
            "a": "Humanitismo.",
            "b": "Positivismo Ortodoxo.",
            "c": "Existencialismo Cristão.",
            "d": "Panteísmo Espinosano.",
            "e": "Determinismo Mecânico."
        },
        "gabarito": "a",
        "resolucao": "O Humanitismo é a teoria filosófica inventada pelo filósofo Quincas Borba, centrada no princípio cósmico da substância primordial Humanitas."
    },
    {
        "id": "q11",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "A frase célebre que sintetiza a lógica cruel da parábola das duas tribos famintas no Humanitismo de Quincas Borba é:",
        "alternativas": {
            "a": "'Ao vencedor, as batatas!'",
            "b": "'A todos os homens, a paz universal!'",
            "c": "'Abaixo a ciência e viva a intuição!'",
            "d": "'Aos fracos e humildes, a coroa celeste!'",
            "e": "'Paz na terra aos homens de boa vontade!'"
        },
        "gabarito": "a",
        "resolucao": "Na parábola do campo de batatas insuficiente para duas tribos famintas, a destruição de uma tribo pela outra garante a sobrevivência da espécie, resumida no lema 'Ao vencedor, as batatas!'."
    },
    {
        "id": "q12",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "Em 'Quincas Borba', o professor ingênuo de Barbacena que herda a fortuna e o cachorro do filósofo e acaba na ruína é:",
        "alternativas": {
            "a": "Pedro Rubião de Alvarenga.",
            "b": "Bento Santiago.",
            "c": "Ezequiel de Escobar.",
            "d": "Simão Bacamarte.",
            "e": "Cristiano Palha."
        },
        "gabarito": "a",
        "resolucao": "Rubião é o provinciano ingênuo que herda os bens de Quincas Borba, muda-se para a corte do Rio de Janeiro e é explorado por parasitas até perder a razão e a vida."
    },
    {
        "id": "q13",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "Em 'Dom Casmurro' (1899), a narrativa é conduzida em primeira pessoa pelo personagem envelhecido e amargurado chamado:",
        "alternativas": {
            "a": "Bento Santiago (Bentinho).",
            "b": "Brás Cubas.",
            "c": "Joaquim Maria.",
            "d": "José Dias.",
            "e": "Padre Cabral."
        },
        "gabarito": "a",
        "resolucao": "Bento Santiago, apelidado de Dom Casmurro pelos conhecidos devido ao seu temperamento calado e solitário, narra retrospectivamente a história de sua vida."
    },
    {
        "id": "q14",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "A célebre caracterização metafórica feita pelo agregado José Dias a respeito dos olhos de Capitu em 'Dom Casmurro' define-os como:",
        "alternativas": {
            "a": "'Olhos de cigana oblíqua e dissimulada' e 'olhos de ressaca'.",
            "b": "'Olhos de gazela assustada e tímida'.",
            "c": "'Olhos de falcão vigilante e altivo'.",
            "d": "'Olhos de esmeralda fria e impassível'.",
            "e": "'Olhos de pomba pura e celestial'."
        },
        "gabarito": "a",
        "resolucao": "José Dias adverte Bentinho definindo o olhar de Capitu como oblíquo e dissimulado; mais adiante, o próprio Bentinho consagra a célebre metáfora de 'olhos de ressaca'."
    },
    {
        "id": "q15",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "O amigo íntimo de juventude de Bentinho, com quem este passa a suspeitar obsessivamente de adultério por parte de Capitu, é:",
        "alternativas": {
            "a": "Ezequiel de Escobar.",
            "b": "Lobo Neves.",
            "c": "Cristiano Palha.",
            "d": "Carlos Maria.",
            "e": "Frei Ildefonso."
        },
        "gabarito": "a",
        "resolucao": "Escobar é o amigo que Bentinho conheceu no seminário e que mais tarde se casa com Sancha; Bentinho passa a crer que seu filho Ezequiel seja filho de Escobar."
    },
    {
        "id": "q16",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "O obstáculo inicial que ameaçava o romance de infância entre Bentinho e Capitu decorria de:",
        "alternativas": {
            "a": "Uma promessa religiosa feita por Dona Glória destinando Bentinho ao sacerdócio católico.",
            "b": "Uma dívida milionária do pai de Capitu cobrada na justiça por corretores britânicos.",
            "c": "A rivalidade política armada entre liberais e conservadores nas ruas de Botafogo.",
            "d": "O noivado arranjado de Capitu com um rico fazendeiro cafeicultor de Minas Gerais.",
            "e": "A convocação compulsória de Bentinho para lutar nas campanhas da Guerra do Prata."
        },
        "gabarito": "a",
        "resolucao": "Dona Glória fizera a promessa de que, se o filho nascesse vivo e com saúde, seria ordenado padre, o que levou Bentinho ao seminário antes de conseguir a dispensa e casar com Capitu."
    },
    {
        "id": "q17",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "Em 'Dom Casmurro', o personagem que encarna a condição típica do 'agregado' na sociedade patriarcal carioca é:",
        "alternativas": {
            "a": "José Dias.",
            "b": "Tio Cosme.",
            "c": "Prima Justina.",
            "d": "Manduca.",
            "e": "Padre Cabral."
        },
        "gabarito": "a",
        "resolucao": "José Dias é o dependente bajulador e médico homeopata improvisado que vive na casa dos Santiago, notabilizado por seus conselhos calculados e apego a superlativos."
    },
    {
        "id": "q18",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "O procedimento narrativo machadiano em que o narrador interrompe a trama para conversar diretamente com o leitor chama-se:",
        "alternativas": {
            "a": "Metalinguagem com digressão.",
            "b": "Monólogo épico heroico.",
            "c": "Paráfrase didática compulsória.",
            "d": "Catarse trágica aristotélica.",
            "e": "Mímica dramática pantomímica."
        },
        "gabarito": "a",
        "resolucao": "Machado utiliza frequentemente a metalinguagem e as digressões livres, quebrando a ilusão de realidade para dialogar ironicamente com o leitor sobre a própria escrita."
    },
    {
        "id": "q19",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "A fundação da Academia Brasileira de Letras (ABL) em 1897 no Rio de Janeiro teve como figura central e primeiro presidente perpétuo:",
        "alternativas": {
            "a": "Machado de Assis.",
            "b": "Olavo Bilac.",
            "c": "Rui Barbosa.",
            "d": "Joaquim Nabuco.",
            "e": "Euclides da Cunha."
        },
        "gabarito": "a",
        "resolucao": "Machado de Assis liderou a criação da Academia Brasileira de Letras em 1897, sendo eleito seu primeiro presidente e consolidando o prestígio institucional das letras brasileiras."
    },
    {
        "id": "q20",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "Na distinção entre as duas correntes oitocentistas, o Realismo de Machado de Assis diferencia-se do Naturalismo porque:",
        "alternativas": {
            "a": "Machado foca a sondagem psicológica e as máscaras sociais, enquanto o Naturalismo enfatiza instintos biológicos e o meio.",
            "b": "Machado escreve peças de teatro populares, enquanto o Naturalismo compõe sonetos parnasianos herméticos.",
            "c": "Machado glorifica a vida bucólica campestre, enquanto o Naturalismo focaliza apenas catedrais góticas medievais.",
            "d": "Machado defende o espiritualismo religioso cego, enquanto o Naturalismo adota o romance de cavalaria espanhol.",
            "e": "Machado limita sua ficção ao público infantil, enquanto o Naturalismo destinava-se a tratados militares de artilharia."
        },
        "gabarito": "a",
        "resolucao": "Enquanto o Naturalismo adota o determinismo mecanicista e examina o ser humano como produto de instintos e da raça, o Realismo machadiano investiga as vaidades, o autoengano e as nuances da psicologia humana."
    },

    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40)
    # Foco: Relações de causa-efeito, comparação entre modelos e contextualização socioliterária.
    # =========================================================================
    {
        "id": "q21",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "No famoso capítulo 'O Delírio' de 'Memórias Póstumas de Brás Cubas', a Natureza se apresenta a Brás como 'Pandora', personificando:",
        "alternativas": {
            "a": "Uma força indiferente e amoral que move a vida e a destruição sem qualquer compaixão pelas dores das criaturas.",
            "b": "Uma mãe bondosa e acolhedora que garante a salvação celeste a todos os fiéis que rezam no leito de morte.",
            "c": "Uma deusa vingativa que pune exclusivamente os pecadores que violaram as normas de comércio da corte.",
            "d": "Um anjo celestial incumbido de conduzir a alma do fidalgo diretamente aos coros dos bem-aventurados.",
            "e": "Uma imperatriz benevolente que distribui títulos de barão aos nobres mais ricos da província."
        },
        "gabarito": "a",
        "resolucao": "Pandora declara expressamente a Brás que sua única lei é o egoísmo cósmico na conservação e na destruição, revelando uma Natureza indiferente que devora os homens como formigas sobre a areia."
    },
    {
        "id": "q22",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "A declaração de Brás Cubas sobre a cortesã Marcela ('amou-me durante quinze meses e onze contos de réis') expressa com precisão:",
        "alternativas": {
            "a": "A ironia fina machadiana que desmascara o afeto romântico, reduzindo-o a uma transação de troca financeira e material.",
            "b": "O desespero de um jovem apaixonado que cometeu crimes passionais para resgatar sua amada do cativeiro.",
            "c": "A glorificação do sentimento sublime que resiste a todas as adversidades financeiras da juventude.",
            "d": "A acusação de fraude bancária formal apresentada pelos advogados da família Cubas nos tribunais régios.",
            "e": "O elogio solene às damas da aristocracia portuguesa que preservavam seus patrimônios intactos."
        },
        "gabarito": "a",
        "resolucao": "O narrador combina cinicamente uma unidade temporal de sentimento ('quinze meses') com uma quantia em moeda ('onze contos de réis'), evidenciando que o amor de Marcela durou exatamente o tempo em que o dinheiro de Brás durou."
    },
    {
        "id": "q23",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "A lembrança de infância em que Brás Cubas montava no pequeno escravizado Prudêncio como se fosse um cavalo retrata com crueza:",
        "alternativas": {
            "a": "A naturalização da violência e do sadismo senhorial introjetados na conduta das crianças das elites escravocratas brasileiras.",
            "b": "Uma brincadeira pueril e fraterna entre amigos de infância que desconheciam distinções de condição social.",
            "c": "O rigor pedagógico de tutores franceses que estimulavam atividades de ginástica e equitação na fazenda.",
            "d": "O aprendizado das primeiras técnicas de cavalaria necessárias para o ingresso nas academias militares da corte.",
            "e": "Uma exigência religiosa cumprida pelas famílias nobres para obter perdão espiritual em dias santos."
        },
        "gabarito": "a",
        "resolucao": "O episódio é uma das denúncias mais potentes de Machado: o menino rico acostuma-se desde a infância a humilhar e cavalgar o escravizado, revelando as deformações morais geradas pela estrutura escravocrata."
    },
    {
        "id": "q24",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "A relação adúltera mantida entre Brás Cubas e Virgília, casada com o político influente Lobo Neves, caracteriza-se pela seguinte dinâmica:",
        "alternativas": {
            "a": "Uma convivência burguesa discreta e calculada, na qual as aparências sociais são zelosamente preservadas.",
            "b": "Uma fuga dramática para o exterior, culminando no fuzilamento dos amantes por forças de segurança da monarquia.",
            "c": "Um duelo de pistolas em praça pública no qual Lobo Neves desafia Brás Cubas para lavar a honra com sangue.",
            "d": "A renúncia de Virgília a todo o luxo social para viver em um convento de carmelitas enclausuradas.",
            "e": "Um pacto suicida em que ambos bebem veneno no terraço de uma igreja abandonada do Rio de Janeiro."
        },
        "gabarito": "a",
        "resolucao": "Em vez de melodrama sangrento, Machado retrata o adultério burguês com frieza: os amantes alugam uma casa discreta com Dona Plácida e mantêm as honrarias e a convivência social sem escândalos."
    },
    {
        "id": "q25",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "A construção do 'Humanitismo' pelo filósofo louco Quincas Borba cumpre na narrativa machadiana a função de:",
        "alternativas": {
            "a": "Parodiar de forma corrosiva as correntes do Darwinismo Social e do Positivismo que justificavam a opressão dos mais fracos.",
            "b": "Estabelecer uma nova religião mística oficial para substituir o catolicismo romano no território do Império.",
            "c": "Provar a perfeita harmonia entre a burguesia carioca e os trabalhadores braçais da capital federal.",
            "d": "Defender a superioridade dos pensadores franceses iluministas sobre as teorias econômicas inglesas.",
            "e": "Estimular a prática de caridade evangélica anônima entre os parlamentares da bancada conservadora."
        },
        "gabarito": "a",
        "resolucao": "O Humanitismo parodia o cientificismo da época: ao tratar o conflito e a fome como etapas normais da evolução de 'Humanitas', Machado ironiza as teorias que legitimavam o egoísmo e a dominação social."
    },
    {
        "id": "q26",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "Em 'Quincas Borba', o casal Sofia e Cristiano Palha aproxima-se de Rubião movido primordialmente pelo intuito de:",
        "alternativas": {
            "a": "Apropriar-se do patrimônio recém-herdado do ingênuo provincial, explorando sua carência afetiva e deslumbramento.",
            "b": "Ajudá-lo a encontrar um casamento virtuoso com uma dama da nobreza rural de Barbacena.",
            "c": "Aprender as técnicas da medicina homeopática que Rubião praticava com sucesso em sua terra de origem.",
            "d": "Financiar a candidatura de Rubião ao trono imperial francês durante as campanhas napoleônicas.",
            "e": "Garantir a proteção do cão Quincas Borba contra maus-tratos de comerciantes desonestos."
        },
        "gabarito": "a",
        "resolucao": "Cristiano e Sofia Palha personificam o arrivismo urbano: cercam o provinciano deslumbrado, obtêm empréstimos constantes, alimentam suas ilusões amorosas e o abandonam quando sua fortuna é consumida."
    },
    {
        "id": "q27",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "Na abordagem crítica moderna de 'Dom Casmurro', a célebre questão sobre a traição ou inocência de Capitu é avaliada como:",
        "alternativas": {
            "a": "Um enigma intencionalmente indecidível, já que o leitor só tem acesso à versão unilateral, ciumenta e parcial de Bentinho.",
            "b": "Um fato criminal cabalmente demonstrado pelas cartas de amor que Bentinho apreendeu na gaveta da esposa.",
            "c": "Uma certeza jurídica confirmada pelo testemunho ocular de José Dias perante o juiz de paz da paróquia.",
            "d": "Uma confissão espontânea feita por Capitu em seu leito de morte na presença de sacerdotes em Genebra.",
            "e": "Um erro de revisão tipográfica da primeira edição que omitiu o capítulo final onde o adultério era desmentido."
        },
        "gabarito": "a",
        "resolucao": "A genialidade da obra reside na indecidibilidade: como o narrador em primeira pessoa é o próprio acusador amargurado, não há como confirmar se o adultério existiu ou se foi fruto da paranoia doentia de Bentinho."
    },
    {
        "id": "q28",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "No clássico ensaio 'Um Mestre na Periferia do Capitalismo', Roberto Schwarz destaca que Machado expõe o mecanismo pelo qual as elites:",
        "alternativas": {
            "a": "Utilizavam ideias liberais modernas apenas como fachada decorativa em um país estruturado no favor e na escravidão.",
            "b": "Renunciavam voluntariamente às suas propriedades de terras para instaurar comunas operárias fabris.",
            "c": "Proibiam qualquer contato comercial com nações industrializadas da Europa para proteger o artesanato nativo.",
            "d": "Defendiam a igualdade civil absoluta de todos os cidadãos perante a constituição do Império.",
            "e": "Adotavam o código feudal medieval inglês sem nenhuma adaptação aos costumes do Rio de Janeiro."
        },
        "gabarito": "a",
        "resolucao": "Schwarz cunhou a tese das 'ideias fora do lugar': as elites imperiais adotavam o vocabulário iluminista e liberal para aparentar civilidade, enquanto mantinham a arbitrariedade do favor e a violência da escravidão."
    },
    {
        "id": "q29",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "A linguagem afetada de José Dias em 'Dom Casmurro', marcada pelo uso obsessivo de superlativos ('amabilíssimo', 'devoção perfeitíssima'), expressa:",
        "alternativas": {
            "a": "A estratégia de subserviência e bajulação calculada própria de quem depende do favor da família rica para sobreviver.",
            "b": "A autoridade científica inquestionável de um catedrático laureado da Faculdade de Medicina de Paris.",
            "c": "O patriotismo cívico de um diplomata que pretendia impressionar representantes da monarquia britânica.",
            "d": "A loucura clínica de um paciente que perdeu o juízo após a falência de estabelecimentos comerciais.",
            "e": "O voto monástico de silêncio exigido pelas autoridades da ordem beneditina no convento."
        },
        "gabarito": "a",
        "resolucao": "José Dias vive na órbita da família Santiago como agregado; seus superlativos e seu tom pedante são expedientes de adulação necessários para agradar à matriarca e manter sua posição confortável."
    },
    {
        "id": "q30",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "A curta carreira parlamentar de Brás Cubas, cujo único discurso pronunciado versava sobre a redução do tamanho das barretinas militares, revela:",
        "alternativas": {
            "a": "A vacuidade, a mediocridade e o despropósito das ambições políticas das elites oligárquicas do Segundo Reinado.",
            "b": "O compromisso revolucionário de um tribuno popular com a reforma agrária e a abolição imediata da escravidão.",
            "c": "A competência técnica de um engenheiro balístico focado na modernização das tropas de infantaria pesada.",
            "d": "A tentativa desesperada de impedir a eclosão da Guerra do Paraguai por meio de reformas estéticas no exército.",
            "e": "O cumprimento rigoroso de um programa econômico elaborado pelo Conselho de Ministros do Império."
        },
        "gabarito": "a",
        "resolucao": "Machado ironiza a política da época: Brás sonhava com a glória da tribuna, mas sua única intervenção legislativa foi um debate insignificante sobre a altura dos chapéus dos soldados."
    },
    {
        "id": "q31",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "O olhar cético de Machado de Assis em relação ao otimismo do século XIX fundamenta-se na desconfiança de que:",
        "alternativas": {
            "a": "O progresso técnico e as fórmulas científicas não eliminam o egoísmo profundo e a crueldade inerentes à condição humana.",
            "b": "A máquina a vapor e o telégrafo elétrico trariam a destruição física do planeta por causas astronômicas.",
            "c": "As universidades deveriam fechar as portas para que a humanidade retornasse à vida de pastores nômades.",
            "d": "A imprensa diária impressa corromperia irremediavelmente a capacidade auditiva dos habitantes da corte.",
            "e": "As monarquias europeias seriam substituídas por governos teocráticos liderados pelo papado romano."
        },
        "gabarito": "a",
        "resolucao": "Machado desconfiava das utopias cientificistas e positivistas de seu tempo: sob o verniz dos avanços tecnológicos, a vaidade, a cobiça e o arbítrio continuavam a reger o coração humano."
    },
    {
        "id": "q32",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "Ao reproduzir na velhice, no bairro do Engenho Novo, a arquitetura e as pinturas da casa de sua infância em Matacavalos, Bentinho intenta:",
        "alternativas": {
            "a": "Tentar em vão 'atar as duas pontas da vida', restaurando ilusoriamente um passado de pureza que foi destruído pelo ciúme.",
            "b": "Valorizar o preço imobiliário do terreno para vendê-lo a investidores ferroviários de São Paulo.",
            "c": "Fundar um museu de arte clássica para abrigar relíquias arqueológicas da dinastia de Bragança.",
            "d": "Enganar as autoridades policiais que o procuravam por conspiração contra o gabinete imperial.",
            "e": "Oferecer abrigo a retirantes empobrecidos que chegavam das províncias atingidas pela seca."
        },
        "gabarito": "a",
        "resolucao": "O casmurro confessa que construiu a casa réplica para tentar recuperar a infância e a juventude, mas descobre a amargura de que o tempo e a ilusão perdida não se deixam reconstruir com tijolos."
    },
    {
        "id": "q33",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "No antológico conto machadiano 'Pai contra Mãe', o caçador de escravizados fugidos Cândido Neves captura a escravizada Arminda porque:",
        "alternativas": {
            "a": "Precisava da recompensa em dinheiro para sustentar o próprio filho recém-nascido e não ter de levá-lo à roda dos enjeitados.",
            "b": "Queria vingar a morte de seu irmão que fora ferido durante um levante em fazendas de Vassouras.",
            "c": "Obedecia a convicções teológicas que consideravam o cativeiro uma instituição abençoada pelas escrituras.",
            "d": "Recebera ordens diretas do chefe de polícia para capturar líderes abolicionistas na corte.",
            "e": "Pretendia comprar a liberdade de Arminda com seus próprios rendimentos de carpinteiro militar."
        },
        "gabarito": "a",
        "resolucao": "Em 'Pai contra Mãe', Machado atinge o cume da tragédia social: para salvar o seu próprio filho da miséria e da roda dos enjeitados, o homem livre pobre caça e entrega uma escravizada grávida, provocando o aborto dela."
    },
    {
        "id": "q34",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "A afinidade intelectual entre o pensamento de Machado de Assis e o filósofo Arthur Schopenhauer manifesta-se sobretudo:",
        "alternativas": {
            "a": "Na concepção da vida como um pêndulo contínuo entre a carência do desejo e o tédio existencial da posse.",
            "b": "Na defesa da revolução armada proletária contra a burguesia detentora dos meios de produção fabril.",
            "c": "No entusiasmo com o avanço da industrialização como caminho infalível para a felicidade humana.",
            "d": "Na crença de que as leis matemáticas explicam com exatidão todas as decisões morais do indivíduo.",
            "e": "No louvor às conquistas militares imperiais como manifestação do espírito heroico absoluto."
        },
        "gabarito": "a",
        "resolucao": "Machado partilha da visão desiludida de Schopenhauer: a insatisfação humana é crônica, e quando o desejo é satisfeito (como nos amores ou cargos alcançados), sobrevém o tédio e o vazio da existência."
    },
    {
        "id": "q35",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "Em 'Memórias Póstumas', a figuração de Dona Plácida, encarregada de cuidar da casa secreta dos encontros de Brás e Virgília, evidencia:",
        "alternativas": {
            "a": "A instrumentalização das pessoas pobres pelas classes dominantes, que utilizavam dependentes como cúmplices de seus caprichos.",
            "b": "A independência financeira das costureiras da corte que recusavam convites de famílias ricas.",
            "c": "A liderança política de mulheres da plebe na organização das festividades comemorativas da maioridade.",
            "d": "A corrupção ativa de funcionários do Ministério da Justiça que falsificavam escrituras de imóveis.",
            "e": "A total ausência de empregados domésticos nas residências da burguesia imperial do Rio de Janeiro."
        },
        "gabarito": "a",
        "resolucao": "Dona Plácida, mulher pobre e desamparada, aceita gerenciar o ninho de amor dos adúlteros ricos em troca de sobrevivência; Brás Cubas reflete cinicamente sobre o destino de dor ao qual ela foi condenada."
    },
    {
        "id": "q36",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "O delírio final de Rubião em 'Quincas Borba', ao se proclamar o imperador Luís Napoleão, representa simbolicamente:",
        "alternativas": {
            "a": "O mecanismo de fuga psicológica diante da ruína total provocada pela cobiça dos parasitas da corte.",
            "b": "Uma sátira aos tratados de diplomacia celebrados entre a corte imperial e o governo republicano francês.",
            "c": "A vitória das ideias positivistas que defendiam a militarização de todos os cidadãos provincianos.",
            "d": "A confirmação de que Rubião descendia de linhagens dinásticas secretas da Casa de Bonaparte.",
            "e": "O aprendizado das regras de sucessão monárquica ensinadas pelo clero no seminário de São José."
        },
        "gabarito": "a",
        "resolucao": "Despojado de todo o dinheiro e desprezado pelo casal Palha, Rubião evade-se da realidade através da megalomania, refugiando-se na fantasia de ser imperador para não encarar sua condição de vítima desamparada."
    },
    {
        "id": "q37",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "A interpretação que Bentinho faz da dor demonstrada por Capitu diante do caixão de Escobar durante o velório decorre de:",
        "alternativas": {
            "a": "Seu próprio olhar contaminado pelo ciúme patológico, que converte a piedade sincera da amiga em evidência irrefutável de paixão culpada.",
            "b": "Uma confissão em voz alta feita por Capitu na frente de todos os convidados reunidos na sala de visitas.",
            "c": "Uma recomendação formal dada pelo médico da família para que ela não olhasse para corpos inanimados.",
            "d": "A insistência de Dona Glória em afirmar que a viúva Sancha não tinha sentimentos pelo marido falecido.",
            "e": "Um bilhete anônimo entregue por José Dias durante o cortejo fúnebre no cemitério São João Batista."
        },
        "gabarito": "a",
        "resolucao": "Bentinho descreve que os olhos de Capitu 'fitaram o defunto' como a vaga do mar; contudo, essa leitura é fruto de sua imaginação possessiva, que vê em um gesto de pesar comum a prova de uma traição."
    },
    {
        "id": "q38",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "A brevidade dos capítulos e a estrutura fragmentada da narrativa em 'Memórias Póstumas de Brás Cubas' aproximam a obra de:",
        "alternativas": {
            "a": "Técnicas de vanguarda e de montagem modernas, espelhando os caprichos associativos da mente e da memória humana.",
            "b": "Tratados escolásticos medievais que exigiam divisão simétrica de capítulos com oitenta parágrafos cada.",
            "c": "Crônicas telegráficas comerciais que registravam exclusivamente a flutuação do câmbio na praça do porto.",
            "d": "Romances policiais ingleses que seguiam à risca as deduções matemáticas de detetives da Scotland Yard.",
            "e": "Manuais burocráticos de protocolo militar do Ministério da Marinha do Segundo Reinado."
        },
        "gabarito": "a",
        "resolucao": "Ao abandonar a trama linear contínua em favor de microcapítulos, digressões e saltos temporais, Machado antecipou em quatro décadas os procedimentos narrativos da modernidade literária do século XX."
    },
    {
        "id": "q39",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "No romance 'Esaú e Jacó' (1904), a rivalidade inconciliável entre os irmãos gêmeos Pedro e Paulo simboliza alegoricamente:",
        "alternativas": {
            "a": "A cisão política da sociedade brasileira durante a transição da Monarquia para a República.",
            "b": "A disputa de terras entre pecuaristas do Rio Grande do Sul e plantadores de trigo do Paraná.",
            "c": "O conflito bélico entre forças navais portuguesas e embarcações de piratas argelinos no Atlântico.",
            "d": "A discordância teológica entre monges beneditinos e missionários protestantes norte-americanos.",
            "e": "A concorrência comercial entre importadores de café e industriais do ramo têxtil britânico."
        },
        "gabarito": "a",
        "resolucao": "Pedro (monarquista conservador) e Paulo (republicano liberal) brigam desde o ventre materno, espelhando o racha ideológico e a instabilidade política do Brasil na virada do século XIX para o XX."
    },
    {
        "id": "q40",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "O último romance publicado em vida por Machado de Assis, 'Memorial de Aires' (1908), distingue-se da acidez anterior por apresentar:",
        "alternativas": {
            "a": "Um tom de suave melancolia, serenidade crepuscular e tolerância afetuosa diante do amor jovem de Fidélia e Tristão.",
            "b": "Um libelo panfletário agressivo exigindo o fechamento imediato do parlamento federal e a pena capital.",
            "c": "Uma sátira obscena aos membros do clero metropolitano da arquidiocese de São Sebastião do Rio de Janeiro.",
            "d": "Uma narrativa de terror gótico sobrenatural povoada por vampiros e fantasmas em castelos abandonados.",
            "e": "Uma apologia cega ao imperialismo norte-americano nas rotas marítimas do Canal do Panamá."
        },
        "gabarito": "a",
        "resolucao": "Sob a forma do diário íntimo do Conselheiro Aires, a obra de despedida de Machado atenua a crueldade cínica e abraça uma melancolia mansa e compassiva diante da passagem incessante da vida e do amor."
    },

    # =========================================================================
    # NÍVEL DIFÍCIL (Questões 41 a 60)
    # Foco: Análise crítica aprofundada, situações-problema e resoluções em duas etapas lógicas.
    # Padrão: '- **Etapa 1:** ... \n- **Etapa 2:** ...'
    # =========================================================================
    {
        "id": "q41",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "Analise a viagem alucinatória de Brás Cubas no capítulo 'O Delírio', montado no hipopótamo voador ao encontro de Pandora. Resolva em duas etapas analíticas:",
        "alternativas": {
            "a": "A experiência cósmica desmantela a ilusão romântica da providência divina, revelando a insignificância do homem perante a eternidade cega da Natureza.",
            "b": "O delírio demonstra a conversão fervorosa do fidalgo ao catolicismo barroco, preparando sua alma para o purgatório medieval.",
            "c": "A cena cumpre papel propagandístico de apoio à implantação de linhas aéreas e ferrovias industriais no vale do Paraíba.",
            "d": "A aparição de Pandora consiste em uma lição de botânica aplicada às plantações de cana-de-açúcar da Baixada Fluminense.",
            "e": "O episódio comprova que Brás Cubas inventou a primeira teoria cosmológica moderna aceita pela Academia Real de Londres."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar a ruptura com a visão providencialista: Machado retira o homem do centro da criação e o coloca diante de Pandora, entidade cósmica que declara sua indiferença absoluta à felicidade ou ao sofrimento humano.\n- **Etapa 2:** Apreender o pessimismo cósmico e existencial: as gerações humanas que desfilam diante de Brás como formigas demonstram que toda a agitação da história, das ambições e das guerras resume-se a um ciclo biológico cego e desprovido de sentido moral."
    },
    {
        "id": "q42",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "No capítulo 'Das Negativas' de 'Memórias Póstumas', o saldo existencial traçado pelo narrador exige reflexão crítica em duas etapas:",
        "alternativas": {
            "a": "A contabilidade irônica expõe o parasitismo de uma elite ociosa e consagra o pessimismo filosófico que recusa perpetuar o ciclo biológico do sofrimento.",
            "b": "O balanço financeiro comprova que Brás Cubas faliu na bolsa de valores e morreu na miséria material absoluta nos cortiços da corte.",
            "c": "A recusa em ter filhos decorre de ordens médicas restritivas expedidas pela Junta de Saúde Pública da província do Rio de Janeiro.",
            "d": "O texto celebra o casamento burguês como o acontecimento mais nobre e redentor da história civilizada do século XIX.",
            "e": "O narrador lamenta amargamente não ter sido sepultado com as honras de general de brigada do exército imperial brasileiro."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Desvendar o parasitismo da classe proprietária: ao admitir com alívio a boa fortuna de 'não comprar o pão com o suor do rosto', Brás explicita o privilégio de viver do trabalho escravo alheio sem esforço produtivo.\n- **Etapa 2:** Interpretar a negação metafísica: ao comemorar que não teve filhos, Brás atinge o ápice do ceticismo schopenhaueriano, elegendo a interrupção da descendência como a única vitória possível contra a tragédia da existência."
    },
    {
        "id": "q43",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "A arquitetura retórica de 'Dom Casmurro' como narrativa em primeira pessoa é examinada pela crítica contemporânea em duas etapas:",
        "alternativas": {
            "a": "O texto opera como a peça acusatória de um advogado ciumento que manipula a memória para justificar a destruição injustificada do próprio lar.",
            "b": "O livro é um relato objetivo e documental verídico redigido sob a supervisão imparcial do Tribunal da Relação da corte imperial.",
            "c": "A obra constitui um depoimento pericial assinado por alienistas da Casa Verde atestando a sanidade mental inatacável de Bentinho.",
            "d": "A narrativa confirma a culpa de Capitu por meio de confissões assinadas pelo padre do seminário de São José.",
            "e": "O romance visa alertar as famílias ricas contra a convivência doméstica com indivíduos de origem judaica ou estrangeira."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a condição do narrador não confiável: Bentinho não relata fatos neutros; ele reconstrói o passado a partir de seu rancor senil, escolhendo adjetivos, omitindo falas de Capitu e orientando o leitor a confirmar sua tese.\n- **Etapa 2:** Evidenciar a armadilha do ponto de vista único: por não conceder voz direta à defesa de Capitu, Machado transforma a leitura em um exercício de desconfiança investigativa e crítica, demonstrando que toda verdade autobiográfica é uma ficção interessada."
    },
    {
        "id": "q44",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "A teoria do Humanitismo em 'Quincas Borba' e o aforismo 'Ao vencedor, as batatas!' demandam interpretação filosófica em duas etapas:",
        "alternativas": {
            "a": "A teoria racionaliza o egoísmo e a crueldade sob o disfarce de leis cósmicas, denunciando como ideologias científicas servem para legitimar a barbárie social.",
            "b": "O sistema filosófico constitui uma defesa ingênua da agricultura familiar sustentável contra o latifúndio cafeeiro monocultor.",
            "c": "A tese de Quincas Borba pretende reconciliar a teologia patrística de Santo Agostinho com a economia política de Karl Marx.",
            "d": "A parábola das batatas comprova a generosidade inata dos seres humanos que dividem seus recursos igualmente em tempos de escassez.",
            "e": "O conceito de Humanitas visa comprovar que todos os seres do universo são dotados de alma imortal e livre-arbítrio cristão."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Desconstruir a retórica justificadora: Quincas Borba transforma o conflito fratricida em dever cósmico de preservação da espécie, demonstrando como teorias intelectuais sofisticadas são criadas para absolver os algozes de culpa moral.\n- **Etapa 2:** Mapear a crítica machadiana ao positivismo: ao mostrar a tragédia de Rubião esmagado pelo casal Palha em nome do progresso pessoal, Machado expõe que a sociedade burguesa opera na prática a predação das batatas despida de compaixão."
    },
    {
        "id": "q45",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "A formulação crítica de Roberto Schwarz sobre as 'ideias fora do lugar' na obra madura machadiana é desdobrada em duas etapas:",
        "alternativas": {
            "a": "O liberalismo europeu era utilizado pela elite escravocrata brasileira como ornamento de salão, convivendo sem constrangimento com o cativeiro e o favor pessoal.",
            "b": "Os escritores brasileiros deveriam abandonar totalmente a língua portuguesa para adotar a sintaxe dos filósofos pré-socráticos gregos.",
            "c": "A classe proprietária imperial aboliu a escravidão por iniciativa própria no início do século XIX inspirada pela Revolução Industrial.",
            "d": "A literatura machadiana comprova o sucesso das reformas agrárias e a inexistência de coronelismo nas províncias do interior do país.",
            "e": "A filosofia iluminista francesa foi criada no morro do Livramento por intelectuais afrodescendentes antes da colonização europeia."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender o paradoxo social do Segundo Reinado: no Brasil oitocentista, o homem livre não proprietário dependia inteiramente do capricho do senhor de terras (relação de favor), tornando as ideias liberais de igualdade abstratas e deslocadas.\n- **Etapa 2:** Analisar a forma literária machadiana: Machado não se limita a denunciar essa incoerência; ele internaliza a volubilidade e o arbítrio senhorial na própria estrutura da prosa e na voz caprichosa de seus narradores aristocratas."
    },
    {
        "id": "q46",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "A função da metalinguagem e do diálogo com o leitor na ficção de Machado de Assis é avaliada em duas etapas estilísticas:",
        "alternativas": {
            "a": "A ruptura da ilusão dramática desafia a passividade do público burguês, transformando o leitor em colaborador crítico e cúmplice da narrativa.",
            "b": "As intervenções autorais servem unicamente para corrigir erros gramaticais cometidos pelos tipógrafos da imprensa régia.",
            "c": "O narrador interrompe o texto para pedir esmolas e auxílio financeiro emergencial às senhoras piedosas da paróquia.",
            "d": "A conversa com o leitor visa esconder a incapacidade do autor de inventar um final verossímil para seus personagens de romance.",
            "e": "O procedimento tem por objetivo convencer as autoridades policiais de que a obra foi redigida por autores franceses anônimos."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Reconhecer a quebra do pacto naturalista: Machado recusa a ilusão de que o livro é uma janela transparente para a vida real; ele expõe os andaimes da carpintaria literária, lembrando ao leitor que está diante de um artefato verbal manipulado.\n- **Etapa 2:** Despertar a lucidez crítica: ao advertir o leitor sobre os truques da narrativa, o autor o obriga a abandonar a postura complacente de consumidor sentimental e a assumir um papel investigativo diante das mentiras sociais."
    },
    {
        "id": "q47",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "Em 'Memórias Póstumas', o reencontro de Brás Cubas com Prudêncio — o ex-escravizado que agora comprou seu próprio escravo e o fustiga na praça — desdobra-se em duas etapas interpretativas:",
        "alternativas": {
            "a": "O episódio ilustra a reprodução da cadeia de violência do cativeiro, na qual a vítima da opressão busca a redenção psíquica assumindo o papel de algoz.",
            "b": "A cena comprova a fraternidade entre classes e etnias na corte do Rio de Janeiro durante o processo de transição para o trabalho livre.",
            "c": "O relato evidencia o arrependimento tardio de Brás Cubas que decide doar todo o seu patrimônio financeiro aos libertos da corte.",
            "d": "A situação é tratada como um acidente sem valor sociológico que não guarda nenhuma relação com o sistema escravocrata imperial.",
            "e": "O narrador condena com veemência a polícia militar por não conceder títulos nobiliárquicos a comerciantes negros alforriados."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Mapear a circulação da opressão: Prudêncio, castigado na infância por Brás, compra um escravo assim que atinge a alforria e o chicoteia em público, descarregando no semelhante o sofrimento acumulado de seu próprio passado.\n- **Etapa 2:** Revelar a crueldade da estrutura social: Machado expõe que a escravidão não é uma anomalia isolada, mas um sistema totalitário que corrompe moralmente tanto os senhores quanto os oprimidos, perpetuando o sadismo como moeda de poder."
    },
    {
        "id": "q48",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "Ao comparar o tratamento do adultério em 'Madame Bovary' (Flaubert) com 'Dom Casmurro' (Machado de Assis), identifique a diferença estética em duas etapas:",
        "alternativas": {
            "a": "Enquanto Flaubert atesta objetivamente a traição através do narrador onisciente, Machado constrói a dúvida insondável por meio do prisma distorcido de um narrador suspeito.",
            "b": "Flaubert escreve uma comédia ligeira de costumes parisienses, ao passo que Machado adota uma tragédia grega clássica rimada em coro.",
            "c": "Ambos os romances confirmam pericialmente a fidelidade inquestionável das esposas em relatórios policiais forenses oficiais.",
            "d": "Machado condena sua heroína à morte pública por apedrejamento, enquanto Flaubert celebra o triunfo amoroso da adúltera na corte.",
            "e": "Os dois autores negam a existência do casamento burguês e ambientam seus enredos exclusivamente em florestas virgens americanas."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a abordagem objetiva europeia: no Realismo de Flaubert, a vida de Emma Bovary e seus amantes são descritos com distanciamento cirúrgico e precisão factual garantida pelo narrador onisciente de terceira pessoa.\n- **Etapa 2:** Valorizar a inovação filosófica e investigativa machadiana: Machado transfere o centro dramático do fato em si para a psicologia de quem julga; não importa provar se houve adultério biológico, mas perscrutar o abismo insondável da mente possessiva e paranoica de Bentinho."
    },
    {
        "id": "q49",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "A figuração sociológica do 'agregado' na corte imperial através de José Dias em 'Dom Casmurro' é examinada em duas etapas estruturais:",
        "alternativas": {
            "a": "Ele encarna o homem livre sem posses que sobrevive na órbita dos grandes proprietários mediante bajulação, prestando serviços ambíguos para manter seu sustento.",
            "b": "Ele personifica o operário grevista urbano que organiza motins armados no porto do Rio de Janeiro contra a elite oligárquica.",
            "c": "Ele atua como o juiz togado que fiscaliza os bens dos órfãos e impede abusos financeiros cometidos pelos tutores aristocratas.",
            "d": "Ele representa o cavaleiro medieval romântico que protege a donzela indefesa sem pedir nenhuma compensação material em troca.",
            "e": "Ele é um médico cientista austero que recusa presentes da família Santiago e vive exclusivamente de suas consultas em hospitais públicos."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Localizar a posição do agregado na pirâmide social: em uma ordem bipolar de senhores e escravizados, os homens livres e pobres precisavam se vincular a uma família abastada para ter teto, mesa e proteção jurídica.\n- **Etapa 2:** Analisar a máscara psicológica da dependência: para não ser expelido da casa, José Dias precisa antecipar os desejos dos patrões, opinar com calculada cautela e adotar superlativos pomposos que disfarçam sua real impotência civil."
    },
    {
        "id": "q50",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "A ruína existencial de Rubião em 'Quincas Borba' reflete as tensões da sociedade carioca da virada para o capitalismo. Avalie as duas etapas do processo:",
        "alternativas": {
            "a": "O provinciano ingênuo é iludido pela falsa civilidade da corte e depenado pelos arrivistas que manipulam o dinheiro e os afetos.",
            "b": "A personagem enriquece rapidamente investindo em plantações industriais de trigo e é aclamada presidente do conselho municipal.",
            "c": "A destruição do herói decorre de uma maldição sobrenatural lançada por feiticeiros das florestas virgens do interior de Minas Gerais.",
            "d": "O protagonista renuncia à herança para ingressar nas tropas de libertação que combateram os corsários na costa da América Central.",
            "e": "A falência do mestre-escola é provocada pela quebra repentina da Bolsa de Valores de Amsterdã durante a crise das tulipas holandesas."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Contrastar a mentalidade ingênua com o cinismo urbano: Rubião traz a bondade e a vaidade ingênua da província mineira, despreparado para o jogo predatório de aparências da capital imperial.\n- **Etapa 2:** Revelar a lógica mercantil impiedosa: Sofia e Cristiano Palha utilizam a sedução e a promessa de parcerias financeiras para drenar a fortuna de Rubião até a última moeda, atirando-o à loucura e à morte assim que ele perde a utilidade econômica."
    },
    {
        "id": "q51",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "A leitura psicanalítica da obsessão de Bentinho por Capitu e Escobar em 'Dom Casmurro' articula duas etapas de investigação interior:",
        "alternativas": {
            "a": "O ciúme revela a profunda insegurança de Bentinho e o mecanismo da projeção, no qual o narrador projeta na mulher suas próprias culpas e fraquezas.",
            "b": "O comportamento do protagonista decorre de patologias genéticas hereditárias diagnosticadas por exames de anatomia cerebral moderna.",
            "c": "A suspeita de adultério é motivada pelo desejo de Bentinho de ingressar no monastério franciscano para cumprir votos de pobreza perpétua.",
            "d": "A crise conjugal expressa a revolta do fidalgo contra a introdução da eletricidade urbana e dos bondes de tração animal na capital.",
            "e": "O drama do casal é solucionado pacificamente através de sessões de terapia de família mediadas pelo padre do seminário da paróquia."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a fraqueza estrutural do protagonista: criado sob a redoma protetora e sufocante de Dona Glória e José Dias, Bentinho é incapaz de agir com autonomia; Capitu sempre foi a inteligência vigorosa e audaciosa da relação.\n- **Etapa 2:** Desvendar o delírio projetivo: atormentado pela própria mediocridade e pela admiração velada que sentia pela vitalidade de Escobar, Bentinho constrói o fantasma da traição como escudo psicológico para não admitir sua incapacidade de amar sem submeter o outro."
    },
    {
        "id": "q52",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "No célebre conto 'A Cartomante', a ironia trágica machadiana desconstrói a credulidade humana em duas etapas narrativas:",
        "alternativas": {
            "a": "O alívio trazido pela previsão otimista da cartomante induz Camilo à falsa segurança, conduzindo-o diretamente à emboscada mortal armada pelo marido traído.",
            "b": "A cartomante atua como uma agente da polícia imperial encarregada de desmantelar grupos de contrabandistas de ouro na corte.",
            "c": "Os amantes fogem para a Europa e vivem em felicidade perpétua após herdarem um castelo às margens do Rio Sena em Paris.",
            "d": "O conto demonstra a veracidade infalível das profecias místicas ciganas contra os métodos científicos das faculdades de medicina.",
            "e": "O protagonista Camilo assassina Vilela e assume o cargo de magistrado supremo da província do Rio de Janeiro."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar o autoengano dos amantes: angustiado pela carta ameaçadora de Vilela, Camilo consulta a cartomante charlatã, que lhe assegura que não há perigo e que o casal será feliz.\n- **Etapa 2:** Compreender o golpe fulminante do destino: tranquilizado pela adivinhação consoladora, Camilo corre confiante à casa de Vilela, encontrando Rita já assassinada na sala e recebendo dois tiros no peito, selando o sarcasmo do destino com a citação de Hamlet ('Há mais coisas entre o céu e a terra...')."
    },
    {
        "id": "q53",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "O tratamento do tempo narrativo em 'Memórias Póstumas de Brás Cubas' rompe com a cronologia linear tradicional. Analise esse procedimento em duas etapas:",
        "alternativas": {
            "a": "A narrativa parte da morte do protagonista e retrocede por saltos associativos da memória, libertando a estrutura da tirania do tempo cronológico.",
            "b": "O livro é redigido rigorosamente segundo o calendário solar egípcio para cumprir convenções de astrologia matemática antiga.",
            "c": "O narrador segue a ordem estrita dos diários oficiais de navegação marítima sem realizar digressões ou retornos ao passado.",
            "d": "A trama transcorre integralmente no período de vinte e quatro horas consecutivas dentro da sala de visitas do senador Cotrim.",
            "e": "O tempo da narrativa foi padronizado pelos relógios industriais britânicos para acelerar a leitura nas linhas de montagem fabril."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Reconhecer a subversão da linearidade: Brás Cubas inicia pelo fim físico (seu sepultamento e seu delírio mortal), rompendo com o modelo do romance burguês clássico de nascimento, casamento e morte.\n- **Etapa 2:** Valorizar a liberdade da memória póstuma: livre do tempo dos vivos, o narrador viaja no tempo conforme suas simpatias e caprichos, inaugurando uma temporalidade psicológica fragmentada e perfeitamente moderna."
    },
    {
        "id": "q54",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "No conto magistral 'O Alienista', Machado de Assis examina a autoridade da psiquiatria emergente através do Dr. Simão Bacamarte em duas etapas:",
        "alternativas": {
            "a": "O cientificismo cego do médico transforma o hospital em prisão coletiva, desnudando a relatividade e a arbitrariedade das fronteiras entre razão e loucura.",
            "b": "A narrativa comprova a infalibilidade dos diagnósticos psiquiátricos modernos e celebra a vitória da razão médica em Itaguaí.",
            "c": "O doutor Bacamarte renuncia à carreira científica para liderar uma revolta armada de camponeses contra a corte de D. João VI.",
            "d": "A Casa Verde foi um abrigo pacífico e voluntário onde os cidadãos aprendiam pintura barroca e sonetos alexandrinos franceses.",
            "e": "O protagonista é executado em praça pública pelos habitantes da vila sob acusação de feitiçaria e prática de bruxaria medieval."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Parodiar o absolutismo da ciência: imbuído do método experimental positivista, Bacamarte interna quatro quintos da população na Casa Verde, revelando como o fanatismo teórico pode se converter em tirania burocrática impiedosa.\n- **Etapa 2:** Evidenciar o paradoxo filosófico: ao perceber que todos os moradores tinham desvios e que a perfeição moral absoluta era a verdadeira anomalia estatística, o médico liberta os internados e recolhe a si mesmo ao asilo, selando a sátira da autossuficiência racionalista."
    },
    {
        "id": "q55",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "A conexão entre a visão machadiana da Natureza e o pessimismo metafísico de Arthur Schopenhauer é interpretada em duas etapas:",
        "alternativas": {
            "a": "A força cósmica que governa o mundo é cega, insaciável e indiferente, gerando uma existência marcada pelo atrito incessante e pela dor moral.",
            "b": "O universo obedece a desígnios providentes de justiça retributiva infalível, premiando sempre os justos e castigando os perversos.",
            "c": "A humanidade encontra a libertação definitiva das agruras materiais por meio da aceleração do comércio de máquinas industriais a vapor.",
            "d": "A alma dos seres vivos é conduzida após o falecimento a paraísos celestes de paz perpétua governados por deuses da Grécia antiga.",
            "e": "A história da civilização humana caminha linearmente para um estado de perfeita fraternidade e extinção de todos os conflitos armados."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar o princípio da Vontade cósmica: tanto para Schopenhauer quanto para o Machado da fase madura, a vida não tem um propósito moral benévolo; ela é um fluxo cego de autopreservação voraz.\n- **Etapa 2:** Mapear a desilusão com o destino humano: diante dessa voracidade cósmica incontrolável, os indivíduos debatem-se em vaidades fúteis, tornando a lucidez irônica a única postura intelectual digna perante o absurdo da existência."
    },
    {
        "id": "q56",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "A cena da morte prematura de Escobar afogado na praia Vermelha e o olhar de Capitu no velório exigem análise em duas etapas críticas:",
        "alternativas": {
            "a": "A ambiguidade da dor feminina é capturada pelo olhar do narrador, que projeta suas fantasias de posse sem conceder ao leitor certeza material dos fatos.",
            "b": "O afogamento de Escobar decorreu de uma conspiração premeditada financiada por comerciantes rivais de importação de café.",
            "c": "Capitu confessa ao viúvo Escobar suas faltas conjugais antes do sepultamento na presença de médicos legistas oficiais.",
            "d": "O episódio é uma cena cômica ligeira destinada a descontrair o público leitor após capítulos de discussões teológicas áridas.",
            "e": "A marinha imperial abre sindicância militar para investigar a sabotagem das embarcações de pesca na Baía de Guanabara."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Reconhecer a força da ambiguidade cênica: Capitu chora e fixa o olhar no amigo de infância e padrinho de seu filho; para o marido ciumento, esse gesto contém 'todas as confissões da terra'; para uma testemunha isenta, pode ser apenas a dor genuína pela perda de alguém querido.\n- **Etapa 2:** Destacar a soberania do enigma machadiano: ao recusar qualquer prova material externa (como cartas ou testemunhas), Machado eleva a cena ao estatuto de obra-prima da opacidade psicológica, onde cada leitor é desafiado a examinar os limites de seu próprio julgamento."
    },
    {
        "id": "q57",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "Inovações tipográficas como o capítulo 'O Velho Diálogo de Adão e Eva' (formado apenas por linhas de pontuação) em 'Memórias Póstumas' revelam em duas etapas:",
        "alternativas": {
            "a": "A liberdade iconoclasta do narrador e a modernidade de Machado, que desafia os limites materiais da página impressa e a linguagem verbal.",
            "b": "O desperdício de tinta tipográfica nas gráficas que imprimiam suplementos comerciais nos jornais diários do império.",
            "c": "A censura imperial prévia que cortou o texto original do capítulo por conter mensagens secretas de guerrilheiros republicanos.",
            "d": "A incapacidade de Machado de Assis de recordar as frases exatas ditas pelos personagens durante o almoço em Botafogo.",
            "e": "A obrigação legal de que os romances oitocentistas contivessem exercícios de caligrafia para estudantes do ensino secundário."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Constatar o experimentalismo visual: muito antes das vanguardas modernistas e do concretismo, Machado já explorava a expressividade visual dos vazios, dos silêncios e dos pontos na página de um romance.\n- **Etapa 2:** Interpretar a ironia do diálogo mudo: as linhas pontilhadas de Adão e Eva traduzem com genialidade o diálogo carnal, sedutor e tácito entre Brás e Virgília, dizendo mais através da omissão do que páginas inteiras de retórica amorosa convencional."
    },
    {
        "id": "q58",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "A abordagem da escravidão na ficção machadiana madura afasta-se de panfletos moralistas e atinge profundidade crítica em duas etapas:",
        "alternativas": {
            "a": "O autor revela a escravidão entranhada na psicologia e nos gestos corriqueiros dos senhores, desnudando a violência estrutural da vida colonial.",
            "b": "O escritor se abstém de retratar escravizados em suas histórias para não desagradar aos patrocinadores e livreiros parisienses.",
            "c": "O narrador defende que a escravidão era benéfica aos cativos por introduzir noções de matemática e latim nas senzalas.",
            "d": "Os contos machadianos apresentam feitores como heróis misericordiosos que ensinavam música barroca nas fazendas do Vale do Paraíba.",
            "e": "A obra machadiana foca exclusivamente os combates diplomáticos travados entre o imperador e a armada naval britânica nos portos."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Desmascarar o cinismo cotidiano das elites: Machado não precisa criar vilões melodramáticos monstruosos; ele mostra a perversidade da escravidão nas atitudes espontâneas e relaxadas de personagens cultos como Brás Cubas, Cotrim e Cândido Neves.\n- **Etapa 2:** Expor a normalização social da violência: ao retratar o cunhado Cotrim que contrabandeia escravos e castiga fujões enquanto é elogiado na imprensa como cidadão caridoso, Machado golpeia com implacável precisão a hipocrisia moral da elite imperial."
    },
    {
        "id": "q59",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "A figuração do Conselheiro Aires em 'Esaú e Jacó' e 'Memorial de Aires' expressa o alter ego filosófico de Machado em duas etapas:",
        "alternativas": {
            "a": "Aires personifica o diplomata experiente e cético que observa as convulsões políticas e as paixões humanas com distanciamento sereno e tolerância sábia.",
            "b": "O conselheiro é um agitador jacobino que comanda tropas armadas para destronar a dinastia reinante e queimar palácios no Rio de Janeiro.",
            "c": "A personagem representa o fazendeiro reacionário que exige a restauração do tráfico transatlântico de escravizados junto ao parlamento britânico.",
            "d": "O diplomata abdica de seus rendimentos para fundar uma seita monástica secreta dedicada à cópia manual de papiros no Egito.",
            "e": "Aires atua como espião secreto a serviço de governos da Europa encarregado de comprar empresas mineradoras no estado de Minas Gerais."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender o papel do espectador desapaixonado: aposentado de sua carreira diplomática, o Conselheiro Aires contempla o nascimento da República e as querelas partidárias com um sorriso compreensivo, consciente da transitoriedade dos regimes políticos.\n- **Etapa 2:** Capturar a maturidade existencial: livre de ambições de poder ou glória mundana, Aires sintetiza a sabedoria final do próprio Machado: o reconhecimento compassivo da fragilidade humana e a recusa de qualquer fanatismo ideológico."
    },
    {
        "id": "q60",
        "habilidade": "EM13LP50",
        "dificuldade": "dificil",
        "objeto": "realismo-machado-assis-segunda-fase",
        "enunciado": "No horizonte formativo da BNCC para o Ensino Médio, o estudo aprofundado da obra de Machado de Assis consolida duas etapas de reflexão cidadã:",
        "alternativas": {
            "a": "Desenvolver o senso crítico contra discursos manipuladores e reconhecer a literatura como instrumento soberano de desmistificação social e autoconhecimento humano.",
            "b": "Memorizar nomes de ruas do Rio de Janeiro do século XIX para atender a exames de admissão em academias de polícia marítima.",
            "c": "Aprender regras de etiqueta da corte imperial francesa para aplicação prática em cerimônias de recepção a delegações diplomáticas.",
            "d": "Decorar dados numéricos de heranças financeiras para fins exclusivos de cálculos contábeis em empresas de auditoria bancária.",
            "e": "Restringir a leitura literária a exercícios de identificação de pronomes demonstrativos sem nenhuma conexão com a vida e a cidadania."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Desenvolver o olhar investigativo e a desconfiança lúcida: ao lidar com narradores não confiáveis e ironias sutis, o jovem estudante aprende a ler nas entrelinhas, imune à manipulação de discursos fáceis, desinformação e aparências sociais.\n- **Etapa 2:** Promover a cidadania reflexiva e humanizada: ao expor as chagas da escravidão, do parasitismo de classe e do autoengano, a obra de Machado educa para a empatia genuína, desmontando privilégios e consagrando a dignidade da inteligência livre."
    }
]

# Matriz determinística padrão 20 para balanceamento perfeito (12 de cada letra)
PADRAO_20 = ['a', 'b', 'c', 'd', 'e', 'b', 'c', 'd', 'e', 'a', 'c', 'd', 'e', 'a', 'b', 'd', 'e', 'a', 'b', 'c']
GABARITO_ALVO = PADRAO_20 * 3

def aplicar_balanceamento(questoes):
    assert len(GABARITO_ALVO) == 60
    contagem = Counter(GABARITO_ALVO)
    print(f"Distribuição de Gabarito Cap 46: {dict(contagem)}")
    
    questoes_balanceadas = []
    for i, q in enumerate(questoes):
        nova_q = dict(q)
        alvo = GABARITO_ALVO[i]
        orig = q["gabarito"]
        
        if alvo != orig:
            novas_alt = dict(q["alternativas"])
            texto_correto = q["alternativas"][orig]
            texto_alvo = q["alternativas"][alvo]
            
            novas_alt[alvo] = texto_correto
            novas_alt[orig] = texto_alvo
            
            nova_q["alternativas"] = novas_alt
            nova_q["gabarito"] = alvo
        else:
            nova_q["alternativas"] = dict(q["alternativas"])
            nova_q["gabarito"] = orig
            
        questoes_balanceadas.append(nova_q)
        
    return questoes_balanceadas

def gerar_markdown(questoes):
    md = []
    md.append("---")
    md.append('série: "Ensino Médio"')
    md.append('disciplina: "Língua Portuguesa"')
    md.append('objeto_de_conhecimento: "O Realismo no Brasil e a Obra Monumental de Machado de Assis: A Fase Madura e a Ironia Cética"')
    md.append('ebook_fonte: "em-lp-c46-obj1-realismo-machado-assis-segunda-fase.md"')
    md.append('habilidades: "EM13LP01, EM13LP02, EM13LP45, EM13LP46, EM13LP49, EM13LP50"')
    md.append("total_exercicios: 60")
    md.append("distribuicao:")
    md.append("  basico: 20")
    md.append("  intermediario: 20")
    md.append("  dificil: 20")
    md.append("---")
    md.append("")
    md.append("# Exercícios: O Realismo no Brasil e a Obra Monumental de Machado de Assis: A Fase Madura e a Ironia Cética")
    md.append("")
    
    for i, q in enumerate(questoes, 1):
        if i == 1:
            md.append("## Nível Básico (Questões 1-20)")
            md.append("")
        elif i == 21:
            md.append("## Nível Intermediário (Questões 21-40)")
            md.append("")
        elif i == 41:
            md.append("## Nível Difícil (Questões 41-60)")
            md.append("")
            
        md.append(f"<!-- id: {q['id']} | tipo: multipla-escolha | habilidade: {q['habilidade']} | dificuldade: {q['dificuldade']} | objeto: {q['objeto']} -->")
        md.append(f"### Questão {i}")
        md.append("")
        md.append(q["enunciado"])
        md.append("")
        for opt in ["a", "b", "c", "d", "e"]:
            md.append(f"{opt}) {q['alternativas'][opt]}")
        md.append("")
        md.append(f"**Gabarito:** {q['gabarito']})")
        if q["dificuldade"] == "dificil":
            md.append(f"**Resolução Detalhada:**")
            md.append(q["resolucao"])
        else:
            md.append(f"**Resolução:** {q['resolucao']}")
        md.append("")
        
    md.append("## Referências")
    md.append("")
    md.append("- ASSIS, Machado de. *Obra Completa*. Rio de Janeiro: Nova Aguilar, 2008. v. 1 (Romances).")
    md.append("- BOSI, Alfredo. *Machado de Assis: O Enigma do Olhar*. 4. ed. São Paulo: Martins Fontes, 2007.")
    md.append("- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Ensino Médio. Brasília: MEC/SEB, 2018.")
    md.append("- CANDIDO, Antonio. *Esquema de Machado de Assis*. In: *Vários Escritos*. 4. ed. São Paulo: Duas Cidades; Ouro sobre Azul, 2004.")
    md.append("- SCHWARZ, Roberto. *Um Mestre na Periferia do Capitalismo: Machado de Assis*. 4. ed. São Paulo: Duas Cidades; Ed. 34, 2000.")
    
    return "\n".join(md)

def validar_e_gerar():
    questoes = aplicar_balanceamento(QUESTOES_RAW)
    conteudo_md = gerar_markdown(questoes)
    
    # 1. Checagem preventiva contra R$
    if "R$" in conteudo_md:
        raise ValueError("ERRO: Detectada menção a R$ no conteúdo!")
        
    # 2. Checagem preventiva contra Blacklist
    blacklist = [
        r'\bsupracitad\w*\b', r'\boutrossim\b', r'\bdestarte\b', r'\bprec[ií]pu\w*\b',
        r'\bconsubstancia\w*\b', r'\bdepreende-se\b', r'\binfere-se que a assertiva\b',
        r'\bassertiva\b', r'\bmormente\b', r'\bno tocante a\b', r'\batinente\b',
        r'\bconcernente\b', r'\bdirimir\b', r'\benseja\w*\b', r'\bauferir\b',
        r'\bprescind\w*\b', r'\bimprescind[ií]ve\w*\b', r'\binexor[aá]ve\w*\b',
        r'\bidiossincrasi\w*\b', r'\ban[aá]tema\b', r'\bprerrogativ\w*\b',
        r'\bcorrobor\w*\b', r'\bintr[ií]nsec\w*\b', r'\bextr[ií]nsec\w*\b',
        r'\bdicotomi\w*\b', r'\bsubjacente\w*\b', r'\bef[eê]mer\w*\b',
        r'\bmitig\w*\b', r'\bfoment\w*\b', r'\bhegem[oô]nic\w*\b',
        r'\bepistemol[oó]gic\w*\b', r'\bontol[oó]gic\w*\b', r'\baxiol[oó]gic\w*\b',
        r'\bteleol[oó]gic\w*\b', r'\bhermen[eê]utic\w*\b', r'\bproped[eê]utic\w*\b',
        r'\bvern[aá]cul\w*\b', r'\bqui-la\b', r'\bfi-lo\b', r'\bfizerdes\b', r'\baqueloutro\b'
    ]
    for termo in blacklist:
        matches = re.findall(termo, conteudo_md, re.IGNORECASE)
        if matches:
            raise ValueError(f"ERRO: Detectado termo proibido da Blacklist: '{matches[0]}'")
            
    # 3. Checagem preventiva de diversidade de modelos
    prefixes = []
    for q in questoes:
        words = q["enunciado"].strip().split()
        prefix = " ".join(words[:3]).lower()
        prefixes.append(prefix)
    counts = Counter(prefixes)
    for p, c in counts.items():
        if c > 6:
            raise ValueError(f"ERRO: Falta de diversidade! Prefixo '{p}' repetiu-se {c} vezes (máximo permitido é 6).")
            
    # Salvar rascunho temporário na raiz do projeto
    draft_path = "temp_draft_lp_em_c46.md"
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(conteudo_md)
    print(f"[OK] Rascunho salvo temporariamente em: {draft_path}")
    
    # Destino final
    dest_path = "content/medio/volume-unico/lingua-portuguesa/cap-46-realismo-machado-de-assis/ebooks/em-lp-c46-obj1-realismo-machado-assis-segunda-fase-exercicios.md"
    
    cmd = ["python", "validador_educamob.py", draft_path, dest_path]
    print(f"Executando validador: {' '.join(cmd)}")
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    
    print(res.stdout)
    if res.stderr:
        print("STDERR:", res.stderr)
        
    if res.returncode != 0:
        raise RuntimeError(f"O validador falhou com código de saída {res.returncode}")
        
    print(f"\n[SUCESSO] Capítulo 46 validado e salvo com sucesso em {dest_path}!")

if __name__ == "__main__":
    validar_e_gerar()

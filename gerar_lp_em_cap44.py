# -*- coding: utf-8 -*-


"""


Script Gerador da Lista de Exercícios - Língua Portuguesa - Ensino Médio


Capítulo 44: O Romantismo no Brasil: A Poesia e as Três Gerações (Nacionalista, Ultrarromântica e Condoreira)


Objeto de Conhecimento: O Romantismo no Brasil: A Poesia e as Três Gerações (Nacionalista, Ultrarromântica e Condoreira)


E-book Fonte: em-lp-c44-obj1-poesia-romantica-nacionalismo-mal-seculo-condoreira.md


Total: 60 questões atômicas (20 Básicas, 20 Intermediárias, 20 Difíceis)


Padrão-Ouro Educamob: Gabarito 12 A, 12 B, 12 C, 12 D, 12 E | Zero Blacklist | Zero R$ | Exit Code 0


"""





import subprocess


import re





QUESTOES_RAW = [


    # =========================================================================


    # NÍVEL BÁSICO (Questões 1 a 20)


    # Foco: Identificação direta das três gerações, autores, obras e conceitos centrais.


    # =========================================================================


    {


        "id": "q01",


        "habilidade": "EM13LP01",


        "dificuldade": "basico",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "A publicação inaugural que marca o início oficial do Romantismo no Brasil no ano de 1836 é a obra poética:",


        "alternativas": {


            "a": "'Suspiros Poéticos e Saudades', de Gonçalves de Magalhães.",


            "b": "'Primeiros Cantos', de Gonçalves Dias.",


            "c": "'Lira dos Vinte Anos', de Álvares de Azevedo.",


            "d": "'Espumas Flutuantes', de Castro Alves.",


            "e": "'O Guarani', de José de Alencar."


        },


        "gabarito": "a",


        "resolucao": "Em 1836, Domingos José Gonçalves de Magalhães publicou em Paris o livro 'Suspiros Poéticos e Saudades', considerado tradicionalmente o marco inicial do Romantismo brasileiro."


    },


    {


        "id": "q02",


        "habilidade": "EM13LP01",


        "dificuldade": "basico",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "A 1ª Geração da poesia romântica brasileira caracterizou-se fundamentalmente pela seguinte diretriz temática e estética:",


        "alternativas": {


            "a": "Nacionalismo ufanista, exaltação da natureza tropical e eleição do indígena como herói simbólico da pátria.",


            "b": "Pessimismo mórbido, desejo da morte como fuga existencial e culto à boemia noturna de estudantes.",


            "c": "Luta social pelos direitos da classe operária fabril e denúncia do capitalismo financeiro global.",


            "d": "Rigidez formal parnasiana de sonetos alexandrinos impassíveis dedicados à arte pela arte.",


            "e": "Sátira agressiva contra os governadores coloniais e poetas de salões régios da Bahia."


        },


        "gabarito": "a",


        "resolucao": "A primeira geração romântica teve como meta construir a identidade nacional pós-independência, cantando a grandeza da terra e o indígena como herói autóctone de nobreza moral."


    },


    {


        "id": "q03",


        "habilidade": "EM13LP45",


        "dificuldade": "basico",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "O poeta maranhense consagrado como a voz maior da 1ª Geração romântica, autor de 'Canção do Exílio' e 'I-Juca-Pirama', foi:",


        "alternativas": {


            "a": "Gonçalves Dias.",


            "b": "Álvares de Azevedo.",


            "c": "Castro Alves.",


            "d": "Casimiro de Abreu.",


            "e": "Fagundes Varela."


        },


        "gabarito": "a",


        "resolucao": "Gonçalves Dias (1823-1864) é o poeta fundador da nacionalidade literária brasileira, notabilizado por sua lírica amorosa impecável e por seus poemas indianistas monumentais."


    },


    {


        "id": "q04",


        "habilidade": "EM13LP45",


        "dificuldade": "basico",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "O célebre poema lírico 'Canção do Exílio' ('Minha terra tem palmeiras, / Onde canta o Sabiá...') foi composto por Gonçalves Dias enquanto o autor se encontrava:",


        "alternativas": {


            "a": "Estudando Direito na Universidade de Coimbra, em Portugal, tomado por saudades do Brasil.",


            "b": "Confinado em uma masmorra militar da ilha de Fernando de Noronha sob acusação de sedição.",


            "c": "Navegando em expedição comercial pelo rio Amazonas em busca de borracha nativa.",


            "d": "Preso em cárcere privado na corte real de Madri por ordem do imperador espanhol.",


            "e": "Participando de combates armados nas trincheiras da Guerra do Paraguai no sul."


        },


        "gabarito": "a",


        "resolucao": "Gonçalves Dias escreveu a 'Canção do Exílio' em 1843 em Coimbra; o distanciamento físico da terra natal potencializou a saudade afetiva e a idealização lírica da pátria."


    },


    {


        "id": "q05",


        "habilidade": "EM13LP49",


        "dificuldade": "basico",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "No grandioso poema épico-dramático 'I-Juca-Pirama', o guerreiro da tribo Timbira chora perante seus captores Tupis porque:",


        "alternativas": {


            "a": "Preocupa-se com a sobrevivência desamparada de seu velho pai cego e doente que ficou sozinho na floresta.",


            "b": "Tem medo covarde da dor física e do golpe fatal da clava de sacrifício dos guerreiros rivais.",


            "c": "Deseja negociar o resgate de sua vida mediante a entrega de cavalos e moedas de ouro aos inimigos.",


            "d": "Pretendia fugir das terras brasileiras para casar-se com uma nobre dama da corte francesa.",


            "e": "Havia esquecido as orações católicas que os padres jesuítas lhe ensinaram na aldeia."


        },


        "gabarito": "a",


        "resolucao": "O pranto do herói timbira é filial e nobre: ele não teme a morte em combate, mas angustia-se por deixar seu pai cego desprotegido, o que desencadeia a maldição paterna perante o desonroso choro."


    },


    {


        "id": "q06",


        "habilidade": "EM13LP01",


        "dificuldade": "basico",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "A 2ª Geração da poesia romântica brasileira, influenciada pelo poeta inglês Lord Byron e pelo poeta francês Alfred de Musset, recebeu a denominação de:",


        "alternativas": {


            "a": "Ultrarromântica (ou Geração do Mal-do-Século / Byroniana).",


            "b": "Condoreira (ou Geração Social e Abolicionista).",


            "c": "Indianista (ou Geração Ufanista e Heroica).",


            "d": "Parnasiana (ou Geração da Torre de Marfim).",


            "e": "Concretista (ou Geração da Poesia Visual)."


        },


        "gabarito": "a",


        "resolucao": "A segunda geração mergulhou na introspecção egocêntrica, no tédio existencial, na atração pela morte precoce e na melancolia doentia conhecida como 'mal-do-século'."


    },


    {


        "id": "q07",


        "habilidade": "EM13LP45",


        "dificuldade": "basico",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "O principal representante da 2ª Geração romântica no Brasil, autor do célebre livro de poesias 'Lira dos Vinte Anos' (1853), que faleceu aos vinte anos de tuberculose, foi:",


        "alternativas": {


            "a": "Álvares de Azevedo.",


            "b": "Gonçalves Dias.",


            "c": "Castro Alves.",


            "d": "Sousândrade.",


            "e": "Silva Alvarenga."


        },


        "gabarito": "a",


        "resolucao": "Manuel Antônio Álvares de Azevedo (1831-1852) é o mestre do ultrarromantismo paulista, vivendo com intensidade trágica a boemia acadêmica e o prenúncio da morte jovem."


    },


    {


        "id": "q08",


        "habilidade": "EM13LP45",


        "dificuldade": "basico",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "A estrutura da obra 'Lira dos Vinte Anos', de Álvares de Azevedo, divide-se deliberadamente em duas tonalidades poéticas contrastantes representadas por:",


        "alternativas": {


            "a": "Uma face sentimental e etérea (idealização da mulher pura e desejo da morte) e uma face irônica e cínica (humor, boemia, charuto e zombaria da própria pose romântica).",


            "b": "Uma parte escrita em língua alemã moderna e outra em versos decassílabos gregos antigos.",


            "c": "Um tratado científico de botânica medicinal e uma crônica sobre a economia açucareira.",


            "d": "Poemas de exaltação militar das caravelas e orações litúrgicas para freiras enclausuradas.",


            "e": "Manuais técnicos de contabilidade pública e roteiros turísticos para praias litorâneas."


        },


        "gabarito": "a",


        "resolucao": "O próprio autor definiu a dualidade da 'Lira': a 1ª e a 3ª partes cultivam o idealismo platônico e a melancolia pura; a 2ª parte atua como desmancha-prazeres, expondo o cotidiano rústico da boemia com ironia desmitificadora."


    },


    {


        "id": "q09",


        "habilidade": "EM13LP45",


        "dificuldade": "basico",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "O poeta fluminense da 2ª Geração autor do livro 'As Primaveras' e do célebre poema da saudade infantil 'Meus oito anos' ('Oh! que saudades que tenho / Da aurora da minha vida...') foi:",


        "alternativas": {


            "a": "Casimiro de Abreu.",


            "b": "Álvares de Azevedo.",


            "c": "Fagundes Varela.",


            "d": "Castro Alves.",


            "e": "Junqueira Freire."


        },


        "gabarito": "a",


        "resolucao": "Casimiro de Abreu (1839-1860) alcançou enorme popularidade lírica ao cantar a inocência da infância perdida, o amor ingênuo e a saudade do lar campestre com linguagem simples e musical."


    },


    {


        "id": "q10",


        "habilidade": "EM13LP01",


        "dificuldade": "basico",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "A 3ª Geração da poesia romântica brasileira, inspirada no ideário republicano e na denúncia da escravidão, recebeu o nome de Geração Condoreira devido a qual símbolo:",


        "alternativas": {


            "a": "Ao Condor, a grande ave andina que voa em elevadas altitudes e enxerga os amplos horizontes da liberdade humana.",


            "b": "Ã serpente da floresta que rasteja em silêncio preparando emboscadas venenosas.",


            "c": "Ao falcão de caça domesticado pela aristocracia dos castelos da Idade Média.",


            "d": "Ao papagaio colorido que apenas repete as falas dos marinheiros nas embarcações.",


            "e": "Ao corvo solitário que habita ruínas de cemitérios góticos em noites chuvosas."


        },


        "gabarito": "a",


        "resolucao": "A metáfora do Condor (adotada a partir da obra de Victor Hugo) simboliza a poesia de voo alto, grandíloqua, cósmica e visionária, engajada na luta pela justiça social e pela emancipação política."


    },


    {


        "id": "q11",


        "habilidade": "EM13LP46",


        "dificuldade": "basico",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "O poeta baiano considerado a voz máxima da 3ª Geração romântica e consagrado nacionalmente como 'O Poeta dos Escravos' foi:",


        "alternativas": {


            "a": "Castro Alves.",


            "b": "Gonçalves Dias.",


            "c": "Álvares de Azevedo.",


            "d": "Fagundes Varela.",


            "e": "Sousândrade."


        },


        "gabarito": "a",


        "resolucao": "Antônio Frederico de Castro Alves (1847-1871) dedicou sua lírica inflamada à causa abolicionista e republicana, mobilizando comícios e teatros com poemas de imensa força cívica."


    },


    {


        "id": "q12",


        "habilidade": "EM13LP46",


        "dificuldade": "basico",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "A obra-prima da poesia cívica e abolicionista de Castro Alves, que descreve com tintas trágicas a travessia atlântica dos cativos nos porões dos navios tumbeiros, intitula-se:",


        "alternativas": {


            "a": "'O Navio Negreiro'.",


            "b": "'Vozes d'África'.",


            "c": "'A Cachoeira de Paulo Afonso'.",


            "d": "'Espumas Flutuantes'.",


            "e": "'Os Escravos'."


        },


        "gabarito": "a",


        "resolucao": "'O Navio Negreiro' (1868, integrante do livro 'Os Escravos') é o poema épico-dramático que denuncia a vergonha moral do tráfico de escravizados perante o mar, o céu e a consciência humana."


    },


    {


        "id": "q13",


        "habilidade": "EM13LP46",


        "dificuldade": "basico",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "Nos célebres versos de 'O Navio Negreiro' em que o poeta interpela diretamente a Deus diante dos horrores da escravidão, o tom discursivo caracteriza-se por:\n\n'Era um sonho dantesco... o tombadilho\nQue das luzernas avermelha o brilho,\nEm sangue a se banhar.\nTinir de ferros... estalar de açoite...\nLegiões de homens negros como a noite,\nHorrendos a dançar...'",


        "alternativas": {


            "a": "Indignação profética e oratória grandíloqua que busca sacudir a plateia contra a infâmia da escravidão.",


            "b": "Humor ligeiro e piadas cômicas destinadas a acalmar os ânimos de fazendeiros cafeeiros.",


            "c": "Cálculo matemático sobre as taxas aduaneiras de importação de mercadorias no porto de Santos.",


            "d": "Proposta pacífica de submissão voluntária dos trabalhadores cativos perante os senhores da casa-grande.",


            "e": "Descrição puramente burocrática de contratos comerciais assinados por capitães de caravelas."


        },


        "gabarito": "a",


        "resolucao": "Castro Alves utiliza a estética grandiosa do sublime e do horror ('sonho dantesco') para forçar o leitor a encarar a desumanidade brutal dos navios negreiros, erguendo a poesia como arma de protesto moral."


    },


    {


        "id": "q14",


        "habilidade": "EM13LP45",


        "dificuldade": "basico",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "Diferente da mulher virgem e inalcançável da 2ª Geração, a representação da figura feminina na lírica amorosa de Castro Alves (no livro 'Espumas Flutuantes') caracteriza-se por:",


        "alternativas": {


            "a": "Mulher concreta, sensual, viva e apaixonada, com quem o poeta realiza a plenitude do amor carnal e afetivo.",


            "b": "Uma criatura fantasmagórica que habita túmulos de mármore e só aparece em delírios de febre.",


            "c": "Uma guerreira de armadura de ferro que comanda regimentos armados em guerras imperiais europeias.",


            "d": "Uma santa intocável que passa a vida inteira orando de joelhos em claustros de conventos rurais.",


            "e": "Uma deusa mitológica grega impassível que não responde aos sentimentos dos homens mortais."


        },


        "gabarito": "a",


        "resolucao": "Em Castro Alves, o amor desce do plano etéreo e platônico para o chão dos afetos reais: a amada é mulher de carne, calor e suspiros, coroando uma concepção emancipada do erotismo romântico."


    },


    {


        "id": "q15",


        "habilidade": "EM13LP45",


        "dificuldade": "basico",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "A atitude psicológica do escapismo pela morte, muito comum entre os poetas ultrarromânticos como Álvares de Azevedo, concebia a sepultura como:",


        "alternativas": {


            "a": "O refúgio acolhedor e o sono consolador onde cessariam finalmente todas as dores, angústias e desilusões do mundo real.",


            "b": "A condenação irremediável ao fogo eterno em virtude de pecados graves não confessados.",


            "c": "O início de uma jornada militar com caravelas de conquista nos mares do sul asiático.",


            "d": "A oportunidade para adquirir riquezas financeiras e terras agrícolas em outro planeta.",


            "e": "Um castigo vergonhoso imposto pelos juízes da corte régia contra criminosos comuns."


        },


        "gabarito": "a",


        "resolucao": "Na sensibilidade da 2ª Geração, a morte não apavora; ela é cortejada como mãe gentil e noiva desejada ('Descansa, meu anjo, no sono dos mortos!'), oferecendo a paz definitiva contra o tédio existencial."


    },


    {


        "id": "q16",


        "habilidade": "EM13LP50",


        "dificuldade": "basico",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "Em relação ao indígena idealizado na poesia de Gonçalves Dias, a crítica histórico-literária ressalta que o herói nativo:",


        "alternativas": {


            "a": "Incorporava o código de honra cavalheiresco e as virtudes éticas do herói medieval europeu, funcionando como mito fundador da nacionalidade.",


            "b": "Era uma descrição etnográfica e científica rigorosa e neutra dos hábitos das tribos do Xingu.",


            "c": "Foi retratado como um traidor covarde que entregava as terras aos governadores coloniais.",


            "d": "Representava o trabalhador assalariado das primeiras indústrias têxteis de São Paulo.",


            "e": "Não possuía nenhum valor moral ou ético para a formação da cidadania brasileira pós-independência."


        },


        "gabarito": "a",


        "resolucao": "Como o Brasil não possuía castelos medievais nem cavaleiros andantes como a Europa, os românticos da 1ª Geração projetaram no indígena o protótipo do herói nobre, leal e corajoso da jovem nação."


    },


    {


        "id": "q17",


        "habilidade": "EM13LP45",


        "dificuldade": "basico",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "O poema de Gonçalves Dias intitulado 'Ainda uma Vez â Adeus!' expressa a culminância de sua lírica amorosa autobiográfica, marcada pela dor de:",


        "alternativas": {


            "a": "Um reencontro silencioso e dilacerante com a mulher amada (Ana Amélia Ferreira Vale) que já se encontrava casada com outro homem.",


            "b": "Uma briga comercial entre dois nobres proprietários de fazendas de café na baixada fluminense.",


            "c": "A despedida alegre de marinheiros que partiam em viagem de recreio para as praias do Caribe.",


            "d": "A perda de manuscritos poéticos originais em um incêndio ocorrido na gráfica da universidade.",


            "e": "A comemoração jubilosa do término do curso de Direito com festa nos salões da corte imperial."


        },


        "gabarito": "a",


        "resolucao": "O poema nasceu da dor real: impedido de casar-se com Ana Amélia pelo preconceito social da família da jovem contra sua ascendência mestiça, Gonçalves Dias escreveu versos de insuperável pungência lírica."


    },


    {


        "id": "q18",


        "habilidade": "EM13LP49",


        "dificuldade": "basico",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "No famoso poema 'Marabá', Gonçalves Dias expõe o drama da mulher mestiça (filha de mãe indígena e pai branco) que sofre preconceito porque:",


        "alternativas": {


            "a": "Seus olhos azuis e pele clara são rejeitados pelos guerreiros indígenas da tribo, que a consideram estranha aos padrões nativos.",


            "b": "Ela recusa-se a aprender a nadar nas águas doces dos rios florestais da capitania.",


            "c": "Os chefes guerreiros a obrigam a governar a aldeia como rainha absolutista da floresta.",


            "d": "Ela fugiu da aldeia para tornar-se cantora de ópera nos teatros de cidades europeias.",


            "e": "Sua voz é tão aguda que assusta os pássaros e animais silvestres da mata tropical."


        },


        "gabarito": "a",


        "resolucao": "Em 'Marabá' ('Meus olhos são pretos, a cor da noite, / Mas os teus são azuis como o céu...'), a donzela chora a solidão da mestiçagem: sua beleza não encontra acolhimento na tribo nem na sociedade colonial branca."


    },


    {


        "id": "q19",


        "habilidade": "EM13LP45",


        "dificuldade": "basico",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "No poema 'Ideias Íntimas', presente na face satírica da 'Lira dos Vinte Anos', Álvares de Azevedo choca o leitor tradicional ao quebrar a pose romântica com versos como:\n\n'Eu deixo a vida como deixa o tédio / Do deserto o poento caminheiro... / Mas ai! se eu morro, quem dirá meus versos? / Quem há de me chorar?... Talvez meu cão...'\n\nEssa ironia desmitificadora cumpre a função de:",


        "alternativas": {


            "a": "Rir de si mesmo e da própria afetação dramática dos poetas ultrarromânticos, revelando a futilidade da pose melancólica diante da realidade cotidiana.",


            "b": "Comprovar que o autor sofria de raiva canina contraída por mordidas de animais domésticos.",


            "c": "Proibir que estudantes universitários comprassem animais de estimação em feiras municipais.",


            "d": "Exigir a demissão imediata de todos os professores da Faculdade de Direito de São Paulo.",


            "e": "Celebrar a riqueza acumulada pelos bancos privados em transações com moedas de ouro e prata."


        },


        "gabarito": "a",


        "resolucao": "Álvares de Azevedo foi pioneiro no auto-humor: a segunda parte da 'Lira' expõe os bastidores da boemia (a tosse, o quarto bagunçado, a falta de dinheiro), rindo da teatralidade fúnebre do 'mal-do-século'."


    },


    {


        "id": "q20",


        "habilidade": "EM13LP46",


        "dificuldade": "basico",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "No poema épico e social 'Vozes d'África', de Castro Alves, a personificação do continente africano clama a Deus contra séculos de opressão no célebre verso de abertura:\n\n'Deus do infinito! onde estás que não respondes?! / Em que mundo, em qu'estrela tu t'escondes / Embuçado nos céus?'\n\nA África é retratada na obra como:",


        "alternativas": {


            "a": "A mãe dolorosa e abandonada que chora o rapto e a escravização de seus filhos espalhados pelas Américas.",


            "b": "Uma terra desértica sem rios ou vegetação incapaz de sustentar a vida de seres humanos e animais.",


            "c": "Um império naval vitorioso que conquistou o comércio marítimo do oceano Atlântico norte.",


            "d": "Uma corporação mercantil holandesa que controlava a cobrança de tributos nas feitorias da Ásia.",


            "e": "Um panteão mítico habitado exclusivamente por divindades da antiga civilização do Egito faraônico."


        },


        "gabarito": "a",


        "resolucao": "Castro Alves dá voz e dignidade épica à África, corporificada como a 'mártir do universo' que ergue as mãos aos céus exigindo justiça contra a barbárie do tráfico negreiro internacional."


    },





    # =========================================================================


    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40)


    # Foco: Aplicação, comparação entre as 3 gerações, métrica e conexões históricas.


    # =========================================================================


    {


        "id": "q21",


        "habilidade": "EM13LP02",


        "dificuldade": "intermediario",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "Ao comparar os projetos estéticos das três gerações românticas brasileiras, percebe-se um movimento dialético marcante que se desenvolve na seguinte trajetória:",


        "alternativas": {


            "a": "Da afirmação da identidade nacional e ufanismo da terra (1ª Geração), passando pelo retraimento intimista, doentio e individualista (2ª Geração), até a explosão do engajamento cívico, coletivo e abolicionista na praça pública (3ª Geração).",


            "b": "Da celebração exclusiva da cultura grega clássica para a adoção da poesia concreta visual e sem palavras.",


            "c": "Do pessimismo ateu radical para o misticismo eclesiástico barroco da Contrarreforma católica.",


            "d": "Da literatura puramente burocrática de atas cartorárias para o romance naturalista de patologia urbana.",


            "e": "Da comédia vicentina em redondilhas para o teatro do absurdo com atores mudos e mascarados."


        },


        "gabarito": "a",


        "resolucao": "O Romantismo poético brasileiro realizou um ciclo completo: nasceu com a preocupação cívico-nacionalista do Estado nascente, fechou-se na dor subjetiva dos jovens intelectuais e reabriu-se para as lutas sociais da cidadania."


    },


    {


        "id": "q22",


        "habilidade": "EM13LP45",


        "dificuldade": "intermediario",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "O poema 'I-Juca-Pirama', de Gonçalves Dias, é consagrado como uma das maiores realizações da métrica em língua portuguesa. Essa proeza formal deve-se ao fato de que:",


        "alternativas": {


            "a": "O autor utiliza diferentes metros e esquemas rítmicos para cada um dos dez cantos, fazendo com que o ritmo dos versos imite a marcha dos guerreiros, a tensão da prece, o rufar dos tambores e o combate físico.",


            "b": "O texto foi integralmente redigido em versos alexandrinos franceses sem qualquer variação de ritmo.",


            "c": "O poema elimina completamente as rimas e a métrica regular para adotar o verso livre modernista.",


            "d": "A obra adota a estrofação rígida em tercetos encadeados herdada da Divina Comédia de Dante.",


            "e": "Todos os versos são monossilábicos compostos exclusivamente por palavras proparoxítonas raras."


        },


        "gabarito": "a",


        "resolucao": "Gonçalves Dias orquestrou uma sinfonia métrica: o Canto IV ('Meu canto de morte, / Guerreiros, ouvi...') emprega versos anapésticos velozes que mimetizam a dança ritual dos índios perante a morte iminente."


    },


    {


        "id": "q23",


        "habilidade": "EM13LP45",


        "dificuldade": "intermediario",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "Em 'Lira dos Vinte Anos', no soneto 'Pálida à luz da lâmpada sombria', Álvares de Azevedo descreve a jovem amada nua em seu leito adormecida. A atitude do eu lírico perante a mulher carnal caracteriza-se por:",


        "alternativas": {


            "a": "Contemplação extasiada combinada a uma paralisia temerosa: o poeta treme de desejo, mas recusa-se a tocá-la ou acordá-la, preferindo a fruição platônica do delírio à consumação do ato físico real.",


            "b": "Agressividade física e violência contra a mulher que dormia em seu quarto de descanso.",


            "c": "Desinteresse completo pela beleza da amada, preferindo ler livros de matemática pura na mesa.",


            "d": "A decisão imediata de acordar a donzela para assinar contratos matrimoniais com a presença de juízes.",


            "e": "O espanto apavorado por acreditar que se tratava de uma estátua de mármore clássico de museus."


        },


        "gabarito": "a",


        "resolucao": "A poesia de Álvares de Azevedo vive o drama do pudor adolescente e da repressão vitoriana: o desejo sexual arde na imaginação noturna, mas a consumação real é evitada pelo medo da impureza ou do desengano carnal."


    },


    {


        "id": "q24",


        "habilidade": "EM13LP46",


        "dificuldade": "intermediario",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "No Canto V de 'O Navio Negreiro', Castro Alves denuncia a hipocrisia de ver a bandeira do Império do Brasil tremulando sobre o mastro de uma embarcação que transportava cativos aprisionados:\n\n'Auriverde pendão de minha terra,\nQue a brisa do Brasil beija e balança,\nEstandarte que a luz do sol encerra,\nE as promessas divinas da esperança...\nAntes te houvessem roto na batalha,\nQue servires a um povo de mortalha!'\n\nEssa apóstrofe patriótica indignada fundamenta-se no princípio de que:",


        "alternativas": {


            "a": "A escravidão representava uma vergonha moral insuportável e uma mancha infamante na soberania e no símbolo maior da dignidade nacional do Brasil.",


            "b": "A bandeira brasileira deveria ser substituída pelo estandarte militar da coroa monárquica de Espanha.",


            "c": "O imperador D. Pedro II deveria ser destronado para permitir a invasão pacífica de tropas da Inglaterra.",


            "d": "A navegação marítima comercial deveria ser banida de todos os portos do oceano Atlântico sul.",


            "e": "Os marinheiros das caravelas mercantes deveriam ser promovidos a ministros da corte imperial no Rio."


        },


        "gabarito": "a",


        "resolucao": "Castro Alves golpeia o orgulho patriótico da elite: o pavilhão nacional ('auriverde pendão'), símbolo da pátria livre, é corrompido ao abrigar o comércio infame de vidas humanas, cobrindo o país de vergonha internacional."


    },


    {


        "id": "q25",


        "habilidade": "EM13LP50",


        "dificuldade": "intermediario",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "A 'Canção do Exílio', de Gonçalves Dias, tornou-se o texto mais parodiado, glosado e intertextualizado de toda a história da literatura brasileira. Entre as célebres releituras modernistas do século XX, destaca-se o poema 'Canto de Regresso à Pátria', de Oswald de Andrade, que:",


        "alternativas": {


            "a": "Subverte o ufanismo ingênuo da terra paradisíaca com humor mordaz e concisão modernista, afirmando que 'Minha terra tem palmares / onde gorjeia o mar'.",


            "b": "Traduz o poema original integralmente para o idioma japonês clássico sem alterar o ritmo lírico.",


            "c": "Exige a proibição da leitura de Gonçalves Dias em todos os colégios e universidades do Brasil.",


            "d": "Nega a existência de palmeiras e pássaros canoros em qualquer região do território nacional.",


            "e": "Propõe a queima de todos os livros impressos no século XIX em praças públicas de capitais."


        },


        "gabarito": "a",


        "resolucao": "Oswald de Andrade homenageia e desmonta criticamente o topos ufanista de Gonçalves Dias: troca 'palmeiras' por 'palmares' (quilombo da liberdade negra), agregando densidade histórica e humor Pau-Brasil ao poema matriz."


    },


    {


        "id": "q26",


        "habilidade": "EM13LP45",


        "dificuldade": "intermediario",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "Ao analisar a narrativa fantástico e gótico 'Noite na Taverna' (1855), obra em prosa de Álvares de Azevedo, a crítica literária destaca que a narrativa explora:",


        "alternativas": {


            "a": "A atmosfera sombria do ultra-romantismo byroniano, em que jovens boêmios reúnem-se para narrar relatos estarrecedores de canibalismo, necrofilia, incesto, fratricídio e desespero moral.",


            "b": "A descrição detalhada da culinária tradicional caipira do interior do estado de São Paulo.",


            "c": "A apologia irrestrita do catecismo católico e a defesa da vida monástica em mosteiros.",


            "d": "A comemoração patriótica das vitórias do exército brasileiro contra piratas estrangeiros.",


            "e": "Um relatório científico sobre novas técnicas de iluminação pública com lâmpadas elétricas."


        },


        "gabarito": "a",


        "resolucao": "Álvares de Azevedo transplanta para a prosa o terror gótico de Hoffmann e Poe: na taverna nebulosa, personagens como Solfieri e Bertram relatam crimes inconfessáveis, desvelando o fascínio romântico pelas fronteiras do abismo moral."


    },


    {


        "id": "q27",


        "habilidade": "EM13LP46",


        "dificuldade": "intermediario",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "No poema lírico-narrativo 'A Cachoeira de Paulo Afonso' (1876), de Castro Alves, o drama do romance entre os escravizados Lucas e Maria culmina em tragédia provocada por:",


        "alternativas": {


            "a": "A violência sexual cometida pelo feitor ou senhor de engenho contra a jovem cativa Maria, levando os amantes ao suicídio desesperado nas águas caudalosas da cachoeira do rio São Francisco.",


            "b": "O naufrágio acidental de uma balsa de madeira durante um temporal de verão no sertão baiano.",


            "c": "A decisão voluntária do casal de abandonar o trabalho rural para fundar uma gráfica em Salvador.",


            "d": "A prisão injusta de Lucas sob acusação de roubar diamantes das minas da Chapada Diamantina.",


            "e": "A recusa da família da moça em aceitar o noivo por considerá-lo pobre e desprovido de terras."


        },


        "gabarito": "a",


        "resolucao": "Castro Alves expõe a vulnerabilidade absoluta da mulher escravizada perante a tirania do senhor de engenho; o salto mortal dos amantes no abismo da cachoeira converte-se em protesto cósmico contra a infâmia escravocrata."


    },


    {


        "id": "q28",


        "habilidade": "EM13LP45",


        "dificuldade": "intermediario",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "Em 'Lira dos Vinte Anos', no célebre poema 'Soneto: Se eu morresse amanhã', o eu lírico enumera as dores e saudades que deixaria no mundo terreno:\n\n'Se eu morresse amanhã, viria ao menos / Fechar meus olhos minha triste mãe;\nMinha irmã, derramando as tranças louras, / O pranto em meu cadáver soluçara...'\n\nA chave emocional desse poema estrutura-se em:",


        "alternativas": {


            "a": "Uma dolorosa nostalgia preventiva e melancólica, na qual a morte precoce é antecipada não com pavor horrível, mas com doce comoção pelos laços de afeto familiar e pelas esperanças que deixariam de florescer.",


            "b": "Um protesto furioso contra os médicos da época por não descobrirem antibióticos para a tuberculose.",


            "c": "O alívio cínico de quem não precisará mais pagar dívidas atrasadas contraídas em pensões estudantis.",


            "d": "A convocação dos amigos da faculdade para realizarem uma festa ruidosa com queima de fogos no velório.",


            "e": "A promessa solene de retornar como fantasma vingativo para perseguir os inimigos da faculdade."


        },


        "gabarito": "a",


        "resolucao": "Álvares de Azevedo constrói uma elegia tocante: a morte anunciada pela fraqueza física é filtrada pelo afeto filial; a doçura da despedida materna e o pranto da irmã atenuam a solidão da sepultura com piedade pura."


    },


    {


        "id": "q29",


        "habilidade": "EM13LP50",


        "dificuldade": "intermediario",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "Sobre a trajetória do poeta maranhense Joaquim de Sousândrade (1832-1902), que viveu longo exílio em Nova York e compôs a monumental epopeia 'O Guesa', a crítica contemporânea reconhece sua obra como:",


        "alternativas": {


            "a": "Uma criação de espantosa modernidade e vanguarda estética, antecipando procedimentos da poesia do século XX ao narrar o ritual do sacrifício indígena entrelaçado ao delírio capitalista da Bolsa de Nova York ('O Inferno de Wall Street').",


            "b": "Uma imitação servil e atrasada das cantigas medievais de amor galego-portuguesas em redondilhas.",


            "c": "Uma coletânea de anedotas cômicas sobre a vida burocrática dos funcionários do Ministério da Fazenda.",


            "d": "Um manual técnico de contabilidade financeira para banqueiros norte-americanos da era vitoriana.",


            "e": "Uma tradução literal de versículos bíblicos latinos sem qualquer conexão com a literatura brasileira."


        },


        "gabarito": "a",


        "resolucao": "Esquecido em sua época, Sousândrade foi resgatado pelos poetas concretistas nos anos 1960: o Canto II d'O Guesa rompe com a linguagem linear e mistura colagem, polifonia e sátira demolidora contra a voracidade do capitalismo financeiro global."


    },


    {


        "id": "q30",


        "habilidade": "EM13LP45",


        "dificuldade": "intermediario",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "No poema 'O Canto do Piaga', Gonçalves Dias utiliza a figura do sacerdote e profeta indígena (o Piaga) para antecipar a tragédia da colonização. A visão profética do Piaga adverte a tribo sobre:",


        "alternativas": {


            "a": "A chegada iminente dos homens brancos nas caravelas oceânicas, portadores de destruição, armas de fogo, escravidão e aniquilamento dos povos e deuses nativos da floresta.",


            "b": "O início de uma era de paz e fraternidade eterna garantida por acordos diplomáticos com a corte europeia.",


            "c": "A descoberta de curas milagrosas para todas as doenças tropicais trazidas por médicos estrangeiros.",


            "d": "A transformação pacífica de todas as matas virgens em plantações de trigo sem derrubada de árvores.",


            "e": "A vitória total dos povos indígenas sobre todas as armadas da Europa com conquista de Lisboa."


        },


        "gabarito": "a",


        "resolucao": "Em 'O Canto do Piaga', Gonçalves Dias dá voz ao pressentimento trágico do xamã: 'Ã guerreiros da taba sagrada! / Têm monstros no mar! / Vêm ferros, vêm cruzes, vêm mortes / A terra assolar!'. O poema desconstrói o ufanismo ingênuo, registrando o luto antecipado da conquista."


    },


    {


        "id": "q31",


        "habilidade": "EM13LP46",


        "dificuldade": "intermediario",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "A poesia condoreira de Castro Alves foi pensada prioritariamente para qual espaço de circulação e recepção social em sua época?",


        "alternativas": {


            "a": "A tribuna pública, o palanque cívico e o palco dos teatros iluminados, onde os poemas eram declamados em voz alta com gestualidade oratória para inflamar multidões de estudantes e cidadãos.",


            "b": "O confessionário silencioso de conventos fechados de ordens religiosas beneditinas.",


            "c": "Os gabinetes ministeriais secretos para leitura privada de conselheiros do imperador.",


            "d": "As salas de aula infantis dedicadas exclusivamente à alfabetização de crianças pequenas.",


            "e": "Os arquivos diplomáticos da embaixada de Portugal no Rio de Janeiro sem acesso público."


        },


        "gabarito": "a",


        "resolucao": "Castro Alves foi o grande orador das multidões: seus versos nasceram para a declamação vibrante na Faculdade de Direito de São Paulo e no Teatro São João da Bahia, utilizando a palavra poética como força política de agitação democrática."


    },


    {


        "id": "q32",


        "habilidade": "EM13LP45",


        "dificuldade": "intermediario",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "Em 'Lira dos Vinte Anos', no famoso poema 'Namoro a Cavalo', Álvares de Azevedo constrói uma cena cômica de flerte amoroso que termina de modo caricato quando:",


        "alternativas": {


            "a": "O cavalo do jovem galante tropeça em uma poça de lama, fazendo o cavaleiro cair desajeitadamente na frente da janela da moça amada, destruindo a sua pose romântica no barro.",


            "b": "O cavaleiro desafia o pai da donzela para um duelo de espadas de prata e vence a disputa.",


            "c": "A jovem apaixonada salta da janela para o lombo do animal e ambos fogem para se casarem na França.",


            "d": "O animal sai voando pelos céus noturnos como o cavalo alado Pégaso da mitologia clássica.",


            "e": "O pretendente é preso pela guarda municipal por excesso de velocidade na avenida principal."


        },


        "gabarito": "a",


        "resolucao": "O poema é exemplar da faceta irônica do autor: o jovem tenta impressionar a donzela na janela montado em seu cavalo, mas a queda ridícula na lama estraçalha o heroísmo postiço, coroando o triunfo da troça cotidiana."


    },


    {


        "id": "q33",


        "habilidade": "EM13LP46",


        "dificuldade": "intermediario",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "No poema 'O Laço de Fita', de Castro Alves, a transfiguração de um simples objeto material em símbolo amoroso revela a seguinte característica de sua lírica amorosa:",


        "alternativas": {


            "a": "A capacidade de carregar um detalhe do vestuário feminino de intensa sensualidade e afetividade vibrante, associando o laço que prende os cabelos ao vínculo passional que une os corações dos amantes.",


            "b": "A denúncia das péssimas condições de trabalho em indústrias têxteis de confecção de fitas de cetim.",


            "c": "O pedido de devolução de joias e presentes caros após o rompimento formal de um noivado civil.",


            "d": "A condenação moral do uso de adornos e enfeites por considerá-los pecados de vaidade mundana.",


            "e": "A transformação mágica da fita de seda em uma serpente venenosa que ataca os dançarinos no salão."


        },


        "gabarito": "a",


        "resolucao": "Em 'O Laço de Fita', Castro Alves exibe a graça e o encanto do amor terreno: a fita vermelha nos cabelos da mulher torna-se o talismã do desejo e da comunhão sensível, longe da melancolia fúnebre da geração anterior."


    },


    {


        "id": "q34",


        "habilidade": "EM13LP50",


        "dificuldade": "intermediario",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "Quanto à produção do poeta baiano Junqueira Freire (1832-1855), autor de 'Inspirações do Claustro', a singularidade de sua produção ultrarromântica funda-se no fato de que:",


        "alternativas": {


            "a": "Expressou a tortura psicológica e o arrependimento angustiado de ter ingressado jovem em um mosteiro beneditino, vivenciando o celibato forçado e o claustro como prisões intoleráveis que sufocavam seus desejos vitais.",


            "b": "Defendeu a expansão das ordens religiosas monásticas como a única salvação moral para a juventude brasileira.",


            "c": "Compôs hinos de guerra patrióticos para a comemoração de vitórias navais no oceano Pacífico sul.",


            "d": "Dedicou-se exclusivamente à redação de manuais didáticos de catequese para povos indígenas amazônicos.",


            "e": "Tornou-se o primeiro bispo católico a fundar uma universidade laica de ciências exatas na Bahia."


        },


        "gabarito": "a",


        "resolucao": "Junqueira Freire viveu o drama do enclausuramento involuntário: seus versos traduzem o conflito dilacerante entre a vocação religiosa frustrada e a pulsação da carne reprimida pelas grades do mosteiro, culminando na secularização antes de sua morte precoce."


    },


    {


        "id": "q35",


        "habilidade": "EM13LP45",


        "dificuldade": "intermediario",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "O poema 'Leito de Folhas Verdes', de Gonçalves Dias, expressa a voz de uma jovem indígena enamorada (Jatita) que aguarda o amado na floresta:\n\n'Por que tardas, Jatir que tanto a custa / Ã voz do meu amor moves teus passos?\nDa noite a vagem já correu silente... / Já me canso de esperar nos meus braços.'\n\nEssa composição atesta o domínio do autor sobre qual gênero lírico tradicional:",


        "alternativas": {


            "a": "A lírica sentimental feminina, que atualiza com notável sensibilidade a matriz da cantiga de amigo medieval em cenário de natureza brasileira acolhedora.",


            "b": "A poesia satírica agressiva que difama governadores coloniais com trocadilhos vulgares.",


            "c": "O poema épico marcial em oitava rima decassílaba celebrando canhões de artilharia pesada.",


            "d": "A crônica histórica em prosa sobre a administração financeira das capitanias hereditárias.",


            "e": "O tratado filosófico em latim clássico debatendo a teoria do heliocentrismo copernicano."


        },


        "gabarito": "a",


        "resolucao": "Gonçalves Dias recria com maestria a atmosfera da cantiga de amigo: o eu lírico feminino expressa a angústia da espera amorosa na relva, dialogando com as sombras e os sons da mata tropical em ritmo de doce musicalidade."


    },


    {


        "id": "q36",


        "habilidade": "EM13LP46",


        "dificuldade": "intermediario",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "No Canto VI de 'O Navio Negreiro', Castro Alves invoca heróis e nações libertárias do passado para confrontá-los com a cumplicidade do Brasil escravocrata:\n\n'Senhor Deus dos desgraçados! / Dizei-me vós, Senhor Deus!\nSe é loucura... se é verdade / Tanto horror perante os céus?!\nÃ mar, por que não apagas / Co'a esponja de tuas vagas / De teu manto este borrão?...'\n\nA interrogação dirigida ao mar tem a função poética de:",


        "alternativas": {


            "a": "Exigir uma reação cósmica e moral da própria natureza para que as águas lavem e purifiquem a infâmia do crime da escravidão cometido sobre a superfície do oceano.",


            "b": "Avisar aos pescadores de baleias sobre a aproximação de tempestades e ventos fortes na costa.",


            "c": "Pedir permissão aos deuses pagãos gregos para que os navios mercantes viajassem em segurança.",


            "d": "Agradecer aos marinheiros por terem transportado mercadorias de luxo para a corte imperial do Rio.",


            "e": "Explicar as leis físicas de empuxo hidrostático formuladas pelo cientista grego Arquimedes."


        },


        "gabarito": "a",


        "resolucao": "A poesia condoreira opera em escala cósmica: perante o silêncio complacente dos homens e o atraso das leis, o poeta interpela o mar sagrado; a mancha de sangue sobre as águas exige a limpeza cósmica da indignação ética."


    },


    {


        "id": "q37",


        "habilidade": "EM13LP45",


        "dificuldade": "intermediario",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "Sobre a lírica do poeta paulista Fagundes Varela (1841-1875), que fez a transição entre a 2ª e a 3ª gerações românticas, sua obra-prima 'Cântico do Calvário' (integrante do livro 'Cantos e Fantasias') foi inspirada por qual tragédia biográfica:",


        "alternativas": {


            "a": "A morte prematura e dolorosa de seu filho pequeno Emiliano, ainda nos primeiros meses de vida.",


            "b": "O naufrágio da embarcação em que viajavam seus pais e irmãos durante uma travessia atlântica.",


            "c": "A condenação do poeta à prisão perpétua por envolvimento em conspirações armadas republicanas.",


            "d": "A perda da visão em virtude de febres tropicais contraídas nas matas do interior paulista.",


            "e": "A queima acidental de sua biblioteca particular com mais de dez mil livros clássicos em Lisboa."


        },


        "gabarito": "a",


        "resolucao": "'Cântico do Calvário' é uma das mais dilaceradas elegias paternas da língua portuguesa: Varela chora o bebê morto ('Eras na vida a pomba predileta / Que sobre um mar de angústias conduzia / O ramo da esperança...'), elevando a dor do luto familiar a uma pungente prece humana."


    },


    {


        "id": "q38",


        "habilidade": "EM13LP50",


        "dificuldade": "intermediario",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "A teoria do 'Volksgeist' (espírito do povo), formulada pelo filósofo alemão Johann Gottfried von Herder, exerceu decisiva influência sobre a 1ª Geração romântica brasileira ao preconizar que:",


        "alternativas": {


            "a": "Cada nação possui uma alma única, singular e autêntica expressa em sua língua, folclore, paisagens e mitos originários, cabendo aos poetas resgatar essa essência contra a imitação de modelos estrangeiros.",


            "b": "Todas as literaturas do mundo devem submeter-se às regras de gramática estabelecidas pela corte francesa.",


            "c": "A literatura deve abandonar a escrita alfabética em favor da pintura exclusiva de murais coloridos.",


            "d": "Os povos colonizados não possuem capacidade intelectual para produzirem obras de mérito artístico.",


            "e": "A humanidade deve extinguir as fronteiras nacionais para adotar uma moeda global única sem bancos."


        },


        "gabarito": "a",


        "resolucao": "O Romantismo herdou de Herder o imperativo da originalidade nacional: os poetas brasileiros de 1836 voltaram-se para as lendas tupis e para a selva tropical para descobrir o 'Volksgeist' brasileiro, emancipando as letras do jugo neoclássico português."


    },


    {


        "id": "q39",


        "habilidade": "EM13LP45",


        "dificuldade": "intermediario",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "Em 'Lira dos Vinte Anos', no soneto 'Mocidade e Morte', Álvares de Azevedo expressa a dor de ver a vida extinguir-se no alvorecer dos vinte anos. A queixa central do poeta funda-se no fato de que:",


        "alternativas": {


            "a": "Morre jovem sem ter provado a doçura dos beijos de amor e sem ter alcançado a glória de seus sonhos poéticos, deixando a taça da existência esvaziada antes da festa começar.",


            "b": "Precisava pagar dívidas financeiras astronômicas contraídas na compra de caravelas comerciais.",


            "c": "O imperador do Brasil havia revogado seu diploma universitário de bacharel em Direito.",


            "d": "A rainha da Inglaterra havia proibido a circulação de livros poéticos escritos em língua portuguesa.",


            "e": "Os amigos da faculdade haviam abandonado a vida boêmia para se dedicarem à oração em conventos."


        },


        "gabarito": "a",


        "resolucao": "Álvares de Azevedo chora a ceifa precoce da juventude: 'Oh! eu quero viver, beber perfumes / Na flor silvestre que embalsama a tarde... / Morrer quando este mundo é tão belo!'. O choque entre a vontade de viver e a fragilidade do pulmão tísico é o cerne de sua tragédia lírica."


    },


    {


        "id": "q40",


        "habilidade": "EM13LP46",


        "dificuldade": "intermediario",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "No famoso poema 'Tragédia no Lar', presente no livro 'Os Escravos', Castro Alves descreve a destruição de uma família de cativos vendidos separadamente pelo senhor de terras. Essa denúncia poética expõe:",


        "alternativas": {


            "a": "A crueldade desumanizadora da escravidão, que violava os laços sagrados da maternidade e do casamento, tratando seres humanos como mercadorias descartáveis em leilões comerciais.",


            "b": "O enriquecimento rápido de trabalhadores que compravam pequenas fazendas de café na baixada fluminense.",


            "c": "A harmonia pacífica e o carinho paternal com que os senhores de engenho tratavam as crianças nas senzalas.",


            "d": "A fundação de associações beneficentes que custeavam viagens de navio para a Europa a famílias pobres.",


            "e": "A celebração cívica do cumprimento estrito das leis de proteção trabalhista do império brasileiro."


        },


        "gabarito": "a",


        "resolucao": "Castro Alves desce ao detalhe do sofrimento doméstico: arrancar o filho dos braços da mãe escravizada para vendê-lo a fazendas distantes expõe a imoralidade do cativeiro, mobilizando a empatia indignada da sociedade leitora do século XIX."


    },





    # =========================================================================


    # NÍVEL DIFÍCIL (Questões 41 a 60)


    # Foco: Resoluções em duas etapas lógicas (- **Etapa 1:** e - **Etapa 2:**),


    # análise textual aprofundada, crítica pós-colonial e tensões ideológicas.


    # =========================================================================


    {


        "id": "q41",


        "habilidade": "EM13LP45",


        "dificuldade": "dificil",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "Analise a tessitura poética do Canto X de 'I-Juca-Pirama', no qual o velho pai cego reconhece a bravura recuperada de seu filho nos gritos apavorados dos inimigos Tupis:\n\n'Um grito de guerra / Ouviram soar!\nTu choraste em presença da morte;\nNa presença de estranhos choraste,\nNão descende o cobarde do forte... / Mas não! Tu és forte, meu filho!\nTu és o guerreiro da taba sagrada!\nÃs bravo, és valente na guerra!'\n\nSob o ponto de vista da tragédia e do mito heroico romântico, a reconciliação entre pai e filho só se torna possível porque:",


        "alternativas": {


            "a": "O herói recupera a sua honra guerreira através do sacrifício e do combate sangrento furioso contra a tribo inimiga inteira, resgatando a linhagem moral dos Timbiras e redimindo a vergonha anterior do choro filial pela prova máxima da coragem até a morte.",


            "b": "O filho entrega um baú cheio de moedas de prata e ouro ao cacique dos Tupis para comprar a liberdade do pai.",


            "c": "Os sacerdotes jesuítas interferem armados de mosquetes e obrigam as duas tribos a assinarem um tratado pacífico.",


            "d": "O pai cego descobre que o guerreiro aprisionado não era seu filho de sangue, mas um soldado estrangeiro mercenário.",


            "e": "Os guerreiros tupis decidem perdoar o prisioneiro por considerarem a caça humana uma prática proibida pela corte régia."


        },


        "gabarito": "a",


        "resolucao": "- **Etapa 1:** Analisar o código ético guerreiro da obra: para o povo Timbira mítico de Gonçalves Dias, a honra é o valor supremo inegociável; o pranto perante o inimigo equivalia à degradação absoluta da memória dos ancestrais ('Não descende o cobarde do forte').\n- **Etapa 2:** Interpretar a catarse e a redenção: ao ouvir o filho investir sozinho contra a aldeia tupi em fúria sobre-humana, arrancando dos inimigos o brado de espanto ('Basta, guerreiro ilustre!'), o pai cego reconhece pelo som das armas e dos corpos tombados a grandeza de sua raça; a maldição converte-se em benção e orgulho perante o sangue derramado."


    },


    {


        "id": "q42",


        "habilidade": "EM13LP45",


        "dificuldade": "dificil",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "No prefácio à segunda parte da 'Lira dos Vinte Anos', Álvares de Azevedo elabora uma reflexão crítica de extrema lucidez metalinguística sobre a sua própria criação:\n\n'A primeira parte desta obra é a poesia da noite, do sonho e da virgem pura; a segunda é a poesia da terra, do dia, do charuto e da risada cínica... O leitor achará aqui a cisão do homem moderno, que chora como criança de noite e zomba de si mesmo como velho de dia.'\n\nEssa teorização sobre a 'poesia da terra' antecipa a seguinte ruptura estética no interior do Romantismo brasileiro:",


        "alternativas": {


            "a": "A superação do idealismo ingênuo através da autoironia e do grotesque, admitindo a prosaico do cotidiano e a fratura psicológica do sujeito moderno, que não consegue mais acreditar cegamente na harmonia de suas próprias ilusões poéticas.",


            "b": "A adoção dos manifestos comunistas operários de Karl Marx para liderar greves fabris na cidade de São Paulo.",


            "c": "O retorno voluntário às regras clássicas da poética de Aristóteles e aos sonetos decassílabos de Camões.",


            "d": "A proibição de que jovens universitários consumissem café e tabaco durante as madrugadas de estudo acadêmico.",


            "e": "A renúncia definitiva à escrita da literatura em língua portuguesa em favor da adoção do idioma inglês britânico."


        },


        "gabarito": "a",


        "resolucao": "- **Etapa 1:** Desconstruir o mito do ultrarromântico tolo: Álvares de Azevedo não era vítima passiva do 'mal-do-século'; possuía aguda consciência crítica de que a melancolia pura tornava-se ridícula e teatral quando levada ao exagero sem humor.\n- **Etapa 2:** Analisar a dualidade moderna (byroniana): ao justapor a donzela etérea da 1ª parte à lavadeira rústica e ao copo de cerveja da 2ª parte, o poeta inaugura a dialética da autoironia na literatura brasileira, antecipando o humor corrosivo que Machado de Assis levaria à perfeição no Realismo."


    },


    {


        "id": "q43",


        "habilidade": "EM13LP46",


        "dificuldade": "dificil",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "No Canto IV de 'O Navio Negreiro', Castro Alves descreve a cena dantesca do porão com uma ferocidade imagética de tintas quase expressionistas:\n\n'Era um sonho dantesco... o tombadilho\nQue das luzernas avermelha o brilho,\nEm sangue a se banhar.\nTinir de ferros... estalar de açoite...\nLegiões de homens negros como a noite,\nHorrendos a dançar...\nMulheres com as filhas nos braços,\nPresas em mil pedaços,\nLoucas a gargalhar...'\n\nA eficácia dessa cena fundamenta-se no procedimento estético de:",


        "alternativas": {


            "a": "Apresentar a degradação humana levada ao limite do delírio carnavalesco e macabro, transformando o suplício físico dos corpos açoitados em uma dança forçada de pesadelo que escancara a perversidade sádica dos algozes e a desumanização absoluta do tráfico negreiro.",


            "b": "Fazer um elogio musical às festas folclóricas comemoradas pacificamente nos conveses de caravelas comerciais.",


            "c": "Descrever com frieza contábil os valores pagos pela tripulação nas taxas de seguro marítimo de carga viva.",


            "d": "Provar que os marinheiros portugueses cuidavam com carinho maternal da saúde física de todas as crianças cativas.",


            "e": "Convidar os leitores aristocratas a investirem suas heranças na compra de ações de companhias de navegação transatlântica."


        },


        "gabarito": "a",


        "resolucao": "- **Etapa 1:** Analisar a inversão diabólica da dança: para evitar que os escravizados morressem de escorbuto ou atrofia muscular nos porões infectos, os marinheiros forçavam-nos a pular no convés sob chibatadas; Castro Alves converte esse fato histórico na mais aterradora dança macabra da poesia universal.\n- **Etapa 2:** Integrar o horror à função mobilizadora: as mães enlouquecidas, o sangue pisado na madeira e o tinir dos ferros produzem o choque moral deliberado; o poema destrói qualquer possibilidade de neutralidade ou indiferença do leitor perante o crime da escravatura."


    },


    {


        "id": "q44",


        "habilidade": "EM13LP50",


        "dificuldade": "dificil",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "A representação da natureza brasileira na 'Canção do Exílio' (1843), de Gonçalves Dias, opera como uma construção discursiva ideológica e simbólica. Sob a ótica da crítica literária contemporânea, essa construção caracteriza-se por:",


        "alternativas": {


            "a": "Construir um espaço mítico de pureza edênica desprovido de contradições sociais concretas (como a escravidão e o latifúndio), no qual elementos selecionados da fauna e da flora (o sabiá, a palmeira, as flores e o céu estrelado) convertem-se em emblemas ufanistas e harmoniosos da pátria nascente.",


            "b": "Uma denúncia contundente contra a queima de florestas e a poluição química provocada por indústrias fabris modernas.",


            "c": "A descrição detalhada da seca do sertão nordestino e da miséria econômica das populações retirantes.",


            "d": "A apologia irrestrita do império colonial português e a celebração da submissão pacífica do Brasil a Lisboa.",


            "e": "Um inventário botânico e agronômico minucioso destinado à exportação de mudas de palmito para a Europa."


        },


        "gabarito": "a",


        "resolucao": "- **Etapa 1:** Reconhecer a seletividade mítica da 1ª Geração: a 'Canção do Exílio' não pretendia ser espelho sociológico do Brasil real de 1843 (marcado pelo cativeiro de milhões de negros e revoltas regenciais sangrentas); sua função era fundar o mito afetivo da terra incomparável ('Nossos bosques têm mais vida, / Nossa vida mais amores').\n- **Etapa 2:** Avaliar a potência do símbolo: ao sintetizar o país em dois signos puros (a palmeira altiva e o sabiá canoro), Gonçalves Dias forjou uma matriz lírica tão poderosa que foi incorporada à letra do Hino Nacional Brasileiro, consolidando o topos da pátria como jardim abençoado por Deus."


    },


    {


        "id": "q45",


        "habilidade": "EM13LP45",


        "dificuldade": "dificil",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "Leia atentamente os versos do poema 'Meu Sonho', de Álvares de Azevedo:\n\n'Cavaleiro das armas escuras,\nOnde vais pelas trevas impuras\nCom a espada sanguenta na mão?\nPor que tremes?... Na noite sombria\nQuem te segue na curva e bravia\nSolidão?'\n\nA atmosfera construída nessa estrofe exemplifica de forma cabal a influência no ultrarromantismo brasileiro da vertente do:",


        "alternativas": {


            "a": "Gótico e fantástico de matriz byroniana e germânica, marcado por cavaleiros errantes sombrios, florestas tenebrosas, espectros noturnos e a personificação do medo interior da culpa e da perdição existencial.",


            "b": "Realismo documental que analisa cientificamente a patologia biológica e a hereditariedade física das famílias operárias.",


            "c": "Bucolismo pacífico árcade que descreve pastores tranquilos tocando flautas de cana ao lado de riachos cristalinos.",


            "d": "Nacionalismo cívico militar que glorifica as armas de fogo do exército brasileiro em batalhas de independência.",


            "e": "Futurismo das vanguardas modernas que canta a velocidade dos automóveis e as luzes elétricas de cidades industriais."


        },


        "gabarito": "a",


        "resolucao": "- **Etapa 1:** Identificar o repertório do gótico romântico: as trevas impuras, a espada sanguenta, o cavaleiro misterioso e a solidão bravia compõem a paisagem do terror sobrenatural herdado de Byron, Burger e Goethe.\n- **Etapa 2:** Interpretar a projeção psicológica: para o jovem estudante de São Paulo fechado no quarto tísico, o cavaleiro das armas escuras não é uma figura medieval real, mas a sombra de seus próprios demônios íntimos, dos terrores morais e da tentação pelo proibido."


    },


    {


        "id": "q46",


        "habilidade": "EM13LP46",


        "dificuldade": "dificil",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "No poema 'O Século', Castro Alves assume a voz do poeta-vidente e profeta do progresso moral da humanidade:\n\n'O século é um gigante que caminha!\nArrebenta as montanhas, rasga os mares!\nE o vapor â esse monstro que se aninha\nNas entranhas de ferro dos vulcões â\nLeva aos povos a luz das criações!'\n\nEssa visão otimista e épica da história humana revela a decisiva filiação ideológica da 3ª Geração romântica a qual corrente de pensamento:",


        "alternativas": {


            "a": "Ao humanismo progressista e republicano do século XIX (inspirado em Victor Hugo e no Iluminismo), que acreditava na marcha triunfal da ciência, da imprensa, da liberdade civil e da educação como forças redentoras contra o obscurantismo e a tirania.",


            "b": "Ao pessimismo decadente medieval que pregava o abandono de todas as cidades e o retorno ao feudalismo agrário.",


            "c": "Ã teologia da Contrarreforma católica que condenava a invenção da máquina a vapor como heresia diabólica.",


            "d": "Ao anarquismo violento que defendia a destruição de todas as ferrovias e a extinção de livros e jornais.",


            "e": "Ã defesa da monarquia absolutista e do direito hereditário dos reis de governarem sem constituição escrita."


        },


        "gabarito": "a",


        "resolucao": "- **Etapa 1:** Compreender a ruptura com a 2ª Geração: enquanto Álvares de Azevedo via o mundo como tédio sem esperança e refugiava-se no túmulo, Castro Alves abre as janelas para a modernidade; ele celebra a eletricidade, o telégrafo, a máquina a vapor e o livro como armas da luz.\n- **Etapa 2:** Articular progresso técnico e emancipação humana: para Castro Alves, o século XIX não podia conviver com o anacronismo da escravidão; o vapor que rasga os mares devia levar a liberdade e a justiça para todos os povos do planeta, unindo a técnica à dignidade moral."


    },


    {


        "id": "q47",


        "habilidade": "EM13LP45",


        "dificuldade": "dificil",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "No célebre poema 'Se Se Morre de Amor!', de Gonçalves Dias, o eu lírico debate com paixão e rigor conceitual a natureza dilacerante do sentimento amoroso:\n\n'Se se morre de amor! â Não, não se morre,\nQuando é amor que no peito arde e queima;\nO amor é vida, é graça, é luz, é glória,\nQue a alma transporta a regiões serenas:\nMas se amor é tormento, se é delírio,\nSe é desespero que a alma aniquila...\nAh! então, sim, morre-se de amor!'\n\nA conclusão filosófico-lírica desse poema expressa o paradoxo romântico segundo o qual:",


        "alternativas": {


            "a": "O amor idealizado e correspondido eleva o ser humano à plenitude da vida e da transcendência espiritual, mas a paixão frustrada pela recusa, pelo ciúme ou pela impossibilidade real converte-se em veneno psíquico fatal capaz de destruir a existência biológica do amante.",


            "b": "O sentimento de afeto é uma ilusão biológica passageira que nunca provoca qualquer tipo de sofrimento moral.",


            "c": "Todos os amantes devem cometer suicídio imediatamente após a primeira conversa amorosa.",


            "d": "A razão pura consegue erradicar todos os impulsos afetivos mediante estudos de gramática e matemática.",


            "e": "As leis civis do império proibiam que jovens solteiros declarassem seus sentimentos em versos poéticos."


        },


        "gabarito": "a",


        "resolucao": "- **Etapa 1:** Analisar a dupla face do amor romântico: o poema divide-se em duas definições antagônicas; o amor divino (que vivifica e harmoniza) versus a paixão terrena desmedida (que tortura e desestabiliza a mente).\n- **Etapa 2:** Evidenciar a dialética passional: Gonçalves Dias refuta a tese superficial de que o amor mata sempre; o amor só mata quando perde a sua natureza de luz e torna-se labirinto de desesperança; na experiência romântica, a intensidade extrema do afeto é vizinha perigosa da aniquilação trágica."


    },


    {


        "id": "q48",


        "habilidade": "EM13LP45",


        "dificuldade": "dificil",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "Na análise do conto satírico em verso 'O Poema do Frade', de Álvares de Azevedo, a crítica destaca a presença de um anticlericalismo mordaz herdado do Iluminismo europeu. Esse anticlericalismo manifesta-se através de:",


        "alternativas": {


            "a": "A denúncia irônica da hipocrisia de certos membros do clero que, sob o manto de santidade e votos de castidade, entregavam-se a prazeres mundanos, sedução amorosa e glutonaria em conventos e vilas.",


            "b": "A convocação dos cidadãos paulistas para que incendiassem todas as igrejas de pedra da cidade de São Paulo.",


            "c": "A exigência de que todos os sacerdotes católicos fossem nomeados ministros da fazenda imperial.",


            "d": "A defesa dogmática da Inquisição e a proposta de queimar livros científicos em fogueiras públicas.",


            "e": "A afirmação de que os monges franciscanos eram guerreiros armados de cavalaria em batalhas navais."


        },


        "gabarito": "a",


        "resolucao": "- **Etapa 1:** Identificar o modelo de sátira ao clero: o jovem estudante de Direito retoma a tradição satírica de Bocage, Voltaire e Gil Vicente, zombando da distância entre a pregação austera do altar e as fraquezas humanas sob a batina.\n- **Etapa 2:** Integrar a peça ao projeto azevediano: ao ridicularizar a falsa moralidade religiosa com versos leves e galantes, o autor desmistifica os tabus vitorianos de sua época, exercitando a verve libertária e provocadora que caracteriza a face cínica de sua obra."


    },


    {


        "id": "q49",


        "habilidade": "EM13LP46",


        "dificuldade": "dificil",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "No célebre poema 'O Navio Negreiro', a estrutura poética é dividida em seis partes que modulam o olhar do leitor desde a vastidão cósmica do oceano até o horror minucioso do porão. Sob o ponto de vista da cinematografia verbal e do enquadramento retórico, essa progressão constrói-se na seguinte sequência:",


        "alternativas": {


            "a": "Inicia-se com a contemplação sublime e harmoniosa do mar e do céu estrelado em noite serena (planos abertos cósmicos), aproxima-se gradualmente da caravela solitária, invade o porão infecto da escravidão (close-up no horror físico da dor) e explode na exortação indignada à pátria e à humanidade (tribuna cívica universal).",


            "b": "Começa com um tribunal de justiça em Lisboa e termina com a descrição botânica de árvores frutíferas da mata atlântica.",


            "c": "Apresenta um relatório contábil de despesas da viagem seguido pela narração de fábulas cômicas com animais marinhos.",


            "d": "Narra a vitória militar de caravelas armadas sobre frotas de piratas franceses na baía de Guanabara.",


            "e": "Descreve a infância humilde de marinheiros açorianos antes de ingressarem nas companhias mercantis marítimas."


        },


        "gabarito": "a",


        "resolucao": "- **Etapa 1:** Analisar a engenhosa montagem cenográfica: Castro Alves arma um contraste deliberado; as duas primeiras partes convidam o leitor a contemplar a beleza imaculada do oceano ('Stamos em pleno mar... Doudo espumo / Que o vento ergue e desfaz...'); o leitor relaxa fascinado pela grandiosidade da natureza divina.\n- **Etapa 2:** Evidenciar o golpe de choque do close-up: repentinamente, a câmera verbal mergulha no ventre do navio ('Era um sonho dantesco... o tombadilho...'); o choque moral é multiplicado ao infinito pelo contraste estético prévio; a beleza pura do mar torna ainda mais monstruosa a podridão da tirania humana que navega sobre ele."


    },


    {


        "id": "q50",


        "habilidade": "EM13LP45",


        "dificuldade": "dificil",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "Ao examinar o poema indianista 'Os Timbiras' (1857), de Gonçalves Dias, planejado inicialmente como uma monumental epopeia em dezesseis cantos mas deixado incompleto em quatro cantos, a crítica literária destaca a ambição do autor de compor:",


        "alternativas": {


            "a": "A verdadeira epopeia nacional indígena, estruturada em decassílabos brancos com rigorosa reconstituição de costumes rituais, cantos de guerra, mitos e sentimentos dos povos autóctones antes da chegada do conquistador europeu.",


            "b": "Uma comédia ligeira de costumes para ser encenada em salões burgueses da cidade de São Luís do Maranhão.",


            "c": "Um manifesto político em favor da anexação do território brasileiro pelo império dos Estados Unidos.",


            "d": "Um manual didático de gramática tupi para ser utilizado na alfabetização de filhos de nobres em Coimbra.",


            "e": "Uma coletânea de anedotas cômicas sobre as dificuldades de navegação fluvial nos rios amazônicos."


        },


        "gabarito": "a",


        "resolucao": "- **Etapa 1:** Situar a envergadura do projeto de Gonçalves Dias: o poeta desejava dar ao Brasil a sua própria 'Ilíada', cantando a era de ouro das nações indígenas independentes em suas guerras heróicas e sabedorias florestais.\n- **Etapa 2:** Avaliar a densidade da pesquisa: ao contrário de românticos que inventavam índios de salão, Gonçalves Dias viajou pela Amazônia em missões científicas oficiais e compilou o 'Dicionário da Língua Tupi'; sua poesia une o sopro clássico homérico ao conhecimento profundo da linguística e etnografia nativas."


    },


    {


        "id": "q51",


        "habilidade": "EM13LP46",


        "dificuldade": "dificil",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "No poema 'O Gondoleiro do Amor', de Castro Alves, a transfiguração da lírica amorosa atinge uma das expressões mais harmônicas de sua obra ao utilizar a metáfora da navegação fluvial:\n\n'Pousa a fronte em meu peito, ó bela amante,\nQue a noite é calma e o céu está sereno;\nDeixa que o barco deslize de mansinho\nPelas ondas azuis do nosso amor...'\n\nEssa composição exemplifica a poética do autor ao demonstrar que:",


        "alternativas": {


            "a": "O amor é concebido como viagem de doce cumplicidade física e espiritual em comunhão plena com a beleza do mundo, superando o terror da carne e a idealização inalcançável das gerações anteriores.",


            "b": "O poeta desejava abandonar o Brasil para trabalhar como condutor profissional de barcos nos canais de Veneza.",


            "c": "A mulher amada sofria de pânico de águas fluviais e recusava-se a conversar com homens que viajavam em canoas.",


            "d": "A navegação a remo era a única atividade econômica permitida aos estudantes das faculdades imperiais.",


            "e": "O autor pretendia vender passagens de barco para financiar a publicação de livros didáticos de filosofia."


        },


        "gabarito": "a",


        "resolucao": "- **Etapa 1:** Identificar a atmosfera solar e serena: não há cemitérios, lâmpadas trêmulas ou fantasmas tísicos; a noite é doce, o céu é azul e a mulher está deitada confiantemente no peito do amado vivo.\n- **Etapa 2:** Consagrar o erotismo saudável: Castro Alves cura a poesia romântica brasileira da neurose do medo do contato carnal; o amor não é pecado ou causa de perdição, mas celebração luminosa da vida, da ternura e da plenitude dos sentidos."


    },


    {


        "id": "q52",


        "habilidade": "EM13LP50",


        "dificuldade": "dificil",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "A respeito da morte trágica de Gonçalves Dias em 1864, no naufrágio do navio francês 'Ville de Boulogne' nos baixios de Atins, na costa do Maranhão, a historiografia literária assinala a comovente e dolorosa ironia poética desse desfecho:",


        "alternativas": {


            "a": "O poeta que havia consagrado em versos universais o anseio de retornar à terra natal ('Não permita Deus que eu morra / Sem que eu volte para lá') morreu afogado em seu leito de doente a poucos metros da praia brasileira, sendo a única vítima fatal do naufrágio.",


            "b": "O autor faleceu em um duelo com armas de fogo nos salões palacianos da corte de Paris.",


            "c": "Ele sobreviveu ao acidente e viveu recluso como eremita nas florestas da ilha de Madagascar.",


            "d": "O navio explodiu em alto-mar por ter sido torpedeado por submarinos de guerra alemães no século XIX.",


            "e": "Todos os passageiros do navio morreram afogados sem que nenhum tripulante conseguisse nadar até a areia."


        },


        "gabarito": "a",


        "resolucao": "- **Etapa 1:** Lembrar a profecia lírica da 'Canção do Exílio': durante vinte anos, o Brasil cantou com o poeta a prece angustiada: 'Não permita Deus que eu morra sem que eu volte para lá...'.\n- **Etapa 2:** Evidenciar o destino trágico: enfermo em estado terminal após tratamentos médicos na Europa, Gonçalves Dias retornava em 1864; o navio encalhou na costa do Maranhão e todos os passageiros e marinheiros salvaram-se nos botes salva-vidas; esquecido na cabine por sua extrema fraqueza física, o poeta da nacionalidade afundou com o navio à vista das palmeiras de sua terra natal."


    },


    {


        "id": "q53",


        "habilidade": "EM13LP45",


        "dificuldade": "dificil",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "Em 'Lira dos Vinte Anos', no poema 'Ã Ela! Ã Ela! Ã Ela! Ã Ela!', Álvares de Azevedo realiza uma das quebras de expectativa mais magistrais da poesia irônica brasileira:\n\n'Ã ela! é ela! â murmurei tremendo, / E o coração no peito me batia... / Sobre a alva cama a donzela pura / Em leves sonhos lânguida dormia... / Mas ai de mim!... que horrível pesadelo! / Naquela alva e macia cobertor... / Era ela!... era ela!... era a minha ama, / Que roncava sonhando com o senhor!'\n\nEssa reviravolta estilística e cômica fundamenta-se no recurso retórico do:",


        "alternativas": {


            "a": "Anticlímax desmistificador (ou 'descer à terra'), no qual o suspense lírico de idealização amorosa sublime é subitamente desinflado pela revelação cômica e prosaica da realidade cotidiana mais banal e grotesca.",


            "b": "Tratado teológico sobre a imortalidade da alma e a transfiguração espiritual em corpos gloriosos.",


            "c": "Elogio solene à dignidade e às boas maneiras das criadas idosas em famílias aristocráticas.",


            "d": "Poema épico de comemoração de vitórias militares em guerras de fronteira no sul da América.",


            "e": "Exercício de escansão silábica com objetivo exclusivo de ensinar gramática latina a crianças."


        },


        "gabarito": "a",


        "resolucao": "- **Etapa 1:** Analisar a armadilha do suspense idealista: o poeta utiliza todos os clichês do amor platônico sublime (coração batendo, sussurros trêmulos, leito alvo, donzela pura adormecida); o leitor espera o ápice do lirismo etéreo.\n- **Etapa 2:** Observar o choque do anticlímax: a revelação de que a 'donzela' era a velha ama que roncava alto estraçalha a ilusão com uma gargalhada; Álvares de Azevedo demonstra como o romantismo maduro era capaz de zombar de seus próprios excessos emocionais."


    },


    {


        "id": "q54",


        "habilidade": "EM13LP46",


        "dificuldade": "dificil",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "No poema cívico 'O Livro e a América', de Castro Alves, o poeta estabelece uma célebre exortação aos jovens cidadãos e estudantes brasileiros:\n\n'Oh! bendito o que semeia / Livros... livros à mão cheia... / E manda o povo pensar!\nO livro caindo n'alma / Ã germe â que faz a palma, / Ã chuva â que faz o mar.'\n\nEssa metáfora da semeadura de livros consagra a seguinte tese do pensamento romântico iluminista e republicano:",


        "alternativas": {


            "a": "A convicção inabalável de que a difusão ampla da educação, da leitura livre e do pensamento crítico popular constitui a condição indispensável para a erradicação da ignorância, a abolição da tirania e a consolidação de uma sociedade justa, democrática e soberana.",


            "b": "A recomendação para que os fazendeiros queimassem florestas para o plantio extensivo de café de exportação.",


            "c": "A exigência governamental de que todos os livros didáticos fossem impressos exclusivamente com tipos móveis de chumbo na França.",


            "d": "A defesa dogmática da censura régia para evitar que a população lesse obras com críticas aos ministros do império.",


            "e": "A proposta de transformar todas as tipografias e gráficas em depósitos militares de armamentos de infantaria."


        },


        "gabarito": "a",


        "resolucao": "- **Etapa 1:** Interpretar a metáfora da semeadura: o livro é a semente espiritual ('germe que faz a palma') que fecunda a mente humana; ao cair na alma do povo, a palavra letrada desperta a consciência adormecida pelo jugo colonial.\n- **Etapa 2:** Conectar educação e cidadania: Castro Alves compreende que a liberdade política de nada vale sem a emancipação intelectual do cidadão; a batalha contra a escravidão e o despotismo vence-se não apenas pelas armas, mas primordialmente pela difusão universal da cultura e do pensamento crítico."


    },


    {


        "id": "q55",


        "habilidade": "EM13LP45",


        "dificuldade": "dificil",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "No famoso poema 'Deprecação', de Gonçalves Dias, o eu lírico indígena clama a Tupã perante a dizimação de seu povo pelas doenças e armas dos invasores brancos:\n\n'Tupã, ó Deus grande! teu rosto descobre;\nBastante temos gemido e chorado;\nNão vês a floresta que outrora habitávamos / De estranhos pisada, de ferros manchada? / Devolve aos teus filhos a terra sagrada!'\n\nA chave dramática desse poema fundamenta-se no recurso lírico e cívico de:",


        "alternativas": {


            "a": "Dar voz e dignidade ética à dor dos povos originários, transformando a poesia romântica em uma comovente oração de denúncia contra o genocídio colonial e de apelo desesperado pela restauração da justiça e da soberania sagrada sobre o solo ancestral.",


            "b": "Aconselhar os guerreiros nativos a se renderem pacificamente e aceitarem o trabalho forçado nas minas de ouro.",


            "c": "Exigir que todas as tribos indígenas abandonassem as florestas e fossem morar em cortiços nas capitais imperiais.",


            "d": "Celebrar a chegada das tropas europeias como uma bênção pacífica que trouxe desenvolvimento à mata virgem.",


            "e": "Traduzir tratados de astronomia renascentista para dialetos ágrafos da foz do rio da Prata."


        },


        "gabarito": "a",


        "resolucao": "- **Etapa 1:** Reconhecer a inversão de perspectiva: Gonçalves Dias afasta o olhar triunfalista da história oficial dos vencedores; ele penetra no coração do indígena despojado e faz ecoar sua súplica desesperada perante a destruição de seu mundo.\n- **Etapa 2:** Evidenciar a grandeza moral da queixa: a 'Deprecação' não é choro humilhado; é libelo sagrado dirigido ao Criador; a floresta pisada e manchada de ferro ergue-se como testemunho ético que desafia a consciência histórica da civilização ocidental."


    },


    {


        "id": "q56",


        "habilidade": "EM13LP45",


        "dificuldade": "dificil",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "Diante dos versos tocantes de 'Lembrança de Morrer', de Álvares de Azevedo, leia com atenção os versos:\n\n'Quando em meu peito rebentar a fibra / Que sobre o fardo da vida me sustenta,\nNão quero o pranto de carpideiras falsas... / Quero o repouso na terra cinzenta:\nDeixai-me em paz sob a sombra dos ciprestes / Onde o vento sussurra em vozes mansas...'\n\nA concepção de morte expressa nesses versos diferencia-se da visão apocalíptica da Idade Média porque:",


        "alternativas": {


            "a": "Rejeita o terror das penas infernais e a teologia da punição eterna, acolhendo o fim da existência como repouso silencioso, sono suave e retorno pacífico ao seio acolhedor da terra e da natureza.",


            "b": "Defende que os corpos dos pecadores devem ser queimados em fogueiras públicas na praça municipal.",


            "c": "Comprova que o poeta acreditava na reencarnação imediata em corpos de animais marinhos silvestres.",


            "d": "Exige o sepultamento luxuoso com coroas de ouro e honras militares de oficiais da marinha imperial.",


            "e": "Nega a existência de qualquer sentimento humano e prega o ódio cego contra parentes e amigos vivos."


        },


        "gabarito": "a",


        "resolucao": "- **Etapa 1:** Contrastar com o terrorismo escatológico medieval: na visão religiosa tradicional, a morte vinha acompanhada de demônios, balança do julgamento e pavor das penas do purgatório ou inferno.\n- **Etapa 2:** Analisar a secularização poética ultrarromântica: para Álvares de Azevedo, a morte é descanso maternal daquele cuja fibra biológica se rompeu sob o fardo da dor; os ciprestes e o vento manso acolhem o jovem cansado em um abraço de paz definitiva sem ameaças teológicas."


    },


    {


        "id": "q57",


        "habilidade": "EM13LP46",


        "dificuldade": "dificil",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "No poema lírico 'Amor', de Castro Alves, a experiência amorosa é descrita com versos de intensa luminosidade física e afetiva:\n\n'Amor é vida; é a luz que o céu derrama / Sobre os desertos do viver humano;\nÃ o fogo sagrado que no peito inflama / A santa chama de um afeto insano...'\n\nEssa postura lírica estabelece uma superação dialética da poesia da 2ª Geração porque:",


        "alternativas": {


            "a": "Resgata a dignidade do sentimento terreno e do desejo corporal como manifestações sagradas da vida e da felicidade humana, recusando tanto o medo culpado da carne quanto a fascinação mórbida pela sepultura.",


            "b": "Obriga os amantes a renunciarem ao casamento para viverem em retiro monástico permanente.",


            "c": "Afirma que o amor verdadeiro só existe entre generais militares vitoriosos em batalhas sangrentas.",


            "d": "Proíbe que homens e mulheres declarem seus afetos em praças públicas ou salões iluminados.",


            "e": "Defende a substituição de todos os relacionamentos interpessoais pela leitura solitária de tratados de física mecânica."


        },


        "gabarito": "a",


        "resolucao": "- **Etapa 1:** Diagnosticar a libertação do medo: os poetas de 1850 fugiam da mulher real por temor da impureza ou do tédio; amavam apenas virgens mortas ou quadros ideais; Castro Alves traz o amor de volta à vida ardente e solar.\n- **Etapa 2:** Unir amor e energia cósmica: para o condoreiro, amar é participar da força criadora do universo; o corpo amado não é antro de pecado nem causa de tísie, mas templo de luz que ilumina o 'deserto do viver humano'."


    },


    {


        "id": "q58",


        "habilidade": "EM13LP50",


        "dificuldade": "dificil",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "Ao examinar o papel das três gerações românticas na consolidação da língua literária brasileira, os filólogos e linguistas destacam a seguinte contribuição fundamental do Romantismo:",


        "alternativas": {


            "a": "A emancipação gradual do padrão lusitano estrito em favor da incorporação do léxico indígena e africano, da sintaxe mais fluida da oralidade brasileira e da valorização das peculiaridades sonoras e expressivas do português falado no Brasil.",


            "b": "A imposição obrigatória da gramática latina clássica como o único código permitido em todas as escolas imperiais.",


            "c": "A proibição do uso de palavras criadas no Brasil em favor da cópia servil dos dicionários da corte de Lisboa.",


            "d": "A abolição total da pontuação e da ortografia gramatical em todos os jornais da cidade do Rio de Janeiro.",


            "e": "A criação de uma língua artificial codificada por números binários para transações bancárias internacionais."


        },


        "gabarito": "a",


        "resolucao": "- **Etapa 1:** Reconhecer a independência da língua: a ruptura política de 1822 exigia a independência da palavra literária; os românticos foram os primeiros a defender abertamente o 'brasileirismo' na literatura, enfrentando o purismo castiço dos gramáticos lusitanos.\n- **Etapa 2:** Mapear a conquista nas três gerações: Gonçalves Dias aclimatou o léxico da terra; Álvares de Azevedo soltou a linguagem coloquial da boemia; e Castro Alves inflou a frase com a prosódia oratória grandiosa e cantante do povo brasileiro, fundando a modernidade de nossa língua literária."


    },


    {


        "id": "q59",


        "habilidade": "EM13LP45",


        "dificuldade": "dificil",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "No famoso poema 'Adeus, Meus Oito Anos', de Casimiro de Abreu, a saudade da infância é tematizada com extraordinária comoção popular. A eficácia duradoura dessa poesia funda-se no fato de que:",


        "alternativas": {


            "a": "Toca um sentimento universal da sensibilidade humana: a perda irreversível do tempo da pureza inocente, em que o mundo era acolhedor e seguro, contrastando essa lembrança luminosa com a aspereza e desilusão da vida adulta.",


            "b": "Contém receitas detalhadas de culinária para a preparação de bolos e doces caseiros em festas infantis.",


            "c": "Defende a proibição do trabalho agrícola para todas as famílias que habitavam as fazendas do interior.",


            "d": "Apresenta um regulamento médico sobre técnicas de vacinação infantil contra epidemias de varíola.",


            "e": "Exige que todas as crianças abandonem os brinquedos para aprenderem a pilotar caravelas de guerra."


        },


        "gabarito": "a",


        "resolucao": "- **Etapa 1:** Identificar o topos clássico do paraíso perdido: a infância ('a aurora de minha vida') funciona como o jardim edênico individual de cada leitor; ali as flores tinham mais perfume e o carinho materno protegia contra todas as tempestades.\n- **Etapa 2:** Explicar a empatia popular da lírica: Casimiro de Abreu utiliza versos em redondilha de ritmo cantarolável e vocabulário simples; sua poesia não exige erudição acadêmica para comover, alcançando diretamente a memória afetiva e a nostalgia universal de gerações."


    },


    {


        "id": "q60",


        "habilidade": "EM13LP50",


        "dificuldade": "dificil",


        "objeto": "poesia-romantica-nacionalismo-mal-seculo-condoreira",


        "enunciado": "No horizonte formativo da BNCC para o Ensino Médio (EM13LP01, EM13LP02, EM13LP45, EM13LP46, EM13LP49 e EM13LP50), a leitura estética e crítica da poesia romântica brasileira (Gonçalves Dias, Álvares de Azevedo e Castro Alves) consolida na formação dos estudantes contemporâneos:",


        "alternativas": {


            "a": "A capacidade de reconhecer como a poesia participou ativamente da invenção da identidade nacional e da luta histórica pelos direitos humanos e pela liberdade, capacitando o jovem a fruir da beleza polifônica da palavra lírica e a engajar-se criticamente no combate a todas as formas de injustiça, preconceito e opressão na sociedade democrática.",


            "b": "O treinamento puramente técnico para preencher formulários de repartições públicas sem qualquer reflexão crítica.",


            "c": "A obrigação dogmática de que todos os estudantes brasileiros passem a redigir mensagens eletrônicas exclusivamente em versos anapésticos.",


            "d": "A defesa apaixonada da restauração da monarquia absolutista e a proibição da liberdade de expressão da imprensa livre.",


            "e": "A exclusão do estudo de manifestações artísticas do currículo escolar para priorizar apenas cursos rápidos de datilografia."


        },


        "gabarito": "a",


        "resolucao": "- **Etapa 1:** Articular o arco pedagógico e cidadão da BNCC: de Gonçalves Dias a Castro Alves, a poesia romântica brasileira foi a oficina em que o país pensou a si mesmo; os estudantes descobrem que a literatura não é exercício ornamental inútil, mas força viva que forjou a consciência de nação e os ideais de justiça e dignidade humana.\n- **Etapa 2:** Evidenciar o legado ético-estético para o presente: confrontar o heroísmo de 'I-Juca-Pirama', a autoironia da 'Lira dos Vinte Anos' e o clamor profético de 'O Navio Negreiro' capacita o jovem a decodificar as retóricas do presente, valorizar a liberdade e usar sua própria voz cidadã contra todas as formas de discriminação e desigualdade."


    }


]








def rebalancear_gabarito(questoes):


    """


    Rebalanceia o gabarito das 60 questões para o padrão determinístico:


    Exatamente 12 A, 12 B, 12 C, 12 D e 12 E (4 de cada letra a cada 20 questões).


    Zero repetições consecutivas.


    """


    PADRAO_20 = ['a', 'b', 'c', 'd', 'e', 'b', 'c', 'd', 'e', 'a', 'c', 'd', 'e', 'a', 'b', 'd', 'e', 'a', 'b', 'c']


    GABARITO_ALVO = PADRAO_20 * 3


    


    assert len(GABARITO_ALVO) == 60


    


    from collections import Counter


    contagem = Counter(GABARITO_ALVO)


    print(f"Distribuição de Gabarito Cap 44: {dict(contagem)}")


    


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


    md.append('objeto_de_conhecimento: "O Romantismo no Brasil: A Poesia e as Três Gerações (Nacionalista, Ultrarromântica e Condoreira)"')


    md.append('ebook_fonte: "em-lp-c44-obj1-poesia-romantica-nacionalismo-mal-seculo-condoreira.md"')


    md.append('habilidades: "EM13LP01, EM13LP02, EM13LP45, EM13LP46, EM13LP49, EM13LP50"')


    md.append("total_exercicios: 60")


    md.append("distribuicao:")


    md.append("  basico: 20")


    md.append("  intermediario: 20")


    md.append("  dificil: 20")


    md.append("---")


    md.append("")


    md.append("# Exercícios: O Romantismo no Brasil: A Poesia e as Três Gerações (Nacionalista, Ultrarromântica e Condoreira)")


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


    md.append("- ALVES, Castro. *Os escravos*. Edição crítica com introdução e notas de Enylton de Sá Rego. São Paulo: Martins Fontes, 2004.")


    md.append("- AZEVEDO, Álvares de. *Lira dos vinte anos*. Edição comentada de Péricles Eugênio da Silva Ramos. São Paulo: Hedra, 2007.")


    md.append("- BOSI, Alfredo. *História concisa da literatura brasileira*. 50. ed. São Paulo: Cultrix, 2015.")


    md.append("- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Ensino Médio. Brasília: MEC/SEB, 2018.")


    md.append("- CANDIDO, Antonio. *Formação da literatura brasileira: momentos decisivos*. 14. ed. Rio de Janeiro: Ouro sobre Azul, 2014.")


    md.append("- DIAS, Gonçalves. *Poesia completa*. Edição de Alexei Bueno. Rio de Janeiro: Nova Aguilar, 1998.")


    md.append("")


    


    return "\n".join(md)








def validar_e_gerar():


    questoes = rebalancear_gabarito(QUESTOES_RAW)


    conteudo_md = gerar_markdown(questoes)


    


    # Validação rigorosa de Blacklist no corpo das questões (antes das Referências)


    corpo_questoes = conteudo_md.split("## Referências")[0]


    


    blacklist = [


        r'\bdicotomi\w*\b', r'\bepistemol[oó]gic\w*\b', r'\bhegem[oó]nic\w*\b',


        r'\bprerrogativ\w*\b', r'\bsupracitad\w*\b', r'\boutrossim\b',


        r'\bdestarte\b', r'\bmormente\b', r'\bprec[ií]pu\w*\b',


        r'\bconsubstancia\w*\b', r'\bdepreende-se\b', r'\bontol[oó]gic\w*\b',


        r'\baxiol[oó]gic\w*\b', r'\bvern[aá]cul\w*\b', r'\bintr[ií]nsec\w*\b',


        r'\bprescind\w*\b', r'\bimprescind\w*\b', r'\binexor[aá]vel\w*\b',


        r'\bsubjacente\w*\b', r'\bef[eê]mer\w*\b', r'\benseja\w*\b',


        r'\bcorrobor\w*\b', r'\bhermen[eê]utic\w*\b', r'\bperpass\w*\b',


        r'\bfulcral\b', r'\bestribad\w*\b', r'\bami[uú]de\b',


        r'\bcond[aã]o\b', r'\bexordial\b', r'\bcedi[cç]o\b',


        r'\bademais\b', r'\bidiossincrasi\w*\b', r'\bauferir\b',


        r'\bassertiva\b', r'\bmitig\w*\b', r'\bteleol[oó]gic\w*\b',


        r'\bfomentar\b'


    ]


    


    for padrao in blacklist:


        ocorrencias = re.findall(padrao, corpo_questoes, re.IGNORECASE)


        if ocorrencias:


            raise ValueError(f"Violação da Blacklist detectada no corpo das questões: padrão '{padrao}', ocorrências: {ocorrencias}")


            


    # Proibição de R$


    if "R$" in conteudo_md:


        raise ValueError("Violação de Moeda: Encontrado símbolo proibido 'R$'! Use 'reais'.")


        


    # Salvar rascunho temporário na raiz do projeto


    draft_path = "temp_draft_lp_em_c44.md"


    with open(draft_path, "w", encoding="utf-8") as f:


        f.write(conteudo_md)


    print(f"[OK] Rascunho salvo temporariamente em: {draft_path}")


    


    # Destino final


    dest_path = "content/medio/volume-unico/lingua-portuguesa/cap-44-romantismo-poesia-tres-geracoes/ebooks/em-lp-c44-obj1-poesia-romantica-nacionalismo-mal-seculo-condoreira-exercicios.md"


    


    cmd = ["python", "validador_educamob.py", draft_path, dest_path]


    print(f"Executando validador: {' '.join(cmd)}")


    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")


    


    print(res.stdout)


    if res.stderr:


        print("STDERR:", res.stderr)


        


    if res.returncode != 0:


        raise RuntimeError(f"O validador falhou com código de saída {res.returncode}")


        


    print(f"\n[SUCESSO] Capítulo 44 validado e salvo com sucesso em {dest_path}!")








if __name__ == "__main__":


    validar_e_gerar()



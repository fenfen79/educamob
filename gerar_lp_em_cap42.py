# -*- coding: utf-8 -*-
"""
Script Gerador da Lista de Exercícios - Língua Portuguesa - Ensino Médio
Capítulo 42: O Barroco no Brasil e em Portugal: Cultismo, Conceptismo e a Dualidade entre Gregório de Matos e Padre Antônio Vieira
Objeto de Conhecimento: O Barroco no Brasil e em Portugal: Cultismo, Conceptismo e a Dualidade entre Gregório de Matos e Padre Antônio Vieira
E-book Fonte: em-lp-c42-obj1-barroco-cultismo-conceptismo-gregorio-vieira.md
Total: 60 questões atômicas (20 Básicas, 20 Intermediárias, 20 Difíceis)
Padrão-Ouro Educamob: Gabarito 12 A, 12 B, 12 C, 12 D, 12 E | Zero Blacklist | Zero R$ | Exit Code 0
"""

import subprocess
import re

QUESTOES_RAW = [
    # =========================================================================
    # NÍVEL BÁSICO (Questões 1 a 20)
    # Foco: Identificação direta, conceitos do Barroco, Cultismo, Conceptismo, Gregório e Vieira.
    # =========================================================================
    {
        "id": "q01",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "O Barroco é o movimento estético do século XVII associado ao contexto histórico de tensão religiosa provocado pela:",
        "alternativas": {
            "a": "Contrarreforma católica, que buscou reafirmar a autoridade da Igreja diante da Reforma Protestante.",
            "b": "Revolução Francesa de 1789, que aboliu a monarquia absoluta e os privilégios da nobreza.",
            "c": "Proclamação da República no Brasil em 1889, inspirada pelo positivismo republicano.",
            "d": "Semana de Arte Moderna de 1922 em São Paulo, que propôs o rompimento com o passadismo.",
            "e": "Guerra Fria entre as potências mundiais no século XX em torno de arsenais atômicos."
        },
        "gabarito": "a",
        "resolucao": "O Barroco nasce no clima de inquietação moral gerado pela Contrarreforma (Concílio de Trento), expressando o conflito interior entre fé e razão, salvação e pecado."
    },
    {
        "id": "q02",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "A vertente da linguagem barroca caracterizada pelo jogo sensorial de palavras, riqueza metafórica, hipérbatos e preciosismos visuais é o:",
        "alternativas": {
            "a": "Cultismo (ou Gongorismo).",
            "b": "Conceptismo (ou Quevedismo).",
            "c": "Naturalismo científico.",
            "d": "Parnasianismo formal.",
            "e": "Romantismo nacionalista."
        },
        "gabarito": "a",
        "resolucao": "O cultismo privilegia a ornamentação da forma, explorando a sonoridade das palavras, inversões sintáticas e metáforas sensoriais inspiradas no poeta espanhol Luis de Góngora."
    },
    {
        "id": "q03",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "A vertente da linguagem barroca que prioriza o jogo de ideias, o raciocínio lógico rigoroso, a argumentação dialética e as antíteses conceituais é o:",
        "alternativas": {
            "a": "Conceptismo (ou Quevedismo).",
            "b": "Cultismo (ou Gongorismo).",
            "c": "Bucolismo arcádico.",
            "d": "Futurismo das máquinas.",
            "e": "Simbolismo místico."
        },
        "gabarito": "a",
        "resolucao": "O conceptismo dedica-se à agudeza do pensamento e à persuasão intelectual através de silogismos, oposições lógicas e sutilezas conceituais inspiradas em Francisco de Quevedo."
    },
    {
        "id": "q04",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "As duas figuras de linguagem mais frequentes e definidoras da estética barroca, expressando suas contradições fundamentais, são:",
        "alternativas": {
            "a": "A antítese e o paradoxo (ou oxímoro).",
            "b": "A onomatopeia e o pleonasmo vicioso.",
            "c": "A elipse simples e o zeugma verbal.",
            "d": "O eufemismo suave e a perífrase clássica.",
            "e": "A catacrese cotidiana e a hipérbole infantil."
        },
        "gabarito": "a",
        "resolucao": "A antítese (confronto de termos opostos) e o paradoxo (fusão de ideias aparentemente inconciliáveis) traduzem formalmente o dilaceramento do homem barroco entre céu e terra."
    },
    {
        "id": "q05",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "O poeta baiano do século XVII considerado a maior voz lírica e satírica do Barroco no Brasil, apelidado popularmente de 'Boca do Inferno', foi:",
        "alternativas": {
            "a": "Gregório de Matos Guerra.",
            "b": "Cláudio Manuel da Costa.",
            "c": "Tomás Antônio Gonzaga.",
            "d": "Gonçalves Dias.",
            "e": "Castro Alves."
        },
        "gabarito": "a",
        "resolucao": "Gregório de Matos (1636-1696) ganhou o apelido de 'Boca do Inferno' devido à sua sátira mordaz, que não poupava governadores, clérigos, fidalgos ou costumes da Bahia colonial."
    },
    {
        "id": "q06",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "A vasta produção poética de Gregório de Matos divide-se tradicionalmente em três vertentes temáticas centrais denominadas:",
        "alternativas": {
            "a": "Poesia Satírica, Poesia Lírica (amorosa e filosófica) e Poesia Religiosa.",
            "b": "Poesia Épica militar, Novelas de Cavalaria e Manuais de Medicina.",
            "c": "Tratados de Botânica, Artigos Científicos e Crônicas Jornalísticas.",
            "d": "Contos Policiais urbanos, Poemas Concretos e Peças Infantis.",
            "e": "Hinos Nacionais patrióticos, Fábulas com animais e Canções folclóricas."
        },
        "gabarito": "a",
        "resolucao": "A obra de Gregório de Matos abrange a denúncia social corrosiva (sátira), a reflexão sobre o amor e a passagem do tempo (lírica) e a busca aflita do perdão divino (religiosa)."
    },
    {
        "id": "q07",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "O célebre poema de Gregório de Matos que começa com os versos 'Triste Bahia! ó quão dessemelhante / Estás e estou do nosso antigo estado!' pertence a qual vertente de sua obra?",
        "alternativas": {
            "a": "Poesia Satírica de crítica social e política.",
            "b": "Poesia Mística de exaltação dos santos católicos.",
            "c": "Poesia Épica de comemoração da posse de caravelas.",
            "d": "Poesia Infantil dedicada ao entretenimento de aldeias.",
            "e": "Tratado financeiro sobre o comércio de gado no sertão."
        },
        "gabarito": "a",
        "resolucao": "O soneto 'A Cidade da Bahia' denuncia a ruína material e moral de Salvador, contrastando a nobreza do passado com a miséria provocada por governantes gananciosos."
    },
    {
        "id": "q08",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "Na poesia religiosa de Gregório de Matos, o soneto que inicia com 'Pequei, Senhor; mas não porque hei pecado, / Da vossa alta clemência me despido' caracteriza-se pelo tom de:",
        "alternativas": {
            "a": "Arrependimento sincero aliado a uma engenhosa argumentação teológica que exige a misericórdia de Deus.",
            "b": "Ateísmo declarado que ridiculariza a crença na vida eterna e na existência divina.",
            "c": "Deboche violento contra o sacramento da comunhão e das orações dominicais da igreja.",
            "d": "Alegria inocente que comemora a ausência total de culpas ou transgressões morais.",
            "e": "Convocação dos fiéis para uma guerra armada de conquista territorial na Europa."
        },
        "gabarito": "a",
        "resolucao": "Gregório de Matos constrói uma célebre 'barganha sagrada': argumenta logicamente que, se Cristo veio ao mundo como Redentor de pecadores, o excesso de seus pecados apenas engrandece a glória do perdão divino."
    },
    {
        "id": "q09",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "O sacerdote jesuíta nascido em Lisboa e criado na Bahia, célebre por sua eloquência oratória em sermões e apelidado por Fernando Pessoa de 'o Imperador da Língua Portuguesa', foi:",
        "alternativas": {
            "a": "Padre Antônio Vieira.",
            "b": "Padre José de Anchieta.",
            "c": "Padre Manuel da Nóbrega.",
            "d": "Frei Vicente do Salvador.",
            "e": "Frei Henrique de Coimbra."
        },
        "gabarito": "a",
        "resolucao": "O Padre Antônio Vieira (1608-1697) foi um dos maiores prosadores e diplomatas do século XVII, notabilizado por seus sermões de rigor lógico conceptista e vigor oratório."
    },
    {
        "id": "q10",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "No magistral 'Sermão da Sexagésima' (1655), pregado na Capela Real de Lisboa, o Padre Antônio Vieira tem como tema central:",
        "alternativas": {
            "a": "A arte de pregar a palavra de Deus, criticando os excessos ornamentais dos pregadores cultistas.",
            "b": "A defesa da invasão militar holandesa nas capitanias do nordeste brasileiro.",
            "c": "A comemoração festiva da assinatura de tratados de paz com piratas ingleses.",
            "d": "A catalogação botânica minuciosa das árvores frutíferas do sertão baiano.",
            "e": "A arrecadação de tributos alfandegários para a construção de palácios reais em Évora."
        },
        "gabarito": "a",
        "resolucao": "Partindo da parábola evangélica do semeador, Vieira formula uma metapoética do sermão: denuncia os pregadores cultistas que usam palavras difíceis para vaidade própria em vez de converter os ouvintes."
    },
    {
        "id": "q11",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "No 'Sermão de Santo Antônio aos Peixes' (1654), proferido em São Luís do Maranhão, Vieira utiliza a alegoria dos peixes para atingir qual objetivo político e moral?",
        "alternativas": {
            "a": "Censurar a cupidez e a violência dos colonos portugueses do Maranhão que escravizavam impiedosamente os povos indígenas.",
            "b": "Ensinar aos pescadores da região técnicas industriais de salga e conservação de sardinhas.",
            "c": "Proibir que a população consumisse frutos do mar durante a celebração dos festejos juninos.",
            "d": "Convidar os peixes do oceano a abandonarem as águas para viverem nas capelas da vila.",
            "e": "Comemorar a posse do novo governador nomeado pelo monarca do reino da Holanda."
        },
        "gabarito": "a",
        "resolucao": "Diante da recusa dos colonos maranhenses em libertar os indígenas, Vieira repete o gesto de Santo Antônio de Pádua e prega aos peixes do mar, usando as espécies marinhas para espelhar e criticar os vícios dos homens."
    },
    {
        "id": "q12",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "No 'Sermão do Bom Ladrão' (1652), proferido perante a corte real de Lisboa, Vieira ataca com contundência qual problema crônico da administração pública?",
        "alternativas": {
            "a": "A corrupção dos governantes e magistrados que saqueiam o Estado impunemente sob a proteção de seus cargos e títulos.",
            "b": "O furto de pequenas galinhas praticado por camponeses famintos nas feiras das aldeias.",
            "c": "A falta de iluminação noturna com óleo de baleia nas ruas do porto da cidade de Coimbra.",
            "d": "O atraso na entrega de cartas diplomáticas transportadas por mensageiros a cavalo.",
            "e": "A circulação de caravelas comerciais sem pagamento de pedágio aos corsários da Espanha."
        },
        "gabarito": "a",
        "resolucao": "Vieira diferencia os pequenos ladrões (enforcados pela lei) dos grandes ladrões de Estado (governadores e juízes que enriquecem ilicitamente e são honrados com medalhas e honras públicas)."
    },
    {
        "id": "q13",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "A expressão latina 'carpe diem' (aproveite o dia / colha o dia), amplamente retomada no Barroco, adquire nessa estética um sentido singular marcado por:",
        "alternativas": {
            "a": "Uma angústia desesperada perante a fugacidade do tempo e a certeza inelutável da morte e da velhice.",
            "b": "Uma tranquilidade absoluta e sem preocupações típica dos pastores das fábulas românticas.",
            "c": "A recusa de qualquer experiência amorosa em favor da vida de reclusão em mosteiros fechados.",
            "d": "O planejamento burocrático e contábil de heranças financeiras para gerações futuras da família.",
            "e": "A celebração incondicional da eternidade biológica dos seres vivos em laboratórios científicos."
        },
        "gabarito": "a",
        "resolucao": "No Barroco, o apelo a desfrutar a juventude é sombreado pela consciência do 'memento mori' (lembra-te de que morrerás): aproveita o instante agora porque a beleza murcha e a terra a tudo devora."
    },
    {
        "id": "q14",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "No famoso soneto de Gregório de Matos dedicado a D. Ângela, a mulher é descrita simultaneamente através de termos antagônicos:\n\n'Anjo no nome, Angélica na cara,\nIsso é ser flor, e Anjo juntamente:\nSer Angélica flor, e Anjo bizarro,\nEnfim, flor, Anjo, Demônio me parece...'\n\nEssa composição exemplifica a visão barroca da figura feminina como:",
        "alternativas": {
            "a": "Uma entidade dual e enigmática que conjuga a pureza celestial da luz e o perigo tentador do pecado carnal.",
            "b": "Uma nobre militar comandante de cavalaria em guerras imperiais no norte da África.",
            "c": "Uma deusa mitológica grega impassível que não desperta paixão ou inquietação nos homens.",
            "d": "Uma freira franciscana dedicada exclusivamente ao silêncio e à oração em conventos rurais.",
            "e": "Uma máquina mecânica construída com engrenagens de ferro para tarefas industriais."
        },
        "gabarito": "a",
        "resolucao": "O poema revela o conflito barroco entre atração sensorial e temor religioso: a mulher bela encanta pelo rosto de anjo, mas ameaça a alma do poeta com a perdição do demônio."
    },
    {
        "id": "q15",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "No 'Sermão da Sexagésima', Vieira utiliza uma metáfora geométrica e botânica clássica para definir como deve ser estruturado um verdadeiro sermão. Ele afirma que o sermão deve ser:",
        "alternativas": {
            "a": "Como uma árvore: deve ter uma raiz profunda, um tronco sólido, ramos que se expandem e frutos úteis para a alma.",
            "b": "Como uma pirâmide egípcia de pedra sem portas ou janelas para entrada de ar fresco.",
            "c": "Como um labirinto escuro onde o ouvinte se perde e nunca mais encontra a saída moral.",
            "d": "Como uma tapeçaria chinesa bordada com milhares de fios coloridos sem ordem lógica.",
            "e": "Como uma peça de teatro cômico que faz o público rir de piadas sem qualquer lição ética."
        },
        "gabarito": "a",
        "resolucao": "Vieira postula que o sermão precisa de unidade conceitual: 'Há de ter o sermão uma só matéria, um só assunto, uma só ideia... há de ser como a árvore, que de uma só raiz se levanta um tronco, e desse tronco saem os ramos'."
    },
    {
        "id": "q16",
        "habilidade": "EM13LP50",
        "dificuldade": "basico",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "Na sociedade colonial da Bahia do século XVII retratada por Gregório de Matos, as sátiras do poeta atacavam frequentemente:",
        "alternativas": {
            "a": "Os novos-ricos, os falsos fidalgos, a burocracia ineficiente e os governadores prevaricadores.",
            "b": "Os cientistas renascentistas que estudavam a rotação da Terra em torno do astro solar.",
            "c": "Os escritores de livros infantis que publicavam fábulas de animais falantes na imprensa régia.",
            "d": "Os pescadores de camarão que trabalhavam honestamente no mar durante as madrugadas.",
            "e": "Os monges budistas que viajavam em peregrinação pacífica pelas praias do litoral baiano."
        },
        "gabarito": "a",
        "resolucao": "A sátira de Gregório de Matos expõe as hipocrisias da sociedade baiana, marcada pelo parasitismo da nobreza decadente, a venalidade dos juízes e a ascensão inescrupulosa de aventureiros."
    },
    {
        "id": "q17",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "Ao examinar a fauna marinha no 'Sermão de Santo Antônio aos Peixes', qual animal é criticado por Vieira como símbolo supremo da hipocrisia, da traição e da dissimulação?",
        "alternativas": {
            "a": "O Polvo, que muda de cor para se camuflar e abraça a presa fingindo carinho para sufocá-la com seus tentáculos.",
            "b": "O Tubarão, que nada velozmente e ataca os banhistas com dentes afiados em praias abertas.",
            "c": "A Baleia gigante, que engole cardumes inteiros de pequenos peixes em águas polares frias.",
            "d": "A Rêmora pequena, que se fixa no casco das embarcações para frear o avanço dos navegadores.",
            "e": "O Peixe-voador, que salta para fora da água tentando ser ave e cai no convés dos pescadores."
        },
        "gabarito": "a",
        "resolucao": "Vieira compara o polvo ao traidor Judas: com aparência mansa e suave, sem ossos nem armas visíveis, o polvo camufla-se na areia e abraça para matar, encarnando a hipocrisia dos bajuladores da corte."
    },
    {
        "id": "q18",
        "habilidade": "EM13LP45",
        "dificuldade": "basico",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "A respeito do destino final de Gregório de Matos em virtude de suas sátiras virulentas contra as autoridades coloniais da Bahia, o poeta foi punido com:",
        "alternativas": {
            "a": "O degredo e desterro para Angola na África, sendo autorizado a retornar ao Brasil apenas no fim da vida com a condição de não fazer versos.",
            "b": "A condenação à fogueira inquisitorial da Inquisição na praça principal de Salvador.",
            "c": "A nomeação perpétua para o cargo de governador-geral da capitania da Bahia de Todos os Santos.",
            "d": "A transferência forçada para uma universidade de medicina na cidade de Roma.",
            "e": "O pagamento de uma multa financeira milionária e a concessão de terras régias no sertão de Goiás."
        },
        "gabarito": "a",
        "resolucao": "Após ofender mortalmente o governador Antônio Luís da Câmara Coutinho e outros figurões da colônia, Gregório foi preso e deportado para Angola em 1694, de onde retornou doente para morrer em Recife."
    },
    {
        "id": "q19",
        "habilidade": "EM13LP46",
        "dificuldade": "basico",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "O Padre Antônio Vieira defendeu com coragem perante a coroa portuguesa duas causas históricas humanitárias profundamente impopulares entre os colonos de sua época:",
        "alternativas": {
            "a": "A liberdade e proteção dos povos indígenas contra a escravidão e o fim da perseguição inquisitorial aos judeus cristãos-novos.",
            "b": "A privatização total de todas as terras e florestas em favor de mercadores ingleses e holandeses.",
            "c": "A demolição de todas as igrejas de pedra para a construção de estádios desportivos em Lisboa.",
            "d": "A expulsão imediata de todos os padres jesuítas e o encerramento dos colégios religiosos coloniais.",
            "e": "O aumento ilimitado de impostos sobre os pequenos agricultores e a cobrança de dízimos forçados."
        },
        "gabarito": "a",
        "resolucao": "Vieira enfrentou a fúria dos colonos escravistas ao lutar pela liberdade dos indígenas e foi perseguido e preso pela Inquisição por defender os cristãos-novos (judeus convertidos) e seus capitais para o reino."
    },
    {
        "id": "q20",
        "habilidade": "EM13LP01",
        "dificuldade": "basico",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "Nas artes plásticas europeias e no Barroco mineiro brasileiro, a estética barroca encontra perfeita correspondência visual nos contrastes de luz e sombra conhecidos pelo termo italiano de:",
        "alternativas": {
            "a": "Chiaroscuro (claro-escuro), imortalizado pelas pinturas de Caravaggio e pelas esculturas de Aleijadinho.",
            "b": "Cubismo analítico de colagens geométricas e planos sobrepostos sem profundidade.",
            "c": "Puntilhismo impressionista de manchas coloridas ao ar livre sem contornos nítidos.",
            "d": "Arte pop moderna de reprodução serigráfica em massa de produtos de consumo fabril.",
            "e": "Pintura rupestre pré-histórica em paredes de cavernas sem pigmentos de tinta."
        },
        "gabarito": "a",
        "resolucao": "O chiaroscuro (técnica magistral de Caravaggio) espelha visualmente o conflito barroco: a luz da graça divina rasga violentamente as trevas do pecado humano, técnica que culmina no Brasil colonial com as esculturas expressivas de Aleijadinho."
    },

    # =========================================================================
    # NÍVEL INTERMEDIÁRIO (Questões 21 a 40)
    # Foco: Aplicação prática, análise comparativa entre cultismo e conceptismo, recursos e contextos.
    # =========================================================================
    {
        "id": "q21",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "Ao comparar o estilo de Gregório de Matos e o do Padre Antônio Vieira, a crítica literária tradicional estabelece a seguinte distinção de ênfase estética:",
        "alternativas": {
            "a": "Enquanto Gregório explora com virtuosidade o cultismo lírico-sensorial em seus sonetos e sátiras, Vieira consolida-se como o mestre supremo do conceptismo na oratória sacra em prosa.",
            "b": "Gregório dedicou-se unicamente ao teatro clássico de tragédia grega, enquanto Vieira compôs apenas poemas de cordel.",
            "c": "Ambos rejeitaram qualquer preocupação formal para escrever em verso livre moderno sem regras gramaticais.",
            "d": "Vieira foi o inventor das cantigas de amigo em galego-português, enquanto Gregório produziu contos policiais.",
            "e": "Gregório escreveu exclusivamente no idioma latim, enquanto Vieira pregava no dialeto tupi antigo das florestas."
        },
        "gabarito": "a",
        "resolucao": "Embora ambos transitassem pelas duas modalidades, a poesia de Gregório de Matos atinge o ápice na ornamentação metafórica cultista, ao passo que os sermões de Vieira são monumentos de dialética e persuasão conceptista."
    },
    {
        "id": "q22",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "Leia com atenção os versos de Gregório de Matos:\n\n'Nasce o Sol, e não dura mais que um dia,\nDepois da Luz se segue a noite escura,\nEm tristes sombras morre a formosura,\nEm contínuas tristezas a alegria.'\n\nA estrutura poética dessa quadra fundamenta-se estilisticamente em:",
        "alternativas": {
            "a": "Antíteses sistemáticas emparelhadas (Sol/noite, Luz/sombras, formosura/tristeza, alegria/tristezas), demonstrando a breve e fugaz duração da beleza e da felicidade humana.",
            "b": "Um relatório meteorológico objetivo sobre os ciclos astronômicos das estações do ano.",
            "c": "Um elogio entusiástico à eternidade da juventude e à permanência estável de todos os sentimentos.",
            "d": "Uma sequência de ofensas satíricas nominais dirigidas ao governador da capitania da Bahia.",
            "e": "Uma oração fúnebre em latim medieval recitada em um claustro monástico da Europa central."
        },
        "gabarito": "a",
        "resolucao": "O poema desenvolve o topos barroco da transitoriedade: os contrastes antitéticos reforçam a ideia de que todo triunfo terreno traz em seu próprio seio o germe de sua destruição iminente."
    },
    {
        "id": "q23",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "No 'Sermão da Sexagésima', Vieira formula a sua célebre acusação contra os pregadores cultistas de seu tempo:\n\n'Sabeis, cristãos, a que se parece a pregação de hoje em dia? Parece-se aos cometas: os cometas são luzes que espantam, mas não alumiam... Assim são as pregações de hoje: muito brilhantes na aparência, mas frias e sem efeito na alma.'\n\nEssa metáfora dos cometas condena os pregadores que:",
        "alternativas": {
            "a": "Preocupam-se apenas com a ornamentação pomposa e o exibicionismo de palavras difíceis, produzindo assombro passageiro sem gerar verdadeira transformação ética no coração dos fiéis.",
            "b": "Passam a noite estudando cartas celestes e mapas de navegação em observatórios astronômicos.",
            "c": "Recusam-se a celebrar missas rezadas nas catedrais das grandes cidades europeias.",
            "d": "Defendem a destruição de todas as igrejas em favor da adoração exclusiva aos astros celestes.",
            "e": "Exigem que todos os cidadãos de Lisboa façam votos de pobreza perpétua e mendicância."
        },
        "gabarito": "a",
        "resolucao": "Vieira opõe a verdadeira luz evangélica (que aquece, ilumina e converte) ao brilho postiço dos pregadores gongóricos (que buscam aplausos fúteis na corte e deixam os ouvintes moralmente intactos)."
    },
    {
        "id": "q24",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "A linguagem satírica de Gregório de Matos singulariza-se pela incorporação fecunda de termos do cotidiano colonial e do linguajar popular. Essa originalidade linguística manifesta-se através de:",
        "alternativas": {
            "a": "O uso de vocábulos de origem tupi, africana e gírias locais da Bahia (como 'mameluco', 'quindim', 'caranguejo', 'moleque'), mesclados à língua portuguesa culta clássica e ao latim forense.",
            "b": "A adoção exclusiva do francês moderno ensinado na corte real de Paris.",
            "c": "A proibição de qualquer palavra que não constasse nos dicionários clássicos de Roma.",
            "d": "A invenção de uma escrita codificada em símbolos matemáticos sem frases verbais.",
            "e": "O recurso unicamente a termos técnicos de navegação marítima e engenharia naval."
        },
        "gabarito": "a",
        "resolucao": "Gregório de Matos foi o primeiro poeta a abrasileirar a dicção poética, acolhendo em seus versos a polifonia mestiça de Salvador (línguas indígenas, termos bantos e gírias de rua), conferindo espessura histórica local ao texto barroco."
    },
    {
        "id": "q25",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "Durante a pregação alegórica do 'Sermão de Santo Antônio aos Peixes', Vieira recorre ao exemplo dos pequenos peixes voadores para ilustrar a tragédia moral da vaidade humana. A crítica vicentina consiste em:",
        "alternativas": {
            "a": "Demonstrar que, ao tentarem elevar-se acima de sua condição natural e voar como pássaros, os peixes caem nas redes dos marinheiros no convés ou são devorados por aves no ar, punidos pela ambição tola.",
            "b": "Elogiar a capacidade dos peixes de fugirem dos tubarões e colonizarem ilhas de corais distantes.",
            "c": "Aconselhar os marinheiros a abandonarem o barco e nadarem ao lado dos peixes tropicais.",
            "d": "Comprovar que os pássaros marinhos não conseguem capturar presas na superfície das águas.",
            "e": "Exigir que a coroa portuguesa pagasse pensões vitalícias aos pescadores da costa do Maranhão."
        },
        "gabarito": "a",
        "resolucao": "Vieira utiliza a desgraça do peixe-voador como lição moral aos ambiciosos que pretendem subir na hierarquia social por vaidade desmedida: 'Quem muito quer voar sem asas, morre no ar pelas mãos das aves ou no barco pelas mãos dos homens'."
    },
    {
        "id": "q26",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "O tema barroco do 'desengano do mundo' (*desengaño*) encontra-se plenamente ilustrado na poesia de Gregório de Matos quando o poeta:",
        "alternativas": {
            "a": "Desmascara as aparências ilusórias da riqueza, da beleza e do poder social, demonstrando que toda a glória terrena encerra-se inevitavelmente na terra fria da sepultura.",
            "b": "Afirma que o dinheiro acumulado em bancos garante a felicidade perpétua das famílias ricas.",
            "c": "Convoca os cidadãos de Salvador a investirem na compra de imóveis comerciais no porto.",
            "d": "Defende a eternidade biológica da juventude mediante tratamentos estéticos inovadores.",
            "e": "Renuncia à fé cristã para viver como mercador de especiarias no oceano Pacífico."
        },
        "gabarito": "a",
        "resolucao": "O desengano é a revelação amarga de que a vida terrena é um palco de sombras passageiras; ao arrancar as máscaras das honras sociais, o poeta aponta a fragilidade universal da matéria perante a eternidade."
    },
    {
        "id": "q27",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "No 'Sermão do Bom Ladrão', Vieira cita o episódio bíblico de São Dimas (o bom ladrão crucificado ao lado de Cristo) para construir uma das teses mais arrojadas de sua oratória política, afirmando que:",
        "alternativas": {
            "a": "Dimas foi salvo porque confessou seu crime com humildade perante Cristo, ao passo que os governadores mundanos roubam reinos inteiros protegidos por leis e julgamentos injustos, condenando os pobres.",
            "b": "Todos os prisioneiros das cadeias de Lisboa deveriam ser soltos sem julgamento civil.",
            "c": "O imperador de Roma tinha o direito divino de saquear os tesouros das nações conquistadas.",
            "d": "O sacramento da confissão não possuía valor algum para a salvação das almas de criminosos.",
            "e": "Os reis de Portugal deveriam abandonar o trono e viverem como eremitas em florestas distantes."
        },
        "gabarito": "a",
        "resolucao": "Vieira opõe o ladrão humilde que rouba por miséria e alcança o paraíso pelo arrependimento aos poderosos da terra ('ladrões de maior calibre') que praticam a pilhagem sistemática do povo com ar de nobreza e dignidade."
    },
    {
        "id": "q28",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "A respeito do sentimento de culpa e do medo da condenação eterna na lírica religiosa de Gregório de Matos, a crítica literária destaca que o poeta:",
        "alternativas": {
            "a": "Vive o drama angustiado da Contrarreforma, oscilando continuamente entre a atração irresistível dos prazeres da carne e o pavor dilacerante das chamas do inferno.",
            "b": "Rejeita qualquer crença na existência de Deus e dedica-se exclusivamente ao hedonismo ateu.",
            "c": "Afirma ter certeza absoluta e tranquila de sua salvação sem necessidade de penitência ou oração.",
            "d": "Propõe a fundação de uma nova religião baseada no culto aos deuses da mitologia romana.",
            "e": "Escreve sonetos em latim clássico destinados exclusivamente ao papa de Roma."
        },
        "gabarito": "a",
        "resolucao": "Gregório encarna a fratura existencial do homem barroco: o arrependimento sincero não anula a tentação do pecado carnal, criando uma alternância perpétua entre a luxúria mundana e a oração de joelhos diante do crucifixo."
    },
    {
        "id": "q29",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "A respeito do 'Sermão pelo Bom Sucesso das Armas de Portugal contra as de Holanda' (1640), a ousadia oratória do Padre Antônio Vieira atinge proporções dramáticas singulares porque o pregador:",
        "alternativas": {
            "a": "Interpela o próprio Deus em tom de desabafo quase herético, cobrando da Divina Providência a vitória dos católicos portugueses e ameaçando Deus com a solidão de templos vazios caso os hereges protestantes triunfassem.",
            "b": "Convoca os soldados portugueses a se renderem pacificamente perante o exército holandês de Maurício de Nassau.",
            "c": "Defende a expulsão imediata de todos os marinheiros da armada lusa por falta de pagamento de soldos.",
            "d": "Apresenta um relatório financeiro demonstrando o déficit orçamentário da Companhia das Índias Ocidentais.",
            "e": "Proíbe que os fiéis recitem o pai-nosso em língua portuguesa durante o cerco militar da Bahia."
        },
        "gabarito": "a",
        "resolucao": "Na igreja tomada por cidadãos apavorados, Vieira argumenta com Deus com paixão arrebatadora: 'Se nos destruirdes, Senhor, quem cantará vossos louvores nestes templos? Ficarão os altares para pasto de cavalos dos hereges calvinistas!'."
    },
    {
        "id": "q30",
        "habilidade": "EM13LP50",
        "dificuldade": "intermediario",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "Apesar de atacar violentamente a corrupção e a hipocrisia de figuras públicas baianas, a sátira de Gregório de Matos reproduzia preconceitos estruturais de sua época colonial, tais como:",
        "alternativas": {
            "a": "O desprezo aristocrático e o racismo contra pessoas escravizadas, mestiços, indígenas e mulatos, além da xenofobia mordaz contra comerciantes portugueses recém-chegados ('caramurus').",
            "b": "A exigência de reforma agrária radical e a distribuição de títulos nobiliárquicos aos lavradores pobres.",
            "c": "A defesa apaixonada da independência política do Brasil sob o regime de uma república operária.",
            "d": "A proposta de abolição imediata da escravidão com pagamento de indenização aos trabalhadores negros.",
            "e": "O repúdio formal a qualquer tipo de propriedade privada de terras agrícolas ou fazendas de açúcar."
        },
        "gabarito": "a",
        "resolucao": "A sátira de Gregório não era revolucionária moderna: ele pertencia à aristocracia açucareira decadente e seus ataques visavam proteger os privilégios da velha nobreza da terra contra a ascensão de mestiços e mascates reinóis."
    },
    {
        "id": "q31",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "O recurso da 'gradação' (ou clímax) na poesia barroca de Gregório de Matos tem a função expressiva de:",
        "alternativas": {
            "a": "Intensificar progressivamente um sentimento, uma imagem ou uma ideia em direção ao desfecho contundente do poema.",
            "b": "Eliminar as rimas dos quartetos para criar um ritmo quebrado e sem harmonia musical.",
            "c": "Traduzir todas as palavras difíceis do latim para o vocabulário coloquial de crianças da aldeia.",
            "d": "Substituir os versos decassílabos por orações sintáticas curtas em prosa de manual didático.",
            "e": "Provar que a natureza não sofre alterações de temperatura com as mudanças climáticas."
        },
        "gabarito": "a",
        "resolucao": "A gradação organiza os termos em ordem ascendente ou descendente de força (ex: terra, cinza, pó, nada), culminando no choque da aniquilação física perante a passagem do tempo."
    },
    {
        "id": "q32",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "No 'Sermão da Sexagésima', Vieira formula a sua célebre tese dos 'quatro elementos da pregação'. Segundo o orador jesuíta, para que a palavra de Deus produza efeito duradouro, é indispensável que:",
        "alternativas": {
            "a": "O pregador e a palavra estejam em perfeita harmonia ética: a voz há de pregar aos ouvidos com palavras verdadeiras e a vida há de pregar aos olhos com exemplos retos de conduta moral.",
            "b": "O sermão seja impresso em tipografias mecânicas e distribuído gratuitamente nas feiras da cidade.",
            "c": "O orador use trajes luxuosos bordados a ouro e prata para deslumbrar os fiéis presentes.",
            "d": "A apresentação seja acompanhada por orquestras sinfônicas completas e corais barrocos italianos.",
            "e": "Os ouvintes sejam obrigados a jejuar por três dias consecutivos antes de entrarem na igreja."
        },
        "gabarito": "a",
        "resolucao": "Vieira sintetiza o drama ético da pregação: 'As palavras hão de ser como as estrelas: luzentes e fixas. Mas como hão de converter os pregadores aos pecadores se as suas palavras dizem uma coisa e as suas obras dizem outra?'."
    },
    {
        "id": "q33",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "No soneto religioso 'Buscando a Cristo', Gregório de Matos expressa a angústia de encontrar o Salvador vivo no madeiro da cruz. A tensão central do poema reside em:",
        "alternativas": {
            "a": "A perplexidade do pecador indigno perante os braços abertos de Cristo que acolhem o pecador em vez de castigá-lo com raios de justiça divina.",
            "b": "A recusa de Cristo em ouvir as súplicas dos homens por considerá-los ingratos e desobedientes.",
            "c": "A decisão do poeta de fugir da presença de Deus para não se submeter às regras do confessionário.",
            "d": "O desejo de que a cruz de madeira fosse substituída por monumentos de mármore dourado.",
            "e": "A acusação de que os discípulos de Jesus abandonaram o mestre para buscarem ouro na Ásia."
        },
        "gabarito": "a",
        "resolucao": "O poema dialoga com o crucifixo: 'A vós correndo vou, braços sagrados, / Nessa cruz estendidos e abertos...'; a generosidade infinita do sacrifício divino desconcerta a consciência culpada do pecador barroco."
    },
    {
        "id": "q34",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "Na censura aos vícios humanos no 'Sermão de Santo Antônio aos Peixes', Vieira adverte os peixes pequenos que são facilmente capturados pelos pescadores através do estratagema da 'isca'. Sob a ótica moral do sermão, a isca simboliza:",
        "alternativas": {
            "a": "As tentações mundanas, as riquezas fáceis e as falsas honras que enganam os seres humanos, escondendo o anzol da perdição espiritual sob a aparência atraente do prazer passageiro.",
            "b": "O alimento saudável recomendado pelos médicos para o desenvolvimento físico das crianças.",
            "c": "Os regulamentos comerciais promulgados pela coroa portuguesa para a exportação de bacalhau.",
            "d": "As moedas de ouro doadas pelos fiéis nas caixas de esmola das confrarias religiosas.",
            "e": "Os livros didáticos utilizados no ensino de gramática nos seminários da Companhia de Jesus."
        },
        "gabarito": "a",
        "resolucao": "Vieira constrói uma clássica alegoria moral: o peixe engole a isca saborosa cego pela gula e descobre tarde demais que dentro dela estava o anzol de ferro da morte; assim agem os homens seduzidos pelo pecado mundano."
    },
    {
        "id": "q35",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "O conceito retórico barroco da 'agudeza' (*agudeza y arte de ingenio*, teorizado pelo espanhol Baltasar Gracián) define a capacidade poética e oratória de:",
        "alternativas": {
            "a": "Estabelecer conexões surpreendentes, sutis e inesperadas entre ideias ou objetos aparentemente distantes e inconciliáveis.",
            "b": "Decorar longas passagens de enciclopédias antigas para repeti-las em banquetes palacianos.",
            "c": "Falar em tom de voz extremamente agudo para ser ouvido por multidões em praças abertas.",
            "d": "Cortar folhas de pergaminho com facas afiadas para a encadernação de livros raros de arquivo.",
            "e": "Escrever peças teatrais em silêncio fúnebre sem que nenhum ator profira qualquer diálogo."
        },
        "gabarito": "a",
        "resolucao": "A agudeza barroca é o triunfo da inteligência engenhosa: descobrir relações ocultas e analogias ousadas onde o senso comum via apenas contradição banal, fascinando a mente do receptor."
    },
    {
        "id": "q36",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "A respeito da dimensão profética da obra de Vieira, expressa no tratado inacabado 'História do Futuro' e nas 'Esperanças de Portugal', o jesuíta defendia a tese messiânica de:",
        "alternativas": {
            "a": "O Quinto Império, a crença sebastianista e profética de que Portugal estava predestinado por Deus a liderar um império universal de paz espiritual e justiça sobre a terra.",
            "b": "A extinção definitiva de todas as línguas ocidentais em favor da adoção obrigatória do hebraico clássico.",
            "c": "A destruição de todas as cidades litorâneas por maremotos cósmicos enviados por cometas celestes.",
            "d": "A vitória pacífica da República Francesa sobre todas as monarquias absolutistas da Europa medieval.",
            "e": "O retorno da humanidade ao modo de vida pré-histórico das cavernas sem escrita ou leis civis."
        },
        "gabarito": "a",
        "resolucao": "Inspirando-se nas profecias de Daniel e do Bandarra, Vieira aliou o Sebastianismo à teologia jesuítica, sonhando com o 'Quinto Império' espiritual sob a liderança do monarca português ressurgido."
    },
    {
        "id": "q37",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "No famoso soneto que começa com 'Discreta e formosíssima Maria', Gregório de Matos dedica-se a convencer a jovem mulher amada a ceder aos galanteios amorosos. O argumento central do poeta funda-se no princípio de que:",
        "alternativas": {
            "a": "A beleza da juventude é passageira e a velhice transforma as flores viçosas em terra fria; portanto, a mulher deve aproveitar a mocidade enquanto o tempo permite.",
            "b": "O casamento civil em cartório deve ser evitado por causar despesas financeiras com taxas alfandegárias.",
            "c": "A amada deve abandonar a corte e ingressar em uma ordem religiosa de freiras enclausuradas.",
            "d": "A virtude moral de uma mulher é eterna e nunca sofre o desgaste dos anos ou do envelhecimento.",
            "e": "Os poetas da Bahia eram homens ricos que podiam garantir palácios de ouro às suas esposas."
        },
        "gabarito": "a",
        "resolucao": "O poema é uma das mais belas variações do 'carpe diem' barroco: 'Gosa, gosa da flor da mocidade, / Que o tempo trota a toda ligeireza, / E imprime em toda a flor sua pisada'."
    },
    {
        "id": "q38",
        "habilidade": "EM13LP46",
        "dificuldade": "intermediario",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "Ao destacar as virtudes admiráveis das espécies aquáticas no 'Sermão de Santo Antônio aos Peixes', qual qualidade Vieira elogia com entusiasmo nos peixinhos conhecidos como 'quatro-olhos'?",
        "alternativas": {
            "a": "O fato de possuírem visão dobrada, olhando simultaneamente para cima (vigiando as aves do céu) e para baixo (vigiando os perigos do mar), servindo de exemplo aos homens que devem olhar para o céu (Deus) e para a terra (o dever moral).",
            "b": "A capacidade de nadarem em águas congeladas do polo sul sem sofrerem de hipotermia biológica.",
            "c": "O hábito de cavarem túneis subterrâneos nas areias das praias para guardarem tesouros marinhos.",
            "d": "A facilidade de se transformarem em pedras marinhas para despistar os pescadores de barcos a remo.",
            "e": "A força de suas barbatanas de aço capazes de quebrar redes de pesca tecidas em fios de algodão."
        },
        "gabarito": "a",
        "resolucao": "Vieira elogia a vigilância ética dos quatro-olhos: eles ensinam aos cristãos a lição da prudência permanente contra as tentações terrenas e a necessidade de manter o olhar fixo na salvação celeste."
    },
    {
        "id": "q39",
        "habilidade": "EM13LP45",
        "dificuldade": "intermediario",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "A respeito da circulação manuscrita da poesia de Gregório de Matos durante o século XVII, é fato historicamente comprovado que:",
        "alternativas": {
            "a": "O poeta nunca publicou nenhum livro impresso em vida; seus versos circulavam de mão em mão em cópias manuscritas anônimas ou eram decorados e cantados na voz do povo.",
            "b": "Todas as suas obras foram publicadas em luxuosas edições impressas pela tipografia da coroa em Lisboa.",
            "c": "O autor vendeu seus direitos autorais para livrarias comerciais de Paris em troca de moedas de prata.",
            "d": "Seus manuscritos foram arquivados em segredo nos cofres de bancos holandeses em Amsterdã.",
            "e": "A população baiana era 100% alfabetizada e comprava folhetins semanais com as poesias do autor."
        },
        "gabarito": "a",
        "resolucao": "Não havia imprensa no Brasil colonial no século XVII; a poesia de Gregório circulava de forma clandestina em folhas volantes e cadernos apógrafos, o que gerou debates filológicos sobre a autenticidade de alguns textos no século XX."
    },
    {
        "id": "q40",
        "habilidade": "EM13LP02",
        "dificuldade": "intermediario",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "No Brasil do século XVIII, a estética barroca conheceu uma extraordinária floração tardia nas cidades históricas de Minas Gerais (Ouro Preto, Mariana, Congonhas). O grande gênio artístico desse período que uniu escultura, entalhe e arquitetura sacra foi:",
        "alternativas": {
            "a": "Antônio Francisco Lisboa (o Aleijadinho).",
            "b": "Manuel da Costa Ataíde (o Mestre Ataíde).",
            "c": "José Joaquim da Rocha.",
            "d": "Victor Meirelles de Lima.",
            "e": "Almeida Júnior de Itu."
        },
        "gabarito": "a",
        "resolucao": "Aleijadinho (1738-1814) é o ápice do Barroco e Rococó mineiro, célebre pelas esculturas em pedra-sabão dos Doze Profetas e pelos passos da Paixão em Congonhas do Campo."
    },

    # =========================================================================
    # NÍVEL DIFÍCIL (Questões 41 a 60)
    # Foco: Resoluções em duas etapas lógicas (- **Etapa 1:** e - **Etapa 2:**),
    # rigor filológico, análise intertextual e contextualização sociopolítica.
    # =========================================================================
    {
        "id": "q41",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "Analise a tessitura conceitual do soneto religioso de Gregório de Matos:\n\n'Pequei, Senhor; mas não porque hei pecado,\nDa vossa alta clemência me despido;\nPorque quanto mais tenho delinquido,\nVos tenho a perdoar mais empenhado.\n\nSe basta a vos irar tanto pecado,\nA abrandar-vos sobeja um só gemido:\nQue a mesma culpa, que vos tem ofendido,\nVos tem para o perdão lisonjeado.'\n\nSob o ponto de vista da retórica da argumentação barroca, o eu lírico constrói uma estratégia discursiva baseada em:",
        "alternativas": {
            "a": "Um raciocínio silogístico e conceptista ousado, no qual a gravidade da própria culpa é convertida em pré-requisito indispensável para a manifestação plena da glória redentora de Cristo, forçando logicamente o perdão divino como cumprimento da essência salvífica de Deus.",
            "b": "Uma declaração de submissão covarde que renuncia ao raciocínio lógico em favor do pânico cego perante as penas do inferno.",
            "c": "Uma acusação caluniosa contra as autoridades eclesiásticas da cúria régia por terem inventado a doutrina do pecado original.",
            "d": "A exigência jurídica de que o perdão das faltas morais fosse concedido mediante pagamento de taxas cartorárias em dinheiro.",
            "e": "A negação da existência do pecado e a defesa do ateísmo como única postura digna da razão moderna renascentista."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar a mecânica silogística da premissa: Cristo é o Redentor do mundo; o ofício do Redentor é perdoar faltas graves; logo, quem mais pecou oferece a Cristo a matéria mais perfeita e abundante para exercer a sua redenção.\n- **Etapa 2:** Interpretar a audácia barroca: o poeta não se humilha simplesmente na poeira; ele 'empenha' (obriga/compromete) a Deus pelo rigor da teologia da graça; o perdão deixa de ser favor imerecido e torna-se a confirmação necessária da identidade misericordiosa do próprio Criador."
    },
    {
        "id": "q42",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "No início do 'Sermão da Sexagésima', Vieira formula o enigma que servirá de alicerce dialético a toda a sua argumentação:\n\n'Se a palavra de Deus é tão eficaz e tão poderosa, como vemos hoje em dia tantos sermões e tão pouco fruto?... Ou o fruto depende do pregador, ou depende do ouvinte, ou depende de Deus. De Deus não pode ser, porque Deus quer a salvação de todos... Do ouvinte também não parece ser... Logo, o fruto depende do pregador.'\n\nEssa introdução é estruturada segundo a técnica retórica aristotélica da:",
        "alternativas": {
            "a": "Dedução por eliminação dialética e método demonstrativo, na qual o orador exclui sucessivamente as hipóteses falsas para encurralar os pares e demonstrar que a ineficácia espiritual decorre exclusivamente da vaidade e dos desvios dos próprios pregadores.",
            "b": "Descritividade poética impressionista que busca apenas sugerir emoções difusas sem qualquer compromisso com a lógica.",
            "c": "Sátira agressiva medieval utilizando insultos chulos para humilhar os fiéis reunidos na capela real.",
            "d": "Narração de ficção científica com viagens no tempo e previsões astronômicas de eclipses solares.",
            "e": "Colagem fragmentada de notícias jornalísticas sem conexão temática ou conclusão moral compreensível."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a arquitetura lógica: Vieira arma um dilema tripartido clássico (Deus, ouvinte, pregador); afasta a culpa de Deus (dogma da bondade infinita) e do ouvinte (demonstrando que na história bíblica homens rudes convertiam-se ao ouvirem os apóstolos).\n- **Etapa 2:** Concluir a demonstração conceptista: ao restar apenas a terceira variável, Vieira fecha a armadilha lógica sobre os padres da corte; o problema não está no Evangelho nem no povo, mas nos pregadores cultistas que transformaram o púlpito em teatro de vaidades acadêmicas."
    },
    {
        "id": "q43",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "Leia o desfecho do soneto 'A Instabilidade das Cousas do Mundo', de Gregório de Matos:\n\n'O Sol caminha a passos de gigante,\nA lua cresce e míngua em cada mês;\nO tempo voa célere e constante,\nE a vida foge sem parar de vez:\n\nSe tudo muda, nada há que dure,\nQue a mesma morte à vida dá firmeza:\nÓ desengano, que a razão procure,\nQue o pó na cinza vence a natureza!'\n\nSob a perspectiva da ontologia barroca, o verso paradoxal 'Que a mesma morte à vida dá firmeza' encerra o seguinte sentido filosófico:",
        "alternativas": {
            "a": "A única certeza inabalável e estável em um mundo de metamorfoses perpétuas é a própria Morte; ao nivelar todas as vaidades humanas e transformar o corpo em pó, ela converte-se no único referencial absoluto de verdade e desengano perante a instabilidade universal.",
            "b": "A morte biológica é um evento ilusório que pode ser evitado através de práticas espirituais e dietas naturais.",
            "c": "A vida humana é eterna e os bens materiais adquiridos no mundo terreno sobrevivem intactos na sepultura.",
            "d": "A natureza foi corrompida pela Revolução Industrial e pela queima de combustíveis fósseis poluentes.",
            "e": "O poeta prefere a mentira agradável das honras sociais à contemplação lúcida da transitoriedade do tempo."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Desvendar o paradoxo aparente: como pode a morte (fim da vida) conferir firmeza à existência? No cosmos barroco, tudo corre e se esvai (o sol, a lua, a flor, a mocidade); nada tem permanência substancial.\n- **Etapa 2:** Fixar a conclusão metafísica: apenas a morte não muda; sua certeza inelutável é a única âncora fixa da condição humana; ao aceitar essa verdade amarga ('o desengano'), o homem liberta-se das ilusões passageiras e busca a salvação espiritual duradoura."
    },
    {
        "id": "q44",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "No 'Sermão de Santo Antônio aos Peixes' (Capítulo IV), Vieira faz uma advertência contundente aos peixes grandes que se alimentam vorazmente dos pequenos:\n\n'Vedes vós todo aquele mar tão largo e tão fundo? Pois não há nele bicho tão grande que não caiba na boca de outro maior, nem peixe tão pequeno que não coma outro mais pequeno... Mas o pior de tudo é que os homens do Maranhão são peixes em terra: comem-se uns aos outros vivos, e não como os peixes, que comem os mortos; estes comem os vivos!'\n\nA contundência dessa passagem fundamenta-se no recurso retórico de:",
        "alternativas": {
            "a": "Uma transposição alegórica cáustica da ordem zoológica para o sistema colonial escravista, na qual a canibalização dos colonos contra os indígenas e trabalhadores pobres é denunciada como uma monstruosidade moral pior do que a predação animal natural.",
            "b": "Uma aula descritiva de biologia marinha sobre a cadeia alimentar nos recifes de corais da costa atlântica.",
            "c": "A defesa apaixonada da colonização predatória como único modelo possível de enriquecimento do império luso.",
            "d": "Um convite poético para que os cidadãos de São Luís do Maranhão consumissem apenas carne bovina e frango.",
            "e": "Uma homenagem solene à bondade e generosidade dos grandes fazendeiros e governadores da capitania."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a progressão alegórica: Vieira parte da observação da crueldade implacável da natureza ('os grandes comem os pequenos') e a eleva ao plano social dos colonos do Maranhão.\n- **Etapa 2:** Evidenciar o golpe moral: a frase 'comem os homens vivos' denuncia a escravização dos indígenas e a espoliação dos desvalidos; os colonos são piores do que feras marinhas irracionais porque canibalizam o trabalho, a liberdade e a vida de seus semelhantes sob a luz do dia."
    },
    {
        "id": "q45",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "Em uma célebre sátira contra o governador Antônio Luís da Câmara Coutinho, Gregório de Matos constrói versos de impiedosa zombaria física e moral:\n\n'O focinho de porco, o olho de gato,\nA orelha de lebre, a pata de cão;\nNa cara, na fala, na condição,\nÉ o diabo cuspido e esculpido em retrato.'\n\nEssa composição ilustra o procedimento satírico da 'animalização' (ou zoomorfização grotesca), cuja função discursiva e política consiste em:",
        "alternativas": {
            "a": "Rebaixar o corpo do governante absolutista, despojando a autoridade régia de sua aura sagrada e solene para exibi-la perante a comunidade colonial como um monstro ridículo, predatório e moralmente disforme.",
            "b": "Elogiar as habilidades diplomáticas do governador em negociar tratados comerciais com as nações vizinhas.",
            "c": "Instruir os lavradores baianos sobre o cruzamento genético de animais domésticos em fazendas de gado.",
            "d": "Propor que todas as autoridades coloniais adotassem animais de estimação em suas residências oficiais.",
            "e": "Exigir a canonização de autoridades civis pelo papa em razão de seus serviços generosos aos pobres."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar o recurso grotesco carnavalesco: Gregório decompõe a figura pública em traços de animais vis (porco, gato, lebre, cão), subvertendo a dignidade imperial do representante do rei de Portugal.\n- **Etapa 2:** Analisar a eficácia da desmoralização satírica: na colônia sem jornais livres, a sátira oral e manuscrita funcionava como contra-poder clandestino; ao transformar o tirano em caricatura risível, o poeta libertava a comunidade do medo e desmascarava a violência do arbítrio governamental."
    },
    {
        "id": "q46",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "No 'Sermão pelo Bom Sucesso das Armas de Portugal contra as de Holanda' (1640), Vieira atinge o clímax dramático de sua argumentação apelando para a relação entre o Criador e a Sua própria glória terrena:\n\n'Se nos castigais, Senhor, fazei-o com a vossa mão e não com a dos hereges calvinistas... Se vencerem os holandeses, que dirão as nações pagãs? Dirão que o vosso braço não pôde socorrer a vossa gente! Olhai pela vossa honra, Senhor, se não olhais pelo nosso sangue!'\n\nA extrema audácia dessa fala reside primariamente em:",
        "alternativas": {
            "a": "Inverter as posições da oração tradicional, na qual o orador jesuíta quase assume a postura de conselheiro e advogado de Deus, apelando para o ciúme divino de Sua própria reputação histórica para constranger a Providência a intervir militarmente em favor dos portugueses.",
            "b": "Defender a rendição imediata das tropas lusas perante o príncipe holandês e a conversão de todos ao protestantismo.",
            "c": "Declarar que Deus não se importa com a sorte das nações humanas e que as guerras são fruto do acaso cego.",
            "d": "Propor a queima de todos os estandartes militares em favor de um tratado de paz pacífica incondicional.",
            "e": "Exigir o pagamento de indenizações financeiras da coroa holandesa à Igreja Católica em moedas de ouro puro."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a retórica de confronto vicentina: Vieira não implora piedade passiva; ele transporta a disputa militar para o tribunal da reputação cósmica de Deus, advertindo o Criador sobre as consequências políticas de Sua omissão.\n- **Etapa 2:** Analisar o conceito barroco de Providência: sob a lógica conceptista, a vitória dos protestantes seria uma vergonha para a glória do Catolicismo perante o mundo pagão; Vieira obriga Deus a agir não por mérito dos portugueses pecadores, mas pela honra imaculada do próprio Nome Divino."
    },
    {
        "id": "q47",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "Na poesia lírica amorosa de Gregório de Matos, observa-se frequentemente a presença do conflito entre o idealismo platônico renascentista e o sensualismo barroco. Essa cisão manifesta-se formal e tematicamente quando o poeta:",
        "alternativas": {
            "a": "Eleva a mulher como anjo celestial de virtudes puras nos quartetos, mas desce nos tercetos à atração febril do corpo carnal, dilacerado pela consciência da culpa cristã e pelo desejo sensorial incontrolável.",
            "b": "Nega a existência de relacionamentos amorosos e defende a extinção biológica da espécie humana.",
            "c": "Afirma que o casamento é um contrato civil puramente comercial que dispensa o afeto mútuo entre esposos.",
            "d": "Traduz poemas de cavalaria medievais para serem recitados durante os exercícios de artilharia naval.",
            "e": "Comemora a indiferença absoluta perante a beleza feminina por considerá-la feia e desprovida de graça."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar o descompasso com o Classicismo: Camões ainda buscava harmonizar a Ideia e o Desejo através do neoplatonismo; no Barroco de Gregório, a síntese rompeu-se em dualismo inconciliável.\n- **Etapa 2:** Analisar a dinâmica do poema: o eu lírico deseja a transcendência espiritual, mas seu corpo arde no chão colonial; o amor não é contemplação serena, mas combate angustiado entre a aspiração à santidade e a rendição culposa à carne."
    },
    {
        "id": "q48",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "A respeito do conceito de 'Metáfora Continuada' (ou Alegoria) na prosa oratória do Padre Antônio Vieira, a crítica literária destaca que esse recurso atua em seus sermões como:",
        "alternativas": {
            "a": "Um sistema arquitetônico orgânico no qual uma imagem bíblica inicial (como o trigo e o joio, a semeadura ou os peixes) é desdobrada em todas as suas ramificações e implicações éticas ao longo de todo o texto, sustentando a coesão demonstrativa do discurso.",
            "b": "Uma sequência caótica de piadas populares que desconcertam o ouvinte sem qualquer ligação entre os parágrafos.",
            "c": "A inclusão de termos científicos incompreensíveis com a intenção deliberada de confundir as autoridades do reino.",
            "d": "A reprodução mecânica de ditados populares sem qualquer reflexão teológica ou conexão com a fé católica.",
            "e": "O uso de rimas emparelhadas em todas as frases para fazer o sermão soar como uma peça musical lírica."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Definir a mecânica da metáfora continuada: Vieira não usa figuras de linguagem como adereços soltos; ele escolhe um núcleo metafórico no Evangelho e extrai dele cada nuance teológica e sociológica de modo sistemático.\n- **Etapa 2:** Reconhecer o rigor conceptista: em Vieira, a alegoria é máquina de convencer; cada peixe, cada grão de trigo ou cada galho da árvore bíblica corresponde com exatidão a um vício moral dos homens de seu tempo, conferindo força inabalável à sua pregação."
    },
    {
        "id": "q49",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "Analise o fragmento do soneto 'A Maria dos Povos', de Gregório de Matos:\n\n'Discreta, e formosíssima Maria,\nEnquanto gosa da gentil frescura,\nDa formosura gosa, que não dura,\nQue o tempo breve a tudo desafia.'\n\nSob o ponto de vista da tradição lírica ocidental, esse soneto estabelece diálogo intertextual direto com qual tradição poética renascentista e clássica?",
        "alternativas": {
            "a": "Com os sonetos de Luís de Camões ('Mudam-se os tempos') e de Garcilaso de la Vega ('En tanto que de rosa y azucena'), atualizando o topos clássico do 'collige, virgo, rosas' (colhe, virgem, as rosas) em chave barroca de urgência e desengano.",
            "b": "Com as cantigas satíricas galego-portuguesas de maldizer que agrediam fidalgas da corte imperial de D. Dinis.",
            "c": "Com a poesia épica das epopeias homéricas da Grécia antiga que narravam a guerra e a queda de Troia.",
            "d": "Com os manifestos surrealistas do início do século XX sobre o automatismo psíquico e os sonhos profundos.",
            "e": "Com as fábulas moralistas medievais em latim que explicavam o comportamento dos animais selvagens nas florestas."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Mapear a genealogia poética: o convite à mulher jovem para que goze da beleza antes que o tempo a destrua vem da Antiguidade (Horácio e Ausônio) e foi consagrado no Renascimento por Petrarca, Garcilaso e Camões.\n- **Etapa 2:** Identificar a inflexão barroca: Gregório acentua a agressividade do tempo ('o tempo trota', 'imprime sua pisada', 'converte em terra, em cinza, em pó'); a ternura renascentista dá lugar à urgência dramática da decomposição carnal inevitável."
    },
    {
        "id": "q50",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "Em sua reflexão moral sobre os animais aquáticos no 'Sermão de Santo Antônio aos Peixes', ao analisar o peixe 'Rêmora', Vieira estabelece uma analogia brilhante com a força da virtude cristã na vida pública. A rêmora é louvada porque:",
        "alternativas": {
            "a": "Sendo pequenina no tamanho físico, tem a capacidade lendária de frear e deter o ímpeto violento de grandes navios no mar, simbolizando o poder da palavra da Igreja e da justiça moral em conter a fúria dos tiranos e poderosos.",
            "b": "Nada mais velozmente do que todos os monstros marinhos do oceano Índico.",
            "c": "Alimenta-se exclusivamente de sementes aromáticas caídas das árvores tropicais.",
            "d": "Ensina aos pescadores a arte da navegação à vela durante tempestades noturnas.",
            "e": "Consegue respirar ar puro na terra firme e viver como animal doméstico nas aldeias."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Recuperar o mito naturalista clássico: Plínio e a tradição marítima afirmavam que a rêmora conseguia imobilizar galeões inteiros prendendo-se ao leme das embarcações.\n- **Etapa 2:** Analisar a conversão ética conceptista: Vieira transforma a pequena rêmora em espelho de Santo Antônio e dos profetas; um homem fraco e isolado, quando munido da retidão moral de Deus, tem a força de deter os abusos de reis, frotas e impérios inteiros."
    },
    {
        "id": "q51",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "Em vários sonetos satíricos, Gregório de Matos ironiza a decadência das famílias da nobreza açucareira baiana que, tendo empobrecido, precisavam recorrer a casamentos de conveniência com homens novos enriquecidos no comércio. Essa denúncia social fundamenta-se na seguinte contradição histórica:",
        "alternativas": {
            "a": "O choque entre a antiga ordem estamental baseada no sangue e na fidalguia tradicional e a emergente força mercantil burguesa do dinheiro, que comprava brasões e títulos nobiliárquicos através de dotes matrimoniais.",
            "b": "A recusa de todos os cidadãos da Bahia em pagarem impostos sobre a farinha de mandioca e o sal marinho.",
            "c": "A assinatura de tratados internacionais que tornavam a cidade de Salvador dependente de empréstimos da Suíça.",
            "d": "A decisão de todas as famílias ricas de abandonarem suas casas para viverem em canoas fluviais nos rios.",
            "e": "O desaparecimento total de qualquer moeda ou transação financeira em todo o território colonial brasileiro."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Contextualizar a crise do açúcar no século XVII: com a concorrência das Antilhas e a expulsão dos holandeses, os senhores de engenho baianos endividaram-se profundamente com comerciantes reinóis.\n- **Etapa 2:** Analisar a fúria satírica de Gregório: o poeta zomba dos 'caramurus' e nobres arruinados que trocam suas filhas por ouro de mercadores de origem judaica ou mascate; sua sátira testemunha o desmoronamento do feudalismo colonial sob a força irresistível do capital mercantil."
    },
    {
        "id": "q52",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "No 'Sermão da Sexagésima', Vieira formula o seu célebre juízo sobre a relação entre o estilo dos pregadores e a eficácia da conversão dos ouvintes:\n\n'Os cultistas pregam para serem admirados; os conceptistas pregam para serem entendidos; mas os verdadeiros apóstolos de Cristo pregam para salvar.'\n\nEssa hierarquia discursiva estabelecida por Vieira demonstra que, em seu pensamento teológico e estético:",
        "alternativas": {
            "a": "A retórica e a eloquência linguística não devem ser fins em si mesmas, mas instrumentos pragmáticos a serviço da eficácia moral e da salvação espiritual da comunidade de ouvintes.",
            "b": "O estudo da gramática e da lógica deve ser abolido dos colégios e universidades religiosas.",
            "c": "Os sacerdotes devem calar-se no púlpito para permitir que os fiéis dancem ao som de violas populares.",
            "d": "A língua castelhana deve ser adotada como o único idioma litúrgico permitido em todas as missas da corte.",
            "e": "A arte da oratória sagrada destina-se unicamente a entreter a nobreza com poesias cômicas e charadas."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a crítica ao esteticismo ocioso: Vieira condena a arte pela arte no púlpito sagrado; quem fala em labirintos de metáforas busca aplauso fútil dos salões régios e esquece o dever evangélico de tocar a consciência.\n- **Etapa 2:** Afirmar o imperativo ético da comunicação: para Vieira, o discurso só atinge sua grandeza quando a forma subordinar-se à ação prática transformadora; a clareza oratória é dever moral de quem tem a responsabilidade de guiar almas."
    },
    {
        "id": "q53",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "A respeito do poema sacro de Gregório de Matos intitulado 'A Jesus Cristo Nosso Senhor no dia de sua Paixão', o poeta contempla a imagem do crucifixo com uma intensidade plástica extraordinária. Essa aproximação entre poesia e artes visuais materializa o princípio clássico de Horácio:",
        "alternativas": {
            "a": "'Ut pictura poesis' (a poesia deve ser como a pintura), traduzindo em palavras verbais os contrastes de sangue, feridas, sombra e luz característicos do 'chiaroscuro' barroco das artes visuais.",
            "b": "O rompimento absoluto com todas as tradições de pintura religiosa da Europa ocidental.",
            "c": "A proibição de que os fiéis contemplassem crucifixos de madeira esculpida em templos católicos.",
            "d": "A defesa do teatro grego clássico como o único modelo legítimo de representação da paixão divina.",
            "e": "A invenção de fotografias impressas em papel vegetal durante as cerimônias da semana santa."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Articular a correspondência das artes no Barroco: o poeta barroco pinta com palavras; cada verso de Gregório diante do crucifixo descreve a chaga, o sangue que escorre, o rosto pálido e a escuridão do Calvário com densidade quase escultural.\n- **Etapa 2:** Relacionar com a devoção dos sentidos: seguindo os 'Exercícios Espirituais' de Santo Inácio de Loyola, o poema exige do leitor uma 'composição de lugar' sensorial, fazendo-o quase tocar a carne ferida de Cristo para despertar a comoção e o arrependimento sincero."
    },
    {
        "id": "q54",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "A prisão do Padre Antônio Vieira pela Inquisição em Coimbra (1665 a 1667) e a cassação temporária de sua faculdade de pregar deveram-se prioritariamente a qual aspecto de sua atividade intelectual e política?",
        "alternativas": {
            "a": "Às suas teses messiânicas e sebastianistas sobre o Quinto Império, contidas em cartas proféticas, e à sua corajosa defesa econômica e civil dos cristãos-novos (judeus convertidos) perante o Santo Ofício.",
            "b": "À acusação formal de ter praticado pirataria marítima e saqueado navios mercantes de bandeira espanhola.",
            "c": "Ao fato de ter traduzido a Bíblia sagrada para a língua francesa e distribuído em feiras populares.",
            "d": "À sua recusa em pronunciar sermões em língua portuguesa durante as solenidades da Páscoa.",
            "e": "À sua participação em sociedades secretas que conspiravam para assassinar o monarca de Portugal."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Identificar os inimigos de Vieira na Inquisição: o Santo Ofício português lucrava com o confisco dos bens dos cristãos-novos processados por heresia judaizante; Vieira propôs ao rei D. João IV abolir esses confiscos para salvar a economia do reino com os capitais mercantis.\n- **Etapa 2:** Analisar o pretexto teológico: irritados com a influência política de Vieira, os inquisidores usaram seus manuscritos messiânicos (as profecias de Bandarra e o Quinto Império) para processá-lo por heresia e calar temporariamente a voz mais brilhante da época."
    },
    {
        "id": "q55",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "No famoso soneto que se inicia com 'Carregado de mim ando no mundo', Gregório de Matos condensa a experiência da fragmentação psicológica e moral do sujeito barroco. Essa aflição existencial decorre do fato de que:",
        "alternativas": {
            "a": "O eu lírico reconhece que seu maior e mais temível adversário não são os inimigos externos, mas sim as suas próprias fraquezas interiores, paixões contraditórias e o peso insuportável de sua própria consciência culpada.",
            "b": "O poeta precisava carregar sacos pesados de farinha de trigo pelas ladeiras da cidade de Salvador.",
            "c": "As leis da colônia obrigavam os nobres a transportarem baús com ouro para pagar impostos régios.",
            "d": "O autor sofria de enfermidades físicas musculares que o impediam de caminhar sem o apoio de criados.",
            "e": "A corte de Lisboa havia confiscado todas as caravelas do porto e proibido a pesca artesanal de peixes."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar a metáfora do fardo interior: 'Carregado de mim ando no mundo, / E o peso de mim mesmo me desconsola...'; o eu não consegue escapar de si mesmo; o corpo e a mente são o campo de batalha de seus próprios impulsos pecadores.\n- **Etapa 2:** Conectar com a modernidade subjetiva do Barroco: Gregório antecipa a autoanálise dilacerada da poesia existencial; a lucidez não traz paz, mas a percepção dolorosa de que o homem é prisioneiro de suas próprias contradições afetivas e éticas."
    },
    {
        "id": "q56",
        "habilidade": "EM13LP46",
        "dificuldade": "dificil",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "No Canto final do 'Sermão de Santo Antônio aos Peixes', Vieira conclui a sua pregação com uma oração aos animais marinhos que resume a essência pedagógica de sua obra:\n\n'Ide, pois, peixes, louvai a Deus que vos criou com tanta formosura; e se os homens vos perseguem, lembrai-vos de que muito mais perseguem eles a Deus com os seus pecados.'\n\nEssa exortação final cumpre a função retórica de:",
        "alternativas": {
            "a": "Encerrar a alegoria moral deixando uma lição indelével gravada na mente dos ouvintes humanos: se até as feras mudas do oceano cumprem a sua vocação de louvor ao Criador, a humanidade racional deveria envergonhar-se de sua crueldade e de seus desvios morais.",
            "b": "Propor que todas as comunidades costeiras abandonassem a religião cristã para praticarem rituais marinhos.",
            "c": "Exigir que a tripulação das caravelas libertasse todos os peixes presos em aquários nos navios régios.",
            "d": "Comprovar que os animais marinhos sabiam rezar orações em latim clássico perante as capelas da praia.",
            "e": "Despedir-se dos ouvintes com uma bênção formal que isentava os colonos de qualquer pecado anterior."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Compreender a mecânica do espelhamento moral: durante todo o sermão, os peixes funcionaram como espelho invertido da sociedade colonial; a obediência da natureza irracional envergonha a desobediência do homem dotado de razão.\n- **Etapa 2:** Concluir o impacto oratório: Vieira atinge o coração da plateia sem acusar diretamente os presentes pelos nomes; a beleza dos animais marinhos converte-se em condenação implacável da ganância e da hipocrisia dos colonizadores do Maranhão."
    },
    {
        "id": "q57",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "A respeito da sátira de Gregório de Matos intitulada 'Definição da Cidade da Bahia', leia atentamente os versos:\n\n'A cada canto um grande conselheiro,\nQue nos quer governar cabana, e vinha;\nNão sabem governar sua cozinha,\nE podem governar o mundo inteiro.'\n\nEssa estrofe apresenta uma extraordinária atualidade sociopolítica ao denunciar o vício universal de:",
        "alternativas": {
            "a": "A arrogância pretensiosa e a incompetência de burocratas e falsos especialistas que emitem opiniões e ordens autoritárias sobre os negócios públicos e a vida alheia, incapazes de cuidar da ordem de seus próprios lares e condutas.",
            "b": "A falta de cozinheiros profissionais para preparar os banquetes dos governadores régios em Salvador.",
            "c": "A destruição de todas as vinhas e plantações de uva por pragas agrícolas no recôncavo baiano.",
            "d": "A proibição governamental de que os cidadãos comprassem casas de madeira com telhados de palha.",
            "e": "A obrigatoriedade de que todos os conselheiros municipais tivessem diplomas de cursos culinários em Roma."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o mecanismo satírico da ironia de contraste: o poeta contrapõe a grandiloquência da ambição pública ('governar o mundo inteiro') à mediocridade da capacidade prática ('não sabem governar sua cozinha').\n- **Etapa 2:** Evidenciar a intemporalidade do libelo: Gregório fustiga a proliferação de burocratas e bajuladores que usam a política colonial para exibir autoridade vazia, revelando o olhar implacável de um cronista que desmascara o ridículo dos impostores em qualquer época da história."
    },
    {
        "id": "q58",
        "habilidade": "EM13LP50",
        "dificuldade": "dificil",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "Ao analisar a obra de Padre Antônio Vieira sob a perspectiva historiográfica contemporânea, os pesquisadores apontam uma complexa ambivalência ideológica em sua trajetória. Essa ambivalência expressa-se no fato de que:",
        "alternativas": {
            "a": "Embora tenha defendido com bravura profética a liberdade dos povos indígenas e os direitos civis dos cristãos-novos, Vieira aceitou e justificou teologicamente a escravidão dos africanos (como no 'Sermão XIV do Rosário'), demonstrando os limites e contradições do pensamento colonial de sua época.",
            "b": "O jesuíta defendia abertamente o ateísmo nos salões palacianos e a ortodoxia católica apenas nas missas populares.",
            "c": "Ele recusava-se a escrever no idioma português por considerar o latim a única língua digna da literatura universal.",
            "d": "Suas obras foram escritas com o único objetivo de arrecadar dinheiro para a fundação de bancos mercantis na Holanda.",
            "e": "O orador combateu a monarquia portuguesa para instaurar uma república democrática comunista na capitania da Bahia."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Reconhecer a grandeza humanista de Vieira: no que tange aos indígenas, ele desafiou os colonos e a corte, afirmando que a escravidão nativa era pecado mortal; do mesmo modo, defendeu os cristãos-novos da perseguição racial e religiosa.\n- **Etapa 2:** Apontar as contradições do horizonte histórico: quanto aos africanos, Vieira adotou a teologia da cruz conformista da época; consolava os escravizados afirmando que o sofrimento no cativeiro terreno os assemelhava à Paixão de Cristo e lhes garantiria a salvação eterna, revelando as fraturas morais de seu tempo."
    },
    {
        "id": "q59",
        "habilidade": "EM13LP45",
        "dificuldade": "dificil",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "A riqueza métrica da poesia de Gregório de Matos reflete o perfeito domínio tanto da tradição culta renascentista quanto das formas populares ibéricas. Essa versatilidade técnica manifesta-se através de:",
        "alternativas": {
            "a": "A maestria no cultivo de sonetos decassílabos rigorosos no padrão heroico e sáfico para a lírica nobre, combinada ao domínio das redondilhas menores e maiores em décimas, romances e glosas para as sátiras e chufas populares.",
            "b": "O emprego obrigatório do verso livre modernista de vanguarda e de poemas visuais gráficos em todos os seus manuscritos.",
            "c": "A utilização de versos alexandrinos franceses de doze sílabas rimados em parelhas de teatro cômico.",
            "d": "A escrita exclusiva em prosa jurídica formal sem qualquer preocupação rítmica ou divisão em estrofes.",
            "e": "A recusa de qualquer esquema de rima em favor de composições puramente musicais sem palavras verbais."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Analisar o virtuosismo na medida nova: nos sonetos sacros, filosóficos e amorosos, Gregório exibe o apuro métrico de Góngora e Camões, dominando os decassílabos clássicos e a arquitetura formal dos quartetos e tercetos.\n- **Etapa 2:** Analisar a vitalidade na medida velha: para o combate das ruas, a polêmica e a troça de taberna, o poeta recorre à musicalidade ágil das redondilhas ibéricas (décimas, sextilhas e romances), provando sua condição de artista completo enraizado na cultura de sua terra."
    },
    {
        "id": "q60",
        "habilidade": "EM13LP50",
        "dificuldade": "dificil",
        "objeto": "barroco-cultismo-conceptismo-gregorio-vieira",
        "enunciado": "No horizonte formativo da BNCC para a área de Linguagens no Ensino Médio (EM13LP01, EM13LP02, EM13LP45, EM13LP46, EM13LP49 e EM13LP50), o estudo da estética barroca (confrontando Gregório de Matos e Padre Antônio Vieira) consolida na formação crítica dos estudantes contemporâneos:",
        "alternativas": {
            "a": "O desenvolvimento do discernimento analítico sobre os jogos persuasivos da linguagem e a retórica da argumentação, capacitando os jovens a identificarem contradições éticas, a desmascararem a hipocrisia de discursos públicos contemporâneos e a valorizarem a palavra lírica como expressão profunda dos dilemas existenciais humanos.",
            "b": "A memorização mecânica de regras de silogismos aristotélicos sem qualquer aplicação à vida cotidiana dos alunos.",
            "c": "A exigência de que todos os estudantes brasileiros passem a redigir mensagens cotidianas exclusivamente em sonetos barrocos.",
            "d": "A condenação cega de todas as manifestações religiosas e artísticas produzidas antes da invenção da internet.",
            "e": "O treinamento técnico burocrático para preencher planilhas contábeis de empresas multinacionais sem reflexão crítica."
        },
        "gabarito": "a",
        "resolucao": "- **Etapa 1:** Alinhar as competências pedagógicas da BNCC: aprender sobre o Barroco com Vieira e Gregório é mergulhar na oficina máxima da persuasão verbal; o estudante compreende como a metáfora, o conceito e o silogismo podem ser usados tanto para libertar consciências quanto para manipular multidões.\n- **Etapa 2:** Evidenciar o legado para a cidadania: das sátiras cortantes de Gregório aos sermões inflamados de Vieira, o jovem aprende que a literatura não é ornamento fútil, mas voz engajada que enfrenta os poderes de seu tempo, despertando a lucidez crítica indispensável à convivência democrática."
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
    print(f"Distribuição de Gabarito Cap 42: {dict(contagem)}")
    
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
    md.append('objeto_de_conhecimento: "O Barroco no Brasil e em Portugal: Cultismo, Conceptismo e a Dualidade entre Gregório de Matos e Padre Antônio Vieira"')
    md.append('ebook_fonte: "em-lp-c42-obj1-barroco-cultismo-conceptismo-gregorio-vieira.md"')
    md.append('habilidades: "EM13LP01, EM13LP02, EM13LP45, EM13LP46, EM13LP49, EM13LP50"')
    md.append("total_exercicios: 60")
    md.append("distribuicao:")
    md.append("  basico: 20")
    md.append("  intermediario: 20")
    md.append("  dificil: 20")
    md.append("---")
    md.append("")
    md.append("# Exercícios: O Barroco no Brasil e em Portugal: Cultismo, Conceptismo e a Dualidade entre Gregório de Matos e Padre Antônio Vieira")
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
    md.append("- BOSI, Alfredo. *História concisa da literatura brasileira*. 50. ed. São Paulo: Cultrix, 2015.")
    md.append("- BRASIL. Ministério da Educação. *Base Nacional Comum Curricular (BNCC)*: Ensino Médio. Brasília: MEC/SEB, 2018.")
    md.append("- CANDIDO, Antonio. *Formação da literatura brasileira: momentos decisivos*. 14. ed. Rio de Janeiro: Ouro sobre Azul, 2014.")
    md.append("- MATOS, Gregório de. *Poemas escolhidos*. Seleção, introdução e notas de José Miguel Wisnik. São Paulo: Companhia das Letras, 2010.")
    md.append("- VIEIRA, Antônio. *Sermões*. Seleção e introdução de Alcir Pécora. São Paulo: Hedra, 2003. v. 1.")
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
    draft_path = "temp_draft_lp_em_c42.md"
    with open(draft_path, "w", encoding="utf-8") as f:
        f.write(conteudo_md)
    print(f"[OK] Rascunho salvo temporariamente em: {draft_path}")
    
    # Destino final
    dest_path = "content/medio/volume-unico/lingua-portuguesa/cap-42-barroco-cultismo-conceptismo-gregorio-vieira/ebooks/em-lp-c42-obj1-barroco-cultismo-conceptismo-gregorio-vieira-exercicios.md"
    
    cmd = ["python", "validador_educamob.py", draft_path, dest_path]
    print(f"Executando validador: {' '.join(cmd)}")
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    
    print(res.stdout)
    if res.stderr:
        print("STDERR:", res.stderr)
        
    if res.returncode != 0:
        raise RuntimeError(f"O validador falhou com código de saída {res.returncode}")
        
    print(f"\n[SUCESSO] Capítulo 42 validado e salvo com sucesso em {dest_path}!")


if __name__ == "__main__":
    validar_e_gerar()
